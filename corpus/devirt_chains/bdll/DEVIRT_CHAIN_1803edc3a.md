# Devirtualized pseudocode — chain bdll_1803edc3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803edc3a` |
| seed | `0x2675c7b1275fc81f` |
| insns_emulated | `4000` |
| expected_insns | `1611` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dc8a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2910 |
| raw mem_writes | 4270 |
| stmts after lifting | 5778 |
| constant-only writes before fold | 3725 |
| constant-only writes after fold  | 3725 |
| byte-stores coalesced | 299 |
| stmts killed by DCE | 2826 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dc8a6
```

## CSE common sub-expressions

```
    t1 = (v9288 - v9290)
    t2 = (v9384 + v9290)
    t3 = (v9446 - v9438)
    t4 = (v9456 + v9448)
    t5 = (v9481 - v9468)
    t6 = (v9497 + v9489)
    t7 = (v9458 - v9468)
    t8 = (v9468 + v9438)
    t9 = (v9507 - v9523)
   t10 = (v9515 + v9523)
   t11 = (v9543 + v9535)
   t12 = (v9545 + v9553)
   t13 = concat(extract<63:8>(v9523), 0x0)
   t14 = concat(extract<63:8>(v9388), 0x0)
   t15 = (v11139 + v11120)
   t16 = zext<?>(v11467)
   t17 = zext<?>(v11470)
   t18 = zext<?>(v11500)
   t19 = zext<?>(v11503)
   t20 = zext<?>(v11511)
   t21 = zext<?>(v11514)
   t22 = zext<?>(v11523)
   t23 = (v11531 >> 0x15)
   t24 = zext<?>(v11540)
   t25 = zext<?>(v11556)
   t26 = concat(0x0, (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v11608)
   t28 = zext<?>(v11621)
   t29 = concat(0x0, ((v11638 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v11646)
   t31 = (v11655 << 0x15)
   t32 = (v11524 | v11657)
   t33 = (v11671 >> 0x2a)
   t34 = zext<?>(v11680)
   t35 = zext<?>(v11698)
   t36 = concat(0x0, (((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v11771 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v11775)
   t39 = zext<?>(v11778)
   t40 = zext<?>(v11786)
   t41 = zext<?>(v11794)
   t42 = zext<?>(v11813)
   t43 = concat(0x0, ((v11833 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v11837)
   t45 = zext<?>(v11845)
   t46 = zext<?>(v11854)
   t47 = (v11846 << 0x2a)
   t48 = (v11664 & v11869)
   t49 = (v11871 | v11862)
   t50 = (v11885 >> 0x3f)
   t51 = zext<?>(v11914)
   t52 = concat(0x0, (((~(v11937) & ~(v11941)) == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, ((((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0) | (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0))))
   t55 = concat(0x0, ((v11964 == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, (((v11964 == 1) ? 0x1 : 0x0) & ((((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0) | (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0)))))
   t57 = concat(0x0, ((((v11964 == 1) ? 0x1 : 0x0) & ((((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0) | (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0)))) | (((~(v11937) & ~(v11941)) == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, (((((v11964 == 1) ? 0x1 : 0x0) & ((((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0) | (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0)))) | (((~(v11937) & ~(v11941)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v11898)))
   t59 = concat(0x0, ((v11994 == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, (((v11638 == 1) ? 0x1 : 0x0) & ((v11994 == 1) ? 0x1 : 0x0)))
   t61 = concat(0x0, ((((v11638 == 1) ? 0x1 : 0x0) & ((v11994 == 1) ? 0x1 : 0x0)) ^ (((((v11964 == 1) ? 0x1 : 0x0) & ((((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0) | (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0)))) | (((~(v11937) & ~(v11941)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v11898))))
   t62 = zext<?>(v12013)
   t63 = (v12014 << 0x3f)
   t64 = ((extract<0:0>((v11878 >> 0x3f)) == 0) ? v11878 : (v11878 & (v11878 - 0x8000000000000000)))
   t65 = (v12024 - v12026)
   t66 = (v12028 + v12016)
   t67 = (v12094 - v12044)
   t68 = (v12112 + v12044)
   t69 = (v12116 + v10844)
   t70 = (v12124 + 0xfffffffffffffeb0)
   t71 = -(v12116)
   t72 = -(v12170)
   t73 = (v12193 + v12170)
   t74 = zext<?>(v12216)
   t75 = zext<?>(v12221)
   t76 = zext<?>(v12239)
   t77 = (v12240 << 0x15)
   t78 = (v12222 | v12250)
   t79 = zext<?>(v12264)
   t80 = zext<?>(v12282)
   t81 = (v12283 << 0x2a)
   t82 = (v12257 & v12300)
   t83 = (v12302 | v12293)
   t84 = zext<?>(v12316)
   t85 = concat(extract<63:8>(v12293), (((~(v12326) & ~(v12330)) == 1) ? 0x1 : 0x0))
   t86 = concat(extract<63:8>(v12293), ((((~(v12326) & ~(v12330)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v11898)))
   t87 = zext<?>(v12342)
   t88 = (v12343 << 0x3f)
   t89 = ((extract<0:0>((v12309 >> 0x3f)) == 0) ? v12309 : (v12309 & (v12309 - 0x8000000000000000)))
   t90 = (v12353 - v12355)
   t91 = (v12357 + v12345)
   t92 = zext<?>(v13302)
   t93 = zext<?>(v13313)
   t94 = zext<?>(v13331)
   t95 = (v13332 << 0x15)
   t96 = (v13314 | v13342)
   t97 = zext<?>(v13356)
   t98 = zext<?>(v13376)
   t99 = (v13377 << 0x2a)
  t100 = (v13349 & v13394)
  t101 = (v13396 | v13387)
  t102 = zext<?>(v13410)
  t103 = concat(0x0, (((~(v13420) & ~(v13424)) == 1) ? 0x1 : 0x0))
  t104 = ((extract<0:0>((v13403 >> 0x3f)) == 0) ? v13403 : (v13403 & (v13403 - 0x8000000000000000)))
  t105 = (v13578 - v13286)
  t106 = concat(0x0, ((((~(v13420) & ~(v13424)) == 1) ? 0x1 : 0x0) ^ v11925))
  t107 = zext<?>(v13596)
  t108 = (v13597 << 0x3f)
  t109 = (v13580 + v13599)
  t110 = (v14218 ^ v14220)
  t111 = (v14222 * v14220)
  t112 = (v14233 >> 0x3c)
  t113 = (v14242 >> 0x26)
  t114 = zext<?>(v14255)
  t115 = (v14248 >> (zext<64>(extract<7:0>(v14235)) & 0x3f))
  t116 = (v14258 ^ v14229)
  t117 = (v14265 * v14220)
  t118 = (v14276 ^ v14280)
  t119 = (v14282 * v14280)
  t120 = (v14293 >> 0x3c)
  t121 = (v14302 >> 0x26)
  t122 = zext<?>(v14313)
  t123 = (v14306 >> (zext<64>(extract<7:0>(v14295)) & 0x3f))
  t124 = (v14316 ^ v14289)
  t125 = (v14323 * v14280)
  t126 = (v14272 ^ v14330)
  t127 = concat(0xdc446343bb27f9, ((v14373 == 0) ? 0x1 : 0x0))
  t128 = (v14381 ^ v14385)
  t129 = (v14387 * v14385)
  t130 = (v14398 >> 0x3c)
  t131 = (v14407 >> 0x26)
  t132 = zext<?>(v14418)
  t133 = (v14411 >> (zext<64>(extract<7:0>(v14400)) & 0x3f))
  t134 = (v14421 ^ v14394)
  t135 = (v14428 * v14385)
  t136 = (v14435 ^ v14330)
  t137 = concat(extract<63:8>(v14278), ((v14454 == 0) ? 0x1 : 0x0))
  t138 = (v14462 ^ v14464)
  t139 = (v14466 * v14464)
  t140 = (v14477 >> 0x3c)
  t141 = (v14486 >> 0x26)
  t142 = zext<?>(v14497)
  t143 = (v14490 >> (zext<64>(extract<7:0>(v14479)) & 0x3f))
  t144 = (v14500 ^ v14473)
  t145 = (v14507 * v14464)
  t146 = (v14514 ^ v14330)
  t147 = zext<?>(v14525)
  t148 = concat(extract<63:8>(v14526), (((v14454 == 0) ? 0x1 : 0x0) | ((v14373 == 0) ? 0x1 : 0x0)))
  t149 = concat(0xdc446343bb27f9, ((v14543 == 0) ? 0x1 : 0x0))
  t150 = concat(extract<63:8>(v14526), ((((v14454 == 0) ? 0x1 : 0x0) | ((v14373 == 0) ? 0x1 : 0x0)) | ((v14543 == 0) ? 0x1 : 0x0)))
  t151 = zext<?>(v14621)
  t152 = zext<?>(v14626)
  t153 = (v14647 * v14627)
  t154 = (v14606 - v14659)
  t155 = (v14675 + v14667)
  t156 = (v14861 - v14717)
  t157 = (v15272 - v14871)
  t158 = (v15274 - v14901)
  t159 = (v15303 + v15282)
  t160 = (v15479 + v14717)
  t161 = (v15489 - v15481)
  t162 = concat(extract<63:8>(v15290), 0x0)
  t163 = (v15865 - v14717)
  t164 = (v15867 - v14901)
  t165 = (v15883 - v15512)
  t166 = (v15899 + v15891)
  t167 = (v15481 + v13426)
  t168 = (v15909 + v15512)
  t169 = (v15917 + v15940)
  t170 = (v15980 - v15973)
  t171 = (v15990 + v15982)
  t172 = (v16073 + v16067)
  t173 = zext<?>(v16119)
  t174 = zext<?>(v16130)
  t175 = concat(0x0, ((v16147 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v16157)
  t177 = (v16166 << 0x15)
  t178 = (v16131 | v16168)
  t179 = concat(0x0, ((v16194 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v16198)
  t181 = zext<?>(v16206)
  t182 = (v16175 & v16215)
  t183 = zext<?>(v16224)
  t184 = (v16207 << 0x2a)
  t185 = (v16217 | v16232)
  t186 = concat(extract<63:8>(v16232), ((v16251 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((v16147 == 1) ? 0x1 : 0x0) & ((v16251 == 1) ? 0x1 : 0x0)))
  t188 = concat(0x0, ((((v16147 == 1) ? 0x1 : 0x0) & ((v16251 == 1) ? 0x1 : 0x0)) ^ v11925))
  t189 = zext<?>(v16270)
  t190 = (v16271 << 0x3f)
  t191 = ((extract<0:0>((v16239 >> 0x3f)) == 0) ? v16239 : (v16239 & (v16239 - 0x8000000000000000)))
  t192 = (v16281 - v16283)
  t193 = (v16285 + v16273)
  t194 = -(v16326)
  t195 = (v16312 + v16338)
  t196 = (v16368 - v16326)
  t197 = (v16370 - v16356)
  t198 = (v16356 + v16326)
  t199 = -(v16360)
  t200 = (v16418 - v16436)
  t201 = (v16426 + v16436)
  t202 = (v16479 - v16481)
  t203 = (v16497 - v16504)
  t204 = (v16520 + v16512)
  t205 = -(v16534)
  t206 = (v16560 - v16504)
  t207 = (v16567 - v16530)
  t208 = (v16591 + v16583)
  t209 = (v16530 + v16504)
  t210 = (v16609 - v16625)
  t211 = (v16617 + v16625)
  t212 = (v16744 + v13750)
  t213 = (v16951 | v14627)
  t214 = (v16976 * v16934)
  t215 = concat(0x0, ((v14543 == 0) ? 0x1 : 0x0))
  t216 = concat(0x0, (((v14543 == 0) ? 0x1 : 0x0) | ((v14454 == 0) ? 0x1 : 0x0)))
  t217 = concat(0x0, ((((v14543 == 0) ? 0x1 : 0x0) | ((v14454 == 0) ? 0x1 : 0x0)) | ((v14373 == 0) ? 0x1 : 0x0)))
  t218 = zext<?>(v17191)
  t219 = zext<?>(v17194)
  t220 = zext<?>(v17209)
  t221 = (v17939 * v14627)
  t222 = (v17929 - v17947)
  t223 = (v17959 + v17951)
  t224 = -(v17947)
  t225 = (v18005 + v17989)
  t226 = (v18404 * v18412)
  t227 = (v18426 - v18418)
  t228 = (v18436 + v18428)
  t229 = (v18452 - v18418)
  t230 = (v18472 + v18470)
  t231 = (v18418 + v13426)
  t232 = (v18498 + v18490)
  t233 = (v18563 * v18412)
  t234 = -(v18571)
  t235 = (v18583 + v18575)
  t236 = (v18605 + v18597)
  t237 = (v18597 - v18615)
  t238 = (v18627 + v18619)
  t239 = (v18649 + v18641)
  t240 = (v18641 - v18659)
  t241 = (v18671 + v18663)
  t242 = (v18571 + v18539)
  t243 = (v18693 + v18615)
  t244 = (v18709 + v18659)
  t245 = (v18733 + v18725)
  t246 = (v18735 + v15950)
  t247 = (v18941 * v18939)
  t248 = (v18947 >> 0x20)
  t249 = (v18956 >> 0x3c)
  t250 = (v18949 >> (zext<64>(extract<7:0>(v18958)) & 0x3f))
  t251 = (v18965 ^ v18943)
  t252 = (v18972 * v18939)
  t253 = (v18979 ^ v18937)
  t254 = (v18990 * v18983)
  t255 = -(v18992)
  t256 = (v19008 * v18983)
  t257 = -(v19010)
  t258 = (v19026 * v18983)
  t259 = -(v19028)
  t260 = (v19044 * v18983)
  t261 = -(v19046)
  t262 = (v19062 * v18983)
  t263 = (v19068 ^ v18937)
  t264 = (v19070 ^ v19064)
  t265 = (v19084 * v18983)
  t266 = (v19090 - v19086)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2051)
  t317 = extract<55:48>(v2051)
  t318 = extract<47:40>(v2051)
  t319 = extract<39:32>(v2051)
  t320 = extract<31:24>(v2051)
  t321 = extract<23:16>(v2051)
  t322 = extract<15:8>(v2051)
  t323 = extract<63:56>(v2247)
  t324 = extract<55:48>(v2247)
  t325 = extract<47:40>(v2247)
  t326 = extract<39:32>(v2247)
  t327 = extract<31:24>(v2247)
  t328 = extract<23:16>(v2247)
  t329 = extract<15:8>(v2247)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v6812)
  t352 = extract<55:48>(v6812)
  t353 = extract<47:40>(v6812)
  t354 = extract<39:32>(v6812)
  t355 = extract<31:24>(v6812)
  t356 = extract<23:16>(v6812)
  t357 = extract<15:8>(v6812)
  t358 = extract<63:56>(v6825)
  t359 = extract<55:48>(v6825)
  t360 = extract<47:40>(v6825)
  t361 = extract<39:32>(v6825)
  t362 = extract<31:24>(v6825)
  t363 = extract<23:16>(v6825)
  t364 = extract<15:8>(v6825)
  t365 = extract<63:56>(v6838)
  t366 = extract<55:48>(v6838)
  t367 = extract<47:40>(v6838)
  t368 = extract<39:32>(v6838)
  t369 = extract<31:24>(v6838)
  t370 = extract<23:16>(v6838)
  t371 = extract<15:8>(v6838)
  t372 = extract<63:56>(v6851)
  t373 = extract<55:48>(v6851)
  t374 = extract<47:40>(v6851)
  t375 = extract<39:32>(v6851)
  t376 = extract<31:24>(v6851)
  t377 = extract<23:16>(v6851)
  t378 = extract<15:8>(v6851)
  t379 = extract<63:56>(v6916)
  t380 = extract<55:48>(v6916)
  t381 = extract<47:40>(v6916)
  t382 = extract<39:32>(v6916)
  t383 = extract<31:24>(v6916)
  t384 = extract<23:16>(v6916)
  t385 = extract<15:8>(v6916)
  t386 = extract<63:56>(v9388)
  t387 = extract<55:48>(v9388)
  t388 = extract<47:40>(v9388)
  t389 = extract<39:32>(v9388)
  t390 = extract<31:24>(v9388)
  t391 = extract<23:16>(v9388)
  t392 = extract<15:8>(v9388)
  t393 = extract<63:56>(v9557)
  t394 = extract<55:48>(v9557)
  t395 = extract<47:40>(v9557)
  t396 = extract<39:32>(v9557)
  t397 = extract<31:24>(v9557)
  t398 = extract<23:16>(v9557)
  t399 = extract<15:8>(v9557)
  t400 = extract<63:56>(v10827)
  t401 = extract<55:48>(v10827)
  t402 = extract<47:40>(v10827)
  t403 = extract<39:32>(v10827)
  t404 = extract<31:24>(v10827)
  t405 = extract<23:16>(v10827)
  t406 = extract<15:8>(v10827)
  t407 = extract<63:56>(v11141)
  t408 = extract<55:48>(v11141)
  t409 = extract<47:40>(v11141)
  t410 = extract<39:32>(v11141)
  t411 = extract<31:24>(v11141)
  t412 = extract<23:16>(v11141)
  t413 = extract<15:8>(v11141)
  t414 = extract<31:0>(v11463)
  t415 = (v11467 & 0x1fffff)
  t416 = extract<31:24>(v11470)
  t417 = extract<23:16>(v11470)
  t418 = extract<15:8>(v11470)
  t419 = (v11500 & 0x1fffff)
  t420 = (v11511 + 0x78)
  t421 = (v11514 & 0x1fffff)
  t422 = extract<31:0>(v11533)
  t423 = extract<63:56>(v11533)
  t424 = extract<55:48>(v11533)
  t425 = extract<47:40>(v11533)
  t426 = extract<39:32>(v11533)
  t427 = extract<31:24>(v11533)
  t428 = extract<23:16>(v11533)
  t429 = extract<15:8>(v11533)
  t430 = (v11540 & 0x1fffff)
  t431 = extract<31:24>(v11556)
  t432 = extract<23:16>(v11556)
  t433 = extract<15:8>(v11556)
  t434 = -(v11503)
  t435 = extract<31:0>((v11606 + v11543))
  t436 = (v11608 & 0x1fffff)
  t437 = (v11523 - 0x78)
  t438 = (v11608 + extract<31:0>(v11644))
  t439 = extract<31:0>(v11673)
  t440 = extract<63:56>(v11673)
  t441 = extract<55:48>(v11673)
  t442 = extract<47:40>(v11673)
  t443 = extract<39:32>(v11673)
  t444 = extract<31:24>(v11673)
  t445 = extract<23:16>(v11673)
  t446 = extract<15:8>(v11673)
  t447 = (v11680 & 0x1fffff)
  t448 = extract<31:24>(v11698)
  t449 = extract<23:16>(v11698)
  t450 = extract<15:8>(v11698)
  t451 = -(v11621)
  t452 = extract<31:0>(v11773)
  t453 = (v11775 & extract<31:0>(v11606))
  t454 = (v11778 | extract<31:0>(v11757))
  t455 = (v11786 + extract<31:0>(v11683))
  t456 = (v11794 & 0x1fffff)
  t457 = (v11646 & 0x1fffff)
  t458 = (extract<31:0>(v11835) & extract<31:0>(v11644))
  t459 = (v11837 + v11794)
  t460 = (v11646 | v11845)
  t461 = extract<63:56>(v11463)
  t462 = extract<55:48>(v11463)
  t463 = extract<47:40>(v11463)
  t464 = extract<39:32>(v11463)
  t465 = extract<31:24>(v11463)
  t466 = extract<23:16>(v11463)
  t467 = extract<15:8>(v11463)
  t468 = extract<31:0>(v11898)
  t469 = extract<63:56>(v11898)
  t470 = extract<55:48>(v11898)
  t471 = extract<47:40>(v11898)
  t472 = extract<39:32>(v11898)
  t473 = extract<31:24>(v11898)
  t474 = extract<23:16>(v11898)
  t475 = extract<15:8>(v11898)
  t476 = -(v11813)
  t477 = (v11854 & 0x1fffff)
  t478 = ((((v11638 == 1) ? 0x1 : 0x0) & ((v11994 == 1) ? 0x1 : 0x0)) ^ (((((v11964 == 1) ? 0x1 : 0x0) & ((((~(v11751) & ~(v11755)) == 1) ? 0x1 : 0x0) | (((v11771 == 1) ? 0x1 : 0x0) & (((~(v11600) & ~(v11604)) == 1) ? 0x1 : 0x0)))) | (((~(v11937) & ~(v11941)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v11898)))
  t479 = zext<?>(v12012)
  t480 = extract<63:56>(v12126)
  t481 = extract<55:48>(v12126)
  t482 = extract<47:40>(v12126)
  t483 = extract<39:32>(v12126)
  t484 = extract<31:24>(v12126)
  t485 = extract<23:16>(v12126)
  t486 = extract<15:8>(v12126)
  t487 = extract<63:56>(v12153)
  t488 = extract<55:48>(v12153)
  t489 = extract<47:40>(v12153)
  t490 = extract<39:32>(v12153)
  t491 = extract<31:24>(v12153)
  t492 = extract<23:16>(v12153)
  t493 = extract<15:8>(v12153)
  t494 = extract<63:56>(v12170)
  t495 = extract<55:48>(v12170)
  t496 = extract<47:40>(v12170)
  t497 = extract<39:32>(v12170)
  t498 = extract<31:24>(v12170)
  t499 = extract<23:16>(v12170)
  t500 = extract<15:8>(v12170)
  t501 = extract<63:56>(v12197)
  t502 = extract<55:48>(v12197)
  t503 = extract<47:40>(v12197)
  t504 = extract<39:32>(v12197)
  t505 = extract<31:24>(v12197)
  t506 = extract<23:16>(v12197)
  t507 = extract<15:8>(v12197)
  t508 = extract<31:0>((0x78 + v11463))
  t509 = (v12216 & 0x1fffff)
  t510 = (v12221 - v11470)
  t511 = (extract<31:0>(v12237) + zext<?>(v12231))
  t512 = (v12239 & 0x1fffff)
  t513 = (v12264 - v11556)
  t514 = (extract<31:0>(v12280) + zext<?>(v12274))
  t515 = (v12282 & 0x1fffff)
  t516 = (v11698 - v12316)
  t517 = ((((~(v12326) & ~(v12330)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v11898))
  t518 = zext<?>(v12341)
  t519 = (extract<31:0>(v13300) + 0x88)
  t520 = (v13302 & 0x1fffff)
  t521 = (v13313 - v11470)
  t522 = (extract<31:0>(v13329) + zext<?>(v13323))
  t523 = (v13331 & 0x1fffff)
  t524 = (v13356 - v11556)
  t525 = (extract<31:0>(v13374) + zext<?>(v13368))
  t526 = (v13376 & 0x1fffff)
  t527 = (v11698 - v13410)
  t528 = extract<63:56>(v13439)
  t529 = extract<55:48>(v13439)
  t530 = extract<47:40>(v13439)
  t531 = extract<39:32>(v13439)
  t532 = extract<31:24>(v13439)
  t533 = extract<23:16>(v13439)
  t534 = extract<15:8>(v13439)
  t535 = extract<63:56>(v13452)
  t536 = extract<55:48>(v13452)
  t537 = extract<47:40>(v13452)
  t538 = extract<39:32>(v13452)
  t539 = extract<31:24>(v13452)
  t540 = extract<23:16>(v13452)
  t541 = extract<15:8>(v13452)
  t542 = extract<63:56>(v13478)
  t543 = extract<55:48>(v13478)
  t544 = extract<47:40>(v13478)
  t545 = extract<39:32>(v13478)
  t546 = extract<31:24>(v13478)
  t547 = extract<23:16>(v13478)
  t548 = extract<15:8>(v13478)
  t549 = extract<63:56>(v13491)
  t550 = extract<55:48>(v13491)
  t551 = extract<47:40>(v13491)
  t552 = extract<39:32>(v13491)
  t553 = extract<31:24>(v13491)
  t554 = extract<23:16>(v13491)
  t555 = extract<15:8>(v13491)
  t556 = extract<63:56>(v13504)
  t557 = extract<55:48>(v13504)
  t558 = extract<47:40>(v13504)
  t559 = extract<39:32>(v13504)
  t560 = extract<31:24>(v13504)
  t561 = extract<23:16>(v13504)
  t562 = extract<15:8>(v13504)
  t563 = ((((~(v13420) & ~(v13424)) == 1) ? 0x1 : 0x0) ^ v11925)
  t564 = zext<?>(v13595)
  t565 = extract<31:0>(v14235)
  t566 = extract<31:0>(v14295)
  t567 = (v14358 - v14365)
  t568 = ((v14373 == 0) ? 0x1 : 0x0)
  t569 = extract<31:0>(v14400)
  t570 = (v14439 - v14446)
  t571 = ((v14454 == 0) ? 0x1 : 0x0)
  t572 = extract<31:0>(v14479)
  t573 = extract<31:0>(v14456)
  t574 = (v14518 - v14535)
  t575 = ((v14543 == 0) ? 0x1 : 0x0)
  t576 = ((((v14454 == 0) ? 0x1 : 0x0) | ((v14373 == 0) ? 0x1 : 0x0)) | ((v14543 == 0) ? 0x1 : 0x0))
  t577 = zext<?>(v14620)
  t578 = (v14621 & 0x1)
  t579 = extract<63:56>(v14627)
  t580 = extract<55:48>(v14627)
  t581 = extract<47:40>(v14627)
  t582 = extract<39:32>(v14627)
  t583 = extract<31:24>(v14626)
  t584 = extract<23:16>(v14626)
  t585 = extract<15:8>(v14626)
  t586 = extract<63:56>(v14717)
  t587 = extract<55:48>(v14717)
  t588 = extract<47:40>(v14717)
  t589 = extract<39:32>(v14717)
  t590 = extract<31:24>(v14717)
  t591 = extract<23:16>(v14717)
  t592 = extract<15:8>(v14717)
  t593 = extract<63:56>(v15230)
  t594 = extract<55:48>(v15230)
  t595 = extract<47:40>(v15230)
  t596 = extract<39:32>(v15230)
  t597 = extract<31:24>(v15230)
  t598 = extract<23:16>(v15230)
  t599 = extract<15:8>(v15230)
  t600 = extract<63:56>(v14901)
  t601 = extract<55:48>(v14901)
  t602 = extract<47:40>(v14901)
  t603 = extract<39:32>(v14901)
  t604 = extract<31:24>(v14901)
  t605 = extract<23:16>(v14901)
  t606 = extract<15:8>(v14901)
  t607 = extract<63:56>(v15950)
  t608 = extract<55:48>(v15950)
  t609 = extract<47:40>(v15950)
  t610 = extract<39:32>(v15950)
  t611 = extract<31:24>(v15950)
  t612 = extract<23:16>(v15950)
  t613 = extract<15:8>(v15950)
  t614 = extract<63:56>(v16081)
  t615 = extract<55:48>(v16081)
  t616 = extract<47:40>(v16081)
  t617 = extract<39:32>(v16081)
  t618 = extract<31:24>(v16081)
  t619 = extract<23:16>(v16081)
  t620 = extract<15:8>(v16081)
  t621 = (extract<31:0>(v16117) + 0x90)
  t622 = (v16119 & 0x1fffff)
  t623 = (v16130 - 0x90)
  t624 = (extract<31:0>(v16155) + extract<31:0>(v16153))
  t625 = (v16157 & 0x1fffff)
  t626 = (extract<31:0>(v16196) & extract<31:0>(v16153))
  t627 = (v16198 + extract<31:0>(v11673))
  t628 = (v16157 | v16206)
  t629 = (v16224 & 0x1fffff)
  t630 = ((((v16147 == 1) ? 0x1 : 0x0) & ((v16251 == 1) ? 0x1 : 0x0)) ^ v11925)
  t631 = zext<?>(v16269)
  t632 = extract<63:56>(v16460)
  t633 = extract<55:48>(v16460)
  t634 = extract<47:40>(v16460)
  t635 = extract<39:32>(v16460)
  t636 = extract<31:24>(v16460)
  t637 = extract<23:16>(v16460)
  t638 = extract<15:8>(v16460)
  t639 = extract<63:56>(v16649)
  t640 = extract<55:48>(v16649)
  t641 = extract<47:40>(v16649)
  t642 = extract<39:32>(v16649)
  t643 = extract<31:24>(v16649)
  t644 = extract<23:16>(v16649)
  t645 = extract<15:8>(v16649)
  t646 = extract<63:56>(v16748)
  t647 = extract<55:48>(v16748)
  t648 = extract<47:40>(v16748)
  t649 = extract<39:32>(v16748)
  t650 = extract<31:24>(v16748)
  t651 = extract<23:16>(v16748)
  t652 = extract<15:8>(v16748)
  t653 = ((((v14543 == 0) ? 0x1 : 0x0) | ((v14454 == 0) ? 0x1 : 0x0)) | ((v14373 == 0) ? 0x1 : 0x0))
  t654 = zext<?>(v17190)
  t655 = (v17191 & 0x1)
  t656 = (0x1 | v17194)
  t657 = extract<63:56>(v17217)
  t658 = extract<55:48>(v17217)
  t659 = extract<47:40>(v17217)
  t660 = extract<39:32>(v17217)
  t661 = extract<31:24>(v17209)
  t662 = extract<23:16>(v17209)
  t663 = extract<15:8>(v17209)
  t664 = extract<63:56>(v16987)
  t665 = extract<55:48>(v16987)
  t666 = extract<47:40>(v16987)
  t667 = extract<39:32>(v16987)
  t668 = extract<31:24>(v16987)
  t669 = extract<23:16>(v16987)
  t670 = extract<15:8>(v16987)
  t671 = extract<63:56>(v18009)
  t672 = extract<55:48>(v18009)
  t673 = extract<47:40>(v18009)
  t674 = extract<39:32>(v18009)
  t675 = extract<31:24>(v18009)
  t676 = extract<23:16>(v18009)
  t677 = extract<15:8>(v18009)
  t678 = extract<63:56>(v18514)
  t679 = extract<55:48>(v18514)
  t680 = extract<47:40>(v18514)
  t681 = extract<39:32>(v18514)
  t682 = extract<31:24>(v18514)
  t683 = extract<23:16>(v18514)
  t684 = extract<15:8>(v18514)
  t685 = extract<63:56>(v18799)
  t686 = extract<55:48>(v18799)
  t687 = extract<47:40>(v18799)
  t688 = extract<39:32>(v18799)
  t689 = extract<31:24>(v18799)
  t690 = extract<23:16>(v18799)
  t691 = extract<15:8>(v18799)
  t692 = extract<63:56>(v18819)
  t693 = extract<55:48>(v18819)
  t694 = extract<47:40>(v18819)
  t695 = extract<39:32>(v18819)
  t696 = extract<31:24>(v18819)
  t697 = extract<23:16>(v18819)
  t698 = extract<15:8>(v18819)
  t699 = extract<63:56>(v18777)
  t700 = extract<55:48>(v18777)
  t701 = extract<47:40>(v18777)
  t702 = extract<39:32>(v18777)
  t703 = extract<31:24>(v18777)
  t704 = extract<23:16>(v18777)
  t705 = extract<15:8>(v18777)
  t706 = extract<63:56>(v18811)
  t707 = extract<55:48>(v18811)
  t708 = extract<47:40>(v18811)
  t709 = extract<39:32>(v18811)
  t710 = extract<31:24>(v18811)
  t711 = extract<23:16>(v18811)
  t712 = extract<15:8>(v18811)
  t713 = extract<7:0>(v19086)
  t714 = (0x2 * extract<7:0>(v19086))
  t715 = (0x3 * extract<7:0>(v19086))
  t716 = (0x4 * extract<7:0>(v19086))
  t717 = (0x5 * extract<7:0>(v19086))
  t718 = (0x6 * extract<7:0>(v19086))
  t719 = (0x7 * extract<7:0>(v19086))
  t720 = (0x8 * extract<7:0>(v19086))
  t721 = (0x9 * extract<7:0>(v19086))
  t722 = (0xa * extract<7:0>(v19086))
  t723 = (0xb * extract<7:0>(v19086))
  t724 = (0xc * extract<7:0>(v19086))
  t725 = (0xd * extract<7:0>(v19086))
  t726 = (0xe * extract<7:0>(v19086))
  t727 = (0xf * extract<7:0>(v19086))
  t728 = (0x10 * extract<7:0>(v19086))
  t729 = (0x11 * extract<7:0>(v19086))
  t730 = (0x12 * extract<7:0>(v19086))
  t731 = (0x13 * extract<7:0>(v19086))
  t732 = (0x14 * extract<7:0>(v19086))
  t733 = (0x15 * extract<7:0>(v19086))
  t734 = (0x16 * extract<7:0>(v19086))
  t735 = (0x17 * extract<7:0>(v19086))
  t736 = (0x18 * extract<7:0>(v19086))
  t737 = (0x19 * extract<7:0>(v19086))
  t738 = (0x1a * extract<7:0>(v19086))
  t739 = (0x1b * extract<7:0>(v19086))
  t740 = (0x1c * extract<7:0>(v19086))
  t741 = (0x1d * extract<7:0>(v19086))
  t742 = (0x1e * extract<7:0>(v19086))
  t743 = (0x1f * extract<7:0>(v19086))
  t744 = (0x20 * extract<7:0>(v19086))
  t745 = (0x21 * extract<7:0>(v19086))
  t746 = (0x22 * extract<7:0>(v19086))
  t747 = (0x23 * extract<7:0>(v19086))
  t748 = (0x24 * extract<7:0>(v19086))
  t749 = (0x25 * extract<7:0>(v19086))
  t750 = (0x26 * extract<7:0>(v19086))
  t751 = (0x27 * extract<7:0>(v19086))
  t752 = (0x28 * extract<7:0>(v19086))
  t753 = (0x29 * extract<7:0>(v19086))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18130c26b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180707c63: mov rbp, rsp
    rbp = v2770;

    // 0x180707c6d: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180707c81: mov r8, r12
    r8 = v2673;

    // 0x180707c94: mov rdi, rax
    rdi = v2792;

    // 0x180707c97: mov rsi, rax
    rsi = v2792;

    // 0x180707cb7: mov rdi, rcx
    rdi = v2891;

    // 0x180707cbe: or rdx, rdi
    rdx = v2829;

    // 0x180707cc1: mov rdi, rsi
    rdi = v2838;

    // 0x180707cee: or rdx, rax
    rdx = v2964;

    // 0x180707cfb: mov rdi, rsi
    rdi = v2838;

    // 0x180707cfe: xor rdi, r9
    rdi = v2978;

    // 0x180707d05: mov rax, rdi
    rax = v2989;

    // 0x180707d0c: mov r14, qword ptr [r8 + 0x198]
    r14 = v2731;

    // 0x180707d1e: mov r8, rdi
    r8 = v2989;

    // 0x180707d39: mov r11, rsi
    r11 = v2838;

    // 0x180707d3c: xor r11, r10
    r11 = v3048;

    // 0x180707d43: mov rax, r11
    rax = v3059;

    // 0x180707d4a: mov rdi, r11
    rdi = v3059;

    // 0x180707d70: mov r10, rsi
    r10 = v2838;

    // 0x180707d73: xor r10, r9
    r10 = v3114;

    // 0x180707d7a: mov rax, r10
    rax = v3125;

    // 0x180707d81: mov r11, r10
    r11 = v3125;

    // 0x180707dcc: mov r9, rsi
    r9 = v2838;

    // 0x180707dcf: xor r9, r8
    r9 = v3214;

    // 0x180707dd6: mov rax, r9
    rax = v3225;

    // 0x180707ddd: mov r10, r9
    r10 = v3225;

    // 0x180707e18: mov rcx, rax
    rcx = v3308;

    // 0x180707e1b: mov r11, rax
    r11 = v3308;

    // 0x180707e25: add rcx, rdx
    rcx = v2971;

    // 0x180707e70: mov rcx, rsi
    rcx = v2838;

    // 0x180707e9a: or r15, rax
    r15 = v3425;

    // 0x180707e9f: mov rax, rsi
    rax = v2838;

    // 0x180707ec2: or r15, rax
    r15 = v3560;

    // 0x180707ecf: mov rdi, rsi
    rdi = v2838;

    // 0x180707ed2: xor rdi, rdx
    rdi = v3574;

    // 0x180707ed9: mov rax, rdi
    rax = v3585;

    // 0x180707eeb: mov r8, rdi
    r8 = v3585;

    // 0x180707f00: mov r9, r8
    r9 = v3642;

    // 0x180707f0d: mov rdi, rsi
    rdi = v2838;

    // 0x180707f10: xor rdi, rdx
    rdi = v3648;

    // 0x180707f17: mov rax, rdi
    rax = v3659;

    // 0x180707f1e: mov r8, rdi
    r8 = v3659;

    // 0x180707f33: mov rdx, r11
    rdx = v3312;

    // 0x180707f3c: mov r11, r9
    r11 = v3646;

    // 0x180707f6a: mov r8, rsi
    r8 = v2838;

    // 0x180707f6d: xor r8, rdi
    r8 = v3760;

    // 0x180707f74: mov rax, r8
    rax = v3771;

    // 0x180707f7b: mov r9, r8
    r9 = v3771;

    // 0x180707fb7: mov r10, rax
    r10 = v3864;

    // 0x180707fcb: mov r8, rsi
    r8 = v2838;

    // 0x180707fce: xor r8, rdi
    r8 = v3879;

    // 0x180707fd5: mov rax, r8
    rax = v3890;

    // 0x180707fdc: mov r9, r8
    r9 = v3890;

    // 0x180708024: imul rdx, rax
    rdx = v3705;

    // 0x180708028: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3326;

    // 0x18070802f: add r15, rdx
    r15 = v4001;

    // 0x180708032: imul r15, qword ptr [rbp - 0x38]
    r15 = v4015;

    // 0x18070806d: mov rax, rsi
    rax = v2838;

    // 0x18070807a: mov rdx, rsi
    rdx = v2838;

    // 0x180708098: mov rdx, rcx
    rdx = v4162;

    // 0x18070809f: or r12, rdx
    r12 = v4102;

    // 0x1807080a2: mov rdx, rsi
    rdx = v2838;

    // 0x1807080d9: mov rdi, rsi
    rdi = v2838;

    // 0x1807080dc: xor rdi, r9
    rdi = v4242;

    // 0x1807080e3: mov rax, rdi
    rax = v4253;

    // 0x1807080f5: mov r8, rdi
    r8 = v4253;

    // 0x180708103: or r12, r10
    r12 = v4235;

    // 0x180708110: mov rax, rsi
    rax = v2838;

    // 0x180708113: xor rax, r10
    rax = v4310;

    // 0x18070811a: mov rdx, rax
    rdx = v4321;

    // 0x180708121: mov r11, rax
    r11 = v4321;

    // 0x18070816c: mov rdi, rsi
    rdi = v2838;

    // 0x18070816f: xor rdi, rdx
    rdi = v4421;

    // 0x180708176: mov rax, rdi
    rax = v4432;

    // 0x18070817d: mov r8, rdi
    r8 = v4432;

    // 0x18070819c: mov r9, r11
    r9 = v4372;

    // 0x1807081bf: mov r11, rax
    r11 = v4527;

    // 0x1807081d3: mov rdi, rsi
    rdi = v2838;

    // 0x1807081d6: xor rdi, rdx
    rdi = v4542;

    // 0x1807081dd: mov rax, rdi
    rax = v4553;

    // 0x1807081e4: mov r8, rdi
    r8 = v4553;

    // 0x180708230: mov rax, rcx
    rax = v4653;

    // 0x180708236: imul rax, rdx
    rax = v4657;

    // 0x180708241: add r12, rax
    r12 = v4665;

    // 0x180708244: mov r8, rcx
    r8 = v4653;

    // 0x180708247: mov rdi, rsi
    rdi = v2838;

    // 0x18070824a: sub r8, rsi
    r8 = v4696;

    // 0x18070824d: mov r9, qword ptr [rbp - 0x40]
    r9 = v3290;

    // 0x180708251: mov rax, r9
    rax = v4708;

    // 0x180708258: mov r10, qword ptr [rbp - 0x60]
    r10 = v3983;

    // 0x18070825c: mov rcx, r10
    rcx = v4716;

    // 0x18070825f: imul rcx, r8
    rcx = v4700;

    // 0x180708263: sub rcx, rax
    rcx = v4720;

    // 0x180708266: imul r8, rdx
    r8 = v4700;

    // 0x18070826a: sub r8, rax
    r8 = v4732;

    // 0x18070826d: add rax, rsi
    rax = v2838;

    // 0x180708277: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3392;

    // 0x18070827b: imul rcx, rsi
    rcx = v4724;

    // 0x18070827f: add rax, rcx
    rax = v4765;

    // 0x18070828c: mov r11, r8
    r11 = v4788;

    // 0x1807082b9: imul rdx, rsi
    rdx = v4826;

    // 0x1807082dd: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2673;

    // 0x1807082e4: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2234;

    // 0x180708302: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4069;

    // 0x180708309: imul r8, rbx
    r8 = v4865;

    // 0x18070834b: mov r11, rbx
    r11 = v4914;

    // 0x18070835f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2840;

    // 0x180708371: or rax, rcx
    rax = v5013;

    // 0x180708379: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2911;

    // 0x180708394: or rax, rcx
    rax = v5092;

    // 0x18070839e: mov rcx, r8
    rcx = v5106;

    // 0x1807083a8: add rcx, rax
    rcx = v5099;

    // 0x1807083ab: mov rdi, rcx
    rdi = v5122;

    // 0x1807083c0: mov r12, qword ptr [rbp - 0x48]
    r12 = v3434;

    // 0x1807083c8: mov rdx, rcx
    rdx = v5162;

    // 0x1807083cf: or rsi, rdx
    rsi = v5136;

    // 0x1807083dd: mov r15, qword ptr [rbp - 0x70]
    r15 = v3515;

    // 0x1807083f5: mov rcx, rsi
    rcx = v5173;

    // 0x1807083fb: or rcx, rax
    rcx = v5219;

    // 0x1807083fe: mov rdx, r8
    rdx = v5106;

    // 0x180708401: mov rax, r8
    rax = v5106;

    // 0x180708407: imul rax, r10
    rax = v5237;

    // 0x180708415: add rcx, rax
    rcx = v5245;

    // 0x180708418: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3392;

    // 0x18070841c: imul rcx, rsi
    rcx = v5268;

    // 0x180708420: mov r8, rcx
    r8 = v5278;

    // 0x180708437: mov rax, qword ptr [rbp - 0x18]
    rax = v4111;

    // 0x180708444: or r13, rax
    r13 = v5297;

    // 0x18070844d: mov rax, qword ptr [rbp - 0x10]
    rax = v4182;

    // 0x180708467: or r13, rax
    r13 = v5374;

    // 0x18070846a: mov rax, rdx
    rax = v5233;

    // 0x180708470: imul rax, qword ptr [rbp - 0x58]
    rax = v5390;

    // 0x180708478: add r13, rax
    r13 = v5398;

    // 0x180708484: mov r9, r14
    r9 = v3002;

    // 0x1807084aa: mov r14, r11
    r14 = v5005;

    // 0x1807084b3: mov rax, qword ptr [rbp - 0xa0]
    rax = v2838;

    // 0x1807084d2: mov rbx, r11
    rbx = v5569;

    // 0x1807084d9: or rcx, rbx
    rcx = v5545;

    // 0x1807084e8: mov r11, qword ptr [rbp - 0x80]
    r11 = v2911;

    // 0x180708503: or rcx, rdx
    rcx = v5624;

    // 0x18070850d: mov rdi, r8
    rdi = v5638;

    // 0x180708518: add rdi, rcx
    rdi = v5631;

    // 0x180708536: or rcx, rdx
    rcx = v5666;

    // 0x18070855b: or rcx, rdx
    rcx = v5743;

    // 0x18070855e: mov rdx, r8
    rdx = v5638;

    // 0x180708561: mov r15, r8
    r15 = v5638;

    // 0x180708567: imul rdx, r10
    rdx = v5761;

    // 0x18070856e: add rcx, rdx
    rcx = v5769;

    // 0x180708571: mov r8, qword ptr [rbp - 0x38]
    r8 = v3392;

    // 0x180708575: imul rcx, r8
    rcx = v5781;

    // 0x180708580: mov r10, rdx
    r10 = v5795;

    // 0x180708583: mov rsi, rdx
    rsi = v5795;

    // 0x180708596: mov rbx, r14
    rbx = v5517;

    // 0x180708599: imul r10, r14
    r10 = v5828;

    // 0x1807085de: mov r8, qword ptr [rbp - 0x18]
    r8 = v4111;

    // 0x1807085ee: or rax, rcx
    rax = v5926;

    // 0x1807085f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4182;

    // 0x180708611: or rax, rcx
    rax = v6005;

    // 0x180708614: mov rdi, r15
    rdi = v5759;

    // 0x180708617: mov rcx, r15
    rcx = v5759;

    // 0x180708620: mov r14, qword ptr [rbp - 0x58]
    r14 = v4646;

    // 0x180708624: imul rcx, r14
    rcx = v6023;

    // 0x18070864c: imul rcx, rbx
    rcx = v6045;

    // 0x180708657: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2838;

    // 0x18070866f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2840;

    // 0x18070867f: or rsi, rcx
    rsi = v6106;

    // 0x180708685: mov rcx, r11
    rcx = v5603;

    // 0x18070869f: or rsi, rcx
    rsi = v6172;

    // 0x1807086a2: mov rdx, r15
    rdx = v5759;

    // 0x1807086ad: mov rcx, rsi
    rcx = v6188;

    // 0x1807086b0: mov r10, rsi
    r10 = v6188;

    // 0x1807086ba: mov r9, rcx
    r9 = v6224;

    // 0x1807086d8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3434;

    // 0x1807086de: mov rbx, rsi
    rbx = v6275;

    // 0x1807086e5: or r11, rbx
    r11 = v6249;

    // 0x1807086f3: mov r15, qword ptr [rbp - 0x70]
    r15 = v3515;

    // 0x18070870e: or r11, rcx
    r11 = v6336;

    // 0x180708711: mov rcx, rdi
    rcx = v6019;

    // 0x180708714: mov rbx, rdi
    rbx = v6019;

    // 0x18070871a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3983;

    // 0x18070871e: imul rcx, rdi
    rcx = v6354;

    // 0x180708725: mov r11, r9
    r11 = v6232;

    // 0x180708728: sub r11, rdx
    r11 = v6376;

    // 0x18070872b: add rdx, r10
    rdx = v6211;

    // 0x180708731: mov r10, qword ptr [rbp - 0x38]
    r10 = v3392;

    // 0x180708735: imul rcx, r10
    rcx = v6394;

    // 0x18070875b: or rax, rdx
    rax = v6429;

    // 0x180708764: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4182;

    // 0x18070877f: or rax, rdx
    rax = v6506;

    // 0x180708782: mov rdx, rbx
    rdx = v6352;

    // 0x180708788: imul rdx, r14
    rdx = v6522;

    // 0x180708795: mov r9, rdx
    r9 = v6550;

    // 0x1807087a2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5429;

    // 0x1807087cd: imul rdx, r10
    rdx = v6601;

    // 0x18070880c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4069;

    // 0x180708813: imul rsi, r8
    rsi = v6651;

    // 0x18070883e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3434;

    // 0x18070884b: or rdx, rcx
    rdx = v6729;

    // 0x180708854: mov rax, qword ptr [rbp - 0x78]
    rax = v3326;

    // 0x180708858: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4023;

    // 0x180708867: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x18070886e: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x180708875: mov rcx, qword ptr [r11 + 0x78]
    rcx = v2048;

    // 0x180708880: mov rcx, qword ptr [r11 + 0x80]
    rcx = v2049;

    // 0x18070888e: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x18070889c: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2058;

    // 0x1807088dc: mov rcx, qword ptr [r11 + 0x178]
    rcx = v2057;

    // 0x1807088ff: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4947;

    // 0x18070891f: or rdx, rax
    rdx = v6959;

    // 0x180708922: mov rax, rbx
    rax = v6352;

    // 0x180708928: imul rax, rdi
    rax = v6984;

    // 0x180708936: mov r9, qword ptr [rbp - 0x100]
    r9 = v4971;

    // 0x180708946: imul rdx, r10
    rdx = v7016;

    // 0x180708959: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4111;

    // 0x180708966: or rax, rsi
    rax = v7032;

    // 0x18070896c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4182;

    // 0x180708989: or rax, rsi
    rax = v7098;

    // 0x180708992: imul rbx, r14
    rbx = v7121;

    // 0x1807089a3: add rdx, rax
    rdx = v7157;

    // 0x1807089b4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5429;

    // 0x1807089e3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6188;

    // 0x1807089ea: mov rcx, rsi
    rcx = v7238;

    // 0x1807089ed: sbb rcx, r12
    rcx = v7267;

    // 0x1807089f0: imul rcx, r10
    rcx = v7269;

    // 0x1807089f4: imul rax, r10
    rax = v7259;

    // 0x1807089f8: mov rsi, rax
    rsi = v7281;

    // 0x1807089fe: mov r9, rcx
    r9 = v7277;

    // 0x180708a01: adc r9, r12
    r9 = v7295;

    // 0x180708a25: sbb rbx, r12
    rbx = v7333;

    // 0x180708a2b: sbb rbx, rcx
    rbx = v7335;

    // 0x180708a4c: imul rcx, r8
    rcx = v7361;

    // 0x180708a61: mov rax, qword ptr [rbp - 0xd0]
    rax = v4769;

    // 0x180708a68: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4920;

    // 0x180708a6f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4990;

    // 0x180708a84: mov rsi, r12
    rsi = v6098;

    // 0x180708a87: xor rsi, rdi
    rsi = v7442;

    // 0x180708a8e: mov rax, rsi
    rax = v7453;

    // 0x180708a95: mov r9, rsi
    r9 = v7453;

    // 0x180708ab7: mov rbx, r12
    rbx = v6098;

    // 0x180708aba: xor rbx, r11
    rbx = v7495;

    // 0x180708ac1: mov rax, rbx
    rax = v7506;

    // 0x180708ac8: mov rsi, rbx
    rsi = v7506;

    // 0x180708aee: mov r15, r12
    r15 = v6098;

    // 0x180708af1: xor r15, rbx
    r15 = v7561;

    // 0x180708af8: mov rax, r15
    rax = v7572;

    // 0x180708aff: mov r11, r15
    r11 = v7572;

    // 0x180708b2e: mov rbx, r12
    rbx = v6098;

    // 0x180708b31: xor rbx, r9
    rbx = v7633;

    // 0x180708b38: mov rax, rbx
    rax = v7644;

    // 0x180708b3f: mov r15, rbx
    r15 = v7644;

    // 0x180708b85: mov rbx, r12
    rbx = v6098;

    // 0x180708b88: xor rbx, r11
    rbx = v7729;

    // 0x180708b8f: mov rax, rbx
    rax = v7740;

    // 0x180708b96: mov r15, rbx
    r15 = v7740;

    // 0x180708ba4: mov rax, qword ptr [rbp - 0xb8]
    rax = v5130;

    // 0x180708bab: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5278;

    // 0x180708be5: mov r8, r12
    r8 = v6098;

    // 0x180708be8: xor r8, rsi
    r8 = v7828;

    // 0x180708bef: mov rax, r8
    rax = v7839;

    // 0x180708bf6: mov r14, r8
    r14 = v7839;

    // 0x180708c03: shr r14, cl
    r14 = v7858;

    // 0x180708c1e: mov r8, r14
    r8 = v7903;

    // 0x180708c2c: mov rax, qword ptr [rbp - 0x28]
    rax = v5429;

    // 0x180708c30: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3392;

    // 0x180708c44: sub rsi, rdi
    rsi = v7949;

    // 0x180708c47: imul rsi, rax
    rsi = v7951;

    // 0x180708c4b: add rsi, rdi
    rsi = v7959;

    // 0x180708c5b: mov r10, r12
    r10 = v6098;

    // 0x180708c5e: xor r10, r9
    r10 = v7979;

    // 0x180708c65: mov rax, r10
    rax = v7990;

    // 0x180708c6c: mov rdi, r10
    rdi = v7990;

    // 0x180708c76: shr rdi, cl
    rdi = v8007;

    // 0x180708c97: mov r9, r12
    r9 = v6098;

    // 0x180708c9a: xor r9, r8
    r9 = v8044;

    // 0x180708ca1: mov rax, r9
    rax = v8055;

    // 0x180708ca8: mov r10, r9
    r10 = v8055;

    // 0x180708cbc: mov rax, qword ptr [rbp - 0x60]
    rax = v3983;

    // 0x180708cc0: mov r11, rdx
    r11 = v7929;

    // 0x180708cca: imul r13, rax
    r13 = v8025;

    // 0x180708cf5: mov r9, r12
    r9 = v6098;

    // 0x180708cf8: xor r9, r8
    r9 = v8160;

    // 0x180708cff: mov rax, r9
    rax = v8171;

    // 0x180708d06: mov r10, r9
    r10 = v8171;

    // 0x180708d32: mov rax, qword ptr [rbp - 0xc8]
    rax = v5855;

    // 0x180708d39: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5909;

    // 0x180708d5e: mov r11, r12
    r11 = v6098;

    // 0x180708d61: xor r11, r10
    r11 = v8265;

    // 0x180708d68: mov rax, r11
    rax = v8276;

    // 0x180708d6f: mov r15, r11
    r15 = v8276;

    // 0x180708d7c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5809;

    // 0x180708d83: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5838;

    // 0x180708d95: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6064;

    // 0x180708d9c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6083;

    // 0x180708dd4: mov rdx, rax
    rdx = v8385;

    // 0x180708de5: mov r11, r12
    r11 = v6098;

    // 0x180708de8: mov r10, r12
    r10 = v6098;

    // 0x180708deb: xor r10, r9
    r10 = v8405;

    // 0x180708df2: mov rax, r10
    rax = v8418;

    // 0x180708df9: mov r8, r10
    r8 = v8418;

    // 0x180708e16: mov rdi, r13
    rdi = v8469;

    // 0x180708e23: mov r9, r12
    r9 = v6098;

    // 0x180708e26: xor r9, rsi
    r9 = v8487;

    // 0x180708e2d: mov rax, r9
    rax = v8498;

    // 0x180708e34: mov r10, r9
    r10 = v8498;

    // 0x180708e6f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5429;

    // 0x180708e75: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4069;

    // 0x180708e7f: mov rcx, rdi
    rcx = v8485;

    // 0x180708e86: add rdi, r12
    rdi = v8485;

    // 0x180708e9d: imul rsi, rax
    rsi = v8612;

    // 0x180708eab: sub r10, r12
    r10 = v8648;

    // 0x180708ebb: mov rax, r11
    rax = v8407;

    // 0x180708ebe: xor rax, rsi
    rax = v8672;

    // 0x180708ec5: mov r9, rax
    r9 = v8683;

    // 0x180708ecc: mov r8, rax
    r8 = v8683;

    // 0x180708ef2: xor r11, rbx
    r11 = v8726;

    // 0x180708ef9: mov r14, r11
    r14 = v8735;

    // 0x180708f00: mov r10, r11
    r10 = v8735;

    // 0x180708f24: mov rax, qword ptr [rbp - 0x58]
    rax = v4646;

    // 0x180708f28: mov rdx, r15
    rdx = v8580;

    // 0x180708f31: imul r9, rax
    r9 = v8718;

    // 0x180708f5b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2838;

    // 0x180708f62: mov r11, r14
    r11 = v8864;

    // 0x180708f65: xor r11, r8
    r11 = v8862;

    // 0x180708f6c: mov rax, r11
    rax = v8875;

    // 0x180708f73: mov rbx, r11
    rbx = v8875;

    // 0x180708f81: mov rax, qword ptr [rbp - 0xe8]
    rax = v6408;

    // 0x180708f88: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6691;

    // 0x180708f8f: mov r15, qword ptr [rbp - 0x188]
    r15 = v6710;

    // 0x180708fde: mov rbx, r14
    rbx = v8864;

    // 0x180708fe1: mov rsi, r14
    rsi = v8864;

    // 0x180708fe4: xor rbx, r11
    rbx = v8986;

    // 0x180708feb: mov rax, rbx
    rax = v8999;

    // 0x180708ff2: mov r14, rbx
    r14 = v8999;

    // 0x18070900a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7169;

    // 0x18070903e: mov r14, rax
    r14 = v9103;

    // 0x18070904b: mov rbx, rsi
    rbx = v8990;

    // 0x18070904e: xor rbx, r11
    rbx = v9112;

    // 0x180709055: mov rax, rbx
    rax = v9123;

    // 0x18070905c: mov r15, rbx
    r15 = v9123;

    // 0x180709074: mov rax, r15
    rax = v9167;

    // 0x18070907b: sub rax, r12
    rax = v9176;

    // 0x18070907e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8633;

    // 0x1807090b7: add rax, rcx
    rax = v9246;

    // 0x1807090be: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v6812;

    // 0x1807090c5: mov rdi, qword ptr [rbp - 0x198]
    rdi = v6851;

    // 0x1807090cc: sub rsi, rdi
    rsi = t1;

    // 0x1807090cf: or r14, qword ptr [rbp - 0x58]
    r14 = v8807;

    // 0x1807090d3: mov r9, r14
    r9 = v9300;

    // 0x1807090e4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8103;

    // 0x1807090e8: mov r12, qword ptr [rbp - 0x40]
    r12 = v8385;

    // 0x1807090ec: or rdx, r12
    rdx = v9322;

    // 0x1807090f6: mov r11, rdx
    r11 = v9326;

    // 0x180709103: or rcx, r9
    rcx = v9307;

    // 0x180709106: mov rdx, r9
    rdx = v9307;

    // 0x18070910d: imul rcx, rsi
    rcx = v9292;

    // 0x180709111: add rcx, rdi
    rcx = t2;

    // 0x18070911e: mov r13, qword ptr [rbp - 0x28]
    r13 = v5429;

    // 0x180709142: imul r9, qword ptr [rbp - 0x20]
    r9 = v9426;

    // 0x18070914a: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6825;

    // 0x180709151: sub rsi, r9
    rsi = t3;

    // 0x18070915e: add rdi, rsi
    rdi = t4;

    // 0x180709161: mov r10, r11
    r10 = v9344;

    // 0x180709164: imul r10, rdi
    r10 = v9458;

    // 0x180709178: sub r11, r10
    r11 = t5;

    // 0x180709185: add rbx, r11
    rbx = t6;

    // 0x180709188: sub rdi, r10
    rdi = t7;

    // 0x18070918b: add r10, r9
    r10 = t8;

    // 0x18070918e: imul rbx, qword ptr [rbp - 0x30]
    rbx = v9499;

    // 0x180709193: sub rdi, rbx
    rdi = t9;

    // 0x180709196: add r10, rbx
    r10 = t10;

    // 0x1807091a3: add r9, r10
    r9 = t11;

    // 0x1807091a6: imul rdi, rdx
    rdi = v9527;

    // 0x1807091aa: add r9, rdi
    r9 = t12;

    // 0x1807091ad: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4615;

    // 0x1807091b4: or rdi, qword ptr [rbp - 0x1e8]
    rdi = v4392;

    // 0x1807091bb: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v6838;

    // 0x1807091c2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2838;

    // 0x1807091c9: sub rsi, rdx
    rsi = v9574;

    // 0x1807091cc: or rdi, qword ptr [rbp - 0x1e0]
    rdi = v4509;

    // 0x1807091d3: setne bl
    rbx = t13;

    // 0x1807091d6: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3846;

    // 0x1807091dd: or rdi, qword ptr [rbp - 0x208]
    rdi = v3731;

    // 0x1807091e4: or bl, r14b
    rbx = t13;

    // 0x1807091ec: mov r8, qword ptr [rbp - 0x140]
    r8 = v3362;

    // 0x1807091f6: or rdi, qword ptr [rbp - 0x1f8]
    rdi = v3952;

    // 0x1807091fd: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x180709204: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9269;

    // 0x180709217: setne cl
    rcx = t14;

    // 0x18070921a: or cl, r8b
    rcx = t14;

    // 0x18070921d: and cl, bl
    rcx = t14;

    // 0x180709231: add rcx, rdx
    rcx = v9576;

    // 0x18070923b: mov r10, qword ptr [rbp - 0x50]
    r10 = v6188;

    // 0x18070923f: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v6877;

    // 0x180709249: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v6864;

    // 0x180709253: mov r13, rdx
    r13 = v9576;

    // 0x180709262: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4069;

    // 0x180709281: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3392;

    // 0x180709297: mov r11, qword ptr [rbp - 0x210]
    r11 = v3864;

    // 0x1807092a8: mov rcx, rsi
    rcx = v9770;

    // 0x1807092ab: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5429;

    // 0x1807092bd: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v4527;

    // 0x1807092de: mov rax, rcx
    rax = v9919;

    // 0x1807092e1: mul rdi
    rax = v9741;

    // 0x1807092e4: mov rdi, rax
    rdi = v9928;

    // 0x1807092e7: mov r8, rdx
    r8 = v9929;

    // 0x1807092ea: mov rax, r9
    rax = v9751;

    // 0x1807092ed: imul rax, rcx
    rax = v9937;

    // 0x1807092f1: add r8, rax
    r8 = v9939;

    // 0x1807092fa: mov rax, qword ptr [rbp - 0x70]
    rax = v6903;

    // 0x1807092fe: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v7192;

    // 0x180709312: mov r14, qword ptr [rbp - 0x78]
    r14 = v6890;

    // 0x180709330: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3362;

    // 0x180709337: or rdx, rax
    rdx = v10011;

    // 0x18070933a: mov rax, r11
    rax = v9835;

    // 0x18070933f: or rax, rdx
    rax = v10029;

    // 0x180709342: mov r11, rax
    r11 = v10036;

    // 0x180709345: mul r9
    rax = v9993;

    // 0x18070934c: add rdx, r11
    rdx = v10050;

    // 0x18070934f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7307;

    // 0x180709369: sbb rsi, rdx
    rsi = v10074;

    // 0x180709386: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9846;

    // 0x180709395: sbb r14, rdx
    r14 = v10001;

    // 0x180709398: sub r9, r10
    r9 = v10128;

    // 0x18070939b: sbb r14, r11
    r14 = v10136;

    // 0x1807093a6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7219;

    // 0x1807093b7: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1807093c6: add rsi, r10
    rsi = v10124;

    // 0x1807093d4: add rsi, r9
    rsi = v10164;

    // 0x1807093fb: mov r11, qword ptr [rbp - 0x138]
    r11 = v4875;

    // 0x180709402: mov rax, r11
    rax = v10274;

    // 0x180709405: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6188;

    // 0x180709413: mov r8, qword ptr [rbp - 0x20]
    r8 = v7931;

    // 0x180709417: imul rdx, r8
    rdx = v10288;

    // 0x18070941e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6224;

    // 0x18070942b: add rdi, r13
    rdi = v10320;

    // 0x18070942e: mov r9, qword ptr [rbp - 0x110]
    r9 = v9326;

    // 0x180709435: imul r9, rdi
    r9 = v10336;

    // 0x180709449: mov rax, rsi
    rax = v10310;

    // 0x180709452: mov r9, qword ptr [rbp - 0x30]
    r9 = v8620;

    // 0x180709456: imul rdx, r9
    rdx = v10360;

    // 0x18070945a: add rax, rdx
    rax = v10388;

    // 0x180709460: imul rdi, qword ptr [rbp - 0x68]
    rdi = v10400;

    // 0x180709468: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6931;

    // 0x18070946f: sub rdx, r13
    rdx = v10420;

    // 0x180709472: mov rax, qword ptr [rbp - 0x98]
    rax = v6918;

    // 0x180709479: sbb rax, 0
    rax = v10430;

    // 0x180709481: mov rsi, rax
    rsi = v10440;

    // 0x180709484: mov rax, rcx
    rax = v9919;

    // 0x18070948a: add rax, r13
    rax = v9759;

    // 0x1807094a8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7903;

    // 0x1807094af: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8554;

    // 0x1807094c6: mov r10, qword ptr [rbp - 0x58]
    r10 = v8807;

    // 0x1807094ca: imul rax, r10
    rax = v10516;

    // 0x1807094f5: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9110;

    // 0x1807094fd: add rax, rcx
    rax = v10574;

    // 0x180709512: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7874;

    // 0x180709535: add rcx, rdx
    rcx = v10621;

    // 0x180709538: imul rcx, r8
    rcx = v10623;

    // 0x18070954c: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10645;

    // 0x180709566: sub rdx, rdi
    rdx = v10657;

    // 0x180709576: imul r8, r9
    r8 = v10689;

    // 0x18070958a: imul r9, r10
    r9 = v10711;

    // 0x1807095a2: add rax, r11
    rax = v10274;

    // 0x1807095ab: add rax, rdi
    rax = v10761;

    // 0x1807095b4: add rax, r10
    rax = v10785;

    // 0x1807095cf: pop rbp
    rbp = v2057;

    // 0x180db7036: mov rbp, rsp
    rbp = v10832;

    // 0x180db7040: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v9718;

    // 0x180db706f: or rdx, rcx
    rdx = v10878;

    // 0x180db7072: mov rsi, rdx
    rsi = v10908;

    // 0x180db7079: mov rdx, qword ptr [r12 + 0x198]
    rdx = v10588;

    // 0x180db70ba: mov rdi, rax
    rdi = v10990;

    // 0x180db70bd: mov r9, rax
    r9 = v10990;

    // 0x180db70c3: imul rdi, rcx
    rdi = v10996;

    // 0x180db70ef: mov rdi, rcx
    rdi = v11041;

    // 0x180db7103: mov r8, rax
    r8 = v11064;

    // 0x180db711e: mov rsi, rdx
    rsi = v10928;

    // 0x180db7136: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180db713e: add rax, rcx
    rax = t15;

    // 0x180db7148: mov rax, qword ptr [r12 + 0x150]
    rax = v10226;

    // 0x180db7150: add rax, rdi
    rax = v11049;

    // 0x180db715a: mov rax, qword ptr [r12 + 0x158]
    rax = v10234;

    // 0x180db716c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10412;

    // 0x180db7174: mov rax, r9
    rax = v10994;

    // 0x180db7177: sub rax, rcx
    rax = v11204;

    // 0x180db717a: mov rdi, rax
    rdi = v11206;

    // 0x180db718f: mov r8, rdx
    r8 = v11233;

    // 0x180db71c8: imul rdi, rax
    rdi = v11214;

    // 0x180db71cc: mov rdx, rax
    rdx = v11301;

    // 0x180db71e4: mov rdi, rcx
    rdi = v11202;

    // 0x180db71f5: mov rsi, rcx
    rsi = v11202;

    // 0x180db71f8: mov r8, rcx
    r8 = v11202;

    // 0x180db7216: or rcx, rax
    rcx = v11355;

    // 0x180db7220: mov rax, r9
    rax = v10994;

    // 0x180db7226: imul rax, rdx
    rax = v11440;

    // 0x180db7231: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x180db723e: mov eax, r15d
    rax = t16;

    // 0x180db7241: and eax, ebx
    rax = t17;

    // 0x180db7259: lea edi, [r11 + r15]
    rdi = t18;

    // 0x180db725d: and edi, ebx
    rdi = t19;

    // 0x180db725f: lea edx, [r11 + r15]
    rdx = t20;

    // 0x180db7263: add edx, 0x78
    rdx = t21;

    // 0x180db7266: and edx, ebx
    rdx = t22;

    // 0x180db7268: mov r8, r15
    r8 = v11463;

    // 0x180db726b: shr r8, 0x15
    r8 = t23;

    // 0x180db726f: mov esi, r8d
    rsi = t24;

    // 0x180db7272: mov r10, r8
    r10 = v11533;

    // 0x180db7279: and esi, ebx
    rsi = t25;

    // 0x180db727e: mov rsi, r11
    rsi = v11487;

    // 0x180db7295: seta r9b
    r9 = t26;

    // 0x180db7299: lea r14d, [r9 + r10]
    r14 = t27;

    // 0x180db729d: add esi, r14d
    rsi = t27;

    // 0x180db72a0: mov edi, esi
    rdi = t27;

    // 0x180db72a2: and edi, ecx
    rdi = t28;

    // 0x180db72a9: setb bl
    rbx = t29;

    // 0x180db72ac: add esi, ebx
    rsi = t30;

    // 0x180db72ae: mov rax, rsi
    rax = v11647;

    // 0x180db72b1: shl rax, 0x15
    rax = t31;

    // 0x180db72b5: or rdx, rax
    rdx = t32;

    // 0x180db72b8: mov rax, r15
    rax = v11463;

    // 0x180db72bb: shr rax, 0x2a
    rax = t33;

    // 0x180db72bf: mov ecx, eax
    rcx = t34;

    // 0x180db72c1: mov r13, rax
    r13 = v11673;

    // 0x180db72cd: and ecx, eax
    rcx = t35;

    // 0x180db72d2: mov rcx, r11
    rcx = v11487;

    // 0x180db72e9: seta r10b
    r10 = t36;

    // 0x180db72f6: sete dil
    rdi = t37;

    // 0x180db72fa: mov r14d, edi
    r14 = t38;

    // 0x180db72fd: and r14d, r9d
    r14 = t39;

    // 0x180db7300: or r14d, r10d
    r14 = t40;

    // 0x180db7303: add r14d, r13d
    r14 = t41;

    // 0x180db7306: add ecx, r14d
    rcx = t41;

    // 0x180db7309: mov r8d, ecx
    r8 = t41;

    // 0x180db730c: and r8d, eax
    r8 = t42;

    // 0x180db7317: sete al
    rax = t43;

    // 0x180db731a: and eax, ebx
    rax = t44;

    // 0x180db731c: add eax, ecx
    rax = t45;

    // 0x180db731e: or esi, eax
    rsi = t46;

    // 0x180db7320: shl rax, 0x2a
    rax = t47;

    // 0x180db732e: and rdx, rcx
    rdx = t48;

    // 0x180db7331: or rdx, rax
    rdx = t49;

    // 0x180db7334: mov r13, r15
    r13 = v11463;

    // 0x180db733e: shr r13, 0x3f
    r13 = t50;

    // 0x180db7342: mov rax, r11
    rax = v11487;

    // 0x180db7349: mov ecx, r13d
    rcx = t51;

    // 0x180db7353: xor ecx, eax
    rcx = t51;

    // 0x180db7358: seta al
    rax = t52;

    // 0x180db735b: and dil, r9b
    rdi = t53;

    // 0x180db735e: or r10b, dil
    r10 = t54;

    // 0x180db7368: sete dil
    rdi = t55;

    // 0x180db736c: and dil, r10b
    rdi = t56;

    // 0x180db736f: or dil, al
    rdi = t57;

    // 0x180db7372: xor dil, cl
    rdi = t58;

    // 0x180db737b: sete al
    rax = t59;

    // 0x180db737e: and bl, al
    rbx = t60;

    // 0x180db7380: xor bl, dil
    rbx = t61;

    // 0x180db7383: movzx eax, bl
    rax = t62;

    // 0x180db7386: shl rax, 0x3f
    rax = t63;

    // 0x180db738a: btr rdx, 0x3f
    rdx = t64;

    // 0x180db7396: sub rdx, rdi
    rdx = t65;

    // 0x180db7399: add rdx, rax
    rdx = t66;

    // 0x180db739c: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v12036;

    // 0x180db73a4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11202;

    // 0x180db73c0: mov rax, qword ptr [rbp - 0x20]
    rax = v11377;

    // 0x180db73ce: add rcx, rax
    rcx = v12086;

    // 0x180db73d1: sub rcx, rdx
    rcx = t67;

    // 0x180db73d4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v11265;

    // 0x180db73db: imul rcx, r12
    rcx = v12102;

    // 0x180db73df: add rcx, rdx
    rcx = t68;

    // 0x180db73e2: lea rdx, [rcx + rbp]
    rdx = t69;

    // 0x180db73e6: add rdx, -0x150
    rdx = t70;

    // 0x180db73f4: neg rcx
    rcx = t71;

    // 0x180db73f7: imul rcx, qword ptr [rbp - 0x50]
    rcx = v12145;

    // 0x180db7403: mov r14, qword ptr [rbp - 0x78]
    r14 = v10186;

    // 0x180db7407: mov rcx, qword ptr [r14 + 0x78]
    rcx = v9388;

    // 0x180db7412: mov rdx, rsi
    rdx = v12048;

    // 0x180db7415: sub rdx, rcx
    rdx = t72;

    // 0x180db7418: imul rdx, r12
    rdx = v12185;

    // 0x180db741c: add rdx, rcx
    rdx = t73;

    // 0x180db7426: lea esi, [r15 + 0x78]
    rsi = t74;

    // 0x180db742f: and esi, edx
    rsi = t75;

    // 0x180db7434: mov rax, qword ptr [rbp - 0x68]
    rax = v11533;

    // 0x180db7438: adc eax, 0
    rax = t76;

    // 0x180db743b: mov ecx, eax
    rcx = t76;

    // 0x180db743d: shl rax, 0x15
    rax = t77;

    // 0x180db7441: or rsi, rax
    rsi = t78;

    // 0x180db7444: and ecx, edx
    rcx = t79;

    // 0x180db7449: mov rax, qword ptr [rbp - 0x70]
    rax = v11673;

    // 0x180db744d: adc eax, 0
    rax = t80;

    // 0x180db7450: mov ecx, eax
    rcx = t80;

    // 0x180db7452: shl rax, 0x2a
    rax = t81;

    // 0x180db7460: and rsi, rdi
    rsi = t82;

    // 0x180db7463: or rsi, rax
    rsi = t83;

    // 0x180db7466: and ecx, edx
    rcx = t84;

    // 0x180db746b: seta al
    rax = t85;

    // 0x180db746e: xor al, r13b
    rax = t86;

    // 0x180db7471: movzx eax, al
    rax = t87;

    // 0x180db7474: shl rax, 0x3f
    rax = t88;

    // 0x180db7478: btr rsi, 0x3f
    rsi = t89;

    // 0x180db7484: sub rsi, rcx
    rsi = t90;

    // 0x180db7487: add rsi, rax
    rsi = t91;

    // 0x180db7494: mov r15, r11
    r15 = v11487;

    // 0x180db7497: mov rdi, r11
    rdi = v11487;

    // 0x180db749a: xor rdi, rdx
    rdi = v12373;

    // 0x180db74a1: mov rax, rdi
    rax = v12386;

    // 0x180db74a8: mov r8, qword ptr [rbp - 0x28]
    r8 = v10928;

    // 0x180db74b5: mov r10, rdi
    r10 = v12386;

    // 0x180db74d0: mov r9, r15
    r9 = v12375;

    // 0x180db74d3: xor r9, rdi
    r9 = v12445;

    // 0x180db74da: mov rax, r9
    rax = v12456;

    // 0x180db74e1: mov r13, r9
    r13 = v12456;

    // 0x180db7526: mov r10, r15
    r10 = v12375;

    // 0x180db7530: mov rdi, r15
    rdi = v12375;

    // 0x180db7533: xor rdi, rdx
    rdi = v12547;

    // 0x180db753a: mov rax, rdi
    rax = v12571;

    // 0x180db7541: mov r9, rdi
    r9 = v12571;

    // 0x180db7591: mov rdi, r10
    rdi = v12549;

    // 0x180db7594: xor rdi, rdx
    rdi = v12676;

    // 0x180db759b: mov rax, rdi
    rax = v12687;

    // 0x180db75a2: mov r9, rdi
    r9 = v12687;

    // 0x180db75f3: mov rax, qword ptr [rbp - 0xf8]
    rax = v10947;

    // 0x180db75fa: or rax, r12
    rax = v12110;

    // 0x180db75fd: lea rcx, [rsi + rbp]
    rcx = v10844;

    // 0x180db760f: mov rdx, rbx
    rdx = v12831;

    // 0x180db7615: imul rdx, rax
    rdx = v12835;

    // 0x180db7619: mov rsi, rdx
    rsi = v12843;

    // 0x180db7629: mov rdx, qword ptr [r14 + 0xc0]
    rdx = v2398;

    // 0x180db7650: mov r11, qword ptr [rbp - 0x50]
    r11 = v11233;

    // 0x180db7654: imul rax, r11
    rax = v12886;

    // 0x180db765f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10854;

    // 0x180db766e: mov rdx, rcx
    rdx = v12930;

    // 0x180db7671: mov rdi, rcx
    rdi = v12930;

    // 0x180db7682: mov rsi, rdx
    rsi = v12969;

    // 0x180db7689: or rax, rsi
    rax = v12934;

    // 0x180db768c: mov rsi, rdi
    rsi = v12943;

    // 0x180db76b5: or rdx, rax
    rdx = v13028;

    // 0x180db76bf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11041;

    // 0x180db76c6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11064;

    // 0x180db76cd: mov r9, rdi
    r9 = v12943;

    // 0x180db76d4: mov rdx, rcx
    rdx = v13084;

    // 0x180db76d7: imul rsi, r11
    rsi = v13064;

    // 0x180db770e: mov r15, qword ptr [rbp - 0xb0]
    r15 = v11202;

    // 0x180db772a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11377;

    // 0x180db7735: or rcx, rax
    rcx = v13185;

    // 0x180db773c: mov rax, rbx
    rax = v12831;

    // 0x180db7742: imul rax, qword ptr [rbp - 0xa0]
    rax = v13237;

    // 0x180db7751: mov r10, r8
    r10 = v12399;

    // 0x180db776e: mov rcx, r8
    rcx = v13286;

    // 0x180db7774: mov r11, rbx
    r11 = v12831;

    // 0x180db7777: mov rax, qword ptr [rbp - 0xe8]
    rax = v11463;

    // 0x180db777e: add eax, 0x88
    rax = t92;

    // 0x180db7788: and eax, edi
    rax = t93;

    // 0x180db778d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11533;

    // 0x180db7791: adc edx, 0
    rdx = t94;

    // 0x180db7794: mov esi, edx
    rsi = t94;

    // 0x180db7796: shl rdx, 0x15
    rdx = t95;

    // 0x180db779a: or rax, rdx
    rax = t96;

    // 0x180db779d: and esi, edi
    rsi = t97;

    // 0x180db77a7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11673;

    // 0x180db77ab: adc edx, 0
    rdx = t98;

    // 0x180db77ae: mov esi, edx
    rsi = t98;

    // 0x180db77b0: shl rdx, 0x2a
    rdx = t99;

    // 0x180db77be: and rax, rdi
    rax = t100;

    // 0x180db77c1: or rax, rdx
    rax = t101;

    // 0x180db77c4: and esi, ebx
    rsi = t102;

    // 0x180db77c9: mov rsi, qword ptr [r14]
    rsi = v9638;

    // 0x180db77d3: mov rsi, qword ptr [r14 + 8]
    rsi = v2059;

    // 0x180db77de: mov rsi, qword ptr [r14 + 0x38]
    rsi = v2050;

    // 0x180db77e9: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x180db77f4: mov rsi, qword ptr [r14 + 0x80]
    rsi = v9557;

    // 0x180db7802: mov rsi, qword ptr [r14 + 0xc8]
    rsi = v2051;

    // 0x180db7810: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2058;

    // 0x180db781e: mov rsi, qword ptr [r14 + 0x148]
    rsi = v9959;

    // 0x180db782c: mov rsi, qword ptr [r14 + 0x140]
    rsi = v9951;

    // 0x180db783a: mov rsi, qword ptr [r14 + 0x188]
    rsi = v10461;

    // 0x180db7848: mov rsi, qword ptr [r14 + 0x180]
    rsi = v10453;

    // 0x180db7856: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10908;

    // 0x180db785a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11004;

    // 0x180db7865: seta dl
    rdx = t103;

    // 0x180db7868: btr rax, 0x3f
    rax = t104;

    // 0x180db786d: sub rax, r8
    rax = t105;

    // 0x180db7870: xor dl, byte ptr [rbp - 0x118]
    rdx = t106;

    // 0x180db7876: movzx edx, dl
    rdx = t107;

    // 0x180db7879: shl rdx, 0x3f
    rdx = t108;

    // 0x180db787d: add rax, rdx
    rax = t109;

    // 0x180db7885: add rax, rcx
    rax = v13290;

    // 0x180db7888: mov rcx, r9
    rcx = v13082;

    // 0x180db789e: imul rax, qword ptr [rbp - 0xb8]
    rax = v13618;

    // 0x180db78b6: imul rsi, r12
    rsi = v13667;

    // 0x180db78c7: mov rdi, r14
    rdi = v13573;

    // 0x180db78ca: xor rdi, r9
    rdi = v13687;

    // 0x180db78d1: mov rdx, rdi
    rdx = v13698;

    // 0x180db78df: mov r8, rdi
    r8 = v13698;

    // 0x180db78fd: mov r11, rcx
    r11 = v13750;

    // 0x180db7918: mov rdi, r14
    rdi = v13573;

    // 0x180db791b: xor rdi, r10
    rdi = v13782;

    // 0x180db7922: mov rdx, rdi
    rdx = v13793;

    // 0x180db7929: mov rbx, rdi
    rbx = v13793;

    // 0x180db7947: mov rdi, r14
    rdi = v13573;

    // 0x180db794a: xor rdi, r10
    rdi = v13837;

    // 0x180db7951: mov rdx, rdi
    rdx = v13848;

    // 0x180db7958: mov r9, rdi
    r9 = v13848;

    // 0x180db7981: imul rsi, qword ptr [rbp - 0x50]
    rsi = v13913;

    // 0x180db798d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11120;

    // 0x180db7991: add rcx, r15
    rcx = v13936;

    // 0x180db7994: imul rcx, r12
    rcx = v13938;

    // 0x180db79e5: mov r9, r14
    r9 = v13573;

    // 0x180db79e8: xor r9, rsi
    r9 = v14032;

    // 0x180db79ef: mov rdx, r9
    rdx = v14054;

    // 0x180db79f6: mov r10, r9
    r10 = v14054;

    // 0x180db7a2a: xor r14, rdi
    r14 = v14121;

    // 0x180db7a31: mov rdx, r14
    rdx = v14130;

    // 0x180db7a38: mov r10, r14
    r10 = v14130;

    // 0x180db7a6c: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11463;

    // 0x180db7a73: mov rdx, r10
    rdx = v14216;

    // 0x180db7a80: xor rdx, r9
    rdx = t110;

    // 0x180db7a83: imul rdx, r9
    rdx = t111;

    // 0x180db7a87: mov rax, rdx
    rax = v14229;

    // 0x180db7a8a: shr rax, 0x3c
    rax = t112;

    // 0x180db7a8e: mov r8, rdx
    r8 = v14229;

    // 0x180db7a98: shr r8, cl
    r8 = t113;

    // 0x180db7a9b: mov ecx, eax
    rcx = t114;

    // 0x180db7a9d: shr r8, cl
    r8 = t115;

    // 0x180db7aa0: xor r8, rdx
    r8 = t116;

    // 0x180db7aa3: imul r8, r9
    r8 = t117;

    // 0x180db7aa7: mov r9, r10
    r9 = v14216;

    // 0x180db7aaa: mov rdi, r10
    rdi = v14216;

    // 0x180db7ab7: xor r9, r10
    r9 = t118;

    // 0x180db7aba: imul r9, r10
    r9 = t119;

    // 0x180db7abe: mov rax, r9
    rax = v14289;

    // 0x180db7ac1: shr rax, 0x3c
    rax = t120;

    // 0x180db7ac5: mov rdx, r9
    rdx = v14289;

    // 0x180db7acb: shr rdx, cl
    rdx = t121;

    // 0x180db7ace: mov ecx, eax
    rcx = t122;

    // 0x180db7ad0: shr rdx, cl
    rdx = t123;

    // 0x180db7ad3: xor rdx, r9
    rdx = t124;

    // 0x180db7ad6: imul rdx, r10
    rdx = t125;

    // 0x180db7ae7: xor r8, rdx
    r8 = t126;

    // 0x180db7af7: setne bl
    rbx = t127;

    // 0x180db7afd: mov rsi, rdi
    rsi = v14278;

    // 0x180db7b00: mov r10, rdi
    r10 = v14278;

    // 0x180db7b0d: xor rsi, r8
    rsi = t128;

    // 0x180db7b10: imul rsi, r8
    rsi = t129;

    // 0x180db7b14: mov rax, rsi
    rax = v14394;

    // 0x180db7b17: shr rax, 0x3c
    rax = t130;

    // 0x180db7b1b: mov r9, rsi
    r9 = v14394;

    // 0x180db7b21: shr r9, cl
    r9 = t131;

    // 0x180db7b24: mov ecx, eax
    rcx = t132;

    // 0x180db7b26: shr r9, cl
    r9 = t133;

    // 0x180db7b29: xor r9, rsi
    r9 = t134;

    // 0x180db7b2c: imul r9, r8
    r9 = t135;

    // 0x180db7b30: xor r9, rdx
    r9 = t136;

    // 0x180db7b40: setne dil
    rdi = t137;

    // 0x180db7b48: mov rsi, r10
    rsi = v14383;

    // 0x180db7b55: xor rsi, r8
    rsi = t138;

    // 0x180db7b58: imul rsi, r8
    rsi = t139;

    // 0x180db7b5c: mov rax, rsi
    rax = v14473;

    // 0x180db7b5f: shr rax, 0x3c
    rax = t140;

    // 0x180db7b63: mov r9, rsi
    r9 = v14473;

    // 0x180db7b69: shr r9, cl
    r9 = t141;

    // 0x180db7b6c: mov ecx, eax
    rcx = t142;

    // 0x180db7b6e: shr r9, cl
    r9 = t143;

    // 0x180db7b71: xor r9, rsi
    r9 = t144;

    // 0x180db7b74: imul r9, r8
    r9 = t145;

    // 0x180db7b78: xor r9, rdx
    r9 = t146;

    // 0x180db7b7b: mov edx, edi
    rdx = t147;

    // 0x180db7b7d: or dl, bl
    rdx = t148;

    // 0x180db7b8c: setne bl
    rbx = t149;

    // 0x180db7b9c: mov r8, qword ptr [rbp - 0x130]
    r8 = v12375;

    // 0x180db7ba3: xor r8, rsi
    r8 = v14551;

    // 0x180db7baa: mov rax, r8
    rax = v14562;

    // 0x180db7bb1: mov r9, r8
    r9 = v14562;

    // 0x180db7bc9: or dl, bl
    rdx = t150;

    // 0x180db7bcb: movzx edx, dl
    rdx = t151;

    // 0x180db7bce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10977;

    // 0x180db7bd5: and edx, ecx
    rdx = t152;

    // 0x180db7be5: sub rax, r11
    rax = v14645;

    // 0x180db7be8: imul rax, rdx
    rax = t153;

    // 0x180db7bec: add rax, r11
    rax = v14655;

    // 0x180db7bef: sub r9, rax
    r9 = t154;

    // 0x180db7bfc: add rsi, r9
    rsi = t155;

    // 0x180db7bff: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12790;

    // 0x180db7c0d: add rsi, rax
    rsi = v14659;

    // 0x180db7c10: mov r15, rsi
    r15 = v14709;

    // 0x180db7c1d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v11202;

    // 0x180db7c24: mov r9, rbx
    r9 = v14721;

    // 0x180db7c27: xor r9, rsi
    r9 = v14719;

    // 0x180db7c2e: mov rdx, r9
    rdx = v14732;

    // 0x180db7c35: mov r11, qword ptr [rbp - 0x28]
    r11 = v10928;

    // 0x180db7c40: mov r8, r9
    r8 = v14732;

    // 0x180db7c5a: mov r10, rbx
    r10 = v14721;

    // 0x180db7c5d: xor r10, r9
    r10 = v14791;

    // 0x180db7c64: mov rdx, r10
    rdx = v14802;

    // 0x180db7c6b: mov r14, r10
    r14 = v14802;

    // 0x180db7c83: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v11265;

    // 0x180db7c99: sub rdx, r15
    rdx = t156;

    // 0x180db7c9c: mov r13, r15
    r13 = v14717;

    // 0x180db7cad: imul rdx, rcx
    rdx = v14863;

    // 0x180db7cb1: mov r15, rdx
    r15 = v14897;

    // 0x180db7cdd: mov r9, rbx
    r9 = v14721;

    // 0x180db7ce0: xor r9, rsi
    r9 = v14936;

    // 0x180db7ce7: mov rdx, r9
    rdx = v14947;

    // 0x180db7cee: mov r10, r9
    r10 = v14947;

    // 0x180db7cf8: shr r10, cl
    r10 = v14964;

    // 0x180db7cfb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11303;

    // 0x180db7d26: mov r9, rcx
    r9 = v15038;

    // 0x180db7d37: mov r10, rbx
    r10 = v14721;

    // 0x180db7d3a: xor r10, rsi
    r10 = v15053;

    // 0x180db7d41: mov rdx, r10
    rdx = v15064;

    // 0x180db7d48: mov r12, r10
    r12 = v15064;

    // 0x180db7d8e: mov r12, rbx
    r12 = v14721;

    // 0x180db7d91: xor r12, r10
    r12 = v15167;

    // 0x180db7d98: mov rdx, r12
    rdx = v15178;

    // 0x180db7d9f: mov rdi, r12
    rdi = v15178;

    // 0x180db7dac: mov rax, qword ptr [rbp - 0x98]
    rax = v11420;

    // 0x180db7db3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11448;

    // 0x180db7dbe: mov rax, qword ptr [rbp - 0xd8]
    rax = v12126;

    // 0x180db7dc5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12153;

    // 0x180db7dcc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12197;

    // 0x180db7de8: mov rax, rdi
    rax = v15254;

    // 0x180db7deb: sub rax, r13
    rax = t157;

    // 0x180db7dee: sub rax, r15
    rax = t158;

    // 0x180db7df1: mov r8, r15
    r8 = v14901;

    // 0x180db7e05: add r13, rax
    r13 = t159;

    // 0x180db7e12: mov r10, rbx
    r10 = v14721;

    // 0x180db7e15: mov r12, rbx
    r12 = v14721;

    // 0x180db7e18: xor r12, r11
    r12 = v15313;

    // 0x180db7e1f: mov rdx, r12
    rdx = v15326;

    // 0x180db7e26: mov r15, qword ptr [rbp - 0x28]
    r15 = v10928;

    // 0x180db7e31: mov rbx, r12
    rbx = v15326;

    // 0x180db7e4b: mov rdx, r10
    rdx = v15315;

    // 0x180db7e4e: xor rdx, r14
    rdx = v15385;

    // 0x180db7e55: mov r9, rdx
    r9 = v15396;

    // 0x180db7e5c: mov r12, rdx
    r12 = v15396;

    // 0x180db7e8a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11233;

    // 0x180db7e91: lea r15, [r8 + r13]
    r15 = v15290;

    // 0x180db7e95: add r15, qword ptr [rbp - 0x30]
    r15 = t160;

    // 0x180db7ea3: sub r11, r15
    r11 = t161;

    // 0x180db7eb0: imul r11, rcx
    r11 = v15491;

    // 0x180db7ed1: sete r8b
    r8 = t162;

    // 0x180db7ee6: mov r14, r10
    r14 = v15315;

    // 0x180db7ee9: xor r10, r9
    r10 = v15545;

    // 0x180db7ef0: mov rdx, r10
    rdx = v15556;

    // 0x180db7ef7: mov rbx, r10
    rbx = v15556;

    // 0x180db7f04: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v12894;

    // 0x180db7f0b: mov rdx, qword ptr [rbp - 0x198]
    rdx = v12915;

    // 0x180db7f41: mov r10, r14
    r10 = v15547;

    // 0x180db7f44: mov r9, r14
    r9 = v15547;

    // 0x180db7f47: xor r10, rbx
    r10 = v15660;

    // 0x180db7f4e: mov rdx, r10
    rdx = v15673;

    // 0x180db7f55: mov r14, r10
    r14 = v15673;

    // 0x180db7f69: and r8b, sil
    r8 = t162;

    // 0x180db7f6c: and r8b, dil
    r8 = t162;

    // 0x180db7f96: xor r9, r14
    r9 = v15766;

    // 0x180db7f9d: mov rdx, r9
    rdx = v15775;

    // 0x180db7fa4: mov rdi, r9
    rdi = v15775;

    // 0x180db7fb1: mov rax, qword ptr [rbp - 0x20]
    rax = v13217;

    // 0x180db7fb5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v13245;

    // 0x180db7fc6: mov rax, qword ptr [rbp - 0x180]
    rax = v13894;

    // 0x180db7fcd: mov rcx, qword ptr [rbp - 0x178]
    rcx = v13921;

    // 0x180db7fd4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13950;

    // 0x180db7fea: mov rax, rdi
    rax = v15847;

    // 0x180db7fed: sub rax, qword ptr [rbp - 0x30]
    rax = t163;

    // 0x180db7ff1: sub rax, qword ptr [rbp - 0x158]
    rax = t164;

    // 0x180db7ff8: sub rax, r13
    rax = v15875;

    // 0x180db7ffb: sub rax, r11
    rax = t165;

    // 0x180db8008: add rcx, rax
    rcx = t166;

    // 0x180db800b: add r15, qword ptr [rbp - 0xa8]
    r15 = t167;

    // 0x180db8012: add r15, r11
    r15 = t168;

    // 0x180db801f: mov r14, rax
    r14 = v15927;

    // 0x180db802c: add r15, rax
    r15 = t169;

    // 0x180db802f: add r15, rcx
    r15 = v15942;

    // 0x180db8040: mov r9, qword ptr [rbp - 0x28]
    r9 = v10928;

    // 0x180db8047: mov rdx, qword ptr [rbp - 0x188]
    rdx = v13452;

    // 0x180db804e: sub rdx, rax
    rdx = t170;

    // 0x180db805b: add rcx, rdx
    rcx = t171;

    // 0x180db805e: mov r10, qword ptr [rbp - 0x168]
    r10 = v15020;

    // 0x180db806f: mov r12, r9
    r12 = v15971;

    // 0x180db8074: mov rsi, r14
    rsi = v15938;

    // 0x180db8077: mov r11, qword ptr [rbp - 0x98]
    r11 = v15499;

    // 0x180db807e: or rsi, r11
    rsi = v16017;

    // 0x180db809a: or rdx, rsi
    rdx = v16019;

    // 0x180db809d: imul rdx, rcx
    rdx = v15992;

    // 0x180db80ae: add rcx, rdx
    rcx = t172;

    // 0x180db80b1: mov rax, qword ptr [rbp - 0x78]
    rax = v10186;

    // 0x180db80bc: mov r15, rax
    r15 = v16089;

    // 0x180db80c4: mov rax, qword ptr [rbp - 0xe8]
    rax = v11463;

    // 0x180db80cb: add eax, edx
    rax = t173;

    // 0x180db80d2: and eax, ecx
    rax = t174;

    // 0x180db80d8: setb cl
    rcx = t175;

    // 0x180db80db: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11533;

    // 0x180db80df: add esi, ecx
    rsi = t176;

    // 0x180db80e1: mov rdx, rsi
    rdx = v16158;

    // 0x180db80e4: shl rdx, 0x15
    rdx = t177;

    // 0x180db80e8: or rax, rdx
    rax = t178;

    // 0x180db80f3: sete dl
    rdx = t179;

    // 0x180db80f6: and edx, ecx
    rdx = t180;

    // 0x180db80f8: add edx, dword ptr [rbp - 0x70]
    rdx = t181;

    // 0x180db8105: and rax, rdi
    rax = t182;

    // 0x180db8108: or esi, edx
    rsi = t183;

    // 0x180db810a: shl rdx, 0x2a
    rdx = t184;

    // 0x180db810e: or rax, rdx
    rax = t185;

    // 0x180db8117: sete dl
    rdx = t186;

    // 0x180db811a: and cl, dl
    rcx = t187;

    // 0x180db811c: xor cl, byte ptr [rbp - 0x118]
    rcx = t188;

    // 0x180db8122: movzx ecx, cl
    rcx = t189;

    // 0x180db8125: shl rcx, 0x3f
    rcx = t190;

    // 0x180db8129: btr rax, 0x3f
    rax = t191;

    // 0x180db812e: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v12170;

    // 0x180db8135: sub rax, rdi
    rax = t192;

    // 0x180db8138: add rax, rcx
    rax = t193;

    // 0x180db8155: mov rbx, qword ptr [rbp - 0x10]
    rbx = v14687;

    // 0x180db815d: add rdi, rax
    rdi = v16283;

    // 0x180db8160: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10854;

    // 0x180db8167: mov rdx, r10
    rdx = v16334;

    // 0x180db816a: sub rdx, rdi
    rdx = t194;

    // 0x180db816d: add rcx, rdx
    rcx = t195;

    // 0x180db8170: mov r13, qword ptr [rbp - 0x88]
    r13 = v14884;

    // 0x180db8177: imul rcx, r13
    rcx = v16346;

    // 0x180db817b: add rax, rcx
    rax = v16356;

    // 0x180db817e: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v13504;

    // 0x180db8185: sub r8, rdi
    r8 = t196;

    // 0x180db8188: sub r8, rcx
    r8 = t197;

    // 0x180db818b: add rcx, rdi
    rcx = t198;

    // 0x180db818e: neg rax
    rax = t199;

    // 0x180db8191: mov rdx, rax
    rdx = v16394;

    // 0x180db8194: mov r9, qword ptr [rbp - 0x90]
    r9 = v15446;

    // 0x180db819f: sub r8, rdx
    r8 = v16378;

    // 0x180db81a2: sub rax, rdx
    rax = v16394;

    // 0x180db81a5: add rcx, rdx
    rcx = v16386;

    // 0x180db81a8: mov rdi, r11
    rdi = v16017;

    // 0x180db81ab: imul r8, r11
    r8 = v16410;

    // 0x180db81af: sub rax, r8
    rax = t200;

    // 0x180db81b2: add rcx, r8
    rcx = t201;

    // 0x180db81b9: add rcx, rax
    rcx = v16448;

    // 0x180db81c0: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v13439;

    // 0x180db81c7: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v13478;

    // 0x180db81ce: sub rdx, r11
    rdx = t202;

    // 0x180db81e2: add r11, rdx
    r11 = v16481;

    // 0x180db81e5: sub rcx, r11
    rcx = t203;

    // 0x180db81f2: add rax, rcx
    rax = t204;

    // 0x180db81f5: imul rax, r13
    rax = v16522;

    // 0x180db81f9: add rdx, rax
    rdx = v16530;

    // 0x180db81fc: neg rdx
    rdx = t205;

    // 0x180db81ff: mov rcx, rdx
    rcx = v16542;

    // 0x180db8202: mov r8, rdx
    r8 = v16542;

    // 0x180db8216: sub rdx, r11
    rdx = t206;

    // 0x180db8219: sub rdx, rax
    rdx = t207;

    // 0x180db821c: sub rdx, rcx
    rdx = v16575;

    // 0x180db8229: add rsi, rdx
    rsi = t208;

    // 0x180db822c: add rax, r11
    rax = t209;

    // 0x180db822f: sub r8, rcx
    r8 = v16552;

    // 0x180db8232: add rax, rcx
    rax = v16601;

    // 0x180db8235: imul rsi, rdi
    rsi = v16593;

    // 0x180db8239: sub r8, rsi
    r8 = t210;

    // 0x180db823c: add rax, rsi
    rax = t211;

    // 0x180db8243: add rax, r8
    rax = v16637;

    // 0x180db8246: mov r12, r15
    r12 = v16113;

    // 0x180db8250: mov rcx, r13
    rcx = v16354;

    // 0x180db8253: mov r15, r13
    r15 = v16354;

    // 0x180db8256: or rcx, qword ptr [rbp - 0xf8]
    rcx = v16670;

    // 0x180db825d: mov rax, r9
    rax = v16404;

    // 0x180db8260: or rax, r14
    rax = v15938;

    // 0x180db8267: mov rdx, rdi
    rdx = v16434;

    // 0x180db826a: mov r11, rdi
    r11 = v16434;

    // 0x180db826d: or rdx, rcx
    rdx = v16701;

    // 0x180db8270: mov rdi, qword ptr [rbp - 0x120]
    rdi = v12764;

    // 0x180db827a: or rdx, rax
    rdx = v16714;

    // 0x180db827d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v12652;

    // 0x180db828e: imul rdx, qword ptr [rbp - 0x208]
    rdx = v11141;

    // 0x180db8296: add rdx, qword ptr [rbp - 0x1a8]
    rdx = t212;

    // 0x180db82a8: or rcx, rsi
    rcx = v16767;

    // 0x180db82bd: or rcx, r9
    rcx = v16774;

    // 0x180db82ce: mov rdx, rcx
    rdx = v16796;

    // 0x180db82d5: add rdx, rdi
    rdx = v16785;

    // 0x180db82e4: add rsi, qword ptr [rbp - 0x128]
    rsi = v13044;

    // 0x180db82eb: add rsi, rcx
    rsi = v16826;

    // 0x180db82f2: add r13, rcx
    r13 = v16816;

    // 0x180db82f5: imul rsi, r11
    rsi = v16834;

    // 0x180db82f9: add rdx, rsi
    rdx = v16854;

    // 0x180db8303: add r13, rdx
    r13 = v16858;

    // 0x180db8314: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v13573;

    // 0x180db831f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14336;

    // 0x180db8339: add r8, rdx
    r8 = v16892;

    // 0x180db8340: add r10, qword ptr [rbp - 0x1d0]
    r10 = v13491;

    // 0x180db834b: add rsi, r10
    rsi = v16922;

    // 0x180db834e: mov rdi, r11
    rdi = v16703;

    // 0x180db8354: or rdi, rax
    rdi = v16944;

    // 0x180db835b: or rdi, qword ptr [rbp - 0x40]
    rdi = t213;

    // 0x180db835f: or rdi, rbx
    rdi = v16969;

    // 0x180db8362: imul rdi, rsi
    rdi = t214;

    // 0x180db8366: add rdi, r8
    rdi = v16983;

    // 0x180db8373: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v13530;

    // 0x180db837a: mov rsi, rbx
    rsi = v16997;

    // 0x180db838b: mov rax, rbx
    rax = v16997;

    // 0x180db8395: add rdx, rsi
    rdx = v17001;

    // 0x180db8398: mov r12, qword ptr [rbp - 0xa0]
    r12 = v13517;

    // 0x180db83a3: add rcx, rdx
    rcx = v17025;

    // 0x180db83ac: mov rax, qword ptr [rbp - 0x50]
    rax = v11233;

    // 0x180db83b0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10928;

    // 0x180db83ba: mov rax, qword ptr [rbp - 0xf0]
    rax = v11265;

    // 0x180db83e4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10977;

    // 0x180db8400: mov r9, qword ptr [rbp - 0x38]
    r9 = v15038;

    // 0x180db840e: mov al, byte ptr [rbp - 3]
    rax = t215;

    // 0x180db8411: or al, byte ptr [rbp - 4]
    rax = t216;

    // 0x180db8414: or al, byte ptr [rbp - 5]
    rax = t217;

    // 0x180db8417: movzx eax, al
    rax = t218;

    // 0x180db841a: and eax, r10d
    rax = t219;

    // 0x180db8420: or r9d, eax
    r9 = t220;

    // 0x180db8423: or r9d, r8d
    r9 = t220;

    // 0x180db842a: mov rax, r9
    rax = v17217;

    // 0x180db8430: mov r15, rax
    r15 = v17237;

    // 0x180db8433: mov r14, rdx
    r14 = v17238;

    // 0x180db8436: mov rax, r9
    rax = v17217;

    // 0x180db843d: mov r9, r12
    r9 = v17033;

    // 0x180db8440: add r14, rax
    r14 = v17248;

    // 0x180db844d: mov r8, r15
    r8 = v17242;

    // 0x180db845e: mov rax, r15
    rax = v17242;

    // 0x180db8464: mov r11, rax
    r11 = v17274;

    // 0x180db8467: mov r10, rdx
    r10 = v17275;

    // 0x180db846a: add r10, r8
    r10 = v17266;

    // 0x180db846d: mov rax, r14
    rax = v17254;

    // 0x180db8474: add r10, rax
    r10 = v17293;

    // 0x180db8477: add r11, qword ptr [rbp - 0x68]
    r11 = v17009;

    // 0x180db8488: mov rax, rbx
    rax = v16997;

    // 0x180db848e: mov rcx, rax
    rcx = v17325;

    // 0x180db8491: mov rax, qword ptr [rbp - 0x78]
    rax = v10186;

    // 0x180db84a0: mov r12, rbx
    r12 = v16997;

    // 0x180db84a3: add rdx, rsi
    rdx = v17345;

    // 0x180db84aa: add r8, rdx
    r8 = v17351;

    // 0x180db84ad: add rcx, qword ptr [rbp - 0x128]
    rcx = v13044;

    // 0x180db84d7: mov rax, r15
    rax = v17242;

    // 0x180db84dd: mov r13, rax
    r13 = v17401;

    // 0x180db84e0: mov r15, rdx
    r15 = v17402;

    // 0x180db84e3: add r15, r9
    r15 = v17395;

    // 0x180db84e6: add r15, r14
    r15 = v17389;

    // 0x180db84e9: add rcx, rax
    rcx = v17371;

    // 0x180db84ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v17060;

    // 0x180db84f7: imul rcx, r14
    rcx = v17426;

    // 0x180db84fb: add r11, rcx
    r11 = v17448;

    // 0x180db8501: mov rbx, qword ptr [rbp - 0x78]
    rbx = v10186;

    // 0x180db851e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15647;

    // 0x180db8524: mov rax, r12
    rax = v17349;

    // 0x180db8534: add rdx, rsi
    rdx = v17345;

    // 0x180db8537: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v13517;

    // 0x180db8542: add rsi, rdx
    rsi = v17517;

    // 0x180db8545: add rax, r13
    rax = v17406;

    // 0x180db855d: add rax, r11
    rax = v17452;

    // 0x180db8571: mov rax, qword ptr [rbp - 0xf8]
    rax = v10947;

    // 0x180db8578: or rax, r14
    rax = v17442;

    // 0x180db8582: or rax, qword ptr [rbp - 0x38]
    rax = v17637;

    // 0x180db8586: mov rdx, qword ptr [rbp - 0x138]
    rdx = v12652;

    // 0x180db8594: or rdx, rdi
    rdx = v17653;

    // 0x180db8597: or rdx, rax
    rdx = v17660;

    // 0x180db859a: mov rcx, qword ptr [rbp - 0x218]
    rcx = v11183;

    // 0x180db85a5: mov rax, rdx
    rax = v17667;

    // 0x180db85a8: mul qword ptr [rbp - 0x220]
    rax = v11162;

    // 0x180db85af: add rdx, rcx
    rdx = v17676;

    // 0x180db85ce: mov r9, rbx
    r9 = v17468;

    // 0x180db85df: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11202;

    // 0x180db85ea: mov rdi, qword ptr [rbp - 0x48]
    rdi = v14336;

    // 0x180db85fc: mov rsi, rdi
    rsi = v17747;

    // 0x180db8603: add rsi, rcx
    rsi = v17741;

    // 0x180db8626: mov r14, qword ptr [rbp - 0x130]
    r14 = v12375;

    // 0x180db862d: mov rbx, r14
    rbx = v17783;

    // 0x180db8630: xor rbx, r11
    rbx = v17781;

    // 0x180db8637: mov rax, rbx
    rax = v17794;

    // 0x180db863e: mov r10, rbx
    r10 = v17794;

    // 0x180db8661: mov rcx, r14
    rcx = v17783;

    // 0x180db8664: xor rcx, r11
    rcx = v17840;

    // 0x180db866b: mov rax, rcx
    rax = v17851;

    // 0x180db8672: mov rbx, rcx
    rbx = v17851;

    // 0x180db8675: mov r14, rcx
    r14 = v17851;

    // 0x180db869a: add rax, r8
    rax = v17906;

    // 0x180db869d: add rdx, rdi
    rdx = v17767;

    // 0x180db86a0: add rax, rdi
    rax = v17913;

    // 0x180db86ad: add rcx, rdx
    rcx = v17937;

    // 0x180db86b0: imul rcx, qword ptr [rbp - 0x40]
    rcx = t221;

    // 0x180db86b5: sub rax, rcx
    rax = t222;

    // 0x180db86c2: add rdi, rax
    rdi = t223;

    // 0x180db86c5: add rsi, rcx
    rsi = v17947;

    // 0x180db86c8: sub rdx, rcx
    rdx = t224;

    // 0x180db86d0: add rsi, rdi
    rsi = v17969;

    // 0x180db86d3: sub rdx, rdi
    rdx = v17977;

    // 0x180db86d6: imul rdx, qword ptr [rbp - 0x70]
    rdx = v17997;

    // 0x180db86db: add rdx, rsi
    rdx = t225;

    // 0x180db86ef: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v13556;

    // 0x180db86f6: mov rax, r13
    rax = v18030;

    // 0x180db86fc: mov r11, rax
    r11 = v18034;

    // 0x180db8709: mov rax, r13
    rax = v18030;

    // 0x180db8710: add rdx, rax
    rdx = v18045;

    // 0x180db8713: mov r12, qword ptr [rbp - 0x200]
    r12 = v13543;

    // 0x180db871e: add r15, rdx
    r15 = v18049;

    // 0x180db8721: mov rax, qword ptr [rbp - 0x28]
    rax = v17217;

    // 0x180db8725: mov rcx, rax
    rcx = v18071;

    // 0x180db872f: mov r10, rax
    r10 = v18079;

    // 0x180db8732: mov r8, rdx
    r8 = v18080;

    // 0x180db8735: add r8, rcx
    r8 = v18075;

    // 0x180db8745: mov rdi, rax
    rdi = v18098;

    // 0x180db8748: mov rcx, rdx
    rcx = v18099;

    // 0x180db8755: mov rax, r10
    rax = v18084;

    // 0x180db875c: add rcx, rax
    rcx = v18111;

    // 0x180db875f: mov rax, r8
    rax = v18088;

    // 0x180db8766: add rcx, rax
    rcx = v18125;

    // 0x180db8769: add rdi, r11
    rdi = v18039;

    // 0x180db8779: mov rax, r13
    rax = v18030;

    // 0x180db877f: mov r9, rax
    r9 = v18157;

    // 0x180db8786: add rdx, r14
    rdx = v18164;

    // 0x180db878d: add r9, qword ptr [rbp - 0xc0]
    r9 = v10854;

    // 0x180db87a9: mov rax, r10
    rax = v18084;

    // 0x180db87af: mov r11, rax
    r11 = v18208;

    // 0x180db87b2: mov r10, rdx
    r10 = v18209;

    // 0x180db87b5: add r10, rbx
    r10 = v18202;

    // 0x180db87b8: add r10, r8
    r10 = v18198;

    // 0x180db87bb: add r9, rax
    r9 = v18208;

    // 0x180db87c1: mov rax, qword ptr [rbp - 0x20]
    rax = v17060;

    // 0x180db87cd: add rdi, r9
    rdi = v18255;

    // 0x180db87d3: mov rax, r13
    rax = v18030;

    // 0x180db87d9: add rdx, r14
    rdx = v18164;

    // 0x180db87dc: mov r8, r12
    r8 = v18057;

    // 0x180db87e3: add r8, rdx
    r8 = v18282;

    // 0x180db87e6: add rax, r11
    rax = v18213;

    // 0x180db87ec: sub rax, r9
    rax = v18304;

    // 0x180db87ef: sbb r8, r15
    r8 = v18312;

    // 0x180db87f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v17501;

    // 0x180db87fe: add rax, rdi
    rax = v18259;

    // 0x180db8804: mov r12, qword ptr [rbp - 0x78]
    r12 = v10186;

    // 0x180db8829: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14336;

    // 0x180db883b: sub rax, rcx
    rax = v18402;

    // 0x180db883e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14627;

    // 0x180db8842: imul rax, rdi
    rax = t226;

    // 0x180db8846: add rax, rcx
    rax = v18414;

    // 0x180db8849: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v15254;

    // 0x180db8850: sub rdx, rax
    rdx = t227;

    // 0x180db885d: add rcx, rdx
    rcx = t228;

    // 0x180db8860: mov r9, qword ptr [rbp - 0x90]
    r9 = v15446;

    // 0x180db886b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v15847;

    // 0x180db886f: sub rdx, rax
    rdx = t229;

    // 0x180db8872: sub rdx, rcx
    rdx = v18454;

    // 0x180db8875: mov r8, rdx
    r8 = v18462;

    // 0x180db8882: add rdx, r8
    rdx = t230;

    // 0x180db8885: add rax, qword ptr [rbp - 0xa8]
    rax = t231;

    // 0x180db888c: add rax, rcx
    rax = v18482;

    // 0x180db8899: add rcx, rax
    rcx = t232;

    // 0x180db889c: mov r11, qword ptr [rbp - 0x30]
    r11 = v15938;

    // 0x180db88a4: add rcx, rdx
    rcx = v18500;

    // 0x180db88bd: add rcx, qword ptr [rbp - 0x210]
    rcx = v13465;

    // 0x180db88dc: add rax, rdx
    rax = v18553;

    // 0x180db88e5: imul rax, rdi
    rax = t233;

    // 0x180db88e9: sub rdx, rax
    rdx = t234;

    // 0x180db88f6: add rsi, rdx
    rsi = t235;

    // 0x180db88fe: sub rdx, rsi
    rdx = v18575;

    // 0x180db890b: add rdi, rdx
    rdi = t236;

    // 0x180db890e: imul rdi, qword ptr [rbp - 0x88]
    rdi = v18607;

    // 0x180db8916: sub rdx, rdi
    rdx = t237;

    // 0x180db8923: add r8, rdx
    r8 = t238;

    // 0x180db892a: sub rdx, r8
    rdx = v18619;

    // 0x180db8937: add r9, rdx
    r9 = t239;

    // 0x180db893a: imul r9, qword ptr [rbp - 0x98]
    r9 = v18651;

    // 0x180db8942: sub rdx, r9
    rdx = t240;

    // 0x180db894f: add r10, rdx
    r10 = t241;

    // 0x180db8956: add rax, rcx
    rax = t242;

    // 0x180db8959: add rax, rsi
    rax = v18685;

    // 0x180db895c: add rax, rdi
    rax = t243;

    // 0x180db895f: add rax, r8
    rax = v18701;

    // 0x180db8962: add rax, r9
    rax = t244;

    // 0x180db8965: add rax, r10
    rax = v18717;

    // 0x180db8972: add rcx, rax
    rcx = t245;

    // 0x180db8975: add rcx, qword ptr [rbp - 0x60]
    rcx = t246;

    // 0x180db8980: pop rbp
    rbp = v10827;

    // 0x1803e0820: mov rsp, r12
    rsp = v18362;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16081;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16460;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16649;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16748;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16878;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16987;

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
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x10;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18009;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v18793;

    // 0x180185aa0: mov rbx, rcx
    rbx = v18791;

    // 0x180185aad: mov rdx, rcx
    rdx = v18791;

    // 0x180185ab0: imul rdx, rax
    rdx = t247;

    // 0x180185ab4: mov r15, rdx
    r15 = v18943;

    // 0x180185ab7: shr r15, 0x20
    r15 = t248;

    // 0x180185abb: mov rcx, rdx
    rcx = v18943;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t249;

    // 0x180185ac2: shr r15, cl
    r15 = t250;

    // 0x180185ac5: xor r15, rdx
    r15 = t251;

    // 0x180185ac8: imul r15, rax
    r15 = t252;

    // 0x180185acc: xor r15, rbx
    r15 = t253;

    // 0x180185ad9: imul rax, r15
    rax = t254;

    // 0x180185ae4: neg rax
    rax = t255;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t256;

    // 0x180185b00: neg rax
    rax = t257;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t258;

    // 0x180185b1c: neg rax
    rax = t259;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t260;

    // 0x180185b38: neg rax
    rax = t261;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t262;

    // 0x180185b57: xor r8, rbx
    r8 = t263;

    // 0x180185b5a: xor r8, rax
    r8 = t264;

    // 0x180185b67: imul rax, r15
    rax = t265;

    // 0x180185b72: sub r9, rax
    r9 = t266;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee7f = t274;
    *(uint8_t*)0x7fff001fee7e = t275;
    *(uint8_t*)0x7fff001fee7d = t276;
    *(uint8_t*)0x7fff001fee7c = t277;
    *(uint8_t*)0x7fff001fee7b = t278;
    *(uint8_t*)0x7fff001fee7a = t279;
    *(uint8_t*)0x7fff001fee79 = t280;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001feebf = t288;
    *(uint8_t*)0x7fff001feebe = t289;
    *(uint8_t*)0x7fff001feebd = t290;
    *(uint8_t*)0x7fff001feebc = t291;
    *(uint8_t*)0x7fff001feebb = t292;
    *(uint8_t*)0x7fff001feeba = t293;
    *(uint8_t*)0x7fff001feeb9 = t294;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t295;
    *(uint8_t*)0x7fff001feec6 = t296;
    *(uint8_t*)0x7fff001feec5 = t297;
    *(uint8_t*)0x7fff001feec4 = t298;
    *(uint8_t*)0x7fff001feec3 = t299;
    *(uint8_t*)0x7fff001feec2 = t300;
    *(uint8_t*)0x7fff001feec1 = t301;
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
    *(uint8_t*)0x7fff001feee7 = t302;
    *(uint8_t*)0x7fff001feee6 = t303;
    *(uint8_t*)0x7fff001feee5 = t304;
    *(uint8_t*)0x7fff001feee4 = t305;
    *(uint8_t*)0x7fff001feee3 = t306;
    *(uint8_t*)0x7fff001feee2 = t307;
    *(uint8_t*)0x7fff001feee1 = t308;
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
    *(uint8_t*)0x7fff001feeff = t309;
    *(uint8_t*)0x7fff001feefe = t310;
    *(uint8_t*)0x7fff001feefd = t311;
    *(uint8_t*)0x7fff001feefc = t312;
    *(uint8_t*)0x7fff001feefb = t313;
    *(uint8_t*)0x7fff001feefa = t314;
    *(uint8_t*)0x7fff001feef9 = t315;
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
    *(uint8_t*)0x7fff001fef0f = t316;
    *(uint8_t*)0x7fff001fef0e = t317;
    *(uint8_t*)0x7fff001fef0d = t318;
    *(uint8_t*)0x7fff001fef0c = t319;
    *(uint8_t*)0x7fff001fef0b = t320;
    *(uint8_t*)0x7fff001fef0a = t321;
    *(uint8_t*)0x7fff001fef09 = t322;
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
    *(uint8_t*)0x7fff001fef37 = t323;
    *(uint8_t*)0x7fff001fef36 = t324;
    *(uint8_t*)0x7fff001fef35 = t325;
    *(uint8_t*)0x7fff001fef34 = t326;
    *(uint8_t*)0x7fff001fef33 = t327;
    *(uint8_t*)0x7fff001fef32 = t328;
    *(uint8_t*)0x7fff001fef31 = t329;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef7f = t337;
    *(uint8_t*)0x7fff001fef7e = t338;
    *(uint8_t*)0x7fff001fef7d = t339;
    *(uint8_t*)0x7fff001fef7c = t340;
    *(uint8_t*)0x7fff001fef7b = t341;
    *(uint8_t*)0x7fff001fef7a = t342;
    *(uint8_t*)0x7fff001fef79 = t343;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t344;
    *(uint8_t*)0x7fff001fefbe = t345;
    *(uint8_t*)0x7fff001fefbd = t346;
    *(uint8_t*)0x7fff001fefbc = t347;
    *(uint8_t*)0x7fff001fefbb = t348;
    *(uint8_t*)0x7fff001fefba = t349;
    *(uint8_t*)0x7fff001fefb9 = t350;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803edc51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18130c27c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18130c28d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180707c62: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180707c7e: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180707c84: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180707ca0: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v2840;

    // 0x180707ca9: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180707cae: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707cc8: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2911;

    // 0x180707ccc: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707dff: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6cf1bf5027992b72;

    // 0x180707e0d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3290;

    // 0x180707e28: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3326;

    // 0x180707e38: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7f9e32e83386cdc1;

    // 0x180707e3e: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3362;

    // 0x180707e51: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7f9e32e83386cdc2;

    // 0x180707e57: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3392;

    // 0x180707e64: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180707e77: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3434;

    // 0x180707e81: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180707e8c: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180707ea6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3515;

    // 0x180707eaa: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180707f4e: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v3731;

    // 0x180707f5a: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x180707f97: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3720;

    // 0x180707fad: mov qword ptr [rbp - 0x200], rcx
    *(uint64_t*)0x7fff001fec30 = v3846;

    // 0x180707fba: mov qword ptr [rbp - 0x210], rax
    *(uint64_t*)0x7fff001fec20 = v3864;

    // 0x180708006: mov qword ptr [rbp - 0x1f8], rcx
    *(uint64_t*)0x7fff001fec38 = v3952;

    // 0x180708015: mov dword ptr [rbp - 0x12c], ecx
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x180708020: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3983;

    // 0x180708037: mov qword ptr [rbp - 0xf0], r15
    *(uint64_t*)0x7fff001fed40 = v4023;

    // 0x180708048: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2e95ab7b1b4f6af;

    // 0x18070805b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2e95ab7b1b4f6b0;

    // 0x180708061: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4069;

    // 0x180708074: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180708083: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4111;

    // 0x180708089: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18070808e: cmp r12d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807080a9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4182;

    // 0x1807080ad: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070814f: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v4392;

    // 0x18070815c: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x18070819f: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v4372;

    // 0x1807081b5: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v4509;

    // 0x1807081c2: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v4527;

    // 0x18070820f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v4615;

    // 0x18070821e: mov dword ptr [rbp - 0x124], ecx
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x18070823a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4646;

    // 0x180708270: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2838;

    // 0x180708282: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4769;

    // 0x1807082e8: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4875;

    // 0x180708310: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v4920;

    // 0x18070831e: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v4947;

    // 0x180708339: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v4971;

    // 0x180708344: mov qword ptr [rbp - 0x178], r11
    *(uint64_t*)0x7fff001fecb8 = v4990;

    // 0x18070835c: cmp eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180708376: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807083ba: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807083d2: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070840b: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5130;

    // 0x180708423: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v5278;

    // 0x180708433: cmp r13d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18070844a: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807084c8: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807084dc: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708524: cmp ecx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18070853b: cmp ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070858c: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v5809;

    // 0x18070859d: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v5838;

    // 0x1807085ad: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5855;

    // 0x1807085b7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5429;

    // 0x1807085cd: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5909;

    // 0x1807085db: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1807085f3: cmp edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708645: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v6064;

    // 0x180708650: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v6083;

    // 0x18070866c: cmp esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180708682: cmp edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807086b3: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6188;

    // 0x1807086bd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6224;

    // 0x1807086d1: cmp r11d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807086e8: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070873c: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v6408;

    // 0x18070874c: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180708761: cmp esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807087b6: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v6573;

    // 0x1807087de: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6615;

    // 0x18070881a: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v6691;

    // 0x180708825: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v6710;

    // 0x180708838: cmp edx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x20;

    // 0x18070884e: cmp eax, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180708871: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6799;

    // 0x180708879: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t351;
    *(uint8_t*)0x7fff001fec96 = t352;
    *(uint8_t*)0x7fff001fec95 = t353;
    *(uint8_t*)0x7fff001fec94 = t354;
    *(uint8_t*)0x7fff001fec93 = t355;
    *(uint8_t*)0x7fff001fec92 = t356;
    *(uint8_t*)0x7fff001fec91 = t357;
    *(uint64_t*)0x7fff001fec90 = v6812;

    // 0x180708887: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t358;
    *(uint8_t*)0x7fff001fec8e = t359;
    *(uint8_t*)0x7fff001fec8d = t360;
    *(uint8_t*)0x7fff001fec8c = t361;
    *(uint8_t*)0x7fff001fec8b = t362;
    *(uint8_t*)0x7fff001fec8a = t363;
    *(uint8_t*)0x7fff001fec89 = t364;
    *(uint64_t*)0x7fff001fec88 = v6825;

    // 0x180708895: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t365;
    *(uint8_t*)0x7fff001fec86 = t366;
    *(uint8_t*)0x7fff001fec85 = t367;
    *(uint8_t*)0x7fff001fec84 = t368;
    *(uint8_t*)0x7fff001fec83 = t369;
    *(uint8_t*)0x7fff001fec82 = t370;
    *(uint8_t*)0x7fff001fec81 = t371;
    *(uint64_t*)0x7fff001fec80 = v6838;

    // 0x1807088a3: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t372;
    *(uint8_t*)0x7fff001fec9e = t373;
    *(uint8_t*)0x7fff001fec9d = t374;
    *(uint8_t*)0x7fff001fec9c = t375;
    *(uint8_t*)0x7fff001fec9b = t376;
    *(uint8_t*)0x7fff001fec9a = t377;
    *(uint8_t*)0x7fff001fec99 = t378;
    *(uint64_t*)0x7fff001fec98 = v6851;

    // 0x1807088b1: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v6864;

    // 0x1807088bf: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v6877;

    // 0x1807088cd: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6890;

    // 0x1807088d8: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6903;

    // 0x1807088ea: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6918;

    // 0x1807088f8: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6931;

    // 0x180708906: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t379;
    *(uint8_t*)0x7fff001fece6 = t380;
    *(uint8_t*)0x7fff001fece5 = t381;
    *(uint8_t*)0x7fff001fece4 = t382;
    *(uint8_t*)0x7fff001fece3 = t383;
    *(uint8_t*)0x7fff001fece2 = t384;
    *(uint8_t*)0x7fff001fece1 = t385;
    *(uint64_t*)0x7fff001fece0 = v6916;

    // 0x180708956: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180708969: cmp edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807089a6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7169;

    // 0x1807089bb: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v7192;

    // 0x1807089d1: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v7219;

    // 0x1807089dc: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v7238;

    // 0x180708a11: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v7307;

    // 0x180708a53: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7387;

    // 0x180708a5a: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v7406;

    // 0x180708a76: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v7427;

    // 0x180708bd4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6e45311ab7ffbfd3;

    // 0x180708c09: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7874;

    // 0x180708c21: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v7903;

    // 0x180708c36: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7931;

    // 0x180708cc6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8103;

    // 0x180708cdd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4e968aca32616d8a;

    // 0x180708ce5: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x180708d2f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x74eacbe34d298740;

    // 0x180708d8a: mov dword ptr [rcx + rax], r9d
    *(uint32_t*)0x7fff001fec18 = 0x884d2003;

    // 0x180708da3: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v8322;

    // 0x180708dbb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x17973877c3e270e0;

    // 0x180708dc6: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180708dd7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8385;

    // 0x180708e64: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v8554;

    // 0x180708e82: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8485;

    // 0x180708e99: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8620;

    // 0x180708ea1: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8633;

    // 0x180708f2d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8807;

    // 0x180708f44: cmp r8, rax
    *(bytes<0>*)<sym> = 0x42c7401118466e4c;

    // 0x180708f4b: mov dword ptr [rbp - 0xd8], esi
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180708f96: mov qword ptr [r15 + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v8910;

    // 0x180708fb6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1600429570fc07da;

    // 0x180708fce: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18070900e: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180709026: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc2897339b007178a;

    // 0x180709031: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1807090af: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9110;

    // 0x1807090ba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9269;

    // 0x1807090f9: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9326;

    // 0x180709109: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v9307;

    // 0x180709208: mov qword ptr [r13], rdi
    *(uint64_t*)0x7fff001fee40 = v9638;

    // 0x18070920c: mov qword ptr [r13 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t386;
    *(uint8_t*)0x7fff001feebe = t387;
    *(uint8_t*)0x7fff001feebd = t388;
    *(uint8_t*)0x7fff001feebc = t389;
    *(uint8_t*)0x7fff001feebb = t390;
    *(uint8_t*)0x7fff001feeba = t391;
    *(uint8_t*)0x7fff001feeb9 = t392;
    *(uint64_t*)0x7fff001feeb8 = v9388;

    // 0x180709210: mov qword ptr [r13 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t393;
    *(uint8_t*)0x7fff001feec6 = t394;
    *(uint8_t*)0x7fff001feec5 = t395;
    *(uint8_t*)0x7fff001feec4 = t396;
    *(uint8_t*)0x7fff001feec3 = t397;
    *(uint8_t*)0x7fff001feec2 = t398;
    *(uint8_t*)0x7fff001feec1 = t399;
    *(uint64_t*)0x7fff001feec0 = v9557;

    // 0x180709234: mov qword ptr [r13 + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v9718;

    // 0x1807092b1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9846;

    // 0x1807093be: mov qword ptr [r12 + 0x148], r8
    *(uint64_t*)0x7fff001fef88 = v9959;

    // 0x1807093cc: mov qword ptr [r12 + 0x140], rdi
    *(uint64_t*)0x7fff001fef80 = v9951;

    // 0x1807093da: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v10234;

    // 0x1807093e2: mov qword ptr [r12 + 0x150], rsi
    *(uint64_t*)0x7fff001fef90 = v10226;

    // 0x180709490: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v10412;

    // 0x180709498: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v10461;

    // 0x1807094a0: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10453;

    // 0x180709500: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10588;

    // 0x180db7035: push rbp
    *(uint8_t*)0x7fff001fee37 = t400;
    *(uint8_t*)0x7fff001fee36 = t401;
    *(uint8_t*)0x7fff001fee35 = t402;
    *(uint8_t*)0x7fff001fee34 = t403;
    *(uint8_t*)0x7fff001fee33 = t404;
    *(uint8_t*)0x7fff001fee32 = t405;
    *(uint8_t*)0x7fff001fee31 = t406;
    *(uint64_t*)0x7fff001fee30 = v10827;

    // 0x180db7048: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10854;

    // 0x180db7064: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db7075: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10908;

    // 0x180db708d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x57d0f5ac79e3dd6d;

    // 0x180db7093: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10947;

    // 0x180db70a6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x57d0f5ac79e3dd6e;

    // 0x180db70ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10977;

    // 0x180db70c7: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v11004;

    // 0x180db70db: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v11021;

    // 0x180db70f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11041;

    // 0x180db7106: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11064;

    // 0x180db7117: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11087;

    // 0x180db7121: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10928;

    // 0x180db7132: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11120;

    // 0x180db7141: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t407;
    *(uint8_t*)0x7fff001fec2e = t408;
    *(uint8_t*)0x7fff001fec2d = t409;
    *(uint8_t*)0x7fff001fec2c = t410;
    *(uint8_t*)0x7fff001fec2b = t411;
    *(uint8_t*)0x7fff001fec2a = t412;
    *(uint8_t*)0x7fff001fec29 = t413;
    *(uint64_t*)0x7fff001fec28 = v11141;

    // 0x180db7153: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0xe8;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x99;
    *(uint8_t*)0x7fff001fec14 = 0x27;
    *(uint8_t*)0x7fff001fec13 = 0xc7;
    *(uint8_t*)0x7fff001fec12 = 0xf8;
    *(uint8_t*)0x7fff001fec11 = 0xba;
    *(uint64_t*)0x7fff001fec10 = v11162;

    // 0x180db7165: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v11183;

    // 0x180db7189: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x98cfa7481f547bc;

    // 0x180db7192: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11233;

    // 0x180db71a2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x259d28173df4fe34;

    // 0x180db71a8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11265;

    // 0x180db71b9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x259d28173df4fe33;

    // 0x180db71cf: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11301;

    // 0x180db71d6: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v11303;

    // 0x180db71ea: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11335;

    // 0x180db71fb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11202;

    // 0x180db7206: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11377;

    // 0x180db720a: cmp rax, rdi
    *(bytes<0>*)<sym> = v11355;

    // 0x180db7219: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11420;

    // 0x180db722a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v11448;

    // 0x180db723e: mov eax, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x180db7241: and eax, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x180db7243: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t416;
    *(uint8_t*)0x7fff001fedea = t417;
    *(uint8_t*)0x7fff001fede9 = t418;
    *(uint32_t*)0x7fff001fede8 = v11470;

    // 0x180db7259: lea edi, [r11 + r15]
    *(bytes<0>*)<sym> = t414;

    // 0x180db725d: and edi, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x180db725f: lea edx, [r11 + r15]
    *(bytes<0>*)<sym> = t414;

    // 0x180db7263: add edx, 0x78
    *(bytes<0>*)<sym> = t420;

    // 0x180db7266: and edx, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x180db726f: mov esi, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x180db7275: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t423;
    *(uint8_t*)0x7fff001fedce = t424;
    *(uint8_t*)0x7fff001fedcd = t425;
    *(uint8_t*)0x7fff001fedcc = t426;
    *(uint8_t*)0x7fff001fedcb = t427;
    *(uint8_t*)0x7fff001fedca = t428;
    *(uint8_t*)0x7fff001fedc9 = t429;
    *(uint64_t*)0x7fff001fedc8 = v11533;

    // 0x180db7279: and esi, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x180db727b: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = t431;
    *(uint8_t*)0x7fff001fedf2 = t432;
    *(uint8_t*)0x7fff001fedf1 = t433;
    *(uint32_t*)0x7fff001fedf0 = v11556;

    // 0x180db7293: cmp eax, edi
    *(bytes<0>*)<sym> = t434;

    // 0x180db7299: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t435;

    // 0x180db72a2: and edi, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x180db72a6: cmp edx, 0x78
    *(bytes<0>*)<sym> = t437;

    // 0x180db72ac: add esi, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x180db72bf: mov ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x180db72c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t440;
    *(uint8_t*)0x7fff001fedc6 = t441;
    *(uint8_t*)0x7fff001fedc5 = t442;
    *(uint8_t*)0x7fff001fedc4 = t443;
    *(uint8_t*)0x7fff001fedc3 = t444;
    *(uint8_t*)0x7fff001fedc2 = t445;
    *(uint8_t*)0x7fff001fedc1 = t446;
    *(uint64_t*)0x7fff001fedc0 = v11673;

    // 0x180db72cd: and ecx, eax
    *(bytes<0>*)<sym> = t447;

    // 0x180db72cf: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint32_t*)0x7fff001fedf8 = v11698;

    // 0x180db72d9: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v10186;

    // 0x180db72e6: cmp r8d, edi
    *(bytes<0>*)<sym> = t451;

    // 0x180db72ef: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t436;

    // 0x180db72fa: mov r14d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x180db72fd: and r14d, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x180db7300: or r14d, r10d
    *(bytes<0>*)<sym> = t454;

    // 0x180db7303: add r14d, r13d
    *(bytes<0>*)<sym> = t455;

    // 0x180db730c: and r8d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x180db7311: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t457;

    // 0x180db731a: and eax, ebx
    *(bytes<0>*)<sym> = t458;

    // 0x180db731c: add eax, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x180db731e: or esi, eax
    *(bytes<0>*)<sym> = t460;

    // 0x180db7337: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t461;
    *(uint8_t*)0x7fff001fed4e = t462;
    *(uint8_t*)0x7fff001fed4d = t463;
    *(uint8_t*)0x7fff001fed4c = t464;
    *(uint8_t*)0x7fff001fed4b = t465;
    *(uint8_t*)0x7fff001fed4a = t466;
    *(uint8_t*)0x7fff001fed49 = t467;
    *(uint64_t*)0x7fff001fed48 = v11463;

    // 0x180db7349: mov ecx, r13d
    *(bytes<0>*)<sym> = t468;

    // 0x180db734c: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t469;
    *(uint8_t*)0x7fff001fed1e = t470;
    *(uint8_t*)0x7fff001fed1d = t471;
    *(uint8_t*)0x7fff001fed1c = t472;
    *(uint8_t*)0x7fff001fed1b = t473;
    *(uint8_t*)0x7fff001fed1a = t474;
    *(uint8_t*)0x7fff001fed19 = t475;
    *(uint64_t*)0x7fff001fed18 = v11898;

    // 0x180db7355: cmp r12d, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x180db7361: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t456;

    // 0x180db7375: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t477;

    // 0x180db7383: movzx eax, bl
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x180db73bc: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v12054;

    // 0x180db73ed: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t480;
    *(uint8_t*)0x7fff001fed5e = t481;
    *(uint8_t*)0x7fff001fed5d = t482;
    *(uint8_t*)0x7fff001fed5c = t483;
    *(uint8_t*)0x7fff001fed5b = t484;
    *(uint8_t*)0x7fff001fed5a = t485;
    *(uint8_t*)0x7fff001fed59 = t486;
    *(uint64_t*)0x7fff001fed58 = v12126;

    // 0x180db73fc: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t487;
    *(uint8_t*)0x7fff001fed66 = t488;
    *(uint8_t*)0x7fff001fed65 = t489;
    *(uint8_t*)0x7fff001fed64 = t490;
    *(uint8_t*)0x7fff001fed63 = t491;
    *(uint8_t*)0x7fff001fed62 = t492;
    *(uint8_t*)0x7fff001fed61 = t493;
    *(uint64_t*)0x7fff001fed60 = v12153;

    // 0x180db740b: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t494;
    *(uint8_t*)0x7fff001fec56 = t495;
    *(uint8_t*)0x7fff001fec55 = t496;
    *(uint8_t*)0x7fff001fec54 = t497;
    *(uint8_t*)0x7fff001fec53 = t498;
    *(uint8_t*)0x7fff001fec52 = t499;
    *(uint8_t*)0x7fff001fec51 = t500;
    *(uint64_t*)0x7fff001fec50 = v12170;

    // 0x180db741f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t501;
    *(uint8_t*)0x7fff001fed6e = t502;
    *(uint8_t*)0x7fff001fed6d = t503;
    *(uint8_t*)0x7fff001fed6c = t504;
    *(uint8_t*)0x7fff001fed6b = t505;
    *(uint8_t*)0x7fff001fed6a = t506;
    *(uint8_t*)0x7fff001fed69 = t507;
    *(uint64_t*)0x7fff001fed68 = v12197;

    // 0x180db7426: lea esi, [r15 + 0x78]
    *(bytes<0>*)<sym> = t508;

    // 0x180db742f: and esi, edx
    *(bytes<0>*)<sym> = t509;

    // 0x180db7431: cmp esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t510;

    // 0x180db7438: adc eax, 0
    *(bytes<0>*)<sym> = t511;

    // 0x180db7444: and ecx, edx
    *(bytes<0>*)<sym> = t512;

    // 0x180db7446: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t513;

    // 0x180db744d: adc eax, 0
    *(bytes<0>*)<sym> = t514;

    // 0x180db7466: and ecx, edx
    *(bytes<0>*)<sym> = t515;

    // 0x180db7468: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = t516;

    // 0x180db7471: movzx eax, al
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x180db7509: cmp r10, rax
    *(bytes<0>*)<sym> = 0x442a72f7ca1b86e8;

    // 0x180db750f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12528;

    // 0x180db7519: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180db7529: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12375;

    // 0x180db754a: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x26;

    // 0x180db756e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbf7e12cd2441c51;

    // 0x180db7574: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12652;

    // 0x180db7581: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180db75cb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x22cccf2586eca63b;

    // 0x180db75d1: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12764;

    // 0x180db75e0: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180db75eb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12790;

    // 0x180db7649: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xec;
    *(uint64_t*)0x7fff001fec90 = v12894;

    // 0x180db7658: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3;
    *(uint64_t*)0x7fff001fec98 = v12915;

    // 0x180db767a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db7693: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db76b8: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13044;

    // 0x180db76ee: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x17;
    *(uint8_t*)0x7fff001fec4e = 0xff;
    *(uint8_t*)0x7fff001fec4d = 0x66;
    *(uint8_t*)0x7fff001fec4c = 0xd8;
    *(uint8_t*)0x7fff001fec4b = 0x38;
    *(uint8_t*)0x7fff001fec4a = 0x7;
    *(uint8_t*)0x7fff001fec49 = 0x45;
    *(uint64_t*)0x7fff001fec48 = v13103;

    // 0x180db76f9: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xff;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v13122;

    // 0x180db7703: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v13141;

    // 0x180db770a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v13160;

    // 0x180db7726: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db7738: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13217;

    // 0x180db774a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xec;
    *(uint64_t*)0x7fff001feca0 = v13245;

    // 0x180db7761: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0xfe;
    *(uint8_t*)0x7fff001fed36 = 0x2b;
    *(uint8_t*)0x7fff001fed35 = 0x24;
    *(uint8_t*)0x7fff001fed34 = 0x13;
    *(uint32_t*)0x7fff001fed34 = 0xfe2b2413;

    // 0x180db777e: add eax, 0x88
    *(bytes<0>*)<sym> = t519;

    // 0x180db7788: and eax, edi
    *(bytes<0>*)<sym> = t520;

    // 0x180db778a: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t521;

    // 0x180db7791: adc edx, 0
    *(bytes<0>*)<sym> = t522;

    // 0x180db779d: and esi, edi
    *(bytes<0>*)<sym> = t523;

    // 0x180db77a4: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t524;

    // 0x180db77ab: adc edx, 0
    *(bytes<0>*)<sym> = t525;

    // 0x180db77c4: and esi, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x180db77c6: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = t527;

    // 0x180db77cc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0x64;
    *(uint8_t*)0x7fff001fed8d = 0x31;
    *(uint8_t*)0x7fff001fed8c = 0xb8;
    *(uint8_t*)0x7fff001fed8b = 0x1c;
    *(uint8_t*)0x7fff001fed8a = 0xe3;
    *(uint8_t*)0x7fff001fed89 = 0x30;
    *(uint64_t*)0x7fff001fed88 = v13426;

    // 0x180db77d7: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t528;
    *(uint8_t*)0x7fff001fec6e = t529;
    *(uint8_t*)0x7fff001fec6d = t530;
    *(uint8_t*)0x7fff001fec6c = t531;
    *(uint8_t*)0x7fff001fec6b = t532;
    *(uint8_t*)0x7fff001fec6a = t533;
    *(uint8_t*)0x7fff001fec69 = t534;
    *(uint64_t*)0x7fff001fec68 = v13439;

    // 0x180db77e2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t535;
    *(uint8_t*)0x7fff001fecae = t536;
    *(uint8_t*)0x7fff001fecad = t537;
    *(uint8_t*)0x7fff001fecac = t538;
    *(uint8_t*)0x7fff001fecab = t539;
    *(uint8_t*)0x7fff001fecaa = t540;
    *(uint8_t*)0x7fff001feca9 = t541;
    *(uint64_t*)0x7fff001feca8 = v13452;

    // 0x180db77ed: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x7f;
    *(uint8_t*)0x7fff001fec22 = 0xff;
    *(uint8_t*)0x7fff001fec21 = 0xb6;
    *(uint64_t*)0x7fff001fec20 = v13465;

    // 0x180db77fb: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t542;
    *(uint8_t*)0x7fff001fec76 = t543;
    *(uint8_t*)0x7fff001fec75 = t544;
    *(uint8_t*)0x7fff001fec74 = t545;
    *(uint8_t*)0x7fff001fec73 = t546;
    *(uint8_t*)0x7fff001fec72 = t547;
    *(uint8_t*)0x7fff001fec71 = t548;
    *(uint64_t*)0x7fff001fec70 = v13478;

    // 0x180db7809: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t549;
    *(uint8_t*)0x7fff001fec66 = t550;
    *(uint8_t*)0x7fff001fec65 = t551;
    *(uint8_t*)0x7fff001fec64 = t552;
    *(uint8_t*)0x7fff001fec63 = t553;
    *(uint8_t*)0x7fff001fec62 = t554;
    *(uint8_t*)0x7fff001fec61 = t555;
    *(uint64_t*)0x7fff001fec60 = v13491;

    // 0x180db7817: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t556;
    *(uint8_t*)0x7fff001fec7e = t557;
    *(uint8_t*)0x7fff001fec7d = t558;
    *(uint8_t*)0x7fff001fec7c = t559;
    *(uint8_t*)0x7fff001fec7b = t560;
    *(uint8_t*)0x7fff001fec7a = t561;
    *(uint8_t*)0x7fff001fec79 = t562;
    *(uint64_t*)0x7fff001fec78 = v13504;

    // 0x180db7825: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13517;

    // 0x180db7833: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13530;

    // 0x180db7841: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v13543;

    // 0x180db784f: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13556;

    // 0x180db7876: movzx edx, dl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x180db7900: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0xa7;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0x68;
    *(uint8_t*)0x7fff001fec8c = 0xe4;
    *(uint8_t*)0x7fff001fec8b = 0xc7;
    *(uint8_t*)0x7fff001fec8a = 0xd5;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v13750;

    // 0x180db7977: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x9d;
    *(uint8_t*)0x7fff001fecb6 = 0x8d;
    *(uint8_t*)0x7fff001fecb5 = 0x1;
    *(uint8_t*)0x7fff001fecb4 = 0x8e;
    *(uint8_t*)0x7fff001fecb3 = 0xe6;
    *(uint8_t*)0x7fff001fecb2 = 0x1a;
    *(uint8_t*)0x7fff001fecb1 = 0x9a;
    *(uint64_t*)0x7fff001fecb0 = v13894;

    // 0x180db7986: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x62;
    *(uint8_t*)0x7fff001fecbe = 0x73;
    *(uint8_t*)0x7fff001fecbd = 0x7e;
    *(uint8_t*)0x7fff001fecbc = 0x70;
    *(uint8_t*)0x7fff001fecbb = 0x1a;
    *(uint8_t*)0x7fff001fecba = 0x5;
    *(uint8_t*)0x7fff001fecb9 = 0x51;
    *(uint64_t*)0x7fff001fecb8 = v13921;

    // 0x180db799b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13950;

    // 0x180db79a2: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xdc;
    *(uint8_t*)0x7fff001fed56 = 0x44;
    *(uint8_t*)0x7fff001fed55 = 0x63;
    *(uint8_t*)0x7fff001fed54 = 0x43;
    *(uint8_t*)0x7fff001fed53 = 0xbb;
    *(uint8_t*)0x7fff001fed52 = 0x27;
    *(uint8_t*)0x7fff001fed51 = 0xf9;
    *(uint64_t*)0x7fff001fed50 = v13969;

    // 0x180db79c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcba6e7c5fdb83bd4;

    // 0x180db79ce: mov dword ptr [rbp - 0x104], edx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180db79de: mov qword ptr [rbp - 0x1b0], r14
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13573;

    // 0x180db7a17: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7e9dc7233b852915;

    // 0x180db7a1d: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180db7a5e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xacd7e798d25b2323;

    // 0x180db7a66: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180db7a9b: mov ecx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x180db7ace: mov ecx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x180db7adf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14336;

    // 0x180db7af4: cmp r8, rax
    *(bytes<0>*)<sym> = t567;

    // 0x180db7afa: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t568;
    *(uint8_t*)0x7fff001fee2b = t568;

    // 0x180db7b24: mov ecx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x180db7b3d: cmp r9, rax
    *(bytes<0>*)<sym> = t570;

    // 0x180db7b44: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t571;
    *(uint8_t*)0x7fff001fee2c = t571;

    // 0x180db7b6c: mov ecx, eax
    *(bytes<0>*)<sym> = t572;

    // 0x180db7b7b: mov edx, edi
    *(bytes<0>*)<sym> = t573;

    // 0x180db7b89: cmp r9, rax
    *(bytes<0>*)<sym> = t574;

    // 0x180db7b8f: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t575;
    *(uint8_t*)0x7fff001fee2d = t575;

    // 0x180db7bcb: movzx edx, dl
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x180db7bd5: and edx, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x180db7bd7: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t579;
    *(uint8_t*)0x7fff001fedf6 = t580;
    *(uint8_t*)0x7fff001fedf5 = t581;
    *(uint8_t*)0x7fff001fedf4 = t582;
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint64_t*)0x7fff001fedf0 = v14627;

    // 0x180db7c05: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14687;

    // 0x180db7c9f: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v14717;

    // 0x180db7ca6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14884;

    // 0x180db7cc4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xe6;
    *(uint8_t*)0x7fff001fecc6 = 0xb7;
    *(uint8_t*)0x7fff001fecc5 = 0x5d;
    *(uint8_t*)0x7fff001fecc4 = 0xc2;
    *(uint8_t*)0x7fff001fecc3 = 0x4d;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0x12;
    *(uint64_t*)0x7fff001fecc0 = v14912;

    // 0x180db7ccf: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180db7cff: mov qword ptr [rcx + rbx], rbx
    *(uint64_t*)0x7fff001fece0 = v14721;

    // 0x180db7d1c: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x6f;
    *(uint8_t*)0x7fff001fecce = 0xf7;
    *(uint8_t*)0x7fff001feccd = 0x7d;
    *(uint8_t*)0x7fff001feccc = 0x83;
    *(uint8_t*)0x7fff001feccb = 0x93;
    *(uint8_t*)0x7fff001fecca = 0x1;
    *(uint8_t*)0x7fff001fecc9 = 0x1;
    *(uint64_t*)0x7fff001fecc8 = v15020;

    // 0x180db7d29: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15038;

    // 0x180db7d77: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x8e;
    *(uint8_t*)0x7fff001fecd6 = 0xa6;
    *(uint8_t*)0x7fff001fecd5 = 0x3e;
    *(uint8_t*)0x7fff001fecd4 = 0xc1;
    *(uint8_t*)0x7fff001fecd3 = 0x60;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0xcc;
    *(uint64_t*)0x7fff001fecd0 = v15140;

    // 0x180db7d81: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180db7dba: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fece0 = v14721;

    // 0x180db7dd3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t593;
    *(uint8_t*)0x7fff001fece6 = t594;
    *(uint8_t*)0x7fff001fece5 = t595;
    *(uint8_t*)0x7fff001fece4 = t596;
    *(uint8_t*)0x7fff001fece3 = t597;
    *(uint8_t*)0x7fff001fece2 = t598;
    *(uint8_t*)0x7fff001fece1 = t599;
    *(uint64_t*)0x7fff001fece0 = v15230;

    // 0x180db7de1: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x51;
    *(uint8_t*)0x7fff001fed5e = 0xdf;
    *(uint8_t*)0x7fff001fed5d = 0xeb;
    *(uint8_t*)0x7fff001fed5c = 0x5d;
    *(uint8_t*)0x7fff001fed5b = 0xbd;
    *(uint8_t*)0x7fff001fed5a = 0x3c;
    *(uint8_t*)0x7fff001fed59 = 0x9e;
    *(uint64_t*)0x7fff001fed58 = v15254;

    // 0x180db7df4: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t600;
    *(uint8_t*)0x7fff001fecde = t601;
    *(uint8_t*)0x7fff001fecdd = t602;
    *(uint8_t*)0x7fff001fecdc = t603;
    *(uint8_t*)0x7fff001fecdb = t604;
    *(uint8_t*)0x7fff001fecda = t605;
    *(uint8_t*)0x7fff001fecd9 = t606;
    *(uint64_t*)0x7fff001fecd8 = v14901;

    // 0x180db7e7c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15446;

    // 0x180db7ea9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15499;

    // 0x180db7ec1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x36c224b7ad6d8e2;

    // 0x180db7f12: movups xmmword ptr [rdx + rcx], xmm1
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x10;

    // 0x180db7f2c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcb5661dc38b0fdeb;

    // 0x180db7f33: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v15647;

    // 0x180db7f7e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd5d4d3409462975;

    // 0x180db7f86: mov dword ptr [rbp - 0xc8], edx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180db7fc2: mov word ptr [rcx + rax], dx
    *(uint16_t*)0x7fff001fece0 = 0x2413;

    // 0x180db7fd8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v15823;

    // 0x180db7fe6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xae;
    *(uint8_t*)0x7fff001fedde = 0x77;
    *(uint8_t*)0x7fff001feddd = 0x7d;
    *(uint8_t*)0x7fff001feddc = 0xa2;
    *(uint8_t*)0x7fff001feddb = 0x45;
    *(uint8_t*)0x7fff001fedda = 0x93;
    *(uint8_t*)0x7fff001fedd9 = 0xb1;
    *(uint64_t*)0x7fff001fedd8 = v15847;

    // 0x180db8032: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t607;
    *(uint8_t*)0x7fff001fedd6 = t608;
    *(uint8_t*)0x7fff001fedd5 = t609;
    *(uint8_t*)0x7fff001fedd4 = t610;
    *(uint8_t*)0x7fff001fedd3 = t611;
    *(uint8_t*)0x7fff001fedd2 = t612;
    *(uint8_t*)0x7fff001fedd1 = t613;
    *(uint64_t*)0x7fff001fedd0 = v15950;

    // 0x180db80b5: mov qword ptr [rax], r15
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v15950;

    // 0x180db80b8: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t614;
    *(uint8_t*)0x7fff001fee7e = t615;
    *(uint8_t*)0x7fff001fee7d = t616;
    *(uint8_t*)0x7fff001fee7c = t617;
    *(uint8_t*)0x7fff001fee7b = t618;
    *(uint8_t*)0x7fff001fee7a = t619;
    *(uint8_t*)0x7fff001fee79 = t620;
    *(uint64_t*)0x7fff001fee78 = v16081;

    // 0x180db80cb: add eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x180db80d2: and eax, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x180db80d6: cmp eax, edx
    *(bytes<0>*)<sym> = t623;

    // 0x180db80df: add esi, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x180db80ed: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t625;

    // 0x180db80f6: and edx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x180db80f8: add edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t627;

    // 0x180db8108: or esi, edx
    *(bytes<0>*)<sym> = t628;

    // 0x180db8111: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t629;

    // 0x180db8122: movzx ecx, cl
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x180db81bc: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t632;
    *(uint8_t*)0x7fff001feebe = t633;
    *(uint8_t*)0x7fff001feebd = t634;
    *(uint8_t*)0x7fff001feebc = t635;
    *(uint8_t*)0x7fff001feebb = t636;
    *(uint8_t*)0x7fff001feeba = t637;
    *(uint8_t*)0x7fff001feeb9 = t638;
    *(uint64_t*)0x7fff001feeb8 = v16460;

    // 0x180db8249: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t639;
    *(uint8_t*)0x7fff001feec6 = t640;
    *(uint8_t*)0x7fff001feec5 = t641;
    *(uint8_t*)0x7fff001feec4 = t642;
    *(uint8_t*)0x7fff001feec3 = t643;
    *(uint8_t*)0x7fff001feec2 = t644;
    *(uint8_t*)0x7fff001feec1 = t645;
    *(uint64_t*)0x7fff001feec0 = v16649;

    // 0x180db8263: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15938;

    // 0x180db829d: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t646;
    *(uint8_t*)0x7fff001feee6 = t647;
    *(uint8_t*)0x7fff001feee5 = t648;
    *(uint8_t*)0x7fff001feee4 = t649;
    *(uint8_t*)0x7fff001feee3 = t650;
    *(uint8_t*)0x7fff001feee2 = t651;
    *(uint8_t*)0x7fff001feee1 = t652;
    *(uint64_t*)0x7fff001feee0 = v16748;

    // 0x180db8357: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16951;

    // 0x180db8391: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17009;

    // 0x180db83b6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17060;

    // 0x180db840a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17156;

    // 0x180db8417: movzx eax, al
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x180db841a: and eax, r10d
    *(bytes<0>*)<sym> = t655;

    // 0x180db8420: or r9d, eax
    *(bytes<0>*)<sym> = t656;

    // 0x180db8426: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t657;
    *(uint8_t*)0x7fff001fee0e = t658;
    *(uint8_t*)0x7fff001fee0d = t659;
    *(uint8_t*)0x7fff001fee0c = t660;
    *(uint8_t*)0x7fff001fee0b = t661;
    *(uint8_t*)0x7fff001fee0a = t662;
    *(uint8_t*)0x7fff001fee09 = t663;
    *(uint64_t*)0x7fff001fee08 = v17217;

    // 0x180db8495: mov qword ptr [rax + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v16878;

    // 0x180db8505: mov qword ptr [rbx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t664;
    *(uint8_t*)0x7fff001fef0e = t665;
    *(uint8_t*)0x7fff001fef0d = t666;
    *(uint8_t*)0x7fff001fef0c = t667;
    *(uint8_t*)0x7fff001fef0b = t668;
    *(uint8_t*)0x7fff001fef0a = t669;
    *(uint8_t*)0x7fff001fef09 = t670;
    *(uint64_t*)0x7fff001fef08 = v16987;

    // 0x180db8559: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17501;

    // 0x180db8563: mov qword ptr [rbx + 0x148], rsi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v17598;

    // 0x180db856a: mov qword ptr [rbx + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v17590;

    // 0x180db85c0: mov qword ptr [rbx + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v17703;

    // 0x180db85c7: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v17695;

    // 0x180db86de: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t671;
    *(uint8_t*)0x7fff001fefb6 = t672;
    *(uint8_t*)0x7fff001fefb5 = t673;
    *(uint8_t*)0x7fff001fefb4 = t674;
    *(uint8_t*)0x7fff001fefb3 = t675;
    *(uint8_t*)0x7fff001fefb2 = t676;
    *(uint8_t*)0x7fff001fefb1 = t677;
    *(uint64_t*)0x7fff001fefb0 = v18009;

    // 0x180db8808: mov qword ptr [r12 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v18354;

    // 0x180db8810: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v18346;

    // 0x180db88a7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v18514;

    // 0x1803e0823: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x8;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0828;

    // 0x1803e0830: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0835;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t685;
    *(uint8_t*)0x7fff001feff6 = t686;
    *(uint8_t*)0x7fff001feff5 = t687;
    *(uint8_t*)0x7fff001feff4 = t688;
    *(uint8_t*)0x7fff001feff3 = t689;
    *(uint8_t*)0x7fff001feff2 = t690;
    *(uint8_t*)0x7fff001feff1 = t691;
    *(uint64_t*)0x7fff001feff0 = v18799;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v18803;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v18813;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t692;
    *(uint8_t*)0x7fff001fefde = t693;
    *(uint8_t*)0x7fff001fefdd = t694;
    *(uint8_t*)0x7fff001fefdc = t695;
    *(uint8_t*)0x7fff001fefdb = t696;
    *(uint8_t*)0x7fff001fefda = t697;
    *(uint8_t*)0x7fff001fefd9 = t698;
    *(uint64_t*)0x7fff001fefd8 = v18819;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t699;
    *(uint8_t*)0x7fff001fefd6 = t700;
    *(uint8_t*)0x7fff001fefd5 = t701;
    *(uint8_t*)0x7fff001fefd4 = t702;
    *(uint8_t*)0x7fff001fefd3 = t703;
    *(uint8_t*)0x7fff001fefd2 = t704;
    *(uint8_t*)0x7fff001fefd1 = t705;
    *(uint64_t*)0x7fff001fefd0 = v18777;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t706;
    *(uint8_t*)0x7fff001fefce = t707;
    *(uint8_t*)0x7fff001fefcd = t708;
    *(uint8_t*)0x7fff001fefcc = t709;
    *(uint8_t*)0x7fff001fefcb = t710;
    *(uint8_t*)0x7fff001fefca = t711;
    *(uint8_t*)0x7fff001fefc9 = t712;
    *(uint64_t*)0x7fff001fefc8 = v18811;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;
```
