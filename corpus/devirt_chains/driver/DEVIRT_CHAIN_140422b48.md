# Devirtualized pseudocode — chain driver_140422b48

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140422b48` |
| seed | `0xdb0de0a70643427a` |
| insns_emulated | `4000` |
| expected_insns | `4303` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141429ab3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3590 |
| raw mem_writes | 2657 |
| stmts after lifting | 6247 |
| constant-only writes before fold | 3923 |
| constant-only writes after fold  | 3923 |
| byte-stores coalesced | 264 |
| stmts killed by DCE | 3144 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5a2ccf9f91fc63b9
   rdx = 0x0
   r12 = 0x0
   r13 = 0x5a2ccf9f91fc63b9
   rsp = 0x7fff001feca0
   rip = 0x141429ab7
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = (v3333 - v3275)
    t3 = (v3335 + v3354)
    t4 = (v3394 - v3390)
    t5 = (v3356 - v3390)
    t6 = (v3419 - v3415)
    t7 = (v3437 + v2794)
    t8 = (v3439 + v3275)
    t9 = (v3390 + v3458)
   t10 = (v3477 + v3415)
   t11 = (v3703 - v2794)
   t12 = (v4766 - v4751)
   t13 = (v4804 + v4751)
   t14 = (v4806 + v4789)
   t15 = -(v5716)
   t16 = (v5726 - v5716)
   t17 = (v5742 + v5738)
   t18 = (v5728 - v5738)
   t19 = (v6004 - v3275)
   t20 = (v6006 + v6014)
   t21 = (v6024 - v3284)
   t22 = (v6034 + v6026)
   t23 = (v6044 + v3314)
   t24 = (v6073 - v6069)
   t25 = (v6059 - v6069)
   t26 = (v6069 + v3458)
   t27 = (v6083 - v6101)
   t28 = (v6075 - v6101)
   t29 = (v6091 + v6101)
   t30 = (v6113 - v6129)
   t31 = (v6121 + v6129)
   t32 = (v6438 - v6420)
   t33 = (v6440 + v6448)
   t34 = concat(extract<63:8>(v6143), 0x1)
   t35 = (v7479 + v7464)
   t36 = (v7500 - v7481)
   t37 = (v7502 + v7510)
   t38 = (v7553 - v7535)
   t39 = (v7563 + v7555)
   t40 = (v8482 - v7481)
   t41 = (v8498 + v8494)
   t42 = (v8484 - v8508)
   t43 = (v8500 + v8510)
   t44 = (v8526 + v8528)
   t45 = (v8530 + v6420)
   t46 = (v8546 - v8508)
   t47 = (v8556 + v8538)
   t48 = (v8558 + v8508)
   t49 = (v8548 - v8576)
   t50 = (v8566 + v8576)
   t51 = (v8538 - v8845)
   t52 = (v8859 - v8845)
   t53 = (v8861 + v8480)
   t54 = (v8877 + v8869)
   t55 = (v8845 + v8855)
   t56 = (v8895 - v8855)
   t57 = (v8887 - v8855)
   t58 = (v8903 + v8929)
   t59 = (v8919 - v8929)
   t60 = (v8911 - v8929)
   t61 = (v8933 + v8957)
   t62 = (v8949 - v8957)
   t63 = concat(extract<63:8>(v8929), 0x0)
   t64 = zext<?>(v8983)
   t65 = concat(extract<63:8>(v8984), 0x0)
   t66 = zext<?>(v8993)
   t67 = concat(extract<63:8>(v8994), 0x0)
   t68 = concat(extract<63:8>(v8984), 0x2)
   t69 = zext<?>(v9011)
   t70 = zext<?>(v9022)
   t71 = concat(extract<63:8>(v8984), 0x10)
   t72 = zext<?>(v9032)
   t73 = concat(extract<63:8>(v9033), 0x0)
   t74 = concat(extract<63:8>(v9033), 0x10)
   t75 = concat(extract<63:8>(v9012), 0x2)
   t76 = concat(extract<63:8>(v9023), 0x2)
   t77 = zext<?>(v9063)
   t78 = concat(extract<63:8>(v9064), 0x0)
   t79 = zext<?>(v9126)
   t80 = concat(extract<63:8>(v9127), 0x0)
   t81 = zext<?>(v9136)
   t82 = concat(extract<63:8>(v9139), (extract<7:0>((0x10 + v8981)) & 0x1f))
   t83 = concat(extract<63:8>(v9127), extract<7:0>((0x10 + v8981)))
   t84 = concat(extract<63:8>(v9127), (extract<7:0>((0x10 + v8981)) & 0x1f))
   t85 = concat(extract<63:8>(v9137), (extract<7:0>((0x10 + v8981)) & 0x10))
   t86 = concat(extract<63:8>(v8929), zext<?>(v9179))
   t87 = concat(extract<63:8>(v8929), (zext<?>(v9179) << 0x5))
   t88 = concat(extract<63:8>(v8929), ((zext<?>(v9179) << 0x5) | (extract<7:0>((0x10 + v8981)) & 0x1f)))
   t89 = concat(extract<63:8>(v8929), (((zext<?>(v9179) << 0x5) | (extract<7:0>((0x10 + v8981)) & 0x1f)) - 0x10))
   t90 = concat(extract<63:16>(v8929), zext<?>((((zext<?>(v9179) << 0x5) | (extract<7:0>((0x10 + v8981)) & 0x1f)) - 0x10)))
   t91 = concat(extract<63:8>(v9231), ((((zext<?>(v9179) << 0x5) | (extract<7:0>((0x10 + v8981)) & 0x1f)) - 0x10) + 0x10))
   t92 = (v11255 ^ v11251)
   t93 = (v11257 * v11251)
   t94 = (v11268 >> 0x3c)
   t95 = (v11277 >> 0x20)
   t96 = (v11279 >> (zext<64>(extract<7:0>(v11270)) & 0x3f))
   t97 = (v11286 ^ v11264)
   t98 = (v11303 * v11251)
   t99 = (v11316 ^ v11314)
  t100 = (v11318 * v11314)
  t101 = (v11329 >> 0x3c)
  t102 = (v11338 >> 0x20)
  t103 = (v11340 >> (zext<64>(extract<7:0>(v11331)) & 0x3f))
  t104 = (v11347 ^ v11325)
  t105 = (v11354 * v11314)
  t106 = (v11310 ^ v11361)
  t107 = (v11374 ^ v11372)
  t108 = (v11376 * v11372)
  t109 = (v11387 >> 0x3c)
  t110 = (v11396 >> 0x20)
  t111 = (v11398 >> (zext<64>(extract<7:0>(v11389)) & 0x3f))
  t112 = (v11412 ^ v11365)
  t113 = (v11405 ^ v11383)
  t114 = (v11421 * v11372)
  t115 = (v11428 ^ v11361)
  t116 = (v11439 ^ v11432)
  t117 = (v11441 | v11414)
  t118 = (v11457 ^ v11455)
  t119 = (v11459 * v11455)
  t120 = (v11470 >> 0x3c)
  t121 = (v11479 >> 0x20)
  t122 = (v11481 >> (zext<64>(extract<7:0>(v11472)) & 0x3f))
  t123 = (v11488 ^ v11466)
  t124 = (v11495 * v11455)
  t125 = (v11502 ^ v11361)
  t126 = (v11513 ^ v11506)
  t127 = (v11515 | v11448)
  t128 = concat(0x0, ((v11586 == 1) ? 0x1 : 0x0))
  t129 = (v11603 ^ v11601)
  t130 = (v11605 * v11601)
  t131 = (v11616 >> 0x3c)
  t132 = (v11625 >> 0x20)
  t133 = (v11627 >> (zext<64>(extract<7:0>(v11618)) & 0x3f))
  t134 = (v11634 ^ v11612)
  t135 = (v11641 * v11601)
  t136 = (v11648 ^ v11361)
  t137 = (v11670 - v10878)
  t138 = (v11672 - v11065)
  t139 = (v11704 + v11696)
  t140 = (v11253 - v11795)
  t141 = (v11864 + v11795)
  t142 = zext<?>(v11904)
  t143 = zext<?>(v11907)
  t144 = zext<?>(v11915)
  t145 = (v11902 + v11924)
  t146 = (v11926 - v11916)
  t147 = (v11928 & v11938)
  t148 = (v11947 >> 0x22)
  t149 = (v11956 >> 0x21)
  t150 = zext<?>(v11965)
  t151 = zext<?>(v11981)
  t152 = (v11930 & v11938)
  t153 = zext<?>(v12005)
  t154 = zext<?>(v12014)
  t155 = (v12015 << 0x22)
  t156 = (v12023 | v11990)
  t157 = (v12037 - v12030)
  t158 = (v12058 + v12030)
  t159 = (v12116 - v12118)
  t160 = (v12151 - v12030)
  t161 = (v12161 + v12030)
  t162 = (v12173 - v12165)
  t163 = (v12296 - v12289)
  t164 = (v12306 + v12289)
  t165 = (v12421 - v12419)
  t166 = (v12456 - v12454)
  t167 = (v12489 + v2794)
  t168 = (v12658 - v12654)
  t169 = (v12654 + v10159)
  t170 = (v12676 + v12668)
  t171 = (v12711 - v12709)
  t172 = (v12744 - v12746)
  t173 = (v12756 + v12746)
  t174 = (v12916 + v11652)
  t175 = (v13128 - v13122)
  t176 = (v13202 + v13122)
  t177 = (v13187 - v13122)
  t178 = (v13238 - v13202)
  t179 = (v13320 - v13202)
  t180 = (v13543 + v13535)
  t181 = (v13592 - v13585)
  t182 = (v13594 + v13613)
  t183 = zext<?>(v13644)
  t184 = zext<?>(v13647)
  t185 = zext<?>(v13655)
  t186 = zext<?>(v13658)
  t187 = (v13666 >> 0x18)
  t188 = zext<?>(v13686)
  t189 = zext<?>(v13689)
  t190 = zext<?>(v13707)
  t191 = zext<?>(v13710)
  t192 = (v13711 << 0x18)
  t193 = (v13659 | v13721)
  t194 = zext<?>(v13735)
  t195 = (v13642 >> 0x30)
  t196 = zext<?>(v13907)
  t197 = concat(extract<63:16>(v13908), (extract<15:0>(v13743) + zext<?>(v13763)))
  t198 = zext<?>(v13919)
  t199 = (v13920 << 0x30)
  t200 = (v13728 & v13929)
  t201 = (v13931 | v13922)
  t202 = (v13585 + v13956)
  t203 = (v13938 - v13958)
  t204 = (v13968 + v13958)
  t205 = (v13960 + v13989)
  t206 = (v14010 - v13636)
  t207 = (v14028 - v14012)
  t208 = (v14012 + v13970)
  t209 = (v14274 - v13956)
  t210 = (v15331 - v15327)
  t211 = (v15352 - v15327)
  t212 = (v15327 + v15362)
  t213 = (v15364 + v15372)
  t214 = (v15354 - v15372)
  t215 = (v15425 - v13187)
  t216 = (v16809 + v15406)
  t217 = (v17101 - v13585)
  t218 = (v17103 + v17111)
  t219 = (v17121 - v13938)
  t220 = (v17137 - v17133)
  t221 = (v17172 - v17133)
  t222 = (v17174 - v17151)
  t223 = (v17182 + v17155)
  t224 = (v17133 + v13970)
  t225 = (v17149 - v17151)
  t226 = (v17198 + v17151)
  t227 = (v17099 + v17539)
  t228 = (v18599 + v18584)
  t229 = (v18609 - v18601)
  t230 = (v18611 + v18619)
  t231 = zext<?>(v18642)
  t232 = zext<?>(v18645)
  t233 = concat(0x0, ((v18677 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v18687)
  t235 = (v18696 << 0x18)
  t236 = (v18646 | v18698)
  t237 = concat(0x0, ((v18724 == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v18728)
  t239 = zext<?>(v18736)
  t240 = (v18705 & v18745)
  t241 = (v18737 << 0x30)
  t242 = (v18747 | v18754)
  t243 = (v18779 - v18761)
  t244 = (v20159 - v20157)
  t245 = (v20161 + v20169)
  t246 = (v20171 - v20179)
  t247 = (v20181 - v20189)
  t248 = (v20191 + v20153)
  t249 = (v20209 + v20157)
  t250 = (v20211 + v17519)
  t251 = (v20227 - v20179)
  t252 = (v20189 + v20219)
  t253 = (v20237 + v20179)
  t254 = concat(extract<63:8>(v20157), 0x0)
  t255 = zext<?>(v20283)
  t256 = concat(extract<63:8>(v20284), 0x0)
  t257 = zext<?>(v20293)
  t258 = concat(extract<63:8>(v20294), extract<7:0>((0x8 + v20281)))
  t259 = zext<?>(v20306)
  t260 = concat(extract<63:8>(v20307), 0x0)
  t261 = concat(extract<63:8>(v20296), (extract<7:0>((0x8 + v20281)) & 0x1f))
  t262 = concat(extract<63:8>(v20294), (extract<7:0>((0x8 + v20281)) & 0x1f))
  t263 = zext<?>(v20361)
  t264 = concat(extract<63:8>(v20362), zext<?>(v20355))
  t265 = concat(extract<63:8>(v20362), (zext<?>(v20355) << 0x5))
  t266 = concat(extract<63:8>(v20362), ((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)))
  t267 = concat(extract<63:8>(v20157), zext<?>(v20388))
  t268 = concat(extract<63:8>(v20157), (zext<?>(v20388) << 0x5))
  t269 = concat(extract<63:8>(v20157), ((zext<?>(v20388) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)))
  t270 = concat(extract<63:8>(v20157), (((zext<?>(v20388) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) - ((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f))))
  t271 = concat(extract<63:16>(v20157), 0x0)
  t272 = concat(extract<63:8>(v20424), ((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)))
  t273 = (v20219 - v20440)
  t274 = (v20466 - v20440)
  t275 = (v20458 - v20450)
  t276 = (v20450 + v20490)
  t277 = (v20480 - v20490)
  t278 = (v20476 - v20494)
  t279 = (v20494 + v13112)
  t280 = (v20518 + 0xffffffffffffff60)
  t281 = concat(extract<63:8>(v20494), ((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)))
  t282 = zext<?>(v20554)
  t283 = concat(extract<63:8>(v20555), (((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) & 0x10))
  t284 = zext<?>(v20564)
  t285 = concat(extract<63:8>(v20567), (extract<7:0>((0x10 + v20552)) & 0x1f))
  t286 = concat(extract<63:8>(v20555), ((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) & 0x10) + extract<7:0>((0x10 + v20552))))
  t287 = concat(extract<63:8>(v20555), (((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) & 0x10) + extract<7:0>((0x10 + v20552))) & 0x1f))
  t288 = concat(extract<63:8>(v20494), (((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) >> 0x5))
  t289 = concat(extract<63:8>(v20565), (extract<7:0>((0x10 + v20552)) & 0x10))
  t290 = concat(extract<63:8>(v20494), ((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) >> 0x5) + zext<?>(v20607)))
  t291 = concat(extract<63:8>(v20494), (((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) >> 0x5) + zext<?>(v20607)) - zext<?>(v20623)))
  t292 = concat(extract<63:8>(v20494), ((((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) >> 0x5) + zext<?>(v20607)) - zext<?>(v20623)) << 0x5))
  t293 = concat(extract<63:8>(v20494), (((((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) >> 0x5) + zext<?>(v20607)) - zext<?>(v20623)) << 0x5) | (((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) & 0x10) + extract<7:0>((0x10 + v20552))) & 0x1f)))
  t294 = (v20688 - v20696)
  t295 = (v20696 + v20678)
  t296 = zext<?>(v20963)
  t297 = zext<?>(v20967)
  t298 = zext<?>(v20970)
  t299 = zext<?>(v20978)
  t300 = zext<?>(v20981)
  t301 = concat(extract<63:8>(v20989), (extract<7:0>(v20981) ^ extract<7:0>(v20970)))
  t302 = concat(extract<63:8>(v20989), ((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)))
  t303 = concat(extract<63:8>(v20989), (((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970)))
  t304 = zext<?>(v21013)
  t305 = (v21018 ^ v21016)
  t306 = (v21020 * v21016)
  t307 = (v21031 >> 0x3c)
  t308 = (v21040 >> 0x20)
  t309 = (v21042 >> (zext<64>(extract<7:0>(v21033)) & 0x3f))
  t310 = (v21058 ^ v21056)
  t311 = (v21060 * v21056)
  t312 = (v21071 >> 0x3c)
  t313 = (v21080 >> 0x20)
  t314 = (v21082 >> (zext<64>(extract<7:0>(v21073)) & 0x3f))
  t315 = (v21049 ^ v21027)
  t316 = (v21096 * v21016)
  t317 = (v21089 ^ v21067)
  t318 = (v21107 * v21056)
  t319 = (v21114 ^ v21103)
  t320 = (v21125 ^ v21118)
  t321 = (v21136 ^ v21134)
  t322 = (v21138 * v21134)
  t323 = (v21149 >> 0x3c)
  t324 = (v21158 >> 0x20)
  t325 = (v21160 >> (zext<64>(extract<7:0>(v21151)) & 0x3f))
  t326 = (v21167 ^ v21145)
  t327 = (v21174 * v21134)
  t328 = (v21181 ^ v21103)
  t329 = (v21192 ^ v21185)
  t330 = (v21194 | v21127)
  t331 = (v21014 ^ v21208)
  t332 = (v21210 * v21208)
  t333 = (v21221 >> 0x3c)
  t334 = (v21230 >> 0x20)
  t335 = (v21232 >> (zext<64>(extract<7:0>(v21223)) & 0x3f))
  t336 = (v21239 ^ v21217)
  t337 = (v21246 * v21208)
  t338 = (v21253 ^ v21103)
  t339 = (v21264 ^ v21257)
  t340 = (v21266 | v21201)
  t341 = concat(extract<63:8>(v20989), ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970))))
  t342 = concat(extract<63:8>(v21292), ((v21297 == 0) ? 0x1 : 0x0))
  t343 = concat(extract<63:8>(v21292), (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970)))))
  t344 = concat(extract<63:8>(v21310), (extract<7:0>(v20981) ^ (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970))))))
  t345 = concat(extract<63:8>(v21310), ((extract<7:0>(v20981) ^ (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970))))) & extract<7:0>(v20981)))
  t346 = concat(extract<63:8>(v21310), (((extract<7:0>(v20981) ^ (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970))))) & extract<7:0>(v20981)) ^ (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970))))))
  t347 = zext<?>(v21334)
  t348 = zext<?>(v21352)
  t349 = (v21353 * v20953)
  t350 = (v21416 + v21360)
  t351 = concat(0x0, (0x1 & v21333))
  t352 = zext<?>(v22393)
  t353 = (v22409 * v22394)
  t354 = (v22230 + v22417)
  t355 = -(v22443)
  t356 = concat(extract<63:8>(v21339), 0x0)
  t357 = (v22640 - v22417)
  t358 = (v22664 + v22656)
  t359 = (v22730 + v22680)
  t360 = (v23072 - v22417)
  t361 = (v23112 + v23104)
  t362 = (v23122 + v22417)
  t363 = (v23154 + v23146)
  t364 = zext<?>(v23189)
  t365 = zext<?>(v23194)
  t366 = zext<?>(v23209)
  t367 = zext<?>(v23212)
  t368 = zext<?>(v23220)
  t369 = zext<?>(v23231)
  t370 = zext<?>(v23234)
  t371 = zext<?>(v23242)
  t372 = zext<?>(v23251)
  t373 = zext<?>(v23254)
  t374 = zext<?>(v23263)
  t375 = (v23273 >> 0x17)
  t376 = zext<?>(v23282)
  t377 = zext<?>(v23285)
  t378 = (v23300 >> 0x16)
  t379 = zext<?>(v23311)
  t380 = zext<?>(v23314)
  t381 = concat(0x0, ((v23331 == 1) ? 0x1 : 0x0))
  t382 = concat(0x0, (((~(v23348) & ~(v23352)) == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v23356)
  t384 = zext<?>(v23361)
  t385 = zext<?>(v23366)
  t386 = zext<?>(v23375)
  t387 = (v23376 << 0x17)
  t388 = (v23264 | v23386)
  t389 = zext<?>(v23400)
  t390 = zext<?>(v23408)
  t391 = (v23418 >> 0x2e)
  t392 = (v23416 >> 0x2d)
  t393 = zext<?>(v23445)
  t394 = zext<?>(v23448)
  t395 = concat(0x0, ((v23468 == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v23472)
  t397 = concat(0x0, ((v23489 == 1) ? 0x1 : 0x0))
  t398 = zext<?>(v23497)
  t399 = concat(0x0, (((~(v23514) & ~(v23518)) == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v23522)
  t401 = zext<?>(v23531)
  t402 = concat(0x0, ((v23552 == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v23556)
  t404 = zext<?>(v23564)
  t405 = zext<?>(v23572)
  t406 = zext<?>(v23580)
  t407 = zext<?>(v23589)
  t408 = zext<?>(v23598)
  t409 = (v23599 << 0x2e)
  t410 = (v23393 & v23614)
  t411 = (v23616 | v23607)
  t412 = (v23640 - v23642)
  t413 = (v23686 - v23642)
  t414 = (v23688 - v23654)
  t415 = (v23696 * v22394)
  t416 = (v23704 + v23654)
  t417 = (v23642 + v23708)
  t418 = extract<63:56>(v2048)
  t419 = extract<55:48>(v2048)
  t420 = extract<47:40>(v2048)
  t421 = extract<39:32>(v2048)
  t422 = extract<31:24>(v2048)
  t423 = extract<23:16>(v2048)
  t424 = extract<15:8>(v2048)
  t425 = extract<63:56>(v2050)
  t426 = extract<55:48>(v2050)
  t427 = extract<47:40>(v2050)
  t428 = extract<39:32>(v2050)
  t429 = extract<31:24>(v2050)
  t430 = extract<23:16>(v2050)
  t431 = extract<15:8>(v2050)
  t432 = extract<63:56>(v2054)
  t433 = extract<55:48>(v2054)
  t434 = extract<47:40>(v2054)
  t435 = extract<39:32>(v2054)
  t436 = extract<31:24>(v2054)
  t437 = extract<23:16>(v2054)
  t438 = extract<15:8>(v2054)
  t439 = extract<63:56>(v2058)
  t440 = extract<55:48>(v2058)
  t441 = extract<47:40>(v2058)
  t442 = extract<39:32>(v2058)
  t443 = extract<31:24>(v2058)
  t444 = extract<23:16>(v2058)
  t445 = extract<15:8>(v2058)
  t446 = extract<63:56>(v2056)
  t447 = extract<55:48>(v2056)
  t448 = extract<47:40>(v2056)
  t449 = extract<39:32>(v2056)
  t450 = extract<31:24>(v2056)
  t451 = extract<23:16>(v2056)
  t452 = extract<15:8>(v2056)
  t453 = extract<63:56>(v2051)
  t454 = extract<55:48>(v2051)
  t455 = extract<47:40>(v2051)
  t456 = extract<39:32>(v2051)
  t457 = extract<31:24>(v2051)
  t458 = extract<23:16>(v2051)
  t459 = extract<15:8>(v2051)
  t460 = extract<63:56>(v2053)
  t461 = extract<55:48>(v2053)
  t462 = extract<47:40>(v2053)
  t463 = extract<39:32>(v2053)
  t464 = extract<31:24>(v2053)
  t465 = extract<23:16>(v2053)
  t466 = extract<15:8>(v2053)
  t467 = extract<63:56>(v2055)
  t468 = extract<55:48>(v2055)
  t469 = extract<47:40>(v2055)
  t470 = extract<39:32>(v2055)
  t471 = extract<31:24>(v2055)
  t472 = extract<23:16>(v2055)
  t473 = extract<15:8>(v2055)
  t474 = extract<63:56>(v2057)
  t475 = extract<55:48>(v2057)
  t476 = extract<47:40>(v2057)
  t477 = extract<39:32>(v2057)
  t478 = extract<31:24>(v2057)
  t479 = extract<23:16>(v2057)
  t480 = extract<15:8>(v2057)
  t481 = extract<63:56>(v2403)
  t482 = extract<55:48>(v2403)
  t483 = extract<47:40>(v2403)
  t484 = extract<39:32>(v2403)
  t485 = extract<31:24>(v2403)
  t486 = extract<23:16>(v2403)
  t487 = extract<15:8>(v2403)
  t488 = extract<63:56>(v2059)
  t489 = extract<55:48>(v2059)
  t490 = extract<47:40>(v2059)
  t491 = extract<39:32>(v2059)
  t492 = extract<31:24>(v2059)
  t493 = extract<23:16>(v2059)
  t494 = extract<15:8>(v2059)
  t495 = extract<63:56>(v2049)
  t496 = extract<55:48>(v2049)
  t497 = extract<47:40>(v2049)
  t498 = extract<39:32>(v2049)
  t499 = extract<31:24>(v2049)
  t500 = extract<23:16>(v2049)
  t501 = extract<15:8>(v2049)
  t502 = extract<63:56>(v2812)
  t503 = extract<55:48>(v2812)
  t504 = extract<47:40>(v2812)
  t505 = extract<39:32>(v2812)
  t506 = extract<31:24>(v2812)
  t507 = extract<23:16>(v2812)
  t508 = extract<15:8>(v2812)
  t509 = extract<63:56>(v3100)
  t510 = extract<55:48>(v3100)
  t511 = extract<47:40>(v3100)
  t512 = extract<39:32>(v3100)
  t513 = extract<31:24>(v3100)
  t514 = extract<23:16>(v3100)
  t515 = extract<15:8>(v3100)
  t516 = extract<63:56>(v3113)
  t517 = extract<55:48>(v3113)
  t518 = extract<47:40>(v3113)
  t519 = extract<39:32>(v3113)
  t520 = extract<31:24>(v3113)
  t521 = extract<23:16>(v3113)
  t522 = extract<15:8>(v3113)
  t523 = extract<63:56>(v3139)
  t524 = extract<55:48>(v3139)
  t525 = extract<47:40>(v3139)
  t526 = extract<39:32>(v3139)
  t527 = extract<31:24>(v3139)
  t528 = extract<23:16>(v3139)
  t529 = extract<15:8>(v3139)
  t530 = extract<63:56>(v3152)
  t531 = extract<55:48>(v3152)
  t532 = extract<47:40>(v3152)
  t533 = extract<39:32>(v3152)
  t534 = extract<31:24>(v3152)
  t535 = extract<23:16>(v3152)
  t536 = extract<15:8>(v3152)
  t537 = extract<63:56>(v3178)
  t538 = extract<55:48>(v3178)
  t539 = extract<47:40>(v3178)
  t540 = extract<39:32>(v3178)
  t541 = extract<31:24>(v3178)
  t542 = extract<23:16>(v3178)
  t543 = extract<15:8>(v3178)
  t544 = extract<63:56>(v3204)
  t545 = extract<55:48>(v3204)
  t546 = extract<47:40>(v3204)
  t547 = extract<39:32>(v3204)
  t548 = extract<31:24>(v3204)
  t549 = extract<23:16>(v3204)
  t550 = extract<15:8>(v3204)
  t551 = extract<63:56>(v3217)
  t552 = extract<55:48>(v3217)
  t553 = extract<47:40>(v3217)
  t554 = extract<39:32>(v3217)
  t555 = extract<31:24>(v3217)
  t556 = extract<23:16>(v3217)
  t557 = extract<15:8>(v3217)
  t558 = extract<63:56>(v3230)
  t559 = extract<55:48>(v3230)
  t560 = extract<47:40>(v3230)
  t561 = extract<39:32>(v3230)
  t562 = extract<31:24>(v3230)
  t563 = extract<23:16>(v3230)
  t564 = extract<15:8>(v3230)
  t565 = extract<63:56>(v3243)
  t566 = extract<55:48>(v3243)
  t567 = extract<47:40>(v3243)
  t568 = extract<39:32>(v3243)
  t569 = extract<31:24>(v3243)
  t570 = extract<23:16>(v3243)
  t571 = extract<15:8>(v3243)
  t572 = extract<63:56>(v3356)
  t573 = extract<55:48>(v3356)
  t574 = extract<47:40>(v3356)
  t575 = extract<39:32>(v3356)
  t576 = extract<31:24>(v3356)
  t577 = extract<23:16>(v3356)
  t578 = extract<15:8>(v3356)
  t579 = extract<63:56>(v2794)
  t580 = extract<55:48>(v2794)
  t581 = extract<47:40>(v2794)
  t582 = extract<39:32>(v2794)
  t583 = extract<31:24>(v2794)
  t584 = extract<23:16>(v2794)
  t585 = extract<15:8>(v2794)
  t586 = extract<63:56>(v3458)
  t587 = extract<55:48>(v3458)
  t588 = extract<47:40>(v3458)
  t589 = extract<39:32>(v3458)
  t590 = extract<31:24>(v3458)
  t591 = extract<23:16>(v3458)
  t592 = extract<15:8>(v3458)
  t593 = extract<63:56>(v3705)
  t594 = extract<55:48>(v3705)
  t595 = extract<47:40>(v3705)
  t596 = extract<39:32>(v3705)
  t597 = extract<31:24>(v3705)
  t598 = extract<23:16>(v3705)
  t599 = extract<15:8>(v3705)
  t600 = extract<63:56>(v4751)
  t601 = extract<55:48>(v4751)
  t602 = extract<47:40>(v4751)
  t603 = extract<39:32>(v4751)
  t604 = extract<31:24>(v4751)
  t605 = extract<23:16>(v4751)
  t606 = extract<15:8>(v4751)
  t607 = extract<63:56>(v4768)
  t608 = extract<55:48>(v4768)
  t609 = extract<47:40>(v4768)
  t610 = extract<39:32>(v4768)
  t611 = extract<31:24>(v4768)
  t612 = extract<23:16>(v4768)
  t613 = extract<15:8>(v4768)
  t614 = extract<63:56>(v4789)
  t615 = extract<55:48>(v4789)
  t616 = extract<47:40>(v4789)
  t617 = extract<39:32>(v4789)
  t618 = extract<31:24>(v4789)
  t619 = extract<23:16>(v4789)
  t620 = extract<15:8>(v4789)
  t621 = extract<63:56>(v4814)
  t622 = extract<55:48>(v4814)
  t623 = extract<47:40>(v4814)
  t624 = extract<39:32>(v4814)
  t625 = extract<31:24>(v4814)
  t626 = extract<23:16>(v4814)
  t627 = extract<15:8>(v4814)
  t628 = extract<63:56>(v6450)
  t629 = extract<55:48>(v6450)
  t630 = extract<47:40>(v6450)
  t631 = extract<39:32>(v6450)
  t632 = extract<31:24>(v6450)
  t633 = extract<23:16>(v6450)
  t634 = extract<15:8>(v6450)
  t635 = extract<63:56>(v7464)
  t636 = extract<55:48>(v7464)
  t637 = extract<47:40>(v7464)
  t638 = extract<39:32>(v7464)
  t639 = extract<31:24>(v7464)
  t640 = extract<23:16>(v7464)
  t641 = extract<15:8>(v7464)
  t642 = extract<63:56>(v7481)
  t643 = extract<55:48>(v7481)
  t644 = extract<47:40>(v7481)
  t645 = extract<39:32>(v7481)
  t646 = extract<31:24>(v7481)
  t647 = extract<23:16>(v7481)
  t648 = extract<15:8>(v7481)
  t649 = extract<63:56>(v7512)
  t650 = extract<55:48>(v7512)
  t651 = extract<47:40>(v7512)
  t652 = extract<39:32>(v7512)
  t653 = extract<31:24>(v7512)
  t654 = extract<23:16>(v7512)
  t655 = extract<15:8>(v7512)
  t656 = extract<63:56>(v7565)
  t657 = extract<55:48>(v7565)
  t658 = extract<47:40>(v7565)
  t659 = extract<39:32>(v7565)
  t660 = extract<31:24>(v7565)
  t661 = extract<23:16>(v7565)
  t662 = extract<15:8>(v7565)
  t663 = extract<63:56>(v7584)
  t664 = extract<55:48>(v7584)
  t665 = extract<47:40>(v7584)
  t666 = extract<39:32>(v7584)
  t667 = extract<31:24>(v7584)
  t668 = extract<23:16>(v7584)
  t669 = extract<15:8>(v7584)
  t670 = extract<31:0>(v8981)
  t671 = extract<31:0>(v8986)
  t672 = extract<31:0>(v9003)
  t673 = extract<31:0>(v9014)
  t674 = extract<31:0>((0x10 + v8981))
  t675 = ((extract<7:0>((0x10 + v8981)) & 0x10) - 0x1)
  t676 = ((((zext<?>(v9179) << 0x5) | (extract<7:0>((0x10 + v8981)) & 0x1f)) - 0x10) + 0x10)
  t677 = extract<63:56>(v11652)
  t678 = extract<55:48>(v11652)
  t679 = extract<47:40>(v11652)
  t680 = extract<39:32>(v11652)
  t681 = extract<31:24>(v11652)
  t682 = extract<23:16>(v11652)
  t683 = extract<15:8>(v11652)
  t684 = extract<63:56>(v11870)
  t685 = extract<55:48>(v11870)
  t686 = extract<47:40>(v11870)
  t687 = extract<39:32>(v11870)
  t688 = extract<31:24>(v11870)
  t689 = extract<23:16>(v11870)
  t690 = extract<15:8>(v11870)
  t691 = extract<31:0>(v11902)
  t692 = (v11904 & 0x418a83f6)
  t693 = (v11907 + v11907)
  t694 = (extract<31:0>(v11958) & 0x2709d22d)
  t695 = (v11940 - v11924)
  t696 = (extract<31:0>(v11949) + zext<?>(v11975))
  t697 = (v11940 - v11990)
  t698 = (v11981 - (v11965 + zext<?>(v11999)))
  t699 = (v12005 + 0x1384e916)
  t700 = extract<63:56>(v12062)
  t701 = extract<55:48>(v12062)
  t702 = extract<47:40>(v12062)
  t703 = extract<39:32>(v12062)
  t704 = extract<31:24>(v12062)
  t705 = extract<23:16>(v12062)
  t706 = extract<15:8>(v12062)
  t707 = extract<63:56>(v12132)
  t708 = extract<55:48>(v12132)
  t709 = extract<47:40>(v12132)
  t710 = extract<39:32>(v12132)
  t711 = extract<31:24>(v12132)
  t712 = extract<23:16>(v12132)
  t713 = extract<15:8>(v12132)
  t714 = extract<63:56>(v12187)
  t715 = extract<55:48>(v12187)
  t716 = extract<47:40>(v12187)
  t717 = extract<39:32>(v12187)
  t718 = extract<31:24>(v12187)
  t719 = extract<23:16>(v12187)
  t720 = extract<15:8>(v12187)
  t721 = extract<63:56>(v12310)
  t722 = extract<55:48>(v12310)
  t723 = extract<47:40>(v12310)
  t724 = extract<39:32>(v12310)
  t725 = extract<31:24>(v12310)
  t726 = extract<23:16>(v12310)
  t727 = extract<15:8>(v12310)
  t728 = extract<63:56>(v12435)
  t729 = extract<55:48>(v12435)
  t730 = extract<47:40>(v12435)
  t731 = extract<39:32>(v12435)
  t732 = extract<31:24>(v12435)
  t733 = extract<23:16>(v12435)
  t734 = extract<15:8>(v12435)
  t735 = extract<63:56>(v12470)
  t736 = extract<55:48>(v12470)
  t737 = extract<47:40>(v12470)
  t738 = extract<39:32>(v12470)
  t739 = extract<31:24>(v12470)
  t740 = extract<23:16>(v12470)
  t741 = extract<15:8>(v12470)
  t742 = extract<63:56>(v12690)
  t743 = extract<55:48>(v12690)
  t744 = extract<47:40>(v12690)
  t745 = extract<39:32>(v12690)
  t746 = extract<31:24>(v12690)
  t747 = extract<23:16>(v12690)
  t748 = extract<15:8>(v12690)
  t749 = extract<63:56>(v12725)
  t750 = extract<55:48>(v12725)
  t751 = extract<47:40>(v12725)
  t752 = extract<39:32>(v12725)
  t753 = extract<31:24>(v12725)
  t754 = extract<23:16>(v12725)
  t755 = extract<15:8>(v12725)
  t756 = extract<63:56>(v12760)
  t757 = extract<55:48>(v12760)
  t758 = extract<47:40>(v12760)
  t759 = extract<39:32>(v12760)
  t760 = extract<31:24>(v12760)
  t761 = extract<23:16>(v12760)
  t762 = extract<15:8>(v12760)
  t763 = extract<63:56>(v13095)
  t764 = extract<55:48>(v13095)
  t765 = extract<47:40>(v13095)
  t766 = extract<39:32>(v13095)
  t767 = extract<31:24>(v13095)
  t768 = extract<23:16>(v13095)
  t769 = extract<15:8>(v13095)
  t770 = extract<63:56>(v13187)
  t771 = extract<55:48>(v13187)
  t772 = extract<47:40>(v13187)
  t773 = extract<39:32>(v13187)
  t774 = extract<31:24>(v13187)
  t775 = extract<23:16>(v13187)
  t776 = extract<15:8>(v13187)
  t777 = extract<63:56>(v13122)
  t778 = extract<55:48>(v13122)
  t779 = extract<47:40>(v13122)
  t780 = extract<39:32>(v13122)
  t781 = extract<31:24>(v13122)
  t782 = extract<23:16>(v13122)
  t783 = extract<15:8>(v13122)
  t784 = extract<63:56>(v13238)
  t785 = extract<55:48>(v13238)
  t786 = extract<47:40>(v13238)
  t787 = extract<39:32>(v13238)
  t788 = extract<31:24>(v13238)
  t789 = extract<23:16>(v13238)
  t790 = extract<15:8>(v13238)
  t791 = extract<63:56>(v13282)
  t792 = extract<55:48>(v13282)
  t793 = extract<47:40>(v13282)
  t794 = extract<39:32>(v13282)
  t795 = extract<31:24>(v13282)
  t796 = extract<23:16>(v13282)
  t797 = extract<15:8>(v13282)
  t798 = extract<63:56>(v13140)
  t799 = extract<55:48>(v13140)
  t800 = extract<47:40>(v13140)
  t801 = extract<39:32>(v13140)
  t802 = extract<31:24>(v13140)
  t803 = extract<23:16>(v13140)
  t804 = extract<15:8>(v13140)
  t805 = extract<63:56>(v13545)
  t806 = extract<55:48>(v13545)
  t807 = extract<47:40>(v13545)
  t808 = extract<39:32>(v13545)
  t809 = extract<31:24>(v13545)
  t810 = extract<23:16>(v13545)
  t811 = extract<15:8>(v13545)
  t812 = extract<63:56>(v13615)
  t813 = extract<55:48>(v13615)
  t814 = extract<47:40>(v13615)
  t815 = extract<39:32>(v13615)
  t816 = extract<31:24>(v13615)
  t817 = extract<23:16>(v13615)
  t818 = extract<15:8>(v13615)
  t819 = extract<31:0>(v13642)
  t820 = (v13644 & 0xffffff)
  t821 = extract<31:0>((0x4 + v13642))
  t822 = (v13655 & 0xffffff)
  t823 = extract<63:56>(v13668)
  t824 = extract<55:48>(v13668)
  t825 = extract<47:40>(v13668)
  t826 = extract<39:32>(v13668)
  t827 = extract<31:24>(v13668)
  t828 = extract<23:16>(v13668)
  t829 = extract<15:8>(v13668)
  t830 = extract<31:0>(v13668)
  t831 = (v13686 & 0xffffff)
  t832 = (v13658 - v13647)
  t833 = (v13707 + zext<?>(v13701))
  t834 = (v13710 & 0xffffff)
  t835 = extract<63:56>(v13743)
  t836 = extract<55:48>(v13743)
  t837 = extract<47:40>(v13743)
  t838 = extract<39:32>(v13743)
  t839 = extract<31:24>(v13743)
  t840 = extract<23:16>(v13743)
  t841 = extract<15:8>(v13743)
  t842 = (v13735 - v13689)
  t843 = extract<63:56>(v13782)
  t844 = extract<55:48>(v13782)
  t845 = extract<47:40>(v13782)
  t846 = extract<39:32>(v13782)
  t847 = extract<31:24>(v13782)
  t848 = extract<23:16>(v13782)
  t849 = extract<15:8>(v13782)
  t850 = extract<63:56>(v13795)
  t851 = extract<55:48>(v13795)
  t852 = extract<47:40>(v13795)
  t853 = extract<39:32>(v13795)
  t854 = extract<31:24>(v13795)
  t855 = extract<23:16>(v13795)
  t856 = extract<15:8>(v13795)
  t857 = extract<63:56>(v13808)
  t858 = extract<55:48>(v13808)
  t859 = extract<47:40>(v13808)
  t860 = extract<39:32>(v13808)
  t861 = extract<31:24>(v13808)
  t862 = extract<23:16>(v13808)
  t863 = extract<15:8>(v13808)
  t864 = extract<63:56>(v13847)
  t865 = extract<55:48>(v13847)
  t866 = extract<47:40>(v13847)
  t867 = extract<39:32>(v13847)
  t868 = extract<31:24>(v13847)
  t869 = extract<23:16>(v13847)
  t870 = extract<15:8>(v13847)
  t871 = extract<63:56>(v13860)
  t872 = extract<55:48>(v13860)
  t873 = extract<47:40>(v13860)
  t874 = extract<39:32>(v13860)
  t875 = extract<31:24>(v13860)
  t876 = extract<23:16>(v13860)
  t877 = extract<15:8>(v13860)
  t878 = extract<63:56>(v13873)
  t879 = extract<55:48>(v13873)
  t880 = extract<47:40>(v13873)
  t881 = extract<39:32>(v13873)
  t882 = extract<31:24>(v13873)
  t883 = extract<23:16>(v13873)
  t884 = extract<15:8>(v13873)
  t885 = extract<63:56>(v13886)
  t886 = extract<55:48>(v13886)
  t887 = extract<47:40>(v13886)
  t888 = extract<39:32>(v13886)
  t889 = extract<31:24>(v13886)
  t890 = extract<23:16>(v13886)
  t891 = extract<15:8>(v13886)
  t892 = extract<31:0>(v13743)
  t893 = (extract<15:0>(v13743) + zext<?>(v13763))
  t894 = zext<?>(v13918)
  t895 = extract<63:56>(v13938)
  t896 = extract<55:48>(v13938)
  t897 = extract<47:40>(v13938)
  t898 = extract<39:32>(v13938)
  t899 = extract<31:24>(v13938)
  t900 = extract<23:16>(v13938)
  t901 = extract<15:8>(v13938)
  t902 = extract<63:56>(v13970)
  t903 = extract<55:48>(v13970)
  t904 = extract<47:40>(v13970)
  t905 = extract<39:32>(v13970)
  t906 = extract<31:24>(v13970)
  t907 = extract<23:16>(v13970)
  t908 = extract<15:8>(v13970)
  t909 = extract<63:56>(v13991)
  t910 = extract<55:48>(v13991)
  t911 = extract<47:40>(v13991)
  t912 = extract<39:32>(v13991)
  t913 = extract<31:24>(v13991)
  t914 = extract<23:16>(v13991)
  t915 = extract<15:8>(v13991)
  t916 = extract<63:56>(v14054)
  t917 = extract<55:48>(v14054)
  t918 = extract<47:40>(v14054)
  t919 = extract<39:32>(v14054)
  t920 = extract<31:24>(v14054)
  t921 = extract<23:16>(v14054)
  t922 = extract<15:8>(v14054)
  t923 = extract<63:56>(v14276)
  t924 = extract<55:48>(v14276)
  t925 = extract<47:40>(v14276)
  t926 = extract<39:32>(v14276)
  t927 = extract<31:24>(v14276)
  t928 = extract<23:16>(v14276)
  t929 = extract<15:8>(v14276)
  t930 = extract<63:56>(v15333)
  t931 = extract<55:48>(v15333)
  t932 = extract<47:40>(v15333)
  t933 = extract<39:32>(v15333)
  t934 = extract<31:24>(v15333)
  t935 = extract<23:16>(v15333)
  t936 = extract<15:8>(v15333)
  t937 = extract<63:56>(v15372)
  t938 = extract<55:48>(v15372)
  t939 = extract<47:40>(v15372)
  t940 = extract<39:32>(v15372)
  t941 = extract<31:24>(v15372)
  t942 = extract<23:16>(v15372)
  t943 = extract<15:8>(v15372)
  t944 = extract<63:56>(v15387)
  t945 = extract<55:48>(v15387)
  t946 = extract<47:40>(v15387)
  t947 = extract<39:32>(v15387)
  t948 = extract<31:24>(v15387)
  t949 = extract<23:16>(v15387)
  t950 = extract<15:8>(v15387)
  t951 = extract<63:56>(v15406)
  t952 = extract<55:48>(v15406)
  t953 = extract<47:40>(v15406)
  t954 = extract<39:32>(v15406)
  t955 = extract<31:24>(v15406)
  t956 = extract<23:16>(v15406)
  t957 = extract<15:8>(v15406)
  t958 = extract<63:56>(v15427)
  t959 = extract<55:48>(v15427)
  t960 = extract<47:40>(v15427)
  t961 = extract<39:32>(v15427)
  t962 = extract<31:24>(v15427)
  t963 = extract<23:16>(v15427)
  t964 = extract<15:8>(v15427)
  t965 = extract<63:56>(v17228)
  t966 = extract<55:48>(v17228)
  t967 = extract<47:40>(v17228)
  t968 = extract<39:32>(v17228)
  t969 = extract<31:24>(v17228)
  t970 = extract<23:16>(v17228)
  t971 = extract<15:8>(v17228)
  t972 = extract<63:56>(v17558)
  t973 = extract<55:48>(v17558)
  t974 = extract<47:40>(v17558)
  t975 = extract<39:32>(v17558)
  t976 = extract<31:24>(v17558)
  t977 = extract<23:16>(v17558)
  t978 = extract<15:8>(v17558)
  t979 = extract<63:56>(v18584)
  t980 = extract<55:48>(v18584)
  t981 = extract<47:40>(v18584)
  t982 = extract<39:32>(v18584)
  t983 = extract<31:24>(v18584)
  t984 = extract<23:16>(v18584)
  t985 = extract<15:8>(v18584)
  t986 = extract<63:56>(v18621)
  t987 = extract<55:48>(v18621)
  t988 = extract<47:40>(v18621)
  t989 = extract<39:32>(v18621)
  t990 = extract<31:24>(v18621)
  t991 = extract<23:16>(v18621)
  t992 = extract<15:8>(v18621)
  t993 = extract<31:0>((0x6 + v18640))
  t994 = (v18642 & 0xffffff)
  t995 = extract<63:56>(v18653)
  t996 = extract<55:48>(v18653)
  t997 = extract<47:40>(v18653)
  t998 = extract<39:32>(v18653)
  t999 = extract<31:24>(v18653)
  t1000 = extract<23:16>(v18653)
  t1001 = extract<15:8>(v18653)
  t1002 = (v18645 - 0x6)
  t1003 = (extract<31:0>(v18685) + extract<31:0>(v18683))
  t1004 = (v18687 & 0xffffff)
  t1005 = (extract<31:0>(v18726) & extract<31:0>(v18683))
  t1006 = (v18728 + extract<31:0>(v13743))
  t1007 = extract<63:56>(v18761)
  t1008 = extract<55:48>(v18761)
  t1009 = extract<47:40>(v18761)
  t1010 = extract<39:32>(v18761)
  t1011 = extract<31:24>(v18761)
  t1012 = extract<23:16>(v18761)
  t1013 = extract<15:8>(v18761)
  t1014 = extract<63:56>(v18781)
  t1015 = extract<55:48>(v18781)
  t1016 = extract<47:40>(v18781)
  t1017 = extract<39:32>(v18781)
  t1018 = extract<31:24>(v18781)
  t1019 = extract<23:16>(v18781)
  t1020 = extract<15:8>(v18781)
  t1021 = extract<31:0>(v20281)
  t1022 = extract<31:0>((0x8 + v20281))
  t1023 = ((extract<7:0>((0x8 + v20281)) & 0x1f) - 0x8)
  t1024 = extract<31:0>(v20345)
  t1025 = (extract<7:0>((0x8 + v20281)) & 0x1f)
  t1026 = ((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f))
  t1027 = extract<31:0>(v20552)
  t1028 = extract<31:0>((0x10 + v20552))
  t1029 = ((extract<7:0>((0x10 + v20552)) & 0x10) - 0x1)
  t1030 = ((extract<7:0>((0x10 + v20552)) & 0x1f) - (((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) & 0x10) + extract<7:0>((0x10 + v20552))) & 0x1f))
  t1031 = (((((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) >> 0x5) + zext<?>(v20607)) - zext<?>(v20623)) << 0x5) | (((((zext<?>(v20355) << 0x5) | (extract<7:0>((0x8 + v20281)) & 0x1f)) & 0x10) + extract<7:0>((0x10 + v20552))) & 0x1f))
  t1032 = extract<63:56>(v20732)
  t1033 = extract<55:48>(v20732)
  t1034 = extract<47:40>(v20732)
  t1035 = extract<39:32>(v20732)
  t1036 = extract<31:24>(v20732)
  t1037 = extract<23:16>(v20732)
  t1038 = extract<15:8>(v20732)
  t1039 = extract<31:0>((0xffffffffffffffff + v20961))
  t1040 = extract<15:0>((0xffffffffffffffff + v20961))
  t1041 = zext<?>(v20966)
  t1042 = (v20967 >> 0xf)
  t1043 = extract<31:0>(v20961)
  t1044 = (v20978 >> 0xf)
  t1045 = extract<15:0>(v20961)
  t1046 = zext<?>(v21012)
  t1047 = (((extract<7:0>(v20981) ^ (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970))))) & extract<7:0>(v20981)) ^ (((v21297 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20981) ^ extract<7:0>(v20970)) & extract<7:0>(v20981)) ^ extract<7:0>(v20970)))))
  t1048 = zext<?>(v21333)
  t1049 = extract<63:56>(v21335)
  t1050 = extract<55:48>(v21335)
  t1051 = extract<47:40>(v21335)
  t1052 = extract<39:32>(v21335)
  t1053 = extract<31:24>(v21334)
  t1054 = extract<23:16>(v21334)
  t1055 = extract<15:8>(v21334)
  t1056 = (v21334 & 0x1)
  t1057 = extract<63:56>(v21424)
  t1058 = extract<55:48>(v21424)
  t1059 = extract<47:40>(v21424)
  t1060 = extract<39:32>(v21424)
  t1061 = extract<31:24>(v21424)
  t1062 = extract<23:16>(v21424)
  t1063 = extract<15:8>(v21424)
  t1064 = (0x1 & v21333)
  t1065 = zext<?>(v22392)
  t1066 = extract<63:56>(v22394)
  t1067 = extract<55:48>(v22394)
  t1068 = extract<47:40>(v22394)
  t1069 = extract<39:32>(v22394)
  t1070 = extract<31:24>(v22393)
  t1071 = extract<23:16>(v22393)
  t1072 = extract<15:8>(v22393)
  t1073 = extract<63:56>(v23168)
  t1074 = extract<55:48>(v23168)
  t1075 = extract<47:40>(v23168)
  t1076 = extract<39:32>(v23168)
  t1077 = extract<31:24>(v23168)
  t1078 = extract<23:16>(v23168)
  t1079 = extract<15:8>(v23168)
  t1080 = extract<31:0>(v23187)
  t1081 = (v23189 & 0x7fffff)
  t1082 = extract<31:24>(v23194)
  t1083 = extract<23:16>(v23194)
  t1084 = extract<15:8>(v23194)
  t1085 = (v23209 & 0x3c63b9)
  t1086 = (v23212 + v23212)
  t1087 = extract<31:0>((v23187 + v23229))
  t1088 = (v23231 & 0x7fffff)
  t1089 = -(v23220)
  t1090 = extract<31:0>((v23187 + v23243))
  t1091 = (v23251 + 0x7c63b9)
  t1092 = (v23254 & 0x7fffff)
  t1093 = extract<31:0>(v23275)
  t1094 = (v23282 & 0x7fffff)
  t1095 = extract<31:24>(v23285)
  t1096 = extract<23:16>(v23285)
  t1097 = extract<15:8>(v23285)
  t1098 = extract<31:0>(v23304)
  t1099 = (v23311 & 0x3e7e47)
  t1100 = (v23234 - 0x7c63b9)
  t1101 = (v23263 - v23234)
  t1102 = extract<31:0>((v23337 + v23275))
  t1103 = extract<31:0>((v23357 + v23359))
  t1104 = (v23361 - v23314)
  t1105 = (v23366 - extract<31:0>(v23354))
  t1106 = (v23361 & 0x7fffff)
  t1107 = (v23375 & 0x7fffff)
  t1108 = extract<63:56>(v23427)
  t1109 = extract<55:48>(v23427)
  t1110 = extract<47:40>(v23427)
  t1111 = extract<39:32>(v23427)
  t1112 = extract<31:24>(v23427)
  t1113 = extract<23:16>(v23427)
  t1114 = extract<15:8>(v23427)
  t1115 = extract<31:0>(v23427)
  t1116 = (v23445 & 0x2d166)
  t1117 = (v23356 & 0x7fffff)
  t1118 = (extract<31:0>(v23470) & extract<31:0>(v23337))
  t1119 = (v23400 - 0x1f3f23)
  t1120 = (extract<31:0>(v23495) | v23472)
  t1121 = (v23408 - v23400)
  t1122 = (v23314 + extract<31:0>(v23354))
  t1123 = -(v23522)
  t1124 = (v23531 & 0x7fffff)
  t1125 = (extract<31:0>(v23554) & extract<31:0>(v23354))
  t1126 = (v23556 | extract<31:0>(v23520))
  t1127 = (v23564 | v23448)
  t1128 = (v23497 + extract<31:0>(v23420))
  t1129 = (v23580 - v23572)
  t1130 = (v23589 + 0x168b3)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ada5a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e537ba: mov rbp, rsp
    rbp = v2770;

    // 0x140e537c4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140e537cc: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140e537d4: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140e537e3: mov rdi, rcx
    rdi = v2798;

    // 0x140e537e6: mov rsi, rcx
    rsi = v2798;

    // 0x140e537e9: sub rdi, r10
    rdi = t1;

    // 0x140e537ec: mov r14, rdi
    r14 = v2804;

    // 0x140e5387a: mov rsi, rdx
    rsi = v2953;

    // 0x140e5387d: imul rsi, r15
    rsi = v2961;

    // 0x140e538aa: imul r8, r13
    r8 = v2994;

    // 0x140e538b8: add rcx, rdx
    rcx = v3038;

    // 0x140e538be: or rax, rbx
    rax = v2831;

    // 0x140e538c9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140e538d4: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140e538e0: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140e538f8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140e53904: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140e53913: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140e53922: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140e53931: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140e53940: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140e5394f: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140e5395e: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140e5396d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140e539b0: mov r9, r11
    r9 = v2796;

    // 0x140e539c7: mov rcx, r14
    rcx = v2812;

    // 0x140e539ca: sub rcx, rsi
    rcx = t2;

    // 0x140e539de: add rcx, rax
    rcx = t3;

    // 0x140e539e5: mov r14, rcx
    r14 = v3356;

    // 0x140e539e8: mov r11, r15
    r11 = v2864;

    // 0x140e539ef: imul r14, r15
    r14 = v3375;

    // 0x140e539f3: mov rax, rdx
    rax = v3314;

    // 0x140e539f6: sub rax, r14
    rax = t4;

    // 0x140e53a00: imul rax, r13
    rax = v3396;

    // 0x140e53a04: sub rcx, r14
    rcx = t5;

    // 0x140e53a07: sub rcx, rax
    rcx = t6;

    // 0x140e53a0a: mov r15, rcx
    r15 = v3427;

    // 0x140e53a17: add rcx, r10
    rcx = t7;

    // 0x140e53a21: add rcx, rsi
    rcx = t8;

    // 0x140e53a2b: add r14, rcx
    r14 = t9;

    // 0x140e53a2e: add r14, rax
    r14 = t10;

    // 0x140e53a42: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2913;

    // 0x140e53a56: mov rcx, rax
    rcx = v3525;

    // 0x140e53a59: imul rcx, r11
    rcx = v3533;

    // 0x140e53a8a: imul rsi, r13
    rsi = v3566;

    // 0x140e53a9c: add rdi, rax
    rdi = v3610;

    // 0x140e53a9f: mov rax, r8
    rax = v3271;

    // 0x140e53aa4: mov r8, qword ptr [rbp - 0x10]
    r8 = v3256;

    // 0x140e53ab5: mov rdx, rax
    rdx = v3641;

    // 0x140e53abb: mov r13, rcx
    r13 = v3647;

    // 0x140e53ad7: sub rax, r10
    rax = t11;

    // 0x140e53ae3: mov rax, rdx
    rax = v3663;

    // 0x140e53b09: mov r15, r13
    r15 = v3667;

    // 0x140e53b4a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3663;

    // 0x140e53b54: mov r11, qword ptr [rbp - 0x10]
    r11 = v3256;

    // 0x140e53b84: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3688;

    // 0x140e53bd0: mov rcx, rsi
    rcx = v4006;

    // 0x140e53be4: mov rdi, rsi
    rdi = v4006;

    // 0x140e53bfe: mov rcx, r8
    rcx = v4002;

    // 0x140e53c20: or rax, rdx
    rax = v4208;

    // 0x140e53c58: mov r13, r11
    r13 = v4322;

    // 0x140e53c6c: or rax, r13
    rax = v4332;

    // 0x140e53cb1: or rax, rcx
    rax = v4437;

    // 0x140e53cbe: mov rdi, rax
    rdi = v4453;

    // 0x140e53cc1: xor rdi, rsi
    rdi = v4460;

    // 0x140e53cc8: mov rcx, rdi
    rcx = v4471;

    // 0x140e53ccf: mov rdx, rdi
    rdx = v4471;

    // 0x140e53cea: mov r8, rax
    r8 = v4453;

    // 0x140e53ced: xor r8, rdi
    r8 = v4511;

    // 0x140e53cf4: mov rcx, r8
    rcx = v4522;

    // 0x140e53cfb: mov rsi, r8
    rsi = v4522;

    // 0x140e53d19: mov r8, rax
    r8 = v4453;

    // 0x140e53d1c: xor r8, rdi
    r8 = v4569;

    // 0x140e53d23: mov rcx, r8
    rcx = v4580;

    // 0x140e53d2a: mov r11, r8
    r11 = v4580;

    // 0x140e53d5a: or rdi, rcx
    rdi = v4611;

    // 0x140e53d6b: xor rax, rdi
    rax = v4661;

    // 0x140e53d72: mov rcx, rax
    rcx = v4670;

    // 0x140e53d79: mov r8, rax
    r8 = v4670;

    // 0x140e53da8: mov rdx, rax
    rdx = v4731;

    // 0x140e53dab: imul rdx, qword ptr [rbp - 8]
    rdx = v3705;

    // 0x140e53db7: mov rax, qword ptr [rbp - 0x18]
    rax = v2812;

    // 0x140e53dbb: sub rax, rdx
    rax = t12;

    // 0x140e53dc2: mov rcx, rax
    rcx = v4768;

    // 0x140e53dc5: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4787;

    // 0x140e53dd1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2794;

    // 0x140e53dd8: add rax, rdx
    rax = t13;

    // 0x140e53ddb: add rax, rcx
    rax = t14;

    // 0x140e53deb: mov r15, qword ptr [rbp - 0x10]
    r15 = v3256;

    // 0x140e53e05: mov r14, qword ptr [rbp - 0x28]
    r14 = v3663;

    // 0x140e53e1e: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3667;

    // 0x140e53eb2: add rax, qword ptr [rbp - 0xd0]
    rax = v4208;

    // 0x140e53eb9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4006;

    // 0x140e53ed2: mov r8, qword ptr [rbp - 0x80]
    r8 = v4149;

    // 0x140e53edd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4002;

    // 0x140e53ef2: mov r11, rdi
    r11 = v5238;

    // 0x140e53f0e: mov r9, r8
    r9 = v5292;

    // 0x140e53f22: or rax, r9
    rax = v5302;

    // 0x140e53f63: or rax, rcx
    rax = v5401;

    // 0x140e53f70: mov r8, rax
    r8 = v5417;

    // 0x140e53f73: xor r8, rdx
    r8 = v5424;

    // 0x140e53f7a: mov rcx, r8
    rcx = v5435;

    // 0x140e53f81: mov rsi, r8
    rsi = v5435;

    // 0x140e53f88: shr rsi, cl
    rsi = v5450;

    // 0x140e53f9c: mov r9, rax
    r9 = v5417;

    // 0x140e53f9f: xor r9, r8
    r9 = v5475;

    // 0x140e53fa6: mov rcx, r9
    rcx = v5486;

    // 0x140e53fad: mov rdx, r9
    rdx = v5486;

    // 0x140e53fcb: mov r9, rax
    r9 = v5417;

    // 0x140e53fce: xor r9, r8
    r9 = v5533;

    // 0x140e53fd5: mov rcx, r9
    rcx = v5544;

    // 0x140e53fdc: mov r10, r9
    r10 = v5544;

    // 0x140e5400c: or r8, rcx
    r8 = v5575;

    // 0x140e5401c: xor rax, r8
    rax = v5625;

    // 0x140e54023: mov rcx, rax
    rcx = v5634;

    // 0x140e5402a: mov r9, rax
    r9 = v5634;

    // 0x140e54058: mov rax, r15
    rax = v5695;

    // 0x140e5405b: imul rax, qword ptr [rbp - 8]
    rax = v3705;

    // 0x140e54067: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4789;

    // 0x140e5406e: sub rax, rdx
    rax = t15;

    // 0x140e54071: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4768;

    // 0x140e54075: sub rcx, rdx
    rcx = t16;

    // 0x140e54078: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2883;

    // 0x140e5407f: imul rax, rbx
    rax = v5718;

    // 0x140e54083: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4814;

    // 0x140e5408a: add rdx, rax
    rdx = t17;

    // 0x140e5408d: sub rcx, rax
    rcx = t18;

    // 0x140e54090: mov r12, qword ptr [rbp - 0x60]
    r12 = v2831;

    // 0x140e540a9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3302;

    // 0x140e540b7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2792;

    // 0x140e540c1: mov rsi, rax
    rsi = v5794;

    // 0x140e540d4: mov r14, qword ptr [rbp - 0x20]
    r14 = v4731;

    // 0x140e540d8: imul rsi, r14
    rsi = v5814;

    // 0x140e540e0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2913;

    // 0x140e540f7: mov r9, rax
    r9 = v5794;

    // 0x140e5410d: imul r10, r15
    r10 = v5869;

    // 0x140e5411e: mov r9, rdx
    r9 = v5840;

    // 0x140e54121: mov r11, qword ptr [rbp - 0x38]
    r11 = v2864;

    // 0x140e54125: imul r9, r11
    r9 = v5899;

    // 0x140e5413b: imul r8, rbx
    r8 = v5915;

    // 0x140e54149: add rcx, rdx
    rcx = v5967;

    // 0x140e5415d: mov rdx, qword ptr [rbp - 8]
    rdx = v3705;

    // 0x140e54161: mov rcx, rdx
    rcx = v6002;

    // 0x140e54164: sub rcx, qword ptr [rbp - 0x98]
    rcx = t19;

    // 0x140e54175: add rcx, rsi
    rcx = t20;

    // 0x140e54178: mov rsi, rdx
    rsi = v6002;

    // 0x140e5417b: sub rsi, qword ptr [rbp - 0x58]
    rsi = t21;

    // 0x140e54189: add rdx, rsi
    rdx = t22;

    // 0x140e5418c: imul rdx, r15
    rdx = v6036;

    // 0x140e54197: add rdx, qword ptr [rbp - 0x50]
    rdx = t23;

    // 0x140e5419b: mov r9, r14
    r9 = v5822;

    // 0x140e5419e: imul rcx, r14
    rcx = v6016;

    // 0x140e541a2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3356;

    // 0x140e541a6: sub r8, rcx
    r8 = t24;

    // 0x140e541a9: sub rdx, rcx
    rdx = t25;

    // 0x140e541ac: add rcx, qword ptr [rbp - 0xa0]
    rcx = t26;

    // 0x140e541b3: mov rsi, r8
    rsi = v6075;

    // 0x140e541b6: imul rsi, r11
    rsi = v6099;

    // 0x140e541ba: sub rdx, rsi
    rdx = t27;

    // 0x140e541bd: sub r8, rsi
    r8 = t28;

    // 0x140e541c0: add rcx, rsi
    rcx = t29;

    // 0x140e541c3: imul rdx, rbx
    rdx = v6105;

    // 0x140e541c7: sub r8, rdx
    r8 = t30;

    // 0x140e541ca: mov r14, r8
    r14 = v6133;

    // 0x140e541cd: add rcx, rdx
    rcx = t31;

    // 0x140e541da: mov r12, qword ptr [rbp - 0x68]
    r12 = v3302;

    // 0x140e541e1: mov rdi, rax
    rdi = v5794;

    // 0x140e541f4: imul rdi, r9
    rdi = v6174;

    // 0x140e541fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2913;

    // 0x140e54226: imul r10, r15
    r10 = v6225;

    // 0x140e54237: mov r9, rsi
    r9 = v6198;

    // 0x140e5423a: imul r9, r11
    r9 = v6255;

    // 0x140e54250: imul rax, rbx
    rax = v6269;

    // 0x140e5425a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2831;

    // 0x140e54262: add rdx, rsi
    rdx = v6321;

    // 0x140e54265: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5989;

    // 0x140e5426c: mov r10, qword ptr [rbp - 0x40]
    r10 = v5766;

    // 0x140e542ad: mov rdi, qword ptr [rbp - 8]
    rdi = v3705;

    // 0x140e542b1: sub rdi, rax
    rdi = t32;

    // 0x140e542be: add rdi, rax
    rdi = t33;

    // 0x140e542c5: mov r15, rsi
    r15 = v6343;

    // 0x140e5432a: mov r11, qword ptr [rbp - 0x40]
    r11 = v5766;

    // 0x140e54335: mov r11, qword ptr [rbp - 0x28]
    r11 = v5989;

    // 0x140e5433d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6349;

    // 0x140e54363: mov rax, qword ptr [rbp - 0x30]
    rax = v6403;

    // 0x140e54387: sete cl
    rcx = t34;

    // 0x140e543ae: mov rax, rdx
    rax = v6716;

    // 0x140e543c0: mov r8, rdx
    r8 = v6716;

    // 0x140e543ec: or r15, rdx
    r15 = v6914;

    // 0x140e54430: mov r8, rax
    r8 = v7037;

    // 0x140e54437: or r15, r8
    r15 = v7047;

    // 0x140e5447c: or r15, rax
    r15 = v7152;

    // 0x140e54489: mov rdx, r15
    rdx = v7159;

    // 0x140e5448c: xor rdx, rax
    rdx = v7166;

    // 0x140e54493: mov rcx, rdx
    rcx = v7177;

    // 0x140e5449a: mov r11, rdx
    r11 = v7177;

    // 0x140e544b5: mov rsi, r15
    rsi = v7159;

    // 0x140e544b8: xor rsi, rdx
    rsi = v7217;

    // 0x140e544bf: mov rcx, rsi
    rcx = v7228;

    // 0x140e544c6: mov rax, rsi
    rax = v7228;

    // 0x140e544cd: shr rax, cl
    rax = v7243;

    // 0x140e544e4: mov rsi, r15
    rsi = v7159;

    // 0x140e544e7: xor rsi, rdx
    rsi = v7275;

    // 0x140e544ee: mov rcx, rsi
    rcx = v7286;

    // 0x140e544f5: mov rdi, rsi
    rdi = v7286;

    // 0x140e54525: or rax, rcx
    rax = v7317;

    // 0x140e54535: xor r15, rax
    r15 = v7367;

    // 0x140e5453c: mov rcx, r15
    rcx = v7376;

    // 0x140e54543: mov rsi, r15
    rsi = v7376;

    // 0x140e54575: mov rax, qword ptr [rbp - 0x10]
    rax = v6450;

    // 0x140e54579: imul rax, rcx
    rax = v7462;

    // 0x140e54581: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6420;

    // 0x140e54585: add rcx, rax
    rcx = t35;

    // 0x140e5458f: mov rax, qword ptr [rbp - 0x18]
    rax = v2812;

    // 0x140e54593: sub rax, rcx
    rax = t36;

    // 0x140e545a0: add rax, rcx
    rax = t37;

    // 0x140e545a3: mov rdx, rax
    rdx = v7512;

    // 0x140e545bf: mov rax, qword ptr [rbp - 8]
    rax = v3705;

    // 0x140e545c3: sub rax, rcx
    rax = t38;

    // 0x140e545d0: add rcx, rax
    rcx = t39;

    // 0x140e545da: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7520;

    // 0x140e545e3: mov r15, qword ptr [rbp - 0x40]
    r15 = v5766;

    // 0x140e54611: mov r10, qword ptr [rbp - 0x28]
    r10 = v5989;

    // 0x140e54623: mov r8, qword ptr [rbp - 0x50]
    r8 = v6349;

    // 0x140e54699: mov rcx, r10
    rcx = v7769;

    // 0x140e546b3: add rdx, qword ptr [rbp - 0x70]
    rdx = v6914;

    // 0x140e546b7: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6712;

    // 0x140e546cc: mov r8, qword ptr [rbp - 0x78]
    r8 = v6859;

    // 0x140e546d6: mov r9, qword ptr [rbp - 0x80]
    r9 = v6716;

    // 0x140e54713: mov rbx, r8
    rbx = v8067;

    // 0x140e5471a: or rdx, rbx
    rdx = v8077;

    // 0x140e5475a: or rdx, rax
    rdx = v8176;

    // 0x140e54767: mov rdi, rdx
    rdi = v8183;

    // 0x140e5476a: xor rdi, rax
    rdi = v8190;

    // 0x140e54771: mov rcx, rdi
    rcx = v8201;

    // 0x140e54778: mov rsi, rdi
    rsi = v8201;

    // 0x140e54793: mov r8, rdx
    r8 = v8183;

    // 0x140e54796: xor r8, rdi
    r8 = v8241;

    // 0x140e5479d: mov rcx, r8
    rcx = v8252;

    // 0x140e547a4: mov rax, r8
    rax = v8252;

    // 0x140e547c2: mov r8, rdx
    r8 = v8183;

    // 0x140e547c5: xor r8, rdi
    r8 = v8299;

    // 0x140e547cc: mov rcx, r8
    rcx = v8310;

    // 0x140e547d3: mov r9, r8
    r9 = v8310;

    // 0x140e54803: or rdi, rcx
    rdi = v8341;

    // 0x140e54814: xor rdx, rdi
    rdx = v8391;

    // 0x140e5481b: mov rcx, rdx
    rcx = v8400;

    // 0x140e54822: mov r8, rdx
    r8 = v8400;

    // 0x140e54850: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7535;

    // 0x140e54857: mov rax, r10
    rax = v8480;

    // 0x140e5485a: sub rax, qword ptr [rbp - 0xd8]
    rax = t40;

    // 0x140e54861: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7565;

    // 0x140e54868: imul rdx, rcx
    rdx = v8492;

    // 0x140e54876: add rsi, rdx
    rsi = t41;

    // 0x140e54879: mov rdi, qword ptr [rbp - 8]
    rdi = v7584;

    // 0x140e5487d: sub rax, rdi
    rax = t42;

    // 0x140e54880: add rsi, rax
    rsi = t43;

    // 0x140e5488d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2794;

    // 0x140e54894: add rdx, r9
    rdx = t44;

    // 0x140e54897: add rdx, qword ptr [rbp - 0x58]
    rdx = t45;

    // 0x140e5489b: mov r11, qword ptr [rbp - 0x18]
    r11 = v7512;

    // 0x140e5489f: sub r11, rdi
    r11 = t46;

    // 0x140e548a2: mov r14, qword ptr [rbp - 0x10]
    r14 = v7464;

    // 0x140e548a6: add r14, rdx
    r14 = t47;

    // 0x140e548a9: add r14, rdi
    r14 = t48;

    // 0x140e548ac: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2883;

    // 0x140e548b3: imul rsi, r13
    rsi = v8518;

    // 0x140e548b7: sub r11, rsi
    r11 = t49;

    // 0x140e548ba: add r14, rsi
    r14 = t50;

    // 0x140e548bd: mov r12, qword ptr [rbp - 0x60]
    r12 = v2831;

    // 0x140e54950: sub rdx, rsi
    rdx = t51;

    // 0x140e54953: imul rdx, qword ptr [rbp - 0x20]
    rdx = v8847;

    // 0x140e54958: mov rax, r9
    rax = v8528;

    // 0x140e5495b: sub rax, rsi
    rax = t52;

    // 0x140e5495e: add rax, r10
    rax = t53;

    // 0x140e5496b: add rdi, rax
    rdi = t54;

    // 0x140e5496e: imul rdi, rcx
    rdi = v8879;

    // 0x140e54979: mov rcx, r9
    rcx = v8891;

    // 0x140e5497f: add rsi, rdx
    rsi = t55;

    // 0x140e54982: sub rcx, rdx
    rcx = t56;

    // 0x140e54985: sub rdi, rdx
    rdi = t57;

    // 0x140e54988: mov rax, rcx
    rax = v8911;

    // 0x140e5498b: imul rax, qword ptr [rbp - 0x38]
    rax = v8927;

    // 0x140e54990: add rsi, rax
    rsi = t58;

    // 0x140e54993: sub rdi, rax
    rdi = t59;

    // 0x140e54996: sub rcx, rax
    rcx = t60;

    // 0x140e54999: imul rdi, r13
    rdi = v8941;

    // 0x140e5499d: add rsi, rdi
    rsi = t61;

    // 0x140e549a0: sub rcx, rdi
    rcx = t62;

    // 0x140e549a7: mov al, byte ptr [rcx + rsi]
    rax = t63;

    // 0x140e549aa: mov ebx, eax
    rbx = t64;

    // 0x140e549ac: shr bl, 3
    rbx = t65;

    // 0x140e549af: mov edx, ebx
    rdx = t66;

    // 0x140e549b1: and dl, 2
    rdx = t67;

    // 0x140e549b4: add bl, 2
    rbx = t68;

    // 0x140e549b7: mov edi, ebx
    rdi = t69;

    // 0x140e549b9: sub bl, dl
    rbx = t68;

    // 0x140e549bb: mov r8d, ebx
    r8 = t70;

    // 0x140e549be: shl bl, 3
    rbx = t71;

    // 0x140e549c1: mov edx, eax
    rdx = t72;

    // 0x140e549c3: and dl, 7
    rdx = t73;

    // 0x140e549c6: or dl, bl
    rdx = t74;

    // 0x140e549c8: and dil, 7
    rdi = t75;

    // 0x140e549cc: and r8b, 7
    r8 = t76;

    // 0x140e549d0: mov ebx, eax
    rbx = t77;

    // 0x140e549d2: shr bl, 6
    rbx = t78;

    // 0x140e549d9: adc bl, 0
    rbx = t78;

    // 0x140e549df: sbb bl, 0
    rbx = t78;

    // 0x140e549e2: shl bl, 6
    rbx = t78;

    // 0x140e549e5: and dl, 0x3f
    rdx = t74;

    // 0x140e549e8: or dl, bl
    rdx = t74;

    // 0x140e549ea: mov ebx, eax
    rbx = t79;

    // 0x140e549ec: and bl, 0x10
    rbx = t80;

    // 0x140e549ef: lea edi, [rax + 0x10]
    rdi = t81;

    // 0x140e549f2: mov r8d, edi
    r8 = t81;

    // 0x140e549f5: and r8b, 0x1f
    r8 = t82;

    // 0x140e549f9: add bl, dil
    rbx = t83;

    // 0x140e549fc: and bl, 0x1f
    rbx = t84;

    // 0x140e549ff: shr al, 5
    rax = t63;

    // 0x140e54a02: and dil, 0x10
    rdi = t85;

    // 0x140e54a0a: adc al, 0
    rax = t86;

    // 0x140e54a0f: sbb al, 0
    rax = t86;

    // 0x140e54a11: shl al, 5
    rax = t87;

    // 0x140e54a14: or al, bl
    rax = t88;

    // 0x140e54a16: sub al, dl
    rax = t89;

    // 0x140e54a18: mul r13b
    rax = t90;

    // 0x140e54a1b: add al, dl
    rax = t91;

    // 0x140e54a2a: mov r14, qword ptr [rbp - 0x68]
    r14 = v3302;

    // 0x140e54a66: mov r15, qword ptr [rbp - 0xc0]
    r15 = v2792;

    // 0x140e54a71: mov rax, rcx
    rax = v9293;

    // 0x140e54a74: mov rbx, r9
    rbx = v8891;

    // 0x140e54b33: mov rax, r12
    rax = v8596;

    // 0x140e54b3e: mov r10, rbx
    r10 = v9299;

    // 0x140e54b41: mov r12, qword ptr [rdx + rbx]
    r12 = v9279;

    // 0x140e54b45: mov rdx, qword ptr [rsi + rbx]
    rdx = v9279;

    // 0x140e54b51: mov rdx, qword ptr [rdi + rbx]
    rdx = v9279;

    // 0x140e54b5d: mov rdx, qword ptr [r8 + rbx]
    rdx = v9279;

    // 0x140e54b69: mov rdx, qword ptr [r9 + rbx]
    rdx = v9279;

    // 0x140e54b78: mov rbx, rax
    rbx = v9494;

    // 0x140e54b7b: mov rax, qword ptr [r11 + r10]
    rax = v9279;

    // 0x140e54b90: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3165;

    // 0x140e54b9a: mov rdx, r10
    rdx = v9602;

    // 0x140e54bb9: imul rsi, rdi
    rsi = v9622;

    // 0x140e54bed: add rax, r8
    rax = v9704;

    // 0x140e54c1d: imul rsi, rdi
    rsi = v9743;

    // 0x140e54c34: mov r10, r9
    r10 = v9600;

    // 0x140e54c41: add rdx, rcx
    rdx = v9808;

    // 0x140e54c51: mov r9, qword ptr [rbp - 0x48]
    r9 = v2913;

    // 0x140e54c65: imul rcx, rdi
    rcx = v9849;

    // 0x140e54c7c: mov rdi, r14
    rdi = v9249;

    // 0x140e54c9d: mov r13, qword ptr [rbp - 0x30]
    r13 = v6712;

    // 0x140e54ca1: mov r10, r13
    r10 = v9919;

    // 0x140e54ca4: xor r10, r9
    r10 = v9917;

    // 0x140e54cab: mov rcx, r10
    rcx = v9930;

    // 0x140e54cb2: mov r8, r10
    r8 = v9930;

    // 0x140e54cc9: mov r11, r13
    r11 = v9919;

    // 0x140e54ccc: xor r11, r10
    r11 = v9966;

    // 0x140e54cd3: mov rcx, r11
    rcx = v9977;

    // 0x140e54cda: mov rbx, r11
    rbx = v9977;

    // 0x140e54cef: mov r14, rbx
    r14 = v10017;

    // 0x140e54cfc: mov r10, r13
    r10 = v9919;

    // 0x140e54cff: xor r10, r9
    r10 = v10023;

    // 0x140e54d06: mov rcx, r10
    rcx = v10034;

    // 0x140e54d0d: mov r11, r10
    r11 = v10034;

    // 0x140e54d14: shr r11, cl
    r11 = v10049;

    // 0x140e54d38: mov r11, r13
    r11 = v9919;

    // 0x140e54d3b: xor r11, r9
    r11 = v10090;

    // 0x140e54d42: mov rcx, r11
    rcx = v10101;

    // 0x140e54d49: mov rbx, r11
    rbx = v10101;

    // 0x140e54dbf: mov r11, r13
    r11 = v9919;

    // 0x140e54dc2: xor r11, r10
    r11 = v10261;

    // 0x140e54dc9: mov rcx, r11
    rcx = v10272;

    // 0x140e54dd0: mov r15, r11
    r15 = v10272;

    // 0x140e54e0a: mov r14, qword ptr [rbp - 0x100]
    r14 = v3191;

    // 0x140e54e11: mov r10, r14
    r10 = v10353;

    // 0x140e54e14: xor r10, r8
    r10 = v10351;

    // 0x140e54e1b: mov rcx, r10
    rcx = v10364;

    // 0x140e54e22: mov r11, r10
    r11 = v10364;

    // 0x140e54e36: mov r15, r14
    r15 = v10353;

    // 0x140e54e39: xor r15, rbx
    r15 = v10393;

    // 0x140e54e40: mov rcx, r15
    rcx = v10404;

    // 0x140e54e47: mov r12, r15
    r12 = v10404;

    // 0x140e54e79: mov rbx, r14
    rbx = v10353;

    // 0x140e54e7c: xor rbx, r10
    rbx = v10471;

    // 0x140e54e83: mov rcx, rbx
    rcx = v10482;

    // 0x140e54e8a: mov r15, rbx
    r15 = v10482;

    // 0x140e54eaf: mov r12, qword ptr [rbp - 0x68]
    r12 = v3302;

    // 0x140e54eb6: mov r10, qword ptr [rbp - 0x38]
    r10 = v2864;

    // 0x140e54ecb: sub r15, r9
    r15 = v10566;

    // 0x140e54ece: imul r15, rdi
    r15 = v10568;

    // 0x140e54edf: mov rax, qword ptr [rcx + rax]
    rax = v9279;

    // 0x140e54ef1: mov rax, qword ptr [rax + rdx]
    rax = v9279;

    // 0x140e54f09: mov r8, r14
    r8 = v10353;

    // 0x140e54f0c: xor r8, rdx
    r8 = v10619;

    // 0x140e54f13: mov rcx, r8
    rcx = v10630;

    // 0x140e54f1a: mov rbx, r8
    rbx = v10630;

    // 0x140e54f2e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9898;

    // 0x140e54f3d: mov rcx, r10
    rcx = v10546;

    // 0x140e54f5f: mov rdi, rdx
    rdi = v10717;

    // 0x140e54f70: mov rdx, r14
    rdx = v10353;

    // 0x140e54f73: xor rdx, rax
    rdx = v10737;

    // 0x140e54f7a: mov rcx, rdx
    rcx = v10748;

    // 0x140e54f81: mov rsi, rdx
    rsi = v10748;

    // 0x140e54f99: add r15, r9
    r15 = v10576;

    // 0x140e54f9c: mov rax, rsi
    rax = v10788;

    // 0x140e54fb9: mov rsi, r13
    rsi = v9919;

    // 0x140e54fbc: xor rsi, rax
    rsi = v10834;

    // 0x140e54fc3: mov rcx, rsi
    rcx = v10845;

    // 0x140e54fca: mov rdx, rsi
    rdx = v10845;

    // 0x140e54fd8: add r10, r15
    r10 = v10806;

    // 0x140e54fec: mov rdi, r13
    rdi = v9919;

    // 0x140e54fef: xor rdi, rsi
    rdi = v10897;

    // 0x140e54ff6: mov rcx, rdi
    rcx = v10908;

    // 0x140e54ffd: mov rax, rdi
    rax = v10908;

    // 0x140e5501b: mov rdi, r13
    rdi = v9919;

    // 0x140e5501e: xor rdi, rsi
    rdi = v10955;

    // 0x140e55025: mov rcx, rdi
    rcx = v10966;

    // 0x140e5502c: mov r9, rdi
    r9 = v10966;

    // 0x140e5505d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2883;

    // 0x140e5507c: imul rbx, rsi
    rbx = v11044;

    // 0x140e55093: mov rdi, r13
    rdi = v9919;

    // 0x140e55096: xor rdi, rsi
    rdi = v11085;

    // 0x140e5509d: mov rcx, rdi
    rcx = v11096;

    // 0x140e550a4: mov r9, rdi
    r9 = v11096;

    // 0x140e550d3: mov r14, rsi
    r14 = v11159;

    // 0x140e550e4: xor r13, rsi
    r13 = v11179;

    // 0x140e550eb: mov rcx, r13
    rcx = v11188;

    // 0x140e550f2: mov rdx, r13
    rdx = v11188;

    // 0x140e55116: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3100;

    // 0x140e5511d: mov rdi, r8
    rdi = v11253;

    // 0x140e55120: xor rdi, rsi
    rdi = t92;

    // 0x140e55123: imul rdi, rsi
    rdi = t93;

    // 0x140e55127: mov rcx, rdi
    rcx = v11264;

    // 0x140e5512a: shr rcx, 0x3c
    rcx = t94;

    // 0x140e5512e: mov rax, rdi
    rax = v11264;

    // 0x140e55131: shr rax, 0x20
    rax = t95;

    // 0x140e55135: shr rax, cl
    rax = t96;

    // 0x140e55145: xor rax, rdi
    rax = t97;

    // 0x140e55148: imul rax, rsi
    rax = t98;

    // 0x140e55156: mov rdi, r8
    rdi = v11253;

    // 0x140e55159: xor rdi, rdx
    rdi = t99;

    // 0x140e5515c: imul rdi, rdx
    rdi = t100;

    // 0x140e55160: mov rcx, rdi
    rcx = v11325;

    // 0x140e55163: shr rcx, 0x3c
    rcx = t101;

    // 0x140e55167: mov rsi, rdi
    rsi = v11325;

    // 0x140e5516a: shr rsi, 0x20
    rsi = t102;

    // 0x140e5516e: shr rsi, cl
    rsi = t103;

    // 0x140e55171: xor rsi, rdi
    rsi = t104;

    // 0x140e55174: imul rsi, rdx
    rsi = t105;

    // 0x140e55178: xor rax, rsi
    rax = t106;

    // 0x140e55185: mov rdi, r8
    rdi = v11253;

    // 0x140e55188: xor rdi, rdx
    rdi = t107;

    // 0x140e5518b: imul rdi, rdx
    rdi = t108;

    // 0x140e5518f: mov rcx, rdi
    rcx = v11383;

    // 0x140e55192: shr rcx, 0x3c
    rcx = t109;

    // 0x140e55196: mov r11, rdi
    r11 = v11383;

    // 0x140e55199: shr r11, 0x20
    r11 = t110;

    // 0x140e5519d: shr r11, cl
    r11 = t111;

    // 0x140e551aa: xor rcx, rax
    rcx = t112;

    // 0x140e551ad: xor r11, rdi
    r11 = t113;

    // 0x140e551b0: imul r11, rdx
    r11 = t114;

    // 0x140e551b4: xor r11, rsi
    r11 = t115;

    // 0x140e551c1: xor r9, r11
    r9 = t116;

    // 0x140e551c4: or r9, rcx
    r9 = t117;

    // 0x140e551d1: mov rdx, r8
    rdx = v11253;

    // 0x140e551d4: xor rdx, rax
    rdx = t118;

    // 0x140e551d7: imul rdx, rax
    rdx = t119;

    // 0x140e551db: mov rcx, rdx
    rcx = v11466;

    // 0x140e551de: shr rcx, 0x3c
    rcx = t120;

    // 0x140e551e2: mov rdi, rdx
    rdi = v11466;

    // 0x140e551e5: shr rdi, 0x20
    rdi = t121;

    // 0x140e551e9: shr rdi, cl
    rdi = t122;

    // 0x140e551ec: xor rdi, rdx
    rdi = t123;

    // 0x140e551ef: imul rdi, rax
    rdi = t124;

    // 0x140e551f3: xor rdi, rsi
    rdi = t125;

    // 0x140e55200: xor rcx, rdi
    rcx = t126;

    // 0x140e55207: lea rax, [rbx + r13]
    rax = v11065;

    // 0x140e5520e: mov r11, qword ptr [rbp - 0x60]
    r11 = v2831;

    // 0x140e55215: mov r15, r12
    r15 = v10542;

    // 0x140e55237: add rax, rdx
    rax = v11559;

    // 0x140e5523a: or rcx, r9
    rcx = t127;

    // 0x140e55242: sete cl
    rcx = t128;

    // 0x140e55248: mov r11, rcx
    r11 = v11592;

    // 0x140e55255: mov r9, r8
    r9 = v11253;

    // 0x140e55258: xor r9, rdi
    r9 = t129;

    // 0x140e5525b: imul r9, rdi
    r9 = t130;

    // 0x140e5525f: mov rcx, r9
    rcx = v11612;

    // 0x140e55262: shr rcx, 0x3c
    rcx = t131;

    // 0x140e55266: mov r12, r9
    r12 = v11612;

    // 0x140e55269: shr r12, 0x20
    r12 = t132;

    // 0x140e5526d: shr r12, cl
    r12 = t133;

    // 0x140e55270: xor r12, r9
    r12 = t134;

    // 0x140e55273: imul r12, rdi
    r12 = t135;

    // 0x140e55277: xor r12, rsi
    r12 = t136;

    // 0x140e5527e: mov rcx, r12
    rcx = v11652;

    // 0x140e55281: sub rcx, r10
    rcx = t137;

    // 0x140e55284: sub rcx, rbx
    rcx = t138;

    // 0x140e55287: sub rcx, r13
    rcx = v11680;

    // 0x140e5528a: sub rcx, rdx
    rcx = v11688;

    // 0x140e55297: add rdx, rcx
    rdx = t139;

    // 0x140e552a5: add rdx, rax
    rdx = v11573;

    // 0x140e552a8: mov rdi, rdx
    rdi = v11729;

    // 0x140e552af: mov rbx, r15
    rbx = v11540;

    // 0x140e552bc: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11052;

    // 0x140e552cc: mov r12, qword ptr [rbp - 0x70]
    r12 = v10589;

    // 0x140e552d0: mov rax, r12
    rax = v11791;

    // 0x140e552d6: sub r8, rax
    r8 = t140;

    // 0x140e552e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11159;

    // 0x140e552e5: or rcx, qword ptr [rbp - 0x48]
    rcx = v10717;

    // 0x140e552f0: or r13, rcx
    r13 = v11812;

    // 0x140e552f3: mov r10, r14
    r10 = v11567;

    // 0x140e552f6: or r10, r11
    r10 = v11599;

    // 0x140e552f9: mov rcx, r13
    rcx = v11839;

    // 0x140e552fc: or rcx, r10
    rcx = v11855;

    // 0x140e552ff: imul r8, rcx
    r8 = v11802;

    // 0x140e55303: mov r14, rcx
    r14 = v11857;

    // 0x140e55306: add r8, rax
    r8 = t141;

    // 0x140e55309: mov r15, qword ptr [rbp - 0x120]
    r15 = v2673;

    // 0x140e55317: mov r11, qword ptr [rbp - 0x128]
    r11 = v3152;

    // 0x140e5531e: mov eax, r11d
    rax = t142;

    // 0x140e55321: and eax, 0x418a83f6
    rax = t143;

    // 0x140e55326: add eax, eax
    rax = t144;

    // 0x140e55332: lea r8, [r11 + rdi]
    r8 = t145;

    // 0x140e55336: mov r9, r8
    r9 = v11926;

    // 0x140e55339: sub r8, rax
    r8 = t146;

    // 0x140e55346: and r9, rcx
    r9 = t147;

    // 0x140e55349: mov rdx, r11
    rdx = v11902;

    // 0x140e5534c: shr rdx, 0x22
    rdx = t148;

    // 0x140e55350: mov rax, r11
    rax = v11902;

    // 0x140e55353: shr rax, 0x21
    rax = t149;

    // 0x140e55357: and eax, 0x2709d22d
    rax = t150;

    // 0x140e5535f: adc edx, 0
    rdx = t151;

    // 0x140e55362: and r8, rcx
    r8 = t152;

    // 0x140e55368: sbb edx, eax
    rdx = t153;

    // 0x140e5536a: add edx, 0x1384e916
    rdx = t154;

    // 0x140e55370: shl rdx, 0x22
    rdx = t155;

    // 0x140e55374: or rdx, r8
    rdx = t156;

    // 0x140e55377: mov rax, qword ptr [rbp - 0x130]
    rax = v3113;

    // 0x140e5537e: sub rax, rdx
    rax = t157;

    // 0x140e55388: imul rax, r14
    rax = v12039;

    // 0x140e5538c: add rax, rdx
    rax = t158;

    // 0x140e55393: mov rax, qword ptr [rbp - 0x138]
    rax = v3126;

    // 0x140e5539a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9559;

    // 0x140e553a8: add rsi, rax
    rsi = v12081;

    // 0x140e553af: mov rax, r12
    rax = v11791;

    // 0x140e553b2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3139;

    // 0x140e553b9: sub rax, rdi
    rax = t159;

    // 0x140e553c0: add rax, rdi
    rax = v12118;

    // 0x140e553c7: mov rax, r11
    rax = v11902;

    // 0x140e553ca: sub rax, rdx
    rax = t160;

    // 0x140e553cd: imul rax, r13
    rax = v12153;

    // 0x140e553d1: add rax, rdx
    rax = t161;

    // 0x140e553d4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9542;

    // 0x140e553d8: sub rdx, rax
    rdx = t162;

    // 0x140e553df: add rdx, rax
    rdx = v12165;

    // 0x140e553e9: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x140e55402: add rdx, rax
    rdx = v12206;

    // 0x140e5540c: mov rax, r12
    rax = v11791;

    // 0x140e55420: mov rdx, r12
    rdx = v11791;

    // 0x140e5542d: mov rax, qword ptr [rbp - 0x148]
    rax = v3178;

    // 0x140e55434: sub rax, rdx
    rax = t163;

    // 0x140e55437: imul rax, r14
    rax = v12298;

    // 0x140e5543b: add rax, rdx
    rax = t164;

    // 0x140e5545f: mov r9, qword ptr [rbp - 0x100]
    r9 = v3191;

    // 0x140e55466: lea rdi, [rdx + r9]
    rdi = v12340;

    // 0x140e5546a: imul rdi, r13
    rdi = v12350;

    // 0x140e5547c: add r8, rdx
    r8 = v12340;

    // 0x140e55496: add rax, r8
    rax = v12396;

    // 0x140e554a0: mov rax, qword ptr [rbp - 0x150]
    rax = v3204;

    // 0x140e554a7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9578;

    // 0x140e554ab: sub rdx, rax
    rdx = t165;

    // 0x140e554b2: add rdx, rax
    rdx = v12419;

    // 0x140e554bc: mov rax, qword ptr [rbp - 0x158]
    rax = v3217;

    // 0x140e554c3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9508;

    // 0x140e554c7: sub rdx, rax
    rdx = t166;

    // 0x140e554ce: add rdx, rax
    rdx = v12454;

    // 0x140e554d8: mov r9, qword ptr [rbp - 0x88]
    r9 = v10179;

    // 0x140e554df: add r9, qword ptr [rbp - 0xe8]
    r9 = t167;

    // 0x140e554f7: mov rcx, qword ptr [rbp - 8]
    rcx = v10333;

    // 0x140e554ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10788;

    // 0x140e55503: sub rdx, r8
    rdx = v12515;

    // 0x140e55513: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10717;

    // 0x140e55533: add rsi, rbx
    rsi = v12547;

    // 0x140e55536: mov rax, qword ptr [rbp - 0x80]
    rax = v10548;

    // 0x140e5553a: imul rsi, rax
    rsi = v12549;

    // 0x140e55552: add r8, qword ptr [rbp - 0xf0]
    r8 = v3087;

    // 0x140e55559: lea r14, [r8 + r11]
    r14 = v12585;

    // 0x140e5556a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11052;

    // 0x140e5556e: imul rdx, rdi
    rdx = v12597;

    // 0x140e55572: sub rbx, r13
    rbx = v12563;

    // 0x140e55582: imul r12, rdi
    r12 = v12621;

    // 0x140e55586: or rdi, rax
    rdi = v12605;

    // 0x140e55589: or rdi, rcx
    rdi = v12633;

    // 0x140e5558c: or rdi, qword ptr [rbp - 0xb8]
    rdi = v12640;

    // 0x140e55593: imul rdi, r9
    rdi = v12491;

    // 0x140e55597: mov rax, qword ptr [rbp - 0x20]
    rax = v10198;

    // 0x140e5559b: sub rax, rdi
    rax = t168;

    // 0x140e5559e: add rdi, qword ptr [rbp - 0x58]
    rdi = t169;

    // 0x140e555ac: add r9, rdi
    r9 = t170;

    // 0x140e555b3: add r9, rax
    r9 = v12678;

    // 0x140e555bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3230;

    // 0x140e555c4: mov r9, qword ptr [rbp - 0x10]
    r9 = v9525;

    // 0x140e555c8: sub r9, rdi
    r9 = t171;

    // 0x140e555cf: add r9, rdi
    r9 = v12709;

    // 0x140e555d9: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3243;

    // 0x140e555e0: mov rax, qword ptr [rbp - 0x90]
    rax = v10604;

    // 0x140e555e7: sub rdi, rax
    rdi = t172;

    // 0x140e555ea: imul rdi, qword ptr [rbp - 0xe0]
    rdi = v12748;

    // 0x140e555f2: add rdi, rax
    rdi = t173;

    // 0x140e555ff: sub rax, r11
    rax = v12779;

    // 0x140e55626: add rdi, rcx
    rdi = v12823;

    // 0x140e5563e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3087;

    // 0x140e55666: add rcx, rdx
    rcx = v12889;

    // 0x140e5567a: add rcx, qword ptr [rbp - 0x60]
    rcx = t174;

    // 0x140e55686: mov rax, qword ptr [rbp - 0xf8]
    rax = v3165;

    // 0x140e55690: add rdi, rcx
    rdi = v12932;

    // 0x140e556d3: sub rbx, rdi
    rbx = v12977;

    // 0x140e556e7: add rcx, rax
    rcx = v12930;

    // 0x140e556ed: add rcx, r13
    rcx = v13029;

    // 0x140e556f3: add rcx, rdi
    rcx = v13045;

    // 0x140e556f6: add rcx, r8
    rcx = v13053;

    // 0x140e55700: mov r12, r15
    r12 = v11878;

    // 0x140e5570a: pop rbp
    rbp = v2057;

    // 0x141427c03: mov rbp, rsp
    rbp = v13100;

    // 0x141427c06: sub rsp, 0x190
    rsp = 0x7fff001feca0;

    // 0x141427c0d: mov r8, qword ptr [r12 + 0x150]
    r8 = v12690;

    // 0x141427c15: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v12897;

    // 0x141427c24: mov rdx, rcx
    rdx = v13126;

    // 0x141427c27: mov rdi, rcx
    rdi = v13126;

    // 0x141427c2a: sub rdx, r8
    rdx = t175;

    // 0x141427c2d: mov r9, rdx
    r9 = v13132;

    // 0x141427c5c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v12132;

    // 0x141427c68: mov rcx, r10
    rcx = v13185;

    // 0x141427c6b: imul rcx, rdx
    rcx = v13132;

    // 0x141427c88: lea rax, [rcx + r8]
    rax = t176;

    // 0x141427c8c: sub rsi, r8
    rsi = t177;

    // 0x141427c93: sub rsi, rcx
    rsi = t178;

    // 0x141427c9a: mov r13, rdx
    r13 = v13223;

    // 0x141427ca1: add rax, rsi
    rax = v13236;

    // 0x141427cba: mov rax, r9
    rax = v13140;

    // 0x141427cbd: mov r15, r9
    r15 = v13140;

    // 0x141427cc4: sub rax, rcx
    rax = t179;

    // 0x141427cc7: sub rax, rsi
    rax = v13335;

    // 0x141427cd7: mov r11, qword ptr [r12 + 0xa8]
    r11 = v12218;

    // 0x141427cf9: mov rdi, rcx
    rdi = v13391;

    // 0x141427d00: imul rdi, r10
    rdi = v13399;

    // 0x141427d38: sub rcx, r9
    rcx = v13451;

    // 0x141427d3b: add rsi, r9
    rsi = v13478;

    // 0x141427d46: add rsi, rcx
    rsi = v13498;

    // 0x141427d5a: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x141427d62: add rdi, rcx
    rdi = t180;

    // 0x141427d88: mov r13, r15
    r13 = v13322;

    // 0x141427d8b: sub r13, r11
    r13 = t181;

    // 0x141427d9f: add r13, rdx
    r13 = t182;

    // 0x141427da2: mov r15, r13
    r15 = v13615;

    // 0x141427da9: imul r15, r10
    r15 = v13623;

    // 0x141427db2: mov r10, qword ptr [rbp - 0x98]
    r10 = v13187;

    // 0x141427db9: mov ecx, r10d
    rcx = t183;

    // 0x141427dbc: and ecx, ebx
    rcx = t184;

    // 0x141427dbe: lea edx, [r10 + 4]
    rdx = t185;

    // 0x141427dc2: and edx, ebx
    rdx = t186;

    // 0x141427dc4: mov r8, r10
    r8 = v13642;

    // 0x141427dc7: shr r8, 0x18
    r8 = t187;

    // 0x141427dd2: mov edi, r8d
    rdi = t188;

    // 0x141427dd5: and edi, ebx
    rdi = t189;

    // 0x141427ddf: mov ecx, r8d
    rcx = t190;

    // 0x141427de2: adc ecx, 0
    rcx = t191;

    // 0x141427de5: mov ebx, ecx
    rbx = t191;

    // 0x141427de7: shl rcx, 0x18
    rcx = t192;

    // 0x141427deb: or rdx, rcx
    rdx = t193;

    // 0x141427dee: and ebx, r9d
    rbx = t194;

    // 0x141427df1: shr r10, 0x30
    r10 = t195;

    // 0x141427dfe: mov rcx, qword ptr [r12]
    rcx = v11737;

    // 0x141427e09: mov rcx, qword ptr [r12 + 8]
    rcx = v11870;

    // 0x141427e15: mov rcx, qword ptr [r12 + 0x30]
    rcx = v12062;

    // 0x141427e21: mov rcx, qword ptr [r12 + 0x88]
    rcx = v12187;

    // 0x141427e30: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141427e3f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v12400;

    // 0x141427e4e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v12435;

    // 0x141427e5d: mov rcx, qword ptr [r12 + 0x120]
    rcx = v12470;

    // 0x141427e6c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v12725;

    // 0x141427e7b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12760;

    // 0x141427e8a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13282;

    // 0x141427e9e: mov eax, r10d
    rax = t196;

    // 0x141427ea1: adc ax, 0
    rax = t197;

    // 0x141427ea5: movzx eax, ax
    rax = t198;

    // 0x141427ea8: shl rax, 0x30
    rax = t199;

    // 0x141427eb6: and rdx, rcx
    rdx = t200;

    // 0x141427eb9: or rdx, rax
    rdx = t201;

    // 0x141427ec0: mov r9, qword ptr [rbp - 0x108]
    r9 = v13122;

    // 0x141427ec7: lea rax, [r11 + r9]
    rax = t202;

    // 0x141427ecb: sub rdx, rax
    rdx = t203;

    // 0x141427ed8: add rcx, rax
    rcx = t204;

    // 0x141427eec: add rdx, rax
    rdx = t205;

    // 0x141427ef6: mov rax, rdx
    rax = v13991;

    // 0x141427ef9: mov rdx, r15
    rdx = v13636;

    // 0x141427efc: sub rax, r15
    rax = t206;

    // 0x141427eff: mov r11, qword ptr [rbp - 0x80]
    r11 = v13223;

    // 0x141427f07: mov r15, r13
    r15 = v13615;

    // 0x141427f0a: sub r15, rdx
    r15 = t207;

    // 0x141427f0d: sub r15, rax
    r15 = v14030;

    // 0x141427f10: add rdx, rcx
    rdx = t208;

    // 0x141427f13: add rdx, rax
    rdx = v14046;

    // 0x141427f2b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13362;

    // 0x141427f42: mov rcx, rax
    rcx = v14105;

    // 0x141427f45: imul rcx, qword ptr [rbp - 0x28]
    rcx = v14113;

    // 0x141427f7b: sub rax, rsi
    rax = v14154;

    // 0x141427f7e: add r8, rsi
    r8 = v14170;

    // 0x141427f81: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13318;

    // 0x141427f89: add r8, rax
    r8 = v14190;

    // 0x141427f8c: mov r13, rdi
    r13 = v13905;

    // 0x141427fbb: sub rcx, r9
    rcx = t209;

    // 0x141427fc8: mov rax, rdi
    rax = v13905;

    // 0x141428033: mov rdx, qword ptr [rbp - 8]
    rdx = v13905;

    // 0x14142803e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13901;

    // 0x14142806f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14054;

    // 0x1414280cd: mov r11, rdx
    r11 = v14681;

    // 0x1414280ea: mov rcx, r9
    rcx = v14575;

    // 0x141428112: or rax, rdi
    rax = v14788;

    // 0x141428147: mov r10, r9
    r10 = v14900;

    // 0x14142815b: or rax, r10
    rax = v14910;

    // 0x1414281a0: or rax, rcx
    rax = v15015;

    // 0x1414281ad: mov rdi, rax
    rdi = v15031;

    // 0x1414281b0: xor rdi, rdx
    rdi = v15038;

    // 0x1414281b7: mov rcx, rdi
    rcx = v15049;

    // 0x1414281be: mov rsi, rdi
    rsi = v15049;

    // 0x1414281d9: mov r8, rax
    r8 = v15031;

    // 0x1414281dc: xor r8, rdi
    r8 = v15089;

    // 0x1414281e3: mov rcx, r8
    rcx = v15100;

    // 0x1414281ea: mov rdx, r8
    rdx = v15100;

    // 0x141428208: mov r8, rax
    r8 = v15031;

    // 0x14142820b: xor r8, rdi
    r8 = v15147;

    // 0x141428212: mov rcx, r8
    rcx = v15158;

    // 0x141428219: mov r9, r8
    r9 = v15158;

    // 0x141428249: or rdi, rcx
    rdi = v15189;

    // 0x14142825a: xor rax, rdi
    rax = v15239;

    // 0x141428261: mov rcx, rax
    rcx = v15248;

    // 0x141428268: mov r8, rax
    r8 = v15248;

    // 0x141428297: imul rax, qword ptr [rbp - 0x18]
    rax = v14276;

    // 0x14142829c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13140;

    // 0x1414282a0: sub rsi, rax
    rsi = t210;

    // 0x1414282aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13238;

    // 0x1414282ae: sub rdx, rax
    rdx = t211;

    // 0x1414282b1: mov rcx, qword ptr [rbp - 0x108]
    rcx = v13122;

    // 0x1414282b8: add rax, rcx
    rax = t212;

    // 0x1414282bb: imul rsi, qword ptr [rbp - 0x28]
    rsi = v15333;

    // 0x1414282c7: add rax, rsi
    rax = t213;

    // 0x1414282d1: sub rdx, rsi
    rdx = t214;

    // 0x1414282df: sub rax, qword ptr [rbp - 0x98]
    rax = t215;

    // 0x1414282ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13901;

    // 0x14142830e: mov rbx, qword ptr [rbp - 8]
    rbx = v13905;

    // 0x141428319: mov r15, rcx
    r15 = v15448;

    // 0x141428325: mov r9, qword ptr [rbp - 0x10]
    r9 = v14216;

    // 0x1414283fa: mov rax, qword ptr [rbp - 8]
    rax = v13905;

    // 0x141428405: mov r13, qword ptr [rbp - 0x40]
    r13 = v13901;

    // 0x14142840d: mov rax, qword ptr [rbp - 0x10]
    rax = v14216;

    // 0x14142845e: mov rdx, r13
    rdx = v15882;

    // 0x141428477: add rsi, qword ptr [rbp - 0x160]
    rsi = v14788;

    // 0x14142847e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v14575;

    // 0x141428498: mov r10, qword ptr [rbp - 0x60]
    r10 = v14727;

    // 0x1414284a5: mov r11, qword ptr [rbp - 0x120]
    r11 = v14579;

    // 0x1414284ba: mov r12, qword ptr [rbp - 0x128]
    r12 = v14681;

    // 0x1414284f4: or rsi, rax
    rsi = v16226;

    // 0x14142854c: mov r13, r12
    r13 = v16372;

    // 0x141428560: or rsi, r13
    rsi = v16382;

    // 0x1414285a5: or rsi, rax
    rsi = v16506;

    // 0x1414285b2: mov rdi, rsi
    rdi = v16522;

    // 0x1414285b5: xor rdi, rax
    rdi = v16529;

    // 0x1414285bc: mov rcx, rdi
    rcx = v16540;

    // 0x1414285c3: mov rdx, rdi
    rdx = v16540;

    // 0x1414285de: mov r8, rsi
    r8 = v16522;

    // 0x1414285e1: xor r8, rdi
    r8 = v16580;

    // 0x1414285e8: mov rcx, r8
    rcx = v16591;

    // 0x1414285ef: mov rax, r8
    rax = v16591;

    // 0x14142860d: mov r8, rsi
    r8 = v16522;

    // 0x141428610: xor r8, rdi
    r8 = v16638;

    // 0x141428617: mov rcx, r8
    rcx = v16649;

    // 0x14142861e: mov r9, r8
    r9 = v16649;

    // 0x14142864e: or rdi, rcx
    rdi = v16680;

    // 0x14142865e: xor rsi, rdi
    rsi = v16730;

    // 0x141428665: mov rcx, rsi
    rcx = v16739;

    // 0x14142866c: mov r8, rsi
    r8 = v16739;

    // 0x141428697: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15427;

    // 0x14142869b: imul rdx, rcx
    rdx = v16807;

    // 0x14142869f: mov r12, rcx
    r12 = v16800;

    // 0x1414286a2: add rdx, qword ptr [rbp - 0x48]
    rdx = t216;

    // 0x1414286a6: mov rax, qword ptr [rbp - 0xb8]
    rax = v15333;

    // 0x1414286b4: mov r15, qword ptr [rbp - 0x80]
    r15 = v13223;

    // 0x1414286bc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v15387;

    // 0x1414286c3: add rcx, rdx
    rcx = v16839;

    // 0x1414286c6: sub rax, rdx
    rax = v16825;

    // 0x1414286c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v13318;

    // 0x1414286e2: mov r9, qword ptr [rbp - 0x58]
    r9 = v13124;

    // 0x1414286f0: mov r11, qword ptr [rbp - 0x90]
    r11 = v13360;

    // 0x1414286fa: mov rsi, rdx
    rsi = v16891;

    // 0x14142870d: imul rsi, qword ptr [rbp - 0x30]
    rsi = v16911;

    // 0x141428716: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13362;

    // 0x141428730: mov r9, rdx
    r9 = v16891;

    // 0x141428746: mov r8, rcx
    r8 = v16935;

    // 0x141428749: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13185;

    // 0x14142874d: imul r8, rbx
    r8 = v16980;

    // 0x141428761: imul r10, r12
    r10 = v16964;

    // 0x141428765: mov r13, r12
    r13 = v16813;

    // 0x14142877b: sub rcx, r9
    rcx = v17036;

    // 0x14142877e: add rax, r9
    rax = v17044;

    // 0x141428785: add rax, rcx
    rax = v17064;

    // 0x141428799: mov r12, qword ptr [rbp - 0x18]
    r12 = v14276;

    // 0x14142879d: mov r8, r12
    r8 = v17099;

    // 0x1414287a0: sub r8, qword ptr [rbp - 0xd0]
    r8 = t217;

    // 0x1414287b1: add r8, rax
    r8 = t218;

    // 0x1414287bb: sub rax, qword ptr [rbp - 0x78]
    rax = t219;

    // 0x1414287bf: mov r9, qword ptr [rbp - 0x30]
    r9 = v15309;

    // 0x1414287c3: imul r8, r9
    r8 = v17113;

    // 0x1414287c7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13615;

    // 0x1414287cb: sub rdi, r8
    rdi = t220;

    // 0x1414287ce: mov rcx, rdi
    rcx = v17139;

    // 0x1414287d1: mov r10, rdi
    r10 = v17139;

    // 0x1414287d4: imul rcx, rbx
    rcx = v17147;

    // 0x1414287d8: imul rax, r13
    rax = v17123;

    // 0x1414287dc: mov r14, r13
    r14 = v17010;

    // 0x1414287e6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v13991;

    // 0x1414287ed: sub rdi, r8
    rdi = t221;

    // 0x1414287f0: sub rdi, rcx
    rdi = t222;

    // 0x1414287f3: add rdi, rax
    rdi = t223;

    // 0x1414287f6: add r8, qword ptr [rbp - 0xd8]
    r8 = t224;

    // 0x1414287fd: sub r10, rcx
    r10 = t225;

    // 0x141428800: add r8, rcx
    r8 = t226;

    // 0x141428807: mov r13, r15
    r13 = v16833;

    // 0x14142880a: sub r10, rdi
    r10 = v17206;

    // 0x141428811: add r8, rdi
    r8 = v17214;

    // 0x14142881e: mov r15, qword ptr [rbp - 0x58]
    r15 = v13124;

    // 0x141428825: mov rdi, rdx
    rdi = v16891;

    // 0x141428838: imul rdi, r9
    rdi = v17278;

    // 0x141428840: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13362;

    // 0x14142886d: mov rdx, rsi
    rdx = v17302;

    // 0x141428870: imul rdx, rbx
    rdx = v17345;

    // 0x141428884: imul r10, r14
    r10 = v17329;

    // 0x14142889b: sub rsi, r9
    rsi = v17397;

    // 0x14142889e: add rcx, r9
    rcx = v17405;

    // 0x1414288a1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13318;

    // 0x1414288a9: add rcx, rsi
    rcx = v17425;

    // 0x1414288ac: mov r11, qword ptr [rbp - 0x10]
    r11 = v17086;

    // 0x1414288b3: mov rax, qword ptr [rbp - 8]
    rax = v16863;

    // 0x1414288be: mov r14, rax
    r14 = v17451;

    // 0x1414288c1: mov r13, r9
    r13 = v17453;

    // 0x1414288d4: mov rax, qword ptr [rbp - 0x20]
    rax = v17228;

    // 0x141428905: add r12, rdx
    r12 = t227;

    // 0x141428938: mov r10, r13
    r10 = v17464;

    // 0x141428972: mov rdx, qword ptr [rbp - 8]
    rdx = v16863;

    // 0x14142897d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v17086;

    // 0x1414289ab: mov rax, qword ptr [rbp - 0x20]
    rax = v17502;

    // 0x141428a01: mov rbx, r8
    rbx = v17827;

    // 0x141428a0b: mov r15, rcx
    r15 = v17929;

    // 0x141428a2b: mov rdi, r11
    rdi = v17823;

    // 0x141428a47: mov rax, rsi
    rax = v17977;

    // 0x141428a55: or r9, rax
    r9 = v18040;

    // 0x141428a95: mov r11, r8
    r11 = v18163;

    // 0x141428a9c: or r9, r11
    r9 = v18173;

    // 0x141428ad8: or r9, rax
    r9 = v18272;

    // 0x141428ae5: mov rsi, r9
    rsi = v18279;

    // 0x141428ae8: xor rsi, rax
    rsi = v18286;

    // 0x141428aef: mov rcx, rsi
    rcx = v18297;

    // 0x141428af6: mov rdx, rsi
    rdx = v18297;

    // 0x141428b11: mov rdi, r9
    rdi = v18279;

    // 0x141428b14: xor rdi, rsi
    rdi = v18337;

    // 0x141428b1b: mov rcx, rdi
    rcx = v18348;

    // 0x141428b22: mov rax, rdi
    rax = v18348;

    // 0x141428b4d: mov rdi, r9
    rdi = v18279;

    // 0x141428b50: xor rdi, rdx
    rdi = v18404;

    // 0x141428b57: mov rcx, rdi
    rcx = v18415;

    // 0x141428b5e: mov r8, rdi
    r8 = v18415;

    // 0x141428b81: or rcx, rsi
    rcx = v18397;

    // 0x141428b91: xor r9, rsi
    r9 = v18487;

    // 0x141428b98: mov rcx, r9
    rcx = v18496;

    // 0x141428b9f: mov rdi, r9
    rdi = v18496;

    // 0x141428bd1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17558;

    // 0x141428bd5: imul rcx, rax
    rcx = v18582;

    // 0x141428bdd: mov rax, qword ptr [rbp - 0x40]
    rax = v17519;

    // 0x141428be1: add rax, rcx
    rax = t228;

    // 0x141428be4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v13140;

    // 0x141428be8: sub rcx, rax
    rcx = t229;

    // 0x141428bf5: add rcx, rax
    rcx = t230;

    // 0x141428bfc: mov rax, qword ptr [rbp - 0x98]
    rax = v13187;

    // 0x141428c03: lea esi, [rax + 6]
    rsi = t231;

    // 0x141428c06: and esi, r14d
    rsi = t232;

    // 0x141428c09: imul rcx, qword ptr [rbp - 0x28]
    rcx = v18621;

    // 0x141428c17: setb al
    rax = t233;

    // 0x141428c1a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13668;

    // 0x141428c21: add edx, eax
    rdx = t234;

    // 0x141428c23: mov rcx, rdx
    rcx = v18688;

    // 0x141428c26: shl rcx, 0x18
    rcx = t235;

    // 0x141428c2a: or rsi, rcx
    rsi = t236;

    // 0x141428c35: sete cl
    rcx = t237;

    // 0x141428c38: and ecx, eax
    rcx = t238;

    // 0x141428c3a: add ecx, dword ptr [rbp - 0xe0]
    rcx = t239;

    // 0x141428c4a: and rsi, rax
    rsi = t240;

    // 0x141428c4d: shl rcx, 0x30
    rcx = t241;

    // 0x141428c51: or rsi, rcx
    rsi = t242;

    // 0x141428c62: sub rax, rsi
    rax = t243;

    // 0x141428c6c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17086;

    // 0x141428c88: mov r11, rcx
    r11 = v18800;

    // 0x141428c94: mov rbx, qword ptr [rbp - 8]
    rbx = v16863;

    // 0x141428ca0: mov r9, qword ptr [rbp - 0x78]
    r9 = v17464;

    // 0x141428cee: mov r10, rbx
    r10 = v18851;

    // 0x141428d71: mov r11, qword ptr [rbp - 0x10]
    r11 = v17086;

    // 0x141428d81: mov r10, qword ptr [rbp - 0x78]
    r10 = v17464;

    // 0x141428dca: mov rsi, qword ptr [rbp - 8]
    rsi = v19229;

    // 0x141428dd9: mov rdx, rsi
    rdx = v19384;

    // 0x141428de9: mov rax, qword ptr [rbp - 0x48]
    rax = v17827;

    // 0x141428dfe: mov r10, qword ptr [rbp - 0xb0]
    r10 = v17977;

    // 0x141428e08: add r8, qword ptr [rbp - 0xb8]
    r8 = v18040;

    // 0x141428e0f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v17823;

    // 0x141428e2e: mov r15, qword ptr [rbp - 0xc8]
    r15 = v17929;

    // 0x141428e58: mov rdx, r14
    rdx = v19572;

    // 0x141428e5f: or r8, rdx
    r8 = v19582;

    // 0x141428ebb: mov r13, r12
    r13 = v19704;

    // 0x141428ec2: or r8, r13
    r8 = v19723;

    // 0x141428f06: or r8, rax
    r8 = v19847;

    // 0x141428f13: mov rsi, r8
    rsi = v19854;

    // 0x141428f16: xor rsi, rdx
    rsi = v19861;

    // 0x141428f1d: mov rcx, rsi
    rcx = v19872;

    // 0x141428f24: mov rax, rsi
    rax = v19872;

    // 0x141428f3f: mov rdi, r8
    rdi = v19854;

    // 0x141428f42: xor rdi, rsi
    rdi = v19912;

    // 0x141428f49: mov rcx, rdi
    rcx = v19923;

    // 0x141428f50: mov rdx, rdi
    rdx = v19923;

    // 0x141428f6e: mov rdi, r8
    rdi = v19854;

    // 0x141428f71: xor rdi, rsi
    rdi = v19970;

    // 0x141428f78: mov rcx, rdi
    rcx = v19981;

    // 0x141428f7f: mov r9, rdi
    r9 = v19981;

    // 0x141428faf: or rsi, rcx
    rsi = v20012;

    // 0x141428fbf: xor r8, rsi
    r8 = v20062;

    // 0x141428fc6: mov rcx, r8
    rcx = v20071;

    // 0x141428fcd: mov rdi, r8
    rdi = v20071;

    // 0x141428ffb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v18781;

    // 0x141429002: imul rsi, rcx
    rsi = v20151;

    // 0x141429006: mov rax, qword ptr [rbp - 0x108]
    rax = v13122;

    // 0x14142900d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v17539;

    // 0x141429014: sub rdx, rax
    rdx = t244;

    // 0x141429017: mov r14, qword ptr [rbp - 0xe8]
    r14 = v18761;

    // 0x14142901e: add rdx, r14
    rdx = t245;

    // 0x141429021: mov rdi, qword ptr [rbp - 0x30]
    rdi = v18653;

    // 0x141429025: sub rdx, rdi
    rdx = t246;

    // 0x141429028: mov r10, qword ptr [rbp - 0x18]
    r10 = v18584;

    // 0x14142902c: sub rdx, r10
    rdx = t247;

    // 0x14142902f: add rdx, rsi
    rdx = t248;

    // 0x141429032: mov rsi, rdx
    rsi = v20199;

    // 0x14142903f: add rdx, rax
    rdx = t249;

    // 0x141429042: add rdx, qword ptr [rbp - 0x40]
    rdx = t250;

    // 0x141429046: mov r9, qword ptr [rbp - 0x50]
    r9 = v18621;

    // 0x14142904a: sub r9, rdi
    r9 = t251;

    // 0x14142904d: add r10, rdx
    r10 = t252;

    // 0x141429050: add r10, rdi
    r10 = t253;

    // 0x141429053: mov r12, qword ptr [rbp - 0x80]
    r12 = v13223;

    // 0x14142905b: sub r9, rsi
    r9 = v20229;

    // 0x14142905e: add r10, rsi
    r10 = v20245;

    // 0x141429061: mov r11, qword ptr [rbp - 0x38]
    r11 = v13318;

    // 0x141429069: mov al, byte ptr [r9 + r10]
    rax = t254;

    // 0x14142906d: mov ebx, eax
    rbx = t255;

    // 0x14142906f: and bl, 8
    rbx = t256;

    // 0x141429072: lea esi, [rax + 8]
    rsi = t257;

    // 0x141429075: mov edi, esi
    rdi = t257;

    // 0x141429077: sub sil, bl
    rsi = t258;

    // 0x14142907a: mov ebx, eax
    rbx = t259;

    // 0x14142907c: and bl, 0x1f
    rbx = t260;

    // 0x14142907f: and dil, 0x1f
    rdi = t261;

    // 0x141429083: shr al, 5
    rax = t254;

    // 0x141429086: and sil, 0x1f
    rsi = t262;

    // 0x14142908d: sbb al, 0
    rax = t254;

    // 0x141429093: mov r8d, eax
    r8 = t263;

    // 0x141429096: adc r8b, 0
    r8 = t264;

    // 0x14142909a: shl r8b, 5
    r8 = t265;

    // 0x14142909e: or r8b, sil
    r8 = t266;

    // 0x1414290a4: adc al, 0
    rax = t267;

    // 0x1414290a6: shl al, 5
    rax = t268;

    // 0x1414290a9: or al, sil
    rax = t269;

    // 0x1414290ac: sub al, r8b
    rax = t270;

    // 0x1414290af: mul r12b
    rax = t271;

    // 0x1414290b2: add al, r8b
    rax = t272;

    // 0x1414290c0: sub rdx, rsi
    rdx = t273;

    // 0x1414290c3: imul rdx, qword ptr [rbp - 0x20]
    rdx = v20442;

    // 0x1414290cf: mov rax, r8
    rax = v20454;

    // 0x1414290d5: mov rdi, r14
    rdi = v20169;

    // 0x1414290d8: sub rdi, rsi
    rdi = t274;

    // 0x1414290db: imul rdi, rcx
    rdi = v20468;

    // 0x1414290df: sub rax, rdx
    rax = t275;

    // 0x1414290e2: mov rcx, rax
    rcx = v20480;

    // 0x1414290e5: imul rcx, qword ptr [rbp - 0x28]
    rcx = v20488;

    // 0x1414290ea: add rdx, rcx
    rdx = t276;

    // 0x1414290ed: sub rax, rcx
    rax = t277;

    // 0x1414290f0: sub rdi, rdx
    rdi = t278;

    // 0x1414290f3: lea rcx, [rdx + rbp]
    rcx = t279;

    // 0x1414290f7: add rcx, -0xa0
    rcx = t280;

    // 0x141429102: add rcx, rdi
    rcx = v20520;

    // 0x141429105: sub rax, rdi
    rax = v20502;

    // 0x14142910c: mov dl, byte ptr [rax + rcx]
    rdx = t281;

    // 0x14142910f: mov ebx, edx
    rbx = t282;

    // 0x141429111: and bl, 0x10
    rbx = t283;

    // 0x141429114: lea esi, [rdx + 0x10]
    rsi = t284;

    // 0x141429117: mov edi, esi
    rdi = t284;

    // 0x141429119: and dil, 0x1f
    rdi = t285;

    // 0x14142911d: add bl, sil
    rbx = t286;

    // 0x141429120: and bl, 0x1f
    rbx = t287;

    // 0x141429123: shr dl, 5
    rdx = t288;

    // 0x141429126: and sil, 0x10
    rsi = t289;

    // 0x14142912e: adc dl, 0
    rdx = t290;

    // 0x141429134: sbb dl, 0
    rdx = t291;

    // 0x141429137: shl dl, 5
    rdx = t292;

    // 0x14142913a: or dl, bl
    rdx = t293;

    // 0x141429149: mov r9, qword ptr [rbp - 0x58]
    r9 = v13124;

    // 0x14142916a: mov rdx, r8
    rdx = v20454;

    // 0x141429170: mov rcx, qword ptr [rbp - 0x148]
    rcx = v13860;

    // 0x141429177: sub rdx, rcx
    rdx = t294;

    // 0x141429191: add rcx, rsi
    rcx = t295;

    // 0x14142919b: mov r12, rsi
    r12 = v20678;

    // 0x1414291ae: mov rcx, rdx
    rcx = v20753;

    // 0x1414291b1: mov rdi, rdx
    rdi = v20753;

    // 0x1414291c6: mov rsi, rcx
    rsi = v20804;

    // 0x1414291cd: or r8, rsi
    r8 = v20759;

    // 0x1414291d0: mov rsi, rdi
    rsi = v20768;

    // 0x1414291f8: or r8, rdi
    r8 = v20877;

    // 0x14142923e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v13847;

    // 0x141429245: lea ecx, [rdi - 1]
    rcx = t296;

    // 0x141429248: movzx ecx, cx
    rcx = t297;

    // 0x14142924b: shr ecx, 0xf
    rcx = t298;

    // 0x14142924e: mov esi, edi
    rsi = t299;

    // 0x141429250: shr esi, 0xf
    rsi = t300;

    // 0x141429253: mov ebx, esi
    rbx = t300;

    // 0x141429255: xor bl, cl
    rbx = t301;

    // 0x141429257: and bl, sil
    rbx = t302;

    // 0x14142925a: xor bl, cl
    rbx = t303;

    // 0x14142925c: movzx edi, di
    rdi = t304;

    // 0x141429269: mov r10, rdi
    r10 = v21014;

    // 0x14142926c: xor r10, r9
    r10 = t305;

    // 0x14142926f: imul r10, r9
    r10 = t306;

    // 0x141429273: mov rcx, r10
    rcx = v21027;

    // 0x141429276: shr rcx, 0x3c
    rcx = t307;

    // 0x14142927a: mov r8, r10
    r8 = v21027;

    // 0x14142927d: shr r8, 0x20
    r8 = t308;

    // 0x141429281: shr r8, cl
    r8 = t309;

    // 0x14142928e: mov r14, rdi
    r14 = v21014;

    // 0x141429291: xor r14, r11
    r14 = t310;

    // 0x141429294: imul r14, r11
    r14 = t311;

    // 0x141429298: mov rcx, r14
    rcx = v21067;

    // 0x14142929b: shr rcx, 0x3c
    rcx = t312;

    // 0x14142929f: mov r15, r14
    r15 = v21067;

    // 0x1414292a2: shr r15, 0x20
    r15 = t313;

    // 0x1414292a6: shr r15, cl
    r15 = t314;

    // 0x1414292a9: xor r8, r10
    r8 = t315;

    // 0x1414292ac: imul r8, r9
    r8 = t316;

    // 0x1414292b0: xor r15, r14
    r15 = t317;

    // 0x1414292b3: imul r15, r11
    r15 = t318;

    // 0x1414292b7: xor r15, r8
    r15 = t319;

    // 0x1414292c4: xor r10, r15
    r10 = t320;

    // 0x1414292d1: mov r11, rdi
    r11 = v21014;

    // 0x1414292d4: xor r11, r9
    r11 = t321;

    // 0x1414292d7: imul r11, r9
    r11 = t322;

    // 0x1414292db: mov rcx, r11
    rcx = v21145;

    // 0x1414292de: shr rcx, 0x3c
    rcx = t323;

    // 0x1414292e2: mov r14, r11
    r14 = v21145;

    // 0x1414292e5: shr r14, 0x20
    r14 = t324;

    // 0x1414292e9: shr r14, cl
    r14 = t325;

    // 0x1414292ec: xor r14, r11
    r14 = t326;

    // 0x1414292ef: imul r14, r9
    r14 = t327;

    // 0x1414292f3: xor r14, r8
    r14 = t328;

    // 0x141429300: xor r9, r14
    r9 = t329;

    // 0x141429303: or r9, r10
    r9 = t330;

    // 0x141429310: xor rdi, r10
    rdi = t331;

    // 0x141429313: imul rdi, r10
    rdi = t332;

    // 0x141429317: mov rcx, rdi
    rcx = v21217;

    // 0x14142931a: shr rcx, 0x3c
    rcx = t333;

    // 0x14142931e: mov r11, rdi
    r11 = v21217;

    // 0x141429321: shr r11, 0x20
    r11 = t334;

    // 0x141429325: shr r11, cl
    r11 = t335;

    // 0x141429328: xor r11, rdi
    r11 = t336;

    // 0x14142932b: imul r11, r10
    r11 = t337;

    // 0x14142932f: xor r11, r8
    r11 = t338;

    // 0x14142933c: xor rcx, r11
    rcx = t339;

    // 0x14142934d: or rcx, r9
    rcx = t340;

    // 0x141429350: not bl
    rbx = t341;

    // 0x141429352: setne cl
    rcx = t342;

    // 0x141429355: and cl, bl
    rcx = t343;

    // 0x141429357: mov ebx, esi
    rbx = t300;

    // 0x141429359: xor bl, cl
    rbx = t344;

    // 0x14142935b: and bl, sil
    rbx = t345;

    // 0x14142935e: xor bl, cl
    rbx = t346;

    // 0x141429360: movzx ecx, bl
    rcx = t347;

    // 0x141429363: mov esi, ecx
    rsi = t347;

    // 0x141429365: mov rbx, rcx
    rbx = v21335;

    // 0x14142936f: and esi, 1
    rsi = t348;

    // 0x141429372: imul rsi, rdx
    rsi = t349;

    // 0x141429387: mov r10, qword ptr [rbp - 0xf0]
    r10 = v14575;

    // 0x14142938e: mov rdi, r10
    rdi = v21374;

    // 0x141429391: xor rdi, rdx
    rdi = v21372;

    // 0x141429398: mov rcx, rdi
    rcx = v21385;

    // 0x14142939f: mov r8, rdi
    r8 = v21385;

    // 0x1414293b6: add rcx, rsi
    rcx = t350;

    // 0x1414293c7: mov r11, r8
    r11 = v21450;

    // 0x1414293d4: mov rsi, r10
    rsi = v21374;

    // 0x1414293d7: xor rsi, rdx
    rsi = v21456;

    // 0x1414293de: mov rcx, rsi
    rcx = v21467;

    // 0x1414293e5: mov rax, rsi
    rax = v21467;

    // 0x1414293ec: shr rax, cl
    rax = v21482;

    // 0x1414293f9: mov r8, r10
    r8 = v21374;

    // 0x1414293fc: xor r8, rdi
    r8 = v21496;

    // 0x141429403: mov rcx, r8
    rcx = v21507;

    // 0x14142940a: mov r9, r8
    r9 = v21507;

    // 0x14142945c: mov r8, r10
    r8 = v21374;

    // 0x14142945f: xor r8, rsi
    r8 = v21622;

    // 0x141429466: mov rcx, r8
    rcx = v21633;

    // 0x14142946d: mov r9, r8
    r9 = v21633;

    // 0x1414294ab: mov r9, r10
    r9 = v21374;

    // 0x1414294ae: xor r9, rdi
    r9 = v21725;

    // 0x1414294b5: mov rcx, r9
    rcx = v21736;

    // 0x1414294bc: mov r8, r9
    r8 = v21736;

    // 0x1414294ef: mov r10, rcx
    r10 = v21820;

    // 0x1414294fc: mov r9, qword ptr [rbp - 0x110]
    r9 = v13834;

    // 0x141429503: mov r8, r9
    r8 = v21826;

    // 0x141429506: xor r8, rdi
    r8 = v21824;

    // 0x14142950d: mov rcx, r8
    rcx = v21837;

    // 0x141429514: mov rax, r8
    rax = v21837;

    // 0x14142951b: shr rax, cl
    rax = v21852;

    // 0x141429536: mov rdi, r9
    rdi = v21826;

    // 0x141429539: xor rdi, rsi
    rdi = v21895;

    // 0x141429540: mov rcx, rdi
    rcx = v21906;

    // 0x141429547: mov r8, rdi
    r8 = v21906;

    // 0x141429581: mov r10, r9
    r10 = v21826;

    // 0x141429584: mov r8, r9
    r8 = v21826;

    // 0x141429587: xor r8, rdi
    r8 = v21982;

    // 0x14142958e: mov rcx, r8
    rcx = v21995;

    // 0x141429595: mov r9, r8
    r9 = v21995;

    // 0x1414295c0: mov r9, r10
    r9 = v21984;

    // 0x1414295c3: mov r15, r10
    r15 = v21984;

    // 0x1414295c6: xor r9, r8
    r9 = v22051;

    // 0x1414295cd: mov rcx, r9
    rcx = v22064;

    // 0x1414295d4: mov r10, r9
    r10 = v22064;

    // 0x141429607: mov r10, qword ptr [rbp - 0x28]
    r10 = v13185;

    // 0x14142961c: sub rax, rdx
    rax = v22174;

    // 0x14142961f: imul rax, rcx
    rax = v22176;

    // 0x14142962d: mov r14, qword ptr [rbp - 0x48]
    r14 = v17827;

    // 0x141429631: mov r8, r14
    r8 = v22190;

    // 0x141429634: xor r8, rsi
    r8 = v22188;

    // 0x14142963b: mov rcx, r8
    rcx = v22201;

    // 0x141429642: mov rdi, r8
    rdi = v22201;

    // 0x14142964c: add rax, rdx
    rax = v22184;

    // 0x141429660: mov rsi, r14
    rsi = v22190;

    // 0x141429663: xor rsi, rdx
    rsi = v22249;

    // 0x14142966a: mov rcx, rsi
    rcx = v22260;

    // 0x141429671: mov r9, rsi
    r9 = v22260;

    // 0x14142969c: mov rsi, r14
    rsi = v22190;

    // 0x14142969f: xor rsi, rdx
    rsi = v22316;

    // 0x1414296a6: mov rcx, rsi
    rcx = v22327;

    // 0x1414296ad: mov r9, rsi
    r9 = v22327;

    // 0x1414296ce: mov rdx, r10
    rdx = v22154;

    // 0x1414296d1: and dl, bl
    rdx = t351;

    // 0x1414296d3: movzx edx, dl
    rdx = t352;

    // 0x1414296e7: imul r13, rdx
    r13 = t353;

    // 0x1414296eb: mov r9, qword ptr [rbp - 0x80]
    r9 = v13223;

    // 0x1414296f9: lea r10, [rax + r13]
    r10 = t354;

    // 0x1414296fd: neg r10
    r10 = t355;

    // 0x141429700: mov rsi, r10
    rsi = v22445;

    // 0x14142970a: sete bl
    rbx = t356;

    // 0x14142970d: and bl, r9b
    rbx = t356;

    // 0x14142971a: mov r9, r14
    r9 = v22190;

    // 0x14142971d: xor r9, r8
    r9 = v22475;

    // 0x141429724: mov rcx, r9
    rcx = v22486;

    // 0x14142972b: mov r11, r9
    r11 = v22486;

    // 0x14142975c: mov r11, r8
    r11 = v22549;

    // 0x14142976d: mov r9, r14
    r9 = v22190;

    // 0x141429770: xor r9, r8
    r9 = v22569;

    // 0x141429777: mov rcx, r9
    rcx = v22580;

    // 0x14142977e: mov rbx, r9
    rbx = v22580;

    // 0x141429796: mov rcx, rbx
    rcx = v22620;

    // 0x14142979c: sub rcx, r13
    rcx = t357;

    // 0x14142979f: sub rcx, rsi
    rcx = v22648;

    // 0x1414297ac: add r8, rcx
    r8 = t358;

    // 0x1414297b7: sub r10, rdi
    r10 = v22445;

    // 0x1414297c4: mov rdx, r15
    rdx = v22055;

    // 0x1414297c7: mov r14, r15
    r14 = v22055;

    // 0x1414297ca: xor r14, r11
    r14 = v22688;

    // 0x1414297d1: mov rcx, r14
    rcx = v22701;

    // 0x1414297d8: mov rbx, r14
    rbx = v22701;

    // 0x1414297ec: add r9, r10
    r9 = t359;

    // 0x141429800: mov r14, r15
    r14 = v22055;

    // 0x141429803: xor r14, r11
    r14 = v22751;

    // 0x14142980a: mov rcx, r14
    rcx = v22762;

    // 0x141429811: mov r10, r14
    r10 = v22762;

    // 0x14142983c: xor r15, r14
    r15 = v22818;

    // 0x141429843: mov rcx, r15
    rcx = v22827;

    // 0x14142984a: mov rbx, r15
    rbx = v22827;

    // 0x141429868: mov r15, rdx
    r15 = v22690;

    // 0x14142986b: xor r15, r14
    r15 = v22874;

    // 0x141429872: mov rcx, r15
    rcx = v22885;

    // 0x141429879: mov r12, r15
    r12 = v22885;

    // 0x1414298aa: mov r14, qword ptr [rbp - 0x38]
    r14 = v13318;

    // 0x1414298d0: mov r15, rcx
    r15 = v22996;

    // 0x1414298e1: xor rdx, r11
    rdx = v23016;

    // 0x1414298e8: mov rcx, rdx
    rcx = v23025;

    // 0x1414298ef: mov r14, rdx
    r14 = v23025;

    // 0x141429906: sub r14, r13
    r14 = t360;

    // 0x141429909: sub r14, rsi
    r14 = v23080;

    // 0x14142990c: sub r14, r8
    r14 = v23088;

    // 0x14142990f: sub r14, r9
    r14 = v23096;

    // 0x14142991c: add rcx, r14
    rcx = t361;

    // 0x141429926: add rax, r13
    rax = t362;

    // 0x141429929: add rax, rdi
    rax = v23130;

    // 0x14142992c: add rax, r9
    rax = v23138;

    // 0x141429939: add rdx, rax
    rdx = t363;

    // 0x141429940: add rdx, rcx
    rdx = v23156;

    // 0x141429947: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v13808;

    // 0x14142994e: mov eax, esi
    rax = t364;

    // 0x141429955: and eax, edi
    rax = t365;

    // 0x14142995a: mov eax, esi
    rax = t366;

    // 0x14142995c: and eax, 0x3c63b9
    rax = t367;

    // 0x141429961: add eax, eax
    rax = t368;

    // 0x141429968: lea edx, [rsi + rcx]
    rdx = t369;

    // 0x14142996b: and edx, edi
    rdx = t370;

    // 0x14142996d: neg eax
    rax = t371;

    // 0x14142996f: lea r13d, [rsi + rax]
    r13 = t372;

    // 0x141429973: add r13d, 0x7c63b9
    r13 = t373;

    // 0x14142997a: and r13d, edi
    r13 = t374;

    // 0x141429982: mov r11, rsi
    r11 = v23187;

    // 0x141429985: shr r11, 0x17
    r11 = t375;

    // 0x141429989: mov edi, r11d
    rdi = t376;

    // 0x14142998c: and edi, eax
    rdi = t377;

    // 0x141429991: mov r12, rsi
    r12 = v23187;

    // 0x141429994: mov r14, rsi
    r14 = v23187;

    // 0x141429997: shr r12, 0x16
    r12 = t378;

    // 0x14142999b: mov ebx, r12d
    rbx = t379;

    // 0x14142999e: and ebx, 0x3e7e47
    rbx = t380;

    // 0x1414299a9: setb r9b
    r9 = t381;

    // 0x1414299b2: seta sil
    rsi = t382;

    // 0x1414299b6: lea r8d, [r9 + r11]
    r8 = t383;

    // 0x1414299bf: lea edx, [r8 + rdi]
    rdx = t384;

    // 0x1414299c3: mov r10d, edx
    r10 = t384;

    // 0x1414299c6: sub edx, ebx
    rdx = t385;

    // 0x1414299c8: sub edx, esi
    rdx = t386;

    // 0x1414299ca: mov ecx, edx
    rcx = t386;

    // 0x1414299cc: shl rdx, 0x17
    rdx = t387;

    // 0x1414299d0: or r13, rdx
    r13 = t388;

    // 0x1414299d3: and r10d, eax
    r10 = t389;

    // 0x1414299d6: and ecx, eax
    rcx = t390;

    // 0x1414299d8: mov rax, r14
    rax = v23302;

    // 0x1414299db: mov rdx, r14
    rdx = v23302;

    // 0x1414299de: shr rdx, 0x2e
    rdx = t391;

    // 0x1414299e2: shr rax, 0x2d
    rax = t392;

    // 0x1414299ed: mov r14d, eax
    r14 = t393;

    // 0x1414299f0: and r14d, 0x2d166
    r14 = t394;

    // 0x141429a00: sete al
    rax = t395;

    // 0x141429a03: and eax, r9d
    rax = t396;

    // 0x141429a0c: setb r9b
    r9 = t397;

    // 0x141429a10: or r9d, eax
    r9 = t398;

    // 0x141429a18: seta al
    rax = t399;

    // 0x141429a1b: add ebx, esi
    rbx = t400;

    // 0x141429a1d: neg ebx
    rbx = t401;

    // 0x141429a27: sete cl
    rcx = t402;

    // 0x141429a2a: and ecx, esi
    rcx = t403;

    // 0x141429a2c: or ecx, eax
    rcx = t404;

    // 0x141429a2e: or ecx, r14d
    rcx = t405;

    // 0x141429a31: add r9d, edx
    r9 = t406;

    // 0x141429a34: sub r9d, ecx
    r9 = t407;

    // 0x141429a37: add r9d, 0x168b3
    r9 = t408;

    // 0x141429a3e: shl r9, 0x2e
    r9 = t409;

    // 0x141429a42: movabs r14, 0x3fffffffffff
    r14 = 0x3fffffffffff;

    // 0x141429a4c: and r13, r14
    r13 = t410;

    // 0x141429a4f: or r13, r9
    r13 = t411;

    // 0x141429a63: mov rax, r13
    rax = v23623;

    // 0x141429a66: mov rcx, qword ptr [rbp - 0x168]
    rcx = v13782;

    // 0x141429a6d: sub rax, rcx
    rax = t412;

    // 0x141429a70: mov rsi, qword ptr [rbp - 0x20]
    rsi = v22156;

    // 0x141429a74: imul rax, rsi
    rax = v23644;

    // 0x141429a82: xor rdi, qword ptr [rbp - 0x58]
    rdi = 0x4b32f2bd4968e65a;

    // 0x141429a8d: add r15, rdi
    r15 = 0x7fff001ff032;

    // 0x141429a90: mov r8, r15
    r8 = v23678;

    // 0x141429a93: sub r8, rcx
    r8 = t413;

    // 0x141429a96: sub r8, rax
    r8 = t414;

    // 0x141429a99: imul r8, qword ptr [rbp - 0x50]
    r8 = t415;

    // 0x141429a9e: add r8, rax
    r8 = t416;

    // 0x141429aa1: mov rax, qword ptr [rbp - 0x28]
    rax = v22996;

    // 0x141429aa5: or rax, qword ptr [rbp - 0xa8]
    rax = v22968;

    // 0x141429ab0: add rcx, r8
    rcx = t417;

    // 0x141429ab3: or rax, qword ptr [rbp - 8]
    rax = v22425;

    // 0x140422b50: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x140422b55;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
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
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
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
    *(uint8_t*)0x7fff001fee97 = t432;
    *(uint8_t*)0x7fff001fee96 = t433;
    *(uint8_t*)0x7fff001fee95 = t434;
    *(uint8_t*)0x7fff001fee94 = t435;
    *(uint8_t*)0x7fff001fee93 = t436;
    *(uint8_t*)0x7fff001fee92 = t437;
    *(uint8_t*)0x7fff001fee91 = t438;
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
    *(uint8_t*)0x7fff001feecf = t439;
    *(uint8_t*)0x7fff001feece = t440;
    *(uint8_t*)0x7fff001feecd = t441;
    *(uint8_t*)0x7fff001feecc = t442;
    *(uint8_t*)0x7fff001feecb = t443;
    *(uint8_t*)0x7fff001feeca = t444;
    *(uint8_t*)0x7fff001feec9 = t445;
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
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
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
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t460;
    *(uint8_t*)0x7fff001fef3e = t461;
    *(uint8_t*)0x7fff001fef3d = t462;
    *(uint8_t*)0x7fff001fef3c = t463;
    *(uint8_t*)0x7fff001fef3b = t464;
    *(uint8_t*)0x7fff001fef3a = t465;
    *(uint8_t*)0x7fff001fef39 = t466;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t467;
    *(uint8_t*)0x7fff001fef46 = t468;
    *(uint8_t*)0x7fff001fef45 = t469;
    *(uint8_t*)0x7fff001fef44 = t470;
    *(uint8_t*)0x7fff001fef43 = t471;
    *(uint8_t*)0x7fff001fef42 = t472;
    *(uint8_t*)0x7fff001fef41 = t473;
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
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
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
    *(uint8_t*)0x7fff001fef97 = t481;
    *(uint8_t*)0x7fff001fef96 = t482;
    *(uint8_t*)0x7fff001fef95 = t483;
    *(uint8_t*)0x7fff001fef94 = t484;
    *(uint8_t*)0x7fff001fef93 = t485;
    *(uint8_t*)0x7fff001fef92 = t486;
    *(uint8_t*)0x7fff001fef91 = t487;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t488;
    *(uint8_t*)0x7fff001fef9e = t489;
    *(uint8_t*)0x7fff001fef9d = t490;
    *(uint8_t*)0x7fff001fef9c = t491;
    *(uint8_t*)0x7fff001fef9b = t492;
    *(uint8_t*)0x7fff001fef9a = t493;
    *(uint8_t*)0x7fff001fef99 = t494;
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
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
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

    // 0x140422b5f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ada6b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ada7c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e537b9: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e537fb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe0dc335f810464a;

    // 0x140e5380b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3891318d78ce9031;

    // 0x140e53822: cmp r11, rax
    *(bytes<0>*)<sym> = 0x3891318d78ce9032;

    // 0x140e53836: cmp r11, rax
    *(bytes<0>*)<sym> = 0x4d033635c1c4aa0;

    // 0x140e53849: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4d033635c1c4a9f;

    // 0x140e5385f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2913;

    // 0x140e53863: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140e538c1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t502;
    *(uint8_t*)0x7fff001fee1e = t503;
    *(uint8_t*)0x7fff001fee1d = t504;
    *(uint8_t*)0x7fff001fee1c = t505;
    *(uint8_t*)0x7fff001fee1b = t506;
    *(uint8_t*)0x7fff001fee1a = t507;
    *(uint8_t*)0x7fff001fee19 = t508;
    *(uint64_t*)0x7fff001fee18 = v2812;

    // 0x140e538cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3087;

    // 0x140e538d9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t509;
    *(uint8_t*)0x7fff001fed56 = t510;
    *(uint8_t*)0x7fff001fed55 = t511;
    *(uint8_t*)0x7fff001fed54 = t512;
    *(uint8_t*)0x7fff001fed53 = t513;
    *(uint8_t*)0x7fff001fed52 = t514;
    *(uint8_t*)0x7fff001fed51 = t515;
    *(uint64_t*)0x7fff001fed50 = v3100;

    // 0x140e538e5: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t516;
    *(uint8_t*)0x7fff001fed06 = t517;
    *(uint8_t*)0x7fff001fed05 = t518;
    *(uint8_t*)0x7fff001fed04 = t519;
    *(uint8_t*)0x7fff001fed03 = t520;
    *(uint8_t*)0x7fff001fed02 = t521;
    *(uint8_t*)0x7fff001fed01 = t522;
    *(uint64_t*)0x7fff001fed00 = v3113;

    // 0x140e538f1: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3126;

    // 0x140e538fd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t523;
    *(uint8_t*)0x7fff001fecf6 = t524;
    *(uint8_t*)0x7fff001fecf5 = t525;
    *(uint8_t*)0x7fff001fecf4 = t526;
    *(uint8_t*)0x7fff001fecf3 = t527;
    *(uint8_t*)0x7fff001fecf2 = t528;
    *(uint8_t*)0x7fff001fecf1 = t529;
    *(uint64_t*)0x7fff001fecf0 = v3139;

    // 0x140e5390c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t530;
    *(uint8_t*)0x7fff001fed0e = t531;
    *(uint8_t*)0x7fff001fed0d = t532;
    *(uint8_t*)0x7fff001fed0c = t533;
    *(uint8_t*)0x7fff001fed0b = t534;
    *(uint8_t*)0x7fff001fed0a = t535;
    *(uint8_t*)0x7fff001fed09 = t536;
    *(uint64_t*)0x7fff001fed08 = v3152;

    // 0x140e5391b: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3165;

    // 0x140e5392a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t537;
    *(uint8_t*)0x7fff001fecee = t538;
    *(uint8_t*)0x7fff001feced = t539;
    *(uint8_t*)0x7fff001fecec = t540;
    *(uint8_t*)0x7fff001feceb = t541;
    *(uint8_t*)0x7fff001fecea = t542;
    *(uint8_t*)0x7fff001fece9 = t543;
    *(uint64_t*)0x7fff001fece8 = v3178;

    // 0x140e53939: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3191;

    // 0x140e53948: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t544;
    *(uint8_t*)0x7fff001fece6 = t545;
    *(uint8_t*)0x7fff001fece5 = t546;
    *(uint8_t*)0x7fff001fece4 = t547;
    *(uint8_t*)0x7fff001fece3 = t548;
    *(uint8_t*)0x7fff001fece2 = t549;
    *(uint8_t*)0x7fff001fece1 = t550;
    *(uint64_t*)0x7fff001fece0 = v3204;

    // 0x140e53957: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t551;
    *(uint8_t*)0x7fff001fecde = t552;
    *(uint8_t*)0x7fff001fecdd = t553;
    *(uint8_t*)0x7fff001fecdc = t554;
    *(uint8_t*)0x7fff001fecdb = t555;
    *(uint8_t*)0x7fff001fecda = t556;
    *(uint8_t*)0x7fff001fecd9 = t557;
    *(uint64_t*)0x7fff001fecd8 = v3217;

    // 0x140e53966: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t558;
    *(uint8_t*)0x7fff001fecd6 = t559;
    *(uint8_t*)0x7fff001fecd5 = t560;
    *(uint8_t*)0x7fff001fecd4 = t561;
    *(uint8_t*)0x7fff001fecd3 = t562;
    *(uint8_t*)0x7fff001fecd2 = t563;
    *(uint8_t*)0x7fff001fecd1 = t564;
    *(uint64_t*)0x7fff001fecd0 = v3230;

    // 0x140e53975: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t565;
    *(uint8_t*)0x7fff001fecce = t566;
    *(uint8_t*)0x7fff001feccd = t567;
    *(uint8_t*)0x7fff001feccc = t568;
    *(uint8_t*)0x7fff001feccb = t569;
    *(uint8_t*)0x7fff001fecca = t570;
    *(uint8_t*)0x7fff001fecc9 = t571;
    *(uint64_t*)0x7fff001fecc8 = v3243;

    // 0x140e53980: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3256;

    // 0x140e539ac: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3284;

    // 0x140e539c3: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3314;

    // 0x140e539cd: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3275;

    // 0x140e539e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t572;
    *(uint8_t*)0x7fff001fee06 = t573;
    *(uint8_t*)0x7fff001fee05 = t574;
    *(uint8_t*)0x7fff001fee04 = t575;
    *(uint8_t*)0x7fff001fee03 = t576;
    *(uint8_t*)0x7fff001fee02 = t577;
    *(uint8_t*)0x7fff001fee01 = t578;
    *(uint64_t*)0x7fff001fee00 = v3356;

    // 0x140e539eb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2864;

    // 0x140e539f9: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v2883;

    // 0x140e53a1a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t579;
    *(uint8_t*)0x7fff001fed4e = t580;
    *(uint8_t*)0x7fff001fed4d = t581;
    *(uint8_t*)0x7fff001fed4c = t582;
    *(uint8_t*)0x7fff001fed4b = t583;
    *(uint8_t*)0x7fff001fed4a = t584;
    *(uint8_t*)0x7fff001fed49 = t585;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x140e53a24: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t586;
    *(uint8_t*)0x7fff001fed96 = t587;
    *(uint8_t*)0x7fff001fed95 = t588;
    *(uint8_t*)0x7fff001fed94 = t589;
    *(uint8_t*)0x7fff001fed93 = t590;
    *(uint8_t*)0x7fff001fed92 = t591;
    *(uint8_t*)0x7fff001fed91 = t592;
    *(uint64_t*)0x7fff001fed90 = v3458;

    // 0x140e53a3b: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3302;

    // 0x140e53a94: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140e53aaf: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140e53ac5: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140e53acc: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3688;

    // 0x140e53ada: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t593;
    *(uint8_t*)0x7fff001fee2e = t594;
    *(uint8_t*)0x7fff001fee2d = t595;
    *(uint8_t*)0x7fff001fee2c = t596;
    *(uint8_t*)0x7fff001fee2b = t597;
    *(uint8_t*)0x7fff001fee2a = t598;
    *(uint8_t*)0x7fff001fee29 = t599;
    *(uint64_t*)0x7fff001fee28 = v3705;

    // 0x140e53ae6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3663;

    // 0x140e53b0c: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v3667;

    // 0x140e53b1a: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b21: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140e53b2b: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b66: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b71: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53b81: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53ba4: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53be7: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4006;

    // 0x140e53bf7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4149;

    // 0x140e53c01: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4002;

    // 0x140e53c19: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4208;

    // 0x140e53c3c: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53c45: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53c6f: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53c85: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53d97: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53da4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4731;

    // 0x140e53db0: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t600;
    *(uint8_t*)0x7fff001fed1e = t601;
    *(uint8_t*)0x7fff001fed1d = t602;
    *(uint8_t*)0x7fff001fed1c = t603;
    *(uint8_t*)0x7fff001fed1b = t604;
    *(uint8_t*)0x7fff001fed1a = t605;
    *(uint8_t*)0x7fff001fed19 = t606;
    *(uint64_t*)0x7fff001fed18 = v4751;

    // 0x140e53dbe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t607;
    *(uint8_t*)0x7fff001fedbe = t608;
    *(uint8_t*)0x7fff001fedbd = t609;
    *(uint8_t*)0x7fff001fedbc = t610;
    *(uint8_t*)0x7fff001fedbb = t611;
    *(uint8_t*)0x7fff001fedba = t612;
    *(uint8_t*)0x7fff001fedb9 = t613;
    *(uint64_t*)0x7fff001fedb8 = v4768;

    // 0x140e53dca: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t614;
    *(uint8_t*)0x7fff001fed26 = t615;
    *(uint8_t*)0x7fff001fed25 = t616;
    *(uint8_t*)0x7fff001fed24 = t617;
    *(uint8_t*)0x7fff001fed23 = t618;
    *(uint8_t*)0x7fff001fed22 = t619;
    *(uint8_t*)0x7fff001fed21 = t620;
    *(uint64_t*)0x7fff001fed20 = v4789;

    // 0x140e53dde: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t621;
    *(uint8_t*)0x7fff001fed5e = t622;
    *(uint8_t*)0x7fff001fed5d = t623;
    *(uint8_t*)0x7fff001fed5c = t624;
    *(uint8_t*)0x7fff001fed5b = t625;
    *(uint8_t*)0x7fff001fed5a = t626;
    *(uint8_t*)0x7fff001fed59 = t627;
    *(uint64_t*)0x7fff001fed58 = v4814;

    // 0x140e53e2c: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e36: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e62: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e6d: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e7e: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53e89: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53ee6: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53efe: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f25: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f2c: test r11w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f39: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e53f40: test r12w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54048: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5409b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5766;

    // 0x140e54159: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5989;

    // 0x140e54190: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5695;

    // 0x140e54277: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6349;

    // 0x140e5427e: mov dword ptr [rbp - 0x98], r9d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140e5428e: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140e54298: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6403;

    // 0x140e542a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6420;

    // 0x140e542c1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t628;
    *(uint8_t*)0x7fff001fee26 = t629;
    *(uint8_t*)0x7fff001fee25 = t630;
    *(uint8_t*)0x7fff001fee24 = t631;
    *(uint8_t*)0x7fff001fee23 = t632;
    *(uint8_t*)0x7fff001fee22 = t633;
    *(uint8_t*)0x7fff001fee21 = t634;
    *(uint64_t*)0x7fff001fee20 = v6450;

    // 0x140e542fc: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54306: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54344: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5434f: test edi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5435f: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54381: test esi, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e543ba: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140e543c3: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6716;

    // 0x140e543cf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6859;

    // 0x140e543d5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6712;

    // 0x140e543e8: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6914;

    // 0x140e5440b: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54413: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5443a: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54451: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54561: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54571: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7444;

    // 0x140e5457d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v7464;

    // 0x140e54588: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t642;
    *(uint8_t*)0x7fff001fed5e = t643;
    *(uint8_t*)0x7fff001fed5d = t644;
    *(uint8_t*)0x7fff001fed5c = t645;
    *(uint8_t*)0x7fff001fed5b = t646;
    *(uint8_t*)0x7fff001fed5a = t647;
    *(uint8_t*)0x7fff001fed59 = t648;
    *(uint64_t*)0x7fff001fed58 = v7481;

    // 0x140e545a6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t649;
    *(uint8_t*)0x7fff001fee1e = t650;
    *(uint8_t*)0x7fff001fee1d = t651;
    *(uint8_t*)0x7fff001fee1c = t652;
    *(uint8_t*)0x7fff001fee1b = t653;
    *(uint8_t*)0x7fff001fee1a = t654;
    *(uint8_t*)0x7fff001fee19 = t655;
    *(uint64_t*)0x7fff001fee18 = v7512;

    // 0x140e545b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7535;

    // 0x140e545d3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t656;
    *(uint8_t*)0x7fff001fed6e = t657;
    *(uint8_t*)0x7fff001fed6d = t658;
    *(uint8_t*)0x7fff001fed6c = t659;
    *(uint8_t*)0x7fff001fed6b = t660;
    *(uint8_t*)0x7fff001fed6a = t661;
    *(uint8_t*)0x7fff001fed69 = t662;
    *(uint64_t*)0x7fff001fed68 = v7565;

    // 0x140e545df: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t663;
    *(uint8_t*)0x7fff001fee2e = t664;
    *(uint8_t*)0x7fff001fee2d = t665;
    *(uint8_t*)0x7fff001fee2c = t666;
    *(uint8_t*)0x7fff001fee2b = t667;
    *(uint8_t*)0x7fff001fee2a = t668;
    *(uint8_t*)0x7fff001fee29 = t669;
    *(uint64_t*)0x7fff001fee28 = v7584;

    // 0x140e5462f: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54639: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54663: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5466d: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5467e: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54689: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e546e0: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e546f6: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e5471d: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54723: test r9w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54730: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54737: test r12w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54842: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e548fa: cmp dil, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54902: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54929: cmp r8b, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54933: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e549aa: mov ebx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140e549af: mov edx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x140e549b7: mov edi, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x140e549bb: mov r8d, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x140e549c1: mov edx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140e549d0: mov ebx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140e549d5: cmp dil, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e549dc: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e549ea: mov ebx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140e549ef: lea edi, [rax + 0x10]
    *(bytes<0>*)<sym> = t674;

    // 0x140e54a06: cmp dil, 1
    *(bytes<0>*)<sym> = t675;

    // 0x140e54a0c: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e54a1d: mov byte ptr [rcx + rsi], al
    *(uint8_t*)0x6 = t676;
    *(uint8_t*)0x6 = t676;

    // 0x140e54a81: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fecc0 = v9279;

    // 0x140e54b49: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9508;

    // 0x140e54b55: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9525;

    // 0x140e54b61: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9542;

    // 0x140e54b6d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xc0;
    *(uint8_t*)0x7fff001fed96 = 0xad;
    *(uint8_t*)0x7fff001fed95 = 0x8d;
    *(uint8_t*)0x7fff001fed94 = 0x9d;
    *(uint8_t*)0x7fff001fed93 = 0xd2;
    *(uint8_t*)0x7fff001fed92 = 0xb;
    *(uint8_t*)0x7fff001fed91 = 0x1b;
    *(uint64_t*)0x7fff001fed90 = v9559;

    // 0x140e54b7f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9578;

    // 0x140e54c8f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9898;

    // 0x140e54d77: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v10159;

    // 0x140e54d88: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10179;

    // 0x140e54d92: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v10198;

    // 0x140e54d99: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v10217;

    // 0x140e54dee: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x102e6bc6d9397d92;

    // 0x140e54dfc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10333;

    // 0x140e54ebd: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v10548;

    // 0x140e54ee3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc3 = 0xd2;
    *(uint8_t*)0x7fff001fedc2 = 0xb;
    *(uint8_t*)0x7fff001fedc1 = 0x1b;
    *(uint64_t*)0x7fff001fedc0 = v10589;

    // 0x140e54ef5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v10604;

    // 0x140e54f32: mov qword ptr [rcx + rsi], rdi
    *(uint64_t*)0x7fff001fecc0 = v10661;

    // 0x140e54f4f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f3bf35b3562a5f7;

    // 0x140e54f62: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10717;

    // 0x140e54f95: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v10788;

    // 0x140e55078: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11052;

    // 0x140e550c2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb710e1c9c0691df5;

    // 0x140e550d6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11159;

    // 0x140e5527a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t677;
    *(uint8_t*)0x7fff001fedd6 = t678;
    *(uint8_t*)0x7fff001fedd5 = t679;
    *(uint8_t*)0x7fff001fedd4 = t680;
    *(uint8_t*)0x7fff001fedd3 = t681;
    *(uint8_t*)0x7fff001fedd2 = t682;
    *(uint8_t*)0x7fff001fedd1 = t683;
    *(uint64_t*)0x7fff001fedd0 = v11652;

    // 0x140e5529a: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v11599;

    // 0x140e552ab: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11729;

    // 0x140e552e9: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11821;

    // 0x140e55310: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = 0x2b;
    *(uint8_t*)0x7fff001fee46 = 0x63;
    *(uint8_t*)0x7fff001fee45 = 0x25;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0xc8;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0xa4;
    *(uint64_t*)0x7fff001fee40 = v11737;

    // 0x140e55313: mov qword ptr [r15 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t684;
    *(uint8_t*)0x7fff001fee4e = t685;
    *(uint8_t*)0x7fff001fee4d = t686;
    *(uint8_t*)0x7fff001fee4c = t687;
    *(uint8_t*)0x7fff001fee4b = t688;
    *(uint8_t*)0x7fff001fee4a = t689;
    *(uint8_t*)0x7fff001fee49 = t690;
    *(uint64_t*)0x7fff001fee48 = v11870;

    // 0x140e5531e: mov eax, r11d
    *(bytes<0>*)<sym> = t691;

    // 0x140e55321: and eax, 0x418a83f6
    *(bytes<0>*)<sym> = t692;

    // 0x140e55326: add eax, eax
    *(bytes<0>*)<sym> = t693;

    // 0x140e55357: and eax, 0x2709d22d
    *(bytes<0>*)<sym> = t694;

    // 0x140e5535c: cmp r9, rdi
    *(bytes<0>*)<sym> = t695;

    // 0x140e5535f: adc edx, 0
    *(bytes<0>*)<sym> = t696;

    // 0x140e55365: cmp r9, r8
    *(bytes<0>*)<sym> = t697;

    // 0x140e55368: sbb edx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x140e5536a: add edx, 0x1384e916
    *(bytes<0>*)<sym> = t699;

    // 0x140e55381: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v11868;

    // 0x140e5538f: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t700;
    *(uint8_t*)0x7fff001fee76 = t701;
    *(uint8_t*)0x7fff001fee75 = t702;
    *(uint8_t*)0x7fff001fee74 = t703;
    *(uint8_t*)0x7fff001fee73 = t704;
    *(uint8_t*)0x7fff001fee72 = t705;
    *(uint8_t*)0x7fff001fee71 = t706;
    *(uint64_t*)0x7fff001fee70 = v12062;

    // 0x140e553ab: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12097;

    // 0x140e553c3: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t707;
    *(uint8_t*)0x7fff001fee96 = t708;
    *(uint8_t*)0x7fff001fee95 = t709;
    *(uint8_t*)0x7fff001fee94 = t710;
    *(uint8_t*)0x7fff001fee93 = t711;
    *(uint8_t*)0x7fff001fee92 = t712;
    *(uint8_t*)0x7fff001fee91 = t713;
    *(uint64_t*)0x7fff001fee90 = v12132;

    // 0x140e553e2: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t714;
    *(uint8_t*)0x7fff001feece = t715;
    *(uint8_t*)0x7fff001feecd = t716;
    *(uint8_t*)0x7fff001feecc = t717;
    *(uint8_t*)0x7fff001feecb = t718;
    *(uint8_t*)0x7fff001feeca = t719;
    *(uint8_t*)0x7fff001feec9 = t720;
    *(uint64_t*)0x7fff001feec8 = v12187;

    // 0x140e55405: mov qword ptr [r15 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12218;

    // 0x140e5543e: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v12310;

    // 0x140e55499: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12400;

    // 0x140e554b5: mov qword ptr [r15 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t728;
    *(uint8_t*)0x7fff001fef3e = t729;
    *(uint8_t*)0x7fff001fef3d = t730;
    *(uint8_t*)0x7fff001fef3c = t731;
    *(uint8_t*)0x7fff001fef3b = t732;
    *(uint8_t*)0x7fff001fef3a = t733;
    *(uint8_t*)0x7fff001fef39 = t734;
    *(uint64_t*)0x7fff001fef38 = v12435;

    // 0x140e554d1: mov qword ptr [r15 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t735;
    *(uint8_t*)0x7fff001fef66 = t736;
    *(uint8_t*)0x7fff001fef65 = t737;
    *(uint8_t*)0x7fff001fef64 = t738;
    *(uint8_t*)0x7fff001fef63 = t739;
    *(uint8_t*)0x7fff001fef62 = t740;
    *(uint8_t*)0x7fff001fef61 = t741;
    *(uint64_t*)0x7fff001fef60 = v12470;

    // 0x140e555b6: mov qword ptr [r15 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t742;
    *(uint8_t*)0x7fff001fef96 = t743;
    *(uint8_t*)0x7fff001fef95 = t744;
    *(uint8_t*)0x7fff001fef94 = t745;
    *(uint8_t*)0x7fff001fef93 = t746;
    *(uint8_t*)0x7fff001fef92 = t747;
    *(uint8_t*)0x7fff001fef91 = t748;
    *(uint64_t*)0x7fff001fef90 = v12690;

    // 0x140e555d2: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t749;
    *(uint8_t*)0x7fff001fef9e = t750;
    *(uint8_t*)0x7fff001fef9d = t751;
    *(uint8_t*)0x7fff001fef9c = t752;
    *(uint8_t*)0x7fff001fef9b = t753;
    *(uint8_t*)0x7fff001fef9a = t754;
    *(uint8_t*)0x7fff001fef99 = t755;
    *(uint64_t*)0x7fff001fef98 = v12725;

    // 0x140e555f5: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t756;
    *(uint8_t*)0x7fff001fefb6 = t757;
    *(uint8_t*)0x7fff001fefb5 = t758;
    *(uint8_t*)0x7fff001fefb4 = t759;
    *(uint8_t*)0x7fff001fefb3 = t760;
    *(uint8_t*)0x7fff001fefb2 = t761;
    *(uint8_t*)0x7fff001fefb1 = t762;
    *(uint64_t*)0x7fff001fefb0 = v12760;

    // 0x140e55629: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x6d;
    *(uint8_t*)0x7fff001fefde = 0x9c;
    *(uint8_t*)0x7fff001fefdd = 0x7c;
    *(uint8_t*)0x7fff001fefdc = 0xf6;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0x33;
    *(uint8_t*)0x7fff001fefd9 = 0xce;
    *(uint64_t*)0x7fff001fefd8 = v12835;

    // 0x140e55669: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x67;
    *(uint8_t*)0x7fff001fefe6 = 0x73;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x53;
    *(uint8_t*)0x7fff001fefe3 = 0xb2;
    *(uint8_t*)0x7fff001fefe2 = 0xcc;
    *(uint8_t*)0x7fff001fefe1 = 0xb2;
    *(uint64_t*)0x7fff001fefe0 = v12897;

    // 0x140e556a8: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xaf;
    *(uint64_t*)0x7fff001fefe8 = v12952;

    // 0x141427c02: push rbp
    *(uint8_t*)0x7fff001fee37 = t763;
    *(uint8_t*)0x7fff001fee36 = t764;
    *(uint8_t*)0x7fff001fee35 = t765;
    *(uint8_t*)0x7fff001fee34 = t766;
    *(uint8_t*)0x7fff001fee33 = t767;
    *(uint8_t*)0x7fff001fee32 = t768;
    *(uint8_t*)0x7fff001fee31 = t769;
    *(uint64_t*)0x7fff001fee30 = v13095;

    // 0x141427c3c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x173b4f2f67d51073;

    // 0x141427c42: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141427c55: cmp r14, rax
    *(bytes<0>*)<sym> = 0x173b4f2f67d51074;

    // 0x141427c61: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t770;
    *(uint8_t*)0x7fff001fed9e = t771;
    *(uint8_t*)0x7fff001fed9d = t772;
    *(uint8_t*)0x7fff001fed9c = t773;
    *(uint8_t*)0x7fff001fed9b = t774;
    *(uint8_t*)0x7fff001fed9a = t775;
    *(uint8_t*)0x7fff001fed99 = t776;
    *(uint64_t*)0x7fff001fed98 = v13187;

    // 0x141427c7b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfe70f0978f3dda36;

    // 0x141427c81: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t777;
    *(uint8_t*)0x7fff001fed2e = t778;
    *(uint8_t*)0x7fff001fed2d = t779;
    *(uint8_t*)0x7fff001fed2c = t780;
    *(uint8_t*)0x7fff001fed2b = t781;
    *(uint8_t*)0x7fff001fed2a = t782;
    *(uint8_t*)0x7fff001fed29 = t783;
    *(uint64_t*)0x7fff001fed28 = v13122;

    // 0x141427c8f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t784;
    *(uint8_t*)0x7fff001fedee = t785;
    *(uint8_t*)0x7fff001feded = t786;
    *(uint8_t*)0x7fff001fedec = t787;
    *(uint8_t*)0x7fff001fedeb = t788;
    *(uint8_t*)0x7fff001fedea = t789;
    *(uint8_t*)0x7fff001fede9 = t790;
    *(uint64_t*)0x7fff001fede8 = v13238;

    // 0x141427c9d: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v13223;

    // 0x141427ca4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t791;
    *(uint8_t*)0x7fff001fee1e = t792;
    *(uint8_t*)0x7fff001fee1d = t793;
    *(uint8_t*)0x7fff001fee1c = t794;
    *(uint8_t*)0x7fff001fee1b = t795;
    *(uint8_t*)0x7fff001fee1a = t796;
    *(uint8_t*)0x7fff001fee19 = t797;
    *(uint64_t*)0x7fff001fee18 = v13282;

    // 0x141427cb4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x90212f18f14a0fae;

    // 0x141427cc0: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t798;
    *(uint8_t*)0x7fff001fede6 = t799;
    *(uint8_t*)0x7fff001fede5 = t800;
    *(uint8_t*)0x7fff001fede4 = t801;
    *(uint8_t*)0x7fff001fede3 = t802;
    *(uint8_t*)0x7fff001fede2 = t803;
    *(uint8_t*)0x7fff001fede1 = t804;
    *(uint64_t*)0x7fff001fede0 = v13140;

    // 0x141427ce2: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v13362;

    // 0x141427cfc: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v13185;

    // 0x141427d27: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v13360;

    // 0x141427d3e: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13318;

    // 0x141427d65: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t805;
    *(uint8_t*)0x7fff001fecfe = t806;
    *(uint8_t*)0x7fff001fecfd = t807;
    *(uint8_t*)0x7fff001fecfc = t808;
    *(uint8_t*)0x7fff001fecfb = t809;
    *(uint8_t*)0x7fff001fecfa = t810;
    *(uint8_t*)0x7fff001fecf9 = t811;
    *(uint64_t*)0x7fff001fecf8 = v13545;

    // 0x141427d74: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xb8;
    *(uint8_t*)0x7fff001fecf6 = 0xce;
    *(uint8_t*)0x7fff001fecf5 = 0xef;
    *(uint8_t*)0x7fff001fecf4 = 0xb5;
    *(uint8_t*)0x7fff001fecf3 = 0x8;
    *(uint8_t*)0x7fff001fecf2 = 0x7c;
    *(uint8_t*)0x7fff001fecf1 = 0xc4;
    *(uint64_t*)0x7fff001fecf0 = v13564;

    // 0x141427d8e: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v13585;

    // 0x141427da5: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t812;
    *(uint8_t*)0x7fff001fee16 = t813;
    *(uint8_t*)0x7fff001fee15 = t814;
    *(uint8_t*)0x7fff001fee14 = t815;
    *(uint8_t*)0x7fff001fee13 = t816;
    *(uint8_t*)0x7fff001fee12 = t817;
    *(uint8_t*)0x7fff001fee11 = t818;
    *(uint64_t*)0x7fff001fee10 = v13615;

    // 0x141427db9: mov ecx, r10d
    *(bytes<0>*)<sym> = t819;

    // 0x141427dbc: and ecx, ebx
    *(bytes<0>*)<sym> = t820;

    // 0x141427dbe: lea edx, [r10 + 4]
    *(bytes<0>*)<sym> = t821;

    // 0x141427dc2: and edx, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x141427dcb: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t823;
    *(uint8_t*)0x7fff001fed4e = t824;
    *(uint8_t*)0x7fff001fed4d = t825;
    *(uint8_t*)0x7fff001fed4c = t826;
    *(uint8_t*)0x7fff001fed4b = t827;
    *(uint8_t*)0x7fff001fed4a = t828;
    *(uint8_t*)0x7fff001fed49 = t829;
    *(uint64_t*)0x7fff001fed48 = v13668;

    // 0x141427dd2: mov edi, r8d
    *(bytes<0>*)<sym> = t830;

    // 0x141427dd5: and edi, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x141427ddd: cmp edx, ecx
    *(bytes<0>*)<sym> = t832;

    // 0x141427ddf: mov ecx, r8d
    *(bytes<0>*)<sym> = t830;

    // 0x141427de2: adc ecx, 0
    *(bytes<0>*)<sym> = t833;

    // 0x141427dee: and ebx, r9d
    *(bytes<0>*)<sym> = t834;

    // 0x141427df5: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t835;
    *(uint8_t*)0x7fff001fed56 = t836;
    *(uint8_t*)0x7fff001fed55 = t837;
    *(uint8_t*)0x7fff001fed54 = t838;
    *(uint8_t*)0x7fff001fed53 = t839;
    *(uint8_t*)0x7fff001fed52 = t840;
    *(uint8_t*)0x7fff001fed51 = t841;
    *(uint64_t*)0x7fff001fed50 = v13743;

    // 0x141427dfc: cmp ebx, edi
    *(bytes<0>*)<sym> = t842;

    // 0x141427e02: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x2b;
    *(uint8_t*)0x7fff001fece6 = 0x63;
    *(uint8_t*)0x7fff001fece5 = 0x25;
    *(uint8_t*)0x7fff001fece4 = 0x56;
    *(uint8_t*)0x7fff001fece3 = 0xc8;
    *(uint8_t*)0x7fff001fece2 = 0x3b;
    *(uint8_t*)0x7fff001fece1 = 0xa4;
    *(uint64_t*)0x7fff001fece0 = v13769;

    // 0x141427e0e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t843;
    *(uint8_t*)0x7fff001fecce = t844;
    *(uint8_t*)0x7fff001feccd = t845;
    *(uint8_t*)0x7fff001feccc = t846;
    *(uint8_t*)0x7fff001feccb = t847;
    *(uint8_t*)0x7fff001fecca = t848;
    *(uint8_t*)0x7fff001fecc9 = t849;
    *(uint64_t*)0x7fff001fecc8 = v13782;

    // 0x141427e1a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t850;
    *(uint8_t*)0x7fff001fecc6 = t851;
    *(uint8_t*)0x7fff001fecc5 = t852;
    *(uint8_t*)0x7fff001fecc4 = t853;
    *(uint8_t*)0x7fff001fecc3 = t854;
    *(uint8_t*)0x7fff001fecc2 = t855;
    *(uint8_t*)0x7fff001fecc1 = t856;
    *(uint64_t*)0x7fff001fecc0 = v13795;

    // 0x141427e29: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t857;
    *(uint8_t*)0x7fff001fed3e = t858;
    *(uint8_t*)0x7fff001fed3d = t859;
    *(uint8_t*)0x7fff001fed3c = t860;
    *(uint8_t*)0x7fff001fed3b = t861;
    *(uint8_t*)0x7fff001fed3a = t862;
    *(uint8_t*)0x7fff001fed39 = t863;
    *(uint64_t*)0x7fff001fed38 = v13808;

    // 0x141427e38: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v13821;

    // 0x141427e47: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13834;

    // 0x141427e56: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t864;
    *(uint8_t*)0x7fff001fed06 = t865;
    *(uint8_t*)0x7fff001fed05 = t866;
    *(uint8_t*)0x7fff001fed04 = t867;
    *(uint8_t*)0x7fff001fed03 = t868;
    *(uint8_t*)0x7fff001fed02 = t869;
    *(uint8_t*)0x7fff001fed01 = t870;
    *(uint64_t*)0x7fff001fed00 = v13847;

    // 0x141427e65: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t871;
    *(uint8_t*)0x7fff001fecee = t872;
    *(uint8_t*)0x7fff001feced = t873;
    *(uint8_t*)0x7fff001fecec = t874;
    *(uint8_t*)0x7fff001feceb = t875;
    *(uint8_t*)0x7fff001fecea = t876;
    *(uint8_t*)0x7fff001fece9 = t877;
    *(uint64_t*)0x7fff001fece8 = v13860;

    // 0x141427e74: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t878;
    *(uint8_t*)0x7fff001fecae = t879;
    *(uint8_t*)0x7fff001fecad = t880;
    *(uint8_t*)0x7fff001fecac = t881;
    *(uint8_t*)0x7fff001fecab = t882;
    *(uint8_t*)0x7fff001fecaa = t883;
    *(uint8_t*)0x7fff001feca9 = t884;
    *(uint64_t*)0x7fff001feca8 = v13873;

    // 0x141427e83: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t885;
    *(uint8_t*)0x7fff001fecb6 = t886;
    *(uint8_t*)0x7fff001fecb5 = t887;
    *(uint8_t*)0x7fff001fecb4 = t888;
    *(uint8_t*)0x7fff001fecb3 = t889;
    *(uint8_t*)0x7fff001fecb2 = t890;
    *(uint8_t*)0x7fff001fecb1 = t891;
    *(uint64_t*)0x7fff001fecb0 = v13886;

    // 0x141427e9e: mov eax, r10d
    *(bytes<0>*)<sym> = t892;

    // 0x141427ea5: movzx eax, ax
    *(bytes<0>*)<sym> = t893;
    *(bytes<0>*)<sym> = t894;

    // 0x141427ebc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t895;
    *(uint8_t*)0x7fff001fedbe = t896;
    *(uint8_t*)0x7fff001fedbd = t897;
    *(uint8_t*)0x7fff001fedbc = t898;
    *(uint8_t*)0x7fff001fedbb = t899;
    *(uint8_t*)0x7fff001fedba = t900;
    *(uint8_t*)0x7fff001fedb9 = t901;
    *(uint64_t*)0x7fff001fedb8 = v13938;

    // 0x141427edb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t902;
    *(uint8_t*)0x7fff001fed5e = t903;
    *(uint8_t*)0x7fff001fed5d = t904;
    *(uint8_t*)0x7fff001fed5c = t905;
    *(uint8_t*)0x7fff001fed5b = t906;
    *(uint8_t*)0x7fff001fed5a = t907;
    *(uint8_t*)0x7fff001fed59 = t908;
    *(uint64_t*)0x7fff001fed58 = v13970;

    // 0x141427eef: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t909;
    *(uint8_t*)0x7fff001fed6e = t910;
    *(uint8_t*)0x7fff001fed6d = t911;
    *(uint8_t*)0x7fff001fed6c = t912;
    *(uint8_t*)0x7fff001fed6b = t913;
    *(uint8_t*)0x7fff001fed6a = t914;
    *(uint8_t*)0x7fff001fed69 = t915;
    *(uint64_t*)0x7fff001fed68 = v13991;

    // 0x141427f16: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t916;
    *(uint8_t*)0x7fff001fee06 = t917;
    *(uint8_t*)0x7fff001fee05 = t918;
    *(uint8_t*)0x7fff001fee04 = t919;
    *(uint8_t*)0x7fff001fee03 = t920;
    *(uint8_t*)0x7fff001fee02 = t921;
    *(uint8_t*)0x7fff001fee01 = t922;
    *(uint64_t*)0x7fff001fee00 = v14054;

    // 0x141427f24: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0x73;
    *(uint8_t*)0x7fff001feddd = 0x3a;
    *(uint8_t*)0x7fff001feddc = 0x53;
    *(uint8_t*)0x7fff001feddb = 0xb2;
    *(uint8_t*)0x7fff001fedda = 0xcc;
    *(uint8_t*)0x7fff001fedd9 = 0xb2;
    *(uint64_t*)0x7fff001fedd8 = v13124;

    // 0x141427f98: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v13901;

    // 0x141427faa: mov dword ptr [rbp - 0x118], edx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141427fbe: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t923;
    *(uint8_t*)0x7fff001fee1e = t924;
    *(uint8_t*)0x7fff001fee1d = t925;
    *(uint8_t*)0x7fff001fee1c = t926;
    *(uint8_t*)0x7fff001fee1b = t927;
    *(uint8_t*)0x7fff001fee1a = t928;
    *(uint8_t*)0x7fff001fee19 = t929;
    *(uint64_t*)0x7fff001fee18 = v14276;

    // 0x141427fcb: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v13905;

    // 0x141427ff7: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v14216;

    // 0x141428000: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428009: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142802c: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v13085;

    // 0x14142804f: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142805a: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142806b: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142808e: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414280c3: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v14579;

    // 0x1414280d0: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v14681;

    // 0x1414280e3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14727;

    // 0x1414280ed: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v14575;

    // 0x14142810b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v14788;

    // 0x14142812b: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428134: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142815e: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428174: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428286: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428293: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15309;

    // 0x1414282a3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t930;
    *(uint8_t*)0x7fff001fed7e = t931;
    *(uint8_t*)0x7fff001fed7d = t932;
    *(uint8_t*)0x7fff001fed7c = t933;
    *(uint8_t*)0x7fff001fed7b = t934;
    *(uint8_t*)0x7fff001fed7a = t935;
    *(uint8_t*)0x7fff001fed79 = t936;
    *(uint64_t*)0x7fff001fed78 = v15333;

    // 0x1414282c0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t937;
    *(uint8_t*)0x7fff001fed8e = t938;
    *(uint8_t*)0x7fff001fed8d = t939;
    *(uint8_t*)0x7fff001fed8c = t940;
    *(uint8_t*)0x7fff001fed8b = t941;
    *(uint8_t*)0x7fff001fed8a = t942;
    *(uint8_t*)0x7fff001fed89 = t943;
    *(uint64_t*)0x7fff001fed88 = v15372;

    // 0x1414282ca: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t944;
    *(uint8_t*)0x7fff001fed86 = t945;
    *(uint8_t*)0x7fff001fed85 = t946;
    *(uint8_t*)0x7fff001fed84 = t947;
    *(uint8_t*)0x7fff001fed83 = t948;
    *(uint8_t*)0x7fff001fed82 = t949;
    *(uint8_t*)0x7fff001fed81 = t950;
    *(uint64_t*)0x7fff001fed80 = v15387;

    // 0x1414282d4: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t951;
    *(uint8_t*)0x7fff001fedee = t952;
    *(uint8_t*)0x7fff001feded = t953;
    *(uint8_t*)0x7fff001fedec = t954;
    *(uint8_t*)0x7fff001fedeb = t955;
    *(uint8_t*)0x7fff001fedea = t956;
    *(uint8_t*)0x7fff001fede9 = t957;
    *(uint64_t*)0x7fff001fede8 = v15406;

    // 0x1414282e6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t958;
    *(uint8_t*)0x7fff001fedce = t959;
    *(uint8_t*)0x7fff001fedcd = t960;
    *(uint8_t*)0x7fff001fedcc = t961;
    *(uint8_t*)0x7fff001fedcb = t962;
    *(uint8_t*)0x7fff001fedca = t963;
    *(uint8_t*)0x7fff001fedc9 = t964;
    *(uint64_t*)0x7fff001fedc8 = v15427;

    // 0x141428332: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142833d: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428376: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15626;

    // 0x14142838d: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x141428393: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414283a0: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414283b4: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414283c3: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428401: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15862;

    // 0x141428414: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15891;

    // 0x141428418: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142842c: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142843b: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142844d: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414284c7: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414284d0: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414284fc: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428521: cmp r14w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142856c: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142857d: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428586: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142868a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414286d4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16863;

    // 0x141428795: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v17086;

    // 0x1414287df: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17010;

    // 0x14142880d: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t965;
    *(uint8_t*)0x7fff001fee16 = t966;
    *(uint8_t*)0x7fff001fee15 = t967;
    *(uint8_t*)0x7fff001fee14 = t968;
    *(uint8_t*)0x7fff001fee13 = t969;
    *(uint8_t*)0x7fff001fee12 = t970;
    *(uint8_t*)0x7fff001fee11 = t971;
    *(uint64_t*)0x7fff001fee10 = v17228;

    // 0x1414288dc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17502;

    // 0x1414288ed: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v17519;

    // 0x1414288fe: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v17539;

    // 0x141428908: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t972;
    *(uint8_t*)0x7fff001fee1e = t973;
    *(uint8_t*)0x7fff001fee1d = t974;
    *(uint8_t*)0x7fff001fee1c = t975;
    *(uint8_t*)0x7fff001fee1b = t976;
    *(uint8_t*)0x7fff001fee1a = t977;
    *(uint8_t*)0x7fff001fee19 = t978;
    *(uint64_t*)0x7fff001fee18 = v17558;

    // 0x14142893b: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v17464;

    // 0x141428944: cmp ax, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142894e: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142898b: cmp r14w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428996: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414289a7: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414289ca: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428a04: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v17827;

    // 0x141428a0e: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v17929;

    // 0x141428a17: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141428a21: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v17977;

    // 0x141428a2e: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v17823;

    // 0x141428a4e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v18040;

    // 0x141428a64: cmp dx, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428a79: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428a9f: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428aa6: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ab1: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ab8: test bx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428bbd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428bcd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18564;

    // 0x141428bd9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t979;
    *(uint8_t*)0x7fff001fee1e = t980;
    *(uint8_t*)0x7fff001fee1d = t981;
    *(uint8_t*)0x7fff001fee1c = t982;
    *(uint8_t*)0x7fff001fee1b = t983;
    *(uint8_t*)0x7fff001fee1a = t984;
    *(uint8_t*)0x7fff001fee19 = t985;
    *(uint64_t*)0x7fff001fee18 = v18584;

    // 0x141428bf8: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t986;
    *(uint8_t*)0x7fff001fede6 = t987;
    *(uint8_t*)0x7fff001fede5 = t988;
    *(uint8_t*)0x7fff001fede4 = t989;
    *(uint8_t*)0x7fff001fede3 = t990;
    *(uint8_t*)0x7fff001fede2 = t991;
    *(uint8_t*)0x7fff001fede1 = t992;
    *(uint64_t*)0x7fff001fede0 = v18621;

    // 0x141428c03: lea esi, [rax + 6]
    *(bytes<0>*)<sym> = t993;

    // 0x141428c06: and esi, r14d
    *(bytes<0>*)<sym> = t994;

    // 0x141428c0e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t995;
    *(uint8_t*)0x7fff001fee06 = t996;
    *(uint8_t*)0x7fff001fee05 = t997;
    *(uint8_t*)0x7fff001fee04 = t998;
    *(uint8_t*)0x7fff001fee03 = t999;
    *(uint8_t*)0x7fff001fee02 = t1000;
    *(uint8_t*)0x7fff001fee01 = t1001;
    *(uint64_t*)0x7fff001fee00 = v18653;

    // 0x141428c14: cmp esi, 6
    *(bytes<0>*)<sym> = t1002;

    // 0x141428c21: add edx, eax
    *(bytes<0>*)<sym> = t1003;

    // 0x141428c2f: test edx, 0xffffff
    *(bytes<0>*)<sym> = t1004;

    // 0x141428c38: and ecx, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x141428c3a: add ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t1006;

    // 0x141428c54: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t1007;
    *(uint8_t*)0x7fff001fed4e = t1008;
    *(uint8_t*)0x7fff001fed4d = t1009;
    *(uint8_t*)0x7fff001fed4c = t1010;
    *(uint8_t*)0x7fff001fed4b = t1011;
    *(uint8_t*)0x7fff001fed4a = t1012;
    *(uint8_t*)0x7fff001fed49 = t1013;
    *(uint64_t*)0x7fff001fed48 = v18761;

    // 0x141428c65: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t1014;
    *(uint8_t*)0x7fff001fed56 = t1015;
    *(uint8_t*)0x7fff001fed55 = t1016;
    *(uint8_t*)0x7fff001fed54 = t1017;
    *(uint8_t*)0x7fff001fed53 = t1018;
    *(uint8_t*)0x7fff001fed52 = t1019;
    *(uint8_t*)0x7fff001fed51 = t1020;
    *(uint64_t*)0x7fff001fed50 = v18781;

    // 0x141428cad: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428cb7: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428d08: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428d14: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428d29: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428d37: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428d7d: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v19229;

    // 0x141428d89: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428d9a: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428da9: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428dba: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428e20: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428e3b: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428e64: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428e71: test di, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428e85: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428e94: test r15w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ecd: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ede: test r15d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428ee7: cmp r12w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141428fed: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142906d: mov ebx, eax
    *(bytes<0>*)<sym> = t1021;

    // 0x141429072: lea esi, [rax + 8]
    *(bytes<0>*)<sym> = t1022;

    // 0x14142907a: mov ebx, eax
    *(bytes<0>*)<sym> = t1021;

    // 0x14142908a: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14142908f: cmp dil, 8
    *(bytes<0>*)<sym> = t1023;

    // 0x141429093: mov r8d, eax
    *(bytes<0>*)<sym> = t1024;

    // 0x1414290a1: cmp dil, bl
    *(bytes<0>*)<sym> = t1025;

    // 0x1414290b5: mov byte ptr [r9 + r10], al
    *(uint8_t*)0x7fff001feca0 = t1026;
    *(uint8_t*)0x7fff001feca0 = t1026;

    // 0x14142910f: mov ebx, edx
    *(bytes<0>*)<sym> = t1027;

    // 0x141429114: lea esi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t1028;

    // 0x14142912a: cmp sil, 1
    *(bytes<0>*)<sym> = t1029;

    // 0x141429131: cmp dil, bl
    *(bytes<0>*)<sym> = t1030;

    // 0x14142913c: mov byte ptr [rax + rcx], dl
    *(uint8_t*)0x7fff001feca0 = t1031;
    *(uint8_t*)0x7fff001feca0 = t1031;

    // 0x14142918a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20717;

    // 0x141429194: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t1032;
    *(uint8_t*)0x7fff001fed4e = t1033;
    *(uint8_t*)0x7fff001fed4d = t1034;
    *(uint8_t*)0x7fff001fed4c = t1035;
    *(uint8_t*)0x7fff001fed4b = t1036;
    *(uint8_t*)0x7fff001fed4a = t1037;
    *(uint8_t*)0x7fff001fed49 = t1038;
    *(uint64_t*)0x7fff001fed48 = v20732;

    // 0x1414291b4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20753;

    // 0x1414291be: test r8d, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414291d9: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414291fb: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20884;

    // 0x14142920d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20910;

    // 0x141429245: lea ecx, [rdi - 1]
    *(bytes<0>*)<sym> = t1039;

    // 0x141429248: movzx ecx, cx
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x14142924b: shr ecx, 0xf
    *(bytes<0>*)<sym> = t1042;

    // 0x14142924e: mov esi, edi
    *(bytes<0>*)<sym> = t1043;

    // 0x141429250: shr esi, 0xf
    *(bytes<0>*)<sym> = t1044;

    // 0x14142925c: movzx edi, di
    *(bytes<0>*)<sym> = t1045;
    *(bytes<0>*)<sym> = t1046;

    // 0x141429346: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v21273;

    // 0x141429360: movzx ecx, bl
    *(bytes<0>*)<sym> = t1047;
    *(bytes<0>*)<sym> = t1048;

    // 0x141429368: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t1049;
    *(uint8_t*)0x7fff001fed86 = t1050;
    *(uint8_t*)0x7fff001fed85 = t1051;
    *(uint8_t*)0x7fff001fed84 = t1052;
    *(uint8_t*)0x7fff001fed83 = t1053;
    *(uint8_t*)0x7fff001fed82 = t1054;
    *(uint8_t*)0x7fff001fed81 = t1055;
    *(uint64_t*)0x7fff001fed80 = v21335;

    // 0x14142936f: and esi, 1
    *(bytes<0>*)<sym> = t1056;

    // 0x1414293b9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t1057;
    *(uint8_t*)0x7fff001fed6e = t1058;
    *(uint8_t*)0x7fff001fed6d = t1059;
    *(uint8_t*)0x7fff001fed6c = t1060;
    *(uint8_t*)0x7fff001fed6b = t1061;
    *(uint8_t*)0x7fff001fed6a = t1062;
    *(uint8_t*)0x7fff001fed69 = t1063;
    *(uint64_t*)0x7fff001fed68 = v21424;

    // 0x141429425: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x4;
    *(uint8_t*)0x7fff001fedae = 0x9b;
    *(uint8_t*)0x7fff001fedad = 0x3b;
    *(uint8_t*)0x7fff001fedac = 0xe3;
    *(uint8_t*)0x7fff001fedab = 0x60;
    *(uint8_t*)0x7fff001fedaa = 0xdd;
    *(uint8_t*)0x7fff001feda9 = 0xac;
    *(uint64_t*)0x7fff001feda8 = v21558;

    // 0x14142944e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21609;

    // 0x141429494: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21696;

    // 0x1414294de: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3ce2d16bad20e4aa;

    // 0x1414294e5: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21807;

    // 0x141429521: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21866;

    // 0x141429571: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1414295f8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xba;
    *(uint8_t*)0x7fff001fed7e = 0xb6;
    *(uint8_t*)0x7fff001fed7d = 0x75;
    *(uint8_t*)0x7fff001fed7c = 0xbf;
    *(uint8_t*)0x7fff001fed7b = 0xaf;
    *(uint8_t*)0x7fff001fed7a = 0x5f;
    *(uint8_t*)0x7fff001fed79 = 0xef;
    *(uint64_t*)0x7fff001fed78 = v22120;

    // 0x14142960e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22156;

    // 0x1414296d3: movzx edx, dl
    *(bytes<0>*)<sym> = t1064;
    *(bytes<0>*)<sym> = t1065;

    // 0x1414296d6: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t1066;
    *(uint8_t*)0x7fff001fede6 = t1067;
    *(uint8_t*)0x7fff001fede5 = t1068;
    *(uint8_t*)0x7fff001fede4 = t1069;
    *(uint8_t*)0x7fff001fede3 = t1070;
    *(uint8_t*)0x7fff001fede2 = t1071;
    *(uint8_t*)0x7fff001fede1 = t1072;
    *(uint64_t*)0x7fff001fede0 = v22394;

    // 0x1414296f5: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22425;

    // 0x141429749: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x566ba54ce42585a;

    // 0x14142975f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22549;

    // 0x141429792: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xa5;
    *(uint8_t*)0x7fff001fedb5 = 0x8b;
    *(uint8_t*)0x7fff001fedb4 = 0xf3;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0xb1;
    *(uint8_t*)0x7fff001fedb1 = 0x98;
    *(uint64_t*)0x7fff001fedb0 = v22620;

    // 0x1414298b7: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22968;

    // 0x1414298d3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v22996;

    // 0x141429943: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1073;
    *(uint8_t*)0x7fff001fedee = t1074;
    *(uint8_t*)0x7fff001feded = t1075;
    *(uint8_t*)0x7fff001fedec = t1076;
    *(uint8_t*)0x7fff001fedeb = t1077;
    *(uint8_t*)0x7fff001fedea = t1078;
    *(uint8_t*)0x7fff001fede9 = t1079;
    *(uint64_t*)0x7fff001fede8 = v23168;

    // 0x14142994e: mov eax, esi
    *(bytes<0>*)<sym> = t1080;

    // 0x141429955: and eax, edi
    *(bytes<0>*)<sym> = t1081;

    // 0x141429957: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t1082;
    *(uint8_t*)0x7fff001fedd2 = t1083;
    *(uint8_t*)0x7fff001fedd1 = t1084;
    *(uint32_t*)0x7fff001fedd0 = v23194;

    // 0x14142995a: mov eax, esi
    *(bytes<0>*)<sym> = t1080;

    // 0x14142995c: and eax, 0x3c63b9
    *(bytes<0>*)<sym> = t1085;

    // 0x141429961: add eax, eax
    *(bytes<0>*)<sym> = t1086;

    // 0x141429968: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t1087;

    // 0x14142996b: and edx, edi
    *(bytes<0>*)<sym> = t1088;

    // 0x14142996d: neg eax
    *(bytes<0>*)<sym> = t1089;

    // 0x14142996f: lea r13d, [rsi + rax]
    *(bytes<0>*)<sym> = t1090;

    // 0x141429973: add r13d, 0x7c63b9
    *(bytes<0>*)<sym> = t1091;

    // 0x14142997a: and r13d, edi
    *(bytes<0>*)<sym> = t1092;

    // 0x141429989: mov edi, r11d
    *(bytes<0>*)<sym> = t1093;

    // 0x14142998c: and edi, eax
    *(bytes<0>*)<sym> = t1094;

    // 0x14142998e: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = t1095;
    *(uint8_t*)0x7fff001fedca = t1096;
    *(uint8_t*)0x7fff001fedc9 = t1097;
    *(uint32_t*)0x7fff001fedc8 = v23285;

    // 0x14142999b: mov ebx, r12d
    *(bytes<0>*)<sym> = t1098;

    // 0x14142999e: and ebx, 0x3e7e47
    *(bytes<0>*)<sym> = t1099;

    // 0x1414299a7: cmp edx, ecx
    *(bytes<0>*)<sym> = t1100;

    // 0x1414299af: cmp r13d, edx
    *(bytes<0>*)<sym> = t1101;

    // 0x1414299b6: lea r8d, [r9 + r11]
    *(bytes<0>*)<sym> = t1102;

    // 0x1414299bf: lea edx, [r8 + rdi]
    *(bytes<0>*)<sym> = t1103;

    // 0x1414299c6: sub edx, ebx
    *(bytes<0>*)<sym> = t1104;

    // 0x1414299c8: sub edx, esi
    *(bytes<0>*)<sym> = t1105;

    // 0x1414299d3: and r10d, eax
    *(bytes<0>*)<sym> = t1106;

    // 0x1414299d6: and ecx, eax
    *(bytes<0>*)<sym> = t1107;

    // 0x1414299e6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t1108;
    *(uint8_t*)0x7fff001fed16 = t1109;
    *(uint8_t*)0x7fff001fed15 = t1110;
    *(uint8_t*)0x7fff001fed14 = t1111;
    *(uint8_t*)0x7fff001fed13 = t1112;
    *(uint8_t*)0x7fff001fed12 = t1113;
    *(uint8_t*)0x7fff001fed11 = t1114;
    *(uint64_t*)0x7fff001fed10 = v23427;

    // 0x1414299ed: mov r14d, eax
    *(bytes<0>*)<sym> = t1115;

    // 0x1414299f0: and r14d, 0x2d166
    *(bytes<0>*)<sym> = t1116;

    // 0x1414299f9: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t1117;

    // 0x141429a03: and eax, r9d
    *(bytes<0>*)<sym> = t1118;

    // 0x141429a09: cmp r10d, edi
    *(bytes<0>*)<sym> = t1119;

    // 0x141429a10: or r9d, eax
    *(bytes<0>*)<sym> = t1120;

    // 0x141429a15: cmp ecx, r10d
    *(bytes<0>*)<sym> = t1121;

    // 0x141429a1b: add ebx, esi
    *(bytes<0>*)<sym> = t1122;

    // 0x141429a1d: neg ebx
    *(bytes<0>*)<sym> = t1123;

    // 0x141429a21: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t1124;

    // 0x141429a2a: and ecx, esi
    *(bytes<0>*)<sym> = t1125;

    // 0x141429a2c: or ecx, eax
    *(bytes<0>*)<sym> = t1126;

    // 0x141429a2e: or ecx, r14d
    *(bytes<0>*)<sym> = t1127;

    // 0x141429a31: add r9d, edx
    *(bytes<0>*)<sym> = t1128;

    // 0x141429a34: sub r9d, ecx
    *(bytes<0>*)<sym> = t1129;

    // 0x141429a37: add r9d, 0x168b3
    *(bytes<0>*)<sym> = t1130;

    // 0x141429a86: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x4b;
    *(uint8_t*)0x7fff001fed0e = 0x32;
    *(uint8_t*)0x7fff001fed0d = 0xf2;
    *(uint8_t*)0x7fff001fed0c = 0xbd;
    *(uint8_t*)0x7fff001fed0b = 0x49;
    *(uint8_t*)0x7fff001fed0a = 0x68;
    *(uint8_t*)0x7fff001fed09 = 0xe6;
    *(uint64_t*)0x7fff001fed08 = v23660;

    // 0x141429aac: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23718;
```
