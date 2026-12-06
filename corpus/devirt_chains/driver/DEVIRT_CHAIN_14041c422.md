# Devirtualized pseudocode — chain driver_14041c422

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c422` |
| seed | `0x33a620dd9857e0b0` |
| insns_emulated | `4000` |
| expected_insns | `9492` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14248f1ad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3363 |
| raw mem_writes | 3693 |
| stmts after lifting | 7056 |
| constant-only writes before fold | 5175 |
| constant-only writes after fold  | 5175 |
| byte-stores coalesced | 362 |
| stmts killed by DCE | 3677 |
| CSE duplicate RHS avoided | 150 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe9c8
   rip = 0x14248f1b3
```

## CSE common sub-expressions

```
    t1 = (v6610 * v6612)
    t2 = (v6614 - v6618)
    t3 = (v6628 * v6612)
    t4 = (v6630 + v6634)
    t5 = concat(0x0, v3920)
    t6 = zext<?>(v7855)
    t7 = zext<?>(v7858)
    t8 = (v7859 * v7838)
    t9 = (v7866 + v3288)
   t10 = concat(extract<63:8>(v9143), 0x0)
   t11 = -(v9718)
   t12 = (v9762 + v9732)
   t13 = (v9774 * v9718)
   t14 = (v9955 * v9951)
   t15 = (v9961 * v9951)
   t16 = (v9957 + v9949)
   t17 = (v9975 * v9949)
   t18 = (v9977 + v9963)
   t19 = concat(extract<63:8>(v10161), ~(extract<7:0>(v10161)))
   t20 = concat(extract<63:8>(v10161), (~(extract<7:0>(v10161)) | 0x1))
   t21 = zext<?>(v10173)
   t22 = (v10197 * v10199)
   t23 = (v10236 * v10232)
   t24 = (v10242 * v10232)
   t25 = (v10248 * v3832)
   t26 = (v10238 + v10230)
   t27 = (v10262 * v10230)
   t28 = (v10250 - v10230)
   t29 = (v10264 + v10244)
   t30 = (v10268 + v10244)
   t31 = -(v11159)
   t32 = -(v11173)
   t33 = (v11219 * v11159)
   t34 = (v11225 * v11159)
   t35 = (v11320 - v11327)
   t36 = (v11337 + v11329)
   t37 = (v11670 - v11543)
   t38 = (v11666 + v11672)
   t39 = (v11921 + v11672)
   t40 = (v17993 >> 0x2)
   t41 = zext<?>(v18002)
   t42 = (v18003 * v17985)
   t43 = zext<?>(v18029)
   t44 = zext<?>(v18077)
   t45 = zext<?>(v18084)
   t46 = zext<?>(v18101)
   t47 = zext<?>(v18111)
   t48 = zext<?>(v18119)
   t49 = zext<?>(v18128)
   t50 = zext<?>(v18137)
   t51 = zext<?>(v18140)
   t52 = zext<?>(v18151)
   t53 = zext<?>(v18156)
   t54 = zext<?>(v18164)
   t55 = zext<?>(v18172)
   t56 = zext<?>(v18191)
   t57 = zext<?>(v18194)
   t58 = zext<?>(v18217)
   t59 = zext<?>(v18248)
   t60 = zext<?>(v18251)
   t61 = zext<?>(v18348)
   t62 = zext<?>(v18374)
   t63 = concat(0x0, ((v18393 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v18408)
   t65 = zext<?>(v18416)
   t66 = zext<?>(v18421)
   t67 = zext<?>(v18430)
   t68 = concat(0x0, (((~(v18454) & ~(v18458)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v18464)
   t70 = zext<?>(v18475)
   t71 = zext<?>(v18484)
   t72 = zext<?>(v18495)
   t73 = zext<?>(v18503)
   t74 = zext<?>(v18520)
   t75 = zext<?>(v18535)
   t76 = zext<?>(v18598)
   t77 = zext<?>(v18601)
   t78 = zext<?>(v18624)
   t79 = zext<?>(v18653)
   t80 = zext<?>(v18656)
   t81 = zext<?>(v18766)
   t82 = concat(0x0, ((v18800 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, ((v18827 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v18838)
   t85 = zext<?>(v18841)
   t86 = zext<?>(v18849)
   t87 = zext<?>(v18932)
   t88 = zext<?>(v18941)
   t89 = zext<?>(v18949)
   t90 = zext<?>(v18954)
   t91 = zext<?>(v18962)
   t92 = zext<?>(v18993)
   t93 = concat(extract<63:16>(v18994), (extract<15:0>(v18460) + extract<15:0>(v18430)))
   t94 = concat(0x0, ((v19002 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v19006)
   t96 = zext<?>(v19009)
   t97 = concat(0x0, (((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v19036)
   t99 = zext<?>(v19046)
  t100 = zext<?>(v19057)
  t101 = zext<?>(v19066)
  t102 = zext<?>(v19077)
  t103 = zext<?>(v19089)
  t104 = zext<?>(v19097)
  t105 = zext<?>(v19114)
  t106 = zext<?>(v19129)
  t107 = zext<?>(v19168)
  t108 = zext<?>(v19171)
  t109 = zext<?>(v19206)
  t110 = zext<?>(v19209)
  t111 = concat(extract<63:8>(v19210), 0x0)
  t112 = concat(extract<63:8>(v19386), extract<7:0>(v19171))
  t113 = concat(0x2, ((v19410 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v19418)
  t115 = concat(extract<63:8>(v19419), (((v18827 == 1) ? 0x1 : 0x0) & v18405))
  t116 = zext<?>(v19428)
  t117 = concat(extract<63:8>(v19429), (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405)))
  t118 = concat(0x7fff001feb, ((v19443 == 1) ? 0x1 : 0x0))
  t119 = concat(0x7fff001feb, (((v19443 == 1) ? 0x1 : 0x0) & (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405))))
  t120 = zext<?>(v19454)
  t121 = zext<?>(v19462)
  t122 = concat(extract<63:8>(v19455), (extract<7:0>(v19454) | extract<7:0>((v19396 + v19396))))
  t123 = concat(0x0, (((v19002 == 1) ? 0x1 : 0x0) & v18990))
  t124 = concat(0x0, ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990)))
  t125 = zext<?>(v19486)
  t126 = concat(0x7fff001feb, ((((v19443 == 1) ? 0x1 : 0x0) & (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405))) | ((v19410 == 1) ? 0x1 : 0x0)))
  t127 = zext<?>(v19502)
  t128 = concat(extract<63:8>(v19429), ((v19516 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v19429), (((v19516 == 1) ? 0x1 : 0x0) & ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990))))
  t130 = concat(0x2, (((~(v19529) & ~(v19533)) == 1) ? 0x1 : 0x0))
  t131 = concat(0x2, ((((~(v19529) & ~(v19533)) == 1) ? 0x1 : 0x0) | (((v19516 == 1) ? 0x1 : 0x0) & ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990)))))
  t132 = concat(0x2, (((((~(v19529) & ~(v19533)) == 1) ? 0x1 : 0x0) | (((v19516 == 1) ? 0x1 : 0x0) & ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990)))) + (extract<7:0>(v19454) | extract<7:0>((v19396 + v19396)))))
  t133 = concat(0x7fff001feb, (((((v19443 == 1) ? 0x1 : 0x0) & (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405))) | ((v19410 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19171)))
  t134 = concat(0x7fff001feb, ((((((v19443 == 1) ? 0x1 : 0x0) & (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405))) | ((v19410 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19171)) - (((((~(v19529) & ~(v19533)) == 1) ? 0x1 : 0x0) | (((v19516 == 1) ? 0x1 : 0x0) & ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990)))) + (extract<7:0>(v19454) | extract<7:0>((v19396 + v19396))))))
  t135 = concat(0x7fff001feb, (((((((v19443 == 1) ? 0x1 : 0x0) & (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405))) | ((v19410 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19171)) - (((((~(v19529) & ~(v19533)) == 1) ? 0x1 : 0x0) | (((v19516 == 1) ? 0x1 : 0x0) & ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990)))) + (extract<7:0>(v19454) | extract<7:0>((v19396 + v19396))))) + 0x1))
  t136 = zext<?>(v19576)
  t137 = zext<?>(v19579)
  t138 = zext<?>(v19591)
  t139 = zext<?>(v19599)
  t140 = zext<?>(v20148)
  t141 = concat(0x0, extract<7:0>(v19171))
  t142 = zext<?>(v20682)
  t143 = concat(extract<63:8>(v20683), 0x0)
  t144 = zext<?>(v20718)
  t145 = concat(extract<63:8>(v20719), (extract<7:0>(v19171) & 0x3))
  t146 = concat(extract<63:8>(v20719), (0x2 * (extract<7:0>(v19171) & 0x3)))
  t147 = concat(0x0, (extract<7:0>(v19171) - (0x2 * (extract<7:0>(v19171) & 0x3))))
  t148 = zext<?>(v20911)
  t149 = zext<?>(v20938)
  t150 = zext<?>(v20961)
  t151 = zext<?>(v20980)
  t152 = concat(extract<63:8>(v20981), (extract<7:0>((0xc + v20736)) & 0x1f))
  t153 = concat(0x0, ((extract<7:0>(v19171) - (0x2 * (extract<7:0>(v19171) & 0x3))) + 0xb))
  t154 = concat(0x0, (((extract<7:0>(v19171) - (0x2 * (extract<7:0>(v19171) & 0x3))) + 0xb) & 0x1f))
  t155 = concat(extract<63:8>(v20962), ((v21011 == 0) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v20962), (((v21011 == 0) ? 0x1 : 0x0) - zext<?>(v21017)))
  t157 = concat(extract<63:8>(v20962), ((((v21011 == 0) ? 0x1 : 0x0) - zext<?>(v21017)) << 0x5))
  t158 = concat(extract<63:8>(v20962), (((((v21011 == 0) ? 0x1 : 0x0) - zext<?>(v21017)) << 0x5) | (extract<7:0>((0xc + v20736)) & 0x1f)))
  t159 = zext<?>(v21051)
  t160 = zext<?>(v21059)
  t161 = zext<?>(v21070)
  t162 = zext<?>(v21081)
  t163 = zext<?>(v21101)
  t164 = zext<?>(v21116)
  t165 = zext<?>(v21871)
  t166 = concat(0x0, (((~(v21876) & ~(v21880)) == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((~(v22114) & ~(v22118)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v22136)
  t169 = zext<?>(v22449)
  t170 = zext<?>(v22452)
  t171 = zext<?>(v22481)
  t172 = zext<?>(v22512)
  t173 = concat(0x0, ((v22572 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v22673)
  t175 = zext<?>(v22700)
  t176 = zext<?>(v22737)
  t177 = zext<?>(v22756)
  t178 = zext<?>(v22788)
  t179 = zext<?>(v22828)
  t180 = zext<?>(v22849)
  t181 = zext<?>(v22857)
  t182 = zext<?>(v22869)
  t183 = concat(0x0, (((~(v22895) & ~(v22899)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v22903)
  t185 = zext<?>(v22913)
  t186 = zext<?>(v22929)
  t187 = zext<?>(v22940)
  t188 = zext<?>(v22949)
  t189 = zext<?>(v22960)
  t190 = zext<?>(v22968)
  t191 = zext<?>(v22998)
  t192 = zext<?>(v23013)
  t193 = concat(0x0, (((~(v24344) & ~(v24348)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v24359)
  t195 = concat(0x0, ((v24382 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v24393)
  t197 = zext<?>(v24401)
  t198 = extract<63:56>(v2048)
  t199 = extract<55:48>(v2048)
  t200 = extract<47:40>(v2048)
  t201 = extract<39:32>(v2048)
  t202 = extract<31:24>(v2048)
  t203 = extract<23:16>(v2048)
  t204 = extract<15:8>(v2048)
  t205 = extract<63:56>(v2050)
  t206 = extract<55:48>(v2050)
  t207 = extract<47:40>(v2050)
  t208 = extract<39:32>(v2050)
  t209 = extract<31:24>(v2050)
  t210 = extract<23:16>(v2050)
  t211 = extract<15:8>(v2050)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2058)
  t220 = extract<55:48>(v2058)
  t221 = extract<47:40>(v2058)
  t222 = extract<39:32>(v2058)
  t223 = extract<31:24>(v2058)
  t224 = extract<23:16>(v2058)
  t225 = extract<15:8>(v2058)
  t226 = extract<63:56>(v2056)
  t227 = extract<55:48>(v2056)
  t228 = extract<47:40>(v2056)
  t229 = extract<39:32>(v2056)
  t230 = extract<31:24>(v2056)
  t231 = extract<23:16>(v2056)
  t232 = extract<15:8>(v2056)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2403)
  t262 = extract<55:48>(v2403)
  t263 = extract<47:40>(v2403)
  t264 = extract<39:32>(v2403)
  t265 = extract<31:24>(v2403)
  t266 = extract<23:16>(v2403)
  t267 = extract<15:8>(v2403)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2049)
  t276 = extract<55:48>(v2049)
  t277 = extract<47:40>(v2049)
  t278 = extract<39:32>(v2049)
  t279 = extract<31:24>(v2049)
  t280 = extract<23:16>(v2049)
  t281 = extract<15:8>(v2049)
  t282 = extract<63:56>(v3819)
  t283 = extract<55:48>(v3819)
  t284 = extract<47:40>(v3819)
  t285 = extract<39:32>(v3819)
  t286 = extract<31:24>(v3819)
  t287 = extract<23:16>(v3819)
  t288 = extract<15:8>(v3819)
  t289 = extract<63:56>(v3832)
  t290 = extract<55:48>(v3832)
  t291 = extract<47:40>(v3832)
  t292 = extract<39:32>(v3832)
  t293 = extract<31:24>(v3832)
  t294 = extract<23:16>(v3832)
  t295 = extract<15:8>(v3832)
  t296 = extract<63:56>(v3845)
  t297 = extract<55:48>(v3845)
  t298 = extract<47:40>(v3845)
  t299 = extract<39:32>(v3845)
  t300 = extract<31:24>(v3845)
  t301 = extract<23:16>(v3845)
  t302 = extract<15:8>(v3845)
  t303 = extract<63:56>(v3858)
  t304 = extract<55:48>(v3858)
  t305 = extract<47:40>(v3858)
  t306 = extract<39:32>(v3858)
  t307 = extract<31:24>(v3858)
  t308 = extract<23:16>(v3858)
  t309 = extract<15:8>(v3858)
  t310 = extract<63:56>(v3897)
  t311 = extract<55:48>(v3897)
  t312 = extract<47:40>(v3897)
  t313 = extract<39:32>(v3897)
  t314 = extract<31:24>(v3897)
  t315 = extract<23:16>(v3897)
  t316 = extract<15:8>(v3897)
  t317 = extract<63:56>(v3910)
  t318 = extract<55:48>(v3910)
  t319 = extract<47:40>(v3910)
  t320 = extract<39:32>(v3910)
  t321 = extract<31:24>(v3910)
  t322 = extract<23:16>(v3910)
  t323 = extract<15:8>(v3910)
  t324 = zext<?>(v3920)
  t325 = (v7855 & 0x1)
  t326 = extract<63:56>(v9913)
  t327 = extract<55:48>(v9913)
  t328 = extract<47:40>(v9913)
  t329 = extract<39:32>(v9913)
  t330 = extract<31:24>(v9913)
  t331 = extract<23:16>(v9913)
  t332 = extract<15:8>(v9913)
  t333 = extract<63:56>(v10063)
  t334 = extract<55:48>(v10063)
  t335 = extract<47:40>(v10063)
  t336 = extract<39:32>(v10063)
  t337 = extract<31:24>(v10063)
  t338 = extract<23:16>(v10063)
  t339 = extract<15:8>(v10063)
  t340 = (~(extract<7:0>(v10161)) | 0x1)
  t341 = zext<?>(v10172)
  t342 = extract<63:56>(v10209)
  t343 = extract<55:48>(v10209)
  t344 = extract<47:40>(v10209)
  t345 = extract<39:32>(v10209)
  t346 = extract<31:24>(v10209)
  t347 = extract<23:16>(v10209)
  t348 = extract<15:8>(v10209)
  t349 = extract<63:56>(v10344)
  t350 = extract<55:48>(v10344)
  t351 = extract<47:40>(v10344)
  t352 = extract<39:32>(v10344)
  t353 = extract<31:24>(v10344)
  t354 = extract<23:16>(v10344)
  t355 = extract<15:8>(v10344)
  t356 = extract<63:56>(v11299)
  t357 = extract<55:48>(v11299)
  t358 = extract<47:40>(v11299)
  t359 = extract<39:32>(v11299)
  t360 = extract<31:24>(v11299)
  t361 = extract<23:16>(v11299)
  t362 = extract<15:8>(v11299)
  t363 = extract<63:56>(v11543)
  t364 = extract<55:48>(v11543)
  t365 = extract<47:40>(v11543)
  t366 = extract<39:32>(v11543)
  t367 = extract<31:24>(v11543)
  t368 = extract<23:16>(v11543)
  t369 = extract<15:8>(v11543)
  t370 = extract<63:56>(v11562)
  t371 = extract<55:48>(v11562)
  t372 = extract<47:40>(v11562)
  t373 = extract<39:32>(v11562)
  t374 = extract<31:24>(v11562)
  t375 = extract<23:16>(v11562)
  t376 = extract<15:8>(v11562)
  t377 = extract<63:56>(v11973)
  t378 = extract<55:48>(v11973)
  t379 = extract<47:40>(v11973)
  t380 = extract<39:32>(v11973)
  t381 = extract<31:24>(v11973)
  t382 = extract<23:16>(v11973)
  t383 = extract<15:8>(v11973)
  t384 = extract<63:56>(v12206)
  t385 = extract<55:48>(v12206)
  t386 = extract<47:40>(v12206)
  t387 = extract<39:32>(v12206)
  t388 = extract<31:24>(v12206)
  t389 = extract<23:16>(v12206)
  t390 = extract<15:8>(v12206)
  t391 = extract<63:56>(v12246)
  t392 = extract<55:48>(v12246)
  t393 = extract<47:40>(v12246)
  t394 = extract<39:32>(v12246)
  t395 = extract<31:24>(v12246)
  t396 = extract<23:16>(v12246)
  t397 = extract<15:8>(v12246)
  t398 = extract<63:56>(v12259)
  t399 = extract<55:48>(v12259)
  t400 = extract<47:40>(v12259)
  t401 = extract<39:32>(v12259)
  t402 = extract<31:24>(v12259)
  t403 = extract<23:16>(v12259)
  t404 = extract<15:8>(v12259)
  t405 = extract<63:56>(v12380)
  t406 = extract<55:48>(v12380)
  t407 = extract<47:40>(v12380)
  t408 = extract<39:32>(v12380)
  t409 = extract<31:24>(v12380)
  t410 = extract<23:16>(v12380)
  t411 = extract<15:8>(v12380)
  t412 = extract<63:56>(v12439)
  t413 = extract<55:48>(v12439)
  t414 = extract<47:40>(v12439)
  t415 = extract<39:32>(v12439)
  t416 = extract<31:24>(v12439)
  t417 = extract<23:16>(v12439)
  t418 = extract<15:8>(v12439)
  t419 = extract<63:56>(v12478)
  t420 = extract<55:48>(v12478)
  t421 = extract<47:40>(v12478)
  t422 = extract<39:32>(v12478)
  t423 = extract<31:24>(v12478)
  t424 = extract<23:16>(v12478)
  t425 = extract<15:8>(v12478)
  t426 = extract<63:56>(v12493)
  t427 = extract<55:48>(v12493)
  t428 = extract<47:40>(v12493)
  t429 = extract<39:32>(v12493)
  t430 = extract<31:24>(v12493)
  t431 = extract<23:16>(v12493)
  t432 = extract<15:8>(v12493)
  t433 = extract<63:56>(v12519)
  t434 = extract<55:48>(v12519)
  t435 = extract<47:40>(v12519)
  t436 = extract<39:32>(v12519)
  t437 = extract<31:24>(v12519)
  t438 = extract<23:16>(v12519)
  t439 = extract<15:8>(v12519)
  t440 = extract<63:56>(v12532)
  t441 = extract<55:48>(v12532)
  t442 = extract<47:40>(v12532)
  t443 = extract<39:32>(v12532)
  t444 = extract<31:24>(v12532)
  t445 = extract<23:16>(v12532)
  t446 = extract<15:8>(v12532)
  t447 = extract<31:0>(v17995)
  t448 = extract<31:0>(v18005)
  t449 = (v18077 & 0x3ff)
  t450 = extract<31:24>(v18084)
  t451 = extract<23:16>(v18084)
  t452 = extract<15:8>(v18084)
  t453 = (v18029 & 0x3ff)
  t454 = (v18029 & 0xf6)
  t455 = (v18111 + v18111)
  t456 = -(v18119)
  t457 = extract<31:0>((v18044 + v18129))
  t458 = (v18137 + 0x2f6)
  t459 = extract<31:0>((v18044 + v18149))
  t460 = (v18151 & 0x3ff)
  t461 = (v18140 & 0x3ff)
  t462 = extract<31:0>(v18080)
  t463 = (v18191 >> 0xa)
  t464 = extract<63:56>(v18195)
  t465 = extract<55:48>(v18195)
  t466 = extract<47:40>(v18195)
  t467 = extract<39:32>(v18195)
  t468 = extract<31:24>(v18194)
  t469 = extract<23:16>(v18194)
  t470 = extract<15:8>(v18194)
  t471 = (v18194 & 0x3ff)
  t472 = extract<31:24>(v18217)
  t473 = extract<23:16>(v18217)
  t474 = extract<15:8>(v18217)
  t475 = extract<7:0>(v18217)
  t476 = (v18248 >> 0x9)
  t477 = extract<31:24>(v18251)
  t478 = extract<23:16>(v18251)
  t479 = extract<15:8>(v18251)
  t480 = (v18164 - 0x2f6)
  t481 = extract<31:0>(v18399)
  t482 = (v18156 >> 0x9)
  t483 = extract<31:0>((v18409 + (v18364 * 0x2)))
  t484 = (v18194 + extract<31:0>(v18399))
  t485 = (v18416 & 0xed)
  t486 = extract<31:24>(v18430)
  t487 = extract<23:16>(v18430)
  t488 = extract<15:8>(v18430)
  t489 = (extract<15:0>(v18172) - extract<15:0>(v18164))
  t490 = (0x276 + v18421)
  t491 = (v18464 - extract<31:0>(v18460))
  t492 = (v18475 - v18430)
  t493 = (v18484 << 0xa)
  t494 = (v18495 | v18172)
  t495 = extract<31:24>(v18503)
  t496 = extract<23:16>(v18503)
  t497 = extract<15:8>(v18503)
  t498 = (v18464 & 0x3ff)
  t499 = extract<31:24>(v18520)
  t500 = extract<23:16>(v18520)
  t501 = extract<15:8>(v18520)
  t502 = (v18484 & 0x3ff)
  t503 = extract<31:24>(v18535)
  t504 = extract<23:16>(v18535)
  t505 = extract<15:8>(v18535)
  t506 = extract<63:56>(v18080)
  t507 = extract<55:48>(v18080)
  t508 = extract<47:40>(v18080)
  t509 = extract<39:32>(v18080)
  t510 = extract<31:24>(v18080)
  t511 = extract<23:16>(v18080)
  t512 = extract<15:8>(v18080)
  t513 = (v18598 >> 0x14)
  t514 = extract<63:56>(v18602)
  t515 = extract<55:48>(v18602)
  t516 = extract<47:40>(v18602)
  t517 = extract<39:32>(v18602)
  t518 = extract<31:24>(v18601)
  t519 = extract<23:16>(v18601)
  t520 = extract<15:8>(v18601)
  t521 = (v18601 & 0x3ff)
  t522 = extract<31:24>(v18624)
  t523 = extract<23:16>(v18624)
  t524 = extract<15:8>(v18624)
  t525 = extract<7:0>(v18624)
  t526 = (v18653 >> 0x13)
  t527 = extract<31:24>(v18656)
  t528 = extract<23:16>(v18656)
  t529 = extract<15:8>(v18656)
  t530 = extract<7:0>(v18656)
  t531 = extract<31:24>(v18766)
  t532 = extract<23:16>(v18766)
  t533 = extract<15:8>(v18766)
  t534 = extract<7:0>(v18766)
  t535 = (v18520 - 0x276)
  t536 = extract<31:0>(v18806)
  t537 = (v18421 & 0x3ff)
  t538 = ((v18827 == 1) ? 0x1 : 0x0)
  t539 = extract<31:0>(v18829)
  t540 = (v18838 & extract<31:0>(v18399))
  t541 = (v18841 | extract<31:0>(v18806))
  t542 = (v18849 + v18601)
  t543 = (v18374 >> 0x9)
  t544 = extract<31:0>((v18942 + (v18924 * 0x2)))
  t545 = (v18949 & 0x1b1)
  t546 = extract<31:24>(v18962)
  t547 = extract<23:16>(v18962)
  t548 = extract<15:8>(v18962)
  t549 = extract<7:0>(v18962)
  t550 = extract<31:0>(v18460)
  t551 = extract<31:0>(v19004)
  t552 = (v19006 & extract<31:0>(v18460))
  t553 = (extract<15:0>(v18535) - extract<15:0>(v18520))
  t554 = (v19009 | extract<31:0>(v19034))
  t555 = (0x2d8 + v18932)
  t556 = (v19046 - v18962)
  t557 = (v19057 - v19036)
  t558 = (v19066 << 0x14)
  t559 = (v18503 & 0xfffff)
  t560 = (v19089 | v19077)
  t561 = extract<31:24>(v19097)
  t562 = extract<23:16>(v19097)
  t563 = extract<15:8>(v19097)
  t564 = (v19046 & 0x3ff)
  t565 = extract<31:24>(v19114)
  t566 = extract<23:16>(v19114)
  t567 = extract<15:8>(v19114)
  t568 = extract<7:0>(v19114)
  t569 = (v19066 & 0x3ff)
  t570 = extract<31:24>(v19129)
  t571 = extract<23:16>(v19129)
  t572 = extract<15:8>(v19129)
  t573 = extract<31:0>(v19166)
  t574 = (v19168 >> 0x1e)
  t575 = extract<63:56>(v19172)
  t576 = extract<55:48>(v19172)
  t577 = extract<47:40>(v19172)
  t578 = extract<39:32>(v19172)
  t579 = extract<31:24>(v19171)
  t580 = extract<23:16>(v19171)
  t581 = extract<15:8>(v19171)
  t582 = (v19206 >> 0x1d)
  t583 = extract<31:24>(v19209)
  t584 = extract<23:16>(v19209)
  t585 = extract<15:8>(v19209)
  t586 = extract<7:0>(v19209)
  t587 = (v19114 - 0x2d8)
  t588 = (v18932 & 0x3ff)
  t589 = (v18954 >> 0x9)
  t590 = extract<31:0>((v19396 + v19396))
  t591 = (v19036 + v18962)
  t592 = -(v19486)
  t593 = (v19502 & 0x3ff)
  t594 = (extract<15:0>(v19129) - extract<15:0>(v19114))
  t595 = (((((((v19443 == 1) ? 0x1 : 0x0) & (((v18800 == 1) ? 0x1 : 0x0) | (((v18827 == 1) ? 0x1 : 0x0) & v18405))) | ((v19410 == 1) ? 0x1 : 0x0)) + extract<7:0>(v19171)) - (((((~(v19529) & ~(v19533)) == 1) ? 0x1 : 0x0) | (((v19516 == 1) ? 0x1 : 0x0) & ((((~(v19028) & ~(v19032)) == 1) ? 0x1 : 0x0) | (((v19002 == 1) ? 0x1 : 0x0) & v18990)))) + (extract<7:0>(v19454) | extract<7:0>((v19396 + v19396))))) + 0x1)
  t596 = zext<?>(v19575)
  t597 = (v19576 << 0x1e)
  t598 = (v19097 & 0x3fffffff)
  t599 = (v19591 | v19579)
  t600 = extract<31:24>(v19599)
  t601 = extract<23:16>(v19599)
  t602 = extract<15:8>(v19599)
  t603 = extract<31:0>(v20146)
  t604 = extract<31:24>(v20146)
  t605 = extract<23:16>(v20146)
  t606 = extract<15:8>(v20146)
  t607 = extract<63:56>(v20351)
  t608 = extract<55:48>(v20351)
  t609 = extract<47:40>(v20351)
  t610 = extract<39:32>(v20351)
  t611 = extract<31:0>(v20674)
  t612 = extract<31:0>(v20710)
  t613 = (v20148 & 0x3ff)
  t614 = extract<31:24>(v20911)
  t615 = extract<23:16>(v20911)
  t616 = extract<15:8>(v20911)
  t617 = extract<31:24>((v20148 & 0x3ff))
  t618 = extract<23:16>((v20148 & 0x3ff))
  t619 = extract<15:8>((v20148 & 0x3ff))
  t620 = extract<63:56>(v20939)
  t621 = extract<55:48>(v20939)
  t622 = extract<47:40>(v20939)
  t623 = extract<39:32>(v20939)
  t624 = extract<31:24>(v20938)
  t625 = extract<23:16>(v20938)
  t626 = extract<15:8>(v20938)
  t627 = extract<63:56>(v20962)
  t628 = extract<55:48>(v20962)
  t629 = extract<47:40>(v20962)
  t630 = extract<39:32>(v20962)
  t631 = extract<31:24>(v20961)
  t632 = extract<23:16>(v20961)
  t633 = extract<15:8>(v20961)
  t634 = extract<31:0>((0xc + v20736))
  t635 = ((((extract<7:0>(v19171) - (0x2 * (extract<7:0>(v19171) & 0x3))) + 0xb) & 0x1f) - 0x1f)
  t636 = ((((extract<7:0>(v19171) - (0x2 * (extract<7:0>(v19171) & 0x3))) + 0xb) & 0x1f) - (extract<7:0>((0xc + v20736)) & 0x1f))
  t637 = (((((v21011 == 0) ? 0x1 : 0x0) - zext<?>(v21017)) << 0x5) | (extract<7:0>((0xc + v20736)) & 0x1f))
  t638 = (v20148 & 0x2d)
  t639 = (v21051 + v21051)
  t640 = (0x22d + v20148)
  t641 = (v21070 - v21059)
  t642 = (v21070 & 0x3ff)
  t643 = extract<31:24>(v21101)
  t644 = extract<23:16>(v21101)
  t645 = extract<15:8>(v21101)
  t646 = extract<7:0>(v21101)
  t647 = (v21081 & 0x3ff)
  t648 = extract<31:24>(v21116)
  t649 = extract<23:16>(v21116)
  t650 = extract<15:8>(v21116)
  t651 = extract<7:0>(v21116)
  t652 = extract<63:56>(v21259)
  t653 = extract<55:48>(v21259)
  t654 = extract<47:40>(v21259)
  t655 = extract<39:32>(v21259)
  t656 = (extract<15:0>(v18084) - extract<15:0>(v21871))
  t657 = (((~(v21876) & ~(v21880)) == 1) ? 0x1 : 0x0)
  t658 = extract<31:0>(v21882)
  t659 = -(extract<15:0>(v20911))
  t660 = extract<31:0>(v22120)
  t661 = (v18194 + v22449)
  t662 = (v22452 + extract<31:0>(v22120))
  t663 = (v22481 & 0x3ff)
  t664 = extract<31:24>(v22512)
  t665 = extract<23:16>(v22512)
  t666 = extract<15:8>(v22512)
  t667 = extract<7:0>(v22512)
  t668 = (v21101 - 0x22d)
  t669 = (v20938 >> 0x9)
  t670 = extract<63:56>(v22718)
  t671 = extract<55:48>(v22718)
  t672 = extract<47:40>(v22718)
  t673 = extract<39:32>(v22718)
  t674 = extract<31:24>(v22673)
  t675 = extract<23:16>(v22673)
  t676 = extract<15:8>(v22673)
  t677 = extract<31:0>((v22701 + (v22718 * 0x2)))
  t678 = (v22673 & 0x3ff)
  t679 = extract<31:24>(v22756)
  t680 = extract<23:16>(v22756)
  t681 = extract<15:8>(v22756)
  t682 = extract<7:0>(v22756)
  t683 = extract<63:56>(v22789)
  t684 = extract<55:48>(v22789)
  t685 = extract<47:40>(v22789)
  t686 = extract<39:32>(v22789)
  t687 = extract<31:24>(v22788)
  t688 = extract<23:16>(v22788)
  t689 = extract<15:8>(v22788)
  t690 = extract<63:56>(v22807)
  t691 = extract<55:48>(v22807)
  t692 = extract<47:40>(v22807)
  t693 = extract<39:32>(v22807)
  t694 = extract<31:24>(v22481)
  t695 = extract<23:16>(v22481)
  t696 = extract<15:8>(v22481)
  t697 = extract<63:56>(v22829)
  t698 = extract<55:48>(v22829)
  t699 = extract<47:40>(v22829)
  t700 = extract<39:32>(v22829)
  t701 = extract<31:24>(v22828)
  t702 = extract<23:16>(v22828)
  t703 = extract<15:8>(v22828)
  t704 = (v20961 >> 0x9)
  t705 = extract<31:0>((v22850 + (v22807 * 0x2)))
  t706 = extract<31:24>((v22850 + (v22807 * 0x2)))
  t707 = extract<23:16>((v22850 + (v22807 * 0x2)))
  t708 = extract<15:8>((v22850 + (v22807 * 0x2)))
  t709 = extract<7:0>((v22850 + (v22807 * 0x2)))
  t710 = (v22857 & 0x15d)
  t711 = extract<31:24>(v22869)
  t712 = extract<23:16>(v22869)
  t713 = extract<15:8>(v22869)
  t714 = extract<7:0>(v22869)
  t715 = (extract<15:0>(v21116) - extract<15:0>(v21101))
  t716 = extract<31:0>(v22901)
  t717 = extract<31:0>((v22807 + v22578))
  t718 = extract<63:56>(v22914)
  t719 = extract<55:48>(v22914)
  t720 = extract<47:40>(v22914)
  t721 = extract<39:32>(v22914)
  t722 = extract<31:24>((v22807 + v22578))
  t723 = extract<23:16>((v22807 + v22578))
  t724 = extract<15:8>((v22807 + v22578))
  t725 = (0x2ae + v22913)
  t726 = (v22929 - v22903)
  t727 = (v22940 - v22869)
  t728 = (v22949 << 0xa)
  t729 = (v22960 | v21116)
  t730 = extract<63:56>(v22969)
  t731 = extract<55:48>(v22969)
  t732 = extract<47:40>(v22969)
  t733 = extract<39:32>(v22969)
  t734 = extract<31:24>(v22968)
  t735 = extract<23:16>(v22968)
  t736 = extract<15:8>(v22968)
  t737 = (v22929 & 0x3ff)
  t738 = extract<31:24>(v22998)
  t739 = extract<23:16>(v22998)
  t740 = extract<15:8>(v22998)
  t741 = extract<7:0>(v22998)
  t742 = (v22949 & 0x3ff)
  t743 = extract<31:24>(v23013)
  t744 = extract<23:16>(v23013)
  t745 = extract<15:8>(v23013)
  t746 = extract<7:0>(v23013)
  t747 = extract<63:56>(v23122)
  t748 = extract<55:48>(v23122)
  t749 = extract<47:40>(v23122)
  t750 = extract<39:32>(v23122)
  t751 = (extract<15:0>(v18217) - extract<15:0>(v22756))
  t752 = (((~(v24344) & ~(v24348)) == 1) ? 0x1 : 0x0)
  t753 = extract<31:0>(v24350)
  t754 = (v24359 & 0x3ff)
  t755 = ((v24382 == 1) ? 0x1 : 0x0)
  t756 = extract<31:0>(v24384)
  t757 = (extract<31:0>(v24384) & v24359)
  t758 = (v24393 | extract<31:0>(v24350))
  t759 = extract<31:24>(v24401)
  t760 = extract<23:16>(v24401)
  t761 = extract<15:8>(v24401)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425a8b9e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14147a62f: mov rbp, rsp
    rbp = v2770;

    // 0x14147a645: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14147a64d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14147a659: mov rsi, rcx
    rsi = v2809;

    // 0x14147a65c: mov rbx, rcx
    rbx = v2809;

    // 0x14147a662: mov rax, rsi
    rax = v2815;

    // 0x14147a689: mov rdi, rsi
    rdi = v2856;

    // 0x14147a69a: mov rsi, r8
    rsi = v2805;

    // 0x14147a69d: mov r10, r8
    r10 = v2805;

    // 0x14147a6a0: xor rsi, rdx
    rsi = v2871;

    // 0x14147a6a7: mov rcx, rsi
    rcx = v2884;

    // 0x14147a6ae: mov r8, rsi
    r8 = v2884;

    // 0x14147a6d1: mov rsi, r10
    rsi = v2875;

    // 0x14147a6d4: mov r11, r10
    r11 = v2875;

    // 0x14147a6d7: xor rsi, rdx
    rsi = v2939;

    // 0x14147a6de: mov rcx, rsi
    rcx = v2952;

    // 0x14147a6e5: mov rdi, rsi
    rdi = v2952;

    // 0x14147a6f9: mov r10, r8
    r10 = v2935;

    // 0x14147a713: mov rdi, r11
    rdi = v2943;

    // 0x14147a716: xor rdi, rdx
    rdi = v3010;

    // 0x14147a71d: mov rcx, rdi
    rcx = v3021;

    // 0x14147a724: mov r8, rdi
    r8 = v3021;

    // 0x14147a75e: mov rdi, r11
    rdi = v2943;

    // 0x14147a765: xor rdi, rsi
    rdi = v3104;

    // 0x14147a76c: mov rcx, rdi
    rcx = v3126;

    // 0x14147a773: mov r8, rdi
    r8 = v3126;

    // 0x14147a794: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14147a804: mov rcx, rsi
    rcx = v3240;

    // 0x14147a831: mov r10, rcx
    r10 = v3342;

    // 0x14147a834: mov r13, rcx
    r13 = v3342;

    // 0x14147a837: xor r10, r8
    r10 = v3344;

    // 0x14147a83e: mov rcx, r10
    rcx = v3357;

    // 0x14147a845: mov r9, r10
    r9 = v3357;

    // 0x14147a859: mov rbx, r13
    rbx = v3348;

    // 0x14147a85c: xor rbx, r11
    rbx = v3386;

    // 0x14147a863: mov rcx, rbx
    rcx = v3397;

    // 0x14147a86a: mov rdx, rbx
    rdx = v3397;

    // 0x14147a8a3: mov r10, r13
    r10 = v3348;

    // 0x14147a8a6: xor r10, r9
    r10 = v3464;

    // 0x14147a8ad: mov rcx, r10
    rcx = v3486;

    // 0x14147a8b4: mov r11, r10
    r11 = v3486;

    // 0x14147a8df: mov r11, r13
    r11 = v3348;

    // 0x14147a8e2: xor r11, r10
    r11 = v3542;

    // 0x14147a8e9: mov rcx, r11
    rcx = v3553;

    // 0x14147a8f0: mov rbx, r11
    rbx = v3553;

    // 0x14147a922: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14147a931: mov rcx, r14
    rcx = v3288;

    // 0x14147a934: mov r14, qword ptr [rbp - 0x20]
    r14 = v2856;

    // 0x14147a988: mov r11, rax
    r11 = v3338;

    // 0x14147a9a7: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x14147a9b2: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x14147a9be: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x14147a9ca: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14147a9d6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14147aa03: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14147aa12: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14147aa1e: mov rax, qword ptr [rbp - 0xe8]
    rax = v2792;

    // 0x14147aa25: mov r9, qword ptr [rbp - 0x70]
    r9 = v2943;

    // 0x14147aa29: mov r10, qword ptr [rbp - 0x48]
    r10 = v2913;

    // 0x14147aa7d: add r8, rsi
    r8 = v4050;

    // 0x14147aaef: mov rsi, rax
    rsi = v4299;

    // 0x14147aaf5: mov r10, rdx
    r10 = v4308;

    // 0x14147aafe: mov rax, rsi
    rax = v4317;

    // 0x14147ab22: mov r15, rax
    r15 = v4339;

    // 0x14147ac19: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4339;

    // 0x14147ac27: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4321;

    // 0x14147acbe: add r9, rax
    r9 = v5018;

    // 0x14147acce: mov r14, rax
    r14 = v5047;

    // 0x14147ad14: mov rdx, r14
    rdx = v5054;

    // 0x14147ad33: mov r15, rdx
    r15 = v5162;

    // 0x14147ae90: mov r8, qword ptr [rbp - 0x58]
    r8 = v5370;

    // 0x14147aedb: mov rax, qword ptr [rbp - 0x88]
    rax = v5162;

    // 0x14147af14: mov r10, qword ptr [rbp - 0x58]
    r10 = v5799;

    // 0x14147b040: mov r11, rdi
    r11 = v6463;

    // 0x14147b046: mov rsi, rax
    rsi = v6386;

    // 0x14147b09f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3858;

    // 0x14147b0a6: imul rcx, rdx
    rcx = t1;

    // 0x14147b0ae: sub rcx, r9
    rcx = t2;

    // 0x14147b0bb: imul rax, rdx
    rax = t3;

    // 0x14147b0c6: add rax, rdi
    rax = t4;

    // 0x14147b0c9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4065;

    // 0x14147b0d1: add rax, rcx
    rax = v6620;

    // 0x14147b0d4: mov r10, qword ptr [rbp - 0x20]
    r10 = v2856;

    // 0x14147b0e6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4092;

    // 0x14147b0ea: mov rcx, rdx
    rcx = v6666;

    // 0x14147b0f0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3348;

    // 0x14147b0f7: add rsi, rdx
    rsi = v6666;

    // 0x14147b0fd: mov r8, rdx
    r8 = v6666;

    // 0x14147b10f: or r8, rsi
    r8 = v6687;

    // 0x14147b112: sub rdi, r8
    rdi = v6634;

    // 0x14147b11c: add rdi, r8
    rdi = v6741;

    // 0x14147b11f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3338;

    // 0x14147b149: mov rcx, rdx
    rcx = v6819;

    // 0x14147b160: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4105;

    // 0x14147b238: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4105;

    // 0x14147b2e2: mov r8, r11
    r8 = v7238;

    // 0x14147b2f3: mov rax, qword ptr [rbp - 0x68]
    rax = v2807;

    // 0x14147b2fa: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3240;

    // 0x14147b301: mov rax, r12
    rax = v7570;

    // 0x14147b325: mov r11, qword ptr [rbp - 0x40]
    r11 = v4065;

    // 0x14147b32d: add rax, rsi
    rax = v7602;

    // 0x14147b330: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2856;

    // 0x14147b3a1: mov r13, rdi
    r13 = v7806;

    // 0x14147b3a8: mov rdx, r12
    rdx = v7570;

    // 0x14147b3c2: or dl, byte ptr [rbp - 0x50]
    rdx = t5;

    // 0x14147b3c5: movzx edx, dl
    rdx = t6;

    // 0x14147b3c8: and edx, 1
    rdx = t7;

    // 0x14147b3cb: imul rdx, rcx
    rdx = t8;

    // 0x14147b3cf: add rdx, qword ptr [rbp - 0xa0]
    rdx = t9;

    // 0x14147b3e0: mov r14, qword ptr [rbp - 0x70]
    r14 = v2943;

    // 0x14147b3e4: mov r8, r14
    r8 = v7880;

    // 0x14147b3e7: xor r8, rdi
    r8 = v7878;

    // 0x14147b3ee: mov rcx, r8
    rcx = v7891;

    // 0x14147b3f5: mov rsi, r8
    rsi = v7891;

    // 0x14147b417: mov r10, r14
    r10 = v7880;

    // 0x14147b41a: xor r10, r9
    r10 = v7938;

    // 0x14147b421: mov rcx, r10
    rcx = v7949;

    // 0x14147b428: mov r8, r10
    r8 = v7949;

    // 0x14147b450: mov r10, r14
    r10 = v7880;

    // 0x14147b453: xor r10, r9
    r10 = v7999;

    // 0x14147b45a: mov rcx, r10
    rcx = v8010;

    // 0x14147b461: mov rsi, r10
    rsi = v8010;

    // 0x14147b4a4: mov r10, r14
    r10 = v7880;

    // 0x14147b4a7: mov r11, r14
    r11 = v7880;

    // 0x14147b4aa: xor r10, r8
    r10 = v8094;

    // 0x14147b4b1: mov rcx, r10
    rcx = v8107;

    // 0x14147b4b8: mov r14, r10
    r14 = v8107;

    // 0x14147b4e7: or rcx, r9
    rcx = v8074;

    // 0x14147b4f8: mov r10, r11
    r10 = v8098;

    // 0x14147b4fb: xor r10, r9
    r10 = v8199;

    // 0x14147b502: mov rcx, r10
    rcx = v8210;

    // 0x14147b509: mov r14, r10
    r14 = v8210;

    // 0x14147b54f: mov r9, rax
    r9 = v8302;

    // 0x14147b560: mov rdx, r11
    rdx = v8098;

    // 0x14147b563: xor rdx, rax
    rdx = v8322;

    // 0x14147b56a: mov rcx, rdx
    rcx = v8333;

    // 0x14147b571: mov r8, rdx
    r8 = v8333;

    // 0x14147b58c: mov rax, r8
    rax = v8373;

    // 0x14147b58f: sub rax, rdi
    rax = v8391;

    // 0x14147b59f: imul r8, r9
    r8 = v8403;

    // 0x14147b5a3: add r8, rdi
    r8 = v8411;

    // 0x14147b5b0: mov rsi, r10
    rsi = v8283;

    // 0x14147b5ba: mov rcx, rsi
    rcx = v8434;

    // 0x14147b5c1: mov rdx, rsi
    rdx = v8434;

    // 0x14147b5d5: mov r11, r10
    r11 = v8283;

    // 0x14147b5df: mov rcx, r10
    rcx = v8474;

    // 0x14147b5e6: mov r9, r10
    r9 = v8474;

    // 0x14147b618: mov rsi, r11
    rsi = v8465;

    // 0x14147b622: mov rcx, rsi
    rcx = v8552;

    // 0x14147b629: mov rdi, rsi
    rdi = v8552;

    // 0x14147b654: mov rdi, r11
    rdi = v8465;

    // 0x14147b665: mov rcx, rdi
    rcx = v8630;

    // 0x14147b66c: mov r10, rdi
    r10 = v8630;

    // 0x14147b690: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2807;

    // 0x14147b6a4: mov rbx, r10
    rbx = v8713;

    // 0x14147b6d0: mov r15, rdx
    r15 = v8740;

    // 0x14147b6d3: xor r15, r14
    r15 = v8744;

    // 0x14147b6da: mov rcx, r15
    rcx = v8755;

    // 0x14147b6e1: mov rsi, r15
    rsi = v8755;

    // 0x14147b6fc: mov r15, rdx
    r15 = v8740;

    // 0x14147b6ff: xor r15, r14
    r15 = v8795;

    // 0x14147b706: mov rcx, r15
    rcx = v8806;

    // 0x14147b70d: mov r12, r15
    r12 = v8806;

    // 0x14147b738: mov r12, rdx
    r12 = v8740;

    // 0x14147b73b: xor r12, r15
    r12 = v8862;

    // 0x14147b742: mov rcx, r12
    rcx = v8873;

    // 0x14147b749: mov r13, r12
    r13 = v8873;

    // 0x14147b774: xor rdx, r12
    rdx = v8929;

    // 0x14147b77b: mov rcx, rdx
    rcx = v8938;

    // 0x14147b782: mov r13, rdx
    r13 = v8938;

    // 0x14147b7b6: mov r14, r11
    r14 = v8465;

    // 0x14147b7c0: mov rcx, r14
    rcx = v9021;

    // 0x14147b7c7: mov rdi, r14
    rdi = v9021;

    // 0x14147b7e2: lea rsi, [r8 + rbx]
    rsi = v8415;

    // 0x14147b7e6: mov rcx, rdi
    rcx = v9061;

    // 0x14147b802: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2856;

    // 0x14147b808: mov rdx, rax
    rdx = v9123;

    // 0x14147b80f: mov rax, qword ptr [rbp - 0x50]
    rax = v3910;

    // 0x14147b813: and al, cl
    rax = t10;

    // 0x14147b815: mov r11, qword ptr [rbp - 0x40]
    r11 = v4065;

    // 0x14147b820: lea r9, [rsi + rdi]
    r9 = v9079;

    // 0x14147b846: mov r13, qword ptr [rbp - 0x48]
    r13 = v4092;

    // 0x14147b84a: mov r15, r13
    r15 = v9196;

    // 0x14147b84d: xor r15, r14
    r15 = v9194;

    // 0x14147b854: mov rcx, r15
    rcx = v9207;

    // 0x14147b85b: mov rdx, r15
    rdx = v9207;

    // 0x14147b865: add r9, rsi
    r9 = v9165;

    // 0x14147b87c: mov r14, r13
    r14 = v9196;

    // 0x14147b87f: xor r14, r9
    r14 = v9263;

    // 0x14147b886: mov rcx, r14
    rcx = v9274;

    // 0x14147b88d: mov r15, r14
    r15 = v9274;

    // 0x14147b8a6: mov r11, rax
    r11 = v9314;

    // 0x14147b8cb: mov r15, r13
    r15 = v9196;

    // 0x14147b8ce: xor r15, r14
    r15 = v9352;

    // 0x14147b8d5: mov rcx, r15
    rcx = v9363;

    // 0x14147b8dc: mov r12, r15
    r12 = v9363;

    // 0x14147b90b: mov rax, r13
    rax = v9196;

    // 0x14147b90e: xor rax, r15
    rax = v9422;

    // 0x14147b915: mov rcx, rax
    rcx = v9433;

    // 0x14147b91c: mov r12, rax
    r12 = v9433;

    // 0x14147b942: mov r15, rcx
    r15 = v9497;

    // 0x14147b958: mov r14, r13
    r14 = v9196;

    // 0x14147b95b: xor r14, r9
    r14 = v9517;

    // 0x14147b962: mov rcx, r14
    rcx = v9528;

    // 0x14147b969: mov r12, r14
    r12 = v9528;

    // 0x14147b98a: mov rax, r12
    rax = v9577;

    // 0x14147b990: sub rax, rbx
    rax = v9597;

    // 0x14147b993: sub rax, rsi
    rax = v9605;

    // 0x14147b996: sub rax, r10
    rax = v9613;

    // 0x14147b999: sub rax, rdi
    rax = v9621;

    // 0x14147b9a9: mov r12, qword ptr [rbp - 0x38]
    r12 = v9079;

    // 0x14147b9b4: add r12, rsi
    r12 = v9649;

    // 0x14147b9b7: add r12, rdi
    r12 = v9657;

    // 0x14147b9ba: add r12, r10
    r12 = v9665;

    // 0x14147b9c1: mov rsi, r15
    rsi = v9559;

    // 0x14147b9d1: add r12, rcx
    r12 = v9689;

    // 0x14147b9d8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8695;

    // 0x14147b9dc: mov r15, qword ptr [rbp - 0x118]
    r15 = v3819;

    // 0x14147b9f5: mov rdx, rax
    rdx = v9726;

    // 0x14147b9f8: sub rdx, r15
    rdx = t11;

    // 0x14147ba05: mov r8, qword ptr [rbp - 0x80]
    r8 = v7806;

    // 0x14147ba37: add r8, rdx
    r8 = t12;

    // 0x14147ba48: add rcx, r15
    rcx = v9718;

    // 0x14147ba4b: mov r13, qword ptr [rbp - 0x18]
    r13 = v9123;

    // 0x14147ba53: add rcx, r8
    rcx = v9780;

    // 0x14147ba56: sub rax, r8
    rax = v9726;

    // 0x14147ba59: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3348;

    // 0x14147ba64: imul rdx, r15
    rdx = t13;

    // 0x14147ba68: add rdx, rax
    rdx = v9816;

    // 0x14147ba6b: mov r8, rax
    r8 = v9802;

    // 0x14147ba6e: sub rax, r15
    rax = t11;

    // 0x14147ba71: add rax, r14
    rax = v9830;

    // 0x14147ba74: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9177;

    // 0x14147ba7c: add rcx, r8
    rcx = v9794;

    // 0x14147ba7f: sub rdx, r8
    rdx = v9820;

    // 0x14147ba82: sub rax, r8
    rax = v9838;

    // 0x14147ba85: mov r15, qword ptr [rbp - 0x20]
    r15 = v9314;

    // 0x14147ba8d: add rcx, rdx
    rcx = v9852;

    // 0x14147ba90: sub rax, rdx
    rax = v9868;

    // 0x14147ba9b: add rax, rcx
    rax = v9882;

    // 0x14147ba9e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2673;

    // 0x14147baac: mov r12, rcx
    r12 = v9921;

    // 0x14147baaf: mov rax, qword ptr [rbp - 0x10]
    rax = v8302;

    // 0x14147bab3: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3832;

    // 0x14147baba: imul rax, r9
    rax = v9949;

    // 0x14147bac8: imul rdx, rax
    rdx = t14;

    // 0x14147bad6: imul rcx, rax
    rcx = t15;

    // 0x14147bada: add rdx, r9
    rdx = t16;

    // 0x14147bae7: imul r8, r9
    r8 = t17;

    // 0x14147baeb: add r8, rcx
    r8 = t18;

    // 0x14147baee: mov rax, r13
    rax = v9788;

    // 0x14147baf1: mov r14, qword ptr [rbp - 0x30]
    r14 = v8695;

    // 0x14147baf5: or rax, r14
    rax = v9991;

    // 0x14147baf8: mov r9, rax
    r9 = v9993;

    // 0x14147baff: add rdx, r9
    rdx = v9967;

    // 0x14147bb02: sub rcx, r9
    rcx = v9963;

    // 0x14147bb05: sub r8, r9
    r8 = v9981;

    // 0x14147bb0c: add rdx, rcx
    rdx = v10006;

    // 0x14147bb0f: sub r8, rcx
    r8 = v10022;

    // 0x14147bb12: mov rcx, r15
    rcx = v9876;

    // 0x14147bb15: or rcx, rsi
    rcx = v9685;

    // 0x14147bb1c: add r8, rdx
    r8 = v10034;

    // 0x14147bb1f: mov rsi, r12
    rsi = v9945;

    // 0x14147bb27: mov rdx, rbx
    rdx = v9846;

    // 0x14147bb2a: mov r12, rbx
    r12 = v9846;

    // 0x14147bb2d: or rdx, r14
    rdx = v9991;

    // 0x14147bb30: or rdx, qword ptr [rbp - 0xa0]
    rdx = v8081;

    // 0x14147bb37: or rdx, qword ptr [rbp - 0x90]
    rdx = v8285;

    // 0x14147bb3e: or rdx, qword ptr [rbp - 0x60]
    rdx = v8170;

    // 0x14147bb42: or rdx, rcx
    rdx = v10052;

    // 0x14147bb45: or rdx, r13
    rdx = v9788;

    // 0x14147bb60: add rdx, r8
    rdx = v10136;

    // 0x14147bb6f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3910;

    // 0x14147bb73: not dl
    rdx = t19;

    // 0x14147bb75: or dl, byte ptr [rbp - 2]
    rdx = t20;

    // 0x14147bb78: movzx edx, dl
    rdx = t21;

    // 0x14147bb80: or rdx, rcx
    rdx = v10052;

    // 0x14147bb8d: mov r9, qword ptr [rbp - 0x120]
    r9 = v3845;

    // 0x14147bb94: imul r8, r9
    r8 = t22;

    // 0x14147bb9c: add r8, r9
    r8 = v10199;

    // 0x14147bba3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8302;

    // 0x14147bba7: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3858;

    // 0x14147bbae: imul rdx, r15
    rdx = v10230;

    // 0x14147bbbc: imul r8, rdx
    r8 = t23;

    // 0x14147bbca: imul r9, rdx
    r9 = t24;

    // 0x14147bbd8: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t25;

    // 0x14147bbe0: add r8, r15
    r8 = t26;

    // 0x14147bbed: imul rbx, r15
    rbx = t27;

    // 0x14147bbf1: sub rdx, r15
    rdx = t28;

    // 0x14147bbf4: add rbx, r9
    rbx = t29;

    // 0x14147bbf7: add rdx, r9
    rdx = t30;

    // 0x14147bbfe: add r8, rax
    r8 = v10254;

    // 0x14147bc01: sub rdx, rax
    rdx = v10284;

    // 0x14147bc04: sub rbx, rax
    rbx = v10276;

    // 0x14147bc0b: add r8, rdx
    r8 = v10296;

    // 0x14147bc0e: sub rbx, rdx
    rbx = v10312;

    // 0x14147bc15: add rbx, r8
    rbx = v10324;

    // 0x14147bc1f: mov r8, qword ptr [rbp - 0x70]
    r8 = v2943;

    // 0x14147bc23: sub r11, r8
    r11 = v9744;

    // 0x14147bc2e: sub rdi, rax
    rdi = v9750;

    // 0x14147bc35: mov r15, r13
    r15 = v9788;

    // 0x14147bc38: add rax, rdi
    rax = v10387;

    // 0x14147bc3b: add rdi, r11
    rdi = v10373;

    // 0x14147bc3e: sub r10, rdi
    r10 = v9756;

    // 0x14147bc41: sub r10, r8
    r10 = v10409;

    // 0x14147bc60: sub rcx, rdi
    rcx = v10427;

    // 0x14147bc63: sub rdx, rdi
    rdx = v10433;

    // 0x14147bc6a: mov r9, r12
    r9 = v10086;

    // 0x14147bc6d: add rax, r10
    rax = v10453;

    // 0x14147bc70: sub rcx, r10
    rcx = v10437;

    // 0x14147bc73: sub rdx, r10
    rdx = v10445;

    // 0x14147bc76: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9314;

    // 0x14147bc7e: add rax, rcx
    rax = v10485;

    // 0x14147bc81: sub rdx, rcx
    rdx = v10475;

    // 0x14147bc84: mov r13, qword ptr [rbp - 0x40]
    r13 = v9685;

    // 0x14147bc8c: add rdx, rax
    rdx = v10489;

    // 0x14147bc96: mov r10, rsi
    r10 = v10071;

    // 0x14147bc99: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6886;

    // 0x14147bc9f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6884;

    // 0x14147bcae: mov rcx, rdx
    rcx = v10545;

    // 0x14147bcd3: or rcx, rax
    rcx = v10607;

    // 0x14147bd00: mov r8, qword ptr [rbp - 0x130]
    r8 = v3871;

    // 0x14147bd07: sub rsi, r8
    rsi = v10623;

    // 0x14147bd12: sub rax, rcx
    rax = v10629;

    // 0x14147bd19: mov r12, r15
    r12 = v10391;

    // 0x14147bd1c: add rcx, rax
    rcx = v10663;

    // 0x14147bd1f: add rax, rsi
    rax = v10649;

    // 0x14147bd22: sub rdx, rax
    rdx = v10635;

    // 0x14147bd25: sub rdx, r8
    rdx = v10685;

    // 0x14147bd44: sub rsi, rax
    rsi = v10703;

    // 0x14147bd47: sub rdi, rax
    rdi = v10709;

    // 0x14147bd4e: mov r15, r9
    r15 = v10457;

    // 0x14147bd51: add rcx, rdx
    rcx = v10729;

    // 0x14147bd54: sub rsi, rdx
    rsi = v10713;

    // 0x14147bd57: sub rdi, rdx
    rdi = v10721;

    // 0x14147bd5e: add rcx, rsi
    rcx = v10759;

    // 0x14147bd61: sub rdi, rsi
    rdi = v10751;

    // 0x14147bd68: add rdi, rcx
    rdi = v10763;

    // 0x14147bd72: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8302;

    // 0x14147bd76: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3884;

    // 0x14147bd9d: add rax, rsi
    rax = v10804;

    // 0x14147bda0: sub rdx, rsi
    rdx = v10818;

    // 0x14147bda3: mov r10, qword ptr [rbp - 0x88]
    r10 = v8465;

    // 0x14147bdaa: lea rsi, [rdx + r10]
    rsi = v10838;

    // 0x14147bdb2: mov r9, r14
    r9 = v9991;

    // 0x14147bdb5: add rax, rsi
    rax = v10842;

    // 0x14147bdc2: mov rdi, r10
    rdi = v10838;

    // 0x14147bdc9: add rdi, rdx
    rdi = v10860;

    // 0x14147bdcc: sub rdi, rsi
    rdi = v10864;

    // 0x14147bdd9: mov r11, qword ptr [rbp - 0x48]
    r11 = v4092;

    // 0x14147bde1: add r8, rdx
    r8 = v10830;

    // 0x14147bde4: sub r8, rsi
    r8 = v10888;

    // 0x14147bdeb: add rcx, rdx
    rcx = v10830;

    // 0x14147bdee: add rdx, r11
    rdx = v10882;

    // 0x14147bdf1: sub rdx, rsi
    rdx = v10916;

    // 0x14147bdf4: sub rcx, rsi
    rcx = v10908;

    // 0x14147bdf7: mov r14, r12
    r14 = v10667;

    // 0x14147bdfe: add rax, rdi
    rax = v10942;

    // 0x14147be01: sub r8, rdi
    r8 = v10896;

    // 0x14147be04: sub rdx, rdi
    rdx = v10924;

    // 0x14147be07: sub rcx, rdi
    rcx = v10932;

    // 0x14147be0a: mov r12, r15
    r12 = v10733;

    // 0x14147be11: add rax, r8
    rax = v10980;

    // 0x14147be14: sub rdx, r8
    rdx = v10962;

    // 0x14147be17: sub rcx, r8
    rcx = v10970;

    // 0x14147be1e: add rax, rdx
    rax = v11008;

    // 0x14147be21: sub rcx, rdx
    rcx = v11000;

    // 0x14147be28: add rcx, rax
    rcx = v11012;

    // 0x14147be2b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4339;

    // 0x14147be32: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4120;

    // 0x14147be39: add rdx, rdi
    rdx = v11042;

    // 0x14147be3c: mov rax, qword ptr [rbp - 0x100]
    rax = v4321;

    // 0x14147be43: add rax, rax
    rax = v11052;

    // 0x14147be46: mov rsi, rdx
    rsi = v11044;

    // 0x14147be49: sub rsi, rax
    rsi = v11062;

    // 0x14147be54: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x14147be79: or rsi, rax
    rsi = v11127;

    // 0x14147bea6: mov r8, qword ptr [rbp - 0x138]
    r8 = v3897;

    // 0x14147bead: sub rdi, r8
    rdi = t31;

    // 0x14147beb4: lea rcx, [rdi + r8]
    rcx = v11159;

    // 0x14147beb8: sub rax, rcx
    rax = t32;

    // 0x14147bebf: add rcx, rax
    rcx = v11173;

    // 0x14147bec2: add rax, rdi
    rax = v11169;

    // 0x14147bec5: sub rdx, rax
    rdx = v11155;

    // 0x14147bec8: sub rdx, r8
    rdx = t31;

    // 0x14147bed5: imul rsi, r8
    rsi = t33;

    // 0x14147bee3: imul rdi, r8
    rdi = t34;

    // 0x14147bee7: sub rsi, rax
    rsi = v11221;

    // 0x14147beea: sub rdi, rax
    rdi = v11227;

    // 0x14147bef1: add rcx, rdx
    rcx = v11187;

    // 0x14147bef4: sub rsi, rdx
    rsi = v11231;

    // 0x14147bef7: sub rdi, rdx
    rdi = v11239;

    // 0x14147befe: add rcx, rsi
    rcx = v11251;

    // 0x14147bf01: sub rdi, rsi
    rdi = v11267;

    // 0x14147bf08: add rdi, rcx
    rdi = v11279;

    // 0x14147bf20: mov r9, qword ptr [rbp - 0x50]
    r9 = v3910;

    // 0x14147bf24: sub rax, r9
    rax = t35;

    // 0x14147bf31: add rsi, rax
    rsi = t36;

    // 0x14147bf3e: mov rdx, r10
    rdx = v10838;

    // 0x14147bf48: mov rcx, rdx
    rcx = v11358;

    // 0x14147bf4f: mov rax, rdx
    rax = v11358;

    // 0x14147bf66: mov rdx, r10
    rdx = v10838;

    // 0x14147bf70: mov rcx, rdx
    rcx = v11405;

    // 0x14147bf77: mov rbx, rdx
    rbx = v11405;

    // 0x14147bfb2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8302;

    // 0x14147bfb6: imul rax, rcx
    rax = v11464;

    // 0x14147bfc4: add r10, r8
    r10 = v11478;

    // 0x14147bfc7: imul r10, rcx
    r10 = v11480;

    // 0x14147bfd5: mov rcx, r15
    rcx = v11492;

    // 0x14147bfdb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8695;

    // 0x14147bffc: mov rdi, rsi
    rdi = v11339;

    // 0x14147c003: add r9, rdx
    r9 = v11327;

    // 0x14147c00a: sub rdi, rdx
    rdi = v11537;

    // 0x14147c011: add rcx, rax
    rcx = v11474;

    // 0x14147c014: mov rax, qword ptr [rbp - 0xb0]
    rax = v9061;

    // 0x14147c02b: mov rax, r14
    rax = v10940;

    // 0x14147c032: add rdi, rcx
    rdi = v11581;

    // 0x14147c042: mov rdx, r12
    rdx = v10978;

    // 0x14147c04c: sub r15, r14
    r15 = v11639;

    // 0x14147c074: sub r12, r9
    r12 = t37;

    // 0x14147c077: add rbx, r12
    rbx = t38;

    // 0x14147c07e: mov r9, qword ptr [rbp - 0x20]
    r9 = v9314;

    // 0x14147c086: sub r8, r11
    r8 = v11510;

    // 0x14147c091: sub r8, rax
    r8 = v11698;

    // 0x14147c0b1: sub r8, rcx
    r8 = v11721;

    // 0x14147c0bb: or r9, rdx
    r9 = v11633;

    // 0x14147c0be: mov rax, qword ptr [rbp - 0x48]
    rax = v4092;

    // 0x14147c0c2: mov rsi, rax
    rsi = v11783;

    // 0x14147c0cf: xor rsi, rcx
    rsi = v11787;

    // 0x14147c0d6: mov rcx, rsi
    rcx = v11796;

    // 0x14147c0dd: mov rdx, rsi
    rdx = v11796;

    // 0x14147c0e7: mov r11, qword ptr [rbp - 0x68]
    r11 = v11562;

    // 0x14147c0eb: sub r11, rbx
    r11 = v11825;

    // 0x14147c0fc: xor rax, rcx
    rax = v11839;

    // 0x14147c103: mov rcx, rax
    rcx = v11848;

    // 0x14147c106: mov r11, rax
    r11 = v11848;

    // 0x14147c154: add rax, r12
    rax = t39;

    // 0x14147c157: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11543;

    // 0x14147c15b: add rcx, rbx
    rcx = v11933;

    // 0x14147c15e: sub rax, rbx
    rax = v11925;

    // 0x14147c161: add rcx, r9
    rcx = v11935;

    // 0x14147c164: sub rax, r9
    rax = v11943;

    // 0x14147c167: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9685;

    // 0x14147c16f: add rax, rcx
    rax = v11951;

    // 0x14147c172: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x14147c181: mov rax, qword ptr [rbp - 0xa8]
    rax = v9577;

    // 0x14147c18b: sub rax, r14
    rax = v11996;

    // 0x14147c18e: sub rax, r15
    rax = v12004;

    // 0x14147c191: mov rcx, rax
    rcx = v12012;

    // 0x14147c1a1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3806;

    // 0x14147c1ab: add rdi, r14
    rdi = v12034;

    // 0x14147c1ae: add rdi, r15
    rdi = v12042;

    // 0x14147c1c2: add rcx, rax
    rcx = v12060;

    // 0x14147c1e9: sub r8, r13
    r8 = v11756;

    // 0x14147c1f7: add r10, qword ptr [rbp - 0x10]
    r10 = v12132;

    // 0x14147c1fb: add r10, qword ptr [rbp - 0x18]
    r10 = v12140;

    // 0x14147c1ff: add r10, qword ptr [rbp - 0x70]
    r10 = v12148;

    // 0x14147c203: add r10, r13
    r10 = v12156;

    // 0x14147c206: add r10, r8
    r10 = v12164;

    // 0x14147c221: pop rbp
    rbp = v2057;

    // 0x14248d008: mov rbp, rsp
    rbp = v12211;

    // 0x14248d00b: sub rsp, 0x468
    rsp = 0x7fff001fe9c8;

    // 0x14248d012: mov rax, qword ptr [r12]
    rax = v9697;

    // 0x14248d01d: mov rax, qword ptr [r12 + 8]
    rax = v9913;

    // 0x14248d029: mov rax, qword ptr [r12 + 0x30]
    rax = v10063;

    // 0x14248d035: mov rax, qword ptr [r12 + 0x48]
    rax = v10146;

    // 0x14248d041: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v12101;

    // 0x14248d05d: mov rdx, rax
    rdx = v12296;

    // 0x14248d060: mov r8, rax
    r8 = v12296;

    // 0x14248d0a7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v10209;

    // 0x14248d0c9: imul rax, rdx
    rax = v12312;

    // 0x14248d0cd: mov rdi, rdx
    rdi = v12412;

    // 0x14248d0da: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14248d0e9: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14248d0f8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14248d107: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v10344;

    // 0x14248d116: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10511;

    // 0x14248d11e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14248d12d: mov rcx, qword ptr [r12 + 0x128]
    rcx = v11032;

    // 0x14248d13c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v11299;

    // 0x14248d14b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11973;

    // 0x14248d15a: mov rcx, qword ptr [r12 + 0x198]
    rcx = v12072;

    // 0x14248d18a: mov rcx, r8
    rcx = v12300;

    // 0x14248d19d: imul rdx, rdi
    rdx = v12594;

    // 0x14248d1be: mov rcx, r8
    rcx = v12300;

    // 0x14248d1d1: imul rdx, rdi
    rdx = v12639;

    // 0x14248d1f2: mov rcx, r8
    rcx = v12300;

    // 0x14248d205: imul r11, rdi
    r11 = v12684;

    // 0x14248d21d: mov rcx, r8
    rcx = v12300;

    // 0x14248d230: imul r11, rdi
    r11 = v12736;

    // 0x14248d248: mov rcx, r8
    rcx = v12300;

    // 0x14248d25b: imul r11, rdi
    r11 = v12788;

    // 0x14248d28e: mov rax, r8
    rax = v12300;

    // 0x14248d291: mov r9, r8
    r9 = v12300;

    // 0x14248d294: sub rax, r10
    rax = v12860;

    // 0x14248d297: imul rax, rdi
    rax = v12864;

    // 0x14248d2ac: mov rax, r10
    rax = v12491;

    // 0x14248d2b2: mov rbx, rax
    rbx = v12891;

    // 0x14248d2b9: mov r11, r10
    r11 = v12491;

    // 0x14248d2e1: or r8, rax
    r8 = v12933;

    // 0x14248d2eb: mov rax, r9
    rax = v12862;

    // 0x14248d2f1: imul rax, rdi
    rax = v12996;

    // 0x14248d32a: or rcx, rax
    rcx = v13056;

    // 0x14248d32d: mov r8, rcx
    r8 = v13088;

    // 0x14248d339: mov r14, rsi
    r14 = v12616;

    // 0x14248d349: mov r12, rdx
    r12 = v12661;

    // 0x14248d34e: mov rdx, rcx
    rdx = v13130;

    // 0x14248d357: mov rax, r9
    rax = v12862;

    // 0x14248d35d: imul rax, rdi
    rax = v13165;

    // 0x14248d3ab: mov rsi, rcx
    rsi = v13289;

    // 0x14248d3bf: mov r10, r8
    r10 = v13311;

    // 0x14248d49e: mov r9, rax
    r9 = v13648;

    // 0x14248d4f7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13401;

    // 0x14248d4fe: mov rax, qword ptr [rbp - 0xe0]
    rax = v13289;

    // 0x14248d614: mov rax, qword ptr [rbp - 0x250]
    rax = v13110;

    // 0x14248d624: mov rcx, qword ptr [rbp - 0x290]
    rcx = v13132;

    // 0x14248d6c8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14216;

    // 0x14248d6cc: mov rdi, qword ptr [rbp - 0x120]
    rdi = v14238;

    // 0x14248d724: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12696;

    // 0x14248d756: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12491;

    // 0x14248d76f: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v12913;

    // 0x14248d77d: or rcx, rax
    rcx = v14654;

    // 0x14248d780: mov r9, rcx
    r9 = v14686;

    // 0x14248d78a: mov rax, rdx
    rax = v14648;

    // 0x14248d7c7: imul rcx, qword ptr [rbp - 0x100]
    rcx = v14780;

    // 0x14248d826: mov r10, rax
    r10 = v14905;

    // 0x14248d841: mov r14, r11
    r14 = v14943;

    // 0x14248d8fe: mov r15, r8
    r15 = v14569;

    // 0x14248d911: mov rbx, rdi
    rbx = v15278;

    // 0x14248d925: mov r10, r12
    r10 = v14741;

    // 0x14248d939: mov r12, r8
    r12 = v15329;

    // 0x14248d97b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14943;

    // 0x14248da95: mov rbx, qword ptr [rbp - 0x1d0]
    rbx = v14569;

    // 0x14248daa8: mov rsi, qword ptr [rbp - 0x288]
    rsi = v14741;

    // 0x14248db47: mov rax, qword ptr [rbp - 0x1b8]
    rax = v15885;

    // 0x14248db4e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v15863;

    // 0x14248dba6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12748;

    // 0x14248dbda: mov rax, qword ptr [rbp - 0x20]
    rax = v12491;

    // 0x14248dbf3: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v12913;

    // 0x14248dc01: or rcx, rax
    rcx = v16309;

    // 0x14248dc04: mov rsi, rcx
    rsi = v16341;

    // 0x14248dc11: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v12560;

    // 0x14248dc20: mov r14, rcx
    r14 = v16363;

    // 0x14248dc33: imul rax, qword ptr [rbp - 0x100]
    rax = v16396;

    // 0x14248dc8e: mov r10, rcx
    r10 = v16517;

    // 0x14248dd78: mov r10, rdi
    r10 = v16889;

    // 0x14248ddd3: mov rax, qword ptr [rbp - 0x28]
    rax = v16555;

    // 0x14248def0: mov rax, qword ptr [rbp - 0x130]
    rax = v16214;

    // 0x14248df05: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v12560;

    // 0x14248dfff: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12800;

    // 0x14248e04f: mov rax, qword ptr [rbp - 0x20]
    rax = v12491;

    // 0x14248e068: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v12913;

    // 0x14248e076: or rcx, rax
    rcx = v17922;

    // 0x14248e079: mov rdx, rcx
    rdx = v17954;

    // 0x14248e0a1: mov rax, qword ptr [rbp - 0x380]
    rax = v12380;

    // 0x14248e0a8: shr rax, 2
    rax = t40;

    // 0x14248e0ac: mov edi, eax
    rdi = t41;

    // 0x14248e0ae: imul rdi, rcx
    rdi = t42;

    // 0x14248e0be: lea esi, [r9 + rdi]
    rsi = t43;

    // 0x14248e0c2: mov r15, r9
    r15 = v17786;

    // 0x14248e0c5: mov eax, esi
    rax = t43;

    // 0x14248e0c9: sub esi, ecx
    rsi = t43;

    // 0x14248e0d5: imul rcx, qword ptr [rbp - 0x100]
    rcx = v18054;

    // 0x14248e0e4: mov ecx, edi
    rcx = t44;

    // 0x14248e0e6: mov r13, rdi
    r13 = v18005;

    // 0x14248e0ee: and ecx, edx
    rcx = t45;

    // 0x14248e0f0: mov r11d, ecx
    r11 = t45;

    // 0x14248e0f9: and eax, edx
    rax = t46;

    // 0x14248e0fb: mov ecx, esi
    rcx = t43;

    // 0x14248e0fd: and ecx, 0xf6
    rcx = t47;

    // 0x14248e103: add ecx, ecx
    rcx = t48;

    // 0x14248e105: neg ecx
    rcx = t49;

    // 0x14248e107: lea ebx, [rsi + rcx]
    rbx = t50;

    // 0x14248e10a: add ebx, 0x2f6
    rbx = t51;

    // 0x14248e115: lea edx, [rsi + rcx]
    rdx = t52;

    // 0x14248e11d: and esi, ecx
    rsi = t53;

    // 0x14248e11f: and edx, ecx
    rdx = t54;

    // 0x14248e121: and ebx, ecx
    rbx = t55;

    // 0x14248e130: mov r10d, r13d
    r10 = t56;

    // 0x14248e133: shr r10d, 0xa
    r10 = t57;

    // 0x14248e137: mov ecx, r10d
    rcx = t57;

    // 0x14248e13a: mov r14, r10
    r14 = v18195;

    // 0x14248e141: and ecx, r12d
    rcx = t58;

    // 0x14248e156: mov r10d, r13d
    r10 = t59;

    // 0x14248e159: shr r10d, 9
    r10 = t60;

    // 0x14248e181: lea eax, [r8 + r14]
    rax = t57;

    // 0x14248e18c: add eax, r10d
    rax = t57;

    // 0x14248e18f: mov r14d, eax
    r14 = t57;

    // 0x14248e192: and r14d, r12d
    r14 = t61;

    // 0x14248e195: sub eax, edi
    rax = t57;

    // 0x14248e197: sub eax, ecx
    rax = t57;

    // 0x14248e199: mov r10d, eax
    r10 = t57;

    // 0x14248e19c: and r10d, r12d
    r10 = t62;

    // 0x14248e1a9: setb r9b
    r9 = t63;

    // 0x14248e1b1: shr esi, 9
    rsi = t64;

    // 0x14248e1b4: lea ecx, [rsi + rax*2]
    rcx = t65;

    // 0x14248e1b7: mov esi, eax
    rsi = t57;

    // 0x14248e1b9: add esi, r9d
    rsi = t66;

    // 0x14248e1bc: and ecx, 0xed
    rcx = t67;

    // 0x14248e1cb: seta r12b
    r12 = t68;

    // 0x14248e1d4: add eax, esi
    rax = t69;

    // 0x14248e1d6: mov r11d, eax
    r11 = t69;

    // 0x14248e1d9: sub eax, r12d
    rax = t70;

    // 0x14248e1dc: sub eax, ecx
    rax = t71;

    // 0x14248e1de: mov ecx, eax
    rcx = t71;

    // 0x14248e1e0: shl eax, 0xa
    rax = t72;

    // 0x14248e1e3: or eax, ebx
    rax = t73;

    // 0x14248e1f0: and r11d, eax
    r11 = t74;

    // 0x14248e1fa: and ecx, eax
    rcx = t75;

    // 0x14248e204: mov rcx, r15
    rcx = v18032;

    // 0x14248e213: mov r9, rax
    r9 = v18567;

    // 0x14248e224: mov edx, r13d
    rdx = t76;

    // 0x14248e227: shr edx, 0x14
    rdx = t77;

    // 0x14248e22a: mov eax, edx
    rax = t77;

    // 0x14248e22c: mov r15, rdx
    r15 = v18602;

    // 0x14248e233: and eax, ebx
    rax = t78;

    // 0x14248e244: mov eax, r13d
    rax = t79;

    // 0x14248e247: shr eax, 0x13
    rax = t80;

    // 0x14248e26d: mov rax, qword ptr [rbp - 0x10]
    rax = v18288;

    // 0x14248e28f: lea eax, [r9 + r15]
    rax = t77;

    // 0x14248e293: add eax, r8d
    rax = t77;

    // 0x14248e296: mov edx, eax
    rdx = t77;

    // 0x14248e29d: and edx, ebx
    rdx = t81;

    // 0x14248e2a2: sub eax, ecx
    rax = t77;

    // 0x14248e2af: setb r9b
    r9 = t82;

    // 0x14248e2c2: sete cl
    rcx = t83;

    // 0x14248e2c8: mov r15d, ecx
    r15 = t84;

    // 0x14248e2cb: and r15d, dword ptr [rbp - 0x18]
    r15 = t85;

    // 0x14248e2cf: or r15d, r9d
    r15 = t86;

    // 0x14248e2fa: sub eax, r14d
    rax = t77;

    // 0x14248e2fd: add r15d, eax
    r15 = t87;

    // 0x14248e300: shr r10d, 9
    r10 = t88;

    // 0x14248e304: lea ecx, [r10 + rax*2]
    rcx = t89;

    // 0x14248e308: mov r11d, eax
    r11 = t77;

    // 0x14248e30b: and r11d, ebx
    r11 = t90;

    // 0x14248e30e: and ecx, 0x1b1
    rcx = t91;

    // 0x14248e314: mov edx, ecx
    rdx = t91;

    // 0x14248e325: mov eax, r12d
    rax = t92;

    // 0x14248e328: add ax, word ptr [rbp - 0x50]
    rax = t93;

    // 0x14248e32c: sete dil
    rdi = t94;

    // 0x14248e330: mov r10d, edi
    r10 = t95;

    // 0x14248e333: and r10d, r12d
    r10 = t96;

    // 0x14248e339: mov eax, dword ptr [rbp - 0x148]
    rax = t74;

    // 0x14248e343: seta r12b
    r12 = t97;

    // 0x14248e347: or r10d, r12d
    r10 = t98;

    // 0x14248e34f: add ecx, r15d
    rcx = t99;

    // 0x14248e352: mov esi, ecx
    rsi = t99;

    // 0x14248e354: sub ecx, edx
    rcx = t100;

    // 0x14248e356: sub ecx, r10d
    rcx = t101;

    // 0x14248e359: mov edx, ecx
    rdx = t101;

    // 0x14248e35b: shl ecx, 0x14
    rcx = t102;

    // 0x14248e363: mov eax, dword ptr [rbp - 0xc0]
    rax = t73;

    // 0x14248e369: and eax, ebx
    rax = t103;

    // 0x14248e36b: or eax, ecx
    rax = t104;

    // 0x14248e378: and esi, eax
    rsi = t105;

    // 0x14248e380: and edx, eax
    rdx = t106;

    // 0x14248e388: mov rbx, qword ptr [rbp - 0x128]
    rbx = v18032;

    // 0x14248e398: mov rcx, qword ptr [rbp - 0x178]
    rcx = v18080;

    // 0x14248e39f: mov eax, ecx
    rax = t107;

    // 0x14248e3a1: shr eax, 0x1e
    rax = t108;

    // 0x14248e3b3: mov ebx, ecx
    rbx = t109;

    // 0x14248e3b5: shr ebx, 0x1d
    rbx = t110;

    // 0x14248e3c2: mov eax, dword ptr [rbp - 0x5c]
    rax = t81;

    // 0x14248e3cc: seta bl
    rbx = t111;

    // 0x14248e401: mov rax, qword ptr [rbp - 0xb0]
    rax = v12841;

    // 0x14248e408: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v12872;

    // 0x14248e40f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12491;

    // 0x14248e439: mov rax, qword ptr [rbp - 0x58]
    rax = v19172;

    // 0x14248e43d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19148;

    // 0x14248e441: lea edx, [rcx + rax]
    rdx = t108;

    // 0x14248e444: add dl, r8b
    rdx = t112;

    // 0x14248e447: sub dl, bl
    rdx = t112;

    // 0x14248e44e: mov r8d, dword ptr [rbp - 0xcc]
    r8 = t105;

    // 0x14248e458: setb cl
    rcx = t113;

    // 0x14248e45b: mov esi, dword ptr [rbp - 0x3c]
    rsi = t114;

    // 0x14248e45e: and sil, byte ptr [rbp - 0x18]
    rsi = t115;

    // 0x14248e462: mov eax, dword ptr [rbp - 0xf0]
    rax = t116;

    // 0x14248e468: or al, sil
    rax = t117;

    // 0x14248e472: sete bl
    rbx = t118;

    // 0x14248e475: and bl, al
    rbx = t119;

    // 0x14248e477: shr r11d, 9
    r11 = t120;

    // 0x14248e47b: lea esi, [rdx + rdx]
    rsi = t121;

    // 0x14248e47e: or r11b, sil
    r11 = t122;

    // 0x14248e481: and dil, byte ptr [rbp - 0x238]
    rdi = t123;

    // 0x14248e488: or r12b, dil
    r12 = t124;

    // 0x14248e48b: add r10d, dword ptr [rbp - 0x190]
    r10 = t125;

    // 0x14248e492: or bl, cl
    rbx = t126;

    // 0x14248e494: neg r10d
    r10 = t127;

    // 0x14248e49e: sete al
    rax = t128;

    // 0x14248e4a1: and al, r12b
    rax = t129;

    // 0x14248e4ac: seta cl
    rcx = t130;

    // 0x14248e4af: or cl, al
    rcx = t131;

    // 0x14248e4b1: add cl, r11b
    rcx = t132;

    // 0x14248e4b4: add bl, dl
    rbx = t133;

    // 0x14248e4b6: sub bl, cl
    rbx = t134;

    // 0x14248e4b8: inc bl
    rbx = t135;

    // 0x14248e4ba: movzx eax, bl
    rax = t136;

    // 0x14248e4bd: shl eax, 0x1e
    rax = t137;

    // 0x14248e4c5: mov edx, dword ptr [rbp - 0xc0]
    rdx = t104;

    // 0x14248e4cb: and edx, ecx
    rdx = t138;

    // 0x14248e4cd: or edx, eax
    rdx = t139;

    // 0x14248e4df: mov r14, qword ptr [rbp - 0x180]
    r14 = v12285;

    // 0x14248e4e9: mov r15, qword ptr [rbp - 0x20]
    r15 = v12491;

    // 0x14248e4fe: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12891;

    // 0x14248e505: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v12913;

    // 0x14248e51f: mov rsi, rdx
    rsi = v19662;

    // 0x14248e522: mov r9, qword ptr [rbp - 0x280]
    r9 = v12452;

    // 0x14248e533: add rsi, rcx
    rsi = v19682;

    // 0x14248e536: mov r8, qword ptr [rbp - 0x370]
    r8 = v12367;

    // 0x14248e555: sub rdx, rsi
    rdx = v19732;

    // 0x14248e55b: add r10, rsi
    r10 = v19748;

    // 0x14248e566: add r10, rdx
    r10 = v19756;

    // 0x14248e5b2: add rcx, rdx
    rcx = v19833;

    // 0x14248e5bc: mov rax, r15
    rax = v19625;

    // 0x14248e5c9: mov rcx, rax
    rcx = v19874;

    // 0x14248e5cc: mov rax, r11
    rax = v19648;

    // 0x14248e5d6: or rax, rcx
    rax = v19889;

    // 0x14248e5e0: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v14569;

    // 0x14248e5e7: mov rdx, qword ptr [rbp - 0x130]
    rdx = v16214;

    // 0x14248e5f2: mov r14, qword ptr [rbp - 0x80]
    r14 = v13130;

    // 0x14248e5f6: mov r13, qword ptr [rbp - 0x1a0]
    r13 = v12560;

    // 0x14248e5fd: mov r12, qword ptr [rbp - 0x128]
    r12 = v18032;

    // 0x14248e61f: mov rcx, qword ptr [rbp - 0x250]
    rcx = v13110;

    // 0x14248e63c: mov r11, qword ptr [rbp - 0x290]
    r11 = v13132;

    // 0x14248e66c: mov r11, r13
    r11 = v19934;

    // 0x14248e67d: mov r14, qword ptr [rbp - 0x178]
    r14 = v18080;

    // 0x14248e684: lea r10d, [rax + r14]
    r10 = t140;

    // 0x14248e68a: sub r10d, ebx
    r10 = t140;

    // 0x14248e6a1: sub r10d, edi
    r10 = t140;

    // 0x14248e6ba: sub r10d, r8d
    r10 = t140;

    // 0x14248e6c8: mov r8, qword ptr [rbp - 0x288]
    r8 = v14741;

    // 0x14248e6cf: lea ecx, [r10 + r8]
    rcx = t140;

    // 0x14248e6d3: sub ecx, eax
    rcx = t140;

    // 0x14248e6dc: sub r10d, eax
    r10 = t140;

    // 0x14248e6df: mov r15d, r10d
    r15 = t140;

    // 0x14248e6e8: mov r9d, ecx
    r9 = t140;

    // 0x14248e6eb: sub ecx, r10d
    rcx = t140;

    // 0x14248e6f5: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v17476;

    // 0x14248e6ff: mov r12, qword ptr [rbp - 0x120]
    r12 = v14238;

    // 0x14248e714: mov rcx, qword ptr [rbp - 0x360]
    rcx = v17454;

    // 0x14248e71f: mov r13, qword ptr [rbp - 0x68]
    r13 = v14216;

    // 0x14248e723: mov rsi, qword ptr [rbp - 0x118]
    rsi = v17535;

    // 0x14248e737: mov r10, qword ptr [rbp - 0x168]
    r10 = v15863;

    // 0x14248e74b: mov r12, qword ptr [rbp - 0x50]
    r12 = v19148;

    // 0x14248e775: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19172;

    // 0x14248e779: add al, cl
    rax = t141;

    // 0x14248e77b: sub al, sil
    rax = t141;

    // 0x14248e78a: sub al, r14b
    rax = t141;

    // 0x14248e796: sub al, r10b
    rax = t141;

    // 0x14248e79d: sub al, bl
    rax = t141;

    // 0x14248e79f: mov ebx, eax
    rbx = t142;

    // 0x14248e7a1: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v15885;

    // 0x14248e7a8: and bl, cl
    rbx = t143;

    // 0x14248e7aa: add bl, bl
    rbx = t143;

    // 0x14248e7ac: add al, cl
    rax = t141;

    // 0x14248e7ae: sub al, bl
    rax = t141;

    // 0x14248e7b0: mov ebx, eax
    rbx = t144;

    // 0x14248e7b2: and bl, 3
    rbx = t145;

    // 0x14248e7b5: add bl, bl
    rbx = t146;

    // 0x14248e7b7: sub al, bl
    rax = t147;

    // 0x14248e7c7: imul r8, qword ptr [rbp - 0x100]
    r8 = v20746;

    // 0x14248e7e3: mov r8, qword ptr [rbp - 0x38]
    r8 = v19981;

    // 0x14248e7f1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v20050;

    // 0x14248e808: mov rcx, qword ptr [rbp - 0x10]
    rcx = v20167;

    // 0x14248e815: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20226;

    // 0x14248e825: mov rcx, qword ptr [rbp - 0x80]
    rcx = v20277;

    // 0x14248e82f: and r9d, ebx
    r9 = t148;

    // 0x14248e83f: and r15d, ebx
    r15 = t149;

    // 0x14248e849: mov r9, qword ptr [rbp - 0x238]
    r9 = v20351;

    // 0x14248e850: mov ecx, r9d
    rcx = t140;

    // 0x14248e853: and ecx, ebx
    rcx = t150;

    // 0x14248e85c: lea ebx, [rax + 0xc]
    rbx = t151;

    // 0x14248e85f: and bl, 0x1f
    rbx = t152;

    // 0x14248e862: add al, 0xb
    rax = t153;

    // 0x14248e864: and al, 0x1f
    rax = t154;

    // 0x14248e868: setne cl
    rcx = t155;

    // 0x14248e86d: sbb cl, 0
    rcx = t156;

    // 0x14248e870: shl cl, 5
    rcx = t157;

    // 0x14248e873: or cl, bl
    rcx = t158;

    // 0x14248e87b: mov eax, r9d
    rax = t140;

    // 0x14248e87e: and eax, 0x2d
    rax = t159;

    // 0x14248e881: add eax, eax
    rax = t160;

    // 0x14248e888: add ecx, r9d
    rcx = t161;

    // 0x14248e88b: mov edx, ecx
    rdx = t161;

    // 0x14248e88d: sub ecx, eax
    rcx = t162;

    // 0x14248e8a2: and edx, eax
    rdx = t163;

    // 0x14248e8a7: and ecx, eax
    rcx = t164;

    // 0x14248e8af: mov r13, qword ptr [rbp - 0x28]
    r13 = v16555;

    // 0x14248e8ba: mov r12, qword ptr [rbp - 0x270]
    r12 = v13311;

    // 0x14248e8c8: mov rax, qword ptr [rbp - 0x260]
    rax = v16517;

    // 0x14248e8cf: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v13289;

    // 0x14248e903: mov rdx, qword ptr [rbp - 8]
    rdx = v18195;

    // 0x14248e907: add edx, ecx
    rdx = t57;

    // 0x14248e90c: mov rcx, qword ptr [rbp - 0x258]
    rcx = v18184;

    // 0x14248e917: add edx, r15d
    rdx = t57;

    // 0x14248e920: mov rdx, r8
    rdx = v20782;

    // 0x14248e92d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v20800;

    // 0x14248e941: mov rcx, rsi
    rcx = v21208;

    // 0x14248e977: mov rdi, r8
    rdi = v21306;

    // 0x14248e980: mov rdx, rcx
    rdx = v21427;

    // 0x14248e98c: mov r8, qword ptr [rbp - 0x10]
    r8 = v20829;

    // 0x14248e9a7: mov rbx, r8
    rbx = v21449;

    // 0x14248ea0b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v20861;

    // 0x14248ea25: mov r13, rsi
    r13 = v21636;

    // 0x14248ea39: mov r9, qword ptr [rbp - 0x268]
    r9 = v13414;

    // 0x14248ea5d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v21427;

    // 0x14248ea67: mov rsi, qword ptr [rbp - 0x158]
    rsi = v21372;

    // 0x14248ea74: mov r14, qword ptr [rbp - 0x48]
    r14 = v21487;

    // 0x14248ea7f: mov r8, qword ptr [rbp - 0x10]
    r8 = v21685;

    // 0x14248eab3: mov edx, dword ptr [rbp - 0xb0]
    rdx = t165;

    // 0x14248eac0: seta cl
    rcx = t166;

    // 0x14248eac8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v20893;

    // 0x14248eb07: mov r13, r14
    r13 = v21781;

    // 0x14248eb0a: mov rsi, qword ptr [rbp - 0x160]
    rsi = v21562;

    // 0x14248eb15: mov r12, qword ptr [rbp - 0xf0]
    r12 = v21672;

    // 0x14248eb23: mov rdi, qword ptr [rbp - 0x20]
    rdi = v21921;

    // 0x14248eb56: mov edi, dword ptr [rbp - 0x150]
    rdi = t148;

    // 0x14248eb63: seta al
    rax = t167;

    // 0x14248eb6e: mov edi, dword ptr [rbp - 0xb0]
    rdi = t168;

    // 0x14248eb87: mov rbx, rdx
    rbx = v22156;

    // 0x14248eb9b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v21427;

    // 0x14248eba5: mov rdi, qword ptr [rbp - 0x158]
    rdi = v21372;

    // 0x14248ebc7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v21797;

    // 0x14248ebd1: mov r13, qword ptr [rbp - 0xf8]
    r13 = v21908;

    // 0x14248ebd8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v22036;

    // 0x14248ec0e: mov rax, qword ptr [rbp - 0x98]
    rax = v14943;

    // 0x14248ec18: add eax, dword ptr [rbp - 8]
    rax = t57;

    // 0x14248ec1b: add eax, r8d
    rax = t57;

    // 0x14248ec1e: mov r8, r14
    r8 = v22193;

    // 0x14248ec21: sub eax, r8d
    rax = t57;

    // 0x14248ec24: sub eax, edi
    rax = t57;

    // 0x14248ec26: add eax, r9d
    rax = t57;

    // 0x14248ec2c: mov r10, qword ptr [rbp - 0x48]
    r10 = v21487;

    // 0x14248ec30: sub eax, r10d
    rax = t57;

    // 0x14248ec33: sub eax, dword ptr [rbp - 0x160]
    rax = t57;

    // 0x14248ec39: add eax, esi
    rax = t57;

    // 0x14248ec3d: sub eax, r12d
    rax = t57;

    // 0x14248ec40: mov rsi, r12
    rsi = v22020;

    // 0x14248ec43: sub eax, edx
    rax = t57;

    // 0x14248ec45: mov ecx, dword ptr [rbp - 0x3c]
    rcx = t169;

    // 0x14248ec48: add eax, ecx
    rax = t170;

    // 0x14248ec4a: sub eax, r13d
    rax = t170;

    // 0x14248ec4d: mov r12, r13
    r12 = v22269;

    // 0x14248ec50: mov rdx, qword ptr [rbp - 0x20]
    rdx = v22036;

    // 0x14248ec54: sub eax, edx
    rax = t170;

    // 0x14248ec56: add eax, dword ptr [rbp - 0x268]
    rax = t171;

    // 0x14248ec62: sub eax, ebx
    rax = t171;

    // 0x14248ec64: sub eax, r11d
    rax = t171;

    // 0x14248ec67: mov r9d, eax
    r9 = t171;

    // 0x14248ec70: and r9d, r13d
    r9 = t172;

    // 0x14248ec7d: mov r13d, dword ptr [rbp - 0x150]
    r13 = t148;

    // 0x14248ec97: sub eax, r9d
    rax = t171;

    // 0x14248eca7: setb r9b
    r9 = t173;

    // 0x14248ecb2: mov r13, qword ptr [rbp - 8]
    r13 = v21259;

    // 0x14248ecb6: sub r13d, dword ptr [rbp - 0x18]
    r13 = t57;

    // 0x14248ecba: add r13d, dword ptr [rbp - 0x38]
    r13 = t57;

    // 0x14248ecbe: sub r13d, r8d
    r13 = t57;

    // 0x14248ecc1: sub r13d, dword ptr [rbp - 0x158]
    r13 = t57;

    // 0x14248ecc8: add r13d, r14d
    r13 = t57;

    // 0x14248eccb: sub r13d, r10d
    r13 = t57;

    // 0x14248ecce: sub r13d, dword ptr [rbp - 0x160]
    r13 = t57;

    // 0x14248ecd5: add r13d, edi
    r13 = t57;

    // 0x14248ecd8: sub r13d, esi
    r13 = t57;

    // 0x14248ecdb: sub r13d, dword ptr [rbp - 0x10]
    r13 = t57;

    // 0x14248ecdf: add r13d, ecx
    r13 = t174;

    // 0x14248ece2: sub r13d, r12d
    r13 = t174;

    // 0x14248ece5: sub r13d, edx
    r13 = t174;

    // 0x14248ece8: mov rcx, qword ptr [rbp - 0x148]
    rcx = v20939;

    // 0x14248ecef: shr ecx, 9
    rcx = t175;

    // 0x14248ecf5: mov edi, r13d
    rdi = t174;

    // 0x14248ecf8: sub r13d, r11d
    r13 = t174;

    // 0x14248ecff: lea esi, [rcx + r13*2]
    rsi = t176;

    // 0x14248ed14: and edi, ecx
    rdi = t177;

    // 0x14248ed26: mov edx, r13d
    rdx = t174;

    // 0x14248ed29: and edx, ecx
    rdx = t178;

    // 0x14248ed32: sub eax, esi
    rax = t171;

    // 0x14248ed34: mov edx, eax
    rdx = t171;

    // 0x14248ed3d: and edx, ecx
    rdx = t179;

    // 0x14248ed46: mov rcx, qword ptr [rbp - 0x118]
    rcx = v20962;

    // 0x14248ed4d: shr ecx, 9
    rcx = t180;

    // 0x14248ed50: lea edx, [rcx + rax*2]
    rdx = t181;

    // 0x14248ed5e: and edx, ecx
    rdx = t182;

    // 0x14248ed68: mov edi, dword ptr [rbp - 0x1f8]
    rdi = t164;

    // 0x14248ed72: seta cl
    rcx = t183;

    // 0x14248ed75: mov esi, ecx
    rsi = t184;

    // 0x14248ed7d: lea ecx, [rax + r9]
    rcx = t185;

    // 0x14248ed8d: add eax, ecx
    rax = t186;

    // 0x14248ed8f: mov ecx, eax
    rcx = t186;

    // 0x14248ed91: sub eax, esi
    rax = t187;

    // 0x14248ed93: sub eax, edx
    rax = t188;

    // 0x14248ed95: mov edx, eax
    rdx = t188;

    // 0x14248ed97: shl eax, 0xa
    rax = t189;

    // 0x14248ed9a: or eax, edi
    rax = t190;

    // 0x14248edb0: and ecx, eax
    rcx = t191;

    // 0x14248edb5: and edx, eax
    rdx = t192;

    // 0x14248edc2: mov rcx, qword ptr [rbp - 0x278]
    rcx = v15278;

    // 0x14248edc9: mov rax, qword ptr [rbp - 0x170]
    rax = v16889;

    // 0x14248edd9: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13834;

    // 0x14248ede9: mov rax, qword ptr [rbp - 0x1c8]
    rax = v16929;

    // 0x14248edf0: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v18567;

    // 0x14248ee09: mov rax, qword ptr [rbp - 0x30]
    rax = v18602;

    // 0x14248ee0d: add eax, ecx
    rax = t77;

    // 0x14248ee13: mov r12, qword ptr [rbp - 0x70]
    r12 = v15329;

    // 0x14248ee17: add r12d, eax
    r12 = t77;

    // 0x14248ee1a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v21133;

    // 0x14248ee3c: mov rax, qword ptr [rbp - 0x248]
    rax = v14905;

    // 0x14248ee5d: add r12d, edi
    r12 = t77;

    // 0x14248ee88: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v21342;

    // 0x14248eea9: add r12d, ebx
    r12 = t77;

    // 0x14248eeae: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v21392;

    // 0x14248eeec: sub r12d, r9d
    r12 = t77;

    // 0x14248eeef: mov rax, qword ptr [rbp - 0xe0]
    rax = v13289;

    // 0x14248ef14: mov r11, qword ptr [rbp - 0x2c0]
    r11 = v21611;

    // 0x14248ef37: add r12d, ecx
    r12 = t77;

    // 0x14248ef66: mov rsi, r8
    rsi = v23352;

    // 0x14248ef71: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v23034;

    // 0x14248ef8d: mov r8, rdx
    r8 = v23552;

    // 0x14248ef90: or r8d, eax
    r8 = 0x0;

    // 0x14248ef93: sub r12d, r8d
    r12 = t77;

    // 0x14248efa2: sub r12d, esi
    r12 = t77;

    // 0x14248efa5: mov rax, qword ptr [rbp - 0x260]
    rax = v16517;

    // 0x14248efcd: mov rdx, qword ptr [rbp - 0x140]
    rdx = v21846;

    // 0x14248efec: add r12d, ecx
    r12 = t77;

    // 0x14248f017: mov rax, qword ptr [rbp - 0x228]
    rax = v13681;

    // 0x14248f03a: mov r14d, r9d
    r14 = 0x0;

    // 0x14248f046: mov r9, rsi
    r9 = v23633;

    // 0x14248f06a: sub r12d, r10d
    r12 = t77;

    // 0x14248f08e: sub r12d, r11d
    r12 = t77;

    // 0x14248f097: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v22085;

    // 0x14248f0b0: mov rax, qword ptr [rbp - 0x258]
    rax = v18184;

    // 0x14248f0db: add r12d, eax
    r12 = t77;

    // 0x14248f0ea: mov edi, eax
    rdi = 0x0;

    // 0x14248f107: mov rax, qword ptr [rbp - 0x140]
    rax = v21846;

    // 0x14248f11d: mov r13d, dword ptr [rbp - 0x118]
    r13 = 0x0;

    // 0x14248f133: sub ebx, esi
    rbx = 0x0;

    // 0x14248f139: and r10d, dword ptr [rbp - 0x20c]
    r10 = 0x0;

    // 0x14248f14a: or r11d, edi
    r11 = 0x0;

    // 0x14248f14d: sub r12d, r11d
    r12 = t77;

    // 0x14248f15d: neg esi
    rsi = 0x0;

    // 0x14248f16f: sub r12d, r10d
    r12 = t77;

    // 0x14248f17b: mov eax, dword ptr [rbp - 0xd0]
    rax = t177;

    // 0x14248f188: seta cl
    rcx = t193;

    // 0x14248f191: mov edx, dword ptr [rbp - 0x3c]
    rdx = t194;

    // 0x14248f194: add r15d, edx
    r15 = t194;

    // 0x14248f1a0: sete al
    rax = t195;

    // 0x14248f1a9: and eax, edx
    rax = t196;

    // 0x14248f1ab: or eax, ecx
    rax = t197;

    // 0x14041c42a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14041c42f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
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
    *(uint8_t*)0x7fff001fee77 = t205;
    *(uint8_t*)0x7fff001fee76 = t206;
    *(uint8_t*)0x7fff001fee75 = t207;
    *(uint8_t*)0x7fff001fee74 = t208;
    *(uint8_t*)0x7fff001fee73 = t209;
    *(uint8_t*)0x7fff001fee72 = t210;
    *(uint8_t*)0x7fff001fee71 = t211;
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
    *(uint8_t*)0x7fff001fee97 = t212;
    *(uint8_t*)0x7fff001fee96 = t213;
    *(uint8_t*)0x7fff001fee95 = t214;
    *(uint8_t*)0x7fff001fee94 = t215;
    *(uint8_t*)0x7fff001fee93 = t216;
    *(uint8_t*)0x7fff001fee92 = t217;
    *(uint8_t*)0x7fff001fee91 = t218;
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
    *(uint8_t*)0x7fff001feecf = t219;
    *(uint8_t*)0x7fff001feece = t220;
    *(uint8_t*)0x7fff001feecd = t221;
    *(uint8_t*)0x7fff001feecc = t222;
    *(uint8_t*)0x7fff001feecb = t223;
    *(uint8_t*)0x7fff001feeca = t224;
    *(uint8_t*)0x7fff001feec9 = t225;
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
    *(uint8_t*)0x7fff001fee27 = t226;
    *(uint8_t*)0x7fff001fee26 = t227;
    *(uint8_t*)0x7fff001fee25 = t228;
    *(uint8_t*)0x7fff001fee24 = t229;
    *(uint8_t*)0x7fff001fee23 = t230;
    *(uint8_t*)0x7fff001fee22 = t231;
    *(uint8_t*)0x7fff001fee21 = t232;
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
    *(uint8_t*)0x7fff001fef2f = t233;
    *(uint8_t*)0x7fff001fef2e = t234;
    *(uint8_t*)0x7fff001fef2d = t235;
    *(uint8_t*)0x7fff001fef2c = t236;
    *(uint8_t*)0x7fff001fef2b = t237;
    *(uint8_t*)0x7fff001fef2a = t238;
    *(uint8_t*)0x7fff001fef29 = t239;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t240;
    *(uint8_t*)0x7fff001fef3e = t241;
    *(uint8_t*)0x7fff001fef3d = t242;
    *(uint8_t*)0x7fff001fef3c = t243;
    *(uint8_t*)0x7fff001fef3b = t244;
    *(uint8_t*)0x7fff001fef3a = t245;
    *(uint8_t*)0x7fff001fef39 = t246;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t247;
    *(uint8_t*)0x7fff001fef46 = t248;
    *(uint8_t*)0x7fff001fef45 = t249;
    *(uint8_t*)0x7fff001fef44 = t250;
    *(uint8_t*)0x7fff001fef43 = t251;
    *(uint8_t*)0x7fff001fef42 = t252;
    *(uint8_t*)0x7fff001fef41 = t253;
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
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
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
    *(uint8_t*)0x7fff001fef97 = t261;
    *(uint8_t*)0x7fff001fef96 = t262;
    *(uint8_t*)0x7fff001fef95 = t263;
    *(uint8_t*)0x7fff001fef94 = t264;
    *(uint8_t*)0x7fff001fef93 = t265;
    *(uint8_t*)0x7fff001fef92 = t266;
    *(uint8_t*)0x7fff001fef91 = t267;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t268;
    *(uint8_t*)0x7fff001fef9e = t269;
    *(uint8_t*)0x7fff001fef9d = t270;
    *(uint8_t*)0x7fff001fef9c = t271;
    *(uint8_t*)0x7fff001fef9b = t272;
    *(uint8_t*)0x7fff001fef9a = t273;
    *(uint8_t*)0x7fff001fef99 = t274;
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
    *(uint8_t*)0x7fff001fefb7 = t275;
    *(uint8_t*)0x7fff001fefb6 = t276;
    *(uint8_t*)0x7fff001fefb5 = t277;
    *(uint8_t*)0x7fff001fefb4 = t278;
    *(uint8_t*)0x7fff001fefb3 = t279;
    *(uint8_t*)0x7fff001fefb2 = t280;
    *(uint8_t*)0x7fff001fefb1 = t281;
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

    // 0x14041c439: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425a8baf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425a8bc0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14147a62e: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14147a63e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x14147a66f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf96b2cde73c6b3b1;

    // 0x14147a682: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf96b2cde73c6b3b2;

    // 0x14147a68c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x14147a6bc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2913;

    // 0x14147a738: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v2999;

    // 0x14147a761: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v2943;

    // 0x14147a791: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x10d596a2b40b8c31;

    // 0x14147a7a9: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3189;

    // 0x14147a7ba: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x14147a7c1: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3220;

    // 0x14147a7d2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3240;

    // 0x14147a7dc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3259;

    // 0x14147a7f0: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3288;

    // 0x14147a89c: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v3348;

    // 0x14147a92a: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3622;

    // 0x14147a967: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x1;

    // 0x14147a97d: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0xfc20;

    // 0x14147a98b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3338;

    // 0x14147a9a3: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xfc01;

    // 0x14147a9ab: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v3806;

    // 0x14147a9b7: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t282;
    *(uint8_t*)0x7fff001fed1e = t283;
    *(uint8_t*)0x7fff001fed1d = t284;
    *(uint8_t*)0x7fff001fed1c = t285;
    *(uint8_t*)0x7fff001fed1b = t286;
    *(uint8_t*)0x7fff001fed1a = t287;
    *(uint8_t*)0x7fff001fed19 = t288;
    *(uint64_t*)0x7fff001fed18 = v3819;

    // 0x14147a9c3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t289;
    *(uint8_t*)0x7fff001fed56 = t290;
    *(uint8_t*)0x7fff001fed55 = t291;
    *(uint8_t*)0x7fff001fed54 = t292;
    *(uint8_t*)0x7fff001fed53 = t293;
    *(uint8_t*)0x7fff001fed52 = t294;
    *(uint8_t*)0x7fff001fed51 = t295;
    *(uint64_t*)0x7fff001fed50 = v3832;

    // 0x14147a9cf: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t296;
    *(uint8_t*)0x7fff001fed16 = t297;
    *(uint8_t*)0x7fff001fed15 = t298;
    *(uint8_t*)0x7fff001fed14 = t299;
    *(uint8_t*)0x7fff001fed13 = t300;
    *(uint8_t*)0x7fff001fed12 = t301;
    *(uint8_t*)0x7fff001fed11 = t302;
    *(uint64_t*)0x7fff001fed10 = v3845;

    // 0x14147a9de: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t303;
    *(uint8_t*)0x7fff001fed5e = t304;
    *(uint8_t*)0x7fff001fed5d = t305;
    *(uint8_t*)0x7fff001fed5c = t306;
    *(uint8_t*)0x7fff001fed5b = t307;
    *(uint8_t*)0x7fff001fed5a = t308;
    *(uint8_t*)0x7fff001fed59 = t309;
    *(uint64_t*)0x7fff001fed58 = v3858;

    // 0x14147a9ed: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3871;

    // 0x14147a9fc: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3884;

    // 0x14147aa0b: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t310;
    *(uint8_t*)0x7fff001fecfe = t311;
    *(uint8_t*)0x7fff001fecfd = t312;
    *(uint8_t*)0x7fff001fecfc = t313;
    *(uint8_t*)0x7fff001fecfb = t314;
    *(uint8_t*)0x7fff001fecfa = t315;
    *(uint8_t*)0x7fff001fecf9 = t316;
    *(uint64_t*)0x7fff001fecf8 = v3897;

    // 0x14147aa1a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t317;
    *(uint8_t*)0x7fff001fede6 = t318;
    *(uint8_t*)0x7fff001fede5 = t319;
    *(uint8_t*)0x7fff001fede4 = t320;
    *(uint8_t*)0x7fff001fede3 = t321;
    *(uint8_t*)0x7fff001fede2 = t322;
    *(uint8_t*)0x7fff001fede1 = t323;
    *(uint64_t*)0x7fff001fede0 = v3910;

    // 0x14147aa2d: mov qword ptr [r10 + rax], r9
    *(uint8_t*)0x600000000407 = 0x0;
    *(uint8_t*)0x600000000406 = 0x0;
    *(uint8_t*)0x600000000405 = 0x0;
    *(uint8_t*)0x600000000404 = 0x0;
    *(uint8_t*)0x600000000403 = 0x0;
    *(uint8_t*)0x600000000402 = 0x0;
    *(uint8_t*)0x600000000401 = 0x0;
    *(uint64_t*)0x600000000400 = v3925;

    // 0x14147aa75: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4065;

    // 0x14147aa88: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4092;

    // 0x14147aa90: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4105;

    // 0x14147aa9d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4124;

    // 0x14147aaa4: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14147aaab: cmp al, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147aac2: cmp dl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x14147aaca: cmp bl, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14147aad2: cmp sil, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x14147ab15: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4120;

    // 0x14147ab25: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4339;

    // 0x14147ab39: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v4321;

    // 0x14147ab46: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147ab4f: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147ab7c: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14147aba8: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147abb5: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147abcb: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147abdc: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147ac31: cmp word ptr [rbp - 0x28], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147ac42: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147ac52: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147ac65: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147acfa: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x2c1;

    // 0x14147ad21: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x3eb;

    // 0x14147ad36: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5162;

    // 0x14147ad59: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x128;

    // 0x14147ad64: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v5259;

    // 0x14147ada8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5370;

    // 0x14147adb2: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0xff06;

    // 0x14147addb: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x14a;

    // 0x14147ae01: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x2b6;

    // 0x14147ae33: cmp word ptr [rbp - 0x10], r9w
    *(bytes<0>*)<sym> = 0xfe80;

    // 0x14147ae4e: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x2a1;

    // 0x14147ae54: cmp ax, cx
    *(bytes<0>*)<sym> = 0x16c;

    // 0x14147ae5d: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x16c;

    // 0x14147aeb6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5799;

    // 0x14147aed1: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147aef0: cmp word ptr [rbp - 0xcc], ax
    *(bytes<0>*)<sym> = 0xffff;

    // 0x14147af18: cmp r10w, ax
    *(bytes<0>*)<sym> = 0xffff;

    // 0x14147af4c: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0xff60;

    // 0x14147af56: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xfe40;

    // 0x14147af89: cmp dx, word ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x4;

    // 0x14147af95: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147afab: cmp cx, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147afba: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147afd6: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147afde: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b02c: cmp si, dx
    *(bytes<0>*)<sym> = 0x16;

    // 0x14147b058: cmp dx, cx
    *(bytes<0>*)<sym> = 0x10c;

    // 0x14147b07b: cmp cx, bx
    *(bytes<0>*)<sym> = 0x1c9;

    // 0x14147b104: cmp rsi, rcx
    *(bytes<0>*)<sym> = v6687;

    // 0x14147b14c: cmp bl, sil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14147b152: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x14147b196: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6886;

    // 0x14147b1ac: cmp r14b, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x14147b1b7: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x14147b1eb: cmp r10b, r12b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14147b1f5: test sil, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x14147b203: cmp r13b, r12b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x14147b20f: test bl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x14147b242: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6884;

    // 0x14147b26e: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x1d;

    // 0x14147b27c: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b29a: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b2a6: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b2c5: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b2cb: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b36c: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x321;

    // 0x14147b38f: cmp si, 1
    *(bytes<0>*)<sym> = 0x33e;

    // 0x14147b3a4: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v7806;

    // 0x14147b3c5: movzx edx, dl
    *(bytes<0>*)<sym> = t324;

    // 0x14147b3c8: and edx, 1
    *(bytes<0>*)<sym> = t325;

    // 0x14147b493: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8081;

    // 0x14147b4e0: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8170;

    // 0x14147b52a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b53d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v8285;

    // 0x14147b552: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8302;

    // 0x14147b585: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v8373;

    // 0x14147b657: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8465;

    // 0x14147b696: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8695;

    // 0x14147b7db: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v9061;

    // 0x14147b7ec: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9079;

    // 0x14147b80b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9123;

    // 0x14147b834: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9177;

    // 0x14147b8a9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9314;

    // 0x14147b8ba: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b8fa: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b93c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147b983: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8a = 0x63;
    *(uint8_t*)0x7fff001fed89 = 0x82;
    *(uint64_t*)0x7fff001fed88 = v9577;

    // 0x14147b9d4: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v9697;

    // 0x14147ba93: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9685;

    // 0x14147baa5: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = 0x7a;
    *(uint8_t*)0x7fff001fee46 = 0x57;
    *(uint8_t*)0x7fff001fee45 = 0x30;
    *(uint8_t*)0x7fff001fee44 = 0xc0;
    *(uint8_t*)0x7fff001fee43 = 0x1b;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x45;
    *(uint64_t*)0x7fff001fee40 = v9697;

    // 0x14147baa8: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
    *(uint64_t*)0x7fff001fee48 = v9913;

    // 0x14147bb22: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
    *(uint64_t*)0x7fff001fee70 = v10063;

    // 0x14147bb6b: mov qword ptr [rsi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x10;
    *(uint8_t*)0x7fff001fee8e = 0xec;
    *(uint8_t*)0x7fff001fee8d = 0xae;
    *(uint8_t*)0x7fff001fee8c = 0x49;
    *(uint8_t*)0x7fff001fee8b = 0x7c;
    *(uint8_t*)0x7fff001fee8a = 0x7e;
    *(uint8_t*)0x7fff001fee89 = 0x6c;
    *(uint64_t*)0x7fff001fee88 = v10146;

    // 0x14147bb78: movzx edx, dl
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x14147bb9f: mov qword ptr [rsi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t342;
    *(uint8_t*)0x7fff001fee96 = t343;
    *(uint8_t*)0x7fff001fee95 = t344;
    *(uint8_t*)0x7fff001fee94 = t345;
    *(uint8_t*)0x7fff001fee93 = t346;
    *(uint8_t*)0x7fff001fee92 = t347;
    *(uint8_t*)0x7fff001fee91 = t348;
    *(uint64_t*)0x7fff001fee90 = v10209;

    // 0x14147bc18: mov qword ptr [rsi + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v10344;

    // 0x14147bc8f: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10511;

    // 0x14147bcb6: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xffffffffffffffe3;

    // 0x14147bcbc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3a;

    // 0x14147bd6b: mov qword ptr [r10 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10783;

    // 0x14147be4e: cmp rdi, rdx
    *(bytes<0>*)<sym> = v11042;

    // 0x14147be5b: mov qword ptr [r15 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11032;

    // 0x14147be62: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11044;

    // 0x14147bf0b: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t356;
    *(uint8_t*)0x7fff001fef96 = t357;
    *(uint8_t*)0x7fff001fef95 = t358;
    *(uint8_t*)0x7fff001fef94 = t359;
    *(uint8_t*)0x7fff001fef93 = t360;
    *(uint8_t*)0x7fff001fef92 = t361;
    *(uint8_t*)0x7fff001fef91 = t362;
    *(uint64_t*)0x7fff001fef90 = v11299;

    // 0x14147bff8: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11522;

    // 0x14147c006: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t363;
    *(uint8_t*)0x7fff001fede6 = t364;
    *(uint8_t*)0x7fff001fede5 = t365;
    *(uint8_t*)0x7fff001fede4 = t366;
    *(uint8_t*)0x7fff001fede3 = t367;
    *(uint8_t*)0x7fff001fede2 = t368;
    *(uint8_t*)0x7fff001fede1 = t369;
    *(uint64_t*)0x7fff001fede0 = v11543;

    // 0x14147c00d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v11562;

    // 0x14147c08d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11706;

    // 0x14147c0ad: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v11741;

    // 0x14147c179: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t377;
    *(uint8_t*)0x7fff001fefb6 = t378;
    *(uint8_t*)0x7fff001fefb5 = t379;
    *(uint8_t*)0x7fff001fefb4 = t380;
    *(uint8_t*)0x7fff001fefb3 = t381;
    *(uint8_t*)0x7fff001fefb2 = t382;
    *(uint8_t*)0x7fff001fefb1 = t383;
    *(uint64_t*)0x7fff001fefb0 = v11973;

    // 0x14147c1c5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x70;
    *(uint8_t*)0x7fff001fefde = 0xb6;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0x9d;
    *(uint8_t*)0x7fff001fefdb = 0xb9;
    *(uint8_t*)0x7fff001fefda = 0x41;
    *(uint8_t*)0x7fff001fefd9 = 0xc;
    *(uint64_t*)0x7fff001fefd8 = v12072;

    // 0x14147c1e1: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd;
    *(uint8_t*)0x7fff001fefe6 = 0x9d;
    *(uint8_t*)0x7fff001fefe5 = 0xe6;
    *(uint8_t*)0x7fff001fefe4 = 0x6a;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0x1b;
    *(uint64_t*)0x7fff001fefe0 = v12101;

    // 0x14248d007: push rbp
    *(uint8_t*)0x7fff001fee37 = t384;
    *(uint8_t*)0x7fff001fee36 = t385;
    *(uint8_t*)0x7fff001fee35 = t386;
    *(uint8_t*)0x7fff001fee34 = t387;
    *(uint8_t*)0x7fff001fee33 = t388;
    *(uint8_t*)0x7fff001fee32 = t389;
    *(uint8_t*)0x7fff001fee31 = t390;
    *(uint64_t*)0x7fff001fee30 = v12206;

    // 0x14248d016: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x7a;
    *(uint8_t*)0x7fff001fea9e = 0x57;
    *(uint8_t*)0x7fff001fea9d = 0x30;
    *(uint8_t*)0x7fff001fea9c = 0xc0;
    *(uint8_t*)0x7fff001fea9b = 0x1b;
    *(uint8_t*)0x7fff001fea9a = 0x19;
    *(uint8_t*)0x7fff001fea99 = 0x45;
    *(uint64_t*)0x7fff001fea98 = v12233;

    // 0x14248d022: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = t391;
    *(uint8_t*)0x7fff001fea06 = t392;
    *(uint8_t*)0x7fff001fea05 = t393;
    *(uint8_t*)0x7fff001fea04 = t394;
    *(uint8_t*)0x7fff001fea03 = t395;
    *(uint8_t*)0x7fff001fea02 = t396;
    *(uint8_t*)0x7fff001fea01 = t397;
    *(uint64_t*)0x7fff001fea00 = v12246;

    // 0x14248d02e: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = t398;
    *(uint8_t*)0x7fff001feb56 = t399;
    *(uint8_t*)0x7fff001feb55 = t400;
    *(uint8_t*)0x7fff001feb54 = t401;
    *(uint8_t*)0x7fff001feb53 = t402;
    *(uint8_t*)0x7fff001feb52 = t403;
    *(uint8_t*)0x7fff001feb51 = t404;
    *(uint64_t*)0x7fff001feb50 = v12259;

    // 0x14248d03a: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x10;
    *(uint8_t*)0x7fff001fe9ee = 0xec;
    *(uint8_t*)0x7fff001fe9ed = 0xae;
    *(uint8_t*)0x7fff001fe9ec = 0x49;
    *(uint8_t*)0x7fff001fe9eb = 0x7c;
    *(uint8_t*)0x7fff001fe9ea = 0x7e;
    *(uint8_t*)0x7fff001fe9e9 = 0x6c;
    *(uint64_t*)0x7fff001fe9e8 = v12272;

    // 0x14248d07f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xa62ee18003818646;

    // 0x14248d086: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12337;

    // 0x14248d099: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xef2caa30a743b550;

    // 0x14248d0a0: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v12367;

    // 0x14248d0ac: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = t405;
    *(uint8_t*)0x7fff001feab6 = t406;
    *(uint8_t*)0x7fff001feab5 = t407;
    *(uint8_t*)0x7fff001feab4 = t408;
    *(uint8_t*)0x7fff001feab3 = t409;
    *(uint8_t*)0x7fff001feab2 = t410;
    *(uint8_t*)0x7fff001feab1 = t411;
    *(uint64_t*)0x7fff001feab0 = v12380;

    // 0x14248d0bd: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xef2caa30a743b54f;

    // 0x14248d0d3: mov qword ptr [rbp - 0x438], r12
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x7f;
    *(uint8_t*)0x7fff001fe9fc = 0xff;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x1f;
    *(uint8_t*)0x7fff001fe9f9 = 0xee;
    *(uint64_t*)0x7fff001fe9f8 = v11981;

    // 0x14248d0e2: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = t412;
    *(uint8_t*)0x7fff001fea0e = t413;
    *(uint8_t*)0x7fff001fea0d = t414;
    *(uint8_t*)0x7fff001fea0c = t415;
    *(uint8_t*)0x7fff001fea0b = t416;
    *(uint8_t*)0x7fff001fea0a = t417;
    *(uint8_t*)0x7fff001fea09 = t418;
    *(uint64_t*)0x7fff001fea08 = v12439;

    // 0x14248d0f1: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xf0;
    *(uint64_t*)0x7fff001febb0 = v12452;

    // 0x14248d100: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x1;
    *(uint8_t*)0x7fff001feaa3 = 0x40;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x3d;
    *(uint64_t*)0x7fff001feaa0 = v12465;

    // 0x14248d10f: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t419;
    *(uint8_t*)0x7fff001feb5e = t420;
    *(uint8_t*)0x7fff001feb5d = t421;
    *(uint8_t*)0x7fff001feb5c = t422;
    *(uint8_t*)0x7fff001feb5b = t423;
    *(uint8_t*)0x7fff001feb5a = t424;
    *(uint8_t*)0x7fff001feb59 = t425;
    *(uint64_t*)0x7fff001feb58 = v12478;

    // 0x14248d126: mov qword ptr [rbp - 0x458], rcx
    *(uint8_t*)0x7fff001fe9df = t426;
    *(uint8_t*)0x7fff001fe9de = t427;
    *(uint8_t*)0x7fff001fe9dd = t428;
    *(uint8_t*)0x7fff001fe9dc = t429;
    *(uint8_t*)0x7fff001fe9db = t430;
    *(uint8_t*)0x7fff001fe9da = t431;
    *(uint8_t*)0x7fff001fe9d9 = t432;
    *(uint64_t*)0x7fff001fe9d8 = v12493;

    // 0x14248d135: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v12506;

    // 0x14248d144: mov qword ptr [rbp - 0x468], rcx
    *(uint8_t*)0x7fff001fe9cf = t433;
    *(uint8_t*)0x7fff001fe9ce = t434;
    *(uint8_t*)0x7fff001fe9cd = t435;
    *(uint8_t*)0x7fff001fe9cc = t436;
    *(uint8_t*)0x7fff001fe9cb = t437;
    *(uint8_t*)0x7fff001fe9ca = t438;
    *(uint8_t*)0x7fff001fe9c9 = t439;
    *(uint64_t*)0x7fff001fe9c8 = v12519;

    // 0x14248d153: mov qword ptr [rbp - 0x460], rcx
    *(uint8_t*)0x7fff001fe9d7 = t440;
    *(uint8_t*)0x7fff001fe9d6 = t441;
    *(uint8_t*)0x7fff001fe9d5 = t442;
    *(uint8_t*)0x7fff001fe9d4 = t443;
    *(uint8_t*)0x7fff001fe9d3 = t444;
    *(uint8_t*)0x7fff001fe9d2 = t445;
    *(uint8_t*)0x7fff001fe9d1 = t446;
    *(uint64_t*)0x7fff001fe9d0 = v12532;

    // 0x14248d162: mov qword ptr [rbp - 0x450], rcx
    *(uint8_t*)0x7fff001fe9e7 = 0x70;
    *(uint8_t*)0x7fff001fe9e6 = 0xb6;
    *(uint8_t*)0x7fff001fe9e5 = 0xdd;
    *(uint8_t*)0x7fff001fe9e4 = 0x9d;
    *(uint8_t*)0x7fff001fe9e3 = 0xb9;
    *(uint8_t*)0x7fff001fe9e2 = 0x41;
    *(uint8_t*)0x7fff001fe9e1 = 0xc;
    *(uint64_t*)0x7fff001fe9e0 = v12545;

    // 0x14248d176: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12560;

    // 0x14248d20c: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v12696;

    // 0x14248d237: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v12748;

    // 0x14248d262: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v12800;

    // 0x14248d273: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0xd;
    *(uint8_t*)0x7fff001fecb6 = 0x9d;
    *(uint8_t*)0x7fff001fecb5 = 0xe6;
    *(uint8_t*)0x7fff001fecb4 = 0x6a;
    *(uint8_t*)0x7fff001fecb3 = 0xbd;
    *(uint8_t*)0x7fff001fecb2 = 0x15;
    *(uint8_t*)0x7fff001fecb1 = 0x1b;
    *(uint64_t*)0x7fff001fecb0 = v12285;

    // 0x14248d287: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xa2;
    *(uint8_t*)0x7fff001fed86 = 0xa9;
    *(uint8_t*)0x7fff001fed85 = 0x47;
    *(uint8_t*)0x7fff001fed84 = 0x36;
    *(uint64_t*)0x7fff001fed80 = v12841;

    // 0x14248d29b: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v12872;

    // 0x14248d2b5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12891;

    // 0x14248d2c4: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v12491;

    // 0x14248d2cb: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d2d2: mov qword ptr [rbp - 0x1d8], r11
    *(uint64_t*)0x7fff001fec58 = v12913;

    // 0x14248d2e4: mov qword ptr [rbp - 0x3e8], r8
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v12976;

    // 0x14248d2f5: mov qword ptr [rbp - 0x3e0], rax
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x7f;
    *(uint8_t*)0x7fff001fea54 = 0xff;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x1f;
    *(uint8_t*)0x7fff001fea51 = 0xeb;
    *(uint64_t*)0x7fff001fea50 = v13004;

    // 0x14248d2fc: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12418;

    // 0x14248d310: mov dword ptr [rbp - 0x358], eax
    *(uint8_t*)0x7fff001feadb = 0x8d;
    *(uint8_t*)0x7fff001feada = 0x39;
    *(uint8_t*)0x7fff001fead9 = 0x3e;
    *(uint8_t*)0x7fff001fead8 = 0x76;
    *(uint32_t*)0x7fff001fead8 = 0x8d393e76;

    // 0x14248d31d: cmp rax, rbx
    *(bytes<0>*)<sym> = v13056;

    // 0x14248d330: mov qword ptr [rbp - 0x410], rcx
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v13088;

    // 0x14248d33f: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v13112;

    // 0x14248d351: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v13130;

    // 0x14248d361: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x7f;
    *(uint8_t*)0x7fff001fea2c = 0xff;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x1f;
    *(uint8_t*)0x7fff001fea29 = 0xeb;
    *(uint64_t*)0x7fff001fea28 = v13173;

    // 0x14248d3ae: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13289;

    // 0x14248d3c2: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v13311;

    // 0x14248d3d9: mov dword ptr [rbp - 0xb8], r8d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x14248d3f1: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d3f8: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13401;

    // 0x14248d403: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint64_t*)0x7fff001febc8 = v13414;

    // 0x14248d419: cmp dx, 0x33
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d420: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13461;

    // 0x14248d427: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d43f: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14248d452: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d491: mov qword ptr [rbp - 0x290], r12
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v13132;

    // 0x14248d4a1: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v13648;

    // 0x14248d4a8: mov qword ptr [rbp - 0x250], r14
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v13110;

    // 0x14248d4b9: mov qword ptr [rbp - 0x228], r10
    *(uint64_t*)0x7fff001fec08 = v13681;

    // 0x14248d4c2: mov dword ptr [rbp - 0x29c], eax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x14248d4cc: mov dword ptr [rbp - 0x220], r14d
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x14248d4e7: cmp word ptr [rbp - 0xd4], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d509: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d520: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v13834;

    // 0x14248d540: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d54a: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x14248d559: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d568: cmp word ptr [rbp - 0x68], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d57d: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d5a9: cmp word ptr [rbp - 0x18], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d5c5: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d620: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14216;

    // 0x14248d632: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14238;

    // 0x14248d640: mov dword ptr [rbp - 0x354], r8d
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint32_t*)0x7fff001feadc = 0x0;

    // 0x14248d64c: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x0;
    *(uint32_t*)0x7fff001feae0 = 0x0;

    // 0x14248d65e: cmp word ptr [rbp - 0x29c], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d680: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d68e: cmp word ptr [rbp - 0x78], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d6a4: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d6da: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d6ec: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d706: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d712: cmp word ptr [rbp - 0x128], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d750: mov dword ptr [rbp - 0x138], ecx
    *(uint8_t*)0x7fff001fecfb = 0xcd;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0x6c;
    *(uint32_t*)0x7fff001fecf8 = 0xcd066c33;

    // 0x14248d76b: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d783: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v14686;

    // 0x14248d7cf: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x7f;
    *(uint8_t*)0x7fff001fea64 = 0xff;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x1f;
    *(uint8_t*)0x7fff001fea61 = 0xeb;
    *(uint64_t*)0x7fff001fea60 = v14788;

    // 0x14248d829: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint64_t*)0x7fff001febe8 = v14905;

    // 0x14248d844: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v14943;

    // 0x14248d84d: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x14248d859: mov dword ptr [rbp - 0x160], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x14248d866: mov dword ptr [rbp - 0x230], r11d
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x14248d873: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d88b: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d892: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v15083;

    // 0x14248d899: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d8b5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15137;

    // 0x14248d8c9: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d901: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v14569;

    // 0x14248d914: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v15278;

    // 0x14248d928: mov qword ptr [rbp - 0x288], r12
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v14741;

    // 0x14248d93c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v15329;

    // 0x14248d942: mov dword ptr [rbp - 0x348], edi
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x14248d94e: mov dword ptr [rbp - 0x2a8], edx
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x14248d95a: mov dword ptr [rbp - 0x214], edi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x14248d96a: cmp word ptr [rbp - 0x30], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d977: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v15033;

    // 0x14248d988: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d99d: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d9a4: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14248d9b7: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248d9fb: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248da06: test dword ptr [rbp - 0x90], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248da35: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248da53: cmp word ptr [rbp - 0x78], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248daa1: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v15863;

    // 0x14248dab4: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v15885;

    // 0x14248dac0: mov dword ptr [rbp - 0x344], eax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x14248dacb: mov dword ptr [rbp - 0x34c], ebx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x14248dadc: cmp word ptr [rbp - 0xc0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248daf3: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248db07: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248db28: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248db5d: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248db6f: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248db85: cmp word ptr [rbp - 0x78], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dbd4: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x66;
    *(uint8_t*)0x7fff001fed4a = 0x37;
    *(uint8_t*)0x7fff001fed49 = 0xb4;
    *(uint32_t*)0x7fff001fed48 = 0x6637b4cb;

    // 0x14248dbef: cmp rax, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v16309;

    // 0x14248dc07: mov qword ptr [rbp - 0x420], rcx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v16341;

    // 0x14248dc3b: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x7f;
    *(uint8_t*)0x7fff001fea1c = 0xff;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x1f;
    *(uint8_t*)0x7fff001fea19 = 0xeb;
    *(uint64_t*)0x7fff001fea18 = v16404;

    // 0x14248dc4c: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x14248dc91: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v16517;

    // 0x14248dca9: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v16555;

    // 0x14248dcd5: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dcde: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dd05: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dd0c: mov dword ptr [rbp - 8], esi
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x14248dd25: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dd69: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16214;

    // 0x14248dd7b: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v16889;

    // 0x14248dd89: mov dword ptr [rbp - 0x33c], esi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x14248dd97: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16929;

    // 0x14248ddbd: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14248ddc2: cmp word ptr [rbp - 0x10], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ddcd: mov dword ptr [rbp - 0x128], eax
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x14248ddd7: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v16643;

    // 0x14248dde1: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248de15: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248de30: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248de36: mov dword ptr [rbp - 0x178], eax
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14248de41: cmp dx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248de4a: mov dword ptr [rbp - 0x1c0], eax
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14248de5d: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248de9d: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248deb5: cmp word ptr [rbp - 0x90], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248defe: mov qword ptr [rbp - 0x360], r8
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v17454;

    // 0x14248df12: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v17476;

    // 0x14248df1e: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14248df2a: mov dword ptr [rbp - 0x340], eax
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x14248df3a: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v17535;

    // 0x14248df5a: cmp word ptr [rbp - 0x18], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248df7c: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248df95: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dfaa: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dfb9: cmp word ptr [rbp - 0x240], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dfdb: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248dfed: cmp word ptr [rbp - 0x238], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e016: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e049: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x57;
    *(uint8_t*)0x7fff001fed6a = 0xa;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint32_t*)0x7fff001fed68 = 0x570afb65;

    // 0x14248e064: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e07c: mov qword ptr [rbp - 0x3f8], rcx
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v17954;

    // 0x14248e0ac: mov edi, eax
    *(bytes<0>*)<sym> = t447;

    // 0x14248e0b7: mov qword ptr [rbp - 0x400], rcx
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v18011;

    // 0x14248e0be: lea esi, [r9 + rdi]
    *(bytes<0>*)<sym> = t448;

    // 0x14248e0dd: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x7f;
    *(uint8_t*)0x7fff001fea44 = 0xff;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x1f;
    *(uint8_t*)0x7fff001fea41 = 0xeb;
    *(uint64_t*)0x7fff001fea40 = v18062;

    // 0x14248e0e4: mov ecx, edi
    *(bytes<0>*)<sym> = t448;

    // 0x14248e0ee: and ecx, edx
    *(bytes<0>*)<sym> = t449;

    // 0x14248e0f3: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = t450;
    *(uint8_t*)0x7fff001fec8a = t451;
    *(uint8_t*)0x7fff001fec89 = t452;
    *(uint32_t*)0x7fff001fec88 = v18084;

    // 0x14248e0f9: and eax, edx
    *(bytes<0>*)<sym> = t453;

    // 0x14248e0fd: and ecx, 0xf6
    *(bytes<0>*)<sym> = t454;

    // 0x14248e103: add ecx, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x14248e105: neg ecx
    *(bytes<0>*)<sym> = t456;

    // 0x14248e107: lea ebx, [rsi + rcx]
    *(bytes<0>*)<sym> = t457;

    // 0x14248e10a: add ebx, 0x2f6
    *(bytes<0>*)<sym> = t458;

    // 0x14248e115: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t459;

    // 0x14248e11d: and esi, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x14248e11f: and edx, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x14248e121: and ebx, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x14248e130: mov r10d, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x14248e133: shr r10d, 0xa
    *(bytes<0>*)<sym> = t463;

    // 0x14248e13d: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t464;
    *(uint8_t*)0x7fff001fee2e = t465;
    *(uint8_t*)0x7fff001fee2d = t466;
    *(uint8_t*)0x7fff001fee2c = t467;
    *(uint8_t*)0x7fff001fee2b = t468;
    *(uint8_t*)0x7fff001fee2a = t469;
    *(uint8_t*)0x7fff001fee29 = t470;
    *(uint64_t*)0x7fff001fee28 = v18195;

    // 0x14248e141: and ecx, r12d
    *(bytes<0>*)<sym> = t471;

    // 0x14248e144: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = t472;
    *(uint8_t*)0x7fff001fed2e = t473;
    *(uint8_t*)0x7fff001fed2d = t474;
    *(uint8_t*)0x7fff001fed2c = t475;
    *(uint32_t*)0x7fff001fed2c = v18217;

    // 0x14248e156: mov r10d, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x14248e159: shr r10d, 9
    *(bytes<0>*)<sym> = t476;

    // 0x14248e15d: mov dword ptr [rbp - 0x1b0], r10d
    *(uint8_t*)0x7fff001fec83 = t477;
    *(uint8_t*)0x7fff001fec82 = t478;
    *(uint8_t*)0x7fff001fec81 = t479;
    *(uint32_t*)0x7fff001fec80 = v18251;

    // 0x14248e16a: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e172: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v18288;

    // 0x14248e178: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e185: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v18184;

    // 0x14248e192: and r14d, r12d
    *(bytes<0>*)<sym> = t471;

    // 0x14248e19c: and r10d, r12d
    *(bytes<0>*)<sym> = t471;

    // 0x14248e1a7: cmp edx, ecx
    *(bytes<0>*)<sym> = t480;

    // 0x14248e1ad: mov dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee18 = t481;

    // 0x14248e1b1: shr esi, 9
    *(bytes<0>*)<sym> = t482;

    // 0x14248e1b4: lea ecx, [rsi + rax*2]
    *(bytes<0>*)<sym> = t483;

    // 0x14248e1b9: add esi, r9d
    *(bytes<0>*)<sym> = t484;

    // 0x14248e1bc: and ecx, 0xed
    *(bytes<0>*)<sym> = t485;

    // 0x14248e1c2: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint32_t*)0x7fff001fede0 = v18430;

    // 0x14248e1c8: cmp bx, dx
    *(bytes<0>*)<sym> = t489;

    // 0x14248e1d4: add eax, esi
    *(bytes<0>*)<sym> = t490;

    // 0x14248e1d9: sub eax, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x14248e1dc: sub eax, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x14248e1e0: shl eax, 0xa
    *(bytes<0>*)<sym> = t493;

    // 0x14248e1e3: or eax, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x14248e1e5: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = t495;
    *(uint8_t*)0x7fff001fed72 = t496;
    *(uint8_t*)0x7fff001fed71 = t497;
    *(uint32_t*)0x7fff001fed70 = v18503;

    // 0x14248e1f0: and r11d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x14248e1f3: mov dword ptr [rbp - 0x148], r11d
    *(uint8_t*)0x7fff001feceb = t499;
    *(uint8_t*)0x7fff001fecea = t500;
    *(uint8_t*)0x7fff001fece9 = t501;
    *(uint32_t*)0x7fff001fece8 = v18520;

    // 0x14248e1fa: and ecx, eax
    *(bytes<0>*)<sym> = t502;

    // 0x14248e1fc: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t503;
    *(uint8_t*)0x7fff001fedda = t504;
    *(uint8_t*)0x7fff001fedd9 = t505;
    *(uint32_t*)0x7fff001fedd8 = v18535;

    // 0x14248e207: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18032;

    // 0x14248e216: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v18567;

    // 0x14248e21d: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t506;
    *(uint8_t*)0x7fff001fecbe = t507;
    *(uint8_t*)0x7fff001fecbd = t508;
    *(uint8_t*)0x7fff001fecbc = t509;
    *(uint8_t*)0x7fff001fecbb = t510;
    *(uint8_t*)0x7fff001fecba = t511;
    *(uint8_t*)0x7fff001fecb9 = t512;
    *(uint64_t*)0x7fff001fecb8 = v18080;

    // 0x14248e224: mov edx, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x14248e227: shr edx, 0x14
    *(bytes<0>*)<sym> = t513;

    // 0x14248e22f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t514;
    *(uint8_t*)0x7fff001fee06 = t515;
    *(uint8_t*)0x7fff001fee05 = t516;
    *(uint8_t*)0x7fff001fee04 = t517;
    *(uint8_t*)0x7fff001fee03 = t518;
    *(uint8_t*)0x7fff001fee02 = t519;
    *(uint8_t*)0x7fff001fee01 = t520;
    *(uint64_t*)0x7fff001fee00 = v18602;

    // 0x14248e233: and eax, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x14248e235: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = t522;
    *(uint8_t*)0x7fff001fec9e = t523;
    *(uint8_t*)0x7fff001fec9d = t524;
    *(uint8_t*)0x7fff001fec9c = t525;
    *(uint32_t*)0x7fff001fec9c = v18624;

    // 0x14248e23e: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x14248e244: mov eax, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x14248e247: shr eax, 0x13
    *(bytes<0>*)<sym> = t526;

    // 0x14248e24a: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = t527;
    *(uint8_t*)0x7fff001fec2e = t528;
    *(uint8_t*)0x7fff001fec2d = t529;
    *(uint8_t*)0x7fff001fec2c = t530;
    *(uint32_t*)0x7fff001fec2c = v18656;

    // 0x14248e252: mov dword ptr [rbp - 0x240], ecx
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x14248e25a: cmp word ptr [rbp - 0x104], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e278: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e282: mov dword ptr [rbp - 0x140], r8d
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x14248e29d: and edx, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x14248e29f: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = t531;
    *(uint8_t*)0x7fff001fedd6 = t532;
    *(uint8_t*)0x7fff001fedd5 = t533;
    *(uint8_t*)0x7fff001fedd4 = t534;
    *(uint32_t*)0x7fff001fedd4 = v18766;

    // 0x14248e2ac: cmp r11d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x14248e2b3: mov dword ptr [rbp - 0xf0], r9d
    *(uint32_t*)0x7fff001fed40 = t536;

    // 0x14248e2bc: test esi, 0x3ff
    *(bytes<0>*)<sym> = t537;

    // 0x14248e2c5: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf4 = t538;
    *(uint32_t*)0x7fff001fedf4 = t539;

    // 0x14248e2c8: mov r15d, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x14248e2cb: and r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t540;

    // 0x14248e2cf: or r15d, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x14248e2d5: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e2e7: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e2fd: add r15d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x14248e300: shr r10d, 9
    *(bytes<0>*)<sym> = t543;

    // 0x14248e304: lea ecx, [r10 + rax*2]
    *(bytes<0>*)<sym> = t544;

    // 0x14248e30b: and r11d, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x14248e30e: and ecx, 0x1b1
    *(bytes<0>*)<sym> = t545;

    // 0x14248e316: mov dword ptr [rbp - 0x190], ecx
    *(uint8_t*)0x7fff001feca3 = t546;
    *(uint8_t*)0x7fff001feca2 = t547;
    *(uint8_t*)0x7fff001feca1 = t548;
    *(uint8_t*)0x7fff001feca0 = t549;
    *(uint32_t*)0x7fff001feca0 = v18962;

    // 0x14248e31e: mov dword ptr [rbp - 0x238], r12d
    *(uint32_t*)0x7fff001febf8 = t550;

    // 0x14248e325: mov eax, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x14248e330: mov r10d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x14248e333: and r10d, r12d
    *(bytes<0>*)<sym> = t552;

    // 0x14248e33f: cmp word ptr [rbp - 0x58], ax
    *(bytes<0>*)<sym> = t553;

    // 0x14248e347: or r10d, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x14248e34f: add ecx, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x14248e354: sub ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x14248e356: sub ecx, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x14248e35b: shl ecx, 0x14
    *(bytes<0>*)<sym> = t558;

    // 0x14248e369: and eax, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x14248e36b: or eax, ecx
    *(bytes<0>*)<sym> = t560;

    // 0x14248e36d: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = t561;
    *(uint8_t*)0x7fff001fed72 = t562;
    *(uint8_t*)0x7fff001fed71 = t563;
    *(uint32_t*)0x7fff001fed70 = v19097;

    // 0x14248e378: and esi, eax
    *(bytes<0>*)<sym> = t564;

    // 0x14248e37a: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = t565;
    *(uint8_t*)0x7fff001fed66 = t566;
    *(uint8_t*)0x7fff001fed65 = t567;
    *(uint8_t*)0x7fff001fed64 = t568;
    *(uint32_t*)0x7fff001fed64 = v19114;

    // 0x14248e380: and edx, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14248e382: mov dword ptr [rbp - 0x148], edx
    *(uint8_t*)0x7fff001feceb = t570;
    *(uint8_t*)0x7fff001fecea = t571;
    *(uint8_t*)0x7fff001fece9 = t572;
    *(uint32_t*)0x7fff001fece8 = v19129;

    // 0x14248e394: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19148;

    // 0x14248e39f: mov eax, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14248e3a1: shr eax, 0x1e
    *(bytes<0>*)<sym> = t574;

    // 0x14248e3a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t575;
    *(uint8_t*)0x7fff001fedde = t576;
    *(uint8_t*)0x7fff001feddd = t577;
    *(uint8_t*)0x7fff001feddc = t578;
    *(uint8_t*)0x7fff001feddb = t579;
    *(uint8_t*)0x7fff001fedda = t580;
    *(uint8_t*)0x7fff001fedd9 = t581;
    *(uint64_t*)0x7fff001fedd8 = v19172;

    // 0x14248e3ad: mov dword ptr [rbp - 0x334], eax
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x14248e3b3: mov ebx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x14248e3b5: shr ebx, 0x1d
    *(bytes<0>*)<sym> = t582;

    // 0x14248e3b8: mov dword ptr [rbp - 0x338], ebx
    *(uint8_t*)0x7fff001feafb = t583;
    *(uint8_t*)0x7fff001feafa = t584;
    *(uint8_t*)0x7fff001feaf9 = t585;
    *(uint8_t*)0x7fff001feaf8 = t586;
    *(uint32_t*)0x7fff001feaf8 = v19209;

    // 0x14248e3c5: cmp word ptr [rbp - 0x194], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e3e9: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e3fa: cmp r11w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e413: mov qword ptr [rbx + rsi], rax
    *(uint8_t*)0x7fff001feb9f = 0xa2;
    *(uint8_t*)0x7fff001feb9e = 0xa9;
    *(uint8_t*)0x7fff001feb9d = 0x47;
    *(uint8_t*)0x7fff001feb9c = 0x36;
    *(uint8_t*)0x7fff001feb9b = 0xb9;
    *(uint8_t*)0x7fff001feb9a = 0xf5;
    *(uint8_t*)0x7fff001feb99 = 0x2e;
    *(uint64_t*)0x7fff001feb98 = v19304;

    // 0x14248e428: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e455: cmp r8d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x14248e45b: mov esi, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t539;

    // 0x14248e462: mov eax, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t536;

    // 0x14248e46b: test r15d, 0x3ff
    *(bytes<0>*)<sym> = t588;

    // 0x14248e477: shr r11d, 9
    *(bytes<0>*)<sym> = t589;

    // 0x14248e47b: lea esi, [rdx + rdx]
    *(bytes<0>*)<sym> = t590;

    // 0x14248e48b: add r10d, dword ptr [rbp - 0x190]
    *(bytes<0>*)<sym> = t591;

    // 0x14248e494: neg r10d
    *(bytes<0>*)<sym> = t592;

    // 0x14248e497: test r10d, 0x3ff
    *(bytes<0>*)<sym> = t593;

    // 0x14248e4a4: cmp word ptr [rbp - 0x148], r8w
    *(bytes<0>*)<sym> = t594;

    // 0x14248e4ba: movzx eax, bl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x14248e4bd: shl eax, 0x1e
    *(bytes<0>*)<sym> = t597;

    // 0x14248e4cb: and edx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x14248e4cd: or edx, eax
    *(bytes<0>*)<sym> = t599;

    // 0x14248e4cf: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = t600;
    *(uint8_t*)0x7fff001fed72 = t601;
    *(uint8_t*)0x7fff001fed71 = t602;
    *(uint32_t*)0x7fff001fed70 = v19599;

    // 0x14248e502: cmp rax, rbx
    *(bytes<0>*)<sym> = v19631;

    // 0x14248e54b: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0xff;
    *(uint8_t*)0x7fff001febf6 = 0xff;
    *(uint8_t*)0x7fff001febf5 = 0xff;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0xff;
    *(uint8_t*)0x7fff001febf2 = 0xff;
    *(uint8_t*)0x7fff001febf1 = 0xfb;
    *(uint64_t*)0x7fff001febf0 = v19713;

    // 0x14248e569: mov qword ptr [rbp - 0x3c8], r10
    *(uint8_t*)0x7fff001fea6f = 0xba;
    *(uint8_t*)0x7fff001fea6e = 0xa;
    *(uint8_t*)0x7fff001fea6d = 0x83;
    *(uint8_t*)0x7fff001fea6c = 0x8e;
    *(uint8_t*)0x7fff001fea6b = 0x79;
    *(uint8_t*)0x7fff001fea6a = 0x89;
    *(uint8_t*)0x7fff001fea69 = 0x41;
    *(uint64_t*)0x7fff001fea68 = v19768;

    // 0x14248e5b5: mov qword ptr [rbp - 0x3c0], rcx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x1;
    *(uint8_t*)0x7fff001fea73 = 0x40;
    *(uint8_t*)0x7fff001fea72 = 0x19;
    *(uint8_t*)0x7fff001fea71 = 0x78;
    *(uint64_t*)0x7fff001fea70 = v19845;

    // 0x14248e5c6: cmp rax, rbx
    *(bytes<0>*)<sym> = v19874;

    // 0x14248e5d9: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v19908;

    // 0x14248e61b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19981;

    // 0x14248e64b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v20050;

    // 0x14248e658: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14248e684: lea r10d, [rax + r14]
    *(bytes<0>*)<sym> = t603;

    // 0x14248e68f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20167;

    // 0x14248e6a7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20226;

    // 0x14248e6bf: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v20277;

    // 0x14248e6d5: mov dword ptr [rbp - 0xb0], r10d
    *(uint8_t*)0x7fff001fed83 = t604;
    *(uint8_t*)0x7fff001fed82 = t605;
    *(uint8_t*)0x7fff001fed81 = t606;
    *(uint32_t*)0x7fff001fed80 = v20148;

    // 0x14248e6ee: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t607;
    *(uint8_t*)0x7fff001febfe = t608;
    *(uint8_t*)0x7fff001febfd = t609;
    *(uint8_t*)0x7fff001febfc = t610;
    *(uint8_t*)0x7fff001febfb = t604;
    *(uint8_t*)0x7fff001febfa = t605;
    *(uint8_t*)0x7fff001febf9 = t606;
    *(uint64_t*)0x7fff001febf8 = v20351;

    // 0x14248e79f: mov ebx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x14248e7b0: mov ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x14248e7cf: mov qword ptr [rbp - 0x3b8], r8
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x7f;
    *(uint8_t*)0x7fff001fea7c = 0xff;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x1f;
    *(uint8_t*)0x7fff001fea79 = 0xeb;
    *(uint64_t*)0x7fff001fea78 = v20754;

    // 0x14248e7fa: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v20800;

    // 0x14248e80e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v20829;

    // 0x14248e81b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20861;

    // 0x14248e81f: and dword ptr [rbp - 0xf8], ebx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14248e82b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20893;

    // 0x14248e82f: and r9d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x14248e832: mov dword ptr [rbp - 0x150], r9d
    *(uint8_t*)0x7fff001fece3 = t614;
    *(uint8_t*)0x7fff001fece2 = t615;
    *(uint8_t*)0x7fff001fece1 = t616;
    *(uint32_t*)0x7fff001fece0 = v20911;

    // 0x14248e839: and dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = t617;
    *(uint8_t*)0x7fff001fed82 = t618;
    *(uint8_t*)0x7fff001fed81 = t619;
    *(uint32_t*)0x7fff001fed80 = t613;

    // 0x14248e83f: and r15d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x14248e842: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t620;
    *(uint8_t*)0x7fff001fecee = t621;
    *(uint8_t*)0x7fff001feced = t622;
    *(uint8_t*)0x7fff001fecec = t623;
    *(uint8_t*)0x7fff001feceb = t624;
    *(uint8_t*)0x7fff001fecea = t625;
    *(uint8_t*)0x7fff001fece9 = t626;
    *(uint64_t*)0x7fff001fece8 = v20939;

    // 0x14248e853: and ecx, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x14248e855: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t627;
    *(uint8_t*)0x7fff001fed1e = t628;
    *(uint8_t*)0x7fff001fed1d = t629;
    *(uint8_t*)0x7fff001fed1c = t630;
    *(uint8_t*)0x7fff001fed1b = t631;
    *(uint8_t*)0x7fff001fed1a = t632;
    *(uint8_t*)0x7fff001fed19 = t633;
    *(uint64_t*)0x7fff001fed18 = v20962;

    // 0x14248e85c: lea ebx, [rax + 0xc]
    *(bytes<0>*)<sym> = t634;

    // 0x14248e866: cmp al, 0x1f
    *(bytes<0>*)<sym> = t635;

    // 0x14248e86b: cmp al, bl
    *(bytes<0>*)<sym> = t636;

    // 0x14248e875: mov byte ptr [rbp - 0xa5], cl
    *(uint8_t*)0x7fff001fed8b = t637;
    *(uint8_t*)0x7fff001fed8b = t637;

    // 0x14248e87e: and eax, 0x2d
    *(bytes<0>*)<sym> = t638;

    // 0x14248e881: add eax, eax
    *(bytes<0>*)<sym> = t639;

    // 0x14248e888: add ecx, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x14248e88d: sub ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x14248e8a2: and edx, eax
    *(bytes<0>*)<sym> = t642;

    // 0x14248e8a4: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = t643;
    *(uint8_t*)0x7fff001fedd6 = t644;
    *(uint8_t*)0x7fff001fedd5 = t645;
    *(uint8_t*)0x7fff001fedd4 = t646;
    *(uint32_t*)0x7fff001fedd4 = v21101;

    // 0x14248e8a7: and ecx, eax
    *(bytes<0>*)<sym> = t647;

    // 0x14248e8a9: mov dword ptr [rbp - 0x1f8], ecx
    *(uint8_t*)0x7fff001fec3b = t648;
    *(uint8_t*)0x7fff001fec3a = t649;
    *(uint8_t*)0x7fff001fec39 = t650;
    *(uint8_t*)0x7fff001fec38 = t651;
    *(uint32_t*)0x7fff001fec38 = v21116;

    // 0x14248e8c4: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21133;

    // 0x14248e8dd: cmp word ptr [rbp - 0x158], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e8e7: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x14248e8f9: cmp word ptr [rbp - 0x10c], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e91a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t652;
    *(uint8_t*)0x7fff001fee2e = t653;
    *(uint8_t*)0x7fff001fee2d = t654;
    *(uint8_t*)0x7fff001fee2c = t655;
    *(uint8_t*)0x7fff001fee2b = t468;
    *(uint8_t*)0x7fff001fee2a = t469;
    *(uint8_t*)0x7fff001fee29 = t470;
    *(uint64_t*)0x7fff001fee28 = v21259;

    // 0x14248e923: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e934: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e93b: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14248e949: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v21342;

    // 0x14248e952: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14248e960: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v21372;

    // 0x14248e96e: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint64_t*)0x7fff001feb68 = v21392;

    // 0x14248e97a: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e983: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21427;

    // 0x14248e994: cmp r8w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e99b: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x14248e9a3: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248e9ad: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21487;

    // 0x14248e9e3: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v21562;

    // 0x14248ea02: mov qword ptr [rbp - 0x2c0], r12
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v21611;

    // 0x14248ea0f: cmp si, word ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ea19: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x14248ea21: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ea2b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21672;

    // 0x14248ea35: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v21685;

    // 0x14248ea8e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21797;

    // 0x14248eaaa: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v21846;

    // 0x14248eab3: mov edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t613;

    // 0x14248eab9: cmp word ptr [rbp - 0x1a8], dx
    *(bytes<0>*)<sym> = t656;

    // 0x14248eac3: mov dword ptr [rbp - 0x3c], ecx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t657;
    *(uint32_t*)0x7fff001fedf4 = t658;

    // 0x14248eacc: cmp dx, word ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ead6: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21908;

    // 0x14248eae1: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v21921;

    // 0x14248eaeb: mov dword ptr [rbp - 0x190], r12d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x14248eb30: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v22036;

    // 0x14248eb4d: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22085;

    // 0x14248eb5c: cmp word ptr [rbp - 0xa4], di
    *(bytes<0>*)<sym> = t659;

    // 0x14248eb66: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint32_t*)0x7fff001febc8 = t660;

    // 0x14248eb6e: mov edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t613;

    // 0x14248eb74: cmp word ptr [rbp - 0x148], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248eb7e: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14248ebf4: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x14248ebfc: mov dword ptr [rbp - 0x1e4], ecx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x14248ec07: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22331;

    // 0x14248ec45: mov ecx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t658;

    // 0x14248ec48: add eax, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x14248ec56: add eax, dword ptr [rbp - 0x268]
    *(bytes<0>*)<sym> = t662;

    // 0x14248ec70: and r9d, r13d
    *(bytes<0>*)<sym> = t663;

    // 0x14248ec73: mov dword ptr [rbp - 0xa4], r9d
    *(uint8_t*)0x7fff001fed8f = t664;
    *(uint8_t*)0x7fff001fed8e = t665;
    *(uint8_t*)0x7fff001fed8d = t666;
    *(uint8_t*)0x7fff001fed8c = t667;
    *(uint32_t*)0x7fff001fed8c = v22512;

    // 0x14248ec84: cmp word ptr [rbp - 0x118], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ec90: mov dword ptr [rbp - 0x18c], r9d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x14248eca3: cmp dword ptr [rbp - 0x5c], r13d
    *(bytes<0>*)<sym> = t668;

    // 0x14248ecab: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v22578;

    // 0x14248ecdf: add r13d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x14248ecef: shr ecx, 9
    *(bytes<0>*)<sym> = t669;

    // 0x14248ecfb: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t670;
    *(uint8_t*)0x7fff001fee2e = t671;
    *(uint8_t*)0x7fff001fee2d = t672;
    *(uint8_t*)0x7fff001fee2c = t673;
    *(uint8_t*)0x7fff001fee2b = t674;
    *(uint8_t*)0x7fff001fee2a = t675;
    *(uint8_t*)0x7fff001fee29 = t676;
    *(uint64_t*)0x7fff001fee28 = v22718;

    // 0x14248ecff: lea esi, [rcx + r13*2]
    *(bytes<0>*)<sym> = t677;

    // 0x14248ed09: mov dword ptr [rbp - 0x1dc], esi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x14248ed14: and edi, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x14248ed16: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = t679;
    *(uint8_t*)0x7fff001fed62 = t680;
    *(uint8_t*)0x7fff001fed61 = t681;
    *(uint8_t*)0x7fff001fed60 = t682;
    *(uint32_t*)0x7fff001fed60 = v22756;

    // 0x14248ed1f: mov dword ptr [rbp - 0x1e0], r11d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x14248ed29: and edx, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x14248ed2b: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = t683;
    *(uint8_t*)0x7fff001fec06 = t684;
    *(uint8_t*)0x7fff001fec05 = t685;
    *(uint8_t*)0x7fff001fec04 = t686;
    *(uint8_t*)0x7fff001fec03 = t687;
    *(uint8_t*)0x7fff001fec02 = t688;
    *(uint8_t*)0x7fff001fec01 = t689;
    *(uint64_t*)0x7fff001fec00 = v22789;

    // 0x14248ed36: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t690;
    *(uint8_t*)0x7fff001fed9e = t691;
    *(uint8_t*)0x7fff001fed9d = t692;
    *(uint8_t*)0x7fff001fed9c = t693;
    *(uint8_t*)0x7fff001fed9b = t694;
    *(uint8_t*)0x7fff001fed9a = t695;
    *(uint8_t*)0x7fff001fed99 = t696;
    *(uint64_t*)0x7fff001fed98 = v22807;

    // 0x14248ed3d: and edx, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x14248ed3f: mov qword ptr [rbp - 0x3a8], rdx
    *(uint8_t*)0x7fff001fea8f = t697;
    *(uint8_t*)0x7fff001fea8e = t698;
    *(uint8_t*)0x7fff001fea8d = t699;
    *(uint8_t*)0x7fff001fea8c = t700;
    *(uint8_t*)0x7fff001fea8b = t701;
    *(uint8_t*)0x7fff001fea8a = t702;
    *(uint8_t*)0x7fff001fea89 = t703;
    *(uint64_t*)0x7fff001fea88 = v22829;

    // 0x14248ed4d: shr ecx, 9
    *(bytes<0>*)<sym> = t704;

    // 0x14248ed50: lea edx, [rcx + rax*2]
    *(bytes<0>*)<sym> = t705;

    // 0x14248ed53: mov dword ptr [rbp - 0x330], edx
    *(uint8_t*)0x7fff001feb03 = t706;
    *(uint8_t*)0x7fff001feb02 = t707;
    *(uint8_t*)0x7fff001feb01 = t708;
    *(uint8_t*)0x7fff001feb00 = t709;
    *(uint32_t*)0x7fff001feb00 = v22857;

    // 0x14248ed5e: and edx, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x14248ed60: mov dword ptr [rbp - 0x310], edx
    *(uint8_t*)0x7fff001feb23 = t711;
    *(uint8_t*)0x7fff001feb22 = t712;
    *(uint8_t*)0x7fff001feb21 = t713;
    *(uint8_t*)0x7fff001feb20 = t714;
    *(uint32_t*)0x7fff001feb20 = v22869;

    // 0x14248ed6e: cmp di, word ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t715;

    // 0x14248ed75: mov esi, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x14248ed77: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = t716;

    // 0x14248ed7d: lea ecx, [rax + r9]
    *(bytes<0>*)<sym> = t717;

    // 0x14248ed81: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t718;
    *(uint8_t*)0x7fff001feb7e = t719;
    *(uint8_t*)0x7fff001feb7d = t720;
    *(uint8_t*)0x7fff001feb7c = t721;
    *(uint8_t*)0x7fff001feb7b = t722;
    *(uint8_t*)0x7fff001feb7a = t723;
    *(uint8_t*)0x7fff001feb79 = t724;
    *(uint64_t*)0x7fff001feb78 = v22914;

    // 0x14248ed8d: add eax, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x14248ed91: sub eax, esi
    *(bytes<0>*)<sym> = t726;

    // 0x14248ed93: sub eax, edx
    *(bytes<0>*)<sym> = t727;

    // 0x14248ed97: shl eax, 0xa
    *(bytes<0>*)<sym> = t728;

    // 0x14248ed9a: or eax, edi
    *(bytes<0>*)<sym> = t729;

    // 0x14248ed9c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t730;
    *(uint8_t*)0x7fff001fee16 = t731;
    *(uint8_t*)0x7fff001fee15 = t732;
    *(uint8_t*)0x7fff001fee14 = t733;
    *(uint8_t*)0x7fff001fee13 = t734;
    *(uint8_t*)0x7fff001fee12 = t735;
    *(uint8_t*)0x7fff001fee11 = t736;
    *(uint64_t*)0x7fff001fee10 = v22969;

    // 0x14248edb0: and ecx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x14248edb2: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = t738;
    *(uint8_t*)0x7fff001fedd6 = t739;
    *(uint8_t*)0x7fff001fedd5 = t740;
    *(uint8_t*)0x7fff001fedd4 = t741;
    *(uint32_t*)0x7fff001fedd4 = v22998;

    // 0x14248edb5: and edx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x14248edbc: mov dword ptr [rbp - 0x314], edx
    *(uint8_t*)0x7fff001feb1f = t743;
    *(uint8_t*)0x7fff001feb1e = t744;
    *(uint8_t*)0x7fff001feb1d = t745;
    *(uint8_t*)0x7fff001feb1c = t746;
    *(uint32_t*)0x7fff001feb1c = v23013;

    // 0x14248edd2: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v23034;

    // 0x14248ede2: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23055;

    // 0x14248edfe: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v23094;

    // 0x14248ee05: mov dword ptr [rbp - 0x78], r13d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14248ee0f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t747;
    *(uint8_t*)0x7fff001fee06 = t748;
    *(uint8_t*)0x7fff001fee05 = t749;
    *(uint8_t*)0x7fff001fee04 = t750;
    *(uint8_t*)0x7fff001fee03 = t518;
    *(uint8_t*)0x7fff001fee02 = t519;
    *(uint8_t*)0x7fff001fee01 = t520;
    *(uint64_t*)0x7fff001fee00 = v23122;

    // 0x14248ee2a: cmp word ptr [rbp - 0x208], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ee36: mov dword ptr [rbp - 0x320], eax
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x14248ee45: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ee53: mov dword ptr [rbp - 0x31c], edi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x1;
    *(uint32_t*)0x7fff001feb14 = 0x1;

    // 0x14248ee60: mov dword ptr [rbp - 0x248], edi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x14248ee6f: cmp word ptr [rbp - 0xd4], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ee7c: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14248ee93: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ee9c: mov dword ptr [rbp - 0x328], ebx
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x1;
    *(uint32_t*)0x7fff001feb08 = 0x1;

    // 0x14248eea6: mov dword ptr [rbp - 0x80], ebx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14248eeb5: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248eebe: mov dword ptr [rbp - 0x324], eax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x14248eed6: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248eedf: mov dword ptr [rbp - 0x318], r9d
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x1;
    *(uint32_t*)0x7fff001feb18 = 0x1;

    // 0x14248eefb: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ef08: mov dword ptr [rbp - 0x2d0], eax
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x1;

    // 0x14248ef22: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ef29: mov dword ptr [rbp - 0x32c], eax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x14248ef31: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14248ef3c: test dword ptr [rbp - 0x1fc], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ef49: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = 0x1;
    *(uint32_t*)0x7fff001fec28 = 0x1;

    // 0x14248ef59: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248ef60: mov dword ptr [rbp - 0x1fc], eax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x14248ef7d: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v23612;

    // 0x14248ef9f: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x14248efb4: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248efc1: mov dword ptr [rbp - 0x2c8], eax
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint32_t*)0x7fff001feb68 = 0x1;

    // 0x14248efd4: cmp dx, word ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248efde: mov dword ptr [rbp - 0x1f4], eax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x14248efe6: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x14248eff1: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248effa: mov dword ptr [rbp - 0x30c], eax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint32_t*)0x7fff001feb24 = 0x0;

    // 0x14248f002: test dword ptr [rbp - 0x1ec], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248f011: mov dword ptr [rbp - 0x308], eax
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint8_t*)0x7fff001feb28 = 0x1;
    *(uint32_t*)0x7fff001feb28 = 0x1;

    // 0x14248f03d: mov dword ptr [rbp - 0x88], r9d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14248f049: mov qword ptr [rbp - 0x220], r8
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v23642;

    // 0x14248f06d: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v23930;

    // 0x14248f07b: mov dword ptr [rbp - 0x2e8], edi
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint32_t*)0x7fff001feb48 = 0x0;

    // 0x14248f083: mov dword ptr [rbp - 0x2fc], esi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint32_t*)0x7fff001feb34 = 0x0;

    // 0x14248f08b: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14248f091: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23914;

    // 0x14248f09e: cmp di, word ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248f0aa: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x14248f0c1: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248f0c9: mov dword ptr [rbp - 0x2c0], edx
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x1;

    // 0x14248f0d5: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x14248f0e0: cmp di, word ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248f0ec: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x14248f0f4: test dword ptr [rbp - 0x1f0], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248f101: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x1;
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x14248f157: mov dword ptr [rbp - 0x2e4], edx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint32_t*)0x7fff001feb4c = 0x0;

    // 0x14248f15f: mov dword ptr [rbp - 0x2f0], esi
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint8_t*)0x7fff001feb40 = 0x0;
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x14248f169: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14248f172: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v24236;

    // 0x14248f181: cmp word ptr [rbp - 0x104], ax
    *(bytes<0>*)<sym> = t751;

    // 0x14248f18b: mov dword ptr [rbp - 0x20c], ecx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = t752;
    *(uint32_t*)0x7fff001fec24 = t753;

    // 0x14248f191: mov edx, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t658;

    // 0x14248f199: test r15d, 0x3ff
    *(bytes<0>*)<sym> = t754;

    // 0x14248f1a3: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = t755;
    *(uint32_t*)0x7fff001fec48 = t756;

    // 0x14248f1a9: and eax, edx
    *(bytes<0>*)<sym> = t757;

    // 0x14248f1ab: or eax, ecx
    *(bytes<0>*)<sym> = t758;

    // 0x14248f1ad: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = t759;
    *(uint8_t*)0x7fff001febd2 = t760;
    *(uint8_t*)0x7fff001febd1 = t761;
    *(uint32_t*)0x7fff001febd0 = v24401;
```
