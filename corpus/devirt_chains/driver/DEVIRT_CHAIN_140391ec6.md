# Devirtualized pseudocode — chain driver_140391ec6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140391ec6` |
| seed | `0x82acea04f61125f7` |
| insns_emulated | `4564` |
| expected_insns | `2078` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1979 |
| raw mem_writes | 6215 |
| stmts after lifting | 3500 |
| constant-only writes before fold | 2170 |
| constant-only writes after fold  | 2170 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 1476 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ba
```

## CSE common sub-expressions

```
    t1 = (v7384 ^ v7380)
    t2 = (v7386 * v7380)
    t3 = (v7397 >> 0x3c)
    t4 = (v7406 >> 0x20)
    t5 = (v7408 >> (zext<64>(extract<7:0>(v7399)) & 0x3f))
    t6 = (v7424 ^ v7422)
    t7 = (v7426 * v7422)
    t8 = (v7437 >> 0x3c)
    t9 = (v7446 >> 0x20)
   t10 = (v7448 >> (zext<64>(extract<7:0>(v7439)) & 0x3f))
   t11 = (v7415 ^ v7393)
   t12 = (v7462 * v7380)
   t13 = (v7455 ^ v7433)
   t14 = (v7473 * v7422)
   t15 = (v7480 ^ v7469)
   t16 = (v7491 + v7484)
   t17 = (v7503 ^ v7501)
   t18 = (v7505 * v7501)
   t19 = (v7516 >> 0x3c)
   t20 = (v7525 >> 0x20)
   t21 = (v7527 >> (zext<64>(extract<7:0>(v7518)) & 0x3f))
   t22 = (v7534 ^ v7512)
   t23 = (v7541 * v7501)
   t24 = (v7548 ^ v7469)
   t25 = (v7559 ^ v7552)
   t26 = (v7570 ^ v7568)
   t27 = (v7572 * v7568)
   t28 = (v7583 >> 0x3c)
   t29 = (v7592 >> 0x20)
   t30 = (v7594 >> (zext<64>(extract<7:0>(v7585)) & 0x3f))
   t31 = (v7601 ^ v7579)
   t32 = (v7608 * v7568)
   t33 = (v7615 ^ v7469)
   t34 = (v7626 ^ v7619)
   t35 = (v7628 | v7561)
   t36 = concat(0x0, ((v7651 == 1) ? 0x1 : 0x0))
   t37 = (v7657 ^ v7655)
   t38 = (v7659 * v7655)
   t39 = (v7670 >> 0x3c)
   t40 = (v7679 >> 0x20)
   t41 = (v7681 >> (zext<64>(extract<7:0>(v7672)) & 0x3f))
   t42 = (v7688 ^ v7666)
   t43 = (v7704 * v7655)
   t44 = (v7711 ^ v7469)
   t45 = concat(0x0, ((v7737 == 1) ? 0x1 : 0x0))
   t46 = (v7747 ^ v7743)
   t47 = (v7749 * v7743)
   t48 = (v7760 >> 0x3c)
   t49 = (v7769 >> 0x20)
   t50 = (v7771 >> (zext<64>(extract<7:0>(v7762)) & 0x3f))
   t51 = zext<?>(v7785)
   t52 = (v7778 ^ v7756)
   t53 = (v7806 * v7743)
   t54 = (v7819 ^ v7817)
   t55 = (v7823 * v7817)
   t56 = (v7834 >> 0x3c)
   t57 = (v7843 >> 0x20)
   t58 = (v7845 >> (zext<64>(extract<7:0>(v7836)) & 0x3f))
   t59 = (v7852 ^ v7830)
   t60 = (v7859 * v7817)
   t61 = (v7813 ^ v7866)
   t62 = (v7877 ^ v7870)
   t63 = (v7745 ^ v7886)
   t64 = (v7888 * v7886)
   t65 = (v7899 >> 0x3c)
   t66 = (v7908 >> 0x20)
   t67 = (v7910 >> (zext<64>(extract<7:0>(v7901)) & 0x3f))
   t68 = (v7917 ^ v7895)
   t69 = (v7924 * v7886)
   t70 = (v7931 ^ v7866)
   t71 = (v7944 ^ v7942)
   t72 = (v7948 * v7942)
   t73 = (v7959 >> 0x3c)
   t74 = (v7968 >> 0x20)
   t75 = (v7970 >> (zext<64>(extract<7:0>(v7961)) & 0x3f))
   t76 = (v7984 ^ v7935)
   t77 = (v7986 | v7879)
   t78 = (v7977 ^ v7955)
   t79 = (v8000 * v7942)
   t80 = (v8007 ^ v7866)
   t81 = (v8018 ^ v8011)
   t82 = (v7493 * v7793)
   t83 = (v8055 - v8027)
   t84 = (v8020 | v7993)
   t85 = concat(0x0, ((v8107 == 1) ? 0x1 : 0x0))
   t86 = (v8115 ^ v8113)
   t87 = (v8117 * v8113)
   t88 = (v8128 >> 0x3c)
   t89 = (v8137 >> 0x20)
   t90 = (v8139 >> (zext<64>(extract<7:0>(v8130)) & 0x3f))
   t91 = (v8146 ^ v8124)
   t92 = (v8177 * v8113)
   t93 = (v8184 ^ v7866)
   t94 = (v8208 - v8206)
   t95 = (v8260 + v8210)
   t96 = (v8364 - v8356)
   t97 = (v8697 - v8695)
   t98 = (v8718 + v8699)
   t99 = (v8916 - v8695)
  t100 = (v8950 + v8942)
  t101 = (v9335 - v8695)
  t102 = (v9377 + v9369)
  t103 = (v9432 - v8027)
  t104 = (v9475 + v8666)
  t105 = (v9531 + v9523)
  t106 = (v8356 + v3306)
  t107 = (v9597 + v9589)
  t108 = zext<?>(v9862)
  t109 = zext<?>(v9867)
  t110 = zext<?>(v9875)
  t111 = zext<?>(v9884)
  t112 = zext<?>(v9891)
  t113 = (v9900 >> 0x1d)
  t114 = (v9909 >> 0x1d)
  t115 = zext<?>(v9918)
  t116 = zext<?>(v9928)
  t117 = zext<?>(v9931)
  t118 = zext<?>(v9939)
  t119 = zext<?>(v9947)
  t120 = (v9955 >> 0x1e)
  t121 = zext<?>(v9964)
  t122 = zext<?>(v9967)
  t123 = (v9975 >> 0x1e)
  t124 = zext<?>(v9984)
  t125 = concat(0x0, (((~(v10002) & ~(v10006)) == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, (((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v10027)
  t128 = zext<?>(v10038)
  t129 = zext<?>(v10047)
  t130 = (v10048 << 0x1e)
  t131 = (v9948 | v10058)
  t132 = (v9865 >> 0x3b)
  t133 = (v10081 >> 0x3b)
  t134 = zext<?>(v10090)
  t135 = zext<?>(v10098)
  t136 = zext<?>(v10106)
  t137 = (v10114 >> 0x3c)
  t138 = (v10072 >> 0x3c)
  t139 = concat(extract<63:8>(v9887), (((~(v10132) & ~(v10136)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v10140)
  t141 = concat(extract<63:8>(v10141), ((v10154 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v10002) & ~(v10006)) == 1) ? 0x1 : 0x0) & ((v10154 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((((~(v10002) & ~(v10006)) == 1) ? 0x1 : 0x0) & ((v10154 == 1) ? 0x1 : 0x0)) | (((~(v10132) & ~(v10136)) == 1) ? 0x1 : 0x0)))
  t144 = concat(extract<63:8>(v10099), (((~(v10174) & ~(v10178)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v10182)
  t146 = zext<?>(v10191)
  t147 = concat(extract<63:8>(v10192), ((v10205 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)) | (((~(v10174) & ~(v10178)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)) | (((~(v10174) & ~(v10178)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10090)))
  t151 = concat(extract<63:8>(v10123), (extract<7:0>(v10123) + extract<7:0>(v10116)))
  t152 = concat(extract<63:8>(v10123), ((extract<7:0>(v10123) + extract<7:0>(v10116)) + (((((~(v10002) & ~(v10006)) == 1) ? 0x1 : 0x0) & ((v10154 == 1) ? 0x1 : 0x0)) | (((~(v10132) & ~(v10136)) == 1) ? 0x1 : 0x0))))
  t153 = concat(extract<63:8>(v10123), (((extract<7:0>(v10123) + extract<7:0>(v10116)) + (((((~(v10002) & ~(v10006)) == 1) ? 0x1 : 0x0) & ((v10154 == 1) ? 0x1 : 0x0)) | (((~(v10132) & ~(v10136)) == 1) ? 0x1 : 0x0))) - ((((((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)) | (((~(v10174) & ~(v10178)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10090))))
  t154 = zext<?>(v10256)
  t155 = (v10257 << 0x3c)
  t156 = (v10065 & v10266)
  t157 = (v10268 | v10259)
  t158 = (v10297 - v10275)
  t159 = (v10312 + v10304)
  t160 = (v10326 - v10275)
  t161 = zext<?>(v10381)
  t162 = zext<?>(v10389)
  t163 = zext<?>(v10402)
  t164 = zext<?>(v10405)
  t165 = zext<?>(v10413)
  t166 = (v10428 >> 0x1e)
  t167 = zext<?>(v10439)
  t168 = zext<?>(v10442)
  t169 = zext<?>(v10459)
  t170 = zext<?>(v10462)
  t171 = concat(0x0, (((~(v10496) & ~(v10500)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v10514)
  t173 = zext<?>(v10530)
  t174 = zext<?>(v10539)
  t175 = (v10531 << 0x1e)
  t176 = (v10568 >> 0x3c)
  t177 = concat(0x0, extract<7:0>(v10570))
  t178 = concat(extract<63:8>(v10443), 0x0)
  t179 = concat(extract<63:8>(v10540), (((~(v10629) & ~(v10633)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v10637)
  t181 = zext<?>(v10646)
  t182 = concat(extract<63:8>(v10443), ((v10660 == 1) ? 0x1 : 0x0))
  t183 = concat(0x0, ((((~(v10496) & ~(v10500)) == 1) ? 0x1 : 0x0) & ((v10660 == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, (((((~(v10496) & ~(v10500)) == 1) ? 0x1 : 0x0) & ((v10660 == 1) ? 0x1 : 0x0)) | (((~(v10629) & ~(v10633)) == 1) ? 0x1 : 0x0)))
  t185 = concat(0x0, ((((((~(v10496) & ~(v10500)) == 1) ? 0x1 : 0x0) & ((v10660 == 1) ? 0x1 : 0x0)) | (((~(v10629) & ~(v10633)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10570)))
  t186 = concat(0x0, (extract<7:0>(v10570) - ((((((~(v10496) & ~(v10500)) == 1) ? 0x1 : 0x0) & ((v10660 == 1) ? 0x1 : 0x0)) | (((~(v10629) & ~(v10633)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10570))))
  t187 = (v10554 & v10266)
  t188 = zext<?>(v10720)
  t189 = (v10721 << 0x3c)
  t190 = (v10712 | v10723)
  t191 = (v11046 - v10730)
  t192 = (v11410 - v10730)
  t193 = (v11468 - v10730)
  t194 = (v11494 - v11484)
  t195 = (v11509 + v11501)
  t196 = (v11639 - v11484)
  t197 = (v11665 + v11657)
  t198 = (v12246 - v12248)
  t199 = (v13094 - v13096)
  t200 = (v13112 - v13096)
  t201 = (v13141 + v13133)
  t202 = (v13151 * v7786)
  t203 = (v13157 + v13153)
  t204 = (v13179 + v13171)
  t205 = (v13193 + v13201)
  t206 = (v13220 + v13228)
  t207 = (v13092 - v13242)
  t208 = (v13276 - v13242)
  t209 = (v13302 + v13294)
  t210 = (v13312 - v13242)
  t211 = (v13350 + v13342)
  t212 = (v13370 + v13114)
  t213 = (v13414 + v13406)
  t214 = (v13096 + v3306)
  t215 = (v13480 + v13472)
  t216 = (v13517 * v7786)
  t217 = (v13523 + v13201)
  t218 = (v13537 + v13545)
  t219 = (v13201 + v13553)
  t220 = (v13581 + v13573)
  t221 = (v13595 + v13545)
  t222 = (v13519 + v2816)
  t223 = (v13687 + v9644)
  t224 = (v13703 + v13695)
  t225 = (v13879 * v13877)
  t226 = (v13885 >> 0x20)
  t227 = (v13894 >> 0x3c)
  t228 = (v13887 >> (zext<64>(extract<7:0>(v13896)) & 0x3f))
  t229 = (v13903 ^ v13881)
  t230 = (v13912 * v13877)
  t231 = (v13919 ^ v13873)
  t232 = (v13944 * v13923)
  t233 = -(v13946)
  t234 = (v13962 * v13923)
  t235 = (v13968 ^ v13873)
  t236 = (v13970 ^ v13964)
  t237 = (v13984 * v13923)
  t238 = (v13990 - v13986)
  t239 = extract<63:56>(v2048)
  t240 = extract<55:48>(v2048)
  t241 = extract<47:40>(v2048)
  t242 = extract<39:32>(v2048)
  t243 = extract<31:24>(v2048)
  t244 = extract<23:16>(v2048)
  t245 = extract<15:8>(v2048)
  t246 = extract<63:56>(v2050)
  t247 = extract<55:48>(v2050)
  t248 = extract<47:40>(v2050)
  t249 = extract<39:32>(v2050)
  t250 = extract<31:24>(v2050)
  t251 = extract<23:16>(v2050)
  t252 = extract<15:8>(v2050)
  t253 = extract<63:56>(v2054)
  t254 = extract<55:48>(v2054)
  t255 = extract<47:40>(v2054)
  t256 = extract<39:32>(v2054)
  t257 = extract<31:24>(v2054)
  t258 = extract<23:16>(v2054)
  t259 = extract<15:8>(v2054)
  t260 = extract<63:56>(v2058)
  t261 = extract<55:48>(v2058)
  t262 = extract<47:40>(v2058)
  t263 = extract<39:32>(v2058)
  t264 = extract<31:24>(v2058)
  t265 = extract<23:16>(v2058)
  t266 = extract<15:8>(v2058)
  t267 = extract<63:56>(v2056)
  t268 = extract<55:48>(v2056)
  t269 = extract<47:40>(v2056)
  t270 = extract<39:32>(v2056)
  t271 = extract<31:24>(v2056)
  t272 = extract<23:16>(v2056)
  t273 = extract<15:8>(v2056)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2053)
  t282 = extract<55:48>(v2053)
  t283 = extract<47:40>(v2053)
  t284 = extract<39:32>(v2053)
  t285 = extract<31:24>(v2053)
  t286 = extract<23:16>(v2053)
  t287 = extract<15:8>(v2053)
  t288 = extract<63:56>(v2055)
  t289 = extract<55:48>(v2055)
  t290 = extract<47:40>(v2055)
  t291 = extract<39:32>(v2055)
  t292 = extract<31:24>(v2055)
  t293 = extract<23:16>(v2055)
  t294 = extract<15:8>(v2055)
  t295 = extract<63:56>(v2057)
  t296 = extract<55:48>(v2057)
  t297 = extract<47:40>(v2057)
  t298 = extract<39:32>(v2057)
  t299 = extract<31:24>(v2057)
  t300 = extract<23:16>(v2057)
  t301 = extract<15:8>(v2057)
  t302 = extract<63:56>(v2403)
  t303 = extract<55:48>(v2403)
  t304 = extract<47:40>(v2403)
  t305 = extract<39:32>(v2403)
  t306 = extract<31:24>(v2403)
  t307 = extract<23:16>(v2403)
  t308 = extract<15:8>(v2403)
  t309 = extract<63:56>(v2059)
  t310 = extract<55:48>(v2059)
  t311 = extract<47:40>(v2059)
  t312 = extract<39:32>(v2059)
  t313 = extract<31:24>(v2059)
  t314 = extract<23:16>(v2059)
  t315 = extract<15:8>(v2059)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v3319)
  t324 = extract<55:48>(v3319)
  t325 = extract<47:40>(v3319)
  t326 = extract<39:32>(v3319)
  t327 = extract<31:24>(v3319)
  t328 = extract<23:16>(v3319)
  t329 = extract<15:8>(v3319)
  t330 = extract<63:56>(v3332)
  t331 = extract<55:48>(v3332)
  t332 = extract<47:40>(v3332)
  t333 = extract<39:32>(v3332)
  t334 = extract<31:24>(v3332)
  t335 = extract<23:16>(v3332)
  t336 = extract<15:8>(v3332)
  t337 = extract<63:56>(v3345)
  t338 = extract<55:48>(v3345)
  t339 = extract<47:40>(v3345)
  t340 = extract<39:32>(v3345)
  t341 = extract<31:24>(v3345)
  t342 = extract<23:16>(v3345)
  t343 = extract<15:8>(v3345)
  t344 = extract<63:56>(v3358)
  t345 = extract<55:48>(v3358)
  t346 = extract<47:40>(v3358)
  t347 = extract<39:32>(v3358)
  t348 = extract<31:24>(v3358)
  t349 = extract<23:16>(v3358)
  t350 = extract<15:8>(v3358)
  t351 = extract<63:56>(v3371)
  t352 = extract<55:48>(v3371)
  t353 = extract<47:40>(v3371)
  t354 = extract<39:32>(v3371)
  t355 = extract<31:24>(v3371)
  t356 = extract<23:16>(v3371)
  t357 = extract<15:8>(v3371)
  t358 = extract<63:56>(v3384)
  t359 = extract<55:48>(v3384)
  t360 = extract<47:40>(v3384)
  t361 = extract<39:32>(v3384)
  t362 = extract<31:24>(v3384)
  t363 = extract<23:16>(v3384)
  t364 = extract<15:8>(v3384)
  t365 = extract<63:56>(v3397)
  t366 = extract<55:48>(v3397)
  t367 = extract<47:40>(v3397)
  t368 = extract<39:32>(v3397)
  t369 = extract<31:24>(v3397)
  t370 = extract<23:16>(v3397)
  t371 = extract<15:8>(v3397)
  t372 = extract<63:56>(v3410)
  t373 = extract<55:48>(v3410)
  t374 = extract<47:40>(v3410)
  t375 = extract<39:32>(v3410)
  t376 = extract<31:24>(v3410)
  t377 = extract<23:16>(v3410)
  t378 = extract<15:8>(v3410)
  t379 = (v7715 - v7722)
  t380 = (extract<31:0>(v7741) & extract<31:0>(v7653))
  t381 = extract<63:56>(v7786)
  t382 = extract<55:48>(v7786)
  t383 = extract<47:40>(v7786)
  t384 = extract<39:32>(v7786)
  t385 = extract<31:24>(v7785)
  t386 = extract<23:16>(v7785)
  t387 = extract<15:8>(v7785)
  t388 = extract<63:56>(v8027)
  t389 = extract<55:48>(v8027)
  t390 = extract<47:40>(v8027)
  t391 = extract<39:32>(v8027)
  t392 = extract<31:24>(v8027)
  t393 = extract<23:16>(v8027)
  t394 = extract<15:8>(v8027)
  t395 = extract<63:56>(v8188)
  t396 = extract<55:48>(v8188)
  t397 = extract<47:40>(v8188)
  t398 = extract<39:32>(v8188)
  t399 = extract<31:24>(v8188)
  t400 = extract<23:16>(v8188)
  t401 = extract<15:8>(v8188)
  t402 = extract<63:56>(v8695)
  t403 = extract<55:48>(v8695)
  t404 = extract<47:40>(v8695)
  t405 = extract<39:32>(v8695)
  t406 = extract<31:24>(v8695)
  t407 = extract<23:16>(v8695)
  t408 = extract<15:8>(v8695)
  t409 = extract<63:56>(v9644)
  t410 = extract<55:48>(v9644)
  t411 = extract<47:40>(v9644)
  t412 = extract<39:32>(v9644)
  t413 = extract<31:24>(v9644)
  t414 = extract<23:16>(v9644)
  t415 = extract<15:8>(v9644)
  t416 = extract<31:0>(v9860)
  t417 = (v9862 & extract<31:0>(v9865))
  t418 = (v9867 + v9867)
  t419 = extract<31:0>((v9860 + v9865))
  t420 = (v9884 - v9875)
  t421 = (extract<31:0>(v9902) & extract<31:0>(v9911))
  t422 = extract<31:0>(v9887)
  t423 = (v9928 & 0x3fffffff)
  t424 = (v9884 & 0x3fffffff)
  t425 = (v9891 & 0x3fffffff)
  t426 = extract<31:0>(v9957)
  t427 = (v9964 & 0x3fffffff)
  t428 = (extract<31:0>(v9957) + extract<31:0>(v9977))
  t429 = (v9931 - v9939)
  t430 = (v9947 - v9939)
  t431 = (v9984 + extract<31:0>(v10008))
  t432 = (v10027 - v9918)
  t433 = (v10038 - extract<31:0>(v10025))
  t434 = (extract<31:0>(v10083) & extract<31:0>(v10074))
  t435 = (v10027 & 0x3fffffff)
  t436 = (v10047 & 0x3fffffff)
  t437 = (v9967 - v10098)
  t438 = (extract<31:0>(v9977) + extract<31:0>(v10008))
  t439 = (v10140 & 0x3fffffff)
  t440 = (v10106 - v10098)
  t441 = (v9918 + extract<31:0>(v10025))
  t442 = -(v10182)
  t443 = (v10191 & 0x3fffffff)
  t444 = (((extract<7:0>(v10123) + extract<7:0>(v10116)) + (((((~(v10002) & ~(v10006)) == 1) ? 0x1 : 0x0) & ((v10154 == 1) ? 0x1 : 0x0)) | (((~(v10132) & ~(v10136)) == 1) ? 0x1 : 0x0))) - ((((((~(v10019) & ~(v10023)) == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)) | (((~(v10174) & ~(v10178)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10090)))
  t445 = zext<?>(v10255)
  t446 = extract<63:56>(v10275)
  t447 = extract<55:48>(v10275)
  t448 = extract<47:40>(v10275)
  t449 = extract<39:32>(v10275)
  t450 = extract<31:24>(v10275)
  t451 = extract<23:16>(v10275)
  t452 = extract<15:8>(v10275)
  t453 = extract<63:56>(v10356)
  t454 = extract<55:48>(v10356)
  t455 = extract<47:40>(v10356)
  t456 = extract<39:32>(v10356)
  t457 = extract<31:24>(v10356)
  t458 = extract<23:16>(v10356)
  t459 = extract<15:8>(v10356)
  t460 = extract<31:0>(v10379)
  t461 = (v10402 & 0x3fffffff)
  t462 = (v10389 & 0x3fffffff)
  t463 = extract<31:0>(v10432)
  t464 = (v10439 & 0x3fffffff)
  t465 = -(v10413)
  t466 = (v10459 & 0x3fffffff)
  t467 = -(extract<31:0>(v10502))
  t468 = (0x3fffffff & v10530)
  t469 = (v10539 - v10514)
  t470 = (v10462 + extract<31:0>(v10502))
  t471 = -(v10637)
  t472 = (v10646 & 0x3fffffff)
  t473 = (extract<7:0>(v10570) - ((((((~(v10496) & ~(v10500)) == 1) ? 0x1 : 0x0) & ((v10660 == 1) ? 0x1 : 0x0)) | (((~(v10629) & ~(v10633)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10570)))
  t474 = zext<?>(v10719)
  t475 = extract<63:56>(v11440)
  t476 = extract<55:48>(v11440)
  t477 = extract<47:40>(v11440)
  t478 = extract<39:32>(v11440)
  t479 = extract<31:24>(v11440)
  t480 = extract<23:16>(v11440)
  t481 = extract<15:8>(v11440)
  t482 = extract<63:56>(v12273)
  t483 = extract<55:48>(v12273)
  t484 = extract<47:40>(v12273)
  t485 = extract<39:32>(v12273)
  t486 = extract<31:24>(v12273)
  t487 = extract<23:16>(v12273)
  t488 = extract<15:8>(v12273)
  t489 = extract<63:56>(v12329)
  t490 = extract<55:48>(v12329)
  t491 = extract<47:40>(v12329)
  t492 = extract<39:32>(v12329)
  t493 = extract<31:24>(v12329)
  t494 = extract<23:16>(v12329)
  t495 = extract<15:8>(v12329)
  t496 = extract<63:56>(v12720)
  t497 = extract<55:48>(v12720)
  t498 = extract<47:40>(v12720)
  t499 = extract<39:32>(v12720)
  t500 = extract<31:24>(v12720)
  t501 = extract<23:16>(v12720)
  t502 = extract<15:8>(v12720)
  t503 = extract<63:56>(v12746)
  t504 = extract<55:48>(v12746)
  t505 = extract<47:40>(v12746)
  t506 = extract<39:32>(v12746)
  t507 = extract<31:24>(v12746)
  t508 = extract<23:16>(v12746)
  t509 = extract<15:8>(v12746)
  t510 = extract<63:56>(v12759)
  t511 = extract<55:48>(v12759)
  t512 = extract<47:40>(v12759)
  t513 = extract<39:32>(v12759)
  t514 = extract<31:24>(v12759)
  t515 = extract<23:16>(v12759)
  t516 = extract<15:8>(v12759)
  t517 = extract<63:56>(v11865)
  t518 = extract<55:48>(v11865)
  t519 = extract<47:40>(v11865)
  t520 = extract<39:32>(v11865)
  t521 = extract<31:24>(v11865)
  t522 = extract<23:16>(v11865)
  t523 = extract<15:8>(v11865)
  t524 = extract<63:56>(v12796)
  t525 = extract<55:48>(v12796)
  t526 = extract<47:40>(v12796)
  t527 = extract<39:32>(v12796)
  t528 = extract<31:24>(v12796)
  t529 = extract<23:16>(v12796)
  t530 = extract<15:8>(v12796)
  t531 = extract<63:56>(v13114)
  t532 = extract<55:48>(v13114)
  t533 = extract<47:40>(v13114)
  t534 = extract<39:32>(v13114)
  t535 = extract<31:24>(v13114)
  t536 = extract<23:16>(v13114)
  t537 = extract<15:8>(v13114)
  t538 = extract<63:56>(v13496)
  t539 = extract<55:48>(v13496)
  t540 = extract<47:40>(v13496)
  t541 = extract<39:32>(v13496)
  t542 = extract<31:24>(v13496)
  t543 = extract<23:16>(v13496)
  t544 = extract<15:8>(v13496)
  t545 = extract<63:56>(v13751)
  t546 = extract<55:48>(v13751)
  t547 = extract<47:40>(v13751)
  t548 = extract<39:32>(v13751)
  t549 = extract<31:24>(v13751)
  t550 = extract<23:16>(v13751)
  t551 = extract<15:8>(v13751)
  t552 = extract<63:56>(v13759)
  t553 = extract<55:48>(v13759)
  t554 = extract<47:40>(v13759)
  t555 = extract<39:32>(v13759)
  t556 = extract<31:24>(v13759)
  t557 = extract<23:16>(v13759)
  t558 = extract<15:8>(v13759)
  t559 = extract<63:56>(v13791)
  t560 = extract<55:48>(v13791)
  t561 = extract<47:40>(v13791)
  t562 = extract<39:32>(v13791)
  t563 = extract<31:24>(v13791)
  t564 = extract<23:16>(v13791)
  t565 = extract<15:8>(v13791)
  t566 = extract<63:56>(v13789)
  t567 = extract<55:48>(v13789)
  t568 = extract<47:40>(v13789)
  t569 = extract<39:32>(v13789)
  t570 = extract<31:24>(v13789)
  t571 = extract<23:16>(v13789)
  t572 = extract<15:8>(v13789)
  t573 = extract<7:0>(v13937)
  t574 = (0x2 * extract<7:0>(v13937))
  t575 = (0x3 * extract<7:0>(v13937))
  t576 = (0x4 * extract<7:0>(v13937))
  t577 = (0x5 * extract<7:0>(v13937))
  t578 = (0x6 * extract<7:0>(v13937))
  t579 = (0x7 * extract<7:0>(v13937))
  t580 = (0x8 * extract<7:0>(v13937))
  t581 = (0x9 * extract<7:0>(v13937))
  t582 = (0xa * extract<7:0>(v13937))
  t583 = (0xb * extract<7:0>(v13937))
  t584 = (0xc * extract<7:0>(v13937))
  t585 = (0xd * extract<7:0>(v13937))
  t586 = (0xe * extract<7:0>(v13937))
  t587 = (0xf * extract<7:0>(v13937))
  t588 = (0x10 * extract<7:0>(v13937))
  t589 = (0x11 * extract<7:0>(v13937))
  t590 = (0x12 * extract<7:0>(v13937))
  t591 = (0x13 * extract<7:0>(v13937))
  t592 = (0x14 * extract<7:0>(v13937))
  t593 = (0x15 * extract<7:0>(v13937))
  t594 = (0x16 * extract<7:0>(v13937))
  t595 = (0x17 * extract<7:0>(v13937))
  t596 = (0x18 * extract<7:0>(v13937))
  t597 = (0x19 * extract<7:0>(v13937))
  t598 = (0x1a * extract<7:0>(v13937))
  t599 = (0x1b * extract<7:0>(v13937))
  t600 = (0x1c * extract<7:0>(v13937))
  t601 = (0x1d * extract<7:0>(v13937))
  t602 = (0x1e * extract<7:0>(v13937))
  t603 = (0x1f * extract<7:0>(v13937))
  t604 = (0x20 * extract<7:0>(v13937))
  t605 = (0x21 * extract<7:0>(v13937))
  t606 = (0x22 * extract<7:0>(v13937))
  t607 = (0x23 * extract<7:0>(v13937))
  t608 = (0x24 * extract<7:0>(v13937))
  t609 = (0x25 * extract<7:0>(v13937))
  t610 = (0x26 * extract<7:0>(v13937))
  t611 = (0x27 * extract<7:0>(v13937))
  t612 = (0x28 * extract<7:0>(v13937))
  t613 = (0x29 * extract<7:0>(v13937))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140042d59: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141080dd6: mov rbp, rsp
    rbp = v2770;

    // 0x141080de7: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141080df6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141080dfe: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141080e37: mov rdi, rsi
    rdi = v2860;

    // 0x141080e4f: mov rcx, rax
    rcx = v2888;

    // 0x141080e69: add rdx, rsi
    rdx = v2920;

    // 0x141080e8a: mov rsi, r9
    rsi = v2803;

    // 0x141080ead: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141080eca: mov rbx, r8
    rbx = v3018;

    // 0x141080ecd: xor rbx, r11
    rbx = v3020;

    // 0x141080ed4: mov rcx, rbx
    rcx = v3031;

    // 0x141080edb: mov r9, rbx
    r9 = v3031;

    // 0x141080eef: mov r15, r8
    r15 = v3018;

    // 0x141080ef2: xor r15, r14
    r15 = v3060;

    // 0x141080ef9: mov rcx, r15
    rcx = v3071;

    // 0x141080f00: mov r10, r15
    r10 = v3071;

    // 0x141080f32: mov rbx, r8
    rbx = v3018;

    // 0x141080f35: xor rbx, r9
    rbx = v3138;

    // 0x141080f3c: mov rcx, rbx
    rcx = v3149;

    // 0x141080f43: mov r14, rbx
    r14 = v3149;

    // 0x141080f77: or rcx, r11
    rcx = v3131;

    // 0x141080f87: xor r8, r11
    r8 = v3233;

    // 0x141080f8e: mov rcx, r8
    rcx = v3242;

    // 0x141080f95: mov r14, r8
    r14 = v3242;

    // 0x141080fb8: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x141080fc3: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x141080fcf: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141080fdb: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x141080fe4: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141080ff3: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141081002: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14108100e: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14108101d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141081046: imul rdi, rcx
    rdi = v2997;

    // 0x14108104d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2953;

    // 0x141081086: imul rsi, rcx
    rsi = v3506;

    // 0x1410810ab: mov r12, r13
    r12 = v2818;

    // 0x1410810cb: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2803;

    // 0x1410810d2: mov rsi, rbx
    rsi = v3589;

    // 0x1410810d5: mov r13, qword ptr [rbp - 0x100]
    r13 = v2816;

    // 0x1410810e2: mov r10, qword ptr [rbp - 0x20]
    r10 = v2860;

    // 0x1410810ed: sub rsi, rdx
    rsi = v3617;

    // 0x141081100: add rcx, rdx
    rcx = v3643;

    // 0x141081107: add rcx, rax
    rcx = v3651;

    // 0x14108114c: sub r15, rdx
    r15 = v3723;

    // 0x14108115f: add rax, rdx
    rax = v3749;

    // 0x141081166: add rax, rsi
    rax = v3757;

    // 0x1410811ae: add rdi, rsi
    rdi = v3834;

    // 0x1410811c8: mov rcx, rsi
    rcx = v3865;

    // 0x1410811db: mov r13, r8
    r13 = v3885;

    // 0x1410811ec: mov r15, r11
    r15 = v3673;

    // 0x1410811ef: mov r9, r11
    r9 = v3673;

    // 0x1410811f2: xor r9, r8
    r9 = v3906;

    // 0x1410811f9: mov rcx, r9
    rcx = v3919;

    // 0x141081200: mov r10, r9
    r10 = v3919;

    // 0x14108120d: mov r14, r10
    r14 = v3948;

    // 0x14108121a: xor r11, r10
    r11 = v3957;

    // 0x141081221: mov rcx, r11
    rcx = v3966;

    // 0x141081228: mov r9, r11
    r9 = v3966;

    // 0x14108124a: mov r10, r15
    r10 = v3908;

    // 0x14108124d: mov r12, r15
    r12 = v3908;

    // 0x141081257: xor r10, r8
    r10 = v4017;

    // 0x14108125e: mov rcx, r10
    rcx = v4041;

    // 0x141081265: mov r11, r10
    r11 = v4041;

    // 0x1410812a1: mov r11, rbx
    r11 = v4119;

    // 0x1410812a6: or r8, rcx
    r8 = v4072;

    // 0x1410812b6: mov r9, r12
    r9 = v4021;

    // 0x1410812b9: xor r9, r8
    r9 = v4145;

    // 0x1410812c0: mov rcx, r9
    rcx = v4156;

    // 0x1410812c7: mov r10, r9
    r10 = v4156;

    // 0x141081300: mov rdi, rax
    rdi = v4230;

    // 0x141081303: mov r12, r11
    r12 = v4127;

    // 0x14108131a: mov r8, rcx
    r8 = v4262;

    // 0x14108132b: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3560;

    // 0x141081345: mov rcx, rdi
    rcx = v4237;

    // 0x141081348: mov r14, rdi
    r14 = v4237;

    // 0x14108134f: imul rcx, r13
    rcx = v3893;

    // 0x141081356: mov r13, qword ptr [rbp - 0x10]
    r13 = v2953;

    // 0x14108136c: mov rsi, r11
    rsi = v4345;

    // 0x141081376: mov rcx, rsi
    rcx = v4358;

    // 0x14108137d: mov rdi, rsi
    rdi = v4358;

    // 0x141081394: mov r10, r11
    r10 = v4345;

    // 0x14108139e: mov rcx, r10
    rcx = v4405;

    // 0x1410813a5: mov rsi, r10
    rsi = v4405;

    // 0x1410813c7: mov r9, r11
    r9 = v4345;

    // 0x1410813d1: mov rcx, r9
    rcx = v4467;

    // 0x1410813d8: mov r10, r9
    r10 = v4467;

    // 0x141081413: mov r9, r11
    r9 = v4345;

    // 0x14108141d: mov rcx, r9
    rcx = v4550;

    // 0x141081424: mov r10, r9
    r10 = v4550;

    // 0x14108144d: mov r9, rbx
    r9 = v4285;

    // 0x14108147d: mov rdi, rsi
    rdi = v4690;

    // 0x1410814d0: imul rax, rdx
    rax = v4304;

    // 0x141081759: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5382;

    // 0x141081954: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3908;

    // 0x14108195b: mov r10, qword ptr [rbp - 0x18]
    r10 = v4345;

    // 0x14108196c: mov rsi, rdx
    rsi = v6732;

    // 0x14108196f: mov r9, rdx
    r9 = v6732;

    // 0x141081980: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4694;

    // 0x141081991: or rcx, rdi
    rcx = v6740;

    // 0x141081997: mov rdi, r9
    rdi = v6749;

    // 0x1410819ca: or rcx, rdx
    rcx = v6871;

    // 0x1410819e1: mov r8, qword ptr [rbp - 0x88]
    r8 = v4805;

    // 0x1410819e8: imul rdi, r8
    rdi = v6887;

    // 0x1410819ef: mov r12, qword ptr [rbp - 0x10]
    r12 = v2953;

    // 0x141081a1b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4835;

    // 0x141081a7f: mov r13, qword ptr [rbp - 0x70]
    r13 = v3885;

    // 0x141081a83: imul r13, r8
    r13 = v7210;

    // 0x141081ad9: mov r15, qword ptr [rbp - 0x90]
    r15 = v3560;

    // 0x141081afe: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3384;

    // 0x141081b02: mov r8, rbx
    r8 = v7382;

    // 0x141081b05: xor r8, rdi
    r8 = t1;

    // 0x141081b08: imul r8, rdi
    r8 = t2;

    // 0x141081b0c: mov rcx, r8
    rcx = v7393;

    // 0x141081b0f: shr rcx, 0x3c
    rcx = t3;

    // 0x141081b13: mov rsi, r8
    rsi = v7393;

    // 0x141081b16: shr rsi, 0x20
    rsi = t4;

    // 0x141081b1a: shr rsi, cl
    rsi = t5;

    // 0x141081b27: mov r10, rbx
    r10 = v7382;

    // 0x141081b2a: xor r10, r9
    r10 = t6;

    // 0x141081b2d: imul r10, r9
    r10 = t7;

    // 0x141081b31: mov rcx, r10
    rcx = v7433;

    // 0x141081b34: shr rcx, 0x3c
    rcx = t8;

    // 0x141081b38: mov r11, r10
    r11 = v7433;

    // 0x141081b3b: shr r11, 0x20
    r11 = t9;

    // 0x141081b3f: shr r11, cl
    r11 = t10;

    // 0x141081b42: xor rsi, r8
    rsi = t11;

    // 0x141081b45: imul rsi, rdi
    rsi = t12;

    // 0x141081b49: xor r11, r10
    r11 = t13;

    // 0x141081b4c: imul r11, r9
    r11 = t14;

    // 0x141081b50: xor r11, rsi
    r11 = t15;

    // 0x141081b5d: add r14, r11
    r14 = t16;

    // 0x141081b6a: mov r8, rbx
    r8 = v7382;

    // 0x141081b6d: xor r8, rdi
    r8 = t17;

    // 0x141081b70: imul r8, rdi
    r8 = t18;

    // 0x141081b74: mov rcx, r8
    rcx = v7512;

    // 0x141081b77: shr rcx, 0x3c
    rcx = t19;

    // 0x141081b7b: mov r9, r8
    r9 = v7512;

    // 0x141081b7e: shr r9, 0x20
    r9 = t20;

    // 0x141081b82: shr r9, cl
    r9 = t21;

    // 0x141081b85: xor r9, r8
    r9 = t22;

    // 0x141081b88: imul r9, rdi
    r9 = t23;

    // 0x141081b8c: xor r9, rsi
    r9 = t24;

    // 0x141081b99: xor r8, r9
    r8 = t25;

    // 0x141081ba6: mov r9, rbx
    r9 = v7382;

    // 0x141081ba9: xor r9, rdi
    r9 = t26;

    // 0x141081bac: imul r9, rdi
    r9 = t27;

    // 0x141081bb0: mov rcx, r9
    rcx = v7579;

    // 0x141081bb3: shr rcx, 0x3c
    rcx = t28;

    // 0x141081bb7: mov r10, r9
    r10 = v7579;

    // 0x141081bba: shr r10, 0x20
    r10 = t29;

    // 0x141081bbe: shr r10, cl
    r10 = t30;

    // 0x141081bc1: xor r10, r9
    r10 = t31;

    // 0x141081bc4: imul r10, rdi
    r10 = t32;

    // 0x141081bc8: xor r10, rsi
    r10 = t33;

    // 0x141081bd5: xor rcx, r10
    rcx = t34;

    // 0x141081bde: or rcx, r8
    rcx = t35;

    // 0x141081be1: sete dil
    rdi = t36;

    // 0x141081bef: mov r10, rbx
    r10 = v7382;

    // 0x141081bf2: xor r10, r8
    r10 = t37;

    // 0x141081bf5: imul r10, r8
    r10 = t38;

    // 0x141081bf9: mov rcx, r10
    rcx = v7666;

    // 0x141081bfc: shr rcx, 0x3c
    rcx = t39;

    // 0x141081c00: mov r9, r10
    r9 = v7666;

    // 0x141081c03: shr r9, 0x20
    r9 = t40;

    // 0x141081c07: shr r9, cl
    r9 = t41;

    // 0x141081c16: xor r9, r10
    r9 = t42;

    // 0x141081c19: imul r9, r8
    r9 = t43;

    // 0x141081c1d: xor r9, rsi
    r9 = t44;

    // 0x141081c2f: sete dl
    rdx = t45;

    // 0x141081c32: mov r10, rdx
    r10 = v7739;

    // 0x141081c3f: mov r9, qword ptr [rbp - 0x40]
    r9 = v3345;

    // 0x141081c43: mov rsi, r9
    rsi = v7745;

    // 0x141081c46: xor rsi, rdx
    rsi = t46;

    // 0x141081c49: imul rsi, rdx
    rsi = t47;

    // 0x141081c4d: mov rcx, rsi
    rcx = v7756;

    // 0x141081c50: shr rcx, 0x3c
    rcx = t48;

    // 0x141081c54: mov r8, rsi
    r8 = v7756;

    // 0x141081c57: shr r8, 0x20
    r8 = t49;

    // 0x141081c5b: shr r8, cl
    r8 = t50;

    // 0x141081c5e: and r10d, edi
    r10 = t51;

    // 0x141081c61: mov r11, r10
    r11 = v7786;

    // 0x141081c6b: xor r8, rsi
    r8 = t52;

    // 0x141081c6e: imul r8, rdx
    r8 = t53;

    // 0x141081c7c: mov rdi, r9
    rdi = v7745;

    // 0x141081c7f: mov r10, r9
    r10 = v7745;

    // 0x141081c82: xor rdi, rsi
    rdi = t54;

    // 0x141081c85: imul rdi, rsi
    rdi = t55;

    // 0x141081c89: mov rcx, rdi
    rcx = v7830;

    // 0x141081c8c: shr rcx, 0x3c
    rcx = t56;

    // 0x141081c90: mov rdx, rdi
    rdx = v7830;

    // 0x141081c93: shr rdx, 0x20
    rdx = t57;

    // 0x141081c97: shr rdx, cl
    rdx = t58;

    // 0x141081c9a: xor rdx, rdi
    rdx = t59;

    // 0x141081c9d: imul rdx, rsi
    rdx = t60;

    // 0x141081ca1: xor r8, rdx
    r8 = t61;

    // 0x141081cae: xor rsi, r8
    rsi = t62;

    // 0x141081cbb: xor r9, r8
    r9 = t63;

    // 0x141081cbe: imul r9, r8
    r9 = t64;

    // 0x141081cc2: mov rcx, r9
    rcx = v7895;

    // 0x141081cc5: shr rcx, 0x3c
    rcx = t65;

    // 0x141081cc9: mov rdi, r9
    rdi = v7895;

    // 0x141081ccc: shr rdi, 0x20
    rdi = t66;

    // 0x141081cd0: shr rdi, cl
    rdi = t67;

    // 0x141081cd3: xor rdi, r9
    rdi = t68;

    // 0x141081cd6: imul rdi, r8
    rdi = t69;

    // 0x141081cda: xor rdi, rdx
    rdi = t70;

    // 0x141081ce7: mov r9, r10
    r9 = v7821;

    // 0x141081cea: mov rbx, r10
    rbx = v7821;

    // 0x141081ced: xor r9, r8
    r9 = t71;

    // 0x141081cf0: imul r9, r8
    r9 = t72;

    // 0x141081cf4: mov rcx, r9
    rcx = v7955;

    // 0x141081cf7: shr rcx, 0x3c
    rcx = t73;

    // 0x141081cfb: mov r10, r9
    r10 = v7955;

    // 0x141081cfe: shr r10, 0x20
    r10 = t74;

    // 0x141081d02: shr r10, cl
    r10 = t75;

    // 0x141081d0f: xor rcx, rdi
    rcx = t76;

    // 0x141081d12: or rcx, rsi
    rcx = t77;

    // 0x141081d15: xor r10, r9
    r10 = t78;

    // 0x141081d18: imul r10, r8
    r10 = t79;

    // 0x141081d1c: xor r10, rdx
    r10 = t80;

    // 0x141081d29: xor rsi, r10
    rsi = t81;

    // 0x141081d2c: imul r14, r11
    r14 = t82;

    // 0x141081d30: mov r11, r15
    r11 = v7353;

    // 0x141081d36: mov r10, qword ptr [rbp - 0x20]
    r10 = v2860;

    // 0x141081d4b: sub r8, r14
    r8 = t83;

    // 0x141081d4e: mov r15, r14
    r15 = v8027;

    // 0x141081d5c: mov r14, r8
    r14 = v8078;

    // 0x141081d65: or rsi, rcx
    rsi = t84;

    // 0x141081d68: sete dil
    rdi = t85;

    // 0x141081d6c: mov r9, rdi
    r9 = v8109;

    // 0x141081d79: mov rdi, rbx
    rdi = v7946;

    // 0x141081d7c: xor rdi, rsi
    rdi = t86;

    // 0x141081d7f: imul rdi, rsi
    rdi = t87;

    // 0x141081d83: mov rcx, rdi
    rcx = v8124;

    // 0x141081d86: shr rcx, 0x3c
    rcx = t88;

    // 0x141081d8a: mov r8, rdi
    r8 = v8124;

    // 0x141081d8d: shr r8, 0x20
    r8 = t89;

    // 0x141081d91: shr r8, cl
    r8 = t90;

    // 0x141081da2: mov r10, r9
    r10 = v8157;

    // 0x141081da9: xor r8, rdi
    r8 = t91;

    // 0x141081dac: imul r8, rsi
    r8 = t92;

    // 0x141081db0: xor r8, rdx
    r8 = t93;

    // 0x141081dba: lea r9, [r15 + r14]
    r9 = v8065;

    // 0x141081dbe: mov rdx, r8
    rdx = v8188;

    // 0x141081dc1: sub rdx, r9
    rdx = t94;

    // 0x141081dce: mov rsi, rax
    rsi = v8155;

    // 0x141081dd1: mov r8, rax
    r8 = v8155;

    // 0x141081ddb: mov rcx, r8
    rcx = v8231;

    // 0x141081de2: mov rax, r8
    rax = v8231;

    // 0x141081df6: add rbx, rdx
    rbx = t95;

    // 0x141081e0a: mov rdi, rsi
    rdi = v8220;

    // 0x141081e14: mov rcx, rdi
    rcx = v8292;

    // 0x141081e1b: mov r8, rdi
    r8 = v8292;

    // 0x141081e3d: add r9, rbx
    r9 = v8206;

    // 0x141081e4a: sub r14, r9
    r14 = t96;

    // 0x141081e54: mov rdx, r14
    rdx = v8366;

    // 0x141081e5b: mov r11, rdx
    r11 = v8389;

    // 0x141081e7d: mov r8, rsi
    r8 = v8220;

    // 0x141081e87: mov rcx, r8
    rcx = v8432;

    // 0x141081e8e: mov r10, r8
    r10 = v8432;

    // 0x141081eb5: mov rbx, rdi
    rbx = v8496;

    // 0x141081ec2: mov r8, rsi
    r8 = v8220;

    // 0x141081ed3: mov rcx, r8
    rcx = v8522;

    // 0x141081eda: mov r10, r8
    r10 = v8522;

    // 0x141081f1a: mov rdi, rsi
    rdi = v8220;

    // 0x141081f24: mov rcx, rdi
    rcx = v8626;

    // 0x141081f2b: mov rsi, rdi
    rsi = v8626;

    // 0x141081f4a: lea r15, [r9 + r11]
    r15 = v8356;

    // 0x141081f4e: mov rax, rsi
    rax = v8666;

    // 0x141081f51: sub rax, r15
    rax = t97;

    // 0x141081f62: add r10, rax
    r10 = t98;

    // 0x141081f6d: mov r13, r10
    r13 = v8720;

    // 0x141081f74: mov rcx, rax
    rcx = v8737;

    // 0x141081f7b: sub r14, r11
    r14 = v8366;

    // 0x141081f7e: sub r14, r13
    r14 = v8763;

    // 0x141081f88: mov rsi, rax
    rsi = v8783;

    // 0x141081fa6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3908;

    // 0x141081fad: xor rdx, rax
    rdx = v8827;

    // 0x141081fb4: mov rcx, rdx
    rcx = v8838;

    // 0x141081fbb: mov rdi, rdx
    rdi = v8838;

    // 0x141081fc5: sub r10, r13
    r10 = v8720;

    // 0x141081fc8: sub r10, r14
    r10 = v8867;

    // 0x141081fe1: mov rax, rdi
    rax = v8894;

    // 0x141081fe4: sub rax, r15
    rax = t99;

    // 0x141081fe7: sub rax, r14
    rax = v8918;

    // 0x141081fea: sub rax, r13
    rax = v8926;

    // 0x141081fed: sub rax, r10
    rax = v8934;

    // 0x141081ffa: add r11, rax
    r11 = t100;

    // 0x141082007: mov r8, qword ptr [rbp - 0x18]
    r8 = v4345;

    // 0x14108200b: mov rax, r8
    rax = v8962;

    // 0x141082015: mov rcx, rax
    rcx = v8973;

    // 0x14108201c: mov rbx, rax
    rbx = v8973;

    // 0x141082030: mov rdx, r8
    rdx = v8962;

    // 0x14108203a: mov rcx, rdx
    rcx = v9013;

    // 0x141082041: mov rsi, rdx
    rsi = v9013;

    // 0x141082048: shr rsi, cl
    rsi = v9028;

    // 0x141082073: mov rdi, r8
    rdi = v8962;

    // 0x14108207d: mov rcx, rdi
    rcx = v9091;

    // 0x141082084: mov rbx, rdi
    rbx = v9091;

    // 0x1410820a5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4237;

    // 0x1410820b0: mov rbx, rdx
    rbx = v9149;

    // 0x1410820c4: mov rdx, r8
    rdx = v8962;

    // 0x1410820ce: mov rcx, rdx
    rcx = v9182;

    // 0x1410820d5: mov rdi, rdx
    rdi = v9182;

    // 0x1410820fe: mov rdi, rcx
    rdi = v9253;

    // 0x14108210b: mov rdx, r8
    rdx = v8962;

    // 0x141082115: mov rcx, rdx
    rcx = v9268;

    // 0x14108211c: mov r8, rdx
    r8 = v9268;

    // 0x14108213d: mov rcx, r8
    rcx = v9317;

    // 0x141082140: sub rcx, qword ptr [rbp - 0x80]
    rcx = t101;

    // 0x141082144: sub rcx, r14
    rcx = v9337;

    // 0x141082147: sub rcx, r13
    rcx = v9345;

    // 0x14108214a: sub rcx, r10
    rcx = v9353;

    // 0x14108214d: sub rcx, r11
    rcx = v9361;

    // 0x14108215a: add rax, rcx
    rax = t102;

    // 0x14108215d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3560;

    // 0x14108216f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8894;

    // 0x14108217d: mov r8, qword ptr [rbp - 0x20]
    r8 = v8597;

    // 0x141082188: mov rcx, rdx
    rcx = v9408;

    // 0x14108218b: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t103;

    // 0x141082192: sub rcx, qword ptr [rbp - 0x48]
    rcx = v9434;

    // 0x141082196: sub rcx, qword ptr [rbp - 0x140]
    rcx = v9442;

    // 0x1410821a5: mov r15, qword ptr [rbp - 0x138]
    r15 = v8393;

    // 0x1410821ac: sub rcx, r15
    rcx = v9450;

    // 0x1410821af: add rcx, qword ptr [rbp - 0x70]
    rcx = t104;

    // 0x1410821b3: sub rcx, r14
    rcx = v9483;

    // 0x1410821b6: sub rcx, r13
    rcx = v9491;

    // 0x1410821b9: sub rcx, r10
    rcx = v9499;

    // 0x1410821bc: sub rcx, r11
    rcx = v9507;

    // 0x1410821bf: sub rcx, rax
    rcx = v9515;

    // 0x1410821cc: add rdx, rcx
    rdx = t105;

    // 0x1410821cf: add r9, qword ptr [rbp - 0x130]
    r9 = t106;

    // 0x1410821d6: add r9, r15
    r9 = v9541;

    // 0x1410821d9: add r9, r13
    r9 = v9549;

    // 0x1410821dc: add r9, r14
    r9 = v9557;

    // 0x1410821df: add r9, r10
    r9 = v9565;

    // 0x1410821e2: add r9, r11
    r9 = v9573;

    // 0x1410821e5: add r9, rax
    r9 = v9581;

    // 0x1410821f2: add rax, r9
    rax = t107;

    // 0x1410821f5: mov r13, r8
    r13 = v9425;

    // 0x141082203: mov r8, r13
    r8 = v9620;

    // 0x14108220a: add rax, rdx
    rax = v9599;

    // 0x141082211: mov rdx, rsi
    rdx = v9387;

    // 0x14108221c: mov rax, qword ptr [rbp - 0x118]
    rax = v3425;

    // 0x14108223a: sub rcx, rax
    rcx = v9700;

    // 0x14108224a: mov r13, qword ptr [rbp - 0x50]
    r13 = v8037;

    // 0x141082252: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3319;

    // 0x141082259: sub rcx, rax
    rcx = v9732;

    // 0x14108225c: add rax, rdx
    rax = v9728;

    // 0x14108225f: sub rcx, rdx
    rcx = v9734;

    // 0x141082262: mov rdx, rcx
    rdx = v9750;

    // 0x141082265: or r8, rdi
    r8 = v9299;

    // 0x14108226f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8374;

    // 0x141082273: or rcx, qword ptr [rbp - 0x58]
    rcx = v8157;

    // 0x141082277: or rcx, rbx
    rcx = v9160;

    // 0x14108227a: or rcx, r8
    rcx = v9760;

    // 0x14108227d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8805;

    // 0x141082281: or rsi, qword ptr [rbp - 0x68]
    rsi = v8737;

    // 0x141082285: or rsi, rcx
    rsi = v9794;

    // 0x141082288: or rsi, qword ptr [rbp - 0x30]
    rsi = v8783;

    // 0x141082290: mov rcx, rdx
    rcx = v9758;

    // 0x141082297: add rcx, rax
    rcx = v9742;

    // 0x1410822a1: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3397;

    // 0x1410822a8: mov eax, ecx
    rax = t108;

    // 0x1410822aa: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3358;

    // 0x1410822b1: and eax, edi
    rax = t109;

    // 0x1410822b3: add eax, eax
    rax = t110;

    // 0x1410822b5: lea r9d, [rcx + rdi]
    r9 = t111;

    // 0x1410822b9: mov r15, rcx
    r15 = v9860;

    // 0x1410822bc: mov ebx, r9d
    rbx = t111;

    // 0x1410822bf: sub r9d, eax
    r9 = t112;

    // 0x1410822c2: mov rax, rcx
    rax = v9860;

    // 0x1410822c5: shr rax, 0x1d
    rax = t113;

    // 0x1410822c9: mov rcx, rdi
    rcx = v9865;

    // 0x1410822cc: shr rcx, 0x1d
    rcx = t114;

    // 0x1410822d0: and eax, ecx
    rax = t115;

    // 0x1410822d7: mov esi, r15d
    rsi = t116;

    // 0x1410822da: and esi, ecx
    rsi = t117;

    // 0x1410822dc: and ebx, ecx
    rbx = t118;

    // 0x1410822de: and r9d, ecx
    r9 = t119;

    // 0x1410822e1: mov r10, r15
    r10 = v9887;

    // 0x1410822e4: shr r10, 0x1e
    r10 = t120;

    // 0x1410822e8: mov r12d, r10d
    r12 = t121;

    // 0x1410822eb: and r12d, ecx
    r12 = t122;

    // 0x1410822ee: mov r8, rdi
    r8 = v9865;

    // 0x1410822f1: shr r8, 0x1e
    r8 = t123;

    // 0x1410822f5: add r10d, r8d
    r10 = t124;

    // 0x1410822fc: seta dl
    rdx = t125;

    // 0x141082304: seta sil
    rsi = t126;

    // 0x141082308: add r10d, edx
    r10 = t127;

    // 0x14108230b: mov ebx, r10d
    rbx = t127;

    // 0x14108230e: sub r10d, eax
    r10 = t128;

    // 0x141082311: sub r10d, esi
    r10 = t129;

    // 0x141082314: mov r11d, r10d
    r11 = t129;

    // 0x141082317: shl r10, 0x1e
    r10 = t130;

    // 0x14108231b: or r9, r10
    r9 = t131;

    // 0x14108231e: mov r10, rdi
    r10 = v9865;

    // 0x141082321: shr rdi, 0x3b
    rdi = t132;

    // 0x141082325: mov r14, r15
    r14 = v9887;

    // 0x141082328: shr r14, 0x3b
    r14 = t133;

    // 0x14108232c: and r14d, edi
    r14 = t134;

    // 0x14108232f: and ebx, ecx
    rbx = t135;

    // 0x141082331: and r11d, ecx
    r11 = t136;

    // 0x141082334: mov rdi, r15
    rdi = v9887;

    // 0x141082337: shr rdi, 0x3c
    rdi = t137;

    // 0x14108233b: shr r10, 0x3c
    r10 = t138;

    // 0x141082342: seta r15b
    r15 = t139;

    // 0x141082346: add r8d, edx
    r8 = t140;

    // 0x141082350: sete r8b
    r8 = t141;

    // 0x141082354: and dl, r8b
    rdx = t142;

    // 0x141082357: or dl, r15b
    rdx = t143;

    // 0x14108235d: seta bl
    rbx = t144;

    // 0x141082360: add eax, esi
    rax = t145;

    // 0x141082362: neg eax
    rax = t146;

    // 0x141082369: sete al
    rax = t147;

    // 0x14108236c: and sil, al
    rsi = t148;

    // 0x14108236f: or sil, bl
    rsi = t149;

    // 0x141082372: add sil, r14b
    rsi = t150;

    // 0x141082375: add r10b, dil
    r10 = t151;

    // 0x141082378: add r10b, dl
    r10 = t152;

    // 0x14108237b: sub r10b, sil
    r10 = t153;

    // 0x14108237e: movzx eax, r10b
    rax = t154;

    // 0x141082382: shl rax, 0x3c
    rax = t155;

    // 0x141082390: and r9, rdx
    r9 = t156;

    // 0x141082393: or r9, rax
    r9 = t157;

    // 0x1410823a7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3560;

    // 0x1410823b1: sub rax, r9
    rax = t158;

    // 0x1410823be: add rsi, rax
    rsi = t159;

    // 0x1410823c5: mov rax, qword ptr [rbp - 0xe8]
    rax = v3332;

    // 0x1410823cc: sub rax, r9
    rax = t160;

    // 0x1410823cf: sub rax, rsi
    rax = v10328;

    // 0x1410823d2: add rsi, r9
    rsi = v10275;

    // 0x1410823da: add rax, rsi
    rax = v10344;

    // 0x1410823e4: mov r12, qword ptr [rbp - 0x118]
    r12 = v3425;

    // 0x1410823ee: mov r8, qword ptr [rbp - 0x40]
    r8 = v3345;

    // 0x1410823f2: or esi, r8d
    rsi = t161;

    // 0x1410823f5: lea eax, [r12 + r8]
    rax = t162;

    // 0x1410823f9: mov r11d, eax
    r11 = t162;

    // 0x1410823fe: mov r10d, r8d
    r10 = t163;

    // 0x141082401: and r10d, ecx
    r10 = t164;

    // 0x141082404: and r11d, ecx
    r11 = t165;

    // 0x141082409: mov rsi, r8
    rsi = v10379;

    // 0x14108240c: mov r13, r8
    r13 = v10379;

    // 0x14108240f: shr rsi, 0x1e
    rsi = t166;

    // 0x141082413: mov ebx, esi
    rbx = t167;

    // 0x141082415: and ebx, ecx
    rbx = t168;

    // 0x141082417: mov r9, r12
    r9 = v10375;

    // 0x14108241e: lea r15d, [r9 + rsi]
    r15 = t169;

    // 0x141082422: or esi, r9d
    rsi = t170;

    // 0x141082435: seta r10b
    r10 = t171;

    // 0x141082439: add r15d, r8d
    r15 = t169;

    // 0x14108243c: mov r14d, r15d
    r14 = t169;

    // 0x14108243f: and r14d, ecx
    r14 = t172;

    // 0x141082445: sub r15d, r10d
    r15 = t173;

    // 0x141082448: and ecx, r15d
    rcx = t174;

    // 0x14108244b: shl r15, 0x1e
    r15 = t175;

    // 0x14108244f: or rax, r15
    rax = v10547;

    // 0x141082456: mov r15, r13
    r15 = v10430;

    // 0x141082459: shr r15, 0x3c
    r15 = t176;

    // 0x141082460: or r11b, r15b
    r11 = t177;

    // 0x141082466: seta bl
    rbx = t178;

    // 0x141082480: seta cl
    rcx = t179;

    // 0x141082483: add esi, r10d
    rsi = t180;

    // 0x141082486: neg esi
    rsi = t181;

    // 0x14108248e: sete bl
    rbx = t182;

    // 0x141082491: mov rsi, r12
    rsi = v10561;

    // 0x141082494: add sil, r15b
    rsi = t177;

    // 0x141082497: add sil, r8b
    rsi = t177;

    // 0x14108249a: and r10b, bl
    r10 = t183;

    // 0x14108249d: or r10b, cl
    r10 = t184;

    // 0x1410824a0: add r10b, r11b
    r10 = t185;

    // 0x1410824a3: sub sil, r10b
    rsi = t186;

    // 0x1410824a6: and rax, rdx
    rax = t187;

    // 0x1410824a9: movzx ecx, sil
    rcx = t188;

    // 0x1410824ad: shl rcx, 0x3c
    rcx = t189;

    // 0x1410824b1: or rax, rcx
    rax = t190;

    // 0x1410824b4: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3005;

    // 0x1410824d9: mov r9, rdx
    r9 = v10739;

    // 0x1410824e0: mov rdx, r10
    rdx = v10737;

    // 0x1410824ed: add r8, r9
    r8 = v10775;

    // 0x1410824f0: add rdx, r8
    rdx = v10799;

    // 0x141082500: add rsi, rsi
    rsi = v10817;

    // 0x14108250d: add rcx, rdx
    rcx = v10832;

    // 0x141082510: mov r9, rcx
    r9 = v10834;

    // 0x141082513: sub rcx, rsi
    rcx = v10834;

    // 0x141082520: mov r10, rdx
    r10 = v10807;

    // 0x141082529: mov r14, rdx
    r14 = v10807;

    // 0x14108253a: mov r11, rcx
    r11 = v10844;

    // 0x14108258d: mov r12, rdi
    r12 = v10295;

    // 0x1410825a5: mov r9, r11
    r9 = v11018;

    // 0x1410825b1: mov r8, rdx
    r8 = v10960;

    // 0x1410825b4: sub r8, rax
    r8 = t191;

    // 0x1410825d8: mov r9, r11
    r9 = v11102;

    // 0x1410825e2: mov rcx, r9
    rcx = v11120;

    // 0x1410825e9: mov r14, r9
    r14 = v11120;

    // 0x141082604: mov rbx, r11
    rbx = v11102;

    // 0x14108260e: mov rcx, rbx
    rcx = v11171;

    // 0x141082615: mov rsi, rbx
    rsi = v11171;

    // 0x141082633: mov rbx, r11
    rbx = v11102;

    // 0x14108263d: mov rcx, rbx
    rcx = v11229;

    // 0x141082644: mov r13, rbx
    r13 = v11229;

    // 0x14108268c: mov rcx, r11
    rcx = v11319;

    // 0x141082693: mov rbx, r11
    rbx = v11319;

    // 0x1410826c2: add r9, r8
    r9 = v11048;

    // 0x1410826c5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8037;

    // 0x1410826cd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3345;

    // 0x1410826d1: sub rcx, rax
    rcx = t192;

    // 0x1410826d4: sub rcx, r9
    rcx = v11412;

    // 0x1410826d7: add r9, rax
    r9 = v10730;

    // 0x1410826df: add rcx, r9
    rcx = v11428;

    // 0x1410826e6: mov r10, qword ptr [rbp - 0x58]
    r10 = v8157;

    // 0x1410826ea: or r10, rsi
    r10 = v11404;

    // 0x1410826ed: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3371;

    // 0x1410826f4: sub rcx, rax
    rcx = t193;

    // 0x1410826fb: mov rdi, rcx
    rdi = v11470;

    // 0x1410826fe: add rax, r10
    rax = v10730;

    // 0x14108270e: sub rcx, rax
    rcx = t194;

    // 0x14108271b: add r8, rcx
    r8 = t195;

    // 0x141082728: mov r13, qword ptr [rbp - 0x88]
    r13 = v8220;

    // 0x14108272f: mov rbx, r13
    rbx = v11521;

    // 0x141082739: mov rcx, rbx
    rcx = v11532;

    // 0x141082740: mov r9, rbx
    r9 = v11532;

    // 0x14108275b: mov rcx, r13
    rcx = v11570;

    // 0x141082762: mov r11, r13
    r11 = v11570;

    // 0x141082798: mov rcx, r8
    rcx = v11511;

    // 0x1410827a0: sub rsi, rax
    rsi = t196;

    // 0x1410827a3: sub rsi, rcx
    rsi = v11649;

    // 0x1410827b0: add r15, rsi
    r15 = t197;

    // 0x1410827b3: mov rsi, r15
    rsi = v11667;

    // 0x1410827bb: sub r8, rcx
    r8 = v11511;

    // 0x1410827be: sub r8, rsi
    r8 = v11681;

    // 0x1410827c1: add rax, rcx
    rax = v11484;

    // 0x1410827c4: mov rbx, r8
    rbx = v11689;

    // 0x1410827d0: add rax, r14
    rax = v11697;

    // 0x1410827d3: sub r15, r14
    r15 = v11667;

    // 0x1410827d6: add rcx, r10
    rcx = v11478;

    // 0x1410827d9: mov r9, rdi
    r9 = v11482;

    // 0x1410827dc: sub r9, rcx
    r9 = v11737;

    // 0x1410827df: sub r9, rsi
    r9 = v11739;

    // 0x1410827e2: sub r8, rbx
    r8 = v11689;

    // 0x1410827e5: sub r9, rbx
    r9 = v11747;

    // 0x1410827e8: mov rcx, r15
    rcx = v11721;

    // 0x1410827eb: mov r12, qword ptr [rbp - 0x30]
    r12 = v8783;

    // 0x1410827f3: add rax, rcx
    rax = v11713;

    // 0x1410827f6: sub r8, rcx
    r8 = v11755;

    // 0x1410827f9: sub r9, rcx
    r9 = v11763;

    // 0x1410827fc: sub r15, rcx
    r15 = v11721;

    // 0x1410827ff: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9160;

    // 0x141082807: add rax, r8
    rax = v11779;

    // 0x14108280a: sub r9, r8
    r9 = v11795;

    // 0x14108280d: sub r15, r8
    r15 = v11803;

    // 0x141082815: add rax, r9
    rax = v11817;

    // 0x141082818: sub r15, r9
    r15 = v11833;

    // 0x141082820: add r15, rax
    r15 = v11845;

    // 0x141082823: mov rax, qword ptr [rbp - 0x90]
    rax = v3560;

    // 0x141082837: mov r13, qword ptr [rbp - 0x58]
    r13 = v8157;

    // 0x14108283b: or r8, r13
    r8 = v11886;

    // 0x14108283e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3005;

    // 0x141082848: imul r8, r9
    r8 = v11904;

    // 0x141082854: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8220;

    // 0x141082875: mov r10, rcx
    r10 = v11973;

    // 0x1410828bc: sub rax, rdx
    rax = v12061;

    // 0x1410828bf: mov rcx, rax
    rcx = v12073;

    // 0x1410828c7: add rdx, rcx
    rdx = v12083;

    // 0x1410828ca: sub r9, rcx
    r9 = v12065;

    // 0x1410828cd: sub rax, rcx
    rax = v12073;

    // 0x1410828d0: mov rcx, r9
    rcx = v12095;

    // 0x1410828d8: add rdx, rcx
    rdx = v12113;

    // 0x1410828db: sub rax, rcx
    rax = v12103;

    // 0x1410828de: sub r9, rcx
    r9 = v12095;

    // 0x1410828e1: mov rcx, rax
    rcx = v12125;

    // 0x1410828e9: add rdx, rcx
    rdx = v12143;

    // 0x1410828ec: sub r9, rcx
    r9 = v12133;

    // 0x1410828ef: sub rax, rcx
    rax = v12125;

    // 0x1410828f2: mov rcx, r9
    rcx = v12155;

    // 0x1410828f9: add rdx, rcx
    rdx = v12173;

    // 0x1410828fc: sub rax, rcx
    rax = v12163;

    // 0x1410828ff: sub r9, rcx
    r9 = v12155;

    // 0x141082906: add rdx, rax
    rdx = v12201;

    // 0x141082909: mov rcx, r9
    rcx = v12193;

    // 0x14108290c: sub rcx, rax
    rcx = v12213;

    // 0x141082917: add rcx, rdx
    rcx = v12205;

    // 0x141082921: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3397;

    // 0x141082928: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10275;

    // 0x14108292f: sub rdx, rsi
    rdx = t198;

    // 0x141082932: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8037;

    // 0x141082936: mov rax, qword ptr [rbp - 0x18]
    rax = v9817;

    // 0x14108293a: or rax, rcx
    rax = v12258;

    // 0x141082941: add rax, rsi
    rax = v12248;

    // 0x141082948: mov rax, qword ptr [rbp - 0xd8]
    rax = v3908;

    // 0x14108294f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10978;

    // 0x141082953: sub rdx, rax
    rdx = v12294;

    // 0x14108295a: add rdx, rax
    rdx = v12292;

    // 0x141082961: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3410;

    // 0x141082968: sub r12, rdx
    r12 = v12327;

    // 0x141082976: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2803;

    // 0x14108297d: mov rax, qword ptr [rbp - 0x88]
    rax = v8220;

    // 0x1410829a2: mov r8, r9
    r8 = v12352;

    // 0x1410829c6: mov r13, rdx
    r13 = v12449;

    // 0x1410829fd: or rax, rcx
    rax = v12525;

    // 0x141082a28: mov rax, qword ptr [rbp - 0x10]
    rax = v12308;

    // 0x141082a30: sub rdi, r13
    rdi = v12541;

    // 0x141082a33: mov r11, rdi
    r11 = v12568;

    // 0x141082a3b: add r12, r11
    r12 = v12578;

    // 0x141082a3e: add rax, r12
    rax = v12582;

    // 0x141082a45: add r13, r11
    r13 = v12578;

    // 0x141082a4c: mov rdx, rcx
    rdx = v12556;

    // 0x141082a74: mov r8, qword ptr [rbp - 0x128]
    r8 = v2673;

    // 0x141082a7b: mov r9, qword ptr [rbp - 0x48]
    r9 = v9644;

    // 0x141082a82: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9841;

    // 0x141082a8d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v10356;

    // 0x141082a98: mov r9, qword ptr [rbp - 0x40]
    r9 = v11440;

    // 0x141082aa7: mov r9, qword ptr [rbp - 0xb0]
    r9 = v12227;

    // 0x141082ab5: mov r9, qword ptr [rbp - 0x18]
    r9 = v12273;

    // 0x141082ac0: mov r9, r8
    r9 = v12718;

    // 0x141082afc: sub rcx, r13
    rcx = v12871;

    // 0x141082aff: mov rdx, rcx
    rdx = v12875;

    // 0x141082b02: mov rbx, qword ptr [rbp - 0x68]
    rbx = v8737;

    // 0x141082b0a: add r11, rdx
    r11 = v12887;

    // 0x141082b0d: sub rdi, r11
    rdi = v12568;

    // 0x141082b10: mov rax, rdi
    rax = v12899;

    // 0x141082b13: mov r13, qword ptr [rbp - 0x28]
    r13 = v8805;

    // 0x141082b1b: sub rcx, rdx
    rcx = v12875;

    // 0x141082b1e: sub rcx, rax
    rcx = v12915;

    // 0x141082b21: mov r8, rcx
    r8 = v12923;

    // 0x141082b29: sub rdi, rax
    rdi = v12899;

    // 0x141082b2c: sub rdi, r8
    rdi = v12937;

    // 0x141082b2f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12329;

    // 0x141082b36: sub r10, r12
    r10 = v12953;

    // 0x141082b3e: sub rcx, r8
    rcx = v12923;

    // 0x141082b41: sub rcx, rdi
    rcx = v12967;

    // 0x141082b44: mov rsi, r10
    rsi = v12955;

    // 0x141082b47: sub rsi, rax
    rsi = v12983;

    // 0x141082b4a: add rax, qword ptr [rbp - 0x10]
    rax = v12590;

    // 0x141082b4e: sub rsi, rdi
    rsi = v12985;

    // 0x141082b51: sub rsi, rdx
    rsi = v13001;

    // 0x141082b54: add rax, rdx
    rax = v12887;

    // 0x141082b57: sub rsi, r8
    rsi = v13009;

    // 0x141082b5a: add rax, r8
    rax = v12933;

    // 0x141082b5d: add rax, rdi
    rax = v12963;

    // 0x141082b65: sub rcx, rsi
    rcx = v12975;

    // 0x141082b68: add rax, rsi
    rax = v13049;

    // 0x141082b70: add rax, rcx
    rax = v13069;

    // 0x141082b84: mov r10, rcx
    r10 = v13092;

    // 0x141082b87: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8188;

    // 0x141082b8e: sub r10, r14
    r10 = t199;

    // 0x141082b91: mov r11, qword ptr [rbp - 0x38]
    r11 = v8374;

    // 0x141082b99: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8666;

    // 0x141082b9d: sub rsi, r14
    rsi = t200;

    // 0x141082ba4: sub rsi, r10
    rsi = v13114;

    // 0x141082bb1: add rdx, rsi
    rdx = t201;

    // 0x141082bbe: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t202;

    // 0x141082bd0: add rdi, rsi
    rdi = t203;

    // 0x141082bd8: sub rsi, rdi
    rsi = v13153;

    // 0x141082be5: add r9, rsi
    r9 = t204;

    // 0x141082bed: sub rsi, r9
    rsi = v13171;

    // 0x141082bfa: lea rax, [rsi + r8]
    rax = t205;

    // 0x141082c06: sub rsi, rax
    rsi = v13193;

    // 0x141082c13: lea r11, [rsi + rax]
    r11 = t206;

    // 0x141082c23: lea r12, [r15 + r14]
    r12 = v13096;

    // 0x141082c27: sub rcx, r12
    rcx = t207;

    // 0x141082c2e: sub rdx, rbx
    rdx = v13143;

    // 0x141082c31: sub rdx, rcx
    rdx = v13256;

    // 0x141082c39: mov rax, qword ptr [rbp - 0xa0]
    rax = v8894;

    // 0x141082c40: sub rax, r12
    rax = t208;

    // 0x141082c43: sub rax, rcx
    rax = v13278;

    // 0x141082c46: sub rax, rdx
    rax = v13286;

    // 0x141082c53: add r13, rax
    r13 = t209;

    // 0x141082c56: mov rax, qword ptr [rbp - 0xc0]
    rax = v9317;

    // 0x141082c5d: sub rax, r12
    rax = t210;

    // 0x141082c65: sub rax, rcx
    rax = v13314;

    // 0x141082c68: sub rax, rdx
    rax = v13326;

    // 0x141082c6b: sub rax, r13
    rax = v13334;

    // 0x141082c78: add r12, rax
    r12 = t211;

    // 0x141082c7b: mov rax, qword ptr [rbp - 0x80]
    rax = v9408;

    // 0x141082c7f: sub rax, r15
    rax = v13360;

    // 0x141082c82: sub rax, rcx
    rax = v13362;

    // 0x141082c85: add rax, qword ptr [rbp - 0x70]
    rax = t212;

    // 0x141082c8e: sub rax, rdx
    rax = v13378;

    // 0x141082c91: sub rax, r13
    rax = v13390;

    // 0x141082c94: sub rax, r12
    rax = v13398;

    // 0x141082ca1: add r15, rax
    r15 = t213;

    // 0x141082ca4: add r14, qword ptr [rbp - 0x130]
    r14 = t214;

    // 0x141082cab: add r14, r10
    r14 = v13424;

    // 0x141082cae: add r14, rbx
    r14 = v13432;

    // 0x141082cb1: add r14, rcx
    r14 = v13440;

    // 0x141082cb4: add r14, rdx
    r14 = v13448;

    // 0x141082cb7: add r14, r13
    r14 = v13456;

    // 0x141082cba: add r14, r12
    r14 = v13464;

    // 0x141082cc7: add rax, r14
    rax = t215;

    // 0x141082cca: mov r10, qword ptr [rbp - 0x20]
    r10 = v9620;

    // 0x141082cd2: add rax, r15
    rax = v13482;

    // 0x141082cd5: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x141082cee: imul rax, qword ptr [rbp - 0xa8]
    rax = t216;

    // 0x141082cf6: sub rsi, r11
    rsi = v13220;

    // 0x141082cf9: lea rcx, [rsi + r8]
    rcx = t217;

    // 0x141082d02: sub rsi, rcx
    rsi = v13523;

    // 0x141082d0f: lea rdx, [rsi + r14]
    rdx = t218;

    // 0x141082d18: sub rsi, rdx
    rsi = v13537;

    // 0x141082d1b: add r8, rsi
    r8 = t219;

    // 0x141082d23: sub rsi, r8
    rsi = v13553;

    // 0x141082d30: add rbx, rsi
    rbx = t220;

    // 0x141082d38: sub rsi, rbx
    rsi = v13573;

    // 0x141082d3b: add rsi, r14
    rsi = t221;

    // 0x141082d42: add rax, qword ptr [rbp - 0x100]
    rax = t222;

    // 0x141082d49: add rax, rdi
    rax = v13615;

    // 0x141082d4c: add rax, r9
    rax = v13623;

    // 0x141082d4f: add rax, qword ptr [rbp - 0x40]
    rax = v13631;

    // 0x141082d53: add rax, r11
    rax = v13639;

    // 0x141082d56: add rax, rcx
    rax = v13647;

    // 0x141082d59: add rax, rdx
    rax = v13655;

    // 0x141082d5c: add rax, r8
    rax = v13663;

    // 0x141082d5f: add rax, rbx
    rax = v13671;

    // 0x141082d62: add rax, rsi
    rax = v13679;

    // 0x141082d65: add rax, qword ptr [rbp - 0x48]
    rax = t223;

    // 0x141082d73: add rcx, rax
    rcx = t224;

    // 0x141082d7d: pop rbp
    rbp = v2057;

    // 0x1403be911: mov rsp, r12
    rsp = v13504;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12733;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12746;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12759;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11865;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12783;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12796;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13073;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13745;

    // 0x14014ff7b: mov rax, rcx
    rax = v13739;

    // 0x14014ff88: mov r10, rsi
    r10 = v13873;

    // 0x14014ff8b: imul r10, r8
    r10 = t225;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13881;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t226;

    // 0x14014ff96: mov rcx, r10
    rcx = v13881;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t227;

    // 0x14014ff9d: shr rbx, cl
    rbx = t228;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13795;

    // 0x14014ffa3: xor rbx, r10
    rbx = t229;

    // 0x14014ffa6: imul rbx, r8
    rbx = t230;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t231;

    // 0x14014ffb1: or rax, r9
    rax = v13769;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t232;

    // 0x14014ffc9: neg rcx
    rcx = t233;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t234;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t235;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t236;

    // 0x14014fff8: imul rdx, rbx
    rdx = t237;

    // 0x140150003: sub r9, rdx
    r9 = t238;

    // 0x140150006: mov rdx, rax
    rdx = v13937;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t239;
    *(uint8_t*)0x7fff001fee4e = t240;
    *(uint8_t*)0x7fff001fee4d = t241;
    *(uint8_t*)0x7fff001fee4c = t242;
    *(uint8_t*)0x7fff001fee4b = t243;
    *(uint8_t*)0x7fff001fee4a = t244;
    *(uint8_t*)0x7fff001fee49 = t245;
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
    *(uint8_t*)0x7fff001fee77 = t246;
    *(uint8_t*)0x7fff001fee76 = t247;
    *(uint8_t*)0x7fff001fee75 = t248;
    *(uint8_t*)0x7fff001fee74 = t249;
    *(uint8_t*)0x7fff001fee73 = t250;
    *(uint8_t*)0x7fff001fee72 = t251;
    *(uint8_t*)0x7fff001fee71 = t252;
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
    *(uint8_t*)0x7fff001fee97 = t253;
    *(uint8_t*)0x7fff001fee96 = t254;
    *(uint8_t*)0x7fff001fee95 = t255;
    *(uint8_t*)0x7fff001fee94 = t256;
    *(uint8_t*)0x7fff001fee93 = t257;
    *(uint8_t*)0x7fff001fee92 = t258;
    *(uint8_t*)0x7fff001fee91 = t259;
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
    *(uint8_t*)0x7fff001feecf = t260;
    *(uint8_t*)0x7fff001feece = t261;
    *(uint8_t*)0x7fff001feecd = t262;
    *(uint8_t*)0x7fff001feecc = t263;
    *(uint8_t*)0x7fff001feecb = t264;
    *(uint8_t*)0x7fff001feeca = t265;
    *(uint8_t*)0x7fff001feec9 = t266;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t267;
    *(uint8_t*)0x7fff001fee26 = t268;
    *(uint8_t*)0x7fff001fee25 = t269;
    *(uint8_t*)0x7fff001fee24 = t270;
    *(uint8_t*)0x7fff001fee23 = t271;
    *(uint8_t*)0x7fff001fee22 = t272;
    *(uint8_t*)0x7fff001fee21 = t273;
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
    *(uint8_t*)0x7fff001fef2f = t274;
    *(uint8_t*)0x7fff001fef2e = t275;
    *(uint8_t*)0x7fff001fef2d = t276;
    *(uint8_t*)0x7fff001fef2c = t277;
    *(uint8_t*)0x7fff001fef2b = t278;
    *(uint8_t*)0x7fff001fef2a = t279;
    *(uint8_t*)0x7fff001fef29 = t280;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t281;
    *(uint8_t*)0x7fff001fef3e = t282;
    *(uint8_t*)0x7fff001fef3d = t283;
    *(uint8_t*)0x7fff001fef3c = t284;
    *(uint8_t*)0x7fff001fef3b = t285;
    *(uint8_t*)0x7fff001fef3a = t286;
    *(uint8_t*)0x7fff001fef39 = t287;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t288;
    *(uint8_t*)0x7fff001fef46 = t289;
    *(uint8_t*)0x7fff001fef45 = t290;
    *(uint8_t*)0x7fff001fef44 = t291;
    *(uint8_t*)0x7fff001fef43 = t292;
    *(uint8_t*)0x7fff001fef42 = t293;
    *(uint8_t*)0x7fff001fef41 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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
    *(uint8_t*)0x7fff001fef97 = t302;
    *(uint8_t*)0x7fff001fef96 = t303;
    *(uint8_t*)0x7fff001fef95 = t304;
    *(uint8_t*)0x7fff001fef94 = t305;
    *(uint8_t*)0x7fff001fef93 = t306;
    *(uint8_t*)0x7fff001fef92 = t307;
    *(uint8_t*)0x7fff001fef91 = t308;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t309;
    *(uint8_t*)0x7fff001fef9e = t310;
    *(uint8_t*)0x7fff001fef9d = t311;
    *(uint8_t*)0x7fff001fef9c = t312;
    *(uint8_t*)0x7fff001fef9b = t313;
    *(uint8_t*)0x7fff001fef9a = t314;
    *(uint8_t*)0x7fff001fef99 = t315;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t316;
    *(uint8_t*)0x7fff001fefb6 = t317;
    *(uint8_t*)0x7fff001fefb5 = t318;
    *(uint8_t*)0x7fff001fefb4 = t319;
    *(uint8_t*)0x7fff001fefb3 = t320;
    *(uint8_t*)0x7fff001fefb2 = t321;
    *(uint8_t*)0x7fff001fefb1 = t322;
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

    // 0x140391edd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140042d6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140042d7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141080dd5: push rbp
    *(uint8_t*)0x7fff001fee37 = t295;
    *(uint8_t*)0x7fff001fee36 = t296;
    *(uint8_t*)0x7fff001fee35 = t297;
    *(uint8_t*)0x7fff001fee34 = t298;
    *(uint8_t*)0x7fff001fee33 = t299;
    *(uint8_t*)0x7fff001fee32 = t300;
    *(uint8_t*)0x7fff001fee31 = t301;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141080de0: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141080def: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2803;

    // 0x141080e1d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf84a5b6385e76b4b;

    // 0x141080e20: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141080e30: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf84a5b6385e76b4c;

    // 0x141080e3a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2860;

    // 0x141080e45: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2816;

    // 0x141080e78: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe34925848e0db8ea;

    // 0x141080e7f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x141080eb5: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3005;

    // 0x141080fb5: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141080fbc: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x8b;
    *(uint8_t*)0x7fff001fed06 = 0xcb;
    *(uint8_t*)0x7fff001fed05 = 0xda;
    *(uint8_t*)0x7fff001fed04 = 0x21;
    *(uint8_t*)0x7fff001fed03 = 0x61;
    *(uint8_t*)0x7fff001fed02 = 0x59;
    *(uint8_t*)0x7fff001fed01 = 0x3f;
    *(uint64_t*)0x7fff001fed00 = v3306;

    // 0x141080fc8: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t323;
    *(uint8_t*)0x7fff001fed56 = t324;
    *(uint8_t*)0x7fff001fed55 = t325;
    *(uint8_t*)0x7fff001fed54 = t326;
    *(uint8_t*)0x7fff001fed53 = t327;
    *(uint8_t*)0x7fff001fed52 = t328;
    *(uint8_t*)0x7fff001fed51 = t329;
    *(uint64_t*)0x7fff001fed50 = v3319;

    // 0x141080fd4: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t330;
    *(uint8_t*)0x7fff001fed4e = t331;
    *(uint8_t*)0x7fff001fed4d = t332;
    *(uint8_t*)0x7fff001fed4c = t333;
    *(uint8_t*)0x7fff001fed4b = t334;
    *(uint8_t*)0x7fff001fed4a = t335;
    *(uint8_t*)0x7fff001fed49 = t336;
    *(uint64_t*)0x7fff001fed48 = v3332;

    // 0x141080fe0: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t337;
    *(uint8_t*)0x7fff001fedf6 = t338;
    *(uint8_t*)0x7fff001fedf5 = t339;
    *(uint8_t*)0x7fff001fedf4 = t340;
    *(uint8_t*)0x7fff001fedf3 = t341;
    *(uint8_t*)0x7fff001fedf2 = t342;
    *(uint8_t*)0x7fff001fedf1 = t343;
    *(uint64_t*)0x7fff001fedf0 = v3345;

    // 0x141080fec: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t344;
    *(uint8_t*)0x7fff001fed66 = t345;
    *(uint8_t*)0x7fff001fed65 = t346;
    *(uint8_t*)0x7fff001fed64 = t347;
    *(uint8_t*)0x7fff001fed63 = t348;
    *(uint8_t*)0x7fff001fed62 = t349;
    *(uint8_t*)0x7fff001fed61 = t350;
    *(uint64_t*)0x7fff001fed60 = v3358;

    // 0x141080ffb: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t351;
    *(uint8_t*)0x7fff001fecee = t352;
    *(uint8_t*)0x7fff001feced = t353;
    *(uint8_t*)0x7fff001fecec = t354;
    *(uint8_t*)0x7fff001feceb = t355;
    *(uint8_t*)0x7fff001fecea = t356;
    *(uint8_t*)0x7fff001fece9 = t357;
    *(uint64_t*)0x7fff001fece8 = v3371;

    // 0x14108100a: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t358;
    *(uint8_t*)0x7fff001fedfe = t359;
    *(uint8_t*)0x7fff001fedfd = t360;
    *(uint8_t*)0x7fff001fedfc = t361;
    *(uint8_t*)0x7fff001fedfb = t362;
    *(uint8_t*)0x7fff001fedfa = t363;
    *(uint8_t*)0x7fff001fedf9 = t364;
    *(uint64_t*)0x7fff001fedf8 = v3384;

    // 0x141081016: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t365;
    *(uint8_t*)0x7fff001fed16 = t366;
    *(uint8_t*)0x7fff001fed15 = t367;
    *(uint8_t*)0x7fff001fed14 = t368;
    *(uint8_t*)0x7fff001fed13 = t369;
    *(uint8_t*)0x7fff001fed12 = t370;
    *(uint8_t*)0x7fff001fed11 = t371;
    *(uint64_t*)0x7fff001fed10 = v3397;

    // 0x141081025: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t372;
    *(uint8_t*)0x7fff001fed3e = t373;
    *(uint8_t*)0x7fff001fed3d = t374;
    *(uint8_t*)0x7fff001fed3c = t375;
    *(uint8_t*)0x7fff001fed3b = t376;
    *(uint8_t*)0x7fff001fed3a = t377;
    *(uint8_t*)0x7fff001fed39 = t378;
    *(uint64_t*)0x7fff001fed38 = v3410;

    // 0x14108103a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3425;

    // 0x141081064: mov word ptr [rdi + r15], dx
    *(uint16_t*)0x7fff001fed98 = 0x97ff;

    // 0x141081183: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0xae;
    *(uint8_t*)0x7fff001feda6 = 0xc4;
    *(uint8_t*)0x7fff001feda5 = 0x62;
    *(uint8_t*)0x7fff001feda4 = 0xab;
    *(uint8_t*)0x7fff001feda3 = 0x6e;
    *(uint8_t*)0x7fff001feda2 = 0x9a;
    *(uint8_t*)0x7fff001feda1 = 0x48;
    *(uint64_t*)0x7fff001feda0 = v3560;

    // 0x1410811de: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3885;

    // 0x141081250: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3908;

    // 0x141081286: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v3995;

    // 0x1410812db: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3846;

    // 0x1410812f3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141081306: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4127;

    // 0x14108131d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4262;

    // 0x14108134b: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4237;

    // 0x14108145c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4345;

    // 0x141081465: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x977f;

    // 0x141081475: cmp edi, esi
    *(bytes<0>*)<sym> = 0xf000977f;

    // 0x141081483: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4694;

    // 0x1410814a0: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x3f;

    // 0x1410814b1: mov dword ptr [rbp - 0x28], esi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1410814c9: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4805;

    // 0x1410814db: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4835;

    // 0x141081546: cmp si, r9w
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x14108154f: cmp di, r9w
    *(bytes<0>*)<sym> = 0xffee;

    // 0x141081576: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108158d: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108159a: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410815e4: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x7014ba;

    // 0x141081608: mov dword ptr [rbp - 0x80], r14d
    *(uint32_t*)0x7fff001fedb0 = 0xed714ba;

    // 0x14108161f: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x213a9881;

    // 0x14108162e: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5382;

    // 0x14108163b: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfffffcba;

    // 0x141081667: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x753;

    // 0x14108167c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffffff53;

    // 0x1410816b7: cmp dword ptr [rbp - 0xc8], edx
    *(bytes<0>*)<sym> = 0xf1990000;

    // 0x1410816c0: cmp r15d, edx
    *(bytes<0>*)<sym> = 0xf2638000;

    // 0x1410816fc: cmp si, dx
    *(bytes<0>*)<sym> = 0xff7f;

    // 0x14108170c: cmp esi, 0x180
    *(bytes<0>*)<sym> = 0x5d3;

    // 0x141081737: cmp r15w, si
    *(bytes<0>*)<sym> = 0xfa2d;

    // 0x141081752: cmp ax, dx
    *(bytes<0>*)<sym> = 0xfefe;

    // 0x141081773: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x47e;

    // 0x14108178f: cmp cx, si
    *(bytes<0>*)<sym> = 0xfc7e;

    // 0x141081800: cmp di, ax
    *(bytes<0>*)<sym> = 0x4;

    // 0x14108180e: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141081822: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141081829: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410818b0: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x1cd;

    // 0x1410818fd: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfad20000;

    // 0x141081904: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xf6be8000;

    // 0x14108190f: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x3a8;

    // 0x141081978: cmp dword ptr [rbp - 0x50], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108199e: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410819a4: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141081a06: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0xf8;

    // 0x141081a10: cmp sil, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141081a39: cmp bl, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x141081a41: cmp bl, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x141081a6b: cmp bl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141081a72: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141081aab: cmp si, cx
    *(bytes<0>*)<sym> = 0x1;

    // 0x141081abc: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141081c11: mov dword ptr [r13 + rcx], edx
    *(uint8_t*)0x7fff001fed9b = 0x61;
    *(uint8_t*)0x7fff001fed9a = 0xf2;
    *(uint8_t*)0x7fff001fed99 = 0xb8;
    *(uint8_t*)0x7fff001fed98 = 0x62;
    *(uint32_t*)0x7fff001fed98 = 0x61f2b862;

    // 0x141081c2c: cmp r9, rcx
    *(bytes<0>*)<sym> = t379;

    // 0x141081c5e: and r10d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x141081c64: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t381;
    *(uint8_t*)0x7fff001fed8e = t382;
    *(uint8_t*)0x7fff001fed8d = t383;
    *(uint8_t*)0x7fff001fed8c = t384;
    *(uint8_t*)0x7fff001fed8b = t385;
    *(uint8_t*)0x7fff001fed8a = t386;
    *(uint8_t*)0x7fff001fed89 = t387;
    *(uint64_t*)0x7fff001fed88 = v7786;

    // 0x141081d3d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8037;

    // 0x141081d51: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t388;
    *(uint8_t*)0x7fff001fed7e = t389;
    *(uint8_t*)0x7fff001fed7d = t390;
    *(uint8_t*)0x7fff001fed7c = t391;
    *(uint8_t*)0x7fff001fed7b = t392;
    *(uint8_t*)0x7fff001fed7a = t393;
    *(uint8_t*)0x7fff001fed79 = t394;
    *(uint64_t*)0x7fff001fed78 = v8027;

    // 0x141081d5f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8078;

    // 0x141081da5: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8157;

    // 0x141081db3: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t395;
    *(uint8_t*)0x7fff001fed6e = t396;
    *(uint8_t*)0x7fff001fed6d = t397;
    *(uint8_t*)0x7fff001fed6c = t398;
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint64_t*)0x7fff001fed68 = v8188;

    // 0x141081e30: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8332;

    // 0x141081e50: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8374;

    // 0x141081e6d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x168143d2b5ad9b8a;

    // 0x141081eae: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3642760662c63e22;

    // 0x141081ec5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0xb8;
    *(uint64_t*)0x7fff001feda8 = v8220;

    // 0x141081efa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4b5b1a5f508fd864;

    // 0x141081f04: mov dword ptr [rbp - 0x10c], edi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x141081f0c: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v8597;

    // 0x141081f3f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v8666;

    // 0x141081f43: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8393;

    // 0x141081f54: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t402;
    *(uint8_t*)0x7fff001fedb6 = t403;
    *(uint8_t*)0x7fff001fedb5 = t404;
    *(uint8_t*)0x7fff001fedb4 = t405;
    *(uint8_t*)0x7fff001fedb3 = t406;
    *(uint8_t*)0x7fff001fedb2 = t407;
    *(uint8_t*)0x7fff001fedb1 = t408;
    *(uint64_t*)0x7fff001fedb0 = v8695;

    // 0x141081f77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8737;

    // 0x141081f8b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8783;

    // 0x141081f94: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8805;

    // 0x141081fd6: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xab;
    *(uint8_t*)0x7fff001fed96 = 0xbb;
    *(uint8_t*)0x7fff001fed95 = 0xad;
    *(uint8_t*)0x7fff001fed94 = 0xe7;
    *(uint8_t*)0x7fff001fed93 = 0xc3;
    *(uint8_t*)0x7fff001fed92 = 0x15;
    *(uint8_t*)0x7fff001fed91 = 0xa;
    *(uint64_t*)0x7fff001fed90 = v8894;

    // 0x1410820f8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x30d23b206eeedb0f;

    // 0x141082136: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xd2;
    *(uint8_t*)0x7fff001fed76 = 0x6f;
    *(uint8_t*)0x7fff001fed75 = 0xbf;
    *(uint8_t*)0x7fff001fed74 = 0x84;
    *(uint8_t*)0x7fff001fed73 = 0xef;
    *(uint8_t*)0x7fff001fed72 = 0x2b;
    *(uint8_t*)0x7fff001fed71 = 0xbb;
    *(uint64_t*)0x7fff001fed70 = v9317;

    // 0x141082179: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x57;
    *(uint8_t*)0x7fff001fedb6 = 0x77;
    *(uint8_t*)0x7fff001fedb5 = 0x5b;
    *(uint8_t*)0x7fff001fedb4 = 0xcf;
    *(uint8_t*)0x7fff001fedb3 = 0x86;
    *(uint8_t*)0x7fff001fedb2 = 0x2a;
    *(uint8_t*)0x7fff001fedb1 = 0x14;
    *(uint64_t*)0x7fff001fedb0 = v9408;

    // 0x1410821a1: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9299;

    // 0x1410821f8: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9160;

    // 0x141082206: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9620;

    // 0x14108220d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t409;
    *(uint8_t*)0x7fff001fedee = t410;
    *(uint8_t*)0x7fff001feded = t411;
    *(uint8_t*)0x7fff001fedec = t412;
    *(uint8_t*)0x7fff001fedeb = t413;
    *(uint8_t*)0x7fff001fedea = t414;
    *(uint8_t*)0x7fff001fede9 = t415;
    *(uint64_t*)0x7fff001fede8 = v9644;

    // 0x141082268: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9760;

    // 0x14108228c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9817;

    // 0x14108229a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9841;

    // 0x1410822a8: mov eax, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x1410822b1: and eax, edi
    *(bytes<0>*)<sym> = t417;

    // 0x1410822b3: add eax, eax
    *(bytes<0>*)<sym> = t418;

    // 0x1410822b5: lea r9d, [rcx + rdi]
    *(bytes<0>*)<sym> = t419;

    // 0x1410822bf: sub r9d, eax
    *(bytes<0>*)<sym> = t420;

    // 0x1410822d0: and eax, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x1410822d7: mov esi, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x1410822da: and esi, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x1410822dc: and ebx, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x1410822de: and r9d, ecx
    *(bytes<0>*)<sym> = t425;

    // 0x1410822e8: mov r12d, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x1410822eb: and r12d, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1410822f5: add r10d, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x1410822fa: cmp esi, ebx
    *(bytes<0>*)<sym> = t429;

    // 0x141082301: cmp r9d, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x141082308: add r10d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x14108230e: sub r10d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x141082311: sub r10d, esi
    *(bytes<0>*)<sym> = t433;

    // 0x14108232c: and r14d, edi
    *(bytes<0>*)<sym> = t434;

    // 0x14108232f: and ebx, ecx
    *(bytes<0>*)<sym> = t435;

    // 0x141082331: and r11d, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x14108233f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x141082346: add r8d, edx
    *(bytes<0>*)<sym> = t438;

    // 0x141082349: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t439;

    // 0x14108235a: cmp r11d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x141082360: add eax, esi
    *(bytes<0>*)<sym> = t441;

    // 0x141082362: neg eax
    *(bytes<0>*)<sym> = t442;

    // 0x141082364: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = t443;

    // 0x14108237e: movzx eax, r10b
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x141082396: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t446;
    *(uint8_t*)0x7fff001fed66 = t447;
    *(uint8_t*)0x7fff001fed65 = t448;
    *(uint8_t*)0x7fff001fed64 = t449;
    *(uint8_t*)0x7fff001fed63 = t450;
    *(uint8_t*)0x7fff001fed62 = t451;
    *(uint8_t*)0x7fff001fed61 = t452;
    *(uint64_t*)0x7fff001fed60 = v10275;

    // 0x1410823dd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v10356;

    // 0x1410823f2: or esi, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x1410823f5: lea eax, [r12 + r8]
    *(bytes<0>*)<sym> = t460;

    // 0x1410823fe: mov r10d, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x141082401: and r10d, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x141082404: and r11d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x141082413: mov ebx, esi
    *(bytes<0>*)<sym> = t463;

    // 0x141082415: and ebx, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x14108241e: lea r15d, [r9 + rsi]
    *(bytes<0>*)<sym> = t463;

    // 0x141082422: or esi, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x141082428: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082432: cmp eax, r11d
    *(bytes<0>*)<sym> = t465;

    // 0x14108243f: and r14d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x141082445: sub r15d, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x141082448: and ecx, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x141082463: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108246c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108247d: cmp ecx, r14d
    *(bytes<0>*)<sym> = t469;

    // 0x141082483: add esi, r10d
    *(bytes<0>*)<sym> = t470;

    // 0x141082486: neg esi
    *(bytes<0>*)<sym> = t471;

    // 0x141082488: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t472;

    // 0x1410824a9: movzx ecx, sil
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x141082542: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108254c: cmp r9, r10
    *(bytes<0>*)<sym> = v10863;

    // 0x14108257c: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v10978;

    // 0x1410825be: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xffffff9f1146b6a7;

    // 0x1410826b4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x216916629a018d09;

    // 0x1410826e2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v11440;

    // 0x14108285f: test rcx, rcx
    *(bytes<0>*)<sym> = v11926;

    // 0x14108286c: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffff479e;

    // 0x14108288b: test ecx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14108291a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12227;

    // 0x141082944: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t482;
    *(uint8_t*)0x7fff001fee1e = t483;
    *(uint8_t*)0x7fff001fee1d = t484;
    *(uint8_t*)0x7fff001fee1c = t485;
    *(uint8_t*)0x7fff001fee1b = t486;
    *(uint8_t*)0x7fff001fee1a = t487;
    *(uint8_t*)0x7fff001fee19 = t488;
    *(uint64_t*)0x7fff001fee18 = v12273;

    // 0x14108295d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12308;

    // 0x14108296b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t489;
    *(uint8_t*)0x7fff001fed3e = t490;
    *(uint8_t*)0x7fff001fed3d = t491;
    *(uint8_t*)0x7fff001fed3c = t492;
    *(uint8_t*)0x7fff001fed3b = t493;
    *(uint8_t*)0x7fff001fed3a = t494;
    *(uint8_t*)0x7fff001fed39 = t495;
    *(uint64_t*)0x7fff001fed38 = v12329;

    // 0x1410829ae: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xb862;

    // 0x1410829bd: cmp eax, edx
    *(bytes<0>*)<sym> = 0x20a862;

    // 0x1410829d4: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410829db: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x141082a41: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12590;

    // 0x141082a55: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xfc5007a5;

    // 0x141082a71: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfd7fca2b;

    // 0x141082a7f: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t496;
    *(uint8_t*)0x7fff001fee46 = t497;
    *(uint8_t*)0x7fff001fee45 = t498;
    *(uint8_t*)0x7fff001fee44 = t499;
    *(uint8_t*)0x7fff001fee43 = t500;
    *(uint8_t*)0x7fff001fee42 = t501;
    *(uint8_t*)0x7fff001fee41 = t502;
    *(uint64_t*)0x7fff001fee40 = v12720;

    // 0x141082a89: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12733;

    // 0x141082a94: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t503;
    *(uint8_t*)0x7fff001fee76 = t504;
    *(uint8_t*)0x7fff001fee75 = t505;
    *(uint8_t*)0x7fff001fee74 = t506;
    *(uint8_t*)0x7fff001fee73 = t507;
    *(uint8_t*)0x7fff001fee72 = t508;
    *(uint8_t*)0x7fff001fee71 = t509;
    *(uint64_t*)0x7fff001fee70 = v12746;

    // 0x141082a9c: mov qword ptr [r8 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t510;
    *(uint8_t*)0x7fff001fee96 = t511;
    *(uint8_t*)0x7fff001fee95 = t512;
    *(uint8_t*)0x7fff001fee94 = t513;
    *(uint8_t*)0x7fff001fee93 = t514;
    *(uint8_t*)0x7fff001fee92 = t515;
    *(uint8_t*)0x7fff001fee91 = t516;
    *(uint64_t*)0x7fff001fee90 = v12759;

    // 0x141082aa0: mov qword ptr [r8 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v11865;

    // 0x141082aae: mov qword ptr [r8 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12783;

    // 0x141082ab9: mov qword ptr [r8 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t524;
    *(uint8_t*)0x7fff001fef46 = t525;
    *(uint8_t*)0x7fff001fef45 = t526;
    *(uint8_t*)0x7fff001fef44 = t527;
    *(uint8_t*)0x7fff001fef43 = t528;
    *(uint8_t*)0x7fff001fef42 = t529;
    *(uint8_t*)0x7fff001fef41 = t530;
    *(uint64_t*)0x7fff001fef40 = v12796;

    // 0x141082ac7: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x28035d5;

    // 0x141082b73: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13073;

    // 0x141082ba0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v13114;

    // 0x141082c02: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13205;

    // 0x141082cdc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v13496;

    // 0x1403be914: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1403be919;

    // 0x1403be921: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1403be925;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v13751;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v13759;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v13791;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v13789;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;
```
