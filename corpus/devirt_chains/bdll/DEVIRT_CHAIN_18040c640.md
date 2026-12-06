# Devirtualized pseudocode — chain bdll_18040c640

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040c640` |
| seed | `0x43a1da8f9a2c3124` |
| insns_emulated | `4000` |
| expected_insns | `4567` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1805bda65` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3491 |
| raw mem_writes | 3107 |
| stmts after lifting | 6598 |
| constant-only writes before fold | 4937 |
| constant-only writes after fold  | 4937 |
| byte-stores coalesced | 315 |
| stmts killed by DCE | 3694 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffff
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fecd0
   rip = 0x1805bda68
```

## CSE common sub-expressions

```
    t1 = (v15327 ^ v15323)
    t2 = (v15329 * v15323)
    t3 = (v15340 >> 0x3c)
    t4 = (v15349 >> 0x20)
    t5 = (v15351 >> (zext<64>(extract<7:0>(v15342)) & 0x3f))
    t6 = (v15358 ^ v15336)
    t7 = (v15375 * v15323)
    t8 = (v15388 ^ v15386)
    t9 = (v15390 * v15386)
   t10 = (v15401 >> 0x3c)
   t11 = (v15410 >> 0x20)
   t12 = (v15412 >> (zext<64>(extract<7:0>(v15403)) & 0x3f))
   t13 = (v15419 ^ v15397)
   t14 = (v15426 * v15386)
   t15 = (v15433 ^ v15382)
   t16 = (v15446 ^ v15444)
   t17 = (v15448 * v15444)
   t18 = (v15459 >> 0x3c)
   t19 = (v15468 >> 0x20)
   t20 = (v15470 >> (zext<64>(extract<7:0>(v15461)) & 0x3f))
   t21 = (v15484 ^ v15437)
   t22 = (v15477 ^ v15455)
   t23 = (v15493 * v15444)
   t24 = (v15500 ^ v15382)
   t25 = (v15511 ^ v15504)
   t26 = (v15513 | v15486)
   t27 = concat(0xada522, ((v15553 == 1) ? 0x1 : 0x0))
   t28 = (v15559 ^ v15557)
   t29 = (v15561 * v15557)
   t30 = (v15572 >> 0x3c)
   t31 = (v15581 >> 0x20)
   t32 = (v15583 >> (zext<64>(extract<7:0>(v15574)) & 0x3f))
   t33 = (v15590 ^ v15568)
   t34 = (v15604 * v15557)
   t35 = (v15611 ^ v15382)
   t36 = concat(0x0, ((v15637 == 1) ? 0x1 : 0x0))
   t37 = (v15645 ^ v15643)
   t38 = (v15647 * v15643)
   t39 = (v15658 >> 0x3c)
   t40 = (v15667 >> 0x20)
   t41 = (v15669 >> (zext<64>(extract<7:0>(v15660)) & 0x3f))
   t42 = (v15676 ^ v15654)
   t43 = (v15703 * v15643)
   t44 = (v15710 ^ v15382)
   t45 = (v15721 - v14814)
   t46 = (v15761 + v15753)
   t47 = (v16507 - v16448)
   t48 = (v16517 + v16448)
   t49 = (v16551 - v16544)
   t50 = (v16561 + v16553)
   t51 = (v16723 - v16739)
   t52 = (v16761 + v16769)
   t53 = (v16841 - v16833)
   t54 = (v16843 + v16851)
   t55 = (v17101 - v17117)
   t56 = (v17139 + v17147)
   t57 = (v17842 - v17761)
   t58 = (v17761 + v17863)
   t59 = (v18369 * v18363)
   t60 = (v18365 - v17878)
   t61 = (v18371 - v17878)
   t62 = (v17878 + v18392)
   t63 = (v18396 - v18392)
   t64 = (v18392 + v17863)
   t65 = (v18428 - v18420)
   t66 = (v18404 + v18438)
   t67 = (v18430 - v18438)
   t68 = (v18514 - v18516)
   t69 = zext<?>(v21970)
   t70 = zext<?>(v21979)
   t71 = zext<?>(v21987)
   t72 = zext<?>(v21998)
   t73 = zext<?>(v22009)
   t74 = zext<?>(v22024)
   t75 = zext<?>(v22039)
   t76 = zext<?>(v22047)
   t77 = zext<?>(v22077)
   t78 = zext<?>(v22087)
   t79 = concat(0x0, (((~(v22128) & ~(v22132)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v22157)
   t81 = zext<?>(v22182)
   t82 = concat(0x0, (((~(v22216) & ~(v22220)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v22224)
   t84 = zext<?>(v22233)
   t85 = zext<?>(v22244)
   t86 = zext<?>(v22253)
   t87 = zext<?>(v22264)
   t88 = zext<?>(v22272)
   t89 = zext<?>(v22280)
   t90 = zext<?>(v22288)
   t91 = zext<?>(v22298)
   t92 = concat(extract<63:8>(v22075), 0x0)
   t93 = concat(0x0, (((~(v22350) & ~(v22354)) == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v22358)
   t95 = zext<?>(v22367)
   t96 = concat(extract<63:8>(v22075), ((v22381 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v22421)
   t98 = concat(0x0, (0x7 & extract<7:0>(v22421)))
   t99 = concat(0x0, ((((~(v22128) & ~(v22132)) == 1) ? 0x1 : 0x0) & ((v22381 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v22128) & ~(v22132)) == 1) ? 0x1 : 0x0) & ((v22381 == 1) ? 0x1 : 0x0)) | (((~(v22350) & ~(v22354)) == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v22075), (((~(v22452) & ~(v22456)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v22460)
  t103 = zext<?>(v22469)
  t104 = concat(extract<63:8>(v22422), ((v22483 == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, ((((~(v22216) & ~(v22220)) == 1) ? 0x1 : 0x0) & ((v22483 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, (((((~(v22216) & ~(v22220)) == 1) ? 0x1 : 0x0) & ((v22483 == 1) ? 0x1 : 0x0)) | (((~(v22452) & ~(v22456)) == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, ((((((~(v22216) & ~(v22220)) == 1) ? 0x1 : 0x0) & ((v22483 == 1) ? 0x1 : 0x0)) | (((~(v22452) & ~(v22456)) == 1) ? 0x1 : 0x0)) + (0x7 & extract<7:0>(v22421))))
  t108 = concat(0x0, (0x3 + extract<7:0>(v22298)))
  t109 = concat(0x0, ((0x3 + extract<7:0>(v22298)) + (((((~(v22128) & ~(v22132)) == 1) ? 0x1 : 0x0) & ((v22381 == 1) ? 0x1 : 0x0)) | (((~(v22350) & ~(v22354)) == 1) ? 0x1 : 0x0))))
  t110 = concat(0x0, (((0x3 + extract<7:0>(v22298)) + (((((~(v22128) & ~(v22132)) == 1) ? 0x1 : 0x0) & ((v22381 == 1) ? 0x1 : 0x0)) | (((~(v22350) & ~(v22354)) == 1) ? 0x1 : 0x0))) - ((((((~(v22216) & ~(v22220)) == 1) ? 0x1 : 0x0) & ((v22483 == 1) ? 0x1 : 0x0)) | (((~(v22452) & ~(v22456)) == 1) ? 0x1 : 0x0)) + (0x7 & extract<7:0>(v22421)))))
  t111 = zext<?>(v22534)
  t112 = zext<?>(v22537)
  t113 = zext<?>(v22545)
  t114 = zext<?>(v22553)
  t115 = zext<?>(v22569)
  t116 = zext<?>(v22577)
  t117 = zext<?>(v22588)
  t118 = zext<?>(v22599)
  t119 = zext<?>(v22626)
  t120 = zext<?>(v22634)
  t121 = zext<?>(v22644)
  t122 = concat(0x0, (((~(v22694) & ~(v22698)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v22712)
  t124 = zext<?>(v22737)
  t125 = concat(0x0, (((~(v22763) & ~(v22767)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v22773)
  t127 = zext<?>(v22782)
  t128 = zext<?>(v22793)
  t129 = zext<?>(v22801)
  t130 = zext<?>(v22810)
  t131 = zext<?>(v22819)
  t132 = zext<?>(v22827)
  t133 = zext<?>(v22835)
  t134 = zext<?>(v22854)
  t135 = zext<?>(v22897)
  t136 = concat(0x0, ((v22911 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, ((((~(v22694) & ~(v22698)) == 1) ? 0x1 : 0x0) & ((v22911 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, (((~(v22924) & ~(v22928)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((((~(v22924) & ~(v22928)) == 1) ? 0x1 : 0x0) | ((((~(v22694) & ~(v22698)) == 1) ? 0x1 : 0x0) & ((v22911 == 1) ? 0x1 : 0x0))))
  t140 = zext<?>(v22970)
  t141 = concat(0x0, extract<7:0>(v22970))
  t142 = concat(0x1, (((~(v22987) & ~(v22991)) == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v22995)
  t144 = zext<?>(v23004)
  t145 = concat(extract<63:8>(v22820), ((v23018 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v22763) & ~(v22767)) == 1) ? 0x1 : 0x0) & ((v23018 == 1) ? 0x1 : 0x0)))
  t147 = concat(0x0, (((((~(v22763) & ~(v22767)) == 1) ? 0x1 : 0x0) & ((v23018 == 1) ? 0x1 : 0x0)) | (((~(v22987) & ~(v22991)) == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, ((((((~(v22763) & ~(v22767)) == 1) ? 0x1 : 0x0) & ((v23018 == 1) ? 0x1 : 0x0)) | (((~(v22987) & ~(v22991)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22970)))
  t149 = concat(0x0, (0xff + extract<7:0>(v22854)))
  t150 = concat(0x0, ((0xff + extract<7:0>(v22854)) + ((((~(v22924) & ~(v22928)) == 1) ? 0x1 : 0x0) | ((((~(v22694) & ~(v22698)) == 1) ? 0x1 : 0x0) & ((v22911 == 1) ? 0x1 : 0x0)))))
  t151 = concat(0x0, (((0xff + extract<7:0>(v22854)) + ((((~(v22924) & ~(v22928)) == 1) ? 0x1 : 0x0) | ((((~(v22694) & ~(v22698)) == 1) ? 0x1 : 0x0) & ((v22911 == 1) ? 0x1 : 0x0)))) - ((((((~(v22763) & ~(v22767)) == 1) ? 0x1 : 0x0) & ((v23018 == 1) ? 0x1 : 0x0)) | (((~(v22987) & ~(v22991)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22970))))
  t152 = zext<?>(v23069)
  t153 = zext<?>(v23072)
  t154 = zext<?>(v23084)
  t155 = zext<?>(v23092)
  t156 = zext<?>(v23100)
  t157 = (v23543 >> 0x28)
  t158 = (v23552 | v23541)
  t159 = (v23578 - v23571)
  t160 = (v23588 + 0x3f)
  t161 = (v23590 - v23571)
  t162 = (v23608 & v23610)
  t163 = (v23598 & v23610)
  t164 = zext<?>(v23628)
  t165 = (v23580 + 0x3f)
  t166 = (v23600 & v23610)
  t167 = concat(0x0, (((~(v23660) & ~(v23664)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v23696)
  t169 = zext<?>(v23705)
  t170 = zext<?>(v23733)
  t171 = (v23636 & v23610)
  t172 = zext<?>(v23757)
  t173 = zext<?>(v23766)
  t174 = (v23767 << 0x28)
  t175 = (v23777 | v23742)
  t176 = (v23793 ^ v23791)
  t177 = (v23795 * v23791)
  t178 = (v23806 >> 0x3c)
  t179 = (v23815 >> 0x20)
  t180 = (v23817 >> (zext<64>(extract<7:0>(v23808)) & 0x3f))
  t181 = (v23824 ^ v23802)
  t182 = (v23831 * v23791)
  t183 = (v23844 ^ v23842)
  t184 = (v23846 * v23842)
  t185 = (v23857 >> 0x3c)
  t186 = (v23866 >> 0x20)
  t187 = (v23868 >> (zext<64>(extract<7:0>(v23859)) & 0x3f))
  t188 = (v23875 ^ v23853)
  t189 = (v23882 * v23842)
  t190 = (v23889 ^ v23838)
  t191 = (v23902 ^ v23900)
  t192 = (v23904 * v23900)
  t193 = (v23915 >> 0x3c)
  t194 = (v23924 >> 0x20)
  t195 = (v23926 >> (zext<64>(extract<7:0>(v23917)) & 0x3f))
  t196 = (v23940 ^ v23893)
  t197 = (v23933 ^ v23911)
  t198 = (v23949 * v23900)
  t199 = (v23956 ^ v23838)
  t200 = (v23784 ^ v23967)
  t201 = (v23969 * v23967)
  t202 = (v23980 >> 0x3c)
  t203 = (v23989 >> 0x20)
  t204 = (v23991 >> (zext<64>(extract<7:0>(v23982)) & 0x3f))
  t205 = (v24005 ^ v23960)
  t206 = (v24007 | v23942)
  t207 = (v23998 ^ v23976)
  t208 = (v24034 * v23967)
  t209 = (v24041 ^ v23838)
  t210 = zext<?>(v24052)
  t211 = zext<?>(v24060)
  t212 = concat(extract<63:8>(v24075), (extract<7:0>(v24060) ^ 0x1))
  t213 = (v24084 ^ v24045)
  t214 = concat(0x0, ((v24098 == 1) ? 0x1 : 0x0))
  t215 = (v24093 | v24021)
  t216 = concat(0x0, ((v24121 == 0) ? 0x1 : 0x0))
  t217 = zext<?>(v24126)
  t218 = zext<?>(v24129)
  t219 = (v23533 * v24130)
  t220 = (v24171 - v24152)
  t221 = (v24181 + v24152)
  t222 = -(v24216)
  t223 = (v24254 >> 0x30)
  t224 = (v24332 >> 0x18)
  t225 = zext<?>(v24341)
  t226 = zext<?>(v24344)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2247)
  t284 = extract<55:48>(v2247)
  t285 = extract<47:40>(v2247)
  t286 = extract<39:32>(v2247)
  t287 = extract<31:24>(v2247)
  t288 = extract<23:16>(v2247)
  t289 = extract<15:8>(v2247)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v3037)
  t312 = extract<55:48>(v3037)
  t313 = extract<47:40>(v3037)
  t314 = extract<39:32>(v3037)
  t315 = extract<31:24>(v3037)
  t316 = extract<23:16>(v3037)
  t317 = extract<15:8>(v3037)
  t318 = extract<63:56>(v3062)
  t319 = extract<55:48>(v3062)
  t320 = extract<47:40>(v3062)
  t321 = extract<39:32>(v3062)
  t322 = extract<31:24>(v3062)
  t323 = extract<23:16>(v3062)
  t324 = extract<15:8>(v3062)
  t325 = extract<63:56>(v3075)
  t326 = extract<55:48>(v3075)
  t327 = extract<47:40>(v3075)
  t328 = extract<39:32>(v3075)
  t329 = extract<31:24>(v3075)
  t330 = extract<23:16>(v3075)
  t331 = extract<15:8>(v3075)
  t332 = extract<63:56>(v3088)
  t333 = extract<55:48>(v3088)
  t334 = extract<47:40>(v3088)
  t335 = extract<39:32>(v3088)
  t336 = extract<31:24>(v3088)
  t337 = extract<23:16>(v3088)
  t338 = extract<15:8>(v3088)
  t339 = extract<63:56>(v3101)
  t340 = extract<55:48>(v3101)
  t341 = extract<47:40>(v3101)
  t342 = extract<39:32>(v3101)
  t343 = extract<31:24>(v3101)
  t344 = extract<23:16>(v3101)
  t345 = extract<15:8>(v3101)
  t346 = extract<63:56>(v3127)
  t347 = extract<55:48>(v3127)
  t348 = extract<47:40>(v3127)
  t349 = extract<39:32>(v3127)
  t350 = extract<31:24>(v3127)
  t351 = extract<23:16>(v3127)
  t352 = extract<15:8>(v3127)
  t353 = (v15615 - v15622)
  t354 = extract<63:56>(v16521)
  t355 = extract<55:48>(v16521)
  t356 = extract<47:40>(v16521)
  t357 = extract<39:32>(v16521)
  t358 = extract<31:24>(v16521)
  t359 = extract<23:16>(v16521)
  t360 = extract<15:8>(v16521)
  t361 = extract<63:56>(v16784)
  t362 = extract<55:48>(v16784)
  t363 = extract<47:40>(v16784)
  t364 = extract<39:32>(v16784)
  t365 = extract<31:24>(v16784)
  t366 = extract<23:16>(v16784)
  t367 = extract<15:8>(v16784)
  t368 = extract<63:56>(v17151)
  t369 = extract<55:48>(v17151)
  t370 = extract<47:40>(v17151)
  t371 = extract<39:32>(v17151)
  t372 = extract<31:24>(v17151)
  t373 = extract<23:16>(v17151)
  t374 = extract<15:8>(v17151)
  t375 = extract<63:56>(v17844)
  t376 = extract<55:48>(v17844)
  t377 = extract<47:40>(v17844)
  t378 = extract<39:32>(v17844)
  t379 = extract<31:24>(v17844)
  t380 = extract<23:16>(v17844)
  t381 = extract<15:8>(v17844)
  t382 = extract<63:56>(v17863)
  t383 = extract<55:48>(v17863)
  t384 = extract<47:40>(v17863)
  t385 = extract<39:32>(v17863)
  t386 = extract<31:24>(v17863)
  t387 = extract<23:16>(v17863)
  t388 = extract<15:8>(v17863)
  t389 = extract<63:56>(v18495)
  t390 = extract<55:48>(v18495)
  t391 = extract<47:40>(v18495)
  t392 = extract<39:32>(v18495)
  t393 = extract<31:24>(v18495)
  t394 = extract<23:16>(v18495)
  t395 = extract<15:8>(v18495)
  t396 = extract<63:56>(v18530)
  t397 = extract<55:48>(v18530)
  t398 = extract<47:40>(v18530)
  t399 = extract<39:32>(v18530)
  t400 = extract<31:24>(v18530)
  t401 = extract<23:16>(v18530)
  t402 = extract<15:8>(v18530)
  t403 = extract<63:56>(v19717)
  t404 = extract<55:48>(v19717)
  t405 = extract<47:40>(v19717)
  t406 = extract<39:32>(v19717)
  t407 = extract<31:24>(v19717)
  t408 = extract<23:16>(v19717)
  t409 = extract<15:8>(v19717)
  t410 = extract<63:56>(v19730)
  t411 = extract<55:48>(v19730)
  t412 = extract<47:40>(v19730)
  t413 = extract<39:32>(v19730)
  t414 = extract<31:24>(v19730)
  t415 = extract<23:16>(v19730)
  t416 = extract<15:8>(v19730)
  t417 = extract<63:56>(v19743)
  t418 = extract<55:48>(v19743)
  t419 = extract<47:40>(v19743)
  t420 = extract<39:32>(v19743)
  t421 = extract<31:24>(v19743)
  t422 = extract<23:16>(v19743)
  t423 = extract<15:8>(v19743)
  t424 = extract<63:56>(v19756)
  t425 = extract<55:48>(v19756)
  t426 = extract<47:40>(v19756)
  t427 = extract<39:32>(v19756)
  t428 = extract<31:24>(v19756)
  t429 = extract<23:16>(v19756)
  t430 = extract<15:8>(v19756)
  t431 = extract<63:56>(v19769)
  t432 = extract<55:48>(v19769)
  t433 = extract<47:40>(v19769)
  t434 = extract<39:32>(v19769)
  t435 = extract<31:24>(v19769)
  t436 = extract<23:16>(v19769)
  t437 = extract<15:8>(v19769)
  t438 = extract<63:56>(v20141)
  t439 = extract<55:48>(v20141)
  t440 = extract<47:40>(v20141)
  t441 = extract<39:32>(v20141)
  t442 = extract<31:24>(v20141)
  t443 = extract<23:16>(v20141)
  t444 = extract<15:8>(v20141)
  t445 = extract<63:56>(v20181)
  t446 = extract<55:48>(v20181)
  t447 = extract<47:40>(v20181)
  t448 = extract<39:32>(v20181)
  t449 = extract<31:24>(v20181)
  t450 = extract<23:16>(v20181)
  t451 = extract<15:8>(v20181)
  t452 = extract<63:56>(v20194)
  t453 = extract<55:48>(v20194)
  t454 = extract<47:40>(v20194)
  t455 = extract<39:32>(v20194)
  t456 = extract<31:24>(v20194)
  t457 = extract<23:16>(v20194)
  t458 = extract<15:8>(v20194)
  t459 = extract<63:56>(v20209)
  t460 = extract<55:48>(v20209)
  t461 = extract<47:40>(v20209)
  t462 = extract<39:32>(v20209)
  t463 = extract<31:24>(v20209)
  t464 = extract<23:16>(v20209)
  t465 = extract<15:8>(v20209)
  t466 = extract<63:56>(v20222)
  t467 = extract<55:48>(v20222)
  t468 = extract<47:40>(v20222)
  t469 = extract<39:32>(v20222)
  t470 = extract<31:24>(v20222)
  t471 = extract<23:16>(v20222)
  t472 = extract<15:8>(v20222)
  t473 = extract<63:56>(v20235)
  t474 = extract<55:48>(v20235)
  t475 = extract<47:40>(v20235)
  t476 = extract<39:32>(v20235)
  t477 = extract<31:24>(v20235)
  t478 = extract<23:16>(v20235)
  t479 = extract<15:8>(v20235)
  t480 = extract<63:32>(v17151)
  t481 = (0x7fdc & v21970)
  t482 = (v21979 + v21979)
  t483 = (v21970 + 0x7fdc)
  t484 = (v21998 - v21987)
  t485 = (v21970 & 0x7fff)
  t486 = (v21998 & 0x7fff)
  t487 = (v22009 & 0x7fff)
  t488 = (v21970 >> 0xf)
  t489 = (v22077 & 0x7fff)
  t490 = extract<31:24>(v22087)
  t491 = extract<23:16>(v22087)
  t492 = extract<15:8>(v22087)
  t493 = (extract<15:0>(v22024) - extract<15:0>(v22039))
  t494 = extract<63:56>(v22075)
  t495 = extract<55:48>(v22075)
  t496 = extract<47:40>(v22075)
  t497 = extract<39:32>(v22075)
  t498 = (v21970 >> 0xe)
  t499 = (0xffff & v22157)
  t500 = (extract<15:0>(v22047) - extract<15:0>(v22039))
  t501 = (v22077 + 0x7fff)
  t502 = (v22224 + extract<31:0>(v22134))
  t503 = (v22233 - extract<31:0>(v22222))
  t504 = (v22244 - v22182)
  t505 = (v22253 << 0xf)
  t506 = (v22264 | v22047)
  t507 = (v22233 & 0x7fff)
  t508 = (v22253 & 0x7fff)
  t509 = (v21970 >> 0x1e)
  t510 = (extract<15:0>(v22087) - extract<15:0>(v22280))
  t511 = extract<31:0>(v22134)
  t512 = (v22358 & 0x7fff)
  t513 = (extract<15:0>(v22367) - 0x1)
  t514 = (v21970 >> 0x1d)
  t515 = (extract<15:0>(v22288) - extract<15:0>(v22280))
  t516 = (v22182 + extract<31:0>(v22222))
  t517 = -(v22460)
  t518 = (v22469 & 0x7fff)
  t519 = (((0x3 + extract<7:0>(v22298)) + (((((~(v22128) & ~(v22132)) == 1) ? 0x1 : 0x0) & ((v22381 == 1) ? 0x1 : 0x0)) | (((~(v22350) & ~(v22354)) == 1) ? 0x1 : 0x0))) - ((((((~(v22216) & ~(v22220)) == 1) ? 0x1 : 0x0) & ((v22483 == 1) ? 0x1 : 0x0)) | (((~(v22452) & ~(v22456)) == 1) ? 0x1 : 0x0)) + (0x7 & extract<7:0>(v22421))))
  t520 = zext<?>(v22533)
  t521 = (v22534 << 0x1e)
  t522 = (v22272 & 0x3fffffff)
  t523 = (v22545 | v22537)
  t524 = (0xfdc & v21970)
  t525 = (v22569 + v22569)
  t526 = (v21970 + 0xfdc)
  t527 = (v22588 - v22577)
  t528 = (v22588 & 0xfff)
  t529 = (v22599 & 0xfff)
  t530 = (v21970 >> 0xc)
  t531 = (0xfdc - extract<15:0>(v22626))
  t532 = (v21970 >> 0xb)
  t533 = (0x1fff & v22712)
  t534 = (extract<15:0>(v22634) - extract<15:0>(v22626))
  t535 = (v22644 + 0xfff)
  t536 = (v22773 + extract<31:0>(v22700))
  t537 = (v22782 & 0xfff)
  t538 = (v22782 - extract<31:0>(v22771))
  t539 = (v22801 - v22737)
  t540 = (0xfff & v22810)
  t541 = (v22810 << 0xc)
  t542 = (v22827 | v22634)
  t543 = extract<31:24>(v22835)
  t544 = extract<23:16>(v22835)
  t545 = extract<15:8>(v22835)
  t546 = (v21970 >> 0x18)
  t547 = (v22644 + extract<31:0>(v22700))
  t548 = (v22897 & 0xfff)
  t549 = (0xfff - extract<15:0>(v22793))
  t550 = (v21970 >> 0x17)
  t551 = (extract<15:0>(v22819) - extract<15:0>(v22793))
  t552 = (v22737 + extract<31:0>(v22771))
  t553 = -(v22995)
  t554 = (v23004 & 0xfff)
  t555 = (((0xff + extract<7:0>(v22854)) + ((((~(v22924) & ~(v22928)) == 1) ? 0x1 : 0x0) | ((((~(v22694) & ~(v22698)) == 1) ? 0x1 : 0x0) & ((v22911 == 1) ? 0x1 : 0x0)))) - ((((((~(v22763) & ~(v22767)) == 1) ? 0x1 : 0x0) & ((v23018 == 1) ? 0x1 : 0x0)) | (((~(v22987) & ~(v22991)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v22970)))
  t556 = zext<?>(v23068)
  t557 = (v23069 << 0x18)
  t558 = (v22835 & 0xffffff)
  t559 = (v23084 | v23072)
  t560 = (v23092 - v22553)
  t561 = extract<31:24>(v22553)
  t562 = extract<23:16>(v22553)
  t563 = extract<15:8>(v22553)
  t564 = extract<31:0>(v23545)
  t565 = (v23644 - v23619)
  t566 = extract<63:56>(v23644)
  t567 = extract<55:48>(v23644)
  t568 = extract<47:40>(v23644)
  t569 = extract<39:32>(v23644)
  t570 = extract<31:24>(v23644)
  t571 = extract<23:16>(v23644)
  t572 = extract<15:8>(v23644)
  t573 = (((~(v23660) & ~(v23664)) == 1) ? 0x1 : 0x0)
  t574 = extract<31:0>(v23677)
  t575 = (v23619 - v23612)
  t576 = (extract<31:0>(v23545) + zext<?>(v23688))
  t577 = (v23696 - v23628)
  t578 = extract<63:56>(v23706)
  t579 = extract<55:48>(v23706)
  t580 = extract<47:40>(v23706)
  t581 = extract<39:32>(v23706)
  t582 = extract<31:24>(v23705)
  t583 = extract<23:16>(v23705)
  t584 = extract<15:8>(v23705)
  t585 = ((v23705 + 0xffffffff) + 0x1)
  t586 = (v23742 - v23644)
  t587 = (v23733 + zext<?>(v23751))
  t588 = (v23757 - extract<31:0>(v23677))
  t589 = extract<63:56>(v24014)
  t590 = extract<55:48>(v24014)
  t591 = extract<47:40>(v24014)
  t592 = extract<39:32>(v24014)
  t593 = extract<31:24>(v24014)
  t594 = extract<23:16>(v24014)
  t595 = extract<15:8>(v24014)
  t596 = (v23766 >> 0x17)
  t597 = (v24052 & 0x1)
  t598 = extract<31:24>(v24060)
  t599 = extract<23:16>(v24060)
  t600 = extract<15:8>(v24060)
  t601 = ((v24098 == 1) ? 0x1 : 0x0)
  t602 = extract<31:0>(v24100)
  t603 = (extract<7:0>(v24060) ^ 0x1)
  t604 = zext<?>(v24125)
  t605 = (v24126 & extract<31:0>(v24123))
  t606 = extract<63:56>(v24130)
  t607 = extract<55:48>(v24130)
  t608 = extract<47:40>(v24130)
  t609 = extract<39:32>(v24130)
  t610 = extract<31:24>(v24129)
  t611 = extract<23:16>(v24129)
  t612 = extract<15:8>(v24129)
  t613 = extract<63:56>(v24152)
  t614 = extract<55:48>(v24152)
  t615 = extract<47:40>(v24152)
  t616 = extract<39:32>(v24152)
  t617 = extract<31:24>(v24152)
  t618 = extract<23:16>(v24152)
  t619 = extract<15:8>(v24152)
  t620 = extract<63:56>(v24181)
  t621 = extract<55:48>(v24181)
  t622 = extract<47:40>(v24181)
  t623 = extract<39:32>(v24181)
  t624 = extract<31:24>(v24181)
  t625 = extract<23:16>(v24181)
  t626 = extract<15:8>(v24181)
  t627 = extract<63:56>(v24218)
  t628 = extract<55:48>(v24218)
  t629 = extract<47:40>(v24218)
  t630 = extract<39:32>(v24218)
  t631 = extract<31:24>(v24218)
  t632 = extract<23:16>(v24218)
  t633 = extract<15:8>(v24218)
  t634 = extract<31:0>(v24334)
  t635 = (v24341 & 0xffffff)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816a6c3b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18040ca41: mov rbp, rsp
    rbp = v2783;

    // 0x18040ca4b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18040ca56: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x18040ca7d: mov rsi, rdx
    rsi = v2846;

    // 0x18040caa8: imul rcx, rsi
    rcx = v2891;

    // 0x18040cabf: mov r8, rsi
    r8 = v2920;

    // 0x18040cac6: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18040cae3: mov rdx, rsi
    rdx = v2939;

    // 0x18040cb14: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18040cb27: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18040cb33: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18040cb42: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18040cb51: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18040cb60: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18040cb6f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x18040cb8d: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x18040cbaa: mov rsi, r12
    rsi = v3166;

    // 0x18040cbad: xor rsi, rdx
    rsi = v3168;

    // 0x18040cbb4: mov rcx, rsi
    rcx = v3179;

    // 0x18040cbbb: mov rax, rsi
    rax = v3179;

    // 0x18040cbcf: mov r8, r12
    r8 = v3166;

    // 0x18040cbd2: xor r8, rdi
    r8 = v3208;

    // 0x18040cbd9: mov rcx, r8
    rcx = v3219;

    // 0x18040cbe0: mov r9, r8
    r9 = v3219;

    // 0x18040cc12: mov rdx, r12
    rdx = v3166;

    // 0x18040cc15: xor rdx, rax
    rdx = v3286;

    // 0x18040cc1c: mov rcx, rdx
    rcx = v3297;

    // 0x18040cc23: mov rsi, rdx
    rsi = v3297;

    // 0x18040cc37: mov r10, r9
    r10 = v3266;

    // 0x18040cc6a: or rcx, rdi
    rcx = v3279;

    // 0x18040cc82: mov r8, r12
    r8 = v3166;

    // 0x18040cc85: xor r8, rdi
    r8 = v3412;

    // 0x18040cc8c: mov rcx, r8
    rcx = v3423;

    // 0x18040cc93: mov r9, r8
    r9 = v3423;

    // 0x18040cce9: mov r11, r12
    r11 = v3166;

    // 0x18040ccec: xor r11, r10
    r11 = v3520;

    // 0x18040ccf3: mov rcx, r11
    rcx = v3531;

    // 0x18040ccfa: mov r8, r11
    r8 = v3531;

    // 0x18040cd22: mov r10, r12
    r10 = v3166;

    // 0x18040cd25: xor r10, r9
    r10 = v3581;

    // 0x18040cd2c: mov rcx, r10
    rcx = v3592;

    // 0x18040cd33: mov rdx, r10
    rdx = v3592;

    // 0x18040cd3a: shr rdx, cl
    rdx = v3607;

    // 0x18040cd51: mov r10, r12
    r10 = v3166;

    // 0x18040cd54: xor r10, r9
    r10 = v3639;

    // 0x18040cd5b: mov rcx, r10
    rcx = v3650;

    // 0x18040cd62: mov r11, r10
    r11 = v3650;

    // 0x18040cda1: imul r9, r15
    r9 = v3728;

    // 0x18040cda7: or r8, rcx
    r8 = v3681;

    // 0x18040cdb7: mov r10, r12
    r10 = v3166;

    // 0x18040cdba: xor r10, r8
    r10 = v3756;

    // 0x18040cdc1: mov rcx, r10
    rcx = v3767;

    // 0x18040cdc8: mov r11, r10
    r11 = v3767;

    // 0x18040cdf3: imul rdi, rcx
    rdi = v3562;

    // 0x18040cdf7: mov r10, rcx
    r10 = v3828;

    // 0x18040ce1d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2846;

    // 0x18040ce25: sub rax, r8
    rax = v3885;

    // 0x18040ce28: add r8, r14
    r8 = v3851;

    // 0x18040ce2b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2920;

    // 0x18040ce33: add r8, rax
    r8 = v3907;

    // 0x18040ce4a: mov rcx, r9
    rcx = v3938;

    // 0x18040ce5d: mov r11, r10
    r11 = v3839;

    // 0x18040ce60: imul rdx, r10
    rdx = v3952;

    // 0x18040ce8f: imul rsi, r15
    rsi = v3995;

    // 0x18040cea9: mov r14, rdi
    r14 = v3893;

    // 0x18040ceb0: sub rdx, rax
    rdx = v4035;

    // 0x18040ceb3: add rax, rcx
    rax = v4001;

    // 0x18040ceba: mov rdi, rbx
    rdi = v3915;

    // 0x18040cebd: add rax, rdx
    rax = v4057;

    // 0x18040ced4: mov rbx, r9
    rbx = v3938;

    // 0x18040ced7: mov rcx, r9
    rcx = v3938;

    // 0x18040ceea: imul rsi, r11
    rsi = v4113;

    // 0x18040cf18: imul r9, r15
    r9 = v4154;

    // 0x18040cf2f: sub rsi, rdx
    rsi = v4198;

    // 0x18040cf32: add rdx, rcx
    rdx = v4166;

    // 0x18040cf39: add rdx, rsi
    rdx = v4218;

    // 0x18040cf4d: mov rcx, rbx
    rcx = v4099;

    // 0x18040cf60: imul rsi, r11
    rsi = v4270;

    // 0x18040cf8f: imul r9, r15
    r9 = v4311;

    // 0x18040cfa6: sub rsi, rdx
    rsi = v4349;

    // 0x18040cfa9: add rdx, rcx
    rdx = v4317;

    // 0x18040cfb0: add rdx, rsi
    rdx = v4369;

    // 0x18040cfc4: mov rcx, rbx
    rcx = v4099;

    // 0x18040cfd7: imul rsi, r11
    rsi = v4421;

    // 0x18040d006: imul r9, r15
    r9 = v4462;

    // 0x18040d01d: sub rsi, rdx
    rsi = v4500;

    // 0x18040d020: add rdx, rcx
    rdx = v4468;

    // 0x18040d027: add rdx, rsi
    rdx = v4520;

    // 0x18040d03b: mov rcx, rbx
    rcx = v4099;

    // 0x18040d04e: imul rsi, r11
    rsi = v4572;

    // 0x18040d07d: imul r9, r15
    r9 = v4613;

    // 0x18040d094: sub rsi, rdx
    rsi = v4651;

    // 0x18040d097: add rdx, rcx
    rdx = v4619;

    // 0x18040d09e: add rdx, rsi
    rdx = v4671;

    // 0x18040d0a5: mov rax, rbx
    rax = v4099;

    // 0x18040d0a8: sub rax, r12
    rax = v4702;

    // 0x18040d0ab: mov rcx, r15
    rcx = v3494;

    // 0x18040d0ae: imul rcx, rax
    rcx = v4704;

    // 0x18040d0b2: imul rax, r11
    rax = v4704;

    // 0x18040d0b6: mov rbx, r11
    rbx = v3960;

    // 0x18040d0bc: mov rsi, r10
    rsi = v4025;

    // 0x18040d0bf: sub rsi, r12
    rsi = v4732;

    // 0x18040d0c5: add rcx, r12
    rcx = v4714;

    // 0x18040d0cc: add rcx, rax
    rcx = v4750;

    // 0x18040d0d6: sub rsi, rax
    rsi = v4742;

    // 0x18040d0d9: mov r10, rsi
    r10 = v4781;

    // 0x18040d113: imul rsi, r14
    rsi = v4819;

    // 0x18040d12c: mov r10, rdi
    r10 = v4069;

    // 0x18040d134: mov r14, r12
    r14 = v3166;

    // 0x18040d143: mov r11, r12
    r11 = v3166;

    // 0x18040d17f: or rax, rcx
    rax = v4892;

    // 0x18040d184: mov r8, r12
    r8 = v3166;

    // 0x18040d1ba: or rax, rcx
    rax = v5051;

    // 0x18040d1c7: mov rsi, rcx
    rsi = v5067;

    // 0x18040d1ce: imul rsi, r15
    rsi = v5075;

    // 0x18040d1e6: imul rcx, rbx
    rcx = v5067;

    // 0x18040d1f0: mov r12, qword ptr [rbp - 0x70]
    r12 = v2846;

    // 0x18040d1f8: add rax, rcx
    rax = v5102;

    // 0x18040d202: sub r9, rcx
    r9 = v5133;

    // 0x18040d25d: or rax, rcx
    rax = v5264;

    // 0x18040d27d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4071;

    // 0x18040d29b: or rax, rcx
    rax = v5358;

    // 0x18040d2a8: mov rsi, rcx
    rsi = v5374;

    // 0x18040d2ab: imul rsi, r15
    rsi = v5382;

    // 0x18040d2bc: imul rcx, rbx
    rcx = v5374;

    // 0x18040d2ca: add rax, rcx
    rax = v5398;

    // 0x18040d2d4: sub r9, rcx
    r9 = v5418;

    // 0x18040d2d7: mov r12, rdi
    r12 = v5345;

    // 0x18040d2dd: mov r8, qword ptr [rbp - 0x148]
    r8 = v4957;

    // 0x18040d2f2: mov rsi, r8
    rsi = v5461;

    // 0x18040d2fa: mov r8, rcx
    r8 = v5481;

    // 0x18040d306: mov rbx, rax
    rbx = v5507;

    // 0x18040d30d: mov rax, rsi
    rax = v5483;

    // 0x18040d323: mov rdx, rax
    rdx = v5527;

    // 0x18040d35a: mov r15, rcx
    r15 = v5481;

    // 0x18040d492: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4230;

    // 0x18040d4b6: mov r8, qword ptr [rbp - 0x70]
    r8 = v2846;

    // 0x18040d4c5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3166;

    // 0x18040d4df: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4901;

    // 0x18040d4e5: mov rsi, rdx
    rsi = v6180;

    // 0x18040d4ec: or rax, rsi
    rax = v6154;

    // 0x18040d514: or rax, rsi
    rax = v6244;

    // 0x18040d521: mov rdx, rcx
    rdx = v6260;

    // 0x18040d524: imul rdx, qword ptr [rbp - 0x78]
    rdx = v6268;

    // 0x18040d536: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v6260;

    // 0x18040d548: add rax, rcx
    rax = v6284;

    // 0x18040d552: sub rsi, rcx
    rsi = v6304;

    // 0x18040d555: mov rcx, r9
    rcx = v6148;

    // 0x18040d5ed: mov rsi, rdi
    rsi = v6081;

    // 0x18040d651: mov rax, qword ptr [rbp - 0xa0]
    rax = v3166;

    // 0x18040d6c0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6081;

    // 0x18040d6ce: mov rsi, rcx
    rsi = v6881;

    // 0x18040d6e5: mov r8, r11
    r8 = v6912;

    // 0x18040d74b: mov r9, rcx
    r9 = v7077;

    // 0x18040d74e: mov rax, rbx
    rax = v6877;

    // 0x18040d837: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6081;

    // 0x18040d88c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6912;

    // 0x18040d8a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4381;

    // 0x18040d8ba: mov r8, qword ptr [rbp - 0x28]
    r8 = v4532;

    // 0x18040d8d0: mov r9, qword ptr [rbp - 0x70]
    r9 = v2846;

    // 0x18040d8df: mov rax, qword ptr [rbp - 0xa0]
    rax = v3166;

    // 0x18040d8f8: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4901;

    // 0x18040d8fe: mov rsi, rdx
    rsi = v7668;

    // 0x18040d905: or rax, rsi
    rax = v7642;

    // 0x18040d92d: or rax, rsi
    rax = v7732;

    // 0x18040d93a: mov rdx, rcx
    rdx = v7748;

    // 0x18040d93d: imul rdx, qword ptr [rbp - 0x78]
    rdx = v7756;

    // 0x18040d94f: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v7748;

    // 0x18040d961: add rax, rcx
    rax = v7772;

    // 0x18040d96b: sub rsi, rcx
    rsi = v7792;

    // 0x18040d96e: mov rax, rsi
    rax = v7823;

    // 0x18040d988: mov rbx, rcx
    rbx = v7864;

    // 0x18040d995: mov r11, rcx
    r11 = v7886;

    // 0x18040d9b2: mov r13, rdi
    r13 = v7924;

    // 0x18040d9ea: mov rax, r9
    rax = v7850;

    // 0x18040db1e: mov r9, qword ptr [rbp - 0x70]
    r9 = v2846;

    // 0x18040db2d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3166;

    // 0x18040db43: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4901;

    // 0x18040db50: or rax, rcx
    rax = v8500;

    // 0x18040db5b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5006;

    // 0x18040db70: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4683;

    // 0x18040db8b: or rax, rcx
    rax = v8583;

    // 0x18040db98: mov rdx, rcx
    rdx = v8599;

    // 0x18040db9b: imul rdx, qword ptr [rbp - 0x78]
    rdx = v8607;

    // 0x18040dbad: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v8599;

    // 0x18040dbbf: add rax, rcx
    rax = v8623;

    // 0x18040dbc9: sub rsi, rcx
    rsi = v8643;

    // 0x18040dbcc: mov r13, qword ptr [rbp - 0x160]
    r13 = v2818;

    // 0x18040dbe0: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3007;

    // 0x18040dbf4: mov r10, rdi
    r10 = v8570;

    // 0x18040dc03: mov r11, rdi
    r11 = v8746;

    // 0x18040dc13: mov r9, rax
    r9 = v8769;

    // 0x18040dc1b: mov rdx, rax
    rdx = v8780;

    // 0x18040dc2e: mov rdi, rcx
    rdi = v8710;

    // 0x18040dc4c: mov r15, r9
    r15 = v8776;

    // 0x18040dcdd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v2935;

    // 0x18040dd1f: mov r11, r8
    r11 = v9156;

    // 0x18040dd2e: mov r9, rsi
    r9 = v9179;

    // 0x18040ddf5: mov r14, qword ptr [rbp - 0x70]
    r14 = v2846;

    // 0x18040de13: mov r10, qword ptr [rbp - 0x58]
    r10 = v4901;

    // 0x18040de25: or rcx, rax
    rcx = v9505;

    // 0x18040de2e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5006;

    // 0x18040de4f: or rcx, rsi
    rcx = v9586;

    // 0x18040de59: mov rsi, r11
    rsi = v9600;

    // 0x18040de5f: mov r9, qword ptr [rbp - 0x78]
    r9 = v3494;

    // 0x18040de63: imul rsi, r9
    rsi = v9604;

    // 0x18040de6a: mov r8, rsi
    r8 = v9618;

    // 0x18040de79: mov rcx, r10
    rcx = v9645;

    // 0x18040de80: or rcx, rax
    rcx = v9505;

    // 0x18040de9a: or rcx, rax
    rcx = v9707;

    // 0x18040de9d: mov rax, r11
    rax = v9600;

    // 0x18040dea3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4722;

    // 0x18040deaa: imul rax, rdi
    rax = v9723;

    // 0x18040dec2: add r8, rcx
    r8 = v9626;

    // 0x18040decc: sub rax, rcx
    rax = v9759;

    // 0x18040df0d: imul rsi, r14
    rsi = v9833;

    // 0x18040df1b: mov r8, rdx
    r8 = v9071;

    // 0x18040df1e: mov rsi, r11
    rsi = v9600;

    // 0x18040df31: mov rcx, rsi
    rcx = v9878;

    // 0x18040df34: mov rdx, rsi
    rdx = v9878;

    // 0x18040df4e: imul rsi, rdi
    rsi = v9920;

    // 0x18040df7d: imul rdi, r9
    rdi = v9961;

    // 0x18040df98: sub rsi, rcx
    rsi = v9999;

    // 0x18040df9e: add r10, rcx
    r10 = v10019;

    // 0x18040dfa6: add r10, rsi
    r10 = v10027;

    // 0x18040dfb0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4957;

    // 0x18040dfb7: mov r8, qword ptr [rbp - 0x60]
    r8 = v6081;

    // 0x18040dfbf: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5457;

    // 0x18040dfca: mov r14, qword ptr [rbp - 0x68]
    r14 = v8733;

    // 0x18040dfce: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7573;

    // 0x18040e029: mov r11, qword ptr [rbp - 0x138]
    r11 = v7559;

    // 0x18040e033: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6431;

    // 0x18040e040: mov r12, qword ptr [rbp - 0x80]
    r12 = v8710;

    // 0x18040e076: mov r9, rdx
    r9 = v10233;

    // 0x18040e0b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7864;

    // 0x18040e0c3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5529;

    // 0x18040e0d3: mov rdx, r15
    rdx = v8858;

    // 0x18040e0d8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9786;

    // 0x18040e102: mov rdi, qword ptr [rbp - 0x178]
    rdi = v10168;

    // 0x18040e115: mov r15, qword ptr [rbp - 0x50]
    r15 = v10265;

    // 0x18040e123: mov r15, qword ptr [rbp - 0x88]
    r15 = v10324;

    // 0x18040e16c: mov rax, qword ptr [rbp - 0x100]
    rax = v6881;

    // 0x18040e195: mov rax, qword ptr [rbp - 0x18]
    rax = v7886;

    // 0x18040e1a1: mov rax, r13
    rax = v10607;

    // 0x18040e1b1: mov rcx, rax
    rcx = v10882;

    // 0x18040e1cf: mov rdx, rdi
    rdx = v10625;

    // 0x18040e1d9: mov r12, qword ptr [rbp - 0x20]
    r12 = v10542;

    // 0x18040e1f4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10643;

    // 0x18040e212: mov rax, qword ptr [rbp - 0xb0]
    rax = v6633;

    // 0x18040e222: mov r10, rdx
    r10 = v10956;

    // 0x18040e253: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10675;

    // 0x18040e2b9: mov r9, qword ptr [rbp - 0x48]
    r9 = v10705;

    // 0x18040e2d2: mov r13, r9
    r13 = v11301;

    // 0x18040e2df: mov rdi, qword ptr [rbp - 0x210]
    rdi = v10835;

    // 0x18040e2f8: mov r9, qword ptr [rbp - 0x208]
    r9 = v11009;

    // 0x18040e336: mov r15, qword ptr [rbp - 0x218]
    r15 = v8780;

    // 0x18040e34e: mov r8, qword ptr [rbp - 0x18]
    r8 = v10856;

    // 0x18040e38a: mov r13, qword ptr [rbp - 0x48]
    r13 = v11487;

    // 0x18040e39c: mov rcx, r8
    rcx = v11529;

    // 0x18040e3d9: mov r15, rcx
    r15 = v11769;

    // 0x18040e3dc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10751;

    // 0x18040e43b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10500;

    // 0x18040e469: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8733;

    // 0x18040e46d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6081;

    // 0x18040e474: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5481;

    // 0x18040e47d: mov r14, qword ptr [rbp - 0x220]
    r14 = v7850;

    // 0x18040e497: mov r8, qword ptr [rbp - 0x158]
    r8 = v7573;

    // 0x18040e4b7: mov r11, qword ptr [rbp - 0x148]
    r11 = v4957;

    // 0x18040e4d7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7559;

    // 0x18040e4fe: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7085;

    // 0x18040e505: mov r11, r14
    r11 = v12074;

    // 0x18040e52c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9113;

    // 0x18040e576: mov rdx, r15
    rdx = v12023;

    // 0x18040e5a6: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12190;

    // 0x18040e5e9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7924;

    // 0x18040e5f3: mov rax, qword ptr [rbp - 0x100]
    rax = v6881;

    // 0x18040e5fa: mov r9, qword ptr [rbp - 0x90]
    r9 = v8802;

    // 0x18040e610: mov r10, rdx
    r10 = v12727;

    // 0x18040e63c: mov rax, qword ptr [rbp - 0xf0]
    rax = v9179;

    // 0x18040e69e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12551;

    // 0x18040e6fb: mov r8, qword ptr [rbp - 0x150]
    r8 = v12581;

    // 0x18040e70c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v6881;

    // 0x18040e719: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8802;

    // 0x18040e780: mov rdi, qword ptr [rbp - 0x128]
    rdi = v12611;

    // 0x18040e792: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12727;

    // 0x18040e7ba: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v12972;

    // 0x18040e81b: mov rcx, rbx
    rcx = v13394;

    // 0x18040e897: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12655;

    // 0x18040e8f1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12441;

    // 0x18040e914: mov rsi, rdx
    rsi = v13909;

    // 0x18040e91d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12471;

    // 0x18040e921: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11962;

    // 0x18040e94c: mov r13, qword ptr [rbp - 0x160]
    r13 = v2818;

    // 0x18040e970: mov rsi, qword ptr [rbp - 0x228]
    rsi = v9878;

    // 0x18040e97e: mov rdi, rsi
    rdi = v14045;

    // 0x18040e98e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4722;

    // 0x18040e995: imul rsi, r14
    rsi = v14057;

    // 0x18040e9a6: mov r10, qword ptr [rbp - 0x78]
    r10 = v3494;

    // 0x18040e9aa: imul rcx, r10
    rcx = v14043;

    // 0x18040e9c1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2846;

    // 0x18040e9c9: sub rdx, rdi
    rdx = v14119;

    // 0x18040e9d3: add r8, rdi
    r8 = v14141;

    // 0x18040e9e5: mov r12, qword ptr [rbp - 0x158]
    r12 = v7573;

    // 0x18040e9ec: mov rdi, r12
    rdi = v14163;

    // 0x18040e9ef: xor rdi, rsi
    rdi = v14161;

    // 0x18040e9f6: mov rcx, rdi
    rcx = v14174;

    // 0x18040e9fd: mov rax, rdi
    rax = v14174;

    // 0x18040ea07: add r8, rdx
    r8 = v14149;

    // 0x18040ea1f: mov rsi, r12
    rsi = v14163;

    // 0x18040ea22: xor rsi, rdx
    rsi = v14233;

    // 0x18040ea29: mov rcx, rsi
    rcx = v14244;

    // 0x18040ea30: mov rdi, rsi
    rdi = v14244;

    // 0x18040ea5b: mov r8, r12
    r8 = v14163;

    // 0x18040ea5e: xor r8, rdi
    r8 = v14301;

    // 0x18040ea65: mov rcx, r8
    rcx = v14312;

    // 0x18040ea6c: mov rsi, r8
    rsi = v14312;

    // 0x18040ea8a: mov r8, r12
    r8 = v14163;

    // 0x18040ea8d: xor r8, rdi
    r8 = v14359;

    // 0x18040ea94: mov rcx, r8
    rcx = v14370;

    // 0x18040ea9b: mov r9, r8
    r9 = v14370;

    // 0x18040eb14: mov r9, r12
    r9 = v14163;

    // 0x18040eb17: xor r9, rdi
    r9 = v14526;

    // 0x18040eb1e: mov rcx, r9
    rcx = v14537;

    // 0x18040eb25: mov r8, r9
    r8 = v14537;

    // 0x18040eb57: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3166;

    // 0x18040eb5e: mov rdi, r9
    rdi = v14605;

    // 0x18040eb61: xor rdi, rax
    rdi = v14603;

    // 0x18040eb68: mov rcx, rdi
    rcx = v14616;

    // 0x18040eb6f: mov r8, rdi
    r8 = v14616;

    // 0x18040eb92: sub r8, rdx
    r8 = v14674;

    // 0x18040eba6: add rax, rdx
    rax = v14681;

    // 0x18040ebb3: mov rsi, r9
    rsi = v14605;

    // 0x18040ebb6: xor rsi, rdx
    rsi = v14715;

    // 0x18040ebbd: mov rcx, rsi
    rcx = v14726;

    // 0x18040ebc4: mov rdi, rsi
    rdi = v14726;

    // 0x18040ebf9: sub rdx, rax
    rdx = v14804;

    // 0x18040ebfc: imul rdx, rcx
    rdx = v14806;

    // 0x18040ec00: sub rdi, rax
    rdi = v14766;

    // 0x18040ec10: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v3114;

    // 0x18040ec17: mov r10, r11
    r10 = v14836;

    // 0x18040ec1a: xor r10, r9
    r10 = v14834;

    // 0x18040ec21: mov rcx, r10
    rcx = v14847;

    // 0x18040ec28: mov rsi, r10
    rsi = v14847;

    // 0x18040ec50: mov r9, r11
    r9 = v14836;

    // 0x18040ec53: xor r9, rdi
    r9 = v14897;

    // 0x18040ec5a: mov rcx, r9
    rcx = v14908;

    // 0x18040ec61: mov r10, r9
    r10 = v14908;

    // 0x18040ec72: mov rcx, r14
    rcx = v14065;

    // 0x18040eca2: mov r10, r11
    r10 = v14836;

    // 0x18040eca5: mov r14, r11
    r14 = v14836;

    // 0x18040eca8: xor r10, r9
    r10 = v14998;

    // 0x18040ecaf: mov rcx, r10
    rcx = v15011;

    // 0x18040ecb6: mov r11, r10
    r11 = v15011;

    // 0x18040ece8: mov r10, r14
    r10 = v15002;

    // 0x18040eceb: mov r12, r14
    r12 = v15002;

    // 0x18040ecee: xor r10, r9
    r10 = v15084;

    // 0x18040ecf5: mov rcx, r10
    rcx = v15097;

    // 0x18040ecfc: mov r11, r10
    r11 = v15097;

    // 0x18040ed06: mov rcx, qword ptr [rbp - 0x280]
    rcx = v4762;

    // 0x18040ed0d: mov r14, qword ptr [rbp - 0x278]
    r14 = v4841;

    // 0x18040ed14: mov r15, qword ptr [rbp - 0x270]
    r15 = v4860;

    // 0x18040ed42: mov r10, rcx
    r10 = v15182;

    // 0x18040ed53: mov r9, r12
    r9 = v15088;

    // 0x18040ed56: xor r9, rdi
    r9 = v15202;

    // 0x18040ed5d: mov rcx, r9
    rcx = v15213;

    // 0x18040ed64: mov r11, r9
    r11 = v15213;

    // 0x18040ed7f: mov rcx, r11
    rcx = v15253;

    // 0x18040ed82: sub rcx, rax
    rcx = v15271;

    // 0x18040ed88: sub rcx, r8
    rcx = v15281;

    // 0x18040ed9c: lea r15, [rdx + r8]
    r15 = v14814;

    // 0x18040eda0: lea r9, [r15 + rax]
    r9 = v15311;

    // 0x18040eda4: add r9, r11
    r9 = v15313;

    // 0x18040edb1: mov r12, qword ptr [rbp - 0x320]
    r12 = v3127;

    // 0x18040edb8: mov rbx, r12
    rbx = v15325;

    // 0x18040edbb: xor rbx, r10
    rbx = t1;

    // 0x18040edbe: imul rbx, r10
    rbx = t2;

    // 0x18040edc2: mov rcx, rbx
    rcx = v15336;

    // 0x18040edc5: shr rcx, 0x3c
    rcx = t3;

    // 0x18040edc9: mov rdi, rbx
    rdi = v15336;

    // 0x18040edcc: shr rdi, 0x20
    rdi = t4;

    // 0x18040edd0: shr rdi, cl
    rdi = t5;

    // 0x18040ede0: xor rdi, rbx
    rdi = t6;

    // 0x18040ede3: imul rdi, r10
    rdi = t7;

    // 0x18040edf1: mov rbx, r12
    rbx = v15325;

    // 0x18040edf4: xor rbx, r10
    rbx = t8;

    // 0x18040edf7: imul rbx, r10
    rbx = t9;

    // 0x18040edfb: mov rcx, rbx
    rcx = v15397;

    // 0x18040edfe: shr rcx, 0x3c
    rcx = t10;

    // 0x18040ee02: mov r9, rbx
    r9 = v15397;

    // 0x18040ee05: shr r9, 0x20
    r9 = t11;

    // 0x18040ee09: shr r9, cl
    r9 = t12;

    // 0x18040ee0c: xor r9, rbx
    r9 = t13;

    // 0x18040ee0f: imul r9, r10
    r9 = t14;

    // 0x18040ee13: xor r9, rdi
    r9 = t15;

    // 0x18040ee20: mov rbx, r12
    rbx = v15325;

    // 0x18040ee23: xor rbx, r10
    rbx = t16;

    // 0x18040ee26: imul rbx, r10
    rbx = t17;

    // 0x18040ee2a: mov rcx, rbx
    rcx = v15455;

    // 0x18040ee2d: shr rcx, 0x3c
    rcx = t18;

    // 0x18040ee31: mov r14, rbx
    r14 = v15455;

    // 0x18040ee34: shr r14, 0x20
    r14 = t19;

    // 0x18040ee38: shr r14, cl
    r14 = t20;

    // 0x18040ee45: xor rcx, r9
    rcx = t21;

    // 0x18040ee48: xor r14, rbx
    r14 = t22;

    // 0x18040ee4b: imul r14, r10
    r14 = t23;

    // 0x18040ee4f: xor r14, rdi
    r14 = t24;

    // 0x18040ee5c: xor r9, r14
    r9 = t25;

    // 0x18040ee62: mov r13, qword ptr [rbp - 0x30]
    r13 = v2920;

    // 0x18040ee75: or r9, rcx
    r9 = t26;

    // 0x18040ee78: sete bl
    rbx = t27;

    // 0x18040ee85: mov r10, r12
    r10 = v15325;

    // 0x18040ee88: xor r10, r9
    r10 = t28;

    // 0x18040ee8b: imul r10, r9
    r10 = t29;

    // 0x18040ee8f: mov rcx, r10
    rcx = v15568;

    // 0x18040ee92: shr rcx, 0x3c
    rcx = t30;

    // 0x18040ee96: mov r14, r10
    r14 = v15568;

    // 0x18040ee99: shr r14, 0x20
    r14 = t31;

    // 0x18040ee9d: shr r14, cl
    r14 = t32;

    // 0x18040eea3: xor r14, r10
    r14 = t33;

    // 0x18040eea6: imul r14, r9
    r14 = t34;

    // 0x18040eeaa: xor r14, rdi
    r14 = t35;

    // 0x18040eebd: sete r9b
    r9 = t36;

    // 0x18040eec1: mov r13, r9
    r13 = v15639;

    // 0x18040eece: mov r14, r12
    r14 = v15325;

    // 0x18040eed1: xor r14, r9
    r14 = t37;

    // 0x18040eed4: imul r14, r9
    r14 = t38;

    // 0x18040eed8: mov rcx, r14
    rcx = v15654;

    // 0x18040eedb: shr rcx, 0x3c
    rcx = t39;

    // 0x18040eedf: mov r10, r14
    r10 = v15654;

    // 0x18040eee2: shr r10, 0x20
    r10 = t40;

    // 0x18040eee6: shr r10, cl
    r10 = t41;

    // 0x18040eef3: xor r10, r14
    r10 = t42;

    // 0x18040eef6: imul r10, r9
    r10 = t43;

    // 0x18040eefa: xor r10, rdi
    r10 = t44;

    // 0x18040eefd: sub r10, rax
    r10 = v15714;

    // 0x18040ef00: sub r10, rdx
    r10 = t45;

    // 0x18040ef03: sub r10, r8
    r10 = v15729;

    // 0x18040ef06: sub r10, r11
    r10 = v15737;

    // 0x18040ef09: sub r10, rsi
    r10 = v15745;

    // 0x18040ef16: add rcx, r10
    rcx = t46;

    // 0x18040ef19: add rax, qword ptr [rbp - 0x200]
    rax = v2805;

    // 0x18040ef23: add rax, r11
    rax = v15779;

    // 0x18040ef26: add rax, rsi
    rax = v15787;

    // 0x18040ef3a: add rdx, rcx
    rdx = v15805;

    // 0x18040ef44: mov r12, qword ptr [rbp - 0x60]
    r12 = v6081;

    // 0x18040efd3: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v5202;

    // 0x18040efda: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v5245;

    // 0x18040f04a: mov r11, qword ptr [rbp - 0x300]
    r11 = v5147;

    // 0x18040f051: mov rbx, qword ptr [rbp - 0x2f8]
    rbx = v5174;

    // 0x18040f08e: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v5848;

    // 0x18040f095: mov r10, qword ptr [rbp - 0x290]
    r10 = v6133;

    // 0x18040f0a8: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v5430;

    // 0x18040f0af: mov r11, qword ptr [rbp - 0x2c8]
    r11 = v5613;

    // 0x18040f0e3: or rax, rsi
    rax = v16441;

    // 0x18040f0e6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15531;

    // 0x18040f0ea: or rdx, qword ptr [rbp - 0x98]
    rdx = v14786;

    // 0x18040f0f1: or rdx, qword ptr [rbp - 0x70]
    rdx = v16457;

    // 0x18040f0f5: or rdx, qword ptr [rbp - 0x30]
    rdx = v16464;

    // 0x18040f100: mov rcx, rdx
    rcx = v16478;

    // 0x18040f103: mov r13, rdx
    r13 = v16478;

    // 0x18040f106: mov r15, qword ptr [rbp - 0x78]
    r15 = v3494;

    // 0x18040f10a: or rcx, r15
    rcx = v16485;

    // 0x18040f10d: mov r14, qword ptr [rbp - 0x18]
    r14 = v14645;

    // 0x18040f111: or rcx, r14
    rcx = v16491;

    // 0x18040f114: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3037;

    // 0x18040f11b: sub rdx, rax
    rdx = t47;

    // 0x18040f11e: imul rdx, rcx
    rdx = v16509;

    // 0x18040f122: add rdx, rax
    rdx = t48;

    // 0x18040f136: mov r12, qword ptr [rbp - 0x160]
    r12 = v2818;

    // 0x18040f140: mov rcx, qword ptr [rbp - 0x330]
    rcx = v3062;

    // 0x18040f147: sub rcx, rdx
    rcx = t49;

    // 0x18040f154: add rax, rcx
    rax = t50;

    // 0x18040f161: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3166;

    // 0x18040f168: mov r9, r11
    r9 = v16573;

    // 0x18040f16b: xor r9, rdi
    r9 = v16571;

    // 0x18040f172: mov rcx, r9
    rcx = v16584;

    // 0x18040f179: mov r8, r9
    r8 = v16584;

    // 0x18040f18d: xor r11, r10
    r11 = v16613;

    // 0x18040f194: mov rcx, r11
    rcx = v16622;

    // 0x18040f19b: mov rsi, r11
    rsi = v16622;

    // 0x18040f1b6: mov rcx, r14
    rcx = v16498;

    // 0x18040f1b9: mov r10, r14
    r10 = v16498;

    // 0x18040f1d0: sub rdi, rcx
    rdi = v16697;

    // 0x18040f1e0: sub rax, rcx
    rax = v16563;

    // 0x18040f1e3: add rcx, rdx
    rcx = v16544;

    // 0x18040f1e6: imul r8, r15
    r8 = v16715;

    // 0x18040f1ea: sub rax, r8
    rax = t51;

    // 0x18040f1fd: imul rax, r13
    rax = v16743;

    // 0x18040f208: add rdx, rax
    rdx = t52;

    // 0x18040f236: mov r9, qword ptr [rbp - 0x168]
    r9 = v2935;

    // 0x18040f240: mov r14, qword ptr [rbp - 0x338]
    r14 = v3075;

    // 0x18040f247: sub r14, rax
    r14 = t53;

    // 0x18040f254: add r14, rcx
    r14 = t54;

    // 0x18040f257: mov rcx, r10
    rcx = v16682;

    // 0x18040f26f: mov r8, r9
    r8 = v16831;

    // 0x18040f272: mov r12, r9
    r12 = v16831;

    // 0x18040f279: mov r11, rdi
    r11 = v16823;

    // 0x18040f29e: mov r11, r12
    r11 = v16889;

    // 0x18040f2de: add r9, rdx
    r9 = v17058;

    // 0x18040f2f1: sub rsi, rcx
    rsi = v17077;

    // 0x18040f2f7: sub r14, rcx
    r14 = v16853;

    // 0x18040f2fa: add rcx, rax
    rcx = v16833;

    // 0x18040f2fd: imul r9, r15
    r9 = v17093;

    // 0x18040f301: sub r14, r9
    r14 = t55;

    // 0x18040f314: imul r14, r13
    r14 = v17121;

    // 0x18040f318: add rax, r14
    rax = t56;

    // 0x18040f322: mov r9, qword ptr [rbp - 0x68]
    r9 = v8733;

    // 0x18040f33d: mov rcx, qword ptr [rbp - 0x230]
    rcx = v8746;

    // 0x18040f378: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8710;

    // 0x18040f44a: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v7125;

    // 0x18040f451: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v7615;

    // 0x18040f489: or r14, r9
    r14 = v17754;

    // 0x18040f491: mov rdx, qword ptr [rbp - 0x238]
    rdx = v9156;

    // 0x18040f4a2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9113;

    // 0x18040f4b1: mov r11, rcx
    r11 = v17802;

    // 0x18040f4bb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3494;

    // 0x18040f4bf: or rcx, qword ptr [rbp - 0x18]
    rcx = v17822;

    // 0x18040f4c7: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3088;

    // 0x18040f4ce: sub r9, r14
    r9 = t57;

    // 0x18040f4d5: imul r9, rcx
    r9 = v17844;

    // 0x18040f4dd: add r14, r9
    r14 = t58;

    // 0x18040f515: mov r13, qword ptr [rbp - 0x10]
    r13 = v17277;

    // 0x18040f52e: mov r10, qword ptr [rbp - 0x318]
    r10 = v6316;

    // 0x18040f535: mov r11, qword ptr [rbp - 0x310]
    r11 = v6450;

    // 0x18040f59f: mov rcx, qword ptr [rbp - 0x288]
    rcx = v8215;

    // 0x18040f5a6: mov rdi, qword ptr [rbp - 0x268]
    rdi = v8479;

    // 0x18040f5b7: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v7804;

    // 0x18040f5be: mov r9, qword ptr [rbp - 0x2a8]
    r9 = v7963;

    // 0x18040f5cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v17802;

    // 0x18040f610: or rax, r11
    rax = v18349;

    // 0x18040f621: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3088;

    // 0x18040f628: imul rdx, rcx
    rdx = t59;

    // 0x18040f62c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15685;

    // 0x18040f630: or rcx, qword ptr [rbp - 0x28]
    rcx = v15531;

    // 0x18040f634: sub rax, r14
    rax = t60;

    // 0x18040f637: imul rax, qword ptr [rbp - 0x98]
    rax = v18384;

    // 0x18040f63f: sub rdx, r14
    rdx = t61;

    // 0x18040f642: add r14, rax
    r14 = t62;

    // 0x18040f645: sub rdx, rax
    rdx = t63;

    // 0x18040f648: add rax, qword ptr [rbp - 0x68]
    rax = t64;

    // 0x18040f64c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v17844;

    // 0x18040f650: sub rsi, rax
    rsi = t65;

    // 0x18040f653: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v18412;

    // 0x18040f65b: add r14, rdx
    r14 = t66;

    // 0x18040f65e: sub rsi, rdx
    rsi = t67;

    // 0x18040f661: mov rdx, rcx
    rdx = v18377;

    // 0x18040f668: mov rax, rcx
    rax = v18377;

    // 0x18040f66b: or rax, qword ptr [rbp - 0x70]
    rax = v15182;

    // 0x18040f677: add rsi, r14
    rsi = v18442;

    // 0x18040f67e: mov rax, qword ptr [rbp - 0x190]
    rax = v3153;

    // 0x18040f685: mov rcx, qword ptr [rbp - 0x350]
    rcx = v3101;

    // 0x18040f68c: sub rax, rcx
    rax = t68;

    // 0x18040f693: add rax, rcx
    rax = v18516;

    // 0x18040f69d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3114;

    // 0x18040f6a4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3166;

    // 0x18040f6ab: sub rdx, rsi
    rdx = v18549;

    // 0x18040f6ae: mov rax, qword ptr [rbp - 0x340]
    rax = v3472;

    // 0x18040f6b5: or rax, qword ptr [rbp - 0x348]
    rax = v3392;

    // 0x18040f6bc: mov rax, qword ptr [rbp - 0x250]
    rax = v9268;

    // 0x18040f6c3: mov rcx, qword ptr [rbp - 0x240]
    rcx = v9486;

    // 0x18040f6df: or rax, qword ptr [rbp - 0x90]
    rax = v16487;

    // 0x18040f6ea: add rax, rsi
    rax = v18551;

    // 0x18040f6f4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5457;

    // 0x18040f707: mov r10, qword ptr [rbp - 0x148]
    r10 = v4957;

    // 0x18040f713: mov r9, qword ptr [rbp - 0x170]
    r9 = v5481;

    // 0x18040f71d: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v5497;

    // 0x18040f75b: mov rbx, rdx
    rbx = v18739;

    // 0x18040f765: mov rsi, r10
    rsi = v18644;

    // 0x18040f76d: mov rcx, r9
    rcx = v18657;

    // 0x18040f77c: mov rax, qword ptr [rbp - 0x140]
    rax = v5463;

    // 0x18040f7a1: mov r15, rsi
    r15 = v18761;

    // 0x18040f802: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v8655;

    // 0x18040f809: mov r12, qword ptr [rbp - 0x298]
    r12 = v8868;

    // 0x18040f854: mov rax, qword ptr [rbp - 0x258]
    rax = v9767;

    // 0x18040f85b: mov rcx, qword ptr [rbp - 0x248]
    rcx = v9855;

    // 0x18040f862: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10581;

    // 0x18040f8ac: or r11, rdx
    r11 = v19250;

    // 0x18040f8b4: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v5497;

    // 0x18040f8d0: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3140;

    // 0x18040f8da: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17824;

    // 0x18040f8de: imul rsi, rdx
    rsi = v19321;

    // 0x18040f8f6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v18657;

    // 0x18040f900: mov rsi, qword ptr [rbp - 0x138]
    rsi = v12489;

    // 0x18040f907: mov rdi, qword ptr [rbp - 0x20]
    rdi = v14435;

    // 0x18040f919: mov r14, qword ptr [rbp - 0x28]
    r14 = v18843;

    // 0x18040f96b: mov r8, r14
    r8 = v19402;

    // 0x18040f97a: mov r14, r8
    r14 = v19525;

    // 0x18040f984: mov rbx, qword ptr [rbp - 0x148]
    rbx = v18761;

    // 0x18040f9ab: mov r14, qword ptr [rbp - 0x260]
    r14 = v10039;

    // 0x18040f9cf: mov r9, qword ptr [rbp - 0xb8]
    r9 = v14452;

    // 0x18040f9d6: mov r10, qword ptr [rbp - 0x108]
    r10 = v14495;

    // 0x18040f9f2: mov r14, qword ptr [rbp - 0x58]
    r14 = v14203;

    // 0x18040fa01: mov r12, qword ptr [rbp - 0x328]
    r12 = v2673;

    // 0x18040fa08: mov r9, qword ptr [rbp - 0xf0]
    r9 = v15817;

    // 0x18040fa13: mov rcx, qword ptr [rbp - 0x188]
    rcx = v16521;

    // 0x18040fa1f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16784;

    // 0x18040fa28: mov rcx, qword ptr [rbp - 0x160]
    rcx = v17151;

    // 0x18040fa37: mov rcx, qword ptr [rbp - 0x80]
    rcx = v18495;

    // 0x18040fa43: mov rcx, qword ptr [rbp - 0x190]
    rcx = v18530;

    // 0x18040fa57: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v18605;

    // 0x18040fa7a: or rax, r8
    rax = v19813;

    // 0x18040fa8b: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3140;

    // 0x18040fa96: sub rax, r11
    rax = v19836;

    // 0x18040fa99: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14786;

    // 0x18040faa0: imul rax, rdi
    rax = v19846;

    // 0x18040faa4: sub rsi, r11
    rsi = v19842;

    // 0x18040faa7: add r11, rax
    r11 = v19856;

    // 0x18040fab4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v14950;

    // 0x18040fabb: imul rsi, rcx
    rsi = v19876;

    // 0x18040faca: add rdx, r11
    rdx = v19906;

    // 0x18040faea: mov rsi, rcx
    rsi = v19900;

    // 0x18040faed: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v15253;

    // 0x18040faf4: sub rdx, rax
    rdx = v19961;

    // 0x18040fb04: add rax, qword ptr [rbp - 0x200]
    rax = v2805;

    // 0x18040fb18: mov r8, qword ptr [rbp - 0x70]
    r8 = v15182;

    // 0x18040fb20: add rdx, rcx
    rdx = v19991;

    // 0x18040fb2b: mov rcx, rsi
    rcx = v19959;

    // 0x18040fb3b: imul rax, rcx
    rax = v20033;

    // 0x18040fb50: imul rdx, rcx
    rdx = v20041;

    // 0x18040fb65: sub rdx, rcx
    rdx = v20049;

    // 0x18040fb68: mov rsi, rdx
    rsi = v20067;

    // 0x18040fb84: add rax, rcx
    rax = v20091;

    // 0x18040fb87: add rax, rdx
    rax = v20099;

    // 0x18040fba1: pop rbp
    rbp = v2057;

    // 0x1805bce40: mov rbp, rsp
    rbp = v20146;

    // 0x1805bce43: sub rsp, 0x160
    rsp = 0x7fff001fecd0;

    // 0x1805bce4a: mov rax, qword ptr [r12]
    rax = v19704;

    // 0x1805bce55: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1805bce5e: mov rax, qword ptr [r12 + 0x38]
    rax = v19717;

    // 0x1805bce67: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1805bce6c: mov rax, qword ptr [r12 + 0x78]
    rax = v19730;

    // 0x1805bce75: mov rax, qword ptr [r12 + 0x80]
    rax = v19743;

    // 0x1805bce84: mov rax, qword ptr [r12 + 0xc8]
    rax = v19756;

    // 0x1805bce93: mov r8, qword ptr [r12 + 0x198]
    r8 = v20005;

    // 0x1805bcec1: mov rdi, rdx
    rdi = v20287;

    // 0x1805bcee1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v19790;

    // 0x1805bcef4: mov r9, rdi
    r9 = v20289;

    // 0x1805bcefa: mov rdi, rsi
    rdi = v20207;

    // 0x1805bcf04: add rax, rdx
    rax = v20337;

    // 0x1805bcf07: mov rcx, qword ptr [r12 + 0x190]
    rcx = v19926;

    // 0x1805bcf59: mov r13, r9
    r13 = v20335;

    // 0x1805bcf63: add rax, rdx
    rax = v20447;

    // 0x1805bcf7e: mov rcx, rsi
    rcx = v20381;

    // 0x1805bcf88: mov r14, rsi
    r14 = v20381;

    // 0x1805bcf8e: mov rax, rsi
    rax = v20381;

    // 0x1805bcfa5: mov r8, rsi
    r8 = v20381;

    // 0x1805bcfa8: xor r8, rdi
    r8 = v20514;

    // 0x1805bcfaf: mov rcx, r8
    rcx = v20525;

    // 0x1805bcfb6: mov rsi, r8
    rsi = v20525;

    // 0x1805bcfc4: or rax, rdx
    rax = v20482;

    // 0x1805bcfd8: mov r8, r14
    r8 = v20480;

    // 0x1805bcfdb: xor r8, rdi
    r8 = v20579;

    // 0x1805bcfe2: mov rcx, r8
    rcx = v20590;

    // 0x1805bcfe9: mov rdx, r8
    rdx = v20590;

    // 0x1805bd007: mov r8, r14
    r8 = v20480;

    // 0x1805bd00a: xor r8, rdi
    r8 = v20637;

    // 0x1805bd011: mov rcx, r8
    rcx = v20648;

    // 0x1805bd018: mov r9, r8
    r9 = v20648;

    // 0x1805bd04d: mov rdi, r15
    rdi = v20713;

    // 0x1805bd055: or rsi, rcx
    rsi = v20679;

    // 0x1805bd069: mov r8, r14
    r8 = v20480;

    // 0x1805bd06c: xor r8, rsi
    r8 = v20752;

    // 0x1805bd073: mov rcx, r8
    rcx = v20763;

    // 0x1805bd07a: mov r9, r8
    r9 = v20763;

    // 0x1805bd0b4: mov r9, r12
    r9 = v20465;

    // 0x1805bd0b7: xor r9, r8
    r9 = v20846;

    // 0x1805bd0be: mov rcx, r9
    rcx = v20857;

    // 0x1805bd0c5: mov rdx, r9
    rdx = v20857;

    // 0x1805bd0d9: mov r11, r12
    r11 = v20465;

    // 0x1805bd0dc: xor r11, r10
    r11 = v20886;

    // 0x1805bd0e3: mov rcx, r11
    rcx = v20897;

    // 0x1805bd0ea: mov rbx, r11
    rbx = v20897;

    // 0x1805bd112: mov r11, rcx
    r11 = v20957;

    // 0x1805bd126: mov r9, r12
    r9 = v20465;

    // 0x1805bd129: xor r9, r8
    r9 = v20977;

    // 0x1805bd130: mov rcx, r9
    rcx = v20988;

    // 0x1805bd137: mov r10, r9
    r10 = v20988;

    // 0x1805bd171: mov r9, r12
    r9 = v20465;

    // 0x1805bd174: xor r9, r8
    r9 = v21071;

    // 0x1805bd17b: mov rcx, r9
    rcx = v21082;

    // 0x1805bd182: mov r10, r9
    r10 = v21082;

    // 0x1805bd1ba: imul rdi, rcx
    rdi = v20717;

    // 0x1805bd1c9: mov rcx, r14
    rcx = v20480;

    // 0x1805bd1da: mov r8, rcx
    r8 = v21219;

    // 0x1805bd1e1: or rsi, r8
    rsi = v21186;

    // 0x1805bd1e4: mov r8, r14
    r8 = v20480;

    // 0x1805bd20f: or rsi, r9
    rsi = v21292;

    // 0x1805bd21c: mov rdx, r14
    rdx = v20480;

    // 0x1805bd21f: xor rdx, r9
    rdx = v21306;

    // 0x1805bd226: mov rcx, rdx
    rcx = v21317;

    // 0x1805bd22d: mov r8, rdx
    r8 = v21317;

    // 0x1805bd244: mov r11, r14
    r11 = v20480;

    // 0x1805bd247: xor r11, r10
    r11 = v21353;

    // 0x1805bd24e: mov rcx, r11
    rcx = v21364;

    // 0x1805bd255: mov rdx, r11
    rdx = v21364;

    // 0x1805bd277: mov r10, r14
    r10 = v20480;

    // 0x1805bd27e: xor r10, r9
    r10 = v21415;

    // 0x1805bd285: mov rcx, r10
    rcx = v21437;

    // 0x1805bd28c: mov r11, r10
    r11 = v21437;

    // 0x1805bd2c3: or r9, rcx
    r9 = v21468;

    // 0x1805bd2d4: mov r10, r14
    r10 = v20480;

    // 0x1805bd2d7: xor r10, r9
    r10 = v21534;

    // 0x1805bd2de: mov rcx, r10
    rcx = v21545;

    // 0x1805bd2e5: mov r11, r10
    r11 = v21545;

    // 0x1805bd315: mov r10, r12
    r10 = v20465;

    // 0x1805bd318: xor r10, r9
    r10 = v21611;

    // 0x1805bd31f: mov rcx, r10
    rcx = v21622;

    // 0x1805bd326: mov rdx, r10
    rdx = v21622;

    // 0x1805bd344: mov r9, r12
    r9 = v20465;

    // 0x1805bd347: xor r9, r8
    r9 = v21669;

    // 0x1805bd34e: mov rcx, r9
    rcx = v21680;

    // 0x1805bd355: mov r10, r9
    r10 = v21680;

    // 0x1805bd380: mov r10, r12
    r10 = v20465;

    // 0x1805bd383: xor r10, r8
    r10 = v21736;

    // 0x1805bd38a: mov rcx, r10
    rcx = v21747;

    // 0x1805bd391: mov r11, r10
    r11 = v21747;

    // 0x1805bd398: shr r11, cl
    r11 = v21762;

    // 0x1805bd3c6: mov r10, r12
    r10 = v20465;

    // 0x1805bd3c9: xor r10, r9
    r10 = v21819;

    // 0x1805bd3d0: mov rcx, r10
    rcx = v21830;

    // 0x1805bd3d7: mov r11, r10
    r11 = v21830;

    // 0x1805bd40c: imul r15, rcx
    r15 = v21502;

    // 0x1805bd410: add r15, rsi
    r15 = v21916;

    // 0x1805bd428: mov ecx, dword ptr [r15 + rax]
    rcx = t69;

    // 0x1805bd437: and eax, ecx
    rax = t70;

    // 0x1805bd439: add eax, eax
    rax = t71;

    // 0x1805bd43b: lea r10d, [r12 + rcx]
    r10 = t69;

    // 0x1805bd43f: add r10d, 0x7fdc
    r10 = t72;

    // 0x1805bd446: mov r9d, r10d
    r9 = t72;

    // 0x1805bd449: sub r10d, eax
    r10 = t73;

    // 0x1805bd452: mov rax, rcx
    rax = v21971;

    // 0x1805bd455: mov ebx, eax
    rbx = t69;

    // 0x1805bd457: and ebx, r8d
    rbx = t74;

    // 0x1805bd45d: and r9d, r8d
    r9 = t75;

    // 0x1805bd460: and r10d, r8d
    r10 = t76;

    // 0x1805bd46e: mov rdi, rcx
    rdi = v21971;

    // 0x1805bd471: shr ecx, 0xf
    rcx = t77;

    // 0x1805bd474: mov eax, ecx
    rax = t77;

    // 0x1805bd476: and eax, r8d
    rax = t78;

    // 0x1805bd489: seta sil
    rsi = t79;

    // 0x1805bd490: mov ebx, edi
    rbx = t69;

    // 0x1805bd496: shr ebx, 0xe
    rbx = t80;

    // 0x1805bd4a7: and r11d, ebx
    r11 = t81;

    // 0x1805bd4aa: add ecx, r14d
    rcx = t77;

    // 0x1805bd4ba: seta dl
    rdx = t82;

    // 0x1805bd4bd: add ecx, r8d
    rcx = t83;

    // 0x1805bd4c0: add ecx, esi
    rcx = t84;

    // 0x1805bd4c2: mov r13d, ecx
    r13 = t84;

    // 0x1805bd4c5: sub ecx, edx
    rcx = t85;

    // 0x1805bd4c7: sub ecx, r11d
    rcx = t86;

    // 0x1805bd4ca: mov r9d, ecx
    r9 = t86;

    // 0x1805bd4cd: shl ecx, 0xf
    rcx = t87;

    // 0x1805bd4d0: or ecx, r10d
    rcx = t88;

    // 0x1805bd4d3: and r13d, r8d
    r13 = t89;

    // 0x1805bd4d6: and r9d, r8d
    r9 = t90;

    // 0x1805bd4d9: mov r10d, edi
    r10 = t69;

    // 0x1805bd4dc: shr r10d, 0x1e
    r10 = t91;

    // 0x1805bd4ea: setne dil
    rdi = t92;

    // 0x1805bd504: seta r12b
    r12 = t93;

    // 0x1805bd508: add r14d, esi
    r14 = t94;

    // 0x1805bd50b: and r14d, r8d
    r14 = t95;

    // 0x1805bd513: sete dil
    rdi = t96;

    // 0x1805bd526: mov r15, qword ptr [rbp - 0x18]
    r15 = v22075;

    // 0x1805bd52a: mov r8d, r15d
    r8 = t69;

    // 0x1805bd52d: shr r8d, 0x1d
    r8 = t97;

    // 0x1805bd531: and bl, r8b
    rbx = t98;

    // 0x1805bd534: and sil, dil
    rsi = t99;

    // 0x1805bd537: or sil, r12b
    rsi = t100;

    // 0x1805bd53e: seta dil
    rdi = t101;

    // 0x1805bd542: add r11d, edx
    r11 = t102;

    // 0x1805bd545: neg r11d
    r11 = t103;

    // 0x1805bd54f: sete r8b
    r8 = t104;

    // 0x1805bd553: and dl, r8b
    rdx = t105;

    // 0x1805bd556: or dl, dil
    rdx = t106;

    // 0x1805bd559: add dl, bl
    rdx = t107;

    // 0x1805bd55b: add al, r10b
    rax = t108;

    // 0x1805bd55e: add al, sil
    rax = t109;

    // 0x1805bd561: sub al, dl
    rax = t110;

    // 0x1805bd563: movzx eax, al
    rax = t111;

    // 0x1805bd566: shl eax, 0x1e
    rax = t112;

    // 0x1805bd569: and ecx, 0x3fffffff
    rcx = t113;

    // 0x1805bd56f: or ecx, eax
    rcx = t114;

    // 0x1805bd571: mov r14, qword ptr [rbp - 0x20]
    r14 = v20465;

    // 0x1805bd57e: mov rdi, r15
    rdi = v22417;

    // 0x1805bd581: and edx, edi
    rdx = t115;

    // 0x1805bd583: add edx, edx
    rdx = t116;

    // 0x1805bd585: lea ebx, [r14 + r15]
    rbx = t69;

    // 0x1805bd589: add ebx, 0xfdc
    rbx = t117;

    // 0x1805bd58f: mov r10d, ebx
    r10 = t117;

    // 0x1805bd592: sub ebx, edx
    rbx = t118;

    // 0x1805bd5a3: and r10d, r8d
    r10 = t119;

    // 0x1805bd5a6: and ebx, r8d
    rbx = t120;

    // 0x1805bd5a9: mov r12d, edi
    r12 = t69;

    // 0x1805bd5ac: shr r12d, 0xc
    r12 = t121;

    // 0x1805bd5ca: seta r13b
    r13 = t122;

    // 0x1805bd5d1: mov edx, edi
    rdx = t69;

    // 0x1805bd5d3: shr edx, 0xb
    rdx = t123;

    // 0x1805bd5e4: and r11d, edx
    r11 = t124;

    // 0x1805bd5f4: lea edi, [r14 + r12]
    rdi = t121;

    // 0x1805bd5f8: seta al
    rax = t125;

    // 0x1805bd5fb: add edi, r8d
    rdi = t126;

    // 0x1805bd5fe: add edi, r13d
    rdi = t127;

    // 0x1805bd601: mov r15d, edi
    r15 = t127;

    // 0x1805bd604: and r15d, r8d
    r15 = t128;

    // 0x1805bd607: sub edi, eax
    rdi = t129;

    // 0x1805bd609: sub edi, r11d
    rdi = t130;

    // 0x1805bd60c: and r8d, edi
    r8 = t131;

    // 0x1805bd60f: shl edi, 0xc
    rdi = t132;

    // 0x1805bd612: or edi, ebx
    rdi = t133;

    // 0x1805bd617: mov r10, qword ptr [rbp - 0x18]
    r10 = v22075;

    // 0x1805bd61b: mov ebx, r10d
    rbx = t69;

    // 0x1805bd61e: shr ebx, 0x18
    rbx = t134;

    // 0x1805bd621: mov rdi, qword ptr [rbp - 0x20]
    rdi = v20465;

    // 0x1805bd639: add r12d, r13d
    r12 = t135;

    // 0x1805bd643: sete dil
    rdi = t136;

    // 0x1805bd647: and r13b, dil
    r13 = t137;

    // 0x1805bd64e: seta r9b
    r9 = t138;

    // 0x1805bd652: or r9b, r13b
    r9 = t139;

    // 0x1805bd664: shr r10d, 0x17
    r10 = t140;

    // 0x1805bd668: and dl, r10b
    rdx = t141;

    // 0x1805bd66f: seta dil
    rdi = t142;

    // 0x1805bd673: add r11d, eax
    r11 = t143;

    // 0x1805bd676: neg r11d
    r11 = t144;

    // 0x1805bd680: sete r8b
    r8 = t145;

    // 0x1805bd684: and al, r8b
    rax = t146;

    // 0x1805bd687: or al, dil
    rax = t147;

    // 0x1805bd68a: add al, dl
    rax = t148;

    // 0x1805bd68c: add sil, bl
    rsi = t149;

    // 0x1805bd68f: add sil, r9b
    rsi = t150;

    // 0x1805bd692: sub sil, al
    rsi = t151;

    // 0x1805bd695: movzx eax, sil
    rax = t152;

    // 0x1805bd699: shl eax, 0x18
    rax = t153;

    // 0x1805bd69c: mov r10d, dword ptr [rbp - 0x10]
    r10 = t133;

    // 0x1805bd6a5: and r10d, edx
    r10 = t154;

    // 0x1805bd6a8: or r10d, eax
    r10 = t155;

    // 0x1805bd6ab: sub r10d, ecx
    r10 = t156;

    // 0x1805bd6ae: mov r14, qword ptr [rbp - 0x40]
    r14 = v20335;

    // 0x1805bd6b6: add r10d, ecx
    r10 = t114;

    // 0x1805bd6c7: mov rax, qword ptr [rbp - 0x20]
    rax = v20465;

    // 0x1805bd6cb: mov rsi, rax
    rsi = v23132;

    // 0x1805bd6ce: xor rsi, rdx
    rsi = v23130;

    // 0x1805bd6d5: mov rcx, rsi
    rcx = v23143;

    // 0x1805bd6dc: mov r9, rsi
    r9 = v23143;

    // 0x1805bd6e3: shr r9, cl
    r9 = v23158;

    // 0x1805bd6f0: mov r8, rax
    r8 = v23132;

    // 0x1805bd6f3: mov r10, rax
    r10 = v23132;

    // 0x1805bd6f6: xor r8, rdi
    r8 = v23172;

    // 0x1805bd6fd: mov rcx, r8
    rcx = v23185;

    // 0x1805bd704: mov rax, r8
    rax = v23185;

    // 0x1805bd726: mov rdi, r10
    rdi = v23176;

    // 0x1805bd729: xor rdi, rsi
    rdi = v23236;

    // 0x1805bd730: mov rcx, rdi
    rcx = v23247;

    // 0x1805bd737: mov rdx, rdi
    rdx = v23247;

    // 0x1805bd755: mov rdi, r10
    rdi = v23176;

    // 0x1805bd758: mov r12, r10
    r12 = v23176;

    // 0x1805bd75b: xor rdi, rsi
    rdi = v23294;

    // 0x1805bd762: mov rcx, rdi
    rcx = v23307;

    // 0x1805bd769: mov r8, rdi
    r8 = v23307;

    // 0x1805bd770: shr r8, cl
    r8 = v23322;

    // 0x1805bd7c7: mov r8, r10
    r8 = v23176;

    // 0x1805bd7ca: xor r8, rdi
    r8 = v23427;

    // 0x1805bd7d1: mov rcx, r8
    rcx = v23438;

    // 0x1805bd7d8: mov r9, r8
    r9 = v23438;

    // 0x1805bd81f: sub r13, rsi
    r13 = v23531;

    // 0x1805bd822: mov r10, qword ptr [rbp - 0x28]
    r10 = v20181;

    // 0x1805bd826: mov rcx, r10
    rcx = v23541;

    // 0x1805bd829: shr rcx, 0x28
    rcx = t157;

    // 0x1805bd83d: or rdx, r10
    rdx = t158;

    // 0x1805bd840: mov rax, r10
    rax = v23541;

    // 0x1805bd843: sub rax, rdx
    rax = t159;

    // 0x1805bd846: lea r9, [r12 + r10]
    r9 = v23541;

    // 0x1805bd84a: add r9, 0x3f
    r9 = t160;

    // 0x1805bd84e: mov rdi, r9
    rdi = v23590;

    // 0x1805bd851: sub r9, rdx
    r9 = t161;

    // 0x1805bd854: mov rdx, r10
    rdx = v23541;

    // 0x1805bd861: and rdx, r15
    rdx = t162;

    // 0x1805bd864: and rdi, r15
    rdi = t163;

    // 0x1805bd86a: or ebx, ecx
    rbx = t164;

    // 0x1805bd86c: add rax, 0x3f
    rax = t165;

    // 0x1805bd870: and r9, r15
    r9 = t166;

    // 0x1805bd880: seta r11b
    r11 = t167;

    // 0x1805bd88e: mov rdi, r8
    rdi = v23569;

    // 0x1805bd891: adc edi, ecx
    rdi = t168;

    // 0x1805bd893: sub edi, ebx
    rdi = t169;

    // 0x1805bd89d: adc edi, -1
    rdi = t170;

    // 0x1805bd8a0: and rax, r15
    rax = t171;

    // 0x1805bd8a6: adc edi, 0
    rdi = t172;

    // 0x1805bd8a9: sub edi, r11d
    rdi = t173;

    // 0x1805bd8ac: mov r15d, edi
    r15 = t173;

    // 0x1805bd8af: shl rdi, 0x28
    rdi = t174;

    // 0x1805bd8b3: or rdi, rax
    rdi = t175;

    // 0x1805bd8c0: mov r8, rdi
    r8 = v23784;

    // 0x1805bd8c3: xor r8, rdx
    r8 = t176;

    // 0x1805bd8c6: imul r8, rdx
    r8 = t177;

    // 0x1805bd8ca: mov rcx, r8
    rcx = v23802;

    // 0x1805bd8cd: shr rcx, 0x3c
    rcx = t178;

    // 0x1805bd8d1: mov rax, r8
    rax = v23802;

    // 0x1805bd8d4: shr rax, 0x20
    rax = t179;

    // 0x1805bd8d8: shr rax, cl
    rax = t180;

    // 0x1805bd8db: xor rax, r8
    rax = t181;

    // 0x1805bd8de: imul rax, rdx
    rax = t182;

    // 0x1805bd8ec: mov r9, rdi
    r9 = v23784;

    // 0x1805bd8ef: xor r9, rdx
    r9 = t183;

    // 0x1805bd8f2: imul r9, rdx
    r9 = t184;

    // 0x1805bd8f6: mov rcx, r9
    rcx = v23853;

    // 0x1805bd8f9: shr rcx, 0x3c
    rcx = t185;

    // 0x1805bd8fd: mov r8, r9
    r8 = v23853;

    // 0x1805bd900: shr r8, 0x20
    r8 = t186;

    // 0x1805bd904: shr r8, cl
    r8 = t187;

    // 0x1805bd907: xor r8, r9
    r8 = t188;

    // 0x1805bd90a: imul r8, rdx
    r8 = t189;

    // 0x1805bd90e: xor r8, rax
    r8 = t190;

    // 0x1805bd91b: mov r11, rdi
    r11 = v23784;

    // 0x1805bd91e: xor r11, r9
    r11 = t191;

    // 0x1805bd921: imul r11, r9
    r11 = t192;

    // 0x1805bd925: mov rcx, r11
    rcx = v23911;

    // 0x1805bd928: shr rcx, 0x3c
    rcx = t193;

    // 0x1805bd92c: mov rdx, r11
    rdx = v23911;

    // 0x1805bd92f: shr rdx, 0x20
    rdx = t194;

    // 0x1805bd933: shr rdx, cl
    rdx = t195;

    // 0x1805bd940: xor rbx, r8
    rbx = t196;

    // 0x1805bd943: xor rdx, r11
    rdx = t197;

    // 0x1805bd946: imul rdx, r9
    rdx = t198;

    // 0x1805bd94a: xor rdx, rax
    rdx = t199;

    // 0x1805bd957: xor rdi, r8
    rdi = t200;

    // 0x1805bd95a: imul rdi, r8
    rdi = t201;

    // 0x1805bd95e: mov rcx, rdi
    rcx = v23976;

    // 0x1805bd961: shr rcx, 0x3c
    rcx = t202;

    // 0x1805bd965: mov r9, rdi
    r9 = v23976;

    // 0x1805bd968: shr r9, 0x20
    r9 = t203;

    // 0x1805bd96c: shr r9, cl
    r9 = t204;

    // 0x1805bd979: xor rcx, rdx
    rcx = t205;

    // 0x1805bd97c: or rcx, rbx
    rcx = t206;

    // 0x1805bd97f: mov r11, rcx
    r11 = v24014;

    // 0x1805bd989: xor r9, rdi
    r9 = t207;

    // 0x1805bd98c: imul r9, r8
    r9 = t208;

    // 0x1805bd990: xor r9, rax
    r9 = t209;

    // 0x1805bd993: shr r15d, 0x17
    r15 = t210;

    // 0x1805bd997: and r15d, 1
    r15 = t211;

    // 0x1805bd9a2: mov eax, r15d
    rax = t211;

    // 0x1805bd9a5: xor al, 1
    rax = t212;

    // 0x1805bd9b3: xor rcx, r9
    rcx = t213;

    // 0x1805bd9b6: sete dl
    rdx = t214;

    // 0x1805bd9c1: or rcx, r11
    rcx = t215;

    // 0x1805bd9c4: setne dl
    rdx = t216;

    // 0x1805bd9c7: movzx eax, al
    rax = t217;

    // 0x1805bd9ca: and eax, edx
    rax = t218;

    // 0x1805bd9d3: imul r13, rax
    r13 = t219;

    // 0x1805bd9d7: add r13, rsi
    r13 = v24148;

    // 0x1805bd9e8: sub rdx, r13
    rdx = t220;

    // 0x1805bd9eb: imul rdx, qword ptr [rbp - 0x38]
    rdx = v24173;

    // 0x1805bd9f7: mov rax, qword ptr [rbp - 0xc0]
    rax = v20248;

    // 0x1805bda08: lea rcx, [rdx + r13]
    rcx = t221;

    // 0x1805bda0c: neg rcx
    rcx = t222;

    // 0x1805bda21: mov rdi, r10
    rdi = v23541;

    // 0x1805bda24: mov r15, r10
    r15 = v23541;

    // 0x1805bda27: shr r15, 0x30
    r15 = t223;

    // 0x1805bda2b: mov r9, r12
    r9 = v23298;

    // 0x1805bda2e: lea esi, [r12 + 0x3f]
    rsi = 0x3f;

    // 0x1805bda35: mov ecx, 0xffffff
    rcx = 0xffffff;

    // 0x1805bda41: setb bl
    rbx = 0x0;

    // 0x1805bda4c: mov r10d, dword ptr [rbp - 0x58]
    r10 = 0x0;

    // 0x1805bda50: add r14d, r10d
    r14 = 0x0;

    // 0x1805bda56: and edx, ebx
    rdx = 0x0;

    // 0x1805bda58: mov rax, rdi
    rax = v24252;

    // 0x1805bda5b: mov r11, rdi
    r11 = v24252;

    // 0x1805bda5e: shr r11, 0x18
    r11 = t224;

    // 0x1805bda62: mov r8d, r11d
    r8 = t225;

    // 0x1805bda65: and r8d, ecx
    r8 = t226;

    // 0x18040c648: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x18040c64d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee7f = t234;
    *(uint8_t*)0x7fff001fee7e = t235;
    *(uint8_t*)0x7fff001fee7d = t236;
    *(uint8_t*)0x7fff001fee7c = t237;
    *(uint8_t*)0x7fff001fee7b = t238;
    *(uint8_t*)0x7fff001fee7a = t239;
    *(uint8_t*)0x7fff001fee79 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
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
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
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
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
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
    *(uint8_t*)0x7fff001fef0f = t276;
    *(uint8_t*)0x7fff001fef0e = t277;
    *(uint8_t*)0x7fff001fef0d = t278;
    *(uint8_t*)0x7fff001fef0c = t279;
    *(uint8_t*)0x7fff001fef0b = t280;
    *(uint8_t*)0x7fff001fef0a = t281;
    *(uint8_t*)0x7fff001fef09 = t282;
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
    *(uint8_t*)0x7fff001fef37 = t283;
    *(uint8_t*)0x7fff001fef36 = t284;
    *(uint8_t*)0x7fff001fef35 = t285;
    *(uint8_t*)0x7fff001fef34 = t286;
    *(uint8_t*)0x7fff001fef33 = t287;
    *(uint8_t*)0x7fff001fef32 = t288;
    *(uint8_t*)0x7fff001fef31 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef7f = t297;
    *(uint8_t*)0x7fff001fef7e = t298;
    *(uint8_t*)0x7fff001fef7d = t299;
    *(uint8_t*)0x7fff001fef7c = t300;
    *(uint8_t*)0x7fff001fef7b = t301;
    *(uint8_t*)0x7fff001fef7a = t302;
    *(uint8_t*)0x7fff001fef79 = t303;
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
    *(uint8_t*)0x7fff001fefbf = t304;
    *(uint8_t*)0x7fff001fefbe = t305;
    *(uint8_t*)0x7fff001fefbd = t306;
    *(uint8_t*)0x7fff001fefbc = t307;
    *(uint8_t*)0x7fff001fefbb = t308;
    *(uint8_t*)0x7fff001fefba = t309;
    *(uint8_t*)0x7fff001fefb9 = t310;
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

    // 0x18040c657: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816a6c4c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816a6c5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1816a6c6f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb9;
    *(uint8_t*)0x7fff001fefe6 = 0x17;
    *(uint8_t*)0x7fff001fefe5 = 0xe4;
    *(uint8_t*)0x7fff001fefe4 = 0xc5;
    *(uint8_t*)0x7fff001fefe3 = 0xad;
    *(uint8_t*)0x7fff001fefe2 = 0xa5;
    *(uint8_t*)0x7fff001fefe1 = 0x22;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x18040ca40: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18040ca4f: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0xb;
    *(uint8_t*)0x7fff001fec36 = 0x32;
    *(uint8_t*)0x7fff001fec35 = 0x8;
    *(uint8_t*)0x7fff001fec34 = 0x55;
    *(uint8_t*)0x7fff001fec33 = 0xdf;
    *(uint8_t*)0x7fff001fec32 = 0x92;
    *(uint8_t*)0x7fff001fec31 = 0x98;
    *(uint64_t*)0x7fff001fec30 = v2805;

    // 0x18040ca77: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbd930c0f8869c4e;

    // 0x18040ca80: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2846;

    // 0x18040ca91: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2863;

    // 0x18040cab8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdaafaa699e270016;

    // 0x18040cac2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2920;

    // 0x18040cad5: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xfd;
    *(uint8_t*)0x7fff001fec5b = 0x80;
    *(uint8_t*)0x7fff001fec5a = 0x20;
    *(uint8_t*)0x7fff001fec59 = 0x36;
    *(uint64_t*)0x7fff001fec58 = v2939;

    // 0x18040cadc: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v2935;

    // 0x18040cb09: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3007;

    // 0x18040cb0d: mov qword ptr [rbp - 0x328], r12
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x7f;
    *(uint8_t*)0x7fff001feb0c = 0xff;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x1f;
    *(uint8_t*)0x7fff001feb09 = 0xee;
    *(uint64_t*)0x7fff001feb08 = v2673;

    // 0x18040cb19: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t311;
    *(uint8_t*)0x7fff001fecae = t312;
    *(uint8_t*)0x7fff001fecad = t313;
    *(uint8_t*)0x7fff001fecac = t314;
    *(uint8_t*)0x7fff001fecab = t315;
    *(uint8_t*)0x7fff001fecaa = t316;
    *(uint8_t*)0x7fff001feca9 = t317;
    *(uint64_t*)0x7fff001feca8 = v3037;

    // 0x18040cb2c: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = t318;
    *(uint8_t*)0x7fff001feb06 = t319;
    *(uint8_t*)0x7fff001feb05 = t320;
    *(uint8_t*)0x7fff001feb04 = t321;
    *(uint8_t*)0x7fff001feb03 = t322;
    *(uint8_t*)0x7fff001feb02 = t323;
    *(uint8_t*)0x7fff001feb01 = t324;
    *(uint64_t*)0x7fff001feb00 = v3062;

    // 0x18040cb3b: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t325;
    *(uint8_t*)0x7fff001feafe = t326;
    *(uint8_t*)0x7fff001feafd = t327;
    *(uint8_t*)0x7fff001feafc = t328;
    *(uint8_t*)0x7fff001feafb = t329;
    *(uint8_t*)0x7fff001feafa = t330;
    *(uint8_t*)0x7fff001feaf9 = t331;
    *(uint64_t*)0x7fff001feaf8 = v3075;

    // 0x18040cb4a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t332;
    *(uint8_t*)0x7fff001fec46 = t333;
    *(uint8_t*)0x7fff001fec45 = t334;
    *(uint8_t*)0x7fff001fec44 = t335;
    *(uint8_t*)0x7fff001fec43 = t336;
    *(uint8_t*)0x7fff001fec42 = t337;
    *(uint8_t*)0x7fff001fec41 = t338;
    *(uint64_t*)0x7fff001fec40 = v3088;

    // 0x18040cb59: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t339;
    *(uint8_t*)0x7fff001feae6 = t340;
    *(uint8_t*)0x7fff001feae5 = t341;
    *(uint8_t*)0x7fff001feae4 = t342;
    *(uint8_t*)0x7fff001feae3 = t343;
    *(uint8_t*)0x7fff001feae2 = t344;
    *(uint8_t*)0x7fff001feae1 = t345;
    *(uint64_t*)0x7fff001feae0 = v3101;

    // 0x18040cb68: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3114;

    // 0x18040cb77: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t346;
    *(uint8_t*)0x7fff001feb16 = t347;
    *(uint8_t*)0x7fff001feb15 = t348;
    *(uint8_t*)0x7fff001feb14 = t349;
    *(uint8_t*)0x7fff001feb13 = t350;
    *(uint8_t*)0x7fff001feb12 = t351;
    *(uint8_t*)0x7fff001feb11 = t352;
    *(uint64_t*)0x7fff001feb10 = v3127;

    // 0x18040cb86: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3140;

    // 0x18040cb95: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v3153;

    // 0x18040cc3a: mov qword ptr [rbp - 0x308], r9
    *(uint8_t*)0x7fff001feb2f = 0x96;
    *(uint8_t*)0x7fff001feb2e = 0x94;
    *(uint8_t*)0x7fff001feb2d = 0x6a;
    *(uint8_t*)0x7fff001feb2c = 0x1c;
    *(uint8_t*)0x7fff001feb2b = 0xa3;
    *(uint8_t*)0x7fff001feb2a = 0x8e;
    *(uint8_t*)0x7fff001feb29 = 0xd;
    *(uint64_t*)0x7fff001feb28 = v3266;

    // 0x18040cc6d: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3392;

    // 0x18040ccb4: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3472;

    // 0x18040cd83: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x45;
    *(uint8_t*)0x7fff001feb46 = 0x4;
    *(uint8_t*)0x7fff001feb45 = 0x23;
    *(uint8_t*)0x7fff001feb44 = 0xbc;
    *(uint8_t*)0x7fff001feb43 = 0x43;
    *(uint8_t*)0x7fff001feb42 = 0xe4;
    *(uint8_t*)0x7fff001feb41 = 0x8f;
    *(uint64_t*)0x7fff001feb40 = v3628;

    // 0x18040cde6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040cec0: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4071;

    // 0x18040cf3c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4230;

    // 0x18040cfb3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4381;

    // 0x18040d02a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4532;

    // 0x18040d0a1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4683;

    // 0x18040d0cf: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xed;
    *(uint64_t*)0x7fff001febb0 = v4762;

    // 0x18040d11a: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0xa8;
    *(uint8_t*)0x7fff001febbe = 0xd6;
    *(uint8_t*)0x7fff001febbd = 0xdd;
    *(uint8_t*)0x7fff001febbc = 0xc6;
    *(uint8_t*)0x7fff001febbb = 0x63;
    *(uint8_t*)0x7fff001febba = 0x6a;
    *(uint8_t*)0x7fff001febb9 = 0x47;
    *(uint64_t*)0x7fff001febb8 = v4841;

    // 0x18040d125: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v4860;

    // 0x18040d155: cmp eax, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x18040d15d: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4901;

    // 0x18040d172: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v4957;

    // 0x18040d187: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v3166;

    // 0x18040d192: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d1ca: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3494;

    // 0x18040d1df: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v4722;

    // 0x18040d1fb: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xed;
    *(uint64_t*)0x7fff001feb30 = v5147;

    // 0x18040d209: mov qword ptr [rbp - 0x2f8], r9
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v5174;

    // 0x18040d210: mov qword ptr [rbp - 0x160], r13
    *(uint64_t*)0x7fff001fecd0 = v2818;

    // 0x18040d21f: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x48;
    *(uint8_t*)0x7fff001feb52 = 0x75;
    *(uint8_t*)0x7fff001feb51 = 0xdb;
    *(uint64_t*)0x7fff001feb50 = v5202;

    // 0x18040d23b: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x18;
    *(uint8_t*)0x7fff001feb5a = 0x85;
    *(uint8_t*)0x7fff001feb59 = 0xde;
    *(uint64_t*)0x7fff001feb58 = v5245;

    // 0x18040d24f: cmp eax, edi
    *(bytes<0>*)<sym> = 0xc;

    // 0x18040d263: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d265: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5006;

    // 0x18040d2cd: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x7f;
    *(uint8_t*)0x7fff001feb4c = 0xff;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x1f;
    *(uint8_t*)0x7fff001feb49 = 0xed;
    *(uint64_t*)0x7fff001feb48 = v5430;

    // 0x18040d2e7: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5463;

    // 0x18040d309: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5507;

    // 0x18040d313: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5529;

    // 0x18040d346: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5613;

    // 0x18040d35d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v5481;

    // 0x18040d375: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v5457;

    // 0x18040d37f: mov dword ptr [rbp - 0x1b8], ebx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x18040d3a9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3af: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3cb: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3d2: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d3e6: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x2;
    *(uint8_t*)0x7fff001feb81 = 0x17;
    *(uint64_t*)0x7fff001feb80 = v5848;

    // 0x18040d414: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v5497;

    // 0x18040d42e: mov dword ptr [rbp - 0x1bc], r10d
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x18040d43c: mov dword ptr [rbp - 0x1b4], r15d
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x18040d446: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d44e: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d479: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d47f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x203d;

    // 0x18040d4be: mov qword ptr [rbp - 0x290], r15
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x87;
    *(uint8_t*)0x7fff001feba2 = 0xde;
    *(uint8_t*)0x7fff001feba1 = 0x8;
    *(uint64_t*)0x7fff001feba0 = v6133;

    // 0x18040d4d9: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d4f1: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d54b: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xed;
    *(uint64_t*)0x7fff001feb18 = v6316;

    // 0x18040d5a0: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v6431;

    // 0x18040d5ac: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v6450;

    // 0x18040d5f0: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v6081;

    // 0x18040d5f6: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x18040d626: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6633;

    // 0x18040d62d: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d65f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6715;

    // 0x18040d66e: cmp dword ptr [rbp - 0x108], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d68a: mov dword ptr [rbp - 0x1cc], r8d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x18040d691: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d69a: mov dword ptr [rbp - 0x1c8], r14d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x18040d6d1: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v6881;

    // 0x18040d6e2: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d6e8: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6912;

    // 0x18040d6f2: cmp r13d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d70a: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d731: mov dword ptr [rbp - 0x138], ecx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x18040d767: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x3;
    *(uint8_t*)0x7fff001feb61 = 0xcf;
    *(uint64_t*)0x7fff001feb60 = v7125;

    // 0x18040d776: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7085;

    // 0x18040d78a: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x18040d7b7: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x30aa9;

    // 0x18040d7c0: cmp edx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d804: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d813: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d823: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x18040d831: mov dword ptr [rbp - 0x108], esi
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18040d853: cmp dword ptr [rbp - 8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d87f: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d88a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d8d8: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x9e;
    *(uint8_t*)0x7fff001feb92 = 0x2b;
    *(uint8_t*)0x7fff001feb91 = 0x3b;
    *(uint64_t*)0x7fff001feb90 = v7615;

    // 0x18040d8f2: cmp eax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d90a: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040d964: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x7f;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x1f;
    *(uint8_t*)0x7fff001feb71 = 0xed;
    *(uint64_t*)0x7fff001feb70 = v7804;

    // 0x18040d98b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7864;

    // 0x18040d998: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7886;

    // 0x18040d9a2: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x18040d9b5: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7924;

    // 0x18040d9c4: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7963;

    // 0x18040d9e0: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v7559;

    // 0x18040d9ed: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7850;

    // 0x18040d9fc: mov qword ptr [rbp - 0x158], r15
    *(uint64_t*)0x7fff001fecd8 = v7573;

    // 0x18040da2d: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da3a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da59: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da60: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040da70: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x6;
    *(uint8_t*)0x7fff001feba9 = 0xa0;
    *(uint64_t*)0x7fff001feba8 = v8215;

    // 0x18040daad: mov dword ptr [rbp - 0x1a8], r11d
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x18040dac3: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040daca: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040daf5: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dafc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x2e17d;

    // 0x18040db26: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0xee;
    *(uint8_t*)0x7fff001febca = 0x68;
    *(uint8_t*)0x7fff001febc9 = 0x41;
    *(uint64_t*)0x7fff001febc8 = v8479;

    // 0x18040db40: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x18;

    // 0x18040db55: cmp edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dbc2: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x7f;
    *(uint8_t*)0x7fff001feb7c = 0xff;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x1f;
    *(uint8_t*)0x7fff001feb79 = 0xed;
    *(uint64_t*)0x7fff001feb78 = v8655;

    // 0x18040dbfb: mov dword ptr [rbp - 0x1c0], edx
    *(uint8_t*)0x7fff001fec73 = 0xb3;
    *(uint8_t*)0x7fff001fec72 = 0xb3;
    *(uint8_t*)0x7fff001fec71 = 0x92;
    *(uint8_t*)0x7fff001fec70 = 0x3c;
    *(uint32_t*)0x7fff001fec70 = 0xb3b3923c;

    // 0x18040dc06: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0xb3;
    *(uint8_t*)0x7fff001fec02 = 0xb3;
    *(uint8_t*)0x7fff001fec01 = 0x92;
    *(uint64_t*)0x7fff001fec00 = v8746;

    // 0x18040dc1e: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x16;
    *(uint64_t*)0x7fff001fec18 = v8780;

    // 0x18040dc31: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8710;

    // 0x18040dc38: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x2c;
    *(uint8_t*)0x7fff001fec94 = 0xec;
    *(uint32_t*)0x7fff001fec94 = 0x2cec;

    // 0x18040dc41: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v8802;

    // 0x18040dc56: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8868;

    // 0x18040dc77: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x18040dca0: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dca6: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dcc1: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffdfbb8;

    // 0x18040dcc7: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x3923c;

    // 0x18040dd0f: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v8733;

    // 0x18040dd16: mov dword ptr [rbp - 0x1c4], ebx
    *(uint8_t*)0x7fff001fec6f = 0x45;
    *(uint8_t*)0x7fff001fec6e = 0xf9;
    *(uint8_t*)0x7fff001fec6d = 0xd6;
    *(uint8_t*)0x7fff001fec6c = 0xd4;
    *(uint32_t*)0x7fff001fec6c = 0x45f9d6d4;

    // 0x18040dd22: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x45;
    *(uint8_t*)0x7fff001febfa = 0xf9;
    *(uint8_t*)0x7fff001febf9 = 0xd6;
    *(uint64_t*)0x7fff001febf8 = v9156;

    // 0x18040dd31: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v9179;

    // 0x18040dd44: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v9113;

    // 0x18040dd4f: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x22;
    *(uint8_t*)0x7fff001fec8c = 0xfc;
    *(uint32_t*)0x7fff001fec8c = 0x22fc;

    // 0x18040dd67: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0xb2;
    *(uint8_t*)0x7fff001febe2 = 0x72;
    *(uint8_t*)0x7fff001febe1 = 0xdd;
    *(uint64_t*)0x7fff001febe0 = v9268;

    // 0x18040dda2: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dda9: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040ddc7: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfffdfa78;

    // 0x18040ddce: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x123ef;

    // 0x18040ddfd: mov qword ptr [rbp - 0x240], r10
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x8f;
    *(uint8_t*)0x7fff001febf2 = 0x92;
    *(uint8_t*)0x7fff001febf1 = 0x17;
    *(uint64_t*)0x7fff001febf0 = v9486;

    // 0x18040de10: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18040de28: cmp esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040de6f: cmp eax, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040de85: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040dec5: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xed;
    *(uint64_t*)0x7fff001febd8 = v9767;

    // 0x18040decf: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9786;

    // 0x18040df14: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x63;
    *(uint8_t*)0x7fff001febee = 0x93;
    *(uint8_t*)0x7fff001febed = 0x6e;
    *(uint8_t*)0x7fff001febec = 0xe6;
    *(uint8_t*)0x7fff001febeb = 0xf6;
    *(uint8_t*)0x7fff001febea = 0x51;
    *(uint8_t*)0x7fff001febe9 = 0xad;
    *(uint64_t*)0x7fff001febe8 = v9855;

    // 0x18040df37: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x7f;
    *(uint8_t*)0x7fff001fec0c = 0xfd;
    *(uint8_t*)0x7fff001fec0b = 0x80;
    *(uint8_t*)0x7fff001fec0a = 0x20;
    *(uint8_t*)0x7fff001fec09 = 0x36;
    *(uint64_t*)0x7fff001fec08 = v9878;

    // 0x18040dfa9: mov qword ptr [rbp - 0x260], r10
    *(uint8_t*)0x7fff001febd7 = 0xe3;
    *(uint8_t*)0x7fff001febd6 = 0xe;
    *(uint8_t*)0x7fff001febd5 = 0x24;
    *(uint8_t*)0x7fff001febd4 = 0x29;
    *(uint8_t*)0x7fff001febd3 = 0xda;
    *(uint8_t*)0x7fff001febd2 = 0x17;
    *(uint8_t*)0x7fff001febd1 = 0xbb;
    *(uint64_t*)0x7fff001febd0 = v10039;

    // 0x18040e009: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10168;

    // 0x18040e04f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10265;

    // 0x18040e063: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10324;

    // 0x18040e0b4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10500;

    // 0x18040e0bf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10521;

    // 0x18040e0cd: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10542;

    // 0x18040e0e4: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v10581;

    // 0x18040e11c: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10643;

    // 0x18040e12d: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v10675;

    // 0x18040e13a: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10705;

    // 0x18040e140: mov dword ptr [rbp - 0x10c], eax
    *(uint32_t*)0x7fff001fed24 = 0x3923c;

    // 0x18040e149: mov dword ptr [rbp - 0x198], r14d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x18040e153: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v10751;

    // 0x18040e15d: mov dword ptr [rbp - 0x178], r8d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x3;
    *(uint8_t*)0x7fff001fecb9 = 0x92;
    *(uint32_t*)0x7fff001fecb8 = 0x3923c;

    // 0x18040e166: mov dword ptr [rbp - 0x110], ebx
    *(uint32_t*)0x7fff001fed20 = 0x79979;

    // 0x18040e17e: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e18e: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10835;

    // 0x18040e19b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10856;

    // 0x18040e1a4: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1af: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1bc: cmp dword ptr [rbp - 0x128], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1cc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1f8: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e1fd: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v11009;

    // 0x18040e206: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e20c: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18040e25a: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e260: mov dword ptr [rbp - 0x150], eax
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18040e268: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e286: mov dword ptr [rbp - 0x194], edx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x18040e2c3: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e2cf: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e322: cmp dword ptr [rbp - 0x130], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e332: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11487;

    // 0x18040e3e9: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x3923c;

    // 0x18040e430: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e446: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v11962;

    // 0x18040e459: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x478;

    // 0x18040e45f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x4073d;

    // 0x18040e4b1: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18040e4d3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12190;

    // 0x18040e564: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v12441;

    // 0x18040e57c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12471;

    // 0x18040e583: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v12489;

    // 0x18040e5ac: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v12551;

    // 0x18040e5b6: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v12581;

    // 0x18040e5bd: and dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18040e5c6: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v12611;

    // 0x18040e5cf: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1d6d4;

    // 0x18040e5d7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v12655;

    // 0x18040e5de: mov dword ptr [rbp - 0x3c], r9d
    *(uint32_t*)0x7fff001fedf4 = 0x1d6d4;

    // 0x18040e613: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12727;

    // 0x18040e61a: cmp dword ptr [rbp - 0x1a0], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e636: mov dword ptr [rbp - 0x98], esi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18040e645: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v12802;

    // 0x18040e64e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e655: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e661: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e66a: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18040e672: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6a2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6a7: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v12972;

    // 0x18040e6b0: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6b6: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18040e6ec: cmp dword ptr [rbp - 0x1b8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e6f6: mov dword ptr [rbp - 0x34], edi
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18040e702: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e709: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18040e745: mov dword ptr [rbp - 0x114], r13d
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18040e765: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18040e76e: cmp dword ptr [rbp - 0x1ac], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e778: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18040e787: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e78c: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18040e7a2: mov dword ptr [rbp - 0x11c], edx
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x18040e7ad: mov dword ptr [rbp - 0x118], r10d
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18040e7ea: cmp dword ptr [rbp - 0x10], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e7f1: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18040e89f: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x1d6d4;

    // 0x18040e8ae: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040e912: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffc08a8;

    // 0x18040e91b: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffe2c57;

    // 0x18040ea0a: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0xc5;
    *(uint8_t*)0x7fff001feddd = 0x48;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint64_t*)0x7fff001fedd8 = v14203;

    // 0x18040eacd: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v14435;

    // 0x18040eadb: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v14452;

    // 0x18040eafa: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v14495;

    // 0x18040eb46: cmp r8, rax
    *(bytes<0>*)<sym> = 0x89249d96bfaa1347;

    // 0x18040eb7c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v14645;

    // 0x18040ebdc: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v14766;

    // 0x18040ebe8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14786;

    // 0x18040ec77: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v14950;

    // 0x18040ec91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde060236c0d0e2b6;

    // 0x18040ecd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3eda71b8a6f89f1f;

    // 0x18040ed1b: mov qword ptr [r15 + rcx], r14
    *(uint64_t*)0x7fff001fed58 = v15128;

    // 0x18040ed33: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7fc684c18e901eb;

    // 0x18040ed45: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v15182;

    // 0x18040ed78: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v15253;

    // 0x18040ee6d: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v15531;

    // 0x18040eeba: cmp r14, rcx
    *(bytes<0>*)<sym> = t353;

    // 0x18040eeef: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v15685;

    // 0x18040ef3d: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v15817;

    // 0x18040efb3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040efc7: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040efd1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040efe8: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x5cfd07a4;

    // 0x18040effa: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f02a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f044: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f073: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f07e: cmp r15d, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f08b: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f125: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t354;
    *(uint8_t*)0x7fff001fecae = t355;
    *(uint8_t*)0x7fff001fecad = t356;
    *(uint8_t*)0x7fff001fecac = t357;
    *(uint8_t*)0x7fff001fecab = t358;
    *(uint8_t*)0x7fff001fecaa = t359;
    *(uint8_t*)0x7fff001feca9 = t360;
    *(uint64_t*)0x7fff001feca8 = v16521;

    // 0x18040f201: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v16487;

    // 0x18040f20b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t361;
    *(uint8_t*)0x7fff001fedd6 = t362;
    *(uint8_t*)0x7fff001fedd5 = t363;
    *(uint8_t*)0x7fff001fedd4 = t364;
    *(uint8_t*)0x7fff001fedd3 = t365;
    *(uint8_t*)0x7fff001fedd2 = t366;
    *(uint8_t*)0x7fff001fedd1 = t367;
    *(uint64_t*)0x7fff001fedd0 = v16784;

    // 0x18040f288: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x4997;

    // 0x18040f2b2: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18040f2bc: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x30;

    // 0x18040f31b: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t368;
    *(uint8_t*)0x7fff001fecd6 = t369;
    *(uint8_t*)0x7fff001fecd5 = t370;
    *(uint8_t*)0x7fff001fecd4 = t371;
    *(uint8_t*)0x7fff001fecd3 = t372;
    *(uint8_t*)0x7fff001fecd2 = t373;
    *(uint8_t*)0x7fff001fecd1 = t374;
    *(uint64_t*)0x7fff001fecd0 = v17151;

    // 0x18040f386: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfc4c6dc4;

    // 0x18040f393: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v17320;

    // 0x18040f3a0: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f3a9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v17369;

    // 0x18040f3b1: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17277;

    // 0x18040f3bc: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfbb3923c;

    // 0x18040f3ce: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x6bdfbb8;

    // 0x18040f3fc: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffffffea;

    // 0x18040f405: test r15d, r15d
    *(bytes<0>*)<sym> = 0x16;

    // 0x18040f414: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f41d: cmp dword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f42d: cmp r13d, 0x10
    *(bytes<0>*)<sym> = 0x17;

    // 0x18040f43a: test ebx, ebx
    *(bytes<0>*)<sym> = 0x17;

    // 0x18040f448: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xffffffdf;

    // 0x18040f4b4: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v17802;

    // 0x18040f4c3: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v17824;

    // 0x18040f4d1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t375;
    *(uint8_t*)0x7fff001fedb6 = t376;
    *(uint8_t*)0x7fff001fedb5 = t377;
    *(uint8_t*)0x7fff001fedb4 = t378;
    *(uint8_t*)0x7fff001fedb3 = t379;
    *(uint8_t*)0x7fff001fedb2 = t380;
    *(uint8_t*)0x7fff001fedb1 = t381;
    *(uint64_t*)0x7fff001fedb0 = v17844;

    // 0x18040f4d9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t382;
    *(uint8_t*)0x7fff001fedce = t383;
    *(uint8_t*)0x7fff001fedcd = t384;
    *(uint8_t*)0x7fff001fedcc = t385;
    *(uint8_t*)0x7fff001fedcb = t386;
    *(uint8_t*)0x7fff001fedca = t387;
    *(uint8_t*)0x7fff001fedc9 = t388;
    *(uint64_t*)0x7fff001fedc8 = v17863;

    // 0x18040f50b: cmp dword ptr [rbp - 4], ecx
    *(bytes<0>*)<sym> = 0xfa06292c;

    // 0x18040f528: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f54a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfb1523ef;

    // 0x18040f55d: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x5ddfa78;

    // 0x18040f584: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0xfffffff8;

    // 0x18040f59c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f5e8: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18040f5f3: cmp r8d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x11;

    // 0x18040f664: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v18377;

    // 0x18040f66f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v18473;

    // 0x18040f67a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t389;
    *(uint8_t*)0x7fff001fedb6 = t390;
    *(uint8_t*)0x7fff001fedb5 = t391;
    *(uint8_t*)0x7fff001fedb4 = t392;
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint64_t*)0x7fff001fedb0 = v18495;

    // 0x18040f696: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t396;
    *(uint8_t*)0x7fff001feca6 = t397;
    *(uint8_t*)0x7fff001feca5 = t398;
    *(uint8_t*)0x7fff001feca4 = t399;
    *(uint8_t*)0x7fff001feca3 = t400;
    *(uint8_t*)0x7fff001feca2 = t401;
    *(uint8_t*)0x7fff001feca1 = t402;
    *(uint64_t*)0x7fff001feca0 = v18530;

    // 0x18040f6d1: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0xc6;
    *(uint8_t*)0x7fff001fee2e = 0xec;
    *(uint8_t*)0x7fff001fee2d = 0xf5;
    *(uint8_t*)0x7fff001fee2c = 0x3b;
    *(uint32_t*)0x7fff001fee2c = 0xc6ecf53b;

    // 0x18040f6ed: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v18605;

    // 0x18040f72b: mov dword ptr [rbp - 0xc8], edi
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18040f75e: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v18739;

    // 0x18040f770: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18657;

    // 0x18040f777: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f789: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f793: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v18824;

    // 0x18040f79d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v18843;

    // 0x18040f7a4: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v18761;

    // 0x18040f7bd: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f7cc: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f7fc: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f831: test r13d, r13d
    *(bytes<0>*)<sym> = 0x1;

    // 0x18040f83d: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f84a: cmp ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f869: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed58 = v19124;

    // 0x18040f86f: cmp dword ptr [rbp - 0x140], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f881: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f8e2: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v19331;

    // 0x18040f8fd: cmp dword ptr [rbp - 0x18], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f912: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x7623fa83;

    // 0x18040f926: cmp r8d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x1f0203d;

    // 0x18040f93f: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f95e: mov dword ptr [rbp - 0x140], ebx
    *(uint32_t*)0x7fff001fecf0 = 0x12;

    // 0x18040f973: cmp dword ptr [rbp - 0xd0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f99a: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f9c8: cmp dword ptr [rbp - 0x140], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18040f9f6: mov dword ptr [r10 + r14], r9d
    *(uint32_t*)0x7fff001fed58 = 0x24;

    // 0x18040f9fe: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x12;

    // 0x18040fa0f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x6b;
    *(uint8_t*)0x7fff001fee46 = 0xc2;
    *(uint8_t*)0x7fff001fee45 = 0x9a;
    *(uint8_t*)0x7fff001fee44 = 0xe5;
    *(uint8_t*)0x7fff001fee43 = 0x79;
    *(uint8_t*)0x7fff001fee42 = 0xcc;
    *(uint8_t*)0x7fff001fee41 = 0xcb;
    *(uint64_t*)0x7fff001fee40 = v19704;

    // 0x18040fa1a: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t403;
    *(uint8_t*)0x7fff001fee7e = t404;
    *(uint8_t*)0x7fff001fee7d = t405;
    *(uint8_t*)0x7fff001fee7c = t406;
    *(uint8_t*)0x7fff001fee7b = t407;
    *(uint8_t*)0x7fff001fee7a = t408;
    *(uint8_t*)0x7fff001fee79 = t409;
    *(uint64_t*)0x7fff001fee78 = v19717;

    // 0x18040fa23: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t410;
    *(uint8_t*)0x7fff001feebe = t411;
    *(uint8_t*)0x7fff001feebd = t412;
    *(uint8_t*)0x7fff001feebc = t413;
    *(uint8_t*)0x7fff001feebb = t414;
    *(uint8_t*)0x7fff001feeba = t415;
    *(uint8_t*)0x7fff001feeb9 = t416;
    *(uint64_t*)0x7fff001feeb8 = v19730;

    // 0x18040fa2f: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t417;
    *(uint8_t*)0x7fff001feec6 = t418;
    *(uint8_t*)0x7fff001feec5 = t419;
    *(uint8_t*)0x7fff001feec4 = t420;
    *(uint8_t*)0x7fff001feec3 = t421;
    *(uint8_t*)0x7fff001feec2 = t422;
    *(uint8_t*)0x7fff001feec1 = t423;
    *(uint64_t*)0x7fff001feec0 = v19743;

    // 0x18040fa3b: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t424;
    *(uint8_t*)0x7fff001fef0e = t425;
    *(uint8_t*)0x7fff001fef0d = t426;
    *(uint8_t*)0x7fff001fef0c = t427;
    *(uint8_t*)0x7fff001fef0b = t428;
    *(uint8_t*)0x7fff001fef0a = t429;
    *(uint8_t*)0x7fff001fef09 = t430;
    *(uint64_t*)0x7fff001fef08 = v19756;

    // 0x18040fa4a: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
    *(uint64_t*)0x7fff001fef60 = v19769;

    // 0x18040fa5e: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19790;

    // 0x18040facd: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v19926;

    // 0x18040fb23: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x91;
    *(uint8_t*)0x7fff001fefde = 0x54;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0x5f;
    *(uint8_t*)0x7fff001fefdb = 0xb9;
    *(uint8_t*)0x7fff001fefda = 0xfe;
    *(uint8_t*)0x7fff001fefd9 = 0xc2;
    *(uint64_t*)0x7fff001fefd8 = v20005;

    // 0x1805bce3f: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v20141;

    // 0x1805bce4e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x6b;
    *(uint8_t*)0x7fff001fed5e = 0xc2;
    *(uint8_t*)0x7fff001fed5d = 0x9a;
    *(uint8_t*)0x7fff001fed5c = 0xe5;
    *(uint8_t*)0x7fff001fed5b = 0x79;
    *(uint8_t*)0x7fff001fed5a = 0xcc;
    *(uint8_t*)0x7fff001fed59 = 0xcb;
    *(uint64_t*)0x7fff001fed58 = v20168;

    // 0x1805bce5a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t445;
    *(uint8_t*)0x7fff001fee0e = t446;
    *(uint8_t*)0x7fff001fee0d = t447;
    *(uint8_t*)0x7fff001fee0c = t448;
    *(uint8_t*)0x7fff001fee0b = t449;
    *(uint8_t*)0x7fff001fee0a = t450;
    *(uint8_t*)0x7fff001fee09 = t451;
    *(uint64_t*)0x7fff001fee08 = v20181;

    // 0x1805bce63: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t452;
    *(uint8_t*)0x7fff001fedc6 = t453;
    *(uint8_t*)0x7fff001fedc5 = t454;
    *(uint8_t*)0x7fff001fedc4 = t455;
    *(uint8_t*)0x7fff001fedc3 = t456;
    *(uint8_t*)0x7fff001fedc2 = t457;
    *(uint8_t*)0x7fff001fedc1 = t458;
    *(uint64_t*)0x7fff001fedc0 = v20194;

    // 0x1805bce71: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t459;
    *(uint8_t*)0x7fff001fedbe = t460;
    *(uint8_t*)0x7fff001fedbd = t461;
    *(uint8_t*)0x7fff001fedbc = t462;
    *(uint8_t*)0x7fff001fedbb = t463;
    *(uint8_t*)0x7fff001fedba = t464;
    *(uint8_t*)0x7fff001fedb9 = t465;
    *(uint64_t*)0x7fff001fedb8 = v20209;

    // 0x1805bce7d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t466;
    *(uint8_t*)0x7fff001fecee = t467;
    *(uint8_t*)0x7fff001feced = t468;
    *(uint8_t*)0x7fff001fecec = t469;
    *(uint8_t*)0x7fff001feceb = t470;
    *(uint8_t*)0x7fff001fecea = t471;
    *(uint8_t*)0x7fff001fece9 = t472;
    *(uint64_t*)0x7fff001fece8 = v20222;

    // 0x1805bce8c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t473;
    *(uint8_t*)0x7fff001fece6 = t474;
    *(uint8_t*)0x7fff001fece5 = t475;
    *(uint8_t*)0x7fff001fece4 = t476;
    *(uint8_t*)0x7fff001fece3 = t477;
    *(uint8_t*)0x7fff001fece2 = t478;
    *(uint8_t*)0x7fff001fece1 = t479;
    *(uint64_t*)0x7fff001fece0 = v20235;

    // 0x1805bce9b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v19702;

    // 0x1805bcebb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf09b6de5456a2cd2;

    // 0x1805bcee9: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20318;

    // 0x1805bcefd: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v20207;

    // 0x1805bcf0f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20366;

    // 0x1805bcf2e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x91;
    *(uint8_t*)0x7fff001fed76 = 0x54;
    *(uint8_t*)0x7fff001fed75 = 0x63;
    *(uint8_t*)0x7fff001fed74 = 0x5f;
    *(uint8_t*)0x7fff001fed73 = 0xb9;
    *(uint8_t*)0x7fff001fed72 = 0xfe;
    *(uint8_t*)0x7fff001fed71 = 0xc2;
    *(uint64_t*)0x7fff001fed70 = v20248;

    // 0x1805bcf5c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20335;

    // 0x1805bcf95: cmp rdx, rcx
    *(bytes<0>*)<sym> = v20482;

    // 0x1805bd058: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20732;

    // 0x1805bd09d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v20819;

    // 0x1805bd115: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x4;
    *(uint8_t*)0x7fff001fed06 = 0x64;
    *(uint8_t*)0x7fff001fed05 = 0x84;
    *(uint8_t*)0x7fff001fed04 = 0x47;
    *(uint8_t*)0x7fff001fed03 = 0xe9;
    *(uint8_t*)0x7fff001fed02 = 0xf9;
    *(uint8_t*)0x7fff001fed01 = 0x6b;
    *(uint64_t*)0x7fff001fed00 = v20957;

    // 0x1805bd158: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x61;
    *(uint8_t*)0x7fff001fecfe = 0x11;
    *(uint8_t*)0x7fff001fecfd = 0x4c;
    *(uint8_t*)0x7fff001fecfc = 0x9c;
    *(uint8_t*)0x7fff001fecfb = 0xc;
    *(uint8_t*)0x7fff001fecfa = 0xda;
    *(uint8_t*)0x7fff001fecf9 = 0xc2;
    *(uint64_t*)0x7fff001fecf8 = v21037;

    // 0x1805bd1a3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x65;
    *(uint8_t*)0x7fff001fed0e = 0x87;
    *(uint8_t*)0x7fff001fed0d = 0x98;
    *(uint8_t*)0x7fff001fed0c = 0xef;
    *(uint8_t*)0x7fff001fed0b = 0xe5;
    *(uint8_t*)0x7fff001fed0a = 0xa4;
    *(uint8_t*)0x7fff001fed09 = 0x37;
    *(uint64_t*)0x7fff001fed08 = v21131;

    // 0x1805bd1b6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21160;

    // 0x1805bd1d2: cmp esi, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd1ee: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd27a: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20480;

    // 0x1805bd305: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd3f5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3513352256208a1e;

    // 0x1805bd405: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21898;

    // 0x1805bd416: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v21928;

    // 0x1805bd421: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21955;

    // 0x1805bd428: mov ecx, dword ptr [r15 + rax]
    *(bytes<0>*)<sym> = t480;

    // 0x1805bd437: and eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1805bd439: add eax, eax
    *(bytes<0>*)<sym> = t482;

    // 0x1805bd43f: add r10d, 0x7fdc
    *(bytes<0>*)<sym> = t483;

    // 0x1805bd449: sub r10d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1805bd457: and ebx, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x1805bd45d: and r9d, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1805bd460: and r10d, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x1805bd466: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20465;

    // 0x1805bd471: shr ecx, 0xf
    *(bytes<0>*)<sym> = t488;

    // 0x1805bd476: and eax, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x1805bd479: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t490;
    *(uint8_t*)0x7fff001fee2a = t491;
    *(uint8_t*)0x7fff001fee29 = t492;
    *(uint32_t*)0x7fff001fee28 = v22087;

    // 0x1805bd47e: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd485: cmp bx, r9w
    *(bytes<0>*)<sym> = t493;

    // 0x1805bd492: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t494;
    *(uint8_t*)0x7fff001fee1e = t495;
    *(uint8_t*)0x7fff001fee1d = t496;
    *(uint8_t*)0x7fff001fee1c = t497;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v22075;

    // 0x1805bd496: shr ebx, 0xe
    *(bytes<0>*)<sym> = t498;

    // 0x1805bd4a7: and r11d, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x1805bd4b6: cmp r10w, r9w
    *(bytes<0>*)<sym> = t500;

    // 0x1805bd4bd: add ecx, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x1805bd4c0: add ecx, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1805bd4c5: sub ecx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x1805bd4c7: sub ecx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x1805bd4cd: shl ecx, 0xf
    *(bytes<0>*)<sym> = t505;

    // 0x1805bd4d0: or ecx, r10d
    *(bytes<0>*)<sym> = t506;

    // 0x1805bd4d3: and r13d, r8d
    *(bytes<0>*)<sym> = t507;

    // 0x1805bd4d6: and r9d, r8d
    *(bytes<0>*)<sym> = t508;

    // 0x1805bd4dc: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t509;

    // 0x1805bd4e7: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd4ee: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd4ff: cmp word ptr [rbp - 8], r13w
    *(bytes<0>*)<sym> = t510;

    // 0x1805bd508: add r14d, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1805bd50b: and r14d, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1805bd50e: cmp r14w, 1
    *(bytes<0>*)<sym> = t513;

    // 0x1805bd52d: shr r8d, 0x1d
    *(bytes<0>*)<sym> = t514;

    // 0x1805bd53a: cmp r9w, r13w
    *(bytes<0>*)<sym> = t515;

    // 0x1805bd542: add r11d, edx
    *(bytes<0>*)<sym> = t516;

    // 0x1805bd545: neg r11d
    *(bytes<0>*)<sym> = t517;

    // 0x1805bd548: test r11d, 0x7fff
    *(bytes<0>*)<sym> = t518;

    // 0x1805bd563: movzx eax, al
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1805bd566: shl eax, 0x1e
    *(bytes<0>*)<sym> = t521;

    // 0x1805bd569: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t522;

    // 0x1805bd56f: or ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1805bd581: and edx, edi
    *(bytes<0>*)<sym> = t524;

    // 0x1805bd583: add edx, edx
    *(bytes<0>*)<sym> = t525;

    // 0x1805bd589: add ebx, 0xfdc
    *(bytes<0>*)<sym> = t526;

    // 0x1805bd592: sub ebx, edx
    *(bytes<0>*)<sym> = t527;

    // 0x1805bd5a3: and r10d, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x1805bd5a6: and ebx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x1805bd5ac: shr r12d, 0xc
    *(bytes<0>*)<sym> = t530;

    // 0x1805bd5bc: cmp dx, ax
    *(bytes<0>*)<sym> = 0xf024;

    // 0x1805bd5c6: cmp ax, r10w
    *(bytes<0>*)<sym> = t531;

    // 0x1805bd5d3: shr edx, 0xb
    *(bytes<0>*)<sym> = t532;

    // 0x1805bd5e4: and r11d, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1805bd5f0: cmp bx, r10w
    *(bytes<0>*)<sym> = t534;

    // 0x1805bd5fb: add edi, r8d
    *(bytes<0>*)<sym> = t535;

    // 0x1805bd5fe: add edi, r13d
    *(bytes<0>*)<sym> = t536;

    // 0x1805bd604: and r15d, r8d
    *(bytes<0>*)<sym> = t537;

    // 0x1805bd607: sub edi, eax
    *(bytes<0>*)<sym> = t538;

    // 0x1805bd609: sub edi, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x1805bd60c: and r8d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x1805bd60f: shl edi, 0xc
    *(bytes<0>*)<sym> = t541;

    // 0x1805bd612: or edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1805bd614: mov dword ptr [rbp - 0x10], edi
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint32_t*)0x7fff001fee20 = v22835;

    // 0x1805bd61e: shr ebx, 0x18
    *(bytes<0>*)<sym> = t546;

    // 0x1805bd62b: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1805bd62e: cmp r9w, dx
    *(bytes<0>*)<sym> = 0xf001;

    // 0x1805bd639: add r12d, r13d
    *(bytes<0>*)<sym> = t547;

    // 0x1805bd63c: test r12d, 0xfff
    *(bytes<0>*)<sym> = t548;

    // 0x1805bd64a: cmp dx, r15w
    *(bytes<0>*)<sym> = t549;

    // 0x1805bd664: shr r10d, 0x17
    *(bytes<0>*)<sym> = t550;

    // 0x1805bd66b: cmp r8w, r15w
    *(bytes<0>*)<sym> = t551;

    // 0x1805bd673: add r11d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1805bd676: neg r11d
    *(bytes<0>*)<sym> = t553;

    // 0x1805bd679: test r11d, 0xfff
    *(bytes<0>*)<sym> = t554;

    // 0x1805bd695: movzx eax, sil
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x1805bd699: shl eax, 0x18
    *(bytes<0>*)<sym> = t557;

    // 0x1805bd6a5: and r10d, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1805bd6a8: or r10d, eax
    *(bytes<0>*)<sym> = t559;

    // 0x1805bd6ab: sub r10d, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x1805bd6b9: mov dword ptr [rbp - 0x10], r10d
    *(uint8_t*)0x7fff001fee23 = t561;
    *(uint8_t*)0x7fff001fee22 = t562;
    *(uint8_t*)0x7fff001fee21 = t563;
    *(uint32_t*)0x7fff001fee20 = v22553;

    // 0x1805bd79a: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xd5;
    *(uint8_t*)0x7fff001fed16 = 0x28;
    *(uint8_t*)0x7fff001fed15 = 0x23;
    *(uint8_t*)0x7fff001fed14 = 0xab;
    *(uint8_t*)0x7fff001fed13 = 0x92;
    *(uint8_t*)0x7fff001fed12 = 0x4a;
    *(uint8_t*)0x7fff001fed11 = 0x9f;
    *(uint64_t*)0x7fff001fed10 = v23372;

    // 0x1805bd7b3: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xef;
    *(uint8_t*)0x7fff001fed36 = 0x1a;
    *(uint8_t*)0x7fff001fed35 = 0xbf;
    *(uint8_t*)0x7fff001fed34 = 0xb5;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xee;
    *(uint8_t*)0x7fff001fed31 = 0xbd;
    *(uint64_t*)0x7fff001fed30 = v23407;

    // 0x1805bd7f9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb3;
    *(uint8_t*)0x7fff001fed3e = 0x30;
    *(uint8_t*)0x7fff001fed3d = 0x37;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x9a;
    *(uint8_t*)0x7fff001fed3a = 0x6f;
    *(uint8_t*)0x7fff001fed39 = 0xd6;
    *(uint64_t*)0x7fff001fed38 = v23487;

    // 0x1805bd80a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v23509;

    // 0x1805bd835: cmp rdx, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bd86a: or ebx, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x1805bd876: cmp r9, rdi
    *(bytes<0>*)<sym> = t565;

    // 0x1805bd879: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t566;
    *(uint8_t*)0x7fff001fed1e = t567;
    *(uint8_t*)0x7fff001fed1d = t568;
    *(uint8_t*)0x7fff001fed1c = t569;
    *(uint8_t*)0x7fff001fed1b = t570;
    *(uint8_t*)0x7fff001fed1a = t571;
    *(uint8_t*)0x7fff001fed19 = t572;
    *(uint64_t*)0x7fff001fed18 = v23644;

    // 0x1805bd884: mov dword ptr [rbp - 0x94], r11d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t573;
    *(uint32_t*)0x7fff001fed9c = t574;

    // 0x1805bd88b: cmp rdi, rdx
    *(bytes<0>*)<sym> = t575;

    // 0x1805bd891: adc edi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1805bd893: sub edi, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1805bd895: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t578;
    *(uint8_t*)0x7fff001fee1e = t579;
    *(uint8_t*)0x7fff001fee1d = t580;
    *(uint8_t*)0x7fff001fee1c = t581;
    *(uint8_t*)0x7fff001fee1b = t582;
    *(uint8_t*)0x7fff001fee1a = t583;
    *(uint8_t*)0x7fff001fee19 = t584;
    *(uint64_t*)0x7fff001fee18 = v23706;

    // 0x1805bd899: cmp r12, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1805bd89d: adc edi, -1
    *(bytes<0>*)<sym> = t585;

    // 0x1805bd8a3: cmp rax, r9
    *(bytes<0>*)<sym> = t586;

    // 0x1805bd8a6: adc edi, 0
    *(bytes<0>*)<sym> = t587;

    // 0x1805bd8a9: sub edi, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x1805bd982: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t589;
    *(uint8_t*)0x7fff001fed2e = t590;
    *(uint8_t*)0x7fff001fed2d = t591;
    *(uint8_t*)0x7fff001fed2c = t592;
    *(uint8_t*)0x7fff001fed2b = t593;
    *(uint8_t*)0x7fff001fed2a = t594;
    *(uint8_t*)0x7fff001fed29 = t595;
    *(uint64_t*)0x7fff001fed28 = v24014;

    // 0x1805bd993: shr r15d, 0x17
    *(bytes<0>*)<sym> = t596;

    // 0x1805bd997: and r15d, 1
    *(bytes<0>*)<sym> = t597;

    // 0x1805bd99b: mov dword ptr [rbp - 0x90], r15d
    *(uint8_t*)0x7fff001feda3 = t598;
    *(uint8_t*)0x7fff001feda2 = t599;
    *(uint8_t*)0x7fff001feda1 = t600;
    *(uint32_t*)0x7fff001feda0 = v24060;

    // 0x1805bd9b9: mov dword ptr [rbp - 0x8c], edx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t601;
    *(uint32_t*)0x7fff001feda4 = t602;

    // 0x1805bd9c7: movzx eax, al
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1805bd9ca: and eax, edx
    *(bytes<0>*)<sym> = t605;

    // 0x1805bd9cc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v24130;

    // 0x1805bd9da: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t613;
    *(uint8_t*)0x7fff001fee06 = t614;
    *(uint8_t*)0x7fff001fee05 = t615;
    *(uint8_t*)0x7fff001fee04 = t616;
    *(uint8_t*)0x7fff001fee03 = t617;
    *(uint8_t*)0x7fff001fee02 = t618;
    *(uint8_t*)0x7fff001fee01 = t619;
    *(uint64_t*)0x7fff001fee00 = v24152;

    // 0x1805bd9f0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t620;
    *(uint8_t*)0x7fff001fed46 = t621;
    *(uint8_t*)0x7fff001fed45 = t622;
    *(uint8_t*)0x7fff001fed44 = t623;
    *(uint8_t*)0x7fff001fed43 = t624;
    *(uint8_t*)0x7fff001fed42 = t625;
    *(uint8_t*)0x7fff001fed41 = t626;
    *(uint64_t*)0x7fff001fed40 = v24181;

    // 0x1805bda01: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v24198;

    // 0x1805bda0f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t627;
    *(uint8_t*)0x7fff001fed4e = t628;
    *(uint8_t*)0x7fff001fed4d = t629;
    *(uint8_t*)0x7fff001fed4c = t630;
    *(uint8_t*)0x7fff001fed4b = t631;
    *(uint8_t*)0x7fff001fed4a = t632;
    *(uint8_t*)0x7fff001fed49 = t633;
    *(uint64_t*)0x7fff001fed48 = v24218;

    // 0x1805bda1a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v24237;

    // 0x1805bda3e: cmp eax, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805bda44: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1805bda62: mov r8d, r11d
    *(bytes<0>*)<sym> = t634;

    // 0x1805bda65: and r8d, ecx
    *(bytes<0>*)<sym> = t635;
```
