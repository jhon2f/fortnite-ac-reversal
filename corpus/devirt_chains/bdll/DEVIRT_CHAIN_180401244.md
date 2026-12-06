# Devirtualized pseudocode — chain bdll_180401244

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180401244` |
| seed | `0xcc45a3174f11f7c9` |
| insns_emulated | `4000` |
| expected_insns | `2940` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802928fc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2869 |
| raw mem_writes | 13495 |
| stmts after lifting | 16364 |
| constant-only writes before fold | 3412 |
| constant-only writes after fold  | 3412 |
| byte-stores coalesced | 892 |
| stmts killed by DCE | 2643 |
| CSE duplicate RHS avoided | 9819 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.53 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff5d8
   rcx = 0x7fff00201e60
   rdx = 0x8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1802928c0
```

## CSE common sub-expressions

```
    t1 = (v12055 - v12053)
    t2 = (v12091 - v12053)
    t3 = (v12198 ^ v9016)
    t4 = (v12258 - v12251)
    t5 = (v12313 + v12251)
    t6 = (v12816 * v12818)
    t7 = (v12818 - v12809)
    t8 = (v12820 - v12809)
    t9 = (v12809 + v12832)
   t10 = (v12836 - v12832)
   t11 = (v12887 - v12885)
   t12 = -(v12903)
   t13 = concat(extract<63:8>(v12939), 0x1)
   t14 = zext<?>(v12994)
   t15 = concat(extract<63:8>(v12939), 0x46)
   t16 = concat(extract<63:8>(v12939), 0x47)
   t17 = (v13035 - v13037)
   t18 = (v13047 + v13037)
   t19 = (v13294 - v13292)
   t20 = (v12251 - v13292)
   t21 = (v13364 - v13366)
   t22 = (v13378 + v13366)
   t23 = (v13575 - v13577)
   t24 = (v13587 + v13577)
   t25 = (v14846 ^ v14844)
   t26 = (v14848 * v14844)
   t27 = (v14859 >> 0x3c)
   t28 = (v14868 >> 0x20)
   t29 = (v14870 >> (zext<64>(extract<7:0>(v14861)) & 0x3f))
   t30 = (v14877 ^ v14855)
   t31 = (v14892 * v14844)
   t32 = (v14907 ^ v14905)
   t33 = (v14909 * v14905)
   t34 = (v14920 >> 0x3c)
   t35 = (v14929 >> 0x20)
   t36 = (v14931 >> (zext<64>(extract<7:0>(v14922)) & 0x3f))
   t37 = (v14938 ^ v14916)
   t38 = (v14954 ^ v14952)
   t39 = (v14956 * v14952)
   t40 = (v14967 >> 0x3c)
   t41 = (v14976 >> 0x20)
   t42 = (v14978 >> (zext<64>(extract<7:0>(v14969)) & 0x3f))
   t43 = (v14945 * v14905)
   t44 = (v14985 ^ v14963)
   t45 = (v14996 * v14952)
   t46 = (v15003 ^ v14992)
   t47 = (v15016 ^ v15014)
   t48 = (v15018 * v15014)
   t49 = (v15029 >> 0x3c)
   t50 = (v15038 >> 0x20)
   t51 = (v15040 >> (zext<64>(extract<7:0>(v15031)) & 0x3f))
   t52 = (v15054 ^ v15007)
   t53 = (v15047 ^ v15025)
   t54 = (v15063 * v15014)
   t55 = (v15070 ^ v14992)
   t56 = (v15081 ^ v15074)
   t57 = (v14903 ^ v14992)
   t58 = (v15108 + v15090)
   t59 = (v15083 | v15056)
   t60 = concat(0x0, ((v15130 == 1) ? 0x1 : 0x0))
   t61 = (v14830 ^ v15134)
   t62 = (v15136 * v15134)
   t63 = (v15147 >> 0x3c)
   t64 = (v15156 >> 0x20)
   t65 = (v15158 >> (zext<64>(extract<7:0>(v15149)) & 0x3f))
   t66 = (v15165 ^ v15143)
   t67 = (v15172 * v15134)
   t68 = (v15179 ^ v14992)
   t69 = concat(0x0, ((v15205 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v15279)
   t71 = zext<?>(v15384)
   t72 = (v15110 * v15385)
   t73 = (v15600 - v15574)
   t74 = (v15610 + v15574)
   t75 = (v15831 - v15823)
   t76 = (v15881 + v15833)
   t77 = (v15895 - v15823)
   t78 = (v16252 - v15823)
   t79 = (v16267 - v16093)
   t80 = (v16283 + v16275)
   t81 = (v15823 + v15266)
   t82 = (v16301 + v16093)
   t83 = (v16309 + v16332)
   t84 = (v16361 - v16363)
   t85 = (v16375 | v15385)
   t86 = (v16365 * v16393)
   t87 = (v16400 + v16363)
   t88 = (v16769 - v16783)
   t89 = (v16785 + v16776)
   t90 = (v16803 + v16783)
   t91 = (v16815 - v16817)
   t92 = (v16819 * v16393)
   t93 = (v16831 + v16817)
   t94 = (v16854 - v16831)
   t95 = (v16872 + v16864)
   t96 = (v16882 + v16862)
   t97 = (v16907 * v16915)
   t98 = (v16931 - v16921)
   t99 = (v16946 + v16938)
  t100 = (v16962 - v16921)
  t101 = (v16921 + v16956)
  t102 = (v16969 - v16956)
  t103 = (v16993 + v16985)
  t104 = (v17003 + v16977)
  t105 = zext<?>(v17070)
  t106 = zext<?>(v17080)
  t107 = zext<?>(v17088)
  t108 = zext<?>(v17095)
  t109 = zext<?>(v17103)
  t110 = zext<?>(v17111)
  t111 = zext<?>(v17118)
  t112 = zext<?>(v17126)
  t113 = zext<?>(v17131)
  t114 = zext<?>(v17142)
  t115 = zext<?>(v17153)
  t116 = zext<?>(v17161)
  t117 = zext<?>(v17170)
  t118 = zext<?>(v17175)
  t119 = zext<?>(v17184)
  t120 = zext<?>(v17192)
  t121 = zext<?>(v17201)
  t122 = zext<?>(v17209)
  t123 = zext<?>(v17214)
  t124 = zext<?>(v17222)
  t125 = zext<?>(v17231)
  t126 = zext<?>(v17242)
  t127 = zext<?>(v17250)
  t128 = zext<?>(v17258)
  t129 = zext<?>(v17266)
  t130 = concat(0x0, (((~(v17284) & ~(v17288)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v17300)
  t132 = zext<?>(v17311)
  t133 = zext<?>(v17319)
  t134 = zext<?>(v17329)
  t135 = zext<?>(v17340)
  t136 = zext<?>(v17351)
  t137 = zext<?>(v17359)
  t138 = zext<?>(v17369)
  t139 = concat(0x0, ((v17386 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v17403) & ~(v17407)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v17413)
  t142 = zext<?>(v17416)
  t143 = zext<?>(v17425)
  t144 = zext<?>(v17430)
  t145 = zext<?>(v17439)
  t146 = (v17448 << 0x1f)
  t147 = (v17352 | v17450)
  t148 = concat(extract<63:8>(v17450), ((v17469 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v17417), ((v17478 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, (((v17386 == 1) ? 0x1 : 0x0) & ((v17478 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((v17386 == 1) ? 0x1 : 0x0) & ((v17478 == 1) ? 0x1 : 0x0)) | ((v17469 == 1) ? 0x1 : 0x0)))
  t152 = concat(extract<63:8>(v17417), (((~(v17498) & ~(v17502)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v17506)
  t154 = concat(extract<63:8>(v17426), ((v17513 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((~(v17403) & ~(v17407)) == 1) ? 0x1 : 0x0) & ((v17513 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((~(v17403) & ~(v17407)) == 1) ? 0x1 : 0x0) & ((v17513 == 1) ? 0x1 : 0x0)) | (((~(v17498) & ~(v17502)) == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, (((((v17386 == 1) ? 0x1 : 0x0) & ((v17478 == 1) ? 0x1 : 0x0)) | ((v17469 == 1) ? 0x1 : 0x0)) - (((((~(v17403) & ~(v17407)) == 1) ? 0x1 : 0x0) & ((v17513 == 1) ? 0x1 : 0x0)) | (((~(v17498) & ~(v17502)) == 1) ? 0x1 : 0x0))))
  t158 = (v17539 & v17457)
  t159 = zext<?>(v17557)
  t160 = (v17558 << 0x3e)
  t161 = (v17567 + v17560)
  t162 = -(v17583)
  t163 = (v17613 + v17595)
  t164 = concat(extract<63:8>(v16807), 0x1)
  t165 = concat(extract<63:8>(v16807), 0x0)
  t166 = (v17863 + v15090)
  t167 = (v17890 * v17898)
  t168 = (v17904 * v17898)
  t169 = (v17906 + v17910)
  t170 = (v17906 - v17914)
  t171 = (v17926 + v17918)
  t172 = (v17948 + v17940)
  t173 = (v17940 - v17958)
  t174 = (v17962 + v17910)
  t175 = (v17900 + v17804)
  t176 = (v17982 + v17914)
  t177 = (v17998 + v17958)
  t178 = (v18014 + v17683)
  t179 = (v18030 + v18022)
  t180 = zext<?>(v18151)
  t181 = (v18154 * v18152)
  t182 = zext<?>(v18160)
  t183 = zext<?>(v18172)
  t184 = (v18210 & 0xf)
  t185 = (v18212 - 0x10)
  t186 = (v18080 - v18219)
  t187 = (v18152 - v18219)
  t188 = (v18072 + v18219)
  t189 = (v18227 + 0x80)
  t190 = (v18243 - 0x80)
  t191 = (v18413 + 0x80)
  t192 = (v18421 - 0x80)
  t193 = (v18590 + 0x80)
  t194 = (v18598 - 0x80)
  t195 = (v18767 + 0x80)
  t196 = (v18775 - 0x80)
  t197 = (v18944 + 0x80)
  t198 = (v18952 - 0x80)
  t199 = (v19121 + 0x80)
  t200 = (v19129 - 0x80)
  t201 = (v19298 + 0x80)
  t202 = (v19306 - 0x80)
  t203 = (v19475 + 0x80)
  t204 = (v19483 - 0x80)
  t205 = (v19652 + 0x80)
  t206 = (v19660 - 0x80)
  t207 = (v19829 + 0x80)
  t208 = (v19837 - 0x80)
  t209 = (v20006 + 0x80)
  t210 = (v20014 - 0x80)
  t211 = (v20183 + 0x80)
  t212 = (v20191 - 0x80)
  t213 = (v20360 + 0x80)
  t214 = (v20368 - 0x80)
  t215 = (v20537 + 0x80)
  t216 = (v20545 - 0x80)
  t217 = (v20714 + 0x80)
  t218 = (v20722 - 0x80)
  t219 = (v20891 + 0x80)
  t220 = (v20899 - 0x80)
  t221 = (v21068 + 0x80)
  t222 = (v21076 - 0x80)
  t223 = (v21245 + 0x80)
  t224 = (v21253 - 0x80)
  t225 = (v21422 + 0x80)
  t226 = (v21430 - 0x80)
  t227 = (v21599 + 0x80)
  t228 = (v21607 - 0x80)
  t229 = (v21776 + 0x80)
  t230 = (v21784 - 0x80)
  t231 = (v21953 + 0x80)
  t232 = (v21961 - 0x80)
  t233 = (v22130 + 0x80)
  t234 = (v22138 - 0x80)
  t235 = (v22307 + 0x80)
  t236 = (v22315 - 0x80)
  t237 = (v22484 + 0x80)
  t238 = (v22492 - 0x80)
  t239 = (v22661 + 0x80)
  t240 = (v22669 - 0x80)
  t241 = (v22838 + 0x80)
  t242 = (v22846 - 0x80)
  t243 = (v23015 + 0x80)
  t244 = (v23023 - 0x80)
  t245 = (v23192 + 0x80)
  t246 = (v23200 - 0x80)
  t247 = (v23369 + 0x80)
  t248 = (v23377 - 0x80)
  t249 = (v23546 + 0x80)
  t250 = (v23554 - 0x80)
  t251 = (v23723 + 0x80)
  t252 = (v23731 - 0x80)
  t253 = (v23900 + 0x80)
  t254 = (v23908 - 0x80)
  t255 = (v24077 + 0x80)
  t256 = (v24085 - 0x80)
  t257 = (v24254 + 0x80)
  t258 = (v24262 - 0x80)
  t259 = (v24431 + 0x80)
  t260 = (v24439 - 0x80)
  t261 = (v24608 + 0x80)
  t262 = (v24616 - 0x80)
  t263 = (v24785 + 0x80)
  t264 = (v24793 - 0x80)
  t265 = (v24962 + 0x80)
  t266 = (v24970 - 0x80)
  t267 = (v25139 + 0x80)
  t268 = (v25147 - 0x80)
  t269 = (v25316 + 0x80)
  t270 = (v25324 - 0x80)
  t271 = (v25493 + 0x80)
  t272 = (v25501 - 0x80)
  t273 = (v25670 + 0x80)
  t274 = (v25678 - 0x80)
  t275 = (v25847 + 0x80)
  t276 = (v25855 - 0x80)
  t277 = (v26024 + 0x80)
  t278 = (v26032 - 0x80)
  t279 = (v26201 + 0x80)
  t280 = (v26209 - 0x80)
  t281 = (v26378 + 0x80)
  t282 = (v26386 - 0x80)
  t283 = (v26555 + 0x80)
  t284 = (v26563 - 0x80)
  t285 = (v26732 + 0x80)
  t286 = (v26740 - 0x80)
  t287 = (v26909 + 0x80)
  t288 = (v26917 - 0x80)
  t289 = (v27086 + 0x80)
  t290 = (v27094 - 0x80)
  t291 = (v27263 + 0x80)
  t292 = (v27271 - 0x80)
  t293 = (v27440 + 0x80)
  t294 = (v27448 - 0x80)
  t295 = (v27617 + 0x80)
  t296 = (v27625 - 0x80)
  t297 = (v27794 + 0x80)
  t298 = (v27802 - 0x80)
  t299 = (v27971 + 0x80)
  t300 = (v27979 - 0x80)
  t301 = (v28148 + 0x80)
  t302 = (v28156 - 0x80)
  t303 = (v28325 + 0x80)
  t304 = (v28333 - 0x80)
  t305 = (v28502 + 0x80)
  t306 = (v28510 - 0x80)
  t307 = (v28679 + 0x80)
  t308 = (v28687 - 0x80)
  t309 = (v28856 + 0x80)
  t310 = (v28864 - 0x80)
  t311 = (v29033 + 0x80)
  t312 = (v29041 - 0x80)
  t313 = (v29210 + 0x80)
  t314 = (v29218 - 0x80)
  t315 = (v29387 + 0x80)
  t316 = (v29395 - 0x80)
  t317 = (v29564 + 0x80)
  t318 = (v29572 - 0x80)
  t319 = (v29741 + 0x80)
  t320 = (v29749 - 0x80)
  t321 = (v29918 + 0x80)
  t322 = (v29926 - 0x80)
  t323 = (v30095 + 0x80)
  t324 = (v30103 - 0x80)
  t325 = (v30272 + 0x80)
  t326 = (v30280 - 0x80)
  t327 = (v30449 + 0x80)
  t328 = (v30457 - 0x80)
  t329 = (v30626 + 0x80)
  t330 = (v30634 - 0x80)
  t331 = (v30803 + 0x80)
  t332 = (v30811 - 0x80)
  t333 = (v30980 + 0x80)
  t334 = (v30988 - 0x80)
  t335 = (v31157 + 0x80)
  t336 = (v31165 - 0x80)
  t337 = (v31334 + 0x80)
  t338 = (v31342 - 0x80)
  t339 = (v31511 + 0x80)
  t340 = (v31519 - 0x80)
  t341 = (v31688 + 0x80)
  t342 = (v31696 - 0x80)
  t343 = (v31865 + 0x80)
  t344 = (v31873 - 0x80)
  t345 = (v32042 + 0x80)
  t346 = (v32050 - 0x80)
  t347 = (v32219 + 0x80)
  t348 = (v32227 - 0x80)
  t349 = (v32396 + 0x80)
  t350 = (v32404 - 0x80)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2050)
  t359 = extract<55:48>(v2050)
  t360 = extract<47:40>(v2050)
  t361 = extract<39:32>(v2050)
  t362 = extract<31:24>(v2050)
  t363 = extract<23:16>(v2050)
  t364 = extract<15:8>(v2050)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2048)
  t373 = extract<55:48>(v2048)
  t374 = extract<47:40>(v2048)
  t375 = extract<39:32>(v2048)
  t376 = extract<31:24>(v2048)
  t377 = extract<23:16>(v2048)
  t378 = extract<15:8>(v2048)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2054)
  t394 = extract<55:48>(v2054)
  t395 = extract<47:40>(v2054)
  t396 = extract<39:32>(v2054)
  t397 = extract<31:24>(v2054)
  t398 = extract<23:16>(v2054)
  t399 = extract<15:8>(v2054)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2247)
  t408 = extract<55:48>(v2247)
  t409 = extract<47:40>(v2247)
  t410 = extract<39:32>(v2247)
  t411 = extract<31:24>(v2247)
  t412 = extract<23:16>(v2247)
  t413 = extract<15:8>(v2247)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2053)
  t422 = extract<55:48>(v2053)
  t423 = extract<47:40>(v2053)
  t424 = extract<39:32>(v2053)
  t425 = extract<31:24>(v2053)
  t426 = extract<23:16>(v2053)
  t427 = extract<15:8>(v2053)
  t428 = extract<63:56>(v2057)
  t429 = extract<55:48>(v2057)
  t430 = extract<47:40>(v2057)
  t431 = extract<39:32>(v2057)
  t432 = extract<31:24>(v2057)
  t433 = extract<23:16>(v2057)
  t434 = extract<15:8>(v2057)
  t435 = extract<63:56>(v8861)
  t436 = extract<55:48>(v8861)
  t437 = extract<47:40>(v8861)
  t438 = extract<39:32>(v8861)
  t439 = extract<31:24>(v8861)
  t440 = extract<23:16>(v8861)
  t441 = extract<15:8>(v8861)
  t442 = extract<63:56>(v8936)
  t443 = extract<55:48>(v8936)
  t444 = extract<47:40>(v8936)
  t445 = extract<39:32>(v8936)
  t446 = extract<31:24>(v8936)
  t447 = extract<23:16>(v8936)
  t448 = extract<15:8>(v8936)
  t449 = extract<63:56>(v8949)
  t450 = extract<55:48>(v8949)
  t451 = extract<47:40>(v8949)
  t452 = extract<39:32>(v8949)
  t453 = extract<31:24>(v8949)
  t454 = extract<23:16>(v8949)
  t455 = extract<15:8>(v8949)
  t456 = extract<63:56>(v8962)
  t457 = extract<55:48>(v8962)
  t458 = extract<47:40>(v8962)
  t459 = extract<39:32>(v8962)
  t460 = extract<31:24>(v8962)
  t461 = extract<23:16>(v8962)
  t462 = extract<15:8>(v8962)
  t463 = extract<63:56>(v8977)
  t464 = extract<55:48>(v8977)
  t465 = extract<47:40>(v8977)
  t466 = extract<39:32>(v8977)
  t467 = extract<31:24>(v8977)
  t468 = extract<23:16>(v8977)
  t469 = extract<15:8>(v8977)
  t470 = extract<63:56>(v9003)
  t471 = extract<55:48>(v9003)
  t472 = extract<47:40>(v9003)
  t473 = extract<39:32>(v9003)
  t474 = extract<31:24>(v9003)
  t475 = extract<23:16>(v9003)
  t476 = extract<15:8>(v9003)
  t477 = extract<63:56>(v9016)
  t478 = extract<55:48>(v9016)
  t479 = extract<47:40>(v9016)
  t480 = extract<39:32>(v9016)
  t481 = extract<31:24>(v9016)
  t482 = extract<23:16>(v9016)
  t483 = extract<15:8>(v9016)
  t484 = extract<63:56>(v9068)
  t485 = extract<55:48>(v9068)
  t486 = extract<47:40>(v9068)
  t487 = extract<39:32>(v9068)
  t488 = extract<31:24>(v9068)
  t489 = extract<23:16>(v9068)
  t490 = extract<15:8>(v9068)
  t491 = extract<63:56>(v12168)
  t492 = extract<55:48>(v12168)
  t493 = extract<47:40>(v12168)
  t494 = extract<39:32>(v12168)
  t495 = extract<31:24>(v12168)
  t496 = extract<23:16>(v12168)
  t497 = extract<15:8>(v12168)
  t498 = extract<63:56>(v12317)
  t499 = extract<55:48>(v12317)
  t500 = extract<47:40>(v12317)
  t501 = extract<39:32>(v12317)
  t502 = extract<31:24>(v12317)
  t503 = extract<23:16>(v12317)
  t504 = extract<15:8>(v12317)
  t505 = extract<63:56>(v12866)
  t506 = extract<55:48>(v12866)
  t507 = extract<47:40>(v12866)
  t508 = extract<39:32>(v12866)
  t509 = extract<31:24>(v12866)
  t510 = extract<23:16>(v12866)
  t511 = extract<15:8>(v12866)
  t512 = extract<31:0>(v12987)
  t513 = extract<63:56>(v13051)
  t514 = extract<55:48>(v13051)
  t515 = extract<47:40>(v13051)
  t516 = extract<39:32>(v13051)
  t517 = extract<31:24>(v13051)
  t518 = extract<23:16>(v13051)
  t519 = extract<15:8>(v13051)
  t520 = extract<63:56>(v13382)
  t521 = extract<55:48>(v13382)
  t522 = extract<47:40>(v13382)
  t523 = extract<39:32>(v13382)
  t524 = extract<31:24>(v13382)
  t525 = extract<23:16>(v13382)
  t526 = extract<15:8>(v13382)
  t527 = extract<63:56>(v13591)
  t528 = extract<55:48>(v13591)
  t529 = extract<47:40>(v13591)
  t530 = extract<39:32>(v13591)
  t531 = extract<31:24>(v13591)
  t532 = extract<23:16>(v13591)
  t533 = extract<15:8>(v13591)
  t534 = extract<63:56>(v14091)
  t535 = extract<55:48>(v14091)
  t536 = extract<47:40>(v14091)
  t537 = extract<39:32>(v14091)
  t538 = extract<31:24>(v14091)
  t539 = extract<23:16>(v14091)
  t540 = extract<15:8>(v14091)
  t541 = extract<63:56>(v14104)
  t542 = extract<55:48>(v14104)
  t543 = extract<47:40>(v14104)
  t544 = extract<39:32>(v14104)
  t545 = extract<31:24>(v14104)
  t546 = extract<23:16>(v14104)
  t547 = extract<15:8>(v14104)
  t548 = extract<63:56>(v14117)
  t549 = extract<55:48>(v14117)
  t550 = extract<47:40>(v14117)
  t551 = extract<39:32>(v14117)
  t552 = extract<31:24>(v14117)
  t553 = extract<23:16>(v14117)
  t554 = extract<15:8>(v14117)
  t555 = extract<63:56>(v12959)
  t556 = extract<55:48>(v12959)
  t557 = extract<47:40>(v12959)
  t558 = extract<39:32>(v12959)
  t559 = extract<31:24>(v12959)
  t560 = extract<23:16>(v12959)
  t561 = extract<15:8>(v12959)
  t562 = extract<63:56>(v14141)
  t563 = extract<55:48>(v14141)
  t564 = extract<47:40>(v14141)
  t565 = extract<39:32>(v14141)
  t566 = extract<31:24>(v14141)
  t567 = extract<23:16>(v14141)
  t568 = extract<15:8>(v14141)
  t569 = extract<63:56>(v13356)
  t570 = extract<55:48>(v13356)
  t571 = extract<47:40>(v13356)
  t572 = extract<39:32>(v13356)
  t573 = extract<31:24>(v13356)
  t574 = extract<23:16>(v13356)
  t575 = extract<15:8>(v13356)
  t576 = extract<63:56>(v14176)
  t577 = extract<55:48>(v14176)
  t578 = extract<47:40>(v14176)
  t579 = extract<39:32>(v14176)
  t580 = extract<31:24>(v14176)
  t581 = extract<23:16>(v14176)
  t582 = extract<15:8>(v14176)
  t583 = extract<63:56>(v14226)
  t584 = extract<55:48>(v14226)
  t585 = extract<47:40>(v14226)
  t586 = extract<39:32>(v14226)
  t587 = extract<31:24>(v14226)
  t588 = extract<23:16>(v14226)
  t589 = extract<15:8>(v14226)
  t590 = extract<63:56>(v15090)
  t591 = extract<55:48>(v15090)
  t592 = extract<47:40>(v15090)
  t593 = extract<39:32>(v15090)
  t594 = extract<31:24>(v15090)
  t595 = extract<23:16>(v15090)
  t596 = extract<15:8>(v15090)
  t597 = (v15183 - v15190)
  t598 = extract<31:0>(v14091)
  t599 = extract<7:0>(v14091)
  t600 = extract<63:56>(v15289)
  t601 = extract<55:48>(v15289)
  t602 = extract<47:40>(v15289)
  t603 = extract<39:32>(v15289)
  t604 = extract<31:24>(v15289)
  t605 = extract<23:16>(v15289)
  t606 = extract<15:8>(v15289)
  t607 = extract<63:56>(v15315)
  t608 = extract<55:48>(v15315)
  t609 = extract<47:40>(v15315)
  t610 = extract<39:32>(v15315)
  t611 = extract<31:24>(v15315)
  t612 = extract<23:16>(v15315)
  t613 = extract<15:8>(v15315)
  t614 = extract<63:56>(v15328)
  t615 = extract<55:48>(v15328)
  t616 = extract<47:40>(v15328)
  t617 = extract<39:32>(v15328)
  t618 = extract<31:24>(v15328)
  t619 = extract<23:16>(v15328)
  t620 = extract<15:8>(v15328)
  t621 = extract<63:56>(v15341)
  t622 = extract<55:48>(v15341)
  t623 = extract<47:40>(v15341)
  t624 = extract<39:32>(v15341)
  t625 = extract<31:24>(v15341)
  t626 = extract<23:16>(v15341)
  t627 = extract<15:8>(v15341)
  t628 = (extract<31:0>(v15209) & extract<31:0>(v15132))
  t629 = extract<63:56>(v15385)
  t630 = extract<55:48>(v15385)
  t631 = extract<47:40>(v15385)
  t632 = extract<39:32>(v15385)
  t633 = extract<31:24>(v15384)
  t634 = extract<23:16>(v15384)
  t635 = extract<15:8>(v15384)
  t636 = extract<63:56>(v16342)
  t637 = extract<55:48>(v16342)
  t638 = extract<47:40>(v16342)
  t639 = extract<39:32>(v16342)
  t640 = extract<31:24>(v16342)
  t641 = extract<23:16>(v16342)
  t642 = extract<15:8>(v16342)
  t643 = extract<63:56>(v16404)
  t644 = extract<55:48>(v16404)
  t645 = extract<47:40>(v16404)
  t646 = extract<39:32>(v16404)
  t647 = extract<31:24>(v16404)
  t648 = extract<23:16>(v16404)
  t649 = extract<15:8>(v16404)
  t650 = extract<63:56>(v16886)
  t651 = extract<55:48>(v16886)
  t652 = extract<47:40>(v16886)
  t653 = extract<39:32>(v16886)
  t654 = extract<31:24>(v16886)
  t655 = extract<23:16>(v16886)
  t656 = extract<15:8>(v16886)
  t657 = (v15279 & 0x3fff8000)
  t658 = (v15279 & 0x7fff)
  t659 = (v17080 * 0x4a06)
  t660 = (v17088 << 0xf)
  t661 = (v17070 >> 0xf)
  t662 = (v17103 * 0x7757)
  t663 = (v17111 << 0xf)
  t664 = (v17080 * 0x7757)
  t665 = (v17118 + v17126)
  t666 = (v17131 + v17095)
  t667 = (v17080 << 0xf)
  t668 = (v17153 - v17080)
  t669 = (v17103 * 0x4a06)
  t670 = (v17170 + v17161)
  t671 = (v17111 >> 0xf)
  t672 = (v17184 + v17175)
  t673 = (v15279 >> 0x1e)
  t674 = (v17201 * 0x7757)
  t675 = (v17088 >> 0xf)
  t676 = (v17214 + v17209)
  t677 = (v17222 + v17192)
  t678 = (v17131 & 0x3fffffff)
  t679 = (0x3fffffff & v17142)
  t680 = (v17142 & 0x39863005)
  t681 = (v17258 + v17258)
  t682 = (v17126 - v17242)
  t683 = (v17250 - v17242)
  t684 = ((extract<31:0>(v17290) + v17231) + zext<?>(v17294))
  t685 = (v17300 << 0x1e)
  t686 = (v17311 | v17250)
  t687 = (v17319 + 0x79863005)
  t688 = (v17329 - v17266)
  t689 = (v17340 & 0x7fffffff)
  t690 = (v17329 & 0x7fffffff)
  t691 = (v17300 & 0x3)
  t692 = (v17359 - 0x79863005)
  t693 = (v17351 - v17359)
  t694 = extract<31:0>(v17392)
  t695 = (v17413 + zext<?>(v17411))
  t696 = extract<31:0>((0x1 + v17417))
  t697 = (v17425 - v17369)
  t698 = (v17430 - extract<31:0>(v17409))
  t699 = (v17439 - v17425)
  t700 = (v17369 + extract<31:0>(v17409))
  t701 = (((((v17386 == 1) ? 0x1 : 0x0) & ((v17478 == 1) ? 0x1 : 0x0)) | ((v17469 == 1) ? 0x1 : 0x0)) - (((((~(v17403) & ~(v17407)) == 1) ? 0x1 : 0x0) & ((v17513 == 1) ? 0x1 : 0x0)) | (((~(v17498) & ~(v17502)) == 1) ? 0x1 : 0x0)))
  t702 = zext<?>(v17556)
  t703 = extract<63:56>(v17683)
  t704 = extract<55:48>(v17683)
  t705 = extract<47:40>(v17683)
  t706 = extract<39:32>(v17683)
  t707 = extract<31:24>(v17683)
  t708 = extract<23:16>(v17683)
  t709 = extract<15:8>(v17683)
  t710 = extract<63:56>(v16807)
  t711 = extract<55:48>(v16807)
  t712 = extract<47:40>(v16807)
  t713 = extract<39:32>(v16807)
  t714 = extract<31:24>(v16807)
  t715 = extract<23:16>(v16807)
  t716 = extract<15:8>(v16807)
  t717 = extract<63:56>(v17709)
  t718 = extract<55:48>(v17709)
  t719 = extract<47:40>(v17709)
  t720 = extract<39:32>(v17709)
  t721 = extract<31:24>(v17709)
  t722 = extract<23:16>(v17709)
  t723 = extract<15:8>(v17709)
  t724 = extract<63:56>(v17007)
  t725 = extract<55:48>(v17007)
  t726 = extract<47:40>(v17007)
  t727 = extract<39:32>(v17007)
  t728 = extract<31:24>(v17007)
  t729 = extract<23:16>(v17007)
  t730 = extract<15:8>(v17007)
  t731 = extract<63:56>(v17617)
  t732 = extract<55:48>(v17617)
  t733 = extract<47:40>(v17617)
  t734 = extract<39:32>(v17617)
  t735 = extract<31:24>(v17617)
  t736 = extract<23:16>(v17617)
  t737 = extract<15:8>(v17617)
  t738 = extract<63:56>(v17871)
  t739 = extract<55:48>(v17871)
  t740 = extract<47:40>(v17871)
  t741 = extract<39:32>(v17871)
  t742 = extract<31:24>(v17871)
  t743 = extract<23:16>(v17871)
  t744 = extract<15:8>(v17871)
  t745 = extract<7:0>(v18082)
  t746 = zext<?>(v18150)
  t747 = zext<?>(v18156)
  t748 = (v18072 - 0xf)
  t749 = concat(v18156, v18156)
  t750 = (v18072 - 0x20)
  t751 = (v18072 - 0x80000)
  t752 = extract<63:56>(v18156)
  t753 = extract<55:48>(v18156)
  t754 = extract<47:40>(v18156)
  t755 = extract<39:32>(v18156)
  t756 = extract<31:24>(v18156)
  t757 = extract<23:16>(v18156)
  t758 = extract<15:8>(v18156)
  t759 = extract<7:0>(v18156)
  t760 = (v32581 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18108ef8e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181780f5c: mov rbp, rsp
    rbp = v2783;

    // 0x181780f66: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x181780f7c: mov rdi, rdx
    rdi = v2805;

    // 0x181780f95: mov rsi, rdx
    rsi = v2805;

    // 0x181780fc4: mov rsi, rdx
    rsi = v2805;

    // 0x181780fce: mov rcx, rsi
    rcx = v2943;

    // 0x181780fd5: mov r8, rsi
    r8 = v2943;

    // 0x181780fe2: mov r10, r8
    r10 = v2972;

    // 0x181780fef: mov r8, rdx
    r8 = v2805;

    // 0x181780ff2: mov r11, rdx
    r11 = v2805;

    // 0x181780ffc: mov rcx, r8
    rcx = v2994;

    // 0x181781003: mov r9, r8
    r9 = v2994;

    // 0x18178100a: shr r9, cl
    r9 = v3009;

    // 0x181781047: mov rsi, r11
    rsi = v2985;

    // 0x181781051: mov rcx, rsi
    rcx = v3105;

    // 0x181781058: mov r8, rsi
    r8 = v3105;

    // 0x181781098: mov rsi, r11
    rsi = v2985;

    // 0x1817810a2: mov rcx, rsi
    rcx = v3212;

    // 0x1817810a9: mov r8, rsi
    r8 = v3212;

    // 0x1817810f0: mov r10, r9
    r10 = v3319;

    // 0x1817810fa: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x181781137: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181781143: mov rcx, r9
    rcx = v3319;

    // 0x18178115d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181781175: mov r14, rcx
    r14 = v3455;

    // 0x181781178: mov r13, rcx
    r13 = v3455;

    // 0x18178117b: xor r14, r11
    r14 = v3457;

    // 0x181781182: mov rcx, r14
    rcx = v3470;

    // 0x181781189: mov rbx, r14
    rbx = v3470;

    // 0x1817811a0: mov rax, r13
    rax = v3461;

    // 0x1817811a3: xor rax, r14
    rax = v3506;

    // 0x1817811aa: mov rcx, rax
    rcx = v3517;

    // 0x1817811b1: mov rdx, rax
    rdx = v3517;

    // 0x1817811b8: shr rdx, cl
    rdx = v3532;

    // 0x1817811d3: mov r14, r13
    r14 = v3461;

    // 0x1817811dd: xor r14, r11
    r14 = v3568;

    // 0x1817811e4: mov rcx, r14
    rcx = v3590;

    // 0x1817811eb: mov r15, r14
    r15 = v3590;

    // 0x18178122a: sub r11, r10
    r11 = v3668;

    // 0x18178122d: imul r11, rsi
    r11 = v3676;

    // 0x181781231: mov rax, qword ptr [rbp - 0x38]
    rax = v3335;

    // 0x181781248: or r14, rcx
    r14 = v3621;

    // 0x18178124b: lea rdi, [r10 + rdi]
    rdi = v2925;

    // 0x18178125c: mov r14, r13
    r14 = v3461;

    // 0x18178125f: xor r14, r10
    r14 = v3725;

    // 0x181781266: mov rcx, r14
    rcx = v3736;

    // 0x18178126d: mov r13, r12
    r13 = v2673;

    // 0x181781277: mov r12, r14
    r12 = v3736;

    // 0x181781281: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x181781289: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1817812b9: mov rdi, rcx
    rdi = v3843;

    // 0x1817812c3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3390;

    // 0x1817812de: imul r9, rdi
    r9 = v3434;

    // 0x1817812e2: mov rdx, rdi
    rdx = v3850;

    // 0x1817812fc: mov r9, qword ptr [rbp - 0x18]
    r9 = v3405;

    // 0x181781310: mov r15, rsi
    r15 = v3379;

    // 0x181781313: imul rcx, rsi
    rcx = v3910;

    // 0x18178131b: mov rsi, r10
    rsi = v3852;

    // 0x181781328: mov r11, rcx
    r11 = v3953;

    // 0x18178132b: mov r12, rcx
    r12 = v3953;

    // 0x18178132e: xor r11, r9
    r11 = v3957;

    // 0x181781335: mov rcx, r11
    rcx = v3970;

    // 0x18178133c: mov r10, r11
    r10 = v3970;

    // 0x181781350: mov r14, r12
    r14 = v3961;

    // 0x181781353: xor r14, rbx
    r14 = v3999;

    // 0x18178135a: mov rcx, r14
    rcx = v4010;

    // 0x181781361: mov r13, r14
    r13 = v4010;

    // 0x18178139b: mov rbx, r12
    rbx = v3961;

    // 0x18178139e: xor rbx, r11
    rbx = v4081;

    // 0x1817813a5: mov rcx, rbx
    rcx = v4103;

    // 0x1817813ac: mov r10, rbx
    r10 = v4103;

    // 0x1817813ce: mov rbx, r12
    rbx = v3961;

    // 0x1817813d1: xor rbx, r11
    rbx = v4161;

    // 0x1817813d8: mov rcx, rbx
    rcx = v4172;

    // 0x1817813df: mov r14, rbx
    r14 = v4172;

    // 0x18178141b: or r9, rcx
    r9 = v4203;

    // 0x181781420: or r9, r10
    r9 = v4241;

    // 0x181781426: mov r9, rcx
    r9 = v4280;

    // 0x181781441: mov r8, r9
    r8 = v4282;

    // 0x181781444: or r8, rdx
    r8 = v3897;

    // 0x181781447: imul rdi, r8
    rdi = v3939;

    // 0x18178144e: imul rcx, r15
    rcx = v4326;

    // 0x181781467: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3405;

    // 0x18178146b: mov r11, rsi
    r11 = v4360;

    // 0x18178147b: mov r14, rcx
    r14 = v4349;

    // 0x18178147e: mov rdx, rcx
    rdx = v4349;

    // 0x181781481: xor r14, rbx
    r14 = v4372;

    // 0x181781488: mov rcx, r14
    rcx = v4385;

    // 0x18178148f: mov r9, r14
    r9 = v4385;

    // 0x1817814b7: mov r14, rdx
    r14 = v4376;

    // 0x1817814ba: mov rbx, rdx
    rbx = v4376;

    // 0x1817814bd: xor rbx, r11
    rbx = v4435;

    // 0x1817814c4: mov rcx, rbx
    rcx = v4448;

    // 0x1817814cb: mov rdx, rbx
    rdx = v4448;

    // 0x1817814df: mov r13, rdx
    r13 = v4484;

    // 0x181781509: mov r11, r14
    r11 = v4437;

    // 0x18178150c: mov r12, r14
    r12 = v4437;

    // 0x181781516: xor r11, r9
    r11 = v4531;

    // 0x18178151d: mov rcx, r11
    rcx = v4555;

    // 0x181781524: mov rbx, r11
    rbx = v4555;

    // 0x181781553: mov r14, r9
    r14 = v4630;

    // 0x18178156b: mov r11, r12
    r11 = v4535;

    // 0x18178156e: xor r11, r9
    r11 = v4649;

    // 0x181781575: mov rcx, r11
    rcx = v4660;

    // 0x18178157c: mov rbx, r11
    rbx = v4660;

    // 0x181781583: shr rbx, cl
    rbx = v4675;

    // 0x1817815b0: mov r9, rdx
    r9 = v4514;

    // 0x1817815b3: or r9, r8
    r9 = v4315;

    // 0x1817815b6: or rcx, r14
    rcx = v4632;

    // 0x1817815b9: or r9, rcx
    r9 = v4738;

    // 0x1817815bc: mov r12, qword ptr [rbp - 0x10]
    r12 = v3856;

    // 0x1817815d0: imul r10, r9
    r10 = v4416;

    // 0x1817815d7: imul rcx, r15
    rcx = v4783;

    // 0x1817815f3: mov rax, rsi
    rax = v4360;

    // 0x181781603: mov rdi, r14
    rdi = v4797;

    // 0x181781606: xor rdi, r8
    rdi = v4818;

    // 0x18178160d: mov rcx, rdi
    rcx = v4829;

    // 0x181781614: mov r11, rdi
    r11 = v4829;

    // 0x18178161b: shr r11, cl
    r11 = v4844;

    // 0x18178163c: mov rdi, r14
    rdi = v4797;

    // 0x18178163f: xor rdi, rsi
    rdi = v4879;

    // 0x181781646: mov rcx, rdi
    rcx = v4890;

    // 0x18178164d: mov r15, rdi
    r15 = v4890;

    // 0x181781673: mov rdx, rax
    rdx = v4954;

    // 0x18178168b: mov rdi, r14
    rdi = v4797;

    // 0x18178168e: xor rdi, rsi
    rdi = v4973;

    // 0x181781695: mov rcx, rdi
    rcx = v4984;

    // 0x18178169c: mov r11, rdi
    r11 = v4984;

    // 0x1817816cc: mov rax, rsi
    rax = v5068;

    // 0x1817816e0: mov rdi, r14
    rdi = v4797;

    // 0x1817816e3: xor rdi, rsi
    rdi = v5083;

    // 0x1817816ea: mov rcx, rdi
    rcx = v5094;

    // 0x1817816f1: mov r11, rdi
    r11 = v5094;

    // 0x181781726: mov rcx, rdx
    rcx = v4956;

    // 0x181781729: or rcx, r9
    rcx = v4752;

    // 0x18178172c: or rsi, rax
    rsi = v5070;

    // 0x18178172f: or rcx, rsi
    rcx = v5172;

    // 0x181781732: imul rcx, rbx
    rcx = v4860;

    // 0x181781753: mov r8, qword ptr [rbp - 0x28]
    r8 = v3442;

    // 0x181781757: mov rdi, r8
    rdi = v5225;

    // 0x18178175a: xor rdi, rax
    rdi = v5223;

    // 0x181781761: mov rcx, rdi
    rcx = v5236;

    // 0x181781768: mov rsi, rdi
    rsi = v5236;

    // 0x18178177f: mov r10, r8
    r10 = v5225;

    // 0x181781782: xor r10, rdi
    r10 = v5272;

    // 0x181781789: mov rcx, r10
    rcx = v5283;

    // 0x181781790: mov rdx, r10
    rdx = v5283;

    // 0x1817817af: mov rdi, r8
    rdi = v5225;

    // 0x1817817b2: xor rdi, rax
    rdi = v5327;

    // 0x1817817b9: mov rcx, rdi
    rcx = v5338;

    // 0x1817817c0: mov r11, rdi
    r11 = v5338;

    // 0x1817817c7: shr r11, cl
    r11 = v5353;

    // 0x1817817eb: mov rdi, r8
    rdi = v5225;

    // 0x1817817ee: xor rdi, rax
    rdi = v5394;

    // 0x1817817f5: mov rcx, rdi
    rcx = v5405;

    // 0x1817817fc: mov r11, rdi
    r11 = v5405;

    // 0x18178181d: imul r9, qword ptr [rbp - 0x20]
    r9 = v5215;

    // 0x181781838: or rcx, r10
    rcx = v5387;

    // 0x181781848: mov r10, r8
    r10 = v5225;

    // 0x18178184b: xor r10, rdi
    r10 = v5509;

    // 0x181781852: mov rcx, r10
    rcx = v5520;

    // 0x181781859: mov r11, r10
    r11 = v5520;

    // 0x181781884: mov r13, rcx
    r13 = v5581;

    // 0x181781891: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2985;

    // 0x18178189c: mov rcx, rdx
    rcx = v5601;

    // 0x1817818a3: mov r12, rdx
    r12 = v5601;

    // 0x1817818c2: mov rdi, r8
    rdi = v5225;

    // 0x1817818c5: xor rdi, rsi
    rdi = v5648;

    // 0x1817818cc: mov rcx, rdi
    rcx = v5659;

    // 0x1817818d3: mov rdx, rdi
    rdx = v5659;

    // 0x1817818ea: mov rbx, r8
    rbx = v5225;

    // 0x1817818ed: xor rbx, rdi
    rbx = v5695;

    // 0x1817818f4: mov rcx, rbx
    rcx = v5706;

    // 0x1817818fb: mov r10, rbx
    r10 = v5706;

    // 0x18178191d: mov rdi, r8
    rdi = v5225;

    // 0x181781920: xor rdi, rsi
    rdi = v5757;

    // 0x181781927: mov rcx, rdi
    rcx = v5768;

    // 0x18178192e: mov rbx, rdi
    rbx = v5768;

    // 0x181781969: xor r8, rdi
    r8 = v5840;

    // 0x181781970: mov rcx, r8
    rcx = v5849;

    // 0x181781977: mov rbx, r8
    rbx = v5849;

    // 0x18178197e: shr rbx, cl
    rbx = v5864;

    // 0x181781998: mov rdx, r13
    rdx = v5588;

    // 0x1817819a2: imul rax, r13
    rax = v5485;

    // 0x1817819dc: add rbx, rax
    rbx = v5918;

    // 0x181781a0f: sub r10, r11
    r10 = v6078;

    // 0x181781a12: mov rax, qword ptr [rbp - 0x38]
    rax = v3335;

    // 0x181781a16: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3947;

    // 0x181781a20: imul r10, rax
    r10 = v6086;

    // 0x181781a2b: mov rax, qword ptr [rbp - 0xe0]
    rax = v4241;

    // 0x181781a32: or rax, qword ptr [rbp - 0xe8]
    rax = v4203;

    // 0x181781a66: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5055;

    // 0x181781a7a: xor r14, r9
    r14 = v6232;

    // 0x181781a81: mov rcx, r14
    rcx = v6241;

    // 0x181781a88: mov rsi, r14
    rsi = v6241;

    // 0x181781a9f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4437;

    // 0x181781aa6: xor r8, rdi
    r8 = v6277;

    // 0x181781aad: mov rcx, r8
    rcx = v6288;

    // 0x181781ab4: mov rax, r8
    rax = v6288;

    // 0x181781ad3: mov r12, qword ptr [rbp - 0x58]
    r12 = v3961;

    // 0x181781ad7: mov r14, r12
    r14 = v6334;

    // 0x181781ada: xor r14, r9
    r14 = v6332;

    // 0x181781ae1: mov rcx, r14
    rcx = v6345;

    // 0x181781ae8: mov rdi, r14
    rdi = v6345;

    // 0x181781b13: mov rax, rdi
    rax = v6422;

    // 0x181781b19: sub rax, r11
    rax = v6432;

    // 0x181781b36: mov r14, r12
    r14 = v6334;

    // 0x181781b39: mov rsi, r12
    rsi = v6334;

    // 0x181781b3c: xor rsi, rax
    rsi = v6466;

    // 0x181781b43: mov rcx, rsi
    rcx = v6479;

    // 0x181781b4a: mov r8, rsi
    r8 = v6479;

    // 0x181781b5e: mov r15, r12
    r15 = v6334;

    // 0x181781b61: xor r15, r9
    r15 = v6508;

    // 0x181781b68: mov rcx, r15
    rcx = v6519;

    // 0x181781b6f: mov r12, r15
    r12 = v6519;

    // 0x181781ba1: mov rsi, r14
    rsi = v6468;

    // 0x181781ba4: xor rsi, rax
    rsi = v6586;

    // 0x181781bab: mov rcx, rsi
    rcx = v6597;

    // 0x181781bb2: mov r9, rsi
    r9 = v6597;

    // 0x181781bd7: imul r11, rdx
    r11 = v6458;

    // 0x181781bdb: mov rax, r15
    rax = v6579;

    // 0x181781bee: mov r12, r14
    r12 = v6468;

    // 0x181781bf1: xor r12, r9
    r12 = v6679;

    // 0x181781bf8: mov rcx, r12
    rcx = v6690;

    // 0x181781bff: mov r13, r12
    r13 = v6690;

    // 0x181781c34: mov rdx, r14
    rdx = v6468;

    // 0x181781c37: xor rdx, r13
    rdx = v6762;

    // 0x181781c3e: mov rcx, rdx
    rcx = v6773;

    // 0x181781c45: mov r9, rdx
    r9 = v6773;

    // 0x181781c67: mov rax, r9
    rax = v6833;

    // 0x181781c6d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6061;

    // 0x181781c74: sub rax, r9
    rax = v6853;

    // 0x181781c77: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6116;

    // 0x181781c91: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3850;

    // 0x181781ca5: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3461;

    // 0x181781cac: xor r8, rax
    r8 = v6908;

    // 0x181781cb3: mov rcx, r8
    rcx = v6919;

    // 0x181781cba: mov r14, r8
    r14 = v6919;

    // 0x181781cd6: mov rax, r14
    rax = v6959;

    // 0x181781cdc: sub rax, r9
    rax = v6972;

    // 0x181781ce5: sub rax, r13
    rax = v6996;

    // 0x181781cf9: add rbx, r9
    rbx = v7022;

    // 0x181781d02: add rbx, r13
    rbx = v7046;

    // 0x181781d05: mov rdx, rsi
    rdx = v6901;

    // 0x181781d0f: imul rcx, rsi
    rcx = v7014;

    // 0x181781d23: mov r13, rbx
    r13 = v7089;

    // 0x181781d2d: mov r10, qword ptr [rbp - 0x28]
    r10 = v3442;

    // 0x181781d31: mov rax, r10
    rax = v7117;

    // 0x181781d34: mov r15, qword ptr [rbp - 0x60]
    r15 = v6142;

    // 0x181781d38: sub rax, r15
    rax = v7119;

    // 0x181781d45: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4280;

    // 0x181781d4f: mov r8, qword ptr [rbp - 0x108]
    r8 = v4514;

    // 0x181781d59: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4719;

    // 0x181781d6a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4954;

    // 0x181781d74: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5153;

    // 0x181781d96: add rsi, r15
    rsi = v7121;

    // 0x181781da3: mov rdx, r10
    rdx = v7117;

    // 0x181781da6: mov r8, r10
    r8 = v7117;

    // 0x181781da9: xor r8, rax
    r8 = v7238;

    // 0x181781db0: mov rcx, r8
    rcx = v7251;

    // 0x181781db7: mov r10, r8
    r10 = v7251;

    // 0x181781dce: xor rdx, r8
    rdx = v7287;

    // 0x181781dd5: mov rcx, rdx
    rcx = v7296;

    // 0x181781ddc: mov rbx, rdx
    rbx = v7296;

    // 0x181781e23: mov rax, qword ptr [rbp - 0x138]
    rax = v3172;

    // 0x181781e3a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x181781e5c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5588;

    // 0x181781e65: imul rax, rdx
    rax = v7445;

    // 0x181781e69: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5924;

    // 0x181781e75: add rsi, rax
    rsi = v7462;

    // 0x181781e78: mov rax, qword ptr [rbp - 0x78]
    rax = v6024;

    // 0x181781e8c: mov rax, qword ptr [rbp - 0x70]
    rax = v5994;

    // 0x181781e9c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3791;

    // 0x181781ea3: mov rax, qword ptr [rbp - 0x40]
    rax = v3778;

    // 0x181781eb1: mov rax, rsi
    rax = v7480;

    // 0x181781eb7: mov rsi, rax
    rsi = v7570;

    // 0x181781eba: sub rsi, r15
    rsi = v7578;

    // 0x181781ec4: mov r13, qword ptr [rbp - 0x80]
    r13 = v6098;

    // 0x181781ec8: imul rsi, r13
    rsi = v7588;

    // 0x181781ecc: sub rdi, r15
    rdi = v7521;

    // 0x181781ee6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6214;

    // 0x181781eea: imul r10, rdx
    r10 = v7620;

    // 0x181781eee: sub rax, r15
    rax = v7636;

    // 0x181781f04: mov r11, qword ptr [rbp - 0x58]
    r11 = v6804;

    // 0x181781f1d: imul rdi, rbx
    rdi = v7690;

    // 0x181781f2e: imul rax, r13
    rax = v7709;

    // 0x181781f46: mov rax, rdx
    rax = v7644;

    // 0x181781f49: imul r12, rdx
    r12 = v7742;

    // 0x181781f64: mov r8, r11
    r8 = v7684;

    // 0x181781f6f: or r8, r13
    r8 = v7596;

    // 0x181781f72: or r8, rax
    r8 = v7799;

    // 0x181781f83: mov r13, qword ptr [rbp - 0x28]
    r13 = v7375;

    // 0x181781f87: imul r13, rbx
    r13 = v7822;

    // 0x181781fac: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3461;

    // 0x181781fb3: mov rax, r11
    rax = v7860;

    // 0x181781fb6: xor rax, rbx
    rax = v7858;

    // 0x181781fbd: mov rcx, rax
    rcx = v7871;

    // 0x181781fc4: mov r8, rax
    r8 = v7871;

    // 0x181781fdf: xor r11, rbx
    r11 = v7911;

    // 0x181781fe6: mov rax, r11
    rax = v7920;

    // 0x181781fe9: mov rcx, r11
    rcx = v7920;

    // 0x181782011: sub rax, rdx
    rax = v7976;

    // 0x181782021: add rdx, r13
    rdx = v7828;

    // 0x181782031: mov r8, qword ptr [rbp - 0x90]
    r8 = v6901;

    // 0x18178203c: add rax, rcx
    rax = v8012;

    // 0x18178203f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x18178204d: sub r14, r15
    r14 = v7529;

    // 0x181782056: sub r14, r9
    r14 = v8063;

    // 0x181782066: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7549;

    // 0x18178206a: add rcx, r15
    rcx = v8089;

    // 0x181782073: add rcx, r9
    rcx = v8107;

    // 0x181782076: mov rdx, rcx
    rdx = v8115;

    // 0x181782086: imul rax, r8
    rax = v8081;

    // 0x18178209e: imul rax, qword ptr [rbp - 0x88]
    rax = v8158;

    // 0x1817820a6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7784;

    // 0x1817820aa: sub rdi, rsi
    rdi = v7756;

    // 0x1817820ba: imul rdi, r8
    rdi = v8176;

    // 0x1817820cc: add rax, rsi
    rax = v8204;

    // 0x1817820e3: mov r12, r11
    r12 = v8034;

    // 0x1817820ed: pop rbp
    rbp = v2057;

    // 0x1803ac8c7: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v8139;

    // 0x1803ac8cf: mov rax, qword ptr [r12 + 0x198]
    rax = v8026;

    // 0x1809adb24: mov rax, qword ptr [r12]
    rax = v7097;

    // 0x180429c45: mov rbp, rsp
    rbp = v8343;

    // 0x180429c4f: mov rax, qword ptr [r12]
    rax = v8283;

    // 0x180429c5a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8264;

    // 0x180429c6a: mov rcx, rdx
    rcx = v8378;

    // 0x180429c6d: mov r8, rdx
    r8 = v8378;

    // 0x180429c7e: mov rsi, rcx
    rsi = v8417;

    // 0x180429c85: or rax, rsi
    rax = v8382;

    // 0x180429c88: mov rdi, r8
    rdi = v8391;

    // 0x180429cba: mov rax, r8
    rax = v8391;

    // 0x180429cbd: xor r8, rdi
    r8 = v8497;

    // 0x180429cc4: mov rcx, r8
    rcx = v8508;

    // 0x180429ccb: mov r9, r8
    r9 = v8508;

    // 0x180429cd5: or rdx, rsi
    rdx = v8490;

    // 0x180429ce9: mov rdi, rax
    rdi = v8499;

    // 0x180429cec: mov r13, rax
    r13 = v8499;

    // 0x180429cef: xor rdi, rsi
    rdi = v8555;

    // 0x180429cf6: mov rcx, rdi
    rcx = v8568;

    // 0x180429cfd: mov r8, rdi
    r8 = v8568;

    // 0x180429d0e: mov rax, r9
    rax = v8551;

    // 0x180429d2b: mov r8, r13
    r8 = v8559;

    // 0x180429d2e: xor r8, rsi
    r8 = v8626;

    // 0x180429d35: mov rcx, r8
    rcx = v8637;

    // 0x180429d3c: mov r9, r8
    r9 = v8637;

    // 0x180429d63: or rcx, rdi
    rcx = v8619;

    // 0x180429d74: mov r8, r13
    r8 = v8559;

    // 0x180429d77: xor r8, rdi
    r8 = v8720;

    // 0x180429d7e: mov rcx, r8
    rcx = v8731;

    // 0x180429d85: mov r9, r8
    r9 = v8731;

    // 0x180429dc1: imul rcx, rax
    rcx = v8812;

    // 0x180429dc5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8304;

    // 0x180429df5: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180429e05: mov r8, r15
    r8 = v8874;

    // 0x180429e23: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180429e2f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180429e3b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180429e47: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180429e56: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180429e5e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180429e7c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180429e8b: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180429eb5: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7230;

    // 0x180429ec4: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180429f0c: mov rdx, r15
    rdx = v8874;

    // 0x180429f12: mov r9, rdx
    r9 = v9143;

    // 0x180429f2f: imul r10, r9
    r10 = v9163;

    // 0x180429f43: mov rbx, rax
    rbx = v8824;

    // 0x180429f71: mov r10, rdx
    r10 = v9143;

    // 0x180429f84: imul r11, r9
    r11 = v9257;

    // 0x180429fab: mov r10, rdx
    r10 = v9143;

    // 0x180429fbe: imul r11, r9
    r11 = v9310;

    // 0x180429fd2: mov rax, qword ptr [r10 + r8]
    rax = v9215;

    // 0x180429fea: mov r10, rdx
    r10 = v9143;

    // 0x180429ffd: imul r11, r9
    r11 = v9374;

    // 0x18042a011: mov rax, qword ptr [r10 + r8]
    rax = v9215;

    // 0x18042a029: mov r10, rdx
    r10 = v9143;

    // 0x18042a03c: imul r11, r9
    r11 = v9438;

    // 0x18042a050: mov rax, qword ptr [r10 + r8]
    rax = v9215;

    // 0x18042a065: mov r10, rdx
    r10 = v9143;

    // 0x18042a078: imul r11, r9
    r11 = v9502;

    // 0x18042a08c: mov rax, qword ptr [r10 + r8]
    rax = v9215;

    // 0x18042a0a4: mov r10, rdx
    r10 = v9143;

    // 0x18042a0b7: imul r11, r9
    r11 = v9566;

    // 0x18042a0de: imul r11, r9
    r11 = v9613;

    // 0x18042a110: mov rdx, r14
    rdx = v8923;

    // 0x18042a126: sub r9, r11
    r9 = v9710;

    // 0x18042a167: add r11, r15
    r11 = v8874;

    // 0x18042a16e: add r15, rcx
    r15 = v8874;

    // 0x18042a175: sub r14, rcx
    r14 = v9783;

    // 0x18042a189: mov rsi, r13
    rsi = v8559;

    // 0x18042a18c: mov r12, r13
    r12 = v8559;

    // 0x18042a18f: xor r12, r15
    r12 = v9830;

    // 0x18042a196: mov rcx, r12
    rcx = v9854;

    // 0x18042a19d: mov r9, r12
    r9 = v9854;

    // 0x18042a1c5: mov r15, r13
    r15 = v8559;

    // 0x18042a1c8: xor r15, r14
    r15 = v9904;

    // 0x18042a1cf: mov rcx, r15
    rcx = v9915;

    // 0x18042a1d6: mov rax, r15
    rax = v9915;

    // 0x18042a1dd: shr rax, cl
    rax = v9930;

    // 0x18042a1e3: mov rdx, rax
    rdx = v9944;

    // 0x18042a1f0: xor r13, r12
    r13 = v9953;

    // 0x18042a1f7: mov rcx, r13
    rcx = v9962;

    // 0x18042a1fe: mov r15, r13
    r15 = v9962;

    // 0x18042a220: mov r12, rsi
    r12 = v9843;

    // 0x18042a223: xor r12, r14
    r12 = v10013;

    // 0x18042a22a: mov rcx, r12
    rcx = v10024;

    // 0x18042a231: mov r13, r12
    r13 = v10024;

    // 0x18042a25f: mov rax, qword ptr [rbp - 0x20]
    rax = v9128;

    // 0x18042a263: mov r14, qword ptr [rbp - 0x10]
    r14 = v9728;

    // 0x18042a2a9: mov rax, rsi
    rax = v9843;

    // 0x18042a2b3: xor rax, r12
    rax = v10178;

    // 0x18042a2ba: mov rcx, rax
    rcx = v10200;

    // 0x18042a2c1: mov r13, rax
    r13 = v10200;

    // 0x18042a2f4: mov rdx, rax
    rdx = v10271;

    // 0x18042a308: xor rsi, rax
    rsi = v10291;

    // 0x18042a30f: mov rcx, rsi
    rcx = v10300;

    // 0x18042a316: mov r15, rsi
    r15 = v10300;

    // 0x18042a343: sub r9, r14
    r9 = v10349;

    // 0x18042a358: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9532;

    // 0x18042a35f: mov r12, rdx
    r12 = v10386;

    // 0x18042a369: mov rcx, r12
    rcx = v10397;

    // 0x18042a370: mov rax, r12
    rax = v10397;

    // 0x18042a37a: add r9, r14
    r9 = v10368;

    // 0x18042a38e: mov r12, rdx
    r12 = v10386;

    // 0x18042a391: mov r13, rdx
    r13 = v10386;

    // 0x18042a39b: mov rcx, r12
    rcx = v10458;

    // 0x18042a3a2: mov r15, r12
    r15 = v10458;

    // 0x18042a3bd: mov rsi, rbx
    rsi = v9204;

    // 0x18042a3c0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8859;

    // 0x18042a3d4: sub rdx, r9
    rdx = v10535;

    // 0x18042a3db: mov r14, rdx
    r14 = v10545;

    // 0x18042a3fc: mov rdi, r13
    rdi = v10449;

    // 0x18042a3ff: mov rax, r13
    rax = v10449;

    // 0x18042a409: mov rcx, rax
    rcx = v10584;

    // 0x18042a410: mov r13, rax
    r13 = v10584;

    // 0x18042a445: mov r12, rdi
    r12 = v10573;

    // 0x18042a44f: mov rcx, r12
    rcx = v10664;

    // 0x18042a456: mov r13, r12
    r13 = v10664;

    // 0x18042a467: mov rdx, rbx
    rdx = v10515;

    // 0x18042a488: mov rax, qword ptr [rax + r8]
    rax = v9215;

    // 0x18042a49d: mov rax, qword ptr [rax + r10]
    rax = v9215;

    // 0x18042a4a8: mov rax, qword ptr [rbp - 0x10]
    rax = v10093;

    // 0x18042a4ac: mov r13, qword ptr [rax + r11]
    r13 = v9215;

    // 0x18042a4b3: mov r8, rcx
    r8 = v10771;

    // 0x18042a4ce: mov rcx, rdi
    rcx = v10790;

    // 0x18042a4d5: mov r10, rdi
    r10 = v10790;

    // 0x18042a4e2: mov rbx, r8
    rbx = v10819;

    // 0x18042a4fa: mov rax, r10
    rax = v10850;

    // 0x18042a4fd: sub rax, r9
    rax = v10868;

    // 0x18042a500: sub rax, r14
    rax = v10870;

    // 0x18042a50d: mov r10, r13
    r10 = v10769;

    // 0x18042a517: mov rcx, r10
    rcx = v10897;

    // 0x18042a51e: mov r8, r10
    r8 = v10897;

    // 0x18042a546: mov rdx, r13
    rdx = v10769;

    // 0x18042a550: mov rcx, rdx
    rcx = v10958;

    // 0x18042a557: mov r11, rdx
    r11 = v10958;

    // 0x18042a582: mov r8, r13
    r8 = v10769;

    // 0x18042a58c: mov rcx, r8
    rcx = v11025;

    // 0x18042a593: mov r10, r8
    r10 = v11025;

    // 0x18042a5b8: mov r15, rsi
    r15 = v10513;

    // 0x18042a5c5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9128;

    // 0x18042a5d4: mov r10, r14
    r10 = v10549;

    // 0x18042a5db: add r8, r9
    r8 = v10426;

    // 0x18042a5ec: sub r14, r8
    r14 = v11154;

    // 0x18042a60a: mov rbx, r13
    rbx = v10769;

    // 0x18042a614: mov rcx, rbx
    rcx = v11201;

    // 0x18042a61b: mov r12, rbx
    r12 = v11201;

    // 0x18042a641: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9803;

    // 0x18042a645: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10108;

    // 0x18042a649: mov r12, qword ptr [rsi + rcx]
    r12 = v9215;

    // 0x18042a650: mov r8, rdx
    r8 = v11278;

    // 0x18042a65d: mov rsi, r13
    rsi = v10769;

    // 0x18042a667: mov rcx, rsi
    rcx = v11293;

    // 0x18042a66e: mov rbx, rsi
    rbx = v11293;

    // 0x18042a68c: sub rbx, r9
    rbx = v11353;

    // 0x18042a68f: sub rbx, r10
    rbx = v11360;

    // 0x18042a692: sub rbx, rdi
    rbx = v11368;

    // 0x18042a695: sub rbx, r14
    rbx = v11376;

    // 0x18042a6b9: mov r9, r13
    r9 = v10769;

    // 0x18042a6d8: mov rdi, r9
    rdi = v11425;

    // 0x18042a6ea: mov r15, r12
    r15 = v11276;

    // 0x18042a72a: or r13, rdi
    r13 = v11597;

    // 0x18042a736: mov rdi, r9
    rdi = v11425;

    // 0x18042a73d: mov r9, r15
    r9 = v11506;

    // 0x18042a78f: or r13, rax
    r13 = v11741;

    // 0x18042a79f: mov rsi, r13
    rsi = v11780;

    // 0x18042a7bd: mov rcx, r13
    rcx = v11780;

    // 0x18042a7f9: mov rax, qword ptr [rbp - 0x58]
    rax = v11135;

    // 0x18042a7fd: add rax, r14
    rax = v11177;

    // 0x18042a800: add rax, r10
    rax = v11402;

    // 0x18042a803: mov rdx, rax
    rdx = v11953;

    // 0x18042a810: sub rax, rdx
    rax = v11963;

    // 0x18042a813: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10426;

    // 0x18042a817: add rdx, qword ptr [rbp - 0xd8]
    rdx = v8365;

    // 0x18042a81e: add rdx, qword ptr [rbp - 0x60]
    rdx = v11975;

    // 0x18042a822: add rdx, r14
    rdx = v11983;

    // 0x18042a825: add rdx, r10
    rdx = v11991;

    // 0x18042a828: mov rsi, rdx
    rsi = v11999;

    // 0x18042a842: mov r9, rcx
    r9 = v12021;

    // 0x18042a845: add rdx, rax
    rdx = v12011;

    // 0x18042a84c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8861;

    // 0x18042a850: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9468;

    // 0x18042a854: sub rdx, rcx
    rdx = t1;

    // 0x18042a857: mov rax, qword ptr [rbp - 0x18]
    rax = v10517;

    // 0x18042a85b: or rax, qword ptr [rbp - 0x40]
    rax = v10819;

    // 0x18042a867: mov r8, qword ptr [rbp - 0xb8]
    r8 = v11276;

    // 0x18042a86e: mov rsi, r8
    rsi = v12089;

    // 0x18042a871: sub rsi, rcx
    rsi = t2;

    // 0x18042a874: lea rax, [rdx + rcx]
    rax = v12053;

    // 0x18042a878: sub rsi, rdx
    rsi = v12093;

    // 0x18042a87b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11324;

    // 0x18042a87f: mov rdx, rdi
    rdx = v12111;

    // 0x18042a882: or rdx, qword ptr [rbp - 0x10]
    rdx = v11164;

    // 0x18042a88a: mov rcx, r9
    rcx = v12032;

    // 0x18042a891: or rcx, rdx
    rcx = v12115;

    // 0x18042a89c: add rsi, rax
    rsi = v12101;

    // 0x18042a8ce: mov rsi, rax
    rsi = v12217;

    // 0x18042a8d1: mov rdx, r13
    rdx = v11780;

    // 0x18042a8df: xor r15, qword ptr [rbp - 0x48]
    r15 = t3;

    // 0x18042a8e3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8936;

    // 0x18042a8ea: sub rcx, r15
    rcx = t4;

    // 0x18042a8fb: or r10, rdi
    r10 = v12279;

    // 0x18042a8fe: mov rdi, r9
    rdi = v12032;

    // 0x18042a901: or rdi, r10
    rdi = v12286;

    // 0x18042a908: imul rcx, rdi
    rcx = v12260;

    // 0x18042a90c: add rcx, r15
    rcx = t5;

    // 0x18042a985: mov r8, r13
    r8 = v11780;

    // 0x18042a9cb: mov rax, r8
    rax = v12651;

    // 0x18042aa43: mov rax, qword ptr [rbp - 0x80]
    rax = v8949;

    // 0x18042aa47: imul rsi, rax
    rsi = t6;

    // 0x18042aa4b: sub rax, rcx
    rax = t7;

    // 0x18042aa4e: imul rax, r10
    rax = v12824;

    // 0x18042aa52: sub rsi, rcx
    rsi = t8;

    // 0x18042aa55: add rcx, rax
    rcx = t9;

    // 0x18042aa58: sub rsi, rax
    rsi = t10;

    // 0x18042aa5b: mov r14, qword ptr [rbp - 0x28]
    r14 = v12032;

    // 0x18042aa63: add rsi, rcx
    rsi = v12844;

    // 0x18042aa6a: mov rax, qword ptr [rbp - 0x140]
    rax = v8962;

    // 0x18042aa71: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v11425;

    // 0x18042aa78: sub rcx, rax
    rcx = t11;

    // 0x18042aa7b: mov r10, qword ptr [rbp - 0x18]
    r10 = v12067;

    // 0x18042aa83: add rcx, rax
    rcx = v12885;

    // 0x18042aa86: mov rax, r13
    rax = v11780;

    // 0x18042aa89: sub rax, rcx
    rax = t12;

    // 0x18042aa9f: sub r12, rcx
    r12 = t12;

    // 0x18042aaa2: add rcx, rax
    rcx = v12903;

    // 0x18042aaa5: sub r12, rax
    r12 = v12931;

    // 0x18042aaac: add r12, rcx
    r12 = v12939;

    // 0x18042aaaf: mov cl, byte ptr [rbp - 2]
    rcx = t13;

    // 0x18042aab2: or cl, byte ptr [rbp - 3]
    rcx = t13;

    // 0x18042aabd: or cl, dl
    rcx = t13;

    // 0x18042aabf: mov edx, ecx
    rdx = t14;

    // 0x18042aac1: mov cl, byte ptr [rbp - 0x38]
    rcx = t15;

    // 0x18042aac4: or cl, al
    rcx = t16;

    // 0x18042aac6: and cl, dl
    rcx = t13;

    // 0x18042aacb: mov rsi, rax
    rsi = v13013;

    // 0x18042aace: or rsi, qword ptr [rbp - 0x58]
    rsi = v13015;

    // 0x18042aad6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8977;

    // 0x18042aadd: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9340;

    // 0x18042aae4: sub rcx, rdx
    rcx = t17;

    // 0x18042aae7: imul rcx, rsi
    rcx = v13039;

    // 0x18042aaeb: add rcx, rdx
    rcx = t18;

    // 0x18042aafe: mov r8, qword ptr [rbp - 0x158]
    r8 = v8990;

    // 0x18042ab05: mov r13, qword ptr [rbp - 0x100]
    r13 = v10739;

    // 0x18042ab13: add r8, r13
    r8 = v13074;

    // 0x18042ab25: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11828;

    // 0x18042ab37: mov rbx, rdi
    rbx = v13120;

    // 0x18042ab3a: mov rdi, rdx
    rdi = v13137;

    // 0x18042ab6c: and rsi, rdx
    rsi = v13156;

    // 0x18042ab7c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11164;

    // 0x18042ab84: add r8, rsi
    r8 = v13090;

    // 0x18042ab87: add rsi, r13
    rsi = v13086;

    // 0x18042ab8d: mov rcx, r14
    rcx = v12860;

    // 0x18042ab90: mov r13, qword ptr [rbp - 0x30]
    r13 = v11324;

    // 0x18042ab94: or rcx, r13
    rcx = v13271;

    // 0x18042ab9b: add rsi, r8
    rsi = v13245;

    // 0x18042ab9e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9003;

    // 0x18042aba5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9532;

    // 0x18042abac: sub rdi, rdx
    rdi = t19;

    // 0x18042abb3: sub r15, rdx
    r15 = t20;

    // 0x18042abb6: sub r15, rdi
    r15 = v13308;

    // 0x18042abbd: add r15, rdi
    r15 = v13304;

    // 0x18042abc0: add rdx, r15
    rdx = v13292;

    // 0x18042abca: add r15, rdx
    r15 = v13336;

    // 0x18042abcd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9016;

    // 0x18042abd1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10754;

    // 0x18042abd8: sub rcx, rdx
    rcx = t21;

    // 0x18042abdb: mov r10, qword ptr [rbp - 0x38]
    r10 = v13017;

    // 0x18042abdf: imul rcx, r10
    rcx = v13368;

    // 0x18042abe3: add rcx, rdx
    rcx = t22;

    // 0x18042abf4: mov rbx, qword ptr [rbp - 0x178]
    rbx = v9042;

    // 0x18042ac03: mov rdx, qword ptr [rbp - 0x180]
    rdx = v9029;

    // 0x18042ac0d: mov r8, qword ptr [rbp - 0x20]
    r8 = v9128;

    // 0x18042ac18: or rax, r8
    rax = v13013;

    // 0x18042ac1b: or rax, r13
    rax = v13436;

    // 0x18042ac1e: or rax, r14
    rax = v13443;

    // 0x18042ac21: imul rdx, rax
    rdx = v13419;

    // 0x18042ac25: mov r8, rdx
    r8 = v13457;

    // 0x18042ac28: mul rbx
    rax = v13407;

    // 0x18042ac2b: add rdx, r8
    rdx = v13461;

    // 0x18042ac3c: mov rax, qword ptr [rbp - 0x68]
    rax = v12354;

    // 0x18042ac40: or rax, r9
    rax = v13503;

    // 0x18042ac54: or rcx, r11
    rcx = v13528;

    // 0x18042ac57: mov rax, qword ptr [rbp - 0xa0]
    rax = v9055;

    // 0x18042ac5e: sub rax, rcx
    rax = v13542;

    // 0x18042ac66: add rax, rcx
    rax = v13535;

    // 0x18042ac70: mov rax, qword ptr [rbp - 0xa8]
    rax = v9068;

    // 0x18042ac77: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9404;

    // 0x18042ac7e: sub rax, rdi
    rax = t23;

    // 0x18042ac81: imul rax, r10
    rax = v13579;

    // 0x18042ac85: add rax, rdi
    rax = t24;

    // 0x18042ac99: mov r13, qword ptr [rbp - 0x118]
    r13 = v9843;

    // 0x18042aca0: mov r11, r13
    r11 = v13612;

    // 0x18042aca3: xor r11, r8
    r11 = v13610;

    // 0x18042acaa: mov rcx, r11
    rcx = v13623;

    // 0x18042acb1: mov r10, r11
    r10 = v13623;

    // 0x18042acbb: mov rdi, r13
    rdi = v13612;

    // 0x18042acc8: xor r13, r9
    r13 = v13654;

    // 0x18042accf: mov rcx, r13
    rcx = v13663;

    // 0x18042acd6: mov rbx, r13
    rbx = v13663;

    // 0x18042ad08: mov rax, qword ptr [rbp - 0x88]
    rax = v10513;

    // 0x18042ad22: mov r11, qword ptr [rbp - 0x120]
    r11 = v10271;

    // 0x18042ad2d: add rdi, r8
    rdi = v13734;

    // 0x18042ad40: mov r13, qword ptr [rbp - 0xd0]
    r13 = v8792;

    // 0x18042ad4b: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11276;

    // 0x18042ad55: sub rbx, r8
    rbx = v13799;

    // 0x18042ad5b: mov r14, qword ptr [rbp - 0x18]
    r14 = v12067;

    // 0x18042ad63: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8365;

    // 0x18042ad6a: mov rcx, r10
    rcx = v13829;

    // 0x18042ad70: sub rcx, r8
    rcx = v13833;

    // 0x18042ad73: sub rcx, rbx
    rcx = v13841;

    // 0x18042ad83: add r8, rdi
    r8 = v13765;

    // 0x18042ad86: add r8, rbx
    r8 = v13867;

    // 0x18042ad9b: add rcx, r9
    rcx = v13885;

    // 0x18042ad9e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8923;

    // 0x18042ada5: mov r8, qword ptr [rbp - 0x138]
    r8 = v10123;

    // 0x18042adcd: mov r11, qword ptr [rbp - 0x128]
    r11 = v10349;

    // 0x18042add4: sub r11, rdi
    r11 = v13940;

    // 0x18042addf: add r10, r11
    r10 = v13829;

    // 0x18042ade5: sub r9, rdi
    r9 = v13964;

    // 0x18042adf8: add rdi, r8
    rdi = v13954;

    // 0x18042adfb: add rdi, r11
    rdi = v13998;

    // 0x18042ae02: mov rbx, r14
    rbx = v13823;

    // 0x18042ae05: add rdi, r10
    rdi = v14006;

    // 0x18042ae2b: add r8, r9
    r8 = v14044;

    // 0x18042ae31: mov r9, qword ptr [rbp - 0x148]
    r9 = v10249;

    // 0x18042ae3f: mov r9, qword ptr [rbp - 0x170]
    r9 = v8246;

    // 0x18042ae46: mov r11, qword ptr [rbp - 0x60]
    r11 = v12034;

    // 0x18042ae4d: mov r14, qword ptr [rbp - 0x70]
    r14 = v12168;

    // 0x18042ae55: mov r14, qword ptr [rbp - 0x90]
    r14 = v12317;

    // 0x18042ae60: mov r14, qword ptr [rbp - 0x80]
    r14 = v12866;

    // 0x18042ae72: mov r14, qword ptr [rbp - 0x98]
    r14 = v13051;

    // 0x18042ae8e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13382;

    // 0x18042ae99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v13476;

    // 0x18042aeab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13556;

    // 0x18042aeb9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v13591;

    // 0x18042aee4: mov r12, r9
    r12 = v14076;

    // 0x18042aef8: imul rax, r10
    rax = v14285;

    // 0x18042af06: imul rdx, r10
    rdx = v14291;

    // 0x18042af1b: sub rdx, rcx
    rdx = v14293;

    // 0x18042af30: sub rdx, rsi
    rdx = v14311;

    // 0x18042af45: sub rdx, rdi
    rdx = v14333;

    // 0x18042af61: add rax, rcx
    rax = v14377;

    // 0x18042af64: add rax, rsi
    rax = v14385;

    // 0x18042af67: add rax, rdi
    rax = v14393;

    // 0x18042af6a: add rax, r8
    rax = v14401;

    // 0x18042af84: pop rbp
    rbp = v8260;

    // 0x1803f1678: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v14250;

    // 0x1803f1680: mov rax, qword ptr [r12 + 0x198]
    rax = v13897;

    // 0x18172619e: mov rax, qword ptr [r12]
    rax = v14078;

    // 0x181453b9d: mov rbp, rsp
    rbp = v14530;

    // 0x181453ba7: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181453bb3: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v14491;

    // 0x181453beb: mov r10, qword ptr [r12 + 0x198]
    r10 = v14451;

    // 0x181453c0d: imul rdx, rax
    rdx = v14631;

    // 0x181453c24: mov r15, rdi
    r15 = v14660;

    // 0x181453c3e: mov r9, r10
    r9 = v14609;

    // 0x181453c5f: or rsi, r9
    rsi = v14688;

    // 0x181453c65: mov r9, r10
    r9 = v14609;

    // 0x181453c8e: add r8, rsi
    r8 = v14805;

    // 0x181453c91: mov rdi, qword ptr [r12 + 0x138]
    rdi = v14176;

    // 0x181453c99: imul r8, r15
    r8 = v14822;

    // 0x181453caa: mov r9, rdi
    r9 = v14830;

    // 0x181453cad: xor r9, rsi
    r9 = t25;

    // 0x181453cb0: imul r9, rsi
    r9 = t26;

    // 0x181453cb4: mov rcx, r9
    rcx = v14855;

    // 0x181453cb7: shr rcx, 0x3c
    rcx = t27;

    // 0x181453cbb: mov r10, r9
    r10 = v14855;

    // 0x181453cbe: shr r10, 0x20
    r10 = t28;

    // 0x181453cc2: shr r10, cl
    r10 = t29;

    // 0x181453cc8: xor r10, r9
    r10 = t30;

    // 0x181453ccb: imul r10, rsi
    r10 = t31;

    // 0x181453ccf: mov rbx, r10
    rbx = v14899;

    // 0x181453cdc: mov r9, rdi
    r9 = v14830;

    // 0x181453cdf: xor r9, rsi
    r9 = t32;

    // 0x181453ce2: imul r9, rsi
    r9 = t33;

    // 0x181453ce6: mov rcx, r9
    rcx = v14916;

    // 0x181453ce9: shr rcx, 0x3c
    rcx = t34;

    // 0x181453ced: mov r8, r9
    r8 = v14916;

    // 0x181453cf0: shr r8, 0x20
    r8 = t35;

    // 0x181453cf4: shr r8, cl
    r8 = t36;

    // 0x181453cf7: xor r8, r9
    r8 = t37;

    // 0x181453d04: mov r11, rdi
    r11 = v14830;

    // 0x181453d07: xor r11, r10
    r11 = t38;

    // 0x181453d0a: imul r11, r10
    r11 = t39;

    // 0x181453d0e: mov rcx, r11
    rcx = v14963;

    // 0x181453d11: shr rcx, 0x3c
    rcx = t40;

    // 0x181453d15: mov r9, r11
    r9 = v14963;

    // 0x181453d18: shr r9, 0x20
    r9 = t41;

    // 0x181453d1c: shr r9, cl
    r9 = t42;

    // 0x181453d1f: imul r8, rsi
    r8 = t43;

    // 0x181453d23: xor r9, r11
    r9 = t44;

    // 0x181453d26: imul r9, r10
    r9 = t45;

    // 0x181453d2a: xor r9, r8
    r9 = t46;

    // 0x181453d37: mov r10, rdi
    r10 = v14830;

    // 0x181453d3a: xor r10, rsi
    r10 = t47;

    // 0x181453d3d: imul r10, rsi
    r10 = t48;

    // 0x181453d41: mov rcx, r10
    rcx = v15025;

    // 0x181453d44: shr rcx, 0x3c
    rcx = t49;

    // 0x181453d48: mov r11, r10
    r11 = v15025;

    // 0x181453d4b: shr r11, 0x20
    r11 = t50;

    // 0x181453d4f: shr r11, cl
    r11 = t51;

    // 0x181453d5c: xor rcx, r9
    rcx = t52;

    // 0x181453d5f: xor r11, r10
    r11 = t53;

    // 0x181453d62: imul r11, rsi
    r11 = t54;

    // 0x181453d66: xor r11, r8
    r11 = t55;

    // 0x181453d73: xor rsi, r11
    rsi = t56;

    // 0x181453d76: xor rbx, r8
    rbx = t57;

    // 0x181453d8a: add r11, rbx
    r11 = t58;

    // 0x181453d8f: or rsi, rcx
    rsi = t59;

    // 0x181453d92: sete bl
    rbx = t60;

    // 0x181453d9f: xor rdi, rsi
    rdi = t61;

    // 0x181453da2: imul rdi, rsi
    rdi = t62;

    // 0x181453da6: mov rcx, rdi
    rcx = v15143;

    // 0x181453da9: shr rcx, 0x3c
    rcx = t63;

    // 0x181453dad: mov r9, rdi
    r9 = v15143;

    // 0x181453db0: shr r9, 0x20
    r9 = t64;

    // 0x181453db4: shr r9, cl
    r9 = t65;

    // 0x181453db7: xor r9, rdi
    r9 = t66;

    // 0x181453dba: imul r9, rsi
    r9 = t67;

    // 0x181453dbe: xor r9, r8
    r9 = t68;

    // 0x181453dd0: sete sil
    rsi = t69;

    // 0x181453dd4: mov r9, rsi
    r9 = v15207;

    // 0x181453dd7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14213;

    // 0x181453de9: mov rdi, rcx
    rdi = v15211;

    // 0x181453dec: mov r8, rcx
    r8 = v15211;

    // 0x181453def: xor rdi, rsi
    rdi = v15213;

    // 0x181453df6: mov rcx, rdi
    rcx = v15226;

    // 0x181453dfd: mov r15, rdi
    r15 = v15226;

    // 0x181453e0e: mov rcx, qword ptr [r12]
    rcx = v14470;

    // 0x181453e16: mov ecx, dword ptr [r12 + 8]
    rcx = t70;

    // 0x181453e1e: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181453e27: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x181453e33: mov rcx, qword ptr [r12 + 0x78]
    rcx = v14104;

    // 0x181453e3c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181453e4b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v14117;

    // 0x181453e57: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v13284;

    // 0x181453e80: and r9d, ebx
    r9 = t71;

    // 0x181453e98: mov rdi, r8
    rdi = v15217;

    // 0x181453e9b: xor rdi, rsi
    rdi = v15414;

    // 0x181453ea2: mov rcx, rdi
    rcx = v15425;

    // 0x181453ea9: mov rdx, rdi
    rdx = v15425;

    // 0x181453eb0: shr rdx, cl
    rdx = v15440;

    // 0x181453ec7: mov rdi, r8
    rdi = v15217;

    // 0x181453eca: mov rbx, r8
    rbx = v15217;

    // 0x181453ecd: xor rdi, rsi
    rdi = v15472;

    // 0x181453ed4: mov rcx, rdi
    rcx = v15485;

    // 0x181453edb: mov r8, rdi
    r8 = v15485;

    // 0x181453ee2: shr r8, cl
    r8 = v15500;

    // 0x181453ef2: mov rdx, rcx
    rdx = v15516;

    // 0x181453f1a: imul r11, r9
    r11 = t72;

    // 0x181453f1e: mov r9, r14
    r9 = v14565;

    // 0x181453f34: sub r10, r11
    r10 = t73;

    // 0x181453f37: imul r10, rcx
    r10 = v15602;

    // 0x181453f3b: mov rcx, rdx
    rcx = v15523;

    // 0x181453f4e: mov rdi, rbx
    rdi = v15476;

    // 0x181453f55: xor rdi, rsi
    rdi = v15625;

    // 0x181453f5c: mov rcx, rdi
    rcx = v15647;

    // 0x181453f63: mov r8, rdi
    r8 = v15647;

    // 0x181453f92: mov rdi, rcx
    rdi = v15728;

    // 0x181453fa2: mov rsi, rbx
    rsi = v15476;

    // 0x181453fa5: xor rsi, rdx
    rsi = v15734;

    // 0x181453fac: mov rcx, rsi
    rcx = v15745;

    // 0x181453fb3: mov r8, rsi
    r8 = v15745;

    // 0x181453fbf: mov rbx, rdi
    rbx = v15774;

    // 0x181453fd7: add r10, r11
    r10 = t74;

    // 0x181453fda: mov rdx, r8
    rdx = v15805;

    // 0x181453fdd: sub rdx, r10
    rdx = t75;

    // 0x181453fea: mov rdi, r13
    rdi = v15382;

    // 0x181453fed: xor rdi, rsi
    rdi = v15841;

    // 0x181453ff4: mov rcx, rdi
    rcx = v15852;

    // 0x181453ffb: mov r14, rdi
    r14 = v15852;

    // 0x18145400f: add rax, rdx
    rax = t76;

    // 0x181454020: sub r11, r10
    r11 = t77;

    // 0x181454023: sub r11, rax
    r11 = v15897;

    // 0x181454037: mov rsi, r13
    rsi = v15382;

    // 0x18145403a: xor rsi, rdx
    rsi = v15924;

    // 0x181454041: mov rcx, rsi
    rcx = v15935;

    // 0x181454048: mov rdi, rsi
    rdi = v15935;

    // 0x181454073: mov rdi, r13
    rdi = v15382;

    // 0x181454076: xor rdi, rsi
    rdi = v15991;

    // 0x18145407d: mov rcx, rdi
    rcx = v16002;

    // 0x181454084: mov r8, rdi
    r8 = v16002;

    // 0x1814540ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14660;

    // 0x1814540ba: imul r11, rsi
    r11 = v15905;

    // 0x1814540d1: mov rdi, r13
    rdi = v15382;

    // 0x1814540d4: xor rdi, rsi
    rdi = v16113;

    // 0x1814540db: mov rcx, rdi
    rcx = v16124;

    // 0x1814540e2: mov r8, rdi
    r8 = v16124;

    // 0x181454109: mov rbx, rsi
    rbx = v16188;

    // 0x181454116: mov rdi, r13
    rdi = v15382;

    // 0x181454119: xor rdi, rsi
    rdi = v16192;

    // 0x181454120: mov rcx, rdi
    rcx = v16203;

    // 0x181454127: mov r8, rdi
    r8 = v16203;

    // 0x18145412e: shr r8, cl
    r8 = v16218;

    // 0x181454140: sub r8, r10
    r8 = t78;

    // 0x181454143: sub r8, rax
    r8 = v16259;

    // 0x181454146: sub r8, r11
    r8 = t79;

    // 0x181454153: add rcx, r8
    rcx = t80;

    // 0x181454156: add r10, qword ptr [rbp - 0x68]
    r10 = t81;

    // 0x18145415a: add r10, rax
    r10 = v16293;

    // 0x18145415d: add r10, r11
    r10 = t82;

    // 0x181454175: add r10, r15
    r10 = t83;

    // 0x181454178: add r10, rcx
    r10 = v16334;

    // 0x18145417f: mov rax, qword ptr [rbp - 0x10]
    rax = v15289;

    // 0x181454183: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15341;

    // 0x181454187: sub rax, rcx
    rax = t84;

    // 0x18145418a: mov r12, qword ptr [rbp - 0x50]
    r12 = v15774;

    // 0x18145418e: or r12, qword ptr [rbp - 0x58]
    r12 = v15582;

    // 0x181454196: or r12, qword ptr [rbp - 0x30]
    r12 = t85;

    // 0x18145419a: imul rax, r12
    rax = t86;

    // 0x18145419e: add rax, rcx
    rax = t87;

    // 0x1814541bf: or rbx, qword ptr [rbp - 0x48]
    rbx = v16080;

    // 0x1814541db: mov r11, r13
    r11 = v15382;

    // 0x1814541ef: mov rdi, r13
    rdi = v15382;

    // 0x181454200: mov rcx, rax
    rcx = v16460;

    // 0x181454229: mov r8, r10
    r8 = v16601;

    // 0x181454233: mov r8, r11
    r8 = v16477;

    // 0x181454292: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16404;

    // 0x181454296: sub rbx, rcx
    rbx = t88;

    // 0x181454299: add rbx, rax
    rbx = t89;

    // 0x18145429c: mov r8, qword ptr [rbp - 0x18]
    r8 = v16442;

    // 0x1814542a0: imul rbx, r8
    rbx = v16793;

    // 0x1814542a4: add rbx, rcx
    rbx = t90;

    // 0x1814542a7: mov rax, qword ptr [rbp - 0x80]
    rax = v15315;

    // 0x1814542ab: mov rdi, qword ptr [rbp - 0x78]
    rdi = v15354;

    // 0x1814542af: sub rax, rdi
    rax = t91;

    // 0x1814542b2: imul rax, r12
    rax = t92;

    // 0x1814542b6: mov rsi, rax
    rsi = v16827;

    // 0x1814542c3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15578;

    // 0x1814542ca: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14552;

    // 0x1814542d4: lea rax, [rsi + rdi]
    rax = t93;

    // 0x1814542d8: sub rcx, rsi
    rcx = t94;

    // 0x1814542e5: add rsi, rcx
    rsi = t95;

    // 0x1814542e8: imul rsi, r8
    rsi = v16874;

    // 0x1814542ec: add rsi, rax
    rsi = t96;

    // 0x1814542f3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v15328;

    // 0x1814542fa: sub rdi, r11
    rdi = v16905;

    // 0x1814542fd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15385;

    // 0x181454301: imul rdi, rsi
    rdi = t97;

    // 0x181454305: add rdi, r11
    rdi = v16917;

    // 0x181454315: sub rax, rdi
    rax = t98;

    // 0x181454322: add rcx, rax
    rcx = t99;

    // 0x181454325: imul rcx, qword ptr [rbp - 0x20]
    rcx = v16948;

    // 0x181454337: sub rax, rdi
    rax = t100;

    // 0x18145433a: add rdi, rcx
    rdi = t101;

    // 0x18145433d: sub rax, rcx
    rax = t102;

    // 0x18145434a: add r12, rax
    r12 = t103;

    // 0x18145434d: imul r12, r8
    r12 = v16995;

    // 0x181454351: add r12, rdi
    r12 = t104;

    // 0x181454362: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15476;

    // 0x18145436a: mov rdi, rsi
    rdi = v16915;

    // 0x181454383: add r14, rdx
    r14 = v17021;

    // 0x181454392: mov esi, dword ptr [rbp - 0x34]
    rsi = t70;

    // 0x181454395: mov ecx, esi
    rcx = t70;

    // 0x181454397: and ecx, 0x3fff8000
    rcx = t105;

    // 0x18145439d: mov eax, esi
    rax = t70;

    // 0x18145439f: and eax, 0x7fff
    rax = t106;

    // 0x1814543a4: imul r8d, eax, 0x4a06
    r8 = t107;

    // 0x1814543ab: mov edx, r8d
    rdx = t107;

    // 0x1814543ae: shl edx, 0xf
    rdx = t108;

    // 0x1814543b1: shr ecx, 0xf
    rcx = t109;

    // 0x1814543b4: imul r13d, ecx, 0x7757
    r13 = t110;

    // 0x1814543bb: mov r11d, r13d
    r11 = t110;

    // 0x1814543be: shl r11d, 0xf
    r11 = t111;

    // 0x1814543c2: imul r10d, eax, 0x7757
    r10 = t112;

    // 0x1814543c9: add r11d, r10d
    r11 = t113;

    // 0x1814543cc: mov r9d, r11d
    r9 = t113;

    // 0x1814543cf: add r11d, edx
    r11 = t114;

    // 0x1814543d2: mov edx, eax
    rdx = t106;

    // 0x1814543d4: shl edx, 0xf
    rdx = t115;

    // 0x1814543d7: sub edx, eax
    rdx = t116;

    // 0x1814543d9: imul eax, ecx, 0x4a06
    rax = t117;

    // 0x1814543df: add eax, edx
    rax = t118;

    // 0x1814543e1: shr r13d, 0xf
    r13 = t119;

    // 0x1814543e5: add r13d, eax
    r13 = t120;

    // 0x1814543e8: shr esi, 0x1e
    rsi = t121;

    // 0x1814543eb: imul eax, esi, 0x7757
    rax = t122;

    // 0x1814543f1: shr r8d, 0xf
    r8 = t123;

    // 0x1814543f5: add r8d, eax
    r8 = t124;

    // 0x1814543f8: add r8d, r13d
    r8 = t125;

    // 0x181454400: and r9d, eax
    r9 = t126;

    // 0x181454403: and eax, r11d
    rax = t127;

    // 0x181454406: and r11d, 0x39863005
    r11 = t128;

    // 0x18145440d: add r11d, r11d
    r11 = t129;

    // 0x181454416: seta r13b
    r13 = t130;

    // 0x18145441d: adc r13d, r8d
    r13 = t131;

    // 0x181454420: mov ecx, r13d
    rcx = t131;

    // 0x181454423: shl ecx, 0x1e
    rcx = t132;

    // 0x181454426: or ecx, eax
    rcx = t133;

    // 0x18145442d: add ecx, eax
    rcx = t134;

    // 0x18145442f: mov r8d, ecx
    r8 = t134;

    // 0x181454432: sub r8d, r11d
    r8 = t135;

    // 0x18145443a: and r8d, edx
    r8 = t136;

    // 0x18145443d: and ecx, edx
    rcx = t137;

    // 0x18145443f: mov r11d, r13d
    r11 = t131;

    // 0x181454442: and r11d, 3
    r11 = t138;

    // 0x18145444b: setb r9b
    r9 = t139;

    // 0x181454454: seta dl
    rdx = t140;

    // 0x18145445c: mov eax, r9d
    rax = t141;

    // 0x18145445f: adc eax, 0
    rax = t142;

    // 0x181454462: lea ecx, [rax + 1]
    rcx = t143;

    // 0x181454465: mov esi, ecx
    rsi = t143;

    // 0x181454467: sub esi, r11d
    rsi = t144;

    // 0x18145446a: sub esi, edx
    rsi = t145;

    // 0x18145446c: mov r13, rsi
    r13 = v17440;

    // 0x18145446f: shl r13, 0x1f
    r13 = t146;

    // 0x181454473: or r8, r13
    r8 = t147;

    // 0x181454478: sete r13b
    r13 = t148;

    // 0x18145447e: sete al
    rax = t149;

    // 0x181454481: and r9b, al
    r9 = t150;

    // 0x181454484: or r9b, r13b
    r9 = t151;

    // 0x181454489: seta al
    rax = t152;

    // 0x18145448c: add r11d, edx
    r11 = t153;

    // 0x18145448f: sete cl
    rcx = t154;

    // 0x181454492: and dl, cl
    rdx = t155;

    // 0x181454494: or dl, al
    rdx = t156;

    // 0x181454496: sub r9b, dl
    r9 = t157;

    // 0x1814544a3: and rax, r8
    rax = t158;

    // 0x1814544a6: add rdi, qword ptr [rbp - 0x28]
    rdi = v17047;

    // 0x1814544aa: movzx ecx, r9b
    rcx = t159;

    // 0x1814544ae: shl rcx, 0x3e
    rcx = t160;

    // 0x1814544b2: add rax, rdi
    rax = v17541;

    // 0x1814544b5: add rax, rcx
    rax = t161;

    // 0x1814544b8: imul rax, qword ptr [rbp - 0x20]
    rax = v17575;

    // 0x1814544bd: add rdi, qword ptr [rbp - 0xd8]
    rdi = v14609;

    // 0x1814544c4: add r14, rax
    r14 = v17583;

    // 0x1814544c7: sub rdi, rax
    rdi = t162;

    // 0x1814544ca: mov r11, qword ptr [rbp - 0x18]
    r11 = v16442;

    // 0x1814544ce: imul rdi, r11
    rdi = v17603;

    // 0x1814544d2: add rdi, r14
    rdi = t163;

    // 0x1814544df: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15578;

    // 0x1814544e6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v15367;

    // 0x1814544fd: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15710;

    // 0x18145451b: mov r9, qword ptr [rbp - 0x70]
    r9 = v16342;

    // 0x18145451f: mov r8, qword ptr [rbp - 0x90]
    r8 = v14274;

    // 0x18145452d: mov r10, qword ptr [rbp - 0x10]
    r10 = v16886;

    // 0x181454543: mov r12, r8
    r12 = v17685;

    // 0x181454546: setne bl
    rbx = t164;

    // 0x181454549: or bl, sil
    rbx = t164;

    // 0x18145454c: and bl, cl
    rbx = t165;

    // 0x181454551: or rcx, r11
    rcx = v17611;

    // 0x181454554: imul rcx, rax
    rcx = v17648;

    // 0x18145456f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v15302;

    // 0x181454576: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15266;

    // 0x181454591: mov rdi, qword ptr [rbp - 0x50]
    rdi = v15774;

    // 0x1814545a3: add rax, rcx
    rax = v17840;

    // 0x1814545bb: add rax, qword ptr [rbp - 0xd0]
    rax = t166;

    // 0x1814545d1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15385;

    // 0x1814545d5: imul r15, rcx
    r15 = t167;

    // 0x1814545e3: imul rax, rcx
    rax = t168;

    // 0x1814545f1: lea rdx, [rax + rcx]
    rdx = t169;

    // 0x1814545f5: imul rdx, qword ptr [rbp - 0x58]
    rdx = v17912;

    // 0x1814545fa: sub rax, rdx
    rax = t170;

    // 0x181454607: add rsi, rax
    rsi = t171;

    // 0x18145460e: sub rax, rsi
    rax = v17918;

    // 0x18145461b: add rdi, rax
    rdi = t172;

    // 0x18145461e: imul rdi, qword ptr [rbp - 0x48]
    rdi = v17950;

    // 0x181454623: sub rax, rdi
    rax = t173;

    // 0x181454626: add rax, rcx
    rax = t174;

    // 0x181454631: add r15, r8
    r15 = t175;

    // 0x181454634: add r15, rdx
    r15 = t176;

    // 0x181454637: add r15, rsi
    r15 = v17990;

    // 0x18145463a: add r15, rdi
    r15 = t177;

    // 0x18145463d: add r15, rax
    r15 = v18006;

    // 0x181454640: add r15, r9
    r15 = t178;

    // 0x18145464d: add rax, r15
    rax = t179;

    // 0x181454657: pop rbp
    rbp = v14447;

    // 0x1803ddb23: mov rsp, r12
    rsp = v17744;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14091;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16807;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17709;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17007;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14117;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12959;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14141;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13284;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13356;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v14176;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17617;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14226;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v17785;

    // 0x1803ddb33: call 0x1802925d0
    rsp = 0x7fff001feff8;

    // 0x1802925d0: mov rax, rcx
    rax = v18080;

    // 0x1802925d3: mov r9, rcx
    r9 = v18080;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925dd: movzx edx, dl
    rdx = t180;

    // 0x1802925ea: imul r11, rdx
    r11 = t181;

    // 0x1802925ee: movq xmm0, r11
    zmm0 = t182;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = t183;

    // 0x180292896: mov r9, rcx
    r9 = v18080;

    // 0x180292899: and r9, 0xf
    r9 = t184;

    // 0x18029289d: sub r9, 0x10
    r9 = t185;

    // 0x1802928a1: sub rcx, r9
    rcx = t186;

    // 0x1802928a4: sub rdx, r9
    rdx = t187;

    // 0x1802928a7: add r8, r9
    r8 = t188;

    // 0x1802928e7: add rcx, 0x80
    rcx = t189;

    // 0x1802928ee: sub r8, 0x80
    r8 = t190;

    // 0x1802928e7: add rcx, 0x80
    rcx = t191;

    // 0x1802928ee: sub r8, 0x80
    r8 = t192;

    // 0x1802928e7: add rcx, 0x80
    rcx = t193;

    // 0x1802928ee: sub r8, 0x80
    r8 = t194;

    // 0x1802928e7: add rcx, 0x80
    rcx = t195;

    // 0x1802928ee: sub r8, 0x80
    r8 = t196;

    // 0x1802928e7: add rcx, 0x80
    rcx = t197;

    // 0x1802928ee: sub r8, 0x80
    r8 = t198;

    // 0x1802928e7: add rcx, 0x80
    rcx = t199;

    // 0x1802928ee: sub r8, 0x80
    r8 = t200;

    // 0x1802928e7: add rcx, 0x80
    rcx = t201;

    // 0x1802928ee: sub r8, 0x80
    r8 = t202;

    // 0x1802928e7: add rcx, 0x80
    rcx = t203;

    // 0x1802928ee: sub r8, 0x80
    r8 = t204;

    // 0x1802928e7: add rcx, 0x80
    rcx = t205;

    // 0x1802928ee: sub r8, 0x80
    r8 = t206;

    // 0x1802928e7: add rcx, 0x80
    rcx = t207;

    // 0x1802928ee: sub r8, 0x80
    r8 = t208;

    // 0x1802928e7: add rcx, 0x80
    rcx = t209;

    // 0x1802928ee: sub r8, 0x80
    r8 = t210;

    // 0x1802928e7: add rcx, 0x80
    rcx = t211;

    // 0x1802928ee: sub r8, 0x80
    r8 = t212;

    // 0x1802928e7: add rcx, 0x80
    rcx = t213;

    // 0x1802928ee: sub r8, 0x80
    r8 = t214;

    // 0x1802928e7: add rcx, 0x80
    rcx = t215;

    // 0x1802928ee: sub r8, 0x80
    r8 = t216;

    // 0x1802928e7: add rcx, 0x80
    rcx = t217;

    // 0x1802928ee: sub r8, 0x80
    r8 = t218;

    // 0x1802928e7: add rcx, 0x80
    rcx = t219;

    // 0x1802928ee: sub r8, 0x80
    r8 = t220;

    // 0x1802928e7: add rcx, 0x80
    rcx = t221;

    // 0x1802928ee: sub r8, 0x80
    r8 = t222;

    // 0x1802928e7: add rcx, 0x80
    rcx = t223;

    // 0x1802928ee: sub r8, 0x80
    r8 = t224;

    // 0x1802928e7: add rcx, 0x80
    rcx = t225;

    // 0x1802928ee: sub r8, 0x80
    r8 = t226;

    // 0x1802928e7: add rcx, 0x80
    rcx = t227;

    // 0x1802928ee: sub r8, 0x80
    r8 = t228;

    // 0x1802928e7: add rcx, 0x80
    rcx = t229;

    // 0x1802928ee: sub r8, 0x80
    r8 = t230;

    // 0x1802928e7: add rcx, 0x80
    rcx = t231;

    // 0x1802928ee: sub r8, 0x80
    r8 = t232;

    // 0x1802928e7: add rcx, 0x80
    rcx = t233;

    // 0x1802928ee: sub r8, 0x80
    r8 = t234;

    // 0x1802928e7: add rcx, 0x80
    rcx = t235;

    // 0x1802928ee: sub r8, 0x80
    r8 = t236;

    // 0x1802928e7: add rcx, 0x80
    rcx = t237;

    // 0x1802928ee: sub r8, 0x80
    r8 = t238;

    // 0x1802928e7: add rcx, 0x80
    rcx = t239;

    // 0x1802928ee: sub r8, 0x80
    r8 = t240;

    // 0x1802928e7: add rcx, 0x80
    rcx = t241;

    // 0x1802928ee: sub r8, 0x80
    r8 = t242;

    // 0x1802928e7: add rcx, 0x80
    rcx = t243;

    // 0x1802928ee: sub r8, 0x80
    r8 = t244;

    // 0x1802928e7: add rcx, 0x80
    rcx = t245;

    // 0x1802928ee: sub r8, 0x80
    r8 = t246;

    // 0x1802928e7: add rcx, 0x80
    rcx = t247;

    // 0x1802928ee: sub r8, 0x80
    r8 = t248;

    // 0x1802928e7: add rcx, 0x80
    rcx = t249;

    // 0x1802928ee: sub r8, 0x80
    r8 = t250;

    // 0x1802928e7: add rcx, 0x80
    rcx = t251;

    // 0x1802928ee: sub r8, 0x80
    r8 = t252;

    // 0x1802928e7: add rcx, 0x80
    rcx = t253;

    // 0x1802928ee: sub r8, 0x80
    r8 = t254;

    // 0x1802928e7: add rcx, 0x80
    rcx = t255;

    // 0x1802928ee: sub r8, 0x80
    r8 = t256;

    // 0x1802928e7: add rcx, 0x80
    rcx = t257;

    // 0x1802928ee: sub r8, 0x80
    r8 = t258;

    // 0x1802928e7: add rcx, 0x80
    rcx = t259;

    // 0x1802928ee: sub r8, 0x80
    r8 = t260;

    // 0x1802928e7: add rcx, 0x80
    rcx = t261;

    // 0x1802928ee: sub r8, 0x80
    r8 = t262;

    // 0x1802928e7: add rcx, 0x80
    rcx = t263;

    // 0x1802928ee: sub r8, 0x80
    r8 = t264;

    // 0x1802928e7: add rcx, 0x80
    rcx = t265;

    // 0x1802928ee: sub r8, 0x80
    r8 = t266;

    // 0x1802928e7: add rcx, 0x80
    rcx = t267;

    // 0x1802928ee: sub r8, 0x80
    r8 = t268;

    // 0x1802928e7: add rcx, 0x80
    rcx = t269;

    // 0x1802928ee: sub r8, 0x80
    r8 = t270;

    // 0x1802928e7: add rcx, 0x80
    rcx = t271;

    // 0x1802928ee: sub r8, 0x80
    r8 = t272;

    // 0x1802928e7: add rcx, 0x80
    rcx = t273;

    // 0x1802928ee: sub r8, 0x80
    r8 = t274;

    // 0x1802928e7: add rcx, 0x80
    rcx = t275;

    // 0x1802928ee: sub r8, 0x80
    r8 = t276;

    // 0x1802928e7: add rcx, 0x80
    rcx = t277;

    // 0x1802928ee: sub r8, 0x80
    r8 = t278;

    // 0x1802928e7: add rcx, 0x80
    rcx = t279;

    // 0x1802928ee: sub r8, 0x80
    r8 = t280;

    // 0x1802928e7: add rcx, 0x80
    rcx = t281;

    // 0x1802928ee: sub r8, 0x80
    r8 = t282;

    // 0x1802928e7: add rcx, 0x80
    rcx = t283;

    // 0x1802928ee: sub r8, 0x80
    r8 = t284;

    // 0x1802928e7: add rcx, 0x80
    rcx = t285;

    // 0x1802928ee: sub r8, 0x80
    r8 = t286;

    // 0x1802928e7: add rcx, 0x80
    rcx = t287;

    // 0x1802928ee: sub r8, 0x80
    r8 = t288;

    // 0x1802928e7: add rcx, 0x80
    rcx = t289;

    // 0x1802928ee: sub r8, 0x80
    r8 = t290;

    // 0x1802928e7: add rcx, 0x80
    rcx = t291;

    // 0x1802928ee: sub r8, 0x80
    r8 = t292;

    // 0x1802928e7: add rcx, 0x80
    rcx = t293;

    // 0x1802928ee: sub r8, 0x80
    r8 = t294;

    // 0x1802928e7: add rcx, 0x80
    rcx = t295;

    // 0x1802928ee: sub r8, 0x80
    r8 = t296;

    // 0x1802928e7: add rcx, 0x80
    rcx = t297;

    // 0x1802928ee: sub r8, 0x80
    r8 = t298;

    // 0x1802928e7: add rcx, 0x80
    rcx = t299;

    // 0x1802928ee: sub r8, 0x80
    r8 = t300;

    // 0x1802928e7: add rcx, 0x80
    rcx = t301;

    // 0x1802928ee: sub r8, 0x80
    r8 = t302;

    // 0x1802928e7: add rcx, 0x80
    rcx = t303;

    // 0x1802928ee: sub r8, 0x80
    r8 = t304;

    // 0x1802928e7: add rcx, 0x80
    rcx = t305;

    // 0x1802928ee: sub r8, 0x80
    r8 = t306;

    // 0x1802928e7: add rcx, 0x80
    rcx = t307;

    // 0x1802928ee: sub r8, 0x80
    r8 = t308;

    // 0x1802928e7: add rcx, 0x80
    rcx = t309;

    // 0x1802928ee: sub r8, 0x80
    r8 = t310;

    // 0x1802928e7: add rcx, 0x80
    rcx = t311;

    // 0x1802928ee: sub r8, 0x80
    r8 = t312;

    // 0x1802928e7: add rcx, 0x80
    rcx = t313;

    // 0x1802928ee: sub r8, 0x80
    r8 = t314;

    // 0x1802928e7: add rcx, 0x80
    rcx = t315;

    // 0x1802928ee: sub r8, 0x80
    r8 = t316;

    // 0x1802928e7: add rcx, 0x80
    rcx = t317;

    // 0x1802928ee: sub r8, 0x80
    r8 = t318;

    // 0x1802928e7: add rcx, 0x80
    rcx = t319;

    // 0x1802928ee: sub r8, 0x80
    r8 = t320;

    // 0x1802928e7: add rcx, 0x80
    rcx = t321;

    // 0x1802928ee: sub r8, 0x80
    r8 = t322;

    // 0x1802928e7: add rcx, 0x80
    rcx = t323;

    // 0x1802928ee: sub r8, 0x80
    r8 = t324;

    // 0x1802928e7: add rcx, 0x80
    rcx = t325;

    // 0x1802928ee: sub r8, 0x80
    r8 = t326;

    // 0x1802928e7: add rcx, 0x80
    rcx = t327;

    // 0x1802928ee: sub r8, 0x80
    r8 = t328;

    // 0x1802928e7: add rcx, 0x80
    rcx = t329;

    // 0x1802928ee: sub r8, 0x80
    r8 = t330;

    // 0x1802928e7: add rcx, 0x80
    rcx = t331;

    // 0x1802928ee: sub r8, 0x80
    r8 = t332;

    // 0x1802928e7: add rcx, 0x80
    rcx = t333;

    // 0x1802928ee: sub r8, 0x80
    r8 = t334;

    // 0x1802928e7: add rcx, 0x80
    rcx = t335;

    // 0x1802928ee: sub r8, 0x80
    r8 = t336;

    // 0x1802928e7: add rcx, 0x80
    rcx = t337;

    // 0x1802928ee: sub r8, 0x80
    r8 = t338;

    // 0x1802928e7: add rcx, 0x80
    rcx = t339;

    // 0x1802928ee: sub r8, 0x80
    r8 = t340;

    // 0x1802928e7: add rcx, 0x80
    rcx = t341;

    // 0x1802928ee: sub r8, 0x80
    r8 = t342;

    // 0x1802928e7: add rcx, 0x80
    rcx = t343;

    // 0x1802928ee: sub r8, 0x80
    r8 = t344;

    // 0x1802928e7: add rcx, 0x80
    rcx = t345;

    // 0x1802928ee: sub r8, 0x80
    r8 = t346;

    // 0x1802928e7: add rcx, 0x80
    rcx = t347;

    // 0x1802928ee: sub r8, 0x80
    r8 = t348;

    // 0x1802928e7: add rcx, 0x80
    rcx = t349;

    // 0x1802928ee: sub r8, 0x80
    r8 = t350;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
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
    *(uint8_t*)0x7fff001fee7f = t358;
    *(uint8_t*)0x7fff001fee7e = t359;
    *(uint8_t*)0x7fff001fee7d = t360;
    *(uint8_t*)0x7fff001fee7c = t361;
    *(uint8_t*)0x7fff001fee7b = t362;
    *(uint8_t*)0x7fff001fee7a = t363;
    *(uint8_t*)0x7fff001fee79 = t364;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001feebf = t372;
    *(uint8_t*)0x7fff001feebe = t373;
    *(uint8_t*)0x7fff001feebd = t374;
    *(uint8_t*)0x7fff001feebc = t375;
    *(uint8_t*)0x7fff001feebb = t376;
    *(uint8_t*)0x7fff001feeba = t377;
    *(uint8_t*)0x7fff001feeb9 = t378;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t379;
    *(uint8_t*)0x7fff001feec6 = t380;
    *(uint8_t*)0x7fff001feec5 = t381;
    *(uint8_t*)0x7fff001feec4 = t382;
    *(uint8_t*)0x7fff001feec3 = t383;
    *(uint8_t*)0x7fff001feec2 = t384;
    *(uint8_t*)0x7fff001feec1 = t385;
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
    *(uint8_t*)0x7fff001feee7 = t386;
    *(uint8_t*)0x7fff001feee6 = t387;
    *(uint8_t*)0x7fff001feee5 = t388;
    *(uint8_t*)0x7fff001feee4 = t389;
    *(uint8_t*)0x7fff001feee3 = t390;
    *(uint8_t*)0x7fff001feee2 = t391;
    *(uint8_t*)0x7fff001feee1 = t392;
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
    *(uint8_t*)0x7fff001feeff = t393;
    *(uint8_t*)0x7fff001feefe = t394;
    *(uint8_t*)0x7fff001feefd = t395;
    *(uint8_t*)0x7fff001feefc = t396;
    *(uint8_t*)0x7fff001feefb = t397;
    *(uint8_t*)0x7fff001feefa = t398;
    *(uint8_t*)0x7fff001feef9 = t399;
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
    *(uint8_t*)0x7fff001fef0f = t400;
    *(uint8_t*)0x7fff001fef0e = t401;
    *(uint8_t*)0x7fff001fef0d = t402;
    *(uint8_t*)0x7fff001fef0c = t403;
    *(uint8_t*)0x7fff001fef0b = t404;
    *(uint8_t*)0x7fff001fef0a = t405;
    *(uint8_t*)0x7fff001fef09 = t406;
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
    *(uint8_t*)0x7fff001fef37 = t407;
    *(uint8_t*)0x7fff001fef36 = t408;
    *(uint8_t*)0x7fff001fef35 = t409;
    *(uint8_t*)0x7fff001fef34 = t410;
    *(uint8_t*)0x7fff001fef33 = t411;
    *(uint8_t*)0x7fff001fef32 = t412;
    *(uint8_t*)0x7fff001fef31 = t413;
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
    *(uint8_t*)0x7fff001fef67 = t414;
    *(uint8_t*)0x7fff001fef66 = t415;
    *(uint8_t*)0x7fff001fef65 = t416;
    *(uint8_t*)0x7fff001fef64 = t417;
    *(uint8_t*)0x7fff001fef63 = t418;
    *(uint8_t*)0x7fff001fef62 = t419;
    *(uint8_t*)0x7fff001fef61 = t420;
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
    *(uint8_t*)0x7fff001fef7f = t421;
    *(uint8_t*)0x7fff001fef7e = t422;
    *(uint8_t*)0x7fff001fef7d = t423;
    *(uint8_t*)0x7fff001fef7c = t424;
    *(uint8_t*)0x7fff001fef7b = t425;
    *(uint8_t*)0x7fff001fef7a = t426;
    *(uint8_t*)0x7fff001fef79 = t427;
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
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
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

    // 0x18040125b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18108ef9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18108efad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18108efc2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181780f5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t428;
    *(uint8_t*)0x7fff001fee36 = t429;
    *(uint8_t*)0x7fff001fee35 = t430;
    *(uint8_t*)0x7fff001fee34 = t431;
    *(uint8_t*)0x7fff001fee33 = t432;
    *(uint8_t*)0x7fff001fee32 = t433;
    *(uint8_t*)0x7fff001fee31 = t434;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181780f87: cmp eax, esi
    *(bytes<0>*)<sym> = 0x68;

    // 0x181780f9c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18178102a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3054;

    // 0x181781036: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x181781043: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2985;

    // 0x18178106c: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x18178107f: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3172;

    // 0x18178108b: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1817810ce: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3270;

    // 0x1817810dd: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1817810e5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3301;

    // 0x18178110c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x37f72d1c44d223af;

    // 0x18178110f: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x18178111f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x37f72d1c44d223b0;

    // 0x181781122: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3335;

    // 0x18178113f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3390;

    // 0x181781149: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3405;

    // 0x181781165: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3442;

    // 0x1817811d6: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v3461;

    // 0x18178120c: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3557;

    // 0x181781270: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x181781285: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3778;

    // 0x18178128d: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3791;

    // 0x181781294: mov dword ptr [r11 + rdi], r15d
    *(uint32_t*)0x7fff001fed98 = 0xf180dd66;

    // 0x1817812ac: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817812ca: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3856;

    // 0x1817812e5: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3850;

    // 0x181781397: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v3961;

    // 0x1817813c0: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4057;

    // 0x1817813f6: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4203;

    // 0x181781414: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v4241;

    // 0x181781429: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4280;

    // 0x181781452: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3947;

    // 0x1817814ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817814f4: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v4514;

    // 0x1817814fb: sete byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x18178150f: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4437;

    // 0x181781538: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v4495;

    // 0x18178154c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181781556: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v4630;

    // 0x18178159a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817815a5: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4719;

    // 0x18178166d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181781676: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4954;

    // 0x1817816be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1817816c4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5055;

    // 0x1817816cf: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v5068;

    // 0x18178170f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18178171b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5153;

    // 0x181781825: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5465;

    // 0x181781877: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18178199b: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v5588;

    // 0x1817819b3: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5924;

    // 0x1817819d5: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5994;

    // 0x1817819e3: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v6024;

    // 0x1817819fb: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v6061;

    // 0x181781a1c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6098;

    // 0x181781a24: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v6116;

    // 0x181781a44: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6142;

    // 0x181781a6c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6214;

    // 0x181781bd3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6646;

    // 0x181781c55: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v6804;

    // 0x181781c63: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6833;

    // 0x181781d08: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6901;

    // 0x181781d26: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7089;

    // 0x181781e1f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7375;

    // 0x181781e41: mov qword ptr [rax], r13
    *(uint64_t*)0x7fff001fee40 = v7097;

    // 0x181781e44: mov qword ptr [rax + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7230;

    // 0x181781ead: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7549;

    // 0x181781f16: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v7510;

    // 0x181781f32: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7717;

    // 0x181781f6b: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7784;

    // 0x181782046: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8026;

    // 0x18178208d: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8139;

    // 0x1803ac8db: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8264;

    // 0x1809adb35: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8283;

    // 0x1809adb46: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8304;

    // 0x180429c44: push rbp
    *(uint64_t*)0x7fff001fee30 = v8260;

    // 0x180429c53: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v8365;

    // 0x180429c76: cmp eax, 0x68
    *(bytes<0>*)<sym> = 0x0;

    // 0x180429c91: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180429d50: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8608;

    // 0x180429da3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180429db0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8792;

    // 0x180429dd7: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xe6153684b8d9ea39;

    // 0x180429dde: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180429dee: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xe6153684b8d9ea3a;

    // 0x180429dfa: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t435;
    *(uint8_t*)0x7fff001fedc6 = t436;
    *(uint8_t*)0x7fff001fedc5 = t437;
    *(uint8_t*)0x7fff001fedc4 = t438;
    *(uint8_t*)0x7fff001fedc3 = t439;
    *(uint8_t*)0x7fff001fedc2 = t440;
    *(uint8_t*)0x7fff001fedc1 = t441;
    *(uint64_t*)0x7fff001fedc0 = v8861;

    // 0x180429e28: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v8923;

    // 0x180429e34: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t442;
    *(uint8_t*)0x7fff001feda6 = t443;
    *(uint8_t*)0x7fff001feda5 = t444;
    *(uint8_t*)0x7fff001feda4 = t445;
    *(uint8_t*)0x7fff001feda3 = t446;
    *(uint8_t*)0x7fff001feda2 = t447;
    *(uint8_t*)0x7fff001feda1 = t448;
    *(uint64_t*)0x7fff001feda0 = v8936;

    // 0x180429e43: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t449;
    *(uint8_t*)0x7fff001fedb6 = t450;
    *(uint8_t*)0x7fff001fedb5 = t451;
    *(uint8_t*)0x7fff001fedb4 = t452;
    *(uint8_t*)0x7fff001fedb3 = t453;
    *(uint8_t*)0x7fff001fedb2 = t454;
    *(uint8_t*)0x7fff001fedb1 = t455;
    *(uint64_t*)0x7fff001fedb0 = v8949;

    // 0x180429e4f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t456;
    *(uint8_t*)0x7fff001fecf6 = t457;
    *(uint8_t*)0x7fff001fecf5 = t458;
    *(uint8_t*)0x7fff001fecf4 = t459;
    *(uint8_t*)0x7fff001fecf3 = t460;
    *(uint8_t*)0x7fff001fecf2 = t461;
    *(uint8_t*)0x7fff001fecf1 = t462;
    *(uint64_t*)0x7fff001fecf0 = v8962;

    // 0x180429e66: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t463;
    *(uint8_t*)0x7fff001fed9e = t464;
    *(uint8_t*)0x7fff001fed9d = t465;
    *(uint8_t*)0x7fff001fed9c = t466;
    *(uint8_t*)0x7fff001fed9b = t467;
    *(uint8_t*)0x7fff001fed9a = t468;
    *(uint8_t*)0x7fff001fed99 = t469;
    *(uint64_t*)0x7fff001fed98 = v8977;

    // 0x180429e75: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v8990;

    // 0x180429e84: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t470;
    *(uint8_t*)0x7fff001fecce = t471;
    *(uint8_t*)0x7fff001feccd = t472;
    *(uint8_t*)0x7fff001feccc = t473;
    *(uint8_t*)0x7fff001feccb = t474;
    *(uint8_t*)0x7fff001fecca = t475;
    *(uint8_t*)0x7fff001fecc9 = t476;
    *(uint64_t*)0x7fff001fecc8 = v9003;

    // 0x180429e93: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t477;
    *(uint8_t*)0x7fff001fedee = t478;
    *(uint8_t*)0x7fff001feded = t479;
    *(uint8_t*)0x7fff001fedec = t480;
    *(uint8_t*)0x7fff001fedeb = t481;
    *(uint8_t*)0x7fff001fedea = t482;
    *(uint8_t*)0x7fff001fede9 = t483;
    *(uint64_t*)0x7fff001fede8 = v9016;

    // 0x180429e9f: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9029;

    // 0x180429eae: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9042;

    // 0x180429ebd: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9055;

    // 0x180429ecc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t484;
    *(uint8_t*)0x7fff001fed8e = t485;
    *(uint8_t*)0x7fff001fed8d = t486;
    *(uint8_t*)0x7fff001fed8c = t487;
    *(uint8_t*)0x7fff001fed8b = t488;
    *(uint8_t*)0x7fff001fed8a = t489;
    *(uint8_t*)0x7fff001fed89 = t490;
    *(uint64_t*)0x7fff001fed88 = v9068;

    // 0x180429ed3: mov dword ptr [r8 + rdx], ebx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0xe;
    *(uint8_t*)0x7fff001fecac = 0xac;
    *(uint32_t*)0x7fff001fecac = 0xeac;

    // 0x180429eee: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xcb5c6aef04921e53;

    // 0x180429f01: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xcb5c6aef04921e54;

    // 0x180429f08: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9128;

    // 0x180429f60: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fec97 = 0xcc;
    *(uint8_t*)0x7fff001fec96 = 0x9d;
    *(uint8_t*)0x7fff001fec95 = 0x8;
    *(uint8_t*)0x7fff001fec94 = 0x29;
    *(uint8_t*)0x7fff001fec93 = 0x2;
    *(uint8_t*)0x7fff001fec92 = 0x70;
    *(uint8_t*)0x7fff001fec91 = 0x36;
    *(uint64_t*)0x7fff001fec90 = v9215;

    // 0x180429fd6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xcc;
    *(uint8_t*)0x7fff001fed06 = 0x9d;
    *(uint8_t*)0x7fff001fed05 = 0x8;
    *(uint8_t*)0x7fff001fed04 = 0x29;
    *(uint8_t*)0x7fff001fed03 = 0x2;
    *(uint8_t*)0x7fff001fed02 = 0x70;
    *(uint8_t*)0x7fff001fed01 = 0x36;
    *(uint64_t*)0x7fff001fed00 = v9340;

    // 0x18042a015: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xcc;
    *(uint8_t*)0x7fff001fecd6 = 0x9d;
    *(uint8_t*)0x7fff001fecd5 = 0x8;
    *(uint8_t*)0x7fff001fecd4 = 0x29;
    *(uint8_t*)0x7fff001fecd3 = 0x2;
    *(uint8_t*)0x7fff001fecd2 = 0x70;
    *(uint8_t*)0x7fff001fecd1 = 0x36;
    *(uint64_t*)0x7fff001fecd0 = v9404;

    // 0x18042a054: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9468;

    // 0x18042a090: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9532;

    // 0x18042a108: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8859;

    // 0x18042a136: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9728;

    // 0x18042a171: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v9803;

    // 0x18042a182: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v8246;

    // 0x18042a26b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10093;

    // 0x18042a273: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10108;

    // 0x18042a27a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x68;
    *(uint8_t*)0x7fff001fecfe = 0xcf;
    *(uint8_t*)0x7fff001fecfd = 0x44;
    *(uint8_t*)0x7fff001fecfc = 0x66;
    *(uint8_t*)0x7fff001fecfb = 0x45;
    *(uint8_t*)0x7fff001fecfa = 0x3;
    *(uint8_t*)0x7fff001fecf9 = 0x81;
    *(uint64_t*)0x7fff001fecf8 = v10123;

    // 0x18042a294: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x2d;
    *(uint8_t*)0x7fff001fece6 = 0xd8;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x92;
    *(uint8_t*)0x7fff001fece2 = 0xbc;
    *(uint8_t*)0x7fff001fece1 = 0xf9;
    *(uint64_t*)0x7fff001fece0 = v10158;

    // 0x18042a2ac: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9843;

    // 0x18042a2e2: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x40;
    *(uint8_t*)0x7fff001fecee = 0x52;
    *(uint8_t*)0x7fff001feced = 0xab;
    *(uint8_t*)0x7fff001fecec = 0xf0;
    *(uint8_t*)0x7fff001feceb = 0xa9;
    *(uint8_t*)0x7fff001fecea = 0x5;
    *(uint8_t*)0x7fff001fece9 = 0x72;
    *(uint64_t*)0x7fff001fece8 = v10249;

    // 0x18042a2f7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10271;

    // 0x18042a338: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10349;

    // 0x18042a3c6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10517;

    // 0x18042a3ee: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18042a431: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18042a47b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfe0b8eaa1c535c5;

    // 0x18042a48c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xcc;
    *(uint8_t*)0x7fff001fed36 = 0x9d;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0x29;
    *(uint8_t*)0x7fff001fed33 = 0x2;
    *(uint8_t*)0x7fff001fed32 = 0x70;
    *(uint8_t*)0x7fff001fed31 = 0x36;
    *(uint64_t*)0x7fff001fed30 = v10739;

    // 0x18042a4a1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xcc;
    *(uint8_t*)0x7fff001fed2e = 0x9d;
    *(uint8_t*)0x7fff001fed2d = 0x8;
    *(uint8_t*)0x7fff001fed2c = 0x29;
    *(uint8_t*)0x7fff001fed2b = 0x2;
    *(uint8_t*)0x7fff001fed2a = 0x70;
    *(uint8_t*)0x7fff001fed29 = 0x36;
    *(uint64_t*)0x7fff001fed28 = v10754;

    // 0x18042a4e5: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v10819;

    // 0x18042a4f3: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0xa;
    *(uint8_t*)0x7fff001fed26 = 0xb1;
    *(uint8_t*)0x7fff001fed25 = 0x18;
    *(uint8_t*)0x7fff001fed24 = 0xc1;
    *(uint8_t*)0x7fff001fed23 = 0xa8;
    *(uint8_t*)0x7fff001fed22 = 0x4;
    *(uint8_t*)0x7fff001fed21 = 0x47;
    *(uint64_t*)0x7fff001fed20 = v10850;

    // 0x18042a5bb: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10513;

    // 0x18042a5d0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v11109;

    // 0x18042a5d7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v10426;

    // 0x18042a5de: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v11135;

    // 0x18042a5f2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11164;

    // 0x18042a63e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb7a0a2e27c25e03;

    // 0x18042a67e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v11324;

    // 0x18042a6c6: mov dword ptr [rbp - 0xac], eax
    *(uint32_t*)0x7fff001fed84 = 0x27036d8;

    // 0x18042a6db: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0xcc;
    *(uint8_t*)0x7fff001fed46 = 0x9d;
    *(uint8_t*)0x7fff001fed45 = 0x8;
    *(uint8_t*)0x7fff001fed44 = 0x29;
    *(uint8_t*)0x7fff001fed43 = 0x2;
    *(uint8_t*)0x7fff001fed42 = 0x70;
    *(uint8_t*)0x7fff001fed41 = 0x36;
    *(uint64_t*)0x7fff001fed40 = v11425;

    // 0x18042a6ed: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v11276;

    // 0x18042a6fd: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x193a1052;

    // 0x18042a705: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7d8fc928;

    // 0x18042a712: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x27036d8;

    // 0x18042a744: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11639;

    // 0x18042a74b: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x66c5efad;

    // 0x18042a75d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x193a1052;

    // 0x18042a762: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x66c5efae;

    // 0x18042a7b8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7c4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11828;

    // 0x18042a7cd: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7e1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11879;

    // 0x18042a848: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v12034;

    // 0x18042a85f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12067;

    // 0x18042a886: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v12115;

    // 0x18042a88d: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12032;

    // 0x18042a894: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12146;

    // 0x18042a89f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t491;
    *(uint8_t*)0x7fff001fedc6 = t492;
    *(uint8_t*)0x7fff001fedc5 = t493;
    *(uint8_t*)0x7fff001fedc4 = t494;
    *(uint8_t*)0x7fff001fedc3 = t495;
    *(uint8_t*)0x7fff001fedc2 = t496;
    *(uint8_t*)0x7fff001fedc1 = t497;
    *(uint64_t*)0x7fff001fedc0 = v12168;

    // 0x18042a904: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v12295;

    // 0x18042a90f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t498;
    *(uint8_t*)0x7fff001feda6 = t499;
    *(uint8_t*)0x7fff001feda5 = t500;
    *(uint8_t*)0x7fff001feda4 = t501;
    *(uint8_t*)0x7fff001feda3 = t502;
    *(uint8_t*)0x7fff001feda2 = t503;
    *(uint8_t*)0x7fff001feda1 = t504;
    *(uint64_t*)0x7fff001feda0 = v12317;

    // 0x18042a925: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v12354;

    // 0x18042a93e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a970: cmp dword ptr [rbp - 0xac], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a97e: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x827036d8;

    // 0x18042a9a2: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9a8: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9dd: cmp dword ptr [rbp - 0xb0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9e8: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9fa: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x66c5efad;

    // 0x18042aa04: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x193a1053;

    // 0x18042aa66: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t505;
    *(uint8_t*)0x7fff001fedb6 = t506;
    *(uint8_t*)0x7fff001fedb5 = t507;
    *(uint8_t*)0x7fff001fedb4 = t508;
    *(uint8_t*)0x7fff001fedb3 = t509;
    *(uint8_t*)0x7fff001fedb2 = t510;
    *(uint8_t*)0x7fff001fedb1 = t511;
    *(uint64_t*)0x7fff001fedb0 = v12866;

    // 0x18042aabf: mov edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x18042aad2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13017;

    // 0x18042aaee: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t513;
    *(uint8_t*)0x7fff001fed9e = t514;
    *(uint8_t*)0x7fff001fed9d = t515;
    *(uint8_t*)0x7fff001fed9c = t516;
    *(uint8_t*)0x7fff001fed9b = t517;
    *(uint8_t*)0x7fff001fed9a = t518;
    *(uint8_t*)0x7fff001fed99 = t519;
    *(uint64_t*)0x7fff001fed98 = v13051;

    // 0x18042ab1c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ab46: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ab4f: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042abe6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t520;
    *(uint8_t*)0x7fff001fedee = t521;
    *(uint8_t*)0x7fff001feded = t522;
    *(uint8_t*)0x7fff001fedec = t523;
    *(uint8_t*)0x7fff001fedeb = t524;
    *(uint8_t*)0x7fff001fedea = t525;
    *(uint8_t*)0x7fff001fede9 = t526;
    *(uint64_t*)0x7fff001fede8 = v13382;

    // 0x18042ac31: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13476;

    // 0x18042ac69: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v13556;

    // 0x18042ac88: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t527;
    *(uint8_t*)0x7fff001fed8e = t528;
    *(uint8_t*)0x7fff001fed8d = t529;
    *(uint8_t*)0x7fff001fed8c = t530;
    *(uint8_t*)0x7fff001fed8b = t531;
    *(uint8_t*)0x7fff001fed8a = t532;
    *(uint8_t*)0x7fff001fed89 = t533;
    *(uint64_t*)0x7fff001fed88 = v13591;

    // 0x18042ae4a: mov qword ptr [r9], r11
    *(uint64_t*)0x7fff001fee40 = v14078;

    // 0x18042ae51: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v14091;

    // 0x18042ae5c: mov qword ptr [r9 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t541;
    *(uint8_t*)0x7fff001feebe = t542;
    *(uint8_t*)0x7fff001feebd = t543;
    *(uint8_t*)0x7fff001feebc = t544;
    *(uint8_t*)0x7fff001feebb = t545;
    *(uint8_t*)0x7fff001feeba = t546;
    *(uint8_t*)0x7fff001feeb9 = t547;
    *(uint64_t*)0x7fff001feeb8 = v14104;

    // 0x18042ae64: mov qword ptr [r9 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t548;
    *(uint8_t*)0x7fff001feee6 = t549;
    *(uint8_t*)0x7fff001feee5 = t550;
    *(uint8_t*)0x7fff001feee4 = t551;
    *(uint8_t*)0x7fff001feee3 = t552;
    *(uint8_t*)0x7fff001feee2 = t553;
    *(uint8_t*)0x7fff001feee1 = t554;
    *(uint64_t*)0x7fff001feee0 = v14117;

    // 0x18042ae6b: mov qword ptr [r9 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t555;
    *(uint8_t*)0x7fff001feefe = t556;
    *(uint8_t*)0x7fff001feefd = t557;
    *(uint8_t*)0x7fff001feefc = t558;
    *(uint8_t*)0x7fff001feefb = t559;
    *(uint8_t*)0x7fff001feefa = t560;
    *(uint8_t*)0x7fff001feef9 = t561;
    *(uint64_t*)0x7fff001feef8 = v12959;

    // 0x18042ae79: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v14141;

    // 0x18042ae80: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v13284;

    // 0x18042ae87: mov qword ptr [r9 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t569;
    *(uint8_t*)0x7fff001fef66 = t570;
    *(uint8_t*)0x7fff001fef65 = t571;
    *(uint8_t*)0x7fff001fef64 = t572;
    *(uint8_t*)0x7fff001fef63 = t573;
    *(uint8_t*)0x7fff001fef62 = t574;
    *(uint8_t*)0x7fff001fef61 = t575;
    *(uint64_t*)0x7fff001fef60 = v13356;

    // 0x18042ae92: mov qword ptr [r9 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t576;
    *(uint8_t*)0x7fff001fef7e = t577;
    *(uint8_t*)0x7fff001fef7d = t578;
    *(uint8_t*)0x7fff001fef7c = t579;
    *(uint8_t*)0x7fff001fef7b = t580;
    *(uint8_t*)0x7fff001fef7a = t581;
    *(uint8_t*)0x7fff001fef79 = t582;
    *(uint64_t*)0x7fff001fef78 = v14176;

    // 0x18042ae9d: mov qword ptr [r9 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14189;

    // 0x18042aea4: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13495;

    // 0x18042aeb2: mov qword ptr [r9 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v14213;

    // 0x18042aec0: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t583;
    *(uint8_t*)0x7fff001fefbe = t584;
    *(uint8_t*)0x7fff001fefbd = t585;
    *(uint8_t*)0x7fff001fefbc = t586;
    *(uint8_t*)0x7fff001fefbb = t587;
    *(uint8_t*)0x7fff001fefba = t588;
    *(uint8_t*)0x7fff001fefb9 = t589;
    *(uint64_t*)0x7fff001fefb8 = v14226;

    // 0x18042aec7: mov qword ptr [r9 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13897;

    // 0x18042aed6: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14250;

    // 0x18042aedd: mov qword ptr [r9 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x8e;
    *(uint64_t*)0x7fff001fefe8 = v14052;

    // 0x1803f168c: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14451;

    // 0x1817261af: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14470;

    // 0x1817261c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v14491;

    // 0x181453b9c: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x40;
    *(uint8_t*)0x7fff001fee31 = 0xa2;
    *(uint64_t*)0x7fff001fee30 = v14447;

    // 0x181453baf: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v14552;

    // 0x181453bd2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xae044f4ee7dfdaa7;

    // 0x181453bd5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181453be5: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xae044f4ee7dfdaa8;

    // 0x181453c1d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x658b626684f66872;

    // 0x181453c27: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v14660;

    // 0x181453c41: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14609;

    // 0x181453c52: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x181453c6c: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181453d79: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t590;
    *(uint8_t*)0x7fff001fed66 = t591;
    *(uint8_t*)0x7fff001fed65 = t592;
    *(uint8_t*)0x7fff001fed64 = t593;
    *(uint8_t*)0x7fff001fed63 = t594;
    *(uint8_t*)0x7fff001fed62 = t595;
    *(uint8_t*)0x7fff001fed61 = t596;
    *(uint64_t*)0x7fff001fed60 = v15090;

    // 0x181453dcd: cmp r9, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x181453e07: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v14274;

    // 0x181453e12: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x5d;
    *(uint8_t*)0x7fff001fedce = 0x5d;
    *(uint8_t*)0x7fff001fedcd = 0x50;
    *(uint8_t*)0x7fff001fedcc = 0x77;
    *(uint8_t*)0x7fff001fedcb = 0xe9;
    *(uint8_t*)0x7fff001fedca = 0x66;
    *(uint8_t*)0x7fff001fedc9 = 0x3c;
    *(uint64_t*)0x7fff001fedc8 = v15266;

    // 0x181453e16: mov ecx, dword ptr [r12 + 8]
    *(bytes<0>*)<sym> = t598;

    // 0x181453e1b: mov dword ptr [rbp - 0x34], ecx
    *(uint8_t*)0x7fff001fedff = t538;
    *(uint8_t*)0x7fff001fedfe = t539;
    *(uint8_t*)0x7fff001fedfd = t540;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint32_t*)0x7fff001fedfc = v15279;

    // 0x181453e23: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t600;
    *(uint8_t*)0x7fff001fee26 = t601;
    *(uint8_t*)0x7fff001fee25 = t602;
    *(uint8_t*)0x7fff001fee24 = t603;
    *(uint8_t*)0x7fff001fee23 = t604;
    *(uint8_t*)0x7fff001fee22 = t605;
    *(uint8_t*)0x7fff001fee21 = t606;
    *(uint64_t*)0x7fff001fee20 = v15289;

    // 0x181453e2c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v15302;

    // 0x181453e38: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t607;
    *(uint8_t*)0x7fff001fedb6 = t608;
    *(uint8_t*)0x7fff001fedb5 = t609;
    *(uint8_t*)0x7fff001fedb4 = t610;
    *(uint8_t*)0x7fff001fedb3 = t611;
    *(uint8_t*)0x7fff001fedb2 = t612;
    *(uint8_t*)0x7fff001fedb1 = t613;
    *(uint64_t*)0x7fff001fedb0 = v15315;

    // 0x181453e44: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t614;
    *(uint8_t*)0x7fff001fed9e = t615;
    *(uint8_t*)0x7fff001fed9d = t616;
    *(uint8_t*)0x7fff001fed9c = t617;
    *(uint8_t*)0x7fff001fed9b = t618;
    *(uint8_t*)0x7fff001fed9a = t619;
    *(uint8_t*)0x7fff001fed99 = t620;
    *(uint64_t*)0x7fff001fed98 = v15328;

    // 0x181453e53: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t621;
    *(uint8_t*)0x7fff001fee1e = t622;
    *(uint8_t*)0x7fff001fee1d = t623;
    *(uint8_t*)0x7fff001fee1c = t624;
    *(uint8_t*)0x7fff001fee1b = t625;
    *(uint8_t*)0x7fff001fee1a = t626;
    *(uint8_t*)0x7fff001fee19 = t627;
    *(uint64_t*)0x7fff001fee18 = v15341;

    // 0x181453e5f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v15354;

    // 0x181453e6b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15367;

    // 0x181453e80: and r9d, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x181453e83: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t629;
    *(uint8_t*)0x7fff001fee06 = t630;
    *(uint8_t*)0x7fff001fee05 = t631;
    *(uint8_t*)0x7fff001fee04 = t632;
    *(uint8_t*)0x7fff001fee03 = t633;
    *(uint8_t*)0x7fff001fee02 = t634;
    *(uint8_t*)0x7fff001fee01 = t635;
    *(uint64_t*)0x7fff001fee00 = v15385;

    // 0x181453ef5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0xe6;
    *(uint8_t*)0x7fff001fed7c = 0x18;
    *(uint8_t*)0x7fff001fed7b = 0xa9;
    *(uint8_t*)0x7fff001fed7a = 0x60;
    *(uint8_t*)0x7fff001fed79 = 0x5b;
    *(uint64_t*)0x7fff001fed78 = v15516;

    // 0x181453f13: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x74;
    *(uint8_t*)0x7fff001fed86 = 0x3;
    *(uint8_t*)0x7fff001fed85 = 0x50;
    *(uint8_t*)0x7fff001fed84 = 0xc;
    *(uint8_t*)0x7fff001fed83 = 0x5a;
    *(uint8_t*)0x7fff001fed82 = 0x11;
    *(uint8_t*)0x7fff001fed81 = 0x99;
    *(uint64_t*)0x7fff001fed80 = v15556;

    // 0x181453f26: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15582;

    // 0x181453f51: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v15476;

    // 0x181453f88: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb5;
    *(uint8_t*)0x7fff001fed96 = 0xa7;
    *(uint8_t*)0x7fff001fed95 = 0x45;
    *(uint8_t*)0x7fff001fed94 = 0xda;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0x6b;
    *(uint8_t*)0x7fff001fed91 = 0x70;
    *(uint64_t*)0x7fff001fed90 = v15710;

    // 0x181453fc2: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15774;

    // 0x181453fd0: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x54;
    *(uint8_t*)0x7fff001fed8e = 0xa7;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0xfa;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0x68;
    *(uint64_t*)0x7fff001fed88 = v15805;

    // 0x1814540a8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xfe;
    *(uint8_t*)0x7fff001fedf6 = 0x26;
    *(uint8_t*)0x7fff001fedf5 = 0xf6;
    *(uint8_t*)0x7fff001fedf4 = 0x6b;
    *(uint8_t*)0x7fff001fedf3 = 0xe8;
    *(uint8_t*)0x7fff001fedf2 = 0x7f;
    *(uint8_t*)0x7fff001fedf1 = 0x74;
    *(uint64_t*)0x7fff001fedf0 = v15578;

    // 0x1814540b6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16080;

    // 0x181454102: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xab386bdf03e523da;

    // 0x181454164: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16234;

    // 0x18145417b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t636;
    *(uint8_t*)0x7fff001fedc6 = t637;
    *(uint8_t*)0x7fff001fedc5 = t638;
    *(uint8_t*)0x7fff001fedc4 = t639;
    *(uint8_t*)0x7fff001fedc3 = t640;
    *(uint8_t*)0x7fff001fedc2 = t641;
    *(uint8_t*)0x7fff001fedc1 = t642;
    *(uint64_t*)0x7fff001fedc0 = v16342;

    // 0x181454192: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16375;

    // 0x1814541a1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v16404;

    // 0x1814541c3: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16442;

    // 0x181454209: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xf81ff000;

    // 0x18145421c: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x181454241: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xf80fffe1;

    // 0x18145424a: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7f0001f;

    // 0x18145425b: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7f00020;

    // 0x18145426c: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xfffe0;

    // 0x1814542ef: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t650;
    *(uint8_t*)0x7fff001fee26 = t651;
    *(uint8_t*)0x7fff001fee25 = t652;
    *(uint8_t*)0x7fff001fee24 = t653;
    *(uint8_t*)0x7fff001fee23 = t654;
    *(uint8_t*)0x7fff001fee22 = t655;
    *(uint8_t*)0x7fff001fee21 = t656;
    *(uint64_t*)0x7fff001fee20 = v16886;

    // 0x18145438a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17047;

    // 0x181454397: and ecx, 0x3fff8000
    *(bytes<0>*)<sym> = t657;

    // 0x18145439f: and eax, 0x7fff
    *(bytes<0>*)<sym> = t658;

    // 0x1814543a4: imul r8d, eax, 0x4a06
    *(bytes<0>*)<sym> = t659;

    // 0x1814543ae: shl edx, 0xf
    *(bytes<0>*)<sym> = t660;

    // 0x1814543b1: shr ecx, 0xf
    *(bytes<0>*)<sym> = t661;

    // 0x1814543b4: imul r13d, ecx, 0x7757
    *(bytes<0>*)<sym> = t662;

    // 0x1814543be: shl r11d, 0xf
    *(bytes<0>*)<sym> = t663;

    // 0x1814543c2: imul r10d, eax, 0x7757
    *(bytes<0>*)<sym> = t664;

    // 0x1814543c9: add r11d, r10d
    *(bytes<0>*)<sym> = t665;

    // 0x1814543cf: add r11d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x1814543d4: shl edx, 0xf
    *(bytes<0>*)<sym> = t667;

    // 0x1814543d7: sub edx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1814543d9: imul eax, ecx, 0x4a06
    *(bytes<0>*)<sym> = t669;

    // 0x1814543df: add eax, edx
    *(bytes<0>*)<sym> = t670;

    // 0x1814543e1: shr r13d, 0xf
    *(bytes<0>*)<sym> = t671;

    // 0x1814543e5: add r13d, eax
    *(bytes<0>*)<sym> = t672;

    // 0x1814543e8: shr esi, 0x1e
    *(bytes<0>*)<sym> = t673;

    // 0x1814543eb: imul eax, esi, 0x7757
    *(bytes<0>*)<sym> = t674;

    // 0x1814543f1: shr r8d, 0xf
    *(bytes<0>*)<sym> = t675;

    // 0x1814543f5: add r8d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1814543f8: add r8d, r13d
    *(bytes<0>*)<sym> = t677;

    // 0x181454400: and r9d, eax
    *(bytes<0>*)<sym> = t678;

    // 0x181454403: and eax, r11d
    *(bytes<0>*)<sym> = t679;

    // 0x181454406: and r11d, 0x39863005
    *(bytes<0>*)<sym> = t680;

    // 0x18145440d: add r11d, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x181454413: cmp r10d, r9d
    *(bytes<0>*)<sym> = t682;

    // 0x18145441a: cmp eax, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x18145441d: adc r13d, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x181454423: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t685;

    // 0x181454426: or ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x18145442d: add ecx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x181454432: sub r8d, r11d
    *(bytes<0>*)<sym> = t688;

    // 0x18145443a: and r8d, edx
    *(bytes<0>*)<sym> = t689;

    // 0x18145443d: and ecx, edx
    *(bytes<0>*)<sym> = t690;

    // 0x181454442: and r11d, 3
    *(bytes<0>*)<sym> = t691;

    // 0x181454449: cmp ecx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x181454451: cmp r8d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x18145445c: mov eax, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x18145445f: adc eax, 0
    *(bytes<0>*)<sym> = t695;

    // 0x181454462: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t696;

    // 0x181454467: sub esi, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x18145446a: sub esi, edx
    *(bytes<0>*)<sym> = t698;

    // 0x181454476: test ecx, ecx
    *(bytes<0>*)<sym> = v17425;

    // 0x18145447c: test eax, eax
    *(bytes<0>*)<sym> = v17416;

    // 0x181454487: cmp esi, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x18145448c: add r11d, edx
    *(bytes<0>*)<sym> = t700;

    // 0x1814544aa: movzx ecx, r9b
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x181454526: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v17683;

    // 0x181454529: mov qword ptr [r8 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t710;
    *(uint8_t*)0x7fff001fee7e = t711;
    *(uint8_t*)0x7fff001fee7d = t712;
    *(uint8_t*)0x7fff001fee7c = t713;
    *(uint8_t*)0x7fff001fee7b = t714;
    *(uint8_t*)0x7fff001fee7a = t715;
    *(uint8_t*)0x7fff001fee79 = t716;
    *(uint64_t*)0x7fff001fee78 = v16807;

    // 0x181454531: mov qword ptr [r8 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t717;
    *(uint8_t*)0x7fff001feebe = t718;
    *(uint8_t*)0x7fff001feebd = t719;
    *(uint8_t*)0x7fff001feebc = t720;
    *(uint8_t*)0x7fff001feebb = t721;
    *(uint8_t*)0x7fff001feeba = t722;
    *(uint8_t*)0x7fff001feeb9 = t723;
    *(uint64_t*)0x7fff001feeb8 = v17709;

    // 0x181454535: mov qword ptr [r8 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t724;
    *(uint8_t*)0x7fff001feec6 = t725;
    *(uint8_t*)0x7fff001feec5 = t726;
    *(uint8_t*)0x7fff001feec4 = t727;
    *(uint8_t*)0x7fff001feec3 = t728;
    *(uint8_t*)0x7fff001feec2 = t729;
    *(uint8_t*)0x7fff001feec1 = t730;
    *(uint64_t*)0x7fff001feec0 = v17007;

    // 0x18145453c: mov qword ptr [r8 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v17617;

    // 0x181454568: mov qword ptr [r8 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v17785;

    // 0x1814545a6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0xe8;
    *(uint8_t*)0x7fff001fefdd = 0x82;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x7d;
    *(uint8_t*)0x7fff001fefda = 0x20;
    *(uint8_t*)0x7fff001fefd9 = 0xe1;
    *(uint64_t*)0x7fff001fefd8 = v17842;

    // 0x1814545c2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t738;
    *(uint8_t*)0x7fff001fefe6 = t739;
    *(uint8_t*)0x7fff001fefe5 = t740;
    *(uint8_t*)0x7fff001fefe4 = t741;
    *(uint8_t*)0x7fff001fefe3 = t742;
    *(uint8_t*)0x7fff001fefe2 = t743;
    *(uint8_t*)0x7fff001fefe1 = t744;
    *(uint64_t*)0x7fff001fefe0 = v17871;

    // 0x1803ddb26: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddb2b;

    // 0x1803ddb33: call 0x1802925d0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddb38;

    // 0x1802925dd: movzx edx, dl
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x1802925ee: movq xmm0, r11
    *(bytes<0>*)<sym> = t747;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t748;

    // 0x180292680: punpcklqdq xmm0, xmm0
    *(bytes<0>*)<sym> = t749;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t750;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t751;

    // 0x180292889: test byte ptr [rip + 0x77944], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t190;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff5ef = t752;
    *(uint8_t*)0x7fff001ff5ee = t753;
    *(uint8_t*)0x7fff001ff5ed = t754;
    *(uint8_t*)0x7fff001ff5ec = t755;
    *(uint8_t*)0x7fff001ff5eb = t756;
    *(uint8_t*)0x7fff001ff5ea = t757;
    *(uint8_t*)0x7fff001ff5e9 = t758;
    *(uint8_t*)0x7fff001ff5e8 = t759;
    *(uint8_t*)0x7fff001ff5e7 = t752;
    *(uint8_t*)0x7fff001ff5e6 = t753;
    *(uint8_t*)0x7fff001ff5e5 = t754;
    *(uint8_t*)0x7fff001ff5e4 = t755;
    *(uint8_t*)0x7fff001ff5e3 = t756;
    *(uint8_t*)0x7fff001ff5e2 = t757;
    *(uint8_t*)0x7fff001ff5e1 = t758;
    *(uint128_t*)0x7fff001ff5e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff5ff = t752;
    *(uint8_t*)0x7fff001ff5fe = t753;
    *(uint8_t*)0x7fff001ff5fd = t754;
    *(uint8_t*)0x7fff001ff5fc = t755;
    *(uint8_t*)0x7fff001ff5fb = t756;
    *(uint8_t*)0x7fff001ff5fa = t757;
    *(uint8_t*)0x7fff001ff5f9 = t758;
    *(uint8_t*)0x7fff001ff5f8 = t759;
    *(uint8_t*)0x7fff001ff5f7 = t752;
    *(uint8_t*)0x7fff001ff5f6 = t753;
    *(uint8_t*)0x7fff001ff5f5 = t754;
    *(uint8_t*)0x7fff001ff5f4 = t755;
    *(uint8_t*)0x7fff001ff5f3 = t756;
    *(uint8_t*)0x7fff001ff5f2 = t757;
    *(uint8_t*)0x7fff001ff5f1 = t758;
    *(uint128_t*)0x7fff001ff5f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff60f = t752;
    *(uint8_t*)0x7fff001ff60e = t753;
    *(uint8_t*)0x7fff001ff60d = t754;
    *(uint8_t*)0x7fff001ff60c = t755;
    *(uint8_t*)0x7fff001ff60b = t756;
    *(uint8_t*)0x7fff001ff60a = t757;
    *(uint8_t*)0x7fff001ff609 = t758;
    *(uint8_t*)0x7fff001ff608 = t759;
    *(uint8_t*)0x7fff001ff607 = t752;
    *(uint8_t*)0x7fff001ff606 = t753;
    *(uint8_t*)0x7fff001ff605 = t754;
    *(uint8_t*)0x7fff001ff604 = t755;
    *(uint8_t*)0x7fff001ff603 = t756;
    *(uint8_t*)0x7fff001ff602 = t757;
    *(uint8_t*)0x7fff001ff601 = t758;
    *(uint128_t*)0x7fff001ff600 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff61f = t752;
    *(uint8_t*)0x7fff001ff61e = t753;
    *(uint8_t*)0x7fff001ff61d = t754;
    *(uint8_t*)0x7fff001ff61c = t755;
    *(uint8_t*)0x7fff001ff61b = t756;
    *(uint8_t*)0x7fff001ff61a = t757;
    *(uint8_t*)0x7fff001ff619 = t758;
    *(uint8_t*)0x7fff001ff618 = t759;
    *(uint8_t*)0x7fff001ff617 = t752;
    *(uint8_t*)0x7fff001ff616 = t753;
    *(uint8_t*)0x7fff001ff615 = t754;
    *(uint8_t*)0x7fff001ff614 = t755;
    *(uint8_t*)0x7fff001ff613 = t756;
    *(uint8_t*)0x7fff001ff612 = t757;
    *(uint8_t*)0x7fff001ff611 = t758;
    *(uint128_t*)0x7fff001ff610 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff62f = t752;
    *(uint8_t*)0x7fff001ff62e = t753;
    *(uint8_t*)0x7fff001ff62d = t754;
    *(uint8_t*)0x7fff001ff62c = t755;
    *(uint8_t*)0x7fff001ff62b = t756;
    *(uint8_t*)0x7fff001ff62a = t757;
    *(uint8_t*)0x7fff001ff629 = t758;
    *(uint8_t*)0x7fff001ff628 = t759;
    *(uint8_t*)0x7fff001ff627 = t752;
    *(uint8_t*)0x7fff001ff626 = t753;
    *(uint8_t*)0x7fff001ff625 = t754;
    *(uint8_t*)0x7fff001ff624 = t755;
    *(uint8_t*)0x7fff001ff623 = t756;
    *(uint8_t*)0x7fff001ff622 = t757;
    *(uint8_t*)0x7fff001ff621 = t758;
    *(uint128_t*)0x7fff001ff620 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff63f = t752;
    *(uint8_t*)0x7fff001ff63e = t753;
    *(uint8_t*)0x7fff001ff63d = t754;
    *(uint8_t*)0x7fff001ff63c = t755;
    *(uint8_t*)0x7fff001ff63b = t756;
    *(uint8_t*)0x7fff001ff63a = t757;
    *(uint8_t*)0x7fff001ff639 = t758;
    *(uint8_t*)0x7fff001ff638 = t759;
    *(uint8_t*)0x7fff001ff637 = t752;
    *(uint8_t*)0x7fff001ff636 = t753;
    *(uint8_t*)0x7fff001ff635 = t754;
    *(uint8_t*)0x7fff001ff634 = t755;
    *(uint8_t*)0x7fff001ff633 = t756;
    *(uint8_t*)0x7fff001ff632 = t757;
    *(uint8_t*)0x7fff001ff631 = t758;
    *(uint128_t*)0x7fff001ff630 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff64f = t752;
    *(uint8_t*)0x7fff001ff64e = t753;
    *(uint8_t*)0x7fff001ff64d = t754;
    *(uint8_t*)0x7fff001ff64c = t755;
    *(uint8_t*)0x7fff001ff64b = t756;
    *(uint8_t*)0x7fff001ff64a = t757;
    *(uint8_t*)0x7fff001ff649 = t758;
    *(uint8_t*)0x7fff001ff648 = t759;
    *(uint8_t*)0x7fff001ff647 = t752;
    *(uint8_t*)0x7fff001ff646 = t753;
    *(uint8_t*)0x7fff001ff645 = t754;
    *(uint8_t*)0x7fff001ff644 = t755;
    *(uint8_t*)0x7fff001ff643 = t756;
    *(uint8_t*)0x7fff001ff642 = t757;
    *(uint8_t*)0x7fff001ff641 = t758;
    *(uint128_t*)0x7fff001ff640 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff65f = t752;
    *(uint8_t*)0x7fff001ff65e = t753;
    *(uint8_t*)0x7fff001ff65d = t754;
    *(uint8_t*)0x7fff001ff65c = t755;
    *(uint8_t*)0x7fff001ff65b = t756;
    *(uint8_t*)0x7fff001ff65a = t757;
    *(uint8_t*)0x7fff001ff659 = t758;
    *(uint8_t*)0x7fff001ff658 = t759;
    *(uint8_t*)0x7fff001ff657 = t752;
    *(uint8_t*)0x7fff001ff656 = t753;
    *(uint8_t*)0x7fff001ff655 = t754;
    *(uint8_t*)0x7fff001ff654 = t755;
    *(uint8_t*)0x7fff001ff653 = t756;
    *(uint8_t*)0x7fff001ff652 = t757;
    *(uint8_t*)0x7fff001ff651 = t758;
    *(uint128_t*)0x7fff001ff650 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t192;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff66f = t752;
    *(uint8_t*)0x7fff001ff66e = t753;
    *(uint8_t*)0x7fff001ff66d = t754;
    *(uint8_t*)0x7fff001ff66c = t755;
    *(uint8_t*)0x7fff001ff66b = t756;
    *(uint8_t*)0x7fff001ff66a = t757;
    *(uint8_t*)0x7fff001ff669 = t758;
    *(uint8_t*)0x7fff001ff668 = t759;
    *(uint8_t*)0x7fff001ff667 = t752;
    *(uint8_t*)0x7fff001ff666 = t753;
    *(uint8_t*)0x7fff001ff665 = t754;
    *(uint8_t*)0x7fff001ff664 = t755;
    *(uint8_t*)0x7fff001ff663 = t756;
    *(uint8_t*)0x7fff001ff662 = t757;
    *(uint8_t*)0x7fff001ff661 = t758;
    *(uint128_t*)0x7fff001ff660 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff67f = t752;
    *(uint8_t*)0x7fff001ff67e = t753;
    *(uint8_t*)0x7fff001ff67d = t754;
    *(uint8_t*)0x7fff001ff67c = t755;
    *(uint8_t*)0x7fff001ff67b = t756;
    *(uint8_t*)0x7fff001ff67a = t757;
    *(uint8_t*)0x7fff001ff679 = t758;
    *(uint8_t*)0x7fff001ff678 = t759;
    *(uint8_t*)0x7fff001ff677 = t752;
    *(uint8_t*)0x7fff001ff676 = t753;
    *(uint8_t*)0x7fff001ff675 = t754;
    *(uint8_t*)0x7fff001ff674 = t755;
    *(uint8_t*)0x7fff001ff673 = t756;
    *(uint8_t*)0x7fff001ff672 = t757;
    *(uint8_t*)0x7fff001ff671 = t758;
    *(uint128_t*)0x7fff001ff670 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff68f = t752;
    *(uint8_t*)0x7fff001ff68e = t753;
    *(uint8_t*)0x7fff001ff68d = t754;
    *(uint8_t*)0x7fff001ff68c = t755;
    *(uint8_t*)0x7fff001ff68b = t756;
    *(uint8_t*)0x7fff001ff68a = t757;
    *(uint8_t*)0x7fff001ff689 = t758;
    *(uint8_t*)0x7fff001ff688 = t759;
    *(uint8_t*)0x7fff001ff687 = t752;
    *(uint8_t*)0x7fff001ff686 = t753;
    *(uint8_t*)0x7fff001ff685 = t754;
    *(uint8_t*)0x7fff001ff684 = t755;
    *(uint8_t*)0x7fff001ff683 = t756;
    *(uint8_t*)0x7fff001ff682 = t757;
    *(uint8_t*)0x7fff001ff681 = t758;
    *(uint128_t*)0x7fff001ff680 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff69f = t752;
    *(uint8_t*)0x7fff001ff69e = t753;
    *(uint8_t*)0x7fff001ff69d = t754;
    *(uint8_t*)0x7fff001ff69c = t755;
    *(uint8_t*)0x7fff001ff69b = t756;
    *(uint8_t*)0x7fff001ff69a = t757;
    *(uint8_t*)0x7fff001ff699 = t758;
    *(uint8_t*)0x7fff001ff698 = t759;
    *(uint8_t*)0x7fff001ff697 = t752;
    *(uint8_t*)0x7fff001ff696 = t753;
    *(uint8_t*)0x7fff001ff695 = t754;
    *(uint8_t*)0x7fff001ff694 = t755;
    *(uint8_t*)0x7fff001ff693 = t756;
    *(uint8_t*)0x7fff001ff692 = t757;
    *(uint8_t*)0x7fff001ff691 = t758;
    *(uint128_t*)0x7fff001ff690 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff6af = t752;
    *(uint8_t*)0x7fff001ff6ae = t753;
    *(uint8_t*)0x7fff001ff6ad = t754;
    *(uint8_t*)0x7fff001ff6ac = t755;
    *(uint8_t*)0x7fff001ff6ab = t756;
    *(uint8_t*)0x7fff001ff6aa = t757;
    *(uint8_t*)0x7fff001ff6a9 = t758;
    *(uint8_t*)0x7fff001ff6a8 = t759;
    *(uint8_t*)0x7fff001ff6a7 = t752;
    *(uint8_t*)0x7fff001ff6a6 = t753;
    *(uint8_t*)0x7fff001ff6a5 = t754;
    *(uint8_t*)0x7fff001ff6a4 = t755;
    *(uint8_t*)0x7fff001ff6a3 = t756;
    *(uint8_t*)0x7fff001ff6a2 = t757;
    *(uint8_t*)0x7fff001ff6a1 = t758;
    *(uint128_t*)0x7fff001ff6a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff6bf = t752;
    *(uint8_t*)0x7fff001ff6be = t753;
    *(uint8_t*)0x7fff001ff6bd = t754;
    *(uint8_t*)0x7fff001ff6bc = t755;
    *(uint8_t*)0x7fff001ff6bb = t756;
    *(uint8_t*)0x7fff001ff6ba = t757;
    *(uint8_t*)0x7fff001ff6b9 = t758;
    *(uint8_t*)0x7fff001ff6b8 = t759;
    *(uint8_t*)0x7fff001ff6b7 = t752;
    *(uint8_t*)0x7fff001ff6b6 = t753;
    *(uint8_t*)0x7fff001ff6b5 = t754;
    *(uint8_t*)0x7fff001ff6b4 = t755;
    *(uint8_t*)0x7fff001ff6b3 = t756;
    *(uint8_t*)0x7fff001ff6b2 = t757;
    *(uint8_t*)0x7fff001ff6b1 = t758;
    *(uint128_t*)0x7fff001ff6b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff6cf = t752;
    *(uint8_t*)0x7fff001ff6ce = t753;
    *(uint8_t*)0x7fff001ff6cd = t754;
    *(uint8_t*)0x7fff001ff6cc = t755;
    *(uint8_t*)0x7fff001ff6cb = t756;
    *(uint8_t*)0x7fff001ff6ca = t757;
    *(uint8_t*)0x7fff001ff6c9 = t758;
    *(uint8_t*)0x7fff001ff6c8 = t759;
    *(uint8_t*)0x7fff001ff6c7 = t752;
    *(uint8_t*)0x7fff001ff6c6 = t753;
    *(uint8_t*)0x7fff001ff6c5 = t754;
    *(uint8_t*)0x7fff001ff6c4 = t755;
    *(uint8_t*)0x7fff001ff6c3 = t756;
    *(uint8_t*)0x7fff001ff6c2 = t757;
    *(uint8_t*)0x7fff001ff6c1 = t758;
    *(uint128_t*)0x7fff001ff6c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff6df = t752;
    *(uint8_t*)0x7fff001ff6de = t753;
    *(uint8_t*)0x7fff001ff6dd = t754;
    *(uint8_t*)0x7fff001ff6dc = t755;
    *(uint8_t*)0x7fff001ff6db = t756;
    *(uint8_t*)0x7fff001ff6da = t757;
    *(uint8_t*)0x7fff001ff6d9 = t758;
    *(uint8_t*)0x7fff001ff6d8 = t759;
    *(uint8_t*)0x7fff001ff6d7 = t752;
    *(uint8_t*)0x7fff001ff6d6 = t753;
    *(uint8_t*)0x7fff001ff6d5 = t754;
    *(uint8_t*)0x7fff001ff6d4 = t755;
    *(uint8_t*)0x7fff001ff6d3 = t756;
    *(uint8_t*)0x7fff001ff6d2 = t757;
    *(uint8_t*)0x7fff001ff6d1 = t758;
    *(uint128_t*)0x7fff001ff6d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t194;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff6ef = t752;
    *(uint8_t*)0x7fff001ff6ee = t753;
    *(uint8_t*)0x7fff001ff6ed = t754;
    *(uint8_t*)0x7fff001ff6ec = t755;
    *(uint8_t*)0x7fff001ff6eb = t756;
    *(uint8_t*)0x7fff001ff6ea = t757;
    *(uint8_t*)0x7fff001ff6e9 = t758;
    *(uint8_t*)0x7fff001ff6e8 = t759;
    *(uint8_t*)0x7fff001ff6e7 = t752;
    *(uint8_t*)0x7fff001ff6e6 = t753;
    *(uint8_t*)0x7fff001ff6e5 = t754;
    *(uint8_t*)0x7fff001ff6e4 = t755;
    *(uint8_t*)0x7fff001ff6e3 = t756;
    *(uint8_t*)0x7fff001ff6e2 = t757;
    *(uint8_t*)0x7fff001ff6e1 = t758;
    *(uint128_t*)0x7fff001ff6e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff6ff = t752;
    *(uint8_t*)0x7fff001ff6fe = t753;
    *(uint8_t*)0x7fff001ff6fd = t754;
    *(uint8_t*)0x7fff001ff6fc = t755;
    *(uint8_t*)0x7fff001ff6fb = t756;
    *(uint8_t*)0x7fff001ff6fa = t757;
    *(uint8_t*)0x7fff001ff6f9 = t758;
    *(uint8_t*)0x7fff001ff6f8 = t759;
    *(uint8_t*)0x7fff001ff6f7 = t752;
    *(uint8_t*)0x7fff001ff6f6 = t753;
    *(uint8_t*)0x7fff001ff6f5 = t754;
    *(uint8_t*)0x7fff001ff6f4 = t755;
    *(uint8_t*)0x7fff001ff6f3 = t756;
    *(uint8_t*)0x7fff001ff6f2 = t757;
    *(uint8_t*)0x7fff001ff6f1 = t758;
    *(uint128_t*)0x7fff001ff6f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff70f = t752;
    *(uint8_t*)0x7fff001ff70e = t753;
    *(uint8_t*)0x7fff001ff70d = t754;
    *(uint8_t*)0x7fff001ff70c = t755;
    *(uint8_t*)0x7fff001ff70b = t756;
    *(uint8_t*)0x7fff001ff70a = t757;
    *(uint8_t*)0x7fff001ff709 = t758;
    *(uint8_t*)0x7fff001ff708 = t759;
    *(uint8_t*)0x7fff001ff707 = t752;
    *(uint8_t*)0x7fff001ff706 = t753;
    *(uint8_t*)0x7fff001ff705 = t754;
    *(uint8_t*)0x7fff001ff704 = t755;
    *(uint8_t*)0x7fff001ff703 = t756;
    *(uint8_t*)0x7fff001ff702 = t757;
    *(uint8_t*)0x7fff001ff701 = t758;
    *(uint128_t*)0x7fff001ff700 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff71f = t752;
    *(uint8_t*)0x7fff001ff71e = t753;
    *(uint8_t*)0x7fff001ff71d = t754;
    *(uint8_t*)0x7fff001ff71c = t755;
    *(uint8_t*)0x7fff001ff71b = t756;
    *(uint8_t*)0x7fff001ff71a = t757;
    *(uint8_t*)0x7fff001ff719 = t758;
    *(uint8_t*)0x7fff001ff718 = t759;
    *(uint8_t*)0x7fff001ff717 = t752;
    *(uint8_t*)0x7fff001ff716 = t753;
    *(uint8_t*)0x7fff001ff715 = t754;
    *(uint8_t*)0x7fff001ff714 = t755;
    *(uint8_t*)0x7fff001ff713 = t756;
    *(uint8_t*)0x7fff001ff712 = t757;
    *(uint8_t*)0x7fff001ff711 = t758;
    *(uint128_t*)0x7fff001ff710 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff72f = t752;
    *(uint8_t*)0x7fff001ff72e = t753;
    *(uint8_t*)0x7fff001ff72d = t754;
    *(uint8_t*)0x7fff001ff72c = t755;
    *(uint8_t*)0x7fff001ff72b = t756;
    *(uint8_t*)0x7fff001ff72a = t757;
    *(uint8_t*)0x7fff001ff729 = t758;
    *(uint8_t*)0x7fff001ff728 = t759;
    *(uint8_t*)0x7fff001ff727 = t752;
    *(uint8_t*)0x7fff001ff726 = t753;
    *(uint8_t*)0x7fff001ff725 = t754;
    *(uint8_t*)0x7fff001ff724 = t755;
    *(uint8_t*)0x7fff001ff723 = t756;
    *(uint8_t*)0x7fff001ff722 = t757;
    *(uint8_t*)0x7fff001ff721 = t758;
    *(uint128_t*)0x7fff001ff720 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff73f = t752;
    *(uint8_t*)0x7fff001ff73e = t753;
    *(uint8_t*)0x7fff001ff73d = t754;
    *(uint8_t*)0x7fff001ff73c = t755;
    *(uint8_t*)0x7fff001ff73b = t756;
    *(uint8_t*)0x7fff001ff73a = t757;
    *(uint8_t*)0x7fff001ff739 = t758;
    *(uint8_t*)0x7fff001ff738 = t759;
    *(uint8_t*)0x7fff001ff737 = t752;
    *(uint8_t*)0x7fff001ff736 = t753;
    *(uint8_t*)0x7fff001ff735 = t754;
    *(uint8_t*)0x7fff001ff734 = t755;
    *(uint8_t*)0x7fff001ff733 = t756;
    *(uint8_t*)0x7fff001ff732 = t757;
    *(uint8_t*)0x7fff001ff731 = t758;
    *(uint128_t*)0x7fff001ff730 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff74f = t752;
    *(uint8_t*)0x7fff001ff74e = t753;
    *(uint8_t*)0x7fff001ff74d = t754;
    *(uint8_t*)0x7fff001ff74c = t755;
    *(uint8_t*)0x7fff001ff74b = t756;
    *(uint8_t*)0x7fff001ff74a = t757;
    *(uint8_t*)0x7fff001ff749 = t758;
    *(uint8_t*)0x7fff001ff748 = t759;
    *(uint8_t*)0x7fff001ff747 = t752;
    *(uint8_t*)0x7fff001ff746 = t753;
    *(uint8_t*)0x7fff001ff745 = t754;
    *(uint8_t*)0x7fff001ff744 = t755;
    *(uint8_t*)0x7fff001ff743 = t756;
    *(uint8_t*)0x7fff001ff742 = t757;
    *(uint8_t*)0x7fff001ff741 = t758;
    *(uint128_t*)0x7fff001ff740 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff75f = t752;
    *(uint8_t*)0x7fff001ff75e = t753;
    *(uint8_t*)0x7fff001ff75d = t754;
    *(uint8_t*)0x7fff001ff75c = t755;
    *(uint8_t*)0x7fff001ff75b = t756;
    *(uint8_t*)0x7fff001ff75a = t757;
    *(uint8_t*)0x7fff001ff759 = t758;
    *(uint8_t*)0x7fff001ff758 = t759;
    *(uint8_t*)0x7fff001ff757 = t752;
    *(uint8_t*)0x7fff001ff756 = t753;
    *(uint8_t*)0x7fff001ff755 = t754;
    *(uint8_t*)0x7fff001ff754 = t755;
    *(uint8_t*)0x7fff001ff753 = t756;
    *(uint8_t*)0x7fff001ff752 = t757;
    *(uint8_t*)0x7fff001ff751 = t758;
    *(uint128_t*)0x7fff001ff750 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t196;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff76f = t752;
    *(uint8_t*)0x7fff001ff76e = t753;
    *(uint8_t*)0x7fff001ff76d = t754;
    *(uint8_t*)0x7fff001ff76c = t755;
    *(uint8_t*)0x7fff001ff76b = t756;
    *(uint8_t*)0x7fff001ff76a = t757;
    *(uint8_t*)0x7fff001ff769 = t758;
    *(uint8_t*)0x7fff001ff768 = t759;
    *(uint8_t*)0x7fff001ff767 = t752;
    *(uint8_t*)0x7fff001ff766 = t753;
    *(uint8_t*)0x7fff001ff765 = t754;
    *(uint8_t*)0x7fff001ff764 = t755;
    *(uint8_t*)0x7fff001ff763 = t756;
    *(uint8_t*)0x7fff001ff762 = t757;
    *(uint8_t*)0x7fff001ff761 = t758;
    *(uint128_t*)0x7fff001ff760 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff77f = t752;
    *(uint8_t*)0x7fff001ff77e = t753;
    *(uint8_t*)0x7fff001ff77d = t754;
    *(uint8_t*)0x7fff001ff77c = t755;
    *(uint8_t*)0x7fff001ff77b = t756;
    *(uint8_t*)0x7fff001ff77a = t757;
    *(uint8_t*)0x7fff001ff779 = t758;
    *(uint8_t*)0x7fff001ff778 = t759;
    *(uint8_t*)0x7fff001ff777 = t752;
    *(uint8_t*)0x7fff001ff776 = t753;
    *(uint8_t*)0x7fff001ff775 = t754;
    *(uint8_t*)0x7fff001ff774 = t755;
    *(uint8_t*)0x7fff001ff773 = t756;
    *(uint8_t*)0x7fff001ff772 = t757;
    *(uint8_t*)0x7fff001ff771 = t758;
    *(uint128_t*)0x7fff001ff770 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff78f = t752;
    *(uint8_t*)0x7fff001ff78e = t753;
    *(uint8_t*)0x7fff001ff78d = t754;
    *(uint8_t*)0x7fff001ff78c = t755;
    *(uint8_t*)0x7fff001ff78b = t756;
    *(uint8_t*)0x7fff001ff78a = t757;
    *(uint8_t*)0x7fff001ff789 = t758;
    *(uint8_t*)0x7fff001ff788 = t759;
    *(uint8_t*)0x7fff001ff787 = t752;
    *(uint8_t*)0x7fff001ff786 = t753;
    *(uint8_t*)0x7fff001ff785 = t754;
    *(uint8_t*)0x7fff001ff784 = t755;
    *(uint8_t*)0x7fff001ff783 = t756;
    *(uint8_t*)0x7fff001ff782 = t757;
    *(uint8_t*)0x7fff001ff781 = t758;
    *(uint128_t*)0x7fff001ff780 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff79f = t752;
    *(uint8_t*)0x7fff001ff79e = t753;
    *(uint8_t*)0x7fff001ff79d = t754;
    *(uint8_t*)0x7fff001ff79c = t755;
    *(uint8_t*)0x7fff001ff79b = t756;
    *(uint8_t*)0x7fff001ff79a = t757;
    *(uint8_t*)0x7fff001ff799 = t758;
    *(uint8_t*)0x7fff001ff798 = t759;
    *(uint8_t*)0x7fff001ff797 = t752;
    *(uint8_t*)0x7fff001ff796 = t753;
    *(uint8_t*)0x7fff001ff795 = t754;
    *(uint8_t*)0x7fff001ff794 = t755;
    *(uint8_t*)0x7fff001ff793 = t756;
    *(uint8_t*)0x7fff001ff792 = t757;
    *(uint8_t*)0x7fff001ff791 = t758;
    *(uint128_t*)0x7fff001ff790 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff7af = t752;
    *(uint8_t*)0x7fff001ff7ae = t753;
    *(uint8_t*)0x7fff001ff7ad = t754;
    *(uint8_t*)0x7fff001ff7ac = t755;
    *(uint8_t*)0x7fff001ff7ab = t756;
    *(uint8_t*)0x7fff001ff7aa = t757;
    *(uint8_t*)0x7fff001ff7a9 = t758;
    *(uint8_t*)0x7fff001ff7a8 = t759;
    *(uint8_t*)0x7fff001ff7a7 = t752;
    *(uint8_t*)0x7fff001ff7a6 = t753;
    *(uint8_t*)0x7fff001ff7a5 = t754;
    *(uint8_t*)0x7fff001ff7a4 = t755;
    *(uint8_t*)0x7fff001ff7a3 = t756;
    *(uint8_t*)0x7fff001ff7a2 = t757;
    *(uint8_t*)0x7fff001ff7a1 = t758;
    *(uint128_t*)0x7fff001ff7a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff7bf = t752;
    *(uint8_t*)0x7fff001ff7be = t753;
    *(uint8_t*)0x7fff001ff7bd = t754;
    *(uint8_t*)0x7fff001ff7bc = t755;
    *(uint8_t*)0x7fff001ff7bb = t756;
    *(uint8_t*)0x7fff001ff7ba = t757;
    *(uint8_t*)0x7fff001ff7b9 = t758;
    *(uint8_t*)0x7fff001ff7b8 = t759;
    *(uint8_t*)0x7fff001ff7b7 = t752;
    *(uint8_t*)0x7fff001ff7b6 = t753;
    *(uint8_t*)0x7fff001ff7b5 = t754;
    *(uint8_t*)0x7fff001ff7b4 = t755;
    *(uint8_t*)0x7fff001ff7b3 = t756;
    *(uint8_t*)0x7fff001ff7b2 = t757;
    *(uint8_t*)0x7fff001ff7b1 = t758;
    *(uint128_t*)0x7fff001ff7b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff7cf = t752;
    *(uint8_t*)0x7fff001ff7ce = t753;
    *(uint8_t*)0x7fff001ff7cd = t754;
    *(uint8_t*)0x7fff001ff7cc = t755;
    *(uint8_t*)0x7fff001ff7cb = t756;
    *(uint8_t*)0x7fff001ff7ca = t757;
    *(uint8_t*)0x7fff001ff7c9 = t758;
    *(uint8_t*)0x7fff001ff7c8 = t759;
    *(uint8_t*)0x7fff001ff7c7 = t752;
    *(uint8_t*)0x7fff001ff7c6 = t753;
    *(uint8_t*)0x7fff001ff7c5 = t754;
    *(uint8_t*)0x7fff001ff7c4 = t755;
    *(uint8_t*)0x7fff001ff7c3 = t756;
    *(uint8_t*)0x7fff001ff7c2 = t757;
    *(uint8_t*)0x7fff001ff7c1 = t758;
    *(uint128_t*)0x7fff001ff7c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff7df = t752;
    *(uint8_t*)0x7fff001ff7de = t753;
    *(uint8_t*)0x7fff001ff7dd = t754;
    *(uint8_t*)0x7fff001ff7dc = t755;
    *(uint8_t*)0x7fff001ff7db = t756;
    *(uint8_t*)0x7fff001ff7da = t757;
    *(uint8_t*)0x7fff001ff7d9 = t758;
    *(uint8_t*)0x7fff001ff7d8 = t759;
    *(uint8_t*)0x7fff001ff7d7 = t752;
    *(uint8_t*)0x7fff001ff7d6 = t753;
    *(uint8_t*)0x7fff001ff7d5 = t754;
    *(uint8_t*)0x7fff001ff7d4 = t755;
    *(uint8_t*)0x7fff001ff7d3 = t756;
    *(uint8_t*)0x7fff001ff7d2 = t757;
    *(uint8_t*)0x7fff001ff7d1 = t758;
    *(uint128_t*)0x7fff001ff7d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t198;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff7ef = t752;
    *(uint8_t*)0x7fff001ff7ee = t753;
    *(uint8_t*)0x7fff001ff7ed = t754;
    *(uint8_t*)0x7fff001ff7ec = t755;
    *(uint8_t*)0x7fff001ff7eb = t756;
    *(uint8_t*)0x7fff001ff7ea = t757;
    *(uint8_t*)0x7fff001ff7e9 = t758;
    *(uint8_t*)0x7fff001ff7e8 = t759;
    *(uint8_t*)0x7fff001ff7e7 = t752;
    *(uint8_t*)0x7fff001ff7e6 = t753;
    *(uint8_t*)0x7fff001ff7e5 = t754;
    *(uint8_t*)0x7fff001ff7e4 = t755;
    *(uint8_t*)0x7fff001ff7e3 = t756;
    *(uint8_t*)0x7fff001ff7e2 = t757;
    *(uint8_t*)0x7fff001ff7e1 = t758;
    *(uint128_t*)0x7fff001ff7e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff7ff = t752;
    *(uint8_t*)0x7fff001ff7fe = t753;
    *(uint8_t*)0x7fff001ff7fd = t754;
    *(uint8_t*)0x7fff001ff7fc = t755;
    *(uint8_t*)0x7fff001ff7fb = t756;
    *(uint8_t*)0x7fff001ff7fa = t757;
    *(uint8_t*)0x7fff001ff7f9 = t758;
    *(uint8_t*)0x7fff001ff7f8 = t759;
    *(uint8_t*)0x7fff001ff7f7 = t752;
    *(uint8_t*)0x7fff001ff7f6 = t753;
    *(uint8_t*)0x7fff001ff7f5 = t754;
    *(uint8_t*)0x7fff001ff7f4 = t755;
    *(uint8_t*)0x7fff001ff7f3 = t756;
    *(uint8_t*)0x7fff001ff7f2 = t757;
    *(uint8_t*)0x7fff001ff7f1 = t758;
    *(uint128_t*)0x7fff001ff7f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff80f = t752;
    *(uint8_t*)0x7fff001ff80e = t753;
    *(uint8_t*)0x7fff001ff80d = t754;
    *(uint8_t*)0x7fff001ff80c = t755;
    *(uint8_t*)0x7fff001ff80b = t756;
    *(uint8_t*)0x7fff001ff80a = t757;
    *(uint8_t*)0x7fff001ff809 = t758;
    *(uint8_t*)0x7fff001ff808 = t759;
    *(uint8_t*)0x7fff001ff807 = t752;
    *(uint8_t*)0x7fff001ff806 = t753;
    *(uint8_t*)0x7fff001ff805 = t754;
    *(uint8_t*)0x7fff001ff804 = t755;
    *(uint8_t*)0x7fff001ff803 = t756;
    *(uint8_t*)0x7fff001ff802 = t757;
    *(uint8_t*)0x7fff001ff801 = t758;
    *(uint128_t*)0x7fff001ff800 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff81f = t752;
    *(uint8_t*)0x7fff001ff81e = t753;
    *(uint8_t*)0x7fff001ff81d = t754;
    *(uint8_t*)0x7fff001ff81c = t755;
    *(uint8_t*)0x7fff001ff81b = t756;
    *(uint8_t*)0x7fff001ff81a = t757;
    *(uint8_t*)0x7fff001ff819 = t758;
    *(uint8_t*)0x7fff001ff818 = t759;
    *(uint8_t*)0x7fff001ff817 = t752;
    *(uint8_t*)0x7fff001ff816 = t753;
    *(uint8_t*)0x7fff001ff815 = t754;
    *(uint8_t*)0x7fff001ff814 = t755;
    *(uint8_t*)0x7fff001ff813 = t756;
    *(uint8_t*)0x7fff001ff812 = t757;
    *(uint8_t*)0x7fff001ff811 = t758;
    *(uint128_t*)0x7fff001ff810 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff82f = t752;
    *(uint8_t*)0x7fff001ff82e = t753;
    *(uint8_t*)0x7fff001ff82d = t754;
    *(uint8_t*)0x7fff001ff82c = t755;
    *(uint8_t*)0x7fff001ff82b = t756;
    *(uint8_t*)0x7fff001ff82a = t757;
    *(uint8_t*)0x7fff001ff829 = t758;
    *(uint8_t*)0x7fff001ff828 = t759;
    *(uint8_t*)0x7fff001ff827 = t752;
    *(uint8_t*)0x7fff001ff826 = t753;
    *(uint8_t*)0x7fff001ff825 = t754;
    *(uint8_t*)0x7fff001ff824 = t755;
    *(uint8_t*)0x7fff001ff823 = t756;
    *(uint8_t*)0x7fff001ff822 = t757;
    *(uint8_t*)0x7fff001ff821 = t758;
    *(uint128_t*)0x7fff001ff820 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff83f = t752;
    *(uint8_t*)0x7fff001ff83e = t753;
    *(uint8_t*)0x7fff001ff83d = t754;
    *(uint8_t*)0x7fff001ff83c = t755;
    *(uint8_t*)0x7fff001ff83b = t756;
    *(uint8_t*)0x7fff001ff83a = t757;
    *(uint8_t*)0x7fff001ff839 = t758;
    *(uint8_t*)0x7fff001ff838 = t759;
    *(uint8_t*)0x7fff001ff837 = t752;
    *(uint8_t*)0x7fff001ff836 = t753;
    *(uint8_t*)0x7fff001ff835 = t754;
    *(uint8_t*)0x7fff001ff834 = t755;
    *(uint8_t*)0x7fff001ff833 = t756;
    *(uint8_t*)0x7fff001ff832 = t757;
    *(uint8_t*)0x7fff001ff831 = t758;
    *(uint128_t*)0x7fff001ff830 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff84f = t752;
    *(uint8_t*)0x7fff001ff84e = t753;
    *(uint8_t*)0x7fff001ff84d = t754;
    *(uint8_t*)0x7fff001ff84c = t755;
    *(uint8_t*)0x7fff001ff84b = t756;
    *(uint8_t*)0x7fff001ff84a = t757;
    *(uint8_t*)0x7fff001ff849 = t758;
    *(uint8_t*)0x7fff001ff848 = t759;
    *(uint8_t*)0x7fff001ff847 = t752;
    *(uint8_t*)0x7fff001ff846 = t753;
    *(uint8_t*)0x7fff001ff845 = t754;
    *(uint8_t*)0x7fff001ff844 = t755;
    *(uint8_t*)0x7fff001ff843 = t756;
    *(uint8_t*)0x7fff001ff842 = t757;
    *(uint8_t*)0x7fff001ff841 = t758;
    *(uint128_t*)0x7fff001ff840 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff85f = t752;
    *(uint8_t*)0x7fff001ff85e = t753;
    *(uint8_t*)0x7fff001ff85d = t754;
    *(uint8_t*)0x7fff001ff85c = t755;
    *(uint8_t*)0x7fff001ff85b = t756;
    *(uint8_t*)0x7fff001ff85a = t757;
    *(uint8_t*)0x7fff001ff859 = t758;
    *(uint8_t*)0x7fff001ff858 = t759;
    *(uint8_t*)0x7fff001ff857 = t752;
    *(uint8_t*)0x7fff001ff856 = t753;
    *(uint8_t*)0x7fff001ff855 = t754;
    *(uint8_t*)0x7fff001ff854 = t755;
    *(uint8_t*)0x7fff001ff853 = t756;
    *(uint8_t*)0x7fff001ff852 = t757;
    *(uint8_t*)0x7fff001ff851 = t758;
    *(uint128_t*)0x7fff001ff850 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t200;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff86f = t752;
    *(uint8_t*)0x7fff001ff86e = t753;
    *(uint8_t*)0x7fff001ff86d = t754;
    *(uint8_t*)0x7fff001ff86c = t755;
    *(uint8_t*)0x7fff001ff86b = t756;
    *(uint8_t*)0x7fff001ff86a = t757;
    *(uint8_t*)0x7fff001ff869 = t758;
    *(uint8_t*)0x7fff001ff868 = t759;
    *(uint8_t*)0x7fff001ff867 = t752;
    *(uint8_t*)0x7fff001ff866 = t753;
    *(uint8_t*)0x7fff001ff865 = t754;
    *(uint8_t*)0x7fff001ff864 = t755;
    *(uint8_t*)0x7fff001ff863 = t756;
    *(uint8_t*)0x7fff001ff862 = t757;
    *(uint8_t*)0x7fff001ff861 = t758;
    *(uint128_t*)0x7fff001ff860 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff87f = t752;
    *(uint8_t*)0x7fff001ff87e = t753;
    *(uint8_t*)0x7fff001ff87d = t754;
    *(uint8_t*)0x7fff001ff87c = t755;
    *(uint8_t*)0x7fff001ff87b = t756;
    *(uint8_t*)0x7fff001ff87a = t757;
    *(uint8_t*)0x7fff001ff879 = t758;
    *(uint8_t*)0x7fff001ff878 = t759;
    *(uint8_t*)0x7fff001ff877 = t752;
    *(uint8_t*)0x7fff001ff876 = t753;
    *(uint8_t*)0x7fff001ff875 = t754;
    *(uint8_t*)0x7fff001ff874 = t755;
    *(uint8_t*)0x7fff001ff873 = t756;
    *(uint8_t*)0x7fff001ff872 = t757;
    *(uint8_t*)0x7fff001ff871 = t758;
    *(uint128_t*)0x7fff001ff870 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff88f = t752;
    *(uint8_t*)0x7fff001ff88e = t753;
    *(uint8_t*)0x7fff001ff88d = t754;
    *(uint8_t*)0x7fff001ff88c = t755;
    *(uint8_t*)0x7fff001ff88b = t756;
    *(uint8_t*)0x7fff001ff88a = t757;
    *(uint8_t*)0x7fff001ff889 = t758;
    *(uint8_t*)0x7fff001ff888 = t759;
    *(uint8_t*)0x7fff001ff887 = t752;
    *(uint8_t*)0x7fff001ff886 = t753;
    *(uint8_t*)0x7fff001ff885 = t754;
    *(uint8_t*)0x7fff001ff884 = t755;
    *(uint8_t*)0x7fff001ff883 = t756;
    *(uint8_t*)0x7fff001ff882 = t757;
    *(uint8_t*)0x7fff001ff881 = t758;
    *(uint128_t*)0x7fff001ff880 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff89f = t752;
    *(uint8_t*)0x7fff001ff89e = t753;
    *(uint8_t*)0x7fff001ff89d = t754;
    *(uint8_t*)0x7fff001ff89c = t755;
    *(uint8_t*)0x7fff001ff89b = t756;
    *(uint8_t*)0x7fff001ff89a = t757;
    *(uint8_t*)0x7fff001ff899 = t758;
    *(uint8_t*)0x7fff001ff898 = t759;
    *(uint8_t*)0x7fff001ff897 = t752;
    *(uint8_t*)0x7fff001ff896 = t753;
    *(uint8_t*)0x7fff001ff895 = t754;
    *(uint8_t*)0x7fff001ff894 = t755;
    *(uint8_t*)0x7fff001ff893 = t756;
    *(uint8_t*)0x7fff001ff892 = t757;
    *(uint8_t*)0x7fff001ff891 = t758;
    *(uint128_t*)0x7fff001ff890 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff8af = t752;
    *(uint8_t*)0x7fff001ff8ae = t753;
    *(uint8_t*)0x7fff001ff8ad = t754;
    *(uint8_t*)0x7fff001ff8ac = t755;
    *(uint8_t*)0x7fff001ff8ab = t756;
    *(uint8_t*)0x7fff001ff8aa = t757;
    *(uint8_t*)0x7fff001ff8a9 = t758;
    *(uint8_t*)0x7fff001ff8a8 = t759;
    *(uint8_t*)0x7fff001ff8a7 = t752;
    *(uint8_t*)0x7fff001ff8a6 = t753;
    *(uint8_t*)0x7fff001ff8a5 = t754;
    *(uint8_t*)0x7fff001ff8a4 = t755;
    *(uint8_t*)0x7fff001ff8a3 = t756;
    *(uint8_t*)0x7fff001ff8a2 = t757;
    *(uint8_t*)0x7fff001ff8a1 = t758;
    *(uint128_t*)0x7fff001ff8a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff8bf = t752;
    *(uint8_t*)0x7fff001ff8be = t753;
    *(uint8_t*)0x7fff001ff8bd = t754;
    *(uint8_t*)0x7fff001ff8bc = t755;
    *(uint8_t*)0x7fff001ff8bb = t756;
    *(uint8_t*)0x7fff001ff8ba = t757;
    *(uint8_t*)0x7fff001ff8b9 = t758;
    *(uint8_t*)0x7fff001ff8b8 = t759;
    *(uint8_t*)0x7fff001ff8b7 = t752;
    *(uint8_t*)0x7fff001ff8b6 = t753;
    *(uint8_t*)0x7fff001ff8b5 = t754;
    *(uint8_t*)0x7fff001ff8b4 = t755;
    *(uint8_t*)0x7fff001ff8b3 = t756;
    *(uint8_t*)0x7fff001ff8b2 = t757;
    *(uint8_t*)0x7fff001ff8b1 = t758;
    *(uint128_t*)0x7fff001ff8b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff8cf = t752;
    *(uint8_t*)0x7fff001ff8ce = t753;
    *(uint8_t*)0x7fff001ff8cd = t754;
    *(uint8_t*)0x7fff001ff8cc = t755;
    *(uint8_t*)0x7fff001ff8cb = t756;
    *(uint8_t*)0x7fff001ff8ca = t757;
    *(uint8_t*)0x7fff001ff8c9 = t758;
    *(uint8_t*)0x7fff001ff8c8 = t759;
    *(uint8_t*)0x7fff001ff8c7 = t752;
    *(uint8_t*)0x7fff001ff8c6 = t753;
    *(uint8_t*)0x7fff001ff8c5 = t754;
    *(uint8_t*)0x7fff001ff8c4 = t755;
    *(uint8_t*)0x7fff001ff8c3 = t756;
    *(uint8_t*)0x7fff001ff8c2 = t757;
    *(uint8_t*)0x7fff001ff8c1 = t758;
    *(uint128_t*)0x7fff001ff8c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff8df = t752;
    *(uint8_t*)0x7fff001ff8de = t753;
    *(uint8_t*)0x7fff001ff8dd = t754;
    *(uint8_t*)0x7fff001ff8dc = t755;
    *(uint8_t*)0x7fff001ff8db = t756;
    *(uint8_t*)0x7fff001ff8da = t757;
    *(uint8_t*)0x7fff001ff8d9 = t758;
    *(uint8_t*)0x7fff001ff8d8 = t759;
    *(uint8_t*)0x7fff001ff8d7 = t752;
    *(uint8_t*)0x7fff001ff8d6 = t753;
    *(uint8_t*)0x7fff001ff8d5 = t754;
    *(uint8_t*)0x7fff001ff8d4 = t755;
    *(uint8_t*)0x7fff001ff8d3 = t756;
    *(uint8_t*)0x7fff001ff8d2 = t757;
    *(uint8_t*)0x7fff001ff8d1 = t758;
    *(uint128_t*)0x7fff001ff8d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t202;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff8ef = t752;
    *(uint8_t*)0x7fff001ff8ee = t753;
    *(uint8_t*)0x7fff001ff8ed = t754;
    *(uint8_t*)0x7fff001ff8ec = t755;
    *(uint8_t*)0x7fff001ff8eb = t756;
    *(uint8_t*)0x7fff001ff8ea = t757;
    *(uint8_t*)0x7fff001ff8e9 = t758;
    *(uint8_t*)0x7fff001ff8e8 = t759;
    *(uint8_t*)0x7fff001ff8e7 = t752;
    *(uint8_t*)0x7fff001ff8e6 = t753;
    *(uint8_t*)0x7fff001ff8e5 = t754;
    *(uint8_t*)0x7fff001ff8e4 = t755;
    *(uint8_t*)0x7fff001ff8e3 = t756;
    *(uint8_t*)0x7fff001ff8e2 = t757;
    *(uint8_t*)0x7fff001ff8e1 = t758;
    *(uint128_t*)0x7fff001ff8e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff8ff = t752;
    *(uint8_t*)0x7fff001ff8fe = t753;
    *(uint8_t*)0x7fff001ff8fd = t754;
    *(uint8_t*)0x7fff001ff8fc = t755;
    *(uint8_t*)0x7fff001ff8fb = t756;
    *(uint8_t*)0x7fff001ff8fa = t757;
    *(uint8_t*)0x7fff001ff8f9 = t758;
    *(uint8_t*)0x7fff001ff8f8 = t759;
    *(uint8_t*)0x7fff001ff8f7 = t752;
    *(uint8_t*)0x7fff001ff8f6 = t753;
    *(uint8_t*)0x7fff001ff8f5 = t754;
    *(uint8_t*)0x7fff001ff8f4 = t755;
    *(uint8_t*)0x7fff001ff8f3 = t756;
    *(uint8_t*)0x7fff001ff8f2 = t757;
    *(uint8_t*)0x7fff001ff8f1 = t758;
    *(uint128_t*)0x7fff001ff8f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff90f = t752;
    *(uint8_t*)0x7fff001ff90e = t753;
    *(uint8_t*)0x7fff001ff90d = t754;
    *(uint8_t*)0x7fff001ff90c = t755;
    *(uint8_t*)0x7fff001ff90b = t756;
    *(uint8_t*)0x7fff001ff90a = t757;
    *(uint8_t*)0x7fff001ff909 = t758;
    *(uint8_t*)0x7fff001ff908 = t759;
    *(uint8_t*)0x7fff001ff907 = t752;
    *(uint8_t*)0x7fff001ff906 = t753;
    *(uint8_t*)0x7fff001ff905 = t754;
    *(uint8_t*)0x7fff001ff904 = t755;
    *(uint8_t*)0x7fff001ff903 = t756;
    *(uint8_t*)0x7fff001ff902 = t757;
    *(uint8_t*)0x7fff001ff901 = t758;
    *(uint128_t*)0x7fff001ff900 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff91f = t752;
    *(uint8_t*)0x7fff001ff91e = t753;
    *(uint8_t*)0x7fff001ff91d = t754;
    *(uint8_t*)0x7fff001ff91c = t755;
    *(uint8_t*)0x7fff001ff91b = t756;
    *(uint8_t*)0x7fff001ff91a = t757;
    *(uint8_t*)0x7fff001ff919 = t758;
    *(uint8_t*)0x7fff001ff918 = t759;
    *(uint8_t*)0x7fff001ff917 = t752;
    *(uint8_t*)0x7fff001ff916 = t753;
    *(uint8_t*)0x7fff001ff915 = t754;
    *(uint8_t*)0x7fff001ff914 = t755;
    *(uint8_t*)0x7fff001ff913 = t756;
    *(uint8_t*)0x7fff001ff912 = t757;
    *(uint8_t*)0x7fff001ff911 = t758;
    *(uint128_t*)0x7fff001ff910 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff92f = t752;
    *(uint8_t*)0x7fff001ff92e = t753;
    *(uint8_t*)0x7fff001ff92d = t754;
    *(uint8_t*)0x7fff001ff92c = t755;
    *(uint8_t*)0x7fff001ff92b = t756;
    *(uint8_t*)0x7fff001ff92a = t757;
    *(uint8_t*)0x7fff001ff929 = t758;
    *(uint8_t*)0x7fff001ff928 = t759;
    *(uint8_t*)0x7fff001ff927 = t752;
    *(uint8_t*)0x7fff001ff926 = t753;
    *(uint8_t*)0x7fff001ff925 = t754;
    *(uint8_t*)0x7fff001ff924 = t755;
    *(uint8_t*)0x7fff001ff923 = t756;
    *(uint8_t*)0x7fff001ff922 = t757;
    *(uint8_t*)0x7fff001ff921 = t758;
    *(uint128_t*)0x7fff001ff920 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff93f = t752;
    *(uint8_t*)0x7fff001ff93e = t753;
    *(uint8_t*)0x7fff001ff93d = t754;
    *(uint8_t*)0x7fff001ff93c = t755;
    *(uint8_t*)0x7fff001ff93b = t756;
    *(uint8_t*)0x7fff001ff93a = t757;
    *(uint8_t*)0x7fff001ff939 = t758;
    *(uint8_t*)0x7fff001ff938 = t759;
    *(uint8_t*)0x7fff001ff937 = t752;
    *(uint8_t*)0x7fff001ff936 = t753;
    *(uint8_t*)0x7fff001ff935 = t754;
    *(uint8_t*)0x7fff001ff934 = t755;
    *(uint8_t*)0x7fff001ff933 = t756;
    *(uint8_t*)0x7fff001ff932 = t757;
    *(uint8_t*)0x7fff001ff931 = t758;
    *(uint128_t*)0x7fff001ff930 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff94f = t752;
    *(uint8_t*)0x7fff001ff94e = t753;
    *(uint8_t*)0x7fff001ff94d = t754;
    *(uint8_t*)0x7fff001ff94c = t755;
    *(uint8_t*)0x7fff001ff94b = t756;
    *(uint8_t*)0x7fff001ff94a = t757;
    *(uint8_t*)0x7fff001ff949 = t758;
    *(uint8_t*)0x7fff001ff948 = t759;
    *(uint8_t*)0x7fff001ff947 = t752;
    *(uint8_t*)0x7fff001ff946 = t753;
    *(uint8_t*)0x7fff001ff945 = t754;
    *(uint8_t*)0x7fff001ff944 = t755;
    *(uint8_t*)0x7fff001ff943 = t756;
    *(uint8_t*)0x7fff001ff942 = t757;
    *(uint8_t*)0x7fff001ff941 = t758;
    *(uint128_t*)0x7fff001ff940 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff95f = t752;
    *(uint8_t*)0x7fff001ff95e = t753;
    *(uint8_t*)0x7fff001ff95d = t754;
    *(uint8_t*)0x7fff001ff95c = t755;
    *(uint8_t*)0x7fff001ff95b = t756;
    *(uint8_t*)0x7fff001ff95a = t757;
    *(uint8_t*)0x7fff001ff959 = t758;
    *(uint8_t*)0x7fff001ff958 = t759;
    *(uint8_t*)0x7fff001ff957 = t752;
    *(uint8_t*)0x7fff001ff956 = t753;
    *(uint8_t*)0x7fff001ff955 = t754;
    *(uint8_t*)0x7fff001ff954 = t755;
    *(uint8_t*)0x7fff001ff953 = t756;
    *(uint8_t*)0x7fff001ff952 = t757;
    *(uint8_t*)0x7fff001ff951 = t758;
    *(uint128_t*)0x7fff001ff950 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t204;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff96f = t752;
    *(uint8_t*)0x7fff001ff96e = t753;
    *(uint8_t*)0x7fff001ff96d = t754;
    *(uint8_t*)0x7fff001ff96c = t755;
    *(uint8_t*)0x7fff001ff96b = t756;
    *(uint8_t*)0x7fff001ff96a = t757;
    *(uint8_t*)0x7fff001ff969 = t758;
    *(uint8_t*)0x7fff001ff968 = t759;
    *(uint8_t*)0x7fff001ff967 = t752;
    *(uint8_t*)0x7fff001ff966 = t753;
    *(uint8_t*)0x7fff001ff965 = t754;
    *(uint8_t*)0x7fff001ff964 = t755;
    *(uint8_t*)0x7fff001ff963 = t756;
    *(uint8_t*)0x7fff001ff962 = t757;
    *(uint8_t*)0x7fff001ff961 = t758;
    *(uint128_t*)0x7fff001ff960 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff97f = t752;
    *(uint8_t*)0x7fff001ff97e = t753;
    *(uint8_t*)0x7fff001ff97d = t754;
    *(uint8_t*)0x7fff001ff97c = t755;
    *(uint8_t*)0x7fff001ff97b = t756;
    *(uint8_t*)0x7fff001ff97a = t757;
    *(uint8_t*)0x7fff001ff979 = t758;
    *(uint8_t*)0x7fff001ff978 = t759;
    *(uint8_t*)0x7fff001ff977 = t752;
    *(uint8_t*)0x7fff001ff976 = t753;
    *(uint8_t*)0x7fff001ff975 = t754;
    *(uint8_t*)0x7fff001ff974 = t755;
    *(uint8_t*)0x7fff001ff973 = t756;
    *(uint8_t*)0x7fff001ff972 = t757;
    *(uint8_t*)0x7fff001ff971 = t758;
    *(uint128_t*)0x7fff001ff970 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff98f = t752;
    *(uint8_t*)0x7fff001ff98e = t753;
    *(uint8_t*)0x7fff001ff98d = t754;
    *(uint8_t*)0x7fff001ff98c = t755;
    *(uint8_t*)0x7fff001ff98b = t756;
    *(uint8_t*)0x7fff001ff98a = t757;
    *(uint8_t*)0x7fff001ff989 = t758;
    *(uint8_t*)0x7fff001ff988 = t759;
    *(uint8_t*)0x7fff001ff987 = t752;
    *(uint8_t*)0x7fff001ff986 = t753;
    *(uint8_t*)0x7fff001ff985 = t754;
    *(uint8_t*)0x7fff001ff984 = t755;
    *(uint8_t*)0x7fff001ff983 = t756;
    *(uint8_t*)0x7fff001ff982 = t757;
    *(uint8_t*)0x7fff001ff981 = t758;
    *(uint128_t*)0x7fff001ff980 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff99f = t752;
    *(uint8_t*)0x7fff001ff99e = t753;
    *(uint8_t*)0x7fff001ff99d = t754;
    *(uint8_t*)0x7fff001ff99c = t755;
    *(uint8_t*)0x7fff001ff99b = t756;
    *(uint8_t*)0x7fff001ff99a = t757;
    *(uint8_t*)0x7fff001ff999 = t758;
    *(uint8_t*)0x7fff001ff998 = t759;
    *(uint8_t*)0x7fff001ff997 = t752;
    *(uint8_t*)0x7fff001ff996 = t753;
    *(uint8_t*)0x7fff001ff995 = t754;
    *(uint8_t*)0x7fff001ff994 = t755;
    *(uint8_t*)0x7fff001ff993 = t756;
    *(uint8_t*)0x7fff001ff992 = t757;
    *(uint8_t*)0x7fff001ff991 = t758;
    *(uint128_t*)0x7fff001ff990 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff9af = t752;
    *(uint8_t*)0x7fff001ff9ae = t753;
    *(uint8_t*)0x7fff001ff9ad = t754;
    *(uint8_t*)0x7fff001ff9ac = t755;
    *(uint8_t*)0x7fff001ff9ab = t756;
    *(uint8_t*)0x7fff001ff9aa = t757;
    *(uint8_t*)0x7fff001ff9a9 = t758;
    *(uint8_t*)0x7fff001ff9a8 = t759;
    *(uint8_t*)0x7fff001ff9a7 = t752;
    *(uint8_t*)0x7fff001ff9a6 = t753;
    *(uint8_t*)0x7fff001ff9a5 = t754;
    *(uint8_t*)0x7fff001ff9a4 = t755;
    *(uint8_t*)0x7fff001ff9a3 = t756;
    *(uint8_t*)0x7fff001ff9a2 = t757;
    *(uint8_t*)0x7fff001ff9a1 = t758;
    *(uint128_t*)0x7fff001ff9a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff9bf = t752;
    *(uint8_t*)0x7fff001ff9be = t753;
    *(uint8_t*)0x7fff001ff9bd = t754;
    *(uint8_t*)0x7fff001ff9bc = t755;
    *(uint8_t*)0x7fff001ff9bb = t756;
    *(uint8_t*)0x7fff001ff9ba = t757;
    *(uint8_t*)0x7fff001ff9b9 = t758;
    *(uint8_t*)0x7fff001ff9b8 = t759;
    *(uint8_t*)0x7fff001ff9b7 = t752;
    *(uint8_t*)0x7fff001ff9b6 = t753;
    *(uint8_t*)0x7fff001ff9b5 = t754;
    *(uint8_t*)0x7fff001ff9b4 = t755;
    *(uint8_t*)0x7fff001ff9b3 = t756;
    *(uint8_t*)0x7fff001ff9b2 = t757;
    *(uint8_t*)0x7fff001ff9b1 = t758;
    *(uint128_t*)0x7fff001ff9b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff9cf = t752;
    *(uint8_t*)0x7fff001ff9ce = t753;
    *(uint8_t*)0x7fff001ff9cd = t754;
    *(uint8_t*)0x7fff001ff9cc = t755;
    *(uint8_t*)0x7fff001ff9cb = t756;
    *(uint8_t*)0x7fff001ff9ca = t757;
    *(uint8_t*)0x7fff001ff9c9 = t758;
    *(uint8_t*)0x7fff001ff9c8 = t759;
    *(uint8_t*)0x7fff001ff9c7 = t752;
    *(uint8_t*)0x7fff001ff9c6 = t753;
    *(uint8_t*)0x7fff001ff9c5 = t754;
    *(uint8_t*)0x7fff001ff9c4 = t755;
    *(uint8_t*)0x7fff001ff9c3 = t756;
    *(uint8_t*)0x7fff001ff9c2 = t757;
    *(uint8_t*)0x7fff001ff9c1 = t758;
    *(uint128_t*)0x7fff001ff9c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff9df = t752;
    *(uint8_t*)0x7fff001ff9de = t753;
    *(uint8_t*)0x7fff001ff9dd = t754;
    *(uint8_t*)0x7fff001ff9dc = t755;
    *(uint8_t*)0x7fff001ff9db = t756;
    *(uint8_t*)0x7fff001ff9da = t757;
    *(uint8_t*)0x7fff001ff9d9 = t758;
    *(uint8_t*)0x7fff001ff9d8 = t759;
    *(uint8_t*)0x7fff001ff9d7 = t752;
    *(uint8_t*)0x7fff001ff9d6 = t753;
    *(uint8_t*)0x7fff001ff9d5 = t754;
    *(uint8_t*)0x7fff001ff9d4 = t755;
    *(uint8_t*)0x7fff001ff9d3 = t756;
    *(uint8_t*)0x7fff001ff9d2 = t757;
    *(uint8_t*)0x7fff001ff9d1 = t758;
    *(uint128_t*)0x7fff001ff9d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t206;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff9ef = t752;
    *(uint8_t*)0x7fff001ff9ee = t753;
    *(uint8_t*)0x7fff001ff9ed = t754;
    *(uint8_t*)0x7fff001ff9ec = t755;
    *(uint8_t*)0x7fff001ff9eb = t756;
    *(uint8_t*)0x7fff001ff9ea = t757;
    *(uint8_t*)0x7fff001ff9e9 = t758;
    *(uint8_t*)0x7fff001ff9e8 = t759;
    *(uint8_t*)0x7fff001ff9e7 = t752;
    *(uint8_t*)0x7fff001ff9e6 = t753;
    *(uint8_t*)0x7fff001ff9e5 = t754;
    *(uint8_t*)0x7fff001ff9e4 = t755;
    *(uint8_t*)0x7fff001ff9e3 = t756;
    *(uint8_t*)0x7fff001ff9e2 = t757;
    *(uint8_t*)0x7fff001ff9e1 = t758;
    *(uint128_t*)0x7fff001ff9e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff9ff = t752;
    *(uint8_t*)0x7fff001ff9fe = t753;
    *(uint8_t*)0x7fff001ff9fd = t754;
    *(uint8_t*)0x7fff001ff9fc = t755;
    *(uint8_t*)0x7fff001ff9fb = t756;
    *(uint8_t*)0x7fff001ff9fa = t757;
    *(uint8_t*)0x7fff001ff9f9 = t758;
    *(uint8_t*)0x7fff001ff9f8 = t759;
    *(uint8_t*)0x7fff001ff9f7 = t752;
    *(uint8_t*)0x7fff001ff9f6 = t753;
    *(uint8_t*)0x7fff001ff9f5 = t754;
    *(uint8_t*)0x7fff001ff9f4 = t755;
    *(uint8_t*)0x7fff001ff9f3 = t756;
    *(uint8_t*)0x7fff001ff9f2 = t757;
    *(uint8_t*)0x7fff001ff9f1 = t758;
    *(uint128_t*)0x7fff001ff9f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa0f = t752;
    *(uint8_t*)0x7fff001ffa0e = t753;
    *(uint8_t*)0x7fff001ffa0d = t754;
    *(uint8_t*)0x7fff001ffa0c = t755;
    *(uint8_t*)0x7fff001ffa0b = t756;
    *(uint8_t*)0x7fff001ffa0a = t757;
    *(uint8_t*)0x7fff001ffa09 = t758;
    *(uint8_t*)0x7fff001ffa08 = t759;
    *(uint8_t*)0x7fff001ffa07 = t752;
    *(uint8_t*)0x7fff001ffa06 = t753;
    *(uint8_t*)0x7fff001ffa05 = t754;
    *(uint8_t*)0x7fff001ffa04 = t755;
    *(uint8_t*)0x7fff001ffa03 = t756;
    *(uint8_t*)0x7fff001ffa02 = t757;
    *(uint8_t*)0x7fff001ffa01 = t758;
    *(uint128_t*)0x7fff001ffa00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffa1f = t752;
    *(uint8_t*)0x7fff001ffa1e = t753;
    *(uint8_t*)0x7fff001ffa1d = t754;
    *(uint8_t*)0x7fff001ffa1c = t755;
    *(uint8_t*)0x7fff001ffa1b = t756;
    *(uint8_t*)0x7fff001ffa1a = t757;
    *(uint8_t*)0x7fff001ffa19 = t758;
    *(uint8_t*)0x7fff001ffa18 = t759;
    *(uint8_t*)0x7fff001ffa17 = t752;
    *(uint8_t*)0x7fff001ffa16 = t753;
    *(uint8_t*)0x7fff001ffa15 = t754;
    *(uint8_t*)0x7fff001ffa14 = t755;
    *(uint8_t*)0x7fff001ffa13 = t756;
    *(uint8_t*)0x7fff001ffa12 = t757;
    *(uint8_t*)0x7fff001ffa11 = t758;
    *(uint128_t*)0x7fff001ffa10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffa2f = t752;
    *(uint8_t*)0x7fff001ffa2e = t753;
    *(uint8_t*)0x7fff001ffa2d = t754;
    *(uint8_t*)0x7fff001ffa2c = t755;
    *(uint8_t*)0x7fff001ffa2b = t756;
    *(uint8_t*)0x7fff001ffa2a = t757;
    *(uint8_t*)0x7fff001ffa29 = t758;
    *(uint8_t*)0x7fff001ffa28 = t759;
    *(uint8_t*)0x7fff001ffa27 = t752;
    *(uint8_t*)0x7fff001ffa26 = t753;
    *(uint8_t*)0x7fff001ffa25 = t754;
    *(uint8_t*)0x7fff001ffa24 = t755;
    *(uint8_t*)0x7fff001ffa23 = t756;
    *(uint8_t*)0x7fff001ffa22 = t757;
    *(uint8_t*)0x7fff001ffa21 = t758;
    *(uint128_t*)0x7fff001ffa20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffa3f = t752;
    *(uint8_t*)0x7fff001ffa3e = t753;
    *(uint8_t*)0x7fff001ffa3d = t754;
    *(uint8_t*)0x7fff001ffa3c = t755;
    *(uint8_t*)0x7fff001ffa3b = t756;
    *(uint8_t*)0x7fff001ffa3a = t757;
    *(uint8_t*)0x7fff001ffa39 = t758;
    *(uint8_t*)0x7fff001ffa38 = t759;
    *(uint8_t*)0x7fff001ffa37 = t752;
    *(uint8_t*)0x7fff001ffa36 = t753;
    *(uint8_t*)0x7fff001ffa35 = t754;
    *(uint8_t*)0x7fff001ffa34 = t755;
    *(uint8_t*)0x7fff001ffa33 = t756;
    *(uint8_t*)0x7fff001ffa32 = t757;
    *(uint8_t*)0x7fff001ffa31 = t758;
    *(uint128_t*)0x7fff001ffa30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffa4f = t752;
    *(uint8_t*)0x7fff001ffa4e = t753;
    *(uint8_t*)0x7fff001ffa4d = t754;
    *(uint8_t*)0x7fff001ffa4c = t755;
    *(uint8_t*)0x7fff001ffa4b = t756;
    *(uint8_t*)0x7fff001ffa4a = t757;
    *(uint8_t*)0x7fff001ffa49 = t758;
    *(uint8_t*)0x7fff001ffa48 = t759;
    *(uint8_t*)0x7fff001ffa47 = t752;
    *(uint8_t*)0x7fff001ffa46 = t753;
    *(uint8_t*)0x7fff001ffa45 = t754;
    *(uint8_t*)0x7fff001ffa44 = t755;
    *(uint8_t*)0x7fff001ffa43 = t756;
    *(uint8_t*)0x7fff001ffa42 = t757;
    *(uint8_t*)0x7fff001ffa41 = t758;
    *(uint128_t*)0x7fff001ffa40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffa5f = t752;
    *(uint8_t*)0x7fff001ffa5e = t753;
    *(uint8_t*)0x7fff001ffa5d = t754;
    *(uint8_t*)0x7fff001ffa5c = t755;
    *(uint8_t*)0x7fff001ffa5b = t756;
    *(uint8_t*)0x7fff001ffa5a = t757;
    *(uint8_t*)0x7fff001ffa59 = t758;
    *(uint8_t*)0x7fff001ffa58 = t759;
    *(uint8_t*)0x7fff001ffa57 = t752;
    *(uint8_t*)0x7fff001ffa56 = t753;
    *(uint8_t*)0x7fff001ffa55 = t754;
    *(uint8_t*)0x7fff001ffa54 = t755;
    *(uint8_t*)0x7fff001ffa53 = t756;
    *(uint8_t*)0x7fff001ffa52 = t757;
    *(uint8_t*)0x7fff001ffa51 = t758;
    *(uint128_t*)0x7fff001ffa50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t208;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffa6f = t752;
    *(uint8_t*)0x7fff001ffa6e = t753;
    *(uint8_t*)0x7fff001ffa6d = t754;
    *(uint8_t*)0x7fff001ffa6c = t755;
    *(uint8_t*)0x7fff001ffa6b = t756;
    *(uint8_t*)0x7fff001ffa6a = t757;
    *(uint8_t*)0x7fff001ffa69 = t758;
    *(uint8_t*)0x7fff001ffa68 = t759;
    *(uint8_t*)0x7fff001ffa67 = t752;
    *(uint8_t*)0x7fff001ffa66 = t753;
    *(uint8_t*)0x7fff001ffa65 = t754;
    *(uint8_t*)0x7fff001ffa64 = t755;
    *(uint8_t*)0x7fff001ffa63 = t756;
    *(uint8_t*)0x7fff001ffa62 = t757;
    *(uint8_t*)0x7fff001ffa61 = t758;
    *(uint128_t*)0x7fff001ffa60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffa7f = t752;
    *(uint8_t*)0x7fff001ffa7e = t753;
    *(uint8_t*)0x7fff001ffa7d = t754;
    *(uint8_t*)0x7fff001ffa7c = t755;
    *(uint8_t*)0x7fff001ffa7b = t756;
    *(uint8_t*)0x7fff001ffa7a = t757;
    *(uint8_t*)0x7fff001ffa79 = t758;
    *(uint8_t*)0x7fff001ffa78 = t759;
    *(uint8_t*)0x7fff001ffa77 = t752;
    *(uint8_t*)0x7fff001ffa76 = t753;
    *(uint8_t*)0x7fff001ffa75 = t754;
    *(uint8_t*)0x7fff001ffa74 = t755;
    *(uint8_t*)0x7fff001ffa73 = t756;
    *(uint8_t*)0x7fff001ffa72 = t757;
    *(uint8_t*)0x7fff001ffa71 = t758;
    *(uint128_t*)0x7fff001ffa70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa8f = t752;
    *(uint8_t*)0x7fff001ffa8e = t753;
    *(uint8_t*)0x7fff001ffa8d = t754;
    *(uint8_t*)0x7fff001ffa8c = t755;
    *(uint8_t*)0x7fff001ffa8b = t756;
    *(uint8_t*)0x7fff001ffa8a = t757;
    *(uint8_t*)0x7fff001ffa89 = t758;
    *(uint8_t*)0x7fff001ffa88 = t759;
    *(uint8_t*)0x7fff001ffa87 = t752;
    *(uint8_t*)0x7fff001ffa86 = t753;
    *(uint8_t*)0x7fff001ffa85 = t754;
    *(uint8_t*)0x7fff001ffa84 = t755;
    *(uint8_t*)0x7fff001ffa83 = t756;
    *(uint8_t*)0x7fff001ffa82 = t757;
    *(uint8_t*)0x7fff001ffa81 = t758;
    *(uint128_t*)0x7fff001ffa80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffa9f = t752;
    *(uint8_t*)0x7fff001ffa9e = t753;
    *(uint8_t*)0x7fff001ffa9d = t754;
    *(uint8_t*)0x7fff001ffa9c = t755;
    *(uint8_t*)0x7fff001ffa9b = t756;
    *(uint8_t*)0x7fff001ffa9a = t757;
    *(uint8_t*)0x7fff001ffa99 = t758;
    *(uint8_t*)0x7fff001ffa98 = t759;
    *(uint8_t*)0x7fff001ffa97 = t752;
    *(uint8_t*)0x7fff001ffa96 = t753;
    *(uint8_t*)0x7fff001ffa95 = t754;
    *(uint8_t*)0x7fff001ffa94 = t755;
    *(uint8_t*)0x7fff001ffa93 = t756;
    *(uint8_t*)0x7fff001ffa92 = t757;
    *(uint8_t*)0x7fff001ffa91 = t758;
    *(uint128_t*)0x7fff001ffa90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffaaf = t752;
    *(uint8_t*)0x7fff001ffaae = t753;
    *(uint8_t*)0x7fff001ffaad = t754;
    *(uint8_t*)0x7fff001ffaac = t755;
    *(uint8_t*)0x7fff001ffaab = t756;
    *(uint8_t*)0x7fff001ffaaa = t757;
    *(uint8_t*)0x7fff001ffaa9 = t758;
    *(uint8_t*)0x7fff001ffaa8 = t759;
    *(uint8_t*)0x7fff001ffaa7 = t752;
    *(uint8_t*)0x7fff001ffaa6 = t753;
    *(uint8_t*)0x7fff001ffaa5 = t754;
    *(uint8_t*)0x7fff001ffaa4 = t755;
    *(uint8_t*)0x7fff001ffaa3 = t756;
    *(uint8_t*)0x7fff001ffaa2 = t757;
    *(uint8_t*)0x7fff001ffaa1 = t758;
    *(uint128_t*)0x7fff001ffaa0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffabf = t752;
    *(uint8_t*)0x7fff001ffabe = t753;
    *(uint8_t*)0x7fff001ffabd = t754;
    *(uint8_t*)0x7fff001ffabc = t755;
    *(uint8_t*)0x7fff001ffabb = t756;
    *(uint8_t*)0x7fff001ffaba = t757;
    *(uint8_t*)0x7fff001ffab9 = t758;
    *(uint8_t*)0x7fff001ffab8 = t759;
    *(uint8_t*)0x7fff001ffab7 = t752;
    *(uint8_t*)0x7fff001ffab6 = t753;
    *(uint8_t*)0x7fff001ffab5 = t754;
    *(uint8_t*)0x7fff001ffab4 = t755;
    *(uint8_t*)0x7fff001ffab3 = t756;
    *(uint8_t*)0x7fff001ffab2 = t757;
    *(uint8_t*)0x7fff001ffab1 = t758;
    *(uint128_t*)0x7fff001ffab0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffacf = t752;
    *(uint8_t*)0x7fff001fface = t753;
    *(uint8_t*)0x7fff001ffacd = t754;
    *(uint8_t*)0x7fff001ffacc = t755;
    *(uint8_t*)0x7fff001ffacb = t756;
    *(uint8_t*)0x7fff001ffaca = t757;
    *(uint8_t*)0x7fff001ffac9 = t758;
    *(uint8_t*)0x7fff001ffac8 = t759;
    *(uint8_t*)0x7fff001ffac7 = t752;
    *(uint8_t*)0x7fff001ffac6 = t753;
    *(uint8_t*)0x7fff001ffac5 = t754;
    *(uint8_t*)0x7fff001ffac4 = t755;
    *(uint8_t*)0x7fff001ffac3 = t756;
    *(uint8_t*)0x7fff001ffac2 = t757;
    *(uint8_t*)0x7fff001ffac1 = t758;
    *(uint128_t*)0x7fff001ffac0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffadf = t752;
    *(uint8_t*)0x7fff001ffade = t753;
    *(uint8_t*)0x7fff001ffadd = t754;
    *(uint8_t*)0x7fff001ffadc = t755;
    *(uint8_t*)0x7fff001ffadb = t756;
    *(uint8_t*)0x7fff001ffada = t757;
    *(uint8_t*)0x7fff001ffad9 = t758;
    *(uint8_t*)0x7fff001ffad8 = t759;
    *(uint8_t*)0x7fff001ffad7 = t752;
    *(uint8_t*)0x7fff001ffad6 = t753;
    *(uint8_t*)0x7fff001ffad5 = t754;
    *(uint8_t*)0x7fff001ffad4 = t755;
    *(uint8_t*)0x7fff001ffad3 = t756;
    *(uint8_t*)0x7fff001ffad2 = t757;
    *(uint8_t*)0x7fff001ffad1 = t758;
    *(uint128_t*)0x7fff001ffad0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t210;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffaef = t752;
    *(uint8_t*)0x7fff001ffaee = t753;
    *(uint8_t*)0x7fff001ffaed = t754;
    *(uint8_t*)0x7fff001ffaec = t755;
    *(uint8_t*)0x7fff001ffaeb = t756;
    *(uint8_t*)0x7fff001ffaea = t757;
    *(uint8_t*)0x7fff001ffae9 = t758;
    *(uint8_t*)0x7fff001ffae8 = t759;
    *(uint8_t*)0x7fff001ffae7 = t752;
    *(uint8_t*)0x7fff001ffae6 = t753;
    *(uint8_t*)0x7fff001ffae5 = t754;
    *(uint8_t*)0x7fff001ffae4 = t755;
    *(uint8_t*)0x7fff001ffae3 = t756;
    *(uint8_t*)0x7fff001ffae2 = t757;
    *(uint8_t*)0x7fff001ffae1 = t758;
    *(uint128_t*)0x7fff001ffae0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffaff = t752;
    *(uint8_t*)0x7fff001ffafe = t753;
    *(uint8_t*)0x7fff001ffafd = t754;
    *(uint8_t*)0x7fff001ffafc = t755;
    *(uint8_t*)0x7fff001ffafb = t756;
    *(uint8_t*)0x7fff001ffafa = t757;
    *(uint8_t*)0x7fff001ffaf9 = t758;
    *(uint8_t*)0x7fff001ffaf8 = t759;
    *(uint8_t*)0x7fff001ffaf7 = t752;
    *(uint8_t*)0x7fff001ffaf6 = t753;
    *(uint8_t*)0x7fff001ffaf5 = t754;
    *(uint8_t*)0x7fff001ffaf4 = t755;
    *(uint8_t*)0x7fff001ffaf3 = t756;
    *(uint8_t*)0x7fff001ffaf2 = t757;
    *(uint8_t*)0x7fff001ffaf1 = t758;
    *(uint128_t*)0x7fff001ffaf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb0f = t752;
    *(uint8_t*)0x7fff001ffb0e = t753;
    *(uint8_t*)0x7fff001ffb0d = t754;
    *(uint8_t*)0x7fff001ffb0c = t755;
    *(uint8_t*)0x7fff001ffb0b = t756;
    *(uint8_t*)0x7fff001ffb0a = t757;
    *(uint8_t*)0x7fff001ffb09 = t758;
    *(uint8_t*)0x7fff001ffb08 = t759;
    *(uint8_t*)0x7fff001ffb07 = t752;
    *(uint8_t*)0x7fff001ffb06 = t753;
    *(uint8_t*)0x7fff001ffb05 = t754;
    *(uint8_t*)0x7fff001ffb04 = t755;
    *(uint8_t*)0x7fff001ffb03 = t756;
    *(uint8_t*)0x7fff001ffb02 = t757;
    *(uint8_t*)0x7fff001ffb01 = t758;
    *(uint128_t*)0x7fff001ffb00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffb1f = t752;
    *(uint8_t*)0x7fff001ffb1e = t753;
    *(uint8_t*)0x7fff001ffb1d = t754;
    *(uint8_t*)0x7fff001ffb1c = t755;
    *(uint8_t*)0x7fff001ffb1b = t756;
    *(uint8_t*)0x7fff001ffb1a = t757;
    *(uint8_t*)0x7fff001ffb19 = t758;
    *(uint8_t*)0x7fff001ffb18 = t759;
    *(uint8_t*)0x7fff001ffb17 = t752;
    *(uint8_t*)0x7fff001ffb16 = t753;
    *(uint8_t*)0x7fff001ffb15 = t754;
    *(uint8_t*)0x7fff001ffb14 = t755;
    *(uint8_t*)0x7fff001ffb13 = t756;
    *(uint8_t*)0x7fff001ffb12 = t757;
    *(uint8_t*)0x7fff001ffb11 = t758;
    *(uint128_t*)0x7fff001ffb10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffb2f = t752;
    *(uint8_t*)0x7fff001ffb2e = t753;
    *(uint8_t*)0x7fff001ffb2d = t754;
    *(uint8_t*)0x7fff001ffb2c = t755;
    *(uint8_t*)0x7fff001ffb2b = t756;
    *(uint8_t*)0x7fff001ffb2a = t757;
    *(uint8_t*)0x7fff001ffb29 = t758;
    *(uint8_t*)0x7fff001ffb28 = t759;
    *(uint8_t*)0x7fff001ffb27 = t752;
    *(uint8_t*)0x7fff001ffb26 = t753;
    *(uint8_t*)0x7fff001ffb25 = t754;
    *(uint8_t*)0x7fff001ffb24 = t755;
    *(uint8_t*)0x7fff001ffb23 = t756;
    *(uint8_t*)0x7fff001ffb22 = t757;
    *(uint8_t*)0x7fff001ffb21 = t758;
    *(uint128_t*)0x7fff001ffb20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffb3f = t752;
    *(uint8_t*)0x7fff001ffb3e = t753;
    *(uint8_t*)0x7fff001ffb3d = t754;
    *(uint8_t*)0x7fff001ffb3c = t755;
    *(uint8_t*)0x7fff001ffb3b = t756;
    *(uint8_t*)0x7fff001ffb3a = t757;
    *(uint8_t*)0x7fff001ffb39 = t758;
    *(uint8_t*)0x7fff001ffb38 = t759;
    *(uint8_t*)0x7fff001ffb37 = t752;
    *(uint8_t*)0x7fff001ffb36 = t753;
    *(uint8_t*)0x7fff001ffb35 = t754;
    *(uint8_t*)0x7fff001ffb34 = t755;
    *(uint8_t*)0x7fff001ffb33 = t756;
    *(uint8_t*)0x7fff001ffb32 = t757;
    *(uint8_t*)0x7fff001ffb31 = t758;
    *(uint128_t*)0x7fff001ffb30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffb4f = t752;
    *(uint8_t*)0x7fff001ffb4e = t753;
    *(uint8_t*)0x7fff001ffb4d = t754;
    *(uint8_t*)0x7fff001ffb4c = t755;
    *(uint8_t*)0x7fff001ffb4b = t756;
    *(uint8_t*)0x7fff001ffb4a = t757;
    *(uint8_t*)0x7fff001ffb49 = t758;
    *(uint8_t*)0x7fff001ffb48 = t759;
    *(uint8_t*)0x7fff001ffb47 = t752;
    *(uint8_t*)0x7fff001ffb46 = t753;
    *(uint8_t*)0x7fff001ffb45 = t754;
    *(uint8_t*)0x7fff001ffb44 = t755;
    *(uint8_t*)0x7fff001ffb43 = t756;
    *(uint8_t*)0x7fff001ffb42 = t757;
    *(uint8_t*)0x7fff001ffb41 = t758;
    *(uint128_t*)0x7fff001ffb40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffb5f = t752;
    *(uint8_t*)0x7fff001ffb5e = t753;
    *(uint8_t*)0x7fff001ffb5d = t754;
    *(uint8_t*)0x7fff001ffb5c = t755;
    *(uint8_t*)0x7fff001ffb5b = t756;
    *(uint8_t*)0x7fff001ffb5a = t757;
    *(uint8_t*)0x7fff001ffb59 = t758;
    *(uint8_t*)0x7fff001ffb58 = t759;
    *(uint8_t*)0x7fff001ffb57 = t752;
    *(uint8_t*)0x7fff001ffb56 = t753;
    *(uint8_t*)0x7fff001ffb55 = t754;
    *(uint8_t*)0x7fff001ffb54 = t755;
    *(uint8_t*)0x7fff001ffb53 = t756;
    *(uint8_t*)0x7fff001ffb52 = t757;
    *(uint8_t*)0x7fff001ffb51 = t758;
    *(uint128_t*)0x7fff001ffb50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t212;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffb6f = t752;
    *(uint8_t*)0x7fff001ffb6e = t753;
    *(uint8_t*)0x7fff001ffb6d = t754;
    *(uint8_t*)0x7fff001ffb6c = t755;
    *(uint8_t*)0x7fff001ffb6b = t756;
    *(uint8_t*)0x7fff001ffb6a = t757;
    *(uint8_t*)0x7fff001ffb69 = t758;
    *(uint8_t*)0x7fff001ffb68 = t759;
    *(uint8_t*)0x7fff001ffb67 = t752;
    *(uint8_t*)0x7fff001ffb66 = t753;
    *(uint8_t*)0x7fff001ffb65 = t754;
    *(uint8_t*)0x7fff001ffb64 = t755;
    *(uint8_t*)0x7fff001ffb63 = t756;
    *(uint8_t*)0x7fff001ffb62 = t757;
    *(uint8_t*)0x7fff001ffb61 = t758;
    *(uint128_t*)0x7fff001ffb60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffb7f = t752;
    *(uint8_t*)0x7fff001ffb7e = t753;
    *(uint8_t*)0x7fff001ffb7d = t754;
    *(uint8_t*)0x7fff001ffb7c = t755;
    *(uint8_t*)0x7fff001ffb7b = t756;
    *(uint8_t*)0x7fff001ffb7a = t757;
    *(uint8_t*)0x7fff001ffb79 = t758;
    *(uint8_t*)0x7fff001ffb78 = t759;
    *(uint8_t*)0x7fff001ffb77 = t752;
    *(uint8_t*)0x7fff001ffb76 = t753;
    *(uint8_t*)0x7fff001ffb75 = t754;
    *(uint8_t*)0x7fff001ffb74 = t755;
    *(uint8_t*)0x7fff001ffb73 = t756;
    *(uint8_t*)0x7fff001ffb72 = t757;
    *(uint8_t*)0x7fff001ffb71 = t758;
    *(uint128_t*)0x7fff001ffb70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb8f = t752;
    *(uint8_t*)0x7fff001ffb8e = t753;
    *(uint8_t*)0x7fff001ffb8d = t754;
    *(uint8_t*)0x7fff001ffb8c = t755;
    *(uint8_t*)0x7fff001ffb8b = t756;
    *(uint8_t*)0x7fff001ffb8a = t757;
    *(uint8_t*)0x7fff001ffb89 = t758;
    *(uint8_t*)0x7fff001ffb88 = t759;
    *(uint8_t*)0x7fff001ffb87 = t752;
    *(uint8_t*)0x7fff001ffb86 = t753;
    *(uint8_t*)0x7fff001ffb85 = t754;
    *(uint8_t*)0x7fff001ffb84 = t755;
    *(uint8_t*)0x7fff001ffb83 = t756;
    *(uint8_t*)0x7fff001ffb82 = t757;
    *(uint8_t*)0x7fff001ffb81 = t758;
    *(uint128_t*)0x7fff001ffb80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffb9f = t752;
    *(uint8_t*)0x7fff001ffb9e = t753;
    *(uint8_t*)0x7fff001ffb9d = t754;
    *(uint8_t*)0x7fff001ffb9c = t755;
    *(uint8_t*)0x7fff001ffb9b = t756;
    *(uint8_t*)0x7fff001ffb9a = t757;
    *(uint8_t*)0x7fff001ffb99 = t758;
    *(uint8_t*)0x7fff001ffb98 = t759;
    *(uint8_t*)0x7fff001ffb97 = t752;
    *(uint8_t*)0x7fff001ffb96 = t753;
    *(uint8_t*)0x7fff001ffb95 = t754;
    *(uint8_t*)0x7fff001ffb94 = t755;
    *(uint8_t*)0x7fff001ffb93 = t756;
    *(uint8_t*)0x7fff001ffb92 = t757;
    *(uint8_t*)0x7fff001ffb91 = t758;
    *(uint128_t*)0x7fff001ffb90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffbaf = t752;
    *(uint8_t*)0x7fff001ffbae = t753;
    *(uint8_t*)0x7fff001ffbad = t754;
    *(uint8_t*)0x7fff001ffbac = t755;
    *(uint8_t*)0x7fff001ffbab = t756;
    *(uint8_t*)0x7fff001ffbaa = t757;
    *(uint8_t*)0x7fff001ffba9 = t758;
    *(uint8_t*)0x7fff001ffba8 = t759;
    *(uint8_t*)0x7fff001ffba7 = t752;
    *(uint8_t*)0x7fff001ffba6 = t753;
    *(uint8_t*)0x7fff001ffba5 = t754;
    *(uint8_t*)0x7fff001ffba4 = t755;
    *(uint8_t*)0x7fff001ffba3 = t756;
    *(uint8_t*)0x7fff001ffba2 = t757;
    *(uint8_t*)0x7fff001ffba1 = t758;
    *(uint128_t*)0x7fff001ffba0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffbbf = t752;
    *(uint8_t*)0x7fff001ffbbe = t753;
    *(uint8_t*)0x7fff001ffbbd = t754;
    *(uint8_t*)0x7fff001ffbbc = t755;
    *(uint8_t*)0x7fff001ffbbb = t756;
    *(uint8_t*)0x7fff001ffbba = t757;
    *(uint8_t*)0x7fff001ffbb9 = t758;
    *(uint8_t*)0x7fff001ffbb8 = t759;
    *(uint8_t*)0x7fff001ffbb7 = t752;
    *(uint8_t*)0x7fff001ffbb6 = t753;
    *(uint8_t*)0x7fff001ffbb5 = t754;
    *(uint8_t*)0x7fff001ffbb4 = t755;
    *(uint8_t*)0x7fff001ffbb3 = t756;
    *(uint8_t*)0x7fff001ffbb2 = t757;
    *(uint8_t*)0x7fff001ffbb1 = t758;
    *(uint128_t*)0x7fff001ffbb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffbcf = t752;
    *(uint8_t*)0x7fff001ffbce = t753;
    *(uint8_t*)0x7fff001ffbcd = t754;
    *(uint8_t*)0x7fff001ffbcc = t755;
    *(uint8_t*)0x7fff001ffbcb = t756;
    *(uint8_t*)0x7fff001ffbca = t757;
    *(uint8_t*)0x7fff001ffbc9 = t758;
    *(uint8_t*)0x7fff001ffbc8 = t759;
    *(uint8_t*)0x7fff001ffbc7 = t752;
    *(uint8_t*)0x7fff001ffbc6 = t753;
    *(uint8_t*)0x7fff001ffbc5 = t754;
    *(uint8_t*)0x7fff001ffbc4 = t755;
    *(uint8_t*)0x7fff001ffbc3 = t756;
    *(uint8_t*)0x7fff001ffbc2 = t757;
    *(uint8_t*)0x7fff001ffbc1 = t758;
    *(uint128_t*)0x7fff001ffbc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffbdf = t752;
    *(uint8_t*)0x7fff001ffbde = t753;
    *(uint8_t*)0x7fff001ffbdd = t754;
    *(uint8_t*)0x7fff001ffbdc = t755;
    *(uint8_t*)0x7fff001ffbdb = t756;
    *(uint8_t*)0x7fff001ffbda = t757;
    *(uint8_t*)0x7fff001ffbd9 = t758;
    *(uint8_t*)0x7fff001ffbd8 = t759;
    *(uint8_t*)0x7fff001ffbd7 = t752;
    *(uint8_t*)0x7fff001ffbd6 = t753;
    *(uint8_t*)0x7fff001ffbd5 = t754;
    *(uint8_t*)0x7fff001ffbd4 = t755;
    *(uint8_t*)0x7fff001ffbd3 = t756;
    *(uint8_t*)0x7fff001ffbd2 = t757;
    *(uint8_t*)0x7fff001ffbd1 = t758;
    *(uint128_t*)0x7fff001ffbd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t214;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffbef = t752;
    *(uint8_t*)0x7fff001ffbee = t753;
    *(uint8_t*)0x7fff001ffbed = t754;
    *(uint8_t*)0x7fff001ffbec = t755;
    *(uint8_t*)0x7fff001ffbeb = t756;
    *(uint8_t*)0x7fff001ffbea = t757;
    *(uint8_t*)0x7fff001ffbe9 = t758;
    *(uint8_t*)0x7fff001ffbe8 = t759;
    *(uint8_t*)0x7fff001ffbe7 = t752;
    *(uint8_t*)0x7fff001ffbe6 = t753;
    *(uint8_t*)0x7fff001ffbe5 = t754;
    *(uint8_t*)0x7fff001ffbe4 = t755;
    *(uint8_t*)0x7fff001ffbe3 = t756;
    *(uint8_t*)0x7fff001ffbe2 = t757;
    *(uint8_t*)0x7fff001ffbe1 = t758;
    *(uint128_t*)0x7fff001ffbe0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffbff = t752;
    *(uint8_t*)0x7fff001ffbfe = t753;
    *(uint8_t*)0x7fff001ffbfd = t754;
    *(uint8_t*)0x7fff001ffbfc = t755;
    *(uint8_t*)0x7fff001ffbfb = t756;
    *(uint8_t*)0x7fff001ffbfa = t757;
    *(uint8_t*)0x7fff001ffbf9 = t758;
    *(uint8_t*)0x7fff001ffbf8 = t759;
    *(uint8_t*)0x7fff001ffbf7 = t752;
    *(uint8_t*)0x7fff001ffbf6 = t753;
    *(uint8_t*)0x7fff001ffbf5 = t754;
    *(uint8_t*)0x7fff001ffbf4 = t755;
    *(uint8_t*)0x7fff001ffbf3 = t756;
    *(uint8_t*)0x7fff001ffbf2 = t757;
    *(uint8_t*)0x7fff001ffbf1 = t758;
    *(uint128_t*)0x7fff001ffbf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc0f = t752;
    *(uint8_t*)0x7fff001ffc0e = t753;
    *(uint8_t*)0x7fff001ffc0d = t754;
    *(uint8_t*)0x7fff001ffc0c = t755;
    *(uint8_t*)0x7fff001ffc0b = t756;
    *(uint8_t*)0x7fff001ffc0a = t757;
    *(uint8_t*)0x7fff001ffc09 = t758;
    *(uint8_t*)0x7fff001ffc08 = t759;
    *(uint8_t*)0x7fff001ffc07 = t752;
    *(uint8_t*)0x7fff001ffc06 = t753;
    *(uint8_t*)0x7fff001ffc05 = t754;
    *(uint8_t*)0x7fff001ffc04 = t755;
    *(uint8_t*)0x7fff001ffc03 = t756;
    *(uint8_t*)0x7fff001ffc02 = t757;
    *(uint8_t*)0x7fff001ffc01 = t758;
    *(uint128_t*)0x7fff001ffc00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffc1f = t752;
    *(uint8_t*)0x7fff001ffc1e = t753;
    *(uint8_t*)0x7fff001ffc1d = t754;
    *(uint8_t*)0x7fff001ffc1c = t755;
    *(uint8_t*)0x7fff001ffc1b = t756;
    *(uint8_t*)0x7fff001ffc1a = t757;
    *(uint8_t*)0x7fff001ffc19 = t758;
    *(uint8_t*)0x7fff001ffc18 = t759;
    *(uint8_t*)0x7fff001ffc17 = t752;
    *(uint8_t*)0x7fff001ffc16 = t753;
    *(uint8_t*)0x7fff001ffc15 = t754;
    *(uint8_t*)0x7fff001ffc14 = t755;
    *(uint8_t*)0x7fff001ffc13 = t756;
    *(uint8_t*)0x7fff001ffc12 = t757;
    *(uint8_t*)0x7fff001ffc11 = t758;
    *(uint128_t*)0x7fff001ffc10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffc2f = t752;
    *(uint8_t*)0x7fff001ffc2e = t753;
    *(uint8_t*)0x7fff001ffc2d = t754;
    *(uint8_t*)0x7fff001ffc2c = t755;
    *(uint8_t*)0x7fff001ffc2b = t756;
    *(uint8_t*)0x7fff001ffc2a = t757;
    *(uint8_t*)0x7fff001ffc29 = t758;
    *(uint8_t*)0x7fff001ffc28 = t759;
    *(uint8_t*)0x7fff001ffc27 = t752;
    *(uint8_t*)0x7fff001ffc26 = t753;
    *(uint8_t*)0x7fff001ffc25 = t754;
    *(uint8_t*)0x7fff001ffc24 = t755;
    *(uint8_t*)0x7fff001ffc23 = t756;
    *(uint8_t*)0x7fff001ffc22 = t757;
    *(uint8_t*)0x7fff001ffc21 = t758;
    *(uint128_t*)0x7fff001ffc20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffc3f = t752;
    *(uint8_t*)0x7fff001ffc3e = t753;
    *(uint8_t*)0x7fff001ffc3d = t754;
    *(uint8_t*)0x7fff001ffc3c = t755;
    *(uint8_t*)0x7fff001ffc3b = t756;
    *(uint8_t*)0x7fff001ffc3a = t757;
    *(uint8_t*)0x7fff001ffc39 = t758;
    *(uint8_t*)0x7fff001ffc38 = t759;
    *(uint8_t*)0x7fff001ffc37 = t752;
    *(uint8_t*)0x7fff001ffc36 = t753;
    *(uint8_t*)0x7fff001ffc35 = t754;
    *(uint8_t*)0x7fff001ffc34 = t755;
    *(uint8_t*)0x7fff001ffc33 = t756;
    *(uint8_t*)0x7fff001ffc32 = t757;
    *(uint8_t*)0x7fff001ffc31 = t758;
    *(uint128_t*)0x7fff001ffc30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffc4f = t752;
    *(uint8_t*)0x7fff001ffc4e = t753;
    *(uint8_t*)0x7fff001ffc4d = t754;
    *(uint8_t*)0x7fff001ffc4c = t755;
    *(uint8_t*)0x7fff001ffc4b = t756;
    *(uint8_t*)0x7fff001ffc4a = t757;
    *(uint8_t*)0x7fff001ffc49 = t758;
    *(uint8_t*)0x7fff001ffc48 = t759;
    *(uint8_t*)0x7fff001ffc47 = t752;
    *(uint8_t*)0x7fff001ffc46 = t753;
    *(uint8_t*)0x7fff001ffc45 = t754;
    *(uint8_t*)0x7fff001ffc44 = t755;
    *(uint8_t*)0x7fff001ffc43 = t756;
    *(uint8_t*)0x7fff001ffc42 = t757;
    *(uint8_t*)0x7fff001ffc41 = t758;
    *(uint128_t*)0x7fff001ffc40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffc5f = t752;
    *(uint8_t*)0x7fff001ffc5e = t753;
    *(uint8_t*)0x7fff001ffc5d = t754;
    *(uint8_t*)0x7fff001ffc5c = t755;
    *(uint8_t*)0x7fff001ffc5b = t756;
    *(uint8_t*)0x7fff001ffc5a = t757;
    *(uint8_t*)0x7fff001ffc59 = t758;
    *(uint8_t*)0x7fff001ffc58 = t759;
    *(uint8_t*)0x7fff001ffc57 = t752;
    *(uint8_t*)0x7fff001ffc56 = t753;
    *(uint8_t*)0x7fff001ffc55 = t754;
    *(uint8_t*)0x7fff001ffc54 = t755;
    *(uint8_t*)0x7fff001ffc53 = t756;
    *(uint8_t*)0x7fff001ffc52 = t757;
    *(uint8_t*)0x7fff001ffc51 = t758;
    *(uint128_t*)0x7fff001ffc50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t216;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffc6f = t752;
    *(uint8_t*)0x7fff001ffc6e = t753;
    *(uint8_t*)0x7fff001ffc6d = t754;
    *(uint8_t*)0x7fff001ffc6c = t755;
    *(uint8_t*)0x7fff001ffc6b = t756;
    *(uint8_t*)0x7fff001ffc6a = t757;
    *(uint8_t*)0x7fff001ffc69 = t758;
    *(uint8_t*)0x7fff001ffc68 = t759;
    *(uint8_t*)0x7fff001ffc67 = t752;
    *(uint8_t*)0x7fff001ffc66 = t753;
    *(uint8_t*)0x7fff001ffc65 = t754;
    *(uint8_t*)0x7fff001ffc64 = t755;
    *(uint8_t*)0x7fff001ffc63 = t756;
    *(uint8_t*)0x7fff001ffc62 = t757;
    *(uint8_t*)0x7fff001ffc61 = t758;
    *(uint128_t*)0x7fff001ffc60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffc7f = t752;
    *(uint8_t*)0x7fff001ffc7e = t753;
    *(uint8_t*)0x7fff001ffc7d = t754;
    *(uint8_t*)0x7fff001ffc7c = t755;
    *(uint8_t*)0x7fff001ffc7b = t756;
    *(uint8_t*)0x7fff001ffc7a = t757;
    *(uint8_t*)0x7fff001ffc79 = t758;
    *(uint8_t*)0x7fff001ffc78 = t759;
    *(uint8_t*)0x7fff001ffc77 = t752;
    *(uint8_t*)0x7fff001ffc76 = t753;
    *(uint8_t*)0x7fff001ffc75 = t754;
    *(uint8_t*)0x7fff001ffc74 = t755;
    *(uint8_t*)0x7fff001ffc73 = t756;
    *(uint8_t*)0x7fff001ffc72 = t757;
    *(uint8_t*)0x7fff001ffc71 = t758;
    *(uint128_t*)0x7fff001ffc70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc8f = t752;
    *(uint8_t*)0x7fff001ffc8e = t753;
    *(uint8_t*)0x7fff001ffc8d = t754;
    *(uint8_t*)0x7fff001ffc8c = t755;
    *(uint8_t*)0x7fff001ffc8b = t756;
    *(uint8_t*)0x7fff001ffc8a = t757;
    *(uint8_t*)0x7fff001ffc89 = t758;
    *(uint8_t*)0x7fff001ffc88 = t759;
    *(uint8_t*)0x7fff001ffc87 = t752;
    *(uint8_t*)0x7fff001ffc86 = t753;
    *(uint8_t*)0x7fff001ffc85 = t754;
    *(uint8_t*)0x7fff001ffc84 = t755;
    *(uint8_t*)0x7fff001ffc83 = t756;
    *(uint8_t*)0x7fff001ffc82 = t757;
    *(uint8_t*)0x7fff001ffc81 = t758;
    *(uint128_t*)0x7fff001ffc80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffc9f = t752;
    *(uint8_t*)0x7fff001ffc9e = t753;
    *(uint8_t*)0x7fff001ffc9d = t754;
    *(uint8_t*)0x7fff001ffc9c = t755;
    *(uint8_t*)0x7fff001ffc9b = t756;
    *(uint8_t*)0x7fff001ffc9a = t757;
    *(uint8_t*)0x7fff001ffc99 = t758;
    *(uint8_t*)0x7fff001ffc98 = t759;
    *(uint8_t*)0x7fff001ffc97 = t752;
    *(uint8_t*)0x7fff001ffc96 = t753;
    *(uint8_t*)0x7fff001ffc95 = t754;
    *(uint8_t*)0x7fff001ffc94 = t755;
    *(uint8_t*)0x7fff001ffc93 = t756;
    *(uint8_t*)0x7fff001ffc92 = t757;
    *(uint8_t*)0x7fff001ffc91 = t758;
    *(uint128_t*)0x7fff001ffc90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffcaf = t752;
    *(uint8_t*)0x7fff001ffcae = t753;
    *(uint8_t*)0x7fff001ffcad = t754;
    *(uint8_t*)0x7fff001ffcac = t755;
    *(uint8_t*)0x7fff001ffcab = t756;
    *(uint8_t*)0x7fff001ffcaa = t757;
    *(uint8_t*)0x7fff001ffca9 = t758;
    *(uint8_t*)0x7fff001ffca8 = t759;
    *(uint8_t*)0x7fff001ffca7 = t752;
    *(uint8_t*)0x7fff001ffca6 = t753;
    *(uint8_t*)0x7fff001ffca5 = t754;
    *(uint8_t*)0x7fff001ffca4 = t755;
    *(uint8_t*)0x7fff001ffca3 = t756;
    *(uint8_t*)0x7fff001ffca2 = t757;
    *(uint8_t*)0x7fff001ffca1 = t758;
    *(uint128_t*)0x7fff001ffca0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffcbf = t752;
    *(uint8_t*)0x7fff001ffcbe = t753;
    *(uint8_t*)0x7fff001ffcbd = t754;
    *(uint8_t*)0x7fff001ffcbc = t755;
    *(uint8_t*)0x7fff001ffcbb = t756;
    *(uint8_t*)0x7fff001ffcba = t757;
    *(uint8_t*)0x7fff001ffcb9 = t758;
    *(uint8_t*)0x7fff001ffcb8 = t759;
    *(uint8_t*)0x7fff001ffcb7 = t752;
    *(uint8_t*)0x7fff001ffcb6 = t753;
    *(uint8_t*)0x7fff001ffcb5 = t754;
    *(uint8_t*)0x7fff001ffcb4 = t755;
    *(uint8_t*)0x7fff001ffcb3 = t756;
    *(uint8_t*)0x7fff001ffcb2 = t757;
    *(uint8_t*)0x7fff001ffcb1 = t758;
    *(uint128_t*)0x7fff001ffcb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffccf = t752;
    *(uint8_t*)0x7fff001ffcce = t753;
    *(uint8_t*)0x7fff001ffccd = t754;
    *(uint8_t*)0x7fff001ffccc = t755;
    *(uint8_t*)0x7fff001ffccb = t756;
    *(uint8_t*)0x7fff001ffcca = t757;
    *(uint8_t*)0x7fff001ffcc9 = t758;
    *(uint8_t*)0x7fff001ffcc8 = t759;
    *(uint8_t*)0x7fff001ffcc7 = t752;
    *(uint8_t*)0x7fff001ffcc6 = t753;
    *(uint8_t*)0x7fff001ffcc5 = t754;
    *(uint8_t*)0x7fff001ffcc4 = t755;
    *(uint8_t*)0x7fff001ffcc3 = t756;
    *(uint8_t*)0x7fff001ffcc2 = t757;
    *(uint8_t*)0x7fff001ffcc1 = t758;
    *(uint128_t*)0x7fff001ffcc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffcdf = t752;
    *(uint8_t*)0x7fff001ffcde = t753;
    *(uint8_t*)0x7fff001ffcdd = t754;
    *(uint8_t*)0x7fff001ffcdc = t755;
    *(uint8_t*)0x7fff001ffcdb = t756;
    *(uint8_t*)0x7fff001ffcda = t757;
    *(uint8_t*)0x7fff001ffcd9 = t758;
    *(uint8_t*)0x7fff001ffcd8 = t759;
    *(uint8_t*)0x7fff001ffcd7 = t752;
    *(uint8_t*)0x7fff001ffcd6 = t753;
    *(uint8_t*)0x7fff001ffcd5 = t754;
    *(uint8_t*)0x7fff001ffcd4 = t755;
    *(uint8_t*)0x7fff001ffcd3 = t756;
    *(uint8_t*)0x7fff001ffcd2 = t757;
    *(uint8_t*)0x7fff001ffcd1 = t758;
    *(uint128_t*)0x7fff001ffcd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t218;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffcef = t752;
    *(uint8_t*)0x7fff001ffcee = t753;
    *(uint8_t*)0x7fff001ffced = t754;
    *(uint8_t*)0x7fff001ffcec = t755;
    *(uint8_t*)0x7fff001ffceb = t756;
    *(uint8_t*)0x7fff001ffcea = t757;
    *(uint8_t*)0x7fff001ffce9 = t758;
    *(uint8_t*)0x7fff001ffce8 = t759;
    *(uint8_t*)0x7fff001ffce7 = t752;
    *(uint8_t*)0x7fff001ffce6 = t753;
    *(uint8_t*)0x7fff001ffce5 = t754;
    *(uint8_t*)0x7fff001ffce4 = t755;
    *(uint8_t*)0x7fff001ffce3 = t756;
    *(uint8_t*)0x7fff001ffce2 = t757;
    *(uint8_t*)0x7fff001ffce1 = t758;
    *(uint128_t*)0x7fff001ffce0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffcff = t752;
    *(uint8_t*)0x7fff001ffcfe = t753;
    *(uint8_t*)0x7fff001ffcfd = t754;
    *(uint8_t*)0x7fff001ffcfc = t755;
    *(uint8_t*)0x7fff001ffcfb = t756;
    *(uint8_t*)0x7fff001ffcfa = t757;
    *(uint8_t*)0x7fff001ffcf9 = t758;
    *(uint8_t*)0x7fff001ffcf8 = t759;
    *(uint8_t*)0x7fff001ffcf7 = t752;
    *(uint8_t*)0x7fff001ffcf6 = t753;
    *(uint8_t*)0x7fff001ffcf5 = t754;
    *(uint8_t*)0x7fff001ffcf4 = t755;
    *(uint8_t*)0x7fff001ffcf3 = t756;
    *(uint8_t*)0x7fff001ffcf2 = t757;
    *(uint8_t*)0x7fff001ffcf1 = t758;
    *(uint128_t*)0x7fff001ffcf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd0f = t752;
    *(uint8_t*)0x7fff001ffd0e = t753;
    *(uint8_t*)0x7fff001ffd0d = t754;
    *(uint8_t*)0x7fff001ffd0c = t755;
    *(uint8_t*)0x7fff001ffd0b = t756;
    *(uint8_t*)0x7fff001ffd0a = t757;
    *(uint8_t*)0x7fff001ffd09 = t758;
    *(uint8_t*)0x7fff001ffd08 = t759;
    *(uint8_t*)0x7fff001ffd07 = t752;
    *(uint8_t*)0x7fff001ffd06 = t753;
    *(uint8_t*)0x7fff001ffd05 = t754;
    *(uint8_t*)0x7fff001ffd04 = t755;
    *(uint8_t*)0x7fff001ffd03 = t756;
    *(uint8_t*)0x7fff001ffd02 = t757;
    *(uint8_t*)0x7fff001ffd01 = t758;
    *(uint128_t*)0x7fff001ffd00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffd1f = t752;
    *(uint8_t*)0x7fff001ffd1e = t753;
    *(uint8_t*)0x7fff001ffd1d = t754;
    *(uint8_t*)0x7fff001ffd1c = t755;
    *(uint8_t*)0x7fff001ffd1b = t756;
    *(uint8_t*)0x7fff001ffd1a = t757;
    *(uint8_t*)0x7fff001ffd19 = t758;
    *(uint8_t*)0x7fff001ffd18 = t759;
    *(uint8_t*)0x7fff001ffd17 = t752;
    *(uint8_t*)0x7fff001ffd16 = t753;
    *(uint8_t*)0x7fff001ffd15 = t754;
    *(uint8_t*)0x7fff001ffd14 = t755;
    *(uint8_t*)0x7fff001ffd13 = t756;
    *(uint8_t*)0x7fff001ffd12 = t757;
    *(uint8_t*)0x7fff001ffd11 = t758;
    *(uint128_t*)0x7fff001ffd10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffd2f = t752;
    *(uint8_t*)0x7fff001ffd2e = t753;
    *(uint8_t*)0x7fff001ffd2d = t754;
    *(uint8_t*)0x7fff001ffd2c = t755;
    *(uint8_t*)0x7fff001ffd2b = t756;
    *(uint8_t*)0x7fff001ffd2a = t757;
    *(uint8_t*)0x7fff001ffd29 = t758;
    *(uint8_t*)0x7fff001ffd28 = t759;
    *(uint8_t*)0x7fff001ffd27 = t752;
    *(uint8_t*)0x7fff001ffd26 = t753;
    *(uint8_t*)0x7fff001ffd25 = t754;
    *(uint8_t*)0x7fff001ffd24 = t755;
    *(uint8_t*)0x7fff001ffd23 = t756;
    *(uint8_t*)0x7fff001ffd22 = t757;
    *(uint8_t*)0x7fff001ffd21 = t758;
    *(uint128_t*)0x7fff001ffd20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffd3f = t752;
    *(uint8_t*)0x7fff001ffd3e = t753;
    *(uint8_t*)0x7fff001ffd3d = t754;
    *(uint8_t*)0x7fff001ffd3c = t755;
    *(uint8_t*)0x7fff001ffd3b = t756;
    *(uint8_t*)0x7fff001ffd3a = t757;
    *(uint8_t*)0x7fff001ffd39 = t758;
    *(uint8_t*)0x7fff001ffd38 = t759;
    *(uint8_t*)0x7fff001ffd37 = t752;
    *(uint8_t*)0x7fff001ffd36 = t753;
    *(uint8_t*)0x7fff001ffd35 = t754;
    *(uint8_t*)0x7fff001ffd34 = t755;
    *(uint8_t*)0x7fff001ffd33 = t756;
    *(uint8_t*)0x7fff001ffd32 = t757;
    *(uint8_t*)0x7fff001ffd31 = t758;
    *(uint128_t*)0x7fff001ffd30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffd4f = t752;
    *(uint8_t*)0x7fff001ffd4e = t753;
    *(uint8_t*)0x7fff001ffd4d = t754;
    *(uint8_t*)0x7fff001ffd4c = t755;
    *(uint8_t*)0x7fff001ffd4b = t756;
    *(uint8_t*)0x7fff001ffd4a = t757;
    *(uint8_t*)0x7fff001ffd49 = t758;
    *(uint8_t*)0x7fff001ffd48 = t759;
    *(uint8_t*)0x7fff001ffd47 = t752;
    *(uint8_t*)0x7fff001ffd46 = t753;
    *(uint8_t*)0x7fff001ffd45 = t754;
    *(uint8_t*)0x7fff001ffd44 = t755;
    *(uint8_t*)0x7fff001ffd43 = t756;
    *(uint8_t*)0x7fff001ffd42 = t757;
    *(uint8_t*)0x7fff001ffd41 = t758;
    *(uint128_t*)0x7fff001ffd40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffd5f = t752;
    *(uint8_t*)0x7fff001ffd5e = t753;
    *(uint8_t*)0x7fff001ffd5d = t754;
    *(uint8_t*)0x7fff001ffd5c = t755;
    *(uint8_t*)0x7fff001ffd5b = t756;
    *(uint8_t*)0x7fff001ffd5a = t757;
    *(uint8_t*)0x7fff001ffd59 = t758;
    *(uint8_t*)0x7fff001ffd58 = t759;
    *(uint8_t*)0x7fff001ffd57 = t752;
    *(uint8_t*)0x7fff001ffd56 = t753;
    *(uint8_t*)0x7fff001ffd55 = t754;
    *(uint8_t*)0x7fff001ffd54 = t755;
    *(uint8_t*)0x7fff001ffd53 = t756;
    *(uint8_t*)0x7fff001ffd52 = t757;
    *(uint8_t*)0x7fff001ffd51 = t758;
    *(uint128_t*)0x7fff001ffd50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t220;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffd6f = t752;
    *(uint8_t*)0x7fff001ffd6e = t753;
    *(uint8_t*)0x7fff001ffd6d = t754;
    *(uint8_t*)0x7fff001ffd6c = t755;
    *(uint8_t*)0x7fff001ffd6b = t756;
    *(uint8_t*)0x7fff001ffd6a = t757;
    *(uint8_t*)0x7fff001ffd69 = t758;
    *(uint8_t*)0x7fff001ffd68 = t759;
    *(uint8_t*)0x7fff001ffd67 = t752;
    *(uint8_t*)0x7fff001ffd66 = t753;
    *(uint8_t*)0x7fff001ffd65 = t754;
    *(uint8_t*)0x7fff001ffd64 = t755;
    *(uint8_t*)0x7fff001ffd63 = t756;
    *(uint8_t*)0x7fff001ffd62 = t757;
    *(uint8_t*)0x7fff001ffd61 = t758;
    *(uint128_t*)0x7fff001ffd60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffd7f = t752;
    *(uint8_t*)0x7fff001ffd7e = t753;
    *(uint8_t*)0x7fff001ffd7d = t754;
    *(uint8_t*)0x7fff001ffd7c = t755;
    *(uint8_t*)0x7fff001ffd7b = t756;
    *(uint8_t*)0x7fff001ffd7a = t757;
    *(uint8_t*)0x7fff001ffd79 = t758;
    *(uint8_t*)0x7fff001ffd78 = t759;
    *(uint8_t*)0x7fff001ffd77 = t752;
    *(uint8_t*)0x7fff001ffd76 = t753;
    *(uint8_t*)0x7fff001ffd75 = t754;
    *(uint8_t*)0x7fff001ffd74 = t755;
    *(uint8_t*)0x7fff001ffd73 = t756;
    *(uint8_t*)0x7fff001ffd72 = t757;
    *(uint8_t*)0x7fff001ffd71 = t758;
    *(uint128_t*)0x7fff001ffd70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd8f = t752;
    *(uint8_t*)0x7fff001ffd8e = t753;
    *(uint8_t*)0x7fff001ffd8d = t754;
    *(uint8_t*)0x7fff001ffd8c = t755;
    *(uint8_t*)0x7fff001ffd8b = t756;
    *(uint8_t*)0x7fff001ffd8a = t757;
    *(uint8_t*)0x7fff001ffd89 = t758;
    *(uint8_t*)0x7fff001ffd88 = t759;
    *(uint8_t*)0x7fff001ffd87 = t752;
    *(uint8_t*)0x7fff001ffd86 = t753;
    *(uint8_t*)0x7fff001ffd85 = t754;
    *(uint8_t*)0x7fff001ffd84 = t755;
    *(uint8_t*)0x7fff001ffd83 = t756;
    *(uint8_t*)0x7fff001ffd82 = t757;
    *(uint8_t*)0x7fff001ffd81 = t758;
    *(uint128_t*)0x7fff001ffd80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffd9f = t752;
    *(uint8_t*)0x7fff001ffd9e = t753;
    *(uint8_t*)0x7fff001ffd9d = t754;
    *(uint8_t*)0x7fff001ffd9c = t755;
    *(uint8_t*)0x7fff001ffd9b = t756;
    *(uint8_t*)0x7fff001ffd9a = t757;
    *(uint8_t*)0x7fff001ffd99 = t758;
    *(uint8_t*)0x7fff001ffd98 = t759;
    *(uint8_t*)0x7fff001ffd97 = t752;
    *(uint8_t*)0x7fff001ffd96 = t753;
    *(uint8_t*)0x7fff001ffd95 = t754;
    *(uint8_t*)0x7fff001ffd94 = t755;
    *(uint8_t*)0x7fff001ffd93 = t756;
    *(uint8_t*)0x7fff001ffd92 = t757;
    *(uint8_t*)0x7fff001ffd91 = t758;
    *(uint128_t*)0x7fff001ffd90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffdaf = t752;
    *(uint8_t*)0x7fff001ffdae = t753;
    *(uint8_t*)0x7fff001ffdad = t754;
    *(uint8_t*)0x7fff001ffdac = t755;
    *(uint8_t*)0x7fff001ffdab = t756;
    *(uint8_t*)0x7fff001ffdaa = t757;
    *(uint8_t*)0x7fff001ffda9 = t758;
    *(uint8_t*)0x7fff001ffda8 = t759;
    *(uint8_t*)0x7fff001ffda7 = t752;
    *(uint8_t*)0x7fff001ffda6 = t753;
    *(uint8_t*)0x7fff001ffda5 = t754;
    *(uint8_t*)0x7fff001ffda4 = t755;
    *(uint8_t*)0x7fff001ffda3 = t756;
    *(uint8_t*)0x7fff001ffda2 = t757;
    *(uint8_t*)0x7fff001ffda1 = t758;
    *(uint128_t*)0x7fff001ffda0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffdbf = t752;
    *(uint8_t*)0x7fff001ffdbe = t753;
    *(uint8_t*)0x7fff001ffdbd = t754;
    *(uint8_t*)0x7fff001ffdbc = t755;
    *(uint8_t*)0x7fff001ffdbb = t756;
    *(uint8_t*)0x7fff001ffdba = t757;
    *(uint8_t*)0x7fff001ffdb9 = t758;
    *(uint8_t*)0x7fff001ffdb8 = t759;
    *(uint8_t*)0x7fff001ffdb7 = t752;
    *(uint8_t*)0x7fff001ffdb6 = t753;
    *(uint8_t*)0x7fff001ffdb5 = t754;
    *(uint8_t*)0x7fff001ffdb4 = t755;
    *(uint8_t*)0x7fff001ffdb3 = t756;
    *(uint8_t*)0x7fff001ffdb2 = t757;
    *(uint8_t*)0x7fff001ffdb1 = t758;
    *(uint128_t*)0x7fff001ffdb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffdcf = t752;
    *(uint8_t*)0x7fff001ffdce = t753;
    *(uint8_t*)0x7fff001ffdcd = t754;
    *(uint8_t*)0x7fff001ffdcc = t755;
    *(uint8_t*)0x7fff001ffdcb = t756;
    *(uint8_t*)0x7fff001ffdca = t757;
    *(uint8_t*)0x7fff001ffdc9 = t758;
    *(uint8_t*)0x7fff001ffdc8 = t759;
    *(uint8_t*)0x7fff001ffdc7 = t752;
    *(uint8_t*)0x7fff001ffdc6 = t753;
    *(uint8_t*)0x7fff001ffdc5 = t754;
    *(uint8_t*)0x7fff001ffdc4 = t755;
    *(uint8_t*)0x7fff001ffdc3 = t756;
    *(uint8_t*)0x7fff001ffdc2 = t757;
    *(uint8_t*)0x7fff001ffdc1 = t758;
    *(uint128_t*)0x7fff001ffdc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffddf = t752;
    *(uint8_t*)0x7fff001ffdde = t753;
    *(uint8_t*)0x7fff001ffddd = t754;
    *(uint8_t*)0x7fff001ffddc = t755;
    *(uint8_t*)0x7fff001ffddb = t756;
    *(uint8_t*)0x7fff001ffdda = t757;
    *(uint8_t*)0x7fff001ffdd9 = t758;
    *(uint8_t*)0x7fff001ffdd8 = t759;
    *(uint8_t*)0x7fff001ffdd7 = t752;
    *(uint8_t*)0x7fff001ffdd6 = t753;
    *(uint8_t*)0x7fff001ffdd5 = t754;
    *(uint8_t*)0x7fff001ffdd4 = t755;
    *(uint8_t*)0x7fff001ffdd3 = t756;
    *(uint8_t*)0x7fff001ffdd2 = t757;
    *(uint8_t*)0x7fff001ffdd1 = t758;
    *(uint128_t*)0x7fff001ffdd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t222;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffdef = t752;
    *(uint8_t*)0x7fff001ffdee = t753;
    *(uint8_t*)0x7fff001ffded = t754;
    *(uint8_t*)0x7fff001ffdec = t755;
    *(uint8_t*)0x7fff001ffdeb = t756;
    *(uint8_t*)0x7fff001ffdea = t757;
    *(uint8_t*)0x7fff001ffde9 = t758;
    *(uint8_t*)0x7fff001ffde8 = t759;
    *(uint8_t*)0x7fff001ffde7 = t752;
    *(uint8_t*)0x7fff001ffde6 = t753;
    *(uint8_t*)0x7fff001ffde5 = t754;
    *(uint8_t*)0x7fff001ffde4 = t755;
    *(uint8_t*)0x7fff001ffde3 = t756;
    *(uint8_t*)0x7fff001ffde2 = t757;
    *(uint8_t*)0x7fff001ffde1 = t758;
    *(uint128_t*)0x7fff001ffde0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffdff = t752;
    *(uint8_t*)0x7fff001ffdfe = t753;
    *(uint8_t*)0x7fff001ffdfd = t754;
    *(uint8_t*)0x7fff001ffdfc = t755;
    *(uint8_t*)0x7fff001ffdfb = t756;
    *(uint8_t*)0x7fff001ffdfa = t757;
    *(uint8_t*)0x7fff001ffdf9 = t758;
    *(uint8_t*)0x7fff001ffdf8 = t759;
    *(uint8_t*)0x7fff001ffdf7 = t752;
    *(uint8_t*)0x7fff001ffdf6 = t753;
    *(uint8_t*)0x7fff001ffdf5 = t754;
    *(uint8_t*)0x7fff001ffdf4 = t755;
    *(uint8_t*)0x7fff001ffdf3 = t756;
    *(uint8_t*)0x7fff001ffdf2 = t757;
    *(uint8_t*)0x7fff001ffdf1 = t758;
    *(uint128_t*)0x7fff001ffdf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe0f = t752;
    *(uint8_t*)0x7fff001ffe0e = t753;
    *(uint8_t*)0x7fff001ffe0d = t754;
    *(uint8_t*)0x7fff001ffe0c = t755;
    *(uint8_t*)0x7fff001ffe0b = t756;
    *(uint8_t*)0x7fff001ffe0a = t757;
    *(uint8_t*)0x7fff001ffe09 = t758;
    *(uint8_t*)0x7fff001ffe08 = t759;
    *(uint8_t*)0x7fff001ffe07 = t752;
    *(uint8_t*)0x7fff001ffe06 = t753;
    *(uint8_t*)0x7fff001ffe05 = t754;
    *(uint8_t*)0x7fff001ffe04 = t755;
    *(uint8_t*)0x7fff001ffe03 = t756;
    *(uint8_t*)0x7fff001ffe02 = t757;
    *(uint8_t*)0x7fff001ffe01 = t758;
    *(uint128_t*)0x7fff001ffe00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffe1f = t752;
    *(uint8_t*)0x7fff001ffe1e = t753;
    *(uint8_t*)0x7fff001ffe1d = t754;
    *(uint8_t*)0x7fff001ffe1c = t755;
    *(uint8_t*)0x7fff001ffe1b = t756;
    *(uint8_t*)0x7fff001ffe1a = t757;
    *(uint8_t*)0x7fff001ffe19 = t758;
    *(uint8_t*)0x7fff001ffe18 = t759;
    *(uint8_t*)0x7fff001ffe17 = t752;
    *(uint8_t*)0x7fff001ffe16 = t753;
    *(uint8_t*)0x7fff001ffe15 = t754;
    *(uint8_t*)0x7fff001ffe14 = t755;
    *(uint8_t*)0x7fff001ffe13 = t756;
    *(uint8_t*)0x7fff001ffe12 = t757;
    *(uint8_t*)0x7fff001ffe11 = t758;
    *(uint128_t*)0x7fff001ffe10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffe2f = t752;
    *(uint8_t*)0x7fff001ffe2e = t753;
    *(uint8_t*)0x7fff001ffe2d = t754;
    *(uint8_t*)0x7fff001ffe2c = t755;
    *(uint8_t*)0x7fff001ffe2b = t756;
    *(uint8_t*)0x7fff001ffe2a = t757;
    *(uint8_t*)0x7fff001ffe29 = t758;
    *(uint8_t*)0x7fff001ffe28 = t759;
    *(uint8_t*)0x7fff001ffe27 = t752;
    *(uint8_t*)0x7fff001ffe26 = t753;
    *(uint8_t*)0x7fff001ffe25 = t754;
    *(uint8_t*)0x7fff001ffe24 = t755;
    *(uint8_t*)0x7fff001ffe23 = t756;
    *(uint8_t*)0x7fff001ffe22 = t757;
    *(uint8_t*)0x7fff001ffe21 = t758;
    *(uint128_t*)0x7fff001ffe20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffe3f = t752;
    *(uint8_t*)0x7fff001ffe3e = t753;
    *(uint8_t*)0x7fff001ffe3d = t754;
    *(uint8_t*)0x7fff001ffe3c = t755;
    *(uint8_t*)0x7fff001ffe3b = t756;
    *(uint8_t*)0x7fff001ffe3a = t757;
    *(uint8_t*)0x7fff001ffe39 = t758;
    *(uint8_t*)0x7fff001ffe38 = t759;
    *(uint8_t*)0x7fff001ffe37 = t752;
    *(uint8_t*)0x7fff001ffe36 = t753;
    *(uint8_t*)0x7fff001ffe35 = t754;
    *(uint8_t*)0x7fff001ffe34 = t755;
    *(uint8_t*)0x7fff001ffe33 = t756;
    *(uint8_t*)0x7fff001ffe32 = t757;
    *(uint8_t*)0x7fff001ffe31 = t758;
    *(uint128_t*)0x7fff001ffe30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffe4f = t752;
    *(uint8_t*)0x7fff001ffe4e = t753;
    *(uint8_t*)0x7fff001ffe4d = t754;
    *(uint8_t*)0x7fff001ffe4c = t755;
    *(uint8_t*)0x7fff001ffe4b = t756;
    *(uint8_t*)0x7fff001ffe4a = t757;
    *(uint8_t*)0x7fff001ffe49 = t758;
    *(uint8_t*)0x7fff001ffe48 = t759;
    *(uint8_t*)0x7fff001ffe47 = t752;
    *(uint8_t*)0x7fff001ffe46 = t753;
    *(uint8_t*)0x7fff001ffe45 = t754;
    *(uint8_t*)0x7fff001ffe44 = t755;
    *(uint8_t*)0x7fff001ffe43 = t756;
    *(uint8_t*)0x7fff001ffe42 = t757;
    *(uint8_t*)0x7fff001ffe41 = t758;
    *(uint128_t*)0x7fff001ffe40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffe5f = t752;
    *(uint8_t*)0x7fff001ffe5e = t753;
    *(uint8_t*)0x7fff001ffe5d = t754;
    *(uint8_t*)0x7fff001ffe5c = t755;
    *(uint8_t*)0x7fff001ffe5b = t756;
    *(uint8_t*)0x7fff001ffe5a = t757;
    *(uint8_t*)0x7fff001ffe59 = t758;
    *(uint8_t*)0x7fff001ffe58 = t759;
    *(uint8_t*)0x7fff001ffe57 = t752;
    *(uint8_t*)0x7fff001ffe56 = t753;
    *(uint8_t*)0x7fff001ffe55 = t754;
    *(uint8_t*)0x7fff001ffe54 = t755;
    *(uint8_t*)0x7fff001ffe53 = t756;
    *(uint8_t*)0x7fff001ffe52 = t757;
    *(uint8_t*)0x7fff001ffe51 = t758;
    *(uint128_t*)0x7fff001ffe50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t224;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffe6f = t752;
    *(uint8_t*)0x7fff001ffe6e = t753;
    *(uint8_t*)0x7fff001ffe6d = t754;
    *(uint8_t*)0x7fff001ffe6c = t755;
    *(uint8_t*)0x7fff001ffe6b = t756;
    *(uint8_t*)0x7fff001ffe6a = t757;
    *(uint8_t*)0x7fff001ffe69 = t758;
    *(uint8_t*)0x7fff001ffe68 = t759;
    *(uint8_t*)0x7fff001ffe67 = t752;
    *(uint8_t*)0x7fff001ffe66 = t753;
    *(uint8_t*)0x7fff001ffe65 = t754;
    *(uint8_t*)0x7fff001ffe64 = t755;
    *(uint8_t*)0x7fff001ffe63 = t756;
    *(uint8_t*)0x7fff001ffe62 = t757;
    *(uint8_t*)0x7fff001ffe61 = t758;
    *(uint128_t*)0x7fff001ffe60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe7f = t752;
    *(uint8_t*)0x7fff001ffe7e = t753;
    *(uint8_t*)0x7fff001ffe7d = t754;
    *(uint8_t*)0x7fff001ffe7c = t755;
    *(uint8_t*)0x7fff001ffe7b = t756;
    *(uint8_t*)0x7fff001ffe7a = t757;
    *(uint8_t*)0x7fff001ffe79 = t758;
    *(uint8_t*)0x7fff001ffe78 = t759;
    *(uint8_t*)0x7fff001ffe77 = t752;
    *(uint8_t*)0x7fff001ffe76 = t753;
    *(uint8_t*)0x7fff001ffe75 = t754;
    *(uint8_t*)0x7fff001ffe74 = t755;
    *(uint8_t*)0x7fff001ffe73 = t756;
    *(uint8_t*)0x7fff001ffe72 = t757;
    *(uint8_t*)0x7fff001ffe71 = t758;
    *(uint128_t*)0x7fff001ffe70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe8f = t752;
    *(uint8_t*)0x7fff001ffe8e = t753;
    *(uint8_t*)0x7fff001ffe8d = t754;
    *(uint8_t*)0x7fff001ffe8c = t755;
    *(uint8_t*)0x7fff001ffe8b = t756;
    *(uint8_t*)0x7fff001ffe8a = t757;
    *(uint8_t*)0x7fff001ffe89 = t758;
    *(uint8_t*)0x7fff001ffe88 = t759;
    *(uint8_t*)0x7fff001ffe87 = t752;
    *(uint8_t*)0x7fff001ffe86 = t753;
    *(uint8_t*)0x7fff001ffe85 = t754;
    *(uint8_t*)0x7fff001ffe84 = t755;
    *(uint8_t*)0x7fff001ffe83 = t756;
    *(uint8_t*)0x7fff001ffe82 = t757;
    *(uint8_t*)0x7fff001ffe81 = t758;
    *(uint128_t*)0x7fff001ffe80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffe9f = t752;
    *(uint8_t*)0x7fff001ffe9e = t753;
    *(uint8_t*)0x7fff001ffe9d = t754;
    *(uint8_t*)0x7fff001ffe9c = t755;
    *(uint8_t*)0x7fff001ffe9b = t756;
    *(uint8_t*)0x7fff001ffe9a = t757;
    *(uint8_t*)0x7fff001ffe99 = t758;
    *(uint8_t*)0x7fff001ffe98 = t759;
    *(uint8_t*)0x7fff001ffe97 = t752;
    *(uint8_t*)0x7fff001ffe96 = t753;
    *(uint8_t*)0x7fff001ffe95 = t754;
    *(uint8_t*)0x7fff001ffe94 = t755;
    *(uint8_t*)0x7fff001ffe93 = t756;
    *(uint8_t*)0x7fff001ffe92 = t757;
    *(uint8_t*)0x7fff001ffe91 = t758;
    *(uint128_t*)0x7fff001ffe90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffeaf = t752;
    *(uint8_t*)0x7fff001ffeae = t753;
    *(uint8_t*)0x7fff001ffead = t754;
    *(uint8_t*)0x7fff001ffeac = t755;
    *(uint8_t*)0x7fff001ffeab = t756;
    *(uint8_t*)0x7fff001ffeaa = t757;
    *(uint8_t*)0x7fff001ffea9 = t758;
    *(uint8_t*)0x7fff001ffea8 = t759;
    *(uint8_t*)0x7fff001ffea7 = t752;
    *(uint8_t*)0x7fff001ffea6 = t753;
    *(uint8_t*)0x7fff001ffea5 = t754;
    *(uint8_t*)0x7fff001ffea4 = t755;
    *(uint8_t*)0x7fff001ffea3 = t756;
    *(uint8_t*)0x7fff001ffea2 = t757;
    *(uint8_t*)0x7fff001ffea1 = t758;
    *(uint128_t*)0x7fff001ffea0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffebf = t752;
    *(uint8_t*)0x7fff001ffebe = t753;
    *(uint8_t*)0x7fff001ffebd = t754;
    *(uint8_t*)0x7fff001ffebc = t755;
    *(uint8_t*)0x7fff001ffebb = t756;
    *(uint8_t*)0x7fff001ffeba = t757;
    *(uint8_t*)0x7fff001ffeb9 = t758;
    *(uint8_t*)0x7fff001ffeb8 = t759;
    *(uint8_t*)0x7fff001ffeb7 = t752;
    *(uint8_t*)0x7fff001ffeb6 = t753;
    *(uint8_t*)0x7fff001ffeb5 = t754;
    *(uint8_t*)0x7fff001ffeb4 = t755;
    *(uint8_t*)0x7fff001ffeb3 = t756;
    *(uint8_t*)0x7fff001ffeb2 = t757;
    *(uint8_t*)0x7fff001ffeb1 = t758;
    *(uint128_t*)0x7fff001ffeb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffecf = t752;
    *(uint8_t*)0x7fff001ffece = t753;
    *(uint8_t*)0x7fff001ffecd = t754;
    *(uint8_t*)0x7fff001ffecc = t755;
    *(uint8_t*)0x7fff001ffecb = t756;
    *(uint8_t*)0x7fff001ffeca = t757;
    *(uint8_t*)0x7fff001ffec9 = t758;
    *(uint8_t*)0x7fff001ffec8 = t759;
    *(uint8_t*)0x7fff001ffec7 = t752;
    *(uint8_t*)0x7fff001ffec6 = t753;
    *(uint8_t*)0x7fff001ffec5 = t754;
    *(uint8_t*)0x7fff001ffec4 = t755;
    *(uint8_t*)0x7fff001ffec3 = t756;
    *(uint8_t*)0x7fff001ffec2 = t757;
    *(uint8_t*)0x7fff001ffec1 = t758;
    *(uint128_t*)0x7fff001ffec0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffedf = t752;
    *(uint8_t*)0x7fff001ffede = t753;
    *(uint8_t*)0x7fff001ffedd = t754;
    *(uint8_t*)0x7fff001ffedc = t755;
    *(uint8_t*)0x7fff001ffedb = t756;
    *(uint8_t*)0x7fff001ffeda = t757;
    *(uint8_t*)0x7fff001ffed9 = t758;
    *(uint8_t*)0x7fff001ffed8 = t759;
    *(uint8_t*)0x7fff001ffed7 = t752;
    *(uint8_t*)0x7fff001ffed6 = t753;
    *(uint8_t*)0x7fff001ffed5 = t754;
    *(uint8_t*)0x7fff001ffed4 = t755;
    *(uint8_t*)0x7fff001ffed3 = t756;
    *(uint8_t*)0x7fff001ffed2 = t757;
    *(uint8_t*)0x7fff001ffed1 = t758;
    *(uint128_t*)0x7fff001ffed0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t226;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffeef = t752;
    *(uint8_t*)0x7fff001ffeee = t753;
    *(uint8_t*)0x7fff001ffeed = t754;
    *(uint8_t*)0x7fff001ffeec = t755;
    *(uint8_t*)0x7fff001ffeeb = t756;
    *(uint8_t*)0x7fff001ffeea = t757;
    *(uint8_t*)0x7fff001ffee9 = t758;
    *(uint8_t*)0x7fff001ffee8 = t759;
    *(uint8_t*)0x7fff001ffee7 = t752;
    *(uint8_t*)0x7fff001ffee6 = t753;
    *(uint8_t*)0x7fff001ffee5 = t754;
    *(uint8_t*)0x7fff001ffee4 = t755;
    *(uint8_t*)0x7fff001ffee3 = t756;
    *(uint8_t*)0x7fff001ffee2 = t757;
    *(uint8_t*)0x7fff001ffee1 = t758;
    *(uint128_t*)0x7fff001ffee0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffeff = t752;
    *(uint8_t*)0x7fff001ffefe = t753;
    *(uint8_t*)0x7fff001ffefd = t754;
    *(uint8_t*)0x7fff001ffefc = t755;
    *(uint8_t*)0x7fff001ffefb = t756;
    *(uint8_t*)0x7fff001ffefa = t757;
    *(uint8_t*)0x7fff001ffef9 = t758;
    *(uint8_t*)0x7fff001ffef8 = t759;
    *(uint8_t*)0x7fff001ffef7 = t752;
    *(uint8_t*)0x7fff001ffef6 = t753;
    *(uint8_t*)0x7fff001ffef5 = t754;
    *(uint8_t*)0x7fff001ffef4 = t755;
    *(uint8_t*)0x7fff001ffef3 = t756;
    *(uint8_t*)0x7fff001ffef2 = t757;
    *(uint8_t*)0x7fff001ffef1 = t758;
    *(uint128_t*)0x7fff001ffef0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff0f = t752;
    *(uint8_t*)0x7fff001fff0e = t753;
    *(uint8_t*)0x7fff001fff0d = t754;
    *(uint8_t*)0x7fff001fff0c = t755;
    *(uint8_t*)0x7fff001fff0b = t756;
    *(uint8_t*)0x7fff001fff0a = t757;
    *(uint8_t*)0x7fff001fff09 = t758;
    *(uint8_t*)0x7fff001fff08 = t759;
    *(uint8_t*)0x7fff001fff07 = t752;
    *(uint8_t*)0x7fff001fff06 = t753;
    *(uint8_t*)0x7fff001fff05 = t754;
    *(uint8_t*)0x7fff001fff04 = t755;
    *(uint8_t*)0x7fff001fff03 = t756;
    *(uint8_t*)0x7fff001fff02 = t757;
    *(uint8_t*)0x7fff001fff01 = t758;
    *(uint128_t*)0x7fff001fff00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fff1f = t752;
    *(uint8_t*)0x7fff001fff1e = t753;
    *(uint8_t*)0x7fff001fff1d = t754;
    *(uint8_t*)0x7fff001fff1c = t755;
    *(uint8_t*)0x7fff001fff1b = t756;
    *(uint8_t*)0x7fff001fff1a = t757;
    *(uint8_t*)0x7fff001fff19 = t758;
    *(uint8_t*)0x7fff001fff18 = t759;
    *(uint8_t*)0x7fff001fff17 = t752;
    *(uint8_t*)0x7fff001fff16 = t753;
    *(uint8_t*)0x7fff001fff15 = t754;
    *(uint8_t*)0x7fff001fff14 = t755;
    *(uint8_t*)0x7fff001fff13 = t756;
    *(uint8_t*)0x7fff001fff12 = t757;
    *(uint8_t*)0x7fff001fff11 = t758;
    *(uint128_t*)0x7fff001fff10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fff2f = t752;
    *(uint8_t*)0x7fff001fff2e = t753;
    *(uint8_t*)0x7fff001fff2d = t754;
    *(uint8_t*)0x7fff001fff2c = t755;
    *(uint8_t*)0x7fff001fff2b = t756;
    *(uint8_t*)0x7fff001fff2a = t757;
    *(uint8_t*)0x7fff001fff29 = t758;
    *(uint8_t*)0x7fff001fff28 = t759;
    *(uint8_t*)0x7fff001fff27 = t752;
    *(uint8_t*)0x7fff001fff26 = t753;
    *(uint8_t*)0x7fff001fff25 = t754;
    *(uint8_t*)0x7fff001fff24 = t755;
    *(uint8_t*)0x7fff001fff23 = t756;
    *(uint8_t*)0x7fff001fff22 = t757;
    *(uint8_t*)0x7fff001fff21 = t758;
    *(uint128_t*)0x7fff001fff20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fff3f = t752;
    *(uint8_t*)0x7fff001fff3e = t753;
    *(uint8_t*)0x7fff001fff3d = t754;
    *(uint8_t*)0x7fff001fff3c = t755;
    *(uint8_t*)0x7fff001fff3b = t756;
    *(uint8_t*)0x7fff001fff3a = t757;
    *(uint8_t*)0x7fff001fff39 = t758;
    *(uint8_t*)0x7fff001fff38 = t759;
    *(uint8_t*)0x7fff001fff37 = t752;
    *(uint8_t*)0x7fff001fff36 = t753;
    *(uint8_t*)0x7fff001fff35 = t754;
    *(uint8_t*)0x7fff001fff34 = t755;
    *(uint8_t*)0x7fff001fff33 = t756;
    *(uint8_t*)0x7fff001fff32 = t757;
    *(uint8_t*)0x7fff001fff31 = t758;
    *(uint128_t*)0x7fff001fff30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fff4f = t752;
    *(uint8_t*)0x7fff001fff4e = t753;
    *(uint8_t*)0x7fff001fff4d = t754;
    *(uint8_t*)0x7fff001fff4c = t755;
    *(uint8_t*)0x7fff001fff4b = t756;
    *(uint8_t*)0x7fff001fff4a = t757;
    *(uint8_t*)0x7fff001fff49 = t758;
    *(uint8_t*)0x7fff001fff48 = t759;
    *(uint8_t*)0x7fff001fff47 = t752;
    *(uint8_t*)0x7fff001fff46 = t753;
    *(uint8_t*)0x7fff001fff45 = t754;
    *(uint8_t*)0x7fff001fff44 = t755;
    *(uint8_t*)0x7fff001fff43 = t756;
    *(uint8_t*)0x7fff001fff42 = t757;
    *(uint8_t*)0x7fff001fff41 = t758;
    *(uint128_t*)0x7fff001fff40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fff5f = t752;
    *(uint8_t*)0x7fff001fff5e = t753;
    *(uint8_t*)0x7fff001fff5d = t754;
    *(uint8_t*)0x7fff001fff5c = t755;
    *(uint8_t*)0x7fff001fff5b = t756;
    *(uint8_t*)0x7fff001fff5a = t757;
    *(uint8_t*)0x7fff001fff59 = t758;
    *(uint8_t*)0x7fff001fff58 = t759;
    *(uint8_t*)0x7fff001fff57 = t752;
    *(uint8_t*)0x7fff001fff56 = t753;
    *(uint8_t*)0x7fff001fff55 = t754;
    *(uint8_t*)0x7fff001fff54 = t755;
    *(uint8_t*)0x7fff001fff53 = t756;
    *(uint8_t*)0x7fff001fff52 = t757;
    *(uint8_t*)0x7fff001fff51 = t758;
    *(uint128_t*)0x7fff001fff50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t228;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fff6f = t752;
    *(uint8_t*)0x7fff001fff6e = t753;
    *(uint8_t*)0x7fff001fff6d = t754;
    *(uint8_t*)0x7fff001fff6c = t755;
    *(uint8_t*)0x7fff001fff6b = t756;
    *(uint8_t*)0x7fff001fff6a = t757;
    *(uint8_t*)0x7fff001fff69 = t758;
    *(uint8_t*)0x7fff001fff68 = t759;
    *(uint8_t*)0x7fff001fff67 = t752;
    *(uint8_t*)0x7fff001fff66 = t753;
    *(uint8_t*)0x7fff001fff65 = t754;
    *(uint8_t*)0x7fff001fff64 = t755;
    *(uint8_t*)0x7fff001fff63 = t756;
    *(uint8_t*)0x7fff001fff62 = t757;
    *(uint8_t*)0x7fff001fff61 = t758;
    *(uint128_t*)0x7fff001fff60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fff7f = t752;
    *(uint8_t*)0x7fff001fff7e = t753;
    *(uint8_t*)0x7fff001fff7d = t754;
    *(uint8_t*)0x7fff001fff7c = t755;
    *(uint8_t*)0x7fff001fff7b = t756;
    *(uint8_t*)0x7fff001fff7a = t757;
    *(uint8_t*)0x7fff001fff79 = t758;
    *(uint8_t*)0x7fff001fff78 = t759;
    *(uint8_t*)0x7fff001fff77 = t752;
    *(uint8_t*)0x7fff001fff76 = t753;
    *(uint8_t*)0x7fff001fff75 = t754;
    *(uint8_t*)0x7fff001fff74 = t755;
    *(uint8_t*)0x7fff001fff73 = t756;
    *(uint8_t*)0x7fff001fff72 = t757;
    *(uint8_t*)0x7fff001fff71 = t758;
    *(uint128_t*)0x7fff001fff70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff8f = t752;
    *(uint8_t*)0x7fff001fff8e = t753;
    *(uint8_t*)0x7fff001fff8d = t754;
    *(uint8_t*)0x7fff001fff8c = t755;
    *(uint8_t*)0x7fff001fff8b = t756;
    *(uint8_t*)0x7fff001fff8a = t757;
    *(uint8_t*)0x7fff001fff89 = t758;
    *(uint8_t*)0x7fff001fff88 = t759;
    *(uint8_t*)0x7fff001fff87 = t752;
    *(uint8_t*)0x7fff001fff86 = t753;
    *(uint8_t*)0x7fff001fff85 = t754;
    *(uint8_t*)0x7fff001fff84 = t755;
    *(uint8_t*)0x7fff001fff83 = t756;
    *(uint8_t*)0x7fff001fff82 = t757;
    *(uint8_t*)0x7fff001fff81 = t758;
    *(uint128_t*)0x7fff001fff80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fff9f = t752;
    *(uint8_t*)0x7fff001fff9e = t753;
    *(uint8_t*)0x7fff001fff9d = t754;
    *(uint8_t*)0x7fff001fff9c = t755;
    *(uint8_t*)0x7fff001fff9b = t756;
    *(uint8_t*)0x7fff001fff9a = t757;
    *(uint8_t*)0x7fff001fff99 = t758;
    *(uint8_t*)0x7fff001fff98 = t759;
    *(uint8_t*)0x7fff001fff97 = t752;
    *(uint8_t*)0x7fff001fff96 = t753;
    *(uint8_t*)0x7fff001fff95 = t754;
    *(uint8_t*)0x7fff001fff94 = t755;
    *(uint8_t*)0x7fff001fff93 = t756;
    *(uint8_t*)0x7fff001fff92 = t757;
    *(uint8_t*)0x7fff001fff91 = t758;
    *(uint128_t*)0x7fff001fff90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fffaf = t752;
    *(uint8_t*)0x7fff001fffae = t753;
    *(uint8_t*)0x7fff001fffad = t754;
    *(uint8_t*)0x7fff001fffac = t755;
    *(uint8_t*)0x7fff001fffab = t756;
    *(uint8_t*)0x7fff001fffaa = t757;
    *(uint8_t*)0x7fff001fffa9 = t758;
    *(uint8_t*)0x7fff001fffa8 = t759;
    *(uint8_t*)0x7fff001fffa7 = t752;
    *(uint8_t*)0x7fff001fffa6 = t753;
    *(uint8_t*)0x7fff001fffa5 = t754;
    *(uint8_t*)0x7fff001fffa4 = t755;
    *(uint8_t*)0x7fff001fffa3 = t756;
    *(uint8_t*)0x7fff001fffa2 = t757;
    *(uint8_t*)0x7fff001fffa1 = t758;
    *(uint128_t*)0x7fff001fffa0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fffbf = t752;
    *(uint8_t*)0x7fff001fffbe = t753;
    *(uint8_t*)0x7fff001fffbd = t754;
    *(uint8_t*)0x7fff001fffbc = t755;
    *(uint8_t*)0x7fff001fffbb = t756;
    *(uint8_t*)0x7fff001fffba = t757;
    *(uint8_t*)0x7fff001fffb9 = t758;
    *(uint8_t*)0x7fff001fffb8 = t759;
    *(uint8_t*)0x7fff001fffb7 = t752;
    *(uint8_t*)0x7fff001fffb6 = t753;
    *(uint8_t*)0x7fff001fffb5 = t754;
    *(uint8_t*)0x7fff001fffb4 = t755;
    *(uint8_t*)0x7fff001fffb3 = t756;
    *(uint8_t*)0x7fff001fffb2 = t757;
    *(uint8_t*)0x7fff001fffb1 = t758;
    *(uint128_t*)0x7fff001fffb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fffcf = t752;
    *(uint8_t*)0x7fff001fffce = t753;
    *(uint8_t*)0x7fff001fffcd = t754;
    *(uint8_t*)0x7fff001fffcc = t755;
    *(uint8_t*)0x7fff001fffcb = t756;
    *(uint8_t*)0x7fff001fffca = t757;
    *(uint8_t*)0x7fff001fffc9 = t758;
    *(uint8_t*)0x7fff001fffc8 = t759;
    *(uint8_t*)0x7fff001fffc7 = t752;
    *(uint8_t*)0x7fff001fffc6 = t753;
    *(uint8_t*)0x7fff001fffc5 = t754;
    *(uint8_t*)0x7fff001fffc4 = t755;
    *(uint8_t*)0x7fff001fffc3 = t756;
    *(uint8_t*)0x7fff001fffc2 = t757;
    *(uint8_t*)0x7fff001fffc1 = t758;
    *(uint128_t*)0x7fff001fffc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fffdf = t752;
    *(uint8_t*)0x7fff001fffde = t753;
    *(uint8_t*)0x7fff001fffdd = t754;
    *(uint8_t*)0x7fff001fffdc = t755;
    *(uint8_t*)0x7fff001fffdb = t756;
    *(uint8_t*)0x7fff001fffda = t757;
    *(uint8_t*)0x7fff001fffd9 = t758;
    *(uint8_t*)0x7fff001fffd8 = t759;
    *(uint8_t*)0x7fff001fffd7 = t752;
    *(uint8_t*)0x7fff001fffd6 = t753;
    *(uint8_t*)0x7fff001fffd5 = t754;
    *(uint8_t*)0x7fff001fffd4 = t755;
    *(uint8_t*)0x7fff001fffd3 = t756;
    *(uint8_t*)0x7fff001fffd2 = t757;
    *(uint8_t*)0x7fff001fffd1 = t758;
    *(uint128_t*)0x7fff001fffd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t230;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fffef = t752;
    *(uint8_t*)0x7fff001fffee = t753;
    *(uint8_t*)0x7fff001fffed = t754;
    *(uint8_t*)0x7fff001fffec = t755;
    *(uint8_t*)0x7fff001fffeb = t756;
    *(uint8_t*)0x7fff001fffea = t757;
    *(uint8_t*)0x7fff001fffe9 = t758;
    *(uint8_t*)0x7fff001fffe8 = t759;
    *(uint8_t*)0x7fff001fffe7 = t752;
    *(uint8_t*)0x7fff001fffe6 = t753;
    *(uint8_t*)0x7fff001fffe5 = t754;
    *(uint8_t*)0x7fff001fffe4 = t755;
    *(uint8_t*)0x7fff001fffe3 = t756;
    *(uint8_t*)0x7fff001fffe2 = t757;
    *(uint8_t*)0x7fff001fffe1 = t758;
    *(uint128_t*)0x7fff001fffe0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fffff = t752;
    *(uint8_t*)0x7fff001ffffe = t753;
    *(uint8_t*)0x7fff001ffffd = t754;
    *(uint8_t*)0x7fff001ffffc = t755;
    *(uint8_t*)0x7fff001ffffb = t756;
    *(uint8_t*)0x7fff001ffffa = t757;
    *(uint8_t*)0x7fff001ffff9 = t758;
    *(uint8_t*)0x7fff001ffff8 = t759;
    *(uint8_t*)0x7fff001ffff7 = t752;
    *(uint8_t*)0x7fff001ffff6 = t753;
    *(uint8_t*)0x7fff001ffff5 = t754;
    *(uint8_t*)0x7fff001ffff4 = t755;
    *(uint8_t*)0x7fff001ffff3 = t756;
    *(uint8_t*)0x7fff001ffff2 = t757;
    *(uint8_t*)0x7fff001ffff1 = t758;
    *(uint128_t*)0x7fff001ffff0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020000f = t752;
    *(uint8_t*)0x7fff0020000e = t753;
    *(uint8_t*)0x7fff0020000d = t754;
    *(uint8_t*)0x7fff0020000c = t755;
    *(uint8_t*)0x7fff0020000b = t756;
    *(uint8_t*)0x7fff0020000a = t757;
    *(uint8_t*)0x7fff00200009 = t758;
    *(uint8_t*)0x7fff00200008 = t759;
    *(uint8_t*)0x7fff00200007 = t752;
    *(uint8_t*)0x7fff00200006 = t753;
    *(uint8_t*)0x7fff00200005 = t754;
    *(uint8_t*)0x7fff00200004 = t755;
    *(uint8_t*)0x7fff00200003 = t756;
    *(uint8_t*)0x7fff00200002 = t757;
    *(uint8_t*)0x7fff00200001 = t758;
    *(uint128_t*)0x7fff00200000 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020001f = t752;
    *(uint8_t*)0x7fff0020001e = t753;
    *(uint8_t*)0x7fff0020001d = t754;
    *(uint8_t*)0x7fff0020001c = t755;
    *(uint8_t*)0x7fff0020001b = t756;
    *(uint8_t*)0x7fff0020001a = t757;
    *(uint8_t*)0x7fff00200019 = t758;
    *(uint8_t*)0x7fff00200018 = t759;
    *(uint8_t*)0x7fff00200017 = t752;
    *(uint8_t*)0x7fff00200016 = t753;
    *(uint8_t*)0x7fff00200015 = t754;
    *(uint8_t*)0x7fff00200014 = t755;
    *(uint8_t*)0x7fff00200013 = t756;
    *(uint8_t*)0x7fff00200012 = t757;
    *(uint8_t*)0x7fff00200011 = t758;
    *(uint128_t*)0x7fff00200010 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020002f = t752;
    *(uint8_t*)0x7fff0020002e = t753;
    *(uint8_t*)0x7fff0020002d = t754;
    *(uint8_t*)0x7fff0020002c = t755;
    *(uint8_t*)0x7fff0020002b = t756;
    *(uint8_t*)0x7fff0020002a = t757;
    *(uint8_t*)0x7fff00200029 = t758;
    *(uint8_t*)0x7fff00200028 = t759;
    *(uint8_t*)0x7fff00200027 = t752;
    *(uint8_t*)0x7fff00200026 = t753;
    *(uint8_t*)0x7fff00200025 = t754;
    *(uint8_t*)0x7fff00200024 = t755;
    *(uint8_t*)0x7fff00200023 = t756;
    *(uint8_t*)0x7fff00200022 = t757;
    *(uint8_t*)0x7fff00200021 = t758;
    *(uint128_t*)0x7fff00200020 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020003f = t752;
    *(uint8_t*)0x7fff0020003e = t753;
    *(uint8_t*)0x7fff0020003d = t754;
    *(uint8_t*)0x7fff0020003c = t755;
    *(uint8_t*)0x7fff0020003b = t756;
    *(uint8_t*)0x7fff0020003a = t757;
    *(uint8_t*)0x7fff00200039 = t758;
    *(uint8_t*)0x7fff00200038 = t759;
    *(uint8_t*)0x7fff00200037 = t752;
    *(uint8_t*)0x7fff00200036 = t753;
    *(uint8_t*)0x7fff00200035 = t754;
    *(uint8_t*)0x7fff00200034 = t755;
    *(uint8_t*)0x7fff00200033 = t756;
    *(uint8_t*)0x7fff00200032 = t757;
    *(uint8_t*)0x7fff00200031 = t758;
    *(uint128_t*)0x7fff00200030 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020004f = t752;
    *(uint8_t*)0x7fff0020004e = t753;
    *(uint8_t*)0x7fff0020004d = t754;
    *(uint8_t*)0x7fff0020004c = t755;
    *(uint8_t*)0x7fff0020004b = t756;
    *(uint8_t*)0x7fff0020004a = t757;
    *(uint8_t*)0x7fff00200049 = t758;
    *(uint8_t*)0x7fff00200048 = t759;
    *(uint8_t*)0x7fff00200047 = t752;
    *(uint8_t*)0x7fff00200046 = t753;
    *(uint8_t*)0x7fff00200045 = t754;
    *(uint8_t*)0x7fff00200044 = t755;
    *(uint8_t*)0x7fff00200043 = t756;
    *(uint8_t*)0x7fff00200042 = t757;
    *(uint8_t*)0x7fff00200041 = t758;
    *(uint128_t*)0x7fff00200040 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020005f = t752;
    *(uint8_t*)0x7fff0020005e = t753;
    *(uint8_t*)0x7fff0020005d = t754;
    *(uint8_t*)0x7fff0020005c = t755;
    *(uint8_t*)0x7fff0020005b = t756;
    *(uint8_t*)0x7fff0020005a = t757;
    *(uint8_t*)0x7fff00200059 = t758;
    *(uint8_t*)0x7fff00200058 = t759;
    *(uint8_t*)0x7fff00200057 = t752;
    *(uint8_t*)0x7fff00200056 = t753;
    *(uint8_t*)0x7fff00200055 = t754;
    *(uint8_t*)0x7fff00200054 = t755;
    *(uint8_t*)0x7fff00200053 = t756;
    *(uint8_t*)0x7fff00200052 = t757;
    *(uint8_t*)0x7fff00200051 = t758;
    *(uint128_t*)0x7fff00200050 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t232;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020006f = t752;
    *(uint8_t*)0x7fff0020006e = t753;
    *(uint8_t*)0x7fff0020006d = t754;
    *(uint8_t*)0x7fff0020006c = t755;
    *(uint8_t*)0x7fff0020006b = t756;
    *(uint8_t*)0x7fff0020006a = t757;
    *(uint8_t*)0x7fff00200069 = t758;
    *(uint8_t*)0x7fff00200068 = t759;
    *(uint8_t*)0x7fff00200067 = t752;
    *(uint8_t*)0x7fff00200066 = t753;
    *(uint8_t*)0x7fff00200065 = t754;
    *(uint8_t*)0x7fff00200064 = t755;
    *(uint8_t*)0x7fff00200063 = t756;
    *(uint8_t*)0x7fff00200062 = t757;
    *(uint8_t*)0x7fff00200061 = t758;
    *(uint128_t*)0x7fff00200060 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020007f = t752;
    *(uint8_t*)0x7fff0020007e = t753;
    *(uint8_t*)0x7fff0020007d = t754;
    *(uint8_t*)0x7fff0020007c = t755;
    *(uint8_t*)0x7fff0020007b = t756;
    *(uint8_t*)0x7fff0020007a = t757;
    *(uint8_t*)0x7fff00200079 = t758;
    *(uint8_t*)0x7fff00200078 = t759;
    *(uint8_t*)0x7fff00200077 = t752;
    *(uint8_t*)0x7fff00200076 = t753;
    *(uint8_t*)0x7fff00200075 = t754;
    *(uint8_t*)0x7fff00200074 = t755;
    *(uint8_t*)0x7fff00200073 = t756;
    *(uint8_t*)0x7fff00200072 = t757;
    *(uint8_t*)0x7fff00200071 = t758;
    *(uint128_t*)0x7fff00200070 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020008f = t752;
    *(uint8_t*)0x7fff0020008e = t753;
    *(uint8_t*)0x7fff0020008d = t754;
    *(uint8_t*)0x7fff0020008c = t755;
    *(uint8_t*)0x7fff0020008b = t756;
    *(uint8_t*)0x7fff0020008a = t757;
    *(uint8_t*)0x7fff00200089 = t758;
    *(uint8_t*)0x7fff00200088 = t759;
    *(uint8_t*)0x7fff00200087 = t752;
    *(uint8_t*)0x7fff00200086 = t753;
    *(uint8_t*)0x7fff00200085 = t754;
    *(uint8_t*)0x7fff00200084 = t755;
    *(uint8_t*)0x7fff00200083 = t756;
    *(uint8_t*)0x7fff00200082 = t757;
    *(uint8_t*)0x7fff00200081 = t758;
    *(uint128_t*)0x7fff00200080 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020009f = t752;
    *(uint8_t*)0x7fff0020009e = t753;
    *(uint8_t*)0x7fff0020009d = t754;
    *(uint8_t*)0x7fff0020009c = t755;
    *(uint8_t*)0x7fff0020009b = t756;
    *(uint8_t*)0x7fff0020009a = t757;
    *(uint8_t*)0x7fff00200099 = t758;
    *(uint8_t*)0x7fff00200098 = t759;
    *(uint8_t*)0x7fff00200097 = t752;
    *(uint8_t*)0x7fff00200096 = t753;
    *(uint8_t*)0x7fff00200095 = t754;
    *(uint8_t*)0x7fff00200094 = t755;
    *(uint8_t*)0x7fff00200093 = t756;
    *(uint8_t*)0x7fff00200092 = t757;
    *(uint8_t*)0x7fff00200091 = t758;
    *(uint128_t*)0x7fff00200090 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002000af = t752;
    *(uint8_t*)0x7fff002000ae = t753;
    *(uint8_t*)0x7fff002000ad = t754;
    *(uint8_t*)0x7fff002000ac = t755;
    *(uint8_t*)0x7fff002000ab = t756;
    *(uint8_t*)0x7fff002000aa = t757;
    *(uint8_t*)0x7fff002000a9 = t758;
    *(uint8_t*)0x7fff002000a8 = t759;
    *(uint8_t*)0x7fff002000a7 = t752;
    *(uint8_t*)0x7fff002000a6 = t753;
    *(uint8_t*)0x7fff002000a5 = t754;
    *(uint8_t*)0x7fff002000a4 = t755;
    *(uint8_t*)0x7fff002000a3 = t756;
    *(uint8_t*)0x7fff002000a2 = t757;
    *(uint8_t*)0x7fff002000a1 = t758;
    *(uint128_t*)0x7fff002000a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002000bf = t752;
    *(uint8_t*)0x7fff002000be = t753;
    *(uint8_t*)0x7fff002000bd = t754;
    *(uint8_t*)0x7fff002000bc = t755;
    *(uint8_t*)0x7fff002000bb = t756;
    *(uint8_t*)0x7fff002000ba = t757;
    *(uint8_t*)0x7fff002000b9 = t758;
    *(uint8_t*)0x7fff002000b8 = t759;
    *(uint8_t*)0x7fff002000b7 = t752;
    *(uint8_t*)0x7fff002000b6 = t753;
    *(uint8_t*)0x7fff002000b5 = t754;
    *(uint8_t*)0x7fff002000b4 = t755;
    *(uint8_t*)0x7fff002000b3 = t756;
    *(uint8_t*)0x7fff002000b2 = t757;
    *(uint8_t*)0x7fff002000b1 = t758;
    *(uint128_t*)0x7fff002000b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002000cf = t752;
    *(uint8_t*)0x7fff002000ce = t753;
    *(uint8_t*)0x7fff002000cd = t754;
    *(uint8_t*)0x7fff002000cc = t755;
    *(uint8_t*)0x7fff002000cb = t756;
    *(uint8_t*)0x7fff002000ca = t757;
    *(uint8_t*)0x7fff002000c9 = t758;
    *(uint8_t*)0x7fff002000c8 = t759;
    *(uint8_t*)0x7fff002000c7 = t752;
    *(uint8_t*)0x7fff002000c6 = t753;
    *(uint8_t*)0x7fff002000c5 = t754;
    *(uint8_t*)0x7fff002000c4 = t755;
    *(uint8_t*)0x7fff002000c3 = t756;
    *(uint8_t*)0x7fff002000c2 = t757;
    *(uint8_t*)0x7fff002000c1 = t758;
    *(uint128_t*)0x7fff002000c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002000df = t752;
    *(uint8_t*)0x7fff002000de = t753;
    *(uint8_t*)0x7fff002000dd = t754;
    *(uint8_t*)0x7fff002000dc = t755;
    *(uint8_t*)0x7fff002000db = t756;
    *(uint8_t*)0x7fff002000da = t757;
    *(uint8_t*)0x7fff002000d9 = t758;
    *(uint8_t*)0x7fff002000d8 = t759;
    *(uint8_t*)0x7fff002000d7 = t752;
    *(uint8_t*)0x7fff002000d6 = t753;
    *(uint8_t*)0x7fff002000d5 = t754;
    *(uint8_t*)0x7fff002000d4 = t755;
    *(uint8_t*)0x7fff002000d3 = t756;
    *(uint8_t*)0x7fff002000d2 = t757;
    *(uint8_t*)0x7fff002000d1 = t758;
    *(uint128_t*)0x7fff002000d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t234;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002000ef = t752;
    *(uint8_t*)0x7fff002000ee = t753;
    *(uint8_t*)0x7fff002000ed = t754;
    *(uint8_t*)0x7fff002000ec = t755;
    *(uint8_t*)0x7fff002000eb = t756;
    *(uint8_t*)0x7fff002000ea = t757;
    *(uint8_t*)0x7fff002000e9 = t758;
    *(uint8_t*)0x7fff002000e8 = t759;
    *(uint8_t*)0x7fff002000e7 = t752;
    *(uint8_t*)0x7fff002000e6 = t753;
    *(uint8_t*)0x7fff002000e5 = t754;
    *(uint8_t*)0x7fff002000e4 = t755;
    *(uint8_t*)0x7fff002000e3 = t756;
    *(uint8_t*)0x7fff002000e2 = t757;
    *(uint8_t*)0x7fff002000e1 = t758;
    *(uint128_t*)0x7fff002000e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002000ff = t752;
    *(uint8_t*)0x7fff002000fe = t753;
    *(uint8_t*)0x7fff002000fd = t754;
    *(uint8_t*)0x7fff002000fc = t755;
    *(uint8_t*)0x7fff002000fb = t756;
    *(uint8_t*)0x7fff002000fa = t757;
    *(uint8_t*)0x7fff002000f9 = t758;
    *(uint8_t*)0x7fff002000f8 = t759;
    *(uint8_t*)0x7fff002000f7 = t752;
    *(uint8_t*)0x7fff002000f6 = t753;
    *(uint8_t*)0x7fff002000f5 = t754;
    *(uint8_t*)0x7fff002000f4 = t755;
    *(uint8_t*)0x7fff002000f3 = t756;
    *(uint8_t*)0x7fff002000f2 = t757;
    *(uint8_t*)0x7fff002000f1 = t758;
    *(uint128_t*)0x7fff002000f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020010f = t752;
    *(uint8_t*)0x7fff0020010e = t753;
    *(uint8_t*)0x7fff0020010d = t754;
    *(uint8_t*)0x7fff0020010c = t755;
    *(uint8_t*)0x7fff0020010b = t756;
    *(uint8_t*)0x7fff0020010a = t757;
    *(uint8_t*)0x7fff00200109 = t758;
    *(uint8_t*)0x7fff00200108 = t759;
    *(uint8_t*)0x7fff00200107 = t752;
    *(uint8_t*)0x7fff00200106 = t753;
    *(uint8_t*)0x7fff00200105 = t754;
    *(uint8_t*)0x7fff00200104 = t755;
    *(uint8_t*)0x7fff00200103 = t756;
    *(uint8_t*)0x7fff00200102 = t757;
    *(uint8_t*)0x7fff00200101 = t758;
    *(uint128_t*)0x7fff00200100 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020011f = t752;
    *(uint8_t*)0x7fff0020011e = t753;
    *(uint8_t*)0x7fff0020011d = t754;
    *(uint8_t*)0x7fff0020011c = t755;
    *(uint8_t*)0x7fff0020011b = t756;
    *(uint8_t*)0x7fff0020011a = t757;
    *(uint8_t*)0x7fff00200119 = t758;
    *(uint8_t*)0x7fff00200118 = t759;
    *(uint8_t*)0x7fff00200117 = t752;
    *(uint8_t*)0x7fff00200116 = t753;
    *(uint8_t*)0x7fff00200115 = t754;
    *(uint8_t*)0x7fff00200114 = t755;
    *(uint8_t*)0x7fff00200113 = t756;
    *(uint8_t*)0x7fff00200112 = t757;
    *(uint8_t*)0x7fff00200111 = t758;
    *(uint128_t*)0x7fff00200110 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020012f = t752;
    *(uint8_t*)0x7fff0020012e = t753;
    *(uint8_t*)0x7fff0020012d = t754;
    *(uint8_t*)0x7fff0020012c = t755;
    *(uint8_t*)0x7fff0020012b = t756;
    *(uint8_t*)0x7fff0020012a = t757;
    *(uint8_t*)0x7fff00200129 = t758;
    *(uint8_t*)0x7fff00200128 = t759;
    *(uint8_t*)0x7fff00200127 = t752;
    *(uint8_t*)0x7fff00200126 = t753;
    *(uint8_t*)0x7fff00200125 = t754;
    *(uint8_t*)0x7fff00200124 = t755;
    *(uint8_t*)0x7fff00200123 = t756;
    *(uint8_t*)0x7fff00200122 = t757;
    *(uint8_t*)0x7fff00200121 = t758;
    *(uint128_t*)0x7fff00200120 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020013f = t752;
    *(uint8_t*)0x7fff0020013e = t753;
    *(uint8_t*)0x7fff0020013d = t754;
    *(uint8_t*)0x7fff0020013c = t755;
    *(uint8_t*)0x7fff0020013b = t756;
    *(uint8_t*)0x7fff0020013a = t757;
    *(uint8_t*)0x7fff00200139 = t758;
    *(uint8_t*)0x7fff00200138 = t759;
    *(uint8_t*)0x7fff00200137 = t752;
    *(uint8_t*)0x7fff00200136 = t753;
    *(uint8_t*)0x7fff00200135 = t754;
    *(uint8_t*)0x7fff00200134 = t755;
    *(uint8_t*)0x7fff00200133 = t756;
    *(uint8_t*)0x7fff00200132 = t757;
    *(uint8_t*)0x7fff00200131 = t758;
    *(uint128_t*)0x7fff00200130 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020014f = t752;
    *(uint8_t*)0x7fff0020014e = t753;
    *(uint8_t*)0x7fff0020014d = t754;
    *(uint8_t*)0x7fff0020014c = t755;
    *(uint8_t*)0x7fff0020014b = t756;
    *(uint8_t*)0x7fff0020014a = t757;
    *(uint8_t*)0x7fff00200149 = t758;
    *(uint8_t*)0x7fff00200148 = t759;
    *(uint8_t*)0x7fff00200147 = t752;
    *(uint8_t*)0x7fff00200146 = t753;
    *(uint8_t*)0x7fff00200145 = t754;
    *(uint8_t*)0x7fff00200144 = t755;
    *(uint8_t*)0x7fff00200143 = t756;
    *(uint8_t*)0x7fff00200142 = t757;
    *(uint8_t*)0x7fff00200141 = t758;
    *(uint128_t*)0x7fff00200140 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020015f = t752;
    *(uint8_t*)0x7fff0020015e = t753;
    *(uint8_t*)0x7fff0020015d = t754;
    *(uint8_t*)0x7fff0020015c = t755;
    *(uint8_t*)0x7fff0020015b = t756;
    *(uint8_t*)0x7fff0020015a = t757;
    *(uint8_t*)0x7fff00200159 = t758;
    *(uint8_t*)0x7fff00200158 = t759;
    *(uint8_t*)0x7fff00200157 = t752;
    *(uint8_t*)0x7fff00200156 = t753;
    *(uint8_t*)0x7fff00200155 = t754;
    *(uint8_t*)0x7fff00200154 = t755;
    *(uint8_t*)0x7fff00200153 = t756;
    *(uint8_t*)0x7fff00200152 = t757;
    *(uint8_t*)0x7fff00200151 = t758;
    *(uint128_t*)0x7fff00200150 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t236;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020016f = t752;
    *(uint8_t*)0x7fff0020016e = t753;
    *(uint8_t*)0x7fff0020016d = t754;
    *(uint8_t*)0x7fff0020016c = t755;
    *(uint8_t*)0x7fff0020016b = t756;
    *(uint8_t*)0x7fff0020016a = t757;
    *(uint8_t*)0x7fff00200169 = t758;
    *(uint8_t*)0x7fff00200168 = t759;
    *(uint8_t*)0x7fff00200167 = t752;
    *(uint8_t*)0x7fff00200166 = t753;
    *(uint8_t*)0x7fff00200165 = t754;
    *(uint8_t*)0x7fff00200164 = t755;
    *(uint8_t*)0x7fff00200163 = t756;
    *(uint8_t*)0x7fff00200162 = t757;
    *(uint8_t*)0x7fff00200161 = t758;
    *(uint128_t*)0x7fff00200160 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020017f = t752;
    *(uint8_t*)0x7fff0020017e = t753;
    *(uint8_t*)0x7fff0020017d = t754;
    *(uint8_t*)0x7fff0020017c = t755;
    *(uint8_t*)0x7fff0020017b = t756;
    *(uint8_t*)0x7fff0020017a = t757;
    *(uint8_t*)0x7fff00200179 = t758;
    *(uint8_t*)0x7fff00200178 = t759;
    *(uint8_t*)0x7fff00200177 = t752;
    *(uint8_t*)0x7fff00200176 = t753;
    *(uint8_t*)0x7fff00200175 = t754;
    *(uint8_t*)0x7fff00200174 = t755;
    *(uint8_t*)0x7fff00200173 = t756;
    *(uint8_t*)0x7fff00200172 = t757;
    *(uint8_t*)0x7fff00200171 = t758;
    *(uint128_t*)0x7fff00200170 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020018f = t752;
    *(uint8_t*)0x7fff0020018e = t753;
    *(uint8_t*)0x7fff0020018d = t754;
    *(uint8_t*)0x7fff0020018c = t755;
    *(uint8_t*)0x7fff0020018b = t756;
    *(uint8_t*)0x7fff0020018a = t757;
    *(uint8_t*)0x7fff00200189 = t758;
    *(uint8_t*)0x7fff00200188 = t759;
    *(uint8_t*)0x7fff00200187 = t752;
    *(uint8_t*)0x7fff00200186 = t753;
    *(uint8_t*)0x7fff00200185 = t754;
    *(uint8_t*)0x7fff00200184 = t755;
    *(uint8_t*)0x7fff00200183 = t756;
    *(uint8_t*)0x7fff00200182 = t757;
    *(uint8_t*)0x7fff00200181 = t758;
    *(uint128_t*)0x7fff00200180 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020019f = t752;
    *(uint8_t*)0x7fff0020019e = t753;
    *(uint8_t*)0x7fff0020019d = t754;
    *(uint8_t*)0x7fff0020019c = t755;
    *(uint8_t*)0x7fff0020019b = t756;
    *(uint8_t*)0x7fff0020019a = t757;
    *(uint8_t*)0x7fff00200199 = t758;
    *(uint8_t*)0x7fff00200198 = t759;
    *(uint8_t*)0x7fff00200197 = t752;
    *(uint8_t*)0x7fff00200196 = t753;
    *(uint8_t*)0x7fff00200195 = t754;
    *(uint8_t*)0x7fff00200194 = t755;
    *(uint8_t*)0x7fff00200193 = t756;
    *(uint8_t*)0x7fff00200192 = t757;
    *(uint8_t*)0x7fff00200191 = t758;
    *(uint128_t*)0x7fff00200190 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002001af = t752;
    *(uint8_t*)0x7fff002001ae = t753;
    *(uint8_t*)0x7fff002001ad = t754;
    *(uint8_t*)0x7fff002001ac = t755;
    *(uint8_t*)0x7fff002001ab = t756;
    *(uint8_t*)0x7fff002001aa = t757;
    *(uint8_t*)0x7fff002001a9 = t758;
    *(uint8_t*)0x7fff002001a8 = t759;
    *(uint8_t*)0x7fff002001a7 = t752;
    *(uint8_t*)0x7fff002001a6 = t753;
    *(uint8_t*)0x7fff002001a5 = t754;
    *(uint8_t*)0x7fff002001a4 = t755;
    *(uint8_t*)0x7fff002001a3 = t756;
    *(uint8_t*)0x7fff002001a2 = t757;
    *(uint8_t*)0x7fff002001a1 = t758;
    *(uint128_t*)0x7fff002001a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002001bf = t752;
    *(uint8_t*)0x7fff002001be = t753;
    *(uint8_t*)0x7fff002001bd = t754;
    *(uint8_t*)0x7fff002001bc = t755;
    *(uint8_t*)0x7fff002001bb = t756;
    *(uint8_t*)0x7fff002001ba = t757;
    *(uint8_t*)0x7fff002001b9 = t758;
    *(uint8_t*)0x7fff002001b8 = t759;
    *(uint8_t*)0x7fff002001b7 = t752;
    *(uint8_t*)0x7fff002001b6 = t753;
    *(uint8_t*)0x7fff002001b5 = t754;
    *(uint8_t*)0x7fff002001b4 = t755;
    *(uint8_t*)0x7fff002001b3 = t756;
    *(uint8_t*)0x7fff002001b2 = t757;
    *(uint8_t*)0x7fff002001b1 = t758;
    *(uint128_t*)0x7fff002001b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002001cf = t752;
    *(uint8_t*)0x7fff002001ce = t753;
    *(uint8_t*)0x7fff002001cd = t754;
    *(uint8_t*)0x7fff002001cc = t755;
    *(uint8_t*)0x7fff002001cb = t756;
    *(uint8_t*)0x7fff002001ca = t757;
    *(uint8_t*)0x7fff002001c9 = t758;
    *(uint8_t*)0x7fff002001c8 = t759;
    *(uint8_t*)0x7fff002001c7 = t752;
    *(uint8_t*)0x7fff002001c6 = t753;
    *(uint8_t*)0x7fff002001c5 = t754;
    *(uint8_t*)0x7fff002001c4 = t755;
    *(uint8_t*)0x7fff002001c3 = t756;
    *(uint8_t*)0x7fff002001c2 = t757;
    *(uint8_t*)0x7fff002001c1 = t758;
    *(uint128_t*)0x7fff002001c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002001df = t752;
    *(uint8_t*)0x7fff002001de = t753;
    *(uint8_t*)0x7fff002001dd = t754;
    *(uint8_t*)0x7fff002001dc = t755;
    *(uint8_t*)0x7fff002001db = t756;
    *(uint8_t*)0x7fff002001da = t757;
    *(uint8_t*)0x7fff002001d9 = t758;
    *(uint8_t*)0x7fff002001d8 = t759;
    *(uint8_t*)0x7fff002001d7 = t752;
    *(uint8_t*)0x7fff002001d6 = t753;
    *(uint8_t*)0x7fff002001d5 = t754;
    *(uint8_t*)0x7fff002001d4 = t755;
    *(uint8_t*)0x7fff002001d3 = t756;
    *(uint8_t*)0x7fff002001d2 = t757;
    *(uint8_t*)0x7fff002001d1 = t758;
    *(uint128_t*)0x7fff002001d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t238;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002001ef = t752;
    *(uint8_t*)0x7fff002001ee = t753;
    *(uint8_t*)0x7fff002001ed = t754;
    *(uint8_t*)0x7fff002001ec = t755;
    *(uint8_t*)0x7fff002001eb = t756;
    *(uint8_t*)0x7fff002001ea = t757;
    *(uint8_t*)0x7fff002001e9 = t758;
    *(uint8_t*)0x7fff002001e8 = t759;
    *(uint8_t*)0x7fff002001e7 = t752;
    *(uint8_t*)0x7fff002001e6 = t753;
    *(uint8_t*)0x7fff002001e5 = t754;
    *(uint8_t*)0x7fff002001e4 = t755;
    *(uint8_t*)0x7fff002001e3 = t756;
    *(uint8_t*)0x7fff002001e2 = t757;
    *(uint8_t*)0x7fff002001e1 = t758;
    *(uint128_t*)0x7fff002001e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002001ff = t752;
    *(uint8_t*)0x7fff002001fe = t753;
    *(uint8_t*)0x7fff002001fd = t754;
    *(uint8_t*)0x7fff002001fc = t755;
    *(uint8_t*)0x7fff002001fb = t756;
    *(uint8_t*)0x7fff002001fa = t757;
    *(uint8_t*)0x7fff002001f9 = t758;
    *(uint8_t*)0x7fff002001f8 = t759;
    *(uint8_t*)0x7fff002001f7 = t752;
    *(uint8_t*)0x7fff002001f6 = t753;
    *(uint8_t*)0x7fff002001f5 = t754;
    *(uint8_t*)0x7fff002001f4 = t755;
    *(uint8_t*)0x7fff002001f3 = t756;
    *(uint8_t*)0x7fff002001f2 = t757;
    *(uint8_t*)0x7fff002001f1 = t758;
    *(uint128_t*)0x7fff002001f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020020f = t752;
    *(uint8_t*)0x7fff0020020e = t753;
    *(uint8_t*)0x7fff0020020d = t754;
    *(uint8_t*)0x7fff0020020c = t755;
    *(uint8_t*)0x7fff0020020b = t756;
    *(uint8_t*)0x7fff0020020a = t757;
    *(uint8_t*)0x7fff00200209 = t758;
    *(uint8_t*)0x7fff00200208 = t759;
    *(uint8_t*)0x7fff00200207 = t752;
    *(uint8_t*)0x7fff00200206 = t753;
    *(uint8_t*)0x7fff00200205 = t754;
    *(uint8_t*)0x7fff00200204 = t755;
    *(uint8_t*)0x7fff00200203 = t756;
    *(uint8_t*)0x7fff00200202 = t757;
    *(uint8_t*)0x7fff00200201 = t758;
    *(uint128_t*)0x7fff00200200 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020021f = t752;
    *(uint8_t*)0x7fff0020021e = t753;
    *(uint8_t*)0x7fff0020021d = t754;
    *(uint8_t*)0x7fff0020021c = t755;
    *(uint8_t*)0x7fff0020021b = t756;
    *(uint8_t*)0x7fff0020021a = t757;
    *(uint8_t*)0x7fff00200219 = t758;
    *(uint8_t*)0x7fff00200218 = t759;
    *(uint8_t*)0x7fff00200217 = t752;
    *(uint8_t*)0x7fff00200216 = t753;
    *(uint8_t*)0x7fff00200215 = t754;
    *(uint8_t*)0x7fff00200214 = t755;
    *(uint8_t*)0x7fff00200213 = t756;
    *(uint8_t*)0x7fff00200212 = t757;
    *(uint8_t*)0x7fff00200211 = t758;
    *(uint128_t*)0x7fff00200210 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020022f = t752;
    *(uint8_t*)0x7fff0020022e = t753;
    *(uint8_t*)0x7fff0020022d = t754;
    *(uint8_t*)0x7fff0020022c = t755;
    *(uint8_t*)0x7fff0020022b = t756;
    *(uint8_t*)0x7fff0020022a = t757;
    *(uint8_t*)0x7fff00200229 = t758;
    *(uint8_t*)0x7fff00200228 = t759;
    *(uint8_t*)0x7fff00200227 = t752;
    *(uint8_t*)0x7fff00200226 = t753;
    *(uint8_t*)0x7fff00200225 = t754;
    *(uint8_t*)0x7fff00200224 = t755;
    *(uint8_t*)0x7fff00200223 = t756;
    *(uint8_t*)0x7fff00200222 = t757;
    *(uint8_t*)0x7fff00200221 = t758;
    *(uint128_t*)0x7fff00200220 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020023f = t752;
    *(uint8_t*)0x7fff0020023e = t753;
    *(uint8_t*)0x7fff0020023d = t754;
    *(uint8_t*)0x7fff0020023c = t755;
    *(uint8_t*)0x7fff0020023b = t756;
    *(uint8_t*)0x7fff0020023a = t757;
    *(uint8_t*)0x7fff00200239 = t758;
    *(uint8_t*)0x7fff00200238 = t759;
    *(uint8_t*)0x7fff00200237 = t752;
    *(uint8_t*)0x7fff00200236 = t753;
    *(uint8_t*)0x7fff00200235 = t754;
    *(uint8_t*)0x7fff00200234 = t755;
    *(uint8_t*)0x7fff00200233 = t756;
    *(uint8_t*)0x7fff00200232 = t757;
    *(uint8_t*)0x7fff00200231 = t758;
    *(uint128_t*)0x7fff00200230 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020024f = t752;
    *(uint8_t*)0x7fff0020024e = t753;
    *(uint8_t*)0x7fff0020024d = t754;
    *(uint8_t*)0x7fff0020024c = t755;
    *(uint8_t*)0x7fff0020024b = t756;
    *(uint8_t*)0x7fff0020024a = t757;
    *(uint8_t*)0x7fff00200249 = t758;
    *(uint8_t*)0x7fff00200248 = t759;
    *(uint8_t*)0x7fff00200247 = t752;
    *(uint8_t*)0x7fff00200246 = t753;
    *(uint8_t*)0x7fff00200245 = t754;
    *(uint8_t*)0x7fff00200244 = t755;
    *(uint8_t*)0x7fff00200243 = t756;
    *(uint8_t*)0x7fff00200242 = t757;
    *(uint8_t*)0x7fff00200241 = t758;
    *(uint128_t*)0x7fff00200240 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020025f = t752;
    *(uint8_t*)0x7fff0020025e = t753;
    *(uint8_t*)0x7fff0020025d = t754;
    *(uint8_t*)0x7fff0020025c = t755;
    *(uint8_t*)0x7fff0020025b = t756;
    *(uint8_t*)0x7fff0020025a = t757;
    *(uint8_t*)0x7fff00200259 = t758;
    *(uint8_t*)0x7fff00200258 = t759;
    *(uint8_t*)0x7fff00200257 = t752;
    *(uint8_t*)0x7fff00200256 = t753;
    *(uint8_t*)0x7fff00200255 = t754;
    *(uint8_t*)0x7fff00200254 = t755;
    *(uint8_t*)0x7fff00200253 = t756;
    *(uint8_t*)0x7fff00200252 = t757;
    *(uint8_t*)0x7fff00200251 = t758;
    *(uint128_t*)0x7fff00200250 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t240;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020026f = t752;
    *(uint8_t*)0x7fff0020026e = t753;
    *(uint8_t*)0x7fff0020026d = t754;
    *(uint8_t*)0x7fff0020026c = t755;
    *(uint8_t*)0x7fff0020026b = t756;
    *(uint8_t*)0x7fff0020026a = t757;
    *(uint8_t*)0x7fff00200269 = t758;
    *(uint8_t*)0x7fff00200268 = t759;
    *(uint8_t*)0x7fff00200267 = t752;
    *(uint8_t*)0x7fff00200266 = t753;
    *(uint8_t*)0x7fff00200265 = t754;
    *(uint8_t*)0x7fff00200264 = t755;
    *(uint8_t*)0x7fff00200263 = t756;
    *(uint8_t*)0x7fff00200262 = t757;
    *(uint8_t*)0x7fff00200261 = t758;
    *(uint128_t*)0x7fff00200260 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020027f = t752;
    *(uint8_t*)0x7fff0020027e = t753;
    *(uint8_t*)0x7fff0020027d = t754;
    *(uint8_t*)0x7fff0020027c = t755;
    *(uint8_t*)0x7fff0020027b = t756;
    *(uint8_t*)0x7fff0020027a = t757;
    *(uint8_t*)0x7fff00200279 = t758;
    *(uint8_t*)0x7fff00200278 = t759;
    *(uint8_t*)0x7fff00200277 = t752;
    *(uint8_t*)0x7fff00200276 = t753;
    *(uint8_t*)0x7fff00200275 = t754;
    *(uint8_t*)0x7fff00200274 = t755;
    *(uint8_t*)0x7fff00200273 = t756;
    *(uint8_t*)0x7fff00200272 = t757;
    *(uint8_t*)0x7fff00200271 = t758;
    *(uint128_t*)0x7fff00200270 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020028f = t752;
    *(uint8_t*)0x7fff0020028e = t753;
    *(uint8_t*)0x7fff0020028d = t754;
    *(uint8_t*)0x7fff0020028c = t755;
    *(uint8_t*)0x7fff0020028b = t756;
    *(uint8_t*)0x7fff0020028a = t757;
    *(uint8_t*)0x7fff00200289 = t758;
    *(uint8_t*)0x7fff00200288 = t759;
    *(uint8_t*)0x7fff00200287 = t752;
    *(uint8_t*)0x7fff00200286 = t753;
    *(uint8_t*)0x7fff00200285 = t754;
    *(uint8_t*)0x7fff00200284 = t755;
    *(uint8_t*)0x7fff00200283 = t756;
    *(uint8_t*)0x7fff00200282 = t757;
    *(uint8_t*)0x7fff00200281 = t758;
    *(uint128_t*)0x7fff00200280 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020029f = t752;
    *(uint8_t*)0x7fff0020029e = t753;
    *(uint8_t*)0x7fff0020029d = t754;
    *(uint8_t*)0x7fff0020029c = t755;
    *(uint8_t*)0x7fff0020029b = t756;
    *(uint8_t*)0x7fff0020029a = t757;
    *(uint8_t*)0x7fff00200299 = t758;
    *(uint8_t*)0x7fff00200298 = t759;
    *(uint8_t*)0x7fff00200297 = t752;
    *(uint8_t*)0x7fff00200296 = t753;
    *(uint8_t*)0x7fff00200295 = t754;
    *(uint8_t*)0x7fff00200294 = t755;
    *(uint8_t*)0x7fff00200293 = t756;
    *(uint8_t*)0x7fff00200292 = t757;
    *(uint8_t*)0x7fff00200291 = t758;
    *(uint128_t*)0x7fff00200290 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002002af = t752;
    *(uint8_t*)0x7fff002002ae = t753;
    *(uint8_t*)0x7fff002002ad = t754;
    *(uint8_t*)0x7fff002002ac = t755;
    *(uint8_t*)0x7fff002002ab = t756;
    *(uint8_t*)0x7fff002002aa = t757;
    *(uint8_t*)0x7fff002002a9 = t758;
    *(uint8_t*)0x7fff002002a8 = t759;
    *(uint8_t*)0x7fff002002a7 = t752;
    *(uint8_t*)0x7fff002002a6 = t753;
    *(uint8_t*)0x7fff002002a5 = t754;
    *(uint8_t*)0x7fff002002a4 = t755;
    *(uint8_t*)0x7fff002002a3 = t756;
    *(uint8_t*)0x7fff002002a2 = t757;
    *(uint8_t*)0x7fff002002a1 = t758;
    *(uint128_t*)0x7fff002002a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002002bf = t752;
    *(uint8_t*)0x7fff002002be = t753;
    *(uint8_t*)0x7fff002002bd = t754;
    *(uint8_t*)0x7fff002002bc = t755;
    *(uint8_t*)0x7fff002002bb = t756;
    *(uint8_t*)0x7fff002002ba = t757;
    *(uint8_t*)0x7fff002002b9 = t758;
    *(uint8_t*)0x7fff002002b8 = t759;
    *(uint8_t*)0x7fff002002b7 = t752;
    *(uint8_t*)0x7fff002002b6 = t753;
    *(uint8_t*)0x7fff002002b5 = t754;
    *(uint8_t*)0x7fff002002b4 = t755;
    *(uint8_t*)0x7fff002002b3 = t756;
    *(uint8_t*)0x7fff002002b2 = t757;
    *(uint8_t*)0x7fff002002b1 = t758;
    *(uint128_t*)0x7fff002002b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002002cf = t752;
    *(uint8_t*)0x7fff002002ce = t753;
    *(uint8_t*)0x7fff002002cd = t754;
    *(uint8_t*)0x7fff002002cc = t755;
    *(uint8_t*)0x7fff002002cb = t756;
    *(uint8_t*)0x7fff002002ca = t757;
    *(uint8_t*)0x7fff002002c9 = t758;
    *(uint8_t*)0x7fff002002c8 = t759;
    *(uint8_t*)0x7fff002002c7 = t752;
    *(uint8_t*)0x7fff002002c6 = t753;
    *(uint8_t*)0x7fff002002c5 = t754;
    *(uint8_t*)0x7fff002002c4 = t755;
    *(uint8_t*)0x7fff002002c3 = t756;
    *(uint8_t*)0x7fff002002c2 = t757;
    *(uint8_t*)0x7fff002002c1 = t758;
    *(uint128_t*)0x7fff002002c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002002df = t752;
    *(uint8_t*)0x7fff002002de = t753;
    *(uint8_t*)0x7fff002002dd = t754;
    *(uint8_t*)0x7fff002002dc = t755;
    *(uint8_t*)0x7fff002002db = t756;
    *(uint8_t*)0x7fff002002da = t757;
    *(uint8_t*)0x7fff002002d9 = t758;
    *(uint8_t*)0x7fff002002d8 = t759;
    *(uint8_t*)0x7fff002002d7 = t752;
    *(uint8_t*)0x7fff002002d6 = t753;
    *(uint8_t*)0x7fff002002d5 = t754;
    *(uint8_t*)0x7fff002002d4 = t755;
    *(uint8_t*)0x7fff002002d3 = t756;
    *(uint8_t*)0x7fff002002d2 = t757;
    *(uint8_t*)0x7fff002002d1 = t758;
    *(uint128_t*)0x7fff002002d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t242;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002002ef = t752;
    *(uint8_t*)0x7fff002002ee = t753;
    *(uint8_t*)0x7fff002002ed = t754;
    *(uint8_t*)0x7fff002002ec = t755;
    *(uint8_t*)0x7fff002002eb = t756;
    *(uint8_t*)0x7fff002002ea = t757;
    *(uint8_t*)0x7fff002002e9 = t758;
    *(uint8_t*)0x7fff002002e8 = t759;
    *(uint8_t*)0x7fff002002e7 = t752;
    *(uint8_t*)0x7fff002002e6 = t753;
    *(uint8_t*)0x7fff002002e5 = t754;
    *(uint8_t*)0x7fff002002e4 = t755;
    *(uint8_t*)0x7fff002002e3 = t756;
    *(uint8_t*)0x7fff002002e2 = t757;
    *(uint8_t*)0x7fff002002e1 = t758;
    *(uint128_t*)0x7fff002002e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002002ff = t752;
    *(uint8_t*)0x7fff002002fe = t753;
    *(uint8_t*)0x7fff002002fd = t754;
    *(uint8_t*)0x7fff002002fc = t755;
    *(uint8_t*)0x7fff002002fb = t756;
    *(uint8_t*)0x7fff002002fa = t757;
    *(uint8_t*)0x7fff002002f9 = t758;
    *(uint8_t*)0x7fff002002f8 = t759;
    *(uint8_t*)0x7fff002002f7 = t752;
    *(uint8_t*)0x7fff002002f6 = t753;
    *(uint8_t*)0x7fff002002f5 = t754;
    *(uint8_t*)0x7fff002002f4 = t755;
    *(uint8_t*)0x7fff002002f3 = t756;
    *(uint8_t*)0x7fff002002f2 = t757;
    *(uint8_t*)0x7fff002002f1 = t758;
    *(uint128_t*)0x7fff002002f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020030f = t752;
    *(uint8_t*)0x7fff0020030e = t753;
    *(uint8_t*)0x7fff0020030d = t754;
    *(uint8_t*)0x7fff0020030c = t755;
    *(uint8_t*)0x7fff0020030b = t756;
    *(uint8_t*)0x7fff0020030a = t757;
    *(uint8_t*)0x7fff00200309 = t758;
    *(uint8_t*)0x7fff00200308 = t759;
    *(uint8_t*)0x7fff00200307 = t752;
    *(uint8_t*)0x7fff00200306 = t753;
    *(uint8_t*)0x7fff00200305 = t754;
    *(uint8_t*)0x7fff00200304 = t755;
    *(uint8_t*)0x7fff00200303 = t756;
    *(uint8_t*)0x7fff00200302 = t757;
    *(uint8_t*)0x7fff00200301 = t758;
    *(uint128_t*)0x7fff00200300 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020031f = t752;
    *(uint8_t*)0x7fff0020031e = t753;
    *(uint8_t*)0x7fff0020031d = t754;
    *(uint8_t*)0x7fff0020031c = t755;
    *(uint8_t*)0x7fff0020031b = t756;
    *(uint8_t*)0x7fff0020031a = t757;
    *(uint8_t*)0x7fff00200319 = t758;
    *(uint8_t*)0x7fff00200318 = t759;
    *(uint8_t*)0x7fff00200317 = t752;
    *(uint8_t*)0x7fff00200316 = t753;
    *(uint8_t*)0x7fff00200315 = t754;
    *(uint8_t*)0x7fff00200314 = t755;
    *(uint8_t*)0x7fff00200313 = t756;
    *(uint8_t*)0x7fff00200312 = t757;
    *(uint8_t*)0x7fff00200311 = t758;
    *(uint128_t*)0x7fff00200310 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020032f = t752;
    *(uint8_t*)0x7fff0020032e = t753;
    *(uint8_t*)0x7fff0020032d = t754;
    *(uint8_t*)0x7fff0020032c = t755;
    *(uint8_t*)0x7fff0020032b = t756;
    *(uint8_t*)0x7fff0020032a = t757;
    *(uint8_t*)0x7fff00200329 = t758;
    *(uint8_t*)0x7fff00200328 = t759;
    *(uint8_t*)0x7fff00200327 = t752;
    *(uint8_t*)0x7fff00200326 = t753;
    *(uint8_t*)0x7fff00200325 = t754;
    *(uint8_t*)0x7fff00200324 = t755;
    *(uint8_t*)0x7fff00200323 = t756;
    *(uint8_t*)0x7fff00200322 = t757;
    *(uint8_t*)0x7fff00200321 = t758;
    *(uint128_t*)0x7fff00200320 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020033f = t752;
    *(uint8_t*)0x7fff0020033e = t753;
    *(uint8_t*)0x7fff0020033d = t754;
    *(uint8_t*)0x7fff0020033c = t755;
    *(uint8_t*)0x7fff0020033b = t756;
    *(uint8_t*)0x7fff0020033a = t757;
    *(uint8_t*)0x7fff00200339 = t758;
    *(uint8_t*)0x7fff00200338 = t759;
    *(uint8_t*)0x7fff00200337 = t752;
    *(uint8_t*)0x7fff00200336 = t753;
    *(uint8_t*)0x7fff00200335 = t754;
    *(uint8_t*)0x7fff00200334 = t755;
    *(uint8_t*)0x7fff00200333 = t756;
    *(uint8_t*)0x7fff00200332 = t757;
    *(uint8_t*)0x7fff00200331 = t758;
    *(uint128_t*)0x7fff00200330 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020034f = t752;
    *(uint8_t*)0x7fff0020034e = t753;
    *(uint8_t*)0x7fff0020034d = t754;
    *(uint8_t*)0x7fff0020034c = t755;
    *(uint8_t*)0x7fff0020034b = t756;
    *(uint8_t*)0x7fff0020034a = t757;
    *(uint8_t*)0x7fff00200349 = t758;
    *(uint8_t*)0x7fff00200348 = t759;
    *(uint8_t*)0x7fff00200347 = t752;
    *(uint8_t*)0x7fff00200346 = t753;
    *(uint8_t*)0x7fff00200345 = t754;
    *(uint8_t*)0x7fff00200344 = t755;
    *(uint8_t*)0x7fff00200343 = t756;
    *(uint8_t*)0x7fff00200342 = t757;
    *(uint8_t*)0x7fff00200341 = t758;
    *(uint128_t*)0x7fff00200340 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020035f = t752;
    *(uint8_t*)0x7fff0020035e = t753;
    *(uint8_t*)0x7fff0020035d = t754;
    *(uint8_t*)0x7fff0020035c = t755;
    *(uint8_t*)0x7fff0020035b = t756;
    *(uint8_t*)0x7fff0020035a = t757;
    *(uint8_t*)0x7fff00200359 = t758;
    *(uint8_t*)0x7fff00200358 = t759;
    *(uint8_t*)0x7fff00200357 = t752;
    *(uint8_t*)0x7fff00200356 = t753;
    *(uint8_t*)0x7fff00200355 = t754;
    *(uint8_t*)0x7fff00200354 = t755;
    *(uint8_t*)0x7fff00200353 = t756;
    *(uint8_t*)0x7fff00200352 = t757;
    *(uint8_t*)0x7fff00200351 = t758;
    *(uint128_t*)0x7fff00200350 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t244;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020036f = t752;
    *(uint8_t*)0x7fff0020036e = t753;
    *(uint8_t*)0x7fff0020036d = t754;
    *(uint8_t*)0x7fff0020036c = t755;
    *(uint8_t*)0x7fff0020036b = t756;
    *(uint8_t*)0x7fff0020036a = t757;
    *(uint8_t*)0x7fff00200369 = t758;
    *(uint8_t*)0x7fff00200368 = t759;
    *(uint8_t*)0x7fff00200367 = t752;
    *(uint8_t*)0x7fff00200366 = t753;
    *(uint8_t*)0x7fff00200365 = t754;
    *(uint8_t*)0x7fff00200364 = t755;
    *(uint8_t*)0x7fff00200363 = t756;
    *(uint8_t*)0x7fff00200362 = t757;
    *(uint8_t*)0x7fff00200361 = t758;
    *(uint128_t*)0x7fff00200360 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020037f = t752;
    *(uint8_t*)0x7fff0020037e = t753;
    *(uint8_t*)0x7fff0020037d = t754;
    *(uint8_t*)0x7fff0020037c = t755;
    *(uint8_t*)0x7fff0020037b = t756;
    *(uint8_t*)0x7fff0020037a = t757;
    *(uint8_t*)0x7fff00200379 = t758;
    *(uint8_t*)0x7fff00200378 = t759;
    *(uint8_t*)0x7fff00200377 = t752;
    *(uint8_t*)0x7fff00200376 = t753;
    *(uint8_t*)0x7fff00200375 = t754;
    *(uint8_t*)0x7fff00200374 = t755;
    *(uint8_t*)0x7fff00200373 = t756;
    *(uint8_t*)0x7fff00200372 = t757;
    *(uint8_t*)0x7fff00200371 = t758;
    *(uint128_t*)0x7fff00200370 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020038f = t752;
    *(uint8_t*)0x7fff0020038e = t753;
    *(uint8_t*)0x7fff0020038d = t754;
    *(uint8_t*)0x7fff0020038c = t755;
    *(uint8_t*)0x7fff0020038b = t756;
    *(uint8_t*)0x7fff0020038a = t757;
    *(uint8_t*)0x7fff00200389 = t758;
    *(uint8_t*)0x7fff00200388 = t759;
    *(uint8_t*)0x7fff00200387 = t752;
    *(uint8_t*)0x7fff00200386 = t753;
    *(uint8_t*)0x7fff00200385 = t754;
    *(uint8_t*)0x7fff00200384 = t755;
    *(uint8_t*)0x7fff00200383 = t756;
    *(uint8_t*)0x7fff00200382 = t757;
    *(uint8_t*)0x7fff00200381 = t758;
    *(uint128_t*)0x7fff00200380 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020039f = t752;
    *(uint8_t*)0x7fff0020039e = t753;
    *(uint8_t*)0x7fff0020039d = t754;
    *(uint8_t*)0x7fff0020039c = t755;
    *(uint8_t*)0x7fff0020039b = t756;
    *(uint8_t*)0x7fff0020039a = t757;
    *(uint8_t*)0x7fff00200399 = t758;
    *(uint8_t*)0x7fff00200398 = t759;
    *(uint8_t*)0x7fff00200397 = t752;
    *(uint8_t*)0x7fff00200396 = t753;
    *(uint8_t*)0x7fff00200395 = t754;
    *(uint8_t*)0x7fff00200394 = t755;
    *(uint8_t*)0x7fff00200393 = t756;
    *(uint8_t*)0x7fff00200392 = t757;
    *(uint8_t*)0x7fff00200391 = t758;
    *(uint128_t*)0x7fff00200390 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002003af = t752;
    *(uint8_t*)0x7fff002003ae = t753;
    *(uint8_t*)0x7fff002003ad = t754;
    *(uint8_t*)0x7fff002003ac = t755;
    *(uint8_t*)0x7fff002003ab = t756;
    *(uint8_t*)0x7fff002003aa = t757;
    *(uint8_t*)0x7fff002003a9 = t758;
    *(uint8_t*)0x7fff002003a8 = t759;
    *(uint8_t*)0x7fff002003a7 = t752;
    *(uint8_t*)0x7fff002003a6 = t753;
    *(uint8_t*)0x7fff002003a5 = t754;
    *(uint8_t*)0x7fff002003a4 = t755;
    *(uint8_t*)0x7fff002003a3 = t756;
    *(uint8_t*)0x7fff002003a2 = t757;
    *(uint8_t*)0x7fff002003a1 = t758;
    *(uint128_t*)0x7fff002003a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002003bf = t752;
    *(uint8_t*)0x7fff002003be = t753;
    *(uint8_t*)0x7fff002003bd = t754;
    *(uint8_t*)0x7fff002003bc = t755;
    *(uint8_t*)0x7fff002003bb = t756;
    *(uint8_t*)0x7fff002003ba = t757;
    *(uint8_t*)0x7fff002003b9 = t758;
    *(uint8_t*)0x7fff002003b8 = t759;
    *(uint8_t*)0x7fff002003b7 = t752;
    *(uint8_t*)0x7fff002003b6 = t753;
    *(uint8_t*)0x7fff002003b5 = t754;
    *(uint8_t*)0x7fff002003b4 = t755;
    *(uint8_t*)0x7fff002003b3 = t756;
    *(uint8_t*)0x7fff002003b2 = t757;
    *(uint8_t*)0x7fff002003b1 = t758;
    *(uint128_t*)0x7fff002003b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002003cf = t752;
    *(uint8_t*)0x7fff002003ce = t753;
    *(uint8_t*)0x7fff002003cd = t754;
    *(uint8_t*)0x7fff002003cc = t755;
    *(uint8_t*)0x7fff002003cb = t756;
    *(uint8_t*)0x7fff002003ca = t757;
    *(uint8_t*)0x7fff002003c9 = t758;
    *(uint8_t*)0x7fff002003c8 = t759;
    *(uint8_t*)0x7fff002003c7 = t752;
    *(uint8_t*)0x7fff002003c6 = t753;
    *(uint8_t*)0x7fff002003c5 = t754;
    *(uint8_t*)0x7fff002003c4 = t755;
    *(uint8_t*)0x7fff002003c3 = t756;
    *(uint8_t*)0x7fff002003c2 = t757;
    *(uint8_t*)0x7fff002003c1 = t758;
    *(uint128_t*)0x7fff002003c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002003df = t752;
    *(uint8_t*)0x7fff002003de = t753;
    *(uint8_t*)0x7fff002003dd = t754;
    *(uint8_t*)0x7fff002003dc = t755;
    *(uint8_t*)0x7fff002003db = t756;
    *(uint8_t*)0x7fff002003da = t757;
    *(uint8_t*)0x7fff002003d9 = t758;
    *(uint8_t*)0x7fff002003d8 = t759;
    *(uint8_t*)0x7fff002003d7 = t752;
    *(uint8_t*)0x7fff002003d6 = t753;
    *(uint8_t*)0x7fff002003d5 = t754;
    *(uint8_t*)0x7fff002003d4 = t755;
    *(uint8_t*)0x7fff002003d3 = t756;
    *(uint8_t*)0x7fff002003d2 = t757;
    *(uint8_t*)0x7fff002003d1 = t758;
    *(uint128_t*)0x7fff002003d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t246;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002003ef = t752;
    *(uint8_t*)0x7fff002003ee = t753;
    *(uint8_t*)0x7fff002003ed = t754;
    *(uint8_t*)0x7fff002003ec = t755;
    *(uint8_t*)0x7fff002003eb = t756;
    *(uint8_t*)0x7fff002003ea = t757;
    *(uint8_t*)0x7fff002003e9 = t758;
    *(uint8_t*)0x7fff002003e8 = t759;
    *(uint8_t*)0x7fff002003e7 = t752;
    *(uint8_t*)0x7fff002003e6 = t753;
    *(uint8_t*)0x7fff002003e5 = t754;
    *(uint8_t*)0x7fff002003e4 = t755;
    *(uint8_t*)0x7fff002003e3 = t756;
    *(uint8_t*)0x7fff002003e2 = t757;
    *(uint8_t*)0x7fff002003e1 = t758;
    *(uint128_t*)0x7fff002003e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002003ff = t752;
    *(uint8_t*)0x7fff002003fe = t753;
    *(uint8_t*)0x7fff002003fd = t754;
    *(uint8_t*)0x7fff002003fc = t755;
    *(uint8_t*)0x7fff002003fb = t756;
    *(uint8_t*)0x7fff002003fa = t757;
    *(uint8_t*)0x7fff002003f9 = t758;
    *(uint8_t*)0x7fff002003f8 = t759;
    *(uint8_t*)0x7fff002003f7 = t752;
    *(uint8_t*)0x7fff002003f6 = t753;
    *(uint8_t*)0x7fff002003f5 = t754;
    *(uint8_t*)0x7fff002003f4 = t755;
    *(uint8_t*)0x7fff002003f3 = t756;
    *(uint8_t*)0x7fff002003f2 = t757;
    *(uint8_t*)0x7fff002003f1 = t758;
    *(uint128_t*)0x7fff002003f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020040f = t752;
    *(uint8_t*)0x7fff0020040e = t753;
    *(uint8_t*)0x7fff0020040d = t754;
    *(uint8_t*)0x7fff0020040c = t755;
    *(uint8_t*)0x7fff0020040b = t756;
    *(uint8_t*)0x7fff0020040a = t757;
    *(uint8_t*)0x7fff00200409 = t758;
    *(uint8_t*)0x7fff00200408 = t759;
    *(uint8_t*)0x7fff00200407 = t752;
    *(uint8_t*)0x7fff00200406 = t753;
    *(uint8_t*)0x7fff00200405 = t754;
    *(uint8_t*)0x7fff00200404 = t755;
    *(uint8_t*)0x7fff00200403 = t756;
    *(uint8_t*)0x7fff00200402 = t757;
    *(uint8_t*)0x7fff00200401 = t758;
    *(uint128_t*)0x7fff00200400 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020041f = t752;
    *(uint8_t*)0x7fff0020041e = t753;
    *(uint8_t*)0x7fff0020041d = t754;
    *(uint8_t*)0x7fff0020041c = t755;
    *(uint8_t*)0x7fff0020041b = t756;
    *(uint8_t*)0x7fff0020041a = t757;
    *(uint8_t*)0x7fff00200419 = t758;
    *(uint8_t*)0x7fff00200418 = t759;
    *(uint8_t*)0x7fff00200417 = t752;
    *(uint8_t*)0x7fff00200416 = t753;
    *(uint8_t*)0x7fff00200415 = t754;
    *(uint8_t*)0x7fff00200414 = t755;
    *(uint8_t*)0x7fff00200413 = t756;
    *(uint8_t*)0x7fff00200412 = t757;
    *(uint8_t*)0x7fff00200411 = t758;
    *(uint128_t*)0x7fff00200410 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020042f = t752;
    *(uint8_t*)0x7fff0020042e = t753;
    *(uint8_t*)0x7fff0020042d = t754;
    *(uint8_t*)0x7fff0020042c = t755;
    *(uint8_t*)0x7fff0020042b = t756;
    *(uint8_t*)0x7fff0020042a = t757;
    *(uint8_t*)0x7fff00200429 = t758;
    *(uint8_t*)0x7fff00200428 = t759;
    *(uint8_t*)0x7fff00200427 = t752;
    *(uint8_t*)0x7fff00200426 = t753;
    *(uint8_t*)0x7fff00200425 = t754;
    *(uint8_t*)0x7fff00200424 = t755;
    *(uint8_t*)0x7fff00200423 = t756;
    *(uint8_t*)0x7fff00200422 = t757;
    *(uint8_t*)0x7fff00200421 = t758;
    *(uint128_t*)0x7fff00200420 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020043f = t752;
    *(uint8_t*)0x7fff0020043e = t753;
    *(uint8_t*)0x7fff0020043d = t754;
    *(uint8_t*)0x7fff0020043c = t755;
    *(uint8_t*)0x7fff0020043b = t756;
    *(uint8_t*)0x7fff0020043a = t757;
    *(uint8_t*)0x7fff00200439 = t758;
    *(uint8_t*)0x7fff00200438 = t759;
    *(uint8_t*)0x7fff00200437 = t752;
    *(uint8_t*)0x7fff00200436 = t753;
    *(uint8_t*)0x7fff00200435 = t754;
    *(uint8_t*)0x7fff00200434 = t755;
    *(uint8_t*)0x7fff00200433 = t756;
    *(uint8_t*)0x7fff00200432 = t757;
    *(uint8_t*)0x7fff00200431 = t758;
    *(uint128_t*)0x7fff00200430 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020044f = t752;
    *(uint8_t*)0x7fff0020044e = t753;
    *(uint8_t*)0x7fff0020044d = t754;
    *(uint8_t*)0x7fff0020044c = t755;
    *(uint8_t*)0x7fff0020044b = t756;
    *(uint8_t*)0x7fff0020044a = t757;
    *(uint8_t*)0x7fff00200449 = t758;
    *(uint8_t*)0x7fff00200448 = t759;
    *(uint8_t*)0x7fff00200447 = t752;
    *(uint8_t*)0x7fff00200446 = t753;
    *(uint8_t*)0x7fff00200445 = t754;
    *(uint8_t*)0x7fff00200444 = t755;
    *(uint8_t*)0x7fff00200443 = t756;
    *(uint8_t*)0x7fff00200442 = t757;
    *(uint8_t*)0x7fff00200441 = t758;
    *(uint128_t*)0x7fff00200440 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020045f = t752;
    *(uint8_t*)0x7fff0020045e = t753;
    *(uint8_t*)0x7fff0020045d = t754;
    *(uint8_t*)0x7fff0020045c = t755;
    *(uint8_t*)0x7fff0020045b = t756;
    *(uint8_t*)0x7fff0020045a = t757;
    *(uint8_t*)0x7fff00200459 = t758;
    *(uint8_t*)0x7fff00200458 = t759;
    *(uint8_t*)0x7fff00200457 = t752;
    *(uint8_t*)0x7fff00200456 = t753;
    *(uint8_t*)0x7fff00200455 = t754;
    *(uint8_t*)0x7fff00200454 = t755;
    *(uint8_t*)0x7fff00200453 = t756;
    *(uint8_t*)0x7fff00200452 = t757;
    *(uint8_t*)0x7fff00200451 = t758;
    *(uint128_t*)0x7fff00200450 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t248;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020046f = t752;
    *(uint8_t*)0x7fff0020046e = t753;
    *(uint8_t*)0x7fff0020046d = t754;
    *(uint8_t*)0x7fff0020046c = t755;
    *(uint8_t*)0x7fff0020046b = t756;
    *(uint8_t*)0x7fff0020046a = t757;
    *(uint8_t*)0x7fff00200469 = t758;
    *(uint8_t*)0x7fff00200468 = t759;
    *(uint8_t*)0x7fff00200467 = t752;
    *(uint8_t*)0x7fff00200466 = t753;
    *(uint8_t*)0x7fff00200465 = t754;
    *(uint8_t*)0x7fff00200464 = t755;
    *(uint8_t*)0x7fff00200463 = t756;
    *(uint8_t*)0x7fff00200462 = t757;
    *(uint8_t*)0x7fff00200461 = t758;
    *(uint128_t*)0x7fff00200460 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020047f = t752;
    *(uint8_t*)0x7fff0020047e = t753;
    *(uint8_t*)0x7fff0020047d = t754;
    *(uint8_t*)0x7fff0020047c = t755;
    *(uint8_t*)0x7fff0020047b = t756;
    *(uint8_t*)0x7fff0020047a = t757;
    *(uint8_t*)0x7fff00200479 = t758;
    *(uint8_t*)0x7fff00200478 = t759;
    *(uint8_t*)0x7fff00200477 = t752;
    *(uint8_t*)0x7fff00200476 = t753;
    *(uint8_t*)0x7fff00200475 = t754;
    *(uint8_t*)0x7fff00200474 = t755;
    *(uint8_t*)0x7fff00200473 = t756;
    *(uint8_t*)0x7fff00200472 = t757;
    *(uint8_t*)0x7fff00200471 = t758;
    *(uint128_t*)0x7fff00200470 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020048f = t752;
    *(uint8_t*)0x7fff0020048e = t753;
    *(uint8_t*)0x7fff0020048d = t754;
    *(uint8_t*)0x7fff0020048c = t755;
    *(uint8_t*)0x7fff0020048b = t756;
    *(uint8_t*)0x7fff0020048a = t757;
    *(uint8_t*)0x7fff00200489 = t758;
    *(uint8_t*)0x7fff00200488 = t759;
    *(uint8_t*)0x7fff00200487 = t752;
    *(uint8_t*)0x7fff00200486 = t753;
    *(uint8_t*)0x7fff00200485 = t754;
    *(uint8_t*)0x7fff00200484 = t755;
    *(uint8_t*)0x7fff00200483 = t756;
    *(uint8_t*)0x7fff00200482 = t757;
    *(uint8_t*)0x7fff00200481 = t758;
    *(uint128_t*)0x7fff00200480 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020049f = t752;
    *(uint8_t*)0x7fff0020049e = t753;
    *(uint8_t*)0x7fff0020049d = t754;
    *(uint8_t*)0x7fff0020049c = t755;
    *(uint8_t*)0x7fff0020049b = t756;
    *(uint8_t*)0x7fff0020049a = t757;
    *(uint8_t*)0x7fff00200499 = t758;
    *(uint8_t*)0x7fff00200498 = t759;
    *(uint8_t*)0x7fff00200497 = t752;
    *(uint8_t*)0x7fff00200496 = t753;
    *(uint8_t*)0x7fff00200495 = t754;
    *(uint8_t*)0x7fff00200494 = t755;
    *(uint8_t*)0x7fff00200493 = t756;
    *(uint8_t*)0x7fff00200492 = t757;
    *(uint8_t*)0x7fff00200491 = t758;
    *(uint128_t*)0x7fff00200490 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002004af = t752;
    *(uint8_t*)0x7fff002004ae = t753;
    *(uint8_t*)0x7fff002004ad = t754;
    *(uint8_t*)0x7fff002004ac = t755;
    *(uint8_t*)0x7fff002004ab = t756;
    *(uint8_t*)0x7fff002004aa = t757;
    *(uint8_t*)0x7fff002004a9 = t758;
    *(uint8_t*)0x7fff002004a8 = t759;
    *(uint8_t*)0x7fff002004a7 = t752;
    *(uint8_t*)0x7fff002004a6 = t753;
    *(uint8_t*)0x7fff002004a5 = t754;
    *(uint8_t*)0x7fff002004a4 = t755;
    *(uint8_t*)0x7fff002004a3 = t756;
    *(uint8_t*)0x7fff002004a2 = t757;
    *(uint8_t*)0x7fff002004a1 = t758;
    *(uint128_t*)0x7fff002004a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002004bf = t752;
    *(uint8_t*)0x7fff002004be = t753;
    *(uint8_t*)0x7fff002004bd = t754;
    *(uint8_t*)0x7fff002004bc = t755;
    *(uint8_t*)0x7fff002004bb = t756;
    *(uint8_t*)0x7fff002004ba = t757;
    *(uint8_t*)0x7fff002004b9 = t758;
    *(uint8_t*)0x7fff002004b8 = t759;
    *(uint8_t*)0x7fff002004b7 = t752;
    *(uint8_t*)0x7fff002004b6 = t753;
    *(uint8_t*)0x7fff002004b5 = t754;
    *(uint8_t*)0x7fff002004b4 = t755;
    *(uint8_t*)0x7fff002004b3 = t756;
    *(uint8_t*)0x7fff002004b2 = t757;
    *(uint8_t*)0x7fff002004b1 = t758;
    *(uint128_t*)0x7fff002004b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002004cf = t752;
    *(uint8_t*)0x7fff002004ce = t753;
    *(uint8_t*)0x7fff002004cd = t754;
    *(uint8_t*)0x7fff002004cc = t755;
    *(uint8_t*)0x7fff002004cb = t756;
    *(uint8_t*)0x7fff002004ca = t757;
    *(uint8_t*)0x7fff002004c9 = t758;
    *(uint8_t*)0x7fff002004c8 = t759;
    *(uint8_t*)0x7fff002004c7 = t752;
    *(uint8_t*)0x7fff002004c6 = t753;
    *(uint8_t*)0x7fff002004c5 = t754;
    *(uint8_t*)0x7fff002004c4 = t755;
    *(uint8_t*)0x7fff002004c3 = t756;
    *(uint8_t*)0x7fff002004c2 = t757;
    *(uint8_t*)0x7fff002004c1 = t758;
    *(uint128_t*)0x7fff002004c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002004df = t752;
    *(uint8_t*)0x7fff002004de = t753;
    *(uint8_t*)0x7fff002004dd = t754;
    *(uint8_t*)0x7fff002004dc = t755;
    *(uint8_t*)0x7fff002004db = t756;
    *(uint8_t*)0x7fff002004da = t757;
    *(uint8_t*)0x7fff002004d9 = t758;
    *(uint8_t*)0x7fff002004d8 = t759;
    *(uint8_t*)0x7fff002004d7 = t752;
    *(uint8_t*)0x7fff002004d6 = t753;
    *(uint8_t*)0x7fff002004d5 = t754;
    *(uint8_t*)0x7fff002004d4 = t755;
    *(uint8_t*)0x7fff002004d3 = t756;
    *(uint8_t*)0x7fff002004d2 = t757;
    *(uint8_t*)0x7fff002004d1 = t758;
    *(uint128_t*)0x7fff002004d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t250;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002004ef = t752;
    *(uint8_t*)0x7fff002004ee = t753;
    *(uint8_t*)0x7fff002004ed = t754;
    *(uint8_t*)0x7fff002004ec = t755;
    *(uint8_t*)0x7fff002004eb = t756;
    *(uint8_t*)0x7fff002004ea = t757;
    *(uint8_t*)0x7fff002004e9 = t758;
    *(uint8_t*)0x7fff002004e8 = t759;
    *(uint8_t*)0x7fff002004e7 = t752;
    *(uint8_t*)0x7fff002004e6 = t753;
    *(uint8_t*)0x7fff002004e5 = t754;
    *(uint8_t*)0x7fff002004e4 = t755;
    *(uint8_t*)0x7fff002004e3 = t756;
    *(uint8_t*)0x7fff002004e2 = t757;
    *(uint8_t*)0x7fff002004e1 = t758;
    *(uint128_t*)0x7fff002004e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002004ff = t752;
    *(uint8_t*)0x7fff002004fe = t753;
    *(uint8_t*)0x7fff002004fd = t754;
    *(uint8_t*)0x7fff002004fc = t755;
    *(uint8_t*)0x7fff002004fb = t756;
    *(uint8_t*)0x7fff002004fa = t757;
    *(uint8_t*)0x7fff002004f9 = t758;
    *(uint8_t*)0x7fff002004f8 = t759;
    *(uint8_t*)0x7fff002004f7 = t752;
    *(uint8_t*)0x7fff002004f6 = t753;
    *(uint8_t*)0x7fff002004f5 = t754;
    *(uint8_t*)0x7fff002004f4 = t755;
    *(uint8_t*)0x7fff002004f3 = t756;
    *(uint8_t*)0x7fff002004f2 = t757;
    *(uint8_t*)0x7fff002004f1 = t758;
    *(uint128_t*)0x7fff002004f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020050f = t752;
    *(uint8_t*)0x7fff0020050e = t753;
    *(uint8_t*)0x7fff0020050d = t754;
    *(uint8_t*)0x7fff0020050c = t755;
    *(uint8_t*)0x7fff0020050b = t756;
    *(uint8_t*)0x7fff0020050a = t757;
    *(uint8_t*)0x7fff00200509 = t758;
    *(uint8_t*)0x7fff00200508 = t759;
    *(uint8_t*)0x7fff00200507 = t752;
    *(uint8_t*)0x7fff00200506 = t753;
    *(uint8_t*)0x7fff00200505 = t754;
    *(uint8_t*)0x7fff00200504 = t755;
    *(uint8_t*)0x7fff00200503 = t756;
    *(uint8_t*)0x7fff00200502 = t757;
    *(uint8_t*)0x7fff00200501 = t758;
    *(uint128_t*)0x7fff00200500 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020051f = t752;
    *(uint8_t*)0x7fff0020051e = t753;
    *(uint8_t*)0x7fff0020051d = t754;
    *(uint8_t*)0x7fff0020051c = t755;
    *(uint8_t*)0x7fff0020051b = t756;
    *(uint8_t*)0x7fff0020051a = t757;
    *(uint8_t*)0x7fff00200519 = t758;
    *(uint8_t*)0x7fff00200518 = t759;
    *(uint8_t*)0x7fff00200517 = t752;
    *(uint8_t*)0x7fff00200516 = t753;
    *(uint8_t*)0x7fff00200515 = t754;
    *(uint8_t*)0x7fff00200514 = t755;
    *(uint8_t*)0x7fff00200513 = t756;
    *(uint8_t*)0x7fff00200512 = t757;
    *(uint8_t*)0x7fff00200511 = t758;
    *(uint128_t*)0x7fff00200510 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020052f = t752;
    *(uint8_t*)0x7fff0020052e = t753;
    *(uint8_t*)0x7fff0020052d = t754;
    *(uint8_t*)0x7fff0020052c = t755;
    *(uint8_t*)0x7fff0020052b = t756;
    *(uint8_t*)0x7fff0020052a = t757;
    *(uint8_t*)0x7fff00200529 = t758;
    *(uint8_t*)0x7fff00200528 = t759;
    *(uint8_t*)0x7fff00200527 = t752;
    *(uint8_t*)0x7fff00200526 = t753;
    *(uint8_t*)0x7fff00200525 = t754;
    *(uint8_t*)0x7fff00200524 = t755;
    *(uint8_t*)0x7fff00200523 = t756;
    *(uint8_t*)0x7fff00200522 = t757;
    *(uint8_t*)0x7fff00200521 = t758;
    *(uint128_t*)0x7fff00200520 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020053f = t752;
    *(uint8_t*)0x7fff0020053e = t753;
    *(uint8_t*)0x7fff0020053d = t754;
    *(uint8_t*)0x7fff0020053c = t755;
    *(uint8_t*)0x7fff0020053b = t756;
    *(uint8_t*)0x7fff0020053a = t757;
    *(uint8_t*)0x7fff00200539 = t758;
    *(uint8_t*)0x7fff00200538 = t759;
    *(uint8_t*)0x7fff00200537 = t752;
    *(uint8_t*)0x7fff00200536 = t753;
    *(uint8_t*)0x7fff00200535 = t754;
    *(uint8_t*)0x7fff00200534 = t755;
    *(uint8_t*)0x7fff00200533 = t756;
    *(uint8_t*)0x7fff00200532 = t757;
    *(uint8_t*)0x7fff00200531 = t758;
    *(uint128_t*)0x7fff00200530 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020054f = t752;
    *(uint8_t*)0x7fff0020054e = t753;
    *(uint8_t*)0x7fff0020054d = t754;
    *(uint8_t*)0x7fff0020054c = t755;
    *(uint8_t*)0x7fff0020054b = t756;
    *(uint8_t*)0x7fff0020054a = t757;
    *(uint8_t*)0x7fff00200549 = t758;
    *(uint8_t*)0x7fff00200548 = t759;
    *(uint8_t*)0x7fff00200547 = t752;
    *(uint8_t*)0x7fff00200546 = t753;
    *(uint8_t*)0x7fff00200545 = t754;
    *(uint8_t*)0x7fff00200544 = t755;
    *(uint8_t*)0x7fff00200543 = t756;
    *(uint8_t*)0x7fff00200542 = t757;
    *(uint8_t*)0x7fff00200541 = t758;
    *(uint128_t*)0x7fff00200540 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020055f = t752;
    *(uint8_t*)0x7fff0020055e = t753;
    *(uint8_t*)0x7fff0020055d = t754;
    *(uint8_t*)0x7fff0020055c = t755;
    *(uint8_t*)0x7fff0020055b = t756;
    *(uint8_t*)0x7fff0020055a = t757;
    *(uint8_t*)0x7fff00200559 = t758;
    *(uint8_t*)0x7fff00200558 = t759;
    *(uint8_t*)0x7fff00200557 = t752;
    *(uint8_t*)0x7fff00200556 = t753;
    *(uint8_t*)0x7fff00200555 = t754;
    *(uint8_t*)0x7fff00200554 = t755;
    *(uint8_t*)0x7fff00200553 = t756;
    *(uint8_t*)0x7fff00200552 = t757;
    *(uint8_t*)0x7fff00200551 = t758;
    *(uint128_t*)0x7fff00200550 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t252;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020056f = t752;
    *(uint8_t*)0x7fff0020056e = t753;
    *(uint8_t*)0x7fff0020056d = t754;
    *(uint8_t*)0x7fff0020056c = t755;
    *(uint8_t*)0x7fff0020056b = t756;
    *(uint8_t*)0x7fff0020056a = t757;
    *(uint8_t*)0x7fff00200569 = t758;
    *(uint8_t*)0x7fff00200568 = t759;
    *(uint8_t*)0x7fff00200567 = t752;
    *(uint8_t*)0x7fff00200566 = t753;
    *(uint8_t*)0x7fff00200565 = t754;
    *(uint8_t*)0x7fff00200564 = t755;
    *(uint8_t*)0x7fff00200563 = t756;
    *(uint8_t*)0x7fff00200562 = t757;
    *(uint8_t*)0x7fff00200561 = t758;
    *(uint128_t*)0x7fff00200560 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020057f = t752;
    *(uint8_t*)0x7fff0020057e = t753;
    *(uint8_t*)0x7fff0020057d = t754;
    *(uint8_t*)0x7fff0020057c = t755;
    *(uint8_t*)0x7fff0020057b = t756;
    *(uint8_t*)0x7fff0020057a = t757;
    *(uint8_t*)0x7fff00200579 = t758;
    *(uint8_t*)0x7fff00200578 = t759;
    *(uint8_t*)0x7fff00200577 = t752;
    *(uint8_t*)0x7fff00200576 = t753;
    *(uint8_t*)0x7fff00200575 = t754;
    *(uint8_t*)0x7fff00200574 = t755;
    *(uint8_t*)0x7fff00200573 = t756;
    *(uint8_t*)0x7fff00200572 = t757;
    *(uint8_t*)0x7fff00200571 = t758;
    *(uint128_t*)0x7fff00200570 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020058f = t752;
    *(uint8_t*)0x7fff0020058e = t753;
    *(uint8_t*)0x7fff0020058d = t754;
    *(uint8_t*)0x7fff0020058c = t755;
    *(uint8_t*)0x7fff0020058b = t756;
    *(uint8_t*)0x7fff0020058a = t757;
    *(uint8_t*)0x7fff00200589 = t758;
    *(uint8_t*)0x7fff00200588 = t759;
    *(uint8_t*)0x7fff00200587 = t752;
    *(uint8_t*)0x7fff00200586 = t753;
    *(uint8_t*)0x7fff00200585 = t754;
    *(uint8_t*)0x7fff00200584 = t755;
    *(uint8_t*)0x7fff00200583 = t756;
    *(uint8_t*)0x7fff00200582 = t757;
    *(uint8_t*)0x7fff00200581 = t758;
    *(uint128_t*)0x7fff00200580 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020059f = t752;
    *(uint8_t*)0x7fff0020059e = t753;
    *(uint8_t*)0x7fff0020059d = t754;
    *(uint8_t*)0x7fff0020059c = t755;
    *(uint8_t*)0x7fff0020059b = t756;
    *(uint8_t*)0x7fff0020059a = t757;
    *(uint8_t*)0x7fff00200599 = t758;
    *(uint8_t*)0x7fff00200598 = t759;
    *(uint8_t*)0x7fff00200597 = t752;
    *(uint8_t*)0x7fff00200596 = t753;
    *(uint8_t*)0x7fff00200595 = t754;
    *(uint8_t*)0x7fff00200594 = t755;
    *(uint8_t*)0x7fff00200593 = t756;
    *(uint8_t*)0x7fff00200592 = t757;
    *(uint8_t*)0x7fff00200591 = t758;
    *(uint128_t*)0x7fff00200590 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002005af = t752;
    *(uint8_t*)0x7fff002005ae = t753;
    *(uint8_t*)0x7fff002005ad = t754;
    *(uint8_t*)0x7fff002005ac = t755;
    *(uint8_t*)0x7fff002005ab = t756;
    *(uint8_t*)0x7fff002005aa = t757;
    *(uint8_t*)0x7fff002005a9 = t758;
    *(uint8_t*)0x7fff002005a8 = t759;
    *(uint8_t*)0x7fff002005a7 = t752;
    *(uint8_t*)0x7fff002005a6 = t753;
    *(uint8_t*)0x7fff002005a5 = t754;
    *(uint8_t*)0x7fff002005a4 = t755;
    *(uint8_t*)0x7fff002005a3 = t756;
    *(uint8_t*)0x7fff002005a2 = t757;
    *(uint8_t*)0x7fff002005a1 = t758;
    *(uint128_t*)0x7fff002005a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002005bf = t752;
    *(uint8_t*)0x7fff002005be = t753;
    *(uint8_t*)0x7fff002005bd = t754;
    *(uint8_t*)0x7fff002005bc = t755;
    *(uint8_t*)0x7fff002005bb = t756;
    *(uint8_t*)0x7fff002005ba = t757;
    *(uint8_t*)0x7fff002005b9 = t758;
    *(uint8_t*)0x7fff002005b8 = t759;
    *(uint8_t*)0x7fff002005b7 = t752;
    *(uint8_t*)0x7fff002005b6 = t753;
    *(uint8_t*)0x7fff002005b5 = t754;
    *(uint8_t*)0x7fff002005b4 = t755;
    *(uint8_t*)0x7fff002005b3 = t756;
    *(uint8_t*)0x7fff002005b2 = t757;
    *(uint8_t*)0x7fff002005b1 = t758;
    *(uint128_t*)0x7fff002005b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002005cf = t752;
    *(uint8_t*)0x7fff002005ce = t753;
    *(uint8_t*)0x7fff002005cd = t754;
    *(uint8_t*)0x7fff002005cc = t755;
    *(uint8_t*)0x7fff002005cb = t756;
    *(uint8_t*)0x7fff002005ca = t757;
    *(uint8_t*)0x7fff002005c9 = t758;
    *(uint8_t*)0x7fff002005c8 = t759;
    *(uint8_t*)0x7fff002005c7 = t752;
    *(uint8_t*)0x7fff002005c6 = t753;
    *(uint8_t*)0x7fff002005c5 = t754;
    *(uint8_t*)0x7fff002005c4 = t755;
    *(uint8_t*)0x7fff002005c3 = t756;
    *(uint8_t*)0x7fff002005c2 = t757;
    *(uint8_t*)0x7fff002005c1 = t758;
    *(uint128_t*)0x7fff002005c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002005df = t752;
    *(uint8_t*)0x7fff002005de = t753;
    *(uint8_t*)0x7fff002005dd = t754;
    *(uint8_t*)0x7fff002005dc = t755;
    *(uint8_t*)0x7fff002005db = t756;
    *(uint8_t*)0x7fff002005da = t757;
    *(uint8_t*)0x7fff002005d9 = t758;
    *(uint8_t*)0x7fff002005d8 = t759;
    *(uint8_t*)0x7fff002005d7 = t752;
    *(uint8_t*)0x7fff002005d6 = t753;
    *(uint8_t*)0x7fff002005d5 = t754;
    *(uint8_t*)0x7fff002005d4 = t755;
    *(uint8_t*)0x7fff002005d3 = t756;
    *(uint8_t*)0x7fff002005d2 = t757;
    *(uint8_t*)0x7fff002005d1 = t758;
    *(uint128_t*)0x7fff002005d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t254;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002005ef = t752;
    *(uint8_t*)0x7fff002005ee = t753;
    *(uint8_t*)0x7fff002005ed = t754;
    *(uint8_t*)0x7fff002005ec = t755;
    *(uint8_t*)0x7fff002005eb = t756;
    *(uint8_t*)0x7fff002005ea = t757;
    *(uint8_t*)0x7fff002005e9 = t758;
    *(uint8_t*)0x7fff002005e8 = t759;
    *(uint8_t*)0x7fff002005e7 = t752;
    *(uint8_t*)0x7fff002005e6 = t753;
    *(uint8_t*)0x7fff002005e5 = t754;
    *(uint8_t*)0x7fff002005e4 = t755;
    *(uint8_t*)0x7fff002005e3 = t756;
    *(uint8_t*)0x7fff002005e2 = t757;
    *(uint8_t*)0x7fff002005e1 = t758;
    *(uint128_t*)0x7fff002005e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002005ff = t752;
    *(uint8_t*)0x7fff002005fe = t753;
    *(uint8_t*)0x7fff002005fd = t754;
    *(uint8_t*)0x7fff002005fc = t755;
    *(uint8_t*)0x7fff002005fb = t756;
    *(uint8_t*)0x7fff002005fa = t757;
    *(uint8_t*)0x7fff002005f9 = t758;
    *(uint8_t*)0x7fff002005f8 = t759;
    *(uint8_t*)0x7fff002005f7 = t752;
    *(uint8_t*)0x7fff002005f6 = t753;
    *(uint8_t*)0x7fff002005f5 = t754;
    *(uint8_t*)0x7fff002005f4 = t755;
    *(uint8_t*)0x7fff002005f3 = t756;
    *(uint8_t*)0x7fff002005f2 = t757;
    *(uint8_t*)0x7fff002005f1 = t758;
    *(uint128_t*)0x7fff002005f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020060f = t752;
    *(uint8_t*)0x7fff0020060e = t753;
    *(uint8_t*)0x7fff0020060d = t754;
    *(uint8_t*)0x7fff0020060c = t755;
    *(uint8_t*)0x7fff0020060b = t756;
    *(uint8_t*)0x7fff0020060a = t757;
    *(uint8_t*)0x7fff00200609 = t758;
    *(uint8_t*)0x7fff00200608 = t759;
    *(uint8_t*)0x7fff00200607 = t752;
    *(uint8_t*)0x7fff00200606 = t753;
    *(uint8_t*)0x7fff00200605 = t754;
    *(uint8_t*)0x7fff00200604 = t755;
    *(uint8_t*)0x7fff00200603 = t756;
    *(uint8_t*)0x7fff00200602 = t757;
    *(uint8_t*)0x7fff00200601 = t758;
    *(uint128_t*)0x7fff00200600 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020061f = t752;
    *(uint8_t*)0x7fff0020061e = t753;
    *(uint8_t*)0x7fff0020061d = t754;
    *(uint8_t*)0x7fff0020061c = t755;
    *(uint8_t*)0x7fff0020061b = t756;
    *(uint8_t*)0x7fff0020061a = t757;
    *(uint8_t*)0x7fff00200619 = t758;
    *(uint8_t*)0x7fff00200618 = t759;
    *(uint8_t*)0x7fff00200617 = t752;
    *(uint8_t*)0x7fff00200616 = t753;
    *(uint8_t*)0x7fff00200615 = t754;
    *(uint8_t*)0x7fff00200614 = t755;
    *(uint8_t*)0x7fff00200613 = t756;
    *(uint8_t*)0x7fff00200612 = t757;
    *(uint8_t*)0x7fff00200611 = t758;
    *(uint128_t*)0x7fff00200610 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020062f = t752;
    *(uint8_t*)0x7fff0020062e = t753;
    *(uint8_t*)0x7fff0020062d = t754;
    *(uint8_t*)0x7fff0020062c = t755;
    *(uint8_t*)0x7fff0020062b = t756;
    *(uint8_t*)0x7fff0020062a = t757;
    *(uint8_t*)0x7fff00200629 = t758;
    *(uint8_t*)0x7fff00200628 = t759;
    *(uint8_t*)0x7fff00200627 = t752;
    *(uint8_t*)0x7fff00200626 = t753;
    *(uint8_t*)0x7fff00200625 = t754;
    *(uint8_t*)0x7fff00200624 = t755;
    *(uint8_t*)0x7fff00200623 = t756;
    *(uint8_t*)0x7fff00200622 = t757;
    *(uint8_t*)0x7fff00200621 = t758;
    *(uint128_t*)0x7fff00200620 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020063f = t752;
    *(uint8_t*)0x7fff0020063e = t753;
    *(uint8_t*)0x7fff0020063d = t754;
    *(uint8_t*)0x7fff0020063c = t755;
    *(uint8_t*)0x7fff0020063b = t756;
    *(uint8_t*)0x7fff0020063a = t757;
    *(uint8_t*)0x7fff00200639 = t758;
    *(uint8_t*)0x7fff00200638 = t759;
    *(uint8_t*)0x7fff00200637 = t752;
    *(uint8_t*)0x7fff00200636 = t753;
    *(uint8_t*)0x7fff00200635 = t754;
    *(uint8_t*)0x7fff00200634 = t755;
    *(uint8_t*)0x7fff00200633 = t756;
    *(uint8_t*)0x7fff00200632 = t757;
    *(uint8_t*)0x7fff00200631 = t758;
    *(uint128_t*)0x7fff00200630 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020064f = t752;
    *(uint8_t*)0x7fff0020064e = t753;
    *(uint8_t*)0x7fff0020064d = t754;
    *(uint8_t*)0x7fff0020064c = t755;
    *(uint8_t*)0x7fff0020064b = t756;
    *(uint8_t*)0x7fff0020064a = t757;
    *(uint8_t*)0x7fff00200649 = t758;
    *(uint8_t*)0x7fff00200648 = t759;
    *(uint8_t*)0x7fff00200647 = t752;
    *(uint8_t*)0x7fff00200646 = t753;
    *(uint8_t*)0x7fff00200645 = t754;
    *(uint8_t*)0x7fff00200644 = t755;
    *(uint8_t*)0x7fff00200643 = t756;
    *(uint8_t*)0x7fff00200642 = t757;
    *(uint8_t*)0x7fff00200641 = t758;
    *(uint128_t*)0x7fff00200640 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020065f = t752;
    *(uint8_t*)0x7fff0020065e = t753;
    *(uint8_t*)0x7fff0020065d = t754;
    *(uint8_t*)0x7fff0020065c = t755;
    *(uint8_t*)0x7fff0020065b = t756;
    *(uint8_t*)0x7fff0020065a = t757;
    *(uint8_t*)0x7fff00200659 = t758;
    *(uint8_t*)0x7fff00200658 = t759;
    *(uint8_t*)0x7fff00200657 = t752;
    *(uint8_t*)0x7fff00200656 = t753;
    *(uint8_t*)0x7fff00200655 = t754;
    *(uint8_t*)0x7fff00200654 = t755;
    *(uint8_t*)0x7fff00200653 = t756;
    *(uint8_t*)0x7fff00200652 = t757;
    *(uint8_t*)0x7fff00200651 = t758;
    *(uint128_t*)0x7fff00200650 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t256;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020066f = t752;
    *(uint8_t*)0x7fff0020066e = t753;
    *(uint8_t*)0x7fff0020066d = t754;
    *(uint8_t*)0x7fff0020066c = t755;
    *(uint8_t*)0x7fff0020066b = t756;
    *(uint8_t*)0x7fff0020066a = t757;
    *(uint8_t*)0x7fff00200669 = t758;
    *(uint8_t*)0x7fff00200668 = t759;
    *(uint8_t*)0x7fff00200667 = t752;
    *(uint8_t*)0x7fff00200666 = t753;
    *(uint8_t*)0x7fff00200665 = t754;
    *(uint8_t*)0x7fff00200664 = t755;
    *(uint8_t*)0x7fff00200663 = t756;
    *(uint8_t*)0x7fff00200662 = t757;
    *(uint8_t*)0x7fff00200661 = t758;
    *(uint128_t*)0x7fff00200660 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020067f = t752;
    *(uint8_t*)0x7fff0020067e = t753;
    *(uint8_t*)0x7fff0020067d = t754;
    *(uint8_t*)0x7fff0020067c = t755;
    *(uint8_t*)0x7fff0020067b = t756;
    *(uint8_t*)0x7fff0020067a = t757;
    *(uint8_t*)0x7fff00200679 = t758;
    *(uint8_t*)0x7fff00200678 = t759;
    *(uint8_t*)0x7fff00200677 = t752;
    *(uint8_t*)0x7fff00200676 = t753;
    *(uint8_t*)0x7fff00200675 = t754;
    *(uint8_t*)0x7fff00200674 = t755;
    *(uint8_t*)0x7fff00200673 = t756;
    *(uint8_t*)0x7fff00200672 = t757;
    *(uint8_t*)0x7fff00200671 = t758;
    *(uint128_t*)0x7fff00200670 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020068f = t752;
    *(uint8_t*)0x7fff0020068e = t753;
    *(uint8_t*)0x7fff0020068d = t754;
    *(uint8_t*)0x7fff0020068c = t755;
    *(uint8_t*)0x7fff0020068b = t756;
    *(uint8_t*)0x7fff0020068a = t757;
    *(uint8_t*)0x7fff00200689 = t758;
    *(uint8_t*)0x7fff00200688 = t759;
    *(uint8_t*)0x7fff00200687 = t752;
    *(uint8_t*)0x7fff00200686 = t753;
    *(uint8_t*)0x7fff00200685 = t754;
    *(uint8_t*)0x7fff00200684 = t755;
    *(uint8_t*)0x7fff00200683 = t756;
    *(uint8_t*)0x7fff00200682 = t757;
    *(uint8_t*)0x7fff00200681 = t758;
    *(uint128_t*)0x7fff00200680 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020069f = t752;
    *(uint8_t*)0x7fff0020069e = t753;
    *(uint8_t*)0x7fff0020069d = t754;
    *(uint8_t*)0x7fff0020069c = t755;
    *(uint8_t*)0x7fff0020069b = t756;
    *(uint8_t*)0x7fff0020069a = t757;
    *(uint8_t*)0x7fff00200699 = t758;
    *(uint8_t*)0x7fff00200698 = t759;
    *(uint8_t*)0x7fff00200697 = t752;
    *(uint8_t*)0x7fff00200696 = t753;
    *(uint8_t*)0x7fff00200695 = t754;
    *(uint8_t*)0x7fff00200694 = t755;
    *(uint8_t*)0x7fff00200693 = t756;
    *(uint8_t*)0x7fff00200692 = t757;
    *(uint8_t*)0x7fff00200691 = t758;
    *(uint128_t*)0x7fff00200690 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002006af = t752;
    *(uint8_t*)0x7fff002006ae = t753;
    *(uint8_t*)0x7fff002006ad = t754;
    *(uint8_t*)0x7fff002006ac = t755;
    *(uint8_t*)0x7fff002006ab = t756;
    *(uint8_t*)0x7fff002006aa = t757;
    *(uint8_t*)0x7fff002006a9 = t758;
    *(uint8_t*)0x7fff002006a8 = t759;
    *(uint8_t*)0x7fff002006a7 = t752;
    *(uint8_t*)0x7fff002006a6 = t753;
    *(uint8_t*)0x7fff002006a5 = t754;
    *(uint8_t*)0x7fff002006a4 = t755;
    *(uint8_t*)0x7fff002006a3 = t756;
    *(uint8_t*)0x7fff002006a2 = t757;
    *(uint8_t*)0x7fff002006a1 = t758;
    *(uint128_t*)0x7fff002006a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002006bf = t752;
    *(uint8_t*)0x7fff002006be = t753;
    *(uint8_t*)0x7fff002006bd = t754;
    *(uint8_t*)0x7fff002006bc = t755;
    *(uint8_t*)0x7fff002006bb = t756;
    *(uint8_t*)0x7fff002006ba = t757;
    *(uint8_t*)0x7fff002006b9 = t758;
    *(uint8_t*)0x7fff002006b8 = t759;
    *(uint8_t*)0x7fff002006b7 = t752;
    *(uint8_t*)0x7fff002006b6 = t753;
    *(uint8_t*)0x7fff002006b5 = t754;
    *(uint8_t*)0x7fff002006b4 = t755;
    *(uint8_t*)0x7fff002006b3 = t756;
    *(uint8_t*)0x7fff002006b2 = t757;
    *(uint8_t*)0x7fff002006b1 = t758;
    *(uint128_t*)0x7fff002006b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002006cf = t752;
    *(uint8_t*)0x7fff002006ce = t753;
    *(uint8_t*)0x7fff002006cd = t754;
    *(uint8_t*)0x7fff002006cc = t755;
    *(uint8_t*)0x7fff002006cb = t756;
    *(uint8_t*)0x7fff002006ca = t757;
    *(uint8_t*)0x7fff002006c9 = t758;
    *(uint8_t*)0x7fff002006c8 = t759;
    *(uint8_t*)0x7fff002006c7 = t752;
    *(uint8_t*)0x7fff002006c6 = t753;
    *(uint8_t*)0x7fff002006c5 = t754;
    *(uint8_t*)0x7fff002006c4 = t755;
    *(uint8_t*)0x7fff002006c3 = t756;
    *(uint8_t*)0x7fff002006c2 = t757;
    *(uint8_t*)0x7fff002006c1 = t758;
    *(uint128_t*)0x7fff002006c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002006df = t752;
    *(uint8_t*)0x7fff002006de = t753;
    *(uint8_t*)0x7fff002006dd = t754;
    *(uint8_t*)0x7fff002006dc = t755;
    *(uint8_t*)0x7fff002006db = t756;
    *(uint8_t*)0x7fff002006da = t757;
    *(uint8_t*)0x7fff002006d9 = t758;
    *(uint8_t*)0x7fff002006d8 = t759;
    *(uint8_t*)0x7fff002006d7 = t752;
    *(uint8_t*)0x7fff002006d6 = t753;
    *(uint8_t*)0x7fff002006d5 = t754;
    *(uint8_t*)0x7fff002006d4 = t755;
    *(uint8_t*)0x7fff002006d3 = t756;
    *(uint8_t*)0x7fff002006d2 = t757;
    *(uint8_t*)0x7fff002006d1 = t758;
    *(uint128_t*)0x7fff002006d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t258;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002006ef = t752;
    *(uint8_t*)0x7fff002006ee = t753;
    *(uint8_t*)0x7fff002006ed = t754;
    *(uint8_t*)0x7fff002006ec = t755;
    *(uint8_t*)0x7fff002006eb = t756;
    *(uint8_t*)0x7fff002006ea = t757;
    *(uint8_t*)0x7fff002006e9 = t758;
    *(uint8_t*)0x7fff002006e8 = t759;
    *(uint8_t*)0x7fff002006e7 = t752;
    *(uint8_t*)0x7fff002006e6 = t753;
    *(uint8_t*)0x7fff002006e5 = t754;
    *(uint8_t*)0x7fff002006e4 = t755;
    *(uint8_t*)0x7fff002006e3 = t756;
    *(uint8_t*)0x7fff002006e2 = t757;
    *(uint8_t*)0x7fff002006e1 = t758;
    *(uint128_t*)0x7fff002006e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002006ff = t752;
    *(uint8_t*)0x7fff002006fe = t753;
    *(uint8_t*)0x7fff002006fd = t754;
    *(uint8_t*)0x7fff002006fc = t755;
    *(uint8_t*)0x7fff002006fb = t756;
    *(uint8_t*)0x7fff002006fa = t757;
    *(uint8_t*)0x7fff002006f9 = t758;
    *(uint8_t*)0x7fff002006f8 = t759;
    *(uint8_t*)0x7fff002006f7 = t752;
    *(uint8_t*)0x7fff002006f6 = t753;
    *(uint8_t*)0x7fff002006f5 = t754;
    *(uint8_t*)0x7fff002006f4 = t755;
    *(uint8_t*)0x7fff002006f3 = t756;
    *(uint8_t*)0x7fff002006f2 = t757;
    *(uint8_t*)0x7fff002006f1 = t758;
    *(uint128_t*)0x7fff002006f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020070f = t752;
    *(uint8_t*)0x7fff0020070e = t753;
    *(uint8_t*)0x7fff0020070d = t754;
    *(uint8_t*)0x7fff0020070c = t755;
    *(uint8_t*)0x7fff0020070b = t756;
    *(uint8_t*)0x7fff0020070a = t757;
    *(uint8_t*)0x7fff00200709 = t758;
    *(uint8_t*)0x7fff00200708 = t759;
    *(uint8_t*)0x7fff00200707 = t752;
    *(uint8_t*)0x7fff00200706 = t753;
    *(uint8_t*)0x7fff00200705 = t754;
    *(uint8_t*)0x7fff00200704 = t755;
    *(uint8_t*)0x7fff00200703 = t756;
    *(uint8_t*)0x7fff00200702 = t757;
    *(uint8_t*)0x7fff00200701 = t758;
    *(uint128_t*)0x7fff00200700 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020071f = t752;
    *(uint8_t*)0x7fff0020071e = t753;
    *(uint8_t*)0x7fff0020071d = t754;
    *(uint8_t*)0x7fff0020071c = t755;
    *(uint8_t*)0x7fff0020071b = t756;
    *(uint8_t*)0x7fff0020071a = t757;
    *(uint8_t*)0x7fff00200719 = t758;
    *(uint8_t*)0x7fff00200718 = t759;
    *(uint8_t*)0x7fff00200717 = t752;
    *(uint8_t*)0x7fff00200716 = t753;
    *(uint8_t*)0x7fff00200715 = t754;
    *(uint8_t*)0x7fff00200714 = t755;
    *(uint8_t*)0x7fff00200713 = t756;
    *(uint8_t*)0x7fff00200712 = t757;
    *(uint8_t*)0x7fff00200711 = t758;
    *(uint128_t*)0x7fff00200710 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020072f = t752;
    *(uint8_t*)0x7fff0020072e = t753;
    *(uint8_t*)0x7fff0020072d = t754;
    *(uint8_t*)0x7fff0020072c = t755;
    *(uint8_t*)0x7fff0020072b = t756;
    *(uint8_t*)0x7fff0020072a = t757;
    *(uint8_t*)0x7fff00200729 = t758;
    *(uint8_t*)0x7fff00200728 = t759;
    *(uint8_t*)0x7fff00200727 = t752;
    *(uint8_t*)0x7fff00200726 = t753;
    *(uint8_t*)0x7fff00200725 = t754;
    *(uint8_t*)0x7fff00200724 = t755;
    *(uint8_t*)0x7fff00200723 = t756;
    *(uint8_t*)0x7fff00200722 = t757;
    *(uint8_t*)0x7fff00200721 = t758;
    *(uint128_t*)0x7fff00200720 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020073f = t752;
    *(uint8_t*)0x7fff0020073e = t753;
    *(uint8_t*)0x7fff0020073d = t754;
    *(uint8_t*)0x7fff0020073c = t755;
    *(uint8_t*)0x7fff0020073b = t756;
    *(uint8_t*)0x7fff0020073a = t757;
    *(uint8_t*)0x7fff00200739 = t758;
    *(uint8_t*)0x7fff00200738 = t759;
    *(uint8_t*)0x7fff00200737 = t752;
    *(uint8_t*)0x7fff00200736 = t753;
    *(uint8_t*)0x7fff00200735 = t754;
    *(uint8_t*)0x7fff00200734 = t755;
    *(uint8_t*)0x7fff00200733 = t756;
    *(uint8_t*)0x7fff00200732 = t757;
    *(uint8_t*)0x7fff00200731 = t758;
    *(uint128_t*)0x7fff00200730 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020074f = t752;
    *(uint8_t*)0x7fff0020074e = t753;
    *(uint8_t*)0x7fff0020074d = t754;
    *(uint8_t*)0x7fff0020074c = t755;
    *(uint8_t*)0x7fff0020074b = t756;
    *(uint8_t*)0x7fff0020074a = t757;
    *(uint8_t*)0x7fff00200749 = t758;
    *(uint8_t*)0x7fff00200748 = t759;
    *(uint8_t*)0x7fff00200747 = t752;
    *(uint8_t*)0x7fff00200746 = t753;
    *(uint8_t*)0x7fff00200745 = t754;
    *(uint8_t*)0x7fff00200744 = t755;
    *(uint8_t*)0x7fff00200743 = t756;
    *(uint8_t*)0x7fff00200742 = t757;
    *(uint8_t*)0x7fff00200741 = t758;
    *(uint128_t*)0x7fff00200740 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020075f = t752;
    *(uint8_t*)0x7fff0020075e = t753;
    *(uint8_t*)0x7fff0020075d = t754;
    *(uint8_t*)0x7fff0020075c = t755;
    *(uint8_t*)0x7fff0020075b = t756;
    *(uint8_t*)0x7fff0020075a = t757;
    *(uint8_t*)0x7fff00200759 = t758;
    *(uint8_t*)0x7fff00200758 = t759;
    *(uint8_t*)0x7fff00200757 = t752;
    *(uint8_t*)0x7fff00200756 = t753;
    *(uint8_t*)0x7fff00200755 = t754;
    *(uint8_t*)0x7fff00200754 = t755;
    *(uint8_t*)0x7fff00200753 = t756;
    *(uint8_t*)0x7fff00200752 = t757;
    *(uint8_t*)0x7fff00200751 = t758;
    *(uint128_t*)0x7fff00200750 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t260;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020076f = t752;
    *(uint8_t*)0x7fff0020076e = t753;
    *(uint8_t*)0x7fff0020076d = t754;
    *(uint8_t*)0x7fff0020076c = t755;
    *(uint8_t*)0x7fff0020076b = t756;
    *(uint8_t*)0x7fff0020076a = t757;
    *(uint8_t*)0x7fff00200769 = t758;
    *(uint8_t*)0x7fff00200768 = t759;
    *(uint8_t*)0x7fff00200767 = t752;
    *(uint8_t*)0x7fff00200766 = t753;
    *(uint8_t*)0x7fff00200765 = t754;
    *(uint8_t*)0x7fff00200764 = t755;
    *(uint8_t*)0x7fff00200763 = t756;
    *(uint8_t*)0x7fff00200762 = t757;
    *(uint8_t*)0x7fff00200761 = t758;
    *(uint128_t*)0x7fff00200760 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020077f = t752;
    *(uint8_t*)0x7fff0020077e = t753;
    *(uint8_t*)0x7fff0020077d = t754;
    *(uint8_t*)0x7fff0020077c = t755;
    *(uint8_t*)0x7fff0020077b = t756;
    *(uint8_t*)0x7fff0020077a = t757;
    *(uint8_t*)0x7fff00200779 = t758;
    *(uint8_t*)0x7fff00200778 = t759;
    *(uint8_t*)0x7fff00200777 = t752;
    *(uint8_t*)0x7fff00200776 = t753;
    *(uint8_t*)0x7fff00200775 = t754;
    *(uint8_t*)0x7fff00200774 = t755;
    *(uint8_t*)0x7fff00200773 = t756;
    *(uint8_t*)0x7fff00200772 = t757;
    *(uint8_t*)0x7fff00200771 = t758;
    *(uint128_t*)0x7fff00200770 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020078f = t752;
    *(uint8_t*)0x7fff0020078e = t753;
    *(uint8_t*)0x7fff0020078d = t754;
    *(uint8_t*)0x7fff0020078c = t755;
    *(uint8_t*)0x7fff0020078b = t756;
    *(uint8_t*)0x7fff0020078a = t757;
    *(uint8_t*)0x7fff00200789 = t758;
    *(uint8_t*)0x7fff00200788 = t759;
    *(uint8_t*)0x7fff00200787 = t752;
    *(uint8_t*)0x7fff00200786 = t753;
    *(uint8_t*)0x7fff00200785 = t754;
    *(uint8_t*)0x7fff00200784 = t755;
    *(uint8_t*)0x7fff00200783 = t756;
    *(uint8_t*)0x7fff00200782 = t757;
    *(uint8_t*)0x7fff00200781 = t758;
    *(uint128_t*)0x7fff00200780 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020079f = t752;
    *(uint8_t*)0x7fff0020079e = t753;
    *(uint8_t*)0x7fff0020079d = t754;
    *(uint8_t*)0x7fff0020079c = t755;
    *(uint8_t*)0x7fff0020079b = t756;
    *(uint8_t*)0x7fff0020079a = t757;
    *(uint8_t*)0x7fff00200799 = t758;
    *(uint8_t*)0x7fff00200798 = t759;
    *(uint8_t*)0x7fff00200797 = t752;
    *(uint8_t*)0x7fff00200796 = t753;
    *(uint8_t*)0x7fff00200795 = t754;
    *(uint8_t*)0x7fff00200794 = t755;
    *(uint8_t*)0x7fff00200793 = t756;
    *(uint8_t*)0x7fff00200792 = t757;
    *(uint8_t*)0x7fff00200791 = t758;
    *(uint128_t*)0x7fff00200790 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002007af = t752;
    *(uint8_t*)0x7fff002007ae = t753;
    *(uint8_t*)0x7fff002007ad = t754;
    *(uint8_t*)0x7fff002007ac = t755;
    *(uint8_t*)0x7fff002007ab = t756;
    *(uint8_t*)0x7fff002007aa = t757;
    *(uint8_t*)0x7fff002007a9 = t758;
    *(uint8_t*)0x7fff002007a8 = t759;
    *(uint8_t*)0x7fff002007a7 = t752;
    *(uint8_t*)0x7fff002007a6 = t753;
    *(uint8_t*)0x7fff002007a5 = t754;
    *(uint8_t*)0x7fff002007a4 = t755;
    *(uint8_t*)0x7fff002007a3 = t756;
    *(uint8_t*)0x7fff002007a2 = t757;
    *(uint8_t*)0x7fff002007a1 = t758;
    *(uint128_t*)0x7fff002007a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002007bf = t752;
    *(uint8_t*)0x7fff002007be = t753;
    *(uint8_t*)0x7fff002007bd = t754;
    *(uint8_t*)0x7fff002007bc = t755;
    *(uint8_t*)0x7fff002007bb = t756;
    *(uint8_t*)0x7fff002007ba = t757;
    *(uint8_t*)0x7fff002007b9 = t758;
    *(uint8_t*)0x7fff002007b8 = t759;
    *(uint8_t*)0x7fff002007b7 = t752;
    *(uint8_t*)0x7fff002007b6 = t753;
    *(uint8_t*)0x7fff002007b5 = t754;
    *(uint8_t*)0x7fff002007b4 = t755;
    *(uint8_t*)0x7fff002007b3 = t756;
    *(uint8_t*)0x7fff002007b2 = t757;
    *(uint8_t*)0x7fff002007b1 = t758;
    *(uint128_t*)0x7fff002007b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002007cf = t752;
    *(uint8_t*)0x7fff002007ce = t753;
    *(uint8_t*)0x7fff002007cd = t754;
    *(uint8_t*)0x7fff002007cc = t755;
    *(uint8_t*)0x7fff002007cb = t756;
    *(uint8_t*)0x7fff002007ca = t757;
    *(uint8_t*)0x7fff002007c9 = t758;
    *(uint8_t*)0x7fff002007c8 = t759;
    *(uint8_t*)0x7fff002007c7 = t752;
    *(uint8_t*)0x7fff002007c6 = t753;
    *(uint8_t*)0x7fff002007c5 = t754;
    *(uint8_t*)0x7fff002007c4 = t755;
    *(uint8_t*)0x7fff002007c3 = t756;
    *(uint8_t*)0x7fff002007c2 = t757;
    *(uint8_t*)0x7fff002007c1 = t758;
    *(uint128_t*)0x7fff002007c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002007df = t752;
    *(uint8_t*)0x7fff002007de = t753;
    *(uint8_t*)0x7fff002007dd = t754;
    *(uint8_t*)0x7fff002007dc = t755;
    *(uint8_t*)0x7fff002007db = t756;
    *(uint8_t*)0x7fff002007da = t757;
    *(uint8_t*)0x7fff002007d9 = t758;
    *(uint8_t*)0x7fff002007d8 = t759;
    *(uint8_t*)0x7fff002007d7 = t752;
    *(uint8_t*)0x7fff002007d6 = t753;
    *(uint8_t*)0x7fff002007d5 = t754;
    *(uint8_t*)0x7fff002007d4 = t755;
    *(uint8_t*)0x7fff002007d3 = t756;
    *(uint8_t*)0x7fff002007d2 = t757;
    *(uint8_t*)0x7fff002007d1 = t758;
    *(uint128_t*)0x7fff002007d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t262;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002007ef = t752;
    *(uint8_t*)0x7fff002007ee = t753;
    *(uint8_t*)0x7fff002007ed = t754;
    *(uint8_t*)0x7fff002007ec = t755;
    *(uint8_t*)0x7fff002007eb = t756;
    *(uint8_t*)0x7fff002007ea = t757;
    *(uint8_t*)0x7fff002007e9 = t758;
    *(uint8_t*)0x7fff002007e8 = t759;
    *(uint8_t*)0x7fff002007e7 = t752;
    *(uint8_t*)0x7fff002007e6 = t753;
    *(uint8_t*)0x7fff002007e5 = t754;
    *(uint8_t*)0x7fff002007e4 = t755;
    *(uint8_t*)0x7fff002007e3 = t756;
    *(uint8_t*)0x7fff002007e2 = t757;
    *(uint8_t*)0x7fff002007e1 = t758;
    *(uint128_t*)0x7fff002007e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002007ff = t752;
    *(uint8_t*)0x7fff002007fe = t753;
    *(uint8_t*)0x7fff002007fd = t754;
    *(uint8_t*)0x7fff002007fc = t755;
    *(uint8_t*)0x7fff002007fb = t756;
    *(uint8_t*)0x7fff002007fa = t757;
    *(uint8_t*)0x7fff002007f9 = t758;
    *(uint8_t*)0x7fff002007f8 = t759;
    *(uint8_t*)0x7fff002007f7 = t752;
    *(uint8_t*)0x7fff002007f6 = t753;
    *(uint8_t*)0x7fff002007f5 = t754;
    *(uint8_t*)0x7fff002007f4 = t755;
    *(uint8_t*)0x7fff002007f3 = t756;
    *(uint8_t*)0x7fff002007f2 = t757;
    *(uint8_t*)0x7fff002007f1 = t758;
    *(uint128_t*)0x7fff002007f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020080f = t752;
    *(uint8_t*)0x7fff0020080e = t753;
    *(uint8_t*)0x7fff0020080d = t754;
    *(uint8_t*)0x7fff0020080c = t755;
    *(uint8_t*)0x7fff0020080b = t756;
    *(uint8_t*)0x7fff0020080a = t757;
    *(uint8_t*)0x7fff00200809 = t758;
    *(uint8_t*)0x7fff00200808 = t759;
    *(uint8_t*)0x7fff00200807 = t752;
    *(uint8_t*)0x7fff00200806 = t753;
    *(uint8_t*)0x7fff00200805 = t754;
    *(uint8_t*)0x7fff00200804 = t755;
    *(uint8_t*)0x7fff00200803 = t756;
    *(uint8_t*)0x7fff00200802 = t757;
    *(uint8_t*)0x7fff00200801 = t758;
    *(uint128_t*)0x7fff00200800 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020081f = t752;
    *(uint8_t*)0x7fff0020081e = t753;
    *(uint8_t*)0x7fff0020081d = t754;
    *(uint8_t*)0x7fff0020081c = t755;
    *(uint8_t*)0x7fff0020081b = t756;
    *(uint8_t*)0x7fff0020081a = t757;
    *(uint8_t*)0x7fff00200819 = t758;
    *(uint8_t*)0x7fff00200818 = t759;
    *(uint8_t*)0x7fff00200817 = t752;
    *(uint8_t*)0x7fff00200816 = t753;
    *(uint8_t*)0x7fff00200815 = t754;
    *(uint8_t*)0x7fff00200814 = t755;
    *(uint8_t*)0x7fff00200813 = t756;
    *(uint8_t*)0x7fff00200812 = t757;
    *(uint8_t*)0x7fff00200811 = t758;
    *(uint128_t*)0x7fff00200810 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020082f = t752;
    *(uint8_t*)0x7fff0020082e = t753;
    *(uint8_t*)0x7fff0020082d = t754;
    *(uint8_t*)0x7fff0020082c = t755;
    *(uint8_t*)0x7fff0020082b = t756;
    *(uint8_t*)0x7fff0020082a = t757;
    *(uint8_t*)0x7fff00200829 = t758;
    *(uint8_t*)0x7fff00200828 = t759;
    *(uint8_t*)0x7fff00200827 = t752;
    *(uint8_t*)0x7fff00200826 = t753;
    *(uint8_t*)0x7fff00200825 = t754;
    *(uint8_t*)0x7fff00200824 = t755;
    *(uint8_t*)0x7fff00200823 = t756;
    *(uint8_t*)0x7fff00200822 = t757;
    *(uint8_t*)0x7fff00200821 = t758;
    *(uint128_t*)0x7fff00200820 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020083f = t752;
    *(uint8_t*)0x7fff0020083e = t753;
    *(uint8_t*)0x7fff0020083d = t754;
    *(uint8_t*)0x7fff0020083c = t755;
    *(uint8_t*)0x7fff0020083b = t756;
    *(uint8_t*)0x7fff0020083a = t757;
    *(uint8_t*)0x7fff00200839 = t758;
    *(uint8_t*)0x7fff00200838 = t759;
    *(uint8_t*)0x7fff00200837 = t752;
    *(uint8_t*)0x7fff00200836 = t753;
    *(uint8_t*)0x7fff00200835 = t754;
    *(uint8_t*)0x7fff00200834 = t755;
    *(uint8_t*)0x7fff00200833 = t756;
    *(uint8_t*)0x7fff00200832 = t757;
    *(uint8_t*)0x7fff00200831 = t758;
    *(uint128_t*)0x7fff00200830 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020084f = t752;
    *(uint8_t*)0x7fff0020084e = t753;
    *(uint8_t*)0x7fff0020084d = t754;
    *(uint8_t*)0x7fff0020084c = t755;
    *(uint8_t*)0x7fff0020084b = t756;
    *(uint8_t*)0x7fff0020084a = t757;
    *(uint8_t*)0x7fff00200849 = t758;
    *(uint8_t*)0x7fff00200848 = t759;
    *(uint8_t*)0x7fff00200847 = t752;
    *(uint8_t*)0x7fff00200846 = t753;
    *(uint8_t*)0x7fff00200845 = t754;
    *(uint8_t*)0x7fff00200844 = t755;
    *(uint8_t*)0x7fff00200843 = t756;
    *(uint8_t*)0x7fff00200842 = t757;
    *(uint8_t*)0x7fff00200841 = t758;
    *(uint128_t*)0x7fff00200840 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020085f = t752;
    *(uint8_t*)0x7fff0020085e = t753;
    *(uint8_t*)0x7fff0020085d = t754;
    *(uint8_t*)0x7fff0020085c = t755;
    *(uint8_t*)0x7fff0020085b = t756;
    *(uint8_t*)0x7fff0020085a = t757;
    *(uint8_t*)0x7fff00200859 = t758;
    *(uint8_t*)0x7fff00200858 = t759;
    *(uint8_t*)0x7fff00200857 = t752;
    *(uint8_t*)0x7fff00200856 = t753;
    *(uint8_t*)0x7fff00200855 = t754;
    *(uint8_t*)0x7fff00200854 = t755;
    *(uint8_t*)0x7fff00200853 = t756;
    *(uint8_t*)0x7fff00200852 = t757;
    *(uint8_t*)0x7fff00200851 = t758;
    *(uint128_t*)0x7fff00200850 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t264;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020086f = t752;
    *(uint8_t*)0x7fff0020086e = t753;
    *(uint8_t*)0x7fff0020086d = t754;
    *(uint8_t*)0x7fff0020086c = t755;
    *(uint8_t*)0x7fff0020086b = t756;
    *(uint8_t*)0x7fff0020086a = t757;
    *(uint8_t*)0x7fff00200869 = t758;
    *(uint8_t*)0x7fff00200868 = t759;
    *(uint8_t*)0x7fff00200867 = t752;
    *(uint8_t*)0x7fff00200866 = t753;
    *(uint8_t*)0x7fff00200865 = t754;
    *(uint8_t*)0x7fff00200864 = t755;
    *(uint8_t*)0x7fff00200863 = t756;
    *(uint8_t*)0x7fff00200862 = t757;
    *(uint8_t*)0x7fff00200861 = t758;
    *(uint128_t*)0x7fff00200860 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020087f = t752;
    *(uint8_t*)0x7fff0020087e = t753;
    *(uint8_t*)0x7fff0020087d = t754;
    *(uint8_t*)0x7fff0020087c = t755;
    *(uint8_t*)0x7fff0020087b = t756;
    *(uint8_t*)0x7fff0020087a = t757;
    *(uint8_t*)0x7fff00200879 = t758;
    *(uint8_t*)0x7fff00200878 = t759;
    *(uint8_t*)0x7fff00200877 = t752;
    *(uint8_t*)0x7fff00200876 = t753;
    *(uint8_t*)0x7fff00200875 = t754;
    *(uint8_t*)0x7fff00200874 = t755;
    *(uint8_t*)0x7fff00200873 = t756;
    *(uint8_t*)0x7fff00200872 = t757;
    *(uint8_t*)0x7fff00200871 = t758;
    *(uint128_t*)0x7fff00200870 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020088f = t752;
    *(uint8_t*)0x7fff0020088e = t753;
    *(uint8_t*)0x7fff0020088d = t754;
    *(uint8_t*)0x7fff0020088c = t755;
    *(uint8_t*)0x7fff0020088b = t756;
    *(uint8_t*)0x7fff0020088a = t757;
    *(uint8_t*)0x7fff00200889 = t758;
    *(uint8_t*)0x7fff00200888 = t759;
    *(uint8_t*)0x7fff00200887 = t752;
    *(uint8_t*)0x7fff00200886 = t753;
    *(uint8_t*)0x7fff00200885 = t754;
    *(uint8_t*)0x7fff00200884 = t755;
    *(uint8_t*)0x7fff00200883 = t756;
    *(uint8_t*)0x7fff00200882 = t757;
    *(uint8_t*)0x7fff00200881 = t758;
    *(uint128_t*)0x7fff00200880 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020089f = t752;
    *(uint8_t*)0x7fff0020089e = t753;
    *(uint8_t*)0x7fff0020089d = t754;
    *(uint8_t*)0x7fff0020089c = t755;
    *(uint8_t*)0x7fff0020089b = t756;
    *(uint8_t*)0x7fff0020089a = t757;
    *(uint8_t*)0x7fff00200899 = t758;
    *(uint8_t*)0x7fff00200898 = t759;
    *(uint8_t*)0x7fff00200897 = t752;
    *(uint8_t*)0x7fff00200896 = t753;
    *(uint8_t*)0x7fff00200895 = t754;
    *(uint8_t*)0x7fff00200894 = t755;
    *(uint8_t*)0x7fff00200893 = t756;
    *(uint8_t*)0x7fff00200892 = t757;
    *(uint8_t*)0x7fff00200891 = t758;
    *(uint128_t*)0x7fff00200890 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002008af = t752;
    *(uint8_t*)0x7fff002008ae = t753;
    *(uint8_t*)0x7fff002008ad = t754;
    *(uint8_t*)0x7fff002008ac = t755;
    *(uint8_t*)0x7fff002008ab = t756;
    *(uint8_t*)0x7fff002008aa = t757;
    *(uint8_t*)0x7fff002008a9 = t758;
    *(uint8_t*)0x7fff002008a8 = t759;
    *(uint8_t*)0x7fff002008a7 = t752;
    *(uint8_t*)0x7fff002008a6 = t753;
    *(uint8_t*)0x7fff002008a5 = t754;
    *(uint8_t*)0x7fff002008a4 = t755;
    *(uint8_t*)0x7fff002008a3 = t756;
    *(uint8_t*)0x7fff002008a2 = t757;
    *(uint8_t*)0x7fff002008a1 = t758;
    *(uint128_t*)0x7fff002008a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002008bf = t752;
    *(uint8_t*)0x7fff002008be = t753;
    *(uint8_t*)0x7fff002008bd = t754;
    *(uint8_t*)0x7fff002008bc = t755;
    *(uint8_t*)0x7fff002008bb = t756;
    *(uint8_t*)0x7fff002008ba = t757;
    *(uint8_t*)0x7fff002008b9 = t758;
    *(uint8_t*)0x7fff002008b8 = t759;
    *(uint8_t*)0x7fff002008b7 = t752;
    *(uint8_t*)0x7fff002008b6 = t753;
    *(uint8_t*)0x7fff002008b5 = t754;
    *(uint8_t*)0x7fff002008b4 = t755;
    *(uint8_t*)0x7fff002008b3 = t756;
    *(uint8_t*)0x7fff002008b2 = t757;
    *(uint8_t*)0x7fff002008b1 = t758;
    *(uint128_t*)0x7fff002008b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002008cf = t752;
    *(uint8_t*)0x7fff002008ce = t753;
    *(uint8_t*)0x7fff002008cd = t754;
    *(uint8_t*)0x7fff002008cc = t755;
    *(uint8_t*)0x7fff002008cb = t756;
    *(uint8_t*)0x7fff002008ca = t757;
    *(uint8_t*)0x7fff002008c9 = t758;
    *(uint8_t*)0x7fff002008c8 = t759;
    *(uint8_t*)0x7fff002008c7 = t752;
    *(uint8_t*)0x7fff002008c6 = t753;
    *(uint8_t*)0x7fff002008c5 = t754;
    *(uint8_t*)0x7fff002008c4 = t755;
    *(uint8_t*)0x7fff002008c3 = t756;
    *(uint8_t*)0x7fff002008c2 = t757;
    *(uint8_t*)0x7fff002008c1 = t758;
    *(uint128_t*)0x7fff002008c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002008df = t752;
    *(uint8_t*)0x7fff002008de = t753;
    *(uint8_t*)0x7fff002008dd = t754;
    *(uint8_t*)0x7fff002008dc = t755;
    *(uint8_t*)0x7fff002008db = t756;
    *(uint8_t*)0x7fff002008da = t757;
    *(uint8_t*)0x7fff002008d9 = t758;
    *(uint8_t*)0x7fff002008d8 = t759;
    *(uint8_t*)0x7fff002008d7 = t752;
    *(uint8_t*)0x7fff002008d6 = t753;
    *(uint8_t*)0x7fff002008d5 = t754;
    *(uint8_t*)0x7fff002008d4 = t755;
    *(uint8_t*)0x7fff002008d3 = t756;
    *(uint8_t*)0x7fff002008d2 = t757;
    *(uint8_t*)0x7fff002008d1 = t758;
    *(uint128_t*)0x7fff002008d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t266;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002008ef = t752;
    *(uint8_t*)0x7fff002008ee = t753;
    *(uint8_t*)0x7fff002008ed = t754;
    *(uint8_t*)0x7fff002008ec = t755;
    *(uint8_t*)0x7fff002008eb = t756;
    *(uint8_t*)0x7fff002008ea = t757;
    *(uint8_t*)0x7fff002008e9 = t758;
    *(uint8_t*)0x7fff002008e8 = t759;
    *(uint8_t*)0x7fff002008e7 = t752;
    *(uint8_t*)0x7fff002008e6 = t753;
    *(uint8_t*)0x7fff002008e5 = t754;
    *(uint8_t*)0x7fff002008e4 = t755;
    *(uint8_t*)0x7fff002008e3 = t756;
    *(uint8_t*)0x7fff002008e2 = t757;
    *(uint8_t*)0x7fff002008e1 = t758;
    *(uint128_t*)0x7fff002008e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002008ff = t752;
    *(uint8_t*)0x7fff002008fe = t753;
    *(uint8_t*)0x7fff002008fd = t754;
    *(uint8_t*)0x7fff002008fc = t755;
    *(uint8_t*)0x7fff002008fb = t756;
    *(uint8_t*)0x7fff002008fa = t757;
    *(uint8_t*)0x7fff002008f9 = t758;
    *(uint8_t*)0x7fff002008f8 = t759;
    *(uint8_t*)0x7fff002008f7 = t752;
    *(uint8_t*)0x7fff002008f6 = t753;
    *(uint8_t*)0x7fff002008f5 = t754;
    *(uint8_t*)0x7fff002008f4 = t755;
    *(uint8_t*)0x7fff002008f3 = t756;
    *(uint8_t*)0x7fff002008f2 = t757;
    *(uint8_t*)0x7fff002008f1 = t758;
    *(uint128_t*)0x7fff002008f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020090f = t752;
    *(uint8_t*)0x7fff0020090e = t753;
    *(uint8_t*)0x7fff0020090d = t754;
    *(uint8_t*)0x7fff0020090c = t755;
    *(uint8_t*)0x7fff0020090b = t756;
    *(uint8_t*)0x7fff0020090a = t757;
    *(uint8_t*)0x7fff00200909 = t758;
    *(uint8_t*)0x7fff00200908 = t759;
    *(uint8_t*)0x7fff00200907 = t752;
    *(uint8_t*)0x7fff00200906 = t753;
    *(uint8_t*)0x7fff00200905 = t754;
    *(uint8_t*)0x7fff00200904 = t755;
    *(uint8_t*)0x7fff00200903 = t756;
    *(uint8_t*)0x7fff00200902 = t757;
    *(uint8_t*)0x7fff00200901 = t758;
    *(uint128_t*)0x7fff00200900 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020091f = t752;
    *(uint8_t*)0x7fff0020091e = t753;
    *(uint8_t*)0x7fff0020091d = t754;
    *(uint8_t*)0x7fff0020091c = t755;
    *(uint8_t*)0x7fff0020091b = t756;
    *(uint8_t*)0x7fff0020091a = t757;
    *(uint8_t*)0x7fff00200919 = t758;
    *(uint8_t*)0x7fff00200918 = t759;
    *(uint8_t*)0x7fff00200917 = t752;
    *(uint8_t*)0x7fff00200916 = t753;
    *(uint8_t*)0x7fff00200915 = t754;
    *(uint8_t*)0x7fff00200914 = t755;
    *(uint8_t*)0x7fff00200913 = t756;
    *(uint8_t*)0x7fff00200912 = t757;
    *(uint8_t*)0x7fff00200911 = t758;
    *(uint128_t*)0x7fff00200910 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020092f = t752;
    *(uint8_t*)0x7fff0020092e = t753;
    *(uint8_t*)0x7fff0020092d = t754;
    *(uint8_t*)0x7fff0020092c = t755;
    *(uint8_t*)0x7fff0020092b = t756;
    *(uint8_t*)0x7fff0020092a = t757;
    *(uint8_t*)0x7fff00200929 = t758;
    *(uint8_t*)0x7fff00200928 = t759;
    *(uint8_t*)0x7fff00200927 = t752;
    *(uint8_t*)0x7fff00200926 = t753;
    *(uint8_t*)0x7fff00200925 = t754;
    *(uint8_t*)0x7fff00200924 = t755;
    *(uint8_t*)0x7fff00200923 = t756;
    *(uint8_t*)0x7fff00200922 = t757;
    *(uint8_t*)0x7fff00200921 = t758;
    *(uint128_t*)0x7fff00200920 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020093f = t752;
    *(uint8_t*)0x7fff0020093e = t753;
    *(uint8_t*)0x7fff0020093d = t754;
    *(uint8_t*)0x7fff0020093c = t755;
    *(uint8_t*)0x7fff0020093b = t756;
    *(uint8_t*)0x7fff0020093a = t757;
    *(uint8_t*)0x7fff00200939 = t758;
    *(uint8_t*)0x7fff00200938 = t759;
    *(uint8_t*)0x7fff00200937 = t752;
    *(uint8_t*)0x7fff00200936 = t753;
    *(uint8_t*)0x7fff00200935 = t754;
    *(uint8_t*)0x7fff00200934 = t755;
    *(uint8_t*)0x7fff00200933 = t756;
    *(uint8_t*)0x7fff00200932 = t757;
    *(uint8_t*)0x7fff00200931 = t758;
    *(uint128_t*)0x7fff00200930 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020094f = t752;
    *(uint8_t*)0x7fff0020094e = t753;
    *(uint8_t*)0x7fff0020094d = t754;
    *(uint8_t*)0x7fff0020094c = t755;
    *(uint8_t*)0x7fff0020094b = t756;
    *(uint8_t*)0x7fff0020094a = t757;
    *(uint8_t*)0x7fff00200949 = t758;
    *(uint8_t*)0x7fff00200948 = t759;
    *(uint8_t*)0x7fff00200947 = t752;
    *(uint8_t*)0x7fff00200946 = t753;
    *(uint8_t*)0x7fff00200945 = t754;
    *(uint8_t*)0x7fff00200944 = t755;
    *(uint8_t*)0x7fff00200943 = t756;
    *(uint8_t*)0x7fff00200942 = t757;
    *(uint8_t*)0x7fff00200941 = t758;
    *(uint128_t*)0x7fff00200940 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020095f = t752;
    *(uint8_t*)0x7fff0020095e = t753;
    *(uint8_t*)0x7fff0020095d = t754;
    *(uint8_t*)0x7fff0020095c = t755;
    *(uint8_t*)0x7fff0020095b = t756;
    *(uint8_t*)0x7fff0020095a = t757;
    *(uint8_t*)0x7fff00200959 = t758;
    *(uint8_t*)0x7fff00200958 = t759;
    *(uint8_t*)0x7fff00200957 = t752;
    *(uint8_t*)0x7fff00200956 = t753;
    *(uint8_t*)0x7fff00200955 = t754;
    *(uint8_t*)0x7fff00200954 = t755;
    *(uint8_t*)0x7fff00200953 = t756;
    *(uint8_t*)0x7fff00200952 = t757;
    *(uint8_t*)0x7fff00200951 = t758;
    *(uint128_t*)0x7fff00200950 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t268;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020096f = t752;
    *(uint8_t*)0x7fff0020096e = t753;
    *(uint8_t*)0x7fff0020096d = t754;
    *(uint8_t*)0x7fff0020096c = t755;
    *(uint8_t*)0x7fff0020096b = t756;
    *(uint8_t*)0x7fff0020096a = t757;
    *(uint8_t*)0x7fff00200969 = t758;
    *(uint8_t*)0x7fff00200968 = t759;
    *(uint8_t*)0x7fff00200967 = t752;
    *(uint8_t*)0x7fff00200966 = t753;
    *(uint8_t*)0x7fff00200965 = t754;
    *(uint8_t*)0x7fff00200964 = t755;
    *(uint8_t*)0x7fff00200963 = t756;
    *(uint8_t*)0x7fff00200962 = t757;
    *(uint8_t*)0x7fff00200961 = t758;
    *(uint128_t*)0x7fff00200960 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020097f = t752;
    *(uint8_t*)0x7fff0020097e = t753;
    *(uint8_t*)0x7fff0020097d = t754;
    *(uint8_t*)0x7fff0020097c = t755;
    *(uint8_t*)0x7fff0020097b = t756;
    *(uint8_t*)0x7fff0020097a = t757;
    *(uint8_t*)0x7fff00200979 = t758;
    *(uint8_t*)0x7fff00200978 = t759;
    *(uint8_t*)0x7fff00200977 = t752;
    *(uint8_t*)0x7fff00200976 = t753;
    *(uint8_t*)0x7fff00200975 = t754;
    *(uint8_t*)0x7fff00200974 = t755;
    *(uint8_t*)0x7fff00200973 = t756;
    *(uint8_t*)0x7fff00200972 = t757;
    *(uint8_t*)0x7fff00200971 = t758;
    *(uint128_t*)0x7fff00200970 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020098f = t752;
    *(uint8_t*)0x7fff0020098e = t753;
    *(uint8_t*)0x7fff0020098d = t754;
    *(uint8_t*)0x7fff0020098c = t755;
    *(uint8_t*)0x7fff0020098b = t756;
    *(uint8_t*)0x7fff0020098a = t757;
    *(uint8_t*)0x7fff00200989 = t758;
    *(uint8_t*)0x7fff00200988 = t759;
    *(uint8_t*)0x7fff00200987 = t752;
    *(uint8_t*)0x7fff00200986 = t753;
    *(uint8_t*)0x7fff00200985 = t754;
    *(uint8_t*)0x7fff00200984 = t755;
    *(uint8_t*)0x7fff00200983 = t756;
    *(uint8_t*)0x7fff00200982 = t757;
    *(uint8_t*)0x7fff00200981 = t758;
    *(uint128_t*)0x7fff00200980 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020099f = t752;
    *(uint8_t*)0x7fff0020099e = t753;
    *(uint8_t*)0x7fff0020099d = t754;
    *(uint8_t*)0x7fff0020099c = t755;
    *(uint8_t*)0x7fff0020099b = t756;
    *(uint8_t*)0x7fff0020099a = t757;
    *(uint8_t*)0x7fff00200999 = t758;
    *(uint8_t*)0x7fff00200998 = t759;
    *(uint8_t*)0x7fff00200997 = t752;
    *(uint8_t*)0x7fff00200996 = t753;
    *(uint8_t*)0x7fff00200995 = t754;
    *(uint8_t*)0x7fff00200994 = t755;
    *(uint8_t*)0x7fff00200993 = t756;
    *(uint8_t*)0x7fff00200992 = t757;
    *(uint8_t*)0x7fff00200991 = t758;
    *(uint128_t*)0x7fff00200990 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002009af = t752;
    *(uint8_t*)0x7fff002009ae = t753;
    *(uint8_t*)0x7fff002009ad = t754;
    *(uint8_t*)0x7fff002009ac = t755;
    *(uint8_t*)0x7fff002009ab = t756;
    *(uint8_t*)0x7fff002009aa = t757;
    *(uint8_t*)0x7fff002009a9 = t758;
    *(uint8_t*)0x7fff002009a8 = t759;
    *(uint8_t*)0x7fff002009a7 = t752;
    *(uint8_t*)0x7fff002009a6 = t753;
    *(uint8_t*)0x7fff002009a5 = t754;
    *(uint8_t*)0x7fff002009a4 = t755;
    *(uint8_t*)0x7fff002009a3 = t756;
    *(uint8_t*)0x7fff002009a2 = t757;
    *(uint8_t*)0x7fff002009a1 = t758;
    *(uint128_t*)0x7fff002009a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002009bf = t752;
    *(uint8_t*)0x7fff002009be = t753;
    *(uint8_t*)0x7fff002009bd = t754;
    *(uint8_t*)0x7fff002009bc = t755;
    *(uint8_t*)0x7fff002009bb = t756;
    *(uint8_t*)0x7fff002009ba = t757;
    *(uint8_t*)0x7fff002009b9 = t758;
    *(uint8_t*)0x7fff002009b8 = t759;
    *(uint8_t*)0x7fff002009b7 = t752;
    *(uint8_t*)0x7fff002009b6 = t753;
    *(uint8_t*)0x7fff002009b5 = t754;
    *(uint8_t*)0x7fff002009b4 = t755;
    *(uint8_t*)0x7fff002009b3 = t756;
    *(uint8_t*)0x7fff002009b2 = t757;
    *(uint8_t*)0x7fff002009b1 = t758;
    *(uint128_t*)0x7fff002009b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002009cf = t752;
    *(uint8_t*)0x7fff002009ce = t753;
    *(uint8_t*)0x7fff002009cd = t754;
    *(uint8_t*)0x7fff002009cc = t755;
    *(uint8_t*)0x7fff002009cb = t756;
    *(uint8_t*)0x7fff002009ca = t757;
    *(uint8_t*)0x7fff002009c9 = t758;
    *(uint8_t*)0x7fff002009c8 = t759;
    *(uint8_t*)0x7fff002009c7 = t752;
    *(uint8_t*)0x7fff002009c6 = t753;
    *(uint8_t*)0x7fff002009c5 = t754;
    *(uint8_t*)0x7fff002009c4 = t755;
    *(uint8_t*)0x7fff002009c3 = t756;
    *(uint8_t*)0x7fff002009c2 = t757;
    *(uint8_t*)0x7fff002009c1 = t758;
    *(uint128_t*)0x7fff002009c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002009df = t752;
    *(uint8_t*)0x7fff002009de = t753;
    *(uint8_t*)0x7fff002009dd = t754;
    *(uint8_t*)0x7fff002009dc = t755;
    *(uint8_t*)0x7fff002009db = t756;
    *(uint8_t*)0x7fff002009da = t757;
    *(uint8_t*)0x7fff002009d9 = t758;
    *(uint8_t*)0x7fff002009d8 = t759;
    *(uint8_t*)0x7fff002009d7 = t752;
    *(uint8_t*)0x7fff002009d6 = t753;
    *(uint8_t*)0x7fff002009d5 = t754;
    *(uint8_t*)0x7fff002009d4 = t755;
    *(uint8_t*)0x7fff002009d3 = t756;
    *(uint8_t*)0x7fff002009d2 = t757;
    *(uint8_t*)0x7fff002009d1 = t758;
    *(uint128_t*)0x7fff002009d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t270;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002009ef = t752;
    *(uint8_t*)0x7fff002009ee = t753;
    *(uint8_t*)0x7fff002009ed = t754;
    *(uint8_t*)0x7fff002009ec = t755;
    *(uint8_t*)0x7fff002009eb = t756;
    *(uint8_t*)0x7fff002009ea = t757;
    *(uint8_t*)0x7fff002009e9 = t758;
    *(uint8_t*)0x7fff002009e8 = t759;
    *(uint8_t*)0x7fff002009e7 = t752;
    *(uint8_t*)0x7fff002009e6 = t753;
    *(uint8_t*)0x7fff002009e5 = t754;
    *(uint8_t*)0x7fff002009e4 = t755;
    *(uint8_t*)0x7fff002009e3 = t756;
    *(uint8_t*)0x7fff002009e2 = t757;
    *(uint8_t*)0x7fff002009e1 = t758;
    *(uint128_t*)0x7fff002009e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002009ff = t752;
    *(uint8_t*)0x7fff002009fe = t753;
    *(uint8_t*)0x7fff002009fd = t754;
    *(uint8_t*)0x7fff002009fc = t755;
    *(uint8_t*)0x7fff002009fb = t756;
    *(uint8_t*)0x7fff002009fa = t757;
    *(uint8_t*)0x7fff002009f9 = t758;
    *(uint8_t*)0x7fff002009f8 = t759;
    *(uint8_t*)0x7fff002009f7 = t752;
    *(uint8_t*)0x7fff002009f6 = t753;
    *(uint8_t*)0x7fff002009f5 = t754;
    *(uint8_t*)0x7fff002009f4 = t755;
    *(uint8_t*)0x7fff002009f3 = t756;
    *(uint8_t*)0x7fff002009f2 = t757;
    *(uint8_t*)0x7fff002009f1 = t758;
    *(uint128_t*)0x7fff002009f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a0f = t752;
    *(uint8_t*)0x7fff00200a0e = t753;
    *(uint8_t*)0x7fff00200a0d = t754;
    *(uint8_t*)0x7fff00200a0c = t755;
    *(uint8_t*)0x7fff00200a0b = t756;
    *(uint8_t*)0x7fff00200a0a = t757;
    *(uint8_t*)0x7fff00200a09 = t758;
    *(uint8_t*)0x7fff00200a08 = t759;
    *(uint8_t*)0x7fff00200a07 = t752;
    *(uint8_t*)0x7fff00200a06 = t753;
    *(uint8_t*)0x7fff00200a05 = t754;
    *(uint8_t*)0x7fff00200a04 = t755;
    *(uint8_t*)0x7fff00200a03 = t756;
    *(uint8_t*)0x7fff00200a02 = t757;
    *(uint8_t*)0x7fff00200a01 = t758;
    *(uint128_t*)0x7fff00200a00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200a1f = t752;
    *(uint8_t*)0x7fff00200a1e = t753;
    *(uint8_t*)0x7fff00200a1d = t754;
    *(uint8_t*)0x7fff00200a1c = t755;
    *(uint8_t*)0x7fff00200a1b = t756;
    *(uint8_t*)0x7fff00200a1a = t757;
    *(uint8_t*)0x7fff00200a19 = t758;
    *(uint8_t*)0x7fff00200a18 = t759;
    *(uint8_t*)0x7fff00200a17 = t752;
    *(uint8_t*)0x7fff00200a16 = t753;
    *(uint8_t*)0x7fff00200a15 = t754;
    *(uint8_t*)0x7fff00200a14 = t755;
    *(uint8_t*)0x7fff00200a13 = t756;
    *(uint8_t*)0x7fff00200a12 = t757;
    *(uint8_t*)0x7fff00200a11 = t758;
    *(uint128_t*)0x7fff00200a10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200a2f = t752;
    *(uint8_t*)0x7fff00200a2e = t753;
    *(uint8_t*)0x7fff00200a2d = t754;
    *(uint8_t*)0x7fff00200a2c = t755;
    *(uint8_t*)0x7fff00200a2b = t756;
    *(uint8_t*)0x7fff00200a2a = t757;
    *(uint8_t*)0x7fff00200a29 = t758;
    *(uint8_t*)0x7fff00200a28 = t759;
    *(uint8_t*)0x7fff00200a27 = t752;
    *(uint8_t*)0x7fff00200a26 = t753;
    *(uint8_t*)0x7fff00200a25 = t754;
    *(uint8_t*)0x7fff00200a24 = t755;
    *(uint8_t*)0x7fff00200a23 = t756;
    *(uint8_t*)0x7fff00200a22 = t757;
    *(uint8_t*)0x7fff00200a21 = t758;
    *(uint128_t*)0x7fff00200a20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200a3f = t752;
    *(uint8_t*)0x7fff00200a3e = t753;
    *(uint8_t*)0x7fff00200a3d = t754;
    *(uint8_t*)0x7fff00200a3c = t755;
    *(uint8_t*)0x7fff00200a3b = t756;
    *(uint8_t*)0x7fff00200a3a = t757;
    *(uint8_t*)0x7fff00200a39 = t758;
    *(uint8_t*)0x7fff00200a38 = t759;
    *(uint8_t*)0x7fff00200a37 = t752;
    *(uint8_t*)0x7fff00200a36 = t753;
    *(uint8_t*)0x7fff00200a35 = t754;
    *(uint8_t*)0x7fff00200a34 = t755;
    *(uint8_t*)0x7fff00200a33 = t756;
    *(uint8_t*)0x7fff00200a32 = t757;
    *(uint8_t*)0x7fff00200a31 = t758;
    *(uint128_t*)0x7fff00200a30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200a4f = t752;
    *(uint8_t*)0x7fff00200a4e = t753;
    *(uint8_t*)0x7fff00200a4d = t754;
    *(uint8_t*)0x7fff00200a4c = t755;
    *(uint8_t*)0x7fff00200a4b = t756;
    *(uint8_t*)0x7fff00200a4a = t757;
    *(uint8_t*)0x7fff00200a49 = t758;
    *(uint8_t*)0x7fff00200a48 = t759;
    *(uint8_t*)0x7fff00200a47 = t752;
    *(uint8_t*)0x7fff00200a46 = t753;
    *(uint8_t*)0x7fff00200a45 = t754;
    *(uint8_t*)0x7fff00200a44 = t755;
    *(uint8_t*)0x7fff00200a43 = t756;
    *(uint8_t*)0x7fff00200a42 = t757;
    *(uint8_t*)0x7fff00200a41 = t758;
    *(uint128_t*)0x7fff00200a40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200a5f = t752;
    *(uint8_t*)0x7fff00200a5e = t753;
    *(uint8_t*)0x7fff00200a5d = t754;
    *(uint8_t*)0x7fff00200a5c = t755;
    *(uint8_t*)0x7fff00200a5b = t756;
    *(uint8_t*)0x7fff00200a5a = t757;
    *(uint8_t*)0x7fff00200a59 = t758;
    *(uint8_t*)0x7fff00200a58 = t759;
    *(uint8_t*)0x7fff00200a57 = t752;
    *(uint8_t*)0x7fff00200a56 = t753;
    *(uint8_t*)0x7fff00200a55 = t754;
    *(uint8_t*)0x7fff00200a54 = t755;
    *(uint8_t*)0x7fff00200a53 = t756;
    *(uint8_t*)0x7fff00200a52 = t757;
    *(uint8_t*)0x7fff00200a51 = t758;
    *(uint128_t*)0x7fff00200a50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t272;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200a6f = t752;
    *(uint8_t*)0x7fff00200a6e = t753;
    *(uint8_t*)0x7fff00200a6d = t754;
    *(uint8_t*)0x7fff00200a6c = t755;
    *(uint8_t*)0x7fff00200a6b = t756;
    *(uint8_t*)0x7fff00200a6a = t757;
    *(uint8_t*)0x7fff00200a69 = t758;
    *(uint8_t*)0x7fff00200a68 = t759;
    *(uint8_t*)0x7fff00200a67 = t752;
    *(uint8_t*)0x7fff00200a66 = t753;
    *(uint8_t*)0x7fff00200a65 = t754;
    *(uint8_t*)0x7fff00200a64 = t755;
    *(uint8_t*)0x7fff00200a63 = t756;
    *(uint8_t*)0x7fff00200a62 = t757;
    *(uint8_t*)0x7fff00200a61 = t758;
    *(uint128_t*)0x7fff00200a60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200a7f = t752;
    *(uint8_t*)0x7fff00200a7e = t753;
    *(uint8_t*)0x7fff00200a7d = t754;
    *(uint8_t*)0x7fff00200a7c = t755;
    *(uint8_t*)0x7fff00200a7b = t756;
    *(uint8_t*)0x7fff00200a7a = t757;
    *(uint8_t*)0x7fff00200a79 = t758;
    *(uint8_t*)0x7fff00200a78 = t759;
    *(uint8_t*)0x7fff00200a77 = t752;
    *(uint8_t*)0x7fff00200a76 = t753;
    *(uint8_t*)0x7fff00200a75 = t754;
    *(uint8_t*)0x7fff00200a74 = t755;
    *(uint8_t*)0x7fff00200a73 = t756;
    *(uint8_t*)0x7fff00200a72 = t757;
    *(uint8_t*)0x7fff00200a71 = t758;
    *(uint128_t*)0x7fff00200a70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a8f = t752;
    *(uint8_t*)0x7fff00200a8e = t753;
    *(uint8_t*)0x7fff00200a8d = t754;
    *(uint8_t*)0x7fff00200a8c = t755;
    *(uint8_t*)0x7fff00200a8b = t756;
    *(uint8_t*)0x7fff00200a8a = t757;
    *(uint8_t*)0x7fff00200a89 = t758;
    *(uint8_t*)0x7fff00200a88 = t759;
    *(uint8_t*)0x7fff00200a87 = t752;
    *(uint8_t*)0x7fff00200a86 = t753;
    *(uint8_t*)0x7fff00200a85 = t754;
    *(uint8_t*)0x7fff00200a84 = t755;
    *(uint8_t*)0x7fff00200a83 = t756;
    *(uint8_t*)0x7fff00200a82 = t757;
    *(uint8_t*)0x7fff00200a81 = t758;
    *(uint128_t*)0x7fff00200a80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200a9f = t752;
    *(uint8_t*)0x7fff00200a9e = t753;
    *(uint8_t*)0x7fff00200a9d = t754;
    *(uint8_t*)0x7fff00200a9c = t755;
    *(uint8_t*)0x7fff00200a9b = t756;
    *(uint8_t*)0x7fff00200a9a = t757;
    *(uint8_t*)0x7fff00200a99 = t758;
    *(uint8_t*)0x7fff00200a98 = t759;
    *(uint8_t*)0x7fff00200a97 = t752;
    *(uint8_t*)0x7fff00200a96 = t753;
    *(uint8_t*)0x7fff00200a95 = t754;
    *(uint8_t*)0x7fff00200a94 = t755;
    *(uint8_t*)0x7fff00200a93 = t756;
    *(uint8_t*)0x7fff00200a92 = t757;
    *(uint8_t*)0x7fff00200a91 = t758;
    *(uint128_t*)0x7fff00200a90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200aaf = t752;
    *(uint8_t*)0x7fff00200aae = t753;
    *(uint8_t*)0x7fff00200aad = t754;
    *(uint8_t*)0x7fff00200aac = t755;
    *(uint8_t*)0x7fff00200aab = t756;
    *(uint8_t*)0x7fff00200aaa = t757;
    *(uint8_t*)0x7fff00200aa9 = t758;
    *(uint8_t*)0x7fff00200aa8 = t759;
    *(uint8_t*)0x7fff00200aa7 = t752;
    *(uint8_t*)0x7fff00200aa6 = t753;
    *(uint8_t*)0x7fff00200aa5 = t754;
    *(uint8_t*)0x7fff00200aa4 = t755;
    *(uint8_t*)0x7fff00200aa3 = t756;
    *(uint8_t*)0x7fff00200aa2 = t757;
    *(uint8_t*)0x7fff00200aa1 = t758;
    *(uint128_t*)0x7fff00200aa0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200abf = t752;
    *(uint8_t*)0x7fff00200abe = t753;
    *(uint8_t*)0x7fff00200abd = t754;
    *(uint8_t*)0x7fff00200abc = t755;
    *(uint8_t*)0x7fff00200abb = t756;
    *(uint8_t*)0x7fff00200aba = t757;
    *(uint8_t*)0x7fff00200ab9 = t758;
    *(uint8_t*)0x7fff00200ab8 = t759;
    *(uint8_t*)0x7fff00200ab7 = t752;
    *(uint8_t*)0x7fff00200ab6 = t753;
    *(uint8_t*)0x7fff00200ab5 = t754;
    *(uint8_t*)0x7fff00200ab4 = t755;
    *(uint8_t*)0x7fff00200ab3 = t756;
    *(uint8_t*)0x7fff00200ab2 = t757;
    *(uint8_t*)0x7fff00200ab1 = t758;
    *(uint128_t*)0x7fff00200ab0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200acf = t752;
    *(uint8_t*)0x7fff00200ace = t753;
    *(uint8_t*)0x7fff00200acd = t754;
    *(uint8_t*)0x7fff00200acc = t755;
    *(uint8_t*)0x7fff00200acb = t756;
    *(uint8_t*)0x7fff00200aca = t757;
    *(uint8_t*)0x7fff00200ac9 = t758;
    *(uint8_t*)0x7fff00200ac8 = t759;
    *(uint8_t*)0x7fff00200ac7 = t752;
    *(uint8_t*)0x7fff00200ac6 = t753;
    *(uint8_t*)0x7fff00200ac5 = t754;
    *(uint8_t*)0x7fff00200ac4 = t755;
    *(uint8_t*)0x7fff00200ac3 = t756;
    *(uint8_t*)0x7fff00200ac2 = t757;
    *(uint8_t*)0x7fff00200ac1 = t758;
    *(uint128_t*)0x7fff00200ac0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200adf = t752;
    *(uint8_t*)0x7fff00200ade = t753;
    *(uint8_t*)0x7fff00200add = t754;
    *(uint8_t*)0x7fff00200adc = t755;
    *(uint8_t*)0x7fff00200adb = t756;
    *(uint8_t*)0x7fff00200ada = t757;
    *(uint8_t*)0x7fff00200ad9 = t758;
    *(uint8_t*)0x7fff00200ad8 = t759;
    *(uint8_t*)0x7fff00200ad7 = t752;
    *(uint8_t*)0x7fff00200ad6 = t753;
    *(uint8_t*)0x7fff00200ad5 = t754;
    *(uint8_t*)0x7fff00200ad4 = t755;
    *(uint8_t*)0x7fff00200ad3 = t756;
    *(uint8_t*)0x7fff00200ad2 = t757;
    *(uint8_t*)0x7fff00200ad1 = t758;
    *(uint128_t*)0x7fff00200ad0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t274;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200aef = t752;
    *(uint8_t*)0x7fff00200aee = t753;
    *(uint8_t*)0x7fff00200aed = t754;
    *(uint8_t*)0x7fff00200aec = t755;
    *(uint8_t*)0x7fff00200aeb = t756;
    *(uint8_t*)0x7fff00200aea = t757;
    *(uint8_t*)0x7fff00200ae9 = t758;
    *(uint8_t*)0x7fff00200ae8 = t759;
    *(uint8_t*)0x7fff00200ae7 = t752;
    *(uint8_t*)0x7fff00200ae6 = t753;
    *(uint8_t*)0x7fff00200ae5 = t754;
    *(uint8_t*)0x7fff00200ae4 = t755;
    *(uint8_t*)0x7fff00200ae3 = t756;
    *(uint8_t*)0x7fff00200ae2 = t757;
    *(uint8_t*)0x7fff00200ae1 = t758;
    *(uint128_t*)0x7fff00200ae0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200aff = t752;
    *(uint8_t*)0x7fff00200afe = t753;
    *(uint8_t*)0x7fff00200afd = t754;
    *(uint8_t*)0x7fff00200afc = t755;
    *(uint8_t*)0x7fff00200afb = t756;
    *(uint8_t*)0x7fff00200afa = t757;
    *(uint8_t*)0x7fff00200af9 = t758;
    *(uint8_t*)0x7fff00200af8 = t759;
    *(uint8_t*)0x7fff00200af7 = t752;
    *(uint8_t*)0x7fff00200af6 = t753;
    *(uint8_t*)0x7fff00200af5 = t754;
    *(uint8_t*)0x7fff00200af4 = t755;
    *(uint8_t*)0x7fff00200af3 = t756;
    *(uint8_t*)0x7fff00200af2 = t757;
    *(uint8_t*)0x7fff00200af1 = t758;
    *(uint128_t*)0x7fff00200af0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b0f = t752;
    *(uint8_t*)0x7fff00200b0e = t753;
    *(uint8_t*)0x7fff00200b0d = t754;
    *(uint8_t*)0x7fff00200b0c = t755;
    *(uint8_t*)0x7fff00200b0b = t756;
    *(uint8_t*)0x7fff00200b0a = t757;
    *(uint8_t*)0x7fff00200b09 = t758;
    *(uint8_t*)0x7fff00200b08 = t759;
    *(uint8_t*)0x7fff00200b07 = t752;
    *(uint8_t*)0x7fff00200b06 = t753;
    *(uint8_t*)0x7fff00200b05 = t754;
    *(uint8_t*)0x7fff00200b04 = t755;
    *(uint8_t*)0x7fff00200b03 = t756;
    *(uint8_t*)0x7fff00200b02 = t757;
    *(uint8_t*)0x7fff00200b01 = t758;
    *(uint128_t*)0x7fff00200b00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200b1f = t752;
    *(uint8_t*)0x7fff00200b1e = t753;
    *(uint8_t*)0x7fff00200b1d = t754;
    *(uint8_t*)0x7fff00200b1c = t755;
    *(uint8_t*)0x7fff00200b1b = t756;
    *(uint8_t*)0x7fff00200b1a = t757;
    *(uint8_t*)0x7fff00200b19 = t758;
    *(uint8_t*)0x7fff00200b18 = t759;
    *(uint8_t*)0x7fff00200b17 = t752;
    *(uint8_t*)0x7fff00200b16 = t753;
    *(uint8_t*)0x7fff00200b15 = t754;
    *(uint8_t*)0x7fff00200b14 = t755;
    *(uint8_t*)0x7fff00200b13 = t756;
    *(uint8_t*)0x7fff00200b12 = t757;
    *(uint8_t*)0x7fff00200b11 = t758;
    *(uint128_t*)0x7fff00200b10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200b2f = t752;
    *(uint8_t*)0x7fff00200b2e = t753;
    *(uint8_t*)0x7fff00200b2d = t754;
    *(uint8_t*)0x7fff00200b2c = t755;
    *(uint8_t*)0x7fff00200b2b = t756;
    *(uint8_t*)0x7fff00200b2a = t757;
    *(uint8_t*)0x7fff00200b29 = t758;
    *(uint8_t*)0x7fff00200b28 = t759;
    *(uint8_t*)0x7fff00200b27 = t752;
    *(uint8_t*)0x7fff00200b26 = t753;
    *(uint8_t*)0x7fff00200b25 = t754;
    *(uint8_t*)0x7fff00200b24 = t755;
    *(uint8_t*)0x7fff00200b23 = t756;
    *(uint8_t*)0x7fff00200b22 = t757;
    *(uint8_t*)0x7fff00200b21 = t758;
    *(uint128_t*)0x7fff00200b20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200b3f = t752;
    *(uint8_t*)0x7fff00200b3e = t753;
    *(uint8_t*)0x7fff00200b3d = t754;
    *(uint8_t*)0x7fff00200b3c = t755;
    *(uint8_t*)0x7fff00200b3b = t756;
    *(uint8_t*)0x7fff00200b3a = t757;
    *(uint8_t*)0x7fff00200b39 = t758;
    *(uint8_t*)0x7fff00200b38 = t759;
    *(uint8_t*)0x7fff00200b37 = t752;
    *(uint8_t*)0x7fff00200b36 = t753;
    *(uint8_t*)0x7fff00200b35 = t754;
    *(uint8_t*)0x7fff00200b34 = t755;
    *(uint8_t*)0x7fff00200b33 = t756;
    *(uint8_t*)0x7fff00200b32 = t757;
    *(uint8_t*)0x7fff00200b31 = t758;
    *(uint128_t*)0x7fff00200b30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200b4f = t752;
    *(uint8_t*)0x7fff00200b4e = t753;
    *(uint8_t*)0x7fff00200b4d = t754;
    *(uint8_t*)0x7fff00200b4c = t755;
    *(uint8_t*)0x7fff00200b4b = t756;
    *(uint8_t*)0x7fff00200b4a = t757;
    *(uint8_t*)0x7fff00200b49 = t758;
    *(uint8_t*)0x7fff00200b48 = t759;
    *(uint8_t*)0x7fff00200b47 = t752;
    *(uint8_t*)0x7fff00200b46 = t753;
    *(uint8_t*)0x7fff00200b45 = t754;
    *(uint8_t*)0x7fff00200b44 = t755;
    *(uint8_t*)0x7fff00200b43 = t756;
    *(uint8_t*)0x7fff00200b42 = t757;
    *(uint8_t*)0x7fff00200b41 = t758;
    *(uint128_t*)0x7fff00200b40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200b5f = t752;
    *(uint8_t*)0x7fff00200b5e = t753;
    *(uint8_t*)0x7fff00200b5d = t754;
    *(uint8_t*)0x7fff00200b5c = t755;
    *(uint8_t*)0x7fff00200b5b = t756;
    *(uint8_t*)0x7fff00200b5a = t757;
    *(uint8_t*)0x7fff00200b59 = t758;
    *(uint8_t*)0x7fff00200b58 = t759;
    *(uint8_t*)0x7fff00200b57 = t752;
    *(uint8_t*)0x7fff00200b56 = t753;
    *(uint8_t*)0x7fff00200b55 = t754;
    *(uint8_t*)0x7fff00200b54 = t755;
    *(uint8_t*)0x7fff00200b53 = t756;
    *(uint8_t*)0x7fff00200b52 = t757;
    *(uint8_t*)0x7fff00200b51 = t758;
    *(uint128_t*)0x7fff00200b50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t276;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200b6f = t752;
    *(uint8_t*)0x7fff00200b6e = t753;
    *(uint8_t*)0x7fff00200b6d = t754;
    *(uint8_t*)0x7fff00200b6c = t755;
    *(uint8_t*)0x7fff00200b6b = t756;
    *(uint8_t*)0x7fff00200b6a = t757;
    *(uint8_t*)0x7fff00200b69 = t758;
    *(uint8_t*)0x7fff00200b68 = t759;
    *(uint8_t*)0x7fff00200b67 = t752;
    *(uint8_t*)0x7fff00200b66 = t753;
    *(uint8_t*)0x7fff00200b65 = t754;
    *(uint8_t*)0x7fff00200b64 = t755;
    *(uint8_t*)0x7fff00200b63 = t756;
    *(uint8_t*)0x7fff00200b62 = t757;
    *(uint8_t*)0x7fff00200b61 = t758;
    *(uint128_t*)0x7fff00200b60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200b7f = t752;
    *(uint8_t*)0x7fff00200b7e = t753;
    *(uint8_t*)0x7fff00200b7d = t754;
    *(uint8_t*)0x7fff00200b7c = t755;
    *(uint8_t*)0x7fff00200b7b = t756;
    *(uint8_t*)0x7fff00200b7a = t757;
    *(uint8_t*)0x7fff00200b79 = t758;
    *(uint8_t*)0x7fff00200b78 = t759;
    *(uint8_t*)0x7fff00200b77 = t752;
    *(uint8_t*)0x7fff00200b76 = t753;
    *(uint8_t*)0x7fff00200b75 = t754;
    *(uint8_t*)0x7fff00200b74 = t755;
    *(uint8_t*)0x7fff00200b73 = t756;
    *(uint8_t*)0x7fff00200b72 = t757;
    *(uint8_t*)0x7fff00200b71 = t758;
    *(uint128_t*)0x7fff00200b70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b8f = t752;
    *(uint8_t*)0x7fff00200b8e = t753;
    *(uint8_t*)0x7fff00200b8d = t754;
    *(uint8_t*)0x7fff00200b8c = t755;
    *(uint8_t*)0x7fff00200b8b = t756;
    *(uint8_t*)0x7fff00200b8a = t757;
    *(uint8_t*)0x7fff00200b89 = t758;
    *(uint8_t*)0x7fff00200b88 = t759;
    *(uint8_t*)0x7fff00200b87 = t752;
    *(uint8_t*)0x7fff00200b86 = t753;
    *(uint8_t*)0x7fff00200b85 = t754;
    *(uint8_t*)0x7fff00200b84 = t755;
    *(uint8_t*)0x7fff00200b83 = t756;
    *(uint8_t*)0x7fff00200b82 = t757;
    *(uint8_t*)0x7fff00200b81 = t758;
    *(uint128_t*)0x7fff00200b80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200b9f = t752;
    *(uint8_t*)0x7fff00200b9e = t753;
    *(uint8_t*)0x7fff00200b9d = t754;
    *(uint8_t*)0x7fff00200b9c = t755;
    *(uint8_t*)0x7fff00200b9b = t756;
    *(uint8_t*)0x7fff00200b9a = t757;
    *(uint8_t*)0x7fff00200b99 = t758;
    *(uint8_t*)0x7fff00200b98 = t759;
    *(uint8_t*)0x7fff00200b97 = t752;
    *(uint8_t*)0x7fff00200b96 = t753;
    *(uint8_t*)0x7fff00200b95 = t754;
    *(uint8_t*)0x7fff00200b94 = t755;
    *(uint8_t*)0x7fff00200b93 = t756;
    *(uint8_t*)0x7fff00200b92 = t757;
    *(uint8_t*)0x7fff00200b91 = t758;
    *(uint128_t*)0x7fff00200b90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200baf = t752;
    *(uint8_t*)0x7fff00200bae = t753;
    *(uint8_t*)0x7fff00200bad = t754;
    *(uint8_t*)0x7fff00200bac = t755;
    *(uint8_t*)0x7fff00200bab = t756;
    *(uint8_t*)0x7fff00200baa = t757;
    *(uint8_t*)0x7fff00200ba9 = t758;
    *(uint8_t*)0x7fff00200ba8 = t759;
    *(uint8_t*)0x7fff00200ba7 = t752;
    *(uint8_t*)0x7fff00200ba6 = t753;
    *(uint8_t*)0x7fff00200ba5 = t754;
    *(uint8_t*)0x7fff00200ba4 = t755;
    *(uint8_t*)0x7fff00200ba3 = t756;
    *(uint8_t*)0x7fff00200ba2 = t757;
    *(uint8_t*)0x7fff00200ba1 = t758;
    *(uint128_t*)0x7fff00200ba0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200bbf = t752;
    *(uint8_t*)0x7fff00200bbe = t753;
    *(uint8_t*)0x7fff00200bbd = t754;
    *(uint8_t*)0x7fff00200bbc = t755;
    *(uint8_t*)0x7fff00200bbb = t756;
    *(uint8_t*)0x7fff00200bba = t757;
    *(uint8_t*)0x7fff00200bb9 = t758;
    *(uint8_t*)0x7fff00200bb8 = t759;
    *(uint8_t*)0x7fff00200bb7 = t752;
    *(uint8_t*)0x7fff00200bb6 = t753;
    *(uint8_t*)0x7fff00200bb5 = t754;
    *(uint8_t*)0x7fff00200bb4 = t755;
    *(uint8_t*)0x7fff00200bb3 = t756;
    *(uint8_t*)0x7fff00200bb2 = t757;
    *(uint8_t*)0x7fff00200bb1 = t758;
    *(uint128_t*)0x7fff00200bb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200bcf = t752;
    *(uint8_t*)0x7fff00200bce = t753;
    *(uint8_t*)0x7fff00200bcd = t754;
    *(uint8_t*)0x7fff00200bcc = t755;
    *(uint8_t*)0x7fff00200bcb = t756;
    *(uint8_t*)0x7fff00200bca = t757;
    *(uint8_t*)0x7fff00200bc9 = t758;
    *(uint8_t*)0x7fff00200bc8 = t759;
    *(uint8_t*)0x7fff00200bc7 = t752;
    *(uint8_t*)0x7fff00200bc6 = t753;
    *(uint8_t*)0x7fff00200bc5 = t754;
    *(uint8_t*)0x7fff00200bc4 = t755;
    *(uint8_t*)0x7fff00200bc3 = t756;
    *(uint8_t*)0x7fff00200bc2 = t757;
    *(uint8_t*)0x7fff00200bc1 = t758;
    *(uint128_t*)0x7fff00200bc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200bdf = t752;
    *(uint8_t*)0x7fff00200bde = t753;
    *(uint8_t*)0x7fff00200bdd = t754;
    *(uint8_t*)0x7fff00200bdc = t755;
    *(uint8_t*)0x7fff00200bdb = t756;
    *(uint8_t*)0x7fff00200bda = t757;
    *(uint8_t*)0x7fff00200bd9 = t758;
    *(uint8_t*)0x7fff00200bd8 = t759;
    *(uint8_t*)0x7fff00200bd7 = t752;
    *(uint8_t*)0x7fff00200bd6 = t753;
    *(uint8_t*)0x7fff00200bd5 = t754;
    *(uint8_t*)0x7fff00200bd4 = t755;
    *(uint8_t*)0x7fff00200bd3 = t756;
    *(uint8_t*)0x7fff00200bd2 = t757;
    *(uint8_t*)0x7fff00200bd1 = t758;
    *(uint128_t*)0x7fff00200bd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t278;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200bef = t752;
    *(uint8_t*)0x7fff00200bee = t753;
    *(uint8_t*)0x7fff00200bed = t754;
    *(uint8_t*)0x7fff00200bec = t755;
    *(uint8_t*)0x7fff00200beb = t756;
    *(uint8_t*)0x7fff00200bea = t757;
    *(uint8_t*)0x7fff00200be9 = t758;
    *(uint8_t*)0x7fff00200be8 = t759;
    *(uint8_t*)0x7fff00200be7 = t752;
    *(uint8_t*)0x7fff00200be6 = t753;
    *(uint8_t*)0x7fff00200be5 = t754;
    *(uint8_t*)0x7fff00200be4 = t755;
    *(uint8_t*)0x7fff00200be3 = t756;
    *(uint8_t*)0x7fff00200be2 = t757;
    *(uint8_t*)0x7fff00200be1 = t758;
    *(uint128_t*)0x7fff00200be0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200bff = t752;
    *(uint8_t*)0x7fff00200bfe = t753;
    *(uint8_t*)0x7fff00200bfd = t754;
    *(uint8_t*)0x7fff00200bfc = t755;
    *(uint8_t*)0x7fff00200bfb = t756;
    *(uint8_t*)0x7fff00200bfa = t757;
    *(uint8_t*)0x7fff00200bf9 = t758;
    *(uint8_t*)0x7fff00200bf8 = t759;
    *(uint8_t*)0x7fff00200bf7 = t752;
    *(uint8_t*)0x7fff00200bf6 = t753;
    *(uint8_t*)0x7fff00200bf5 = t754;
    *(uint8_t*)0x7fff00200bf4 = t755;
    *(uint8_t*)0x7fff00200bf3 = t756;
    *(uint8_t*)0x7fff00200bf2 = t757;
    *(uint8_t*)0x7fff00200bf1 = t758;
    *(uint128_t*)0x7fff00200bf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c0f = t752;
    *(uint8_t*)0x7fff00200c0e = t753;
    *(uint8_t*)0x7fff00200c0d = t754;
    *(uint8_t*)0x7fff00200c0c = t755;
    *(uint8_t*)0x7fff00200c0b = t756;
    *(uint8_t*)0x7fff00200c0a = t757;
    *(uint8_t*)0x7fff00200c09 = t758;
    *(uint8_t*)0x7fff00200c08 = t759;
    *(uint8_t*)0x7fff00200c07 = t752;
    *(uint8_t*)0x7fff00200c06 = t753;
    *(uint8_t*)0x7fff00200c05 = t754;
    *(uint8_t*)0x7fff00200c04 = t755;
    *(uint8_t*)0x7fff00200c03 = t756;
    *(uint8_t*)0x7fff00200c02 = t757;
    *(uint8_t*)0x7fff00200c01 = t758;
    *(uint128_t*)0x7fff00200c00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200c1f = t752;
    *(uint8_t*)0x7fff00200c1e = t753;
    *(uint8_t*)0x7fff00200c1d = t754;
    *(uint8_t*)0x7fff00200c1c = t755;
    *(uint8_t*)0x7fff00200c1b = t756;
    *(uint8_t*)0x7fff00200c1a = t757;
    *(uint8_t*)0x7fff00200c19 = t758;
    *(uint8_t*)0x7fff00200c18 = t759;
    *(uint8_t*)0x7fff00200c17 = t752;
    *(uint8_t*)0x7fff00200c16 = t753;
    *(uint8_t*)0x7fff00200c15 = t754;
    *(uint8_t*)0x7fff00200c14 = t755;
    *(uint8_t*)0x7fff00200c13 = t756;
    *(uint8_t*)0x7fff00200c12 = t757;
    *(uint8_t*)0x7fff00200c11 = t758;
    *(uint128_t*)0x7fff00200c10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200c2f = t752;
    *(uint8_t*)0x7fff00200c2e = t753;
    *(uint8_t*)0x7fff00200c2d = t754;
    *(uint8_t*)0x7fff00200c2c = t755;
    *(uint8_t*)0x7fff00200c2b = t756;
    *(uint8_t*)0x7fff00200c2a = t757;
    *(uint8_t*)0x7fff00200c29 = t758;
    *(uint8_t*)0x7fff00200c28 = t759;
    *(uint8_t*)0x7fff00200c27 = t752;
    *(uint8_t*)0x7fff00200c26 = t753;
    *(uint8_t*)0x7fff00200c25 = t754;
    *(uint8_t*)0x7fff00200c24 = t755;
    *(uint8_t*)0x7fff00200c23 = t756;
    *(uint8_t*)0x7fff00200c22 = t757;
    *(uint8_t*)0x7fff00200c21 = t758;
    *(uint128_t*)0x7fff00200c20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200c3f = t752;
    *(uint8_t*)0x7fff00200c3e = t753;
    *(uint8_t*)0x7fff00200c3d = t754;
    *(uint8_t*)0x7fff00200c3c = t755;
    *(uint8_t*)0x7fff00200c3b = t756;
    *(uint8_t*)0x7fff00200c3a = t757;
    *(uint8_t*)0x7fff00200c39 = t758;
    *(uint8_t*)0x7fff00200c38 = t759;
    *(uint8_t*)0x7fff00200c37 = t752;
    *(uint8_t*)0x7fff00200c36 = t753;
    *(uint8_t*)0x7fff00200c35 = t754;
    *(uint8_t*)0x7fff00200c34 = t755;
    *(uint8_t*)0x7fff00200c33 = t756;
    *(uint8_t*)0x7fff00200c32 = t757;
    *(uint8_t*)0x7fff00200c31 = t758;
    *(uint128_t*)0x7fff00200c30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200c4f = t752;
    *(uint8_t*)0x7fff00200c4e = t753;
    *(uint8_t*)0x7fff00200c4d = t754;
    *(uint8_t*)0x7fff00200c4c = t755;
    *(uint8_t*)0x7fff00200c4b = t756;
    *(uint8_t*)0x7fff00200c4a = t757;
    *(uint8_t*)0x7fff00200c49 = t758;
    *(uint8_t*)0x7fff00200c48 = t759;
    *(uint8_t*)0x7fff00200c47 = t752;
    *(uint8_t*)0x7fff00200c46 = t753;
    *(uint8_t*)0x7fff00200c45 = t754;
    *(uint8_t*)0x7fff00200c44 = t755;
    *(uint8_t*)0x7fff00200c43 = t756;
    *(uint8_t*)0x7fff00200c42 = t757;
    *(uint8_t*)0x7fff00200c41 = t758;
    *(uint128_t*)0x7fff00200c40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200c5f = t752;
    *(uint8_t*)0x7fff00200c5e = t753;
    *(uint8_t*)0x7fff00200c5d = t754;
    *(uint8_t*)0x7fff00200c5c = t755;
    *(uint8_t*)0x7fff00200c5b = t756;
    *(uint8_t*)0x7fff00200c5a = t757;
    *(uint8_t*)0x7fff00200c59 = t758;
    *(uint8_t*)0x7fff00200c58 = t759;
    *(uint8_t*)0x7fff00200c57 = t752;
    *(uint8_t*)0x7fff00200c56 = t753;
    *(uint8_t*)0x7fff00200c55 = t754;
    *(uint8_t*)0x7fff00200c54 = t755;
    *(uint8_t*)0x7fff00200c53 = t756;
    *(uint8_t*)0x7fff00200c52 = t757;
    *(uint8_t*)0x7fff00200c51 = t758;
    *(uint128_t*)0x7fff00200c50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t280;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200c6f = t752;
    *(uint8_t*)0x7fff00200c6e = t753;
    *(uint8_t*)0x7fff00200c6d = t754;
    *(uint8_t*)0x7fff00200c6c = t755;
    *(uint8_t*)0x7fff00200c6b = t756;
    *(uint8_t*)0x7fff00200c6a = t757;
    *(uint8_t*)0x7fff00200c69 = t758;
    *(uint8_t*)0x7fff00200c68 = t759;
    *(uint8_t*)0x7fff00200c67 = t752;
    *(uint8_t*)0x7fff00200c66 = t753;
    *(uint8_t*)0x7fff00200c65 = t754;
    *(uint8_t*)0x7fff00200c64 = t755;
    *(uint8_t*)0x7fff00200c63 = t756;
    *(uint8_t*)0x7fff00200c62 = t757;
    *(uint8_t*)0x7fff00200c61 = t758;
    *(uint128_t*)0x7fff00200c60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200c7f = t752;
    *(uint8_t*)0x7fff00200c7e = t753;
    *(uint8_t*)0x7fff00200c7d = t754;
    *(uint8_t*)0x7fff00200c7c = t755;
    *(uint8_t*)0x7fff00200c7b = t756;
    *(uint8_t*)0x7fff00200c7a = t757;
    *(uint8_t*)0x7fff00200c79 = t758;
    *(uint8_t*)0x7fff00200c78 = t759;
    *(uint8_t*)0x7fff00200c77 = t752;
    *(uint8_t*)0x7fff00200c76 = t753;
    *(uint8_t*)0x7fff00200c75 = t754;
    *(uint8_t*)0x7fff00200c74 = t755;
    *(uint8_t*)0x7fff00200c73 = t756;
    *(uint8_t*)0x7fff00200c72 = t757;
    *(uint8_t*)0x7fff00200c71 = t758;
    *(uint128_t*)0x7fff00200c70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c8f = t752;
    *(uint8_t*)0x7fff00200c8e = t753;
    *(uint8_t*)0x7fff00200c8d = t754;
    *(uint8_t*)0x7fff00200c8c = t755;
    *(uint8_t*)0x7fff00200c8b = t756;
    *(uint8_t*)0x7fff00200c8a = t757;
    *(uint8_t*)0x7fff00200c89 = t758;
    *(uint8_t*)0x7fff00200c88 = t759;
    *(uint8_t*)0x7fff00200c87 = t752;
    *(uint8_t*)0x7fff00200c86 = t753;
    *(uint8_t*)0x7fff00200c85 = t754;
    *(uint8_t*)0x7fff00200c84 = t755;
    *(uint8_t*)0x7fff00200c83 = t756;
    *(uint8_t*)0x7fff00200c82 = t757;
    *(uint8_t*)0x7fff00200c81 = t758;
    *(uint128_t*)0x7fff00200c80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200c9f = t752;
    *(uint8_t*)0x7fff00200c9e = t753;
    *(uint8_t*)0x7fff00200c9d = t754;
    *(uint8_t*)0x7fff00200c9c = t755;
    *(uint8_t*)0x7fff00200c9b = t756;
    *(uint8_t*)0x7fff00200c9a = t757;
    *(uint8_t*)0x7fff00200c99 = t758;
    *(uint8_t*)0x7fff00200c98 = t759;
    *(uint8_t*)0x7fff00200c97 = t752;
    *(uint8_t*)0x7fff00200c96 = t753;
    *(uint8_t*)0x7fff00200c95 = t754;
    *(uint8_t*)0x7fff00200c94 = t755;
    *(uint8_t*)0x7fff00200c93 = t756;
    *(uint8_t*)0x7fff00200c92 = t757;
    *(uint8_t*)0x7fff00200c91 = t758;
    *(uint128_t*)0x7fff00200c90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200caf = t752;
    *(uint8_t*)0x7fff00200cae = t753;
    *(uint8_t*)0x7fff00200cad = t754;
    *(uint8_t*)0x7fff00200cac = t755;
    *(uint8_t*)0x7fff00200cab = t756;
    *(uint8_t*)0x7fff00200caa = t757;
    *(uint8_t*)0x7fff00200ca9 = t758;
    *(uint8_t*)0x7fff00200ca8 = t759;
    *(uint8_t*)0x7fff00200ca7 = t752;
    *(uint8_t*)0x7fff00200ca6 = t753;
    *(uint8_t*)0x7fff00200ca5 = t754;
    *(uint8_t*)0x7fff00200ca4 = t755;
    *(uint8_t*)0x7fff00200ca3 = t756;
    *(uint8_t*)0x7fff00200ca2 = t757;
    *(uint8_t*)0x7fff00200ca1 = t758;
    *(uint128_t*)0x7fff00200ca0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200cbf = t752;
    *(uint8_t*)0x7fff00200cbe = t753;
    *(uint8_t*)0x7fff00200cbd = t754;
    *(uint8_t*)0x7fff00200cbc = t755;
    *(uint8_t*)0x7fff00200cbb = t756;
    *(uint8_t*)0x7fff00200cba = t757;
    *(uint8_t*)0x7fff00200cb9 = t758;
    *(uint8_t*)0x7fff00200cb8 = t759;
    *(uint8_t*)0x7fff00200cb7 = t752;
    *(uint8_t*)0x7fff00200cb6 = t753;
    *(uint8_t*)0x7fff00200cb5 = t754;
    *(uint8_t*)0x7fff00200cb4 = t755;
    *(uint8_t*)0x7fff00200cb3 = t756;
    *(uint8_t*)0x7fff00200cb2 = t757;
    *(uint8_t*)0x7fff00200cb1 = t758;
    *(uint128_t*)0x7fff00200cb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200ccf = t752;
    *(uint8_t*)0x7fff00200cce = t753;
    *(uint8_t*)0x7fff00200ccd = t754;
    *(uint8_t*)0x7fff00200ccc = t755;
    *(uint8_t*)0x7fff00200ccb = t756;
    *(uint8_t*)0x7fff00200cca = t757;
    *(uint8_t*)0x7fff00200cc9 = t758;
    *(uint8_t*)0x7fff00200cc8 = t759;
    *(uint8_t*)0x7fff00200cc7 = t752;
    *(uint8_t*)0x7fff00200cc6 = t753;
    *(uint8_t*)0x7fff00200cc5 = t754;
    *(uint8_t*)0x7fff00200cc4 = t755;
    *(uint8_t*)0x7fff00200cc3 = t756;
    *(uint8_t*)0x7fff00200cc2 = t757;
    *(uint8_t*)0x7fff00200cc1 = t758;
    *(uint128_t*)0x7fff00200cc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200cdf = t752;
    *(uint8_t*)0x7fff00200cde = t753;
    *(uint8_t*)0x7fff00200cdd = t754;
    *(uint8_t*)0x7fff00200cdc = t755;
    *(uint8_t*)0x7fff00200cdb = t756;
    *(uint8_t*)0x7fff00200cda = t757;
    *(uint8_t*)0x7fff00200cd9 = t758;
    *(uint8_t*)0x7fff00200cd8 = t759;
    *(uint8_t*)0x7fff00200cd7 = t752;
    *(uint8_t*)0x7fff00200cd6 = t753;
    *(uint8_t*)0x7fff00200cd5 = t754;
    *(uint8_t*)0x7fff00200cd4 = t755;
    *(uint8_t*)0x7fff00200cd3 = t756;
    *(uint8_t*)0x7fff00200cd2 = t757;
    *(uint8_t*)0x7fff00200cd1 = t758;
    *(uint128_t*)0x7fff00200cd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t282;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200cef = t752;
    *(uint8_t*)0x7fff00200cee = t753;
    *(uint8_t*)0x7fff00200ced = t754;
    *(uint8_t*)0x7fff00200cec = t755;
    *(uint8_t*)0x7fff00200ceb = t756;
    *(uint8_t*)0x7fff00200cea = t757;
    *(uint8_t*)0x7fff00200ce9 = t758;
    *(uint8_t*)0x7fff00200ce8 = t759;
    *(uint8_t*)0x7fff00200ce7 = t752;
    *(uint8_t*)0x7fff00200ce6 = t753;
    *(uint8_t*)0x7fff00200ce5 = t754;
    *(uint8_t*)0x7fff00200ce4 = t755;
    *(uint8_t*)0x7fff00200ce3 = t756;
    *(uint8_t*)0x7fff00200ce2 = t757;
    *(uint8_t*)0x7fff00200ce1 = t758;
    *(uint128_t*)0x7fff00200ce0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200cff = t752;
    *(uint8_t*)0x7fff00200cfe = t753;
    *(uint8_t*)0x7fff00200cfd = t754;
    *(uint8_t*)0x7fff00200cfc = t755;
    *(uint8_t*)0x7fff00200cfb = t756;
    *(uint8_t*)0x7fff00200cfa = t757;
    *(uint8_t*)0x7fff00200cf9 = t758;
    *(uint8_t*)0x7fff00200cf8 = t759;
    *(uint8_t*)0x7fff00200cf7 = t752;
    *(uint8_t*)0x7fff00200cf6 = t753;
    *(uint8_t*)0x7fff00200cf5 = t754;
    *(uint8_t*)0x7fff00200cf4 = t755;
    *(uint8_t*)0x7fff00200cf3 = t756;
    *(uint8_t*)0x7fff00200cf2 = t757;
    *(uint8_t*)0x7fff00200cf1 = t758;
    *(uint128_t*)0x7fff00200cf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d0f = t752;
    *(uint8_t*)0x7fff00200d0e = t753;
    *(uint8_t*)0x7fff00200d0d = t754;
    *(uint8_t*)0x7fff00200d0c = t755;
    *(uint8_t*)0x7fff00200d0b = t756;
    *(uint8_t*)0x7fff00200d0a = t757;
    *(uint8_t*)0x7fff00200d09 = t758;
    *(uint8_t*)0x7fff00200d08 = t759;
    *(uint8_t*)0x7fff00200d07 = t752;
    *(uint8_t*)0x7fff00200d06 = t753;
    *(uint8_t*)0x7fff00200d05 = t754;
    *(uint8_t*)0x7fff00200d04 = t755;
    *(uint8_t*)0x7fff00200d03 = t756;
    *(uint8_t*)0x7fff00200d02 = t757;
    *(uint8_t*)0x7fff00200d01 = t758;
    *(uint128_t*)0x7fff00200d00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200d1f = t752;
    *(uint8_t*)0x7fff00200d1e = t753;
    *(uint8_t*)0x7fff00200d1d = t754;
    *(uint8_t*)0x7fff00200d1c = t755;
    *(uint8_t*)0x7fff00200d1b = t756;
    *(uint8_t*)0x7fff00200d1a = t757;
    *(uint8_t*)0x7fff00200d19 = t758;
    *(uint8_t*)0x7fff00200d18 = t759;
    *(uint8_t*)0x7fff00200d17 = t752;
    *(uint8_t*)0x7fff00200d16 = t753;
    *(uint8_t*)0x7fff00200d15 = t754;
    *(uint8_t*)0x7fff00200d14 = t755;
    *(uint8_t*)0x7fff00200d13 = t756;
    *(uint8_t*)0x7fff00200d12 = t757;
    *(uint8_t*)0x7fff00200d11 = t758;
    *(uint128_t*)0x7fff00200d10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200d2f = t752;
    *(uint8_t*)0x7fff00200d2e = t753;
    *(uint8_t*)0x7fff00200d2d = t754;
    *(uint8_t*)0x7fff00200d2c = t755;
    *(uint8_t*)0x7fff00200d2b = t756;
    *(uint8_t*)0x7fff00200d2a = t757;
    *(uint8_t*)0x7fff00200d29 = t758;
    *(uint8_t*)0x7fff00200d28 = t759;
    *(uint8_t*)0x7fff00200d27 = t752;
    *(uint8_t*)0x7fff00200d26 = t753;
    *(uint8_t*)0x7fff00200d25 = t754;
    *(uint8_t*)0x7fff00200d24 = t755;
    *(uint8_t*)0x7fff00200d23 = t756;
    *(uint8_t*)0x7fff00200d22 = t757;
    *(uint8_t*)0x7fff00200d21 = t758;
    *(uint128_t*)0x7fff00200d20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200d3f = t752;
    *(uint8_t*)0x7fff00200d3e = t753;
    *(uint8_t*)0x7fff00200d3d = t754;
    *(uint8_t*)0x7fff00200d3c = t755;
    *(uint8_t*)0x7fff00200d3b = t756;
    *(uint8_t*)0x7fff00200d3a = t757;
    *(uint8_t*)0x7fff00200d39 = t758;
    *(uint8_t*)0x7fff00200d38 = t759;
    *(uint8_t*)0x7fff00200d37 = t752;
    *(uint8_t*)0x7fff00200d36 = t753;
    *(uint8_t*)0x7fff00200d35 = t754;
    *(uint8_t*)0x7fff00200d34 = t755;
    *(uint8_t*)0x7fff00200d33 = t756;
    *(uint8_t*)0x7fff00200d32 = t757;
    *(uint8_t*)0x7fff00200d31 = t758;
    *(uint128_t*)0x7fff00200d30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200d4f = t752;
    *(uint8_t*)0x7fff00200d4e = t753;
    *(uint8_t*)0x7fff00200d4d = t754;
    *(uint8_t*)0x7fff00200d4c = t755;
    *(uint8_t*)0x7fff00200d4b = t756;
    *(uint8_t*)0x7fff00200d4a = t757;
    *(uint8_t*)0x7fff00200d49 = t758;
    *(uint8_t*)0x7fff00200d48 = t759;
    *(uint8_t*)0x7fff00200d47 = t752;
    *(uint8_t*)0x7fff00200d46 = t753;
    *(uint8_t*)0x7fff00200d45 = t754;
    *(uint8_t*)0x7fff00200d44 = t755;
    *(uint8_t*)0x7fff00200d43 = t756;
    *(uint8_t*)0x7fff00200d42 = t757;
    *(uint8_t*)0x7fff00200d41 = t758;
    *(uint128_t*)0x7fff00200d40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200d5f = t752;
    *(uint8_t*)0x7fff00200d5e = t753;
    *(uint8_t*)0x7fff00200d5d = t754;
    *(uint8_t*)0x7fff00200d5c = t755;
    *(uint8_t*)0x7fff00200d5b = t756;
    *(uint8_t*)0x7fff00200d5a = t757;
    *(uint8_t*)0x7fff00200d59 = t758;
    *(uint8_t*)0x7fff00200d58 = t759;
    *(uint8_t*)0x7fff00200d57 = t752;
    *(uint8_t*)0x7fff00200d56 = t753;
    *(uint8_t*)0x7fff00200d55 = t754;
    *(uint8_t*)0x7fff00200d54 = t755;
    *(uint8_t*)0x7fff00200d53 = t756;
    *(uint8_t*)0x7fff00200d52 = t757;
    *(uint8_t*)0x7fff00200d51 = t758;
    *(uint128_t*)0x7fff00200d50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t284;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200d6f = t752;
    *(uint8_t*)0x7fff00200d6e = t753;
    *(uint8_t*)0x7fff00200d6d = t754;
    *(uint8_t*)0x7fff00200d6c = t755;
    *(uint8_t*)0x7fff00200d6b = t756;
    *(uint8_t*)0x7fff00200d6a = t757;
    *(uint8_t*)0x7fff00200d69 = t758;
    *(uint8_t*)0x7fff00200d68 = t759;
    *(uint8_t*)0x7fff00200d67 = t752;
    *(uint8_t*)0x7fff00200d66 = t753;
    *(uint8_t*)0x7fff00200d65 = t754;
    *(uint8_t*)0x7fff00200d64 = t755;
    *(uint8_t*)0x7fff00200d63 = t756;
    *(uint8_t*)0x7fff00200d62 = t757;
    *(uint8_t*)0x7fff00200d61 = t758;
    *(uint128_t*)0x7fff00200d60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200d7f = t752;
    *(uint8_t*)0x7fff00200d7e = t753;
    *(uint8_t*)0x7fff00200d7d = t754;
    *(uint8_t*)0x7fff00200d7c = t755;
    *(uint8_t*)0x7fff00200d7b = t756;
    *(uint8_t*)0x7fff00200d7a = t757;
    *(uint8_t*)0x7fff00200d79 = t758;
    *(uint8_t*)0x7fff00200d78 = t759;
    *(uint8_t*)0x7fff00200d77 = t752;
    *(uint8_t*)0x7fff00200d76 = t753;
    *(uint8_t*)0x7fff00200d75 = t754;
    *(uint8_t*)0x7fff00200d74 = t755;
    *(uint8_t*)0x7fff00200d73 = t756;
    *(uint8_t*)0x7fff00200d72 = t757;
    *(uint8_t*)0x7fff00200d71 = t758;
    *(uint128_t*)0x7fff00200d70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d8f = t752;
    *(uint8_t*)0x7fff00200d8e = t753;
    *(uint8_t*)0x7fff00200d8d = t754;
    *(uint8_t*)0x7fff00200d8c = t755;
    *(uint8_t*)0x7fff00200d8b = t756;
    *(uint8_t*)0x7fff00200d8a = t757;
    *(uint8_t*)0x7fff00200d89 = t758;
    *(uint8_t*)0x7fff00200d88 = t759;
    *(uint8_t*)0x7fff00200d87 = t752;
    *(uint8_t*)0x7fff00200d86 = t753;
    *(uint8_t*)0x7fff00200d85 = t754;
    *(uint8_t*)0x7fff00200d84 = t755;
    *(uint8_t*)0x7fff00200d83 = t756;
    *(uint8_t*)0x7fff00200d82 = t757;
    *(uint8_t*)0x7fff00200d81 = t758;
    *(uint128_t*)0x7fff00200d80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200d9f = t752;
    *(uint8_t*)0x7fff00200d9e = t753;
    *(uint8_t*)0x7fff00200d9d = t754;
    *(uint8_t*)0x7fff00200d9c = t755;
    *(uint8_t*)0x7fff00200d9b = t756;
    *(uint8_t*)0x7fff00200d9a = t757;
    *(uint8_t*)0x7fff00200d99 = t758;
    *(uint8_t*)0x7fff00200d98 = t759;
    *(uint8_t*)0x7fff00200d97 = t752;
    *(uint8_t*)0x7fff00200d96 = t753;
    *(uint8_t*)0x7fff00200d95 = t754;
    *(uint8_t*)0x7fff00200d94 = t755;
    *(uint8_t*)0x7fff00200d93 = t756;
    *(uint8_t*)0x7fff00200d92 = t757;
    *(uint8_t*)0x7fff00200d91 = t758;
    *(uint128_t*)0x7fff00200d90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200daf = t752;
    *(uint8_t*)0x7fff00200dae = t753;
    *(uint8_t*)0x7fff00200dad = t754;
    *(uint8_t*)0x7fff00200dac = t755;
    *(uint8_t*)0x7fff00200dab = t756;
    *(uint8_t*)0x7fff00200daa = t757;
    *(uint8_t*)0x7fff00200da9 = t758;
    *(uint8_t*)0x7fff00200da8 = t759;
    *(uint8_t*)0x7fff00200da7 = t752;
    *(uint8_t*)0x7fff00200da6 = t753;
    *(uint8_t*)0x7fff00200da5 = t754;
    *(uint8_t*)0x7fff00200da4 = t755;
    *(uint8_t*)0x7fff00200da3 = t756;
    *(uint8_t*)0x7fff00200da2 = t757;
    *(uint8_t*)0x7fff00200da1 = t758;
    *(uint128_t*)0x7fff00200da0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200dbf = t752;
    *(uint8_t*)0x7fff00200dbe = t753;
    *(uint8_t*)0x7fff00200dbd = t754;
    *(uint8_t*)0x7fff00200dbc = t755;
    *(uint8_t*)0x7fff00200dbb = t756;
    *(uint8_t*)0x7fff00200dba = t757;
    *(uint8_t*)0x7fff00200db9 = t758;
    *(uint8_t*)0x7fff00200db8 = t759;
    *(uint8_t*)0x7fff00200db7 = t752;
    *(uint8_t*)0x7fff00200db6 = t753;
    *(uint8_t*)0x7fff00200db5 = t754;
    *(uint8_t*)0x7fff00200db4 = t755;
    *(uint8_t*)0x7fff00200db3 = t756;
    *(uint8_t*)0x7fff00200db2 = t757;
    *(uint8_t*)0x7fff00200db1 = t758;
    *(uint128_t*)0x7fff00200db0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200dcf = t752;
    *(uint8_t*)0x7fff00200dce = t753;
    *(uint8_t*)0x7fff00200dcd = t754;
    *(uint8_t*)0x7fff00200dcc = t755;
    *(uint8_t*)0x7fff00200dcb = t756;
    *(uint8_t*)0x7fff00200dca = t757;
    *(uint8_t*)0x7fff00200dc9 = t758;
    *(uint8_t*)0x7fff00200dc8 = t759;
    *(uint8_t*)0x7fff00200dc7 = t752;
    *(uint8_t*)0x7fff00200dc6 = t753;
    *(uint8_t*)0x7fff00200dc5 = t754;
    *(uint8_t*)0x7fff00200dc4 = t755;
    *(uint8_t*)0x7fff00200dc3 = t756;
    *(uint8_t*)0x7fff00200dc2 = t757;
    *(uint8_t*)0x7fff00200dc1 = t758;
    *(uint128_t*)0x7fff00200dc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200ddf = t752;
    *(uint8_t*)0x7fff00200dde = t753;
    *(uint8_t*)0x7fff00200ddd = t754;
    *(uint8_t*)0x7fff00200ddc = t755;
    *(uint8_t*)0x7fff00200ddb = t756;
    *(uint8_t*)0x7fff00200dda = t757;
    *(uint8_t*)0x7fff00200dd9 = t758;
    *(uint8_t*)0x7fff00200dd8 = t759;
    *(uint8_t*)0x7fff00200dd7 = t752;
    *(uint8_t*)0x7fff00200dd6 = t753;
    *(uint8_t*)0x7fff00200dd5 = t754;
    *(uint8_t*)0x7fff00200dd4 = t755;
    *(uint8_t*)0x7fff00200dd3 = t756;
    *(uint8_t*)0x7fff00200dd2 = t757;
    *(uint8_t*)0x7fff00200dd1 = t758;
    *(uint128_t*)0x7fff00200dd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t286;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200def = t752;
    *(uint8_t*)0x7fff00200dee = t753;
    *(uint8_t*)0x7fff00200ded = t754;
    *(uint8_t*)0x7fff00200dec = t755;
    *(uint8_t*)0x7fff00200deb = t756;
    *(uint8_t*)0x7fff00200dea = t757;
    *(uint8_t*)0x7fff00200de9 = t758;
    *(uint8_t*)0x7fff00200de8 = t759;
    *(uint8_t*)0x7fff00200de7 = t752;
    *(uint8_t*)0x7fff00200de6 = t753;
    *(uint8_t*)0x7fff00200de5 = t754;
    *(uint8_t*)0x7fff00200de4 = t755;
    *(uint8_t*)0x7fff00200de3 = t756;
    *(uint8_t*)0x7fff00200de2 = t757;
    *(uint8_t*)0x7fff00200de1 = t758;
    *(uint128_t*)0x7fff00200de0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200dff = t752;
    *(uint8_t*)0x7fff00200dfe = t753;
    *(uint8_t*)0x7fff00200dfd = t754;
    *(uint8_t*)0x7fff00200dfc = t755;
    *(uint8_t*)0x7fff00200dfb = t756;
    *(uint8_t*)0x7fff00200dfa = t757;
    *(uint8_t*)0x7fff00200df9 = t758;
    *(uint8_t*)0x7fff00200df8 = t759;
    *(uint8_t*)0x7fff00200df7 = t752;
    *(uint8_t*)0x7fff00200df6 = t753;
    *(uint8_t*)0x7fff00200df5 = t754;
    *(uint8_t*)0x7fff00200df4 = t755;
    *(uint8_t*)0x7fff00200df3 = t756;
    *(uint8_t*)0x7fff00200df2 = t757;
    *(uint8_t*)0x7fff00200df1 = t758;
    *(uint128_t*)0x7fff00200df0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e0f = t752;
    *(uint8_t*)0x7fff00200e0e = t753;
    *(uint8_t*)0x7fff00200e0d = t754;
    *(uint8_t*)0x7fff00200e0c = t755;
    *(uint8_t*)0x7fff00200e0b = t756;
    *(uint8_t*)0x7fff00200e0a = t757;
    *(uint8_t*)0x7fff00200e09 = t758;
    *(uint8_t*)0x7fff00200e08 = t759;
    *(uint8_t*)0x7fff00200e07 = t752;
    *(uint8_t*)0x7fff00200e06 = t753;
    *(uint8_t*)0x7fff00200e05 = t754;
    *(uint8_t*)0x7fff00200e04 = t755;
    *(uint8_t*)0x7fff00200e03 = t756;
    *(uint8_t*)0x7fff00200e02 = t757;
    *(uint8_t*)0x7fff00200e01 = t758;
    *(uint128_t*)0x7fff00200e00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200e1f = t752;
    *(uint8_t*)0x7fff00200e1e = t753;
    *(uint8_t*)0x7fff00200e1d = t754;
    *(uint8_t*)0x7fff00200e1c = t755;
    *(uint8_t*)0x7fff00200e1b = t756;
    *(uint8_t*)0x7fff00200e1a = t757;
    *(uint8_t*)0x7fff00200e19 = t758;
    *(uint8_t*)0x7fff00200e18 = t759;
    *(uint8_t*)0x7fff00200e17 = t752;
    *(uint8_t*)0x7fff00200e16 = t753;
    *(uint8_t*)0x7fff00200e15 = t754;
    *(uint8_t*)0x7fff00200e14 = t755;
    *(uint8_t*)0x7fff00200e13 = t756;
    *(uint8_t*)0x7fff00200e12 = t757;
    *(uint8_t*)0x7fff00200e11 = t758;
    *(uint128_t*)0x7fff00200e10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200e2f = t752;
    *(uint8_t*)0x7fff00200e2e = t753;
    *(uint8_t*)0x7fff00200e2d = t754;
    *(uint8_t*)0x7fff00200e2c = t755;
    *(uint8_t*)0x7fff00200e2b = t756;
    *(uint8_t*)0x7fff00200e2a = t757;
    *(uint8_t*)0x7fff00200e29 = t758;
    *(uint8_t*)0x7fff00200e28 = t759;
    *(uint8_t*)0x7fff00200e27 = t752;
    *(uint8_t*)0x7fff00200e26 = t753;
    *(uint8_t*)0x7fff00200e25 = t754;
    *(uint8_t*)0x7fff00200e24 = t755;
    *(uint8_t*)0x7fff00200e23 = t756;
    *(uint8_t*)0x7fff00200e22 = t757;
    *(uint8_t*)0x7fff00200e21 = t758;
    *(uint128_t*)0x7fff00200e20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200e3f = t752;
    *(uint8_t*)0x7fff00200e3e = t753;
    *(uint8_t*)0x7fff00200e3d = t754;
    *(uint8_t*)0x7fff00200e3c = t755;
    *(uint8_t*)0x7fff00200e3b = t756;
    *(uint8_t*)0x7fff00200e3a = t757;
    *(uint8_t*)0x7fff00200e39 = t758;
    *(uint8_t*)0x7fff00200e38 = t759;
    *(uint8_t*)0x7fff00200e37 = t752;
    *(uint8_t*)0x7fff00200e36 = t753;
    *(uint8_t*)0x7fff00200e35 = t754;
    *(uint8_t*)0x7fff00200e34 = t755;
    *(uint8_t*)0x7fff00200e33 = t756;
    *(uint8_t*)0x7fff00200e32 = t757;
    *(uint8_t*)0x7fff00200e31 = t758;
    *(uint128_t*)0x7fff00200e30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200e4f = t752;
    *(uint8_t*)0x7fff00200e4e = t753;
    *(uint8_t*)0x7fff00200e4d = t754;
    *(uint8_t*)0x7fff00200e4c = t755;
    *(uint8_t*)0x7fff00200e4b = t756;
    *(uint8_t*)0x7fff00200e4a = t757;
    *(uint8_t*)0x7fff00200e49 = t758;
    *(uint8_t*)0x7fff00200e48 = t759;
    *(uint8_t*)0x7fff00200e47 = t752;
    *(uint8_t*)0x7fff00200e46 = t753;
    *(uint8_t*)0x7fff00200e45 = t754;
    *(uint8_t*)0x7fff00200e44 = t755;
    *(uint8_t*)0x7fff00200e43 = t756;
    *(uint8_t*)0x7fff00200e42 = t757;
    *(uint8_t*)0x7fff00200e41 = t758;
    *(uint128_t*)0x7fff00200e40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200e5f = t752;
    *(uint8_t*)0x7fff00200e5e = t753;
    *(uint8_t*)0x7fff00200e5d = t754;
    *(uint8_t*)0x7fff00200e5c = t755;
    *(uint8_t*)0x7fff00200e5b = t756;
    *(uint8_t*)0x7fff00200e5a = t757;
    *(uint8_t*)0x7fff00200e59 = t758;
    *(uint8_t*)0x7fff00200e58 = t759;
    *(uint8_t*)0x7fff00200e57 = t752;
    *(uint8_t*)0x7fff00200e56 = t753;
    *(uint8_t*)0x7fff00200e55 = t754;
    *(uint8_t*)0x7fff00200e54 = t755;
    *(uint8_t*)0x7fff00200e53 = t756;
    *(uint8_t*)0x7fff00200e52 = t757;
    *(uint8_t*)0x7fff00200e51 = t758;
    *(uint128_t*)0x7fff00200e50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t288;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200e6f = t752;
    *(uint8_t*)0x7fff00200e6e = t753;
    *(uint8_t*)0x7fff00200e6d = t754;
    *(uint8_t*)0x7fff00200e6c = t755;
    *(uint8_t*)0x7fff00200e6b = t756;
    *(uint8_t*)0x7fff00200e6a = t757;
    *(uint8_t*)0x7fff00200e69 = t758;
    *(uint8_t*)0x7fff00200e68 = t759;
    *(uint8_t*)0x7fff00200e67 = t752;
    *(uint8_t*)0x7fff00200e66 = t753;
    *(uint8_t*)0x7fff00200e65 = t754;
    *(uint8_t*)0x7fff00200e64 = t755;
    *(uint8_t*)0x7fff00200e63 = t756;
    *(uint8_t*)0x7fff00200e62 = t757;
    *(uint8_t*)0x7fff00200e61 = t758;
    *(uint128_t*)0x7fff00200e60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200e7f = t752;
    *(uint8_t*)0x7fff00200e7e = t753;
    *(uint8_t*)0x7fff00200e7d = t754;
    *(uint8_t*)0x7fff00200e7c = t755;
    *(uint8_t*)0x7fff00200e7b = t756;
    *(uint8_t*)0x7fff00200e7a = t757;
    *(uint8_t*)0x7fff00200e79 = t758;
    *(uint8_t*)0x7fff00200e78 = t759;
    *(uint8_t*)0x7fff00200e77 = t752;
    *(uint8_t*)0x7fff00200e76 = t753;
    *(uint8_t*)0x7fff00200e75 = t754;
    *(uint8_t*)0x7fff00200e74 = t755;
    *(uint8_t*)0x7fff00200e73 = t756;
    *(uint8_t*)0x7fff00200e72 = t757;
    *(uint8_t*)0x7fff00200e71 = t758;
    *(uint128_t*)0x7fff00200e70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e8f = t752;
    *(uint8_t*)0x7fff00200e8e = t753;
    *(uint8_t*)0x7fff00200e8d = t754;
    *(uint8_t*)0x7fff00200e8c = t755;
    *(uint8_t*)0x7fff00200e8b = t756;
    *(uint8_t*)0x7fff00200e8a = t757;
    *(uint8_t*)0x7fff00200e89 = t758;
    *(uint8_t*)0x7fff00200e88 = t759;
    *(uint8_t*)0x7fff00200e87 = t752;
    *(uint8_t*)0x7fff00200e86 = t753;
    *(uint8_t*)0x7fff00200e85 = t754;
    *(uint8_t*)0x7fff00200e84 = t755;
    *(uint8_t*)0x7fff00200e83 = t756;
    *(uint8_t*)0x7fff00200e82 = t757;
    *(uint8_t*)0x7fff00200e81 = t758;
    *(uint128_t*)0x7fff00200e80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200e9f = t752;
    *(uint8_t*)0x7fff00200e9e = t753;
    *(uint8_t*)0x7fff00200e9d = t754;
    *(uint8_t*)0x7fff00200e9c = t755;
    *(uint8_t*)0x7fff00200e9b = t756;
    *(uint8_t*)0x7fff00200e9a = t757;
    *(uint8_t*)0x7fff00200e99 = t758;
    *(uint8_t*)0x7fff00200e98 = t759;
    *(uint8_t*)0x7fff00200e97 = t752;
    *(uint8_t*)0x7fff00200e96 = t753;
    *(uint8_t*)0x7fff00200e95 = t754;
    *(uint8_t*)0x7fff00200e94 = t755;
    *(uint8_t*)0x7fff00200e93 = t756;
    *(uint8_t*)0x7fff00200e92 = t757;
    *(uint8_t*)0x7fff00200e91 = t758;
    *(uint128_t*)0x7fff00200e90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200eaf = t752;
    *(uint8_t*)0x7fff00200eae = t753;
    *(uint8_t*)0x7fff00200ead = t754;
    *(uint8_t*)0x7fff00200eac = t755;
    *(uint8_t*)0x7fff00200eab = t756;
    *(uint8_t*)0x7fff00200eaa = t757;
    *(uint8_t*)0x7fff00200ea9 = t758;
    *(uint8_t*)0x7fff00200ea8 = t759;
    *(uint8_t*)0x7fff00200ea7 = t752;
    *(uint8_t*)0x7fff00200ea6 = t753;
    *(uint8_t*)0x7fff00200ea5 = t754;
    *(uint8_t*)0x7fff00200ea4 = t755;
    *(uint8_t*)0x7fff00200ea3 = t756;
    *(uint8_t*)0x7fff00200ea2 = t757;
    *(uint8_t*)0x7fff00200ea1 = t758;
    *(uint128_t*)0x7fff00200ea0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200ebf = t752;
    *(uint8_t*)0x7fff00200ebe = t753;
    *(uint8_t*)0x7fff00200ebd = t754;
    *(uint8_t*)0x7fff00200ebc = t755;
    *(uint8_t*)0x7fff00200ebb = t756;
    *(uint8_t*)0x7fff00200eba = t757;
    *(uint8_t*)0x7fff00200eb9 = t758;
    *(uint8_t*)0x7fff00200eb8 = t759;
    *(uint8_t*)0x7fff00200eb7 = t752;
    *(uint8_t*)0x7fff00200eb6 = t753;
    *(uint8_t*)0x7fff00200eb5 = t754;
    *(uint8_t*)0x7fff00200eb4 = t755;
    *(uint8_t*)0x7fff00200eb3 = t756;
    *(uint8_t*)0x7fff00200eb2 = t757;
    *(uint8_t*)0x7fff00200eb1 = t758;
    *(uint128_t*)0x7fff00200eb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200ecf = t752;
    *(uint8_t*)0x7fff00200ece = t753;
    *(uint8_t*)0x7fff00200ecd = t754;
    *(uint8_t*)0x7fff00200ecc = t755;
    *(uint8_t*)0x7fff00200ecb = t756;
    *(uint8_t*)0x7fff00200eca = t757;
    *(uint8_t*)0x7fff00200ec9 = t758;
    *(uint8_t*)0x7fff00200ec8 = t759;
    *(uint8_t*)0x7fff00200ec7 = t752;
    *(uint8_t*)0x7fff00200ec6 = t753;
    *(uint8_t*)0x7fff00200ec5 = t754;
    *(uint8_t*)0x7fff00200ec4 = t755;
    *(uint8_t*)0x7fff00200ec3 = t756;
    *(uint8_t*)0x7fff00200ec2 = t757;
    *(uint8_t*)0x7fff00200ec1 = t758;
    *(uint128_t*)0x7fff00200ec0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200edf = t752;
    *(uint8_t*)0x7fff00200ede = t753;
    *(uint8_t*)0x7fff00200edd = t754;
    *(uint8_t*)0x7fff00200edc = t755;
    *(uint8_t*)0x7fff00200edb = t756;
    *(uint8_t*)0x7fff00200eda = t757;
    *(uint8_t*)0x7fff00200ed9 = t758;
    *(uint8_t*)0x7fff00200ed8 = t759;
    *(uint8_t*)0x7fff00200ed7 = t752;
    *(uint8_t*)0x7fff00200ed6 = t753;
    *(uint8_t*)0x7fff00200ed5 = t754;
    *(uint8_t*)0x7fff00200ed4 = t755;
    *(uint8_t*)0x7fff00200ed3 = t756;
    *(uint8_t*)0x7fff00200ed2 = t757;
    *(uint8_t*)0x7fff00200ed1 = t758;
    *(uint128_t*)0x7fff00200ed0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t290;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200eef = t752;
    *(uint8_t*)0x7fff00200eee = t753;
    *(uint8_t*)0x7fff00200eed = t754;
    *(uint8_t*)0x7fff00200eec = t755;
    *(uint8_t*)0x7fff00200eeb = t756;
    *(uint8_t*)0x7fff00200eea = t757;
    *(uint8_t*)0x7fff00200ee9 = t758;
    *(uint8_t*)0x7fff00200ee8 = t759;
    *(uint8_t*)0x7fff00200ee7 = t752;
    *(uint8_t*)0x7fff00200ee6 = t753;
    *(uint8_t*)0x7fff00200ee5 = t754;
    *(uint8_t*)0x7fff00200ee4 = t755;
    *(uint8_t*)0x7fff00200ee3 = t756;
    *(uint8_t*)0x7fff00200ee2 = t757;
    *(uint8_t*)0x7fff00200ee1 = t758;
    *(uint128_t*)0x7fff00200ee0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200eff = t752;
    *(uint8_t*)0x7fff00200efe = t753;
    *(uint8_t*)0x7fff00200efd = t754;
    *(uint8_t*)0x7fff00200efc = t755;
    *(uint8_t*)0x7fff00200efb = t756;
    *(uint8_t*)0x7fff00200efa = t757;
    *(uint8_t*)0x7fff00200ef9 = t758;
    *(uint8_t*)0x7fff00200ef8 = t759;
    *(uint8_t*)0x7fff00200ef7 = t752;
    *(uint8_t*)0x7fff00200ef6 = t753;
    *(uint8_t*)0x7fff00200ef5 = t754;
    *(uint8_t*)0x7fff00200ef4 = t755;
    *(uint8_t*)0x7fff00200ef3 = t756;
    *(uint8_t*)0x7fff00200ef2 = t757;
    *(uint8_t*)0x7fff00200ef1 = t758;
    *(uint128_t*)0x7fff00200ef0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f0f = t752;
    *(uint8_t*)0x7fff00200f0e = t753;
    *(uint8_t*)0x7fff00200f0d = t754;
    *(uint8_t*)0x7fff00200f0c = t755;
    *(uint8_t*)0x7fff00200f0b = t756;
    *(uint8_t*)0x7fff00200f0a = t757;
    *(uint8_t*)0x7fff00200f09 = t758;
    *(uint8_t*)0x7fff00200f08 = t759;
    *(uint8_t*)0x7fff00200f07 = t752;
    *(uint8_t*)0x7fff00200f06 = t753;
    *(uint8_t*)0x7fff00200f05 = t754;
    *(uint8_t*)0x7fff00200f04 = t755;
    *(uint8_t*)0x7fff00200f03 = t756;
    *(uint8_t*)0x7fff00200f02 = t757;
    *(uint8_t*)0x7fff00200f01 = t758;
    *(uint128_t*)0x7fff00200f00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200f1f = t752;
    *(uint8_t*)0x7fff00200f1e = t753;
    *(uint8_t*)0x7fff00200f1d = t754;
    *(uint8_t*)0x7fff00200f1c = t755;
    *(uint8_t*)0x7fff00200f1b = t756;
    *(uint8_t*)0x7fff00200f1a = t757;
    *(uint8_t*)0x7fff00200f19 = t758;
    *(uint8_t*)0x7fff00200f18 = t759;
    *(uint8_t*)0x7fff00200f17 = t752;
    *(uint8_t*)0x7fff00200f16 = t753;
    *(uint8_t*)0x7fff00200f15 = t754;
    *(uint8_t*)0x7fff00200f14 = t755;
    *(uint8_t*)0x7fff00200f13 = t756;
    *(uint8_t*)0x7fff00200f12 = t757;
    *(uint8_t*)0x7fff00200f11 = t758;
    *(uint128_t*)0x7fff00200f10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200f2f = t752;
    *(uint8_t*)0x7fff00200f2e = t753;
    *(uint8_t*)0x7fff00200f2d = t754;
    *(uint8_t*)0x7fff00200f2c = t755;
    *(uint8_t*)0x7fff00200f2b = t756;
    *(uint8_t*)0x7fff00200f2a = t757;
    *(uint8_t*)0x7fff00200f29 = t758;
    *(uint8_t*)0x7fff00200f28 = t759;
    *(uint8_t*)0x7fff00200f27 = t752;
    *(uint8_t*)0x7fff00200f26 = t753;
    *(uint8_t*)0x7fff00200f25 = t754;
    *(uint8_t*)0x7fff00200f24 = t755;
    *(uint8_t*)0x7fff00200f23 = t756;
    *(uint8_t*)0x7fff00200f22 = t757;
    *(uint8_t*)0x7fff00200f21 = t758;
    *(uint128_t*)0x7fff00200f20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200f3f = t752;
    *(uint8_t*)0x7fff00200f3e = t753;
    *(uint8_t*)0x7fff00200f3d = t754;
    *(uint8_t*)0x7fff00200f3c = t755;
    *(uint8_t*)0x7fff00200f3b = t756;
    *(uint8_t*)0x7fff00200f3a = t757;
    *(uint8_t*)0x7fff00200f39 = t758;
    *(uint8_t*)0x7fff00200f38 = t759;
    *(uint8_t*)0x7fff00200f37 = t752;
    *(uint8_t*)0x7fff00200f36 = t753;
    *(uint8_t*)0x7fff00200f35 = t754;
    *(uint8_t*)0x7fff00200f34 = t755;
    *(uint8_t*)0x7fff00200f33 = t756;
    *(uint8_t*)0x7fff00200f32 = t757;
    *(uint8_t*)0x7fff00200f31 = t758;
    *(uint128_t*)0x7fff00200f30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200f4f = t752;
    *(uint8_t*)0x7fff00200f4e = t753;
    *(uint8_t*)0x7fff00200f4d = t754;
    *(uint8_t*)0x7fff00200f4c = t755;
    *(uint8_t*)0x7fff00200f4b = t756;
    *(uint8_t*)0x7fff00200f4a = t757;
    *(uint8_t*)0x7fff00200f49 = t758;
    *(uint8_t*)0x7fff00200f48 = t759;
    *(uint8_t*)0x7fff00200f47 = t752;
    *(uint8_t*)0x7fff00200f46 = t753;
    *(uint8_t*)0x7fff00200f45 = t754;
    *(uint8_t*)0x7fff00200f44 = t755;
    *(uint8_t*)0x7fff00200f43 = t756;
    *(uint8_t*)0x7fff00200f42 = t757;
    *(uint8_t*)0x7fff00200f41 = t758;
    *(uint128_t*)0x7fff00200f40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200f5f = t752;
    *(uint8_t*)0x7fff00200f5e = t753;
    *(uint8_t*)0x7fff00200f5d = t754;
    *(uint8_t*)0x7fff00200f5c = t755;
    *(uint8_t*)0x7fff00200f5b = t756;
    *(uint8_t*)0x7fff00200f5a = t757;
    *(uint8_t*)0x7fff00200f59 = t758;
    *(uint8_t*)0x7fff00200f58 = t759;
    *(uint8_t*)0x7fff00200f57 = t752;
    *(uint8_t*)0x7fff00200f56 = t753;
    *(uint8_t*)0x7fff00200f55 = t754;
    *(uint8_t*)0x7fff00200f54 = t755;
    *(uint8_t*)0x7fff00200f53 = t756;
    *(uint8_t*)0x7fff00200f52 = t757;
    *(uint8_t*)0x7fff00200f51 = t758;
    *(uint128_t*)0x7fff00200f50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t292;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200f6f = t752;
    *(uint8_t*)0x7fff00200f6e = t753;
    *(uint8_t*)0x7fff00200f6d = t754;
    *(uint8_t*)0x7fff00200f6c = t755;
    *(uint8_t*)0x7fff00200f6b = t756;
    *(uint8_t*)0x7fff00200f6a = t757;
    *(uint8_t*)0x7fff00200f69 = t758;
    *(uint8_t*)0x7fff00200f68 = t759;
    *(uint8_t*)0x7fff00200f67 = t752;
    *(uint8_t*)0x7fff00200f66 = t753;
    *(uint8_t*)0x7fff00200f65 = t754;
    *(uint8_t*)0x7fff00200f64 = t755;
    *(uint8_t*)0x7fff00200f63 = t756;
    *(uint8_t*)0x7fff00200f62 = t757;
    *(uint8_t*)0x7fff00200f61 = t758;
    *(uint128_t*)0x7fff00200f60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200f7f = t752;
    *(uint8_t*)0x7fff00200f7e = t753;
    *(uint8_t*)0x7fff00200f7d = t754;
    *(uint8_t*)0x7fff00200f7c = t755;
    *(uint8_t*)0x7fff00200f7b = t756;
    *(uint8_t*)0x7fff00200f7a = t757;
    *(uint8_t*)0x7fff00200f79 = t758;
    *(uint8_t*)0x7fff00200f78 = t759;
    *(uint8_t*)0x7fff00200f77 = t752;
    *(uint8_t*)0x7fff00200f76 = t753;
    *(uint8_t*)0x7fff00200f75 = t754;
    *(uint8_t*)0x7fff00200f74 = t755;
    *(uint8_t*)0x7fff00200f73 = t756;
    *(uint8_t*)0x7fff00200f72 = t757;
    *(uint8_t*)0x7fff00200f71 = t758;
    *(uint128_t*)0x7fff00200f70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f8f = t752;
    *(uint8_t*)0x7fff00200f8e = t753;
    *(uint8_t*)0x7fff00200f8d = t754;
    *(uint8_t*)0x7fff00200f8c = t755;
    *(uint8_t*)0x7fff00200f8b = t756;
    *(uint8_t*)0x7fff00200f8a = t757;
    *(uint8_t*)0x7fff00200f89 = t758;
    *(uint8_t*)0x7fff00200f88 = t759;
    *(uint8_t*)0x7fff00200f87 = t752;
    *(uint8_t*)0x7fff00200f86 = t753;
    *(uint8_t*)0x7fff00200f85 = t754;
    *(uint8_t*)0x7fff00200f84 = t755;
    *(uint8_t*)0x7fff00200f83 = t756;
    *(uint8_t*)0x7fff00200f82 = t757;
    *(uint8_t*)0x7fff00200f81 = t758;
    *(uint128_t*)0x7fff00200f80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200f9f = t752;
    *(uint8_t*)0x7fff00200f9e = t753;
    *(uint8_t*)0x7fff00200f9d = t754;
    *(uint8_t*)0x7fff00200f9c = t755;
    *(uint8_t*)0x7fff00200f9b = t756;
    *(uint8_t*)0x7fff00200f9a = t757;
    *(uint8_t*)0x7fff00200f99 = t758;
    *(uint8_t*)0x7fff00200f98 = t759;
    *(uint8_t*)0x7fff00200f97 = t752;
    *(uint8_t*)0x7fff00200f96 = t753;
    *(uint8_t*)0x7fff00200f95 = t754;
    *(uint8_t*)0x7fff00200f94 = t755;
    *(uint8_t*)0x7fff00200f93 = t756;
    *(uint8_t*)0x7fff00200f92 = t757;
    *(uint8_t*)0x7fff00200f91 = t758;
    *(uint128_t*)0x7fff00200f90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200faf = t752;
    *(uint8_t*)0x7fff00200fae = t753;
    *(uint8_t*)0x7fff00200fad = t754;
    *(uint8_t*)0x7fff00200fac = t755;
    *(uint8_t*)0x7fff00200fab = t756;
    *(uint8_t*)0x7fff00200faa = t757;
    *(uint8_t*)0x7fff00200fa9 = t758;
    *(uint8_t*)0x7fff00200fa8 = t759;
    *(uint8_t*)0x7fff00200fa7 = t752;
    *(uint8_t*)0x7fff00200fa6 = t753;
    *(uint8_t*)0x7fff00200fa5 = t754;
    *(uint8_t*)0x7fff00200fa4 = t755;
    *(uint8_t*)0x7fff00200fa3 = t756;
    *(uint8_t*)0x7fff00200fa2 = t757;
    *(uint8_t*)0x7fff00200fa1 = t758;
    *(uint128_t*)0x7fff00200fa0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200fbf = t752;
    *(uint8_t*)0x7fff00200fbe = t753;
    *(uint8_t*)0x7fff00200fbd = t754;
    *(uint8_t*)0x7fff00200fbc = t755;
    *(uint8_t*)0x7fff00200fbb = t756;
    *(uint8_t*)0x7fff00200fba = t757;
    *(uint8_t*)0x7fff00200fb9 = t758;
    *(uint8_t*)0x7fff00200fb8 = t759;
    *(uint8_t*)0x7fff00200fb7 = t752;
    *(uint8_t*)0x7fff00200fb6 = t753;
    *(uint8_t*)0x7fff00200fb5 = t754;
    *(uint8_t*)0x7fff00200fb4 = t755;
    *(uint8_t*)0x7fff00200fb3 = t756;
    *(uint8_t*)0x7fff00200fb2 = t757;
    *(uint8_t*)0x7fff00200fb1 = t758;
    *(uint128_t*)0x7fff00200fb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200fcf = t752;
    *(uint8_t*)0x7fff00200fce = t753;
    *(uint8_t*)0x7fff00200fcd = t754;
    *(uint8_t*)0x7fff00200fcc = t755;
    *(uint8_t*)0x7fff00200fcb = t756;
    *(uint8_t*)0x7fff00200fca = t757;
    *(uint8_t*)0x7fff00200fc9 = t758;
    *(uint8_t*)0x7fff00200fc8 = t759;
    *(uint8_t*)0x7fff00200fc7 = t752;
    *(uint8_t*)0x7fff00200fc6 = t753;
    *(uint8_t*)0x7fff00200fc5 = t754;
    *(uint8_t*)0x7fff00200fc4 = t755;
    *(uint8_t*)0x7fff00200fc3 = t756;
    *(uint8_t*)0x7fff00200fc2 = t757;
    *(uint8_t*)0x7fff00200fc1 = t758;
    *(uint128_t*)0x7fff00200fc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200fdf = t752;
    *(uint8_t*)0x7fff00200fde = t753;
    *(uint8_t*)0x7fff00200fdd = t754;
    *(uint8_t*)0x7fff00200fdc = t755;
    *(uint8_t*)0x7fff00200fdb = t756;
    *(uint8_t*)0x7fff00200fda = t757;
    *(uint8_t*)0x7fff00200fd9 = t758;
    *(uint8_t*)0x7fff00200fd8 = t759;
    *(uint8_t*)0x7fff00200fd7 = t752;
    *(uint8_t*)0x7fff00200fd6 = t753;
    *(uint8_t*)0x7fff00200fd5 = t754;
    *(uint8_t*)0x7fff00200fd4 = t755;
    *(uint8_t*)0x7fff00200fd3 = t756;
    *(uint8_t*)0x7fff00200fd2 = t757;
    *(uint8_t*)0x7fff00200fd1 = t758;
    *(uint128_t*)0x7fff00200fd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t294;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200fef = t752;
    *(uint8_t*)0x7fff00200fee = t753;
    *(uint8_t*)0x7fff00200fed = t754;
    *(uint8_t*)0x7fff00200fec = t755;
    *(uint8_t*)0x7fff00200feb = t756;
    *(uint8_t*)0x7fff00200fea = t757;
    *(uint8_t*)0x7fff00200fe9 = t758;
    *(uint8_t*)0x7fff00200fe8 = t759;
    *(uint8_t*)0x7fff00200fe7 = t752;
    *(uint8_t*)0x7fff00200fe6 = t753;
    *(uint8_t*)0x7fff00200fe5 = t754;
    *(uint8_t*)0x7fff00200fe4 = t755;
    *(uint8_t*)0x7fff00200fe3 = t756;
    *(uint8_t*)0x7fff00200fe2 = t757;
    *(uint8_t*)0x7fff00200fe1 = t758;
    *(uint128_t*)0x7fff00200fe0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200fff = t752;
    *(uint8_t*)0x7fff00200ffe = t753;
    *(uint8_t*)0x7fff00200ffd = t754;
    *(uint8_t*)0x7fff00200ffc = t755;
    *(uint8_t*)0x7fff00200ffb = t756;
    *(uint8_t*)0x7fff00200ffa = t757;
    *(uint8_t*)0x7fff00200ff9 = t758;
    *(uint8_t*)0x7fff00200ff8 = t759;
    *(uint8_t*)0x7fff00200ff7 = t752;
    *(uint8_t*)0x7fff00200ff6 = t753;
    *(uint8_t*)0x7fff00200ff5 = t754;
    *(uint8_t*)0x7fff00200ff4 = t755;
    *(uint8_t*)0x7fff00200ff3 = t756;
    *(uint8_t*)0x7fff00200ff2 = t757;
    *(uint8_t*)0x7fff00200ff1 = t758;
    *(uint128_t*)0x7fff00200ff0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020100f = t752;
    *(uint8_t*)0x7fff0020100e = t753;
    *(uint8_t*)0x7fff0020100d = t754;
    *(uint8_t*)0x7fff0020100c = t755;
    *(uint8_t*)0x7fff0020100b = t756;
    *(uint8_t*)0x7fff0020100a = t757;
    *(uint8_t*)0x7fff00201009 = t758;
    *(uint8_t*)0x7fff00201008 = t759;
    *(uint8_t*)0x7fff00201007 = t752;
    *(uint8_t*)0x7fff00201006 = t753;
    *(uint8_t*)0x7fff00201005 = t754;
    *(uint8_t*)0x7fff00201004 = t755;
    *(uint8_t*)0x7fff00201003 = t756;
    *(uint8_t*)0x7fff00201002 = t757;
    *(uint8_t*)0x7fff00201001 = t758;
    *(uint128_t*)0x7fff00201000 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020101f = t752;
    *(uint8_t*)0x7fff0020101e = t753;
    *(uint8_t*)0x7fff0020101d = t754;
    *(uint8_t*)0x7fff0020101c = t755;
    *(uint8_t*)0x7fff0020101b = t756;
    *(uint8_t*)0x7fff0020101a = t757;
    *(uint8_t*)0x7fff00201019 = t758;
    *(uint8_t*)0x7fff00201018 = t759;
    *(uint8_t*)0x7fff00201017 = t752;
    *(uint8_t*)0x7fff00201016 = t753;
    *(uint8_t*)0x7fff00201015 = t754;
    *(uint8_t*)0x7fff00201014 = t755;
    *(uint8_t*)0x7fff00201013 = t756;
    *(uint8_t*)0x7fff00201012 = t757;
    *(uint8_t*)0x7fff00201011 = t758;
    *(uint128_t*)0x7fff00201010 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020102f = t752;
    *(uint8_t*)0x7fff0020102e = t753;
    *(uint8_t*)0x7fff0020102d = t754;
    *(uint8_t*)0x7fff0020102c = t755;
    *(uint8_t*)0x7fff0020102b = t756;
    *(uint8_t*)0x7fff0020102a = t757;
    *(uint8_t*)0x7fff00201029 = t758;
    *(uint8_t*)0x7fff00201028 = t759;
    *(uint8_t*)0x7fff00201027 = t752;
    *(uint8_t*)0x7fff00201026 = t753;
    *(uint8_t*)0x7fff00201025 = t754;
    *(uint8_t*)0x7fff00201024 = t755;
    *(uint8_t*)0x7fff00201023 = t756;
    *(uint8_t*)0x7fff00201022 = t757;
    *(uint8_t*)0x7fff00201021 = t758;
    *(uint128_t*)0x7fff00201020 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020103f = t752;
    *(uint8_t*)0x7fff0020103e = t753;
    *(uint8_t*)0x7fff0020103d = t754;
    *(uint8_t*)0x7fff0020103c = t755;
    *(uint8_t*)0x7fff0020103b = t756;
    *(uint8_t*)0x7fff0020103a = t757;
    *(uint8_t*)0x7fff00201039 = t758;
    *(uint8_t*)0x7fff00201038 = t759;
    *(uint8_t*)0x7fff00201037 = t752;
    *(uint8_t*)0x7fff00201036 = t753;
    *(uint8_t*)0x7fff00201035 = t754;
    *(uint8_t*)0x7fff00201034 = t755;
    *(uint8_t*)0x7fff00201033 = t756;
    *(uint8_t*)0x7fff00201032 = t757;
    *(uint8_t*)0x7fff00201031 = t758;
    *(uint128_t*)0x7fff00201030 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020104f = t752;
    *(uint8_t*)0x7fff0020104e = t753;
    *(uint8_t*)0x7fff0020104d = t754;
    *(uint8_t*)0x7fff0020104c = t755;
    *(uint8_t*)0x7fff0020104b = t756;
    *(uint8_t*)0x7fff0020104a = t757;
    *(uint8_t*)0x7fff00201049 = t758;
    *(uint8_t*)0x7fff00201048 = t759;
    *(uint8_t*)0x7fff00201047 = t752;
    *(uint8_t*)0x7fff00201046 = t753;
    *(uint8_t*)0x7fff00201045 = t754;
    *(uint8_t*)0x7fff00201044 = t755;
    *(uint8_t*)0x7fff00201043 = t756;
    *(uint8_t*)0x7fff00201042 = t757;
    *(uint8_t*)0x7fff00201041 = t758;
    *(uint128_t*)0x7fff00201040 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020105f = t752;
    *(uint8_t*)0x7fff0020105e = t753;
    *(uint8_t*)0x7fff0020105d = t754;
    *(uint8_t*)0x7fff0020105c = t755;
    *(uint8_t*)0x7fff0020105b = t756;
    *(uint8_t*)0x7fff0020105a = t757;
    *(uint8_t*)0x7fff00201059 = t758;
    *(uint8_t*)0x7fff00201058 = t759;
    *(uint8_t*)0x7fff00201057 = t752;
    *(uint8_t*)0x7fff00201056 = t753;
    *(uint8_t*)0x7fff00201055 = t754;
    *(uint8_t*)0x7fff00201054 = t755;
    *(uint8_t*)0x7fff00201053 = t756;
    *(uint8_t*)0x7fff00201052 = t757;
    *(uint8_t*)0x7fff00201051 = t758;
    *(uint128_t*)0x7fff00201050 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t296;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020106f = t752;
    *(uint8_t*)0x7fff0020106e = t753;
    *(uint8_t*)0x7fff0020106d = t754;
    *(uint8_t*)0x7fff0020106c = t755;
    *(uint8_t*)0x7fff0020106b = t756;
    *(uint8_t*)0x7fff0020106a = t757;
    *(uint8_t*)0x7fff00201069 = t758;
    *(uint8_t*)0x7fff00201068 = t759;
    *(uint8_t*)0x7fff00201067 = t752;
    *(uint8_t*)0x7fff00201066 = t753;
    *(uint8_t*)0x7fff00201065 = t754;
    *(uint8_t*)0x7fff00201064 = t755;
    *(uint8_t*)0x7fff00201063 = t756;
    *(uint8_t*)0x7fff00201062 = t757;
    *(uint8_t*)0x7fff00201061 = t758;
    *(uint128_t*)0x7fff00201060 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020107f = t752;
    *(uint8_t*)0x7fff0020107e = t753;
    *(uint8_t*)0x7fff0020107d = t754;
    *(uint8_t*)0x7fff0020107c = t755;
    *(uint8_t*)0x7fff0020107b = t756;
    *(uint8_t*)0x7fff0020107a = t757;
    *(uint8_t*)0x7fff00201079 = t758;
    *(uint8_t*)0x7fff00201078 = t759;
    *(uint8_t*)0x7fff00201077 = t752;
    *(uint8_t*)0x7fff00201076 = t753;
    *(uint8_t*)0x7fff00201075 = t754;
    *(uint8_t*)0x7fff00201074 = t755;
    *(uint8_t*)0x7fff00201073 = t756;
    *(uint8_t*)0x7fff00201072 = t757;
    *(uint8_t*)0x7fff00201071 = t758;
    *(uint128_t*)0x7fff00201070 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020108f = t752;
    *(uint8_t*)0x7fff0020108e = t753;
    *(uint8_t*)0x7fff0020108d = t754;
    *(uint8_t*)0x7fff0020108c = t755;
    *(uint8_t*)0x7fff0020108b = t756;
    *(uint8_t*)0x7fff0020108a = t757;
    *(uint8_t*)0x7fff00201089 = t758;
    *(uint8_t*)0x7fff00201088 = t759;
    *(uint8_t*)0x7fff00201087 = t752;
    *(uint8_t*)0x7fff00201086 = t753;
    *(uint8_t*)0x7fff00201085 = t754;
    *(uint8_t*)0x7fff00201084 = t755;
    *(uint8_t*)0x7fff00201083 = t756;
    *(uint8_t*)0x7fff00201082 = t757;
    *(uint8_t*)0x7fff00201081 = t758;
    *(uint128_t*)0x7fff00201080 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020109f = t752;
    *(uint8_t*)0x7fff0020109e = t753;
    *(uint8_t*)0x7fff0020109d = t754;
    *(uint8_t*)0x7fff0020109c = t755;
    *(uint8_t*)0x7fff0020109b = t756;
    *(uint8_t*)0x7fff0020109a = t757;
    *(uint8_t*)0x7fff00201099 = t758;
    *(uint8_t*)0x7fff00201098 = t759;
    *(uint8_t*)0x7fff00201097 = t752;
    *(uint8_t*)0x7fff00201096 = t753;
    *(uint8_t*)0x7fff00201095 = t754;
    *(uint8_t*)0x7fff00201094 = t755;
    *(uint8_t*)0x7fff00201093 = t756;
    *(uint8_t*)0x7fff00201092 = t757;
    *(uint8_t*)0x7fff00201091 = t758;
    *(uint128_t*)0x7fff00201090 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002010af = t752;
    *(uint8_t*)0x7fff002010ae = t753;
    *(uint8_t*)0x7fff002010ad = t754;
    *(uint8_t*)0x7fff002010ac = t755;
    *(uint8_t*)0x7fff002010ab = t756;
    *(uint8_t*)0x7fff002010aa = t757;
    *(uint8_t*)0x7fff002010a9 = t758;
    *(uint8_t*)0x7fff002010a8 = t759;
    *(uint8_t*)0x7fff002010a7 = t752;
    *(uint8_t*)0x7fff002010a6 = t753;
    *(uint8_t*)0x7fff002010a5 = t754;
    *(uint8_t*)0x7fff002010a4 = t755;
    *(uint8_t*)0x7fff002010a3 = t756;
    *(uint8_t*)0x7fff002010a2 = t757;
    *(uint8_t*)0x7fff002010a1 = t758;
    *(uint128_t*)0x7fff002010a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002010bf = t752;
    *(uint8_t*)0x7fff002010be = t753;
    *(uint8_t*)0x7fff002010bd = t754;
    *(uint8_t*)0x7fff002010bc = t755;
    *(uint8_t*)0x7fff002010bb = t756;
    *(uint8_t*)0x7fff002010ba = t757;
    *(uint8_t*)0x7fff002010b9 = t758;
    *(uint8_t*)0x7fff002010b8 = t759;
    *(uint8_t*)0x7fff002010b7 = t752;
    *(uint8_t*)0x7fff002010b6 = t753;
    *(uint8_t*)0x7fff002010b5 = t754;
    *(uint8_t*)0x7fff002010b4 = t755;
    *(uint8_t*)0x7fff002010b3 = t756;
    *(uint8_t*)0x7fff002010b2 = t757;
    *(uint8_t*)0x7fff002010b1 = t758;
    *(uint128_t*)0x7fff002010b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002010cf = t752;
    *(uint8_t*)0x7fff002010ce = t753;
    *(uint8_t*)0x7fff002010cd = t754;
    *(uint8_t*)0x7fff002010cc = t755;
    *(uint8_t*)0x7fff002010cb = t756;
    *(uint8_t*)0x7fff002010ca = t757;
    *(uint8_t*)0x7fff002010c9 = t758;
    *(uint8_t*)0x7fff002010c8 = t759;
    *(uint8_t*)0x7fff002010c7 = t752;
    *(uint8_t*)0x7fff002010c6 = t753;
    *(uint8_t*)0x7fff002010c5 = t754;
    *(uint8_t*)0x7fff002010c4 = t755;
    *(uint8_t*)0x7fff002010c3 = t756;
    *(uint8_t*)0x7fff002010c2 = t757;
    *(uint8_t*)0x7fff002010c1 = t758;
    *(uint128_t*)0x7fff002010c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002010df = t752;
    *(uint8_t*)0x7fff002010de = t753;
    *(uint8_t*)0x7fff002010dd = t754;
    *(uint8_t*)0x7fff002010dc = t755;
    *(uint8_t*)0x7fff002010db = t756;
    *(uint8_t*)0x7fff002010da = t757;
    *(uint8_t*)0x7fff002010d9 = t758;
    *(uint8_t*)0x7fff002010d8 = t759;
    *(uint8_t*)0x7fff002010d7 = t752;
    *(uint8_t*)0x7fff002010d6 = t753;
    *(uint8_t*)0x7fff002010d5 = t754;
    *(uint8_t*)0x7fff002010d4 = t755;
    *(uint8_t*)0x7fff002010d3 = t756;
    *(uint8_t*)0x7fff002010d2 = t757;
    *(uint8_t*)0x7fff002010d1 = t758;
    *(uint128_t*)0x7fff002010d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t298;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002010ef = t752;
    *(uint8_t*)0x7fff002010ee = t753;
    *(uint8_t*)0x7fff002010ed = t754;
    *(uint8_t*)0x7fff002010ec = t755;
    *(uint8_t*)0x7fff002010eb = t756;
    *(uint8_t*)0x7fff002010ea = t757;
    *(uint8_t*)0x7fff002010e9 = t758;
    *(uint8_t*)0x7fff002010e8 = t759;
    *(uint8_t*)0x7fff002010e7 = t752;
    *(uint8_t*)0x7fff002010e6 = t753;
    *(uint8_t*)0x7fff002010e5 = t754;
    *(uint8_t*)0x7fff002010e4 = t755;
    *(uint8_t*)0x7fff002010e3 = t756;
    *(uint8_t*)0x7fff002010e2 = t757;
    *(uint8_t*)0x7fff002010e1 = t758;
    *(uint128_t*)0x7fff002010e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002010ff = t752;
    *(uint8_t*)0x7fff002010fe = t753;
    *(uint8_t*)0x7fff002010fd = t754;
    *(uint8_t*)0x7fff002010fc = t755;
    *(uint8_t*)0x7fff002010fb = t756;
    *(uint8_t*)0x7fff002010fa = t757;
    *(uint8_t*)0x7fff002010f9 = t758;
    *(uint8_t*)0x7fff002010f8 = t759;
    *(uint8_t*)0x7fff002010f7 = t752;
    *(uint8_t*)0x7fff002010f6 = t753;
    *(uint8_t*)0x7fff002010f5 = t754;
    *(uint8_t*)0x7fff002010f4 = t755;
    *(uint8_t*)0x7fff002010f3 = t756;
    *(uint8_t*)0x7fff002010f2 = t757;
    *(uint8_t*)0x7fff002010f1 = t758;
    *(uint128_t*)0x7fff002010f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020110f = t752;
    *(uint8_t*)0x7fff0020110e = t753;
    *(uint8_t*)0x7fff0020110d = t754;
    *(uint8_t*)0x7fff0020110c = t755;
    *(uint8_t*)0x7fff0020110b = t756;
    *(uint8_t*)0x7fff0020110a = t757;
    *(uint8_t*)0x7fff00201109 = t758;
    *(uint8_t*)0x7fff00201108 = t759;
    *(uint8_t*)0x7fff00201107 = t752;
    *(uint8_t*)0x7fff00201106 = t753;
    *(uint8_t*)0x7fff00201105 = t754;
    *(uint8_t*)0x7fff00201104 = t755;
    *(uint8_t*)0x7fff00201103 = t756;
    *(uint8_t*)0x7fff00201102 = t757;
    *(uint8_t*)0x7fff00201101 = t758;
    *(uint128_t*)0x7fff00201100 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020111f = t752;
    *(uint8_t*)0x7fff0020111e = t753;
    *(uint8_t*)0x7fff0020111d = t754;
    *(uint8_t*)0x7fff0020111c = t755;
    *(uint8_t*)0x7fff0020111b = t756;
    *(uint8_t*)0x7fff0020111a = t757;
    *(uint8_t*)0x7fff00201119 = t758;
    *(uint8_t*)0x7fff00201118 = t759;
    *(uint8_t*)0x7fff00201117 = t752;
    *(uint8_t*)0x7fff00201116 = t753;
    *(uint8_t*)0x7fff00201115 = t754;
    *(uint8_t*)0x7fff00201114 = t755;
    *(uint8_t*)0x7fff00201113 = t756;
    *(uint8_t*)0x7fff00201112 = t757;
    *(uint8_t*)0x7fff00201111 = t758;
    *(uint128_t*)0x7fff00201110 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020112f = t752;
    *(uint8_t*)0x7fff0020112e = t753;
    *(uint8_t*)0x7fff0020112d = t754;
    *(uint8_t*)0x7fff0020112c = t755;
    *(uint8_t*)0x7fff0020112b = t756;
    *(uint8_t*)0x7fff0020112a = t757;
    *(uint8_t*)0x7fff00201129 = t758;
    *(uint8_t*)0x7fff00201128 = t759;
    *(uint8_t*)0x7fff00201127 = t752;
    *(uint8_t*)0x7fff00201126 = t753;
    *(uint8_t*)0x7fff00201125 = t754;
    *(uint8_t*)0x7fff00201124 = t755;
    *(uint8_t*)0x7fff00201123 = t756;
    *(uint8_t*)0x7fff00201122 = t757;
    *(uint8_t*)0x7fff00201121 = t758;
    *(uint128_t*)0x7fff00201120 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020113f = t752;
    *(uint8_t*)0x7fff0020113e = t753;
    *(uint8_t*)0x7fff0020113d = t754;
    *(uint8_t*)0x7fff0020113c = t755;
    *(uint8_t*)0x7fff0020113b = t756;
    *(uint8_t*)0x7fff0020113a = t757;
    *(uint8_t*)0x7fff00201139 = t758;
    *(uint8_t*)0x7fff00201138 = t759;
    *(uint8_t*)0x7fff00201137 = t752;
    *(uint8_t*)0x7fff00201136 = t753;
    *(uint8_t*)0x7fff00201135 = t754;
    *(uint8_t*)0x7fff00201134 = t755;
    *(uint8_t*)0x7fff00201133 = t756;
    *(uint8_t*)0x7fff00201132 = t757;
    *(uint8_t*)0x7fff00201131 = t758;
    *(uint128_t*)0x7fff00201130 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020114f = t752;
    *(uint8_t*)0x7fff0020114e = t753;
    *(uint8_t*)0x7fff0020114d = t754;
    *(uint8_t*)0x7fff0020114c = t755;
    *(uint8_t*)0x7fff0020114b = t756;
    *(uint8_t*)0x7fff0020114a = t757;
    *(uint8_t*)0x7fff00201149 = t758;
    *(uint8_t*)0x7fff00201148 = t759;
    *(uint8_t*)0x7fff00201147 = t752;
    *(uint8_t*)0x7fff00201146 = t753;
    *(uint8_t*)0x7fff00201145 = t754;
    *(uint8_t*)0x7fff00201144 = t755;
    *(uint8_t*)0x7fff00201143 = t756;
    *(uint8_t*)0x7fff00201142 = t757;
    *(uint8_t*)0x7fff00201141 = t758;
    *(uint128_t*)0x7fff00201140 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020115f = t752;
    *(uint8_t*)0x7fff0020115e = t753;
    *(uint8_t*)0x7fff0020115d = t754;
    *(uint8_t*)0x7fff0020115c = t755;
    *(uint8_t*)0x7fff0020115b = t756;
    *(uint8_t*)0x7fff0020115a = t757;
    *(uint8_t*)0x7fff00201159 = t758;
    *(uint8_t*)0x7fff00201158 = t759;
    *(uint8_t*)0x7fff00201157 = t752;
    *(uint8_t*)0x7fff00201156 = t753;
    *(uint8_t*)0x7fff00201155 = t754;
    *(uint8_t*)0x7fff00201154 = t755;
    *(uint8_t*)0x7fff00201153 = t756;
    *(uint8_t*)0x7fff00201152 = t757;
    *(uint8_t*)0x7fff00201151 = t758;
    *(uint128_t*)0x7fff00201150 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t300;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020116f = t752;
    *(uint8_t*)0x7fff0020116e = t753;
    *(uint8_t*)0x7fff0020116d = t754;
    *(uint8_t*)0x7fff0020116c = t755;
    *(uint8_t*)0x7fff0020116b = t756;
    *(uint8_t*)0x7fff0020116a = t757;
    *(uint8_t*)0x7fff00201169 = t758;
    *(uint8_t*)0x7fff00201168 = t759;
    *(uint8_t*)0x7fff00201167 = t752;
    *(uint8_t*)0x7fff00201166 = t753;
    *(uint8_t*)0x7fff00201165 = t754;
    *(uint8_t*)0x7fff00201164 = t755;
    *(uint8_t*)0x7fff00201163 = t756;
    *(uint8_t*)0x7fff00201162 = t757;
    *(uint8_t*)0x7fff00201161 = t758;
    *(uint128_t*)0x7fff00201160 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020117f = t752;
    *(uint8_t*)0x7fff0020117e = t753;
    *(uint8_t*)0x7fff0020117d = t754;
    *(uint8_t*)0x7fff0020117c = t755;
    *(uint8_t*)0x7fff0020117b = t756;
    *(uint8_t*)0x7fff0020117a = t757;
    *(uint8_t*)0x7fff00201179 = t758;
    *(uint8_t*)0x7fff00201178 = t759;
    *(uint8_t*)0x7fff00201177 = t752;
    *(uint8_t*)0x7fff00201176 = t753;
    *(uint8_t*)0x7fff00201175 = t754;
    *(uint8_t*)0x7fff00201174 = t755;
    *(uint8_t*)0x7fff00201173 = t756;
    *(uint8_t*)0x7fff00201172 = t757;
    *(uint8_t*)0x7fff00201171 = t758;
    *(uint128_t*)0x7fff00201170 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020118f = t752;
    *(uint8_t*)0x7fff0020118e = t753;
    *(uint8_t*)0x7fff0020118d = t754;
    *(uint8_t*)0x7fff0020118c = t755;
    *(uint8_t*)0x7fff0020118b = t756;
    *(uint8_t*)0x7fff0020118a = t757;
    *(uint8_t*)0x7fff00201189 = t758;
    *(uint8_t*)0x7fff00201188 = t759;
    *(uint8_t*)0x7fff00201187 = t752;
    *(uint8_t*)0x7fff00201186 = t753;
    *(uint8_t*)0x7fff00201185 = t754;
    *(uint8_t*)0x7fff00201184 = t755;
    *(uint8_t*)0x7fff00201183 = t756;
    *(uint8_t*)0x7fff00201182 = t757;
    *(uint8_t*)0x7fff00201181 = t758;
    *(uint128_t*)0x7fff00201180 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020119f = t752;
    *(uint8_t*)0x7fff0020119e = t753;
    *(uint8_t*)0x7fff0020119d = t754;
    *(uint8_t*)0x7fff0020119c = t755;
    *(uint8_t*)0x7fff0020119b = t756;
    *(uint8_t*)0x7fff0020119a = t757;
    *(uint8_t*)0x7fff00201199 = t758;
    *(uint8_t*)0x7fff00201198 = t759;
    *(uint8_t*)0x7fff00201197 = t752;
    *(uint8_t*)0x7fff00201196 = t753;
    *(uint8_t*)0x7fff00201195 = t754;
    *(uint8_t*)0x7fff00201194 = t755;
    *(uint8_t*)0x7fff00201193 = t756;
    *(uint8_t*)0x7fff00201192 = t757;
    *(uint8_t*)0x7fff00201191 = t758;
    *(uint128_t*)0x7fff00201190 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002011af = t752;
    *(uint8_t*)0x7fff002011ae = t753;
    *(uint8_t*)0x7fff002011ad = t754;
    *(uint8_t*)0x7fff002011ac = t755;
    *(uint8_t*)0x7fff002011ab = t756;
    *(uint8_t*)0x7fff002011aa = t757;
    *(uint8_t*)0x7fff002011a9 = t758;
    *(uint8_t*)0x7fff002011a8 = t759;
    *(uint8_t*)0x7fff002011a7 = t752;
    *(uint8_t*)0x7fff002011a6 = t753;
    *(uint8_t*)0x7fff002011a5 = t754;
    *(uint8_t*)0x7fff002011a4 = t755;
    *(uint8_t*)0x7fff002011a3 = t756;
    *(uint8_t*)0x7fff002011a2 = t757;
    *(uint8_t*)0x7fff002011a1 = t758;
    *(uint128_t*)0x7fff002011a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002011bf = t752;
    *(uint8_t*)0x7fff002011be = t753;
    *(uint8_t*)0x7fff002011bd = t754;
    *(uint8_t*)0x7fff002011bc = t755;
    *(uint8_t*)0x7fff002011bb = t756;
    *(uint8_t*)0x7fff002011ba = t757;
    *(uint8_t*)0x7fff002011b9 = t758;
    *(uint8_t*)0x7fff002011b8 = t759;
    *(uint8_t*)0x7fff002011b7 = t752;
    *(uint8_t*)0x7fff002011b6 = t753;
    *(uint8_t*)0x7fff002011b5 = t754;
    *(uint8_t*)0x7fff002011b4 = t755;
    *(uint8_t*)0x7fff002011b3 = t756;
    *(uint8_t*)0x7fff002011b2 = t757;
    *(uint8_t*)0x7fff002011b1 = t758;
    *(uint128_t*)0x7fff002011b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002011cf = t752;
    *(uint8_t*)0x7fff002011ce = t753;
    *(uint8_t*)0x7fff002011cd = t754;
    *(uint8_t*)0x7fff002011cc = t755;
    *(uint8_t*)0x7fff002011cb = t756;
    *(uint8_t*)0x7fff002011ca = t757;
    *(uint8_t*)0x7fff002011c9 = t758;
    *(uint8_t*)0x7fff002011c8 = t759;
    *(uint8_t*)0x7fff002011c7 = t752;
    *(uint8_t*)0x7fff002011c6 = t753;
    *(uint8_t*)0x7fff002011c5 = t754;
    *(uint8_t*)0x7fff002011c4 = t755;
    *(uint8_t*)0x7fff002011c3 = t756;
    *(uint8_t*)0x7fff002011c2 = t757;
    *(uint8_t*)0x7fff002011c1 = t758;
    *(uint128_t*)0x7fff002011c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002011df = t752;
    *(uint8_t*)0x7fff002011de = t753;
    *(uint8_t*)0x7fff002011dd = t754;
    *(uint8_t*)0x7fff002011dc = t755;
    *(uint8_t*)0x7fff002011db = t756;
    *(uint8_t*)0x7fff002011da = t757;
    *(uint8_t*)0x7fff002011d9 = t758;
    *(uint8_t*)0x7fff002011d8 = t759;
    *(uint8_t*)0x7fff002011d7 = t752;
    *(uint8_t*)0x7fff002011d6 = t753;
    *(uint8_t*)0x7fff002011d5 = t754;
    *(uint8_t*)0x7fff002011d4 = t755;
    *(uint8_t*)0x7fff002011d3 = t756;
    *(uint8_t*)0x7fff002011d2 = t757;
    *(uint8_t*)0x7fff002011d1 = t758;
    *(uint128_t*)0x7fff002011d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t302;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002011ef = t752;
    *(uint8_t*)0x7fff002011ee = t753;
    *(uint8_t*)0x7fff002011ed = t754;
    *(uint8_t*)0x7fff002011ec = t755;
    *(uint8_t*)0x7fff002011eb = t756;
    *(uint8_t*)0x7fff002011ea = t757;
    *(uint8_t*)0x7fff002011e9 = t758;
    *(uint8_t*)0x7fff002011e8 = t759;
    *(uint8_t*)0x7fff002011e7 = t752;
    *(uint8_t*)0x7fff002011e6 = t753;
    *(uint8_t*)0x7fff002011e5 = t754;
    *(uint8_t*)0x7fff002011e4 = t755;
    *(uint8_t*)0x7fff002011e3 = t756;
    *(uint8_t*)0x7fff002011e2 = t757;
    *(uint8_t*)0x7fff002011e1 = t758;
    *(uint128_t*)0x7fff002011e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002011ff = t752;
    *(uint8_t*)0x7fff002011fe = t753;
    *(uint8_t*)0x7fff002011fd = t754;
    *(uint8_t*)0x7fff002011fc = t755;
    *(uint8_t*)0x7fff002011fb = t756;
    *(uint8_t*)0x7fff002011fa = t757;
    *(uint8_t*)0x7fff002011f9 = t758;
    *(uint8_t*)0x7fff002011f8 = t759;
    *(uint8_t*)0x7fff002011f7 = t752;
    *(uint8_t*)0x7fff002011f6 = t753;
    *(uint8_t*)0x7fff002011f5 = t754;
    *(uint8_t*)0x7fff002011f4 = t755;
    *(uint8_t*)0x7fff002011f3 = t756;
    *(uint8_t*)0x7fff002011f2 = t757;
    *(uint8_t*)0x7fff002011f1 = t758;
    *(uint128_t*)0x7fff002011f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020120f = t752;
    *(uint8_t*)0x7fff0020120e = t753;
    *(uint8_t*)0x7fff0020120d = t754;
    *(uint8_t*)0x7fff0020120c = t755;
    *(uint8_t*)0x7fff0020120b = t756;
    *(uint8_t*)0x7fff0020120a = t757;
    *(uint8_t*)0x7fff00201209 = t758;
    *(uint8_t*)0x7fff00201208 = t759;
    *(uint8_t*)0x7fff00201207 = t752;
    *(uint8_t*)0x7fff00201206 = t753;
    *(uint8_t*)0x7fff00201205 = t754;
    *(uint8_t*)0x7fff00201204 = t755;
    *(uint8_t*)0x7fff00201203 = t756;
    *(uint8_t*)0x7fff00201202 = t757;
    *(uint8_t*)0x7fff00201201 = t758;
    *(uint128_t*)0x7fff00201200 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020121f = t752;
    *(uint8_t*)0x7fff0020121e = t753;
    *(uint8_t*)0x7fff0020121d = t754;
    *(uint8_t*)0x7fff0020121c = t755;
    *(uint8_t*)0x7fff0020121b = t756;
    *(uint8_t*)0x7fff0020121a = t757;
    *(uint8_t*)0x7fff00201219 = t758;
    *(uint8_t*)0x7fff00201218 = t759;
    *(uint8_t*)0x7fff00201217 = t752;
    *(uint8_t*)0x7fff00201216 = t753;
    *(uint8_t*)0x7fff00201215 = t754;
    *(uint8_t*)0x7fff00201214 = t755;
    *(uint8_t*)0x7fff00201213 = t756;
    *(uint8_t*)0x7fff00201212 = t757;
    *(uint8_t*)0x7fff00201211 = t758;
    *(uint128_t*)0x7fff00201210 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020122f = t752;
    *(uint8_t*)0x7fff0020122e = t753;
    *(uint8_t*)0x7fff0020122d = t754;
    *(uint8_t*)0x7fff0020122c = t755;
    *(uint8_t*)0x7fff0020122b = t756;
    *(uint8_t*)0x7fff0020122a = t757;
    *(uint8_t*)0x7fff00201229 = t758;
    *(uint8_t*)0x7fff00201228 = t759;
    *(uint8_t*)0x7fff00201227 = t752;
    *(uint8_t*)0x7fff00201226 = t753;
    *(uint8_t*)0x7fff00201225 = t754;
    *(uint8_t*)0x7fff00201224 = t755;
    *(uint8_t*)0x7fff00201223 = t756;
    *(uint8_t*)0x7fff00201222 = t757;
    *(uint8_t*)0x7fff00201221 = t758;
    *(uint128_t*)0x7fff00201220 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020123f = t752;
    *(uint8_t*)0x7fff0020123e = t753;
    *(uint8_t*)0x7fff0020123d = t754;
    *(uint8_t*)0x7fff0020123c = t755;
    *(uint8_t*)0x7fff0020123b = t756;
    *(uint8_t*)0x7fff0020123a = t757;
    *(uint8_t*)0x7fff00201239 = t758;
    *(uint8_t*)0x7fff00201238 = t759;
    *(uint8_t*)0x7fff00201237 = t752;
    *(uint8_t*)0x7fff00201236 = t753;
    *(uint8_t*)0x7fff00201235 = t754;
    *(uint8_t*)0x7fff00201234 = t755;
    *(uint8_t*)0x7fff00201233 = t756;
    *(uint8_t*)0x7fff00201232 = t757;
    *(uint8_t*)0x7fff00201231 = t758;
    *(uint128_t*)0x7fff00201230 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020124f = t752;
    *(uint8_t*)0x7fff0020124e = t753;
    *(uint8_t*)0x7fff0020124d = t754;
    *(uint8_t*)0x7fff0020124c = t755;
    *(uint8_t*)0x7fff0020124b = t756;
    *(uint8_t*)0x7fff0020124a = t757;
    *(uint8_t*)0x7fff00201249 = t758;
    *(uint8_t*)0x7fff00201248 = t759;
    *(uint8_t*)0x7fff00201247 = t752;
    *(uint8_t*)0x7fff00201246 = t753;
    *(uint8_t*)0x7fff00201245 = t754;
    *(uint8_t*)0x7fff00201244 = t755;
    *(uint8_t*)0x7fff00201243 = t756;
    *(uint8_t*)0x7fff00201242 = t757;
    *(uint8_t*)0x7fff00201241 = t758;
    *(uint128_t*)0x7fff00201240 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020125f = t752;
    *(uint8_t*)0x7fff0020125e = t753;
    *(uint8_t*)0x7fff0020125d = t754;
    *(uint8_t*)0x7fff0020125c = t755;
    *(uint8_t*)0x7fff0020125b = t756;
    *(uint8_t*)0x7fff0020125a = t757;
    *(uint8_t*)0x7fff00201259 = t758;
    *(uint8_t*)0x7fff00201258 = t759;
    *(uint8_t*)0x7fff00201257 = t752;
    *(uint8_t*)0x7fff00201256 = t753;
    *(uint8_t*)0x7fff00201255 = t754;
    *(uint8_t*)0x7fff00201254 = t755;
    *(uint8_t*)0x7fff00201253 = t756;
    *(uint8_t*)0x7fff00201252 = t757;
    *(uint8_t*)0x7fff00201251 = t758;
    *(uint128_t*)0x7fff00201250 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t304;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020126f = t752;
    *(uint8_t*)0x7fff0020126e = t753;
    *(uint8_t*)0x7fff0020126d = t754;
    *(uint8_t*)0x7fff0020126c = t755;
    *(uint8_t*)0x7fff0020126b = t756;
    *(uint8_t*)0x7fff0020126a = t757;
    *(uint8_t*)0x7fff00201269 = t758;
    *(uint8_t*)0x7fff00201268 = t759;
    *(uint8_t*)0x7fff00201267 = t752;
    *(uint8_t*)0x7fff00201266 = t753;
    *(uint8_t*)0x7fff00201265 = t754;
    *(uint8_t*)0x7fff00201264 = t755;
    *(uint8_t*)0x7fff00201263 = t756;
    *(uint8_t*)0x7fff00201262 = t757;
    *(uint8_t*)0x7fff00201261 = t758;
    *(uint128_t*)0x7fff00201260 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020127f = t752;
    *(uint8_t*)0x7fff0020127e = t753;
    *(uint8_t*)0x7fff0020127d = t754;
    *(uint8_t*)0x7fff0020127c = t755;
    *(uint8_t*)0x7fff0020127b = t756;
    *(uint8_t*)0x7fff0020127a = t757;
    *(uint8_t*)0x7fff00201279 = t758;
    *(uint8_t*)0x7fff00201278 = t759;
    *(uint8_t*)0x7fff00201277 = t752;
    *(uint8_t*)0x7fff00201276 = t753;
    *(uint8_t*)0x7fff00201275 = t754;
    *(uint8_t*)0x7fff00201274 = t755;
    *(uint8_t*)0x7fff00201273 = t756;
    *(uint8_t*)0x7fff00201272 = t757;
    *(uint8_t*)0x7fff00201271 = t758;
    *(uint128_t*)0x7fff00201270 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020128f = t752;
    *(uint8_t*)0x7fff0020128e = t753;
    *(uint8_t*)0x7fff0020128d = t754;
    *(uint8_t*)0x7fff0020128c = t755;
    *(uint8_t*)0x7fff0020128b = t756;
    *(uint8_t*)0x7fff0020128a = t757;
    *(uint8_t*)0x7fff00201289 = t758;
    *(uint8_t*)0x7fff00201288 = t759;
    *(uint8_t*)0x7fff00201287 = t752;
    *(uint8_t*)0x7fff00201286 = t753;
    *(uint8_t*)0x7fff00201285 = t754;
    *(uint8_t*)0x7fff00201284 = t755;
    *(uint8_t*)0x7fff00201283 = t756;
    *(uint8_t*)0x7fff00201282 = t757;
    *(uint8_t*)0x7fff00201281 = t758;
    *(uint128_t*)0x7fff00201280 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020129f = t752;
    *(uint8_t*)0x7fff0020129e = t753;
    *(uint8_t*)0x7fff0020129d = t754;
    *(uint8_t*)0x7fff0020129c = t755;
    *(uint8_t*)0x7fff0020129b = t756;
    *(uint8_t*)0x7fff0020129a = t757;
    *(uint8_t*)0x7fff00201299 = t758;
    *(uint8_t*)0x7fff00201298 = t759;
    *(uint8_t*)0x7fff00201297 = t752;
    *(uint8_t*)0x7fff00201296 = t753;
    *(uint8_t*)0x7fff00201295 = t754;
    *(uint8_t*)0x7fff00201294 = t755;
    *(uint8_t*)0x7fff00201293 = t756;
    *(uint8_t*)0x7fff00201292 = t757;
    *(uint8_t*)0x7fff00201291 = t758;
    *(uint128_t*)0x7fff00201290 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002012af = t752;
    *(uint8_t*)0x7fff002012ae = t753;
    *(uint8_t*)0x7fff002012ad = t754;
    *(uint8_t*)0x7fff002012ac = t755;
    *(uint8_t*)0x7fff002012ab = t756;
    *(uint8_t*)0x7fff002012aa = t757;
    *(uint8_t*)0x7fff002012a9 = t758;
    *(uint8_t*)0x7fff002012a8 = t759;
    *(uint8_t*)0x7fff002012a7 = t752;
    *(uint8_t*)0x7fff002012a6 = t753;
    *(uint8_t*)0x7fff002012a5 = t754;
    *(uint8_t*)0x7fff002012a4 = t755;
    *(uint8_t*)0x7fff002012a3 = t756;
    *(uint8_t*)0x7fff002012a2 = t757;
    *(uint8_t*)0x7fff002012a1 = t758;
    *(uint128_t*)0x7fff002012a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002012bf = t752;
    *(uint8_t*)0x7fff002012be = t753;
    *(uint8_t*)0x7fff002012bd = t754;
    *(uint8_t*)0x7fff002012bc = t755;
    *(uint8_t*)0x7fff002012bb = t756;
    *(uint8_t*)0x7fff002012ba = t757;
    *(uint8_t*)0x7fff002012b9 = t758;
    *(uint8_t*)0x7fff002012b8 = t759;
    *(uint8_t*)0x7fff002012b7 = t752;
    *(uint8_t*)0x7fff002012b6 = t753;
    *(uint8_t*)0x7fff002012b5 = t754;
    *(uint8_t*)0x7fff002012b4 = t755;
    *(uint8_t*)0x7fff002012b3 = t756;
    *(uint8_t*)0x7fff002012b2 = t757;
    *(uint8_t*)0x7fff002012b1 = t758;
    *(uint128_t*)0x7fff002012b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002012cf = t752;
    *(uint8_t*)0x7fff002012ce = t753;
    *(uint8_t*)0x7fff002012cd = t754;
    *(uint8_t*)0x7fff002012cc = t755;
    *(uint8_t*)0x7fff002012cb = t756;
    *(uint8_t*)0x7fff002012ca = t757;
    *(uint8_t*)0x7fff002012c9 = t758;
    *(uint8_t*)0x7fff002012c8 = t759;
    *(uint8_t*)0x7fff002012c7 = t752;
    *(uint8_t*)0x7fff002012c6 = t753;
    *(uint8_t*)0x7fff002012c5 = t754;
    *(uint8_t*)0x7fff002012c4 = t755;
    *(uint8_t*)0x7fff002012c3 = t756;
    *(uint8_t*)0x7fff002012c2 = t757;
    *(uint8_t*)0x7fff002012c1 = t758;
    *(uint128_t*)0x7fff002012c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002012df = t752;
    *(uint8_t*)0x7fff002012de = t753;
    *(uint8_t*)0x7fff002012dd = t754;
    *(uint8_t*)0x7fff002012dc = t755;
    *(uint8_t*)0x7fff002012db = t756;
    *(uint8_t*)0x7fff002012da = t757;
    *(uint8_t*)0x7fff002012d9 = t758;
    *(uint8_t*)0x7fff002012d8 = t759;
    *(uint8_t*)0x7fff002012d7 = t752;
    *(uint8_t*)0x7fff002012d6 = t753;
    *(uint8_t*)0x7fff002012d5 = t754;
    *(uint8_t*)0x7fff002012d4 = t755;
    *(uint8_t*)0x7fff002012d3 = t756;
    *(uint8_t*)0x7fff002012d2 = t757;
    *(uint8_t*)0x7fff002012d1 = t758;
    *(uint128_t*)0x7fff002012d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t306;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002012ef = t752;
    *(uint8_t*)0x7fff002012ee = t753;
    *(uint8_t*)0x7fff002012ed = t754;
    *(uint8_t*)0x7fff002012ec = t755;
    *(uint8_t*)0x7fff002012eb = t756;
    *(uint8_t*)0x7fff002012ea = t757;
    *(uint8_t*)0x7fff002012e9 = t758;
    *(uint8_t*)0x7fff002012e8 = t759;
    *(uint8_t*)0x7fff002012e7 = t752;
    *(uint8_t*)0x7fff002012e6 = t753;
    *(uint8_t*)0x7fff002012e5 = t754;
    *(uint8_t*)0x7fff002012e4 = t755;
    *(uint8_t*)0x7fff002012e3 = t756;
    *(uint8_t*)0x7fff002012e2 = t757;
    *(uint8_t*)0x7fff002012e1 = t758;
    *(uint128_t*)0x7fff002012e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002012ff = t752;
    *(uint8_t*)0x7fff002012fe = t753;
    *(uint8_t*)0x7fff002012fd = t754;
    *(uint8_t*)0x7fff002012fc = t755;
    *(uint8_t*)0x7fff002012fb = t756;
    *(uint8_t*)0x7fff002012fa = t757;
    *(uint8_t*)0x7fff002012f9 = t758;
    *(uint8_t*)0x7fff002012f8 = t759;
    *(uint8_t*)0x7fff002012f7 = t752;
    *(uint8_t*)0x7fff002012f6 = t753;
    *(uint8_t*)0x7fff002012f5 = t754;
    *(uint8_t*)0x7fff002012f4 = t755;
    *(uint8_t*)0x7fff002012f3 = t756;
    *(uint8_t*)0x7fff002012f2 = t757;
    *(uint8_t*)0x7fff002012f1 = t758;
    *(uint128_t*)0x7fff002012f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020130f = t752;
    *(uint8_t*)0x7fff0020130e = t753;
    *(uint8_t*)0x7fff0020130d = t754;
    *(uint8_t*)0x7fff0020130c = t755;
    *(uint8_t*)0x7fff0020130b = t756;
    *(uint8_t*)0x7fff0020130a = t757;
    *(uint8_t*)0x7fff00201309 = t758;
    *(uint8_t*)0x7fff00201308 = t759;
    *(uint8_t*)0x7fff00201307 = t752;
    *(uint8_t*)0x7fff00201306 = t753;
    *(uint8_t*)0x7fff00201305 = t754;
    *(uint8_t*)0x7fff00201304 = t755;
    *(uint8_t*)0x7fff00201303 = t756;
    *(uint8_t*)0x7fff00201302 = t757;
    *(uint8_t*)0x7fff00201301 = t758;
    *(uint128_t*)0x7fff00201300 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020131f = t752;
    *(uint8_t*)0x7fff0020131e = t753;
    *(uint8_t*)0x7fff0020131d = t754;
    *(uint8_t*)0x7fff0020131c = t755;
    *(uint8_t*)0x7fff0020131b = t756;
    *(uint8_t*)0x7fff0020131a = t757;
    *(uint8_t*)0x7fff00201319 = t758;
    *(uint8_t*)0x7fff00201318 = t759;
    *(uint8_t*)0x7fff00201317 = t752;
    *(uint8_t*)0x7fff00201316 = t753;
    *(uint8_t*)0x7fff00201315 = t754;
    *(uint8_t*)0x7fff00201314 = t755;
    *(uint8_t*)0x7fff00201313 = t756;
    *(uint8_t*)0x7fff00201312 = t757;
    *(uint8_t*)0x7fff00201311 = t758;
    *(uint128_t*)0x7fff00201310 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020132f = t752;
    *(uint8_t*)0x7fff0020132e = t753;
    *(uint8_t*)0x7fff0020132d = t754;
    *(uint8_t*)0x7fff0020132c = t755;
    *(uint8_t*)0x7fff0020132b = t756;
    *(uint8_t*)0x7fff0020132a = t757;
    *(uint8_t*)0x7fff00201329 = t758;
    *(uint8_t*)0x7fff00201328 = t759;
    *(uint8_t*)0x7fff00201327 = t752;
    *(uint8_t*)0x7fff00201326 = t753;
    *(uint8_t*)0x7fff00201325 = t754;
    *(uint8_t*)0x7fff00201324 = t755;
    *(uint8_t*)0x7fff00201323 = t756;
    *(uint8_t*)0x7fff00201322 = t757;
    *(uint8_t*)0x7fff00201321 = t758;
    *(uint128_t*)0x7fff00201320 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020133f = t752;
    *(uint8_t*)0x7fff0020133e = t753;
    *(uint8_t*)0x7fff0020133d = t754;
    *(uint8_t*)0x7fff0020133c = t755;
    *(uint8_t*)0x7fff0020133b = t756;
    *(uint8_t*)0x7fff0020133a = t757;
    *(uint8_t*)0x7fff00201339 = t758;
    *(uint8_t*)0x7fff00201338 = t759;
    *(uint8_t*)0x7fff00201337 = t752;
    *(uint8_t*)0x7fff00201336 = t753;
    *(uint8_t*)0x7fff00201335 = t754;
    *(uint8_t*)0x7fff00201334 = t755;
    *(uint8_t*)0x7fff00201333 = t756;
    *(uint8_t*)0x7fff00201332 = t757;
    *(uint8_t*)0x7fff00201331 = t758;
    *(uint128_t*)0x7fff00201330 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020134f = t752;
    *(uint8_t*)0x7fff0020134e = t753;
    *(uint8_t*)0x7fff0020134d = t754;
    *(uint8_t*)0x7fff0020134c = t755;
    *(uint8_t*)0x7fff0020134b = t756;
    *(uint8_t*)0x7fff0020134a = t757;
    *(uint8_t*)0x7fff00201349 = t758;
    *(uint8_t*)0x7fff00201348 = t759;
    *(uint8_t*)0x7fff00201347 = t752;
    *(uint8_t*)0x7fff00201346 = t753;
    *(uint8_t*)0x7fff00201345 = t754;
    *(uint8_t*)0x7fff00201344 = t755;
    *(uint8_t*)0x7fff00201343 = t756;
    *(uint8_t*)0x7fff00201342 = t757;
    *(uint8_t*)0x7fff00201341 = t758;
    *(uint128_t*)0x7fff00201340 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020135f = t752;
    *(uint8_t*)0x7fff0020135e = t753;
    *(uint8_t*)0x7fff0020135d = t754;
    *(uint8_t*)0x7fff0020135c = t755;
    *(uint8_t*)0x7fff0020135b = t756;
    *(uint8_t*)0x7fff0020135a = t757;
    *(uint8_t*)0x7fff00201359 = t758;
    *(uint8_t*)0x7fff00201358 = t759;
    *(uint8_t*)0x7fff00201357 = t752;
    *(uint8_t*)0x7fff00201356 = t753;
    *(uint8_t*)0x7fff00201355 = t754;
    *(uint8_t*)0x7fff00201354 = t755;
    *(uint8_t*)0x7fff00201353 = t756;
    *(uint8_t*)0x7fff00201352 = t757;
    *(uint8_t*)0x7fff00201351 = t758;
    *(uint128_t*)0x7fff00201350 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t308;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020136f = t752;
    *(uint8_t*)0x7fff0020136e = t753;
    *(uint8_t*)0x7fff0020136d = t754;
    *(uint8_t*)0x7fff0020136c = t755;
    *(uint8_t*)0x7fff0020136b = t756;
    *(uint8_t*)0x7fff0020136a = t757;
    *(uint8_t*)0x7fff00201369 = t758;
    *(uint8_t*)0x7fff00201368 = t759;
    *(uint8_t*)0x7fff00201367 = t752;
    *(uint8_t*)0x7fff00201366 = t753;
    *(uint8_t*)0x7fff00201365 = t754;
    *(uint8_t*)0x7fff00201364 = t755;
    *(uint8_t*)0x7fff00201363 = t756;
    *(uint8_t*)0x7fff00201362 = t757;
    *(uint8_t*)0x7fff00201361 = t758;
    *(uint128_t*)0x7fff00201360 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020137f = t752;
    *(uint8_t*)0x7fff0020137e = t753;
    *(uint8_t*)0x7fff0020137d = t754;
    *(uint8_t*)0x7fff0020137c = t755;
    *(uint8_t*)0x7fff0020137b = t756;
    *(uint8_t*)0x7fff0020137a = t757;
    *(uint8_t*)0x7fff00201379 = t758;
    *(uint8_t*)0x7fff00201378 = t759;
    *(uint8_t*)0x7fff00201377 = t752;
    *(uint8_t*)0x7fff00201376 = t753;
    *(uint8_t*)0x7fff00201375 = t754;
    *(uint8_t*)0x7fff00201374 = t755;
    *(uint8_t*)0x7fff00201373 = t756;
    *(uint8_t*)0x7fff00201372 = t757;
    *(uint8_t*)0x7fff00201371 = t758;
    *(uint128_t*)0x7fff00201370 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020138f = t752;
    *(uint8_t*)0x7fff0020138e = t753;
    *(uint8_t*)0x7fff0020138d = t754;
    *(uint8_t*)0x7fff0020138c = t755;
    *(uint8_t*)0x7fff0020138b = t756;
    *(uint8_t*)0x7fff0020138a = t757;
    *(uint8_t*)0x7fff00201389 = t758;
    *(uint8_t*)0x7fff00201388 = t759;
    *(uint8_t*)0x7fff00201387 = t752;
    *(uint8_t*)0x7fff00201386 = t753;
    *(uint8_t*)0x7fff00201385 = t754;
    *(uint8_t*)0x7fff00201384 = t755;
    *(uint8_t*)0x7fff00201383 = t756;
    *(uint8_t*)0x7fff00201382 = t757;
    *(uint8_t*)0x7fff00201381 = t758;
    *(uint128_t*)0x7fff00201380 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020139f = t752;
    *(uint8_t*)0x7fff0020139e = t753;
    *(uint8_t*)0x7fff0020139d = t754;
    *(uint8_t*)0x7fff0020139c = t755;
    *(uint8_t*)0x7fff0020139b = t756;
    *(uint8_t*)0x7fff0020139a = t757;
    *(uint8_t*)0x7fff00201399 = t758;
    *(uint8_t*)0x7fff00201398 = t759;
    *(uint8_t*)0x7fff00201397 = t752;
    *(uint8_t*)0x7fff00201396 = t753;
    *(uint8_t*)0x7fff00201395 = t754;
    *(uint8_t*)0x7fff00201394 = t755;
    *(uint8_t*)0x7fff00201393 = t756;
    *(uint8_t*)0x7fff00201392 = t757;
    *(uint8_t*)0x7fff00201391 = t758;
    *(uint128_t*)0x7fff00201390 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002013af = t752;
    *(uint8_t*)0x7fff002013ae = t753;
    *(uint8_t*)0x7fff002013ad = t754;
    *(uint8_t*)0x7fff002013ac = t755;
    *(uint8_t*)0x7fff002013ab = t756;
    *(uint8_t*)0x7fff002013aa = t757;
    *(uint8_t*)0x7fff002013a9 = t758;
    *(uint8_t*)0x7fff002013a8 = t759;
    *(uint8_t*)0x7fff002013a7 = t752;
    *(uint8_t*)0x7fff002013a6 = t753;
    *(uint8_t*)0x7fff002013a5 = t754;
    *(uint8_t*)0x7fff002013a4 = t755;
    *(uint8_t*)0x7fff002013a3 = t756;
    *(uint8_t*)0x7fff002013a2 = t757;
    *(uint8_t*)0x7fff002013a1 = t758;
    *(uint128_t*)0x7fff002013a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002013bf = t752;
    *(uint8_t*)0x7fff002013be = t753;
    *(uint8_t*)0x7fff002013bd = t754;
    *(uint8_t*)0x7fff002013bc = t755;
    *(uint8_t*)0x7fff002013bb = t756;
    *(uint8_t*)0x7fff002013ba = t757;
    *(uint8_t*)0x7fff002013b9 = t758;
    *(uint8_t*)0x7fff002013b8 = t759;
    *(uint8_t*)0x7fff002013b7 = t752;
    *(uint8_t*)0x7fff002013b6 = t753;
    *(uint8_t*)0x7fff002013b5 = t754;
    *(uint8_t*)0x7fff002013b4 = t755;
    *(uint8_t*)0x7fff002013b3 = t756;
    *(uint8_t*)0x7fff002013b2 = t757;
    *(uint8_t*)0x7fff002013b1 = t758;
    *(uint128_t*)0x7fff002013b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002013cf = t752;
    *(uint8_t*)0x7fff002013ce = t753;
    *(uint8_t*)0x7fff002013cd = t754;
    *(uint8_t*)0x7fff002013cc = t755;
    *(uint8_t*)0x7fff002013cb = t756;
    *(uint8_t*)0x7fff002013ca = t757;
    *(uint8_t*)0x7fff002013c9 = t758;
    *(uint8_t*)0x7fff002013c8 = t759;
    *(uint8_t*)0x7fff002013c7 = t752;
    *(uint8_t*)0x7fff002013c6 = t753;
    *(uint8_t*)0x7fff002013c5 = t754;
    *(uint8_t*)0x7fff002013c4 = t755;
    *(uint8_t*)0x7fff002013c3 = t756;
    *(uint8_t*)0x7fff002013c2 = t757;
    *(uint8_t*)0x7fff002013c1 = t758;
    *(uint128_t*)0x7fff002013c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002013df = t752;
    *(uint8_t*)0x7fff002013de = t753;
    *(uint8_t*)0x7fff002013dd = t754;
    *(uint8_t*)0x7fff002013dc = t755;
    *(uint8_t*)0x7fff002013db = t756;
    *(uint8_t*)0x7fff002013da = t757;
    *(uint8_t*)0x7fff002013d9 = t758;
    *(uint8_t*)0x7fff002013d8 = t759;
    *(uint8_t*)0x7fff002013d7 = t752;
    *(uint8_t*)0x7fff002013d6 = t753;
    *(uint8_t*)0x7fff002013d5 = t754;
    *(uint8_t*)0x7fff002013d4 = t755;
    *(uint8_t*)0x7fff002013d3 = t756;
    *(uint8_t*)0x7fff002013d2 = t757;
    *(uint8_t*)0x7fff002013d1 = t758;
    *(uint128_t*)0x7fff002013d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t310;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002013ef = t752;
    *(uint8_t*)0x7fff002013ee = t753;
    *(uint8_t*)0x7fff002013ed = t754;
    *(uint8_t*)0x7fff002013ec = t755;
    *(uint8_t*)0x7fff002013eb = t756;
    *(uint8_t*)0x7fff002013ea = t757;
    *(uint8_t*)0x7fff002013e9 = t758;
    *(uint8_t*)0x7fff002013e8 = t759;
    *(uint8_t*)0x7fff002013e7 = t752;
    *(uint8_t*)0x7fff002013e6 = t753;
    *(uint8_t*)0x7fff002013e5 = t754;
    *(uint8_t*)0x7fff002013e4 = t755;
    *(uint8_t*)0x7fff002013e3 = t756;
    *(uint8_t*)0x7fff002013e2 = t757;
    *(uint8_t*)0x7fff002013e1 = t758;
    *(uint128_t*)0x7fff002013e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002013ff = t752;
    *(uint8_t*)0x7fff002013fe = t753;
    *(uint8_t*)0x7fff002013fd = t754;
    *(uint8_t*)0x7fff002013fc = t755;
    *(uint8_t*)0x7fff002013fb = t756;
    *(uint8_t*)0x7fff002013fa = t757;
    *(uint8_t*)0x7fff002013f9 = t758;
    *(uint8_t*)0x7fff002013f8 = t759;
    *(uint8_t*)0x7fff002013f7 = t752;
    *(uint8_t*)0x7fff002013f6 = t753;
    *(uint8_t*)0x7fff002013f5 = t754;
    *(uint8_t*)0x7fff002013f4 = t755;
    *(uint8_t*)0x7fff002013f3 = t756;
    *(uint8_t*)0x7fff002013f2 = t757;
    *(uint8_t*)0x7fff002013f1 = t758;
    *(uint128_t*)0x7fff002013f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020140f = t752;
    *(uint8_t*)0x7fff0020140e = t753;
    *(uint8_t*)0x7fff0020140d = t754;
    *(uint8_t*)0x7fff0020140c = t755;
    *(uint8_t*)0x7fff0020140b = t756;
    *(uint8_t*)0x7fff0020140a = t757;
    *(uint8_t*)0x7fff00201409 = t758;
    *(uint8_t*)0x7fff00201408 = t759;
    *(uint8_t*)0x7fff00201407 = t752;
    *(uint8_t*)0x7fff00201406 = t753;
    *(uint8_t*)0x7fff00201405 = t754;
    *(uint8_t*)0x7fff00201404 = t755;
    *(uint8_t*)0x7fff00201403 = t756;
    *(uint8_t*)0x7fff00201402 = t757;
    *(uint8_t*)0x7fff00201401 = t758;
    *(uint128_t*)0x7fff00201400 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020141f = t752;
    *(uint8_t*)0x7fff0020141e = t753;
    *(uint8_t*)0x7fff0020141d = t754;
    *(uint8_t*)0x7fff0020141c = t755;
    *(uint8_t*)0x7fff0020141b = t756;
    *(uint8_t*)0x7fff0020141a = t757;
    *(uint8_t*)0x7fff00201419 = t758;
    *(uint8_t*)0x7fff00201418 = t759;
    *(uint8_t*)0x7fff00201417 = t752;
    *(uint8_t*)0x7fff00201416 = t753;
    *(uint8_t*)0x7fff00201415 = t754;
    *(uint8_t*)0x7fff00201414 = t755;
    *(uint8_t*)0x7fff00201413 = t756;
    *(uint8_t*)0x7fff00201412 = t757;
    *(uint8_t*)0x7fff00201411 = t758;
    *(uint128_t*)0x7fff00201410 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020142f = t752;
    *(uint8_t*)0x7fff0020142e = t753;
    *(uint8_t*)0x7fff0020142d = t754;
    *(uint8_t*)0x7fff0020142c = t755;
    *(uint8_t*)0x7fff0020142b = t756;
    *(uint8_t*)0x7fff0020142a = t757;
    *(uint8_t*)0x7fff00201429 = t758;
    *(uint8_t*)0x7fff00201428 = t759;
    *(uint8_t*)0x7fff00201427 = t752;
    *(uint8_t*)0x7fff00201426 = t753;
    *(uint8_t*)0x7fff00201425 = t754;
    *(uint8_t*)0x7fff00201424 = t755;
    *(uint8_t*)0x7fff00201423 = t756;
    *(uint8_t*)0x7fff00201422 = t757;
    *(uint8_t*)0x7fff00201421 = t758;
    *(uint128_t*)0x7fff00201420 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020143f = t752;
    *(uint8_t*)0x7fff0020143e = t753;
    *(uint8_t*)0x7fff0020143d = t754;
    *(uint8_t*)0x7fff0020143c = t755;
    *(uint8_t*)0x7fff0020143b = t756;
    *(uint8_t*)0x7fff0020143a = t757;
    *(uint8_t*)0x7fff00201439 = t758;
    *(uint8_t*)0x7fff00201438 = t759;
    *(uint8_t*)0x7fff00201437 = t752;
    *(uint8_t*)0x7fff00201436 = t753;
    *(uint8_t*)0x7fff00201435 = t754;
    *(uint8_t*)0x7fff00201434 = t755;
    *(uint8_t*)0x7fff00201433 = t756;
    *(uint8_t*)0x7fff00201432 = t757;
    *(uint8_t*)0x7fff00201431 = t758;
    *(uint128_t*)0x7fff00201430 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020144f = t752;
    *(uint8_t*)0x7fff0020144e = t753;
    *(uint8_t*)0x7fff0020144d = t754;
    *(uint8_t*)0x7fff0020144c = t755;
    *(uint8_t*)0x7fff0020144b = t756;
    *(uint8_t*)0x7fff0020144a = t757;
    *(uint8_t*)0x7fff00201449 = t758;
    *(uint8_t*)0x7fff00201448 = t759;
    *(uint8_t*)0x7fff00201447 = t752;
    *(uint8_t*)0x7fff00201446 = t753;
    *(uint8_t*)0x7fff00201445 = t754;
    *(uint8_t*)0x7fff00201444 = t755;
    *(uint8_t*)0x7fff00201443 = t756;
    *(uint8_t*)0x7fff00201442 = t757;
    *(uint8_t*)0x7fff00201441 = t758;
    *(uint128_t*)0x7fff00201440 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020145f = t752;
    *(uint8_t*)0x7fff0020145e = t753;
    *(uint8_t*)0x7fff0020145d = t754;
    *(uint8_t*)0x7fff0020145c = t755;
    *(uint8_t*)0x7fff0020145b = t756;
    *(uint8_t*)0x7fff0020145a = t757;
    *(uint8_t*)0x7fff00201459 = t758;
    *(uint8_t*)0x7fff00201458 = t759;
    *(uint8_t*)0x7fff00201457 = t752;
    *(uint8_t*)0x7fff00201456 = t753;
    *(uint8_t*)0x7fff00201455 = t754;
    *(uint8_t*)0x7fff00201454 = t755;
    *(uint8_t*)0x7fff00201453 = t756;
    *(uint8_t*)0x7fff00201452 = t757;
    *(uint8_t*)0x7fff00201451 = t758;
    *(uint128_t*)0x7fff00201450 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t312;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020146f = t752;
    *(uint8_t*)0x7fff0020146e = t753;
    *(uint8_t*)0x7fff0020146d = t754;
    *(uint8_t*)0x7fff0020146c = t755;
    *(uint8_t*)0x7fff0020146b = t756;
    *(uint8_t*)0x7fff0020146a = t757;
    *(uint8_t*)0x7fff00201469 = t758;
    *(uint8_t*)0x7fff00201468 = t759;
    *(uint8_t*)0x7fff00201467 = t752;
    *(uint8_t*)0x7fff00201466 = t753;
    *(uint8_t*)0x7fff00201465 = t754;
    *(uint8_t*)0x7fff00201464 = t755;
    *(uint8_t*)0x7fff00201463 = t756;
    *(uint8_t*)0x7fff00201462 = t757;
    *(uint8_t*)0x7fff00201461 = t758;
    *(uint128_t*)0x7fff00201460 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020147f = t752;
    *(uint8_t*)0x7fff0020147e = t753;
    *(uint8_t*)0x7fff0020147d = t754;
    *(uint8_t*)0x7fff0020147c = t755;
    *(uint8_t*)0x7fff0020147b = t756;
    *(uint8_t*)0x7fff0020147a = t757;
    *(uint8_t*)0x7fff00201479 = t758;
    *(uint8_t*)0x7fff00201478 = t759;
    *(uint8_t*)0x7fff00201477 = t752;
    *(uint8_t*)0x7fff00201476 = t753;
    *(uint8_t*)0x7fff00201475 = t754;
    *(uint8_t*)0x7fff00201474 = t755;
    *(uint8_t*)0x7fff00201473 = t756;
    *(uint8_t*)0x7fff00201472 = t757;
    *(uint8_t*)0x7fff00201471 = t758;
    *(uint128_t*)0x7fff00201470 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020148f = t752;
    *(uint8_t*)0x7fff0020148e = t753;
    *(uint8_t*)0x7fff0020148d = t754;
    *(uint8_t*)0x7fff0020148c = t755;
    *(uint8_t*)0x7fff0020148b = t756;
    *(uint8_t*)0x7fff0020148a = t757;
    *(uint8_t*)0x7fff00201489 = t758;
    *(uint8_t*)0x7fff00201488 = t759;
    *(uint8_t*)0x7fff00201487 = t752;
    *(uint8_t*)0x7fff00201486 = t753;
    *(uint8_t*)0x7fff00201485 = t754;
    *(uint8_t*)0x7fff00201484 = t755;
    *(uint8_t*)0x7fff00201483 = t756;
    *(uint8_t*)0x7fff00201482 = t757;
    *(uint8_t*)0x7fff00201481 = t758;
    *(uint128_t*)0x7fff00201480 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020149f = t752;
    *(uint8_t*)0x7fff0020149e = t753;
    *(uint8_t*)0x7fff0020149d = t754;
    *(uint8_t*)0x7fff0020149c = t755;
    *(uint8_t*)0x7fff0020149b = t756;
    *(uint8_t*)0x7fff0020149a = t757;
    *(uint8_t*)0x7fff00201499 = t758;
    *(uint8_t*)0x7fff00201498 = t759;
    *(uint8_t*)0x7fff00201497 = t752;
    *(uint8_t*)0x7fff00201496 = t753;
    *(uint8_t*)0x7fff00201495 = t754;
    *(uint8_t*)0x7fff00201494 = t755;
    *(uint8_t*)0x7fff00201493 = t756;
    *(uint8_t*)0x7fff00201492 = t757;
    *(uint8_t*)0x7fff00201491 = t758;
    *(uint128_t*)0x7fff00201490 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002014af = t752;
    *(uint8_t*)0x7fff002014ae = t753;
    *(uint8_t*)0x7fff002014ad = t754;
    *(uint8_t*)0x7fff002014ac = t755;
    *(uint8_t*)0x7fff002014ab = t756;
    *(uint8_t*)0x7fff002014aa = t757;
    *(uint8_t*)0x7fff002014a9 = t758;
    *(uint8_t*)0x7fff002014a8 = t759;
    *(uint8_t*)0x7fff002014a7 = t752;
    *(uint8_t*)0x7fff002014a6 = t753;
    *(uint8_t*)0x7fff002014a5 = t754;
    *(uint8_t*)0x7fff002014a4 = t755;
    *(uint8_t*)0x7fff002014a3 = t756;
    *(uint8_t*)0x7fff002014a2 = t757;
    *(uint8_t*)0x7fff002014a1 = t758;
    *(uint128_t*)0x7fff002014a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002014bf = t752;
    *(uint8_t*)0x7fff002014be = t753;
    *(uint8_t*)0x7fff002014bd = t754;
    *(uint8_t*)0x7fff002014bc = t755;
    *(uint8_t*)0x7fff002014bb = t756;
    *(uint8_t*)0x7fff002014ba = t757;
    *(uint8_t*)0x7fff002014b9 = t758;
    *(uint8_t*)0x7fff002014b8 = t759;
    *(uint8_t*)0x7fff002014b7 = t752;
    *(uint8_t*)0x7fff002014b6 = t753;
    *(uint8_t*)0x7fff002014b5 = t754;
    *(uint8_t*)0x7fff002014b4 = t755;
    *(uint8_t*)0x7fff002014b3 = t756;
    *(uint8_t*)0x7fff002014b2 = t757;
    *(uint8_t*)0x7fff002014b1 = t758;
    *(uint128_t*)0x7fff002014b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002014cf = t752;
    *(uint8_t*)0x7fff002014ce = t753;
    *(uint8_t*)0x7fff002014cd = t754;
    *(uint8_t*)0x7fff002014cc = t755;
    *(uint8_t*)0x7fff002014cb = t756;
    *(uint8_t*)0x7fff002014ca = t757;
    *(uint8_t*)0x7fff002014c9 = t758;
    *(uint8_t*)0x7fff002014c8 = t759;
    *(uint8_t*)0x7fff002014c7 = t752;
    *(uint8_t*)0x7fff002014c6 = t753;
    *(uint8_t*)0x7fff002014c5 = t754;
    *(uint8_t*)0x7fff002014c4 = t755;
    *(uint8_t*)0x7fff002014c3 = t756;
    *(uint8_t*)0x7fff002014c2 = t757;
    *(uint8_t*)0x7fff002014c1 = t758;
    *(uint128_t*)0x7fff002014c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002014df = t752;
    *(uint8_t*)0x7fff002014de = t753;
    *(uint8_t*)0x7fff002014dd = t754;
    *(uint8_t*)0x7fff002014dc = t755;
    *(uint8_t*)0x7fff002014db = t756;
    *(uint8_t*)0x7fff002014da = t757;
    *(uint8_t*)0x7fff002014d9 = t758;
    *(uint8_t*)0x7fff002014d8 = t759;
    *(uint8_t*)0x7fff002014d7 = t752;
    *(uint8_t*)0x7fff002014d6 = t753;
    *(uint8_t*)0x7fff002014d5 = t754;
    *(uint8_t*)0x7fff002014d4 = t755;
    *(uint8_t*)0x7fff002014d3 = t756;
    *(uint8_t*)0x7fff002014d2 = t757;
    *(uint8_t*)0x7fff002014d1 = t758;
    *(uint128_t*)0x7fff002014d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t314;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002014ef = t752;
    *(uint8_t*)0x7fff002014ee = t753;
    *(uint8_t*)0x7fff002014ed = t754;
    *(uint8_t*)0x7fff002014ec = t755;
    *(uint8_t*)0x7fff002014eb = t756;
    *(uint8_t*)0x7fff002014ea = t757;
    *(uint8_t*)0x7fff002014e9 = t758;
    *(uint8_t*)0x7fff002014e8 = t759;
    *(uint8_t*)0x7fff002014e7 = t752;
    *(uint8_t*)0x7fff002014e6 = t753;
    *(uint8_t*)0x7fff002014e5 = t754;
    *(uint8_t*)0x7fff002014e4 = t755;
    *(uint8_t*)0x7fff002014e3 = t756;
    *(uint8_t*)0x7fff002014e2 = t757;
    *(uint8_t*)0x7fff002014e1 = t758;
    *(uint128_t*)0x7fff002014e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002014ff = t752;
    *(uint8_t*)0x7fff002014fe = t753;
    *(uint8_t*)0x7fff002014fd = t754;
    *(uint8_t*)0x7fff002014fc = t755;
    *(uint8_t*)0x7fff002014fb = t756;
    *(uint8_t*)0x7fff002014fa = t757;
    *(uint8_t*)0x7fff002014f9 = t758;
    *(uint8_t*)0x7fff002014f8 = t759;
    *(uint8_t*)0x7fff002014f7 = t752;
    *(uint8_t*)0x7fff002014f6 = t753;
    *(uint8_t*)0x7fff002014f5 = t754;
    *(uint8_t*)0x7fff002014f4 = t755;
    *(uint8_t*)0x7fff002014f3 = t756;
    *(uint8_t*)0x7fff002014f2 = t757;
    *(uint8_t*)0x7fff002014f1 = t758;
    *(uint128_t*)0x7fff002014f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020150f = t752;
    *(uint8_t*)0x7fff0020150e = t753;
    *(uint8_t*)0x7fff0020150d = t754;
    *(uint8_t*)0x7fff0020150c = t755;
    *(uint8_t*)0x7fff0020150b = t756;
    *(uint8_t*)0x7fff0020150a = t757;
    *(uint8_t*)0x7fff00201509 = t758;
    *(uint8_t*)0x7fff00201508 = t759;
    *(uint8_t*)0x7fff00201507 = t752;
    *(uint8_t*)0x7fff00201506 = t753;
    *(uint8_t*)0x7fff00201505 = t754;
    *(uint8_t*)0x7fff00201504 = t755;
    *(uint8_t*)0x7fff00201503 = t756;
    *(uint8_t*)0x7fff00201502 = t757;
    *(uint8_t*)0x7fff00201501 = t758;
    *(uint128_t*)0x7fff00201500 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020151f = t752;
    *(uint8_t*)0x7fff0020151e = t753;
    *(uint8_t*)0x7fff0020151d = t754;
    *(uint8_t*)0x7fff0020151c = t755;
    *(uint8_t*)0x7fff0020151b = t756;
    *(uint8_t*)0x7fff0020151a = t757;
    *(uint8_t*)0x7fff00201519 = t758;
    *(uint8_t*)0x7fff00201518 = t759;
    *(uint8_t*)0x7fff00201517 = t752;
    *(uint8_t*)0x7fff00201516 = t753;
    *(uint8_t*)0x7fff00201515 = t754;
    *(uint8_t*)0x7fff00201514 = t755;
    *(uint8_t*)0x7fff00201513 = t756;
    *(uint8_t*)0x7fff00201512 = t757;
    *(uint8_t*)0x7fff00201511 = t758;
    *(uint128_t*)0x7fff00201510 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020152f = t752;
    *(uint8_t*)0x7fff0020152e = t753;
    *(uint8_t*)0x7fff0020152d = t754;
    *(uint8_t*)0x7fff0020152c = t755;
    *(uint8_t*)0x7fff0020152b = t756;
    *(uint8_t*)0x7fff0020152a = t757;
    *(uint8_t*)0x7fff00201529 = t758;
    *(uint8_t*)0x7fff00201528 = t759;
    *(uint8_t*)0x7fff00201527 = t752;
    *(uint8_t*)0x7fff00201526 = t753;
    *(uint8_t*)0x7fff00201525 = t754;
    *(uint8_t*)0x7fff00201524 = t755;
    *(uint8_t*)0x7fff00201523 = t756;
    *(uint8_t*)0x7fff00201522 = t757;
    *(uint8_t*)0x7fff00201521 = t758;
    *(uint128_t*)0x7fff00201520 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020153f = t752;
    *(uint8_t*)0x7fff0020153e = t753;
    *(uint8_t*)0x7fff0020153d = t754;
    *(uint8_t*)0x7fff0020153c = t755;
    *(uint8_t*)0x7fff0020153b = t756;
    *(uint8_t*)0x7fff0020153a = t757;
    *(uint8_t*)0x7fff00201539 = t758;
    *(uint8_t*)0x7fff00201538 = t759;
    *(uint8_t*)0x7fff00201537 = t752;
    *(uint8_t*)0x7fff00201536 = t753;
    *(uint8_t*)0x7fff00201535 = t754;
    *(uint8_t*)0x7fff00201534 = t755;
    *(uint8_t*)0x7fff00201533 = t756;
    *(uint8_t*)0x7fff00201532 = t757;
    *(uint8_t*)0x7fff00201531 = t758;
    *(uint128_t*)0x7fff00201530 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020154f = t752;
    *(uint8_t*)0x7fff0020154e = t753;
    *(uint8_t*)0x7fff0020154d = t754;
    *(uint8_t*)0x7fff0020154c = t755;
    *(uint8_t*)0x7fff0020154b = t756;
    *(uint8_t*)0x7fff0020154a = t757;
    *(uint8_t*)0x7fff00201549 = t758;
    *(uint8_t*)0x7fff00201548 = t759;
    *(uint8_t*)0x7fff00201547 = t752;
    *(uint8_t*)0x7fff00201546 = t753;
    *(uint8_t*)0x7fff00201545 = t754;
    *(uint8_t*)0x7fff00201544 = t755;
    *(uint8_t*)0x7fff00201543 = t756;
    *(uint8_t*)0x7fff00201542 = t757;
    *(uint8_t*)0x7fff00201541 = t758;
    *(uint128_t*)0x7fff00201540 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020155f = t752;
    *(uint8_t*)0x7fff0020155e = t753;
    *(uint8_t*)0x7fff0020155d = t754;
    *(uint8_t*)0x7fff0020155c = t755;
    *(uint8_t*)0x7fff0020155b = t756;
    *(uint8_t*)0x7fff0020155a = t757;
    *(uint8_t*)0x7fff00201559 = t758;
    *(uint8_t*)0x7fff00201558 = t759;
    *(uint8_t*)0x7fff00201557 = t752;
    *(uint8_t*)0x7fff00201556 = t753;
    *(uint8_t*)0x7fff00201555 = t754;
    *(uint8_t*)0x7fff00201554 = t755;
    *(uint8_t*)0x7fff00201553 = t756;
    *(uint8_t*)0x7fff00201552 = t757;
    *(uint8_t*)0x7fff00201551 = t758;
    *(uint128_t*)0x7fff00201550 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t316;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020156f = t752;
    *(uint8_t*)0x7fff0020156e = t753;
    *(uint8_t*)0x7fff0020156d = t754;
    *(uint8_t*)0x7fff0020156c = t755;
    *(uint8_t*)0x7fff0020156b = t756;
    *(uint8_t*)0x7fff0020156a = t757;
    *(uint8_t*)0x7fff00201569 = t758;
    *(uint8_t*)0x7fff00201568 = t759;
    *(uint8_t*)0x7fff00201567 = t752;
    *(uint8_t*)0x7fff00201566 = t753;
    *(uint8_t*)0x7fff00201565 = t754;
    *(uint8_t*)0x7fff00201564 = t755;
    *(uint8_t*)0x7fff00201563 = t756;
    *(uint8_t*)0x7fff00201562 = t757;
    *(uint8_t*)0x7fff00201561 = t758;
    *(uint128_t*)0x7fff00201560 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020157f = t752;
    *(uint8_t*)0x7fff0020157e = t753;
    *(uint8_t*)0x7fff0020157d = t754;
    *(uint8_t*)0x7fff0020157c = t755;
    *(uint8_t*)0x7fff0020157b = t756;
    *(uint8_t*)0x7fff0020157a = t757;
    *(uint8_t*)0x7fff00201579 = t758;
    *(uint8_t*)0x7fff00201578 = t759;
    *(uint8_t*)0x7fff00201577 = t752;
    *(uint8_t*)0x7fff00201576 = t753;
    *(uint8_t*)0x7fff00201575 = t754;
    *(uint8_t*)0x7fff00201574 = t755;
    *(uint8_t*)0x7fff00201573 = t756;
    *(uint8_t*)0x7fff00201572 = t757;
    *(uint8_t*)0x7fff00201571 = t758;
    *(uint128_t*)0x7fff00201570 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020158f = t752;
    *(uint8_t*)0x7fff0020158e = t753;
    *(uint8_t*)0x7fff0020158d = t754;
    *(uint8_t*)0x7fff0020158c = t755;
    *(uint8_t*)0x7fff0020158b = t756;
    *(uint8_t*)0x7fff0020158a = t757;
    *(uint8_t*)0x7fff00201589 = t758;
    *(uint8_t*)0x7fff00201588 = t759;
    *(uint8_t*)0x7fff00201587 = t752;
    *(uint8_t*)0x7fff00201586 = t753;
    *(uint8_t*)0x7fff00201585 = t754;
    *(uint8_t*)0x7fff00201584 = t755;
    *(uint8_t*)0x7fff00201583 = t756;
    *(uint8_t*)0x7fff00201582 = t757;
    *(uint8_t*)0x7fff00201581 = t758;
    *(uint128_t*)0x7fff00201580 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020159f = t752;
    *(uint8_t*)0x7fff0020159e = t753;
    *(uint8_t*)0x7fff0020159d = t754;
    *(uint8_t*)0x7fff0020159c = t755;
    *(uint8_t*)0x7fff0020159b = t756;
    *(uint8_t*)0x7fff0020159a = t757;
    *(uint8_t*)0x7fff00201599 = t758;
    *(uint8_t*)0x7fff00201598 = t759;
    *(uint8_t*)0x7fff00201597 = t752;
    *(uint8_t*)0x7fff00201596 = t753;
    *(uint8_t*)0x7fff00201595 = t754;
    *(uint8_t*)0x7fff00201594 = t755;
    *(uint8_t*)0x7fff00201593 = t756;
    *(uint8_t*)0x7fff00201592 = t757;
    *(uint8_t*)0x7fff00201591 = t758;
    *(uint128_t*)0x7fff00201590 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002015af = t752;
    *(uint8_t*)0x7fff002015ae = t753;
    *(uint8_t*)0x7fff002015ad = t754;
    *(uint8_t*)0x7fff002015ac = t755;
    *(uint8_t*)0x7fff002015ab = t756;
    *(uint8_t*)0x7fff002015aa = t757;
    *(uint8_t*)0x7fff002015a9 = t758;
    *(uint8_t*)0x7fff002015a8 = t759;
    *(uint8_t*)0x7fff002015a7 = t752;
    *(uint8_t*)0x7fff002015a6 = t753;
    *(uint8_t*)0x7fff002015a5 = t754;
    *(uint8_t*)0x7fff002015a4 = t755;
    *(uint8_t*)0x7fff002015a3 = t756;
    *(uint8_t*)0x7fff002015a2 = t757;
    *(uint8_t*)0x7fff002015a1 = t758;
    *(uint128_t*)0x7fff002015a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002015bf = t752;
    *(uint8_t*)0x7fff002015be = t753;
    *(uint8_t*)0x7fff002015bd = t754;
    *(uint8_t*)0x7fff002015bc = t755;
    *(uint8_t*)0x7fff002015bb = t756;
    *(uint8_t*)0x7fff002015ba = t757;
    *(uint8_t*)0x7fff002015b9 = t758;
    *(uint8_t*)0x7fff002015b8 = t759;
    *(uint8_t*)0x7fff002015b7 = t752;
    *(uint8_t*)0x7fff002015b6 = t753;
    *(uint8_t*)0x7fff002015b5 = t754;
    *(uint8_t*)0x7fff002015b4 = t755;
    *(uint8_t*)0x7fff002015b3 = t756;
    *(uint8_t*)0x7fff002015b2 = t757;
    *(uint8_t*)0x7fff002015b1 = t758;
    *(uint128_t*)0x7fff002015b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002015cf = t752;
    *(uint8_t*)0x7fff002015ce = t753;
    *(uint8_t*)0x7fff002015cd = t754;
    *(uint8_t*)0x7fff002015cc = t755;
    *(uint8_t*)0x7fff002015cb = t756;
    *(uint8_t*)0x7fff002015ca = t757;
    *(uint8_t*)0x7fff002015c9 = t758;
    *(uint8_t*)0x7fff002015c8 = t759;
    *(uint8_t*)0x7fff002015c7 = t752;
    *(uint8_t*)0x7fff002015c6 = t753;
    *(uint8_t*)0x7fff002015c5 = t754;
    *(uint8_t*)0x7fff002015c4 = t755;
    *(uint8_t*)0x7fff002015c3 = t756;
    *(uint8_t*)0x7fff002015c2 = t757;
    *(uint8_t*)0x7fff002015c1 = t758;
    *(uint128_t*)0x7fff002015c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002015df = t752;
    *(uint8_t*)0x7fff002015de = t753;
    *(uint8_t*)0x7fff002015dd = t754;
    *(uint8_t*)0x7fff002015dc = t755;
    *(uint8_t*)0x7fff002015db = t756;
    *(uint8_t*)0x7fff002015da = t757;
    *(uint8_t*)0x7fff002015d9 = t758;
    *(uint8_t*)0x7fff002015d8 = t759;
    *(uint8_t*)0x7fff002015d7 = t752;
    *(uint8_t*)0x7fff002015d6 = t753;
    *(uint8_t*)0x7fff002015d5 = t754;
    *(uint8_t*)0x7fff002015d4 = t755;
    *(uint8_t*)0x7fff002015d3 = t756;
    *(uint8_t*)0x7fff002015d2 = t757;
    *(uint8_t*)0x7fff002015d1 = t758;
    *(uint128_t*)0x7fff002015d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t318;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002015ef = t752;
    *(uint8_t*)0x7fff002015ee = t753;
    *(uint8_t*)0x7fff002015ed = t754;
    *(uint8_t*)0x7fff002015ec = t755;
    *(uint8_t*)0x7fff002015eb = t756;
    *(uint8_t*)0x7fff002015ea = t757;
    *(uint8_t*)0x7fff002015e9 = t758;
    *(uint8_t*)0x7fff002015e8 = t759;
    *(uint8_t*)0x7fff002015e7 = t752;
    *(uint8_t*)0x7fff002015e6 = t753;
    *(uint8_t*)0x7fff002015e5 = t754;
    *(uint8_t*)0x7fff002015e4 = t755;
    *(uint8_t*)0x7fff002015e3 = t756;
    *(uint8_t*)0x7fff002015e2 = t757;
    *(uint8_t*)0x7fff002015e1 = t758;
    *(uint128_t*)0x7fff002015e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002015ff = t752;
    *(uint8_t*)0x7fff002015fe = t753;
    *(uint8_t*)0x7fff002015fd = t754;
    *(uint8_t*)0x7fff002015fc = t755;
    *(uint8_t*)0x7fff002015fb = t756;
    *(uint8_t*)0x7fff002015fa = t757;
    *(uint8_t*)0x7fff002015f9 = t758;
    *(uint8_t*)0x7fff002015f8 = t759;
    *(uint8_t*)0x7fff002015f7 = t752;
    *(uint8_t*)0x7fff002015f6 = t753;
    *(uint8_t*)0x7fff002015f5 = t754;
    *(uint8_t*)0x7fff002015f4 = t755;
    *(uint8_t*)0x7fff002015f3 = t756;
    *(uint8_t*)0x7fff002015f2 = t757;
    *(uint8_t*)0x7fff002015f1 = t758;
    *(uint128_t*)0x7fff002015f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020160f = t752;
    *(uint8_t*)0x7fff0020160e = t753;
    *(uint8_t*)0x7fff0020160d = t754;
    *(uint8_t*)0x7fff0020160c = t755;
    *(uint8_t*)0x7fff0020160b = t756;
    *(uint8_t*)0x7fff0020160a = t757;
    *(uint8_t*)0x7fff00201609 = t758;
    *(uint8_t*)0x7fff00201608 = t759;
    *(uint8_t*)0x7fff00201607 = t752;
    *(uint8_t*)0x7fff00201606 = t753;
    *(uint8_t*)0x7fff00201605 = t754;
    *(uint8_t*)0x7fff00201604 = t755;
    *(uint8_t*)0x7fff00201603 = t756;
    *(uint8_t*)0x7fff00201602 = t757;
    *(uint8_t*)0x7fff00201601 = t758;
    *(uint128_t*)0x7fff00201600 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020161f = t752;
    *(uint8_t*)0x7fff0020161e = t753;
    *(uint8_t*)0x7fff0020161d = t754;
    *(uint8_t*)0x7fff0020161c = t755;
    *(uint8_t*)0x7fff0020161b = t756;
    *(uint8_t*)0x7fff0020161a = t757;
    *(uint8_t*)0x7fff00201619 = t758;
    *(uint8_t*)0x7fff00201618 = t759;
    *(uint8_t*)0x7fff00201617 = t752;
    *(uint8_t*)0x7fff00201616 = t753;
    *(uint8_t*)0x7fff00201615 = t754;
    *(uint8_t*)0x7fff00201614 = t755;
    *(uint8_t*)0x7fff00201613 = t756;
    *(uint8_t*)0x7fff00201612 = t757;
    *(uint8_t*)0x7fff00201611 = t758;
    *(uint128_t*)0x7fff00201610 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020162f = t752;
    *(uint8_t*)0x7fff0020162e = t753;
    *(uint8_t*)0x7fff0020162d = t754;
    *(uint8_t*)0x7fff0020162c = t755;
    *(uint8_t*)0x7fff0020162b = t756;
    *(uint8_t*)0x7fff0020162a = t757;
    *(uint8_t*)0x7fff00201629 = t758;
    *(uint8_t*)0x7fff00201628 = t759;
    *(uint8_t*)0x7fff00201627 = t752;
    *(uint8_t*)0x7fff00201626 = t753;
    *(uint8_t*)0x7fff00201625 = t754;
    *(uint8_t*)0x7fff00201624 = t755;
    *(uint8_t*)0x7fff00201623 = t756;
    *(uint8_t*)0x7fff00201622 = t757;
    *(uint8_t*)0x7fff00201621 = t758;
    *(uint128_t*)0x7fff00201620 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020163f = t752;
    *(uint8_t*)0x7fff0020163e = t753;
    *(uint8_t*)0x7fff0020163d = t754;
    *(uint8_t*)0x7fff0020163c = t755;
    *(uint8_t*)0x7fff0020163b = t756;
    *(uint8_t*)0x7fff0020163a = t757;
    *(uint8_t*)0x7fff00201639 = t758;
    *(uint8_t*)0x7fff00201638 = t759;
    *(uint8_t*)0x7fff00201637 = t752;
    *(uint8_t*)0x7fff00201636 = t753;
    *(uint8_t*)0x7fff00201635 = t754;
    *(uint8_t*)0x7fff00201634 = t755;
    *(uint8_t*)0x7fff00201633 = t756;
    *(uint8_t*)0x7fff00201632 = t757;
    *(uint8_t*)0x7fff00201631 = t758;
    *(uint128_t*)0x7fff00201630 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020164f = t752;
    *(uint8_t*)0x7fff0020164e = t753;
    *(uint8_t*)0x7fff0020164d = t754;
    *(uint8_t*)0x7fff0020164c = t755;
    *(uint8_t*)0x7fff0020164b = t756;
    *(uint8_t*)0x7fff0020164a = t757;
    *(uint8_t*)0x7fff00201649 = t758;
    *(uint8_t*)0x7fff00201648 = t759;
    *(uint8_t*)0x7fff00201647 = t752;
    *(uint8_t*)0x7fff00201646 = t753;
    *(uint8_t*)0x7fff00201645 = t754;
    *(uint8_t*)0x7fff00201644 = t755;
    *(uint8_t*)0x7fff00201643 = t756;
    *(uint8_t*)0x7fff00201642 = t757;
    *(uint8_t*)0x7fff00201641 = t758;
    *(uint128_t*)0x7fff00201640 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020165f = t752;
    *(uint8_t*)0x7fff0020165e = t753;
    *(uint8_t*)0x7fff0020165d = t754;
    *(uint8_t*)0x7fff0020165c = t755;
    *(uint8_t*)0x7fff0020165b = t756;
    *(uint8_t*)0x7fff0020165a = t757;
    *(uint8_t*)0x7fff00201659 = t758;
    *(uint8_t*)0x7fff00201658 = t759;
    *(uint8_t*)0x7fff00201657 = t752;
    *(uint8_t*)0x7fff00201656 = t753;
    *(uint8_t*)0x7fff00201655 = t754;
    *(uint8_t*)0x7fff00201654 = t755;
    *(uint8_t*)0x7fff00201653 = t756;
    *(uint8_t*)0x7fff00201652 = t757;
    *(uint8_t*)0x7fff00201651 = t758;
    *(uint128_t*)0x7fff00201650 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t320;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020166f = t752;
    *(uint8_t*)0x7fff0020166e = t753;
    *(uint8_t*)0x7fff0020166d = t754;
    *(uint8_t*)0x7fff0020166c = t755;
    *(uint8_t*)0x7fff0020166b = t756;
    *(uint8_t*)0x7fff0020166a = t757;
    *(uint8_t*)0x7fff00201669 = t758;
    *(uint8_t*)0x7fff00201668 = t759;
    *(uint8_t*)0x7fff00201667 = t752;
    *(uint8_t*)0x7fff00201666 = t753;
    *(uint8_t*)0x7fff00201665 = t754;
    *(uint8_t*)0x7fff00201664 = t755;
    *(uint8_t*)0x7fff00201663 = t756;
    *(uint8_t*)0x7fff00201662 = t757;
    *(uint8_t*)0x7fff00201661 = t758;
    *(uint128_t*)0x7fff00201660 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020167f = t752;
    *(uint8_t*)0x7fff0020167e = t753;
    *(uint8_t*)0x7fff0020167d = t754;
    *(uint8_t*)0x7fff0020167c = t755;
    *(uint8_t*)0x7fff0020167b = t756;
    *(uint8_t*)0x7fff0020167a = t757;
    *(uint8_t*)0x7fff00201679 = t758;
    *(uint8_t*)0x7fff00201678 = t759;
    *(uint8_t*)0x7fff00201677 = t752;
    *(uint8_t*)0x7fff00201676 = t753;
    *(uint8_t*)0x7fff00201675 = t754;
    *(uint8_t*)0x7fff00201674 = t755;
    *(uint8_t*)0x7fff00201673 = t756;
    *(uint8_t*)0x7fff00201672 = t757;
    *(uint8_t*)0x7fff00201671 = t758;
    *(uint128_t*)0x7fff00201670 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020168f = t752;
    *(uint8_t*)0x7fff0020168e = t753;
    *(uint8_t*)0x7fff0020168d = t754;
    *(uint8_t*)0x7fff0020168c = t755;
    *(uint8_t*)0x7fff0020168b = t756;
    *(uint8_t*)0x7fff0020168a = t757;
    *(uint8_t*)0x7fff00201689 = t758;
    *(uint8_t*)0x7fff00201688 = t759;
    *(uint8_t*)0x7fff00201687 = t752;
    *(uint8_t*)0x7fff00201686 = t753;
    *(uint8_t*)0x7fff00201685 = t754;
    *(uint8_t*)0x7fff00201684 = t755;
    *(uint8_t*)0x7fff00201683 = t756;
    *(uint8_t*)0x7fff00201682 = t757;
    *(uint8_t*)0x7fff00201681 = t758;
    *(uint128_t*)0x7fff00201680 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020169f = t752;
    *(uint8_t*)0x7fff0020169e = t753;
    *(uint8_t*)0x7fff0020169d = t754;
    *(uint8_t*)0x7fff0020169c = t755;
    *(uint8_t*)0x7fff0020169b = t756;
    *(uint8_t*)0x7fff0020169a = t757;
    *(uint8_t*)0x7fff00201699 = t758;
    *(uint8_t*)0x7fff00201698 = t759;
    *(uint8_t*)0x7fff00201697 = t752;
    *(uint8_t*)0x7fff00201696 = t753;
    *(uint8_t*)0x7fff00201695 = t754;
    *(uint8_t*)0x7fff00201694 = t755;
    *(uint8_t*)0x7fff00201693 = t756;
    *(uint8_t*)0x7fff00201692 = t757;
    *(uint8_t*)0x7fff00201691 = t758;
    *(uint128_t*)0x7fff00201690 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002016af = t752;
    *(uint8_t*)0x7fff002016ae = t753;
    *(uint8_t*)0x7fff002016ad = t754;
    *(uint8_t*)0x7fff002016ac = t755;
    *(uint8_t*)0x7fff002016ab = t756;
    *(uint8_t*)0x7fff002016aa = t757;
    *(uint8_t*)0x7fff002016a9 = t758;
    *(uint8_t*)0x7fff002016a8 = t759;
    *(uint8_t*)0x7fff002016a7 = t752;
    *(uint8_t*)0x7fff002016a6 = t753;
    *(uint8_t*)0x7fff002016a5 = t754;
    *(uint8_t*)0x7fff002016a4 = t755;
    *(uint8_t*)0x7fff002016a3 = t756;
    *(uint8_t*)0x7fff002016a2 = t757;
    *(uint8_t*)0x7fff002016a1 = t758;
    *(uint128_t*)0x7fff002016a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002016bf = t752;
    *(uint8_t*)0x7fff002016be = t753;
    *(uint8_t*)0x7fff002016bd = t754;
    *(uint8_t*)0x7fff002016bc = t755;
    *(uint8_t*)0x7fff002016bb = t756;
    *(uint8_t*)0x7fff002016ba = t757;
    *(uint8_t*)0x7fff002016b9 = t758;
    *(uint8_t*)0x7fff002016b8 = t759;
    *(uint8_t*)0x7fff002016b7 = t752;
    *(uint8_t*)0x7fff002016b6 = t753;
    *(uint8_t*)0x7fff002016b5 = t754;
    *(uint8_t*)0x7fff002016b4 = t755;
    *(uint8_t*)0x7fff002016b3 = t756;
    *(uint8_t*)0x7fff002016b2 = t757;
    *(uint8_t*)0x7fff002016b1 = t758;
    *(uint128_t*)0x7fff002016b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002016cf = t752;
    *(uint8_t*)0x7fff002016ce = t753;
    *(uint8_t*)0x7fff002016cd = t754;
    *(uint8_t*)0x7fff002016cc = t755;
    *(uint8_t*)0x7fff002016cb = t756;
    *(uint8_t*)0x7fff002016ca = t757;
    *(uint8_t*)0x7fff002016c9 = t758;
    *(uint8_t*)0x7fff002016c8 = t759;
    *(uint8_t*)0x7fff002016c7 = t752;
    *(uint8_t*)0x7fff002016c6 = t753;
    *(uint8_t*)0x7fff002016c5 = t754;
    *(uint8_t*)0x7fff002016c4 = t755;
    *(uint8_t*)0x7fff002016c3 = t756;
    *(uint8_t*)0x7fff002016c2 = t757;
    *(uint8_t*)0x7fff002016c1 = t758;
    *(uint128_t*)0x7fff002016c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002016df = t752;
    *(uint8_t*)0x7fff002016de = t753;
    *(uint8_t*)0x7fff002016dd = t754;
    *(uint8_t*)0x7fff002016dc = t755;
    *(uint8_t*)0x7fff002016db = t756;
    *(uint8_t*)0x7fff002016da = t757;
    *(uint8_t*)0x7fff002016d9 = t758;
    *(uint8_t*)0x7fff002016d8 = t759;
    *(uint8_t*)0x7fff002016d7 = t752;
    *(uint8_t*)0x7fff002016d6 = t753;
    *(uint8_t*)0x7fff002016d5 = t754;
    *(uint8_t*)0x7fff002016d4 = t755;
    *(uint8_t*)0x7fff002016d3 = t756;
    *(uint8_t*)0x7fff002016d2 = t757;
    *(uint8_t*)0x7fff002016d1 = t758;
    *(uint128_t*)0x7fff002016d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t322;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002016ef = t752;
    *(uint8_t*)0x7fff002016ee = t753;
    *(uint8_t*)0x7fff002016ed = t754;
    *(uint8_t*)0x7fff002016ec = t755;
    *(uint8_t*)0x7fff002016eb = t756;
    *(uint8_t*)0x7fff002016ea = t757;
    *(uint8_t*)0x7fff002016e9 = t758;
    *(uint8_t*)0x7fff002016e8 = t759;
    *(uint8_t*)0x7fff002016e7 = t752;
    *(uint8_t*)0x7fff002016e6 = t753;
    *(uint8_t*)0x7fff002016e5 = t754;
    *(uint8_t*)0x7fff002016e4 = t755;
    *(uint8_t*)0x7fff002016e3 = t756;
    *(uint8_t*)0x7fff002016e2 = t757;
    *(uint8_t*)0x7fff002016e1 = t758;
    *(uint128_t*)0x7fff002016e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002016ff = t752;
    *(uint8_t*)0x7fff002016fe = t753;
    *(uint8_t*)0x7fff002016fd = t754;
    *(uint8_t*)0x7fff002016fc = t755;
    *(uint8_t*)0x7fff002016fb = t756;
    *(uint8_t*)0x7fff002016fa = t757;
    *(uint8_t*)0x7fff002016f9 = t758;
    *(uint8_t*)0x7fff002016f8 = t759;
    *(uint8_t*)0x7fff002016f7 = t752;
    *(uint8_t*)0x7fff002016f6 = t753;
    *(uint8_t*)0x7fff002016f5 = t754;
    *(uint8_t*)0x7fff002016f4 = t755;
    *(uint8_t*)0x7fff002016f3 = t756;
    *(uint8_t*)0x7fff002016f2 = t757;
    *(uint8_t*)0x7fff002016f1 = t758;
    *(uint128_t*)0x7fff002016f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020170f = t752;
    *(uint8_t*)0x7fff0020170e = t753;
    *(uint8_t*)0x7fff0020170d = t754;
    *(uint8_t*)0x7fff0020170c = t755;
    *(uint8_t*)0x7fff0020170b = t756;
    *(uint8_t*)0x7fff0020170a = t757;
    *(uint8_t*)0x7fff00201709 = t758;
    *(uint8_t*)0x7fff00201708 = t759;
    *(uint8_t*)0x7fff00201707 = t752;
    *(uint8_t*)0x7fff00201706 = t753;
    *(uint8_t*)0x7fff00201705 = t754;
    *(uint8_t*)0x7fff00201704 = t755;
    *(uint8_t*)0x7fff00201703 = t756;
    *(uint8_t*)0x7fff00201702 = t757;
    *(uint8_t*)0x7fff00201701 = t758;
    *(uint128_t*)0x7fff00201700 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020171f = t752;
    *(uint8_t*)0x7fff0020171e = t753;
    *(uint8_t*)0x7fff0020171d = t754;
    *(uint8_t*)0x7fff0020171c = t755;
    *(uint8_t*)0x7fff0020171b = t756;
    *(uint8_t*)0x7fff0020171a = t757;
    *(uint8_t*)0x7fff00201719 = t758;
    *(uint8_t*)0x7fff00201718 = t759;
    *(uint8_t*)0x7fff00201717 = t752;
    *(uint8_t*)0x7fff00201716 = t753;
    *(uint8_t*)0x7fff00201715 = t754;
    *(uint8_t*)0x7fff00201714 = t755;
    *(uint8_t*)0x7fff00201713 = t756;
    *(uint8_t*)0x7fff00201712 = t757;
    *(uint8_t*)0x7fff00201711 = t758;
    *(uint128_t*)0x7fff00201710 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020172f = t752;
    *(uint8_t*)0x7fff0020172e = t753;
    *(uint8_t*)0x7fff0020172d = t754;
    *(uint8_t*)0x7fff0020172c = t755;
    *(uint8_t*)0x7fff0020172b = t756;
    *(uint8_t*)0x7fff0020172a = t757;
    *(uint8_t*)0x7fff00201729 = t758;
    *(uint8_t*)0x7fff00201728 = t759;
    *(uint8_t*)0x7fff00201727 = t752;
    *(uint8_t*)0x7fff00201726 = t753;
    *(uint8_t*)0x7fff00201725 = t754;
    *(uint8_t*)0x7fff00201724 = t755;
    *(uint8_t*)0x7fff00201723 = t756;
    *(uint8_t*)0x7fff00201722 = t757;
    *(uint8_t*)0x7fff00201721 = t758;
    *(uint128_t*)0x7fff00201720 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020173f = t752;
    *(uint8_t*)0x7fff0020173e = t753;
    *(uint8_t*)0x7fff0020173d = t754;
    *(uint8_t*)0x7fff0020173c = t755;
    *(uint8_t*)0x7fff0020173b = t756;
    *(uint8_t*)0x7fff0020173a = t757;
    *(uint8_t*)0x7fff00201739 = t758;
    *(uint8_t*)0x7fff00201738 = t759;
    *(uint8_t*)0x7fff00201737 = t752;
    *(uint8_t*)0x7fff00201736 = t753;
    *(uint8_t*)0x7fff00201735 = t754;
    *(uint8_t*)0x7fff00201734 = t755;
    *(uint8_t*)0x7fff00201733 = t756;
    *(uint8_t*)0x7fff00201732 = t757;
    *(uint8_t*)0x7fff00201731 = t758;
    *(uint128_t*)0x7fff00201730 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020174f = t752;
    *(uint8_t*)0x7fff0020174e = t753;
    *(uint8_t*)0x7fff0020174d = t754;
    *(uint8_t*)0x7fff0020174c = t755;
    *(uint8_t*)0x7fff0020174b = t756;
    *(uint8_t*)0x7fff0020174a = t757;
    *(uint8_t*)0x7fff00201749 = t758;
    *(uint8_t*)0x7fff00201748 = t759;
    *(uint8_t*)0x7fff00201747 = t752;
    *(uint8_t*)0x7fff00201746 = t753;
    *(uint8_t*)0x7fff00201745 = t754;
    *(uint8_t*)0x7fff00201744 = t755;
    *(uint8_t*)0x7fff00201743 = t756;
    *(uint8_t*)0x7fff00201742 = t757;
    *(uint8_t*)0x7fff00201741 = t758;
    *(uint128_t*)0x7fff00201740 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020175f = t752;
    *(uint8_t*)0x7fff0020175e = t753;
    *(uint8_t*)0x7fff0020175d = t754;
    *(uint8_t*)0x7fff0020175c = t755;
    *(uint8_t*)0x7fff0020175b = t756;
    *(uint8_t*)0x7fff0020175a = t757;
    *(uint8_t*)0x7fff00201759 = t758;
    *(uint8_t*)0x7fff00201758 = t759;
    *(uint8_t*)0x7fff00201757 = t752;
    *(uint8_t*)0x7fff00201756 = t753;
    *(uint8_t*)0x7fff00201755 = t754;
    *(uint8_t*)0x7fff00201754 = t755;
    *(uint8_t*)0x7fff00201753 = t756;
    *(uint8_t*)0x7fff00201752 = t757;
    *(uint8_t*)0x7fff00201751 = t758;
    *(uint128_t*)0x7fff00201750 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t324;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020176f = t752;
    *(uint8_t*)0x7fff0020176e = t753;
    *(uint8_t*)0x7fff0020176d = t754;
    *(uint8_t*)0x7fff0020176c = t755;
    *(uint8_t*)0x7fff0020176b = t756;
    *(uint8_t*)0x7fff0020176a = t757;
    *(uint8_t*)0x7fff00201769 = t758;
    *(uint8_t*)0x7fff00201768 = t759;
    *(uint8_t*)0x7fff00201767 = t752;
    *(uint8_t*)0x7fff00201766 = t753;
    *(uint8_t*)0x7fff00201765 = t754;
    *(uint8_t*)0x7fff00201764 = t755;
    *(uint8_t*)0x7fff00201763 = t756;
    *(uint8_t*)0x7fff00201762 = t757;
    *(uint8_t*)0x7fff00201761 = t758;
    *(uint128_t*)0x7fff00201760 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020177f = t752;
    *(uint8_t*)0x7fff0020177e = t753;
    *(uint8_t*)0x7fff0020177d = t754;
    *(uint8_t*)0x7fff0020177c = t755;
    *(uint8_t*)0x7fff0020177b = t756;
    *(uint8_t*)0x7fff0020177a = t757;
    *(uint8_t*)0x7fff00201779 = t758;
    *(uint8_t*)0x7fff00201778 = t759;
    *(uint8_t*)0x7fff00201777 = t752;
    *(uint8_t*)0x7fff00201776 = t753;
    *(uint8_t*)0x7fff00201775 = t754;
    *(uint8_t*)0x7fff00201774 = t755;
    *(uint8_t*)0x7fff00201773 = t756;
    *(uint8_t*)0x7fff00201772 = t757;
    *(uint8_t*)0x7fff00201771 = t758;
    *(uint128_t*)0x7fff00201770 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020178f = t752;
    *(uint8_t*)0x7fff0020178e = t753;
    *(uint8_t*)0x7fff0020178d = t754;
    *(uint8_t*)0x7fff0020178c = t755;
    *(uint8_t*)0x7fff0020178b = t756;
    *(uint8_t*)0x7fff0020178a = t757;
    *(uint8_t*)0x7fff00201789 = t758;
    *(uint8_t*)0x7fff00201788 = t759;
    *(uint8_t*)0x7fff00201787 = t752;
    *(uint8_t*)0x7fff00201786 = t753;
    *(uint8_t*)0x7fff00201785 = t754;
    *(uint8_t*)0x7fff00201784 = t755;
    *(uint8_t*)0x7fff00201783 = t756;
    *(uint8_t*)0x7fff00201782 = t757;
    *(uint8_t*)0x7fff00201781 = t758;
    *(uint128_t*)0x7fff00201780 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020179f = t752;
    *(uint8_t*)0x7fff0020179e = t753;
    *(uint8_t*)0x7fff0020179d = t754;
    *(uint8_t*)0x7fff0020179c = t755;
    *(uint8_t*)0x7fff0020179b = t756;
    *(uint8_t*)0x7fff0020179a = t757;
    *(uint8_t*)0x7fff00201799 = t758;
    *(uint8_t*)0x7fff00201798 = t759;
    *(uint8_t*)0x7fff00201797 = t752;
    *(uint8_t*)0x7fff00201796 = t753;
    *(uint8_t*)0x7fff00201795 = t754;
    *(uint8_t*)0x7fff00201794 = t755;
    *(uint8_t*)0x7fff00201793 = t756;
    *(uint8_t*)0x7fff00201792 = t757;
    *(uint8_t*)0x7fff00201791 = t758;
    *(uint128_t*)0x7fff00201790 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002017af = t752;
    *(uint8_t*)0x7fff002017ae = t753;
    *(uint8_t*)0x7fff002017ad = t754;
    *(uint8_t*)0x7fff002017ac = t755;
    *(uint8_t*)0x7fff002017ab = t756;
    *(uint8_t*)0x7fff002017aa = t757;
    *(uint8_t*)0x7fff002017a9 = t758;
    *(uint8_t*)0x7fff002017a8 = t759;
    *(uint8_t*)0x7fff002017a7 = t752;
    *(uint8_t*)0x7fff002017a6 = t753;
    *(uint8_t*)0x7fff002017a5 = t754;
    *(uint8_t*)0x7fff002017a4 = t755;
    *(uint8_t*)0x7fff002017a3 = t756;
    *(uint8_t*)0x7fff002017a2 = t757;
    *(uint8_t*)0x7fff002017a1 = t758;
    *(uint128_t*)0x7fff002017a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002017bf = t752;
    *(uint8_t*)0x7fff002017be = t753;
    *(uint8_t*)0x7fff002017bd = t754;
    *(uint8_t*)0x7fff002017bc = t755;
    *(uint8_t*)0x7fff002017bb = t756;
    *(uint8_t*)0x7fff002017ba = t757;
    *(uint8_t*)0x7fff002017b9 = t758;
    *(uint8_t*)0x7fff002017b8 = t759;
    *(uint8_t*)0x7fff002017b7 = t752;
    *(uint8_t*)0x7fff002017b6 = t753;
    *(uint8_t*)0x7fff002017b5 = t754;
    *(uint8_t*)0x7fff002017b4 = t755;
    *(uint8_t*)0x7fff002017b3 = t756;
    *(uint8_t*)0x7fff002017b2 = t757;
    *(uint8_t*)0x7fff002017b1 = t758;
    *(uint128_t*)0x7fff002017b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002017cf = t752;
    *(uint8_t*)0x7fff002017ce = t753;
    *(uint8_t*)0x7fff002017cd = t754;
    *(uint8_t*)0x7fff002017cc = t755;
    *(uint8_t*)0x7fff002017cb = t756;
    *(uint8_t*)0x7fff002017ca = t757;
    *(uint8_t*)0x7fff002017c9 = t758;
    *(uint8_t*)0x7fff002017c8 = t759;
    *(uint8_t*)0x7fff002017c7 = t752;
    *(uint8_t*)0x7fff002017c6 = t753;
    *(uint8_t*)0x7fff002017c5 = t754;
    *(uint8_t*)0x7fff002017c4 = t755;
    *(uint8_t*)0x7fff002017c3 = t756;
    *(uint8_t*)0x7fff002017c2 = t757;
    *(uint8_t*)0x7fff002017c1 = t758;
    *(uint128_t*)0x7fff002017c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002017df = t752;
    *(uint8_t*)0x7fff002017de = t753;
    *(uint8_t*)0x7fff002017dd = t754;
    *(uint8_t*)0x7fff002017dc = t755;
    *(uint8_t*)0x7fff002017db = t756;
    *(uint8_t*)0x7fff002017da = t757;
    *(uint8_t*)0x7fff002017d9 = t758;
    *(uint8_t*)0x7fff002017d8 = t759;
    *(uint8_t*)0x7fff002017d7 = t752;
    *(uint8_t*)0x7fff002017d6 = t753;
    *(uint8_t*)0x7fff002017d5 = t754;
    *(uint8_t*)0x7fff002017d4 = t755;
    *(uint8_t*)0x7fff002017d3 = t756;
    *(uint8_t*)0x7fff002017d2 = t757;
    *(uint8_t*)0x7fff002017d1 = t758;
    *(uint128_t*)0x7fff002017d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t326;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002017ef = t752;
    *(uint8_t*)0x7fff002017ee = t753;
    *(uint8_t*)0x7fff002017ed = t754;
    *(uint8_t*)0x7fff002017ec = t755;
    *(uint8_t*)0x7fff002017eb = t756;
    *(uint8_t*)0x7fff002017ea = t757;
    *(uint8_t*)0x7fff002017e9 = t758;
    *(uint8_t*)0x7fff002017e8 = t759;
    *(uint8_t*)0x7fff002017e7 = t752;
    *(uint8_t*)0x7fff002017e6 = t753;
    *(uint8_t*)0x7fff002017e5 = t754;
    *(uint8_t*)0x7fff002017e4 = t755;
    *(uint8_t*)0x7fff002017e3 = t756;
    *(uint8_t*)0x7fff002017e2 = t757;
    *(uint8_t*)0x7fff002017e1 = t758;
    *(uint128_t*)0x7fff002017e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002017ff = t752;
    *(uint8_t*)0x7fff002017fe = t753;
    *(uint8_t*)0x7fff002017fd = t754;
    *(uint8_t*)0x7fff002017fc = t755;
    *(uint8_t*)0x7fff002017fb = t756;
    *(uint8_t*)0x7fff002017fa = t757;
    *(uint8_t*)0x7fff002017f9 = t758;
    *(uint8_t*)0x7fff002017f8 = t759;
    *(uint8_t*)0x7fff002017f7 = t752;
    *(uint8_t*)0x7fff002017f6 = t753;
    *(uint8_t*)0x7fff002017f5 = t754;
    *(uint8_t*)0x7fff002017f4 = t755;
    *(uint8_t*)0x7fff002017f3 = t756;
    *(uint8_t*)0x7fff002017f2 = t757;
    *(uint8_t*)0x7fff002017f1 = t758;
    *(uint128_t*)0x7fff002017f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020180f = t752;
    *(uint8_t*)0x7fff0020180e = t753;
    *(uint8_t*)0x7fff0020180d = t754;
    *(uint8_t*)0x7fff0020180c = t755;
    *(uint8_t*)0x7fff0020180b = t756;
    *(uint8_t*)0x7fff0020180a = t757;
    *(uint8_t*)0x7fff00201809 = t758;
    *(uint8_t*)0x7fff00201808 = t759;
    *(uint8_t*)0x7fff00201807 = t752;
    *(uint8_t*)0x7fff00201806 = t753;
    *(uint8_t*)0x7fff00201805 = t754;
    *(uint8_t*)0x7fff00201804 = t755;
    *(uint8_t*)0x7fff00201803 = t756;
    *(uint8_t*)0x7fff00201802 = t757;
    *(uint8_t*)0x7fff00201801 = t758;
    *(uint128_t*)0x7fff00201800 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020181f = t752;
    *(uint8_t*)0x7fff0020181e = t753;
    *(uint8_t*)0x7fff0020181d = t754;
    *(uint8_t*)0x7fff0020181c = t755;
    *(uint8_t*)0x7fff0020181b = t756;
    *(uint8_t*)0x7fff0020181a = t757;
    *(uint8_t*)0x7fff00201819 = t758;
    *(uint8_t*)0x7fff00201818 = t759;
    *(uint8_t*)0x7fff00201817 = t752;
    *(uint8_t*)0x7fff00201816 = t753;
    *(uint8_t*)0x7fff00201815 = t754;
    *(uint8_t*)0x7fff00201814 = t755;
    *(uint8_t*)0x7fff00201813 = t756;
    *(uint8_t*)0x7fff00201812 = t757;
    *(uint8_t*)0x7fff00201811 = t758;
    *(uint128_t*)0x7fff00201810 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020182f = t752;
    *(uint8_t*)0x7fff0020182e = t753;
    *(uint8_t*)0x7fff0020182d = t754;
    *(uint8_t*)0x7fff0020182c = t755;
    *(uint8_t*)0x7fff0020182b = t756;
    *(uint8_t*)0x7fff0020182a = t757;
    *(uint8_t*)0x7fff00201829 = t758;
    *(uint8_t*)0x7fff00201828 = t759;
    *(uint8_t*)0x7fff00201827 = t752;
    *(uint8_t*)0x7fff00201826 = t753;
    *(uint8_t*)0x7fff00201825 = t754;
    *(uint8_t*)0x7fff00201824 = t755;
    *(uint8_t*)0x7fff00201823 = t756;
    *(uint8_t*)0x7fff00201822 = t757;
    *(uint8_t*)0x7fff00201821 = t758;
    *(uint128_t*)0x7fff00201820 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020183f = t752;
    *(uint8_t*)0x7fff0020183e = t753;
    *(uint8_t*)0x7fff0020183d = t754;
    *(uint8_t*)0x7fff0020183c = t755;
    *(uint8_t*)0x7fff0020183b = t756;
    *(uint8_t*)0x7fff0020183a = t757;
    *(uint8_t*)0x7fff00201839 = t758;
    *(uint8_t*)0x7fff00201838 = t759;
    *(uint8_t*)0x7fff00201837 = t752;
    *(uint8_t*)0x7fff00201836 = t753;
    *(uint8_t*)0x7fff00201835 = t754;
    *(uint8_t*)0x7fff00201834 = t755;
    *(uint8_t*)0x7fff00201833 = t756;
    *(uint8_t*)0x7fff00201832 = t757;
    *(uint8_t*)0x7fff00201831 = t758;
    *(uint128_t*)0x7fff00201830 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020184f = t752;
    *(uint8_t*)0x7fff0020184e = t753;
    *(uint8_t*)0x7fff0020184d = t754;
    *(uint8_t*)0x7fff0020184c = t755;
    *(uint8_t*)0x7fff0020184b = t756;
    *(uint8_t*)0x7fff0020184a = t757;
    *(uint8_t*)0x7fff00201849 = t758;
    *(uint8_t*)0x7fff00201848 = t759;
    *(uint8_t*)0x7fff00201847 = t752;
    *(uint8_t*)0x7fff00201846 = t753;
    *(uint8_t*)0x7fff00201845 = t754;
    *(uint8_t*)0x7fff00201844 = t755;
    *(uint8_t*)0x7fff00201843 = t756;
    *(uint8_t*)0x7fff00201842 = t757;
    *(uint8_t*)0x7fff00201841 = t758;
    *(uint128_t*)0x7fff00201840 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020185f = t752;
    *(uint8_t*)0x7fff0020185e = t753;
    *(uint8_t*)0x7fff0020185d = t754;
    *(uint8_t*)0x7fff0020185c = t755;
    *(uint8_t*)0x7fff0020185b = t756;
    *(uint8_t*)0x7fff0020185a = t757;
    *(uint8_t*)0x7fff00201859 = t758;
    *(uint8_t*)0x7fff00201858 = t759;
    *(uint8_t*)0x7fff00201857 = t752;
    *(uint8_t*)0x7fff00201856 = t753;
    *(uint8_t*)0x7fff00201855 = t754;
    *(uint8_t*)0x7fff00201854 = t755;
    *(uint8_t*)0x7fff00201853 = t756;
    *(uint8_t*)0x7fff00201852 = t757;
    *(uint8_t*)0x7fff00201851 = t758;
    *(uint128_t*)0x7fff00201850 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t328;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020186f = t752;
    *(uint8_t*)0x7fff0020186e = t753;
    *(uint8_t*)0x7fff0020186d = t754;
    *(uint8_t*)0x7fff0020186c = t755;
    *(uint8_t*)0x7fff0020186b = t756;
    *(uint8_t*)0x7fff0020186a = t757;
    *(uint8_t*)0x7fff00201869 = t758;
    *(uint8_t*)0x7fff00201868 = t759;
    *(uint8_t*)0x7fff00201867 = t752;
    *(uint8_t*)0x7fff00201866 = t753;
    *(uint8_t*)0x7fff00201865 = t754;
    *(uint8_t*)0x7fff00201864 = t755;
    *(uint8_t*)0x7fff00201863 = t756;
    *(uint8_t*)0x7fff00201862 = t757;
    *(uint8_t*)0x7fff00201861 = t758;
    *(uint128_t*)0x7fff00201860 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020187f = t752;
    *(uint8_t*)0x7fff0020187e = t753;
    *(uint8_t*)0x7fff0020187d = t754;
    *(uint8_t*)0x7fff0020187c = t755;
    *(uint8_t*)0x7fff0020187b = t756;
    *(uint8_t*)0x7fff0020187a = t757;
    *(uint8_t*)0x7fff00201879 = t758;
    *(uint8_t*)0x7fff00201878 = t759;
    *(uint8_t*)0x7fff00201877 = t752;
    *(uint8_t*)0x7fff00201876 = t753;
    *(uint8_t*)0x7fff00201875 = t754;
    *(uint8_t*)0x7fff00201874 = t755;
    *(uint8_t*)0x7fff00201873 = t756;
    *(uint8_t*)0x7fff00201872 = t757;
    *(uint8_t*)0x7fff00201871 = t758;
    *(uint128_t*)0x7fff00201870 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020188f = t752;
    *(uint8_t*)0x7fff0020188e = t753;
    *(uint8_t*)0x7fff0020188d = t754;
    *(uint8_t*)0x7fff0020188c = t755;
    *(uint8_t*)0x7fff0020188b = t756;
    *(uint8_t*)0x7fff0020188a = t757;
    *(uint8_t*)0x7fff00201889 = t758;
    *(uint8_t*)0x7fff00201888 = t759;
    *(uint8_t*)0x7fff00201887 = t752;
    *(uint8_t*)0x7fff00201886 = t753;
    *(uint8_t*)0x7fff00201885 = t754;
    *(uint8_t*)0x7fff00201884 = t755;
    *(uint8_t*)0x7fff00201883 = t756;
    *(uint8_t*)0x7fff00201882 = t757;
    *(uint8_t*)0x7fff00201881 = t758;
    *(uint128_t*)0x7fff00201880 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020189f = t752;
    *(uint8_t*)0x7fff0020189e = t753;
    *(uint8_t*)0x7fff0020189d = t754;
    *(uint8_t*)0x7fff0020189c = t755;
    *(uint8_t*)0x7fff0020189b = t756;
    *(uint8_t*)0x7fff0020189a = t757;
    *(uint8_t*)0x7fff00201899 = t758;
    *(uint8_t*)0x7fff00201898 = t759;
    *(uint8_t*)0x7fff00201897 = t752;
    *(uint8_t*)0x7fff00201896 = t753;
    *(uint8_t*)0x7fff00201895 = t754;
    *(uint8_t*)0x7fff00201894 = t755;
    *(uint8_t*)0x7fff00201893 = t756;
    *(uint8_t*)0x7fff00201892 = t757;
    *(uint8_t*)0x7fff00201891 = t758;
    *(uint128_t*)0x7fff00201890 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002018af = t752;
    *(uint8_t*)0x7fff002018ae = t753;
    *(uint8_t*)0x7fff002018ad = t754;
    *(uint8_t*)0x7fff002018ac = t755;
    *(uint8_t*)0x7fff002018ab = t756;
    *(uint8_t*)0x7fff002018aa = t757;
    *(uint8_t*)0x7fff002018a9 = t758;
    *(uint8_t*)0x7fff002018a8 = t759;
    *(uint8_t*)0x7fff002018a7 = t752;
    *(uint8_t*)0x7fff002018a6 = t753;
    *(uint8_t*)0x7fff002018a5 = t754;
    *(uint8_t*)0x7fff002018a4 = t755;
    *(uint8_t*)0x7fff002018a3 = t756;
    *(uint8_t*)0x7fff002018a2 = t757;
    *(uint8_t*)0x7fff002018a1 = t758;
    *(uint128_t*)0x7fff002018a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002018bf = t752;
    *(uint8_t*)0x7fff002018be = t753;
    *(uint8_t*)0x7fff002018bd = t754;
    *(uint8_t*)0x7fff002018bc = t755;
    *(uint8_t*)0x7fff002018bb = t756;
    *(uint8_t*)0x7fff002018ba = t757;
    *(uint8_t*)0x7fff002018b9 = t758;
    *(uint8_t*)0x7fff002018b8 = t759;
    *(uint8_t*)0x7fff002018b7 = t752;
    *(uint8_t*)0x7fff002018b6 = t753;
    *(uint8_t*)0x7fff002018b5 = t754;
    *(uint8_t*)0x7fff002018b4 = t755;
    *(uint8_t*)0x7fff002018b3 = t756;
    *(uint8_t*)0x7fff002018b2 = t757;
    *(uint8_t*)0x7fff002018b1 = t758;
    *(uint128_t*)0x7fff002018b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002018cf = t752;
    *(uint8_t*)0x7fff002018ce = t753;
    *(uint8_t*)0x7fff002018cd = t754;
    *(uint8_t*)0x7fff002018cc = t755;
    *(uint8_t*)0x7fff002018cb = t756;
    *(uint8_t*)0x7fff002018ca = t757;
    *(uint8_t*)0x7fff002018c9 = t758;
    *(uint8_t*)0x7fff002018c8 = t759;
    *(uint8_t*)0x7fff002018c7 = t752;
    *(uint8_t*)0x7fff002018c6 = t753;
    *(uint8_t*)0x7fff002018c5 = t754;
    *(uint8_t*)0x7fff002018c4 = t755;
    *(uint8_t*)0x7fff002018c3 = t756;
    *(uint8_t*)0x7fff002018c2 = t757;
    *(uint8_t*)0x7fff002018c1 = t758;
    *(uint128_t*)0x7fff002018c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002018df = t752;
    *(uint8_t*)0x7fff002018de = t753;
    *(uint8_t*)0x7fff002018dd = t754;
    *(uint8_t*)0x7fff002018dc = t755;
    *(uint8_t*)0x7fff002018db = t756;
    *(uint8_t*)0x7fff002018da = t757;
    *(uint8_t*)0x7fff002018d9 = t758;
    *(uint8_t*)0x7fff002018d8 = t759;
    *(uint8_t*)0x7fff002018d7 = t752;
    *(uint8_t*)0x7fff002018d6 = t753;
    *(uint8_t*)0x7fff002018d5 = t754;
    *(uint8_t*)0x7fff002018d4 = t755;
    *(uint8_t*)0x7fff002018d3 = t756;
    *(uint8_t*)0x7fff002018d2 = t757;
    *(uint8_t*)0x7fff002018d1 = t758;
    *(uint128_t*)0x7fff002018d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t330;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002018ef = t752;
    *(uint8_t*)0x7fff002018ee = t753;
    *(uint8_t*)0x7fff002018ed = t754;
    *(uint8_t*)0x7fff002018ec = t755;
    *(uint8_t*)0x7fff002018eb = t756;
    *(uint8_t*)0x7fff002018ea = t757;
    *(uint8_t*)0x7fff002018e9 = t758;
    *(uint8_t*)0x7fff002018e8 = t759;
    *(uint8_t*)0x7fff002018e7 = t752;
    *(uint8_t*)0x7fff002018e6 = t753;
    *(uint8_t*)0x7fff002018e5 = t754;
    *(uint8_t*)0x7fff002018e4 = t755;
    *(uint8_t*)0x7fff002018e3 = t756;
    *(uint8_t*)0x7fff002018e2 = t757;
    *(uint8_t*)0x7fff002018e1 = t758;
    *(uint128_t*)0x7fff002018e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002018ff = t752;
    *(uint8_t*)0x7fff002018fe = t753;
    *(uint8_t*)0x7fff002018fd = t754;
    *(uint8_t*)0x7fff002018fc = t755;
    *(uint8_t*)0x7fff002018fb = t756;
    *(uint8_t*)0x7fff002018fa = t757;
    *(uint8_t*)0x7fff002018f9 = t758;
    *(uint8_t*)0x7fff002018f8 = t759;
    *(uint8_t*)0x7fff002018f7 = t752;
    *(uint8_t*)0x7fff002018f6 = t753;
    *(uint8_t*)0x7fff002018f5 = t754;
    *(uint8_t*)0x7fff002018f4 = t755;
    *(uint8_t*)0x7fff002018f3 = t756;
    *(uint8_t*)0x7fff002018f2 = t757;
    *(uint8_t*)0x7fff002018f1 = t758;
    *(uint128_t*)0x7fff002018f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020190f = t752;
    *(uint8_t*)0x7fff0020190e = t753;
    *(uint8_t*)0x7fff0020190d = t754;
    *(uint8_t*)0x7fff0020190c = t755;
    *(uint8_t*)0x7fff0020190b = t756;
    *(uint8_t*)0x7fff0020190a = t757;
    *(uint8_t*)0x7fff00201909 = t758;
    *(uint8_t*)0x7fff00201908 = t759;
    *(uint8_t*)0x7fff00201907 = t752;
    *(uint8_t*)0x7fff00201906 = t753;
    *(uint8_t*)0x7fff00201905 = t754;
    *(uint8_t*)0x7fff00201904 = t755;
    *(uint8_t*)0x7fff00201903 = t756;
    *(uint8_t*)0x7fff00201902 = t757;
    *(uint8_t*)0x7fff00201901 = t758;
    *(uint128_t*)0x7fff00201900 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020191f = t752;
    *(uint8_t*)0x7fff0020191e = t753;
    *(uint8_t*)0x7fff0020191d = t754;
    *(uint8_t*)0x7fff0020191c = t755;
    *(uint8_t*)0x7fff0020191b = t756;
    *(uint8_t*)0x7fff0020191a = t757;
    *(uint8_t*)0x7fff00201919 = t758;
    *(uint8_t*)0x7fff00201918 = t759;
    *(uint8_t*)0x7fff00201917 = t752;
    *(uint8_t*)0x7fff00201916 = t753;
    *(uint8_t*)0x7fff00201915 = t754;
    *(uint8_t*)0x7fff00201914 = t755;
    *(uint8_t*)0x7fff00201913 = t756;
    *(uint8_t*)0x7fff00201912 = t757;
    *(uint8_t*)0x7fff00201911 = t758;
    *(uint128_t*)0x7fff00201910 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020192f = t752;
    *(uint8_t*)0x7fff0020192e = t753;
    *(uint8_t*)0x7fff0020192d = t754;
    *(uint8_t*)0x7fff0020192c = t755;
    *(uint8_t*)0x7fff0020192b = t756;
    *(uint8_t*)0x7fff0020192a = t757;
    *(uint8_t*)0x7fff00201929 = t758;
    *(uint8_t*)0x7fff00201928 = t759;
    *(uint8_t*)0x7fff00201927 = t752;
    *(uint8_t*)0x7fff00201926 = t753;
    *(uint8_t*)0x7fff00201925 = t754;
    *(uint8_t*)0x7fff00201924 = t755;
    *(uint8_t*)0x7fff00201923 = t756;
    *(uint8_t*)0x7fff00201922 = t757;
    *(uint8_t*)0x7fff00201921 = t758;
    *(uint128_t*)0x7fff00201920 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020193f = t752;
    *(uint8_t*)0x7fff0020193e = t753;
    *(uint8_t*)0x7fff0020193d = t754;
    *(uint8_t*)0x7fff0020193c = t755;
    *(uint8_t*)0x7fff0020193b = t756;
    *(uint8_t*)0x7fff0020193a = t757;
    *(uint8_t*)0x7fff00201939 = t758;
    *(uint8_t*)0x7fff00201938 = t759;
    *(uint8_t*)0x7fff00201937 = t752;
    *(uint8_t*)0x7fff00201936 = t753;
    *(uint8_t*)0x7fff00201935 = t754;
    *(uint8_t*)0x7fff00201934 = t755;
    *(uint8_t*)0x7fff00201933 = t756;
    *(uint8_t*)0x7fff00201932 = t757;
    *(uint8_t*)0x7fff00201931 = t758;
    *(uint128_t*)0x7fff00201930 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020194f = t752;
    *(uint8_t*)0x7fff0020194e = t753;
    *(uint8_t*)0x7fff0020194d = t754;
    *(uint8_t*)0x7fff0020194c = t755;
    *(uint8_t*)0x7fff0020194b = t756;
    *(uint8_t*)0x7fff0020194a = t757;
    *(uint8_t*)0x7fff00201949 = t758;
    *(uint8_t*)0x7fff00201948 = t759;
    *(uint8_t*)0x7fff00201947 = t752;
    *(uint8_t*)0x7fff00201946 = t753;
    *(uint8_t*)0x7fff00201945 = t754;
    *(uint8_t*)0x7fff00201944 = t755;
    *(uint8_t*)0x7fff00201943 = t756;
    *(uint8_t*)0x7fff00201942 = t757;
    *(uint8_t*)0x7fff00201941 = t758;
    *(uint128_t*)0x7fff00201940 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020195f = t752;
    *(uint8_t*)0x7fff0020195e = t753;
    *(uint8_t*)0x7fff0020195d = t754;
    *(uint8_t*)0x7fff0020195c = t755;
    *(uint8_t*)0x7fff0020195b = t756;
    *(uint8_t*)0x7fff0020195a = t757;
    *(uint8_t*)0x7fff00201959 = t758;
    *(uint8_t*)0x7fff00201958 = t759;
    *(uint8_t*)0x7fff00201957 = t752;
    *(uint8_t*)0x7fff00201956 = t753;
    *(uint8_t*)0x7fff00201955 = t754;
    *(uint8_t*)0x7fff00201954 = t755;
    *(uint8_t*)0x7fff00201953 = t756;
    *(uint8_t*)0x7fff00201952 = t757;
    *(uint8_t*)0x7fff00201951 = t758;
    *(uint128_t*)0x7fff00201950 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t332;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020196f = t752;
    *(uint8_t*)0x7fff0020196e = t753;
    *(uint8_t*)0x7fff0020196d = t754;
    *(uint8_t*)0x7fff0020196c = t755;
    *(uint8_t*)0x7fff0020196b = t756;
    *(uint8_t*)0x7fff0020196a = t757;
    *(uint8_t*)0x7fff00201969 = t758;
    *(uint8_t*)0x7fff00201968 = t759;
    *(uint8_t*)0x7fff00201967 = t752;
    *(uint8_t*)0x7fff00201966 = t753;
    *(uint8_t*)0x7fff00201965 = t754;
    *(uint8_t*)0x7fff00201964 = t755;
    *(uint8_t*)0x7fff00201963 = t756;
    *(uint8_t*)0x7fff00201962 = t757;
    *(uint8_t*)0x7fff00201961 = t758;
    *(uint128_t*)0x7fff00201960 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020197f = t752;
    *(uint8_t*)0x7fff0020197e = t753;
    *(uint8_t*)0x7fff0020197d = t754;
    *(uint8_t*)0x7fff0020197c = t755;
    *(uint8_t*)0x7fff0020197b = t756;
    *(uint8_t*)0x7fff0020197a = t757;
    *(uint8_t*)0x7fff00201979 = t758;
    *(uint8_t*)0x7fff00201978 = t759;
    *(uint8_t*)0x7fff00201977 = t752;
    *(uint8_t*)0x7fff00201976 = t753;
    *(uint8_t*)0x7fff00201975 = t754;
    *(uint8_t*)0x7fff00201974 = t755;
    *(uint8_t*)0x7fff00201973 = t756;
    *(uint8_t*)0x7fff00201972 = t757;
    *(uint8_t*)0x7fff00201971 = t758;
    *(uint128_t*)0x7fff00201970 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020198f = t752;
    *(uint8_t*)0x7fff0020198e = t753;
    *(uint8_t*)0x7fff0020198d = t754;
    *(uint8_t*)0x7fff0020198c = t755;
    *(uint8_t*)0x7fff0020198b = t756;
    *(uint8_t*)0x7fff0020198a = t757;
    *(uint8_t*)0x7fff00201989 = t758;
    *(uint8_t*)0x7fff00201988 = t759;
    *(uint8_t*)0x7fff00201987 = t752;
    *(uint8_t*)0x7fff00201986 = t753;
    *(uint8_t*)0x7fff00201985 = t754;
    *(uint8_t*)0x7fff00201984 = t755;
    *(uint8_t*)0x7fff00201983 = t756;
    *(uint8_t*)0x7fff00201982 = t757;
    *(uint8_t*)0x7fff00201981 = t758;
    *(uint128_t*)0x7fff00201980 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020199f = t752;
    *(uint8_t*)0x7fff0020199e = t753;
    *(uint8_t*)0x7fff0020199d = t754;
    *(uint8_t*)0x7fff0020199c = t755;
    *(uint8_t*)0x7fff0020199b = t756;
    *(uint8_t*)0x7fff0020199a = t757;
    *(uint8_t*)0x7fff00201999 = t758;
    *(uint8_t*)0x7fff00201998 = t759;
    *(uint8_t*)0x7fff00201997 = t752;
    *(uint8_t*)0x7fff00201996 = t753;
    *(uint8_t*)0x7fff00201995 = t754;
    *(uint8_t*)0x7fff00201994 = t755;
    *(uint8_t*)0x7fff00201993 = t756;
    *(uint8_t*)0x7fff00201992 = t757;
    *(uint8_t*)0x7fff00201991 = t758;
    *(uint128_t*)0x7fff00201990 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002019af = t752;
    *(uint8_t*)0x7fff002019ae = t753;
    *(uint8_t*)0x7fff002019ad = t754;
    *(uint8_t*)0x7fff002019ac = t755;
    *(uint8_t*)0x7fff002019ab = t756;
    *(uint8_t*)0x7fff002019aa = t757;
    *(uint8_t*)0x7fff002019a9 = t758;
    *(uint8_t*)0x7fff002019a8 = t759;
    *(uint8_t*)0x7fff002019a7 = t752;
    *(uint8_t*)0x7fff002019a6 = t753;
    *(uint8_t*)0x7fff002019a5 = t754;
    *(uint8_t*)0x7fff002019a4 = t755;
    *(uint8_t*)0x7fff002019a3 = t756;
    *(uint8_t*)0x7fff002019a2 = t757;
    *(uint8_t*)0x7fff002019a1 = t758;
    *(uint128_t*)0x7fff002019a0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002019bf = t752;
    *(uint8_t*)0x7fff002019be = t753;
    *(uint8_t*)0x7fff002019bd = t754;
    *(uint8_t*)0x7fff002019bc = t755;
    *(uint8_t*)0x7fff002019bb = t756;
    *(uint8_t*)0x7fff002019ba = t757;
    *(uint8_t*)0x7fff002019b9 = t758;
    *(uint8_t*)0x7fff002019b8 = t759;
    *(uint8_t*)0x7fff002019b7 = t752;
    *(uint8_t*)0x7fff002019b6 = t753;
    *(uint8_t*)0x7fff002019b5 = t754;
    *(uint8_t*)0x7fff002019b4 = t755;
    *(uint8_t*)0x7fff002019b3 = t756;
    *(uint8_t*)0x7fff002019b2 = t757;
    *(uint8_t*)0x7fff002019b1 = t758;
    *(uint128_t*)0x7fff002019b0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff002019cf = t752;
    *(uint8_t*)0x7fff002019ce = t753;
    *(uint8_t*)0x7fff002019cd = t754;
    *(uint8_t*)0x7fff002019cc = t755;
    *(uint8_t*)0x7fff002019cb = t756;
    *(uint8_t*)0x7fff002019ca = t757;
    *(uint8_t*)0x7fff002019c9 = t758;
    *(uint8_t*)0x7fff002019c8 = t759;
    *(uint8_t*)0x7fff002019c7 = t752;
    *(uint8_t*)0x7fff002019c6 = t753;
    *(uint8_t*)0x7fff002019c5 = t754;
    *(uint8_t*)0x7fff002019c4 = t755;
    *(uint8_t*)0x7fff002019c3 = t756;
    *(uint8_t*)0x7fff002019c2 = t757;
    *(uint8_t*)0x7fff002019c1 = t758;
    *(uint128_t*)0x7fff002019c0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff002019df = t752;
    *(uint8_t*)0x7fff002019de = t753;
    *(uint8_t*)0x7fff002019dd = t754;
    *(uint8_t*)0x7fff002019dc = t755;
    *(uint8_t*)0x7fff002019db = t756;
    *(uint8_t*)0x7fff002019da = t757;
    *(uint8_t*)0x7fff002019d9 = t758;
    *(uint8_t*)0x7fff002019d8 = t759;
    *(uint8_t*)0x7fff002019d7 = t752;
    *(uint8_t*)0x7fff002019d6 = t753;
    *(uint8_t*)0x7fff002019d5 = t754;
    *(uint8_t*)0x7fff002019d4 = t755;
    *(uint8_t*)0x7fff002019d3 = t756;
    *(uint8_t*)0x7fff002019d2 = t757;
    *(uint8_t*)0x7fff002019d1 = t758;
    *(uint128_t*)0x7fff002019d0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t334;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002019ef = t752;
    *(uint8_t*)0x7fff002019ee = t753;
    *(uint8_t*)0x7fff002019ed = t754;
    *(uint8_t*)0x7fff002019ec = t755;
    *(uint8_t*)0x7fff002019eb = t756;
    *(uint8_t*)0x7fff002019ea = t757;
    *(uint8_t*)0x7fff002019e9 = t758;
    *(uint8_t*)0x7fff002019e8 = t759;
    *(uint8_t*)0x7fff002019e7 = t752;
    *(uint8_t*)0x7fff002019e6 = t753;
    *(uint8_t*)0x7fff002019e5 = t754;
    *(uint8_t*)0x7fff002019e4 = t755;
    *(uint8_t*)0x7fff002019e3 = t756;
    *(uint8_t*)0x7fff002019e2 = t757;
    *(uint8_t*)0x7fff002019e1 = t758;
    *(uint128_t*)0x7fff002019e0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002019ff = t752;
    *(uint8_t*)0x7fff002019fe = t753;
    *(uint8_t*)0x7fff002019fd = t754;
    *(uint8_t*)0x7fff002019fc = t755;
    *(uint8_t*)0x7fff002019fb = t756;
    *(uint8_t*)0x7fff002019fa = t757;
    *(uint8_t*)0x7fff002019f9 = t758;
    *(uint8_t*)0x7fff002019f8 = t759;
    *(uint8_t*)0x7fff002019f7 = t752;
    *(uint8_t*)0x7fff002019f6 = t753;
    *(uint8_t*)0x7fff002019f5 = t754;
    *(uint8_t*)0x7fff002019f4 = t755;
    *(uint8_t*)0x7fff002019f3 = t756;
    *(uint8_t*)0x7fff002019f2 = t757;
    *(uint8_t*)0x7fff002019f1 = t758;
    *(uint128_t*)0x7fff002019f0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201a0f = t752;
    *(uint8_t*)0x7fff00201a0e = t753;
    *(uint8_t*)0x7fff00201a0d = t754;
    *(uint8_t*)0x7fff00201a0c = t755;
    *(uint8_t*)0x7fff00201a0b = t756;
    *(uint8_t*)0x7fff00201a0a = t757;
    *(uint8_t*)0x7fff00201a09 = t758;
    *(uint8_t*)0x7fff00201a08 = t759;
    *(uint8_t*)0x7fff00201a07 = t752;
    *(uint8_t*)0x7fff00201a06 = t753;
    *(uint8_t*)0x7fff00201a05 = t754;
    *(uint8_t*)0x7fff00201a04 = t755;
    *(uint8_t*)0x7fff00201a03 = t756;
    *(uint8_t*)0x7fff00201a02 = t757;
    *(uint8_t*)0x7fff00201a01 = t758;
    *(uint128_t*)0x7fff00201a00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201a1f = t752;
    *(uint8_t*)0x7fff00201a1e = t753;
    *(uint8_t*)0x7fff00201a1d = t754;
    *(uint8_t*)0x7fff00201a1c = t755;
    *(uint8_t*)0x7fff00201a1b = t756;
    *(uint8_t*)0x7fff00201a1a = t757;
    *(uint8_t*)0x7fff00201a19 = t758;
    *(uint8_t*)0x7fff00201a18 = t759;
    *(uint8_t*)0x7fff00201a17 = t752;
    *(uint8_t*)0x7fff00201a16 = t753;
    *(uint8_t*)0x7fff00201a15 = t754;
    *(uint8_t*)0x7fff00201a14 = t755;
    *(uint8_t*)0x7fff00201a13 = t756;
    *(uint8_t*)0x7fff00201a12 = t757;
    *(uint8_t*)0x7fff00201a11 = t758;
    *(uint128_t*)0x7fff00201a10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201a2f = t752;
    *(uint8_t*)0x7fff00201a2e = t753;
    *(uint8_t*)0x7fff00201a2d = t754;
    *(uint8_t*)0x7fff00201a2c = t755;
    *(uint8_t*)0x7fff00201a2b = t756;
    *(uint8_t*)0x7fff00201a2a = t757;
    *(uint8_t*)0x7fff00201a29 = t758;
    *(uint8_t*)0x7fff00201a28 = t759;
    *(uint8_t*)0x7fff00201a27 = t752;
    *(uint8_t*)0x7fff00201a26 = t753;
    *(uint8_t*)0x7fff00201a25 = t754;
    *(uint8_t*)0x7fff00201a24 = t755;
    *(uint8_t*)0x7fff00201a23 = t756;
    *(uint8_t*)0x7fff00201a22 = t757;
    *(uint8_t*)0x7fff00201a21 = t758;
    *(uint128_t*)0x7fff00201a20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201a3f = t752;
    *(uint8_t*)0x7fff00201a3e = t753;
    *(uint8_t*)0x7fff00201a3d = t754;
    *(uint8_t*)0x7fff00201a3c = t755;
    *(uint8_t*)0x7fff00201a3b = t756;
    *(uint8_t*)0x7fff00201a3a = t757;
    *(uint8_t*)0x7fff00201a39 = t758;
    *(uint8_t*)0x7fff00201a38 = t759;
    *(uint8_t*)0x7fff00201a37 = t752;
    *(uint8_t*)0x7fff00201a36 = t753;
    *(uint8_t*)0x7fff00201a35 = t754;
    *(uint8_t*)0x7fff00201a34 = t755;
    *(uint8_t*)0x7fff00201a33 = t756;
    *(uint8_t*)0x7fff00201a32 = t757;
    *(uint8_t*)0x7fff00201a31 = t758;
    *(uint128_t*)0x7fff00201a30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201a4f = t752;
    *(uint8_t*)0x7fff00201a4e = t753;
    *(uint8_t*)0x7fff00201a4d = t754;
    *(uint8_t*)0x7fff00201a4c = t755;
    *(uint8_t*)0x7fff00201a4b = t756;
    *(uint8_t*)0x7fff00201a4a = t757;
    *(uint8_t*)0x7fff00201a49 = t758;
    *(uint8_t*)0x7fff00201a48 = t759;
    *(uint8_t*)0x7fff00201a47 = t752;
    *(uint8_t*)0x7fff00201a46 = t753;
    *(uint8_t*)0x7fff00201a45 = t754;
    *(uint8_t*)0x7fff00201a44 = t755;
    *(uint8_t*)0x7fff00201a43 = t756;
    *(uint8_t*)0x7fff00201a42 = t757;
    *(uint8_t*)0x7fff00201a41 = t758;
    *(uint128_t*)0x7fff00201a40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201a5f = t752;
    *(uint8_t*)0x7fff00201a5e = t753;
    *(uint8_t*)0x7fff00201a5d = t754;
    *(uint8_t*)0x7fff00201a5c = t755;
    *(uint8_t*)0x7fff00201a5b = t756;
    *(uint8_t*)0x7fff00201a5a = t757;
    *(uint8_t*)0x7fff00201a59 = t758;
    *(uint8_t*)0x7fff00201a58 = t759;
    *(uint8_t*)0x7fff00201a57 = t752;
    *(uint8_t*)0x7fff00201a56 = t753;
    *(uint8_t*)0x7fff00201a55 = t754;
    *(uint8_t*)0x7fff00201a54 = t755;
    *(uint8_t*)0x7fff00201a53 = t756;
    *(uint8_t*)0x7fff00201a52 = t757;
    *(uint8_t*)0x7fff00201a51 = t758;
    *(uint128_t*)0x7fff00201a50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t336;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201a6f = t752;
    *(uint8_t*)0x7fff00201a6e = t753;
    *(uint8_t*)0x7fff00201a6d = t754;
    *(uint8_t*)0x7fff00201a6c = t755;
    *(uint8_t*)0x7fff00201a6b = t756;
    *(uint8_t*)0x7fff00201a6a = t757;
    *(uint8_t*)0x7fff00201a69 = t758;
    *(uint8_t*)0x7fff00201a68 = t759;
    *(uint8_t*)0x7fff00201a67 = t752;
    *(uint8_t*)0x7fff00201a66 = t753;
    *(uint8_t*)0x7fff00201a65 = t754;
    *(uint8_t*)0x7fff00201a64 = t755;
    *(uint8_t*)0x7fff00201a63 = t756;
    *(uint8_t*)0x7fff00201a62 = t757;
    *(uint8_t*)0x7fff00201a61 = t758;
    *(uint128_t*)0x7fff00201a60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201a7f = t752;
    *(uint8_t*)0x7fff00201a7e = t753;
    *(uint8_t*)0x7fff00201a7d = t754;
    *(uint8_t*)0x7fff00201a7c = t755;
    *(uint8_t*)0x7fff00201a7b = t756;
    *(uint8_t*)0x7fff00201a7a = t757;
    *(uint8_t*)0x7fff00201a79 = t758;
    *(uint8_t*)0x7fff00201a78 = t759;
    *(uint8_t*)0x7fff00201a77 = t752;
    *(uint8_t*)0x7fff00201a76 = t753;
    *(uint8_t*)0x7fff00201a75 = t754;
    *(uint8_t*)0x7fff00201a74 = t755;
    *(uint8_t*)0x7fff00201a73 = t756;
    *(uint8_t*)0x7fff00201a72 = t757;
    *(uint8_t*)0x7fff00201a71 = t758;
    *(uint128_t*)0x7fff00201a70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201a8f = t752;
    *(uint8_t*)0x7fff00201a8e = t753;
    *(uint8_t*)0x7fff00201a8d = t754;
    *(uint8_t*)0x7fff00201a8c = t755;
    *(uint8_t*)0x7fff00201a8b = t756;
    *(uint8_t*)0x7fff00201a8a = t757;
    *(uint8_t*)0x7fff00201a89 = t758;
    *(uint8_t*)0x7fff00201a88 = t759;
    *(uint8_t*)0x7fff00201a87 = t752;
    *(uint8_t*)0x7fff00201a86 = t753;
    *(uint8_t*)0x7fff00201a85 = t754;
    *(uint8_t*)0x7fff00201a84 = t755;
    *(uint8_t*)0x7fff00201a83 = t756;
    *(uint8_t*)0x7fff00201a82 = t757;
    *(uint8_t*)0x7fff00201a81 = t758;
    *(uint128_t*)0x7fff00201a80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201a9f = t752;
    *(uint8_t*)0x7fff00201a9e = t753;
    *(uint8_t*)0x7fff00201a9d = t754;
    *(uint8_t*)0x7fff00201a9c = t755;
    *(uint8_t*)0x7fff00201a9b = t756;
    *(uint8_t*)0x7fff00201a9a = t757;
    *(uint8_t*)0x7fff00201a99 = t758;
    *(uint8_t*)0x7fff00201a98 = t759;
    *(uint8_t*)0x7fff00201a97 = t752;
    *(uint8_t*)0x7fff00201a96 = t753;
    *(uint8_t*)0x7fff00201a95 = t754;
    *(uint8_t*)0x7fff00201a94 = t755;
    *(uint8_t*)0x7fff00201a93 = t756;
    *(uint8_t*)0x7fff00201a92 = t757;
    *(uint8_t*)0x7fff00201a91 = t758;
    *(uint128_t*)0x7fff00201a90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201aaf = t752;
    *(uint8_t*)0x7fff00201aae = t753;
    *(uint8_t*)0x7fff00201aad = t754;
    *(uint8_t*)0x7fff00201aac = t755;
    *(uint8_t*)0x7fff00201aab = t756;
    *(uint8_t*)0x7fff00201aaa = t757;
    *(uint8_t*)0x7fff00201aa9 = t758;
    *(uint8_t*)0x7fff00201aa8 = t759;
    *(uint8_t*)0x7fff00201aa7 = t752;
    *(uint8_t*)0x7fff00201aa6 = t753;
    *(uint8_t*)0x7fff00201aa5 = t754;
    *(uint8_t*)0x7fff00201aa4 = t755;
    *(uint8_t*)0x7fff00201aa3 = t756;
    *(uint8_t*)0x7fff00201aa2 = t757;
    *(uint8_t*)0x7fff00201aa1 = t758;
    *(uint128_t*)0x7fff00201aa0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201abf = t752;
    *(uint8_t*)0x7fff00201abe = t753;
    *(uint8_t*)0x7fff00201abd = t754;
    *(uint8_t*)0x7fff00201abc = t755;
    *(uint8_t*)0x7fff00201abb = t756;
    *(uint8_t*)0x7fff00201aba = t757;
    *(uint8_t*)0x7fff00201ab9 = t758;
    *(uint8_t*)0x7fff00201ab8 = t759;
    *(uint8_t*)0x7fff00201ab7 = t752;
    *(uint8_t*)0x7fff00201ab6 = t753;
    *(uint8_t*)0x7fff00201ab5 = t754;
    *(uint8_t*)0x7fff00201ab4 = t755;
    *(uint8_t*)0x7fff00201ab3 = t756;
    *(uint8_t*)0x7fff00201ab2 = t757;
    *(uint8_t*)0x7fff00201ab1 = t758;
    *(uint128_t*)0x7fff00201ab0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201acf = t752;
    *(uint8_t*)0x7fff00201ace = t753;
    *(uint8_t*)0x7fff00201acd = t754;
    *(uint8_t*)0x7fff00201acc = t755;
    *(uint8_t*)0x7fff00201acb = t756;
    *(uint8_t*)0x7fff00201aca = t757;
    *(uint8_t*)0x7fff00201ac9 = t758;
    *(uint8_t*)0x7fff00201ac8 = t759;
    *(uint8_t*)0x7fff00201ac7 = t752;
    *(uint8_t*)0x7fff00201ac6 = t753;
    *(uint8_t*)0x7fff00201ac5 = t754;
    *(uint8_t*)0x7fff00201ac4 = t755;
    *(uint8_t*)0x7fff00201ac3 = t756;
    *(uint8_t*)0x7fff00201ac2 = t757;
    *(uint8_t*)0x7fff00201ac1 = t758;
    *(uint128_t*)0x7fff00201ac0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201adf = t752;
    *(uint8_t*)0x7fff00201ade = t753;
    *(uint8_t*)0x7fff00201add = t754;
    *(uint8_t*)0x7fff00201adc = t755;
    *(uint8_t*)0x7fff00201adb = t756;
    *(uint8_t*)0x7fff00201ada = t757;
    *(uint8_t*)0x7fff00201ad9 = t758;
    *(uint8_t*)0x7fff00201ad8 = t759;
    *(uint8_t*)0x7fff00201ad7 = t752;
    *(uint8_t*)0x7fff00201ad6 = t753;
    *(uint8_t*)0x7fff00201ad5 = t754;
    *(uint8_t*)0x7fff00201ad4 = t755;
    *(uint8_t*)0x7fff00201ad3 = t756;
    *(uint8_t*)0x7fff00201ad2 = t757;
    *(uint8_t*)0x7fff00201ad1 = t758;
    *(uint128_t*)0x7fff00201ad0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t338;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201aef = t752;
    *(uint8_t*)0x7fff00201aee = t753;
    *(uint8_t*)0x7fff00201aed = t754;
    *(uint8_t*)0x7fff00201aec = t755;
    *(uint8_t*)0x7fff00201aeb = t756;
    *(uint8_t*)0x7fff00201aea = t757;
    *(uint8_t*)0x7fff00201ae9 = t758;
    *(uint8_t*)0x7fff00201ae8 = t759;
    *(uint8_t*)0x7fff00201ae7 = t752;
    *(uint8_t*)0x7fff00201ae6 = t753;
    *(uint8_t*)0x7fff00201ae5 = t754;
    *(uint8_t*)0x7fff00201ae4 = t755;
    *(uint8_t*)0x7fff00201ae3 = t756;
    *(uint8_t*)0x7fff00201ae2 = t757;
    *(uint8_t*)0x7fff00201ae1 = t758;
    *(uint128_t*)0x7fff00201ae0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201aff = t752;
    *(uint8_t*)0x7fff00201afe = t753;
    *(uint8_t*)0x7fff00201afd = t754;
    *(uint8_t*)0x7fff00201afc = t755;
    *(uint8_t*)0x7fff00201afb = t756;
    *(uint8_t*)0x7fff00201afa = t757;
    *(uint8_t*)0x7fff00201af9 = t758;
    *(uint8_t*)0x7fff00201af8 = t759;
    *(uint8_t*)0x7fff00201af7 = t752;
    *(uint8_t*)0x7fff00201af6 = t753;
    *(uint8_t*)0x7fff00201af5 = t754;
    *(uint8_t*)0x7fff00201af4 = t755;
    *(uint8_t*)0x7fff00201af3 = t756;
    *(uint8_t*)0x7fff00201af2 = t757;
    *(uint8_t*)0x7fff00201af1 = t758;
    *(uint128_t*)0x7fff00201af0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201b0f = t752;
    *(uint8_t*)0x7fff00201b0e = t753;
    *(uint8_t*)0x7fff00201b0d = t754;
    *(uint8_t*)0x7fff00201b0c = t755;
    *(uint8_t*)0x7fff00201b0b = t756;
    *(uint8_t*)0x7fff00201b0a = t757;
    *(uint8_t*)0x7fff00201b09 = t758;
    *(uint8_t*)0x7fff00201b08 = t759;
    *(uint8_t*)0x7fff00201b07 = t752;
    *(uint8_t*)0x7fff00201b06 = t753;
    *(uint8_t*)0x7fff00201b05 = t754;
    *(uint8_t*)0x7fff00201b04 = t755;
    *(uint8_t*)0x7fff00201b03 = t756;
    *(uint8_t*)0x7fff00201b02 = t757;
    *(uint8_t*)0x7fff00201b01 = t758;
    *(uint128_t*)0x7fff00201b00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201b1f = t752;
    *(uint8_t*)0x7fff00201b1e = t753;
    *(uint8_t*)0x7fff00201b1d = t754;
    *(uint8_t*)0x7fff00201b1c = t755;
    *(uint8_t*)0x7fff00201b1b = t756;
    *(uint8_t*)0x7fff00201b1a = t757;
    *(uint8_t*)0x7fff00201b19 = t758;
    *(uint8_t*)0x7fff00201b18 = t759;
    *(uint8_t*)0x7fff00201b17 = t752;
    *(uint8_t*)0x7fff00201b16 = t753;
    *(uint8_t*)0x7fff00201b15 = t754;
    *(uint8_t*)0x7fff00201b14 = t755;
    *(uint8_t*)0x7fff00201b13 = t756;
    *(uint8_t*)0x7fff00201b12 = t757;
    *(uint8_t*)0x7fff00201b11 = t758;
    *(uint128_t*)0x7fff00201b10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201b2f = t752;
    *(uint8_t*)0x7fff00201b2e = t753;
    *(uint8_t*)0x7fff00201b2d = t754;
    *(uint8_t*)0x7fff00201b2c = t755;
    *(uint8_t*)0x7fff00201b2b = t756;
    *(uint8_t*)0x7fff00201b2a = t757;
    *(uint8_t*)0x7fff00201b29 = t758;
    *(uint8_t*)0x7fff00201b28 = t759;
    *(uint8_t*)0x7fff00201b27 = t752;
    *(uint8_t*)0x7fff00201b26 = t753;
    *(uint8_t*)0x7fff00201b25 = t754;
    *(uint8_t*)0x7fff00201b24 = t755;
    *(uint8_t*)0x7fff00201b23 = t756;
    *(uint8_t*)0x7fff00201b22 = t757;
    *(uint8_t*)0x7fff00201b21 = t758;
    *(uint128_t*)0x7fff00201b20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201b3f = t752;
    *(uint8_t*)0x7fff00201b3e = t753;
    *(uint8_t*)0x7fff00201b3d = t754;
    *(uint8_t*)0x7fff00201b3c = t755;
    *(uint8_t*)0x7fff00201b3b = t756;
    *(uint8_t*)0x7fff00201b3a = t757;
    *(uint8_t*)0x7fff00201b39 = t758;
    *(uint8_t*)0x7fff00201b38 = t759;
    *(uint8_t*)0x7fff00201b37 = t752;
    *(uint8_t*)0x7fff00201b36 = t753;
    *(uint8_t*)0x7fff00201b35 = t754;
    *(uint8_t*)0x7fff00201b34 = t755;
    *(uint8_t*)0x7fff00201b33 = t756;
    *(uint8_t*)0x7fff00201b32 = t757;
    *(uint8_t*)0x7fff00201b31 = t758;
    *(uint128_t*)0x7fff00201b30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201b4f = t752;
    *(uint8_t*)0x7fff00201b4e = t753;
    *(uint8_t*)0x7fff00201b4d = t754;
    *(uint8_t*)0x7fff00201b4c = t755;
    *(uint8_t*)0x7fff00201b4b = t756;
    *(uint8_t*)0x7fff00201b4a = t757;
    *(uint8_t*)0x7fff00201b49 = t758;
    *(uint8_t*)0x7fff00201b48 = t759;
    *(uint8_t*)0x7fff00201b47 = t752;
    *(uint8_t*)0x7fff00201b46 = t753;
    *(uint8_t*)0x7fff00201b45 = t754;
    *(uint8_t*)0x7fff00201b44 = t755;
    *(uint8_t*)0x7fff00201b43 = t756;
    *(uint8_t*)0x7fff00201b42 = t757;
    *(uint8_t*)0x7fff00201b41 = t758;
    *(uint128_t*)0x7fff00201b40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201b5f = t752;
    *(uint8_t*)0x7fff00201b5e = t753;
    *(uint8_t*)0x7fff00201b5d = t754;
    *(uint8_t*)0x7fff00201b5c = t755;
    *(uint8_t*)0x7fff00201b5b = t756;
    *(uint8_t*)0x7fff00201b5a = t757;
    *(uint8_t*)0x7fff00201b59 = t758;
    *(uint8_t*)0x7fff00201b58 = t759;
    *(uint8_t*)0x7fff00201b57 = t752;
    *(uint8_t*)0x7fff00201b56 = t753;
    *(uint8_t*)0x7fff00201b55 = t754;
    *(uint8_t*)0x7fff00201b54 = t755;
    *(uint8_t*)0x7fff00201b53 = t756;
    *(uint8_t*)0x7fff00201b52 = t757;
    *(uint8_t*)0x7fff00201b51 = t758;
    *(uint128_t*)0x7fff00201b50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t340;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201b6f = t752;
    *(uint8_t*)0x7fff00201b6e = t753;
    *(uint8_t*)0x7fff00201b6d = t754;
    *(uint8_t*)0x7fff00201b6c = t755;
    *(uint8_t*)0x7fff00201b6b = t756;
    *(uint8_t*)0x7fff00201b6a = t757;
    *(uint8_t*)0x7fff00201b69 = t758;
    *(uint8_t*)0x7fff00201b68 = t759;
    *(uint8_t*)0x7fff00201b67 = t752;
    *(uint8_t*)0x7fff00201b66 = t753;
    *(uint8_t*)0x7fff00201b65 = t754;
    *(uint8_t*)0x7fff00201b64 = t755;
    *(uint8_t*)0x7fff00201b63 = t756;
    *(uint8_t*)0x7fff00201b62 = t757;
    *(uint8_t*)0x7fff00201b61 = t758;
    *(uint128_t*)0x7fff00201b60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201b7f = t752;
    *(uint8_t*)0x7fff00201b7e = t753;
    *(uint8_t*)0x7fff00201b7d = t754;
    *(uint8_t*)0x7fff00201b7c = t755;
    *(uint8_t*)0x7fff00201b7b = t756;
    *(uint8_t*)0x7fff00201b7a = t757;
    *(uint8_t*)0x7fff00201b79 = t758;
    *(uint8_t*)0x7fff00201b78 = t759;
    *(uint8_t*)0x7fff00201b77 = t752;
    *(uint8_t*)0x7fff00201b76 = t753;
    *(uint8_t*)0x7fff00201b75 = t754;
    *(uint8_t*)0x7fff00201b74 = t755;
    *(uint8_t*)0x7fff00201b73 = t756;
    *(uint8_t*)0x7fff00201b72 = t757;
    *(uint8_t*)0x7fff00201b71 = t758;
    *(uint128_t*)0x7fff00201b70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201b8f = t752;
    *(uint8_t*)0x7fff00201b8e = t753;
    *(uint8_t*)0x7fff00201b8d = t754;
    *(uint8_t*)0x7fff00201b8c = t755;
    *(uint8_t*)0x7fff00201b8b = t756;
    *(uint8_t*)0x7fff00201b8a = t757;
    *(uint8_t*)0x7fff00201b89 = t758;
    *(uint8_t*)0x7fff00201b88 = t759;
    *(uint8_t*)0x7fff00201b87 = t752;
    *(uint8_t*)0x7fff00201b86 = t753;
    *(uint8_t*)0x7fff00201b85 = t754;
    *(uint8_t*)0x7fff00201b84 = t755;
    *(uint8_t*)0x7fff00201b83 = t756;
    *(uint8_t*)0x7fff00201b82 = t757;
    *(uint8_t*)0x7fff00201b81 = t758;
    *(uint128_t*)0x7fff00201b80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201b9f = t752;
    *(uint8_t*)0x7fff00201b9e = t753;
    *(uint8_t*)0x7fff00201b9d = t754;
    *(uint8_t*)0x7fff00201b9c = t755;
    *(uint8_t*)0x7fff00201b9b = t756;
    *(uint8_t*)0x7fff00201b9a = t757;
    *(uint8_t*)0x7fff00201b99 = t758;
    *(uint8_t*)0x7fff00201b98 = t759;
    *(uint8_t*)0x7fff00201b97 = t752;
    *(uint8_t*)0x7fff00201b96 = t753;
    *(uint8_t*)0x7fff00201b95 = t754;
    *(uint8_t*)0x7fff00201b94 = t755;
    *(uint8_t*)0x7fff00201b93 = t756;
    *(uint8_t*)0x7fff00201b92 = t757;
    *(uint8_t*)0x7fff00201b91 = t758;
    *(uint128_t*)0x7fff00201b90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201baf = t752;
    *(uint8_t*)0x7fff00201bae = t753;
    *(uint8_t*)0x7fff00201bad = t754;
    *(uint8_t*)0x7fff00201bac = t755;
    *(uint8_t*)0x7fff00201bab = t756;
    *(uint8_t*)0x7fff00201baa = t757;
    *(uint8_t*)0x7fff00201ba9 = t758;
    *(uint8_t*)0x7fff00201ba8 = t759;
    *(uint8_t*)0x7fff00201ba7 = t752;
    *(uint8_t*)0x7fff00201ba6 = t753;
    *(uint8_t*)0x7fff00201ba5 = t754;
    *(uint8_t*)0x7fff00201ba4 = t755;
    *(uint8_t*)0x7fff00201ba3 = t756;
    *(uint8_t*)0x7fff00201ba2 = t757;
    *(uint8_t*)0x7fff00201ba1 = t758;
    *(uint128_t*)0x7fff00201ba0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201bbf = t752;
    *(uint8_t*)0x7fff00201bbe = t753;
    *(uint8_t*)0x7fff00201bbd = t754;
    *(uint8_t*)0x7fff00201bbc = t755;
    *(uint8_t*)0x7fff00201bbb = t756;
    *(uint8_t*)0x7fff00201bba = t757;
    *(uint8_t*)0x7fff00201bb9 = t758;
    *(uint8_t*)0x7fff00201bb8 = t759;
    *(uint8_t*)0x7fff00201bb7 = t752;
    *(uint8_t*)0x7fff00201bb6 = t753;
    *(uint8_t*)0x7fff00201bb5 = t754;
    *(uint8_t*)0x7fff00201bb4 = t755;
    *(uint8_t*)0x7fff00201bb3 = t756;
    *(uint8_t*)0x7fff00201bb2 = t757;
    *(uint8_t*)0x7fff00201bb1 = t758;
    *(uint128_t*)0x7fff00201bb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201bcf = t752;
    *(uint8_t*)0x7fff00201bce = t753;
    *(uint8_t*)0x7fff00201bcd = t754;
    *(uint8_t*)0x7fff00201bcc = t755;
    *(uint8_t*)0x7fff00201bcb = t756;
    *(uint8_t*)0x7fff00201bca = t757;
    *(uint8_t*)0x7fff00201bc9 = t758;
    *(uint8_t*)0x7fff00201bc8 = t759;
    *(uint8_t*)0x7fff00201bc7 = t752;
    *(uint8_t*)0x7fff00201bc6 = t753;
    *(uint8_t*)0x7fff00201bc5 = t754;
    *(uint8_t*)0x7fff00201bc4 = t755;
    *(uint8_t*)0x7fff00201bc3 = t756;
    *(uint8_t*)0x7fff00201bc2 = t757;
    *(uint8_t*)0x7fff00201bc1 = t758;
    *(uint128_t*)0x7fff00201bc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201bdf = t752;
    *(uint8_t*)0x7fff00201bde = t753;
    *(uint8_t*)0x7fff00201bdd = t754;
    *(uint8_t*)0x7fff00201bdc = t755;
    *(uint8_t*)0x7fff00201bdb = t756;
    *(uint8_t*)0x7fff00201bda = t757;
    *(uint8_t*)0x7fff00201bd9 = t758;
    *(uint8_t*)0x7fff00201bd8 = t759;
    *(uint8_t*)0x7fff00201bd7 = t752;
    *(uint8_t*)0x7fff00201bd6 = t753;
    *(uint8_t*)0x7fff00201bd5 = t754;
    *(uint8_t*)0x7fff00201bd4 = t755;
    *(uint8_t*)0x7fff00201bd3 = t756;
    *(uint8_t*)0x7fff00201bd2 = t757;
    *(uint8_t*)0x7fff00201bd1 = t758;
    *(uint128_t*)0x7fff00201bd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t342;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201bef = t752;
    *(uint8_t*)0x7fff00201bee = t753;
    *(uint8_t*)0x7fff00201bed = t754;
    *(uint8_t*)0x7fff00201bec = t755;
    *(uint8_t*)0x7fff00201beb = t756;
    *(uint8_t*)0x7fff00201bea = t757;
    *(uint8_t*)0x7fff00201be9 = t758;
    *(uint8_t*)0x7fff00201be8 = t759;
    *(uint8_t*)0x7fff00201be7 = t752;
    *(uint8_t*)0x7fff00201be6 = t753;
    *(uint8_t*)0x7fff00201be5 = t754;
    *(uint8_t*)0x7fff00201be4 = t755;
    *(uint8_t*)0x7fff00201be3 = t756;
    *(uint8_t*)0x7fff00201be2 = t757;
    *(uint8_t*)0x7fff00201be1 = t758;
    *(uint128_t*)0x7fff00201be0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201bff = t752;
    *(uint8_t*)0x7fff00201bfe = t753;
    *(uint8_t*)0x7fff00201bfd = t754;
    *(uint8_t*)0x7fff00201bfc = t755;
    *(uint8_t*)0x7fff00201bfb = t756;
    *(uint8_t*)0x7fff00201bfa = t757;
    *(uint8_t*)0x7fff00201bf9 = t758;
    *(uint8_t*)0x7fff00201bf8 = t759;
    *(uint8_t*)0x7fff00201bf7 = t752;
    *(uint8_t*)0x7fff00201bf6 = t753;
    *(uint8_t*)0x7fff00201bf5 = t754;
    *(uint8_t*)0x7fff00201bf4 = t755;
    *(uint8_t*)0x7fff00201bf3 = t756;
    *(uint8_t*)0x7fff00201bf2 = t757;
    *(uint8_t*)0x7fff00201bf1 = t758;
    *(uint128_t*)0x7fff00201bf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201c0f = t752;
    *(uint8_t*)0x7fff00201c0e = t753;
    *(uint8_t*)0x7fff00201c0d = t754;
    *(uint8_t*)0x7fff00201c0c = t755;
    *(uint8_t*)0x7fff00201c0b = t756;
    *(uint8_t*)0x7fff00201c0a = t757;
    *(uint8_t*)0x7fff00201c09 = t758;
    *(uint8_t*)0x7fff00201c08 = t759;
    *(uint8_t*)0x7fff00201c07 = t752;
    *(uint8_t*)0x7fff00201c06 = t753;
    *(uint8_t*)0x7fff00201c05 = t754;
    *(uint8_t*)0x7fff00201c04 = t755;
    *(uint8_t*)0x7fff00201c03 = t756;
    *(uint8_t*)0x7fff00201c02 = t757;
    *(uint8_t*)0x7fff00201c01 = t758;
    *(uint128_t*)0x7fff00201c00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201c1f = t752;
    *(uint8_t*)0x7fff00201c1e = t753;
    *(uint8_t*)0x7fff00201c1d = t754;
    *(uint8_t*)0x7fff00201c1c = t755;
    *(uint8_t*)0x7fff00201c1b = t756;
    *(uint8_t*)0x7fff00201c1a = t757;
    *(uint8_t*)0x7fff00201c19 = t758;
    *(uint8_t*)0x7fff00201c18 = t759;
    *(uint8_t*)0x7fff00201c17 = t752;
    *(uint8_t*)0x7fff00201c16 = t753;
    *(uint8_t*)0x7fff00201c15 = t754;
    *(uint8_t*)0x7fff00201c14 = t755;
    *(uint8_t*)0x7fff00201c13 = t756;
    *(uint8_t*)0x7fff00201c12 = t757;
    *(uint8_t*)0x7fff00201c11 = t758;
    *(uint128_t*)0x7fff00201c10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201c2f = t752;
    *(uint8_t*)0x7fff00201c2e = t753;
    *(uint8_t*)0x7fff00201c2d = t754;
    *(uint8_t*)0x7fff00201c2c = t755;
    *(uint8_t*)0x7fff00201c2b = t756;
    *(uint8_t*)0x7fff00201c2a = t757;
    *(uint8_t*)0x7fff00201c29 = t758;
    *(uint8_t*)0x7fff00201c28 = t759;
    *(uint8_t*)0x7fff00201c27 = t752;
    *(uint8_t*)0x7fff00201c26 = t753;
    *(uint8_t*)0x7fff00201c25 = t754;
    *(uint8_t*)0x7fff00201c24 = t755;
    *(uint8_t*)0x7fff00201c23 = t756;
    *(uint8_t*)0x7fff00201c22 = t757;
    *(uint8_t*)0x7fff00201c21 = t758;
    *(uint128_t*)0x7fff00201c20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201c3f = t752;
    *(uint8_t*)0x7fff00201c3e = t753;
    *(uint8_t*)0x7fff00201c3d = t754;
    *(uint8_t*)0x7fff00201c3c = t755;
    *(uint8_t*)0x7fff00201c3b = t756;
    *(uint8_t*)0x7fff00201c3a = t757;
    *(uint8_t*)0x7fff00201c39 = t758;
    *(uint8_t*)0x7fff00201c38 = t759;
    *(uint8_t*)0x7fff00201c37 = t752;
    *(uint8_t*)0x7fff00201c36 = t753;
    *(uint8_t*)0x7fff00201c35 = t754;
    *(uint8_t*)0x7fff00201c34 = t755;
    *(uint8_t*)0x7fff00201c33 = t756;
    *(uint8_t*)0x7fff00201c32 = t757;
    *(uint8_t*)0x7fff00201c31 = t758;
    *(uint128_t*)0x7fff00201c30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201c4f = t752;
    *(uint8_t*)0x7fff00201c4e = t753;
    *(uint8_t*)0x7fff00201c4d = t754;
    *(uint8_t*)0x7fff00201c4c = t755;
    *(uint8_t*)0x7fff00201c4b = t756;
    *(uint8_t*)0x7fff00201c4a = t757;
    *(uint8_t*)0x7fff00201c49 = t758;
    *(uint8_t*)0x7fff00201c48 = t759;
    *(uint8_t*)0x7fff00201c47 = t752;
    *(uint8_t*)0x7fff00201c46 = t753;
    *(uint8_t*)0x7fff00201c45 = t754;
    *(uint8_t*)0x7fff00201c44 = t755;
    *(uint8_t*)0x7fff00201c43 = t756;
    *(uint8_t*)0x7fff00201c42 = t757;
    *(uint8_t*)0x7fff00201c41 = t758;
    *(uint128_t*)0x7fff00201c40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201c5f = t752;
    *(uint8_t*)0x7fff00201c5e = t753;
    *(uint8_t*)0x7fff00201c5d = t754;
    *(uint8_t*)0x7fff00201c5c = t755;
    *(uint8_t*)0x7fff00201c5b = t756;
    *(uint8_t*)0x7fff00201c5a = t757;
    *(uint8_t*)0x7fff00201c59 = t758;
    *(uint8_t*)0x7fff00201c58 = t759;
    *(uint8_t*)0x7fff00201c57 = t752;
    *(uint8_t*)0x7fff00201c56 = t753;
    *(uint8_t*)0x7fff00201c55 = t754;
    *(uint8_t*)0x7fff00201c54 = t755;
    *(uint8_t*)0x7fff00201c53 = t756;
    *(uint8_t*)0x7fff00201c52 = t757;
    *(uint8_t*)0x7fff00201c51 = t758;
    *(uint128_t*)0x7fff00201c50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t344;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201c6f = t752;
    *(uint8_t*)0x7fff00201c6e = t753;
    *(uint8_t*)0x7fff00201c6d = t754;
    *(uint8_t*)0x7fff00201c6c = t755;
    *(uint8_t*)0x7fff00201c6b = t756;
    *(uint8_t*)0x7fff00201c6a = t757;
    *(uint8_t*)0x7fff00201c69 = t758;
    *(uint8_t*)0x7fff00201c68 = t759;
    *(uint8_t*)0x7fff00201c67 = t752;
    *(uint8_t*)0x7fff00201c66 = t753;
    *(uint8_t*)0x7fff00201c65 = t754;
    *(uint8_t*)0x7fff00201c64 = t755;
    *(uint8_t*)0x7fff00201c63 = t756;
    *(uint8_t*)0x7fff00201c62 = t757;
    *(uint8_t*)0x7fff00201c61 = t758;
    *(uint128_t*)0x7fff00201c60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201c7f = t752;
    *(uint8_t*)0x7fff00201c7e = t753;
    *(uint8_t*)0x7fff00201c7d = t754;
    *(uint8_t*)0x7fff00201c7c = t755;
    *(uint8_t*)0x7fff00201c7b = t756;
    *(uint8_t*)0x7fff00201c7a = t757;
    *(uint8_t*)0x7fff00201c79 = t758;
    *(uint8_t*)0x7fff00201c78 = t759;
    *(uint8_t*)0x7fff00201c77 = t752;
    *(uint8_t*)0x7fff00201c76 = t753;
    *(uint8_t*)0x7fff00201c75 = t754;
    *(uint8_t*)0x7fff00201c74 = t755;
    *(uint8_t*)0x7fff00201c73 = t756;
    *(uint8_t*)0x7fff00201c72 = t757;
    *(uint8_t*)0x7fff00201c71 = t758;
    *(uint128_t*)0x7fff00201c70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201c8f = t752;
    *(uint8_t*)0x7fff00201c8e = t753;
    *(uint8_t*)0x7fff00201c8d = t754;
    *(uint8_t*)0x7fff00201c8c = t755;
    *(uint8_t*)0x7fff00201c8b = t756;
    *(uint8_t*)0x7fff00201c8a = t757;
    *(uint8_t*)0x7fff00201c89 = t758;
    *(uint8_t*)0x7fff00201c88 = t759;
    *(uint8_t*)0x7fff00201c87 = t752;
    *(uint8_t*)0x7fff00201c86 = t753;
    *(uint8_t*)0x7fff00201c85 = t754;
    *(uint8_t*)0x7fff00201c84 = t755;
    *(uint8_t*)0x7fff00201c83 = t756;
    *(uint8_t*)0x7fff00201c82 = t757;
    *(uint8_t*)0x7fff00201c81 = t758;
    *(uint128_t*)0x7fff00201c80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201c9f = t752;
    *(uint8_t*)0x7fff00201c9e = t753;
    *(uint8_t*)0x7fff00201c9d = t754;
    *(uint8_t*)0x7fff00201c9c = t755;
    *(uint8_t*)0x7fff00201c9b = t756;
    *(uint8_t*)0x7fff00201c9a = t757;
    *(uint8_t*)0x7fff00201c99 = t758;
    *(uint8_t*)0x7fff00201c98 = t759;
    *(uint8_t*)0x7fff00201c97 = t752;
    *(uint8_t*)0x7fff00201c96 = t753;
    *(uint8_t*)0x7fff00201c95 = t754;
    *(uint8_t*)0x7fff00201c94 = t755;
    *(uint8_t*)0x7fff00201c93 = t756;
    *(uint8_t*)0x7fff00201c92 = t757;
    *(uint8_t*)0x7fff00201c91 = t758;
    *(uint128_t*)0x7fff00201c90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201caf = t752;
    *(uint8_t*)0x7fff00201cae = t753;
    *(uint8_t*)0x7fff00201cad = t754;
    *(uint8_t*)0x7fff00201cac = t755;
    *(uint8_t*)0x7fff00201cab = t756;
    *(uint8_t*)0x7fff00201caa = t757;
    *(uint8_t*)0x7fff00201ca9 = t758;
    *(uint8_t*)0x7fff00201ca8 = t759;
    *(uint8_t*)0x7fff00201ca7 = t752;
    *(uint8_t*)0x7fff00201ca6 = t753;
    *(uint8_t*)0x7fff00201ca5 = t754;
    *(uint8_t*)0x7fff00201ca4 = t755;
    *(uint8_t*)0x7fff00201ca3 = t756;
    *(uint8_t*)0x7fff00201ca2 = t757;
    *(uint8_t*)0x7fff00201ca1 = t758;
    *(uint128_t*)0x7fff00201ca0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201cbf = t752;
    *(uint8_t*)0x7fff00201cbe = t753;
    *(uint8_t*)0x7fff00201cbd = t754;
    *(uint8_t*)0x7fff00201cbc = t755;
    *(uint8_t*)0x7fff00201cbb = t756;
    *(uint8_t*)0x7fff00201cba = t757;
    *(uint8_t*)0x7fff00201cb9 = t758;
    *(uint8_t*)0x7fff00201cb8 = t759;
    *(uint8_t*)0x7fff00201cb7 = t752;
    *(uint8_t*)0x7fff00201cb6 = t753;
    *(uint8_t*)0x7fff00201cb5 = t754;
    *(uint8_t*)0x7fff00201cb4 = t755;
    *(uint8_t*)0x7fff00201cb3 = t756;
    *(uint8_t*)0x7fff00201cb2 = t757;
    *(uint8_t*)0x7fff00201cb1 = t758;
    *(uint128_t*)0x7fff00201cb0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201ccf = t752;
    *(uint8_t*)0x7fff00201cce = t753;
    *(uint8_t*)0x7fff00201ccd = t754;
    *(uint8_t*)0x7fff00201ccc = t755;
    *(uint8_t*)0x7fff00201ccb = t756;
    *(uint8_t*)0x7fff00201cca = t757;
    *(uint8_t*)0x7fff00201cc9 = t758;
    *(uint8_t*)0x7fff00201cc8 = t759;
    *(uint8_t*)0x7fff00201cc7 = t752;
    *(uint8_t*)0x7fff00201cc6 = t753;
    *(uint8_t*)0x7fff00201cc5 = t754;
    *(uint8_t*)0x7fff00201cc4 = t755;
    *(uint8_t*)0x7fff00201cc3 = t756;
    *(uint8_t*)0x7fff00201cc2 = t757;
    *(uint8_t*)0x7fff00201cc1 = t758;
    *(uint128_t*)0x7fff00201cc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201cdf = t752;
    *(uint8_t*)0x7fff00201cde = t753;
    *(uint8_t*)0x7fff00201cdd = t754;
    *(uint8_t*)0x7fff00201cdc = t755;
    *(uint8_t*)0x7fff00201cdb = t756;
    *(uint8_t*)0x7fff00201cda = t757;
    *(uint8_t*)0x7fff00201cd9 = t758;
    *(uint8_t*)0x7fff00201cd8 = t759;
    *(uint8_t*)0x7fff00201cd7 = t752;
    *(uint8_t*)0x7fff00201cd6 = t753;
    *(uint8_t*)0x7fff00201cd5 = t754;
    *(uint8_t*)0x7fff00201cd4 = t755;
    *(uint8_t*)0x7fff00201cd3 = t756;
    *(uint8_t*)0x7fff00201cd2 = t757;
    *(uint8_t*)0x7fff00201cd1 = t758;
    *(uint128_t*)0x7fff00201cd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t346;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201cef = t752;
    *(uint8_t*)0x7fff00201cee = t753;
    *(uint8_t*)0x7fff00201ced = t754;
    *(uint8_t*)0x7fff00201cec = t755;
    *(uint8_t*)0x7fff00201ceb = t756;
    *(uint8_t*)0x7fff00201cea = t757;
    *(uint8_t*)0x7fff00201ce9 = t758;
    *(uint8_t*)0x7fff00201ce8 = t759;
    *(uint8_t*)0x7fff00201ce7 = t752;
    *(uint8_t*)0x7fff00201ce6 = t753;
    *(uint8_t*)0x7fff00201ce5 = t754;
    *(uint8_t*)0x7fff00201ce4 = t755;
    *(uint8_t*)0x7fff00201ce3 = t756;
    *(uint8_t*)0x7fff00201ce2 = t757;
    *(uint8_t*)0x7fff00201ce1 = t758;
    *(uint128_t*)0x7fff00201ce0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201cff = t752;
    *(uint8_t*)0x7fff00201cfe = t753;
    *(uint8_t*)0x7fff00201cfd = t754;
    *(uint8_t*)0x7fff00201cfc = t755;
    *(uint8_t*)0x7fff00201cfb = t756;
    *(uint8_t*)0x7fff00201cfa = t757;
    *(uint8_t*)0x7fff00201cf9 = t758;
    *(uint8_t*)0x7fff00201cf8 = t759;
    *(uint8_t*)0x7fff00201cf7 = t752;
    *(uint8_t*)0x7fff00201cf6 = t753;
    *(uint8_t*)0x7fff00201cf5 = t754;
    *(uint8_t*)0x7fff00201cf4 = t755;
    *(uint8_t*)0x7fff00201cf3 = t756;
    *(uint8_t*)0x7fff00201cf2 = t757;
    *(uint8_t*)0x7fff00201cf1 = t758;
    *(uint128_t*)0x7fff00201cf0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201d0f = t752;
    *(uint8_t*)0x7fff00201d0e = t753;
    *(uint8_t*)0x7fff00201d0d = t754;
    *(uint8_t*)0x7fff00201d0c = t755;
    *(uint8_t*)0x7fff00201d0b = t756;
    *(uint8_t*)0x7fff00201d0a = t757;
    *(uint8_t*)0x7fff00201d09 = t758;
    *(uint8_t*)0x7fff00201d08 = t759;
    *(uint8_t*)0x7fff00201d07 = t752;
    *(uint8_t*)0x7fff00201d06 = t753;
    *(uint8_t*)0x7fff00201d05 = t754;
    *(uint8_t*)0x7fff00201d04 = t755;
    *(uint8_t*)0x7fff00201d03 = t756;
    *(uint8_t*)0x7fff00201d02 = t757;
    *(uint8_t*)0x7fff00201d01 = t758;
    *(uint128_t*)0x7fff00201d00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201d1f = t752;
    *(uint8_t*)0x7fff00201d1e = t753;
    *(uint8_t*)0x7fff00201d1d = t754;
    *(uint8_t*)0x7fff00201d1c = t755;
    *(uint8_t*)0x7fff00201d1b = t756;
    *(uint8_t*)0x7fff00201d1a = t757;
    *(uint8_t*)0x7fff00201d19 = t758;
    *(uint8_t*)0x7fff00201d18 = t759;
    *(uint8_t*)0x7fff00201d17 = t752;
    *(uint8_t*)0x7fff00201d16 = t753;
    *(uint8_t*)0x7fff00201d15 = t754;
    *(uint8_t*)0x7fff00201d14 = t755;
    *(uint8_t*)0x7fff00201d13 = t756;
    *(uint8_t*)0x7fff00201d12 = t757;
    *(uint8_t*)0x7fff00201d11 = t758;
    *(uint128_t*)0x7fff00201d10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201d2f = t752;
    *(uint8_t*)0x7fff00201d2e = t753;
    *(uint8_t*)0x7fff00201d2d = t754;
    *(uint8_t*)0x7fff00201d2c = t755;
    *(uint8_t*)0x7fff00201d2b = t756;
    *(uint8_t*)0x7fff00201d2a = t757;
    *(uint8_t*)0x7fff00201d29 = t758;
    *(uint8_t*)0x7fff00201d28 = t759;
    *(uint8_t*)0x7fff00201d27 = t752;
    *(uint8_t*)0x7fff00201d26 = t753;
    *(uint8_t*)0x7fff00201d25 = t754;
    *(uint8_t*)0x7fff00201d24 = t755;
    *(uint8_t*)0x7fff00201d23 = t756;
    *(uint8_t*)0x7fff00201d22 = t757;
    *(uint8_t*)0x7fff00201d21 = t758;
    *(uint128_t*)0x7fff00201d20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201d3f = t752;
    *(uint8_t*)0x7fff00201d3e = t753;
    *(uint8_t*)0x7fff00201d3d = t754;
    *(uint8_t*)0x7fff00201d3c = t755;
    *(uint8_t*)0x7fff00201d3b = t756;
    *(uint8_t*)0x7fff00201d3a = t757;
    *(uint8_t*)0x7fff00201d39 = t758;
    *(uint8_t*)0x7fff00201d38 = t759;
    *(uint8_t*)0x7fff00201d37 = t752;
    *(uint8_t*)0x7fff00201d36 = t753;
    *(uint8_t*)0x7fff00201d35 = t754;
    *(uint8_t*)0x7fff00201d34 = t755;
    *(uint8_t*)0x7fff00201d33 = t756;
    *(uint8_t*)0x7fff00201d32 = t757;
    *(uint8_t*)0x7fff00201d31 = t758;
    *(uint128_t*)0x7fff00201d30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201d4f = t752;
    *(uint8_t*)0x7fff00201d4e = t753;
    *(uint8_t*)0x7fff00201d4d = t754;
    *(uint8_t*)0x7fff00201d4c = t755;
    *(uint8_t*)0x7fff00201d4b = t756;
    *(uint8_t*)0x7fff00201d4a = t757;
    *(uint8_t*)0x7fff00201d49 = t758;
    *(uint8_t*)0x7fff00201d48 = t759;
    *(uint8_t*)0x7fff00201d47 = t752;
    *(uint8_t*)0x7fff00201d46 = t753;
    *(uint8_t*)0x7fff00201d45 = t754;
    *(uint8_t*)0x7fff00201d44 = t755;
    *(uint8_t*)0x7fff00201d43 = t756;
    *(uint8_t*)0x7fff00201d42 = t757;
    *(uint8_t*)0x7fff00201d41 = t758;
    *(uint128_t*)0x7fff00201d40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201d5f = t752;
    *(uint8_t*)0x7fff00201d5e = t753;
    *(uint8_t*)0x7fff00201d5d = t754;
    *(uint8_t*)0x7fff00201d5c = t755;
    *(uint8_t*)0x7fff00201d5b = t756;
    *(uint8_t*)0x7fff00201d5a = t757;
    *(uint8_t*)0x7fff00201d59 = t758;
    *(uint8_t*)0x7fff00201d58 = t759;
    *(uint8_t*)0x7fff00201d57 = t752;
    *(uint8_t*)0x7fff00201d56 = t753;
    *(uint8_t*)0x7fff00201d55 = t754;
    *(uint8_t*)0x7fff00201d54 = t755;
    *(uint8_t*)0x7fff00201d53 = t756;
    *(uint8_t*)0x7fff00201d52 = t757;
    *(uint8_t*)0x7fff00201d51 = t758;
    *(uint128_t*)0x7fff00201d50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t348;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201d6f = t752;
    *(uint8_t*)0x7fff00201d6e = t753;
    *(uint8_t*)0x7fff00201d6d = t754;
    *(uint8_t*)0x7fff00201d6c = t755;
    *(uint8_t*)0x7fff00201d6b = t756;
    *(uint8_t*)0x7fff00201d6a = t757;
    *(uint8_t*)0x7fff00201d69 = t758;
    *(uint8_t*)0x7fff00201d68 = t759;
    *(uint8_t*)0x7fff00201d67 = t752;
    *(uint8_t*)0x7fff00201d66 = t753;
    *(uint8_t*)0x7fff00201d65 = t754;
    *(uint8_t*)0x7fff00201d64 = t755;
    *(uint8_t*)0x7fff00201d63 = t756;
    *(uint8_t*)0x7fff00201d62 = t757;
    *(uint8_t*)0x7fff00201d61 = t758;
    *(uint128_t*)0x7fff00201d60 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201d7f = t752;
    *(uint8_t*)0x7fff00201d7e = t753;
    *(uint8_t*)0x7fff00201d7d = t754;
    *(uint8_t*)0x7fff00201d7c = t755;
    *(uint8_t*)0x7fff00201d7b = t756;
    *(uint8_t*)0x7fff00201d7a = t757;
    *(uint8_t*)0x7fff00201d79 = t758;
    *(uint8_t*)0x7fff00201d78 = t759;
    *(uint8_t*)0x7fff00201d77 = t752;
    *(uint8_t*)0x7fff00201d76 = t753;
    *(uint8_t*)0x7fff00201d75 = t754;
    *(uint8_t*)0x7fff00201d74 = t755;
    *(uint8_t*)0x7fff00201d73 = t756;
    *(uint8_t*)0x7fff00201d72 = t757;
    *(uint8_t*)0x7fff00201d71 = t758;
    *(uint128_t*)0x7fff00201d70 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201d8f = t752;
    *(uint8_t*)0x7fff00201d8e = t753;
    *(uint8_t*)0x7fff00201d8d = t754;
    *(uint8_t*)0x7fff00201d8c = t755;
    *(uint8_t*)0x7fff00201d8b = t756;
    *(uint8_t*)0x7fff00201d8a = t757;
    *(uint8_t*)0x7fff00201d89 = t758;
    *(uint8_t*)0x7fff00201d88 = t759;
    *(uint8_t*)0x7fff00201d87 = t752;
    *(uint8_t*)0x7fff00201d86 = t753;
    *(uint8_t*)0x7fff00201d85 = t754;
    *(uint8_t*)0x7fff00201d84 = t755;
    *(uint8_t*)0x7fff00201d83 = t756;
    *(uint8_t*)0x7fff00201d82 = t757;
    *(uint8_t*)0x7fff00201d81 = t758;
    *(uint128_t*)0x7fff00201d80 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201d9f = t752;
    *(uint8_t*)0x7fff00201d9e = t753;
    *(uint8_t*)0x7fff00201d9d = t754;
    *(uint8_t*)0x7fff00201d9c = t755;
    *(uint8_t*)0x7fff00201d9b = t756;
    *(uint8_t*)0x7fff00201d9a = t757;
    *(uint8_t*)0x7fff00201d99 = t758;
    *(uint8_t*)0x7fff00201d98 = t759;
    *(uint8_t*)0x7fff00201d97 = t752;
    *(uint8_t*)0x7fff00201d96 = t753;
    *(uint8_t*)0x7fff00201d95 = t754;
    *(uint8_t*)0x7fff00201d94 = t755;
    *(uint8_t*)0x7fff00201d93 = t756;
    *(uint8_t*)0x7fff00201d92 = t757;
    *(uint8_t*)0x7fff00201d91 = t758;
    *(uint128_t*)0x7fff00201d90 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201daf = t752;
    *(uint8_t*)0x7fff00201dae = t753;
    *(uint8_t*)0x7fff00201dad = t754;
    *(uint8_t*)0x7fff00201dac = t755;
    *(uint8_t*)0x7fff00201dab = t756;
    *(uint8_t*)0x7fff00201daa = t757;
    *(uint8_t*)0x7fff00201da9 = t758;
    *(uint8_t*)0x7fff00201da8 = t759;
    *(uint8_t*)0x7fff00201da7 = t752;
    *(uint8_t*)0x7fff00201da6 = t753;
    *(uint8_t*)0x7fff00201da5 = t754;
    *(uint8_t*)0x7fff00201da4 = t755;
    *(uint8_t*)0x7fff00201da3 = t756;
    *(uint8_t*)0x7fff00201da2 = t757;
    *(uint8_t*)0x7fff00201da1 = t758;
    *(uint128_t*)0x7fff00201da0 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201dbf = t752;
    *(uint8_t*)0x7fff00201dbe = t753;
    *(uint8_t*)0x7fff00201dbd = t754;
    *(uint8_t*)0x7fff00201dbc = t755;
    *(uint8_t*)0x7fff00201dbb = t756;
    *(uint8_t*)0x7fff00201dba = t757;
    *(uint8_t*)0x7fff00201db9 = t758;
    *(uint8_t*)0x7fff00201db8 = t759;
    *(uint8_t*)0x7fff00201db7 = t752;
    *(uint8_t*)0x7fff00201db6 = t753;
    *(uint8_t*)0x7fff00201db5 = t754;
    *(uint8_t*)0x7fff00201db4 = t755;
    *(uint8_t*)0x7fff00201db3 = t756;
    *(uint8_t*)0x7fff00201db2 = t757;
    *(uint8_t*)0x7fff00201db1 = t758;
    *(uint128_t*)0x7fff00201db0 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201dcf = t752;
    *(uint8_t*)0x7fff00201dce = t753;
    *(uint8_t*)0x7fff00201dcd = t754;
    *(uint8_t*)0x7fff00201dcc = t755;
    *(uint8_t*)0x7fff00201dcb = t756;
    *(uint8_t*)0x7fff00201dca = t757;
    *(uint8_t*)0x7fff00201dc9 = t758;
    *(uint8_t*)0x7fff00201dc8 = t759;
    *(uint8_t*)0x7fff00201dc7 = t752;
    *(uint8_t*)0x7fff00201dc6 = t753;
    *(uint8_t*)0x7fff00201dc5 = t754;
    *(uint8_t*)0x7fff00201dc4 = t755;
    *(uint8_t*)0x7fff00201dc3 = t756;
    *(uint8_t*)0x7fff00201dc2 = t757;
    *(uint8_t*)0x7fff00201dc1 = t758;
    *(uint128_t*)0x7fff00201dc0 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201ddf = t752;
    *(uint8_t*)0x7fff00201dde = t753;
    *(uint8_t*)0x7fff00201ddd = t754;
    *(uint8_t*)0x7fff00201ddc = t755;
    *(uint8_t*)0x7fff00201ddb = t756;
    *(uint8_t*)0x7fff00201dda = t757;
    *(uint8_t*)0x7fff00201dd9 = t758;
    *(uint8_t*)0x7fff00201dd8 = t759;
    *(uint8_t*)0x7fff00201dd7 = t752;
    *(uint8_t*)0x7fff00201dd6 = t753;
    *(uint8_t*)0x7fff00201dd5 = t754;
    *(uint8_t*)0x7fff00201dd4 = t755;
    *(uint8_t*)0x7fff00201dd3 = t756;
    *(uint8_t*)0x7fff00201dd2 = t757;
    *(uint8_t*)0x7fff00201dd1 = t758;
    *(uint128_t*)0x7fff00201dd0 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t350;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00201def = t752;
    *(uint8_t*)0x7fff00201dee = t753;
    *(uint8_t*)0x7fff00201ded = t754;
    *(uint8_t*)0x7fff00201dec = t755;
    *(uint8_t*)0x7fff00201deb = t756;
    *(uint8_t*)0x7fff00201dea = t757;
    *(uint8_t*)0x7fff00201de9 = t758;
    *(uint8_t*)0x7fff00201de8 = t759;
    *(uint8_t*)0x7fff00201de7 = t752;
    *(uint8_t*)0x7fff00201de6 = t753;
    *(uint8_t*)0x7fff00201de5 = t754;
    *(uint8_t*)0x7fff00201de4 = t755;
    *(uint8_t*)0x7fff00201de3 = t756;
    *(uint8_t*)0x7fff00201de2 = t757;
    *(uint8_t*)0x7fff00201de1 = t758;
    *(uint128_t*)0x7fff00201de0 = v18172;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00201dff = t752;
    *(uint8_t*)0x7fff00201dfe = t753;
    *(uint8_t*)0x7fff00201dfd = t754;
    *(uint8_t*)0x7fff00201dfc = t755;
    *(uint8_t*)0x7fff00201dfb = t756;
    *(uint8_t*)0x7fff00201dfa = t757;
    *(uint8_t*)0x7fff00201df9 = t758;
    *(uint8_t*)0x7fff00201df8 = t759;
    *(uint8_t*)0x7fff00201df7 = t752;
    *(uint8_t*)0x7fff00201df6 = t753;
    *(uint8_t*)0x7fff00201df5 = t754;
    *(uint8_t*)0x7fff00201df4 = t755;
    *(uint8_t*)0x7fff00201df3 = t756;
    *(uint8_t*)0x7fff00201df2 = t757;
    *(uint8_t*)0x7fff00201df1 = t758;
    *(uint128_t*)0x7fff00201df0 = v18172;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00201e0f = t752;
    *(uint8_t*)0x7fff00201e0e = t753;
    *(uint8_t*)0x7fff00201e0d = t754;
    *(uint8_t*)0x7fff00201e0c = t755;
    *(uint8_t*)0x7fff00201e0b = t756;
    *(uint8_t*)0x7fff00201e0a = t757;
    *(uint8_t*)0x7fff00201e09 = t758;
    *(uint8_t*)0x7fff00201e08 = t759;
    *(uint8_t*)0x7fff00201e07 = t752;
    *(uint8_t*)0x7fff00201e06 = t753;
    *(uint8_t*)0x7fff00201e05 = t754;
    *(uint8_t*)0x7fff00201e04 = t755;
    *(uint8_t*)0x7fff00201e03 = t756;
    *(uint8_t*)0x7fff00201e02 = t757;
    *(uint8_t*)0x7fff00201e01 = t758;
    *(uint128_t*)0x7fff00201e00 = v18172;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00201e1f = t752;
    *(uint8_t*)0x7fff00201e1e = t753;
    *(uint8_t*)0x7fff00201e1d = t754;
    *(uint8_t*)0x7fff00201e1c = t755;
    *(uint8_t*)0x7fff00201e1b = t756;
    *(uint8_t*)0x7fff00201e1a = t757;
    *(uint8_t*)0x7fff00201e19 = t758;
    *(uint8_t*)0x7fff00201e18 = t759;
    *(uint8_t*)0x7fff00201e17 = t752;
    *(uint8_t*)0x7fff00201e16 = t753;
    *(uint8_t*)0x7fff00201e15 = t754;
    *(uint8_t*)0x7fff00201e14 = t755;
    *(uint8_t*)0x7fff00201e13 = t756;
    *(uint8_t*)0x7fff00201e12 = t757;
    *(uint8_t*)0x7fff00201e11 = t758;
    *(uint128_t*)0x7fff00201e10 = v18172;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00201e2f = t752;
    *(uint8_t*)0x7fff00201e2e = t753;
    *(uint8_t*)0x7fff00201e2d = t754;
    *(uint8_t*)0x7fff00201e2c = t755;
    *(uint8_t*)0x7fff00201e2b = t756;
    *(uint8_t*)0x7fff00201e2a = t757;
    *(uint8_t*)0x7fff00201e29 = t758;
    *(uint8_t*)0x7fff00201e28 = t759;
    *(uint8_t*)0x7fff00201e27 = t752;
    *(uint8_t*)0x7fff00201e26 = t753;
    *(uint8_t*)0x7fff00201e25 = t754;
    *(uint8_t*)0x7fff00201e24 = t755;
    *(uint8_t*)0x7fff00201e23 = t756;
    *(uint8_t*)0x7fff00201e22 = t757;
    *(uint8_t*)0x7fff00201e21 = t758;
    *(uint128_t*)0x7fff00201e20 = v18172;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00201e3f = t752;
    *(uint8_t*)0x7fff00201e3e = t753;
    *(uint8_t*)0x7fff00201e3d = t754;
    *(uint8_t*)0x7fff00201e3c = t755;
    *(uint8_t*)0x7fff00201e3b = t756;
    *(uint8_t*)0x7fff00201e3a = t757;
    *(uint8_t*)0x7fff00201e39 = t758;
    *(uint8_t*)0x7fff00201e38 = t759;
    *(uint8_t*)0x7fff00201e37 = t752;
    *(uint8_t*)0x7fff00201e36 = t753;
    *(uint8_t*)0x7fff00201e35 = t754;
    *(uint8_t*)0x7fff00201e34 = t755;
    *(uint8_t*)0x7fff00201e33 = t756;
    *(uint8_t*)0x7fff00201e32 = t757;
    *(uint8_t*)0x7fff00201e31 = t758;
    *(uint128_t*)0x7fff00201e30 = v18172;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00201e4f = t752;
    *(uint8_t*)0x7fff00201e4e = t753;
    *(uint8_t*)0x7fff00201e4d = t754;
    *(uint8_t*)0x7fff00201e4c = t755;
    *(uint8_t*)0x7fff00201e4b = t756;
    *(uint8_t*)0x7fff00201e4a = t757;
    *(uint8_t*)0x7fff00201e49 = t758;
    *(uint8_t*)0x7fff00201e48 = t759;
    *(uint8_t*)0x7fff00201e47 = t752;
    *(uint8_t*)0x7fff00201e46 = t753;
    *(uint8_t*)0x7fff00201e45 = t754;
    *(uint8_t*)0x7fff00201e44 = t755;
    *(uint8_t*)0x7fff00201e43 = t756;
    *(uint8_t*)0x7fff00201e42 = t757;
    *(uint8_t*)0x7fff00201e41 = t758;
    *(uint128_t*)0x7fff00201e40 = v18172;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00201e5f = t752;
    *(uint8_t*)0x7fff00201e5e = t753;
    *(uint8_t*)0x7fff00201e5d = t754;
    *(uint8_t*)0x7fff00201e5c = t755;
    *(uint8_t*)0x7fff00201e5b = t756;
    *(uint8_t*)0x7fff00201e5a = t757;
    *(uint8_t*)0x7fff00201e59 = t758;
    *(uint8_t*)0x7fff00201e58 = t759;
    *(uint8_t*)0x7fff00201e57 = t752;
    *(uint8_t*)0x7fff00201e56 = t753;
    *(uint8_t*)0x7fff00201e55 = t754;
    *(uint8_t*)0x7fff00201e54 = t755;
    *(uint8_t*)0x7fff00201e53 = t756;
    *(uint8_t*)0x7fff00201e52 = t757;
    *(uint8_t*)0x7fff00201e51 = t758;
    *(uint128_t*)0x7fff00201e50 = v18172;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t760;
```
