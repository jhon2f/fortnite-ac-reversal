# Devirtualized pseudocode — chain bdll_1803fe4e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe4e2` |
| seed | `0xd3e2d779a1862494` |
| insns_emulated | `4000` |
| expected_insns | `5725` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180906d06` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3587 |
| raw mem_writes | 2367 |
| stmts after lifting | 5954 |
| constant-only writes before fold | 4520 |
| constant-only writes after fold  | 4520 |
| byte-stores coalesced | 297 |
| stmts killed by DCE | 3344 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x400d63ea89e3d27a
   rdx = 0x5ccf63eb9fe7d3fe
   r12 = 0x0
   r13 = 0x9aa969d6639ad9d3
   rsp = 0x7fff001feaa0
   rip = 0x180906d0c
```

## CSE common sub-expressions

```
    t1 = (v2802 * v2792)
    t2 = (v2880 * v2792)
    t3 = (v2882 + v2782)
    t4 = (v2886 + 0xfffffffffffffd10)
    t5 = (v2902 - v2823)
    t6 = (v2918 + v2910)
    t7 = (v2932 + v2823)
    t8 = (v2940 + v2928)
    t9 = (v3327 ^ v2058)
   t10 = (v17152 * v2792)
   t11 = zext<?>(v17158)
   t12 = zext<?>(v17161)
   t13 = zext<?>(v17176)
   t14 = zext<?>(v17181)
   t15 = (v17218 >> 0x1f)
   t16 = zext<?>(v17240)
   t17 = zext<?>(v17243)
   t18 = concat(0x0, (((~(v17267) & ~(v17271)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v17275)
   t20 = (v17278 << 0x1f)
   t21 = (v17182 | v17288)
   t22 = zext<?>(v17302)
   t23 = (v17317 >> 0x3e)
   t24 = concat(0x0, extract<7:0>(v17319))
   t25 = concat(0x0, (((~(v17347) & ~(v17351)) == 1) ? 0x1 : 0x0))
   t26 = concat(extract<63:8>(v17276), ((v17360 == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, ((((~(v17267) & ~(v17271)) == 1) ? 0x1 : 0x0) & ((v17360 == 1) ? 0x1 : 0x0)))
   t28 = concat(0x0, (((((~(v17267) & ~(v17271)) == 1) ? 0x1 : 0x0) & ((v17360 == 1) ? 0x1 : 0x0)) | (((~(v17347) & ~(v17351)) == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((((~(v17267) & ~(v17271)) == 1) ? 0x1 : 0x0) & ((v17360 == 1) ? 0x1 : 0x0)) | (((~(v17347) & ~(v17351)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17319)))
   t30 = zext<?>(v17387)
   t31 = (v17388 << 0x3e)
   t32 = (v17295 & v17397)
   t33 = (v17399 - v17127)
   t34 = (v17416 + v17390)
   t35 = (v17444 + v17454)
   t36 = (v17436 - v17454)
   t37 = zext<?>(v17773)
   t38 = zext<?>(v17776)
   t39 = concat(0x0, (((~(v17815) & ~(v17819)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v17823)
   t41 = zext<?>(v17832)
   t42 = zext<?>(v17841)
   t43 = (v17833 << 0x1f)
   t44 = (v17777 | v17849)
   t45 = concat(0x0, (0x1 + v17334))
   t46 = concat(extract<63:8>(v17771), (((~(v17880) & ~(v17884)) == 1) ? 0x1 : 0x0))
   t47 = concat(extract<63:8>(v17842), ((v17893 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, ((((~(v17815) & ~(v17819)) == 1) ? 0x1 : 0x0) & ((v17893 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, (((((~(v17815) & ~(v17819)) == 1) ? 0x1 : 0x0) & ((v17893 == 1) ? 0x1 : 0x0)) | (((~(v17880) & ~(v17884)) == 1) ? 0x1 : 0x0)))
   t50 = concat(0x0, ((((((~(v17815) & ~(v17819)) == 1) ? 0x1 : 0x0) & ((v17893 == 1) ? 0x1 : 0x0)) | (((~(v17880) & ~(v17884)) == 1) ? 0x1 : 0x0)) + (0x1 + v17334)))
   t51 = (v17856 & v17919)
   t52 = zext<?>(v17929)
   t53 = (v17930 << 0x3e)
   t54 = (v17921 | v17932)
   t55 = (v17957 - v17939)
   t56 = zext<?>(v17982)
   t57 = zext<?>(v18029)
   t58 = zext<?>(v18037)
   t59 = zext<?>(v18065)
   t60 = concat(0x0, (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v18137)
   t62 = zext<?>(v18166)
   t63 = zext<?>(v18174)
   t64 = zext<?>(v18189)
   t65 = zext<?>(v18197)
   t66 = zext<?>(v18241)
   t67 = concat(0x0, (((~(v18291) & ~(v18295)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v18299)
   t69 = concat(0x0, ((v18320 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v18324)
   t71 = zext<?>(v18327)
   t72 = zext<?>(v18335)
   t73 = zext<?>(v18408)
   t74 = zext<?>(v18419)
   t75 = zext<?>(v18443)
   t76 = zext<?>(v18451)
   t77 = zext<?>(v18463)
   t78 = zext<?>(v18471)
   t79 = zext<?>(v18497)
   t80 = concat(extract<63:8>(v18006), (((~(v18516) & ~(v18520)) == 1) ? 0x1 : 0x0))
   t81 = concat(0x0, (((v18320 == 1) ? 0x1 : 0x0) & (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, ((((~(v18291) & ~(v18295)) == 1) ? 0x1 : 0x0) | (((v18320 == 1) ? 0x1 : 0x0) & (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0))))
   t83 = zext<?>(v18538)
   t84 = concat(extract<63:8>(v18539), ((v18552 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v18539), (((v18552 == 1) ? 0x1 : 0x0) & ((((~(v18291) & ~(v18295)) == 1) ? 0x1 : 0x0) | (((v18320 == 1) ? 0x1 : 0x0) & (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0)))))
   t86 = concat(extract<63:8>(v18539), ((((v18552 == 1) ? 0x1 : 0x0) & ((((~(v18291) & ~(v18295)) == 1) ? 0x1 : 0x0) | (((v18320 == 1) ? 0x1 : 0x0) & (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0)))) | (((~(v18516) & ~(v18520)) == 1) ? 0x1 : 0x0)))
   t87 = concat(extract<63:8>(v18498), extract<7:0>(v18497))
   t88 = concat(extract<63:8>(v18498), (extract<7:0>(v18497) + ((((v18552 == 1) ? 0x1 : 0x0) & ((((~(v18291) & ~(v18295)) == 1) ? 0x1 : 0x0) | (((v18320 == 1) ? 0x1 : 0x0) & (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0)))) | (((~(v18516) & ~(v18520)) == 1) ? 0x1 : 0x0))))
   t89 = zext<?>(v18666)
   t90 = zext<?>(v18669)
   t91 = zext<?>(v18679)
   t92 = zext<?>(v18687)
   t93 = (v18760 * v2792)
   t94 = (v18768 ^ v18766)
   t95 = (v18770 * v18766)
   t96 = (v18781 >> 0x3c)
   t97 = (v18790 >> 0x20)
   t98 = (v18792 >> (zext<64>(extract<7:0>(v18783)) & 0x3f))
   t99 = (v18808 ^ v18806)
  t100 = (v18810 * v18806)
  t101 = (v18821 >> 0x3c)
  t102 = (v18830 >> 0x20)
  t103 = (v18832 >> (zext<64>(extract<7:0>(v18823)) & 0x3f))
  t104 = (v18799 ^ v18777)
  t105 = (v18846 * v18766)
  t106 = (v18839 ^ v18817)
  t107 = (v18857 * v18806)
  t108 = (v18864 ^ v18853)
  t109 = (v18875 ^ v18868)
  t110 = (v18886 ^ v18884)
  t111 = (v18888 * v18884)
  t112 = (v18899 >> 0x3c)
  t113 = (v18908 >> 0x20)
  t114 = (v18910 >> (zext<64>(extract<7:0>(v18901)) & 0x3f))
  t115 = (v18917 ^ v18895)
  t116 = (v18924 * v18884)
  t117 = (v18931 ^ v18853)
  t118 = (v18942 ^ v18935)
  t119 = (v18944 | v18877)
  t120 = concat(0x0, ((v18969 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v18973)
  t122 = (v18985 ^ v18983)
  t123 = (v18987 * v18983)
  t124 = (v18998 >> 0x3c)
  t125 = (v19007 >> 0x20)
  t126 = (v19009 >> (zext<64>(extract<7:0>(v19000)) & 0x3f))
  t127 = (v19016 ^ v18994)
  t128 = (v19023 * v18983)
  t129 = (v19030 ^ v18853)
  t130 = concat(0x0, ((v19049 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v19064)
  t132 = (v18752 * v19065)
  t133 = (v19098 + v19102)
  t134 = (v19088 - v19102)
  t135 = (v19265 * v19065)
  t136 = (v19279 + v19309)
  t137 = (v19301 - v19309)
  t138 = (v18762 ^ v19975)
  t139 = (v19977 * v19975)
  t140 = (v19988 >> 0x3c)
  t141 = (v19997 >> 0x20)
  t142 = (v19999 >> (zext<64>(extract<7:0>(v19990)) & 0x3f))
  t143 = (v20006 ^ v19984)
  t144 = (v20025 * v19975)
  t145 = (v20032 ^ v18853)
  t146 = (v20127 + v20106)
  t147 = zext<?>(v20241)
  t148 = (v20129 * v20242)
  t149 = (v20277 + v20285)
  t150 = concat(extract<63:8>(v20242), 0x0)
  t151 = zext<?>(v20466)
  t152 = concat(extract<63:8>(v20467), 0x0)
  t153 = (v20604 ^ v20600)
  t154 = (v20606 * v20600)
  t155 = (v20617 >> 0x3c)
  t156 = (v20626 >> 0x20)
  t157 = (v20628 >> (zext<64>(extract<7:0>(v20619)) & 0x3f))
  t158 = (v20644 ^ v20642)
  t159 = (v20646 * v20642)
  t160 = (v20657 >> 0x3c)
  t161 = (v20666 >> 0x20)
  t162 = (v20668 >> (zext<64>(extract<7:0>(v20659)) & 0x3f))
  t163 = (v20684 ^ v20682)
  t164 = (v20686 * v20682)
  t165 = (v20697 >> 0x3c)
  t166 = (v20706 >> 0x20)
  t167 = (v20708 >> (zext<64>(extract<7:0>(v20699)) & 0x3f))
  t168 = (v20724 ^ v20722)
  t169 = (v20726 * v20722)
  t170 = (v20737 >> 0x3c)
  t171 = (v20746 >> 0x20)
  t172 = (v20748 >> (zext<64>(extract<7:0>(v20739)) & 0x3f))
  t173 = (v20801 - v20260)
  t174 = (v20817 + v20809)
  t175 = (v20869 - v20861)
  t176 = (v20635 ^ v20613)
  t177 = (v20879 * v20886)
  t178 = (v20675 ^ v20653)
  t179 = (v20892 * v20899)
  t180 = (v20888 ^ v20901)
  t181 = (v20912 ^ v20905)
  t182 = (v20715 ^ v20693)
  t183 = (v20921 * v20928)
  t184 = (v20930 ^ v20901)
  t185 = (v20941 ^ v20934)
  t186 = (v20943 | v20914)
  t187 = (v20755 ^ v20733)
  t188 = (v20957 * v20964)
  t189 = (v20966 ^ v20901)
  t190 = (v20977 ^ v20970)
  t191 = (v20988 + v20996)
  t192 = (v20979 | v20950)
  t193 = concat(0x0, ((v21031 == 1) ? 0x1 : 0x0))
  t194 = (v20602 ^ v21035)
  t195 = (v21037 * v21035)
  t196 = (v21048 >> 0x3c)
  t197 = (v21057 >> 0x20)
  t198 = (v21061 >> (zext<64>(extract<7:0>(v21050)) & 0x3f))
  t199 = (v21068 ^ v21059)
  t200 = (v21155 * v21035)
  t201 = (v21162 ^ v20901)
  t202 = (v21194 - v20260)
  t203 = (v21210 - v20996)
  t204 = (v21226 + v21218)
  t205 = zext<?>(v21236)
  t206 = (v21228 * v21237)
  t207 = (v21255 + v21000)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2247)
  t265 = extract<55:48>(v2247)
  t266 = extract<47:40>(v2247)
  t267 = extract<39:32>(v2247)
  t268 = extract<31:24>(v2247)
  t269 = extract<23:16>(v2247)
  t270 = extract<15:8>(v2247)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2792)
  t293 = extract<55:48>(v2792)
  t294 = extract<47:40>(v2792)
  t295 = extract<39:32>(v2792)
  t296 = extract<31:24>(v2792)
  t297 = extract<23:16>(v2792)
  t298 = extract<15:8>(v2792)
  t299 = extract<63:56>(v3335)
  t300 = extract<55:48>(v3335)
  t301 = extract<47:40>(v3335)
  t302 = extract<39:32>(v3335)
  t303 = extract<31:24>(v3335)
  t304 = extract<23:16>(v3335)
  t305 = extract<15:8>(v3335)
  t306 = extract<63:56>(v3391)
  t307 = extract<55:48>(v3391)
  t308 = extract<47:40>(v3391)
  t309 = extract<39:32>(v3391)
  t310 = extract<31:24>(v3391)
  t311 = extract<23:16>(v3391)
  t312 = extract<15:8>(v3391)
  t313 = extract<63:56>(v3430)
  t314 = extract<55:48>(v3430)
  t315 = extract<47:40>(v3430)
  t316 = extract<39:32>(v3430)
  t317 = extract<31:24>(v3430)
  t318 = extract<23:16>(v3430)
  t319 = extract<15:8>(v3430)
  t320 = extract<63:56>(v3443)
  t321 = extract<55:48>(v3443)
  t322 = extract<47:40>(v3443)
  t323 = extract<39:32>(v3443)
  t324 = extract<31:24>(v3443)
  t325 = extract<23:16>(v3443)
  t326 = extract<15:8>(v3443)
  t327 = extract<63:56>(v3456)
  t328 = extract<55:48>(v3456)
  t329 = extract<47:40>(v3456)
  t330 = extract<39:32>(v3456)
  t331 = extract<31:24>(v3456)
  t332 = extract<23:16>(v3456)
  t333 = extract<15:8>(v3456)
  t334 = extract<63:56>(v3469)
  t335 = extract<55:48>(v3469)
  t336 = extract<47:40>(v3469)
  t337 = extract<39:32>(v3469)
  t338 = extract<31:24>(v3469)
  t339 = extract<23:16>(v3469)
  t340 = extract<15:8>(v3469)
  t341 = extract<63:56>(v3495)
  t342 = extract<55:48>(v3495)
  t343 = extract<47:40>(v3495)
  t344 = extract<39:32>(v3495)
  t345 = extract<31:24>(v3495)
  t346 = extract<23:16>(v3495)
  t347 = extract<15:8>(v3495)
  t348 = extract<63:56>(v3508)
  t349 = extract<55:48>(v3508)
  t350 = extract<47:40>(v3508)
  t351 = extract<39:32>(v3508)
  t352 = extract<31:24>(v3508)
  t353 = extract<23:16>(v3508)
  t354 = extract<15:8>(v3508)
  t355 = extract<63:56>(v3547)
  t356 = extract<55:48>(v3547)
  t357 = extract<47:40>(v3547)
  t358 = extract<39:32>(v3547)
  t359 = extract<31:24>(v3547)
  t360 = extract<23:16>(v3547)
  t361 = extract<15:8>(v3547)
  t362 = extract<31:0>(v17154)
  t363 = (v17158 & 0x7ffffffc)
  t364 = extract<31:24>(v17161)
  t365 = extract<23:16>(v17161)
  t366 = extract<15:8>(v17161)
  t367 = (v17176 & 0x7fffffff)
  t368 = extract<63:56>(v17179)
  t369 = extract<55:48>(v17179)
  t370 = extract<47:40>(v17179)
  t371 = extract<39:32>(v17179)
  t372 = extract<31:24>(v17179)
  t373 = extract<23:16>(v17179)
  t374 = extract<15:8>(v17179)
  t375 = extract<31:0>(v17233)
  t376 = (v17240 & 0x7fffffff)
  t377 = extract<31:24>(v17243)
  t378 = extract<23:16>(v17243)
  t379 = extract<15:8>(v17243)
  t380 = -(v17181)
  t381 = extract<31:0>((v17273 + v17233))
  t382 = (v17275 & 0x7fffffff)
  t383 = extract<63:56>(v17319)
  t384 = extract<55:48>(v17319)
  t385 = extract<47:40>(v17319)
  t386 = extract<39:32>(v17319)
  t387 = extract<31:24>(v17319)
  t388 = extract<23:16>(v17319)
  t389 = extract<15:8>(v17319)
  t390 = -(v17302)
  t391 = ((((((~(v17267) & ~(v17271)) == 1) ? 0x1 : 0x0) & ((v17360 == 1) ? 0x1 : 0x0)) | (((~(v17347) & ~(v17351)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17319))
  t392 = zext<?>(v17386)
  t393 = extract<31:0>((v17769 + v17771))
  t394 = (v17773 & 0x7fffffff)
  t395 = (v17161 - v17776)
  t396 = (0xbedc81f5 + extract<31:0>(v17821))
  t397 = (extract<31:0>(v17233) + v17823)
  t398 = (0x7fffffff & v17832)
  t399 = (v17243 - v17841)
  t400 = (v17823 & 0x7fffffff)
  t401 = ((((((~(v17815) & ~(v17819)) == 1) ? 0x1 : 0x0) & ((v17893 == 1) ? 0x1 : 0x0)) | (((~(v17880) & ~(v17884)) == 1) ? 0x1 : 0x0)) + (0x1 + v17334))
  t402 = zext<?>(v17928)
  t403 = extract<63:56>(v17939)
  t404 = extract<55:48>(v17939)
  t405 = extract<47:40>(v17939)
  t406 = extract<39:32>(v17939)
  t407 = extract<31:24>(v17939)
  t408 = extract<23:16>(v17939)
  t409 = extract<15:8>(v17939)
  t410 = extract<63:56>(v17967)
  t411 = extract<55:48>(v17967)
  t412 = extract<47:40>(v17967)
  t413 = extract<39:32>(v17967)
  t414 = extract<31:24>(v17967)
  t415 = extract<23:16>(v17967)
  t416 = extract<15:8>(v17967)
  t417 = (extract<31:0>(v3443) * 0x60e33425)
  t418 = (v17982 & 0x3ff)
  t419 = (v17982 >> 0xa)
  t420 = -(extract<15:0>(v18029))
  t421 = (v18065 + extract<31:0>(v18118))
  t422 = (v18137 << 0xa)
  t423 = (v18166 | v18037)
  t424 = extract<31:24>(v18174)
  t425 = extract<23:16>(v18174)
  t426 = extract<15:8>(v18174)
  t427 = extract<7:0>(v18174)
  t428 = (v18137 & 0x3ff)
  t429 = extract<63:56>(v18006)
  t430 = extract<55:48>(v18006)
  t431 = extract<47:40>(v18006)
  t432 = extract<39:32>(v18006)
  t433 = extract<31:24>(v17982)
  t434 = extract<23:16>(v17982)
  t435 = extract<15:8>(v17982)
  t436 = (v17982 >> 0x14)
  t437 = extract<31:24>(v18241)
  t438 = extract<23:16>(v18241)
  t439 = extract<15:8>(v18241)
  t440 = -(extract<15:0>(v18189))
  t441 = (v18299 & 0x3ff)
  t442 = extract<31:0>(v18322)
  t443 = (v18324 & extract<31:0>(v18118))
  t444 = (v18327 | extract<31:0>(v18297))
  t445 = (v18241 + v18335)
  t446 = (v18408 & 0x3ff)
  t447 = (0x3ff & v18408)
  t448 = (v18408 << 0x14)
  t449 = (v18174 & 0xfffff)
  t450 = (v18463 | v18451)
  t451 = extract<31:24>(v18471)
  t452 = extract<23:16>(v18471)
  t453 = extract<15:8>(v18471)
  t454 = extract<7:0>(v18471)
  t455 = (v17982 >> 0x1e)
  t456 = -(extract<15:0>(v18419))
  t457 = (v18335 + v18241)
  t458 = (v18538 & 0x3ff)
  t459 = (extract<7:0>(v18497) + ((((v18552 == 1) ? 0x1 : 0x0) & ((((~(v18291) & ~(v18295)) == 1) ? 0x1 : 0x0) | (((v18320 == 1) ? 0x1 : 0x0) & (((~(v18112) & ~(v18116)) == 1) ? 0x1 : 0x0)))) | (((~(v18516) & ~(v18520)) == 1) ? 0x1 : 0x0)))
  t460 = zext<?>(v18665)
  t461 = (v18666 << 0x1e)
  t462 = (v18471 & 0x3fffffff)
  t463 = (v18679 | v18669)
  t464 = extract<31:24>(v18687)
  t465 = extract<23:16>(v18687)
  t466 = extract<15:8>(v18687)
  t467 = extract<7:0>(v18687)
  t468 = extract<31:0>(v18971)
  t469 = (v19034 - v19041)
  t470 = ((v19049 == 1) ? 0x1 : 0x0)
  t471 = extract<31:0>(v19053)
  t472 = (v18973 & extract<31:0>(v19053))
  t473 = extract<63:56>(v19106)
  t474 = extract<55:48>(v19106)
  t475 = extract<47:40>(v19106)
  t476 = extract<39:32>(v19106)
  t477 = extract<31:24>(v19106)
  t478 = extract<23:16>(v19106)
  t479 = extract<15:8>(v19106)
  t480 = extract<63:56>(v19315)
  t481 = extract<55:48>(v19315)
  t482 = extract<47:40>(v19315)
  t483 = extract<39:32>(v19315)
  t484 = extract<31:24>(v19315)
  t485 = extract<23:16>(v19315)
  t486 = extract<15:8>(v19315)
  t487 = extract<63:56>(v19344)
  t488 = extract<55:48>(v19344)
  t489 = extract<47:40>(v19344)
  t490 = extract<39:32>(v19344)
  t491 = extract<31:24>(v19344)
  t492 = extract<23:16>(v19344)
  t493 = extract<15:8>(v19344)
  t494 = extract<63:56>(v19359)
  t495 = extract<55:48>(v19359)
  t496 = extract<47:40>(v19359)
  t497 = extract<39:32>(v19359)
  t498 = extract<31:24>(v19359)
  t499 = extract<23:16>(v19359)
  t500 = extract<15:8>(v19359)
  t501 = extract<63:56>(v19749)
  t502 = extract<55:48>(v19749)
  t503 = extract<47:40>(v19749)
  t504 = extract<39:32>(v19749)
  t505 = extract<31:24>(v19749)
  t506 = extract<23:16>(v19749)
  t507 = extract<15:8>(v19749)
  t508 = extract<63:56>(v20036)
  t509 = extract<55:48>(v20036)
  t510 = extract<47:40>(v20036)
  t511 = extract<39:32>(v20036)
  t512 = extract<31:24>(v20036)
  t513 = extract<23:16>(v20036)
  t514 = extract<15:8>(v20036)
  t515 = (v19064 & 0x1)
  t516 = extract<63:56>(v20242)
  t517 = extract<55:48>(v20242)
  t518 = extract<47:40>(v20242)
  t519 = extract<39:32>(v20242)
  t520 = extract<31:24>(v20241)
  t521 = extract<23:16>(v20241)
  t522 = extract<15:8>(v20241)
  t523 = extract<63:56>(v20260)
  t524 = extract<55:48>(v20260)
  t525 = extract<47:40>(v20260)
  t526 = extract<39:32>(v20260)
  t527 = extract<31:24>(v20260)
  t528 = extract<23:16>(v20260)
  t529 = extract<15:8>(v20260)
  t530 = extract<63:56>(v20285)
  t531 = extract<55:48>(v20285)
  t532 = extract<47:40>(v20285)
  t533 = extract<39:32>(v20285)
  t534 = extract<31:24>(v20285)
  t535 = extract<23:16>(v20285)
  t536 = extract<15:8>(v20285)
  t537 = extract<63:56>(v20298)
  t538 = extract<55:48>(v20298)
  t539 = extract<47:40>(v20298)
  t540 = extract<39:32>(v20298)
  t541 = extract<31:24>(v20298)
  t542 = extract<23:16>(v20298)
  t543 = extract<15:8>(v20298)
  t544 = extract<31:0>(v20334)
  t545 = extract<63:56>(v21000)
  t546 = extract<55:48>(v21000)
  t547 = extract<47:40>(v21000)
  t548 = extract<39:32>(v21000)
  t549 = extract<31:24>(v21000)
  t550 = extract<23:16>(v21000)
  t551 = extract<15:8>(v21000)
  t552 = extract<63:56>(v21166)
  t553 = extract<55:48>(v21166)
  t554 = extract<47:40>(v21166)
  t555 = extract<39:32>(v21166)
  t556 = extract<31:24>(v21166)
  t557 = extract<23:16>(v21166)
  t558 = extract<15:8>(v21166)
  t559 = (extract<31:0>(v21033) & 0x1)
  t560 = extract<63:56>(v21237)
  t561 = extract<55:48>(v21237)
  t562 = extract<47:40>(v21237)
  t563 = extract<39:32>(v21237)
  t564 = extract<31:24>(v21236)
  t565 = extract<23:16>(v21236)
  t566 = extract<15:8>(v21236)
  t567 = extract<63:56>(v21259)
  t568 = extract<55:48>(v21259)
  t569 = extract<47:40>(v21259)
  t570 = extract<39:32>(v21259)
  t571 = extract<31:24>(v21259)
  t572 = extract<23:16>(v21259)
  t573 = extract<15:8>(v21259)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e52b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180903201: mov rbp, rsp
    rbp = v2770;

    // 0x180903204: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x18090320b: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x180903210: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180903230: imul rax, r9
    rax = t1;

    // 0x18090323b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180903297: imul rdi, r9
    rdi = t2;

    // 0x18090329b: add rdi, rbp
    rdi = t3;

    // 0x18090329e: add rdi, -0x2f0
    rdi = t4;

    // 0x1809032a5: add rsi, rdi
    rsi = v2894;

    // 0x1809032a8: sub rsi, rdx
    rsi = t5;

    // 0x1809032b5: add rdi, rsi
    rdi = t6;

    // 0x1809032b8: imul rdi, r10
    rdi = v2920;

    // 0x1809032bc: add rax, rcx
    rax = v2804;

    // 0x1809032bf: add rax, rdx
    rax = t7;

    // 0x1809032c2: add rax, rdi
    rax = t8;

    // 0x1809032d3: mov r11, r8
    r11 = v2794;

    // 0x1809032e7: mov rdi, rcx
    rdi = v2958;

    // 0x1809032ea: mov r9, rcx
    r9 = v2958;

    // 0x1809032ed: xor rdi, rsi
    rdi = v2975;

    // 0x1809032f4: mov rcx, rdi
    rcx = v2988;

    // 0x1809032fb: mov rdx, rdi
    rdx = v2988;

    // 0x18090330f: mov r8, r9
    r8 = v2979;

    // 0x180903312: xor r8, rbx
    r8 = v3017;

    // 0x180903319: mov rcx, r8
    rcx = v3028;

    // 0x180903320: mov r14, r8
    r14 = v3028;

    // 0x18090333e: mov r8, r9
    r8 = v2979;

    // 0x180903345: xor r8, rdi
    r8 = v3075;

    // 0x18090334c: mov rcx, r8
    rcx = v3097;

    // 0x180903353: mov rsi, r8
    rsi = v3097;

    // 0x18090336a: xor r9, r8
    r9 = v3133;

    // 0x180903371: mov rcx, r9
    rcx = v3142;

    // 0x180903378: mov r10, r9
    r10 = v3142;

    // 0x180903409: xor rdx, qword ptr [r12 + 0x120]
    rdx = t9;

    // 0x180903426: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180903432: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18090343d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180903461: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18090346d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18090347c: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18090348b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18090349a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809034a9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1809034b8: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1809034e5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180903543: add rcx, rdx
    rcx = v3590;

    // 0x180903556: mov rcx, rdx
    rcx = v3633;

    // 0x180903584: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180903589: imul rcx, qword ptr [rbp - 0x200]
    rcx = v3641;

    // 0x1809035bf: mov r10, r8
    r10 = v3755;

    // 0x180903608: mov r14, r9
    r14 = v3879;

    // 0x18090366d: mov rsi, r14
    rsi = v4081;

    // 0x180903685: mov r8, rdx
    r8 = v4114;

    // 0x180903688: mov r14, qword ptr [rbp - 0x58]
    r14 = v2819;

    // 0x1809036a4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3755;

    // 0x180903730: mov r9, rdx
    r9 = v4388;

    // 0x180903733: xor r9, rdi
    r9 = v4395;

    // 0x18090373a: mov rcx, r9
    rcx = v4406;

    // 0x180903741: mov r8, r9
    r8 = v4406;

    // 0x180903748: shr r8, cl
    r8 = v4421;

    // 0x18090375f: mov r9, rdx
    r9 = v4388;

    // 0x180903762: xor r9, rdi
    r9 = v4453;

    // 0x180903769: mov rcx, r9
    rcx = v4464;

    // 0x180903770: mov rsi, r9
    rsi = v4464;

    // 0x180903777: shr rsi, cl
    rsi = v4479;

    // 0x18090379b: mov r9, rdx
    r9 = v4388;

    // 0x18090379e: xor r9, r8
    r9 = v4520;

    // 0x1809037a5: mov rcx, r9
    rcx = v4531;

    // 0x1809037ac: mov r10, r9
    r10 = v4531;

    // 0x1809037d7: xor rdx, r9
    rdx = v4587;

    // 0x1809037de: mov rcx, rdx
    rcx = v4596;

    // 0x1809037e5: mov r10, rdx
    r10 = v4596;

    // 0x18090383a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4081;

    // 0x18090384c: mov r10, r13
    r10 = v3573;

    // 0x180903853: mov r9, r15
    r9 = v3672;

    // 0x18090385a: mov rdi, r15
    rdi = v3672;

    // 0x180903892: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3755;

    // 0x180903896: mov rcx, rdx
    rcx = v4904;

    // 0x180903914: mov rax, qword ptr [rbp - 0x30]
    rax = v3755;

    // 0x18090391e: mov rax, qword ptr [rbp - 0x10]
    rax = v3672;

    // 0x180903929: mov rax, qword ptr [rbp - 0x18]
    rax = v3573;

    // 0x18090399c: mov r12, qword ptr [rbp - 0x18]
    r12 = v3573;

    // 0x1809039a0: mov rsi, r12
    rsi = v5326;

    // 0x1809039a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3755;

    // 0x1809039b6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3672;

    // 0x1809039ba: mov rcx, r11
    rcx = v5357;

    // 0x180903a13: mov rdx, r12
    rdx = v5326;

    // 0x180903a2a: mov r13, rdx
    r13 = v5522;

    // 0x180903a48: mov rsi, rdi
    rsi = v5572;

    // 0x180903a4b: xor rsi, rdx
    rsi = v5579;

    // 0x180903a52: mov rcx, rsi
    rcx = v5590;

    // 0x180903a59: mov r12, rsi
    r12 = v5590;

    // 0x180903a6d: mov r10, rdi
    r10 = v5572;

    // 0x180903a70: xor r10, r8
    r10 = v5619;

    // 0x180903a77: mov rcx, r10
    rcx = v5630;

    // 0x180903a7e: mov r11, r10
    r11 = v5630;

    // 0x180903ab0: mov r8, rdi
    r8 = v5572;

    // 0x180903ab3: xor r8, rsi
    r8 = v5697;

    // 0x180903aba: mov rcx, r8
    rcx = v5708;

    // 0x180903ac1: mov r10, r8
    r10 = v5708;

    // 0x180903aef: xor rdi, rdx
    rdi = v5771;

    // 0x180903af6: mov rcx, rdi
    rcx = v5780;

    // 0x180903afd: mov r8, rdi
    r8 = v5780;

    // 0x180903b40: mov r11, qword ptr [rbp - 0x58]
    r11 = v2819;

    // 0x180903bc8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4737;

    // 0x180903bfe: mov rsi, rdi
    rsi = v6186;

    // 0x180903c01: xor rsi, rdx
    rsi = v6193;

    // 0x180903c08: mov rcx, rsi
    rcx = v6204;

    // 0x180903c0f: mov rax, rsi
    rax = v6204;

    // 0x180903c26: mov r9, rdi
    r9 = v6186;

    // 0x180903c29: xor r9, r8
    r9 = v6240;

    // 0x180903c30: mov rcx, r9
    rcx = v6251;

    // 0x180903c37: mov rsi, r9
    rsi = v6251;

    // 0x180903c59: mov r8, rdi
    r8 = v6186;

    // 0x180903c5c: xor r8, rdx
    r8 = v6302;

    // 0x180903c63: mov rcx, r8
    rcx = v6313;

    // 0x180903c6a: mov r10, r8
    r10 = v6313;

    // 0x180903ca5: xor rdi, rdx
    rdi = v6385;

    // 0x180903cac: mov rcx, rdi
    rcx = v6394;

    // 0x180903cb3: mov rsi, rdi
    rsi = v6394;

    // 0x180903d46: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3573;

    // 0x180903d4a: mov rax, rdi
    rax = v6664;

    // 0x180903d51: mov r14, qword ptr [rbp - 0x10]
    r14 = v3672;

    // 0x180903d55: mov rcx, r14
    rcx = v6675;

    // 0x180903d63: mov rax, rdi
    rax = v6664;

    // 0x180903d6a: mov rcx, r14
    rcx = v6675;

    // 0x180903d82: mov r13, rdi
    r13 = v6742;

    // 0x180903d94: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3755;

    // 0x180903d98: mov rsi, rdi
    rsi = v6767;

    // 0x180903dc2: mov rsi, rdi
    rsi = v6767;

    // 0x180903dc5: mov r15, rdi
    r15 = v6767;

    // 0x180903e2f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5504;

    // 0x180903e3c: mov r11, rcx
    r11 = v7000;

    // 0x180903e52: mov r9, rdi
    r9 = v7020;

    // 0x180903e55: xor r9, r8
    r9 = v7027;

    // 0x180903e5c: mov rcx, r9
    rcx = v7038;

    // 0x180903e63: mov rsi, r9
    rsi = v7038;

    // 0x180903e83: mov r8, rdi
    r8 = v7020;

    // 0x180903e86: xor r8, rdx
    r8 = v7092;

    // 0x180903e8d: mov rcx, r8
    rcx = v7103;

    // 0x180903e94: mov r9, r8
    r9 = v7103;

    // 0x180903eb2: mov r8, rdi
    r8 = v7020;

    // 0x180903eb5: xor r8, rbx
    r8 = v7150;

    // 0x180903ebc: mov rcx, r8
    rcx = v7161;

    // 0x180903ec3: mov rdx, r8
    rdx = v7161;

    // 0x180903eee: xor rdi, r8
    rdi = v7217;

    // 0x180903ef5: mov rcx, rdi
    rcx = v7226;

    // 0x180903efc: mov r9, rdi
    r9 = v7226;

    // 0x180903f7e: mov rax, r14
    rax = v6675;

    // 0x180903f85: mov r10, qword ptr [rbp - 0x18]
    r10 = v3573;

    // 0x180903f89: mov rcx, r10
    rcx = v7444;

    // 0x180903fa9: mov rdx, r15
    rdx = v6821;

    // 0x180903fd5: mov rdx, r15
    rdx = v6821;

    // 0x180903fe3: mov rdx, r14
    rdx = v6675;

    // 0x180903fe6: mov rcx, r14
    rcx = v6675;

    // 0x180903ff3: mov rsi, r10
    rsi = v7444;

    // 0x180903ff6: mov r14, r10
    r14 = v7444;

    // 0x180904037: mov r8, r14
    r8 = v7596;

    // 0x18090403e: mov r12, r15
    r12 = v6821;

    // 0x180904049: mov r14, rcx
    r14 = v7576;

    // 0x1809040af: mov r8, r15
    r8 = v6821;

    // 0x1809040ba: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3560;

    // 0x1809040c3: mov r15, qword ptr [rbp - 0x18]
    r15 = v3573;

    // 0x1809040c7: mov rdi, r15
    rdi = v7944;

    // 0x1809040e5: mov rsi, r8
    rsi = v7915;

    // 0x1809040e8: mov r13, r8
    r13 = v7915;

    // 0x1809040f6: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7448;

    // 0x18090416a: mov r11, r10
    r11 = v8163;

    // 0x18090416d: xor r11, rax
    r11 = v8170;

    // 0x180904174: mov rcx, r11
    rcx = v8181;

    // 0x18090417b: mov r12, r11
    r12 = v8181;

    // 0x18090418f: mov r8, r10
    r8 = v8163;

    // 0x180904192: xor r8, rax
    r8 = v8210;

    // 0x180904199: mov rcx, r8
    rcx = v8221;

    // 0x1809041a0: mov rdx, r8
    rdx = v8221;

    // 0x1809041b4: mov rdi, r10
    rdi = v8163;

    // 0x1809041b7: xor rdi, rax
    rdi = v8250;

    // 0x1809041be: mov rcx, rdi
    rcx = v8261;

    // 0x1809041c5: mov rsi, rdi
    rsi = v8261;

    // 0x1809041d9: xor r10, r14
    r10 = v8290;

    // 0x1809041e0: mov rcx, r10
    rcx = v8299;

    // 0x1809041e7: mov r9, r10
    r9 = v8299;

    // 0x1809041f1: mov rax, qword ptr [rbp - 0x50]
    rax = v3560;

    // 0x1809041fa: mov rcx, r13
    rcx = v7994;

    // 0x1809041fd: mov r13, qword ptr [rbp - 0x10]
    r13 = v3672;

    // 0x180904214: mov r15, rax
    r15 = v8348;

    // 0x1809042bb: mov r12, r15
    r12 = v8385;

    // 0x1809042cf: mov r15, qword ptr [rbp - 0x18]
    r15 = v3573;

    // 0x1809042d3: mov rax, r15
    rax = v8600;

    // 0x1809042e0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3755;

    // 0x1809042e4: mov rsi, rcx
    rsi = v8620;

    // 0x1809042f2: mov rbx, r13
    rbx = v8339;

    // 0x1809042f5: mov r8, r13
    r8 = v8339;

    // 0x1809043dd: mov r9, qword ptr [rbp - 0x58]
    r9 = v2819;

    // 0x180904434: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5504;

    // 0x180904461: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7652;

    // 0x180904471: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7855;

    // 0x180904484: mov rdx, rax
    rdx = v9258;

    // 0x1809044bb: mov rdx, rsi
    rdx = v9341;

    // 0x1809044be: xor rdx, rax
    rdx = v9348;

    // 0x1809044c5: mov rcx, rdx
    rcx = v9359;

    // 0x1809044cc: mov rdi, rdx
    rdi = v9359;

    // 0x1809044d3: shr rdi, cl
    rdi = v9374;

    // 0x1809044e0: mov r11, rsi
    r11 = v9341;

    // 0x1809044e3: xor r11, r10
    r11 = v9388;

    // 0x1809044ea: mov rcx, r11
    rcx = v9399;

    // 0x1809044f1: mov r9, r11
    r9 = v9399;

    // 0x180904505: mov r15, rsi
    r15 = v9341;

    // 0x180904508: xor r15, r14
    r15 = v9428;

    // 0x18090450f: mov rcx, r15
    rcx = v9439;

    // 0x180904516: mov r12, r15
    r12 = v9439;

    // 0x18090452a: xor rsi, r13
    rsi = v9468;

    // 0x180904531: mov rcx, rsi
    rcx = v9477;

    // 0x180904538: mov rax, rsi
    rax = v9477;

    // 0x1809045ad: mov r15, qword ptr [rbp - 0x30]
    r15 = v3755;

    // 0x1809045b1: mov rax, r15
    rax = v9651;

    // 0x1809045d9: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7416;

    // 0x1809045f2: mov rax, rdx
    rax = v9741;

    // 0x180904626: mov r8, qword ptr [rbp - 0x218]
    r8 = v3534;

    // 0x180904671: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2819;

    // 0x180904698: mov rax, qword ptr [rbp - 0x10]
    rax = v8907;

    // 0x1809046da: mov rcx, r15
    rcx = v9651;

    // 0x1809046df: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3560;

    // 0x1809046ea: mov r9, r15
    r9 = v9651;

    // 0x180904724: mov rdi, rsi
    rdi = v10100;

    // 0x180904734: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3772;

    // 0x180904788: mov r8, rdi
    r8 = v10201;

    // 0x18090478f: mov rdi, rdx
    rdi = v10348;

    // 0x180904818: mov rdi, rdx
    rdi = v10539;

    // 0x18090481b: xor rdi, rax
    rdi = v10546;

    // 0x180904822: mov rcx, rdi
    rcx = v10557;

    // 0x180904829: mov rsi, rdi
    rsi = v10557;

    // 0x18090483d: mov r11, rdx
    r11 = v10539;

    // 0x180904840: xor r11, rax
    r11 = v10586;

    // 0x180904847: mov rcx, r11
    rcx = v10597;

    // 0x18090484e: mov r14, r11
    r14 = v10597;

    // 0x180904862: mov r13, rdx
    r13 = v10539;

    // 0x180904865: xor r13, r10
    r13 = v10626;

    // 0x18090486c: mov rcx, r13
    rcx = v10637;

    // 0x180904873: mov r12, r13
    r12 = v10637;

    // 0x180904887: xor rdx, r15
    rdx = v10666;

    // 0x18090488e: mov rcx, rdx
    rcx = v10675;

    // 0x180904895: mov r9, rdx
    r9 = v10675;

    // 0x1809048a5: mov rax, qword ptr [rbp - 0x50]
    rax = v3560;

    // 0x18090498d: mov r11, qword ptr [rbp - 0x50]
    r11 = v3560;

    // 0x180904991: mov rax, r11
    rax = v11025;

    // 0x180904998: mov r15, qword ptr [rbp - 0x110]
    r15 = v4908;

    // 0x1809049d6: mov r12, qword ptr [rbp - 0x118]
    r12 = v4959;

    // 0x180904a8c: mov r8, rcx
    r8 = v11411;

    // 0x180904aa1: mov rcx, r11
    rcx = v11025;

    // 0x180904aa8: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5339;

    // 0x180904aea: mov rsi, r9
    rsi = v11556;

    // 0x180904b09: mov rdx, r14
    rdx = v11584;

    // 0x180904b0c: xor rdx, rax
    rdx = v11591;

    // 0x180904b13: mov rcx, rdx
    rcx = v11602;

    // 0x180904b1a: mov r9, rdx
    r9 = v11602;

    // 0x180904b2e: mov r10, r14
    r10 = v11584;

    // 0x180904b31: xor r10, rax
    r10 = v11631;

    // 0x180904b38: mov rcx, r10
    rcx = v11642;

    // 0x180904b3f: mov r15, r10
    r15 = v11642;

    // 0x180904b53: mov r12, r14
    r12 = v11584;

    // 0x180904b56: xor r12, rdi
    r12 = v11671;

    // 0x180904b5d: mov rcx, r12
    rcx = v11682;

    // 0x180904b64: mov r8, r12
    r8 = v11682;

    // 0x180904b78: xor r14, r13
    r14 = v11711;

    // 0x180904b7f: mov rcx, r14
    rcx = v11720;

    // 0x180904b86: mov rax, r14
    rax = v11720;

    // 0x180904b98: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3755;

    // 0x180904c83: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3772;

    // 0x180904ca5: mov rdx, qword ptr [rbp - 0x240]
    rdx = v10227;

    // 0x180904d1e: mov r12, qword ptr [rbp - 0x58]
    r12 = v2819;

    // 0x180904d93: mov rax, qword ptr [rbp - 0x170]
    rax = v11173;

    // 0x180904db2: mov rdx, rax
    rdx = v12500;

    // 0x180904dec: mov rax, r8
    rax = v12583;

    // 0x180904def: xor rax, rcx
    rax = v12590;

    // 0x180904df6: mov rcx, rax
    rcx = v12601;

    // 0x180904dfd: mov r11, rax
    r11 = v12601;

    // 0x180904e11: mov rdx, r8
    rdx = v12583;

    // 0x180904e14: xor rdx, rcx
    rdx = v12630;

    // 0x180904e1b: mov rcx, rdx
    rcx = v12641;

    // 0x180904e22: mov r9, rdx
    r9 = v12641;

    // 0x180904e36: mov rdi, r8
    rdi = v12583;

    // 0x180904e39: xor rdi, r12
    rdi = v12670;

    // 0x180904e40: mov rcx, rdi
    rcx = v12681;

    // 0x180904e47: mov rsi, rdi
    rsi = v12681;

    // 0x180904e80: xor r8, r14
    r8 = v12775;

    // 0x180904e87: mov rcx, r8
    rcx = v12784;

    // 0x180904e8e: mov r13, r8
    r13 = v12784;

    // 0x180904f13: mov rdx, qword ptr [rbp - 0x188]
    rdx = v11006;

    // 0x180904f2c: mov rax, rdx
    rax = v12984;

    // 0x180904f49: mov rdx, qword ptr [rbp - 0x270]
    rdx = v8711;

    // 0x180904f54: mov rax, qword ptr [rbp - 0x10]
    rax = v8907;

    // 0x180904f62: mov rdi, rdx
    rdi = v13059;

    // 0x180904fba: mov r15, qword ptr [rbp - 0x248]
    r15 = v10938;

    // 0x180905019: mov rsi, qword ptr [rbp - 0x218]
    rsi = v3534;

    // 0x1809050d3: mov r8, qword ptr [rbp - 0x50]
    r8 = v3560;

    // 0x1809050d7: mov rcx, r8
    rcx = v13615;

    // 0x1809050de: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v6771;

    // 0x1809050f9: mov r14, rdi
    r14 = v13626;

    // 0x180905111: mov rdx, r8
    rdx = v13615;

    // 0x180905114: mov r10, r8
    r10 = v13615;

    // 0x18090511b: mov r15, qword ptr [rbp - 0x278]
    r15 = v8624;

    // 0x18090514f: mov rsi, r10
    rsi = v13693;

    // 0x180905152: mov r13, r10
    r13 = v13693;

    // 0x180905159: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v8739;

    // 0x1809051a8: mov rdi, r12
    rdi = v13795;

    // 0x1809051bb: mov rdx, r11
    rdx = v13776;

    // 0x1809051d4: mov rdi, rdx
    rdi = v13997;

    // 0x1809051de: mov rdx, r13
    rdx = v13786;

    // 0x1809051e5: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v6823;

    // 0x18090525d: mov rdi, r10
    rdi = v14208;

    // 0x180905260: xor rdi, rcx
    rdi = v14215;

    // 0x180905267: mov rcx, rdi
    rcx = v14226;

    // 0x18090526e: mov rsi, rdi
    rsi = v14226;

    // 0x180905275: shr rsi, cl
    rsi = v14241;

    // 0x180905282: mov r9, r10
    r9 = v14208;

    // 0x180905285: xor r9, r8
    r9 = v14255;

    // 0x18090528c: mov rcx, r9
    rcx = v14266;

    // 0x180905293: mov r11, r9
    r11 = v14266;

    // 0x1809052a7: mov r14, r10
    r14 = v14208;

    // 0x1809052aa: xor r14, rbx
    r14 = v14295;

    // 0x1809052b1: mov rcx, r14
    rcx = v14306;

    // 0x1809052b8: mov r15, r14
    r15 = v14306;

    // 0x1809052cc: xor r10, r12
    r10 = v14335;

    // 0x1809052d3: mov rcx, r10
    rcx = v14344;

    // 0x1809052da: mov rdx, r10
    rdx = v14344;

    // 0x1809052e9: mov r13, qword ptr [rbp - 0x30]
    r13 = v11765;

    // 0x180905371: mov r8, qword ptr [rbp - 0x50]
    r8 = v3560;

    // 0x180905375: mov rcx, r8
    rcx = v14574;

    // 0x180905383: mov r14, qword ptr [rbp - 0x280]
    r14 = v7496;

    // 0x1809053ba: mov rax, qword ptr [rbp - 0x20]
    rax = v4737;

    // 0x1809053be: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13997;

    // 0x180905407: mov rax, r8
    rax = v14574;

    // 0x18090540a: mov rsi, r8
    rsi = v14574;

    // 0x180905411: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7556;

    // 0x180905452: mov rdi, rsi
    rdi = v14802;

    // 0x180905459: mov r13, qword ptr [rbp - 0x38]
    r13 = v7705;

    // 0x18090548f: mov rcx, r13
    rcx = v14911;

    // 0x1809054b4: mov rcx, qword ptr [rbp - 0x268]
    rcx = v7996;

    // 0x1809054d8: mov rsi, qword ptr [rbp - 0x178]
    rsi = v14578;

    // 0x18090553e: mov r14, r10
    r14 = v15288;

    // 0x180905541: xor r14, rax
    r14 = v15295;

    // 0x180905548: mov rcx, r14
    rcx = v15306;

    // 0x18090554f: mov rdx, r14
    rdx = v15306;

    // 0x180905563: mov r9, r10
    r9 = v15288;

    // 0x180905566: xor r9, rax
    r9 = v15335;

    // 0x18090556d: mov rcx, r9
    rcx = v15346;

    // 0x180905574: mov r8, r9
    r8 = v15346;

    // 0x180905588: mov r11, r10
    r11 = v15288;

    // 0x18090558b: xor r11, rax
    r11 = v15375;

    // 0x180905592: mov rcx, r11
    rcx = v15386;

    // 0x180905599: mov rdi, r11
    rdi = v15386;

    // 0x1809055ad: xor r10, r13
    r10 = v15415;

    // 0x1809055b4: mov rcx, r10
    rcx = v15424;

    // 0x1809055bb: mov rsi, r10
    rsi = v15424;

    // 0x1809055cb: mov r12, qword ptr [rbp - 0x30]
    r12 = v11765;

    // 0x180905668: mov r8, qword ptr [rbp - 0x58]
    r8 = v2819;

    // 0x1809056ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3560;

    // 0x1809056f8: mov rax, qword ptr [rbp - 0x38]
    rax = v15038;

    // 0x18090574e: mov rsi, rax
    rsi = v16010;

    // 0x180905751: xor rsi, rcx
    rsi = v16017;

    // 0x180905758: mov rcx, rsi
    rcx = v16028;

    // 0x18090575f: mov rdi, rsi
    rdi = v16028;

    // 0x180905773: mov r10, rax
    r10 = v16010;

    // 0x180905776: xor r10, r12
    r10 = v16057;

    // 0x18090577d: mov rcx, r10
    rcx = v16068;

    // 0x180905784: mov r11, r10
    r11 = v16068;

    // 0x180905798: mov rdx, rax
    rdx = v16010;

    // 0x18090579b: xor rdx, r14
    rdx = v16097;

    // 0x1809057a2: mov rcx, rdx
    rcx = v16108;

    // 0x1809057a9: mov r15, rdx
    r15 = v16108;

    // 0x1809057bd: xor rax, r9
    rax = v16137;

    // 0x1809057c4: mov rcx, rax
    rcx = v16146;

    // 0x1809057cb: mov r13, rax
    r13 = v16146;

    // 0x18090585c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14688;

    // 0x180905872: mov rax, rcx
    rax = v16394;

    // 0x1809058dc: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13997;

    // 0x18090592d: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3534;

    // 0x1809059be: mov rax, qword ptr [rbp - 0x68]
    rax = v2979;

    // 0x1809059c2: mov r8, qword ptr [rbp - 0x160]
    r8 = v3653;

    // 0x1809059c9: add rax, r8
    rax = v16878;

    // 0x1809059cc: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3697;

    // 0x1809059e0: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3287;

    // 0x1809059eb: mov rcx, qword ptr [rbp - 0x210]
    rcx = v3482;

    // 0x180905a03: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2819;

    // 0x180905a0d: sub rax, r8
    rax = v16945;

    // 0x180905a1d: mov r10, qword ptr [rbp - 0x200]
    r10 = v2861;

    // 0x180905a24: imul rcx, r10
    rcx = v16963;

    // 0x180905a28: mov r11, rdx
    r11 = v16897;

    // 0x180905a2b: lea rax, [r8 + rdx]
    rax = v16897;

    // 0x180905a72: sub rdx, r8
    rdx = v17035;

    // 0x180905a78: imul rdx, r9
    rdx = v17062;

    // 0x180905a80: mov rcx, r12
    rcx = v17074;

    // 0x180905aa7: mov r9, r11
    r9 = v16977;

    // 0x180905aaa: add rax, rcx
    rax = v17119;

    // 0x180905ac5: imul rsi, qword ptr [rbp - 0x298]
    rsi = t10;

    // 0x180905acd: mov ecx, esi
    rcx = t11;

    // 0x180905acf: and ecx, 0x7ffffffc
    rcx = t12;

    // 0x180905ad8: lea r15d, [r12 + rsi]
    r15 = t13;

    // 0x180905adc: mov rcx, rsi
    rcx = v17154;

    // 0x180905adf: and r15d, ebx
    r15 = t14;

    // 0x180905ae2: mov r11, r12
    r11 = v17074;

    // 0x180905af2: mov r13, rcx
    r13 = v17179;

    // 0x180905af5: mov r8, rcx
    r8 = v17179;

    // 0x180905afc: shr r13, 0x1f
    r13 = t15;

    // 0x180905b00: mov ecx, r13d
    rcx = t16;

    // 0x180905b03: and ecx, ebx
    rcx = t17;

    // 0x180905b0d: seta dl
    rdx = t18;

    // 0x180905b10: lea edi, [rdx + r13]
    rdi = t19;

    // 0x180905b14: add r11d, edi
    r11 = t19;

    // 0x180905b17: mov r14d, r11d
    r14 = t19;

    // 0x180905b1a: shl r11, 0x1f
    r11 = t20;

    // 0x180905b1e: or r15, r11
    r15 = t21;

    // 0x180905b21: and r14d, ebx
    r14 = t22;

    // 0x180905b28: mov rcx, r8
    rcx = v17220;

    // 0x180905b2b: shr rcx, 0x3e
    rcx = t23;

    // 0x180905b33: add r12b, cl
    r12 = t24;

    // 0x180905b39: seta sil
    rsi = t25;

    // 0x180905b43: sete dil
    rdi = t26;

    // 0x180905b47: and dl, dil
    rdx = t27;

    // 0x180905b4a: or dl, sil
    rdx = t28;

    // 0x180905b4d: add dl, r12b
    rdx = t29;

    // 0x180905b50: movzx edx, dl
    rdx = t30;

    // 0x180905b53: shl rdx, 0x3e
    rdx = t31;

    // 0x180905b61: and r15, rcx
    r15 = t32;

    // 0x180905b64: mov r14, r9
    r14 = v17127;

    // 0x180905b67: sub r15, r9
    r15 = t33;

    // 0x180905b6a: sub r15, rax
    r15 = v17408;

    // 0x180905b6d: add r15, rdx
    r15 = t34;

    // 0x180905b70: mov r12, qword ptr [rbp - 0x160]
    r12 = v17035;

    // 0x180905b77: mov rdx, r12
    rdx = v17432;

    // 0x180905b7a: sub rdx, rax
    rdx = v17434;

    // 0x180905b7d: add rax, r9
    rax = v17127;

    // 0x180905b80: mov rsi, r10
    rsi = v16971;

    // 0x180905b83: imul r15, r10
    r15 = v17424;

    // 0x180905b87: add rax, r15
    rax = t35;

    // 0x180905b8a: sub rdx, r15
    rdx = t36;

    // 0x180905b8d: mov r11, qword ptr [rbp - 0x98]
    r11 = v17020;

    // 0x180905b94: imul rdx, r11
    rdx = v17466;

    // 0x180905bac: mov r8, qword ptr [rbp - 0x58]
    r8 = v2819;

    // 0x180905bb3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16915;

    // 0x180905bc7: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3287;

    // 0x180905bd2: mov rax, r12
    rax = v17432;

    // 0x180905bd5: mov r10, r12
    r10 = v17432;

    // 0x180905bd8: sub rax, rdx
    rax = v17530;

    // 0x180905bdb: add rdx, r9
    rdx = v17127;

    // 0x180905bde: imul rax, rsi
    rax = v17534;

    // 0x180905be2: mov r9, rsi
    r9 = v17452;

    // 0x180905c03: mov r15, qword ptr [rbp - 0x210]
    r15 = v3482;

    // 0x180905c59: sub r10, rdx
    r10 = v17532;

    // 0x180905c5c: add rdx, r14
    rdx = v17406;

    // 0x180905c5f: imul r10, r9
    r10 = v17676;

    // 0x180905c74: mov rax, qword ptr [rbp - 0xc8]
    rax = v3590;

    // 0x180905c97: imul rsi, rax
    rsi = v17728;

    // 0x180905cab: mov rdx, qword ptr [rsi + rdx]
    rdx = v17664;

    // 0x180905caf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v17179;

    // 0x180905cb3: lea r10d, [rdx + rcx]
    r10 = t37;

    // 0x180905cb7: and r10d, ebx
    r10 = t38;

    // 0x180905cba: mov rsi, rdx
    rsi = v17769;

    // 0x180905cbd: mov rdi, rdx
    rdi = v17769;

    // 0x180905cce: seta dl
    rdx = t39;

    // 0x180905cd1: add esi, edx
    rsi = t40;

    // 0x180905cd3: add r13d, esi
    r13 = t41;

    // 0x180905cd6: and ebx, r13d
    rbx = t42;

    // 0x180905cd9: shl r13, 0x1f
    r13 = t43;

    // 0x180905cdd: or r10, r13
    r10 = t44;

    // 0x180905ce4: add dil, byte ptr [rbp - 0x48]
    rdi = t45;

    // 0x180905ceb: seta cl
    rcx = t46;

    // 0x180905cf4: sete bl
    rbx = t47;

    // 0x180905cf7: and dl, bl
    rdx = t48;

    // 0x180905cf9: or dl, cl
    rdx = t49;

    // 0x180905cfb: add dl, dil
    rdx = t50;

    // 0x180905d08: and r10, rcx
    r10 = t51;

    // 0x180905d0b: movzx ecx, dl
    rcx = t52;

    // 0x180905d0e: shl rcx, 0x3e
    rcx = t53;

    // 0x180905d12: or r10, rcx
    r10 = t54;

    // 0x180905d23: sub rcx, r10
    rcx = t55;

    // 0x180905d26: imul rcx, rax
    rcx = v17959;

    // 0x180905d31: imul ecx, dword ptr [rbp - 0x2a0], 0x60e33425
    rcx = t56;

    // 0x180905d3b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v17480;

    // 0x180905d47: mov rax, qword ptr [rbp - 0x140]
    rax = v9955;

    // 0x180905d51: mov r9, rdx
    r9 = v17991;

    // 0x180905d54: lea edx, [rcx + r13]
    rdx = t56;

    // 0x180905d58: mov r8, rcx
    r8 = v17983;

    // 0x180905d5b: mov esi, edx
    rsi = t56;

    // 0x180905d5d: sub edx, eax
    rdx = t56;

    // 0x180905d69: and esi, ebx
    rsi = t57;

    // 0x180905d6b: and edx, ebx
    rdx = t58;

    // 0x180905d79: mov eax, r8d
    rax = t56;

    // 0x180905d7c: shr eax, 0xa
    rax = t59;

    // 0x180905d7f: add r11d, eax
    r11 = t59;

    // 0x180905d85: mov r14, r9
    r14 = v18002;

    // 0x180905d96: seta r9b
    r9 = t60;

    // 0x180905da4: add r11d, r9d
    r11 = t61;

    // 0x180905da7: mov esi, r11d
    rsi = t61;

    // 0x180905daa: sub r11d, r12d
    r11 = t61;

    // 0x180905dad: sub r11d, r10d
    r11 = t61;

    // 0x180905db0: mov edi, r11d
    rdi = t61;

    // 0x180905db3: shl r11d, 0xa
    r11 = t62;

    // 0x180905db7: or r11d, edx
    r11 = t63;

    // 0x180905dbe: and esi, ebx
    rsi = t64;

    // 0x180905dc0: and edi, ebx
    rdi = t65;

    // 0x180905dce: mov edx, r8d
    rdx = t56;

    // 0x180905dd8: shr edx, 0x14
    rdx = t66;

    // 0x180905dde: add r13d, edx
    r13 = t66;

    // 0x180905df3: seta r15b
    r15 = t67;

    // 0x180905df7: add eax, r9d
    rax = t68;

    // 0x180905e01: sete dl
    rdx = t69;

    // 0x180905e04: mov ecx, edx
    rcx = t70;

    // 0x180905e06: and ecx, r9d
    rcx = t71;

    // 0x180905e09: or ecx, r15d
    rcx = t72;

    // 0x180905e31: add r13d, ecx
    r13 = t73;

    // 0x180905e34: mov esi, r13d
    rsi = t73;

    // 0x180905e37: and esi, ebx
    rsi = t74;

    // 0x180905e39: sub r13d, r14d
    r13 = t73;

    // 0x180905e3c: sub r13d, r12d
    r13 = t73;

    // 0x180905e3f: and ebx, r13d
    rbx = t75;

    // 0x180905e42: shl r13d, 0x14
    r13 = t76;

    // 0x180905e4b: mov r14d, dword ptr [rbp - 0x24]
    r14 = t63;

    // 0x180905e4f: and r14d, edi
    r14 = t77;

    // 0x180905e52: or r14d, r13d
    r14 = t78;

    // 0x180905e59: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v17480;

    // 0x180905e63: mov r13d, r8d
    r13 = t56;

    // 0x180905e66: shr r13d, 0x1e
    r13 = t79;

    // 0x180905e6a: mov r14, qword ptr [rbp - 0x48]
    r14 = v18002;

    // 0x180905e76: seta r8b
    r8 = t80;

    // 0x180905e7a: and dl, r9b
    rdx = t81;

    // 0x180905e7d: or r15b, dl
    r15 = t82;

    // 0x180905e80: add ecx, dword ptr [rbp - 0x20]
    rcx = t83;

    // 0x180905e89: sete cl
    rcx = t84;

    // 0x180905e8c: and cl, r15b
    rcx = t85;

    // 0x180905e8f: or cl, r8b
    rcx = t86;

    // 0x180905eb4: add r13b, dil
    r13 = t87;

    // 0x180905eb7: add r13b, cl
    r13 = t88;

    // 0x180905ebd: sub r13b, al
    r13 = t88;

    // 0x180905ec0: movzx eax, r13b
    rax = t89;

    // 0x180905ec4: shl eax, 0x1e
    rax = t90;

    // 0x180905ec7: mov ecx, dword ptr [rbp - 0x24]
    rcx = t78;

    // 0x180905eca: and ecx, 0x3fffffff
    rcx = t91;

    // 0x180905ed0: or ecx, eax
    rcx = t92;

    // 0x180905edf: mov r14, qword ptr [rbp - 0x58]
    r14 = v2819;

    // 0x180905ee6: mov r13, qword ptr [rbp - 0x10]
    r13 = v16915;

    // 0x180905f21: imul r9, qword ptr [rbp - 0x298]
    r9 = t93;

    // 0x180905f33: mov rdx, r9
    rdx = v18762;

    // 0x180905f36: xor rdx, rax
    rdx = t94;

    // 0x180905f39: imul rdx, rax
    rdx = t95;

    // 0x180905f3d: mov rcx, rdx
    rcx = v18777;

    // 0x180905f40: shr rcx, 0x3c
    rcx = t96;

    // 0x180905f44: mov r12, rdx
    r12 = v18777;

    // 0x180905f47: shr r12, 0x20
    r12 = t97;

    // 0x180905f4b: shr r12, cl
    r12 = t98;

    // 0x180905f58: mov rdi, r9
    rdi = v18762;

    // 0x180905f5b: xor rdi, rsi
    rdi = t99;

    // 0x180905f5e: imul rdi, rsi
    rdi = t100;

    // 0x180905f62: mov rcx, rdi
    rcx = v18817;

    // 0x180905f65: shr rcx, 0x3c
    rcx = t101;

    // 0x180905f69: mov rbx, rdi
    rbx = v18817;

    // 0x180905f6c: shr rbx, 0x20
    rbx = t102;

    // 0x180905f70: shr rbx, cl
    rbx = t103;

    // 0x180905f73: xor r12, rdx
    r12 = t104;

    // 0x180905f76: imul r12, rax
    r12 = t105;

    // 0x180905f7a: xor rbx, rdi
    rbx = t106;

    // 0x180905f7d: imul rbx, rsi
    rbx = t107;

    // 0x180905f81: xor rbx, r12
    rbx = t108;

    // 0x180905f8e: xor rax, rbx
    rax = t109;

    // 0x180905f9b: mov rsi, r9
    rsi = v18762;

    // 0x180905f9e: xor rsi, rdx
    rsi = t110;

    // 0x180905fa1: imul rsi, rdx
    rsi = t111;

    // 0x180905fa5: mov rcx, rsi
    rcx = v18895;

    // 0x180905fa8: shr rcx, 0x3c
    rcx = t112;

    // 0x180905fac: mov rdi, rsi
    rdi = v18895;

    // 0x180905faf: shr rdi, 0x20
    rdi = t113;

    // 0x180905fb3: shr rdi, cl
    rdi = t114;

    // 0x180905fb6: xor rdi, rsi
    rdi = t115;

    // 0x180905fb9: imul rdi, rdx
    rdi = t116;

    // 0x180905fbd: xor rdi, r12
    rdi = t117;

    // 0x180905fca: xor rcx, rdi
    rcx = t118;

    // 0x180905fcd: mov r15, qword ptr [rbp - 0x208]
    r15 = v3287;

    // 0x180905fda: or rcx, rax
    rcx = t119;

    // 0x180905fdd: sete dl
    rdx = t120;

    // 0x180905fe0: mov esi, edx
    rsi = t121;

    // 0x180905ff2: mov rax, r9
    rax = v18762;

    // 0x180905ff5: xor rax, rbx
    rax = t122;

    // 0x180905ff8: imul rax, rbx
    rax = t123;

    // 0x180905ffc: mov rcx, rax
    rcx = v18994;

    // 0x180905fff: shr rcx, 0x3c
    rcx = t124;

    // 0x180906003: mov rdx, rax
    rdx = v18994;

    // 0x180906006: shr rdx, 0x20
    rdx = t125;

    // 0x18090600a: shr rdx, cl
    rdx = t126;

    // 0x18090600d: xor rdx, rax
    rdx = t127;

    // 0x180906010: imul rdx, rbx
    rdx = t128;

    // 0x180906014: xor rdx, r12
    rdx = t129;

    // 0x180906029: sete al
    rax = t130;

    // 0x180906032: mov edi, esi
    rdi = t121;

    // 0x180906034: and edi, eax
    rdi = t131;

    // 0x180906036: imul r11, rdi
    r11 = t132;

    // 0x18090603a: sub r11, r10
    r11 = v19072;

    // 0x18090603d: mov r8, qword ptr [rbp - 0x160]
    r8 = v17035;

    // 0x180906044: mov rax, r8
    rax = v19084;

    // 0x180906047: sub rax, r10
    rax = v19086;

    // 0x180906051: lea rcx, [r10 + rbx]
    rcx = v19096;

    // 0x180906055: mov r10, qword ptr [rbp - 0x200]
    r10 = v2861;

    // 0x18090605c: imul r11, r10
    r11 = v19076;

    // 0x180906060: add rcx, r11
    rcx = t133;

    // 0x18090606a: sub rax, r11
    rax = t134;

    // 0x18090606d: mov r11, rax
    r11 = v19125;

    // 0x18090608f: mov rsi, qword ptr [rbp - 0x210]
    rsi = v3482;

    // 0x1809060b9: imul rdx, r10
    rdx = v19170;

    // 0x180906105: mov rax, rbx
    rax = v19096;

    // 0x180906108: add rax, rcx
    rax = v19277;

    // 0x18090610b: imul rdx, rdi
    rdx = t135;

    // 0x18090610f: mov rbx, rdi
    rbx = v19065;

    // 0x180906112: sub rdx, rcx
    rdx = v19287;

    // 0x180906115: sub r8, rcx
    r8 = v19084;

    // 0x180906118: imul rdx, r10
    rdx = v19293;

    // 0x18090611c: mov r13, r10
    r13 = v19100;

    // 0x18090611f: add rax, rdx
    rax = t136;

    // 0x180906129: sub r8, rdx
    r8 = t137;

    // 0x18090612c: mov rax, qword ptr [rbp - 0x98]
    rax = v17020;

    // 0x180906133: imul r11, rax
    r11 = v19133;

    // 0x18090613e: imul r8, rax
    r8 = v19334;

    // 0x18090614e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v17480;

    // 0x180906155: mov rcx, rsi
    rcx = v19376;

    // 0x180906158: or rcx, rax
    rcx = v19374;

    // 0x18090615b: add rax, rsi
    rax = v19374;

    // 0x180906169: lea r14, [rsi + rcx]
    r14 = v19395;

    // 0x18090618b: or r14, rdx
    r14 = v19455;

    // 0x180906198: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2979;

    // 0x18090619c: xor rsi, rdx
    rsi = v19469;

    // 0x1809061a3: mov rcx, rsi
    rcx = v19480;

    // 0x1809061aa: mov rax, rsi
    rax = v19480;

    // 0x1809061cc: mov r8, qword ptr [rbp - 0x18]
    r8 = v17074;

    // 0x1809061d0: mov r10, r8
    r10 = v19529;

    // 0x1809061d3: xor r10, rdx
    r10 = v19527;

    // 0x1809061da: mov rcx, r10
    rcx = v19540;

    // 0x1809061e1: mov rdi, r10
    rdi = v19540;

    // 0x180906209: mov rdx, r8
    rdx = v19529;

    // 0x18090620c: xor rdx, rax
    rdx = v19590;

    // 0x180906213: mov rcx, rdx
    rcx = v19601;

    // 0x18090621a: mov r10, rdx
    r10 = v19601;

    // 0x180906245: mov r10, r8
    r10 = v19529;

    // 0x180906248: xor r10, rax
    r10 = v19657;

    // 0x18090624f: mov rcx, r10
    rcx = v19668;

    // 0x180906256: mov r11, r10
    r11 = v19668;

    // 0x180906277: mov rax, qword ptr [rbp - 0x288]
    rax = v3508;

    // 0x180906285: sub rax, r14
    rax = v19724;

    // 0x180906288: imul rax, r13
    rax = v19737;

    // 0x18090628c: add rax, r14
    rax = v19745;

    // 0x1809062b3: mov r10, r8
    r10 = v19529;

    // 0x1809062b6: xor r10, rdx
    r10 = v19799;

    // 0x1809062bd: mov rcx, r10
    rcx = v19810;

    // 0x1809062c4: mov r11, r10
    r11 = v19810;

    // 0x1809062f6: mov r10, rcx
    r10 = v19881;

    // 0x18090630a: xor r8, rax
    r8 = v19901;

    // 0x180906311: mov rcx, r8
    rcx = v19910;

    // 0x180906318: mov rdx, r8
    rdx = v19910;

    // 0x18090632c: sub rdx, rsi
    rdx = v19950;

    // 0x180906346: xor r9, rax
    r9 = t138;

    // 0x180906349: imul r9, rax
    r9 = t139;

    // 0x18090634d: mov rcx, r9
    rcx = v19984;

    // 0x180906350: shr rcx, 0x3c
    rcx = t140;

    // 0x180906354: mov rdx, r9
    rdx = v19984;

    // 0x180906357: shr rdx, 0x20
    rdx = t141;

    // 0x18090635b: shr rdx, cl
    rdx = t142;

    // 0x180906362: add rdi, rsi
    rdi = v19768;

    // 0x180906365: xor rdx, r9
    rdx = t143;

    // 0x180906368: imul rdx, rax
    rdx = t144;

    // 0x18090636c: xor rdx, r12
    rdx = t145;

    // 0x180906376: mov r12, r13
    r12 = v19313;

    // 0x18090637c: mov r13, qword ptr [rbp - 0x58]
    r13 = v2819;

    // 0x180906383: mov rcx, rdi
    rcx = v20017;

    // 0x180906397: mov rax, rdx
    rax = v20036;

    // 0x18090639a: sub rax, rdi
    rax = v20094;

    // 0x18090639d: mov r15, rdi
    r15 = v20017;

    // 0x1809063a0: sub rax, rcx
    rax = v20096;

    // 0x1809063a3: mov r14, rcx
    r14 = v20090;

    // 0x1809063b4: add r11, rax
    r11 = t146;

    // 0x1809063c1: mov r10, qword ptr [rbp - 0x40]
    r10 = v17769;

    // 0x1809063c5: mov rsi, r10
    rsi = v20139;

    // 0x1809063cf: mov rcx, rsi
    rcx = v20150;

    // 0x1809063d6: mov rax, rsi
    rax = v20150;

    // 0x1809063ea: mov r9, r10
    r9 = v20139;

    // 0x1809063f4: mov rcx, r9
    rcx = v20190;

    // 0x1809063fb: mov r8, r9
    r8 = v20190;

    // 0x180906402: shr r8, cl
    r8 = v20205;

    // 0x180906413: and ebx, r12d
    rbx = t147;

    // 0x18090641d: imul r11, rbx
    r11 = t148;

    // 0x180906425: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v3378;

    // 0x18090642c: add rcx, r15
    rcx = v20275;

    // 0x18090642f: lea rdx, [r14 + r11]
    rdx = v20260;

    // 0x180906437: add rcx, rdx
    rcx = t149;

    // 0x18090644e: sete bl
    rbx = t150;

    // 0x180906454: mov rax, r10
    rax = v20139;

    // 0x180906468: mov rcx, rax
    rcx = v20351;

    // 0x18090646f: mov rdx, rax
    rdx = v20351;

    // 0x1809064a7: mov rdx, r10
    rdx = v20139;

    // 0x1809064b1: mov rcx, rdx
    rcx = v20437;

    // 0x1809064b8: mov rsi, rdx
    rsi = v20437;

    // 0x1809064c2: mov ecx, ebx
    rcx = t151;

    // 0x1809064c4: and cl, dil
    rcx = t152;

    // 0x1809064c7: and cl, r12b
    rcx = t152;

    // 0x180906504: mov rcx, r10
    rcx = v20549;

    // 0x18090650b: mov r14, r10
    r14 = v20549;

    // 0x180906515: mov rax, qword ptr [rbp - 0x98]
    rax = v17020;

    // 0x180906533: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v3391;

    // 0x18090653a: mov r12, r9
    r12 = v20602;

    // 0x18090653d: xor r12, rax
    r12 = t153;

    // 0x180906540: imul r12, rax
    r12 = t154;

    // 0x180906544: mov rcx, r12
    rcx = v20613;

    // 0x180906547: shr rcx, 0x3c
    rcx = t155;

    // 0x18090654b: mov r13, r12
    r13 = v20613;

    // 0x18090654e: shr r13, 0x20
    r13 = t156;

    // 0x180906552: shr r13, cl
    r13 = t157;

    // 0x18090655f: mov r11, r9
    r11 = v20602;

    // 0x180906562: xor r11, rax
    r11 = t158;

    // 0x180906565: imul r11, rax
    r11 = t159;

    // 0x180906569: mov rcx, r11
    rcx = v20653;

    // 0x18090656c: shr rcx, 0x3c
    rcx = t160;

    // 0x180906570: mov rdi, r11
    rdi = v20653;

    // 0x180906573: shr rdi, 0x20
    rdi = t161;

    // 0x180906577: shr rdi, cl
    rdi = t162;

    // 0x180906584: mov rsi, r9
    rsi = v20602;

    // 0x180906587: xor rsi, rax
    rsi = t163;

    // 0x18090658a: imul rsi, rax
    rsi = t164;

    // 0x18090658e: mov rcx, rsi
    rcx = v20693;

    // 0x180906591: shr rcx, 0x3c
    rcx = t165;

    // 0x180906595: mov rdx, rsi
    rdx = v20693;

    // 0x180906598: shr rdx, 0x20
    rdx = t166;

    // 0x18090659c: shr rdx, cl
    rdx = t167;

    // 0x1809065a9: mov rbx, r9
    rbx = v20602;

    // 0x1809065ac: xor rbx, rax
    rbx = t168;

    // 0x1809065af: imul rbx, rax
    rbx = t169;

    // 0x1809065b3: mov rcx, rbx
    rcx = v20733;

    // 0x1809065b6: shr rcx, 0x3c
    rcx = t170;

    // 0x1809065ba: mov rax, rbx
    rax = v20733;

    // 0x1809065bd: shr rax, 0x20
    rax = t171;

    // 0x1809065c1: shr rax, cl
    rax = t172;

    // 0x1809065dc: sub r14, r15
    r14 = v20775;

    // 0x1809065df: sub r14, qword ptr [rbp - 0x20]
    r14 = v20793;

    // 0x1809065e3: sub r14, qword ptr [rbp - 0x18]
    r14 = t173;

    // 0x1809065f1: add r10, r14
    r10 = t174;

    // 0x1809065f4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v20483;

    // 0x180906606: mov rcx, qword ptr [rbp - 0x38]
    rcx = v20285;

    // 0x18090660a: add rcx, r15
    rcx = v20851;

    // 0x18090660d: add rcx, r10
    rcx = v20853;

    // 0x18090661a: sub r14, rcx
    r14 = t175;

    // 0x18090661d: xor r13, r12
    r13 = t176;

    // 0x18090662a: imul r13, rcx
    r13 = t177;

    // 0x18090662e: xor rdi, r11
    rdi = t178;

    // 0x18090663b: imul rdi, rcx
    rdi = t179;

    // 0x18090663f: xor r13, rdi
    r13 = t180;

    // 0x18090664c: xor rcx, r13
    rcx = t181;

    // 0x18090664f: xor rdx, rsi
    rdx = t182;

    // 0x18090665c: imul rdx, rsi
    rdx = t183;

    // 0x180906660: xor rdx, rdi
    rdx = t184;

    // 0x18090666d: xor rsi, rdx
    rsi = t185;

    // 0x180906670: or rsi, rcx
    rsi = t186;

    // 0x180906673: xor rax, rbx
    rax = t187;

    // 0x180906680: imul rax, rcx
    rax = t188;

    // 0x180906684: xor rax, rdi
    rax = t189;

    // 0x180906691: xor rcx, rax
    rcx = t190;

    // 0x180906694: mov rax, qword ptr [rbp - 0x10]
    rax = v20298;

    // 0x180906698: add rax, r10
    rax = v20986;

    // 0x18090669b: imul r14, qword ptr [rbp - 0x1b8]
    r14 = v20871;

    // 0x1809066a3: add rax, r14
    rax = t191;

    // 0x1809066ac: or rcx, rsi
    rcx = t192;

    // 0x1809066af: sete bl
    rbx = t193;

    // 0x1809066bc: xor r9, rax
    r9 = t194;

    // 0x1809066bf: imul r9, rax
    r9 = t195;

    // 0x1809066c3: mov rcx, r9
    rcx = v21044;

    // 0x1809066c6: shr rcx, 0x3c
    rcx = t196;

    // 0x1809066ca: mov r12, r9
    r12 = v21044;

    // 0x1809066cd: mov r11, r9
    r11 = v21044;

    // 0x1809066d0: shr r12, 0x20
    r12 = t197;

    // 0x1809066d4: shr r12, cl
    r12 = t198;

    // 0x1809066e1: mov r9, qword ptr [rbp - 0x68]
    r9 = v2979;

    // 0x1809066e5: mov r8, r9
    r8 = v21077;

    // 0x1809066e8: xor r8, rdx
    r8 = v21075;

    // 0x1809066ef: mov rcx, r8
    rcx = v21088;

    // 0x1809066f6: mov r15, r8
    r15 = v21088;

    // 0x18090670a: xor r9, rsi
    r9 = v21117;

    // 0x180906711: mov rcx, r9
    rcx = v21126;

    // 0x180906718: mov r13, r9
    r13 = v21126;

    // 0x180906722: xor r12, r11
    r12 = t199;

    // 0x180906725: imul r12, rax
    r12 = t200;

    // 0x180906729: xor r12, rdi
    r12 = t201;

    // 0x180906733: mov rax, r12
    rax = v21166;

    // 0x180906736: sub rax, qword ptr [rbp - 0x48]
    rax = v21184;

    // 0x18090673a: sub rax, qword ptr [rbp - 0x20]
    rax = v21186;

    // 0x18090673e: sub rax, qword ptr [rbp - 0x18]
    rax = t202;

    // 0x180906742: sub rax, r10
    rax = v21202;

    // 0x180906745: sub rax, r14
    rax = t203;

    // 0x180906752: add rcx, rax
    rcx = t204;

    // 0x180906755: and ebx, dword ptr [rbp - 0x98]
    rbx = t205;

    // 0x180906762: imul rcx, rbx
    rcx = t206;

    // 0x180906766: add rcx, qword ptr [rbp - 0x10]
    rcx = t207;

    // 0x180906771: mov r11, r15
    r11 = v21110;

    // 0x1809067c9: mov rdi, rax
    rdi = v21412;

    // 0x1809067dc: mov rax, qword ptr [rbp - 0xc0]
    rax = v4122;

    // 0x1809067ea: mov rsi, rax
    rsi = v21460;

    // 0x18090680d: mov rsi, rax
    rsi = v21503;

    // 0x180906817: mov rcx, rsi
    rcx = v21523;

    // 0x18090681e: mov r10, rsi
    r10 = v21523;

    // 0x180906832: mov r9, rax
    r9 = v21503;

    // 0x18090683c: mov rcx, r9
    rcx = v21563;

    // 0x180906843: mov rdi, r9
    rdi = v21563;

    // 0x180906857: mov rbx, rax
    rbx = v21503;

    // 0x180906861: mov rcx, rbx
    rcx = v21603;

    // 0x180906868: mov r14, rbx
    r14 = v21603;

    // 0x180906883: mov rcx, rax
    rcx = v21641;

    // 0x18090688a: mov r12, rax
    r12 = v21641;

    // 0x180906966: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4081;

    // 0x180906997: mov rax, qword ptr [rbp - 0x68]
    rax = v21340;

    // 0x1809069af: mov rax, qword ptr [rbp - 0x340]
    rax = v5237;

    // 0x1809069ee: mov rsi, r8
    rsi = v22087;

    // 0x1809069f8: mov rcx, rsi
    rcx = v22105;

    // 0x1809069ff: mov rbx, rsi
    rbx = v22105;

    // 0x180906a13: mov r11, r8
    r11 = v22087;

    // 0x180906a1d: mov rcx, r11
    rcx = v22145;

    // 0x180906a24: mov r14, r11
    r14 = v22145;

    // 0x180906a38: mov r12, r8
    r12 = v22087;

    // 0x180906a42: mov rcx, r12
    rcx = v22185;

    // 0x180906a49: mov r15, r12
    r15 = v22185;

    // 0x180906a64: mov rcx, r8
    rcx = v22223;

    // 0x180906a6b: mov rax, r8
    rax = v22223;

    // 0x180906a7d: mov r13, qword ptr [rbp - 0x158]
    r13 = v5545;

    // 0x180906b0b: xor r12b, al
    r12 = 0x0;

    // 0x180906b19: mov rcx, qword ptr [rbp - 0x48]
    rcx = v21910;

    // 0x180906b2b: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5299;

    // 0x180906b34: mov rsi, qword ptr [rbp - 0x20]
    rsi = v21412;

    // 0x180906b4b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v21340;

    // 0x180906bdf: mov r14, r11
    r14 = v22744;

    // 0x180906be5: imul r14, rax
    r14 = 0x8ef7a4b71c7ba608;

    // 0x180906be9: mov rcx, r14
    rcx = v22762;

    // 0x180906bf0: mov rdx, r14
    rdx = v22762;

    // 0x180906c04: mov r9, r11
    r9 = v22744;

    // 0x180906c0a: imul r9, rax
    r9 = 0x88537d489e127e8c;

    // 0x180906c0e: mov rcx, r9
    rcx = v22802;

    // 0x180906c15: mov rax, r9
    rax = v22802;

    // 0x180906c29: mov r8, r11
    r8 = v22744;

    // 0x180906c2f: imul r8, rcx
    r8 = 0xc7e64025dc7bffe0;

    // 0x180906c33: mov rcx, r8
    rcx = v22842;

    // 0x180906c3a: mov rdi, r8
    rdi = v22842;

    // 0x180906c52: xor r15b, sil
    r15 = 0x1;

    // 0x180906c5e: movabs r13, 0x9aa969d6639ad9d3
    r13 = 0x9aa969d6639ad9d3;

    // 0x180906c6b: imul r11, r13
    r11 = 0x7966bf5bda39095e;

    // 0x180906c6f: mov rcx, r11
    rcx = v22930;

    // 0x180906c76: mov r10, r11
    r10 = v22930;

    // 0x180906caf: xor rcx, rdx
    rcx = 0x400d63ea89e3d27a;

    // 0x180906cc3: xor rdi, rax
    rdi = 0xad94edf2279a231;

    // 0x180906cd3: or rdx, rcx
    rdx = 0x5ccf63eb9fe7d3fe;

    // 0x180906cdd: xor r10, rax
    r10 = 0x75f78e6384de36b5;

    // 0x180906cf0: not bl
    rbx = 0xff;

    // 0x180906d00: and sil, 1
    rsi = 0x0;

    // 0x180906d06: mul byte ptr [rbp - 0xc8]
    rax = 0x0;

    // 0x1803fe4ea: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1803fe4ef;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t236;
    *(uint8_t*)0x7fff001feec6 = t237;
    *(uint8_t*)0x7fff001feec5 = t238;
    *(uint8_t*)0x7fff001feec4 = t239;
    *(uint8_t*)0x7fff001feec3 = t240;
    *(uint8_t*)0x7fff001feec2 = t241;
    *(uint8_t*)0x7fff001feec1 = t242;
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
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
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
    *(uint8_t*)0x7fff001feeff = t250;
    *(uint8_t*)0x7fff001feefe = t251;
    *(uint8_t*)0x7fff001feefd = t252;
    *(uint8_t*)0x7fff001feefc = t253;
    *(uint8_t*)0x7fff001feefb = t254;
    *(uint8_t*)0x7fff001feefa = t255;
    *(uint8_t*)0x7fff001feef9 = t256;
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
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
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
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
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
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef7f = t278;
    *(uint8_t*)0x7fff001fef7e = t279;
    *(uint8_t*)0x7fff001fef7d = t280;
    *(uint8_t*)0x7fff001fef7c = t281;
    *(uint8_t*)0x7fff001fef7b = t282;
    *(uint8_t*)0x7fff001fef7a = t283;
    *(uint8_t*)0x7fff001fef79 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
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

    // 0x1803fe4f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e52c1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x42;
    *(uint8_t*)0x7fff001fee45 = 0x85;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e52d2: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa9;
    *(uint8_t*)0x7fff001fefde = 0x3d;
    *(uint8_t*)0x7fff001fefdd = 0x14;
    *(uint8_t*)0x7fff001fefdc = 0x1b;
    *(uint8_t*)0x7fff001fefdb = 0x9e;
    *(uint8_t*)0x7fff001fefda = 0x48;
    *(uint8_t*)0x7fff001fefd9 = 0xbf;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180903200: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180903234: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = t292;
    *(uint8_t*)0x7fff001feb9e = t293;
    *(uint8_t*)0x7fff001feb9d = t294;
    *(uint8_t*)0x7fff001feb9c = t295;
    *(uint8_t*)0x7fff001feb9b = t296;
    *(uint8_t*)0x7fff001feb9a = t297;
    *(uint8_t*)0x7fff001feb99 = t298;
    *(uint64_t*)0x7fff001feb98 = v2792;

    // 0x18090325a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x445c4bf59ee6ca23;

    // 0x180903271: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x445c4bf59ee6ca24;

    // 0x180903278: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v2861;

    // 0x1809032d6: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v2794;

    // 0x180903341: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2979;

    // 0x180903391: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v3186;

    // 0x1809033ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b6669e8bb791ab7;

    // 0x1809033b0: setne byte ptr [rbp - 0x79]
    *(uint8_t*)0x7fff001fedb7 = 0x1;

    // 0x1809033c5: setne byte ptr [rbp - 0x78]
    *(uint8_t*)0x7fff001fedb8 = 0x1;

    // 0x1809033d6: setne byte ptr [rbp - 0x77]
    *(uint8_t*)0x7fff001fedb9 = 0x1;

    // 0x1809033e4: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3287;

    // 0x1809033f5: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0xa9;
    *(uint8_t*)0x7fff001fedde = 0x3d;
    *(uint8_t*)0x7fff001feddd = 0x14;
    *(uint8_t*)0x7fff001feddc = 0x1b;
    *(uint8_t*)0x7fff001feddb = 0x9e;
    *(uint8_t*)0x7fff001fedda = 0x48;
    *(uint8_t*)0x7fff001fedd9 = 0xbf;
    *(uint64_t*)0x7fff001fedd8 = v2819;

    // 0x180903411: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t299;
    *(uint8_t*)0x7fff001feace = t300;
    *(uint8_t*)0x7fff001feacd = t301;
    *(uint8_t*)0x7fff001feacc = t302;
    *(uint8_t*)0x7fff001feacb = t303;
    *(uint8_t*)0x7fff001feaca = t304;
    *(uint8_t*)0x7fff001feac9 = t305;
    *(uint64_t*)0x7fff001feac8 = v3335;

    // 0x18090342b: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x7f;
    *(uint8_t*)0x7fff001feab2 = 0xff;
    *(uint8_t*)0x7fff001feab1 = 0xb6;
    *(uint64_t*)0x7fff001feab0 = v3359;

    // 0x180903436: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x7c;
    *(uint8_t*)0x7fff001feb56 = 0x42;
    *(uint8_t*)0x7fff001feb55 = 0x85;
    *(uint8_t*)0x7fff001feb54 = 0x58;
    *(uint8_t*)0x7fff001feb53 = 0xef;
    *(uint8_t*)0x7fff001feb52 = 0xf1;
    *(uint8_t*)0x7fff001feb51 = 0x3a;
    *(uint64_t*)0x7fff001feb50 = v3378;

    // 0x180903442: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t306;
    *(uint8_t*)0x7fff001fec86 = t307;
    *(uint8_t*)0x7fff001fec85 = t308;
    *(uint8_t*)0x7fff001fec84 = t309;
    *(uint8_t*)0x7fff001fec83 = t310;
    *(uint8_t*)0x7fff001fec82 = t311;
    *(uint8_t*)0x7fff001fec81 = t312;
    *(uint64_t*)0x7fff001fec80 = v3391;

    // 0x18090344e: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v3404;

    // 0x18090345a: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v3417;

    // 0x180903466: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t313;
    *(uint8_t*)0x7fff001fead6 = t314;
    *(uint8_t*)0x7fff001fead5 = t315;
    *(uint8_t*)0x7fff001fead4 = t316;
    *(uint8_t*)0x7fff001fead3 = t317;
    *(uint8_t*)0x7fff001fead2 = t318;
    *(uint8_t*)0x7fff001fead1 = t319;
    *(uint64_t*)0x7fff001fead0 = v3430;

    // 0x180903475: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = t320;
    *(uint8_t*)0x7fff001feb96 = t321;
    *(uint8_t*)0x7fff001feb95 = t322;
    *(uint8_t*)0x7fff001feb94 = t323;
    *(uint8_t*)0x7fff001feb93 = t324;
    *(uint8_t*)0x7fff001feb92 = t325;
    *(uint8_t*)0x7fff001feb91 = t326;
    *(uint64_t*)0x7fff001feb90 = v3443;

    // 0x180903484: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t327;
    *(uint8_t*)0x7fff001feac6 = t328;
    *(uint8_t*)0x7fff001feac5 = t329;
    *(uint8_t*)0x7fff001feac4 = t330;
    *(uint8_t*)0x7fff001feac3 = t331;
    *(uint8_t*)0x7fff001feac2 = t332;
    *(uint8_t*)0x7fff001feac1 = t333;
    *(uint64_t*)0x7fff001feac0 = v3456;

    // 0x180903493: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t334;
    *(uint8_t*)0x7fff001feb5e = t335;
    *(uint8_t*)0x7fff001feb5d = t336;
    *(uint8_t*)0x7fff001feb5c = t337;
    *(uint8_t*)0x7fff001feb5b = t338;
    *(uint8_t*)0x7fff001feb5a = t339;
    *(uint8_t*)0x7fff001feb59 = t340;
    *(uint64_t*)0x7fff001feb58 = v3469;

    // 0x1809034a2: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xf0;
    *(uint64_t*)0x7fff001fec20 = v3482;

    // 0x1809034b1: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = t341;
    *(uint8_t*)0x7fff001feba6 = t342;
    *(uint8_t*)0x7fff001feba5 = t343;
    *(uint8_t*)0x7fff001feba4 = t344;
    *(uint8_t*)0x7fff001feba3 = t345;
    *(uint8_t*)0x7fff001feba2 = t346;
    *(uint8_t*)0x7fff001feba1 = t347;
    *(uint64_t*)0x7fff001feba0 = v3495;

    // 0x1809034c0: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t348;
    *(uint8_t*)0x7fff001febae = t349;
    *(uint8_t*)0x7fff001febad = t350;
    *(uint8_t*)0x7fff001febac = t351;
    *(uint8_t*)0x7fff001febab = t352;
    *(uint8_t*)0x7fff001febaa = t353;
    *(uint8_t*)0x7fff001feba9 = t354;
    *(uint64_t*)0x7fff001feba8 = v3508;

    // 0x1809034cf: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3521;

    // 0x1809034de: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3534;

    // 0x1809034ed: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = t355;
    *(uint8_t*)0x7fff001feabe = t356;
    *(uint8_t*)0x7fff001feabd = t357;
    *(uint8_t*)0x7fff001feabc = t358;
    *(uint8_t*)0x7fff001feabb = t359;
    *(uint8_t*)0x7fff001feaba = t360;
    *(uint8_t*)0x7fff001feab9 = t361;
    *(uint64_t*)0x7fff001feab8 = v3547;

    // 0x1809034fc: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3560;

    // 0x18090352e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v3590;

    // 0x180903569: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v3653;

    // 0x180903591: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v3697;

    // 0x1809035a1: mov dword ptr [rbp - 0x1c8], ecx
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1809035c2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3755;

    // 0x1809035c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3772;

    // 0x1809035e1: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809035ec: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090362f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903638: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903643: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090364d: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903670: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4081;

    // 0x180903697: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0xd3;

    // 0x1809036ab: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1809036c4: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036ca: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4122;

    // 0x1809036d6: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036e7: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036ed: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180903706: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3573;

    // 0x180903836: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4737;

    // 0x180903856: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3672;

    // 0x180903870: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18090389d: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4908;

    // 0x1809038bc: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4959;

    // 0x1809038ca: mov qword ptr [rbp - 0x2c8], r12
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xee;
    *(uint64_t*)0x7fff001feb68 = v2673;

    // 0x1809038e6: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809038ed: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903935: cmp r13b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090393f: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090394d: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903959: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903992: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5299;

    // 0x1809039af: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5339;

    // 0x1809039d2: mov qword ptr [rbp - 0x340], r13
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v5237;

    // 0x1809039df: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809039e5: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809039e9: mov dword ptr [rbp - 0x2b8], r10d
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x1809039ff: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903a04: mov dword ptr [rbp - 0x2bc], esi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x180903a19: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5504;

    // 0x180903b6a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5545;

    // 0x180903b78: mov byte ptr [rbp - 0x76], bl
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x180903ba5: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180903cdd: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180903d9f: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v6771;

    // 0x180903dcc: mov qword ptr [rbp - 0x1c0], rsi
    *(uint64_t*)0x7fff001fec70 = v6823;

    // 0x180903de5: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903df0: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v6886;

    // 0x180903e0d: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903e13: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903e19: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x180903f3f: mov qword ptr [rbp - 0x330], r11
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v7009;

    // 0x180903f5e: mov byte ptr [rbp - 0xa0], cl
    *(uint8_t*)0x7fff001fed90 = 0x0;

    // 0x180903f77: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v7416;

    // 0x180903f90: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v7448;

    // 0x180903fa3: mov dword ptr [rbp - 0x1f0], esi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x180903fb0: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7496;

    // 0x180903fdc: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7556;

    // 0x180904004: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090400b: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090401d: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7652;

    // 0x180904045: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v7705;

    // 0x180904056: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904060: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090406e: cmp r10b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904079: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904090: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7855;

    // 0x1809040a4: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7890;

    // 0x1809040ef: mov qword ptr [rbp - 0x268], rsi
    *(uint64_t*)0x7fff001febc8 = v7996;

    // 0x18090410f: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090411a: mov qword ptr [rbp - 0x328], r8
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v8061;

    // 0x180904137: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090413d: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904143: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x1809042c1: mov byte ptr [rbp - 0x108], cl
    *(uint8_t*)0x7fff001fed28 = 0x0;

    // 0x1809042eb: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v8624;

    // 0x180904309: cmp byte ptr [rbp - 0x1d0], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904317: cmp r11b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904336: mov qword ptr [rbp - 0x270], r13
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8711;

    // 0x180904344: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v8739;

    // 0x180904359: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904363: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090437c: cmp dil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904388: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090439e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8907;

    // 0x1809043b6: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8942;

    // 0x1809043fd: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8579;

    // 0x180904428: cmp si, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x18090443f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9154;

    // 0x1809045b8: mov qword ptr [rbp - 0x250], rax
    *(uint64_t*)0x7fff001febe0 = v9655;

    // 0x18090467e: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v9942;

    // 0x180904688: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v9955;

    // 0x1809046f8: mov dword ptr [rbp - 0x134], edi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x180904701: mov dword ptr [rbp - 0x1a8], r10d
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x180904713: mov dword ptr [rbp - 0x260], edi
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x180904742: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10227;

    // 0x180904749: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904758: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904779: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1809047cd: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809047d2: mov qword ptr [rbp - 0x320], rdi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v10356;

    // 0x1809047e3: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809047f2: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809047f7: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x18090493a: mov dword ptr [rbp - 0x1e8], r8d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x18090495d: mov qword ptr [rbp - 0x248], rax
    *(uint64_t*)0x7fff001febe8 = v10938;

    // 0x18090496f: mov byte ptr [rbp - 0x74], cl
    *(uint8_t*)0x7fff001fedbc = 0x0;

    // 0x180904986: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v11006;

    // 0x1809049ad: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1809049eb: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809049f2: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904a04: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11173;

    // 0x180904a2e: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904a38: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904a44: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904a50: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904a79: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11382;

    // 0x180904a8f: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v11411;

    // 0x180904abe: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904ac9: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904ad9: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180904ae0: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x180904b9f: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v11765;

    // 0x180904c27: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11783;

    // 0x180904c76: cmp byte ptr [rbp - 3], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904c8d: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904c9b: cmp byte ptr [rbp - 0xd8], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904cb8: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180904cf9: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v12211;

    // 0x180904d52: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180904d6d: cmp cx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x180904d7c: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18090500d: mov dword ptr [rbp - 0x48], r9d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18090503c: cmp word ptr [rbp - 0x1c8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905049: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180905058: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905062: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1809050ae: mov dword ptr [rbp - 0x188], edx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1809050bc: mov dword ptr [rbp - 0x198], ecx
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1809050cf: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v13597;

    // 0x1809050ec: mov dword ptr [rbp - 0x270], edx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1809050ff: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13659;

    // 0x18090510b: mov byte ptr [rbp - 0x134], dl
    *(uint8_t*)0x7fff001fecfc = 0x0;

    // 0x180905130: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090513a: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905166: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905170: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090518a: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905197: test r15b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809051b4: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v13935;

    // 0x1809051c3: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v13963;

    // 0x1809051d7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13997;

    // 0x18090520f: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090521a: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v14104;

    // 0x18090522e: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905233: cmp cx, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180905239: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x180905366: mov qword ptr [rbp - 0x1c0], r13
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14389;

    // 0x18090537c: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v14578;

    // 0x180905398: mov dword ptr [rbp - 0x1d8], ecx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1809053b7: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1809053cc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14688;

    // 0x1809053e1: mov dword ptr [rbp - 0x220], ecx
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x180905425: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090542b: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905463: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090546b: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905475: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905481: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905499: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15038;

    // 0x1809054a9: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v15073;

    // 0x1809054e7: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809054f3: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v15177;

    // 0x180905507: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090550d: cmp ax, si
    *(bytes<0>*)<sym> = 0x101;

    // 0x180905510: mov dword ptr [rbp - 0x12c], esi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x180905519: mov dword ptr [rbp - 0x130], eax
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1809056c4: cmp dx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x1809056d8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15814;

    // 0x180905718: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15469;

    // 0x180905947: cmp word ptr [rbp - 0x260], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905960: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090596f: cmp word ptr [rbp - 0x198], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090598e: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809059d3: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001feb40 = 0x0;

    // 0x1809059f5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16915;

    // 0x180905a3c: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x40640babc9e2ccd1;

    // 0x180905a53: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x40640babc9e2ccd2;

    // 0x180905a5a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17020;

    // 0x180905a6b: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v17035;

    // 0x180905a99: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905acd: mov ecx, esi
    *(bytes<0>*)<sym> = t362;

    // 0x180905acf: and ecx, 0x7ffffffc
    *(bytes<0>*)<sym> = t363;

    // 0x180905ad5: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t364;
    *(uint8_t*)0x7fff001fedfa = t365;
    *(uint8_t*)0x7fff001fedf9 = t366;
    *(uint32_t*)0x7fff001fedf8 = v17161;

    // 0x180905ad8: lea r15d, [r12 + rsi]
    *(bytes<0>*)<sym> = t362;

    // 0x180905adf: and r15d, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x180905ae5: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v17074;

    // 0x180905af8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t368;
    *(uint8_t*)0x7fff001fedd6 = t369;
    *(uint8_t*)0x7fff001fedd5 = t370;
    *(uint8_t*)0x7fff001fedd4 = t371;
    *(uint8_t*)0x7fff001fedd3 = t372;
    *(uint8_t*)0x7fff001fedd2 = t373;
    *(uint8_t*)0x7fff001fedd1 = t374;
    *(uint64_t*)0x7fff001fedd0 = v17179;

    // 0x180905b00: mov ecx, r13d
    *(bytes<0>*)<sym> = t375;

    // 0x180905b03: and ecx, ebx
    *(bytes<0>*)<sym> = t376;

    // 0x180905b05: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = t377;
    *(uint8_t*)0x7fff001fee12 = t378;
    *(uint8_t*)0x7fff001fee11 = t379;
    *(uint32_t*)0x7fff001fee10 = v17243;

    // 0x180905b0a: cmp edi, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x180905b10: lea edi, [rdx + r13]
    *(bytes<0>*)<sym> = t381;

    // 0x180905b21: and r14d, ebx
    *(bytes<0>*)<sym> = t382;

    // 0x180905b2f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t383;
    *(uint8_t*)0x7fff001fedee = t384;
    *(uint8_t*)0x7fff001feded = t385;
    *(uint8_t*)0x7fff001fedec = t386;
    *(uint8_t*)0x7fff001fedeb = t387;
    *(uint8_t*)0x7fff001fedea = t388;
    *(uint8_t*)0x7fff001fede9 = t389;
    *(uint64_t*)0x7fff001fede8 = v17319;

    // 0x180905b36: cmp esi, r14d
    *(bytes<0>*)<sym> = t390;

    // 0x180905b3d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t382;

    // 0x180905b50: movzx edx, dl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x180905b9b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17480;

    // 0x180905bf2: mov qword ptr [rbp - 0x260], r12
    *(uint8_t*)0x7fff001febd7 = 0xa6;
    *(uint8_t*)0x7fff001febd6 = 0x24;
    *(uint8_t*)0x7fff001febd5 = 0x2a;
    *(uint8_t*)0x7fff001febd4 = 0x68;
    *(uint8_t*)0x7fff001febd3 = 0xde;
    *(uint8_t*)0x7fff001febd2 = 0xbc;
    *(uint8_t*)0x7fff001febd1 = 0x66;
    *(uint64_t*)0x7fff001febd0 = v17558;

    // 0x180905c10: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x5e;
    *(uint8_t*)0x7fff001febce = 0xd2;
    *(uint8_t*)0x7fff001febcd = 0xbe;
    *(uint8_t*)0x7fff001febcc = 0xd3;
    *(uint8_t*)0x7fff001febcb = 0x26;
    *(uint8_t*)0x7fff001febca = 0x9e;
    *(uint8_t*)0x7fff001febc9 = 0xbb;
    *(uint64_t*)0x7fff001febc8 = v17588;

    // 0x180905c17: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001feb40 = v17588;

    // 0x180905c63: mov qword ptr [r10 + rdx], rsi
    *(uint8_t*)0x7fff001feb47 = 0x5f;
    *(uint8_t*)0x7fff001feb46 = 0x6e;
    *(uint8_t*)0x7fff001feb45 = 0x40;
    *(uint8_t*)0x7fff001feb44 = 0xfa;
    *(uint8_t*)0x7fff001feb43 = 0xa6;
    *(uint8_t*)0x7fff001feb42 = 0x9f;
    *(uint8_t*)0x7fff001feb41 = 0xdb;
    *(uint64_t*)0x7fff001feb40 = v17664;

    // 0x180905cb3: lea r10d, [rdx + rcx]
    *(bytes<0>*)<sym> = t393;

    // 0x180905cb7: and r10d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x180905cc0: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x5f;
    *(uint8_t*)0x7fff001fedf6 = 0x6e;
    *(uint8_t*)0x7fff001fedf5 = 0x40;
    *(uint8_t*)0x7fff001fedf4 = 0xfa;
    *(uint64_t*)0x7fff001fedf0 = v17769;

    // 0x180905cca: cmp dword ptr [rbp - 0x38], r10d
    *(bytes<0>*)<sym> = t395;

    // 0x180905cd1: add esi, edx
    *(bytes<0>*)<sym> = t396;

    // 0x180905cd3: add r13d, esi
    *(bytes<0>*)<sym> = t397;

    // 0x180905cd6: and ebx, r13d
    *(bytes<0>*)<sym> = t398;

    // 0x180905ce8: cmp dword ptr [rbp - 0x20], ebx
    *(bytes<0>*)<sym> = t399;

    // 0x180905cee: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t400;

    // 0x180905d0b: movzx ecx, dl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x180905d15: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t403;
    *(uint8_t*)0x7fff001feca6 = t404;
    *(uint8_t*)0x7fff001feca5 = t405;
    *(uint8_t*)0x7fff001feca4 = t406;
    *(uint8_t*)0x7fff001feca3 = t407;
    *(uint8_t*)0x7fff001feca2 = t408;
    *(uint8_t*)0x7fff001feca1 = t409;
    *(uint64_t*)0x7fff001feca0 = v17939;

    // 0x180905d2a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t410;
    *(uint8_t*)0x7fff001fecae = t411;
    *(uint8_t*)0x7fff001fecad = t412;
    *(uint8_t*)0x7fff001fecac = t413;
    *(uint8_t*)0x7fff001fecab = t414;
    *(uint8_t*)0x7fff001fecaa = t415;
    *(uint8_t*)0x7fff001feca9 = t416;
    *(uint64_t*)0x7fff001feca8 = v17967;

    // 0x180905d31: imul ecx, dword ptr [rbp - 0x2a0], 0x60e33425
    *(bytes<0>*)<sym> = t417;

    // 0x180905d69: and esi, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x180905d6b: and edx, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x180905d7c: shr eax, 0xa
    *(bytes<0>*)<sym> = t419;

    // 0x180905d88: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v18002;

    // 0x180905d93: cmp di, si
    *(bytes<0>*)<sym> = t420;

    // 0x180905d9d: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905da4: add r11d, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x180905db3: shl r11d, 0xa
    *(bytes<0>*)<sym> = t422;

    // 0x180905db7: or r11d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x180905dba: mov dword ptr [rbp - 0x24], r11d
    *(uint8_t*)0x7fff001fee0f = t424;
    *(uint8_t*)0x7fff001fee0e = t425;
    *(uint8_t*)0x7fff001fee0d = t426;
    *(uint8_t*)0x7fff001fee0c = t427;
    *(uint32_t*)0x7fff001fee0c = v18174;

    // 0x180905dbe: and esi, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x180905dc0: and edi, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x180905dcb: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x180905dd1: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001febe7 = t429;
    *(uint8_t*)0x7fff001febe6 = t430;
    *(uint8_t*)0x7fff001febe5 = t431;
    *(uint8_t*)0x7fff001febe4 = t432;
    *(uint8_t*)0x7fff001febe3 = t433;
    *(uint8_t*)0x7fff001febe2 = t434;
    *(uint8_t*)0x7fff001febe1 = t435;
    *(uint64_t*)0x7fff001febe0 = v18006;

    // 0x180905dd8: shr edx, 0x14
    *(bytes<0>*)<sym> = t436;

    // 0x180905ddb: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = t437;
    *(uint8_t*)0x7fff001fee12 = t438;
    *(uint8_t*)0x7fff001fee11 = t439;
    *(uint32_t*)0x7fff001fee10 = v18241;

    // 0x180905dea: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180905df0: cmp cx, si
    *(bytes<0>*)<sym> = t440;

    // 0x180905df7: add eax, r9d
    *(bytes<0>*)<sym> = t421;

    // 0x180905dfc: test eax, 0x3ff
    *(bytes<0>*)<sym> = t441;

    // 0x180905e04: mov ecx, edx
    *(bytes<0>*)<sym> = t442;

    // 0x180905e06: and ecx, r9d
    *(bytes<0>*)<sym> = t443;

    // 0x180905e09: or ecx, r15d
    *(bytes<0>*)<sym> = t444;

    // 0x180905e0f: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905e1e: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905e31: add r13d, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x180905e37: and esi, ebx
    *(bytes<0>*)<sym> = t446;

    // 0x180905e3f: and ebx, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x180905e42: shl r13d, 0x14
    *(bytes<0>*)<sym> = t448;

    // 0x180905e4f: and r14d, edi
    *(bytes<0>*)<sym> = t449;

    // 0x180905e52: or r14d, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x180905e55: mov dword ptr [rbp - 0x24], r14d
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint32_t*)0x7fff001fee0c = v18471;

    // 0x180905e66: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t455;

    // 0x180905e72: cmp word ptr [rbp - 0x38], si
    *(bytes<0>*)<sym> = t456;

    // 0x180905e80: add ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t457;

    // 0x180905e83: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t458;

    // 0x180905e92: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905ea5: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180905ec0: movzx eax, r13b
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x180905ec4: shl eax, 0x1e
    *(bytes<0>*)<sym> = t461;

    // 0x180905eca: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t462;

    // 0x180905ed0: or ecx, eax
    *(bytes<0>*)<sym> = t463;

    // 0x180905ed2: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = t464;
    *(uint8_t*)0x7fff001fee0e = t465;
    *(uint8_t*)0x7fff001fee0d = t466;
    *(uint8_t*)0x7fff001fee0c = t467;
    *(uint32_t*)0x7fff001fee0c = v18687;

    // 0x180905fe0: mov esi, edx
    *(bytes<0>*)<sym> = t468;

    // 0x180905fe2: mov dword ptr [rbp - 0x170], edx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = t468;

    // 0x180906021: cmp rdx, rax
    *(bytes<0>*)<sym> = t469;

    // 0x18090602c: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t470;
    *(uint32_t*)0x7fff001fed84 = t471;

    // 0x180906034: and edi, eax
    *(bytes<0>*)<sym> = t472;

    // 0x180906063: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t473;
    *(uint8_t*)0x7fff001fec06 = t474;
    *(uint8_t*)0x7fff001fec05 = t475;
    *(uint8_t*)0x7fff001fec04 = t476;
    *(uint8_t*)0x7fff001fec03 = t477;
    *(uint8_t*)0x7fff001fec02 = t478;
    *(uint8_t*)0x7fff001fec01 = t479;
    *(uint64_t*)0x7fff001fec00 = v19106;

    // 0x1809060c0: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v19200;

    // 0x180906122: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = t480;
    *(uint8_t*)0x7fff001feb26 = t481;
    *(uint8_t*)0x7fff001feb25 = t482;
    *(uint8_t*)0x7fff001feb24 = t483;
    *(uint8_t*)0x7fff001feb23 = t484;
    *(uint8_t*)0x7fff001feb22 = t485;
    *(uint8_t*)0x7fff001feb21 = t486;
    *(uint64_t*)0x7fff001feb20 = v19315;

    // 0x180906137: mov qword ptr [rbp - 0x308], r11
    *(uint8_t*)0x7fff001feb2f = t487;
    *(uint8_t*)0x7fff001feb2e = t488;
    *(uint8_t*)0x7fff001feb2d = t489;
    *(uint8_t*)0x7fff001feb2c = t490;
    *(uint8_t*)0x7fff001feb2b = t491;
    *(uint8_t*)0x7fff001feb2a = t492;
    *(uint8_t*)0x7fff001feb29 = t493;
    *(uint64_t*)0x7fff001feb28 = v19344;

    // 0x180906142: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t494;
    *(uint8_t*)0x7fff001fecd6 = t495;
    *(uint8_t*)0x7fff001fecd5 = t496;
    *(uint8_t*)0x7fff001fecd4 = t497;
    *(uint8_t*)0x7fff001fecd3 = t498;
    *(uint8_t*)0x7fff001fecd2 = t499;
    *(uint8_t*)0x7fff001fecd1 = t500;
    *(uint64_t*)0x7fff001fecd0 = v19359;

    // 0x180906163: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xffffffffffffe001;

    // 0x180906174: cmp rax, r14
    *(bytes<0>*)<sym> = v19387;

    // 0x18090627e: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19462;

    // 0x18090628f: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = t501;
    *(uint8_t*)0x7fff001febae = t502;
    *(uint8_t*)0x7fff001febad = t503;
    *(uint8_t*)0x7fff001febac = t504;
    *(uint8_t*)0x7fff001febab = t505;
    *(uint8_t*)0x7fff001febaa = t506;
    *(uint8_t*)0x7fff001feba9 = t507;
    *(uint64_t*)0x7fff001feba8 = v19749;

    // 0x18090629f: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0xdd;
    *(uint8_t*)0x7fff001fec16 = 0xef;
    *(uint8_t*)0x7fff001fec15 = 0xbf;
    *(uint8_t*)0x7fff001fec14 = 0x7c;
    *(uint8_t*)0x7fff001fec13 = 0xcf;
    *(uint8_t*)0x7fff001fec12 = 0xfb;
    *(uint8_t*)0x7fff001fec11 = 0xaf;
    *(uint64_t*)0x7fff001fec10 = v19779;

    // 0x1809062e5: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x30;
    *(uint8_t*)0x7fff001feb36 = 0x7f;
    *(uint8_t*)0x7fff001feb35 = 0x60;
    *(uint8_t*)0x7fff001feb34 = 0x57;
    *(uint8_t*)0x7fff001feb33 = 0x64;
    *(uint8_t*)0x7fff001feb32 = 0xf9;
    *(uint8_t*)0x7fff001feb31 = 0x73;
    *(uint64_t*)0x7fff001feb30 = v19859;

    // 0x1809062f9: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19881;

    // 0x18090636f: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t508;
    *(uint8_t*)0x7fff001fec9e = t509;
    *(uint8_t*)0x7fff001fec9d = t510;
    *(uint8_t*)0x7fff001fec9c = t511;
    *(uint8_t*)0x7fff001fec9b = t512;
    *(uint8_t*)0x7fff001fec9a = t513;
    *(uint8_t*)0x7fff001fec99 = t514;
    *(uint64_t*)0x7fff001fec98 = v20036;

    // 0x18090638c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20077;

    // 0x1809063a6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v20090;

    // 0x180906413: and ebx, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x180906416: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = t516;
    *(uint8_t*)0x7fff001fec56 = t517;
    *(uint8_t*)0x7fff001fec55 = t518;
    *(uint8_t*)0x7fff001fec54 = t519;
    *(uint8_t*)0x7fff001fec53 = t520;
    *(uint8_t*)0x7fff001fec52 = t521;
    *(uint8_t*)0x7fff001fec51 = t522;
    *(uint64_t*)0x7fff001fec50 = v20242;

    // 0x180906421: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t523;
    *(uint8_t*)0x7fff001fee1e = t524;
    *(uint8_t*)0x7fff001fee1d = t525;
    *(uint8_t*)0x7fff001fee1c = t526;
    *(uint8_t*)0x7fff001fee1b = t527;
    *(uint8_t*)0x7fff001fee1a = t528;
    *(uint8_t*)0x7fff001fee19 = t529;
    *(uint64_t*)0x7fff001fee18 = v20260;

    // 0x180906433: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v20285;

    // 0x18090643a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t537;
    *(uint8_t*)0x7fff001fee26 = t538;
    *(uint8_t*)0x7fff001fee25 = t539;
    *(uint8_t*)0x7fff001fee24 = t540;
    *(uint8_t*)0x7fff001fee23 = t541;
    *(uint8_t*)0x7fff001fee22 = t542;
    *(uint8_t*)0x7fff001fee21 = t543;
    *(uint64_t*)0x7fff001fee20 = v20298;

    // 0x18090644b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xcc4bfc9a461a2447;

    // 0x180906451: mov byte ptr [rbp - 0x75], bl
    *(uint8_t*)0x7fff001fedbb = 0x0;

    // 0x18090648f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa7182e7d96a50ad0;

    // 0x180906497: mov dword ptr [rbp - 0x2a4], ecx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x1809064c2: mov ecx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x1809064cd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v20483;

    // 0x1809064e7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb42798ab46e4e799;

    // 0x1809064ed: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180906522: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20587;

    // 0x1809065d8: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v20104;

    // 0x1809065fe: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20829;

    // 0x1809066a6: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t545;
    *(uint8_t*)0x7fff001fee26 = t546;
    *(uint8_t*)0x7fff001fee25 = t547;
    *(uint8_t*)0x7fff001fee24 = t548;
    *(uint8_t*)0x7fff001fee23 = t549;
    *(uint8_t*)0x7fff001fee22 = t550;
    *(uint8_t*)0x7fff001fee21 = t551;
    *(uint64_t*)0x7fff001fee20 = v21000;

    // 0x18090672c: mov qword ptr [rbp - 0x238], r12
    *(uint8_t*)0x7fff001febff = t552;
    *(uint8_t*)0x7fff001febfe = t553;
    *(uint8_t*)0x7fff001febfd = t554;
    *(uint8_t*)0x7fff001febfc = t555;
    *(uint8_t*)0x7fff001febfb = t556;
    *(uint8_t*)0x7fff001febfa = t557;
    *(uint8_t*)0x7fff001febf9 = t558;
    *(uint64_t*)0x7fff001febf8 = v21166;

    // 0x180906755: and ebx, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t559;

    // 0x18090675b: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t560;
    *(uint8_t*)0x7fff001fec86 = t561;
    *(uint8_t*)0x7fff001fec85 = t562;
    *(uint8_t*)0x7fff001fec84 = t563;
    *(uint8_t*)0x7fff001fec83 = t564;
    *(uint8_t*)0x7fff001fec82 = t565;
    *(uint8_t*)0x7fff001fec81 = t566;
    *(uint64_t*)0x7fff001fec80 = v21237;

    // 0x18090676a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t567;
    *(uint8_t*)0x7fff001fecf6 = t568;
    *(uint8_t*)0x7fff001fecf5 = t569;
    *(uint8_t*)0x7fff001fecf4 = t570;
    *(uint8_t*)0x7fff001fecf3 = t571;
    *(uint8_t*)0x7fff001fecf2 = t572;
    *(uint8_t*)0x7fff001fecf1 = t573;
    *(uint64_t*)0x7fff001fecf0 = v21259;

    // 0x18090677b: mov qword ptr [rbp - 0x2f8], r11
    *(uint8_t*)0x7fff001feb3f = 0xec;
    *(uint8_t*)0x7fff001feb3e = 0x2b;
    *(uint8_t*)0x7fff001feb3d = 0x74;
    *(uint8_t*)0x7fff001feb3c = 0x40;
    *(uint8_t*)0x7fff001feb3b = 0xee;
    *(uint8_t*)0x7fff001feb3a = 0xd3;
    *(uint8_t*)0x7fff001feb39 = 0x28;
    *(uint64_t*)0x7fff001feb38 = v21287;

    // 0x180906789: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x5a;
    *(uint8_t*)0x7fff001fedfe = 0xfb;
    *(uint8_t*)0x7fff001fedfd = 0x24;
    *(uint8_t*)0x7fff001fedfc = 0x3d;
    *(uint8_t*)0x7fff001fedfb = 0x75;
    *(uint8_t*)0x7fff001fedfa = 0x86;
    *(uint8_t*)0x7fff001fedf9 = 0x7e;
    *(uint64_t*)0x7fff001fedf8 = v21309;

    // 0x180906797: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x9b;
    *(uint8_t*)0x7fff001fedca = 0x55;
    *(uint8_t*)0x7fff001fedc9 = 0x56;
    *(uint64_t*)0x7fff001fedc8 = v21340;

    // 0x1809067b9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x64;
    *(uint8_t*)0x7fff001fee22 = 0xab;
    *(uint8_t*)0x7fff001fee21 = 0x11;
    *(uint64_t*)0x7fff001fee20 = v21382;

    // 0x1809067cc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21412;

    // 0x1809067d9: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint32_t*)0x7fff001fedf0 = 0x1b9;

    // 0x1809067e7: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809068ab: mov dword ptr [rbp - 0x18], r8d
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x18090695f: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x9b;
    *(uint8_t*)0x7fff001fedea = 0x55;
    *(uint8_t*)0x7fff001fede9 = 0x56;
    *(uint64_t*)0x7fff001fede8 = v21910;

    // 0x180906983: mov byte ptr [rbp - 0x6c], al
    *(uint8_t*)0x7fff001fedc4 = 0x0;

    // 0x1809069c0: cmp ax, word ptr [rbp - 0x2b8]
    *(bytes<0>*)<sym> = 0x1b9;

    // 0x180906b26: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x2c;

    // 0x180906b5b: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x9b;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0x57;
    *(uint32_t*)0x7fff001fed88 = 0x9b555758;

    // 0x180906b73: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180906b8c: cmp ax, cx
    *(bytes<0>*)<sym> = 0x1b9;

    // 0x180906b98: mov byte ptr [rbp - 0x70], sil
    *(uint8_t*)0x7fff001fedc0 = 0x1;
```
