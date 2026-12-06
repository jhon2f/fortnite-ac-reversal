# Devirtualized pseudocode — chain bdll_1803bb6ce

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb6ce` |
| seed | `0xdbc84f76aa9ab8b1` |
| insns_emulated | `4000` |
| expected_insns | `2292` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2ce5eb68a7759516` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2169 |
| raw mem_writes | 5007 |
| stmts after lifting | 4052 |
| constant-only writes before fold | 2682 |
| constant-only writes after fold  | 2682 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1798 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.20 |

## Final register state (meta.final_regs)

```
   rax = 0x26bf048a25e58594
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x2ce5eb68a7759518
```

## CSE common sub-expressions

```
    t1 = (v2944 - v2831)
    t2 = (v9694 - v9687)
    t3 = (v9704 + v9696)
    t4 = (v9960 + v9954)
    t5 = (v9989 - v9987)
    t6 = (v10007 - v10005)
    t7 = (v10104 - v10005)
    t8 = (v10161 - v10017)
    t9 = (v10017 + v10005)
   t10 = (v10274 + v10270)
   t11 = (v10258 - v10276)
   t12 = (v10294 + v10284)
   t13 = (v9991 - v10304)
   t14 = (v10331 ^ v10339)
   t15 = (v10341 - v10005)
   t16 = (v10348 - v10017)
   t17 = (v10312 - v10270)
   t18 = (v10356 - v10270)
   t19 = (v10364 - v10380)
   t20 = (v10292 + v10380)
   t21 = (v10372 - v10380)
   t22 = (v10392 + v10410)
   t23 = (v10400 - v10410)
   t24 = (v10384 - v10449)
   t25 = zext<?>(v10623)
   t26 = zext<?>(v10631)
   t27 = zext<?>(v10640)
   t28 = zext<?>(v10645)
   t29 = (v10654 >> 0x1e)
   t30 = zext<?>(v10672)
   t31 = (v10435 - v10697)
   t32 = (v10697 + v10422)
   t33 = zext<?>(v10727)
   t34 = zext<?>(v10732)
   t35 = zext<?>(v10740)
   t36 = zext<?>(v10748)
   t37 = (v10339 >> 0x1f)
   t38 = zext<?>(v10772)
   t39 = zext<?>(v10775)
   t40 = concat(0x0, (((~(v10792) & ~(v10796)) == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, (((~(v10809) & ~(v10813)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v10817)
   t43 = zext<?>(v10828)
   t44 = zext<?>(v10837)
   t45 = (v10838 << 0x1f)
   t46 = (v10749 | v10848)
   t47 = (v10862 >> 0x3d)
   t48 = zext<?>(v10891)
   t49 = zext<?>(v10901)
   t50 = zext<?>(v10909)
   t51 = (v10917 >> 0x3e)
   t52 = concat(extract<63:8>(v10776), (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v10943)
   t54 = concat(extract<63:8>(v10944), ((v10957 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, ((((~(v10792) & ~(v10796)) == 1) ? 0x1 : 0x0) & ((v10957 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, (((((~(v10792) & ~(v10796)) == 1) ? 0x1 : 0x0) & ((v10957 == 1) ? 0x1 : 0x0)) | (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0)))
   t57 = concat(extract<63:8>(v10944), (((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v10985)
   t59 = zext<?>(v10994)
   t60 = concat(extract<63:8>(v10995), ((v11008 == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, ((((~(v10809) & ~(v10813)) == 1) ? 0x1 : 0x0) & ((v11008 == 1) ? 0x1 : 0x0)))
   t62 = concat(0x0, (((((~(v10809) & ~(v10813)) == 1) ? 0x1 : 0x0) & ((v11008 == 1) ? 0x1 : 0x0)) | (((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0)))
   t63 = concat(0x0, ((((((~(v10809) & ~(v10813)) == 1) ? 0x1 : 0x0) & ((v11008 == 1) ? 0x1 : 0x0)) | (((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10891)))
   t64 = concat(0x0, (0x2 + extract<7:0>(v10919)))
   t65 = concat(0x0, ((0x2 + extract<7:0>(v10919)) + (((((~(v10792) & ~(v10796)) == 1) ? 0x1 : 0x0) & ((v10957 == 1) ? 0x1 : 0x0)) | (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0))))
   t66 = concat(0x0, (((0x2 + extract<7:0>(v10919)) + (((((~(v10792) & ~(v10796)) == 1) ? 0x1 : 0x0) & ((v10957 == 1) ? 0x1 : 0x0)) | (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0))) - ((((((~(v10809) & ~(v10813)) == 1) ? 0x1 : 0x0) & ((v11008 == 1) ? 0x1 : 0x0)) | (((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10891))))
   t67 = zext<?>(v11059)
   t68 = (v11060 << 0x3e)
   t69 = (v10855 & v11069)
   t70 = (v11071 | v11062)
   t71 = (v11078 - v10414)
   t72 = (v11104 - v10682)
   t73 = (v11128 + v10719)
   t74 = (v11206 - v11198)
   t75 = (v11208 + v11216)
   t76 = (v11172 ^ v3084)
   t77 = (v11267 - v11224)
   t78 = (v11285 - v11263)
   t79 = (v11293 + v11216)
   t80 = (v11263 + v11311)
   t81 = (v11245 - v11315)
   t82 = (v11336 + v11328)
   t83 = (v11338 + v11185)
   t84 = (v11362 - v11354)
   t85 = (v11364 - v11311)
   t86 = (v11372 - v11380)
   t87 = (v11395 + v11309)
   t88 = (v11328 - v11380)
   t89 = (v12408 - v12410)
   t90 = (v12412 + v12401)
   t91 = (v12437 + v12445)
   t92 = (v12472 + v12453)
   t93 = (v12474 - v12410)
   t94 = (v12494 - v12490)
   t95 = (v12496 + v12437)
   t96 = concat(extract<63:8>(v12702), 0x0)
   t97 = (v12750 + v11437)
   t98 = (v12774 + v12453)
   t99 = (v12790 + v11315)
  t100 = (v12792 + v11380)
  t101 = (v12782 - v12410)
  t102 = (v12800 + v12410)
  t103 = (v12808 - v12490)
  t104 = (v12824 + v12490)
  t105 = (v12864 + v12856)
  t106 = (v12866 + v12876)
  t107 = -(v12899)
  t108 = (v12928 - v12922)
  t109 = (v13014 + v12922)
  t110 = (v12899 + v13018)
  t111 = -(v13018)
  t112 = (v13042 + v13026)
  t113 = (v13078 ^ v3084)
  t114 = (v13093 - v13086)
  t115 = (v13086 + v13112)
  t116 = -(v13116)
  t117 = (v13158 - v13116)
  t118 = (v13156 - v13116)
  t119 = (v13116 + v13144)
  t120 = (v13148 - v13144)
  t121 = (v13162 - v13144)
  t122 = (v13170 - v13144)
  t123 = (v13144 + v13124)
  t124 = (v13095 - v13210)
  t125 = (v13230 + v13264)
  t126 = (v13246 - v13264)
  t127 = (v13256 - v13264)
  t128 = (v13312 + v13296)
  t129 = -(v13337)
  t130 = (v13355 - v13337)
  t131 = (v13337 + v13351)
  t132 = (v13357 - v13351)
  t133 = (v13339 - v13351)
  t134 = (v13365 + v13391)
  t135 = (v13381 - v13391)
  t136 = (v13411 + v13395)
  t137 = (v13831 - v13829)
  t138 = (v13841 + v13829)
  t139 = (v14955 * v14953)
  t140 = (v14961 >> 0x20)
  t141 = (v14970 >> 0x3c)
  t142 = (v14963 >> (zext<64>(extract<7:0>(v14972)) & 0x3f))
  t143 = (v14979 ^ v14957)
  t144 = (v14988 * v14953)
  t145 = (v14995 ^ v14951)
  t146 = (v15006 * v14999)
  t147 = -(v15008)
  t148 = (v15024 * v14999)
  t149 = -(v15026)
  t150 = (v15042 * v14999)
  t151 = -(v15044)
  t152 = (v15060 * v14999)
  t153 = (v15066 ^ v14951)
  t154 = (v15068 ^ v15062)
  t155 = (v15082 * v14999)
  t156 = (v15088 - v15084)
  t157 = extract<63:56>(v2059)
  t158 = extract<55:48>(v2059)
  t159 = extract<47:40>(v2059)
  t160 = extract<39:32>(v2059)
  t161 = extract<31:24>(v2059)
  t162 = extract<23:16>(v2059)
  t163 = extract<15:8>(v2059)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2054)
  t200 = extract<55:48>(v2054)
  t201 = extract<47:40>(v2054)
  t202 = extract<39:32>(v2054)
  t203 = extract<31:24>(v2054)
  t204 = extract<23:16>(v2054)
  t205 = extract<15:8>(v2054)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2247)
  t214 = extract<55:48>(v2247)
  t215 = extract<47:40>(v2247)
  t216 = extract<39:32>(v2247)
  t217 = extract<31:24>(v2247)
  t218 = extract<23:16>(v2247)
  t219 = extract<15:8>(v2247)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2053)
  t228 = extract<55:48>(v2053)
  t229 = extract<47:40>(v2053)
  t230 = extract<39:32>(v2053)
  t231 = extract<31:24>(v2053)
  t232 = extract<23:16>(v2053)
  t233 = extract<15:8>(v2053)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2944)
  t242 = extract<55:48>(v2944)
  t243 = extract<47:40>(v2944)
  t244 = extract<39:32>(v2944)
  t245 = extract<31:24>(v2944)
  t246 = extract<23:16>(v2944)
  t247 = extract<15:8>(v2944)
  t248 = extract<63:56>(v2993)
  t249 = extract<55:48>(v2993)
  t250 = extract<47:40>(v2993)
  t251 = extract<39:32>(v2993)
  t252 = extract<31:24>(v2993)
  t253 = extract<23:16>(v2993)
  t254 = extract<15:8>(v2993)
  t255 = extract<63:56>(v3006)
  t256 = extract<55:48>(v3006)
  t257 = extract<47:40>(v3006)
  t258 = extract<39:32>(v3006)
  t259 = extract<31:24>(v3006)
  t260 = extract<23:16>(v3006)
  t261 = extract<15:8>(v3006)
  t262 = extract<63:56>(v3019)
  t263 = extract<55:48>(v3019)
  t264 = extract<47:40>(v3019)
  t265 = extract<39:32>(v3019)
  t266 = extract<31:24>(v3019)
  t267 = extract<23:16>(v3019)
  t268 = extract<15:8>(v3019)
  t269 = extract<63:56>(v3032)
  t270 = extract<55:48>(v3032)
  t271 = extract<47:40>(v3032)
  t272 = extract<39:32>(v3032)
  t273 = extract<31:24>(v3032)
  t274 = extract<23:16>(v3032)
  t275 = extract<15:8>(v3032)
  t276 = extract<63:56>(v3058)
  t277 = extract<55:48>(v3058)
  t278 = extract<47:40>(v3058)
  t279 = extract<39:32>(v3058)
  t280 = extract<31:24>(v3058)
  t281 = extract<23:16>(v3058)
  t282 = extract<15:8>(v3058)
  t283 = extract<63:56>(v3084)
  t284 = extract<55:48>(v3084)
  t285 = extract<47:40>(v3084)
  t286 = extract<39:32>(v3084)
  t287 = extract<31:24>(v3084)
  t288 = extract<23:16>(v3084)
  t289 = extract<15:8>(v3084)
  t290 = extract<63:56>(v9968)
  t291 = extract<55:48>(v9968)
  t292 = extract<47:40>(v9968)
  t293 = extract<39:32>(v9968)
  t294 = extract<31:24>(v9968)
  t295 = extract<23:16>(v9968)
  t296 = extract<15:8>(v9968)
  t297 = extract<63:56>(v10414)
  t298 = extract<55:48>(v10414)
  t299 = extract<47:40>(v10414)
  t300 = extract<39:32>(v10414)
  t301 = extract<31:24>(v10414)
  t302 = extract<23:16>(v10414)
  t303 = extract<15:8>(v10414)
  t304 = (0xa774f8d0 & extract<31:0>(v10621))
  t305 = (v10623 + v10623)
  t306 = extract<31:0>((v10611 + v10339))
  t307 = (v10640 - v10631)
  t308 = (extract<31:0>(v10656) & 0x4b4b3d56)
  t309 = extract<63:56>(v10682)
  t310 = extract<55:48>(v10682)
  t311 = extract<47:40>(v10682)
  t312 = extract<39:32>(v10682)
  t313 = extract<31:24>(v10682)
  t314 = extract<23:16>(v10682)
  t315 = extract<15:8>(v10682)
  t316 = extract<31:0>(v10621)
  t317 = (v10727 & 0x7fffffff)
  t318 = (v10640 & 0x7fffffff)
  t319 = (v10645 & 0x7fffffff)
  t320 = extract<31:0>((v10765 + v10756))
  t321 = (extract<31:0>(v10756) & 0x7fffffff)
  t322 = (v10732 - v10740)
  t323 = (v10748 - v10740)
  t324 = (v10772 + extract<31:0>(v10798))
  t325 = (v10817 - v10672)
  t326 = (v10828 - extract<31:0>(v10815))
  t327 = (extract<31:0>(v10864) & 0x4)
  t328 = (v10817 & 0x7fffffff)
  t329 = (v10837 & 0x7fffffff)
  t330 = (v10775 - v10901)
  t331 = (0x25a59eab + extract<31:0>(v10798))
  t332 = (v10943 & 0x7fffffff)
  t333 = (v10909 - v10901)
  t334 = (v10672 + extract<31:0>(v10815))
  t335 = -(v10985)
  t336 = (v10994 & 0x7fffffff)
  t337 = (((0x2 + extract<7:0>(v10919)) + (((((~(v10792) & ~(v10796)) == 1) ? 0x1 : 0x0) & ((v10957 == 1) ? 0x1 : 0x0)) | (((~(v10935) & ~(v10939)) == 1) ? 0x1 : 0x0))) - ((((((~(v10809) & ~(v10813)) == 1) ? 0x1 : 0x0) & ((v11008 == 1) ? 0x1 : 0x0)) | (((~(v10977) & ~(v10981)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10891)))
  t338 = zext<?>(v11058)
  t339 = extract<63:56>(v11078)
  t340 = extract<55:48>(v11078)
  t341 = extract<47:40>(v11078)
  t342 = extract<39:32>(v11078)
  t343 = extract<31:24>(v11078)
  t344 = extract<23:16>(v11078)
  t345 = extract<15:8>(v11078)
  t346 = extract<63:56>(v11132)
  t347 = extract<55:48>(v11132)
  t348 = extract<47:40>(v11132)
  t349 = extract<39:32>(v11132)
  t350 = extract<31:24>(v11132)
  t351 = extract<23:16>(v11132)
  t352 = extract<15:8>(v11132)
  t353 = extract<63:56>(v11267)
  t354 = extract<55:48>(v11267)
  t355 = extract<47:40>(v11267)
  t356 = extract<39:32>(v11267)
  t357 = extract<31:24>(v11267)
  t358 = extract<23:16>(v11267)
  t359 = extract<15:8>(v11267)
  t360 = extract<63:56>(v11315)
  t361 = extract<55:48>(v11315)
  t362 = extract<47:40>(v11315)
  t363 = extract<39:32>(v11315)
  t364 = extract<31:24>(v11315)
  t365 = extract<23:16>(v11315)
  t366 = extract<15:8>(v11315)
  t367 = extract<63:56>(v11380)
  t368 = extract<55:48>(v11380)
  t369 = extract<47:40>(v11380)
  t370 = extract<39:32>(v11380)
  t371 = extract<31:24>(v11380)
  t372 = extract<23:16>(v11380)
  t373 = extract<15:8>(v11380)
  t374 = extract<63:56>(v11395)
  t375 = extract<55:48>(v11395)
  t376 = extract<47:40>(v11395)
  t377 = extract<39:32>(v11395)
  t378 = extract<31:24>(v11395)
  t379 = extract<23:16>(v11395)
  t380 = extract<15:8>(v11395)
  t381 = extract<63:56>(v11422)
  t382 = extract<55:48>(v11422)
  t383 = extract<47:40>(v11422)
  t384 = extract<39:32>(v11422)
  t385 = extract<31:24>(v11422)
  t386 = extract<23:16>(v11422)
  t387 = extract<15:8>(v11422)
  t388 = extract<63:56>(v11437)
  t389 = extract<55:48>(v11437)
  t390 = extract<47:40>(v11437)
  t391 = extract<39:32>(v11437)
  t392 = extract<31:24>(v11437)
  t393 = extract<23:16>(v11437)
  t394 = extract<15:8>(v11437)
  t395 = extract<63:56>(v12689)
  t396 = extract<55:48>(v12689)
  t397 = extract<47:40>(v12689)
  t398 = extract<39:32>(v12689)
  t399 = extract<31:24>(v12689)
  t400 = extract<23:16>(v12689)
  t401 = extract<15:8>(v12689)
  t402 = extract<63:56>(v12702)
  t403 = extract<55:48>(v12702)
  t404 = extract<47:40>(v12702)
  t405 = extract<39:32>(v12702)
  t406 = extract<31:24>(v12702)
  t407 = extract<23:16>(v12702)
  t408 = extract<15:8>(v12702)
  t409 = extract<63:56>(v12880)
  t410 = extract<55:48>(v12880)
  t411 = extract<47:40>(v12880)
  t412 = extract<39:32>(v12880)
  t413 = extract<31:24>(v12880)
  t414 = extract<23:16>(v12880)
  t415 = extract<15:8>(v12880)
  t416 = extract<63:56>(v13046)
  t417 = extract<55:48>(v13046)
  t418 = extract<47:40>(v13046)
  t419 = extract<39:32>(v13046)
  t420 = extract<31:24>(v13046)
  t421 = extract<23:16>(v13046)
  t422 = extract<15:8>(v13046)
  t423 = extract<63:56>(v13316)
  t424 = extract<55:48>(v13316)
  t425 = extract<47:40>(v13316)
  t426 = extract<39:32>(v13316)
  t427 = extract<31:24>(v13316)
  t428 = extract<23:16>(v13316)
  t429 = extract<15:8>(v13316)
  t430 = extract<63:56>(v13415)
  t431 = extract<55:48>(v13415)
  t432 = extract<47:40>(v13415)
  t433 = extract<39:32>(v13415)
  t434 = extract<31:24>(v13415)
  t435 = extract<23:16>(v13415)
  t436 = extract<15:8>(v13415)
  t437 = extract<63:56>(v13847)
  t438 = extract<55:48>(v13847)
  t439 = extract<47:40>(v13847)
  t440 = extract<39:32>(v13847)
  t441 = extract<31:24>(v13847)
  t442 = extract<23:16>(v13847)
  t443 = extract<15:8>(v13847)
  t444 = extract<63:56>(v14827)
  t445 = extract<55:48>(v14827)
  t446 = extract<47:40>(v14827)
  t447 = extract<39:32>(v14827)
  t448 = extract<31:24>(v14827)
  t449 = extract<23:16>(v14827)
  t450 = extract<15:8>(v14827)
  t451 = extract<63:56>(v14831)
  t452 = extract<55:48>(v14831)
  t453 = extract<47:40>(v14831)
  t454 = extract<39:32>(v14831)
  t455 = extract<31:24>(v14831)
  t456 = extract<23:16>(v14831)
  t457 = extract<15:8>(v14831)
  t458 = extract<63:56>(v14847)
  t459 = extract<55:48>(v14847)
  t460 = extract<47:40>(v14847)
  t461 = extract<39:32>(v14847)
  t462 = extract<31:24>(v14847)
  t463 = extract<23:16>(v14847)
  t464 = extract<15:8>(v14847)
  t465 = extract<63:56>(v14805)
  t466 = extract<55:48>(v14805)
  t467 = extract<47:40>(v14805)
  t468 = extract<39:32>(v14805)
  t469 = extract<31:24>(v14805)
  t470 = extract<23:16>(v14805)
  t471 = extract<15:8>(v14805)
  t472 = extract<63:56>(v14839)
  t473 = extract<55:48>(v14839)
  t474 = extract<47:40>(v14839)
  t475 = extract<39:32>(v14839)
  t476 = extract<31:24>(v14839)
  t477 = extract<23:16>(v14839)
  t478 = extract<15:8>(v14839)
  t479 = extract<7:0>(v15084)
  t480 = (0x2 * extract<7:0>(v15084))
  t481 = (0x3 * extract<7:0>(v15084))
  t482 = (0x4 * extract<7:0>(v15084))
  t483 = (0x5 * extract<7:0>(v15084))
  t484 = (0x6 * extract<7:0>(v15084))
  t485 = (0x7 * extract<7:0>(v15084))
  t486 = (0x8 * extract<7:0>(v15084))
  t487 = (0x9 * extract<7:0>(v15084))
  t488 = (0xa * extract<7:0>(v15084))
  t489 = (0xb * extract<7:0>(v15084))
  t490 = (0xc * extract<7:0>(v15084))
  t491 = (0xd * extract<7:0>(v15084))
  t492 = (0xe * extract<7:0>(v15084))
  t493 = (0xf * extract<7:0>(v15084))
  t494 = (0x10 * extract<7:0>(v15084))
  t495 = (0x11 * extract<7:0>(v15084))
  t496 = (0x12 * extract<7:0>(v15084))
  t497 = (0x13 * extract<7:0>(v15084))
  t498 = (0x14 * extract<7:0>(v15084))
  t499 = (0x15 * extract<7:0>(v15084))
  t500 = (0x16 * extract<7:0>(v15084))
  t501 = (0x17 * extract<7:0>(v15084))
  t502 = (0x18 * extract<7:0>(v15084))
  t503 = (0x19 * extract<7:0>(v15084))
  t504 = (0x1a * extract<7:0>(v15084))
  t505 = (0x1b * extract<7:0>(v15084))
  t506 = (0x1c * extract<7:0>(v15084))
  t507 = (0x1d * extract<7:0>(v15084))
  t508 = (0x1e * extract<7:0>(v15084))
  t509 = (0x1f * extract<7:0>(v15084))
  t510 = (0x20 * extract<7:0>(v15084))
  t511 = (0x21 * extract<7:0>(v15084))
  t512 = (0x22 * extract<7:0>(v15084))
  t513 = (0x23 * extract<7:0>(v15084))
  t514 = (0x24 * extract<7:0>(v15084))
  t515 = (0x25 * extract<7:0>(v15084))
  t516 = (0x26 * extract<7:0>(v15084))
  t517 = (0x27 * extract<7:0>(v15084))
  t518 = (0x28 * extract<7:0>(v15084))
  t519 = (0x29 * extract<7:0>(v15084))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814cc845: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18117d92e: mov rbp, rsp
    rbp = v2770;

    // 0x18117d938: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18117d93d: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18117d969: mov r8, rsi
    r8 = v2827;

    // 0x18117d973: mov rax, rdx
    rax = v2792;

    // 0x18117d97d: mov r11, rdx
    r11 = v2792;

    // 0x18117d9be: mov rdi, r9
    rdi = v2905;

    // 0x18117d9d5: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x18117d9e1: sub rdi, r10
    rdi = t1;

    // 0x18117d9eb: imul rdi, r8
    rdi = v2957;

    // 0x18117d9ef: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18117d9fa: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18117da03: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18117da12: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18117da21: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18117da30: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18117da3c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18117da5a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18117da69: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18117da9a: imul rcx, r8
    rcx = v2886;

    // 0x18117dab6: mov rdi, rax
    rdi = v3136;

    // 0x18117dab9: mov r10, rax
    r10 = v3136;

    // 0x18117dac7: mov rax, rdi
    rax = v3195;

    // 0x18117dace: mov r8, rcx
    r8 = v3142;

    // 0x18117db00: or rdx, rbx
    rdx = v3290;

    // 0x18117db06: mov rax, r10
    rax = v3182;

    // 0x18117db65: or rdx, rcx
    rdx = v3445;

    // 0x18117db72: mov r8, rdx
    r8 = v3461;

    // 0x18117db75: xor r8, rdi
    r8 = v3468;

    // 0x18117db7c: mov rcx, r8
    rcx = v3479;

    // 0x18117db83: mov rax, r8
    rax = v3479;

    // 0x18117db9a: mov r14, rdx
    r14 = v3461;

    // 0x18117db9d: xor r14, r8
    r14 = v3515;

    // 0x18117dba4: mov rcx, r14
    rcx = v3526;

    // 0x18117dbab: mov r15, r14
    r15 = v3526;

    // 0x18117dbc3: mov r12, rax
    r12 = v3555;

    // 0x18117dbe8: mov r8, rdx
    r8 = v3461;

    // 0x18117dbef: xor r8, rdi
    r8 = v3605;

    // 0x18117dbf6: mov rcx, r8
    rcx = v3627;

    // 0x18117dbfd: mov r14, r8
    r14 = v3627;

    // 0x18117dc3e: mov r8, rdx
    r8 = v3461;

    // 0x18117dc41: xor r8, rdi
    r8 = v3713;

    // 0x18117dc48: mov rcx, r8
    rcx = v3724;

    // 0x18117dc4f: mov r14, r8
    r14 = v3724;

    // 0x18117dc99: mov rcx, r10
    rcx = v3829;

    // 0x18117dca3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v2925;

    // 0x18117dcab: imul rcx, qword ptr [rbp - 0x90]
    rcx = v3853;

    // 0x18117dcc8: mov r14, qword ptr [rbp - 0x88]
    r14 = v2794;

    // 0x18117dcd2: mov rdi, r9
    rdi = v2905;

    // 0x18117dce2: mov r8, rdx
    r8 = v3867;

    // 0x18117dce5: xor r8, r13
    r8 = v3890;

    // 0x18117dcec: mov rcx, r8
    rcx = v3901;

    // 0x18117dcf3: mov r12, r8
    r12 = v3901;

    // 0x18117dd1b: mov r8, rdx
    r8 = v3867;

    // 0x18117dd1e: xor r8, rdi
    r8 = v3951;

    // 0x18117dd25: mov rcx, r8
    rcx = v3962;

    // 0x18117dd2c: mov r13, r8
    r13 = v3962;

    // 0x18117dd66: mov rax, rdx
    rax = v3867;

    // 0x18117dd6d: xor rax, rdi
    rax = v4037;

    // 0x18117dd74: mov rcx, rax
    rcx = v4059;

    // 0x18117dd7b: mov r8, rax
    r8 = v4059;

    // 0x18117ddbb: xor rdx, rax
    rdx = v4149;

    // 0x18117ddc2: mov rcx, rdx
    rcx = v4158;

    // 0x18117ddc9: mov r8, rdx
    r8 = v4158;

    // 0x18117de1a: or rax, r10
    rax = v3829;

    // 0x18117de1d: imul r15, rax
    r15 = v3932;

    // 0x18117de21: mov rdi, rax
    rdi = v4282;

    // 0x18117de35: mov r13, r14
    r13 = v3871;

    // 0x18117de5b: imul rsi, rdi
    rsi = v4335;

    // 0x18117de62: mov r14, qword ptr [rbp - 0x90]
    r14 = v2829;

    // 0x18117de69: imul rcx, r14
    rcx = v4306;

    // 0x18117de78: imul rdx, r14
    rdx = v4365;

    // 0x18117deaa: mov rdx, rdi
    rdx = v4381;

    // 0x18117dead: mov rbx, rdi
    rbx = v4381;

    // 0x18117debb: mov rdi, rdx
    rdi = v4475;

    // 0x18117dec2: mov rdx, rax
    rdx = v4387;

    // 0x18117dec5: mov r10, rax
    r10 = v4387;

    // 0x18117ded5: mov r8, rdx
    r8 = v4510;

    // 0x18117def8: mov r11, r8
    r11 = v4519;

    // 0x18117df0b: or r9, rdi
    r9 = v4603;

    // 0x18117df11: mov rdi, rbx
    rdi = v4462;

    // 0x18117df18: mov rbx, rdi
    rbx = v4626;

    // 0x18117df65: mov rdx, r9
    rdx = v4610;

    // 0x18117df75: or rdx, rax
    rdx = v4765;

    // 0x18117df7b: mov rcx, rdx
    rcx = v4790;

    // 0x18117df7e: mov rdi, rdx
    rdi = v4790;

    // 0x18117df96: mov rax, rcx
    rax = v4812;

    // 0x18117df9c: mov rsi, rax
    rsi = v4823;

    // 0x18117dfa6: add rcx, rdx
    rcx = v4824;

    // 0x18117dfb6: mov rdi, rax
    rdi = v4844;

    // 0x18117dfbd: sub rdi, rax
    rdi = v4853;

    // 0x18117dfcd: add rdx, rdi
    rdx = v4860;

    // 0x18117dfd0: add rax, rsi
    rax = v4828;

    // 0x18117dfe0: mov r8, rax
    r8 = v4883;

    // 0x18117dfe3: xor r8, rdi
    r8 = v4899;

    // 0x18117dfea: mov rcx, r8
    rcx = v4910;

    // 0x18117dff1: mov rsi, r8
    rsi = v4910;

    // 0x18117e00c: mov r8, rax
    r8 = v4883;

    // 0x18117e00f: xor r8, rdi
    r8 = v4950;

    // 0x18117e016: mov rcx, r8
    rcx = v4961;

    // 0x18117e01d: mov r9, r8
    r9 = v4961;

    // 0x18117e048: mov r8, rax
    r8 = v4883;

    // 0x18117e04b: xor r8, rdi
    r8 = v5017;

    // 0x18117e052: mov rcx, r8
    rcx = v5028;

    // 0x18117e059: mov r12, r8
    r12 = v5028;

    // 0x18117e077: mov r8, rax
    r8 = v4883;

    // 0x18117e07a: xor r8, rdi
    r8 = v5075;

    // 0x18117e081: mov rcx, r8
    rcx = v5086;

    // 0x18117e088: mov r9, r8
    r9 = v5086;

    // 0x18117e0bf: mov r15, rax
    r15 = v4883;

    // 0x18117e0c6: mov r12, rax
    r12 = v4883;

    // 0x18117e143: mov rax, rcx
    rax = v5410;

    // 0x18117e146: mov rdi, rcx
    rdi = v5410;

    // 0x18117e150: mov r11, qword ptr [rbp - 0x18]
    r11 = v4282;

    // 0x18117e157: imul rax, qword ptr [rbp - 0x10]
    rax = v2925;

    // 0x18117e160: imul rax, r14
    rax = v5440;

    // 0x18117e164: mov r9, r13
    r9 = v4316;

    // 0x18117e17b: mov r15, qword ptr [rbp - 0x120]
    r15 = v3136;

    // 0x18117e190: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3195;

    // 0x18117e197: mov rsi, rdx
    rsi = v5507;

    // 0x18117e19e: or rax, rsi
    rax = v5481;

    // 0x18117e1ac: mov r13, qword ptr [rbp - 0x80]
    r13 = v3313;

    // 0x18117e1bd: or rax, rcx
    rax = v5560;

    // 0x18117e1c7: mov rcx, r12
    rcx = v5574;

    // 0x18117e1df: mov rsi, r11
    rsi = v5427;

    // 0x18117e1e2: or rsi, rdx
    rsi = v5616;

    // 0x18117e1e5: imul rcx, rsi
    rcx = v5578;

    // 0x18117e1e9: mov rdi, rsi
    rdi = v5618;

    // 0x18117e1ef: imul rcx, r14
    rcx = v5631;

    // 0x18117e205: mov r10, r9
    r10 = v5452;

    // 0x18117e208: mov rcx, r12
    rcx = v5574;

    // 0x18117e20b: mov r11, qword ptr [rbp - 0x20]
    r11 = v3045;

    // 0x18117e212: mov rdx, rcx
    rdx = v5660;

    // 0x18117e238: imul rsi, rdi
    rsi = v5680;

    // 0x18117e23f: imul rdx, r14
    rdx = v5718;

    // 0x18117e248: mov r12, r8
    r12 = v5471;

    // 0x18117e258: mov rax, rcx
    rax = v5660;

    // 0x18117e283: mov rdx, rdi
    rdx = v5629;

    // 0x18117e286: mov rsi, rdi
    rsi = v5629;

    // 0x18117e289: imul rsi, r8
    rsi = v5772;

    // 0x18117e290: imul rsi, r14
    rsi = v5828;

    // 0x18117e30a: imul rdi, rdx
    rdi = v5951;

    // 0x18117e30e: mov r9, rdx
    r9 = v5820;

    // 0x18117e314: imul rcx, r14
    rcx = v5983;

    // 0x18117e31e: mov rax, r15
    rax = v5477;

    // 0x18117e334: mov r11, rbx
    r11 = v5505;

    // 0x18117e33a: mov r8, rdi
    r8 = v6046;

    // 0x18117e341: or rsi, r8
    rsi = v6020;

    // 0x18117e351: mov rdx, r13
    rdx = v5541;

    // 0x18117e36a: or rsi, rcx
    rsi = v6101;

    // 0x18117e374: mov rcx, r15
    rcx = v6115;

    // 0x18117e37d: mov r13, r9
    r13 = v5981;

    // 0x18117e384: imul rcx, r9
    rcx = v6119;

    // 0x18117e38b: imul rcx, r14
    rcx = v6152;

    // 0x18117e393: mov rbx, rax
    rbx = v6014;

    // 0x18117e3ae: mov rax, r11
    rax = v6044;

    // 0x18117e3b5: mov r8, rdi
    r8 = v6198;

    // 0x18117e3bc: or r9, r8
    r9 = v6170;

    // 0x18117e3da: or r9, rsi
    r9 = v6249;

    // 0x18117e3dd: mov rsi, r15
    rsi = v6115;

    // 0x18117e3ed: imul rsi, r13
    rsi = v6265;

    // 0x18117e3f4: imul rsi, r14
    rsi = v6287;

    // 0x18117e40b: mov r8, rax
    r8 = v6325;

    // 0x18117e412: or r9, r8
    r9 = v6301;

    // 0x18117e42f: or r9, rdi
    r9 = v6382;

    // 0x18117e432: mov r14, r9
    r14 = v6389;

    // 0x18117e43d: mov rdx, r11
    rdx = v6273;

    // 0x18117e44a: mov rdi, rsi
    rdi = v6400;

    // 0x18117e44d: xor rdi, r11
    rdi = v6404;

    // 0x18117e454: mov rcx, rdi
    rcx = v6415;

    // 0x18117e45b: mov r10, rdi
    r10 = v6415;

    // 0x18117e472: mov r8, rsi
    r8 = v6400;

    // 0x18117e475: xor r8, rdi
    r8 = v6451;

    // 0x18117e47c: mov rcx, r8
    rcx = v6462;

    // 0x18117e483: mov r9, r8
    r9 = v6462;

    // 0x18117e4a5: mov r8, rsi
    r8 = v6400;

    // 0x18117e4a8: xor r8, rdi
    r8 = v6513;

    // 0x18117e4af: mov rcx, r8
    rcx = v6524;

    // 0x18117e4b6: mov rbx, r8
    rbx = v6524;

    // 0x18117e4f1: mov r8, rsi
    r8 = v6400;

    // 0x18117e4f4: xor r8, rdi
    r8 = v6596;

    // 0x18117e4fb: mov rcx, r8
    rcx = v6607;

    // 0x18117e502: mov r10, r8
    r10 = v6607;

    // 0x18117e52a: mov r10, r14
    r10 = v6396;

    // 0x18117e530: mov r9, r15
    r9 = v6115;

    // 0x18117e533: mov rdx, r15
    rdx = v6115;

    // 0x18117e53f: mov r11, rsi
    r11 = v6400;

    // 0x18117e546: mov r14, rsi
    r14 = v6400;

    // 0x18117e5c8: mov r13, qword ptr [rbp - 0x18]
    r13 = v5981;

    // 0x18117e5cc: mov rsi, r13
    rsi = v6957;

    // 0x18117e5d2: mov r14, rcx
    r14 = v6955;

    // 0x18117e5e3: mov r8, rax
    r8 = v6398;

    // 0x18117e5e6: xor r8, rdi
    r8 = v6981;

    // 0x18117e5ed: mov rcx, r8
    rcx = v6992;

    // 0x18117e5f4: mov r11, r8
    r11 = v6992;

    // 0x18117e5fe: imul rsi, r9
    rsi = v6688;

    // 0x18117e616: mov r8, rax
    r8 = v6398;

    // 0x18117e619: xor r8, rdi
    r8 = v7044;

    // 0x18117e620: mov rcx, r8
    rcx = v7055;

    // 0x18117e627: mov r10, r8
    r10 = v7055;

    // 0x18117e645: mov r8, rax
    r8 = v6398;

    // 0x18117e648: xor r8, rdi
    r8 = v7102;

    // 0x18117e64f: mov rcx, r8
    rcx = v7113;

    // 0x18117e656: mov rbx, r8
    rbx = v7113;

    // 0x18117e691: mov r8, rax
    r8 = v6398;

    // 0x18117e694: xor r8, rdi
    r8 = v7185;

    // 0x18117e69b: mov rcx, r8
    rcx = v7196;

    // 0x18117e6a2: mov rbx, r8
    rbx = v7196;

    // 0x18117e6a9: shr rbx, cl
    rbx = v7211;

    // 0x18117e6c3: mov r12, qword ptr [rbp - 0x90]
    r12 = v2829;

    // 0x18117e6ca: imul rsi, r12
    rsi = v7025;

    // 0x18117e6d9: mov rcx, rsi
    rcx = v7260;

    // 0x18117e6df: sub rdx, rsi
    rdx = v6686;

    // 0x18117e6e2: mov r10, rsi
    r10 = v7260;

    // 0x18117e6f2: mov rsi, rax
    rsi = v6398;

    // 0x18117e6f9: mov r11, rsi
    r11 = v7304;

    // 0x18117e72a: mov rdi, rax
    rdi = v6398;

    // 0x18117e72d: mov r15, rax
    r15 = v6398;

    // 0x18117e76a: mov rax, r15
    rax = v7372;

    // 0x18117e794: mov rsi, qword ptr [rbp - 0x190]
    rsi = v6396;

    // 0x18117e79b: sub rsi, r10
    rsi = v7567;

    // 0x18117e7a5: add r9, rsi
    r9 = v7569;

    // 0x18117e7a8: mov rsi, rax
    rsi = v7577;

    // 0x18117e7b6: add rcx, rsi
    rcx = v7264;

    // 0x18117e7b9: sub r9, rsi
    r9 = v7583;

    // 0x18117e7bc: sub rdx, rsi
    rdx = v7272;

    // 0x18117e7bf: imul r9, r14
    r9 = v7616;

    // 0x18117e7c9: imul rdx, r13
    rdx = v7644;

    // 0x18117e7d0: mov rbx, rdx
    rbx = v7656;

    // 0x18117e7d3: or r13, rax
    r13 = v6957;

    // 0x18117e7e0: mov r8, qword ptr [rbp - 0x198]
    r8 = v3097;

    // 0x18117e7e7: mov rdi, r8
    rdi = v7675;

    // 0x18117e7ea: xor rdi, rsi
    rdi = v7673;

    // 0x18117e7f1: mov rcx, rdi
    rcx = v7686;

    // 0x18117e7f8: mov r9, rdi
    r9 = v7686;

    // 0x18117e802: imul r13, qword ptr [rbp - 0x10]
    r13 = v5772;

    // 0x18117e81c: mov rdx, r8
    rdx = v7675;

    // 0x18117e81f: mov r11, r8
    r11 = v7675;

    // 0x18117e822: xor rdx, rax
    rdx = v7738;

    // 0x18117e829: mov rcx, rdx
    rcx = v7751;

    // 0x18117e830: mov r10, rdx
    r10 = v7751;

    // 0x18117e837: shr r10, cl
    r10 = v7766;

    // 0x18117e844: mov rdi, r8
    rdi = v7675;

    // 0x18117e847: xor rdi, rsi
    rdi = v7780;

    // 0x18117e84e: mov rcx, rdi
    rcx = v7791;

    // 0x18117e855: mov r8, rdi
    r8 = v7791;

    // 0x18117e887: mov rdx, r11
    rdx = v7742;

    // 0x18117e88a: xor rdx, rax
    rdx = v7858;

    // 0x18117e891: mov rcx, rdx
    rcx = v7869;

    // 0x18117e898: mov rdi, rdx
    rdi = v7869;

    // 0x18117e8b9: imul rbx, r12
    rbx = v7664;

    // 0x18117e8c4: imul r13, r12
    r13 = v7719;

    // 0x18117e8cc: mov rbx, r12
    rbx = v7252;

    // 0x18117e8f8: mov rdi, r11
    rdi = v7742;

    // 0x18117e8fb: xor rdi, rsi
    rdi = v8001;

    // 0x18117e902: mov rcx, rdi
    rcx = v8012;

    // 0x18117e909: mov r8, rdi
    r8 = v8012;

    // 0x18117e930: mov r10, rsi
    r10 = v8076;

    // 0x18117e93d: mov r8, qword ptr [rbp - 0x120]
    r8 = v3136;

    // 0x18117e944: mov rdi, r8
    rdi = v8082;

    // 0x18117e947: xor rdi, rsi
    rdi = v8080;

    // 0x18117e94e: mov rcx, rdi
    rcx = v8093;

    // 0x18117e955: mov r9, rdi
    r9 = v8093;

    // 0x18117e977: mov rdi, r8
    rdi = v8082;

    // 0x18117e97a: xor rdi, rsi
    rdi = v8151;

    // 0x18117e981: mov rcx, rdi
    rcx = v8162;

    // 0x18117e988: mov rdx, rdi
    rdx = v8162;

    // 0x18117e9a6: mov r14, r8
    r14 = v8082;

    // 0x18117e9a9: xor r8, rdi
    r8 = v8209;

    // 0x18117e9b0: mov rcx, r8
    rcx = v8220;

    // 0x18117e9b7: mov r11, r8
    r11 = v8220;

    // 0x18117e9e9: mov r15, qword ptr [rbp - 0x88]
    r15 = v2794;

    // 0x18117ea03: sub rdi, rax
    rdi = v8313;

    // 0x18117ea06: imul rdi, rcx
    rdi = v8315;

    // 0x18117ea39: mov r8, r14
    r8 = v8211;

    // 0x18117ea3c: xor r8, rdx
    r8 = v8372;

    // 0x18117ea43: mov rcx, r8
    rcx = v8383;

    // 0x18117ea4a: mov r11, r8
    r11 = v8383;

    // 0x18117ea88: mov r9, qword ptr [rbp - 0x28]
    r9 = v3867;

    // 0x18117ea8c: xor r9, rdx
    r9 = v8473;

    // 0x18117ea93: mov rcx, r9
    rcx = v8484;

    // 0x18117ea9a: mov r8, r9
    r8 = v8484;

    // 0x18117eab6: add rdi, rax
    rdi = v8323;

    // 0x18117eacf: imul r10, rsi
    r10 = v8578;

    // 0x18117eae1: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4387;

    // 0x18117eaeb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4381;

    // 0x18117eb17: mov r9, qword ptr [rbp - 0x30]
    r9 = v4475;

    // 0x18117eb23: mov r11, r9
    r11 = v8683;

    // 0x18117eb26: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4519;

    // 0x18117eb38: or r13, r14
    r13 = v8709;

    // 0x18117eb8a: mov r11, r13
    r11 = v8716;

    // 0x18117eb90: or r11, rcx
    r11 = v8822;

    // 0x18117eb9d: mov rdx, r11
    rdx = v8840;

    // 0x18117eba0: xor rdx, rsi
    rdx = v8847;

    // 0x18117eba7: mov rcx, rdx
    rcx = v8858;

    // 0x18117ebae: mov r15, rdx
    r15 = v8858;

    // 0x18117ebc5: mov r14, r11
    r14 = v8840;

    // 0x18117ebc8: xor r14, rdx
    r14 = v8894;

    // 0x18117ebcf: mov rcx, r14
    rcx = v8905;

    // 0x18117ebd6: mov r9, r14
    r9 = v8905;

    // 0x18117ec04: mov rdx, r11
    rdx = v8840;

    // 0x18117ec07: xor rdx, rax
    rdx = v8973;

    // 0x18117ec0e: mov rcx, rdx
    rcx = v8984;

    // 0x18117ec15: mov rsi, rdx
    rsi = v8984;

    // 0x18117ec62: mov rdx, r11
    rdx = v8840;

    // 0x18117ec65: xor rdx, rax
    rdx = v9072;

    // 0x18117ec6c: mov rcx, rdx
    rcx = v9094;

    // 0x18117ec73: mov r13, rdx
    r13 = v9094;

    // 0x18117ecad: xor r11, rdx
    r11 = v9171;

    // 0x18117ecb4: mov rcx, r11
    rcx = v9180;

    // 0x18117ecbb: mov r13, r11
    r13 = v9180;

    // 0x18117eced: mov rsi, rcx
    rsi = v9250;

    // 0x18117ecf4: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5410;

    // 0x18117ed06: mov r11, rax
    r11 = v9290;

    // 0x18117ed0f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7577;

    // 0x18117ed23: imul r14, rsi
    r14 = v9034;

    // 0x18117ed3c: imul r12, rdx
    r12 = v9355;

    // 0x18117ed5d: sub r8, rsi
    r8 = v9392;

    // 0x18117ed71: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3461;

    // 0x18117ed75: xor rdx, r11
    rdx = v9428;

    // 0x18117ed7c: mov rcx, rdx
    rcx = v9439;

    // 0x18117ed83: mov rax, rdx
    rax = v9439;

    // 0x18117ed8d: sub r8, rbx
    r8 = v9408;

    // 0x18117edb1: sub rax, rsi
    rax = v9530;

    // 0x18117edb4: sub rax, rbx
    rax = v9538;

    // 0x18117edb7: sub rax, r8
    rax = v9546;

    // 0x18117edd7: add rdi, rsi
    rdi = v9596;

    // 0x18117edda: add rdi, rbx
    rdi = v9604;

    // 0x18117eddd: add rdi, r8
    rdi = v9612;

    // 0x18117eded: mov rax, qword ptr [rbp - 0xc8]
    rax = v3829;

    // 0x18117edfa: imul rcx, rax
    rcx = v9564;

    // 0x18117edfe: mov r10, rax
    r10 = v9640;

    // 0x18117ee1c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2794;

    // 0x18117ee26: mov rax, qword ptr [rbp - 0x100]
    rax = v2944;

    // 0x18117ee2d: sub rax, rcx
    rax = t2;

    // 0x18117ee3a: add rdx, rax
    rdx = t3;

    // 0x18117ee3f: mov r12, rsi
    r12 = v9685;

    // 0x18117ee57: mov r8, qword ptr [rbp - 0x108]
    r8 = v8359;

    // 0x18117ee68: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4269;

    // 0x18117ee82: or r8, rsi
    r8 = v9771;

    // 0x18117ee98: mov r8, qword ptr [rbp - 0x178]
    r8 = v5603;

    // 0x18117eea5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7577;

    // 0x18117eeb4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6955;

    // 0x18117eef5: imul rsi, rdx
    rsi = v9706;

    // 0x18117ef06: add rax, rsi
    rax = t4;

    // 0x18117ef10: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3032;

    // 0x18117ef17: mov r14, qword ptr [rbp - 0x48]
    r14 = v2993;

    // 0x18117ef1b: sub r14, rax
    r14 = t5;

    // 0x18117ef1e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8122;

    // 0x18117ef26: lea r8, [rdx + rax]
    r8 = v9987;

    // 0x18117ef34: sub rsi, r8
    rsi = t6;

    // 0x18117ef37: imul rsi, qword ptr [rbp - 0x20]
    rsi = v10009;

    // 0x18117ef3c: mov rax, qword ptr [rbp - 0x130]
    rax = v4387;

    // 0x18117ef53: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4519;

    // 0x18117ef63: or r9, rcx
    r9 = v10027;

    // 0x18117ef6e: mov rax, qword ptr [rbp - 0x40]
    rax = v4646;

    // 0x18117ef88: sub r9, r8
    r9 = t7;

    // 0x18117ef95: mov r15, qword ptr [rbp - 0x60]
    r15 = v8840;

    // 0x18117ef99: mov rbx, r15
    rbx = v10121;

    // 0x18117ef9c: xor rbx, rax
    rbx = v10119;

    // 0x18117efa3: mov rcx, rbx
    rcx = v10132;

    // 0x18117efaa: mov r10, rbx
    r10 = v10132;

    // 0x18117efb4: add r9, rdi
    r9 = v10111;

    // 0x18117efc1: xor r15, rdi
    r15 = v10169;

    // 0x18117efc8: mov rcx, r15
    rcx = v10178;

    // 0x18117efcf: mov r11, r15
    r11 = v10178;

    // 0x18117f009: sub r9, rsi
    r9 = t8;

    // 0x18117f00c: imul r9, qword ptr [rbp - 0x10]
    r9 = v10262;

    // 0x18117f011: lea rax, [rsi + r8]
    rax = t9;

    // 0x18117f015: add rax, r9
    rax = t10;

    // 0x18117f018: sub rdi, rax
    rdi = t11;

    // 0x18117f01b: mov r11, rax
    r11 = v10276;

    // 0x18117f028: add rcx, rdi
    rcx = t12;

    // 0x18117f02b: add rdx, rsi
    rdx = v10017;

    // 0x18117f02e: sub r14, rdx
    r14 = t13;

    // 0x18117f04b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3084;

    // 0x18117f052: xor rdx, r10
    rdx = t14;

    // 0x18117f055: sub rdx, r8
    rdx = t15;

    // 0x18117f058: sub rdx, rsi
    rdx = t16;

    // 0x18117f05b: sub r14, r9
    r14 = t17;

    // 0x18117f05e: sub rdx, r9
    rdx = t18;

    // 0x18117f061: imul rcx, qword ptr [rbp - 0x30]
    rcx = v10296;

    // 0x18117f066: sub r14, rcx
    r14 = t19;

    // 0x18117f069: add r11, rcx
    r11 = t20;

    // 0x18117f06c: sub rdx, rcx
    rdx = t21;

    // 0x18117f06f: mov rax, qword ptr [rbp - 0x38]
    rax = v9274;

    // 0x18117f073: imul rax, r14
    rax = v10384;

    // 0x18117f077: add r11, rax
    r11 = t22;

    // 0x18117f07a: mov rbx, r11
    rbx = v10414;

    // 0x18117f081: sub rdx, rax
    rdx = t23;

    // 0x18117f084: mov rcx, rdx
    rcx = v10435;

    // 0x18117f08c: add rax, rcx
    rax = v10410;

    // 0x18117f08f: mov r15, rcx
    r15 = v10445;

    // 0x18117f096: sub r14, rax
    r14 = t24;

    // 0x18117f0a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v3461;

    // 0x18117f0a7: mov rdi, r9
    rdi = v10480;

    // 0x18117f0aa: xor rdi, rax
    rdi = v10478;

    // 0x18117f0b1: mov rcx, rdi
    rcx = v10491;

    // 0x18117f0b8: mov r8, rdi
    r8 = v10491;

    // 0x18117f0d3: mov rdi, r9
    rdi = v10480;

    // 0x18117f0d6: xor rdi, rax
    rdi = v10531;

    // 0x18117f0dd: mov rcx, rdi
    rcx = v10542;

    // 0x18117f0e4: mov rsi, rdi
    rsi = v10542;

    // 0x18117f11c: mov rcx, r10
    rcx = v10339;

    // 0x18117f11f: and eax, ecx
    rax = t25;

    // 0x18117f121: add eax, eax
    rax = t26;

    // 0x18117f123: lea esi, [r12 + r10]
    rsi = t27;

    // 0x18117f127: mov r11d, esi
    r11 = t27;

    // 0x18117f12a: sub esi, eax
    rsi = t28;

    // 0x18117f12c: mov rdi, r10
    rdi = v10339;

    // 0x18117f12f: shr rdi, 0x1e
    rdi = t29;

    // 0x18117f133: mov rax, r12
    rax = v10611;

    // 0x18117f13a: and edi, eax
    rdi = t30;

    // 0x18117f13c: mov rax, r14
    rax = v10470;

    // 0x18117f13f: imul rax, qword ptr [rbp - 0x58]
    rax = v10680;

    // 0x18117f148: lea r13, [r15 + rax]
    r13 = v10682;

    // 0x18117f14c: sub rdx, r13
    rdx = t31;

    // 0x18117f14f: add r13, rbx
    r13 = t32;

    // 0x18117f157: add r13, rdx
    r13 = v10707;

    // 0x18117f15a: mov eax, ecx
    rax = t33;

    // 0x18117f161: and eax, ebx
    rax = t34;

    // 0x18117f163: and r11d, ebx
    r11 = t35;

    // 0x18117f166: and esi, ebx
    rsi = t36;

    // 0x18117f168: shr r10, 0x1f
    r10 = t37;

    // 0x18117f16c: mov r9, r12
    r9 = v10611;

    // 0x18117f173: lea r14d, [r9 + r10]
    r14 = t38;

    // 0x18117f177: and r10d, ebx
    r10 = t39;

    // 0x18117f17f: seta bl
    rbx = t40;

    // 0x18117f188: seta r8b
    r8 = t41;

    // 0x18117f18c: add r14d, ebx
    r14 = t42;

    // 0x18117f18f: mov r11d, r14d
    r11 = t42;

    // 0x18117f192: sub r14d, edi
    r14 = t43;

    // 0x18117f195: sub r14d, r8d
    r14 = t44;

    // 0x18117f198: mov r15d, r14d
    r15 = t44;

    // 0x18117f19b: shl r14, 0x1f
    r14 = t45;

    // 0x18117f19f: or rsi, r14
    rsi = t46;

    // 0x18117f1a2: mov r14, rcx
    r14 = v10621;

    // 0x18117f1a5: shr r14, 0x3d
    r14 = t47;

    // 0x18117f1b0: mov rax, r12
    rax = v10611;

    // 0x18117f1b7: and r14d, eax
    r14 = t48;

    // 0x18117f1bf: and r11d, eax
    r11 = t49;

    // 0x18117f1c2: and r15d, eax
    r15 = t50;

    // 0x18117f1c5: mov rax, rcx
    rax = v10621;

    // 0x18117f1c8: shr rax, 0x3e
    rax = t51;

    // 0x18117f1d3: seta r10b
    r10 = t52;

    // 0x18117f1d7: add r9d, ebx
    r9 = t53;

    // 0x18117f1e1: sete r9b
    r9 = t54;

    // 0x18117f1e5: and bl, r9b
    rbx = t55;

    // 0x18117f1e8: or bl, r10b
    rbx = t56;

    // 0x18117f1ee: seta r9b
    r9 = t57;

    // 0x18117f1f2: add edi, r8d
    rdi = t58;

    // 0x18117f1f5: neg edi
    rdi = t59;

    // 0x18117f1fd: sete dil
    rdi = t60;

    // 0x18117f201: and r8b, dil
    r8 = t61;

    // 0x18117f204: or r8b, r9b
    r8 = t62;

    // 0x18117f207: add r8b, r14b
    r8 = t63;

    // 0x18117f20a: add r12b, al
    r12 = t64;

    // 0x18117f20d: add r12b, bl
    r12 = t65;

    // 0x18117f210: sub r12b, r8b
    r12 = t66;

    // 0x18117f213: movzx eax, r12b
    rax = t67;

    // 0x18117f217: shl rax, 0x3e
    rax = t68;

    // 0x18117f225: and rsi, r14
    rsi = t69;

    // 0x18117f228: or rsi, rax
    rsi = t70;

    // 0x18117f232: sub rsi, qword ptr [rbp - 0x60]
    rsi = t71;

    // 0x18117f236: sub rsi, qword ptr [rbp - 0x40]
    rsi = v11096;

    // 0x18117f23a: sub rsi, qword ptr [rbp - 0x48]
    rsi = t72;

    // 0x18117f23e: sub rsi, rdx
    rsi = v11112;

    // 0x18117f241: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v11120;

    // 0x18117f249: add rsi, r13
    rsi = t73;

    // 0x18117f25a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x18117f271: mov rsi, rcx
    rsi = v11164;

    // 0x18117f2a4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3006;

    // 0x18117f2ab: sub rdi, r10
    rdi = t74;

    // 0x18117f2b8: lea rax, [rdi + r8]
    rax = t75;

    // 0x18117f2c1: add r10, rax
    r10 = v11198;

    // 0x18117f2cb: mov r9, r10
    r9 = v11224;

    // 0x18117f2de: imul rdx, qword ptr [rbp - 0x20]
    rdx = v11255;

    // 0x18117f2e3: xor rsi, qword ptr [rbp - 0xd0]
    rsi = t76;

    // 0x18117f2ee: sub rsi, r10
    rsi = t77;

    // 0x18117f2f1: sub rsi, rdx
    rsi = t78;

    // 0x18117f2f4: add rsi, r8
    rsi = t79;

    // 0x18117f2f7: mov r10, r8
    r10 = v11216;

    // 0x18117f2fa: imul rsi, qword ptr [rbp - 0x10]
    rsi = v11301;

    // 0x18117f2ff: lea r8, [rdx + rsi]
    r8 = t80;

    // 0x18117f30a: sub r9, r8
    r9 = t81;

    // 0x18117f317: add r8, r9
    r8 = t82;

    // 0x18117f31a: add r8, rcx
    r8 = t83;

    // 0x18117f31d: add rdx, rax
    rdx = v11263;

    // 0x18117f320: mov rax, rdi
    rax = v11208;

    // 0x18117f323: sub rax, rdx
    rax = t84;

    // 0x18117f326: sub rax, rsi
    rax = t85;

    // 0x18117f329: imul r8, qword ptr [rbp - 0x30]
    r8 = v11346;

    // 0x18117f335: sub rax, r8
    rax = t86;

    // 0x18117f33f: add rax, r10
    rax = t87;

    // 0x18117f342: imul rax, qword ptr [rbp - 0x38]
    rax = v11414;

    // 0x18117f34e: sub r9, r8
    r9 = t88;

    // 0x18117f355: mov rax, qword ptr [rbp - 0x168]
    rax = v6398;

    // 0x18117f388: mov r8, qword ptr [rbp - 0x118]
    r8 = v7385;

    // 0x18117f396: mov rax, r8
    rax = v11518;

    // 0x18117f3a1: mov r15, qword ptr [rbp - 0x110]
    r15 = v7304;

    // 0x18117f3c6: mov r12, r9
    r12 = v11581;

    // 0x18117f3db: mov r10, rax
    r10 = v11528;

    // 0x18117f418: mov rsi, r15
    rsi = v11547;

    // 0x18117f42e: mov r12, r13
    r12 = v11594;

    // 0x18117f431: or r12, r10
    r12 = v11764;

    // 0x18117f43e: mov r13, r10
    r13 = v11783;

    // 0x18117f448: or r12, r13
    r12 = v11794;

    // 0x18117f459: mov r14, r12
    r14 = v11801;

    // 0x18117f463: mov rcx, r14
    rcx = v11833;

    // 0x18117f46a: mov rax, r14
    rax = v11833;

    // 0x18117f487: mov r14, r12
    r14 = v11801;

    // 0x18117f491: mov rcx, r14
    rcx = v11892;

    // 0x18117f498: mov r13, r14
    r13 = v11892;

    // 0x18117f4c3: mov r15, r12
    r15 = v11801;

    // 0x18117f4d1: mov rcx, r15
    rcx = v11970;

    // 0x18117f4d8: mov r13, r15
    r13 = v11970;

    // 0x18117f4fd: mov rcx, r12
    rcx = v12026;

    // 0x18117f504: mov r15, r12
    r15 = v12026;

    // 0x18117f53a: mov r14, qword ptr [rbp - 0x180]
    r14 = v7489;

    // 0x18117f552: mov rax, qword ptr [rbp - 0xf0]
    rax = v7925;

    // 0x18117f59e: mov r11, qword ptr [rbp - 0x118]
    r11 = v11660;

    // 0x18117f5c6: or rdx, rax
    rdx = v12264;

    // 0x18117f5ec: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7940;

    // 0x18117f601: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11437;

    // 0x18117f605: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v11422;

    // 0x18117f60c: sub rdi, r11
    rdi = t89;

    // 0x18117f60f: add rdi, rdx
    rdi = t90;

    // 0x18117f619: add rdi, rax
    rdi = v12420;

    // 0x18117f626: lea rax, [rdi + rdx]
    rax = t91;

    // 0x18117f62f: sub rdx, rax
    rdx = v12445;

    // 0x18117f636: mov rcx, qword ptr [rbp - 0x128]
    rcx = v11395;

    // 0x18117f63d: add rcx, rdx
    rcx = t92;

    // 0x18117f640: sub rcx, r11
    rcx = t93;

    // 0x18117f643: imul rcx, qword ptr [rbp - 0x58]
    rcx = v12482;

    // 0x18117f648: mov rsi, rdx
    rsi = v12453;

    // 0x18117f64b: sub rsi, rcx
    rsi = t94;

    // 0x18117f64e: add rsi, rdi
    rsi = t95;

    // 0x18117f66f: mov r13, qword ptr [rbp - 0x50]
    r13 = v9323;

    // 0x18117f677: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2792;

    // 0x18117f690: mov r15, r12
    r15 = v12537;

    // 0x18117f6a2: mov r10, rdx
    r10 = v12523;

    // 0x18117f6c2: mov r14, r12
    r14 = v12537;

    // 0x18117f6d3: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x18117f6da: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v9664;

    // 0x18117f6e5: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9968;

    // 0x18117f6f1: mov r8, qword ptr [rbp - 0x60]
    r8 = v11132;

    // 0x18117f704: sete r8b
    r8 = t96;

    // 0x18117f71e: add r9, qword ptr [rbp - 0x70]
    r9 = t97;

    // 0x18117f72a: add r9, rdx
    r9 = v12757;

    // 0x18117f72d: add r9, qword ptr [rbp - 0x18]
    r9 = t98;

    // 0x18117f731: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v11224;

    // 0x18117f738: add rdi, qword ptr [rbp - 0xe0]
    rdi = t99;

    // 0x18117f73f: add rdi, qword ptr [rbp - 0xd8]
    rdi = t100;

    // 0x18117f746: sub r9, r11
    r9 = t101;

    // 0x18117f749: add rdi, r11
    rdi = t102;

    // 0x18117f74c: add rdi, rax
    rdi = v12816;

    // 0x18117f74f: sub r9, rcx
    r9 = t103;

    // 0x18117f752: add rdi, rcx
    rdi = t104;

    // 0x18117f755: sub r9, rsi
    r9 = v12832;

    // 0x18117f758: add rdi, rsi
    rdi = v12840;

    // 0x18117f765: add rax, rdi
    rax = t105;

    // 0x18117f768: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v9640;

    // 0x18117f76f: imul r9, rdi
    r9 = v12848;

    // 0x18117f773: add rax, r9
    rax = t106;

    // 0x18117f77e: mov r8, qword ptr [rbp - 0x218]
    r8 = v3019;

    // 0x18117f785: mov rax, qword ptr [rbp - 0x170]
    rax = v4381;

    // 0x18117f78c: sub rax, r8
    rax = t107;

    // 0x18117f78f: mov r14, qword ptr [rbp - 0x30]
    r14 = v9250;

    // 0x18117f793: mov rdx, r14
    rdx = v12911;

    // 0x18117f79a: imul rdx, rax
    rdx = v12903;

    // 0x18117f79e: mov r10, qword ptr [rbp - 0x168]
    r10 = v6398;

    // 0x18117f7a5: sub r10, r8
    r10 = t107;

    // 0x18117f7a8: sub r10, rdx
    r10 = t108;

    // 0x18117f7ab: mov r15, qword ptr [rbp - 0x58]
    r15 = v9290;

    // 0x18117f7af: mov rax, r15
    rax = v12944;

    // 0x18117f7b2: mov r11, qword ptr [rbp - 0x38]
    r11 = v9274;

    // 0x18117f7b9: mov rbx, rax
    rbx = v12950;

    // 0x18117f7c0: or r13, qword ptr [rbp - 0x28]
    r13 = v9374;

    // 0x18117f7c4: mov rax, rdi
    rax = v12874;

    // 0x18117f7c7: or rdi, r14
    rdi = v12874;

    // 0x18117f7d0: or rdi, r13
    rdi = v12993;

    // 0x18117f7d3: or r13, rbx
    r13 = v12957;

    // 0x18117f7d6: imul r13, r10
    r13 = v12936;

    // 0x18117f7da: add r13, rdx
    r13 = t109;

    // 0x18117f7dd: add r8, r13
    r8 = t110;

    // 0x18117f7e0: neg r13
    r13 = t111;

    // 0x18117f7e3: imul r13, rax
    r13 = v13034;

    // 0x18117f7e7: add r13, r8
    r13 = t112;

    // 0x18117f7fc: mov r13, qword ptr [rbp - 0x88]
    r13 = v2794;

    // 0x18117f813: xor rsi, qword ptr [rbp - 0xd0]
    rsi = t113;

    // 0x18117f81a: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3032;

    // 0x18117f821: sub r9, rsi
    r9 = t114;

    // 0x18117f824: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9789;

    // 0x18117f82b: or rcx, r14
    rcx = v12911;

    // 0x18117f82e: imul rcx, r9
    rcx = v13095;

    // 0x18117f832: add rsi, rcx
    rsi = t115;

    // 0x18117f835: mov rbx, rcx
    rbx = v13112;

    // 0x18117f842: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v7260;

    // 0x18117f849: mov r8, r10
    r8 = v13128;

    // 0x18117f850: sub r8, rsi
    r8 = t116;

    // 0x18117f853: imul r8, r11
    r8 = v13136;

    // 0x18117f857: sub r10, rsi
    r10 = t116;

    // 0x18117f85a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6396;

    // 0x18117f865: sub rdx, rsi
    rdx = t117;

    // 0x18117f868: sub rcx, rsi
    rcx = t118;

    // 0x18117f86b: add rsi, r8
    rsi = t119;

    // 0x18117f86e: sub r10, r8
    r10 = t120;

    // 0x18117f871: sub rdx, r8
    rdx = t121;

    // 0x18117f874: sub rcx, r8
    rcx = t122;

    // 0x18117f877: add r8, rbx
    r8 = t123;

    // 0x18117f87a: sub r9, r8
    r9 = t124;

    // 0x18117f882: add rsi, r10
    rsi = v13178;

    // 0x18117f885: sub rdx, r10
    rdx = v13194;

    // 0x18117f888: sub rcx, r10
    rcx = v13202;

    // 0x18117f88b: mov r8, r9
    r8 = v13218;

    // 0x18117f88e: sub r8, r10
    r8 = v13254;

    // 0x18117f891: imul rdx, r15
    rdx = v13238;

    // 0x18117f895: add rsi, rdx
    rsi = t125;

    // 0x18117f898: sub rcx, rdx
    rcx = t126;

    // 0x18117f89b: sub r8, rdx
    r8 = t127;

    // 0x18117f8a3: add rsi, rcx
    rsi = v13268;

    // 0x18117f8a6: sub r8, rcx
    r8 = v13284;

    // 0x18117f8a9: imul r8, rax
    r8 = v13304;

    // 0x18117f8ad: add r8, rsi
    r8 = t128;

    // 0x18117f8b8: mov r8, qword ptr [rbp - 0x120]
    r8 = v3136;

    // 0x18117f8bf: mov rsi, qword ptr [rbp - 0x220]
    rsi = v3058;

    // 0x18117f8c6: sub r8, rsi
    r8 = t129;

    // 0x18117f8c9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8295;

    // 0x18117f8cd: mov rdx, rcx
    rdx = v13347;

    // 0x18117f8d0: imul rdx, r8
    rdx = v13339;

    // 0x18117f8d4: mov r9, qword ptr [rbp - 0x40]
    r9 = v11267;

    // 0x18117f8d8: sub r9, rsi
    r9 = t130;

    // 0x18117f8db: add rsi, rdx
    rsi = t131;

    // 0x18117f8de: sub r9, rdx
    r9 = t132;

    // 0x18117f8e1: sub r8, rdx
    r8 = t133;

    // 0x18117f8e4: mov r11, qword ptr [rbp - 0x10]
    r11 = v8550;

    // 0x18117f8e8: imul r9, r11
    r9 = v13373;

    // 0x18117f8ec: add rsi, r9
    rsi = t134;

    // 0x18117f8ef: sub r8, r9
    r8 = t135;

    // 0x18117f8f2: imul rdi, r8
    rdi = v13403;

    // 0x18117f8f6: add rdi, rsi
    rdi = t136;

    // 0x18117f901: mov rsi, rcx
    rsi = v13347;

    // 0x18117f904: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3071;

    // 0x18117f90b: imul rsi, rdi
    rsi = v13436;

    // 0x18117f92e: mov r8, rdx
    r8 = v13444;

    // 0x18117f937: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4387;

    // 0x18117f942: lea r10, [r8 + rcx]
    r10 = v13464;

    // 0x18117f946: imul r10, r11
    r10 = v13485;

    // 0x18117f94d: add r9, r8
    r9 = v13491;

    // 0x18117f961: add r11, r8
    r11 = v13513;

    // 0x18117f964: sub r11, r9
    r11 = v13520;

    // 0x18117f981: mov r14, qword ptr [rbp - 0x48]
    r14 = v11801;

    // 0x18117f995: mov r15, qword ptr [rbp - 0xf0]
    r15 = v12170;

    // 0x18117f99c: imul r15, rbx
    r15 = v13567;

    // 0x18117f9c8: add r8, r14
    r8 = v13555;

    // 0x18117f9cb: sub r8, r9
    r8 = v13620;

    // 0x18117f9d1: add r8, rbx
    r8 = v13636;

    // 0x18117f9d7: add rsi, r9
    rsi = v13507;

    // 0x18117f9da: mov r14, qword ptr [rbp - 0x38]
    r14 = v9274;

    // 0x18117f9de: mov rcx, r14
    rcx = v13668;

    // 0x18117f9e1: imul rcx, rdi
    rcx = v13538;

    // 0x18117f9e5: add rsi, rcx
    rsi = v13672;

    // 0x18117f9eb: mov r11, r8
    r11 = v13684;

    // 0x18117f9ee: mov r15, qword ptr [rbp - 0x28]
    r15 = v9374;

    // 0x18117f9f9: sub rdi, r11
    rdi = v13700;

    // 0x18117f9fc: mov r12, qword ptr [rbp - 0x58]
    r12 = v9290;

    // 0x18117fa08: add rsi, rbx
    rsi = v13676;

    // 0x18117fa0b: sub r8, rbx
    r8 = v13684;

    // 0x18117fa11: sub rdx, r9
    rdx = v13740;

    // 0x18117fa17: sub rdx, r11
    rdx = v13756;

    // 0x18117fa1a: sub rdx, rdi
    rdx = v13764;

    // 0x18117fa1d: mov r13, qword ptr [rbp - 0x50]
    r13 = v9323;

    // 0x18117fa25: add rsi, r8
    rsi = v13724;

    // 0x18117fa28: sub rdx, r8
    rdx = v13772;

    // 0x18117fa2b: mov rcx, rax
    rcx = v12977;

    // 0x18117fa2e: imul rdx, rax
    rdx = v13794;

    // 0x18117fa35: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2673;

    // 0x18117fa43: mov rax, qword ptr [rbp - 0xd0]
    rax = v3084;

    // 0x18117fa4a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11078;

    // 0x18117fa51: sub rdx, rax
    rdx = t137;

    // 0x18117fa54: imul rdx, rcx
    rdx = v13833;

    // 0x18117fa58: mov rbx, rcx
    rbx = v13802;

    // 0x18117fa5b: add rdx, rax
    rdx = t138;

    // 0x18117fa8b: mov r9, qword ptr [rbp - 0x198]
    r9 = v3097;

    // 0x18117fa92: sub rdi, r9
    rdi = v13881;

    // 0x18117fa95: imul rdi, qword ptr [rbp - 0x20]
    rdi = v13885;

    // 0x18117fa9a: add r9, rdi
    r9 = v13893;

    // 0x18117fa9d: mov r10, qword ptr [rbp - 0x210]
    r10 = v4790;

    // 0x18117faa7: imul r10, qword ptr [rbp - 0x10]
    r10 = v13907;

    // 0x18117fab0: sub rsi, rcx
    rsi = v13877;

    // 0x18117fac0: imul rdx, qword ptr [rbp - 0x30]
    rdx = v13931;

    // 0x18117fac8: add r9, r10
    r9 = v13897;

    // 0x18117facb: add r10, rdi
    r10 = v13893;

    // 0x18117face: mov rsi, r10
    rsi = v13959;

    // 0x18117fad4: imul rsi, r14
    rsi = v13969;

    // 0x18117fadb: mov rax, qword ptr [rbp - 0x48]
    rax = v11801;

    // 0x18117fadf: sub rax, rcx
    rax = v13989;

    // 0x18117fae8: mov rdi, rax
    rdi = v14007;

    // 0x18117faeb: mov r11, rax
    r11 = v14007;

    // 0x18117faf5: add r10, rdi
    r10 = v14019;

    // 0x18117faff: mov r15, r12
    r15 = v13716;

    // 0x18117fb06: add r9, r8
    r9 = v14053;

    // 0x18117fb09: sub r11, r8
    r11 = v14017;

    // 0x18117fb0c: mov rax, qword ptr [rbp - 0xc0]
    rax = v10611;

    // 0x18117fb13: sub rax, rcx
    rax = v14071;

    // 0x18117fb1c: sub rax, rdi
    rax = v14089;

    // 0x18117fb1f: sub rax, r10
    rax = v14097;

    // 0x18117fb26: add r9, r11
    r9 = v14113;

    // 0x18117fb29: sub rax, r11
    rax = v14105;

    // 0x18117fb2c: imul rax, rbx
    rax = v14125;

    // 0x18117fb30: mov r14, rbx
    r14 = v13845;

    // 0x18117fb33: add rax, r9
    rax = v14133;

    // 0x18117fb36: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x18117fb45: mov rsi, qword ptr [rbp - 0x228]
    rsi = v3123;

    // 0x18117fb5d: mov rdi, qword ptr [rbp - 0x230]
    rdi = v3110;

    // 0x18117fb8b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2829;

    // 0x18117fbf0: add rcx, qword ptr [rbp - 0x200]
    rcx = v5869;

    // 0x18117fc18: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v2980;

    // 0x18117fc22: mov r10, qword ptr [rbp - 0x20]
    r10 = v8295;

    // 0x18117fc26: imul rcx, r10
    rcx = v14389;

    // 0x18117fc55: mov r9, qword ptr [rbp - 0x30]
    r9 = v9250;

    // 0x18117fc5d: sub rsi, rdi
    rsi = v14421;

    // 0x18117fc6d: imul r8, qword ptr [rbp - 0x18]
    r8 = v14463;

    // 0x18117fc72: add rdi, rcx
    rdi = v14399;

    // 0x18117fca6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8122;

    // 0x18117fcc6: lea rdx, [rsi + rcx]
    rdx = v14545;

    // 0x18117fcca: imul rdx, r10
    rdx = v14547;

    // 0x18117fcde: imul rdi, qword ptr [rbp - 0x10]
    rdi = v14563;

    // 0x18117fce9: imul rcx, r9
    rcx = v14583;

    // 0x18117fcfe: imul r10, qword ptr [rbp - 0x38]
    r10 = v14605;

    // 0x18117fd19: sub rsi, r11
    rsi = v14611;

    // 0x18117fd23: sub rsi, r8
    rsi = v14627;

    // 0x18117fd2d: sub rsi, r9
    rsi = v14647;

    // 0x18117fd3d: imul rbx, r14
    rbx = v14677;

    // 0x18117fd41: add rax, qword ptr [rbp - 0x1a8]
    rax = v2792;

    // 0x18117fd54: add rax, r11
    rax = v14721;

    // 0x18117fd57: add rax, r8
    rax = v14729;

    // 0x18117fd5a: add rax, r9
    rax = v14737;

    // 0x18117fd7b: pop rbp
    rbp = v2057;

    // 0x1803d859a: mov rsp, r12
    rsp = v14147;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12689;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12702;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12880;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13046;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13316;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13415;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13808;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13847;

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
    rax = v14139;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v14819;

    // 0x180198970: mov r8, rcx
    r8 = v14819;

    // 0x180198973: imul r8, rax
    r8 = t139;

    // 0x180198977: mov r14, r8
    r14 = v14957;

    // 0x18019897a: shr r14, 0x20
    r14 = t140;

    // 0x18019897e: mov rcx, r8
    rcx = v14957;

    // 0x180198981: shr rcx, 0x3c
    rcx = t141;

    // 0x180198985: shr r14, cl
    r14 = t142;

    // 0x180198988: mov rsi, rdx
    rsi = v14821;

    // 0x18019898b: xor r14, r8
    r14 = t143;

    // 0x18019898e: imul r14, rax
    r14 = t144;

    // 0x180198992: xor r14, rdi
    r14 = t145;

    // 0x18019899f: imul rax, r14
    rax = t146;

    // 0x1801989aa: neg rax
    rax = t147;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t148;

    // 0x1801989c6: neg rax
    rax = t149;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t150;

    // 0x1801989e2: neg rax
    rax = t151;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t152;

    // 0x180198a01: xor r8, rdi
    r8 = t153;

    // 0x180198a04: xor r8, rax
    r8 = t154;

    // 0x180198a11: imul rax, r14
    rax = t155;

    // 0x180198a1c: sub r9, rax
    r9 = t156;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee7f = t164;
    *(uint8_t*)0x7fff001fee7e = t165;
    *(uint8_t*)0x7fff001fee7d = t166;
    *(uint8_t*)0x7fff001fee7c = t167;
    *(uint8_t*)0x7fff001fee7b = t168;
    *(uint8_t*)0x7fff001fee7a = t169;
    *(uint8_t*)0x7fff001fee79 = t170;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001feebf = t178;
    *(uint8_t*)0x7fff001feebe = t179;
    *(uint8_t*)0x7fff001feebd = t180;
    *(uint8_t*)0x7fff001feebc = t181;
    *(uint8_t*)0x7fff001feebb = t182;
    *(uint8_t*)0x7fff001feeba = t183;
    *(uint8_t*)0x7fff001feeb9 = t184;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t185;
    *(uint8_t*)0x7fff001feec6 = t186;
    *(uint8_t*)0x7fff001feec5 = t187;
    *(uint8_t*)0x7fff001feec4 = t188;
    *(uint8_t*)0x7fff001feec3 = t189;
    *(uint8_t*)0x7fff001feec2 = t190;
    *(uint8_t*)0x7fff001feec1 = t191;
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
    *(uint8_t*)0x7fff001feee7 = t192;
    *(uint8_t*)0x7fff001feee6 = t193;
    *(uint8_t*)0x7fff001feee5 = t194;
    *(uint8_t*)0x7fff001feee4 = t195;
    *(uint8_t*)0x7fff001feee3 = t196;
    *(uint8_t*)0x7fff001feee2 = t197;
    *(uint8_t*)0x7fff001feee1 = t198;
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
    *(uint8_t*)0x7fff001feeff = t199;
    *(uint8_t*)0x7fff001feefe = t200;
    *(uint8_t*)0x7fff001feefd = t201;
    *(uint8_t*)0x7fff001feefc = t202;
    *(uint8_t*)0x7fff001feefb = t203;
    *(uint8_t*)0x7fff001feefa = t204;
    *(uint8_t*)0x7fff001feef9 = t205;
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
    *(uint8_t*)0x7fff001fef0f = t206;
    *(uint8_t*)0x7fff001fef0e = t207;
    *(uint8_t*)0x7fff001fef0d = t208;
    *(uint8_t*)0x7fff001fef0c = t209;
    *(uint8_t*)0x7fff001fef0b = t210;
    *(uint8_t*)0x7fff001fef0a = t211;
    *(uint8_t*)0x7fff001fef09 = t212;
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
    *(uint8_t*)0x7fff001fef37 = t213;
    *(uint8_t*)0x7fff001fef36 = t214;
    *(uint8_t*)0x7fff001fef35 = t215;
    *(uint8_t*)0x7fff001fef34 = t216;
    *(uint8_t*)0x7fff001fef33 = t217;
    *(uint8_t*)0x7fff001fef32 = t218;
    *(uint8_t*)0x7fff001fef31 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef7f = t227;
    *(uint8_t*)0x7fff001fef7e = t228;
    *(uint8_t*)0x7fff001fef7d = t229;
    *(uint8_t*)0x7fff001fef7c = t230;
    *(uint8_t*)0x7fff001fef7b = t231;
    *(uint8_t*)0x7fff001fef7a = t232;
    *(uint8_t*)0x7fff001fef79 = t233;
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
    *(uint8_t*)0x7fff001fefbf = t234;
    *(uint8_t*)0x7fff001fefbe = t235;
    *(uint8_t*)0x7fff001fefbd = t236;
    *(uint8_t*)0x7fff001fefbc = t237;
    *(uint8_t*)0x7fff001fefbb = t238;
    *(uint8_t*)0x7fff001fefba = t239;
    *(uint8_t*)0x7fff001fefb9 = t240;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bb6e5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814cc856: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814cc867: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18117d92d: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18117d94f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe5bfa5e75b7f8d3;

    // 0x18117d952: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18117d962: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe5bfa5e75b7f8d4;

    // 0x18117d976: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v2792;

    // 0x18117d98d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xe3;
    *(uint8_t*)0x7fff001fedae = 0x3f;
    *(uint8_t*)0x7fff001fedad = 0xe8;
    *(uint8_t*)0x7fff001fedac = 0xaa;
    *(uint8_t*)0x7fff001fedab = 0x66;
    *(uint8_t*)0x7fff001fedaa = 0x4b;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x18117d9d1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2925;

    // 0x18117d9da: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t241;
    *(uint8_t*)0x7fff001fed36 = t242;
    *(uint8_t*)0x7fff001fed35 = t243;
    *(uint8_t*)0x7fff001fed34 = t244;
    *(uint8_t*)0x7fff001fed33 = t245;
    *(uint8_t*)0x7fff001fed32 = t246;
    *(uint8_t*)0x7fff001fed31 = t247;
    *(uint64_t*)0x7fff001fed30 = v2944;

    // 0x18117d9e4: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2829;

    // 0x18117d9f3: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x28;
    *(uint8_t*)0x7fff001fec7e = 0x17;
    *(uint8_t*)0x7fff001fec7d = 0xc9;
    *(uint8_t*)0x7fff001fec7c = 0x36;
    *(uint8_t*)0x7fff001fec7b = 0xcb;
    *(uint8_t*)0x7fff001fec7a = 0x5d;
    *(uint8_t*)0x7fff001fec79 = 0x99;
    *(uint64_t*)0x7fff001fec78 = v2980;

    // 0x18117d9ff: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t248;
    *(uint8_t*)0x7fff001fedee = t249;
    *(uint8_t*)0x7fff001feded = t250;
    *(uint8_t*)0x7fff001fedec = t251;
    *(uint8_t*)0x7fff001fedeb = t252;
    *(uint8_t*)0x7fff001fedea = t253;
    *(uint8_t*)0x7fff001fede9 = t254;
    *(uint64_t*)0x7fff001fede8 = v2993;

    // 0x18117da0b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t255;
    *(uint8_t*)0x7fff001fed0e = t256;
    *(uint8_t*)0x7fff001fed0d = t257;
    *(uint8_t*)0x7fff001fed0c = t258;
    *(uint8_t*)0x7fff001fed0b = t259;
    *(uint8_t*)0x7fff001fed0a = t260;
    *(uint8_t*)0x7fff001fed09 = t261;
    *(uint64_t*)0x7fff001fed08 = v3006;

    // 0x18117da1a: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t262;
    *(uint8_t*)0x7fff001fec1e = t263;
    *(uint8_t*)0x7fff001fec1d = t264;
    *(uint8_t*)0x7fff001fec1c = t265;
    *(uint8_t*)0x7fff001fec1b = t266;
    *(uint8_t*)0x7fff001fec1a = t267;
    *(uint8_t*)0x7fff001fec19 = t268;
    *(uint64_t*)0x7fff001fec18 = v3019;

    // 0x18117da29: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t269;
    *(uint8_t*)0x7fff001fec96 = t270;
    *(uint8_t*)0x7fff001fec95 = t271;
    *(uint8_t*)0x7fff001fec94 = t272;
    *(uint8_t*)0x7fff001fec93 = t273;
    *(uint8_t*)0x7fff001fec92 = t274;
    *(uint8_t*)0x7fff001fec91 = t275;
    *(uint64_t*)0x7fff001fec90 = v3032;

    // 0x18117da38: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3045;

    // 0x18117da44: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t276;
    *(uint8_t*)0x7fff001fec16 = t277;
    *(uint8_t*)0x7fff001fec15 = t278;
    *(uint8_t*)0x7fff001fec14 = t279;
    *(uint8_t*)0x7fff001fec13 = t280;
    *(uint8_t*)0x7fff001fec12 = t281;
    *(uint8_t*)0x7fff001fec11 = t282;
    *(uint64_t*)0x7fff001fec10 = v3058;

    // 0x18117da53: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v3071;

    // 0x18117da62: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t283;
    *(uint8_t*)0x7fff001fed66 = t284;
    *(uint8_t*)0x7fff001fed65 = t285;
    *(uint8_t*)0x7fff001fed64 = t286;
    *(uint8_t*)0x7fff001fed63 = t287;
    *(uint8_t*)0x7fff001fed62 = t288;
    *(uint8_t*)0x7fff001fed61 = t289;
    *(uint64_t*)0x7fff001fed60 = v3084;

    // 0x18117da71: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3097;

    // 0x18117da80: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3110;

    // 0x18117da8f: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3123;

    // 0x18117dabc: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3136;

    // 0x18117daca: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3195;

    // 0x18117dad7: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dae0: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117daf2: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x18117db0d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3313;

    // 0x18117db15: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117db2c: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117db36: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dbd2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dbd8: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x1;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x18117dbeb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3461;

    // 0x18117dc11: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v3577;

    // 0x18117dc24: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dc2e: mov dword ptr [rbp - 0x14c], edi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x18117dc75: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dc7f: mov dword ptr [rbp - 0x144], eax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint32_t*)0x7fff001fecec = 0x1;

    // 0x18117dc92: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3810;

    // 0x18117dc9c: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3829;

    // 0x18117dd4c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dd52: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x18117dd69: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3867;

    // 0x18117dd8f: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3998;

    // 0x18117dd9f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dda5: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x18117ddae: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18117dde9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ddef: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x18117de0b: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18117de13: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4269;

    // 0x18117de24: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4282;

    // 0x18117de92: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18117deb0: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4381;

    // 0x18117debe: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4475;

    // 0x18117dec8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4387;

    // 0x18117dedb: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18117dee3: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117deeb: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117defb: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v4519;

    // 0x18117df1b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4626;

    // 0x18117df23: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4646;

    // 0x18117df30: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117df37: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117df47: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117df81: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4790;

    // 0x18117e0f6: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x80;

    // 0x18117e103: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e117: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e149: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5410;

    // 0x18117e18a: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e1a1: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e1d8: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5603;

    // 0x18117e26b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5772;

    // 0x18117e27f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5801;

    // 0x18117e2a1: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x93;
    *(uint8_t*)0x7fff001fec3e = 0xa6;
    *(uint8_t*)0x7fff001fec3d = 0x17;
    *(uint8_t*)0x7fff001fec3c = 0xe6;
    *(uint8_t*)0x7fff001fec3b = 0xb8;
    *(uint8_t*)0x7fff001fec3a = 0x6f;
    *(uint8_t*)0x7fff001fec39 = 0x5b;
    *(uint64_t*)0x7fff001fec38 = v5842;

    // 0x18117e2b7: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5869;

    // 0x18117e2c2: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v5888;

    // 0x18117e32e: cmp esi, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e344: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e380: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5981;

    // 0x18117e3a6: cmp r9d, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e3bf: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e401: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e415: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e523: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6396;

    // 0x18117e56c: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e57d: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x18117e58a: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e59e: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e5d5: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6955;

    // 0x18117e6e5: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7260;

    // 0x18117e6fc: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v7304;

    // 0x18117e70f: mov dword ptr [rbp - 0x140], r15d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint8_t*)0x7fff001fecf0 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x18117e723: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x8000000f;

    // 0x18117e730: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6398;

    // 0x18117e73b: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v7385;

    // 0x18117e747: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x18117e754: cmp eax, edi
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x18117e771: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7489;

    // 0x18117e7ab: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7577;

    // 0x18117e8bd: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v7925;

    // 0x18117e8c8: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7940;

    // 0x18117e8d2: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0xf5;
    *(uint8_t*)0x7fff001fec46 = 0x79;
    *(uint8_t*)0x7fff001fec45 = 0x40;
    *(uint8_t*)0x7fff001fec44 = 0x80;
    *(uint8_t*)0x7fff001fec43 = 0x4d;
    *(uint8_t*)0x7fff001fec42 = 0x90;
    *(uint8_t*)0x7fff001fec41 = 0xd4;
    *(uint64_t*)0x7fff001fec40 = v7957;

    // 0x18117e929: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfb712c6e170c660e;

    // 0x18117e962: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8122;

    // 0x18117e9f5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8295;

    // 0x18117ea28: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v8359;

    // 0x18117ea6e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v8439;

    // 0x18117eaaf: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0xb8;
    *(uint8_t*)0x7fff001fec4e = 0xdc;
    *(uint8_t*)0x7fff001fec4d = 0xc3;
    *(uint8_t*)0x7fff001fec4c = 0x7c;
    *(uint8_t*)0x7fff001fec4b = 0xf6;
    *(uint8_t*)0x7fff001fec4a = 0x5c;
    *(uint8_t*)0x7fff001fec49 = 0x44;
    *(uint64_t*)0x7fff001fec48 = v8524;

    // 0x18117eabb: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8550;

    // 0x18117eb04: cmp dword ptr [rbp - 0x68], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb0d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb41: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb56: cmp dword ptr [rbp - 0xc0], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb61: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ebf3: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0xb5;
    *(uint8_t*)0x7fff001fec5e = 0xa4;
    *(uint8_t*)0x7fff001fec5d = 0x3e;
    *(uint8_t*)0x7fff001fec5c = 0xab;
    *(uint8_t*)0x7fff001fec5b = 0x65;
    *(uint8_t*)0x7fff001fec5a = 0x92;
    *(uint8_t*)0x7fff001fec59 = 0x27;
    *(uint64_t*)0x7fff001fec58 = v8958;

    // 0x18117ec46: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ec5e: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v8840;

    // 0x18117ec96: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ecd9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ecf0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9250;

    // 0x18117ed09: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9290;

    // 0x18117ed1f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9323;

    // 0x18117ed38: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9274;

    // 0x18117ed44: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9374;

    // 0x18117ee01: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9640;

    // 0x18117ee0b: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x48;
    *(uint8_t*)0x7fff001fed86 = 0x9b;
    *(uint8_t*)0x7fff001fed85 = 0xc6;
    *(uint8_t*)0x7fff001fed84 = 0x17;
    *(uint8_t*)0x7fff001fed83 = 0xe0;
    *(uint8_t*)0x7fff001fed82 = 0x74;
    *(uint8_t*)0x7fff001fed81 = 0x93;
    *(uint64_t*)0x7fff001fed80 = v9664;

    // 0x18117ee4b: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v8439;

    // 0x18117ee85: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9789;

    // 0x18117eed4: mov dword ptr [rbp - 0x100], r9d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x18117ef09: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t290;
    *(uint8_t*)0x7fff001fed3e = t291;
    *(uint8_t*)0x7fff001fed3d = t292;
    *(uint8_t*)0x7fff001fed3c = t293;
    *(uint8_t*)0x7fff001fed3b = t294;
    *(uint8_t*)0x7fff001fed3a = t295;
    *(uint8_t*)0x7fff001fed39 = t296;
    *(uint64_t*)0x7fff001fed38 = v9968;

    // 0x18117ef4f: cmp r9d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x30;

    // 0x18117ef68: cmp eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117efea: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x39;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0xe1;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x99;
    *(uint8_t*)0x7fff001fedca = 0xb9;
    *(uint8_t*)0x7fff001fedc9 = 0x5e;
    *(uint64_t*)0x7fff001fedc8 = v10229;

    // 0x18117f07d: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t297;
    *(uint8_t*)0x7fff001fedd6 = t298;
    *(uint8_t*)0x7fff001fedd5 = t299;
    *(uint8_t*)0x7fff001fedd4 = t300;
    *(uint8_t*)0x7fff001fedd3 = t301;
    *(uint8_t*)0x7fff001fedd2 = t302;
    *(uint8_t*)0x7fff001fedd1 = t303;
    *(uint64_t*)0x7fff001fedd0 = v10414;

    // 0x18117f092: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10445;

    // 0x18117f0f8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x59;
    *(uint8_t*)0x7fff001fed4e = 0x35;
    *(uint8_t*)0x7fff001fed4d = 0x7b;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xf3;
    *(uint8_t*)0x7fff001fed4a = 0x32;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v10582;

    // 0x18117f11f: and eax, ecx
    *(bytes<0>*)<sym> = t304;

    // 0x18117f121: add eax, eax
    *(bytes<0>*)<sym> = t305;

    // 0x18117f123: lea esi, [r12 + r10]
    *(bytes<0>*)<sym> = t306;

    // 0x18117f12a: sub esi, eax
    *(bytes<0>*)<sym> = t307;

    // 0x18117f13a: and edi, eax
    *(bytes<0>*)<sym> = t308;

    // 0x18117f144: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t309;
    *(uint8_t*)0x7fff001fedee = t310;
    *(uint8_t*)0x7fff001feded = t311;
    *(uint8_t*)0x7fff001fedec = t312;
    *(uint8_t*)0x7fff001fedeb = t313;
    *(uint8_t*)0x7fff001fedea = t314;
    *(uint8_t*)0x7fff001fede9 = t315;
    *(uint64_t*)0x7fff001fede8 = v10682;

    // 0x18117f15a: mov eax, ecx
    *(bytes<0>*)<sym> = t316;

    // 0x18117f161: and eax, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x18117f163: and r11d, ebx
    *(bytes<0>*)<sym> = t318;

    // 0x18117f166: and esi, ebx
    *(bytes<0>*)<sym> = t319;

    // 0x18117f173: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t320;

    // 0x18117f177: and r10d, ebx
    *(bytes<0>*)<sym> = t321;

    // 0x18117f17c: cmp eax, r11d
    *(bytes<0>*)<sym> = t322;

    // 0x18117f185: cmp esi, r11d
    *(bytes<0>*)<sym> = t323;

    // 0x18117f18c: add r14d, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x18117f192: sub r14d, edi
    *(bytes<0>*)<sym> = t325;

    // 0x18117f195: sub r14d, r8d
    *(bytes<0>*)<sym> = t326;

    // 0x18117f1a9: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x92;
    *(uint8_t*)0x7fff001fed76 = 0xd2;
    *(uint8_t*)0x7fff001fed75 = 0xcf;
    *(uint8_t*)0x7fff001fed74 = 0x55;
    *(uint8_t*)0x7fff001fed73 = 0xa7;
    *(uint8_t*)0x7fff001fed72 = 0x74;
    *(uint8_t*)0x7fff001fed71 = 0xf8;
    *(uint64_t*)0x7fff001fed70 = v10611;

    // 0x18117f1b7: and r14d, eax
    *(bytes<0>*)<sym> = t327;

    // 0x18117f1bf: and r11d, eax
    *(bytes<0>*)<sym> = t328;

    // 0x18117f1c2: and r15d, eax
    *(bytes<0>*)<sym> = t329;

    // 0x18117f1d0: cmp r10d, r11d
    *(bytes<0>*)<sym> = t330;

    // 0x18117f1d7: add r9d, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x18117f1da: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t332;

    // 0x18117f1eb: cmp r15d, r11d
    *(bytes<0>*)<sym> = t333;

    // 0x18117f1f2: add edi, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x18117f1f5: neg edi
    *(bytes<0>*)<sym> = t335;

    // 0x18117f1f7: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t336;

    // 0x18117f213: movzx eax, r12b
    *(bytes<0>*)<sym> = t337;
    *(bytes<0>*)<sym> = t338;

    // 0x18117f22b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t339;
    *(uint8_t*)0x7fff001fed7e = t340;
    *(uint8_t*)0x7fff001fed7d = t341;
    *(uint8_t*)0x7fff001fed7c = t342;
    *(uint8_t*)0x7fff001fed7b = t343;
    *(uint8_t*)0x7fff001fed7a = t344;
    *(uint8_t*)0x7fff001fed79 = t345;
    *(uint64_t*)0x7fff001fed78 = v11078;

    // 0x18117f24c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t346;
    *(uint8_t*)0x7fff001fedd6 = t347;
    *(uint8_t*)0x7fff001fedd5 = t348;
    *(uint8_t*)0x7fff001fedd4 = t349;
    *(uint8_t*)0x7fff001fedd3 = t350;
    *(uint8_t*)0x7fff001fedd2 = t351;
    *(uint8_t*)0x7fff001fedd1 = t352;
    *(uint64_t*)0x7fff001fedd0 = v11132;

    // 0x18117f2c4: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x1d;
    *(uint8_t*)0x7fff001fec6e = 0x65;
    *(uint8_t*)0x7fff001fec6d = 0xf2;
    *(uint8_t*)0x7fff001fec6c = 0x56;
    *(uint8_t*)0x7fff001fec6b = 0x2b;
    *(uint8_t*)0x7fff001fec6a = 0x57;
    *(uint8_t*)0x7fff001fec69 = 0x2d;
    *(uint64_t*)0x7fff001fec68 = v11224;

    // 0x18117f2ea: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t353;
    *(uint8_t*)0x7fff001fedf6 = t354;
    *(uint8_t*)0x7fff001fedf5 = t355;
    *(uint8_t*)0x7fff001fedf4 = t356;
    *(uint8_t*)0x7fff001fedf3 = t357;
    *(uint8_t*)0x7fff001fedf2 = t358;
    *(uint8_t*)0x7fff001fedf1 = t359;
    *(uint64_t*)0x7fff001fedf0 = v11267;

    // 0x18117f303: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t360;
    *(uint8_t*)0x7fff001fed56 = t361;
    *(uint8_t*)0x7fff001fed55 = t362;
    *(uint8_t*)0x7fff001fed54 = t363;
    *(uint8_t*)0x7fff001fed53 = t364;
    *(uint8_t*)0x7fff001fed52 = t365;
    *(uint8_t*)0x7fff001fed51 = t366;
    *(uint64_t*)0x7fff001fed50 = v11315;

    // 0x18117f32e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t367;
    *(uint8_t*)0x7fff001fed5e = t368;
    *(uint8_t*)0x7fff001fed5d = t369;
    *(uint8_t*)0x7fff001fed5c = t370;
    *(uint8_t*)0x7fff001fed5b = t371;
    *(uint8_t*)0x7fff001fed5a = t372;
    *(uint8_t*)0x7fff001fed59 = t373;
    *(uint64_t*)0x7fff001fed58 = v11380;

    // 0x18117f338: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t374;
    *(uint8_t*)0x7fff001fed0e = t375;
    *(uint8_t*)0x7fff001fed0d = t376;
    *(uint8_t*)0x7fff001fed0c = t377;
    *(uint8_t*)0x7fff001fed0b = t378;
    *(uint8_t*)0x7fff001fed0a = t379;
    *(uint8_t*)0x7fff001fed09 = t380;
    *(uint64_t*)0x7fff001fed08 = v11395;

    // 0x18117f347: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t381;
    *(uint8_t*)0x7fff001fec66 = t382;
    *(uint8_t*)0x7fff001fec65 = t383;
    *(uint8_t*)0x7fff001fec64 = t384;
    *(uint8_t*)0x7fff001fec63 = t385;
    *(uint8_t*)0x7fff001fec62 = t386;
    *(uint8_t*)0x7fff001fec61 = t387;
    *(uint64_t*)0x7fff001fec60 = v11422;

    // 0x18117f351: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t388;
    *(uint8_t*)0x7fff001fedc6 = t389;
    *(uint8_t*)0x7fff001fedc5 = t390;
    *(uint8_t*)0x7fff001fedc4 = t391;
    *(uint8_t*)0x7fff001fedc3 = t392;
    *(uint8_t*)0x7fff001fedc2 = t393;
    *(uint8_t*)0x7fff001fedc1 = t394;
    *(uint64_t*)0x7fff001fedc0 = v11437;

    // 0x18117f36e: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11471;

    // 0x18117f382: cmp ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0xf;

    // 0x18117f39b: cmp esi, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117f3d2: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117f3eb: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x80000017;

    // 0x18117f3fe: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11660;

    // 0x18117f407: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117f40d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x18117f41b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11547;

    // 0x18117f422: test eax, eax
    *(bytes<0>*)<sym> = 0x7fffffff;

    // 0x18117f4c6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11801;

    // 0x18117f593: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12170;

    // 0x18117f5ba: cmp edx, 1
    *(bytes<0>*)<sym> = 0x16;

    // 0x18117f5e6: cmp esi, 1
    *(bytes<0>*)<sym> = 0x16;

    // 0x18117f5f0: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint128_t*)0x7fff001febf0 = 0x0;

    // 0x18117f632: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12453;

    // 0x18117f6ab: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x7fcdbb09;

    // 0x18117f6d0: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18117f6e1: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x9b;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0x17;
    *(uint8_t*)0x7fff001fee43 = 0xe0;
    *(uint8_t*)0x7fff001fee42 = 0x74;
    *(uint8_t*)0x7fff001fee41 = 0x93;
    *(uint64_t*)0x7fff001fee40 = v12676;

    // 0x18117f6ec: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
    *(uint64_t*)0x7fff001fee48 = v12689;

    // 0x18117f6f5: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t402;
    *(uint8_t*)0x7fff001feebe = t403;
    *(uint8_t*)0x7fff001feebd = t404;
    *(uint8_t*)0x7fff001feebc = t405;
    *(uint8_t*)0x7fff001feebb = t406;
    *(uint8_t*)0x7fff001feeba = t407;
    *(uint8_t*)0x7fff001feeb9 = t408;
    *(uint64_t*)0x7fff001feeb8 = v12702;

    // 0x18117f6fd: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18117f776: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t409;
    *(uint8_t*)0x7fff001feec6 = t410;
    *(uint8_t*)0x7fff001feec5 = t411;
    *(uint8_t*)0x7fff001feec4 = t412;
    *(uint8_t*)0x7fff001feec3 = t413;
    *(uint8_t*)0x7fff001feec2 = t414;
    *(uint8_t*)0x7fff001feec1 = t415;
    *(uint64_t*)0x7fff001feec0 = v12880;

    // 0x18117f7bc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12950;

    // 0x18117f7ea: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t416;
    *(uint8_t*)0x7fff001feee6 = t417;
    *(uint8_t*)0x7fff001feee5 = t418;
    *(uint8_t*)0x7fff001feee4 = t419;
    *(uint8_t*)0x7fff001feee3 = t420;
    *(uint8_t*)0x7fff001feee2 = t421;
    *(uint8_t*)0x7fff001feee1 = t422;
    *(uint64_t*)0x7fff001feee0 = v13046;

    // 0x18117f8b0: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t423;
    *(uint8_t*)0x7fff001feefe = t424;
    *(uint8_t*)0x7fff001feefd = t425;
    *(uint8_t*)0x7fff001feefc = t426;
    *(uint8_t*)0x7fff001feefb = t427;
    *(uint8_t*)0x7fff001feefa = t428;
    *(uint8_t*)0x7fff001feef9 = t429;
    *(uint64_t*)0x7fff001feef8 = v13316;

    // 0x18117f8f9: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v13415;

    // 0x18117fa3c: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v13808;

    // 0x18117fa5e: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
    *(uint64_t*)0x7fff001fef60 = v13847;

    // 0x18117fb3d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x92;
    *(uint8_t*)0x7fff001fefb6 = 0xd2;
    *(uint8_t*)0x7fff001fefb5 = 0xcf;
    *(uint8_t*)0x7fff001fefb4 = 0x55;
    *(uint8_t*)0x7fff001fefb3 = 0xa7;
    *(uint8_t*)0x7fff001fefb2 = 0x74;
    *(uint8_t*)0x7fff001fefb1 = 0xf8;
    *(uint64_t*)0x7fff001fefb0 = v14139;

    // 0x18117fbfe: mov qword ptr [r12 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14355;

    // 0x18117fc06: mov qword ptr [r12 + 0x180], rcx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14347;

    // 0x18117fc85: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14493;

    // 0x18117fc94: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v14512;

    // 0x1803d859d: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1803d85a2;

    // 0x1803d85aa: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1803d85af;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t444;
    *(uint8_t*)0x7fff001feff6 = t445;
    *(uint8_t*)0x7fff001feff5 = t446;
    *(uint8_t*)0x7fff001feff4 = t447;
    *(uint8_t*)0x7fff001feff3 = t448;
    *(uint8_t*)0x7fff001feff2 = t449;
    *(uint8_t*)0x7fff001feff1 = t450;
    *(uint64_t*)0x7fff001feff0 = v14827;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t451;
    *(uint8_t*)0x7fff001fefee = t452;
    *(uint8_t*)0x7fff001fefed = t453;
    *(uint8_t*)0x7fff001fefec = t454;
    *(uint8_t*)0x7fff001fefeb = t455;
    *(uint8_t*)0x7fff001fefea = t456;
    *(uint8_t*)0x7fff001fefe9 = t457;
    *(uint64_t*)0x7fff001fefe8 = v14831;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t458;
    *(uint8_t*)0x7fff001fefe6 = t459;
    *(uint8_t*)0x7fff001fefe5 = t460;
    *(uint8_t*)0x7fff001fefe4 = t461;
    *(uint8_t*)0x7fff001fefe3 = t462;
    *(uint8_t*)0x7fff001fefe2 = t463;
    *(uint8_t*)0x7fff001fefe1 = t464;
    *(uint64_t*)0x7fff001fefe0 = v14847;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t465;
    *(uint8_t*)0x7fff001fefde = t466;
    *(uint8_t*)0x7fff001fefdd = t467;
    *(uint8_t*)0x7fff001fefdc = t468;
    *(uint8_t*)0x7fff001fefdb = t469;
    *(uint8_t*)0x7fff001fefda = t470;
    *(uint8_t*)0x7fff001fefd9 = t471;
    *(uint64_t*)0x7fff001fefd8 = v14805;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t472;
    *(uint8_t*)0x7fff001fefd6 = t473;
    *(uint8_t*)0x7fff001fefd5 = t474;
    *(uint8_t*)0x7fff001fefd4 = t475;
    *(uint8_t*)0x7fff001fefd3 = t476;
    *(uint8_t*)0x7fff001fefd2 = t477;
    *(uint8_t*)0x7fff001fefd1 = t478;
    *(uint64_t*)0x7fff001fefd0 = v14839;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x2ce5eb68a7758892: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t479;
    *(uint8_t*)0x26bf048a25e58594 = t479;

    // 0x2ce5eb68a7758894: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t480;
    *(uint8_t*)0x26bf048a25e58594 = t480;

    // 0x2ce5eb68a7758896: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t481;
    *(uint8_t*)0x26bf048a25e58594 = t481;

    // 0x2ce5eb68a7758898: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t482;
    *(uint8_t*)0x26bf048a25e58594 = t482;

    // 0x2ce5eb68a775889a: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t483;
    *(uint8_t*)0x26bf048a25e58594 = t483;

    // 0x2ce5eb68a775889c: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t484;
    *(uint8_t*)0x26bf048a25e58594 = t484;

    // 0x2ce5eb68a775889e: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t485;
    *(uint8_t*)0x26bf048a25e58594 = t485;

    // 0x2ce5eb68a77588a0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t486;
    *(uint8_t*)0x26bf048a25e58594 = t486;

    // 0x2ce5eb68a77588a2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t487;
    *(uint8_t*)0x26bf048a25e58594 = t487;

    // 0x2ce5eb68a77588a4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t488;
    *(uint8_t*)0x26bf048a25e58594 = t488;

    // 0x2ce5eb68a77588a6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t489;
    *(uint8_t*)0x26bf048a25e58594 = t489;

    // 0x2ce5eb68a77588a8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t490;
    *(uint8_t*)0x26bf048a25e58594 = t490;

    // 0x2ce5eb68a77588aa: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t491;
    *(uint8_t*)0x26bf048a25e58594 = t491;

    // 0x2ce5eb68a77588ac: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t492;
    *(uint8_t*)0x26bf048a25e58594 = t492;

    // 0x2ce5eb68a77588ae: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t493;
    *(uint8_t*)0x26bf048a25e58594 = t493;

    // 0x2ce5eb68a77588b0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t494;
    *(uint8_t*)0x26bf048a25e58594 = t494;

    // 0x2ce5eb68a77588b2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t495;
    *(uint8_t*)0x26bf048a25e58594 = t495;

    // 0x2ce5eb68a77588b4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t496;
    *(uint8_t*)0x26bf048a25e58594 = t496;

    // 0x2ce5eb68a77588b6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t497;
    *(uint8_t*)0x26bf048a25e58594 = t497;

    // 0x2ce5eb68a77588b8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t498;
    *(uint8_t*)0x26bf048a25e58594 = t498;

    // 0x2ce5eb68a77588ba: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t499;
    *(uint8_t*)0x26bf048a25e58594 = t499;

    // 0x2ce5eb68a77588bc: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t500;
    *(uint8_t*)0x26bf048a25e58594 = t500;

    // 0x2ce5eb68a77588be: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t501;
    *(uint8_t*)0x26bf048a25e58594 = t501;

    // 0x2ce5eb68a77588c0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t502;
    *(uint8_t*)0x26bf048a25e58594 = t502;

    // 0x2ce5eb68a77588c2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t503;
    *(uint8_t*)0x26bf048a25e58594 = t503;

    // 0x2ce5eb68a77588c4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t504;
    *(uint8_t*)0x26bf048a25e58594 = t504;

    // 0x2ce5eb68a77588c6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t505;
    *(uint8_t*)0x26bf048a25e58594 = t505;

    // 0x2ce5eb68a77588c8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t506;
    *(uint8_t*)0x26bf048a25e58594 = t506;

    // 0x2ce5eb68a77588ca: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t507;
    *(uint8_t*)0x26bf048a25e58594 = t507;

    // 0x2ce5eb68a77588cc: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t508;
    *(uint8_t*)0x26bf048a25e58594 = t508;

    // 0x2ce5eb68a77588ce: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t509;
    *(uint8_t*)0x26bf048a25e58594 = t509;

    // 0x2ce5eb68a77588d0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t510;
    *(uint8_t*)0x26bf048a25e58594 = t510;

    // 0x2ce5eb68a77588d2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t511;
    *(uint8_t*)0x26bf048a25e58594 = t511;

    // 0x2ce5eb68a77588d4: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t512;
    *(uint8_t*)0x26bf048a25e58594 = t512;

    // 0x2ce5eb68a77588d6: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t513;
    *(uint8_t*)0x26bf048a25e58594 = t513;

    // 0x2ce5eb68a77588d8: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t514;
    *(uint8_t*)0x26bf048a25e58594 = t514;

    // 0x2ce5eb68a77588da: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t515;
    *(uint8_t*)0x26bf048a25e58594 = t515;

    // 0x2ce5eb68a77588dc: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t516;
    *(uint8_t*)0x26bf048a25e58594 = t516;

    // 0x2ce5eb68a77588de: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t517;
    *(uint8_t*)0x26bf048a25e58594 = t517;

    // 0x2ce5eb68a77588e0: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t518;
    *(uint8_t*)0x26bf048a25e58594 = t518;

    // 0x2ce5eb68a77588e2: add byte ptr [rax], al
    *(uint8_t*)0x26bf048a25e58594 = t519;
    *(uint8_t*)0x26bf048a25e58594 = t519;
```
