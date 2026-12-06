# Devirtualized pseudocode — chain bdll_1803c790e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c790e` |
| seed | `0xfe4fc4481b654aa8` |
| insns_emulated | `4000` |
| expected_insns | `1098` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1809a5128` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3509 |
| raw mem_writes | 3869 |
| stmts after lifting | 7378 |
| constant-only writes before fold | 5025 |
| constant-only writes after fold  | 5025 |
| byte-stores coalesced | 395 |
| stmts killed by DCE | 3998 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xd27e3d45c50651f7
   rcx = 0xdfed77ff7bdfedbd
   rdx = 0x0
   r12 = 0x1
   r13 = 0x1b0
   rsp = 0x7fff001febc8
   rip = 0x1809a512b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v3169 + v4261)
    t4 = (v6078 - v6058)
    t5 = (v6070 + v6111)
    t6 = -(v6111)
    t7 = (v6153 + v6115)
    t8 = (v6257 * v6191)
    t9 = (v6249 + v6271)
   t10 = -(v6271)
   t11 = (v6349 - v6191)
   t12 = (v6275 + v6382)
   t13 = (v6341 - v6382)
   t14 = (v6427 * v6429)
   t15 = (v6429 - v6435)
   t16 = (v6467 + v6435)
   t17 = (v6431 - v6471)
   t18 = -(v6471)
   t19 = (v6471 + v6481)
   t20 = (v6487 - v6481)
   t21 = (v6481 + v6467)
   t22 = (v6437 - v6511)
   t23 = (v6495 + v6527)
   t24 = (v6519 - v6527)
   t25 = (v6576 * v6572)
   t26 = (v6578 + v6435)
   t27 = (v6592 - v6435)
   t28 = (v6637 * v6572)
   t29 = (v6629 + v6639)
   t30 = (v6582 + v6653)
   t31 = (v6639 - v6653)
   t32 = -(v6875)
   t33 = (v6887 + v6919)
   t34 = -(v6919)
   t35 = (v6939 + v6923)
   t36 = concat(extract<63:8>(v6919), 0x68)
   t37 = (v7044 - v7040)
   t38 = (v7038 - v7040)
   t39 = (v7058 - v7054)
   t40 = (v7040 + v7026)
   t41 = (v7074 + v7054)
   t42 = (v7082 + v7092)
   t43 = (v3544 - v6592)
   t44 = (v6604 + v7216)
   t45 = -(v7216)
   t46 = (v7240 + v7222)
   t47 = -(v7263)
   t48 = (v7275 + v7307)
   t49 = -(v7307)
   t50 = (v7327 + v7311)
   t51 = zext<?>(v7423)
   t52 = concat(extract<63:8>(v7424), 0x68)
   t53 = concat(extract<63:8>(v7424), 0x0)
   t54 = concat(extract<63:8>(v7331), 0x0)
   t55 = zext<?>(v7587)
   t56 = concat(extract<63:8>(v7588), 0x0)
   t57 = zext<?>(v7598)
   t58 = concat(extract<63:8>(v7599), 0x0)
   t59 = concat(extract<63:8>(v7331), 0xb)
   t60 = concat(extract<63:8>(v7331), 0x3)
   t61 = (v7860 - v7862)
   t62 = (v7881 + v7862)
   t63 = concat(extract<63:8>(v8612), 0x1)
   t64 = (v11644 ^ v11640)
   t65 = (v11646 * v11640)
   t66 = (v11657 >> 0x3c)
   t67 = (v11666 >> 0x20)
   t68 = (v11668 >> (zext<64>(extract<7:0>(v11659)) & 0x3f))
   t69 = (v11675 ^ v11653)
   t70 = (v11701 * v11640)
   t71 = (v11714 ^ v11712)
   t72 = (v11718 * v11712)
   t73 = (v11729 >> 0x3c)
   t74 = (v11738 >> 0x20)
   t75 = (v11740 >> (zext<64>(extract<7:0>(v11731)) & 0x3f))
   t76 = (v11747 ^ v11725)
   t77 = (v11754 * v11712)
   t78 = (v11708 ^ v11761)
   t79 = (v11772 + v11765)
   t80 = (v11642 ^ v11782)
   t81 = (v11784 * v11782)
   t82 = (v11795 >> 0x3c)
   t83 = (v11804 >> 0x20)
   t84 = (v11806 >> (zext<64>(extract<7:0>(v11797)) & 0x3f))
   t85 = (v11813 ^ v11791)
   t86 = (v11820 * v11782)
   t87 = (v11827 ^ v11761)
   t88 = (v11840 ^ v11838)
   t89 = (v11842 * v11838)
   t90 = (v11853 >> 0x3c)
   t91 = (v11862 >> 0x20)
   t92 = (v11864 >> (zext<64>(extract<7:0>(v11855)) & 0x3f))
   t93 = (v11878 ^ v11831)
   t94 = (v11871 ^ v11849)
   t95 = (v11887 * v11838)
   t96 = (v11894 ^ v11761)
   t97 = (v11905 ^ v11898)
   t98 = (v11907 | v11880)
   t99 = concat(0x0, ((v11926 == 1) ? 0x1 : 0x0))
  t100 = (v11716 ^ v11930)
  t101 = (v11932 * v11930)
  t102 = (v11943 >> 0x3c)
  t103 = (v11952 >> 0x20)
  t104 = (v11954 >> (zext<64>(extract<7:0>(v11945)) & 0x3f))
  t105 = (v11961 ^ v11939)
  t106 = (v11968 * v11930)
  t107 = (v11975 ^ v11761)
  t108 = concat(0x0, ((v12001 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v12005)
  t110 = (v12006 * v11774)
  t111 = (v12039 - v12013)
  t112 = (v12049 + v12013)
  t113 = (v12165 - v12053)
  t114 = (v13380 - v12053)
  t115 = (v13771 - v12053)
  t116 = (v13797 + v13789)
  t117 = (v14229 - v12053)
  t118 = (v14273 + v14265)
  t119 = (v12053 + v9511)
  t120 = (v14323 + v14315)
  t121 = (v14522 - v14532)
  t122 = (v14528 - v14532)
  t123 = (v15372 - v15370)
  t124 = (v15619 - v15629)
  t125 = (v15625 - v15629)
  t126 = -(v15988)
  t127 = (v16006 - v16010)
  t128 = (v16020 + v16012)
  t129 = (v16032 - v16010)
  t130 = (v16056 + v16048)
  t131 = (v16135 - v15988)
  t132 = (v16137 - v15988)
  t133 = (v17140 + v14348)
  t134 = (v17158 + v17148)
  t135 = (v19334 - v19023)
  t136 = (v19350 - v19344)
  t137 = (v19368 + v19366)
  t138 = (v19344 + v19023)
  t139 = (v19827 & v19825)
  t140 = (0x8 + v19332)
  t141 = (v19847 & v19825)
  t142 = (v19856 >> 0x27)
  t143 = zext<?>(v19875)
  t144 = zext<?>(v19889)
  t145 = (v19890 << 0x27)
  t146 = (v19898 | v19849)
  t147 = (v19925 - v19905)
  t148 = (0xc + v19858)
  t149 = (v19976 & v19825)
  t150 = zext<?>(v19993)
  t151 = zext<?>(v19996)
  t152 = (v19997 << 0x27)
  t153 = (v20005 | v19978)
  t154 = (v20087 - v20019)
  t155 = (0x10 + v20722)
  t156 = (v20724 & v20726)
  t157 = zext<?>(v20745)
  t158 = (v20746 << 0x27)
  t159 = (v20754 | v20728)
  t160 = (v20783 & v20781)
  t161 = (v20785 >> 0x2)
  t162 = (v20801 & v20799)
  t163 = zext<?>(v20821)
  t164 = zext<?>(v20835)
  t165 = (v20856 * v20854)
  t166 = (v20803 * 0x63fa2655)
  t167 = (v20862 + v20858)
  t168 = zext<?>(v20885)
  t169 = (v20910 - v20768)
  t170 = zext<?>(v20946)
  t171 = zext<?>(v20956)
  t172 = zext<?>(v20964)
  t173 = zext<?>(v20973)
  t174 = zext<?>(v20982)
  t175 = zext<?>(v20985)
  t176 = zext<?>(v20994)
  t177 = zext<?>(v20999)
  t178 = zext<?>(v21007)
  t179 = zext<?>(v21015)
  t180 = zext<?>(v21048)
  t181 = zext<?>(v21051)
  t182 = concat(0x0, (((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v21091)
  t184 = zext<?>(v21102)
  t185 = zext<?>(v21145)
  t186 = concat(extract<63:16>(v21161), (extract<15:0>(v21091) + zext<?>(v21155)))
  t187 = zext<?>(v21171)
  t188 = zext<?>(v21179)
  t189 = zext<?>(v21182)
  t190 = concat(0x0, (((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v21207)
  t192 = zext<?>(v21218)
  t193 = zext<?>(v21227)
  t194 = zext<?>(v21238)
  t195 = zext<?>(v21246)
  t196 = (v20888 >> 0x1a)
  t197 = (v21283 >> 0x19)
  t198 = concat(extract<63:8>(v21320), 0x0)
  t199 = zext<?>(v21344)
  t200 = zext<?>(v21352)
  t201 = concat(0x0, (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v21370)
  t203 = concat(0x1f, ((v21384 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, (((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)) | (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, ((((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)) | (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v21334)))
  t207 = concat(extract<63:8>(v21371), 0x1)
  t208 = zext<?>(v21467)
  t209 = concat(extract<63:8>(v21468), (extract<7:0>((v21459 * 0x2)) & 0x30))
  t210 = concat(0x0, (((~(v21479) & ~(v21483)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v21487)
  t212 = concat(extract<63:16>(v21488), (extract<15:0>(v21205) + extract<15:0>(v21182)))
  t213 = concat(extract<63:8>(v21183), ((v21496 == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, ((((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0) & ((v21496 == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, (((((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0) & ((v21496 == 1) ? 0x1 : 0x0)) | (((~(v21479) & ~(v21483)) == 1) ? 0x1 : 0x0)))
  t216 = concat(0x0, ((((((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0) & ((v21496 == 1) ? 0x1 : 0x0)) | (((~(v21479) & ~(v21483)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v21459 * 0x2)) & 0x30)))
  t217 = concat(0x0, (((((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)) | (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v21334)) + zext<?>(v21523)))
  t218 = concat(0x0, ((((((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)) | (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v21334)) + zext<?>(v21523)) - ((((((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0) & ((v21496 == 1) ? 0x1 : 0x0)) | (((~(v21479) & ~(v21483)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v21459 * 0x2)) & 0x30))))
  t219 = concat(0x0, (((((((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)) | (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v21334)) + zext<?>(v21523)) - ((((((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0) & ((v21496 == 1) ? 0x1 : 0x0)) | (((~(v21479) & ~(v21483)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v21459 * 0x2)) & 0x30))) + 0x18))
  t220 = zext<?>(v21560)
  t221 = zext<?>(v21563)
  t222 = zext<?>(v21575)
  t223 = zext<?>(v21583)
  t224 = (v21598 + 0x14)
  t225 = (v21600 & v21608)
  t226 = zext<?>(v21627)
  t227 = (v21628 << 0x27)
  t228 = (v21642 | v21610)
  t229 = (v21723 - v21656)
  t230 = (v22431 + 0x18)
  t231 = (v22433 & v22441)
  t232 = zext<?>(v22460)
  t233 = (v22461 << 0x27)
  t234 = (v22469 | v22443)
  t235 = (v22494 - v22476)
  t236 = (v23338 + 0x1c)
  t237 = (v23340 & v23348)
  t238 = zext<?>(v23367)
  t239 = (v23368 << 0x27)
  t240 = (v23350 - v23400)
  t241 = (v23402 + v23393)
  t242 = (v23400 + v23459)
  t243 = (v23449 - v23459)
  t244 = (v23490 + v23482)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2247)
  t302 = extract<55:48>(v2247)
  t303 = extract<47:40>(v2247)
  t304 = extract<39:32>(v2247)
  t305 = extract<31:24>(v2247)
  t306 = extract<23:16>(v2247)
  t307 = extract<15:8>(v2247)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2974)
  t330 = extract<55:48>(v2974)
  t331 = extract<47:40>(v2974)
  t332 = extract<39:32>(v2974)
  t333 = extract<31:24>(v2974)
  t334 = extract<23:16>(v2974)
  t335 = extract<15:8>(v2974)
  t336 = extract<63:56>(v2987)
  t337 = extract<55:48>(v2987)
  t338 = extract<47:40>(v2987)
  t339 = extract<39:32>(v2987)
  t340 = extract<31:24>(v2987)
  t341 = extract<23:16>(v2987)
  t342 = extract<15:8>(v2987)
  t343 = extract<63:56>(v3013)
  t344 = extract<55:48>(v3013)
  t345 = extract<47:40>(v3013)
  t346 = extract<39:32>(v3013)
  t347 = extract<31:24>(v3013)
  t348 = extract<23:16>(v3013)
  t349 = extract<15:8>(v3013)
  t350 = extract<63:56>(v3026)
  t351 = extract<55:48>(v3026)
  t352 = extract<47:40>(v3026)
  t353 = extract<39:32>(v3026)
  t354 = extract<31:24>(v3026)
  t355 = extract<23:16>(v3026)
  t356 = extract<15:8>(v3026)
  t357 = extract<63:56>(v3052)
  t358 = extract<55:48>(v3052)
  t359 = extract<47:40>(v3052)
  t360 = extract<39:32>(v3052)
  t361 = extract<31:24>(v3052)
  t362 = extract<23:16>(v3052)
  t363 = extract<15:8>(v3052)
  t364 = extract<63:56>(v3065)
  t365 = extract<55:48>(v3065)
  t366 = extract<47:40>(v3065)
  t367 = extract<39:32>(v3065)
  t368 = extract<31:24>(v3065)
  t369 = extract<23:16>(v3065)
  t370 = extract<15:8>(v3065)
  t371 = extract<63:56>(v3078)
  t372 = extract<55:48>(v3078)
  t373 = extract<47:40>(v3078)
  t374 = extract<39:32>(v3078)
  t375 = extract<31:24>(v3078)
  t376 = extract<23:16>(v3078)
  t377 = extract<15:8>(v3078)
  t378 = extract<63:56>(v3091)
  t379 = extract<55:48>(v3091)
  t380 = extract<47:40>(v3091)
  t381 = extract<39:32>(v3091)
  t382 = extract<31:24>(v3091)
  t383 = extract<23:16>(v3091)
  t384 = extract<15:8>(v3091)
  t385 = extract<63:56>(v3104)
  t386 = extract<55:48>(v3104)
  t387 = extract<47:40>(v3104)
  t388 = extract<39:32>(v3104)
  t389 = extract<31:24>(v3104)
  t390 = extract<23:16>(v3104)
  t391 = extract<15:8>(v3104)
  t392 = extract<63:56>(v3145)
  t393 = extract<55:48>(v3145)
  t394 = extract<47:40>(v3145)
  t395 = extract<39:32>(v3145)
  t396 = extract<31:24>(v3145)
  t397 = extract<23:16>(v3145)
  t398 = extract<15:8>(v3145)
  t399 = extract<63:56>(v4280)
  t400 = extract<55:48>(v4280)
  t401 = extract<47:40>(v4280)
  t402 = extract<39:32>(v4280)
  t403 = extract<31:24>(v4280)
  t404 = extract<23:16>(v4280)
  t405 = extract<15:8>(v4280)
  t406 = extract<63:56>(v6157)
  t407 = extract<55:48>(v6157)
  t408 = extract<47:40>(v6157)
  t409 = extract<39:32>(v6157)
  t410 = extract<31:24>(v6157)
  t411 = extract<23:16>(v6157)
  t412 = extract<15:8>(v6157)
  t413 = extract<63:56>(v6408)
  t414 = extract<55:48>(v6408)
  t415 = extract<47:40>(v6408)
  t416 = extract<39:32>(v6408)
  t417 = extract<31:24>(v6408)
  t418 = extract<23:16>(v6408)
  t419 = extract<15:8>(v6408)
  t420 = extract<63:56>(v6551)
  t421 = extract<55:48>(v6551)
  t422 = extract<47:40>(v6551)
  t423 = extract<39:32>(v6551)
  t424 = extract<31:24>(v6551)
  t425 = extract<23:16>(v6551)
  t426 = extract<15:8>(v6551)
  t427 = extract<63:56>((v3544 - v6592))
  t428 = extract<55:48>((v3544 - v6592))
  t429 = extract<47:40>((v3544 - v6592))
  t430 = extract<39:32>((v3544 - v6592))
  t431 = extract<31:24>((v3544 - v6592))
  t432 = extract<23:16>((v3544 - v6592))
  t433 = extract<15:8>((v3544 - v6592))
  t434 = extract<63:56>(v6677)
  t435 = extract<55:48>(v6677)
  t436 = extract<47:40>(v6677)
  t437 = extract<39:32>(v6677)
  t438 = extract<31:24>(v6677)
  t439 = extract<23:16>(v6677)
  t440 = extract<15:8>(v6677)
  t441 = extract<63:56>(v6858)
  t442 = extract<55:48>(v6858)
  t443 = extract<47:40>(v6858)
  t444 = extract<39:32>(v6858)
  t445 = extract<31:24>(v6858)
  t446 = extract<23:16>(v6858)
  t447 = extract<15:8>(v6858)
  t448 = extract<63:56>(v6943)
  t449 = extract<55:48>(v6943)
  t450 = extract<47:40>(v6943)
  t451 = extract<39:32>(v6943)
  t452 = extract<31:24>(v6943)
  t453 = extract<23:16>(v6943)
  t454 = extract<15:8>(v6943)
  t455 = extract<63:56>(v7096)
  t456 = extract<55:48>(v7096)
  t457 = extract<47:40>(v7096)
  t458 = extract<39:32>(v7096)
  t459 = extract<31:24>(v7096)
  t460 = extract<23:16>(v7096)
  t461 = extract<15:8>(v7096)
  t462 = extract<63:56>(v7244)
  t463 = extract<55:48>(v7244)
  t464 = extract<47:40>(v7244)
  t465 = extract<39:32>(v7244)
  t466 = extract<31:24>(v7244)
  t467 = extract<23:16>(v7244)
  t468 = extract<15:8>(v7244)
  t469 = extract<31:0>(v6976)
  t470 = extract<63:56>(v7331)
  t471 = extract<55:48>(v7331)
  t472 = extract<47:40>(v7331)
  t473 = extract<39:32>(v7331)
  t474 = extract<31:24>(v7331)
  t475 = extract<23:16>(v7331)
  t476 = extract<15:8>(v7331)
  t477 = extract<31:0>(v7557)
  t478 = extract<31:0>(v7590)
  t479 = extract<63:56>(v7885)
  t480 = extract<55:48>(v7885)
  t481 = extract<47:40>(v7885)
  t482 = extract<39:32>(v7885)
  t483 = extract<31:24>(v7885)
  t484 = extract<23:16>(v7885)
  t485 = extract<15:8>(v7885)
  t486 = extract<63:56>(v8387)
  t487 = extract<55:48>(v8387)
  t488 = extract<47:40>(v8387)
  t489 = extract<39:32>(v8387)
  t490 = extract<31:24>(v8387)
  t491 = extract<23:16>(v8387)
  t492 = extract<15:8>(v8387)
  t493 = extract<63:56>(v8391)
  t494 = extract<55:48>(v8391)
  t495 = extract<47:40>(v8391)
  t496 = extract<39:32>(v8391)
  t497 = extract<31:24>(v8391)
  t498 = extract<23:16>(v8391)
  t499 = extract<15:8>(v8391)
  t500 = extract<63:56>(v8411)
  t501 = extract<55:48>(v8411)
  t502 = extract<47:40>(v8411)
  t503 = extract<39:32>(v8411)
  t504 = extract<31:24>(v8411)
  t505 = extract<23:16>(v8411)
  t506 = extract<15:8>(v8411)
  t507 = extract<63:56>(v8407)
  t508 = extract<55:48>(v8407)
  t509 = extract<47:40>(v8407)
  t510 = extract<39:32>(v8407)
  t511 = extract<31:24>(v8407)
  t512 = extract<23:16>(v8407)
  t513 = extract<15:8>(v8407)
  t514 = extract<63:56>(v8365)
  t515 = extract<55:48>(v8365)
  t516 = extract<47:40>(v8365)
  t517 = extract<39:32>(v8365)
  t518 = extract<31:24>(v8365)
  t519 = extract<23:16>(v8365)
  t520 = extract<15:8>(v8365)
  t521 = extract<63:56>(v8421)
  t522 = extract<55:48>(v8421)
  t523 = extract<47:40>(v8421)
  t524 = extract<39:32>(v8421)
  t525 = extract<31:24>(v8421)
  t526 = extract<23:16>(v8421)
  t527 = extract<15:8>(v8421)
  t528 = extract<63:56>(v8399)
  t529 = extract<55:48>(v8399)
  t530 = extract<47:40>(v8399)
  t531 = extract<39:32>(v8399)
  t532 = extract<31:24>(v8399)
  t533 = extract<23:16>(v8399)
  t534 = extract<15:8>(v8399)
  t535 = extract<63:56>(v8609)
  t536 = extract<55:48>(v8609)
  t537 = extract<47:40>(v8609)
  t538 = extract<39:32>(v8609)
  t539 = extract<31:24>(v8609)
  t540 = extract<23:16>(v8609)
  t541 = extract<15:8>(v8609)
  t542 = extract<63:56>(v8603)
  t543 = extract<55:48>(v8603)
  t544 = extract<47:40>(v8603)
  t545 = extract<39:32>(v8603)
  t546 = extract<31:24>(v8603)
  t547 = extract<23:16>(v8603)
  t548 = extract<15:8>(v8603)
  t549 = extract<63:56>(v8624)
  t550 = extract<55:48>(v8624)
  t551 = extract<47:40>(v8624)
  t552 = extract<39:32>(v8624)
  t553 = extract<31:24>(v8624)
  t554 = extract<23:16>(v8624)
  t555 = extract<15:8>(v8624)
  t556 = extract<63:56>(v8621)
  t557 = extract<55:48>(v8621)
  t558 = extract<47:40>(v8621)
  t559 = extract<39:32>(v8621)
  t560 = extract<31:24>(v8621)
  t561 = extract<23:16>(v8621)
  t562 = extract<15:8>(v8621)
  t563 = extract<63:56>(v8816)
  t564 = extract<55:48>(v8816)
  t565 = extract<47:40>(v8816)
  t566 = extract<39:32>(v8816)
  t567 = extract<31:24>(v8816)
  t568 = extract<23:16>(v8816)
  t569 = extract<15:8>(v8816)
  t570 = extract<63:56>(v8612)
  t571 = extract<55:48>(v8612)
  t572 = extract<47:40>(v8612)
  t573 = extract<39:32>(v8612)
  t574 = extract<31:24>(v8612)
  t575 = extract<23:16>(v8612)
  t576 = extract<15:8>(v8612)
  t577 = extract<63:56>(v8618)
  t578 = extract<55:48>(v8618)
  t579 = extract<47:40>(v8618)
  t580 = extract<39:32>(v8618)
  t581 = extract<31:24>(v8618)
  t582 = extract<23:16>(v8618)
  t583 = extract<15:8>(v8618)
  t584 = extract<63:56>(v8606)
  t585 = extract<55:48>(v8606)
  t586 = extract<47:40>(v8606)
  t587 = extract<39:32>(v8606)
  t588 = extract<31:24>(v8606)
  t589 = extract<23:16>(v8606)
  t590 = extract<15:8>(v8606)
  t591 = extract<63:56>(v9585)
  t592 = extract<55:48>(v9585)
  t593 = extract<47:40>(v9585)
  t594 = extract<39:32>(v9585)
  t595 = extract<31:24>(v9585)
  t596 = extract<23:16>(v9585)
  t597 = extract<15:8>(v9585)
  t598 = extract<63:56>(v9665)
  t599 = extract<55:48>(v9665)
  t600 = extract<47:40>(v9665)
  t601 = extract<39:32>(v9665)
  t602 = extract<31:24>(v9665)
  t603 = extract<23:16>(v9665)
  t604 = extract<15:8>(v9665)
  t605 = extract<63:56>(v9678)
  t606 = extract<55:48>(v9678)
  t607 = extract<47:40>(v9678)
  t608 = extract<39:32>(v9678)
  t609 = extract<31:24>(v9678)
  t610 = extract<23:16>(v9678)
  t611 = extract<15:8>(v9678)
  t612 = extract<63:56>(v9704)
  t613 = extract<55:48>(v9704)
  t614 = extract<47:40>(v9704)
  t615 = extract<39:32>(v9704)
  t616 = extract<31:24>(v9704)
  t617 = extract<23:16>(v9704)
  t618 = extract<15:8>(v9704)
  t619 = extract<63:56>(v9730)
  t620 = extract<55:48>(v9730)
  t621 = extract<47:40>(v9730)
  t622 = extract<39:32>(v9730)
  t623 = extract<31:24>(v9730)
  t624 = extract<23:16>(v9730)
  t625 = extract<15:8>(v9730)
  t626 = extract<63:56>(v9769)
  t627 = extract<55:48>(v9769)
  t628 = extract<47:40>(v9769)
  t629 = extract<39:32>(v9769)
  t630 = extract<31:24>(v9769)
  t631 = extract<23:16>(v9769)
  t632 = extract<15:8>(v9769)
  t633 = extract<63:56>(v9743)
  t634 = extract<55:48>(v9743)
  t635 = extract<47:40>(v9743)
  t636 = extract<39:32>(v9743)
  t637 = extract<31:24>(v9743)
  t638 = extract<23:16>(v9743)
  t639 = extract<15:8>(v9743)
  t640 = extract<63:56>(v10237)
  t641 = extract<55:48>(v10237)
  t642 = extract<47:40>(v10237)
  t643 = extract<39:32>(v10237)
  t644 = extract<31:24>(v10237)
  t645 = extract<23:16>(v10237)
  t646 = extract<15:8>(v10237)
  t647 = extract<63:56>(v11054)
  t648 = extract<55:48>(v11054)
  t649 = extract<47:40>(v11054)
  t650 = extract<39:32>(v11054)
  t651 = extract<31:24>(v11054)
  t652 = extract<23:16>(v11054)
  t653 = extract<15:8>(v11054)
  t654 = extract<63:56>(v11543)
  t655 = extract<55:48>(v11543)
  t656 = extract<47:40>(v11543)
  t657 = extract<39:32>(v11543)
  t658 = extract<31:24>(v11543)
  t659 = extract<23:16>(v11543)
  t660 = extract<15:8>(v11543)
  t661 = (v11979 - v11986)
  t662 = (extract<31:0>(v12003) & extract<31:0>(v11928))
  t663 = extract<63:56>(v12167)
  t664 = extract<55:48>(v12167)
  t665 = extract<47:40>(v12167)
  t666 = extract<39:32>(v12167)
  t667 = extract<31:24>(v12167)
  t668 = extract<23:16>(v12167)
  t669 = extract<15:8>(v12167)
  t670 = extract<63:56>(v14348)
  t671 = extract<55:48>(v14348)
  t672 = extract<47:40>(v14348)
  t673 = extract<39:32>(v14348)
  t674 = extract<31:24>(v14348)
  t675 = extract<23:16>(v14348)
  t676 = extract<15:8>(v14348)
  t677 = extract<63:56>(v15498)
  t678 = extract<55:48>(v15498)
  t679 = extract<47:40>(v15498)
  t680 = extract<39:32>(v15498)
  t681 = extract<31:24>(v15498)
  t682 = extract<23:16>(v15498)
  t683 = extract<15:8>(v15498)
  t684 = extract<63:56>(v14620)
  t685 = extract<55:48>(v14620)
  t686 = extract<47:40>(v14620)
  t687 = extract<39:32>(v14620)
  t688 = extract<31:24>(v14620)
  t689 = extract<23:16>(v14620)
  t690 = extract<15:8>(v14620)
  t691 = extract<63:56>(v15435)
  t692 = extract<55:48>(v15435)
  t693 = extract<47:40>(v15435)
  t694 = extract<39:32>(v15435)
  t695 = extract<31:24>(v15435)
  t696 = extract<23:16>(v15435)
  t697 = extract<15:8>(v15435)
  t698 = extract<63:56>(v15697)
  t699 = extract<55:48>(v15697)
  t700 = extract<47:40>(v15697)
  t701 = extract<39:32>(v15697)
  t702 = extract<31:24>(v15697)
  t703 = extract<23:16>(v15697)
  t704 = extract<15:8>(v15697)
  t705 = extract<63:56>(v16114)
  t706 = extract<55:48>(v16114)
  t707 = extract<47:40>(v16114)
  t708 = extract<39:32>(v16114)
  t709 = extract<31:24>(v16114)
  t710 = extract<23:16>(v16114)
  t711 = extract<15:8>(v16114)
  t712 = extract<63:56>(v16228)
  t713 = extract<55:48>(v16228)
  t714 = extract<47:40>(v16228)
  t715 = extract<39:32>(v16228)
  t716 = extract<31:24>(v16228)
  t717 = extract<23:16>(v16228)
  t718 = extract<15:8>(v16228)
  t719 = extract<63:56>(v17182)
  t720 = extract<55:48>(v17182)
  t721 = extract<47:40>(v17182)
  t722 = extract<39:32>(v17182)
  t723 = extract<31:24>(v17182)
  t724 = extract<23:16>(v17182)
  t725 = extract<15:8>(v17182)
  t726 = extract<63:56>(v17209)
  t727 = extract<55:48>(v17209)
  t728 = extract<47:40>(v17209)
  t729 = extract<39:32>(v17209)
  t730 = extract<31:24>(v17209)
  t731 = extract<23:16>(v17209)
  t732 = extract<15:8>(v17209)
  t733 = extract<63:56>(v17222)
  t734 = extract<55:48>(v17222)
  t735 = extract<47:40>(v17222)
  t736 = extract<39:32>(v17222)
  t737 = extract<31:24>(v17222)
  t738 = extract<23:16>(v17222)
  t739 = extract<15:8>(v17222)
  t740 = extract<63:56>(v17406)
  t741 = extract<55:48>(v17406)
  t742 = extract<47:40>(v17406)
  t743 = extract<39:32>(v17406)
  t744 = extract<31:24>(v17406)
  t745 = extract<23:16>(v17406)
  t746 = extract<15:8>(v17406)
  t747 = extract<63:56>(v17432)
  t748 = extract<55:48>(v17432)
  t749 = extract<47:40>(v17432)
  t750 = extract<39:32>(v17432)
  t751 = extract<31:24>(v17432)
  t752 = extract<23:16>(v17432)
  t753 = extract<15:8>(v17432)
  t754 = extract<63:56>(v17445)
  t755 = extract<55:48>(v17445)
  t756 = extract<47:40>(v17445)
  t757 = extract<39:32>(v17445)
  t758 = extract<31:24>(v17445)
  t759 = extract<23:16>(v17445)
  t760 = extract<15:8>(v17445)
  t761 = extract<63:56>(v17458)
  t762 = extract<55:48>(v17458)
  t763 = extract<47:40>(v17458)
  t764 = extract<39:32>(v17458)
  t765 = extract<31:24>(v17458)
  t766 = extract<23:16>(v17458)
  t767 = extract<15:8>(v17458)
  t768 = extract<63:56>(v17484)
  t769 = extract<55:48>(v17484)
  t770 = extract<47:40>(v17484)
  t771 = extract<39:32>(v17484)
  t772 = extract<31:24>(v17484)
  t773 = extract<23:16>(v17484)
  t774 = extract<15:8>(v17484)
  t775 = extract<63:56>(v19386)
  t776 = extract<55:48>(v19386)
  t777 = extract<47:40>(v19386)
  t778 = extract<39:32>(v19386)
  t779 = extract<31:24>(v19386)
  t780 = extract<23:16>(v19386)
  t781 = extract<15:8>(v19386)
  t782 = extract<63:56>(v19829)
  t783 = extract<55:48>(v19829)
  t784 = extract<47:40>(v19829)
  t785 = extract<39:32>(v19829)
  t786 = extract<31:24>(v19829)
  t787 = extract<23:16>(v19829)
  t788 = extract<15:8>(v19829)
  t789 = (v19849 - v19829)
  t790 = extract<31:0>(v19860)
  t791 = extract<63:56>(v19860)
  t792 = extract<55:48>(v19860)
  t793 = extract<47:40>(v19860)
  t794 = extract<39:32>(v19860)
  t795 = extract<31:24>(v19860)
  t796 = extract<23:16>(v19860)
  t797 = extract<15:8>(v19860)
  t798 = (v19875 + zext<?>(v19869))
  t799 = extract<63:56>(v19905)
  t800 = extract<55:48>(v19905)
  t801 = extract<47:40>(v19905)
  t802 = extract<39:32>(v19905)
  t803 = extract<31:24>(v19905)
  t804 = extract<23:16>(v19905)
  t805 = extract<15:8>(v19905)
  t806 = (v19978 - 0xc)
  t807 = (v19993 + zext<?>(v19987))
  t808 = extract<63:56>(v20012)
  t809 = extract<55:48>(v20012)
  t810 = extract<47:40>(v20012)
  t811 = extract<39:32>(v20012)
  t812 = extract<31:24>(v20012)
  t813 = extract<23:16>(v20012)
  t814 = extract<15:8>(v20012)
  t815 = (v20728 - v19829)
  t816 = (extract<31:0>(v20743) + zext<?>(v20737))
  t817 = extract<63:56>(v20761)
  t818 = extract<55:48>(v20761)
  t819 = extract<47:40>(v20761)
  t820 = extract<39:32>(v20761)
  t821 = extract<31:24>(v20761)
  t822 = extract<23:16>(v20761)
  t823 = extract<15:8>(v20761)
  t824 = extract<63:56>(v20803)
  t825 = extract<55:48>(v20803)
  t826 = extract<47:40>(v20803)
  t827 = extract<39:32>(v20803)
  t828 = extract<31:24>(v20803)
  t829 = extract<23:16>(v20803)
  t830 = extract<15:8>(v20803)
  t831 = extract<31:0>(v20792)
  t832 = extract<63:56>(v20822)
  t833 = extract<55:48>(v20822)
  t834 = extract<47:40>(v20822)
  t835 = extract<39:32>(v20822)
  t836 = extract<31:24>(v20792)
  t837 = extract<23:16>(v20792)
  t838 = extract<15:8>(v20792)
  t839 = (extract<31:0>(v20792) >> 0x13)
  t840 = extract<63:56>(v20836)
  t841 = extract<55:48>(v20836)
  t842 = extract<47:40>(v20836)
  t843 = extract<39:32>(v20836)
  t844 = extract<31:24>(v20835)
  t845 = extract<23:16>(v20835)
  t846 = extract<15:8>(v20835)
  t847 = extract<31:0>(v20866)
  t848 = (v20885 & 0x1fff)
  t849 = (v20885 & 0x72d)
  t850 = (v20956 + v20956)
  t851 = -(v20964)
  t852 = extract<31:0>((v20902 + v20974))
  t853 = (v20982 + 0x172d)
  t854 = extract<31:0>((0x172d + v20902))
  t855 = (v20994 & 0x1fff)
  t856 = (v20985 & 0x1fff)
  t857 = extract<31:0>(v20888)
  t858 = (v21048 >> 0xd)
  t859 = -(extract<15:0>(v20946))
  t860 = (v21051 + extract<31:0>(v21089))
  t861 = (v21091 & 0x1fff)
  t862 = (extract<15:0>(v21007) - extract<15:0>(v20999))
  t863 = (v20999 >> 0xc)
  t864 = extract<31:0>((v21172 + (v21135 * 0x2)))
  t865 = (v21179 & 0x5e9)
  t866 = (extract<15:0>(v21015) - extract<15:0>(v21007))
  t867 = (extract<31:0>(v21163) + 0x2f4)
  t868 = (v21207 - extract<31:0>(v21205))
  t869 = (v21218 - v21182)
  t870 = (v21227 << 0xd)
  t871 = (v21238 | v21015)
  t872 = extract<31:24>(v21246)
  t873 = extract<23:16>(v21246)
  t874 = extract<15:8>(v21246)
  t875 = extract<63:56>(v20888)
  t876 = extract<55:48>(v20888)
  t877 = extract<47:40>(v20888)
  t878 = extract<39:32>(v20888)
  t879 = extract<31:24>(v20888)
  t880 = extract<23:16>(v20888)
  t881 = extract<15:8>(v20888)
  t882 = (v21207 & 0x1fff)
  t883 = (v21227 & 0x1fff)
  t884 = -(extract<15:0>(v21102))
  t885 = (v21370 & 0x1fff)
  t886 = extract<31:0>((v21459 * 0x2))
  t887 = (extract<15:0>(v21352) - extract<15:0>(v21344))
  t888 = extract<31:0>(v21205)
  t889 = (extract<15:0>(v21344) - extract<15:0>(v21145))
  t890 = (((((((((~(v21083) & ~(v21087)) == 1) ? 0x1 : 0x0) & ((v21384 == 1) ? 0x1 : 0x0)) | (((~(v21362) & ~(v21366)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v21334)) + zext<?>(v21523)) - ((((((~(v21199) & ~(v21203)) == 1) ? 0x1 : 0x0) & ((v21496 == 1) ? 0x1 : 0x0)) | (((~(v21479) & ~(v21483)) == 1) ? 0x1 : 0x0)) | (extract<7:0>((v21459 * 0x2)) & 0x30))) + 0x18)
  t891 = zext<?>(v21559)
  t892 = (v21560 << 0x1a)
  t893 = (v21246 & 0x3ffffff)
  t894 = (v21575 | v21563)
  t895 = extract<31:24>(v21583)
  t896 = extract<23:16>(v21583)
  t897 = extract<15:8>(v21583)
  t898 = (v21610 - v19829)
  t899 = (extract<31:0>(v21625) + zext<?>(v21619))
  t900 = extract<63:56>(v21649)
  t901 = extract<55:48>(v21649)
  t902 = extract<47:40>(v21649)
  t903 = extract<39:32>(v21649)
  t904 = extract<31:24>(v21649)
  t905 = extract<23:16>(v21649)
  t906 = extract<15:8>(v21649)
  t907 = (v22443 - 0x18)
  t908 = (extract<31:0>(v22458) + zext<?>(v22452))
  t909 = extract<63:56>(v22476)
  t910 = extract<55:48>(v22476)
  t911 = extract<47:40>(v22476)
  t912 = extract<39:32>(v22476)
  t913 = extract<31:24>(v22476)
  t914 = extract<23:16>(v22476)
  t915 = extract<15:8>(v22476)
  t916 = (v23350 - v19829)
  t917 = (extract<31:0>(v23365) + zext<?>(v23359))
  t918 = extract<63:56>(v23463)
  t919 = extract<55:48>(v23463)
  t920 = extract<47:40>(v23463)
  t921 = extract<39:32>(v23463)
  t922 = extract<31:24>(v23463)
  t923 = extract<23:16>(v23463)
  t924 = extract<15:8>(v23463)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816c69ff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ecc7d1: mov rbp, rsp
    rbp = v2770;

    // 0x180ecc7db: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180ecc7e3: mov r10, r12
    r10 = v2673;

    // 0x180ecc7e6: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x180ecc802: mov rcx, rsi
    rcx = v2807;

    // 0x180ecc805: mov r13, rsi
    r13 = v2807;

    // 0x180ecc80b: mov rsi, rcx
    rsi = v2813;

    // 0x180ecc843: mov r9, r8
    r9 = v2872;

    // 0x180ecc859: mov r8, qword ptr [r10]
    r8 = v2710;

    // 0x180ecc870: setb bl
    rbx = t1;

    // 0x180ecc876: or bl, r9b
    rbx = t2;

    // 0x180ecc879: mov r15, r9
    r15 = v2874;

    // 0x180ecc880: imul rdi, r8
    rdi = v2833;

    // 0x180ecc8a4: mov r9, qword ptr [r10 + 8]
    r9 = v2059;

    // 0x180ecc8af: mov r9, qword ptr [r10 + 0x38]
    r9 = v2050;

    // 0x180ecc8ba: mov r9, qword ptr [r10 + 0x50]
    r9 = v2234;

    // 0x180ecc8c5: mov r9, qword ptr [r10 + 0x78]
    r9 = v2048;

    // 0x180ecc8cd: mov r9, qword ptr [r10 + 0x80]
    r9 = v2049;

    // 0x180ecc8e9: mov r9, qword ptr [r10 + 0xa0]
    r9 = v2055;

    // 0x180ecc8f7: mov r9, qword ptr [r10 + 0xb8]
    r9 = v2054;

    // 0x180ecc905: mov r9, qword ptr [r10 + 0xc8]
    r9 = v2051;

    // 0x180ecc913: mov r9, qword ptr [r10 + 0x120]
    r9 = v2058;

    // 0x180ecc921: mov r9, qword ptr [r10 + 0x138]
    r9 = v2053;

    // 0x180ecc94b: mov r11, qword ptr [r10 + 0x170]
    r11 = v2411;

    // 0x180ecc952: mov r9, qword ptr [r10 + 0x178]
    r9 = v2057;

    // 0x180ecc967: mov r14, qword ptr [r10 + 0xf0]
    r14 = v2247;

    // 0x180ecc990: mov rdi, rcx
    rdi = v2813;

    // 0x180ecc9a3: imul r9, r8
    r9 = v3207;

    // 0x180ecc9ce: mov rdi, rcx
    rdi = v2813;

    // 0x180ecc9e1: imul r9, r8
    r9 = v3271;

    // 0x180ecca07: mov rdi, rcx
    rdi = v2813;

    // 0x180ecca1a: imul r9, r8
    r9 = v3324;

    // 0x180ecca31: mov r9, rcx
    r9 = v2813;

    // 0x180ecca44: imul r10, r8
    r10 = v3373;

    // 0x180ecca58: mov rdx, qword ptr [r9 + rdx]
    rdx = v2966;

    // 0x180ecca6a: mov rdx, qword ptr [rdx + rdi]
    rdx = v2966;

    // 0x180ecca82: mov rdi, rcx
    rdi = v2813;

    // 0x180ecca95: imul r9, r8
    r9 = v3452;

    // 0x180eccaa9: mov rdx, qword ptr [rdi + rdx]
    rdx = v2966;

    // 0x180eccace: imul rdi, r8
    rdi = v3514;

    // 0x180eccae2: mov rcx, qword ptr [rcx + rdx]
    rcx = v2966;

    // 0x180eccb0a: imul rdx, rsi
    rdx = v3584;

    // 0x180eccb31: mov r9, r13
    r9 = v2811;

    // 0x180eccb34: imul rdi, r15
    rdi = v3623;

    // 0x180eccb5d: imul rdx, rsi
    rdx = v3677;

    // 0x180eccb61: mov r13, rsi
    r13 = v2893;

    // 0x180eccb87: imul rdi, r15
    rdi = v3718;

    // 0x180eccb8b: mov rsi, r15
    rsi = v2931;

    // 0x180eccbb3: imul rdx, r13
    rdx = v3772;

    // 0x180eccbda: imul rdi, r15
    rdi = v3811;

    // 0x180eccc03: imul rdx, r15
    rdx = v3863;

    // 0x180eccc0b: mov rdi, r9
    rdi = v3639;

    // 0x180eccc3f: imul rdx, r13
    rdx = v3918;

    // 0x180eccc5a: mov r15, rax
    r15 = v3976;

    // 0x180eccc67: mov r8, r11
    r8 = v3143;

    // 0x180eccc6a: xor r8, rdx
    r8 = v3986;

    // 0x180eccc71: mov rcx, r8
    rcx = v3997;

    // 0x180eccc78: mov rdi, r8
    rdi = v3997;

    // 0x180eccc8c: mov r10, r11
    r10 = v3143;

    // 0x180eccc8f: xor r10, r9
    r10 = v4026;

    // 0x180eccc96: mov rcx, r10
    rcx = v4037;

    // 0x180eccc9d: mov rax, r10
    rax = v4037;

    // 0x180eccccf: mov r8, r11
    r8 = v3143;

    // 0x180ecccd2: xor r8, rdi
    r8 = v4105;

    // 0x180ecccd9: mov rcx, r8
    rcx = v4116;

    // 0x180eccce0: mov r9, r8
    r9 = v4116;

    // 0x180eccd0b: mov r9, r11
    r9 = v3143;

    // 0x180eccd0e: xor r9, r8
    r9 = v4172;

    // 0x180eccd15: mov rcx, r9
    rcx = v4183;

    // 0x180eccd1c: mov r10, r9
    r10 = v4183;

    // 0x180eccd65: add r14, r8
    r14 = t3;

    // 0x180eccd7d: imul r15, rsi
    r15 = v3984;

    // 0x180eccd97: mov r8, r11
    r8 = v3143;

    // 0x180eccd9a: xor r8, rdi
    r8 = v4366;

    // 0x180eccda1: mov rcx, r8
    rcx = v4377;

    // 0x180eccda8: mov r9, r8
    r9 = v4377;

    // 0x180eccdd7: mov rbx, rax
    rbx = v4445;

    // 0x180ecce0f: mov rdi, r11
    rdi = v3143;

    // 0x180ecce12: xor rdi, rdx
    rdi = v4500;

    // 0x180ecce19: mov rcx, rdi
    rcx = v4511;

    // 0x180ecce20: mov r8, rdi
    r8 = v4511;

    // 0x180ecce37: mov r10, r11
    r10 = v3143;

    // 0x180ecce3a: mov r15, r11
    r15 = v3143;

    // 0x180ecce3d: xor r10, r9
    r10 = v4547;

    // 0x180ecce44: mov rcx, r10
    rcx = v4560;

    // 0x180ecce4b: mov rdi, r10
    rdi = v4560;

    // 0x180ecce76: sub rdx, rbx
    rdx = v4626;

    // 0x180ecce79: mov r11, rbx
    r11 = v4449;

    // 0x180ecce83: imul rdx, rcx
    rdx = v4628;

    // 0x180eccead: mov r10, r15
    r10 = v4551;

    // 0x180ecceb0: xor r10, r8
    r10 = v4689;

    // 0x180ecceb7: mov rcx, r10
    rcx = v4700;

    // 0x180eccebe: mov rbx, r10
    rbx = v4700;

    // 0x180eccefd: mov r9, r15
    r9 = v4551;

    // 0x180eccf07: xor r9, r8
    r9 = v4785;

    // 0x180eccf0e: mov rcx, r9
    rcx = v4807;

    // 0x180eccf15: mov r10, r9
    r10 = v4807;

    // 0x180eccf4d: mov r10, r8
    r10 = v4898;

    // 0x180eccf5d: mov r9, r15
    r9 = v4551;

    // 0x180eccf60: xor r9, r8
    r9 = v4904;

    // 0x180eccf67: mov rcx, r9
    rcx = v4915;

    // 0x180eccf6e: mov rbx, r9
    rbx = v4915;

    // 0x180eccf90: add rdx, r11
    rdx = v4649;

    // 0x180eccf93: mov rax, rbx
    rax = v4973;

    // 0x180eccfaa: add r14, rdx
    r14 = v4991;

    // 0x180eccfb7: mov r9, qword ptr [rbp - 0x10]
    r9 = v3482;

    // 0x180eccfbb: mov rax, r9
    rax = v5033;

    // 0x180eccfc5: mov rcx, rax
    rcx = v5044;

    // 0x180eccfcc: mov rdx, rax
    rdx = v5044;

    // 0x180eccfe3: mov r10, r9
    r10 = v5033;

    // 0x180eccfed: mov rcx, r10
    rcx = v5091;

    // 0x180eccff4: mov rax, r10
    rax = v5091;

    // 0x180ecd015: mov rbx, r12
    rbx = v2796;

    // 0x180ecd039: imul r12, rcx
    r12 = v5172;

    // 0x180ecd05b: mov r15, r9
    r15 = v5033;

    // 0x180ecd065: mov rcx, r15
    rcx = v5228;

    // 0x180ecd06c: mov r8, r15
    r8 = v5228;

    // 0x180ecd0a4: mov rdi, r9
    rdi = v5033;

    // 0x180ecd0ae: mov rcx, rdi
    rcx = v5315;

    // 0x180ecd0b5: mov r8, rdi
    r8 = v5315;

    // 0x180ecd0dc: mov r8, rsi
    r8 = v5379;

    // 0x180ecd0ed: mov rdi, r9
    rdi = v5033;

    // 0x180ecd0f7: mov rcx, rdi
    rcx = v5398;

    // 0x180ecd0fe: mov r9, rdi
    r9 = v5398;

    // 0x180ecd105: shr r9, cl
    r9 = v5413;

    // 0x180ecd10e: mov r10, r8
    r10 = v5429;

    // 0x180ecd126: mov rdx, r9
    rdx = v5460;

    // 0x180ecd139: mov r9, qword ptr [rbp - 0x38]
    r9 = v3831;

    // 0x180ecd13d: mov rdi, r9
    rdi = v5498;

    // 0x180ecd140: xor rdi, rsi
    rdi = v5496;

    // 0x180ecd147: mov rcx, rdi
    rcx = v5509;

    // 0x180ecd14e: mov r8, rdi
    r8 = v5509;

    // 0x180ecd176: mov rsi, r9
    rsi = v5498;

    // 0x180ecd179: xor rsi, rdx
    rsi = v5559;

    // 0x180ecd180: mov rcx, rsi
    rcx = v5570;

    // 0x180ecd187: mov r15, rsi
    r15 = v5570;

    // 0x180ecd19e: mov r10, qword ptr [rbp - 0x50]
    r10 = v2931;

    // 0x180ecd1a5: lea rsi, [r12 + r11]
    rsi = v5193;

    // 0x180ecd1c0: imul rdi, rax
    rdi = v5637;

    // 0x180ecd1ea: mov rax, r9
    rax = v5498;

    // 0x180ecd1ed: xor rax, rdx
    rax = v5699;

    // 0x180ecd1f4: mov rcx, rax
    rcx = v5710;

    // 0x180ecd1fb: mov r15, rax
    r15 = v5710;

    // 0x180ecd22c: mov rdx, r9
    rdx = v5498;

    // 0x180ecd22f: xor rdx, r13
    rdx = v5773;

    // 0x180ecd236: mov rcx, rdx
    rcx = v5784;

    // 0x180ecd23d: mov r15, rdx
    r15 = v5784;

    // 0x180ecd279: mov rax, r9
    rax = v5498;

    // 0x180ecd27c: xor rax, r10
    rax = v5875;

    // 0x180ecd283: mov rcx, rax
    rcx = v5886;

    // 0x180ecd28a: mov r15, rax
    r15 = v5886;

    // 0x180ecd294: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3947;

    // 0x180ecd298: mov r9, qword ptr [rbp - 0x20]
    r9 = v4335;

    // 0x180ecd2b4: sub r15, r11
    r15 = v5958;

    // 0x180ecd2e7: mov r15, rdx
    r15 = v6020;

    // 0x180ecd2ea: add rcx, rax
    rcx = v6010;

    // 0x180ecd2ed: mov r8, rcx
    r8 = v6033;

    // 0x180ecd2f4: mov r9, qword ptr [rbp - 0x30]
    r9 = v4944;

    // 0x180ecd2f8: mov rax, r9
    rax = v6054;

    // 0x180ecd2fb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2974;

    // 0x180ecd314: add rdx, rcx
    rdx = v6058;

    // 0x180ecd317: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3482;

    // 0x180ecd31b: sub rdi, rcx
    rdi = t4;

    // 0x180ecd32c: mov r13, qword ptr [rbp - 0x98]
    r13 = v5180;

    // 0x180ecd333: or r13, qword ptr [rbp - 0x68]
    r13 = v6094;

    // 0x180ecd337: add rdi, rsi
    rdi = v6080;

    // 0x180ecd33a: imul rdi, r13
    rdi = v6103;

    // 0x180ecd33e: add rdx, rdi
    rdx = t5;

    // 0x180ecd341: sub rsi, rdi
    rsi = t6;

    // 0x180ecd344: mov rax, r15
    rax = v6031;

    // 0x180ecd347: mov r14, qword ptr [rbp - 0x48]
    r14 = v5645;

    // 0x180ecd34b: or rax, r14
    rax = v6133;

    // 0x180ecd352: imul rsi, rax
    rsi = v6123;

    // 0x180ecd356: add rsi, rdx
    rsi = t7;

    // 0x180ecd359: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2794;

    // 0x180ecd369: mov rsi, r9
    rsi = v6054;

    // 0x180ecd36c: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2987;

    // 0x180ecd393: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3645;

    // 0x180ecd397: mov r9, rcx
    r9 = v6209;

    // 0x180ecd3aa: mov r11, qword ptr [rbp - 0x60]
    r11 = v3740;

    // 0x180ecd3ae: mov rsi, r11
    rsi = v6230;

    // 0x180ecd3b1: sub rsi, rcx
    rsi = v6232;

    // 0x180ecd3b7: add rax, r8
    rax = v6191;

    // 0x180ecd3c4: imul r10, r8
    r10 = t8;

    // 0x180ecd3c8: add r10, rdx
    r10 = v6259;

    // 0x180ecd3cb: imul r10, r13
    r10 = v6263;

    // 0x180ecd3cf: add rax, r10
    rax = t9;

    // 0x180ecd3d2: mov rdi, r11
    rdi = v6230;

    // 0x180ecd3d9: mov r11, rcx
    r11 = v6209;

    // 0x180ecd3f0: sub rdx, r10
    rdx = t10;

    // 0x180ecd3f3: mov r9, rdx
    r9 = v6341;

    // 0x180ecd3f6: sub r9, r8
    r9 = t11;

    // 0x180ecd3fd: add rdi, rsi
    rdi = v6242;

    // 0x180ecd400: add rdi, r9
    rdi = v6351;

    // 0x180ecd403: imul rdi, r14
    rdi = v6374;

    // 0x180ecd407: add rax, rdi
    rax = t12;

    // 0x180ecd40a: sub rdx, rdi
    rdx = t13;

    // 0x180ecd40d: mov rbx, r15
    rbx = v6031;

    // 0x180ecd414: add rdx, rax
    rdx = v6386;

    // 0x180ecd426: mov rax, qword ptr [rbp - 0x28]
    rax = v3013;

    // 0x180ecd42a: imul rsi, rax
    rsi = t14;

    // 0x180ecd42e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3026;

    // 0x180ecd435: sub rax, rcx
    rax = t15;

    // 0x180ecd438: mov r8, qword ptr [rbp - 0x30]
    r8 = v4944;

    // 0x180ecd43c: mov rdi, r8
    rdi = v6445;

    // 0x180ecd43f: or rdi, qword ptr [rbp - 0x70]
    rdi = v4613;

    // 0x180ecd447: imul rdi, rax
    rdi = v6437;

    // 0x180ecd44b: lea r9, [rdi + rcx]
    r9 = t16;

    // 0x180ecd44f: sub rsi, r9
    rsi = t17;

    // 0x180ecd452: imul rsi, r13
    rsi = v6473;

    // 0x180ecd456: mov r10, qword ptr [rbp - 0x38]
    r10 = v3831;

    // 0x180ecd45a: sub r10, r9
    r10 = t18;

    // 0x180ecd45d: add r9, rsi
    r9 = t19;

    // 0x180ecd460: sub r10, rsi
    r10 = t20;

    // 0x180ecd463: add rsi, rdi
    rsi = t21;

    // 0x180ecd466: sub rax, rsi
    rax = t22;

    // 0x180ecd469: imul r10, r14
    r10 = v6503;

    // 0x180ecd46d: add r9, r10
    r9 = t23;

    // 0x180ecd470: sub rax, r10
    rax = t24;

    // 0x180ecd477: add rax, r9
    rax = v6531;

    // 0x180ecd47f: mov rsi, r13
    rsi = v6096;

    // 0x180ecd482: imul rsi, rcx
    rsi = v6435;

    // 0x180ecd490: imul rax, rsi
    rax = t25;

    // 0x180ecd494: add rax, rcx
    rax = t26;

    // 0x180ecd497: mov r15, r8
    r15 = v6445;

    // 0x180ecd49a: mov r10, qword ptr [rbp - 0x130]
    r10 = v3091;

    // 0x180ecd4b3: add rdi, r10
    rdi = v6592;

    // 0x180ecd4ba: sub r10, rcx
    r10 = t27;

    // 0x180ecd4c7: imul r11, rsi
    r11 = t28;

    // 0x180ecd4cb: add r10, r11
    r10 = t29;

    // 0x180ecd4ce: mov rdx, r14
    rdx = v6133;

    // 0x180ecd4d1: imul r10, r14
    r10 = v6643;

    // 0x180ecd4d5: add rax, r10
    rax = t30;

    // 0x180ecd4d8: sub r11, r10
    r11 = t31;

    // 0x180ecd4df: add r11, rax
    r11 = v6657;

    // 0x180ecd4ea: mov rax, r8
    rax = v6445;

    // 0x180ecd4ed: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3039;

    // 0x180ecd506: add rsi, rcx
    rsi = v6698;

    // 0x180ecd525: add r10, r11
    r10 = v6726;

    // 0x180ecd528: mov r14, r13
    r14 = v6096;

    // 0x180ecd52f: add rsi, r10
    rsi = v6740;

    // 0x180ecd532: sub r11, r10
    r11 = v6726;

    // 0x180ecd535: mov r13, qword ptr [rbp - 0x10]
    r13 = v6135;

    // 0x180ecd53d: add r11, rsi
    r11 = v6744;

    // 0x180ecd548: mov rax, qword ptr [rbp - 0xd0]
    rax = v4468;

    // 0x180ecd54f: or rax, rdx
    rax = v6651;

    // 0x180ecd559: or rax, qword ptr [rbp - 0xc8]
    rax = v6794;

    // 0x180ecd571: or rax, rbx
    rax = v6815;

    // 0x180ecd574: mov rcx, rax
    rcx = v6833;

    // 0x180ecd581: imul rax, rcx
    rax = v6842;

    // 0x180ecd592: imul rsi, qword ptr [rbp - 0x140]
    rsi = v3052;

    // 0x180ecd5a2: mov rax, r8
    rax = v6445;

    // 0x180ecd5a5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3065;

    // 0x180ecd5be: add rsi, rcx
    rsi = v6875;

    // 0x180ecd5c1: mov r11, qword ptr [rbp - 0x38]
    r11 = v3831;

    // 0x180ecd5c5: sub r11, rcx
    r11 = t32;

    // 0x180ecd5d6: add r11, r10
    r11 = v6897;

    // 0x180ecd5d9: imul r11, r14
    r11 = v6911;

    // 0x180ecd5dd: add rsi, r11
    rsi = t33;

    // 0x180ecd5e0: sub r10, r11
    r10 = t34;

    // 0x180ecd5e3: imul r10, r13
    r10 = v6931;

    // 0x180ecd5e7: add r10, rsi
    r10 = t35;

    // 0x180ecd5f2: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3078;

    // 0x180ecd5f9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5919;

    // 0x180ecd5fd: sub rcx, rdx
    rcx = v6962;

    // 0x180ecd603: mov r11b, byte ptr [rbp - 2]
    r11 = t36;

    // 0x180ecd610: or rax, rbx
    rax = v6402;

    // 0x180ecd617: add rax, rdx
    rax = v6964;

    // 0x180ecd633: mov r9, qword ptr [rbp - 0x28]
    r9 = v6449;

    // 0x180ecd637: mov rsi, r9
    rsi = v7034;

    // 0x180ecd63a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4280;

    // 0x180ecd641: imul rsi, rcx
    rsi = v7038;

    // 0x180ecd649: sub r10, rsi
    r10 = t37;

    // 0x180ecd64c: imul r10, r14
    r10 = v7046;

    // 0x180ecd650: sub rcx, rsi
    rcx = t38;

    // 0x180ecd653: sub rcx, r10
    rcx = t39;

    // 0x180ecd656: add rsi, rax
    rsi = t40;

    // 0x180ecd659: add rsi, r10
    rsi = t41;

    // 0x180ecd65c: mov rdx, r13
    rdx = v6760;

    // 0x180ecd65f: imul rcx, r13
    rcx = v7066;

    // 0x180ecd663: add rsi, rcx
    rsi = t42;

    // 0x180ecd66e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4299;

    // 0x180ecd675: imul r9, rcx
    r9 = v7115;

    // 0x180ecd679: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4261;

    // 0x180ecd680: mov r13, qword ptr [rbp - 0x58]
    r13 = v3645;

    // 0x180ecd684: add rsi, r13
    rsi = v7121;

    // 0x180ecd690: imul rsi, r14
    rsi = v7133;

    // 0x180ecd69a: imul rcx, rdx
    rcx = v7161;

    // 0x180ecd69e: add r9, rcx
    r9 = v7177;

    // 0x180ecd6b7: mov rcx, qword ptr [rbp - 0x78]
    rcx = t43;

    // 0x180ecd6bb: add rcx, rax
    rcx = v7206;

    // 0x180ecd6be: imul rcx, r14
    rcx = v7208;

    // 0x180ecd6c2: mov r15, r14
    r15 = v6738;

    // 0x180ecd6c5: add rdi, rcx
    rdi = t44;

    // 0x180ecd6c8: sub rax, rcx
    rax = t45;

    // 0x180ecd6cb: mov r9, rdx
    r9 = v7090;

    // 0x180ecd6ce: imul rax, rdx
    rax = v7230;

    // 0x180ecd6d2: add rax, rdi
    rax = t46;

    // 0x180ecd6dd: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3104;

    // 0x180ecd6f6: add rdx, rcx
    rdx = v7263;

    // 0x180ecd6f9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3740;

    // 0x180ecd6fd: sub rsi, rcx
    rsi = t47;

    // 0x180ecd70e: add rsi, rdi
    rsi = v7285;

    // 0x180ecd711: imul rsi, r14
    rsi = v7299;

    // 0x180ecd715: add rdx, rsi
    rdx = t48;

    // 0x180ecd718: sub rdi, rsi
    rdi = t49;

    // 0x180ecd71b: imul rdi, r9
    rdi = v7319;

    // 0x180ecd71f: add rdi, rdx
    rdi = t50;

    // 0x180ecd72c: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3130;

    // 0x180ecd73b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3117;

    // 0x180ecd74b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2931;

    // 0x180ecd755: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5686;

    // 0x180ecd775: mov ebx, r11d
    rbx = t51;

    // 0x180ecd778: or bl, al
    rbx = t52;

    // 0x180ecd77a: and bl, r8b
    rbx = t53;

    // 0x180ecd77f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v2796;

    // 0x180ecd78c: or rax, rsi
    rax = v7444;

    // 0x180ecd78f: or rax, r14
    rax = v7453;

    // 0x180ecd792: imul rcx, rax
    rcx = v7357;

    // 0x180ecd796: mul rdx
    rax = v7345;

    // 0x180ecd799: or rdx, rcx
    rdx = v7467;

    // 0x180ecd7aa: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3237;

    // 0x180ecd7cc: seta dil
    rdi = t54;

    // 0x180ecd7e3: mov eax, edi
    rax = t55;

    // 0x180ecd7e5: sub al, r9b
    rax = t56;

    // 0x180ecd7e8: mov ebx, eax
    rbx = t57;

    // 0x180ecd7ea: shl al, 3
    rax = t56;

    // 0x180ecd7ed: or al, r10b
    rax = t56;

    // 0x180ecd7f0: and bl, 7
    rbx = t58;

    // 0x180ecd801: add dil, r10b
    rdi = t59;

    // 0x180ecd804: and dil, 7
    rdi = t60;

    // 0x180ecd80b: seta bl
    rbx = t58;

    // 0x180ecd833: and al, 0x3f
    rax = t56;

    // 0x180ecd835: or al, dl
    rax = t56;

    // 0x180ecd83d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4551;

    // 0x180ecd844: sub rcx, rdx
    rcx = v7760;

    // 0x180ecd84a: add rcx, rax
    rcx = v7769;

    // 0x180ecd84d: imul rcx, r15
    rcx = v7779;

    // 0x180ecd851: mov rax, r13
    rax = v7123;

    // 0x180ecd854: sub rax, rdx
    rax = v7791;

    // 0x180ecd85a: imul rax, qword ptr [rbp - 0x48]
    rax = v7801;

    // 0x180ecd862: add rdx, rax
    rdx = v7813;

    // 0x180ecd870: add rax, rdx
    rax = v7821;

    // 0x180ecd87b: mov rax, qword ptr [rbp - 0x180]
    rax = v3145;

    // 0x180ecd882: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3418;

    // 0x180ecd889: sub rax, rcx
    rax = t61;

    // 0x180ecd88c: mov r13, qword ptr [rbp - 0x10]
    r13 = v6135;

    // 0x180ecd890: or rsi, r13
    rsi = v7872;

    // 0x180ecd893: imul rsi, rax
    rsi = v7864;

    // 0x180ecd897: add rsi, rcx
    rsi = t62;

    // 0x180ecd8af: mov r11, qword ptr [rbp - 0x188]
    r11 = v3000;

    // 0x180ecd8b6: mov rax, r11
    rax = v7913;

    // 0x180ecd8bc: mov rsi, rax
    rsi = v7917;

    // 0x180ecd8c2: mov r10, qword ptr [rbp - 0x88]
    r10 = v2895;

    // 0x180ecd8da: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4613;

    // 0x180ecd8de: imul rdx, rbx
    rdx = v7941;

    // 0x180ecd8fc: add rsi, qword ptr [rbp - 0x18]
    rsi = v7981;

    // 0x180ecd900: mov r14, qword ptr [rbp - 0x30]
    r14 = v4944;

    // 0x180ecd908: sub rsi, r9
    rsi = v7989;

    // 0x180ecd91e: add rcx, r9
    rcx = v8029;

    // 0x180ecd92e: imul rdi, r15
    rdi = v8013;

    // 0x180ecd950: mov r8, qword ptr [rbp - 0x128]
    r8 = v4449;

    // 0x180ecd957: sub rax, r8
    rax = v8095;

    // 0x180ecd96b: imul rcx, r15
    rcx = v8115;

    // 0x180ecd96f: add r8, rax
    r8 = v8123;

    // 0x180ecd9ab: add rax, rdx
    rax = v8182;

    // 0x180ecd9c0: imul rax, rbx
    rax = v8209;

    // 0x180ecd9d5: imul rsi, rbx
    rsi = v8217;

    // 0x180ecd9ea: sub rsi, rcx
    rsi = v8225;

    // 0x180ecd9fa: imul rdx, r15
    rdx = v8253;

    // 0x180ecda01: mov r8, rsi
    r8 = v8265;

    // 0x180ecda11: imul rsi, r13
    rsi = v8277;

    // 0x180ecda18: add rax, rcx
    rax = v8289;

    // 0x180ecda39: pop rbp
    rbp = v2057;

    // 0x1804027dc: mov rsp, r12
    rsp = v6165;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6157;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6408;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6551;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6677;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6766;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6858;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6943;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7005;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7096;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7181;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7244;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7331;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7841;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7885;

    // 0x18006d4e4: mov r14, r8
    r14 = v8371;

    // 0x18006d4e7: mov r12, rdx
    r12 = v8381;

    // 0x18006d4ea: mov rbx, rcx
    rbx = v8379;

    // 0x18006d4f7: mov rdi, r9
    rdi = v8393;

    // 0x18006d4fe: mov r8, rdi
    r8 = v8557;

    // 0x18006d505: mov rcx, rdi
    rcx = v8557;

    // 0x18006d728: pop rbx
    rbx = v8399;

    // 0x18006d729: pop rbp
    rbp = v8421;

    // 0x18006d72a: pop rdi
    rdi = v8365;

    // 0x18006d72b: pop rsi
    rsi = v8407;

    // 0x18006d72c: pop r12
    r12 = v8401;

    // 0x18006d72e: pop r13
    r13 = v8411;

    // 0x18006d730: pop r14
    r14 = v8391;

    // 0x18006d732: pop r15
    r15 = v8387;

    // 0x180390143: pop rax
    rax = v8419;

    // 0x18039025e: pop rbx
    rbx = v8603;

    // 0x18039025f: pop rax
    rax = v8692;

    // 0x1803901b4: pop rax
    rax = v8819;

    // 0x180d09e2c: mov rax, qword ptr [r12]
    rax = v9246;

    // 0x1808f516d: mov rbp, rsp
    rbp = v9378;

    // 0x1808f5177: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v8967;

    // 0x1808f517f: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v9339;

    // 0x1808f519e: mov rdx, r15
    rdx = v9415;

    // 0x1808f51be: setb sil
    rsi = t63;

    // 0x1808f51ee: mov rdx, qword ptr [r12]
    rdx = v9279;

    // 0x1808f521f: add r8, rax
    r8 = v9569;

    // 0x1808f5222: mov r13, qword ptr [r12 + 8]
    r13 = v8609;

    // 0x1808f522e: movups xmm0, xmmword ptr [r12 + 0x150]
    zmm0 = 0x0;

    // 0x1808f5237: mov rax, qword ptr [r12 + 0x38]
    rax = v8579;

    // 0x1808f5243: mov rax, qword ptr [r12 + 0x50]
    rax = v8803;

    // 0x1808f524f: mov rax, qword ptr [r12 + 0x78]
    rax = v8572;

    // 0x1808f5258: mov rax, qword ptr [r12 + 0x80]
    rax = v8553;

    // 0x1808f5267: mov rax, qword ptr [r12 + 0x88]
    rax = v8383;

    // 0x1808f5276: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v8624;

    // 0x1808f5285: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v8621;

    // 0x1808f5294: mov rax, qword ptr [r12 + 0xc8]
    rax = v8393;

    // 0x1808f52a3: mov rax, qword ptr [r12 + 0xf0]
    rax = v8816;

    // 0x1808f52b2: mov rax, qword ptr [r12 + 0xf8]
    rax = v8615;

    // 0x1808f52c1: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8612;

    // 0x1808f52cd: mov rdi, qword ptr [r12 + 0x138]
    rdi = v8618;

    // 0x1808f52d5: mov r10, qword ptr [r12 + 0x170]
    r10 = v8980;

    // 0x1808f52eb: mov r10, qword ptr [r12 + 0x178]
    r10 = v8606;

    // 0x1808f52f7: mov r10, qword ptr [r12 + 0x190]
    r10 = v8425;

    // 0x1808f5306: mov r10, qword ptr [r12 + 0x198]
    r10 = v9298;

    // 0x1808f5315: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v9311;

    // 0x1808f5324: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v9324;

    // 0x1808f5355: mov r10, r15
    r10 = v9415;

    // 0x1808f536f: add r8, r11
    r8 = v9882;

    // 0x1808f53a9: mov r9, r15
    r9 = v9415;

    // 0x1808f53bc: or sil, r10b
    rsi = t63;

    // 0x1808f53c3: imul r11, r12
    r11 = v9950;

    // 0x1808f53e8: mov r8, r15
    r8 = v9415;

    // 0x1808f53fb: imul r9, r12
    r9 = v10021;

    // 0x1808f5420: mov r8, r15
    r8 = v9415;

    // 0x1808f5433: imul r9, r12
    r9 = v10083;

    // 0x1808f5458: mov rdi, r15
    rdi = v9415;

    // 0x1808f546b: imul r8, r12
    r8 = v10145;

    // 0x1808f5490: mov rdi, r15
    rdi = v9415;

    // 0x1808f54a3: imul r8, r12
    r8 = v10207;

    // 0x1808f54b7: mov rax, qword ptr [rbp - 0x20]
    rax = v9730;

    // 0x1808f54cc: mov rsi, r15
    rsi = v9415;

    // 0x1808f54df: imul rdi, r12
    rdi = v10271;

    // 0x1808f5504: mov rdx, r15
    rdx = v9415;

    // 0x1808f5517: imul rsi, r12
    rsi = v10333;

    // 0x1808f552e: mov rsi, r15
    rsi = v9415;

    // 0x1808f5541: imul rdi, r12
    rdi = v10382;

    // 0x1808f555c: mov rdi, r15
    rdi = v9415;

    // 0x1808f556f: imul r9, r12
    r9 = v10442;

    // 0x1808f558d: mov r11, r15
    r11 = v9415;

    // 0x1808f55a0: mov rcx, rax
    rcx = v10502;

    // 0x1808f55b0: mov rsi, rbx
    rsi = v9400;

    // 0x1808f55ec: mov r13, qword ptr [rbp - 0xf0]
    r13 = v9613;

    // 0x1808f560d: imul rdi, r12
    rdi = v10615;

    // 0x1808f562b: mov rdi, r15
    rdi = v9415;

    // 0x1808f562e: mov r10, r15
    r10 = v9415;

    // 0x1808f5641: imul rbx, r12
    rbx = v10677;

    // 0x1808f5648: mov r11, rsi
    r11 = v10522;

    // 0x1808f565c: mov r9, qword ptr [rbp - 0x58]
    r9 = v9626;

    // 0x1808f5663: add rbx, rbx
    rbx = v10722;

    // 0x1808f5670: lea rdi, [r9 + r14]
    rdi = v10737;

    // 0x1808f5674: mov r13, rdi
    r13 = v10739;

    // 0x1808f5677: sub rdi, rbx
    rdi = v10739;

    // 0x1808f567a: imul rcx, r12
    rcx = v10510;

    // 0x1808f568c: mov rsi, r9
    rsi = v10720;

    // 0x1808f5699: mov rcx, r9
    rcx = v10720;

    // 0x1808f56a4: mov r15, r9
    r15 = v10720;

    // 0x1808f56de: mov r14, qword ptr [rbp - 0x50]
    r14 = v9402;

    // 0x1808f56e5: mov rdi, r10
    rdi = v10665;

    // 0x1808f56f8: imul rbx, r12
    rbx = v10930;

    // 0x1808f56ff: mov rcx, r11
    rcx = v10697;

    // 0x1808f5713: mov rbx, r9
    rbx = v10720;

    // 0x1808f5719: add rbx, rbx
    rbx = v10975;

    // 0x1808f571c: add rdi, r9
    rdi = v10971;

    // 0x1808f571f: mov rdx, r9
    rdx = v10720;

    // 0x1808f5722: mov r13, rdi
    r13 = v10990;

    // 0x1808f5725: sub rdi, rbx
    rdi = v10990;

    // 0x1808f5753: mov r11, qword ptr [rbp - 0x10]
    r11 = v9769;

    // 0x1808f5760: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10797;

    // 0x1808f578c: mov rax, r10
    rax = v10665;

    // 0x1808f578f: mov r11, r10
    r11 = v10665;

    // 0x1808f57a2: imul rdi, r12
    rdi = v11158;

    // 0x1808f57a6: mov r10, rcx
    r10 = v10950;

    // 0x1808f57c0: mov rdi, rdx
    rdi = v10998;

    // 0x1808f57c6: add rdi, rdi
    rdi = v11203;

    // 0x1808f57c9: lea r8, [rdx + r13]
    r8 = v11199;

    // 0x1808f57cd: mov r9, r8
    r9 = v11218;

    // 0x1808f57d0: sub r8, rdi
    r8 = v11218;

    // 0x1808f5828: mov rax, r11
    rax = v11146;

    // 0x1808f583b: imul rdi, r12
    rdi = v11370;

    // 0x1808f585d: mov rax, rdx
    rax = v10998;

    // 0x1808f5863: add rax, rax
    rax = v11424;

    // 0x1808f5870: lea r8, [rdx + rdi]
    r8 = v11439;

    // 0x1808f5888: mov r8, rdi
    r8 = v11456;

    // 0x1808f588b: sub rdi, rax
    rdi = v11456;

    // 0x1808f58c6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9704;

    // 0x1808f58cd: mov r8, qword ptr [rbp - 0x48]
    r8 = v10402;

    // 0x1808f5909: imul rax, r12
    rax = v11618;

    // 0x1808f5910: mov rsi, rcx
    rsi = v11630;

    // 0x1808f591d: mov r9, qword ptr [rbp - 0x10]
    r9 = v9769;

    // 0x1808f5921: mov rdi, r9
    rdi = v11642;

    // 0x1808f5924: xor rdi, rdx
    rdi = t64;

    // 0x1808f5927: imul rdi, rdx
    rdi = t65;

    // 0x1808f592b: mov rcx, rdi
    rcx = v11653;

    // 0x1808f592e: shr rcx, 0x3c
    rcx = t66;

    // 0x1808f5932: mov r8, rdi
    r8 = v11653;

    // 0x1808f5935: shr r8, 0x20
    r8 = t67;

    // 0x1808f5939: shr r8, cl
    r8 = t68;

    // 0x1808f5946: xor r8, rdi
    r8 = t69;

    // 0x1808f5949: imul r8, rdx
    r8 = t70;

    // 0x1808f5957: mov rdx, r9
    rdx = v11642;

    // 0x1808f595a: mov rsi, r9
    rsi = v11642;

    // 0x1808f595d: xor rdx, rax
    rdx = t71;

    // 0x1808f5960: imul rdx, rax
    rdx = t72;

    // 0x1808f5964: mov rcx, rdx
    rcx = v11725;

    // 0x1808f5967: shr rcx, 0x3c
    rcx = t73;

    // 0x1808f596b: mov rdi, rdx
    rdi = v11725;

    // 0x1808f596e: shr rdi, 0x20
    rdi = t74;

    // 0x1808f5972: shr rdi, cl
    rdi = t75;

    // 0x1808f5975: xor rdi, rdx
    rdi = t76;

    // 0x1808f5978: imul rdi, rax
    rdi = t77;

    // 0x1808f597c: xor r8, rdi
    r8 = t78;

    // 0x1808f5989: add rdx, r8
    rdx = t79;

    // 0x1808f5996: xor r9, rax
    r9 = t80;

    // 0x1808f5999: imul r9, rax
    r9 = t81;

    // 0x1808f599d: mov rcx, r9
    rcx = v11791;

    // 0x1808f59a0: shr rcx, 0x3c
    rcx = t82;

    // 0x1808f59a4: mov r8, r9
    r8 = v11791;

    // 0x1808f59a7: shr r8, 0x20
    r8 = t83;

    // 0x1808f59ab: shr r8, cl
    r8 = t84;

    // 0x1808f59ae: xor r8, r9
    r8 = t85;

    // 0x1808f59b1: imul r8, rax
    r8 = t86;

    // 0x1808f59b5: xor r8, rdi
    r8 = t87;

    // 0x1808f59c2: mov r9, rsi
    r9 = v11716;

    // 0x1808f59c5: xor r9, rax
    r9 = t88;

    // 0x1808f59c8: imul r9, rax
    r9 = t89;

    // 0x1808f59cc: mov rcx, r9
    rcx = v11849;

    // 0x1808f59cf: shr rcx, 0x3c
    rcx = t90;

    // 0x1808f59d3: mov r10, r9
    r10 = v11849;

    // 0x1808f59d6: shr r10, 0x20
    r10 = t91;

    // 0x1808f59da: shr r10, cl
    r10 = t92;

    // 0x1808f59e7: xor rcx, r8
    rcx = t93;

    // 0x1808f59ea: xor r10, r9
    r10 = t94;

    // 0x1808f59ed: imul r10, rax
    r10 = t95;

    // 0x1808f59f1: xor r10, rdi
    r10 = t96;

    // 0x1808f59fe: xor rax, r10
    rax = t97;

    // 0x1808f5a04: or rax, rcx
    rax = t98;

    // 0x1808f5a07: sete r8b
    r8 = t99;

    // 0x1808f5a15: xor rsi, rax
    rsi = t100;

    // 0x1808f5a18: imul rsi, rax
    rsi = t101;

    // 0x1808f5a1c: mov rcx, rsi
    rcx = v11939;

    // 0x1808f5a1f: shr rcx, 0x3c
    rcx = t102;

    // 0x1808f5a23: mov r9, rsi
    r9 = v11939;

    // 0x1808f5a26: shr r9, 0x20
    r9 = t103;

    // 0x1808f5a2a: shr r9, cl
    r9 = t104;

    // 0x1808f5a2d: xor r9, rsi
    r9 = t105;

    // 0x1808f5a30: imul r9, rax
    r9 = t106;

    // 0x1808f5a34: xor r9, rdi
    r9 = t107;

    // 0x1808f5a46: sete cl
    rcx = t108;

    // 0x1808f5a49: and ecx, r8d
    rcx = t109;

    // 0x1808f5a4c: imul rcx, rdx
    rcx = t110;

    // 0x1808f5a68: sub r13, rcx
    r13 = t111;

    // 0x1808f5a6b: imul r13, rax
    r13 = v12041;

    // 0x1808f5a6f: add r13, rcx
    r13 = t112;

    // 0x1808f5a7c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9836;

    // 0x1808f5a83: mov r10, rdi
    r10 = v12063;

    // 0x1808f5a86: xor r10, rdx
    r10 = v12061;

    // 0x1808f5a8d: mov rcx, r10
    rcx = v12074;

    // 0x1808f5a94: mov r8, r10
    r8 = v12074;

    // 0x1808f5aa8: mov r15, rdi
    r15 = v12063;

    // 0x1808f5aab: xor r15, r9
    r15 = v12103;

    // 0x1808f5ab2: mov rcx, r15
    rcx = v12114;

    // 0x1808f5ab9: mov rax, r15
    rax = v12114;

    // 0x1808f5adb: sub rcx, r13
    rcx = t113;

    // 0x1808f5b05: mov r9, rdi
    r9 = v12063;

    // 0x1808f5b08: xor r9, r8
    r9 = v12222;

    // 0x1808f5b0f: mov rcx, r9
    rcx = v12233;

    // 0x1808f5b16: mov r10, r9
    r10 = v12233;

    // 0x1808f5b2a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10462;

    // 0x1808f5b35: mov r11, qword ptr [rbp - 0x88]
    r11 = v10524;

    // 0x1808f5b3c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10554;

    // 0x1808f5b40: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10751;

    // 0x1808f5b69: mov r9, rdi
    r9 = v12063;

    // 0x1808f5b6c: xor r9, r8
    r9 = v12329;

    // 0x1808f5b73: mov rcx, r9
    rcx = v12340;

    // 0x1808f5b7a: mov r10, r9
    r10 = v12340;

    // 0x1808f5bb7: mov r8, qword ptr [rbp - 0x70]
    r8 = v9900;

    // 0x1808f5bcf: mov r9, r8
    r9 = v12477;

    // 0x1808f5be5: mov rcx, r9
    rcx = v12484;

    // 0x1808f5c0c: mov rdx, rcx
    rdx = v12563;

    // 0x1808f5c0f: mov r10, rcx
    r10 = v12563;

    // 0x1808f5c12: xor rdx, r8
    rdx = v12570;

    // 0x1808f5c19: mov rcx, rdx
    rcx = v12583;

    // 0x1808f5c20: mov rsi, rdx
    rsi = v12583;

    // 0x1808f5c37: mov r15, r10
    r15 = v12574;

    // 0x1808f5c3a: xor r15, r9
    r15 = v12619;

    // 0x1808f5c41: mov rcx, r15
    rcx = v12630;

    // 0x1808f5c48: mov rdx, r15
    rdx = v12630;

    // 0x1808f5c4f: shr rdx, cl
    rdx = v12645;

    // 0x1808f5c89: mov r8, r10
    r8 = v12574;

    // 0x1808f5c8c: xor r8, rsi
    r8 = v12704;

    // 0x1808f5c93: mov rcx, r8
    rcx = v12715;

    // 0x1808f5c9a: mov r9, r8
    r9 = v12715;

    // 0x1808f5ca1: shr r9, cl
    r9 = v12730;

    // 0x1808f5cae: mov r15, qword ptr [rbp - 0x98]
    r15 = v10635;

    // 0x1808f5ce5: mov r8, r10
    r8 = v12574;

    // 0x1808f5ce8: xor r8, rsi
    r8 = v12793;

    // 0x1808f5cef: mov rcx, r8
    rcx = v12804;

    // 0x1808f5cf6: mov r9, r8
    r9 = v12804;

    // 0x1808f5dd2: mov r10, rsi
    r10 = v13117;

    // 0x1808f5e20: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10699;

    // 0x1808f5e24: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10889;

    // 0x1808f5e53: mov r9, qword ptr [rbp - 0x58]
    r9 = v9626;

    // 0x1808f5e57: mov rdx, r9
    rdx = v13305;

    // 0x1808f5e5a: xor rdx, rax
    rdx = v13303;

    // 0x1808f5e61: mov rcx, rdx
    rcx = v13316;

    // 0x1808f5e68: mov r8, rdx
    r8 = v13316;

    // 0x1808f5e78: mov rdi, qword ptr [rbp - 0x18]
    rdi = v12167;

    // 0x1808f5e8e: sub r14, r13
    r14 = t114;

    // 0x1808f5e91: sub r14, rdi
    r14 = v13382;

    // 0x1808f5ea5: mov r11, r9
    r11 = v13305;

    // 0x1808f5ea8: xor r11, rax
    r11 = v13409;

    // 0x1808f5eaf: mov rcx, r11
    rcx = v13420;

    // 0x1808f5eb6: mov rdx, r11
    rdx = v13420;

    // 0x1808f5ee1: mov r15, r9
    r15 = v13305;

    // 0x1808f5ee4: xor r15, r11
    r15 = v13476;

    // 0x1808f5eeb: mov rcx, r15
    rcx = v13487;

    // 0x1808f5ef2: mov r8, r15
    r8 = v13487;

    // 0x1808f5f10: mov rax, r9
    rax = v13305;

    // 0x1808f5f13: mov r10, r9
    r10 = v13305;

    // 0x1808f5f16: xor rax, r11
    rax = v13534;

    // 0x1808f5f1d: mov rcx, rax
    rcx = v13547;

    // 0x1808f5f24: mov r15, rax
    r15 = v13547;

    // 0x1808f5f55: mov r12, qword ptr [rbp - 0x50]
    r12 = v9402;

    // 0x1808f5f5c: mov r9, qword ptr [rbp - 0x60]
    r9 = v9472;

    // 0x1808f5f6b: mov r8, r14
    r8 = v13390;

    // 0x1808f5f85: mov r11, r10
    r11 = v13538;

    // 0x1808f5f88: xor r11, rax
    r11 = v13667;

    // 0x1808f5f8f: mov rcx, r11
    rcx = v13678;

    // 0x1808f5f96: mov r15, r11
    r15 = v13678;

    // 0x1808f5faa: mov r10, qword ptr [rbp - 0x40]
    r10 = v10952;

    // 0x1808f5fae: mov rbx, qword ptr [rbp - 0x108]
    rbx = v11117;

    // 0x1808f5fd1: mov rax, r15
    rax = v13753;

    // 0x1808f5fd4: sub rax, r13
    rax = t115;

    // 0x1808f5fd7: sub rax, rdi
    rax = v13773;

    // 0x1808f5fda: sub rax, r8
    rax = v13781;

    // 0x1808f5fe7: add rdi, rax
    rdi = t116;

    // 0x1808f5ff4: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9782;

    // 0x1808f5ffb: mov rax, r9
    rax = v13809;

    // 0x1808f5ffe: xor rax, rbx
    rax = v13807;

    // 0x1808f6005: mov rcx, rax
    rcx = v13820;

    // 0x1808f600c: mov r11, rax
    r11 = v13820;

    // 0x1808f6023: mov r15, r9
    r15 = v13809;

    // 0x1808f6026: xor r15, rsi
    r15 = v13856;

    // 0x1808f602d: mov rcx, r15
    rcx = v13867;

    // 0x1808f6034: mov rax, r15
    rax = v13867;

    // 0x1808f6056: mov rbx, r9
    rbx = v13809;

    // 0x1808f6059: mov r10, r9
    r10 = v13809;

    // 0x1808f605c: xor rbx, rsi
    rbx = v13918;

    // 0x1808f6063: mov rcx, rbx
    rcx = v13931;

    // 0x1808f606a: mov r15, rbx
    r15 = v13931;

    // 0x1808f60aa: sub r14, r8
    r14 = v13390;

    // 0x1808f60ad: sub r14, rdi
    r14 = v14011;

    // 0x1808f60cc: mov rbx, r10
    rbx = v13922;

    // 0x1808f60cf: mov rdx, r10
    rdx = v13922;

    // 0x1808f60d2: xor rbx, rsi
    rbx = v14053;

    // 0x1808f60d9: mov rcx, rbx
    rcx = v14066;

    // 0x1808f60e0: mov r15, rbx
    r15 = v14066;

    // 0x1808f60f4: mov r12, qword ptr [rbp - 0x140]
    r12 = v11180;

    // 0x1808f60fb: mov r10, qword ptr [rbp - 0x130]
    r10 = v11331;

    // 0x1808f612f: mov r11, rsi
    r11 = v14153;

    // 0x1808f613c: xor rdx, rsi
    rdx = v14162;

    // 0x1808f6143: mov rcx, rdx
    rcx = v14171;

    // 0x1808f614a: mov r9, rdx
    r9 = v14171;

    // 0x1808f6165: mov rax, r9
    rax = v14211;

    // 0x1808f6168: sub rax, r13
    rax = t117;

    // 0x1808f616b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13365;

    // 0x1808f616f: sub rax, rdx
    rax = v14231;

    // 0x1808f6172: sub rax, r8
    rax = v14241;

    // 0x1808f6175: sub rax, rdi
    rax = v14249;

    // 0x1808f6178: sub rax, r14
    rax = v14257;

    // 0x1808f6185: add rcx, rax
    rcx = t118;

    // 0x1808f6188: add r13, qword ptr [rbp - 0xf8]
    r13 = t119;

    // 0x1808f618f: add r13, rdx
    r13 = v14283;

    // 0x1808f6192: add r13, r8
    r13 = v14291;

    // 0x1808f6195: add r13, rdi
    r13 = v14299;

    // 0x1808f6198: add r13, r14
    r13 = v14307;

    // 0x1808f61a5: add rax, r13
    rax = t120;

    // 0x1808f61b0: add rax, rcx
    rax = v14325;

    // 0x1808f61c1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9626;

    // 0x1808f61c5: mov rcx, rbx
    rcx = v14369;

    // 0x1808f61cb: add rcx, rcx
    rcx = v14373;

    // 0x1808f61ce: add rax, rbx
    rax = v14367;

    // 0x1808f61d1: mov rdx, rax
    rdx = v14388;

    // 0x1808f61d4: sub rax, rcx
    rax = v14388;

    // 0x1808f61e4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10817;

    // 0x1808f6207: mov r8, qword ptr [rbp - 0x148]
    r8 = v11401;

    // 0x1808f620e: mov r9, qword ptr [rbp - 0x138]
    r9 = v11581;

    // 0x1808f621f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10797;

    // 0x1808f6251: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9585;

    // 0x1808f6258: sub rax, rcx
    rax = t121;

    // 0x1808f625b: mov r14, qword ptr [rbp - 0x30]
    r14 = v13632;

    // 0x1808f6263: sub r9, rcx
    r9 = t122;

    // 0x1808f6266: sub r9, rax
    r9 = v14548;

    // 0x1808f6269: mov r12, qword ptr [rbp - 0x60]
    r12 = v13724;

    // 0x1808f6271: add r9, rax
    r9 = v14544;

    // 0x1808f6274: add rcx, r9
    rcx = v14532;

    // 0x1808f6277: mov rax, r11
    rax = v14160;

    // 0x1808f627a: mov r11, qword ptr [rbp - 0x40]
    r11 = v14027;

    // 0x1808f627e: or rax, r11
    rax = v14588;

    // 0x1808f628f: add r9, rcx
    r9 = v14578;

    // 0x1808f6297: mov rcx, qword ptr [rbp - 0x118]
    rcx = v13083;

    // 0x1808f62a0: mov r13, qword ptr [rbp - 0x110]
    r13 = v13117;

    // 0x1808f62c2: mov rsi, rdi
    rsi = v14686;

    // 0x1808f62c9: or r13, rsi
    r13 = v14641;

    // 0x1808f630c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v11682;

    // 0x1808f6337: or r8, rsi
    r8 = v14842;

    // 0x1808f6348: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9600;

    // 0x1808f634f: sub rax, rcx
    rax = v14865;

    // 0x1808f6352: imul rax, qword ptr [rbp - 0x10]
    rax = v14871;

    // 0x1808f6357: sub r8, rcx
    r8 = v14856;

    // 0x1808f635d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13345;

    // 0x1808f6365: add r8, rax
    r8 = v14879;

    // 0x1808f6368: add rcx, r8
    rcx = v14905;

    // 0x1808f636b: mov r13, r14
    r13 = v14542;

    // 0x1808f636e: or r13, r11
    r13 = v14588;

    // 0x1808f6371: or r13, r12
    r13 = v14564;

    // 0x1808f6374: or r13, qword ptr [rbp - 8]
    r13 = v14160;

    // 0x1808f637f: add r8, rcx
    r8 = v14913;

    // 0x1808f63aa: mov r11, qword ptr [rbp - 0x48]
    r11 = v12209;

    // 0x1808f63b1: or r11, qword ptr [rbp - 0x68]
    r11 = v9541;

    // 0x1808f63c1: mov rsi, r11
    rsi = v15009;

    // 0x1808f63c4: or rsi, r13
    rsi = v14937;

    // 0x1808f63c7: or rsi, rdi
    rsi = v15025;

    // 0x1808f63e3: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9639;

    // 0x1808f63ea: lea rax, [r10 + rdx]
    rax = v15070;

    // 0x1808f63ee: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9808;

    // 0x1808f63f8: mov rbx, qword ptr [rbp - 0x100]
    rbx = v9821;

    // 0x1808f640c: imul rdx, rbx
    rdx = v15076;

    // 0x1808f6421: add r15, r10
    r15 = v15125;

    // 0x1808f6424: mov r14, qword ptr [rbp - 0x30]
    r14 = v13632;

    // 0x1808f6428: or r14, r12
    r14 = v14564;

    // 0x1808f642b: or r14, r11
    r14 = v15009;

    // 0x1808f642e: or r14, rdi
    r14 = v15025;

    // 0x1808f6431: imul r14, rax
    r14 = v15072;

    // 0x1808f6440: sub rax, r15
    rax = v15176;

    // 0x1808f6443: mov r12, qword ptr [rbp - 0x28]
    r12 = v15051;

    // 0x1808f6447: add r14, r12
    r14 = v15160;

    // 0x1808f644a: add r14, r15
    r14 = v15194;

    // 0x1808f6452: add r14, rax
    r14 = v15202;

    // 0x1808f645f: mov r10, qword ptr [rbp - 0x70]
    r10 = v12574;

    // 0x1808f6467: mov rcx, qword ptr [rbp - 0x178]
    rcx = v9652;

    // 0x1808f646e: sub rax, rcx
    rax = v15226;

    // 0x1808f6476: sub r10, rcx
    r10 = v15224;

    // 0x1808f6479: sub r10, rax
    r10 = v15244;

    // 0x1808f6481: add r10, rax
    r10 = v15240;

    // 0x1808f6484: add rcx, r10
    rcx = v15264;

    // 0x1808f648e: add r10, rcx
    r10 = v15272;

    // 0x1808f6491: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9402;

    // 0x1808f64b4: add rcx, rcx
    rcx = v15335;

    // 0x1808f64b7: mov rdi, qword ptr [rbp - 0x158]
    rdi = v11441;

    // 0x1808f64be: mov r15, rdi
    r15 = v15350;

    // 0x1808f64c1: sub rdi, rcx
    rdi = v15350;

    // 0x1808f64c4: add rsi, r12
    rsi = v15192;

    // 0x1808f64c7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9704;

    // 0x1808f64ce: mov r12, qword ptr [rbp - 0x170]
    r12 = v9665;

    // 0x1808f64d5: sub r12, rcx
    r12 = t123;

    // 0x1808f64e5: or r11, r13
    r11 = v14937;

    // 0x1808f64f0: add r12, rcx
    r12 = v15370;

    // 0x1808f64f3: mov rdx, r12
    rdx = v15427;

    // 0x1808f6503: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10817;

    // 0x1808f652a: mov r12, qword ptr [rbp - 0x188]
    r12 = v9242;

    // 0x1808f6531: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14348;

    // 0x1808f6560: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10797;

    // 0x1808f6592: mov rcx, qword ptr [rbp - 0x180]
    rcx = v9678;

    // 0x1808f6599: sub rax, rcx
    rax = t124;

    // 0x1808f659c: mov r15, qword ptr [rbp - 0x30]
    r15 = v13632;

    // 0x1808f65a4: sub rsi, rcx
    rsi = t125;

    // 0x1808f65a7: sub rsi, rax
    rsi = v15645;

    // 0x1808f65aa: mov r10, qword ptr [rbp - 0x60]
    r10 = v13724;

    // 0x1808f65b2: add rsi, rax
    rsi = v15641;

    // 0x1808f65b5: add rcx, rsi
    rcx = v15629;

    // 0x1808f65bb: mov r11, qword ptr [rbp - 0xa8]
    r11 = v14590;

    // 0x1808f65c6: add rsi, rcx
    rsi = v15675;

    // 0x1808f65db: mov r9, qword ptr [rbp - 0x160]
    r9 = v10950;

    // 0x1808f6605: sub rax, rcx
    rax = v15740;

    // 0x1808f6619: add rsi, rcx
    rsi = v15734;

    // 0x1808f661c: lea rax, [rsi + r9]
    rax = v15718;

    // 0x1808f6627: add rsi, rax
    rsi = v15774;

    // 0x1808f663f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12574;

    // 0x1808f6668: imul rsi, rcx
    rsi = v15828;

    // 0x1808f667e: mov r14, qword ptr [rbp - 0x198]
    r14 = v9691;

    // 0x1808f6685: sub r8, r14
    r8 = v15869;

    // 0x1808f6695: sub rax, r14
    rax = v15809;

    // 0x1808f66a0: sub rax, rcx
    rax = v15901;

    // 0x1808f66b0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13345;

    // 0x1808f66b8: add rsi, rcx
    rsi = v15909;

    // 0x1808f66bb: add r14, rsi
    r14 = v15937;

    // 0x1808f66c5: add rsi, r14
    rsi = v15945;

    // 0x1808f66d0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v15051;

    // 0x1808f66d4: mov rax, rbx
    rax = v15984;

    // 0x1808f66d7: mov r14, qword ptr [rbp - 0xc0]
    r14 = v9704;

    // 0x1808f66de: sub rax, r14
    rax = t126;

    // 0x1808f66e5: mov r13, rdx
    r13 = v15931;

    // 0x1808f66f6: lea r8, [r14 + rax]
    r8 = v15988;

    // 0x1808f66fa: sub rsi, r8
    rsi = t127;

    // 0x1808f6707: add rcx, rsi
    rcx = t128;

    // 0x1808f671c: sub rsi, r8
    rsi = t129;

    // 0x1808f671f: sub rsi, rcx
    rsi = v16040;

    // 0x1808f672c: add r9, rsi
    r9 = t130;

    // 0x1808f672f: add rax, rcx
    rax = v16036;

    // 0x1808f6732: add rcx, r8
    rcx = v16010;

    // 0x1808f6739: add rax, r9
    rax = v16082;

    // 0x1808f673c: add rcx, r9
    rcx = v16074;

    // 0x1808f6746: add rcx, rax
    rcx = v16094;

    // 0x1808f675b: mov rax, qword ptr [rbp - 0x190]
    rax = v9717;

    // 0x1808f6766: sub rax, r14
    rax = t131;

    // 0x1808f6775: or rsi, r13
    rsi = v16002;

    // 0x1808f677c: sub rcx, r14
    rcx = t132;

    // 0x1808f677f: lea rdi, [rsi + r14]
    rdi = v15988;

    // 0x1808f6783: sub rcx, rsi
    rcx = v16178;

    // 0x1808f6786: sub rax, rsi
    rax = v16141;

    // 0x1808f678d: add rdi, rcx
    rdi = v16186;

    // 0x1808f6790: sub rax, rcx
    rax = v16196;

    // 0x1808f6797: add rax, rdi
    rax = v16208;

    // 0x1808f67a4: mov r9, qword ptr [rbp - 0x58]
    r9 = v9626;

    // 0x1808f67ab: add rcx, rcx
    rcx = v16240;

    // 0x1808f67b8: add r9, rsi
    r9 = v16255;

    // 0x1808f67bb: mov rdi, r9
    rdi = v16257;

    // 0x1808f67be: sub r9, rcx
    r9 = v16257;

    // 0x1808f67c1: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v9745;

    // 0x1808f67c8: mov r11, rbx
    r11 = v15984;

    // 0x1808f67cb: sub r11, r8
    r11 = v16277;

    // 0x1808f67df: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10817;

    // 0x1808f67ef: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10797;

    // 0x1808f6821: mov rsi, rcx
    rsi = v16376;

    // 0x1808f6836: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v9795;

    // 0x1808f6840: imul r8, qword ptr [rbp - 0xb0]
    r8 = v16401;

    // 0x1808f6859: sub rax, rdi
    rax = v16385;

    // 0x1808f6860: add rdi, rax
    rdi = v16435;

    // 0x1808f6863: add rax, r11
    rax = v16287;

    // 0x1808f6866: sub rcx, rdi
    rcx = v16393;

    // 0x1808f686d: sub rsi, rdi
    rsi = v16423;

    // 0x1808f6870: sub rsi, rcx
    rsi = v16467;

    // 0x1808f6873: add rax, rcx
    rax = v16463;

    // 0x1808f6876: add rcx, rdi
    rcx = v16439;

    // 0x1808f6879: mov r11, qword ptr [rbp - 0x40]
    r11 = v14027;

    // 0x1808f6881: add rax, rsi
    rax = v16501;

    // 0x1808f6884: add rcx, rsi
    rcx = v16501;

    // 0x1808f688a: mov r14, qword ptr [rbp - 8]
    r14 = v14160;

    // 0x1808f6892: add rcx, rax
    rcx = v16531;

    // 0x1808f689d: mov rax, qword ptr [rbp - 0xd8]
    rax = v9782;

    // 0x1808f68a4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9836;

    // 0x1808f68ab: sub rax, rcx
    rax = v16554;

    // 0x1808f68b3: add rax, rcx
    rax = v16556;

    // 0x1808f68cc: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v9613;

    // 0x1808f68d3: mov rcx, rbx
    rcx = v16598;

    // 0x1808f68d6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9511;

    // 0x1808f68fe: sub rax, rdx
    rax = v16634;

    // 0x1808f6905: add rax, rdx
    rax = v16630;

    // 0x1808f6908: mov rcx, rax
    rcx = v16648;

    // 0x1808f690e: mov rdx, rcx
    rdx = v16658;

    // 0x1808f6925: sub rcx, rsi
    rcx = v16658;

    // 0x1808f6932: add rdi, rcx
    rdi = v16698;

    // 0x1808f693c: sub rdx, rsi
    rdx = v16708;

    // 0x1808f693f: sub rdx, rdi
    rdx = v16720;

    // 0x1808f694f: add rax, r8
    rax = v16602;

    // 0x1808f6952: add rax, rsi
    rax = v16746;

    // 0x1808f6955: add rax, rdi
    rax = v16754;

    // 0x1808f6969: add rdx, rcx
    rdx = v16772;

    // 0x1808f697e: mov r9, qword ptr [rbp - 0x10]
    r9 = v12021;

    // 0x1808f6982: imul rax, r9
    rax = v16803;

    // 0x1808f699e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9808;

    // 0x1808f69a8: sub rsi, rdx
    rsi = v16837;

    // 0x1808f69ab: mov rdi, rsi
    rdi = v16845;

    // 0x1808f69bb: add rdx, rcx
    rdx = v16819;

    // 0x1808f69cf: add rcx, rsi
    rcx = v16875;

    // 0x1808f69f9: add rdx, rcx
    rdx = v16920;

    // 0x1808f6a04: mov rdx, qword ptr [rbp - 0x98]
    rdx = v13753;

    // 0x1808f6a0b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v14211;

    // 0x1808f6a25: mov rsi, rdx
    rsi = v16963;

    // 0x1808f6a39: add rdx, rcx
    rdx = v16975;

    // 0x1808f6a55: imul r8, r9
    r8 = v17008;

    // 0x1808f6a6a: sub r8, rcx
    r8 = v17016;

    // 0x1808f6a7f: sub r8, rsi
    r8 = v17034;

    // 0x1808f6a93: sub r8, rdi
    r8 = v17050;

    // 0x1808f6a9d: sub r8, rdx
    r8 = v17072;

    // 0x1808f6aa0: mov r9, r8
    r9 = v17092;

    // 0x1808f6ab4: add rax, rcx
    rax = v16811;

    // 0x1808f6ab7: add rax, rsi
    rax = v17116;

    // 0x1808f6aba: add rax, rdi
    rax = v17124;

    // 0x1808f6abd: add rax, rdx
    rax = v17132;

    // 0x1808f6ac0: add rax, qword ptr [rbp - 0x18]
    rax = t133;

    // 0x1808f6ace: add rcx, r8
    rcx = v17156;

    // 0x1808f6ad1: add rcx, rax
    rcx = t134;

    // 0x1808f6adb: pop rbp
    rbp = v8606;

    // 0x1809a3c47: mov rbp, rsp
    rbp = v17187;

    // 0x1809a3c4a: sub rsp, 0x268
    rsp = 0x7fff001febc8;

    // 0x1809a3c51: mov rax, qword ptr [r12]
    rax = v15498;

    // 0x1809a3c5c: mov rax, qword ptr [r12 + 8]
    rax = v14620;

    // 0x1809a3c68: mov rax, qword ptr [r12 + 0x38]
    rax = v14956;

    // 0x1809a3c74: mov r10, qword ptr [r12 + 0xc0]
    r10 = v15788;

    // 0x1809a3c7c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v16784;

    // 0x1809a3caf: mov r11, rcx
    r11 = v17299;

    // 0x1809a3cb9: mov rcx, r10
    rcx = v17248;

    // 0x1809a3ccf: mov r8, rcx
    r8 = v17307;

    // 0x1809a3cf9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v8803;

    // 0x1809a3d09: mov rax, qword ptr [r12 + 0x80]
    rax = v15214;

    // 0x1809a3d18: mov rax, qword ptr [r12 + 0x88]
    rax = v15292;

    // 0x1809a3d27: mov rax, qword ptr [r12 + 0xa0]
    rax = v15435;

    // 0x1809a3d36: mov rax, qword ptr [r12 + 0xc8]
    rax = v15965;

    // 0x1809a3d45: mov rax, qword ptr [r12 + 0xf0]
    rax = v16114;

    // 0x1809a3d54: mov rax, qword ptr [r12 + 0xf8]
    rax = v16228;

    // 0x1809a3d60: mov rax, qword ptr [r12 + 0x120]
    rax = v8612;

    // 0x1809a3d6f: mov rax, qword ptr [r12 + 0x170]
    rax = v16535;

    // 0x1809a3d7e: mov rax, qword ptr [r12 + 0x178]
    rax = v8606;

    // 0x1809a3d8d: mov rax, qword ptr [r12 + 0x190]
    rax = v16570;

    // 0x1809a3ea2: mov rax, qword ptr [rcx + r9]
    rax = v17681;

    // 0x1809a3ec2: mov rcx, rsi
    rcx = v17363;

    // 0x1809a3ec8: mov rsi, r9
    rsi = v17303;

    // 0x1809a3f14: mov r9, rdx
    r9 = v17900;

    // 0x1809a3f1e: mov rcx, rsi
    rcx = v17820;

    // 0x1809a3f49: mov r11, rdi
    r11 = v17250;

    // 0x1809a3f7c: mov rcx, qword ptr [rax + rsi]
    rcx = v17773;

    // 0x1809a3f80: mov rsi, rcx
    rsi = v18048;

    // 0x1809a3f91: mov rax, rcx
    rax = v18052;

    // 0x1809a3f97: mov rdi, rax
    rdi = v18063;

    // 0x1809a3f9a: mov r8, rdx
    r8 = v18064;

    // 0x1809a3fa8: imul r13, r9
    r13 = v17946;

    // 0x1809a3fc3: mov rax, rsi
    rax = v18092;

    // 0x1809a3fc9: mov r9, rdx
    r9 = v18104;

    // 0x1809a3fcc: mov r14, rax
    r14 = v18103;

    // 0x1809a3fe1: mov rsi, r14
    rsi = v18112;

    // 0x1809a3ff1: mov rdi, r14
    rdi = v18112;

    // 0x1809a4011: mov r11, rdi
    r11 = v18186;

    // 0x1809a401a: mov rcx, r14
    rcx = v18112;

    // 0x1809a4043: mov r8, r11
    r8 = v18215;

    // 0x1809a4046: mov rdx, r11
    rdx = v18215;

    // 0x1809a40f9: mov rdx, r8
    rdx = v18560;

    // 0x1809a4103: mov rcx, rdx
    rcx = v18578;

    // 0x1809a410a: mov rsi, rdx
    rsi = v18578;

    // 0x1809a4117: mov rbx, rsi
    rbx = v18607;

    // 0x1809a4124: mov rsi, r8
    rsi = v18560;

    // 0x1809a412e: mov rcx, rsi
    rcx = v18627;

    // 0x1809a4135: mov rdi, rsi
    rdi = v18627;

    // 0x1809a416d: mov rsi, r8
    rsi = v18560;

    // 0x1809a417e: mov rcx, rsi
    rcx = v18729;

    // 0x1809a4185: mov rdi, rsi
    rdi = v18729;

    // 0x1809a41cb: mov rsi, r8
    rsi = v18560;

    // 0x1809a41d5: mov rcx, rsi
    rcx = v18843;

    // 0x1809a41dc: mov rdi, rsi
    rdi = v18843;

    // 0x1809a4217: mov r14, qword ptr [rbp - 0x18]
    r14 = v18029;

    // 0x1809a421f: mov r12, qword ptr [rbp - 0x30]
    r12 = v17956;

    // 0x1809a4223: lea rax, [r14 + r12]
    rax = v18948;

    // 0x1809a4241: mov r8, qword ptr [rbp - 0x90]
    r8 = v17301;

    // 0x1809a424c: add r15, rcx
    r15 = v18986;

    // 0x1809a4259: mov rbx, qword ptr [rax + r15]
    rbx = v17773;

    // 0x1809a4267: mov r13, qword ptr [rbp - 0x28]
    r13 = v17250;

    // 0x1809a4275: mov rdx, r11
    rdx = v19023;

    // 0x1809a4288: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17870;

    // 0x1809a428c: or rdx, r8
    rdx = v18994;

    // 0x1809a4293: mov rdi, rdx
    rdi = v19047;

    // 0x1809a4296: add rax, rcx
    rax = v19016;

    // 0x1809a42a6: mov rsi, r11
    rsi = v19023;

    // 0x1809a42bd: mov r9, rdi
    r9 = v19058;

    // 0x1809a42c0: add rcx, rdx
    rcx = v19070;

    // 0x1809a42d0: mov rdi, r13
    rdi = v19014;

    // 0x1809a42d3: mov rsi, r11
    rsi = v19023;

    // 0x1809a42ea: add r10, rdx
    r10 = v19113;

    // 0x1809a42fe: mov rsi, r11
    rsi = v19023;

    // 0x1809a4315: add r10, rdx
    r10 = v19167;

    // 0x1809a4329: mov rsi, r11
    rsi = v19023;

    // 0x1809a4344: add r10, rdx
    r10 = v19219;

    // 0x1809a435b: mov rsi, r11
    rsi = v19023;

    // 0x1809a4372: add r10, rdx
    r10 = v19282;

    // 0x1809a4379: mov r13, qword ptr [rbp - 0x38]
    r13 = v17445;

    // 0x1809a437d: mov rdx, r13
    rdx = v19332;

    // 0x1809a4380: sub rdx, r11
    rdx = t135;

    // 0x1809a4383: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v19336;

    // 0x1809a438b: mov rsi, r12
    rsi = v18948;

    // 0x1809a4395: sub rsi, rdx
    rsi = t136;

    // 0x1809a4398: mov r10, rsi
    r10 = v19358;

    // 0x1809a43a5: add rsi, r10
    rsi = t137;

    // 0x1809a43a8: add rsi, r14
    rsi = v19370;

    // 0x1809a43ab: add rdx, r11
    rdx = t138;

    // 0x1809a43b5: mov r15, r8
    r15 = v18994;

    // 0x1809a43fd: mov rdi, rbx
    rdi = v19010;

    // 0x1809a4410: mov r10, rbx
    r10 = v19010;

    // 0x1809a4413: mov r14, rbx
    r14 = v19010;

    // 0x1809a444f: mov r9, r14
    r9 = v19521;

    // 0x1809a44e4: add rcx, rax
    rcx = v19794;

    // 0x1809a44f8: mov r9, r13
    r9 = v19332;

    // 0x1809a44fb: and r9, rdx
    r9 = t139;

    // 0x1809a4502: lea rax, [r13 + 8]
    rax = t140;

    // 0x1809a4506: and rax, rdx
    rax = t141;

    // 0x1809a4509: mov rsi, r13
    rsi = v19332;

    // 0x1809a450c: mov r10, r13
    r10 = v19332;

    // 0x1809a450f: shr rsi, 0x27
    rsi = t142;

    // 0x1809a4516: mov ecx, esi
    rcx = t143;

    // 0x1809a451c: adc ecx, 0
    rcx = t144;

    // 0x1809a451f: shl rcx, 0x27
    rcx = t145;

    // 0x1809a4523: or rcx, rax
    rcx = t146;

    // 0x1809a4534: mov rax, r13
    rax = v19923;

    // 0x1809a4537: sub rax, rcx
    rax = t147;

    // 0x1809a453a: mov r11, qword ptr [rbp - 0x10]
    r11 = v19101;

    // 0x1809a4549: mov rax, qword ptr [rbp - 0x28]
    rax = v17250;

    // 0x1809a455d: lea rax, [r10 + 0xc]
    rax = t148;

    // 0x1809a4561: and rax, rdx
    rax = t149;

    // 0x1809a4568: mov ecx, esi
    rcx = t150;

    // 0x1809a456a: adc ecx, 0
    rcx = t151;

    // 0x1809a456d: shl rcx, 0x27
    rcx = t152;

    // 0x1809a4571: or rcx, rax
    rcx = t153;

    // 0x1809a4574: mov r10, rcx
    r10 = v20012;

    // 0x1809a4587: mov rbx, r8
    rbx = v19718;

    // 0x1809a4590: mov r9, rsi
    r9 = v20034;

    // 0x1809a459e: mov rdx, r13
    rdx = v19923;

    // 0x1809a45a1: sub rdx, r10
    rdx = t154;

    // 0x1809a45b6: mov r13, rdi
    r13 = v19722;

    // 0x1809a4676: mov r11, qword ptr [rbp - 0x30]
    r11 = v19718;

    // 0x1809a4681: mov r9, qword ptr [rbp - 0xe0]
    r9 = v20034;

    // 0x1809a470c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v19146;

    // 0x1809a4730: mov rsi, qword ptr [rbp - 0x38]
    rsi = v17445;

    // 0x1809a4734: lea rax, [rsi + 0x10]
    rax = t155;

    // 0x1809a4742: and rax, rdx
    rax = t156;

    // 0x1809a4749: mov rdx, qword ptr [rbp - 8]
    rdx = v19860;

    // 0x1809a474d: adc edx, 0
    rdx = t157;

    // 0x1809a4750: shl rdx, 0x27
    rdx = t158;

    // 0x1809a4754: or rdx, rax
    rdx = t159;

    // 0x1809a4757: mov rdi, rdx
    rdi = v20761;

    // 0x1809a476b: mov rdx, rsi
    rdx = v20722;

    // 0x1809a476e: and rdx, rax
    rdx = t160;

    // 0x1809a4771: shr rdx, 2
    rdx = t161;

    // 0x1809a477a: mov rsi, rdx
    rsi = v20792;

    // 0x1809a477d: and rsi, rax
    rsi = t162;

    // 0x1809a4787: mov eax, edx
    rax = t163;

    // 0x1809a4790: shr edx, 0x13
    rdx = t164;

    // 0x1809a47a4: mov rax, rdx
    rax = v20836;

    // 0x1809a47a7: imul rax, r8
    rax = t165;

    // 0x1809a47ab: imul rdx, rsi, 0x63fa2655
    rdx = t166;

    // 0x1809a47b2: add rdx, rax
    rdx = t167;

    // 0x1809a47b5: mov rax, rcx
    rax = v20670;

    // 0x1809a47be: lea ebx, [rcx + rdx]
    rbx = t168;

    // 0x1809a47c1: mov r9, rdx
    r9 = v20866;

    // 0x1809a47c4: mov rsi, rcx
    rsi = v20670;

    // 0x1809a47c7: mov ecx, ebx
    rcx = t168;

    // 0x1809a47c9: sub ebx, r14d
    rbx = t168;

    // 0x1809a47cc: sub ebx, r14d
    rbx = t168;

    // 0x1809a47d6: sub rax, rdi
    rax = t169;

    // 0x1809a47e7: mov r12, rsi
    r12 = v20890;

    // 0x1809a47ed: and ecx, r13d
    rcx = t170;

    // 0x1809a47f0: mov eax, ebx
    rax = t168;

    // 0x1809a47f2: and eax, 0x72d
    rax = t171;

    // 0x1809a47f7: add eax, eax
    rax = t172;

    // 0x1809a47f9: neg eax
    rax = t173;

    // 0x1809a47fb: lea r10d, [rbx + rax]
    r10 = t174;

    // 0x1809a47ff: add r10d, 0x172d
    r10 = t175;

    // 0x1809a4806: lea r11d, [rbx + 0x172d]
    r11 = t176;

    // 0x1809a4812: and ebx, eax
    rbx = t177;

    // 0x1809a4814: and r11d, eax
    r11 = t178;

    // 0x1809a4817: and r10d, eax
    r10 = t179;

    // 0x1809a4829: mov esi, r9d
    rsi = t180;

    // 0x1809a482c: shr esi, 0xd
    rsi = t181;

    // 0x1809a482f: add r15d, esi
    r15 = t181;

    // 0x1809a483c: seta r13b
    r13 = t182;

    // 0x1809a4840: add r15d, r13d
    r15 = t183;

    // 0x1809a4843: mov edi, r15d
    rdi = t183;

    // 0x1809a4846: and edi, eax
    rdi = t184;

    // 0x1809a4848: sub r15d, r14d
    r15 = t183;

    // 0x1809a4853: sub r15d, edx
    r15 = t183;

    // 0x1809a4856: mov r8d, r15d
    r8 = t183;

    // 0x1809a4859: and r8d, eax
    r8 = t185;

    // 0x1809a4860: mov eax, r15d
    rax = t183;

    // 0x1809a4863: adc ax, 0
    rax = t186;

    // 0x1809a4867: shr ebx, 0xc
    rbx = t187;

    // 0x1809a486a: lea ebx, [rbx + r15*2]
    rbx = t188;

    // 0x1809a486e: and ebx, 0x5e9
    rbx = t189;

    // 0x1809a487a: seta cl
    rcx = t190;

    // 0x1809a487d: add eax, 0x2f4
    rax = t191;

    // 0x1809a4882: mov r11d, eax
    r11 = t191;

    // 0x1809a4885: sub eax, ecx
    rax = t192;

    // 0x1809a4887: sub eax, ebx
    rax = t193;

    // 0x1809a4889: mov r15d, eax
    r15 = t193;

    // 0x1809a488c: shl eax, 0xd
    rax = t194;

    // 0x1809a488f: or eax, r10d
    rax = t195;

    // 0x1809a4895: mov rax, r12
    rax = v20937;

    // 0x1809a48a6: mov r12, r9
    r12 = v20888;

    // 0x1809a48b0: shr r9, 0x1a
    r9 = t196;

    // 0x1809a48b4: add r9b, r10b
    r9 = v21296;

    // 0x1809a48be: shr r12, 0x19
    r12 = t197;

    // 0x1809a48c2: and r12b, r10b
    r12 = t198;

    // 0x1809a48c5: sub r9b, r12b
    r9 = v21303;

    // 0x1809a48cd: and r11d, eax
    r11 = t199;

    // 0x1809a48d0: and r15d, eax
    r15 = t200;

    // 0x1809a48d7: seta r10b
    r10 = t201;

    // 0x1809a48db: add esi, r13d
    rsi = t202;

    // 0x1809a48e4: sete al
    rax = t203;

    // 0x1809a48e7: and r13b, al
    r13 = t204;

    // 0x1809a48ea: or r13b, r10b
    r13 = t205;

    // 0x1809a48ed: add r13b, r9b
    r13 = t206;

    // 0x1809a4904: sete sil
    rsi = t207;

    // 0x1809a490d: sub r13b, dl
    r13 = t206;

    // 0x1809a4910: lea eax, [r13*2]
    rax = t208;

    // 0x1809a4918: and al, 0x30
    rax = t209;

    // 0x1809a491e: seta dl
    rdx = t210;

    // 0x1809a4921: mov esi, ecx
    rsi = t211;

    // 0x1809a4923: add si, bx
    rsi = t212;

    // 0x1809a4926: sete bl
    rbx = t213;

    // 0x1809a4929: and cl, bl
    rcx = t214;

    // 0x1809a492b: or cl, dl
    rcx = t215;

    // 0x1809a492d: or cl, al
    rcx = t216;

    // 0x1809a493d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19198;

    // 0x1809a4944: adc r13b, 0
    r13 = t217;

    // 0x1809a4948: sub r13b, cl
    r13 = t218;

    // 0x1809a494b: add r13b, 0x18
    r13 = t219;

    // 0x1809a494f: movzx eax, r13b
    rax = t220;

    // 0x1809a4953: shl eax, 0x1a
    rax = t221;

    // 0x1809a4956: mov ecx, dword ptr [rbp - 0x40]
    rcx = t195;

    // 0x1809a495e: and ecx, esi
    rcx = t222;

    // 0x1809a4960: or ecx, eax
    rcx = t223;

    // 0x1809a4965: mov rax, qword ptr [rbp - 0x38]
    rax = v17445;

    // 0x1809a4969: add rax, 0x14
    rax = t224;

    // 0x1809a4977: and rax, rcx
    rax = t225;

    // 0x1809a497e: mov rsi, qword ptr [rbp - 8]
    rsi = v19860;

    // 0x1809a4982: adc esi, 0
    rsi = t226;

    // 0x1809a498f: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v19261;

    // 0x1809a4999: shl rsi, 0x27
    rsi = t227;

    // 0x1809a499d: or rsi, rax
    rsi = t228;

    // 0x1809a49a0: mov rdi, rsi
    rdi = v21649;

    // 0x1809a49aa: mov rax, rcx
    rax = v21640;

    // 0x1809a49b0: mov rcx, rdx
    rcx = v21533;

    // 0x1809a49b8: mov r11, rcx
    r11 = v21673;

    // 0x1809a49bf: mov rsi, rax
    rsi = v21669;

    // 0x1809a49d1: sub rax, rdi
    rax = t229;

    // 0x1809a49e2: mov r14, rsi
    r14 = v21703;

    // 0x1809a4abf: mov rax, qword ptr [rbp - 0x18]
    rax = v21673;

    // 0x1809a4aca: mov rax, qword ptr [rbp - 0xb8]
    rax = v21703;

    // 0x1809a4b58: mov rdi, qword ptr [rbp - 0x48]
    rdi = v19313;

    // 0x1809a4b99: mov rax, qword ptr [rbp - 0x38]
    rax = v17445;

    // 0x1809a4b9d: add rax, 0x18
    rax = t230;

    // 0x1809a4bab: and rax, rcx
    rax = t231;

    // 0x1809a4bb2: mov rcx, qword ptr [rbp - 8]
    rcx = v19860;

    // 0x1809a4bb6: adc ecx, 0
    rcx = t232;

    // 0x1809a4bb9: shl rcx, 0x27
    rcx = t233;

    // 0x1809a4bbd: or rcx, rax
    rcx = t234;

    // 0x1809a4bce: sub rax, rcx
    rax = t235;

    // 0x1809a4bf2: mov rdx, rax
    rdx = v22528;

    // 0x1809a4c2c: add rcx, rsi
    rcx = v22590;

    // 0x1809a4c2f: mov rsi, rdi
    rsi = v22323;

    // 0x1809a4c3b: mov r10, rcx
    r10 = v22598;

    // 0x1809a4c4f: mov r12, rdi
    r12 = v22323;

    // 0x1809a4d32: mov r9, qword ptr [rbp - 0x48]
    r9 = v22323;

    // 0x1809a4d3c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v22598;

    // 0x1809a4d43: mov rdx, rcx
    rdx = v23036;

    // 0x1809a4d53: mov rdi, rcx
    rdi = v23036;

    // 0x1809a4e06: mov rax, qword ptr [rbp - 0x38]
    rax = v17445;

    // 0x1809a4e0a: add rax, 0x1c
    rax = t236;

    // 0x1809a4e18: and rax, rcx
    rax = t237;

    // 0x1809a4e1f: mov rdi, qword ptr [rbp - 8]
    rdi = v19860;

    // 0x1809a4e23: adc edi, 0
    rdi = t238;

    // 0x1809a4e26: mov rcx, qword ptr [rbp - 0x130]
    rcx = v19386;

    // 0x1809a4e2d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v19407;

    // 0x1809a4e34: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v19806;

    // 0x1809a4e3f: shl rdi, 0x27
    rdi = t239;

    // 0x1809a4e4a: sub rax, rsi
    rax = t240;

    // 0x1809a4e4d: add rax, rdi
    rax = t241;

    // 0x1809a4e5a: mov r15, qword ptr [rbp - 0x28]
    r15 = v17250;

    // 0x1809a4e61: mov r8, qword ptr [rbp - 0xc0]
    r8 = v17989;

    // 0x1809a4e7f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v17900;

    // 0x1809a4e86: imul rax, r12
    rax = v23410;

    // 0x1809a4e8a: add rsi, rax
    rsi = t242;

    // 0x1809a4e94: sub rcx, rax
    rcx = t243;

    // 0x1809a4ea1: add rax, rcx
    rax = t244;

    // 0x1809a4ea9: add rax, rdx
    rax = v23492;

    // 0x1809a4eac: mov r8, rax
    r8 = v23504;

    // 0x1809a4eaf: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v18215;

    // 0x1809a4eb8: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v18112;

    // 0x1809a4eca: mov rcx, rdx
    rcx = v23518;

    // 0x1809a4ecd: mov r9, rdx
    r9 = v23518;

    // 0x1809a4ed4: mov r13, rsi
    r13 = v23514;

    // 0x1809a4edd: mov r11, qword ptr [rbp - 0x90]
    r11 = v17301;

    // 0x1809a4f0b: mov r10, qword ptr [rbp - 0x100]
    r10 = v18245;

    // 0x1809a4f12: mov r8, qword ptr [rbp - 0x218]
    r8 = v18306;

    // 0x1809a4f48: mov r8, qword ptr [rbp - 0x108]
    r8 = v18120;

    // 0x1809a4f5a: mov r8, r13
    r8 = v23558;

    // 0x1809a4f82: seta bl
    rbx = 0xe92f00;

    // 0x1809a4f85: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v19905;

    // 0x1809a4f8c: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v19937;

    // 0x1809a4f93: mov r14d, dword ptr [rbp - 0x1ac]
    r14 = 0x384d8910;

    // 0x1809a4fb5: mov rsi, qword ptr [rbp - 0x110]
    rsi = v18430;

    // 0x1809a5032: add rdx, rax
    rdx = v23975;

    // 0x1809a5046: mov r9, qword ptr [rbp - 0xc8]
    r9 = v19010;

    // 0x1809a504d: mov rax, r9
    rax = v24008;

    // 0x1809a5057: mov rcx, rax
    rcx = v24019;

    // 0x1809a505e: mov rdx, rax
    rdx = v24019;

    // 0x1809a5075: mov r8, r9
    r8 = v24008;

    // 0x1809a507f: mov rcx, r8
    rcx = v24066;

    // 0x1809a5086: mov rax, r8
    rax = v24066;

    // 0x1809a5097: imul rax, rdi
    rax = 0xd27e3d45c50651f7;

    // 0x1809a50a8: mov rdi, r9
    rdi = v24008;

    // 0x1809a50ab: mov r10, r9
    r10 = v24008;

    // 0x1809a50b5: mov rcx, rdi
    rcx = v24130;

    // 0x1809a50bc: mov r9, rdi
    r9 = v24130;

    // 0x1809a50d0: add r8, rdx
    r8 = 0x84e8cff52c7fdc84;

    // 0x1809a50e7: xor rsi, r9
    rsi = 0x1401573d7b5fedad;

    // 0x1809a50f4: mov rdi, r10
    rdi = v24121;

    // 0x1809a50fa: imul rdi, rdx
    rdi = 0x14565dd1d802822;

    // 0x1809a50fe: mov rcx, rdi
    rcx = v24207;

    // 0x1809a5105: mov r9, rdi
    r9 = v24207;

    // 0x1809a510c: shr r9, cl
    r9 = v24222;

    // 0x1809a5116: xor r9, rax
    r9 = 0xb0f06b3d52cfbe94;

    // 0x1809a5126: xor edx, edx
    rdx = 0x0;

    // 0x1809a5128: or rcx, rsi
    rcx = 0xdfed77ff7bdfedbd;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t252;
    *(uint8_t*)0x7fff001fee7e = t253;
    *(uint8_t*)0x7fff001fee7d = t254;
    *(uint8_t*)0x7fff001fee7c = t255;
    *(uint8_t*)0x7fff001fee7b = t256;
    *(uint8_t*)0x7fff001fee7a = t257;
    *(uint8_t*)0x7fff001fee79 = t258;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t266;
    *(uint8_t*)0x7fff001feebe = t267;
    *(uint8_t*)0x7fff001feebd = t268;
    *(uint8_t*)0x7fff001feebc = t269;
    *(uint8_t*)0x7fff001feebb = t270;
    *(uint8_t*)0x7fff001feeba = t271;
    *(uint8_t*)0x7fff001feeb9 = t272;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t273;
    *(uint8_t*)0x7fff001feec6 = t274;
    *(uint8_t*)0x7fff001feec5 = t275;
    *(uint8_t*)0x7fff001feec4 = t276;
    *(uint8_t*)0x7fff001feec3 = t277;
    *(uint8_t*)0x7fff001feec2 = t278;
    *(uint8_t*)0x7fff001feec1 = t279;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t287;
    *(uint8_t*)0x7fff001feefe = t288;
    *(uint8_t*)0x7fff001feefd = t289;
    *(uint8_t*)0x7fff001feefc = t290;
    *(uint8_t*)0x7fff001feefb = t291;
    *(uint8_t*)0x7fff001feefa = t292;
    *(uint8_t*)0x7fff001feef9 = t293;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t294;
    *(uint8_t*)0x7fff001fef0e = t295;
    *(uint8_t*)0x7fff001fef0d = t296;
    *(uint8_t*)0x7fff001fef0c = t297;
    *(uint8_t*)0x7fff001fef0b = t298;
    *(uint8_t*)0x7fff001fef0a = t299;
    *(uint8_t*)0x7fff001fef09 = t300;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t301;
    *(uint8_t*)0x7fff001fef36 = t302;
    *(uint8_t*)0x7fff001fef35 = t303;
    *(uint8_t*)0x7fff001fef34 = t304;
    *(uint8_t*)0x7fff001fef33 = t305;
    *(uint8_t*)0x7fff001fef32 = t306;
    *(uint8_t*)0x7fff001fef31 = t307;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t315;
    *(uint8_t*)0x7fff001fef7e = t316;
    *(uint8_t*)0x7fff001fef7d = t317;
    *(uint8_t*)0x7fff001fef7c = t318;
    *(uint8_t*)0x7fff001fef7b = t319;
    *(uint8_t*)0x7fff001fef7a = t320;
    *(uint8_t*)0x7fff001fef79 = t321;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t322;
    *(uint8_t*)0x7fff001fefbe = t323;
    *(uint8_t*)0x7fff001fefbd = t324;
    *(uint8_t*)0x7fff001fefbc = t325;
    *(uint8_t*)0x7fff001fefbb = t326;
    *(uint8_t*)0x7fff001fefba = t327;
    *(uint8_t*)0x7fff001fefb9 = t328;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c7925: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816c6a10: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816c6a21: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ecc7d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ecc828: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x4e7708bb8a130335;

    // 0x180ecc83c: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x4e7708bb8a130336;

    // 0x180ecc852: cmp r12, r8
    *(bytes<0>*)<sym> = 0x680d9c4acb7bf89e;

    // 0x180ecc85c: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2895;

    // 0x180ecc86d: cmp r12, r8
    *(bytes<0>*)<sym> = 0x680d9c4acb7bf89d;

    // 0x180ecc8a8: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t329;
    *(uint8_t*)0x7fff001fed5e = t330;
    *(uint8_t*)0x7fff001fed5d = t331;
    *(uint8_t*)0x7fff001fed5c = t332;
    *(uint8_t*)0x7fff001fed5b = t333;
    *(uint8_t*)0x7fff001fed5a = t334;
    *(uint8_t*)0x7fff001fed59 = t335;
    *(uint64_t*)0x7fff001fed58 = v2974;

    // 0x180ecc8b3: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t336;
    *(uint8_t*)0x7fff001fed4e = t337;
    *(uint8_t*)0x7fff001fed4d = t338;
    *(uint8_t*)0x7fff001fed4c = t339;
    *(uint8_t*)0x7fff001fed4b = t340;
    *(uint8_t*)0x7fff001fed4a = t341;
    *(uint8_t*)0x7fff001fed49 = t342;
    *(uint64_t*)0x7fff001fed48 = v2987;

    // 0x180ecc8be: mov qword ptr [rbp - 0x188], r9
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x180ecc8c9: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t343;
    *(uint8_t*)0x7fff001fee0e = t344;
    *(uint8_t*)0x7fff001fee0d = t345;
    *(uint8_t*)0x7fff001fee0c = t346;
    *(uint8_t*)0x7fff001fee0b = t347;
    *(uint8_t*)0x7fff001fee0a = t348;
    *(uint8_t*)0x7fff001fee09 = t349;
    *(uint64_t*)0x7fff001fee08 = v3013;

    // 0x180ecc8d4: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t350;
    *(uint8_t*)0x7fff001fed16 = t351;
    *(uint8_t*)0x7fff001fed15 = t352;
    *(uint8_t*)0x7fff001fed14 = t353;
    *(uint8_t*)0x7fff001fed13 = t354;
    *(uint8_t*)0x7fff001fed12 = t355;
    *(uint8_t*)0x7fff001fed11 = t356;
    *(uint64_t*)0x7fff001fed10 = v3026;

    // 0x180ecc8e2: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v3039;

    // 0x180ecc8f0: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t357;
    *(uint8_t*)0x7fff001fecf6 = t358;
    *(uint8_t*)0x7fff001fecf5 = t359;
    *(uint8_t*)0x7fff001fecf4 = t360;
    *(uint8_t*)0x7fff001fecf3 = t361;
    *(uint8_t*)0x7fff001fecf2 = t362;
    *(uint8_t*)0x7fff001fecf1 = t363;
    *(uint64_t*)0x7fff001fecf0 = v3052;

    // 0x180ecc8fe: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t364;
    *(uint8_t*)0x7fff001fecee = t365;
    *(uint8_t*)0x7fff001feced = t366;
    *(uint8_t*)0x7fff001fecec = t367;
    *(uint8_t*)0x7fff001feceb = t368;
    *(uint8_t*)0x7fff001fecea = t369;
    *(uint8_t*)0x7fff001fece9 = t370;
    *(uint64_t*)0x7fff001fece8 = v3065;

    // 0x180ecc90c: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t371;
    *(uint8_t*)0x7fff001fece6 = t372;
    *(uint8_t*)0x7fff001fece5 = t373;
    *(uint8_t*)0x7fff001fece4 = t374;
    *(uint8_t*)0x7fff001fece3 = t375;
    *(uint8_t*)0x7fff001fece2 = t376;
    *(uint8_t*)0x7fff001fece1 = t377;
    *(uint64_t*)0x7fff001fece0 = v3078;

    // 0x180ecc91a: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v3091;

    // 0x180ecc928: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t385;
    *(uint8_t*)0x7fff001fecde = t386;
    *(uint8_t*)0x7fff001fecdd = t387;
    *(uint8_t*)0x7fff001fecdc = t388;
    *(uint8_t*)0x7fff001fecdb = t389;
    *(uint8_t*)0x7fff001fecda = t390;
    *(uint8_t*)0x7fff001fecd9 = t391;
    *(uint64_t*)0x7fff001fecd8 = v3104;

    // 0x180ecc936: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v3117;

    // 0x180ecc944: mov qword ptr [rbp - 0x160], r9
    *(uint64_t*)0x7fff001fecd0 = v3130;

    // 0x180ecc959: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t392;
    *(uint8_t*)0x7fff001fecb6 = t393;
    *(uint8_t*)0x7fff001fecb5 = t394;
    *(uint8_t*)0x7fff001fecb4 = t395;
    *(uint8_t*)0x7fff001fecb3 = t396;
    *(uint8_t*)0x7fff001fecb2 = t397;
    *(uint8_t*)0x7fff001fecb1 = t398;
    *(uint64_t*)0x7fff001fecb0 = v3145;

    // 0x180ecc960: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180ecc97f: mov qword ptr [r9 + rdx], rdi
    *(uint64_t*)0x7fff001fec90 = v2966;

    // 0x180ecc9ba: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v3237;

    // 0x180ecca5c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3403;

    // 0x180ecca6e: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v3418;

    // 0x180eccaad: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3482;

    // 0x180eccae6: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3544;

    // 0x180eccb3c: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3645;

    // 0x180eccb92: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3740;

    // 0x180eccbe2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3831;

    // 0x180eccc07: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2931;

    // 0x180eccc0e: mov qword ptr [rdx + r9], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3645;

    // 0x180eccc46: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3947;

    // 0x180eccd4a: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v4241;

    // 0x180eccd5e: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4261;

    // 0x180eccd68: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t399;
    *(uint8_t*)0x7fff001fed3e = t400;
    *(uint8_t*)0x7fff001fed3d = t401;
    *(uint8_t*)0x7fff001fed3c = t402;
    *(uint8_t*)0x7fff001fed3b = t403;
    *(uint8_t*)0x7fff001fed3a = t404;
    *(uint8_t*)0x7fff001fed39 = t405;
    *(uint64_t*)0x7fff001fed38 = v4280;

    // 0x180eccd72: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v4299;

    // 0x180eccd81: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v4335;

    // 0x180eccdc6: cmp r9, rax
    *(bytes<0>*)<sym> = 0xebb733b6730e5d38;

    // 0x180eccde6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8c6f6655f0442ffd;

    // 0x180eccdec: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4468;

    // 0x180eccdff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8c6f6655f0442ffe;

    // 0x180ecce68: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4613;

    // 0x180ecce7c: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v4449;

    // 0x180ecce9c: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4676;

    // 0x180eccee6: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v4763;

    // 0x180eccf00: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v4551;

    // 0x180eccf3b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x431740a4aa910464;

    // 0x180eccf42: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4885;

    // 0x180eccf7b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4944;

    // 0x180eccf89: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v4973;

    // 0x180ecd018: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2796;

    // 0x180ecd032: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5180;

    // 0x180ecd0d5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9418fb6bb9a1a02c;

    // 0x180ecd111: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v5429;

    // 0x180ecd11f: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v5460;

    // 0x180ecd1bc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5645;

    // 0x180ecd1d3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x86b3835e87c89c8d;

    // 0x180ecd1d9: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v5686;

    // 0x180ecd219: cmp r15, rax
    *(bytes<0>*)<sym> = 0x32e9f8cce0722694;

    // 0x180ecd264: cmp r15, rax
    *(bytes<0>*)<sym> = 0x942ac94f5c4f6942;

    // 0x180ecd26c: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x180ecd2a0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5919;

    // 0x180ecd2f0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6033;

    // 0x180ecd34e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6135;

    // 0x180ecd360: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v6041;

    // 0x180ecd364: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
    *(uint64_t*)0x7fff001fee48 = v6157;

    // 0x180ecd3e0: cmp rsi, r9
    *(bytes<0>*)<sym> = v6242;

    // 0x180ecd3e6: cmp r9, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180ecd417: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t413;
    *(uint8_t*)0x7fff001fee7e = t414;
    *(uint8_t*)0x7fff001fee7d = t415;
    *(uint8_t*)0x7fff001fee7c = t416;
    *(uint8_t*)0x7fff001fee7b = t417;
    *(uint8_t*)0x7fff001fee7a = t418;
    *(uint8_t*)0x7fff001fee79 = t419;
    *(uint64_t*)0x7fff001fee78 = v6408;

    // 0x180ecd443: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6449;

    // 0x180ecd47a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t420;
    *(uint8_t*)0x7fff001feebe = t421;
    *(uint8_t*)0x7fff001feebd = t422;
    *(uint8_t*)0x7fff001feebc = t423;
    *(uint8_t*)0x7fff001feebb = t424;
    *(uint8_t*)0x7fff001feeba = t425;
    *(uint8_t*)0x7fff001feeb9 = t426;
    *(uint64_t*)0x7fff001feeb8 = v6551;

    // 0x180ecd4b6: sub qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t427;
    *(uint8_t*)0x7fff001fedbe = t428;
    *(uint8_t*)0x7fff001fedbd = t429;
    *(uint8_t*)0x7fff001fedbc = t430;
    *(uint8_t*)0x7fff001fedbb = t431;
    *(uint8_t*)0x7fff001fedba = t432;
    *(uint8_t*)0x7fff001fedb9 = t433;
    *(uint64_t*)0x7fff001fedb8 = t43;

    // 0x180ecd4e2: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t434;
    *(uint8_t*)0x7fff001feec6 = t435;
    *(uint8_t*)0x7fff001feec5 = t436;
    *(uint8_t*)0x7fff001feec4 = t437;
    *(uint8_t*)0x7fff001feec3 = t438;
    *(uint8_t*)0x7fff001feec2 = t439;
    *(uint8_t*)0x7fff001feec1 = t440;
    *(uint64_t*)0x7fff001feec0 = v6677;

    // 0x180ecd540: mov qword ptr [r12 + 0x88], r11
    *(uint64_t*)0x7fff001feec8 = v6766;

    // 0x180ecd56a: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v6402;

    // 0x180ecd59a: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t441;
    *(uint8_t*)0x7fff001feee6 = t442;
    *(uint8_t*)0x7fff001feee5 = t443;
    *(uint8_t*)0x7fff001feee4 = t444;
    *(uint8_t*)0x7fff001feee3 = t445;
    *(uint8_t*)0x7fff001feee2 = t446;
    *(uint8_t*)0x7fff001feee1 = t447;
    *(uint64_t*)0x7fff001feee0 = v6858;

    // 0x180ecd5ea: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t448;
    *(uint8_t*)0x7fff001feefe = t449;
    *(uint8_t*)0x7fff001feefd = t450;
    *(uint8_t*)0x7fff001feefc = t451;
    *(uint8_t*)0x7fff001feefb = t452;
    *(uint8_t*)0x7fff001feefa = t453;
    *(uint8_t*)0x7fff001feef9 = t454;
    *(uint64_t*)0x7fff001feef8 = v6943;

    // 0x180ecd61a: mov qword ptr [r12 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v7005;

    // 0x180ecd666: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
    *(uint64_t*)0x7fff001fef30 = v7096;

    // 0x180ecd6a1: mov qword ptr [r12 + 0xf8], r9
    *(uint64_t*)0x7fff001fef38 = v7181;

    // 0x180ecd6d5: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
    *(uint64_t*)0x7fff001fef60 = v7244;

    // 0x180ecd775: mov ebx, r11d
    *(bytes<0>*)<sym> = t469;

    // 0x180ecd7a2: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t470;
    *(uint8_t*)0x7fff001fef7e = t471;
    *(uint8_t*)0x7fff001fef7d = t472;
    *(uint8_t*)0x7fff001fef7c = t473;
    *(uint8_t*)0x7fff001fef7b = t474;
    *(uint8_t*)0x7fff001fef7a = t475;
    *(uint8_t*)0x7fff001fef79 = t476;
    *(uint64_t*)0x7fff001fef78 = v7331;

    // 0x180ecd7c9: cmp bl, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x180ecd7d4: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x180ecd7db: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v7483;

    // 0x180ecd7e3: mov eax, edi
    *(bytes<0>*)<sym> = t477;

    // 0x180ecd7e8: mov ebx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x180ecd808: cmp bl, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x180ecd80e: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v7491;

    // 0x180ecd81c: test r10b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x180ecd828: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ecd873: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7841;

    // 0x180ecd89a: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t479;
    *(uint8_t*)0x7fff001fefbe = t480;
    *(uint8_t*)0x7fff001fefbd = t481;
    *(uint8_t*)0x7fff001fefbc = t482;
    *(uint8_t*)0x7fff001fefbb = t483;
    *(uint8_t*)0x7fff001fefba = t484;
    *(uint8_t*)0x7fff001fefb9 = t485;
    *(uint64_t*)0x7fff001fefb8 = v7885;

    // 0x180ecd935: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8059;

    // 0x180ecd98a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8149;

    // 0x180ecd9ae: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8190;

    // 0x1804027ec: call 0x18006d4d4
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x27;
    *(uint64_t*)0x7fff001feff8 = 0x1804027f1;

    // 0x18006d4d4: push r15
    *(uint8_t*)0x7fff001feff7 = t486;
    *(uint8_t*)0x7fff001feff6 = t487;
    *(uint8_t*)0x7fff001feff5 = t488;
    *(uint8_t*)0x7fff001feff4 = t489;
    *(uint8_t*)0x7fff001feff3 = t490;
    *(uint8_t*)0x7fff001feff2 = t491;
    *(uint8_t*)0x7fff001feff1 = t492;
    *(uint64_t*)0x7fff001feff0 = v8387;

    // 0x18006d4d6: push r14
    *(uint8_t*)0x7fff001fefef = t493;
    *(uint8_t*)0x7fff001fefee = t494;
    *(uint8_t*)0x7fff001fefed = t495;
    *(uint8_t*)0x7fff001fefec = t496;
    *(uint8_t*)0x7fff001fefeb = t497;
    *(uint8_t*)0x7fff001fefea = t498;
    *(uint8_t*)0x7fff001fefe9 = t499;
    *(uint64_t*)0x7fff001fefe8 = v8391;

    // 0x18006d4d8: push r13
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v8411;

    // 0x18006d4da: push r12
    *(uint64_t*)0x7fff001fefd8 = v8401;

    // 0x18006d4dc: push rsi
    *(uint8_t*)0x7fff001fefd7 = t507;
    *(uint8_t*)0x7fff001fefd6 = t508;
    *(uint8_t*)0x7fff001fefd5 = t509;
    *(uint8_t*)0x7fff001fefd4 = t510;
    *(uint8_t*)0x7fff001fefd3 = t511;
    *(uint8_t*)0x7fff001fefd2 = t512;
    *(uint8_t*)0x7fff001fefd1 = t513;
    *(uint64_t*)0x7fff001fefd0 = v8407;

    // 0x18006d4dd: push rdi
    *(uint8_t*)0x7fff001fefcf = t514;
    *(uint8_t*)0x7fff001fefce = t515;
    *(uint8_t*)0x7fff001fefcd = t516;
    *(uint8_t*)0x7fff001fefcc = t517;
    *(uint8_t*)0x7fff001fefcb = t518;
    *(uint8_t*)0x7fff001fefca = t519;
    *(uint8_t*)0x7fff001fefc9 = t520;
    *(uint64_t*)0x7fff001fefc8 = v8365;

    // 0x18006d4de: push rbp
    *(uint8_t*)0x7fff001fefc7 = t521;
    *(uint8_t*)0x7fff001fefc6 = t522;
    *(uint8_t*)0x7fff001fefc5 = t523;
    *(uint8_t*)0x7fff001fefc4 = t524;
    *(uint8_t*)0x7fff001fefc3 = t525;
    *(uint8_t*)0x7fff001fefc2 = t526;
    *(uint8_t*)0x7fff001fefc1 = t527;
    *(uint64_t*)0x7fff001fefc0 = v8421;

    // 0x18006d4df: push rbx
    *(uint8_t*)0x7fff001fefbf = t528;
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbd = t530;
    *(uint8_t*)0x7fff001fefbc = t531;
    *(uint8_t*)0x7fff001fefbb = t532;
    *(uint8_t*)0x7fff001fefba = t533;
    *(uint8_t*)0x7fff001fefb9 = t534;
    *(uint64_t*)0x7fff001fefb8 = v8399;

    // 0x18006d50f: test r14, r14
    *(bytes<0>*)<sym> = v8547;

    // 0x1804027f9: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x27;
    *(uint64_t*)0x7fff001fee38 = 0x1804027fe;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
    *(uint64_t*)0x7fff001fee48 = v8609;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8419;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8678;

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
    *(uint64_t*)0x7fff001fee78 = v8579;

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
    *(uint64_t*)0x7fff001fee28 = v8692;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t542;
    *(uint8_t*)0x7fff001fee26 = t543;
    *(uint8_t*)0x7fff001fee25 = t544;
    *(uint8_t*)0x7fff001fee24 = t545;
    *(uint8_t*)0x7fff001fee23 = t546;
    *(uint8_t*)0x7fff001fee22 = t547;
    *(uint8_t*)0x7fff001fee21 = t548;
    *(uint64_t*)0x7fff001fee20 = v8603;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8803;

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
    *(uint64_t*)0x7fff001feeb8 = v8572;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8553;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v8383;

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
    *(uint8_t*)0x7fff001feee7 = t549;
    *(uint8_t*)0x7fff001feee6 = t550;
    *(uint8_t*)0x7fff001feee5 = t551;
    *(uint8_t*)0x7fff001feee4 = t552;
    *(uint8_t*)0x7fff001feee3 = t553;
    *(uint8_t*)0x7fff001feee2 = t554;
    *(uint8_t*)0x7fff001feee1 = t555;
    *(uint64_t*)0x7fff001feee0 = v8624;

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
    *(uint8_t*)0x7fff001feeff = t556;
    *(uint8_t*)0x7fff001feefe = t557;
    *(uint8_t*)0x7fff001feefd = t558;
    *(uint8_t*)0x7fff001feefc = t559;
    *(uint8_t*)0x7fff001feefb = t560;
    *(uint8_t*)0x7fff001feefa = t561;
    *(uint8_t*)0x7fff001feef9 = t562;
    *(uint64_t*)0x7fff001feef8 = v8621;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8819;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8967;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8393;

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
    *(uint8_t*)0x7fff001fef37 = t563;
    *(uint8_t*)0x7fff001fef36 = t564;
    *(uint8_t*)0x7fff001fef35 = t565;
    *(uint8_t*)0x7fff001fef34 = t566;
    *(uint8_t*)0x7fff001fef33 = t567;
    *(uint8_t*)0x7fff001fef32 = t568;
    *(uint8_t*)0x7fff001fef31 = t569;
    *(uint64_t*)0x7fff001fef30 = v8816;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v8615;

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
    *(uint8_t*)0x7fff001fef67 = t570;
    *(uint8_t*)0x7fff001fef66 = t571;
    *(uint8_t*)0x7fff001fef65 = t572;
    *(uint8_t*)0x7fff001fef64 = t573;
    *(uint8_t*)0x7fff001fef63 = t574;
    *(uint8_t*)0x7fff001fef62 = t575;
    *(uint8_t*)0x7fff001fef61 = t576;
    *(uint64_t*)0x7fff001fef60 = v8612;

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
    *(uint8_t*)0x7fff001fef7f = t577;
    *(uint8_t*)0x7fff001fef7e = t578;
    *(uint8_t*)0x7fff001fef7d = t579;
    *(uint8_t*)0x7fff001fef7c = t580;
    *(uint8_t*)0x7fff001fef7b = t581;
    *(uint8_t*)0x7fff001fef7a = t582;
    *(uint8_t*)0x7fff001fef79 = t583;
    *(uint64_t*)0x7fff001fef78 = v8618;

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
    *(uint64_t*)0x7fff001fefb0 = v8980;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t584;
    *(uint8_t*)0x7fff001fefbe = t585;
    *(uint8_t*)0x7fff001fefbd = t586;
    *(uint8_t*)0x7fff001fefbc = t587;
    *(uint8_t*)0x7fff001fefbb = t588;
    *(uint8_t*)0x7fff001fefba = t589;
    *(uint8_t*)0x7fff001fefb9 = t590;
    *(uint64_t*)0x7fff001fefb8 = v8606;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8425;

    // 0x180402808: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9246;

    // 0x180d09e3d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9279;

    // 0x180d09e4b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9298;

    // 0x180d09e5d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9311;

    // 0x180d09e6f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v9324;

    // 0x180d09e84: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v9339;

    // 0x1808f516c: push rbp
    *(uint8_t*)0x7fff001fee37 = t584;
    *(uint8_t*)0x7fff001fee36 = t585;
    *(uint8_t*)0x7fff001fee35 = t586;
    *(uint8_t*)0x7fff001fee34 = t587;
    *(uint8_t*)0x7fff001fee33 = t588;
    *(uint8_t*)0x7fff001fee32 = t589;
    *(uint8_t*)0x7fff001fee31 = t590;
    *(uint64_t*)0x7fff001fee30 = v8606;

    // 0x1808f51bb: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xb9c11dcb2e7a1af3;

    // 0x1808f51ce: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xb9c11dcb2e7a1af4;

    // 0x1808f51d5: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v9472;

    // 0x1808f51e5: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x13fa1fdb2bb97236;

    // 0x1808f51f2: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v9511;

    // 0x1808f5205: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x13fa1fdb2bb97235;

    // 0x1808f520b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9541;

    // 0x1808f5227: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t591;
    *(uint8_t*)0x7fff001fed8e = t592;
    *(uint8_t*)0x7fff001fed8d = t593;
    *(uint8_t*)0x7fff001fed8c = t594;
    *(uint8_t*)0x7fff001fed8b = t595;
    *(uint8_t*)0x7fff001fed8a = t596;
    *(uint8_t*)0x7fff001fed89 = t597;
    *(uint64_t*)0x7fff001fed88 = v9585;

    // 0x1808f523c: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v9600;

    // 0x1808f5248: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v9613;

    // 0x1808f5254: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9626;

    // 0x1808f5260: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v9639;

    // 0x1808f526f: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v9652;

    // 0x1808f527e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t598;
    *(uint8_t*)0x7fff001fecc6 = t599;
    *(uint8_t*)0x7fff001fecc5 = t600;
    *(uint8_t*)0x7fff001fecc4 = t601;
    *(uint8_t*)0x7fff001fecc3 = t602;
    *(uint8_t*)0x7fff001fecc2 = t603;
    *(uint8_t*)0x7fff001fecc1 = t604;
    *(uint64_t*)0x7fff001fecc0 = v9665;

    // 0x1808f528d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t605;
    *(uint8_t*)0x7fff001fecb6 = t606;
    *(uint8_t*)0x7fff001fecb5 = t607;
    *(uint8_t*)0x7fff001fecb4 = t608;
    *(uint8_t*)0x7fff001fecb3 = t609;
    *(uint8_t*)0x7fff001fecb2 = t610;
    *(uint8_t*)0x7fff001fecb1 = t611;
    *(uint64_t*)0x7fff001fecb0 = v9678;

    // 0x1808f529c: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v9691;

    // 0x1808f52ab: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t612;
    *(uint8_t*)0x7fff001fed76 = t613;
    *(uint8_t*)0x7fff001fed75 = t614;
    *(uint8_t*)0x7fff001fed74 = t615;
    *(uint8_t*)0x7fff001fed73 = t616;
    *(uint8_t*)0x7fff001fed72 = t617;
    *(uint8_t*)0x7fff001fed71 = t618;
    *(uint64_t*)0x7fff001fed70 = v9704;

    // 0x1808f52ba: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v9717;

    // 0x1808f52c9: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t619;
    *(uint8_t*)0x7fff001fee16 = t620;
    *(uint8_t*)0x7fff001fee15 = t621;
    *(uint8_t*)0x7fff001fee14 = t622;
    *(uint8_t*)0x7fff001fee13 = t623;
    *(uint8_t*)0x7fff001fee12 = t624;
    *(uint8_t*)0x7fff001fee11 = t625;
    *(uint64_t*)0x7fff001fee10 = v9730;

    // 0x1808f52dd: mov qword ptr [rbp - 0x1a0], r10
    *(uint64_t*)0x7fff001fec90 = v9745;

    // 0x1808f52e4: mov qword ptr [rbp - 0x188], r12
    *(uint64_t*)0x7fff001feca8 = v9242;

    // 0x1808f52f3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t626;
    *(uint8_t*)0x7fff001fee26 = t627;
    *(uint8_t*)0x7fff001fee25 = t628;
    *(uint8_t*)0x7fff001fee24 = t629;
    *(uint8_t*)0x7fff001fee23 = t630;
    *(uint8_t*)0x7fff001fee22 = t631;
    *(uint8_t*)0x7fff001fee21 = t632;
    *(uint64_t*)0x7fff001fee20 = v9769;

    // 0x1808f52ff: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v9782;

    // 0x1808f530e: mov qword ptr [rbp - 0x1a8], r10
    *(uint64_t*)0x7fff001fec88 = v9795;

    // 0x1808f531d: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v9808;

    // 0x1808f532c: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v9821;

    // 0x1808f5341: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v9836;

    // 0x1808f5380: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v9900;

    // 0x1808f539b: cmp r14, r9
    *(bytes<0>*)<sym> = 0x8bba45338232beee;

    // 0x1808f53d7: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fec77 = t598;
    *(uint8_t*)0x7fff001fec76 = t599;
    *(uint8_t*)0x7fff001fec75 = t600;
    *(uint8_t*)0x7fff001fec74 = t601;
    *(uint8_t*)0x7fff001fec73 = t602;
    *(uint8_t*)0x7fff001fec72 = t603;
    *(uint8_t*)0x7fff001fec71 = t604;
    *(uint64_t*)0x7fff001fec70 = v9665;

    // 0x1808f540f: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fec77 = t605;
    *(uint8_t*)0x7fff001fec76 = t606;
    *(uint8_t*)0x7fff001fec75 = t607;
    *(uint8_t*)0x7fff001fec74 = t608;
    *(uint8_t*)0x7fff001fec73 = t609;
    *(uint8_t*)0x7fff001fec72 = t610;
    *(uint8_t*)0x7fff001fec71 = t611;
    *(uint64_t*)0x7fff001fec70 = v9678;

    // 0x1808f5447: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fec77 = t633;
    *(uint8_t*)0x7fff001fec76 = t634;
    *(uint8_t*)0x7fff001fec75 = t635;
    *(uint8_t*)0x7fff001fec74 = t636;
    *(uint8_t*)0x7fff001fec73 = t637;
    *(uint8_t*)0x7fff001fec72 = t638;
    *(uint8_t*)0x7fff001fec71 = t639;
    *(uint64_t*)0x7fff001fec70 = v9743;

    // 0x1808f547f: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001fec70 = v9717;

    // 0x1808f54bb: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fec77 = t640;
    *(uint8_t*)0x7fff001fec76 = t641;
    *(uint8_t*)0x7fff001fec75 = t642;
    *(uint8_t*)0x7fff001fec74 = t643;
    *(uint8_t*)0x7fff001fec73 = t644;
    *(uint8_t*)0x7fff001fec72 = t645;
    *(uint8_t*)0x7fff001fec71 = t646;
    *(uint64_t*)0x7fff001fec70 = v10237;

    // 0x1808f54f3: mov qword ptr [rsi + rdx], r13
    *(uint8_t*)0x7fff001fec77 = t591;
    *(uint8_t*)0x7fff001fec76 = t592;
    *(uint8_t*)0x7fff001fec75 = t593;
    *(uint8_t*)0x7fff001fec74 = t594;
    *(uint8_t*)0x7fff001fec73 = t595;
    *(uint8_t*)0x7fff001fec72 = t596;
    *(uint8_t*)0x7fff001fec71 = t597;
    *(uint64_t*)0x7fff001fec70 = v9585;

    // 0x1808f554b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10402;

    // 0x1808f5579: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v10462;

    // 0x1808f55b6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10524;

    // 0x1808f55d7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb3 = 0xd0;
    *(uint8_t*)0x7fff001fedb2 = 0x83;
    *(uint8_t*)0x7fff001fedb1 = 0x9b;
    *(uint64_t*)0x7fff001fedb0 = v10554;

    // 0x1808f55e8: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x46;
    *(uint8_t*)0x7fff001fede6 = 0x1d;
    *(uint8_t*)0x7fff001fede5 = 0xd8;
    *(uint8_t*)0x7fff001fede4 = 0x57;
    *(uint64_t*)0x7fff001fede0 = v9402;

    // 0x1808f5617: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v10635;

    // 0x1808f564e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10699;

    // 0x1808f567e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10751;

    // 0x1808f5692: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10770;

    // 0x1808f56a0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10797;

    // 0x1808f56b4: cmp r13, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f56bf: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f56d0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10889;

    // 0x1808f5705: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10952;

    // 0x1808f5743: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5757: mov qword ptr [r9 + r8], r11
    *(uint8_t*)0x7fff001fec77 = t647;
    *(uint8_t*)0x7fff001fec76 = t648;
    *(uint8_t*)0x7fff001fec75 = t649;
    *(uint8_t*)0x7fff001fec74 = t650;
    *(uint8_t*)0x7fff001fec73 = t651;
    *(uint8_t*)0x7fff001fec72 = t652;
    *(uint8_t*)0x7fff001fec71 = t653;
    *(uint64_t*)0x7fff001fec70 = v11054;

    // 0x1808f575d: cmp r13, rsi
    *(bytes<0>*)<sym> = v11012;

    // 0x1808f5778: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v11117;

    // 0x1808f57af: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v11180;

    // 0x1808f57e3: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v10817;

    // 0x1808f57f5: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f57fd: cmp r9, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5814: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v11331;

    // 0x1808f583f: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v10950;

    // 0x1808f584c: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v11401;

    // 0x1808f5874: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v11441;

    // 0x1808f58a9: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f58b3: cmp r8, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v11476;

    // 0x1808f58d1: mov qword ptr [rax + r8], rcx
    *(uint8_t*)0x7fff001fec77 = t654;
    *(uint8_t*)0x7fff001fec76 = t655;
    *(uint8_t*)0x7fff001fec75 = t656;
    *(uint8_t*)0x7fff001fec74 = t657;
    *(uint8_t*)0x7fff001fec73 = t658;
    *(uint8_t*)0x7fff001fec72 = t659;
    *(uint8_t*)0x7fff001fec71 = t660;
    *(uint64_t*)0x7fff001fec70 = v11543;

    // 0x1808f58e5: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v11581;

    // 0x1808f593f: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v11682;

    // 0x1808f5a43: cmp r9, rax
    *(bytes<0>*)<sym> = t661;

    // 0x1808f5a49: and ecx, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x1808f5a5a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12021;

    // 0x1808f5ade: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t663;
    *(uint8_t*)0x7fff001fee1e = t664;
    *(uint8_t*)0x7fff001fee1d = t665;
    *(uint8_t*)0x7fff001fee1c = t666;
    *(uint8_t*)0x7fff001fee1b = t667;
    *(uint8_t*)0x7fff001fee1a = t668;
    *(uint8_t*)0x7fff001fee19 = t669;
    *(uint64_t*)0x7fff001fee18 = v12167;

    // 0x1808f5af7: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12209;

    // 0x1808f5b31: movups xmmword ptr [rcx + rsi], xmm0
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x1808f5b44: mov qword ptr [rsi + r11], rcx
    *(uint64_t*)0x7fff001fec70 = v12287;

    // 0x1808f5b9e: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v12396;

    // 0x1808f5bae: mov dword ptr [rbp - 8], r12d
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1808f5bd9: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1808f5be3: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5c71: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa557bbc04c69a6af;

    // 0x1808f5cb5: mov qword ptr [rcx + r15], r11
    *(uint64_t*)0x7fff001fec70 = v12285;

    // 0x1808f5ccd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbee46a11008c100a;

    // 0x1808f5d1a: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x95c9d9054b30e6b;

    // 0x1808f5d29: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v12883;

    // 0x1808f5d30: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v12574;

    // 0x1808f5d3b: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5d5c: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5d6a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5d8a: cmp r8w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f5d96: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1808f5d9e: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1808f5db7: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v13083;

    // 0x1808f5dd5: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v13117;

    // 0x1808f5de0: mov dword ptr [rbp - 0xc4], edx
    *(uint32_t*)0x7fff001fed6c = 0x63;

    // 0x1808f5e08: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x1808f5e0e: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x63;

    // 0x1808f5e28: mov qword ptr [rax + rdx], rdi
    *(uint64_t*)0x7fff001fec70 = v13246;

    // 0x1808f5e2c: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffe00201;

    // 0x1808f5e3f: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1808f5e74: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v13345;

    // 0x1808f5e80: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v13365;

    // 0x1808f5f67: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13632;

    // 0x1808f5fb5: mov qword ptr [rcx + r10], rbx
    *(uint64_t*)0x7fff001fec70 = v13711;

    // 0x1808f5fbc: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v13724;

    // 0x1808f5fca: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v13753;

    // 0x1808f60b3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14027;

    // 0x1808f6102: mov qword ptr [rcx + r12], r10
    *(uint64_t*)0x7fff001fec70 = v14099;

    // 0x1808f611d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x747b32e6b2418d0a;

    // 0x1808f615e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v14211;

    // 0x1808f61a8: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v14160;

    // 0x1808f61b3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t670;
    *(uint8_t*)0x7fff001fee1e = t671;
    *(uint8_t*)0x7fff001fee1d = t672;
    *(uint8_t*)0x7fff001fee1c = t673;
    *(uint8_t*)0x7fff001fee1b = t674;
    *(uint8_t*)0x7fff001fee1a = t675;
    *(uint8_t*)0x7fff001fee19 = t676;
    *(uint64_t*)0x7fff001fee18 = v14348;

    // 0x1808f61f6: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f6215: mov qword ptr [rdi + r8], r9
    *(uint64_t*)0x7fff001fec70 = v14452;

    // 0x1808f621b: cmp rdx, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v14408;

    // 0x1808f6281: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v14590;

    // 0x1808f62b1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x63;

    // 0x1808f62b8: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x1808f62db: cmp dword ptr [rbp - 0xc4], 0x63
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f62fc: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f6313: mov qword ptr [rdi + rcx], rbx
    *(uint64_t*)0x7fff001fec70 = v14369;

    // 0x1808f639f: cmp qword ptr [rbp - 0x128], 0
    *(bytes<0>*)<sym> = v12396;

    // 0x1808f63df: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v15051;

    // 0x1808f6405: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v15093;

    // 0x1808f64e8: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15405;

    // 0x1808f6515: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f6527: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f6535: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t677;
    *(uint8_t*)0x7fff001fee46 = t678;
    *(uint8_t*)0x7fff001fee45 = t679;
    *(uint8_t*)0x7fff001fee44 = t680;
    *(uint8_t*)0x7fff001fee43 = t681;
    *(uint8_t*)0x7fff001fee42 = t682;
    *(uint8_t*)0x7fff001fee41 = t683;
    *(uint64_t*)0x7fff001fee40 = v15498;

    // 0x1808f6539: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t684;
    *(uint8_t*)0x7fff001fee4e = t685;
    *(uint8_t*)0x7fff001fee4d = t686;
    *(uint8_t*)0x7fff001fee4c = t687;
    *(uint8_t*)0x7fff001fee4b = t688;
    *(uint8_t*)0x7fff001fee4a = t689;
    *(uint8_t*)0x7fff001fee49 = t690;
    *(uint64_t*)0x7fff001fee48 = v14620;

    // 0x1808f653e: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x80;
    *(uint8_t*)0x7fff001fee7e = 0x39;
    *(uint8_t*)0x7fff001fee7d = 0xba;
    *(uint8_t*)0x7fff001fee7c = 0xec;
    *(uint8_t*)0x7fff001fee7b = 0x46;
    *(uint8_t*)0x7fff001fee7a = 0x2b;
    *(uint8_t*)0x7fff001fee79 = 0x9a;
    *(uint64_t*)0x7fff001fee78 = v14956;

    // 0x1808f6543: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v15362;

    // 0x1808f6548: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = 0x94;
    *(uint8_t*)0x7fff001feec6 = 0xd0;
    *(uint8_t*)0x7fff001feec5 = 0x49;
    *(uint8_t*)0x7fff001feec4 = 0xbb;
    *(uint8_t*)0x7fff001feec3 = 0x13;
    *(uint8_t*)0x7fff001feec2 = 0x31;
    *(uint8_t*)0x7fff001feec1 = 0x11;
    *(uint64_t*)0x7fff001feec0 = v15214;

    // 0x1808f6550: mov qword ptr [r12 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15292;

    // 0x1808f6558: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t691;
    *(uint8_t*)0x7fff001feee6 = t692;
    *(uint8_t*)0x7fff001feee5 = t693;
    *(uint8_t*)0x7fff001feee4 = t694;
    *(uint8_t*)0x7fff001feee3 = t695;
    *(uint8_t*)0x7fff001feee2 = t696;
    *(uint8_t*)0x7fff001feee1 = t697;
    *(uint64_t*)0x7fff001feee0 = v15435;

    // 0x1808f65c9: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t698;
    *(uint8_t*)0x7fff001feefe = t699;
    *(uint8_t*)0x7fff001feefd = t700;
    *(uint8_t*)0x7fff001feefc = t701;
    *(uint8_t*)0x7fff001feefb = t702;
    *(uint8_t*)0x7fff001feefa = t703;
    *(uint8_t*)0x7fff001feef9 = t704;
    *(uint64_t*)0x7fff001feef8 = v15697;

    // 0x1808f662a: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15788;

    // 0x1808f66c8: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v15965;

    // 0x1808f6749: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v16114;

    // 0x1808f67ec: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f67f9: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808f67fe: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t712;
    *(uint8_t*)0x7fff001fef3e = t713;
    *(uint8_t*)0x7fff001fef3d = t714;
    *(uint8_t*)0x7fff001fef3c = t715;
    *(uint8_t*)0x7fff001fef3b = t716;
    *(uint8_t*)0x7fff001fef3a = t717;
    *(uint8_t*)0x7fff001fef39 = t718;
    *(uint64_t*)0x7fff001fef38 = v16228;

    // 0x1808f6895: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16535;

    // 0x1808f68b6: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16570;

    // 0x1808f696c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0xe5;
    *(uint8_t*)0x7fff001fefdc = 0x7f;
    *(uint8_t*)0x7fff001fefdb = 0xac;
    *(uint8_t*)0x7fff001fefda = 0x42;
    *(uint8_t*)0x7fff001fefd9 = 0xcb;
    *(uint64_t*)0x7fff001fefd8 = v16784;

    // 0x1808f69d2: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3d;
    *(uint8_t*)0x7fff001fefe1 = 0xb0;
    *(uint64_t*)0x7fff001fefe0 = v16887;

    // 0x1808f69fc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xf5;
    *(uint8_t*)0x7fff001fefee = 0x64;
    *(uint8_t*)0x7fff001fefed = 0xf;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x89;
    *(uint8_t*)0x7fff001fefea = 0xda;
    *(uint8_t*)0x7fff001fefe9 = 0x10;
    *(uint64_t*)0x7fff001fefe8 = v16922;

    // 0x1808f6a3c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xd9;
    *(uint8_t*)0x7fff001feff6 = 0x9f;
    *(uint8_t*)0x7fff001feff5 = 0xed;
    *(uint8_t*)0x7fff001feff4 = 0x17;
    *(uint8_t*)0x7fff001feff3 = 0xda;
    *(uint8_t*)0x7fff001feff2 = 0xc;
    *(uint8_t*)0x7fff001feff1 = 0xe5;
    *(uint64_t*)0x7fff001feff0 = v16987;

    // 0x1809a3c46: push rbp
    *(uint8_t*)0x7fff001fee37 = t719;
    *(uint8_t*)0x7fff001fee36 = t720;
    *(uint8_t*)0x7fff001fee35 = t721;
    *(uint8_t*)0x7fff001fee34 = t722;
    *(uint8_t*)0x7fff001fee33 = t723;
    *(uint8_t*)0x7fff001fee32 = t724;
    *(uint8_t*)0x7fff001fee31 = t725;
    *(uint64_t*)0x7fff001fee30 = v17182;

    // 0x1809a3c55: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t726;
    *(uint8_t*)0x7fff001fec66 = t727;
    *(uint8_t*)0x7fff001fec65 = t728;
    *(uint8_t*)0x7fff001fec64 = t729;
    *(uint8_t*)0x7fff001fec63 = t730;
    *(uint8_t*)0x7fff001fec62 = t731;
    *(uint8_t*)0x7fff001fec61 = t732;
    *(uint64_t*)0x7fff001fec60 = v17209;

    // 0x1809a3c61: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t733;
    *(uint8_t*)0x7fff001fecd6 = t734;
    *(uint8_t*)0x7fff001fecd5 = t735;
    *(uint8_t*)0x7fff001fecd4 = t736;
    *(uint8_t*)0x7fff001fecd3 = t737;
    *(uint8_t*)0x7fff001fecd2 = t738;
    *(uint8_t*)0x7fff001fecd1 = t739;
    *(uint64_t*)0x7fff001fecd0 = v17222;

    // 0x1809a3c6d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x80;
    *(uint8_t*)0x7fff001fecce = 0x39;
    *(uint8_t*)0x7fff001feccd = 0xba;
    *(uint8_t*)0x7fff001feccc = 0xec;
    *(uint8_t*)0x7fff001feccb = 0x46;
    *(uint8_t*)0x7fff001fecca = 0x2b;
    *(uint8_t*)0x7fff001fecc9 = 0x9a;
    *(uint64_t*)0x7fff001fecc8 = v17235;

    // 0x1809a3c90: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe22fb28840b2221;

    // 0x1809a3c96: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17269;

    // 0x1809a3ca9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfe22fb28840b2222;

    // 0x1809a3cfe: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x1;
    *(uint8_t*)0x7fff001febd3 = 0x7f;
    *(uint8_t*)0x7fff001febd2 = 0xff;
    *(uint8_t*)0x7fff001febd1 = 0xb6;
    *(uint64_t*)0x7fff001febd0 = v17363;

    // 0x1809a3d11: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x94;
    *(uint8_t*)0x7fff001fecc6 = 0xd0;
    *(uint8_t*)0x7fff001fecc5 = 0x49;
    *(uint8_t*)0x7fff001fecc4 = 0xbb;
    *(uint8_t*)0x7fff001fecc3 = 0x13;
    *(uint8_t*)0x7fff001fecc2 = 0x31;
    *(uint8_t*)0x7fff001fecc1 = 0x11;
    *(uint64_t*)0x7fff001fecc0 = v17380;

    // 0x1809a3d20: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17393;

    // 0x1809a3d2f: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t740;
    *(uint8_t*)0x7fff001fecbe = t741;
    *(uint8_t*)0x7fff001fecbd = t742;
    *(uint8_t*)0x7fff001fecbc = t743;
    *(uint8_t*)0x7fff001fecbb = t744;
    *(uint8_t*)0x7fff001fecba = t745;
    *(uint8_t*)0x7fff001fecb9 = t746;
    *(uint64_t*)0x7fff001fecb8 = v17406;

    // 0x1809a3d3e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17419;

    // 0x1809a3d4d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t747;
    *(uint8_t*)0x7fff001fecb6 = t748;
    *(uint8_t*)0x7fff001fecb5 = t749;
    *(uint8_t*)0x7fff001fecb4 = t750;
    *(uint8_t*)0x7fff001fecb3 = t751;
    *(uint8_t*)0x7fff001fecb2 = t752;
    *(uint8_t*)0x7fff001fecb1 = t753;
    *(uint64_t*)0x7fff001fecb0 = v17432;

    // 0x1809a3d5c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t754;
    *(uint8_t*)0x7fff001fedfe = t755;
    *(uint8_t*)0x7fff001fedfd = t756;
    *(uint8_t*)0x7fff001fedfc = t757;
    *(uint8_t*)0x7fff001fedfb = t758;
    *(uint8_t*)0x7fff001fedfa = t759;
    *(uint8_t*)0x7fff001fedf9 = t760;
    *(uint64_t*)0x7fff001fedf8 = v17445;

    // 0x1809a3d68: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t761;
    *(uint8_t*)0x7fff001fecae = t762;
    *(uint8_t*)0x7fff001fecad = t763;
    *(uint8_t*)0x7fff001fecac = t764;
    *(uint8_t*)0x7fff001fecab = t765;
    *(uint8_t*)0x7fff001fecaa = t766;
    *(uint8_t*)0x7fff001feca9 = t767;
    *(uint64_t*)0x7fff001feca8 = v17458;

    // 0x1809a3d77: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v17471;

    // 0x1809a3d86: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = t768;
    *(uint8_t*)0x7fff001febde = t769;
    *(uint8_t*)0x7fff001febdd = t770;
    *(uint8_t*)0x7fff001febdc = t771;
    *(uint8_t*)0x7fff001febdb = t772;
    *(uint8_t*)0x7fff001febda = t773;
    *(uint8_t*)0x7fff001febd9 = t774;
    *(uint64_t*)0x7fff001febd8 = v17484;

    // 0x1809a3d95: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17497;

    // 0x1809a3d9c: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v17355;

    // 0x1809a3ddb: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v17559;

    // 0x1809a3e1a: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v17620;

    // 0x1809a3e59: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed90 = v17681;

    // 0x1809a3e6a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x2;
    *(uint64_t*)0x7fff001fed80 = v17332;

    // 0x1809a3eaa: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v17301;

    // 0x1809a3eb1: mov qword ptr [rdx + r9], rax
    *(uint8_t*)0x7fff001fed97 = 0xe;
    *(uint8_t*)0x7fff001fed96 = 0x1b;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0x41;
    *(uint8_t*)0x7fff001fed93 = 0xa;
    *(uint8_t*)0x7fff001fed92 = 0x89;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v17773;

    // 0x1809a3ef8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x52238d9a2f5359e7;

    // 0x1809a3efe: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17870;

    // 0x1809a3f0e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x52238d9a2f5359e8;

    // 0x1809a3f17: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17900;

    // 0x1809a3f21: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v17248;

    // 0x1809a3f45: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v17956;

    // 0x1809a3f4c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x99;
    *(uint8_t*)0x7fff001fee0e = 0x4;
    *(uint8_t*)0x7fff001fee0d = 0xe5;
    *(uint8_t*)0x7fff001fee0c = 0x7f;
    *(uint8_t*)0x7fff001fee0b = 0xac;
    *(uint8_t*)0x7fff001fee0a = 0x42;
    *(uint8_t*)0x7fff001fee09 = 0xcb;
    *(uint64_t*)0x7fff001fee08 = v17250;

    // 0x1809a3f5a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xff;
    *(uint8_t*)0x7fff001fed76 = 0xff;
    *(uint8_t*)0x7fff001fed75 = 0xff;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0xff;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v17989;

    // 0x1809a3f64: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v15496;

    // 0x1809a3f78: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v18029;

    // 0x1809a3fd5: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x90;
    *(uint8_t*)0x7fff001fed2a = 0x6;
    *(uint8_t*)0x7fff001fed29 = 0x45;
    *(uint64_t*)0x7fff001fed28 = v18120;

    // 0x1809a4009: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x1;
    *(uint8_t*)0x7fff001fec80 = 0xb0;
    *(uint32_t*)0x7fff001fec80 = 0x1b0;

    // 0x1809a401d: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x6c;
    *(uint8_t*)0x7fff001fec7e = 0x1d;
    *(uint8_t*)0x7fff001fec7d = 0x25;
    *(uint8_t*)0x7fff001fec7c = 0xf5;
    *(uint8_t*)0x7fff001fec7b = 0x19;
    *(uint8_t*)0x7fff001fec7a = 0x8a;
    *(uint8_t*)0x7fff001fec79 = 0xa2;
    *(uint64_t*)0x7fff001fec78 = v18112;

    // 0x1809a4028: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x3;
    *(uint8_t*)0x7fff001fed33 = 0x60;
    *(uint8_t*)0x7fff001fed32 = 0xe9;
    *(uint8_t*)0x7fff001fed31 = 0x2f;
    *(uint64_t*)0x7fff001fed30 = v18245;

    // 0x1809a4031: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x6755db3;

    // 0x1809a4049: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x1;
    *(uint64_t*)0x7fff001fed60 = v18215;

    // 0x1809a4054: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v18306;

    // 0x1809a4061: mov dword ptr [rbp - 0x7c], r11d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1809a406a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xf98aa24d;

    // 0x1809a4089: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v18405;

    // 0x1809a4097: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18430;

    // 0x1809a409e: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1f16d057;

    // 0x1809a40b2: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xe0e92fa9;

    // 0x1809a40bd: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1f16d057;

    // 0x1809a415f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18694;

    // 0x1809a4170: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x93;
    *(uint8_t*)0x7fff001fed4e = 0xe2;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0xa;
    *(uint8_t*)0x7fff001fed4b = 0xe6;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0x5f;
    *(uint64_t*)0x7fff001fed48 = v18560;

    // 0x1809a4199: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xa5;
    *(uint8_t*)0x7fff001fed16 = 0x66;
    *(uint8_t*)0x7fff001fed15 = 0xc0;
    *(uint8_t*)0x7fff001fed14 = 0x41;
    *(uint8_t*)0x7fff001fed13 = 0xb;
    *(uint8_t*)0x7fff001fed12 = 0x5c;
    *(uint8_t*)0x7fff001fed11 = 0xf3;
    *(uint64_t*)0x7fff001fed10 = v18656;

    // 0x1809a41b2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18803;

    // 0x1809a41fc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x96f997405088b9b8;

    // 0x1809a4202: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v18907;

    // 0x1809a4213: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18924;

    // 0x1809a42ed: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0xfa;
    *(uint8_t*)0x7fff001fee16 = 0x6c;
    *(uint8_t*)0x7fff001fee15 = 0x43;
    *(uint8_t*)0x7fff001fee14 = 0x15;
    *(uint64_t*)0x7fff001fee10 = v19146;

    // 0x1809a4318: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v19198;

    // 0x1809a4340: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19101;

    // 0x1809a4347: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v19261;

    // 0x1809a4375: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v19313;

    // 0x1809a43ae: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t775;
    *(uint8_t*)0x7fff001fed06 = t776;
    *(uint8_t*)0x7fff001fed05 = t777;
    *(uint8_t*)0x7fff001fed04 = t778;
    *(uint8_t*)0x7fff001fed03 = t779;
    *(uint8_t*)0x7fff001fed02 = t780;
    *(uint8_t*)0x7fff001fed01 = t781;
    *(uint64_t*)0x7fff001fed00 = v19386;

    // 0x1809a43bc: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v19407;

    // 0x1809a4416: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xe;
    *(uint8_t*)0x7fff001fed6e = 0x1b;
    *(uint8_t*)0x7fff001fed6d = 0x1;
    *(uint8_t*)0x7fff001fed6c = 0x41;
    *(uint8_t*)0x7fff001fed6b = 0xa;
    *(uint8_t*)0x7fff001fed6a = 0x89;
    *(uint8_t*)0x7fff001fed69 = 0x38;
    *(uint64_t*)0x7fff001fed68 = v19010;

    // 0x1809a442a: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x1affced4;

    // 0x1809a4430: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xf7829d96;

    // 0x1809a4461: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xffffebef;

    // 0x1809a446e: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1fffebef;

    // 0x1809a4482: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xb017a20;

    // 0x1809a44e7: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xfa;
    *(uint8_t*)0x7fff001fec56 = 0xdb;
    *(uint8_t*)0x7fff001fec55 = 0x48;
    *(uint8_t*)0x7fff001fec54 = 0xc7;
    *(uint8_t*)0x7fff001fec53 = 0xcc;
    *(uint8_t*)0x7fff001fec52 = 0xc8;
    *(uint8_t*)0x7fff001fec51 = 0xef;
    *(uint64_t*)0x7fff001fec50 = v19806;

    // 0x1809a44fe: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t782;
    *(uint8_t*)0x7fff001fedc6 = t783;
    *(uint8_t*)0x7fff001fedc5 = t784;
    *(uint8_t*)0x7fff001fedc4 = t785;
    *(uint8_t*)0x7fff001fedc3 = t786;
    *(uint8_t*)0x7fff001fedc2 = t787;
    *(uint8_t*)0x7fff001fedc1 = t788;
    *(uint64_t*)0x7fff001fedc0 = v19829;

    // 0x1809a4513: cmp rax, r9
    *(bytes<0>*)<sym> = t789;

    // 0x1809a4516: mov ecx, esi
    *(bytes<0>*)<sym> = t790;

    // 0x1809a4518: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t791;
    *(uint8_t*)0x7fff001fee2e = t792;
    *(uint8_t*)0x7fff001fee2d = t793;
    *(uint8_t*)0x7fff001fee2c = t794;
    *(uint8_t*)0x7fff001fee2b = t795;
    *(uint8_t*)0x7fff001fee2a = t796;
    *(uint8_t*)0x7fff001fee29 = t797;
    *(uint64_t*)0x7fff001fee28 = v19860;

    // 0x1809a451c: adc ecx, 0
    *(bytes<0>*)<sym> = t798;

    // 0x1809a4526: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t799;
    *(uint8_t*)0x7fff001fec46 = t800;
    *(uint8_t*)0x7fff001fec45 = t801;
    *(uint8_t*)0x7fff001fec44 = t802;
    *(uint8_t*)0x7fff001fec43 = t803;
    *(uint8_t*)0x7fff001fec42 = t804;
    *(uint8_t*)0x7fff001fec41 = t805;
    *(uint64_t*)0x7fff001fec40 = v19905;

    // 0x1809a4542: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v19937;

    // 0x1809a4557: mov dword ptr [rbp - 0x1ac], eax
    *(uint8_t*)0x7fff001fec87 = 0x38;
    *(uint8_t*)0x7fff001fec86 = 0x4d;
    *(uint8_t*)0x7fff001fec85 = 0x89;
    *(uint8_t*)0x7fff001fec84 = 0x10;
    *(uint32_t*)0x7fff001fec84 = 0x384d8910;

    // 0x1809a4564: cmp rax, 0xc
    *(bytes<0>*)<sym> = t806;

    // 0x1809a4568: mov ecx, esi
    *(bytes<0>*)<sym> = t790;

    // 0x1809a456a: adc ecx, 0
    *(bytes<0>*)<sym> = t807;

    // 0x1809a4577: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t808;
    *(uint8_t*)0x7fff001fec26 = t809;
    *(uint8_t*)0x7fff001fec25 = t810;
    *(uint8_t*)0x7fff001fec24 = t811;
    *(uint8_t*)0x7fff001fec23 = t812;
    *(uint8_t*)0x7fff001fec22 = t813;
    *(uint8_t*)0x7fff001fec21 = t814;
    *(uint64_t*)0x7fff001fec20 = v20012;

    // 0x1809a458a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19718;

    // 0x1809a4593: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20034;

    // 0x1809a45a8: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v20097;

    // 0x1809a45f7: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19722;

    // 0x1809a4611: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a461a: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4633: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x236;

    // 0x1809a4649: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46a1: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46ac: test ebx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46be: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46c9: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46ee: cmp r12w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a46fa: cmp r10w, cx
    *(bytes<0>*)<sym> = 0x33a;

    // 0x1809a472d: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x24;
    *(uint8_t*)0x7fff001fede2 = 0x67;
    *(uint8_t*)0x7fff001fede1 = 0x42;
    *(uint32_t*)0x7fff001fede0 = 0x24674236;

    // 0x1809a4745: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t815;

    // 0x1809a474d: adc edx, 0
    *(bytes<0>*)<sym> = t816;

    // 0x1809a475a: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t817;
    *(uint8_t*)0x7fff001fec36 = t818;
    *(uint8_t*)0x7fff001fec35 = t819;
    *(uint8_t*)0x7fff001fec34 = t820;
    *(uint8_t*)0x7fff001fec33 = t821;
    *(uint8_t*)0x7fff001fec32 = t822;
    *(uint8_t*)0x7fff001fec31 = t823;
    *(uint64_t*)0x7fff001fec30 = v20761;

    // 0x1809a4780: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t824;
    *(uint8_t*)0x7fff001fece6 = t825;
    *(uint8_t*)0x7fff001fece5 = t826;
    *(uint8_t*)0x7fff001fece4 = t827;
    *(uint8_t*)0x7fff001fece3 = t828;
    *(uint8_t*)0x7fff001fece2 = t829;
    *(uint8_t*)0x7fff001fece1 = t830;
    *(uint64_t*)0x7fff001fece0 = v20803;

    // 0x1809a4787: mov eax, edx
    *(bytes<0>*)<sym> = t831;

    // 0x1809a4789: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t832;
    *(uint8_t*)0x7fff001fecde = t833;
    *(uint8_t*)0x7fff001fecdd = t834;
    *(uint8_t*)0x7fff001fecdc = t835;
    *(uint8_t*)0x7fff001fecdb = t836;
    *(uint8_t*)0x7fff001fecda = t837;
    *(uint8_t*)0x7fff001fecd9 = t838;
    *(uint64_t*)0x7fff001fecd8 = v20822;

    // 0x1809a4790: shr edx, 0x13
    *(bytes<0>*)<sym> = t839;

    // 0x1809a4793: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t840;
    *(uint8_t*)0x7fff001fecee = t841;
    *(uint8_t*)0x7fff001feced = t842;
    *(uint8_t*)0x7fff001fecec = t843;
    *(uint8_t*)0x7fff001feceb = t844;
    *(uint8_t*)0x7fff001fecea = t845;
    *(uint8_t*)0x7fff001fece9 = t846;
    *(uint64_t*)0x7fff001fece8 = v20836;

    // 0x1809a47be: lea ebx, [rcx + rdx]
    *(bytes<0>*)<sym> = t847;

    // 0x1809a47de: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v20920;

    // 0x1809a47ed: and ecx, r13d
    *(bytes<0>*)<sym> = t848;

    // 0x1809a47f2: and eax, 0x72d
    *(bytes<0>*)<sym> = t849;

    // 0x1809a47f7: add eax, eax
    *(bytes<0>*)<sym> = t850;

    // 0x1809a47f9: neg eax
    *(bytes<0>*)<sym> = t851;

    // 0x1809a47fb: lea r10d, [rbx + rax]
    *(bytes<0>*)<sym> = t852;

    // 0x1809a47ff: add r10d, 0x172d
    *(bytes<0>*)<sym> = t853;

    // 0x1809a4806: lea r11d, [rbx + 0x172d]
    *(bytes<0>*)<sym> = t854;

    // 0x1809a4812: and ebx, eax
    *(bytes<0>*)<sym> = t848;

    // 0x1809a4814: and r11d, eax
    *(bytes<0>*)<sym> = t855;

    // 0x1809a4817: and r10d, eax
    *(bytes<0>*)<sym> = t856;

    // 0x1809a4829: mov esi, r9d
    *(bytes<0>*)<sym> = t857;

    // 0x1809a482c: shr esi, 0xd
    *(bytes<0>*)<sym> = t858;

    // 0x1809a4839: cmp dx, cx
    *(bytes<0>*)<sym> = t859;

    // 0x1809a4840: add r15d, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x1809a4846: and edi, eax
    *(bytes<0>*)<sym> = t861;

    // 0x1809a484d: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4859: and r8d, eax
    *(bytes<0>*)<sym> = t861;

    // 0x1809a485c: cmp r11w, bx
    *(bytes<0>*)<sym> = t862;

    // 0x1809a4867: shr ebx, 0xc
    *(bytes<0>*)<sym> = t863;

    // 0x1809a486a: lea ebx, [rbx + r15*2]
    *(bytes<0>*)<sym> = t864;

    // 0x1809a486e: and ebx, 0x5e9
    *(bytes<0>*)<sym> = t865;

    // 0x1809a4876: cmp r10w, r11w
    *(bytes<0>*)<sym> = t866;

    // 0x1809a487d: add eax, 0x2f4
    *(bytes<0>*)<sym> = t867;

    // 0x1809a4885: sub eax, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x1809a4887: sub eax, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x1809a488c: shl eax, 0xd
    *(bytes<0>*)<sym> = t870;

    // 0x1809a488f: or eax, r10d
    *(bytes<0>*)<sym> = t871;

    // 0x1809a4892: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t872;
    *(uint8_t*)0x7fff001fedf2 = t873;
    *(uint8_t*)0x7fff001fedf1 = t874;
    *(uint32_t*)0x7fff001fedf0 = v21246;

    // 0x1809a4898: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20937;

    // 0x1809a48a9: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t875;
    *(uint8_t*)0x7fff001fecf6 = t876;
    *(uint8_t*)0x7fff001fecf5 = t877;
    *(uint8_t*)0x7fff001fecf4 = t878;
    *(uint8_t*)0x7fff001fecf3 = t879;
    *(uint8_t*)0x7fff001fecf2 = t880;
    *(uint8_t*)0x7fff001fecf1 = t881;
    *(uint64_t*)0x7fff001fecf0 = v20888;

    // 0x1809a48cd: and r11d, eax
    *(bytes<0>*)<sym> = t882;

    // 0x1809a48d0: and r15d, eax
    *(bytes<0>*)<sym> = t883;

    // 0x1809a48d3: cmp word ptr [rbp - 0x20], di
    *(bytes<0>*)<sym> = t884;

    // 0x1809a48db: add esi, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x1809a48de: test esi, 0x1fff
    *(bytes<0>*)<sym> = t885;

    // 0x1809a48f0: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a48fd: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4910: lea eax, [r13*2]
    *(bytes<0>*)<sym> = t886;

    // 0x1809a491a: cmp r15w, r11w
    *(bytes<0>*)<sym> = t887;

    // 0x1809a4921: mov esi, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x1809a492f: cmp r11w, r8w
    *(bytes<0>*)<sym> = t889;

    // 0x1809a494f: movzx eax, r13b
    *(bytes<0>*)<sym> = t890;
    *(bytes<0>*)<sym> = t891;

    // 0x1809a4953: shl eax, 0x1a
    *(bytes<0>*)<sym> = t892;

    // 0x1809a495e: and ecx, esi
    *(bytes<0>*)<sym> = t893;

    // 0x1809a4960: or ecx, eax
    *(bytes<0>*)<sym> = t894;

    // 0x1809a4962: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t895;
    *(uint8_t*)0x7fff001fedf2 = t896;
    *(uint8_t*)0x7fff001fedf1 = t897;
    *(uint32_t*)0x7fff001fedf0 = v21583;

    // 0x1809a497a: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t898;

    // 0x1809a4982: adc esi, 0
    *(bytes<0>*)<sym> = t899;

    // 0x1809a49a3: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = t900;
    *(uint8_t*)0x7fff001fec0e = t901;
    *(uint8_t*)0x7fff001fec0d = t902;
    *(uint8_t*)0x7fff001fec0c = t903;
    *(uint8_t*)0x7fff001fec0b = t904;
    *(uint8_t*)0x7fff001fec0a = t905;
    *(uint8_t*)0x7fff001fec09 = t906;
    *(uint64_t*)0x7fff001fec08 = v21649;

    // 0x1809a49bb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21673;

    // 0x1809a49d9: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v21733;

    // 0x1809a49e5: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21703;

    // 0x1809a4a42: cmp bx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4a57: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4a60: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4a73: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v21985;

    // 0x1809a4a86: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4ab9: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x1675;

    // 0x1809a4ad8: cmp word ptr [rbp - 0x68], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4ae4: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4af5: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b01: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b20: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b26: test dword ptr [rbp - 0x138], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b46: cmp word ptr [rbp - 0x88], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b68: test r14d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4b96: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x8a;
    *(uint8_t*)0x7fff001fee12 = 0xce;
    *(uint8_t*)0x7fff001fee11 = 0xa9;
    *(uint32_t*)0x7fff001fee10 = 0x8acea991;

    // 0x1809a4bae: cmp rax, 0x18
    *(bytes<0>*)<sym> = t907;

    // 0x1809a4bb6: adc ecx, 0
    *(bytes<0>*)<sym> = t908;

    // 0x1809a4bc0: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t909;
    *(uint8_t*)0x7fff001febfe = t910;
    *(uint8_t*)0x7fff001febfd = t911;
    *(uint8_t*)0x7fff001febfc = t912;
    *(uint8_t*)0x7fff001febfb = t913;
    *(uint8_t*)0x7fff001febfa = t914;
    *(uint8_t*)0x7fff001febf9 = t915;
    *(uint64_t*)0x7fff001febf8 = v22476;

    // 0x1809a4bd6: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v22504;

    // 0x1809a4bfd: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v22539;

    // 0x1809a4c06: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22557;

    // 0x1809a4c10: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v22570;

    // 0x1809a4c3e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22598;

    // 0x1809a4c52: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22323;

    // 0x1809a4c97: mov dword ptr [rbp - 0x10], r11d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1809a4cb1: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4cbb: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4ccc: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1809a4cde: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1809a4ce7: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4cf8: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22910;

    // 0x1809a4d0e: cmp di, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d60: cmp word ptr [rbp - 0x10], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d6b: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d7b: cmp word ptr [rbp - 0x1a8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d8c: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4d9d: test dword ptr [rbp - 0x1d8], 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4db3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4dbd: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4dca: test r12d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4e03: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x81;
    *(uint8_t*)0x7fff001fedca = 0x56;
    *(uint8_t*)0x7fff001fedc9 = 0x1e;
    *(uint32_t*)0x7fff001fedc8 = 0x81561eb1;

    // 0x1809a4e1b: cmp rax, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t916;

    // 0x1809a4e23: adc edi, 0
    *(bytes<0>*)<sym> = t917;

    // 0x1809a4e3b: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7 = 0xfa;
    *(uint8_t*)0x6 = 0xdb;
    *(uint8_t*)0x5 = 0x48;
    *(uint8_t*)0x4 = 0xc7;
    *(uint8_t*)0x3 = 0xcc;
    *(uint8_t*)0x2 = 0xc8;
    *(uint8_t*)0x1 = 0xef;
    *(uint64_t*)0x0 = v23380;

    // 0x1809a4e8d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t918;
    *(uint8_t*)0x7fff001fed06 = t919;
    *(uint8_t*)0x7fff001fed05 = t920;
    *(uint8_t*)0x7fff001fed04 = t921;
    *(uint8_t*)0x7fff001fed03 = t922;
    *(uint8_t*)0x7fff001fed02 = t923;
    *(uint8_t*)0x7fff001fed01 = t924;
    *(uint64_t*)0x7fff001fed00 = v23463;

    // 0x1809a4ee8: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v23576;

    // 0x1809a4f1e: cmp dword ptr [rbp - 0x1b0], ebx
    *(bytes<0>*)<sym> = 0xe6755db3;

    // 0x1809a4f29: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4f64: cmp dword ptr [rbp - 0x7c], ebx
    *(bytes<0>*)<sym> = 0xff16d058;

    // 0x1809a4f6e: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0xe92fa8;

    // 0x1809a4f7f: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a4f9a: mov dword ptr [r10 + r9], r14d
    *(uint8_t*)0xb = 0x38;
    *(uint8_t*)0xa = 0x4d;
    *(uint8_t*)0x9 = 0x89;
    *(uint8_t*)0x8 = 0x10;
    *(uint32_t*)0x8 = 0x384d8910;

    // 0x1809a4fa2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809a5035: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xd5;
    *(uint8_t*)0x7fff001fed1e = 0xe;
    *(uint8_t*)0x7fff001fed1d = 0x41;
    *(uint8_t*)0x7fff001fed1c = 0x40;
    *(uint8_t*)0x7fff001fed1b = 0x4e;
    *(uint8_t*)0x7fff001fed1a = 0x33;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v23987;
```
