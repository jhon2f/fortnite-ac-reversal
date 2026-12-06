# Devirtualized pseudocode — chain driver_140494341

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494341` |
| seed | `0xb30ddba872a2b216` |
| insns_emulated | `1377` |
| expected_insns | `1233` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1189 |
| raw mem_writes | 1864 |
| stmts after lifting | 3053 |
| constant-only writes before fold | 1879 |
| constant-only writes after fold  | 1879 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1087 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0xb562dc9e90207804
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v5112 ^ v5110)
    t3 = (v5116 * v5110)
    t4 = (v5127 >> 0x3c)
    t5 = (v5136 >> 0x20)
    t6 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
    t7 = (v5145 ^ v5123)
    t8 = (v5161 ^ v5159)
    t9 = (v5165 * v5159)
   t10 = (v5176 >> 0x3c)
   t11 = (v5185 >> 0x20)
   t12 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t13 = (v5152 * v5110)
   t14 = (v5194 ^ v5172)
   t15 = (v5205 * v5159)
   t16 = (v5201 ^ v5212)
   t17 = concat(0x0, ((v5284 == 1) ? 0x1 : 0x0))
   t18 = (v5301 ^ v5299)
   t19 = (v5303 * v5299)
   t20 = (v5314 >> 0x3c)
   t21 = (v5323 >> 0x20)
   t22 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t23 = (v5332 ^ v5310)
   t24 = (v5339 * v5299)
   t25 = (v5346 ^ v5212)
   t26 = concat(0x7fff001fee, ((v5365 == 1) ? 0x1 : 0x0))
   t27 = (v5375 ^ v5373)
   t28 = (v5390 * v5373)
   t29 = (v5401 >> 0x3c)
   t30 = (v5410 >> 0x20)
   t31 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
   t32 = (v5419 ^ v5397)
   t33 = (v5741 * v5373)
   t34 = zext<?>(v5752)
   t35 = concat(extract<63:8>(v5753), (((v5284 == 1) ? 0x1 : 0x0) & ((v5365 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v5753), ((((v5284 == 1) ? 0x1 : 0x0) & ((v5365 == 1) ? 0x1 : 0x0)) & v4984))
   t37 = (v5748 ^ v5212)
   t38 = concat(0x0, ((v5791 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5795)
   t40 = (v5807 ^ v5805)
   t41 = (v5809 * v5805)
   t42 = (v5820 >> 0x3c)
   t43 = (v5829 >> 0x20)
   t44 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t45 = (v5838 ^ v5816)
   t46 = (v5851 * v5805)
   t47 = (v5858 ^ v5212)
   t48 = (v5901 - v5893)
   t49 = (v5911 + v5903)
   t50 = zext<?>(v5922)
   t51 = zext<?>(v5925)
   t52 = (v5913 * v5926)
   t53 = (v5950 - v5944)
   t54 = (v5968 ^ v5966)
   t55 = (v5970 * v5966)
   t56 = (v5981 >> 0x3c)
   t57 = (v5990 >> 0x20)
   t58 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t59 = (v6008 ^ v6006)
   t60 = (v6010 * v6006)
   t61 = (v6021 >> 0x3c)
   t62 = (v6030 >> 0x20)
   t63 = (v6032 >> (zext<64>(extract<7:0>(v6023)) & 0x3f))
   t64 = (v5999 ^ v5977)
   t65 = (v6046 * v5966)
   t66 = (v6039 ^ v6017)
   t67 = (v6057 * v6006)
   t68 = (v6064 ^ v6053)
   t69 = (v6119 ^ v6117)
   t70 = (v6121 * v6117)
   t71 = (v6132 >> 0x3c)
   t72 = (v6141 >> 0x20)
   t73 = (v6143 >> (zext<64>(extract<7:0>(v6134)) & 0x3f))
   t74 = (v6150 ^ v6128)
   t75 = (v6169 * v6117)
   t76 = (v6176 ^ v6053)
   t77 = concat(extract<63:8>(v5977), ((v6195 == 1) ? 0x1 : 0x0))
   t78 = (v6205 ^ v6203)
   t79 = (v6207 * v6203)
   t80 = (v6218 >> 0x3c)
   t81 = (v6227 >> 0x20)
   t82 = (v6229 >> (zext<64>(extract<7:0>(v6220)) & 0x3f))
   t83 = (v6236 ^ v6214)
   t84 = (v6243 * v6203)
   t85 = (v6250 ^ v6053)
   t86 = concat(extract<63:8>(v6254), ((v6269 == 1) ? 0x1 : 0x0))
   t87 = (v5594 ^ v6385)
   t88 = (v6387 * v6385)
   t89 = (v6398 >> 0x3c)
   t90 = (v6407 >> 0x20)
   t91 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
   t92 = (v6416 ^ v6394)
   t93 = (v6440 * v6385)
   t94 = (v6447 ^ v6053)
   t95 = (v6451 - v5893)
   t96 = (v6458 - v5944)
   t97 = (v6482 + v6474)
   t98 = (v6492 + v5944)
   t99 = (v6516 + v6508)
  t100 = concat(extract<63:8>(v5977), (((v6195 == 1) ? 0x1 : 0x0) & ((v6111 == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v5977), ((((v6195 == 1) ? 0x1 : 0x0) & ((v6111 == 1) ? 0x1 : 0x0)) & ((v6269 == 1) ? 0x1 : 0x0)))
  t102 = zext<?>(v6541)
  t103 = (v6599 - v6591)
  t104 = (v6609 + v6601)
  t105 = (v6611 * v6665)
  t106 = (v6648 + v6674)
  t107 = (v6710 - v6708)
  t108 = (v6712 * v6665)
  t109 = (v6720 + v6708)
  t110 = (v6777 * v6656)
  t111 = (v6775 + v6793)
  t112 = -(v6793)
  t113 = (v6836 * v6708)
  t114 = (v6860 - v6856)
  t115 = (v6846 - v6856)
  t116 = (v6876 * v6656)
  t117 = (v6868 + v6892)
  t118 = (v6884 - v6892)
  t119 = zext<?>(v6974)
  t120 = concat(extract<63:8>(v6975), (((v5791 == 1) ? 0x1 : 0x0) & ((v5365 == 1) ? 0x1 : 0x0)))
  t121 = concat(extract<63:8>(v6975), ((((v5791 == 1) ? 0x1 : 0x0) & ((v5365 == 1) ? 0x1 : 0x0)) & 0x1))
  t122 = zext<?>(v6994)
  t123 = zext<?>(v6999)
  t124 = concat(extract<63:8>(v6995), ((v6111 == 1) ? 0x1 : 0x0))
  t125 = concat(extract<63:8>(v6995), (((v6111 == 1) ? 0x1 : 0x0) & ((v6269 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v6995), ((((v6111 == 1) ? 0x1 : 0x0) & ((v6269 == 1) ? 0x1 : 0x0)) & ((v6195 == 1) ? 0x1 : 0x0)))
  t127 = zext<?>(v7035)
  t128 = zext<?>(v7040)
  t129 = (v7068 | v7000)
  t130 = (v6761 | v6656)
  t131 = (v7162 * v7177)
  t132 = (v7220 * v7177)
  t133 = (v7224 + v2853)
  t134 = (v7599 * v7601)
  t135 = (v7625 - v7621)
  t136 = (v7609 - v7621)
  t137 = (v7641 * v7657)
  t138 = (v7633 + v7659)
  t139 = (v7649 - v7659)
  t140 = (v7704 * v7708)
  t141 = (v7714 * v7710)
  t142 = (v7716 + v7708)
  t143 = (v7728 - v7708)
  t144 = (v7738 * v7710)
  t145 = (v7740 + v7730)
  t146 = (v7775 * v7777)
  t147 = (v7801 - v7797)
  t148 = (v7785 - v7797)
  t149 = (v7817 * v7706)
  t150 = (v7809 + v7833)
  t151 = (v7825 - v7833)
  t152 = (v7898 * v7878)
  t153 = (v7904 - v7894)
  t154 = (v7884 - v7894)
  t155 = (v7914 * v7706)
  t156 = (v7912 + v7930)
  t157 = (v7922 - v7930)
  t158 = (v7973 * v7975)
  t159 = (v7997 - v7993)
  t160 = (v7983 - v7993)
  t161 = (v8013 * v7706)
  t162 = (v8005 + v8029)
  t163 = (v8021 - v8029)
  t164 = (v8417 - v8419)
  t165 = (v8421 * v6665)
  t166 = (v8429 + v8419)
  t167 = (v8793 + v5438)
  t168 = (v8815 + v8813)
  t169 = (v8817 * v8825)
  t170 = (v8927 * v8825)
  t171 = (v8921 - v8935)
  t172 = (v8949 + v8947)
  t173 = (v8963 + v8935)
  t174 = (v8979 + v6557)
  t175 = (v8995 + v8987)
  t176 = (v9087 * v9302)
  t177 = (v9308 >> 0x20)
  t178 = (v9317 >> 0x3c)
  t179 = (v9310 >> (zext<64>(extract<7:0>(v9319)) & 0x3f))
  t180 = (v9326 ^ v9304)
  t181 = (v9335 * v9302)
  t182 = (v9342 ^ v9298)
  t183 = (v9353 * v9346)
  t184 = (v9359 ^ v9355)
  t185 = concat(extract<63:8>(v9361), 0x0)
  t186 = concat(extract<63:8>(v9361), 0x8)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = (v5262 - v5269)
  t272 = (v5350 - v5357)
  t273 = ((v5365 == 1) ? 0x1 : 0x0)
  t274 = extract<63:56>(v5163)
  t275 = extract<55:48>(v5163)
  t276 = extract<47:40>(v5163)
  t277 = extract<39:32>(v5163)
  t278 = extract<31:24>(v5163)
  t279 = extract<23:16>(v5163)
  t280 = extract<15:8>(v5163)
  t281 = extract<63:56>(v5451)
  t282 = extract<55:48>(v5451)
  t283 = extract<47:40>(v5451)
  t284 = extract<39:32>(v5451)
  t285 = extract<31:24>(v5451)
  t286 = extract<23:16>(v5451)
  t287 = extract<15:8>(v5451)
  t288 = extract<63:56>(v5464)
  t289 = extract<55:48>(v5464)
  t290 = extract<47:40>(v5464)
  t291 = extract<39:32>(v5464)
  t292 = extract<31:24>(v5464)
  t293 = extract<23:16>(v5464)
  t294 = extract<15:8>(v5464)
  t295 = extract<63:56>(v5490)
  t296 = extract<55:48>(v5490)
  t297 = extract<47:40>(v5490)
  t298 = extract<39:32>(v5490)
  t299 = extract<31:24>(v5490)
  t300 = extract<23:16>(v5490)
  t301 = extract<15:8>(v5490)
  t302 = extract<63:56>(v5529)
  t303 = extract<55:48>(v5529)
  t304 = extract<47:40>(v5529)
  t305 = extract<39:32>(v5529)
  t306 = extract<31:24>(v5529)
  t307 = extract<23:16>(v5529)
  t308 = extract<15:8>(v5529)
  t309 = extract<63:56>(v5596)
  t310 = extract<55:48>(v5596)
  t311 = extract<47:40>(v5596)
  t312 = extract<39:32>(v5596)
  t313 = extract<31:24>(v5596)
  t314 = extract<23:16>(v5596)
  t315 = extract<15:8>(v5596)
  t316 = extract<63:56>(v5609)
  t317 = extract<55:48>(v5609)
  t318 = extract<47:40>(v5609)
  t319 = extract<39:32>(v5609)
  t320 = extract<31:24>(v5609)
  t321 = extract<23:16>(v5609)
  t322 = extract<15:8>(v5609)
  t323 = extract<63:56>(v5622)
  t324 = extract<55:48>(v5622)
  t325 = extract<47:40>(v5622)
  t326 = extract<39:32>(v5622)
  t327 = extract<31:24>(v5622)
  t328 = extract<23:16>(v5622)
  t329 = extract<15:8>(v5622)
  t330 = extract<63:56>(v5635)
  t331 = extract<55:48>(v5635)
  t332 = extract<47:40>(v5635)
  t333 = extract<39:32>(v5635)
  t334 = extract<31:24>(v5635)
  t335 = extract<23:16>(v5635)
  t336 = extract<15:8>(v5635)
  t337 = extract<63:56>(v5674)
  t338 = extract<55:48>(v5674)
  t339 = extract<47:40>(v5674)
  t340 = extract<39:32>(v5674)
  t341 = extract<31:24>(v5674)
  t342 = extract<23:16>(v5674)
  t343 = extract<15:8>(v5674)
  t344 = extract<31:0>(v5286)
  t345 = (v5769 - v5776)
  t346 = extract<31:0>(v5793)
  t347 = ((v5791 == 1) ? 0x1 : 0x0)
  t348 = extract<63:56>(v5862)
  t349 = extract<55:48>(v5862)
  t350 = extract<47:40>(v5862)
  t351 = extract<39:32>(v5862)
  t352 = extract<31:24>(v5862)
  t353 = extract<23:16>(v5862)
  t354 = extract<15:8>(v5862)
  t355 = ((((v5284 == 1) ? 0x1 : 0x0) & ((v5365 == 1) ? 0x1 : 0x0)) & v4984)
  t356 = zext<?>(v5921)
  t357 = (v5922 & v5795)
  t358 = extract<63:56>(v5926)
  t359 = extract<55:48>(v5926)
  t360 = extract<47:40>(v5926)
  t361 = extract<39:32>(v5926)
  t362 = extract<31:24>(v5925)
  t363 = extract<23:16>(v5925)
  t364 = extract<15:8>(v5925)
  t365 = (v6096 - v6103)
  t366 = (v6180 - v6187)
  t367 = ((v6195 == 1) ? 0x1 : 0x0)
  t368 = (v6254 - v6261)
  t369 = ((((v6195 == 1) ? 0x1 : 0x0) & ((v6111 == 1) ? 0x1 : 0x0)) & ((v6269 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v6540)
  t371 = extract<63:56>(v6557)
  t372 = extract<55:48>(v6557)
  t373 = extract<47:40>(v6557)
  t374 = extract<39:32>(v6557)
  t375 = extract<31:24>(v6557)
  t376 = extract<23:16>(v6557)
  t377 = extract<15:8>(v6557)
  t378 = extract<63:56>(v6665)
  t379 = extract<55:48>(v6665)
  t380 = extract<47:40>(v6665)
  t381 = extract<39:32>(v6665)
  t382 = extract<63:56>(v6689)
  t383 = extract<55:48>(v6689)
  t384 = extract<47:40>(v6689)
  t385 = extract<39:32>(v6689)
  t386 = extract<31:24>(v6689)
  t387 = extract<23:16>(v6689)
  t388 = extract<15:8>(v6689)
  t389 = extract<63:56>(v6724)
  t390 = extract<55:48>(v6724)
  t391 = extract<47:40>(v6724)
  t392 = extract<39:32>(v6724)
  t393 = extract<31:24>(v6724)
  t394 = extract<23:16>(v6724)
  t395 = extract<15:8>(v6724)
  t396 = extract<63:56>(v6817)
  t397 = extract<55:48>(v6817)
  t398 = extract<47:40>(v6817)
  t399 = extract<39:32>(v6817)
  t400 = extract<31:24>(v6817)
  t401 = extract<23:16>(v6817)
  t402 = extract<15:8>(v6817)
  t403 = extract<63:56>(v6929)
  t404 = extract<55:48>(v6929)
  t405 = extract<47:40>(v6929)
  t406 = extract<39:32>(v6929)
  t407 = extract<31:24>(v6929)
  t408 = extract<23:16>(v6929)
  t409 = extract<15:8>(v6929)
  t410 = ((((v5791 == 1) ? 0x1 : 0x0) & ((v5365 == 1) ? 0x1 : 0x0)) & 0x1)
  t411 = zext<?>(v6993)
  t412 = (extract<31:0>(v6997) & v6994)
  t413 = extract<63:56>(v7000)
  t414 = extract<55:48>(v7000)
  t415 = extract<47:40>(v7000)
  t416 = extract<39:32>(v7000)
  t417 = extract<31:24>(v6999)
  t418 = extract<23:16>(v6999)
  t419 = extract<15:8>(v6999)
  t420 = ((((v6111 == 1) ? 0x1 : 0x0) & ((v6269 == 1) ? 0x1 : 0x0)) & ((v6195 == 1) ? 0x1 : 0x0))
  t421 = zext<?>(v7034)
  t422 = (v7035 | 0xe3a80085)
  t423 = extract<63:56>(v7177)
  t424 = extract<55:48>(v7177)
  t425 = extract<47:40>(v7177)
  t426 = extract<39:32>(v7177)
  t427 = extract<31:24>(v7177)
  t428 = extract<23:16>(v7177)
  t429 = extract<15:8>(v7177)
  t430 = extract<63:56>(v7199)
  t431 = extract<55:48>(v7199)
  t432 = extract<47:40>(v7199)
  t433 = extract<39:32>(v7199)
  t434 = extract<31:24>(v7199)
  t435 = extract<23:16>(v7199)
  t436 = extract<15:8>(v7199)
  t437 = extract<63:56>(v7228)
  t438 = extract<55:48>(v7228)
  t439 = extract<47:40>(v7228)
  t440 = extract<39:32>(v7228)
  t441 = extract<31:24>(v7228)
  t442 = extract<23:16>(v7228)
  t443 = extract<15:8>(v7228)
  t444 = extract<63:56>(v7685)
  t445 = extract<55:48>(v7685)
  t446 = extract<47:40>(v7685)
  t447 = extract<39:32>(v7685)
  t448 = extract<31:24>(v7685)
  t449 = extract<23:16>(v7685)
  t450 = extract<15:8>(v7685)
  t451 = extract<63:56>(v7756)
  t452 = extract<55:48>(v7756)
  t453 = extract<47:40>(v7756)
  t454 = extract<39:32>(v7756)
  t455 = extract<31:24>(v7756)
  t456 = extract<23:16>(v7756)
  t457 = extract<15:8>(v7756)
  t458 = extract<63:56>(v7857)
  t459 = extract<55:48>(v7857)
  t460 = extract<47:40>(v7857)
  t461 = extract<39:32>(v7857)
  t462 = extract<31:24>(v7857)
  t463 = extract<23:16>(v7857)
  t464 = extract<15:8>(v7857)
  t465 = extract<63:56>(v7954)
  t466 = extract<55:48>(v7954)
  t467 = extract<47:40>(v7954)
  t468 = extract<39:32>(v7954)
  t469 = extract<31:24>(v7954)
  t470 = extract<23:16>(v7954)
  t471 = extract<15:8>(v7954)
  t472 = extract<63:56>(v8053)
  t473 = extract<55:48>(v8053)
  t474 = extract<47:40>(v8053)
  t475 = extract<39:32>(v8053)
  t476 = extract<31:24>(v8053)
  t477 = extract<23:16>(v8053)
  t478 = extract<15:8>(v8053)
  t479 = extract<63:56>(v8433)
  t480 = extract<55:48>(v8433)
  t481 = extract<47:40>(v8433)
  t482 = extract<39:32>(v8433)
  t483 = extract<31:24>(v8433)
  t484 = extract<23:16>(v8433)
  t485 = extract<15:8>(v8433)
  t486 = extract<63:56>(v8831)
  t487 = extract<55:48>(v8831)
  t488 = extract<47:40>(v8831)
  t489 = extract<39:32>(v8831)
  t490 = extract<31:24>(v8831)
  t491 = extract<23:16>(v8831)
  t492 = extract<15:8>(v8831)
  t493 = extract<63:56>(v9067)
  t494 = extract<55:48>(v9067)
  t495 = extract<47:40>(v9067)
  t496 = extract<39:32>(v9067)
  t497 = extract<31:24>(v9067)
  t498 = extract<23:16>(v9067)
  t499 = extract<15:8>(v9067)
  t500 = extract<63:56>(v9043)
  t501 = extract<55:48>(v9043)
  t502 = extract<47:40>(v9043)
  t503 = extract<39:32>(v9043)
  t504 = extract<31:24>(v9043)
  t505 = extract<23:16>(v9043)
  t506 = extract<15:8>(v9043)
  t507 = extract<63:56>(v9065)
  t508 = extract<55:48>(v9065)
  t509 = extract<47:40>(v9065)
  t510 = extract<39:32>(v9065)
  t511 = extract<31:24>(v9065)
  t512 = extract<23:16>(v9065)
  t513 = extract<15:8>(v9065)
  t514 = extract<63:56>(v9041)
  t515 = extract<55:48>(v9041)
  t516 = extract<47:40>(v9041)
  t517 = extract<39:32>(v9041)
  t518 = extract<31:24>(v9041)
  t519 = extract<23:16>(v9041)
  t520 = extract<15:8>(v9041)
  t521 = extract<63:56>(v9051)
  t522 = extract<55:48>(v9051)
  t523 = extract<47:40>(v9051)
  t524 = extract<39:32>(v9051)
  t525 = extract<31:24>(v9051)
  t526 = extract<23:16>(v9051)
  t527 = extract<15:8>(v9051)
  t528 = extract<63:56>(v9083)
  t529 = extract<55:48>(v9083)
  t530 = extract<47:40>(v9083)
  t531 = extract<39:32>(v9083)
  t532 = extract<31:24>(v9083)
  t533 = extract<23:16>(v9083)
  t534 = extract<15:8>(v9083)
  t535 = extract<63:56>(v9081)
  t536 = extract<55:48>(v9081)
  t537 = extract<47:40>(v9081)
  t538 = extract<39:32>(v9081)
  t539 = extract<31:24>(v9081)
  t540 = extract<23:16>(v9081)
  t541 = extract<15:8>(v9081)
  t542 = (v9361 - 0x40)
  t543 = (v9361 - 0x320)
  t544 = extract<63:56>(v9300)
  t545 = extract<55:48>(v9300)
  t546 = extract<47:40>(v9300)
  t547 = extract<39:32>(v9300)
  t548 = extract<31:24>(v9300)
  t549 = extract<23:16>(v9300)
  t550 = extract<15:8>(v9300)
  t551 = extract<63:56>(v9361)
  t552 = extract<55:48>(v9361)
  t553 = extract<47:40>(v9361)
  t554 = extract<39:32>(v9361)
  t555 = extract<31:24>(v9361)
  t556 = extract<23:16>(v9361)
  t557 = extract<15:8>(v9361)
  t558 = extract<63:56>(v9298)
  t559 = extract<55:48>(v9298)
  t560 = extract<47:40>(v9298)
  t561 = extract<39:32>(v9298)
  t562 = extract<31:24>(v9298)
  t563 = extract<23:16>(v9298)
  t564 = extract<15:8>(v9298)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14233f512: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b57fa7: mov rbp, rsp
    rbp = v2783;

    // 0x140b57fb1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140b57fe1: mov r14, rsi
    r14 = v2809;

    // 0x140b57fe4: mov r10, rsi
    r10 = v2809;

    // 0x140b58001: mov rax, rdi
    rax = v2895;

    // 0x140b5800b: mov rdx, r10
    rdx = v2853;

    // 0x140b58018: sete bl
    rbx = t1;

    // 0x140b58039: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x140b5808f: mov rsi, r8
    rsi = v2805;

    // 0x140b5809c: imul rax, r11
    rax = v3084;

    // 0x140b580a4: mov r15, r11
    r15 = v3031;

    // 0x140b580ba: mov r11, rdi
    r11 = v3126;

    // 0x140b580db: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140b5810a: imul r8, r15
    r8 = v3190;

    // 0x140b5811c: mov rsi, r13
    rsi = v3231;

    // 0x140b58146: mov r8, rsi
    r8 = v3294;

    // 0x140b5817b: mov rax, r13
    rax = v3231;

    // 0x140b58181: imul rax, r15
    rax = v3374;

    // 0x140b581a5: mov r8, rsi
    r8 = v3425;

    // 0x140b581d3: mov rsi, r13
    rsi = v3231;

    // 0x140b581d9: imul rsi, r15
    rsi = v3503;

    // 0x140b58222: mov rax, r13
    rax = v3231;

    // 0x140b58228: imul rax, r15
    rax = v3632;

    // 0x140b5824c: mov r8, rsi
    r8 = v3683;

    // 0x140b5827a: mov rax, r13
    rax = v3231;

    // 0x140b58280: imul rax, r15
    rax = v3761;

    // 0x140b582a2: mov r8, rsi
    r8 = v3812;

    // 0x140b582cd: mov rsi, r13
    rsi = v3231;

    // 0x140b582d3: imul rsi, r15
    rsi = v3890;

    // 0x140b58315: mov rsi, r13
    rsi = v3231;

    // 0x140b5831b: imul rsi, r15
    rsi = v4019;

    // 0x140b5833d: mov r8, rsi
    r8 = v4070;

    // 0x140b5836b: mov rsi, r13
    rsi = v3231;

    // 0x140b58371: imul rsi, r15
    rsi = v4148;

    // 0x140b58393: mov r8, rsi
    r8 = v4199;

    // 0x140b583c1: mov r8, r13
    r8 = v3231;

    // 0x140b583c4: mov rsi, r13
    rsi = v3231;

    // 0x140b583ca: imul rsi, r15
    rsi = v4279;

    // 0x140b58408: mov r13, r12
    r13 = v3345;

    // 0x140b58415: mov rsi, r8
    rsi = v4275;

    // 0x140b58418: mov r12, r8
    r12 = v4275;

    // 0x140b5841e: imul rsi, r15
    rsi = v4412;

    // 0x140b58447: mov r8, rsi
    r8 = v4474;

    // 0x140b58475: mov rsi, r12
    rsi = v4410;

    // 0x140b58478: mov rbx, r12
    rbx = v4410;

    // 0x140b5847e: imul rsi, r15
    rsi = v4554;

    // 0x140b584ac: mov r9, rax
    r9 = v4639;

    // 0x140b584b2: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140b584b6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b584dd: mov rdi, rcx
    rdi = v4667;

    // 0x140b584e0: mov r8, rcx
    r8 = v4667;

    // 0x140b584e3: xor rdi, rsi
    rdi = v4671;

    // 0x140b584ea: mov rcx, rdi
    rcx = v4684;

    // 0x140b584f1: mov rax, rdi
    rax = v4684;

    // 0x140b5851a: mov rsi, r8
    rsi = v4675;

    // 0x140b5851d: mov r11, r8
    r11 = v4675;

    // 0x140b58520: xor rsi, rdx
    rsi = v4749;

    // 0x140b58527: mov rcx, rsi
    rcx = v4762;

    // 0x140b5852e: mov rdi, rsi
    rdi = v4762;

    // 0x140b5854c: mov r10, r11
    r10 = v4753;

    // 0x140b5854f: xor r10, r8
    r10 = v4809;

    // 0x140b58556: mov rcx, r10
    rcx = v4820;

    // 0x140b5855d: mov rsi, r10
    rsi = v4820;

    // 0x140b58588: mov r8, r11
    r8 = v4753;

    // 0x140b58592: xor r8, rdi
    r8 = v4877;

    // 0x140b58599: mov rcx, r8
    rcx = v4899;

    // 0x140b585a0: mov r10, r8
    r10 = v4899;

    // 0x140b585ce: mov rsi, rbx
    rsi = v4552;

    // 0x140b585d4: mov rbx, r15
    rbx = v3107;

    // 0x140b585db: imul rsi, r15
    rsi = v4966;

    // 0x140b585f9: mov r8, r11
    r8 = v4753;

    // 0x140b585fc: xor r8, rdi
    r8 = v5018;

    // 0x140b58603: mov rcx, r8
    rcx = v5029;

    // 0x140b5860a: mov r11, r8
    r11 = v5029;

    // 0x140b58639: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140b58641: mov r9, r12
    r9 = v4650;

    // 0x140b5864e: mov rsi, rax
    rsi = v5106;

    // 0x140b58651: mov rdi, rax
    rdi = v5106;

    // 0x140b58654: xor rsi, rdx
    rsi = t2;

    // 0x140b58657: imul rsi, rdx
    rsi = t3;

    // 0x140b5865b: mov rcx, rsi
    rcx = v5123;

    // 0x140b5865e: shr rcx, 0x3c
    rcx = t4;

    // 0x140b58662: mov rax, rsi
    rax = v5123;

    // 0x140b58665: shr rax, 0x20
    rax = t5;

    // 0x140b58669: shr rax, cl
    rax = t6;

    // 0x140b5866c: xor rax, rsi
    rax = t7;

    // 0x140b58679: mov r8, rdi
    r8 = v5114;

    // 0x140b5867c: mov r10, rdi
    r10 = v5114;

    // 0x140b5867f: xor r8, rsi
    r8 = t8;

    // 0x140b58682: imul r8, rsi
    r8 = t9;

    // 0x140b58686: mov rcx, r8
    rcx = v5172;

    // 0x140b58689: shr rcx, 0x3c
    rcx = t10;

    // 0x140b5868d: mov rdi, r8
    rdi = v5172;

    // 0x140b58690: shr rdi, 0x20
    rdi = t11;

    // 0x140b58694: shr rdi, cl
    rdi = t12;

    // 0x140b58697: imul rax, rdx
    rax = t13;

    // 0x140b5869b: xor rdi, r8
    rdi = t14;

    // 0x140b5869e: imul rdi, rsi
    rdi = t15;

    // 0x140b586a4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2971;

    // 0x140b586b4: sub rbx, r15
    rbx = v5227;

    // 0x140b586c5: imul rbx, rcx
    rbx = v5237;

    // 0x140b586c9: xor rax, rdi
    rax = t16;

    // 0x140b586dc: sete r13b
    r13 = t17;

    // 0x140b586ee: mov rdx, r10
    rdx = v5163;

    // 0x140b586f1: xor rdx, rax
    rdx = t18;

    // 0x140b586f4: imul rdx, rax
    rdx = t19;

    // 0x140b586f8: mov rcx, rdx
    rcx = v5310;

    // 0x140b586fb: shr rcx, 0x3c
    rcx = t20;

    // 0x140b586ff: mov r8, rdx
    r8 = v5310;

    // 0x140b58702: shr r8, 0x20
    r8 = t21;

    // 0x140b58706: shr r8, cl
    r8 = t22;

    // 0x140b58709: xor r8, rdx
    r8 = t23;

    // 0x140b5870c: imul r8, rax
    r8 = t24;

    // 0x140b58710: xor r8, rdi
    r8 = t25;

    // 0x140b58720: sete r12b
    r12 = t26;

    // 0x140b58732: mov r14, r10
    r14 = v5163;

    // 0x140b58735: mov r11, r10
    r11 = v5163;

    // 0x140b5873f: xor r14, rax
    r14 = t27;

    // 0x140b58742: imul r14, rax
    r14 = t28;

    // 0x140b58746: mov rcx, r14
    rcx = v5397;

    // 0x140b58749: shr rcx, 0x3c
    rcx = t29;

    // 0x140b5874d: mov r8, r14
    r8 = v5397;

    // 0x140b58750: shr r8, 0x20
    r8 = t30;

    // 0x140b58754: shr r8, cl
    r8 = t31;

    // 0x140b58757: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3092;

    // 0x140b5875b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2964;

    // 0x140b58762: mov rdx, qword ptr [r9]
    rdx = v2710;

    // 0x140b5876c: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x140b58777: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x140b5878d: mov rsi, qword ptr [r9 + 0x50]
    rsi = v2054;

    // 0x140b587ae: mov rsi, qword ptr [r9 + 0x88]
    rsi = v2058;

    // 0x140b587f4: mov r10, qword ptr [r9 + 0xe8]
    r10 = v2051;

    // 0x140b587fb: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v2053;

    // 0x140b58809: mov rsi, qword ptr [r9 + 0x100]
    rsi = v2055;

    // 0x140b58817: mov rsi, qword ptr [r9 + 0x120]
    rsi = v2057;

    // 0x140b58825: mov rsi, qword ptr [r9 + 0x150]
    rsi = v2403;

    // 0x140b5884c: mov rsi, qword ptr [r9 + 0x170]
    rsi = v2049;

    // 0x140b58873: mov rsi, qword ptr [r9 + 0x198]
    rsi = v2729;

    // 0x140b58881: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3212;

    // 0x140b58885: mov r9, qword ptr [rbp - 0x60]
    r9 = v3251;

    // 0x140b5888d: xor r8, r14
    r8 = t32;

    // 0x140b58890: imul r8, rax
    r8 = t33;

    // 0x140b58894: mov eax, r13d
    rax = t34;

    // 0x140b58897: and al, r12b
    rax = t35;

    // 0x140b5889a: and al, byte ptr [rbp - 0x20]
    rax = t36;

    // 0x140b5889d: xor r8, rdi
    r8 = t37;

    // 0x140b588af: sete sil
    rsi = t38;

    // 0x140b588b3: mov r14d, esi
    r14 = t39;

    // 0x140b588c6: mov r9, r11
    r9 = v5377;

    // 0x140b588c9: xor r9, r8
    r9 = t40;

    // 0x140b588cc: imul r9, r8
    r9 = t41;

    // 0x140b588d0: mov rcx, r9
    rcx = v5816;

    // 0x140b588d3: shr rcx, 0x3c
    rcx = t42;

    // 0x140b588d7: mov rsi, r9
    rsi = v5816;

    // 0x140b588da: shr rsi, 0x20
    rsi = t43;

    // 0x140b588de: shr rsi, cl
    rsi = t44;

    // 0x140b588e1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3354;

    // 0x140b588e5: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3382;

    // 0x140b588f2: xor rsi, r9
    rsi = t45;

    // 0x140b588f5: imul rsi, r8
    rsi = t46;

    // 0x140b588f9: xor rsi, rdi
    rsi = t47;

    // 0x140b58903: lea rcx, [r15 + rdx]
    rcx = v5438;

    // 0x140b5890b: add r15, rbx
    r15 = v5258;

    // 0x140b5890e: mov rcx, rsi
    rcx = v5862;

    // 0x140b58911: sub rcx, r15
    rcx = t48;

    // 0x140b5891e: add rdi, rcx
    rdi = t49;

    // 0x140b58921: movzx eax, al
    rax = t50;

    // 0x140b58924: and eax, r14d
    rax = t51;

    // 0x140b5892b: imul rdi, rax
    rdi = t52;

    // 0x140b5893c: sub r8, rdi
    r8 = t53;

    // 0x140b58949: mov r11, r10
    r11 = v5594;

    // 0x140b5894c: xor r11, r9
    r11 = t54;

    // 0x140b5894f: imul r11, r9
    r11 = t55;

    // 0x140b58953: mov rcx, r11
    rcx = v5977;

    // 0x140b58956: shr rcx, 0x3c
    rcx = t56;

    // 0x140b5895a: mov rax, r11
    rax = v5977;

    // 0x140b5895d: shr rax, 0x20
    rax = t57;

    // 0x140b58961: shr rax, cl
    rax = t58;

    // 0x140b5896e: mov rsi, r10
    rsi = v5594;

    // 0x140b58971: xor rsi, r14
    rsi = t59;

    // 0x140b58974: imul rsi, r14
    rsi = t60;

    // 0x140b58978: mov rcx, rsi
    rcx = v6017;

    // 0x140b5897b: shr rcx, 0x3c
    rcx = t61;

    // 0x140b5897f: mov rdx, rsi
    rdx = v6017;

    // 0x140b58982: shr rdx, 0x20
    rdx = t62;

    // 0x140b58986: shr rdx, cl
    rdx = t63;

    // 0x140b58989: xor rax, r11
    rax = t64;

    // 0x140b5898c: imul rax, r9
    rax = t65;

    // 0x140b58990: xor rdx, rsi
    rdx = t66;

    // 0x140b58993: imul rdx, r14
    rdx = t67;

    // 0x140b58997: mov r12, qword ptr [rbp - 0x28]
    r12 = v3126;

    // 0x140b589af: xor rdx, rax
    rdx = t68;

    // 0x140b589cd: mov rsi, r10
    rsi = v5594;

    // 0x140b589d0: xor rsi, rdx
    rsi = t69;

    // 0x140b589d3: imul rsi, rdx
    rsi = t70;

    // 0x140b589d7: mov rcx, rsi
    rcx = v6128;

    // 0x140b589da: shr rcx, 0x3c
    rcx = t71;

    // 0x140b589de: mov r9, rsi
    r9 = v6128;

    // 0x140b589e1: shr r9, 0x20
    r9 = t72;

    // 0x140b589e5: shr r9, cl
    r9 = t73;

    // 0x140b589e8: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3483;

    // 0x140b589ef: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3511;

    // 0x140b589fc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3612;

    // 0x140b58a03: mov r14, qword ptr [rbp - 0x98]
    r14 = v3640;

    // 0x140b58a10: xor r9, rsi
    r9 = t74;

    // 0x140b58a13: imul r9, rdx
    r9 = t75;

    // 0x140b58a17: xor r9, rax
    r9 = t76;

    // 0x140b58a27: sete r11b
    r11 = t77;

    // 0x140b58a39: mov rsi, r10
    rsi = v5594;

    // 0x140b58a3c: xor rsi, rdx
    rsi = t78;

    // 0x140b58a3f: imul rsi, rdx
    rsi = t79;

    // 0x140b58a43: mov rcx, rsi
    rcx = v6214;

    // 0x140b58a46: shr rcx, 0x3c
    rcx = t80;

    // 0x140b58a4a: mov r9, rsi
    r9 = v6214;

    // 0x140b58a4d: shr r9, 0x20
    r9 = t81;

    // 0x140b58a51: shr r9, cl
    r9 = t82;

    // 0x140b58a54: xor r9, rsi
    r9 = t83;

    // 0x140b58a57: imul r9, rdx
    r9 = t84;

    // 0x140b58a5b: xor r9, rax
    r9 = t85;

    // 0x140b58a6b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3741;

    // 0x140b58a72: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3769;

    // 0x140b58a84: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3870;

    // 0x140b58a88: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3898;

    // 0x140b58a97: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3999;

    // 0x140b58a9b: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4027;

    // 0x140b58aad: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4128;

    // 0x140b58ab4: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4156;

    // 0x140b58ac3: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4257;

    // 0x140b58aca: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4287;

    // 0x140b58ad5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4390;

    // 0x140b58adc: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4420;

    // 0x140b58aee: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4532;

    // 0x140b58af5: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4562;

    // 0x140b58b04: sete r9b
    r9 = t86;

    // 0x140b58b16: xor r10, rdx
    r10 = t87;

    // 0x140b58b19: imul r10, rdx
    r10 = t88;

    // 0x140b58b1d: mov rcx, r10
    rcx = v6394;

    // 0x140b58b20: shr rcx, 0x3c
    rcx = t89;

    // 0x140b58b24: mov rsi, r10
    rsi = v6394;

    // 0x140b58b27: shr rsi, 0x20
    rsi = t90;

    // 0x140b58b2b: shr rsi, cl
    rsi = t91;

    // 0x140b58b2e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4720;

    // 0x140b58b35: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4987;

    // 0x140b58b47: xor rsi, r10
    rsi = t92;

    // 0x140b58b4a: imul rsi, rdx
    rsi = t93;

    // 0x140b58b4e: xor rsi, rax
    rsi = t94;

    // 0x140b58b51: sub rsi, r15
    rsi = t95;

    // 0x140b58b54: sub rsi, rdi
    rsi = t96;

    // 0x140b58b57: sub rsi, r8
    rsi = v6466;

    // 0x140b58b64: add rax, rsi
    rax = t97;

    // 0x140b58b6b: add rbx, rdi
    rbx = t98;

    // 0x140b58b6e: add rbx, r8
    rbx = v6500;

    // 0x140b58b7b: add rcx, rbx
    rcx = t99;

    // 0x140b58b7e: and r11b, byte ptr [rbp - 0x18]
    r11 = t100;

    // 0x140b58b82: and r11b, r9b
    r11 = t101;

    // 0x140b58b85: movzx edx, r11b
    rdx = t102;

    // 0x140b58b90: mov rsi, rdx
    rsi = v6544;

    // 0x140b58b93: add rcx, rax
    rcx = v6518;

    // 0x140b58b96: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x140b58ba7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2971;

    // 0x140b58bae: mov r10, qword ptr [rbp - 0x1e8]
    r10 = v2805;

    // 0x140b58bb8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5451;

    // 0x140b58bbf: sub rdx, rax
    rdx = t103;

    // 0x140b58bcc: add rcx, rdx
    rcx = t104;

    // 0x140b58bdb: or r11, qword ptr [rbp - 0x48]
    r11 = v3001;

    // 0x140b58bdf: or rsi, qword ptr [rbp - 0xc8]
    rsi = v6079;

    // 0x140b58bf3: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5926;

    // 0x140b58bf7: or r11, rdi
    r11 = v6656;

    // 0x140b58bfa: or r11, rsi
    r11 = v6658;

    // 0x140b58bfd: mov r12, rsi
    r12 = v6639;

    // 0x140b58c00: imul rcx, r11
    rcx = t105;

    // 0x140b58c0b: add rdx, rcx
    rdx = t106;

    // 0x140b58c12: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5490;

    // 0x140b58c19: mov rax, qword ptr [rbp - 0xe0]
    rax = v5464;

    // 0x140b58c20: sub rax, r15
    rax = t107;

    // 0x140b58c23: imul rax, r11
    rax = t108;

    // 0x140b58c27: add rax, r15
    rax = t109;

    // 0x140b58c38: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5477;

    // 0x140b58c43: sub rcx, r13
    rcx = v6745;

    // 0x140b58c46: mov rdx, rcx
    rdx = v6751;

    // 0x140b58c49: mov r8, qword ptr [rbp - 0x30]
    r8 = v5245;

    // 0x140b58c4d: imul rdx, r8
    rdx = v6759;

    // 0x140b58c51: sub rax, r13
    rax = v6747;

    // 0x140b58c54: lea rsi, [rdx + r13]
    rsi = v6763;

    // 0x140b58c5e: imul rax, rdi
    rax = t110;

    // 0x140b58c62: add rsi, rax
    rsi = t111;

    // 0x140b58c65: sub rcx, rax
    rcx = t112;

    // 0x140b58c6c: add rcx, rsi
    rcx = v6797;

    // 0x140b58c7d: imul rax, r15
    rax = t113;

    // 0x140b58c81: mov rcx, r15
    rcx = v6708;

    // 0x140b58c84: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6366;

    // 0x140b58c88: sub rcx, rsi
    rcx = v6842;

    // 0x140b58c8b: mov rdx, rcx
    rdx = v6846;

    // 0x140b58c8e: imul rdx, r8
    rdx = v6854;

    // 0x140b58c92: sub rax, rsi
    rax = v6838;

    // 0x140b58c95: add rsi, rdx
    rsi = v6856;

    // 0x140b58c98: sub rax, rdx
    rax = t114;

    // 0x140b58c9b: sub rcx, rdx
    rcx = t115;

    // 0x140b58c9e: imul rax, rdi
    rax = t116;

    // 0x140b58ca2: add rsi, rax
    rsi = t117;

    // 0x140b58ca5: sub rcx, rax
    rcx = t118;

    // 0x140b58cac: mov r13, r12
    r13 = v6672;

    // 0x140b58cb3: add rcx, rsi
    rcx = v6896;

    // 0x140b58cc4: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5516;

    // 0x140b58ccb: sub rbx, rcx
    rbx = v6952;

    // 0x140b58cd3: mov r11, qword ptr [rbp - 0x108]
    r11 = v5503;

    // 0x140b58cda: sbb r11, rsi
    r11 = v6964;

    // 0x140b58cdd: mov r12d, dword ptr [rbp - 0xbc]
    r12 = t119;

    // 0x140b58ce4: and r12b, byte ptr [rbp - 2]
    r12 = t120;

    // 0x140b58ce8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3107;

    // 0x140b58cec: and r12b, dl
    r12 = t121;

    // 0x140b58cef: movzx eax, r12b
    rax = t122;

    // 0x140b58cf3: mov r9, qword ptr [rbp - 0x10]
    r9 = v5286;

    // 0x140b58cf7: and r9d, eax
    r9 = t123;

    // 0x140b58cfe: mov al, byte ptr [rbp - 0x18]
    rax = t124;

    // 0x140b58d01: and al, byte ptr [rbp - 0x70]
    rax = t125;

    // 0x140b58d04: and al, byte ptr [rbp - 1]
    rax = t126;

    // 0x140b58d07: movzx r12d, al
    r12 = t127;

    // 0x140b58d0b: mov rax, qword ptr [rbp - 0x40]
    rax = v2971;

    // 0x140b58d0f: or r12d, eax
    r12 = t128;

    // 0x140b58d24: or r15, r9
    r15 = t129;

    // 0x140b58d27: or r15, r12
    r15 = v7086;

    // 0x140b58d2a: mov rax, r15
    rax = v7093;

    // 0x140b58d30: mov r9, r11
    r9 = v6966;

    // 0x140b58d37: or rdx, r9
    rdx = v7109;

    // 0x140b58d3a: add rax, rcx
    rax = v6950;

    // 0x140b58d48: mov rax, qword ptr [rbp - 0x110]
    rax = v5529;

    // 0x140b58d4f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6326;

    // 0x140b58d53: sub rax, rcx
    rax = v7158;

    // 0x140b58d56: or r8, rdi
    r8 = t130;

    // 0x140b58d59: or r8, r13
    r8 = v7170;

    // 0x140b58d5c: imul rax, r8
    rax = t131;

    // 0x140b58d64: add rax, rcx
    rax = v7184;

    // 0x140b58d7c: imul rax, r8
    rax = t132;

    // 0x140b58d80: add rax, qword ptr [rbp - 0x1c0]
    rax = t133;

    // 0x140b58d91: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5555;

    // 0x140b58d98: mov r10, rdx
    r10 = v7240;

    // 0x140b58d9b: sub r10, r13
    r10 = v7242;

    // 0x140b58da3: mov r11, qword ptr [rbp - 0x120]
    r11 = v5542;

    // 0x140b58daa: mov rcx, r11
    rcx = v7254;

    // 0x140b58dad: sbb rcx, r9
    rcx = v7256;

    // 0x140b58db7: mov rbx, rcx
    rbx = v7258;

    // 0x140b58dba: mov r8, qword ptr [rbp - 0x20]
    r8 = v7068;

    // 0x140b58dc2: mov r14, r10
    r14 = v7244;

    // 0x140b58dc9: mov r8, r14
    r8 = v7287;

    // 0x140b58dcc: add r8, r13
    r8 = v7238;

    // 0x140b58dcf: mov rdi, rbx
    rdi = v7281;

    // 0x140b58ddf: mov rax, rdx
    rax = v7240;

    // 0x140b58df3: add rdx, rsi
    rdx = v7315;

    // 0x140b58dfa: add r11, rdx
    r11 = v7326;

    // 0x140b58dfd: sub rax, r13
    rax = v7321;

    // 0x140b58e00: sbb r11, r9
    r11 = v7338;

    // 0x140b58e03: sub rax, r14
    rax = v7346;

    // 0x140b58e06: sbb r11, rbx
    r11 = v7354;

    // 0x140b58e09: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7000;

    // 0x140b58e15: add r8, rax
    r8 = v7384;

    // 0x140b58e1b: sub r10, r14
    r10 = v7244;

    // 0x140b58e1e: sbb rcx, rbx
    rcx = v7258;

    // 0x140b58e21: sub r10, rax
    r10 = v7404;

    // 0x140b58e24: sbb rcx, r11
    rcx = v7412;

    // 0x140b58e27: mov rax, qword ptr [rbp - 0x28]
    rax = v7048;

    // 0x140b58e33: add r10, r8
    r10 = v7388;

    // 0x140b58e39: mov r8, qword ptr [rbp - 0x68]
    r8 = v2673;

    // 0x140b58e4e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5581;

    // 0x140b58e55: sub rdx, rcx
    rdx = v7479;

    // 0x140b58e5d: mov rax, qword ptr [rbp - 0x148]
    rax = v5568;

    // 0x140b58e64: sbb rax, rsi
    rax = v7491;

    // 0x140b58e6b: mov rdi, rax
    rdi = v7501;

    // 0x140b58e6e: mov rax, r15
    rax = v7093;

    // 0x140b58e74: or rdx, rdi
    rdx = v7505;

    // 0x140b58e77: add rax, rcx
    rax = v7477;

    // 0x140b58ea9: add rax, qword ptr [rbp - 0x1b0]
    rax = v4753;

    // 0x140b58ec1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5596;

    // 0x140b58ec8: imul rax, rcx
    rax = t134;

    // 0x140b58ecc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6349;

    // 0x140b58ed3: sub rcx, rsi
    rcx = v7601;

    // 0x140b58ed6: mov rdx, rcx
    rdx = v7609;

    // 0x140b58ed9: mov r11, qword ptr [rbp - 0x30]
    r11 = v5245;

    // 0x140b58edd: imul rdx, r11
    rdx = v7617;

    // 0x140b58ee1: sub rax, rsi
    rax = v7603;

    // 0x140b58ee4: add rsi, rdx
    rsi = v7621;

    // 0x140b58ee7: sub rax, rdx
    rax = t135;

    // 0x140b58eea: sub rcx, rdx
    rcx = t136;

    // 0x140b58eed: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5926;

    // 0x140b58ef1: imul rax, rdx
    rax = t137;

    // 0x140b58ef5: add rsi, rax
    rsi = t138;

    // 0x140b58ef8: sub rcx, rax
    rcx = t139;

    // 0x140b58efb: mov r10, qword ptr [rbp - 0x48]
    r10 = v6672;

    // 0x140b58f03: add rcx, rsi
    rcx = v7663;

    // 0x140b58f0d: mov rax, rdx
    rax = v7657;

    // 0x140b58f10: mov r9, rdx
    r9 = v7657;

    // 0x140b58f13: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5609;

    // 0x140b58f1a: imul rax, rdx
    rax = t140;

    // 0x140b58f28: imul rcx, rax
    rcx = t141;

    // 0x140b58f2c: add rcx, rdx
    rcx = t142;

    // 0x140b58f2f: mov rsi, qword ptr [rbp - 0x170]
    rsi = v5713;

    // 0x140b58f36: sub rsi, rdx
    rsi = t143;

    // 0x140b58f43: imul rdx, rax
    rdx = t144;

    // 0x140b58f47: add rdx, rsi
    rdx = t145;

    // 0x140b58f4e: add rdx, rcx
    rdx = v7720;

    // 0x140b58f62: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5622;

    // 0x140b58f69: imul rax, rcx
    rax = t146;

    // 0x140b58f6d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6292;

    // 0x140b58f74: sub rcx, rsi
    rcx = v7777;

    // 0x140b58f77: mov rdx, rcx
    rdx = v7785;

    // 0x140b58f7a: mov rdi, r11
    rdi = v7619;

    // 0x140b58f7d: imul rdx, r11
    rdx = v7793;

    // 0x140b58f81: sub rax, rsi
    rax = v7779;

    // 0x140b58f84: add rsi, rdx
    rsi = v7797;

    // 0x140b58f87: sub rax, rdx
    rax = t147;

    // 0x140b58f8a: sub rcx, rdx
    rcx = t148;

    // 0x140b58f8d: imul rax, r9
    rax = t149;

    // 0x140b58f91: add rsi, rax
    rsi = t150;

    // 0x140b58f94: sub rcx, rax
    rcx = t151;

    // 0x140b58f9b: add rcx, rsi
    rcx = v7837;

    // 0x140b58fa5: mov r11, r8
    r11 = v7462;

    // 0x140b58fa8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5635;

    // 0x140b58fac: mov rax, rsi
    rax = v7878;

    // 0x140b58faf: mov r8, qword ptr [rbp - 0x98]
    r8 = v6275;

    // 0x140b58fb6: sub rax, r8
    rax = v7880;

    // 0x140b58fb9: mov rcx, rax
    rcx = v7884;

    // 0x140b58fbc: imul rcx, rdi
    rcx = v7892;

    // 0x140b58fca: imul rdx, rsi
    rdx = t152;

    // 0x140b58fce: sub rdx, r8
    rdx = v7900;

    // 0x140b58fd1: lea rsi, [rcx + r8]
    rsi = v7894;

    // 0x140b58fd5: sub rdx, rcx
    rdx = t153;

    // 0x140b58fd8: sub rax, rcx
    rax = t154;

    // 0x140b58fdb: imul rdx, r9
    rdx = t155;

    // 0x140b58fdf: add rsi, rdx
    rsi = t156;

    // 0x140b58fe2: sub rax, rdx
    rax = t157;

    // 0x140b58fe9: add rax, rsi
    rax = v7934;

    // 0x140b58ffd: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v5163;

    // 0x140b59004: imul rax, r11
    rax = t158;

    // 0x140b59008: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6309;

    // 0x140b5900f: sub r11, rdx
    r11 = v7975;

    // 0x140b59012: mov rcx, r11
    rcx = v7983;

    // 0x140b59015: imul rcx, rdi
    rcx = v7991;

    // 0x140b59019: sub rax, rdx
    rax = v7977;

    // 0x140b5901c: add rdx, rcx
    rdx = v7993;

    // 0x140b5901f: sub rax, rcx
    rax = t159;

    // 0x140b59022: sub r11, rcx
    r11 = t160;

    // 0x140b59025: imul rax, r9
    rax = t161;

    // 0x140b59029: add rdx, rax
    rdx = t162;

    // 0x140b5902c: sub r11, rax
    r11 = t163;

    // 0x140b59033: add r11, rdx
    r11 = v8033;

    // 0x140b59040: mov r15, qword ptr [rbp - 0x1a8]
    r15 = v5661;

    // 0x140b59047: mov rcx, r15
    rcx = v8063;

    // 0x140b59058: mov rax, r15
    rax = v8063;

    // 0x140b5905e: mov r13, rax
    r13 = v8075;

    // 0x140b59061: add rdx, rcx
    rdx = v8067;

    // 0x140b59064: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v5648;

    // 0x140b5906f: add rsi, rdx
    rsi = v8082;

    // 0x140b59072: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7068;

    // 0x140b59076: mov r10, rbx
    r10 = v8104;

    // 0x140b59087: mov rcx, r10
    rcx = v8108;

    // 0x140b59098: mov rax, r10
    rax = v8108;

    // 0x140b5909e: mov r8, rax
    r8 = v8124;

    // 0x140b590a1: add rdx, rcx
    rdx = v8116;

    // 0x140b590a8: mov rcx, rbx
    rcx = v8139;

    // 0x140b590af: add rcx, rdx
    rcx = v8131;

    // 0x140b590b2: add r8, r13
    r8 = v8080;

    // 0x140b590c2: mov rax, r15
    rax = v8063;

    // 0x140b590c8: mov r9, rax
    r9 = v8177;

    // 0x140b590d9: add rdx, rax
    rdx = v8186;

    // 0x140b590e0: mov r13, r12
    r13 = v8090;

    // 0x140b590e3: add rsi, rdx
    rsi = v8190;

    // 0x140b590f4: mov rax, r10
    rax = v8108;

    // 0x140b590fa: mov r10, rax
    r10 = v8220;

    // 0x140b590fd: add rdx, rdi
    rdx = v8212;

    // 0x140b59104: add rbx, rdx
    rbx = v8227;

    // 0x140b59107: add r9, rax
    r9 = v8220;

    // 0x140b5910d: mov rax, qword ptr [rbp - 0x10]
    rax = v7000;

    // 0x140b59119: add r8, r9
    r8 = v8269;

    // 0x140b59123: mov rax, r15
    rax = v8063;

    // 0x140b59133: add rdx, r14
    rdx = v8289;

    // 0x140b59136: mov rdi, r13
    rdi = v8202;

    // 0x140b5913d: add rdi, rdx
    rdi = v8302;

    // 0x140b59140: add rax, r10
    rax = v8225;

    // 0x140b59146: sub rax, r9
    rax = v8324;

    // 0x140b59149: sbb rdi, rsi
    rdi = v8332;

    // 0x140b5914c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7048;

    // 0x140b59158: add rax, r8
    rax = v8273;

    // 0x140b5915e: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x140b5917a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5674;

    // 0x140b59181: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5635;

    // 0x140b59185: sub rax, rcx
    rax = t164;

    // 0x140b59188: imul rax, qword ptr [rbp - 0xa8]
    rax = t165;

    // 0x140b59190: add rax, rcx
    rax = t166;

    // 0x140b591a5: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v5700;

    // 0x140b591ac: mov rdi, rbx
    rdi = v8454;

    // 0x140b591bd: mov rax, rbx
    rax = v8454;

    // 0x140b591c3: mov r8, rax
    r8 = v8466;

    // 0x140b591c6: add rdx, rdi
    rdx = v8458;

    // 0x140b591c9: mov r13, qword ptr [rbp - 0x58]
    r13 = v5687;

    // 0x140b591d1: add rcx, rdx
    rcx = v8473;

    // 0x140b591d4: mov r15, qword ptr [rbp - 0x20]
    r15 = v7068;

    // 0x140b591d8: mov r9, r15
    r9 = v8495;

    // 0x140b591e9: mov r10, r15
    r10 = v8499;

    // 0x140b591fa: mov rax, r15
    rax = v8499;

    // 0x140b59200: mov rdi, rax
    rdi = v8515;

    // 0x140b59203: add rdx, r10
    rdx = v8507;

    // 0x140b5920a: mov r10, r9
    r10 = v8530;

    // 0x140b59211: add r10, rdx
    r10 = v8522;

    // 0x140b59214: add rdi, r8
    rdi = v8471;

    // 0x140b59232: mov rax, rbx
    rax = v8454;

    // 0x140b59238: mov r8, rax
    r8 = v8574;

    // 0x140b5923b: add rdx, rcx
    rdx = v8566;

    // 0x140b59242: add r14, rdx
    r14 = v8581;

    // 0x140b59253: mov rax, r15
    rax = v8499;

    // 0x140b59259: mov rcx, rax
    rcx = v8609;

    // 0x140b5925c: add rdx, rsi
    rdx = v8601;

    // 0x140b59263: add r9, rdx
    r9 = v8616;

    // 0x140b59266: add r8, rax
    r8 = v8609;

    // 0x140b5926c: mov rax, qword ptr [rbp - 0x10]
    rax = v7000;

    // 0x140b59278: add rdi, r8
    rdi = v8658;

    // 0x140b59282: mov rax, rbx
    rax = v8454;

    // 0x140b59292: add rdx, r11
    rdx = v8678;

    // 0x140b59295: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5687;

    // 0x140b5929d: add rsi, rdx
    rsi = v8691;

    // 0x140b592a0: add rax, rcx
    rax = v8614;

    // 0x140b592a6: sub rax, r8
    rax = v8713;

    // 0x140b592a9: sbb rsi, r14
    rsi = v8721;

    // 0x140b592ac: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7048;

    // 0x140b592b8: add rax, rdi
    rax = v8662;

    // 0x140b592ce: mov rax, qword ptr [rbp - 0xb8]
    rax = v5862;

    // 0x140b592d5: add rax, qword ptr [rbp - 0x1e0]
    rax = t167;

    // 0x140b592dc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6427;

    // 0x140b592e3: sub rax, rdx
    rax = v8795;

    // 0x140b592e6: mov rcx, rax
    rcx = v8805;

    // 0x140b592f3: add rax, rcx
    rax = t168;

    // 0x140b592f6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5926;

    // 0x140b592fa: imul rax, rdi
    rax = t169;

    // 0x140b592fe: add rax, rdx
    rax = v8827;

    // 0x140b59336: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3159;

    // 0x140b59356: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5245;

    // 0x140b5935a: imul rax, rdx
    rax = v8911;

    // 0x140b59368: imul rdx, rcx
    rdx = v8919;

    // 0x140b59379: imul rcx, rdi
    rcx = t170;

    // 0x140b5937d: sub rdx, rcx
    rdx = t171;

    // 0x140b59380: mov rdi, rdx
    rdi = v8939;

    // 0x140b5938d: add rdx, rdi
    rdx = t172;

    // 0x140b59398: add rax, rcx
    rax = t173;

    // 0x140b5939b: add rax, rdx
    rax = v8971;

    // 0x140b5939e: add rax, qword ptr [r12]
    rax = t174;

    // 0x140b593ac: add rcx, rax
    rcx = t175;

    // 0x140b593b6: pop rbp
    rbp = v2057;

    // 0x1403b0385: mov rsp, r12
    rsp = v8382;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6689;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6724;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6817;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6929;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7199;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7580;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7685;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7756;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7857;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7954;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8053;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8433;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400c2344: mov rsi, r8
    rsi = v9037;

    // 0x1400c2347: mov rbx, rdx
    rbx = v9087;

    // 0x1400c234a: mov rdi, rcx
    rdi = v9031;

    // 0x1400c2357: imul rdx, rax
    rdx = t176;

    // 0x1400c235b: mov r15, rdx
    r15 = v9304;

    // 0x1400c235e: shr r15, 0x20
    r15 = t177;

    // 0x1400c2362: mov rcx, rdx
    rcx = v9304;

    // 0x1400c2365: shr rcx, 0x3c
    rcx = t178;

    // 0x1400c2369: shr r15, cl
    r15 = t179;

    // 0x1400c236c: movabs r12, 0xb562dc9e90207804
    r12 = 0xb562dc9e90207804;

    // 0x1400c2376: xor r15, rdx
    r15 = t180;

    // 0x1400c2379: imul r15, rax
    r15 = t181;

    // 0x1400c237d: xor r15, rbx
    r15 = t182;

    // 0x1400c238a: imul rax, r15
    rax = t183;

    // 0x1400c2398: xor r8, rax
    r8 = t184;

    // 0x1400c239b: xor r13d, r13d
    r13 = 0x0;

    // 0x1400c239e: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x1400c23a3: mov rcx, r14
    rcx = v9375;

    // 0x14027c200: mov rax, rcx
    rax = v9377;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t185;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t186;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140494358: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14233f523: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14233f531: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14233f546: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140b57fa6: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b57fc7: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xf0;
    *(uint64_t*)0x7fff001fec48 = v2805;

    // 0x140b57ff0: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x2b1996a0;

    // 0x140b57ff5: cmp r9d, 0x68
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b58012: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b58041: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x140b58052: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x52c1091c2dab23e9;

    // 0x140b58059: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3001;

    // 0x140b5806a: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x52c1091c2dab23ea;

    // 0x140b5807e: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x86;
    *(uint8_t*)0x7fff001fedf6 = 0x66;
    *(uint8_t*)0x7fff001fedf5 = 0x3;
    *(uint8_t*)0x7fff001fedf4 = 0x4;
    *(uint8_t*)0x7fff001fedf3 = 0xe3;
    *(uint8_t*)0x7fff001fedf2 = 0xa8;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2971;

    // 0x140b58095: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2964;

    // 0x140b580a0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3092;

    // 0x140b580b3: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xb519d07037a26d96;

    // 0x140b580bd: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3126;

    // 0x140b580e3: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x40;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x3d;
    *(uint64_t*)0x7fff001fec40 = v3159;

    // 0x140b58111: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3212;

    // 0x140b58129: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3251;

    // 0x140b5813b: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b58150: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b58177: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3354;

    // 0x140b58185: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3382;

    // 0x140b5819a: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b581af: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b581cc: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3483;

    // 0x140b581dd: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3511;

    // 0x140b581f2: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x100;

    // 0x140b58206: cmp edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b5821b: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3612;

    // 0x140b5822c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3640;

    // 0x140b58241: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b58256: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b58273: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3741;

    // 0x140b58284: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3769;

    // 0x140b58298: cmp eax, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b582ac: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b582c9: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3870;

    // 0x140b582d7: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3898;

    // 0x140b582e4: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x128;

    // 0x140b582fc: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b58311: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xaa;
    *(uint8_t*)0x7fff001fedc6 = 0xc6;
    *(uint8_t*)0x7fff001fedc5 = 0x65;
    *(uint8_t*)0x7fff001fedc4 = 0xa8;
    *(uint8_t*)0x7fff001fedc3 = 0x23;
    *(uint8_t*)0x7fff001fedc2 = 0x4a;
    *(uint8_t*)0x7fff001fedc1 = 0x51;
    *(uint64_t*)0x7fff001fedc0 = v3999;

    // 0x140b5831f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x55;
    *(uint8_t*)0x7fff001fec9e = 0x3a;
    *(uint8_t*)0x7fff001fec9d = 0x1a;
    *(uint8_t*)0x7fff001fec9c = 0x56;
    *(uint8_t*)0x7fff001fec9b = 0xdc;
    *(uint8_t*)0x7fff001fec9a = 0xd5;
    *(uint8_t*)0x7fff001fec99 = 0x9b;
    *(uint64_t*)0x7fff001fec98 = v4027;

    // 0x140b58333: cmp eax, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b58347: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b58364: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xaa;
    *(uint8_t*)0x7fff001fecae = 0xc6;
    *(uint8_t*)0x7fff001fecad = 0x65;
    *(uint8_t*)0x7fff001fecac = 0xa8;
    *(uint8_t*)0x7fff001fecab = 0x23;
    *(uint8_t*)0x7fff001fecaa = 0x4a;
    *(uint8_t*)0x7fff001feca9 = 0x51;
    *(uint64_t*)0x7fff001feca8 = v4128;

    // 0x140b58375: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x55;
    *(uint8_t*)0x7fff001fecb6 = 0x3a;
    *(uint8_t*)0x7fff001fecb5 = 0x1a;
    *(uint8_t*)0x7fff001fecb4 = 0x56;
    *(uint8_t*)0x7fff001fecb3 = 0xdc;
    *(uint8_t*)0x7fff001fecb2 = 0xd5;
    *(uint8_t*)0x7fff001fecb1 = 0x9b;
    *(uint64_t*)0x7fff001fecb0 = v4156;

    // 0x140b58389: cmp eax, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b5839d: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b583ba: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xaa;
    *(uint8_t*)0x7fff001fecce = 0xc6;
    *(uint8_t*)0x7fff001feccd = 0x65;
    *(uint8_t*)0x7fff001feccc = 0xa8;
    *(uint8_t*)0x7fff001feccb = 0x23;
    *(uint8_t*)0x7fff001fecca = 0x4a;
    *(uint8_t*)0x7fff001fecc9 = 0x51;
    *(uint64_t*)0x7fff001fecc8 = v4257;

    // 0x140b583ce: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x55;
    *(uint8_t*)0x7fff001fecde = 0x3a;
    *(uint8_t*)0x7fff001fecdd = 0x1a;
    *(uint8_t*)0x7fff001fecdc = 0x56;
    *(uint8_t*)0x7fff001fecdb = 0xdc;
    *(uint8_t*)0x7fff001fecda = 0xd5;
    *(uint8_t*)0x7fff001fecd9 = 0x9a;
    *(uint64_t*)0x7fff001fecd8 = v4287;

    // 0x140b583e2: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x140;

    // 0x140b583f6: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b5840e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xaa;
    *(uint8_t*)0x7fff001fece6 = 0xc6;
    *(uint8_t*)0x7fff001fece5 = 0x65;
    *(uint8_t*)0x7fff001fece4 = 0xa8;
    *(uint8_t*)0x7fff001fece3 = 0x23;
    *(uint8_t*)0x7fff001fece2 = 0x4a;
    *(uint8_t*)0x7fff001fece1 = 0x51;
    *(uint64_t*)0x7fff001fece0 = v4390;

    // 0x140b58422: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x55;
    *(uint8_t*)0x7fff001fecf6 = 0x3a;
    *(uint8_t*)0x7fff001fecf5 = 0x1a;
    *(uint8_t*)0x7fff001fecf4 = 0x56;
    *(uint8_t*)0x7fff001fecf3 = 0xdc;
    *(uint8_t*)0x7fff001fecf2 = 0xd5;
    *(uint8_t*)0x7fff001fecf1 = 0x9a;
    *(uint64_t*)0x7fff001fecf0 = v4420;

    // 0x140b58432: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0xaa;
    *(uint8_t*)0x7fff001fec76 = 0xc6;
    *(uint8_t*)0x7fff001fec75 = 0x65;
    *(uint8_t*)0x7fff001fec74 = 0xa8;
    *(uint8_t*)0x7fff001fec73 = 0x23;
    *(uint8_t*)0x7fff001fec72 = 0x4a;
    *(uint8_t*)0x7fff001fec71 = 0x50;
    *(uint64_t*)0x7fff001fec70 = v2853;

    // 0x140b5843d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x234a5000;

    // 0x140b58451: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2b1996a0;

    // 0x140b5846e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xaa;
    *(uint8_t*)0x7fff001fed06 = 0xc6;
    *(uint8_t*)0x7fff001fed05 = 0x65;
    *(uint8_t*)0x7fff001fed04 = 0xa8;
    *(uint8_t*)0x7fff001fed03 = 0x23;
    *(uint8_t*)0x7fff001fed02 = 0x4a;
    *(uint8_t*)0x7fff001fed01 = 0x51;
    *(uint64_t*)0x7fff001fed00 = v4532;

    // 0x140b58482: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x55;
    *(uint8_t*)0x7fff001fed0e = 0x3a;
    *(uint8_t*)0x7fff001fed0d = 0x1a;
    *(uint8_t*)0x7fff001fed0c = 0x56;
    *(uint8_t*)0x7fff001fed0b = 0xdc;
    *(uint8_t*)0x7fff001fed0a = 0xd5;
    *(uint8_t*)0x7fff001fed09 = 0x9a;
    *(uint64_t*)0x7fff001fed08 = v4562;

    // 0x140b58492: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x150;

    // 0x140b584a3: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b584be: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4652;

    // 0x140b58502: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xaa;
    *(uint8_t*)0x7fff001fed3e = 0xc6;
    *(uint8_t*)0x7fff001fed3d = 0x65;
    *(uint8_t*)0x7fff001fed3c = 0xa8;
    *(uint8_t*)0x7fff001fed3b = 0x23;
    *(uint8_t*)0x7fff001fed3a = 0x4a;
    *(uint8_t*)0x7fff001fed39 = 0x51;
    *(uint64_t*)0x7fff001fed38 = v4720;

    // 0x140b5858b: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4753;

    // 0x140b585d7: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3107;

    // 0x140b585df: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x55;
    *(uint8_t*)0x7fff001fed46 = 0x3a;
    *(uint8_t*)0x7fff001fed45 = 0x1a;
    *(uint8_t*)0x7fff001fed44 = 0x56;
    *(uint8_t*)0x7fff001fed43 = 0xdc;
    *(uint8_t*)0x7fff001fed42 = 0xd5;
    *(uint8_t*)0x7fff001fed41 = 0x9a;
    *(uint64_t*)0x7fff001fed40 = v4987;

    // 0x140b5862b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9e979e2c9b0fb2a0;

    // 0x140b586c1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5245;

    // 0x140b586d9: cmp rax, rcx
    *(bytes<0>*)<sym> = t271;

    // 0x140b586e0: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5286;

    // 0x140b5871d: cmp r8, rax
    *(bytes<0>*)<sym> = t272;

    // 0x140b58724: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t273;
    *(uint8_t*)0x7fff001fee2e = t273;

    // 0x140b58738: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t274;
    *(uint8_t*)0x7fff001fec96 = t275;
    *(uint8_t*)0x7fff001fec95 = t276;
    *(uint8_t*)0x7fff001fec94 = t277;
    *(uint8_t*)0x7fff001fec93 = t278;
    *(uint8_t*)0x7fff001fec92 = t279;
    *(uint8_t*)0x7fff001fec91 = t280;
    *(uint64_t*)0x7fff001fec90 = v5163;

    // 0x140b58765: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x7f;
    *(uint8_t*)0x7fff001fec56 = 0x69;
    *(uint8_t*)0x7fff001fec55 = 0xd4;
    *(uint8_t*)0x7fff001fec54 = 0xb0;
    *(uint8_t*)0x7fff001fec53 = 0x49;
    *(uint8_t*)0x7fff001fec52 = 0x49;
    *(uint8_t*)0x7fff001fec51 = 0xaa;
    *(uint64_t*)0x7fff001fec50 = v5438;

    // 0x140b58770: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t281;
    *(uint8_t*)0x7fff001fed66 = t282;
    *(uint8_t*)0x7fff001fed65 = t283;
    *(uint8_t*)0x7fff001fed64 = t284;
    *(uint8_t*)0x7fff001fed63 = t285;
    *(uint8_t*)0x7fff001fed62 = t286;
    *(uint8_t*)0x7fff001fed61 = t287;
    *(uint64_t*)0x7fff001fed60 = v5451;

    // 0x140b5877b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t288;
    *(uint8_t*)0x7fff001fed56 = t289;
    *(uint8_t*)0x7fff001fed55 = t290;
    *(uint8_t*)0x7fff001fed54 = t291;
    *(uint8_t*)0x7fff001fed53 = t292;
    *(uint8_t*)0x7fff001fed52 = t293;
    *(uint8_t*)0x7fff001fed51 = t294;
    *(uint64_t*)0x7fff001fed50 = v5464;

    // 0x140b58786: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v5477;

    // 0x140b58791: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t295;
    *(uint8_t*)0x7fff001fed5e = t296;
    *(uint8_t*)0x7fff001fed5d = t297;
    *(uint8_t*)0x7fff001fed5c = t298;
    *(uint8_t*)0x7fff001fed5b = t299;
    *(uint8_t*)0x7fff001fed5a = t300;
    *(uint8_t*)0x7fff001fed59 = t301;
    *(uint64_t*)0x7fff001fed58 = v5490;

    // 0x140b5879c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5503;

    // 0x140b587a7: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5516;

    // 0x140b587b5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t302;
    *(uint8_t*)0x7fff001fed26 = t303;
    *(uint8_t*)0x7fff001fed25 = t304;
    *(uint8_t*)0x7fff001fed24 = t305;
    *(uint8_t*)0x7fff001fed23 = t306;
    *(uint8_t*)0x7fff001fed22 = t307;
    *(uint8_t*)0x7fff001fed21 = t308;
    *(uint64_t*)0x7fff001fed20 = v5529;

    // 0x140b587c3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5542;

    // 0x140b587d1: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5555;

    // 0x140b587df: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5568;

    // 0x140b587ed: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5581;

    // 0x140b58802: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t309;
    *(uint8_t*)0x7fff001fecd6 = t310;
    *(uint8_t*)0x7fff001fecd5 = t311;
    *(uint8_t*)0x7fff001fecd4 = t312;
    *(uint8_t*)0x7fff001fecd3 = t313;
    *(uint8_t*)0x7fff001fecd2 = t314;
    *(uint8_t*)0x7fff001fecd1 = t315;
    *(uint64_t*)0x7fff001fecd0 = v5596;

    // 0x140b58810: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t316;
    *(uint8_t*)0x7fff001fecbe = t317;
    *(uint8_t*)0x7fff001fecbd = t318;
    *(uint8_t*)0x7fff001fecbc = t319;
    *(uint8_t*)0x7fff001fecbb = t320;
    *(uint8_t*)0x7fff001fecba = t321;
    *(uint8_t*)0x7fff001fecb9 = t322;
    *(uint64_t*)0x7fff001fecb8 = v5609;

    // 0x140b5881e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t323;
    *(uint8_t*)0x7fff001feca6 = t324;
    *(uint8_t*)0x7fff001feca5 = t325;
    *(uint8_t*)0x7fff001feca4 = t326;
    *(uint8_t*)0x7fff001feca3 = t327;
    *(uint8_t*)0x7fff001feca2 = t328;
    *(uint8_t*)0x7fff001feca1 = t329;
    *(uint64_t*)0x7fff001feca0 = v5622;

    // 0x140b5882c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t330;
    *(uint8_t*)0x7fff001fede6 = t331;
    *(uint8_t*)0x7fff001fede5 = t332;
    *(uint8_t*)0x7fff001fede4 = t333;
    *(uint8_t*)0x7fff001fede3 = t334;
    *(uint8_t*)0x7fff001fede2 = t335;
    *(uint8_t*)0x7fff001fede1 = t336;
    *(uint64_t*)0x7fff001fede0 = v5635;

    // 0x140b58837: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5648;

    // 0x140b58845: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5661;

    // 0x140b58853: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t337;
    *(uint8_t*)0x7fff001fec66 = t338;
    *(uint8_t*)0x7fff001fec65 = t339;
    *(uint8_t*)0x7fff001fec64 = t340;
    *(uint8_t*)0x7fff001fec63 = t341;
    *(uint8_t*)0x7fff001fec62 = t342;
    *(uint8_t*)0x7fff001fec61 = t343;
    *(uint64_t*)0x7fff001fec60 = v5674;

    // 0x140b58861: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5687;

    // 0x140b5886c: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5700;

    // 0x140b5887a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xb6;
    *(uint8_t*)0x7fff001fecc6 = 0xa2;
    *(uint8_t*)0x7fff001fecc5 = 0xae;
    *(uint8_t*)0x7fff001fecc4 = 0xe7;
    *(uint8_t*)0x7fff001fecc3 = 0x15;
    *(uint8_t*)0x7fff001fecc2 = 0x34;
    *(uint8_t*)0x7fff001fecc1 = 0xc8;
    *(uint64_t*)0x7fff001fecc0 = v5713;

    // 0x140b58889: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0x23;
    *(uint64_t*)0x7fff001ff008 = v5726;

    // 0x140b58894: mov eax, r13d
    *(bytes<0>*)<sym> = t344;

    // 0x140b588ac: cmp r8, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x140b588b3: mov r14d, esi
    *(bytes<0>*)<sym> = t346;

    // 0x140b588b6: mov dword ptr [rbp - 0xbc], esi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint32_t*)0x7fff001fed74 = t346;

    // 0x140b588fc: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t348;
    *(uint8_t*)0x7fff001fed7e = t349;
    *(uint8_t*)0x7fff001fed7d = t350;
    *(uint8_t*)0x7fff001fed7c = t351;
    *(uint8_t*)0x7fff001fed7b = t352;
    *(uint8_t*)0x7fff001fed7a = t353;
    *(uint8_t*)0x7fff001fed79 = t354;
    *(uint64_t*)0x7fff001fed78 = v5862;

    // 0x140b58907: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0x69;
    *(uint8_t*)0x7fff001fedd5 = 0xd4;
    *(uint8_t*)0x7fff001fedd4 = 0xb0;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0x49;
    *(uint8_t*)0x7fff001fedd1 = 0xaa;
    *(uint64_t*)0x7fff001fedd0 = v5880;

    // 0x140b58921: movzx eax, al
    *(bytes<0>*)<sym> = t355;
    *(bytes<0>*)<sym> = t356;

    // 0x140b58924: and eax, r14d
    *(bytes<0>*)<sym> = t357;

    // 0x140b58927: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t358;
    *(uint8_t*)0x7fff001fedfe = t359;
    *(uint8_t*)0x7fff001fedfd = t360;
    *(uint8_t*)0x7fff001fedfc = t361;
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint64_t*)0x7fff001fedf8 = v5926;

    // 0x140b589a4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6079;

    // 0x140b589bc: cmp rdx, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x140b58a24: cmp r9, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x140b58a2b: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t367;
    *(uint8_t*)0x7fff001fee2f = t367;

    // 0x140b58a68: cmp r9, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x140b58a7d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6275;

    // 0x140b58a90: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6292;

    // 0x140b58aa6: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6309;

    // 0x140b58abf: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6326;

    // 0x140b58ae7: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6349;

    // 0x140b58b00: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6366;

    // 0x140b58b40: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6427;

    // 0x140b58b85: movzx edx, r11b
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x140b58b9a: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t371;
    *(uint8_t*)0x7fff001fee46 = t372;
    *(uint8_t*)0x7fff001fee45 = t373;
    *(uint8_t*)0x7fff001fee44 = t374;
    *(uint8_t*)0x7fff001fee43 = t375;
    *(uint8_t*)0x7fff001fee42 = t376;
    *(uint8_t*)0x7fff001fee41 = t377;
    *(uint64_t*)0x7fff001fee40 = v6557;

    // 0x140b58c04: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t378;
    *(uint8_t*)0x7fff001fed8e = t379;
    *(uint8_t*)0x7fff001fed8d = t380;
    *(uint8_t*)0x7fff001fed8c = t381;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v6665;

    // 0x140b58c0e: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
    *(uint64_t*)0x7fff001fee48 = v6689;

    // 0x140b58c2a: mov qword ptr [r14 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
    *(uint64_t*)0x7fff001fee70 = v6724;

    // 0x140b58c6f: mov qword ptr [r14 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t396;
    *(uint8_t*)0x7fff001fee8e = t397;
    *(uint8_t*)0x7fff001fee8d = t398;
    *(uint8_t*)0x7fff001fee8c = t399;
    *(uint8_t*)0x7fff001fee8b = t400;
    *(uint8_t*)0x7fff001fee8a = t401;
    *(uint8_t*)0x7fff001fee89 = t402;
    *(uint64_t*)0x7fff001fee88 = v6817;

    // 0x140b58caf: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6672;

    // 0x140b58cb6: mov qword ptr [r14 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t403;
    *(uint8_t*)0x7fff001fee96 = t404;
    *(uint8_t*)0x7fff001fee95 = t405;
    *(uint8_t*)0x7fff001fee94 = t406;
    *(uint8_t*)0x7fff001fee93 = t407;
    *(uint8_t*)0x7fff001fee92 = t408;
    *(uint8_t*)0x7fff001fee91 = t409;
    *(uint64_t*)0x7fff001fee90 = v6929;

    // 0x140b58cdd: mov r12d, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t346;

    // 0x140b58cef: movzx eax, r12b
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x140b58cf7: and r9d, eax
    *(bytes<0>*)<sym> = t412;

    // 0x140b58cfa: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
    *(uint64_t*)0x7fff001fee20 = v7000;

    // 0x140b58d07: movzx r12d, al
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x140b58d0f: or r12d, eax
    *(bytes<0>*)<sym> = t422;

    // 0x140b58d16: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v7048;

    // 0x140b58d20: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7068;

    // 0x140b58d40: mov qword ptr [r14 + 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v7128;

    // 0x140b58d44: mov qword ptr [r14 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v7120;

    // 0x140b58d60: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t423;
    *(uint8_t*)0x7fff001fee1e = t424;
    *(uint8_t*)0x7fff001fee1d = t425;
    *(uint8_t*)0x7fff001fee1c = t426;
    *(uint8_t*)0x7fff001fee1b = t427;
    *(uint8_t*)0x7fff001fee1a = t428;
    *(uint8_t*)0x7fff001fee19 = t429;
    *(uint64_t*)0x7fff001fee18 = v7177;

    // 0x140b58d67: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
    *(uint64_t*)0x7fff001feec8 = v7199;

    // 0x140b58db0: mov qword ptr [r14 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t437;
    *(uint8_t*)0x7fff001feeee = t438;
    *(uint8_t*)0x7fff001feeed = t439;
    *(uint8_t*)0x7fff001feeec = t440;
    *(uint8_t*)0x7fff001feeeb = t441;
    *(uint8_t*)0x7fff001feeea = t442;
    *(uint8_t*)0x7fff001feee9 = t443;
    *(uint64_t*)0x7fff001feee8 = v7228;

    // 0x140b58e3d: mov qword ptr [r8 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v7454;

    // 0x140b58e7d: mov qword ptr [r8 + 0xb0], r10
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v7446;

    // 0x140b58e84: mov qword ptr [r8 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7529;

    // 0x140b58e8b: mov qword ptr [r8 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7521;

    // 0x140b58eb0: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7580;

    // 0x140b58f06: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t444;
    *(uint8_t*)0x7fff001fef3e = t445;
    *(uint8_t*)0x7fff001fef3d = t446;
    *(uint8_t*)0x7fff001fef3c = t447;
    *(uint8_t*)0x7fff001fef3b = t448;
    *(uint8_t*)0x7fff001fef3a = t449;
    *(uint8_t*)0x7fff001fef39 = t450;
    *(uint64_t*)0x7fff001fef38 = v7685;

    // 0x140b58f51: mov qword ptr [r8 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t451;
    *(uint8_t*)0x7fff001fef46 = t452;
    *(uint8_t*)0x7fff001fef45 = t453;
    *(uint8_t*)0x7fff001fef44 = t454;
    *(uint8_t*)0x7fff001fef43 = t455;
    *(uint8_t*)0x7fff001fef42 = t456;
    *(uint8_t*)0x7fff001fef41 = t457;
    *(uint64_t*)0x7fff001fef40 = v7756;

    // 0x140b58f9e: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t458;
    *(uint8_t*)0x7fff001fef66 = t459;
    *(uint8_t*)0x7fff001fef65 = t460;
    *(uint8_t*)0x7fff001fef64 = t461;
    *(uint8_t*)0x7fff001fef63 = t462;
    *(uint8_t*)0x7fff001fef62 = t463;
    *(uint8_t*)0x7fff001fef61 = t464;
    *(uint64_t*)0x7fff001fef60 = v7857;

    // 0x140b58fec: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t465;
    *(uint8_t*)0x7fff001fef96 = t466;
    *(uint8_t*)0x7fff001fef95 = t467;
    *(uint8_t*)0x7fff001fef94 = t468;
    *(uint8_t*)0x7fff001fef93 = t469;
    *(uint8_t*)0x7fff001fef92 = t470;
    *(uint8_t*)0x7fff001fef91 = t471;
    *(uint64_t*)0x7fff001fef90 = v7954;

    // 0x140b59162: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t472;
    *(uint8_t*)0x7fff001fef9e = t473;
    *(uint8_t*)0x7fff001fef9d = t474;
    *(uint8_t*)0x7fff001fef9c = t475;
    *(uint8_t*)0x7fff001fef9b = t476;
    *(uint8_t*)0x7fff001fef9a = t477;
    *(uint8_t*)0x7fff001fef99 = t478;
    *(uint64_t*)0x7fff001fef98 = v8053;

    // 0x140b5916a: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v8374;

    // 0x140b59172: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8366;

    // 0x140b59193: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t479;
    *(uint8_t*)0x7fff001fefb6 = t480;
    *(uint8_t*)0x7fff001fefb5 = t481;
    *(uint8_t*)0x7fff001fefb4 = t482;
    *(uint8_t*)0x7fff001fefb3 = t483;
    *(uint8_t*)0x7fff001fefb2 = t484;
    *(uint8_t*)0x7fff001fefb1 = t485;
    *(uint64_t*)0x7fff001fefb0 = v8433;

    // 0x140b592be: mov qword ptr [r12 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v8763;

    // 0x140b592c6: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8755;

    // 0x140b59301: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t486;
    *(uint8_t*)0x7fff001fefde = t487;
    *(uint8_t*)0x7fff001fefdd = t488;
    *(uint8_t*)0x7fff001fefdc = t489;
    *(uint8_t*)0x7fff001fefdb = t490;
    *(uint8_t*)0x7fff001fefda = t491;
    *(uint8_t*)0x7fff001fefd9 = t492;
    *(uint64_t*)0x7fff001fefd8 = v8831;

    // 0x140b59324: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8861;

    // 0x140b59344: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8892;

    // 0x1403b0388: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1403b038d;

    // 0x1403b0395: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x1403b0399;

    // 0x1400c2302: push r15
    *(uint8_t*)0x7fff001feff7 = t493;
    *(uint8_t*)0x7fff001feff6 = t494;
    *(uint8_t*)0x7fff001feff5 = t495;
    *(uint8_t*)0x7fff001feff4 = t496;
    *(uint8_t*)0x7fff001feff3 = t497;
    *(uint8_t*)0x7fff001feff2 = t498;
    *(uint8_t*)0x7fff001feff1 = t499;
    *(uint64_t*)0x7fff001feff0 = v9067;

    // 0x1400c2304: push r14
    *(uint8_t*)0x7fff001fefef = t500;
    *(uint8_t*)0x7fff001fefee = t501;
    *(uint8_t*)0x7fff001fefed = t502;
    *(uint8_t*)0x7fff001fefec = t503;
    *(uint8_t*)0x7fff001fefeb = t504;
    *(uint8_t*)0x7fff001fefea = t505;
    *(uint8_t*)0x7fff001fefe9 = t506;
    *(uint64_t*)0x7fff001fefe8 = v9043;

    // 0x1400c2306: push r13
    *(uint8_t*)0x7fff001fefe7 = t507;
    *(uint8_t*)0x7fff001fefe6 = t508;
    *(uint8_t*)0x7fff001fefe5 = t509;
    *(uint8_t*)0x7fff001fefe4 = t510;
    *(uint8_t*)0x7fff001fefe3 = t511;
    *(uint8_t*)0x7fff001fefe2 = t512;
    *(uint8_t*)0x7fff001fefe1 = t513;
    *(uint64_t*)0x7fff001fefe0 = v9065;

    // 0x1400c2308: push r12
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v9041;

    // 0x1400c230a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t521;
    *(uint8_t*)0x7fff001fefd6 = t522;
    *(uint8_t*)0x7fff001fefd5 = t523;
    *(uint8_t*)0x7fff001fefd4 = t524;
    *(uint8_t*)0x7fff001fefd3 = t525;
    *(uint8_t*)0x7fff001fefd2 = t526;
    *(uint8_t*)0x7fff001fefd1 = t527;
    *(uint64_t*)0x7fff001fefd0 = v9051;

    // 0x1400c230b: push rdi
    *(uint8_t*)0x7fff001fefcf = t528;
    *(uint8_t*)0x7fff001fefce = t529;
    *(uint8_t*)0x7fff001fefcd = t530;
    *(uint8_t*)0x7fff001fefcc = t531;
    *(uint8_t*)0x7fff001fefcb = t532;
    *(uint8_t*)0x7fff001fefca = t533;
    *(uint8_t*)0x7fff001fefc9 = t534;
    *(uint64_t*)0x7fff001fefc8 = v9083;

    // 0x1400c230c: push rbx
    *(uint8_t*)0x7fff001fefc7 = t535;
    *(uint8_t*)0x7fff001fefc6 = t536;
    *(uint8_t*)0x7fff001fefc5 = t537;
    *(uint8_t*)0x7fff001fefc4 = t538;
    *(uint8_t*)0x7fff001fefc3 = t539;
    *(uint8_t*)0x7fff001fefc2 = t540;
    *(uint8_t*)0x7fff001fefc1 = t541;
    *(uint64_t*)0x7fff001fefc0 = v9081;

    // 0x1400c2314: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x1400c231e: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x1400c2328: movdqa xmmword ptr [rsp + 0x100], xmm8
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

    // 0x1400c2332: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x1400c233b: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x1400c23a8: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0xc;
    *(uint8_t*)0x7fff001fee89 = 0x23;
    *(uint64_t*)0x7fff001fee88 = 0x1400c23ad;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t542;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t543;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t544;
    *(uint8_t*)0x7fff001fee86 = t545;
    *(uint8_t*)0x7fff001fee85 = t546;
    *(uint8_t*)0x7fff001fee84 = t547;
    *(uint8_t*)0x7fff001fee83 = t548;
    *(uint8_t*)0x7fff001fee82 = t549;
    *(uint8_t*)0x7fff001fee81 = t550;
    *(uint64_t*)0x7fff001fee80 = v9300;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9402;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t551;
    *(uint8_t*)0x7fff001fee6e = t552;
    *(uint8_t*)0x7fff001fee6d = t553;
    *(uint8_t*)0x7fff001fee6c = t554;
    *(uint8_t*)0x7fff001fee6b = t555;
    *(uint8_t*)0x7fff001fee6a = t556;
    *(uint8_t*)0x7fff001fee69 = t557;
    *(uint64_t*)0x7fff001fee68 = v9361;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9404;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9377;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9398;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t558;
    *(uint8_t*)0x7fff001fee16 = t559;
    *(uint8_t*)0x7fff001fee15 = t560;
    *(uint8_t*)0x7fff001fee14 = t561;
    *(uint8_t*)0x7fff001fee13 = t562;
    *(uint8_t*)0x7fff001fee12 = t563;
    *(uint8_t*)0x7fff001fee11 = t564;
    *(uint64_t*)0x7fff001fee10 = v9298;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
