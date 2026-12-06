# Devirtualized pseudocode — chain bdll_1803be20f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803be20f` |
| seed | `0x6febf5ec4e767e6d` |
| insns_emulated | `4000` |
| expected_insns | `1014` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681511` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1954 |
| raw mem_writes | 5995 |
| stmts after lifting | 4391 |
| constant-only writes before fold | 2519 |
| constant-only writes after fold  | 2519 |
| byte-stores coalesced | 230 |
| stmts killed by DCE | 1994 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x8
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681513
```

## CSE common sub-expressions

```
    t1 = (v3042 ^ 0x600000000400)
    t2 = (v4845 & v4847)
    t3 = (0x8 + v4843)
    t4 = (v4856 & v4847)
    t5 = (v4865 >> 0x23)
    t6 = zext<?>(v4882)
    t7 = (v4883 << 0x23)
    t8 = (v4858 - v4891)
    t9 = (v4906 + v4899)
   t10 = zext<?>(v4928)
   t11 = zext<?>(v4931)
   t12 = (v4939 >> 0x1d)
   t13 = concat(0x0, ((v4959 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v4967)
   t15 = (v4976 << 0x1d)
   t16 = (v4932 | v4978)
   t17 = (v4992 >> 0x3a)
   t18 = concat(0xbd60b1b1b7bca8, ((v5006 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, (((v4959 == 1) ? 0x1 : 0x0) & ((v5006 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, ((((v4959 == 1) ? 0x1 : 0x0) & ((v5006 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4994)))
   t21 = (v5025 & v4985)
   t22 = zext<?>(v5035)
   t23 = (v5036 << 0x3a)
   t24 = (v5027 - v4891)
   t25 = (v5045 + v5038)
   t26 = (v5053 - v4924)
   t27 = (v4924 + v4891)
   t28 = (v6840 - v6834)
   t29 = (v6830 - v6834)
   t30 = (v6862 - v6858)
   t31 = (v6880 - v6834)
   t32 = (v6918 - v6858)
   t33 = (v6904 + v6858)
   t34 = (v6997 - v6995)
   t35 = (v6995 + v7011)
   t36 = (v7023 - v7015)
   t37 = (v7011 + v7033)
   t38 = (v6999 - v7037)
   t39 = -(v7015)
   t40 = (v7069 - v7033)
   t41 = (v7033 + v7015)
   t42 = -(v7237)
   t43 = (v7275 - v7237)
   t44 = (v7285 - v7259)
   t45 = (v7301 + v7293)
   t46 = (v7326 - v7237)
   t47 = (v7237 + v7259)
   t48 = (v7334 - v7259)
   t49 = (v7352 - v7342)
   t50 = (v7354 - v7311)
   t51 = (v7344 - v7311)
   t52 = (v7392 + v7382)
   t53 = (v7402 + v7311)
   t54 = (v7546 - v7540)
   t55 = (v7518 - v7540)
   t56 = (v7568 - v7564)
   t57 = (v7586 - v7540)
   t58 = (v7624 - v7564)
   t59 = (v7610 + v7564)
   t60 = (v7683 - v7681)
   t61 = (v8179 * v8177)
   t62 = (v8185 >> 0x20)
   t63 = (v8194 >> 0x3c)
   t64 = (v8187 >> (zext<64>(extract<7:0>(v8196)) & 0x3f))
   t65 = (v9540 & v9538)
   t66 = (0x8 + v9536)
   t67 = (v9538 & v9549)
   t68 = (v9558 >> 0x28)
   t69 = zext<?>(v9575)
   t70 = (v9576 << 0x28)
   t71 = (v9551 + v9593)
   t72 = (v9601 + v9584)
   t73 = (v9609 - v8985)
   t74 = (v9617 - v9511)
   t75 = (v9686 - v9633)
   t76 = (v9702 + v9633)
   t77 = (v9718 + v9726)
   t78 = zext<?>(v9833)
   t79 = zext<?>(v9836)
   t80 = zext<?>(v9844)
   t81 = zext<?>(v9849)
   t82 = (v9857 >> 0x15)
   t83 = zext<?>(v9866)
   t84 = zext<?>(v9869)
   t85 = zext<?>(v9885)
   t86 = (v9886 << 0x15)
   t87 = (v9850 | v9896)
   t88 = zext<?>(v9910)
   t89 = (v9918 >> 0x2a)
   t90 = zext<?>(v9927)
   t91 = zext<?>(v9930)
   t92 = zext<?>(v9946)
   t93 = (v9947 << 0x2a)
   t94 = (v9903 & v9964)
   t95 = (v9966 | v9957)
   t96 = zext<?>(v9980)
   t97 = (v9988 >> 0x3f)
   t98 = concat(0x3ffffffff, (((~(v9999) & ~(v10003)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x3ffffffff, ((((~(v9999) & ~(v10003)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9990)))
  t100 = zext<?>(v10015)
  t101 = (v10016 << 0x3f)
  t102 = ((extract<0:0>((v9973 >> 0x3f)) == 0) ? v9973 : (v9973 & (v9973 - 0x8000000000000000)))
  t103 = (v10026 | v10018)
  t104 = (v10039 & v10035)
  t105 = (v9549 & v10035)
  t106 = (v9536 >> 0x25)
  t107 = zext<?>(v10070)
  t108 = (v10071 << 0x25)
  t109 = (v10079 | v10048)
  t110 = (v10086 - v10028)
  t111 = (v10103 + v10028)
  t112 = (v10134 - v10107)
  t113 = (v10126 + v10136)
  t114 = zext<?>(v10160)
  t115 = zext<?>(v10163)
  t116 = zext<?>(v10171)
  t117 = (v10179 >> 0x1e)
  t118 = zext<?>(v10199)
  t119 = zext<?>(v10202)
  t120 = zext<?>(v10218)
  t121 = zext<?>(v10227)
  t122 = (v10219 << 0x1e)
  t123 = (v10172 | v10235)
  t124 = (v10249 >> 0x3c)
  t125 = concat(extract<63:8>(v10251), (extract<7:0>(v10251) + zext<?>(v10260)))
  t126 = (v10410 & v10242)
  t127 = zext<?>(v10420)
  t128 = (v10421 << 0x3c)
  t129 = (v10412 - v10107)
  t130 = (v10430 + v10423)
  t131 = (v10107 + v10154)
  t132 = (v10438 - v10154)
  t133 = zext<?>(v10630)
  t134 = zext<?>(v10635)
  t135 = zext<?>(v10644)
  t136 = zext<?>(v10647)
  t137 = zext<?>(v10658)
  t138 = zext<?>(v10666)
  t139 = (v10676 >> 0x15)
  t140 = (v10696 >> 0x15)
  t141 = concat(0x0, (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((v10745 == 0) ? 0x1 : 0x0))
  t143 = zext<?>(v10749)
  t144 = zext<?>(v10760)
  t145 = zext<?>(v10769)
  t146 = (v10770 << 0x15)
  t147 = (v10667 | v10780)
  t148 = zext<?>(v10794)
  t149 = (v10802 >> 0x2a)
  t150 = (v10633 >> 0x2a)
  t151 = zext<?>(v10818)
  t152 = zext<?>(v10827)
  t153 = zext<?>(v10836)
  t154 = concat(0x0, (((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((v10873 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v10888)
  t157 = zext<?>(v10891)
  t158 = zext<?>(v10899)
  t159 = concat(0x0, ((v10926 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, ((v10926 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v10932)
  t162 = (v10787 & v10941)
  t163 = zext<?>(v10950)
  t164 = zext<?>(v10953)
  t165 = zext<?>(v10961)
  t166 = zext<?>(v10971)
  t167 = zext<?>(v10980)
  t168 = (v10981 << 0x2a)
  t169 = (v10943 | v10991)
  t170 = (v11005 >> 0x3f)
  t171 = (v11014 >> 0x3f)
  t172 = zext<?>(v11030)
  t173 = zext<?>(v11041)
  t174 = zext<?>(v11049)
  t175 = zext<?>(v11058)
  t176 = concat(0x1fff, (((~(v11068) & ~(v11072)) == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((v10873 == 1) ? 0x1 : 0x0) & (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, ((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | (((v10873 == 1) ? 0x1 : 0x0) & (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0))))
  t179 = concat(extract<63:8>(v11076), ((v11099 == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v11076), (((v11099 == 1) ? 0x1 : 0x0) & ((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | (((v10873 == 1) ? 0x1 : 0x0) & (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0)))))
  t181 = concat(0x0, (((v10926 == 1) ? 0x1 : 0x0) & ((v10745 == 0) ? 0x1 : 0x0)))
  t182 = concat(0x0, (((v10926 == 0) ? 0x1 : 0x0) | (((v10926 == 1) ? 0x1 : 0x0) & ((v10745 == 0) ? 0x1 : 0x0))))
  t183 = concat(extract<63:8>(v11076), ((((v11099 == 1) ? 0x1 : 0x0) & ((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | (((v10873 == 1) ? 0x1 : 0x0) & (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0)))) | (((~(v11068) & ~(v11072)) == 1) ? 0x1 : 0x0)))
  t184 = concat(extract<63:8>(v11059), ((v11136 == 0) ? 0x1 : 0x0))
  t185 = concat(0x1fff, ((v11136 == 1) ? 0x1 : 0x0))
  t186 = concat(0x1fff, (((v11136 == 1) ? 0x1 : 0x0) & (((v10926 == 0) ? 0x1 : 0x0) | (((v10926 == 1) ? 0x1 : 0x0) & ((v10745 == 0) ? 0x1 : 0x0)))))
  t187 = concat(0x1fff, ((((v11136 == 1) ? 0x1 : 0x0) & (((v10926 == 0) ? 0x1 : 0x0) | (((v10926 == 1) ? 0x1 : 0x0) & ((v10745 == 0) ? 0x1 : 0x0)))) | ((v11136 == 0) ? 0x1 : 0x0)))
  t188 = concat(0x1fff, (((((v11136 == 1) ? 0x1 : 0x0) & (((v10926 == 0) ? 0x1 : 0x0) | (((v10926 == 1) ? 0x1 : 0x0) & ((v10745 == 0) ? 0x1 : 0x0)))) | ((v11136 == 0) ? 0x1 : 0x0)) ^ ((((v11099 == 1) ? 0x1 : 0x0) & ((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | (((v10873 == 1) ? 0x1 : 0x0) & (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0)))) | (((~(v11068) & ~(v11072)) == 1) ? 0x1 : 0x0))))
  t189 = zext<?>(v11171)
  t190 = (v11172 << 0x3f)
  t191 = ((extract<0:0>((v10998 >> 0x3f)) == 0) ? v10998 : (v10998 & (v10998 - 0x8000000000000000)))
  t192 = (v11182 | v11174)
  t193 = (v11191 - v11184)
  t194 = -(v11184)
  t195 = (v11209 - v11203)
  t196 = (v11253 - v11184)
  t197 = (v11260 - v11247)
  t198 = (v11247 + v11184)
  t199 = (v11276 + v11286)
  t200 = (v11268 - v11286)
  t201 = (v11306 + v11298)
  t202 = (v11358 + v11290)
  t203 = (v12773 - v12771)
  t204 = (v12793 - v12771)
  t205 = (v12816 + v12808)
  t206 = (v12840 - v12832)
  t207 = -(v13049)
  t208 = (v13059 + v12854)
  t209 = (v13063 + v12771)
  t210 = (v13148 - v13150)
  t211 = (v13174 + v13150)
  t212 = (v13182 - v13224)
  t213 = -(v13260)
  t214 = (v13276 + v13252)
  t215 = (v13299 - v13301)
  t216 = (v13311 + v13301)
  t217 = (v13323 - v13315)
  t218 = (v13339 - v13315)
  t219 = (v13325 - v13361)
  t220 = (v13361 + v13315)
  t221 = (v13379 - v13315)
  t222 = (v13381 + v13107)
  t223 = (v13397 - v13357)
  t224 = (v13433 + v13425)
  t225 = (v13443 + v13417)
  t226 = (v13479 - v13481)
  t227 = (v13497 - v13481)
  t228 = (v13481 + v13519)
  t229 = (v13483 - v13519)
  t230 = -(v13555)
  t231 = (v13571 + v13547)
  t232 = -(v13603)
  t233 = (v13617 - v13613)
  t234 = (v13603 + v13613)
  t235 = (v13605 - v13613)
  t236 = (v13638 + v13627)
  t237 = (v13646 - v13627)
  t238 = (v13670 + v13654)
  t239 = (v14008 * v14006)
  t240 = (v14014 >> 0x20)
  t241 = (v14023 >> 0x3c)
  t242 = (v14016 >> (zext<64>(extract<7:0>(v14025)) & 0x3f))
  t243 = (v14010 ^ v14032)
  t244 = (v14070 * v14006)
  t245 = (v14077 ^ v13844)
  t246 = (v14132 * v14081)
  t247 = (v14138 ^ v14134)
  t248 = zext<?>(v14160)
  t249 = (v14170 * v14081)
  t250 = (v14176 ^ v14172)
  t251 = (((v14204 | v14208) == 1) ? v14122 : v14194)
  t252 = (((~(v14225) & ~(v14229)) == 1) ? v14178 : v14221)
  t253 = (v14233 * v14081)
  t254 = (v14239 ^ v13844)
  t255 = (v14252 ^ v14235)
  t256 = (v14266 * v14081)
  t257 = (v14272 - v14268)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2247)
  t315 = extract<55:48>(v2247)
  t316 = extract<47:40>(v2247)
  t317 = extract<39:32>(v2247)
  t318 = extract<31:24>(v2247)
  t319 = extract<23:16>(v2247)
  t320 = extract<15:8>(v2247)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2848)
  t343 = extract<55:48>(v2848)
  t344 = extract<47:40>(v2848)
  t345 = extract<39:32>(v2848)
  t346 = extract<31:24>(v2848)
  t347 = extract<23:16>(v2848)
  t348 = extract<15:8>(v2848)
  t349 = extract<63:56>(v2975)
  t350 = extract<55:48>(v2975)
  t351 = extract<47:40>(v2975)
  t352 = extract<39:32>(v2975)
  t353 = extract<31:24>(v2975)
  t354 = extract<23:16>(v2975)
  t355 = extract<15:8>(v2975)
  t356 = extract<63:56>(v3044)
  t357 = extract<55:48>(v3044)
  t358 = extract<47:40>(v3044)
  t359 = extract<39:32>(v3044)
  t360 = extract<31:24>(v3044)
  t361 = extract<23:16>(v3044)
  t362 = extract<15:8>(v3044)
  t363 = extract<63:56>(v3062)
  t364 = extract<55:48>(v3062)
  t365 = extract<47:40>(v3062)
  t366 = extract<39:32>(v3062)
  t367 = extract<31:24>(v3062)
  t368 = extract<23:16>(v3062)
  t369 = extract<15:8>(v3062)
  t370 = extract<63:56>(v3075)
  t371 = extract<55:48>(v3075)
  t372 = extract<47:40>(v3075)
  t373 = extract<39:32>(v3075)
  t374 = extract<31:24>(v3075)
  t375 = extract<23:16>(v3075)
  t376 = extract<15:8>(v3075)
  t377 = extract<63:56>(v3088)
  t378 = extract<55:48>(v3088)
  t379 = extract<47:40>(v3088)
  t380 = extract<39:32>(v3088)
  t381 = extract<31:24>(v3088)
  t382 = extract<23:16>(v3088)
  t383 = extract<15:8>(v3088)
  t384 = extract<63:56>(v3101)
  t385 = extract<55:48>(v3101)
  t386 = extract<47:40>(v3101)
  t387 = extract<39:32>(v3101)
  t388 = extract<31:24>(v3101)
  t389 = extract<23:16>(v3101)
  t390 = extract<15:8>(v3101)
  t391 = extract<63:56>(v3114)
  t392 = extract<55:48>(v3114)
  t393 = extract<47:40>(v3114)
  t394 = extract<39:32>(v3114)
  t395 = extract<31:24>(v3114)
  t396 = extract<23:16>(v3114)
  t397 = extract<15:8>(v3114)
  t398 = extract<63:56>(v3127)
  t399 = extract<55:48>(v3127)
  t400 = extract<47:40>(v3127)
  t401 = extract<39:32>(v3127)
  t402 = extract<31:24>(v3127)
  t403 = extract<23:16>(v3127)
  t404 = extract<15:8>(v3127)
  t405 = extract<63:56>(v3140)
  t406 = extract<55:48>(v3140)
  t407 = extract<47:40>(v3140)
  t408 = extract<39:32>(v3140)
  t409 = extract<31:24>(v3140)
  t410 = extract<23:16>(v3140)
  t411 = extract<15:8>(v3140)
  t412 = (v4858 - v4849)
  t413 = (extract<31:0>(v4867) + zext<?>(v4876))
  t414 = extract<31:0>((0x8 + v4843))
  t415 = (v4928 & 0x1fffffff)
  t416 = (v4931 - 0x8)
  t417 = (extract<31:0>(v4943) + extract<31:0>(v4965))
  t418 = (v4967 & 0x1fffffff)
  t419 = ((((v4959 == 1) ? 0x1 : 0x0) & ((v5006 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4994))
  t420 = zext<?>(v5034)
  t421 = extract<63:56>(v6961)
  t422 = extract<55:48>(v6961)
  t423 = extract<47:40>(v6961)
  t424 = extract<39:32>(v6961)
  t425 = extract<31:24>(v6961)
  t426 = extract<23:16>(v6961)
  t427 = extract<15:8>(v6961)
  t428 = extract<63:56>(v7116)
  t429 = extract<55:48>(v7116)
  t430 = extract<47:40>(v7116)
  t431 = extract<39:32>(v7116)
  t432 = extract<31:24>(v7116)
  t433 = extract<23:16>(v7116)
  t434 = extract<15:8>(v7116)
  t435 = extract<63:56>(v7483)
  t436 = extract<55:48>(v7483)
  t437 = extract<47:40>(v7483)
  t438 = extract<39:32>(v7483)
  t439 = extract<31:24>(v7483)
  t440 = extract<23:16>(v7483)
  t441 = extract<15:8>(v7483)
  t442 = extract<63:56>(v7662)
  t443 = extract<55:48>(v7662)
  t444 = extract<47:40>(v7662)
  t445 = extract<39:32>(v7662)
  t446 = extract<31:24>(v7662)
  t447 = extract<23:16>(v7662)
  t448 = extract<15:8>(v7662)
  t449 = extract<63:56>(v7697)
  t450 = extract<55:48>(v7697)
  t451 = extract<47:40>(v7697)
  t452 = extract<39:32>(v7697)
  t453 = extract<31:24>(v7697)
  t454 = extract<23:16>(v7697)
  t455 = extract<15:8>(v7697)
  t456 = extract<63:56>(v8000)
  t457 = extract<55:48>(v8000)
  t458 = extract<47:40>(v8000)
  t459 = extract<39:32>(v8000)
  t460 = extract<31:24>(v8000)
  t461 = extract<23:16>(v8000)
  t462 = extract<15:8>(v8000)
  t463 = extract<63:56>(v8004)
  t464 = extract<55:48>(v8004)
  t465 = extract<47:40>(v8004)
  t466 = extract<39:32>(v8004)
  t467 = extract<31:24>(v8004)
  t468 = extract<23:16>(v8004)
  t469 = extract<15:8>(v8004)
  t470 = extract<63:56>(v8024)
  t471 = extract<55:48>(v8024)
  t472 = extract<47:40>(v8024)
  t473 = extract<39:32>(v8024)
  t474 = extract<31:24>(v8024)
  t475 = extract<23:16>(v8024)
  t476 = extract<15:8>(v8024)
  t477 = extract<63:56>(v8020)
  t478 = extract<55:48>(v8020)
  t479 = extract<47:40>(v8020)
  t480 = extract<39:32>(v8020)
  t481 = extract<31:24>(v8020)
  t482 = extract<23:16>(v8020)
  t483 = extract<15:8>(v8020)
  t484 = extract<63:56>(v7978)
  t485 = extract<55:48>(v7978)
  t486 = extract<47:40>(v7978)
  t487 = extract<39:32>(v7978)
  t488 = extract<31:24>(v7978)
  t489 = extract<23:16>(v7978)
  t490 = extract<15:8>(v7978)
  t491 = extract<63:56>(v8034)
  t492 = extract<55:48>(v8034)
  t493 = extract<47:40>(v8034)
  t494 = extract<39:32>(v8034)
  t495 = extract<31:24>(v8034)
  t496 = extract<23:16>(v8034)
  t497 = extract<15:8>(v8034)
  t498 = extract<63:56>(v8012)
  t499 = extract<55:48>(v8012)
  t500 = extract<47:40>(v8012)
  t501 = extract<39:32>(v8012)
  t502 = extract<31:24>(v8012)
  t503 = extract<23:16>(v8012)
  t504 = extract<15:8>(v8012)
  t505 = extract<63:56>(v7994)
  t506 = extract<55:48>(v7994)
  t507 = extract<47:40>(v7994)
  t508 = extract<39:32>(v7994)
  t509 = extract<31:24>(v7994)
  t510 = extract<23:16>(v7994)
  t511 = extract<15:8>(v7994)
  t512 = extract<63:56>(v8233)
  t513 = extract<55:48>(v8233)
  t514 = extract<47:40>(v8233)
  t515 = extract<39:32>(v8233)
  t516 = extract<31:24>(v8233)
  t517 = extract<23:16>(v8233)
  t518 = extract<15:8>(v8233)
  t519 = extract<63:56>(v8203)
  t520 = extract<55:48>(v8203)
  t521 = extract<47:40>(v8203)
  t522 = extract<39:32>(v8203)
  t523 = extract<31:24>(v8203)
  t524 = extract<23:16>(v8203)
  t525 = extract<15:8>(v8203)
  t526 = extract<63:56>(v8227)
  t527 = extract<55:48>(v8227)
  t528 = extract<47:40>(v8227)
  t529 = extract<39:32>(v8227)
  t530 = extract<31:24>(v8227)
  t531 = extract<23:16>(v8227)
  t532 = extract<15:8>(v8227)
  t533 = extract<63:56>(v8196)
  t534 = extract<55:48>(v8196)
  t535 = extract<47:40>(v8196)
  t536 = extract<39:32>(v8196)
  t537 = extract<31:24>(v8196)
  t538 = extract<23:16>(v8196)
  t539 = extract<15:8>(v8196)
  t540 = extract<63:56>(v8248)
  t541 = extract<55:48>(v8248)
  t542 = extract<47:40>(v8248)
  t543 = extract<39:32>(v8248)
  t544 = extract<31:24>(v8248)
  t545 = extract<23:16>(v8248)
  t546 = extract<15:8>(v8248)
  t547 = extract<63:56>(v8245)
  t548 = extract<55:48>(v8245)
  t549 = extract<47:40>(v8245)
  t550 = extract<39:32>(v8245)
  t551 = extract<31:24>(v8245)
  t552 = extract<23:16>(v8245)
  t553 = extract<15:8>(v8245)
  t554 = extract<63:56>(v8175)
  t555 = extract<55:48>(v8175)
  t556 = extract<47:40>(v8175)
  t557 = extract<39:32>(v8175)
  t558 = extract<31:24>(v8175)
  t559 = extract<23:16>(v8175)
  t560 = extract<15:8>(v8175)
  t561 = extract<63:56>(v8440)
  t562 = extract<55:48>(v8440)
  t563 = extract<47:40>(v8440)
  t564 = extract<39:32>(v8440)
  t565 = extract<31:24>(v8440)
  t566 = extract<23:16>(v8440)
  t567 = extract<15:8>(v8440)
  t568 = extract<63:56>(v8236)
  t569 = extract<55:48>(v8236)
  t570 = extract<47:40>(v8236)
  t571 = extract<39:32>(v8236)
  t572 = extract<31:24>(v8236)
  t573 = extract<23:16>(v8236)
  t574 = extract<15:8>(v8236)
  t575 = extract<63:56>(v8242)
  t576 = extract<55:48>(v8242)
  t577 = extract<47:40>(v8242)
  t578 = extract<39:32>(v8242)
  t579 = extract<31:24>(v8242)
  t580 = extract<23:16>(v8242)
  t581 = extract<15:8>(v8242)
  t582 = extract<63:56>(v8230)
  t583 = extract<55:48>(v8230)
  t584 = extract<47:40>(v8230)
  t585 = extract<39:32>(v8230)
  t586 = extract<31:24>(v8230)
  t587 = extract<23:16>(v8230)
  t588 = extract<15:8>(v8230)
  t589 = (v9551 - v9542)
  t590 = (extract<31:0>(v9560) + zext<?>(v9569))
  t591 = extract<31:0>(v9536)
  t592 = (v9833 & 0x1fffff)
  t593 = extract<31:0>((0x8 + v9536))
  t594 = (v9844 & 0x1fffff)
  t595 = extract<31:0>(v9859)
  t596 = (v9866 & 0x1fffff)
  t597 = (v9849 - v9836)
  t598 = (extract<31:0>(v9859) + zext<?>(v9879))
  t599 = (v9885 & 0x1fffff)
  t600 = extract<31:0>(v9920)
  t601 = (v9927 & 0x1fffff)
  t602 = (v9910 - v9869)
  t603 = (extract<31:0>(v9920) + zext<?>(v9940))
  t604 = (v9946 & 0x1fffff)
  t605 = (v9930 - v9980)
  t606 = ((((~(v9999) & ~(v10003)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9990))
  t607 = zext<?>(v10014)
  t608 = (v10048 - v10041)
  t609 = (extract<31:0>(v10055) + zext<?>(v10064))
  t610 = extract<31:0>(v10037)
  t611 = (v10160 & 0x3fffffff)
  t612 = (v9844 & 0x3fffffff)
  t613 = extract<63:56>(v10037)
  t614 = extract<55:48>(v10037)
  t615 = extract<47:40>(v10037)
  t616 = extract<39:32>(v10037)
  t617 = extract<31:24>(v10037)
  t618 = extract<23:16>(v10037)
  t619 = extract<15:8>(v10037)
  t620 = extract<31:0>(v10192)
  t621 = (v10199 & 0x3fffffff)
  t622 = (v10171 - v10163)
  t623 = (extract<31:0>(v10192) + zext<?>(v10212))
  t624 = (0x3fffffff & v10218)
  t625 = (v10227 - v10202)
  t626 = extract<63:56>(v10279)
  t627 = extract<55:48>(v10279)
  t628 = extract<47:40>(v10279)
  t629 = extract<39:32>(v10279)
  t630 = extract<31:24>(v10279)
  t631 = extract<23:16>(v10279)
  t632 = extract<15:8>(v10279)
  t633 = extract<63:56>(v10292)
  t634 = extract<55:48>(v10292)
  t635 = extract<47:40>(v10292)
  t636 = extract<39:32>(v10292)
  t637 = extract<31:24>(v10292)
  t638 = extract<23:16>(v10292)
  t639 = extract<15:8>(v10292)
  t640 = extract<63:56>(v10318)
  t641 = extract<55:48>(v10318)
  t642 = extract<47:40>(v10318)
  t643 = extract<39:32>(v10318)
  t644 = extract<31:24>(v10318)
  t645 = extract<23:16>(v10318)
  t646 = extract<15:8>(v10318)
  t647 = extract<63:56>(v10331)
  t648 = extract<55:48>(v10331)
  t649 = extract<47:40>(v10331)
  t650 = extract<39:32>(v10331)
  t651 = extract<31:24>(v10331)
  t652 = extract<23:16>(v10331)
  t653 = extract<15:8>(v10331)
  t654 = extract<63:56>(v10344)
  t655 = extract<55:48>(v10344)
  t656 = extract<47:40>(v10344)
  t657 = extract<39:32>(v10344)
  t658 = extract<31:24>(v10344)
  t659 = extract<23:16>(v10344)
  t660 = extract<15:8>(v10344)
  t661 = extract<63:56>(v10370)
  t662 = extract<55:48>(v10370)
  t663 = extract<47:40>(v10370)
  t664 = extract<39:32>(v10370)
  t665 = extract<31:24>(v10370)
  t666 = extract<23:16>(v10370)
  t667 = extract<15:8>(v10370)
  t668 = extract<31:24>(v10391)
  t669 = extract<23:16>(v10391)
  t670 = extract<15:8>(v10391)
  t671 = extract<31:0>(v10391)
  t672 = (extract<7:0>(v10251) + zext<?>(v10260))
  t673 = zext<?>(v10419)
  t674 = extract<63:56>(v10446)
  t675 = extract<55:48>(v10446)
  t676 = extract<47:40>(v10446)
  t677 = extract<39:32>(v10446)
  t678 = extract<31:24>(v10446)
  t679 = extract<23:16>(v10446)
  t680 = extract<15:8>(v10446)
  t681 = extract<31:0>(v10628)
  t682 = (v10630 - extract<31:0>(v10633))
  t683 = extract<31:0>(v10633)
  t684 = -(v10644)
  t685 = (v10647 & 0x1fffff)
  t686 = (v10635 & 0x1fffff)
  t687 = extract<63:56>(v10391)
  t688 = extract<55:48>(v10391)
  t689 = extract<47:40>(v10391)
  t690 = extract<39:32>(v10391)
  t691 = extract<63:56>(v10387)
  t692 = extract<55:48>(v10387)
  t693 = extract<47:40>(v10387)
  t694 = extract<39:32>(v10387)
  t695 = extract<31:24>(v10387)
  t696 = extract<23:16>(v10387)
  t697 = extract<15:8>(v10387)
  t698 = (v10658 - v10666)
  t699 = (extract<31:0>(v10689) + extract<31:0>(v10731))
  t700 = (v10749 - extract<31:0>(v10709))
  t701 = (v10760 - extract<31:0>(v10747))
  t702 = (v10769 & 0x1fffff)
  t703 = (extract<31:0>(v10709) + extract<31:0>(v10747))
  t704 = -(v10818)
  t705 = (v10827 & 0x1fffff)
  t706 = (v10836 - v10794)
  t707 = (v10749 & 0x1fffff)
  t708 = extract<31:0>(v10875)
  t709 = (v10888 & extract<31:0>(v10731))
  t710 = (v10891 | extract<31:0>(v10859))
  t711 = (v10899 + extract<31:0>(v10804))
  t712 = extract<31:0>(v10930)
  t713 = (v10950 & extract<31:0>(v10747))
  t714 = (v10953 | extract<31:0>(v10928))
  t715 = (v10932 - extract<31:0>(v10811))
  t716 = (v10971 - v10961)
  t717 = (v10961 + extract<31:0>(v10811))
  t718 = (v10980 & 0x1fffff)
  t719 = -(v11030)
  t720 = (v11049 & 0x1fffff)
  t721 = (v11058 - v11041)
  t722 = (v10932 & 0x1fffff)
  t723 = (((((v11136 == 1) ? 0x1 : 0x0) & (((v10926 == 0) ? 0x1 : 0x0) | (((v10926 == 1) ? 0x1 : 0x0) & ((v10745 == 0) ? 0x1 : 0x0)))) | ((v11136 == 0) ? 0x1 : 0x0)) ^ ((((v11099 == 1) ? 0x1 : 0x0) & ((((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0) | (((v10873 == 1) ? 0x1 : 0x0) & (((~(v10725) & ~(v10729)) == 1) ? 0x1 : 0x0)))) | (((~(v11068) & ~(v11072)) == 1) ? 0x1 : 0x0)))
  t724 = zext<?>(v11170)
  t725 = extract<63:56>(v11209)
  t726 = extract<55:48>(v11209)
  t727 = extract<47:40>(v11209)
  t728 = extract<39:32>(v11209)
  t729 = extract<31:24>(v11209)
  t730 = extract<23:16>(v11209)
  t731 = extract<15:8>(v11209)
  t732 = extract<63:56>(v11184)
  t733 = extract<55:48>(v11184)
  t734 = extract<47:40>(v11184)
  t735 = extract<39:32>(v11184)
  t736 = extract<31:24>(v11184)
  t737 = extract<23:16>(v11184)
  t738 = extract<15:8>(v11184)
  t739 = extract<63:56>(v11362)
  t740 = extract<55:48>(v11362)
  t741 = extract<47:40>(v11362)
  t742 = extract<39:32>(v11362)
  t743 = extract<31:24>(v11362)
  t744 = extract<23:16>(v11362)
  t745 = extract<15:8>(v11362)
  t746 = extract<63:56>(v13071)
  t747 = extract<55:48>(v13071)
  t748 = extract<47:40>(v13071)
  t749 = extract<39:32>(v13071)
  t750 = extract<31:24>(v13071)
  t751 = extract<23:16>(v13071)
  t752 = extract<15:8>(v13071)
  t753 = extract<63:56>(v13280)
  t754 = extract<55:48>(v13280)
  t755 = extract<47:40>(v13280)
  t756 = extract<39:32>(v13280)
  t757 = extract<31:24>(v13280)
  t758 = extract<23:16>(v13280)
  t759 = extract<15:8>(v13280)
  t760 = extract<63:56>(v13447)
  t761 = extract<55:48>(v13447)
  t762 = extract<47:40>(v13447)
  t763 = extract<39:32>(v13447)
  t764 = extract<31:24>(v13447)
  t765 = extract<23:16>(v13447)
  t766 = extract<15:8>(v13447)
  t767 = extract<63:56>(v13196)
  t768 = extract<55:48>(v13196)
  t769 = extract<47:40>(v13196)
  t770 = extract<39:32>(v13196)
  t771 = extract<31:24>(v13196)
  t772 = extract<23:16>(v13196)
  t773 = extract<15:8>(v13196)
  t774 = extract<63:56>(v13575)
  t775 = extract<55:48>(v13575)
  t776 = extract<47:40>(v13575)
  t777 = extract<39:32>(v13575)
  t778 = extract<31:24>(v13575)
  t779 = extract<23:16>(v13575)
  t780 = extract<15:8>(v13575)
  t781 = extract<63:56>(v13674)
  t782 = extract<55:48>(v13674)
  t783 = extract<47:40>(v13674)
  t784 = extract<39:32>(v13674)
  t785 = extract<31:24>(v13674)
  t786 = extract<23:16>(v13674)
  t787 = extract<15:8>(v13674)
  t788 = extract<63:56>(v13838)
  t789 = extract<55:48>(v13838)
  t790 = extract<47:40>(v13838)
  t791 = extract<39:32>(v13838)
  t792 = extract<31:24>(v13838)
  t793 = extract<23:16>(v13838)
  t794 = extract<15:8>(v13838)
  t795 = extract<63:56>(v13842)
  t796 = extract<55:48>(v13842)
  t797 = extract<47:40>(v13842)
  t798 = extract<39:32>(v13842)
  t799 = extract<31:24>(v13842)
  t800 = extract<23:16>(v13842)
  t801 = extract<15:8>(v13842)
  t802 = extract<63:56>(v13862)
  t803 = extract<55:48>(v13862)
  t804 = extract<47:40>(v13862)
  t805 = extract<39:32>(v13862)
  t806 = extract<31:24>(v13862)
  t807 = extract<23:16>(v13862)
  t808 = extract<15:8>(v13862)
  t809 = extract<63:56>(v13858)
  t810 = extract<55:48>(v13858)
  t811 = extract<47:40>(v13858)
  t812 = extract<39:32>(v13858)
  t813 = extract<31:24>(v13858)
  t814 = extract<23:16>(v13858)
  t815 = extract<15:8>(v13858)
  t816 = extract<63:56>(v13816)
  t817 = extract<55:48>(v13816)
  t818 = extract<47:40>(v13816)
  t819 = extract<39:32>(v13816)
  t820 = extract<31:24>(v13816)
  t821 = extract<23:16>(v13816)
  t822 = extract<15:8>(v13816)
  t823 = extract<63:56>(v13872)
  t824 = extract<55:48>(v13872)
  t825 = extract<47:40>(v13872)
  t826 = extract<39:32>(v13872)
  t827 = extract<31:24>(v13872)
  t828 = extract<23:16>(v13872)
  t829 = extract<15:8>(v13872)
  t830 = extract<63:56>(v13850)
  t831 = extract<55:48>(v13850)
  t832 = extract<47:40>(v13850)
  t833 = extract<39:32>(v13850)
  t834 = extract<31:24>(v13850)
  t835 = extract<23:16>(v13850)
  t836 = extract<15:8>(v13850)
  t837 = extract<63:56>(v13998)
  t838 = extract<55:48>(v13998)
  t839 = extract<47:40>(v13998)
  t840 = extract<39:32>(v13998)
  t841 = extract<31:24>(v13998)
  t842 = extract<23:16>(v13998)
  t843 = extract<15:8>(v13998)
  t844 = extract<63:56>(v14000)
  t845 = extract<55:48>(v14000)
  t846 = extract<47:40>(v14000)
  t847 = extract<39:32>(v14000)
  t848 = extract<31:24>(v14000)
  t849 = extract<23:16>(v14000)
  t850 = extract<15:8>(v14000)
  t851 = extract<31:0>(v14140)
  t852 = -(v14122)
  t853 = extract<63:56>(v14122)
  t854 = extract<55:48>(v14122)
  t855 = extract<47:40>(v14122)
  t856 = extract<39:32>(v14122)
  t857 = extract<31:24>(v14122)
  t858 = extract<23:16>(v14122)
  t859 = extract<15:8>(v14122)
  t860 = -(v14187)
  t861 = extract<63:56>(v13844)
  t862 = extract<55:48>(v13844)
  t863 = extract<47:40>(v13844)
  t864 = extract<39:32>(v13844)
  t865 = extract<31:24>(v13844)
  t866 = extract<23:16>(v13844)
  t867 = extract<15:8>(v13844)
  t868 = extract<7:0>(v14268)
  t869 = (0x2 * extract<7:0>(v14268))
  t870 = (0x3 * extract<7:0>(v14268))
  t871 = (0x4 * extract<7:0>(v14268))
  t872 = (0x5 * extract<7:0>(v14268))
  t873 = (0x6 * extract<7:0>(v14268))
  t874 = (0x7 * extract<7:0>(v14268))
  t875 = (0x8 * extract<7:0>(v14268))
  t876 = (0x9 * extract<7:0>(v14268))
  t877 = (0xa * extract<7:0>(v14268))
  t878 = (0xb * extract<7:0>(v14268))
  t879 = (0xc * extract<7:0>(v14268))
  t880 = (0xd * extract<7:0>(v14268))
  t881 = (0xe * extract<7:0>(v14268))
  t882 = (0xf * extract<7:0>(v14268))
  t883 = (0x10 * extract<7:0>(v14268))
  t884 = (0x11 * extract<7:0>(v14268))
  t885 = (0x12 * extract<7:0>(v14268))
  t886 = (0x13 * extract<7:0>(v14268))
  t887 = (0x14 * extract<7:0>(v14268))
  t888 = (0x15 * extract<7:0>(v14268))
  t889 = (0x16 * extract<7:0>(v14268))
  t890 = (0x17 * extract<7:0>(v14268))
  t891 = (0x18 * extract<7:0>(v14268))
  t892 = (0x19 * extract<7:0>(v14268))
  t893 = (0x1a * extract<7:0>(v14268))
  t894 = (0x1b * extract<7:0>(v14268))
  t895 = (0x1c * extract<7:0>(v14268))
  t896 = (0x1d * extract<7:0>(v14268))
  t897 = (0x1e * extract<7:0>(v14268))
  t898 = (0x1f * extract<7:0>(v14268))
  t899 = (0x20 * extract<7:0>(v14268))
  t900 = (0x21 * extract<7:0>(v14268))
  t901 = (0x22 * extract<7:0>(v14268))
  t902 = (0x23 * extract<7:0>(v14268))
  t903 = (0x24 * extract<7:0>(v14268))
  t904 = (0x25 * extract<7:0>(v14268))
  t905 = (0x26 * extract<7:0>(v14268))
  t906 = (0x27 * extract<7:0>(v14268))
  t907 = (0x28 * extract<7:0>(v14268))
  t908 = (0x29 * extract<7:0>(v14268))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181521d5c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c24141: mov rbp, rsp
    rbp = v2770;

    // 0x180c2414b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c24153: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180c2417a: mov rdi, rdx
    rdi = v2833;

    // 0x180c24181: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c241a7: imul rax, rdi
    rax = v2880;

    // 0x180c241be: mov r9, rsi
    r9 = v2909;

    // 0x180c241c5: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x180c241db: mov rdx, rsi
    rdx = v2928;

    // 0x180c241f1: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180c241fd: mov r8, rdi
    r8 = v2924;

    // 0x180c24207: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c24217: add rcx, rsi
    rcx = v3009;

    // 0x180c2421a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180c24222: xor rax, qword ptr [r12 + 0xf8]
    rax = t1;

    // 0x180c24231: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c2423d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c2424c: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180c2425b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180c2426a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c24279: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c24288: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180c24297: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180c242bb: mov rdx, r11
    rdx = v3168;

    // 0x180c242be: xor rdx, rax
    rdx = v3170;

    // 0x180c242c5: mov rcx, rdx
    rcx = v3181;

    // 0x180c242cc: mov rsi, rdx
    rsi = v3181;

    // 0x180c242dd: mov rdi, rsi
    rdi = v3217;

    // 0x180c242ea: mov rdx, r11
    rdx = v3168;

    // 0x180c242ed: xor rdx, rax
    rdx = v3223;

    // 0x180c242f4: mov rcx, rdx
    rcx = v3234;

    // 0x180c242fb: mov rsi, rdx
    rsi = v3234;

    // 0x180c2430f: mov r9, rdi
    r9 = v3221;

    // 0x180c24329: mov rdx, r11
    rdx = v3168;

    // 0x180c2432c: xor rdx, rax
    rdx = v3292;

    // 0x180c24333: mov rcx, rdx
    rcx = v3303;

    // 0x180c2433a: mov rsi, rdx
    rsi = v3303;

    // 0x180c2434e: mov r14, r9
    r14 = v3281;

    // 0x180c2436c: mov rsi, r10
    rsi = v2805;

    // 0x180c2438f: or rcx, rdi
    rcx = v3285;

    // 0x180c2439f: mov rdi, r11
    rdi = v3168;

    // 0x180c243a2: xor rdi, rdx
    rdi = v3430;

    // 0x180c243a9: mov rcx, rdi
    rcx = v3441;

    // 0x180c243b0: mov r8, rdi
    r8 = v3441;

    // 0x180c2440b: imul rsi, rcx
    rsi = v3551;

    // 0x180c24413: mov r12, r11
    r12 = v3168;

    // 0x180c24416: mov r8, r11
    r8 = v3168;

    // 0x180c2441d: mov rax, r11
    rax = v3168;

    // 0x180c24444: sub rax, r11
    rax = v3641;

    // 0x180c24471: mov rdx, r12
    rdx = v3586;

    // 0x180c24474: xor rdx, rbx
    rdx = v3712;

    // 0x180c2447b: mov rcx, rdx
    rcx = v3723;

    // 0x180c24482: mov rax, rdx
    rax = v3723;

    // 0x180c24489: shr rax, cl
    rax = v3738;

    // 0x180c244a0: mov r13, r12
    r13 = v3586;

    // 0x180c244a3: xor r13, rbx
    r13 = v3770;

    // 0x180c244aa: mov rcx, r13
    rcx = v3781;

    // 0x180c244b1: mov rsi, r13
    rsi = v3781;

    // 0x180c244dc: mov rdx, r12
    rdx = v3586;

    // 0x180c244df: xor rdx, r13
    rdx = v3837;

    // 0x180c244e6: mov rcx, rdx
    rcx = v3848;

    // 0x180c244ed: mov rax, rdx
    rax = v3848;

    // 0x180c2450b: mov rdx, r12
    rdx = v3586;

    // 0x180c2450e: xor rdx, rdi
    rdx = v3895;

    // 0x180c24515: mov rcx, rdx
    rcx = v3906;

    // 0x180c2451c: mov r13, rdx
    r13 = v3906;

    // 0x180c2455a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x180c2456d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3571;

    // 0x180c24574: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3522;

    // 0x180c24591: imul r14, rax
    r14 = v3563;

    // 0x180c245a4: sub r10, rsi
    r10 = v4098;

    // 0x180c245a7: mov rax, qword ptr [rbp - 0x58]
    rax = v2924;

    // 0x180c245ae: add r9, rsi
    r9 = v4120;

    // 0x180c245b6: add r9, r10
    r9 = v4128;

    // 0x180c245d1: lea rcx, [r12 + rax]
    rcx = v4152;

    // 0x180c245fc: mov rcx, rdx
    rcx = v4150;

    // 0x180c24603: mov r10, rdx
    r10 = v4209;

    // 0x180c24606: mov rdx, rcx
    rdx = v4207;

    // 0x180c2460c: mov rsi, rcx
    rsi = v4207;

    // 0x180c24615: mov rdi, r12
    rdi = v3586;

    // 0x180c24618: sub rdi, rcx
    rdi = v4244;

    // 0x180c2461b: mov r9, rcx
    r9 = v4207;

    // 0x180c24625: mov rcx, rdi
    rcx = v4246;

    // 0x180c24642: add rdi, rsi
    rdi = v4316;

    // 0x180c2465a: mov rsi, r9
    rsi = v4254;

    // 0x180c2465d: sub rsi, r12
    rsi = v4365;

    // 0x180c24667: mov r9, r12
    r9 = v3586;

    // 0x180c24694: or r8, rcx
    r8 = v4269;

    // 0x180c246b1: mov rbx, r8
    rbx = v4471;

    // 0x180c246b4: xor rbx, r10
    rbx = v4507;

    // 0x180c246bb: mov rcx, rbx
    rcx = v4518;

    // 0x180c246c2: mov rdi, rbx
    rdi = v4518;

    // 0x180c246e5: mov r14, r8
    r14 = v4471;

    // 0x180c246e8: xor r14, rbx
    r14 = v4574;

    // 0x180c246ef: mov rcx, r14
    rcx = v4585;

    // 0x180c246f6: mov r10, r14
    r10 = v4585;

    // 0x180c24714: mov r12, r8
    r12 = v4471;

    // 0x180c24717: xor r12, r14
    r12 = v4632;

    // 0x180c2471e: mov rcx, r12
    rcx = v4643;

    // 0x180c24725: mov rbx, r12
    rbx = v4643;

    // 0x180c24750: xor r8, r10
    r8 = v4699;

    // 0x180c24757: mov rcx, r8
    rcx = v4708;

    // 0x180c2475e: mov r14, r8
    r14 = v4708;

    // 0x180c247af: or rcx, qword ptr [rbp - 0x30]
    rcx = v4819;

    // 0x180c247b3: imul rcx, r11
    rcx = v4199;

    // 0x180c247b7: mov r8, qword ptr [rbp - 0x60]
    r8 = v2848;

    // 0x180c247bb: mov rsi, r8
    rsi = v4843;

    // 0x180c247c8: and rsi, rdi
    rsi = t2;

    // 0x180c247cb: lea rdx, [r8 + 8]
    rdx = t3;

    // 0x180c247cf: and rdx, rdi
    rdx = t4;

    // 0x180c247d2: mov rdi, r8
    rdi = v4843;

    // 0x180c247d5: shr rdi, 0x23
    rdi = t5;

    // 0x180c247dc: adc edi, 0
    rdi = t6;

    // 0x180c247e2: shl rdi, 0x23
    rdi = t7;

    // 0x180c247e6: sub rdx, rcx
    rdx = t8;

    // 0x180c247e9: add rdx, rdi
    rdx = t9;

    // 0x180c247ec: mov r11, qword ptr [rbp - 8]
    r11 = v2833;

    // 0x180c247f0: imul rdx, r11
    rdx = v4914;

    // 0x180c247f4: lea eax, [r8 + 8]
    rax = t10;

    // 0x180c247f8: and eax, 0x1fffffff
    rax = t11;

    // 0x180c247fd: mov rdi, r8
    rdi = v4843;

    // 0x180c24800: mov r10, r8
    r10 = v4843;

    // 0x180c24803: shr rdi, 0x1d
    rdi = t12;

    // 0x180c2480c: setb sil
    rsi = t13;

    // 0x180c24810: add edi, esi
    rdi = t14;

    // 0x180c24812: mov r8, rdi
    r8 = v4968;

    // 0x180c24815: shl r8, 0x1d
    r8 = t15;

    // 0x180c24819: or rax, r8
    rax = t16;

    // 0x180c2481c: mov r8, r10
    r8 = v4941;

    // 0x180c2481f: shr r8, 0x3a
    r8 = t17;

    // 0x180c24829: sete bl
    rbx = t18;

    // 0x180c2482c: and sil, bl
    rsi = t19;

    // 0x180c2482f: add sil, r8b
    rsi = t20;

    // 0x180c2483c: and rdi, rax
    rdi = t21;

    // 0x180c2483f: movzx eax, sil
    rax = t22;

    // 0x180c24843: shl rax, 0x3a
    rax = t23;

    // 0x180c24847: sub rdi, rcx
    rdi = t24;

    // 0x180c2484a: add rdi, rax
    rdi = t25;

    // 0x180c2484d: sub rdi, rdx
    rdi = t26;

    // 0x180c24850: add rdx, rcx
    rdx = t27;

    // 0x180c24853: mov r12, qword ptr [rbp - 0x10]
    r12 = v2909;

    // 0x180c24863: mov rax, qword ptr [rbp - 0x58]
    rax = v2924;

    // 0x180c2487b: mov r15, qword ptr [rbp - 0x38]
    r15 = v2805;

    // 0x180c248a2: imul rdx, r11
    rdx = v5129;

    // 0x180c248d7: mov rsi, r9
    rsi = v4386;

    // 0x180c248da: xor rsi, rdx
    rsi = v5204;

    // 0x180c248e1: mov rcx, rsi
    rcx = v5215;

    // 0x180c248e8: mov rdi, rsi
    rdi = v5215;

    // 0x180c24917: mov r9, qword ptr [rbp - 0x70]
    r9 = v3153;

    // 0x180c2491b: mov rsi, r9
    rsi = v5278;

    // 0x180c2491e: xor rsi, rax
    rsi = v5276;

    // 0x180c24925: mov rcx, rsi
    rcx = v5289;

    // 0x180c2492c: mov rdx, rsi
    rdx = v5289;

    // 0x180c2493a: mov r11, rdi
    r11 = v5318;

    // 0x180c24955: mov rdi, r9
    rdi = v5278;

    // 0x180c24958: xor rdi, rsi
    rdi = v5349;

    // 0x180c2495f: mov rcx, rdi
    rcx = v5360;

    // 0x180c24966: mov rax, rdi
    rax = v5360;

    // 0x180c24991: mov rdi, r9
    rdi = v5278;

    // 0x180c24994: xor rdi, rdx
    rdi = v5416;

    // 0x180c2499b: mov rcx, rdi
    rcx = v5427;

    // 0x180c249a2: mov r8, rdi
    r8 = v5427;

    // 0x180c249a9: shr r8, cl
    r8 = v5442;

    // 0x180c249ce: mov r14, qword ptr [rbp - 0x18]
    r14 = v5083;

    // 0x180c249d2: sub r13, r14
    r13 = v5246;

    // 0x180c249d9: add r13, r14
    r13 = v5498;

    // 0x180c249e9: imul rsi, qword ptr [rbp - 0x30]
    rsi = v5522;

    // 0x180c249fb: mov rdx, qword ptr [rbp - 8]
    rdx = v2833;

    // 0x180c24a09: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4065;

    // 0x180c24a10: mov r8, rdx
    r8 = v5544;

    // 0x180c24a1e: or rdx, r15
    rdx = v5575;

    // 0x180c24a25: imul r11, rdx
    r11 = v5536;

    // 0x180c24a39: mov rdi, r9
    rdi = v5278;

    // 0x180c24a3c: xor rdi, rdx
    rdi = v5619;

    // 0x180c24a43: mov rcx, rdi
    rcx = v5630;

    // 0x180c24a4a: mov r10, rdi
    r10 = v5630;

    // 0x180c24a7b: mov r8, rdx
    r8 = v5700;

    // 0x180c24a8c: xor r9, rdx
    r9 = v5720;

    // 0x180c24a93: mov rcx, r9
    rcx = v5729;

    // 0x180c24a9a: mov rbx, r9
    rbx = v5729;

    // 0x180c24ad0: mov r12, r14
    r12 = v5498;

    // 0x180c24ad3: xor r12, rbx
    r12 = v5800;

    // 0x180c24ada: mov rcx, r12
    rcx = v5811;

    // 0x180c24ae1: mov rdx, r12
    rdx = v5811;

    // 0x180c24af8: sub r8, r10
    r8 = v5842;

    // 0x180c24b0c: mov rax, r14
    rax = v5498;

    // 0x180c24b0f: xor rax, r12
    rax = v5869;

    // 0x180c24b16: mov rcx, rax
    rcx = v5880;

    // 0x180c24b1d: mov rbx, rax
    rbx = v5880;

    // 0x180c24b3b: mov rax, r14
    rax = v5498;

    // 0x180c24b3e: xor rax, rdi
    rax = v5927;

    // 0x180c24b45: mov rcx, rax
    rcx = v5938;

    // 0x180c24b4c: mov r12, rax
    r12 = v5938;

    // 0x180c24b7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2909;

    // 0x180c24b9f: mov rdi, r14
    rdi = v5498;

    // 0x180c24ba2: xor rdi, rax
    rdi = v6040;

    // 0x180c24ba9: mov rcx, rdi
    rcx = v6051;

    // 0x180c24bb0: mov r12, rdi
    r12 = v6051;

    // 0x180c24be5: mov rdi, r14
    rdi = v5498;

    // 0x180c24be8: xor rdi, rax
    rdi = v6124;

    // 0x180c24bef: mov rcx, rdi
    rcx = v6135;

    // 0x180c24bf6: mov r12, rdi
    r12 = v6135;

    // 0x180c24c13: sub r12, r10
    r12 = v6191;

    // 0x180c24c16: sub r12, r8
    r12 = v6199;

    // 0x180c24c2d: add rsi, r10
    rsi = v6233;

    // 0x180c24c30: add rsi, r8
    rsi = v6241;

    // 0x180c24c44: mov r12, r9
    r12 = v6166;

    // 0x180c24c4e: add rcx, rax
    rcx = v6259;

    // 0x180c24c5d: mov rdx, rcx
    rdx = v6303;

    // 0x180c24c60: or rdx, rax
    rdx = v6305;

    // 0x180c24c66: lea rsi, [rcx + rax]
    rsi = v6305;

    // 0x180c24c73: add rdx, rcx
    rdx = v6316;

    // 0x180c24c94: or rdx, rdi
    rdx = v6375;

    // 0x180c24c9a: mov rsi, rcx
    rsi = v6398;

    // 0x180c24c9d: or rsi, rax
    rsi = v6305;

    // 0x180c24ca0: add rax, rcx
    rax = v6305;

    // 0x180c24caf: add rsi, rcx
    rsi = v6417;

    // 0x180c24cc6: or rsi, rdi
    rsi = v6474;

    // 0x180c24cd3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4207;

    // 0x180c24cda: mov r10, rbx
    r10 = v6497;

    // 0x180c24cdd: xor r10, r8
    r10 = v6495;

    // 0x180c24ce4: mov rcx, r10
    rcx = v6508;

    // 0x180c24ceb: mov rdi, r10
    rdi = v6508;

    // 0x180c24cff: mov r11, rbx
    r11 = v6497;

    // 0x180c24d02: xor r11, r9
    r11 = v6537;

    // 0x180c24d09: mov rcx, r11
    rcx = v6548;

    // 0x180c24d10: mov rax, r11
    rax = v6548;

    // 0x180c24d42: mov r9, rbx
    r9 = v6497;

    // 0x180c24d45: xor r9, rdi
    r9 = v6615;

    // 0x180c24d4c: mov rcx, r9
    rcx = v6626;

    // 0x180c24d53: mov r10, r9
    r10 = v6626;

    // 0x180c24d74: sub rsi, rdx
    rsi = v6488;

    // 0x180c24d8a: mov r9, rbx
    r9 = v6497;

    // 0x180c24d8d: xor r9, r8
    r9 = v6706;

    // 0x180c24d94: mov rcx, r9
    rcx = v6717;

    // 0x180c24d9b: mov r10, r9
    r10 = v6717;

    // 0x180c24da5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5158;

    // 0x180c24dac: mov r11, qword ptr [rbp - 0x90]
    r11 = v5483;

    // 0x180c24dd5: or rax, qword ptr [rbp - 0xb0]
    rax = v4819;

    // 0x180c24de4: mov r8, qword ptr [rbp - 0x50]
    r8 = v2975;

    // 0x180c24de8: sub r8, rdi
    r8 = v6818;

    // 0x180c24deb: mov rcx, r8
    rcx = v6820;

    // 0x180c24dee: mov r10, r8
    r10 = v6820;

    // 0x180c24df1: mov r9, qword ptr [rbp - 0x30]
    r9 = v3502;

    // 0x180c24df5: imul rcx, r9
    rcx = v6828;

    // 0x180c24df9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3088;

    // 0x180c24e00: sub r11, rdi
    r11 = v6838;

    // 0x180c24e03: sub r11, rcx
    r11 = t28;

    // 0x180c24e06: mov r13, qword ptr [rbp - 0x28]
    r13 = v5588;

    // 0x180c24e0a: imul r11, r13
    r11 = v6848;

    // 0x180c24e0e: sub r10, rcx
    r10 = t29;

    // 0x180c24e11: sub r10, r11
    r10 = t30;

    // 0x180c24e14: mov r8, qword ptr [rbp - 0x60]
    r8 = v2848;

    // 0x180c24e18: sub r8, rdi
    r8 = v6878;

    // 0x180c24e1b: sub r8, rcx
    r8 = t31;

    // 0x180c24e1e: add rcx, rdx
    rcx = v6834;

    // 0x180c24e21: add rcx, rsi
    rcx = v6896;

    // 0x180c24e24: mov r15, qword ptr [rbp - 0x20]
    r15 = v5700;

    // 0x180c24e2c: sub r8, r10
    r8 = v6888;

    // 0x180c24e2f: sub r8, r11
    r8 = t32;

    // 0x180c24e32: add rcx, r11
    rcx = t33;

    // 0x180c24e35: add rcx, r10
    rcx = v6934;

    // 0x180c24e38: or r12, qword ptr [rbp - 8]
    r12 = v6014;

    // 0x180c24e40: add rcx, r8
    rcx = v6942;

    // 0x180c24e43: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2673;

    // 0x180c24e4a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6284;

    // 0x180c24e55: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3044;

    // 0x180c24e5c: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3062;

    // 0x180c24e63: sub rdi, rdx
    rdi = t34;

    // 0x180c24e66: mov rcx, r9
    rcx = v6832;

    // 0x180c24e69: mov r11, r9
    r11 = v6832;

    // 0x180c24e6c: imul rcx, rdi
    rcx = v6999;

    // 0x180c24e70: add rdx, rcx
    rdx = t35;

    // 0x180c24e73: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3101;

    // 0x180c24e7a: sub rsi, rdx
    rsi = t36;

    // 0x180c24e7d: imul rsi, r13
    rsi = v7025;

    // 0x180c24e81: add rcx, rsi
    rcx = t37;

    // 0x180c24e84: sub rdi, rcx
    rdi = t38;

    // 0x180c24e8b: mov r9, qword ptr [rbp - 0x18]
    r9 = v5083;

    // 0x180c24e8f: mov rcx, r9
    rcx = v7057;

    // 0x180c24e92: sub rcx, rdx
    rcx = t39;

    // 0x180c24e95: sub rcx, rdi
    rcx = v7061;

    // 0x180c24e98: sub rcx, rsi
    rcx = t40;

    // 0x180c24e9b: add rsi, rdx
    rsi = t41;

    // 0x180c24e9e: add rsi, rdi
    rsi = v7085;

    // 0x180c24ea9: add rsi, rcx
    rsi = v7093;

    // 0x180c24eb0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4367;

    // 0x180c24ecc: mov rdx, rcx
    rdx = v7147;

    // 0x180c24ecf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4445;

    // 0x180c24ee0: or rcx, rdx
    rcx = v7162;

    // 0x180c24ee3: mov r10, qword ptr [rbp - 0x40]
    r10 = v4478;

    // 0x180c24eeb: add r10, qword ptr [rbp - 0x48]
    r10 = v4399;

    // 0x180c24ef2: imul r10, rax
    r10 = v7205;

    // 0x180c24ef9: mov r8, qword ptr [rbp - 0x110]
    r8 = v3075;

    // 0x180c24f00: sub r8, r10
    r8 = v7225;

    // 0x180c24f03: mov rdx, r8
    rdx = v7227;

    // 0x180c24f06: imul rdx, r11
    rdx = v7235;

    // 0x180c24f0a: mov r11, rbx
    r11 = v6497;

    // 0x180c24f0d: sub r11, r10
    r11 = v7241;

    // 0x180c24f10: sub r11, rdx
    r11 = t42;

    // 0x180c24f13: imul r11, qword ptr [rbp - 0x98]
    r11 = v7251;

    // 0x180c24f1b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2924;

    // 0x180c24f1f: sub rcx, r10
    rcx = v7263;

    // 0x180c24f22: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3522;

    // 0x180c24f29: mov rdi, rcx
    rdi = v7265;

    // 0x180c24f2c: sub rsi, rdx
    rsi = t43;

    // 0x180c24f2f: sub rsi, r11
    rsi = t44;

    // 0x180c24f3c: add rcx, rsi
    rcx = t45;

    // 0x180c24f3f: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v7303;

    // 0x180c24f51: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2805;

    // 0x180c24f5b: sub rsi, rdx
    rsi = t46;

    // 0x180c24f5e: lea rdi, [rdx + r11]
    rdi = t47;

    // 0x180c24f62: sub rsi, r11
    rsi = t48;

    // 0x180c24f65: mov rdx, r8
    rdx = v7227;

    // 0x180c24f68: sub rdx, rdi
    rdx = t49;

    // 0x180c24f6b: sub rdx, rcx
    rdx = t50;

    // 0x180c24f72: sub rsi, rcx
    rsi = t51;

    // 0x180c24f75: sub rsi, rdx
    rsi = v7374;

    // 0x180c24f78: mov r8, rdx
    r8 = v7370;

    // 0x180c24f85: add rdx, rsi
    rdx = t52;

    // 0x180c24f88: add r10, rdi
    r10 = v7342;

    // 0x180c24f8b: add r10, rcx
    r10 = t53;

    // 0x180c24f8e: add r10, r8
    r10 = v7410;

    // 0x180c24f95: mov rcx, rbx
    rcx = v7317;

    // 0x180c24fa8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3153;

    // 0x180c24fac: mov rdi, r13
    rdi = v7449;

    // 0x180c24fb3: add rdi, r9
    rdi = v7057;

    // 0x180c24fb6: mov r8, r9
    r8 = v7057;

    // 0x180c24fbc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3586;

    // 0x180c24fc3: add r10, rdx
    r10 = v7418;

    // 0x180c24fcd: sub rbx, r8
    rbx = v7476;

    // 0x180c24fd8: mov r12, qword ptr [rbp - 0x118]
    r12 = v3114;

    // 0x180c24fdf: sub r12, rdx
    r12 = v7516;

    // 0x180c24fec: mov r9, qword ptr [rbp - 0x30]
    r9 = v3502;

    // 0x180c24ff0: imul rax, r9
    rax = v7526;

    // 0x180c24ffe: imul rcx, r9
    rcx = v7534;

    // 0x180c25002: imul r9, r12
    r9 = v7518;

    // 0x180c25006: mov r11, qword ptr [rbp - 0x60]
    r11 = v2848;

    // 0x180c2500a: sub r11, rdx
    r11 = v7544;

    // 0x180c2500d: sub r11, r9
    r11 = t54;

    // 0x180c25010: mov r15, qword ptr [rbp - 0x28]
    r15 = v5588;

    // 0x180c25014: imul r11, r15
    r11 = v7554;

    // 0x180c25018: sub r12, r9
    r12 = t55;

    // 0x180c2501b: sub r12, r11
    r12 = t56;

    // 0x180c2501e: mov r10, qword ptr [rbp - 0x120]
    r10 = v3127;

    // 0x180c25025: sub r10, rdx
    r10 = v7584;

    // 0x180c25028: sub r10, r9
    r10 = t57;

    // 0x180c2502b: add r9, r8
    r9 = v7540;

    // 0x180c2502e: add r9, rbx
    r9 = v7602;

    // 0x180c25031: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5700;

    // 0x180c25039: sub r10, r12
    r10 = v7594;

    // 0x180c2503c: sub r10, r11
    r10 = t58;

    // 0x180c2503f: add r9, r11
    r9 = t59;

    // 0x180c25042: add r9, r12
    r9 = v7640;

    // 0x180c25045: mov r11, qword ptr [rbp - 0x50]
    r11 = v6950;

    // 0x180c2504d: add r9, r10
    r9 = v7648;

    // 0x180c25057: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3140;

    // 0x180c2505e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5246;

    // 0x180c25065: sub r8, rdx
    r8 = t60;

    // 0x180c2506c: add r8, rdx
    r8 = v7681;

    // 0x180c2508f: add rdx, rdi
    rdx = v7733;

    // 0x180c25092: sub rsi, rdi
    rsi = v7729;

    // 0x180c25095: or r11, rbx
    r11 = v7618;

    // 0x180c2509c: add rsi, rdx
    rsi = v7737;

    // 0x180c250d6: imul rdx, r15
    rdx = v7822;

    // 0x180c250ee: sub rcx, rsi
    rcx = v7834;

    // 0x180c25103: sub rcx, rdi
    rcx = v7856;

    // 0x180c2511e: add rdx, rsi
    rdx = v7900;

    // 0x180c25121: add rdx, rdi
    rdx = v7908;

    // 0x180c25124: add rdx, r8
    rdx = v7916;

    // 0x180c25138: mov r12, r14
    r12 = v6969;

    // 0x180c25142: pop rbp
    rbp = v2057;

    // 0x1803dd6df: mov rsp, r12
    rsp = v7950;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6961;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7116;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7483;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7662;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7697;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7764;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18005cdf6: mov r15, r9
    r15 = v8006;

    // 0x18005cdf9: mov rbx, r8
    rbx = v7984;

    // 0x18005ce01: mov r9, rcx
    r9 = v7992;

    // 0x18005ce0e: mov rdi, rcx
    rdi = v7992;

    // 0x18005ce11: imul rdi, rdx
    rdi = t61;

    // 0x18005ce15: mov r8, rdi
    r8 = v8181;

    // 0x18005ce18: shr r8, 0x20
    r8 = t62;

    // 0x18005ce1c: mov rcx, rdi
    rcx = v8181;

    // 0x18005ce1f: shr rcx, 0x3c
    rcx = t63;

    // 0x18005ce23: shr r8, cl
    r8 = t64;

    // 0x18005d036: pop rbx
    rbx = v8012;

    // 0x18005d037: pop rbp
    rbp = v8034;

    // 0x18005d038: pop rdi
    rdi = v7978;

    // 0x18005d039: pop rsi
    rsi = v8020;

    // 0x18005d03a: pop r12
    r12 = v8014;

    // 0x18005d03c: pop r13
    r13 = v8024;

    // 0x18005d03e: pop r14
    r14 = v8004;

    // 0x18005d040: pop r15
    r15 = v8000;

    // 0x180390143: pop rax
    rax = v8032;

    // 0x18039025e: pop rbx
    rbx = v8227;

    // 0x18039025f: pop rax
    rax = v8316;

    // 0x1803901b4: pop rax
    rax = v8443;

    // 0x18156eb48: mov rax, qword ptr [r12]
    rax = v8870;

    // 0x181672887: mov rbp, rsp
    rbp = v8963;

    // 0x181672891: mov r10, qword ptr [r12 + 0xc0]
    r10 = v8591;

    // 0x181672899: mov r9, qword ptr [r12 + 0x170]
    r9 = v8604;

    // 0x1816728a1: mov r14, qword ptr [r12 + 0x198]
    r14 = v8924;

    // 0x1816728b6: mov rdx, rax
    rdx = v8993;

    // 0x1816728cc: mov rbx, rdi
    rbx = v9019;

    // 0x1816728e9: mov r8, rdi
    r8 = v9051;

    // 0x1816728f6: mov rax, rsi
    rax = v9057;

    // 0x181672909: imul rdi, r8
    rdi = v9077;

    // 0x18167290d: mov r15, r8
    r15 = v9053;

    // 0x181672921: mov r8, r9
    r8 = v8987;

    // 0x181672924: xor r8, rax
    r8 = v9110;

    // 0x18167292b: mov rcx, r8
    rcx = v9121;

    // 0x181672932: mov r11, r8
    r11 = v9121;

    // 0x181672954: mov rdi, r9
    rdi = v8987;

    // 0x181672957: xor rdi, rax
    rdi = v9180;

    // 0x18167295e: mov rcx, rdi
    rcx = v9191;

    // 0x181672965: mov r8, rdi
    r8 = v9191;

    // 0x181672990: mov r8, r9
    r8 = v8987;

    // 0x181672993: mov r13, r9
    r13 = v8987;

    // 0x18167299a: xor r8, rax
    r8 = v9247;

    // 0x1816729a1: mov rcx, r8
    rcx = v9271;

    // 0x1816729a8: mov r9, r8
    r9 = v9271;

    // 0x1816729df: mov r8, r13
    r8 = v9251;

    // 0x1816729e2: xor r8, rdi
    r8 = v9354;

    // 0x1816729e9: mov rcx, r8
    rcx = v9365;

    // 0x1816729f0: mov r9, r8
    r9 = v9365;

    // 0x181672a1b: mov rdi, rcx
    rdi = v9426;

    // 0x181672a2c: mov rdx, r14
    rdx = v8989;

    // 0x181672a59: mov rcx, rdi
    rcx = v9433;

    // 0x181672a60: add rcx, qword ptr [r12 + 0x50]
    rcx = v8427;

    // 0x181672a6c: imul rax, r15
    rax = v9476;

    // 0x181672a83: mov r13, rdi
    r13 = v9532;

    // 0x181672a86: mov r15, qword ptr [r12 + 8]
    r15 = v8233;

    // 0x181672a95: mov r8, r15
    r8 = v9536;

    // 0x181672a98: and r8, rcx
    r8 = t65;

    // 0x181672a9b: lea rdi, [r15 + 8]
    rdi = t66;

    // 0x181672a9f: and rcx, rdi
    rcx = t67;

    // 0x181672aa2: mov r9, r15
    r9 = v9536;

    // 0x181672aa5: shr r9, 0x28
    r9 = t68;

    // 0x181672aac: adc r9d, 0
    r9 = t69;

    // 0x181672ab0: shl r9, 0x28
    r9 = t70;

    // 0x181672ac1: add rcx, r8
    rcx = t71;

    // 0x181672ac4: add rcx, r9
    rcx = t72;

    // 0x181672ac7: sub rcx, r10
    rcx = t73;

    // 0x181672aca: sub rcx, rax
    rcx = t74;

    // 0x181672acd: imul rcx, r13
    rcx = v9625;

    // 0x181672af9: sub r8, rcx
    r8 = t75;

    // 0x181672afc: add r11, rcx
    r11 = t76;

    // 0x181672aff: imul r8, r14
    r8 = v9710;

    // 0x181672b03: add r11, r8
    r11 = t77;

    // 0x181672b27: mov rcx, rbx
    rcx = v9021;

    // 0x181672b2a: or rcx, r13
    rcx = v9534;

    // 0x181672b2d: imul r14, rcx
    r14 = v9768;

    // 0x181672b3e: mov r13, r10
    r13 = v8985;

    // 0x181672b55: mov esi, r15d
    rsi = t78;

    // 0x181672b58: and esi, r8d
    rsi = t79;

    // 0x181672b5b: lea eax, [r15 + 8]
    rax = t80;

    // 0x181672b5f: mov ecx, eax
    rcx = t80;

    // 0x181672b61: and ecx, r8d
    rcx = t81;

    // 0x181672b64: mov r9, r15
    r9 = v9536;

    // 0x181672b67: shr r9, 0x15
    r9 = t82;

    // 0x181672b6b: mov ebx, r9d
    rbx = t83;

    // 0x181672b6e: and ebx, r8d
    rbx = t84;

    // 0x181672b73: adc r9d, 0
    r9 = t85;

    // 0x181672b77: mov esi, r9d
    rsi = t85;

    // 0x181672b7a: shl r9, 0x15
    r9 = t86;

    // 0x181672b7e: or rcx, r9
    rcx = t87;

    // 0x181672b81: and esi, r8d
    rsi = t88;

    // 0x181672b84: mov r9, r15
    r9 = v9536;

    // 0x181672b87: shr r9, 0x2a
    r9 = t89;

    // 0x181672b8b: mov r10d, r9d
    r10 = t90;

    // 0x181672b8e: and r10d, r8d
    r10 = t91;

    // 0x181672b93: adc r9d, 0
    r9 = t92;

    // 0x181672b97: mov esi, r9d
    rsi = t92;

    // 0x181672b9a: shl r9, 0x2a
    r9 = t93;

    // 0x181672ba8: and rcx, rbx
    rcx = t94;

    // 0x181672bab: or rcx, r9
    rcx = t95;

    // 0x181672bae: and esi, r8d
    rsi = t96;

    // 0x181672bb1: mov r9, r15
    r9 = v9536;

    // 0x181672bb4: shr r9, 0x3f
    r9 = t97;

    // 0x181672bbb: seta bl
    rbx = t98;

    // 0x181672bbe: xor bl, r9b
    rbx = t99;

    // 0x181672bc1: movzx esi, bl
    rsi = t100;

    // 0x181672bc4: shl rsi, 0x3f
    rsi = t101;

    // 0x181672bc8: btr rcx, 0x3f
    rcx = t102;

    // 0x181672bcd: or rcx, rsi
    rcx = t103;

    // 0x181672bda: mov r10, r15
    r10 = v9536;

    // 0x181672bdd: mov r9, r15
    r9 = v9536;

    // 0x181672be0: and r9, rsi
    r9 = t104;

    // 0x181672be3: and rdi, rsi
    rdi = t105;

    // 0x181672be6: shr r15, 0x25
    r15 = t106;

    // 0x181672bed: adc r15d, 0
    r15 = t107;

    // 0x181672bf1: shl r15, 0x25
    r15 = t108;

    // 0x181672bf5: or r15, rdi
    r15 = t109;

    // 0x181672bf8: sub r15, rcx
    r15 = t110;

    // 0x181672bfb: mov r8, qword ptr [rbp - 0x10]
    r8 = v9053;

    // 0x181672bff: imul r15, r8
    r15 = v10093;

    // 0x181672c03: add r15, rcx
    r15 = t111;

    // 0x181672c20: mov rsi, r13
    rsi = v9799;

    // 0x181672c23: sub rsi, r15
    rsi = t112;

    // 0x181672c26: add rcx, rsi
    rcx = t113;

    // 0x181672c29: mov r13, qword ptr [rbp - 0x18]
    r13 = v9534;

    // 0x181672c2d: imul rcx, r13
    rcx = v10144;

    // 0x181672c36: mov edi, r10d
    rdi = t114;

    // 0x181672c39: and edi, esi
    rdi = t115;

    // 0x181672c3b: and eax, esi
    rax = t116;

    // 0x181672c3d: mov r9, r10
    r9 = v10037;

    // 0x181672c44: shr r9, 0x1e
    r9 = t117;

    // 0x181672c48: mov ebx, r9d
    rbx = t118;

    // 0x181672c4b: and ebx, esi
    rbx = t119;

    // 0x181672c4f: adc r9d, 0
    r9 = t120;

    // 0x181672c53: and esi, r9d
    rsi = t121;

    // 0x181672c56: shl r9, 0x1e
    r9 = t122;

    // 0x181672c5a: or rax, r9
    rax = t123;

    // 0x181672c5d: mov rdi, r10
    rdi = v10037;

    // 0x181672c60: shr rdi, 0x3c
    rdi = t124;

    // 0x181672c66: mov rsi, qword ptr [r12]
    rsi = v8903;

    // 0x181672c71: mov rsi, qword ptr [r12 + 0x38]
    rsi = v8203;

    // 0x181672c7a: mov rsi, qword ptr [r12 + 0x78]
    rsi = v8196;

    // 0x181672c86: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8177;

    // 0x181672c95: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v8248;

    // 0x181672ca4: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v8175;

    // 0x181672cb3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8440;

    // 0x181672cc2: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v8239;

    // 0x181672cd1: mov rdx, qword ptr [r12 + 0x138]
    rdx = v8242;

    // 0x181672ce7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9150;

    // 0x181672ceb: mov rsi, qword ptr [rsi + rdx]
    rsi = v3062;

    // 0x181672cf9: mov r9, qword ptr [rdx + r11]
    r9 = v3062;

    // 0x181672cfd: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9812;

    // 0x181672d08: adc dil, 0
    rdi = t125;

    // 0x181672d16: and r11, rax
    r11 = t126;

    // 0x181672d19: movzx eax, dil
    rax = t127;

    // 0x181672d1d: shl rax, 0x3c
    rax = t128;

    // 0x181672d21: sub r11, r15
    r11 = t129;

    // 0x181672d24: add r11, rax
    r11 = t130;

    // 0x181672d27: lea rax, [r15 + rcx]
    rax = t131;

    // 0x181672d2f: sub r11, rcx
    r11 = t132;

    // 0x181672d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v9448;

    // 0x181672d60: imul rdi, r8
    rdi = v10497;

    // 0x181672d84: imul rcx, r13
    rcx = v10536;

    // 0x181672daf: mov rax, qword ptr [rbp - 8]
    rax = v9665;

    // 0x181672db3: imul rdx, rax
    rdx = v10575;

    // 0x181672dbe: imul r11, rax
    r11 = v10459;

    // 0x181672dc2: mov rax, r9
    rax = v10391;

    // 0x181672dc5: mov r8d, eax
    r8 = t133;

    // 0x181672dc8: mov r14, rsi
    r14 = v10387;

    // 0x181672dcb: sub r8d, r14d
    r8 = t134;

    // 0x181672dce: mov ecx, r14d
    rcx = t135;

    // 0x181672dd1: neg ecx
    rcx = t136;

    // 0x181672dd8: and ecx, edx
    rcx = t137;

    // 0x181672dda: and r8d, edx
    r8 = t138;

    // 0x181672de2: mov rdx, r9
    rdx = v10391;

    // 0x181672de9: shr rdx, 0x15
    rdx = t139;

    // 0x181672ded: mov rax, rsi
    rax = v10387;

    // 0x181672df4: shr rax, 0x15
    rax = t140;

    // 0x181672dfe: seta r13b
    r13 = t141;

    // 0x181672e07: setne r15b
    r15 = t142;

    // 0x181672e0b: add edx, r13d
    rdx = t143;

    // 0x181672e0e: mov ecx, edx
    rcx = t143;

    // 0x181672e10: sub ecx, eax
    rcx = t144;

    // 0x181672e12: sub ecx, r15d
    rcx = t145;

    // 0x181672e15: mov esi, ecx
    rsi = t145;

    // 0x181672e17: shl rcx, 0x15
    rcx = t146;

    // 0x181672e1b: or r8, rcx
    r8 = t147;

    // 0x181672e1e: and esi, ebx
    rsi = t148;

    // 0x181672e20: mov rcx, r9
    rcx = v10391;

    // 0x181672e23: shr rcx, 0x2a
    rcx = t149;

    // 0x181672e27: shr r14, 0x2a
    r14 = t150;

    // 0x181672e2b: add eax, r15d
    rax = t151;

    // 0x181672e2e: neg eax
    rax = t152;

    // 0x181672e30: and eax, ebx
    rax = t153;

    // 0x181672e37: seta r9b
    r9 = t154;

    // 0x181672e43: sete dil
    rdi = t155;

    // 0x181672e4b: mov r12d, edi
    r12 = t156;

    // 0x181672e4e: and r12d, r13d
    r12 = t157;

    // 0x181672e51: or r12d, r9d
    r12 = t158;

    // 0x181672e5b: setne r10b
    r10 = t159;

    // 0x181672e5f: sete bl
    rbx = t160;

    // 0x181672e62: add r12d, ecx
    r12 = t161;

    // 0x181672e6f: and r8, rax
    r8 = t162;

    // 0x181672e72: mov eax, ebx
    rax = t163;

    // 0x181672e74: and eax, r15d
    rax = t164;

    // 0x181672e77: or eax, r10d
    rax = t165;

    // 0x181672e7a: mov ecx, r12d
    rcx = t161;

    // 0x181672e7d: sub ecx, r14d
    rcx = t166;

    // 0x181672e80: sub ecx, eax
    rcx = t167;

    // 0x181672e82: mov edx, ecx
    rdx = t167;

    // 0x181672e84: shl rcx, 0x2a
    rcx = t168;

    // 0x181672e88: or r8, rcx
    r8 = t169;

    // 0x181672e8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10391;

    // 0x181672e8f: shr rcx, 0x3f
    rcx = t170;

    // 0x181672e93: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10387;

    // 0x181672e97: shr rsi, 0x3f
    rsi = t171;

    // 0x181672e9d: add eax, r14d
    rax = t172;

    // 0x181672ea5: and edx, ecx
    rdx = t173;

    // 0x181672ea7: neg eax
    rax = t174;

    // 0x181672ea9: and eax, ecx
    rax = t175;

    // 0x181672ead: seta cl
    rcx = t176;

    // 0x181672eb0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10446;

    // 0x181672eb8: and dil, r13b
    rdi = t177;

    // 0x181672ebb: or r9b, dil
    r9 = t178;

    // 0x181672ec5: sete dl
    rdx = t179;

    // 0x181672ec8: and dl, r9b
    rdx = t180;

    // 0x181672ecb: and bl, r15b
    rbx = t181;

    // 0x181672ece: or r10b, bl
    r10 = t182;

    // 0x181672ed1: or dl, cl
    rdx = t183;

    // 0x181672ed5: setne al
    rax = t184;

    // 0x181672ed8: sete cl
    rcx = t185;

    // 0x181672edb: and cl, r10b
    rcx = t186;

    // 0x181672ede: or cl, al
    rcx = t187;

    // 0x181672ee0: xor cl, sil
    rcx = t187;

    // 0x181672ee3: xor cl, dl
    rcx = t188;

    // 0x181672ee5: movzx eax, cl
    rax = t189;

    // 0x181672ee8: shl rax, 0x3f
    rax = t190;

    // 0x181672eec: btr r8, 0x3f
    r8 = t191;

    // 0x181672ef1: or r8, rax
    r8 = t192;

    // 0x181672ef4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10370;

    // 0x181672ef8: sub rcx, r8
    rcx = t193;

    // 0x181672efb: mov r15, qword ptr [rbp - 0x10]
    r15 = v9053;

    // 0x181672eff: imul rcx, r15
    rcx = v11193;

    // 0x181672f03: mov rax, r11
    rax = v11078;

    // 0x181672f06: sub rax, r8
    rax = t194;

    // 0x181672f11: sub rax, rcx
    rax = t195;

    // 0x181672f14: mov rdx, rcx
    rdx = v11203;

    // 0x181672f21: mov r13, qword ptr [rbp - 0x58]
    r13 = v9448;

    // 0x181672f28: sub rcx, r8
    rcx = t196;

    // 0x181672f2b: sub rcx, rdx
    rcx = t197;

    // 0x181672f2e: add rdx, r8
    rdx = t198;

    // 0x181672f31: mov r12, qword ptr [rbp - 0x18]
    r12 = v9534;

    // 0x181672f35: imul rax, r12
    rax = v11239;

    // 0x181672f39: add rdx, rax
    rdx = t199;

    // 0x181672f3c: sub rcx, rax
    rcx = t200;

    // 0x181672f49: add r8, rcx
    r8 = t201;

    // 0x181672f56: mov r14, qword ptr [rbp - 0x60]
    r14 = v8987;

    // 0x181672f5a: mov rsi, r14
    rsi = v11318;

    // 0x181672f5d: xor rsi, rax
    rsi = v11316;

    // 0x181672f64: mov rcx, rsi
    rcx = v11329;

    // 0x181672f6b: mov rdi, rsi
    rdi = v11329;

    // 0x181672f75: imul r8, qword ptr [rbp - 8]
    r8 = v11308;

    // 0x181672f7a: add r8, rdx
    r8 = t202;

    // 0x181672f9f: mov rdx, r14
    rdx = v11318;

    // 0x181672fa2: xor rdx, rdi
    rdx = v11398;

    // 0x181672fa9: mov rcx, rdx
    rcx = v11409;

    // 0x181672fb0: mov rsi, rdx
    rsi = v11409;

    // 0x181672fc7: mov r10, r14
    r10 = v11318;

    // 0x181672fca: xor r10, r9
    r10 = v11445;

    // 0x181672fd1: mov rcx, r10
    rcx = v11456;

    // 0x181672fd8: mov rdx, r10
    rdx = v11456;

    // 0x181672ffa: mov r9, r14
    r9 = v11318;

    // 0x181672ffd: xor r9, rdi
    r9 = v11507;

    // 0x181673004: mov rcx, r9
    rcx = v11518;

    // 0x18167300b: mov r10, r9
    r10 = v11518;

    // 0x18167304e: sub rsi, rax
    rsi = v11596;

    // 0x181673059: imul rsi, r9
    rsi = v11598;

    // 0x18167306d: mov r9, r14
    r9 = v11318;

    // 0x181673070: xor r9, rdi
    r9 = v11632;

    // 0x181673077: mov rcx, r9
    rcx = v11643;

    // 0x18167307e: mov r10, r9
    r10 = v11643;

    // 0x1816730a8: mov r15, rdi
    r15 = v11714;

    // 0x1816730b5: mov r9, r14
    r9 = v11318;

    // 0x1816730b8: xor r9, rdi
    r9 = v11718;

    // 0x1816730bf: mov rcx, r9
    rcx = v11729;

    // 0x1816730c6: mov r10, r9
    r10 = v11729;

    // 0x1816730e4: add rsi, rax
    rsi = v11619;

    // 0x1816730fb: add rdi, rsi
    rdi = v11796;

    // 0x181673108: mov rsi, r11
    rsi = v11078;

    // 0x18167310b: xor rsi, rdx
    rsi = v11834;

    // 0x181673112: mov rcx, rsi
    rcx = v11845;

    // 0x181673119: mov rax, rsi
    rax = v11845;

    // 0x181673130: mov r10, r11
    r10 = v11078;

    // 0x181673133: xor r10, r9
    r10 = v11881;

    // 0x18167313a: mov rcx, r10
    rcx = v11892;

    // 0x181673141: mov rsi, r10
    rsi = v11892;

    // 0x181673163: mov r9, r11
    r9 = v11078;

    // 0x181673166: xor r9, rdx
    r9 = v11943;

    // 0x18167316d: mov rcx, r9
    rcx = v11954;

    // 0x181673174: mov r10, r9
    r10 = v11954;

    // 0x1816731a2: mov r10, r12
    r10 = v11284;

    // 0x1816731c2: imul r15, rsi
    r15 = v12032;

    // 0x1816731d6: mov rbx, r11
    rbx = v11078;

    // 0x1816731e0: mov r9, r11
    r9 = v11078;

    // 0x1816731e3: xor r9, rsi
    r9 = v12066;

    // 0x1816731ea: mov rcx, r9
    rcx = v12090;

    // 0x1816731f1: mov r11, r9
    r11 = v12090;

    // 0x181673205: mov r12, qword ptr [rbp - 0x38]
    r12 = v10605;

    // 0x181673241: mov rsi, rbx
    rsi = v12068;

    // 0x181673244: xor rsi, rdx
    rsi = v12182;

    // 0x18167324b: mov rcx, rsi
    rcx = v12193;

    // 0x181673252: mov r8, rsi
    r8 = v12193;

    // 0x18167326a: mov rax, r8
    rax = v12233;

    // 0x18167328a: mov rsi, r14
    rsi = v11318;

    // 0x18167328d: xor rsi, rax
    rsi = v12279;

    // 0x181673294: mov rcx, rsi
    rcx = v12290;

    // 0x18167329b: mov r9, rsi
    r9 = v12290;

    // 0x1816732b2: mov rbx, r14
    rbx = v11318;

    // 0x1816732b5: xor rbx, r11
    rbx = v12326;

    // 0x1816732bc: mov rcx, rbx
    rcx = v12337;

    // 0x1816732c3: mov rsi, rbx
    rsi = v12337;

    // 0x1816732e5: mov r11, r14
    r11 = v11318;

    // 0x1816732e8: xor r11, rax
    r11 = v12388;

    // 0x1816732ef: mov rcx, r11
    rcx = v12399;

    // 0x1816732f6: mov rbx, r11
    rbx = v12399;

    // 0x181673328: mov r8, r13
    r8 = v11251;

    // 0x18167332e: mov r10, qword ptr [rbp - 8]
    r10 = v9665;

    // 0x181673335: lea rsi, [r15 + rdx]
    rsi = v12053;

    // 0x181673350: imul rax, rbx
    rax = v12493;

    // 0x181673367: mov r10, r14
    r10 = v11318;

    // 0x18167336a: mov r13, r14
    r13 = v11318;

    // 0x18167336d: xor r13, r11
    r13 = v12534;

    // 0x181673374: mov rcx, r13
    rcx = v12547;

    // 0x18167337b: mov r14, r13
    r14 = v12547;

    // 0x1816733b3: mov rbx, r10
    rbx = v12536;

    // 0x1816733b6: xor rbx, r11
    rbx = v12622;

    // 0x1816733bd: mov rcx, rbx
    rcx = v12633;

    // 0x1816733c4: mov r14, rbx
    r14 = v12633;

    // 0x1816733de: sub r14, rdx
    r14 = v12688;

    // 0x18167340c: add rbx, rcx
    rbx = v12740;

    // 0x181673416: mov r11, qword ptr [rbp - 0x68]
    r11 = v10037;

    // 0x18167341a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10279;

    // 0x18167341e: sub rdi, r11
    rdi = t203;

    // 0x181673421: mov r14, qword ptr [rbp - 0x10]
    r14 = v11760;

    // 0x181673425: mov rax, r14
    rax = v12783;

    // 0x181673439: sub rcx, r11
    rcx = t204;

    // 0x18167343c: sub rcx, rax
    rcx = v12800;

    // 0x181673449: add rdx, rcx
    rdx = t205;

    // 0x18167344c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v12040;

    // 0x181673453: imul rdx, r9
    rdx = v12818;

    // 0x181673457: add rdx, rax
    rdx = v12828;

    // 0x18167345a: mov rcx, rdi
    rcx = v12775;

    // 0x18167345d: sub rcx, rdx
    rcx = t206;

    // 0x181673464: add rcx, rdx
    rcx = v12832;

    // 0x181673480: add r8, rdi
    r8 = v12868;

    // 0x181673483: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11606;

    // 0x181673487: imul r8, rsi
    r8 = v12870;

    // 0x1816734a3: sub rdi, rax
    rdi = v12884;

    // 0x1816734b3: imul rax, r9
    rax = v12927;

    // 0x1816734cb: mov r10, r12
    r10 = v12175;

    // 0x1816734d6: sub rdi, rax
    rdi = v12950;

    // 0x1816734e6: mov rax, qword ptr [rbp - 0x38]
    rax = v12501;

    // 0x1816734ea: imul r15, rax
    r15 = v12995;

    // 0x181673509: or r13, rax
    r13 = v13003;

    // 0x18167350c: mov rax, rcx
    rax = v12854;

    // 0x18167350f: neg rax
    rax = t207;

    // 0x181673512: imul rax, r13
    rax = v13051;

    // 0x181673516: add rax, rcx
    rax = t208;

    // 0x181673519: add rax, r11
    rax = t209;

    // 0x18167351c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8866;

    // 0x181673531: mov rax, qword ptr [rbp - 0x58]
    rax = v9448;

    // 0x181673540: or rdi, qword ptr [rbp - 0xe8]
    rdi = v9019;

    // 0x181673547: or rdi, r9
    rdi = v12826;

    // 0x18167354a: mov r12, r14
    r12 = v12783;

    // 0x18167354d: or rdi, r14
    rdi = v13132;

    // 0x181673550: mov rax, qword ptr [rbp - 0xb8]
    rax = v10318;

    // 0x181673557: mov r14, qword ptr [rbp - 0x78]
    r14 = v10391;

    // 0x18167355b: sub rax, r14
    rax = t210;

    // 0x181673561: or rdi, r10
    rdi = v13160;

    // 0x181673564: imul rdi, rax
    rdi = v13152;

    // 0x181673568: mov rax, qword ptr [rbp - 0xc0]
    rax = v10292;

    // 0x18167356f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11078;

    // 0x181673576: sub rax, rcx
    rax = v13178;

    // 0x181673579: mov rbx, r12
    rbx = v13139;

    // 0x181673580: add rdi, r14
    rdi = t211;

    // 0x181673583: sub r14, rcx
    r14 = v13150;

    // 0x181673586: sub r14, rbx
    r14 = v13204;

    // 0x181673589: imul r14, r9
    r14 = v13212;

    // 0x18167358d: add r14, rbx
    r14 = v13220;

    // 0x181673590: add rcx, r14
    rcx = v13224;

    // 0x181673593: sub rax, r14
    rax = t212;

    // 0x18167359a: add rcx, rax
    rcx = v13232;

    // 0x18167359d: add rax, r14
    rax = v13224;

    // 0x1816735a0: neg rax
    rax = t213;

    // 0x1816735a3: imul rax, r13
    rax = v13268;

    // 0x1816735a7: add rax, rcx
    rax = t214;

    // 0x1816735ae: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9812;

    // 0x1816735b5: mov rax, qword ptr [rbp - 0x28]
    rax = v10387;

    // 0x1816735b9: sub rcx, rax
    rcx = t215;

    // 0x1816735bc: imul rcx, rsi
    rcx = v13303;

    // 0x1816735c0: add rcx, rax
    rcx = t216;

    // 0x1816735c3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10305;

    // 0x1816735ca: sub rdx, rcx
    rdx = t217;

    // 0x1816735cd: mov rbx, r12
    rbx = v13139;

    // 0x1816735d4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10037;

    // 0x1816735d8: sub rsi, rcx
    rsi = t218;

    // 0x1816735db: sub rsi, rbx
    rsi = v13341;

    // 0x1816735de: imul rsi, r9
    rsi = v13349;

    // 0x1816735e2: lea r14, [rbx + rsi]
    r14 = v13357;

    // 0x1816735e6: sub rdx, r14
    rdx = t219;

    // 0x1816735e9: add r14, rcx
    r14 = t220;

    // 0x1816735ec: mov rax, qword ptr [rbp - 0x80]
    rax = v8985;

    // 0x1816735f0: sub rax, rcx
    rax = t221;

    // 0x1816735f3: add rax, r11
    rax = t222;

    // 0x1816735f6: sub rax, rbx
    rax = v13389;

    // 0x1816735f9: sub rax, rsi
    rax = t223;

    // 0x181673600: add r14, rdx
    r14 = v13371;

    // 0x181673603: sub rax, rdx
    rax = v13405;

    // 0x181673610: add r11, rax
    r11 = t224;

    // 0x181673613: imul r11, r13
    r11 = v13435;

    // 0x181673617: add r11, r14
    r11 = t225;

    // 0x18167361a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8866;

    // 0x18167362c: mov rax, qword ptr [rbp - 0xd8]
    rax = v10331;

    // 0x181673633: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10344;

    // 0x18167363a: sub rax, rcx
    rax = t226;

    // 0x18167363d: mov rdi, r12
    rdi = v13139;

    // 0x181673644: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v10357;

    // 0x18167364b: sub rsi, rcx
    rsi = t227;

    // 0x18167364e: sub rsi, rdi
    rsi = v13499;

    // 0x181673651: imul rsi, r9
    rsi = v13507;

    // 0x181673655: add rsi, rdi
    rsi = v13515;

    // 0x181673658: add rcx, rsi
    rcx = t228;

    // 0x18167365b: sub rax, rsi
    rax = t229;

    // 0x181673662: add rcx, rax
    rcx = v13527;

    // 0x181673665: add rax, rsi
    rax = v13519;

    // 0x181673668: neg rax
    rax = t230;

    // 0x18167366b: imul rax, r13
    rax = v13563;

    // 0x18167366f: add rax, rcx
    rax = t231;

    // 0x181673679: or r12, qword ptr [rbp - 0x20]
    r12 = v11606;

    // 0x18167367d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8987;

    // 0x181673681: mov rax, qword ptr [rbp - 0x48]
    rax = v11184;

    // 0x181673685: sub rdi, rax
    rdi = t232;

    // 0x181673688: imul r12, rdi
    r12 = v13605;

    // 0x18167368c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11209;

    // 0x181673690: sub rcx, r12
    rcx = t233;

    // 0x181673693: imul rcx, r9
    rcx = v13619;

    // 0x181673697: or r13, r10
    r13 = v13042;

    // 0x18167369a: add rax, r12
    rax = t234;

    // 0x18167369d: sub rdi, r12
    rdi = t235;

    // 0x1816736a0: add rax, rcx
    rax = t236;

    // 0x1816736a3: sub rdi, rcx
    rdi = t237;

    // 0x1816736a6: imul rdi, r13
    rdi = v13662;

    // 0x1816736aa: add rdi, rax
    rdi = t238;

    // 0x1816736d7: add r8, qword ptr [rbp - 8]
    r8 = v13722;

    // 0x1816736df: add r8, qword ptr [rbp - 0x40]
    r8 = v13738;

    // 0x1816736e6: add r8, qword ptr [rbp - 0xa0]
    r8 = v13754;

    // 0x181673701: mov r12, rdx
    r12 = v13455;

    // 0x18167370b: pop rbp
    rbp = v8230;

    // 0x1803b5dcb: mov rsp, r12
    rsp = v13788;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8233;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13071;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13280;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13447;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7996;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13196;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8245;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13575;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8440;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8239;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8236;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8242;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13674;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8230;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8038;

    // 0x180019c50: mov r15, r8
    r15 = v13822;

    // 0x180019c53: mov rbp, rdx
    rbp = v13832;

    // 0x180019c56: mov rsi, rcx
    rsi = v13830;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v11362;

    // 0x180019c6b: mov rdi, r9
    rdi = v13844;

    // 0x180019c6e: imul rdi, rdx
    rdi = t239;

    // 0x180019c72: mov r8, rdi
    r8 = v14010;

    // 0x180019c75: shr r8, 0x20
    r8 = t240;

    // 0x180019c79: mov rcx, rdi
    rcx = v14010;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t241;

    // 0x180019c80: shr r8, cl
    r8 = t242;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v14049;

    // 0x180019c97: sub rcx, r12
    rcx = v14051;

    // 0x180019ca3: xor rdi, r8
    rdi = t243;

    // 0x180019ca6: imul rdi, rdx
    rdi = t244;

    // 0x180019caa: xor rdi, r9
    rdi = t245;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v14047;

    // 0x180019cb8: sub rcx, r13
    rcx = v14101;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v14004;

    // 0x180019cc4: sub rax, r13
    rax = v14049;

    // 0x180019cd1: imul rcx, rdi
    rcx = t246;

    // 0x180019cdf: xor r15, rcx
    r15 = t247;

    // 0x180019ce7: mov rbp, rax
    rbp = v14124;

    // 0x180019cea: mov ecx, r15d
    rcx = t248;

    // 0x180019cfa: imul rcx, rdi
    rcx = t249;

    // 0x180019d08: xor rdx, rcx
    rdx = t250;

    // 0x180019d0b: mov rcx, rdx
    rcx = v14178;

    // 0x180019d0e: xor rcx, rbp
    rcx = v14185;

    // 0x180019d11: add rbp, rax
    rbp = v14124;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = t251;

    // 0x180019d23: cmova rbp, rdx
    rbp = t252;

    // 0x180019d31: imul rax, rdi
    rax = t253;

    // 0x180019d44: xor rcx, r9
    rcx = t254;

    // 0x180019d47: xor rcx, rax
    rcx = t255;

    // 0x180019d54: imul rax, rdi
    rax = t256;

    // 0x180019d5f: sub r8, rax
    r8 = t257;

    // 0x180019d62: mov rdx, rbp
    rdx = v14231;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t265;
    *(uint8_t*)0x7fff001fee7e = t266;
    *(uint8_t*)0x7fff001fee7d = t267;
    *(uint8_t*)0x7fff001fee7c = t268;
    *(uint8_t*)0x7fff001fee7b = t269;
    *(uint8_t*)0x7fff001fee7a = t270;
    *(uint8_t*)0x7fff001fee79 = t271;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t286;
    *(uint8_t*)0x7fff001feec6 = t287;
    *(uint8_t*)0x7fff001feec5 = t288;
    *(uint8_t*)0x7fff001feec4 = t289;
    *(uint8_t*)0x7fff001feec3 = t290;
    *(uint8_t*)0x7fff001feec2 = t291;
    *(uint8_t*)0x7fff001feec1 = t292;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t293;
    *(uint8_t*)0x7fff001feee6 = t294;
    *(uint8_t*)0x7fff001feee5 = t295;
    *(uint8_t*)0x7fff001feee4 = t296;
    *(uint8_t*)0x7fff001feee3 = t297;
    *(uint8_t*)0x7fff001feee2 = t298;
    *(uint8_t*)0x7fff001feee1 = t299;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t300;
    *(uint8_t*)0x7fff001feefe = t301;
    *(uint8_t*)0x7fff001feefd = t302;
    *(uint8_t*)0x7fff001feefc = t303;
    *(uint8_t*)0x7fff001feefb = t304;
    *(uint8_t*)0x7fff001feefa = t305;
    *(uint8_t*)0x7fff001feef9 = t306;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t307;
    *(uint8_t*)0x7fff001fef0e = t308;
    *(uint8_t*)0x7fff001fef0d = t309;
    *(uint8_t*)0x7fff001fef0c = t310;
    *(uint8_t*)0x7fff001fef0b = t311;
    *(uint8_t*)0x7fff001fef0a = t312;
    *(uint8_t*)0x7fff001fef09 = t313;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t328;
    *(uint8_t*)0x7fff001fef7e = t329;
    *(uint8_t*)0x7fff001fef7d = t330;
    *(uint8_t*)0x7fff001fef7c = t331;
    *(uint8_t*)0x7fff001fef7b = t332;
    *(uint8_t*)0x7fff001fef7a = t333;
    *(uint8_t*)0x7fff001fef79 = t334;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t335;
    *(uint8_t*)0x7fff001fefbe = t336;
    *(uint8_t*)0x7fff001fefbd = t337;
    *(uint8_t*)0x7fff001fefbc = t338;
    *(uint8_t*)0x7fff001fefbb = t339;
    *(uint8_t*)0x7fff001fefba = t340;
    *(uint8_t*)0x7fff001fefb9 = t341;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803be226: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181521d6d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181521d7e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c24140: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c2414f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180c24174: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1a48ffebc897d22e;

    // 0x180c2417d: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2833;

    // 0x180c24186: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t342;
    *(uint8_t*)0x7fff001fedd6 = t343;
    *(uint8_t*)0x7fff001fedd5 = t344;
    *(uint8_t*)0x7fff001fedd4 = t345;
    *(uint8_t*)0x7fff001fedd3 = t346;
    *(uint8_t*)0x7fff001fedd2 = t347;
    *(uint8_t*)0x7fff001fedd1 = t348;
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x180c241b7: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfb6a32874546f55e;

    // 0x180c241c1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x180c241d7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x180c241f6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t349;
    *(uint8_t*)0x7fff001fede6 = t350;
    *(uint8_t*)0x7fff001fede5 = t351;
    *(uint8_t*)0x7fff001fede4 = t352;
    *(uint8_t*)0x7fff001fede3 = t353;
    *(uint8_t*)0x7fff001fede2 = t354;
    *(uint8_t*)0x7fff001fede1 = t355;
    *(uint64_t*)0x7fff001fede0 = v2975;

    // 0x180c24200: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v2924;

    // 0x180c2420c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v3017;

    // 0x180c2422a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t356;
    *(uint8_t*)0x7fff001fed36 = t357;
    *(uint8_t*)0x7fff001fed35 = t358;
    *(uint8_t*)0x7fff001fed34 = t359;
    *(uint8_t*)0x7fff001fed33 = t360;
    *(uint8_t*)0x7fff001fed32 = t361;
    *(uint8_t*)0x7fff001fed31 = t362;
    *(uint64_t*)0x7fff001fed30 = v3044;

    // 0x180c24236: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t363;
    *(uint8_t*)0x7fff001fed3e = t364;
    *(uint8_t*)0x7fff001fed3d = t365;
    *(uint8_t*)0x7fff001fed3c = t366;
    *(uint8_t*)0x7fff001fed3b = t367;
    *(uint8_t*)0x7fff001fed3a = t368;
    *(uint8_t*)0x7fff001fed39 = t369;
    *(uint64_t*)0x7fff001fed38 = v3062;

    // 0x180c24245: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t370;
    *(uint8_t*)0x7fff001fed26 = t371;
    *(uint8_t*)0x7fff001fed25 = t372;
    *(uint8_t*)0x7fff001fed24 = t373;
    *(uint8_t*)0x7fff001fed23 = t374;
    *(uint8_t*)0x7fff001fed22 = t375;
    *(uint8_t*)0x7fff001fed21 = t376;
    *(uint64_t*)0x7fff001fed20 = v3075;

    // 0x180c24254: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t377;
    *(uint8_t*)0x7fff001fed46 = t378;
    *(uint8_t*)0x7fff001fed45 = t379;
    *(uint8_t*)0x7fff001fed44 = t380;
    *(uint8_t*)0x7fff001fed43 = t381;
    *(uint8_t*)0x7fff001fed42 = t382;
    *(uint8_t*)0x7fff001fed41 = t383;
    *(uint64_t*)0x7fff001fed40 = v3088;

    // 0x180c24263: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t384;
    *(uint8_t*)0x7fff001fed2e = t385;
    *(uint8_t*)0x7fff001fed2d = t386;
    *(uint8_t*)0x7fff001fed2c = t387;
    *(uint8_t*)0x7fff001fed2b = t388;
    *(uint8_t*)0x7fff001fed2a = t389;
    *(uint8_t*)0x7fff001fed29 = t390;
    *(uint64_t*)0x7fff001fed28 = v3101;

    // 0x180c24272: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t391;
    *(uint8_t*)0x7fff001fed1e = t392;
    *(uint8_t*)0x7fff001fed1d = t393;
    *(uint8_t*)0x7fff001fed1c = t394;
    *(uint8_t*)0x7fff001fed1b = t395;
    *(uint8_t*)0x7fff001fed1a = t396;
    *(uint8_t*)0x7fff001fed19 = t397;
    *(uint64_t*)0x7fff001fed18 = v3114;

    // 0x180c24281: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t398;
    *(uint8_t*)0x7fff001fed16 = t399;
    *(uint8_t*)0x7fff001fed15 = t400;
    *(uint8_t*)0x7fff001fed14 = t401;
    *(uint8_t*)0x7fff001fed13 = t402;
    *(uint8_t*)0x7fff001fed12 = t403;
    *(uint8_t*)0x7fff001fed11 = t404;
    *(uint64_t*)0x7fff001fed10 = v3127;

    // 0x180c24290: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t405;
    *(uint8_t*)0x7fff001fed0e = t406;
    *(uint8_t*)0x7fff001fed0d = t407;
    *(uint8_t*)0x7fff001fed0c = t408;
    *(uint8_t*)0x7fff001fed0b = t409;
    *(uint8_t*)0x7fff001fed0a = t410;
    *(uint8_t*)0x7fff001fed09 = t411;
    *(uint64_t*)0x7fff001fed08 = v3140;

    // 0x180c2429f: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3153;

    // 0x180c24351: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3281;

    // 0x180c2436f: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x180c243ce: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c243db: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3502;

    // 0x180c243ec: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3522;

    // 0x180c243f0: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180c2440f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3571;

    // 0x180c24430: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c2443b: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180c2444a: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2458d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4065;

    // 0x180c245e2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c2461e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4207;

    // 0x180c2462b: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4269;

    // 0x180c24632: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c24648: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24660: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4367;

    // 0x180c2466a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v3586;

    // 0x180c24671: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4399;

    // 0x180c24677: cmp rdx, rsi
    *(bytes<0>*)<sym> = v4220;

    // 0x180c2467e: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4432;

    // 0x180c24689: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4445;

    // 0x180c2469b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4478;

    // 0x180c247a8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4819;

    // 0x180c247d9: cmp rdx, rsi
    *(bytes<0>*)<sym> = t412;

    // 0x180c247dc: adc edi, 0
    *(bytes<0>*)<sym> = t413;

    // 0x180c247f4: lea eax, [r8 + 8]
    *(bytes<0>*)<sym> = t414;

    // 0x180c247f8: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t415;

    // 0x180c24809: cmp eax, 8
    *(bytes<0>*)<sym> = t416;

    // 0x180c24810: add edi, esi
    *(bytes<0>*)<sym> = t417;

    // 0x180c24823: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t418;

    // 0x180c2483f: movzx eax, sil
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x180c2485f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5083;

    // 0x180c248a9: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5158;

    // 0x180c248ff: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v5246;

    // 0x180c2493d: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5318;

    // 0x180c249c7: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5483;

    // 0x180c24a02: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v5546;

    // 0x180c24a17: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v5575;

    // 0x180c24a21: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5588;

    // 0x180c24a6b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3455129be86b5470;

    // 0x180c24a7e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5700;

    // 0x180c24b87: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6014;

    // 0x180c24bd4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec7f9ab4b80caece;

    // 0x180c24c47: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v6166;

    // 0x180c24c51: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6284;

    // 0x180c24c6c: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24c7d: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6324;

    // 0x180c24ca8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180c24cb9: cmp rax, rsi
    *(bytes<0>*)<sym> = v6409;

    // 0x180c24db3: mov qword ptr [r11 + rcx], r13
    *(uint64_t*)0x7fff001ff020 = v5512;

    // 0x180c24dcd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xae40c5b5593b88ee;

    // 0x180c24e4e: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fee40 = v6971;

    // 0x180c24e51: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t421;
    *(uint8_t*)0x7fff001fee7e = t422;
    *(uint8_t*)0x7fff001fee7d = t423;
    *(uint8_t*)0x7fff001fee7c = t424;
    *(uint8_t*)0x7fff001fee7b = t425;
    *(uint8_t*)0x7fff001fee7a = t426;
    *(uint8_t*)0x7fff001fee79 = t427;
    *(uint64_t*)0x7fff001fee78 = v6961;

    // 0x180c24ea5: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v6950;

    // 0x180c24eac: mov qword ptr [r14 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t428;
    *(uint8_t*)0x7fff001feebe = t429;
    *(uint8_t*)0x7fff001feebd = t430;
    *(uint8_t*)0x7fff001feebc = t431;
    *(uint8_t*)0x7fff001feebb = t432;
    *(uint8_t*)0x7fff001feeba = t433;
    *(uint8_t*)0x7fff001feeb9 = t434;
    *(uint64_t*)0x7fff001feeb8 = v7116;

    // 0x180c24ec8: cmp rcx, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c24fc6: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t435;
    *(uint8_t*)0x7fff001feec6 = t436;
    *(uint8_t*)0x7fff001feec5 = t437;
    *(uint8_t*)0x7fff001feec4 = t438;
    *(uint8_t*)0x7fff001feec3 = t439;
    *(uint8_t*)0x7fff001feec2 = t440;
    *(uint8_t*)0x7fff001feec1 = t441;
    *(uint64_t*)0x7fff001feec0 = v7483;

    // 0x180c25050: mov qword ptr [r14 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t442;
    *(uint8_t*)0x7fff001fef0e = t443;
    *(uint8_t*)0x7fff001fef0d = t444;
    *(uint8_t*)0x7fff001fef0c = t445;
    *(uint8_t*)0x7fff001fef0b = t446;
    *(uint8_t*)0x7fff001fef0a = t447;
    *(uint8_t*)0x7fff001fef09 = t448;
    *(uint64_t*)0x7fff001fef08 = v7662;

    // 0x180c2506f: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t449;
    *(uint8_t*)0x7fff001fef7e = t450;
    *(uint8_t*)0x7fff001fef7d = t451;
    *(uint8_t*)0x7fff001fef7c = t452;
    *(uint8_t*)0x7fff001fef7b = t453;
    *(uint8_t*)0x7fff001fef7a = t454;
    *(uint8_t*)0x7fff001fef79 = t455;
    *(uint64_t*)0x7fff001fef78 = v7697;

    // 0x180c2509f: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7764;

    // 0x180c250bb: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7793;

    // 0x18005cde6: push r15
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v8000;

    // 0x18005cde8: push r14
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v8004;

    // 0x18005cdea: push r13
    *(uint8_t*)0x7fff001fefe7 = t470;
    *(uint8_t*)0x7fff001fefe6 = t471;
    *(uint8_t*)0x7fff001fefe5 = t472;
    *(uint8_t*)0x7fff001fefe4 = t473;
    *(uint8_t*)0x7fff001fefe3 = t474;
    *(uint8_t*)0x7fff001fefe2 = t475;
    *(uint8_t*)0x7fff001fefe1 = t476;
    *(uint64_t*)0x7fff001fefe0 = v8024;

    // 0x18005cdec: push r12
    *(uint64_t*)0x7fff001fefd8 = v8014;

    // 0x18005cdee: push rsi
    *(uint8_t*)0x7fff001fefd7 = t477;
    *(uint8_t*)0x7fff001fefd6 = t478;
    *(uint8_t*)0x7fff001fefd5 = t479;
    *(uint8_t*)0x7fff001fefd4 = t480;
    *(uint8_t*)0x7fff001fefd3 = t481;
    *(uint8_t*)0x7fff001fefd2 = t482;
    *(uint8_t*)0x7fff001fefd1 = t483;
    *(uint64_t*)0x7fff001fefd0 = v8020;

    // 0x18005cdef: push rdi
    *(uint8_t*)0x7fff001fefcf = t484;
    *(uint8_t*)0x7fff001fefce = t485;
    *(uint8_t*)0x7fff001fefcd = t486;
    *(uint8_t*)0x7fff001fefcc = t487;
    *(uint8_t*)0x7fff001fefcb = t488;
    *(uint8_t*)0x7fff001fefca = t489;
    *(uint8_t*)0x7fff001fefc9 = t490;
    *(uint64_t*)0x7fff001fefc8 = v7978;

    // 0x18005cdf0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t491;
    *(uint8_t*)0x7fff001fefc6 = t492;
    *(uint8_t*)0x7fff001fefc5 = t493;
    *(uint8_t*)0x7fff001fefc4 = t494;
    *(uint8_t*)0x7fff001fefc3 = t495;
    *(uint8_t*)0x7fff001fefc2 = t496;
    *(uint8_t*)0x7fff001fefc1 = t497;
    *(uint64_t*)0x7fff001fefc0 = v8034;

    // 0x18005cdf1: push rbx
    *(uint8_t*)0x7fff001fefbf = t498;
    *(uint8_t*)0x7fff001fefbe = t499;
    *(uint8_t*)0x7fff001fefbd = t500;
    *(uint8_t*)0x7fff001fefbc = t501;
    *(uint8_t*)0x7fff001fefbb = t502;
    *(uint8_t*)0x7fff001fefba = t503;
    *(uint8_t*)0x7fff001fefb9 = t504;
    *(uint64_t*)0x7fff001fefb8 = v8012;

    // 0x18005cdfc: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef87 = t505;
    *(uint8_t*)0x7fff001fef86 = t506;
    *(uint8_t*)0x7fff001fef85 = t507;
    *(uint8_t*)0x7fff001fef84 = t508;
    *(uint8_t*)0x7fff001fef83 = t509;
    *(uint8_t*)0x7fff001fef82 = t510;
    *(uint8_t*)0x7fff001fef81 = t511;
    *(uint64_t*)0x7fff001fef80 = v7994;

    // 0x18005ce26: test rbx, rbx
    *(bytes<0>*)<sym> = v8162;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t512;
    *(uint8_t*)0x7fff001fee4e = t513;
    *(uint8_t*)0x7fff001fee4d = t514;
    *(uint8_t*)0x7fff001fee4c = t515;
    *(uint8_t*)0x7fff001fee4b = t516;
    *(uint8_t*)0x7fff001fee4a = t517;
    *(uint8_t*)0x7fff001fee49 = t518;
    *(uint64_t*)0x7fff001fee48 = v8233;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8032;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8302;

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
    *(uint8_t*)0x7fff001fee7f = t519;
    *(uint8_t*)0x7fff001fee7e = t520;
    *(uint8_t*)0x7fff001fee7d = t521;
    *(uint8_t*)0x7fff001fee7c = t522;
    *(uint8_t*)0x7fff001fee7b = t523;
    *(uint8_t*)0x7fff001fee7a = t524;
    *(uint8_t*)0x7fff001fee79 = t525;
    *(uint64_t*)0x7fff001fee78 = v8203;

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
    *(uint64_t*)0x7fff001fee28 = v8316;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v8227;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8427;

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
    *(uint8_t*)0x7fff001feebf = t533;
    *(uint8_t*)0x7fff001feebe = t534;
    *(uint8_t*)0x7fff001feebd = t535;
    *(uint8_t*)0x7fff001feebc = t536;
    *(uint8_t*)0x7fff001feebb = t537;
    *(uint8_t*)0x7fff001feeba = t538;
    *(uint8_t*)0x7fff001feeb9 = t539;
    *(uint64_t*)0x7fff001feeb8 = v8196;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8177;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7996;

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
    *(uint8_t*)0x7fff001feee7 = t540;
    *(uint8_t*)0x7fff001feee6 = t541;
    *(uint8_t*)0x7fff001feee5 = t542;
    *(uint8_t*)0x7fff001feee4 = t543;
    *(uint8_t*)0x7fff001feee3 = t544;
    *(uint8_t*)0x7fff001feee2 = t545;
    *(uint8_t*)0x7fff001feee1 = t546;
    *(uint64_t*)0x7fff001feee0 = v8248;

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
    *(uint8_t*)0x7fff001feeff = t547;
    *(uint8_t*)0x7fff001feefe = t548;
    *(uint8_t*)0x7fff001feefd = t549;
    *(uint8_t*)0x7fff001feefc = t550;
    *(uint8_t*)0x7fff001feefb = t551;
    *(uint8_t*)0x7fff001feefa = t552;
    *(uint8_t*)0x7fff001feef9 = t553;
    *(uint64_t*)0x7fff001feef8 = v8245;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8443;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8591;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t554;
    *(uint8_t*)0x7fff001fef0e = t555;
    *(uint8_t*)0x7fff001fef0d = t556;
    *(uint8_t*)0x7fff001fef0c = t557;
    *(uint8_t*)0x7fff001fef0b = t558;
    *(uint8_t*)0x7fff001fef0a = t559;
    *(uint8_t*)0x7fff001fef09 = t560;
    *(uint64_t*)0x7fff001fef08 = v8175;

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
    *(uint8_t*)0x7fff001fef37 = t561;
    *(uint8_t*)0x7fff001fef36 = t562;
    *(uint8_t*)0x7fff001fef35 = t563;
    *(uint8_t*)0x7fff001fef34 = t564;
    *(uint8_t*)0x7fff001fef33 = t565;
    *(uint8_t*)0x7fff001fef32 = t566;
    *(uint8_t*)0x7fff001fef31 = t567;
    *(uint64_t*)0x7fff001fef30 = v8440;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8239;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t568;
    *(uint8_t*)0x7fff001fef66 = t569;
    *(uint8_t*)0x7fff001fef65 = t570;
    *(uint8_t*)0x7fff001fef64 = t571;
    *(uint8_t*)0x7fff001fef63 = t572;
    *(uint8_t*)0x7fff001fef62 = t573;
    *(uint8_t*)0x7fff001fef61 = t574;
    *(uint64_t*)0x7fff001fef60 = v8236;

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
    *(uint8_t*)0x7fff001fef7f = t575;
    *(uint8_t*)0x7fff001fef7e = t576;
    *(uint8_t*)0x7fff001fef7d = t577;
    *(uint8_t*)0x7fff001fef7c = t578;
    *(uint8_t*)0x7fff001fef7b = t579;
    *(uint8_t*)0x7fff001fef7a = t580;
    *(uint8_t*)0x7fff001fef79 = t581;
    *(uint64_t*)0x7fff001fef78 = v8242;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8604;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t582;
    *(uint8_t*)0x7fff001fefbe = t583;
    *(uint8_t*)0x7fff001fefbd = t584;
    *(uint8_t*)0x7fff001fefbc = t585;
    *(uint8_t*)0x7fff001fefbb = t586;
    *(uint8_t*)0x7fff001fefba = t587;
    *(uint8_t*)0x7fff001fefb9 = t588;
    *(uint64_t*)0x7fff001fefb8 = v8230;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8038;

    // 0x1803dd70b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8870;

    // 0x18156eb59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8903;

    // 0x18156eb6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8924;

    // 0x181672886: push rbp
    *(uint8_t*)0x7fff001fee37 = t582;
    *(uint8_t*)0x7fff001fee36 = t583;
    *(uint8_t*)0x7fff001fee35 = t584;
    *(uint8_t*)0x7fff001fee34 = t585;
    *(uint8_t*)0x7fff001fee33 = t586;
    *(uint8_t*)0x7fff001fee32 = t587;
    *(uint8_t*)0x7fff001fee31 = t588;
    *(uint64_t*)0x7fff001fee30 = v8230;

    // 0x1816728c5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8451787ef73c6ce7;

    // 0x1816728cf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9019;

    // 0x1816728e2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8451787ef73c6ce8;

    // 0x181672910: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9053;

    // 0x18167293f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9150;

    // 0x181672996: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8987;

    // 0x1816729bc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v9176;

    // 0x181672a0e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf7ebca3570f0d7d1;

    // 0x181672a1e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9426;

    // 0x181672a65: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v9492;

    // 0x181672a7c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6ba3419d96480ab0;

    // 0x181672aa9: cmp rcx, r8
    *(bytes<0>*)<sym> = t589;

    // 0x181672aac: adc r9d, 0
    *(bytes<0>*)<sym> = t590;

    // 0x181672ad1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v9534;

    // 0x181672ae2: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x304d4ea4cfd27fc8;

    // 0x181672ae9: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v9665;

    // 0x181672b13: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xeb;
    *(uint8_t*)0x7fff001fedde = 0x19;
    *(uint8_t*)0x7fff001feddd = 0x57;
    *(uint8_t*)0x7fff001feddc = 0x7f;
    *(uint8_t*)0x7fff001feddb = 0x4;
    *(uint8_t*)0x7fff001fedda = 0x9e;
    *(uint8_t*)0x7fff001fedd9 = 0xb3;
    *(uint64_t*)0x7fff001fedd8 = v9448;

    // 0x181672b41: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v8985;

    // 0x181672b48: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x51;
    *(uint8_t*)0x7fff001feda5 = 0xfc;
    *(uint8_t*)0x7fff001feda4 = 0x4d;
    *(uint8_t*)0x7fff001feda3 = 0x90;
    *(uint8_t*)0x7fff001feda2 = 0x27;
    *(uint8_t*)0x7fff001feda1 = 0x81;
    *(uint64_t*)0x7fff001feda0 = v9812;

    // 0x181672b55: mov esi, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x181672b58: and esi, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x181672b5b: lea eax, [r15 + 8]
    *(bytes<0>*)<sym> = t593;

    // 0x181672b61: and ecx, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x181672b6b: mov ebx, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x181672b6e: and ebx, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x181672b71: cmp ecx, esi
    *(bytes<0>*)<sym> = t597;

    // 0x181672b73: adc r9d, 0
    *(bytes<0>*)<sym> = t598;

    // 0x181672b81: and esi, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x181672b8b: mov r10d, r9d
    *(bytes<0>*)<sym> = t600;

    // 0x181672b8e: and r10d, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x181672b91: cmp esi, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x181672b93: adc r9d, 0
    *(bytes<0>*)<sym> = t603;

    // 0x181672bae: and esi, r8d
    *(bytes<0>*)<sym> = t604;

    // 0x181672bb8: cmp r10d, esi
    *(bytes<0>*)<sym> = t605;

    // 0x181672bc1: movzx esi, bl
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x181672bea: cmp rdi, r9
    *(bytes<0>*)<sym> = t608;

    // 0x181672bed: adc r15d, 0
    *(bytes<0>*)<sym> = t609;

    // 0x181672c36: mov edi, r10d
    *(bytes<0>*)<sym> = t610;

    // 0x181672c39: and edi, esi
    *(bytes<0>*)<sym> = t611;

    // 0x181672c3b: and eax, esi
    *(bytes<0>*)<sym> = t612;

    // 0x181672c40: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t613;
    *(uint8_t*)0x7fff001fedce = t614;
    *(uint8_t*)0x7fff001fedcd = t615;
    *(uint8_t*)0x7fff001fedcc = t616;
    *(uint8_t*)0x7fff001fedcb = t617;
    *(uint8_t*)0x7fff001fedca = t618;
    *(uint8_t*)0x7fff001fedc9 = t619;
    *(uint64_t*)0x7fff001fedc8 = v10037;

    // 0x181672c48: mov ebx, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x181672c4b: and ebx, esi
    *(bytes<0>*)<sym> = t621;

    // 0x181672c4d: cmp eax, edi
    *(bytes<0>*)<sym> = t622;

    // 0x181672c4f: adc r9d, 0
    *(bytes<0>*)<sym> = t623;

    // 0x181672c53: and esi, r9d
    *(bytes<0>*)<sym> = t624;

    // 0x181672c64: cmp esi, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x181672c6a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0x74;
    *(uint8_t*)0x7fff001fedad = 0xb9;
    *(uint8_t*)0x7fff001fedac = 0xe0;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0x54;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v10266;

    // 0x181672c76: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint64_t*)0x7fff001fedf0 = v10279;

    // 0x181672c7f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t633;
    *(uint8_t*)0x7fff001fed76 = t634;
    *(uint8_t*)0x7fff001fed75 = t635;
    *(uint8_t*)0x7fff001fed74 = t636;
    *(uint8_t*)0x7fff001fed73 = t637;
    *(uint8_t*)0x7fff001fed72 = t638;
    *(uint8_t*)0x7fff001fed71 = t639;
    *(uint64_t*)0x7fff001fed70 = v10292;

    // 0x181672c8e: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0xd0;
    *(uint8_t*)0x7fff001fed6d = 0x49;
    *(uint8_t*)0x7fff001fed6c = 0xbb;
    *(uint8_t*)0x7fff001fed6b = 0x13;
    *(uint8_t*)0x7fff001fed6a = 0x31;
    *(uint8_t*)0x7fff001fed69 = 0x11;
    *(uint64_t*)0x7fff001fed68 = v10305;

    // 0x181672c9d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t640;
    *(uint8_t*)0x7fff001fed7e = t641;
    *(uint8_t*)0x7fff001fed7d = t642;
    *(uint8_t*)0x7fff001fed7c = t643;
    *(uint8_t*)0x7fff001fed7b = t644;
    *(uint8_t*)0x7fff001fed7a = t645;
    *(uint8_t*)0x7fff001fed79 = t646;
    *(uint64_t*)0x7fff001fed78 = v10318;

    // 0x181672cac: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t647;
    *(uint8_t*)0x7fff001fed5e = t648;
    *(uint8_t*)0x7fff001fed5d = t649;
    *(uint8_t*)0x7fff001fed5c = t650;
    *(uint8_t*)0x7fff001fed5b = t651;
    *(uint8_t*)0x7fff001fed5a = t652;
    *(uint8_t*)0x7fff001fed59 = t653;
    *(uint64_t*)0x7fff001fed58 = v10331;

    // 0x181672cbb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t654;
    *(uint8_t*)0x7fff001fed66 = t655;
    *(uint8_t*)0x7fff001fed65 = t656;
    *(uint8_t*)0x7fff001fed64 = t657;
    *(uint8_t*)0x7fff001fed63 = t658;
    *(uint8_t*)0x7fff001fed62 = t659;
    *(uint8_t*)0x7fff001fed61 = t660;
    *(uint64_t*)0x7fff001fed60 = v10344;

    // 0x181672cca: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v10357;

    // 0x181672cd9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t661;
    *(uint8_t*)0x7fff001fede6 = t662;
    *(uint8_t*)0x7fff001fede5 = t663;
    *(uint8_t*)0x7fff001fede4 = t664;
    *(uint8_t*)0x7fff001fede3 = t665;
    *(uint8_t*)0x7fff001fede2 = t666;
    *(uint8_t*)0x7fff001fede1 = t667;
    *(uint64_t*)0x7fff001fede0 = v10370;

    // 0x181672d04: mov dword ptr [r14 + rdx], r9d
    *(uint8_t*)0x7fff001fed3b = t668;
    *(uint8_t*)0x7fff001fed3a = t669;
    *(uint8_t*)0x7fff001fed39 = t670;
    *(uint32_t*)0x7fff001fed38 = t671;

    // 0x181672d19: movzx eax, dil
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x181672d2b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t674;
    *(uint8_t*)0x7fff001fedee = t675;
    *(uint8_t*)0x7fff001feded = t676;
    *(uint8_t*)0x7fff001fedec = t677;
    *(uint8_t*)0x7fff001fedeb = t678;
    *(uint8_t*)0x7fff001fedea = t679;
    *(uint8_t*)0x7fff001fede9 = t680;
    *(uint64_t*)0x7fff001fede8 = v10446;

    // 0x181672dba: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10605;

    // 0x181672dc5: mov r8d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x181672dcb: sub r8d, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x181672dce: mov ecx, r14d
    *(bytes<0>*)<sym> = t683;

    // 0x181672dd1: neg ecx
    *(bytes<0>*)<sym> = t684;

    // 0x181672dd8: and ecx, edx
    *(bytes<0>*)<sym> = t685;

    // 0x181672dda: and r8d, edx
    *(bytes<0>*)<sym> = t686;

    // 0x181672de5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t687;
    *(uint8_t*)0x7fff001fedbe = t688;
    *(uint8_t*)0x7fff001fedbd = t689;
    *(uint8_t*)0x7fff001fedbc = t690;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v10391;

    // 0x181672df0: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t691;
    *(uint8_t*)0x7fff001fee0e = t692;
    *(uint8_t*)0x7fff001fee0d = t693;
    *(uint8_t*)0x7fff001fee0c = t694;
    *(uint8_t*)0x7fff001fee0b = t695;
    *(uint8_t*)0x7fff001fee0a = t696;
    *(uint8_t*)0x7fff001fee09 = t697;
    *(uint64_t*)0x7fff001fee08 = v10387;

    // 0x181672dfb: cmp ecx, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x181672e05: test ecx, ecx
    *(bytes<0>*)<sym> = v10658;

    // 0x181672e0b: add edx, r13d
    *(bytes<0>*)<sym> = t699;

    // 0x181672e10: sub ecx, eax
    *(bytes<0>*)<sym> = t700;

    // 0x181672e12: sub ecx, r15d
    *(bytes<0>*)<sym> = t701;

    // 0x181672e1e: and esi, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x181672e2b: add eax, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x181672e2e: neg eax
    *(bytes<0>*)<sym> = t704;

    // 0x181672e30: and eax, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x181672e35: cmp eax, esi
    *(bytes<0>*)<sym> = t706;

    // 0x181672e3d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t707;

    // 0x181672e47: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8866;

    // 0x181672e4b: mov r12d, edi
    *(bytes<0>*)<sym> = t708;

    // 0x181672e4e: and r12d, r13d
    *(bytes<0>*)<sym> = t709;

    // 0x181672e51: or r12d, r9d
    *(bytes<0>*)<sym> = t710;

    // 0x181672e59: test eax, eax
    *(bytes<0>*)<sym> = v10836;

    // 0x181672e62: add r12d, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x181672e72: mov eax, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x181672e74: and eax, r15d
    *(bytes<0>*)<sym> = t713;

    // 0x181672e77: or eax, r10d
    *(bytes<0>*)<sym> = t714;

    // 0x181672e7d: sub ecx, r14d
    *(bytes<0>*)<sym> = t715;

    // 0x181672e80: sub ecx, eax
    *(bytes<0>*)<sym> = t716;

    // 0x181672e9d: add eax, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x181672ea5: and edx, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x181672ea7: neg eax
    *(bytes<0>*)<sym> = t719;

    // 0x181672ea9: and eax, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x181672eab: cmp eax, edx
    *(bytes<0>*)<sym> = t721;

    // 0x181672ebe: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t722;

    // 0x181672ed3: test eax, eax
    *(bytes<0>*)<sym> = v11058;

    // 0x181672ee5: movzx eax, cl
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x181672f09: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t725;
    *(uint8_t*)0x7fff001fede6 = t726;
    *(uint8_t*)0x7fff001fede5 = t727;
    *(uint8_t*)0x7fff001fede4 = t728;
    *(uint8_t*)0x7fff001fede3 = t729;
    *(uint8_t*)0x7fff001fede2 = t730;
    *(uint8_t*)0x7fff001fede1 = t731;
    *(uint64_t*)0x7fff001fede0 = v11209;

    // 0x181672f0d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t732;
    *(uint8_t*)0x7fff001fedee = t733;
    *(uint8_t*)0x7fff001feded = t734;
    *(uint8_t*)0x7fff001fedec = t735;
    *(uint8_t*)0x7fff001fedeb = t736;
    *(uint8_t*)0x7fff001fedea = t737;
    *(uint8_t*)0x7fff001fede9 = t738;
    *(uint64_t*)0x7fff001fede8 = v11184;

    // 0x181673055: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11606;

    // 0x1816730a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde8a50b2efdbcdf9;

    // 0x1816730d6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11760;

    // 0x1816731bb: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12040;

    // 0x1816731d9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11078;

    // 0x181673209: mov qword ptr [rcx + r12], r8
    *(uint8_t*)0x7fff001ff027 = t739;
    *(uint8_t*)0x7fff001ff026 = t740;
    *(uint8_t*)0x7fff001ff025 = t741;
    *(uint8_t*)0x7fff001ff024 = t742;
    *(uint8_t*)0x7fff001ff023 = t743;
    *(uint8_t*)0x7fff001ff022 = t744;
    *(uint8_t*)0x7fff001ff021 = t745;
    *(uint64_t*)0x7fff001ff020 = v11362;

    // 0x181673224: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52c1f5b9c36cbab9;

    // 0x181673266: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x78;
    *(uint8_t*)0x7fff001fee1e = 0xd3;
    *(uint8_t*)0x7fff001fee1d = 0x38;
    *(uint8_t*)0x7fff001fee1c = 0x7d;
    *(uint8_t*)0x7fff001fee1b = 0x11;
    *(uint8_t*)0x7fff001fee1a = 0x8d;
    *(uint8_t*)0x7fff001fee19 = 0x27;
    *(uint64_t*)0x7fff001fee18 = v12233;

    // 0x18167334c: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12501;

    // 0x18167339c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x90eb404f123ba5a5;

    // 0x18167340f: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x8c;
    *(uint8_t*)0x7fff001fed9e = 0xda;
    *(uint8_t*)0x7fff001fed9d = 0x74;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x90;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0x50;
    *(uint64_t*)0x7fff001fed98 = v12752;

    // 0x18167349f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12902;

    // 0x1816734b7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x6e;
    *(uint8_t*)0x7fff001fee06 = 0x75;
    *(uint8_t*)0x7fff001fee05 = 0xaa;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint8_t*)0x7fff001fee03 = 0x3a;
    *(uint8_t*)0x7fff001fee02 = 0xb9;
    *(uint8_t*)0x7fff001fee01 = 0x6d;
    *(uint64_t*)0x7fff001fee00 = v12935;

    // 0x1816734d2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12970;

    // 0x181673502: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13027;

    // 0x181673520: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x8c;
    *(uint8_t*)0x7fff001fee46 = 0xda;
    *(uint8_t*)0x7fff001fee45 = 0x74;
    *(uint8_t*)0x7fff001fee44 = 0x1;
    *(uint8_t*)0x7fff001fee43 = 0x90;
    *(uint8_t*)0x7fff001fee42 = 0xb7;
    *(uint8_t*)0x7fff001fee41 = 0x50;
    *(uint64_t*)0x7fff001fee40 = v12752;

    // 0x181673523: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t746;
    *(uint8_t*)0x7fff001fee7e = t747;
    *(uint8_t*)0x7fff001fee7d = t748;
    *(uint8_t*)0x7fff001fee7c = t749;
    *(uint8_t*)0x7fff001fee7b = t750;
    *(uint8_t*)0x7fff001fee7a = t751;
    *(uint8_t*)0x7fff001fee79 = t752;
    *(uint64_t*)0x7fff001fee78 = v13071;

    // 0x1816735aa: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t753;
    *(uint8_t*)0x7fff001feebe = t754;
    *(uint8_t*)0x7fff001feebd = t755;
    *(uint8_t*)0x7fff001feebc = t756;
    *(uint8_t*)0x7fff001feebb = t757;
    *(uint8_t*)0x7fff001feeba = t758;
    *(uint8_t*)0x7fff001feeb9 = t759;
    *(uint64_t*)0x7fff001feeb8 = v13280;

    // 0x18167361e: mov qword ptr [rdx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t760;
    *(uint8_t*)0x7fff001feec6 = t761;
    *(uint8_t*)0x7fff001feec5 = t762;
    *(uint8_t*)0x7fff001feec4 = t763;
    *(uint8_t*)0x7fff001feec3 = t764;
    *(uint8_t*)0x7fff001feec2 = t765;
    *(uint8_t*)0x7fff001feec1 = t766;
    *(uint64_t*)0x7fff001feec0 = v13447;

    // 0x181673625: mov qword ptr [rdx + 0xa0], rdi
    *(uint8_t*)0x7fff001feee7 = t767;
    *(uint8_t*)0x7fff001feee6 = t768;
    *(uint8_t*)0x7fff001feee5 = t769;
    *(uint8_t*)0x7fff001feee4 = t770;
    *(uint8_t*)0x7fff001feee3 = t771;
    *(uint8_t*)0x7fff001feee2 = t772;
    *(uint8_t*)0x7fff001feee1 = t773;
    *(uint64_t*)0x7fff001feee0 = v13196;

    // 0x181673672: mov qword ptr [rdx + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t774;
    *(uint8_t*)0x7fff001fef0e = t775;
    *(uint8_t*)0x7fff001fef0d = t776;
    *(uint8_t*)0x7fff001fef0c = t777;
    *(uint8_t*)0x7fff001fef0b = t778;
    *(uint8_t*)0x7fff001fef0a = t779;
    *(uint8_t*)0x7fff001fef09 = t780;
    *(uint64_t*)0x7fff001fef08 = v13575;

    // 0x1816736ad: mov qword ptr [rdx + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t781;
    *(uint8_t*)0x7fff001fefb6 = t782;
    *(uint8_t*)0x7fff001fefb5 = t783;
    *(uint8_t*)0x7fff001fefb4 = t784;
    *(uint8_t*)0x7fff001fefb3 = t785;
    *(uint8_t*)0x7fff001fefb2 = t786;
    *(uint8_t*)0x7fff001fefb1 = t787;
    *(uint64_t*)0x7fff001fefb0 = v13674;

    // 0x1816736c9: mov qword ptr [rdx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v13703;

    // 0x1803b5dce: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x1803b5dd3;

    // 0x1803b5ddb: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x1803b5de0;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t788;
    *(uint8_t*)0x7fff001feff6 = t789;
    *(uint8_t*)0x7fff001feff5 = t790;
    *(uint8_t*)0x7fff001feff4 = t791;
    *(uint8_t*)0x7fff001feff3 = t792;
    *(uint8_t*)0x7fff001feff2 = t793;
    *(uint8_t*)0x7fff001feff1 = t794;
    *(uint64_t*)0x7fff001feff0 = v13838;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t795;
    *(uint8_t*)0x7fff001fefee = t796;
    *(uint8_t*)0x7fff001fefed = t797;
    *(uint8_t*)0x7fff001fefec = t798;
    *(uint8_t*)0x7fff001fefeb = t799;
    *(uint8_t*)0x7fff001fefea = t800;
    *(uint8_t*)0x7fff001fefe9 = t801;
    *(uint64_t*)0x7fff001fefe8 = v13842;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t802;
    *(uint8_t*)0x7fff001fefe6 = t803;
    *(uint8_t*)0x7fff001fefe5 = t804;
    *(uint8_t*)0x7fff001fefe4 = t805;
    *(uint8_t*)0x7fff001fefe3 = t806;
    *(uint8_t*)0x7fff001fefe2 = t807;
    *(uint8_t*)0x7fff001fefe1 = t808;
    *(uint64_t*)0x7fff001fefe0 = v13862;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v13852;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t809;
    *(uint8_t*)0x7fff001fefd6 = t810;
    *(uint8_t*)0x7fff001fefd5 = t811;
    *(uint8_t*)0x7fff001fefd4 = t812;
    *(uint8_t*)0x7fff001fefd3 = t813;
    *(uint8_t*)0x7fff001fefd2 = t814;
    *(uint8_t*)0x7fff001fefd1 = t815;
    *(uint64_t*)0x7fff001fefd0 = v13858;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t816;
    *(uint8_t*)0x7fff001fefce = t817;
    *(uint8_t*)0x7fff001fefcd = t818;
    *(uint8_t*)0x7fff001fefcc = t819;
    *(uint8_t*)0x7fff001fefcb = t820;
    *(uint8_t*)0x7fff001fefca = t821;
    *(uint8_t*)0x7fff001fefc9 = t822;
    *(uint64_t*)0x7fff001fefc8 = v13816;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t823;
    *(uint8_t*)0x7fff001fefc6 = t824;
    *(uint8_t*)0x7fff001fefc5 = t825;
    *(uint8_t*)0x7fff001fefc4 = t826;
    *(uint8_t*)0x7fff001fefc3 = t827;
    *(uint8_t*)0x7fff001fefc2 = t828;
    *(uint8_t*)0x7fff001fefc1 = t829;
    *(uint64_t*)0x7fff001fefc0 = v13872;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t830;
    *(uint8_t*)0x7fff001fefbe = t831;
    *(uint8_t*)0x7fff001fefbd = t832;
    *(uint8_t*)0x7fff001fefbc = t833;
    *(uint8_t*)0x7fff001fefbb = t834;
    *(uint8_t*)0x7fff001fefba = t835;
    *(uint8_t*)0x7fff001fefb9 = t836;
    *(uint64_t*)0x7fff001fefb8 = v13850;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v14004;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v14004;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t837;
    *(uint8_t*)0x7fff001fefb6 = t838;
    *(uint8_t*)0x7fff001fefb5 = t839;
    *(uint8_t*)0x7fff001fefb4 = t840;
    *(uint8_t*)0x7fff001fefb3 = t841;
    *(uint8_t*)0x7fff001fefb2 = t842;
    *(uint8_t*)0x7fff001fefb1 = t843;
    *(uint64_t*)0x7fff001fefb0 = v13998;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v14103;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t844;
    *(uint8_t*)0x7fff001fef86 = t845;
    *(uint8_t*)0x7fff001fef85 = t846;
    *(uint8_t*)0x7fff001fef84 = t847;
    *(uint8_t*)0x7fff001fef83 = t848;
    *(uint8_t*)0x7fff001fef82 = t849;
    *(uint8_t*)0x7fff001fef81 = t850;
    *(uint64_t*)0x7fff001fef80 = v14000;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t851;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = t852;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = t853;
    *(uint8_t*)0x7fff001fefae = t854;
    *(uint8_t*)0x7fff001fefad = t855;
    *(uint8_t*)0x7fff001fefac = t856;
    *(uint8_t*)0x7fff001fefab = t857;
    *(uint8_t*)0x7fff001fefaa = t858;
    *(uint8_t*)0x7fff001fefa9 = t859;
    *(uint64_t*)0x7fff001fefa8 = v14122;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t860;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t861;
    *(uint8_t*)0x7fff001fefa6 = t862;
    *(uint8_t*)0x7fff001fefa5 = t863;
    *(uint8_t*)0x7fff001fefa4 = t864;
    *(uint8_t*)0x7fff001fefa3 = t865;
    *(uint8_t*)0x7fff001fefa2 = t866;
    *(uint8_t*)0x7fff001fefa1 = t867;
    *(uint64_t*)0x7fff001fefa0 = v13844;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;
```
