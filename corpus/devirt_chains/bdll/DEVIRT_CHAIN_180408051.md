# Devirtualized pseudocode — chain bdll_180408051

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180408051` |
| seed | `0x89b64cf86b9decaa` |
| insns_emulated | `4000` |
| expected_insns | `1204` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180670319` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3609 |
| raw mem_writes | 3496 |
| stmts after lifting | 7105 |
| constant-only writes before fold | 4728 |
| constant-only writes after fold  | 4728 |
| byte-stores coalesced | 376 |
| stmts killed by DCE | 3948 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x91a200e
   rcx = 0x1953756446cd1247
   rdx = 0x1953756446cd1247
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fecd0
   rip = 0x18067031c
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2805)
    t2 = (v2883 + v3250)
    t3 = (v3354 - v2805)
    t4 = (v2883 + v3367)
    t5 = (v3375 - v3254)
    t6 = (v2811 + v2805)
    t7 = (v3391 + v3254)
    t8 = (v3985 + v3977)
    t9 = (v3977 + v3367)
   t10 = (v3995 - v4005)
   t11 = (v3968 + v4021)
   t12 = (v4023 + v4005)
   t13 = (v4101 - v4105)
   t14 = (v4094 + v4107)
   t15 = (v4134 + v4115)
   t16 = (v4146 + v4107)
   t17 = (v4161 + v4153)
   t18 = (v4103 - v4171)
   t19 = (v4183 + v4173)
   t20 = (v4198 + v4190)
   t21 = (v4218 + v4210)
   t22 = (v4245 - v4208)
   t23 = (v4238 + v4247)
   t24 = (v4255 - v4232)
   t25 = (v4271 + v4263)
   t26 = (v4232 + v4310)
   t27 = (v4380 + v4173)
   t28 = (v4395 + v4387)
   t29 = (v4405 + v4210)
   t30 = (v4423 + v4430)
   t31 = (v4432 - v4417)
   t32 = (v4448 + v4440)
   t33 = (v4417 + v4310)
   t34 = (v4485 + v4247)
   t35 = (v4500 + v4492)
   t36 = (v4527 + v4430)
   t37 = (v4542 + v4534)
   t38 = (v4554 + v4247)
   t39 = (v4569 + v4561)
   t40 = (v4600 + v4247)
   t41 = (v4655 + v4607)
   t42 = (v4905 + v4430)
   t43 = (v4960 + v4912)
   t44 = (v6540 - v6547)
   t45 = (v6557 + v6549)
   t46 = (v6576 + v6578)
   t47 = (v6580 + v6569)
   t48 = (v6547 + v6600)
   t49 = zext<?>(v6627)
   t50 = (v6628 - v6604)
   t51 = (v6559 - v6600)
   t52 = (v6649 - v6645)
   t53 = (v6604 + v6671)
   t54 = (v6671 + v6600)
   t55 = -(v6687)
   t56 = (v6838 - v6679)
   t57 = (v6874 + v6866)
   t58 = (v6915 - v6917)
   t59 = (v6931 + v6919)
   t60 = (v6946 + v6938)
   t61 = (v6917 + v7020)
   t62 = (v7136 - v7032)
   t63 = (v6948 - v7020)
   t64 = (v7150 - v7146)
   t65 = (v7032 + v7170)
   t66 = (v7170 + v7020)
   t67 = -(v7186)
   t68 = zext<?>(v7246)
   t69 = zext<?>(v7249)
   t70 = (v7257 >> 0x1a)
   t71 = concat(0x0, (((~(v7293) & ~(v7297)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v7301)
   t73 = zext<?>(v7304)
   t74 = (v7305 << 0x1a)
   t75 = (v7250 | v7315)
   t76 = zext<?>(v7329)
   t77 = (v7337 >> 0x34)
   t78 = zext<?>(v7353)
   t79 = concat(0x0, (((~(v7371) & ~(v7375)) == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((v7391 == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7395)
   t82 = zext<?>(v7403)
   t83 = zext<?>(v7411)
   t84 = (v7412 << 0x34)
   t85 = (v7322 & v7427)
   t86 = (v7429 - v7206)
   t87 = (v7436 + v7420)
   t88 = -(v7475)
   t89 = (v6588 >> 0x7)
   t90 = (v7475 + v7515)
   t91 = (v7506 - v7519)
   t92 = (v7519 + v7535)
   t93 = (v7535 + v7515)
   t94 = (v7479 - v7547)
   t95 = -(v7575)
   t96 = zext<?>(v7637)
   t97 = zext<?>(v7640)
   t98 = concat(0x0, (((~(v7675) & ~(v7679)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v7683)
  t100 = zext<?>(v7692)
  t101 = (v7693 << 0x1a)
  t102 = (v7641 | v7703)
  t103 = zext<?>(v7724)
  t104 = zext<?>(v7733)
  t105 = concat(0x0, (((~(v7750) & ~(v7754)) == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, ((v7770 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v7774)
  t108 = zext<?>(v7782)
  t109 = zext<?>(v7790)
  t110 = (v7791 << 0x34)
  t111 = (v7710 & v7806)
  t112 = (v7808 + v7799)
  t113 = (v7604 - v3880)
  t114 = (v7831 + v7815)
  t115 = (v7963 - v7129)
  t116 = concat(extract<63:8>(v7929), 0x1)
  t117 = (v9133 * v9131)
  t118 = (v9139 >> 0x20)
  t119 = (v9148 >> 0x3c)
  t120 = (v9141 >> (zext<64>(extract<7:0>(v9150)) & 0x3f))
  t121 = (v9127 << 0x7)
  t122 = (v9164 | v8963)
  t123 = (v10081 - v10024)
  t124 = (v10083 - v10030)
  t125 = (v10110 + v10102)
  t126 = (v10030 + v10024)
  t127 = (v10542 - v10024)
  t128 = (v10589 + v10563)
  t129 = (v10589 + v10083)
  t130 = (v10812 - v10808)
  t131 = (v10535 + v10024)
  t132 = (v10828 + v10808)
  t133 = (v11856 - v11849)
  t134 = (v11858 + v11866)
  t135 = (v11882 - v11878)
  t136 = (v11884 - v11849)
  t137 = (v11892 + v11866)
  t138 = (v11977 - v11979)
  t139 = (v12024 - v11878)
  t140 = (v11849 + v10024)
  t141 = (v12040 + v11878)
  t142 = (v13954 * v13956)
  t143 = (v13958 - v13946)
  t144 = (v13956 - v13946)
  t145 = (v13976 - v13972)
  t146 = (v13972 + v13946)
  t147 = (v14221 - v14214)
  t148 = (v14246 - v14214)
  t149 = (v14214 + v14242)
  t150 = (v14248 - v14242)
  t151 = (v14432 * v14434)
  t152 = (v14436 + v14442)
  t153 = (v14434 + v14442)
  t154 = (v14464 - v14458)
  t155 = (v14495 - v14458)
  t156 = (v14519 + v14511)
  t157 = (v14529 + v14458)
  t158 = (v14632 - v14604)
  t159 = (v14661 + v14642)
  t160 = (v14798 - v14796)
  t161 = (v14800 + v14580)
  t162 = (v14816 + v14808)
  t163 = (v15851 - v15785)
  t164 = (v15861 - v15791)
  t165 = (v15871 + v15863)
  t166 = (v15791 + v15785)
  t167 = (v16022 - v16015)
  t168 = (v16032 + v16024)
  t169 = (v16015 + v15785)
  t170 = (v16073 + v16069)
  t171 = (v15853 - v16319)
  t172 = (v16334 + v16326)
  t173 = (v16319 + v15785)
  t174 = (v16348 + v16344)
  t175 = (v17664 ^ v17660)
  t176 = (v17666 * v17660)
  t177 = (v17677 >> 0x3c)
  t178 = (v17686 >> 0x20)
  t179 = (v17688 >> (zext<64>(extract<7:0>(v17679)) & 0x3f))
  t180 = (v17695 ^ v17673)
  t181 = (v17711 ^ v17709)
  t182 = (v17713 * v17709)
  t183 = (v17724 >> 0x3c)
  t184 = (v17733 >> 0x20)
  t185 = (v17735 >> (zext<64>(extract<7:0>(v17726)) & 0x3f))
  t186 = (v17702 * v17660)
  t187 = (v17742 ^ v17720)
  t188 = (v17753 * v17709)
  t189 = (v17749 ^ v17760)
  t190 = (v17773 ^ v17771)
  t191 = (v17775 * v17771)
  t192 = (v17786 >> 0x3c)
  t193 = (v17795 >> 0x20)
  t194 = (v17797 >> (zext<64>(extract<7:0>(v17788)) & 0x3f))
  t195 = (v17811 ^ v17764)
  t196 = (v17804 ^ v17782)
  t197 = (v17820 * v17771)
  t198 = (v17827 ^ v17760)
  t199 = (v17838 ^ v17831)
  t200 = (v17840 | v17813)
  t201 = (v17856 ^ v17854)
  t202 = (v17858 * v17854)
  t203 = (v17869 >> 0x3c)
  t204 = (v17878 >> 0x20)
  t205 = (v17880 >> (zext<64>(extract<7:0>(v17871)) & 0x3f))
  t206 = (v17887 ^ v17865)
  t207 = (v17894 * v17854)
  t208 = (v17901 ^ v17760)
  t209 = (v17912 ^ v17905)
  t210 = (v17914 | v17847)
  t211 = concat(0x0, ((v17979 == 1) ? 0x1 : 0x0))
  t212 = (v17998 * v17996)
  t213 = (v17994 + v18000)
  t214 = (v18000 + v17662)
  t215 = (v18023 ^ v18044)
  t216 = (v18046 * v18044)
  t217 = (v18057 >> 0x3c)
  t218 = (v18066 >> 0x20)
  t219 = (v18068 >> (zext<64>(extract<7:0>(v18059)) & 0x3f))
  t220 = (v18075 ^ v18053)
  t221 = (v18082 * v18044)
  t222 = (v18089 ^ v17760)
  t223 = (v18134 + v18126)
  t224 = (v18195 * v18197)
  t225 = (v18227 * v18225)
  t226 = (v18237 + v18229)
  t227 = (v18258 + v18244)
  t228 = (v18338 + v18330)
  t229 = (v18370 * v18197)
  t230 = (v18459 - v18441)
  t231 = (v18461 + v18469)
  t232 = (v18494 - v18490)
  t233 = (v18496 - v18441)
  t234 = (v18504 + v18469)
  t235 = (v18562 * v15946)
  t236 = (v18490 + v18441)
  t237 = (v18797 + v18789)
  t238 = (v18866 * v15946)
  t239 = (v18948 - v18946)
  t240 = (v18950 - v18939)
  t241 = (v18968 + v18966)
  t242 = (v18939 + v18946)
  t243 = (v19004 + v18996)
  t244 = (v19006 + v18992)
  t245 = (v19373 - v19360)
  t246 = (v19405 - v19366)
  t247 = (v19476 + v19407)
  t248 = (v20492 - v20445)
  t249 = (v20508 + v20500)
  t250 = (v19366 + v19360)
  t251 = (v20518 + v20445)
  t252 = (v20726 - v20717)
  t253 = (v20736 + v20728)
  t254 = (v20755 - v20748)
  t255 = (v20765 + v20757)
  t256 = (v21214 - v21036)
  t257 = (v21230 + v21222)
  t258 = (v20717 + v19360)
  t259 = (v21272 + v21036)
  t260 = (v21458 + v21430)
  t261 = (v22552 - v22550)
  t262 = (v22554 + v21550)
  t263 = (v22562 - v22570)
  t264 = (v22588 + v22550)
  t265 = (v22590 + v22570)
  t266 = (v22644 - v22635)
  t267 = (v22654 + v22646)
  t268 = (v22642 - v22670)
  t269 = (v22685 + v22677)
  t270 = (v22695 - v22664)
  t271 = (v22711 + v22703)
  t272 = (v22635 + v22550)
  t273 = (v22733 + v22664)
  t274 = (v23990 * v23992)
  t275 = (v23992 * v24029)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2247)
  t333 = extract<55:48>(v2247)
  t334 = extract<47:40>(v2247)
  t335 = extract<39:32>(v2247)
  t336 = extract<31:24>(v2247)
  t337 = extract<23:16>(v2247)
  t338 = extract<15:8>(v2247)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2820)
  t361 = extract<55:48>(v2820)
  t362 = extract<47:40>(v2820)
  t363 = extract<39:32>(v2820)
  t364 = extract<31:24>(v2820)
  t365 = extract<23:16>(v2820)
  t366 = extract<15:8>(v2820)
  t367 = extract<63:56>(v2805)
  t368 = extract<55:48>(v2805)
  t369 = extract<47:40>(v2805)
  t370 = extract<39:32>(v2805)
  t371 = extract<31:24>(v2805)
  t372 = extract<23:16>(v2805)
  t373 = extract<15:8>(v2805)
  t374 = extract<63:56>(v3854)
  t375 = extract<55:48>(v3854)
  t376 = extract<47:40>(v3854)
  t377 = extract<39:32>(v3854)
  t378 = extract<31:24>(v3854)
  t379 = extract<23:16>(v3854)
  t380 = extract<15:8>(v3854)
  t381 = extract<63:56>(v3867)
  t382 = extract<55:48>(v3867)
  t383 = extract<47:40>(v3867)
  t384 = extract<39:32>(v3867)
  t385 = extract<31:24>(v3867)
  t386 = extract<23:16>(v3867)
  t387 = extract<15:8>(v3867)
  t388 = extract<63:56>(v3880)
  t389 = extract<55:48>(v3880)
  t390 = extract<47:40>(v3880)
  t391 = extract<39:32>(v3880)
  t392 = extract<31:24>(v3880)
  t393 = extract<23:16>(v3880)
  t394 = extract<15:8>(v3880)
  t395 = extract<63:56>(v3893)
  t396 = extract<55:48>(v3893)
  t397 = extract<47:40>(v3893)
  t398 = extract<39:32>(v3893)
  t399 = extract<31:24>(v3893)
  t400 = extract<23:16>(v3893)
  t401 = extract<15:8>(v3893)
  t402 = extract<63:56>(v3906)
  t403 = extract<55:48>(v3906)
  t404 = extract<47:40>(v3906)
  t405 = extract<39:32>(v3906)
  t406 = extract<31:24>(v3906)
  t407 = extract<23:16>(v3906)
  t408 = extract<15:8>(v3906)
  t409 = extract<63:56>(v4107)
  t410 = extract<55:48>(v4107)
  t411 = extract<47:40>(v4107)
  t412 = extract<39:32>(v4107)
  t413 = extract<31:24>(v4107)
  t414 = extract<23:16>(v4107)
  t415 = extract<15:8>(v4107)
  t416 = (0x7f & extract<31:0>(v6588))
  t417 = extract<63:56>(v6896)
  t418 = extract<55:48>(v6896)
  t419 = extract<47:40>(v6896)
  t420 = extract<39:32>(v6896)
  t421 = extract<31:24>(v6896)
  t422 = extract<23:16>(v6896)
  t423 = extract<15:8>(v6896)
  t424 = extract<31:0>((v7225 + v7244))
  t425 = (v7246 & 0x3ffffff)
  t426 = (0x899751 - v7249)
  t427 = extract<31:0>((v7299 + v7259))
  t428 = (0x7b223d21 + v7301)
  t429 = (v7304 & 0x3ffffff)
  t430 = (0x75e + extract<31:0>(v7339))
  t431 = (0x3223d21 - v7329)
  t432 = (v7301 & 0x3ffffff)
  t433 = (extract<31:0>(v7393) & extract<31:0>(v7299))
  t434 = (v7395 | extract<31:0>(v7377))
  t435 = (v7403 + v7353)
  t436 = extract<63:56>(v7456)
  t437 = extract<55:48>(v7456)
  t438 = extract<47:40>(v7456)
  t439 = extract<39:32>(v7456)
  t440 = extract<31:24>(v7456)
  t441 = extract<23:16>(v7456)
  t442 = extract<15:8>(v7456)
  t443 = extract<31:0>((v7596 + v7635))
  t444 = (v7637 & 0x3ffffff)
  t445 = (0x235b344 - v7640)
  t446 = (extract<31:0>(v7259) + extract<31:0>(v7681))
  t447 = (0x82dd4520 + v7683)
  t448 = (0x860 + extract<31:0>(v7339))
  t449 = (v7692 & 0x3ffffff)
  t450 = (0x2dd4520 - v7733)
  t451 = (v7683 & 0x3ffffff)
  t452 = (extract<31:0>(v7772) & extract<31:0>(v7681))
  t453 = (v7774 | extract<31:0>(v7756))
  t454 = (v7782 + v7724)
  t455 = extract<63:56>(v7853)
  t456 = extract<55:48>(v7853)
  t457 = extract<47:40>(v7853)
  t458 = extract<39:32>(v7853)
  t459 = extract<31:24>(v7853)
  t460 = extract<23:16>(v7853)
  t461 = extract<15:8>(v7853)
  t462 = extract<63:56>(v8458)
  t463 = extract<55:48>(v8458)
  t464 = extract<47:40>(v8458)
  t465 = extract<39:32>(v8458)
  t466 = extract<31:24>(v8458)
  t467 = extract<23:16>(v8458)
  t468 = extract<15:8>(v8458)
  t469 = extract<63:56>(v8471)
  t470 = extract<55:48>(v8471)
  t471 = extract<47:40>(v8471)
  t472 = extract<39:32>(v8471)
  t473 = extract<31:24>(v8471)
  t474 = extract<23:16>(v8471)
  t475 = extract<15:8>(v8471)
  t476 = extract<63:56>(v8484)
  t477 = extract<55:48>(v8484)
  t478 = extract<47:40>(v8484)
  t479 = extract<39:32>(v8484)
  t480 = extract<31:24>(v8484)
  t481 = extract<23:16>(v8484)
  t482 = extract<15:8>(v8484)
  t483 = extract<63:56>(v7929)
  t484 = extract<55:48>(v7929)
  t485 = extract<47:40>(v7929)
  t486 = extract<39:32>(v7929)
  t487 = extract<31:24>(v7929)
  t488 = extract<23:16>(v7929)
  t489 = extract<15:8>(v7929)
  t490 = extract<63:56>(v8979)
  t491 = extract<55:48>(v8979)
  t492 = extract<47:40>(v8979)
  t493 = extract<39:32>(v8979)
  t494 = extract<31:24>(v8979)
  t495 = extract<23:16>(v8979)
  t496 = extract<15:8>(v8979)
  t497 = extract<63:56>(v8983)
  t498 = extract<55:48>(v8983)
  t499 = extract<47:40>(v8983)
  t500 = extract<31:24>(v8983)
  t501 = extract<23:16>(v8983)
  t502 = extract<15:8>(v8983)
  t503 = extract<63:56>(v9003)
  t504 = extract<55:48>(v9003)
  t505 = extract<47:40>(v9003)
  t506 = extract<31:24>(v9003)
  t507 = extract<23:16>(v9003)
  t508 = extract<15:8>(v9003)
  t509 = extract<63:56>(v8957)
  t510 = extract<55:48>(v8957)
  t511 = extract<47:40>(v8957)
  t512 = extract<39:32>(v8957)
  t513 = extract<31:24>(v8957)
  t514 = extract<23:16>(v8957)
  t515 = extract<15:8>(v8957)
  t516 = extract<63:56>(v8991)
  t517 = extract<55:48>(v8991)
  t518 = extract<47:40>(v8991)
  t519 = extract<39:32>(v8991)
  t520 = extract<31:24>(v8991)
  t521 = extract<23:16>(v8991)
  t522 = extract<15:8>(v8991)
  t523 = extract<63:56>(v9200)
  t524 = extract<55:48>(v9200)
  t525 = extract<47:40>(v9200)
  t526 = extract<39:32>(v9200)
  t527 = extract<31:24>(v9200)
  t528 = extract<23:16>(v9200)
  t529 = extract<15:8>(v9200)
  t530 = extract<63:56>(v8963)
  t531 = extract<55:48>(v8963)
  t532 = extract<47:40>(v8963)
  t533 = extract<39:32>(v8963)
  t534 = extract<31:24>(v8963)
  t535 = extract<23:16>(v8963)
  t536 = extract<15:8>(v8963)
  t537 = extract<63:56>(v9197)
  t538 = extract<55:48>(v9197)
  t539 = extract<47:40>(v9197)
  t540 = extract<39:32>(v9197)
  t541 = extract<31:24>(v9197)
  t542 = extract<23:16>(v9197)
  t543 = extract<15:8>(v9197)
  t544 = extract<63:56>(v9150)
  t545 = extract<55:48>(v9150)
  t546 = extract<47:40>(v9150)
  t547 = extract<39:32>(v9150)
  t548 = extract<31:24>(v9150)
  t549 = extract<23:16>(v9150)
  t550 = extract<15:8>(v9150)
  t551 = extract<63:56>(v9157)
  t552 = extract<55:48>(v9157)
  t553 = extract<47:40>(v9157)
  t554 = extract<39:32>(v9157)
  t555 = extract<31:24>(v9157)
  t556 = extract<23:16>(v9157)
  t557 = extract<15:8>(v9157)
  t558 = extract<63:56>(v9215)
  t559 = extract<55:48>(v9215)
  t560 = extract<47:40>(v9215)
  t561 = extract<39:32>(v9215)
  t562 = extract<31:24>(v9215)
  t563 = extract<23:16>(v9215)
  t564 = extract<15:8>(v9215)
  t565 = extract<63:56>(v9212)
  t566 = extract<55:48>(v9212)
  t567 = extract<47:40>(v9212)
  t568 = extract<39:32>(v9212)
  t569 = extract<31:24>(v9212)
  t570 = extract<23:16>(v9212)
  t571 = extract<15:8>(v9212)
  t572 = extract<63:56>(v8985)
  t573 = extract<55:48>(v8985)
  t574 = extract<47:40>(v8985)
  t575 = extract<39:32>(v8985)
  t576 = extract<31:24>(v8985)
  t577 = extract<23:16>(v8985)
  t578 = extract<15:8>(v8985)
  t579 = extract<63:56>(v9407)
  t580 = extract<55:48>(v9407)
  t581 = extract<47:40>(v9407)
  t582 = extract<39:32>(v9407)
  t583 = extract<31:24>(v9407)
  t584 = extract<23:16>(v9407)
  t585 = extract<15:8>(v9407)
  t586 = extract<63:56>(v9209)
  t587 = extract<55:48>(v9209)
  t588 = extract<47:40>(v9209)
  t589 = extract<39:32>(v9209)
  t590 = extract<31:24>(v9209)
  t591 = extract<23:16>(v9209)
  t592 = extract<15:8>(v9209)
  t593 = extract<63:56>(v9013)
  t594 = extract<55:48>(v9013)
  t595 = extract<47:40>(v9013)
  t596 = extract<39:32>(v9013)
  t597 = extract<31:24>(v9013)
  t598 = extract<23:16>(v9013)
  t599 = extract<15:8>(v9013)
  t600 = extract<63:56>(v9998)
  t601 = extract<55:48>(v9998)
  t602 = extract<47:40>(v9998)
  t603 = extract<39:32>(v9998)
  t604 = extract<31:24>(v9998)
  t605 = extract<23:16>(v9998)
  t606 = extract<15:8>(v9998)
  t607 = extract<63:56>(v10011)
  t608 = extract<55:48>(v10011)
  t609 = extract<47:40>(v10011)
  t610 = extract<39:32>(v10011)
  t611 = extract<31:24>(v10011)
  t612 = extract<23:16>(v10011)
  t613 = extract<15:8>(v10011)
  t614 = extract<63:56>(v10083)
  t615 = extract<55:48>(v10083)
  t616 = extract<47:40>(v10083)
  t617 = extract<39:32>(v10083)
  t618 = extract<31:24>(v10083)
  t619 = extract<23:16>(v10083)
  t620 = extract<15:8>(v10083)
  t621 = extract<63:56>(v10153)
  t622 = extract<55:48>(v10153)
  t623 = extract<47:40>(v10153)
  t624 = extract<39:32>(v10153)
  t625 = extract<31:24>(v10153)
  t626 = extract<23:16>(v10153)
  t627 = extract<15:8>(v10153)
  t628 = extract<63:56>(v10166)
  t629 = extract<55:48>(v10166)
  t630 = extract<47:40>(v10166)
  t631 = extract<39:32>(v10166)
  t632 = extract<31:24>(v10166)
  t633 = extract<23:16>(v10166)
  t634 = extract<15:8>(v10166)
  t635 = extract<63:56>(v10179)
  t636 = extract<55:48>(v10179)
  t637 = extract<47:40>(v10179)
  t638 = extract<39:32>(v10179)
  t639 = extract<31:24>(v10179)
  t640 = extract<23:16>(v10179)
  t641 = extract<15:8>(v10179)
  t642 = extract<63:56>(v10555)
  t643 = extract<55:48>(v10555)
  t644 = extract<47:40>(v10555)
  t645 = extract<39:32>(v10555)
  t646 = extract<31:24>(v10555)
  t647 = extract<23:16>(v10555)
  t648 = extract<15:8>(v10555)
  t649 = extract<63:56>(v10024)
  t650 = extract<55:48>(v10024)
  t651 = extract<47:40>(v10024)
  t652 = extract<39:32>(v10024)
  t653 = extract<31:24>(v10024)
  t654 = extract<23:16>(v10024)
  t655 = extract<15:8>(v10024)
  t656 = extract<63:56>(v12068)
  t657 = extract<55:48>(v12068)
  t658 = extract<47:40>(v12068)
  t659 = extract<39:32>(v12068)
  t660 = extract<31:24>(v12068)
  t661 = extract<23:16>(v12068)
  t662 = extract<15:8>(v12068)
  t663 = extract<63:56>(v14049)
  t664 = extract<55:48>(v14049)
  t665 = extract<47:40>(v14049)
  t666 = extract<39:32>(v14049)
  t667 = extract<31:24>(v14049)
  t668 = extract<23:16>(v14049)
  t669 = extract<15:8>(v14049)
  t670 = extract<63:56>(v14287)
  t671 = extract<55:48>(v14287)
  t672 = extract<47:40>(v14287)
  t673 = extract<39:32>(v14287)
  t674 = extract<31:24>(v14287)
  t675 = extract<23:16>(v14287)
  t676 = extract<15:8>(v14287)
  t677 = extract<63:56>(v14557)
  t678 = extract<55:48>(v14557)
  t679 = extract<47:40>(v14557)
  t680 = extract<39:32>(v14557)
  t681 = extract<31:24>(v14557)
  t682 = extract<23:16>(v14557)
  t683 = extract<15:8>(v14557)
  t684 = extract<63:56>(v14665)
  t685 = extract<55:48>(v14665)
  t686 = extract<47:40>(v14665)
  t687 = extract<39:32>(v14665)
  t688 = extract<31:24>(v14665)
  t689 = extract<23:16>(v14665)
  t690 = extract<15:8>(v14665)
  t691 = extract<63:56>(v15719)
  t692 = extract<55:48>(v15719)
  t693 = extract<47:40>(v15719)
  t694 = extract<39:32>(v15719)
  t695 = extract<31:24>(v15719)
  t696 = extract<23:16>(v15719)
  t697 = extract<15:8>(v15719)
  t698 = extract<63:56>(v15759)
  t699 = extract<55:48>(v15759)
  t700 = extract<47:40>(v15759)
  t701 = extract<39:32>(v15759)
  t702 = extract<31:24>(v15759)
  t703 = extract<23:16>(v15759)
  t704 = extract<15:8>(v15759)
  t705 = extract<63:56>(v15772)
  t706 = extract<55:48>(v15772)
  t707 = extract<47:40>(v15772)
  t708 = extract<39:32>(v15772)
  t709 = extract<31:24>(v15772)
  t710 = extract<23:16>(v15772)
  t711 = extract<15:8>(v15772)
  t712 = extract<63:56>(v15933)
  t713 = extract<55:48>(v15933)
  t714 = extract<47:40>(v15933)
  t715 = extract<39:32>(v15933)
  t716 = extract<31:24>(v15933)
  t717 = extract<23:16>(v15933)
  t718 = extract<15:8>(v15933)
  t719 = extract<63:56>(v15946)
  t720 = extract<55:48>(v15946)
  t721 = extract<47:40>(v15946)
  t722 = extract<39:32>(v15946)
  t723 = extract<31:24>(v15946)
  t724 = extract<23:16>(v15946)
  t725 = extract<15:8>(v15946)
  t726 = extract<63:56>(v15959)
  t727 = extract<55:48>(v15959)
  t728 = extract<47:40>(v15959)
  t729 = extract<39:32>(v15959)
  t730 = extract<31:24>(v15959)
  t731 = extract<23:16>(v15959)
  t732 = extract<15:8>(v15959)
  t733 = extract<63:56>(v15785)
  t734 = extract<55:48>(v15785)
  t735 = extract<47:40>(v15785)
  t736 = extract<39:32>(v15785)
  t737 = extract<31:24>(v15785)
  t738 = extract<23:16>(v15785)
  t739 = extract<15:8>(v15785)
  t740 = extract<63:56>(v16356)
  t741 = extract<55:48>(v16356)
  t742 = extract<47:40>(v16356)
  t743 = extract<39:32>(v16356)
  t744 = extract<31:24>(v16356)
  t745 = extract<23:16>(v16356)
  t746 = extract<15:8>(v16356)
  t747 = extract<63:56>(v18004)
  t748 = extract<55:48>(v18004)
  t749 = extract<47:40>(v18004)
  t750 = extract<39:32>(v18004)
  t751 = extract<31:24>(v18004)
  t752 = extract<23:16>(v18004)
  t753 = extract<15:8>(v18004)
  t754 = extract<63:56>(v18025)
  t755 = extract<55:48>(v18025)
  t756 = extract<47:40>(v18025)
  t757 = extract<39:32>(v18025)
  t758 = extract<31:24>(v18025)
  t759 = extract<23:16>(v18025)
  t760 = extract<15:8>(v18025)
  t761 = extract<63:56>(v18403)
  t762 = extract<55:48>(v18403)
  t763 = extract<47:40>(v18403)
  t764 = extract<39:32>(v18403)
  t765 = extract<31:24>(v18403)
  t766 = extract<23:16>(v18403)
  t767 = extract<15:8>(v18403)
  t768 = extract<63:56>(v18729)
  t769 = extract<55:48>(v18729)
  t770 = extract<47:40>(v18729)
  t771 = extract<39:32>(v18729)
  t772 = extract<31:24>(v18729)
  t773 = extract<23:16>(v18729)
  t774 = extract<15:8>(v18729)
  t775 = extract<63:56>(v18847)
  t776 = extract<55:48>(v18847)
  t777 = extract<47:40>(v18847)
  t778 = extract<39:32>(v18847)
  t779 = extract<31:24>(v18847)
  t780 = extract<23:16>(v18847)
  t781 = extract<15:8>(v18847)
  t782 = extract<63:56>(v18918)
  t783 = extract<55:48>(v18918)
  t784 = extract<47:40>(v18918)
  t785 = extract<39:32>(v18918)
  t786 = extract<31:24>(v18918)
  t787 = extract<23:16>(v18918)
  t788 = extract<15:8>(v18918)
  t789 = extract<63:56>(v19014)
  t790 = extract<55:48>(v19014)
  t791 = extract<47:40>(v19014)
  t792 = extract<39:32>(v19014)
  t793 = extract<31:24>(v19014)
  t794 = extract<23:16>(v19014)
  t795 = extract<15:8>(v19014)
  t796 = extract<63:56>(v19320)
  t797 = extract<55:48>(v19320)
  t798 = extract<47:40>(v19320)
  t799 = extract<39:32>(v19320)
  t800 = extract<31:24>(v19320)
  t801 = extract<23:16>(v19320)
  t802 = extract<15:8>(v19320)
  t803 = extract<63:56>(v19375)
  t804 = extract<55:48>(v19375)
  t805 = extract<47:40>(v19375)
  t806 = extract<39:32>(v19375)
  t807 = extract<31:24>(v19375)
  t808 = extract<23:16>(v19375)
  t809 = extract<15:8>(v19375)
  t810 = extract<63:56>(v19360)
  t811 = extract<55:48>(v19360)
  t812 = extract<47:40>(v19360)
  t813 = extract<39:32>(v19360)
  t814 = extract<31:24>(v19360)
  t815 = extract<23:16>(v19360)
  t816 = extract<15:8>(v19360)
  t817 = extract<63:56>(v20618)
  t818 = extract<55:48>(v20618)
  t819 = extract<47:40>(v20618)
  t820 = extract<39:32>(v20618)
  t821 = extract<31:24>(v20618)
  t822 = extract<23:16>(v20618)
  t823 = extract<15:8>(v20618)
  t824 = extract<63:56>(v20631)
  t825 = extract<55:48>(v20631)
  t826 = extract<47:40>(v20631)
  t827 = extract<39:32>(v20631)
  t828 = extract<31:24>(v20631)
  t829 = extract<23:16>(v20631)
  t830 = extract<15:8>(v20631)
  t831 = extract<63:56>(v20644)
  t832 = extract<55:48>(v20644)
  t833 = extract<47:40>(v20644)
  t834 = extract<39:32>(v20644)
  t835 = extract<31:24>(v20644)
  t836 = extract<23:16>(v20644)
  t837 = extract<15:8>(v20644)
  t838 = extract<63:56>(v20657)
  t839 = extract<55:48>(v20657)
  t840 = extract<47:40>(v20657)
  t841 = extract<39:32>(v20657)
  t842 = extract<31:24>(v20657)
  t843 = extract<23:16>(v20657)
  t844 = extract<15:8>(v20657)
  t845 = extract<63:56>(v20683)
  t846 = extract<55:48>(v20683)
  t847 = extract<47:40>(v20683)
  t848 = extract<39:32>(v20683)
  t849 = extract<31:24>(v20683)
  t850 = extract<23:16>(v20683)
  t851 = extract<15:8>(v20683)
  t852 = extract<63:56>(v21468)
  t853 = extract<55:48>(v21468)
  t854 = extract<47:40>(v21468)
  t855 = extract<39:32>(v21468)
  t856 = extract<31:24>(v21468)
  t857 = extract<23:16>(v21468)
  t858 = extract<15:8>(v21468)
  t859 = extract<63:56>(v22612)
  t860 = extract<55:48>(v22612)
  t861 = extract<47:40>(v22612)
  t862 = extract<39:32>(v22612)
  t863 = extract<31:24>(v22612)
  t864 = extract<23:16>(v22612)
  t865 = extract<15:8>(v22612)
  t866 = extract<63:56>(v22753)
  t867 = extract<55:48>(v22753)
  t868 = extract<47:40>(v22753)
  t869 = extract<39:32>(v22753)
  t870 = extract<31:24>(v22753)
  t871 = extract<23:16>(v22753)
  t872 = extract<15:8>(v22753)
  t873 = extract<63:56>(v23994)
  t874 = extract<55:48>(v23994)
  t875 = extract<47:40>(v23994)
  t876 = extract<39:32>(v23994)
  t877 = extract<31:24>(v23994)
  t878 = extract<23:16>(v23994)
  t879 = extract<15:8>(v23994)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b1d740: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e73875: mov rbp, rsp
    rbp = v2770;

    // 0x180e7387f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e7388b: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x180e73893: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180e738af: sub rax, r13
    rax = t1;

    // 0x180e738cd: mov r11, rax
    r11 = v2841;

    // 0x180e738d0: xor r11, r9
    r11 = v2843;

    // 0x180e738d7: mov rcx, r11
    rcx = v2854;

    // 0x180e738de: mov rsi, r11
    rsi = v2854;

    // 0x180e738fc: mov r11, rax
    r11 = v2841;

    // 0x180e738ff: xor r11, r14
    r11 = v2902;

    // 0x180e73906: mov rcx, r11
    rcx = v2913;

    // 0x180e7390d: mov rbx, r11
    rbx = v2913;

    // 0x180e7394c: mov r11, rax
    r11 = v2841;

    // 0x180e73953: xor r11, rdx
    r11 = v2996;

    // 0x180e7395a: mov rcx, r11
    rcx = v3018;

    // 0x180e73961: mov rbx, r11
    rbx = v3018;

    // 0x180e739ad: xor rax, r9
    rax = v3124;

    // 0x180e739b4: mov rcx, rax
    rcx = v3133;

    // 0x180e739bb: mov rbx, rax
    rbx = v3133;

    // 0x180e73a05: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2820;

    // 0x180e73a09: lea rcx, [r10 + rsi]
    rcx = t2;

    // 0x180e73a0d: imul rcx, rax
    rcx = v3252;

    // 0x180e73a23: mov r14, rdx
    r14 = v3275;

    // 0x180e73a4f: mov rbx, rdi
    rbx = v2807;

    // 0x180e73a55: mov r11, rdx
    r11 = v3339;

    // 0x180e73a6a: sub r9, r13
    r9 = t3;

    // 0x180e73a6d: add r10, r9
    r10 = t4;

    // 0x180e73a70: sub r10, rcx
    r10 = t5;

    // 0x180e73a73: add r8, r13
    r8 = t6;

    // 0x180e73a76: add r8, rcx
    r8 = t7;

    // 0x180e73a79: or r11, r14
    r11 = v3277;

    // 0x180e73a80: add r8, r10
    r8 = v3399;

    // 0x180e73ab1: mov rdx, rax
    rdx = v3474;

    // 0x180e73ac5: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x180e73ac9: mov r15, rax
    r15 = v3497;

    // 0x180e73acc: xor r15, r14
    r15 = v3495;

    // 0x180e73ad3: mov rcx, r15
    rcx = v3508;

    // 0x180e73ada: mov r10, r15
    r10 = v3508;

    // 0x180e73af5: mov r15, rax
    r15 = v3497;

    // 0x180e73af8: xor r15, r14
    r15 = v3548;

    // 0x180e73aff: mov rcx, r15
    rcx = v3559;

    // 0x180e73b0d: mov r12, r15
    r12 = v3559;

    // 0x180e73b38: mov r12, rax
    r12 = v3497;

    // 0x180e73b3b: xor r12, r14
    r12 = v3626;

    // 0x180e73b42: mov rcx, r12
    rcx = v3637;

    // 0x180e73b49: mov r13, r12
    r13 = v3637;

    // 0x180e73b82: xor rax, r15
    rax = v3720;

    // 0x180e73b89: mov rcx, rax
    rcx = v3729;

    // 0x180e73b90: mov r13, rax
    r13 = v3729;

    // 0x180e73bdc: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x180e73be3: add rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180e73bee: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x180e73bf8: mov rcx, qword ptr [rax + 0x38]
    rcx = v2050;

    // 0x180e73c00: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x180e73c0b: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x180e73c19: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x180e73c27: mov r13, qword ptr [rax + 0x120]
    r13 = v2058;

    // 0x180e73c7b: mov rax, rsi
    rax = v3250;

    // 0x180e73c7e: add rax, r8
    rax = t8;

    // 0x180e73c81: add r8, r9
    r8 = t9;

    // 0x180e73c84: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3232;

    // 0x180e73c88: imul rax, rdi
    rax = v3987;

    // 0x180e73c8c: sub r8, rax
    r8 = t10;

    // 0x180e73c93: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x180e73c97: add rcx, rdx
    rcx = t11;

    // 0x180e73c9a: add rcx, rax
    rcx = t12;

    // 0x180e73c9d: add rcx, r8
    rcx = v4031;

    // 0x180e73caa: mov r10, rbx
    r10 = v3337;

    // 0x180e73cdc: mov rsi, rdx
    rsi = v4021;

    // 0x180e73cdf: mov r9, rdx
    r9 = v4021;

    // 0x180e73ce9: sub rsi, rdx
    rsi = t13;

    // 0x180e73cec: add rcx, rsi
    rcx = t14;

    // 0x180e73cfd: add r8, rcx
    r8 = t15;

    // 0x180e73d0d: add rcx, rsi
    rcx = t16;

    // 0x180e73d1a: add r11, rcx
    r11 = t17;

    // 0x180e73d24: sub r9, r12
    r9 = t18;

    // 0x180e73d34: add rcx, r9
    rcx = t19;

    // 0x180e73d41: add r14, rcx
    r14 = t20;

    // 0x180e73d44: mov rsi, rdx
    rsi = v4105;

    // 0x180e73d4a: imul r14, rdi
    r14 = v4200;

    // 0x180e73d4e: add r14, r12
    r14 = t21;

    // 0x180e73d51: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3307;

    // 0x180e73d55: imul r14, rdx
    r14 = v4222;

    // 0x180e73d66: mov rcx, r13
    rcx = v3906;

    // 0x180e73d69: sub rcx, rsi
    rcx = t22;

    // 0x180e73d6c: add r15, rcx
    r15 = t23;

    // 0x180e73d6f: sub r15, r14
    r15 = t24;

    // 0x180e73d7c: add r13, r15
    r13 = t25;

    // 0x180e73d7f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3275;

    // 0x180e73d87: mov r15, rsi
    r15 = v4208;

    // 0x180e73d92: mov r8, rbx
    r8 = v4281;

    // 0x180e73d9d: mov rbx, r15
    rbx = v4287;

    // 0x180e73dc5: add r14, rbx
    r14 = t26;

    // 0x180e73dde: add r11, r9
    r11 = t27;

    // 0x180e73deb: add r9, r11
    r9 = t28;

    // 0x180e73dee: imul r9, rdi
    r9 = v4397;

    // 0x180e73df2: add r9, r12
    r9 = t29;

    // 0x180e73df5: imul r9, rdx
    r9 = v4409;

    // 0x180e73e06: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4107;

    // 0x180e73e0a: add rdx, rdi
    rdx = t30;

    // 0x180e73e0d: sub rdx, r9
    rdx = t31;

    // 0x180e73e1a: add r11, rdx
    r11 = t32;

    // 0x180e73e1d: add r9, rbx
    r9 = t33;

    // 0x180e73e39: add rdx, rcx
    rdx = t34;

    // 0x180e73e46: add r9, rdx
    r9 = t35;

    // 0x180e73e5e: add rdx, rdi
    rdx = t36;

    // 0x180e73e6b: add r9, rdx
    r9 = t37;

    // 0x180e73e7b: add rdx, rcx
    rdx = t38;

    // 0x180e73e88: add r11, rdx
    r11 = t39;

    // 0x180e73e8b: mov r14, r8
    r14 = v4295;

    // 0x180e73eab: add r11, rcx
    r11 = t40;

    // 0x180e73eb8: mov r13, rsi
    r13 = v4289;

    // 0x180e73ebb: xor r13, r15
    r13 = v4615;

    // 0x180e73ec2: mov rcx, r13
    rcx = v4626;

    // 0x180e73ec9: mov r9, r13
    r9 = v4626;

    // 0x180e73edd: add rdx, r11
    rdx = t41;

    // 0x180e73ef1: mov r15, rsi
    r15 = v4289;

    // 0x180e73ef4: xor r15, r11
    r15 = v4676;

    // 0x180e73efb: mov rcx, r15
    rcx = v4687;

    // 0x180e73f02: mov r13, r15
    r13 = v4687;

    // 0x180e73f20: mov r8, rsi
    r8 = v4289;

    // 0x180e73f23: xor r8, r15
    r8 = v4734;

    // 0x180e73f2a: mov rcx, r8
    rcx = v4745;

    // 0x180e73f31: mov r11, r8
    r11 = v4745;

    // 0x180e73f5c: xor rsi, r8
    rsi = v4801;

    // 0x180e73f63: mov rcx, rsi
    rcx = v4810;

    // 0x180e73f6a: mov r15, rsi
    r15 = v4810;

    // 0x180e73f81: or rcx, rax
    rcx = v4776;

    // 0x180e73f9b: mov r15, r14
    r15 = v4579;

    // 0x180e73fa2: or rax, rcx
    rax = v4848;

    // 0x180e73fba: mov r13, r10
    r13 = v4049;

    // 0x180e73fc0: add rax, rdi
    rax = t42;

    // 0x180e73fcd: mov r8, qword ptr [rbp - 0x80]
    r8 = v2792;

    // 0x180e73fd1: xor r8, rdi
    r8 = v4920;

    // 0x180e73fd8: mov rcx, r8
    rcx = v4931;

    // 0x180e73fdf: mov rdx, r8
    rdx = v4931;

    // 0x180e73ff3: add rsi, rax
    rsi = t43;

    // 0x180e7400b: mov r8, qword ptr [rbp - 0x20]
    r8 = v2841;

    // 0x180e7400f: xor r8, rax
    r8 = v4988;

    // 0x180e74016: mov rcx, r8
    rcx = v4999;

    // 0x180e7401d: mov rdi, r8
    rdi = v4999;

    // 0x180e7404b: mov r12, qword ptr [rbp - 0x70]
    r12 = v3307;

    // 0x180e74060: sub rax, rcx
    rax = v5093;

    // 0x180e74063: imul rax, rdx
    rax = v5095;

    // 0x180e74067: add rax, rcx
    rax = v5103;

    // 0x180e74084: mov r14, qword ptr [rbp - 0x40]
    r14 = v4470;

    // 0x180e74088: mov r9, r14
    r9 = v5135;

    // 0x180e7408b: xor r9, r8
    r9 = v5133;

    // 0x180e74092: mov rcx, r9
    rcx = v5146;

    // 0x180e74099: mov rdi, r9
    rdi = v5146;

    // 0x180e740b0: mov r11, r14
    r11 = v5135;

    // 0x180e740b3: xor r11, r10
    r11 = v5182;

    // 0x180e740ba: mov rcx, r11
    rcx = v5193;

    // 0x180e740c1: mov r9, r11
    r9 = v5193;

    // 0x180e740e3: mov r10, r14
    r10 = v5135;

    // 0x180e740e6: xor r10, r8
    r10 = v5244;

    // 0x180e740ed: mov rcx, r10
    rcx = v5255;

    // 0x180e740f4: mov r11, r10
    r11 = v5255;

    // 0x180e74126: mov r8, qword ptr [rbp - 0x10]
    r8 = v3232;

    // 0x180e74131: imul rdx, r8
    rdx = v5125;

    // 0x180e7414d: mov r10, r14
    r10 = v5135;

    // 0x180e74150: xor r10, r9
    r10 = v5368;

    // 0x180e74157: mov rcx, r10
    rcx = v5379;

    // 0x180e7415e: mov r11, r10
    r11 = v5379;

    // 0x180e7419a: mov r11, r9
    r11 = v5459;

    // 0x180e741ab: mov r9, r14
    r9 = v5135;

    // 0x180e741ae: xor r9, r8
    r9 = v5479;

    // 0x180e741b5: mov rcx, r9
    rcx = v5490;

    // 0x180e741bc: mov r10, r9
    r10 = v5490;

    // 0x180e741f1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4297;

    // 0x180e741f5: mov r9, rbx
    r9 = v5569;

    // 0x180e741f8: xor r9, rdi
    r9 = v5567;

    // 0x180e741ff: mov rcx, r9
    rcx = v5580;

    // 0x180e74206: mov r8, r9
    r8 = v5580;

    // 0x180e74210: add rax, rdx
    rax = v5537;

    // 0x180e74224: mov rdi, rbx
    rdi = v5569;

    // 0x180e74227: xor rdi, rdx
    rdi = v5628;

    // 0x180e7422e: mov rcx, rdi
    rcx = v5639;

    // 0x180e74235: mov r9, rdi
    r9 = v5639;

    // 0x180e74249: mov r11, r15
    r11 = v4882;

    // 0x180e7428f: mov r9, rbx
    r9 = v5569;

    // 0x180e74292: xor r9, rdx
    r9 = v5752;

    // 0x180e74299: mov rcx, r9
    rcx = v5763;

    // 0x180e742a0: mov r10, r9
    r10 = v5763;

    // 0x180e742c6: mov r12, rdx
    r12 = v5827;

    // 0x180e742da: mov r9, rbx
    r9 = v5569;

    // 0x180e742dd: xor r9, rdx
    r9 = v5842;

    // 0x180e742e4: mov rcx, r9
    rcx = v5853;

    // 0x180e742eb: mov r10, r9
    r10 = v5853;

    // 0x180e7433f: mov rsi, rbx
    rsi = v5569;

    // 0x180e74342: xor rsi, rdx
    rsi = v5959;

    // 0x180e74349: mov rcx, rsi
    rcx = v5970;

    // 0x180e74350: mov r10, rsi
    r10 = v5970;

    // 0x180e74367: sub r10, rdi
    r10 = v6017;

    // 0x180e74386: mov r11, rdx
    r11 = v6045;

    // 0x180e74389: xor r11, r10
    r11 = v6052;

    // 0x180e74390: mov rcx, r11
    rcx = v6063;

    // 0x180e74397: mov r8, r11
    r8 = v6063;

    // 0x180e7439e: shr r8, cl
    r8 = v6078;

    // 0x180e743ab: mov r15, rdx
    r15 = v6045;

    // 0x180e743ae: xor r15, rbx
    r15 = v6092;

    // 0x180e743b5: mov rcx, r15
    rcx = v6103;

    // 0x180e743bc: mov r13, r15
    r13 = v6103;

    // 0x180e74404: mov r11, rdx
    r11 = v6045;

    // 0x180e74407: xor r11, r10
    r11 = v6204;

    // 0x180e7440e: mov rcx, r11
    rcx = v6215;

    // 0x180e74415: mov rbx, r11
    rbx = v6215;

    // 0x180e74447: mov rbx, rdx
    rbx = v6045;

    // 0x180e7444a: xor rbx, r11
    rbx = v6281;

    // 0x180e74451: mov rcx, rbx
    rcx = v6292;

    // 0x180e74458: mov r13, rbx
    r13 = v6292;

    // 0x180e7448b: mov rbx, rcx
    rbx = v6367;

    // 0x180e7449c: mov r10, rdx
    r10 = v6045;

    // 0x180e7449f: xor r10, r9
    r10 = v6387;

    // 0x180e744a6: mov rcx, r10
    rcx = v6398;

    // 0x180e744ad: mov r11, r10
    r11 = v6398;

    // 0x180e744c4: sub r11, rdi
    r11 = v6445;

    // 0x180e744c7: sub r11, rsi
    r11 = v6453;

    // 0x180e744de: add rax, rdi
    rax = v6479;

    // 0x180e744e1: add rax, rsi
    rax = v6487;

    // 0x180e744f5: add rsi, rcx
    rsi = v6505;

    // 0x180e74509: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4049;

    // 0x180e74510: mov r13, qword ptr [rbp - 0x38]
    r13 = v3854;

    // 0x180e74514: sub rax, r13
    rax = t44;

    // 0x180e74521: add rsi, rax
    rsi = t45;

    // 0x180e7453b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2805;

    // 0x180e7453f: add r11, rdi
    r11 = t46;

    // 0x180e74542: add r11, rax
    r11 = t47;

    // 0x180e74545: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5075;

    // 0x180e74549: mov rax, rbx
    rax = v6596;

    // 0x180e7454c: imul rax, rsi
    rax = v6559;

    // 0x180e74550: add r13, rax
    r13 = t48;

    // 0x180e7455f: and ecx, r11d
    rcx = t49;

    // 0x180e74562: sub rcx, r13
    rcx = t50;

    // 0x180e74565: mov r15, qword ptr [rbp - 0x10]
    r15 = v5326;

    // 0x180e74569: imul rcx, r15
    rcx = v6635;

    // 0x180e7456d: sub rsi, rax
    rsi = t51;

    // 0x180e74570: sub rsi, rcx
    rsi = t52;

    // 0x180e74573: mov r14, qword ptr [rbp - 0x18]
    r14 = v5459;

    // 0x180e7457b: add rsi, rcx
    rsi = v6645;

    // 0x180e7457e: add r13, rsi
    r13 = t53;

    // 0x180e74581: add rsi, rax
    rsi = t54;

    // 0x180e7458e: mov r9, rdx
    r9 = v6045;

    // 0x180e74591: xor r9, rax
    r9 = v6695;

    // 0x180e74598: mov rcx, r9
    rcx = v6706;

    // 0x180e7459f: mov r8, r9
    r8 = v6706;

    // 0x180e745b6: xor rdx, r10
    rdx = v6742;

    // 0x180e745bd: mov rcx, rdx
    rcx = v6751;

    // 0x180e745c4: mov r9, rdx
    r9 = v6751;

    // 0x180e745dc: mov rcx, r9
    rcx = v6795;

    // 0x180e745df: mov r9, qword ptr [rbp - 0x48]
    r9 = v6156;

    // 0x180e745e3: or r9, qword ptr [rbp - 0x50]
    r9 = v5700;

    // 0x180e745e7: neg rsi
    rsi = t55;

    // 0x180e745ff: mov r12, rcx
    r12 = v6802;

    // 0x180e74609: sub rax, r13
    rax = t56;

    // 0x180e7460c: sub rax, rsi
    rax = v6858;

    // 0x180e74619: add rdx, rax
    rdx = t57;

    // 0x180e74621: add rdx, r13
    rdx = v6679;

    // 0x180e74624: add rdx, rsi
    rdx = v6888;

    // 0x180e7462e: mov rax, rdi
    rax = v6578;

    // 0x180e74631: mov r8, qword ptr [rbp - 0x100]
    r8 = v3867;

    // 0x180e74638: sub rax, r8
    rax = t58;

    // 0x180e74645: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4049;

    // 0x180e7464c: add rdx, rax
    rdx = t59;

    // 0x180e74659: add rdi, rdx
    rdi = t60;

    // 0x180e7466a: mov r10, qword ptr [rbp - 0x40]
    r10 = v4470;

    // 0x180e7468c: add rsi, r10
    rsi = v6998;

    // 0x180e7468f: mov rdx, rsi
    rdx = v7000;

    // 0x180e74692: sub rsi, rax
    rsi = v7000;

    // 0x180e74695: mov rax, rdi
    rax = v6948;

    // 0x180e74698: imul rax, rbx
    rax = v7018;

    // 0x180e7469c: add r8, rax
    r8 = t61;

    // 0x180e7469f: mov rcx, r8
    rcx = v7024;

    // 0x180e746ac: mov rbx, r10
    rbx = v6967;

    // 0x180e746b5: mov r13, r10
    r13 = v6967;

    // 0x180e746e5: mov rdx, r13
    rdx = v7129;

    // 0x180e746e8: sub rdx, rcx
    rdx = t62;

    // 0x180e746eb: imul rdx, r15
    rdx = v7138;

    // 0x180e746ef: sub rdi, rax
    rdi = t63;

    // 0x180e746f2: sub rdi, rdx
    rdi = t64;

    // 0x180e746f9: add rdi, rdx
    rdi = v7146;

    // 0x180e746fc: add rcx, rdi
    rcx = t65;

    // 0x180e746ff: add rdi, rax
    rdi = t66;

    // 0x180e74702: neg rdi
    rdi = t67;

    // 0x180e74709: add rdi, rcx
    rdi = v7178;

    // 0x180e74732: mov r9, qword ptr [rbp - 0x60]
    r9 = v2805;

    // 0x180e74736: lea r8d, [rcx + r9]
    r8 = t68;

    // 0x180e7473a: and r8d, r15d
    r8 = t69;

    // 0x180e7473d: mov r12, r9
    r12 = v7244;

    // 0x180e74740: shr r12, 0x1a
    r12 = t70;

    // 0x180e74744: mov rax, rcx
    rax = v7225;

    // 0x180e74756: seta r14b
    r14 = t71;

    // 0x180e7475a: lea ebx, [r14 + r12]
    rbx = t72;

    // 0x180e7475e: add eax, ebx
    rax = t73;

    // 0x180e74760: mov edx, eax
    rdx = t73;

    // 0x180e74762: shl rax, 0x1a
    rax = t74;

    // 0x180e74766: or r8, rax
    r8 = t75;

    // 0x180e74769: and edx, r15d
    rdx = t76;

    // 0x180e7476c: mov r10, r9
    r10 = v7244;

    // 0x180e7476f: shr r10, 0x34
    r10 = t77;

    // 0x180e74777: add ecx, r10d
    rcx = t78;

    // 0x180e7477e: seta al
    rax = t79;

    // 0x180e74789: sete dl
    rdx = t80;

    // 0x180e7478c: and edx, r14d
    rdx = t81;

    // 0x180e7478f: or edx, eax
    rdx = t82;

    // 0x180e74791: add edx, ecx
    rdx = t83;

    // 0x180e74793: shl rdx, 0x34
    rdx = t84;

    // 0x180e747a1: and r8, rax
    r8 = t85;

    // 0x180e747a4: sub r8, rdi
    r8 = t86;

    // 0x180e747a7: add r8, rdx
    r8 = t87;

    // 0x180e747af: add r8, rdi
    r8 = v7206;

    // 0x180e747b6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3880;

    // 0x180e747bd: mov r8, qword ptr [rbp - 0x30]
    r8 = v4060;

    // 0x180e747c1: sub r8, rdx
    r8 = t88;

    // 0x180e747c4: mov rax, qword ptr [rbp - 0x58]
    rax = v4049;

    // 0x180e747d0: shr r11, cl
    r11 = t89;

    // 0x180e747d3: mov rax, qword ptr [rbp - 0x20]
    rax = v5075;

    // 0x180e747d7: imul rax, r8
    rax = v7479;

    // 0x180e747db: add rdx, rax
    rdx = t90;

    // 0x180e747de: sub r11, rdx
    r11 = t91;

    // 0x180e747e1: imul r11, qword ptr [rbp - 0x10]
    r11 = v7527;

    // 0x180e747e6: add rdx, r11
    rdx = t92;

    // 0x180e747e9: add r11, rax
    r11 = t93;

    // 0x180e747ec: sub r8, r11
    r8 = t94;

    // 0x180e747f4: add rdx, r8
    rdx = v7539;

    // 0x180e747f7: add r8, r11
    r8 = v7547;

    // 0x180e74804: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6802;

    // 0x180e7481b: neg r8
    r8 = t95;

    // 0x180e7481e: mov r14, r8
    r14 = v7604;

    // 0x180e74826: add rdx, r14
    rdx = v7567;

    // 0x180e7482e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2805;

    // 0x180e74832: lea edi, [rax + rcx]
    rdi = t96;

    // 0x180e74835: and edi, r15d
    rdi = t97;

    // 0x180e74838: mov r11, rax
    r11 = v7596;

    // 0x180e74849: seta cl
    rcx = t98;

    // 0x180e7484c: add r12d, ecx
    r12 = t99;

    // 0x180e7484f: add r11d, r12d
    r11 = t100;

    // 0x180e74852: mov esi, r11d
    rsi = t100;

    // 0x180e74855: shl r11, 0x1a
    r11 = t101;

    // 0x180e74859: or rdi, r11
    rdi = t102;

    // 0x180e74860: add eax, r10d
    rax = t103;

    // 0x180e74863: and esi, r15d
    rsi = t104;

    // 0x180e7486b: seta r10b
    r10 = t105;

    // 0x180e74878: sete sil
    rsi = t106;

    // 0x180e7487c: and esi, ecx
    rsi = t107;

    // 0x180e7487e: or esi, r10d
    rsi = t108;

    // 0x180e74881: add esi, eax
    rsi = t109;

    // 0x180e74883: shl rsi, 0x34
    rsi = t110;

    // 0x180e74891: and rdi, rax
    rdi = t111;

    // 0x180e74894: add rdi, rsi
    rdi = t112;

    // 0x180e74897: sub r8, qword ptr [rbp - 0x98]
    r8 = t113;

    // 0x180e7489e: sub r8, r14
    r8 = v7823;

    // 0x180e748a1: add r8, rdi
    r8 = t114;

    // 0x180e748a4: mov r12, qword ptr [rbp - 0x28]
    r12 = v6367;

    // 0x180e748ac: add r8, rdx
    r8 = v7618;

    // 0x180e748b3: mov rax, qword ptr [rbp - 0x20]
    rax = v5075;

    // 0x180e748b7: or rax, qword ptr [rbp - 0x78]
    rax = v7872;

    // 0x180e748bf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6806;

    // 0x180e748c3: or rax, rsi
    rax = v7881;

    // 0x180e748c6: or rax, r12
    rax = v7890;

    // 0x180e748c9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5459;

    // 0x180e748cd: or rax, rdx
    rax = v7897;

    // 0x180e748da: imul rcx, rax
    rcx = v7913;

    // 0x180e748eb: imul rax, qword ptr [rbp - 0x118]
    rax = v3893;

    // 0x180e748f3: mov r14, qword ptr [rbp - 0x138]
    r14 = v3100;

    // 0x180e748fa: or r14, qword ptr [rbp - 0xb0]
    r14 = v3339;

    // 0x180e74901: or r14, qword ptr [rbp - 0x150]
    r14 = v2977;

    // 0x180e74908: or r14, qword ptr [rbp - 0x130]
    r14 = v3206;

    // 0x180e7490f: or r14, rsi
    r14 = v7888;

    // 0x180e74912: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3906;

    // 0x180e74919: sub rcx, r13
    rcx = t115;

    // 0x180e7491c: or r14, r12
    r14 = v7847;

    // 0x180e7491f: or r14, rdx
    r14 = v7904;

    // 0x180e74926: add r14, r13
    r14 = v7129;

    // 0x180e74945: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5935;

    // 0x180e7499d: or rcx, r11
    rcx = v8170;

    // 0x180e749e9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180e749ed: sub rcx, rdx
    rcx = v8305;

    // 0x180e749f0: add rcx, rdi
    rcx = v8312;

    // 0x180e749f3: mov r11, r12
    r11 = v7847;

    // 0x180e749fa: add rcx, rdx
    rcx = v8319;

    // 0x180e749fd: mov r8, qword ptr [rbp - 0x120]
    r8 = v3932;

    // 0x180e74a15: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3919;

    // 0x180e74a2f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3275;

    // 0x180e74a33: mov r9, qword ptr [rbp - 0x58]
    r9 = v4049;

    // 0x180e74a42: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5827;

    // 0x180e74a56: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5435;

    // 0x180e74a64: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x180e74a6b: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6517;

    // 0x180e74a76: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6896;

    // 0x180e74a82: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7456;

    // 0x180e74a8b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7853;

    // 0x180e74aaf: setne al
    rax = t116;

    // 0x180e74ab2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3339;

    // 0x180e74ab9: or al, cl
    rax = t116;

    // 0x180e74abb: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6976;

    // 0x180e74af0: mov rax, r8
    rax = v8609;

    // 0x180e74afa: add rdx, rdi
    rdx = v8623;

    // 0x180e74afd: add rax, qword ptr [rbp - 0x140]
    rax = v3455;

    // 0x180e74b25: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3841;

    // 0x180e74b2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v5700;

    // 0x180e74b41: add rcx, rax
    rcx = v8691;

    // 0x180e74b7a: add rax, rcx
    rax = v8739;

    // 0x180e74b7d: imul rax, qword ptr [rbp - 0x20]
    rax = v8741;

    // 0x180e74b92: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8763;

    // 0x180e74bac: sub rcx, rsi
    rcx = v8775;

    // 0x180e74bc0: sub rcx, rdi
    rcx = v8797;

    // 0x180e74bd5: sub rcx, r8
    rcx = v8819;

    // 0x180e74bd8: mov r9, r8
    r9 = v8837;

    // 0x180e74bf6: add rax, rsi
    rax = v8873;

    // 0x180e74bf9: add rax, rdi
    rax = v8881;

    // 0x180e74bfc: add rax, r9
    rax = v8889;

    // 0x180e74bff: add rax, r8
    rax = v8897;

    // 0x180e74c19: pop rbp
    rbp = v2057;

    // 0x1803db40e: mov rsp, r12
    rsp = v8443;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8458;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8471;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8484;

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
    rbx = v7929;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7991;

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
    rax = v8343;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800102c9: mov rsi, rdx
    rsi = v8973;

    // 0x1800102cc: mov rdi, rcx
    rdi = v8971;

    // 0x1800102d9: mov r15, rcx
    r15 = v8971;

    // 0x1800102dc: imul r15, rax
    r15 = t117;

    // 0x1800102e0: mov rdx, r15
    rdx = v9135;

    // 0x1800102e3: shr rdx, 0x20
    rdx = t118;

    // 0x1800102e7: mov rcx, r15
    rcx = v9135;

    // 0x1800102ea: shr rcx, 0x3c
    rcx = t119;

    // 0x1800102ee: shr rdx, cl
    rdx = t120;

    // 0x1800102f1: shl rsi, 7
    rsi = t121;

    // 0x1800102f5: or rsi, r8
    rsi = t122;

    // 0x180010431: pop rbx
    rbx = v8991;

    // 0x180010432: pop rdi
    rdi = v8957;

    // 0x180010433: pop rsi
    rsi = v8999;

    // 0x180010434: pop r12
    r12 = v8993;

    // 0x180010436: pop r13
    r13 = v9003;

    // 0x180010438: pop r14
    r14 = v8983;

    // 0x18001043a: pop r15
    r15 = v8979;

    // 0x180390143: pop rax
    rax = v9131;

    // 0x18039025e: pop rbx
    rbx = v9197;

    // 0x18039025f: pop rax
    rax = v9283;

    // 0x1803901b4: pop rax
    rax = v9410;

    // 0x1800e146b: mov rax, qword ptr [r12]
    rax = v9837;

    // 0x180e4223a: mov rbp, rsp
    rbp = v9963;

    // 0x180e42244: mov rax, qword ptr [r12]
    rax = v9870;

    // 0x180e4224f: mov rax, qword ptr [r12 + 8]
    rax = v9200;

    // 0x180e42258: mov rax, qword ptr [r12 + 0x38]
    rax = v8963;

    // 0x180e42264: mov r10, qword ptr [r12 + 0x178]
    r10 = v9013;

    // 0x180e4226c: mov r11, qword ptr [r12 + 0x1ac]
    r11 = v9924;

    // 0x180e422b3: sub rcx, r10
    rcx = t123;

    // 0x180e422ba: sub rcx, rax
    rcx = t124;

    // 0x180e422c7: add rdx, rcx
    rdx = t125;

    // 0x180e422ca: mov rcx, qword ptr [r12 + 0x50]
    rcx = v9394;

    // 0x180e422da: add rax, r10
    rax = t126;

    // 0x180e422dd: add rax, rdx
    rax = v10137;

    // 0x180e422e0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v9150;

    // 0x180e422ec: mov rcx, qword ptr [r12 + 0x80]
    rcx = v9157;

    // 0x180e422fb: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8985;

    // 0x180e4230a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v9203;

    // 0x180e42319: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9571;

    // 0x180e42334: mov rcx, qword ptr [r12 + 0x19c]
    rcx = v9896;

    // 0x180e42343: mov rcx, qword ptr [r12 + 0x1a4]
    rcx = v9909;

    // 0x180e42367: mov rsi, r9
    rsi = v10259;

    // 0x180e4236a: xor rsi, rax
    rsi = v10261;

    // 0x180e42371: mov rcx, rsi
    rcx = v10272;

    // 0x180e42378: mov rdx, rsi
    rdx = v10272;

    // 0x180e42393: mov rdi, r9
    rdi = v10259;

    // 0x180e42396: xor rdi, rsi
    rdi = v10312;

    // 0x180e4239d: mov rcx, rdi
    rcx = v10323;

    // 0x180e423a4: mov rax, rdi
    rax = v10323;

    // 0x180e423c2: mov rdi, r9
    rdi = v10259;

    // 0x180e423c5: xor rdi, rsi
    rdi = v10370;

    // 0x180e423cc: mov rcx, rdi
    rcx = v10381;

    // 0x180e423d3: mov r8, rdi
    r8 = v10381;

    // 0x180e423da: shr r8, cl
    r8 = v10396;

    // 0x180e4240e: mov rdi, r9
    rdi = v10259;

    // 0x180e42411: xor rdi, rsi
    rdi = v10453;

    // 0x180e42418: mov rcx, rdi
    rcx = v10464;

    // 0x180e4241f: mov r8, rdi
    r8 = v10464;

    // 0x180e4244a: mov rdi, r11
    rdi = v10026;

    // 0x180e42462: sub rdx, r10
    rdx = t127;

    // 0x180e42465: mov r12, rdx
    r12 = v10555;

    // 0x180e42483: mov rdx, r9
    rdx = v10259;

    // 0x180e42486: mov r14, r9
    r14 = v10259;

    // 0x180e4249a: mov rcx, r9
    rcx = v10259;

    // 0x180e424b3: sub r9, rdx
    r9 = v10645;

    // 0x180e424d2: mov r9, rdx
    r9 = v10606;

    // 0x180e424d5: mov r13, rdx
    r13 = v10606;

    // 0x180e42500: lea rax, [r8 + r12]
    rax = t128;

    // 0x180e42504: imul rax, rcx
    rax = v10806;

    // 0x180e42508: add r8, qword ptr [rbp - 0x10]
    r8 = t129;

    // 0x180e4250c: sub r8, rax
    r8 = t130;

    // 0x180e4250f: add rsi, r10
    rsi = t131;

    // 0x180e42512: add rsi, rax
    rsi = t132;

    // 0x180e4251a: add rsi, r8
    rsi = v10836;

    // 0x180e42527: mov rdi, qword ptr [rax + rsi]
    rdi = v5435;

    // 0x180e4252f: mov rax, rdi
    rax = v10858;

    // 0x180e4255c: mov r12, rdx
    r12 = v10606;

    // 0x180e42562: mov rsi, r12
    rsi = v10938;

    // 0x180e42569: mov r8, rsi
    r8 = v10947;

    // 0x180e4256c: sub r8, r12
    r8 = v10954;

    // 0x180e4256f: sub r8, r12
    r8 = v10956;

    // 0x180e42572: mov rdx, r11
    rdx = v10619;

    // 0x180e42579: mov rcx, r11
    rcx = v10619;

    // 0x180e4257c: sub rcx, rdx
    rcx = v10981;

    // 0x180e4257f: sub rcx, rdx
    rcx = v10983;

    // 0x180e42582: mov rax, rcx
    rax = v10991;

    // 0x180e42589: sub rsi, r12
    rsi = v10947;

    // 0x180e4258c: mov rbx, rsi
    rbx = v11008;

    // 0x180e42593: add rbx, r8
    rbx = v10964;

    // 0x180e42596: mov r15, rbx
    r15 = v11025;

    // 0x180e42599: add rbx, rax
    rbx = v11001;

    // 0x180e4259f: mov r9, r10
    r9 = v11043;

    // 0x180e425a6: sub r9, r10
    r9 = v11052;

    // 0x180e425a9: sub r9, r10
    r9 = v11059;

    // 0x180e425ac: sub r11, rdx
    r11 = v10619;

    // 0x180e425ba: sub rax, r14
    rax = v11094;

    // 0x180e425bd: add r11, rsi
    r11 = v11008;

    // 0x180e425c4: add r11, rsi
    r11 = v11112;

    // 0x180e425cb: add r11, rcx
    r11 = v11127;

    // 0x180e425ce: add r11, r9
    r11 = v11067;

    // 0x180e425d1: mov rcx, r13
    rcx = v10720;

    // 0x180e425de: sub r11, rcx
    r11 = v11142;

    // 0x180e425eb: mov r14, rdi
    r14 = v10927;

    // 0x180e42602: mov rcx, rbx
    rcx = v11035;

    // 0x180e4260e: add rbx, r9
    rbx = v11215;

    // 0x180e42631: mov rsi, rdx
    rsi = v10974;

    // 0x180e42646: add rsi, r12
    rsi = v11289;

    // 0x180e426a6: or r11, rcx
    r11 = v11208;

    // 0x180e426b3: mov r15, r11
    r15 = v11506;

    // 0x180e426b6: xor r15, rdi
    r15 = v11513;

    // 0x180e426bd: mov rcx, r15
    rcx = v11524;

    // 0x180e426c4: mov rax, r15
    rax = v11524;

    // 0x180e426cb: shr rax, cl
    rax = v11539;

    // 0x180e426d8: mov rdx, r11
    rdx = v11506;

    // 0x180e426db: xor rdx, r10
    rdx = v11553;

    // 0x180e426e2: mov rcx, rdx
    rcx = v11564;

    // 0x180e426e9: mov r8, rdx
    r8 = v11564;

    // 0x180e4271b: mov rdi, r11
    rdi = v11506;

    // 0x180e4271e: xor rdi, rax
    rdi = v11631;

    // 0x180e42725: mov rcx, rdi
    rcx = v11642;

    // 0x180e4272c: mov r10, rdi
    r10 = v11642;

    // 0x180e4275a: xor r11, rdx
    r11 = v11705;

    // 0x180e42761: mov rcx, r11
    rcx = v11714;

    // 0x180e42768: mov rdi, r11
    rdi = v11714;

    // 0x180e4276f: shr rdi, cl
    rdi = v11729;

    // 0x180e427a0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v10793;

    // 0x180e427af: imul rax, r13
    rax = v11176;

    // 0x180e427b3: mov rsi, rax
    rsi = v11828;

    // 0x180e427c4: mov r10, qword ptr [rbp - 0x20]
    r10 = v10026;

    // 0x180e427cb: mov r11, qword ptr [rbp - 0x18]
    r11 = v10555;

    // 0x180e427cf: sub r11, r8
    r11 = t133;

    // 0x180e427dc: add r11, rcx
    r11 = t134;

    // 0x180e427df: mov rax, r9
    rax = v11815;

    // 0x180e427e2: imul rax, r11
    rax = v11868;

    // 0x180e427e6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10083;

    // 0x180e427ea: sub rdi, rax
    rdi = t135;

    // 0x180e427ed: sub rdi, r8
    rdi = t136;

    // 0x180e427f0: add rdi, rcx
    rdi = t137;

    // 0x180e42800: mov rbx, qword ptr [rbp - 8]
    rbx = v10068;

    // 0x180e42827: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9998;

    // 0x180e42832: sub rcx, rdx
    rcx = t138;

    // 0x180e42835: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10218;

    // 0x180e42849: add rdx, r11
    rdx = v11868;

    // 0x180e4284c: sub rdx, rdi
    rdx = v12016;

    // 0x180e4284f: sub rdx, rax
    rdx = t139;

    // 0x180e42852: add r8, qword ptr [rbp - 0x58]
    r8 = t140;

    // 0x180e42856: add r8, rax
    r8 = t141;

    // 0x180e42859: add r8, rdi
    r8 = v12048;

    // 0x180e42860: add r8, rdx
    r8 = v12056;

    // 0x180e42871: mov r15, qword ptr [rbp - 0x40]
    r15 = v10244;

    // 0x180e42875: mov rsi, r15
    rsi = v12089;

    // 0x180e4287f: mov rcx, rsi
    rcx = v12100;

    // 0x180e42886: mov rax, rsi
    rax = v12100;

    // 0x180e4289a: mov r8, r15
    r8 = v12089;

    // 0x180e428a4: mov rcx, r8
    rcx = v12140;

    // 0x180e428ab: mov r14, r8
    r14 = v12140;

    // 0x180e428dd: mov rsi, r15
    rsi = v12089;

    // 0x180e428e7: mov rcx, rsi
    rcx = v12218;

    // 0x180e428ee: mov rdi, rsi
    rdi = v12218;

    // 0x180e42919: mov rdi, r15
    rdi = v12089;

    // 0x180e42923: mov rcx, rdi
    rcx = v12285;

    // 0x180e4292a: mov r8, rdi
    r8 = v12285;

    // 0x180e42958: mov rdi, r9
    rdi = v11815;

    // 0x180e4295b: mov r11, r9
    r11 = v11815;

    // 0x180e4295e: imul r11, rdx
    r11 = v12348;

    // 0x180e42983: imul r9, rdi
    r9 = v12393;

    // 0x180e42998: mov rdi, rdx
    rdi = v12409;

    // 0x180e429b2: mov rax, qword ptr [rbp - 0xe0]
    rax = v10205;

    // 0x180e429b9: mov rbx, rax
    rbx = v12437;

    // 0x180e429c3: mov rcx, rbx
    rcx = v12448;

    // 0x180e429ca: mov r10, rbx
    r10 = v12448;

    // 0x180e429d1: shr r10, cl
    r10 = v12463;

    // 0x180e429e5: mov r12, rax
    r12 = v12437;

    // 0x180e429ef: mov rcx, r12
    rcx = v12499;

    // 0x180e429f6: mov r8, r12
    r8 = v12499;

    // 0x180e42a21: mov r13, rax
    r13 = v12437;

    // 0x180e42a2b: mov rcx, r13
    rcx = v12566;

    // 0x180e42a32: mov r10, r13
    r10 = v12566;

    // 0x180e42a57: mov rcx, rax
    rcx = v12622;

    // 0x180e42a5e: mov r13, rax
    r13 = v12622;

    // 0x180e42a9d: mov rsi, rax
    rsi = v12712;

    // 0x180e42ab5: mov rcx, r15
    rcx = v12741;

    // 0x180e42abc: mov rdx, r15
    rdx = v12741;

    // 0x180e42acd: mov rax, qword ptr [rbp - 0xf0]
    rax = v10231;

    // 0x180e42ae6: mov r10, rax
    r10 = v12790;

    // 0x180e42ae9: mov r15, rax
    r15 = v12790;

    // 0x180e42af3: mov rcx, r10
    rcx = v12811;

    // 0x180e42afa: mov rax, r10
    rax = v12811;

    // 0x180e42b1c: mov r14, r15
    r14 = v12802;

    // 0x180e42b26: mov rcx, r14
    rcx = v12880;

    // 0x180e42b2d: mov r10, r14
    r10 = v12880;

    // 0x180e42b34: shr r10, cl
    r10 = v12895;

    // 0x180e42b58: mov r8, r15
    r8 = v12802;

    // 0x180e42b5b: mov r13, r15
    r13 = v12802;

    // 0x180e42b65: mov rcx, r8
    rcx = v12949;

    // 0x180e42b6c: mov r15, r8
    r15 = v12949;

    // 0x180e42b8d: sub r9, rdi
    r9 = v12395;

    // 0x180e42ba4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10026;

    // 0x180e42bab: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11964;

    // 0x180e42bb2: sub r9, rax
    r9 = v13005;

    // 0x180e42bdf: mov r12, r13
    r12 = v12940;

    // 0x180e42be2: mov rsi, r13
    rsi = v12940;

    // 0x180e42bf3: mov rcx, r12
    rcx = v13116;

    // 0x180e42bfa: mov r13, r12
    r13 = v13116;

    // 0x180e42c20: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10927;

    // 0x180e42c27: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11828;

    // 0x180e42c2f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v11928;

    // 0x180e42c33: mov rdi, qword ptr [rdi + rcx]
    rdi = v5435;

    // 0x180e42c45: mov r15, qword ptr [rbp - 0x70]
    r15 = v12068;

    // 0x180e42c49: mov r13, qword ptr [rcx + r15]
    r13 = v5435;

    // 0x180e42c5a: mov r12, rsi
    r12 = v13096;

    // 0x180e42c64: mov rcx, r12
    rcx = v13227;

    // 0x180e42c6b: mov rsi, r12
    rsi = v13227;

    // 0x180e42c96: sub r9, r8
    r9 = v13048;

    // 0x180e42cad: mov rbx, rdx
    rbx = v13258;

    // 0x180e42cb4: sub r9, rcx
    r9 = v13303;

    // 0x180e42ccb: add r11, qword ptr [rbp - 0x100]
    r11 = v13364;

    // 0x180e42cd2: add r11, rax
    r11 = v13372;

    // 0x180e42cd5: add r11, r8
    r11 = v13380;

    // 0x180e42cd8: add r11, rcx
    r11 = v13388;

    // 0x180e42cf0: add rax, r10
    rax = v13406;

    // 0x180e42cf3: mov r9, rax
    r9 = v13420;

    // 0x180e42d04: mov rax, rdx
    rax = v13441;

    // 0x180e42d39: or rax, rsi
    rax = v13528;

    // 0x180e42d3f: mov rsi, rdx
    rsi = v13542;

    // 0x180e42d6b: or rdx, rdi
    rdx = v13625;

    // 0x180e42d78: mov rsi, r13
    rsi = v13212;

    // 0x180e42d82: mov rcx, rsi
    rcx = v13650;

    // 0x180e42d89: mov rdi, rsi
    rdi = v13650;

    // 0x180e42da0: mov r14, r13
    r14 = v13212;

    // 0x180e42daa: mov rcx, r14
    rcx = v13697;

    // 0x180e42db1: mov rsi, r14
    rsi = v13697;

    // 0x180e42dd3: mov r10, r13
    r10 = v13212;

    // 0x180e42ddd: mov rcx, r10
    rcx = v13759;

    // 0x180e42de4: mov r14, r10
    r14 = v13759;

    // 0x180e42e1f: mov r10, r13
    r10 = v13212;

    // 0x180e42e29: mov rcx, r10
    rcx = v13842;

    // 0x180e42e30: mov r14, r10
    r14 = v13842;

    // 0x180e42e6b: add rdx, rax
    rdx = v13535;

    // 0x180e42e78: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10011;

    // 0x180e42e7f: imul rax, rcx
    rax = t142;

    // 0x180e42e83: sub rax, rdx
    rax = t143;

    // 0x180e42e86: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10793;

    // 0x180e42e8d: imul rax, r11
    rax = v13962;

    // 0x180e42e91: sub rcx, rdx
    rcx = t144;

    // 0x180e42e94: sub rcx, rax
    rcx = t145;

    // 0x180e42e97: mov rsi, rcx
    rsi = v13984;

    // 0x180e42e9a: add rax, rdx
    rax = t146;

    // 0x180e42e9d: or rbx, qword ptr [rbp - 0x38]
    rbx = v13066;

    // 0x180e42ea8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12360;

    // 0x180e42eac: or rcx, qword ptr [rbp - 8]
    rcx = v12712;

    // 0x180e42eb0: or rcx, rbx
    rcx = v14002;

    // 0x180e42eb3: mov rdi, rcx
    rdi = v14029;

    // 0x180e42eb6: or rdi, r12
    rdi = v13414;

    // 0x180e42ebd: add rax, rsi
    rax = v13994;

    // 0x180e42ec0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9833;

    // 0x180e42ece: mov r9, rdx
    r9 = v14057;

    // 0x180e42ef9: mov r10, r8
    r10 = v14107;

    // 0x180e42f02: mov rdx, r13
    rdx = v13212;

    // 0x180e42f34: mov r8, qword ptr [rbp - 0x138]
    r8 = v10153;

    // 0x180e42f3b: sub r8, rdx
    r8 = t147;

    // 0x180e42f3e: mov r10, r11
    r10 = v13970;

    // 0x180e42f41: mov rsi, r11
    rsi = v13970;

    // 0x180e42f44: or rsi, rcx
    rsi = v14233;

    // 0x180e42f47: imul rsi, r8
    rsi = v14223;

    // 0x180e42f4b: mov r8, qword ptr [rbp - 0x60]
    r8 = v9998;

    // 0x180e42f4f: sub r8, rdx
    r8 = t148;

    // 0x180e42f52: add rdx, rsi
    rdx = t149;

    // 0x180e42f55: sub r8, rsi
    r8 = t150;

    // 0x180e42f60: add r8, rdx
    r8 = v14256;

    // 0x180e42f63: mov r11, r9
    r11 = v14081;

    // 0x180e42f6a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11299;

    // 0x180e42f71: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11289;

    // 0x180e42f78: add rdx, rsi
    rdx = v14310;

    // 0x180e42f89: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v11378;

    // 0x180e42f9a: or rsi, rdx
    rsi = v14328;

    // 0x180e42f9d: mov r9, qword ptr [rbp - 0x120]
    r9 = v11450;

    // 0x180e42fa8: add r9, qword ptr [rbp - 0x128]
    r9 = v11353;

    // 0x180e42faf: mov r15, rsi
    r15 = v14360;

    // 0x180e42fbc: mov rbx, rsi
    rbx = v14360;

    // 0x180e42fc6: mov r14, qword ptr [rbp - 0x30]
    r14 = v13924;

    // 0x180e42fca: imul r9, r14
    r9 = v14405;

    // 0x180e42fd8: mov r8, qword ptr [rbp - 0x140]
    r8 = v10166;

    // 0x180e42fdf: imul rdx, r8
    rdx = t151;

    // 0x180e42fe3: mov rsi, r15
    rsi = v14386;

    // 0x180e42fe9: add rdx, rsi
    rdx = t152;

    // 0x180e42fec: imul rdx, r10
    rdx = v14450;

    // 0x180e42ff0: mov r15, r10
    r15 = v14231;

    // 0x180e42ff3: add r8, rsi
    r8 = t153;

    // 0x180e42ff6: sub r8, rdx
    r8 = t154;

    // 0x180e43007: mov r10, qword ptr [rbp - 0x20]
    r10 = v10026;

    // 0x180e43011: sub rcx, rdx
    rcx = t155;

    // 0x180e43014: sub rcx, r8
    rcx = v14503;

    // 0x180e43021: add rsi, rcx
    rsi = t156;

    // 0x180e43027: add r9, rdx
    r9 = t157;

    // 0x180e4302a: add r9, r8
    r9 = v14537;

    // 0x180e43031: add r9, rsi
    r9 = v14545;

    // 0x180e43045: mov rcx, r10
    rcx = v14486;

    // 0x180e43051: mov r9, qword ptr [rbp - 0x80]
    r9 = v13195;

    // 0x180e43058: mov r8, qword ptr [rbp - 0x48]
    r8 = v10858;

    // 0x180e43066: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10179;

    // 0x180e4306d: sub rsi, r9
    rsi = t158;

    // 0x180e43070: lea rcx, [r8 + r9]
    rcx = v14604;

    // 0x180e43074: sub rsi, r8
    rsi = v14634;

    // 0x180e43077: mov r9, r15
    r9 = v14462;

    // 0x180e4307a: or rdi, r15
    rdi = v14462;

    // 0x180e4307d: imul rsi, rdi
    rsi = v14644;

    // 0x180e43081: add rsi, rcx
    rsi = t159;

    // 0x180e4309b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10192;

    // 0x180e430a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10218;

    // 0x180e430b3: mov r12, qword ptr [rbp - 8]
    r12 = v12712;

    // 0x180e430b7: or rax, r12
    rax = v14711;

    // 0x180e430ba: imul rax, rcx
    rax = v14701;

    // 0x180e430ca: mov r13, qword ptr [rbp - 0x38]
    r13 = v13066;

    // 0x180e430d2: add rdi, rsi
    rdi = v14739;

    // 0x180e430d9: sub rcx, rsi
    rcx = v14755;

    // 0x180e430dc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9985;

    // 0x180e430e3: mov rax, qword ptr [rbp - 0x58]
    rax = v10024;

    // 0x180e430e7: sub rax, rsi
    rax = t160;

    // 0x180e430ea: add rax, rdx
    rax = t161;

    // 0x180e430f7: add r11, rax
    r11 = t162;

    // 0x180e430fa: mov rax, rsi
    rax = v14796;

    // 0x180e43100: mov r8, qword ptr [rbp - 0x18]
    r8 = v12360;

    // 0x180e43108: mov rdx, rax
    rdx = v14828;

    // 0x180e4310b: sub rdx, r11
    rdx = v14842;

    // 0x180e4311f: mov rdi, rdx
    rdi = v14844;

    // 0x180e43122: sub rdi, rsi
    rdi = v14866;

    // 0x180e43125: mov r10, rsi
    r10 = v14862;

    // 0x180e43148: sub rdx, r10
    rdx = v14899;

    // 0x180e4314b: sub rdx, rsi
    rdx = v14922;

    // 0x180e4315b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10120;

    // 0x180e43176: sub rax, rdx
    rax = v14950;

    // 0x180e43179: add rsi, rdx
    rsi = v14948;

    // 0x180e43195: sub rax, rdx
    rax = v14972;

    // 0x180e431a5: mov rdi, rdx
    rdi = v15034;

    // 0x180e431a8: mov rax, qword ptr [rbp - 0x90]
    rax = v13276;

    // 0x180e431d2: imul rsi, r9
    rsi = v15068;

    // 0x180e431e7: sub rsi, r14
    rsi = v15076;

    // 0x180e431fb: sub rsi, rbx
    rsi = v15094;

    // 0x180e4320f: mov r12, qword ptr [rbp - 0x78]
    r12 = v13258;

    // 0x180e43246: sub rsi, r10
    rsi = v15116;

    // 0x180e4325a: mov r15, qword ptr [rbp - 0x68]
    r15 = v13414;

    // 0x180e4325e: or r12, r15
    r12 = v15224;

    // 0x180e43265: add rcx, qword ptr [rbp - 0x28]
    rcx = v14769;

    // 0x180e43269: mov rax, qword ptr [rbp - 0xc8]
    rax = v9833;

    // 0x180e43277: mov r13, qword ptr [rbp - 0x148]
    r13 = v10720;

    // 0x180e4327e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v14360;

    // 0x180e43288: imul r13, qword ptr [rbp - 0x30]
    r13 = v15262;

    // 0x180e4328d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12380;

    // 0x180e43291: imul rcx, r9
    rcx = v15274;

    // 0x180e43299: mov rcx, r9
    rcx = v14652;

    // 0x180e4329c: or rcx, qword ptr [rbp - 0x18]
    rcx = v15291;

    // 0x180e432a0: mov r9, qword ptr [rbp - 0x60]
    r9 = v14386;

    // 0x180e432a7: mov rax, qword ptr [rbp - 0xe0]
    rax = v10205;

    // 0x180e432ae: add rax, r9
    rax = v15310;

    // 0x180e432b1: imul rcx, rax
    rcx = v15312;

    // 0x180e432b5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10231;

    // 0x180e432bc: add rdx, r9
    rdx = v15324;

    // 0x180e432ca: sub rax, rdx
    rax = v15346;

    // 0x180e432d5: add r9, qword ptr [rbp - 0x70]
    r9 = v13212;

    // 0x180e432e2: sub r9, rax
    r9 = v15374;

    // 0x180e432e5: sub r9, rdx
    r9 = v15398;

    // 0x180e432e8: add rcx, rdx
    rcx = v15390;

    // 0x180e432eb: add rcx, rax
    rcx = v15414;

    // 0x180e432f2: add rcx, r9
    rcx = v15422;

    // 0x180e432f5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v9833;

    // 0x180e43304: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9985;

    // 0x180e4330b: add r11, rdi
    r11 = v15455;

    // 0x180e4330e: add r11, qword ptr [rbp - 0x20]
    r11 = v15457;

    // 0x180e43312: add r11, qword ptr [rbp - 0x58]
    r11 = v15465;

    // 0x180e43323: add rcx, qword ptr [rbp - 0xa0]
    rcx = v15483;

    // 0x180e43332: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14980;

    // 0x180e43339: add rcx, qword ptr [rbp - 0x48]
    rcx = v15512;

    // 0x180e4333d: mov rax, rcx
    rax = v15520;

    // 0x180e4334d: add rcx, qword ptr [rbp - 0xa8]
    rcx = v15532;

    // 0x180e43366: add rcx, qword ptr [rbp - 0xb0]
    rcx = v15559;

    // 0x180e43375: mov rax, qword ptr [rbp - 0x40]
    rax = v12840;

    // 0x180e43389: add rcx, qword ptr [rbp - 0x38]
    rcx = v15592;

    // 0x180e43395: sub rsi, r8
    rsi = v15202;

    // 0x180e433a9: mov rax, qword ptr [rbp - 0x10]
    rax = v15276;

    // 0x180e433b4: add rax, r14
    rax = v15643;

    // 0x180e433b7: add rax, rbx
    rax = v15651;

    // 0x180e433ba: add rax, r10
    rax = v15659;

    // 0x180e433bd: add rax, r8
    rax = v15667;

    // 0x180e433c0: add rax, rcx
    rax = v15675;

    // 0x180e433ca: mov rcx, rax
    rcx = v15691;

    // 0x180e433e1: pop rbp
    rbp = v9013;

    // 0x180c43297: mov rbp, rsp
    rbp = v15724;

    // 0x180c432a1: mov rax, qword ptr [r12]
    rax = v13428;

    // 0x180c432a9: mov rax, qword ptr [r12 + 8]
    rax = v9200;

    // 0x180c432b2: mov rax, qword ptr [r12 + 0x38]
    rax = v14049;

    // 0x180c432bb: mov r15, qword ptr [r12 + 0x178]
    r15 = v9013;

    // 0x180c432c3: mov r11, qword ptr [r12 + 0x198]
    r11 = v15491;

    // 0x180c432ea: mov rax, rcx
    rax = v15815;

    // 0x180c4330c: mov rcx, r8
    rcx = v15849;

    // 0x180c4330f: sub rcx, r15
    rcx = t163;

    // 0x180c43312: mov rsi, rcx
    rsi = v15853;

    // 0x180c43315: sub rsi, rdx
    rsi = t164;

    // 0x180c43322: add rdi, rsi
    rdi = t165;

    // 0x180c43325: mov rsi, qword ptr [r12 + 0x50]
    rsi = v9394;

    // 0x180c43335: add rdx, r15
    rdx = t166;

    // 0x180c43338: add rdx, rdi
    rdx = v15898;

    // 0x180c43345: mov rdi, r11
    rdi = v15787;

    // 0x180c43353: mov rsi, qword ptr [r12 + 0x78]
    rsi = v14287;

    // 0x180c4335c: mov rsi, qword ptr [r12 + 0x80]
    rsi = v14557;

    // 0x180c43368: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v14665;

    // 0x180c43377: mov rsi, qword ptr [r12 + 0x120]
    rsi = v15237;

    // 0x180c43383: mov rsi, qword ptr [r12 + 0x170]
    rsi = v15434;

    // 0x180c433ad: mov rsi, rcx
    rsi = v15853;

    // 0x180c433b0: sub rsi, rdx
    rsi = t167;

    // 0x180c433bd: add r11, rsi
    r11 = t168;

    // 0x180c433de: imul r11, r9
    r11 = v16034;

    // 0x180c433e2: add rdx, r15
    rdx = t169;

    // 0x180c433ec: add rdx, r11
    rdx = t170;

    // 0x180c433f9: mov rdx, qword ptr [rsi + rdx]
    rdx = v10120;

    // 0x180c4340d: imul rsi, r9
    rsi = v16114;

    // 0x180c43416: mov rax, rdi
    rax = v15916;

    // 0x180c4344a: mov r11, r8
    r11 = v16184;

    // 0x180c4345a: mov rbx, rdx
    rbx = v16102;

    // 0x180c43463: mov rdi, rdx
    rdi = v16102;

    // 0x180c4346a: mov r14, rdx
    r14 = v16102;

    // 0x180c434a5: sub rcx, rdi
    rcx = t171;

    // 0x180c434b2: add r8, rcx
    r8 = t172;

    // 0x180c434b5: imul r8, r9
    r8 = v16336;

    // 0x180c434b9: add rdi, r15
    rdi = t173;

    // 0x180c434bc: add rdi, r8
    rdi = t174;

    // 0x180c434cd: mov r15, qword ptr [rbp - 0x70]
    r15 = v16000;

    // 0x180c434d1: mov r10, r15
    r10 = v16377;

    // 0x180c434d4: xor r10, r8
    r10 = v16375;

    // 0x180c434db: mov rcx, r10
    rcx = v16388;

    // 0x180c434e2: mov rdi, r10
    rdi = v16388;

    // 0x180c434f9: mov r14, r15
    r14 = v16377;

    // 0x180c434fc: xor r14, r11
    r14 = v16424;

    // 0x180c43503: mov rcx, r14
    rcx = v16435;

    // 0x180c4350a: mov r10, r14
    r10 = v16435;

    // 0x180c4352c: mov r14, r15
    r14 = v16377;

    // 0x180c4352f: mov rax, r15
    rax = v16377;

    // 0x180c43532: xor r14, r11
    r14 = v16486;

    // 0x180c43539: mov rcx, r14
    rcx = v16499;

    // 0x180c43540: mov r15, r14
    r15 = v16499;

    // 0x180c43578: mov r14, rax
    r14 = v16490;

    // 0x180c4357b: xor r14, r10
    r14 = v16565;

    // 0x180c43582: mov rcx, r14
    rcx = v16576;

    // 0x180c43589: mov r15, r14
    r15 = v16576;

    // 0x180c435be: mov r14, rax
    r14 = v16490;

    // 0x180c435c1: xor r14, r11
    r14 = v16648;

    // 0x180c435c8: mov rcx, r14
    rcx = v16659;

    // 0x180c435cf: mov r15, r14
    r15 = v16659;

    // 0x180c43609: mov rdi, rdx
    rdi = v16102;

    // 0x180c43613: mov rcx, rdi
    rcx = v16749;

    // 0x180c4361a: mov r10, rdi
    r10 = v16749;

    // 0x180c43631: mov r15, rdx
    r15 = v16102;

    // 0x180c4363b: mov rcx, r15
    rcx = v16796;

    // 0x180c43642: mov rdi, r15
    rdi = v16796;

    // 0x180c43664: mov r14, rdx
    r14 = v16102;

    // 0x180c4366e: mov rcx, r14
    rcx = v16858;

    // 0x180c43675: mov r15, r14
    r15 = v16858;

    // 0x180c436a7: mov rax, qword ptr [rbp - 0x38]
    rax = v15916;

    // 0x180c436bc: sub r10, r8
    r10 = v16947;

    // 0x180c436d4: mov r15, rdx
    r15 = v16102;

    // 0x180c436de: mov rcx, r15
    rcx = v16981;

    // 0x180c436ec: mov r12, r15
    r12 = v16981;

    // 0x180c43700: mov rax, qword ptr [rbp - 0x80]
    rax = v16299;

    // 0x180c43727: mov r11, rax
    r11 = v17078;

    // 0x180c4373b: mov rcx, rdx
    rcx = v17091;

    // 0x180c43742: mov r9, rdx
    r9 = v17091;

    // 0x180c43768: add r10, r8
    r10 = v16923;

    // 0x180c4376b: mov rax, r9
    rax = v17151;

    // 0x180c4376e: sub rax, r10
    rax = v17177;

    // 0x180c43782: add rbx, r10
    rbx = v17169;

    // 0x180c4378f: mov rax, qword ptr [rbp - 0x60]
    rax = v15985;

    // 0x180c43793: mov rdi, rax
    rdi = v17211;

    // 0x180c4379d: mov rcx, rdi
    rcx = v17222;

    // 0x180c437a4: mov rdx, rdi
    rdx = v17222;

    // 0x180c437b8: mov r11, rax
    r11 = v17211;

    // 0x180c437bb: mov r9, rax
    r9 = v17211;

    // 0x180c437c5: mov rcx, r11
    rcx = v17264;

    // 0x180c437cc: mov rax, r11
    rax = v17264;

    // 0x180c437fe: mov rdi, r9
    rdi = v17255;

    // 0x180c43808: mov rcx, rdi
    rcx = v17342;

    // 0x180c4380f: mov r10, rdi
    r10 = v17342;

    // 0x180c43830: mov r14, qword ptr [rbp - 0x38]
    r14 = v15916;

    // 0x180c43848: sub r15, rbx
    r15 = v17411;

    // 0x180c43869: mov rdi, r9
    rdi = v17255;

    // 0x180c43873: mov rcx, rdi
    rcx = v17458;

    // 0x180c4387a: mov r10, rdi
    r10 = v17458;

    // 0x180c438a4: mov r12, rsi
    r12 = v17529;

    // 0x180c438b1: mov rdi, r9
    rdi = v17255;

    // 0x180c438bb: mov rcx, rdi
    rcx = v17544;

    // 0x180c438c2: mov r10, rdi
    r10 = v17544;

    // 0x180c438e3: sub r10, rbx
    r10 = v17604;

    // 0x180c438e6: sub r10, r15
    r10 = v17611;

    // 0x180c43918: mov r11, qword ptr [rbp - 0x18]
    r11 = v15759;

    // 0x180c4391c: mov rdx, r11
    rdx = v17662;

    // 0x180c4391f: xor rdx, rsi
    rdx = t175;

    // 0x180c43922: imul rdx, rsi
    rdx = t176;

    // 0x180c43926: mov rcx, rdx
    rcx = v17673;

    // 0x180c43929: shr rcx, 0x3c
    rcx = t177;

    // 0x180c4392d: mov rax, rdx
    rax = v17673;

    // 0x180c43930: shr rax, 0x20
    rax = t178;

    // 0x180c43934: shr rax, cl
    rax = t179;

    // 0x180c43937: xor rax, rdx
    rax = t180;

    // 0x180c43944: mov r10, r11
    r10 = v17662;

    // 0x180c43947: xor r10, rdi
    r10 = t181;

    // 0x180c4394a: imul r10, rdi
    r10 = t182;

    // 0x180c4394e: mov rcx, r10
    rcx = v17720;

    // 0x180c43951: shr rcx, 0x3c
    rcx = t183;

    // 0x180c43955: mov r8, r10
    r8 = v17720;

    // 0x180c43958: shr r8, 0x20
    r8 = t184;

    // 0x180c4395c: shr r8, cl
    r8 = t185;

    // 0x180c4395f: imul rax, rsi
    rax = t186;

    // 0x180c43963: xor r8, r10
    r8 = t187;

    // 0x180c43966: imul r8, rdi
    r8 = t188;

    // 0x180c4396a: xor rax, r8
    rax = t189;

    // 0x180c43977: mov rdi, r11
    rdi = v17662;

    // 0x180c4397a: xor rdi, rsi
    rdi = t190;

    // 0x180c4397d: imul rdi, rsi
    rdi = t191;

    // 0x180c43981: mov rcx, rdi
    rcx = v17782;

    // 0x180c43984: shr rcx, 0x3c
    rcx = t192;

    // 0x180c43988: mov r10, rdi
    r10 = v17782;

    // 0x180c4398b: shr r10, 0x20
    r10 = t193;

    // 0x180c4398f: shr r10, cl
    r10 = t194;

    // 0x180c4399c: xor rcx, rax
    rcx = t195;

    // 0x180c4399f: xor r10, rdi
    r10 = t196;

    // 0x180c439a2: imul r10, rsi
    r10 = t197;

    // 0x180c439a6: xor r10, r8
    r10 = t198;

    // 0x180c439b3: xor rax, r10
    rax = t199;

    // 0x180c439b6: or rax, rcx
    rax = t200;

    // 0x180c439c3: mov rdi, r11
    rdi = v17662;

    // 0x180c439c6: xor rdi, rsi
    rdi = t201;

    // 0x180c439c9: imul rdi, rsi
    rdi = t202;

    // 0x180c439cd: mov rcx, rdi
    rcx = v17865;

    // 0x180c439d0: shr rcx, 0x3c
    rcx = t203;

    // 0x180c439d4: mov r10, rdi
    r10 = v17865;

    // 0x180c439d7: shr r10, 0x20
    r10 = t204;

    // 0x180c439db: shr r10, cl
    r10 = t205;

    // 0x180c439de: xor r10, rdi
    r10 = t206;

    // 0x180c439e1: imul r10, rsi
    r10 = t207;

    // 0x180c439e5: xor r10, r8
    r10 = t208;

    // 0x180c439f2: xor rcx, r10
    rcx = t209;

    // 0x180c439ff: add rsi, rbx
    rsi = v17201;

    // 0x180c43a0c: sub rdi, rsi
    rdi = v17940;

    // 0x180c43a21: or rcx, rax
    rcx = t210;

    // 0x180c43a24: sete r10b
    r10 = t211;

    // 0x180c43a35: mov rcx, qword ptr [rbp - 8]
    rcx = v16356;

    // 0x180c43a39: mov rdx, qword ptr [rax + rcx]
    rdx = v17023;

    // 0x180c43a47: mov rax, qword ptr [rbp - 0x40]
    rax = v15946;

    // 0x180c43a4b: imul rax, rcx
    rax = t212;

    // 0x180c43a4f: add rdx, rax
    rdx = t213;

    // 0x180c43a56: mov r10, r11
    r10 = v17662;

    // 0x180c43a59: add rax, r11
    rax = t214;

    // 0x180c43a6a: xor r10, r11
    r10 = t215;

    // 0x180c43a6d: imul r10, r11
    r10 = t216;

    // 0x180c43a71: mov rcx, r10
    rcx = v18053;

    // 0x180c43a74: shr rcx, 0x3c
    rcx = t217;

    // 0x180c43a78: mov rax, r10
    rax = v18053;

    // 0x180c43a7b: shr rax, 0x20
    rax = t218;

    // 0x180c43a7f: shr rax, cl
    rax = t219;

    // 0x180c43a82: xor rax, r10
    rax = t220;

    // 0x180c43a85: imul rax, r11
    rax = t221;

    // 0x180c43a89: xor rax, r8
    rax = t222;

    // 0x180c43a8c: mov rcx, rax
    rcx = v18093;

    // 0x180c43a8f: sub rcx, rbx
    rcx = v18100;

    // 0x180c43a92: sub rcx, r15
    rcx = v18102;

    // 0x180c43a95: sub rcx, r9
    rcx = v18110;

    // 0x180c43a98: sub rcx, rdi
    rcx = v18118;

    // 0x180c43aa5: add rdx, rcx
    rdx = t223;

    // 0x180c43aa8: mov r9, qword ptr [rbp - 0x78]
    r9 = v15746;

    // 0x180c43aac: add rsi, r9
    rsi = v18144;

    // 0x180c43aaf: add rsi, rdi
    rsi = v18146;

    // 0x180c43ac3: add rcx, rdx
    rcx = v18164;

    // 0x180c43ad4: mov r12, qword ptr [rbp - 0x20]
    r12 = v15772;

    // 0x180c43ad8: imul rcx, r12
    rcx = t224;

    // 0x180c43adc: mov r10, qword ptr [rbp - 0x58]
    r10 = v16720;

    // 0x180c43ae0: mov rdx, r10
    rdx = v18203;

    // 0x180c43af5: add r8, rcx
    r8 = v18199;

    // 0x180c43b02: mov rcx, r12
    rcx = v18197;

    // 0x180c43b05: imul rcx, rdi
    rcx = t225;

    // 0x180c43b13: mov r11, r14
    r11 = v17398;

    // 0x180c43b19: add rsi, rcx
    rsi = t226;

    // 0x180c43b34: add r15, rsi
    r15 = t227;

    // 0x180c43b44: mov r14, qword ptr [rbp - 0x50]
    r14 = v17122;

    // 0x180c43b5d: sub rsi, rbx
    rsi = v18295;

    // 0x180c43b60: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v17950;

    // 0x180c43b72: sub rax, rbx
    rax = v18093;

    // 0x180c43b75: sub rax, rsi
    rax = v18322;

    // 0x180c43b82: add rsi, rax
    rsi = t228;

    // 0x180c43b90: or r13, rdx
    r13 = v18305;

    // 0x180c43b96: imul rdi, r12
    rdi = t229;

    // 0x180c43b9a: add r15, rcx
    r15 = v18260;

    // 0x180c43b9d: add rdi, rcx
    rdi = v18377;

    // 0x180c43ba0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16929;

    // 0x180c43ba8: add r8, r15
    r8 = v18217;

    // 0x180c43baf: sub rdi, r15
    rdi = v18389;

    // 0x180c43bb2: mov r8, qword ptr [rbp - 0x28]
    r8 = v15815;

    // 0x180c43bb6: or r8, qword ptr [rbp - 0xc8]
    r8 = v18430;

    // 0x180c43bce: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15933;

    // 0x180c43bd2: sub rsi, r9
    rsi = t230;

    // 0x180c43bdf: add rsi, rcx
    rsi = t231;

    // 0x180c43be2: mov rax, r8
    rax = v18432;

    // 0x180c43be5: or rax, r14
    rax = v18479;

    // 0x180c43be8: mov rbx, r14
    rbx = v18278;

    // 0x180c43beb: imul rax, rsi
    rax = v18471;

    // 0x180c43bef: mov r11, qword ptr [rbp - 0x48]
    r11 = v15972;

    // 0x180c43bf3: sub r11, rax
    r11 = t232;

    // 0x180c43bf6: sub r11, r9
    r11 = t233;

    // 0x180c43bf9: add r11, rcx
    r11 = t234;

    // 0x180c43c0a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v17421;

    // 0x180c43c19: mov r10, qword ptr [rbp - 0x10]
    r10 = v18004;

    // 0x180c43c32: imul rcx, qword ptr [rbp - 0x40]
    rcx = t235;

    // 0x180c43c37: sub rcx, r10
    rcx = v18569;

    // 0x180c43c3a: mov r11, rbx
    r11 = v18488;

    // 0x180c43c41: mov r9, qword ptr [rbp - 8]
    r9 = v18025;

    // 0x180c43c45: sub r9, r10
    r9 = v18587;

    // 0x180c43c48: sub r9, r11
    r9 = v18589;

    // 0x180c43c4b: mov r12, r14
    r12 = v18526;

    // 0x180c43c56: or r8, r14
    r8 = v18432;

    // 0x180c43c63: add r10, r15
    r10 = v18629;

    // 0x180c43c6a: sub r15, r10
    r15 = v18522;

    // 0x180c43c77: add rdx, r15
    rdx = v18651;

    // 0x180c43c7a: mov r14, rbx
    r14 = v18488;

    // 0x180c43c85: sub r15, rdx
    r15 = v18643;

    // 0x180c43c92: add rbx, r15
    rbx = v18686;

    // 0x180c43c99: mov rdx, r12
    rdx = v18605;

    // 0x180c43c9c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v17575;

    // 0x180c43ca3: or rdx, r9
    rdx = v18702;

    // 0x180c43ca6: or rdx, r13
    rdx = v18363;

    // 0x180c43ca9: or rdx, r14
    rdx = v18661;

    // 0x180c43cb0: add rdi, qword ptr [rbp - 0x20]
    rdi = v18403;

    // 0x180c43cb4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v15442;

    // 0x180c43cbb: mov r14, qword ptr [rbp - 0x18]
    r14 = v18176;

    // 0x180c43cc8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v18528;

    // 0x180c43ccc: sub rsi, rdi
    rsi = v18471;

    // 0x180c43cd2: add rax, qword ptr [rbp - 0x28]
    rax = t236;

    // 0x180c43cd6: add rax, rdi
    rax = v18781;

    // 0x180c43ce3: add rdi, rax
    rdi = t237;

    // 0x180c43ce6: or r8, r9
    r8 = v18622;

    // 0x180c43ce9: sub r15, rbx
    r15 = v18678;

    // 0x180c43cf6: add rax, r15
    rax = v18822;

    // 0x180c43cfd: or r9, r13
    r9 = v18363;

    // 0x180c43d04: add rdi, rsi
    rdi = v18799;

    // 0x180c43d16: imul rdi, qword ptr [rbp - 0x40]
    rdi = t238;

    // 0x180c43d1b: add rdi, qword ptr [rbp - 0x10]
    rdi = v18868;

    // 0x180c43d1f: add rdi, r11
    rdi = v18872;

    // 0x180c43d22: sub rcx, r11
    rcx = v18573;

    // 0x180c43d25: mov rsi, qword ptr [rbp - 8]
    rsi = v18607;

    // 0x180c43d29: add rdi, rsi
    rdi = v18880;

    // 0x180c43d2c: sub rcx, rsi
    rcx = v18888;

    // 0x180c43d33: add rcx, rdi
    rcx = v18898;

    // 0x180c43d4c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v15785;

    // 0x180c43d53: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v15959;

    // 0x180c43d5a: sub rdi, r9
    rdi = t239;

    // 0x180c43d5d: sub rdi, rsi
    rdi = t240;

    // 0x180c43d60: mov r11, rdi
    r11 = v18958;

    // 0x180c43d6d: add rdi, r11
    rdi = t241;

    // 0x180c43d70: or r8, r13
    r8 = v18807;

    // 0x180c43d73: or r8, qword ptr [rbp - 0x50]
    r8 = v18978;

    // 0x180c43d77: imul r8, rdi
    r8 = v18970;

    // 0x180c43d7b: add rsi, r9
    rsi = t242;

    // 0x180c43d88: add rdi, rsi
    rdi = t243;

    // 0x180c43d8b: add rdi, r8
    rdi = t244;

    // 0x180c43da0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v16000;

    // 0x180c43dc0: mov r11, qword ptr [rbp - 0x58]
    r11 = v16720;

    // 0x180c43dc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v15985;

    // 0x180c43dcc: add r8, r9
    r8 = v19055;

    // 0x180c43dd3: sub r9, r11
    r9 = v19043;

    // 0x180c43dd6: add r9, qword ptr [rbp - 0x80]
    r9 = v16299;

    // 0x180c43ddf: add rdi, r11
    rdi = v19065;

    // 0x180c43de2: sub r8, r11
    r8 = v19057;

    // 0x180c43de5: add rdi, r9
    rdi = v19085;

    // 0x180c43de8: sub r8, r9
    r8 = v19097;

    // 0x180c43def: add r8, rdi
    r8 = v19105;

    // 0x180c43dfa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v15746;

    // 0x180c43dfe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v18280;

    // 0x180c43e05: add rdx, rdi
    rdx = v19144;

    // 0x180c43e08: add rdx, qword ptr [rbp - 0x98]
    rdx = v19148;

    // 0x180c43e0f: mov r8, rdx
    r8 = v19156;

    // 0x180c43e1f: add rdx, qword ptr [rbp - 0x90]
    rdx = v19168;

    // 0x180c43e4a: add rsi, qword ptr [rbp - 0xe0]
    rsi = v15881;

    // 0x180c43e51: sub r15, rax
    r15 = v18814;

    // 0x180c43e5e: add rdx, r15
    rdx = v19240;

    // 0x180c43e65: add r10, rsi
    r10 = v19224;

    // 0x180c43e68: add r10, qword ptr [rbp - 0x30]
    r10 = v19254;

    // 0x180c43e6c: add r10, rbx
    r10 = v19262;

    // 0x180c43e6f: add r10, rax
    r10 = v19270;

    // 0x180c43e72: add r10, rdx
    r10 = v19278;

    // 0x180c43e8d: pop rbp
    rbp = v15719;

    // 0x18066f44a: mov rbp, rsp
    rbp = v19325;

    // 0x18066f44d: sub rsp, 0x160
    rsp = 0x7fff001fecd0;

    // 0x18066f454: mov rax, qword ptr [r12 + 0x170]
    rax = v19125;

    // 0x18066f463: mov r13, qword ptr [r12 + 0x178]
    r13 = v9013;

    // 0x18066f46b: mov r15, qword ptr [r12 + 0x198]
    r15 = v19176;

    // 0x18066f487: sub rcx, r13
    rcx = t245;

    // 0x18066f492: mov rdx, rcx
    rdx = v19375;

    // 0x18066f495: sub rdx, r10
    rdx = t246;

    // 0x18066f4b9: mov r8, rax
    r8 = v19432;

    // 0x18066f4bc: mov rbx, rax
    rbx = v19432;

    // 0x18066f4bf: xor r8, rdi
    r8 = v19434;

    // 0x18066f4c6: mov rcx, r8
    rcx = v19447;

    // 0x18066f4cd: mov rax, r8
    rax = v19447;

    // 0x18066f4e1: add r14, rdx
    r14 = t247;

    // 0x18066f4f5: mov rdi, rbx
    rdi = v19438;

    // 0x18066f4f8: xor rdi, rdx
    rdi = v19497;

    // 0x18066f4ff: mov rcx, rdi
    rcx = v19508;

    // 0x18066f506: mov r8, rdi
    r8 = v19508;

    // 0x18066f51a: mov r9, r8
    r9 = v19544;

    // 0x18066f534: mov rdi, rbx
    rdi = v19438;

    // 0x18066f537: xor rdi, rax
    rdi = v19566;

    // 0x18066f53e: mov rcx, rdi
    rcx = v19577;

    // 0x18066f545: mov r8, rdi
    r8 = v19577;

    // 0x18066f56f: or rcx, rdx
    rcx = v19559;

    // 0x18066f586: mov rdi, rbx
    rdi = v19438;

    // 0x18066f589: xor rdi, rdx
    rdi = v19671;

    // 0x18066f590: mov rcx, rdi
    rcx = v19682;

    // 0x18066f597: mov r8, rdi
    r8 = v19682;

    // 0x18066f5d0: mov rdi, rbx
    rdi = v19438;

    // 0x18066f5d3: xor rdi, rdx
    rdi = v19758;

    // 0x18066f5da: mov rcx, rdi
    rcx = v19769;

    // 0x18066f5e1: mov r9, rdi
    r9 = v19769;

    // 0x18066f603: mov rdx, rbx
    rdx = v19438;

    // 0x18066f606: xor rdx, rax
    rdx = v19827;

    // 0x18066f60d: mov rcx, rdx
    rcx = v19838;

    // 0x18066f614: mov rdi, rdx
    rdi = v19838;

    // 0x18066f628: mov rax, r9
    rax = v19823;

    // 0x18066f642: mov rdi, rbx
    rdi = v19438;

    // 0x18066f645: xor rdi, rdx
    rdi = v19896;

    // 0x18066f64c: mov rcx, rdi
    rcx = v19907;

    // 0x18066f653: mov r8, rdi
    r8 = v19907;

    // 0x18066f68e: mov r8, rbx
    r8 = v19438;

    // 0x18066f691: xor r8, rdi
    r8 = v19994;

    // 0x18066f698: mov rcx, r8
    rcx = v20005;

    // 0x18066f69f: mov r9, r8
    r9 = v20005;

    // 0x18066f6d2: mov r9, rcx
    r9 = v20093;

    // 0x18066f6e3: mov rdi, rbx
    rdi = v19438;

    // 0x18066f6e6: xor rdi, rdx
    rdi = v20108;

    // 0x18066f6ed: mov rcx, rdi
    rcx = v20119;

    // 0x18066f6f4: mov rax, rdi
    rax = v20119;

    // 0x18066f70f: mov rdi, rbx
    rdi = v19438;

    // 0x18066f712: xor rdi, rdx
    rdi = v20159;

    // 0x18066f719: mov rcx, rdi
    rcx = v20170;

    // 0x18066f720: mov rsi, rdi
    rsi = v20170;

    // 0x18066f73e: mov rdi, rbx
    rdi = v19438;

    // 0x18066f745: xor rdi, rdx
    rdi = v20217;

    // 0x18066f74c: mov rcx, rdi
    rcx = v20239;

    // 0x18066f753: mov r8, rdi
    r8 = v20239;

    // 0x18066f795: mov rdi, rbx
    rdi = v19438;

    // 0x18066f798: xor rdi, rdx
    rdi = v20322;

    // 0x18066f79f: mov rcx, rdi
    rcx = v20333;

    // 0x18066f7a6: mov r8, rdi
    r8 = v20333;

    // 0x18066f7e2: or rcx, r11
    rcx = v20409;

    // 0x18066f7e9: imul r14, rcx
    r14 = v19478;

    // 0x18066f7ff: mov rsi, rdx
    rsi = v20466;

    // 0x18066f813: mov r11, r15
    r11 = v19362;

    // 0x18066f819: sub rcx, r14
    rcx = t248;

    // 0x18066f826: add rdx, rcx
    rdx = t249;

    // 0x18066f829: add r10, r13
    r10 = t250;

    // 0x18066f82c: add r10, r14
    r10 = t251;

    // 0x18066f833: add r10, rdx
    r10 = v20526;

    // 0x18066f852: add rax, qword ptr [r12 + 0x50]
    rax = v9394;

    // 0x18066f85e: mov rax, qword ptr [r12]
    rax = v18739;

    // 0x18066f869: mov rax, qword ptr [r12 + 0x38]
    rax = v18729;

    // 0x18066f872: mov rax, qword ptr [r12 + 0x78]
    rax = v18847;

    // 0x18066f87e: mov rax, qword ptr [r12 + 0x80]
    rax = v18918;

    // 0x18066f88d: mov rax, qword ptr [r12 + 0xb8]
    rax = v9212;

    // 0x18066f89c: mov rax, qword ptr [r12 + 0xc0]
    rax = v9558;

    // 0x18066f8a8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v19014;

    // 0x18066f8b7: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9206;

    // 0x18066f8d0: mov r15, qword ptr [rcx + r10]
    r15 = v3428;

    // 0x18066f8de: mov rax, r11
    rax = v20490;

    // 0x18066f8e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19375;

    // 0x18066f8e8: mov rcx, rdx
    rcx = v20724;

    // 0x18066f8eb: sub rcx, rsi
    rcx = t252;

    // 0x18066f8f8: add r9, rcx
    r9 = t253;

    // 0x18066f908: mov rcx, rdx
    rcx = v20724;

    // 0x18066f90b: sub rcx, r14
    rcx = t254;

    // 0x18066f918: add r10, rcx
    r10 = t255;

    // 0x18066f925: mov rdx, r15
    rdx = v20711;

    // 0x18066f92f: mov rcx, rdx
    rcx = v20786;

    // 0x18066f936: mov rdi, rdx
    rdi = v20786;

    // 0x18066f94d: mov rbx, r15
    rbx = v20711;

    // 0x18066f957: mov rcx, rbx
    rcx = v20833;

    // 0x18066f95e: mov rdx, rbx
    rdx = v20833;

    // 0x18066f980: mov r11, r15
    r11 = v20711;

    // 0x18066f98a: mov rcx, r11
    rcx = v20895;

    // 0x18066f991: mov rbx, r11
    rbx = v20895;

    // 0x18066f9cc: mov r11, r15
    r11 = v20711;

    // 0x18066f9d6: mov rcx, r11
    rcx = v20978;

    // 0x18066f9dd: mov rbx, r11
    rbx = v20978;

    // 0x18066f9fe: mov r13, qword ptr [rbp - 0x40]
    r13 = v20427;

    // 0x18066fa02: imul r9, r13
    r9 = v20738;

    // 0x18066fa0c: mov rdx, r15
    rdx = v20711;

    // 0x18066fa13: mov rdi, r15
    rdi = v20711;

    // 0x18066fa47: mov rdi, r15
    rdi = v20711;

    // 0x18066fa69: sub r14, r9
    r14 = t256;

    // 0x18066fa76: add rdx, r14
    rdx = t257;

    // 0x18066fa86: add rdx, r10
    rdx = v21232;

    // 0x18066fa89: add rsi, qword ptr [rbp - 0x48]
    rsi = t258;

    // 0x18066fa8d: add rsi, r9
    rsi = t259;

    // 0x18066fa90: mov r9, qword ptr [rbp - 8]
    r9 = v20466;

    // 0x18066fa98: add rsi, rdx
    rsi = v21280;

    // 0x18066faa5: mov rdi, qword ptr [rcx + rsi]
    rdi = v3428;

    // 0x18066fab3: mov r10, qword ptr [rbp - 0x20]
    r10 = v20670;

    // 0x18066faec: imul rsi, r13
    rsi = v21352;

    // 0x18066fafa: add rcx, rdx
    rcx = v21388;

    // 0x18066fb22: mov rdx, qword ptr [rbp - 0x10]
    rdx = v20093;

    // 0x18066fb2a: mov rax, qword ptr [rbp - 0x18]
    rax = v19375;

    // 0x18066fb2e: add rax, rsi
    rax = t260;

    // 0x18066fb31: imul rdx, rax
    rdx = v21460;

    // 0x18066fb40: mov rsi, rdi
    rsi = v21304;

    // 0x18066fb73: mov rdx, rsi
    rdx = v21550;

    // 0x18066fb92: mov rcx, rax
    rcx = v21583;

    // 0x18066fba6: mov rsi, r14
    rsi = v21612;

    // 0x18066fba9: mov rdi, rcx
    rdi = v21603;

    // 0x18066fbc3: mov rcx, r10
    rcx = v21652;

    // 0x18066fbca: mov r9, rcx
    r9 = v21661;

    // 0x18066fbe0: mov r11, r9
    r11 = v21705;

    // 0x18066fbe7: mov r13, r15
    r13 = v20711;

    // 0x18066fbfc: mov rdi, r14
    rdi = v21642;

    // 0x18066fc03: mov rax, rsi
    rax = v21713;

    // 0x18066fc0a: mov r8, r9
    r8 = v21705;

    // 0x18066fc1e: mov rdx, r8
    rdx = v21784;

    // 0x18066fc96: mov rdi, rsi
    rdi = v21945;

    // 0x18066fca5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21583;

    // 0x18066fcb7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v21603;

    // 0x18066fd0a: mov rax, r9
    rax = v22088;

    // 0x18066fd3e: mov rdx, rsi
    rdx = v21945;

    // 0x18066fd48: mov rcx, rdx
    rcx = v22246;

    // 0x18066fd4f: mov r13, rdx
    r13 = v22246;

    // 0x18066fd63: mov r8, rsi
    r8 = v21945;

    // 0x18066fd6d: mov rcx, r8
    rcx = v22286;

    // 0x18066fd74: mov r9, r8
    r9 = v22286;

    // 0x18066fda6: mov rdi, rsi
    rdi = v21945;

    // 0x18066fdb0: mov rcx, rdi
    rcx = v22364;

    // 0x18066fdb7: mov r8, rdi
    r8 = v22364;

    // 0x18066fdbe: shr r8, cl
    r8 = v22379;

    // 0x18066fdec: mov rcx, rsi
    rcx = v22436;

    // 0x18066fdf3: mov rdi, rsi
    rdi = v22436;

    // 0x18066fe30: mov r8, qword ptr [rbp - 0x30]
    r8 = v21247;

    // 0x18066fe3f: mov r12, qword ptr [rbp - 0x48]
    r12 = v19360;

    // 0x18066fe43: mov rcx, qword ptr [rbp - 0x88]
    rcx = v21430;

    // 0x18066fe4a: sub rcx, r12
    rcx = t261;

    // 0x18066fe4d: add rcx, qword ptr [rbp - 0x80]
    rcx = t262;

    // 0x18066fe51: mov rdx, qword ptr [rbp - 0x10]
    rdx = v21468;

    // 0x18066fe55: sub rcx, rdx
    rcx = t263;

    // 0x18066fe58: add rcx, rax
    rcx = v22572;

    // 0x18066fe5b: mov rax, qword ptr [rbp - 0x28]
    rax = v21410;

    // 0x18066fe5f: add rax, r12
    rax = t264;

    // 0x18066fe62: add rax, rdx
    rax = t265;

    // 0x18066fe65: mov r9, qword ptr [rbp - 8]
    r9 = v20466;

    // 0x18066fe6d: add rax, rcx
    rax = v22598;

    // 0x18066fe7e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v20715;

    // 0x18066fe88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v19375;

    // 0x18066fe8c: mov rcx, rsi
    rcx = v22642;

    // 0x18066fe8f: sub rcx, rdi
    rcx = t266;

    // 0x18066fe9c: add rax, rcx
    rax = t267;

    // 0x18066fe9f: imul rax, qword ptr [rbp - 0x40]
    rax = v22656;

    // 0x18066feb1: sub rsi, rcx
    rsi = t268;

    // 0x18066febe: add rdx, rsi
    rdx = t269;

    // 0x18066fec4: sub rcx, rax
    rcx = t270;

    // 0x18066fed1: add rsi, rcx
    rsi = t271;

    // 0x18066fed8: add rsi, rdx
    rsi = v22713;

    // 0x18066fedb: add rdi, r12
    rdi = t272;

    // 0x18066fede: add rdi, rax
    rdi = t273;

    // 0x18066fee5: add rdi, rsi
    rdi = v22741;

    // 0x18066fef9: mov r12, qword ptr [rbp - 0x60]
    r12 = v19438;

    // 0x18066fefd: mov rdx, r12
    rdx = v22774;

    // 0x18066ff00: xor rdx, rax
    rdx = v22772;

    // 0x18066ff07: mov rcx, rdx
    rcx = v22785;

    // 0x18066ff0e: mov rsi, rdx
    rsi = v22785;

    // 0x18066ff4f: mov rdi, r12
    rdi = v22774;

    // 0x18066ff52: xor rdi, rsi
    rdi = v22863;

    // 0x18066ff59: mov rcx, rdi
    rcx = v22874;

    // 0x18066ff60: mov r8, rdi
    r8 = v22874;

    // 0x18066ff6a: mov r15, qword ptr [rbp - 0x58]
    r15 = v19981;

    // 0x18066ff7f: sub r8, rax
    r8 = v22923;

    // 0x18066ff99: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v19417;

    // 0x18066ffa0: mov r8, rbx
    r8 = v22950;

    // 0x18066ffa3: xor r8, rdi
    r8 = v22948;

    // 0x18066ffaa: mov rcx, r8
    rcx = v22961;

    // 0x18066ffb1: mov rsi, r8
    rsi = v22961;

    // 0x18066ffc8: mov r11, rbx
    r11 = v22950;

    // 0x18066ffcb: xor r11, r9
    r11 = v22997;

    // 0x18066ffd2: mov rcx, r11
    rcx = v23008;

    // 0x18066ffd9: mov r8, r11
    r8 = v23008;

    // 0x18066fffb: mov r9, rbx
    r9 = v22950;

    // 0x18066fffe: xor r9, rdi
    r9 = v23059;

    // 0x180670005: mov rcx, r9
    rcx = v23070;

    // 0x18067000c: mov r11, r9
    r11 = v23070;

    // 0x18067005c: mov r9, rbx
    r9 = v22950;

    // 0x18067005f: xor r9, r8
    r9 = v23177;

    // 0x180670066: mov rcx, r9
    rcx = v23188;

    // 0x18067006d: mov r11, r9
    r11 = v23188;

    // 0x1806700a2: mov r9, rcx
    r9 = v23266;

    // 0x1806700b3: mov rdi, r12
    rdi = v22774;

    // 0x1806700b6: xor rdi, rsi
    rdi = v23286;

    // 0x1806700bd: mov rcx, rdi
    rcx = v23297;

    // 0x1806700c4: mov r8, rdi
    r8 = v23297;

    // 0x1806700dc: add rdx, rax
    rdx = v22842;

    // 0x1806700df: sub r8, rdx
    r8 = v23337;

    // 0x1806700ef: imul rax, r9
    rax = v23362;

    // 0x1806700f3: add rax, rdx
    rax = v23370;

    // 0x18067010d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v21304;

    // 0x180670114: mov r9, r14
    r9 = v23394;

    // 0x18067011e: mov rcx, r9
    rcx = v23405;

    // 0x180670125: mov rdi, r9
    rdi = v23405;

    // 0x180670132: mov r13, qword ptr [rbp - 8]
    r13 = v20466;

    // 0x180670148: or rcx, rsi
    rcx = v23438;

    // 0x180670160: sub rsi, rdx
    rsi = v23500;

    // 0x180670174: mov r10, r14
    r10 = v23394;

    // 0x18067017e: mov rcx, r10
    rcx = v23538;

    // 0x180670185: mov r8, r10
    r8 = v23538;

    // 0x1806701b0: mov r10, r14
    r10 = v23394;

    // 0x1806701ba: mov rcx, r10
    rcx = v23605;

    // 0x1806701c1: mov r11, r10
    r11 = v23605;

    // 0x1806701e2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21247;

    // 0x180670208: mov r9, r14
    r9 = v23394;

    // 0x18067020e: imul r9, rdi
    r9 = 0xd78a0862a85634f6;

    // 0x180670212: mov rcx, r9
    rcx = v23714;

    // 0x180670219: mov r10, r9
    r10 = v23714;

    // 0x180670248: mov r11, rdi
    r11 = v23777;

    // 0x180670260: mov rcx, r14
    rcx = v23806;

    // 0x180670267: mov r10, r14
    r10 = v23806;

    // 0x180670278: xor r10, r8
    r10 = 0x265d1fd0fe725438;

    // 0x180670282: mov rcx, r10
    rcx = v23846;

    // 0x180670288: sub rcx, rdx
    rcx = v23866;

    // 0x18067028b: sub rcx, rsi
    rcx = v23874;

    // 0x1806702a2: add rax, rdx
    rax = v23900;

    // 0x1806702a5: add rax, rsi
    rax = v23908;

    // 0x1806702b5: imul rdi, r11
    rdi = 0x0;

    // 0x1806702b9: add rcx, rdi
    rcx = v23926;

    // 0x1806702c3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v20711;

    // 0x1806702dc: lea eax, [rcx + rax*2]
    rax = 0x91a200e;

    // 0x1806702e9: mov r14, qword ptr [rbp - 0x70]
    r14 = v20618;

    // 0x1806702ed: imul rsi, r14
    rsi = t274;

    // 0x1806702f5: mov r13, r15
    r13 = v22905;

    // 0x1806702f8: or r13, qword ptr [rbp - 0x50]
    r13 = v20562;

    // 0x180670300: movabs r8, 0x7b4478dc87144243
    r8 = 0x7b4478dc87144243;

    // 0x18067030a: imul r14, r8
    r14 = t275;

    // 0x18067030e: mov r15d, 0x1fffffff
    r15 = 0x1fffffff;

    // 0x180670314: mov rcx, rdx
    rcx = v23957;

    // 0x180670319: and ebx, r15d
    rbx = 0x6cd1247;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t283;
    *(uint8_t*)0x7fff001fee7e = t284;
    *(uint8_t*)0x7fff001fee7d = t285;
    *(uint8_t*)0x7fff001fee7c = t286;
    *(uint8_t*)0x7fff001fee7b = t287;
    *(uint8_t*)0x7fff001fee7a = t288;
    *(uint8_t*)0x7fff001fee79 = t289;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t297;
    *(uint8_t*)0x7fff001feebe = t298;
    *(uint8_t*)0x7fff001feebd = t299;
    *(uint8_t*)0x7fff001feebc = t300;
    *(uint8_t*)0x7fff001feebb = t301;
    *(uint8_t*)0x7fff001feeba = t302;
    *(uint8_t*)0x7fff001feeb9 = t303;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t304;
    *(uint8_t*)0x7fff001feec6 = t305;
    *(uint8_t*)0x7fff001feec5 = t306;
    *(uint8_t*)0x7fff001feec4 = t307;
    *(uint8_t*)0x7fff001feec3 = t308;
    *(uint8_t*)0x7fff001feec2 = t309;
    *(uint8_t*)0x7fff001feec1 = t310;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t318;
    *(uint8_t*)0x7fff001feefe = t319;
    *(uint8_t*)0x7fff001feefd = t320;
    *(uint8_t*)0x7fff001feefc = t321;
    *(uint8_t*)0x7fff001feefb = t322;
    *(uint8_t*)0x7fff001feefa = t323;
    *(uint8_t*)0x7fff001feef9 = t324;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t325;
    *(uint8_t*)0x7fff001fef0e = t326;
    *(uint8_t*)0x7fff001fef0d = t327;
    *(uint8_t*)0x7fff001fef0c = t328;
    *(uint8_t*)0x7fff001fef0b = t329;
    *(uint8_t*)0x7fff001fef0a = t330;
    *(uint8_t*)0x7fff001fef09 = t331;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t346;
    *(uint8_t*)0x7fff001fef7e = t347;
    *(uint8_t*)0x7fff001fef7d = t348;
    *(uint8_t*)0x7fff001fef7c = t349;
    *(uint8_t*)0x7fff001fef7b = t350;
    *(uint8_t*)0x7fff001fef7a = t351;
    *(uint8_t*)0x7fff001fef79 = t352;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t353;
    *(uint8_t*)0x7fff001fefbe = t354;
    *(uint8_t*)0x7fff001fefbd = t355;
    *(uint8_t*)0x7fff001fefbc = t356;
    *(uint8_t*)0x7fff001fefbb = t357;
    *(uint8_t*)0x7fff001fefba = t358;
    *(uint8_t*)0x7fff001fefb9 = t359;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180408068: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b1d751: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b1d762: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e73874: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e73887: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180e738b2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t360;
    *(uint8_t*)0x7fff001fee06 = t361;
    *(uint8_t*)0x7fff001fee05 = t362;
    *(uint8_t*)0x7fff001fee04 = t363;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x180e7392d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e73933: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v2977;

    // 0x180e7394f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x180e73975: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x180e73988: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e7398e: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3100;

    // 0x180e7399c: mov dword ptr [rbp - 0x90], r9d
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x180e739e1: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e739e7: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3206;

    // 0x180e739f6: mov dword ptr [rbp - 0x8c], ebx
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x180e73a01: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3232;

    // 0x180e73a1d: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xb01d85e8020ef6f6;

    // 0x180e73a26: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3275;

    // 0x180e73a36: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xba38d45100d6392;

    // 0x180e73a3c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3307;

    // 0x180e73a4c: cmp rdi, r9
    *(bytes<0>*)<sym> = 0xba38d45100d6391;

    // 0x180e73a58: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3339;

    // 0x180e73a66: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t367;
    *(uint8_t*)0x7fff001fedd6 = t368;
    *(uint8_t*)0x7fff001fedd5 = t369;
    *(uint8_t*)0x7fff001fedd4 = t370;
    *(uint8_t*)0x7fff001fedd3 = t371;
    *(uint8_t*)0x7fff001fedd2 = t372;
    *(uint8_t*)0x7fff001fedd1 = t373;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180e73a90: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3428;

    // 0x180e73aa6: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v3455;

    // 0x180e73ab4: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3474;

    // 0x180e73b06: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180e73b5d: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3544;

    // 0x180e73bae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe55421b22ca5dd85;

    // 0x180e73bbc: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3790;

    // 0x180e73be7: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3822;

    // 0x180e73bf1: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3841;

    // 0x180e73bfc: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t374;
    *(uint8_t*)0x7fff001fedfe = t375;
    *(uint8_t*)0x7fff001fedfd = t376;
    *(uint8_t*)0x7fff001fedfc = t377;
    *(uint8_t*)0x7fff001fedfb = t378;
    *(uint8_t*)0x7fff001fedfa = t379;
    *(uint8_t*)0x7fff001fedf9 = t380;
    *(uint64_t*)0x7fff001fedf8 = v3854;

    // 0x180e73c04: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t381;
    *(uint8_t*)0x7fff001fed36 = t382;
    *(uint8_t*)0x7fff001fed35 = t383;
    *(uint8_t*)0x7fff001fed34 = t384;
    *(uint8_t*)0x7fff001fed33 = t385;
    *(uint8_t*)0x7fff001fed32 = t386;
    *(uint8_t*)0x7fff001fed31 = t387;
    *(uint64_t*)0x7fff001fed30 = v3867;

    // 0x180e73c12: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t388;
    *(uint8_t*)0x7fff001fed9e = t389;
    *(uint8_t*)0x7fff001fed9d = t390;
    *(uint8_t*)0x7fff001fed9c = t391;
    *(uint8_t*)0x7fff001fed9b = t392;
    *(uint8_t*)0x7fff001fed9a = t393;
    *(uint8_t*)0x7fff001fed99 = t394;
    *(uint64_t*)0x7fff001fed98 = v3880;

    // 0x180e73c20: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t395;
    *(uint8_t*)0x7fff001fed1e = t396;
    *(uint8_t*)0x7fff001fed1d = t397;
    *(uint8_t*)0x7fff001fed1c = t398;
    *(uint8_t*)0x7fff001fed1b = t399;
    *(uint8_t*)0x7fff001fed1a = t400;
    *(uint8_t*)0x7fff001fed19 = t401;
    *(uint64_t*)0x7fff001fed18 = v3893;

    // 0x180e73c2e: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t402;
    *(uint8_t*)0x7fff001fed26 = t403;
    *(uint8_t*)0x7fff001fed25 = t404;
    *(uint8_t*)0x7fff001fed24 = t405;
    *(uint8_t*)0x7fff001fed23 = t406;
    *(uint8_t*)0x7fff001fed22 = t407;
    *(uint8_t*)0x7fff001fed21 = t408;
    *(uint64_t*)0x7fff001fed20 = v3906;

    // 0x180e73c3c: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3919;

    // 0x180e73c4a: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3932;

    // 0x180e73c5b: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x180e73cbd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4060;

    // 0x180e73ccb: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4060;

    // 0x180e73cef: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v4107;

    // 0x180e73d99: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4297;

    // 0x180e73dcc: mov dword ptr [r13 + r14], r11d
    *(uint8_t*)0x907 = 0x0;
    *(uint8_t*)0x906 = 0x0;
    *(uint8_t*)0x905 = 0x0;
    *(uint8_t*)0x904 = 0x1;
    *(uint32_t*)0x904 = 0x1;

    // 0x180e73e28: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4470;

    // 0x180e73e4d: mov qword ptr [r9 + rbx], r11
    *(uint64_t*)0x7fff001fed70 = v4470;

    // 0x180e73e9a: mov dword ptr [r11 + rbx], edx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180e74047: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4049;

    // 0x180e74052: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5075;

    // 0x180e7412d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5326;

    // 0x180e74138: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v5348;

    // 0x180e74182: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5435;

    // 0x180e7419d: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5459;

    // 0x180e7425f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5700;

    // 0x180e74276: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x79a5548724788a3a;

    // 0x180e742c0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16a60b2473e43eb5;

    // 0x180e742c9: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5827;

    // 0x180e74314: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x98e88f029477adf5;

    // 0x180e74322: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5935;

    // 0x180e7432f: mov dword ptr [rbp - 0x84], edx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x180e743db: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6156;

    // 0x180e743f3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf8fc81bc2f98278;

    // 0x180e74436: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x43c27280df34bc70;

    // 0x180e7447a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4d113b0cfffb146d;

    // 0x180e7448e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6367;

    // 0x180e744f8: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v6517;

    // 0x180e7455f: and ecx, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x180e745ee: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6806;

    // 0x180e74602: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6802;

    // 0x180e74627: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v6896;

    // 0x180e74674: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6976;

    // 0x180e746c7: cmp rdx, rbx
    *(bytes<0>*)<sym> = v7045;

    // 0x180e746d1: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e74736: lea r8d, [rcx + r9]
    *(bytes<0>*)<sym> = t424;

    // 0x180e7473a: and r8d, r15d
    *(bytes<0>*)<sym> = t425;

    // 0x180e74753: cmp r10d, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x180e7475a: lea ebx, [r14 + r12]
    *(bytes<0>*)<sym> = t427;

    // 0x180e7475e: add eax, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x180e74769: and edx, r15d
    *(bytes<0>*)<sym> = t429;

    // 0x180e74777: add ecx, r10d
    *(bytes<0>*)<sym> = t430;

    // 0x180e7477c: cmp esi, edx
    *(bytes<0>*)<sym> = t431;

    // 0x180e74783: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t432;

    // 0x180e7478c: and edx, r14d
    *(bytes<0>*)<sym> = t433;

    // 0x180e7478f: or edx, eax
    *(bytes<0>*)<sym> = t434;

    // 0x180e74791: add edx, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x180e747b2: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t436;
    *(uint8_t*)0x7fff001fedf6 = t437;
    *(uint8_t*)0x7fff001fedf5 = t438;
    *(uint8_t*)0x7fff001fedf4 = t439;
    *(uint8_t*)0x7fff001fedf3 = t440;
    *(uint8_t*)0x7fff001fedf2 = t441;
    *(uint8_t*)0x7fff001fedf1 = t442;
    *(uint64_t*)0x7fff001fedf0 = v7456;

    // 0x180e74832: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x180e74835: and edi, r15d
    *(bytes<0>*)<sym> = t444;

    // 0x180e74847: cmp esi, edi
    *(bytes<0>*)<sym> = t445;

    // 0x180e7484c: add r12d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x180e7484f: add r11d, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x180e74860: add eax, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x180e74863: and esi, r15d
    *(bytes<0>*)<sym> = t449;

    // 0x180e74869: cmp ebx, esi
    *(bytes<0>*)<sym> = t450;

    // 0x180e74871: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t451;

    // 0x180e7487c: and esi, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x180e7487e: or esi, r10d
    *(bytes<0>*)<sym> = t453;

    // 0x180e74881: add esi, eax
    *(bytes<0>*)<sym> = t454;

    // 0x180e748af: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t455;
    *(uint8_t*)0x7fff001fee06 = t456;
    *(uint8_t*)0x7fff001fee05 = t457;
    *(uint8_t*)0x7fff001fee04 = t458;
    *(uint8_t*)0x7fff001fee03 = t459;
    *(uint8_t*)0x7fff001fee02 = t460;
    *(uint8_t*)0x7fff001fee01 = t461;
    *(uint64_t*)0x7fff001fee00 = v7853;

    // 0x180e74979: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e74981: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xfe324d66;

    // 0x180e749a2: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e749b8: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0xfcdd3add;

    // 0x180e749c5: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0xdd3add;

    // 0x180e74a72: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v8445;

    // 0x180e74a7d: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t462;
    *(uint8_t*)0x7fff001fee7e = t463;
    *(uint8_t*)0x7fff001fee7d = t464;
    *(uint8_t*)0x7fff001fee7c = t465;
    *(uint8_t*)0x7fff001fee7b = t466;
    *(uint8_t*)0x7fff001fee7a = t467;
    *(uint8_t*)0x7fff001fee79 = t468;
    *(uint64_t*)0x7fff001fee78 = v8458;

    // 0x180e74a86: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v8471;

    // 0x180e74a8f: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v8484;

    // 0x180e74a97: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t483;
    *(uint8_t*)0x7fff001fef36 = t484;
    *(uint8_t*)0x7fff001fef35 = t485;
    *(uint8_t*)0x7fff001fef34 = t486;
    *(uint8_t*)0x7fff001fef33 = t487;
    *(uint8_t*)0x7fff001fef32 = t488;
    *(uint8_t*)0x7fff001fef31 = t489;
    *(uint64_t*)0x7fff001fef30 = v7929;

    // 0x180e74a9f: mov qword ptr [r12 + 0x120], r14
    *(uint64_t*)0x7fff001fef60 = v7991;

    // 0x180e74aa7: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8343;

    // 0x180e74b0b: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8635;

    // 0x180e74b13: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8643;

    // 0x180e74b44: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8693;

    // 0x180e74b59: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8714;

    // 0x1803db41e: call 0x1800102ba
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1803db423;

    // 0x1800102ba: push r15
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v8979;

    // 0x1800102bc: push r14
    *(uint8_t*)0x7fff001fefef = t497;
    *(uint8_t*)0x7fff001fefee = t498;
    *(uint8_t*)0x7fff001fefed = t499;
    *(uint8_t*)0x7fff001fefeb = t500;
    *(uint8_t*)0x7fff001fefea = t501;
    *(uint8_t*)0x7fff001fefe9 = t502;
    *(uint64_t*)0x7fff001fefe8 = v8983;

    // 0x1800102be: push r13
    *(uint8_t*)0x7fff001fefe7 = t503;
    *(uint8_t*)0x7fff001fefe6 = t504;
    *(uint8_t*)0x7fff001fefe5 = t505;
    *(uint8_t*)0x7fff001fefe3 = t506;
    *(uint8_t*)0x7fff001fefe2 = t507;
    *(uint8_t*)0x7fff001fefe1 = t508;
    *(uint64_t*)0x7fff001fefe0 = v9003;

    // 0x1800102c0: push r12
    *(uint64_t*)0x7fff001fefd8 = v8993;

    // 0x1800102c2: push rsi
    *(uint64_t*)0x7fff001fefd0 = v8999;

    // 0x1800102c3: push rdi
    *(uint8_t*)0x7fff001fefcf = t509;
    *(uint8_t*)0x7fff001fefce = t510;
    *(uint8_t*)0x7fff001fefcd = t511;
    *(uint8_t*)0x7fff001fefcc = t512;
    *(uint8_t*)0x7fff001fefcb = t513;
    *(uint8_t*)0x7fff001fefca = t514;
    *(uint8_t*)0x7fff001fefc9 = t515;
    *(uint64_t*)0x7fff001fefc8 = v8957;

    // 0x1800102c4: push rbx
    *(uint8_t*)0x7fff001fefc7 = t516;
    *(uint8_t*)0x7fff001fefc6 = t517;
    *(uint8_t*)0x7fff001fefc5 = t518;
    *(uint8_t*)0x7fff001fefc4 = t519;
    *(uint8_t*)0x7fff001fefc3 = t520;
    *(uint8_t*)0x7fff001fefc2 = t521;
    *(uint8_t*)0x7fff001fefc1 = t522;
    *(uint64_t*)0x7fff001fefc0 = v8991;

    // 0x1800102fb: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1803db42b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1803db430;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t523;
    *(uint8_t*)0x7fff001fee4e = t524;
    *(uint8_t*)0x7fff001fee4d = t525;
    *(uint8_t*)0x7fff001fee4c = t526;
    *(uint8_t*)0x7fff001fee4b = t527;
    *(uint8_t*)0x7fff001fee4a = t528;
    *(uint8_t*)0x7fff001fee49 = t529;
    *(uint64_t*)0x7fff001fee48 = v9200;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9131;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9269;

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
    *(uint8_t*)0x7fff001fee7f = t530;
    *(uint8_t*)0x7fff001fee7e = t531;
    *(uint8_t*)0x7fff001fee7d = t532;
    *(uint8_t*)0x7fff001fee7c = t533;
    *(uint8_t*)0x7fff001fee7b = t534;
    *(uint8_t*)0x7fff001fee7a = t535;
    *(uint8_t*)0x7fff001fee79 = t536;
    *(uint64_t*)0x7fff001fee78 = v8963;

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
    *(uint64_t*)0x7fff001fee28 = v9283;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t537;
    *(uint8_t*)0x7fff001fee26 = t538;
    *(uint8_t*)0x7fff001fee25 = t539;
    *(uint8_t*)0x7fff001fee24 = t540;
    *(uint8_t*)0x7fff001fee23 = t541;
    *(uint8_t*)0x7fff001fee22 = t542;
    *(uint8_t*)0x7fff001fee21 = t543;
    *(uint64_t*)0x7fff001fee20 = v9197;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9394;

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
    *(uint8_t*)0x7fff001feebf = t544;
    *(uint8_t*)0x7fff001feebe = t545;
    *(uint8_t*)0x7fff001feebd = t546;
    *(uint8_t*)0x7fff001feebc = t547;
    *(uint8_t*)0x7fff001feebb = t548;
    *(uint8_t*)0x7fff001feeba = t549;
    *(uint8_t*)0x7fff001feeb9 = t550;
    *(uint64_t*)0x7fff001feeb8 = v9150;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t551;
    *(uint8_t*)0x7fff001feec6 = t552;
    *(uint8_t*)0x7fff001feec5 = t553;
    *(uint8_t*)0x7fff001feec4 = t554;
    *(uint8_t*)0x7fff001feec3 = t555;
    *(uint8_t*)0x7fff001feec2 = t556;
    *(uint8_t*)0x7fff001feec1 = t557;
    *(uint64_t*)0x7fff001feec0 = v9157;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8975;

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
    *(uint8_t*)0x7fff001feee7 = t558;
    *(uint8_t*)0x7fff001feee6 = t559;
    *(uint8_t*)0x7fff001feee5 = t560;
    *(uint8_t*)0x7fff001feee4 = t561;
    *(uint8_t*)0x7fff001feee3 = t562;
    *(uint8_t*)0x7fff001feee2 = t563;
    *(uint8_t*)0x7fff001feee1 = t564;
    *(uint64_t*)0x7fff001feee0 = v9215;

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
    *(uint8_t*)0x7fff001feeff = t565;
    *(uint8_t*)0x7fff001feefe = t566;
    *(uint8_t*)0x7fff001feefd = t567;
    *(uint8_t*)0x7fff001feefc = t568;
    *(uint8_t*)0x7fff001feefb = t569;
    *(uint8_t*)0x7fff001feefa = t570;
    *(uint8_t*)0x7fff001feef9 = t571;
    *(uint64_t*)0x7fff001feef8 = v9212;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9410;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9558;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t572;
    *(uint8_t*)0x7fff001fef0e = t573;
    *(uint8_t*)0x7fff001fef0d = t574;
    *(uint8_t*)0x7fff001fef0c = t575;
    *(uint8_t*)0x7fff001fef0b = t576;
    *(uint8_t*)0x7fff001fef0a = t577;
    *(uint8_t*)0x7fff001fef09 = t578;
    *(uint64_t*)0x7fff001fef08 = v8985;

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
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v9407;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9206;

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
    *(uint64_t*)0x7fff001fef60 = v9203;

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
    *(uint8_t*)0x7fff001fef7f = t586;
    *(uint8_t*)0x7fff001fef7e = t587;
    *(uint8_t*)0x7fff001fef7d = t588;
    *(uint8_t*)0x7fff001fef7c = t589;
    *(uint8_t*)0x7fff001fef7b = t590;
    *(uint8_t*)0x7fff001fef7a = t591;
    *(uint8_t*)0x7fff001fef79 = t592;
    *(uint64_t*)0x7fff001fef78 = v9209;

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
    *(uint64_t*)0x7fff001fefb0 = v9571;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t593;
    *(uint8_t*)0x7fff001fefbe = t594;
    *(uint8_t*)0x7fff001fefbd = t595;
    *(uint8_t*)0x7fff001fefbc = t596;
    *(uint8_t*)0x7fff001fefbb = t597;
    *(uint8_t*)0x7fff001fefba = t598;
    *(uint8_t*)0x7fff001fefb9 = t599;
    *(uint64_t*)0x7fff001fefb8 = v9013;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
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
    *(uint64_t*)0x7fff001fefd0 = v9017;

    // 0x1803db43a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9837;

    // 0x1800e147c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9870;

    // 0x1800e1480: mov dword ptr [r12 + 0x198], 0xf171602c
    *(uint32_t*)0x7fff001fefd8 = 0xf171602c;

    // 0x1800e1496: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v9896;

    // 0x1800e14a8: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v9909;

    // 0x1800e14bd: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v9924;

    // 0x180e42239: push rbp
    *(uint8_t*)0x7fff001fee37 = t593;
    *(uint8_t*)0x7fff001fee36 = t594;
    *(uint8_t*)0x7fff001fee35 = t595;
    *(uint8_t*)0x7fff001fee34 = t596;
    *(uint8_t*)0x7fff001fee33 = t597;
    *(uint8_t*)0x7fff001fee32 = t598;
    *(uint8_t*)0x7fff001fee31 = t599;
    *(uint64_t*)0x7fff001fee30 = v9013;

    // 0x180e42248: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9985;

    // 0x180e42254: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t600;
    *(uint8_t*)0x7fff001fedd6 = t601;
    *(uint8_t*)0x7fff001fedd5 = t602;
    *(uint8_t*)0x7fff001fedd4 = t603;
    *(uint8_t*)0x7fff001fedd3 = t604;
    *(uint8_t*)0x7fff001fedd2 = t605;
    *(uint8_t*)0x7fff001fedd1 = t606;
    *(uint64_t*)0x7fff001fedd0 = v9998;

    // 0x180e4225d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t607;
    *(uint8_t*)0x7fff001fed9e = t608;
    *(uint8_t*)0x7fff001fed9d = t609;
    *(uint8_t*)0x7fff001fed9c = t610;
    *(uint8_t*)0x7fff001fed9b = t611;
    *(uint8_t*)0x7fff001fed9a = t612;
    *(uint8_t*)0x7fff001fed99 = t613;
    *(uint64_t*)0x7fff001fed98 = v10011;

    // 0x180e4228b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa79653c8bfa43b;

    // 0x180e422a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa79653c8bfa43c;

    // 0x180e422a8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10068;

    // 0x180e422b6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t614;
    *(uint8_t*)0x7fff001fee26 = t615;
    *(uint8_t*)0x7fff001fee25 = t616;
    *(uint8_t*)0x7fff001fee24 = t617;
    *(uint8_t*)0x7fff001fee23 = t618;
    *(uint8_t*)0x7fff001fee22 = t619;
    *(uint8_t*)0x7fff001fee21 = t620;
    *(uint64_t*)0x7fff001fee20 = v10083;

    // 0x180e422cf: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10120;

    // 0x180e422e5: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t621;
    *(uint8_t*)0x7fff001fecfe = t622;
    *(uint8_t*)0x7fff001fecfd = t623;
    *(uint8_t*)0x7fff001fecfc = t624;
    *(uint8_t*)0x7fff001fecfb = t625;
    *(uint8_t*)0x7fff001fecfa = t626;
    *(uint8_t*)0x7fff001fecf9 = t627;
    *(uint64_t*)0x7fff001fecf8 = v10153;

    // 0x180e422f4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t628;
    *(uint8_t*)0x7fff001fecf6 = t629;
    *(uint8_t*)0x7fff001fecf5 = t630;
    *(uint8_t*)0x7fff001fecf4 = t631;
    *(uint8_t*)0x7fff001fecf3 = t632;
    *(uint8_t*)0x7fff001fecf2 = t633;
    *(uint8_t*)0x7fff001fecf1 = t634;
    *(uint64_t*)0x7fff001fecf0 = v10166;

    // 0x180e42303: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t635;
    *(uint8_t*)0x7fff001fed96 = t636;
    *(uint8_t*)0x7fff001fed95 = t637;
    *(uint8_t*)0x7fff001fed94 = t638;
    *(uint8_t*)0x7fff001fed93 = t639;
    *(uint8_t*)0x7fff001fed92 = t640;
    *(uint8_t*)0x7fff001fed91 = t641;
    *(uint64_t*)0x7fff001fed90 = v10179;

    // 0x180e42312: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10192;

    // 0x180e42321: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v10205;

    // 0x180e42330: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10218;

    // 0x180e4233c: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10231;

    // 0x180e4234b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10244;

    // 0x180e4244d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v10026;

    // 0x180e4245b: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v9833;

    // 0x180e42468: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t642;
    *(uint8_t*)0x7fff001fee1e = t643;
    *(uint8_t*)0x7fff001fee1d = t644;
    *(uint8_t*)0x7fff001fee1c = t645;
    *(uint8_t*)0x7fff001fee1b = t646;
    *(uint8_t*)0x7fff001fee1a = t647;
    *(uint8_t*)0x7fff001fee19 = t648;
    *(uint64_t*)0x7fff001fee18 = v10555;

    // 0x180e4246c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t649;
    *(uint8_t*)0x7fff001fedde = t650;
    *(uint8_t*)0x7fff001feddd = t651;
    *(uint8_t*)0x7fff001feddc = t652;
    *(uint8_t*)0x7fff001feddb = t653;
    *(uint8_t*)0x7fff001fedda = t654;
    *(uint8_t*)0x7fff001fedd9 = t655;
    *(uint64_t*)0x7fff001fedd8 = v10024;

    // 0x180e424b9: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e424c3: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e424f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v10793;

    // 0x180e4252b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10858;

    // 0x180e42549: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x180e425af: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v10720;

    // 0x180e425ee: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v10927;

    // 0x180e42618: cmp r15, r8
    *(bytes<0>*)<sym> = v11199;

    // 0x180e4261f: cmp rcx, r15
    *(bytes<0>*)<sym> = v11208;

    // 0x180e42625: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e42638: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v11299;

    // 0x180e4264d: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v11289;

    // 0x180e42657: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v11353;

    // 0x180e42665: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v11378;

    // 0x180e42674: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v11319;

    // 0x180e4267b: cmp r12, r8
    *(bytes<0>*)<sym> = v11289;

    // 0x180e42682: mov dword ptr [rbp - 0xcc], edi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180e42688: cmp rsi, r8
    *(bytes<0>*)<sym> = v11353;

    // 0x180e4268f: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v11450;

    // 0x180e427b6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11828;

    // 0x180e42808: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11928;

    // 0x180e4281c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5bcf571f038cdaac;

    // 0x180e42823: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v11964;

    // 0x180e4283c: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x3c5c580;

    // 0x180e42863: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t656;
    *(uint8_t*)0x7fff001fedc6 = t657;
    *(uint8_t*)0x7fff001fedc5 = t658;
    *(uint8_t*)0x7fff001fedc4 = t659;
    *(uint8_t*)0x7fff001fedc3 = t660;
    *(uint8_t*)0x7fff001fedc2 = t661;
    *(uint8_t*)0x7fff001fedc1 = t662;
    *(uint64_t*)0x7fff001fedc0 = v12068;

    // 0x180e42967: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12360;

    // 0x180e4297b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12380;

    // 0x180e4299b: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v12409;

    // 0x180e42aa0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12712;

    // 0x180e42b07: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v12840;

    // 0x180e42bc6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v13066;

    // 0x180e42be5: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v12940;

    // 0x180e42c1d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf889441b8f3cba8;

    // 0x180e42c37: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v13195;

    // 0x180e42c85: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v13276;

    // 0x180e42cb0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v13258;

    // 0x180e42cf6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v13420;

    // 0x180e42d1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8d0b68b3;

    // 0x180e42d22: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8d0b69ff;

    // 0x180e42d4d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e42d5e: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x8d0b69ff;

    // 0x180e42e63: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13924;

    // 0x180e42ea1: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v14002;

    // 0x180e42ec7: mov qword ptr [rdx], r9
    *(uint64_t*)0x7fff001fee40 = v13428;

    // 0x180e42eca: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t663;
    *(uint8_t*)0x7fff001fee7e = t664;
    *(uint8_t*)0x7fff001fee7d = t665;
    *(uint8_t*)0x7fff001fee7c = t666;
    *(uint8_t*)0x7fff001fee7b = t667;
    *(uint8_t*)0x7fff001fee7a = t668;
    *(uint8_t*)0x7fff001fee79 = t669;
    *(uint64_t*)0x7fff001fee78 = v14049;

    // 0x180e42f05: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v13212;

    // 0x180e42f18: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xffffff198d0b68b3;

    // 0x180e42f21: cmp r10, r8
    *(bytes<0>*)<sym> = 0x20302001166;

    // 0x180e42f58: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v13414;

    // 0x180e42f66: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t670;
    *(uint8_t*)0x7fff001feebe = t671;
    *(uint8_t*)0x7fff001feebd = t672;
    *(uint8_t*)0x7fff001feebc = t673;
    *(uint8_t*)0x7fff001feebb = t674;
    *(uint8_t*)0x7fff001feeba = t675;
    *(uint8_t*)0x7fff001feeb9 = t676;
    *(uint64_t*)0x7fff001feeb8 = v14287;

    // 0x180e42f82: cmp rdx, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = v14328;

    // 0x180e42fb5: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v14386;

    // 0x180e42fbf: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v14360;

    // 0x180e43034: mov qword ptr [r11 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t677;
    *(uint8_t*)0x7fff001feec6 = t678;
    *(uint8_t*)0x7fff001feec5 = t679;
    *(uint8_t*)0x7fff001feec4 = t680;
    *(uint8_t*)0x7fff001feec3 = t681;
    *(uint8_t*)0x7fff001feec2 = t682;
    *(uint8_t*)0x7fff001feec1 = t683;
    *(uint64_t*)0x7fff001feec0 = v14557;

    // 0x180e43084: mov qword ptr [r11 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t684;
    *(uint8_t*)0x7fff001fef0e = t685;
    *(uint8_t*)0x7fff001fef0d = t686;
    *(uint8_t*)0x7fff001fef0c = t687;
    *(uint8_t*)0x7fff001fef0b = t688;
    *(uint8_t*)0x7fff001fef0a = t689;
    *(uint8_t*)0x7fff001fef09 = t690;
    *(uint64_t*)0x7fff001fef08 = v14665;

    // 0x180e430d5: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14769;

    // 0x180e43128: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v14862;

    // 0x180e43144: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v14907;

    // 0x180e4317c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v14980;

    // 0x180e43191: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15009;

    // 0x180e43217: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v15140;

    // 0x180e43222: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v15155;

    // 0x180e43237: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15172;

    // 0x180e43242: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15187;

    // 0x180e43270: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0xfc;
    *(uint8_t*)0x7fff001fef66 = 0x2d;
    *(uint8_t*)0x7fff001fef65 = 0xd6;
    *(uint8_t*)0x7fff001fef64 = 0xe0;
    *(uint8_t*)0x7fff001fef63 = 0xa7;
    *(uint8_t*)0x7fff001fef62 = 0xbe;
    *(uint8_t*)0x7fff001fef61 = 0xfa;
    *(uint64_t*)0x7fff001fef60 = v15237;

    // 0x180e43295: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15276;

    // 0x180e432fc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v15434;

    // 0x180e4332a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15491;

    // 0x180e43354: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v15540;

    // 0x180e4336d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xe3;
    *(uint8_t*)0x7fff001fefee = 0xb7;
    *(uint8_t*)0x7fff001fefed = 0xb4;
    *(uint8_t*)0x7fff001fefeb = 0x24;
    *(uint8_t*)0x7fff001fefea = 0x2b;
    *(uint8_t*)0x7fff001fefe9 = 0x46;
    *(uint64_t*)0x7fff001fefe8 = v15561;

    // 0x180e4338d: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x5f;
    *(uint8_t*)0x7fff001feff6 = 0xcc;
    *(uint8_t*)0x7fff001feff5 = 0xcc;
    *(uint8_t*)0x7fff001feff4 = 0x23;
    *(uint8_t*)0x7fff001feff3 = 0x58;
    *(uint8_t*)0x7fff001feff2 = 0xe0;
    *(uint8_t*)0x7fff001feff1 = 0x11;
    *(uint64_t*)0x7fff001feff0 = v15600;

    // 0x180c43296: push rbp
    *(uint8_t*)0x7fff001fee37 = t691;
    *(uint8_t*)0x7fff001fee36 = t692;
    *(uint8_t*)0x7fff001fee35 = t693;
    *(uint8_t*)0x7fff001fee34 = t694;
    *(uint8_t*)0x7fff001fee33 = t695;
    *(uint8_t*)0x7fff001fee32 = t696;
    *(uint8_t*)0x7fff001fee31 = t697;
    *(uint64_t*)0x7fff001fee30 = v15719;

    // 0x180c432a5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v15746;

    // 0x180c432ae: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t698;
    *(uint8_t*)0x7fff001fee1e = t699;
    *(uint8_t*)0x7fff001fee1d = t700;
    *(uint8_t*)0x7fff001fee1c = t701;
    *(uint8_t*)0x7fff001fee1b = t702;
    *(uint8_t*)0x7fff001fee1a = t703;
    *(uint8_t*)0x7fff001fee19 = t704;
    *(uint64_t*)0x7fff001fee18 = v15759;

    // 0x180c432b7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t705;
    *(uint8_t*)0x7fff001fee16 = t706;
    *(uint8_t*)0x7fff001fee15 = t707;
    *(uint8_t*)0x7fff001fee14 = t708;
    *(uint8_t*)0x7fff001fee13 = t709;
    *(uint8_t*)0x7fff001fee12 = t710;
    *(uint8_t*)0x7fff001fee11 = t711;
    *(uint64_t*)0x7fff001fee10 = v15772;

    // 0x180c432e4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbaf78d5abd98cd21;

    // 0x180c432ed: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v15815;

    // 0x180c432fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbaf78d5abd98cd22;

    // 0x180c4332a: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v15881;

    // 0x180c43358: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t712;
    *(uint8_t*)0x7fff001fee06 = t713;
    *(uint8_t*)0x7fff001fee05 = t714;
    *(uint8_t*)0x7fff001fee04 = t715;
    *(uint8_t*)0x7fff001fee03 = t716;
    *(uint8_t*)0x7fff001fee02 = t717;
    *(uint8_t*)0x7fff001fee01 = t718;
    *(uint64_t*)0x7fff001fee00 = v15933;

    // 0x180c43364: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t719;
    *(uint8_t*)0x7fff001fedf6 = t720;
    *(uint8_t*)0x7fff001fedf5 = t721;
    *(uint8_t*)0x7fff001fedf4 = t722;
    *(uint8_t*)0x7fff001fedf3 = t723;
    *(uint8_t*)0x7fff001fedf2 = t724;
    *(uint8_t*)0x7fff001fedf1 = t725;
    *(uint64_t*)0x7fff001fedf0 = v15946;

    // 0x180c43370: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t726;
    *(uint8_t*)0x7fff001fed5e = t727;
    *(uint8_t*)0x7fff001fed5d = t728;
    *(uint8_t*)0x7fff001fed5c = t729;
    *(uint8_t*)0x7fff001fed5b = t730;
    *(uint8_t*)0x7fff001fed5a = t731;
    *(uint8_t*)0x7fff001fed59 = t732;
    *(uint64_t*)0x7fff001fed58 = v15959;

    // 0x180c4337f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v15972;

    // 0x180c4338b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v15985;

    // 0x180c4339c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v16000;

    // 0x180c433ca: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x78ccc7df4128cf60;

    // 0x180c433e5: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t733;
    *(uint8_t*)0x7fff001fed66 = t734;
    *(uint8_t*)0x7fff001fed65 = t735;
    *(uint8_t*)0x7fff001fed64 = t736;
    *(uint8_t*)0x7fff001fed63 = t737;
    *(uint8_t*)0x7fff001fed62 = t738;
    *(uint8_t*)0x7fff001fed61 = t739;
    *(uint64_t*)0x7fff001fed60 = v15785;

    // 0x180c43419: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v15916;

    // 0x180c43432: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v16162;

    // 0x180c43478: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x888a80a4a3;

    // 0x180c43481: cmp r11, r8
    *(bytes<0>*)<sym> = 0x15014842;

    // 0x180c43494: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v16299;

    // 0x180c434bf: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t740;
    *(uint8_t*)0x7fff001fee2e = t741;
    *(uint8_t*)0x7fff001fee2d = t742;
    *(uint8_t*)0x7fff001fee2c = t743;
    *(uint8_t*)0x7fff001fee2b = t744;
    *(uint8_t*)0x7fff001fee2a = t745;
    *(uint8_t*)0x7fff001fee29 = t746;
    *(uint64_t*)0x7fff001fee28 = v16356;

    // 0x180c435ed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9915274a0b640163;

    // 0x180c435fb: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16720;

    // 0x180c436ae: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v16929;

    // 0x180c436e5: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v15442;

    // 0x180c43704: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed48 = v17023;

    // 0x180c43721: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1bb775c398b88322;

    // 0x180c43753: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v17122;

    // 0x180c43761: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v17151;

    // 0x180c4384e: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v17421;

    // 0x180c4389d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd380d5ffb0c1ad5;

    // 0x180c438d2: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v17575;

    // 0x180c43907: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ba2027c76981d88;

    // 0x180c43a13: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v17950;

    // 0x180c43a52: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v18004;

    // 0x180c43a5c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t754;
    *(uint8_t*)0x7fff001fee2e = t755;
    *(uint8_t*)0x7fff001fee2d = t756;
    *(uint8_t*)0x7fff001fee2c = t757;
    *(uint8_t*)0x7fff001fee2b = t758;
    *(uint8_t*)0x7fff001fee2a = t759;
    *(uint8_t*)0x7fff001fee29 = t760;
    *(uint64_t*)0x7fff001fee28 = v18025;

    // 0x180c43ac6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18176;

    // 0x180c43b4c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v18280;

    // 0x180c43b6b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v18307;

    // 0x180c43b89: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v18348;

    // 0x180c43bab: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t761;
    *(uint8_t*)0x7fff001fee16 = t762;
    *(uint8_t*)0x7fff001fee15 = t763;
    *(uint8_t*)0x7fff001fee14 = t764;
    *(uint8_t*)0x7fff001fee13 = t765;
    *(uint8_t*)0x7fff001fee12 = t766;
    *(uint8_t*)0x7fff001fee11 = t767;
    *(uint64_t*)0x7fff001fee10 = v18403;

    // 0x180c43bca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v18441;

    // 0x180c43c15: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v18528;

    // 0x180c43c21: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v18545;

    // 0x180c43c52: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v18607;

    // 0x180c43c81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v18663;

    // 0x180c43cbf: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x61;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0x81;
    *(uint8_t*)0x7fff001fee43 = 0xb5;
    *(uint8_t*)0x7fff001fee42 = 0xaf;
    *(uint8_t*)0x7fff001fee41 = 0xc6;
    *(uint64_t*)0x7fff001fee40 = v18739;

    // 0x180c43cc3: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t768;
    *(uint8_t*)0x7fff001fee7e = t769;
    *(uint8_t*)0x7fff001fee7d = t770;
    *(uint8_t*)0x7fff001fee7c = t771;
    *(uint8_t*)0x7fff001fee7b = t772;
    *(uint8_t*)0x7fff001fee7a = t773;
    *(uint8_t*)0x7fff001fee79 = t774;
    *(uint64_t*)0x7fff001fee78 = v18729;

    // 0x180c43d07: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t775;
    *(uint8_t*)0x7fff001feebe = t776;
    *(uint8_t*)0x7fff001feebd = t777;
    *(uint8_t*)0x7fff001feebc = t778;
    *(uint8_t*)0x7fff001feebb = t779;
    *(uint8_t*)0x7fff001feeba = t780;
    *(uint8_t*)0x7fff001feeb9 = t781;
    *(uint64_t*)0x7fff001feeb8 = v18847;

    // 0x180c43d36: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t782;
    *(uint8_t*)0x7fff001feec6 = t783;
    *(uint8_t*)0x7fff001feec5 = t784;
    *(uint8_t*)0x7fff001feec4 = t785;
    *(uint8_t*)0x7fff001feec3 = t786;
    *(uint8_t*)0x7fff001feec2 = t787;
    *(uint8_t*)0x7fff001feec1 = t788;
    *(uint64_t*)0x7fff001feec0 = v18918;

    // 0x180c43d8e: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t789;
    *(uint8_t*)0x7fff001fef0e = t790;
    *(uint8_t*)0x7fff001fef0d = t791;
    *(uint8_t*)0x7fff001fef0c = t792;
    *(uint8_t*)0x7fff001fef0b = t793;
    *(uint8_t*)0x7fff001fef0a = t794;
    *(uint8_t*)0x7fff001fef09 = t795;
    *(uint64_t*)0x7fff001fef08 = v19014;

    // 0x180c43df2: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19125;

    // 0x180c43e26: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x17;
    *(uint8_t*)0x7fff001fefdd = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0xd2;
    *(uint8_t*)0x7fff001fefda = 0x9a;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v19176;

    // 0x180c43e42: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x82;
    *(uint8_t*)0x7fff001fefe5 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0x7f;
    *(uint8_t*)0x7fff001fefe2 = 0xae;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v19205;

    // 0x18066f449: push rbp
    *(uint8_t*)0x7fff001fee37 = t796;
    *(uint8_t*)0x7fff001fee36 = t797;
    *(uint8_t*)0x7fff001fee35 = t798;
    *(uint8_t*)0x7fff001fee34 = t799;
    *(uint8_t*)0x7fff001fee33 = t800;
    *(uint8_t*)0x7fff001fee32 = t801;
    *(uint8_t*)0x7fff001fee31 = t802;
    *(uint64_t*)0x7fff001fee30 = v19320;

    // 0x18066f45c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19347;

    // 0x18066f48a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t803;
    *(uint8_t*)0x7fff001fee1e = t804;
    *(uint8_t*)0x7fff001fee1d = t805;
    *(uint8_t*)0x7fff001fee1c = t806;
    *(uint8_t*)0x7fff001fee1b = t807;
    *(uint8_t*)0x7fff001fee1a = t808;
    *(uint8_t*)0x7fff001fee19 = t809;
    *(uint64_t*)0x7fff001fee18 = v19375;

    // 0x18066f48e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t810;
    *(uint8_t*)0x7fff001fedee = t811;
    *(uint8_t*)0x7fff001feded = t812;
    *(uint8_t*)0x7fff001fedec = t813;
    *(uint8_t*)0x7fff001fedeb = t814;
    *(uint8_t*)0x7fff001fedea = t815;
    *(uint8_t*)0x7fff001fede9 = t816;
    *(uint64_t*)0x7fff001fede8 = v19360;

    // 0x18066f4a6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19417;

    // 0x18066f559: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v19555;

    // 0x18066f572: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19651;

    // 0x18066f5bb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v19738;

    // 0x18066f5ee: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v19798;

    // 0x18066f667: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v19823;

    // 0x18066f680: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v19981;

    // 0x18066f6c3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v20061;

    // 0x18066f6d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20093;

    // 0x18066f741: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v19438;

    // 0x18066f774: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v20206;

    // 0x18066f7db: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20409;

    // 0x18066f7e5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v20427;

    // 0x18066f7f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5929de35d39b800;

    // 0x18066f802: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v20466;

    // 0x18066f838: test rax, rax
    *(bytes<0>*)<sym> = v20315;

    // 0x18066f840: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20562;

    // 0x18066f857: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v20586;

    // 0x18066f862: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x61;
    *(uint8_t*)0x7fff001fed56 = 0x98;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x81;
    *(uint8_t*)0x7fff001fed53 = 0xb5;
    *(uint8_t*)0x7fff001fed52 = 0xaf;
    *(uint8_t*)0x7fff001fed51 = 0xc6;
    *(uint64_t*)0x7fff001fed50 = v20605;

    // 0x18066f86e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t817;
    *(uint8_t*)0x7fff001fedc6 = t818;
    *(uint8_t*)0x7fff001fedc5 = t819;
    *(uint8_t*)0x7fff001fedc4 = t820;
    *(uint8_t*)0x7fff001fedc3 = t821;
    *(uint8_t*)0x7fff001fedc2 = t822;
    *(uint8_t*)0x7fff001fedc1 = t823;
    *(uint64_t*)0x7fff001fedc0 = v20618;

    // 0x18066f877: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t824;
    *(uint8_t*)0x7fff001fed2e = t825;
    *(uint8_t*)0x7fff001fed2d = t826;
    *(uint8_t*)0x7fff001fed2c = t827;
    *(uint8_t*)0x7fff001fed2b = t828;
    *(uint8_t*)0x7fff001fed2a = t829;
    *(uint8_t*)0x7fff001fed29 = t830;
    *(uint64_t*)0x7fff001fed28 = v20631;

    // 0x18066f886: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t831;
    *(uint8_t*)0x7fff001fed26 = t832;
    *(uint8_t*)0x7fff001fed25 = t833;
    *(uint8_t*)0x7fff001fed24 = t834;
    *(uint8_t*)0x7fff001fed23 = t835;
    *(uint8_t*)0x7fff001fed22 = t836;
    *(uint8_t*)0x7fff001fed21 = t837;
    *(uint64_t*)0x7fff001fed20 = v20644;

    // 0x18066f895: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t838;
    *(uint8_t*)0x7fff001fed6e = t839;
    *(uint8_t*)0x7fff001fed6d = t840;
    *(uint8_t*)0x7fff001fed6c = t841;
    *(uint8_t*)0x7fff001fed6b = t842;
    *(uint8_t*)0x7fff001fed6a = t843;
    *(uint8_t*)0x7fff001fed69 = t844;
    *(uint64_t*)0x7fff001fed68 = v20657;

    // 0x18066f8a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v20670;

    // 0x18066f8b0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t845;
    *(uint8_t*)0x7fff001fed16 = t846;
    *(uint8_t*)0x7fff001fed15 = t847;
    *(uint8_t*)0x7fff001fed14 = t848;
    *(uint8_t*)0x7fff001fed13 = t849;
    *(uint8_t*)0x7fff001fed12 = t850;
    *(uint8_t*)0x7fff001fed11 = t851;
    *(uint64_t*)0x7fff001fed10 = v20683;

    // 0x18066f8bf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v20696;

    // 0x18066fa32: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x3b932edb8;

    // 0x18066fa39: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18066fa7e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v21247;

    // 0x18066fad9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x6d;
    *(uint8_t*)0x7fff001fed86 = 0x17;
    *(uint8_t*)0x7fff001fed85 = 0x5f;
    *(uint8_t*)0x7fff001fed84 = 0x75;
    *(uint8_t*)0x7fff001fed83 = 0xd2;
    *(uint8_t*)0x7fff001fed82 = 0x9a;
    *(uint8_t*)0x7fff001fed81 = 0xd2;
    *(uint64_t*)0x7fff001fed80 = v20715;

    // 0x18066fb0a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v21410;

    // 0x18066fb1b: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v21430;

    // 0x18066fb35: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t852;
    *(uint8_t*)0x7fff001fee26 = t853;
    *(uint8_t*)0x7fff001fee25 = t854;
    *(uint8_t*)0x7fff001fee24 = t855;
    *(uint8_t*)0x7fff001fee23 = t856;
    *(uint8_t*)0x7fff001fee22 = t857;
    *(uint8_t*)0x7fff001fee21 = t858;
    *(uint64_t*)0x7fff001fee20 = v21468;

    // 0x18066fb39: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x19;
    *(uint8_t*)0x7fff001fed7e = 0x53;
    *(uint8_t*)0x7fff001fed7d = 0x75;
    *(uint8_t*)0x7fff001fed7c = 0x64;
    *(uint8_t*)0x7fff001fed7b = 0x46;
    *(uint8_t*)0x7fff001fed7a = 0xcd;
    *(uint8_t*)0x7fff001fed79 = 0x12;
    *(uint64_t*)0x7fff001fed78 = v21304;

    // 0x18066fb58: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfffffffc46cd1247;

    // 0x18066fb68: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fecdf = 0x19;
    *(uint8_t*)0x7fff001fecde = 0x53;
    *(uint8_t*)0x7fff001fecdd = 0x75;
    *(uint8_t*)0x7fff001fecdc = 0x64;
    *(uint8_t*)0x7fff001fecdb = 0x46;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x12;
    *(uint64_t*)0x7fff001fecd8 = v21304;

    // 0x18066fb76: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v21550;

    // 0x18066fb7a: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v18737;

    // 0x18066fb8e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v21583;

    // 0x18066fbac: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v21603;

    // 0x18066fbd6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v21686;

    // 0x18066fbea: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x19;
    *(uint8_t*)0x7fff001fed66 = 0x53;
    *(uint8_t*)0x7fff001fed65 = 0x75;
    *(uint8_t*)0x7fff001fed64 = 0x64;
    *(uint8_t*)0x7fff001fed63 = 0x46;
    *(uint8_t*)0x7fff001fed62 = 0xcd;
    *(uint8_t*)0x7fff001fed61 = 0x12;
    *(uint64_t*)0x7fff001fed60 = v20711;

    // 0x18066fc2d: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xfffffffe248e0000;

    // 0x18066fc6f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xffffffff72680000;

    // 0x18066fc9f: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xffe;

    // 0x18066fcc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x8d;
    *(uint8_t*)0x7fff001fed72 = 0x9a;
    *(uint8_t*)0x7fff001fed71 = 0x24;
    *(uint64_t*)0x7fff001fed70 = v22040;

    // 0x18066fcd5: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x8d980000;

    // 0x18066fce3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x32;
    *(uint8_t*)0x7fff001fed4e = 0xa6;
    *(uint8_t*)0x7fff001fed4d = 0xea;
    *(uint8_t*)0x7fff001fed4c = 0xc8;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22090;

    // 0x18066fcf1: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x8d;
    *(uint8_t*)0x7fff001fed42 = 0x9a;
    *(uint8_t*)0x7fff001fed41 = 0x24;
    *(uint64_t*)0x7fff001fed40 = v22110;

    // 0x18066fd03: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x8d;
    *(uint8_t*)0x7fff001fed32 = 0x9a;
    *(uint8_t*)0x7fff001fed31 = 0x24;
    *(uint64_t*)0x7fff001fed30 = v22138;

    // 0x18066fd0f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x6;
    *(uint8_t*)0x7fff001fee12 = 0x54;
    *(uint8_t*)0x7fff001fee11 = 0xdd;
    *(uint64_t*)0x7fff001fee10 = v22158;

    // 0x18066fd13: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x2;

    // 0x18066fd19: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x6;
    *(uint8_t*)0x7fff001fed3a = 0x54;
    *(uint8_t*)0x7fff001fed39 = 0xdd;
    *(uint64_t*)0x7fff001fed38 = v22184;

    // 0x18066fe70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t859;
    *(uint8_t*)0x7fff001fee0e = t860;
    *(uint8_t*)0x7fff001fee0d = t861;
    *(uint8_t*)0x7fff001fee0c = t862;
    *(uint8_t*)0x7fff001fee0b = t863;
    *(uint8_t*)0x7fff001fee0a = t864;
    *(uint8_t*)0x7fff001fee09 = t865;
    *(uint64_t*)0x7fff001fee08 = v22612;

    // 0x18066fee8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t866;
    *(uint8_t*)0x7fff001fedae = t867;
    *(uint8_t*)0x7fff001fedad = t868;
    *(uint8_t*)0x7fff001fedac = t869;
    *(uint8_t*)0x7fff001fedab = t870;
    *(uint8_t*)0x7fff001fedaa = t871;
    *(uint8_t*)0x7fff001feda9 = t872;
    *(uint64_t*)0x7fff001feda8 = v22753;

    // 0x18066ff3a: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v20061;

    // 0x18067003e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22905;

    // 0x180670047: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0xfb;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0xec;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0xfb;
    *(uint8_t*)0x7fff001fed91 = 0xde;
    *(uint64_t*)0x7fff001fed90 = v23157;

    // 0x18067008e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf2;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0x9;
    *(uint8_t*)0x7fff001fed9c = 0xd7;
    *(uint8_t*)0x7fff001fed9b = 0xc;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0xe0;
    *(uint64_t*)0x7fff001fed98 = v23237;

    // 0x1806700a5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23266;

    // 0x180670139: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23438;

    // 0x180670144: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23463;

    // 0x18067014b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23476;

    // 0x1806701ed: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23670;

    // 0x180670237: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x44e171535315a60b;

    // 0x18067024b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23777;

    // 0x18067027b: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x26;
    *(uint8_t*)0x7fff001fed8e = 0x5d;
    *(uint8_t*)0x7fff001fed8d = 0x1f;
    *(uint8_t*)0x7fff001fed8c = 0xd0;
    *(uint8_t*)0x7fff001fed8b = 0xfe;
    *(uint8_t*)0x7fff001fed8a = 0x72;
    *(uint8_t*)0x7fff001fed89 = 0x54;
    *(uint64_t*)0x7fff001fed88 = v23846;

    // 0x1806702bc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0x6;
    *(uint8_t*)0x7fff001feda5 = 0xa7;
    *(uint8_t*)0x7fff001feda4 = 0xd1;
    *(uint8_t*)0x7fff001feda3 = 0x5c;
    *(uint8_t*)0x7fff001feda2 = 0x5a;
    *(uint8_t*)0x7fff001feda1 = 0xcf;
    *(uint64_t*)0x7fff001feda0 = v23938;

    // 0x1806702d5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23968;

    // 0x1806702f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t873;
    *(uint8_t*)0x7fff001fedbe = t874;
    *(uint8_t*)0x7fff001fedbd = t875;
    *(uint8_t*)0x7fff001fedbc = t876;
    *(uint8_t*)0x7fff001fedbb = t877;
    *(uint8_t*)0x7fff001fedba = t878;
    *(uint8_t*)0x7fff001fedb9 = t879;
    *(uint64_t*)0x7fff001fedb8 = v23994;

    // 0x1806702fc: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v24011;
```
