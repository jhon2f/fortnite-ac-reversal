# Devirtualized pseudocode — chain driver_14039f8f7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039f8f7` |
| seed | `0xe4c5438eb54da623` |
| insns_emulated | `4759` |
| expected_insns | `4698` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14038d903` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 4344 |
| raw mem_writes | 3115 |
| stmts after lifting | 7459 |
| constant-only writes before fold | 5042 |
| constant-only writes after fold  | 5042 |
| byte-stores coalesced | 319 |
| stmts killed by DCE | 3549 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = (v4685 * v3626)
    t3 = (v4849 ^ v4845)
    t4 = (v4851 * v4845)
    t5 = (v4862 >> 0x3c)
    t6 = (v4871 >> 0x20)
    t7 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
    t8 = (v4889 ^ v4887)
    t9 = (v4893 * v4887)
   t10 = (v4904 >> 0x3c)
   t11 = (v4913 >> 0x20)
   t12 = (v4915 >> (zext<64>(extract<7:0>(v4906)) & 0x3f))
   t13 = (v4880 ^ v4858)
   t14 = (v4929 * v4845)
   t15 = (v4922 ^ v4900)
   t16 = (v4940 * v4887)
   t17 = (v4947 ^ v4936)
   t18 = (v4958 + v4951)
   t19 = (v4972 ^ v4970)
   t20 = (v4974 * v4970)
   t21 = (v4985 >> 0x3c)
   t22 = (v4994 >> 0x20)
   t23 = (v4996 >> (zext<64>(extract<7:0>(v4987)) & 0x3f))
   t24 = (v5003 ^ v4981)
   t25 = (v5010 * v4970)
   t26 = (v5017 ^ v4936)
   t27 = (v5028 ^ v5021)
   t28 = (v5039 ^ v5037)
   t29 = (v5041 * v5037)
   t30 = (v5052 >> 0x3c)
   t31 = (v5061 >> 0x20)
   t32 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
   t33 = (v5070 ^ v5048)
   t34 = (v5077 * v5037)
   t35 = (v5084 ^ v4936)
   t36 = (v5095 ^ v5088)
   t37 = (v5097 | v5030)
   t38 = concat(0x0, ((v5116 == 1) ? 0x1 : 0x0))
   t39 = (v5122 ^ v5120)
   t40 = (v5124 * v5120)
   t41 = (v5135 >> 0x3c)
   t42 = (v5144 >> 0x20)
   t43 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t44 = (v5153 ^ v5131)
   t45 = (v5160 * v5120)
   t46 = (v5167 ^ v4936)
   t47 = concat(0x0, ((v5186 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5192)
   t49 = (v4968 * v5193)
   t50 = (v9234 - v9236)
   t51 = (v9246 + v9238)
   t52 = (v9311 + v9236)
   t53 = (v9396 - v9315)
   t54 = concat(extract<63:8>(v9315), 0x1)
   t55 = (v10518 - v10499)
   t56 = (v10939 - v9315)
   t57 = (v10949 - v10957)
   t58 = (v10967 + v10959)
   t59 = (v11011 + v10992)
   t60 = (v11021 - v11013)
   t61 = (v11466 - v9315)
   t62 = (v11481 - v10528)
   t63 = (v11515 + v11507)
   t64 = (v11525 + v3405)
   t65 = (v11527 + v10992)
   t66 = (v11553 + v11551)
   t67 = (v11613 - v11611)
   t68 = (v11625 | v5193)
   t69 = (v11653 * v11615)
   t70 = (v11664 + v11611)
   t71 = (v14310 * v5193)
   t72 = (v14308 + v14329)
   t73 = zext<?>(v19342)
   t74 = (v19196 - v19345)
   t75 = (v19338 - v19345)
   t76 = (v19343 - v19345)
   t77 = (v19345 + v19355)
   t78 = (v19359 - v19355)
   t79 = (v19367 - v19355)
   t80 = (v19355 + v14329)
   t81 = (v19407 - v19399)
   t82 = (v19423 + v19456)
   t83 = (v19439 - v19456)
   t84 = (v19516 * v19518)
   t85 = (v19557 * v19539)
   t86 = (v19545 + v19581)
   t87 = (v19573 - v19581)
   t88 = (v22644 * v22646)
   t89 = (v22652 * v22646)
   t90 = (v22658 + v22654)
   t91 = (v22654 - v22668)
   t92 = (v22680 + v22672)
   t93 = (v22702 + v22694)
   t94 = (v22694 - v22712)
   t95 = (v22724 + v22716)
   t96 = (v22648 + v22605)
   t97 = (v22738 + v22668)
   t98 = (v22746 + v21570)
   t99 = (v22762 + v22712)
  t100 = (v22778 + v22770)
  t101 = zext<?>(v22894)
  t102 = zext<?>(v23105)
  t103 = zext<?>(v23136)
  t104 = zext<?>(v23167)
  t105 = zext<?>(v23498)
  t106 = zext<?>(v23589)
  t107 = (v23642 + v23640)
  t108 = (v23663 + v23640)
  t109 = (v23644 + 0x140003dc3)
  t110 = (v23692 + v23684)
  t111 = (v23769 ^ v23767)
  t112 = concat(0x0, (((~(v23803) & ~(v23807)) == 1) ? 0x1 : 0x0))
  t113 = (v23823 - v23771)
  t114 = (v23833 + v23825)
  t115 = (v23835 * v23809)
  t116 = (v23771 + v23765)
  t117 = (v23849 + v23845)
  t118 = (v23999 ^ v23767)
  t119 = (v23815 - v24001)
  t120 = (v24016 + v24008)
  t121 = (v24018 * v23809)
  t122 = (v24001 + v23765)
  t123 = (v24030 + v24026)
  t124 = (v24046 ^ v23767)
  t125 = (v24057 + v24048)
  t126 = zext<?>(v24088)
  t127 = zext<?>(v24091)
  t128 = (v24099 >> 0x1a)
  t129 = concat(0x0, ((v24128 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v24136)
  t131 = (v24145 << 0x1a)
  t132 = (v24092 | v24147)
  t133 = (v24161 >> 0x34)
  t134 = concat(0x0, ((v24182 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v24186)
  t136 = zext<?>(v24194)
  t137 = (v24203 & v24154)
  t138 = (v24195 << 0x34)
  t139 = (v24205 | v24212)
  t140 = concat(0x0, (((~(v24262) & ~(v24266)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((~(v24292) & ~(v24296)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x87d246e095435f, ((v24315 == 1) ? 0x1 : 0x0))
  t143 = concat(0x87d246e095435f, (((v24315 == 1) ? 0x1 : 0x0) | (((~(v24262) & ~(v24266)) == 1) ? 0x1 : 0x0)))
  t144 = (v23811 - v24219)
  t145 = zext<?>(v24339)
  t146 = (v24330 * v24340)
  t147 = zext<?>(v24599)
  t148 = zext<?>(v24982)
  t149 = concat(extract<63:8>(v24983), (extract<7:0>(v24980) ^ 0x1))
  t150 = zext<?>(v24996)
  t151 = zext<?>(v25001)
  t152 = (v25022 * v25002)
  t153 = (v25129 - v25136)
  t154 = (v25152 + v25144)
  t155 = (v25178 ^ v25174)
  t156 = (v25180 * v25174)
  t157 = (v25191 >> 0x3c)
  t158 = (v25200 >> 0x20)
  t159 = (v25202 >> (zext<64>(extract<7:0>(v25193)) & 0x3f))
  t160 = (v25209 ^ v25187)
  t161 = (v25225 ^ v25223)
  t162 = (v25227 * v25223)
  t163 = (v25238 >> 0x3c)
  t164 = (v25247 >> 0x20)
  t165 = (v25249 >> (zext<64>(extract<7:0>(v25240)) & 0x3f))
  t166 = (v25216 * v25174)
  t167 = (v25256 ^ v25234)
  t168 = (v25267 * v25223)
  t169 = (v25263 ^ v25274)
  t170 = (v25287 ^ v25285)
  t171 = (v25289 * v25285)
  t172 = (v25300 >> 0x3c)
  t173 = (v25309 >> 0x20)
  t174 = (v25311 >> (zext<64>(extract<7:0>(v25302)) & 0x3f))
  t175 = (v25325 ^ v25278)
  t176 = (v25318 ^ v25296)
  t177 = (v25334 * v25285)
  t178 = (v25341 ^ v25274)
  t179 = (v25352 ^ v25345)
  t180 = (v25354 | v25327)
  t181 = (v25370 ^ v25368)
  t182 = (v25372 * v25368)
  t183 = (v25383 >> 0x3c)
  t184 = (v25392 >> 0x20)
  t185 = (v25394 >> (zext<64>(extract<7:0>(v25385)) & 0x3f))
  t186 = (v25401 ^ v25379)
  t187 = (v25408 * v25368)
  t188 = (v25415 ^ v25274)
  t189 = (v25426 ^ v25419)
  t190 = zext<?>(v25435)
  t191 = concat(extract<63:8>(v25436), (extract<7:0>(v24999) & (((~(v24292) & ~(v24296)) == 1) ? 0x1 : 0x0)))
  t192 = (v25447 - v25166)
  t193 = zext<?>(v25458)
  t194 = (v25449 * v25459)
  t195 = (v25428 | v25361)
  t196 = concat(0x0, ((v25488 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v25492)
  t198 = (v25502 ^ v25500)
  t199 = (v25504 * v25500)
  t200 = (v25515 >> 0x3c)
  t201 = (v25535 >> 0x20)
  t202 = (v25537 >> (zext<64>(extract<7:0>(v25517)) & 0x3f))
  t203 = (v25544 ^ v25511)
  t204 = (v25551 * v25500)
  t205 = (v25558 ^ v25274)
  t206 = (v25580 - v25166)
  t207 = (v25582 - v25472)
  t208 = (v25646 + v25590)
  t209 = (v25648 * v25493)
  t210 = zext<?>(v25881)
  t211 = concat(extract<63:8>(v25882), ((((~(v24262) & ~(v24266)) == 1) ? 0x1 : 0x0) & extract<7:0>(v25884)))
  t212 = (v25472 + v25875)
  t213 = (v25893 + v25166)
  t214 = (v25903 - v25895)
  t215 = zext<?>(v25914)
  t216 = (v25905 * v25915)
  t217 = (v26000 - v25166)
  t218 = (v26002 - v25472)
  t219 = (v26010 - v25875)
  t220 = (v26018 - v25917)
  t221 = (v26034 + v26026)
  t222 = (v25895 + v23726)
  t223 = (v26044 + v25917)
  t224 = (v26060 + v26052)
  t225 = (v26095 ^ v25884)
  t226 = (v26104 - v26106)
  t227 = (v26108 - v26097)
  t228 = (v26124 + v26116)
  t229 = (v26097 + v26106)
  t230 = (v26142 + v26134)
  t231 = (v26152 | v26156)
  t232 = (v26165 | v25002)
  t233 = (v26174 | v26158)
  t234 = (v26126 * v26188)
  t235 = (v26144 + v26195)
  t236 = (v26235 * v26188)
  t237 = (v26331 * v26333)
  t238 = (v26339 * v26335)
  t239 = (v26341 + v26333)
  t240 = (v26353 * v26333)
  t241 = (v26359 * v26335)
  t242 = (v26355 + v26361)
  t243 = (v26365 * v25915)
  t244 = (v26345 + v26373)
  t245 = (v26361 - v26373)
  t246 = (v26418 + v23917)
  t247 = concat(extract<63:8>(v26333), ((v24241 == 1) ? 0x1 : 0x0))
  t248 = concat(0x0, (extract<7:0>(v24980) ^ 0x1))
  t249 = concat(extract<63:8>(v26333), (((v24241 == 1) ? 0x1 : 0x0) | (extract<7:0>(v24980) ^ 0x1)))
  t250 = zext<?>(v26440)
  t251 = zext<?>(v26443)
  t252 = (v26451 * v26420)
  t253 = (v26462 + v26458)
  t254 = concat(extract<63:8>(v26333), ((v23782 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, ((extract<7:0>(v24980) ^ 0x1) | ((v23782 == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v26464), 0x1)
  t257 = concat(extract<63:8>(v26464), (0x1 | ((v23782 == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v26464), ((0x1 | ((v23782 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v24980) ^ 0x1) | ((v23782 == 1) ? 0x1 : 0x0))))
  t259 = zext<?>(v26521)
  t260 = (v26522 | v26158)
  t261 = (v26524 * v26512)
  t262 = (v26512 - v26531)
  t263 = (v26551 - v26535)
  t264 = (v26553 * v25915)
  t265 = (v26535 + v26561)
  t266 = (v26543 - v26561)
  t267 = (v26680 * v25915)
  t268 = -(v26688)
  t269 = (v26872 - v26865)
  t270 = (v26874 * v26188)
  t271 = (v26882 + v26865)
  t272 = (v26905 + v25562)
  t273 = (v26907 * v26154)
  t274 = (v26919 - v26915)
  t275 = (v26921 * v25915)
  t276 = (v25993 - v26915)
  t277 = (v26933 - v26929)
  t278 = (v26949 + v26941)
  t279 = (v26915 + v23726)
  t280 = (v26959 + v26929)
  t281 = (v26975 + v26967)
  t282 = (v27024 * v27033)
  t283 = -(v27041)
  t284 = (v27055 + v27045)
  t285 = (v27057 * v26158)
  t286 = (v27045 - v27065)
  t287 = (v27077 + v27069)
  t288 = (v27079 * v25915)
  t289 = (v27069 - v27087)
  t290 = (v27099 + v27091)
  t291 = (v27113 + v27053)
  t292 = (v27121 + v27065)
  t293 = (v27129 + v27087)
  t294 = (v27153 + v27145)
  t295 = (v27155 + v26074)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v3418)
  t381 = extract<55:48>(v3418)
  t382 = extract<47:40>(v3418)
  t383 = extract<39:32>(v3418)
  t384 = extract<31:24>(v3418)
  t385 = extract<23:16>(v3418)
  t386 = extract<15:8>(v3418)
  t387 = extract<63:56>(v3457)
  t388 = extract<55:48>(v3457)
  t389 = extract<47:40>(v3457)
  t390 = extract<39:32>(v3457)
  t391 = extract<31:24>(v3457)
  t392 = extract<23:16>(v3457)
  t393 = extract<15:8>(v3457)
  t394 = extract<63:56>(v3509)
  t395 = extract<55:48>(v3509)
  t396 = extract<47:40>(v3509)
  t397 = extract<39:32>(v3509)
  t398 = extract<31:24>(v3509)
  t399 = extract<23:16>(v3509)
  t400 = extract<15:8>(v3509)
  t401 = extract<63:56>(v3548)
  t402 = extract<55:48>(v3548)
  t403 = extract<47:40>(v3548)
  t404 = extract<39:32>(v3548)
  t405 = extract<31:24>(v3548)
  t406 = extract<23:16>(v3548)
  t407 = extract<15:8>(v3548)
  t408 = extract<63:56>(v3613)
  t409 = extract<55:48>(v3613)
  t410 = extract<47:40>(v3613)
  t411 = extract<39:32>(v3613)
  t412 = extract<31:24>(v3613)
  t413 = extract<23:16>(v3613)
  t414 = extract<15:8>(v3613)
  t415 = extract<63:56>(v3626)
  t416 = extract<55:48>(v3626)
  t417 = extract<47:40>(v3626)
  t418 = extract<39:32>(v3626)
  t419 = extract<31:24>(v3626)
  t420 = extract<23:16>(v3626)
  t421 = extract<15:8>(v3626)
  t422 = extract<63:56>(v3639)
  t423 = extract<55:48>(v3639)
  t424 = extract<47:40>(v3639)
  t425 = extract<39:32>(v3639)
  t426 = extract<31:24>(v3639)
  t427 = extract<23:16>(v3639)
  t428 = extract<15:8>(v3639)
  t429 = extract<63:56>(v3678)
  t430 = extract<55:48>(v3678)
  t431 = extract<47:40>(v3678)
  t432 = extract<39:32>(v3678)
  t433 = extract<31:24>(v3678)
  t434 = extract<23:16>(v3678)
  t435 = extract<15:8>(v3678)
  t436 = extract<63:56>(v3691)
  t437 = extract<55:48>(v3691)
  t438 = extract<47:40>(v3691)
  t439 = extract<39:32>(v3691)
  t440 = extract<31:24>(v3691)
  t441 = extract<23:16>(v3691)
  t442 = extract<15:8>(v3691)
  t443 = extract<63:56>(v4693)
  t444 = extract<55:48>(v4693)
  t445 = extract<47:40>(v4693)
  t446 = extract<39:32>(v4693)
  t447 = extract<31:24>(v4693)
  t448 = extract<23:16>(v4693)
  t449 = extract<15:8>(v4693)
  t450 = (v5171 - v5178)
  t451 = (extract<31:0>(v5190) & extract<31:0>(v5118))
  t452 = extract<63:56>(v5193)
  t453 = extract<55:48>(v5193)
  t454 = extract<47:40>(v5193)
  t455 = extract<39:32>(v5193)
  t456 = extract<31:24>(v5192)
  t457 = extract<23:16>(v5192)
  t458 = extract<15:8>(v5192)
  t459 = extract<63:56>(v5215)
  t460 = extract<55:48>(v5215)
  t461 = extract<47:40>(v5215)
  t462 = extract<39:32>(v5215)
  t463 = extract<31:24>(v5215)
  t464 = extract<23:16>(v5215)
  t465 = extract<15:8>(v5215)
  t466 = extract<63:56>(v9315)
  t467 = extract<55:48>(v9315)
  t468 = extract<47:40>(v9315)
  t469 = extract<39:32>(v9315)
  t470 = extract<31:24>(v9315)
  t471 = extract<23:16>(v9315)
  t472 = extract<15:8>(v9315)
  t473 = extract<63:56>(v10499)
  t474 = extract<55:48>(v10499)
  t475 = extract<47:40>(v10499)
  t476 = extract<39:32>(v10499)
  t477 = extract<31:24>(v10499)
  t478 = extract<23:16>(v10499)
  t479 = extract<15:8>(v10499)
  t480 = extract<63:56>(v10528)
  t481 = extract<55:48>(v10528)
  t482 = extract<47:40>(v10528)
  t483 = extract<39:32>(v10528)
  t484 = extract<31:24>(v10528)
  t485 = extract<23:16>(v10528)
  t486 = extract<15:8>(v10528)
  t487 = extract<63:56>(v10992)
  t488 = extract<55:48>(v10992)
  t489 = extract<47:40>(v10992)
  t490 = extract<39:32>(v10992)
  t491 = extract<31:24>(v10992)
  t492 = extract<23:16>(v10992)
  t493 = extract<15:8>(v10992)
  t494 = extract<63:56>(v11574)
  t495 = extract<55:48>(v11574)
  t496 = extract<47:40>(v11574)
  t497 = extract<39:32>(v11574)
  t498 = extract<31:24>(v11574)
  t499 = extract<23:16>(v11574)
  t500 = extract<15:8>(v11574)
  t501 = extract<63:56>(v11771)
  t502 = extract<55:48>(v11771)
  t503 = extract<47:40>(v11771)
  t504 = extract<39:32>(v11771)
  t505 = extract<31:24>(v11771)
  t506 = extract<23:16>(v11771)
  t507 = extract<15:8>(v11771)
  t508 = extract<63:56>(v13384)
  t509 = extract<55:48>(v13384)
  t510 = extract<47:40>(v13384)
  t511 = extract<39:32>(v13384)
  t512 = extract<31:24>(v13384)
  t513 = extract<23:16>(v13384)
  t514 = extract<15:8>(v13384)
  t515 = extract<63:56>(v14074)
  t516 = extract<55:48>(v14074)
  t517 = extract<47:40>(v14074)
  t518 = extract<39:32>(v14074)
  t519 = extract<31:24>(v14074)
  t520 = extract<23:16>(v14074)
  t521 = extract<15:8>(v14074)
  t522 = extract<63:56>(v14329)
  t523 = extract<55:48>(v14329)
  t524 = extract<47:40>(v14329)
  t525 = extract<39:32>(v14329)
  t526 = extract<31:24>(v14329)
  t527 = extract<23:16>(v14329)
  t528 = extract<15:8>(v14329)
  t529 = extract<63:56>(v14344)
  t530 = extract<55:48>(v14344)
  t531 = extract<47:40>(v14344)
  t532 = extract<39:32>(v14344)
  t533 = extract<31:24>(v14344)
  t534 = extract<23:16>(v14344)
  t535 = extract<15:8>(v14344)
  t536 = extract<31:0>(v3509)
  t537 = extract<63:56>(v19495)
  t538 = extract<55:48>(v19495)
  t539 = extract<47:40>(v19495)
  t540 = extract<39:32>(v19495)
  t541 = extract<31:24>(v19495)
  t542 = extract<23:16>(v19495)
  t543 = extract<15:8>(v19495)
  t544 = extract<63:56>(v19605)
  t545 = extract<55:48>(v19605)
  t546 = extract<47:40>(v19605)
  t547 = extract<39:32>(v19605)
  t548 = extract<31:24>(v19605)
  t549 = extract<23:16>(v19605)
  t550 = extract<15:8>(v19605)
  t551 = extract<63:56>(v21570)
  t552 = extract<55:48>(v21570)
  t553 = extract<47:40>(v21570)
  t554 = extract<39:32>(v21570)
  t555 = extract<31:24>(v21570)
  t556 = extract<23:16>(v21570)
  t557 = extract<15:8>(v21570)
  t558 = extract<63:56>(v21583)
  t559 = extract<55:48>(v21583)
  t560 = extract<47:40>(v21583)
  t561 = extract<39:32>(v21583)
  t562 = extract<31:24>(v21583)
  t563 = extract<23:16>(v21583)
  t564 = extract<15:8>(v21583)
  t565 = extract<63:56>(v21622)
  t566 = extract<55:48>(v21622)
  t567 = extract<47:40>(v21622)
  t568 = extract<39:32>(v21622)
  t569 = extract<31:24>(v21622)
  t570 = extract<23:16>(v21622)
  t571 = extract<15:8>(v21622)
  t572 = extract<63:56>(v21778)
  t573 = extract<55:48>(v21778)
  t574 = extract<47:40>(v21778)
  t575 = extract<39:32>(v21778)
  t576 = extract<31:24>(v21778)
  t577 = extract<23:16>(v21778)
  t578 = extract<15:8>(v21778)
  t579 = extract<63:56>(v21791)
  t580 = extract<55:48>(v21791)
  t581 = extract<47:40>(v21791)
  t582 = extract<39:32>(v21791)
  t583 = extract<31:24>(v21791)
  t584 = extract<23:16>(v21791)
  t585 = extract<15:8>(v21791)
  t586 = extract<63:56>(v21804)
  t587 = extract<55:48>(v21804)
  t588 = extract<47:40>(v21804)
  t589 = extract<39:32>(v21804)
  t590 = extract<31:24>(v21804)
  t591 = extract<23:16>(v21804)
  t592 = extract<15:8>(v21804)
  t593 = concat(v22433, v22434, v22435, v22436, v22437, v22438, v22439, v22440, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t594 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t595 = concat(v21807, v21808, v21809, v21810, v21811, v21812, v21813, v21814, v21794, v21795, v21796, v21797, v21798, v21799, v21800, v21801)
  t596 = concat(v21781, v21782, v21783, v21784, v21785, v21786, v21787, v21788, v21768, v21769, v21770, v21771, v21772, v21773, v21774, v21775)
  t597 = concat(v21638, v21639, v21640, v21641, v21642, v21643, v21644, v21645, v21625, v21626, v21627, v21628, v21629, v21630, v21631, v21632)
  t598 = concat(v21586, v21587, v21588, v21589, v21590, v21591, v21592, v21593, v21573, v21574, v21575, v21576, v21577, v21578, v21579, v21580)
  t599 = extract<63:56>(v23644)
  t600 = extract<55:48>(v23644)
  t601 = extract<47:40>(v23644)
  t602 = extract<39:32>(v23644)
  t603 = extract<31:24>(v23644)
  t604 = extract<23:16>(v23644)
  t605 = extract<15:8>(v23644)
  t606 = extract<63:56>(v23665)
  t607 = extract<55:48>(v23665)
  t608 = extract<47:40>(v23665)
  t609 = extract<39:32>(v23665)
  t610 = extract<31:24>(v23665)
  t611 = extract<23:16>(v23665)
  t612 = extract<15:8>(v23665)
  t613 = extract<63:56>(v22804)
  t614 = extract<55:48>(v22804)
  t615 = extract<47:40>(v22804)
  t616 = extract<39:32>(v22804)
  t617 = extract<31:24>(v22804)
  t618 = extract<23:16>(v22804)
  t619 = extract<15:8>(v22804)
  t620 = extract<63:56>(v23726)
  t621 = extract<55:48>(v23726)
  t622 = extract<47:40>(v23726)
  t623 = extract<39:32>(v23726)
  t624 = extract<31:24>(v23726)
  t625 = extract<23:16>(v23726)
  t626 = extract<15:8>(v23726)
  t627 = extract<63:56>(v23739)
  t628 = extract<55:48>(v23739)
  t629 = extract<47:40>(v23739)
  t630 = extract<39:32>(v23739)
  t631 = extract<31:24>(v23739)
  t632 = extract<23:16>(v23739)
  t633 = extract<15:8>(v23739)
  t634 = extract<63:56>(v23752)
  t635 = extract<55:48>(v23752)
  t636 = extract<47:40>(v23752)
  t637 = extract<39:32>(v23752)
  t638 = extract<31:24>(v23752)
  t639 = extract<23:16>(v23752)
  t640 = extract<15:8>(v23752)
  t641 = (v23767 - v23778)
  t642 = ((v23782 == 1) ? 0x1 : 0x0)
  t643 = (v23767 - v23792)
  t644 = extract<63:56>(v23904)
  t645 = extract<55:48>(v23904)
  t646 = extract<47:40>(v23904)
  t647 = extract<39:32>(v23904)
  t648 = extract<31:24>(v23904)
  t649 = extract<23:16>(v23904)
  t650 = extract<15:8>(v23904)
  t651 = extract<63:56>(v23919)
  t652 = extract<55:48>(v23919)
  t653 = extract<47:40>(v23919)
  t654 = extract<39:32>(v23919)
  t655 = extract<31:24>(v23919)
  t656 = extract<23:16>(v23919)
  t657 = extract<15:8>(v23919)
  t658 = extract<63:56>(v23958)
  t659 = extract<55:48>(v23958)
  t660 = extract<47:40>(v23958)
  t661 = extract<39:32>(v23958)
  t662 = extract<31:24>(v23958)
  t663 = extract<23:16>(v23958)
  t664 = extract<15:8>(v23958)
  t665 = extract<63:56>(v24065)
  t666 = extract<55:48>(v24065)
  t667 = extract<47:40>(v24065)
  t668 = extract<39:32>(v24065)
  t669 = extract<31:24>(v24065)
  t670 = extract<23:16>(v24065)
  t671 = extract<15:8>(v24065)
  t672 = extract<31:0>((v23917 + v24086))
  t673 = (v24088 & 0x3ffffff)
  t674 = extract<63:56>(v23917)
  t675 = extract<55:48>(v23917)
  t676 = extract<47:40>(v23917)
  t677 = extract<39:32>(v23917)
  t678 = extract<31:24>(v23917)
  t679 = extract<23:16>(v23917)
  t680 = extract<15:8>(v23917)
  t681 = (v24091 - 0x90)
  t682 = (extract<31:0>(v24112) + extract<31:0>(v24134))
  t683 = (v24136 & 0x3ffffff)
  t684 = (extract<31:0>(v24184) & extract<31:0>(v24134))
  t685 = (v24186 + extract<31:0>(v24163))
  t686 = extract<63:56>(v23767)
  t687 = extract<55:48>(v23767)
  t688 = extract<47:40>(v23767)
  t689 = extract<39:32>(v23767)
  t690 = extract<31:24>(v23767)
  t691 = extract<23:16>(v23767)
  t692 = extract<15:8>(v23767)
  t693 = (v23767 - v24226)
  t694 = ((v24241 == 1) ? 0x1 : 0x0)
  t695 = (v23767 - v24251)
  t696 = (v23767 - v24281)
  t697 = (v23767 - v24311)
  t698 = (((v24315 == 1) ? 0x1 : 0x0) | (((~(v24262) & ~(v24266)) == 1) ? 0x1 : 0x0))
  t699 = zext<?>(v24338)
  t700 = (extract<31:0>(v23904) * 0xffffff83)
  t701 = extract<31:24>(v24599)
  t702 = extract<23:16>(v24599)
  t703 = extract<15:8>(v24599)
  t704 = extract<31:0>(v24980)
  t705 = (extract<7:0>(v24980) ^ 0x1)
  t706 = (v24996 & extract<31:0>(v23809))
  t707 = extract<63:56>(v25002)
  t708 = extract<55:48>(v25002)
  t709 = extract<47:40>(v25002)
  t710 = extract<39:32>(v25002)
  t711 = extract<31:24>(v25001)
  t712 = extract<23:16>(v25001)
  t713 = extract<15:8>(v25001)
  t714 = extract<31:0>(v24999)
  t715 = (extract<7:0>(v24999) & (((~(v24292) & ~(v24296)) == 1) ? 0x1 : 0x0))
  t716 = zext<?>(v25457)
  t717 = extract<63:56>(v25459)
  t718 = extract<55:48>(v25459)
  t719 = extract<47:40>(v25459)
  t720 = extract<39:32>(v25459)
  t721 = extract<31:24>(v25458)
  t722 = extract<23:16>(v25458)
  t723 = extract<15:8>(v25458)
  t724 = (extract<31:0>(v25438) & extract<31:0>(v25490))
  t725 = extract<63:56>(v25562)
  t726 = extract<55:48>(v25562)
  t727 = extract<47:40>(v25562)
  t728 = extract<39:32>(v25562)
  t729 = extract<31:24>(v25562)
  t730 = extract<23:16>(v25562)
  t731 = extract<15:8>(v25562)
  t732 = extract<31:0>(v25879)
  t733 = ((((~(v24262) & ~(v24266)) == 1) ? 0x1 : 0x0) & extract<7:0>(v25884))
  t734 = zext<?>(v25913)
  t735 = extract<63:56>(v26074)
  t736 = extract<55:48>(v26074)
  t737 = extract<47:40>(v26074)
  t738 = extract<39:32>(v26074)
  t739 = extract<31:24>(v26074)
  t740 = extract<23:16>(v26074)
  t741 = extract<15:8>(v26074)
  t742 = extract<63:56>(v26082)
  t743 = extract<55:48>(v26082)
  t744 = extract<47:40>(v26082)
  t745 = extract<39:32>(v26082)
  t746 = extract<31:24>(v26082)
  t747 = extract<23:16>(v26082)
  t748 = extract<15:8>(v26082)
  t749 = extract<63:56>(v26199)
  t750 = extract<55:48>(v26199)
  t751 = extract<47:40>(v26199)
  t752 = extract<39:32>(v26199)
  t753 = extract<31:24>(v26199)
  t754 = extract<23:16>(v26199)
  t755 = extract<15:8>(v26199)
  t756 = extract<63:56>(v26247)
  t757 = extract<55:48>(v26247)
  t758 = extract<47:40>(v26247)
  t759 = extract<39:32>(v26247)
  t760 = extract<31:24>(v26247)
  t761 = extract<23:16>(v26247)
  t762 = extract<15:8>(v26247)
  t763 = extract<63:56>(v26399)
  t764 = extract<55:48>(v26399)
  t765 = extract<47:40>(v26399)
  t766 = extract<39:32>(v26399)
  t767 = extract<31:24>(v26399)
  t768 = extract<23:16>(v26399)
  t769 = extract<15:8>(v26399)
  t770 = (((v24241 == 1) ? 0x1 : 0x0) | (extract<7:0>(v24980) ^ 0x1))
  t771 = zext<?>(v26439)
  t772 = (v26440 & 0x1)
  t773 = extract<63:56>(v26464)
  t774 = extract<55:48>(v26464)
  t775 = extract<47:40>(v26464)
  t776 = extract<39:32>(v26464)
  t777 = extract<31:24>(v26464)
  t778 = extract<23:16>(v26464)
  t779 = extract<15:8>(v26464)
  t780 = ((0x1 | ((v23782 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v24980) ^ 0x1) | ((v23782 == 1) ? 0x1 : 0x0)))
  t781 = zext<?>(v26520)
  t782 = extract<63:56>(v26585)
  t783 = extract<55:48>(v26585)
  t784 = extract<47:40>(v26585)
  t785 = extract<39:32>(v26585)
  t786 = extract<31:24>(v26585)
  t787 = extract<23:16>(v26585)
  t788 = extract<15:8>(v26585)
  t789 = extract<63:56>(v26712)
  t790 = extract<55:48>(v26712)
  t791 = extract<47:40>(v26712)
  t792 = extract<39:32>(v26712)
  t793 = extract<31:24>(v26712)
  t794 = extract<23:16>(v26712)
  t795 = extract<15:8>(v26712)
  t796 = extract<63:56>(v26886)
  t797 = extract<55:48>(v26886)
  t798 = extract<47:40>(v26886)
  t799 = extract<39:32>(v26886)
  t800 = extract<31:24>(v26886)
  t801 = extract<23:16>(v26886)
  t802 = extract<15:8>(v26886)
  t803 = extract<63:56>(v26989)
  t804 = extract<55:48>(v26989)
  t805 = extract<47:40>(v26989)
  t806 = extract<39:32>(v26989)
  t807 = extract<31:24>(v26989)
  t808 = extract<23:16>(v26989)
  t809 = extract<15:8>(v26989)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ed4e9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410ebcb0: mov rbp, rsp
    rbp = v2770;

    // 0x1410ebcba: mov r13, r12
    r13 = v2673;

    // 0x1410ebcbd: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1410ebcc5: mov rdi, qword ptr [r13 + 0x198]
    rdi = v2731;

    // 0x1410ebced: setb r9b
    r9 = t1;

    // 0x1410ebd0a: mov r8, rdx
    r8 = v2845;

    // 0x1410ebd4e: mov rcx, r15
    rcx = v2909;

    // 0x1410ebd61: imul r10, rdx
    r10 = v2929;

    // 0x1410ebd85: imul rax, r14
    rax = v2968;

    // 0x1410ebda9: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x1410ebdba: add r10, rdx
    r10 = v3029;

    // 0x1410ebdbd: mov rsi, r11
    rsi = v3015;

    // 0x1410ebdce: mov rax, rsi
    rax = v3047;

    // 0x1410ebdd4: mov rcx, rax
    rcx = v3058;

    // 0x1410ebded: mov rax, r11
    rax = v3015;

    // 0x1410ebe0b: add rax, rcx
    rax = v3063;

    // 0x1410ebe1d: add rsi, rsi
    rsi = v3149;

    // 0x1410ebe2a: lea rcx, [rax + r11]
    rcx = v3164;

    // 0x1410ebe2e: mov rbx, rcx
    rbx = v3166;

    // 0x1410ebe31: sub rcx, rsi
    rcx = v3166;

    // 0x1410ebe37: mov rsi, rax
    rsi = v3131;

    // 0x1410ebe95: imul rcx, r14
    rcx = v3315;

    // 0x1410ebea6: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1410ebecd: mov r11, r8
    r11 = v2847;

    // 0x1410ebed4: add rax, rcx
    rax = v3383;

    // 0x1410ebed7: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1410ebee2: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x1410ebf03: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x1410ebf2f: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x1410ebf50: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x1410ebf96: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x1410ebfa4: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v2053;

    // 0x1410ebfb2: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x1410ebfdc: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x1410ebfea: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x1410ec04b: mov rax, r15
    rax = v2909;

    // 0x1410ec05e: or r9b, r11b
    r9 = t1;

    // 0x1410ec06c: add rcx, rdx
    rcx = v3811;

    // 0x1410ec08b: mov rdx, r15
    rdx = v2909;

    // 0x1410ec0a5: add rcx, rsi
    rcx = v3864;

    // 0x1410ec0c4: mov rdx, r15
    rdx = v2909;

    // 0x1410ec0de: add rcx, rsi
    rcx = v3917;

    // 0x1410ec0f0: mov rcx, r12
    rcx = v2794;

    // 0x1410ec11a: mov rax, qword ptr [rbp - 0x40]
    rax = v2885;

    // 0x1410ec11e: imul rsi, rax
    rsi = v3968;

    // 0x1410ec142: imul r9, r14
    r9 = v4009;

    // 0x1410ec172: mov rsi, r15
    rsi = v2909;

    // 0x1410ec19b: imul r9, rsi
    r9 = v4085;

    // 0x1410ec1c4: mov r9, r15
    r9 = v2909;

    // 0x1410ec1d7: imul r10, rsi
    r10 = v4171;

    // 0x1410ec21e: imul rsi, rax
    rsi = v4229;

    // 0x1410ec222: mov rbx, rax
    rbx = v3976;

    // 0x1410ec235: imul rcx, r14
    rcx = v4270;

    // 0x1410ec260: mov rdx, r15
    rdx = v2909;

    // 0x1410ec27a: add rcx, rsi
    rcx = v4343;

    // 0x1410ec29f: mov rdx, r15
    rdx = v2909;

    // 0x1410ec2b9: add rcx, rsi
    rcx = v4407;

    // 0x1410ec2de: mov rdx, r15
    rdx = v2909;

    // 0x1410ec2f8: add rcx, rsi
    rcx = v4471;

    // 0x1410ec31d: mov rdx, r15
    rdx = v2909;

    // 0x1410ec337: add rcx, rsi
    rcx = v4535;

    // 0x1410ec35c: mov rdx, r15
    rdx = v2909;

    // 0x1410ec376: add rcx, rsi
    rcx = v4599;

    // 0x1410ec39b: mov rdx, r15
    rdx = v2909;

    // 0x1410ec3b5: add rcx, rsi
    rcx = v4663;

    // 0x1410ec3c6: imul rsi, qword ptr [rbp - 0xe8]
    rsi = t2;

    // 0x1410ec3d8: add rsi, qword ptr [rdx + rcx]
    rsi = v4687;

    // 0x1410ec3f0: mov rcx, r15
    rcx = v2909;

    // 0x1410ec406: mov r11, rdi
    r11 = v2796;

    // 0x1410ec416: mov rsi, rdx
    rsi = v4769;

    // 0x1410ec42a: add rax, rdx
    rax = v4731;

    // 0x1410ec442: add rsi, rcx
    rsi = v4777;

    // 0x1410ec456: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3691;

    // 0x1410ec45d: mov rsi, r9
    rsi = v4847;

    // 0x1410ec460: xor rsi, rdx
    rsi = t3;

    // 0x1410ec463: imul rsi, rdx
    rsi = t4;

    // 0x1410ec467: mov rcx, rsi
    rcx = v4858;

    // 0x1410ec46a: shr rcx, 0x3c
    rcx = t5;

    // 0x1410ec46e: mov rax, rsi
    rax = v4858;

    // 0x1410ec471: shr rax, 0x20
    rax = t6;

    // 0x1410ec475: shr rax, cl
    rax = t7;

    // 0x1410ec482: mov r8, r9
    r8 = v4847;

    // 0x1410ec485: mov r10, r9
    r10 = v4847;

    // 0x1410ec488: xor r8, rdi
    r8 = t8;

    // 0x1410ec48b: imul r8, rdi
    r8 = t9;

    // 0x1410ec48f: mov rcx, r8
    rcx = v4900;

    // 0x1410ec492: shr rcx, 0x3c
    rcx = t10;

    // 0x1410ec496: mov r9, r8
    r9 = v4900;

    // 0x1410ec499: shr r9, 0x20
    r9 = t11;

    // 0x1410ec49d: shr r9, cl
    r9 = t12;

    // 0x1410ec4a0: xor rax, rsi
    rax = t13;

    // 0x1410ec4a3: imul rax, rdx
    rax = t14;

    // 0x1410ec4a7: xor r9, r8
    r9 = t15;

    // 0x1410ec4aa: imul r9, rdi
    r9 = t16;

    // 0x1410ec4ae: xor r9, rax
    r9 = t17;

    // 0x1410ec4bb: add rcx, r9
    rcx = t18;

    // 0x1410ec4be: mov r9, rcx
    r9 = v4960;

    // 0x1410ec4cb: mov rsi, r10
    rsi = v4891;

    // 0x1410ec4ce: xor rsi, rdx
    rsi = t19;

    // 0x1410ec4d1: imul rsi, rdx
    rsi = t20;

    // 0x1410ec4d5: mov rcx, rsi
    rcx = v4981;

    // 0x1410ec4d8: shr rcx, 0x3c
    rcx = t21;

    // 0x1410ec4dc: mov rdi, rsi
    rdi = v4981;

    // 0x1410ec4df: shr rdi, 0x20
    rdi = t22;

    // 0x1410ec4e3: shr rdi, cl
    rdi = t23;

    // 0x1410ec4e6: xor rdi, rsi
    rdi = t24;

    // 0x1410ec4e9: imul rdi, rdx
    rdi = t25;

    // 0x1410ec4ed: xor rdi, rax
    rdi = t26;

    // 0x1410ec4fa: xor rsi, rdi
    rsi = t27;

    // 0x1410ec507: mov rdi, r10
    rdi = v4891;

    // 0x1410ec50a: xor rdi, rdx
    rdi = t28;

    // 0x1410ec50d: imul rdi, rdx
    rdi = t29;

    // 0x1410ec511: mov rcx, rdi
    rcx = v5048;

    // 0x1410ec514: shr rcx, 0x3c
    rcx = t30;

    // 0x1410ec518: mov r8, rdi
    r8 = v5048;

    // 0x1410ec51b: shr r8, 0x20
    r8 = t31;

    // 0x1410ec51f: shr r8, cl
    r8 = t32;

    // 0x1410ec522: xor r8, rdi
    r8 = t33;

    // 0x1410ec525: imul r8, rdx
    r8 = t34;

    // 0x1410ec529: xor r8, rax
    r8 = t35;

    // 0x1410ec536: xor rcx, r8
    rcx = t36;

    // 0x1410ec53b: or rcx, rsi
    rcx = t37;

    // 0x1410ec53e: sete dl
    rdx = t38;

    // 0x1410ec54b: mov rdi, r10
    rdi = v4891;

    // 0x1410ec54e: xor rdi, rsi
    rdi = t39;

    // 0x1410ec551: imul rdi, rsi
    rdi = t40;

    // 0x1410ec555: mov rcx, rdi
    rcx = v5131;

    // 0x1410ec558: shr rcx, 0x3c
    rcx = t41;

    // 0x1410ec55c: mov r8, rdi
    r8 = v5131;

    // 0x1410ec55f: shr r8, 0x20
    r8 = t42;

    // 0x1410ec563: shr r8, cl
    r8 = t43;

    // 0x1410ec566: xor r8, rdi
    r8 = t44;

    // 0x1410ec569: imul r8, rsi
    r8 = t45;

    // 0x1410ec56d: xor r8, rax
    r8 = t46;

    // 0x1410ec582: sete al
    rax = t47;

    // 0x1410ec585: and eax, edx
    rax = t48;

    // 0x1410ec598: imul r9, rax
    r9 = t49;

    // 0x1410ec5ce: mov r11, rcx
    r11 = v5283;

    // 0x1410ec606: mov rax, r11
    rax = v5287;

    // 0x1410ec613: mov r8, r15
    r8 = v5305;

    // 0x1410ec63a: mov rax, r11
    rax = v5287;

    // 0x1410ec641: mov r9, r15
    r9 = v5305;

    // 0x1410ec670: mov rsi, r15
    rsi = v5305;

    // 0x1410ec677: mov r8, r11
    r8 = v5287;

    // 0x1410ec69f: mov rsi, r15
    rsi = v5305;

    // 0x1410ec6a6: mov r9, r11
    r9 = v5287;

    // 0x1410ec6dd: mov rsi, r12
    rsi = v5254;

    // 0x1410ec6e4: mov r8, r14
    r8 = v5243;

    // 0x1410ec70c: mov rsi, r12
    rsi = v5254;

    // 0x1410ec713: mov r9, r14
    r9 = v5243;

    // 0x1410ec753: mov rax, rsi
    rax = v5943;

    // 0x1410ec75a: or rdi, rax
    rdi = v5947;

    // 0x1410ec79e: or rdi, rax
    rdi = v6058;

    // 0x1410ec7a1: mov rcx, r11
    rcx = v5287;

    // 0x1410ec7a8: mov rax, r15
    rax = v5305;

    // 0x1410ec7b4: mov rcx, rsi
    rcx = v6107;

    // 0x1410ec7c8: or rdi, rcx
    rdi = v6111;

    // 0x1410ec7cf: mov rcx, r11
    rcx = v5287;

    // 0x1410ec7d6: mov rdx, r15
    rdx = v5305;

    // 0x1410ec810: or rdi, rax
    rdi = v6238;

    // 0x1410ec813: mov rcx, r12
    rcx = v5254;

    // 0x1410ec81a: mov rdx, r14
    rdx = v5243;

    // 0x1410ec829: mov rcx, r8
    rcx = v6289;

    // 0x1410ec83d: or rdi, rcx
    rdi = v6293;

    // 0x1410ec847: mov rcx, r12
    rcx = v5254;

    // 0x1410ec84e: mov rsi, r14
    rsi = v5243;

    // 0x1410ec88a: or rdi, rax
    rdi = v6427;

    // 0x1410ec88d: mov rax, r14
    rax = v5243;

    // 0x1410ec89b: mov rcx, r12
    rcx = v5254;

    // 0x1410ec8a7: mov rax, rdx
    rax = v6487;

    // 0x1410ec8aa: mov r8, rdx
    r8 = v6487;

    // 0x1410ec8be: or rdi, rax
    rdi = v6493;

    // 0x1410ec8c1: mov rsi, r11
    rsi = v5287;

    // 0x1410ec8c8: mov r9, r15
    r9 = v5305;

    // 0x1410ec8dc: mov rdx, r11
    rdx = v5287;

    // 0x1410ec8df: mov r14, r11
    r14 = v5287;

    // 0x1410ec8e6: mov r11, r12
    r11 = v5254;

    // 0x1410ec8ed: mov r10, r15
    r10 = v5305;

    // 0x1410ec92a: or rdi, rax
    rdi = v6660;

    // 0x1410ec937: mov r11, rdi
    r11 = v6676;

    // 0x1410ec93a: xor r11, rax
    r11 = v6683;

    // 0x1410ec941: mov rcx, r11
    rcx = v6694;

    // 0x1410ec948: mov r8, r11
    r8 = v6694;

    // 0x1410ec959: mov rbx, r8
    rbx = v6730;

    // 0x1410ec966: mov r11, rdi
    r11 = v6676;

    // 0x1410ec969: xor r11, rax
    r11 = v6736;

    // 0x1410ec970: mov rcx, r11
    rcx = v6747;

    // 0x1410ec977: mov r8, r11
    r8 = v6747;

    // 0x1410ec9f4: mov rax, r14
    rax = v6560;

    // 0x1410ec9fb: mov rdx, r15
    rdx = v5305;

    // 0x1410eca2e: mov r9, qword ptr [rbp - 0x198]
    r9 = v4137;

    // 0x1410eca4c: mov r8, rsi
    r8 = v7137;

    // 0x1410ecaa9: mov r8, r9
    r8 = v7105;

    // 0x1410ecabf: mov rsi, rdx
    rsi = v7332;

    // 0x1410ecade: mov r14, r9
    r14 = v7105;

    // 0x1410ecb22: mov r9, r11
    r9 = v7487;

    // 0x1410ecb25: xor r9, rax
    r9 = v7494;

    // 0x1410ecb2c: mov rcx, r9
    rcx = v7505;

    // 0x1410ecb33: mov rsi, r9
    rsi = v7505;

    // 0x1410ecb47: mov rbx, r11
    rbx = v7487;

    // 0x1410ecb4a: xor rbx, r10
    rbx = v7534;

    // 0x1410ecb51: mov rcx, rbx
    rcx = v7545;

    // 0x1410ecb58: mov rdx, rbx
    rdx = v7545;

    // 0x1410ecb7e: mov rdx, r14
    rdx = v7389;

    // 0x1410ecbbf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5243;

    // 0x1410ecbd2: mov r8, r12
    r8 = v5254;

    // 0x1410ecbfa: mov rax, rsi
    rax = v7759;

    // 0x1410ecc01: mov rcx, r12
    rcx = v5254;

    // 0x1410ecc33: mov r10, rsi
    r10 = v7759;

    // 0x1410ecc67: mov rax, qword ptr [rbp - 0x60]
    rax = v6560;

    // 0x1410eccc9: mov r8, qword ptr [rbp - 0x60]
    r8 = v6560;

    // 0x1410ecd3d: mov rcx, rsi
    rcx = v8386;

    // 0x1410ecd44: or rbx, rcx
    rbx = v8390;

    // 0x1410ecd86: or rbx, rax
    rbx = v8506;

    // 0x1410ecd89: mov r14, qword ptr [rbp - 0x198]
    r14 = v4137;

    // 0x1410ecda8: mov rcx, r8
    rcx = v8552;

    // 0x1410ecdbc: or rbx, rcx
    rbx = v8556;

    // 0x1410ece06: or rbx, rax
    rbx = v8699;

    // 0x1410ece16: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v5254;

    // 0x1410ece1d: mov rax, r8
    rax = v8722;

    // 0x1410ece24: mov r10, qword ptr [rbp - 0x88]
    r10 = v5243;

    // 0x1410ece2b: mov rcx, r10
    rcx = v8733;

    // 0x1410ece3a: mov rax, r9
    rax = v8754;

    // 0x1410ece41: or rbx, rax
    rbx = v8758;

    // 0x1410ece4c: mov rax, r8
    rax = v8722;

    // 0x1410ece53: mov rsi, r10
    rsi = v8733;

    // 0x1410ece8d: or rbx, rax
    rbx = v8892;

    // 0x1410ece9d: mov rsi, r10
    rsi = v8733;

    // 0x1410ecea5: mov rdx, r8
    rdx = v8722;

    // 0x1410eceb3: mov rax, r9
    rax = v8945;

    // 0x1410ecec1: or rbx, rax
    rbx = v8960;

    // 0x1410ecf03: or rbx, rax
    rbx = v9080;

    // 0x1410ecf10: mov rdx, rbx
    rdx = v9087;

    // 0x1410ecf13: xor rdx, rax
    rdx = v9094;

    // 0x1410ecf1a: mov rcx, rdx
    rcx = v9105;

    // 0x1410ecf21: mov r15, rdx
    r15 = v9105;

    // 0x1410ecf3c: mov rdx, rbx
    rdx = v9087;

    // 0x1410ecf3f: xor rdx, rax
    rdx = v9145;

    // 0x1410ecf46: mov rcx, rdx
    rcx = v9156;

    // 0x1410ecf4d: mov rsi, rdx
    rsi = v9156;

    // 0x1410ecf76: mov rax, rsi
    rax = v9215;

    // 0x1410ecf79: mov r9, qword ptr [rbp - 0x20]
    r9 = v5215;

    // 0x1410ecf7d: sub rax, r9
    rax = t50;

    // 0x1410ecf8a: add rcx, rax
    rcx = t51;

    // 0x1410ecf8d: mov r10, rcx
    r10 = v9248;

    // 0x1410ecf9a: mov rsi, r14
    rsi = v8520;

    // 0x1410ecf9d: xor rsi, rax
    rsi = v9258;

    // 0x1410ecfa4: mov rcx, rsi
    rcx = v9269;

    // 0x1410ecfab: mov rdx, rsi
    rdx = v9269;

    // 0x1410ecfc0: imul r10, rcx
    r10 = v9256;

    // 0x1410ecfc4: add r10, r9
    r10 = t52;

    // 0x1410ecfdc: mov rsi, r14
    rsi = v8520;

    // 0x1410ecfdf: xor rsi, rax
    rsi = v9345;

    // 0x1410ecfe6: mov rcx, rsi
    rcx = v9356;

    // 0x1410ecfed: mov r8, rsi
    r8 = v9356;

    // 0x1410ed008: sub r13, r10
    r13 = t53;

    // 0x1410ed01b: setne r10b
    r10 = t54;

    // 0x1410ed02d: mov rsi, r14
    rsi = v8520;

    // 0x1410ed030: xor rsi, rax
    rsi = v9429;

    // 0x1410ed037: mov rcx, rsi
    rcx = v9440;

    // 0x1410ed03e: mov r8, rsi
    r8 = v9440;

    // 0x1410ed071: mov rsi, r14
    rsi = v8520;

    // 0x1410ed074: xor rsi, rax
    rsi = v9503;

    // 0x1410ed07b: mov rcx, rsi
    rcx = v9514;

    // 0x1410ed082: mov r8, rsi
    r8 = v9514;

    // 0x1410ed0b8: mov rsi, r11
    rsi = v7487;

    // 0x1410ed0bb: xor rsi, rax
    rsi = v9584;

    // 0x1410ed0c2: mov rcx, rsi
    rcx = v9595;

    // 0x1410ed0c9: mov r9, rsi
    r9 = v9595;

    // 0x1410ed0da: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7592;

    // 0x1410ed0f8: mov rsi, r11
    rsi = v7487;

    // 0x1410ed0fb: xor rsi, r9
    rsi = v9653;

    // 0x1410ed102: mov rcx, rsi
    rcx = v9664;

    // 0x1410ed109: mov r10, rsi
    r10 = v9664;

    // 0x1410ed134: xor r11, rax
    r11 = v9720;

    // 0x1410ed13b: mov rcx, r11
    rcx = v9729;

    // 0x1410ed142: mov rsi, r11
    rsi = v9729;

    // 0x1410ed16d: mov r10, rbx
    r10 = v9087;

    // 0x1410ed170: xor r10, rsi
    r10 = v9785;

    // 0x1410ed177: mov rcx, r10
    rcx = v9796;

    // 0x1410ed17e: mov r11, r10
    r11 = v9796;

    // 0x1410ed1ae: or r9, r8
    r9 = v9646;

    // 0x1410ed1b1: or r9, rax
    r9 = v9778;

    // 0x1410ed1c6: mov rsi, rdi
    rsi = v6676;

    // 0x1410ed1c9: xor rsi, rax
    rsi = v9893;

    // 0x1410ed1d0: mov rcx, rsi
    rcx = v9904;

    // 0x1410ed1d7: mov r8, rsi
    r8 = v9904;

    // 0x1410ed1ee: mov r14, qword ptr [rbp - 0x38]
    r14 = v6783;

    // 0x1410ed214: mov r8, rbx
    r8 = v9087;

    // 0x1410ed217: xor r8, rax
    r8 = v9978;

    // 0x1410ed21e: mov rcx, r8
    rcx = v9989;

    // 0x1410ed225: mov r9, r8
    r9 = v9989;

    // 0x1410ed258: xor rbx, r8
    rbx = v10052;

    // 0x1410ed25f: mov rcx, rbx
    rcx = v10061;

    // 0x1410ed266: mov rax, rbx
    rax = v10061;

    // 0x1410ed297: mov r8, rdi
    r8 = v6676;

    // 0x1410ed29a: xor r8, rax
    r8 = v10124;

    // 0x1410ed2a1: mov rcx, r8
    rcx = v10135;

    // 0x1410ed2a8: mov r9, r8
    r9 = v10135;

    // 0x1410ed2db: xor rdi, rax
    rdi = v10192;

    // 0x1410ed2e2: mov rcx, rdi
    rcx = v10207;

    // 0x1410ed2e9: mov r8, rdi
    r8 = v10207;

    // 0x1410ed330: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x1410ed339: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2866;

    // 0x1410ed355: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4793;

    // 0x1410ed367: mov rsi, rcx
    rsi = v10359;

    // 0x1410ed36a: mov r9, rcx
    r9 = v10359;

    // 0x1410ed36d: xor rsi, rax
    rsi = v10361;

    // 0x1410ed374: mov rcx, rsi
    rcx = v10374;

    // 0x1410ed37b: mov rdx, rsi
    rdx = v10374;

    // 0x1410ed38f: mov r8, r9
    r8 = v10365;

    // 0x1410ed392: mov r15, r9
    r15 = v10365;

    // 0x1410ed395: xor r8, rdi
    r8 = v10403;

    // 0x1410ed39c: mov rcx, r8
    rcx = v10416;

    // 0x1410ed3a3: mov r9, r8
    r9 = v10416;

    // 0x1410ed3c8: mov r10, rbx
    r10 = v10329;

    // 0x1410ed3d0: mov rax, qword ptr [rbp - 0x20]
    rax = v9315;

    // 0x1410ed3d4: add rax, r13
    rax = v10497;

    // 0x1410ed3e5: sub rcx, rax
    rcx = t55;

    // 0x1410ed3e8: imul rcx, r11
    rcx = v10520;

    // 0x1410ed40d: mov rdi, r15
    rdi = v10407;

    // 0x1410ed414: xor rdi, rsi
    rdi = v10559;

    // 0x1410ed41b: mov rcx, rdi
    rcx = v10574;

    // 0x1410ed422: mov r8, rdi
    r8 = v10574;

    // 0x1410ed454: mov rsi, r15
    rsi = v10407;

    // 0x1410ed457: mov r8, r15
    r8 = v10407;

    // 0x1410ed464: xor rsi, rax
    rsi = v10641;

    // 0x1410ed46b: mov rcx, rsi
    rcx = v10667;

    // 0x1410ed472: mov rdi, rsi
    rdi = v10667;

    // 0x1410ed4a7: mov rsi, r8
    rsi = v10645;

    // 0x1410ed4ae: xor rsi, rax
    rsi = v10740;

    // 0x1410ed4b5: mov rcx, rsi
    rcx = v10755;

    // 0x1410ed4bc: mov r12, rsi
    r12 = v10755;

    // 0x1410ed4c3: shr r12, cl
    r12 = v10770;

    // 0x1410ed4c9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3391;

    // 0x1410ed4e4: mov r8, qword ptr [rbp - 0x80]
    r8 = v3015;

    // 0x1410ed4e8: mov r9, r8
    r9 = v10810;

    // 0x1410ed4eb: xor r9, r13
    r9 = v10808;

    // 0x1410ed4f2: mov rcx, r9
    rcx = v10821;

    // 0x1410ed4f9: mov r11, r9
    r11 = v10821;

    // 0x1410ed50d: mov r14, r8
    r14 = v10810;

    // 0x1410ed510: xor r14, r10
    r14 = v10850;

    // 0x1410ed517: mov rcx, r14
    rcx = v10861;

    // 0x1410ed51e: mov rbx, r14
    rbx = v10861;

    // 0x1410ed54a: mov rax, r12
    rax = v10921;

    // 0x1410ed54d: sub rax, qword ptr [rbp - 0x20]
    rax = t56;

    // 0x1410ed551: sub rax, qword ptr [rbp - 0xb8]
    rax = v10941;

    // 0x1410ed558: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10528;

    // 0x1410ed55f: sub rax, rcx
    rax = t57;

    // 0x1410ed56c: add rdx, rax
    rdx = t58;

    // 0x1410ed57a: add rdx, rcx
    rdx = v10957;

    // 0x1410ed584: mov rax, qword ptr [rbp - 0x30]
    rax = v10499;

    // 0x1410ed588: add rax, rdx
    rax = t59;

    // 0x1410ed595: sub rcx, rax
    rcx = t60;

    // 0x1410ed5cb: mov rdx, r8
    rdx = v10810;

    // 0x1410ed5d2: xor rdx, rax
    rdx = v11085;

    // 0x1410ed5d9: mov rcx, rdx
    rcx = v11100;

    // 0x1410ed5e0: mov rsi, rdx
    rsi = v11100;

    // 0x1410ed60b: mov rdx, r8
    rdx = v10810;

    // 0x1410ed615: xor rdx, rax
    rdx = v11157;

    // 0x1410ed61c: mov rcx, rdx
    rcx = v11172;

    // 0x1410ed623: mov rsi, rdx
    rsi = v11172;

    // 0x1410ed64e: mov r14, r8
    r14 = v10810;

    // 0x1410ed659: xor r14, rax
    r14 = v11229;

    // 0x1410ed660: mov rcx, r14
    rcx = v11246;

    // 0x1410ed667: mov rbx, r14
    rbx = v11246;

    // 0x1410ed67b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7824;

    // 0x1410ed682: mov r10, r12
    r10 = v11277;

    // 0x1410ed685: xor r10, rax
    r10 = v11275;

    // 0x1410ed68c: mov rcx, r10
    rcx = v11288;

    // 0x1410ed693: mov rsi, r10
    rsi = v11288;

    // 0x1410ed6a7: mov r9, r12
    r9 = v11277;

    // 0x1410ed6aa: xor r9, rax
    r9 = v11317;

    // 0x1410ed6b1: mov rcx, r9
    rcx = v11328;

    // 0x1410ed6b8: mov rdx, r9
    rdx = v11328;

    // 0x1410ed6bf: shr rdx, cl
    rdx = v11343;

    // 0x1410ed6cc: mov r8, r12
    r8 = v11277;

    // 0x1410ed6cf: xor r8, rax
    r8 = v11357;

    // 0x1410ed6d6: mov rcx, r8
    rcx = v11368;

    // 0x1410ed6dd: mov rdi, r8
    rdi = v11368;

    // 0x1410ed701: xor r12, r13
    r12 = v11415;

    // 0x1410ed708: mov rcx, r12
    rcx = v11424;

    // 0x1410ed70f: mov rax, r12
    rax = v11424;

    // 0x1410ed72d: sub rbx, qword ptr [rbp - 0x20]
    rbx = t61;

    // 0x1410ed731: sub rbx, qword ptr [rbp - 0xb8]
    rbx = v11473;

    // 0x1410ed738: sub rbx, qword ptr [rbp - 0xb0]
    rbx = t62;

    // 0x1410ed73f: sub rbx, qword ptr [rbp - 0x240]
    rbx = v11489;

    // 0x1410ed746: mov r14, qword ptr [rbp - 0x238]
    r14 = v11053;

    // 0x1410ed74d: sub rbx, r14
    rbx = v11497;

    // 0x1410ed75a: add rcx, rbx
    rcx = t63;

    // 0x1410ed75d: mov r11, qword ptr [rbp - 0x30]
    r11 = v10499;

    // 0x1410ed761: add r11, qword ptr [rbp - 0x218]
    r11 = t64;

    // 0x1410ed768: add r11, qword ptr [rbp - 0x250]
    r11 = t65;

    // 0x1410ed76f: add r11, r14
    r11 = v11535;

    // 0x1410ed772: mov rbx, r11
    rbx = v11543;

    // 0x1410ed77f: add r11, rbx
    r11 = t66;

    // 0x1410ed78a: add r11, rcx
    r11 = v11555;

    // 0x1410ed794: or r15, qword ptr [rbp - 0x248]
    r15 = v10795;

    // 0x1410ed79f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3691;

    // 0x1410ed7a6: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3418;

    // 0x1410ed7ad: sub rbx, r11
    rbx = t67;

    // 0x1410ed7b0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9298;

    // 0x1410ed7bb: or rcx, qword ptr [rbp - 0x1c0]
    rcx = t68;

    // 0x1410ed7c2: or rcx, r15
    rcx = v11632;

    // 0x1410ed7c5: or rcx, qword ptr [rbp - 0x70]
    rcx = v11639;

    // 0x1410ed7c9: or rcx, qword ptr [rbp - 0x78]
    rcx = v11646;

    // 0x1410ed7cd: imul rcx, rbx
    rcx = t69;

    // 0x1410ed7d1: mov rbx, rcx
    rbx = v11660;

    // 0x1410ed827: or rsi, rcx
    rsi = v11701;

    // 0x1410ed841: add rbx, r11
    rbx = t70;

    // 0x1410ed84b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x1410ed85d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2885;

    // 0x1410ed867: or rcx, rsi
    rcx = v11737;

    // 0x1410ed88a: mov r8, rdx
    r8 = v11854;

    // 0x1410ed88d: xor r8, rdi
    r8 = v11856;

    // 0x1410ed894: mov rcx, r8
    rcx = v11867;

    // 0x1410ed89b: mov r9, r8
    r9 = v11867;

    // 0x1410ed8af: mov rbx, rdx
    rbx = v11854;

    // 0x1410ed8b2: xor rbx, r11
    rbx = v11896;

    // 0x1410ed8b9: mov rcx, rbx
    rcx = v11907;

    // 0x1410ed8c0: mov r10, rbx
    r10 = v11907;

    // 0x1410ed8d4: mov r15, rdx
    r15 = v11854;

    // 0x1410ed8d7: xor r15, r14
    r15 = v11936;

    // 0x1410ed8de: mov rcx, r15
    rcx = v11947;

    // 0x1410ed8e5: mov r12, r15
    r12 = v11947;

    // 0x1410ed8f9: xor rdx, rsi
    rdx = v11976;

    // 0x1410ed900: mov rcx, rdx
    rcx = v11985;

    // 0x1410ed907: mov rax, rdx
    rax = v11985;

    // 0x1410ed946: or rdi, rcx
    rdi = v12045;

    // 0x1410ed968: or rcx, rdi
    rcx = v12079;

    // 0x1410ed96f: mov rax, qword ptr [rbp - 0x260]
    rax = v8686;

    // 0x1410ed98c: mov r9, rdx
    r9 = v12156;

    // 0x1410ed98f: xor r9, rcx
    r9 = v12158;

    // 0x1410ed996: mov rcx, r9
    rcx = v12169;

    // 0x1410ed99d: mov rdi, r9
    rdi = v12169;

    // 0x1410ed9b1: mov r11, rdx
    r11 = v12156;

    // 0x1410ed9b4: xor r11, r10
    r11 = v12198;

    // 0x1410ed9bb: mov rcx, r11
    rcx = v12209;

    // 0x1410ed9c2: mov rbx, r11
    rbx = v12209;

    // 0x1410ed9d6: mov r15, rdx
    r15 = v12156;

    // 0x1410ed9e0: xor r15, r14
    r15 = v12238;

    // 0x1410ed9e7: mov rcx, r15
    rcx = v12260;

    // 0x1410ed9ee: mov r12, r15
    r12 = v12260;

    // 0x1410eda02: xor rdx, r13
    rdx = v12289;

    // 0x1410eda09: mov rcx, rdx
    rcx = v12298;

    // 0x1410eda10: mov rax, rdx
    rax = v12298;

    // 0x1410eda63: or rsi, rcx
    rsi = v12377;

    // 0x1410eda7f: or rcx, rsi
    rcx = v12411;

    // 0x1410eda9e: mov r9, rdx
    r9 = v12478;

    // 0x1410edaa1: xor r9, rcx
    r9 = v12480;

    // 0x1410edaa8: mov rcx, r9
    rcx = v12491;

    // 0x1410edaaf: mov rdi, r9
    rdi = v12491;

    // 0x1410edac3: mov r11, rdx
    r11 = v12478;

    // 0x1410edac6: xor r11, r10
    r11 = v12520;

    // 0x1410edacd: mov rcx, r11
    rcx = v12531;

    // 0x1410edad4: mov rbx, r11
    rbx = v12531;

    // 0x1410edadb: shr rbx, cl
    rbx = v12546;

    // 0x1410edae8: mov r15, rdx
    r15 = v12478;

    // 0x1410edaeb: xor r15, r14
    r15 = v12560;

    // 0x1410edaf2: mov rcx, r15
    rcx = v12571;

    // 0x1410edaf9: mov r12, r15
    r12 = v12571;

    // 0x1410edb0d: xor rdx, r13
    rdx = v12600;

    // 0x1410edb14: mov rcx, rdx
    rcx = v12609;

    // 0x1410edb1b: mov rsi, rdx
    rsi = v12609;

    // 0x1410edb72: or rcx, rax
    rcx = v12695;

    // 0x1410edb8e: or rax, rcx
    rax = v12729;

    // 0x1410edba2: mov rdx, r8
    rdx = v12795;

    // 0x1410edbea: mov rax, rcx
    rax = v12859;

    // 0x1410edbf0: mov rdi, rax
    rdi = v12870;

    // 0x1410edc0b: mov r14, qword ptr [rbp - 0x108]
    r14 = v3444;

    // 0x1410edc12: sub rdi, r14
    rdi = v12875;

    // 0x1410edc15: mov r11, qword ptr [rbp - 0x110]
    r11 = v3431;

    // 0x1410edc1c: sbb rbx, r11
    rbx = v12895;

    // 0x1410edc1f: mov rax, qword ptr [rbp - 0x30]
    rax = v11810;

    // 0x1410edc23: imul rbx, rax
    rbx = v12915;

    // 0x1410edc27: imul rdi, rax
    rdi = v12905;

    // 0x1410edc2b: mov r9, rdi
    r9 = v12929;

    // 0x1410edc2e: add r9, r14
    r9 = v12933;

    // 0x1410edc31: mov r10, rbx
    r10 = v12925;

    // 0x1410edc34: adc r10, r11
    r10 = v12943;

    // 0x1410edc53: mov rax, rcx
    rax = v12859;

    // 0x1410edc5f: sub rax, r14
    rax = v12967;

    // 0x1410edc62: sbb r8, r11
    r8 = v12980;

    // 0x1410edc65: mov rcx, rdi
    rcx = v12929;

    // 0x1410edcb8: add r9, rax
    r9 = v12935;

    // 0x1410edcbb: adc r10, r8
    r10 = v12945;

    // 0x1410edccd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3391;

    // 0x1410edce7: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10890;

    // 0x1410edcf4: sub rcx, rax
    rcx = v13006;

    // 0x1410edcf7: sbb r11, r8
    r11 = v13016;

    // 0x1410edcfa: imul r11, rdx
    r11 = v13242;

    // 0x1410edcfe: mov rax, rcx
    rax = v13234;

    // 0x1410edd01: mul rdx
    rax = v13254;

    // 0x1410edd04: add rdx, r11
    rdx = v13250;

    // 0x1410edd32: or rcx, qword ptr [rbp - 0x28]
    rcx = v10342;

    // 0x1410edd36: mov r14, qword ptr [rbp - 0x20]
    r14 = v11593;

    // 0x1410edd3a: or rcx, r14
    rcx = v13338;

    // 0x1410edd3d: or rcx, rsi
    rcx = v13347;

    // 0x1410edd40: or rcx, qword ptr [rbp - 0x78]
    rcx = v13354;

    // 0x1410edd4e: imul rax, rcx
    rax = v13368;

    // 0x1410edd5f: imul rdx, qword ptr [rbp - 0x120]
    rdx = v3457;

    // 0x1410edd6e: mov r8, qword ptr [rbp - 0x128]
    r8 = v3483;

    // 0x1410edd75: mov r15, qword ptr [rbp - 0x88]
    r15 = v5243;

    // 0x1410edd7c: sub r8, r15
    r8 = v13399;

    // 0x1410edd7f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3470;

    // 0x1410edd86: mov r11, qword ptr [rbp - 0x60]
    r11 = v6560;

    // 0x1410edd8a: sbb rsi, r11
    rsi = v13411;

    // 0x1410eddba: or r10, rdi
    r10 = v13198;

    // 0x1410eddbd: mov rax, r10
    rax = v13478;

    // 0x1410eddc7: or rdx, rsi
    rdx = v13492;

    // 0x1410eddca: add rax, r15
    rax = v13401;

    // 0x1410eddf0: mov rax, qword ptr [rbp - 0x188]
    rax = v3496;

    // 0x1410eddf7: mov rsi, qword ptr [rbp - 0x298]
    rsi = v4621;

    // 0x1410eddfe: sub rax, rsi
    rax = v13575;

    // 0x1410ede04: or rdx, r14
    rdx = v13345;

    // 0x1410ede0b: add rax, rsi
    rax = v13577;

    // 0x1410ede15: mov rax, qword ptr [rbp - 0x210]
    rax = v3509;

    // 0x1410ede1c: mov rsi, qword ptr [rbp - 0x258]
    rsi = v10407;

    // 0x1410ede23: sub rax, rsi
    rax = v13619;

    // 0x1410ede2a: mov r9, rdx
    r9 = v13589;

    // 0x1410ede34: add rax, rsi
    rax = v13621;

    // 0x1410ede45: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3535;

    // 0x1410ede4c: sub rdx, rsi
    rdx = v13671;

    // 0x1410ede54: mov rax, qword ptr [rbp - 0x148]
    rax = v3522;

    // 0x1410ede5b: sbb rax, rdi
    rax = v13683;

    // 0x1410ede62: mov r8, rax
    r8 = v13693;

    // 0x1410ede65: mov rax, r10
    rax = v13478;

    // 0x1410ede6b: or rdx, r8
    rdx = v13697;

    // 0x1410ede6e: add rax, rsi
    rax = v13669;

    // 0x1410ede82: mov rax, qword ptr [rbp - 0x190]
    rax = v3548;

    // 0x1410ede89: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v4557;

    // 0x1410ede90: sub rax, rdx
    rax = v13751;

    // 0x1410ede97: add rax, rdx
    rax = v13753;

    // 0x1410edeab: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3574;

    // 0x1410edeb2: sub rdx, rsi
    rdx = v13790;

    // 0x1410edeba: mov rax, qword ptr [rbp - 0x160]
    rax = v3561;

    // 0x1410edec1: sbb rax, rdi
    rax = v13802;

    // 0x1410edec8: mov r8, rax
    r8 = v13812;

    // 0x1410edecb: mov rax, r10
    rax = v13478;

    // 0x1410eded8: or rdx, r8
    rdx = v13816;

    // 0x1410ededb: add rax, rsi
    rax = v13788;

    // 0x1410edef9: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3600;

    // 0x1410edf00: sub rdx, rsi
    rdx = v13885;

    // 0x1410edf08: mov rax, qword ptr [rbp - 0x170]
    rax = v3587;

    // 0x1410edf0f: sbb rax, rdi
    rax = v13897;

    // 0x1410edf16: mov r8, rax
    r8 = v13907;

    // 0x1410edf19: mov rax, r10
    rax = v13478;

    // 0x1410edf1f: or rdx, r8
    rdx = v13911;

    // 0x1410edf22: add rax, rsi
    rax = v13883;

    // 0x1410edf40: imul rax, rcx
    rax = v13965;

    // 0x1410edf51: mov r8, rcx
    r8 = v13973;

    // 0x1410edf87: mov rdi, rax
    rdi = v14027;

    // 0x1410edf8a: xor rdi, rsi
    rdi = v14034;

    // 0x1410edf91: mov rcx, rdi
    rcx = v14045;

    // 0x1410edf98: mov rdx, rdi
    rdx = v14045;

    // 0x1410edfa2: imul r8, qword ptr [rbp - 0x178]
    r8 = v3613;

    // 0x1410edfc2: mov rdi, rax
    rdi = v14027;

    // 0x1410edfc5: xor rdi, rsi
    rdi = v14100;

    // 0x1410edfcc: mov rcx, rdi
    rcx = v14111;

    // 0x1410edfd3: mov r8, rdi
    r8 = v14111;

    // 0x1410edffe: mov r8, rax
    r8 = v14027;

    // 0x1410ee001: xor r8, rsi
    r8 = v14167;

    // 0x1410ee008: mov rcx, r8
    rcx = v14178;

    // 0x1410ee00f: mov r9, r8
    r9 = v14178;

    // 0x1410ee030: or rsi, rdi
    rsi = v14160;

    // 0x1410ee03d: xor rax, r8
    rax = v14241;

    // 0x1410ee044: mov rcx, rax
    rcx = v14250;

    // 0x1410ee04b: mov rdi, rax
    rdi = v14250;

    // 0x1410ee06c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3015;

    // 0x1410ee070: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3278;

    // 0x1410ee07e: imul rcx, qword ptr [rbp - 0x1c0]
    rcx = t71;

    // 0x1410ee08d: add rdx, rcx
    rdx = t72;

    // 0x1410ee097: or rax, rsi
    rax = v14234;

    // 0x1410ee0ae: mov rcx, qword ptr [rbp - 0x280]
    rcx = v7137;

    // 0x1410ee0ea: mov rdi, rcx
    rdi = v14445;

    // 0x1410ee0ed: mov rbx, rcx
    rbx = v14445;

    // 0x1410ee0f0: xor rdi, rdx
    rdi = v14454;

    // 0x1410ee0f7: mov rcx, rdi
    rcx = v14467;

    // 0x1410ee0fe: mov rsi, rdi
    rsi = v14467;

    // 0x1410ee119: mov r8, rbx
    r8 = v14458;

    // 0x1410ee11c: xor r8, rdi
    r8 = v14507;

    // 0x1410ee123: mov rcx, r8
    rcx = v14518;

    // 0x1410ee12a: mov rdx, r8
    rdx = v14518;

    // 0x1410ee148: mov r9, rbx
    r9 = v14458;

    // 0x1410ee14b: xor r9, r8
    r9 = v14565;

    // 0x1410ee152: mov rcx, r9
    rcx = v14576;

    // 0x1410ee159: mov rdi, r9
    rdi = v14576;

    // 0x1410ee184: xor rbx, rsi
    rbx = v14632;

    // 0x1410ee18b: mov rcx, rbx
    rcx = v14641;

    // 0x1410ee192: mov r8, rbx
    r8 = v14641;

    // 0x1410ee1a9: or rcx, r11
    rcx = v14607;

    // 0x1410ee1c3: or rdx, rcx
    rdx = v14679;

    // 0x1410ee1c9: mov rbx, qword ptr [rbp - 0x270]
    rbx = v8945;

    // 0x1410ee1d9: mov rcx, qword ptr [rbp - 0x200]
    rcx = v9067;

    // 0x1410ee1f5: mov r8, rbx
    r8 = v14762;

    // 0x1410ee1f8: xor r8, rdi
    r8 = v14769;

    // 0x1410ee1ff: mov rcx, r8
    rcx = v14780;

    // 0x1410ee206: mov rsi, r8
    rsi = v14780;

    // 0x1410ee221: mov r8, rbx
    r8 = v14762;

    // 0x1410ee224: xor r8, rdi
    r8 = v14820;

    // 0x1410ee22b: mov rcx, r8
    rcx = v14831;

    // 0x1410ee232: mov r9, r8
    r9 = v14831;

    // 0x1410ee25d: mov r9, rbx
    r9 = v14762;

    // 0x1410ee260: xor r9, r8
    r9 = v14887;

    // 0x1410ee267: mov rcx, r9
    rcx = v14898;

    // 0x1410ee26e: mov r11, r9
    r11 = v14898;

    // 0x1410ee299: xor rbx, r9
    rbx = v14954;

    // 0x1410ee2a0: mov rcx, rbx
    rcx = v14963;

    // 0x1410ee2a7: mov r11, rbx
    r11 = v14963;

    // 0x1410ee2b1: or r8, rdi
    r8 = v14880;

    // 0x1410ee2cf: or rcx, r8
    rcx = v14992;

    // 0x1410ee2e5: mov rbx, qword ptr [rbp - 0x290]
    rbx = v7332;

    // 0x1410ee316: mov rdi, rbx
    rdi = v15119;

    // 0x1410ee319: xor rdi, rax
    rdi = v15126;

    // 0x1410ee320: mov rcx, rdi
    rcx = v15137;

    // 0x1410ee327: mov r8, rdi
    r8 = v15137;

    // 0x1410ee33e: mov r11, rbx
    r11 = v15119;

    // 0x1410ee341: xor r11, r9
    r11 = v15173;

    // 0x1410ee348: mov rcx, r11
    rcx = v15184;

    // 0x1410ee34f: mov rdi, r11
    rdi = v15184;

    // 0x1410ee371: mov r9, rbx
    r9 = v15119;

    // 0x1410ee374: xor r9, rax
    r9 = v15235;

    // 0x1410ee37b: mov rcx, r9
    rcx = v15246;

    // 0x1410ee382: mov r11, r9
    r11 = v15246;

    // 0x1410ee3b0: or r8, rcx
    r8 = v15277;

    // 0x1410ee3bd: xor rbx, r9
    rbx = v15318;

    // 0x1410ee3c4: mov rcx, rbx
    rcx = v15327;

    // 0x1410ee3cb: mov r11, rbx
    r11 = v15327;

    // 0x1410ee3f3: or rcx, r8
    rcx = v15311;

    // 0x1410ee412: mov r8, rdi
    r8 = v15423;

    // 0x1410ee415: xor r8, r11
    r8 = v15425;

    // 0x1410ee41c: mov rcx, r8
    rcx = v15436;

    // 0x1410ee423: mov r9, r8
    r9 = v15436;

    // 0x1410ee43a: mov r12, rdi
    r12 = v15423;

    // 0x1410ee43d: xor r12, r15
    r12 = v15472;

    // 0x1410ee444: mov rcx, r12
    rcx = v15483;

    // 0x1410ee44b: mov r8, r12
    r8 = v15483;

    // 0x1410ee46d: mov r15, rdi
    r15 = v15423;

    // 0x1410ee470: xor r15, r11
    r15 = v15534;

    // 0x1410ee477: mov rcx, r15
    rcx = v15545;

    // 0x1410ee47e: mov r12, r15
    r12 = v15545;

    // 0x1410ee4ac: or r9, rcx
    r9 = v15576;

    // 0x1410ee4b9: xor rdi, r11
    rdi = v15617;

    // 0x1410ee4c0: mov rcx, rdi
    rcx = v15626;

    // 0x1410ee4c7: mov r15, rdi
    r15 = v15626;

    // 0x1410ee4f0: or rcx, r9
    rcx = v15610;

    // 0x1410ee4f7: mov rbx, rsi
    rbx = v15710;

    // 0x1410ee501: mov rcx, qword ptr [rbp - 0x278]
    rcx = v8879;

    // 0x1410ee51e: mov r9, rsi
    r9 = v15742;

    // 0x1410ee521: xor r9, rdi
    r9 = v15744;

    // 0x1410ee528: mov rcx, r9
    rcx = v15755;

    // 0x1410ee52f: mov r8, r9
    r8 = v15755;

    // 0x1410ee54a: mov r11, rsi
    r11 = v15742;

    // 0x1410ee54d: xor r11, r9
    r11 = v15795;

    // 0x1410ee554: mov rcx, r11
    rcx = v15806;

    // 0x1410ee55b: mov rdi, r11
    rdi = v15806;

    // 0x1410ee579: mov r15, rsi
    r15 = v15742;

    // 0x1410ee57c: xor r15, r11
    r15 = v15853;

    // 0x1410ee583: mov rcx, r15
    rcx = v15864;

    // 0x1410ee58a: mov r9, r15
    r9 = v15864;

    // 0x1410ee5b5: xor rsi, r8
    rsi = v15920;

    // 0x1410ee5bc: mov rcx, rsi
    rcx = v15929;

    // 0x1410ee5c3: mov r11, rsi
    r11 = v15929;

    // 0x1410ee5da: or rcx, r12
    rcx = v15895;

    // 0x1410ee5ff: or rdi, rcx
    rdi = v15967;

    // 0x1410ee60a: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v6414;

    // 0x1410ee627: mov r9, rdx
    r9 = v16059;

    // 0x1410ee62a: xor r9, rdi
    r9 = v16061;

    // 0x1410ee631: mov rcx, r9
    rcx = v16072;

    // 0x1410ee638: mov r8, r9
    r8 = v16072;

    // 0x1410ee653: mov r11, rdx
    r11 = v16059;

    // 0x1410ee656: xor r11, r9
    r11 = v16112;

    // 0x1410ee65d: mov rcx, r11
    rcx = v16123;

    // 0x1410ee664: mov rdi, r11
    rdi = v16123;

    // 0x1410ee682: mov r15, rdx
    r15 = v16059;

    // 0x1410ee685: xor r15, r11
    r15 = v16170;

    // 0x1410ee68c: mov rcx, r15
    rcx = v16181;

    // 0x1410ee693: mov r9, r15
    r9 = v16181;

    // 0x1410ee6be: xor rdx, r8
    rdx = v16237;

    // 0x1410ee6c5: mov rcx, rdx
    rcx = v16246;

    // 0x1410ee6cc: mov r11, rdx
    r11 = v16246;

    // 0x1410ee6e3: or rcx, r12
    rcx = v16212;

    // 0x1410ee707: or rdi, rcx
    rdi = v16284;

    // 0x1410ee716: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v6647;

    // 0x1410ee733: mov r11, rsi
    r11 = v16376;

    // 0x1410ee736: xor r11, r9
    r11 = v16378;

    // 0x1410ee73d: mov rcx, r11
    rcx = v16389;

    // 0x1410ee744: mov r8, r11
    r8 = v16389;

    // 0x1410ee758: mov r12, rsi
    r12 = v16376;

    // 0x1410ee75b: xor r12, r15
    r12 = v16418;

    // 0x1410ee762: mov rcx, r12
    rcx = v16429;

    // 0x1410ee769: mov rdi, r12
    rdi = v16429;

    // 0x1410ee79b: mov r11, rsi
    r11 = v16376;

    // 0x1410ee79e: xor r11, r8
    r11 = v16496;

    // 0x1410ee7a5: mov rcx, r11
    rcx = v16507;

    // 0x1410ee7ac: mov r15, r11
    r15 = v16507;

    // 0x1410ee7cd: or r8, r9
    r8 = v16489;

    // 0x1410ee7d0: xor rsi, rax
    rsi = v15235;

    // 0x1410ee7d7: mov rcx, rsi
    rcx = v16577;

    // 0x1410ee7de: mov r9, rsi
    r9 = v16577;

    // 0x1410ee806: or rcx, r8
    rcx = v16563;

    // 0x1410ee815: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v6045;

    // 0x1410ee832: mov r9, rsi
    r9 = v16684;

    // 0x1410ee835: xor r9, r8
    r9 = v16686;

    // 0x1410ee83c: mov rcx, r9
    rcx = v16697;

    // 0x1410ee843: mov rdi, r9
    rdi = v16697;

    // 0x1410ee85e: mov r11, rsi
    r11 = v16684;

    // 0x1410ee861: xor r11, r8
    r11 = v16737;

    // 0x1410ee868: mov rcx, r11
    rcx = v16748;

    // 0x1410ee86f: mov r9, r11
    r9 = v16748;

    // 0x1410ee88d: mov r15, rsi
    r15 = v16684;

    // 0x1410ee890: xor r15, r11
    r15 = v16795;

    // 0x1410ee897: mov rcx, r15
    rcx = v16806;

    // 0x1410ee89e: mov r8, r15
    r8 = v16806;

    // 0x1410ee8a5: shr r8, cl
    r8 = v16821;

    // 0x1410ee8c9: xor rsi, r9
    rsi = v16862;

    // 0x1410ee8d0: mov rcx, rsi
    rcx = v16871;

    // 0x1410ee8d7: mov r11, rsi
    r11 = v16871;

    // 0x1410ee8de: shr r11, cl
    r11 = v16886;

    // 0x1410ee8ee: or rcx, r12
    rcx = v16837;

    // 0x1410ee916: or rdi, rcx
    rdi = v16909;

    // 0x1410ee91c: mov rcx, rax
    rcx = v16980;

    // 0x1410ee923: mov rax, qword ptr [rbp - 0x2a0]
    rax = v8493;

    // 0x1410ee945: mov r9, rax
    r9 = v17021;

    // 0x1410ee948: xor r9, r8
    r9 = v17023;

    // 0x1410ee94f: mov rcx, r9
    rcx = v17034;

    // 0x1410ee956: mov rdx, r9
    rdx = v17034;

    // 0x1410ee97d: mov rdi, rax
    rdi = v17021;

    // 0x1410ee980: xor rdi, rsi
    rdi = v17090;

    // 0x1410ee987: mov rcx, rdi
    rcx = v17101;

    // 0x1410ee98e: mov r8, rdi
    r8 = v17101;

    // 0x1410ee9b9: mov r8, rax
    r8 = v17021;

    // 0x1410ee9bc: xor r8, rdi
    r8 = v17157;

    // 0x1410ee9c3: mov rcx, r8
    rcx = v17168;

    // 0x1410ee9ca: mov r9, r8
    r9 = v17168;

    // 0x1410ee9f5: xor rax, r8
    rax = v17224;

    // 0x1410ee9fc: mov rcx, rax
    rcx = v17233;

    // 0x1410eea03: mov r9, rax
    r9 = v17233;

    // 0x1410eea0d: or rdi, rsi
    rdi = v17150;

    // 0x1410eea29: or rax, rdi
    rax = v17262;

    // 0x1410eea2f: mov rbx, rcx
    rbx = v17310;

    // 0x1410eea52: mov rdi, rax
    rdi = v17342;

    // 0x1410eea55: xor rdi, rsi
    rdi = v17344;

    // 0x1410eea5c: mov rcx, rdi
    rcx = v17355;

    // 0x1410eea63: mov rdx, rdi
    rdx = v17355;

    // 0x1410eea77: mov r9, rax
    r9 = v17342;

    // 0x1410eea7a: xor r9, r8
    r9 = v17384;

    // 0x1410eea81: mov rcx, r9
    rcx = v17395;

    // 0x1410eea88: mov r11, r9
    r11 = v17395;

    // 0x1410eeaba: mov r8, rax
    r8 = v17342;

    // 0x1410eeabd: xor r8, rsi
    r8 = v17462;

    // 0x1410eeac4: mov rcx, r8
    rcx = v17473;

    // 0x1410eeacb: mov r9, r8
    r9 = v17473;

    // 0x1410eeaec: or rsi, rdi
    rsi = v17455;

    // 0x1410eeaf9: xor rax, rdi
    rax = v17536;

    // 0x1410eeb00: mov rcx, rax
    rcx = v17545;

    // 0x1410eeb07: mov r8, rax
    r8 = v17545;

    // 0x1410eeb30: or rax, rsi
    rax = v17529;

    // 0x1410eeb5b: mov r9, rdx
    r9 = v17659;

    // 0x1410eeb5e: xor r9, r8
    r9 = v17661;

    // 0x1410eeb65: mov rcx, r9
    rcx = v17672;

    // 0x1410eeb6c: mov rdi, r9
    rdi = v17672;

    // 0x1410eeb80: mov r12, rdx
    r12 = v17659;

    // 0x1410eeb83: xor r12, r15
    r12 = v17701;

    // 0x1410eeb8a: mov rcx, r12
    rcx = v17712;

    // 0x1410eeb91: mov rsi, r12
    rsi = v17712;

    // 0x1410eeb98: shr rsi, cl
    rsi = v17727;

    // 0x1410eebc3: mov r9, rdx
    r9 = v17659;

    // 0x1410eebc6: xor r9, rdi
    r9 = v17779;

    // 0x1410eebcd: mov rcx, r9
    rcx = v17790;

    // 0x1410eebd4: mov r15, r9
    r15 = v17790;

    // 0x1410eebdb: shr r15, cl
    r15 = v17805;

    // 0x1410eebf5: or rdi, r8
    rdi = v17772;

    // 0x1410eec02: xor rdx, r8
    rdx = v17853;

    // 0x1410eec09: mov rcx, rdx
    rcx = v17862;

    // 0x1410eec10: mov r9, rdx
    r9 = v17862;

    // 0x1410eec17: shr r9, cl
    r9 = v17877;

    // 0x1410eec34: or rcx, rdi
    rcx = v17846;

    // 0x1410eec51: mov r8, rdi
    r8 = v17951;

    // 0x1410eec54: xor r8, rdx
    r8 = v17953;

    // 0x1410eec5b: mov rcx, r8
    rcx = v17964;

    // 0x1410eec62: mov r15, r8
    r15 = v17964;

    // 0x1410eec85: mov r8, rdi
    r8 = v17951;

    // 0x1410eec88: xor r8, rax
    r8 = v18020;

    // 0x1410eec8f: mov rcx, r8
    rcx = v18031;

    // 0x1410eec96: mov rdx, r8
    rdx = v18031;

    // 0x1410eecb4: mov r12, rdi
    r12 = v17951;

    // 0x1410eecb7: xor r12, r8
    r12 = v18078;

    // 0x1410eecbe: mov rcx, r12
    rcx = v18089;

    // 0x1410eecc5: mov rax, r12
    rax = v18089;

    // 0x1410eecf0: xor rdi, rdx
    rdi = v18145;

    // 0x1410eecf7: mov rcx, rdi
    rcx = v18154;

    // 0x1410eecfe: mov r8, rdi
    r8 = v18154;

    // 0x1410eed15: or rcx, rsi
    rcx = v18120;

    // 0x1410eed2f: or rax, rcx
    rax = v18192;

    // 0x1410eed48: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v6225;

    // 0x1410eed65: mov r8, rsi
    r8 = v18277;

    // 0x1410eed68: xor r8, rdx
    r8 = v18279;

    // 0x1410eed6f: mov rcx, r8
    rcx = v18290;

    // 0x1410eed76: mov rdi, r8
    rdi = v18290;

    // 0x1410eed8a: mov r15, rsi
    r15 = v18277;

    // 0x1410eed8d: xor r15, rbx
    r15 = v18319;

    // 0x1410eed94: mov rcx, r15
    rcx = v18330;

    // 0x1410eed9b: mov r12, r15
    r12 = v18330;

    // 0x1410eeda2: shr r12, cl
    r12 = v18345;

    // 0x1410eedcd: mov rbx, rsi
    rbx = v18277;

    // 0x1410eedd0: xor rbx, rdx
    rbx = v18397;

    // 0x1410eedd7: mov rcx, rbx
    rcx = v18408;

    // 0x1410eedde: mov r15, rbx
    r15 = v18408;

    // 0x1410eedff: or rdx, r8
    rdx = v18390;

    // 0x1410eee0c: xor rsi, r8
    rsi = v18471;

    // 0x1410eee13: mov rcx, rsi
    rcx = v18480;

    // 0x1410eee1a: mov rbx, rsi
    rbx = v18480;

    // 0x1410eee3e: or rcx, rdx
    rcx = v18464;

    // 0x1410eee5e: mov rbx, rdi
    rbx = v18569;

    // 0x1410eee61: xor rbx, rdx
    rbx = v18571;

    // 0x1410eee68: mov rcx, rbx
    rcx = v18582;

    // 0x1410eee6f: mov r8, rbx
    r8 = v18582;

    // 0x1410eee96: mov rbx, rdi
    rbx = v18569;

    // 0x1410eee99: xor rbx, rdx
    rbx = v18645;

    // 0x1410eeea0: mov rcx, rbx
    rcx = v18656;

    // 0x1410eeea7: mov rax, rbx
    rax = v18656;

    // 0x1410eeec5: mov rbx, rdi
    rbx = v18569;

    // 0x1410eeec8: xor rbx, r9
    rbx = v18703;

    // 0x1410eeecf: mov rcx, rbx
    rcx = v18714;

    // 0x1410eeed6: mov r12, rbx
    r12 = v18714;

    // 0x1410eef01: xor rdi, r8
    rdi = v18770;

    // 0x1410eef08: mov rcx, rdi
    rcx = v18779;

    // 0x1410eef0f: mov r9, rdi
    r9 = v18779;

    // 0x1410eef26: or rcx, rdx
    rcx = v18745;

    // 0x1410eef40: or rax, rcx
    rax = v18817;

    // 0x1410eef61: mov r8, qword ptr [rbp - 0x2e8]
    r8 = v6981;

    // 0x1410eef68: mov rdi, r8
    rdi = v18882;

    // 0x1410eef6b: xor rdi, rdx
    rdi = v18880;

    // 0x1410eef72: mov rcx, rdi
    rcx = v18893;

    // 0x1410eef79: mov rax, rdi
    rax = v18893;

    // 0x1410eef97: mov rsi, r8
    rsi = v18882;

    // 0x1410eef9a: xor rsi, rdx
    rsi = v18940;

    // 0x1410eefa1: mov rcx, rsi
    rcx = v18951;

    // 0x1410eefa8: mov rdi, rsi
    rdi = v18951;

    // 0x1410eefd3: mov rdi, r8
    rdi = v18882;

    // 0x1410eefd6: xor rdi, rdx
    rdi = v19007;

    // 0x1410eefdd: mov rcx, rdi
    rcx = v19018;

    // 0x1410eefe4: mov r9, rdi
    r9 = v19018;

    // 0x1410ef00f: xor r8, rdi
    r8 = v19074;

    // 0x1410ef016: mov rcx, r8
    rcx = v19083;

    // 0x1410ef01d: mov r9, r8
    r9 = v19083;

    // 0x1410ef027: or rdx, rsi
    rdx = v19000;

    // 0x1410ef044: or rax, rdx
    rax = v19112;

    // 0x1410ef06f: mov rax, qword ptr [rbp - 0x60]
    rax = v17310;

    // 0x1410ef075: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16980;

    // 0x1410ef0ae: mov rax, qword ptr [rbp - 0xa8]
    rax = v2796;

    // 0x1410ef0d3: mov edx, dword ptr [rbp - 0x210]
    rdx = t73;

    // 0x1410ef0d9: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14344;

    // 0x1410ef0e0: sub rcx, rsi
    rcx = t74;

    // 0x1410ef0e3: imul rcx, qword ptr [rbp - 0x98]
    rcx = v19347;

    // 0x1410ef0eb: sub rax, rsi
    rax = t75;

    // 0x1410ef0ee: sub rdx, rsi
    rdx = t76;

    // 0x1410ef0f1: add rsi, rcx
    rsi = t77;

    // 0x1410ef0f4: sub rax, rcx
    rax = t78;

    // 0x1410ef0f7: sub rdx, rcx
    rdx = t79;

    // 0x1410ef0fa: add rcx, qword ptr [rbp - 0x118]
    rcx = t80;

    // 0x1410ef101: mov rdi, qword ptr [rbp - 0x80]
    rdi = v14310;

    // 0x1410ef105: sub rdi, rcx
    rdi = t81;

    // 0x1410ef108: mov r9, qword ptr [rbp - 0x78]
    r9 = v10316;

    // 0x1410ef110: add rsi, rax
    rsi = v19375;

    // 0x1410ef113: sub rdx, rax
    rdx = v19391;

    // 0x1410ef116: sub rdi, rax
    rdi = v19409;

    // 0x1410ef119: mov rax, qword ptr [rbp - 0x28]
    rax = v10342;

    // 0x1410ef11d: or rax, qword ptr [rbp - 0x70]
    rax = v19447;

    // 0x1410ef121: imul rdx, rax
    rdx = v19431;

    // 0x1410ef125: mov r10, rax
    r10 = v19449;

    // 0x1410ef12c: add rsi, rdx
    rsi = t82;

    // 0x1410ef12f: sub rdi, rdx
    rdi = t83;

    // 0x1410ef132: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11593;

    // 0x1410ef13a: add rdi, rsi
    rdi = v19473;

    // 0x1410ef14f: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3626;

    // 0x1410ef156: imul rcx, rsi
    rcx = t84;

    // 0x1410ef15a: mov rdi, qword ptr [rbp - 0x110]
    rdi = v13320;

    // 0x1410ef161: or rdi, r9
    rdi = v19417;

    // 0x1410ef168: mov rdx, rdi
    rdx = v19533;

    // 0x1410ef179: add rdx, rcx
    rdx = v19520;

    // 0x1410ef180: mov rax, rsi
    rax = v19518;

    // 0x1410ef183: imul rax, r8
    rax = t85;

    // 0x1410ef187: mov rcx, qword ptr [rbp - 0x308]
    rcx = v4693;

    // 0x1410ef18e: add rcx, rdi
    rcx = v19563;

    // 0x1410ef191: add rax, rdi
    rax = v19559;

    // 0x1410ef194: imul rcx, r10
    rcx = v19565;

    // 0x1410ef198: add rdx, rcx
    rdx = t86;

    // 0x1410ef19b: sub rax, rcx
    rax = t87;

    // 0x1410ef1a2: add rax, rdx
    rax = v19585;

    // 0x1410ef1ac: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3639;

    // 0x1410ef1b3: mov rcx, qword ptr [rbp - 0x310]
    rcx = v4429;

    // 0x1410ef1ba: sub rax, rcx
    rax = v19624;

    // 0x1410ef1bd: mov r8, qword ptr [rbp - 0x128]
    r8 = v13589;

    // 0x1410ef1c8: add rax, rcx
    rax = v19626;

    // 0x1410ef1d2: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3665;

    // 0x1410ef1d9: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v5254;

    // 0x1410ef1e0: sub rcx, rsi
    rcx = v19661;

    // 0x1410ef1e3: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3652;

    // 0x1410ef1ea: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v5305;

    // 0x1410ef1f1: sbb rax, rdx
    rax = v19673;

    // 0x1410ef1f4: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13478;

    // 0x1410ef203: add rcx, rsi
    rcx = v19663;

    // 0x1410ef217: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3678;

    // 0x1410ef21e: mov rcx, qword ptr [rbp - 0x320]
    rcx = v4365;

    // 0x1410ef225: sub rax, rcx
    rax = v19733;

    // 0x1410ef22c: add rax, rcx
    rax = v19735;

    // 0x1410ef236: mov rax, qword ptr [rbp - 0xa0]
    rax = v3691;

    // 0x1410ef23d: mov rcx, qword ptr [rbp - 0x318]
    rcx = v4493;

    // 0x1410ef244: sub rax, rcx
    rax = v19768;

    // 0x1410ef24b: add rax, rcx
    rax = v19770;

    // 0x1410ef255: mov r8, qword ptr [rbp - 0x208]
    r8 = v5447;

    // 0x1410ef25c: mov rax, r8
    rax = v19803;

    // 0x1410ef269: xor rax, rdx
    rax = v19807;

    // 0x1410ef270: mov rcx, rax
    rcx = v19816;

    // 0x1410ef277: mov rsi, rax
    rsi = v19816;

    // 0x1410ef2a3: mov r9, r8
    r9 = v19803;

    // 0x1410ef2a6: xor r9, rdx
    r9 = v19865;

    // 0x1410ef2ad: mov rcx, r9
    rcx = v19876;

    // 0x1410ef2b4: mov rax, r9
    rax = v19876;

    // 0x1410ef2d2: mov r9, r8
    r9 = v19803;

    // 0x1410ef2d5: xor r9, rdx
    r9 = v19923;

    // 0x1410ef2dc: mov rcx, r9
    rcx = v19934;

    // 0x1410ef2e3: mov r10, r9
    r10 = v19934;

    // 0x1410ef30e: xor r8, rdx
    r8 = v19990;

    // 0x1410ef315: mov rcx, r8
    rcx = v19999;

    // 0x1410ef31c: mov rsi, r8
    rsi = v19999;

    // 0x1410ef333: or rcx, r14
    rcx = v19965;

    // 0x1410ef357: mov r8, rbx
    r8 = v19847;

    // 0x1410ef35d: or rax, rcx
    rax = v20037;

    // 0x1410ef36e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v14400;

    // 0x1410ef375: mov rdx, rdi
    rdx = v20093;

    // 0x1410ef378: xor rdx, rax
    rdx = v20091;

    // 0x1410ef37f: mov rcx, rdx
    rcx = v20104;

    // 0x1410ef386: mov r10, rdx
    r10 = v20104;

    // 0x1410ef38d: shr r10, cl
    r10 = v20119;

    // 0x1410ef3a1: mov r9, rdi
    r9 = v20093;

    // 0x1410ef3a4: xor r9, rax
    r9 = v20144;

    // 0x1410ef3ab: mov rcx, r9
    rcx = v20155;

    // 0x1410ef3b2: mov rdx, r9
    rdx = v20155;

    // 0x1410ef3d0: mov r14, rdi
    r14 = v20093;

    // 0x1410ef3d3: xor r14, r9
    r14 = v20202;

    // 0x1410ef3da: mov rcx, r14
    rcx = v20213;

    // 0x1410ef3e1: mov rax, r14
    rax = v20213;

    // 0x1410ef40c: xor rdi, r9
    rdi = v20269;

    // 0x1410ef413: mov rcx, rdi
    rcx = v20278;

    // 0x1410ef41a: mov r10, rdi
    r10 = v20278;

    // 0x1410ef431: or rcx, rsi
    rcx = v20244;

    // 0x1410ef451: or rax, rcx
    rax = v20316;

    // 0x1410ef458: mov rax, qword ptr [rbp - 0x200]
    rax = v9067;

    // 0x1410ef476: mov r9, rax
    r9 = v20398;

    // 0x1410ef479: xor r9, rsi
    r9 = v20400;

    // 0x1410ef480: mov rcx, r9
    rcx = v20411;

    // 0x1410ef487: mov rdx, r9
    rdx = v20411;

    // 0x1410ef4a9: mov r9, rax
    r9 = v20398;

    // 0x1410ef4ac: xor r9, rsi
    r9 = v20461;

    // 0x1410ef4b3: mov rcx, r9
    rcx = v20472;

    // 0x1410ef4ba: mov r10, r9
    r10 = v20472;

    // 0x1410ef4e5: mov rsi, rax
    rsi = v20398;

    // 0x1410ef4e8: xor rsi, rdx
    rsi = v20528;

    // 0x1410ef4ef: mov rcx, rsi
    rcx = v20539;

    // 0x1410ef4f6: mov r9, rsi
    r9 = v20539;

    // 0x1410ef521: xor rax, rsi
    rax = v20595;

    // 0x1410ef528: mov rcx, rax
    rcx = v20604;

    // 0x1410ef52f: mov r9, rax
    r9 = v20604;

    // 0x1410ef539: or rdx, r12
    rdx = v20521;

    // 0x1410ef555: or rax, rdx
    rax = v20633;

    // 0x1410ef573: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v15076;

    // 0x1410ef57a: mov r10, rdi
    r10 = v20709;

    // 0x1410ef57d: xor r10, rdx
    r10 = v20707;

    // 0x1410ef584: mov rcx, r10
    rcx = v20720;

    // 0x1410ef58b: mov rax, r10
    rax = v20720;

    // 0x1410ef59f: mov r9, rdi
    r9 = v20709;

    // 0x1410ef5a2: xor r9, rsi
    r9 = v20749;

    // 0x1410ef5a9: mov rcx, r9
    rcx = v20760;

    // 0x1410ef5b0: mov r12, r9
    r12 = v20760;

    // 0x1410ef5e2: mov r9, rdi
    r9 = v20709;

    // 0x1410ef5e5: xor r9, rdx
    r9 = v20827;

    // 0x1410ef5ec: mov rcx, r9
    rcx = v20838;

    // 0x1410ef5f3: mov r10, r9
    r10 = v20838;

    // 0x1410ef614: or rdx, rsi
    rdx = v20820;

    // 0x1410ef621: mov r10, rdi
    r10 = v20709;

    // 0x1410ef624: xor r10, rsi
    r10 = v20901;

    // 0x1410ef62b: mov rcx, r10
    rcx = v20912;

    // 0x1410ef632: mov r9, r10
    r9 = v20912;

    // 0x1410ef655: or rax, rdx
    rax = v20894;

    // 0x1410ef669: mov rax, qword ptr [rbp - 0xd8]
    rax = v15710;

    // 0x1410ef683: and r14, rax
    r14 = v21032;

    // 0x1410ef69b: mov rax, r10
    rax = v21067;

    // 0x1410ef6cb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16980;

    // 0x1410ef6d4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v17310;

    // 0x1410ef708: and r11, rdx
    r11 = v21230;

    // 0x1410ef732: and r10, rcx
    r10 = v21078;

    // 0x1410ef735: mov r8, rcx
    r8 = v21263;

    // 0x1410ef744: mov rcx, rbx
    rcx = v21323;

    // 0x1410ef74a: mov rax, rcx
    rax = v21327;

    // 0x1410ef74d: mov rsi, rcx
    rsi = v21327;

    // 0x1410ef799: mov rdi, r8
    rdi = v21304;

    // 0x1410ef79c: and rax, r8
    rax = v21304;

    // 0x1410ef7aa: and r8, rdi
    r8 = v21456;

    // 0x1410ef7c3: or rdi, r11
    rdi = v21521;

    // 0x1410ef7d6: mov r8, qword ptr [rbp - 0x328]
    r8 = v4826;

    // 0x1410ef7e8: mov r12, qword ptr [rbp - 0x300]
    r12 = v2792;

    // 0x1410ef7ef: mov rax, qword ptr [rbp - 0xb8]
    rax = v11574;

    // 0x1410ef7fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v11771;

    // 0x1410ef806: mov rax, qword ptr [rbp - 0x58]
    rax = v13269;

    // 0x1410ef80f: mov rax, qword ptr [rbp - 0xc0]
    rax = v13288;

    // 0x1410ef81b: mov rax, qword ptr [rbp - 0xe0]
    rax = v13384;

    // 0x1410ef827: mov rax, qword ptr [rbp - 0x88]
    rax = v13503;

    // 0x1410ef833: mov rax, qword ptr [rbp - 0x130]
    rax = v13522;

    // 0x1410ef83f: mov rax, qword ptr [rbp - 0x188]
    rax = v13600;

    // 0x1410ef84b: mov rax, qword ptr [rbp - 0x38]
    rax = v13648;

    // 0x1410ef854: mov rax, qword ptr [rbp - 0x148]
    rax = v13713;

    // 0x1410ef860: mov rax, qword ptr [rbp - 0x140]
    rax = v13732;

    // 0x1410ef86c: mov rax, qword ptr [rbp - 0x190]
    rax = v13767;

    // 0x1410ef87b: mov rax, qword ptr [rbp - 0x160]
    rax = v13843;

    // 0x1410ef88a: mov rax, qword ptr [rbp - 0x158]
    rax = v13862;

    // 0x1410ef899: mov rax, qword ptr [rbp - 0x170]
    rax = v13927;

    // 0x1410ef8a8: mov rax, qword ptr [rbp - 0x168]
    rax = v13946;

    // 0x1410ef8b7: mov rax, qword ptr [rbp - 0x178]
    rax = v14074;

    // 0x1410ef8c6: mov rax, qword ptr [rbp - 0x80]
    rax = v19495;

    // 0x1410ef8d2: mov rax, qword ptr [rbp - 0xe8]
    rax = v19605;

    // 0x1410ef8e1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v19642;

    // 0x1410ef920: mov rax, rcx
    rax = v21346;

    // 0x1410ef926: mov rdi, rax
    rdi = v21880;

    // 0x1410ef933: mov r13, qword ptr [rbp - 0x330]
    r13 = v3717;

    // 0x1410ef93a: sub rdi, r13
    rdi = v21885;

    // 0x1410ef93d: mov r15, qword ptr [rbp - 0x338]
    r15 = v3704;

    // 0x1410ef944: sbb r11, r15
    r11 = v21899;

    // 0x1410ef947: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v19695;

    // 0x1410ef956: mov r9, qword ptr [rbp - 0x30]
    r9 = v11810;

    // 0x1410ef95a: imul r11, r9
    r11 = v21919;

    // 0x1410ef95e: imul rdi, r9
    rdi = v21909;

    // 0x1410ef962: mov r8, rdi
    r8 = v21946;

    // 0x1410ef965: add r8, r13
    r8 = v21950;

    // 0x1410ef968: mov r10, r11
    r10 = v21942;

    // 0x1410ef96b: adc r10, r15
    r10 = v21960;

    // 0x1410ef96e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v19714;

    // 0x1410ef995: mov rax, rcx
    rax = v21346;

    // 0x1410ef9a5: sub rax, r13
    rax = v21993;

    // 0x1410ef9a8: sbb rsi, r15
    rsi = v22010;

    // 0x1410ef9ab: mov rcx, rdi
    rcx = v21946;

    // 0x1410ef9bf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13118;

    // 0x1410ef9cb: add r8, rax
    r8 = v21952;

    // 0x1410ef9ce: adc r10, rsi
    r10 = v21962;

    // 0x1410ef9d1: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v19749;

    // 0x1410ef9e0: sub rcx, rax
    rcx = v22036;

    // 0x1410ef9e3: sbb rbx, rsi
    rbx = v22046;

    // 0x1410ef9e6: mov rax, qword ptr [rbp - 0xa0]
    rax = v19784;

    // 0x1410ef9f5: mov rax, rcx
    rax = v22109;

    // 0x1410ef9f8: mov r13, qword ptr [rbp - 0xc8]
    r13 = v13216;

    // 0x1410ef9ff: mul r13
    rax = v22138;

    // 0x1410efa02: mov rcx, rdx
    rcx = v22143;

    // 0x1410efa05: imul rbx, r13
    rbx = v22117;

    // 0x1410efa09: add rcx, rbx
    rcx = v22149;

    // 0x1410efa24: mov r15, qword ptr [rbp - 0x198]
    r15 = v4137;

    // 0x1410efa39: mov rax, r15
    rax = v22190;

    // 0x1410efa3f: mov r8, rax
    r8 = v22200;

    // 0x1410efa42: mov rdi, rdx
    rdi = v22201;

    // 0x1410efa45: add rdi, rsi
    rdi = v22192;

    // 0x1410efa48: mov r14, qword ptr [rbp - 0x340]
    r14 = v3743;

    // 0x1410efa4f: sub r8, r14
    r8 = v22205;

    // 0x1410efa52: mov rbx, qword ptr [rbp - 0x348]
    rbx = v3730;

    // 0x1410efa59: sbb rdi, rbx
    rdi = v22209;

    // 0x1410efa64: mov r10, r8
    r10 = v22241;

    // 0x1410efa67: add r10, r14
    r10 = v22217;

    // 0x1410efa6a: mov r11, rdi
    r11 = v22237;

    // 0x1410efa7a: mov rax, r15
    rax = v22190;

    // 0x1410efa8e: add rdx, rsi
    rdx = v22276;

    // 0x1410efa91: sub rax, r14
    rax = v22269;

    // 0x1410efa94: sbb rdx, rbx
    rdx = v22280;

    // 0x1410efa97: mov rsi, r8
    rsi = v22241;

    // 0x1410efaa3: sbb r9, rdi
    r9 = v22314;

    // 0x1410efaa6: sub rax, r8
    rax = v22288;

    // 0x1410efaa9: sbb rdx, rdi
    rdx = v22296;

    // 0x1410efaac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13118;

    // 0x1410efab8: add r10, rax
    r10 = v22346;

    // 0x1410efabe: sub rsi, rax
    rsi = v22306;

    // 0x1410efac1: mov rax, r9
    rax = v22316;

    // 0x1410efac4: sbb rax, rdx
    rax = v22374;

    // 0x1410efacb: mov rdi, rax
    rdi = v22384;

    // 0x1410eface: mov rax, rsi
    rax = v22366;

    // 0x1410efad4: add rdx, rdi
    rdx = v22388;

    // 0x1410efad7: add rax, r10
    rax = v22350;

    // 0x1410efaff: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v9215;

    // 0x1410efb09: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10316;

    // 0x1410efb11: mov r8, qword ptr [rbp - 0x90]
    r8 = v21555;

    // 0x1410efb1b: mov rdx, qword ptr [rbp - 0x218]
    rdx = v3405;

    // 0x1410efb22: sub r8, rax
    r8 = v22474;

    // 0x1410efb38: add rsi, rax
    rsi = v22510;

    // 0x1410efb48: mov r8, qword ptr [rbp - 0x28]
    r8 = v19449;

    // 0x1410efb4c: imul rcx, r8
    rcx = v22502;

    // 0x1410efb97: mov r9, qword ptr [rbp - 0x350]
    r9 = v3336;

    // 0x1410efbae: add rcx, rax
    rcx = v22617;

    // 0x1410efbc3: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5193;

    // 0x1410efbca: imul rax, rcx
    rax = t88;

    // 0x1410efbd8: imul rdx, rcx
    rdx = t89;

    // 0x1410efbe6: add rcx, rdx
    rcx = t90;

    // 0x1410efbe9: imul rcx, qword ptr [rbp - 0x98]
    rcx = v22660;

    // 0x1410efbf1: sub rdx, rcx
    rdx = t91;

    // 0x1410efbfe: add rsi, rdx
    rsi = t92;

    // 0x1410efc05: sub rdx, rsi
    rdx = v22672;

    // 0x1410efc12: add rdi, rdx
    rdi = t93;

    // 0x1410efc15: imul rdi, r8
    rdi = v22704;

    // 0x1410efc19: sub rdx, rdi
    rdx = t94;

    // 0x1410efc26: add r8, rdx
    r8 = t95;

    // 0x1410efc2e: add rax, r9
    rax = t96;

    // 0x1410efc31: add rax, rcx
    rax = t97;

    // 0x1410efc34: add rax, qword ptr [r12]
    rax = t98;

    // 0x1410efc38: add rax, rsi
    rax = v22754;

    // 0x1410efc3b: add rax, rdi
    rax = t99;

    // 0x1410efc48: add rcx, rax
    rcx = t100;

    // 0x1410efc4b: add rcx, r8
    rcx = v22780;

    // 0x1410efc55: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v22572;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v22625;

    // 0x14038d65a: mov rsp, r12
    rsp = v21568;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t101;
    zmm0 = t102;
    zmm0 = t103;
    zmm0 = t104;
    zmm0 = t105;
    zmm0 = t106;

    // 0x14038d691: mov r12, rsp
    r12 = v23612;

    // 0x1401d45f8: mov rax, qword ptr [r12]
    rax = v21570;

    // 0x1401d4606: add rcx, rax
    rcx = t107;

    // 0x1401d4617: add rdx, rax
    rdx = t108;

    // 0x1401d4622: add rcx, qword ptr [r12 + 0xc0]
    rcx = t109;

    // 0x1401d4634: add rax, rcx
    rax = t110;

    // 0x1413749e7: mov rbp, rsp
    rbp = v23704;

    // 0x1413749f1: mov rax, qword ptr [r12]
    rax = v23644;

    // 0x1413749f9: mov rax, qword ptr [r12 + 8]
    rax = v21583;

    // 0x141374a02: mov rax, qword ptr [r12 + 0x30]
    rax = v21622;

    // 0x141374a16: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v23665;

    // 0x141374a28: xor rcx, r14
    rcx = t111;

    // 0x141374a4b: seta dil
    rdi = t112;

    // 0x141374a56: mov rdx, r9
    rdx = v23811;

    // 0x141374a5c: mov rax, rdx
    rax = v23815;

    // 0x141374a5f: sub rax, rcx
    rax = t113;

    // 0x141374a6c: add rsi, rax
    rsi = t114;

    // 0x141374a74: imul rsi, rdi
    rsi = t115;

    // 0x141374a78: add rcx, rbx
    rcx = t116;

    // 0x141374a7f: add rcx, rsi
    rcx = t117;

    // 0x141374aa2: mov r15, qword ptr [r12 + 0xf0]
    r15 = v21791;

    // 0x141374aae: mov r11, qword ptr [r12 + 0xf8]
    r11 = v21804;

    // 0x141374ab6: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141374ae0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141374b1d: xor rcx, r14
    rcx = t118;

    // 0x141374b20: sub rdx, rcx
    rdx = t119;

    // 0x141374b2d: add r8, rdx
    r8 = t120;

    // 0x141374b30: imul r8, rdi
    r8 = t121;

    // 0x141374b34: add rcx, rbx
    rcx = t122;

    // 0x141374b37: add rcx, r8
    rcx = t123;

    // 0x141374b44: xor rdx, r14
    rdx = t124;

    // 0x141374b54: add r8, rdx
    r8 = t125;

    // 0x141374b6a: lea ecx, [r11 + rdx]
    rcx = t126;

    // 0x141374b6e: and ecx, 0x3ffffff
    rcx = t127;

    // 0x141374b74: mov r8, r11
    r8 = v23917;

    // 0x141374b7b: shr r8, 0x1a
    r8 = t128;

    // 0x141374b83: setb bl
    rbx = t129;

    // 0x141374b86: add r8d, ebx
    r8 = t130;

    // 0x141374b89: mov rdx, r8
    rdx = v24137;

    // 0x141374b8c: shl rdx, 0x1a
    rdx = t131;

    // 0x141374b90: or rcx, rdx
    rcx = t132;

    // 0x141374b93: mov rdx, r11
    rdx = v23917;

    // 0x141374b96: shr rdx, 0x34
    rdx = t133;

    // 0x141374ba4: sete r10b
    r10 = t134;

    // 0x141374ba8: and r10d, ebx
    r10 = t135;

    // 0x141374bab: add r10d, edx
    r10 = t136;

    // 0x141374bb8: and r8, rcx
    r8 = t137;

    // 0x141374bbb: shl r10, 0x34
    r10 = t138;

    // 0x141374bbf: or r8, r10
    r8 = t139;

    // 0x141374be6: seta dl
    rdx = t140;

    // 0x141374bfd: seta r10b
    r10 = t141;

    // 0x141374c12: setb cl
    rcx = t142;

    // 0x141374c15: or cl, dl
    rcx = t143;

    // 0x141374c17: sub r9, r8
    r9 = t144;

    // 0x141374c1a: movzx ecx, cl
    rcx = t145;

    // 0x141374c1d: imul r9, rcx
    r9 = t146;

    // 0x141374c2b: mov r11, rsi
    r11 = v23889;

    // 0x141374c2e: xor r11, rdx
    r11 = v24346;

    // 0x141374c35: mov rcx, r11
    rcx = v24357;

    // 0x141374c3c: mov r10, r11
    r10 = v24357;

    // 0x141374c53: mov r14, rsi
    r14 = v23889;

    // 0x141374c56: xor r14, rbx
    r14 = v24393;

    // 0x141374c5d: mov rcx, r14
    rcx = v24404;

    // 0x141374c64: mov r11, r14
    r11 = v24404;

    // 0x141374c86: mov r14, rsi
    r14 = v23889;

    // 0x141374c89: xor r14, rbx
    r14 = v24455;

    // 0x141374c90: mov rcx, r14
    rcx = v24466;

    // 0x141374c97: mov r13, r14
    r13 = v24466;

    // 0x141374ccf: mov r14, rsi
    r14 = v23889;

    // 0x141374cd2: xor r14, rbx
    r14 = v24532;

    // 0x141374cd9: mov rcx, r14
    rcx = v24543;

    // 0x141374ce0: mov r13, r14
    r13 = v24543;

    // 0x141374d01: imul ebx, r15d, -0x7d
    rbx = t147;

    // 0x141374d1a: xor rsi, r11
    rsi = v24627;

    // 0x141374d21: mov rcx, rsi
    rcx = v24636;

    // 0x141374d28: mov r14, rsi
    r14 = v24636;

    // 0x141374d53: mov r15, rcx
    r15 = v24697;

    // 0x141374d64: mov r11, rax
    r11 = v23843;

    // 0x141374d67: xor r11, r10
    r11 = v24717;

    // 0x141374d6e: mov rcx, r11
    rcx = v24728;

    // 0x141374d75: mov rsi, r11
    rsi = v24728;

    // 0x141374d8c: mov r14, rax
    r14 = v23843;

    // 0x141374d8f: xor r14, rbx
    r14 = v24764;

    // 0x141374d96: mov rcx, r14
    rcx = v24775;

    // 0x141374d9d: mov r11, r14
    r11 = v24775;

    // 0x141374dbf: mov rbx, rax
    rbx = v23843;

    // 0x141374dc2: xor rbx, r10
    rbx = v24826;

    // 0x141374dc9: mov rcx, rbx
    rcx = v24837;

    // 0x141374dd0: mov r14, rbx
    r14 = v24837;

    // 0x141374e0b: mov rbx, rax
    rbx = v23843;

    // 0x141374e0e: xor rbx, r10
    rbx = v24909;

    // 0x141374e15: mov rcx, rbx
    rcx = v24920;

    // 0x141374e1c: mov r14, rbx
    r14 = v24920;

    // 0x141374e41: mov r10, qword ptr [rbp - 0x28]
    r10 = v23767;

    // 0x141374e45: mov ebx, r10d
    rbx = t148;

    // 0x141374e48: xor bl, 1
    rbx = t149;

    // 0x141374e4e: mov ebx, r10d
    rbx = t150;

    // 0x141374e51: mov r13, r10
    r13 = v24980;

    // 0x141374e54: and ebx, edi
    rbx = t151;

    // 0x141374e64: sub r10, rdx
    r10 = v25020;

    // 0x141374e67: imul r10, rbx
    r10 = t152;

    // 0x141374e73: mov r14, rbx
    r14 = v25048;

    // 0x141374e84: xor rax, r11
    rax = v25056;

    // 0x141374e8b: mov rcx, rax
    rcx = v25065;

    // 0x141374e92: mov rbx, rax
    rbx = v25065;

    // 0x141374e9c: mov ecx, dword ptr [rbp - 0x10]
    rcx = t147;

    // 0x141374eb4: add r10, rdx
    r10 = v25030;

    // 0x141374eb7: sub rbx, r10
    rbx = t153;

    // 0x141374ec4: add r15, rbx
    r15 = t154;

    // 0x141374ecb: add r15, r10
    r15 = v25136;

    // 0x141374ed8: mov r9, qword ptr [rbp - 0x30]
    r9 = v23739;

    // 0x141374edc: mov rax, r9
    rax = v25176;

    // 0x141374edf: xor rax, rsi
    rax = t155;

    // 0x141374ee2: imul rax, rsi
    rax = t156;

    // 0x141374ee6: mov rcx, rax
    rcx = v25187;

    // 0x141374ee9: shr rcx, 0x3c
    rcx = t157;

    // 0x141374eed: mov rdx, rax
    rdx = v25187;

    // 0x141374ef0: shr rdx, 0x20
    rdx = t158;

    // 0x141374ef4: shr rdx, cl
    rdx = t159;

    // 0x141374ef7: xor rdx, rax
    rdx = t160;

    // 0x141374f04: mov r8, r9
    r8 = v25176;

    // 0x141374f07: xor r8, rdi
    r8 = t161;

    // 0x141374f0a: imul r8, rdi
    r8 = t162;

    // 0x141374f0e: mov rcx, r8
    rcx = v25234;

    // 0x141374f11: shr rcx, 0x3c
    rcx = t163;

    // 0x141374f15: mov rax, r8
    rax = v25234;

    // 0x141374f18: shr rax, 0x20
    rax = t164;

    // 0x141374f1c: shr rax, cl
    rax = t165;

    // 0x141374f1f: imul rdx, rsi
    rdx = t166;

    // 0x141374f23: xor rax, r8
    rax = t167;

    // 0x141374f26: imul rax, rdi
    rax = t168;

    // 0x141374f2a: xor rdx, rax
    rdx = t169;

    // 0x141374f37: mov rdi, r9
    rdi = v25176;

    // 0x141374f3a: xor rdi, rsi
    rdi = t170;

    // 0x141374f3d: imul rdi, rsi
    rdi = t171;

    // 0x141374f41: mov rcx, rdi
    rcx = v25296;

    // 0x141374f44: shr rcx, 0x3c
    rcx = t172;

    // 0x141374f48: mov r8, rdi
    r8 = v25296;

    // 0x141374f4b: shr r8, 0x20
    r8 = t173;

    // 0x141374f4f: shr r8, cl
    r8 = t174;

    // 0x141374f5c: xor rcx, rdx
    rcx = t175;

    // 0x141374f5f: xor r8, rdi
    r8 = t176;

    // 0x141374f62: imul r8, rsi
    r8 = t177;

    // 0x141374f66: xor r8, rax
    r8 = t178;

    // 0x141374f73: xor rdx, r8
    rdx = t179;

    // 0x141374f76: or rdx, rcx
    rdx = t180;

    // 0x141374f83: mov rdi, r9
    rdi = v25176;

    // 0x141374f86: xor rdi, rsi
    rdi = t181;

    // 0x141374f89: imul rdi, rsi
    rdi = t182;

    // 0x141374f8d: mov rcx, rdi
    rcx = v25379;

    // 0x141374f90: shr rcx, 0x3c
    rcx = t183;

    // 0x141374f94: mov r8, rdi
    r8 = v25379;

    // 0x141374f97: shr r8, 0x20
    r8 = t184;

    // 0x141374f9b: shr r8, cl
    r8 = t185;

    // 0x141374f9e: xor r8, rdi
    r8 = t186;

    // 0x141374fa1: imul r8, rsi
    r8 = t187;

    // 0x141374fa5: xor r8, rax
    r8 = t188;

    // 0x141374fb2: xor rcx, r8
    rcx = t189;

    // 0x141374fb5: mov ebx, r13d
    rbx = t190;

    // 0x141374fb8: mov r13, qword ptr [rbp - 0x18]
    r13 = v24298;

    // 0x141374fbc: and bl, r13b
    rbx = t191;

    // 0x141374fc9: sub r11, r15
    r11 = t192;

    // 0x141374fcc: movzx esi, bl
    rsi = t193;

    // 0x141374fd3: imul r11, rsi
    r11 = t194;

    // 0x141374fd9: or rcx, rdx
    rcx = t195;

    // 0x141374fdc: sete sil
    rsi = t196;

    // 0x141374fe0: and r13d, esi
    r13 = t197;

    // 0x141374fed: mov rsi, r9
    rsi = v25176;

    // 0x141374ff0: xor rsi, rdx
    rsi = t198;

    // 0x141374ff3: imul rsi, rdx
    rsi = t199;

    // 0x141374ff7: mov rcx, rsi
    rcx = v25511;

    // 0x141374ffa: shr rcx, 0x3c
    rcx = t200;

    // 0x141375002: mov rdi, rsi
    rdi = v25511;

    // 0x141375005: shr rdi, 0x20
    rdi = t201;

    // 0x141375009: shr rdi, cl
    rdi = t202;

    // 0x14137500c: xor rdi, rsi
    rdi = t203;

    // 0x14137500f: imul rdi, rdx
    rdi = t204;

    // 0x141375013: xor rdi, rax
    rdi = t205;

    // 0x14137501a: mov rdx, rdi
    rdx = v25562;

    // 0x14137501d: sub rdx, r15
    rdx = t206;

    // 0x141375020: sub rdx, r11
    rdx = t207;

    // 0x141375040: mov r8, r9
    r8 = v25602;

    // 0x141375043: xor r8, rdi
    r8 = v25606;

    // 0x14137504a: mov rcx, r8
    rcx = v25617;

    // 0x141375051: mov rax, r8
    rax = v25617;

    // 0x141375065: add r10, rdx
    r10 = t208;

    // 0x141375079: mov r8, r9
    r8 = v25602;

    // 0x14137507c: xor r8, rdi
    r8 = v25667;

    // 0x141375083: mov rcx, r8
    rcx = v25678;

    // 0x14137508a: mov rsi, r8
    rsi = v25678;

    // 0x1413750a8: mov r8, r9
    r8 = v25602;

    // 0x1413750ab: xor r8, rdi
    r8 = v25725;

    // 0x1413750b2: mov rcx, r8
    rcx = v25736;

    // 0x1413750b9: mov r14, r8
    r14 = v25736;

    // 0x1413750f4: mov rdi, r9
    rdi = v25602;

    // 0x1413750f7: xor rdi, rax
    rdi = v25808;

    // 0x1413750fe: mov rcx, rdi
    rcx = v25819;

    // 0x141375105: mov r14, rdi
    r14 = v25819;

    // 0x141375126: imul r10, r13
    r10 = t209;

    // 0x14137512a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v24268;

    // 0x14137512e: mov r14d, ebx
    r14 = t210;

    // 0x141375131: mov r12, qword ptr [rbp - 0x28]
    r12 = v23767;

    // 0x141375135: and r14b, r12b
    r14 = t211;

    // 0x141375138: lea rdx, [r11 + r10]
    rdx = t212;

    // 0x14137513c: add rdx, r15
    rdx = t213;

    // 0x141375149: sub rdi, rdx
    rdi = t214;

    // 0x14137514c: movzx r14d, r14b
    r14 = t215;

    // 0x141375150: imul rdi, r14
    rdi = t216;

    // 0x141375168: xor r9, rax
    r9 = v25944;

    // 0x14137516f: mov rcx, r9
    rcx = v25953;

    // 0x141375176: mov r8, r9
    r8 = v25953;

    // 0x14137518a: mov rax, r8
    rax = v25993;

    // 0x14137518d: sub rax, r15
    rax = t217;

    // 0x141375190: sub rax, r11
    rax = t218;

    // 0x141375193: sub rax, r10
    rax = t219;

    // 0x141375196: sub rax, rdi
    rax = t220;

    // 0x1413751a3: add rsi, rax
    rsi = t221;

    // 0x1413751a6: add rdx, qword ptr [rbp - 0x48]
    rdx = t222;

    // 0x1413751aa: add rdx, rdi
    rdx = t223;

    // 0x1413751b7: add rax, rdx
    rax = t224;

    // 0x1413751be: add rax, rsi
    rax = v26062;

    // 0x1413751c1: mov r9, rax
    r9 = v26074;

    // 0x1413751d2: xor rax, r12
    rax = t225;

    // 0x1413751d5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v23739;

    // 0x1413751d9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v23765;

    // 0x1413751dd: sub rcx, rdx
    rcx = t226;

    // 0x1413751e0: sub rcx, rax
    rcx = t227;

    // 0x1413751ed: add rsi, rcx
    rsi = t228;

    // 0x1413751f0: add rax, rdx
    rax = t229;

    // 0x1413751fd: add rdi, rax
    rdi = t230;

    // 0x141375200: mov rcx, r13
    rcx = v25493;

    // 0x141375203: mov r12, r13
    r12 = v25493;

    // 0x141375206: mov r11, qword ptr [rbp - 0x58]
    r11 = v25459;

    // 0x14137520a: or rcx, r11
    rcx = t231;

    // 0x14137520d: mov rdx, r14
    rdx = v25915;

    // 0x141375210: or rdx, qword ptr [rbp - 0x38]
    rdx = t232;

    // 0x141375214: or rdx, qword ptr [rbp - 0x10]
    rdx = v26167;

    // 0x141375218: or rdx, rcx
    rdx = t233;

    // 0x14137521b: or rdx, rbx
    rdx = v26181;

    // 0x14137521e: imul rsi, rdx
    rsi = t234;

    // 0x141375222: add rdi, rsi
    rdi = t235;

    // 0x141375225: mov r13, qword ptr [rbp - 0x18]
    r13 = v23621;

    // 0x141375231: mov rax, qword ptr [rbp - 0x88]
    rax = v23752;

    // 0x141375238: mov rsi, qword ptr [rbp - 0x78]
    rsi = v23945;

    // 0x14137523c: sub rax, rsi
    rax = v26231;

    // 0x14137523f: imul rax, rdx
    rax = t236;

    // 0x141375243: add rax, rsi
    rax = v26243;

    // 0x14137524a: mov rsi, r14
    rsi = v25915;

    // 0x14137524d: mov rax, qword ptr [rbp - 0x40]
    rax = v23876;

    // 0x141375263: add rdi, rax
    rdi = v26268;

    // 0x141375282: add r9, rax
    r9 = v26290;

    // 0x141375289: add r9, rdi
    r9 = v26280;

    // 0x141375290: mov rsi, rcx
    rsi = v26158;

    // 0x141375293: mov rax, qword ptr [rbp - 0x60]
    rax = v23904;

    // 0x141375297: imul rsi, rax
    rsi = t237;

    // 0x1413752a5: imul rdi, rsi
    rdi = t238;

    // 0x1413752a9: add rdi, rax
    rdi = t239;

    // 0x1413752b6: imul r9, rax
    r9 = t240;

    // 0x1413752c4: imul r10, rsi
    r10 = t241;

    // 0x1413752c8: add r9, r10
    r9 = t242;

    // 0x1413752cb: imul r9, r14
    r9 = t243;

    // 0x1413752cf: add rdi, r9
    rdi = t244;

    // 0x1413752d2: sub r10, r9
    r10 = t245;

    // 0x1413752d5: mov r15, rbx
    r15 = v25937;

    // 0x1413752dc: add r10, rdi
    r10 = v26377;

    // 0x1413752f0: add rsi, qword ptr [rbp - 0x80]
    rsi = t246;

    // 0x1413752f4: mov al, byte ptr [rbp - 3]
    rax = t247;

    // 0x1413752f7: mov bl, byte ptr [rbp - 1]
    rbx = t248;

    // 0x1413752fa: or al, bl
    rax = t249;

    // 0x1413752fc: movzx edi, al
    rdi = t250;

    // 0x1413752ff: and edi, 1
    rdi = t251;

    // 0x141375302: or rdi, r15
    rdi = v26444;

    // 0x141375305: imul rdi, rsi
    rdi = t252;

    // 0x141375313: add rsi, rdi
    rsi = t253;

    // 0x14137531d: mov al, byte ptr [rbp - 4]
    rax = t254;

    // 0x141375320: or bl, al
    rbx = t255;

    // 0x141375322: mov sil, byte ptr [rbp - 2]
    rsi = t256;

    // 0x141375326: or sil, al
    rsi = t257;

    // 0x141375329: and sil, bl
    rsi = t258;

    // 0x14137532c: mov rax, qword ptr [rbp - 0x98]
    rax = v23919;

    // 0x141375333: mov rdi, qword ptr [rbp - 0x90]
    rdi = v23971;

    // 0x14137533a: sub rax, rdi
    rax = v26508;

    // 0x14137533d: movzx esi, sil
    rsi = t259;

    // 0x141375341: or rsi, rcx
    rsi = t260;

    // 0x141375344: imul rsi, rax
    rsi = t261;

    // 0x141375348: add rdi, rsi
    rdi = v26531;

    // 0x14137534b: sub rax, rsi
    rax = t262;

    // 0x141375358: sub rsi, rdi
    rsi = t263;

    // 0x14137535b: imul rsi, r14
    rsi = t264;

    // 0x14137535f: add rdi, rsi
    rdi = t265;

    // 0x141375362: sub rax, rsi
    rax = t266;

    // 0x141375369: add rax, rdi
    rax = v26565;

    // 0x141375373: mov rax, qword ptr [rbp - 0xa0]
    rax = v23932;

    // 0x14137537a: mov rdi, r11
    rdi = v26156;

    // 0x14137538f: mov r9, rdi
    r9 = v26608;

    // 0x1413753a0: add rsi, rax
    rsi = v26604;

    // 0x1413753b1: add r9, rdi
    r9 = v26622;

    // 0x1413753b8: add rsi, r9
    rsi = v26648;

    // 0x1413753bb: sub rdi, r9
    rdi = v26622;

    // 0x1413753be: mov r9, rdi
    r9 = v26660;

    // 0x1413753c1: sub r9, rax
    r9 = v26668;

    // 0x1413753ce: add r10, r9
    r10 = v26678;

    // 0x1413753d1: imul r10, r14
    r10 = t267;

    // 0x1413753d5: add rsi, r10
    rsi = v26688;

    // 0x1413753d8: sub rdi, r10
    rdi = t268;

    // 0x1413753df: add rdi, rsi
    rdi = v26692;

    // 0x1413753f3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v23986;

    // 0x1413753fd: add rdi, rdi
    rdi = v26735;

    // 0x14137540a: add rsi, r10
    rsi = v26750;

    // 0x14137540d: mov r9, rsi
    r9 = v26752;

    // 0x141375410: sub rsi, rdi
    rsi = v26752;

    // 0x14137541d: mov rax, r10
    rax = v26733;

    // 0x141375426: mov r11, r10
    r11 = v26733;

    // 0x141375456: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v23958;

    // 0x14137545d: sub rsi, r11
    rsi = t269;

    // 0x141375460: imul rsi, rdx
    rsi = t270;

    // 0x141375464: add rsi, r11
    rsi = t271;

    // 0x141375478: add rdx, qword ptr [rbp - 0x50]
    rdx = t272;

    // 0x14137547c: imul rdx, r12
    rdx = t273;

    // 0x14137548a: sub rsi, rdx
    rsi = t274;

    // 0x14137548d: imul rsi, r14
    rsi = t275;

    // 0x141375491: sub r8, rdx
    r8 = t276;

    // 0x141375494: sub r8, rsi
    r8 = t277;

    // 0x1413754a1: add rdi, r8
    rdi = t278;

    // 0x1413754a4: add rdx, qword ptr [rbp - 0x48]
    rdx = t279;

    // 0x1413754a8: add rdx, rsi
    rdx = t280;

    // 0x1413754b5: add rsi, rdx
    rsi = t281;

    // 0x1413754bc: add rsi, rdi
    rsi = v26977;

    // 0x1413754d0: mov rax, qword ptr [rbp - 0x68]
    rax = v24697;

    // 0x1413754e6: mov rax, qword ptr [rbp - 0x10]
    rax = v25100;

    // 0x1413754ea: or rax, qword ptr [rbp - 0x38]
    rax = v25002;

    // 0x1413754f8: add rdi, rsi
    rdi = v27031;

    // 0x1413754fb: imul rax, rdi
    rax = t282;

    // 0x1413754ff: sub rsi, rax
    rsi = t283;

    // 0x141375502: mov r9, rax
    r9 = v27041;

    // 0x14137550f: add rdi, rsi
    rdi = t284;

    // 0x141375512: imul rdi, rcx
    rdi = t285;

    // 0x141375516: sub rsi, rdi
    rsi = t286;

    // 0x141375523: add rax, rsi
    rax = t287;

    // 0x141375526: imul rax, r14
    rax = t288;

    // 0x14137552a: sub rsi, rax
    rsi = t289;

    // 0x141375537: add r8, rsi
    r8 = t290;

    // 0x14137553e: add rdx, qword ptr [rbp - 0xb8]
    rdx = v23891;

    // 0x141375545: add rdx, r9
    rdx = t291;

    // 0x141375548: add rdx, rdi
    rdx = t292;

    // 0x14137554b: add rdx, rax
    rdx = t293;

    // 0x14137554e: add rdx, r8
    rdx = v27137;

    // 0x14137555b: add rax, rdx
    rax = t294;

    // 0x14137555e: add rax, qword ptr [rbp - 0x20]
    rax = t295;

    // 0x141375562: mov r12, r13
    r12 = v26207;

    // 0x14137556c: pop rbp
    rbp = v22804;

    // 0x14038d8f3: mov rsp, r12
    rsp = v27171;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v26199;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v26247;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v26312;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v21778;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v26399;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v26464;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v26585;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v26712;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v26886;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d903: ret
    rsp = 0x7fff001ff1f0;

    // 0x14039f8ff: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14039f904;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14039f90e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ed4ead: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ed4ebe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410ebcaf: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410ebcd6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x560d61aa6ed3c68f;

    // 0x1410ebcea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x319c85a90d50e943;

    // 0x1410ebd04: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xecc2276f91e24c5a;

    // 0x1410ebd1a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x319c85a90d50e944;

    // 0x1410ebd2d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x560d61aa6ed3c690;

    // 0x1410ebd33: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2885;

    // 0x1410ebde9: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x1410ebe56: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ebe5f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ebe81: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3278;

    // 0x1410ebead: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x1;
    *(uint8_t*)0x7fff001feae3 = 0x40;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x3d;
    *(uint64_t*)0x7fff001feae0 = v3336;

    // 0x1410ebedb: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x40;
    *(uint8_t*)0x7fff001fec1e = 0x5;
    *(uint8_t*)0x7fff001fec1d = 0x2a;
    *(uint8_t*)0x7fff001fec1c = 0x69;
    *(uint8_t*)0x7fff001fec1b = 0xb9;
    *(uint8_t*)0x7fff001fec1a = 0x69;
    *(uint8_t*)0x7fff001fec19 = 0x75;
    *(uint64_t*)0x7fff001fec18 = v3405;

    // 0x1410ebee6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t380;
    *(uint8_t*)0x7fff001fed36 = t381;
    *(uint8_t*)0x7fff001fed35 = t382;
    *(uint8_t*)0x7fff001fed34 = t383;
    *(uint8_t*)0x7fff001fed33 = t384;
    *(uint8_t*)0x7fff001fed32 = t385;
    *(uint8_t*)0x7fff001fed31 = t386;
    *(uint64_t*)0x7fff001fed30 = v3418;

    // 0x1410ebef1: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x1410ebefc: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3444;

    // 0x1410ebf07: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t387;
    *(uint8_t*)0x7fff001fed16 = t388;
    *(uint8_t*)0x7fff001fed15 = t389;
    *(uint8_t*)0x7fff001fed14 = t390;
    *(uint8_t*)0x7fff001fed13 = t391;
    *(uint8_t*)0x7fff001fed12 = t392;
    *(uint8_t*)0x7fff001fed11 = t393;
    *(uint64_t*)0x7fff001fed10 = v3457;

    // 0x1410ebf12: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v3470;

    // 0x1410ebf1d: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3483;

    // 0x1410ebf28: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3496;

    // 0x1410ebf33: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t394;
    *(uint8_t*)0x7fff001fec26 = t395;
    *(uint8_t*)0x7fff001fec25 = t396;
    *(uint8_t*)0x7fff001fec24 = t397;
    *(uint8_t*)0x7fff001fec23 = t398;
    *(uint8_t*)0x7fff001fec22 = t399;
    *(uint8_t*)0x7fff001fec21 = t400;
    *(uint64_t*)0x7fff001fec20 = v3509;

    // 0x1410ebf3e: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3522;

    // 0x1410ebf49: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3535;

    // 0x1410ebf57: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t401;
    *(uint8_t*)0x7fff001feca6 = t402;
    *(uint8_t*)0x7fff001feca5 = t403;
    *(uint8_t*)0x7fff001feca4 = t404;
    *(uint8_t*)0x7fff001feca3 = t405;
    *(uint8_t*)0x7fff001feca2 = t406;
    *(uint8_t*)0x7fff001feca1 = t407;
    *(uint64_t*)0x7fff001feca0 = v3548;

    // 0x1410ebf65: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3561;

    // 0x1410ebf73: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3574;

    // 0x1410ebf81: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3587;

    // 0x1410ebf8f: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3600;

    // 0x1410ebf9d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t408;
    *(uint8_t*)0x7fff001fecbe = t409;
    *(uint8_t*)0x7fff001fecbd = t410;
    *(uint8_t*)0x7fff001fecbc = t411;
    *(uint8_t*)0x7fff001fecbb = t412;
    *(uint8_t*)0x7fff001fecba = t413;
    *(uint8_t*)0x7fff001fecb9 = t414;
    *(uint64_t*)0x7fff001fecb8 = v3613;

    // 0x1410ebfab: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t415;
    *(uint8_t*)0x7fff001fed4e = t416;
    *(uint8_t*)0x7fff001fed4d = t417;
    *(uint8_t*)0x7fff001fed4c = t418;
    *(uint8_t*)0x7fff001fed4b = t419;
    *(uint8_t*)0x7fff001fed4a = t420;
    *(uint8_t*)0x7fff001fed49 = t421;
    *(uint64_t*)0x7fff001fed48 = v3626;

    // 0x1410ebfb9: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t422;
    *(uint8_t*)0x7fff001fec96 = t423;
    *(uint8_t*)0x7fff001fec95 = t424;
    *(uint8_t*)0x7fff001fec94 = t425;
    *(uint8_t*)0x7fff001fec93 = t426;
    *(uint8_t*)0x7fff001fec92 = t427;
    *(uint8_t*)0x7fff001fec91 = t428;
    *(uint64_t*)0x7fff001fec90 = v3639;

    // 0x1410ebfc7: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v3652;

    // 0x1410ebfd5: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v3665;

    // 0x1410ebfe3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t429;
    *(uint8_t*)0x7fff001fec7e = t430;
    *(uint8_t*)0x7fff001fec7d = t431;
    *(uint8_t*)0x7fff001fec7c = t432;
    *(uint8_t*)0x7fff001fec7b = t433;
    *(uint8_t*)0x7fff001fec7a = t434;
    *(uint8_t*)0x7fff001fec79 = t435;
    *(uint64_t*)0x7fff001fec78 = v3678;

    // 0x1410ebff1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t436;
    *(uint8_t*)0x7fff001fed96 = t437;
    *(uint8_t*)0x7fff001fed95 = t438;
    *(uint8_t*)0x7fff001fed94 = t439;
    *(uint8_t*)0x7fff001fed93 = t440;
    *(uint8_t*)0x7fff001fed92 = t441;
    *(uint8_t*)0x7fff001fed91 = t442;
    *(uint64_t*)0x7fff001fed90 = v3691;

    // 0x1410ebfff: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v3704;

    // 0x1410ec00d: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v3717;

    // 0x1410ec01b: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v3730;

    // 0x1410ec029: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v3743;

    // 0x1410ec03a: mov qword ptr [rcx + r10], rax
    *(uint64_t*)0x7fff001ff148 = v3397;

    // 0x1410ec15b: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3391;

    // 0x1410ec191: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v2866;

    // 0x1410ec1b0: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4137;

    // 0x1410ec1ee: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1410ec28b: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v4365;

    // 0x1410ec2ca: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v4429;

    // 0x1410ec309: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4493;

    // 0x1410ec348: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v4557;

    // 0x1410ec387: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v4621;

    // 0x1410ec3dc: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = t443;
    *(uint8_t*)0x7fff001feb2e = t444;
    *(uint8_t*)0x7fff001feb2d = t445;
    *(uint8_t*)0x7fff001feb2c = t446;
    *(uint8_t*)0x7fff001feb2b = t447;
    *(uint8_t*)0x7fff001feb2a = t448;
    *(uint8_t*)0x7fff001feb29 = t449;
    *(uint64_t*)0x7fff001feb28 = v4693;

    // 0x1410ec409: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xc5;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0xa2;
    *(uint8_t*)0x7fff001fed8c = 0x4f;
    *(uint8_t*)0x7fff001fed8b = 0xd4;
    *(uint8_t*)0x7fff001fed8a = 0xa9;
    *(uint8_t*)0x7fff001fed89 = 0x67;
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x1410ec42d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4793;

    // 0x1410ec445: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x6c;
    *(uint8_t*)0x7fff001feb0e = 0x6a;
    *(uint8_t*)0x7fff001feb0d = 0x82;
    *(uint8_t*)0x7fff001feb0c = 0xb3;
    *(uint8_t*)0x7fff001feb0b = 0x75;
    *(uint8_t*)0x7fff001feb0a = 0xfd;
    *(uint8_t*)0x7fff001feb09 = 0xf;
    *(uint64_t*)0x7fff001feb08 = v4826;

    // 0x1410ec57a: cmp r8, rax
    *(bytes<0>*)<sym> = t450;

    // 0x1410ec585: and eax, edx
    *(bytes<0>*)<sym> = t451;

    // 0x1410ec587: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t452;
    *(uint8_t*)0x7fff001fec76 = t453;
    *(uint8_t*)0x7fff001fec75 = t454;
    *(uint8_t*)0x7fff001fec74 = t455;
    *(uint8_t*)0x7fff001fec73 = t456;
    *(uint8_t*)0x7fff001fec72 = t457;
    *(uint8_t*)0x7fff001fec71 = t458;
    *(uint64_t*)0x7fff001fec70 = v5193;

    // 0x1410ec59c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t459;
    *(uint8_t*)0x7fff001fee16 = t460;
    *(uint8_t*)0x7fff001fee15 = t461;
    *(uint8_t*)0x7fff001fee14 = t462;
    *(uint8_t*)0x7fff001fee13 = t463;
    *(uint8_t*)0x7fff001fee12 = t464;
    *(uint8_t*)0x7fff001fee11 = t465;
    *(uint64_t*)0x7fff001fee10 = v5215;

    // 0x1410ec5f0: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec5f6: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec631: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v5447;

    // 0x1410ec650: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec655: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec6ad: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec6c0: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec6cb: mov dword ptr [rbp - 0x1ec], eax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x1410ec71a: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec72d: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec738: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1410ec76a: cmp bl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec776: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6011;

    // 0x1410ec77d: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec786: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v6045;

    // 0x1410ec7e1: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6167;

    // 0x1410ec7e8: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec7ee: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec7f8: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6225;

    // 0x1410ec855: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec862: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6380;

    // 0x1410ec869: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec872: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6414;

    // 0x1410ec890: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5243;

    // 0x1410ec8f8: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6587;

    // 0x1410ec8ff: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec904: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec912: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6647;

    // 0x1410ec988: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6783;

    // 0x1410ec98f: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6798;

    // 0x1410ec9a8: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ec9ae: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ec9be: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6560;

    // 0x1410ec9ea: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6981;

    // 0x1410eca05: mov dword ptr [rbp - 0x1e8], ebx
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1410eca0b: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eca0f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410eca1a: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x1410eca4f: mov qword ptr [rbp - 0x280], rsi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7137;

    // 0x1410eca85: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eca8a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410eca95: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1410ecac2: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v7332;

    // 0x1410ecaf2: mov byte ptr [rbp - 0xf], bl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x1410ecaf5: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecafa: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecb04: mov dword ptr [rbp - 0xd8], eax
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1410ecb70: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7592;

    // 0x1410ecb7a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7614;

    // 0x1410ecba3: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecba9: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecbb1: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1410ecbf1: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7824;

    // 0x1410ecc0b: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1410ecc11: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecc16: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecc21: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1410ecc3c: mov qword ptr [rbp - 0x300], r13
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x7f;
    *(uint8_t*)0x7fff001feb34 = 0xff;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x1f;
    *(uint8_t*)0x7fff001feb31 = 0xee;
    *(uint64_t*)0x7fff001feb30 = v2792;

    // 0x1410ecc43: mov qword ptr [rbp - 0x1f8], r12
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v5254;

    // 0x1410ecca0: mov dword ptr [rbp - 0x1cc], r13d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1410ecca7: cmp r13b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410eccac: cmp r12b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410eccbe: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1410eccd3: mov qword ptr [rbp - 0x2d0], r15
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5305;

    // 0x1410ecd09: mov dword ptr [rbp - 0x1e0], r12d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1410ecd10: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecd16: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecd28: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1410ecd54: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v8426;

    // 0x1410ecd5b: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecd61: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecd7b: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v8493;

    // 0x1410ecdd6: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8619;

    // 0x1410ecddd: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecde3: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecdfb: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v8686;

    // 0x1410ece5a: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ece66: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8836;

    // 0x1410ece6d: cmp r9b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ece82: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v8879;

    // 0x1410eceb6: mov qword ptr [rbp - 0x270], r9
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v8945;

    // 0x1410eced8: mov byte ptr [rbp - 0x11], sil
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x1410ecedc: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ecee1: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1410ecef8: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v9067;

    // 0x1410ecf6f: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x3c;
    *(uint8_t*)0x7fff001feb3e = 0x78;
    *(uint8_t*)0x7fff001feb3d = 0xaa;
    *(uint8_t*)0x7fff001feb3c = 0xb4;
    *(uint8_t*)0x7fff001feb3b = 0x9e;
    *(uint8_t*)0x7fff001feb3a = 0x4f;
    *(uint8_t*)0x7fff001feb39 = 0x10;
    *(uint64_t*)0x7fff001feb38 = v9215;

    // 0x1410ecfb9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9298;

    // 0x1410ecfc7: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v9315;

    // 0x1410ed018: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2987d1f61d5eafc5;

    // 0x1410ed01f: mov byte ptr [rbp - 0xd], r10b
    *(uint8_t*)0x7fff001fee23 = 0x1;

    // 0x1410ed05c: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb08b1cc610aa3209;

    // 0x1410ed063: mov byte ptr [rbp - 0xe], r12b
    *(uint8_t*)0x7fff001fee22 = 0x1;

    // 0x1410ed0a3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf50359fd444c4928;

    // 0x1410ed0aa: mov byte ptr [rbp - 0xc], r14b
    *(uint8_t*)0x7fff001fee24 = 0x1;

    // 0x1410ed1a3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed1aa: mov byte ptr [rbp - 0xb], r10b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x1410ed1b8: mov byte ptr [rbp - 0xa], r9b
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1410ed1ff: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed243: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed24a: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1410ed284: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed28a: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1410ed2c6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed2d7: mov byte ptr [rbp - 7], r9b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1410ed307: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ed30e: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1410ed32c: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10316;

    // 0x1410ed347: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10342;

    // 0x1410ed3bf: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v10467;

    // 0x1410ed3d7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t473;
    *(uint8_t*)0x7fff001fee06 = t474;
    *(uint8_t*)0x7fff001fee05 = t475;
    *(uint8_t*)0x7fff001fee04 = t476;
    *(uint8_t*)0x7fff001fee03 = t477;
    *(uint8_t*)0x7fff001fee02 = t478;
    *(uint8_t*)0x7fff001fee01 = t479;
    *(uint64_t*)0x7fff001fee00 = v10499;

    // 0x1410ed3ec: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t480;
    *(uint8_t*)0x7fff001fed86 = t481;
    *(uint8_t*)0x7fff001fed85 = t482;
    *(uint8_t*)0x7fff001fed84 = t483;
    *(uint8_t*)0x7fff001fed83 = t484;
    *(uint8_t*)0x7fff001fed82 = t485;
    *(uint8_t*)0x7fff001fed81 = t486;
    *(uint64_t*)0x7fff001fed80 = v10528;

    // 0x1410ed410: setne byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x1;

    // 0x1410ed443: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1410ed45a: mov qword ptr [rbp - 0x258], r15
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10407;

    // 0x1410ed496: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x33ac0e829524e003;

    // 0x1410ed4aa: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1410ed4d3: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v10795;

    // 0x1410ed52b: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10890;

    // 0x1410ed543: mov qword ptr [rbp - 0x2d8], r12
    *(uint8_t*)0x7fff001feb5f = 0x39;
    *(uint8_t*)0x7fff001feb5e = 0x84;
    *(uint8_t*)0x7fff001feb5d = 0x52;
    *(uint8_t*)0x7fff001feb5c = 0x6f;
    *(uint8_t*)0x7fff001feb5b = 0xb;
    *(uint8_t*)0x7fff001feb5a = 0x62;
    *(uint8_t*)0x7fff001feb59 = 0x1c;
    *(uint64_t*)0x7fff001feb58 = v10921;

    // 0x1410ed573: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10977;

    // 0x1410ed57d: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = t487;
    *(uint8_t*)0x7fff001febe6 = t488;
    *(uint8_t*)0x7fff001febe5 = t489;
    *(uint8_t*)0x7fff001febe4 = t490;
    *(uint8_t*)0x7fff001febe3 = t491;
    *(uint8_t*)0x7fff001febe2 = t492;
    *(uint8_t*)0x7fff001febe1 = t493;
    *(uint64_t*)0x7fff001febe0 = v10992;

    // 0x1410ed5aa: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11053;

    // 0x1410ed5be: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8a012eb9b826c1e9;

    // 0x1410ed5fe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7433eb92b19c1c7;

    // 0x1410ed641: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe62cd38dbea4a5cd;

    // 0x1410ed655: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1410ed78d: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t494;
    *(uint8_t*)0x7fff001fed7e = t495;
    *(uint8_t*)0x7fff001fed7d = t496;
    *(uint8_t*)0x7fff001fed7c = t497;
    *(uint8_t*)0x7fff001fed7b = t498;
    *(uint8_t*)0x7fff001fed7a = t499;
    *(uint8_t*)0x7fff001fed79 = t500;
    *(uint64_t*)0x7fff001fed78 = v11574;

    // 0x1410ed79b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11593;

    // 0x1410ed844: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t501;
    *(uint8_t*)0x7fff001fed86 = t502;
    *(uint8_t*)0x7fff001fed85 = t503;
    *(uint8_t*)0x7fff001fed84 = t504;
    *(uint8_t*)0x7fff001fed83 = t505;
    *(uint8_t*)0x7fff001fed82 = t506;
    *(uint8_t*)0x7fff001fed81 = t507;
    *(uint64_t*)0x7fff001fed80 = v11771;

    // 0x1410ed857: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1410ed863: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11810;

    // 0x1410ed9d9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12156;

    // 0x1410edba5: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v12795;

    // 0x1410edcac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13118;

    // 0x1410edced: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v13216;

    // 0x1410edd0a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13269;

    // 0x1410edd11: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13288;

    // 0x1410edd2b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13320;

    // 0x1410edd67: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t508;
    *(uint8_t*)0x7fff001fed56 = t509;
    *(uint8_t*)0x7fff001fed55 = t510;
    *(uint8_t*)0x7fff001fed54 = t511;
    *(uint8_t*)0x7fff001fed53 = t512;
    *(uint8_t*)0x7fff001fed52 = t513;
    *(uint8_t*)0x7fff001fed51 = t514;
    *(uint64_t*)0x7fff001fed50 = v13384;

    // 0x1410eddcd: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13503;

    // 0x1410eddd7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13522;

    // 0x1410ede0e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v13600;

    // 0x1410ede2d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13589;

    // 0x1410ede37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13648;

    // 0x1410ede71: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v13713;

    // 0x1410ede7b: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13732;

    // 0x1410ede9a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13767;

    // 0x1410edece: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13478;

    // 0x1410edede: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13843;

    // 0x1410edee8: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13862;

    // 0x1410edf25: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13927;

    // 0x1410edf2f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v13946;

    // 0x1410edfaa: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t515;
    *(uint8_t*)0x7fff001fecbe = t516;
    *(uint8_t*)0x7fff001fecbd = t517;
    *(uint8_t*)0x7fff001fecbc = t518;
    *(uint8_t*)0x7fff001fecbb = t519;
    *(uint8_t*)0x7fff001fecba = t520;
    *(uint8_t*)0x7fff001fecb9 = t521;
    *(uint64_t*)0x7fff001fecb8 = v14074;

    // 0x1410ee07a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v14310;

    // 0x1410ee086: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t522;
    *(uint8_t*)0x7fff001fed1e = t523;
    *(uint8_t*)0x7fff001fed1d = t524;
    *(uint8_t*)0x7fff001fed1c = t525;
    *(uint8_t*)0x7fff001fed1b = t526;
    *(uint8_t*)0x7fff001fed1a = t527;
    *(uint8_t*)0x7fff001fed19 = t528;
    *(uint64_t*)0x7fff001fed18 = v14329;

    // 0x1410ee090: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t529;
    *(uint8_t*)0x7fff001feda6 = t530;
    *(uint8_t*)0x7fff001feda5 = t531;
    *(uint8_t*)0x7fff001feda4 = t532;
    *(uint8_t*)0x7fff001feda3 = t533;
    *(uint8_t*)0x7fff001feda2 = t534;
    *(uint8_t*)0x7fff001feda1 = t535;
    *(uint64_t*)0x7fff001feda0 = v14344;

    // 0x1410ee0bb: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14400;

    // 0x1410ee2f2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15076;

    // 0x1410ee4fa: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15710;

    // 0x1410ee607: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1410ee710: mov dword ptr [rbp - 0x138], esi
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x1;

    // 0x1410ee80f: mov dword ptr [rbp - 0x150], esi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x1;

    // 0x1410ee91f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16980;

    // 0x1410ee966: mov dword ptr [rbp - 0x180], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x1;
    *(uint32_t*)0x7fff001fecb0 = 0x1ff;

    // 0x1410eea32: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17310;

    // 0x1410eed3f: mov dword ptr [rbp - 0x48], r14d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1410eee7c: mov dword ptr [rbp - 0x4c], r10d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1410eef50: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1410ef0d3: mov edx, dword ptr [rbp - 0x210]
    *(bytes<0>*)<sym> = t536;

    // 0x1410ef128: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v19449;

    // 0x1410ef13d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t537;
    *(uint8_t*)0x7fff001fedb6 = t538;
    *(uint8_t*)0x7fff001fedb5 = t539;
    *(uint8_t*)0x7fff001fedb4 = t540;
    *(uint8_t*)0x7fff001fedb3 = t541;
    *(uint8_t*)0x7fff001fedb2 = t542;
    *(uint8_t*)0x7fff001fedb1 = t543;
    *(uint64_t*)0x7fff001fedb0 = v19495;

    // 0x1410ef1a5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t544;
    *(uint8_t*)0x7fff001fed4e = t545;
    *(uint8_t*)0x7fff001fed4d = t546;
    *(uint8_t*)0x7fff001fed4c = t547;
    *(uint8_t*)0x7fff001fed4b = t548;
    *(uint8_t*)0x7fff001fed4a = t549;
    *(uint8_t*)0x7fff001fed49 = t550;
    *(uint64_t*)0x7fff001fed48 = v19605;

    // 0x1410ef1cb: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v19642;

    // 0x1410ef206: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v19695;

    // 0x1410ef210: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v19714;

    // 0x1410ef22f: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v19749;

    // 0x1410ef24e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19784;

    // 0x1410ef72b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410ef73a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410ef7b0: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ef7b9: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ef7c9: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410ef7e1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21555;

    // 0x1410ef7f6: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t551;
    *(uint8_t*)0x7fff001fee46 = t552;
    *(uint8_t*)0x7fff001fee45 = t553;
    *(uint8_t*)0x7fff001fee44 = t554;
    *(uint8_t*)0x7fff001fee43 = t555;
    *(uint8_t*)0x7fff001fee42 = t556;
    *(uint8_t*)0x7fff001fee41 = t557;
    *(uint64_t*)0x7fff001fee40 = v21570;

    // 0x1410ef801: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v21583;

    // 0x1410ef80a: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21596;

    // 0x1410ef816: mov qword ptr [r12 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v21609;

    // 0x1410ef822: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t565;
    *(uint8_t*)0x7fff001fee76 = t566;
    *(uint8_t*)0x7fff001fee75 = t567;
    *(uint8_t*)0x7fff001fee74 = t568;
    *(uint8_t*)0x7fff001fee73 = t569;
    *(uint8_t*)0x7fff001fee72 = t570;
    *(uint8_t*)0x7fff001fee71 = t571;
    *(uint64_t*)0x7fff001fee70 = v21622;

    // 0x1410ef82e: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v21635;

    // 0x1410ef83a: mov qword ptr [r12 + 0x40], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v21648;

    // 0x1410ef846: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v21661;

    // 0x1410ef84f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v21674;

    // 0x1410ef85b: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v21687;

    // 0x1410ef867: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v21700;

    // 0x1410ef873: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v21713;

    // 0x1410ef882: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v21726;

    // 0x1410ef891: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v21739;

    // 0x1410ef8a0: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v21752;

    // 0x1410ef8af: mov qword ptr [r12 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v21765;

    // 0x1410ef8be: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v21778;

    // 0x1410ef8ca: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v21791;

    // 0x1410ef8d9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t586;
    *(uint8_t*)0x7fff001fef3e = t587;
    *(uint8_t*)0x7fff001fef3d = t588;
    *(uint8_t*)0x7fff001fef3c = t589;
    *(uint8_t*)0x7fff001fef3b = t590;
    *(uint8_t*)0x7fff001fef3a = t591;
    *(uint8_t*)0x7fff001fef39 = t592;
    *(uint64_t*)0x7fff001fef38 = v21804;

    // 0x1410ef8e8: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v21817;

    // 0x1410ef94e: mov qword ptr [r12 + 0x140], r8
    *(uint64_t*)0x7fff001fef80 = v21927;

    // 0x1410ef975: mov qword ptr [r12 + 0x148], rax
    *(uint64_t*)0x7fff001fef88 = v21970;

    // 0x1410ef9d8: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v22096;

    // 0x1410ef9ed: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v22125;

    // 0x1410efa12: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v22161;

    // 0x1410efadd: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v22169;

    // 0x1410efae5: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v22405;

    // 0x1410efaed: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v22413;

    // 0x1410efb53: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v22542;

    // 0x1410efb79: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v22572;

    // 0x1410efbb1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v22625;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v22808;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t593;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1a7 = v22433;
    *(uint8_t*)0x7fff001ff1a6 = v22434;
    *(uint8_t*)0x7fff001ff1a5 = v22435;
    *(uint8_t*)0x7fff001ff1a4 = v22436;
    *(uint8_t*)0x7fff001ff1a3 = v22437;
    *(uint8_t*)0x7fff001ff1a2 = v22438;
    *(uint8_t*)0x7fff001ff1a1 = v22439;
    *(uint8_t*)0x7fff001ff1a0 = v22440;
    *(uint8_t*)0x7fff001ff19f = v2625;
    *(uint8_t*)0x7fff001ff19e = v2626;
    *(uint8_t*)0x7fff001ff19d = v2627;
    *(uint8_t*)0x7fff001ff19c = v2628;
    *(uint8_t*)0x7fff001ff19b = v2629;
    *(uint8_t*)0x7fff001ff19a = v2630;
    *(uint8_t*)0x7fff001ff199 = v2631;
    *(uint128_t*)0x7fff001ff198 = v22894;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t594;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff137 = v2494;
    *(uint8_t*)0x7fff001ff136 = v2495;
    *(uint8_t*)0x7fff001ff135 = v2496;
    *(uint8_t*)0x7fff001ff134 = v2497;
    *(uint8_t*)0x7fff001ff133 = v2498;
    *(uint8_t*)0x7fff001ff132 = v2499;
    *(uint8_t*)0x7fff001ff131 = v2500;
    *(uint8_t*)0x7fff001ff130 = v2501;
    *(uint8_t*)0x7fff001ff12f = v2483;
    *(uint8_t*)0x7fff001ff12e = v2484;
    *(uint8_t*)0x7fff001ff12d = v2485;
    *(uint8_t*)0x7fff001ff12c = v2486;
    *(uint8_t*)0x7fff001ff12b = v2487;
    *(uint8_t*)0x7fff001ff12a = v2488;
    *(uint8_t*)0x7fff001ff129 = v2489;
    *(uint128_t*)0x7fff001ff128 = v23105;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t595;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = v21807;
    *(uint8_t*)0x7fff001ff126 = v21808;
    *(uint8_t*)0x7fff001ff125 = v21809;
    *(uint8_t*)0x7fff001ff124 = v21810;
    *(uint8_t*)0x7fff001ff123 = v21811;
    *(uint8_t*)0x7fff001ff122 = v21812;
    *(uint8_t*)0x7fff001ff121 = v21813;
    *(uint8_t*)0x7fff001ff11f = v21794;
    *(uint8_t*)0x7fff001ff11e = v21795;
    *(uint8_t*)0x7fff001ff11d = v21796;
    *(uint8_t*)0x7fff001ff11c = v21797;
    *(uint8_t*)0x7fff001ff11b = v21798;
    *(uint8_t*)0x7fff001ff11a = v21799;
    *(uint8_t*)0x7fff001ff119 = v21800;
    *(uint128_t*)0x7fff001ff118 = v23136;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v21781;
    *(uint8_t*)0x7fff001ff116 = v21782;
    *(uint8_t*)0x7fff001ff115 = v21783;
    *(uint8_t*)0x7fff001ff114 = v21784;
    *(uint8_t*)0x7fff001ff113 = v21785;
    *(uint8_t*)0x7fff001ff112 = v21786;
    *(uint8_t*)0x7fff001ff111 = v21787;
    *(uint8_t*)0x7fff001ff110 = v21788;
    *(uint8_t*)0x7fff001ff10f = v21768;
    *(uint8_t*)0x7fff001ff10e = v21769;
    *(uint8_t*)0x7fff001ff10d = v21770;
    *(uint8_t*)0x7fff001ff10c = v21771;
    *(uint8_t*)0x7fff001ff10b = v21772;
    *(uint8_t*)0x7fff001ff10a = v21773;
    *(uint8_t*)0x7fff001ff109 = v21774;
    *(uint128_t*)0x7fff001ff108 = v23167;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x1;
    *(uint8_t*)0x7fff001ff0eb = 0x40;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x3d;
    *(uint128_t*)0x7fff001ff0e8 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x7f;
    *(uint8_t*)0x7fff001ff0d4 = 0xff;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x1f;
    *(uint8_t*)0x7fff001ff0d1 = 0xf0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x2;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t597;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v21638;
    *(uint8_t*)0x7fff001ff066 = v21639;
    *(uint8_t*)0x7fff001ff065 = v21640;
    *(uint8_t*)0x7fff001ff064 = v21641;
    *(uint8_t*)0x7fff001ff063 = v21642;
    *(uint8_t*)0x7fff001ff062 = v21643;
    *(uint8_t*)0x7fff001ff061 = v21644;
    *(uint8_t*)0x7fff001ff060 = v21645;
    *(uint8_t*)0x7fff001ff05f = v21625;
    *(uint8_t*)0x7fff001ff05e = v21626;
    *(uint8_t*)0x7fff001ff05d = v21627;
    *(uint8_t*)0x7fff001ff05c = v21628;
    *(uint8_t*)0x7fff001ff05b = v21629;
    *(uint8_t*)0x7fff001ff05a = v21630;
    *(uint8_t*)0x7fff001ff059 = v21631;
    *(uint128_t*)0x7fff001ff058 = v23498;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t598;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v21586;
    *(uint8_t*)0x7fff001ff036 = v21587;
    *(uint8_t*)0x7fff001ff035 = v21588;
    *(uint8_t*)0x7fff001ff034 = v21589;
    *(uint8_t*)0x7fff001ff033 = v21590;
    *(uint8_t*)0x7fff001ff032 = v21591;
    *(uint8_t*)0x7fff001ff031 = v21592;
    *(uint8_t*)0x7fff001ff02f = v21573;
    *(uint8_t*)0x7fff001ff02e = v21574;
    *(uint8_t*)0x7fff001ff02d = v21575;
    *(uint8_t*)0x7fff001ff02c = v21576;
    *(uint8_t*)0x7fff001ff02b = v21577;
    *(uint8_t*)0x7fff001ff02a = v21578;
    *(uint8_t*)0x7fff001ff029 = v21579;
    *(uint128_t*)0x7fff001ff028 = v23589;

    // 0x1401d4609: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff02f = t599;
    *(uint8_t*)0x7fff001ff02e = t600;
    *(uint8_t*)0x7fff001ff02d = t601;
    *(uint8_t*)0x7fff001ff02c = t602;
    *(uint8_t*)0x7fff001ff02b = t603;
    *(uint8_t*)0x7fff001ff02a = t604;
    *(uint8_t*)0x7fff001ff029 = t605;
    *(uint64_t*)0x7fff001ff028 = v23644;

    // 0x1401d461a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff1cf = t606;
    *(uint8_t*)0x7fff001ff1ce = t607;
    *(uint8_t*)0x7fff001ff1cd = t608;
    *(uint8_t*)0x7fff001ff1cc = t609;
    *(uint8_t*)0x7fff001ff1cb = t610;
    *(uint8_t*)0x7fff001ff1ca = t611;
    *(uint8_t*)0x7fff001ff1c9 = t612;
    *(uint64_t*)0x7fff001ff1c8 = v23665;

    // 0x1413749e6: push rbp
    *(uint8_t*)0x7fff001ff017 = t613;
    *(uint8_t*)0x7fff001ff016 = t614;
    *(uint8_t*)0x7fff001ff015 = t615;
    *(uint8_t*)0x7fff001ff014 = t616;
    *(uint8_t*)0x7fff001ff013 = t617;
    *(uint8_t*)0x7fff001ff012 = t618;
    *(uint8_t*)0x7fff001ff011 = t619;
    *(uint64_t*)0x7fff001ff010 = v22804;

    // 0x1413749f5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fefcf = t620;
    *(uint8_t*)0x7fff001fefce = t621;
    *(uint8_t*)0x7fff001fefcd = t622;
    *(uint8_t*)0x7fff001fefcc = t623;
    *(uint8_t*)0x7fff001fefcb = t624;
    *(uint8_t*)0x7fff001fefca = t625;
    *(uint8_t*)0x7fff001fefc9 = t626;
    *(uint64_t*)0x7fff001fefc8 = v23726;

    // 0x1413749fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fefe7 = t627;
    *(uint8_t*)0x7fff001fefe6 = t628;
    *(uint8_t*)0x7fff001fefe5 = t629;
    *(uint8_t*)0x7fff001fefe4 = t630;
    *(uint8_t*)0x7fff001fefe3 = t631;
    *(uint8_t*)0x7fff001fefe2 = t632;
    *(uint8_t*)0x7fff001fefe1 = t633;
    *(uint64_t*)0x7fff001fefe0 = v23739;

    // 0x141374a07: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fef8f = t634;
    *(uint8_t*)0x7fff001fef8e = t635;
    *(uint8_t*)0x7fff001fef8d = t636;
    *(uint8_t*)0x7fff001fef8c = t637;
    *(uint8_t*)0x7fff001fef8b = t638;
    *(uint8_t*)0x7fff001fef8a = t639;
    *(uint8_t*)0x7fff001fef89 = t640;
    *(uint64_t*)0x7fff001fef88 = v23752;

    // 0x141374a35: cmp r14, rax
    *(bytes<0>*)<sym> = t641;

    // 0x141374a38: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001ff00c = t642;
    *(uint8_t*)0x7fff001ff00c = t642;

    // 0x141374a48: cmp r14, rax
    *(bytes<0>*)<sym> = t643;

    // 0x141374a7b: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint64_t*)0x7fff001fefa0 = v23765;

    // 0x141374a87: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v23876;

    // 0x141374a9b: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x3d;
    *(uint64_t*)0x7fff001fef58 = v23891;

    // 0x141374aaa: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t644;
    *(uint8_t*)0x7fff001fefb6 = t645;
    *(uint8_t*)0x7fff001fefb5 = t646;
    *(uint8_t*)0x7fff001fefb4 = t647;
    *(uint8_t*)0x7fff001fefb3 = t648;
    *(uint8_t*)0x7fff001fefb2 = t649;
    *(uint8_t*)0x7fff001fefb1 = t650;
    *(uint64_t*)0x7fff001fefb0 = v23904;

    // 0x141374abe: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fef7f = t651;
    *(uint8_t*)0x7fff001fef7e = t652;
    *(uint8_t*)0x7fff001fef7d = t653;
    *(uint8_t*)0x7fff001fef7c = t654;
    *(uint8_t*)0x7fff001fef7b = t655;
    *(uint8_t*)0x7fff001fef7a = t656;
    *(uint8_t*)0x7fff001fef79 = t657;
    *(uint64_t*)0x7fff001fef78 = v23919;

    // 0x141374acd: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v23932;

    // 0x141374adc: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v23945;

    // 0x141374ae8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fef67 = t658;
    *(uint8_t*)0x7fff001fef66 = t659;
    *(uint8_t*)0x7fff001fef65 = t660;
    *(uint8_t*)0x7fff001fef64 = t661;
    *(uint8_t*)0x7fff001fef63 = t662;
    *(uint8_t*)0x7fff001fef62 = t663;
    *(uint8_t*)0x7fff001fef61 = t664;
    *(uint64_t*)0x7fff001fef60 = v23958;

    // 0x141374af7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v23971;

    // 0x141374b0c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23986;

    // 0x141374b61: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fef57 = t665;
    *(uint8_t*)0x7fff001fef56 = t666;
    *(uint8_t*)0x7fff001fef55 = t667;
    *(uint8_t*)0x7fff001fef54 = t668;
    *(uint8_t*)0x7fff001fef53 = t669;
    *(uint8_t*)0x7fff001fef52 = t670;
    *(uint8_t*)0x7fff001fef51 = t671;
    *(uint64_t*)0x7fff001fef50 = v24065;

    // 0x141374b6a: lea ecx, [r11 + rdx]
    *(bytes<0>*)<sym> = t672;

    // 0x141374b6e: and ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t673;

    // 0x141374b77: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fef97 = t674;
    *(uint8_t*)0x7fff001fef96 = t675;
    *(uint8_t*)0x7fff001fef95 = t676;
    *(uint8_t*)0x7fff001fef94 = t677;
    *(uint8_t*)0x7fff001fef93 = t678;
    *(uint8_t*)0x7fff001fef92 = t679;
    *(uint8_t*)0x7fff001fef91 = t680;
    *(uint64_t*)0x7fff001fef90 = v23917;

    // 0x141374b81: cmp ecx, edx
    *(bytes<0>*)<sym> = t681;

    // 0x141374b86: add r8d, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x141374b9d: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t683;

    // 0x141374ba8: and r10d, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x141374bab: add r10d, edx
    *(bytes<0>*)<sym> = t685;

    // 0x141374bcc: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fefef = t686;
    *(uint8_t*)0x7fff001fefee = t687;
    *(uint8_t*)0x7fff001fefed = t688;
    *(uint8_t*)0x7fff001fefec = t689;
    *(uint8_t*)0x7fff001fefeb = t690;
    *(uint8_t*)0x7fff001fefea = t691;
    *(uint8_t*)0x7fff001fefe9 = t692;
    *(uint64_t*)0x7fff001fefe8 = v23767;

    // 0x141374bd0: cmp r14, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x141374bd3: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001ff00d = t694;
    *(uint8_t*)0x7fff001ff00d = t694;

    // 0x141374be3: cmp r14, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x141374be9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001feff0 = v24268;

    // 0x141374bfa: cmp r14, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x141374c01: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001feff8 = v24298;

    // 0x141374c0f: cmp r14, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x141374c1a: movzx ecx, cl
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x141374d01: imul ebx, r15d, -0x7d
    *(bytes<0>*)<sym> = t700;

    // 0x141374d05: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001ff003 = t701;
    *(uint8_t*)0x7fff001ff002 = t702;
    *(uint8_t*)0x7fff001ff001 = t703;
    *(uint32_t*)0x7fff001ff000 = v24599;

    // 0x141374d46: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd2cf1b8f5baf98c;

    // 0x141374d56: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v24697;

    // 0x141374e45: mov ebx, r10d
    *(bytes<0>*)<sym> = t704;

    // 0x141374e4b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001ff00f = t705;
    *(uint8_t*)0x7fff001ff00f = t705;

    // 0x141374e4e: mov ebx, r10d
    *(bytes<0>*)<sym> = t704;

    // 0x141374e54: and ebx, edi
    *(bytes<0>*)<sym> = t706;

    // 0x141374e56: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fefdf = t707;
    *(uint8_t*)0x7fff001fefde = t708;
    *(uint8_t*)0x7fff001fefdd = t709;
    *(uint8_t*)0x7fff001fefdc = t710;
    *(uint8_t*)0x7fff001fefdb = t711;
    *(uint8_t*)0x7fff001fefda = t712;
    *(uint8_t*)0x7fff001fefd9 = t713;
    *(uint64_t*)0x7fff001fefd8 = v25002;

    // 0x141374e76: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff00e = 0x1;

    // 0x141374ea6: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v25100;

    // 0x141374fb5: mov ebx, r13d
    *(bytes<0>*)<sym> = t714;

    // 0x141374fcc: movzx esi, bl
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x141374fcf: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fefbf = t717;
    *(uint8_t*)0x7fff001fefbe = t718;
    *(uint8_t*)0x7fff001fefbd = t719;
    *(uint8_t*)0x7fff001fefbc = t720;
    *(uint8_t*)0x7fff001fefbb = t721;
    *(uint8_t*)0x7fff001fefba = t722;
    *(uint8_t*)0x7fff001fefb9 = t723;
    *(uint64_t*)0x7fff001fefb8 = v25459;

    // 0x141374fe0: and r13d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x141374ffe: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x7f;
    *(uint8_t*)0x7fff001feffc = 0xff;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x1f;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = v23621;

    // 0x141375016: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fefc7 = t725;
    *(uint8_t*)0x7fff001fefc6 = t726;
    *(uint8_t*)0x7fff001fefc5 = t727;
    *(uint8_t*)0x7fff001fefc4 = t728;
    *(uint8_t*)0x7fff001fefc3 = t729;
    *(uint8_t*)0x7fff001fefc2 = t730;
    *(uint8_t*)0x7fff001fefc1 = t731;
    *(uint64_t*)0x7fff001fefc0 = v25562;

    // 0x14137512e: mov r14d, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x14137514c: movzx r14d, r14b
    *(bytes<0>*)<sym> = t733;
    *(bytes<0>*)<sym> = t734;

    // 0x1413751c4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feff7 = t735;
    *(uint8_t*)0x7fff001feff6 = t736;
    *(uint8_t*)0x7fff001feff5 = t737;
    *(uint8_t*)0x7fff001feff4 = t738;
    *(uint8_t*)0x7fff001feff3 = t739;
    *(uint8_t*)0x7fff001feff2 = t740;
    *(uint8_t*)0x7fff001feff1 = t741;
    *(uint64_t*)0x7fff001feff0 = v26074;

    // 0x141375229: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001ff02f = t742;
    *(uint8_t*)0x7fff001ff02e = t743;
    *(uint8_t*)0x7fff001ff02d = t744;
    *(uint8_t*)0x7fff001ff02c = t745;
    *(uint8_t*)0x7fff001ff02b = t746;
    *(uint8_t*)0x7fff001ff02a = t747;
    *(uint8_t*)0x7fff001ff029 = t748;
    *(uint64_t*)0x7fff001ff028 = v26082;

    // 0x14137522d: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001ff037 = t749;
    *(uint8_t*)0x7fff001ff036 = t750;
    *(uint8_t*)0x7fff001ff035 = t751;
    *(uint8_t*)0x7fff001ff034 = t752;
    *(uint8_t*)0x7fff001ff033 = t753;
    *(uint8_t*)0x7fff001ff032 = t754;
    *(uint8_t*)0x7fff001ff031 = t755;
    *(uint64_t*)0x7fff001ff030 = v26199;

    // 0x141375246: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001ff05f = t756;
    *(uint8_t*)0x7fff001ff05e = t757;
    *(uint8_t*)0x7fff001ff05d = t758;
    *(uint8_t*)0x7fff001ff05c = t759;
    *(uint8_t*)0x7fff001ff05b = t760;
    *(uint8_t*)0x7fff001ff05a = t761;
    *(uint8_t*)0x7fff001ff059 = t762;
    *(uint64_t*)0x7fff001ff058 = v26247;

    // 0x14137528c: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v26312;

    // 0x1413752df: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001ff11f = t763;
    *(uint8_t*)0x7fff001ff11e = t764;
    *(uint8_t*)0x7fff001ff11d = t765;
    *(uint8_t*)0x7fff001ff11c = t766;
    *(uint8_t*)0x7fff001ff11b = t767;
    *(uint8_t*)0x7fff001ff11a = t768;
    *(uint8_t*)0x7fff001ff119 = t769;
    *(uint64_t*)0x7fff001ff118 = v26399;

    // 0x1413752fc: movzx edi, al
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x1413752ff: and edi, 1
    *(bytes<0>*)<sym> = t772;

    // 0x141375316: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001ff127 = t773;
    *(uint8_t*)0x7fff001ff126 = t774;
    *(uint8_t*)0x7fff001ff125 = t775;
    *(uint8_t*)0x7fff001ff124 = t776;
    *(uint8_t*)0x7fff001ff123 = t777;
    *(uint8_t*)0x7fff001ff122 = t778;
    *(uint8_t*)0x7fff001ff121 = t779;
    *(uint64_t*)0x7fff001ff120 = v26464;

    // 0x14137533d: movzx esi, sil
    *(bytes<0>*)<sym> = t780;
    *(bytes<0>*)<sym> = t781;

    // 0x14137536c: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001ff12f = t782;
    *(uint8_t*)0x7fff001ff12e = t783;
    *(uint8_t*)0x7fff001ff12d = t784;
    *(uint8_t*)0x7fff001ff12c = t785;
    *(uint8_t*)0x7fff001ff12b = t786;
    *(uint8_t*)0x7fff001ff12a = t787;
    *(uint8_t*)0x7fff001ff129 = t788;
    *(uint64_t*)0x7fff001ff128 = v26585;

    // 0x1413753e2: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001ff14f = t789;
    *(uint8_t*)0x7fff001ff14e = t790;
    *(uint8_t*)0x7fff001ff14d = t791;
    *(uint8_t*)0x7fff001ff14c = t792;
    *(uint8_t*)0x7fff001ff14b = t793;
    *(uint8_t*)0x7fff001ff14a = t794;
    *(uint8_t*)0x7fff001ff149 = t795;
    *(uint64_t*)0x7fff001ff148 = v26712;

    // 0x141375438: cmp r9, rax
    *(bytes<0>*)<sym> = v26781;

    // 0x141375442: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141375467: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001ff19f = t796;
    *(uint8_t*)0x7fff001ff19e = t797;
    *(uint8_t*)0x7fff001ff19d = t798;
    *(uint8_t*)0x7fff001ff19c = t799;
    *(uint8_t*)0x7fff001ff19b = t800;
    *(uint8_t*)0x7fff001ff19a = t801;
    *(uint8_t*)0x7fff001ff199 = t802;
    *(uint64_t*)0x7fff001ff198 = v26886;

    // 0x1413754bf: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001ff1c7 = t803;
    *(uint8_t*)0x7fff001ff1c6 = t804;
    *(uint8_t*)0x7fff001ff1c5 = t805;
    *(uint8_t*)0x7fff001ff1c4 = t806;
    *(uint8_t*)0x7fff001ff1c3 = t807;
    *(uint8_t*)0x7fff001ff1c2 = t808;
    *(uint8_t*)0x7fff001ff1c1 = t809;
    *(uint64_t*)0x7fff001ff1c0 = v26989;

    // 0x14038d8f6: call 0x14038d18e
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x38;
    *(uint8_t*)0x7fff001ff021 = 0xd8;
    *(uint64_t*)0x7fff001ff020 = 0x14038d8fb;
```
