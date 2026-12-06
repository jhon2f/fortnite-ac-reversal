# Devirtualized pseudocode — chain driver_1403c6e1b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6e1b` |
| seed | `0x910662fc8d2cb1ae` |
| insns_emulated | `4000` |
| expected_insns | `12406` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142634989` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3732 |
| raw mem_writes | 2192 |
| stmts after lifting | 5924 |
| constant-only writes before fold | 4191 |
| constant-only writes after fold  | 4191 |
| byte-stores coalesced | 229 |
| stmts killed by DCE | 3031 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xffffff
   rcx = 0xc
   rdx = 0x1
   r12 = 0xffffffff00000000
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
  t151 = (v11481 - v11466)
  t152 = (v11506 - v11466)
  t153 = (v11911 - v11466)
  t154 = (v11937 + v11929)
  t155 = (v11466 + v3170)
  t156 = (v11963 + v11997)
  t157 = (v12028 + v12026)
  t158 = (v12030 * v10207)
  t159 = (v12036 | v10312)
  t160 = (v12056 * v12028)
  t161 = (v12058 - v12032)
  t162 = (v12062 + v12026)
  t163 = (v12070 * v12038)
  t164 = (v12078 + v12032)
  t165 = (v12099 - v12082)
  t166 = (v12101 + v12092)
  t167 = (v12117 - v12082)
  t168 = (v12131 * v12028)
  t169 = (v12026 - v12082)
  t170 = (v12133 + v12137)
  t171 = (v12181 + v12173)
  t172 = (v12137 + v12028)
  t173 = (v12251 + v12243)
  t174 = concat(0x0, ((v10425 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, (((v10425 == 1) ? 0x1 : 0x0) & ((v10509 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((v10425 == 1) ? 0x1 : 0x0) & ((v10509 == 1) ? 0x1 : 0x0)) & ((v10343 == 1) ? 0x1 : 0x0)))
  t177 = zext<?>(v12344)
  t178 = zext<?>(v12347)
  t179 = zext<?>(v12357)
  t180 = zext<?>(v12648)
  t181 = concat(extract<63:8>(v12649), (((v11334 == 1) ? 0x1 : 0x0) & ((v11250 == 1) ? 0x1 : 0x0)))
  t182 = zext<?>(v12659)
  t183 = zext<?>(v12662)
  t184 = zext<?>(v12665)
  t185 = zext<?>(v12696)
  t186 = zext<?>(v12713)
  t187 = zext<?>(v12721)
  t188 = zext<?>(v12729)
  t189 = zext<?>(v12737)
  t190 = zext<?>(v12754)
  t191 = (v12950 - v12948)
  t192 = (v12966 * v12948)
  t193 = (v13013 | v10338)
  t194 = concat(extract<63:8>(v12994), 0x0)
  t195 = zext<?>(v13024)
  t196 = concat(extract<63:8>(v13025), 0x60)
  t197 = (v13015 | v10504)
  t198 = concat(extract<63:8>(v13034), ((v13039 == 0) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v13034), (((v13039 == 0) ? 0x1 : 0x0) & 0x60))
  t200 = zext<?>(v13080)
  t201 = (v13099 * v13092)
  t202 = (v13105 + v13101)
  t203 = (v13128 * v13130)
  t204 = (v13138 * v13130)
  t205 = (v13146 * v13144)
  t206 = (v13148 + v13132)
  t207 = (v13140 * v13126)
  t208 = (v13164 * v13130)
  t209 = (v13166 + v13160)
  t210 = (v13198 * v13130)
  t211 = (v13144 * v13130)
  t212 = (v13208 * v13130)
  t213 = (v13200 + v13190)
  t214 = (v13204 + v13190)
  t215 = (v13210 + v13190)
  t216 = (v13338 | v10207)
  t217 = (v13340 * v13330)
  t218 = (v13353 - v13347)
  t219 = (v13371 + v13369)
  t220 = (v13330 - v13347)
  t221 = (v13347 + v13311)
  t222 = (v13428 + v13420)
  t223 = (v13457 * v13092)
  t224 = (v13463 + v13459)
  t225 = (v13465 * v3343)
  t226 = (v19186 - v19127)
  t227 = (v19212 + v19127)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2403)
  t292 = extract<55:48>(v2403)
  t293 = extract<47:40>(v2403)
  t294 = extract<39:32>(v2403)
  t295 = extract<31:24>(v2403)
  t296 = extract<23:16>(v2403)
  t297 = extract<15:8>(v2403)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2908)
  t313 = extract<55:48>(v2908)
  t314 = extract<47:40>(v2908)
  t315 = extract<39:32>(v2908)
  t316 = extract<31:24>(v2908)
  t317 = extract<23:16>(v2908)
  t318 = extract<15:8>(v2908)
  t319 = extract<63:56>(v3183)
  t320 = extract<55:48>(v3183)
  t321 = extract<47:40>(v3183)
  t322 = extract<39:32>(v3183)
  t323 = extract<31:24>(v3183)
  t324 = extract<23:16>(v3183)
  t325 = extract<15:8>(v3183)
  t326 = extract<63:56>(v3222)
  t327 = extract<55:48>(v3222)
  t328 = extract<47:40>(v3222)
  t329 = extract<39:32>(v3222)
  t330 = extract<31:24>(v3222)
  t331 = extract<23:16>(v3222)
  t332 = extract<15:8>(v3222)
  t333 = extract<63:56>(v3265)
  t334 = extract<55:48>(v3265)
  t335 = extract<47:40>(v3265)
  t336 = extract<39:32>(v3265)
  t337 = extract<31:24>(v3265)
  t338 = extract<23:16>(v3265)
  t339 = extract<15:8>(v3265)
  t340 = extract<63:56>(v3291)
  t341 = extract<55:48>(v3291)
  t342 = extract<47:40>(v3291)
  t343 = extract<39:32>(v3291)
  t344 = extract<31:24>(v3291)
  t345 = extract<23:16>(v3291)
  t346 = extract<15:8>(v3291)
  t347 = extract<63:56>(v3304)
  t348 = extract<55:48>(v3304)
  t349 = extract<47:40>(v3304)
  t350 = extract<39:32>(v3304)
  t351 = extract<31:24>(v3304)
  t352 = extract<23:16>(v3304)
  t353 = extract<15:8>(v3304)
  t354 = extract<63:56>(v3343)
  t355 = extract<55:48>(v3343)
  t356 = extract<47:40>(v3343)
  t357 = extract<39:32>(v3343)
  t358 = extract<31:24>(v3343)
  t359 = extract<23:16>(v3343)
  t360 = extract<15:8>(v3343)
  t361 = extract<63:56>(v3395)
  t362 = extract<55:48>(v3395)
  t363 = extract<47:40>(v3395)
  t364 = extract<39:32>(v3395)
  t365 = extract<31:24>(v3395)
  t366 = extract<23:16>(v3395)
  t367 = extract<15:8>(v3395)
  t368 = extract<63:56>(v3434)
  t369 = extract<55:48>(v3434)
  t370 = extract<47:40>(v3434)
  t371 = extract<39:32>(v3434)
  t372 = extract<31:24>(v3434)
  t373 = extract<23:16>(v3434)
  t374 = extract<15:8>(v3434)
  t375 = extract<63:56>(v10041)
  t376 = extract<55:48>(v10041)
  t377 = extract<47:40>(v10041)
  t378 = extract<39:32>(v10041)
  t379 = extract<31:24>(v10041)
  t380 = extract<23:16>(v10041)
  t381 = extract<15:8>(v10041)
  t382 = (v10136 - v10143)
  t383 = (extract<31:0>(v10162) & extract<31:0>(v10083))
  t384 = extract<63:56>(v10207)
  t385 = extract<55:48>(v10207)
  t386 = extract<47:40>(v10207)
  t387 = extract<39:32>(v10207)
  t388 = extract<31:24>(v10206)
  t389 = extract<23:16>(v10206)
  t390 = extract<15:8>(v10206)
  t391 = extract<63:56>(v10338)
  t392 = extract<55:48>(v10338)
  t393 = extract<47:40>(v10338)
  t394 = extract<39:32>(v10338)
  t395 = extract<31:24>(v10338)
  t396 = extract<23:16>(v10338)
  t397 = extract<15:8>(v10338)
  t398 = extract<63:56>(v10420)
  t399 = extract<55:48>(v10420)
  t400 = extract<47:40>(v10420)
  t401 = extract<39:32>(v10420)
  t402 = extract<31:24>(v10420)
  t403 = extract<23:16>(v10420)
  t404 = extract<15:8>(v10420)
  t405 = ((v10425 == 1) ? 0x1 : 0x0)
  t406 = extract<63:56>(v10504)
  t407 = extract<55:48>(v10504)
  t408 = extract<47:40>(v10504)
  t409 = extract<39:32>(v10504)
  t410 = extract<31:24>(v10504)
  t411 = extract<23:16>(v10504)
  t412 = extract<15:8>(v10504)
  t413 = ((v10509 == 1) ? 0x1 : 0x0)
  t414 = extract<63:56>(v10577)
  t415 = extract<55:48>(v10577)
  t416 = extract<47:40>(v10577)
  t417 = extract<39:32>(v10577)
  t418 = extract<31:24>(v10577)
  t419 = extract<23:16>(v10577)
  t420 = extract<15:8>(v10577)
  t421 = extract<31:0>(v10438)
  t422 = ((((v10425 == 1) ? 0x1 : 0x0) & ((v10343 == 1) ? 0x1 : 0x0)) & ((v10509 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v10924)
  t424 = (v10925 & 0x1)
  t425 = extract<63:56>(v10929)
  t426 = extract<55:48>(v10929)
  t427 = extract<47:40>(v10929)
  t428 = extract<39:32>(v10929)
  t429 = extract<31:24>(v10928)
  t430 = extract<23:16>(v10928)
  t431 = extract<15:8>(v10928)
  t432 = (v11151 - v11158)
  t433 = extract<31:0>(v11175)
  t434 = (v11235 - v11242)
  t435 = extract<31:0>(v11252)
  t436 = (v11309 - v11326)
  t437 = ((v11334 == 1) ? 0x1 : 0x0)
  t438 = extract<31:0>(v11338)
  t439 = (((v11250 == 1) ? 0x1 : 0x0) & ((v11173 == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v11347)
  t441 = (v11348 & extract<31:0>(v11338))
  t442 = (v11351 | 0x1)
  t443 = (0x1 | v11382)
  t444 = (v11399 | 0x1)
  t445 = (v11423 | 0x1)
  t446 = (v11431 | 0x1)
  t447 = (0x1 | v11439)
  t448 = extract<63:56>(v12007)
  t449 = extract<55:48>(v12007)
  t450 = extract<47:40>(v12007)
  t451 = extract<39:32>(v12007)
  t452 = extract<31:24>(v12007)
  t453 = extract<23:16>(v12007)
  t454 = extract<15:8>(v12007)
  t455 = extract<63:56>(v12038)
  t456 = extract<55:48>(v12038)
  t457 = extract<47:40>(v12038)
  t458 = extract<39:32>(v12038)
  t459 = extract<31:24>(v12038)
  t460 = extract<23:16>(v12038)
  t461 = extract<15:8>(v12038)
  t462 = extract<63:56>(v12265)
  t463 = extract<55:48>(v12265)
  t464 = extract<47:40>(v12265)
  t465 = extract<39:32>(v12265)
  t466 = extract<31:24>(v12265)
  t467 = extract<23:16>(v12265)
  t468 = extract<15:8>(v12265)
  t469 = ((((v10425 == 1) ? 0x1 : 0x0) & ((v10509 == 1) ? 0x1 : 0x0)) & ((v10343 == 1) ? 0x1 : 0x0))
  t470 = zext<?>(v12343)
  t471 = (v12344 | 0xccbde661)
  t472 = (v12347 & 0x1)
  t473 = extract<63:56>(v12358)
  t474 = extract<55:48>(v12358)
  t475 = extract<47:40>(v12358)
  t476 = extract<39:32>(v12358)
  t477 = extract<31:24>(v12357)
  t478 = extract<23:16>(v12357)
  t479 = extract<15:8>(v12357)
  t480 = (((v11334 == 1) ? 0x1 : 0x0) & ((v11250 == 1) ? 0x1 : 0x0))
  t481 = zext<?>(v12658)
  t482 = (v12662 & v12659)
  t483 = (v12665 | 0x1)
  t484 = (0x1 | v12696)
  t485 = (v12713 | 0x1)
  t486 = (v12721 | 0x1)
  t487 = (v12729 | 0x1)
  t488 = (0x1 | v12737)
  t489 = extract<63:56>(v12994)
  t490 = extract<55:48>(v12994)
  t491 = extract<47:40>(v12994)
  t492 = extract<39:32>(v12994)
  t493 = extract<31:24>(v12994)
  t494 = extract<23:16>(v12994)
  t495 = extract<15:8>(v12994)
  t496 = extract<31:0>(v13022)
  t497 = (((v13039 == 0) ? 0x1 : 0x0) & 0x60)
  t498 = zext<?>(v13079)
  t499 = extract<63:56>(v13107)
  t500 = extract<55:48>(v13107)
  t501 = extract<47:40>(v13107)
  t502 = extract<39:32>(v13107)
  t503 = extract<31:24>(v13107)
  t504 = extract<23:16>(v13107)
  t505 = extract<15:8>(v13107)
  t506 = extract<63:56>(v13290)
  t507 = extract<55:48>(v13290)
  t508 = extract<47:40>(v13290)
  t509 = extract<39:32>(v13290)
  t510 = extract<31:24>(v13290)
  t511 = extract<23:16>(v13290)
  t512 = extract<15:8>(v13290)
  t513 = extract<63:56>(v13438)
  t514 = extract<55:48>(v13438)
  t515 = extract<47:40>(v13438)
  t516 = extract<39:32>(v13438)
  t517 = extract<31:24>(v13438)
  t518 = extract<23:16>(v13438)
  t519 = extract<15:8>(v13438)
  t520 = extract<63:56>(v13473)
  t521 = extract<55:48>(v13473)
  t522 = extract<47:40>(v13473)
  t523 = extract<39:32>(v13473)
  t524 = extract<31:24>(v13473)
  t525 = extract<23:16>(v13473)
  t526 = extract<15:8>(v13473)
  t527 = extract<63:56>(v19216)
  t528 = extract<55:48>(v19216)
  t529 = extract<47:40>(v19216)
  t530 = extract<39:32>(v19216)
  t531 = extract<31:24>(v19216)
  t532 = extract<23:16>(v19216)
  t533 = extract<15:8>(v19216)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d3c759: mov rax, qword ptr [r12]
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

    // 0x142630ba4: sub rax, rdi
    rax = v3496;

    // 0x142630ba7: mov rcx, rax
    rcx = v3504;

    // 0x142630bc4: add r10, rdi
    r10 = v3543;

    // 0x142630bcb: mov r15, qword ptr [rbp - 0x60]
    r15 = v3157;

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

    // 0x142631141: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1426311aa: mov rdx, r10
    rdx = v5521;

    // 0x1426311b4: mov rcx, rdx
    rcx = v5539;

    // 0x1426311bb: mov rdi, rdx
    rdi = v5539;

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

    // 0x142631beb: sub r9, r12
    r9 = v9242;

    // 0x142631bee: add rdx, r12
    rdx = v9258;

    // 0x142631bf6: add rdx, r9
    rdx = v9280;

    // 0x142631c1a: mov r12, rax
    r12 = v9140;

    // 0x142631c2d: mov r14, qword ptr [rbp - 0x210]
    r14 = v3252;

    // 0x142631c48: mov rax, r15
    rax = v9266;

    // 0x142631c4b: add rdx, rbx
    rdx = v9361;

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

    // 0x142631cf3: sub r9, rdi
    r9 = v9546;

    // 0x142631d03: mov r15, qword ptr [rbp - 0x58]
    r15 = v2792;

    // 0x142631d0a: add r12, rdi
    r12 = v9574;

    // 0x142631d0d: mov r13, qword ptr [rbp - 0x60]
    r13 = v3157;

    // 0x142631d15: add r12, r11
    r12 = v9582;

    // 0x142631d1f: mov r11, qword ptr [rbp - 0x90]
    r11 = v2986;

    // 0x142631d43: mov rdi, r14
    rdi = v9349;

    // 0x142631d53: sub rdi, r9
    rdi = v9662;

    // 0x142631d63: add r9, qword ptr [rbp - 0x100]
    r9 = v3524;

    // 0x142631d6e: add r9, rcx
    r9 = v9692;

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
    r13 = v10951;

    // 0x14263233d: sub rax, r13
    rax = t151;

    // 0x142632355: sub rdx, r13
    rdx = t152;

    // 0x142632358: sub rdx, rax
    rdx = v11508;

    // 0x142632365: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3235;

    // 0x14263236c: mov r14, rsi
    r14 = v11526;

    // 0x142632376: mov rcx, r14
    rcx = v11537;

    // 0x14263237d: mov r11, r14
    r11 = v11537;

    // 0x142632391: mov r12, rsi
    r12 = v11526;

    // 0x14263239b: mov rcx, r12
    rcx = v11577;

    // 0x1426323a2: mov r8, r12
    r8 = v11577;

    // 0x1426323d4: mov r14, rsi
    r14 = v11526;

    // 0x1426323de: mov rcx, r14
    rcx = v11655;

    // 0x1426323e5: mov r15, r14
    r15 = v11655;

    // 0x142632410: mov r15, rsi
    r15 = v11526;

    // 0x14263241a: mov rcx, r15
    rcx = v11722;

    // 0x142632421: mov r12, r15
    r12 = v11722;

    // 0x142632448: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3157;

    // 0x142632457: mov r14, r10
    r14 = v11796;

    // 0x14263246b: mov r15, r10
    r15 = v11829;

    // 0x142632483: mov rcx, rsi
    rcx = v11853;

    // 0x14263248a: mov r11, rsi
    r11 = v11853;

    // 0x1426324a5: mov rcx, r11
    rcx = v11893;

    // 0x1426324a8: sub rcx, r13
    rcx = t153;

    // 0x1426324ab: sub rcx, rax
    rcx = v11913;

    // 0x1426324ae: sub rcx, rdx
    rcx = v11921;

    // 0x1426324bb: add r8, rcx
    r8 = t154;

    // 0x1426324be: add r13, qword ptr [rbp - 0x218]
    r13 = t155;

    // 0x1426324c5: add r13, rax
    r13 = v11947;

    // 0x1426324c8: add r13, rdx
    r13 = v11955;

    // 0x1426324d4: mov r11, rax
    r11 = v11973;

    // 0x1426324e8: add r13, rax
    r13 = t156;

    // 0x1426324eb: add r13, r8
    r13 = v11999;

    // 0x1426324ff: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3183;

    // 0x142632506: lea rdx, [rdi + rax]
    rdx = t157;

    // 0x14263250a: imul rdx, qword ptr [rbp - 0x50]
    rdx = t158;

    // 0x14263250f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10929;

    // 0x142632516: or rsi, qword ptr [rbp - 0x100]
    rsi = t159;

    // 0x14263252e: imul rcx, rdi
    rcx = t160;

    // 0x142632532: sub rcx, rdx
    rcx = t161;

    // 0x142632535: add rcx, rax
    rcx = t162;

    // 0x142632538: imul rcx, rsi
    rcx = t163;

    // 0x14263253c: add rcx, rdx
    rcx = t164;

    // 0x14263254c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2792;

    // 0x142632550: sub rsi, rcx
    rsi = t165;

    // 0x142632553: add rsi, rdx
    rsi = t166;

    // 0x142632560: sub rdx, rcx
    rdx = t167;

    // 0x142632572: imul r8, rdi
    r8 = t168;

    // 0x142632576: sub rax, rcx
    rax = t169;

    // 0x142632579: add r8, rax
    r8 = t170;

    // 0x14263257c: sub r8, rdx
    r8 = v12145;

    // 0x142632583: sub rsi, rdx
    rsi = v12109;

    // 0x142632586: sub rsi, r8
    rsi = v12165;

    // 0x142632593: add r10, rsi
    r10 = t171;

    // 0x142632596: add rax, rdi
    rax = t172;

    // 0x142632599: sub rax, rdx
    rax = v12191;

    // 0x14263259c: add rdx, rcx
    rdx = v12082;

    // 0x14263259f: sub rax, r8
    rax = v12199;

    // 0x1426325a2: add rdx, r8
    rdx = v12207;

    // 0x1426325a9: sub rax, r10
    rax = v12215;

    // 0x1426325ac: add rdx, r10
    rdx = v12223;

    // 0x1426325b9: add rcx, rdx
    rcx = t173;

    // 0x1426325c0: add rcx, rax
    rcx = v12253;

    // 0x1426325d4: mov r12, qword ptr [rbp - 0x240]
    r12 = v3209;

    // 0x1426325db: mov rcx, r12
    rcx = v12286;

    // 0x1426325ec: mov rax, r12
    rax = v12286;

    // 0x1426325f2: mov r11, rax
    r11 = v12298;

    // 0x1426325f5: add rdx, rcx
    rdx = v12290;

    // 0x1426325f8: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3196;

    // 0x142632603: add r15, rdx
    r15 = v12305;

    // 0x142632606: mov al, byte ptr [rbp - 6]
    rax = t174;

    // 0x142632609: and al, byte ptr [rbp - 5]
    rax = t175;

    // 0x14263260c: and al, byte ptr [rbp - 0x68]
    rax = t176;

    // 0x14263260f: movzx eax, al
    rax = t177;

    // 0x142632612: or eax, r9d
    rax = t178;

    // 0x142632615: mov rdi, r9
    rdi = v11100;

    // 0x142632618: and eax, dword ptr [rbp - 0x20]
    rax = t179;

    // 0x14263261b: mov r10, rax
    r10 = v12358;

    // 0x14263261e: mov r9, rax
    r9 = v12358;

    // 0x142632633: mov rax, r10
    rax = v12380;

    // 0x142632639: mov rcx, rax
    rcx = v12388;

    // 0x142632646: mov rax, r10
    rax = v12380;

    // 0x14263264d: add rdx, rax
    rdx = v12399;

    // 0x142632654: mov r14, r9
    r14 = v12411;

    // 0x14263265b: add r14, rdx
    r14 = v12403;

    // 0x14263265e: add rcx, r11
    rcx = v12303;

    // 0x14263267c: mov rax, r12
    rax = v12286;

    // 0x142632682: mov rbx, rax
    rbx = v12455;

    // 0x142632685: add rdx, r11
    rdx = v12447;

    // 0x14263268c: add r15, rdx
    r15 = v12462;

    // 0x14263269d: mov rax, r10
    rax = v12380;

    // 0x1426326a3: mov r10, rax
    r10 = v12490;

    // 0x1426326a6: add rdx, r8
    rdx = v12482;

    // 0x1426326ad: add r9, rdx
    r9 = v12497;

    // 0x1426326b2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3072;

    // 0x1426326c0: add rbx, r10
    rbx = v12495;

    // 0x1426326ce: add rcx, rbx
    rcx = v12559;

    // 0x1426326de: mov rax, r12
    rax = v12286;

    // 0x1426326e4: mov r11, rax
    r11 = v12583;

    // 0x1426326f5: add rdx, rax
    rdx = v12592;

    // 0x1426326fc: add r8, rdx
    r8 = v12596;

    // 0x1426326ff: sub r10, rbx
    r10 = v12495;

    // 0x142632702: sbb r9, r15
    r9 = v12509;

    // 0x142632705: add r11, r10
    r11 = v12616;

    // 0x14263270b: mov eax, dword ptr [rbp - 0x1bc]
    rax = t180;

    // 0x142632711: and al, byte ptr [rbp - 0x118]
    rax = t181;

    // 0x142632717: movzx eax, al
    rax = t182;

    // 0x14263271a: mov edx, dword ptr [rbp - 0x120]
    rdx = t183;

    // 0x142632720: and edx, eax
    rdx = t184;

    // 0x142632722: or edx, dword ptr [rbp - 0x88]
    rdx = t184;

    // 0x142632734: or eax, edx
    rax = t184;

    // 0x142632736: or eax, dword ptr [rbp - 0x70]
    rax = t185;

    // 0x14263273f: or edx, eax
    rdx = t186;

    // 0x142632741: or edx, dword ptr [rbp - 4]
    rdx = t187;

    // 0x142632744: or edx, dword ptr [rbp - 0x38]
    rdx = t188;

    // 0x142632747: or edx, dword ptr [rbp - 0x40]
    rdx = t189;

    // 0x14263274a: mov rax, qword ptr [rbp - 0x18]
    rax = v7363;

    // 0x142632751: or eax, edx
    rax = t190;

    // 0x142632762: add rcx, r11
    rcx = v12784;

    // 0x142632768: mov rax, qword ptr [rbp - 0x30]
    rax = v11829;

    // 0x142632771: mov rdi, rax
    rdi = v12813;

    // 0x142632782: mov rax, r12
    rax = v12286;

    // 0x142632792: add rdx, rsi
    rdx = v12824;

    // 0x142632795: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3196;

    // 0x1426327a0: add rsi, rdx
    rsi = v12837;

    // 0x1426327a3: add rax, r10
    rax = v12616;

    // 0x1426327a9: sub rax, r11
    rax = v12859;

    // 0x1426327ac: sbb rsi, r8
    rsi = v12867;

    // 0x1426327bb: add rax, rcx
    rax = v12788;

    // 0x1426327cc: mov rax, qword ptr [rbp - 0x260]
    rax = v3222;

    // 0x1426327d3: mov rdx, qword ptr [rbp - 0x258]
    rdx = v3291;

    // 0x1426327da: sub rdx, rax
    rdx = t191;

    // 0x1426327dd: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v11796;

    // 0x1426327f2: imul rcx, rax
    rcx = t192;

    // 0x1426327f6: add rax, rdx
    rax = v12948;

    // 0x1426327f9: sub rcx, rdx
    rcx = v12968;

    // 0x1426327fc: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v11973;

    // 0x142632807: add rcx, rax
    rcx = v12972;

    // 0x142632811: mov rdx, qword ptr [rbp - 0x228]
    rdx = v10420;

    // 0x142632818: or rdx, qword ptr [rbp - 0x230]
    rdx = t193;

    // 0x14263281f: mov cl, byte ptr [rbp - 7]
    rcx = t194;

    // 0x142632822: mov eax, ecx
    rax = t195;

    // 0x142632824: or al, byte ptr [rbp - 0x90]
    rax = t196;

    // 0x14263282a: or rdx, qword ptr [rbp - 0x220]
    rdx = t197;

    // 0x142632831: setne dl
    rdx = t198;

    // 0x142632834: or dl, cl
    rdx = t198;

    // 0x142632836: and dl, al
    rdx = t199;

    // 0x142632838: mov rcx, rdi
    rcx = v12988;

    // 0x14263283b: mov r14, rdi
    r14 = v12988;

    // 0x14263283e: or rcx, rbx
    rcx = v12960;

    // 0x142632841: mov rax, rcx
    rax = v13061;

    // 0x142632844: mov r10, qword ptr [rbp - 0x28]
    r10 = v11134;

    // 0x142632848: or rax, r10
    rax = v13070;

    // 0x14263284b: movzx edx, dl
    rdx = t200;

    // 0x14263284e: or rax, rdx
    rax = v13081;

    // 0x142632851: mov r13, qword ptr [rbp - 0xe0]
    r13 = v11474;

    // 0x142632858: or rax, r13
    rax = v13083;

    // 0x14263285b: mov rsi, qword ptr [rbp - 0x270]
    rsi = v2908;

    // 0x142632862: imul rsi, rax
    rsi = t201;

    // 0x142632870: add rdx, rsi
    rdx = t202;

    // 0x142632885: mov r12, qword ptr [rbp - 0x268]
    r12 = v3265;

    // 0x14263288c: imul r9, r12
    r9 = t203;

    // 0x142632890: mov r11, qword ptr [rbp - 0xe8]
    r11 = v12038;

    // 0x142632897: mov rdi, r11
    rdi = v13136;

    // 0x14263289a: imul rdi, r12
    rdi = t204;

    // 0x1426328a8: mov rdx, rdi
    rdx = v13140;

    // 0x1426328ab: imul rdx, rsi
    rdx = t205;

    // 0x1426328af: add rdx, r9
    rdx = t206;

    // 0x1426328b2: imul rdi, r8
    rdi = t207;

    // 0x1426328c0: imul r8, r12
    r8 = t208;

    // 0x1426328c4: add r8, rdi
    r8 = t209;

    // 0x1426328cb: add rdx, r8
    rdx = v13152;

    // 0x1426328ce: sub rdi, r8
    rdi = v13160;

    // 0x1426328db: imul r8, r12
    r8 = t210;

    // 0x1426328df: imul rsi, r12
    rsi = t211;

    // 0x1426328ed: imul r15, r12
    r15 = t212;

    // 0x1426328f1: add r8, rdi
    r8 = t213;

    // 0x1426328f4: add rsi, rdi
    rsi = t214;

    // 0x1426328f7: add r15, rdi
    r15 = t215;

    // 0x1426328fe: add rdx, r8
    rdx = v13182;

    // 0x142632901: sub rsi, r8
    rsi = v13222;

    // 0x142632904: sub r15, r8
    r15 = v13230;

    // 0x14263290b: add rdx, rsi
    rdx = v13242;

    // 0x14263290e: sub r15, rsi
    r15 = v13258;

    // 0x142632915: add r15, rdx
    r15 = v13270;

    // 0x14263292a: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3278;

    // 0x142632941: mov rdi, r11
    rdi = v13136;

    // 0x142632944: or rdi, qword ptr [rbp - 0x50]
    rdi = t216;

    // 0x142632948: imul rdi, rsi
    rdi = t217;

    // 0x14263294c: mov r8, qword ptr [rbp - 0x238]
    r8 = v9987;

    // 0x142632956: sub r8, rdi
    r8 = t218;

    // 0x142632959: mov r11, r8
    r11 = v13361;

    // 0x142632966: add r8, r11
    r8 = t219;

    // 0x14263296d: sub rsi, rdi
    rsi = t220;

    // 0x142632970: sub rsi, r8
    rsi = v13385;

    // 0x142632973: or rcx, r13
    rcx = v13090;

    // 0x14263297a: add rdi, rdx
    rdi = t221;

    // 0x14263297d: add rdi, r8
    rdi = v13412;

    // 0x14263298a: add rdx, rdi
    rdx = t222;

    // 0x14263298d: add rdx, rcx
    rdx = v13430;

    // 0x1426329a1: imul rcx, rax
    rcx = t223;

    // 0x1426329af: add rax, rcx
    rax = t224;

    // 0x1426329b2: imul rax, qword ptr [rbp - 0x290]
    rax = t225;

    // 0x1426329cb: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3356;

    // 0x1426329da: add rax, rcx
    rax = v13490;

    // 0x1426329eb: mov rax, qword ptr [rbp - 0xd0]
    rax = v3421;

    // 0x1426329f2: mov rcx, rax
    rcx = v13521;

    // 0x142632a03: mov rbx, rax
    rbx = v13521;

    // 0x142632a09: mov r11, rax
    r11 = v13533;

    // 0x142632a0c: add rdx, rcx
    rdx = v13525;

    // 0x142632a0f: mov r8, qword ptr [rbp - 0x108]
    r8 = v3408;

    // 0x142632a1a: add rdi, rdx
    rdi = v13540;

    // 0x142632a1d: mov r9, qword ptr [rbp - 0x20]
    r9 = v12358;

    // 0x142632a21: mov rcx, r9
    rcx = v13562;

    // 0x142632a32: mov rax, rcx
    rax = v13566;

    // 0x142632a42: mov r10, rcx
    r10 = v13566;

    // 0x142632a49: add rdx, r10
    rdx = v13583;

    // 0x142632a50: mov r10, r9
    r10 = v13595;

    // 0x142632a57: add r10, rdx
    r10 = v13587;

    // 0x142632a5a: add rax, r11
    rax = v13538;

    // 0x142632a6e: mov rax, rbx
    rax = v13531;

    // 0x142632a74: mov r11, rax
    r11 = v13644;

    // 0x142632a7f: add rdx, r14
    rdx = v13651;

    // 0x142632a86: add rdi, rdx
    rdi = v13666;

    // 0x142632a89: mov r8, rdi
    r8 = v13678;

    // 0x142632a9a: mov rax, rcx
    rax = v13566;

    // 0x142632aa4: add rdx, rsi
    rdx = v13688;

    // 0x142632aab: add r9, rdx
    r9 = v13712;

    // 0x142632ab5: add r11, rax
    r11 = v13696;

    // 0x142632ae2: mov rdi, rax
    rdi = v13798;

    // 0x142632aec: mov rcx, rdi
    rcx = v13811;

    // 0x142632af3: mov rsi, rdi
    rsi = v13811;

    // 0x142632b0e: mov r11, rax
    r11 = v13798;

    // 0x142632b18: mov rcx, r11
    rcx = v13862;

    // 0x142632b1f: mov rdx, r11
    rdx = v13862;

    // 0x142632b3d: mov r14, rax
    r14 = v13798;

    // 0x142632b47: mov rcx, r14
    rcx = v13920;

    // 0x142632b4e: mov rdi, r14
    rdi = v13920;

    // 0x142632b80: mov rcx, rax
    rcx = v13985;

    // 0x142632b87: mov r11, rax
    r11 = v13985;

    // 0x142632bbe: mov rcx, qword ptr [rbp - 0x248]
    rcx = v4924;

    // 0x142632bdb: mov r11, rdx
    r11 = v14083;

    // 0x142632be5: mov rcx, r11
    rcx = v14096;

    // 0x142632bec: mov rdi, r11
    rdi = v14096;

    // 0x142632c07: mov r14, rdx
    r14 = v14083;

    // 0x142632c11: mov rcx, r14
    rcx = v14147;

    // 0x142632c18: mov rsi, r14
    rsi = v14147;

    // 0x142632c36: mov r15, rdx
    r15 = v14083;

    // 0x142632c40: mov rcx, r15
    rcx = v14205;

    // 0x142632c47: mov r14, r15
    r14 = v14205;

    // 0x142632c79: mov rcx, rdx
    rcx = v14270;

    // 0x142632c80: mov r11, rdx
    r11 = v14270;

    // 0x142632cbc: mov rcx, qword ptr [rbp - 0x250]
    rcx = v5299;

    // 0x142632cdc: mov r15, rdx
    r15 = v14390;

    // 0x142632ce6: mov rcx, r15
    rcx = v14403;

    // 0x142632ced: mov r14, r15
    r14 = v14403;

    // 0x142632d0f: mov rdi, rdx
    rdi = v14390;

    // 0x142632d19: mov rcx, rdi
    rcx = v14464;

    // 0x142632d20: mov rax, rdi
    rax = v14464;

    // 0x142632d4b: mov r14, rdx
    r14 = v14390;

    // 0x142632d55: mov rcx, r14
    rcx = v14531;

    // 0x142632d5c: mov r15, r14
    r15 = v14531;

    // 0x142632d8e: mov rcx, rdx
    rcx = v14596;

    // 0x142632d95: mov r15, rdx
    r15 = v14596;

    // 0x142632dd0: mov rax, qword ptr [rbp - 0x280]
    rax = v5132;

    // 0x142632ded: mov rsi, rax
    rsi = v14716;

    // 0x142632df7: mov rcx, rsi
    rcx = v14729;

    // 0x142632dfe: mov rdx, rsi
    rdx = v14729;

    // 0x142632e15: mov r15, rax
    r15 = v14716;

    // 0x142632e1f: mov rcx, r15
    rcx = v14776;

    // 0x142632e26: mov r14, r15
    r14 = v14776;

    // 0x142632e48: mov rdi, rax
    rdi = v14716;

    // 0x142632e52: mov rcx, rdi
    rcx = v14838;

    // 0x142632e59: mov r15, rdi
    r15 = v14838;

    // 0x142632e9b: mov rcx, rax
    rcx = v14919;

    // 0x142632ea2: mov r14, rax
    r14 = v14919;

    // 0x142632edf: mov r15, qword ptr [rbp - 0x2a8]
    r15 = v4642;

    // 0x142632ef3: mov rax, r15
    rax = v15019;

    // 0x142632ef6: xor rax, rdi
    rax = v15026;

    // 0x142632efd: mov rcx, rax
    rcx = v15037;

    // 0x142632f04: mov rdx, rax
    rdx = v15037;

    // 0x142632f1b: mov r14, r15
    r14 = v15019;

    // 0x142632f1e: xor r14, rsi
    r14 = v15073;

    // 0x142632f25: mov rcx, r14
    rcx = v15084;

    // 0x142632f2c: mov rax, r14
    rax = v15084;

    // 0x142632f4e: mov rdi, r15
    rdi = v15019;

    // 0x142632f51: xor rdi, rsi
    rdi = v15135;

    // 0x142632f58: mov rcx, rdi
    rcx = v15146;

    // 0x142632f5f: mov r14, rdi
    r14 = v15146;

    // 0x142632f66: shr r14, cl
    r14 = v15161;

    // 0x142632f8d: or rdx, rcx
    rdx = v15177;

    // 0x142632f9a: mov r14, r15
    r14 = v15019;

    // 0x142632f9d: xor r14, rsi
    r14 = v15218;

    // 0x142632fa4: mov rcx, r14
    rcx = v15229;

    // 0x142632fab: mov rdi, r14
    rdi = v15229;

    // 0x142632fce: or rax, rdx
    rax = v15211;

    // 0x142632fda: or r11, rcx
    r11 = v15309;

    // 0x142632fdd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4032;

    // 0x142632ff7: mov rax, rcx
    rax = v15325;

    // 0x142632ffa: mov r8, rcx
    r8 = v15325;

    // 0x142632ffd: xor rax, rdi
    rax = v15334;

    // 0x142633004: mov rcx, rax
    rcx = v15347;

    // 0x14263300b: mov rdx, rax
    rdx = v15347;

    // 0x142633022: mov r14, r8
    r14 = v15338;

    // 0x142633025: xor r14, rsi
    r14 = v15383;

    // 0x14263302c: mov rcx, r14
    rcx = v15394;

    // 0x142633033: mov rax, r14
    rax = v15394;

    // 0x142633055: mov rdi, r8
    rdi = v15338;

    // 0x142633058: xor rdi, rsi
    rdi = v15445;

    // 0x14263305f: mov rcx, rdi
    rcx = v15456;

    // 0x142633066: mov r14, rdi
    r14 = v15456;

    // 0x142633094: or rdx, rcx
    rdx = v15487;

    // 0x1426330a1: xor r8, rsi
    r8 = v15528;

    // 0x1426330a8: mov rcx, r8
    rcx = v15537;

    // 0x1426330af: mov rdi, r8
    rdi = v15537;

    // 0x1426330d2: or rax, rdx
    rax = v15521;

    // 0x1426330ee: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v4664;

    // 0x142633102: mov rdi, r8
    rdi = v15642;

    // 0x142633105: xor rdi, rdx
    rdi = v15649;

    // 0x14263310c: mov rcx, rdi
    rcx = v15660;

    // 0x142633113: mov rax, rdi
    rax = v15660;

    // 0x142633127: mov r14, r8
    r14 = v15642;

    // 0x14263312a: xor r14, rsi
    r14 = v15689;

    // 0x142633131: mov rcx, r14
    rcx = v15700;

    // 0x142633138: mov r15, r14
    r15 = v15700;

    // 0x14263316a: mov rdi, r8
    rdi = v15642;

    // 0x14263316d: xor rdi, rdx
    rdi = v15767;

    // 0x142633174: mov rcx, rdi
    rcx = v15778;

    // 0x14263317b: mov r14, rdi
    r14 = v15778;

    // 0x14263319c: or rdx, rsi
    rdx = v15760;

    // 0x1426331a9: xor r8, rsi
    r8 = v15841;

    // 0x1426331b0: mov rcx, r8
    rcx = v15850;

    // 0x1426331b7: mov rdi, r8
    rdi = v15850;

    // 0x1426331da: or rax, rdx
    rax = v15834;

    // 0x142633200: mov r8, qword ptr [rbp - 0x138]
    r8 = v3896;

    // 0x142633207: mov r14, r8
    r14 = v15955;

    // 0x14263320a: xor r14, rdi
    r14 = v15953;

    // 0x142633211: mov rcx, r14
    rcx = v15966;

    // 0x142633218: mov rdx, r14
    rdx = v15966;

    // 0x14263322c: mov r15, r8
    r15 = v15955;

    // 0x14263322f: xor r15, rsi
    r15 = v15995;

    // 0x142633236: mov rcx, r15
    rcx = v16006;

    // 0x14263323d: mov rax, r15
    rax = v16006;

    // 0x142633244: shr rax, cl
    rax = v16021;

    // 0x14263326f: mov rdi, r8
    rdi = v15955;

    // 0x142633272: xor rdi, rdx
    rdi = v16073;

    // 0x142633279: mov rcx, rdi
    rcx = v16084;

    // 0x142633280: mov r14, rdi
    r14 = v16084;

    // 0x1426332a1: or rdx, rsi
    rdx = v16066;

    // 0x1426332ae: xor r8, rsi
    r8 = v16147;

    // 0x1426332b5: mov rcx, r8
    rcx = v16156;

    // 0x1426332bc: mov rdi, r8
    rdi = v16156;

    // 0x1426332df: or rax, rdx
    rax = v16140;

    // 0x1426332ed: mov r14, r11
    r14 = v15946;

    // 0x142633300: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3330;

    // 0x142633314: mov rsi, r8
    rsi = v16265;

    // 0x142633317: xor rsi, rdx
    rsi = v16272;

    // 0x14263331e: mov rcx, rsi
    rcx = v16283;

    // 0x142633325: mov rax, rsi
    rax = v16283;

    // 0x14263333c: mov r15, r8
    r15 = v16265;

    // 0x14263333f: xor r15, rsi
    r15 = v16319;

    // 0x142633346: mov rcx, r15
    rcx = v16330;

    // 0x14263334d: mov rdi, r15
    rdi = v16330;

    // 0x14263336f: mov rsi, r8
    rsi = v16265;

    // 0x142633372: xor rsi, rdx
    rsi = v16381;

    // 0x142633379: mov rcx, rsi
    rcx = v16392;

    // 0x142633380: mov r15, rsi
    r15 = v16392;

    // 0x1426333ae: or rdx, rcx
    rdx = v16423;

    // 0x1426333bb: xor r8, rsi
    r8 = v16464;

    // 0x1426333c2: mov rcx, r8
    rcx = v16473;

    // 0x1426333c9: mov rdi, r8
    rdi = v16473;

    // 0x1426333f4: or rax, rdx
    rax = v16457;

    // 0x14263340c: mov r8, qword ptr [rbp - 0x140]
    r8 = v4338;

    // 0x142633413: mov rsi, r8
    rsi = v16568;

    // 0x142633416: xor rsi, rdx
    rsi = v16566;

    // 0x14263341d: mov rcx, rsi
    rcx = v16579;

    // 0x142633424: mov rax, rsi
    rax = v16579;

    // 0x14263343f: mov rsi, r8
    rsi = v16568;

    // 0x142633442: xor rsi, rdx
    rsi = v16619;

    // 0x142633449: mov rcx, rsi
    rcx = v16630;

    // 0x142633450: mov rdi, rsi
    rdi = v16630;

    // 0x14263346e: mov r15, r8
    r15 = v16568;

    // 0x142633471: xor r15, rsi
    r15 = v16677;

    // 0x142633478: mov rcx, r15
    rcx = v16688;

    // 0x14263347f: mov rdx, r15
    rdx = v16688;

    // 0x1426334aa: xor r8, rsi
    r8 = v16744;

    // 0x1426334b1: mov rcx, r8
    rcx = v16753;

    // 0x1426334b8: mov rdi, r8
    rdi = v16753;

    // 0x1426334bf: shr rdi, cl
    rdi = v16768;

    // 0x1426334cf: or rcx, r12
    rcx = v16719;

    // 0x1426334eb: or rax, rcx
    rax = v16791;

    // 0x142633509: mov r8, qword ptr [rbp - 0x148]
    r8 = v4707;

    // 0x142633522: mov rdi, r8
    rdi = v16881;

    // 0x142633525: xor rdi, rsi
    rdi = v16888;

    // 0x14263352c: mov rcx, rdi
    rcx = v16899;

    // 0x142633533: mov rdx, rdi
    rdx = v16899;

    // 0x142633554: mov rdi, r8
    rdi = v16881;

    // 0x142633557: xor rdi, rsi
    rdi = v16953;

    // 0x14263355e: mov rcx, rdi
    rcx = v16964;

    // 0x142633565: mov rax, rdi
    rax = v16964;

    // 0x142633583: mov r12, r8
    r12 = v16881;

    // 0x142633586: xor r12, rsi
    r12 = v17011;

    // 0x14263358d: mov rcx, r12
    rcx = v17022;

    // 0x142633594: mov rdi, r12
    rdi = v17022;

    // 0x1426335bf: xor r8, rdx
    r8 = v17078;

    // 0x1426335c6: mov rcx, r8
    rcx = v17087;

    // 0x1426335cd: mov rsi, r8
    rsi = v17087;

    // 0x1426335e4: or rcx, r13
    rcx = v17053;

    // 0x1426335fe: or rax, rcx
    rax = v17125;

    // 0x14263361a: mov r8, qword ptr [rbp - 0x150]
    r8 = v3989;

    // 0x142633634: mov r13, r8
    r13 = v17208;

    // 0x142633637: xor r13, rdi
    r13 = v17217;

    // 0x14263363e: mov rcx, r13
    rcx = v17228;

    // 0x142633645: mov rdx, r13
    rdx = v17228;

    // 0x142633659: mov rsi, r8
    rsi = v17208;

    // 0x14263365c: xor rsi, r9
    rsi = v17257;

    // 0x142633663: mov rcx, rsi
    rcx = v17268;

    // 0x14263366a: mov rax, rsi
    rax = v17268;

    // 0x14263369c: mov rdi, r8
    rdi = v17208;

    // 0x14263369f: xor rdi, rdx
    rdi = v17335;

    // 0x1426336a6: mov rcx, rdi
    rcx = v17346;

    // 0x1426336ad: mov r13, rdi
    r13 = v17346;

    // 0x1426336ce: or rdx, rsi
    rdx = v17328;

    // 0x1426336db: xor r8, rsi
    r8 = v17409;

    // 0x1426336e2: mov rcx, r8
    rcx = v17418;

    // 0x1426336e9: mov rdi, r8
    rdi = v17418;

    // 0x14263370a: or rax, rdx
    rax = v17402;

    // 0x142633723: mov r9, qword ptr [rbp - 0x2f0]
    r9 = v3939;

    // 0x142633737: mov rdi, r9
    rdi = v17515;

    // 0x14263373a: xor rdi, rsi
    rdi = v17522;

    // 0x142633741: mov rcx, rdi
    rcx = v17533;

    // 0x142633748: mov rax, rdi
    rax = v17533;

    // 0x14263376e: mov rsi, r9
    rsi = v17515;

    // 0x142633771: xor rsi, rdx
    rsi = v17589;

    // 0x142633778: mov rcx, rsi
    rcx = v17600;

    // 0x14263377f: mov rdi, rsi
    rdi = v17600;

    // 0x14263379d: mov r13, r9
    r13 = v17515;

    // 0x1426337a0: xor r13, r8
    r13 = v17647;

    // 0x1426337a7: mov rcx, r13
    rcx = v17658;

    // 0x1426337ae: mov rdx, r13
    rdx = v17658;

    // 0x1426337d9: xor r9, rdi
    r9 = v17714;

    // 0x1426337e0: mov rcx, r9
    rcx = v17723;

    // 0x1426337e7: mov r8, r9
    r8 = v17723;

    // 0x1426337fe: or rcx, rsi
    rcx = v17689;

    // 0x14263381a: or rax, rcx
    rax = v17761;

    // 0x142633820: mov r9, qword ptr [rbp - 0x160]
    r9 = v3839;

    // 0x142633834: mov rdi, r9
    rdi = v17813;

    // 0x142633837: xor rdi, rsi
    rdi = v17820;

    // 0x14263383e: mov rcx, rdi
    rcx = v17831;

    // 0x142633845: mov rax, rdi
    rax = v17831;

    // 0x142633869: mov rsi, r9
    rsi = v17813;

    // 0x14263386c: xor rsi, rdx
    rsi = v17888;

    // 0x142633873: mov rcx, rsi
    rcx = v17899;

    // 0x14263387a: mov rdi, rsi
    rdi = v17899;

    // 0x142633898: mov r8, r9
    r8 = v17813;

    // 0x14263389b: xor r8, rsi
    r8 = v17946;

    // 0x1426338a2: mov rcx, r8
    rcx = v17957;

    // 0x1426338a9: mov rdx, r8
    rdx = v17957;

    // 0x1426338d4: mov r8, r9
    r8 = v17813;

    // 0x1426338d7: xor r8, rsi
    r8 = v18013;

    // 0x1426338de: mov rcx, r8
    rcx = v18024;

    // 0x1426338e5: mov rdi, r8
    rdi = v18024;

    // 0x1426338fc: or rcx, r13
    rcx = v17988;

    // 0x142633921: or rax, rcx
    rax = v18062;

    // 0x142633931: and r15, rax
    r15 = v18131;

    // 0x14263393d: mov r9, qword ptr [rbp - 0x158]
    r9 = v4748;

    // 0x142633951: mov rax, r9
    rax = v18159;

    // 0x142633954: xor rax, r13
    rax = v18166;

    // 0x14263395b: mov rcx, rax
    rcx = v18177;

    // 0x142633962: mov rdx, rax
    rdx = v18177;

    // 0x142633976: mov rsi, r9
    rsi = v18159;

    // 0x142633979: xor rsi, r8
    rsi = v18206;

    // 0x142633980: mov rcx, rsi
    rcx = v18217;

    // 0x142633987: mov rdi, rsi
    rdi = v18217;

    // 0x1426339b9: mov rsi, r9
    rsi = v18159;

    // 0x1426339bc: xor rsi, rdx
    rsi = v18284;

    // 0x1426339c3: mov rcx, rsi
    rcx = v18295;

    // 0x1426339ca: mov r8, rsi
    r8 = v18295;

    // 0x1426339eb: or rdx, rax
    rdx = v18277;

    // 0x1426339f8: mov r8, r9
    r8 = v18159;

    // 0x1426339fb: xor r8, rax
    r8 = v18358;

    // 0x142633a02: mov rcx, r8
    rcx = v18369;

    // 0x142633a09: mov rsi, r8
    rsi = v18369;

    // 0x142633a35: or rcx, rdx
    rcx = v18351;

    // 0x142633a4d: mov r9, qword ptr [rbp - 0x320]
    r9 = v3866;

    // 0x142633a54: mov rdi, r9
    rdi = v18479;

    // 0x142633a57: xor rdi, rsi
    rdi = v18477;

    // 0x142633a5e: mov rcx, rdi
    rcx = v18490;

    // 0x142633a65: mov rdx, rdi
    rdx = v18490;

    // 0x142633a79: and r15, rcx
    r15 = v18519;

    // 0x142633a90: mov rdi, r9
    rdi = v18479;

    // 0x142633a93: xor rdi, rsi
    rdi = v18546;

    // 0x142633a9a: mov rcx, rdi
    rcx = v18557;

    // 0x142633aa1: mov rax, rdi
    rax = v18557;

    // 0x142633abf: mov rdi, r9
    rdi = v18479;

    // 0x142633ac2: xor rdi, rsi
    rdi = v18604;

    // 0x142633ac9: mov rcx, rdi
    rcx = v18615;

    // 0x142633ad0: mov r13, rdi
    r13 = v18615;

    // 0x142633afb: xor r9, rdx
    r9 = v18671;

    // 0x142633b02: mov rcx, r9
    rcx = v18680;

    // 0x142633b09: mov rsi, r9
    rsi = v18680;

    // 0x142633b20: or rcx, r8
    rcx = v18646;

    // 0x142633b3f: or rax, rcx
    rax = v18718;

    // 0x142633b5d: and r15, rcx
    r15 = v18797;

    // 0x142633b6d: mov rax, r14
    rax = v16256;

    // 0x142633b73: mov rcx, rax
    rcx = v18817;

    // 0x142633b8e: mov r8, qword ptr [rbp - 0x70]
    r8 = v13743;

    // 0x142633b92: add rcx, r8
    rcx = v18822;

    // 0x142633b95: mov r9, qword ptr [rbp - 0x128]
    r9 = v13762;

    // 0x142633b9c: adc r13, r9
    r13 = v18842;

    // 0x142633b9f: mov rax, qword ptr [rbp - 0x58]
    rax = v12521;

    // 0x142633bab: mov rdi, qword ptr [rbp - 0x78]
    rdi = v13613;

    // 0x142633baf: add rdi, rcx
    rdi = v18876;

    // 0x142633bbf: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9037;

    // 0x142633beb: mov rax, r14
    rax = v16256;

    // 0x142633bf1: mov r14, rax
    r14 = v18925;

    // 0x142633bfa: add r14, r8
    r14 = v18930;

    // 0x142633bfd: adc r15, r9
    r15 = v18940;

    // 0x142633c00: sub r14, rcx
    r14 = v18948;

    // 0x142633c03: sbb r15, r13
    r15 = v18956;

    // 0x142633c06: mov rax, qword ptr [rbp - 0x18]
    rax = v12762;

    // 0x142633c12: add rdi, r14
    rdi = v18986;

    // 0x142633c15: mov r8, rdi
    r8 = v18990;

    // 0x142633c25: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v9119;

    // 0x142633c2c: mov rsi, qword ptr [rbp - 0x298]
    rsi = v10007;

    // 0x142633c37: mov rax, qword ptr [rbp - 0xd0]
    rax = v3421;

    // 0x142633c4b: add rdx, qword ptr [rbp - 0x10]
    rdx = v13651;

    // 0x142633c4f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3408;

    // 0x142633c5a: add rsi, rdx
    rsi = v19034;

    // 0x142633c5d: add rax, qword ptr [rbp - 0x80]
    rax = v13696;

    // 0x142633c68: sub rax, rcx
    rax = v19056;

    // 0x142633c6b: sbb rsi, r13
    rsi = v19064;

    // 0x142633c78: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v9292;

    // 0x142633c7f: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v9375;

    // 0x142633c8a: mov rdx, rax
    rdx = v19072;

    // 0x142633c8d: sub rdx, r14
    rdx = v19105;

    // 0x142633c90: sbb rsi, r15
    rsi = v19080;

    // 0x142633c9a: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v10026;

    // 0x142633ca1: mov rax, qword ptr [rcx + rax]
    rax = v19092;

    // 0x142633ca5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12820;

    // 0x142633cb1: add rdx, r8
    rdx = v18998;

    // 0x142633cce: mov rcx, qword ptr [rbp - 0x348]
    rcx = v3434;

    // 0x142633cd5: sub rcx, rax
    rcx = t226;

    // 0x142633cde: or rdx, qword ptr [rbp - 0xb0]
    rdx = v19198;

    // 0x142633ce5: imul rdx, rcx
    rdx = v19188;

    // 0x142633ce9: add rdx, rax
    rdx = t227;

    // 0x142633cfd: mov rax, qword ptr [rbp - 0x200]
    rax = v3460;

    // 0x142633d04: mov rsi, rax
    rsi = v19237;

    // 0x142633d15: mov r14, rax
    r14 = v19237;

    // 0x142633d1b: mov rcx, rax
    rcx = v19249;

    // 0x142633d1e: add rdx, rsi
    rdx = v19241;

    // 0x142633d21: mov rdi, qword ptr [rbp - 0x208]
    rdi = v3447;

    // 0x142633d2c: add r9, rdx
    r9 = v19256;

    // 0x142633d2f: mov r10, qword ptr [rbp - 0x20]
    r10 = v12358;

    // 0x142633d33: mov rbx, r10
    rbx = v19278;

    // 0x142633d44: mov rsi, r10
    rsi = v19282;

    // 0x142633d55: mov rax, r10
    rax = v19282;

    // 0x142633d5b: add rdx, rsi
    rdx = v19290;

    // 0x142633d62: mov rsi, rbx
    rsi = v19311;

    // 0x142633d69: add rsi, rdx
    rsi = v19303;

    // 0x142633d6c: add rax, rcx
    rax = v19254;

    // 0x142633d87: mov rax, r14
    rax = v19247;

    // 0x142633d8d: mov r9, rax
    r9 = v19371;

    // 0x142633d98: add rdx, r15
    rdx = v19378;

    // 0x142633d9f: add rcx, rdx
    rcx = v19393;

    // 0x142633da2: mov rsi, rcx
    rsi = v19405;

    // 0x142633db3: mov rax, r10
    rax = v19282;

    // 0x142633dc0: add rdx, r8
    rdx = v19415;

    // 0x142633dc7: add rbx, rdx
    rbx = v19439;

    // 0x142633dd1: add r9, rax
    r9 = v19423;

    // 0x142633ddf: mov rax, qword ptr [rbp - 0x308]
    rax = v5492;

    // 0x142633dfc: mov rdi, rax
    rdi = v19525;

    // 0x142633e06: mov rcx, rdi
    rcx = v19538;

    // 0x142633e0d: mov rdx, rdi
    rdx = v19538;

    // 0x142633e1e: mov rdi, rax
    rdi = v19525;

    // 0x142633e32: mov rcx, rdi
    rcx = v19589;

    // 0x142633e39: mov rsi, rdi
    rsi = v19589;

    // 0x142633e57: mov r9, rax
    r9 = v19525;

    // 0x142633e61: mov rcx, r9
    rcx = v19647;

    // 0x142633e68: mov r8, r9
    r8 = v19647;

    // 0x142633e9a: mov rcx, rax
    rcx = v19712;

    // 0x142633ea1: mov rdi, rax
    rdi = v19712;

    // 0x142633ed8: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v6934;

    // 0x142633ef5: mov rdi, rdx
    rdi = v19810;

    // 0x142633eff: mov rcx, rdi
    rcx = v19823;

    // 0x142633f06: mov r8, rdi
    r8 = v19823;

    // 0x142633f21: mov rdi, rdx
    rdi = v19810;

    // 0x142633f2b: mov rcx, rdi
    rcx = v19874;

    // 0x142633f32: mov r10, rdi
    r10 = v19874;

    // 0x142633f5d: mov rdi, rdx
    rdi = v19810;

    // 0x142633f67: mov rcx, rdi
    rcx = v19941;

    // 0x142633f6e: mov rbx, rdi
    rbx = v19941;

    // 0x142633fa0: mov rcx, rdx
    rcx = v20006;

    // 0x142633fa7: mov rdi, rdx
    rdi = v20006;

    // 0x142633fe3: mov r10, qword ptr [rbp - 0x2d8]
    r10 = v7621;

    // 0x142633fea: mov r8, r10
    r8 = v20102;

    // 0x142633ff4: mov rcx, r8
    rcx = v20113;

    // 0x142633ffb: mov rdx, r8
    rdx = v20113;

    // 0x14263401d: mov rsi, r10
    rsi = v20102;

    // 0x142634027: mov rcx, rsi
    rcx = v20174;

    // 0x14263402e: mov rdi, rsi
    rdi = v20174;

    // 0x142634035: shr rdi, cl
    rdi = v20189;

    // 0x142634059: mov rdi, r10
    rdi = v20102;

    // 0x142634063: mov rcx, rdi
    rcx = v20241;

    // 0x14263406a: mov r9, rdi
    r9 = v20241;

    // 0x142634095: mov r9, r10
    r9 = v20102;

    // 0x14263409f: mov rcx, r9
    rcx = v20308;

    // 0x1426340a6: mov rdi, r9
    rdi = v20308;

    // 0x1426340e1: mov rax, qword ptr [rbp - 0x2d0]
    rax = v8090;

    // 0x1426340fe: mov rdx, rax
    rdx = v20428;

    // 0x142634108: mov rcx, rdx
    rcx = v20441;

    // 0x14263410f: mov r8, rdx
    r8 = v20441;

    // 0x142634126: mov rdi, rax
    rdi = v20428;

    // 0x142634130: mov rcx, rdi
    rcx = v20488;

    // 0x142634137: mov rdx, rdi
    rdx = v20488;

    // 0x142634159: mov rdi, rax
    rdi = v20428;

    // 0x142634163: mov rcx, rdi
    rcx = v20550;

    // 0x14263416a: mov r9, rdi
    r9 = v20550;

    // 0x142634171: shr r9, cl
    r9 = v20565;

    // 0x1426341ac: mov rcx, rax
    rcx = v20631;

    // 0x1426341b3: mov r8, rax
    r8 = v20631;

    // 0x142634204: mov rdi, rax
    rdi = v20736;

    // 0x142634207: xor rdi, rsi
    rdi = v20738;

    // 0x14263420e: mov rcx, rdi
    rcx = v20749;

    // 0x142634215: mov r9, rdi
    r9 = v20749;

    // 0x142634233: mov rdi, rax
    rdi = v20736;

    // 0x142634236: xor rdi, rsi
    rdi = v20797;

    // 0x14263423d: mov rcx, rdi
    rcx = v20808;

    // 0x142634244: mov rdx, rdi
    rdx = v20808;

    // 0x14263426f: mov rdi, rax
    rdi = v20736;

    // 0x142634272: xor rdi, rsi
    rdi = v20864;

    // 0x142634279: mov rcx, rdi
    rcx = v20875;

    // 0x142634280: mov r10, rdi
    r10 = v20875;

    // 0x1426342ab: xor rax, rsi
    rax = v20931;

    // 0x1426342b2: mov rcx, rax
    rcx = v20940;

    // 0x1426342b9: mov rdi, rax
    rdi = v20940;

    // 0x1426342c3: or r9, r8
    r9 = v20857;

    // 0x1426342df: or rax, r9
    rax = v20969;

    // 0x1426342eb: or r12, rcx
    r12 = v21027;

    // 0x1426342ee: mov rax, qword ptr [rbp - 0x318]
    rax = v7106;

    // 0x14263430b: mov rsi, rax
    rsi = v21058;

    // 0x14263430e: xor rsi, r8
    rsi = v21060;

    // 0x142634315: mov rcx, rsi
    rcx = v21071;

    // 0x14263431c: mov rdx, rsi
    rdx = v21071;

    // 0x142634333: mov rdi, rax
    rdi = v21058;

    // 0x142634336: xor rdi, rsi
    rdi = v21107;

    // 0x14263433d: mov rcx, rdi
    rcx = v21118;

    // 0x142634344: mov r9, rdi
    r9 = v21118;

    // 0x142634366: mov rdi, rax
    rdi = v21058;

    // 0x142634369: xor rdi, rsi
    rdi = v21169;

    // 0x142634370: mov rcx, rdi
    rcx = v21180;

    // 0x142634377: mov r8, rdi
    r8 = v21180;

    // 0x1426343a5: or rsi, rcx
    rsi = v21211;

    // 0x1426343b2: xor rax, rdi
    rax = v21252;

    // 0x1426343b9: mov rcx, rax
    rcx = v21261;

    // 0x1426343c0: mov r8, rax
    r8 = v21261;

    // 0x1426343c7: shr r8, cl
    r8 = v21276;

    // 0x1426343e4: or rax, rsi
    rax = v21245;

    // 0x1426343eb: mov rax, qword ptr [rbp - 0x2e8]
    rax = v8582;

    // 0x14263440f: mov rdi, rax
    rdi = v21365;

    // 0x142634412: xor rdi, rsi
    rdi = v21367;

    // 0x142634419: mov rcx, rdi
    rcx = v21378;

    // 0x142634420: mov rdx, rdi
    rdx = v21378;

    // 0x14263444b: mov r8, rax
    r8 = v21365;

    // 0x14263444e: xor r8, rdi
    r8 = v21434;

    // 0x142634455: mov rcx, r8
    rcx = v21445;

    // 0x14263445c: mov rsi, r8
    rsi = v21445;

    // 0x14263447a: mov r9, rax
    r9 = v21365;

    // 0x14263447d: xor r9, rdi
    r9 = v21492;

    // 0x142634484: mov rcx, r9
    rcx = v21503;

    // 0x14263448b: mov r8, r9
    r8 = v21503;

    // 0x1426344b6: xor rax, rsi
    rax = v21559;

    // 0x1426344bd: mov rcx, rax
    rcx = v21568;

    // 0x1426344c4: mov rdi, rax
    rdi = v21568;

    // 0x1426344db: or rcx, r10
    rcx = v21534;

    // 0x1426344f7: or rax, rcx
    rax = v21606;

    // 0x142634510: or r12, rdx
    r12 = 0xffffffff00000000;

    // 0x142634513: lea r9, [r12 + r11]
    r9 = 0xfffffffe00000000;

    // 0x142634517: or r11, r12
    r11 = v15946;

    // 0x14263451a: mov rax, r9
    rax = v21687;

    // 0x14263453b: mov r10d, 0xffff
    r10 = 0xffff;

    // 0x14263455c: mov rax, qword ptr [rbp - 0x150]
    rax = v17483;

    // 0x14263456a: mov rax, qword ptr [rbp - 0x160]
    rax = v18096;

    // 0x142634575: and r15, rbx
    r15 = v21407;

    // 0x14263458a: mov r11, qword ptr [rbp - 0x158]
    r11 = v18425;

    // 0x1426345a2: mov rdi, rax
    rdi = v21852;

    // 0x1426345a5: xor rdi, rdx
    rdi = v21854;

    // 0x1426345ac: mov rcx, rdi
    rcx = v21865;

    // 0x1426345b3: mov rsi, rdi
    rsi = v21865;

    // 0x1426345bd: and r15, r8
    r15 = v21671;

    // 0x1426345c0: or r15, r11
    r15 = 0xffffffffffffffff;

    // 0x1426345d4: mov r8, rax
    r8 = v21852;

    // 0x1426345d7: xor r8, rdi
    r8 = v21919;

    // 0x1426345de: mov rcx, r8
    rcx = v21930;

    // 0x1426345e5: mov rdx, r8
    rdx = v21930;

    // 0x142634603: mov r11, rax
    r11 = v21852;

    // 0x142634606: xor r11, r8
    r11 = v21977;

    // 0x14263460d: mov rcx, r11
    rcx = v21988;

    // 0x142634614: mov rdi, r11
    rdi = v21988;

    // 0x14263463f: xor rax, rsi
    rax = v22044;

    // 0x142634646: mov rcx, rax
    rcx = v22053;

    // 0x14263464d: mov r8, rax
    r8 = v22053;

    // 0x142634664: or rcx, rbx
    rcx = v22019;

    // 0x14263467e: or rax, rcx
    rax = v22091;

    // 0x1426346a0: mov r8, rsi
    r8 = v22151;

    // 0x1426346a3: xor r8, rdx
    r8 = v22153;

    // 0x1426346aa: mov rcx, r8
    rcx = v22164;

    // 0x1426346b1: mov rdi, r8
    rdi = v22164;

    // 0x1426346cc: mov r11, rsi
    r11 = v22151;

    // 0x1426346cf: xor r11, r8
    r11 = v22204;

    // 0x1426346d6: mov rcx, r11
    rcx = v22215;

    // 0x1426346dd: mov rdx, r11
    rdx = v22215;

    // 0x1426346fb: mov rbx, rsi
    rbx = v22151;

    // 0x1426346fe: xor rbx, r11
    rbx = v22262;

    // 0x142634701: imul rbx, r11
    rbx = 0xbc39f67fca3136f1;

    // 0x142634705: mov rcx, rbx
    rcx = v22273;

    // 0x14263470c: mov r8, rbx
    r8 = v22273;

    // 0x142634720: xor r14, rdi
    r14 = 0x0;

    // 0x142634737: xor rsi, rdi
    rsi = v22329;

    // 0x14263473e: mov rcx, rsi
    rcx = v22338;

    // 0x142634745: mov r11, rsi
    r11 = v22338;

    // 0x14263475c: or rcx, r14
    rcx = v22304;

    // 0x14263477a: or rsi, rcx
    rsi = v22376;

    // 0x142634780: mov rcx, qword ptr [rbp - 0x358]
    rcx = v6784;

    // 0x1426347a0: mov r11, rdi
    r11 = v22458;

    // 0x1426347a3: xor r11, rsi
    r11 = v22460;

    // 0x1426347aa: mov rcx, r11
    rcx = v22471;

    // 0x1426347b1: mov r8, r11
    r8 = v22471;

    // 0x1426347d3: mov rdx, rdi
    rdx = v22458;

    // 0x1426347d6: xor rdx, rax
    rdx = v22521;

    // 0x1426347dd: mov rcx, rdx
    rcx = v22532;

    // 0x1426347e4: mov rsi, rdx
    rsi = v22532;

    // 0x14263480f: mov rsi, rdi
    rsi = v22458;

    // 0x142634812: xor rsi, rdx
    rsi = v22588;

    // 0x142634819: mov rcx, rsi
    rcx = v22599;

    // 0x142634820: mov r11, rsi
    r11 = v22599;

    // 0x14263484b: xor rdi, rsi
    rdi = v22655;

    // 0x142634852: mov rcx, rdi
    rcx = v22664;

    // 0x142634859: mov r11, rdi
    r11 = v22664;

    // 0x142634863: or rdx, rax
    rdx = v22581;

    // 0x14263487f: or rax, rdx
    rax = v22693;

    // 0x14263488b: sub r13d, ecx
    r13 = 0xffffffff;

    // 0x14263488e: mov rax, qword ptr [rbp - 0x330]
    rax = v8405;

    // 0x1426348ab: mov rdx, rax
    rdx = v22782;

    // 0x1426348ae: xor rdx, rsi
    rdx = v22784;

    // 0x1426348b5: mov rcx, rdx
    rcx = v22795;

    // 0x1426348bc: mov rdi, rdx
    rdi = v22795;

    // 0x1426348d3: mov r11, rax
    r11 = v22782;

    // 0x1426348d6: xor r11, r8
    r11 = v22831;

    // 0x1426348dd: mov rcx, r11
    rcx = v22842;

    // 0x1426348e4: mov rdx, r11
    rdx = v22842;

    // 0x1426348eb: shr rdx, cl
    rdx = v22857;

    // 0x142634906: mov r8, rax
    r8 = v22782;

    // 0x142634909: xor r8, rsi
    r8 = v22893;

    // 0x142634910: mov rcx, r8
    rcx = v22904;

    // 0x142634917: mov r11, r8
    r11 = v22904;

    // 0x142634935: xor r11, rdx
    r11 = 0xf30682dc102a6e2c;

    // 0x142634945: or rsi, rcx
    rsi = v22935;

    // 0x142634948: movabs rdi, 0x74ee5b7446d5332d
    rdi = 0x74ee5b7446d5332d;

    // 0x142634952: xor rax, rdi
    rax = v22976;

    // 0x142634959: mov rcx, rax
    rcx = v22985;

    // 0x14263495c: shr rcx, 0x3c
    rcx = 0xc;

    // 0x142634960: mov r8, rax
    r8 = v22985;

    // 0x142634971: xor r8, rdx
    r8 = 0xad0733cc7cbb3e3b;

    // 0x142634983: or rax, rsi
    rax = v22969;

    // 0x142634986: sete dl
    rdx = 0x1;

    // 0x142634989: mov eax, 0xffffff
    rax = 0xffffff;

    // 0x1403c6e23: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x6e;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6e28;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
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
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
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
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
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
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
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
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef97 = t291;
    *(uint8_t*)0x7fff001fef96 = t292;
    *(uint8_t*)0x7fff001fef95 = t293;
    *(uint8_t*)0x7fff001fef94 = t294;
    *(uint8_t*)0x7fff001fef93 = t295;
    *(uint8_t*)0x7fff001fef92 = t296;
    *(uint8_t*)0x7fff001fef91 = t297;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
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
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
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

    // 0x1403c6e32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d3c76a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x14;
    *(uint8_t*)0x7fff001fee46 = 0x3d;
    *(uint8_t*)0x7fff001fee45 = 0x76;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0xf3;
    *(uint8_t*)0x7fff001fee42 = 0x8c;
    *(uint8_t*)0x7fff001fee41 = 0xa2;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d3c77b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5e;
    *(uint8_t*)0x7fff001fefde = 0x6b;
    *(uint8_t*)0x7fff001fefdd = 0x77;
    *(uint8_t*)0x7fff001fefdc = 0x41;
    *(uint8_t*)0x7fff001fefdb = 0xcc;
    *(uint8_t*)0x7fff001fefda = 0xbd;
    *(uint8_t*)0x7fff001fefd9 = 0xe6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426308cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426308fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1c51ad7150d8bdb1;

    // 0x142630900: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x142630910: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1c51ad7150d8bdb2;

    // 0x142630927: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2840;

    // 0x142630942: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x142630958: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t312;
    *(uint8_t*)0x7fff001febc6 = t313;
    *(uint8_t*)0x7fff001febc5 = t314;
    *(uint8_t*)0x7fff001febc4 = t315;
    *(uint8_t*)0x7fff001febc3 = t316;
    *(uint8_t*)0x7fff001febc2 = t317;
    *(uint8_t*)0x7fff001febc1 = t318;
    *(uint64_t*)0x7fff001febc0 = v2908;

    // 0x1426309ac: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3005;

    // 0x1426309c1: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1426309c5: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfb04f6b032eeb4ab;

    // 0x1426309d9: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfb04f6b032eeb4ac;

    // 0x1426309f0: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v2986;

    // 0x142630a15: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x89f7f629607506ed;

    // 0x142630a28: cmp rsi, r8
    *(bytes<0>*)<sym> = 0x89f7f629607506ee;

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
    *(uint8_t*)0x7fff001fed7f = t319;
    *(uint8_t*)0x7fff001fed7e = t320;
    *(uint8_t*)0x7fff001fed7d = t321;
    *(uint8_t*)0x7fff001fed7c = t322;
    *(uint8_t*)0x7fff001fed7b = t323;
    *(uint8_t*)0x7fff001fed7a = t324;
    *(uint8_t*)0x7fff001fed79 = t325;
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
    *(uint8_t*)0x7fff001febd7 = t326;
    *(uint8_t*)0x7fff001febd6 = t327;
    *(uint8_t*)0x7fff001febd5 = t328;
    *(uint8_t*)0x7fff001febd4 = t329;
    *(uint8_t*)0x7fff001febd3 = t330;
    *(uint8_t*)0x7fff001febd2 = t331;
    *(uint8_t*)0x7fff001febd1 = t332;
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
    *(uint8_t*)0x7fff001febcf = t333;
    *(uint8_t*)0x7fff001febce = t334;
    *(uint8_t*)0x7fff001febcd = t335;
    *(uint8_t*)0x7fff001febcc = t336;
    *(uint8_t*)0x7fff001febcb = t337;
    *(uint8_t*)0x7fff001febca = t338;
    *(uint8_t*)0x7fff001febc9 = t339;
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
    *(uint8_t*)0x7fff001febdf = t340;
    *(uint8_t*)0x7fff001febde = t341;
    *(uint8_t*)0x7fff001febdd = t342;
    *(uint8_t*)0x7fff001febdc = t343;
    *(uint8_t*)0x7fff001febdb = t344;
    *(uint8_t*)0x7fff001febda = t345;
    *(uint8_t*)0x7fff001febd9 = t346;
    *(uint64_t*)0x7fff001febd8 = v3291;

    // 0x142630ad6: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t347;
    *(uint8_t*)0x7fff001fed3e = t348;
    *(uint8_t*)0x7fff001fed3d = t349;
    *(uint8_t*)0x7fff001fed3c = t350;
    *(uint8_t*)0x7fff001fed3b = t351;
    *(uint8_t*)0x7fff001fed3a = t352;
    *(uint8_t*)0x7fff001fed39 = t353;
    *(uint64_t*)0x7fff001fed38 = v3304;

    // 0x142630ae5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3317;

    // 0x142630af1: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3330;

    // 0x142630b00: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = t354;
    *(uint8_t*)0x7fff001feba6 = t355;
    *(uint8_t*)0x7fff001feba5 = t356;
    *(uint8_t*)0x7fff001feba4 = t357;
    *(uint8_t*)0x7fff001feba3 = t358;
    *(uint8_t*)0x7fff001feba2 = t359;
    *(uint8_t*)0x7fff001feba1 = t360;
    *(uint64_t*)0x7fff001feba0 = v3343;

    // 0x142630b0f: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v3356;

    // 0x142630b1e: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v3369;

    // 0x142630b2d: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3382;

    // 0x142630b3c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t361;
    *(uint8_t*)0x7fff001fed46 = t362;
    *(uint8_t*)0x7fff001fed45 = t363;
    *(uint8_t*)0x7fff001fed44 = t364;
    *(uint8_t*)0x7fff001fed43 = t365;
    *(uint8_t*)0x7fff001fed42 = t366;
    *(uint8_t*)0x7fff001fed41 = t367;
    *(uint64_t*)0x7fff001fed40 = v3395;

    // 0x142630b4b: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3408;

    // 0x142630b5a: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3421;

    // 0x142630b69: mov qword ptr [rbp - 0x348], r9
    *(uint8_t*)0x7fff001feaef = t368;
    *(uint8_t*)0x7fff001feaee = t369;
    *(uint8_t*)0x7fff001feaed = t370;
    *(uint8_t*)0x7fff001feaec = t371;
    *(uint8_t*)0x7fff001feaeb = t372;
    *(uint8_t*)0x7fff001feaea = t373;
    *(uint8_t*)0x7fff001feae9 = t374;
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
    *(uint8_t*)0x7fff001fec6a = 0xbb;
    *(uint8_t*)0x7fff001fec69 = 0xb8;
    *(uint8_t*)0x7fff001fec68 = 0x5;
    *(uint32_t*)0x7fff001fec68 = 0xbbb805;

    // 0x142630fe9: cmp bl, cl
    *(bytes<0>*)<sym> = 0x5;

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
    *(bytes<0>*)<sym> = 0x5;

    // 0x142631067: cmp dl, al
    *(bytes<0>*)<sym> = 0xff;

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
    *(uint8_t*)0x7fff001fec65 = 0xbb;
    *(uint8_t*)0x7fff001fec64 = 0x18;
    *(uint32_t*)0x7fff001fec64 = 0xbb18;

    // 0x1426310dd: cmp bl, cl
    *(bytes<0>*)<sym> = 0x18;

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
    *(bytes<0>*)<sym> = 0x12;

    // 0x14263117c: cmp r13b, cl
    *(bytes<0>*)<sym> = 0xf2;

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
    *(bytes<0>*)<sym> = 0x8e0d155903e38e4c;

    // 0x142631216: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x142631223: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x32;
    *(uint8_t*)0x7fff001fed1e = 0xb8;
    *(uint8_t*)0x7fff001fed1d = 0x45;
    *(uint8_t*)0x7fff001fed1c = 0xa5;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5521;

    // 0x14263124f: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v5639;

    // 0x142631265: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x842393b217c9c8bd;

    // 0x14263126e: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1426312aa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbb3c7c3d1375807a;

    // 0x1426312b5: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1426312fa: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631306: cmp r10b, sil
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(uint8_t*)0x7fff001fec5a = 0xbb;
    *(uint8_t*)0x7fff001fec59 = 0xb8;
    *(uint8_t*)0x7fff001fec58 = 0x5;
    *(uint32_t*)0x7fff001fec58 = 0xbbb805;

    // 0x142631555: cmp sil, cl
    *(bytes<0>*)<sym> = 0x5;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0x25c460cf222b4938;

    // 0x142631655: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142631687: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v7240;

    // 0x14263169a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x42110f17f502624c;

    // 0x1426316a0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7363;

    // 0x1426316df: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3d1a5690453936db;

    // 0x1426316e5: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x14263170f: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14263171f: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142631740: mov dword ptr [rbp - 0x1e4], edx
    *(uint8_t*)0x7fff001fec4f = 0xcc;
    *(uint8_t*)0x7fff001fec4e = 0xbd;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0xccbd0000;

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
    *(uint8_t*)0x7fff001fec6f = 0x88;
    *(uint8_t*)0x7fff001fec6e = 0x75;
    *(uint8_t*)0x7fff001fec6d = 0xa5;
    *(uint8_t*)0x7fff001fec6c = 0xe;
    *(uint32_t*)0x7fff001fec6c = 0x8875a50e;

    // 0x1426317ff: cmp dl, cl
    *(bytes<0>*)<sym> = 0xe;

    // 0x14263180e: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x2e;
    *(uint32_t*)0x7fff001fec70 = 0x2e;

    // 0x142631845: mov dword ptr [rbp - 0x1d4], edx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1b;
    *(uint32_t*)0x7fff001fec5c = 0x1b;

    // 0x142631859: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x1b;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0x4;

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
    *(bytes<0>*)<sym> = 0xd911bab0bfa421f8;

    // 0x142631a31: mov dword ptr [rbp - 4], edx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x142631a66: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0xad;
    *(uint8_t*)0x7fff001fed16 = 0x37;
    *(uint8_t*)0x7fff001fed15 = 0x26;
    *(uint8_t*)0x7fff001fed14 = 0x20;
    *(uint64_t*)0x7fff001fed10 = v8718;

    // 0x142631a79: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8d1b34bf93f523ef;

    // 0x142631a81: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x142631ac0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdf95fb94a9444e44;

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
    *(uint8_t*)0x7fff001feb87 = 0x32;
    *(uint8_t*)0x7fff001feb86 = 0x55;
    *(uint8_t*)0x7fff001feb85 = 0xbd;
    *(uint8_t*)0x7fff001feb84 = 0x7f;
    *(uint8_t*)0x7fff001feb83 = 0xac;
    *(uint8_t*)0x7fff001feb82 = 0xa3;
    *(uint8_t*)0x7fff001feb81 = 0x8e;
    *(uint64_t*)0x7fff001feb80 = v9375;

    // 0x142631d18: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x33;
    *(uint8_t*)0x7fff001feca6 = 0x7e;
    *(uint8_t*)0x7fff001feca5 = 0x87;
    *(uint8_t*)0x7fff001feca4 = 0xdf;
    *(uint8_t*)0x7fff001feca3 = 0x9a;
    *(uint8_t*)0x7fff001feca2 = 0x5;
    *(uint8_t*)0x7fff001feca1 = 0xfa;
    *(uint64_t*)0x7fff001feca0 = v9596;

    // 0x142631d71: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x3e;
    *(uint8_t*)0x7fff001fecae = 0x46;
    *(uint8_t*)0x7fff001fecad = 0x42;
    *(uint8_t*)0x7fff001fecac = 0x6a;
    *(uint8_t*)0x7fff001fecab = 0x6d;
    *(uint8_t*)0x7fff001fecaa = 0x9c;
    *(uint8_t*)0x7fff001feca9 = 0x27;
    *(uint64_t*)0x7fff001feca8 = v9704;

    // 0x142631e5e: mov dword ptr [rbp - 0x1d0], ebx
    *(uint8_t*)0x7fff001fec63 = 0xc8;
    *(uint8_t*)0x7fff001fec62 = 0xde;
    *(uint8_t*)0x7fff001fec61 = 0x74;
    *(uint8_t*)0x7fff001fec60 = 0x44;
    *(uint32_t*)0x7fff001fec60 = 0xc8de7444;

    // 0x142631e71: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x1c;
    *(uint8_t*)0x7fff001febfe = 0xe1;
    *(uint8_t*)0x7fff001febfd = 0x82;
    *(uint8_t*)0x7fff001febfc = 0x28;
    *(uint8_t*)0x7fff001febfb = 0x83;
    *(uint8_t*)0x7fff001febfa = 0xa2;
    *(uint8_t*)0x7fff001febf9 = 0x64;
    *(uint64_t*)0x7fff001febf8 = v9987;

    // 0x142631e85: mov qword ptr [rbp - 0x298], r11
    *(uint8_t*)0x7fff001feb9f = 0xf6;
    *(uint8_t*)0x7fff001feb9e = 0x27;
    *(uint8_t*)0x7fff001feb9d = 0xea;
    *(uint8_t*)0x7fff001feb9c = 0x84;
    *(uint8_t*)0x7fff001feb9b = 0x39;
    *(uint8_t*)0x7fff001feb9a = 0x20;
    *(uint8_t*)0x7fff001feb99 = 0xcb;
    *(uint64_t*)0x7fff001feb98 = v10007;

    // 0x142631e90: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v10026;

    // 0x142631e9a: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t375;
    *(uint8_t*)0x7fff001fec9e = t376;
    *(uint8_t*)0x7fff001fec9d = t377;
    *(uint8_t*)0x7fff001fec9c = t378;
    *(uint8_t*)0x7fff001fec9b = t379;
    *(uint8_t*)0x7fff001fec9a = t380;
    *(uint8_t*)0x7fff001fec99 = t381;
    *(uint64_t*)0x7fff001fec98 = v10041;

    // 0x142631ef1: cmp r12, rcx
    *(bytes<0>*)<sym> = t382;

    // 0x142631f27: and r14d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x142631f2a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t384;
    *(uint8_t*)0x7fff001fede6 = t385;
    *(uint8_t*)0x7fff001fede5 = t386;
    *(uint8_t*)0x7fff001fede4 = t387;
    *(uint8_t*)0x7fff001fede3 = t388;
    *(uint8_t*)0x7fff001fede2 = t389;
    *(uint8_t*)0x7fff001fede1 = t390;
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
    *(uint8_t*)0x7fff001fec07 = t391;
    *(uint8_t*)0x7fff001fec06 = t392;
    *(uint8_t*)0x7fff001fec05 = t393;
    *(uint8_t*)0x7fff001fec04 = t394;
    *(uint8_t*)0x7fff001fec03 = t395;
    *(uint8_t*)0x7fff001fec02 = t396;
    *(uint8_t*)0x7fff001fec01 = t397;
    *(uint64_t*)0x7fff001fec00 = v10338;

    // 0x142631fe0: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = t398;
    *(uint8_t*)0x7fff001fec0e = t399;
    *(uint8_t*)0x7fff001fec0d = t400;
    *(uint8_t*)0x7fff001fec0c = t401;
    *(uint8_t*)0x7fff001fec0b = t402;
    *(uint8_t*)0x7fff001fec0a = t403;
    *(uint8_t*)0x7fff001fec09 = t404;
    *(uint64_t*)0x7fff001fec08 = v10420;

    // 0x142631fea: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = t405;
    *(uint8_t*)0x7fff001fee2a = t405;

    // 0x142632029: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t406;
    *(uint8_t*)0x7fff001fec16 = t407;
    *(uint8_t*)0x7fff001fec15 = t408;
    *(uint8_t*)0x7fff001fec14 = t409;
    *(uint8_t*)0x7fff001fec13 = t410;
    *(uint8_t*)0x7fff001fec12 = t411;
    *(uint8_t*)0x7fff001fec11 = t412;
    *(uint64_t*)0x7fff001fec10 = v10504;

    // 0x142632034: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = t413;
    *(uint8_t*)0x7fff001fee2b = t413;

    // 0x142632064: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = t414;
    *(uint8_t*)0x7fff001fecb6 = t415;
    *(uint8_t*)0x7fff001fecb5 = t416;
    *(uint8_t*)0x7fff001fecb4 = t417;
    *(uint8_t*)0x7fff001fecb3 = t418;
    *(uint8_t*)0x7fff001fecb2 = t419;
    *(uint8_t*)0x7fff001fecb1 = t420;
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
    *(bytes<0>*)<sym> = t421;

    // 0x142632180: movzx edx, dl
    *(bytes<0>*)<sym> = t422;
    *(bytes<0>*)<sym> = t423;

    // 0x142632183: and edx, eax
    *(bytes<0>*)<sym> = t424;

    // 0x142632185: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t425;
    *(uint8_t*)0x7fff001fed3e = t426;
    *(uint8_t*)0x7fff001fed3d = t427;
    *(uint8_t*)0x7fff001fed3c = t428;
    *(uint8_t*)0x7fff001fed3b = t429;
    *(uint8_t*)0x7fff001fed3a = t430;
    *(uint8_t*)0x7fff001fed39 = t431;
    *(uint64_t*)0x7fff001fed38 = v10929;

    // 0x1426321ac: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xc6;
    *(uint8_t*)0x7fff001fecc6 = 0x3a;
    *(uint8_t*)0x7fff001fecc5 = 0xd1;
    *(uint8_t*)0x7fff001fecc4 = 0x21;
    *(uint8_t*)0x7fff001fecc3 = 0xaa;
    *(uint8_t*)0x7fff001fecc2 = 0x23;
    *(uint8_t*)0x7fff001fecc1 = 0x8f;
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
    *(bytes<0>*)<sym> = t432;

    // 0x142632251: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t433;

    // 0x142632290: cmp r10, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x1426322cb: mov ecx, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1426322d9: cmp r8, rdx
    *(bytes<0>*)<sym> = t436;

    // 0x1426322e4: mov dword ptr [rbp - 0x1bc], eax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = t437;
    *(uint32_t*)0x7fff001fec74 = t438;

    // 0x1426322ea: movzx ecx, cl
    *(bytes<0>*)<sym> = t439;
    *(bytes<0>*)<sym> = t440;

    // 0x1426322ed: and ecx, eax
    *(bytes<0>*)<sym> = t441;

    // 0x142632303: or edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t442;

    // 0x14263230c: or ecx, edx
    *(bytes<0>*)<sym> = t443;

    // 0x142632317: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x14263231a: or ecx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t444;

    // 0x14263231d: or ecx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x14263231f: or ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t446;

    // 0x14263232b: or ebx, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x142632344: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11474;

    // 0x14263245a: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11796;

    // 0x14263246e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v11829;

    // 0x14263249e: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x18;
    *(uint8_t*)0x7fff001fecce = 0x43;
    *(uint8_t*)0x7fff001feccd = 0x8a;
    *(uint8_t*)0x7fff001feccc = 0x4a;
    *(uint8_t*)0x7fff001feccb = 0xef;
    *(uint8_t*)0x7fff001fecca = 0x36;
    *(uint8_t*)0x7fff001fecc9 = 0xec;
    *(uint64_t*)0x7fff001fecc8 = v11893;

    // 0x1426324d7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11973;

    // 0x1426324ee: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t448;
    *(uint8_t*)0x7fff001fed9e = t449;
    *(uint8_t*)0x7fff001fed9d = t450;
    *(uint8_t*)0x7fff001fed9c = t451;
    *(uint8_t*)0x7fff001fed9b = t452;
    *(uint8_t*)0x7fff001fed9a = t453;
    *(uint8_t*)0x7fff001fed99 = t454;
    *(uint64_t*)0x7fff001fed98 = v12007;

    // 0x14263251d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t455;
    *(uint8_t*)0x7fff001fed4e = t456;
    *(uint8_t*)0x7fff001fed4d = t457;
    *(uint8_t*)0x7fff001fed4c = t458;
    *(uint8_t*)0x7fff001fed4b = t459;
    *(uint8_t*)0x7fff001fed4a = t460;
    *(uint8_t*)0x7fff001fed49 = t461;
    *(uint64_t*)0x7fff001fed48 = v12038;

    // 0x1426325c3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t462;
    *(uint8_t*)0x7fff001fed7e = t463;
    *(uint8_t*)0x7fff001fed7d = t464;
    *(uint8_t*)0x7fff001fed7c = t465;
    *(uint8_t*)0x7fff001fed7b = t466;
    *(uint8_t*)0x7fff001fed7a = t467;
    *(uint8_t*)0x7fff001fed79 = t468;
    *(uint64_t*)0x7fff001fed78 = v12265;

    // 0x14263260f: movzx eax, al
    *(bytes<0>*)<sym> = t469;
    *(bytes<0>*)<sym> = t470;

    // 0x142632612: or eax, r9d
    *(bytes<0>*)<sym> = t471;

    // 0x142632618: and eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t472;

    // 0x142632621: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t473;
    *(uint8_t*)0x7fff001fee16 = t474;
    *(uint8_t*)0x7fff001fee15 = t475;
    *(uint8_t*)0x7fff001fee14 = t476;
    *(uint8_t*)0x7fff001fee13 = t477;
    *(uint8_t*)0x7fff001fee12 = t478;
    *(uint8_t*)0x7fff001fee11 = t479;
    *(uint64_t*)0x7fff001fee10 = v12358;

    // 0x1426326bc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12521;

    // 0x14263270b: mov eax, dword ptr [rbp - 0x1bc]
    *(bytes<0>*)<sym> = t438;

    // 0x142632717: movzx eax, al
    *(bytes<0>*)<sym> = t480;
    *(bytes<0>*)<sym> = t481;

    // 0x14263271a: mov edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t433;

    // 0x142632720: and edx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x142632736: or eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t483;

    // 0x14263273f: or edx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x142632741: or edx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t485;

    // 0x142632744: or edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t486;

    // 0x142632747: or edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t487;

    // 0x142632751: or eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x142632756: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12762;

    // 0x1426327af: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12820;

    // 0x1426327be: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12910;

    // 0x1426327c5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12929;

    // 0x14263280a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t489;
    *(uint8_t*)0x7fff001fed96 = t490;
    *(uint8_t*)0x7fff001fed95 = t491;
    *(uint8_t*)0x7fff001fed94 = t492;
    *(uint8_t*)0x7fff001fed93 = t493;
    *(uint8_t*)0x7fff001fed92 = t494;
    *(uint8_t*)0x7fff001fed91 = t495;
    *(uint64_t*)0x7fff001fed90 = v12994;

    // 0x142632822: mov eax, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x14263284b: movzx edx, dl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x142632873: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t499;
    *(uint8_t*)0x7fff001fedee = t500;
    *(uint8_t*)0x7fff001feded = t501;
    *(uint8_t*)0x7fff001fedec = t502;
    *(uint8_t*)0x7fff001fedeb = t503;
    *(uint8_t*)0x7fff001fedea = t504;
    *(uint8_t*)0x7fff001fede9 = t505;
    *(uint64_t*)0x7fff001fede8 = v13107;

    // 0x142632918: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t506;
    *(uint8_t*)0x7fff001fedf6 = t507;
    *(uint8_t*)0x7fff001fedf5 = t508;
    *(uint8_t*)0x7fff001fedf4 = t509;
    *(uint8_t*)0x7fff001fedf3 = t510;
    *(uint8_t*)0x7fff001fedf2 = t511;
    *(uint8_t*)0x7fff001fedf1 = t512;
    *(uint64_t*)0x7fff001fedf0 = v13290;

    // 0x142632990: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t513;
    *(uint8_t*)0x7fff001fed6e = t514;
    *(uint8_t*)0x7fff001fed6d = t515;
    *(uint8_t*)0x7fff001fed6c = t516;
    *(uint8_t*)0x7fff001fed6b = t517;
    *(uint8_t*)0x7fff001fed6a = t518;
    *(uint8_t*)0x7fff001fed69 = t519;
    *(uint64_t*)0x7fff001fed68 = v13438;

    // 0x1426329ba: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t520;
    *(uint8_t*)0x7fff001fed76 = t521;
    *(uint8_t*)0x7fff001fed75 = t522;
    *(uint8_t*)0x7fff001fed74 = t523;
    *(uint8_t*)0x7fff001fed73 = t524;
    *(uint8_t*)0x7fff001fed72 = t525;
    *(uint8_t*)0x7fff001fed71 = t526;
    *(uint64_t*)0x7fff001fed70 = v13473;

    // 0x1426329dd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13500;

    // 0x142632a5d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v13613;

    // 0x142632a7b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v13651;

    // 0x142632aa0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13696;

    // 0x142632aae: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v13724;

    // 0x142632ab8: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v13743;

    // 0x142632abf: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13762;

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
    *(uint64_t*)0x7fff001fece0 = v17483;

    // 0x142633918: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xff;
    *(uint64_t*)0x7fff001fecd0 = v18096;

    // 0x142633a2c: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v18425;

    // 0x142633b3c: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0xff;

    // 0x142633b4a: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x142633bcc: mov dword ptr [rax + rdx], esi
    *(uint32_t*)0x7fff001feab0 = 0xc8de7444;

    // 0x142633c33: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001feab0 = v19012;

    // 0x142633c86: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001feab7 = 0x32;
    *(uint8_t*)0x7fff001feab6 = 0x55;
    *(uint8_t*)0x7fff001feab5 = 0xbd;
    *(uint8_t*)0x7fff001feab4 = 0x7f;
    *(uint8_t*)0x7fff001feab3 = 0xac;
    *(uint8_t*)0x7fff001feab2 = 0xa3;
    *(uint8_t*)0x7fff001feab1 = 0x8e;
    *(uint64_t*)0x7fff001feab0 = v19092;

    // 0x142633cb4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19139;

    // 0x142633cbe: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19158;

    // 0x142633cec: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t527;
    *(uint8_t*)0x7fff001fed5e = t528;
    *(uint8_t*)0x7fff001fed5d = t529;
    *(uint8_t*)0x7fff001fed5c = t530;
    *(uint8_t*)0x7fff001fed5b = t531;
    *(uint8_t*)0x7fff001fed5a = t532;
    *(uint8_t*)0x7fff001fed59 = t533;
    *(uint64_t*)0x7fff001fed58 = v19216;

    // 0x142633d6f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19329;

    // 0x142633d79: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19348;

    // 0x142633d94: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19378;

    // 0x142633db9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19423;

    // 0x142633dca: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19451;

    // 0x142633dd4: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19470;

    // 0x142633ddb: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19489;

    // 0x142634520: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21698;
```
