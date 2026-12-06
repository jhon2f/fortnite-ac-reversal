# Devirtualized pseudocode — chain driver_14040f1f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f1f0` |
| seed | `0xa163afd200c17c58` |
| insns_emulated | `4000` |
| expected_insns | `4524` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142634989` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3732 |
| raw mem_writes | 2194 |
| stmts after lifting | 5926 |
| constant-only writes before fold | 4135 |
| constant-only writes after fold  | 4135 |
| byte-stores coalesced | 229 |
| stmts killed by DCE | 2999 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffff
   rcx = 0xc
   rdx = 0x1
   r12 = 0xffffffff000000ff
   r13 = 0xffffffff
   rsp = 0x7fff001feaa0
   rip = 0x14263498e
```

## CSE common sub-expressions

```
    t1 = (v2906 + v2054)
    t2 = (v9727 ^ v9723)
    t3 = (v9729 * v9723)
    t4 = (v9740 >> 0x3c)
    t5 = (v9749 >> 0x20)
    t6 = (v9751 >> (zext<64>(extract<7:0>(v9742)) & 0x3f))
    t7 = (v9767 ^ v9765)
    t8 = (v9769 * v9765)
    t9 = (v9780 >> 0x3c)
   t10 = (v9789 >> 0x20)
   t11 = (v9791 >> (zext<64>(extract<7:0>(v9782)) & 0x3f))
   t12 = (v9758 ^ v9736)
   t13 = (v9805 * v9723)
   t14 = (v9798 ^ v9776)
   t15 = (v9816 * v9765)
   t16 = (v9829 ^ v9827)
   t17 = (v9831 * v9827)
   t18 = (v9842 >> 0x3c)
   t19 = (v9851 >> 0x20)
   t20 = (v9853 >> (zext<64>(extract<7:0>(v9844)) & 0x3f))
   t21 = (v9860 ^ v9838)
   t22 = (v9867 * v9827)
   t23 = (v9874 ^ v9812)
   t24 = (v9887 ^ v9885)
   t25 = (v9889 * v9885)
   t26 = (v9900 >> 0x3c)
   t27 = (v9909 >> 0x20)
   t28 = (v9911 >> (zext<64>(extract<7:0>(v9902)) & 0x3f))
   t29 = (v9925 ^ v9878)
   t30 = (v9918 ^ v9896)
   t31 = (v9934 * v9885)
   t32 = (v9941 ^ v9812)
   t33 = (v9952 ^ v9945)
   t34 = (v9823 ^ v9812)
   t35 = (v10059 + v10041)
   t36 = (v9954 | v9927)
   t37 = concat(0x0, ((v10081 == 1) ? 0x1 : 0x0))
   t38 = (v10087 ^ v10085)
   t39 = (v10089 * v10085)
   t40 = (v10100 >> 0x3c)
   t41 = (v10109 >> 0x20)
   t42 = (v10111 >> (zext<64>(extract<7:0>(v10102)) & 0x3f))
   t43 = (v10118 ^ v10096)
   t44 = (v10125 * v10085)
   t45 = (v10132 ^ v9812)
   t46 = concat(0x0, ((v10158 == 1) ? 0x1 : 0x0))
   t47 = (v10168 ^ v10164)
   t48 = (v10170 * v10164)
   t49 = (v10181 >> 0x3c)
   t50 = (v10190 >> 0x20)
   t51 = (v10192 >> (zext<64>(extract<7:0>(v10183)) & 0x3f))
   t52 = zext<?>(v10206)
   t53 = (v10199 ^ v10177)
   t54 = (v10225 * v10164)
   t55 = (v10238 ^ v10236)
   t56 = (v10240 * v10236)
   t57 = (v10251 >> 0x3c)
   t58 = (v10260 >> 0x20)
   t59 = (v10262 >> (zext<64>(extract<7:0>(v10253)) & 0x3f))
   t60 = (v10269 ^ v10247)
   t61 = (v10276 * v10236)
   t62 = (v10061 * v10207)
   t63 = (v10302 - v10287)
   t64 = (v10283 ^ v10232)
   t65 = (v10336 ^ v10329)
   t66 = (v10362 ^ v10360)
   t67 = (v10364 * v10360)
   t68 = (v10375 >> 0x3c)
   t69 = (v10384 >> 0x20)
   t70 = (v10386 >> (zext<64>(extract<7:0>(v10377)) & 0x3f))
   t71 = (v10393 ^ v10371)
   t72 = (v10400 * v10360)
   t73 = (v10407 ^ v10232)
   t74 = (v10418 ^ v10411)
   t75 = concat(extract<63:8>(v10371), ((v10425 == 1) ? 0x1 : 0x0))
   t76 = (v10446 ^ v10444)
   t77 = (v10448 * v10444)
   t78 = (v10459 >> 0x3c)
   t79 = (v10468 >> 0x20)
   t80 = (v10470 >> (zext<64>(extract<7:0>(v10461)) & 0x3f))
   t81 = (v10477 ^ v10455)
   t82 = (v10484 * v10444)
   t83 = (v10491 ^ v10232)
   t84 = (v10502 ^ v10495)
   t85 = concat(0x2e2c59aacba3a6, ((v10509 == 1) ? 0x1 : 0x0))
   t86 = (v10166 ^ v10528)
   t87 = (v10530 * v10528)
   t88 = (v10541 >> 0x3c)
   t89 = (v10550 >> 0x20)
   t90 = (v10552 >> (zext<64>(extract<7:0>(v10543)) & 0x3f))
   t91 = (v10559 ^ v10537)
   t92 = (v10566 * v10528)
   t93 = (v10573 ^ v10232)
   t94 = (v10325 + v10287)
   t95 = (v10603 - v10595)
   t96 = (v10653 + v10605)
   t97 = zext<?>(v10907)
   t98 = concat(extract<63:8>(v10908), (((v10425 == 1) ? 0x1 : 0x0) & ((v10343 == 1) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v10908), ((((v10425 == 1) ? 0x1 : 0x0) & ((v10343 == 1) ? 0x1 : 0x0)) & ((v10509 == 1) ? 0x1 : 0x0)))
  t100 = zext<?>(v10925)
  t101 = zext<?>(v10928)
  t102 = (v10655 * v10929)
  t103 = (v10947 + v10595)
  t104 = (v10959 - v10951)
  t105 = (v10969 + v10961)
  t106 = (v11000 ^ v10996)
  t107 = (v11002 * v10996)
  t108 = (v11013 >> 0x3c)
  t109 = (v11022 >> 0x20)
  t110 = (v11024 >> (zext<64>(extract<7:0>(v11015)) & 0x3f))
  t111 = (v11031 ^ v11009)
  t112 = (v11047 ^ v11045)
  t113 = (v11049 * v11045)
  t114 = (v11060 >> 0x3c)
  t115 = (v11069 >> 0x20)
  t116 = (v11071 >> (zext<64>(extract<7:0>(v11062)) & 0x3f))
  t117 = (v11038 * v10996)
  t118 = (v11078 ^ v11056)
  t119 = (v11089 * v11045)
  t120 = (v10971 + v10983)
  t121 = (v11096 ^ v11085)
  t122 = concat(0x0, ((v11173 == 1) ? 0x1 : 0x0))
  t123 = (v11186 ^ v11184)
  t124 = (v11188 * v11184)
  t125 = (v11199 >> 0x3c)
  t126 = (v11208 >> 0x20)
  t127 = (v11210 >> (zext<64>(extract<7:0>(v11201)) & 0x3f))
  t128 = (v11217 ^ v11195)
  t129 = (v11224 * v11184)
  t130 = (v11231 ^ v11085)
  t131 = concat(extract<63:8>(v10371), ((v11250 == 1) ? 0x1 : 0x0))
  t132 = (v11260 ^ v11258)
  t133 = (v11262 * v11258)
  t134 = (v11273 >> 0x3c)
  t135 = (v11282 >> 0x20)
  t136 = (v11284 >> (zext<64>(extract<7:0>(v11275)) & 0x3f))
  t137 = (v11291 ^ v11269)
  t138 = (v11298 * v11258)
  t139 = (v11305 ^ v11085)
  t140 = zext<?>(v11316)
  t141 = concat(extract<63:8>(v11317), (((v11250 == 1) ? 0x1 : 0x0) & ((v11173 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, ((v11334 == 1) ? 0x1 : 0x0))
  t143 = zext<?>(v11348)
  t144 = zext<?>(v11351)
  t145 = zext<?>(v11382)
  t146 = zext<?>(v11399)
  t147 = zext<?>(v11423)
  t148 = zext<?>(v11431)
  t149 = zext<?>(v11439)
  t150 = zext<?>(v11458)
  t151 = (v11147 + v10951)
  t152 = zext<?>(v11474)
  t153 = (v11482 - v11466)
  t154 = (v11484 * v11475)
  t155 = (v11507 - v11466)
  t156 = (v11509 - v11492)
  t157 = (v11912 - v11466)
  t158 = (v11914 - v11492)
  t159 = (v11922 - v11799)
  t160 = (v11938 + v11930)
  t161 = (v11466 + v3170)
  t162 = (v11948 + v11492)
  t163 = (v11956 + v11799)
  t164 = (v11964 + v11998)
  t165 = (v12029 + v12027)
  t166 = (v12031 * v10207)
  t167 = (v12037 | v10312)
  t168 = (v12057 * v12029)
  t169 = (v12059 - v12033)
  t170 = (v12063 + v12027)
  t171 = (v12071 * v12039)
  t172 = (v12079 + v12033)
  t173 = (v12100 - v12083)
  t174 = (v12102 + v12093)
  t175 = (v12118 - v12083)
  t176 = (v12132 * v12029)
  t177 = (v12027 - v12083)
  t178 = (v12134 + v12138)
  t179 = (v12146 - v12128)
  t180 = (v12154 * v11475)
  t181 = (v12110 - v12128)
  t182 = (v12166 - v12162)
  t183 = (v12182 + v12174)
  t184 = (v12138 + v12029)
  t185 = (v12192 - v12128)
  t186 = (v12128 + v12083)
  t187 = (v12200 - v12162)
  t188 = (v12208 + v12162)
  t189 = (v12216 - v12232)
  t190 = (v12224 + v12232)
  t191 = (v12252 + v12244)
  t192 = concat(0x0, ((v10425 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, (((v10425 == 1) ? 0x1 : 0x0) & ((v10509 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, ((((v10425 == 1) ? 0x1 : 0x0) & ((v10509 == 1) ? 0x1 : 0x0)) & ((v10343 == 1) ? 0x1 : 0x0)))
  t195 = zext<?>(v12345)
  t196 = zext<?>(v12348)
  t197 = zext<?>(v12358)
  t198 = zext<?>(v12649)
  t199 = concat(extract<63:8>(v12650), (((v11334 == 1) ? 0x1 : 0x0) & ((v11250 == 1) ? 0x1 : 0x0)))
  t200 = zext<?>(v12660)
  t201 = zext<?>(v12663)
  t202 = zext<?>(v12666)
  t203 = zext<?>(v12697)
  t204 = zext<?>(v12714)
  t205 = zext<?>(v12722)
  t206 = zext<?>(v12730)
  t207 = zext<?>(v12738)
  t208 = zext<?>(v12755)
  t209 = zext<?>(v12763)
  t210 = (v12952 - v12950)
  t211 = (v12968 * v12950)
  t212 = (v12950 + v12964)
  t213 = (v12970 - v12964)
  t214 = (v13015 | v10338)
  t215 = concat(extract<63:8>(v12996), 0x0)
  t216 = zext<?>(v13026)
  t217 = concat(extract<63:8>(v13027), 0x92)
  t218 = (v13017 | v10504)
  t219 = concat(extract<63:8>(v13036), ((v13041 == 0) ? 0x1 : 0x0))
  t220 = concat(extract<63:8>(v13036), (((v13041 == 0) ? 0x1 : 0x0) & 0x92))
  t221 = zext<?>(v13082)
  t222 = (v13074 | v13083)
  t223 = (v13085 | v13092)
  t224 = (v13101 * v13094)
  t225 = (v13107 + v13103)
  t226 = (v13130 * v13132)
  t227 = (v13140 * v13132)
  t228 = (v13148 * v13146)
  t229 = (v13150 + v13134)
  t230 = (v13142 * v13128)
  t231 = (v13166 * v13132)
  t232 = (v13168 + v13162)
  t233 = (v13154 + v13180)
  t234 = (v13162 - v13180)
  t235 = (v13200 * v13132)
  t236 = (v13146 * v13132)
  t237 = (v13210 * v13132)
  t238 = (v13202 + v13192)
  t239 = (v13206 + v13192)
  t240 = (v13212 + v13192)
  t241 = (v13216 * v13092)
  t242 = (v13184 + v13240)
  t243 = (v13224 - v13240)
  t244 = (v13232 - v13240)
  t245 = (v13244 + v13268)
  t246 = (v13260 - v13268)
  t247 = (v13340 | v10207)
  t248 = (v13342 * v13332)
  t249 = (v13355 - v13349)
  t250 = (v13373 + v13371)
  t251 = (v13332 - v13349)
  t252 = (v13387 - v13383)
  t253 = (v13063 | v13092)
  t254 = (v13403 * v13395)
  t255 = (v13349 + v13313)
  t256 = (v13414 + v13383)
  t257 = (v13430 + v13422)
  t258 = (v13432 + v13410)
  t259 = (v13459 * v13094)
  t260 = (v13465 + v13461)
  t261 = (v13467 * v3343)
  t262 = (v18974 * v18982)
  t263 = (v18966 * v18982)
  t264 = (v18884 + v18988)
  t265 = ((v18892 + v18984) + zext<?>(v18994))
  t266 = (v19107 - v18988)
  t267 = (v19082 - (v18984 + zext<?>(v19111)))
  t268 = (v19137 + v19000)
  t269 = ((v19133 + v19002) + zext<?>(v19143))
  t270 = concat(extract<63:8>(v19141), 0x92)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2054)
  t286 = extract<55:48>(v2054)
  t287 = extract<47:40>(v2054)
  t288 = extract<39:32>(v2054)
  t289 = extract<31:24>(v2054)
  t290 = extract<23:16>(v2054)
  t291 = extract<15:8>(v2054)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2051)
  t307 = extract<55:48>(v2051)
  t308 = extract<47:40>(v2051)
  t309 = extract<39:32>(v2051)
  t310 = extract<31:24>(v2051)
  t311 = extract<23:16>(v2051)
  t312 = extract<15:8>(v2051)
  t313 = extract<63:56>(v2053)
  t314 = extract<55:48>(v2053)
  t315 = extract<47:40>(v2053)
  t316 = extract<39:32>(v2053)
  t317 = extract<31:24>(v2053)
  t318 = extract<23:16>(v2053)
  t319 = extract<15:8>(v2053)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v2403)
  t335 = extract<55:48>(v2403)
  t336 = extract<47:40>(v2403)
  t337 = extract<39:32>(v2403)
  t338 = extract<31:24>(v2403)
  t339 = extract<23:16>(v2403)
  t340 = extract<15:8>(v2403)
  t341 = extract<63:56>(v2059)
  t342 = extract<55:48>(v2059)
  t343 = extract<47:40>(v2059)
  t344 = extract<39:32>(v2059)
  t345 = extract<31:24>(v2059)
  t346 = extract<23:16>(v2059)
  t347 = extract<15:8>(v2059)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2908)
  t356 = extract<55:48>(v2908)
  t357 = extract<47:40>(v2908)
  t358 = extract<39:32>(v2908)
  t359 = extract<31:24>(v2908)
  t360 = extract<23:16>(v2908)
  t361 = extract<15:8>(v2908)
  t362 = extract<63:56>(v3183)
  t363 = extract<55:48>(v3183)
  t364 = extract<47:40>(v3183)
  t365 = extract<39:32>(v3183)
  t366 = extract<31:24>(v3183)
  t367 = extract<23:16>(v3183)
  t368 = extract<15:8>(v3183)
  t369 = extract<63:56>(v3222)
  t370 = extract<55:48>(v3222)
  t371 = extract<47:40>(v3222)
  t372 = extract<39:32>(v3222)
  t373 = extract<31:24>(v3222)
  t374 = extract<23:16>(v3222)
  t375 = extract<15:8>(v3222)
  t376 = extract<63:56>(v3265)
  t377 = extract<55:48>(v3265)
  t378 = extract<47:40>(v3265)
  t379 = extract<39:32>(v3265)
  t380 = extract<31:24>(v3265)
  t381 = extract<23:16>(v3265)
  t382 = extract<15:8>(v3265)
  t383 = extract<63:56>(v3291)
  t384 = extract<55:48>(v3291)
  t385 = extract<47:40>(v3291)
  t386 = extract<39:32>(v3291)
  t387 = extract<31:24>(v3291)
  t388 = extract<23:16>(v3291)
  t389 = extract<15:8>(v3291)
  t390 = extract<63:56>(v3304)
  t391 = extract<55:48>(v3304)
  t392 = extract<47:40>(v3304)
  t393 = extract<39:32>(v3304)
  t394 = extract<31:24>(v3304)
  t395 = extract<23:16>(v3304)
  t396 = extract<15:8>(v3304)
  t397 = extract<63:56>(v3343)
  t398 = extract<55:48>(v3343)
  t399 = extract<47:40>(v3343)
  t400 = extract<39:32>(v3343)
  t401 = extract<31:24>(v3343)
  t402 = extract<23:16>(v3343)
  t403 = extract<15:8>(v3343)
  t404 = extract<63:56>(v3395)
  t405 = extract<55:48>(v3395)
  t406 = extract<47:40>(v3395)
  t407 = extract<39:32>(v3395)
  t408 = extract<31:24>(v3395)
  t409 = extract<23:16>(v3395)
  t410 = extract<15:8>(v3395)
  t411 = extract<63:56>(v3434)
  t412 = extract<55:48>(v3434)
  t413 = extract<47:40>(v3434)
  t414 = extract<39:32>(v3434)
  t415 = extract<31:24>(v3434)
  t416 = extract<23:16>(v3434)
  t417 = extract<15:8>(v3434)
  t418 = extract<63:56>(v10041)
  t419 = extract<55:48>(v10041)
  t420 = extract<47:40>(v10041)
  t421 = extract<39:32>(v10041)
  t422 = extract<31:24>(v10041)
  t423 = extract<23:16>(v10041)
  t424 = extract<15:8>(v10041)
  t425 = (v10136 - v10143)
  t426 = (extract<31:0>(v10162) & extract<31:0>(v10083))
  t427 = extract<63:56>(v10207)
  t428 = extract<55:48>(v10207)
  t429 = extract<47:40>(v10207)
  t430 = extract<39:32>(v10207)
  t431 = extract<31:24>(v10206)
  t432 = extract<23:16>(v10206)
  t433 = extract<15:8>(v10206)
  t434 = extract<63:56>(v10338)
  t435 = extract<55:48>(v10338)
  t436 = extract<47:40>(v10338)
  t437 = extract<39:32>(v10338)
  t438 = extract<31:24>(v10338)
  t439 = extract<23:16>(v10338)
  t440 = extract<15:8>(v10338)
  t441 = extract<63:56>(v10420)
  t442 = extract<55:48>(v10420)
  t443 = extract<47:40>(v10420)
  t444 = extract<39:32>(v10420)
  t445 = extract<31:24>(v10420)
  t446 = extract<23:16>(v10420)
  t447 = extract<15:8>(v10420)
  t448 = ((v10425 == 1) ? 0x1 : 0x0)
  t449 = extract<63:56>(v10504)
  t450 = extract<55:48>(v10504)
  t451 = extract<47:40>(v10504)
  t452 = extract<39:32>(v10504)
  t453 = extract<31:24>(v10504)
  t454 = extract<23:16>(v10504)
  t455 = extract<15:8>(v10504)
  t456 = ((v10509 == 1) ? 0x1 : 0x0)
  t457 = extract<63:56>(v10577)
  t458 = extract<55:48>(v10577)
  t459 = extract<47:40>(v10577)
  t460 = extract<39:32>(v10577)
  t461 = extract<31:24>(v10577)
  t462 = extract<23:16>(v10577)
  t463 = extract<15:8>(v10577)
  t464 = extract<31:0>(v10438)
  t465 = ((((v10425 == 1) ? 0x1 : 0x0) & ((v10343 == 1) ? 0x1 : 0x0)) & ((v10509 == 1) ? 0x1 : 0x0))
  t466 = zext<?>(v10924)
  t467 = (v10925 & 0x1)
  t468 = extract<63:56>(v10929)
  t469 = extract<55:48>(v10929)
  t470 = extract<47:40>(v10929)
  t471 = extract<39:32>(v10929)
  t472 = extract<31:24>(v10928)
  t473 = extract<23:16>(v10928)
  t474 = extract<15:8>(v10928)
  t475 = (v11151 - v11158)
  t476 = extract<31:0>(v11175)
  t477 = (v11235 - v11242)
  t478 = extract<31:0>(v11252)
  t479 = (v11309 - v11326)
  t480 = ((v11334 == 1) ? 0x1 : 0x0)
  t481 = extract<31:0>(v11338)
  t482 = (((v11250 == 1) ? 0x1 : 0x0) & ((v11173 == 1) ? 0x1 : 0x0))
  t483 = zext<?>(v11347)
  t484 = (v11348 & extract<31:0>(v11338))
  t485 = (v11351 | 0x1)
  t486 = (0x1 | v11382)
  t487 = (v11399 | 0x1)
  t488 = (v11423 | 0x1)
  t489 = (v11431 | 0x1)
  t490 = (0x1 | v11439)
  t491 = (v11458 & 0x1)
  t492 = extract<63:56>(v11475)
  t493 = extract<55:48>(v11475)
  t494 = extract<47:40>(v11475)
  t495 = extract<39:32>(v11475)
  t496 = extract<31:24>(v11474)
  t497 = extract<23:16>(v11474)
  t498 = extract<15:8>(v11474)
  t499 = extract<63:56>(v12008)
  t500 = extract<55:48>(v12008)
  t501 = extract<47:40>(v12008)
  t502 = extract<39:32>(v12008)
  t503 = extract<31:24>(v12008)
  t504 = extract<23:16>(v12008)
  t505 = extract<15:8>(v12008)
  t506 = extract<63:56>(v12039)
  t507 = extract<55:48>(v12039)
  t508 = extract<47:40>(v12039)
  t509 = extract<39:32>(v12039)
  t510 = extract<31:24>(v12039)
  t511 = extract<23:16>(v12039)
  t512 = extract<15:8>(v12039)
  t513 = extract<63:56>(v12266)
  t514 = extract<55:48>(v12266)
  t515 = extract<47:40>(v12266)
  t516 = extract<39:32>(v12266)
  t517 = extract<31:24>(v12266)
  t518 = extract<23:16>(v12266)
  t519 = extract<15:8>(v12266)
  t520 = ((((v10425 == 1) ? 0x1 : 0x0) & ((v10509 == 1) ? 0x1 : 0x0)) & ((v10343 == 1) ? 0x1 : 0x0))
  t521 = zext<?>(v12344)
  t522 = (v12345 | 0x2b84b393)
  t523 = (v12348 & 0x1)
  t524 = extract<63:56>(v12359)
  t525 = extract<55:48>(v12359)
  t526 = extract<47:40>(v12359)
  t527 = extract<39:32>(v12359)
  t528 = extract<31:24>(v12358)
  t529 = extract<23:16>(v12358)
  t530 = extract<15:8>(v12358)
  t531 = (((v11334 == 1) ? 0x1 : 0x0) & ((v11250 == 1) ? 0x1 : 0x0))
  t532 = zext<?>(v12659)
  t533 = (v12663 & v12660)
  t534 = (v12666 | 0x1)
  t535 = (0x1 | v12697)
  t536 = (v12714 | 0x1)
  t537 = (v12722 | 0x1)
  t538 = (v12730 | 0x1)
  t539 = (0x1 | v12738)
  t540 = (v12755 & 0x1)
  t541 = extract<63:56>(v12764)
  t542 = extract<55:48>(v12764)
  t543 = extract<47:40>(v12764)
  t544 = extract<39:32>(v12764)
  t545 = extract<31:24>(v12763)
  t546 = extract<23:16>(v12763)
  t547 = extract<15:8>(v12763)
  t548 = extract<63:56>(v12996)
  t549 = extract<55:48>(v12996)
  t550 = extract<47:40>(v12996)
  t551 = extract<39:32>(v12996)
  t552 = extract<31:24>(v12996)
  t553 = extract<23:16>(v12996)
  t554 = extract<15:8>(v12996)
  t555 = extract<31:0>(v13024)
  t556 = (((v13041 == 0) ? 0x1 : 0x0) & 0x92)
  t557 = zext<?>(v13081)
  t558 = extract<63:56>(v13109)
  t559 = extract<55:48>(v13109)
  t560 = extract<47:40>(v13109)
  t561 = extract<39:32>(v13109)
  t562 = extract<31:24>(v13109)
  t563 = extract<23:16>(v13109)
  t564 = extract<15:8>(v13109)
  t565 = extract<63:56>(v13292)
  t566 = extract<55:48>(v13292)
  t567 = extract<47:40>(v13292)
  t568 = extract<39:32>(v13292)
  t569 = extract<31:24>(v13292)
  t570 = extract<23:16>(v13292)
  t571 = extract<15:8>(v13292)
  t572 = extract<63:56>(v13440)
  t573 = extract<55:48>(v13440)
  t574 = extract<47:40>(v13440)
  t575 = extract<39:32>(v13440)
  t576 = extract<31:24>(v13440)
  t577 = extract<23:16>(v13440)
  t578 = extract<15:8>(v13440)
  t579 = extract<63:56>(v13475)
  t580 = extract<55:48>(v13475)
  t581 = extract<47:40>(v13475)
  t582 = extract<39:32>(v13475)
  t583 = extract<31:24>(v13475)
  t584 = extract<23:16>(v13475)
  t585 = extract<15:8>(v13475)
  t586 = extract<63:56>(v19141)
  t587 = extract<55:48>(v19141)
  t588 = extract<47:40>(v19141)
  t589 = extract<39:32>(v19141)
  t590 = extract<31:24>(v19141)
  t591 = extract<23:16>(v19141)
  t592 = extract<15:8>(v19141)
  t593 = extract<63:56>(v19160)
  t594 = extract<55:48>(v19160)
  t595 = extract<47:40>(v19160)
  t596 = extract<39:32>(v19160)
  t597 = extract<31:24>(v19160)
  t598 = extract<23:16>(v19160)
  t599 = extract<15:8>(v19160)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14223f932: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426308cc: mov rbp, rsp
    rbp = v2770;

    // 0x1426308cf: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x1426308d6: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1426308de: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142630921: mov rax, rdx
    rax = v2840;

    // 0x142630924: mov r10, rdx
    r10 = v2840;

    // 0x14263093b: imul rdx, rsi
    rdx = v2873;

    // 0x14263093f: mov rdi, rsi
    rdi = v2836;

    // 0x142630953: add rax, qword ptr [r12 + 0x50]
    rax = t1;

    // 0x14263096f: mov rax, r10
    rax = v2850;

    // 0x142630982: imul rsi, rdi
    rsi = v2956;

    // 0x142630999: mov rsi, r10
    rsi = v2850;

    // 0x1426309b0: imul r10, rdi
    r10 = v3005;

    // 0x1426309be: mov rsi, r8
    rsi = v2794;

    // 0x142630a07: imul rdi, r14
    rdi = v3112;

    // 0x142630a3b: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x142630a46: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142630a6a: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x142630a92: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142630aa1: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x142630ab0: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142630abf: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x142630ace: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142630af8: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142630b34: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142630b61: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142630b9d: mov rax, qword ptr [rbp - 0x18]
    rax = v3005;

    // 0x142630ba7: mov rcx, rax
    rcx = v3504;

    // 0x142630bcb: mov r15, qword ptr [rbp - 0x60]
    r15 = v3157;

    // 0x142630bcf: imul rcx, r15
    rcx = v3512;

    // 0x142630bd7: mov r9, rsi
    r9 = v3382;

    // 0x142630bda: sub r9, r11
    r9 = v3587;

    // 0x142630bdd: mov r10, r8
    r10 = v3369;

    // 0x142630be0: sbb r10, rbx
    r10 = v3597;

    // 0x142630bf2: add r9, r11
    r9 = v3248;

    // 0x142630c10: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2794;

    // 0x142630c17: mov rax, qword ptr [rbp - 0x30]
    rax = v2840;

    // 0x142630c1b: mov rcx, rax
    rcx = v3674;

    // 0x142630c37: imul rdx, rcx
    rdx = v3688;

    // 0x142630c3b: mov r11, rcx
    r11 = v3705;

    // 0x142630c55: mov rcx, rax
    rcx = v3674;

    // 0x142630c58: mov rsi, rax
    rsi = v3674;

    // 0x142630c6b: imul rdx, r11
    rdx = v3763;

    // 0x142630c6f: mov rax, r11
    rax = v3711;

    // 0x142630c89: mov rcx, rsi
    rcx = v3751;

    // 0x142630c8f: mov rsi, rdx
    rsi = v3806;

    // 0x142630c9f: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3330;

    // 0x142630ca6: mov rcx, r13
    rcx = v3835;

    // 0x142630cb7: mov rbx, r13
    rbx = v3835;

    // 0x142630cc7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3317;

    // 0x142630ccb: mov rbx, rdx
    rbx = v3892;

    // 0x142630ce7: mov rbx, r13
    rbx = v3835;

    // 0x142630cfa: mov r14, r13
    r14 = v3835;

    // 0x142630d01: or r14, rbx
    r14 = v3964;

    // 0x142630d04: mov rcx, r13
    rcx = v3835;

    // 0x142630d23: or r14, rcx
    r14 = v4007;

    // 0x142630d26: mov rcx, rdx
    rcx = v3892;

    // 0x142630d45: or r14, rcx
    r14 = v4050;

    // 0x142630d48: mov rcx, r13
    rcx = v3835;

    // 0x142630d4f: mov r15, rcx
    r15 = v4075;

    // 0x142630d63: or r14, rcx
    r14 = v4084;

    // 0x142630d66: imul r11, rax
    r11 = v3827;

    // 0x142630d6a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x142630d6e: mov rax, rsi
    rax = v3823;

    // 0x142630d7e: mov rsi, r14
    rsi = v4100;

    // 0x142630d81: xor r14, rbx
    r14 = v4123;

    // 0x142630d88: mov rcx, r14
    rcx = v4134;

    // 0x142630d96: mov r12, r14
    r12 = v4134;

    // 0x142630db8: mov rbx, rsi
    rbx = v4125;

    // 0x142630dbb: xor rbx, r11
    rbx = v4204;

    // 0x142630dc2: mov rcx, rbx
    rcx = v4215;

    // 0x142630dc9: mov r14, rbx
    r14 = v4215;

    // 0x142630dda: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x142630e34: mov rax, r14
    rax = v4251;

    // 0x142630e51: punpcklqdq xmm1, xmm0
    zmm1 = 0x0;

    // 0x142630e74: mov r10, rsi
    r10 = v4125;

    // 0x142630e77: xor r10, r9
    r10 = v4399;

    // 0x142630e7e: mov rcx, r10
    rcx = v4421;

    // 0x142630e85: mov r11, r10
    r11 = v4421;

    // 0x142630e8f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3551;

    // 0x142630e93: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3572;

    // 0x142630ea3: mov rdx, rax
    rdx = v4363;

    // 0x142630ed5: xor rsi, rax
    rsi = v4532;

    // 0x142630edc: mov rcx, rsi
    rcx = v4541;

    // 0x142630ee3: mov r9, rsi
    r9 = v4541;

    // 0x142630f33: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3317;

    // 0x142630f37: mov r10, rcx
    r10 = v4638;

    // 0x142630f45: mov rax, rcx
    rax = v4638;

    // 0x142630f48: mov r14, rcx
    r14 = v4638;

    // 0x142630f64: mov rax, r13
    rax = v3835;

    // 0x142630fa2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x142630fb6: mov r9, rdi
    r9 = v4625;

    // 0x142630fc9: or r10, rcx
    r10 = v4846;

    // 0x142630fe0: mov r15, r9
    r15 = v4825;

    // 0x142631021: mov rdi, r8
    rdi = v4988;

    // 0x14263103f: mov rdi, r14
    rdi = v4662;

    // 0x1426310ec: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4174;

    // 0x142631113: mov r12, qword ptr [rbp - 0x180]
    r12 = v3382;

    // 0x142631127: mov rax, rcx
    rax = v5349;

    // 0x14263112a: mov r8, rcx
    r8 = v5349;

    // 0x14263113e: or r10, rax
    r10 = v5364;

    // 0x142631141: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x14263119d: or r10, rax
    r10 = v5514;

    // 0x1426311aa: mov rdx, r10
    rdx = v5521;

    // 0x1426311b4: mov rcx, rdx
    rcx = v5539;

    // 0x1426311bb: mov rdi, rdx
    rdi = v5539;

    // 0x1426311c2: shr rdi, cl
    rdi = v5554;

    // 0x1426311c8: mov r8, rdi
    r8 = v5568;

    // 0x1426311d5: mov rdi, r10
    rdi = v5521;

    // 0x1426311df: mov rcx, rdi
    rcx = v5588;

    // 0x1426311e6: mov r14, rdi
    r14 = v5588;

    // 0x1426311fe: mov r13, r8
    r13 = v5617;

    // 0x14263122a: mov rdx, r10
    rdx = v5521;

    // 0x142631234: mov rcx, rdx
    rcx = v5691;

    // 0x14263123b: mov rdi, rdx
    rdi = v5691;

    // 0x14263127b: mov rdx, r10
    rdx = v5521;

    // 0x142631285: mov rcx, rdx
    rcx = v5795;

    // 0x14263128c: mov rdi, rdx
    rdi = v5795;

    // 0x142631293: shr rdi, cl
    rdi = v5810;

    // 0x1426312c6: mov r15, qword ptr [rbp - 0x188]
    r15 = v3369;

    // 0x1426312cd: mov rax, r15
    rax = v5883;

    // 0x1426312d9: mov rsi, r9
    rsi = v5415;

    // 0x1426312ea: mov rcx, r15
    rcx = v5883;

    // 0x1426312f1: mov rdi, r9
    rdi = v5415;

    // 0x142631311: mov rdx, r15
    rdx = v5883;

    // 0x14263131d: mov rdi, r9
    rdi = v5415;

    // 0x14263134c: mov rcx, r9
    rcx = v5415;

    // 0x142631373: mov rcx, r15
    rcx = v5883;

    // 0x14263137a: mov rax, r9
    rax = v5415;

    // 0x1426313a1: mov rcx, r15
    rcx = v5883;

    // 0x1426313a8: mov rdi, r9
    rdi = v5415;

    // 0x1426313dd: mov rcx, r12
    rcx = v5335;

    // 0x1426313e4: mov rax, rbx
    rax = v5339;

    // 0x142631406: mov rcx, r12
    rcx = v5335;

    // 0x142631411: mov rdx, rbx
    rdx = v5339;

    // 0x142631448: mov rcx, r15
    rcx = v5883;

    // 0x142631454: mov rdx, r9
    rdx = v5415;

    // 0x142631460: mov rdi, rdx
    rdi = v6527;

    // 0x142631467: or r8, rcx
    r8 = v6539;

    // 0x14263147a: mov rdx, r9
    rdx = v5415;

    // 0x1426314a4: or r8, rax
    r8 = v6625;

    // 0x1426314b8: mov rcx, rdi
    rcx = v6674;

    // 0x1426314cc: or r8, rcx
    r8 = v6678;

    // 0x142631510: or r8, rax
    r8 = v6797;

    // 0x14263153b: or r8, rcx
    r8 = v6856;

    // 0x142631578: mov rcx, r12
    rcx = v5335;

    // 0x14263157f: mov rax, rbx
    rax = v5339;

    // 0x14263158b: mov rcx, rsi
    rcx = v6996;

    // 0x14263159f: or r8, rcx
    r8 = v7009;

    // 0x1426315a6: mov rcx, r12
    rcx = v5335;

    // 0x1426315ad: mov rdx, rbx
    rdx = v5339;

    // 0x1426315e5: or r8, rax
    r8 = v7128;

    // 0x1426315f2: mov rdi, r8
    rdi = v7135;

    // 0x1426315fc: mov rcx, rdi
    rcx = v7153;

    // 0x142631603: mov rax, rdi
    rax = v7153;

    // 0x14263161a: mov r14, r8
    r14 = v7135;

    // 0x142631624: mov rcx, r14
    rcx = v7200;

    // 0x14263162b: mov rsi, r14
    rsi = v7200;

    // 0x142631662: mov rdx, r8
    rdx = v7135;

    // 0x14263166c: mov rcx, rdx
    rcx = v7288;

    // 0x142631673: mov rdi, rdx
    rdi = v7288;

    // 0x1426316ae: mov rdx, r8
    rdx = v7135;

    // 0x1426316b8: mov rcx, rdx
    rcx = v7387;

    // 0x1426316bf: mov rdi, rdx
    rdi = v7387;

    // 0x14263176f: mov rcx, r12
    rcx = v5335;

    // 0x14263177b: mov rdx, rbx
    rdx = v5339;

    // 0x1426317a7: mov r14, rbx
    r14 = v5339;

    // 0x1426317d1: mov r14, qword ptr [rbp - 0x38]
    r14 = v4892;

    // 0x14263184f: mov r14, rbx
    r14 = v5339;

    // 0x14263188c: mov rax, r14
    rax = v8136;

    // 0x1426318a0: or rsi, rax
    rsi = v8149;

    // 0x1426318ac: mov rax, r15
    rax = v5883;

    // 0x1426318e4: or rsi, rax
    rsi = v8246;

    // 0x1426318f3: mov rax, rdx
    rax = v8297;

    // 0x142631907: or rsi, rax
    rsi = v8310;

    // 0x14263194c: or rsi, rax
    rsi = v8398;

    // 0x14263194f: mov rcx, r12
    rcx = v5335;

    // 0x142631956: mov rax, rbx
    rax = v5339;

    // 0x142631964: mov rcx, rdx
    rcx = v8460;

    // 0x142631978: or rsi, rcx
    rsi = v8473;

    // 0x1426319be: or rsi, rax
    rsi = v8575;

    // 0x1426319cb: mov r9, rsi
    r9 = v8602;

    // 0x1426319d5: mov rcx, r9
    rcx = v8620;

    // 0x1426319dc: mov rax, r9
    rax = v8620;

    // 0x1426319e3: shr rax, cl
    rax = v8635;

    // 0x1426319f3: mov r11, rsi
    r11 = v8602;

    // 0x1426319fd: mov rcx, r11
    rcx = v8667;

    // 0x142631a04: mov rdx, r11
    rdx = v8667;

    // 0x142631a1c: mov r11, rdx
    r11 = v8707;

    // 0x142631a3e: mov rdi, rsi
    rdi = v8602;

    // 0x142631a48: mov rcx, rdi
    rcx = v8757;

    // 0x142631a4f: mov r9, rdi
    r9 = v8757;

    // 0x142631a63: mov r14, r11
    r14 = v8718;

    // 0x142631a91: mov r9, rsi
    r9 = v8602;

    // 0x142631a9b: mov rcx, r9
    rcx = v8856;

    // 0x142631aa2: mov r11, r9
    r11 = v8856;

    // 0x142631ae1: mov rax, qword ptr [rbp - 0x18]
    rax = v7363;

    // 0x142631af2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4296;

    // 0x142631af6: mov r9, qword ptr [rbp - 0x198]
    r9 = v4317;

    // 0x142631b01: imul rcx, rdi
    rcx = v8987;

    // 0x142631b05: mov r12, qword ptr [rbp - 0x30]
    r12 = v2840;

    // 0x142631b0f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4276;

    // 0x142631b16: mov r10, qword ptr [rbp - 0x58]
    r10 = v2792;

    // 0x142631b20: mov r11, qword ptr [rbp - 0x68]
    r11 = v3711;

    // 0x142631b24: imul r9, r11
    r9 = v9003;

    // 0x142631b3c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2794;

    // 0x142631b54: imul rdx, rdi
    rdx = v9077;

    // 0x142631b5e: imul r9, r11
    r9 = v9091;

    // 0x142631b7c: mov rax, r15
    rax = v9058;

    // 0x142631b82: mov r11, r12
    r11 = v8993;

    // 0x142631bb2: mov rbx, r9
    rbx = v9161;

    // 0x142631bb5: mov r13, qword ptr [rbp - 0x20]
    r13 = v2836;

    // 0x142631bb9: imul rbx, r13
    rbx = v9196;

    // 0x142631bd0: imul r14, rdi
    r14 = v9188;

    // 0x142631be0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3072;

    // 0x142631be7: imul r12, r15
    r12 = v9234;

    // 0x142631bf1: imul r9, qword ptr [rbp - 0x60]
    r9 = v9272;

    // 0x142631c1a: mov r12, rax
    r12 = v9140;

    // 0x142631c2d: mov r14, qword ptr [rbp - 0x210]
    r14 = v3252;

    // 0x142631c44: imul rbx, r15
    rbx = v9341;

    // 0x142631c48: mov rax, r15
    rax = v9266;

    // 0x142631c86: mov r10, r12
    r10 = v9329;

    // 0x142631c8c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2840;

    // 0x142631cad: mov r15, qword ptr [rbp - 0x28]
    r15 = v4296;

    // 0x142631cc1: imul rbx, rdi
    rbx = v9483;

    // 0x142631cc5: imul r12, r13
    r12 = v9454;

    // 0x142631cdf: imul rdi, rax
    rdi = v9525;

    // 0x142631d03: mov r15, qword ptr [rbp - 0x58]
    r15 = v2792;

    // 0x142631d0d: mov r13, qword ptr [rbp - 0x60]
    r13 = v3157;

    // 0x142631d11: imul r11, r13
    r11 = v9564;

    // 0x142631d1f: mov r11, qword ptr [rbp - 0x90]
    r11 = v2986;

    // 0x142631d43: mov rdi, r14
    rdi = v9349;

    // 0x142631d4f: imul r9, rax
    r9 = v9627;

    // 0x142631d6a: imul rcx, r13
    rcx = v9684;

    // 0x142631d82: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3183;

    // 0x142631d89: mov r11, r15
    r11 = v9725;

    // 0x142631d8c: xor r11, r9
    r11 = t2;

    // 0x142631d8f: imul r11, r9
    r11 = t3;

    // 0x142631d93: mov rcx, r11
    rcx = v9736;

    // 0x142631d96: shr rcx, 0x3c
    rcx = t4;

    // 0x142631d9a: mov rdi, r11
    rdi = v9736;

    // 0x142631d9d: shr rdi, 0x20
    rdi = t5;

    // 0x142631da1: shr rdi, cl
    rdi = t6;

    // 0x142631dae: mov r14, r15
    r14 = v9725;

    // 0x142631db1: xor r14, rbx
    r14 = t7;

    // 0x142631db4: imul r14, rbx
    r14 = t8;

    // 0x142631db8: mov rcx, r14
    rcx = v9776;

    // 0x142631dbb: shr rcx, 0x3c
    rcx = t9;

    // 0x142631dbf: mov r12, r14
    r12 = v9776;

    // 0x142631dc2: shr r12, 0x20
    r12 = t10;

    // 0x142631dc6: shr r12, cl
    r12 = t11;

    // 0x142631dc9: xor rdi, r11
    rdi = t12;

    // 0x142631dcc: imul rdi, r9
    rdi = t13;

    // 0x142631dd0: xor r12, r14
    r12 = t14;

    // 0x142631dd3: imul r12, rbx
    r12 = t15;

    // 0x142631de1: mov rbx, r15
    rbx = v9725;

    // 0x142631de4: xor rbx, r11
    rbx = t16;

    // 0x142631de7: imul rbx, r11
    rbx = t17;

    // 0x142631deb: mov rcx, rbx
    rcx = v9838;

    // 0x142631dee: shr rcx, 0x3c
    rcx = t18;

    // 0x142631df2: mov r9, rbx
    r9 = v9838;

    // 0x142631df5: shr r9, 0x20
    r9 = t19;

    // 0x142631df9: shr r9, cl
    r9 = t20;

    // 0x142631dfc: xor r9, rbx
    r9 = t21;

    // 0x142631dff: imul r9, r11
    r9 = t22;

    // 0x142631e03: xor r9, rdi
    r9 = t23;

    // 0x142631e10: mov rbx, r15
    rbx = v9725;

    // 0x142631e13: xor rbx, r11
    rbx = t24;

    // 0x142631e16: imul rbx, r11
    rbx = t25;

    // 0x142631e1a: mov rcx, rbx
    rcx = v9896;

    // 0x142631e1d: shr rcx, 0x3c
    rcx = t26;

    // 0x142631e21: mov r14, rbx
    r14 = v9896;

    // 0x142631e24: shr r14, 0x20
    r14 = t27;

    // 0x142631e28: shr r14, cl
    r14 = t28;

    // 0x142631e35: xor rcx, r9
    rcx = t29;

    // 0x142631e38: xor r14, rbx
    r14 = t30;

    // 0x142631e3b: imul r14, r11
    r14 = t31;

    // 0x142631e3f: xor r14, rdi
    r14 = t32;

    // 0x142631e4c: xor r9, r14
    r9 = t33;

    // 0x142631e8c: imul rdx, r13
    rdx = v9423;

    // 0x142631e97: xor r12, rdi
    r12 = t34;

    // 0x142631eab: add r11, r12
    r11 = t35;

    // 0x142631eb0: or r9, rcx
    r9 = t36;

    // 0x142631eb3: sete bl
    rbx = t37;

    // 0x142631ec0: mov r14, r15
    r14 = v9725;

    // 0x142631ec3: xor r14, r9
    r14 = t38;

    // 0x142631ec6: imul r14, r9
    r14 = t39;

    // 0x142631eca: mov rcx, r14
    rcx = v10096;

    // 0x142631ecd: shr rcx, 0x3c
    rcx = t40;

    // 0x142631ed1: mov r12, r14
    r12 = v10096;

    // 0x142631ed4: shr r12, 0x20
    r12 = t41;

    // 0x142631ed8: shr r12, cl
    r12 = t42;

    // 0x142631edb: xor r12, r14
    r12 = t43;

    // 0x142631ede: imul r12, r9
    r12 = t44;

    // 0x142631ee2: xor r12, rdi
    r12 = t45;

    // 0x142631ef4: sete dil
    rdi = t46;

    // 0x142631ef8: mov r14, rdi
    r14 = v10160;

    // 0x142631f05: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3304;

    // 0x142631f0c: mov r9, rdx
    r9 = v10166;

    // 0x142631f0f: xor r9, rdi
    r9 = t47;

    // 0x142631f12: imul r9, rdi
    r9 = t48;

    // 0x142631f16: mov rcx, r9
    rcx = v10177;

    // 0x142631f19: shr rcx, 0x3c
    rcx = t49;

    // 0x142631f1d: mov r13, r9
    r13 = v10177;

    // 0x142631f20: shr r13, 0x20
    r13 = t50;

    // 0x142631f24: shr r13, cl
    r13 = t51;

    // 0x142631f27: and r14d, ebx
    r14 = t52;

    // 0x142631f2e: xor r13, r9
    r13 = t53;

    // 0x142631f31: imul r13, rdi
    r13 = t54;

    // 0x142631f3f: mov r9, rdx
    r9 = v10166;

    // 0x142631f42: xor r9, rdi
    r9 = t55;

    // 0x142631f45: imul r9, rdi
    r9 = t56;

    // 0x142631f49: mov rcx, r9
    rcx = v10247;

    // 0x142631f4c: shr rcx, 0x3c
    rcx = t57;

    // 0x142631f50: mov rbx, r9
    rbx = v10247;

    // 0x142631f53: shr rbx, 0x20
    rbx = t58;

    // 0x142631f57: shr rbx, cl
    rbx = t59;

    // 0x142631f5a: xor rbx, r9
    rbx = t60;

    // 0x142631f5d: imul rbx, rdi
    rbx = t61;

    // 0x142631f61: imul r11, r14
    r11 = t62;

    // 0x142631f65: mov rax, qword ptr [rbp - 0x20]
    rax = v2836;

    // 0x142631f78: sub rdi, r11
    rdi = t63;

    // 0x142631f85: imul rdi, rcx
    rdi = v10304;

    // 0x142631f89: xor rbx, r13
    rbx = t64;

    // 0x142631f96: xor rcx, rbx
    rcx = t65;

    // 0x142631fae: mov rbx, rdx
    rbx = v10166;

    // 0x142631fb1: xor rbx, r9
    rbx = t66;

    // 0x142631fb4: imul rbx, r9
    rbx = t67;

    // 0x142631fb8: mov rcx, rbx
    rcx = v10371;

    // 0x142631fbb: shr rcx, 0x3c
    rcx = t68;

    // 0x142631fbf: mov r14, rbx
    r14 = v10371;

    // 0x142631fc2: shr r14, 0x20
    r14 = t69;

    // 0x142631fc6: shr r14, cl
    r14 = t70;

    // 0x142631fc9: xor r14, rbx
    r14 = t71;

    // 0x142631fcc: imul r14, r9
    r14 = t72;

    // 0x142631fd0: xor r14, r13
    r14 = t73;

    // 0x142631fdd: xor rcx, r14
    rcx = t74;

    // 0x142631fe7: sete bl
    rbx = t75;

    // 0x142631ff7: mov r14, rdx
    r14 = v10166;

    // 0x142631ffa: xor r14, r9
    r14 = t76;

    // 0x142631ffd: imul r14, r9
    r14 = t77;

    // 0x142632001: mov rcx, r14
    rcx = v10455;

    // 0x142632004: shr rcx, 0x3c
    rcx = t78;

    // 0x142632008: mov r12, r14
    r12 = v10455;

    // 0x14263200b: shr r12, 0x20
    r12 = t79;

    // 0x14263200f: shr r12, cl
    r12 = t80;

    // 0x142632012: xor r12, r14
    r12 = t81;

    // 0x142632015: imul r12, r9
    r12 = t82;

    // 0x142632019: xor r12, r13
    r12 = t83;

    // 0x142632026: xor rcx, r12
    rcx = t84;

    // 0x142632030: sete r9b
    r9 = t85;

    // 0x142632042: xor rdx, r14
    rdx = t86;

    // 0x142632045: imul rdx, r14
    rdx = t87;

    // 0x142632049: mov rcx, rdx
    rcx = v10537;

    // 0x14263204c: shr rcx, 0x3c
    rcx = t88;

    // 0x142632050: mov r12, rdx
    r12 = v10537;

    // 0x142632053: shr r12, 0x20
    r12 = t89;

    // 0x142632057: shr r12, cl
    r12 = t90;

    // 0x14263205a: xor r12, rdx
    r12 = t91;

    // 0x14263205d: imul r12, r14
    r12 = t92;

    // 0x142632061: xor r12, r13
    r12 = t93;

    // 0x14263206b: add rdi, r11
    rdi = t94;

    // 0x14263206e: mov r14, r12
    r14 = v10577;

    // 0x142632071: sub r14, rdi
    r14 = t95;

    // 0x14263207e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4125;

    // 0x142632085: xor rdx, r12
    rdx = v10613;

    // 0x14263208c: mov rcx, rdx
    rcx = v10624;

    // 0x142632093: mov r13, rdx
    r13 = v10624;

    // 0x1426320a7: add r11, r14
    r11 = t96;

    // 0x1426320c9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5521;

    // 0x1426320d7: mov rcx, rdx
    rcx = v10703;

    // 0x1426320de: mov r14, rdx
    r14 = v10703;

    // 0x1426320fc: mov rcx, r8
    rcx = v10748;

    // 0x142632103: mov r15, r8
    r15 = v10748;

    // 0x14263210a: shr r15, cl
    r15 = v10763;

    // 0x142632122: mov rcx, rsi
    rcx = v10790;

    // 0x142632129: mov rdx, rsi
    rdx = v10790;

    // 0x14263214b: mov r12, qword ptr [rbp - 0x10]
    r12 = v2794;

    // 0x142632175: mov rsi, rdx
    rsi = v10897;

    // 0x142632178: mov edx, ebx
    rdx = t97;

    // 0x14263217a: and dl, byte ptr [rbp - 0x68]
    rdx = t98;

    // 0x14263217d: and dl, r9b
    rdx = t99;

    // 0x142632180: movzx edx, dl
    rdx = t100;

    // 0x142632183: and edx, eax
    rdx = t101;

    // 0x14263218c: imul r11, rdx
    r11 = t102;

    // 0x142632190: add r11, rdi
    r11 = t103;

    // 0x142632193: mov rdx, r13
    rdx = v10674;

    // 0x142632196: sub rdx, r11
    rdx = t104;

    // 0x1426321a3: add r13, rdx
    r13 = t105;

    // 0x1426321a9: mov r14, rsi
    r14 = v10979;

    // 0x1426321bd: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3395;

    // 0x1426321c4: mov rdi, r15
    rdi = v10998;

    // 0x1426321c7: xor rdi, rsi
    rdi = t106;

    // 0x1426321ca: imul rdi, rsi
    rdi = t107;

    // 0x1426321ce: mov rcx, rdi
    rcx = v11009;

    // 0x1426321d1: shr rcx, 0x3c
    rcx = t108;

    // 0x1426321d5: mov rdx, rdi
    rdx = v11009;

    // 0x1426321d8: shr rdx, 0x20
    rdx = t109;

    // 0x1426321dc: shr rdx, cl
    rdx = t110;

    // 0x1426321df: xor rdx, rdi
    rdx = t111;

    // 0x1426321ec: mov r8, r15
    r8 = v10998;

    // 0x1426321ef: xor r8, rdi
    r8 = t112;

    // 0x1426321f2: imul r8, rdi
    r8 = t113;

    // 0x1426321f6: mov rcx, r8
    rcx = v11056;

    // 0x1426321f9: shr rcx, 0x3c
    rcx = t114;

    // 0x1426321fd: mov r10, r8
    r10 = v11056;

    // 0x142632200: shr r10, 0x20
    r10 = t115;

    // 0x142632204: shr r10, cl
    r10 = t116;

    // 0x142632207: imul rdx, rsi
    rdx = t117;

    // 0x14263220b: xor r10, r8
    r10 = t118;

    // 0x14263220e: imul r10, rdi
    r10 = t119;

    // 0x142632212: mov r9, r12
    r9 = v10851;

    // 0x142632221: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3072;

    // 0x14263222e: add r13, r14
    r13 = t120;

    // 0x142632238: imul r13, rax
    r13 = v11126;

    // 0x14263223c: xor r10, rdx
    r10 = t121;

    // 0x14263224e: sete al
    rax = t122;

    // 0x142632261: mov r8, r15
    r8 = v10998;

    // 0x142632264: xor r8, rdi
    r8 = t123;

    // 0x142632267: imul r8, rdi
    r8 = t124;

    // 0x14263226b: mov rcx, r8
    rcx = v11195;

    // 0x14263226e: shr rcx, 0x3c
    rcx = t125;

    // 0x142632272: mov r10, r8
    r10 = v11195;

    // 0x142632275: shr r10, 0x20
    r10 = t126;

    // 0x142632279: shr r10, cl
    r10 = t127;

    // 0x14263227c: xor r10, r8
    r10 = t128;

    // 0x14263227f: imul r10, rdi
    r10 = t129;

    // 0x142632283: xor r10, rdx
    r10 = t130;

    // 0x142632293: sete bl
    rbx = t131;

    // 0x1426322a6: mov rsi, r15
    rsi = v10998;

    // 0x1426322a9: xor rsi, rdi
    rsi = t132;

    // 0x1426322ac: imul rsi, rdi
    rsi = t133;

    // 0x1426322b0: mov rcx, rsi
    rcx = v11269;

    // 0x1426322b3: shr rcx, 0x3c
    rcx = t134;

    // 0x1426322b7: mov r8, rsi
    r8 = v11269;

    // 0x1426322ba: shr r8, 0x20
    r8 = t135;

    // 0x1426322be: shr r8, cl
    r8 = t136;

    // 0x1426322c1: xor r8, rsi
    r8 = t137;

    // 0x1426322c4: imul r8, rdi
    r8 = t138;

    // 0x1426322c8: xor r8, rdx
    r8 = t139;

    // 0x1426322cb: mov ecx, ebx
    rcx = t140;

    // 0x1426322cd: and cl, al
    rcx = t141;

    // 0x1426322e1: sete al
    rax = t142;

    // 0x1426322ea: movzx ecx, cl
    rcx = t143;

    // 0x1426322ed: and ecx, eax
    rcx = t144;

    // 0x1426322ef: or ecx, dword ptr [rbp - 0xc0]
    rcx = t144;

    // 0x142632301: or edx, ecx
    rdx = t144;

    // 0x142632303: or edx, dword ptr [rbp - 0x80]
    rdx = t145;

    // 0x14263230c: or ecx, edx
    rcx = t146;

    // 0x14263231a: or ecx, dword ptr [rbp - 4]
    rcx = t147;

    // 0x14263231d: or ecx, eax
    rcx = t148;

    // 0x14263231f: or ecx, dword ptr [rbp - 0x48]
    rcx = t149;

    // 0x142632322: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7363;

    // 0x14263232b: or ebx, ecx
    rbx = t150;

    // 0x14263232d: add r13, r11
    r13 = t151;

    // 0x142632330: and ebx, r12d
    rbx = t152;

    // 0x14263233d: sub rax, r13
    rax = t153;

    // 0x142632340: imul rax, rbx
    rax = t154;

    // 0x142632355: sub rdx, r13
    rdx = t155;

    // 0x142632358: sub rdx, rax
    rdx = t156;

    // 0x142632365: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3235;

    // 0x14263236c: mov r14, rsi
    r14 = v11527;

    // 0x142632376: mov rcx, r14
    rcx = v11538;

    // 0x14263237d: mov r11, r14
    r11 = v11538;

    // 0x142632391: mov r12, rsi
    r12 = v11527;

    // 0x14263239b: mov rcx, r12
    rcx = v11578;

    // 0x1426323a2: mov r8, r12
    r8 = v11578;

    // 0x1426323d4: mov r14, rsi
    r14 = v11527;

    // 0x1426323de: mov rcx, r14
    rcx = v11656;

    // 0x1426323e5: mov r15, r14
    r15 = v11656;

    // 0x142632410: mov r15, rsi
    r15 = v11527;

    // 0x14263241a: mov rcx, r15
    rcx = v11723;

    // 0x142632421: mov r12, r15
    r12 = v11723;

    // 0x142632448: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3157;

    // 0x142632453: imul rdx, r10
    rdx = v11517;

    // 0x142632457: mov r14, r10
    r14 = v11797;

    // 0x14263246b: mov r15, r10
    r15 = v11830;

    // 0x142632483: mov rcx, rsi
    rcx = v11854;

    // 0x14263248a: mov r11, rsi
    r11 = v11854;

    // 0x1426324a5: mov rcx, r11
    rcx = v11894;

    // 0x1426324a8: sub rcx, r13
    rcx = t157;

    // 0x1426324ab: sub rcx, rax
    rcx = t158;

    // 0x1426324ae: sub rcx, rdx
    rcx = t159;

    // 0x1426324bb: add r8, rcx
    r8 = t160;

    // 0x1426324be: add r13, qword ptr [rbp - 0x218]
    r13 = t161;

    // 0x1426324c5: add r13, rax
    r13 = t162;

    // 0x1426324c8: add r13, rdx
    r13 = t163;

    // 0x1426324d4: mov r11, rax
    r11 = v11974;

    // 0x1426324e8: add r13, rax
    r13 = t164;

    // 0x1426324eb: add r13, r8
    r13 = v12000;

    // 0x1426324ff: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3183;

    // 0x142632506: lea rdx, [rdi + rax]
    rdx = t165;

    // 0x14263250a: imul rdx, qword ptr [rbp - 0x50]
    rdx = t166;

    // 0x14263250f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10929;

    // 0x142632516: or rsi, qword ptr [rbp - 0x100]
    rsi = t167;

    // 0x14263252e: imul rcx, rdi
    rcx = t168;

    // 0x142632532: sub rcx, rdx
    rcx = t169;

    // 0x142632535: add rcx, rax
    rcx = t170;

    // 0x142632538: imul rcx, rsi
    rcx = t171;

    // 0x14263253c: add rcx, rdx
    rcx = t172;

    // 0x14263254c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x142632550: sub rsi, rcx
    rsi = t173;

    // 0x142632553: add rsi, rdx
    rsi = t174;

    // 0x142632560: sub rdx, rcx
    rdx = t175;

    // 0x142632563: imul rdx, qword ptr [rbp - 0x28]
    rdx = v12120;

    // 0x142632572: imul r8, rdi
    r8 = t176;

    // 0x142632576: sub rax, rcx
    rax = t177;

    // 0x142632579: add r8, rax
    r8 = t178;

    // 0x14263257c: sub r8, rdx
    r8 = t179;

    // 0x14263257f: imul r8, rbx
    r8 = t180;

    // 0x142632583: sub rsi, rdx
    rsi = t181;

    // 0x142632586: sub rsi, r8
    rsi = t182;

    // 0x142632593: add r10, rsi
    r10 = t183;

    // 0x142632596: add rax, rdi
    rax = t184;

    // 0x142632599: sub rax, rdx
    rax = t185;

    // 0x14263259c: add rdx, rcx
    rdx = t186;

    // 0x14263259f: sub rax, r8
    rax = t187;

    // 0x1426325a2: add rdx, r8
    rdx = t188;

    // 0x1426325a5: imul r10, r14
    r10 = v12184;

    // 0x1426325a9: sub rax, r10
    rax = t189;

    // 0x1426325ac: add rdx, r10
    rdx = t190;

    // 0x1426325b9: add rcx, rdx
    rcx = t191;

    // 0x1426325c0: add rcx, rax
    rcx = v12254;

    // 0x1426325d4: mov r12, qword ptr [rbp - 0x240]
    r12 = v3209;

    // 0x1426325db: mov rcx, r12
    rcx = v12287;

    // 0x1426325ec: mov rax, r12
    rax = v12287;

    // 0x1426325f2: mov r11, rax
    r11 = v12299;

    // 0x1426325f5: add rdx, rcx
    rdx = v12291;

    // 0x1426325f8: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3196;

    // 0x142632603: add r15, rdx
    r15 = v12306;

    // 0x142632606: mov al, byte ptr [rbp - 6]
    rax = t192;

    // 0x142632609: and al, byte ptr [rbp - 5]
    rax = t193;

    // 0x14263260c: and al, byte ptr [rbp - 0x68]
    rax = t194;

    // 0x14263260f: movzx eax, al
    rax = t195;

    // 0x142632612: or eax, r9d
    rax = t196;

    // 0x142632615: mov rdi, r9
    rdi = v11100;

    // 0x142632618: and eax, dword ptr [rbp - 0x20]
    rax = t197;

    // 0x14263261b: mov r10, rax
    r10 = v12359;

    // 0x14263261e: mov r9, rax
    r9 = v12359;

    // 0x142632633: mov rax, r10
    rax = v12381;

    // 0x142632639: mov rcx, rax
    rcx = v12389;

    // 0x142632646: mov rax, r10
    rax = v12381;

    // 0x14263264d: add rdx, rax
    rdx = v12400;

    // 0x142632654: mov r14, r9
    r14 = v12412;

    // 0x14263265b: add r14, rdx
    r14 = v12404;

    // 0x14263265e: add rcx, r11
    rcx = v12304;

    // 0x14263267c: mov rax, r12
    rax = v12287;

    // 0x142632682: mov rbx, rax
    rbx = v12456;

    // 0x142632685: add rdx, r11
    rdx = v12448;

    // 0x14263268c: add r15, rdx
    r15 = v12463;

    // 0x14263269d: mov rax, r10
    rax = v12381;

    // 0x1426326a3: mov r10, rax
    r10 = v12491;

    // 0x1426326a6: add rdx, r8
    rdx = v12483;

    // 0x1426326ad: add r9, rdx
    r9 = v12498;

    // 0x1426326b2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3072;

    // 0x1426326c0: add rbx, r10
    rbx = v12496;

    // 0x1426326ce: add rcx, rbx
    rcx = v12560;

    // 0x1426326de: mov rax, r12
    rax = v12287;

    // 0x1426326e4: mov r11, rax
    r11 = v12584;

    // 0x1426326f5: add rdx, rax
    rdx = v12593;

    // 0x1426326fc: add r8, rdx
    r8 = v12597;

    // 0x1426326ff: sub r10, rbx
    r10 = v12496;

    // 0x142632702: sbb r9, r15
    r9 = v12510;

    // 0x142632705: add r11, r10
    r11 = v12617;

    // 0x14263270b: mov eax, dword ptr [rbp - 0x1bc]
    rax = t198;

    // 0x142632711: and al, byte ptr [rbp - 0x118]
    rax = t199;

    // 0x142632717: movzx eax, al
    rax = t200;

    // 0x14263271a: mov edx, dword ptr [rbp - 0x120]
    rdx = t201;

    // 0x142632720: and edx, eax
    rdx = t202;

    // 0x142632722: or edx, dword ptr [rbp - 0x88]
    rdx = t202;

    // 0x142632734: or eax, edx
    rax = t202;

    // 0x142632736: or eax, dword ptr [rbp - 0x70]
    rax = t203;

    // 0x14263273f: or edx, eax
    rdx = t204;

    // 0x142632741: or edx, dword ptr [rbp - 4]
    rdx = t205;

    // 0x142632744: or edx, dword ptr [rbp - 0x38]
    rdx = t206;

    // 0x142632747: or edx, dword ptr [rbp - 0x40]
    rdx = t207;

    // 0x14263274a: mov rax, qword ptr [rbp - 0x18]
    rax = v7363;

    // 0x142632751: or eax, edx
    rax = t208;

    // 0x142632753: and eax, r13d
    rax = t209;

    // 0x142632762: add rcx, r11
    rcx = v12786;

    // 0x142632768: mov rax, qword ptr [rbp - 0x30]
    rax = v11830;

    // 0x142632771: mov rdi, rax
    rdi = v12815;

    // 0x142632782: mov rax, r12
    rax = v12287;

    // 0x142632792: add rdx, rsi
    rdx = v12826;

    // 0x142632795: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3196;

    // 0x1426327a0: add rsi, rdx
    rsi = v12839;

    // 0x1426327a3: add rax, r10
    rax = v12617;

    // 0x1426327a9: sub rax, r11
    rax = v12861;

    // 0x1426327ac: sbb rsi, r8
    rsi = v12869;

    // 0x1426327bb: add rax, rcx
    rax = v12790;

    // 0x1426327cc: mov rax, qword ptr [rbp - 0x260]
    rax = v3222;

    // 0x1426327d3: mov rdx, qword ptr [rbp - 0x258]
    rdx = v3291;

    // 0x1426327da: sub rdx, rax
    rdx = t210;

    // 0x1426327dd: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v11797;

    // 0x1426327e4: imul rdx, rbx
    rdx = v12954;

    // 0x1426327f2: imul rcx, rax
    rcx = t211;

    // 0x1426327f6: add rax, rdx
    rax = t212;

    // 0x1426327f9: sub rcx, rdx
    rcx = t213;

    // 0x1426327fc: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v11974;

    // 0x142632807: add rcx, rax
    rcx = v12974;

    // 0x142632811: mov rdx, qword ptr [rbp - 0x228]
    rdx = v10420;

    // 0x142632818: or rdx, qword ptr [rbp - 0x230]
    rdx = t214;

    // 0x14263281f: mov cl, byte ptr [rbp - 7]
    rcx = t215;

    // 0x142632822: mov eax, ecx
    rax = t216;

    // 0x142632824: or al, byte ptr [rbp - 0x90]
    rax = t217;

    // 0x14263282a: or rdx, qword ptr [rbp - 0x220]
    rdx = t218;

    // 0x142632831: setne dl
    rdx = t219;

    // 0x142632834: or dl, cl
    rdx = t219;

    // 0x142632836: and dl, al
    rdx = t220;

    // 0x142632838: mov rcx, rdi
    rcx = v12990;

    // 0x14263283b: mov r14, rdi
    r14 = v12990;

    // 0x14263283e: or rcx, rbx
    rcx = v12962;

    // 0x142632841: mov rax, rcx
    rax = v13063;

    // 0x142632844: mov r10, qword ptr [rbp - 0x28]
    r10 = v11134;

    // 0x14263284b: movzx edx, dl
    rdx = t221;

    // 0x14263284e: or rax, rdx
    rax = t222;

    // 0x142632851: mov r13, qword ptr [rbp - 0xe0]
    r13 = v11475;

    // 0x142632858: or rax, r13
    rax = t223;

    // 0x14263285b: mov rsi, qword ptr [rbp - 0x270]
    rsi = v2908;

    // 0x142632862: imul rsi, rax
    rsi = t224;

    // 0x142632870: add rdx, rsi
    rdx = t225;

    // 0x142632885: mov r12, qword ptr [rbp - 0x268]
    r12 = v3265;

    // 0x14263288c: imul r9, r12
    r9 = t226;

    // 0x142632890: mov r11, qword ptr [rbp - 0xe8]
    r11 = v12039;

    // 0x142632897: mov rdi, r11
    rdi = v13138;

    // 0x14263289a: imul rdi, r12
    rdi = t227;

    // 0x1426328a8: mov rdx, rdi
    rdx = v13142;

    // 0x1426328ab: imul rdx, rsi
    rdx = t228;

    // 0x1426328af: add rdx, r9
    rdx = t229;

    // 0x1426328b2: imul rdi, r8
    rdi = t230;

    // 0x1426328c0: imul r8, r12
    r8 = t231;

    // 0x1426328c4: add r8, rdi
    r8 = t232;

    // 0x1426328c7: imul r8, r10
    r8 = v13172;

    // 0x1426328cb: add rdx, r8
    rdx = t233;

    // 0x1426328ce: sub rdi, r8
    rdi = t234;

    // 0x1426328db: imul r8, r12
    r8 = t235;

    // 0x1426328df: imul rsi, r12
    rsi = t236;

    // 0x1426328ed: imul r15, r12
    r15 = t237;

    // 0x1426328f1: add r8, rdi
    r8 = t238;

    // 0x1426328f4: add rsi, rdi
    rsi = t239;

    // 0x1426328f7: add r15, rdi
    r15 = t240;

    // 0x1426328fa: imul r8, r13
    r8 = t241;

    // 0x1426328fe: add rdx, r8
    rdx = t242;

    // 0x142632901: sub rsi, r8
    rsi = t243;

    // 0x142632904: sub r15, r8
    r15 = t244;

    // 0x142632907: imul rsi, rbx
    rsi = v13252;

    // 0x14263290b: add rdx, rsi
    rdx = t245;

    // 0x14263290e: sub r15, rsi
    r15 = t246;

    // 0x142632915: add r15, rdx
    r15 = v13272;

    // 0x14263292a: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3278;

    // 0x142632941: mov rdi, r11
    rdi = v13138;

    // 0x142632944: or rdi, qword ptr [rbp - 0x50]
    rdi = t247;

    // 0x142632948: imul rdi, rsi
    rdi = t248;

    // 0x14263294c: mov r8, qword ptr [rbp - 0x238]
    r8 = v9987;

    // 0x142632956: sub r8, rdi
    r8 = t249;

    // 0x142632959: mov r11, r8
    r11 = v13363;

    // 0x142632966: add r8, r11
    r8 = t250;

    // 0x142632969: imul r8, r10
    r8 = v13375;

    // 0x14263296d: sub rsi, rdi
    rsi = t251;

    // 0x142632970: sub rsi, r8
    rsi = t252;

    // 0x142632973: or rcx, r13
    rcx = t253;

    // 0x142632976: imul rcx, rsi
    rcx = t254;

    // 0x14263297a: add rdi, rdx
    rdi = t255;

    // 0x14263297d: add rdi, r8
    rdi = t256;

    // 0x14263298a: add rdx, rdi
    rdx = t257;

    // 0x14263298d: add rdx, rcx
    rdx = t258;

    // 0x1426329a1: imul rcx, rax
    rcx = t259;

    // 0x1426329af: add rax, rcx
    rax = t260;

    // 0x1426329b2: imul rax, qword ptr [rbp - 0x290]
    rax = t261;

    // 0x1426329cb: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3356;

    // 0x1426329da: add rax, rcx
    rax = v13492;

    // 0x1426329eb: mov rax, qword ptr [rbp - 0xd0]
    rax = v3421;

    // 0x1426329f2: mov rcx, rax
    rcx = v13523;

    // 0x142632a03: mov rbx, rax
    rbx = v13523;

    // 0x142632a09: mov r11, rax
    r11 = v13535;

    // 0x142632a0c: add rdx, rcx
    rdx = v13527;

    // 0x142632a0f: mov r8, qword ptr [rbp - 0x108]
    r8 = v3408;

    // 0x142632a1a: add rdi, rdx
    rdi = v13542;

    // 0x142632a1d: mov r9, qword ptr [rbp - 0x20]
    r9 = v12359;

    // 0x142632a21: mov rcx, r9
    rcx = v13564;

    // 0x142632a32: mov rax, rcx
    rax = v13568;

    // 0x142632a42: mov r10, rcx
    r10 = v13568;

    // 0x142632a49: add rdx, r10
    rdx = v13585;

    // 0x142632a50: mov r10, r9
    r10 = v13597;

    // 0x142632a57: add r10, rdx
    r10 = v13589;

    // 0x142632a5a: add rax, r11
    rax = v13540;

    // 0x142632a6e: mov rax, rbx
    rax = v13533;

    // 0x142632a74: mov r11, rax
    r11 = v13646;

    // 0x142632a7f: add rdx, r14
    rdx = v13653;

    // 0x142632a86: add rdi, rdx
    rdi = v13668;

    // 0x142632a89: mov r8, rdi
    r8 = v13680;

    // 0x142632a9a: mov rax, rcx
    rax = v13568;

    // 0x142632aa4: add rdx, rsi
    rdx = v13690;

    // 0x142632aab: add r9, rdx
    r9 = v13714;

    // 0x142632ab5: add r11, rax
    r11 = v13698;

    // 0x142632ae2: mov rdi, rax
    rdi = v13800;

    // 0x142632ae5: xor rdi, rdx
    rdi = v13802;

    // 0x142632aec: mov rcx, rdi
    rcx = v13813;

    // 0x142632af3: mov rsi, rdi
    rsi = v13813;

    // 0x142632b0e: mov r11, rax
    r11 = v13800;

    // 0x142632b11: xor r11, rdi
    r11 = v13853;

    // 0x142632b18: mov rcx, r11
    rcx = v13864;

    // 0x142632b1f: mov rdx, r11
    rdx = v13864;

    // 0x142632b3d: mov r14, rax
    r14 = v13800;

    // 0x142632b40: xor r14, r11
    r14 = v13911;

    // 0x142632b47: mov rcx, r14
    rcx = v13922;

    // 0x142632b4e: mov rdi, r14
    rdi = v13922;

    // 0x142632b79: xor rax, rsi
    rax = v13978;

    // 0x142632b80: mov rcx, rax
    rcx = v13987;

    // 0x142632b87: mov r11, rax
    r11 = v13987;

    // 0x142632b9e: or rcx, r15
    rcx = v13953;

    // 0x142632bb8: or rax, rcx
    rax = v14025;

    // 0x142632bbe: mov rcx, qword ptr [rbp - 0x248]
    rcx = v4924;

    // 0x142632bdb: mov r11, rdx
    r11 = v14085;

    // 0x142632be5: mov rcx, r11
    rcx = v14098;

    // 0x142632bec: mov rdi, r11
    rdi = v14098;

    // 0x142632c07: mov r14, rdx
    r14 = v14085;

    // 0x142632c11: mov rcx, r14
    rcx = v14149;

    // 0x142632c18: mov rsi, r14
    rsi = v14149;

    // 0x142632c36: mov r15, rdx
    r15 = v14085;

    // 0x142632c40: mov rcx, r15
    rcx = v14207;

    // 0x142632c47: mov r14, r15
    r14 = v14207;

    // 0x142632c79: mov rcx, rdx
    rcx = v14272;

    // 0x142632c80: mov r11, rdx
    r11 = v14272;

    // 0x142632cbc: mov rcx, qword ptr [rbp - 0x250]
    rcx = v5299;

    // 0x142632cdc: mov r15, rdx
    r15 = v14392;

    // 0x142632ce6: mov rcx, r15
    rcx = v14405;

    // 0x142632ced: mov r14, r15
    r14 = v14405;

    // 0x142632d0f: mov rdi, rdx
    rdi = v14392;

    // 0x142632d19: mov rcx, rdi
    rcx = v14466;

    // 0x142632d20: mov rax, rdi
    rax = v14466;

    // 0x142632d4b: mov r14, rdx
    r14 = v14392;

    // 0x142632d55: mov rcx, r14
    rcx = v14533;

    // 0x142632d5c: mov r15, r14
    r15 = v14533;

    // 0x142632d63: shr r15, cl
    r15 = v14548;

    // 0x142632d8e: mov rcx, rdx
    rcx = v14598;

    // 0x142632d95: mov r15, rdx
    r15 = v14598;

    // 0x142632dd0: mov rax, qword ptr [rbp - 0x280]
    rax = v5132;

    // 0x142632ded: mov rsi, rax
    rsi = v14718;

    // 0x142632df7: mov rcx, rsi
    rcx = v14731;

    // 0x142632dfe: mov rdx, rsi
    rdx = v14731;

    // 0x142632e15: mov r15, rax
    r15 = v14718;

    // 0x142632e1f: mov rcx, r15
    rcx = v14778;

    // 0x142632e26: mov r14, r15
    r14 = v14778;

    // 0x142632e2d: shr r14, cl
    r14 = v14793;

    // 0x142632e48: mov rdi, rax
    rdi = v14718;

    // 0x142632e52: mov rcx, rdi
    rcx = v14840;

    // 0x142632e59: mov r15, rdi
    r15 = v14840;

    // 0x142632e9b: mov rcx, rax
    rcx = v14921;

    // 0x142632ea2: mov r14, rax
    r14 = v14921;

    // 0x142632edf: mov r15, qword ptr [rbp - 0x2a8]
    r15 = v4642;

    // 0x142632ef3: mov rax, r15
    rax = v15021;

    // 0x142632ef6: xor rax, rdi
    rax = v15028;

    // 0x142632efd: mov rcx, rax
    rcx = v15039;

    // 0x142632f04: mov rdx, rax
    rdx = v15039;

    // 0x142632f1b: mov r14, r15
    r14 = v15021;

    // 0x142632f1e: xor r14, rsi
    r14 = v15075;

    // 0x142632f25: mov rcx, r14
    rcx = v15086;

    // 0x142632f2c: mov rax, r14
    rax = v15086;

    // 0x142632f4e: mov rdi, r15
    rdi = v15021;

    // 0x142632f51: xor rdi, rsi
    rdi = v15137;

    // 0x142632f58: mov rcx, rdi
    rcx = v15148;

    // 0x142632f5f: mov r14, rdi
    r14 = v15148;

    // 0x142632f66: shr r14, cl
    r14 = v15163;

    // 0x142632f8d: or rdx, rcx
    rdx = v15179;

    // 0x142632f9a: mov r14, r15
    r14 = v15021;

    // 0x142632f9d: xor r14, rsi
    r14 = v15220;

    // 0x142632fa4: mov rcx, r14
    rcx = v15231;

    // 0x142632fab: mov rdi, r14
    rdi = v15231;

    // 0x142632fce: or rax, rdx
    rax = v15213;

    // 0x142632fdd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4032;

    // 0x142632ff7: mov rax, rcx
    rax = v15327;

    // 0x142632ffa: mov r8, rcx
    r8 = v15327;

    // 0x142632ffd: xor rax, rdi
    rax = v15336;

    // 0x142633004: mov rcx, rax
    rcx = v15349;

    // 0x14263300b: mov rdx, rax
    rdx = v15349;

    // 0x142633022: mov r14, r8
    r14 = v15340;

    // 0x142633025: xor r14, rsi
    r14 = v15385;

    // 0x14263302c: mov rcx, r14
    rcx = v15396;

    // 0x142633033: mov rax, r14
    rax = v15396;

    // 0x142633055: mov rdi, r8
    rdi = v15340;

    // 0x142633058: xor rdi, rsi
    rdi = v15447;

    // 0x14263305f: mov rcx, rdi
    rcx = v15458;

    // 0x142633066: mov r14, rdi
    r14 = v15458;

    // 0x142633094: or rdx, rcx
    rdx = v15489;

    // 0x1426330a1: xor r8, rsi
    r8 = v15530;

    // 0x1426330a8: mov rcx, r8
    rcx = v15539;

    // 0x1426330af: mov rdi, r8
    rdi = v15539;

    // 0x1426330d2: or rax, rdx
    rax = v15523;

    // 0x1426330ee: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v4664;

    // 0x142633102: mov rdi, r8
    rdi = v15644;

    // 0x142633105: xor rdi, rdx
    rdi = v15651;

    // 0x14263310c: mov rcx, rdi
    rcx = v15662;

    // 0x142633113: mov rax, rdi
    rax = v15662;

    // 0x142633127: mov r14, r8
    r14 = v15644;

    // 0x14263312a: xor r14, rsi
    r14 = v15691;

    // 0x142633131: mov rcx, r14
    rcx = v15702;

    // 0x142633138: mov r15, r14
    r15 = v15702;

    // 0x14263316a: mov rdi, r8
    rdi = v15644;

    // 0x14263316d: xor rdi, rdx
    rdi = v15769;

    // 0x142633174: mov rcx, rdi
    rcx = v15780;

    // 0x14263317b: mov r14, rdi
    r14 = v15780;

    // 0x14263319c: or rdx, rsi
    rdx = v15762;

    // 0x1426331a9: xor r8, rsi
    r8 = v15843;

    // 0x1426331b0: mov rcx, r8
    rcx = v15852;

    // 0x1426331b7: mov rdi, r8
    rdi = v15852;

    // 0x1426331da: or rax, rdx
    rax = v15836;

    // 0x142633200: mov r8, qword ptr [rbp - 0x138]
    r8 = v3896;

    // 0x142633207: mov r14, r8
    r14 = v15957;

    // 0x14263320a: xor r14, rdi
    r14 = v15955;

    // 0x142633211: mov rcx, r14
    rcx = v15968;

    // 0x142633218: mov rdx, r14
    rdx = v15968;

    // 0x14263322c: mov r15, r8
    r15 = v15957;

    // 0x14263322f: xor r15, rsi
    r15 = v15997;

    // 0x142633236: mov rcx, r15
    rcx = v16008;

    // 0x14263323d: mov rax, r15
    rax = v16008;

    // 0x142633244: shr rax, cl
    rax = v16023;

    // 0x14263326f: mov rdi, r8
    rdi = v15957;

    // 0x142633272: xor rdi, rdx
    rdi = v16075;

    // 0x142633279: mov rcx, rdi
    rcx = v16086;

    // 0x142633280: mov r14, rdi
    r14 = v16086;

    // 0x1426332a1: or rdx, rsi
    rdx = v16068;

    // 0x1426332ae: xor r8, rsi
    r8 = v16149;

    // 0x1426332b5: mov rcx, r8
    rcx = v16158;

    // 0x1426332bc: mov rdi, r8
    rdi = v16158;

    // 0x1426332df: or rax, rdx
    rax = v16142;

    // 0x1426332ed: mov r14, r11
    r14 = v15948;

    // 0x142633300: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3330;

    // 0x142633314: mov rsi, r8
    rsi = v16267;

    // 0x142633317: xor rsi, rdx
    rsi = v16274;

    // 0x14263331e: mov rcx, rsi
    rcx = v16285;

    // 0x142633325: mov rax, rsi
    rax = v16285;

    // 0x14263333c: mov r15, r8
    r15 = v16267;

    // 0x14263333f: xor r15, rsi
    r15 = v16321;

    // 0x142633346: mov rcx, r15
    rcx = v16332;

    // 0x14263334d: mov rdi, r15
    rdi = v16332;

    // 0x14263336f: mov rsi, r8
    rsi = v16267;

    // 0x142633372: xor rsi, rdx
    rsi = v16383;

    // 0x142633379: mov rcx, rsi
    rcx = v16394;

    // 0x142633380: mov r15, rsi
    r15 = v16394;

    // 0x1426333ae: or rdx, rcx
    rdx = v16425;

    // 0x1426333bb: xor r8, rsi
    r8 = v16466;

    // 0x1426333c2: mov rcx, r8
    rcx = v16475;

    // 0x1426333c9: mov rdi, r8
    rdi = v16475;

    // 0x1426333f4: or rax, rdx
    rax = v16459;

    // 0x14263340c: mov r8, qword ptr [rbp - 0x140]
    r8 = v4338;

    // 0x142633413: mov rsi, r8
    rsi = v16570;

    // 0x142633416: xor rsi, rdx
    rsi = v16568;

    // 0x14263341d: mov rcx, rsi
    rcx = v16581;

    // 0x142633424: mov rax, rsi
    rax = v16581;

    // 0x14263343f: mov rsi, r8
    rsi = v16570;

    // 0x142633442: xor rsi, rdx
    rsi = v16621;

    // 0x142633449: mov rcx, rsi
    rcx = v16632;

    // 0x142633450: mov rdi, rsi
    rdi = v16632;

    // 0x14263346e: mov r15, r8
    r15 = v16570;

    // 0x142633471: xor r15, rsi
    r15 = v16679;

    // 0x142633478: mov rcx, r15
    rcx = v16690;

    // 0x14263347f: mov rdx, r15
    rdx = v16690;

    // 0x1426334aa: xor r8, rsi
    r8 = v16746;

    // 0x1426334b1: mov rcx, r8
    rcx = v16755;

    // 0x1426334b8: mov rdi, r8
    rdi = v16755;

    // 0x1426334bf: shr rdi, cl
    rdi = v16770;

    // 0x1426334cf: or rcx, r12
    rcx = v16721;

    // 0x1426334eb: or rax, rcx
    rax = v16793;

    // 0x142633509: mov r8, qword ptr [rbp - 0x148]
    r8 = v4707;

    // 0x142633522: mov rdi, r8
    rdi = v16883;

    // 0x142633525: xor rdi, rsi
    rdi = v16890;

    // 0x14263352c: mov rcx, rdi
    rcx = v16901;

    // 0x142633533: mov rdx, rdi
    rdx = v16901;

    // 0x142633554: mov rdi, r8
    rdi = v16883;

    // 0x142633557: xor rdi, rsi
    rdi = v16955;

    // 0x14263355e: mov rcx, rdi
    rcx = v16966;

    // 0x142633565: mov rax, rdi
    rax = v16966;

    // 0x142633583: mov r12, r8
    r12 = v16883;

    // 0x142633586: xor r12, rsi
    r12 = v17013;

    // 0x14263358d: mov rcx, r12
    rcx = v17024;

    // 0x142633594: mov rdi, r12
    rdi = v17024;

    // 0x1426335bf: xor r8, rdx
    r8 = v17080;

    // 0x1426335c6: mov rcx, r8
    rcx = v17089;

    // 0x1426335cd: mov rsi, r8
    rsi = v17089;

    // 0x1426335e4: or rcx, r13
    rcx = v17055;

    // 0x1426335fe: or rax, rcx
    rax = v17127;

    // 0x14263361a: mov r8, qword ptr [rbp - 0x150]
    r8 = v3989;

    // 0x142633634: mov r13, r8
    r13 = v17210;

    // 0x142633637: xor r13, rdi
    r13 = v17219;

    // 0x14263363e: mov rcx, r13
    rcx = v17230;

    // 0x142633645: mov rdx, r13
    rdx = v17230;

    // 0x142633659: mov rsi, r8
    rsi = v17210;

    // 0x14263365c: xor rsi, r9
    rsi = v17259;

    // 0x142633663: mov rcx, rsi
    rcx = v17270;

    // 0x14263366a: mov rax, rsi
    rax = v17270;

    // 0x14263369c: mov rdi, r8
    rdi = v17210;

    // 0x14263369f: xor rdi, rdx
    rdi = v17337;

    // 0x1426336a6: mov rcx, rdi
    rcx = v17348;

    // 0x1426336ad: mov r13, rdi
    r13 = v17348;

    // 0x1426336ce: or rdx, rsi
    rdx = v17330;

    // 0x1426336db: xor r8, rsi
    r8 = v17411;

    // 0x1426336e2: mov rcx, r8
    rcx = v17420;

    // 0x1426336e9: mov rdi, r8
    rdi = v17420;

    // 0x14263370a: or rax, rdx
    rax = v17404;

    // 0x142633723: mov r9, qword ptr [rbp - 0x2f0]
    r9 = v3939;

    // 0x142633737: mov rdi, r9
    rdi = v17517;

    // 0x14263373a: xor rdi, rsi
    rdi = v17524;

    // 0x142633741: mov rcx, rdi
    rcx = v17535;

    // 0x142633748: mov rax, rdi
    rax = v17535;

    // 0x14263376e: mov rsi, r9
    rsi = v17517;

    // 0x142633771: xor rsi, rdx
    rsi = v17591;

    // 0x142633778: mov rcx, rsi
    rcx = v17602;

    // 0x14263377f: mov rdi, rsi
    rdi = v17602;

    // 0x14263379d: mov r13, r9
    r13 = v17517;

    // 0x1426337a0: xor r13, r8
    r13 = v17649;

    // 0x1426337a7: mov rcx, r13
    rcx = v17660;

    // 0x1426337ae: mov rdx, r13
    rdx = v17660;

    // 0x1426337d9: xor r9, rdi
    r9 = v17716;

    // 0x1426337e0: mov rcx, r9
    rcx = v17725;

    // 0x1426337e7: mov r8, r9
    r8 = v17725;

    // 0x1426337fe: or rcx, rsi
    rcx = v17691;

    // 0x14263381a: or rax, rcx
    rax = v17763;

    // 0x142633820: mov r9, qword ptr [rbp - 0x160]
    r9 = v3839;

    // 0x142633834: mov rdi, r9
    rdi = v17815;

    // 0x142633837: xor rdi, rsi
    rdi = v17822;

    // 0x14263383e: mov rcx, rdi
    rcx = v17833;

    // 0x142633845: mov rax, rdi
    rax = v17833;

    // 0x142633869: mov rsi, r9
    rsi = v17815;

    // 0x14263386c: xor rsi, rdx
    rsi = v17890;

    // 0x142633873: mov rcx, rsi
    rcx = v17901;

    // 0x14263387a: mov rdi, rsi
    rdi = v17901;

    // 0x142633898: mov r8, r9
    r8 = v17815;

    // 0x14263389b: xor r8, rsi
    r8 = v17948;

    // 0x1426338a2: mov rcx, r8
    rcx = v17959;

    // 0x1426338a9: mov rdx, r8
    rdx = v17959;

    // 0x1426338d4: mov r8, r9
    r8 = v17815;

    // 0x1426338d7: xor r8, rsi
    r8 = v18015;

    // 0x1426338de: mov rcx, r8
    rcx = v18026;

    // 0x1426338e5: mov rdi, r8
    rdi = v18026;

    // 0x1426338fc: or rcx, r13
    rcx = v17990;

    // 0x142633921: or rax, rcx
    rax = v18064;

    // 0x142633931: and r15, rax
    r15 = v18133;

    // 0x14263393d: mov r9, qword ptr [rbp - 0x158]
    r9 = v4748;

    // 0x142633951: mov rax, r9
    rax = v18161;

    // 0x142633954: xor rax, r13
    rax = v18168;

    // 0x14263395b: mov rcx, rax
    rcx = v18179;

    // 0x142633962: mov rdx, rax
    rdx = v18179;

    // 0x142633976: mov rsi, r9
    rsi = v18161;

    // 0x142633979: xor rsi, r8
    rsi = v18208;

    // 0x142633980: mov rcx, rsi
    rcx = v18219;

    // 0x142633987: mov rdi, rsi
    rdi = v18219;

    // 0x1426339b9: mov rsi, r9
    rsi = v18161;

    // 0x1426339bc: xor rsi, rdx
    rsi = v18286;

    // 0x1426339c3: mov rcx, rsi
    rcx = v18297;

    // 0x1426339ca: mov r8, rsi
    r8 = v18297;

    // 0x1426339eb: or rdx, rax
    rdx = v18279;

    // 0x1426339f8: mov r8, r9
    r8 = v18161;

    // 0x1426339fb: xor r8, rax
    r8 = v18360;

    // 0x142633a02: mov rcx, r8
    rcx = v18371;

    // 0x142633a09: mov rsi, r8
    rsi = v18371;

    // 0x142633a35: or rcx, rdx
    rcx = v18353;

    // 0x142633a4d: mov r9, qword ptr [rbp - 0x320]
    r9 = v3866;

    // 0x142633a54: mov rdi, r9
    rdi = v18481;

    // 0x142633a57: xor rdi, rsi
    rdi = v18479;

    // 0x142633a5e: mov rcx, rdi
    rcx = v18492;

    // 0x142633a65: mov rdx, rdi
    rdx = v18492;

    // 0x142633a79: and r15, rcx
    r15 = v18521;

    // 0x142633a90: mov rdi, r9
    rdi = v18481;

    // 0x142633a93: xor rdi, rsi
    rdi = v18548;

    // 0x142633a9a: mov rcx, rdi
    rcx = v18559;

    // 0x142633aa1: mov rax, rdi
    rax = v18559;

    // 0x142633abf: mov rdi, r9
    rdi = v18481;

    // 0x142633ac2: xor rdi, rsi
    rdi = v18606;

    // 0x142633ac9: mov rcx, rdi
    rcx = v18617;

    // 0x142633ad0: mov r13, rdi
    r13 = v18617;

    // 0x142633afb: xor r9, rdx
    r9 = v18673;

    // 0x142633b02: mov rcx, r9
    rcx = v18682;

    // 0x142633b09: mov rsi, r9
    rsi = v18682;

    // 0x142633b20: or rcx, r8
    rcx = v18648;

    // 0x142633b3f: or rax, rcx
    rax = v18720;

    // 0x142633b5d: and r15, rcx
    r15 = v18799;

    // 0x142633b6d: mov rax, r14
    rax = v16258;

    // 0x142633b73: mov rcx, rax
    rcx = v18819;

    // 0x142633b8e: mov r8, qword ptr [rbp - 0x70]
    r8 = v13745;

    // 0x142633b92: add rcx, r8
    rcx = v18824;

    // 0x142633b95: mov r9, qword ptr [rbp - 0x128]
    r9 = v13764;

    // 0x142633b9c: adc r13, r9
    r13 = v18844;

    // 0x142633b9f: mov rax, qword ptr [rbp - 0x58]
    rax = v12522;

    // 0x142633ba3: imul r13, rax
    r13 = v18864;

    // 0x142633ba7: imul rcx, rax
    rcx = v18854;

    // 0x142633bab: mov rdi, qword ptr [rbp - 0x78]
    rdi = v13615;

    // 0x142633baf: add rdi, rcx
    rdi = v18878;

    // 0x142633bb2: adc r10, r13
    r10 = v18874;

    // 0x142633bbf: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9037;

    // 0x142633beb: mov rax, r14
    rax = v16258;

    // 0x142633bf1: mov r14, rax
    r14 = v18927;

    // 0x142633bfa: add r14, r8
    r14 = v18932;

    // 0x142633bfd: adc r15, r9
    r15 = v18942;

    // 0x142633c06: mov rax, qword ptr [rbp - 0x18]
    rax = v12764;

    // 0x142633c0a: imul r15, rax
    r15 = t262;

    // 0x142633c0e: imul r14, rax
    r14 = t263;

    // 0x142633c12: add rdi, r14
    rdi = t264;

    // 0x142633c15: mov r8, rdi
    r8 = v18992;

    // 0x142633c18: adc r10, r15
    r10 = t265;

    // 0x142633c25: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v9119;

    // 0x142633c2c: mov rsi, qword ptr [rbp - 0x298]
    rsi = v10007;

    // 0x142633c37: mov rax, qword ptr [rbp - 0xd0]
    rax = v3421;

    // 0x142633c4b: add rdx, qword ptr [rbp - 0x10]
    rdx = v13653;

    // 0x142633c4f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3408;

    // 0x142633c5a: add rsi, rdx
    rsi = v19036;

    // 0x142633c5d: add rax, qword ptr [rbp - 0x80]
    rax = v13698;

    // 0x142633c78: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v9292;

    // 0x142633c7f: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v9375;

    // 0x142633c8a: mov rdx, rax
    rdx = v19074;

    // 0x142633c8d: sub rdx, r14
    rdx = t266;

    // 0x142633c90: sbb rsi, r15
    rsi = t267;

    // 0x142633c9a: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v10026;

    // 0x142633ca5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12822;

    // 0x142633ca9: imul rsi, rcx
    rsi = v19117;

    // 0x142633cad: imul rdx, rcx
    rdx = v19109;

    // 0x142633cb1: add rdx, r8
    rdx = t268;

    // 0x142633cbb: adc rsi, r10
    rsi = t269;

    // 0x142633cc5: mov dl, byte ptr [rbp - 0x90]
    rdx = t270;

    // 0x142633ccb: or dl, byte ptr [rbp - 8]
    rdx = t270;

    // 0x142633cce: mov rcx, qword ptr [rbp - 0x348]
    rcx = v3434;

    // 0x142633cd5: sub rcx, rax
    rcx = v19188;

    // 0x142633cde: or rdx, qword ptr [rbp - 0xb0]
    rdx = v11974;

    // 0x142633ce9: add rdx, rax
    rdx = v19129;

    // 0x142633cfd: mov rax, qword ptr [rbp - 0x200]
    rax = v3460;

    // 0x142633d04: mov rsi, rax
    rsi = v19239;

    // 0x142633d15: mov r14, rax
    r14 = v19239;

    // 0x142633d1b: mov rcx, rax
    rcx = v19251;

    // 0x142633d1e: add rdx, rsi
    rdx = v19243;

    // 0x142633d21: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3447;

    // 0x142633d2c: add r9, rdx
    r9 = v19258;

    // 0x142633d2f: mov r10, qword ptr [rbp - 0x20]
    r10 = v12359;

    // 0x142633d33: mov rbx, r10
    rbx = v19280;

    // 0x142633d44: mov rsi, r10
    rsi = v19284;

    // 0x142633d55: mov rax, r10
    rax = v19284;

    // 0x142633d5b: add rdx, rsi
    rdx = v19292;

    // 0x142633d62: mov rsi, rbx
    rsi = v19313;

    // 0x142633d69: add rsi, rdx
    rsi = v19305;

    // 0x142633d6c: add rax, rcx
    rax = v19256;

    // 0x142633d87: mov rax, r14
    rax = v19249;

    // 0x142633d8d: mov r9, rax
    r9 = v19373;

    // 0x142633d98: add rdx, r15
    rdx = v19380;

    // 0x142633d9f: add rcx, rdx
    rcx = v19395;

    // 0x142633da2: mov rsi, rcx
    rsi = v19407;

    // 0x142633db3: mov rax, r10
    rax = v19284;

    // 0x142633dc0: add rdx, r8
    rdx = v19417;

    // 0x142633dc7: add rbx, rdx
    rbx = v19441;

    // 0x142633dd1: add r9, rax
    r9 = v19425;

    // 0x142633ddf: mov rax, qword ptr [rbp - 0x308]
    rax = v5492;

    // 0x142633dfc: mov rdi, rax
    rdi = v19527;

    // 0x142633dff: xor rdi, rsi
    rdi = v19529;

    // 0x142633e06: mov rcx, rdi
    rcx = v19540;

    // 0x142633e0d: mov rdx, rdi
    rdx = v19540;

    // 0x142633e1e: mov rdi, rax
    rdi = v19527;

    // 0x142633e2b: xor rdi, r8
    rdi = v19582;

    // 0x142633e32: mov rcx, rdi
    rcx = v19591;

    // 0x142633e39: mov rsi, rdi
    rsi = v19591;

    // 0x142633e57: mov r9, rax
    r9 = v19527;

    // 0x142633e5a: xor r9, rdi
    r9 = v19638;

    // 0x142633e61: mov rcx, r9
    rcx = v19649;

    // 0x142633e68: mov r8, r9
    r8 = v19649;

    // 0x142633e93: xor rax, rsi
    rax = v19705;

    // 0x142633e9a: mov rcx, rax
    rcx = v19714;

    // 0x142633ea1: mov rdi, rax
    rdi = v19714;

    // 0x142633eb8: or rcx, r10
    rcx = v19680;

    // 0x142633ed2: or rax, rcx
    rax = v19752;

    // 0x142633ed8: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v6934;

    // 0x142633ef5: mov rdi, rdx
    rdi = v19812;

    // 0x142633eff: mov rcx, rdi
    rcx = v19825;

    // 0x142633f06: mov r8, rdi
    r8 = v19825;

    // 0x142633f21: mov rdi, rdx
    rdi = v19812;

    // 0x142633f2b: mov rcx, rdi
    rcx = v19876;

    // 0x142633f32: mov r10, rdi
    r10 = v19876;

    // 0x142633f5d: mov rdi, rdx
    rdi = v19812;

    // 0x142633f67: mov rcx, rdi
    rcx = v19943;

    // 0x142633f6e: mov rbx, rdi
    rbx = v19943;

    // 0x142633fa0: mov rcx, rdx
    rcx = v20008;

    // 0x142633fa7: mov rdi, rdx
    rdi = v20008;

    // 0x142633fe3: mov r10, qword ptr [rbp - 0x2d8]
    r10 = v7621;

    // 0x142633fea: mov r8, r10
    r8 = v20104;

    // 0x142633ff4: mov rcx, r8
    rcx = v20115;

    // 0x142633ffb: mov rdx, r8
    rdx = v20115;

    // 0x14263401d: mov rsi, r10
    rsi = v20104;

    // 0x142634027: mov rcx, rsi
    rcx = v20176;

    // 0x14263402e: mov rdi, rsi
    rdi = v20176;

    // 0x142634059: mov rdi, r10
    rdi = v20104;

    // 0x142634063: mov rcx, rdi
    rcx = v20243;

    // 0x14263406a: mov r9, rdi
    r9 = v20243;

    // 0x142634095: mov r9, r10
    r9 = v20104;

    // 0x14263409f: mov rcx, r9
    rcx = v20310;

    // 0x1426340a6: mov rdi, r9
    rdi = v20310;

    // 0x1426340e1: mov rax, qword ptr [rbp - 0x2d0]
    rax = v8090;

    // 0x1426340fe: mov rdx, rax
    rdx = v20430;

    // 0x142634108: mov rcx, rdx
    rcx = v20443;

    // 0x14263410f: mov r8, rdx
    r8 = v20443;

    // 0x142634126: mov rdi, rax
    rdi = v20430;

    // 0x142634130: mov rcx, rdi
    rcx = v20490;

    // 0x142634137: mov rdx, rdi
    rdx = v20490;

    // 0x142634159: mov rdi, rax
    rdi = v20430;

    // 0x142634163: mov rcx, rdi
    rcx = v20552;

    // 0x14263416a: mov r9, rdi
    r9 = v20552;

    // 0x1426341ac: mov rcx, rax
    rcx = v20633;

    // 0x1426341b3: mov r8, rax
    r8 = v20633;

    // 0x142634204: mov rdi, rax
    rdi = v20738;

    // 0x142634207: xor rdi, rsi
    rdi = v20740;

    // 0x14263420e: mov rcx, rdi
    rcx = v20751;

    // 0x142634215: mov r9, rdi
    r9 = v20751;

    // 0x142634233: mov rdi, rax
    rdi = v20738;

    // 0x142634236: xor rdi, rsi
    rdi = v20799;

    // 0x14263423d: mov rcx, rdi
    rcx = v20810;

    // 0x142634244: mov rdx, rdi
    rdx = v20810;

    // 0x14263426f: mov rdi, rax
    rdi = v20738;

    // 0x142634272: xor rdi, rsi
    rdi = v20866;

    // 0x142634279: mov rcx, rdi
    rcx = v20877;

    // 0x142634280: mov r10, rdi
    r10 = v20877;

    // 0x1426342ab: xor rax, rsi
    rax = v20933;

    // 0x1426342b2: mov rcx, rax
    rcx = v20942;

    // 0x1426342b9: mov rdi, rax
    rdi = v20942;

    // 0x1426342c3: or r9, r8
    r9 = v20859;

    // 0x1426342df: or rax, r9
    rax = v20971;

    // 0x1426342ee: mov rax, qword ptr [rbp - 0x318]
    rax = v7106;

    // 0x14263430b: mov rsi, rax
    rsi = v21060;

    // 0x14263430e: xor rsi, r8
    rsi = v21062;

    // 0x142634315: mov rcx, rsi
    rcx = v21073;

    // 0x14263431c: mov rdx, rsi
    rdx = v21073;

    // 0x142634333: mov rdi, rax
    rdi = v21060;

    // 0x142634336: xor rdi, rsi
    rdi = v21109;

    // 0x14263433d: mov rcx, rdi
    rcx = v21120;

    // 0x142634344: mov r9, rdi
    r9 = v21120;

    // 0x142634366: mov rdi, rax
    rdi = v21060;

    // 0x142634369: xor rdi, rsi
    rdi = v21171;

    // 0x142634370: mov rcx, rdi
    rcx = v21182;

    // 0x142634377: mov r8, rdi
    r8 = v21182;

    // 0x1426343a5: or rsi, rcx
    rsi = v21213;

    // 0x1426343b2: xor rax, rdi
    rax = v21254;

    // 0x1426343b9: mov rcx, rax
    rcx = v21263;

    // 0x1426343c0: mov r8, rax
    r8 = v21263;

    // 0x1426343c7: shr r8, cl
    r8 = v21278;

    // 0x1426343e4: or rax, rsi
    rax = v21247;

    // 0x1426343eb: mov rax, qword ptr [rbp - 0x2e8]
    rax = v8582;

    // 0x14263440f: mov rdi, rax
    rdi = v21367;

    // 0x142634412: xor rdi, rsi
    rdi = v21369;

    // 0x142634419: mov rcx, rdi
    rcx = v21380;

    // 0x142634420: mov rdx, rdi
    rdx = v21380;

    // 0x14263444b: mov r8, rax
    r8 = v21367;

    // 0x14263444e: xor r8, rdi
    r8 = v21436;

    // 0x142634455: mov rcx, r8
    rcx = v21447;

    // 0x14263445c: mov rsi, r8
    rsi = v21447;

    // 0x14263447a: mov r9, rax
    r9 = v21367;

    // 0x14263447d: xor r9, rdi
    r9 = v21494;

    // 0x142634484: mov rcx, r9
    rcx = v21505;

    // 0x14263448b: mov r8, r9
    r8 = v21505;

    // 0x1426344b6: xor rax, rsi
    rax = v21561;

    // 0x1426344bd: mov rcx, rax
    rcx = v21570;

    // 0x1426344c4: mov rdi, rax
    rdi = v21570;

    // 0x1426344db: or rcx, r10
    rcx = v21536;

    // 0x1426344f7: or rax, rcx
    rax = v21608;

    // 0x142634510: or r12, rdx
    r12 = 0xffffffff000000ff;

    // 0x142634513: lea r9, [r12 + r11]
    r9 = 0xfffffffe000001fe;

    // 0x142634517: or r11, r12
    r11 = v15948;

    // 0x14263451a: mov rax, r9
    rax = v21689;

    // 0x14263453b: mov r10d, 0xffff
    r10 = 0xffff;

    // 0x14263455c: mov rax, qword ptr [rbp - 0x150]
    rax = v17485;

    // 0x14263456a: mov rax, qword ptr [rbp - 0x160]
    rax = v18098;

    // 0x142634575: and r15, rbx
    r15 = v21409;

    // 0x14263458a: mov r11, qword ptr [rbp - 0x158]
    r11 = v18427;

    // 0x1426345a2: mov rdi, rax
    rdi = v21854;

    // 0x1426345a5: xor rdi, rdx
    rdi = v21856;

    // 0x1426345ac: mov rcx, rdi
    rcx = v21867;

    // 0x1426345b3: mov rsi, rdi
    rsi = v21867;

    // 0x1426345bd: and r15, r8
    r15 = v21673;

    // 0x1426345c0: or r15, r11
    r15 = 0xffffffffffffffff;

    // 0x1426345d4: mov r8, rax
    r8 = v21854;

    // 0x1426345d7: xor r8, rdi
    r8 = v21921;

    // 0x1426345de: mov rcx, r8
    rcx = v21932;

    // 0x1426345e5: mov rdx, r8
    rdx = v21932;

    // 0x142634603: mov r11, rax
    r11 = v21854;

    // 0x142634606: xor r11, r8
    r11 = v21979;

    // 0x14263460d: mov rcx, r11
    rcx = v21990;

    // 0x142634614: mov rdi, r11
    rdi = v21990;

    // 0x14263463f: xor rax, rsi
    rax = v22046;

    // 0x142634646: mov rcx, rax
    rcx = v22055;

    // 0x14263464d: mov r8, rax
    r8 = v22055;

    // 0x142634664: or rcx, rbx
    rcx = v22021;

    // 0x14263467e: or rax, rcx
    rax = v22093;

    // 0x1426346a0: mov r8, rsi
    r8 = v22153;

    // 0x1426346a3: xor r8, rdx
    r8 = v22155;

    // 0x1426346aa: mov rcx, r8
    rcx = v22166;

    // 0x1426346b1: mov rdi, r8
    rdi = v22166;

    // 0x1426346cc: mov r11, rsi
    r11 = v22153;

    // 0x1426346cf: xor r11, r8
    r11 = v22206;

    // 0x1426346d6: mov rcx, r11
    rcx = v22217;

    // 0x1426346dd: mov rdx, r11
    rdx = v22217;

    // 0x1426346fb: mov rbx, rsi
    rbx = v22153;

    // 0x1426346fe: xor rbx, r11
    rbx = v22264;

    // 0x142634701: imul rbx, r11
    rbx = 0xbc39f67fca3136f1;

    // 0x142634705: mov rcx, rbx
    rcx = v22275;

    // 0x14263470c: mov r8, rbx
    r8 = v22275;

    // 0x142634720: xor r14, rdi
    r14 = 0x0;

    // 0x142634737: xor rsi, rdi
    rsi = v22331;

    // 0x14263473e: mov rcx, rsi
    rcx = v22340;

    // 0x142634745: mov r11, rsi
    r11 = v22340;

    // 0x14263475c: or rcx, r14
    rcx = v22306;

    // 0x14263477a: or rsi, rcx
    rsi = v22378;

    // 0x142634780: mov rcx, qword ptr [rbp - 0x358]
    rcx = v6784;

    // 0x1426347a0: mov r11, rdi
    r11 = v22460;

    // 0x1426347a3: xor r11, rsi
    r11 = v22462;

    // 0x1426347aa: mov rcx, r11
    rcx = v22473;

    // 0x1426347b1: mov r8, r11
    r8 = v22473;

    // 0x1426347d3: mov rdx, rdi
    rdx = v22460;

    // 0x1426347d6: xor rdx, rax
    rdx = v22523;

    // 0x1426347dd: mov rcx, rdx
    rcx = v22534;

    // 0x1426347e4: mov rsi, rdx
    rsi = v22534;

    // 0x14263480f: mov rsi, rdi
    rsi = v22460;

    // 0x142634812: xor rsi, rdx
    rsi = v22590;

    // 0x142634819: mov rcx, rsi
    rcx = v22601;

    // 0x142634820: mov r11, rsi
    r11 = v22601;

    // 0x14263484b: xor rdi, rsi
    rdi = v22657;

    // 0x142634852: mov rcx, rdi
    rcx = v22666;

    // 0x142634859: mov r11, rdi
    r11 = v22666;

    // 0x142634863: or rdx, rax
    rdx = v22583;

    // 0x14263487f: or rax, rdx
    rax = v22695;

    // 0x14263488b: sub r13d, ecx
    r13 = 0xffffffff;

    // 0x14263488e: mov rax, qword ptr [rbp - 0x330]
    rax = v8405;

    // 0x1426348ab: mov rdx, rax
    rdx = v22784;

    // 0x1426348ae: xor rdx, rsi
    rdx = v22786;

    // 0x1426348b5: mov rcx, rdx
    rcx = v22797;

    // 0x1426348bc: mov rdi, rdx
    rdi = v22797;

    // 0x1426348d3: mov r11, rax
    r11 = v22784;

    // 0x1426348d6: xor r11, r8
    r11 = v22833;

    // 0x1426348dd: mov rcx, r11
    rcx = v22844;

    // 0x1426348e4: mov rdx, r11
    rdx = v22844;

    // 0x1426348eb: shr rdx, cl
    rdx = v22859;

    // 0x142634906: mov r8, rax
    r8 = v22784;

    // 0x142634909: xor r8, rsi
    r8 = v22895;

    // 0x142634910: mov rcx, r8
    rcx = v22906;

    // 0x142634917: mov r11, r8
    r11 = v22906;

    // 0x142634935: xor r11, rdx
    r11 = 0xf30682dc102a6e2c;

    // 0x142634945: or rsi, rcx
    rsi = v22937;

    // 0x142634948: movabs rdi, 0x74ee5b7446d5332d
    rdi = 0x74ee5b7446d5332d;

    // 0x142634952: xor rax, rdi
    rax = v22978;

    // 0x142634959: mov rcx, rax
    rcx = v22987;

    // 0x14263495c: shr rcx, 0x3c
    rcx = 0xc;

    // 0x142634960: mov r8, rax
    r8 = v22987;

    // 0x142634971: xor r8, rdx
    r8 = 0xad0733cc7cbb3e3b;

    // 0x142634983: or rax, rsi
    rax = v22971;

    // 0x142634986: sete dl
    rdx = 0x1;

    // 0x142634989: mov eax, 0xffffff
    rax = 0xffffff;

    // 0x14040f1f8: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14040f1fd;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee77 = t278;
    *(uint8_t*)0x7fff001fee76 = t279;
    *(uint8_t*)0x7fff001fee75 = t280;
    *(uint8_t*)0x7fff001fee74 = t281;
    *(uint8_t*)0x7fff001fee73 = t282;
    *(uint8_t*)0x7fff001fee72 = t283;
    *(uint8_t*)0x7fff001fee71 = t284;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t285;
    *(uint8_t*)0x7fff001fee96 = t286;
    *(uint8_t*)0x7fff001fee95 = t287;
    *(uint8_t*)0x7fff001fee94 = t288;
    *(uint8_t*)0x7fff001fee93 = t289;
    *(uint8_t*)0x7fff001fee92 = t290;
    *(uint8_t*)0x7fff001fee91 = t291;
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
    *(uint8_t*)0x7fff001feecf = t292;
    *(uint8_t*)0x7fff001feece = t293;
    *(uint8_t*)0x7fff001feecd = t294;
    *(uint8_t*)0x7fff001feecc = t295;
    *(uint8_t*)0x7fff001feecb = t296;
    *(uint8_t*)0x7fff001feeca = t297;
    *(uint8_t*)0x7fff001feec9 = t298;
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
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001fef2f = t306;
    *(uint8_t*)0x7fff001fef2e = t307;
    *(uint8_t*)0x7fff001fef2d = t308;
    *(uint8_t*)0x7fff001fef2c = t309;
    *(uint8_t*)0x7fff001fef2b = t310;
    *(uint8_t*)0x7fff001fef2a = t311;
    *(uint8_t*)0x7fff001fef29 = t312;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t313;
    *(uint8_t*)0x7fff001fef3e = t314;
    *(uint8_t*)0x7fff001fef3d = t315;
    *(uint8_t*)0x7fff001fef3c = t316;
    *(uint8_t*)0x7fff001fef3b = t317;
    *(uint8_t*)0x7fff001fef3a = t318;
    *(uint8_t*)0x7fff001fef39 = t319;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t320;
    *(uint8_t*)0x7fff001fef46 = t321;
    *(uint8_t*)0x7fff001fef45 = t322;
    *(uint8_t*)0x7fff001fef44 = t323;
    *(uint8_t*)0x7fff001fef43 = t324;
    *(uint8_t*)0x7fff001fef42 = t325;
    *(uint8_t*)0x7fff001fef41 = t326;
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
    *(uint8_t*)0x7fff001fef67 = t327;
    *(uint8_t*)0x7fff001fef66 = t328;
    *(uint8_t*)0x7fff001fef65 = t329;
    *(uint8_t*)0x7fff001fef64 = t330;
    *(uint8_t*)0x7fff001fef63 = t331;
    *(uint8_t*)0x7fff001fef62 = t332;
    *(uint8_t*)0x7fff001fef61 = t333;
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
    *(uint8_t*)0x7fff001fef97 = t334;
    *(uint8_t*)0x7fff001fef96 = t335;
    *(uint8_t*)0x7fff001fef95 = t336;
    *(uint8_t*)0x7fff001fef94 = t337;
    *(uint8_t*)0x7fff001fef93 = t338;
    *(uint8_t*)0x7fff001fef92 = t339;
    *(uint8_t*)0x7fff001fef91 = t340;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t341;
    *(uint8_t*)0x7fff001fef9e = t342;
    *(uint8_t*)0x7fff001fef9d = t343;
    *(uint8_t*)0x7fff001fef9c = t344;
    *(uint8_t*)0x7fff001fef9b = t345;
    *(uint8_t*)0x7fff001fef9a = t346;
    *(uint8_t*)0x7fff001fef99 = t347;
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
    *(uint8_t*)0x7fff001fefb7 = t348;
    *(uint8_t*)0x7fff001fefb6 = t349;
    *(uint8_t*)0x7fff001fefb5 = t350;
    *(uint8_t*)0x7fff001fefb4 = t351;
    *(uint8_t*)0x7fff001fefb3 = t352;
    *(uint8_t*)0x7fff001fefb2 = t353;
    *(uint8_t*)0x7fff001fefb1 = t354;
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

    // 0x14040f207: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14223f943: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x14;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0x76;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0xa2;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14223f954: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe6;
    *(uint8_t*)0x7fff001fefde = 0x97;
    *(uint8_t*)0x7fff001fefdd = 0x5a;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0x2b;
    *(uint8_t*)0x7fff001fefda = 0x84;
    *(uint8_t*)0x7fff001fefd9 = 0xb3;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426308cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426308fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa47d909eaf9f8ae3;

    // 0x142630900: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142630910: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa47d909eaf9f8ae4;

    // 0x142630927: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2840;

    // 0x142630942: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x142630958: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t355;
    *(uint8_t*)0x7fff001febc6 = t356;
    *(uint8_t*)0x7fff001febc5 = t357;
    *(uint8_t*)0x7fff001febc4 = t358;
    *(uint8_t*)0x7fff001febc3 = t359;
    *(uint8_t*)0x7fff001febc2 = t360;
    *(uint8_t*)0x7fff001febc1 = t361;
    *(uint64_t*)0x7fff001febc0 = v2908;

    // 0x1426309ac: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3005;

    // 0x1426309c1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1426309c5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x8330d9dd91b581dd;

    // 0x1426309d9: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x8330d9dd91b581de;

    // 0x1426309f0: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2986;

    // 0x142630a15: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x1223d956bf3bd41f;

    // 0x142630a28: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x1223d956bf3bd420;

    // 0x142630a37: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3157;

    // 0x142630a3f: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x14;
    *(uint8_t*)0x7fff001fec1e = 0x3d;
    *(uint8_t*)0x7fff001fec1d = 0x76;
    *(uint8_t*)0x7fff001fec1c = 0x75;
    *(uint8_t*)0x7fff001fec1b = 0xf3;
    *(uint8_t*)0x7fff001fec1a = 0x8c;
    *(uint8_t*)0x7fff001fec19 = 0xa2;
    *(uint64_t*)0x7fff001fec18 = v3170;

    // 0x142630a4b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t362;
    *(uint8_t*)0x7fff001fed7e = t363;
    *(uint8_t*)0x7fff001fed7d = t364;
    *(uint8_t*)0x7fff001fed7c = t365;
    *(uint8_t*)0x7fff001fed7b = t366;
    *(uint8_t*)0x7fff001fed7a = t367;
    *(uint8_t*)0x7fff001fed79 = t368;
    *(uint64_t*)0x7fff001fed78 = v3183;

    // 0x142630a57: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3196;

    // 0x142630a63: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3209;

    // 0x142630a6f: mov qword ptr [rbp - 0x260], r8
    *(uint8_t*)0x7fff001febd7 = t369;
    *(uint8_t*)0x7fff001febd6 = t370;
    *(uint8_t*)0x7fff001febd5 = t371;
    *(uint8_t*)0x7fff001febd4 = t372;
    *(uint8_t*)0x7fff001febd3 = t373;
    *(uint8_t*)0x7fff001febd2 = t374;
    *(uint8_t*)0x7fff001febd1 = t375;
    *(uint64_t*)0x7fff001febd0 = v3222;

    // 0x142630a7b: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v3235;

    // 0x142630a9a: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x40;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x3d;
    *(uint64_t*)0x7fff001fec20 = v3252;

    // 0x142630aa9: mov qword ptr [rbp - 0x268], r9
    *(uint8_t*)0x7fff001febcf = t376;
    *(uint8_t*)0x7fff001febce = t377;
    *(uint8_t*)0x7fff001febcd = t378;
    *(uint8_t*)0x7fff001febcc = t379;
    *(uint8_t*)0x7fff001febcb = t380;
    *(uint8_t*)0x7fff001febca = t381;
    *(uint8_t*)0x7fff001febc9 = t382;
    *(uint64_t*)0x7fff001febc8 = v3265;

    // 0x142630ab8: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v3278;

    // 0x142630ac7: mov qword ptr [rbp - 0x258], r9
    *(uint8_t*)0x7fff001febdf = t383;
    *(uint8_t*)0x7fff001febde = t384;
    *(uint8_t*)0x7fff001febdd = t385;
    *(uint8_t*)0x7fff001febdc = t386;
    *(uint8_t*)0x7fff001febdb = t387;
    *(uint8_t*)0x7fff001febda = t388;
    *(uint8_t*)0x7fff001febd9 = t389;
    *(uint64_t*)0x7fff001febd8 = v3291;

    // 0x142630ad6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t390;
    *(uint8_t*)0x7fff001fed3e = t391;
    *(uint8_t*)0x7fff001fed3d = t392;
    *(uint8_t*)0x7fff001fed3c = t393;
    *(uint8_t*)0x7fff001fed3b = t394;
    *(uint8_t*)0x7fff001fed3a = t395;
    *(uint8_t*)0x7fff001fed39 = t396;
    *(uint64_t*)0x7fff001fed38 = v3304;

    // 0x142630ae5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3317;

    // 0x142630af1: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3330;

    // 0x142630b00: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = t397;
    *(uint8_t*)0x7fff001feba6 = t398;
    *(uint8_t*)0x7fff001feba5 = t399;
    *(uint8_t*)0x7fff001feba4 = t400;
    *(uint8_t*)0x7fff001feba3 = t401;
    *(uint8_t*)0x7fff001feba2 = t402;
    *(uint8_t*)0x7fff001feba1 = t403;
    *(uint64_t*)0x7fff001feba0 = v3343;

    // 0x142630b0f: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v3356;

    // 0x142630b1e: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v3369;

    // 0x142630b2d: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3382;

    // 0x142630b3c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t404;
    *(uint8_t*)0x7fff001fed46 = t405;
    *(uint8_t*)0x7fff001fed45 = t406;
    *(uint8_t*)0x7fff001fed44 = t407;
    *(uint8_t*)0x7fff001fed43 = t408;
    *(uint8_t*)0x7fff001fed42 = t409;
    *(uint8_t*)0x7fff001fed41 = t410;
    *(uint64_t*)0x7fff001fed40 = v3395;

    // 0x142630b4b: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3408;

    // 0x142630b5a: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3421;

    // 0x142630b69: mov qword ptr [rbp - 0x348], r9
    *(uint8_t*)0x7fff001feaef = t411;
    *(uint8_t*)0x7fff001feaee = t412;
    *(uint8_t*)0x7fff001feaed = t413;
    *(uint8_t*)0x7fff001feaec = t414;
    *(uint8_t*)0x7fff001feaeb = t415;
    *(uint8_t*)0x7fff001feaea = t416;
    *(uint8_t*)0x7fff001feae9 = t417;
    *(uint64_t*)0x7fff001feae8 = v3434;

    // 0x142630b78: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3447;

    // 0x142630b87: mov qword ptr [rbp - 0x200], r9
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3460;

    // 0x142630bba: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3524;

    // 0x142630bc7: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3551;

    // 0x142630bd3: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3572;

    // 0x142630be3: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v3072;

    // 0x142630c3e: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x142630c72: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3711;

    // 0x142630cad: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3839;

    // 0x142630cbe: mov qword ptr [rbp - 0x320], rbx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3866;

    // 0x142630cd2: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3896;

    // 0x142630cee: mov qword ptr [rbp - 0x2f0], rbx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v3939;

    // 0x142630d0b: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v3989;

    // 0x142630d2d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4032;

    // 0x142630d8f: mov qword ptr [rbp - 0x370], r12
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x7f;
    *(uint8_t*)0x7fff001feac4 = 0xff;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x1f;
    *(uint8_t*)0x7fff001feac1 = 0xee;
    *(uint64_t*)0x7fff001feac0 = v2673;

    // 0x142630da3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4174;

    // 0x142630df9: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4276;

    // 0x142630e0a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4296;

    // 0x142630e1b: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v4317;

    // 0x142630e2a: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4338;

    // 0x142630e44: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142630e5c: mov dword ptr [rbp - 0xc0], r11d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142630e6d: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v4125;

    // 0x142630e97: movdqu xmmword ptr [rdx + rcx], xmm1
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x0;
    *(uint128_t*)0x7fff001feab0 = 0x0;

    // 0x142630ea6: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4363;

    // 0x142630ebc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142630ec5: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142630f16: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142630f2d: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x142630f3e: mov qword ptr [rbp - 0x2a8], r10
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v4642;

    // 0x142630f4f: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v4664;

    // 0x142630f6b: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4707;

    // 0x142630f84: mov qword ptr [rbp - 0x158], r13
    *(uint64_t*)0x7fff001fecd8 = v4748;

    // 0x142630fd7: mov dword ptr [rbp - 0x1c8], ebx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x22;
    *(uint8_t*)0x7fff001fec69 = 0x9f;
    *(uint8_t*)0x7fff001fec68 = 0x18;
    *(uint32_t*)0x7fff001fec68 = 0x229f18;

    // 0x142630fe9: cmp bl, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x142630ff1: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v4924;

    // 0x142631059: mov qword ptr [rbp - 0x288], r8
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v5076;

    // 0x142631060: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x1e;

    // 0x142631067: cmp dl, al
    *(bytes<0>*)<sym> = 0xf8;

    // 0x142631079: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v5132;

    // 0x14263109f: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4892;

    // 0x1426310ce: mov dword ptr [rbp - 0x1cc], ebx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x22;
    *(uint8_t*)0x7fff001fec64 = 0x1f;
    *(uint32_t*)0x7fff001fec64 = 0x221f;

    // 0x1426310dd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1426310f8: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v5299;

    // 0x14263116f: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v5442;

    // 0x142631176: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263117c: cmp r13b, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x142631185: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v5492;

    // 0x14263120d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb5aa54479abf7092;

    // 0x142631216: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x142631223: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x9f;
    *(uint8_t*)0x7fff001fed1d = 0xde;
    *(uint8_t*)0x7fff001fed1c = 0x78;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5521;

    // 0x14263124f: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v5639;

    // 0x142631265: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9520b38020c8874e;

    // 0x14263126e: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1426312aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xef66a683748e9d95;

    // 0x1426312b5: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1426312fa: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631306: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x16;

    // 0x142631334: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6051;

    // 0x142631342: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v6076;

    // 0x142631356: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263135e: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1426313b3: mov dword ptr [rbp - 0x1f4], r14d
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x1426313ba: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426313c0: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x1426313c9: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x14263141c: mov dword ptr [rbp - 0x1ec], edi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x142631422: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631428: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x142631434: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x142631473: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6562;

    // 0x142631484: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263148c: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6612;

    // 0x1426314e3: mov qword ptr [rbp - 0x360], rdi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v6734;

    // 0x1426314ea: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426314f0: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x1426314f8: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v6784;

    // 0x142631547: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x22;
    *(uint8_t*)0x7fff001fec59 = 0x9f;
    *(uint8_t*)0x7fff001fec58 = 0x18;
    *(uint32_t*)0x7fff001fec58 = 0x229f18;

    // 0x142631555: cmp sil, cl
    *(bytes<0>*)<sym> = 0x18;

    // 0x14263155d: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6934;

    // 0x1426315b8: mov qword ptr [rbp - 0x328], rsi
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v7056;

    // 0x1426315bf: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426315c5: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x1426315cd: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v7106;

    // 0x14263164f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x36568d8d0fddc989;

    // 0x142631655: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142631687: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v7240;

    // 0x14263169a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4564c0c0add7b1d;

    // 0x1426316a0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7363;

    // 0x1426316df: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeab1eaffe5b9f2fd;

    // 0x1426316e5: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14263170f: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14263171f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631740: mov dword ptr [rbp - 0x1e4], edx
    *(uint8_t*)0x7fff001fec4f = 0x2b;
    *(uint8_t*)0x7fff001fec4e = 0x84;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x2b840000;

    // 0x14263174c: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v7621;

    // 0x142631758: cmp dl, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631764: mov dword ptr [rbp - 0x1e0], eax
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1426317a0: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v7760;

    // 0x1426317b1: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426317c0: mov dword ptr [rbp - 0x1dc], eax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1426317f2: mov dword ptr [rbp - 0x1c4], edx
    *(uint8_t*)0x7fff001fec6f = 0x4e;
    *(uint8_t*)0x7fff001fec6e = 0x23;
    *(uint8_t*)0x7fff001fec6d = 0x78;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x4e237800;

    // 0x1426317ff: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263180e: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0xc0;
    *(uint32_t*)0x7fff001fec70 = 0xc0;

    // 0x142631845: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x2;
    *(uint32_t*)0x7fff001fec5c = 0x2;

    // 0x142631859: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x2;

    // 0x14263186f: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v8090;

    // 0x1426318b7: mov qword ptr [rbp - 0x350], r14
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v8194;

    // 0x1426318be: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426318c3: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x16;

    // 0x1426318d9: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8253;

    // 0x142631918: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v8346;

    // 0x14263191f: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631926: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x16;

    // 0x142631941: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v8405;

    // 0x14263198e: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v8523;

    // 0x142631995: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263199c: cmp r10b, al
    *(bytes<0>*)<sym> = 0x16;

    // 0x1426319b3: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v8582;

    // 0x142631a2b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xa5dd63b46df5d7a7;

    // 0x142631a31: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x142631a66: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x55;
    *(uint8_t*)0x7fff001fed16 = 0x48;
    *(uint8_t*)0x7fff001fed15 = 0xa3;
    *(uint8_t*)0x7fff001fed14 = 0x67;
    *(uint64_t*)0x7fff001fed10 = v8718;

    // 0x142631a79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5ec2051c1b5b6199;

    // 0x142631a81: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x142631ac0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa7f317425354a72f;

    // 0x142631b2b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v9037;

    // 0x142631b6b: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x79;
    *(uint8_t*)0x7fff001feb76 = 0x4d;
    *(uint8_t*)0x7fff001feb75 = 0xa7;
    *(uint8_t*)0x7fff001feb74 = 0xbe;
    *(uint8_t*)0x7fff001feb73 = 0xd;
    *(uint8_t*)0x7fff001feb72 = 0x9d;
    *(uint8_t*)0x7fff001feb71 = 0xca;
    *(uint64_t*)0x7fff001feb70 = v9119;

    // 0x142631bf9: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x53;
    *(uint8_t*)0x7fff001feb7e = 0xcf;
    *(uint8_t*)0x7fff001feb7d = 0x1;
    *(uint8_t*)0x7fff001feb7c = 0x1b;
    *(uint8_t*)0x7fff001feb7b = 0x98;
    *(uint8_t*)0x7fff001feb7a = 0x12;
    *(uint8_t*)0x7fff001feb79 = 0x50;
    *(uint64_t*)0x7fff001feb78 = v9292;

    // 0x142631c4e: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x7e;
    *(uint8_t*)0x7fff001feb86 = 0x5c;
    *(uint8_t*)0x7fff001feb85 = 0x8;
    *(uint8_t*)0x7fff001feb84 = 0x5f;
    *(uint8_t*)0x7fff001feb83 = 0x1e;
    *(uint8_t*)0x7fff001feb82 = 0x49;
    *(uint8_t*)0x7fff001feb81 = 0x9e;
    *(uint64_t*)0x7fff001feb80 = v9375;

    // 0x142631d18: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x33;
    *(uint8_t*)0x7fff001feca6 = 0x7e;
    *(uint8_t*)0x7fff001feca5 = 0x87;
    *(uint8_t*)0x7fff001feca4 = 0xdf;
    *(uint8_t*)0x7fff001feca3 = 0x9a;
    *(uint8_t*)0x7fff001feca2 = 0x5;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v9596;

    // 0x142631d71: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x1;
    *(uint8_t*)0x7fff001feca9 = 0xab;
    *(uint64_t*)0x7fff001feca8 = v9704;

    // 0x142631e5e: mov dword ptr [rbp - 0x1d0], ebx
    *(uint8_t*)0x7fff001fec63 = 0xe9;
    *(uint8_t*)0x7fff001fec62 = 0xe5;
    *(uint8_t*)0x7fff001fec61 = 0xa8;
    *(uint8_t*)0x7fff001fec60 = 0xd6;
    *(uint32_t*)0x7fff001fec60 = 0xe9e5a8d6;

    // 0x142631e71: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0xa4;
    *(uint8_t*)0x7fff001febfe = 0x1d;
    *(uint8_t*)0x7fff001febfd = 0xaf;
    *(uint8_t*)0x7fff001febfc = 0x6;
    *(uint8_t*)0x7fff001febfb = 0x64;
    *(uint8_t*)0x7fff001febfa = 0x9b;
    *(uint8_t*)0x7fff001febf9 = 0x31;
    *(uint64_t*)0x7fff001febf8 = v9987;

    // 0x142631e85: mov qword ptr [rbp - 0x298], r11
    *(uint8_t*)0x7fff001feb9f = 0x7d;
    *(uint8_t*)0x7fff001feb9e = 0x64;
    *(uint8_t*)0x7fff001feb9d = 0x17;
    *(uint8_t*)0x7fff001feb9c = 0x62;
    *(uint8_t*)0x7fff001feb9b = 0x1a;
    *(uint8_t*)0x7fff001feb9a = 0x19;
    *(uint8_t*)0x7fff001feb99 = 0x98;
    *(uint64_t*)0x7fff001feb98 = v10007;

    // 0x142631e90: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x5;
    *(uint64_t*)0x7fff001feb90 = v10026;

    // 0x142631e9a: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t418;
    *(uint8_t*)0x7fff001fec9e = t419;
    *(uint8_t*)0x7fff001fec9d = t420;
    *(uint8_t*)0x7fff001fec9c = t421;
    *(uint8_t*)0x7fff001fec9b = t422;
    *(uint8_t*)0x7fff001fec9a = t423;
    *(uint8_t*)0x7fff001fec99 = t424;
    *(uint64_t*)0x7fff001fec98 = v10041;

    // 0x142631ef1: cmp r12, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x142631f27: and r14d, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x142631f2a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t427;
    *(uint8_t*)0x7fff001fede6 = t428;
    *(uint8_t*)0x7fff001fede5 = t429;
    *(uint8_t*)0x7fff001fede4 = t430;
    *(uint8_t*)0x7fff001fede3 = t431;
    *(uint8_t*)0x7fff001fede2 = t432;
    *(uint8_t*)0x7fff001fede1 = t433;
    *(uint64_t*)0x7fff001fede0 = v10207;

    // 0x142631f7e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10312;

    // 0x142631f99: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t434;
    *(uint8_t*)0x7fff001fec06 = t435;
    *(uint8_t*)0x7fff001fec05 = t436;
    *(uint8_t*)0x7fff001fec04 = t437;
    *(uint8_t*)0x7fff001fec03 = t438;
    *(uint8_t*)0x7fff001fec02 = t439;
    *(uint8_t*)0x7fff001fec01 = t440;
    *(uint64_t*)0x7fff001fec00 = v10338;

    // 0x142631fe0: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t441;
    *(uint8_t*)0x7fff001fec0e = t442;
    *(uint8_t*)0x7fff001fec0d = t443;
    *(uint8_t*)0x7fff001fec0c = t444;
    *(uint8_t*)0x7fff001fec0b = t445;
    *(uint8_t*)0x7fff001fec0a = t446;
    *(uint8_t*)0x7fff001fec09 = t447;
    *(uint64_t*)0x7fff001fec08 = v10420;

    // 0x142631fea: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t448;
    *(uint8_t*)0x7fff001fee2a = t448;

    // 0x142632029: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t449;
    *(uint8_t*)0x7fff001fec16 = t450;
    *(uint8_t*)0x7fff001fec15 = t451;
    *(uint8_t*)0x7fff001fec14 = t452;
    *(uint8_t*)0x7fff001fec13 = t453;
    *(uint8_t*)0x7fff001fec12 = t454;
    *(uint8_t*)0x7fff001fec11 = t455;
    *(uint64_t*)0x7fff001fec10 = v10504;

    // 0x142632034: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2b = t456;

    // 0x142632064: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t457;
    *(uint8_t*)0x7fff001fecb6 = t458;
    *(uint8_t*)0x7fff001fecb5 = t459;
    *(uint8_t*)0x7fff001fecb4 = t460;
    *(uint8_t*)0x7fff001fecb3 = t461;
    *(uint8_t*)0x7fff001fecb2 = t462;
    *(uint8_t*)0x7fff001fecb1 = t463;
    *(uint64_t*)0x7fff001fecb0 = v10577;

    // 0x1426320b8: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x81;
    *(uint8_t*)0x7fff001fecbe = 0x98;
    *(uint8_t*)0x7fff001fecbd = 0x9c;
    *(uint8_t*)0x7fff001fecbc = 0x5b;
    *(uint8_t*)0x7fff001fecbb = 0x77;
    *(uint8_t*)0x7fff001fecba = 0x3c;
    *(uint8_t*)0x7fff001fecb9 = 0xea;
    *(uint64_t*)0x7fff001fecb8 = v10674;

    // 0x142632178: mov edx, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x142632180: movzx edx, dl
    *(bytes<0>*)<sym> = t465;
    *(bytes<0>*)<sym> = t466;

    // 0x142632183: and edx, eax
    *(bytes<0>*)<sym> = t467;

    // 0x142632185: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t468;
    *(uint8_t*)0x7fff001fed3e = t469;
    *(uint8_t*)0x7fff001fed3d = t470;
    *(uint8_t*)0x7fff001fed3c = t471;
    *(uint8_t*)0x7fff001fed3b = t472;
    *(uint8_t*)0x7fff001fed3a = t473;
    *(uint8_t*)0x7fff001fed39 = t474;
    *(uint64_t*)0x7fff001fed38 = v10929;

    // 0x1426321ac: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x23;
    *(uint8_t*)0x7fff001fecc6 = 0xfe;
    *(uint8_t*)0x7fff001fecc5 = 0x6;
    *(uint8_t*)0x7fff001fecc4 = 0x20;
    *(uint8_t*)0x7fff001fecc3 = 0xe;
    *(uint8_t*)0x7fff001fecc2 = 0xa9;
    *(uint8_t*)0x7fff001fecc1 = 0x75;
    *(uint64_t*)0x7fff001fecc0 = v10979;

    // 0x142632234: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11134;

    // 0x14263224b: cmp r10, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x142632251: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t476;

    // 0x142632290: cmp r10, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1426322cb: mov ecx, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1426322d9: cmp r8, rdx
    *(bytes<0>*)<sym> = t479;

    // 0x1426322e4: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = t480;
    *(uint32_t*)0x7fff001fec74 = t481;

    // 0x1426322ea: movzx ecx, cl
    *(bytes<0>*)<sym> = t482;
    *(bytes<0>*)<sym> = t483;

    // 0x1426322ed: and ecx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x142632303: or edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t485;

    // 0x14263230c: or ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x142632317: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x14263231a: or ecx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t487;

    // 0x14263231d: or ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x14263231f: or ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t489;

    // 0x14263232b: or ebx, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x142632330: and ebx, r12d
    *(bytes<0>*)<sym> = t491;

    // 0x142632344: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t492;
    *(uint8_t*)0x7fff001fed56 = t493;
    *(uint8_t*)0x7fff001fed55 = t494;
    *(uint8_t*)0x7fff001fed54 = t495;
    *(uint8_t*)0x7fff001fed53 = t496;
    *(uint8_t*)0x7fff001fed52 = t497;
    *(uint8_t*)0x7fff001fed51 = t498;
    *(uint64_t*)0x7fff001fed50 = v11475;

    // 0x14263245a: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11797;

    // 0x14263246e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v11830;

    // 0x14263249e: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x18;
    *(uint8_t*)0x7fff001fecce = 0x43;
    *(uint8_t*)0x7fff001feccd = 0x8a;
    *(uint8_t*)0x7fff001feccc = 0x4a;
    *(uint8_t*)0x7fff001feccb = 0xef;
    *(uint8_t*)0x7fff001fecca = 0x36;
    *(uint8_t*)0x7fff001fecc9 = 0xec;
    *(uint64_t*)0x7fff001fecc8 = v11894;

    // 0x1426324d7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11974;

    // 0x1426324ee: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t499;
    *(uint8_t*)0x7fff001fed9e = t500;
    *(uint8_t*)0x7fff001fed9d = t501;
    *(uint8_t*)0x7fff001fed9c = t502;
    *(uint8_t*)0x7fff001fed9b = t503;
    *(uint8_t*)0x7fff001fed9a = t504;
    *(uint8_t*)0x7fff001fed99 = t505;
    *(uint64_t*)0x7fff001fed98 = v12008;

    // 0x14263251d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t506;
    *(uint8_t*)0x7fff001fed4e = t507;
    *(uint8_t*)0x7fff001fed4d = t508;
    *(uint8_t*)0x7fff001fed4c = t509;
    *(uint8_t*)0x7fff001fed4b = t510;
    *(uint8_t*)0x7fff001fed4a = t511;
    *(uint8_t*)0x7fff001fed49 = t512;
    *(uint64_t*)0x7fff001fed48 = v12039;

    // 0x1426325c3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t513;
    *(uint8_t*)0x7fff001fed7e = t514;
    *(uint8_t*)0x7fff001fed7d = t515;
    *(uint8_t*)0x7fff001fed7c = t516;
    *(uint8_t*)0x7fff001fed7b = t517;
    *(uint8_t*)0x7fff001fed7a = t518;
    *(uint8_t*)0x7fff001fed79 = t519;
    *(uint64_t*)0x7fff001fed78 = v12266;

    // 0x14263260f: movzx eax, al
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x142632612: or eax, r9d
    *(bytes<0>*)<sym> = t522;

    // 0x142632618: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t523;

    // 0x142632621: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t524;
    *(uint8_t*)0x7fff001fee16 = t525;
    *(uint8_t*)0x7fff001fee15 = t526;
    *(uint8_t*)0x7fff001fee14 = t527;
    *(uint8_t*)0x7fff001fee13 = t528;
    *(uint8_t*)0x7fff001fee12 = t529;
    *(uint8_t*)0x7fff001fee11 = t530;
    *(uint64_t*)0x7fff001fee10 = v12359;

    // 0x1426326bc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12522;

    // 0x14263270b: mov eax, dword ptr [rbp - 0x1bc]
    *(bytes<0>*)<sym> = t481;

    // 0x142632717: movzx eax, al
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x14263271a: mov edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t476;

    // 0x142632720: and edx, eax
    *(bytes<0>*)<sym> = t533;

    // 0x142632736: or eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t534;

    // 0x14263273f: or edx, eax
    *(bytes<0>*)<sym> = t535;

    // 0x142632741: or edx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t536;

    // 0x142632744: or edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t537;

    // 0x142632747: or edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t538;

    // 0x142632751: or eax, edx
    *(bytes<0>*)<sym> = t539;

    // 0x142632753: and eax, r13d
    *(bytes<0>*)<sym> = t540;

    // 0x142632756: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t541;
    *(uint8_t*)0x7fff001fee1e = t542;
    *(uint8_t*)0x7fff001fee1d = t543;
    *(uint8_t*)0x7fff001fee1c = t544;
    *(uint8_t*)0x7fff001fee1b = t545;
    *(uint8_t*)0x7fff001fee1a = t546;
    *(uint8_t*)0x7fff001fee19 = t547;
    *(uint64_t*)0x7fff001fee18 = v12764;

    // 0x1426327af: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12822;

    // 0x1426327be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12912;

    // 0x1426327c5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12931;

    // 0x14263280a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t548;
    *(uint8_t*)0x7fff001fed96 = t549;
    *(uint8_t*)0x7fff001fed95 = t550;
    *(uint8_t*)0x7fff001fed94 = t551;
    *(uint8_t*)0x7fff001fed93 = t552;
    *(uint8_t*)0x7fff001fed92 = t553;
    *(uint8_t*)0x7fff001fed91 = t554;
    *(uint64_t*)0x7fff001fed90 = v12996;

    // 0x142632822: mov eax, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x14263284b: movzx edx, dl
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x142632873: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v13109;

    // 0x142632918: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t565;
    *(uint8_t*)0x7fff001fedf6 = t566;
    *(uint8_t*)0x7fff001fedf5 = t567;
    *(uint8_t*)0x7fff001fedf4 = t568;
    *(uint8_t*)0x7fff001fedf3 = t569;
    *(uint8_t*)0x7fff001fedf2 = t570;
    *(uint8_t*)0x7fff001fedf1 = t571;
    *(uint64_t*)0x7fff001fedf0 = v13292;

    // 0x142632990: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t572;
    *(uint8_t*)0x7fff001fed6e = t573;
    *(uint8_t*)0x7fff001fed6d = t574;
    *(uint8_t*)0x7fff001fed6c = t575;
    *(uint8_t*)0x7fff001fed6b = t576;
    *(uint8_t*)0x7fff001fed6a = t577;
    *(uint8_t*)0x7fff001fed69 = t578;
    *(uint64_t*)0x7fff001fed68 = v13440;

    // 0x1426329ba: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t579;
    *(uint8_t*)0x7fff001fed76 = t580;
    *(uint8_t*)0x7fff001fed75 = t581;
    *(uint8_t*)0x7fff001fed74 = t582;
    *(uint8_t*)0x7fff001fed73 = t583;
    *(uint8_t*)0x7fff001fed72 = t584;
    *(uint8_t*)0x7fff001fed71 = t585;
    *(uint64_t*)0x7fff001fed70 = v13475;

    // 0x1426329dd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13502;

    // 0x142632a5d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13615;

    // 0x142632a7b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v13653;

    // 0x142632aa0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13698;

    // 0x142632aae: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v13726;

    // 0x142632ab8: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v13745;

    // 0x142632abf: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13764;

    // 0x1426333fc: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x1426334f1: mov dword ptr [rbp - 0x140], edx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x1;

    // 0x142633609: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x142633715: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17485;

    // 0x142633918: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v18098;

    // 0x142633a2c: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v18427;

    // 0x142633b3c: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0xff;

    // 0x142633b4a: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x142633bcc: mov dword ptr [rax + rdx], esi
    *(uint32_t*)0x7fff001feab0 = 0xe9e5a8d6;

    // 0x142633c33: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001feab0 = v19014;

    // 0x142633c86: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001feab7 = 0x7e;
    *(uint8_t*)0x7fff001feab6 = 0x5c;
    *(uint8_t*)0x7fff001feab5 = 0x8;
    *(uint8_t*)0x7fff001feab4 = 0x5f;
    *(uint8_t*)0x7fff001feab3 = 0x1e;
    *(uint8_t*)0x7fff001feab2 = 0x49;
    *(uint8_t*)0x7fff001feab1 = 0x9e;
    *(uint64_t*)0x7fff001feab0 = v19094;

    // 0x142633cb4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t586;
    *(uint8_t*)0x7fff001fed8e = t587;
    *(uint8_t*)0x7fff001fed8d = t588;
    *(uint8_t*)0x7fff001fed8c = t589;
    *(uint8_t*)0x7fff001fed8b = t590;
    *(uint8_t*)0x7fff001fed8a = t591;
    *(uint8_t*)0x7fff001fed89 = t592;
    *(uint64_t*)0x7fff001fed88 = v19141;

    // 0x142633cbe: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t593;
    *(uint8_t*)0x7fff001fed2e = t594;
    *(uint8_t*)0x7fff001fed2d = t595;
    *(uint8_t*)0x7fff001fed2c = t596;
    *(uint8_t*)0x7fff001fed2b = t597;
    *(uint8_t*)0x7fff001fed2a = t598;
    *(uint8_t*)0x7fff001fed29 = t599;
    *(uint64_t*)0x7fff001fed28 = v19160;

    // 0x142633cec: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19218;

    // 0x142633d6f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19331;

    // 0x142633d79: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19350;

    // 0x142633d94: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19380;

    // 0x142633db9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19425;

    // 0x142633dca: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19453;

    // 0x142633dd4: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19472;

    // 0x142633ddb: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19491;

    // 0x142634520: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21700;
```
