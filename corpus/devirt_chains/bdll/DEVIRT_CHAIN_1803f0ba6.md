# Devirtualized pseudocode — chain bdll_1803f0ba6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f0ba6` |
| seed | `0x888a4e0ef2677bfa` |
| insns_emulated | `4000` |
| expected_insns | `3868` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180bb6fd6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3505 |
| raw mem_writes | 3292 |
| stmts after lifting | 6797 |
| constant-only writes before fold | 4658 |
| constant-only writes after fold  | 4658 |
| byte-stores coalesced | 345 |
| stmts killed by DCE | 3427 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1f
   r12 = 0x1922919c66771a49
   r13 = 0xb3ec5b82222386ee
   rsp = 0x7fff001fea60
   rip = 0x180bb6fd9
```

## CSE common sub-expressions

```
    t1 = (v2863 + v2857)
    t2 = (v2915 - v2905)
    t3 = (v2927 + v2919)
    t4 = (v2961 + v2905)
    t5 = (v3025 - v3213)
    t6 = (v2857 - v3253)
    t7 = (v3329 + v3322)
    t8 = (v3337 - v3273)
    t9 = (v3353 + v3345)
   t10 = zext<?>(v4051)
   t11 = (v4106 - v4104)
   t12 = (v4108 + v4097)
   t13 = (v4124 + v4116)
   t14 = (v4444 + v4325)
   t15 = (v7469 >> 0x2)
   t16 = zext<?>(v7478)
   t17 = (v7450 * v7479)
   t18 = zext<?>(v7507)
   t19 = zext<?>(v7571)
   t20 = zext<?>(v7589)
   t21 = zext<?>(v7597)
   t22 = zext<?>(v7607)
   t23 = zext<?>(v7615)
   t24 = zext<?>(v7618)
   t25 = zext<?>(v7627)
   t26 = zext<?>(v7630)
   t27 = zext<?>(v7639)
   t28 = zext<?>(v7644)
   t29 = zext<?>(v7652)
   t30 = zext<?>(v7660)
   t31 = zext<?>(v7677)
   t32 = zext<?>(v7687)
   t33 = zext<?>(v7748)
   t34 = zext<?>(v7774)
   t35 = concat(extract<63:16>(v7797), (extract<15:0>(v7677) + zext<?>(v7791)))
   t36 = zext<?>(v7807)
   t37 = zext<?>(v7815)
   t38 = zext<?>(v7818)
   t39 = concat(0x0, (((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v7843)
   t41 = zext<?>(v7854)
   t42 = zext<?>(v7863)
   t43 = zext<?>(v7874)
   t44 = zext<?>(v7882)
   t45 = zext<?>(v7903)
   t46 = concat(extract<63:8>(v7904), extract<7:0>(v7903))
   t47 = concat(0x0, extract<7:0>(v7903))
   t48 = zext<?>(v7942)
   t49 = zext<?>(v7950)
   t50 = zext<?>(v8066)
   t51 = concat(extract<63:8>(v8067), (0x2 * extract<7:0>(v7903)))
   t52 = concat(extract<63:8>(v8067), ((0x2 * extract<7:0>(v7903)) & 0x9a))
   t53 = concat(extract<63:8>(v7951), (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v8094)
   t55 = zext<?>(v8103)
   t56 = concat(0x0, ((v8117 == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, ((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, (((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)) | (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0)))
   t59 = concat(0x0, ((((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)) | (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0)) | ((0x2 * extract<7:0>(v7903)) & 0x9a)))
   t60 = zext<?>(v8142)
   t61 = concat(extract<63:16>(v8143), (zext<16>(((((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)) | (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0)) | ((0x2 * extract<7:0>(v7903)) & 0x9a))) * 0x1b))
   t62 = concat(0x0, (extract<7:0>(v7903) + zext<?>(v8151)))
   t63 = concat(0x0, ((extract<7:0>(v7903) + zext<?>(v8151)) + extract<7:0>((zext<16>(((((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)) | (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0)) | ((0x2 * extract<7:0>(v7903)) & 0x9a))) * 0x1b))))
   t64 = concat(0x0, (((extract<7:0>(v7903) + zext<?>(v8151)) + extract<7:0>((zext<16>(((((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)) | (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0)) | ((0x2 * extract<7:0>(v7903)) & 0x9a))) * 0x1b))) + 0x4d))
   t65 = zext<?>(v8182)
   t66 = zext<?>(v8185)
   t67 = zext<?>(v8195)
   t68 = zext<?>(v8203)
   t69 = (v8224 * v7479)
   t70 = zext<?>(v8247)
   t71 = zext<?>(v8288)
   t72 = zext<?>(v8291)
   t73 = zext<?>(v8322)
   t74 = zext<?>(v8327)
   t75 = zext<?>(v8335)
   t76 = zext<?>(v8345)
   t77 = zext<?>(v8353)
   t78 = zext<?>(v8356)
   t79 = zext<?>(v8365)
   t80 = zext<?>(v8374)
   t81 = zext<?>(v8383)
   t82 = zext<?>(v8386)
   t83 = zext<?>(v8394)
   t84 = concat(extract<63:16>(v8314), (extract<15:0>(v8291) + zext<?>(v8404)))
   t85 = zext<?>(v8420)
   t86 = zext<?>(v8444)
   t87 = zext<?>(v8447)
   t88 = zext<?>(v8455)
   t89 = concat(extract<63:16>(v8448), (extract<15:0>(v8447) + zext<?>(v8465)))
   t90 = concat(extract<63:16>(v8314), ((extract<15:0>(v8291) + zext<?>(v8404)) + zext<?>(v8481)))
   t91 = zext<?>(v8507)
   t92 = zext<?>(v8516)
   t93 = zext<?>(v8524)
   t94 = zext<?>(v8532)
   t95 = zext<?>(v8541)
   t96 = zext<?>(v8556)
   t97 = (v12359 - v12352)
   t98 = (v12369 + v12361)
   t99 = (v12548 * v12544)
  t100 = (v12536 + v12550)
  t101 = (v12579 * v12546)
  t102 = (v12585 * v12546)
  t103 = (v12677 + v12596)
  t104 = zext<?>(v12702)
  t105 = zext<?>(v12705)
  t106 = zext<?>(v12715)
  t107 = (v12498 + v12512)
  t108 = (v12737 * v12739)
  t109 = (v12739 * v12756)
  t110 = zext<?>(v12764)
  t111 = zext<?>(v12769)
  t112 = zext<?>(v12777)
  t113 = zext<?>(v12786)
  t114 = zext<?>(v12795)
  t115 = zext<?>(v12804)
  t116 = (v12814 >> 0x19)
  t117 = (v12823 >> 0x18)
  t118 = zext<?>(v12832)
  t119 = concat(0x0, ((v12849 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((~(v12866) & ~(v12870)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v12874)
  t122 = zext<?>(v12885)
  t123 = zext<?>(v12890)
  t124 = zext<?>(v12898)
  t125 = zext<?>(v12907)
  t126 = zext<?>(v12916)
  t127 = (v12908 << 0x19)
  t128 = (v12805 | v12924)
  t129 = (v12938 >> 0x32)
  t130 = (v12700 >> 0x31)
  t131 = zext<?>(v12954)
  t132 = concat(0x0, ((v12974 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v12978)
  t134 = concat(0x0, ((v12995 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v13003)
  t136 = concat(0x0, (((~(v13020) & ~(v13024)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v13028)
  t138 = zext<?>(v13037)
  t139 = concat(0x0, ((v13058 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v13062)
  t141 = zext<?>(v13070)
  t142 = zext<?>(v13078)
  t143 = zext<?>(v13086)
  t144 = zext<?>(v13095)
  t145 = (v12931 & v13104)
  t146 = zext<?>(v13113)
  t147 = (v13114 << 0x32)
  t148 = (v13106 | v13122)
  t149 = (v13136 * v13129)
  t150 = (v13129 + v12758)
  t151 = (v13138 + v13154)
  t152 = zext<?>(v13454)
  t153 = (v13571 + v13559)
  t154 = zext<?>(v13601)
  t155 = (v13602 * 0x2)
  t156 = (v13581 - v13620)
  t157 = zext<?>(v13634)
  t158 = zext<?>(v13637)
  t159 = (v13638 * 0x2)
  t160 = (v13624 + v13649)
  t161 = (v13651 - v13645)
  t162 = (v13622 & v13669)
  t163 = (v13559 & v13669)
  t164 = (v13591 & v13669)
  t165 = (v13647 & v13669)
  t166 = (v13659 & v13669)
  t167 = (v13661 & v13669)
  t168 = (v13839 & v2973)
  t169 = (v13841 | v13832)
  t170 = (v13855 * v13848)
  t171 = (v13857 + v13891)
  t172 = (v13863 + v13901)
  t173 = (v13891 - v13901)
  t174 = concat(0x0, (((~(v14056) & ~(v14060)) == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, (((~(v14073) & ~(v14077)) == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v14125)
  t177 = zext<?>(v14144)
  t178 = zext<?>(v14216)
  t179 = zext<?>(v14244)
  t180 = zext<?>(v14253)
  t181 = (v14254 << 0x23)
  t182 = (v14262 | v13832)
  t183 = (v14276 * v14269)
  t184 = (v14284 * v2973)
  t185 = (v14295 - v13901)
  t186 = (v14278 + v14311)
  t187 = (v14329 + v14355)
  t188 = (v14345 - v14355)
  t189 = (v14375 + v14367)
  t190 = (v14387 + v14359)
  t191 = (v14437 * v14439)
  t192 = (v14451 * v14445)
  t193 = (v14453 + v14441)
  t194 = (v14484 >> 0x2)
  t195 = (v14457 * v14435)
  t196 = (v14497 - v14486)
  t197 = (v14499 * v14449)
  t198 = (v14507 + v14493)
  t199 = (v14519 + v14459)
  t200 = zext<?>(v15010)
  t201 = zext<?>(v15067)
  t202 = (v15068 * 0x2)
  t203 = (v15057 + v15079)
  t204 = (v15081 - v15075)
  t205 = (v15055 & v15101)
  t206 = (v15077 & v15101)
  t207 = (v15089 & v15101)
  t208 = concat(0x0, (((~(v15363) & ~(v15367)) == 1) ? 0x1 : 0x0))
  t209 = concat(0x0, (((~(v15382) & ~(v15386)) == 1) ? 0x1 : 0x0))
  t210 = (v15091 & v15450)
  t211 = zext<?>(v15469)
  t212 = zext<?>(v15656)
  t213 = zext<?>(v15665)
  t214 = (v15666 << 0x29)
  t215 = (v15674 | v15452)
  t216 = (v15681 * v15688)
  t217 = (v15729 * v15725)
  t218 = (v15755 * v15727)
  t219 = (v15757 - v15751)
  t220 = (v15731 - v15773)
  t221 = (v15803 * v15727)
  t222 = (v15809 * v15727)
  t223 = (v15805 + v15773)
  t224 = (v15816 - v15773)
  t225 = (v15856 + v15840)
  t226 = (v16879 * v16871)
  t227 = (v16901 * v16875)
  t228 = (v16964 * v16875)
  t229 = (v16981 * v16871)
  t230 = (v16983 + v16859)
  t231 = (v16987 + 0xfffffffffffffc30)
  t232 = (v16966 + v16995)
  t233 = (v17003 - v16911)
  t234 = (v17019 + v17011)
  t235 = (v16903 + v16886)
  t236 = (v17033 + v16911)
  t237 = (v17041 + v17029)
  t238 = (v17066 * v16873)
  t239 = (v17174 * v16873)
  t240 = (v17176 + v17155)
  t241 = (v17180 - v17059)
  t242 = (v17196 + v17188)
  t243 = zext<?>(v17248)
  t244 = zext<?>(v17257)
  t245 = zext<?>(v17276)
  t246 = zext<?>(v17291)
  t247 = zext<?>(v17296)
  t248 = zext<?>(v17301)
  t249 = zext<?>(v17312)
  t250 = zext<?>(v17320)
  t251 = zext<?>(v17337)
  t252 = zext<?>(v17342)
  t253 = zext<?>(v17351)
  t254 = zext<?>(v17358)
  t255 = zext<?>(v17366)
  t256 = zext<?>(v17375)
  t257 = zext<?>(v17382)
  t258 = zext<?>(v17390)
  t259 = zext<?>(v17423)
  t260 = zext<?>(v17431)
  t261 = zext<?>(v17436)
  t262 = zext<?>(v17445)
  t263 = zext<?>(v17453)
  t264 = zext<?>(v17456)
  t265 = zext<?>(v17459)
  t266 = zext<?>(v17472)
  t267 = zext<?>(v17482)
  t268 = zext<?>(v17492)
  t269 = zext<?>(v17500)
  t270 = zext<?>(v17510)
  t271 = concat(0x0, (((~(v17527) & ~(v17531)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v17543)
  t273 = zext<?>(v17552)
  t274 = concat(extract<63:16>(v17511), (extract<15:0>(v17510) + zext<?>(v17562)))
  t275 = zext<?>(v17576)
  t276 = zext<?>(v17579)
  t277 = zext<?>(v17592)
  t278 = zext<?>(v17600)
  t279 = concat(extract<63:8>(v17601), (extract<7:0>(v17600) + 0x5))
  t280 = zext<?>(v17618)
  t281 = zext<?>(v17626)
  t282 = concat(extract<63:8>(v17601), ((extract<7:0>(v17600) + 0x5) & 0x7))
  t283 = concat(extract<63:8>(v17627), (extract<7:0>(v17626) + zext<?>(v17643)))
  t284 = concat(extract<63:8>(v17627), ((extract<7:0>(v17626) + zext<?>(v17643)) << 0x3))
  t285 = concat(extract<63:8>(v17627), (((extract<7:0>(v17626) + zext<?>(v17643)) << 0x3) | ((extract<7:0>(v17600) + 0x5) & 0x7)))
  t286 = zext<?>(v17671)
  t287 = zext<?>(v17679)
  t288 = zext<?>(v17700)
  t289 = (v17757 ^ v17753)
  t290 = (v17759 * v17753)
  t291 = (v17770 >> 0x3c)
  t292 = (v17779 >> 0x20)
  t293 = (v17781 >> (zext<64>(extract<7:0>(v17772)) & 0x3f))
  t294 = (v17788 ^ v17766)
  t295 = (v17805 * v17753)
  t296 = (v17818 ^ v17816)
  t297 = (v17820 * v17816)
  t298 = (v17831 >> 0x3c)
  t299 = (v17840 >> 0x20)
  t300 = (v17842 >> (zext<64>(extract<7:0>(v17833)) & 0x3f))
  t301 = (v17849 ^ v17827)
  t302 = (v17856 * v17816)
  t303 = (v17812 ^ v17863)
  t304 = (v17876 ^ v17867)
  t305 = (v17887 ^ v17885)
  t306 = (v17889 * v17885)
  t307 = (v17900 >> 0x3c)
  t308 = (v17909 >> 0x20)
  t309 = (v17911 >> (zext<64>(extract<7:0>(v17902)) & 0x3f))
  t310 = (v17918 ^ v17896)
  t311 = (v17925 * v17885)
  t312 = (v17932 ^ v17874)
  t313 = (v17954 ^ v17936)
  t314 = (v17956 | v17878)
  t315 = concat(0x0, ((v17975 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v17990)
  t317 = (v18002 ^ v18000)
  t318 = (v18004 * v18000)
  t319 = (v18015 >> 0x3c)
  t320 = (v18024 >> 0x20)
  t321 = (v18026 >> (zext<64>(extract<7:0>(v18017)) & 0x3f))
  t322 = (v18033 ^ v18011)
  t323 = (v18239 * v18000)
  t324 = (v18246 ^ v17874)
  t325 = (v18257 ^ v18250)
  t326 = concat(0x0, ((v18264 == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v18290)
  t328 = (v17797 * v18291)
  t329 = (v18317 - v18309)
  t330 = (v18372 * v18374)
  t331 = (v18380 + v18376)
  t332 = (v18382 + v16859)
  t333 = (v18390 + 0xfffffffffffffe40)
  t334 = (v18382 + v17155)
  t335 = (v18392 - v18419)
  t336 = (v18421 - v18412)
  t337 = (v18400 - v18412)
  t338 = (v18478 * v18374)
  t339 = (v18429 + v18344)
  t340 = (v18445 - v18508)
  t341 = (v18485 + v18457)
  t342 = (v18508 + v18520)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2049)
  t372 = extract<55:48>(v2049)
  t373 = extract<47:40>(v2049)
  t374 = extract<39:32>(v2049)
  t375 = extract<31:24>(v2049)
  t376 = extract<23:16>(v2049)
  t377 = extract<15:8>(v2049)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2054)
  t386 = extract<55:48>(v2054)
  t387 = extract<47:40>(v2054)
  t388 = extract<39:32>(v2054)
  t389 = extract<31:24>(v2054)
  t390 = extract<23:16>(v2054)
  t391 = extract<15:8>(v2054)
  t392 = extract<63:56>(v2051)
  t393 = extract<55:48>(v2051)
  t394 = extract<47:40>(v2051)
  t395 = extract<39:32>(v2051)
  t396 = extract<31:24>(v2051)
  t397 = extract<23:16>(v2051)
  t398 = extract<15:8>(v2051)
  t399 = extract<63:56>(v2247)
  t400 = extract<55:48>(v2247)
  t401 = extract<47:40>(v2247)
  t402 = extract<39:32>(v2247)
  t403 = extract<31:24>(v2247)
  t404 = extract<23:16>(v2247)
  t405 = extract<15:8>(v2247)
  t406 = extract<63:56>(v2058)
  t407 = extract<55:48>(v2058)
  t408 = extract<47:40>(v2058)
  t409 = extract<39:32>(v2058)
  t410 = extract<31:24>(v2058)
  t411 = extract<23:16>(v2058)
  t412 = extract<15:8>(v2058)
  t413 = extract<63:56>(v2053)
  t414 = extract<55:48>(v2053)
  t415 = extract<47:40>(v2053)
  t416 = extract<39:32>(v2053)
  t417 = extract<31:24>(v2053)
  t418 = extract<23:16>(v2053)
  t419 = extract<15:8>(v2053)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2818)
  t428 = extract<55:48>(v2818)
  t429 = extract<47:40>(v2818)
  t430 = extract<39:32>(v2818)
  t431 = extract<31:24>(v2818)
  t432 = extract<23:16>(v2818)
  t433 = extract<15:8>(v2818)
  t434 = extract<63:56>(v2831)
  t435 = extract<55:48>(v2831)
  t436 = extract<47:40>(v2831)
  t437 = extract<39:32>(v2831)
  t438 = extract<31:24>(v2831)
  t439 = extract<23:16>(v2831)
  t440 = extract<15:8>(v2831)
  t441 = extract<63:56>(v2948)
  t442 = extract<55:48>(v2948)
  t443 = extract<47:40>(v2948)
  t444 = extract<39:32>(v2948)
  t445 = extract<31:24>(v2948)
  t446 = extract<23:16>(v2948)
  t447 = extract<15:8>(v2948)
  t448 = extract<63:56>(v2973)
  t449 = extract<55:48>(v2973)
  t450 = extract<47:40>(v2973)
  t451 = extract<39:32>(v2973)
  t452 = extract<31:24>(v2973)
  t453 = extract<23:16>(v2973)
  t454 = extract<15:8>(v2973)
  t455 = extract<63:56>(v2986)
  t456 = extract<55:48>(v2986)
  t457 = extract<47:40>(v2986)
  t458 = extract<39:32>(v2986)
  t459 = extract<31:24>(v2986)
  t460 = extract<23:16>(v2986)
  t461 = extract<15:8>(v2986)
  t462 = extract<63:56>(v3012)
  t463 = extract<55:48>(v3012)
  t464 = extract<47:40>(v3012)
  t465 = extract<39:32>(v3012)
  t466 = extract<31:24>(v3012)
  t467 = extract<23:16>(v3012)
  t468 = extract<15:8>(v3012)
  t469 = extract<63:56>(v3040)
  t470 = extract<55:48>(v3040)
  t471 = extract<47:40>(v3040)
  t472 = extract<39:32>(v3040)
  t473 = extract<31:24>(v3040)
  t474 = extract<23:16>(v3040)
  t475 = extract<15:8>(v3040)
  t476 = extract<31:0>(v4049)
  t477 = extract<31:0>(v7471)
  t478 = extract<63:56>(v7479)
  t479 = extract<55:48>(v7479)
  t480 = extract<47:40>(v7479)
  t481 = extract<39:32>(v7479)
  t482 = extract<31:24>(v7471)
  t483 = extract<23:16>(v7471)
  t484 = extract<15:8>(v7471)
  t485 = extract<31:0>(v7492)
  t486 = extract<63:56>(v7492)
  t487 = extract<55:48>(v7492)
  t488 = extract<47:40>(v7492)
  t489 = extract<39:32>(v7492)
  t490 = extract<31:24>(v7492)
  t491 = extract<23:16>(v7492)
  t492 = extract<15:8>(v7492)
  t493 = (v7571 & 0xfff)
  t494 = (v7507 & 0xfff)
  t495 = (v7507 & 0x757)
  t496 = extract<31:0>((v7608 * 0x2))
  t497 = -(v7615)
  t498 = extract<31:0>((v7527 + v7619))
  t499 = (v7627 + 0xf57)
  t500 = extract<31:0>((0xf57 + v7527))
  t501 = (v7639 & 0xfff)
  t502 = (v7630 & 0xfff)
  t503 = (extract<31:0>(v7574) >> 0xc)
  t504 = (v7677 & 0xfff)
  t505 = extract<31:24>(v7774)
  t506 = extract<23:16>(v7774)
  t507 = extract<15:8>(v7774)
  t508 = (extract<15:0>(v7652) - extract<15:0>(v7644))
  t509 = (v7644 >> 0xb)
  t510 = extract<31:0>((v7808 + (v7764 * 0x2)))
  t511 = (v7815 & 0x96f)
  t512 = (extract<15:0>(v7660) - extract<15:0>(v7652))
  t513 = (extract<31:0>(v7799) + 0x4b7)
  t514 = (v7843 - v7818)
  t515 = (v7854 - extract<31:0>(v7841))
  t516 = (v7863 << 0xc)
  t517 = (v7874 | v7660)
  t518 = (extract<31:0>(v7901) >> 0x18)
  t519 = (v7843 & 0xfff)
  t520 = (v7863 & 0xfff)
  t521 = extract<31:0>(v7999)
  t522 = (extract<15:0>(v7950) - extract<15:0>(v7942))
  t523 = (v7818 + extract<31:0>(v7841))
  t524 = -(v8094)
  t525 = (v8103 & 0xfff)
  t526 = extract<31:0>(v8135)
  t527 = (extract<15:0>(v7942) - extract<15:0>(v7774))
  t528 = (((extract<7:0>(v7903) + zext<?>(v8151)) + extract<7:0>((zext<16>(((((((~(v7835) & ~(v7839)) == 1) ? 0x1 : 0x0) & ((v8117 == 1) ? 0x1 : 0x0)) | (((~(v8086) & ~(v8090)) == 1) ? 0x1 : 0x0)) | ((0x2 * extract<7:0>(v7903)) & 0x9a))) * 0x1b))) + 0x4d)
  t529 = zext<?>(v8181)
  t530 = (v8182 << 0x18)
  t531 = (v7882 & 0xffffff)
  t532 = (v8195 | v8185)
  t533 = extract<31:0>(v8232)
  t534 = extract<63:56>(v8232)
  t535 = extract<55:48>(v8232)
  t536 = extract<47:40>(v8232)
  t537 = extract<39:32>(v8232)
  t538 = extract<31:24>(v8232)
  t539 = extract<23:16>(v8232)
  t540 = extract<15:8>(v8232)
  t541 = extract<31:0>(v8250)
  t542 = (v8288 >> 0x11)
  t543 = (v8322 & 0x1ffff)
  t544 = (v8247 & 0x1ffff)
  t545 = (v8247 & 0x7f57)
  t546 = extract<31:0>((v8346 * 0x2))
  t547 = -(v8353)
  t548 = (v8356 + v8247)
  t549 = (v8365 + 0x17f57)
  t550 = extract<31:0>((0x17f57 + v8271))
  t551 = (v8383 & 0x1ffff)
  t552 = (v8335 - v8327)
  t553 = (v8386 >> 0x10)
  t554 = extract<31:0>((v8421 + (v8436 * 0x2)))
  t555 = (v8444 & 0x4d4b)
  t556 = (v8374 & 0x1ffff)
  t557 = (v8394 - v8455)
  t558 = (v8394 - v8386)
  t559 = (extract<31:0>(v8499) - extract<31:0>(v8471))
  t560 = (v8507 << 0x11)
  t561 = (v8516 | v8455)
  t562 = (v8524 - v8203)
  t563 = (v8532 + 0x4d4a0000)
  t564 = (v8541 + v8203)
  t565 = extract<63:56>(v8557)
  t566 = extract<55:48>(v8557)
  t567 = extract<47:40>(v8557)
  t568 = extract<39:32>(v8557)
  t569 = extract<31:24>(v8556)
  t570 = extract<23:16>(v8556)
  t571 = extract<15:8>(v8556)
  t572 = extract<63:56>(v12681)
  t573 = extract<55:48>(v12681)
  t574 = extract<47:40>(v12681)
  t575 = extract<39:32>(v12681)
  t576 = extract<31:24>(v12681)
  t577 = extract<23:16>(v12681)
  t578 = extract<15:8>(v12681)
  t579 = extract<31:0>(v12700)
  t580 = (v12702 & 0x482a06)
  t581 = extract<31:0>((v12706 * 0x2))
  t582 = extract<63:56>(v12718)
  t583 = extract<55:48>(v12718)
  t584 = extract<47:40>(v12718)
  t585 = extract<39:32>(v12718)
  t586 = extract<31:24>(v12718)
  t587 = extract<23:16>(v12718)
  t588 = extract<15:8>(v12718)
  t589 = extract<63:56>(v12741)
  t590 = extract<55:48>(v12741)
  t591 = extract<47:40>(v12741)
  t592 = extract<39:32>(v12741)
  t593 = extract<31:24>(v12741)
  t594 = extract<23:16>(v12741)
  t595 = extract<15:8>(v12741)
  t596 = extract<31:0>((v12700 + v12762))
  t597 = (v12764 & 0x1ffffff)
  t598 = -(v12715)
  t599 = (v12777 + extract<31:0>(v12700))
  t600 = (v12786 + 0x1482a06)
  t601 = (v12795 & 0x1ffffff)
  t602 = (extract<31:0>(v12825) & 0xf7df15)
  t603 = (v12769 - 0x1482a06)
  t604 = (v12804 - v12769)
  t605 = (extract<31:0>(v12816) + extract<31:0>(v12855))
  t606 = extract<31:0>((v12875 + v12883))
  t607 = (v12885 & 0x1ffffff)
  t608 = (v12885 - v12832)
  t609 = (v12898 - extract<31:0>(v12872))
  t610 = (0x1ffffff & v12907)
  t611 = (extract<31:0>(v12947) & 0x278)
  t612 = (v12874 & 0x1ffffff)
  t613 = (extract<31:0>(v12976) & extract<31:0>(v12855))
  t614 = (v12890 - 0x7bef8a)
  t615 = (extract<31:0>(v13001) | v12978)
  t616 = (v12916 - v12890)
  t617 = (v12832 + extract<31:0>(v12872))
  t618 = -(v13028)
  t619 = (v13037 & 0x1ffffff)
  t620 = (extract<31:0>(v13060) & extract<31:0>(v12872))
  t621 = (v13062 | extract<31:0>(v13026))
  t622 = (v13070 | v12954)
  t623 = (v13003 + extract<31:0>(v12940))
  t624 = (v13086 - v13078)
  t625 = (v13095 + 0x213c)
  t626 = extract<63:56>(v13193)
  t627 = extract<55:48>(v13193)
  t628 = extract<47:40>(v13193)
  t629 = extract<39:32>(v13193)
  t630 = extract<31:24>(v13193)
  t631 = extract<23:16>(v13193)
  t632 = extract<15:8>(v13193)
  t633 = extract<31:0>(v13452)
  t634 = (v13454 & 0xa1cb4a12)
  t635 = extract<31:0>(v13624)
  t636 = (v13634 & 0x171bc330)
  t637 = extract<63:56>(v13796)
  t638 = extract<55:48>(v13796)
  t639 = extract<47:40>(v13796)
  t640 = extract<39:32>(v13796)
  t641 = extract<31:24>(v13796)
  t642 = extract<23:16>(v13796)
  t643 = extract<15:8>(v13796)
  t644 = extract<63:56>(v13814)
  t645 = extract<55:48>(v13814)
  t646 = extract<47:40>(v13814)
  t647 = extract<39:32>(v13814)
  t648 = extract<31:24>(v13814)
  t649 = extract<23:16>(v13814)
  t650 = extract<15:8>(v13814)
  t651 = extract<63:56>(v13905)
  t652 = extract<55:48>(v13905)
  t653 = extract<47:40>(v13905)
  t654 = extract<39:32>(v13905)
  t655 = extract<31:24>(v13905)
  t656 = extract<23:16>(v13905)
  t657 = extract<15:8>(v13905)
  t658 = extract<63:56>(v13924)
  t659 = extract<55:48>(v13924)
  t660 = extract<47:40>(v13924)
  t661 = extract<39:32>(v13924)
  t662 = extract<31:24>(v13924)
  t663 = extract<23:16>(v13924)
  t664 = extract<15:8>(v13924)
  t665 = (v13789 - v13775)
  t666 = (v13796 - v13775)
  t667 = (v13782 - v13789)
  t668 = zext<?>(v14119)
  t669 = (v14134 - v13832)
  t670 = ((v14125 + extract<31:0>(v14079)) + zext<?>(v14138))
  t671 = zext<?>(v14204)
  t672 = (v14134 - v13796)
  t673 = ((v14216 + extract<31:0>(v14062)) + zext<?>(v14238))
  t674 = (v14244 - v14144)
  t675 = extract<63:56>(v14391)
  t676 = extract<55:48>(v14391)
  t677 = extract<47:40>(v14391)
  t678 = extract<39:32>(v14391)
  t679 = extract<31:24>(v14391)
  t680 = extract<23:16>(v14391)
  t681 = extract<15:8>(v14391)
  t682 = extract<63:56>(v14523)
  t683 = extract<55:48>(v14523)
  t684 = extract<47:40>(v14523)
  t685 = extract<39:32>(v14523)
  t686 = extract<31:24>(v14523)
  t687 = extract<23:16>(v14523)
  t688 = extract<15:8>(v14523)
  t689 = extract<31:0>(v15008)
  t690 = extract<63:56>(v15011)
  t691 = extract<55:48>(v15011)
  t692 = extract<47:40>(v15011)
  t693 = extract<39:32>(v15011)
  t694 = extract<31:24>(v15008)
  t695 = extract<23:16>(v15008)
  t696 = extract<15:8>(v15008)
  t697 = (0x171bc330 & v15010)
  t698 = extract<63:56>(v15205)
  t699 = extract<55:48>(v15205)
  t700 = extract<47:40>(v15205)
  t701 = extract<39:32>(v15205)
  t702 = extract<31:24>(v15205)
  t703 = extract<23:16>(v15205)
  t704 = extract<15:8>(v15205)
  t705 = extract<63:56>(v15223)
  t706 = extract<55:48>(v15223)
  t707 = extract<47:40>(v15223)
  t708 = extract<39:32>(v15223)
  t709 = extract<31:24>(v15223)
  t710 = extract<23:16>(v15223)
  t711 = extract<15:8>(v15223)
  t712 = (v15011 - v15184)
  t713 = (v15378 - v15184)
  t714 = extract<7:0>(v8556)
  t715 = (v15459 - v15452)
  t716 = (extract<31:0>(v15388) + zext<?>(v15463))
  t717 = (v15459 - v15378)
  t718 = extract<63:56>(v15591)
  t719 = extract<55:48>(v15591)
  t720 = extract<47:40>(v15591)
  t721 = extract<39:32>(v15591)
  t722 = extract<31:24>(v15591)
  t723 = extract<23:16>(v15591)
  t724 = extract<15:8>(v15591)
  t725 = extract<63:56>(v15604)
  t726 = extract<55:48>(v15604)
  t727 = extract<47:40>(v15604)
  t728 = extract<39:32>(v15604)
  t729 = extract<31:24>(v15604)
  t730 = extract<23:16>(v15604)
  t731 = extract<15:8>(v15604)
  t732 = extract<63:56>(v15617)
  t733 = extract<55:48>(v15617)
  t734 = extract<47:40>(v15617)
  t735 = extract<39:32>(v15617)
  t736 = extract<31:24>(v15617)
  t737 = extract<23:16>(v15617)
  t738 = extract<15:8>(v15617)
  t739 = extract<63:56>(v15630)
  t740 = extract<55:48>(v15630)
  t741 = extract<47:40>(v15630)
  t742 = extract<39:32>(v15630)
  t743 = extract<31:24>(v15630)
  t744 = extract<23:16>(v15630)
  t745 = extract<15:8>(v15630)
  t746 = (extract<31:0>(v15369) + zext<?>(v15555))
  t747 = (v15656 - v15469)
  t748 = extract<63:56>(v15706)
  t749 = extract<55:48>(v15706)
  t750 = extract<47:40>(v15706)
  t751 = extract<39:32>(v15706)
  t752 = extract<31:24>(v15706)
  t753 = extract<23:16>(v15706)
  t754 = extract<15:8>(v15706)
  t755 = extract<63:56>(v15860)
  t756 = extract<55:48>(v15860)
  t757 = extract<47:40>(v15860)
  t758 = extract<39:32>(v15860)
  t759 = extract<31:24>(v15860)
  t760 = extract<23:16>(v15860)
  t761 = extract<15:8>(v15860)
  t762 = extract<63:56>(v16842)
  t763 = extract<55:48>(v16842)
  t764 = extract<47:40>(v16842)
  t765 = extract<39:32>(v16842)
  t766 = extract<31:24>(v16842)
  t767 = extract<23:16>(v16842)
  t768 = extract<15:8>(v16842)
  t769 = extract<63:56>(v16871)
  t770 = extract<55:48>(v16871)
  t771 = extract<47:40>(v16871)
  t772 = extract<39:32>(v16871)
  t773 = extract<31:24>(v16871)
  t774 = extract<23:16>(v16871)
  t775 = extract<15:8>(v16871)
  t776 = extract<63:56>(v16875)
  t777 = extract<55:48>(v16875)
  t778 = extract<47:40>(v16875)
  t779 = extract<39:32>(v16875)
  t780 = extract<31:24>(v16875)
  t781 = extract<23:16>(v16875)
  t782 = extract<15:8>(v16875)
  t783 = extract<63:56>(v16873)
  t784 = extract<55:48>(v16873)
  t785 = extract<47:40>(v16873)
  t786 = extract<39:32>(v16873)
  t787 = extract<31:24>(v16873)
  t788 = extract<23:16>(v16873)
  t789 = extract<15:8>(v16873)
  t790 = extract<63:56>(v17079)
  t791 = extract<55:48>(v17079)
  t792 = extract<47:40>(v17079)
  t793 = extract<39:32>(v17079)
  t794 = extract<31:24>(v17079)
  t795 = extract<23:16>(v17079)
  t796 = extract<15:8>(v17079)
  t797 = (extract<31:0>(v16875) * 0xe204207f)
  t798 = (v17248 & 0xfff)
  t799 = extract<31:24>(v17257)
  t800 = extract<23:16>(v17257)
  t801 = extract<15:8>(v17257)
  t802 = extract<7:0>(v17257)
  t803 = (v17248 >> 0x18)
  t804 = extract<31:24>(v17276)
  t805 = extract<23:16>(v17276)
  t806 = extract<15:8>(v17276)
  t807 = (v17257 * 0xf80)
  t808 = (v17276 * 0xf67)
  t809 = (v17296 + v17291)
  t810 = (v17248 & 0xfff000)
  t811 = (v17312 >> 0xc)
  t812 = extract<31:24>(v17320)
  t813 = extract<23:16>(v17320)
  t814 = extract<15:8>(v17320)
  t815 = (v17320 * 0x907)
  t816 = (v17301 + v17337)
  t817 = (v17257 * 0x907)
  t818 = (v17351 >> 0xc)
  t819 = (v17358 + v17342)
  t820 = (v17320 * 0xf67)
  t821 = (v17375 >> 0xc)
  t822 = (v17382 + v17366)
  t823 = (v17375 << 0xc)
  t824 = (v17257 * 0xf67)
  t825 = (v17423 + v17431)
  t826 = (v17351 << 0xc)
  t827 = extract<31:0>((v17437 + v17446))
  t828 = extract<31:0>((v17446 + v17437))
  t829 = (v17456 + 0x3626d)
  t830 = (v17436 & 0xffffff)
  t831 = (v17453 & 0xffffff)
  t832 = (v17453 & 0x7ffff)
  t833 = (v17459 & 0x7ffff)
  t834 = (v17482 >> 0x13)
  t835 = (v17431 - v17472)
  t836 = (v17482 - v17472)
  t837 = ((extract<31:0>(v17533) + v17390) + zext<?>(v17537))
  t838 = (v17543 << 0x5)
  t839 = (v17500 - v17492)
  t840 = extract<31:0>((v17568 + v17553))
  t841 = (v17576 + 0x1519)
  t842 = (v17579 & 0xffff)
  t843 = (v17592 >> 0x9)
  t844 = (v17579 >> 0xc)
  t845 = (v17618 & 0x1)
  t846 = (((extract<7:0>(v17600) + 0x5) & 0x7) - 0x5)
  t847 = (v17579 << 0x13)
  t848 = (v17671 | v17500)
  t849 = extract<63:56>(v17680)
  t850 = extract<55:48>(v17680)
  t851 = extract<47:40>(v17680)
  t852 = extract<39:32>(v17680)
  t853 = extract<31:24>(v17679)
  t854 = extract<23:16>(v17679)
  t855 = extract<15:8>(v17679)
  t856 = (v17679 >> (zext<32>((((extract<7:0>(v17626) + zext<?>(v17643)) << 0x3) | ((extract<7:0>(v17600) + 0x5) & 0x7))) & 0x1f))
  t857 = extract<31:24>(v17700)
  t858 = extract<23:16>(v17700)
  t859 = extract<15:8>(v17700)
  t860 = extract<63:56>(v17874)
  t861 = extract<55:48>(v17874)
  t862 = extract<47:40>(v17874)
  t863 = extract<39:32>(v17874)
  t864 = extract<31:24>(v17874)
  t865 = extract<23:16>(v17874)
  t866 = extract<15:8>(v17874)
  t867 = extract<63:56>(v17970)
  t868 = extract<55:48>(v17970)
  t869 = extract<47:40>(v17970)
  t870 = extract<39:32>(v17970)
  t871 = extract<31:24>(v17970)
  t872 = extract<23:16>(v17970)
  t873 = extract<15:8>(v17970)
  t874 = extract<31:0>(v17988)
  t875 = ((v17975 == 1) ? 0x1 : 0x0)
  t876 = extract<63:56>(v18064)
  t877 = extract<55:48>(v18064)
  t878 = extract<47:40>(v18064)
  t879 = extract<39:32>(v18064)
  t880 = extract<31:24>(v18064)
  t881 = extract<23:16>(v18064)
  t882 = extract<15:8>(v18064)
  t883 = extract<63:56>(v18103)
  t884 = extract<55:48>(v18103)
  t885 = extract<47:40>(v18103)
  t886 = extract<39:32>(v18103)
  t887 = extract<31:24>(v18103)
  t888 = extract<23:16>(v18103)
  t889 = extract<15:8>(v18103)
  t890 = extract<63:56>(v18129)
  t891 = extract<55:48>(v18129)
  t892 = extract<47:40>(v18129)
  t893 = extract<39:32>(v18129)
  t894 = extract<31:24>(v18129)
  t895 = extract<23:16>(v18129)
  t896 = extract<15:8>(v18129)
  t897 = extract<63:56>(v18142)
  t898 = extract<55:48>(v18142)
  t899 = extract<47:40>(v18142)
  t900 = extract<39:32>(v18142)
  t901 = extract<31:24>(v18142)
  t902 = extract<23:16>(v18142)
  t903 = extract<15:8>(v18142)
  t904 = extract<63:56>(v18155)
  t905 = extract<55:48>(v18155)
  t906 = extract<47:40>(v18155)
  t907 = extract<39:32>(v18155)
  t908 = extract<31:24>(v18155)
  t909 = extract<23:16>(v18155)
  t910 = extract<15:8>(v18155)
  t911 = extract<63:56>(v18181)
  t912 = extract<55:48>(v18181)
  t913 = extract<47:40>(v18181)
  t914 = extract<39:32>(v18181)
  t915 = extract<31:24>(v18181)
  t916 = extract<23:16>(v18181)
  t917 = extract<15:8>(v18181)
  t918 = extract<63:56>(v18259)
  t919 = extract<55:48>(v18259)
  t920 = extract<47:40>(v18259)
  t921 = extract<39:32>(v18259)
  t922 = extract<31:24>(v18259)
  t923 = extract<23:16>(v18259)
  t924 = extract<15:8>(v18259)
  t925 = extract<31:0>(v18279)
  t926 = (v17990 & extract<31:0>(v18279))
  t927 = extract<63:56>(v18291)
  t928 = extract<55:48>(v18291)
  t929 = extract<47:40>(v18291)
  t930 = extract<39:32>(v18291)
  t931 = extract<31:24>(v18290)
  t932 = extract<23:16>(v18290)
  t933 = extract<15:8>(v18290)
  t934 = extract<63:56>(v18309)
  t935 = extract<55:48>(v18309)
  t936 = extract<47:40>(v18309)
  t937 = extract<39:32>(v18309)
  t938 = extract<31:24>(v18309)
  t939 = extract<23:16>(v18309)
  t940 = extract<15:8>(v18309)
  t941 = extract<63:56>(v18485)
  t942 = extract<55:48>(v18485)
  t943 = extract<47:40>(v18485)
  t944 = extract<39:32>(v18485)
  t945 = extract<31:24>(v18485)
  t946 = extract<23:16>(v18485)
  t947 = extract<15:8>(v18485)
  t948 = extract<63:56>(v18528)
  t949 = extract<55:48>(v18528)
  t950 = extract<47:40>(v18528)
  t951 = extract<39:32>(v18528)
  t952 = extract<31:24>(v18528)
  t953 = extract<23:16>(v18528)
  t954 = extract<15:8>(v18528)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815a6fa1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804b868e: mov rbp, rsp
    rbp = v2783;

    // 0x1804b8698: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804b86a3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1804b86af: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804b86bb: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1804b86c7: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1804b86cf: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1804b8708: mov r11, rdi
    r11 = v2901;

    // 0x1804b870b: add rcx, rax
    rcx = t1;

    // 0x1804b8715: mov rdx, rsi
    rdx = v2913;

    // 0x1804b8718: mov r14, rsi
    r14 = v2913;

    // 0x1804b871b: sub rdx, rcx
    rdx = t2;

    // 0x1804b8728: add rsi, rdx
    rsi = t3;

    // 0x1804b8732: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1804b873e: imul rsi, rdi
    rsi = v2929;

    // 0x1804b8742: add rsi, rcx
    rsi = t4;

    // 0x1804b8745: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1804b8754: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1804b8763: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1804b8772: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1804b877e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1804b8786: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1804b8795: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1804b87a4: mov r15, qword ptr [r12 + 0x198]
    r15 = v2729;

    // 0x1804b87cd: mov r8, r9
    r8 = v3057;

    // 0x1804b87ee: or rsi, r8
    rsi = v3072;

    // 0x1804b87f4: mov r8, r9
    r8 = v3057;

    // 0x1804b8817: or rsi, rdi
    rsi = v3183;

    // 0x1804b881a: mov rdi, r14
    rdi = v2917;

    // 0x1804b8820: imul rdi, r11
    rdi = v3199;

    // 0x1804b882f: sub rcx, rsi
    rcx = t5;

    // 0x1804b8840: add rcx, rbp
    rcx = v2795;

    // 0x1804b884a: mov r8, r14
    r8 = v2917;

    // 0x1804b884d: mov rsi, r14
    rsi = v2917;

    // 0x1804b8853: imul r8, r11
    r8 = v3265;

    // 0x1804b8857: mov r12, r11
    r12 = v2903;

    // 0x1804b8884: sub rax, rcx
    rax = t6;

    // 0x1804b8887: add rax, rdi
    rax = t7;

    // 0x1804b888a: sub rax, r8
    rax = t8;

    // 0x1804b8897: add r14, rax
    r14 = t9;

    // 0x1804b889d: imul r14, rdx
    r14 = v3355;

    // 0x1804b88ab: mov rdx, r15
    rdx = v3053;

    // 0x1804b88ae: mov rax, r15
    rax = v3053;

    // 0x1804b88bb: mov rdi, r15
    rdi = v3053;

    // 0x1804b88d9: mov r9, r15
    r9 = v3053;

    // 0x1804b88e3: mov rcx, r9
    rcx = v3447;

    // 0x1804b88ea: mov r15, r9
    r15 = v3447;

    // 0x1804b88fe: mov r11, rdx
    r11 = v3377;

    // 0x1804b8908: mov rcx, r11
    rcx = v3487;

    // 0x1804b890f: mov rbx, r11
    rbx = v3487;

    // 0x1804b895c: mov r10, rdx
    r10 = v3377;

    // 0x1804b895f: mov rsi, rdx
    rsi = v3377;

    // 0x1804b8970: mov rcx, r10
    rcx = v3618;

    // 0x1804b8977: mov r11, r10
    r11 = v3618;

    // 0x1804b8988: mov rdx, r15
    rdx = v3523;

    // 0x1804b89bb: mov r10, rsi
    r10 = v3598;

    // 0x1804b89c5: mov rsi, rax
    rsi = v3709;

    // 0x1804b89c8: mov rcx, r10
    rcx = v3720;

    // 0x1804b89cf: mov r11, r10
    r11 = v3720;

    // 0x1804b8a2b: mov r10, rsi
    r10 = v3818;

    // 0x1804b8a39: add r9, rdi
    r9 = v3548;

    // 0x1804b8a3c: imul r9, r12
    r9 = v3864;

    // 0x1804b8a47: mov rcx, rax
    rcx = v3751;

    // 0x1804b8a74: add rsi, rcx
    rsi = v3932;

    // 0x1804b8a7e: mov r14, qword ptr [rbp - 0x68]
    r14 = v3307;

    // 0x1804b8a82: imul rsi, r14
    rsi = v3948;

    // 0x1804b8a97: mov rsi, r12
    rsi = v3930;

    // 0x1804b8a9a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2999;

    // 0x1804b8abd: imul rdi, rsi
    rdi = v3997;

    // 0x1804b8ad8: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3040;

    // 0x1804b8adf: sub ecx, r9d
    rcx = t10;

    // 0x1804b8b08: mov rax, qword ptr [rbp - 0x20]
    rax = v3012;

    // 0x1804b8b0c: sub rax, r15
    rax = t11;

    // 0x1804b8b0f: add rax, rcx
    rax = t12;

    // 0x1804b8b1c: add rsi, rax
    rsi = t13;

    // 0x1804b8b29: mov rdx, r9
    rdx = v3964;

    // 0x1804b8b2c: mov r11, r9
    r11 = v3964;

    // 0x1804b8b2f: xor rdx, r8
    rdx = v4134;

    // 0x1804b8b36: mov rcx, rdx
    rcx = v4147;

    // 0x1804b8b3d: mov rdi, rdx
    rdi = v4147;

    // 0x1804b8b54: mov r10, r11
    r10 = v4138;

    // 0x1804b8b57: xor r10, r9
    r10 = v4183;

    // 0x1804b8b5e: mov rcx, r10
    rcx = v4194;

    // 0x1804b8b65: mov rdx, r10
    rdx = v4194;

    // 0x1804b8b87: mov r9, r11
    r9 = v4138;

    // 0x1804b8b8a: xor r9, r8
    r9 = v4245;

    // 0x1804b8b91: mov rcx, r9
    rcx = v4256;

    // 0x1804b8b98: mov r10, r9
    r10 = v4256;

    // 0x1804b8bc6: mov rdi, r15
    rdi = v4104;

    // 0x1804b8bc9: mov rax, r15
    rax = v4104;

    // 0x1804b8bd1: or r8, rcx
    r8 = v4287;

    // 0x1804b8be1: mov r9, r11
    r9 = v4138;

    // 0x1804b8beb: xor r9, r8
    r9 = v4349;

    // 0x1804b8bf2: mov rcx, r9
    rcx = v4371;

    // 0x1804b8bf9: mov r10, r9
    r10 = v4371;

    // 0x1804b8c24: imul r8, rsi
    r8 = v4126;

    // 0x1804b8c28: add r8, rdi
    r8 = t14;

    // 0x1804b8c48: mov r15, r14
    r15 = v3958;

    // 0x1804b8c4b: imul r8, r14
    r8 = v4448;

    // 0x1804b8c58: or r11, rcx
    r11 = v4489;

    // 0x1804b8c68: mov r8, rax
    r8 = v4323;

    // 0x1804b8c78: mov r10, r11
    r10 = v4498;

    // 0x1804b8c7b: xor r10, r9
    r10 = v4524;

    // 0x1804b8c82: mov rcx, r10
    rcx = v4535;

    // 0x1804b8c89: mov rax, r10
    rax = v4535;

    // 0x1804b8cb1: mov r9, r11
    r9 = v4498;

    // 0x1804b8cb4: xor r9, r8
    r9 = v4585;

    // 0x1804b8cbb: mov rcx, r9
    rcx = v4596;

    // 0x1804b8cc2: mov r10, r9
    r10 = v4596;

    // 0x1804b8ce3: mov rbx, rcx
    rbx = v4645;

    // 0x1804b8ced: mov r8, r11
    r8 = v4498;

    // 0x1804b8cf0: mov r10, r11
    r10 = v4498;

    // 0x1804b8d04: xor r8, r11
    r8 = v4680;

    // 0x1804b8d0b: mov rcx, r8
    rcx = v4689;

    // 0x1804b8d12: mov r9, r8
    r9 = v4689;

    // 0x1804b8d23: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2903;

    // 0x1804b8d2a: imul rdx, r14
    rdx = v4475;

    // 0x1804b8d2e: mov r11, rax
    r11 = v4581;

    // 0x1804b8d5d: mov r9, r10
    r9 = v4667;

    // 0x1804b8d60: xor r9, r8
    r9 = v4780;

    // 0x1804b8d67: mov rcx, r9
    rcx = v4791;

    // 0x1804b8d6e: mov r10, r9
    r10 = v4791;

    // 0x1804b8d96: or rax, rbx
    rax = v4652;

    // 0x1804b8d9c: or rax, rcx
    rax = v4840;

    // 0x1804b8dba: add rax, rdi
    rax = v4899;

    // 0x1804b8dc1: imul rax, r15
    rax = v4911;

    // 0x1804b8dfd: mov rdx, r11
    rdx = v4974;

    // 0x1804b8e10: imul rax, r14
    rax = v4957;

    // 0x1804b8e2b: add rdx, rsi
    rdx = v5018;

    // 0x1804b8e31: imul rdx, r15
    rdx = v5030;

    // 0x1804b8e66: mov rcx, r11
    rcx = v4974;

    // 0x1804b8e79: imul r10, r14
    r10 = v5082;

    // 0x1804b8e98: add rcx, rdx
    rcx = v5152;

    // 0x1804b8ec9: mov rcx, r11
    rcx = v4974;

    // 0x1804b8edc: imul r10, r14
    r10 = v5202;

    // 0x1804b8efb: add rcx, rdx
    rcx = v5272;

    // 0x1804b8f2c: mov rcx, r11
    rcx = v4974;

    // 0x1804b8f3f: imul r10, r14
    r10 = v5322;

    // 0x1804b8f61: mov r10, r8
    r10 = v4879;

    // 0x1804b8f64: add rcx, rdx
    rcx = v5392;

    // 0x1804b8f98: mov rcx, r11
    rcx = v4974;

    // 0x1804b8fab: mov rcx, r9
    rcx = v5444;

    // 0x1804b8fae: imul rcx, r14
    rcx = v5481;

    // 0x1804b8fcd: add rcx, rdx
    rcx = v5516;

    // 0x1804b8fe1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2999;

    // 0x1804b8fe8: mov rsi, rcx
    rsi = v5556;

    // 0x1804b900b: mov rdx, r11
    rdx = v4974;

    // 0x1804b9011: mov rcx, rdx
    rcx = v5597;

    // 0x1804b9014: mov rbx, rdx
    rbx = v5597;

    // 0x1804b9027: imul r8, r14
    r8 = v5578;

    // 0x1804b9032: mov r11, r14
    r11 = v4729;

    // 0x1804b904c: add rcx, rdx
    rcx = v5662;

    // 0x1804b9060: mov r14, r13
    r14 = v2859;

    // 0x1804b9090: imul rdx, qword ptr [rbp - 0x68]
    rdx = v5723;

    // 0x1804b90cd: mov rcx, rbx
    rcx = v5607;

    // 0x1804b90e0: imul r12, r11
    r12 = v5783;

    // 0x1804b9106: add r9, rdx
    r9 = v5864;

    // 0x1804b9133: mov rcx, rbx
    rcx = v5607;

    // 0x1804b9146: imul r8, r11
    r8 = v5914;

    // 0x1804b9161: add rcx, rdx
    rcx = v5973;

    // 0x1804b917a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5050;

    // 0x1804b9180: mov r11, qword ptr [rbp - 0x20]
    r11 = v4925;

    // 0x1804b91ae: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3307;

    // 0x1804b91b2: mov rax, qword ptr [rbp - 0x38]
    rax = v5164;

    // 0x1804b91b6: imul rax, rsi
    rax = v6101;

    // 0x1804b91c2: mov rax, qword ptr [rbp - 0x60]
    rax = v5284;

    // 0x1804b91c6: imul rax, rsi
    rax = v6135;

    // 0x1804b91d5: mov rax, qword ptr [rbp - 0x90]
    rax = v5406;

    // 0x1804b91dc: imul rax, rsi
    rax = v6169;

    // 0x1804b91eb: mov rax, qword ptr [rbp - 0x28]
    rax = v5528;

    // 0x1804b91ef: imul rax, rsi
    rax = v6203;

    // 0x1804b91fe: mov rax, qword ptr [rbp - 0xe0]
    rax = v5674;

    // 0x1804b9205: imul rax, rsi
    rax = v6237;

    // 0x1804b9221: imul r9, rsi
    r9 = v5887;

    // 0x1804b9267: imul rcx, rsi
    rcx = v5985;

    // 0x1804b9277: mov r9, r11
    r9 = v6028;

    // 0x1804b9283: mov rcx, r15
    rcx = v6072;

    // 0x1804b92a8: mov r8, rcx
    r8 = v6426;

    // 0x1804b92ba: mov r13, r8
    r13 = v6467;

    // 0x1804b92dc: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6030;

    // 0x1804b9357: mov rax, qword ptr [rbp - 0x18]
    rax = v5050;

    // 0x1804b935e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4925;

    // 0x1804b9369: mov rax, qword ptr [rbp - 0x10]
    rax = v6030;

    // 0x1804b9370: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5695;

    // 0x1804b942b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4925;

    // 0x1804b943d: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v6467;

    // 0x1804b944a: mov r12, rdi
    r12 = v7105;

    // 0x1804b9456: mov r14, qword ptr [rbp - 0x30]
    r14 = v6017;

    // 0x1804b946d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5050;

    // 0x1804b9474: mov r8, qword ptr [rbp - 0x10]
    r8 = v6030;

    // 0x1804b94ae: mov r8, qword ptr [rbp - 0x38]
    r8 = v6103;

    // 0x1804b94cd: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3307;

    // 0x1804b94e7: mov r9, qword ptr [rbp - 0x98]
    r9 = v5695;

    // 0x1804b94f1: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5560;

    // 0x1804b9515: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5607;

    // 0x1804b9529: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v7356;

    // 0x1804b9537: mov rdi, rsi
    rdi = v7393;

    // 0x1804b954c: add rcx, rdx
    rcx = v7417;

    // 0x1804b954f: mov r8, rcx
    r8 = v7429;

    // 0x1804b9573: mov rax, qword ptr [rbp - 0x138]
    rax = v2986;

    // 0x1804b957a: shr rax, 2
    rax = t15;

    // 0x1804b957e: mov eax, eax
    rax = t16;

    // 0x1804b9584: imul r10, rax
    r10 = t17;

    // 0x1804b9588: mov rcx, r15
    rcx = v7262;

    // 0x1804b9590: lea esi, [r15 + r10]
    rsi = t18;

    // 0x1804b9594: mov r11, r15
    r11 = v7262;

    // 0x1804b959b: mov edx, esi
    rdx = t18;

    // 0x1804b95a1: sub esi, ecx
    rsi = t18;

    // 0x1804b95b4: imul r8, rbx
    r8 = v7437;

    // 0x1804b95bf: mov ecx, r10d
    rcx = t19;

    // 0x1804b95c2: mov r12, r10
    r12 = v7492;

    // 0x1804b95ce: and ecx, edi
    rcx = t20;

    // 0x1804b95d0: and edx, edi
    rdx = t21;

    // 0x1804b95d2: mov edi, esi
    rdi = t18;

    // 0x1804b95d4: and edi, 0x757
    rdi = t22;

    // 0x1804b95da: lea edi, [r14 + rdi*2]
    rdi = t23;

    // 0x1804b95de: neg edi
    rdi = t24;

    // 0x1804b95e0: lea r13d, [rsi + rdi]
    r13 = t25;

    // 0x1804b95e4: add r13d, 0xf57
    r13 = t26;

    // 0x1804b95eb: lea ebx, [rsi + 0xf57]
    rbx = t27;

    // 0x1804b95f6: and esi, edi
    rsi = t28;

    // 0x1804b95f8: and ebx, edi
    rbx = t29;

    // 0x1804b95fa: and r13d, edi
    r13 = t30;

    // 0x1804b9607: shr r12d, 0xc
    r12 = t31;

    // 0x1804b960b: lea r10d, [r11 + r12]
    r10 = t31;

    // 0x1804b960f: and r12d, r14d
    r12 = t32;

    // 0x1804b962c: add r10d, r8d
    r10 = t31;

    // 0x1804b962f: mov r15d, r10d
    r15 = t31;

    // 0x1804b9632: and r15d, r14d
    r15 = t33;

    // 0x1804b9635: sub r10d, r9d
    r10 = t31;

    // 0x1804b9638: sub r10d, edi
    r10 = t31;

    // 0x1804b963b: mov ecx, r10d
    rcx = t31;

    // 0x1804b963e: and ecx, r14d
    rcx = t34;

    // 0x1804b964a: mov edx, r10d
    rdx = t31;

    // 0x1804b964d: adc dx, 0
    rdx = t35;

    // 0x1804b9651: shr esi, 0xb
    rsi = t36;

    // 0x1804b9654: lea r14d, [rsi + r10*2]
    r14 = t37;

    // 0x1804b9658: and r14d, 0x96f
    r14 = t38;

    // 0x1804b9665: seta sil
    rsi = t39;

    // 0x1804b9669: add edx, 0x4b7
    rdx = t40;

    // 0x1804b966f: mov r10d, edx
    r10 = t40;

    // 0x1804b9672: sub edx, r14d
    rdx = t41;

    // 0x1804b9675: sub edx, esi
    rdx = t42;

    // 0x1804b9677: mov ebx, edx
    rbx = t42;

    // 0x1804b9679: shl edx, 0xc
    rdx = t43;

    // 0x1804b967c: or edx, r13d
    rdx = t44;

    // 0x1804b967f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7262;

    // 0x1804b968a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7492;

    // 0x1804b968e: shr ecx, 0x18
    rcx = t45;

    // 0x1804b9691: add cl, r13b
    rcx = t46;

    // 0x1804b969e: add al, cl
    rax = t47;

    // 0x1804b96a5: and r10d, ecx
    r10 = t48;

    // 0x1804b96a8: and ebx, ecx
    rbx = t49;

    // 0x1804b96c5: add r8b, al
    r8 = t47;

    // 0x1804b96c8: mov r11d, dword ptr [rbp - 0xd8]
    r11 = t34;

    // 0x1804b96f3: lea eax, [rcx + r8]
    rax = t50;

    // 0x1804b96f7: add al, al
    rax = t51;

    // 0x1804b96f9: and al, 0x9a
    rax = t52;

    // 0x1804b96ff: seta bl
    rbx = t53;

    // 0x1804b9702: add r14d, esi
    r14 = t54;

    // 0x1804b9705: neg r14d
    r14 = t55;

    // 0x1804b970f: sete dil
    rdi = t56;

    // 0x1804b9713: and sil, dil
    rsi = t57;

    // 0x1804b9716: or sil, bl
    rsi = t58;

    // 0x1804b9719: or sil, al
    rsi = t59;

    // 0x1804b971c: mov eax, esi
    rax = t60;

    // 0x1804b971e: mul r13b
    rax = t61;

    // 0x1804b9725: adc r8b, cl
    r8 = t62;

    // 0x1804b9728: add r8b, al
    r8 = t63;

    // 0x1804b972b: add r8b, 0x4d
    r8 = t64;

    // 0x1804b972f: movzx eax, r8b
    rax = t65;

    // 0x1804b9733: shl eax, 0x18
    rax = t66;

    // 0x1804b973b: and edx, ecx
    rdx = t67;

    // 0x1804b973d: or edx, eax
    rdx = t68;

    // 0x1804b9749: mov r14, qword ptr [rbp - 0x98]
    r14 = v5695;

    // 0x1804b9760: imul rdi, qword ptr [rbp - 0x10]
    rdi = t69;

    // 0x1804b9765: mov rax, qword ptr [rbp - 0x38]
    rax = v7262;

    // 0x1804b976d: lea ecx, [rax + rdi]
    rcx = t70;

    // 0x1804b9770: mov r9, rdi
    r9 = v8232;

    // 0x1804b977a: mov r8, rax
    r8 = v8236;

    // 0x1804b977d: mov eax, ecx
    rax = t70;

    // 0x1804b977f: mov r11, qword ptr [rbp - 0x30]
    r11 = v6017;

    // 0x1804b9787: sub ecx, edi
    rcx = t70;

    // 0x1804b978f: mov r8d, r9d
    r8 = t71;

    // 0x1804b9792: shr r8d, 0x11
    r8 = t72;

    // 0x1804b9796: add r8d, edi
    r8 = t72;

    // 0x1804b979c: sub r8d, esi
    r8 = t72;

    // 0x1804b979f: mov edi, r9d
    rdi = t73;

    // 0x1804b97a8: and edi, r9d
    rdi = t74;

    // 0x1804b97ab: and eax, r9d
    rax = t75;

    // 0x1804b97ae: mov esi, ecx
    rsi = t70;

    // 0x1804b97b0: and esi, 0x7f57
    rsi = t76;

    // 0x1804b97b6: lea esi, [r11 + rsi*2]
    rsi = t77;

    // 0x1804b97ba: neg esi
    rsi = t78;

    // 0x1804b97bc: add esi, ecx
    rsi = t79;

    // 0x1804b97be: add esi, 0x17f57
    rsi = t80;

    // 0x1804b97c4: lea ebx, [rcx + 0x17f57]
    rbx = t81;

    // 0x1804b97ca: and ecx, r9d
    rcx = t82;

    // 0x1804b97cd: and ebx, r9d
    rbx = t83;

    // 0x1804b97d2: adc r8w, 0
    r8 = t84;

    // 0x1804b97d7: mov edi, ecx
    rdi = t82;

    // 0x1804b97d9: shr edi, 0x10
    rdi = t85;

    // 0x1804b97de: sbb r8w, 0
    r8 = t84;

    // 0x1804b97e3: lea eax, [rdi + r8*2]
    rax = t86;

    // 0x1804b97e7: and eax, 0x4d4b
    rax = t87;

    // 0x1804b97ec: and esi, r9d
    rsi = t88;

    // 0x1804b97f1: adc ax, 0
    rax = t89;

    // 0x1804b97fb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6137;

    // 0x1804b9809: mov r9, qword ptr [rbp - 0x90]
    r9 = v6171;

    // 0x1804b9814: adc r8w, 0
    r8 = t90;

    // 0x1804b9819: sub r8d, eax
    r8 = t91;

    // 0x1804b981c: shl r8d, 0x11
    r8 = t92;

    // 0x1804b9820: or r8d, esi
    r8 = t93;

    // 0x1804b9823: sub r8d, edx
    r8 = t94;

    // 0x1804b9826: add r8d, 0x4d4a0000
    r8 = t95;

    // 0x1804b982d: mov r10, qword ptr [rbp - 0x68]
    r10 = v3307;

    // 0x1804b9831: imul r8d, r10d
    r8 = t95;

    // 0x1804b9835: add r8d, edx
    r8 = t96;

    // 0x1804b984c: mov r8, qword ptr [rbp - 0x88]
    r8 = v5560;

    // 0x1804b9870: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5607;

    // 0x1804b9884: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v8597;

    // 0x1804b98a4: add rcx, rdx
    rcx = v8656;

    // 0x1804b98b0: mov r8, r9
    r8 = v8497;

    // 0x1804b98b3: mov rdx, r11
    rdx = v8267;

    // 0x1804b98ba: mov r11, rbx
    r11 = v8678;

    // 0x1804b98e3: imul rcx, r10
    rcx = v8668;

    // 0x1804b98f0: mov rbx, rdi
    rbx = v8491;

    // 0x1804b993d: mov rdx, r8
    rdx = v8687;

    // 0x1804b99e4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8491;

    // 0x1804b99f4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8678;

    // 0x1804b9aaf: mov r8, qword ptr [rbp - 0x60]
    r8 = v8491;

    // 0x1804b9ac4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8715;

    // 0x1804b9adf: mov r14, qword ptr [rbp - 0x30]
    r14 = v6017;

    // 0x1804b9aea: mov rdi, r9
    rdi = v9467;

    // 0x1804b9af8: mov r9, qword ptr [rbp - 0x90]
    r9 = v8687;

    // 0x1804b9b0c: mov r8, qword ptr [rbp - 0x10]
    r8 = v8678;

    // 0x1804b9b48: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6205;

    // 0x1804b9b6c: mov r10, qword ptr [rbp - 0x68]
    r10 = v3307;

    // 0x1804b9b88: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5695;

    // 0x1804b9b92: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5560;

    // 0x1804b9bb6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5607;

    // 0x1804b9bca: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v9730;

    // 0x1804b9bea: add rcx, rdx
    rcx = v9789;

    // 0x1804b9bed: mov rdi, rcx
    rdi = v9801;

    // 0x1804b9bf0: mov rax, qword ptr [rbp - 0xa0]
    rax = v4030;

    // 0x1804b9c05: mov rdx, rbx
    rdx = v9636;

    // 0x1804b9c10: mov r11, rcx
    r11 = v9822;

    // 0x1804b9c35: imul rdi, r10
    rdi = v9809;

    // 0x1804b9c7d: mov r13, rbx
    r13 = v9636;

    // 0x1804b9d0e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9822;

    // 0x1804b9db3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9636;

    // 0x1804b9dc8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6017;

    // 0x1804b9e0c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3307;

    // 0x1804b9e25: mov r8, qword ptr [rbp - 0x98]
    r8 = v5695;

    // 0x1804b9e2f: mov r9, qword ptr [rbp - 0x88]
    r9 = v5560;

    // 0x1804b9e53: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5607;

    // 0x1804b9e6f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2903;

    // 0x1804b9e76: imul rcx, r11
    rcx = v10709;

    // 0x1804b9e91: add rcx, rdx
    rcx = v10791;

    // 0x1804b9e94: mov r9, rcx
    r9 = v10799;

    // 0x1804b9eb1: mov r14, r8
    r14 = v10688;

    // 0x1804b9ed1: imul rdx, rsi
    rdx = v10839;

    // 0x1804b9ed5: mov rbx, rsi
    rbx = v10665;

    // 0x1804b9eec: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3027;

    // 0x1804b9ef3: mov rdx, rsi
    rdx = v10884;

    // 0x1804b9ef6: xor rdx, rax
    rdx = v10882;

    // 0x1804b9efd: mov rcx, rdx
    rcx = v10895;

    // 0x1804b9f04: mov rdi, rdx
    rdi = v10895;

    // 0x1804b9f11: mov r8, rdi
    r8 = v10924;

    // 0x1804b9f1e: mov rdi, rsi
    rdi = v10884;

    // 0x1804b9f21: mov r10, rsi
    r10 = v10884;

    // 0x1804b9f24: xor rdi, rdx
    rdi = v10933;

    // 0x1804b9f2b: mov rcx, rdi
    rcx = v10946;

    // 0x1804b9f32: mov rsi, rdi
    rsi = v10946;

    // 0x1804b9f51: mov rdx, r10
    rdx = v10937;

    // 0x1804b9f54: xor rdx, rax
    rdx = v10990;

    // 0x1804b9f5b: mov rcx, rdx
    rcx = v11001;

    // 0x1804b9f62: mov rdi, rdx
    rdi = v11001;

    // 0x1804b9f73: imul r9, rbx
    r9 = v10807;

    // 0x1804b9f90: mov r12, qword ptr [rbp - 0x130]
    r12 = v3223;

    // 0x1804b9fc4: add rax, r12
    rax = v11111;

    // 0x1804b9fc7: mov r15, rax
    r15 = v11119;

    // 0x1804b9ffc: mov r8, r10
    r8 = v10937;

    // 0x1804b9fff: xor r8, rdi
    r8 = v11186;

    // 0x1804ba006: mov rcx, r8
    rcx = v11197;

    // 0x1804ba00d: mov r9, r8
    r9 = v11197;

    // 0x1804ba04a: mov r8, r10
    r8 = v10937;

    // 0x1804ba04d: xor r8, rdi
    r8 = v11280;

    // 0x1804ba054: mov rcx, r8
    rcx = v11291;

    // 0x1804ba05b: mov r9, r8
    r9 = v11291;

    // 0x1804ba0a4: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3377;

    // 0x1804ba0b2: mov rcx, r8
    rcx = v11406;

    // 0x1804ba0b9: mov rdx, r8
    rdx = v11406;

    // 0x1804ba0e2: mov r13, qword ptr [rbp - 0x18]
    r13 = v5050;

    // 0x1804ba0e6: mov r9, r13
    r9 = v11466;

    // 0x1804ba0e9: xor r9, r8
    r9 = v11464;

    // 0x1804ba0f0: mov rcx, r9
    rcx = v11477;

    // 0x1804ba0f7: mov rdi, r9
    rdi = v11477;

    // 0x1804ba10e: mov r10, r13
    r10 = v11466;

    // 0x1804ba111: xor r10, r9
    r10 = v11513;

    // 0x1804ba118: mov rcx, r10
    rcx = v11524;

    // 0x1804ba11f: mov rbx, r10
    rbx = v11524;

    // 0x1804ba146: mov r9, r12
    r9 = v11087;

    // 0x1804ba149: sub r9, r15
    r9 = v11603;

    // 0x1804ba15a: add r8, r9
    r8 = v11624;

    // 0x1804ba160: mov rcx, r11
    rcx = v10758;

    // 0x1804ba169: imul r8, rsi
    r8 = v11626;

    // 0x1804ba16d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3829;

    // 0x1804ba17d: mov rax, r11
    rax = v10758;

    // 0x1804ba1c5: mov r10, r13
    r10 = v11466;

    // 0x1804ba1c8: xor r10, rdi
    r10 = v11757;

    // 0x1804ba1cf: mov rcx, r10
    rcx = v11768;

    // 0x1804ba1d6: mov r14, r10
    r14 = v11768;

    // 0x1804ba1dd: shr r14, cl
    r14 = v11783;

    // 0x1804ba203: mov rsi, rcx
    rsi = v11842;

    // 0x1804ba217: mov r14, r13
    r14 = v11466;

    // 0x1804ba21a: mov r12, r13
    r12 = v11466;

    // 0x1804ba21d: xor r14, r10
    r14 = v11857;

    // 0x1804ba224: mov rcx, r14
    rcx = v11870;

    // 0x1804ba22b: mov r15, r14
    r15 = v11870;

    // 0x1804ba26c: xor r12, r15
    r12 = v11960;

    // 0x1804ba273: mov rcx, r12
    rcx = v11969;

    // 0x1804ba27a: mov rdx, r12
    rdx = v11969;

    // 0x1804ba299: sub rcx, r11
    rcx = v12027;

    // 0x1804ba2bf: mov r13, qword ptr [rbp - 0x98]
    r13 = v5695;

    // 0x1804ba2c9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3307;

    // 0x1804ba2d0: add r8, r11
    r8 = v11656;

    // 0x1804ba2d3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v11605;

    // 0x1804ba2da: sub rdi, rbx
    rdi = v12103;

    // 0x1804ba2e4: imul rdi, rax
    rdi = v12111;

    // 0x1804ba2e8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4840;

    // 0x1804ba2ef: or rcx, qword ptr [rbp - 0x188]
    rcx = v4645;

    // 0x1804ba304: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4498;

    // 0x1804ba30b: xor rdx, r15
    rdx = v12147;

    // 0x1804ba312: mov rax, rdx
    rax = v12158;

    // 0x1804ba319: mov r12, rdx
    r12 = v12158;

    // 0x1804ba33d: sub r9, r11
    r9 = v12218;

    // 0x1804ba340: sub r9, rbx
    r9 = v12226;

    // 0x1804ba353: mov r9, qword ptr [rbp - 0x80]
    r9 = v11070;

    // 0x1804ba357: add r9, qword ptr [rbp - 0x208]
    r9 = v2805;

    // 0x1804ba35e: add r9, qword ptr [rbp - 0x48]
    r9 = v12262;

    // 0x1804ba365: add r9, rbx
    r9 = v12278;

    // 0x1804ba382: imul rcx, r15
    rcx = v12252;

    // 0x1804ba39a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2831;

    // 0x1804ba3a1: sub rdx, rax
    rdx = t97;

    // 0x1804ba3ae: add rcx, rdx
    rcx = t98;

    // 0x1804ba3b1: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v3798;

    // 0x1804ba3bf: mov rdx, r15
    rdx = v12320;

    // 0x1804ba3c6: mov r14, qword ptr [rbp - 0x78]
    r14 = v12119;

    // 0x1804ba3ca: or rdx, r14
    rdx = v12388;

    // 0x1804ba3cd: mov r11, rdx
    r11 = v12403;

    // 0x1804ba3d7: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6002;

    // 0x1804ba410: or rdi, r11
    rdi = v12410;

    // 0x1804ba413: imul rdi, rcx
    rdi = v12371;

    // 0x1804ba424: mov r9, rcx
    r9 = v12504;

    // 0x1804ba452: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2948;

    // 0x1804ba459: mov rax, rsi
    rax = v12546;

    // 0x1804ba45c: imul rax, r8
    rax = t99;

    // 0x1804ba460: add rcx, rax
    rcx = t100;

    // 0x1804ba463: mov r13, qword ptr [rbp - 0x10]
    r13 = v11570;

    // 0x1804ba467: mov rdx, r13
    rdx = v12562;

    // 0x1804ba46a: mov r12, qword ptr [rbp - 0x130]
    r12 = v3223;

    // 0x1804ba471: or rdx, r12
    rdx = v12566;

    // 0x1804ba482: imul rax, rsi
    rax = t101;

    // 0x1804ba489: imul r8, rsi
    r8 = t102;

    // 0x1804ba48d: add rax, rdx
    rax = v12581;

    // 0x1804ba490: sub r8, rdx
    r8 = v12592;

    // 0x1804ba493: mov rdx, r14
    rdx = v12401;

    // 0x1804ba4a1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12058;

    // 0x1804ba4a5: or rcx, qword ptr [rbp - 0xf8]
    rcx = v11662;

    // 0x1804ba4b3: or rcx, rdx
    rcx = v12614;

    // 0x1804ba4c0: imul r8, rcx
    r8 = v12604;

    // 0x1804ba4c4: add r8, rax
    r8 = t103;

    // 0x1804ba4ce: mov r11, qword ptr [rbp - 0x120]
    r11 = v2818;

    // 0x1804ba4d5: mov eax, r11d
    rax = t104;

    // 0x1804ba4d8: and eax, 0x482a06
    rax = t105;

    // 0x1804ba4dd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6017;

    // 0x1804ba4e1: lea eax, [rcx + rax*2]
    rax = t106;

    // 0x1804ba4e4: add rdi, r9
    rdi = t107;

    // 0x1804ba4f8: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2973;

    // 0x1804ba4ff: imul rdx, r9
    rdx = t108;

    // 0x1804ba511: imul r9, rdx
    r9 = t109;

    // 0x1804ba51a: lea ebx, [r11 + rdx]
    rbx = t110;

    // 0x1804ba523: and ebx, ecx
    rbx = t111;

    // 0x1804ba525: neg eax
    rax = t112;

    // 0x1804ba527: add eax, r11d
    rax = t113;

    // 0x1804ba52a: add eax, 0x1482a06
    rax = t114;

    // 0x1804ba52f: and eax, ecx
    rax = t115;

    // 0x1804ba537: mov rsi, r11
    rsi = v12700;

    // 0x1804ba53a: shr rsi, 0x19
    rsi = t116;

    // 0x1804ba53e: mov rcx, r11
    rcx = v12700;

    // 0x1804ba541: shr rcx, 0x18
    rcx = t117;

    // 0x1804ba545: and ecx, 0xf7df15
    rcx = t118;

    // 0x1804ba54f: setb dil
    rdi = t119;

    // 0x1804ba557: seta dl
    rdx = t120;

    // 0x1804ba55a: add esi, edi
    rsi = t121;

    // 0x1804ba562: lea r8d, [rsi + r15]
    r8 = t122;

    // 0x1804ba566: mov ebx, r8d
    rbx = t122;

    // 0x1804ba569: and ebx, r14d
    rbx = t123;

    // 0x1804ba56c: sub r8d, ecx
    r8 = t124;

    // 0x1804ba56f: sub r8d, edx
    r8 = t125;

    // 0x1804ba572: and r14d, r8d
    r14 = t126;

    // 0x1804ba575: shl r8, 0x19
    r8 = t127;

    // 0x1804ba579: or rax, r8
    rax = t128;

    // 0x1804ba57c: mov r8, r11
    r8 = v12700;

    // 0x1804ba57f: shr r8, 0x32
    r8 = t129;

    // 0x1804ba583: shr r11, 0x31
    r11 = t130;

    // 0x1804ba587: and r11d, 0x278
    r11 = t131;

    // 0x1804ba597: sete r10b
    r10 = t132;

    // 0x1804ba59b: and r10d, edi
    r10 = t133;

    // 0x1804ba5a3: setb sil
    rsi = t134;

    // 0x1804ba5a7: or esi, r10d
    rsi = t135;

    // 0x1804ba5af: seta dil
    rdi = t136;

    // 0x1804ba5b3: add ecx, edx
    rcx = t137;

    // 0x1804ba5b5: neg ecx
    rcx = t138;

    // 0x1804ba5bf: sete bl
    rbx = t139;

    // 0x1804ba5c2: and ebx, edx
    rbx = t140;

    // 0x1804ba5c4: or ebx, edi
    rbx = t141;

    // 0x1804ba5c6: or ebx, r11d
    rbx = t142;

    // 0x1804ba5c9: add esi, r8d
    rsi = t143;

    // 0x1804ba5cc: sub esi, ebx
    rsi = t144;

    // 0x1804ba5d8: and rax, rcx
    rax = t145;

    // 0x1804ba5db: add esi, 0x213c
    rsi = t146;

    // 0x1804ba5e1: shl rsi, 0x32
    rsi = t147;

    // 0x1804ba5e5: or rax, rsi
    rax = t148;

    // 0x1804ba5f2: imul rcx, rax
    rcx = t149;

    // 0x1804ba5f6: add rax, r9
    rax = t150;

    // 0x1804ba5fd: sub r9, rax
    r9 = v12758;

    // 0x1804ba600: add rcx, r9
    rcx = t151;

    // 0x1804ba607: add rax, rcx
    rax = v13170;

    // 0x1804ba611: sub r9, rcx
    r9 = v13154;

    // 0x1804ba618: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8687;

    // 0x1804ba621: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5050;

    // 0x1804ba627: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6002;

    // 0x1804ba635: mov rbx, rdx
    rbx = v13227;

    // 0x1804ba638: add rsi, rdi
    rsi = v13212;

    // 0x1804ba642: mov rax, rsi
    rax = v13238;

    // 0x1804ba645: sub rax, rcx
    rax = v13257;

    // 0x1804ba64f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7262;

    // 0x1804ba659: add rsi, rdx
    rsi = v13278;

    // 0x1804ba65c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8491;

    // 0x1804ba664: sub rsi, rcx
    rsi = v13289;

    // 0x1804ba66e: sub rsi, rax
    rsi = v13301;

    // 0x1804ba67e: mov rsi, rdx
    rsi = v13299;

    // 0x1804ba681: sub rsi, rcx
    rsi = v13348;

    // 0x1804ba684: sub rsi, rax
    rsi = v13350;

    // 0x1804ba68e: sub rsi, rdi
    rsi = v13358;

    // 0x1804ba691: add rax, rdi
    rax = v13346;

    // 0x1804ba694: mov r11, qword ptr [rbp - 0x28]
    r11 = v9636;

    // 0x1804ba698: mov r8, r11
    r8 = v13393;

    // 0x1804ba69b: sub r8, rax
    r8 = v13395;

    // 0x1804ba69e: add r8, rdx
    r8 = v13299;

    // 0x1804ba6a1: mov r9, qword ptr [rbp - 0x20]
    r9 = v4925;

    // 0x1804ba6b0: add rdx, rdi
    rdx = v13415;

    // 0x1804ba6b3: sub rdx, rcx
    rdx = v13428;

    // 0x1804ba6b6: sub r8, rcx
    r8 = v13405;

    // 0x1804ba6b9: mov r10, qword ptr [rbp - 0x70]
    r10 = v7492;

    // 0x1804ba6bd: mov edi, r10d
    rdi = t152;

    // 0x1804ba6c0: add rdi, rdx
    rdi = v13455;

    // 0x1804ba6d1: mov r15, r8
    r15 = v13444;

    // 0x1804ba6d4: sub r8, rcx
    r8 = v13444;

    // 0x1804ba6d7: mov r14, r8
    r14 = v13487;

    // 0x1804ba6e1: sub rdx, rax
    rdx = v13436;

    // 0x1804ba6e4: sub rdx, rcx
    rdx = v13506;

    // 0x1804ba6e7: mov r9, rdx
    r9 = v13514;

    // 0x1804ba6ea: sub r9, rsi
    r9 = v13522;

    // 0x1804ba6f0: mov r13, r9
    r13 = v13524;

    // 0x1804ba6f6: sub rdi, rax
    rdi = v13457;

    // 0x1804ba6f9: sub rdi, rcx
    rdi = v13543;

    // 0x1804ba6fc: sub rdi, rsi
    rdi = v13551;

    // 0x1804ba703: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9822;

    // 0x1804ba70d: add r11, rdi
    r11 = t153;

    // 0x1804ba710: sub r11, rax
    r11 = v13573;

    // 0x1804ba713: mov r9, rdi
    r9 = v13559;

    // 0x1804ba716: sub r9, rax
    r9 = v13589;

    // 0x1804ba719: mov eax, r9d
    rax = t152;

    // 0x1804ba71c: and eax, ecx
    rax = t154;

    // 0x1804ba725: lea rax, [rbx + rax*2]
    rax = t155;

    // 0x1804ba729: mov r12, r11
    r12 = v13581;

    // 0x1804ba72c: sub r11, rax
    r11 = t156;

    // 0x1804ba734: mov eax, r11d
    rax = t157;

    // 0x1804ba737: and eax, ecx
    rax = t158;

    // 0x1804ba739: lea rax, [rbx + rax*2]
    rax = t159;

    // 0x1804ba73d: mov r8, r11
    r8 = v13624;

    // 0x1804ba745: add r11, rcx
    r11 = t160;

    // 0x1804ba748: mov rbx, r11
    rbx = v13651;

    // 0x1804ba74b: sub r11, rax
    r11 = t161;

    // 0x1804ba758: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13301;

    // 0x1804ba762: mov r10, qword ptr [rbp - 0x150]
    r10 = v13320;

    // 0x1804ba76c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v13358;

    // 0x1804ba79e: and r12, rax
    r12 = t162;

    // 0x1804ba7a1: and rdi, rax
    rdi = t163;

    // 0x1804ba7a4: and r9, rax
    r9 = t164;

    // 0x1804ba7a7: and r8, rax
    r8 = t165;

    // 0x1804ba7b1: and rbx, rax
    rbx = t166;

    // 0x1804ba7bb: and r11, rax
    r11 = t167;

    // 0x1804ba7c8: and rax, qword ptr [rbp - 0xf0]
    rax = t168;

    // 0x1804ba7cf: or rax, r11
    rax = t169;

    // 0x1804ba7dc: imul r8, rax
    r8 = t170;

    // 0x1804ba7e0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12741;

    // 0x1804ba7e4: add rbx, qword ptr [rbp - 0x118]
    rbx = v13861;

    // 0x1804ba7eb: mov rax, qword ptr [rbp - 0xf8]
    rax = v11662;

    // 0x1804ba7f2: or rax, qword ptr [rbp - 0x58]
    rax = v11638;

    // 0x1804ba7fa: mov r14, qword ptr [rbp - 0x40]
    r14 = v13193;

    // 0x1804ba7fe: add r8, r14
    r8 = t171;

    // 0x1804ba801: imul r8, rax
    r8 = v13893;

    // 0x1804ba805: add rbx, r8
    rbx = t172;

    // 0x1804ba80c: sub r14, r8
    r14 = t173;

    // 0x1804ba81f: mov r14, rcx
    r14 = v13691;

    // 0x1804ba85b: seta r14b
    r14 = t174;

    // 0x1804ba868: seta dl
    rdx = t175;

    // 0x1804ba86b: mov r12, qword ptr [rbp - 0x218]
    r12 = v13238;

    // 0x1804ba87c: mov r10, qword ptr [rbp - 0x148]
    r10 = v13714;

    // 0x1804ba88f: adc ecx, esi
    rcx = t176;

    // 0x1804ba891: mov rbx, qword ptr [rbp - 0x150]
    rbx = v13814;

    // 0x1804ba89b: adc ecx, edx
    rcx = t177;

    // 0x1804ba8a4: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v5745;

    // 0x1804ba8b2: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6239;

    // 0x1804ba8cb: mov rdx, qword ptr [rbp - 0x288]
    rdx = v6312;

    // 0x1804ba8d2: mov rsi, qword ptr [rbp - 0x280]
    rsi = v6355;

    // 0x1804ba8e0: adc eax, r15d
    rax = t178;

    // 0x1804ba8e3: mov rsi, qword ptr [rbp - 0x298]
    rsi = v6254;

    // 0x1804ba8ea: mov rdi, qword ptr [rbp - 0x290]
    rdi = v6284;

    // 0x1804ba8fb: adc eax, r14d
    rax = t179;

    // 0x1804ba8fe: sub eax, ecx
    rax = t180;

    // 0x1804ba900: shl rax, 0x23
    rax = t181;

    // 0x1804ba904: or rax, r11
    rax = t182;

    // 0x1804ba911: imul rcx, rax
    rcx = t183;

    // 0x1804ba922: imul rax, qword ptr [rbp - 0xf0]
    rax = t184;

    // 0x1804ba92a: sub rax, qword ptr [rbp - 0x118]
    rax = v14291;

    // 0x1804ba931: sub rax, r8
    rax = t185;

    // 0x1804ba934: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13924;

    // 0x1804ba938: add rcx, rdx
    rcx = t186;

    // 0x1804ba93b: mov r9, qword ptr [rbp - 0x50]
    r9 = v12058;

    // 0x1804ba943: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13905;

    // 0x1804ba947: add rsi, rcx
    rsi = v14327;

    // 0x1804ba94a: sub rax, rcx
    rax = v14303;

    // 0x1804ba94d: sub rdx, rcx
    rdx = v14311;

    // 0x1804ba950: mov r11, qword ptr [rbp - 0x78]
    r11 = v12119;

    // 0x1804ba954: imul rax, r11
    rax = v14337;

    // 0x1804ba958: add rsi, rax
    rsi = t187;

    // 0x1804ba95b: sub rdx, rax
    rdx = t188;

    // 0x1804ba968: add rax, rdx
    rax = t189;

    // 0x1804ba96b: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12320;

    // 0x1804ba96f: imul rax, rbx
    rax = v14377;

    // 0x1804ba973: add rax, rsi
    rax = t190;

    // 0x1804ba97a: mov rax, qword ptr [rbp - 0x240]
    rax = v11160;

    // 0x1804ba988: mov rdi, qword ptr [rbp - 0x230]
    rdi = v11371;

    // 0x1804ba9a7: mov r8, qword ptr [rbp - 0x138]
    r8 = v2986;

    // 0x1804ba9ae: imul rcx, r8
    rcx = t191;

    // 0x1804ba9b2: imul rdi, r8
    rdi = v14439;

    // 0x1804ba9c4: imul rsi, rdi
    rsi = t192;

    // 0x1804ba9c8: mov r10, rdi
    r10 = v14445;

    // 0x1804ba9cb: add rsi, rcx
    rsi = t193;

    // 0x1804ba9ce: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5695;

    // 0x1804ba9db: mov rdi, r8
    rdi = v14439;

    // 0x1804ba9de: shr rdi, cl
    rdi = t194;

    // 0x1804ba9e1: imul r10, rax
    r10 = t195;

    // 0x1804ba9e5: mov rax, r8
    rax = v14439;

    // 0x1804ba9e8: sub rax, rdi
    rax = t196;

    // 0x1804ba9eb: imul rax, rdx
    rax = t197;

    // 0x1804ba9ef: add rax, r10
    rax = t198;

    // 0x1804ba9f2: imul rax, rbx
    rax = v14511;

    // 0x1804ba9f6: add rax, rsi
    rax = t199;

    // 0x1804baa00: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3223;

    // 0x1804baa07: mov rax, qword ptr [rbp - 0x158]
    rax = v12614;

    // 0x1804baa0e: or rax, rdx
    rax = v14544;

    // 0x1804baa11: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11570;

    // 0x1804baa15: or rax, rsi
    rax = v14546;

    // 0x1804baa1b: or rax, qword ptr [rbp - 0x160]
    rax = v14562;

    // 0x1804baa22: mov rcx, rax
    rcx = v14569;

    // 0x1804baa2f: imul rax, rcx
    rax = v14578;

    // 0x1804baa40: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v2999;

    // 0x1804baa59: mov rax, qword ptr [rbp - 0x2c8]
    rax = v3057;

    // 0x1804baa72: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v3751;

    // 0x1804baa81: add rdi, rax
    rdi = v14627;

    // 0x1804baa84: sub r8, rax
    r8 = v14619;

    // 0x1804baa91: mov rax, rcx
    rax = v14623;

    // 0x1804baa98: add rax, r8
    rax = v14639;

    // 0x1804baa9f: add rdi, rax
    rdi = v14663;

    // 0x1804baaa2: sub r8, rax
    r8 = v14639;

    // 0x1804baaa5: mov rax, r9
    rax = v14321;

    // 0x1804baaa8: or rax, qword ptr [rbp - 0x70]
    rax = v13873;

    // 0x1804baaac: mov rcx, qword ptr [rbp - 0x180]
    rcx = v12504;

    // 0x1804baab3: add rcx, r8
    rcx = v14692;

    // 0x1804baab6: imul rcx, rax
    rcx = v14694;

    // 0x1804baaba: add rdi, rcx
    rdi = v14702;

    // 0x1804baac0: mov rax, qword ptr [rbp - 0x128]
    rax = v3027;

    // 0x1804baac7: add rax, r8
    rax = v14714;

    // 0x1804baaca: imul rax, r11
    rax = v14724;

    // 0x1804baae2: mov rax, qword ptr [rbp - 0x28]
    rax = v9636;

    // 0x1804baae9: mov r9, qword ptr [rbp - 0xd0]
    r9 = v13236;

    // 0x1804baaf4: mov rdi, qword ptr [rbp - 0x120]
    rdi = v13415;

    // 0x1804baafb: mov r15, rdi
    r15 = v14787;

    // 0x1804baafe: sub r15, rax
    r15 = v14789;

    // 0x1804bab04: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5050;

    // 0x1804bab0a: sub rbx, rax
    rbx = v14801;

    // 0x1804bab0d: mov r8, qword ptr [rbp - 0x38]
    r8 = v7262;

    // 0x1804bab11: mov rax, r8
    rax = v14818;

    // 0x1804bab14: add rax, rdi
    rax = v14787;

    // 0x1804bab17: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8687;

    // 0x1804bab22: add rax, rcx
    rax = v14832;

    // 0x1804bab29: add rbx, rdi
    rbx = v14787;

    // 0x1804bab2c: mov r10, rdi
    r10 = v14787;

    // 0x1804bab2f: mov rdi, rbx
    rdi = v14844;

    // 0x1804bab32: sub rdi, rsi
    rdi = v14854;

    // 0x1804bab3f: add rcx, r10
    rcx = v14852;

    // 0x1804bab42: sub rcx, rsi
    rcx = v14884;

    // 0x1804bab45: mov r12, rcx
    r12 = v14892;

    // 0x1804bab48: sub rcx, rdi
    rcx = v14892;

    // 0x1804bab52: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8491;

    // 0x1804bab5a: sub rax, rsi
    rax = v14834;

    // 0x1804bab5d: sub rax, rdi
    rax = v14932;

    // 0x1804bab60: add rsi, rdi
    rsi = v14882;

    // 0x1804bab63: sub r10, rsi
    r10 = v14930;

    // 0x1804bab66: mov rsi, r9
    rsi = v14783;

    // 0x1804bab6d: mov r9, rax
    r9 = v14940;

    // 0x1804bab70: sub rax, rcx
    rax = v14940;

    // 0x1804bab73: sub r10, rcx
    r10 = v14956;

    // 0x1804bab80: mov rdx, rsi
    rdx = v14964;

    // 0x1804bab83: mov rax, qword ptr [rbp - 0x278]
    rax = v8232;

    // 0x1804bab8a: mov esi, eax
    rsi = t200;

    // 0x1804bab90: lea r11, [r10 + rsi]
    r11 = v15011;

    // 0x1804bab94: sub r11, rcx
    r11 = v15024;

    // 0x1804bab97: mov r14, r10
    r14 = v14978;

    // 0x1804bab9a: sub r14, rcx
    r14 = v15034;

    // 0x1804baba6: mov r13, r11
    r13 = v15026;

    // 0x1804baba9: sub r11, rsi
    r11 = v15026;

    // 0x1804babb1: and eax, r11d
    rax = t201;

    // 0x1804babb4: lea rsi, [rdx + rax*2]
    rsi = t202;

    // 0x1804babb8: mov rdx, r11
    rdx = v15057;

    // 0x1804babc0: add r11, rax
    r11 = t203;

    // 0x1804babc3: mov rcx, r11
    rcx = v15081;

    // 0x1804babc6: sub r11, rsi
    r11 = t204;

    // 0x1804babc9: mov r8, rbx
    r8 = v14844;

    // 0x1804babd9: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14856;

    // 0x1804babe7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14902;

    // 0x1804babfc: mov r9, qword ptr [rbp - 0x40]
    r9 = v14970;

    // 0x1804bac03: and r13, rax
    r13 = t205;

    // 0x1804bac0c: and rdx, rax
    rdx = t206;

    // 0x1804bac13: and rcx, rax
    rcx = t207;

    // 0x1804bac1f: mov rax, qword ptr [rbp - 0x120]
    rax = v13415;

    // 0x1804bac4d: mov rax, qword ptr [rbp - 0x128]
    rax = v15157;

    // 0x1804bac69: seta dil
    rdi = t208;

    // 0x1804bac6f: mov r8, qword ptr [rbp - 0x40]
    r8 = v15205;

    // 0x1804bac76: seta al
    rax = t209;

    // 0x1804bac79: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v6370;

    // 0x1804bac80: mov r13, qword ptr [rbp - 0x2a8]
    r13 = v6389;

    // 0x1804bac92: mov r13, qword ptr [rbp - 0x28]
    r13 = v15119;

    // 0x1804bac9c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v7537;

    // 0x1804baca3: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7556;

    // 0x1804bacaa: mov r9, qword ptr [rbp - 0xd8]
    r9 = v8557;

    // 0x1804bacc4: and r11, rcx
    r11 = t210;

    // 0x1804bacc7: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15223;

    // 0x1804bacd1: adc ebx, eax
    rbx = t211;

    // 0x1804bacd3: mov rax, qword ptr [rbp - 0x270]
    rax = v8736;

    // 0x1804bacda: mov rcx, qword ptr [rbp - 0x268]
    rcx = v8755;

    // 0x1804bacf5: mov rax, qword ptr [rbp - 0x170]
    rax = v9866;

    // 0x1804bacfc: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9885;

    // 0x1804bad1a: mov rcx, qword ptr [rbp - 0x258]
    rcx = v10863;

    // 0x1804bad21: mov rdx, qword ptr [rbp - 0x248]
    rdx = v11041;

    // 0x1804bad39: mov rax, qword ptr [rbp - 0x80]
    rax = v12331;

    // 0x1804bad49: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v2673;

    // 0x1804bad54: mov rax, qword ptr [rbp - 0x188]
    rax = v12718;

    // 0x1804bad5f: mov rax, qword ptr [rbp - 0x1c8]
    rax = v12681;

    // 0x1804bad6a: mov rax, qword ptr [rbp - 0x30]
    rax = v14391;

    // 0x1804bad75: mov rax, qword ptr [rbp - 0x138]
    rax = v14523;

    // 0x1804bad83: mov rax, qword ptr [rbp - 0xf0]
    rax = v14594;

    // 0x1804bad91: adc r12d, edi
    r12 = t212;

    // 0x1804bad94: sub r12d, ebx
    r12 = t213;

    // 0x1804bad97: shl r12, 0x29
    r12 = t214;

    // 0x1804bad9b: or r12, r11
    r12 = t215;

    // 0x1804bada8: imul r12, rax
    r12 = t216;

    // 0x1804badac: add r12, qword ptr [rbp - 0xe0]
    r12 = v15690;

    // 0x1804badb3: imul r12, qword ptr [rbp - 0x48]
    r12 = v15694;

    // 0x1804badb8: add r12, qword ptr [rbp - 0xe8]
    r12 = v15702;

    // 0x1804badd0: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3040;

    // 0x1804badd7: mov rcx, rdi
    rcx = v15727;

    // 0x1804badda: imul rcx, rax
    rcx = t217;

    // 0x1804bade8: mov r8, qword ptr [rbp - 0x2c0]
    r8 = v4138;

    // 0x1804badf3: add rsi, rcx
    rsi = v15731;

    // 0x1804badf6: imul rsi, qword ptr [rbp - 0x58]
    rsi = v15743;

    // 0x1804bae05: imul rdx, rdi
    rdx = t218;

    // 0x1804bae09: sub rdx, rsi
    rdx = t219;

    // 0x1804bae14: add rdx, rsi
    rdx = v15751;

    // 0x1804bae25: sub rcx, rdx
    rcx = t220;

    // 0x1804bae28: add rcx, rsi
    rcx = v15787;

    // 0x1804bae35: imul rsi, rdi
    rsi = t221;

    // 0x1804bae3c: imul rax, rdi
    rax = t222;

    // 0x1804bae40: add rsi, rdx
    rsi = t223;

    // 0x1804bae43: sub rax, rdx
    rax = t224;

    // 0x1804bae4b: add rsi, rcx
    rsi = v15820;

    // 0x1804bae4e: sub rax, rcx
    rax = v15828;

    // 0x1804bae51: imul rax, qword ptr [rbp - 0x1c0]
    rax = v15848;

    // 0x1804bae59: add rax, rsi
    rax = t225;

    // 0x1804bae6d: mov r12, qword ptr [rbp - 0x208]
    r12 = v2805;

    // 0x1804baea9: mov r14, qword ptr [rbp - 0x2d0]
    r14 = v3818;

    // 0x1804baeb3: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2903;

    // 0x1804baed1: mov r13, qword ptr [rbp - 0x98]
    r13 = v5695;

    // 0x1804baeef: mov r15, qword ptr [rbp - 0x250]
    r15 = v11842;

    // 0x1804baf15: mov r9, qword ptr [rbp - 0x68]
    r9 = v3307;

    // 0x1804baf77: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11173;

    // 0x1804baf92: mov r13, r9
    r13 = v16237;

    // 0x1804baf95: add rbx, r10
    rbx = v16211;

    // 0x1804bafa5: mov r10, rsi
    r10 = v16256;

    // 0x1804bafab: imul r10, qword ptr [rbp - 0x58]
    r10 = v16266;

    // 0x1804bafb0: mov rdi, r14
    rdi = v15948;

    // 0x1804bafbf: mov rax, qword ptr [rbp - 0xb0]
    rax = v2903;

    // 0x1804bafca: mov r14, rdi
    r14 = v16298;

    // 0x1804bafe4: mov rdi, rcx
    rdi = v16317;

    // 0x1804baff9: mov r9, r10
    r9 = v16325;

    // 0x1804bafff: sub r9, rdi
    r9 = v16365;

    // 0x1804bb01a: sub r11, r14
    r11 = v16402;

    // 0x1804bb01d: imul r11, r13
    r11 = v16410;

    // 0x1804bb028: add rdi, r10
    rdi = v16325;

    // 0x1804bb02b: sub rdx, r14
    rdx = v16429;

    // 0x1804bb02e: add rdi, r14
    rdi = v16437;

    // 0x1804bb037: mov r9, qword ptr [rbp - 0x48]
    r9 = v12320;

    // 0x1804bb03b: imul rdx, r9
    rdx = v16461;

    // 0x1804bb042: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v2673;

    // 0x1804bb050: mov rax, rdi
    rax = v16483;

    // 0x1804bb0b1: mov rax, rdx
    rax = v16577;

    // 0x1804bb0bf: mov rax, rdx
    rax = v16577;

    // 0x1804bb0eb: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3223;

    // 0x1804bb0f6: add rdi, qword ptr [rbp - 0x2d8]
    rdi = v2844;

    // 0x1804bb115: lea rax, [rsi + rcx]
    rax = v16686;

    // 0x1804bb11e: sub rsi, rax
    rsi = v16682;

    // 0x1804bb12b: add rdx, rsi
    rdx = v16702;

    // 0x1804bb12e: imul rdx, qword ptr [rbp - 0x70]
    rdx = v16704;

    // 0x1804bb148: sub rsi, r8
    rsi = v16716;

    // 0x1804bb14b: mov r11, r8
    r11 = v16734;

    // 0x1804bb14e: mov r8, qword ptr [rbp - 0x78]
    r8 = v12119;

    // 0x1804bb152: imul r8, rsi
    r8 = v16738;

    // 0x1804bb159: add rsi, rcx
    rsi = v16686;

    // 0x1804bb15c: imul rsi, r9
    rsi = v16762;

    // 0x1804bb160: add rax, rdi
    rax = v16672;

    // 0x1804bb166: add rax, r11
    rax = v16782;

    // 0x1804bb180: mov r12, r10
    r12 = v16491;

    // 0x1804bb18a: pop rbp
    rbp = v2057;

    // 0x180bb5b47: mov rbp, rsp
    rbp = v16847;

    // 0x180bb5b4a: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x180bb5b51: mov r13, r12
    r13 = v16832;

    // 0x180bb5b54: mov r10, qword ptr [r12 + 0x78]
    r10 = v15604;

    // 0x180bb5b59: mov r9, qword ptr [r12 + 0x80]
    r9 = v15617;

    // 0x180bb5b61: mov rax, qword ptr [r12 + 0x170]
    rax = v15706;

    // 0x180bb5b76: imul rcx, r10
    rcx = t226;

    // 0x180bb5b8b: imul r12, rax
    r12 = t227;

    // 0x180bb5bdb: imul rsi, rax
    rsi = t228;

    // 0x180bb5bf0: imul rdi, r10
    rdi = t229;

    // 0x180bb5bf4: add rdi, rbp
    rdi = t230;

    // 0x180bb5bf7: add rdi, -0x3d0
    rdi = t231;

    // 0x180bb5bfe: add rsi, rdi
    rsi = t232;

    // 0x180bb5c01: sub rsi, rdx
    rsi = t233;

    // 0x180bb5c0e: add rdi, rsi
    rdi = t234;

    // 0x180bb5c11: imul rdi, r11
    rdi = v17021;

    // 0x180bb5c15: add r12, rcx
    r12 = t235;

    // 0x180bb5c18: add r12, rdx
    r12 = t236;

    // 0x180bb5c1b: add r12, rdi
    r12 = t237;

    // 0x180bb5c3c: imul rdx, r9
    rdx = t238;

    // 0x180bb5c72: mov r10, rsi
    r10 = v17136;

    // 0x180bb5c7c: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v15643;

    // 0x180bb5c9b: imul rsi, r9
    rsi = t239;

    // 0x180bb5c9f: add rsi, rdi
    rsi = t240;

    // 0x180bb5ca2: sub rsi, rcx
    rsi = t241;

    // 0x180bb5caf: add rdi, rsi
    rdi = t242;

    // 0x180bb5cb2: mov r14, rdi
    r14 = v17198;

    // 0x180bb5cd3: imul esi, eax, 0xe204207f
    rsi = t243;

    // 0x180bb5cde: mov edi, esi
    rdi = t243;

    // 0x180bb5ce0: and edi, ecx
    rdi = t244;

    // 0x180bb5ce2: mov r11d, edi
    r11 = t244;

    // 0x180bb5ce8: mov edi, esi
    rdi = t243;

    // 0x180bb5cea: shr esi, 0x18
    rsi = t245;

    // 0x180bb5cf3: imul ecx, r11d, 0xf80
    rcx = t246;

    // 0x180bb5cfa: imul esi, esi, 0xf67
    rsi = t247;

    // 0x180bb5d00: add esi, ecx
    rsi = t248;

    // 0x180bb5d07: and edi, ecx
    rdi = t249;

    // 0x180bb5d09: shr edi, 0xc
    rdi = t250;

    // 0x180bb5d0c: mov r9d, edi
    r9 = t250;

    // 0x180bb5d15: imul ecx, edi, 0x907
    rcx = t251;

    // 0x180bb5d1b: add esi, ecx
    rsi = t252;

    // 0x180bb5d1d: imul edi, r11d, 0x907
    rdi = t253;

    // 0x180bb5d24: mov r8d, edi
    r8 = t253;

    // 0x180bb5d27: shr edi, 0xc
    rdi = t254;

    // 0x180bb5d2a: add edi, esi
    rdi = t255;

    // 0x180bb5d2c: imul ecx, r9d, 0xf67
    rcx = t256;

    // 0x180bb5d33: mov r9d, ecx
    r9 = t256;

    // 0x180bb5d36: shr ecx, 0xc
    rcx = t257;

    // 0x180bb5d39: add ecx, edi
    rcx = t258;

    // 0x180bb5d4c: shl r9d, 0xc
    r9 = t259;

    // 0x180bb5d50: imul ebx, r11d, 0xf67
    rbx = t260;

    // 0x180bb5d57: add r9d, ebx
    r9 = t261;

    // 0x180bb5d5a: shl r8d, 0xc
    r8 = t262;

    // 0x180bb5d5e: lea r10d, [r9 + r8]
    r10 = t263;

    // 0x180bb5d62: lea edi, [r8 + r9]
    rdi = t264;

    // 0x180bb5d66: add edi, 0x3626d
    rdi = t265;

    // 0x180bb5d6c: mov r8d, r9d
    r8 = t261;

    // 0x180bb5d75: and r8d, r11d
    r8 = t266;

    // 0x180bb5d78: mov r9d, r10d
    r9 = t263;

    // 0x180bb5d7b: and r9d, r11d
    r9 = t267;

    // 0x180bb5d84: and r10d, r11d
    r10 = t268;

    // 0x180bb5d87: and edi, r11d
    rdi = t269;

    // 0x180bb5d8a: mov r11d, r9d
    r11 = t267;

    // 0x180bb5d8d: shr r11d, 0x13
    r11 = t270;

    // 0x180bb5d97: seta r14b
    r14 = t271;

    // 0x180bb5d9e: adc r14d, ecx
    r14 = t272;

    // 0x180bb5da1: shl r14d, 5
    r14 = t273;

    // 0x180bb5da8: adc r11w, 0
    r11 = t274;

    // 0x180bb5dad: lea r8d, [r11 + r14]
    r8 = t275;

    // 0x180bb5db1: add r8d, 0x1519
    r8 = t276;

    // 0x180bb5dbd: mov ebx, r8d
    rbx = t276;

    // 0x180bb5dc0: and ebx, ecx
    rbx = t277;

    // 0x180bb5dc2: shr ebx, 9
    rbx = t278;

    // 0x180bb5dc5: add bl, 5
    rbx = t279;

    // 0x180bb5dc8: mov ecx, r8d
    rcx = t276;

    // 0x180bb5dcb: shr ecx, 0xc
    rcx = t280;

    // 0x180bb5dce: and ecx, 1
    rcx = t281;

    // 0x180bb5dd1: and bl, 7
    rbx = t282;

    // 0x180bb5dd7: adc cl, 0
    rcx = t283;

    // 0x180bb5dda: shl cl, 3
    rcx = t284;

    // 0x180bb5ddd: or cl, bl
    rcx = t285;

    // 0x180bb5ddf: shl r8d, 0x13
    r8 = t286;

    // 0x180bb5de3: or r8d, edi
    r8 = t287;

    // 0x180bb5ded: mov edi, r8d
    rdi = t287;

    // 0x180bb5df0: shr edi, cl
    rdi = t288;

    // 0x180bb5e23: mov r15, qword ptr [rbp - 0x208]
    r15 = v17079;

    // 0x180bb5e2a: mov r10, r15
    r10 = v17755;

    // 0x180bb5e2d: xor r10, r9
    r10 = t289;

    // 0x180bb5e30: imul r10, r9
    r10 = t290;

    // 0x180bb5e34: mov rcx, r10
    rcx = v17766;

    // 0x180bb5e37: shr rcx, 0x3c
    rcx = t291;

    // 0x180bb5e3b: mov rdi, r10
    rdi = v17766;

    // 0x180bb5e3e: shr rdi, 0x20
    rdi = t292;

    // 0x180bb5e42: shr rdi, cl
    rdi = t293;

    // 0x180bb5e52: xor rdi, r10
    rdi = t294;

    // 0x180bb5e55: imul rdi, r9
    rdi = t295;

    // 0x180bb5e63: mov r9, r15
    r9 = v17755;

    // 0x180bb5e66: xor r9, r8
    r9 = t296;

    // 0x180bb5e69: imul r9, r8
    r9 = t297;

    // 0x180bb5e6d: mov rcx, r9
    rcx = v17827;

    // 0x180bb5e70: shr rcx, 0x3c
    rcx = t298;

    // 0x180bb5e74: mov r10, r9
    r10 = v17827;

    // 0x180bb5e77: shr r10, 0x20
    r10 = t299;

    // 0x180bb5e7b: shr r10, cl
    r10 = t300;

    // 0x180bb5e7e: xor r10, r9
    r10 = t301;

    // 0x180bb5e81: imul r10, r8
    r10 = t302;

    // 0x180bb5e85: xor rdi, r10
    rdi = t303;

    // 0x180bb5e88: mov r11, r10
    r11 = v17863;

    // 0x180bb5e95: xor r8, rdi
    r8 = t304;

    // 0x180bb5ea2: mov r9, r15
    r9 = v17755;

    // 0x180bb5ea5: xor r9, rdi
    r9 = t305;

    // 0x180bb5ea8: imul r9, rdi
    r9 = t306;

    // 0x180bb5eac: mov rcx, r9
    rcx = v17896;

    // 0x180bb5eaf: shr rcx, 0x3c
    rcx = t307;

    // 0x180bb5eb3: mov r10, r9
    r10 = v17896;

    // 0x180bb5eb6: shr r10, 0x20
    r10 = t308;

    // 0x180bb5eba: shr r10, cl
    r10 = t309;

    // 0x180bb5ebd: xor r10, r9
    r10 = t310;

    // 0x180bb5ec0: imul r10, rdi
    r10 = t311;

    // 0x180bb5ec4: xor r10, r11
    r10 = t312;

    // 0x180bb5ed8: xor rcx, r10
    rcx = t313;

    // 0x180bb5edd: or rcx, r8
    rcx = t314;

    // 0x180bb5ee7: sete dil
    rdi = t315;

    // 0x180bb5eeb: mov ebx, edi
    rbx = t316;

    // 0x180bb5efd: mov r9, r15
    r9 = v17755;

    // 0x180bb5f00: xor r9, rdi
    r9 = t317;

    // 0x180bb5f03: imul r9, rdi
    r9 = t318;

    // 0x180bb5f07: mov rcx, r9
    rcx = v18011;

    // 0x180bb5f0a: shr rcx, 0x3c
    rcx = t319;

    // 0x180bb5f0e: mov r8, r9
    r8 = v18011;

    // 0x180bb5f11: shr r8, 0x20
    r8 = t320;

    // 0x180bb5f15: shr r8, cl
    r8 = t321;

    // 0x180bb5f1f: mov rcx, qword ptr [r13]
    rcx = v15565;

    // 0x180bb5f2a: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x180bb5f4b: mov rcx, qword ptr [r13 + 0x38]
    rcx = v15591;

    // 0x180bb5f56: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x180bb5f61: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v2055;

    // 0x180bb5f6f: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v15630;

    // 0x180bb5f7d: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x180bb5f99: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x180bb5fe8: xor r8, r9
    r8 = t322;

    // 0x180bb5feb: imul r8, rdi
    r8 = t323;

    // 0x180bb5fef: xor r8, r11
    r8 = t324;

    // 0x180bb5ffc: xor rax, r8
    rax = t325;

    // 0x180bb600b: sete al
    rax = t326;

    // 0x180bb6014: mov ecx, ebx
    rcx = t316;

    // 0x180bb6016: and ecx, eax
    rcx = t327;

    // 0x180bb601f: imul rdx, rcx
    rdx = t328;

    // 0x180bb603b: sub rax, rdx
    rax = t329;

    // 0x180bb603e: mov r8, rdx
    r8 = v18309;

    // 0x180bb605d: mov r15, qword ptr [rbp - 0x2f8]
    r15 = v16875;

    // 0x180bb6064: imul rax, r15
    rax = t330;

    // 0x180bb6072: add rcx, rax
    rcx = t331;

    // 0x180bb6075: lea rsi, [rcx + rbp]
    rsi = t332;

    // 0x180bb6079: add rsi, -0x1c0
    rsi = t333;

    // 0x180bb6080: add rcx, qword ptr [rbp - 0x10]
    rcx = t334;

    // 0x180bb608e: mov r9, qword ptr [rbp - 0x158]
    r9 = v16907;

    // 0x180bb6098: mov r13, qword ptr [rbp - 0x288]
    r13 = v17151;

    // 0x180bb609f: sub rsi, r13
    rsi = t335;

    // 0x180bb60a2: sub rsi, rax
    rsi = t336;

    // 0x180bb60a5: sub rcx, rax
    rcx = t337;

    // 0x180bb60a8: mov rdi, rcx
    rdi = v18437;

    // 0x180bb60cf: imul rax, r15
    rax = t338;

    // 0x180bb60d7: add rsi, r8
    rsi = t339;

    // 0x180bb60da: imul rsi, qword ptr [rbp - 0x168]
    rsi = v18500;

    // 0x180bb60e2: sub rdi, rsi
    rdi = t340;

    // 0x180bb60e5: add rax, rdx
    rax = t341;

    // 0x180bb60e8: add rsi, rax
    rsi = t342;

    // 0x180bb6105: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180bb6135: mov r10, r14
    r10 = v18233;

    // 0x180bb616f: mov r14, rdi
    r14 = v18729;

    // 0x180bb6180: mov r8, rdx
    r8 = v18751;

    // 0x180bb6186: mov r15, r9
    r15 = v18410;

    // 0x180bb6230: mov r10, rdx
    r10 = v19020;

    // 0x180bb6233: xor r10, r8
    r10 = v19027;

    // 0x180bb623a: mov rcx, r10
    rcx = v19038;

    // 0x180bb6241: mov rsi, r10
    rsi = v19038;

    // 0x180bb6262: mov r10, rdx
    r10 = v19020;

    // 0x180bb6265: xor r10, rdi
    r10 = v19092;

    // 0x180bb626c: mov rcx, r10
    rcx = v19103;

    // 0x180bb6273: mov r8, r10
    r8 = v19103;

    // 0x180bb6291: mov r11, rdx
    r11 = v19020;

    // 0x180bb6294: xor r11, r10
    r11 = v19150;

    // 0x180bb629b: mov rcx, r11
    rcx = v19161;

    // 0x180bb62a2: mov rdi, r11
    rdi = v19161;

    // 0x180bb62cd: xor rdx, r8
    rdx = v19217;

    // 0x180bb62d4: mov rcx, rdx
    rcx = v19226;

    // 0x180bb62db: mov r10, rdx
    r10 = v19226;

    // 0x180bb6359: mov r15, r12
    r15 = v18547;

    // 0x180bb6360: mov r10, qword ptr [rbp - 0x70]
    r10 = v18623;

    // 0x180bb6364: mov rdi, r10
    rdi = v19444;

    // 0x180bb6397: mov r8, qword ptr [rbp - 0x48]
    r8 = v18632;

    // 0x180bb639b: mov rcx, r8
    rcx = v19530;

    // 0x180bb63c2: mov rax, r10
    rax = v19444;

    // 0x180bb63d3: mov r13, r12
    r13 = v18547;

    // 0x180bb63ef: mov rsi, r13
    rsi = v19617;

    // 0x180bb63fd: mov r11, rax
    r11 = v19588;

    // 0x180bb6400: mov r12, rax
    r12 = v19588;

    // 0x180bb6425: mov rdx, r8
    rdx = v19530;

    // 0x180bb6491: mov r15, r12
    r15 = v19691;

    // 0x180bb64c8: mov rax, r13
    rax = v19989;

    // 0x180bb64cb: xor rax, r12
    rax = v19996;

    // 0x180bb64d2: mov rcx, rax
    rcx = v20007;

    // 0x180bb64d9: mov r11, rax
    r11 = v20007;

    // 0x180bb64ed: mov rdi, r13
    rdi = v19989;

    // 0x180bb64f0: xor rdi, r8
    rdi = v20036;

    // 0x180bb64f7: mov rcx, rdi
    rcx = v20047;

    // 0x180bb64fe: mov rsi, rdi
    rsi = v20047;

    // 0x180bb6530: mov r8, r13
    r8 = v19989;

    // 0x180bb6533: xor r8, rdi
    r8 = v20114;

    // 0x180bb653a: mov rcx, r8
    rcx = v20125;

    // 0x180bb6541: mov r11, r8
    r11 = v20125;

    // 0x180bb656f: xor r13, rax
    r13 = v20188;

    // 0x180bb6576: mov rcx, r13
    rcx = v20197;

    // 0x180bb657d: mov r8, r13
    r8 = v20197;

    // 0x180bb6584: shr r8, cl
    r8 = v20212;

    // 0x180bb65d9: mov rax, qword ptr [rbp - 0x158]
    rax = v16907;

    // 0x180bb6604: mov r13, r15
    r13 = v19941;

    // 0x180bb664f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19374;

    // 0x180bb6683: mov rsi, rax
    rsi = v20594;

    // 0x180bb6686: xor rsi, rdx
    rsi = v20601;

    // 0x180bb668d: mov rcx, rsi
    rcx = v20612;

    // 0x180bb6694: mov r10, rsi
    r10 = v20612;

    // 0x180bb66af: mov r8, rax
    r8 = v20594;

    // 0x180bb66b2: xor r8, rdx
    r8 = v20652;

    // 0x180bb66b9: mov rcx, r8
    rcx = v20663;

    // 0x180bb66c0: mov rsi, r8
    rsi = v20663;

    // 0x180bb66eb: mov r8, rax
    r8 = v20594;

    // 0x180bb66ee: xor r8, rdx
    r8 = v20719;

    // 0x180bb66f5: mov rcx, r8
    rcx = v20730;

    // 0x180bb66fc: mov rbx, r8
    rbx = v20730;

    // 0x180bb6727: xor rax, rdx
    rax = v20786;

    // 0x180bb672e: mov rcx, rax
    rcx = v20795;

    // 0x180bb6735: mov r8, rax
    r8 = v20795;

    // 0x180bb67c3: mov r12, qword ptr [rbp - 0x70]
    r12 = v18623;

    // 0x180bb67c7: mov rax, r12
    rax = v21078;

    // 0x180bb67d3: mov r15, qword ptr [rbp - 0x48]
    r15 = v18632;

    // 0x180bb67d7: mov rcx, r15
    rcx = v21098;

    // 0x180bb67e5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v19617;

    // 0x180bb67ec: mov rcx, r8
    rcx = v21120;

    // 0x180bb681c: mov rdi, r12
    rdi = v21078;

    // 0x180bb6823: mov rdx, r15
    rdx = v21098;

    // 0x180bb6826: mov r11, r15
    r11 = v21098;

    // 0x180bb6831: mov rdx, r8
    rdx = v21120;

    // 0x180bb6834: mov r15, r8
    r15 = v21120;

    // 0x180bb683e: mov r9, rdx
    r9 = v21218;

    // 0x180bb6851: mov r10, r8
    r10 = v21253;

    // 0x180bb6868: mov rdi, r12
    rdi = v21078;

    // 0x180bb686f: mov r8, r15
    r8 = v21216;

    // 0x180bb689d: mov r13, rdi
    r13 = v21359;

    // 0x180bb68aa: mov rdi, r11
    rdi = v21194;

    // 0x180bb6919: mov rcx, qword ptr [rbp - 0x130]
    rcx = v19923;

    // 0x180bb692b: mov r14, rcx
    r14 = v21575;

    // 0x180bb6947: mov r9, rdi
    r9 = v21623;

    // 0x180bb694a: xor r9, r8
    r9 = v21630;

    // 0x180bb6951: mov rcx, r9
    rcx = v21641;

    // 0x180bb6958: mov rsi, r9
    rsi = v21641;

    // 0x180bb696c: mov r11, rdi
    r11 = v21623;

    // 0x180bb696f: xor r11, r10
    r11 = v21670;

    // 0x180bb6976: mov rcx, r11
    rcx = v21681;

    // 0x180bb697d: mov rbx, r11
    rbx = v21681;

    // 0x180bb69af: mov r10, rdi
    r10 = v21623;

    // 0x180bb69b2: xor r10, r9
    r10 = v21748;

    // 0x180bb69b9: mov rcx, r10
    rcx = v21759;

    // 0x180bb69c0: mov r11, r10
    r11 = v21759;

    // 0x180bb69ee: xor rdi, r8
    rdi = v21822;

    // 0x180bb69f5: mov rcx, rdi
    rcx = v21831;

    // 0x180bb69fc: mov r10, rdi
    r10 = v21831;

    // 0x180bb6a6b: mov rcx, r15
    rcx = v21216;

    // 0x180bb6a72: mov rax, r12
    rax = v21078;

    // 0x180bb6a8b: mov r8, qword ptr [rbp - 0x48]
    r8 = v18632;

    // 0x180bb6a8f: mov rdx, r8
    rdx = v22070;

    // 0x180bb6abc: mov rdi, r8
    rdi = v22070;

    // 0x180bb6abf: mov r9, r8
    r9 = v22070;

    // 0x180bb6acd: mov r13, r15
    r13 = v21216;

    // 0x180bb6ad4: mov rdi, r12
    rdi = v21078;

    // 0x180bb6af4: mov r8, r9
    r8 = v22134;

    // 0x180bb6b25: mov r15, qword ptr [rbp - 0x90]
    r15 = v18220;

    // 0x180bb6b2c: mov rcx, r15
    rcx = v22306;

    // 0x180bb6b9e: mov r14, r11
    r14 = v22464;

    // 0x180bb6ba1: xor r14, rax
    r14 = v22471;

    // 0x180bb6ba8: mov rcx, r14
    rcx = v22482;

    // 0x180bb6baf: mov r10, r14
    r10 = v22482;

    // 0x180bb6bc3: mov r9, r11
    r9 = v22464;

    // 0x180bb6bc6: xor r9, rax
    r9 = v22511;

    // 0x180bb6bcd: mov rcx, r9
    rcx = v22522;

    // 0x180bb6bd4: mov rsi, r9
    rsi = v22522;

    // 0x180bb6be8: mov r8, r11
    r8 = v22464;

    // 0x180bb6beb: xor r8, r12
    r8 = v22551;

    // 0x180bb6bf2: mov rcx, r8
    rcx = v22562;

    // 0x180bb6bf9: mov rdi, r8
    rdi = v22562;

    // 0x180bb6c03: mov rax, qword ptr [rbp - 0x70]
    rax = v18623;

    // 0x180bb6c0c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v19617;

    // 0x180bb6c13: mov rdx, qword ptr [rbp - 0x48]
    rdx = v18632;

    // 0x180bb6c2a: mov r15, rax
    r15 = v22611;

    // 0x180bb6c39: xor r11, rbx
    r11 = v22657;

    // 0x180bb6c40: mov rcx, r11
    rcx = v22666;

    // 0x180bb6c47: mov rax, r11
    rax = v22666;

    // 0x180bb6c4e: shr rax, cl
    rax = v22681;

    // 0x180bb6cfc: mov rsi, qword ptr [rbp - 0x120]
    rsi = v21359;

    // 0x180bb6dba: mov rdi, r8
    rdi = v23170;

    // 0x180bb6dbd: xor rdi, rax
    rdi = v23177;

    // 0x180bb6dc4: mov rcx, rdi
    rcx = v23188;

    // 0x180bb6dcb: mov r10, rdi
    r10 = v23188;

    // 0x180bb6ddf: mov rsi, r8
    rsi = v23170;

    // 0x180bb6de2: xor rsi, rax
    rsi = v23217;

    // 0x180bb6de9: mov rcx, rsi
    rcx = v23228;

    // 0x180bb6df0: mov rbx, rsi
    rbx = v23228;

    // 0x180bb6dfa: movabs r12, 0x1922919c66771a49
    r12 = 0x1922919c66771a49;

    // 0x180bb6e04: mov rdx, r8
    rdx = v23170;

    // 0x180bb6e07: xor rdx, r12
    rdx = v23257;

    // 0x180bb6e0e: mov rcx, rdx
    rcx = v23268;

    // 0x180bb6e15: mov r13, rdx
    r13 = v23268;

    // 0x180bb6e1f: mov r14, qword ptr [rbp - 0x130]
    r14 = v19923;

    // 0x180bb6e70: xor r8, r9
    r8 = v23420;

    // 0x180bb6e77: mov rcx, r8
    rcx = v23429;

    // 0x180bb6e7e: mov r14, r8
    r14 = v23429;

    // 0x180bb6ec1: xor r13, rbx
    r13 = 0xb3ec5b82222386ee;

    // 0x180bb6eeb: mov r14, qword ptr [rbp - 0x48]
    r14 = v18632;

    // 0x180bb6eef: mov rcx, r14
    rcx = v23561;

    // 0x180bb6f15: and r10b, 1
    r10 = 0x53512500;

    // 0x180bb6f19: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v22005;

    // 0x180bb6f2f: mov rax, rdx
    rax = v23651;

    // 0x180bb6f32: and r15b, 1
    r15 = 0x53512500;

    // 0x180bb6f43: mov r9, qword ptr [rbp - 0xd0]
    r9 = v21151;

    // 0x180bb6f55: mov dil, byte ptr [rbp - 0x108]
    rdi = 0x28a047b574e84f00;

    // 0x180bb6f6e: mov bl, byte ptr [rbp - 0xe0]
    rbx = 0xb1b3888f5bec5800;

    // 0x180bb6f7d: lea edx, [r9 + 0x1f]
    rdx = 0x1f;

    // 0x180bb6fa4: mov rsi, qword ptr [rbp - 0x200]
    rsi = v18207;

    // 0x180bb6fae: add r8d, esi
    r8 = 0x0;

    // 0x180bb6fbb: mov r9, rsi
    r9 = v23801;

    // 0x180bb6fc9: and ecx, 1
    rcx = 0x0;

    // 0x180bb6fd3: lea eax, [rcx + rax*2]
    rax = 0x0;

    // 0x180bb6fd6: mov r11d, r8d
    r11 = 0x0;

    // 0x1803f0bae: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x1803f0bb3;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee7f = t350;
    *(uint8_t*)0x7fff001fee7e = t351;
    *(uint8_t*)0x7fff001fee7d = t352;
    *(uint8_t*)0x7fff001fee7c = t353;
    *(uint8_t*)0x7fff001fee7b = t354;
    *(uint8_t*)0x7fff001fee7a = t355;
    *(uint8_t*)0x7fff001fee79 = t356;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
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
    *(uint8_t*)0x7fff001feebf = t364;
    *(uint8_t*)0x7fff001feebe = t365;
    *(uint8_t*)0x7fff001feebd = t366;
    *(uint8_t*)0x7fff001feebc = t367;
    *(uint8_t*)0x7fff001feebb = t368;
    *(uint8_t*)0x7fff001feeba = t369;
    *(uint8_t*)0x7fff001feeb9 = t370;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t371;
    *(uint8_t*)0x7fff001feec6 = t372;
    *(uint8_t*)0x7fff001feec5 = t373;
    *(uint8_t*)0x7fff001feec4 = t374;
    *(uint8_t*)0x7fff001feec3 = t375;
    *(uint8_t*)0x7fff001feec2 = t376;
    *(uint8_t*)0x7fff001feec1 = t377;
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
    *(uint8_t*)0x7fff001feee7 = t378;
    *(uint8_t*)0x7fff001feee6 = t379;
    *(uint8_t*)0x7fff001feee5 = t380;
    *(uint8_t*)0x7fff001feee4 = t381;
    *(uint8_t*)0x7fff001feee3 = t382;
    *(uint8_t*)0x7fff001feee2 = t383;
    *(uint8_t*)0x7fff001feee1 = t384;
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
    *(uint8_t*)0x7fff001feeff = t385;
    *(uint8_t*)0x7fff001feefe = t386;
    *(uint8_t*)0x7fff001feefd = t387;
    *(uint8_t*)0x7fff001feefc = t388;
    *(uint8_t*)0x7fff001feefb = t389;
    *(uint8_t*)0x7fff001feefa = t390;
    *(uint8_t*)0x7fff001feef9 = t391;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t392;
    *(uint8_t*)0x7fff001fef0e = t393;
    *(uint8_t*)0x7fff001fef0d = t394;
    *(uint8_t*)0x7fff001fef0c = t395;
    *(uint8_t*)0x7fff001fef0b = t396;
    *(uint8_t*)0x7fff001fef0a = t397;
    *(uint8_t*)0x7fff001fef09 = t398;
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
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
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
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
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
    *(uint8_t*)0x7fff001fef7f = t413;
    *(uint8_t*)0x7fff001fef7e = t414;
    *(uint8_t*)0x7fff001fef7d = t415;
    *(uint8_t*)0x7fff001fef7c = t416;
    *(uint8_t*)0x7fff001fef7b = t417;
    *(uint8_t*)0x7fff001fef7a = t418;
    *(uint8_t*)0x7fff001fef79 = t419;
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
    *(uint8_t*)0x7fff001fefbf = t420;
    *(uint8_t*)0x7fff001fefbe = t421;
    *(uint8_t*)0x7fff001fefbd = t422;
    *(uint8_t*)0x7fff001fefbc = t423;
    *(uint8_t*)0x7fff001fefbb = t424;
    *(uint8_t*)0x7fff001fefba = t425;
    *(uint8_t*)0x7fff001fefb9 = t426;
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

    // 0x1803f0bbd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815a6fb2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815a6fc0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815a6fd5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1804b868d: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804b869c: mov qword ptr [rbp - 0x208], rax
    *(uint64_t*)0x7fff001fec28 = v2805;

    // 0x1804b86a8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t427;
    *(uint8_t*)0x7fff001fed16 = t428;
    *(uint8_t*)0x7fff001fed15 = t429;
    *(uint8_t*)0x7fff001fed14 = t430;
    *(uint8_t*)0x7fff001fed13 = t431;
    *(uint8_t*)0x7fff001fed12 = t432;
    *(uint8_t*)0x7fff001fed11 = t433;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x1804b86b4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t434;
    *(uint8_t*)0x7fff001fed26 = t435;
    *(uint8_t*)0x7fff001fed25 = t436;
    *(uint8_t*)0x7fff001fed24 = t437;
    *(uint8_t*)0x7fff001fed23 = t438;
    *(uint8_t*)0x7fff001fed22 = t439;
    *(uint8_t*)0x7fff001fed21 = t440;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x1804b86c0: mov qword ptr [rbp - 0x2d8], rax
    *(uint64_t*)0x7fff001feb58 = v2844;

    // 0x1804b86ee: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x563f8eb8a3f8d6f3;

    // 0x1804b8701: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x563f8eb8a3f8d6f4;

    // 0x1804b872b: mov qword ptr [rbp - 0x1f8], r12
    *(uint64_t*)0x7fff001fec38 = v2673;

    // 0x1804b8737: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t441;
    *(uint8_t*)0x7fff001fed1e = t442;
    *(uint8_t*)0x7fff001fed1d = t443;
    *(uint8_t*)0x7fff001fed1c = t444;
    *(uint8_t*)0x7fff001fed1b = t445;
    *(uint8_t*)0x7fff001fed1a = t446;
    *(uint8_t*)0x7fff001fed19 = t447;
    *(uint64_t*)0x7fff001fed18 = v2948;

    // 0x1804b874d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t448;
    *(uint8_t*)0x7fff001fed46 = t449;
    *(uint8_t*)0x7fff001fed45 = t450;
    *(uint8_t*)0x7fff001fed44 = t451;
    *(uint8_t*)0x7fff001fed43 = t452;
    *(uint8_t*)0x7fff001fed42 = t453;
    *(uint8_t*)0x7fff001fed41 = t454;
    *(uint64_t*)0x7fff001fed40 = v2973;

    // 0x1804b875c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t455;
    *(uint8_t*)0x7fff001fecfe = t456;
    *(uint8_t*)0x7fff001fecfd = t457;
    *(uint8_t*)0x7fff001fecfc = t458;
    *(uint8_t*)0x7fff001fecfb = t459;
    *(uint8_t*)0x7fff001fecfa = t460;
    *(uint8_t*)0x7fff001fecf9 = t461;
    *(uint64_t*)0x7fff001fecf8 = v2986;

    // 0x1804b876b: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2999;

    // 0x1804b877a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t462;
    *(uint8_t*)0x7fff001fee16 = t463;
    *(uint8_t*)0x7fff001fee15 = t464;
    *(uint8_t*)0x7fff001fee14 = t465;
    *(uint8_t*)0x7fff001fee13 = t466;
    *(uint8_t*)0x7fff001fee12 = t467;
    *(uint8_t*)0x7fff001fee11 = t468;
    *(uint64_t*)0x7fff001fee10 = v3012;

    // 0x1804b878e: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3027;

    // 0x1804b879d: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = t469;
    *(uint8_t*)0x7fff001fec36 = t470;
    *(uint8_t*)0x7fff001fec35 = t471;
    *(uint8_t*)0x7fff001fec34 = t472;
    *(uint8_t*)0x7fff001fec33 = t473;
    *(uint8_t*)0x7fff001fec32 = t474;
    *(uint8_t*)0x7fff001fec31 = t475;
    *(uint64_t*)0x7fff001fec30 = v3040;

    // 0x1804b87d0: mov qword ptr [rbp - 0x2c8], r9
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3057;

    // 0x1804b87e1: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1804b87fb: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b8835: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v3223;

    // 0x1804b885a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2903;

    // 0x1804b886d: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x4dd6617f21ffb8a;

    // 0x1804b8873: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3307;

    // 0x1804b88c2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x68;

    // 0x1804b8946: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3572;

    // 0x1804b8962: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v3377;

    // 0x1804b898b: mov qword ptr [rbp - 0x1b0], r15
    *(uint64_t*)0x7fff001fec80 = v3523;

    // 0x1804b89a4: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v3687;

    // 0x1804b89e3: mov dword ptr [rbp - 0x1d8], r15d
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1804b89ef: mov dword ptr [rbp - 0x1dc], ebx
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1804b8a09: mov qword ptr [rbp - 0x1c0], rsi
    *(uint64_t*)0x7fff001fec70 = v3798;

    // 0x1804b8a24: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3829;

    // 0x1804b8a2e: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v3818;

    // 0x1804b8a40: mov qword ptr [rbp - 0x2b8], rax
    *(uint64_t*)0x7fff001feb78 = v3751;

    // 0x1804b8a5f: cmp rsi, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b8ad1: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4030;

    // 0x1804b8adf: sub ecx, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x1804b8af1: mov dword ptr [rdi + rax], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1804b8be4: mov qword ptr [rbp - 0x2c0], r11
    *(uint64_t*)0x7fff001feb70 = v4138;

    // 0x1804b8c1a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b8ce6: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v4645;

    // 0x1804b8cf3: mov qword ptr [rbp - 0x198], r11
    *(uint64_t*)0x7fff001fec98 = v4498;

    // 0x1804b8d31: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x18;
    *(uint8_t*)0x7fff001feca6 = 0xe5;
    *(uint8_t*)0x7fff001feca5 = 0xb2;
    *(uint8_t*)0x7fff001feca4 = 0xa0;
    *(uint64_t*)0x7fff001feca0 = v4581;

    // 0x1804b8d4d: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1804b8d8f: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v4840;

    // 0x1804b8dc8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4925;

    // 0x1804b8e38: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x1804b8e7d: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5119;

    // 0x1804b8e9b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5164;

    // 0x1804b8ee0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5239;

    // 0x1804b8efe: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5284;

    // 0x1804b8f43: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5359;

    // 0x1804b8f67: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5406;

    // 0x1804b8fb2: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5483;

    // 0x1804b8fd0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5528;

    // 0x1804b902b: mov qword ptr [rbp - 0x1e8], r8
    *(uint64_t*)0x7fff001fec48 = v5627;

    // 0x1804b904f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5674;

    // 0x1804b9098: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x14;
    *(uint8_t*)0x7fff001feb96 = 0x7d;
    *(uint8_t*)0x7fff001feb95 = 0x50;
    *(uint8_t*)0x7fff001feb94 = 0x39;
    *(uint8_t*)0x7fff001feb93 = 0xd5;
    *(uint8_t*)0x7fff001feb92 = 0x90;
    *(uint8_t*)0x7fff001feb91 = 0x6;
    *(uint64_t*)0x7fff001feb90 = v5745;

    // 0x1804b90c9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5607;

    // 0x1804b90e7: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5560;

    // 0x1804b9102: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5404;

    // 0x1804b916c: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6002;

    // 0x1804b9187: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6030;

    // 0x1804b9193: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6017;

    // 0x1804b91ba: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6103;

    // 0x1804b91ca: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6137;

    // 0x1804b91e0: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6171;

    // 0x1804b91f3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6205;

    // 0x1804b9209: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v6239;

    // 0x1804b9213: mov qword ptr [rbp - 0x298], r12
    *(uint64_t*)0x7fff001feb98 = v6254;

    // 0x1804b921a: mov qword ptr [rbp - 0x1f0], r13
    *(uint64_t*)0x7fff001fec40 = v6080;

    // 0x1804b9225: mov qword ptr [rbp - 0x290], r9
    *(uint64_t*)0x7fff001feba0 = v6284;

    // 0x1804b922c: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xeb;
    *(uint8_t*)0x7fff001fed9e = 0x5f;
    *(uint8_t*)0x7fff001fed9d = 0x2f;
    *(uint8_t*)0x7fff001fed9b = 0x84;
    *(uint8_t*)0x7fff001fed9a = 0x1d;
    *(uint8_t*)0x7fff001fed99 = 0x4d;
    *(uint64_t*)0x7fff001fed98 = v5695;

    // 0x1804b923b: mov qword ptr [rbp - 0x288], rax
    *(uint64_t*)0x7fff001feba8 = v6312;

    // 0x1804b9256: mov qword ptr [rbp - 0x280], rdx
    *(uint64_t*)0x7fff001febb0 = v6355;

    // 0x1804b9260: mov qword ptr [rbp - 0x2b0], r8
    *(uint64_t*)0x7fff001feb80 = v6370;

    // 0x1804b926b: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0xf9;
    *(uint8_t*)0x7fff001feb8e = 0xf0;
    *(uint8_t*)0x7fff001feb8d = 0xd8;
    *(uint8_t*)0x7fff001feb8c = 0xc4;
    *(uint64_t*)0x7fff001feb88 = v6389;

    // 0x1804b92bd: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v6467;

    // 0x1804b92e9: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b92f2: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9314: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x831;

    // 0x1804b9336: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b938f: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9399: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b93b4: cmp r10w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b93c1: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b93e1: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b93ee: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9406: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x520;

    // 0x1804b947c: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9484: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b94a1: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b94a7: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b94d7: mov dword ptr [rbp - 0xb8], edi
    *(uint32_t*)0x7fff001fed78 = 0xa1520831;

    // 0x1804b956c: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v7450;

    // 0x1804b957e: mov eax, eax
    *(bytes<0>*)<sym> = t477;

    // 0x1804b9580: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v7479;

    // 0x1804b9590: lea esi, [r15 + r10]
    *(bytes<0>*)<sym> = t485;

    // 0x1804b9597: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v7262;

    // 0x1804b95ad: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0xf6;
    *(uint8_t*)0x7fff001fec8e = 0x13;
    *(uint8_t*)0x7fff001fec8d = 0x57;
    *(uint8_t*)0x7fff001fec8c = 0x3f;
    *(uint64_t*)0x7fff001fec88 = v7537;

    // 0x1804b95b8: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v7556;

    // 0x1804b95bf: mov ecx, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x1804b95c5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t486;
    *(uint8_t*)0x7fff001fedc6 = t487;
    *(uint8_t*)0x7fff001fedc5 = t488;
    *(uint8_t*)0x7fff001fedc4 = t489;
    *(uint8_t*)0x7fff001fedc3 = t490;
    *(uint8_t*)0x7fff001fedc2 = t491;
    *(uint8_t*)0x7fff001fedc1 = t492;
    *(uint64_t*)0x7fff001fedc0 = v7492;

    // 0x1804b95ce: and ecx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x1804b95d0: and edx, edi
    *(bytes<0>*)<sym> = t494;

    // 0x1804b95d4: and edi, 0x757
    *(bytes<0>*)<sym> = t495;

    // 0x1804b95da: lea edi, [r14 + rdi*2]
    *(bytes<0>*)<sym> = t496;

    // 0x1804b95de: neg edi
    *(bytes<0>*)<sym> = t497;

    // 0x1804b95e0: lea r13d, [rsi + rdi]
    *(bytes<0>*)<sym> = t498;

    // 0x1804b95e4: add r13d, 0xf57
    *(bytes<0>*)<sym> = t499;

    // 0x1804b95eb: lea ebx, [rsi + 0xf57]
    *(bytes<0>*)<sym> = t500;

    // 0x1804b95f6: and esi, edi
    *(bytes<0>*)<sym> = t494;

    // 0x1804b95f8: and ebx, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1804b95fa: and r13d, edi
    *(bytes<0>*)<sym> = t502;

    // 0x1804b9607: shr r12d, 0xc
    *(bytes<0>*)<sym> = t503;

    // 0x1804b960f: and r12d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x1804b961c: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9625: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9632: and r15d, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x1804b963e: and ecx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x1804b9641: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = t505;
    *(uint8_t*)0x7fff001fed5a = t506;
    *(uint8_t*)0x7fff001fed59 = t507;
    *(uint32_t*)0x7fff001fed58 = v7774;

    // 0x1804b9647: cmp bx, si
    *(bytes<0>*)<sym> = t508;

    // 0x1804b9651: shr esi, 0xb
    *(bytes<0>*)<sym> = t509;

    // 0x1804b9654: lea r14d, [rsi + r10*2]
    *(bytes<0>*)<sym> = t510;

    // 0x1804b9658: and r14d, 0x96f
    *(bytes<0>*)<sym> = t511;

    // 0x1804b9661: cmp r13w, bx
    *(bytes<0>*)<sym> = t512;

    // 0x1804b9669: add edx, 0x4b7
    *(bytes<0>*)<sym> = t513;

    // 0x1804b9672: sub edx, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x1804b9675: sub edx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x1804b9679: shl edx, 0xc
    *(bytes<0>*)<sym> = t516;

    // 0x1804b967c: or edx, r13d
    *(bytes<0>*)<sym> = t517;

    // 0x1804b968e: shr ecx, 0x18
    *(bytes<0>*)<sym> = t518;

    // 0x1804b96a5: and r10d, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1804b96a8: and ebx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1804b96aa: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b96b4: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b96cf: cmp r11w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b96dc: test r9d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b96f3: lea eax, [rcx + r8]
    *(bytes<0>*)<sym> = t521;

    // 0x1804b96fb: cmp bx, r10w
    *(bytes<0>*)<sym> = t522;

    // 0x1804b9702: add r14d, esi
    *(bytes<0>*)<sym> = t523;

    // 0x1804b9705: neg r14d
    *(bytes<0>*)<sym> = t524;

    // 0x1804b9708: test r14d, 0xfff
    *(bytes<0>*)<sym> = t525;

    // 0x1804b971c: mov eax, esi
    *(bytes<0>*)<sym> = t526;

    // 0x1804b9721: cmp r10w, r11w
    *(bytes<0>*)<sym> = t527;

    // 0x1804b972f: movzx eax, r8b
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x1804b9733: shl eax, 0x18
    *(bytes<0>*)<sym> = t530;

    // 0x1804b973b: and edx, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1804b973d: or edx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1804b976d: lea ecx, [rax + rdi]
    *(bytes<0>*)<sym> = t533;

    // 0x1804b9773: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = t534;
    *(uint8_t*)0x7fff001febbe = t535;
    *(uint8_t*)0x7fff001febbd = t536;
    *(uint8_t*)0x7fff001febbc = t537;
    *(uint8_t*)0x7fff001febbb = t538;
    *(uint8_t*)0x7fff001febba = t539;
    *(uint8_t*)0x7fff001febb9 = t540;
    *(uint64_t*)0x7fff001febb8 = v8232;

    // 0x1804b978f: mov r8d, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x1804b9792: shr r8d, 0x11
    *(bytes<0>*)<sym> = t542;

    // 0x1804b979f: mov edi, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x1804b97a8: and edi, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x1804b97ab: and eax, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x1804b97b0: and esi, 0x7f57
    *(bytes<0>*)<sym> = t545;

    // 0x1804b97b6: lea esi, [r11 + rsi*2]
    *(bytes<0>*)<sym> = t546;

    // 0x1804b97ba: neg esi
    *(bytes<0>*)<sym> = t547;

    // 0x1804b97bc: add esi, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x1804b97be: add esi, 0x17f57
    *(bytes<0>*)<sym> = t549;

    // 0x1804b97c4: lea ebx, [rcx + 0x17f57]
    *(bytes<0>*)<sym> = t550;

    // 0x1804b97ca: and ecx, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x1804b97cd: and ebx, r9d
    *(bytes<0>*)<sym> = t551;

    // 0x1804b97d0: cmp eax, edi
    *(bytes<0>*)<sym> = t552;

    // 0x1804b97d9: shr edi, 0x10
    *(bytes<0>*)<sym> = t553;

    // 0x1804b97dc: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b97e3: lea eax, [rdi + r8*2]
    *(bytes<0>*)<sym> = t554;

    // 0x1804b97e7: and eax, 0x4d4b
    *(bytes<0>*)<sym> = t555;

    // 0x1804b97ec: and esi, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x1804b97ef: cmp ebx, esi
    *(bytes<0>*)<sym> = t557;

    // 0x1804b97f5: cmp ebx, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1804b9819: sub r8d, eax
    *(bytes<0>*)<sym> = t559;

    // 0x1804b981c: shl r8d, 0x11
    *(bytes<0>*)<sym> = t560;

    // 0x1804b9820: or r8d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1804b9823: sub r8d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1804b9826: add r8d, 0x4d4a0000
    *(bytes<0>*)<sym> = t563;

    // 0x1804b9835: add r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1804b9838: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t565;
    *(uint8_t*)0x7fff001fed5e = t566;
    *(uint8_t*)0x7fff001fed5d = t567;
    *(uint8_t*)0x7fff001fed5c = t568;
    *(uint8_t*)0x7fff001fed5b = t569;
    *(uint8_t*)0x7fff001fed5a = t570;
    *(uint8_t*)0x7fff001fed59 = t571;
    *(uint64_t*)0x7fff001fed58 = v8557;

    // 0x1804b98bd: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8678;

    // 0x1804b98c1: mov dword ptr [rbp - 0x48], r14d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1804b98cb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v8715;

    // 0x1804b98dc: mov qword ptr [rbp - 0x270], rsi
    *(uint64_t*)0x7fff001febc0 = v8736;

    // 0x1804b98e7: mov qword ptr [rbp - 0x268], rcx
    *(uint64_t*)0x7fff001febc8 = v8755;

    // 0x1804b98f3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8491;

    // 0x1804b9940: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v8687;

    // 0x1804b995b: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9963: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9984: mov dword ptr [rbp - 0x168], r10d
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1804b9993: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b999d: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v9028;

    // 0x1804b99b0: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b99fb: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a06: test r12d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a17: cmp word ptr [rbp - 0x168], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a29: test r14d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a4a: test dword ptr [rbp - 0x178], 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a66: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a7b: test r8d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9a88: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9b14: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9b1c: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9b3c: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9b42: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xb47a;

    // 0x1804b9b77: mov dword ptr [rbp - 0x178], r9d
    *(uint32_t*)0x7fff001fecb8 = 0x327eb47a;

    // 0x1804b9c13: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9822;

    // 0x1804b9c2e: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v9866;

    // 0x1804b9c39: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v9885;

    // 0x1804b9c80: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v9636;

    // 0x1804b9ca1: cmp cx, dx
    *(bytes<0>*)<sym> = 0xf5ee;

    // 0x1804b9caa: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9cc5: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0xcb4;

    // 0x1804b9cc8: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0xffa6;

    // 0x1804b9ce5: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0xfbfc;

    // 0x1804b9d29: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0xf34c;

    // 0x1804b9d34: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0xcb4;

    // 0x1804b9d4c: cmp r11w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9d57: test ebx, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9d79: test r10d, 0xfff
    *(bytes<0>*)<sym> = 0x797;

    // 0x1804b9d86: cmp di, r9w
    *(bytes<0>*)<sym> = 0x797;

    // 0x1804b9d95: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0xf438;

    // 0x1804b9df1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804b9df7: cmp esi, eax
    *(bytes<0>*)<sym> = 0x17fa6;

    // 0x1804b9e15: mov dword ptr [rbp - 0xb4], ebx
    *(uint32_t*)0x7fff001fed7c = 0x6a437fa6;

    // 0x1804b9e7a: add qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0xa;
    *(uint8_t*)0x7fff001fec46 = 0x11;
    *(uint8_t*)0x7fff001fec45 = 0x68;
    *(uint8_t*)0x7fff001fec44 = 0xc5;
    *(uint64_t*)0x7fff001fec40 = 0xa1168c5c69c2ec0;

    // 0x1804b9edb: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0xae;
    *(uint8_t*)0x7fff001febde = 0x71;
    *(uint8_t*)0x7fff001febdd = 0xa7;
    *(uint8_t*)0x7fff001febdc = 0xa7;
    *(uint8_t*)0x7fff001febdb = 0x1a;
    *(uint8_t*)0x7fff001febda = 0x91;
    *(uint8_t*)0x7fff001febd9 = 0x97;
    *(uint64_t*)0x7fff001febd8 = v10863;

    // 0x1804b9f77: mov qword ptr [rbp - 0x248], r9
    *(uint64_t*)0x7fff001febe8 = v11041;

    // 0x1804b9f9b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11070;

    // 0x1804b9fb0: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = 0x8f;
    *(uint8_t*)0x7fff001febd6 = 0x58;
    *(uint8_t*)0x7fff001febd5 = 0x48;
    *(uint8_t*)0x7fff001febd4 = 0x80;
    *(uint8_t*)0x7fff001febd3 = 0x8f;
    *(uint8_t*)0x7fff001febd2 = 0x1e;
    *(uint8_t*)0x7fff001febd1 = 0x3d;
    *(uint64_t*)0x7fff001febd0 = v11091;

    // 0x1804b9fdb: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc5679cb5309a018;

    // 0x1804b9fe1: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11160;

    // 0x1804b9feb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11173;

    // 0x1804ba02d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x43c2408d171b30f5;

    // 0x1804ba033: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11261;

    // 0x1804ba082: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfcf8f6a59c8dcfae;

    // 0x1804ba088: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v11371;

    // 0x1804ba0d1: mov qword ptr [rbp - 0x1b8], rdx
    *(uint64_t*)0x7fff001fec78 = v11446;

    // 0x1804ba13a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11570;

    // 0x1804ba142: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v11588;

    // 0x1804ba14c: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v11605;

    // 0x1804ba165: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11638;

    // 0x1804ba176: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11662;

    // 0x1804ba1a9: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v11728;

    // 0x1804ba1b5: mov dword ptr [rbp - 0x1d4], ecx
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1804ba1f9: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v11824;

    // 0x1804ba206: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v11842;

    // 0x1804ba25c: mov dword ptr [rbp - 0x1cc], ecx
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1804ba28e: mov qword ptr [rbp - 0x1b0], rdx
    *(uint64_t*)0x7fff001fec80 = v12009;

    // 0x1804ba2ad: mov dword ptr [rbp - 0x1d0], ecx
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1804ba2b7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12058;

    // 0x1804ba2e0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12119;

    // 0x1804ba333: mov qword ptr [rbp - 0x198], r12
    *(uint64_t*)0x7fff001fec98 = v12200;

    // 0x1804ba389: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb5 = 0xf4;
    *(uint8_t*)0x7fff001fedb2 = 0x59;
    *(uint8_t*)0x7fff001fedb1 = 0x36;
    *(uint64_t*)0x7fff001fedb0 = v12331;

    // 0x1804ba3c2: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v12320;

    // 0x1804ba3d0: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v12403;

    // 0x1804ba427: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v12504;

    // 0x1804ba49a: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v12614;

    // 0x1804ba4ac: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v12634;

    // 0x1804ba4b6: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12652;

    // 0x1804ba4c7: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t572;
    *(uint8_t*)0x7fff001fec6e = t573;
    *(uint8_t*)0x7fff001fec6d = t574;
    *(uint8_t*)0x7fff001fec6c = t575;
    *(uint8_t*)0x7fff001fec6b = t576;
    *(uint8_t*)0x7fff001fec6a = t577;
    *(uint8_t*)0x7fff001fec69 = t578;
    *(uint64_t*)0x7fff001fec68 = v12681;

    // 0x1804ba4d5: mov eax, r11d
    *(bytes<0>*)<sym> = t579;

    // 0x1804ba4d8: and eax, 0x482a06
    *(bytes<0>*)<sym> = t580;

    // 0x1804ba4e1: lea eax, [rcx + rax*2]
    *(bytes<0>*)<sym> = t581;

    // 0x1804ba4e7: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t582;
    *(uint8_t*)0x7fff001fecae = t583;
    *(uint8_t*)0x7fff001fecad = t584;
    *(uint8_t*)0x7fff001fecac = t585;
    *(uint8_t*)0x7fff001fecab = t586;
    *(uint8_t*)0x7fff001fecaa = t587;
    *(uint8_t*)0x7fff001feca9 = t588;
    *(uint64_t*)0x7fff001feca8 = v12718;

    // 0x1804ba503: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v12741;

    // 0x1804ba51a: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t596;

    // 0x1804ba523: and ebx, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x1804ba525: neg eax
    *(bytes<0>*)<sym> = t598;

    // 0x1804ba527: add eax, r11d
    *(bytes<0>*)<sym> = t599;

    // 0x1804ba52a: add eax, 0x1482a06
    *(bytes<0>*)<sym> = t600;

    // 0x1804ba52f: and eax, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1804ba545: and ecx, 0xf7df15
    *(bytes<0>*)<sym> = t602;

    // 0x1804ba54d: cmp ebx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x1804ba555: cmp eax, ebx
    *(bytes<0>*)<sym> = t604;

    // 0x1804ba55a: add esi, edi
    *(bytes<0>*)<sym> = t605;

    // 0x1804ba562: lea r8d, [rsi + r15]
    *(bytes<0>*)<sym> = t606;

    // 0x1804ba569: and ebx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1804ba56c: sub r8d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1804ba56f: sub r8d, edx
    *(bytes<0>*)<sym> = t609;

    // 0x1804ba572: and r14d, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x1804ba587: and r11d, 0x278
    *(bytes<0>*)<sym> = t611;

    // 0x1804ba591: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t612;

    // 0x1804ba59b: and r10d, edi
    *(bytes<0>*)<sym> = t613;

    // 0x1804ba5a0: cmp ebx, r15d
    *(bytes<0>*)<sym> = t614;

    // 0x1804ba5a7: or esi, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x1804ba5ac: cmp r14d, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1804ba5b3: add ecx, edx
    *(bytes<0>*)<sym> = t617;

    // 0x1804ba5b5: neg ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1804ba5b9: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t619;

    // 0x1804ba5c2: and ebx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1804ba5c4: or ebx, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1804ba5c6: or ebx, r11d
    *(bytes<0>*)<sym> = t622;

    // 0x1804ba5c9: add esi, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x1804ba5cc: sub esi, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x1804ba5db: add esi, 0x213c
    *(bytes<0>*)<sym> = t625;

    // 0x1804ba60a: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v13174;

    // 0x1804ba614: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t626;
    *(uint8_t*)0x7fff001fedf6 = t627;
    *(uint8_t*)0x7fff001fedf5 = t628;
    *(uint8_t*)0x7fff001fedf4 = t629;
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint64_t*)0x7fff001fedf0 = v13193;

    // 0x1804ba63b: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v13238;

    // 0x1804ba648: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v13259;

    // 0x1804ba667: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v13301;

    // 0x1804ba671: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v13320;

    // 0x1804ba687: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v13358;

    // 0x1804ba6a9: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v13415;

    // 0x1804ba6bd: mov edi, r10d
    *(bytes<0>*)<sym> = t633;

    // 0x1804ba6c3: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v13377;

    // 0x1804ba71c: and eax, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1804ba71e: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v13236;

    // 0x1804ba734: mov eax, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x1804ba737: and eax, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x1804ba780: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v13714;

    // 0x1804ba78a: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13732;

    // 0x1804ba797: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v13757;

    // 0x1804ba7aa: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t637;
    *(uint8_t*)0x7fff001fed96 = t638;
    *(uint8_t*)0x7fff001fed95 = t639;
    *(uint8_t*)0x7fff001fed94 = t640;
    *(uint8_t*)0x7fff001fed93 = t641;
    *(uint8_t*)0x7fff001fed92 = t642;
    *(uint8_t*)0x7fff001fed91 = t643;
    *(uint64_t*)0x7fff001fed90 = v13796;

    // 0x1804ba7b4: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t644;
    *(uint8_t*)0x7fff001fece6 = t645;
    *(uint8_t*)0x7fff001fece5 = t646;
    *(uint8_t*)0x7fff001fece4 = t647;
    *(uint8_t*)0x7fff001fece3 = t648;
    *(uint8_t*)0x7fff001fece2 = t649;
    *(uint8_t*)0x7fff001fece1 = t650;
    *(uint64_t*)0x7fff001fece0 = v13814;

    // 0x1804ba7f6: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13873;

    // 0x1804ba808: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t651;
    *(uint8_t*)0x7fff001fee06 = t652;
    *(uint8_t*)0x7fff001fee05 = t653;
    *(uint8_t*)0x7fff001fee04 = t654;
    *(uint8_t*)0x7fff001fee03 = t655;
    *(uint8_t*)0x7fff001fee02 = t656;
    *(uint8_t*)0x7fff001fee01 = t657;
    *(uint64_t*)0x7fff001fee00 = v13905;

    // 0x1804ba80f: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t658;
    *(uint8_t*)0x7fff001fedf6 = t659;
    *(uint8_t*)0x7fff001fedf5 = t660;
    *(uint8_t*)0x7fff001fedf4 = t661;
    *(uint8_t*)0x7fff001fedf3 = t662;
    *(uint8_t*)0x7fff001fedf2 = t663;
    *(uint8_t*)0x7fff001fedf1 = t664;
    *(uint64_t*)0x7fff001fedf0 = v13924;

    // 0x1804ba815: cmp qword ptr [rbp - 0x38], rsi
    *(bytes<0>*)<sym> = v7262;

    // 0x1804ba822: cmp r10, rcx
    *(bytes<0>*)<sym> = v13682;

    // 0x1804ba82b: cmp r10, rsi
    *(bytes<0>*)<sym> = v13682;

    // 0x1804ba833: cmp qword ptr [rbp - 0x110], r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804ba840: cmp qword ptr [rbp - 0x20], rdx
    *(bytes<0>*)<sym> = v4925;

    // 0x1804ba84a: cmp qword ptr [rbp - 0xc8], rdx
    *(bytes<0>*)<sym> = v13757;

    // 0x1804ba858: cmp r9, r12
    *(bytes<0>*)<sym> = t665;

    // 0x1804ba861: cmp qword ptr [rbp - 0xa0], r12
    *(bytes<0>*)<sym> = t666;

    // 0x1804ba872: cmp r12, qword ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = v14081;

    // 0x1804ba883: cmp r10, qword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = v14099;

    // 0x1804ba88c: cmp rdi, r9
    *(bytes<0>*)<sym> = t667;

    // 0x1804ba88f: adc ecx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x1804ba898: cmp rbx, r11
    *(bytes<0>*)<sym> = t669;

    // 0x1804ba89b: adc ecx, edx
    *(bytes<0>*)<sym> = t670;

    // 0x1804ba89d: cmp r12, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v14081;

    // 0x1804ba8b9: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001ff097 = 0x14;
    *(uint8_t*)0x7fff001ff096 = 0x7d;
    *(uint8_t*)0x7fff001ff095 = 0x50;
    *(uint8_t*)0x7fff001ff094 = 0x39;
    *(uint8_t*)0x7fff001ff093 = 0xd5;
    *(uint8_t*)0x7fff001ff092 = 0x90;
    *(uint8_t*)0x7fff001ff091 = 0x6;
    *(uint64_t*)0x7fff001ff090 = v14169;

    // 0x1804ba8bd: cmp r10, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v14099;

    // 0x1804ba8c4: cmp rdi, qword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = v13782;

    // 0x1804ba8e0: adc eax, r15d
    *(bytes<0>*)<sym> = t671;

    // 0x1804ba8f1: mov dword ptr [rdi + rsi], edx
    *(uint8_t*)0x7fff001ff09b = 0x1c;
    *(uint8_t*)0x7fff001ff09a = 0x76;
    *(uint8_t*)0x7fff001ff099 = 0xbd;
    *(uint8_t*)0x7fff001ff098 = 0xf6;
    *(uint32_t*)0x7fff001ff098 = 0x1c76bdf6;

    // 0x1804ba8f4: cmp rbx, qword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t672;

    // 0x1804ba8fb: adc eax, r14d
    *(bytes<0>*)<sym> = t673;

    // 0x1804ba8fe: sub eax, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1804ba976: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t675;
    *(uint8_t*)0x7fff001fee06 = t676;
    *(uint8_t*)0x7fff001fee05 = t677;
    *(uint8_t*)0x7fff001fee04 = t678;
    *(uint8_t*)0x7fff001fee03 = t679;
    *(uint8_t*)0x7fff001fee02 = t680;
    *(uint8_t*)0x7fff001fee01 = t681;
    *(uint64_t*)0x7fff001fee00 = v14391;

    // 0x1804ba9f9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t682;
    *(uint8_t*)0x7fff001fecfe = t683;
    *(uint8_t*)0x7fff001fecfd = t684;
    *(uint8_t*)0x7fff001fecfc = t685;
    *(uint8_t*)0x7fff001fecfb = t686;
    *(uint8_t*)0x7fff001fecfa = t687;
    *(uint8_t*)0x7fff001fecf9 = t688;
    *(uint64_t*)0x7fff001fecf8 = v14523;

    // 0x1804baa48: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v14594;

    // 0x1804baad1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14736;

    // 0x1804baadb: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14755;

    // 0x1804bab35: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14856;

    // 0x1804bab4b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14902;

    // 0x1804bab76: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14970;

    // 0x1804bab8a: mov esi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1804bab8c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t690;
    *(uint8_t*)0x7fff001fedfe = t691;
    *(uint8_t*)0x7fff001fedfd = t692;
    *(uint8_t*)0x7fff001fedfc = t693;
    *(uint8_t*)0x7fff001fedfb = t694;
    *(uint8_t*)0x7fff001fedfa = t695;
    *(uint8_t*)0x7fff001fedf9 = t696;
    *(uint64_t*)0x7fff001fedf8 = v15011;

    // 0x1804babb1: and eax, r11d
    *(bytes<0>*)<sym> = t697;

    // 0x1804babe3: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15119;

    // 0x1804babee: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15139;

    // 0x1804babf5: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v15157;

    // 0x1804bac0f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t698;
    *(uint8_t*)0x7fff001fedf6 = t699;
    *(uint8_t*)0x7fff001fedf5 = t700;
    *(uint8_t*)0x7fff001fedf4 = t701;
    *(uint8_t*)0x7fff001fedf3 = t702;
    *(uint8_t*)0x7fff001fedf2 = t703;
    *(uint8_t*)0x7fff001fedf1 = t704;
    *(uint64_t*)0x7fff001fedf0 = v15205;

    // 0x1804bac16: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t705;
    *(uint8_t*)0x7fff001fed66 = t706;
    *(uint8_t*)0x7fff001fed65 = t707;
    *(uint8_t*)0x7fff001fed64 = t708;
    *(uint8_t*)0x7fff001fed63 = t709;
    *(uint8_t*)0x7fff001fed62 = t710;
    *(uint8_t*)0x7fff001fed61 = t711;
    *(uint64_t*)0x7fff001fed60 = v15223;

    // 0x1804bac26: cmp qword ptr [rbp - 0x20], rax
    *(bytes<0>*)<sym> = v4925;

    // 0x1804bac2d: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1804bac33: cmp r15, rbx
    *(bytes<0>*)<sym> = v14791;

    // 0x1804bac3c: cmp r15, rax
    *(bytes<0>*)<sym> = v14791;

    // 0x1804bac44: cmp rdi, r8
    *(bytes<0>*)<sym> = v15112;

    // 0x1804bac54: cmp rsi, rax
    *(bytes<0>*)<sym> = v15139;

    // 0x1804bac5d: cmp r9, rax
    *(bytes<0>*)<sym> = v15177;

    // 0x1804bac65: cmp qword ptr [rbp - 0x38], r13
    *(bytes<0>*)<sym> = t712;

    // 0x1804bac73: cmp r8, r13
    *(bytes<0>*)<sym> = t713;

    // 0x1804bac8d: mov dword ptr [r13 + r9], esi
    *(uint8_t*)0x7fff001ff09f = 0xa1;
    *(uint8_t*)0x7fff001ff09e = 0x52;
    *(uint8_t*)0x7fff001ff09d = 0x8;
    *(uint8_t*)0x7fff001ff09c = 0x31;
    *(uint32_t*)0x7fff001ff09c = 0xa1520831;

    // 0x1804bac96: cmp r13, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v15403;

    // 0x1804bacb1: mov dword ptr [rsi + rdx], r9d
    *(uint8_t*)0x7fff001ff0a3 = t569;
    *(uint8_t*)0x7fff001ff0a2 = t570;
    *(uint8_t*)0x7fff001ff0a1 = t571;
    *(uint8_t*)0x7fff001ff0a0 = t714;
    *(uint32_t*)0x7fff001ff0a0 = v8556;

    // 0x1804bacb5: cmp r10, r14
    *(bytes<0>*)<sym> = v15191;

    // 0x1804bacce: cmp rsi, r11
    *(bytes<0>*)<sym> = t715;

    // 0x1804bacd1: adc ebx, eax
    *(bytes<0>*)<sym> = t716;

    // 0x1804bace7: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff0a7 = 0x32;
    *(uint8_t*)0x7fff001ff0a6 = 0x7e;
    *(uint8_t*)0x7fff001ff0a5 = 0xb4;
    *(uint8_t*)0x7fff001ff0a4 = 0x7a;
    *(uint32_t*)0x7fff001ff0a4 = 0x327eb47a;

    // 0x1804bacea: cmp r13, qword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = v15403;

    // 0x1804bad09: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff0ab = 0x6a;
    *(uint8_t*)0x7fff001ff0aa = 0x43;
    *(uint8_t*)0x7fff001ff0a9 = 0x7f;
    *(uint8_t*)0x7fff001ff0a8 = 0xa6;
    *(uint32_t*)0x7fff001ff0a8 = 0x6a437fa6;

    // 0x1804bad0c: cmp r10, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v15191;

    // 0x1804bad28: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff0b3 = 0xae;
    *(uint8_t*)0x7fff001ff0b2 = 0x71;
    *(uint8_t*)0x7fff001ff0b1 = 0xa7;
    *(uint8_t*)0x7fff001ff0b0 = 0xa7;
    *(uint8_t*)0x7fff001ff0af = 0x1a;
    *(uint8_t*)0x7fff001ff0ae = 0x91;
    *(uint8_t*)0x7fff001ff0ad = 0x97;
    *(uint64_t*)0x7fff001ff0ac = v15538;

    // 0x1804bad2c: cmp rsi, r8
    *(bytes<0>*)<sym> = t717;

    // 0x1804bad45: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15565;

    // 0x1804bad50: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0x97;
    *(uint8_t*)0x7fff001fee46 = 0x4;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0x38;
    *(uint8_t*)0x7fff001fee43 = 0x6f;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x7f;
    *(uint64_t*)0x7fff001fee40 = v15565;

    // 0x1804bad5b: mov qword ptr [r13 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t718;
    *(uint8_t*)0x7fff001fee7e = t719;
    *(uint8_t*)0x7fff001fee7d = t720;
    *(uint8_t*)0x7fff001fee7c = t721;
    *(uint8_t*)0x7fff001fee7b = t722;
    *(uint8_t*)0x7fff001fee7a = t723;
    *(uint8_t*)0x7fff001fee79 = t724;
    *(uint64_t*)0x7fff001fee78 = v15591;

    // 0x1804bad66: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t725;
    *(uint8_t*)0x7fff001feebe = t726;
    *(uint8_t*)0x7fff001feebd = t727;
    *(uint8_t*)0x7fff001feebc = t728;
    *(uint8_t*)0x7fff001feebb = t729;
    *(uint8_t*)0x7fff001feeba = t730;
    *(uint8_t*)0x7fff001feeb9 = t731;
    *(uint64_t*)0x7fff001feeb8 = v15604;

    // 0x1804bad6e: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t732;
    *(uint8_t*)0x7fff001feec6 = t733;
    *(uint8_t*)0x7fff001feec5 = t734;
    *(uint8_t*)0x7fff001feec4 = t735;
    *(uint8_t*)0x7fff001feec3 = t736;
    *(uint8_t*)0x7fff001feec2 = t737;
    *(uint8_t*)0x7fff001feec1 = t738;
    *(uint64_t*)0x7fff001feec0 = v15617;

    // 0x1804bad7c: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t739;
    *(uint8_t*)0x7fff001feefe = t740;
    *(uint8_t*)0x7fff001feefd = t741;
    *(uint8_t*)0x7fff001feefc = t742;
    *(uint8_t*)0x7fff001feefb = t743;
    *(uint8_t*)0x7fff001feefa = t744;
    *(uint8_t*)0x7fff001feef9 = t745;
    *(uint64_t*)0x7fff001feef8 = v15630;

    // 0x1804bad8a: mov qword ptr [r13 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15643;

    // 0x1804bad91: adc r12d, edi
    *(bytes<0>*)<sym> = t746;

    // 0x1804bad94: sub r12d, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x1804badbf: mov qword ptr [r13 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t748;
    *(uint8_t*)0x7fff001fefb6 = t749;
    *(uint8_t*)0x7fff001fefb5 = t750;
    *(uint8_t*)0x7fff001fefb4 = t751;
    *(uint8_t*)0x7fff001fefb3 = t752;
    *(uint8_t*)0x7fff001fefb2 = t753;
    *(uint8_t*)0x7fff001fefb1 = t754;
    *(uint64_t*)0x7fff001fefb0 = v15706;

    // 0x1804bae5c: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t755;
    *(uint8_t*)0x7fff001fefbe = t756;
    *(uint8_t*)0x7fff001fefbd = t757;
    *(uint8_t*)0x7fff001fefbc = t758;
    *(uint8_t*)0x7fff001fefbb = t759;
    *(uint8_t*)0x7fff001fefba = t760;
    *(uint8_t*)0x7fff001fefb9 = t761;
    *(uint64_t*)0x7fff001fefb8 = v15860;

    // 0x1804bae87: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1804baec7: mov dword ptr [rbp - 0xbc], r8d
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1804bb057: mov byte ptr [r10 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0xc2;

    // 0x1804bb05e: mov dword ptr [r10 + 0x199], edi
    *(uint8_t*)0x7fff001fefdc = 0xfb;
    *(uint8_t*)0x7fff001fefdb = 0x5d;
    *(uint8_t*)0x7fff001fefda = 0xc4;
    *(uint8_t*)0x7fff001fefd9 = 0xf1;
    *(uint32_t*)0x7fff001fefd9 = 0xfb5dc4f1;

    // 0x1804bb069: mov word ptr [r10 + 0x19d], di
    *(uint8_t*)0x7fff001fefde = 0x6d;
    *(uint8_t*)0x7fff001fefdd = 0xf7;
    *(uint16_t*)0x7fff001fefdd = 0x6df7;

    // 0x1804bb0b8: mov byte ptr [r10 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0x37;

    // 0x1804bb0c6: mov word ptr [r10 + 0x1a5], dx
    *(uint8_t*)0x7fff001fefe6 = 0xb5;
    *(uint8_t*)0x7fff001fefe5 = 0x23;
    *(uint16_t*)0x7fff001fefe5 = 0xb523;

    // 0x1804bb0d2: mov dword ptr [r10 + 0x1a1], eax
    *(uint8_t*)0x7fff001fefe4 = 0x59;
    *(uint8_t*)0x7fff001fefe3 = 0x51;
    *(uint8_t*)0x7fff001fefe2 = 0x96;
    *(uint8_t*)0x7fff001fefe1 = 0x8d;
    *(uint32_t*)0x7fff001fefe1 = 0x5951968d;

    // 0x180bb5b46: push rbp
    *(uint8_t*)0x7fff001fee37 = t762;
    *(uint8_t*)0x7fff001fee36 = t763;
    *(uint8_t*)0x7fff001fee35 = t764;
    *(uint8_t*)0x7fff001fee34 = t765;
    *(uint8_t*)0x7fff001fee33 = t766;
    *(uint8_t*)0x7fff001fee32 = t767;
    *(uint8_t*)0x7fff001fee31 = t768;
    *(uint64_t*)0x7fff001fee30 = v16842;

    // 0x180bb5b7a: mov qword ptr [rbp - 0x2f0], r10
    *(uint8_t*)0x7fff001feb47 = t769;
    *(uint8_t*)0x7fff001feb46 = t770;
    *(uint8_t*)0x7fff001feb45 = t771;
    *(uint8_t*)0x7fff001feb44 = t772;
    *(uint8_t*)0x7fff001feb43 = t773;
    *(uint8_t*)0x7fff001feb42 = t774;
    *(uint8_t*)0x7fff001feb41 = t775;
    *(uint64_t*)0x7fff001feb40 = v16871;

    // 0x180bb5bad: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x8fcb7e93386eacd;

    // 0x180bb5bb3: mov byte ptr [rbp - 0x7c], bl
    *(uint8_t*)0x7fff001fedb4 = 0x0;

    // 0x180bb5bc3: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x8fcb7e93386eace;

    // 0x180bb5bca: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v16951;

    // 0x180bb5bdf: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = t776;
    *(uint8_t*)0x7fff001feb3e = t777;
    *(uint8_t*)0x7fff001feb3d = t778;
    *(uint8_t*)0x7fff001feb3c = t779;
    *(uint8_t*)0x7fff001feb3b = t780;
    *(uint8_t*)0x7fff001feb3a = t781;
    *(uint8_t*)0x7fff001feb39 = t782;
    *(uint64_t*)0x7fff001feb38 = v16875;

    // 0x180bb5c35: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = t783;
    *(uint8_t*)0x7fff001feba6 = t784;
    *(uint8_t*)0x7fff001feba5 = t785;
    *(uint8_t*)0x7fff001feba4 = t786;
    *(uint8_t*)0x7fff001feba3 = t787;
    *(uint8_t*)0x7fff001feba2 = t788;
    *(uint8_t*)0x7fff001feba1 = t789;
    *(uint64_t*)0x7fff001feba0 = v16873;

    // 0x180bb5c40: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t790;
    *(uint8_t*)0x7fff001fec2e = t791;
    *(uint8_t*)0x7fff001fec2d = t792;
    *(uint8_t*)0x7fff001fec2c = t793;
    *(uint8_t*)0x7fff001fec2b = t794;
    *(uint8_t*)0x7fff001fec2a = t795;
    *(uint8_t*)0x7fff001fec29 = t796;
    *(uint64_t*)0x7fff001fec28 = v17079;

    // 0x180bb5c51: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfd292501a1cd7849;

    // 0x180bb5c54: setb byte ptr [rbp - 0x7d]
    *(uint8_t*)0x7fff001fedb3 = 0x1;

    // 0x180bb5c64: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xfd292501a1cd784a;

    // 0x180bb5c67: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0xc2;
    *(uint8_t*)0x7fff001fecde = 0x6d;
    *(uint8_t*)0x7fff001fecdd = 0xf7;
    *(uint8_t*)0x7fff001fecdc = 0xfb;
    *(uint8_t*)0x7fff001fecdb = 0x5d;
    *(uint8_t*)0x7fff001fecda = 0xc4;
    *(uint8_t*)0x7fff001fecd9 = 0xf1;
    *(uint64_t*)0x7fff001fecd8 = v16907;

    // 0x180bb5c75: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17136;

    // 0x180bb5c8d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xfa;
    *(uint64_t*)0x7fff001fee20 = v17155;

    // 0x180bb5cc2: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xf0;
    *(uint64_t*)0x7fff001feba8 = v17151;

    // 0x180bb5ccc: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x7f;
    *(uint8_t*)0x7fff001feb2c = 0xff;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x1f;
    *(uint8_t*)0x7fff001feb29 = 0xf0;
    *(uint64_t*)0x7fff001feb28 = v17229;

    // 0x180bb5cd3: imul esi, eax, 0xe204207f
    *(bytes<0>*)<sym> = t797;

    // 0x180bb5ce0: and edi, ecx
    *(bytes<0>*)<sym> = t798;

    // 0x180bb5ce5: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = t799;
    *(uint8_t*)0x7fff001fedbe = t800;
    *(uint8_t*)0x7fff001fedbd = t801;
    *(uint8_t*)0x7fff001fedbc = t802;
    *(uint32_t*)0x7fff001fedbc = v17257;

    // 0x180bb5cea: shr esi, 0x18
    *(bytes<0>*)<sym> = t803;

    // 0x180bb5ced: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = t804;
    *(uint8_t*)0x7fff001fec8a = t805;
    *(uint8_t*)0x7fff001fec89 = t806;
    *(uint32_t*)0x7fff001fec88 = v17276;

    // 0x180bb5cf3: imul ecx, r11d, 0xf80
    *(bytes<0>*)<sym> = t807;

    // 0x180bb5cfa: imul esi, esi, 0xf67
    *(bytes<0>*)<sym> = t808;

    // 0x180bb5d00: add esi, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x180bb5d07: and edi, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x180bb5d09: shr edi, 0xc
    *(bytes<0>*)<sym> = t811;

    // 0x180bb5d0f: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = t812;
    *(uint8_t*)0x7fff001feca2 = t813;
    *(uint8_t*)0x7fff001feca1 = t814;
    *(uint32_t*)0x7fff001feca0 = v17320;

    // 0x180bb5d15: imul ecx, edi, 0x907
    *(bytes<0>*)<sym> = t815;

    // 0x180bb5d1b: add esi, ecx
    *(bytes<0>*)<sym> = t816;

    // 0x180bb5d1d: imul edi, r11d, 0x907
    *(bytes<0>*)<sym> = t817;

    // 0x180bb5d27: shr edi, 0xc
    *(bytes<0>*)<sym> = t818;

    // 0x180bb5d2a: add edi, esi
    *(bytes<0>*)<sym> = t819;

    // 0x180bb5d2c: imul ecx, r9d, 0xf67
    *(bytes<0>*)<sym> = t820;

    // 0x180bb5d36: shr ecx, 0xc
    *(bytes<0>*)<sym> = t821;

    // 0x180bb5d39: add ecx, edi
    *(bytes<0>*)<sym> = t822;

    // 0x180bb5d45: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17408;

    // 0x180bb5d4c: shl r9d, 0xc
    *(bytes<0>*)<sym> = t823;

    // 0x180bb5d50: imul ebx, r11d, 0xf67
    *(bytes<0>*)<sym> = t824;

    // 0x180bb5d57: add r9d, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x180bb5d5a: shl r8d, 0xc
    *(bytes<0>*)<sym> = t826;

    // 0x180bb5d5e: lea r10d, [r9 + r8]
    *(bytes<0>*)<sym> = t827;

    // 0x180bb5d62: lea edi, [r8 + r9]
    *(bytes<0>*)<sym> = t828;

    // 0x180bb5d66: add edi, 0x3626d
    *(bytes<0>*)<sym> = t829;

    // 0x180bb5d75: and r8d, r11d
    *(bytes<0>*)<sym> = t830;

    // 0x180bb5d7b: and r9d, r11d
    *(bytes<0>*)<sym> = t831;

    // 0x180bb5d84: and r10d, r11d
    *(bytes<0>*)<sym> = t832;

    // 0x180bb5d87: and edi, r11d
    *(bytes<0>*)<sym> = t833;

    // 0x180bb5d8d: shr r11d, 0x13
    *(bytes<0>*)<sym> = t834;

    // 0x180bb5d94: cmp ebx, r8d
    *(bytes<0>*)<sym> = t835;

    // 0x180bb5d9b: cmp r9d, r8d
    *(bytes<0>*)<sym> = t836;

    // 0x180bb5d9e: adc r14d, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x180bb5da1: shl r14d, 5
    *(bytes<0>*)<sym> = t838;

    // 0x180bb5da5: cmp edi, r10d
    *(bytes<0>*)<sym> = t839;

    // 0x180bb5dad: lea r8d, [r11 + r14]
    *(bytes<0>*)<sym> = t840;

    // 0x180bb5db1: add r8d, 0x1519
    *(bytes<0>*)<sym> = t841;

    // 0x180bb5dc0: and ebx, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x180bb5dc2: shr ebx, 9
    *(bytes<0>*)<sym> = t843;

    // 0x180bb5dcb: shr ecx, 0xc
    *(bytes<0>*)<sym> = t844;

    // 0x180bb5dce: and ecx, 1
    *(bytes<0>*)<sym> = t845;

    // 0x180bb5dd4: cmp bl, 5
    *(bytes<0>*)<sym> = t846;

    // 0x180bb5ddf: shl r8d, 0x13
    *(bytes<0>*)<sym> = t847;

    // 0x180bb5de3: or r8d, edi
    *(bytes<0>*)<sym> = t848;

    // 0x180bb5de6: mov qword ptr [rbp - 0x3b8], r8
    *(uint8_t*)0x7fff001fea7f = t849;
    *(uint8_t*)0x7fff001fea7e = t850;
    *(uint8_t*)0x7fff001fea7d = t851;
    *(uint8_t*)0x7fff001fea7c = t852;
    *(uint8_t*)0x7fff001fea7b = t853;
    *(uint8_t*)0x7fff001fea7a = t854;
    *(uint8_t*)0x7fff001fea79 = t855;
    *(uint64_t*)0x7fff001fea78 = v17680;

    // 0x180bb5df0: shr edi, cl
    *(bytes<0>*)<sym> = t856;

    // 0x180bb5df2: mov dword ptr [rbp - 0x1f0], edi
    *(uint8_t*)0x7fff001fec43 = t857;
    *(uint8_t*)0x7fff001fec42 = t858;
    *(uint8_t*)0x7fff001fec41 = t859;
    *(uint32_t*)0x7fff001fec40 = v17700;

    // 0x180bb5e02: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3;
    *(uint64_t*)0x7fff001fec90 = v17717;

    // 0x180bb5ec7: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t860;
    *(uint8_t*)0x7fff001fec86 = t861;
    *(uint8_t*)0x7fff001fec85 = t862;
    *(uint8_t*)0x7fff001fec84 = t863;
    *(uint8_t*)0x7fff001fec83 = t864;
    *(uint8_t*)0x7fff001fec82 = t865;
    *(uint8_t*)0x7fff001fec81 = t866;
    *(uint64_t*)0x7fff001fec80 = v17874;

    // 0x180bb5ee0: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t867;
    *(uint8_t*)0x7fff001fea96 = t868;
    *(uint8_t*)0x7fff001fea95 = t869;
    *(uint8_t*)0x7fff001fea94 = t870;
    *(uint8_t*)0x7fff001fea93 = t871;
    *(uint8_t*)0x7fff001fea92 = t872;
    *(uint8_t*)0x7fff001fea91 = t873;
    *(uint64_t*)0x7fff001fea90 = v17970;

    // 0x180bb5eeb: mov ebx, edi
    *(bytes<0>*)<sym> = t874;

    // 0x180bb5eed: mov dword ptr [rbp - 0x2cc], edi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = t875;
    *(uint32_t*)0x7fff001feb64 = t874;

    // 0x180bb5f18: mov qword ptr [rbp - 0x388], r13
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xee;
    *(uint64_t*)0x7fff001feaa8 = v16869;

    // 0x180bb5f23: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x97;
    *(uint8_t*)0x7fff001feb9e = 0x4;
    *(uint8_t*)0x7fff001feb9d = 0x7d;
    *(uint8_t*)0x7fff001feb9c = 0x38;
    *(uint8_t*)0x7fff001feb9b = 0x6f;
    *(uint8_t*)0x7fff001feb9a = 0xdd;
    *(uint8_t*)0x7fff001feb99 = 0x7f;
    *(uint64_t*)0x7fff001feb98 = v18051;

    // 0x180bb5f2e: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t876;
    *(uint8_t*)0x7fff001feb4e = t877;
    *(uint8_t*)0x7fff001feb4d = t878;
    *(uint8_t*)0x7fff001feb4c = t879;
    *(uint8_t*)0x7fff001feb4b = t880;
    *(uint8_t*)0x7fff001feb4a = t881;
    *(uint8_t*)0x7fff001feb49 = t882;
    *(uint64_t*)0x7fff001feb48 = v18064;

    // 0x180bb5f39: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v18077;

    // 0x180bb5f44: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v18090;

    // 0x180bb5f4f: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t883;
    *(uint8_t*)0x7fff001febb6 = t884;
    *(uint8_t*)0x7fff001febb5 = t885;
    *(uint8_t*)0x7fff001febb4 = t886;
    *(uint8_t*)0x7fff001febb3 = t887;
    *(uint8_t*)0x7fff001febb2 = t888;
    *(uint8_t*)0x7fff001febb1 = t889;
    *(uint64_t*)0x7fff001febb0 = v18103;

    // 0x180bb5f5a: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint8_t*)0x7fff001feb33 = 0x7f;
    *(uint8_t*)0x7fff001feb32 = 0xff;
    *(uint8_t*)0x7fff001feb31 = 0xb6;
    *(uint64_t*)0x7fff001feb30 = v18116;

    // 0x180bb5f68: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t890;
    *(uint8_t*)0x7fff001fec9e = t891;
    *(uint8_t*)0x7fff001fec9d = t892;
    *(uint8_t*)0x7fff001fec9c = t893;
    *(uint8_t*)0x7fff001fec9b = t894;
    *(uint8_t*)0x7fff001fec9a = t895;
    *(uint8_t*)0x7fff001fec99 = t896;
    *(uint64_t*)0x7fff001fec98 = v18129;

    // 0x180bb5f76: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t897;
    *(uint8_t*)0x7fff001fea9e = t898;
    *(uint8_t*)0x7fff001fea9d = t899;
    *(uint8_t*)0x7fff001fea9c = t900;
    *(uint8_t*)0x7fff001fea9b = t901;
    *(uint8_t*)0x7fff001fea9a = t902;
    *(uint8_t*)0x7fff001fea99 = t903;
    *(uint64_t*)0x7fff001fea98 = v18142;

    // 0x180bb5f84: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = t904;
    *(uint8_t*)0x7fff001fea8e = t905;
    *(uint8_t*)0x7fff001fea8d = t906;
    *(uint8_t*)0x7fff001fea8c = t907;
    *(uint8_t*)0x7fff001fea8b = t908;
    *(uint8_t*)0x7fff001fea8a = t909;
    *(uint8_t*)0x7fff001fea89 = t910;
    *(uint64_t*)0x7fff001fea88 = v18155;

    // 0x180bb5f92: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x60;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x4;
    *(uint64_t*)0x7fff001fea80 = v18168;

    // 0x180bb5fa0: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t911;
    *(uint8_t*)0x7fff001feb56 = t912;
    *(uint8_t*)0x7fff001feb55 = t913;
    *(uint8_t*)0x7fff001feb54 = t914;
    *(uint8_t*)0x7fff001feb53 = t915;
    *(uint8_t*)0x7fff001feb52 = t916;
    *(uint8_t*)0x7fff001feb51 = t917;
    *(uint64_t*)0x7fff001feb50 = v18181;

    // 0x180bb5fae: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v18194;

    // 0x180bb5fbc: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v18207;

    // 0x180bb5fca: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18220;

    // 0x180bb5fff: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = t918;
    *(uint8_t*)0x7fff001feaa6 = t919;
    *(uint8_t*)0x7fff001feaa5 = t920;
    *(uint8_t*)0x7fff001feaa4 = t921;
    *(uint8_t*)0x7fff001feaa3 = t922;
    *(uint8_t*)0x7fff001feaa2 = t923;
    *(uint8_t*)0x7fff001feaa1 = t924;
    *(uint64_t*)0x7fff001feaa0 = v18259;

    // 0x180bb600e: mov dword ptr [rbp - 0x2c8], eax
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint32_t*)0x7fff001feb68 = t925;

    // 0x180bb6016: and ecx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x180bb6018: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t927;
    *(uint8_t*)0x7fff001fecd6 = t928;
    *(uint8_t*)0x7fff001fecd5 = t929;
    *(uint8_t*)0x7fff001fecd4 = t930;
    *(uint8_t*)0x7fff001fecd3 = t931;
    *(uint8_t*)0x7fff001fecd2 = t932;
    *(uint8_t*)0x7fff001fecd1 = t933;
    *(uint64_t*)0x7fff001fecd0 = v18291;

    // 0x180bb6034: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0xff;
    *(uint8_t*)0x7fff001febc6 = 0xff;
    *(uint8_t*)0x7fff001febc5 = 0xff;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0xff;
    *(uint8_t*)0x7fff001febc2 = 0xff;
    *(uint8_t*)0x7fff001febc1 = 0xfd;
    *(uint64_t*)0x7fff001febc0 = v18317;

    // 0x180bb6041: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t934;
    *(uint8_t*)0x7fff001fec56 = t935;
    *(uint8_t*)0x7fff001fec55 = t936;
    *(uint8_t*)0x7fff001fec54 = t937;
    *(uint8_t*)0x7fff001fec53 = t938;
    *(uint8_t*)0x7fff001fec52 = t939;
    *(uint8_t*)0x7fff001fec51 = t940;
    *(uint64_t*)0x7fff001fec50 = v18309;

    // 0x180bb604c: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v18357;

    // 0x180bb60bb: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0xcc;
    *(uint8_t*)0x7fff001fecbe = 0xa8;
    *(uint8_t*)0x7fff001fecbd = 0x4b;
    *(uint8_t*)0x7fff001fecbc = 0x8;
    *(uint8_t*)0x7fff001fecbb = 0x24;
    *(uint8_t*)0x7fff001fecba = 0x7a;
    *(uint8_t*)0x7fff001fecb9 = 0xa8;
    *(uint64_t*)0x7fff001fecb8 = v18457;

    // 0x180bb60d3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t941;
    *(uint8_t*)0x7fff001fedf6 = t942;
    *(uint8_t*)0x7fff001fedf5 = t943;
    *(uint8_t*)0x7fff001fedf4 = t944;
    *(uint8_t*)0x7fff001fedf3 = t945;
    *(uint8_t*)0x7fff001fedf2 = t946;
    *(uint8_t*)0x7fff001fedf1 = t947;
    *(uint64_t*)0x7fff001fedf0 = v18485;

    // 0x180bb60eb: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t948;
    *(uint8_t*)0x7fff001fecae = t949;
    *(uint8_t*)0x7fff001fecad = t950;
    *(uint8_t*)0x7fff001fecac = t951;
    *(uint8_t*)0x7fff001fecab = t952;
    *(uint8_t*)0x7fff001fecaa = t953;
    *(uint8_t*)0x7fff001feca9 = t954;
    *(uint64_t*)0x7fff001feca8 = v18528;

    // 0x180bb6112: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v18572;

    // 0x180bb6123: mov dword ptr [rbp - 0xfc], esi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180bb6143: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18632;

    // 0x180bb614a: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v18647;

    // 0x180bb615c: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6163: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb61a4: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180bb61bc: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v18623;

    // 0x180bb61c4: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb61ca: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v18759;

    // 0x180bb61db: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb61ec: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb61f2: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180bb631e: mov dword ptr [rbp - 0x2c0], r9d
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x180bb6335: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180bb633c: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0xc2;
    *(uint8_t*)0x7fff001fee16 = 0x6d;
    *(uint8_t*)0x7fff001fee15 = 0xf7;
    *(uint8_t*)0x7fff001fee14 = 0xfb;
    *(uint8_t*)0x7fff001fee13 = 0x5d;
    *(uint8_t*)0x7fff001fee12 = 0xc4;
    *(uint8_t*)0x7fff001fee11 = 0xf1;
    *(uint64_t*)0x7fff001fee10 = v19374;

    // 0x180bb6343: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18736;

    // 0x180bb6379: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180bb638a: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180bb63a2: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19534;

    // 0x180bb63cf: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19599;

    // 0x180bb63e3: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb63e9: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb63f2: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v19617;

    // 0x180bb6419: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19726;

    // 0x180bb642c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19755;

    // 0x180bb644c: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6459: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v19820;

    // 0x180bb6470: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6474: mov dword ptr [rbp - 0x2b8], esi
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x180bb647d: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6482: mov dword ptr [rbp - 0x2bc], edi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x180bb6497: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v19923;

    // 0x180bb65d4: mov byte ptr [rbp - 0x79], dl
    *(uint8_t*)0x7fff001fedb7 = 0x0;

    // 0x180bb6607: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19941;

    // 0x180bb6638: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb6656: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0x5d;
    *(uint8_t*)0x7fff001fede6 = 0xc4;
    *(uint8_t*)0x7fff001fede5 = 0xf1;
    *(uint8_t*)0x7fff001fede4 = 0xda;
    *(uint32_t*)0x7fff001fede4 = 0x5dc4f1da;

    // 0x180bb675f: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180bb6769: mov byte ptr [rbp - 0x7a], cl
    *(uint8_t*)0x7fff001fedb6 = 0x48;

    // 0x180bb67c0: mov byte ptr [rbp - 0x2c], al
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x180bb67de: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21102;

    // 0x180bb67f6: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180bb6808: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21151;

    // 0x180bb682d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21196;

    // 0x180bb684a: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6854: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v21253;

    // 0x180bb685b: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6861: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v21282;

    // 0x180bb68a0: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21359;

    // 0x180bb68b1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21401;

    // 0x180bb68cd: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb68d9: mov qword ptr [rbp - 0x368], r8
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v21464;

    // 0x180bb68f1: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb68f8: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb68fd: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x180bb6907: mov dword ptr [rbp - 0x2b4], edi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x180bb6a2f: mov qword ptr [rbp - 0x360], r14
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v21598;

    // 0x180bb6a3a: mov byte ptr [rbp - 0x108], al
    *(uint8_t*)0x7fff001fed28 = 0x0;

    // 0x180bb6a5e: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180bb6a64: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22005;

    // 0x180bb6a85: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180bb6a96: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v22074;

    // 0x180bb6ac6: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22136;

    // 0x180bb6ae1: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6ae7: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b06: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v22249;

    // 0x180bb6b15: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22277;

    // 0x180bb6b1f: mov byte ptr [rbp - 0x94], cl
    *(uint8_t*)0x7fff001fed9c = 0x7f;

    // 0x180bb6b38: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v22317;

    // 0x180bb6b55: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b5a: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b5e: mov dword ptr [rbp - 0x2a8], r8d
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x180bb6b72: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b77: mov dword ptr [rbp - 0x2ac], eax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x180bb6cef: mov byte ptr [rbp - 0x77], dl
    *(uint8_t*)0x7fff001fedb9 = 0x0;

    // 0x180bb6d49: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22648;

    // 0x180bb6d70: cmp dx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb6e2a: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v23299;

    // 0x180bb6ef6: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v23565;

    // 0x180bb6f81: mov byte ptr [rbp - 0x11], r10b
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x180bb6fc2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v23844;

    // 0x180bb6fcc: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v23857;
```
