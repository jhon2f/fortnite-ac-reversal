# Devirtualized pseudocode — chain bdll_180402930

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180402930` |
| seed | `0xa37fb654a72ad25a` |
| insns_emulated | `4000` |
| expected_insns | `4643` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18155d786` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3554 |
| raw mem_writes | 3493 |
| stmts after lifting | 7047 |
| constant-only writes before fold | 4656 |
| constant-only writes after fold  | 4656 |
| byte-stores coalesced | 368 |
| stmts killed by DCE | 3594 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x124e8229e8699b09
   rcx = 0x9e81d1adf91325bd
   rdx = 0x62da5b3ac2616928
   r12 = 0x283c72a34403a53b
   r13 = 0xe1f8ef050fb56573
   rsp = 0x7fff001fec40
   rip = 0x18155d789
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2888)
    t2 = (v2890 + v2870)
    t3 = (v2906 + v2898)
    t4 = (v3228 ^ v2935)
    t5 = -(v8580)
    t6 = concat(extract<63:8>(v8915), 0x1)
    t7 = (v8982 - v8980)
    t8 = (v9010 + v8980)
    t9 = (v9129 - v9145)
   t10 = (v9183 - v9145)
   t11 = -(v9320)
   t12 = -(v9431)
   t13 = (v11216 + v2054)
   t14 = (v13829 + v13848)
   t15 = zext<?>(v13949)
   t16 = zext<?>(v13954)
   t17 = zext<?>(v13978)
   t18 = zext<?>(v13981)
   t19 = (v13989 >> 0x19)
   t20 = zext<?>(v13998)
   t21 = zext<?>(v14014)
   t22 = concat(0x0, (((~(v14058) & ~(v14062)) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v14066)
   t24 = (v14069 << 0x19)
   t25 = (v13982 | v14079)
   t26 = zext<?>(v14093)
   t27 = (v14101 >> 0x32)
   t28 = zext<?>(v14132)
   t29 = concat(0x0, (((~(v14150) & ~(v14154)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v14170 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v14174)
   t32 = zext<?>(v14182)
   t33 = zext<?>(v14190)
   t34 = (v14191 << 0x32)
   t35 = (v14086 & v14206)
   t36 = (v14208 | v14199)
   t37 = (v15932 - v15934)
   t38 = -(v15934)
   t39 = (v16089 - v16082)
   t40 = (v16175 + v16082)
   t41 = (v16557 - v16559)
   t42 = (v16580 + v16559)
   t43 = (v16629 - v16622)
   t44 = (v16639 + v16622)
   t45 = zext<?>(v16814)
   t46 = zext<?>(v16819)
   t47 = zext<?>(v16861)
   t48 = (v16862 << 0x19)
   t49 = (v16820 | v16872)
   t50 = zext<?>(v16914)
   t51 = concat(0x0, (((~(v16972) & ~(v16976)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v17003)
   t53 = zext<?>(v17011)
   t54 = zext<?>(v17028)
   t55 = (v17029 << 0x32)
   t56 = (v16879 & v17044)
   t57 = (v17046 | v17037)
   t58 = (v17060 * v17053)
   t59 = (v17062 - v17066)
   t60 = (v17053 - v17066)
   t61 = (v17264 * v17262)
   t62 = (v17270 >> 0x32)
   t63 = zext<?>(v17279)
   t64 = (v17288 + v17262)
   t65 = (v17298 - v11514)
   t66 = (v17319 >> 0x19)
   t67 = zext<?>(v17328)
   t68 = zext<?>(v17333)
   t69 = zext<?>(v17341)
   t70 = zext<?>(v17344)
   t71 = zext<?>(v17352)
   t72 = zext<?>(v17361)
   t73 = zext<?>(v17415)
   t74 = zext<?>(v17426)
   t75 = (v17416 << 0x19)
   t76 = (v17362 | v17506)
   t77 = (v17513 & v17520)
   t78 = (v17498 << 0x32)
   t79 = (v17522 | v17531)
   t80 = zext<?>(v17545)
   t81 = zext<?>(v17553)
   t82 = (v17561 >> 0x3f)
   t83 = concat(extract<63:8>(v17563), (extract<7:0>(v17563) ^ 0x1))
   t84 = concat(extract<63:8>(v17590), (extract<7:0>(v17553) ^ 0x1))
   t85 = concat(extract<63:8>(v17590), ((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)))
   t86 = (v17608 ^ v17606)
   t87 = (v17610 * v17606)
   t88 = (v17621 >> 0x3c)
   t89 = (v17630 >> 0x20)
   t90 = (v17632 >> (zext<64>(extract<7:0>(v17623)) & 0x3f))
   t91 = concat(extract<63:8>(v17590), (((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553)))
   t92 = (v17653 ^ v17655)
   t93 = (v17657 * v17655)
   t94 = (v17668 >> 0x3c)
   t95 = (v17677 >> 0x20)
   t96 = (v17679 >> (zext<64>(extract<7:0>(v17670)) & 0x3f))
   t97 = (v17639 ^ v17617)
   t98 = (v17693 * v17606)
   t99 = (v17686 ^ v17664)
  t100 = (v17704 * v17655)
  t101 = (v17700 ^ v17711)
  t102 = (v17722 ^ v17715)
  t103 = (v17733 ^ v17731)
  t104 = (v17735 * v17731)
  t105 = (v17746 >> 0x3c)
  t106 = (v17755 >> 0x20)
  t107 = (v17757 >> (zext<64>(extract<7:0>(v17748)) & 0x3f))
  t108 = (v17764 ^ v17742)
  t109 = (v17771 * v17731)
  t110 = (v17778 ^ v17711)
  t111 = (v17789 ^ v17782)
  t112 = (v17791 | v17724)
  t113 = (v17538 ^ v17805)
  t114 = (v17807 * v17805)
  t115 = (v17818 >> 0x3c)
  t116 = (v17827 >> 0x20)
  t117 = (v17829 >> (zext<64>(extract<7:0>(v17820)) & 0x3f))
  t118 = (v17836 ^ v17814)
  t119 = (v17843 * v17805)
  t120 = (v17850 ^ v17711)
  t121 = (v17861 ^ v17854)
  t122 = (v17863 | v17798)
  t123 = concat(extract<63:8>(v17590), ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553))))
  t124 = concat(0x0, ((v17875 == 0) ? 0x1 : 0x0))
  t125 = concat(0x0, (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553)))))
  t126 = concat(0x0, (0x1 ^ (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553))))))
  t127 = concat(0x0, ((0x1 ^ (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553))))) & v17587))
  t128 = concat(0x0, (((0x1 ^ (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553))))) & v17587) ^ (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553))))))
  t129 = zext<?>(v18129)
  t130 = (v18130 * v17300)
  t131 = (v18138 - v18136)
  t132 = (v18140 - v18132)
  t133 = (v18156 + v18132)
  t134 = (v18160 + v18136)
  t135 = (v18132 + v18463)
  t136 = (v18465 + v18136)
  t137 = (v18481 + v13829)
  t138 = (v18491 * v11857)
  t139 = (v18493 + v18463)
  t140 = (v19667 ^ v18741)
  t141 = zext<?>(v22238)
  t142 = zext<?>(v22247)
  t143 = zext<?>(v22250)
  t144 = zext<?>(v22259)
  t145 = (v22300 >> 0x18)
  t146 = concat(0x0, ((v22321 == 0) ? 0x1 : 0x0))
  t147 = concat(0x0, (((~(v22334) & ~(v22338)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v22342)
  t149 = zext<?>(v22351)
  t150 = zext<?>(v22360)
  t151 = zext<?>(v22369)
  t152 = (v22361 << 0x18)
  t153 = (v22260 | v22377)
  t154 = zext<?>(v22393)
  t155 = (v22236 >> 0x30)
  t156 = concat(0x0, ((v22452 == 0) ? 0x1 : 0x0))
  t157 = concat(0x0, ((v22452 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v22458)
  t159 = zext<?>(v22466)
  t160 = concat(0x0, (((~(v22483) & ~(v22487)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v22491)
  t162 = zext<?>(v22494)
  t163 = concat(0x0, ((v22515 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v22519)
  t165 = zext<?>(v22527)
  t166 = zext<?>(v22535)
  t167 = zext<?>(v22544)
  t168 = zext<?>(v22557)
  t169 = (v22384 & v22566)
  t170 = (v22558 << 0x30)
  t171 = (v22568 | v22575)
  t172 = (v22591 ^ v22589)
  t173 = (v22593 * v22589)
  t174 = (v22604 >> 0x3c)
  t175 = (v22613 >> 0x20)
  t176 = (v22615 >> (zext<64>(extract<7:0>(v22606)) & 0x3f))
  t177 = (v22631 ^ v22629)
  t178 = (v22633 * v22629)
  t179 = (v22644 >> 0x3c)
  t180 = (v22653 >> 0x20)
  t181 = (v22655 >> (zext<64>(extract<7:0>(v22646)) & 0x3f))
  t182 = (v22622 ^ v22600)
  t183 = (v22669 * v22589)
  t184 = (v22662 ^ v22640)
  t185 = (v22680 * v22629)
  t186 = (v22687 ^ v22676)
  t187 = concat(0x0, ((v22720 == 0) ? 0x1 : 0x0))
  t188 = concat(0x0, ((v22720 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v22737)
  t190 = (v22749 ^ v22747)
  t191 = (v22751 * v22747)
  t192 = (v22762 >> 0x3c)
  t193 = (v22771 >> 0x20)
  t194 = (v22773 >> (zext<64>(extract<7:0>(v22764)) & 0x3f))
  t195 = (v22780 ^ v22758)
  t196 = (v22787 * v22747)
  t197 = (v22794 ^ v22676)
  t198 = concat(0x0, ((v22820 == 0) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v22691), ((v22820 == 1) ? 0x1 : 0x0))
  t200 = (v22843 ^ v22841)
  t201 = (v22845 * v22841)
  t202 = (v22856 >> 0x3c)
  t203 = (v22865 >> 0x20)
  t204 = (v22867 >> (zext<64>(extract<7:0>(v22858)) & 0x3f))
  t205 = (v22874 ^ v22852)
  t206 = (v22881 * v22841)
  t207 = zext<?>(v22892)
  t208 = concat(extract<63:8>(v22893), (((v22820 == 1) ? 0x1 : 0x0) & ((v22720 == 1) ? 0x1 : 0x0)))
  t209 = (v22888 ^ v22676)
  t210 = concat(0x0, ((v22924 == 0) ? 0x1 : 0x0))
  t211 = concat(0x0, ((v22924 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v22951)
  t213 = zext<?>(v22954)
  t214 = (v22582 ^ v22964)
  t215 = (v22966 * v22964)
  t216 = (v22977 >> 0x3c)
  t217 = (v22986 >> 0x20)
  t218 = (v22988 >> (zext<64>(extract<7:0>(v22979)) & 0x3f))
  t219 = (v23028 * 0x7ffd7ff15ac2)
  t220 = (v22995 ^ v22973)
  t221 = (v23052 * v22964)
  t222 = (v23069 ^ v23065)
  t223 = (v23071 * v23065)
  t224 = (v23082 >> 0x3c)
  t225 = (v23091 >> 0x20)
  t226 = (v23093 >> (zext<64>(extract<7:0>(v23084)) & 0x3f))
  t227 = (v23063 ^ v22676)
  t228 = (v23100 ^ v23078)
  t229 = (v23125 * v23065)
  t230 = (v23138 ^ v23136)
  t231 = (v23142 * v23136)
  t232 = (v23153 >> 0x3c)
  t233 = (v23162 >> 0x20)
  t234 = (v23164 >> (zext<64>(extract<7:0>(v23155)) & 0x3f))
  t235 = (v23171 ^ v23149)
  t236 = (v23178 * v23136)
  t237 = (v23191 - v23039)
  t238 = (v23222 + v23107)
  t239 = (v23224 * v23004)
  t240 = (v23132 ^ v23185)
  t241 = (v23243 ^ v23236)
  t242 = concat(0x0, ((v23257 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v23272)
  t244 = (v23284 ^ v23282)
  t245 = (v23286 * v23282)
  t246 = (v23297 >> 0x3c)
  t247 = (v23306 >> 0x20)
  t248 = (v23308 >> (zext<64>(extract<7:0>(v23299)) & 0x3f))
  t249 = (v23315 ^ v23293)
  t250 = (v23322 * v23282)
  t251 = (v23329 ^ v23185)
  t252 = (v23340 ^ v23333)
  t253 = concat(extract<63:8>(v23039), ((v23347 == 1) ? 0x1 : 0x0))
  t254 = (v23368 ^ v23366)
  t255 = (v23370 * v23366)
  t256 = (v23381 >> 0x3c)
  t257 = (v23390 >> 0x20)
  t258 = (v23392 >> (zext<64>(extract<7:0>(v23383)) & 0x3f))
  t259 = (v23399 ^ v23377)
  t260 = (v23406 * v23366)
  t261 = zext<?>(v23417)
  t262 = concat(extract<63:8>(v23418), (((v23347 == 1) ? 0x1 : 0x0) & ((v23257 == 1) ? 0x1 : 0x0)))
  t263 = (v23413 ^ v23185)
  t264 = (v23434 ^ v23427)
  t265 = concat(0x0, ((v23448 == 1) ? 0x1 : 0x0))
  t266 = (v23461 ^ v23459)
  t267 = (v23463 * v23459)
  t268 = (v23474 >> 0x3c)
  t269 = (v23483 >> 0x20)
  t270 = (v23485 >> (zext<64>(extract<7:0>(v23476)) & 0x3f))
  t271 = (v23492 ^ v23470)
  t272 = (v23499 * v23459)
  t273 = (v23506 ^ v23185)
  t274 = (v23528 - v23232)
  t275 = (v23580 + v23530)
  t276 = zext<?>(v23620)
  t277 = zext<?>(v23623)
  t278 = (v23582 * v23624)
  t279 = (v23642 + v23232)
  t280 = (v23654 - v23646)
  t281 = (v23664 + v23656)
  t282 = (v23676 ^ v23674)
  t283 = (v23678 * v23674)
  t284 = (v23689 >> 0x3c)
  t285 = (v23698 >> 0x20)
  t286 = (v23700 >> (zext<64>(extract<7:0>(v23691)) & 0x3f))
  t287 = (v23707 ^ v23685)
  t288 = (v23726 * v23674)
  t289 = (v23739 ^ v23737)
  t290 = (v23743 * v23737)
  t291 = (v23754 >> 0x3c)
  t292 = (v23763 >> 0x20)
  t293 = (v23765 >> (zext<64>(extract<7:0>(v23756)) & 0x3f))
  t294 = (v23772 ^ v23750)
  t295 = (v23779 * v23737)
  t296 = (v23816 - v23718)
  t297 = (v23786 ^ v23733)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2050)
  t306 = extract<55:48>(v2050)
  t307 = extract<47:40>(v2050)
  t308 = extract<39:32>(v2050)
  t309 = extract<31:24>(v2050)
  t310 = extract<23:16>(v2050)
  t311 = extract<15:8>(v2050)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2247)
  t355 = extract<55:48>(v2247)
  t356 = extract<47:40>(v2247)
  t357 = extract<39:32>(v2247)
  t358 = extract<31:24>(v2247)
  t359 = extract<23:16>(v2247)
  t360 = extract<15:8>(v2247)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v3230)
  t383 = extract<55:48>(v3230)
  t384 = extract<47:40>(v3230)
  t385 = extract<39:32>(v3230)
  t386 = extract<31:24>(v3230)
  t387 = extract<23:16>(v3230)
  t388 = extract<15:8>(v3230)
  t389 = extract<63:56>(v3396)
  t390 = extract<55:48>(v3396)
  t391 = extract<47:40>(v3396)
  t392 = extract<39:32>(v3396)
  t393 = extract<31:24>(v3396)
  t394 = extract<23:16>(v3396)
  t395 = extract<15:8>(v3396)
  t396 = extract<63:56>(v3422)
  t397 = extract<55:48>(v3422)
  t398 = extract<47:40>(v3422)
  t399 = extract<39:32>(v3422)
  t400 = extract<31:24>(v3422)
  t401 = extract<23:16>(v3422)
  t402 = extract<15:8>(v3422)
  t403 = extract<63:56>(v3435)
  t404 = extract<55:48>(v3435)
  t405 = extract<47:40>(v3435)
  t406 = extract<39:32>(v3435)
  t407 = extract<31:24>(v3435)
  t408 = extract<23:16>(v3435)
  t409 = extract<15:8>(v3435)
  t410 = extract<63:56>(v3448)
  t411 = extract<55:48>(v3448)
  t412 = extract<47:40>(v3448)
  t413 = extract<39:32>(v3448)
  t414 = extract<31:24>(v3448)
  t415 = extract<23:16>(v3448)
  t416 = extract<15:8>(v3448)
  t417 = extract<63:56>(v3461)
  t418 = extract<55:48>(v3461)
  t419 = extract<47:40>(v3461)
  t420 = extract<39:32>(v3461)
  t421 = extract<31:24>(v3461)
  t422 = extract<23:16>(v3461)
  t423 = extract<15:8>(v3461)
  t424 = extract<63:56>(v8915)
  t425 = extract<55:48>(v8915)
  t426 = extract<47:40>(v8915)
  t427 = extract<39:32>(v8915)
  t428 = extract<31:24>(v8915)
  t429 = extract<23:16>(v8915)
  t430 = extract<15:8>(v8915)
  t431 = extract<63:56>(v9014)
  t432 = extract<55:48>(v9014)
  t433 = extract<47:40>(v9014)
  t434 = extract<39:32>(v9014)
  t435 = extract<31:24>(v9014)
  t436 = extract<23:16>(v9014)
  t437 = extract<15:8>(v9014)
  t438 = extract<63:56>(v9301)
  t439 = extract<55:48>(v9301)
  t440 = extract<47:40>(v9301)
  t441 = extract<39:32>(v9301)
  t442 = extract<31:24>(v9301)
  t443 = extract<23:16>(v9301)
  t444 = extract<15:8>(v9301)
  t445 = extract<63:56>(v9391)
  t446 = extract<55:48>(v9391)
  t447 = extract<47:40>(v9391)
  t448 = extract<39:32>(v9391)
  t449 = extract<31:24>(v9391)
  t450 = extract<23:16>(v9391)
  t451 = extract<15:8>(v9391)
  t452 = extract<63:56>(v9463)
  t453 = extract<55:48>(v9463)
  t454 = extract<47:40>(v9463)
  t455 = extract<39:32>(v9463)
  t456 = extract<31:24>(v9463)
  t457 = extract<23:16>(v9463)
  t458 = extract<15:8>(v9463)
  t459 = extract<63:56>(v11220)
  t460 = extract<55:48>(v11220)
  t461 = extract<47:40>(v11220)
  t462 = extract<39:32>(v11220)
  t463 = extract<31:24>(v11220)
  t464 = extract<23:16>(v11220)
  t465 = extract<15:8>(v11220)
  t466 = extract<63:56>(v11584)
  t467 = extract<55:48>(v11584)
  t468 = extract<47:40>(v11584)
  t469 = extract<39:32>(v11584)
  t470 = extract<31:24>(v11584)
  t471 = extract<23:16>(v11584)
  t472 = extract<15:8>(v11584)
  t473 = extract<63:56>(v11597)
  t474 = extract<55:48>(v11597)
  t475 = extract<47:40>(v11597)
  t476 = extract<39:32>(v11597)
  t477 = extract<31:24>(v11597)
  t478 = extract<23:16>(v11597)
  t479 = extract<15:8>(v11597)
  t480 = extract<63:56>(v11688)
  t481 = extract<55:48>(v11688)
  t482 = extract<47:40>(v11688)
  t483 = extract<39:32>(v11688)
  t484 = extract<31:24>(v11688)
  t485 = extract<23:16>(v11688)
  t486 = extract<15:8>(v11688)
  t487 = extract<63:56>(v11701)
  t488 = extract<55:48>(v11701)
  t489 = extract<47:40>(v11701)
  t490 = extract<39:32>(v11701)
  t491 = extract<31:24>(v11701)
  t492 = extract<23:16>(v11701)
  t493 = extract<15:8>(v11701)
  t494 = extract<63:56>(v11740)
  t495 = extract<55:48>(v11740)
  t496 = extract<47:40>(v11740)
  t497 = extract<39:32>(v11740)
  t498 = extract<31:24>(v11740)
  t499 = extract<23:16>(v11740)
  t500 = extract<15:8>(v11740)
  t501 = extract<63:56>(v11779)
  t502 = extract<55:48>(v11779)
  t503 = extract<47:40>(v11779)
  t504 = extract<39:32>(v11779)
  t505 = extract<31:24>(v11779)
  t506 = extract<23:16>(v11779)
  t507 = extract<15:8>(v11779)
  t508 = extract<63:56>(v11818)
  t509 = extract<55:48>(v11818)
  t510 = extract<47:40>(v11818)
  t511 = extract<39:32>(v11818)
  t512 = extract<31:24>(v11818)
  t513 = extract<23:16>(v11818)
  t514 = extract<15:8>(v11818)
  t515 = extract<63:56>(v11857)
  t516 = extract<55:48>(v11857)
  t517 = extract<47:40>(v11857)
  t518 = extract<39:32>(v11857)
  t519 = extract<31:24>(v11857)
  t520 = extract<23:16>(v11857)
  t521 = extract<15:8>(v11857)
  t522 = extract<63:56>(v11896)
  t523 = extract<55:48>(v11896)
  t524 = extract<47:40>(v11896)
  t525 = extract<39:32>(v11896)
  t526 = extract<31:24>(v11896)
  t527 = extract<23:16>(v11896)
  t528 = extract<15:8>(v11896)
  t529 = extract<63:56>(v11961)
  t530 = extract<55:48>(v11961)
  t531 = extract<47:40>(v11961)
  t532 = extract<39:32>(v11961)
  t533 = extract<31:24>(v11961)
  t534 = extract<23:16>(v11961)
  t535 = extract<15:8>(v11961)
  t536 = extract<63:56>(v13829)
  t537 = extract<55:48>(v13829)
  t538 = extract<47:40>(v13829)
  t539 = extract<39:32>(v13829)
  t540 = extract<31:24>(v13829)
  t541 = extract<23:16>(v13829)
  t542 = extract<15:8>(v13829)
  t543 = extract<31:0>(v13947)
  t544 = (v13949 & 0x1ffffff)
  t545 = extract<31:24>(v13954)
  t546 = extract<23:16>(v13954)
  t547 = extract<15:8>(v13954)
  t548 = (v13978 & 0x1ffffff)
  t549 = extract<31:0>(v13991)
  t550 = extract<63:56>(v13991)
  t551 = extract<55:48>(v13991)
  t552 = extract<47:40>(v13991)
  t553 = extract<39:32>(v13991)
  t554 = extract<31:24>(v13991)
  t555 = extract<23:16>(v13991)
  t556 = extract<15:8>(v13991)
  t557 = (v13998 & 0x1ffffff)
  t558 = extract<31:24>(v14014)
  t559 = extract<23:16>(v14014)
  t560 = extract<15:8>(v14014)
  t561 = extract<7:0>(v14014)
  t562 = -(v13981)
  t563 = extract<31:0>((v14064 + v14001))
  t564 = (v14066 & 0x1ffffff)
  t565 = extract<63:56>(v14105)
  t566 = extract<55:48>(v14105)
  t567 = extract<47:40>(v14105)
  t568 = extract<39:32>(v14105)
  t569 = extract<31:24>(v14105)
  t570 = extract<23:16>(v14105)
  t571 = extract<15:8>(v14105)
  t572 = extract<31:0>(v14105)
  t573 = -(v14093)
  t574 = (extract<31:0>(v14172) & extract<31:0>(v14064))
  t575 = (v14174 | extract<31:0>(v14156))
  t576 = (v14182 + v14132)
  t577 = extract<63:56>(v14215)
  t578 = extract<55:48>(v14215)
  t579 = extract<47:40>(v14215)
  t580 = extract<39:32>(v14215)
  t581 = extract<31:24>(v14215)
  t582 = extract<23:16>(v14215)
  t583 = extract<15:8>(v14215)
  t584 = extract<63:56>(v16044)
  t585 = extract<55:48>(v16044)
  t586 = extract<47:40>(v16044)
  t587 = extract<39:32>(v16044)
  t588 = extract<31:24>(v16044)
  t589 = extract<23:16>(v16044)
  t590 = extract<15:8>(v16044)
  t591 = extract<63:56>(v16181)
  t592 = extract<55:48>(v16181)
  t593 = extract<47:40>(v16181)
  t594 = extract<39:32>(v16181)
  t595 = extract<31:24>(v16181)
  t596 = extract<23:16>(v16181)
  t597 = extract<15:8>(v16181)
  t598 = extract<63:56>(v16584)
  t599 = extract<55:48>(v16584)
  t600 = extract<47:40>(v16584)
  t601 = extract<39:32>(v16584)
  t602 = extract<31:24>(v16584)
  t603 = extract<23:16>(v16584)
  t604 = extract<15:8>(v16584)
  t605 = extract<63:56>(v16643)
  t606 = extract<55:48>(v16643)
  t607 = extract<47:40>(v16643)
  t608 = extract<39:32>(v16643)
  t609 = extract<31:24>(v16643)
  t610 = extract<23:16>(v16643)
  t611 = extract<15:8>(v16643)
  t612 = extract<31:0>(v16812)
  t613 = (v16814 & 0x1ffffff)
  t614 = extract<31:0>(v16859)
  t615 = (v16861 & 0x1ffffff)
  t616 = (v14014 - v16914)
  t617 = extract<31:0>(v16978)
  t618 = (v17011 + v17003)
  t619 = extract<31:0>(v17272)
  t620 = extract<63:56>(v17300)
  t621 = extract<55:48>(v17300)
  t622 = extract<47:40>(v17300)
  t623 = extract<39:32>(v17300)
  t624 = extract<31:24>(v17300)
  t625 = extract<23:16>(v17300)
  t626 = extract<15:8>(v17300)
  t627 = extract<31:0>(v17321)
  t628 = (v17328 & 0x1ffffff)
  t629 = extract<31:0>(v17266)
  t630 = (v17341 & 0x1ffffff)
  t631 = (v17352 & 0x1ffffff)
  t632 = extract<63:56>(v17392)
  t633 = extract<55:48>(v17392)
  t634 = extract<47:40>(v17392)
  t635 = extract<39:32>(v17392)
  t636 = extract<31:24>(v17392)
  t637 = extract<23:16>(v17392)
  t638 = extract<15:8>(v17392)
  t639 = (0x1ffffff & v17415)
  t640 = (v17279 >> 0xd)
  t641 = (v17545 & 0x1)
  t642 = extract<63:56>(v17563)
  t643 = extract<55:48>(v17563)
  t644 = extract<47:40>(v17563)
  t645 = extract<39:32>(v17563)
  t646 = extract<31:24>(v17563)
  t647 = extract<23:16>(v17563)
  t648 = extract<15:8>(v17563)
  t649 = extract<63:56>(v17892)
  t650 = extract<55:48>(v17892)
  t651 = extract<47:40>(v17892)
  t652 = extract<39:32>(v17892)
  t653 = extract<31:24>(v17892)
  t654 = extract<23:16>(v17892)
  t655 = extract<15:8>(v17892)
  t656 = extract<63:56>(v17905)
  t657 = extract<55:48>(v17905)
  t658 = extract<47:40>(v17905)
  t659 = extract<39:32>(v17905)
  t660 = extract<31:24>(v17905)
  t661 = extract<23:16>(v17905)
  t662 = extract<15:8>(v17905)
  t663 = extract<63:56>(v17996)
  t664 = extract<55:48>(v17996)
  t665 = extract<47:40>(v17996)
  t666 = extract<39:32>(v17996)
  t667 = extract<31:24>(v17996)
  t668 = extract<23:16>(v17996)
  t669 = extract<15:8>(v17996)
  t670 = extract<63:56>(v18009)
  t671 = extract<55:48>(v18009)
  t672 = extract<47:40>(v18009)
  t673 = extract<39:32>(v18009)
  t674 = extract<31:24>(v18009)
  t675 = extract<23:16>(v18009)
  t676 = extract<15:8>(v18009)
  t677 = extract<63:56>(v17108)
  t678 = extract<55:48>(v17108)
  t679 = extract<47:40>(v17108)
  t680 = extract<39:32>(v17108)
  t681 = extract<31:24>(v17108)
  t682 = extract<23:16>(v17108)
  t683 = extract<15:8>(v17108)
  t684 = (((0x1 ^ (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553))))) & v17587) ^ (((v17875 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v17553) ^ 0x1) & (extract<7:0>(v17563) ^ 0x1)) ^ extract<7:0>(v17553)))))
  t685 = zext<?>(v18128)
  t686 = extract<63:56>(v18176)
  t687 = extract<55:48>(v18176)
  t688 = extract<47:40>(v18176)
  t689 = extract<39:32>(v18176)
  t690 = extract<31:24>(v18176)
  t691 = extract<23:16>(v18176)
  t692 = extract<15:8>(v18176)
  t693 = extract<63:56>(v18324)
  t694 = extract<55:48>(v18324)
  t695 = extract<47:40>(v18324)
  t696 = extract<39:32>(v18324)
  t697 = extract<31:24>(v18324)
  t698 = extract<23:16>(v18324)
  t699 = extract<15:8>(v18324)
  t700 = extract<63:56>(v18741)
  t701 = extract<55:48>(v18741)
  t702 = extract<47:40>(v18741)
  t703 = extract<39:32>(v18741)
  t704 = extract<31:24>(v18741)
  t705 = extract<23:16>(v18741)
  t706 = extract<15:8>(v18741)
  t707 = extract<63:56>(v19092)
  t708 = extract<55:48>(v19092)
  t709 = extract<47:40>(v19092)
  t710 = extract<39:32>(v19092)
  t711 = extract<31:24>(v19092)
  t712 = extract<23:16>(v19092)
  t713 = extract<15:8>(v19092)
  t714 = extract<63:56>(v19675)
  t715 = extract<55:48>(v19675)
  t716 = extract<47:40>(v19675)
  t717 = extract<39:32>(v19675)
  t718 = extract<31:24>(v19675)
  t719 = extract<23:16>(v19675)
  t720 = extract<15:8>(v19675)
  t721 = extract<63:56>(v19899)
  t722 = extract<55:48>(v19899)
  t723 = extract<47:40>(v19899)
  t724 = extract<39:32>(v19899)
  t725 = extract<31:24>(v19899)
  t726 = extract<23:16>(v19899)
  t727 = extract<15:8>(v19899)
  t728 = extract<63:56>(v19912)
  t729 = extract<55:48>(v19912)
  t730 = extract<47:40>(v19912)
  t731 = extract<39:32>(v19912)
  t732 = extract<31:24>(v19912)
  t733 = extract<23:16>(v19912)
  t734 = extract<15:8>(v19912)
  t735 = extract<63:56>(v19938)
  t736 = extract<55:48>(v19938)
  t737 = extract<47:40>(v19938)
  t738 = extract<39:32>(v19938)
  t739 = extract<31:24>(v19938)
  t740 = extract<23:16>(v19938)
  t741 = extract<15:8>(v19938)
  t742 = extract<63:56>(v19951)
  t743 = extract<55:48>(v19951)
  t744 = extract<47:40>(v19951)
  t745 = extract<39:32>(v19951)
  t746 = extract<31:24>(v19951)
  t747 = extract<23:16>(v19951)
  t748 = extract<15:8>(v19951)
  t749 = extract<63:56>(v19964)
  t750 = extract<55:48>(v19964)
  t751 = extract<47:40>(v19964)
  t752 = extract<39:32>(v19964)
  t753 = extract<31:24>(v19964)
  t754 = extract<23:16>(v19964)
  t755 = extract<15:8>(v19964)
  t756 = extract<63:56>(v19977)
  t757 = extract<55:48>(v19977)
  t758 = extract<47:40>(v19977)
  t759 = extract<39:32>(v19977)
  t760 = extract<31:24>(v19977)
  t761 = extract<23:16>(v19977)
  t762 = extract<15:8>(v19977)
  t763 = extract<63:56>(v19990)
  t764 = extract<55:48>(v19990)
  t765 = extract<47:40>(v19990)
  t766 = extract<39:32>(v19990)
  t767 = extract<31:24>(v19990)
  t768 = extract<23:16>(v19990)
  t769 = extract<15:8>(v19990)
  t770 = -(extract<31:0>(v22236))
  t771 = extract<31:0>(v22236)
  t772 = -(v22247)
  t773 = (v22238 & 0xffffff)
  t774 = (v22250 & 0xffffff)
  t775 = -(v22259)
  t776 = (extract<31:0>(v22302) + extract<31:0>(v22323))
  t777 = -(v22342)
  t778 = (v22351 + extract<31:0>(v22340))
  t779 = (0xffffff & v22360)
  t780 = (v22393 & 0xffffff)
  t781 = (extract<31:0>(v22456) & extract<31:0>(v22323))
  t782 = (v22458 | extract<31:0>(v22454))
  t783 = -(v22369)
  t784 = extract<31:0>(v22340)
  t785 = (v22491 - v22342)
  t786 = (v22494 & 0xffffff)
  t787 = (extract<31:0>(v22517) & extract<31:0>(v22340))
  t788 = (v22519 | extract<31:0>(v22489))
  t789 = (v22466 + extract<31:0>(v22409))
  t790 = (v22535 * 0xf04a7b4f)
  t791 = (v22544 + v22527)
  t792 = (v22691 - v22698)
  t793 = extract<31:0>(v22735)
  t794 = (v22798 - v22805)
  t795 = ((v22820 == 1) ? 0x1 : 0x0)
  t796 = extract<31:0>(v22835)
  t797 = (v22902 - v22909)
  t798 = ((v22924 == 1) ? 0x1 : 0x0)
  t799 = extract<31:0>(v22941)
  t800 = (((v22820 == 1) ? 0x1 : 0x0) & ((v22720 == 1) ? 0x1 : 0x0))
  t801 = zext<?>(v22950)
  t802 = (v22951 & extract<31:0>(v22941))
  t803 = extract<63:56>(v22962)
  t804 = extract<55:48>(v22962)
  t805 = extract<47:40>(v22962)
  t806 = extract<39:32>(v22962)
  t807 = extract<31:24>(v22954)
  t808 = extract<23:16>(v22954)
  t809 = extract<15:8>(v22954)
  t810 = extract<63:56>(v23035)
  t811 = extract<55:48>(v23035)
  t812 = extract<47:40>(v23035)
  t813 = extract<39:32>(v23035)
  t814 = extract<31:24>(v23035)
  t815 = extract<23:16>(v23035)
  t816 = extract<15:8>(v23035)
  t817 = extract<63:56>(v23107)
  t818 = extract<55:48>(v23107)
  t819 = extract<47:40>(v23107)
  t820 = extract<39:32>(v23107)
  t821 = extract<31:24>(v23107)
  t822 = extract<23:16>(v23107)
  t823 = extract<15:8>(v23107)
  t824 = extract<63:56>(v23207)
  t825 = extract<55:48>(v23207)
  t826 = extract<47:40>(v23207)
  t827 = extract<39:32>(v23207)
  t828 = extract<31:24>(v23207)
  t829 = extract<23:16>(v23207)
  t830 = extract<15:8>(v23207)
  t831 = extract<63:56>(v23252)
  t832 = extract<55:48>(v23252)
  t833 = extract<47:40>(v23252)
  t834 = extract<39:32>(v23252)
  t835 = extract<31:24>(v23252)
  t836 = extract<23:16>(v23252)
  t837 = extract<15:8>(v23252)
  t838 = extract<31:0>(v23270)
  t839 = extract<63:56>(v23342)
  t840 = extract<55:48>(v23342)
  t841 = extract<47:40>(v23342)
  t842 = extract<39:32>(v23342)
  t843 = extract<31:24>(v23342)
  t844 = extract<23:16>(v23342)
  t845 = extract<15:8>(v23342)
  t846 = ((v23347 == 1) ? 0x1 : 0x0)
  t847 = extract<31:0>(v23360)
  t848 = ((v23448 == 1) ? 0x1 : 0x0)
  t849 = extract<31:0>(v23450)
  t850 = extract<63:56>(v23510)
  t851 = extract<55:48>(v23510)
  t852 = extract<47:40>(v23510)
  t853 = extract<39:32>(v23510)
  t854 = extract<31:24>(v23510)
  t855 = extract<23:16>(v23510)
  t856 = extract<15:8>(v23510)
  t857 = (((v23347 == 1) ? 0x1 : 0x0) & ((v23257 == 1) ? 0x1 : 0x0))
  t858 = zext<?>(v23619)
  t859 = (v23620 & extract<31:0>(v23450))
  t860 = extract<63:56>(v23624)
  t861 = extract<55:48>(v23624)
  t862 = extract<47:40>(v23624)
  t863 = extract<39:32>(v23624)
  t864 = extract<31:24>(v23623)
  t865 = extract<23:16>(v23623)
  t866 = extract<15:8>(v23623)
  t867 = (v23830 - v23837)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812ba3e9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18074bc5e: mov rbp, rsp
    rbp = v2770;

    // 0x18074bc68: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18074bc6d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18074bc79: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18074bca4: mov r13, rdx
    r13 = v2840;

    // 0x18074bcab: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18074bcd2: sub rax, r8
    rax = t1;

    // 0x18074bcd5: add rax, rcx
    rax = t2;

    // 0x18074bce2: add r8, rax
    r8 = t3;

    // 0x18074bcff: mov r11, rcx
    r11 = v2927;

    // 0x18074bd24: mov rdi, rcx
    rdi = v2970;

    // 0x18074bd27: mov rax, rcx
    rax = v2970;

    // 0x18074bd3e: mov r10, rcx
    r10 = v3001;

    // 0x18074bd41: mov rbx, rcx
    rbx = v3001;

    // 0x18074bd44: xor r10, r9
    r10 = v3003;

    // 0x18074bd4b: mov rcx, r10
    rcx = v3016;

    // 0x18074bd52: mov rsi, r10
    rsi = v3016;

    // 0x18074bd7a: mov r9, rbx
    r9 = v3007;

    // 0x18074bd7d: xor r9, rdi
    r9 = v3066;

    // 0x18074bd84: mov rcx, r9
    rcx = v3077;

    // 0x18074bd8b: mov r10, r9
    r10 = v3077;

    // 0x18074bd9f: mov r14, r10
    r14 = v3113;

    // 0x18074bdac: mov r9, rbx
    r9 = v3007;

    // 0x18074bdb6: xor r9, rdi
    r9 = v3126;

    // 0x18074bdbd: mov rcx, r9
    rcx = v3148;

    // 0x18074bdc4: mov r10, r9
    r10 = v3148;

    // 0x18074bdfd: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18074be05: xor rsi, r11
    rsi = t4;

    // 0x18074be11: or rdi, rcx
    rdi = v3179;

    // 0x18074be22: mov r9, rbx
    r9 = v3007;

    // 0x18074be25: xor r9, rdi
    r9 = v3264;

    // 0x18074be2c: mov rcx, r9
    rcx = v3275;

    // 0x18074be33: mov r10, r9
    r10 = v3275;

    // 0x18074be6f: mov rcx, rax
    rcx = v2980;

    // 0x18074be89: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18074be94: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18074bea0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18074beac: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18074beb8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18074bec7: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18074bed6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18074befa: mov r10, rax
    r10 = v3476;

    // 0x18074befd: xor r10, r9
    r10 = v3478;

    // 0x18074bf04: mov rcx, r10
    rcx = v3489;

    // 0x18074bf0b: mov r8, r10
    r8 = v3489;

    // 0x18074bf22: mov rbx, rax
    rbx = v3476;

    // 0x18074bf25: xor rbx, r11
    rbx = v3525;

    // 0x18074bf2c: mov rcx, rbx
    rcx = v3536;

    // 0x18074bf33: mov r10, rbx
    r10 = v3536;

    // 0x18074bf55: mov r11, rax
    r11 = v3476;

    // 0x18074bf58: xor r11, r9
    r11 = v3587;

    // 0x18074bf5f: mov rcx, r11
    rcx = v3598;

    // 0x18074bf66: mov rbx, r11
    rbx = v3598;

    // 0x18074bfa1: mov r11, rax
    r11 = v3476;

    // 0x18074bfa4: xor r11, r10
    r11 = v3670;

    // 0x18074bfab: mov rcx, r11
    rcx = v3681;

    // 0x18074bfb2: mov rbx, r11
    rbx = v3681;

    // 0x18074bfd3: imul rdx, r13
    rdx = v3047;

    // 0x18074bfde: mov r8, rax
    r8 = v3476;

    // 0x18074bfe5: mov r9, rax
    r9 = v3476;

    // 0x18074c081: imul rsi, rcx
    rsi = v3364;

    // 0x18074c088: mov r11, qword ptr [rbp - 0x28]
    r11 = v2794;

    // 0x18074c092: mov r9, qword ptr [rbp - 0x40]
    r9 = v2840;

    // 0x18074c09a: add r15, r10
    r15 = v4063;

    // 0x18074c0b5: mov r8, qword ptr [rbp - 0x18]
    r8 = v2807;

    // 0x18074c0c9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2970;

    // 0x18074c0d1: mov r15, r13
    r15 = v3336;

    // 0x18074c0d4: imul rdx, r13
    rdx = v4112;

    // 0x18074c0df: mov r13, r11
    r13 = v4053;

    // 0x18074c0f5: mov r10, r9
    r10 = v4071;

    // 0x18074c0f8: add rax, rcx
    rax = v4156;

    // 0x18074c116: mov r9, rdi
    r9 = v4110;

    // 0x18074c129: mov rdx, rsi
    rdx = v4124;

    // 0x18074c12c: mov r11, rsi
    r11 = v4124;

    // 0x18074c149: mov r14, r13
    r14 = v4122;

    // 0x18074c14f: mov rcx, r15
    rcx = v4114;

    // 0x18074c159: imul rcx, r9
    rcx = v4212;

    // 0x18074c15d: mov r13, rdx
    r13 = v4243;

    // 0x18074c178: mov rdi, rcx
    rdi = v4310;

    // 0x18074c17b: mov r10, rcx
    r10 = v4310;

    // 0x18074c17e: xor rdi, rsi
    rdi = v4312;

    // 0x18074c185: mov rcx, rdi
    rcx = v4325;

    // 0x18074c18c: mov rdx, rdi
    rdx = v4325;

    // 0x18074c1a3: mov r8, r10
    r8 = v4316;

    // 0x18074c1a6: xor r8, rdi
    r8 = v4361;

    // 0x18074c1ad: mov rcx, r8
    rcx = v4372;

    // 0x18074c1b4: mov rbx, r8
    rbx = v4372;

    // 0x18074c1ec: mov rdi, r10
    rdi = v4316;

    // 0x18074c1f3: xor rdi, rdx
    rdi = v4452;

    // 0x18074c1fa: mov rcx, rdi
    rcx = v4474;

    // 0x18074c201: mov r8, rdi
    r8 = v4474;

    // 0x18074c234: or rcx, rsi
    rcx = v4432;

    // 0x18074c244: mov rdi, r10
    rdi = v4316;

    // 0x18074c247: xor rdi, rsi
    rdi = v4577;

    // 0x18074c24e: mov rcx, rdi
    rcx = v4588;

    // 0x18074c255: mov r8, rdi
    r8 = v4588;

    // 0x18074c294: imul r9, rcx
    r9 = v4212;

    // 0x18074c298: mov rdx, rcx
    rdx = v4687;

    // 0x18074c29b: mov rdi, r13
    rdi = v4288;

    // 0x18074c2b5: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x18074c2c9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2970;

    // 0x18074c2d1: imul rcx, rdx
    rcx = v4752;

    // 0x18074c2e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2840;

    // 0x18074c2e9: add rsi, rax
    rsi = v4782;

    // 0x18074c326: mov rax, r8
    rax = v4750;

    // 0x18074c330: imul rdx, rax
    rdx = v4873;

    // 0x18074c338: mov r9, r12
    r9 = v4087;

    // 0x18074c35b: mov rdx, r12
    rdx = v4087;

    // 0x18074c37d: mov rsi, rdx
    rsi = v4990;

    // 0x18074c387: mov rsi, r12
    rsi = v4087;

    // 0x18074c3c9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3476;

    // 0x18074c3d0: mov rsi, rcx
    rsi = v5102;

    // 0x18074c402: mov r8, rax
    r8 = v5159;

    // 0x18074c41a: mov rax, rcx
    rax = v5102;

    // 0x18074c43f: mov rax, rcx
    rax = v5102;

    // 0x18074c468: mov rax, rsi
    rax = v5128;

    // 0x18074c472: mov r9, rcx
    r9 = v5366;

    // 0x18074c530: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5327;

    // 0x18074c554: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5117;

    // 0x18074c5b1: mov r14, qword ptr [rbp - 0x128]
    r14 = v5517;

    // 0x18074c614: mov r11, qword ptr [rbp - 0x138]
    r11 = v5623;

    // 0x18074c632: mov rax, qword ptr [rbp - 0x98]
    rax = v4710;

    // 0x18074c639: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4815;

    // 0x18074c67d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5137;

    // 0x18074c687: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5208;

    // 0x18074c68e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5166;

    // 0x18074c695: mov r8, qword ptr [rbp - 0x140]
    r8 = v5362;

    // 0x18074c6c0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5285;

    // 0x18074c6ce: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5327;

    // 0x18074c6d5: mov r10, qword ptr [rbp - 0x20]
    r10 = v5117;

    // 0x18074c717: mov rdi, rsi
    rdi = v6442;

    // 0x18074c776: or r15, r13
    r15 = v6609;

    // 0x18074c78a: or rdx, r11
    rdx = v6632;

    // 0x18074c797: mov r9, rdx
    r9 = v6639;

    // 0x18074c79a: xor r9, r8
    r9 = v6646;

    // 0x18074c7a1: mov rcx, r9
    rcx = v6657;

    // 0x18074c7a8: mov rdi, r9
    rdi = v6657;

    // 0x18074c7af: shr rdi, cl
    rdi = v6672;

    // 0x18074c7bc: mov r11, rdx
    r11 = v6639;

    // 0x18074c7bf: xor r11, r10
    r11 = v6686;

    // 0x18074c7c6: mov rcx, r11
    rcx = v6697;

    // 0x18074c7cd: mov rsi, r11
    rsi = v6697;

    // 0x18074c7ff: mov r9, rdx
    r9 = v6639;

    // 0x18074c802: xor r9, rdi
    r9 = v6764;

    // 0x18074c809: mov rcx, r9
    rcx = v6775;

    // 0x18074c810: mov r10, r9
    r10 = v6775;

    // 0x18074c83e: xor rdx, r8
    rdx = v6838;

    // 0x18074c845: mov rcx, rdx
    rcx = v6847;

    // 0x18074c84c: mov r9, rdx
    r9 = v6847;

    // 0x18074c88c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4852;

    // 0x18074c893: mov r12, rdx
    r12 = v6954;

    // 0x18074c896: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2794;

    // 0x18074c8a4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4892;

    // 0x18074c8c2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4439;

    // 0x18074c8c6: or rdi, qword ptr [rbp - 0x58]
    rdi = v4652;

    // 0x18074c8ca: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4114;

    // 0x18074c8d1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4548;

    // 0x18074c8d8: or rcx, rbx
    rcx = v7021;

    // 0x18074c8db: or rcx, rdi
    rcx = v7025;

    // 0x18074c8de: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4873;

    // 0x18074c8f4: mov r13, rdx
    r13 = v7070;

    // 0x18074c92a: mov r10, qword ptr [rbp - 0x60]
    r10 = v4316;

    // 0x18074c92e: mov rdx, r10
    rdx = v7131;

    // 0x18074c931: xor rdx, rax
    rdx = v7129;

    // 0x18074c938: mov rcx, rdx
    rcx = v7142;

    // 0x18074c93f: mov rsi, rdx
    rsi = v7142;

    // 0x18074c96b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3007;

    // 0x18074c972: xor rdx, rax
    rdx = v7199;

    // 0x18074c979: mov rcx, rdx
    rcx = v7210;

    // 0x18074c980: mov rsi, rdx
    rsi = v7210;

    // 0x18074c9a4: mov rax, rsi
    rax = v7250;

    // 0x18074c9a7: sub rax, rdi
    rax = v7272;

    // 0x18074c9aa: mov r14, rdi
    r14 = v7268;

    // 0x18074c9c4: mov rsi, r10
    rsi = v7131;

    // 0x18074c9c7: mov rdx, r10
    rdx = v7131;

    // 0x18074c9ca: xor rdx, r8
    rdx = v7294;

    // 0x18074c9d1: mov rcx, rdx
    rcx = v7307;

    // 0x18074c9d8: mov rax, rdx
    rax = v7307;

    // 0x18074c9ec: mov r11, rsi
    r11 = v7296;

    // 0x18074c9ef: xor r11, r10
    r11 = v7336;

    // 0x18074c9f6: mov rcx, r11
    rcx = v7347;

    // 0x18074c9fd: mov rdi, r11
    rdi = v7347;

    // 0x18074ca2f: mov rdx, rsi
    rdx = v7296;

    // 0x18074ca32: xor rdx, rax
    rdx = v7414;

    // 0x18074ca39: mov rcx, rdx
    rcx = v7425;

    // 0x18074ca40: mov r10, rdx
    r10 = v7425;

    // 0x18074ca61: mov r15, qword ptr [rbp - 0x40]
    r15 = v2840;

    // 0x18074ca78: mov rax, r14
    rax = v7282;

    // 0x18074ca7e: mov r13, rax
    r13 = v7515;

    // 0x18074ca85: imul r9, rbx
    r9 = v7286;

    // 0x18074ca9b: mov r8, rsi
    r8 = v7296;

    // 0x18074ca9e: xor r8, rdx
    r8 = v7556;

    // 0x18074caa5: mov rcx, r8
    rcx = v7567;

    // 0x18074caac: mov r10, r8
    r10 = v7567;

    // 0x18074cad7: mov rbx, rcx
    rbx = v7628;

    // 0x18074cae8: mov rdx, rsi
    rdx = v7296;

    // 0x18074caeb: xor rdx, rax
    rdx = v7648;

    // 0x18074caf2: mov rcx, rdx
    rcx = v7659;

    // 0x18074caf9: mov rsi, rdx
    rsi = v7659;

    // 0x18074cb0d: sub rsi, r14
    rsi = v7699;

    // 0x18074cb17: mov rax, rsi
    rax = v7706;

    // 0x18074cb34: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3476;

    // 0x18074cb3b: mov rdx, r10
    rdx = v7747;

    // 0x18074cb3e: xor rdx, rdi
    rdx = v7745;

    // 0x18074cb45: mov rcx, rdx
    rcx = v7758;

    // 0x18074cb4c: mov rax, rdx
    rax = v7758;

    // 0x18074cb63: mov r14, r10
    r14 = v7747;

    // 0x18074cb66: xor r14, rdx
    r14 = v7794;

    // 0x18074cb6d: mov rcx, r14
    rcx = v7805;

    // 0x18074cb74: mov r8, r14
    r8 = v7805;

    // 0x18074cb96: mov rdi, r10
    rdi = v7747;

    // 0x18074cb99: xor rdi, rdx
    rdi = v7856;

    // 0x18074cba0: mov rcx, rdi
    rcx = v7867;

    // 0x18074cba7: mov r14, rdi
    r14 = v7867;

    // 0x18074cbd9: mov rsi, r13
    rsi = v7523;

    // 0x18074cbdf: sub rsi, r11
    rsi = v7938;

    // 0x18074cbef: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x18074cc09: or rax, r14
    rax = v7966;

    // 0x18074cc24: mov rdx, r10
    rdx = v7747;

    // 0x18074cc27: xor rdx, rdi
    rdx = v8037;

    // 0x18074cc2e: mov rcx, rdx
    rcx = v8048;

    // 0x18074cc35: mov rax, rdx
    rax = v8048;

    // 0x18074cc49: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4796;

    // 0x18074cc71: mov rax, qword ptr [rbp - 0x38]
    rax = v7051;

    // 0x18074cc81: mov r14, rdx
    r14 = v8150;

    // 0x18074cc8e: xor r10, rax
    r10 = v8159;

    // 0x18074cc95: mov rcx, r10
    rcx = v8168;

    // 0x18074cc9c: mov rdx, r10
    rdx = v8168;

    // 0x18074ccbd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4028;

    // 0x18074ccc4: sub rsi, r13
    rsi = v7946;

    // 0x18074ccce: mov r12, r14
    r12 = v8157;

    // 0x18074ccd1: sub rsi, rcx
    rsi = v8234;

    // 0x18074cce1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3383;

    // 0x18074cce8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7282;

    // 0x18074ccec: add rdx, rsi
    rdx = v8274;

    // 0x18074ccf6: add r9, r11
    r9 = v8297;

    // 0x18074ccf9: add r9, r13
    r9 = v8305;

    // 0x18074ccfc: add r9, rcx
    r9 = v8313;

    // 0x18074cd13: mov r8, rdx
    r8 = v8339;

    // 0x18074cd1a: add r11, rax
    r11 = v8331;

    // 0x18074cd26: mov r14, rdi
    r14 = v8144;

    // 0x18074cd58: mov r10, r9
    r10 = v8468;

    // 0x18074cd5f: or rax, r10
    rax = v8478;

    // 0x18074cd9e: mov r15, qword ptr [rbp - 0x170]
    r15 = v3396;

    // 0x18074cda5: sub rax, r15
    rax = t5;

    // 0x18074cda8: add rax, rdx
    rax = v8582;

    // 0x18074cdb0: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4087;

    // 0x18074cde5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7080;

    // 0x18074cdec: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7487;

    // 0x18074cdf3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7110;

    // 0x18074ce00: mov r9, rcx
    r9 = v8714;

    // 0x18074ce07: or rdx, r9
    rdx = v8724;

    // 0x18074ce0a: mov r9, qword ptr [rbp - 0x168]
    r9 = v4953;

    // 0x18074ce41: mov r9, r13
    r9 = v8571;

    // 0x18074ce44: mov rsi, r15
    rsi = v8580;

    // 0x18074ce47: sub rdx, r15
    rdx = t5;

    // 0x18074ce4a: add rdx, rcx
    rdx = v8835;

    // 0x18074ce4d: sub rdx, rax
    rdx = v8843;

    // 0x18074ce50: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7993;

    // 0x18074ce58: add rdx, rax
    rdx = v8598;

    // 0x18074ce5b: add rsi, rdx
    rsi = v8833;

    // 0x18074ce5e: mov rax, r8
    rax = v8345;

    // 0x18074ce61: mov r8, r12
    r8 = v8254;

    // 0x18074ce6b: or rax, r12
    rax = v8254;

    // 0x18074ce75: add rdx, rsi
    rdx = v8873;

    // 0x18074ce78: mov r15, qword ptr [rbp - 0x160]
    r15 = v2673;

    // 0x18074ce86: mov r13, qword ptr [rbp - 0x18]
    r13 = v2807;

    // 0x18074ce8f: mov dl, byte ptr [rbp - 1]
    rdx = t6;

    // 0x18074ce9d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3230;

    // 0x18074cea4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3422;

    // 0x18074ceab: sub rsi, rdx
    rsi = t7;

    // 0x18074ceb6: mov rcx, r10
    rcx = v8994;

    // 0x18074ceb9: or rcx, rax
    rcx = v9001;

    // 0x18074cebc: imul rcx, rsi
    rcx = v8984;

    // 0x18074cec0: add rcx, rdx
    rcx = t8;

    // 0x18074cec7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6344;

    // 0x18074cecb: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6405;

    // 0x18074cee6: mov r11, qword ptr [rbp - 0x78]
    r11 = v6478;

    // 0x18074ceed: mov rsi, r11
    rsi = v9081;

    // 0x18074cef4: or rcx, rsi
    rcx = v9055;

    // 0x18074cf13: mov r9, qword ptr [rbp - 0x180]
    r9 = v3435;

    // 0x18074cf1a: sub rcx, r9
    rcx = t9;

    // 0x18074cf1d: add rcx, rdx
    rcx = v9147;

    // 0x18074cf20: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6531;

    // 0x18074cf2b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6442;

    // 0x18074cf32: or rsi, rdx
    rsi = v9172;

    // 0x18074cf4a: sub rdx, r9
    rdx = t10;

    // 0x18074cf4d: add rdx, rsi
    rdx = v9199;

    // 0x18074cf50: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7966;

    // 0x18074cf58: sub rdx, rcx
    rdx = v9207;

    // 0x18074cf5f: add rdx, rcx
    rdx = v9217;

    // 0x18074cf62: mov r12, qword ptr [rbp - 0x30]
    r12 = v7110;

    // 0x18074cf66: sub r12, r14
    r12 = v9241;

    // 0x18074cf71: add r9, rdx
    r9 = v9145;

    // 0x18074cf7b: mov rsi, r13
    rsi = v8947;

    // 0x18074cf82: add r12, r14
    r12 = v8379;

    // 0x18074cf8a: add rdx, r9
    rdx = v9255;

    // 0x18074cf94: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3448;

    // 0x18074cf9b: sub r14, rdx
    r14 = t11;

    // 0x18074cfa2: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4087;

    // 0x18074cfac: sub rsi, rdx
    rsi = t11;

    // 0x18074cfaf: sub rsi, r14
    rsi = v9343;

    // 0x18074cfb6: add rsi, r14
    rsi = v9330;

    // 0x18074cfb9: add rdx, rsi
    rdx = v9320;

    // 0x18074cfc3: add rsi, rdx
    rsi = v9371;

    // 0x18074cfcd: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v2855;

    // 0x18074cfd6: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3461;

    // 0x18074cfdd: sub rdx, rcx
    rdx = v9414;

    // 0x18074cfe0: or r10, r8
    r10 = v8994;

    // 0x18074cfe3: imul r10, rdx
    r10 = v9416;

    // 0x18074cff5: add rcx, r10
    rcx = v9431;

    // 0x18074cff8: sub rdx, r10
    rdx = t12;

    // 0x18074cffb: mov r8, qword ptr [rbp - 0x50]
    r8 = v8339;

    // 0x18074d003: add rdx, rcx
    rdx = v9441;

    // 0x18074d017: mov r10, qword ptr [rbp - 0x118]
    r10 = v3007;

    // 0x18074d01e: mov rdi, r10
    rdi = v9484;

    // 0x18074d021: xor rdi, rdx
    rdi = v9482;

    // 0x18074d028: mov rcx, rdi
    rcx = v9495;

    // 0x18074d02f: mov rsi, rdi
    rsi = v9495;

    // 0x18074d046: xor r10, rdi
    r10 = v9531;

    // 0x18074d04d: mov rcx, r10
    rcx = v9540;

    // 0x18074d054: mov r9, r10
    r9 = v9540;

    // 0x18074d079: mov r14, qword ptr [rbp - 0x120]
    r14 = v3383;

    // 0x18074d083: sub rcx, qword ptr [rbp - 0x10]
    rcx = v9602;

    // 0x18074d09e: mov r10, rbx
    r10 = v9410;

    // 0x18074d0a5: sub r10, r12
    r10 = v9630;

    // 0x18074d0a8: mov r9, qword ptr [rbp - 0x100]
    r9 = v4114;

    // 0x18074d0af: imul rdx, r9
    rdx = v9620;

    // 0x18074d0bd: imul rcx, r9
    rcx = v9650;

    // 0x18074d0cb: imul rsi, r9
    rsi = v9656;

    // 0x18074d0d3: sub rdi, r12
    rdi = v9632;

    // 0x18074d0d6: sub rdi, r9
    rdi = v9666;

    // 0x18074d0d9: mov r11, qword ptr [rbp - 0x68]
    r11 = v7628;

    // 0x18074d0e1: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v2927;

    // 0x18074d0e8: sub rbx, r12
    rbx = v9688;

    // 0x18074d0eb: sub rbx, r9
    rbx = v9690;

    // 0x18074d0ee: sub rbx, rdi
    rbx = v9698;

    // 0x18074d0f1: add rdi, r9
    rdi = v9662;

    // 0x18074d0f4: mov r13, qword ptr [rbp - 0x60]
    r13 = v8006;

    // 0x18074d0fc: sub r10, rdi
    r10 = v9636;

    // 0x18074d0ff: sub r10, rbx
    r10 = v9728;

    // 0x18074d106: add rdi, r12
    rdi = v9284;

    // 0x18074d109: add rdi, rbx
    rdi = v9724;

    // 0x18074d10c: add rdi, r10
    rdi = v9744;

    // 0x18074d116: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7706;

    // 0x18074d131: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7515;

    // 0x18074d138: sub rdi, rax
    rdi = v9809;

    // 0x18074d13b: mov r9, rdi
    r9 = v9817;

    // 0x18074d14f: add rdx, rax
    rdx = v9837;

    // 0x18074d163: add rax, rdi
    rax = v9855;

    // 0x18074d16d: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3409;

    // 0x18074d174: mov rdx, r14
    rdx = v9600;

    // 0x18074d1a3: sub rsi, rax
    rsi = v9658;

    // 0x18074d1b7: sub rsi, rdx
    rsi = v9941;

    // 0x18074d1cf: sub rsi, rdi
    rsi = v9963;

    // 0x18074d1e6: add rcx, rax
    rcx = v10007;

    // 0x18074d1e9: add rcx, rdx
    rcx = v10015;

    // 0x18074d1ec: add rcx, rdi
    rcx = v10023;

    // 0x18074d1ef: add rcx, r9
    rcx = v10031;

    // 0x18074d203: mov r12, r15
    r12 = v8923;

    // 0x18074d20d: pop rbp
    rbp = v2057;

    // 0x1803db27d: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v9908;

    // 0x1803db285: mov rax, qword ptr [r12 + 0x198]
    rax = v9867;

    // 0x180058cdf: mov rax, qword ptr [r12]
    rax = v8358;

    // 0x18111c865: mov rbp, rsp
    rbp = v10162;

    // 0x18111c86f: mov rax, qword ptr [r12 + 0x198]
    rax = v10083;

    // 0x18111c87b: mov r15, rax
    r15 = v10184;

    // 0x18111c89b: or r15, rdx
    r15 = v10199;

    // 0x18111c8af: mov r8, rax
    r8 = v10184;

    // 0x18111c8b2: xor r8, rdi
    r8 = v10238;

    // 0x18111c8b9: mov rcx, r8
    rcx = v10249;

    // 0x18111c8c0: mov rsi, r8
    rsi = v10249;

    // 0x18111c8de: mov r9, rax
    r9 = v10184;

    // 0x18111c8e1: xor r9, r8
    r9 = v10297;

    // 0x18111c8e8: mov rcx, r9
    rcx = v10308;

    // 0x18111c8ef: mov rdi, r9
    rdi = v10308;

    // 0x18111c91a: mov r9, rax
    r9 = v10184;

    // 0x18111c91d: xor r9, rsi
    r9 = v10364;

    // 0x18111c924: mov rcx, r9
    rcx = v10375;

    // 0x18111c92b: mov r10, r9
    r10 = v10375;

    // 0x18111c94e: or rcx, r8
    rcx = v10357;

    // 0x18111c95e: mov r8, rax
    r8 = v10184;

    // 0x18111c961: xor r8, rsi
    r8 = v10447;

    // 0x18111c968: mov rcx, r8
    rcx = v10458;

    // 0x18111c96f: mov r9, r8
    r9 = v10458;

    // 0x18111c998: imul rdx, rsi
    rdx = v10278;

    // 0x18111c99c: mov r9, rdx
    r9 = v10531;

    // 0x18111c9a3: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v10123;

    // 0x18111c9e3: mov r11, rax
    r11 = v10184;

    // 0x18111c9e6: xor r11, r10
    r11 = v10610;

    // 0x18111c9ed: mov rcx, r11
    rcx = v10621;

    // 0x18111c9f4: mov r8, r11
    r8 = v10621;

    // 0x18111ca12: mov r11, rax
    r11 = v10184;

    // 0x18111ca15: mov rdx, rax
    rdx = v10184;

    // 0x18111ca18: xor r11, rdi
    r11 = v10668;

    // 0x18111ca1f: mov rcx, r11
    rcx = v10681;

    // 0x18111ca26: mov r10, r11
    r10 = v10681;

    // 0x18111ca2d: shr r10, cl
    r10 = v10696;

    // 0x18111ca4e: mov r11, rdx
    r11 = v10672;

    // 0x18111ca51: xor r11, r8
    r11 = v10731;

    // 0x18111ca58: mov rcx, r11
    rcx = v10742;

    // 0x18111ca5f: mov rdi, r11
    rdi = v10742;

    // 0x18111ca8a: mov r11, rdx
    r11 = v10672;

    // 0x18111ca8d: mov rbx, rdx
    rbx = v10672;

    // 0x18111ca97: xor r11, rcx
    r11 = v10798;

    // 0x18111ca9e: mov rdx, rcx
    rdx = v10798;

    // 0x18111caa1: mov rcx, r11
    rcx = v10822;

    // 0x18111caa8: mov r10, r11
    r10 = v10822;

    // 0x18111cac6: xor rbx, r11
    rbx = v10871;

    // 0x18111cacd: mov rcx, rbx
    rcx = v10880;

    // 0x18111cad4: mov r14, rbx
    r14 = v10880;

    // 0x18111cb1a: mov r11, qword ptr [rbp - 0x30]
    r11 = v10548;

    // 0x18111cb3a: mov rdx, rcx
    rdx = v11015;

    // 0x18111cb5e: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x18111cb66: mov r8, r9
    r8 = v11054;

    // 0x18111cbc4: mov rcx, qword ptr [r12]
    rcx = v10102;

    // 0x18111cbc8: add rcx, rax
    rcx = v11162;

    // 0x18111cbf2: add rsi, qword ptr [r12 + 0xb8]
    rsi = t13;

    // 0x18111cc0f: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18111cc1b: mov rax, qword ptr [r12 + 0x170]
    rax = v9764;

    // 0x18111cc27: mov rsi, rax
    rsi = v11264;

    // 0x18111cc35: mov rcx, r8
    rcx = v11128;

    // 0x18111cc3c: mov rdx, rcx
    rdx = v11299;

    // 0x18111cc3f: mov r13, rcx
    r13 = v11299;

    // 0x18111cc4f: mov r8, rax
    r8 = v11264;

    // 0x18111cc68: mov r14, r13
    r14 = v11305;

    // 0x18111ccd8: mov r14, rsi
    r14 = v11514;

    // 0x18111cce2: mov rcx, r14
    rcx = v11532;

    // 0x18111cce9: mov r10, r14
    r10 = v11532;

    // 0x18111ccf3: mov rax, qword ptr [rbp - 0x40]
    rax = v10531;

    // 0x18111cd0a: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x18111cd13: mov rcx, qword ptr [r12 + 0x38]
    rcx = v8915;

    // 0x18111cd67: mov rcx, qword ptr [r12 + 0x78]
    rcx = v9014;

    // 0x18111cd73: mov rcx, qword ptr [r12 + 0x80]
    rcx = v9301;

    // 0x18111cda0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18111cdcd: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v9391;

    // 0x18111cdfa: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9463;

    // 0x18111ce27: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18111ce51: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x18111ce9c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18111cebf: mov rdx, rsi
    rdx = v11514;

    // 0x18111cec9: mov rcx, rdx
    rcx = v12003;

    // 0x18111ced0: mov rdi, rdx
    rdi = v12003;

    // 0x18111cefb: mov r11, rsi
    r11 = v11514;

    // 0x18111cf0c: mov rcx, r11
    rcx = v12081;

    // 0x18111cf13: mov rdx, r11
    rdx = v12081;

    // 0x18111cf38: mov rcx, rsi
    rcx = v12137;

    // 0x18111cf3f: mov rbx, rsi
    rbx = v12137;

    // 0x18111cf7c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11264;

    // 0x18111cf84: mov rdi, qword ptr [rbp - 0x140]
    rdi = v11203;

    // 0x18111cfb0: mov r10, qword ptr [rbp - 0x10]
    r10 = v11098;

    // 0x18111cfb8: mov r11, rax
    r11 = v12317;

    // 0x18111cfcb: mov r12, qword ptr [rbp - 0x30]
    r12 = v10548;

    // 0x18111cfd5: mov r14, rcx
    r14 = v12357;

    // 0x18111cff1: mov rdi, rcx
    rdi = v12389;

    // 0x18111cffb: mov rdx, rsi
    rdx = v12393;

    // 0x18111d008: mov rcx, rdx
    rcx = v12399;

    // 0x18111d00b: mov r8, rdx
    r8 = v12399;

    // 0x18111d012: sub rcx, r10
    rcx = v12407;

    // 0x18111d015: lea rdx, [r10 + rbx]
    rdx = v12397;

    // 0x18111d019: mov rax, qword ptr [rbp - 0x78]
    rax = v10578;

    // 0x18111d01d: or rax, rdi
    rax = v12432;

    // 0x18111d020: mov r15, rdi
    r15 = v12391;

    // 0x18111d023: imul rcx, rax
    rcx = v12422;

    // 0x18111d027: mov r13, rax
    r13 = v12434;

    // 0x18111d060: mov rcx, rsi
    rcx = v12393;

    // 0x18111d066: mov rdx, rcx
    rdx = v12520;

    // 0x18111d079: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11060;

    // 0x18111d084: mov r11, r8
    r11 = v12409;

    // 0x18111d087: sub r11, rdx
    r11 = v12562;

    // 0x18111d08a: add rdx, rbx
    rdx = v12397;

    // 0x18111d08d: imul r11, r13
    r11 = v12564;

    // 0x18111d0ac: mov rdx, r14
    rdx = v12359;

    // 0x18111d0af: or rdx, rax
    rdx = v12633;

    // 0x18111d0b2: imul r10, rdx
    r10 = v12540;

    // 0x18111d0d9: mov r10, rcx
    r10 = v12520;

    // 0x18111d0ec: imul r11, rdx
    r11 = v12687;

    // 0x18111d113: mov r10, rcx
    r10 = v12520;

    // 0x18111d126: imul r11, rdx
    r11 = v12740;

    // 0x18111d14d: mov r10, rcx
    r10 = v12520;

    // 0x18111d160: imul r11, rdx
    r11 = v12793;

    // 0x18111d187: mov r10, rcx
    r10 = v12520;

    // 0x18111d19a: imul r11, rdx
    r11 = v12846;

    // 0x18111d1ae: movdqu xmm7, xmmword ptr [r10 + rdi]
    zmm7 = 0x0;

    // 0x18111d1c1: mov r10, rcx
    r10 = v12520;

    // 0x18111d1d4: imul r11, rdx
    r11 = v12899;

    // 0x18111d1fb: mov r10, rcx
    r10 = v12520;

    // 0x18111d20e: imul r11, rdx
    r11 = v12952;

    // 0x18111d222: movdqu xmm2, xmmword ptr [r10 + rdi]
    zmm2 = 0x0;

    // 0x18111d235: mov r10, rcx
    r10 = v12520;

    // 0x18111d248: imul r11, rdx
    r11 = v13005;

    // 0x18111d26f: mov r10, rcx
    r10 = v12520;

    // 0x18111d282: imul r11, rdx
    r11 = v13058;

    // 0x18111d2a9: mov r10, rcx
    r10 = v12520;

    // 0x18111d2bc: imul r11, rdx
    r11 = v13111;

    // 0x18111d2e3: mov r10, rcx
    r10 = v12520;

    // 0x18111d2f6: imul r11, rdx
    r11 = v13164;

    // 0x18111d322: mov r10, rcx
    r10 = v12520;

    // 0x18111d335: imul r11, rdx
    r11 = v13228;

    // 0x18111d361: mov r10, rcx
    r10 = v12520;

    // 0x18111d374: imul r11, rdx
    r11 = v13292;

    // 0x18111d3b0: imul r10, rdx
    r10 = v13354;

    // 0x18111d3be: mov rdx, r9
    rdx = v11054;

    // 0x18111d3e5: mov r8, r15
    r8 = v12441;

    // 0x18111d3fc: sub r14, r10
    r14 = v13456;

    // 0x18111d409: mov rax, qword ptr [rbp - 0x128]
    rax = v10672;

    // 0x18111d410: mov r13, rax
    r13 = v13474;

    // 0x18111d413: xor r13, r15
    r13 = v13472;

    // 0x18111d41a: mov rcx, r13
    rcx = v13485;

    // 0x18111d421: mov rbx, r13
    rbx = v13485;

    // 0x18111d449: xor rax, r14
    rax = v13535;

    // 0x18111d450: mov rcx, rax
    rcx = v13544;

    // 0x18111d457: mov r13, rax
    r13 = v13544;

    // 0x18111d4a1: add r10, rsi
    r10 = v12393;

    // 0x18111d4a4: mov r14, qword ptr [rbp - 0x10]
    r14 = v12601;

    // 0x18111d4df: mov rax, rsi
    rax = v12393;

    // 0x18111d4e2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12317;

    // 0x18111d4ea: add rcx, rdi
    rcx = v13676;

    // 0x18111d502: sub rdi, rcx
    rdi = v13713;

    // 0x18111d52f: mov rdx, r11
    rdx = v13758;

    // 0x18111d532: sub rdx, rcx
    rdx = v13766;

    // 0x18111d535: add rcx, rax
    rcx = v13684;

    // 0x18111d53c: add rcx, r10
    rcx = v13776;

    // 0x18111d53f: sub rdx, r10
    rdx = v13768;

    // 0x18111d542: mov rdi, r14
    rdi = v13628;

    // 0x18111d55c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11857;

    // 0x18111d560: sub rcx, r9
    rcx = v13827;

    // 0x18111d574: add rcx, rax
    rcx = t14;

    // 0x18111d577: mov r14, qword ptr [rbp - 0x120]
    r14 = v11185;

    // 0x18111d589: sub rax, rcx
    rax = v13848;

    // 0x18111d593: sub rax, r9
    rax = v13875;

    // 0x18111d59d: add rbx, rax
    rbx = v13894;

    // 0x18111d5b2: mov rax, qword ptr [rbp - 0xd0]
    rax = v11818;

    // 0x18111d5b9: mov edx, eax
    rdx = t15;

    // 0x18111d5c0: and edx, ecx
    rdx = t16;

    // 0x18111d5cd: lea r9d, [r15 + rax]
    r9 = t17;

    // 0x18111d5d1: and r9d, ecx
    r9 = t18;

    // 0x18111d5d4: mov r10, rax
    r10 = v13947;

    // 0x18111d5d7: shr r10, 0x19
    r10 = t19;

    // 0x18111d5db: mov edx, r10d
    rdx = t20;

    // 0x18111d5de: mov rbx, r10
    rbx = v13991;

    // 0x18111d5e8: and edx, ecx
    rdx = t21;

    // 0x18111d5f0: mov r10, r15
    r10 = v13810;

    // 0x18111d607: seta cl
    rcx = t22;

    // 0x18111d60a: lea edi, [rcx + rbx]
    rdi = t23;

    // 0x18111d60d: add r10d, edi
    r10 = t23;

    // 0x18111d610: mov ebx, r10d
    rbx = t23;

    // 0x18111d613: shl r10, 0x19
    r10 = t24;

    // 0x18111d617: or r9, r10
    r9 = t25;

    // 0x18111d61a: and ebx, r11d
    rbx = t26;

    // 0x18111d61d: mov r11, rax
    r11 = v13947;

    // 0x18111d620: mov r13, rax
    r13 = v13947;

    // 0x18111d623: shr r11, 0x32
    r11 = t27;

    // 0x18111d62e: mov r10, r15
    r10 = v13810;

    // 0x18111d635: add r10d, r11d
    r10 = t28;

    // 0x18111d63d: seta r11b
    r11 = t29;

    // 0x18111d649: sete dl
    rdx = t30;

    // 0x18111d64c: and edx, ecx
    rdx = t31;

    // 0x18111d64e: or edx, r11d
    rdx = t32;

    // 0x18111d651: add edx, r10d
    rdx = t33;

    // 0x18111d654: shl rdx, 0x32
    rdx = t34;

    // 0x18111d662: and r9, rax
    r9 = t35;

    // 0x18111d665: or r9, rdx
    r9 = t36;

    // 0x18111d67c: mov rax, qword ptr [rbp - 0x18]
    rax = v11060;

    // 0x18111d694: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12399;

    // 0x18111d698: sub rcx, rdx
    rcx = v14266;

    // 0x18111d69b: imul rcx, qword ptr [rbp - 0x60]
    rcx = v14268;

    // 0x18111d6a0: mov rsi, rcx
    rsi = v14276;

    // 0x18111d6ba: add rax, rdx
    rax = v14299;

    // 0x18111d6bd: sub rcx, rdx
    rcx = v14291;

    // 0x18111d6da: mov r10, rax
    r10 = v14346;

    // 0x18111d6e7: mov r9, qword ptr [rbp - 0x70]
    r9 = v11264;

    // 0x18111d6eb: mov rax, r9
    rax = v14358;

    // 0x18111d6ee: xor rax, rdx
    rax = v14356;

    // 0x18111d6f5: mov rcx, rax
    rcx = v14369;

    // 0x18111d6fc: mov r8, rax
    r8 = v14369;

    // 0x18111d713: mov rdi, r9
    rdi = v14358;

    // 0x18111d716: xor rdi, rsi
    rdi = v14405;

    // 0x18111d71d: mov rcx, rdi
    rcx = v14416;

    // 0x18111d724: mov rax, rdi
    rax = v14416;

    // 0x18111d739: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12601;

    // 0x18111d74f: sub r13, r15
    r13 = v14103;

    // 0x18111d756: add r13, r15
    r13 = v13810;

    // 0x18111d760: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11147;

    // 0x18111d767: mov r10, rcx
    r10 = v14519;

    // 0x18111d77e: sub r15, rcx
    r15 = v14542;

    // 0x18111d785: sub r10, r15
    r10 = v14523;

    // 0x18111d792: add rdi, r10
    rdi = v14564;

    // 0x18111d7bb: mov r11, r9
    r11 = v14358;

    // 0x18111d7be: xor r11, r8
    r11 = v14610;

    // 0x18111d7c5: mov rcx, r11
    rcx = v14621;

    // 0x18111d7cc: mov rbx, r11
    rbx = v14621;

    // 0x18111d7f7: mov rbx, r9
    rbx = v14358;

    // 0x18111d7fa: xor rbx, r11
    rbx = v14677;

    // 0x18111d801: mov rcx, rbx
    rcx = v14688;

    // 0x18111d808: mov r14, rbx
    r14 = v14688;

    // 0x18111d843: mov r9, qword ptr [rbp - 0x118]
    r9 = v13258;

    // 0x18111d84a: mov r8, r9
    r8 = v14773;

    // 0x18111d84d: xor r8, rsi
    r8 = v14771;

    // 0x18111d854: mov rcx, r8
    rcx = v14784;

    // 0x18111d85b: mov rax, r8
    rax = v14784;

    // 0x18111d862: shr rax, cl
    rax = v14799;

    // 0x18111d876: mov r8, r9
    r8 = v14773;

    // 0x18111d879: xor r8, rsi
    r8 = v14824;

    // 0x18111d880: mov rcx, r8
    rcx = v14835;

    // 0x18111d887: mov r14, r8
    r14 = v14835;

    // 0x18111d898: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10608;

    // 0x18111d8b8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v12441;

    // 0x18111d8be: sub r10, rdi
    r10 = v14556;

    // 0x18111d8cb: add rsi, r10
    rsi = v14940;

    // 0x18111d8dc: mov r11, rsi
    r11 = v14963;

    // 0x18111d8f5: mov r12, rsi
    r12 = v14993;

    // 0x18111d909: mov rbx, r9
    rbx = v14773;

    // 0x18111d90c: mov r8, r9
    r8 = v14773;

    // 0x18111d90f: xor r8, rsi
    r8 = v15008;

    // 0x18111d916: mov rcx, r8
    rcx = v15021;

    // 0x18111d91d: mov r9, r8
    r9 = v15021;

    // 0x18111d950: mov r8, rbx
    r8 = v15010;

    // 0x18111d953: mov r14, rbx
    r14 = v15010;

    // 0x18111d956: xor r8, rsi
    r8 = v15084;

    // 0x18111d95d: mov rcx, r8
    rcx = v15097;

    // 0x18111d964: mov r9, r8
    r9 = v15097;

    // 0x18111d96b: shr r9, cl
    r9 = v15112;

    // 0x18111d9a5: mov r9, r14
    r9 = v15088;

    // 0x18111d9a8: xor r9, r8
    r9 = v15188;

    // 0x18111d9af: mov rcx, r9
    rcx = v15199;

    // 0x18111d9b6: mov rdx, r9
    rdx = v15199;

    // 0x18111d9ca: add rdi, r15
    rdi = v14552;

    // 0x18111d9d1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v11147;

    // 0x18111d9d8: sub rdx, r12
    rdx = v15239;

    // 0x18111d9e2: mov rax, rdx
    rax = v15267;

    // 0x18111d9e5: sub rax, rdi
    rax = v15286;

    // 0x18111d9e8: mov rcx, r11
    rcx = v14967;

    // 0x18111d9f2: sub rax, r11
    rax = v15288;

    // 0x18111da18: sub r10, rax
    r10 = v14932;

    // 0x18111da25: add r9, r10
    r9 = v15372;

    // 0x18111da32: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v13634;

    // 0x18111da39: mov rsi, rbx
    rsi = v15384;

    // 0x18111da3c: xor rsi, rax
    rsi = v15382;

    // 0x18111da43: mov rcx, rsi
    rcx = v15395;

    // 0x18111da4a: mov rdx, rsi
    rdx = v15395;

    // 0x18111da5e: mov r14, rbx
    r14 = v15384;

    // 0x18111da61: xor r14, r10
    r14 = v15424;

    // 0x18111da68: mov rcx, r14
    rcx = v15435;

    // 0x18111da6f: mov r15, r14
    r15 = v15435;

    // 0x18111da87: mov r13, qword ptr [rbp - 0x30]
    r13 = v10548;

    // 0x18111da8e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12601;

    // 0x18111dac5: mov r15, rbx
    r15 = v15384;

    // 0x18111dac8: mov rsi, rbx
    rsi = v15384;

    // 0x18111dacb: xor rsi, r10
    rsi = v15539;

    // 0x18111dad2: mov rcx, rsi
    rcx = v15552;

    // 0x18111dad9: mov r14, rsi
    r14 = v15552;

    // 0x18111db10: mov rsi, r15
    rsi = v15541;

    // 0x18111db13: mov r10, r15
    r10 = v15541;

    // 0x18111db16: xor rsi, rbx
    rsi = v15629;

    // 0x18111db1d: mov rcx, rsi
    rcx = v15642;

    // 0x18111db24: mov r14, rsi
    r14 = v15642;

    // 0x18111db5b: mov rax, r10
    rax = v15633;

    // 0x18111db5e: xor rax, r15
    rax = v15722;

    // 0x18111db65: mov rcx, rax
    rcx = v15733;

    // 0x18111db6c: mov r14, rax
    r14 = v15733;

    // 0x18111db80: sub r14, r12
    r14 = v15773;

    // 0x18111db8a: mov rax, qword ptr [rbp - 0x20]
    rax = v15246;

    // 0x18111db8e: sub r14, rax
    r14 = v15780;

    // 0x18111db91: sub r14, qword ptr [rbp - 0x168]
    r14 = v15801;

    // 0x18111db98: sub r14, r11
    r14 = v15809;

    // 0x18111db9b: sub r14, r9
    r14 = v15817;

    // 0x18111dbab: add rax, qword ptr [rbp - 0x150]
    rax = v11164;

    // 0x18111dbb2: add rax, qword ptr [rbp - 0x80]
    rax = v15843;

    // 0x18111dbb6: add rax, r9
    rax = v15851;

    // 0x18111dbd0: mov rdi, rax
    rdi = v15879;

    // 0x18111dbd7: add rdx, rcx
    rdx = v15869;

    // 0x18111dbde: mov r14, qword ptr [rbp - 0x88]
    r14 = v12490;

    // 0x18111dbe9: mov rax, r14
    rax = v15924;

    // 0x18111dbec: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11584;

    // 0x18111dbf0: sub rax, rdx
    rax = t37;

    // 0x18111dbf8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13322;

    // 0x18111dbff: sub rcx, rdx
    rcx = t38;

    // 0x18111dc02: sub rcx, rax
    rcx = v15950;

    // 0x18111dc05: mov r12, qword ptr [rbp - 0x108]
    r12 = v14950;

    // 0x18111dc10: add rcx, rax
    rcx = v15944;

    // 0x18111dc13: add rdx, rcx
    rdx = v15934;

    // 0x18111dc16: mov r15, qword ptr [rbp - 0x110]
    r15 = v15499;

    // 0x18111dc1d: or rdi, r15
    rdi = v15988;

    // 0x18111dc20: mov rax, rdi
    rax = v15990;

    // 0x18111dc23: mov r9, rdi
    r9 = v15990;

    // 0x18111dc2a: mov r8, qword ptr [rbp - 0x18]
    r8 = v15329;

    // 0x18111dc2e: or rax, r8
    rax = v16012;

    // 0x18111dc3f: add rcx, rdx
    rcx = v15980;

    // 0x18111dc52: mov rax, r14
    rax = v15924;

    // 0x18111dc55: shr rax, cl
    rax = v16080;

    // 0x18111dc58: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v11597;

    // 0x18111dc5f: sub rdi, rax
    rdi = t39;

    // 0x18111dc6f: mov r11, qword ptr [rbp - 0x188]
    r11 = v14597;

    // 0x18111dc79: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10578;

    // 0x18111dc7d: or rdx, r12
    rdx = v16125;

    // 0x18111dc80: or rdx, r11
    rdx = v16127;

    // 0x18111dc83: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12317;

    // 0x18111dc8d: or rdx, r8
    rdx = v16134;

    // 0x18111dc90: or rdx, r9
    rdx = v16152;

    // 0x18111dc96: mov rcx, rdi
    rcx = v16091;

    // 0x18111dc99: imul rcx, rdx
    rcx = v16173;

    // 0x18111dc9d: mov rbx, rdx
    rbx = v16166;

    // 0x18111dca0: add rcx, rax
    rcx = t40;

    // 0x18111dcaa: pshufd xmm10, xmm9, 0xee
    zmm10 = 0x0;

    // 0x18111dcb5: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v11623;

    // 0x18111dcbc: sub r9, r10
    r9 = v16204;

    // 0x18111dcc4: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v11610;

    // 0x18111dccb: sbb r11, r8
    r11 = v16216;

    // 0x18111dcdd: mov rcx, qword ptr [rbp - 0x178]
    rcx = v14993;

    // 0x18111dcea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12601;

    // 0x18111dcf5: mov rsi, qword ptr [rbp - 0x170]
    rsi = v15616;

    // 0x18111dd03: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12357;

    // 0x18111dd13: or rdi, rax
    rdi = v16300;

    // 0x18111dd16: or rdi, rcx
    rdi = v16307;

    // 0x18111dd19: or rdi, rsi
    rdi = v16314;

    // 0x18111dd1c: mov rsi, r11
    rsi = v16218;

    // 0x18111dd23: mov rax, rdi
    rax = v16321;

    // 0x18111dd29: add rdx, rsi
    rdx = v16330;

    // 0x18111dd2c: add rax, r10
    rax = v16202;

    // 0x18111dd3a: pshufd xmm9, xmm8, 0xee
    zmm9 = 0x0;

    // 0x18111dd45: mov rdx, qword ptr [rbp - 0x230]
    rdx = v11649;

    // 0x18111dd4c: sub rdx, rcx
    rdx = v16391;

    // 0x18111dd54: mov rax, qword ptr [rbp - 0x90]
    rax = v11636;

    // 0x18111dd5b: sbb rax, rsi
    rax = v16403;

    // 0x18111dd62: mov r8, rax
    r8 = v16413;

    // 0x18111dd65: mov rax, rdi
    rax = v16321;

    // 0x18111dd6b: add rdx, r8
    rdx = v16417;

    // 0x18111dd6e: add rax, rcx
    rax = v16389;

    // 0x18111dd7f: pshufd xmm8, xmm6, 0xee
    zmm8 = 0x0;

    // 0x18111dd8a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11675;

    // 0x18111dd91: sub rdx, rcx
    rdx = v16476;

    // 0x18111dd99: mov rax, qword ptr [rbp - 0xa0]
    rax = v11662;

    // 0x18111dda0: sbb rax, rsi
    rax = v16488;

    // 0x18111dda7: mov r8, rax
    r8 = v16498;

    // 0x18111ddaa: mov rax, rdi
    rax = v16321;

    // 0x18111ddb0: add rdx, r8
    rdx = v16502;

    // 0x18111ddb3: add rax, rcx
    rax = v16474;

    // 0x18111ddc7: mov rax, qword ptr [rbp - 0xe0]
    rax = v11688;

    // 0x18111ddce: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11220;

    // 0x18111ddd5: sub rax, rcx
    rax = t41;

    // 0x18111dddc: imul rax, rbx
    rax = v16561;

    // 0x18111dde0: add rax, rcx
    rax = t42;

    // 0x18111de07: mov rax, qword ptr [rbp - 0xe8]
    rax = v11701;

    // 0x18111de0e: sub rax, rcx
    rax = t43;

    // 0x18111de11: imul rax, rbx
    rax = v16631;

    // 0x18111de15: add rax, rcx
    rax = t44;

    // 0x18111de29: mov rdx, qword ptr [rbp - 0x238]
    rdx = v11727;

    // 0x18111de30: sub rdx, rcx
    rdx = v16666;

    // 0x18111de38: mov rax, qword ptr [rbp - 0x240]
    rax = v11714;

    // 0x18111de3f: sbb rax, rsi
    rax = v16678;

    // 0x18111de46: mov r8, rax
    r8 = v16688;

    // 0x18111de49: mov rax, rdi
    rax = v16321;

    // 0x18111de4f: add rdx, r8
    rdx = v16692;

    // 0x18111de52: add rax, rcx
    rax = v16664;

    // 0x18111de68: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13634;

    // 0x18111de6f: mov rcx, rsi
    rcx = v16749;

    // 0x18111de75: mov rdx, rsi
    rdx = v16749;

    // 0x18111de78: mov rbx, rsi
    rbx = v16749;

    // 0x18111de90: mov rax, rcx
    rax = v16782;

    // 0x18111de97: add rax, r10
    rax = v16778;

    // 0x18111dea7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11818;

    // 0x18111deae: lea esi, [rax + rdx]
    rsi = t45;

    // 0x18111deb7: and esi, r14d
    rsi = t46;

    // 0x18111decb: mov r9, qword ptr [rbp - 0x190]
    r9 = v13991;

    // 0x18111ded2: add r9d, eax
    r9 = t47;

    // 0x18111ded5: mov r8d, r9d
    r8 = t47;

    // 0x18111ded8: shl r9, 0x19
    r9 = t48;

    // 0x18111dedc: or rsi, r9
    rsi = t49;

    // 0x18111dee3: mov r9, rbx
    r9 = v16762;

    // 0x18111def3: and r8d, r14d
    r8 = t50;

    // 0x18111def6: mov rbx, r11
    rbx = v16805;

    // 0x18111df17: seta cl
    rcx = t51;

    // 0x18111df29: or r8d, ecx
    r8 = t52;

    // 0x18111df2c: add ebx, dword ptr [rbp - 0x198]
    rbx = t53;

    // 0x18111df32: add ebx, r9d
    rbx = t53;

    // 0x18111df35: add ebx, r8d
    rbx = t54;

    // 0x18111df38: shl rbx, 0x32
    rbx = t55;

    // 0x18111df46: and rsi, rax
    rsi = t56;

    // 0x18111df49: or rsi, rbx
    rsi = t57;

    // 0x18111df56: imul rax, rsi
    rax = t58;

    // 0x18111df5a: mov rcx, qword ptr [rbp - 0x250]
    rcx = v11740;

    // 0x18111df61: sub rax, rcx
    rax = t59;

    // 0x18111df68: sub rsi, rcx
    rsi = t60;

    // 0x18111df6b: add rcx, rax
    rcx = v17066;

    // 0x18111df6e: sub rsi, rax
    rsi = v17080;

    // 0x18111df76: add rsi, rcx
    rsi = v17088;

    // 0x18111df79: pshufd xmm6, xmm5, 0xee
    zmm6 = 0x0;

    // 0x18111df83: mov rdx, qword ptr [rbp - 0x258]
    rdx = v11766;

    // 0x18111df8a: sub rdx, rcx
    rdx = v17120;

    // 0x18111df92: mov rax, qword ptr [rbp - 0xb0]
    rax = v11753;

    // 0x18111df99: sbb rax, r8
    rax = v17132;

    // 0x18111dfa0: mov r9, rax
    r9 = v17142;

    // 0x18111dfa3: mov rax, rdi
    rax = v16321;

    // 0x18111dfa9: mov r15, rdx
    r15 = v17151;

    // 0x18111dfac: add r15, r9
    r15 = v17146;

    // 0x18111dfaf: add rax, rcx
    rax = v17118;

    // 0x18111dfc6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11054;

    // 0x18111dfdf: sub r13, rax
    r13 = v17196;

    // 0x18111dfe7: add r13, rax
    r13 = v17210;

    // 0x18111dfea: add rcx, r13
    rcx = v17194;

    // 0x18111dff5: add r13, rcx
    r13 = v17234;

    // 0x18111dff8: mov rax, qword ptr [rbp - 0x40]
    rax = v11857;

    // 0x18111dffc: mov r9, qword ptr [rbp - 0x270]
    r9 = v11128;

    // 0x18111e003: imul r9, rax
    r9 = t61;

    // 0x18111e007: mov r11, r9
    r11 = v17266;

    // 0x18111e00a: shr r11, 0x32
    r11 = t62;

    // 0x18111e00e: add r11d, dword ptr [rbp - 0x268]
    r11 = t63;

    // 0x18111e015: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11299;

    // 0x18111e01c: add r10, rax
    r10 = t64;

    // 0x18111e01f: mov rax, r10
    rax = v17290;

    // 0x18111e022: sub rax, qword ptr [rbp - 0x138]
    rax = t65;

    // 0x18111e02d: mov rcx, r9
    rcx = v17266;

    // 0x18111e030: shr rcx, 0x19
    rcx = t66;

    // 0x18111e034: mov eax, ecx
    rax = t67;

    // 0x18111e03b: and eax, ebx
    rax = t68;

    // 0x18111e03d: mov edx, r9d
    rdx = t69;

    // 0x18111e040: and edx, ebx
    rdx = t70;

    // 0x18111e042: add r9d, dword ptr [rbp - 0x70]
    r9 = t71;

    // 0x18111e046: and r9d, ebx
    r9 = t72;

    // 0x18111e060: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v13932;

    // 0x18111e067: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v14215;

    // 0x18111e072: mov rdx, qword ptr [rbp - 0x260]
    rdx = v11335;

    // 0x18111e07c: add ecx, edx
    rcx = t73;

    // 0x18111e07e: mov r14, rdx
    r14 = v17407;

    // 0x18111e081: and r12d, ecx
    r12 = t74;

    // 0x18111e08c: mov rax, qword ptr [rbp - 0x1b0]
    rax = v14317;

    // 0x18111e093: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v14462;

    // 0x18111e09a: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v14500;

    // 0x18111e0b6: add ebx, r11d
    rbx = t63;

    // 0x18111e0b9: shl rcx, 0x19
    rcx = t75;

    // 0x18111e0bd: or r9, rcx
    r9 = t76;

    // 0x18111e0ca: and r9, rax
    r9 = t77;

    // 0x18111e0cd: mov r11d, ebx
    r11 = t63;

    // 0x18111e0d0: shl rbx, 0x32
    rbx = t78;

    // 0x18111e0d4: or r9, rbx
    r9 = t79;

    // 0x18111e0d7: shr r11d, 0xd
    r11 = t80;

    // 0x18111e0db: and r11d, 1
    r11 = t81;

    // 0x18111e0df: mov rax, r10
    rax = v17290;

    // 0x18111e0e2: shr rax, 0x3f
    rax = t82;

    // 0x18111e0e9: xor al, cl
    rax = t83;

    // 0x18111e0f2: mov ebx, r11d
    rbx = t81;

    // 0x18111e0f5: xor bl, cl
    rbx = t84;

    // 0x18111e0f7: and bl, al
    rbx = t85;

    // 0x18111e103: mov rdx, r9
    rdx = v17538;

    // 0x18111e106: xor rdx, r8
    rdx = t86;

    // 0x18111e109: imul rdx, r8
    rdx = t87;

    // 0x18111e10d: mov rcx, rdx
    rcx = v17617;

    // 0x18111e110: shr rcx, 0x3c
    rcx = t88;

    // 0x18111e114: mov rax, rdx
    rax = v17617;

    // 0x18111e117: shr rax, 0x20
    rax = t89;

    // 0x18111e11b: shr rax, cl
    rax = t90;

    // 0x18111e11e: xor bl, r11b
    rbx = t91;

    // 0x18111e121: mov r14, r9
    r14 = v17538;

    // 0x18111e12e: xor r14, r10
    r14 = t92;

    // 0x18111e131: imul r14, r10
    r14 = t93;

    // 0x18111e135: mov rcx, r14
    rcx = v17664;

    // 0x18111e138: shr rcx, 0x3c
    rcx = t94;

    // 0x18111e13c: mov r11, r14
    r11 = v17664;

    // 0x18111e13f: shr r11, 0x20
    r11 = t95;

    // 0x18111e143: shr r11, cl
    r11 = t96;

    // 0x18111e146: xor rax, rdx
    rax = t97;

    // 0x18111e149: imul rax, r8
    rax = t98;

    // 0x18111e14d: xor r11, r14
    r11 = t99;

    // 0x18111e150: imul r11, r10
    r11 = t100;

    // 0x18111e154: xor rax, r11
    rax = t101;

    // 0x18111e161: xor rdx, rax
    rdx = t102;

    // 0x18111e16e: mov r8, r9
    r8 = v17538;

    // 0x18111e171: xor r8, rax
    r8 = t103;

    // 0x18111e174: imul r8, rax
    r8 = t104;

    // 0x18111e178: mov rcx, r8
    rcx = v17742;

    // 0x18111e17b: shr rcx, 0x3c
    rcx = t105;

    // 0x18111e17f: mov r14, r8
    r14 = v17742;

    // 0x18111e182: shr r14, 0x20
    r14 = t106;

    // 0x18111e186: shr r14, cl
    r14 = t107;

    // 0x18111e189: xor r14, r8
    r14 = t108;

    // 0x18111e18c: imul r14, rax
    r14 = t109;

    // 0x18111e190: xor r14, r11
    r14 = t110;

    // 0x18111e19d: xor rax, r14
    rax = t111;

    // 0x18111e1a0: or rax, rdx
    rax = t112;

    // 0x18111e1ad: xor r9, rdx
    r9 = t113;

    // 0x18111e1b0: imul r9, rdx
    r9 = t114;

    // 0x18111e1b4: mov rcx, r9
    rcx = v17814;

    // 0x18111e1b7: shr rcx, 0x3c
    rcx = t115;

    // 0x18111e1bb: mov r8, r9
    r8 = v17814;

    // 0x18111e1be: shr r8, 0x20
    r8 = t116;

    // 0x18111e1c2: shr r8, cl
    r8 = t117;

    // 0x18111e1c5: xor r8, r9
    r8 = t118;

    // 0x18111e1c8: imul r8, rdx
    r8 = t119;

    // 0x18111e1cc: xor r8, r11
    r8 = t120;

    // 0x18111e1d9: xor rcx, r8
    rcx = t121;

    // 0x18111e1dc: or rcx, rax
    rcx = t122;

    // 0x18111e1df: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v10065;

    // 0x18111e1e6: mov rax, qword ptr [rbp - 0x80]
    rax = v15903;

    // 0x18111e1ee: mov rax, qword ptr [rbp - 0xc0]
    rax = v16044;

    // 0x18111e1fa: mov rax, qword ptr [rbp - 0xd8]
    rax = v16181;

    // 0x18111e206: mov rax, qword ptr [rbp - 0x38]
    rax = v16368;

    // 0x18111e20f: mov rax, qword ptr [rbp - 0x10]
    rax = v16349;

    // 0x18111e218: mov rax, qword ptr [rbp - 0x90]
    rax = v16453;

    // 0x18111e224: mov rax, qword ptr [rbp - 0x50]
    rax = v16434;

    // 0x18111e22d: mov rax, qword ptr [rbp - 0x98]
    rax = v16538;

    // 0x18111e239: mov rax, qword ptr [rbp - 0xa0]
    rax = v16519;

    // 0x18111e245: mov rax, qword ptr [rbp - 0xe0]
    rax = v16584;

    // 0x18111e251: mov rax, qword ptr [rbp - 0xe8]
    rax = v16643;

    // 0x18111e260: mov rax, qword ptr [rbp - 0xa8]
    rax = v16728;

    // 0x18111e26f: mov rax, qword ptr [rbp - 0x30]
    rax = v16709;

    // 0x18111e28b: mov rax, qword ptr [rbp - 0xb0]
    rax = v17165;

    // 0x18111e2a2: not bl
    rbx = t123;

    // 0x18111e2a4: setne al
    rax = t124;

    // 0x18111e2a7: and al, bl
    rax = t125;

    // 0x18111e2ac: xor cl, al
    rcx = t126;

    // 0x18111e2ae: and cl, byte ptr [rbp - 0xf0]
    rcx = t127;

    // 0x18111e2b4: xor cl, al
    rcx = t128;

    // 0x18111e2b6: movzx esi, cl
    rsi = t129;

    // 0x18111e2b9: imul rsi, qword ptr [rbp - 0x68]
    rsi = t130;

    // 0x18111e2be: mov r10, qword ptr [rbp - 0x138]
    r10 = v11514;

    // 0x18111e2c5: mov rcx, qword ptr [rbp - 0x278]
    rcx = v11779;

    // 0x18111e2cc: sub rcx, r10
    rcx = t131;

    // 0x18111e2cf: sub rcx, rsi
    rcx = t132;

    // 0x18111e2d2: imul rcx, qword ptr [rbp - 0x78]
    rcx = v18148;

    // 0x18111e2d7: add rcx, rsi
    rcx = t133;

    // 0x18111e2da: add rcx, r10
    rcx = t134;

    // 0x18111e2dd: mov r9, rcx
    r9 = v18168;

    // 0x18111e2e0: pshufd xmm5, xmm4, 0xee
    zmm5 = 0x0;

    // 0x18111e2ea: mov rdx, qword ptr [rbp - 0x280]
    rdx = v11805;

    // 0x18111e2f1: sub rdx, rcx
    rdx = v18182;

    // 0x18111e2f9: mov rax, qword ptr [rbp - 0x288]
    rax = v11792;

    // 0x18111e300: sbb rax, r8
    rax = v18194;

    // 0x18111e307: mov r11, rax
    r11 = v18204;

    // 0x18111e30a: mov rax, rdi
    rax = v16321;

    // 0x18111e310: add rdx, r11
    rdx = v18208;

    // 0x18111e313: add rax, rcx
    rax = v18180;

    // 0x18111e338: or rcx, qword ptr [rbp - 0x130]
    rcx = v12357;

    // 0x18111e33f: mov rax, qword ptr [rbp - 0xd0]
    rax = v11818;

    // 0x18111e346: mov rdx, qword ptr [rbp - 0x248]
    rdx = v13194;

    // 0x18111e34d: sub rax, rdx
    rax = v18290;

    // 0x18111e350: mov r14, qword ptr [rbp - 0x18]
    r14 = v15329;

    // 0x18111e354: or rcx, r14
    rcx = v18283;

    // 0x18111e357: mov r13, qword ptr [rbp - 0x58]
    r13 = v15990;

    // 0x18111e35b: or rcx, r13
    rcx = v18304;

    // 0x18111e35e: imul rax, rcx
    rax = v18294;

    // 0x18111e362: add rax, rdx
    rax = v18320;

    // 0x18111e36d: mov rax, qword ptr [rbp - 0x140]
    rax = v11203;

    // 0x18111e374: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13634;

    // 0x18111e37b: sub rax, rdx
    rax = v18343;

    // 0x18111e37e: imul rax, rcx
    rax = v18347;

    // 0x18111e382: add rax, rdx
    rax = v18355;

    // 0x18111e38d: pshufd xmm4, xmm3, 0xee
    zmm4 = 0x0;

    // 0x18111e397: mov rdx, qword ptr [rbp - 0x290]
    rdx = v11844;

    // 0x18111e39e: sub rdx, r8
    rdx = v18382;

    // 0x18111e3a6: mov rax, qword ptr [rbp - 0x298]
    rax = v11831;

    // 0x18111e3ad: sbb rax, r9
    rax = v18394;

    // 0x18111e3b4: mov r11, rax
    r11 = v18404;

    // 0x18111e3b7: mov rax, rdi
    rax = v16321;

    // 0x18111e3bd: add rdx, r11
    rdx = v18408;

    // 0x18111e3c0: add rax, r8
    rax = v18380;

    // 0x18111e3d6: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v13894;

    // 0x18111e3dd: add rsi, rdx
    rsi = t135;

    // 0x18111e3e0: add rsi, r10
    rsi = t136;

    // 0x18111e3e3: mov r8, qword ptr [rbp - 0x208]
    r8 = v13875;

    // 0x18111e3ea: add r8, qword ptr [rbp - 0x210]
    r8 = t137;

    // 0x18111e3fb: imul rax, qword ptr [rbp - 0x40]
    rax = t138;

    // 0x18111e400: add rax, rdx
    rax = t139;

    // 0x18111e403: mov rbx, qword ptr [rbp - 0x28]
    rbx = v14886;

    // 0x18111e40b: mov rdx, qword ptr [rbp - 0x218]
    rdx = v13913;

    // 0x18111e412: sub rdx, rsi
    rdx = v18511;

    // 0x18111e415: mov r15, qword ptr [rbp - 0x108]
    r15 = v14950;

    // 0x18111e420: sub r8, rsi
    r8 = v18483;

    // 0x18111e423: sub r8, rdx
    r8 = v18527;

    // 0x18111e42a: sub rax, rsi
    rax = v18497;

    // 0x18111e42d: sub rax, rdx
    rax = v18547;

    // 0x18111e430: sub rax, r8
    rax = v18555;

    // 0x18111e433: mov r9, r8
    r9 = v18543;

    // 0x18111e43a: mov r8, qword ptr [rbp - 0x228]
    r8 = v13860;

    // 0x18111e441: add r8, qword ptr [rbp - 0x220]
    r8 = v13812;

    // 0x18111e448: add r8, rsi
    r8 = v18507;

    // 0x18111e44b: add r8, rdx
    r8 = v18523;

    // 0x18111e44e: add r8, r9
    r8 = v18571;

    // 0x18111e45b: add rdx, r8
    rdx = v18611;

    // 0x18111e45e: add rdx, rax
    rdx = v18613;

    // 0x18111e469: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x18111e473: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v11883;

    // 0x18111e47a: sub rdx, rsi
    rdx = v18644;

    // 0x18111e482: mov rax, qword ptr [rbp - 0x2a8]
    rax = v11870;

    // 0x18111e489: sbb rax, r8
    rax = v18656;

    // 0x18111e490: mov r9, rax
    r9 = v18666;

    // 0x18111e493: mov rax, rdi
    rax = v16321;

    // 0x18111e499: add rdx, r9
    rdx = v18670;

    // 0x18111e49c: add rax, rsi
    rax = v18642;

    // 0x18111e4b2: mov rax, qword ptr [rbp - 0x2b0]
    rax = v11896;

    // 0x18111e4b9: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v13810;

    // 0x18111e4c0: sub rax, r11
    rax = v18725;

    // 0x18111e4c3: imul rax, rcx
    rax = v18729;

    // 0x18111e4c7: add rax, r11
    rax = v18737;

    // 0x18111e4d2: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x18111e4dc: mov rdx, qword ptr [rbp - 0x2b8]
    rdx = v11909;

    // 0x18111e4e3: sub rdx, rsi
    rdx = v18764;

    // 0x18111e4eb: mov rax, qword ptr [rbp - 0x2c0]
    rax = v11922;

    // 0x18111e4f2: sbb rax, r8
    rax = v18776;

    // 0x18111e4f9: mov r9, rax
    r9 = v18786;

    // 0x18111e4fc: mov rax, rdi
    rax = v16321;

    // 0x18111e502: add rdx, r9
    rdx = v18790;

    // 0x18111e505: add rax, rsi
    rax = v18762;

    // 0x18111e51b: pshufd xmm0, xmm2, 0xee
    zmm0 = 0x0;

    // 0x18111e525: mov rdx, qword ptr [rbp - 0x2c8]
    rdx = v11948;

    // 0x18111e52c: sub rdx, rsi
    rdx = v18849;

    // 0x18111e534: mov rax, qword ptr [rbp - 0x2d0]
    rax = v11935;

    // 0x18111e53b: sbb rax, r8
    rax = v18861;

    // 0x18111e542: mov r9, rax
    r9 = v18871;

    // 0x18111e545: mov rax, rdi
    rax = v16321;

    // 0x18111e54b: add rdx, r9
    rdx = v18875;

    // 0x18111e54e: add rax, rsi
    rax = v18847;

    // 0x18111e572: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10672;

    // 0x18111e579: mov r8, qword ptr [rbp - 0x70]
    r8 = v11264;

    // 0x18111e57d: sub r8, rdx
    r8 = v18938;

    // 0x18111e580: mov rsi, qword ptr [rbp - 0x148]
    rsi = v11015;

    // 0x18111e58b: add rdx, rsi
    rdx = v18950;

    // 0x18111e58e: mov rdi, rsi
    rdi = v18950;

    // 0x18111e591: sub rax, rdx
    rax = v18932;

    // 0x18111e594: mov rsi, qword ptr [rbp - 0x120]
    rsi = v11185;

    // 0x18111e59f: sub r11, rdx
    r11 = v18727;

    // 0x18111e5a2: add rdx, rax
    rdx = v18974;

    // 0x18111e5a5: sub r11, rax
    r11 = v18978;

    // 0x18111e5a8: add rax, rdi
    rax = v18962;

    // 0x18111e5ab: sub r8, rax
    r8 = v18940;

    // 0x18111e5ae: mov rax, r11
    rax = v18994;

    // 0x18111e5b5: add rdx, rax
    rdx = v19020;

    // 0x18111e5b8: mov rdi, rax
    rdi = v19020;

    // 0x18111e5bb: mov rax, r8
    rax = v19010;

    // 0x18111e5be: sub rax, rdi
    rax = v19034;

    // 0x18111e5c1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16014;

    // 0x18111e5c8: or rdi, r15
    rdi = v18521;

    // 0x18111e5cf: add rax, rdx
    rax = v19024;

    // 0x18111e5da: mov rax, qword ptr [rbp - 0x2d8]
    rax = v11961;

    // 0x18111e5e1: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13258;

    // 0x18111e5e8: sub rax, rdx
    rax = v19076;

    // 0x18111e5eb: imul rax, rcx
    rax = v19080;

    // 0x18111e5ef: add rax, rdx
    rax = v19088;

    // 0x18111e604: sub rax, qword ptr [rbp - 0xc8]
    rax = v19111;

    // 0x18111e60f: mov rcx, qword ptr [rbp - 0x200]
    rcx = v14523;

    // 0x18111e616: sub rcx, rax
    rcx = v19125;

    // 0x18111e623: add rdx, rcx
    rdx = v19135;

    // 0x18111e626: mov rdi, rcx
    rdi = v19127;

    // 0x18111e62d: add rax, rdx
    rax = v19147;

    // 0x18111e630: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v15267;

    // 0x18111e637: sub r10, rax
    r10 = v19159;

    // 0x18111e64b: add rdx, rcx
    rdx = v19179;

    // 0x18111e64e: sub rdi, rdx
    rdi = v19145;

    // 0x18111e65b: add rdx, rdi
    rdx = v19199;

    // 0x18111e65e: mov r10, qword ptr [rbp - 0x110]
    r10 = v15499;

    // 0x18111e669: add rdx, rax
    rdx = v19151;

    // 0x18111e66c: mov rax, qword ptr [rbp - 0x1c0]
    rax = v15780;

    // 0x18111e673: sub rax, rdx
    rax = v19223;

    // 0x18111e676: sub rax, rcx
    rax = v19225;

    // 0x18111e679: mov rdi, rax
    rdi = v19233;

    // 0x18111e689: add rcx, qword ptr [rbp - 0x150]
    rcx = v11164;

    // 0x18111e690: add rcx, rdx
    rcx = v19253;

    // 0x18111e6a0: mov r11, qword ptr [rbp - 0x20]
    r11 = v15879;

    // 0x18111e6a8: add rdx, rax
    rdx = v19271;

    // 0x18111e6d2: add rax, rdi
    rax = v19318;

    // 0x18111e6d9: mov rdx, r14
    rdx = v18302;

    // 0x18111e6dc: or rdx, r15
    rdx = v18521;

    // 0x18111e6df: sub rdi, rax
    rdi = v19314;

    // 0x18111e6ec: add rcx, rdi
    rcx = v19349;

    // 0x18111e6f3: sub rdi, rcx
    rdi = v19341;

    // 0x18111e700: add rdx, rdi
    rdx = v19371;

    // 0x18111e707: sub rdi, rdx
    rdi = v19363;

    // 0x18111e714: add rsi, rdi
    rsi = v19393;

    // 0x18111e71b: add rax, qword ptr [rbp - 0x2e0]
    rax = v11245;

    // 0x18111e722: add rax, rcx
    rax = v19407;

    // 0x18111e725: add rax, rdx
    rax = v19415;

    // 0x18111e728: add rax, rsi
    rax = v19423;

    // 0x18111e743: pop rbp
    rbp = v10079;

    // 0x18155ca5a: mov rbp, rsp
    rbp = v19470;

    // 0x18155ca5d: sub rsp, 0x1f0
    rsp = 0x7fff001fec40;

    // 0x18155ca64: mov rdi, qword ptr [r12 + 0x198]
    rdi = v19285;

    // 0x18155ca93: mov r10, qword ptr [r12 + 0xc0]
    r10 = v17254;

    // 0x18155cab2: mov rsi, r10
    rsi = v19538;

    // 0x18155cab5: mov r11, r10
    r11 = v19538;

    // 0x18155cacb: imul rcx, rdx
    rcx = v19575;

    // 0x18155cafc: mov r8, rdi
    r8 = v19492;

    // 0x18155cb17: xor rax, qword ptr [r12 + 0x138]
    rax = t140;

    // 0x18155cb26: mov r14, r10
    r14 = v19538;

    // 0x18155cb39: mov rdx, rax
    rdx = v19704;

    // 0x18155cb6a: or rdx, rax
    rdx = v19783;

    // 0x18155cb81: mov rax, r10
    rax = v19538;

    // 0x18155cbae: add rax, qword ptr [r12 + 0x190]
    rax = v19863;

    // 0x18155cbbd: mov rax, qword ptr [r12]
    rax = v17879;

    // 0x18155cbc8: mov rax, qword ptr [r12 + 8]
    rax = v17892;

    // 0x18155cbd1: mov rax, qword ptr [r12 + 0x38]
    rax = v17905;

    // 0x18155cbdd: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18155cbe9: mov rax, qword ptr [r12 + 0x78]
    rax = v17996;

    // 0x18155cbf2: mov rax, qword ptr [r12 + 0x80]
    rax = v18009;

    // 0x18155cbfe: mov rax, qword ptr [r12 + 0xa0]
    rax = v17108;

    // 0x18155cc0a: mov rax, qword ptr [r12 + 0xc8]
    rax = v18176;

    // 0x18155cc16: mov rax, qword ptr [r12 + 0xf0]
    rax = v18324;

    // 0x18155cc25: mov rax, qword ptr [r12 + 0x120]
    rax = v18621;

    // 0x18155cc52: mov rax, qword ptr [r12 + 0x170]
    rax = v19057;

    // 0x18155cc8d: mov rdi, rbx
    rdi = v20081;

    // 0x18155cc90: xor rdi, rdx
    rdi = v20083;

    // 0x18155cc97: mov rcx, rdi
    rcx = v20094;

    // 0x18155cc9e: mov r8, rdi
    r8 = v20094;

    // 0x18155ccb2: mov rax, rbx
    rax = v20081;

    // 0x18155ccb5: xor rax, r9
    rax = v20123;

    // 0x18155ccbc: mov rcx, rax
    rcx = v20134;

    // 0x18155ccca: mov r12, rax
    r12 = v20134;

    // 0x18155ccfc: mov rdi, rbx
    rdi = v20081;

    // 0x18155ccff: xor rdi, rdx
    rdi = v20212;

    // 0x18155cd06: mov rcx, rdi
    rcx = v20223;

    // 0x18155cd0d: mov r9, rdi
    r9 = v20223;

    // 0x18155cd38: mov r9, rbx
    r9 = v20081;

    // 0x18155cd3b: xor r9, rdx
    r9 = v20279;

    // 0x18155cd42: mov rcx, r9
    rcx = v20290;

    // 0x18155cd49: mov r12, r9
    r12 = v20290;

    // 0x18155cd73: mov rax, rbx
    rax = v20081;

    // 0x18155cd7a: mov rdx, rbx
    rdx = v20081;

    // 0x18155cd92: sub rdi, rbx
    rdi = v20390;

    // 0x18155cdae: mov rdx, rbx
    rdx = v20081;

    // 0x18155cde1: imul r15, rax
    r15 = v19853;

    // 0x18155cdec: imul r8, qword ptr [rbp - 0x40]
    r8 = v20549;

    // 0x18155ce26: or rdx, rax
    rdx = v20638;

    // 0x18155ce29: mov rsi, rdx
    rsi = v20645;

    // 0x18155ce37: mov rdx, qword ptr [r8 + rax]
    rdx = v11610;

    // 0x18155ce42: mov rax, rdx
    rax = v20667;

    // 0x18155ce52: add rcx, rdx
    rcx = v20689;

    // 0x18155ce76: mov rax, r14
    rax = v20745;

    // 0x18155ce7d: mov rcx, rax
    rcx = v20754;

    // 0x18155ce8d: mov r15, r13
    r15 = v20765;

    // 0x18155ce90: add rax, rax
    rax = v20754;

    // 0x18155ce93: mov rdi, rcx
    rdi = v20761;

    // 0x18155ce9a: sub r13, rax
    r13 = v20765;

    // 0x18155cea7: mov r10, r8
    r10 = v20805;

    // 0x18155ceae: mov rax, r10
    rax = v20814;

    // 0x18155ceb1: sub r10, r8
    r10 = v20814;

    // 0x18155ceb4: sub r10, r8
    r10 = v20823;

    // 0x18155ced0: sub rax, r8
    rax = v20821;

    // 0x18155ced3: sub r15, rdi
    r15 = v20772;

    // 0x18155ced6: mov rdx, rax
    rdx = v20890;

    // 0x18155cedd: mov rsi, r13
    rsi = v20795;

    // 0x18155cee4: mov r11, r15
    r11 = v20898;

    // 0x18155ceeb: mov r12, rbx
    r12 = v20081;

    // 0x18155cefe: add r13, r10
    r13 = v20831;

    // 0x18155cf0b: mov rcx, r13
    rcx = v20958;

    // 0x18155cf21: add r15, rax
    r15 = v20890;

    // 0x18155cf28: add rax, r13
    rax = v20958;

    // 0x18155cf2b: add r15, r9
    r15 = v20977;

    // 0x18155cf2e: add r15, rdx
    r15 = v20908;

    // 0x18155cf31: add r11, rsi
    r11 = v20917;

    // 0x18155cf34: add r11, r15
    r11 = v21029;

    // 0x18155cf41: sub r11, rbx
    r11 = v21045;

    // 0x18155cf48: sub r11, rdx
    r11 = v21067;

    // 0x18155cf65: or r11, rax
    r11 = v21087;

    // 0x18155cf70: lea rdx, [r11 + rcx]
    rdx = v21133;

    // 0x18155cf95: mov rcx, qword ptr [rbp - 0x18]
    rcx = v20761;

    // 0x18155cf9d: or rcx, r8
    rcx = v21178;

    // 0x18155cfc2: add rcx, rbx
    rcx = v21252;

    // 0x18155cfd3: mov rax, rdx
    rax = v21250;

    // 0x18155cfff: mov rdx, r11
    rdx = v21119;

    // 0x18155d002: xor rdx, rax
    rdx = v21367;

    // 0x18155d009: mov rcx, rdx
    rcx = v21378;

    // 0x18155d010: mov r14, rdx
    r14 = v21378;

    // 0x18155d034: mov rdx, r11
    rdx = v21119;

    // 0x18155d037: xor rdx, rax
    rdx = v21434;

    // 0x18155d03e: mov rcx, rdx
    rcx = v21445;

    // 0x18155d045: mov r10, rdx
    r10 = v21445;

    // 0x18155d063: mov rsi, r11
    rsi = v21119;

    // 0x18155d066: xor rsi, rdx
    rsi = v21492;

    // 0x18155d06d: mov rcx, rsi
    rcx = v21503;

    // 0x18155d074: mov rax, rsi
    rax = v21503;

    // 0x18155d09f: xor r11, rdx
    r11 = v21559;

    // 0x18155d0a6: mov rcx, r11
    rcx = v21568;

    // 0x18155d0ad: mov rsi, r11
    rsi = v21568;

    // 0x18155d0b4: shr rsi, cl
    rsi = v21583;

    // 0x18155d0fa: imul r13, qword ptr [rbp - 0x20]
    r13 = v20852;

    // 0x18155d103: imul r13, qword ptr [rbp - 0x40]
    r13 = v21694;

    // 0x18155d10d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v19925;

    // 0x18155d11e: mov rcx, rdx
    rcx = v21708;

    // 0x18155d121: mov rsi, rdx
    rsi = v21708;

    // 0x18155d131: mov rax, rcx
    rax = v21749;

    // 0x18155d163: mov rsi, rcx
    rsi = v21818;

    // 0x18155d166: mov r8, rcx
    r8 = v21818;

    // 0x18155d170: mov rcx, rsi
    rcx = v21833;

    // 0x18155d177: mov r14, rsi
    r14 = v21833;

    // 0x18155d18e: or rdi, rax
    rdi = v21864;

    // 0x18155d198: imul r14, rdx
    r14 = 0x16ab4f4a86c1810b;

    // 0x18155d1a6: mov rdx, r8
    rdx = v21824;

    // 0x18155d1b0: mov rcx, rdx
    rcx = v21911;

    // 0x18155d1b7: mov rsi, rdx
    rsi = v21911;

    // 0x18155d1f7: mov rdx, r8
    rdx = v21824;

    // 0x18155d205: mov rcx, rdx
    rcx = v22035;

    // 0x18155d20c: mov rsi, rdx
    rsi = v22035;

    // 0x18155d244: mov rdx, r8
    rdx = v21824;

    // 0x18155d24e: mov rcx, rdx
    rcx = v22119;

    // 0x18155d255: mov rsi, rdx
    rsi = v22119;

    // 0x18155d25f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20645;

    // 0x18155d263: mov r8, qword ptr [r13 + rcx]
    r8 = v11610;

    // 0x18155d29e: mov r13, rax
    r13 = v22212;

    // 0x18155d2a1: mov rsi, r8
    rsi = v22150;

    // 0x18155d2af: mov r11, qword ptr [rbp - 0x38]
    r11 = v19964;

    // 0x18155d2b3: sub ebx, r11d
    rbx = t141;

    // 0x18155d2b6: mov edx, r11d
    rdx = t142;

    // 0x18155d2b9: neg edx
    rdx = t143;

    // 0x18155d2bb: and ebx, ecx
    rbx = t144;

    // 0x18155d2bd: mov rax, r8
    rax = v22150;

    // 0x18155d2c0: mov r10, r8
    r10 = v22150;

    // 0x18155d2d8: mov rcx, r11
    rcx = v22236;

    // 0x18155d2db: shr rcx, 0x18
    rcx = t145;

    // 0x18155d2e8: setne r8b
    r8 = t146;

    // 0x18155d2f0: seta dl
    rdx = t147;

    // 0x18155d2f3: add ecx, r8d
    rcx = t148;

    // 0x18155d2f6: sub eax, ecx
    rax = t149;

    // 0x18155d2f8: add eax, edx
    rax = t150;

    // 0x18155d2fa: and r15d, eax
    r15 = t151;

    // 0x18155d2fd: shl rax, 0x18
    rax = t152;

    // 0x18155d301: or rbx, rax
    rbx = t153;

    // 0x18155d304: mov edi, ecx
    rdi = t148;

    // 0x18155d306: neg edi
    rdi = t154;

    // 0x18155d30c: shr r11, 0x30
    r11 = t155;

    // 0x18155d310: mov rax, qword ptr [rbp - 0x48]
    rax = v19492;

    // 0x18155d32a: setne r9b
    r9 = t156;

    // 0x18155d32e: sete r12b
    r12 = t157;

    // 0x18155d332: and r12d, r8d
    r12 = t158;

    // 0x18155d335: or r12d, r9d
    r12 = t159;

    // 0x18155d33d: seta dil
    rdi = t160;

    // 0x18155d341: mov esi, edx
    rsi = t161;

    // 0x18155d343: sub esi, ecx
    rsi = t162;

    // 0x18155d34d: sete cl
    rcx = t163;

    // 0x18155d350: and ecx, edx
    rcx = t164;

    // 0x18155d352: or ecx, edi
    rcx = t165;

    // 0x18155d354: add r12d, r11d
    r12 = t166;

    // 0x18155d357: imul r12d, eax
    r12 = t167;

    // 0x18155d35b: add r12d, r10d
    r12 = t167;

    // 0x18155d35e: add r12d, ecx
    r12 = t168;

    // 0x18155d36b: and rbx, rax
    rbx = t169;

    // 0x18155d36e: shl r12, 0x30
    r12 = t170;

    // 0x18155d372: or rbx, r12
    rbx = t171;

    // 0x18155d37f: mov rsi, rbx
    rsi = v22582;

    // 0x18155d382: xor rsi, rdx
    rsi = t172;

    // 0x18155d385: imul rsi, rdx
    rsi = t173;

    // 0x18155d389: mov rcx, rsi
    rcx = v22600;

    // 0x18155d38c: shr rcx, 0x3c
    rcx = t174;

    // 0x18155d390: mov rax, rsi
    rax = v22600;

    // 0x18155d393: shr rax, 0x20
    rax = t175;

    // 0x18155d397: shr rax, cl
    rax = t176;

    // 0x18155d3a4: mov r8, rbx
    r8 = v22582;

    // 0x18155d3a7: xor r8, rdi
    r8 = t177;

    // 0x18155d3aa: imul r8, rdi
    r8 = t178;

    // 0x18155d3ae: mov rcx, r8
    rcx = v22640;

    // 0x18155d3b1: shr rcx, 0x3c
    rcx = t179;

    // 0x18155d3b5: mov r9, r8
    r9 = v22640;

    // 0x18155d3b8: shr r9, 0x20
    r9 = t180;

    // 0x18155d3bc: shr r9, cl
    r9 = t181;

    // 0x18155d3bf: xor rax, rsi
    rax = t182;

    // 0x18155d3c2: imul rax, rdx
    rax = t183;

    // 0x18155d3c6: xor r9, r8
    r9 = t184;

    // 0x18155d3c9: imul r9, rdi
    r9 = t185;

    // 0x18155d3cd: xor r9, rax
    r9 = t186;

    // 0x18155d3e1: setne sil
    rsi = t187;

    // 0x18155d3ec: sete dl
    rdx = t188;

    // 0x18155d3ef: mov r8d, edx
    r8 = t189;

    // 0x18155d402: mov rsi, rbx
    rsi = v22582;

    // 0x18155d405: xor rsi, rdx
    rsi = t190;

    // 0x18155d408: imul rsi, rdx
    rsi = t191;

    // 0x18155d40c: mov rcx, rsi
    rcx = v22758;

    // 0x18155d40f: shr rcx, 0x3c
    rcx = t192;

    // 0x18155d413: mov rdi, rsi
    rdi = v22758;

    // 0x18155d416: shr rdi, 0x20
    rdi = t193;

    // 0x18155d41a: shr rdi, cl
    rdi = t194;

    // 0x18155d41d: xor rdi, rsi
    rdi = t195;

    // 0x18155d420: imul rdi, rdx
    rdi = t196;

    // 0x18155d424: xor rdi, rax
    rdi = t197;

    // 0x18155d436: setne dl
    rdx = t198;

    // 0x18155d440: sete r9b
    r9 = t199;

    // 0x18155d452: mov rsi, rbx
    rsi = v22582;

    // 0x18155d455: xor rsi, rdx
    rsi = t200;

    // 0x18155d458: imul rsi, rdx
    rsi = t201;

    // 0x18155d45c: mov rcx, rsi
    rcx = v22852;

    // 0x18155d45f: shr rcx, 0x3c
    rcx = t202;

    // 0x18155d463: mov rdi, rsi
    rdi = v22852;

    // 0x18155d466: shr rdi, 0x20
    rdi = t203;

    // 0x18155d46a: shr rdi, cl
    rdi = t204;

    // 0x18155d46d: xor rdi, rsi
    rdi = t205;

    // 0x18155d470: imul rdi, rdx
    rdi = t206;

    // 0x18155d474: mov ecx, r9d
    rcx = t207;

    // 0x18155d477: and cl, r8b
    rcx = t208;

    // 0x18155d47a: xor rdi, rax
    rdi = t209;

    // 0x18155d48c: setne sil
    rsi = t210;

    // 0x18155d499: sete dl
    rdx = t211;

    // 0x18155d4a2: movzx ecx, cl
    rcx = t212;

    // 0x18155d4a5: and ecx, edx
    rcx = t213;

    // 0x18155d4a7: mov rsi, rcx
    rsi = v22955;

    // 0x18155d4b4: xor rbx, rdx
    rbx = t214;

    // 0x18155d4b7: imul rbx, rdx
    rbx = t215;

    // 0x18155d4bb: mov rcx, rbx
    rcx = v22973;

    // 0x18155d4be: shr rcx, 0x3c
    rcx = t216;

    // 0x18155d4c2: mov rdi, rbx
    rdi = v22973;

    // 0x18155d4c5: shr rdi, 0x20
    rdi = t217;

    // 0x18155d4c9: shr rdi, cl
    rdi = t218;

    // 0x18155d4cc: mov rcx, rsi
    rcx = v22962;

    // 0x18155d4cf: mov r9, rsi
    r9 = v22962;

    // 0x18155d4dd: or rcx, r13
    rcx = v23002;

    // 0x18155d4e0: imul rcx, qword ptr [rbp - 0x30]
    rcx = t219;

    // 0x18155d4e5: mov r10, rcx
    r10 = v23035;

    // 0x18155d4ef: xor rdi, rbx
    rdi = t220;

    // 0x18155d4f2: imul rdi, rdx
    rdi = t221;

    // 0x18155d4f6: mov r8, rdi
    r8 = v23059;

    // 0x18155d503: mov r12, qword ptr [rbp - 0x50]
    r12 = v19938;

    // 0x18155d507: mov rdi, r12
    rdi = v23067;

    // 0x18155d50a: xor rdi, rdx
    rdi = t222;

    // 0x18155d50d: imul rdi, rdx
    rdi = t223;

    // 0x18155d511: mov rcx, rdi
    rcx = v23078;

    // 0x18155d514: shr rcx, 0x3c
    rcx = t224;

    // 0x18155d518: mov rsi, rdi
    rsi = v23078;

    // 0x18155d51b: shr rsi, 0x20
    rsi = t225;

    // 0x18155d51f: shr rsi, cl
    rsi = t226;

    // 0x18155d522: xor r8, rax
    r8 = t227;

    // 0x18155d52c: xor rsi, rdi
    rsi = t228;

    // 0x18155d52f: imul rsi, rdx
    rsi = t229;

    // 0x18155d53d: mov rdi, r12
    rdi = v23067;

    // 0x18155d540: mov r15, r12
    r15 = v23067;

    // 0x18155d543: xor rdi, rax
    rdi = t230;

    // 0x18155d546: imul rdi, rax
    rdi = t231;

    // 0x18155d54a: mov rcx, rdi
    rcx = v23149;

    // 0x18155d54d: shr rcx, 0x3c
    rcx = t232;

    // 0x18155d551: mov rdx, rdi
    rdx = v23149;

    // 0x18155d554: shr rdx, 0x20
    rdx = t233;

    // 0x18155d558: shr rdx, cl
    rdx = t234;

    // 0x18155d55b: xor rdx, rdi
    rdx = t235;

    // 0x18155d55e: imul rdx, rax
    rdx = t236;

    // 0x18155d56d: sub rax, r10
    rax = t237;

    // 0x18155d570: imul rax, qword ptr [rbp - 0x40]
    rax = v23199;

    // 0x18155d586: add rax, r8
    rax = t238;

    // 0x18155d589: imul rax, r9
    rax = t239;

    // 0x18155d58d: xor rsi, rdx
    rsi = t240;

    // 0x18155d59c: xor rdi, rsi
    rdi = t241;

    // 0x18155d5a6: sete cl
    rcx = t242;

    // 0x18155d5a9: mov r8d, ecx
    r8 = t243;

    // 0x18155d5bc: mov rdi, r12
    rdi = v23067;

    // 0x18155d5bf: xor rdi, rsi
    rdi = t244;

    // 0x18155d5c2: imul rdi, rsi
    rdi = t245;

    // 0x18155d5c6: mov rcx, rdi
    rcx = v23293;

    // 0x18155d5c9: shr rcx, 0x3c
    rcx = t246;

    // 0x18155d5cd: mov r9, rdi
    r9 = v23293;

    // 0x18155d5d0: shr r9, 0x20
    r9 = t247;

    // 0x18155d5d4: shr r9, cl
    r9 = t248;

    // 0x18155d5d7: xor r9, rdi
    r9 = t249;

    // 0x18155d5da: imul r9, rsi
    r9 = t250;

    // 0x18155d5de: xor r9, rdx
    r9 = t251;

    // 0x18155d5eb: xor rcx, r9
    rcx = t252;

    // 0x18155d5f5: sete r10b
    r10 = t253;

    // 0x18155d607: mov rdi, r12
    rdi = v23067;

    // 0x18155d60a: xor rdi, rsi
    rdi = t254;

    // 0x18155d60d: imul rdi, rsi
    rdi = t255;

    // 0x18155d611: mov rcx, rdi
    rcx = v23377;

    // 0x18155d614: shr rcx, 0x3c
    rcx = t256;

    // 0x18155d618: mov r9, rdi
    r9 = v23377;

    // 0x18155d61b: shr r9, 0x20
    r9 = t257;

    // 0x18155d61f: shr r9, cl
    r9 = t258;

    // 0x18155d622: xor r9, rdi
    r9 = t259;

    // 0x18155d625: imul r9, rsi
    r9 = t260;

    // 0x18155d629: mov esi, r10d
    rsi = t261;

    // 0x18155d62c: and sil, r8b
    rsi = t262;

    // 0x18155d62f: xor r9, rdx
    r9 = t263;

    // 0x18155d63e: xor r12, r9
    r12 = t264;

    // 0x18155d641: sete bl
    rbx = t265;

    // 0x18155d654: mov r10, r15
    r10 = v23140;

    // 0x18155d657: xor r10, r9
    r10 = t266;

    // 0x18155d65a: imul r10, r9
    r10 = t267;

    // 0x18155d65e: mov rcx, r10
    rcx = v23470;

    // 0x18155d661: shr rcx, 0x3c
    rcx = t268;

    // 0x18155d665: mov rdi, r10
    rdi = v23470;

    // 0x18155d668: shr rdi, 0x20
    rdi = t269;

    // 0x18155d66c: shr rdi, cl
    rdi = t270;

    // 0x18155d66f: xor rdi, r10
    rdi = t271;

    // 0x18155d672: imul rdi, r9
    rdi = t272;

    // 0x18155d676: xor rdi, rdx
    rdi = t273;

    // 0x18155d680: mov r9, rdi
    r9 = v23510;

    // 0x18155d683: sub r9, rax
    r9 = t274;

    // 0x18155d686: movabs r10, 0x524a515aa4726323
    r10 = 0x524a515aa4726323;

    // 0x18155d690: mov rdx, qword ptr [rbp - 0x28]
    rdx = v21824;

    // 0x18155d69b: mov rcx, rdx
    rcx = v23549;

    // 0x18155d6a2: mov rdi, rdx
    rdi = v23549;

    // 0x18155d6a5: mov r8, rdx
    r8 = v23549;

    // 0x18155d6ac: shr rdi, cl
    rdi = v23566;

    // 0x18155d6b9: add rdx, r9
    rdx = t275;

    // 0x18155d6cd: movzx ecx, sil
    rcx = t276;

    // 0x18155d6d1: and ecx, ebx
    rcx = t277;

    // 0x18155d6d7: imul rdx, rcx
    rdx = t278;

    // 0x18155d6db: add rdx, rax
    rdx = t279;

    // 0x18155d6de: mov rax, rdi
    rax = v23601;

    // 0x18155d6e1: sub rax, rdx
    rax = t280;

    // 0x18155d6ee: add r11, rax
    r11 = t281;

    // 0x18155d6fb: mov r9, r15
    r9 = v23140;

    // 0x18155d6fe: xor r9, rsi
    r9 = t282;

    // 0x18155d701: imul r9, rsi
    r9 = t283;

    // 0x18155d705: mov rcx, r9
    rcx = v23685;

    // 0x18155d708: shr rcx, 0x3c
    rcx = t284;

    // 0x18155d70c: mov rax, r9
    rax = v23685;

    // 0x18155d70f: shr rax, 0x20
    rax = t285;

    // 0x18155d713: shr rax, cl
    rax = t286;

    // 0x18155d71a: add r11, rdx
    r11 = v23646;

    // 0x18155d71d: xor rax, r9
    rax = t287;

    // 0x18155d720: imul rax, rsi
    rax = t288;

    // 0x18155d72e: mov rsi, r15
    rsi = v23140;

    // 0x18155d731: mov rdi, r15
    rdi = v23140;

    // 0x18155d734: xor rsi, rdx
    rsi = t289;

    // 0x18155d737: imul rsi, rdx
    rsi = t290;

    // 0x18155d73b: mov rcx, rsi
    rcx = v23750;

    // 0x18155d73e: shr rcx, 0x3c
    rcx = t291;

    // 0x18155d742: mov r9, rsi
    r9 = v23750;

    // 0x18155d745: shr r9, 0x20
    r9 = t292;

    // 0x18155d749: shr r9, cl
    r9 = t293;

    // 0x18155d74c: xor r9, rsi
    r9 = t294;

    // 0x18155d74f: imul r9, rdx
    r9 = t295;

    // 0x18155d753: mov r13, qword ptr [rbp - 0x48]
    r13 = v19492;

    // 0x18155d75a: mov r15, qword ptr [rbp - 0x40]
    r15 = v19525;

    // 0x18155d765: movabs rsi, 0xd0033a7a93385b71
    rsi = 0xd0033a7a93385b71;

    // 0x18155d76f: mov rdx, rsi
    rdx = v23814;

    // 0x18155d772: sub rdx, r11
    rdx = t296;

    // 0x18155d775: imul rdx, rcx
    rdx = v23818;

    // 0x18155d779: xor r9, rax
    r9 = t297;

    // 0x18155d77c: movabs rcx, 0x9e81d1adf91325bd
    rcx = 0x9e81d1adf91325bd;

    // 0x180402938: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x18040293d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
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
    *(uint8_t*)0x7fff001fee7f = t305;
    *(uint8_t*)0x7fff001fee7e = t306;
    *(uint8_t*)0x7fff001fee7d = t307;
    *(uint8_t*)0x7fff001fee7c = t308;
    *(uint8_t*)0x7fff001fee7b = t309;
    *(uint8_t*)0x7fff001fee7a = t310;
    *(uint8_t*)0x7fff001fee79 = t311;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t319;
    *(uint8_t*)0x7fff001feebe = t320;
    *(uint8_t*)0x7fff001feebd = t321;
    *(uint8_t*)0x7fff001feebc = t322;
    *(uint8_t*)0x7fff001feebb = t323;
    *(uint8_t*)0x7fff001feeba = t324;
    *(uint8_t*)0x7fff001feeb9 = t325;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t326;
    *(uint8_t*)0x7fff001feec6 = t327;
    *(uint8_t*)0x7fff001feec5 = t328;
    *(uint8_t*)0x7fff001feec4 = t329;
    *(uint8_t*)0x7fff001feec3 = t330;
    *(uint8_t*)0x7fff001feec2 = t331;
    *(uint8_t*)0x7fff001feec1 = t332;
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
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t333;
    *(uint8_t*)0x7fff001feee6 = t334;
    *(uint8_t*)0x7fff001feee5 = t335;
    *(uint8_t*)0x7fff001feee4 = t336;
    *(uint8_t*)0x7fff001feee3 = t337;
    *(uint8_t*)0x7fff001feee2 = t338;
    *(uint8_t*)0x7fff001feee1 = t339;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t340;
    *(uint8_t*)0x7fff001feefe = t341;
    *(uint8_t*)0x7fff001feefd = t342;
    *(uint8_t*)0x7fff001feefc = t343;
    *(uint8_t*)0x7fff001feefb = t344;
    *(uint8_t*)0x7fff001feefa = t345;
    *(uint8_t*)0x7fff001feef9 = t346;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t347;
    *(uint8_t*)0x7fff001fef0e = t348;
    *(uint8_t*)0x7fff001fef0d = t349;
    *(uint8_t*)0x7fff001fef0c = t350;
    *(uint8_t*)0x7fff001fef0b = t351;
    *(uint8_t*)0x7fff001fef0a = t352;
    *(uint8_t*)0x7fff001fef09 = t353;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t354;
    *(uint8_t*)0x7fff001fef36 = t355;
    *(uint8_t*)0x7fff001fef35 = t356;
    *(uint8_t*)0x7fff001fef34 = t357;
    *(uint8_t*)0x7fff001fef33 = t358;
    *(uint8_t*)0x7fff001fef32 = t359;
    *(uint8_t*)0x7fff001fef31 = t360;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t361;
    *(uint8_t*)0x7fff001fef66 = t362;
    *(uint8_t*)0x7fff001fef65 = t363;
    *(uint8_t*)0x7fff001fef64 = t364;
    *(uint8_t*)0x7fff001fef63 = t365;
    *(uint8_t*)0x7fff001fef62 = t366;
    *(uint8_t*)0x7fff001fef61 = t367;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t368;
    *(uint8_t*)0x7fff001fef7e = t369;
    *(uint8_t*)0x7fff001fef7d = t370;
    *(uint8_t*)0x7fff001fef7c = t371;
    *(uint8_t*)0x7fff001fef7b = t372;
    *(uint8_t*)0x7fff001fef7a = t373;
    *(uint8_t*)0x7fff001fef79 = t374;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t375;
    *(uint8_t*)0x7fff001fefbe = t376;
    *(uint8_t*)0x7fff001fefbd = t377;
    *(uint8_t*)0x7fff001fefbc = t378;
    *(uint8_t*)0x7fff001fefbb = t379;
    *(uint8_t*)0x7fff001fefba = t380;
    *(uint8_t*)0x7fff001fefb9 = t381;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x180402947: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812ba3fa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812ba40b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18074bc5d: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18074bc75: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x18074bc8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa8c44c0dc5099b83;

    // 0x18074bc9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa8c44c0dc5099b84;

    // 0x18074bca7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2840;

    // 0x18074bcb3: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v2855;

    // 0x18074bcc7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x18074bd02: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v2927;

    // 0x18074bd1d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2957;

    // 0x18074bd2a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2970;

    // 0x18074bdaf: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v3007;

    // 0x18074bde5: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v3124;

    // 0x18074be08: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t382;
    *(uint8_t*)0x7fff001fecae = t383;
    *(uint8_t*)0x7fff001fecad = t384;
    *(uint8_t*)0x7fff001fecac = t385;
    *(uint8_t*)0x7fff001fecab = t386;
    *(uint8_t*)0x7fff001fecaa = t387;
    *(uint8_t*)0x7fff001feca9 = t388;
    *(uint64_t*)0x7fff001feca8 = v3230;

    // 0x18074be51: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074be82: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x18074be8d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3383;

    // 0x18074be99: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t389;
    *(uint8_t*)0x7fff001fecc6 = t390;
    *(uint8_t*)0x7fff001fecc5 = t391;
    *(uint8_t*)0x7fff001fecc4 = t392;
    *(uint8_t*)0x7fff001fecc3 = t393;
    *(uint8_t*)0x7fff001fecc2 = t394;
    *(uint8_t*)0x7fff001fecc1 = t395;
    *(uint64_t*)0x7fff001fecc0 = v3396;

    // 0x18074bea5: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v3409;

    // 0x18074beb1: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t396;
    *(uint8_t*)0x7fff001fecbe = t397;
    *(uint8_t*)0x7fff001fecbd = t398;
    *(uint8_t*)0x7fff001fecbc = t399;
    *(uint8_t*)0x7fff001fecbb = t400;
    *(uint8_t*)0x7fff001fecba = t401;
    *(uint8_t*)0x7fff001fecb9 = t402;
    *(uint64_t*)0x7fff001fecb8 = v3422;

    // 0x18074bec0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t403;
    *(uint8_t*)0x7fff001fecb6 = t404;
    *(uint8_t*)0x7fff001fecb5 = t405;
    *(uint8_t*)0x7fff001fecb4 = t406;
    *(uint8_t*)0x7fff001fecb3 = t407;
    *(uint8_t*)0x7fff001fecb2 = t408;
    *(uint8_t*)0x7fff001fecb1 = t409;
    *(uint64_t*)0x7fff001fecb0 = v3435;

    // 0x18074becf: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t410;
    *(uint8_t*)0x7fff001feca6 = t411;
    *(uint8_t*)0x7fff001feca5 = t412;
    *(uint8_t*)0x7fff001feca4 = t413;
    *(uint8_t*)0x7fff001feca3 = t414;
    *(uint8_t*)0x7fff001feca2 = t415;
    *(uint8_t*)0x7fff001feca1 = t416;
    *(uint64_t*)0x7fff001feca0 = v3448;

    // 0x18074bede: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t417;
    *(uint8_t*)0x7fff001fec9e = t418;
    *(uint8_t*)0x7fff001fec9d = t419;
    *(uint8_t*)0x7fff001fec9c = t420;
    *(uint8_t*)0x7fff001fec9b = t421;
    *(uint8_t*)0x7fff001fec9a = t422;
    *(uint8_t*)0x7fff001fec99 = t423;
    *(uint64_t*)0x7fff001fec98 = v3461;

    // 0x18074c014: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3476;

    // 0x18074c01e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18074c02b: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c03f: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c07d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4028;

    // 0x18074c105: mov qword ptr [rcx + rax], r12
    *(uint64_t*)0x7fff001fec60 = v4087;

    // 0x18074c12f: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4124;

    // 0x18074c152: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v4114;

    // 0x18074c1de: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4439;

    // 0x18074c1ef: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4316;

    // 0x18074c215: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4412;

    // 0x18074c22b: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4548;

    // 0x18074c275: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c27c: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4652;

    // 0x18074c28a: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4669;

    // 0x18074c2a4: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4710;

    // 0x18074c2ec: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4796;

    // 0x18074c2f7: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v4815;

    // 0x18074c30b: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v4832;

    // 0x18074c31f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4852;

    // 0x18074c32c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4873;

    // 0x18074c334: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4892;

    // 0x18074c345: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18074c35e: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v4087;

    // 0x18074c369: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v4953;

    // 0x18074c372: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c390: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c399: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c3c2: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v5084;

    // 0x18074c3f5: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5137;

    // 0x18074c413: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5166;

    // 0x18074c421: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5208;

    // 0x18074c438: mov dword ptr [rbp - 0xe4], r9d
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x18074c444: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v5285;

    // 0x18074c452: mov dword ptr [rbp - 0xdc], edi
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x18074c45b: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5327;

    // 0x18074c477: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v5362;

    // 0x18074c482: mov dword ptr [rbp - 0xcc], esi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x18074c48b: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18074c494: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18074c4a0: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18074c4a6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5117;

    // 0x18074c4bf: mov dword ptr [rbp - 0xd4], ecx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x18074c4c8: mov dword ptr [rbp - 0xec], edx
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x18074c4d1: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v5517;

    // 0x18074c4e9: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18074c4f5: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5571;

    // 0x18074c509: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c50e: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v5623;

    // 0x18074c524: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c52a: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18074c546: mov dword ptr [rbp - 0xc4], r9d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x18074c55a: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18074c576: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c583: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c5a1: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c611: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c624: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c62d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c663: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c674: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c6b6: cmp dword ptr [rbp - 0xec], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c6df: cmp edi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c6e5: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6344;

    // 0x18074c6f5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c701: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6405;

    // 0x18074c71a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6442;

    // 0x18074c72e: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6478;

    // 0x18074c735: mov dword ptr [rbp - 0x88], ebx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18074c745: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x18074c74d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6531;

    // 0x18074c756: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074c8ed: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7051;

    // 0x18074c8fa: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7080;

    // 0x18074c91c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7110;

    // 0x18074c998: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7250;

    // 0x18074ca6d: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v7487;

    // 0x18074ca74: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v7282;

    // 0x18074ca81: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7515;

    // 0x18074caca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa050fee9bee36c13;

    // 0x18074cada: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7628;

    // 0x18074cb10: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v7706;

    // 0x18074cbf6: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v7966;

    // 0x18074cc05: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7993;

    // 0x18074cc0c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8006;

    // 0x18074cc50: movups xmmword ptr [rcx + r14], xmm0
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x18074cc6e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xba5d36147b235b9;

    // 0x18074ccef: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8278;

    // 0x18074cd16: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8339;

    // 0x18074cd1d: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v8358;

    // 0x18074cd45: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cd4c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074cd75: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cdd3: cmp dword ptr [rbp - 0xf0], ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074cddf: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x18074cdf7: mov qword ptr [r9 + rcx], rdi
    *(uint64_t*)0x7fff001fec60 = v8699;

    // 0x18074ce18: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074ce2c: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074ce64: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v8254;

    // 0x18074ce7f: mov qword ptr [r15], r11
    *(uint64_t*)0x7fff001fee40 = v8358;

    // 0x18074ce82: mov qword ptr [r15 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t424;
    *(uint8_t*)0x7fff001fee7e = t425;
    *(uint8_t*)0x7fff001fee7d = t426;
    *(uint8_t*)0x7fff001fee7c = t427;
    *(uint8_t*)0x7fff001fee7b = t428;
    *(uint8_t*)0x7fff001fee7a = t429;
    *(uint8_t*)0x7fff001fee79 = t430;
    *(uint64_t*)0x7fff001fee78 = v8915;

    // 0x18074cec3: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t431;
    *(uint8_t*)0x7fff001feebe = t432;
    *(uint8_t*)0x7fff001feebd = t433;
    *(uint8_t*)0x7fff001feebc = t434;
    *(uint8_t*)0x7fff001feebb = t435;
    *(uint8_t*)0x7fff001feeba = t436;
    *(uint8_t*)0x7fff001feeb9 = t437;
    *(uint64_t*)0x7fff001feeb8 = v9014;

    // 0x18074cee0: cmp ecx, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cef7: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18074cf8d: mov qword ptr [r15 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t438;
    *(uint8_t*)0x7fff001feec6 = t439;
    *(uint8_t*)0x7fff001feec5 = t440;
    *(uint8_t*)0x7fff001feec4 = t441;
    *(uint8_t*)0x7fff001feec3 = t442;
    *(uint8_t*)0x7fff001feec2 = t443;
    *(uint8_t*)0x7fff001feec1 = t444;
    *(uint64_t*)0x7fff001feec0 = v9301;

    // 0x18074cfc6: mov qword ptr [r15 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t445;
    *(uint8_t*)0x7fff001fef0e = t446;
    *(uint8_t*)0x7fff001fef0d = t447;
    *(uint8_t*)0x7fff001fef0c = t448;
    *(uint8_t*)0x7fff001fef0b = t449;
    *(uint8_t*)0x7fff001fef0a = t450;
    *(uint8_t*)0x7fff001fef09 = t451;
    *(uint64_t*)0x7fff001fef08 = v9391;

    // 0x18074d006: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t452;
    *(uint8_t*)0x7fff001fef36 = t453;
    *(uint8_t*)0x7fff001fef35 = t454;
    *(uint8_t*)0x7fff001fef34 = t455;
    *(uint8_t*)0x7fff001fef33 = t456;
    *(uint8_t*)0x7fff001fef32 = t457;
    *(uint8_t*)0x7fff001fef31 = t458;
    *(uint64_t*)0x7fff001fef30 = v9463;

    // 0x18074d10f: mov qword ptr [r15 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v9764;

    // 0x18074d166: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9867;

    // 0x18074d18b: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9908;

    // 0x1803db291: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10083;

    // 0x180058cf0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v10102;

    // 0x180058d01: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x2d;
    *(uint8_t*)0x7fff001fefe6 = 0x79;
    *(uint8_t*)0x7fff001fefe5 = 0x59;
    *(uint8_t*)0x7fff001fefe4 = 0x38;
    *(uint8_t*)0x7fff001fefe3 = 0x1c;
    *(uint8_t*)0x7fff001fefe2 = 0x75;
    *(uint8_t*)0x7fff001fefe1 = 0x44;
    *(uint64_t*)0x7fff001fefe0 = v10123;

    // 0x18111c864: push rbp
    *(uint64_t*)0x7fff001fee30 = v10079;

    // 0x18111c88f: cmp rdx, 0x68
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111c98f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111c99f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10531;

    // 0x18111c9ab: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v10548;

    // 0x18111c9bb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd33a979fefe2b53d;

    // 0x18111c9c1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10578;

    // 0x18111c9d2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd33a979fefe2b53e;

    // 0x18111ca90: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v10672;

    // 0x18111cb12: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v10608;

    // 0x18111cb3d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v11015;

    // 0x18111cb73: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11060;

    // 0x18111cb94: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11098;

    // 0x18111cbb2: mov qword ptr [rbp - 0x270], r8
    *(uint8_t*)0x7fff001febc7 = 0xd4;
    *(uint8_t*)0x7fff001febc6 = 0x11;
    *(uint8_t*)0x7fff001febc5 = 0xd7;
    *(uint8_t*)0x7fff001febc4 = 0xb4;
    *(uint8_t*)0x7fff001febc3 = 0xd7;
    *(uint8_t*)0x7fff001febc2 = 0x53;
    *(uint8_t*)0x7fff001febc1 = 0x5a;
    *(uint64_t*)0x7fff001febc0 = v11128;

    // 0x18111cbbd: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v11147;

    // 0x18111cbcb: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v11164;

    // 0x18111cbd8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11185;

    // 0x18111cbe7: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v11203;

    // 0x18111cbfa: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t459;
    *(uint8_t*)0x7fff001fed8e = t460;
    *(uint8_t*)0x7fff001fed8d = t461;
    *(uint8_t*)0x7fff001fed8c = t462;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v11220;

    // 0x18111cc14: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x1;
    *(uint8_t*)0x7fff001feb53 = 0x7f;
    *(uint8_t*)0x7fff001feb52 = 0xff;
    *(uint8_t*)0x7fff001feb51 = 0xb6;
    *(uint64_t*)0x7fff001feb50 = v11245;

    // 0x18111cc23: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11264;

    // 0x18111cc2e: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v11279;

    // 0x18111cc42: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11299;

    // 0x18111cc5e: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v11335;

    // 0x18111cc7e: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xfe945400;

    // 0x18111cc93: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfe86515a;

    // 0x18111cc9c: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x179aea6;

    // 0x18111ccfa: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v10065;

    // 0x18111cd0f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t466;
    *(uint8_t*)0x7fff001fedde = t467;
    *(uint8_t*)0x7fff001feddd = t468;
    *(uint8_t*)0x7fff001feddc = t469;
    *(uint8_t*)0x7fff001feddb = t470;
    *(uint8_t*)0x7fff001fedda = t471;
    *(uint8_t*)0x7fff001fedd9 = t472;
    *(uint64_t*)0x7fff001fedd8 = v11584;

    // 0x18111cd18: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t473;
    *(uint8_t*)0x7fff001fed5e = t474;
    *(uint8_t*)0x7fff001fed5d = t475;
    *(uint8_t*)0x7fff001fed5c = t476;
    *(uint8_t*)0x7fff001fed5b = t477;
    *(uint8_t*)0x7fff001fed5a = t478;
    *(uint8_t*)0x7fff001fed59 = t479;
    *(uint64_t*)0x7fff001fed58 = v11597;

    // 0x18111cd24: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11610;

    // 0x18111cd30: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11623;

    // 0x18111cd3c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v11636;

    // 0x18111cd48: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11649;

    // 0x18111cd54: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v11662;

    // 0x18111cd60: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v11675;

    // 0x18111cd6c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v11688;

    // 0x18111cd7b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t487;
    *(uint8_t*)0x7fff001fed4e = t488;
    *(uint8_t*)0x7fff001fed4d = t489;
    *(uint8_t*)0x7fff001fed4c = t490;
    *(uint8_t*)0x7fff001fed4b = t491;
    *(uint8_t*)0x7fff001fed4a = t492;
    *(uint8_t*)0x7fff001fed49 = t493;
    *(uint64_t*)0x7fff001fed48 = v11701;

    // 0x18111cd8a: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11714;

    // 0x18111cd99: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11727;

    // 0x18111cda8: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = t494;
    *(uint8_t*)0x7fff001febe6 = t495;
    *(uint8_t*)0x7fff001febe5 = t496;
    *(uint8_t*)0x7fff001febe4 = t497;
    *(uint8_t*)0x7fff001febe3 = t498;
    *(uint8_t*)0x7fff001febe2 = t499;
    *(uint8_t*)0x7fff001febe1 = t500;
    *(uint64_t*)0x7fff001febe0 = v11740;

    // 0x18111cdb7: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v11753;

    // 0x18111cdc6: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v11766;

    // 0x18111cdd5: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = t501;
    *(uint8_t*)0x7fff001febbe = t502;
    *(uint8_t*)0x7fff001febbd = t503;
    *(uint8_t*)0x7fff001febbc = t504;
    *(uint8_t*)0x7fff001febbb = t505;
    *(uint8_t*)0x7fff001febba = t506;
    *(uint8_t*)0x7fff001febb9 = t507;
    *(uint64_t*)0x7fff001febb8 = v11779;

    // 0x18111cde4: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v11792;

    // 0x18111cdf3: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v11805;

    // 0x18111ce02: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t508;
    *(uint8_t*)0x7fff001fed66 = t509;
    *(uint8_t*)0x7fff001fed65 = t510;
    *(uint8_t*)0x7fff001fed64 = t511;
    *(uint8_t*)0x7fff001fed63 = t512;
    *(uint8_t*)0x7fff001fed62 = t513;
    *(uint8_t*)0x7fff001fed61 = t514;
    *(uint64_t*)0x7fff001fed60 = v11818;

    // 0x18111ce11: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v11831;

    // 0x18111ce20: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v11844;

    // 0x18111ce2f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t515;
    *(uint8_t*)0x7fff001fedf6 = t516;
    *(uint8_t*)0x7fff001fedf5 = t517;
    *(uint8_t*)0x7fff001fedf4 = t518;
    *(uint8_t*)0x7fff001fedf3 = t519;
    *(uint8_t*)0x7fff001fedf2 = t520;
    *(uint8_t*)0x7fff001fedf1 = t521;
    *(uint64_t*)0x7fff001fedf0 = v11857;

    // 0x18111ce3b: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11870;

    // 0x18111ce4a: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11883;

    // 0x18111ce59: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t522;
    *(uint8_t*)0x7fff001feb86 = t523;
    *(uint8_t*)0x7fff001feb85 = t524;
    *(uint8_t*)0x7fff001feb84 = t525;
    *(uint8_t*)0x7fff001feb83 = t526;
    *(uint8_t*)0x7fff001feb82 = t527;
    *(uint8_t*)0x7fff001feb81 = t528;
    *(uint64_t*)0x7fff001feb80 = v11896;

    // 0x18111ce68: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11909;

    // 0x18111ce77: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v11922;

    // 0x18111ce86: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v11935;

    // 0x18111ce95: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v11948;

    // 0x18111cea4: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t529;
    *(uint8_t*)0x7fff001feb5e = t530;
    *(uint8_t*)0x7fff001feb5d = t531;
    *(uint8_t*)0x7fff001feb5c = t532;
    *(uint8_t*)0x7fff001feb5b = t533;
    *(uint8_t*)0x7fff001feb5a = t534;
    *(uint8_t*)0x7fff001feb59 = t535;
    *(uint64_t*)0x7fff001feb58 = v11961;

    // 0x18111ceab: mov dword ptr [rdi + rax], ebx
    *(uint32_t*)0x7fff001fecd0 = 0x3;

    // 0x18111cefe: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v11514;

    // 0x18111cf78: mov dword ptr [rbp - 0x44], r13d
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x18111cfbb: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12317;

    // 0x18111cfcf: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb244378f377b6ec5;

    // 0x18111cfd8: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v12357;

    // 0x18111cfeb: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb244378f377b6ec6;

    // 0x18111d00e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12399;

    // 0x18111d02a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12434;

    // 0x18111d04c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v12490;

    // 0x18111d09d: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x5ef91e0ec730bd7c;

    // 0x18111d0a3: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12601;

    // 0x18111d0a7: movups xmmword ptr [r11 + rdx], xmm0
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint8_t*)0x7fff001feb48 = 0x0;
    *(uint128_t*)0x7fff001feb40 = 0x0;

    // 0x18111d30e: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13194;

    // 0x18111d34d: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v13258;

    // 0x18111d38c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v13322;

    // 0x18111d3b4: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v11054;

    // 0x18111d3e8: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v12441;

    // 0x18111d4b0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13634;

    // 0x18111d555: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v13812;

    // 0x18111d563: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t536;
    *(uint8_t*)0x7fff001fec26 = t537;
    *(uint8_t*)0x7fff001fec25 = t538;
    *(uint8_t*)0x7fff001fec24 = t539;
    *(uint8_t*)0x7fff001fec23 = t540;
    *(uint8_t*)0x7fff001fec22 = t541;
    *(uint8_t*)0x7fff001fec21 = t542;
    *(uint64_t*)0x7fff001fec20 = v13829;

    // 0x18111d582: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v13860;

    // 0x18111d58c: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x2c;
    *(uint8_t*)0x7fff001fec2e = 0x14;
    *(uint8_t*)0x7fff001fec2d = 0x4e;
    *(uint8_t*)0x7fff001fec2c = 0x7e;
    *(uint8_t*)0x7fff001fec2b = 0xd8;
    *(uint8_t*)0x7fff001fec2a = 0x44;
    *(uint8_t*)0x7fff001fec29 = 0xcf;
    *(uint64_t*)0x7fff001fec28 = v13875;

    // 0x18111d596: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x2c;
    *(uint8_t*)0x7fff001fec3e = 0x14;
    *(uint8_t*)0x7fff001fec3d = 0x4e;
    *(uint8_t*)0x7fff001fec3c = 0x7e;
    *(uint8_t*)0x7fff001fec3b = 0xd8;
    *(uint8_t*)0x7fff001fec3a = 0x44;
    *(uint8_t*)0x7fff001fec39 = 0xcf;
    *(uint64_t*)0x7fff001fec38 = v13894;

    // 0x18111d5a0: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = 0x2c;
    *(uint8_t*)0x7fff001fec1e = 0x14;
    *(uint8_t*)0x7fff001fec1d = 0x4e;
    *(uint8_t*)0x7fff001fec1c = 0x7e;
    *(uint8_t*)0x7fff001fec1b = 0xd8;
    *(uint8_t*)0x7fff001fec1a = 0x44;
    *(uint8_t*)0x7fff001fec19 = 0xcf;
    *(uint64_t*)0x7fff001fec18 = v13913;

    // 0x18111d5ab: mov qword ptr [rbp - 0x1c8], r11
    *(uint64_t*)0x7fff001fec68 = v13932;

    // 0x18111d5b9: mov edx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x18111d5c0: and edx, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x18111d5c2: mov dword ptr [rbp - 0xf8], edx
    *(uint8_t*)0x7fff001fed3b = t545;
    *(uint8_t*)0x7fff001fed3a = t546;
    *(uint8_t*)0x7fff001fed39 = t547;
    *(uint32_t*)0x7fff001fed38 = v13954;

    // 0x18111d5cd: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t543;

    // 0x18111d5d1: and r9d, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x18111d5db: mov edx, r10d
    *(bytes<0>*)<sym> = t549;

    // 0x18111d5e1: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t550;
    *(uint8_t*)0x7fff001feca6 = t551;
    *(uint8_t*)0x7fff001feca5 = t552;
    *(uint8_t*)0x7fff001feca4 = t553;
    *(uint8_t*)0x7fff001feca3 = t554;
    *(uint8_t*)0x7fff001feca2 = t555;
    *(uint8_t*)0x7fff001feca1 = t556;
    *(uint64_t*)0x7fff001feca0 = v13991;

    // 0x18111d5e8: and edx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x18111d5ea: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = t558;
    *(uint8_t*)0x7fff001fed36 = t559;
    *(uint8_t*)0x7fff001fed35 = t560;
    *(uint8_t*)0x7fff001fed34 = t561;
    *(uint32_t*)0x7fff001fed34 = v14014;

    // 0x18111d604: cmp edi, r9d
    *(bytes<0>*)<sym> = t562;

    // 0x18111d60a: lea edi, [rcx + rbx]
    *(bytes<0>*)<sym> = t563;

    // 0x18111d61a: and ebx, r11d
    *(bytes<0>*)<sym> = t564;

    // 0x18111d627: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = t565;
    *(uint8_t*)0x7fff001fec9e = t566;
    *(uint8_t*)0x7fff001fec9d = t567;
    *(uint8_t*)0x7fff001fec9c = t568;
    *(uint8_t*)0x7fff001fec9b = t569;
    *(uint8_t*)0x7fff001fec9a = t570;
    *(uint8_t*)0x7fff001fec99 = t571;
    *(uint64_t*)0x7fff001fec98 = v14105;

    // 0x18111d635: add r10d, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x18111d63b: cmp edx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x18111d643: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t564;

    // 0x18111d64c: and edx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x18111d64e: or edx, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x18111d651: add edx, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x18111d668: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t577;
    *(uint8_t*)0x7fff001fec7e = t578;
    *(uint8_t*)0x7fff001fec7d = t579;
    *(uint8_t*)0x7fff001fec7c = t580;
    *(uint8_t*)0x7fff001fec7b = t581;
    *(uint8_t*)0x7fff001fec7a = t582;
    *(uint8_t*)0x7fff001fec79 = t583;
    *(uint64_t*)0x7fff001fec78 = v14215;

    // 0x18111d6c3: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v14317;

    // 0x18111d741: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v14462;

    // 0x18111d748: mov qword ptr [rbp - 0x1d8], r15
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13810;

    // 0x18111d759: mov qword ptr [rbp - 0x1a0], r13
    *(uint64_t*)0x7fff001fec90 = v14500;

    // 0x18111d76d: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v14523;

    // 0x18111d7aa: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v14597;

    // 0x18111d82c: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v14744;

    // 0x18111d8a4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14886;

    // 0x18111d8d1: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v14950;

    // 0x18111d8ee: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd10011e097421ee0;

    // 0x18111d8f8: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v14993;

    // 0x18111d93b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x866367c295e52f5a;

    // 0x18111d942: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18111d98d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x399992a77adbb2df;

    // 0x18111d995: mov dword ptr [rbp - 0xf4], edx
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x18111d9cd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v15246;

    // 0x18111d9db: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0xc9;
    *(uint8_t*)0x7fff001fec66 = 0xfb;
    *(uint8_t*)0x7fff001fec65 = 0x5e;
    *(uint8_t*)0x7fff001fec64 = 0xf1;
    *(uint8_t*)0x7fff001fec63 = 0xed;
    *(uint8_t*)0x7fff001fec62 = 0xa1;
    *(uint8_t*)0x7fff001fec61 = 0xd8;
    *(uint64_t*)0x7fff001fec60 = v15267;

    // 0x18111d9eb: mov qword ptr [rbp - 0x168], r11
    *(uint64_t*)0x7fff001fecc8 = v14967;

    // 0x18111da08: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15329;

    // 0x18111da14: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v15351;

    // 0x18111da98: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v15499;

    // 0x18111dab0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd8c1b0d23107b002;

    // 0x18111dab7: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18111daf9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc418c545e70a0614;

    // 0x18111daff: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v15616;

    // 0x18111db4a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x95916ad84f4012a;

    // 0x18111db83: mov qword ptr [rbp - 0x1c0], r14
    *(uint64_t*)0x7fff001fec70 = v15780;

    // 0x18111dbd3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15879;

    // 0x18111dbda: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v15903;

    // 0x18111dc26: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v15990;

    // 0x18111dc31: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v16014;

    // 0x18111dc42: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t584;
    *(uint8_t*)0x7fff001fed76 = t585;
    *(uint8_t*)0x7fff001fed75 = t586;
    *(uint8_t*)0x7fff001fed74 = t587;
    *(uint8_t*)0x7fff001fed73 = t588;
    *(uint8_t*)0x7fff001fed72 = t589;
    *(uint8_t*)0x7fff001fed71 = t590;
    *(uint64_t*)0x7fff001fed70 = v16044;

    // 0x18111dc64: cmp qword ptr [rbp - 0x180], 0
    *(bytes<0>*)<sym> = v14744;

    // 0x18111dca3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t591;
    *(uint8_t*)0x7fff001fed5e = t592;
    *(uint8_t*)0x7fff001fed5d = t593;
    *(uint8_t*)0x7fff001fed5c = t594;
    *(uint8_t*)0x7fff001fed5b = t595;
    *(uint8_t*)0x7fff001fed5a = t596;
    *(uint8_t*)0x7fff001fed59 = t597;
    *(uint64_t*)0x7fff001fed58 = v16181;

    // 0x18111dd2f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16349;

    // 0x18111dd36: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v16368;

    // 0x18111dd71: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v16434;

    // 0x18111dd78: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v16453;

    // 0x18111ddb6: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v16519;

    // 0x18111ddc0: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v16538;

    // 0x18111ddd8: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v16179;

    // 0x18111dde3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t598;
    *(uint8_t*)0x7fff001fed56 = t599;
    *(uint8_t*)0x7fff001fed55 = t600;
    *(uint8_t*)0x7fff001fed54 = t601;
    *(uint8_t*)0x7fff001fed53 = t602;
    *(uint8_t*)0x7fff001fed52 = t603;
    *(uint8_t*)0x7fff001fed51 = t604;
    *(uint64_t*)0x7fff001fed50 = v16584;

    // 0x18111de18: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t605;
    *(uint8_t*)0x7fff001fed4e = t606;
    *(uint8_t*)0x7fff001fed4d = t607;
    *(uint8_t*)0x7fff001fed4c = t608;
    *(uint8_t*)0x7fff001fed4b = t609;
    *(uint8_t*)0x7fff001fed4a = t610;
    *(uint8_t*)0x7fff001fed49 = t611;
    *(uint64_t*)0x7fff001fed48 = v16643;

    // 0x18111de55: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v16709;

    // 0x18111de5c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16728;

    // 0x18111deae: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t612;

    // 0x18111deb7: and esi, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x18111dec0: cmp dword ptr [rbp - 0xf8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111ded2: add r9d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x18111def3: and r8d, r14d
    *(bytes<0>*)<sym> = t615;

    // 0x18111df00: cmp r10, r11
    *(bytes<0>*)<sym> = v16778;

    // 0x18111df10: cmp dword ptr [rbp - 0xfc], r8d
    *(bytes<0>*)<sym> = t616;

    // 0x18111df1d: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111df29: or r8d, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x18111df2c: add ebx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t572;

    // 0x18111df35: add ebx, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x18111dfb2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v17165;

    // 0x18111e00e: add r11d, dword ptr [rbp - 0x268]
    *(bytes<0>*)<sym> = t619;

    // 0x18111e029: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t620;
    *(uint8_t*)0x7fff001fedce = t621;
    *(uint8_t*)0x7fff001fedcd = t622;
    *(uint8_t*)0x7fff001fedcc = t623;
    *(uint8_t*)0x7fff001fedcb = t624;
    *(uint8_t*)0x7fff001fedca = t625;
    *(uint8_t*)0x7fff001fedc9 = t626;
    *(uint64_t*)0x7fff001fedc8 = v17300;

    // 0x18111e034: mov eax, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x18111e03b: and eax, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x18111e03d: mov edx, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x18111e040: and edx, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x18111e042: add r9d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t629;

    // 0x18111e046: and r9d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x18111e052: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111e06e: mov qword ptr [rbx + rdx], r14
    *(uint8_t*)0x7fff001feb47 = t632;
    *(uint8_t*)0x7fff001feb46 = t633;
    *(uint8_t*)0x7fff001feb45 = t634;
    *(uint8_t*)0x7fff001feb44 = t635;
    *(uint8_t*)0x7fff001feb43 = t636;
    *(uint8_t*)0x7fff001feb42 = t637;
    *(uint8_t*)0x7fff001feb41 = t638;
    *(uint64_t*)0x7fff001feb40 = v17392;

    // 0x18111e07c: add ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x18111e081: and r12d, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x18111e086: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111e0a1: mov qword ptr [rbx + rax], r12
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v17455;

    // 0x18111e0a7: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111e0d7: shr r11d, 0xd
    *(bytes<0>*)<sym> = t640;

    // 0x18111e0db: and r11d, 1
    *(bytes<0>*)<sym> = t641;

    // 0x18111e0eb: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t642;
    *(uint8_t*)0x7fff001fed46 = t643;
    *(uint8_t*)0x7fff001fed45 = t644;
    *(uint8_t*)0x7fff001fed44 = t645;
    *(uint8_t*)0x7fff001fed43 = t646;
    *(uint8_t*)0x7fff001fed42 = t647;
    *(uint8_t*)0x7fff001fed41 = t648;
    *(uint64_t*)0x7fff001fed40 = v17572;

    // 0x18111e1ea: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x89;
    *(uint8_t*)0x7fff001fee46 = 0xc9;
    *(uint8_t*)0x7fff001fee45 = 0xfc;
    *(uint8_t*)0x7fff001fee44 = 0x6e;
    *(uint8_t*)0x7fff001fee43 = 0xd;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0xcc;
    *(uint64_t*)0x7fff001fee40 = v17879;

    // 0x18111e1f5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v17892;

    // 0x18111e201: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t656;
    *(uint8_t*)0x7fff001fee7e = t657;
    *(uint8_t*)0x7fff001fee7d = t658;
    *(uint8_t*)0x7fff001fee7c = t659;
    *(uint8_t*)0x7fff001fee7b = t660;
    *(uint8_t*)0x7fff001fee7a = t661;
    *(uint8_t*)0x7fff001fee79 = t662;
    *(uint64_t*)0x7fff001fee78 = v17905;

    // 0x18111e20a: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v17918;

    // 0x18111e213: mov qword ptr [r12 + 0x40], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v17931;

    // 0x18111e21f: mov qword ptr [r12 + 0x60], rax
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v17944;

    // 0x18111e228: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v17957;

    // 0x18111e234: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v17970;

    // 0x18111e240: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v17983;

    // 0x18111e24c: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t663;
    *(uint8_t*)0x7fff001feebe = t664;
    *(uint8_t*)0x7fff001feebd = t665;
    *(uint8_t*)0x7fff001feebc = t666;
    *(uint8_t*)0x7fff001feebb = t667;
    *(uint8_t*)0x7fff001feeba = t668;
    *(uint8_t*)0x7fff001feeb9 = t669;
    *(uint64_t*)0x7fff001feeb8 = v17996;

    // 0x18111e258: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t670;
    *(uint8_t*)0x7fff001feec6 = t671;
    *(uint8_t*)0x7fff001feec5 = t672;
    *(uint8_t*)0x7fff001feec4 = t673;
    *(uint8_t*)0x7fff001feec3 = t674;
    *(uint8_t*)0x7fff001feec2 = t675;
    *(uint8_t*)0x7fff001feec1 = t676;
    *(uint64_t*)0x7fff001feec0 = v18009;

    // 0x18111e267: mov qword ptr [r12 + 0x98], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v18022;

    // 0x18111e273: mov qword ptr [r12 + 0x90], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v18035;

    // 0x18111e27b: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t677;
    *(uint8_t*)0x7fff001feee6 = t678;
    *(uint8_t*)0x7fff001feee5 = t679;
    *(uint8_t*)0x7fff001feee4 = t680;
    *(uint8_t*)0x7fff001feee3 = t681;
    *(uint8_t*)0x7fff001feee2 = t682;
    *(uint8_t*)0x7fff001feee1 = t683;
    *(uint64_t*)0x7fff001feee0 = v17108;

    // 0x18111e283: mov qword ptr [r12 + 0xb0], r15
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17184;

    // 0x18111e292: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v18070;

    // 0x18111e29a: mov qword ptr [r12 + 0xc0], r13
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v17254;

    // 0x18111e2b6: movzx esi, cl
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x18111e319: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t686;
    *(uint8_t*)0x7fff001fef0e = t687;
    *(uint8_t*)0x7fff001fef0d = t688;
    *(uint8_t*)0x7fff001fef0c = t689;
    *(uint8_t*)0x7fff001fef0b = t690;
    *(uint8_t*)0x7fff001fef0a = t691;
    *(uint8_t*)0x7fff001fef09 = t692;
    *(uint64_t*)0x7fff001fef08 = v18176;

    // 0x18111e321: mov qword ptr [r12 + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v18233;

    // 0x18111e329: mov qword ptr [r12 + 0xd0], rax
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v18225;

    // 0x18111e365: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t693;
    *(uint8_t*)0x7fff001fef36 = t694;
    *(uint8_t*)0x7fff001fef35 = t695;
    *(uint8_t*)0x7fff001fef34 = t696;
    *(uint8_t*)0x7fff001fef33 = t697;
    *(uint8_t*)0x7fff001fef32 = t698;
    *(uint8_t*)0x7fff001fef31 = t699;
    *(uint64_t*)0x7fff001fef30 = v18324;

    // 0x18111e385: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v18359;

    // 0x18111e3c6: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18433;

    // 0x18111e3ce: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v18425;

    // 0x18111e461: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0xd3;
    *(uint8_t*)0x7fff001fef66 = 0xeb;
    *(uint8_t*)0x7fff001fef65 = 0xb1;
    *(uint8_t*)0x7fff001fef64 = 0x81;
    *(uint8_t*)0x7fff001fef63 = 0x27;
    *(uint8_t*)0x7fff001fef62 = 0xbb;
    *(uint8_t*)0x7fff001fef61 = 0x30;
    *(uint64_t*)0x7fff001fef60 = v18621;

    // 0x18111e4a2: mov qword ptr [r12 + 0x130], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v18695;

    // 0x18111e4aa: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v18687;

    // 0x18111e4ca: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t700;
    *(uint8_t*)0x7fff001fef7e = t701;
    *(uint8_t*)0x7fff001fef7d = t702;
    *(uint8_t*)0x7fff001fef7c = t703;
    *(uint8_t*)0x7fff001fef7b = t704;
    *(uint8_t*)0x7fff001fef7a = t705;
    *(uint8_t*)0x7fff001fef79 = t706;
    *(uint64_t*)0x7fff001fef78 = v18741;

    // 0x18111e50b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v18815;

    // 0x18111e513: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v18807;

    // 0x18111e554: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v18900;

    // 0x18111e55c: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v18892;

    // 0x18111e5d2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v19057;

    // 0x18111e5f2: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t707;
    *(uint8_t*)0x7fff001fefbe = t708;
    *(uint8_t*)0x7fff001fefbd = t709;
    *(uint8_t*)0x7fff001fefbc = t710;
    *(uint8_t*)0x7fff001fefbb = t711;
    *(uint8_t*)0x7fff001fefba = t712;
    *(uint8_t*)0x7fff001fefb9 = t713;
    *(uint64_t*)0x7fff001fefb8 = v19092;

    // 0x18111e6ab: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0xf8;
    *(uint8_t*)0x7fff001fefdd = 0xef;
    *(uint8_t*)0x7fff001fefdc = 0x5;
    *(uint8_t*)0x7fff001fefdb = 0xf;
    *(uint8_t*)0x7fff001fefda = 0xb5;
    *(uint8_t*)0x7fff001fefd9 = 0x65;
    *(uint64_t*)0x7fff001fefd8 = v19285;

    // 0x18155ca59: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x39;
    *(uint8_t*)0x7fff001fee31 = 0x5b;
    *(uint64_t*)0x7fff001fee30 = v19465;

    // 0x18155ca76: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x556435d99ee5a113;

    // 0x18155ca79: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x18155ca89: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x556435d99ee5a114;

    // 0x18155ca8f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19525;

    // 0x18155cad9: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x1ff000;

    // 0x18155caff: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0xf8;
    *(uint8_t*)0x7fff001feded = 0xef;
    *(uint8_t*)0x7fff001fedec = 0x5;
    *(uint8_t*)0x7fff001fedeb = 0xf;
    *(uint8_t*)0x7fff001fedea = 0xb5;
    *(uint8_t*)0x7fff001fede9 = 0x65;
    *(uint64_t*)0x7fff001fede8 = v19492;

    // 0x18155cb03: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xb1;
    *(uint8_t*)0x7fff001fec7e = 0x9d;
    *(uint8_t*)0x7fff001fec7d = 0xb0;
    *(uint8_t*)0x7fff001fec7c = 0x5c;
    *(uint8_t*)0x7fff001fec7b = 0x3c;
    *(uint8_t*)0x7fff001fec7a = 0x76;
    *(uint8_t*)0x7fff001fec79 = 0x92;
    *(uint64_t*)0x7fff001fec78 = v19634;

    // 0x18155cb1f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t714;
    *(uint8_t*)0x7fff001fecbe = t715;
    *(uint8_t*)0x7fff001fecbd = t716;
    *(uint8_t*)0x7fff001fecbc = t717;
    *(uint8_t*)0x7fff001fecbb = t718;
    *(uint8_t*)0x7fff001fecba = t719;
    *(uint8_t*)0x7fff001fecb9 = t720;
    *(uint64_t*)0x7fff001fecb8 = v19675;

    // 0x18155cb36: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x4b0;

    // 0x18155cb4c: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155cb6d: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf4;
    *(uint64_t*)0x7fff001fec70 = v19790;

    // 0x18155cbb6: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x28;
    *(uint8_t*)0x7fff001fec6e = 0xf3;
    *(uint8_t*)0x7fff001fec6d = 0xcd;
    *(uint8_t*)0x7fff001fec6c = 0x55;
    *(uint8_t*)0x7fff001fec6b = 0x6d;
    *(uint8_t*)0x7fff001fec6a = 0xfa;
    *(uint8_t*)0x7fff001fec69 = 0x18;
    *(uint64_t*)0x7fff001fec68 = v19867;

    // 0x18155cbc1: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x89;
    *(uint8_t*)0x7fff001fed66 = 0xc9;
    *(uint8_t*)0x7fff001fed65 = 0xfc;
    *(uint8_t*)0x7fff001fed64 = 0x6e;
    *(uint8_t*)0x7fff001fed63 = 0xd;
    *(uint8_t*)0x7fff001fed62 = 0x19;
    *(uint8_t*)0x7fff001fed61 = 0xcc;
    *(uint64_t*)0x7fff001fed60 = v19886;

    // 0x18155cbcd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t721;
    *(uint8_t*)0x7fff001fedce = t722;
    *(uint8_t*)0x7fff001fedcd = t723;
    *(uint8_t*)0x7fff001fedcc = t724;
    *(uint8_t*)0x7fff001fedcb = t725;
    *(uint8_t*)0x7fff001fedca = t726;
    *(uint8_t*)0x7fff001fedc9 = t727;
    *(uint64_t*)0x7fff001fedc8 = v19899;

    // 0x18155cbd6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t728;
    *(uint8_t*)0x7fff001fecc6 = t729;
    *(uint8_t*)0x7fff001fecc5 = t730;
    *(uint8_t*)0x7fff001fecc4 = t731;
    *(uint8_t*)0x7fff001fecc3 = t732;
    *(uint8_t*)0x7fff001fecc2 = t733;
    *(uint8_t*)0x7fff001fecc1 = t734;
    *(uint64_t*)0x7fff001fecc0 = v19912;

    // 0x18155cbe2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v19925;

    // 0x18155cbee: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t735;
    *(uint8_t*)0x7fff001fede6 = t736;
    *(uint8_t*)0x7fff001fede5 = t737;
    *(uint8_t*)0x7fff001fede4 = t738;
    *(uint8_t*)0x7fff001fede3 = t739;
    *(uint8_t*)0x7fff001fede2 = t740;
    *(uint8_t*)0x7fff001fede1 = t741;
    *(uint64_t*)0x7fff001fede0 = v19938;

    // 0x18155cbfa: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t742;
    *(uint8_t*)0x7fff001fedc6 = t743;
    *(uint8_t*)0x7fff001fedc5 = t744;
    *(uint8_t*)0x7fff001fedc4 = t745;
    *(uint8_t*)0x7fff001fedc3 = t746;
    *(uint8_t*)0x7fff001fedc2 = t747;
    *(uint8_t*)0x7fff001fedc1 = t748;
    *(uint64_t*)0x7fff001fedc0 = v19951;

    // 0x18155cc06: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t749;
    *(uint8_t*)0x7fff001fedfe = t750;
    *(uint8_t*)0x7fff001fedfd = t751;
    *(uint8_t*)0x7fff001fedfc = t752;
    *(uint8_t*)0x7fff001fedfb = t753;
    *(uint8_t*)0x7fff001fedfa = t754;
    *(uint8_t*)0x7fff001fedf9 = t755;
    *(uint64_t*)0x7fff001fedf8 = v19964;

    // 0x18155cc12: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t756;
    *(uint8_t*)0x7fff001fedbe = t757;
    *(uint8_t*)0x7fff001fedbd = t758;
    *(uint8_t*)0x7fff001fedbc = t759;
    *(uint8_t*)0x7fff001fedbb = t760;
    *(uint8_t*)0x7fff001fedba = t761;
    *(uint8_t*)0x7fff001fedb9 = t762;
    *(uint64_t*)0x7fff001fedb8 = v19977;

    // 0x18155cc1e: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t763;
    *(uint8_t*)0x7fff001fecb6 = t764;
    *(uint8_t*)0x7fff001fecb5 = t765;
    *(uint8_t*)0x7fff001fecb4 = t766;
    *(uint8_t*)0x7fff001fecb3 = t767;
    *(uint8_t*)0x7fff001fecb2 = t768;
    *(uint8_t*)0x7fff001fecb1 = t769;
    *(uint64_t*)0x7fff001fecb0 = v19990;

    // 0x18155cc2d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd3;
    *(uint8_t*)0x7fff001fedae = 0xeb;
    *(uint8_t*)0x7fff001fedad = 0xb1;
    *(uint8_t*)0x7fff001fedac = 0x81;
    *(uint8_t*)0x7fff001fedab = 0x27;
    *(uint8_t*)0x7fff001fedaa = 0xbb;
    *(uint8_t*)0x7fff001feda9 = 0x30;
    *(uint64_t*)0x7fff001feda8 = v20003;

    // 0x18155cc3c: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v20016;

    // 0x18155cc4b: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v20029;

    // 0x18155cc5a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v20042;

    // 0x18155cc69: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v20055;

    // 0x18155cc78: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v20068;

    // 0x18155ccc3: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v17877;

    // 0x18155cd98: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18155cd9f: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155cddd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v20532;

    // 0x18155cdf8: cmp edx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x38;

    // 0x18155ce09: cmp eax, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155ce2c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v20645;

    // 0x18155ce3b: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20667;

    // 0x18155ce5c: cmp rcx, rax
    *(bytes<0>*)<sym> = v20699;

    // 0x18155ce96: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v20761;

    // 0x18155cebe: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v20839;

    // 0x18155cec5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20852;

    // 0x18155cecc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v20871;

    // 0x18155cf1a: cmp r10, rcx
    *(bytes<0>*)<sym> = v20831;

    // 0x18155cf58: cmp rax, rcx
    *(bytes<0>*)<sym> = v21087;

    // 0x18155cf81: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155cfab: cmp rcx, r8
    *(bytes<0>*)<sym> = v21202;

    // 0x18155cfae: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21202;

    // 0x18155cfbb: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21252;

    // 0x18155cfcc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21286;

    // 0x18155cfd8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21306;

    // 0x18155cfdf: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155cfe6: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v21332;

    // 0x18155d0ee: mov dword ptr [rbp - 0xc], ebx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x18155d12a: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x18155d141: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x180;

    // 0x18155d191: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x80;
    *(uint8_t*)0x7fff001fee12 = 0x2e;
    *(uint8_t*)0x7fff001fee11 = 0x91;
    *(uint64_t*)0x7fff001fee10 = v21871;

    // 0x18155d1de: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x90;
    *(uint8_t*)0x7fff001fedd6 = 0xc0;
    *(uint8_t*)0x7fff001fedd5 = 0x28;
    *(uint8_t*)0x7fff001fedd4 = 0xdb;
    *(uint8_t*)0x7fff001fedd3 = 0xe;
    *(uint8_t*)0x7fff001fedd2 = 0xcb;
    *(uint8_t*)0x7fff001fedd1 = 0x49;
    *(uint64_t*)0x7fff001fedd0 = v21984;

    // 0x18155d1e7: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18155d1fa: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v21824;

    // 0x18155d22d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x57;
    *(uint8_t*)0x7fff001fed1e = 0xf;
    *(uint8_t*)0x7fff001fed1d = 0xb0;
    *(uint8_t*)0x7fff001fed1c = 0x44;
    *(uint8_t*)0x7fff001fed1b = 0xae;
    *(uint8_t*)0x7fff001fed1a = 0x82;
    *(uint8_t*)0x7fff001fed19 = 0xc1;
    *(uint64_t*)0x7fff001fed18 = v22084;

    // 0x18155d237: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x18155d284: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xd0;
    *(uint8_t*)0x7fff001fed26 = 0xe9;
    *(uint8_t*)0x7fff001fed25 = 0xf2;
    *(uint8_t*)0x7fff001fed24 = 0x3f;
    *(uint8_t*)0x7fff001fed23 = 0xe4;
    *(uint8_t*)0x7fff001fed22 = 0x5d;
    *(uint8_t*)0x7fff001fed21 = 0x8e;
    *(uint64_t*)0x7fff001fed20 = v22181;

    // 0x18155d293: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x18155d2b3: sub ebx, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x18155d2b6: mov edx, r11d
    *(bytes<0>*)<sym> = t771;

    // 0x18155d2b9: neg edx
    *(bytes<0>*)<sym> = t772;

    // 0x18155d2bb: and ebx, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x18155d2c3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22150;

    // 0x18155d2e2: test edx, 0xffffff
    *(bytes<0>*)<sym> = t774;

    // 0x18155d2ee: cmp edi, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x18155d2f3: add ecx, r8d
    *(bytes<0>*)<sym> = t776;

    // 0x18155d2f6: sub eax, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x18155d2f8: add eax, edx
    *(bytes<0>*)<sym> = t778;

    // 0x18155d2fa: and r15d, eax
    *(bytes<0>*)<sym> = t779;

    // 0x18155d306: neg edi
    *(bytes<0>*)<sym> = t777;

    // 0x18155d324: test edi, 0xffffff
    *(bytes<0>*)<sym> = t780;

    // 0x18155d332: and r12d, r8d
    *(bytes<0>*)<sym> = t781;

    // 0x18155d335: or r12d, r9d
    *(bytes<0>*)<sym> = t782;

    // 0x18155d33a: cmp esi, r15d
    *(bytes<0>*)<sym> = t783;

    // 0x18155d341: mov esi, edx
    *(bytes<0>*)<sym> = t784;

    // 0x18155d343: sub esi, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x18155d347: test esi, 0xffffff
    *(bytes<0>*)<sym> = t786;

    // 0x18155d350: and ecx, edx
    *(bytes<0>*)<sym> = t787;

    // 0x18155d352: or ecx, edi
    *(bytes<0>*)<sym> = t788;

    // 0x18155d354: add r12d, r11d
    *(bytes<0>*)<sym> = t789;

    // 0x18155d357: imul r12d, eax
    *(bytes<0>*)<sym> = t790;

    // 0x18155d35e: add r12d, ecx
    *(bytes<0>*)<sym> = t791;

    // 0x18155d3de: cmp r9, rcx
    *(bytes<0>*)<sym> = t792;

    // 0x18155d3e5: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22722;

    // 0x18155d3ef: mov r8d, edx
    *(bytes<0>*)<sym> = t793;

    // 0x18155d3f2: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = t793;

    // 0x18155d433: cmp rdi, rcx
    *(bytes<0>*)<sym> = t794;

    // 0x18155d439: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22822;

    // 0x18155d444: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = t795;
    *(uint8_t*)0x7fff001fee2b = t795;

    // 0x18155d474: mov ecx, r9d
    *(bytes<0>*)<sym> = t796;

    // 0x18155d489: cmp rdi, rdx
    *(bytes<0>*)<sym> = t797;

    // 0x18155d490: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22926;

    // 0x18155d49c: mov dword ptr [rbp - 0x94], edx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t798;
    *(uint32_t*)0x7fff001fed9c = t799;

    // 0x18155d4a2: movzx ecx, cl
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x18155d4a5: and ecx, edx
    *(bytes<0>*)<sym> = t802;

    // 0x18155d4d2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t803;
    *(uint8_t*)0x7fff001fed0e = t804;
    *(uint8_t*)0x7fff001fed0d = t805;
    *(uint8_t*)0x7fff001fed0c = t806;
    *(uint8_t*)0x7fff001fed0b = t807;
    *(uint8_t*)0x7fff001fed0a = t808;
    *(uint8_t*)0x7fff001fed09 = t809;
    *(uint64_t*)0x7fff001fed08 = v22962;

    // 0x18155d4d9: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22219;

    // 0x18155d4e8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t810;
    *(uint8_t*)0x7fff001fed46 = t811;
    *(uint8_t*)0x7fff001fed45 = t812;
    *(uint8_t*)0x7fff001fed44 = t813;
    *(uint8_t*)0x7fff001fed43 = t814;
    *(uint8_t*)0x7fff001fed42 = t815;
    *(uint8_t*)0x7fff001fed41 = t816;
    *(uint64_t*)0x7fff001fed40 = v23035;

    // 0x18155d525: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t817;
    *(uint8_t*)0x7fff001fecd6 = t818;
    *(uint8_t*)0x7fff001fecd5 = t819;
    *(uint8_t*)0x7fff001fecd4 = t820;
    *(uint8_t*)0x7fff001fecd3 = t821;
    *(uint8_t*)0x7fff001fecd2 = t822;
    *(uint8_t*)0x7fff001fecd1 = t823;
    *(uint64_t*)0x7fff001fecd0 = v23107;

    // 0x18155d575: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t824;
    *(uint8_t*)0x7fff001fed3e = t825;
    *(uint8_t*)0x7fff001fed3d = t826;
    *(uint8_t*)0x7fff001fed3c = t827;
    *(uint8_t*)0x7fff001fed3b = t828;
    *(uint8_t*)0x7fff001fed3a = t829;
    *(uint8_t*)0x7fff001fed39 = t830;
    *(uint64_t*)0x7fff001fed38 = v23207;

    // 0x18155d59f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t831;
    *(uint8_t*)0x7fff001fed4e = t832;
    *(uint8_t*)0x7fff001fed4d = t833;
    *(uint8_t*)0x7fff001fed4c = t834;
    *(uint8_t*)0x7fff001fed4b = t835;
    *(uint8_t*)0x7fff001fed4a = t836;
    *(uint8_t*)0x7fff001fed49 = t837;
    *(uint64_t*)0x7fff001fed48 = v23252;

    // 0x18155d5a9: mov r8d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x18155d5ac: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = t838;

    // 0x18155d5ee: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t839;
    *(uint8_t*)0x7fff001fed56 = t840;
    *(uint8_t*)0x7fff001fed55 = t841;
    *(uint8_t*)0x7fff001fed54 = t842;
    *(uint8_t*)0x7fff001fed53 = t843;
    *(uint8_t*)0x7fff001fed52 = t844;
    *(uint8_t*)0x7fff001fed51 = t845;
    *(uint64_t*)0x7fff001fed50 = v23342;

    // 0x18155d5f9: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t846;
    *(uint8_t*)0x7fff001fee2c = t846;

    // 0x18155d629: mov esi, r10d
    *(bytes<0>*)<sym> = t847;

    // 0x18155d644: mov dword ptr [rbp - 0x8c], ebx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = t848;
    *(uint32_t*)0x7fff001feda4 = t849;

    // 0x18155d679: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t850;
    *(uint8_t*)0x7fff001fecfe = t851;
    *(uint8_t*)0x7fff001fecfd = t852;
    *(uint8_t*)0x7fff001fecfc = t853;
    *(uint8_t*)0x7fff001fecfb = t854;
    *(uint8_t*)0x7fff001fecfa = t855;
    *(uint8_t*)0x7fff001fecf9 = t856;
    *(uint64_t*)0x7fff001fecf8 = v23510;

    // 0x18155d6c6: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xa3;
    *(uint8_t*)0x7fff001fed06 = 0x7c;
    *(uint8_t*)0x7fff001fed05 = 0x42;
    *(uint8_t*)0x7fff001fed04 = 0x34;
    *(uint8_t*)0x7fff001fed03 = 0x2e;
    *(uint8_t*)0x7fff001fed02 = 0x58;
    *(uint8_t*)0x7fff001fed01 = 0x65;
    *(uint64_t*)0x7fff001fed00 = v23601;

    // 0x18155d6cd: movzx ecx, sil
    *(bytes<0>*)<sym> = t857;
    *(bytes<0>*)<sym> = t858;

    // 0x18155d6d1: and ecx, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x18155d6d3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t860;
    *(uint8_t*)0x7fff001fee0e = t861;
    *(uint8_t*)0x7fff001fee0d = t862;
    *(uint8_t*)0x7fff001fee0c = t863;
    *(uint8_t*)0x7fff001fee0b = t864;
    *(uint8_t*)0x7fff001fee0a = t865;
    *(uint8_t*)0x7fff001fee09 = t866;
    *(uint64_t*)0x7fff001fee08 = v23624;

    // 0x18155d761: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v23796;

    // 0x18155d786: cmp r9, rcx
    *(bytes<0>*)<sym> = t867;
```
