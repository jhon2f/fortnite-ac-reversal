# Devirtualized pseudocode — chain bdll_180406665

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406665` |
| seed | `0x431ec06b3c973dcd` |
| insns_emulated | `4000` |
| expected_insns | `1207` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180903f2d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3577 |
| raw mem_writes | 3056 |
| stmts after lifting | 6633 |
| constant-only writes before fold | 4466 |
| constant-only writes after fold  | 4466 |
| byte-stores coalesced | 331 |
| stmts killed by DCE | 3386 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x9ff3edcadbf3ef7b
   rdx = 0xdff3edcedbffffff
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feaa0
   rip = 0x180903f30
```

## CSE common sub-expressions

```
    t1 = (v3028 ^ v3002)
    t2 = -(v7454)
    t3 = (v7450 - v7454)
    t4 = (v7682 - v7572)
    t5 = (v7698 - v7572)
    t6 = (v7690 - v7714)
    t7 = (v7714 + v7572)
    t8 = (v7562 - v7726)
    t9 = (v7734 + v7726)
   t10 = (v7742 - v7760)
   t11 = (v7750 + v7760)
   t12 = (v7852 - v7850)
   t13 = (v7868 ^ v3002)
   t14 = (v7870 - v7850)
   t15 = (v7877 - v7864)
   t16 = (v7854 - v7864)
   t17 = (v7864 + v7850)
   t18 = (v7901 + v7911)
   t19 = (v7893 - v7911)
   t20 = (v7885 - v7911)
   t21 = (v7915 + v7939)
   t22 = (v7931 - v7939)
   t23 = (v8221 - v8171)
   t24 = (v8169 - v8171)
   t25 = (v8272 - v8268)
   t26 = (v8248 - v8171)
   t27 = (v8288 - v8268)
   t28 = (v8280 - v8306)
   t29 = (v8306 + v8268)
   t30 = (v8256 - v8318)
   t31 = (v8326 + v8318)
   t32 = (v8334 - v8350)
   t33 = (v8342 + v8350)
   t34 = -(v8617)
   t35 = (v8841 - v8843)
   t36 = (v8853 + v8843)
   t37 = zext<?>(v10821)
   t38 = zext<?>(v10824)
   t39 = (v10832 >> 0x17)
   t40 = concat(0x0, ((v10852 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v10860)
   t42 = (v10869 << 0x17)
   t43 = (v10825 | v10871)
   t44 = (v10885 >> 0x2e)
   t45 = concat(0x0, ((v10906 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v10910)
   t47 = zext<?>(v10918)
   t48 = (v10927 & v10878)
   t49 = (v10919 << 0x2e)
   t50 = (v10929 | v10936)
   t51 = (v10961 - v10943)
   t52 = (v10959 - v9271)
   t53 = (v11146 - v11148)
   t54 = (v11150 + v10632)
   t55 = (v11168 + v11166)
   t56 = (v12181 ^ v12177)
   t57 = (v12183 * v12177)
   t58 = (v12194 >> 0x3c)
   t59 = (v12203 >> 0x20)
   t60 = (v12205 >> (zext<64>(extract<7:0>(v12196)) & 0x3f))
   t61 = (v12212 ^ v12190)
   t62 = (v12233 * v12177)
   t63 = (v12246 ^ v12244)
   t64 = (v12250 * v12244)
   t65 = (v12261 >> 0x3c)
   t66 = (v12270 >> 0x20)
   t67 = (v12272 >> (zext<64>(extract<7:0>(v12263)) & 0x3f))
   t68 = (v12279 ^ v12257)
   t69 = (v12286 * v12244)
   t70 = (v12293 ^ v12240)
   t71 = (v12360 ^ v12358)
   t72 = (v12364 * v12358)
   t73 = (v12375 >> 0x3c)
   t74 = (v12384 >> 0x20)
   t75 = (v12386 >> (zext<64>(extract<7:0>(v12377)) & 0x3f))
   t76 = (v12393 ^ v12371)
   t77 = (v12400 * v12358)
   t78 = (v12407 ^ v12240)
   t79 = concat(extract<63:8>(v12248), ((v12426 == 1) ? 0x1 : 0x0))
   t80 = (v12436 ^ v12434)
   t81 = (v12440 * v12434)
   t82 = (v12451 >> 0x3c)
   t83 = (v12460 >> 0x20)
   t84 = (v12462 >> (zext<64>(extract<7:0>(v12453)) & 0x3f))
   t85 = (v12469 ^ v12447)
   t86 = (v12476 * v12434)
   t87 = (v12483 ^ v12240)
   t88 = concat(extract<63:8>(v12362), ((v12502 == 1) ? 0x1 : 0x0))
   t89 = (v12512 ^ v12510)
   t90 = (v12514 * v12510)
   t91 = (v12525 >> 0x3c)
   t92 = (v12534 >> 0x20)
   t93 = (v12536 >> (zext<64>(extract<7:0>(v12527)) & 0x3f))
   t94 = (v12543 ^ v12521)
   t95 = (v12550 * v12510)
   t96 = (v12557 ^ v12240)
   t97 = (v12661 + v12600)
   t98 = zext<?>(v12735)
   t99 = concat(extract<63:8>(v12736), (((v12426 == 1) ? 0x1 : 0x0) & ((v12352 == 1) ? 0x1 : 0x0)))
  t100 = concat(extract<63:8>(v12736), ((((v12426 == 1) ? 0x1 : 0x0) & ((v12352 == 1) ? 0x1 : 0x0)) & ((v12502 == 1) ? 0x1 : 0x0)))
  t101 = zext<?>(v12753)
  t102 = (v13239 - v13241)
  t103 = (v13323 + v13241)
  t104 = (v13392 - v13382)
  t105 = (v13408 - v13382)
  t106 = (v13433 + v13425)
  t107 = (v13363 - v13451)
  t108 = (v13510 - v13512)
  t109 = (v13522 + v13512)
  t110 = (v13545 - v13547)
  t111 = (v13557 + v13547)
  t112 = (v13584 - v13588)
  t113 = (v13582 - v13588)
  t114 = concat(0x0, ((v12352 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((v12352 == 1) ? 0x1 : 0x0) & ((v12502 == 1) ? 0x1 : 0x0)))
  t116 = concat(0x0, ((((v12352 == 1) ? 0x1 : 0x0) & ((v12502 == 1) ? 0x1 : 0x0)) & ((v12426 == 1) ? 0x1 : 0x0)))
  t117 = zext<?>(v13807)
  t118 = (v14072 + v12561)
  t119 = (v14939 >> 0x25)
  t120 = (0x8 + v14444)
  t121 = (v14961 & v14948)
  t122 = zext<?>(v14978)
  t123 = (v14979 << 0x25)
  t124 = (v14987 | v14963)
  t125 = (v14505 - v14994)
  t126 = (v15050 & v15048)
  t127 = (v14948 & v15048)
  t128 = (v15066 >> 0x22)
  t129 = zext<?>(v15083)
  t130 = (v15084 << 0x22)
  t131 = (v15092 | v15059)
  t132 = (v15099 - v14994)
  t133 = (v14994 + v15011)
  t134 = (v15106 - v15011)
  t135 = (v15001 - v15011)
  t136 = (v16630 ^ v16626)
  t137 = (v16632 * v16626)
  t138 = (v16643 >> 0x3c)
  t139 = (v16652 >> 0x20)
  t140 = (v16654 >> (zext<64>(extract<7:0>(v16645)) & 0x3f))
  t141 = (v16661 ^ v16639)
  t142 = (v16676 * v16626)
  t143 = (v16689 ^ v16687)
  t144 = (v16691 * v16687)
  t145 = (v16702 >> 0x3c)
  t146 = (v16711 >> 0x20)
  t147 = (v16713 >> (zext<64>(extract<7:0>(v16704)) & 0x3f))
  t148 = (v16720 ^ v16698)
  t149 = (v16727 * v16687)
  t150 = (v16683 ^ v16734)
  t151 = (v16781 ^ v16774)
  t152 = (v16813 ^ v16811)
  t153 = (v16815 * v16811)
  t154 = (v16826 >> 0x3c)
  t155 = (v16835 >> 0x20)
  t156 = (v16837 >> (zext<64>(extract<7:0>(v16828)) & 0x3f))
  t157 = (v16844 ^ v16822)
  t158 = (v16874 * v16811)
  t159 = (v16881 ^ v16734)
  t160 = (v16892 ^ v16885)
  t161 = (v16918 ^ v16916)
  t162 = (v16920 * v16916)
  t163 = (v16931 >> 0x3c)
  t164 = (v16940 >> 0x20)
  t165 = (v16942 >> (zext<64>(extract<7:0>(v16933)) & 0x3f))
  t166 = (v16949 ^ v16927)
  t167 = (v16979 * v16916)
  t168 = (v16986 ^ v16734)
  t169 = (v16997 ^ v16990)
  t170 = concat(0x7ffcec78d70328, ((v17004 == 1) ? 0x1 : 0x0))
  t171 = (v17025 ^ v17023)
  t172 = (v17027 * v17023)
  t173 = (v17038 >> 0x3c)
  t174 = (v17047 >> 0x20)
  t175 = (v17049 >> (zext<64>(extract<7:0>(v17040)) & 0x3f))
  t176 = (v17056 ^ v17034)
  t177 = (v17080 * v17023)
  t178 = (v17087 ^ v16734)
  t179 = (v17109 - v16668)
  t180 = (v17129 ^ v17127)
  t181 = (v17131 * v17127)
  t182 = (v17142 >> 0x3c)
  t183 = (v17151 >> 0x20)
  t184 = (v17153 >> (zext<64>(extract<7:0>(v17144)) & 0x3f))
  t185 = (v17167 + v17119)
  t186 = (v17160 ^ v17138)
  t187 = (v17177 * v17127)
  t188 = (v17190 ^ v17188)
  t189 = (v17192 * v17188)
  t190 = (v17203 >> 0x3c)
  t191 = (v17212 >> 0x20)
  t192 = (v17214 >> (zext<64>(extract<7:0>(v17205)) & 0x3f))
  t193 = (v17221 ^ v17199)
  t194 = (v17228 * v17188)
  t195 = concat(extract<63:8>(v17205), ((v16899 == 1) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v17205), (((v16899 == 1) ? 0x1 : 0x0) & ((v16788 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v17205), ((((v16899 == 1) ? 0x1 : 0x0) & ((v16788 == 1) ? 0x1 : 0x0)) & ((v17004 == 1) ? 0x1 : 0x0)))
  t198 = zext<?>(v17256)
  t199 = (v17184 ^ v17235)
  t200 = (v17352 ^ v17350)
  t201 = (v17354 * v17350)
  t202 = (v17365 >> 0x3c)
  t203 = (v17374 >> 0x20)
  t204 = (v17376 >> (zext<64>(extract<7:0>(v17367)) & 0x3f))
  t205 = (v17383 ^ v17361)
  t206 = (v17407 * v17350)
  t207 = (v17414 ^ v17235)
  t208 = concat(0x726ea74d3634ec, ((v17433 == 1) ? 0x1 : 0x0))
  t209 = (v17443 ^ v17441)
  t210 = (v17445 * v17441)
  t211 = (v17456 >> 0x3c)
  t212 = (v17465 >> 0x20)
  t213 = (v17467 >> (zext<64>(extract<7:0>(v17458)) & 0x3f))
  t214 = (v17474 ^ v17452)
  t215 = (v17496 * v17441)
  t216 = (v17503 ^ v17235)
  t217 = concat(0xc7488ac8a2262c, ((v17522 == 1) ? 0x1 : 0x0))
  t218 = (v17532 ^ v17530)
  t219 = (v17534 * v17530)
  t220 = (v17545 >> 0x3c)
  t221 = (v17554 >> 0x20)
  t222 = (v17556 >> (zext<64>(extract<7:0>(v17547)) & 0x3f))
  t223 = (v17563 ^ v17541)
  t224 = (v17570 * v17530)
  t225 = (v17577 ^ v17235)
  t226 = (v17588 - v16668)
  t227 = (v17622 + v17614)
  t228 = zext<?>(v17658)
  t229 = concat(extract<63:8>(v17659), (((v17433 == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)))
  t230 = concat(extract<63:8>(v17659), ((((v17433 == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)) & ((v17522 == 1) ? 0x1 : 0x0)))
  t231 = zext<?>(v17676)
  t232 = (v17720 | v16783)
  t233 = (v17729 - v16628)
  t234 = (v17722 | v16894)
  t235 = concat(0x7c428558eff13a, ((v17762 == 0) ? 0x1 : 0x0))
  t236 = concat(0x7c428558eff13a, (((v17762 == 0) ? 0x1 : 0x0) | 0x1))
  t237 = concat(0x7c428558eff13a, ((((v17762 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d))
  t238 = zext<?>(v17805)
  t239 = zext<?>(v17808)
  t240 = (v17823 * v17816)
  t241 = (v17825 + v16628)
  t242 = (v17961 - v17963)
  t243 = (v17965 + v17973)
  t244 = (v17975 - v18113)
  t245 = (v18185 - v18187)
  t246 = (v18189 * v17816)
  t247 = (v18197 + v18187)
  t248 = concat(extract<63:8>(v18187), ((v16788 == 1) ? 0x1 : 0x0))
  t249 = concat(extract<63:8>(v18187), (((v16788 == 1) ? 0x1 : 0x0) & ((v17004 == 1) ? 0x1 : 0x0)))
  t250 = concat(extract<63:8>(v18187), ((((v16788 == 1) ? 0x1 : 0x0) & ((v17004 == 1) ? 0x1 : 0x0)) & ((v16899 == 1) ? 0x1 : 0x0)))
  t251 = zext<?>(v18226)
  t252 = concat(0x0, ((v17433 == 1) ? 0x1 : 0x0))
  t253 = concat(0x0, (((v17433 == 1) ? 0x1 : 0x0) & ((v17522 == 1) ? 0x1 : 0x0)))
  t254 = concat(0x0, ((((v17433 == 1) ? 0x1 : 0x0) & ((v17522 == 1) ? 0x1 : 0x0)) & ((v17344 == 1) ? 0x1 : 0x0)))
  t255 = zext<?>(v18280)
  t256 = (v18779 - v18771)
  t257 = (v18789 + v18781)
  t258 = (v17581 - v18771)
  t259 = (v18853 + v18845)
  t260 = (v19696 ^ v8857)
  t261 = extract<63:56>(v2059)
  t262 = extract<55:48>(v2059)
  t263 = extract<47:40>(v2059)
  t264 = extract<39:32>(v2059)
  t265 = extract<31:24>(v2059)
  t266 = extract<23:16>(v2059)
  t267 = extract<15:8>(v2059)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2247)
  t318 = extract<55:48>(v2247)
  t319 = extract<47:40>(v2247)
  t320 = extract<39:32>(v2247)
  t321 = extract<31:24>(v2247)
  t322 = extract<23:16>(v2247)
  t323 = extract<15:8>(v2247)
  t324 = extract<63:56>(v2058)
  t325 = extract<55:48>(v2058)
  t326 = extract<47:40>(v2058)
  t327 = extract<39:32>(v2058)
  t328 = extract<31:24>(v2058)
  t329 = extract<23:16>(v2058)
  t330 = extract<15:8>(v2058)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2805)
  t346 = extract<55:48>(v2805)
  t347 = extract<47:40>(v2805)
  t348 = extract<39:32>(v2805)
  t349 = extract<31:24>(v2805)
  t350 = extract<23:16>(v2805)
  t351 = extract<15:8>(v2805)
  t352 = extract<63:56>(v2831)
  t353 = extract<55:48>(v2831)
  t354 = extract<47:40>(v2831)
  t355 = extract<39:32>(v2831)
  t356 = extract<31:24>(v2831)
  t357 = extract<23:16>(v2831)
  t358 = extract<15:8>(v2831)
  t359 = extract<63:56>(v2844)
  t360 = extract<55:48>(v2844)
  t361 = extract<47:40>(v2844)
  t362 = extract<39:32>(v2844)
  t363 = extract<31:24>(v2844)
  t364 = extract<23:16>(v2844)
  t365 = extract<15:8>(v2844)
  t366 = extract<63:56>(v2969)
  t367 = extract<55:48>(v2969)
  t368 = extract<47:40>(v2969)
  t369 = extract<39:32>(v2969)
  t370 = extract<31:24>(v2969)
  t371 = extract<23:16>(v2969)
  t372 = extract<15:8>(v2969)
  t373 = extract<63:56>(v3002)
  t374 = extract<55:48>(v3002)
  t375 = extract<47:40>(v3002)
  t376 = extract<39:32>(v3002)
  t377 = extract<31:24>(v3002)
  t378 = extract<23:16>(v3002)
  t379 = extract<15:8>(v3002)
  t380 = extract<63:56>(v3269)
  t381 = extract<55:48>(v3269)
  t382 = extract<47:40>(v3269)
  t383 = extract<39:32>(v3269)
  t384 = extract<31:24>(v3269)
  t385 = extract<23:16>(v3269)
  t386 = extract<15:8>(v3269)
  t387 = extract<63:56>(v7786)
  t388 = extract<55:48>(v7786)
  t389 = extract<47:40>(v7786)
  t390 = extract<39:32>(v7786)
  t391 = extract<31:24>(v7786)
  t392 = extract<23:16>(v7786)
  t393 = extract<15:8>(v7786)
  t394 = extract<63:56>(v7965)
  t395 = extract<55:48>(v7965)
  t396 = extract<47:40>(v7965)
  t397 = extract<39:32>(v7965)
  t398 = extract<31:24>(v7965)
  t399 = extract<23:16>(v7965)
  t400 = extract<15:8>(v7965)
  t401 = extract<63:56>(v8404)
  t402 = extract<55:48>(v8404)
  t403 = extract<47:40>(v8404)
  t404 = extract<39:32>(v8404)
  t405 = extract<31:24>(v8404)
  t406 = extract<23:16>(v8404)
  t407 = extract<15:8>(v8404)
  t408 = extract<63:56>(v8643)
  t409 = extract<55:48>(v8643)
  t410 = extract<47:40>(v8643)
  t411 = extract<39:32>(v8643)
  t412 = extract<31:24>(v8643)
  t413 = extract<23:16>(v8643)
  t414 = extract<15:8>(v8643)
  t415 = extract<63:56>(v8857)
  t416 = extract<55:48>(v8857)
  t417 = extract<47:40>(v8857)
  t418 = extract<39:32>(v8857)
  t419 = extract<31:24>(v8857)
  t420 = extract<23:16>(v8857)
  t421 = extract<15:8>(v8857)
  t422 = extract<63:56>(v9033)
  t423 = extract<55:48>(v9033)
  t424 = extract<47:40>(v9033)
  t425 = extract<39:32>(v9033)
  t426 = extract<31:24>(v9033)
  t427 = extract<23:16>(v9033)
  t428 = extract<15:8>(v9033)
  t429 = extract<63:56>(v9073)
  t430 = extract<55:48>(v9073)
  t431 = extract<47:40>(v9073)
  t432 = extract<39:32>(v9073)
  t433 = extract<31:24>(v9073)
  t434 = extract<23:16>(v9073)
  t435 = extract<15:8>(v9073)
  t436 = extract<63:56>(v9086)
  t437 = extract<55:48>(v9086)
  t438 = extract<47:40>(v9086)
  t439 = extract<39:32>(v9086)
  t440 = extract<31:24>(v9086)
  t441 = extract<23:16>(v9086)
  t442 = extract<15:8>(v9086)
  t443 = extract<63:56>(v9230)
  t444 = extract<55:48>(v9230)
  t445 = extract<47:40>(v9230)
  t446 = extract<39:32>(v9230)
  t447 = extract<31:24>(v9230)
  t448 = extract<23:16>(v9230)
  t449 = extract<15:8>(v9230)
  t450 = extract<63:56>(v9245)
  t451 = extract<55:48>(v9245)
  t452 = extract<47:40>(v9245)
  t453 = extract<39:32>(v9245)
  t454 = extract<31:24>(v9245)
  t455 = extract<23:16>(v9245)
  t456 = extract<15:8>(v9245)
  t457 = extract<63:56>(v9258)
  t458 = extract<55:48>(v9258)
  t459 = extract<47:40>(v9258)
  t460 = extract<39:32>(v9258)
  t461 = extract<31:24>(v9258)
  t462 = extract<23:16>(v9258)
  t463 = extract<15:8>(v9258)
  t464 = extract<63:56>(v9271)
  t465 = extract<55:48>(v9271)
  t466 = extract<47:40>(v9271)
  t467 = extract<39:32>(v9271)
  t468 = extract<31:24>(v9271)
  t469 = extract<23:16>(v9271)
  t470 = extract<15:8>(v9271)
  t471 = extract<63:56>(v9284)
  t472 = extract<55:48>(v9284)
  t473 = extract<47:40>(v9284)
  t474 = extract<39:32>(v9284)
  t475 = extract<31:24>(v9284)
  t476 = extract<23:16>(v9284)
  t477 = extract<15:8>(v9284)
  t478 = extract<63:56>(v9297)
  t479 = extract<55:48>(v9297)
  t480 = extract<47:40>(v9297)
  t481 = extract<39:32>(v9297)
  t482 = extract<31:24>(v9297)
  t483 = extract<23:16>(v9297)
  t484 = extract<15:8>(v9297)
  t485 = extract<63:56>(v9323)
  t486 = extract<55:48>(v9323)
  t487 = extract<47:40>(v9323)
  t488 = extract<39:32>(v9323)
  t489 = extract<31:24>(v9323)
  t490 = extract<23:16>(v9323)
  t491 = extract<15:8>(v9323)
  t492 = extract<31:0>((0x8 + v10819))
  t493 = (v10821 & 0x7fffff)
  t494 = (v10824 - 0x8)
  t495 = (extract<31:0>(v10836) + extract<31:0>(v10858))
  t496 = (v10860 & 0x7fffff)
  t497 = (extract<31:0>(v10908) & extract<31:0>(v10858))
  t498 = (v10910 + extract<31:0>(v10887))
  t499 = extract<63:56>(v10993)
  t500 = extract<55:48>(v10993)
  t501 = extract<47:40>(v10993)
  t502 = extract<39:32>(v10993)
  t503 = extract<31:24>(v10993)
  t504 = extract<23:16>(v10993)
  t505 = extract<15:8>(v10993)
  t506 = extract<63:56>(v11226)
  t507 = extract<55:48>(v11226)
  t508 = extract<47:40>(v11226)
  t509 = extract<39:32>(v11226)
  t510 = extract<31:24>(v11226)
  t511 = extract<23:16>(v11226)
  t512 = extract<15:8>(v11226)
  t513 = (v12337 - v12344)
  t514 = (v12411 - v12418)
  t515 = ((v12426 == 1) ? 0x1 : 0x0)
  t516 = (v12487 - v12494)
  t517 = ((v12502 == 1) ? 0x1 : 0x0)
  t518 = extract<63:56>(v12561)
  t519 = extract<55:48>(v12561)
  t520 = extract<47:40>(v12561)
  t521 = extract<39:32>(v12561)
  t522 = extract<31:24>(v12561)
  t523 = extract<23:16>(v12561)
  t524 = extract<15:8>(v12561)
  t525 = extract<31:0>(v12428)
  t526 = ((((v12426 == 1) ? 0x1 : 0x0) & ((v12352 == 1) ? 0x1 : 0x0)) & ((v12502 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v12752)
  t528 = extract<63:56>(v12992)
  t529 = extract<55:48>(v12992)
  t530 = extract<47:40>(v12992)
  t531 = extract<39:32>(v12992)
  t532 = extract<31:24>(v12992)
  t533 = extract<23:16>(v12992)
  t534 = extract<15:8>(v12992)
  t535 = extract<63:56>(v13327)
  t536 = extract<55:48>(v13327)
  t537 = extract<47:40>(v13327)
  t538 = extract<39:32>(v13327)
  t539 = extract<31:24>(v13327)
  t540 = extract<23:16>(v13327)
  t541 = extract<15:8>(v13327)
  t542 = extract<63:56>(v13491)
  t543 = extract<55:48>(v13491)
  t544 = extract<47:40>(v13491)
  t545 = extract<39:32>(v13491)
  t546 = extract<31:24>(v13491)
  t547 = extract<23:16>(v13491)
  t548 = extract<15:8>(v13491)
  t549 = extract<63:56>(v13526)
  t550 = extract<55:48>(v13526)
  t551 = extract<47:40>(v13526)
  t552 = extract<39:32>(v13526)
  t553 = extract<31:24>(v13526)
  t554 = extract<23:16>(v13526)
  t555 = extract<15:8>(v13526)
  t556 = extract<63:56>(v13561)
  t557 = extract<55:48>(v13561)
  t558 = extract<47:40>(v13561)
  t559 = extract<39:32>(v13561)
  t560 = extract<31:24>(v13561)
  t561 = extract<23:16>(v13561)
  t562 = extract<15:8>(v13561)
  t563 = extract<63:56>(v13650)
  t564 = extract<55:48>(v13650)
  t565 = extract<47:40>(v13650)
  t566 = extract<39:32>(v13650)
  t567 = extract<31:24>(v13650)
  t568 = extract<23:16>(v13650)
  t569 = extract<15:8>(v13650)
  t570 = ((((v12352 == 1) ? 0x1 : 0x0) & ((v12502 == 1) ? 0x1 : 0x0)) & ((v12426 == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v13806)
  t572 = extract<63:56>(v14404)
  t573 = extract<55:48>(v14404)
  t574 = extract<47:40>(v14404)
  t575 = extract<39:32>(v14404)
  t576 = extract<31:24>(v14404)
  t577 = extract<23:16>(v14404)
  t578 = extract<15:8>(v14404)
  t579 = extract<63:56>(v14446)
  t580 = extract<55:48>(v14446)
  t581 = extract<47:40>(v14446)
  t582 = extract<39:32>(v14446)
  t583 = extract<31:24>(v14446)
  t584 = extract<23:16>(v14446)
  t585 = extract<15:8>(v14446)
  t586 = extract<63:56>(v14570)
  t587 = extract<55:48>(v14570)
  t588 = extract<47:40>(v14570)
  t589 = extract<39:32>(v14570)
  t590 = extract<31:24>(v14570)
  t591 = extract<23:16>(v14570)
  t592 = extract<15:8>(v14570)
  t593 = extract<63:56>(v14583)
  t594 = extract<55:48>(v14583)
  t595 = extract<47:40>(v14583)
  t596 = extract<39:32>(v14583)
  t597 = extract<31:24>(v14583)
  t598 = extract<23:16>(v14583)
  t599 = extract<15:8>(v14583)
  t600 = extract<63:56>(v14596)
  t601 = extract<55:48>(v14596)
  t602 = extract<47:40>(v14596)
  t603 = extract<39:32>(v14596)
  t604 = extract<31:24>(v14596)
  t605 = extract<23:16>(v14596)
  t606 = extract<15:8>(v14596)
  t607 = extract<63:56>(v14609)
  t608 = extract<55:48>(v14609)
  t609 = extract<47:40>(v14609)
  t610 = extract<39:32>(v14609)
  t611 = extract<31:24>(v14609)
  t612 = extract<23:16>(v14609)
  t613 = extract<15:8>(v14609)
  t614 = extract<63:56>(v14622)
  t615 = extract<55:48>(v14622)
  t616 = extract<47:40>(v14622)
  t617 = extract<39:32>(v14622)
  t618 = extract<31:24>(v14622)
  t619 = extract<23:16>(v14622)
  t620 = extract<15:8>(v14622)
  t621 = extract<63:56>(v14444)
  t622 = extract<55:48>(v14444)
  t623 = extract<47:40>(v14444)
  t624 = extract<39:32>(v14444)
  t625 = extract<31:24>(v14444)
  t626 = extract<23:16>(v14444)
  t627 = extract<15:8>(v14444)
  t628 = (v14963 - 0x8)
  t629 = (extract<31:0>(v14941) + zext<?>(v14972))
  t630 = (v15059 - v15052)
  t631 = (extract<31:0>(v15068) + zext<?>(v15077))
  t632 = extract<63:56>(v15136)
  t633 = extract<55:48>(v15136)
  t634 = extract<47:40>(v15136)
  t635 = extract<39:32>(v15136)
  t636 = extract<31:24>(v15136)
  t637 = extract<23:16>(v15136)
  t638 = extract<15:8>(v15136)
  t639 = extract<63:56>(v16783)
  t640 = extract<55:48>(v16783)
  t641 = extract<47:40>(v16783)
  t642 = extract<39:32>(v16783)
  t643 = extract<31:24>(v16783)
  t644 = extract<23:16>(v16783)
  t645 = extract<15:8>(v16783)
  t646 = extract<63:56>(v16894)
  t647 = extract<55:48>(v16894)
  t648 = extract<47:40>(v16894)
  t649 = extract<39:32>(v16894)
  t650 = extract<31:24>(v16894)
  t651 = extract<23:16>(v16894)
  t652 = extract<15:8>(v16894)
  t653 = ((v16899 == 1) ? 0x1 : 0x0)
  t654 = extract<63:56>(v16999)
  t655 = extract<55:48>(v16999)
  t656 = extract<47:40>(v16999)
  t657 = extract<39:32>(v16999)
  t658 = extract<31:24>(v16999)
  t659 = extract<23:16>(v16999)
  t660 = extract<15:8>(v16999)
  t661 = ((v17004 == 1) ? 0x1 : 0x0)
  t662 = extract<63:56>(v17091)
  t663 = extract<55:48>(v17091)
  t664 = extract<47:40>(v17091)
  t665 = extract<39:32>(v17091)
  t666 = extract<31:24>(v17091)
  t667 = extract<23:16>(v17091)
  t668 = extract<15:8>(v17091)
  t669 = ((((v16899 == 1) ? 0x1 : 0x0) & ((v16788 == 1) ? 0x1 : 0x0)) & ((v17004 == 1) ? 0x1 : 0x0))
  t670 = zext<?>(v17255)
  t671 = (v17329 - v17336)
  t672 = (v17418 - v17425)
  t673 = extract<63:56>(v17483)
  t674 = extract<55:48>(v17483)
  t675 = extract<47:40>(v17483)
  t676 = extract<39:32>(v17483)
  t677 = extract<31:24>(v17483)
  t678 = extract<23:16>(v17483)
  t679 = extract<15:8>(v17483)
  t680 = (v17507 - v17514)
  t681 = ((v17522 == 1) ? 0x1 : 0x0)
  t682 = extract<31:0>(v17435)
  t683 = ((((v17433 == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)) & ((v17522 == 1) ? 0x1 : 0x0))
  t684 = zext<?>(v17675)
  t685 = ((((v17762 == 0) ? 0x1 : 0x0) | 0x1) & 0x9d)
  t686 = zext<?>(v17804)
  t687 = (v17805 & 0x1)
  t688 = extract<63:56>(v17829)
  t689 = extract<55:48>(v17829)
  t690 = extract<47:40>(v17829)
  t691 = extract<39:32>(v17829)
  t692 = extract<31:24>(v17829)
  t693 = extract<23:16>(v17829)
  t694 = extract<15:8>(v17829)
  t695 = ((((v16788 == 1) ? 0x1 : 0x0) & ((v17004 == 1) ? 0x1 : 0x0)) & ((v16899 == 1) ? 0x1 : 0x0))
  t696 = zext<?>(v18225)
  t697 = ((((v17433 == 1) ? 0x1 : 0x0) & ((v17522 == 1) ? 0x1 : 0x0)) & ((v17344 == 1) ? 0x1 : 0x0))
  t698 = zext<?>(v18279)
  t699 = extract<63:56>(v18332)
  t700 = extract<55:48>(v18332)
  t701 = extract<47:40>(v18332)
  t702 = extract<39:32>(v18332)
  t703 = extract<31:24>(v18332)
  t704 = extract<23:16>(v18332)
  t705 = extract<15:8>(v18332)
  t706 = extract<63:56>(v18201)
  t707 = extract<55:48>(v18201)
  t708 = extract<47:40>(v18201)
  t709 = extract<39:32>(v18201)
  t710 = extract<31:24>(v18201)
  t711 = extract<23:16>(v18201)
  t712 = extract<15:8>(v18201)
  t713 = extract<63:56>(v19134)
  t714 = extract<55:48>(v19134)
  t715 = extract<47:40>(v19134)
  t716 = extract<39:32>(v19134)
  t717 = extract<31:24>(v19134)
  t718 = extract<23:16>(v19134)
  t719 = extract<15:8>(v19134)
  t720 = extract<63:56>(v19704)
  t721 = extract<55:48>(v19704)
  t722 = extract<47:40>(v19704)
  t723 = extract<39:32>(v19704)
  t724 = extract<31:24>(v19704)
  t725 = extract<23:16>(v19704)
  t726 = extract<15:8>(v19704)
  t727 = extract<63:56>(v19760)
  t728 = extract<55:48>(v19760)
  t729 = extract<47:40>(v19760)
  t730 = extract<39:32>(v19760)
  t731 = extract<31:24>(v19760)
  t732 = extract<23:16>(v19760)
  t733 = extract<15:8>(v19760)
  t734 = extract<63:56>(v19799)
  t735 = extract<55:48>(v19799)
  t736 = extract<47:40>(v19799)
  t737 = extract<39:32>(v19799)
  t738 = extract<31:24>(v19799)
  t739 = extract<23:16>(v19799)
  t740 = extract<15:8>(v19799)
  t741 = extract<63:56>(v19825)
  t742 = extract<55:48>(v19825)
  t743 = extract<47:40>(v19825)
  t744 = extract<39:32>(v19825)
  t745 = extract<31:24>(v19825)
  t746 = extract<23:16>(v19825)
  t747 = extract<15:8>(v19825)
  t748 = extract<63:56>(v19838)
  t749 = extract<55:48>(v19838)
  t750 = extract<47:40>(v19838)
  t751 = extract<39:32>(v19838)
  t752 = extract<31:24>(v19838)
  t753 = extract<23:16>(v19838)
  t754 = extract<15:8>(v19838)
  t755 = extract<63:56>(v19864)
  t756 = extract<55:48>(v19864)
  t757 = extract<47:40>(v19864)
  t758 = extract<39:32>(v19864)
  t759 = extract<31:24>(v19864)
  t760 = extract<23:16>(v19864)
  t761 = extract<15:8>(v19864)
  t762 = extract<63:56>(v19877)
  t763 = extract<55:48>(v19877)
  t764 = extract<47:40>(v19877)
  t765 = extract<39:32>(v19877)
  t766 = extract<31:24>(v19877)
  t767 = extract<23:16>(v19877)
  t768 = extract<15:8>(v19877)
  t769 = extract<63:56>(v19916)
  t770 = extract<55:48>(v19916)
  t771 = extract<47:40>(v19916)
  t772 = extract<39:32>(v19916)
  t773 = extract<31:24>(v19916)
  t774 = extract<23:16>(v19916)
  t775 = extract<15:8>(v19916)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814ece00: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180434f12: mov rbp, rsp
    rbp = v2770;

    // 0x180434f1c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180434f27: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180434f33: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180434f3f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180434f4b: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180434f5a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180434f8f: mov rax, rdx
    rax = v2857;

    // 0x180434f96: mov r8, rsi
    r8 = v2901;

    // 0x180434f9d: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x180434fb6: mov rdi, rax
    rdi = v2899;

    // 0x180434fcd: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180434fdc: imul rsi, r8
    rsi = v2961;

    // 0x180434fe6: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180434ff5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18043502e: mov rcx, rsi
    rcx = v3045;

    // 0x18043504b: mov r9, r14
    r9 = v3032;

    // 0x18043504e: xor r9, rdi
    r9 = v3073;

    // 0x180435055: mov rcx, r9
    rcx = v3084;

    // 0x18043505c: mov r13, r9
    r13 = v3084;

    // 0x180435070: mov r11, r14
    r11 = v3032;

    // 0x180435073: xor r11, r10
    r11 = v3113;

    // 0x18043507a: mov rcx, r11
    rcx = v3124;

    // 0x180435081: mov rbx, r11
    rbx = v3124;

    // 0x1804350b3: mov r10, r14
    r10 = v3032;

    // 0x1804350b6: xor r10, rdi
    r10 = v3191;

    // 0x1804350bd: mov rcx, r10
    rcx = v3202;

    // 0x1804350c4: mov r11, r10
    r11 = v3202;

    // 0x1804350cb: shr r11, cl
    r11 = v3217;

    // 0x1804350e9: xor r15, rax
    r15 = t1;

    // 0x1804350f5: or rcx, r9
    rcx = v3184;

    // 0x180435106: mov r10, r14
    r10 = v3032;

    // 0x180435109: xor r10, r9
    r10 = v3303;

    // 0x180435110: mov rcx, r10
    rcx = v3314;

    // 0x180435117: mov r11, r10
    r11 = v3314;

    // 0x180435150: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2899;

    // 0x180435167: imul rdx, rax
    rdx = v3065;

    // 0x18043516f: mov rax, r14
    rax = v3032;

    // 0x180435187: mov rcx, r14
    rcx = v3032;

    // 0x180435194: mov rcx, r14
    rcx = v3032;

    // 0x1804351a1: mov rdx, rcx
    rdx = v3489;

    // 0x1804351b3: sub rcx, r14
    rcx = v3532;

    // 0x1804351c9: mov r11, r14
    r11 = v3032;

    // 0x1804351e8: mov r13, r14
    r13 = v3032;

    // 0x1804351eb: xor r13, r12
    r13 = v3625;

    // 0x1804351f2: mov rcx, r13
    rcx = v3636;

    // 0x1804351f9: mov rsi, r13
    rsi = v3636;

    // 0x18043520d: mov r15, r14
    r15 = v3032;

    // 0x180435210: xor r15, rdx
    r15 = v3665;

    // 0x180435217: mov rcx, r15
    rcx = v3676;

    // 0x18043521e: mov rax, r15
    rax = v3676;

    // 0x180435250: mov rsi, r14
    rsi = v3032;

    // 0x180435253: xor rsi, rdx
    rsi = v3743;

    // 0x18043525a: mov rcx, rsi
    rcx = v3754;

    // 0x180435261: mov r15, rsi
    r15 = v3754;

    // 0x180435268: shr r15, cl
    r15 = v3769;

    // 0x18043528c: mov r15, r14
    r15 = v3032;

    // 0x18043528f: xor r15, rdx
    r15 = v3810;

    // 0x180435296: mov rcx, r15
    rcx = v3821;

    // 0x18043529d: mov r13, r15
    r13 = v3821;

    // 0x1804352dc: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3422;

    // 0x1804352f9: imul r9, rax
    r9 = v3414;

    // 0x18043530c: add r8, rdx
    r8 = v4002;

    // 0x180435323: mov rax, r14
    rax = v3032;

    // 0x18043532c: mov rdi, rax
    rdi = v4044;

    // 0x18043533c: mov rbx, rdi
    rbx = v4053;

    // 0x180435355: mov r15, r14
    r15 = v3032;

    // 0x18043539f: mov rcx, rsi
    rcx = v4148;

    // 0x1804353a2: mov r12, rsi
    r12 = v4148;

    // 0x1804353e4: mov rbx, rcx
    rbx = v4229;

    // 0x1804353e7: mov r8, rcx
    r8 = v4229;

    // 0x1804354a3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4053;

    // 0x1804354d8: mov rsi, rcx
    rsi = v4766;

    // 0x1804354ff: or rdi, r9
    rdi = v4849;

    // 0x180435513: or rdi, r11
    rdi = v4863;

    // 0x180435528: mov rdx, rdi
    rdx = v4879;

    // 0x18043552b: xor rdx, rax
    rdx = v4902;

    // 0x180435532: mov rcx, rdx
    rcx = v4913;

    // 0x180435539: mov r9, rdx
    r9 = v4913;

    // 0x18043555d: mov rdx, rdi
    rdx = v4879;

    // 0x180435560: xor rdx, rax
    rdx = v4969;

    // 0x180435567: mov rcx, rdx
    rcx = v4980;

    // 0x18043556e: mov r10, rdx
    r10 = v4980;

    // 0x18043558c: mov rsi, rdi
    rsi = v4879;

    // 0x18043558f: xor rsi, rdx
    rsi = v5027;

    // 0x180435596: mov rcx, rsi
    rcx = v5038;

    // 0x18043559d: mov rax, rsi
    rax = v5038;

    // 0x1804355c8: xor rdi, rdx
    rdi = v5094;

    // 0x1804355cf: mov rcx, rdi
    rcx = v5103;

    // 0x1804355d6: mov rsi, rdi
    rsi = v5103;

    // 0x180435628: mov r15, qword ptr [rbp - 0x60]
    r15 = v3375;

    // 0x18043562f: imul r11, qword ptr [rbp - 0x58]
    r11 = v4210;

    // 0x18043563b: mov r12, qword ptr [rbp - 0x28]
    r12 = v4229;

    // 0x18043563f: mov rcx, r12
    rcx = v5255;

    // 0x180435657: mov rax, r12
    rax = v5255;

    // 0x180435675: mov rdi, r14
    rdi = v3032;

    // 0x180435678: xor rdi, rsi
    rdi = v5316;

    // 0x18043567f: mov rcx, rdi
    rcx = v5327;

    // 0x180435686: mov rdx, rdi
    rdx = v5327;

    // 0x18043569d: mov r9, r14
    r9 = v3032;

    // 0x1804356a0: xor r9, rdi
    r9 = v5363;

    // 0x1804356a7: mov rcx, r9
    rcx = v5374;

    // 0x1804356ae: mov r8, r9
    r8 = v5374;

    // 0x1804356d0: mov rdi, r14
    rdi = v3032;

    // 0x1804356d3: xor rdi, rsi
    rdi = v5425;

    // 0x1804356da: mov rcx, rdi
    rcx = v5436;

    // 0x1804356e1: mov r9, rdi
    r9 = v5436;

    // 0x18043571c: mov r8, r14
    r8 = v3032;

    // 0x18043571f: xor r8, rdi
    r8 = v5508;

    // 0x180435726: mov rcx, r8
    rcx = v5519;

    // 0x18043572d: mov r9, r8
    r9 = v5519;

    // 0x180435767: sub rdx, r14
    rdx = v5602;

    // 0x180435797: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3439;

    // 0x1804357d3: imul rbx, rdi
    rbx = v5577;

    // 0x1804357e1: mov rdi, r12
    rdi = v5255;

    // 0x1804357e4: xor rdi, rdx
    rdi = v5805;

    // 0x1804357eb: mov rcx, rdi
    rcx = v5816;

    // 0x1804357f2: mov rsi, rdi
    rsi = v5816;

    // 0x1804357fc: add rbx, rax
    rbx = v5801;

    // 0x180435810: mov rdi, r12
    rdi = v5255;

    // 0x180435813: xor rdi, rax
    rdi = v5864;

    // 0x18043581a: mov rcx, rdi
    rcx = v5875;

    // 0x180435821: mov r10, rdi
    r10 = v5875;

    // 0x180435838: mov r9, r12
    r9 = v5255;

    // 0x18043583b: xor r9, r8
    r9 = v5911;

    // 0x180435842: mov rcx, r9
    rcx = v5922;

    // 0x180435849: mov rdi, r9
    rdi = v5922;

    // 0x18043586b: mov r8, r12
    r8 = v5255;

    // 0x18043586e: xor r8, rax
    r8 = v5973;

    // 0x180435875: mov rcx, r8
    rcx = v5984;

    // 0x18043587c: mov r9, r8
    r9 = v5984;

    // 0x1804358ad: mov rdx, rax
    rdx = v6049;

    // 0x1804358c1: mov rdi, r12
    rdi = v5255;

    // 0x1804358c4: xor rdi, rax
    rdi = v6069;

    // 0x1804358cb: mov rcx, rdi
    rcx = v6080;

    // 0x1804358d2: mov r8, rdi
    r8 = v6080;

    // 0x1804358ec: mov r12, qword ptr [rbp - 0x20]
    r12 = v2901;

    // 0x180435925: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5218;

    // 0x180435938: mov r8, r14
    r8 = v3032;

    // 0x18043593b: xor r8, rdi
    r8 = v6218;

    // 0x180435942: mov rcx, r8
    rcx = v6229;

    // 0x180435949: mov rdx, r8
    rdx = v6229;

    // 0x180435957: imul rcx, rax
    rcx = v6161;

    // 0x180435978: mov rax, rdx
    rax = v6286;

    // 0x18043598b: imul r14, r15
    r14 = v6318;

    // 0x1804359a7: or rax, rcx
    rax = v6359;

    // 0x1804359bb: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3015;

    // 0x1804359bf: mov r13, rbx
    r13 = v6400;

    // 0x1804359c2: xor r13, r15
    r13 = v6398;

    // 0x1804359c9: mov rcx, r13
    rcx = v6411;

    // 0x1804359d0: mov rdx, r13
    rdx = v6411;

    // 0x1804359e7: imul rsi, rax
    rsi = v6442;

    // 0x180435a0c: mov rax, rbx
    rax = v6400;

    // 0x180435a0f: xor rax, r15
    rax = v6483;

    // 0x180435a16: mov rcx, rax
    rcx = v6494;

    // 0x180435a1d: mov r13, rax
    r13 = v6494;

    // 0x180435a48: mov rax, rbx
    rax = v6400;

    // 0x180435a4b: xor rax, r8
    rax = v6550;

    // 0x180435a52: mov rcx, rax
    rcx = v6561;

    // 0x180435a59: mov r13, rax
    r13 = v6561;

    // 0x180435a7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3969;

    // 0x180435a8b: imul r9, rcx
    r9 = v6464;

    // 0x180435aa2: mov r13, rbx
    r13 = v6400;

    // 0x180435aa5: xor r13, rdi
    r13 = v6659;

    // 0x180435aac: mov rcx, r13
    rcx = v6670;

    // 0x180435ab3: mov r15, r13
    r15 = v6670;

    // 0x180435ad4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4190;

    // 0x180435ad8: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5240;

    // 0x180435ae3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6144;

    // 0x180435afb: mov r8, rcx
    r8 = v6743;

    // 0x180435b0c: xor rbx, rax
    rbx = v6763;

    // 0x180435b13: mov rcx, rbx
    rcx = v6772;

    // 0x180435b1a: mov r13, rbx
    r13 = v6772;

    // 0x180435b2e: mov rax, r13
    rax = v6812;

    // 0x180435b6f: add r12, rcx
    r12 = v6897;

    // 0x180435bae: mov rsi, r8
    rsi = v7011;

    // 0x180435bb5: or rcx, rsi
    rcx = v7021;

    // 0x180435bfa: or rcx, rsi
    rcx = v7126;

    // 0x180435bfd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3032;

    // 0x180435c32: mov rsi, r8
    rsi = v7238;

    // 0x180435c39: or rax, rsi
    rax = v7248;

    // 0x180435c3c: mov r11, qword ptr [rbp - 0x10]
    r11 = v4053;

    // 0x180435c78: or rax, rsi
    rax = v7353;

    // 0x180435c7b: sub rax, rcx
    rax = v7367;

    // 0x180435c8b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6185;

    // 0x180435c91: or rsi, qword ptr [rbp - 0x78]
    rsi = v5218;

    // 0x180435c9d: add rax, rcx
    rax = v7142;

    // 0x180435ca0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2805;

    // 0x180435ca7: sub rdx, rax
    rdx = v7438;

    // 0x180435caa: mov rcx, rdx
    rcx = v7440;

    // 0x180435cad: mov r11, rdx
    r11 = v7440;

    // 0x180435cb0: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3375;

    // 0x180435cb4: imul rcx, rbx
    rcx = v7448;

    // 0x180435cc1: mov rdx, rsi
    rdx = v7458;

    // 0x180435cc4: or rdx, r8
    rdx = v7460;

    // 0x180435cca: add rdx, rsi
    rdx = v7471;

    // 0x180435cd4: lea rdi, [rsi + r8]
    rdi = v7460;

    // 0x180435cfa: sub rdx, rax
    rdx = v7539;

    // 0x180435cfd: add rdx, r9
    rdx = v7530;

    // 0x180435d00: sub rdx, rcx
    rdx = t2;

    // 0x180435d03: mov rdi, rdx
    rdi = v7562;

    // 0x180435d06: imul rdi, qword ptr [rbp - 0x30]
    rdi = v7570;

    // 0x180435d0f: mov rsi, r9
    rsi = v7576;

    // 0x180435d12: or rsi, r8
    rsi = v7460;

    // 0x180435d15: add r8, r9
    r8 = v7460;

    // 0x180435d1b: add rsi, r9
    rsi = v7595;

    // 0x180435d3d: sub rsi, rax
    rsi = v7659;

    // 0x180435d40: add rsi, r10
    rsi = v7652;

    // 0x180435d43: sub r11, rcx
    r11 = t3;

    // 0x180435d46: sub r11, rdi
    r11 = t4;

    // 0x180435d49: sub rsi, rcx
    rsi = t2;

    // 0x180435d4c: sub rsi, rdi
    rsi = t5;

    // 0x180435d4f: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7706;

    // 0x180435d54: sub r11, rsi
    r11 = t6;

    // 0x180435d57: add rsi, rdi
    rsi = t7;

    // 0x180435d5a: add rcx, rax
    rcx = v7454;

    // 0x180435d5d: sub rdx, rsi
    rdx = t8;

    // 0x180435d60: add rcx, rsi
    rcx = t9;

    // 0x180435d63: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6626;

    // 0x180435d6a: imul r11, r8
    r11 = v7718;

    // 0x180435d6e: sub rdx, r11
    rdx = t10;

    // 0x180435d71: add rcx, r11
    rcx = t11;

    // 0x180435d74: mov r11, qword ptr [rbp - 0x20]
    r11 = v6743;

    // 0x180435d7c: add rcx, rdx
    rcx = v7772;

    // 0x180435d7f: mov r14, qword ptr [rbp - 0x110]
    r14 = v2673;

    // 0x180435d97: mov r10, qword ptr [rbp - 0x50]
    r10 = v2899;

    // 0x180435daf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3269;

    // 0x180435db6: mov rdi, qword ptr [rbp - 0x120]
    rdi = v2831;

    // 0x180435dbd: sub rdi, rsi
    rdi = t12;

    // 0x180435dc0: mov rdx, rbx
    rdx = v7452;

    // 0x180435dc3: imul rdx, rdi
    rdx = v7854;

    // 0x180435dc7: mov rcx, rax
    rcx = v7831;

    // 0x180435dca: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t13;

    // 0x180435dd1: sub rcx, rsi
    rcx = t14;

    // 0x180435dd4: sub rcx, rdx
    rcx = t15;

    // 0x180435dd7: sub rdi, rdx
    rdi = t16;

    // 0x180435dda: add rdx, rsi
    rdx = t17;

    // 0x180435ddd: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6372;

    // 0x180435de1: imul rsi, rcx
    rsi = v7885;

    // 0x180435de5: add rdx, rsi
    rdx = t18;

    // 0x180435de8: sub rdi, rsi
    rdi = t19;

    // 0x180435deb: sub rcx, rsi
    rcx = t20;

    // 0x180435dee: imul rdi, r8
    rdi = v7923;

    // 0x180435df2: mov r12, r8
    r12 = v7758;

    // 0x180435df5: add rdx, rdi
    rdx = t21;

    // 0x180435df8: sub rcx, rdi
    rcx = t22;

    // 0x180435dff: add rcx, rdx
    rcx = v7945;

    // 0x180435e02: mov r8, qword ptr [rbp - 0x100]
    r8 = v4591;

    // 0x180435e1e: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4683;

    // 0x180435e29: mov rdi, rsi
    rdi = v8011;

    // 0x180435e30: or r8, rdi
    r8 = v7985;

    // 0x180435e41: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4830;

    // 0x180435e5b: or r8, rdi
    r8 = v8071;

    // 0x180435e5e: mov rsi, r11
    rsi = v8009;

    // 0x180435e65: mov r11, qword ptr [rbp - 0x108]
    r11 = v4610;

    // 0x180435e6c: or r11, rsi
    r11 = v8087;

    // 0x180435e76: or r11, rdx
    r11 = v8110;

    // 0x180435e7c: imul r11, qword ptr [rbp - 0x18]
    r11 = v8124;

    // 0x180435e84: mov r10, qword ptr [rbp - 0x70]
    r10 = v3032;

    // 0x180435e99: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2844;

    // 0x180435ea0: sub rdi, r11
    rdi = v8157;

    // 0x180435ea3: mov rsi, rdi
    rsi = v8159;

    // 0x180435ea6: mov r8, rdi
    r8 = v8159;

    // 0x180435ea9: imul rsi, rbx
    rsi = v8167;

    // 0x180435eb4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3439;

    // 0x180435ebe: mov rbx, r14
    rbx = v7794;

    // 0x180435ec9: sub rdx, r11
    rdx = v8150;

    // 0x180435ecc: add rdx, rdi
    rdx = v8213;

    // 0x180435ecf: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5702;

    // 0x180435eda: mov rax, qword ptr [rbp - 0x58]
    rax = v5674;

    // 0x180435ede: sub rax, r11
    rax = v8238;

    // 0x180435ee1: add rax, rcx
    rax = v8240;

    // 0x180435ee4: sub rdx, rsi
    rdx = t23;

    // 0x180435ee7: mov rcx, rdx
    rcx = v8256;

    // 0x180435eea: mov r14, qword ptr [rbp - 0x30]
    r14 = v6346;

    // 0x180435eee: imul rcx, r14
    rcx = v8264;

    // 0x180435ef2: sub r8, rsi
    r8 = t24;

    // 0x180435ef5: sub r8, rcx
    r8 = t25;

    // 0x180435ef8: sub rax, rsi
    rax = t26;

    // 0x180435efb: sub rax, rcx
    rax = t27;

    // 0x180435efe: mov r9, qword ptr [rbp - 0x38]
    r9 = v6359;

    // 0x180435f02: imul rax, r9
    rax = v8296;

    // 0x180435f06: sub r8, rax
    r8 = t28;

    // 0x180435f09: add rax, rcx
    rax = t29;

    // 0x180435f0c: add rsi, r11
    rsi = v8171;

    // 0x180435f0f: sub rdx, rax
    rdx = t30;

    // 0x180435f12: add rsi, rax
    rsi = t31;

    // 0x180435f15: imul r8, r12
    r8 = v8310;

    // 0x180435f19: sub rdx, r8
    rdx = t32;

    // 0x180435f1c: add rsi, r8
    rsi = t33;

    // 0x180435f1f: mov r11, qword ptr [rbp - 0x20]
    r11 = v6743;

    // 0x180435f27: mov r8, qword ptr [rbp - 0x50]
    r8 = v2899;

    // 0x180435f34: mov rdi, r15
    rdi = v6735;

    // 0x180435f3a: add rsi, rdx
    rsi = v8362;

    // 0x180435f44: mov rdx, r10
    rdx = v8144;

    // 0x180435f4a: sub rdx, rdi
    rdx = v8425;

    // 0x180435f52: add rdx, rdi
    rdx = v8397;

    // 0x180435f55: mov rsi, r8
    rsi = v8376;

    // 0x180435f65: sub r10, rdx
    r10 = v8144;

    // 0x180435f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v3375;

    // 0x180435f70: sub r15, rdx
    r15 = v8471;

    // 0x180435f73: sub r15, r10
    r15 = v8492;

    // 0x180435f76: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4229;

    // 0x180435f81: sub rsi, rdx
    rsi = v8510;

    // 0x180435f84: sub rsi, r10
    rsi = v8521;

    // 0x180435f87: sub rsi, r14
    rsi = v8529;

    // 0x180435f8e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2969;

    // 0x180435f95: sub rcx, rdx
    rcx = v8549;

    // 0x180435f98: sub rcx, r10
    rcx = v8551;

    // 0x180435f9b: sub rcx, r14
    rcx = v8559;

    // 0x180435f9e: sub rcx, rsi
    rcx = v8567;

    // 0x180435fa1: add rsi, r14
    rsi = v8517;

    // 0x180435fa4: add r10, rdx
    r10 = v8444;

    // 0x180435fa7: sub r15, rsi
    r15 = v8500;

    // 0x180435faa: add r10, rsi
    r10 = v8583;

    // 0x180435fad: mov rsi, r12
    rsi = v7943;

    // 0x180435fb0: imul rcx, r12
    rcx = v8575;

    // 0x180435fb4: sub r15, rcx
    r15 = t34;

    // 0x180435fb7: add r10, rcx
    r10 = v8617;

    // 0x180435fbe: mov r14, r11
    r14 = v8370;

    // 0x180435fc1: add r10, r15
    r10 = v8629;

    // 0x180435fcb: mov r12, rbx
    r12 = v8193;

    // 0x180435fce: mov rax, qword ptr [rbp - 0xe0]
    rax = v6286;

    // 0x180435fd8: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2792;

    // 0x180435ff0: imul rcx, rsi
    rcx = v8680;

    // 0x180435ff4: mov r15, rsi
    r15 = v8615;

    // 0x180436011: mov rbx, r8
    rbx = v8486;

    // 0x180436014: imul r10, r8
    r10 = v8712;

    // 0x180436025: mov rax, qword ptr [rbp - 0x40]
    rax = v6372;

    // 0x180436029: imul rdi, rax
    rdi = v8722;

    // 0x18043603d: imul r8, r15
    r8 = v8746;

    // 0x180436051: mov r10, qword ptr [rbp - 0x68]
    r10 = v3969;

    // 0x180436064: mov r13, r14
    r13 = v8641;

    // 0x180436072: or r13, rbx
    r13 = v8714;

    // 0x180436075: mov r14, rbx
    r14 = v8714;

    // 0x18043607e: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3002;

    // 0x180436085: mov rax, qword ptr [rbp - 0x88]
    rax = v3269;

    // 0x18043608c: sub rbx, rax
    rbx = t35;

    // 0x18043608f: imul r13, rbx
    r13 = v8845;

    // 0x180436093: add r13, rax
    r13 = t36;

    // 0x18043609e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3015;

    // 0x1804360a2: mov rax, qword ptr [rbp - 0x10]
    rax = v7831;

    // 0x1804360a6: sub rax, rbx
    rax = v8878;

    // 0x1804360ad: add r10, rbx
    r10 = v8876;

    // 0x1804360c8: add rax, rsi
    rax = v8921;

    // 0x1804360f2: imul rax, r14
    rax = v8969;

    // 0x180436103: add rdi, r9
    rdi = v8991;

    // 0x18043611e: pop rbp
    rbp = v2057;

    // 0x180438e78: mov rbp, rsp
    rbp = v9038;

    // 0x180438e82: mov rax, qword ptr [r12]
    rax = v6909;

    // 0x180438e8d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180438e99: mov rax, qword ptr [r12 + 0x38]
    rax = v7786;

    // 0x180438ea2: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v8950;

    // 0x180438ee4: mov r9, rsi
    r9 = v9157;

    // 0x180438ee7: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180438ef9: mov rsi, rdx
    rsi = v9165;

    // 0x180438efc: mov r8, rdx
    r8 = v9165;

    // 0x180438f0f: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180438f1f: mov rdx, r9
    rdx = v9159;

    // 0x180438f25: add rax, rdi
    rax = v9214;

    // 0x180438f28: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7965;

    // 0x180438f3d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8404;

    // 0x180438f4c: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180438f58: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180438f64: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v8643;

    // 0x180438f73: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180438f91: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180438fdc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8892;

    // 0x180439007: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8929;

    // 0x18043902b: mov rax, r8
    rax = v9175;

    // 0x18043902e: mov r12, r8
    r12 = v9175;

    // 0x18043904c: add rsi, r9
    rsi = v9490;

    // 0x18043905f: mov r9, rdi
    r9 = v9438;

    // 0x1804390ad: mov r8, r14
    r8 = v9099;

    // 0x1804390d8: movdqu xmm2, xmmword ptr [rdi + rsi]
    zmm2 = 0x0;

    // 0x1804390fa: or rdi, rcx
    rdi = v9698;

    // 0x180439104: mov rsi, rcx
    rsi = v9718;

    // 0x18043910a: imul rsi, rdi
    rsi = v9722;

    // 0x18043910e: mov r10, qword ptr [rsi + r10]
    r10 = v6286;

    // 0x18043911e: mov rax, r10
    rax = v9734;

    // 0x18043912f: mov r11, rax
    r11 = v9773;

    // 0x180439159: mov rax, rcx
    rax = v9718;

    // 0x18043915f: mov rcx, rdi
    rcx = v9711;

    // 0x180439162: imul rax, rdi
    rax = v9858;

    // 0x18043917e: mov rdi, r12
    rdi = v9455;

    // 0x180439181: mov rsi, r12
    rsi = v9455;

    // 0x180439194: imul r9, rcx
    r9 = v9908;

    // 0x180439198: mov r11, rcx
    r11 = v9866;

    // 0x1804391ab: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9388;

    // 0x1804391c0: mov rsi, r12
    rsi = v9455;

    // 0x1804391d3: imul r9, r11
    r9 = v9974;

    // 0x1804391f8: mov rsi, r12
    rsi = v9455;

    // 0x18043920b: imul r9, r11
    r9 = v10044;

    // 0x18043924a: mov r9, r12
    r9 = v9455;

    // 0x18043925d: imul r10, r11
    r10 = v10125;

    // 0x180439282: mov r9, r12
    r9 = v9455;

    // 0x180439295: imul r10, r11
    r10 = v10187;

    // 0x1804392bb: mov rax, r12
    rax = v9455;

    // 0x1804392ce: mov rax, r11
    rax = v9920;

    // 0x1804392d5: imul r9, r11
    r9 = v10257;

    // 0x1804392ec: mov r9, r12
    r9 = v9455;

    // 0x1804392ff: imul r11, rax
    r11 = v10319;

    // 0x180439306: mov rax, r13
    rax = v9161;

    // 0x18043931d: mov rbx, rdi
    rbx = v9894;

    // 0x180439330: mov rbx, r11
    rbx = v10381;

    // 0x180439347: sub r14, rbx
    r14 = v10404;

    // 0x180439357: sub r11, rbx
    r11 = v10381;

    // 0x18043935d: add r12, rbx
    r12 = v10438;

    // 0x180439364: sub r11, r13
    r11 = v10430;

    // 0x180439367: add r12, r13
    r12 = v10446;

    // 0x18043936a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9650;

    // 0x180439372: add r12, r11
    r12 = v10466;

    // 0x18043937f: mov r9, qword ptr [rbp - 0x10]
    r9 = v9401;

    // 0x180439383: sub r9, rbx
    r9 = v10492;

    // 0x180439399: mov r14, qword ptr [rbp - 0x18]
    r14 = v9414;

    // 0x18043939d: mov r13, r14
    r13 = v10526;

    // 0x1804393a0: sbb r13, rax
    r13 = v10528;

    // 0x1804393b9: add r9, rbx
    r9 = v10490;

    // 0x1804393e4: mov r10, rsi
    r10 = v10616;

    // 0x180439400: sub r11, r10
    r11 = v10650;

    // 0x180439410: sub rsi, r10
    rsi = v10616;

    // 0x180439413: mov r9, qword ptr [rbp - 0x68]
    r9 = v9161;

    // 0x18043941a: add rbx, r10
    rbx = v10686;

    // 0x180439421: sub rsi, rax
    rsi = v10676;

    // 0x180439424: add rbx, rax
    rbx = v10694;

    // 0x18043942b: add rbx, rsi
    rbx = v10714;

    // 0x180439438: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9401;

    // 0x18043943c: sub rdx, rax
    rdx = v10738;

    // 0x180439444: sbb r14, rsi
    r14 = v10526;

    // 0x18043944f: add rdx, rax
    rdx = v10736;

    // 0x180439467: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9388;

    // 0x18043946f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9073;

    // 0x180439476: lea eax, [rsi + 8]
    rax = t37;

    // 0x180439479: and eax, 0x7fffff
    rax = t38;

    // 0x18043947e: mov rcx, rsi
    rcx = v10819;

    // 0x180439481: mov rdx, rsi
    rdx = v10819;

    // 0x180439484: shr rcx, 0x17
    rcx = t39;

    // 0x18043948d: setb sil
    rsi = t40;

    // 0x180439491: add ecx, esi
    rcx = t41;

    // 0x180439493: mov r10, rcx
    r10 = v10861;

    // 0x180439496: shl r10, 0x17
    r10 = t42;

    // 0x18043949a: or rax, r10
    rax = t43;

    // 0x18043949d: mov r10, rdx
    r10 = v10834;

    // 0x1804394a0: shr r10, 0x2e
    r10 = t44;

    // 0x1804394ad: sete r11b
    r11 = t45;

    // 0x1804394b1: and r11d, esi
    r11 = t46;

    // 0x1804394b4: add r11d, r10d
    r11 = t47;

    // 0x1804394c1: and r10, rax
    r10 = t48;

    // 0x1804394c4: shl r11, 0x2e
    r11 = t49;

    // 0x1804394c8: or r10, r11
    r10 = t50;

    // 0x1804394cb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9127;

    // 0x1804394d2: or rcx, r15
    rcx = v10950;

    // 0x1804394dc: mov r13, rdx
    r13 = v10959;

    // 0x1804394df: sub r13, r10
    r13 = t51;

    // 0x1804394e2: imul r13, rcx
    r13 = v10963;

    // 0x1804394e6: mov rsi, r9
    rsi = v10684;

    // 0x1804394ec: sub rdx, qword ptr [rbp - 0x38]
    rdx = t52;

    // 0x1804394f0: imul rdx, qword ptr [rbp - 0x78]
    rdx = v10985;

    // 0x180439557: sub rcx, rdi
    rcx = v11093;

    // 0x180439572: add rax, rdi
    rax = v11101;

    // 0x180439575: mov rcx, r9
    rcx = v10684;

    // 0x180439578: mov r9, qword ptr [rbp - 0x30]
    r9 = v9258;

    // 0x18043957c: sub rcx, r9
    rcx = t53;

    // 0x18043957f: add rcx, qword ptr [rbp - 0x70]
    rcx = t54;

    // 0x180439583: mov rdx, rcx
    rdx = v11158;

    // 0x180439590: add rcx, rdx
    rcx = t55;

    // 0x180439597: mov r8, rcx
    r8 = v11178;

    // 0x1804395a4: mov r11, qword ptr [rbp - 0x40]
    r11 = v9388;

    // 0x1804395a8: mov rdi, r11
    rdi = v11186;

    // 0x1804395ab: xor rdi, rdx
    rdi = v11184;

    // 0x1804395b2: mov rcx, rdi
    rcx = v11197;

    // 0x1804395b9: mov rsi, rdi
    rsi = v11197;

    // 0x1804395c3: add r8, r9
    r8 = v11148;

    // 0x1804395de: mov r8, r11
    r8 = v11186;

    // 0x1804395e1: mov r15, r11
    r15 = v11186;

    // 0x1804395e4: xor r8, rdx
    r8 = v11256;

    // 0x1804395eb: mov rcx, r8
    rcx = v11269;

    // 0x1804395f2: mov rdi, r8
    rdi = v11269;

    // 0x18043961d: mov r8, r11
    r8 = v11186;

    // 0x180439620: xor r8, rsi
    r8 = v11326;

    // 0x180439627: mov rcx, r8
    rcx = v11337;

    // 0x18043962e: mov r11, r8
    r11 = v11337;

    // 0x180439635: shr r11, cl
    r11 = v11352;

    // 0x18043963f: lea rcx, [rax + rbp]
    rcx = v9050;

    // 0x18043968f: mov r8, r15
    r8 = v11260;

    // 0x180439692: xor r8, rsi
    r8 = v11450;

    // 0x180439699: mov rcx, r8
    rcx = v11461;

    // 0x1804396a0: mov r11, r8
    r11 = v11461;

    // 0x1804396f3: mov r8, r15
    r8 = v11260;

    // 0x1804396f6: xor r8, rsi
    r8 = v11563;

    // 0x1804396fd: mov rcx, r8
    rcx = v11574;

    // 0x180439704: mov r9, r8
    r9 = v11574;

    // 0x18043970b: shr r9, cl
    r9 = v11589;

    // 0x18043973b: mov r11, qword ptr [r13 + r10]
    r11 = v10806;

    // 0x180439757: mov rdi, r11
    rdi = v11668;

    // 0x18043975a: xor rdi, rsi
    rdi = v11681;

    // 0x180439761: mov rcx, rdi
    rcx = v11692;

    // 0x180439768: mov rax, rdi
    rax = v11692;

    // 0x18043977c: mov r9, r11
    r9 = v11668;

    // 0x18043977f: mov r12, r11
    r12 = v11668;

    // 0x180439782: xor r9, r8
    r9 = v11721;

    // 0x180439789: mov rcx, r9
    rcx = v11734;

    // 0x180439790: mov r11, r9
    r11 = v11734;

    // 0x1804397b6: mov r13, qword ptr [rbp - 0x88]
    r13 = v9640;

    // 0x1804397c0: mov r10, qword ptr [rbp - 0x48]
    r10 = v9212;

    // 0x1804397d5: sub r8, rdx
    r8 = v11833;

    // 0x1804397fc: mov rdi, r12
    rdi = v11725;

    // 0x1804397ff: xor rdi, rsi
    rdi = v11870;

    // 0x180439806: mov rcx, rdi
    rcx = v11881;

    // 0x18043980d: mov r9, rdi
    r9 = v11881;

    // 0x180439834: mov r11, rsi
    r11 = v11945;

    // 0x180439848: mov rdi, r12
    rdi = v11725;

    // 0x180439852: xor rdi, rsi
    rdi = v11960;

    // 0x180439859: mov rcx, rdi
    rcx = v11982;

    // 0x180439860: mov r9, rdi
    r9 = v11982;

    // 0x1804398a0: mov rdi, r12
    rdi = v11725;

    // 0x1804398a3: xor rdi, rsi
    rdi = v12071;

    // 0x1804398aa: mov rcx, rdi
    rcx = v12082;

    // 0x1804398b1: mov r11, rdi
    r11 = v12082;

    // 0x1804398c5: add r8, rdx
    r8 = v11805;

    // 0x1804398c8: sub r11, r8
    r11 = v12122;

    // 0x1804398de: mov r9, rax
    r9 = v12157;

    // 0x1804398ef: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9245;

    // 0x1804398f6: mov rsi, rdi
    rsi = v12179;

    // 0x1804398f9: xor rsi, rax
    rsi = t56;

    // 0x1804398fc: imul rsi, rax
    rsi = t57;

    // 0x180439900: mov rcx, rsi
    rcx = v12190;

    // 0x180439903: shr rcx, 0x3c
    rcx = t58;

    // 0x180439907: mov rdx, rsi
    rdx = v12190;

    // 0x18043990a: shr rdx, 0x20
    rdx = t59;

    // 0x18043990e: shr rdx, cl
    rdx = t60;

    // 0x180439915: add r10, r8
    r10 = v12129;

    // 0x180439918: mov r8, r10
    r8 = v12223;

    // 0x18043991b: xor rdx, rsi
    rdx = t61;

    // 0x18043991e: imul rdx, rax
    rdx = t62;

    // 0x18043992c: mov rsi, rdi
    rsi = v12179;

    // 0x18043992f: mov r9, rdi
    r9 = v12179;

    // 0x180439932: xor rsi, rax
    rsi = t63;

    // 0x180439935: imul rsi, rax
    rsi = t64;

    // 0x180439939: mov rcx, rsi
    rcx = v12257;

    // 0x18043993c: shr rcx, 0x3c
    rcx = t65;

    // 0x180439940: mov rdi, rsi
    rdi = v12257;

    // 0x180439943: shr rdi, 0x20
    rdi = t66;

    // 0x180439947: shr rdi, cl
    rdi = t67;

    // 0x18043994a: xor rdi, rsi
    rdi = t68;

    // 0x18043994d: imul rdi, rax
    rdi = t69;

    // 0x180439954: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9680;

    // 0x180439967: sub rcx, r10
    rcx = v12308;

    // 0x180439975: mov r14, rcx
    r14 = v12331;

    // 0x180439978: xor rdi, rdx
    rdi = t70;

    // 0x180439996: mov rsi, r9
    rsi = v12248;

    // 0x180439999: mov r10, r9
    r10 = v12248;

    // 0x18043999c: xor rsi, rax
    rsi = t71;

    // 0x18043999f: imul rsi, rax
    rsi = t72;

    // 0x1804399a3: mov rcx, rsi
    rcx = v12371;

    // 0x1804399a6: shr rcx, 0x3c
    rcx = t73;

    // 0x1804399aa: mov rdi, rsi
    rdi = v12371;

    // 0x1804399ad: shr rdi, 0x20
    rdi = t74;

    // 0x1804399b1: shr rdi, cl
    rdi = t75;

    // 0x1804399b4: xor rdi, rsi
    rdi = t76;

    // 0x1804399b7: imul rdi, rax
    rdi = t77;

    // 0x1804399bb: xor rdi, rdx
    rdi = t78;

    // 0x1804399cb: sete r9b
    r9 = t79;

    // 0x1804399dd: mov rsi, r10
    rsi = v12362;

    // 0x1804399e0: mov r11, r10
    r11 = v12362;

    // 0x1804399e3: xor rsi, rax
    rsi = t80;

    // 0x1804399e6: imul rsi, rax
    rsi = t81;

    // 0x1804399ea: mov rcx, rsi
    rcx = v12447;

    // 0x1804399ed: shr rcx, 0x3c
    rcx = t82;

    // 0x1804399f1: mov rdi, rsi
    rdi = v12447;

    // 0x1804399f4: shr rdi, 0x20
    rdi = t83;

    // 0x1804399f8: shr rdi, cl
    rdi = t84;

    // 0x1804399fb: xor rdi, rsi
    rdi = t85;

    // 0x1804399fe: imul rdi, rax
    rdi = t86;

    // 0x180439a02: xor rdi, rdx
    rdi = t87;

    // 0x180439a12: sete r10b
    r10 = t88;

    // 0x180439a24: mov rsi, r11
    rsi = v12438;

    // 0x180439a27: xor rsi, rax
    rsi = t89;

    // 0x180439a2a: imul rsi, rax
    rsi = t90;

    // 0x180439a2e: mov rcx, rsi
    rcx = v12521;

    // 0x180439a31: shr rcx, 0x3c
    rcx = t91;

    // 0x180439a35: mov rdi, rsi
    rdi = v12521;

    // 0x180439a38: shr rdi, 0x20
    rdi = t92;

    // 0x180439a3c: shr rdi, cl
    rdi = t93;

    // 0x180439a3f: xor rdi, rsi
    rdi = t94;

    // 0x180439a42: imul rdi, rax
    rdi = t95;

    // 0x180439a46: xor rdi, rdx
    rdi = t96;

    // 0x180439a50: mov rax, rdi
    rax = v12561;

    // 0x180439a53: sub rax, r8
    rax = v12579;

    // 0x180439a5d: sub rax, r14
    rax = v12581;

    // 0x180439a71: mov rdi, r15
    rdi = v11260;

    // 0x180439a74: mov rsi, r15
    rsi = v11260;

    // 0x180439a77: xor rsi, rdx
    rsi = v12619;

    // 0x180439a7e: mov rcx, rsi
    rcx = v12632;

    // 0x180439a85: mov r13, rsi
    r13 = v12632;

    // 0x180439a99: add r15, rax
    r15 = t97;

    // 0x180439aad: mov rdx, rdi
    rdx = v12621;

    // 0x180439ab0: mov r12, rdi
    r12 = v12621;

    // 0x180439ab3: xor rdx, rax
    rdx = v12682;

    // 0x180439aba: mov rcx, rdx
    rcx = v12695;

    // 0x180439ac1: mov rdi, rdx
    rdi = v12695;

    // 0x180439ad2: mov eax, r9d
    rax = t98;

    // 0x180439ad5: and al, byte ptr [rbp - 0x30]
    rax = t99;

    // 0x180439ad8: and al, r10b
    rax = t100;

    // 0x180439adb: movzx eax, al
    rax = t101;

    // 0x180439ae8: mov rax, qword ptr [rbp - 0x88]
    rax = v9640;

    // 0x180439aef: mov r11, qword ptr [rbp - 0x50]
    r11 = v9650;

    // 0x180439afa: add rdx, r8
    rdx = v12231;

    // 0x180439b07: sub r10, rdx
    r10 = v12799;

    // 0x180439b3d: mov rdi, r12
    rdi = v12686;

    // 0x180439b40: mov r8, r12
    r8 = v12686;

    // 0x180439b43: xor rdi, rax
    rdi = v12859;

    // 0x180439b4a: mov rcx, rdi
    rcx = v12872;

    // 0x180439b51: mov rbx, rdi
    rbx = v12872;

    // 0x180439b5b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9271;

    // 0x180439b5f: mov r9, qword ptr [rbp - 0x60]
    r9 = v10993;

    // 0x180439b63: mov r12, qword ptr [rbp - 0x58]
    r12 = v11027;

    // 0x180439b94: mov rbx, r8
    rbx = v12863;

    // 0x180439b97: xor rbx, rax
    rbx = v12952;

    // 0x180439b9e: mov rcx, rbx
    rcx = v12963;

    // 0x180439ba5: mov rdi, rbx
    rdi = v12963;

    // 0x180439baf: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11226;

    // 0x180439bb6: mov r9, qword ptr [rbp - 0x110]
    r9 = v11379;

    // 0x180439bbd: mov r12, qword ptr [rbp - 0x108]
    r12 = v11406;

    // 0x180439bf7: xor r8, rdi
    r8 = v13062;

    // 0x180439bfe: mov rcx, r8
    rcx = v13071;

    // 0x180439c05: mov r9, r8
    r9 = v13071;

    // 0x180439c19: mov rcx, r9
    rcx = v13111;

    // 0x180439c1c: sub rcx, qword ptr [rbp - 0xe8]
    rcx = v13118;

    // 0x180439c23: sub rcx, qword ptr [rbp - 0xf0]
    rcx = v13120;

    // 0x180439c2a: sub rcx, r15
    rcx = v13128;

    // 0x180439c2d: sub rcx, r10
    rcx = v13136;

    // 0x180439c3d: add rdx, qword ptr [rbp - 0xc0]
    rdx = v9060;

    // 0x180439c44: add rdx, r10
    rdx = v13162;

    // 0x180439c63: add rcx, rdi
    rcx = v13180;

    // 0x180439c66: mov r8, rcx
    r8 = v13212;

    // 0x180439c6d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9640;

    // 0x180439c78: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9086;

    // 0x180439c7c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v9323;

    // 0x180439c83: sub rsi, rcx
    rsi = t102;

    // 0x180439c90: or r15, qword ptr [rbp - 0x10]
    r15 = v12809;

    // 0x180439c94: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9127;

    // 0x180439c9b: or rdx, rax
    rdx = v13278;

    // 0x180439c9e: mov rax, rdx
    rax = v13280;

    // 0x180439ca1: mov r14, qword ptr [rbp - 0x28]
    r14 = v12318;

    // 0x180439ca5: or rax, r14
    rax = v13287;

    // 0x180439ca8: mov r11, qword ptr [rbp - 0x20]
    r11 = v12756;

    // 0x180439cac: or rax, r11
    rax = v13291;

    // 0x180439caf: or rax, r15
    rax = v13300;

    // 0x180439cb2: mov r10, qword ptr [rbp - 0x18]
    r10 = v12157;

    // 0x180439cb6: or rax, r10
    rax = v13307;

    // 0x180439cb9: imul rsi, rax
    rsi = v13243;

    // 0x180439cbd: add rsi, rcx
    rsi = t103;

    // 0x180439cc0: mov r12, qword ptr [rbp - 0x128]
    r12 = v8662;

    // 0x180439cd0: mov rcx, qword ptr [rbp - 0x150]
    rcx = v9230;

    // 0x180439cd7: mov r8, qword ptr [rbp - 0xf8]
    r8 = v11725;

    // 0x180439cde: sub rcx, r8
    rcx = v13359;

    // 0x180439ce1: or rdx, r10
    rdx = v13280;

    // 0x180439ce4: imul rdx, rcx
    rdx = v13363;

    // 0x180439ce8: add r8, rdx
    r8 = v13378;

    // 0x180439ceb: mov r10, rdx
    r10 = v13378;

    // 0x180439cf8: sub rdx, r8
    rdx = t104;

    // 0x180439d0c: mov r13, rdi
    r13 = v13233;

    // 0x180439d0f: sub rsi, r8
    rsi = t105;

    // 0x180439d12: sub rsi, rdx
    rsi = v13417;

    // 0x180439d1f: add rdi, rsi
    rdi = t106;

    // 0x180439d22: add r8, rdx
    r8 = v13382;

    // 0x180439d25: add rdx, r10
    rdx = v13390;

    // 0x180439d28: sub rcx, rdx
    rcx = t107;

    // 0x180439d2f: add r8, rdi
    r8 = v13443;

    // 0x180439d32: sub rcx, rdi
    rcx = v13459;

    // 0x180439d39: add rcx, r8
    rcx = v13471;

    // 0x180439d41: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9245;

    // 0x180439d48: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9073;

    // 0x180439d4f: sub rdx, rcx
    rdx = t108;

    // 0x180439d52: imul rdx, rax
    rdx = v13514;

    // 0x180439d56: add rdx, rcx
    rdx = t109;

    // 0x180439d61: mov rdx, qword ptr [rbp - 0x160]
    rdx = v9284;

    // 0x180439d68: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9310;

    // 0x180439d6f: sub rdx, rsi
    rdx = t110;

    // 0x180439d72: imul rdx, rax
    rdx = v13549;

    // 0x180439d76: add rdx, rsi
    rdx = t111;

    // 0x180439d8b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9872;

    // 0x180439d96: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9297;

    // 0x180439d9d: sub rax, rdx
    rax = t112;

    // 0x180439da4: sub rcx, rdx
    rcx = t113;

    // 0x180439da7: sub rcx, rax
    rcx = v13602;

    // 0x180439dae: add rcx, rax
    rcx = v13598;

    // 0x180439db1: add rdx, rcx
    rdx = v13588;

    // 0x180439dbb: add rcx, rdx
    rcx = v13630;

    // 0x180439dc6: mov r8, qword ptr [rbp - 0x170]
    r8 = v9349;

    // 0x180439dcd: mov r11, qword ptr [rbp - 0x130]
    r11 = v10490;

    // 0x180439dd4: sub r8, r11
    r8 = v13669;

    // 0x180439dd7: mov rdi, qword ptr [rbp - 0x178]
    rdi = v9336;

    // 0x180439dde: mov r14, qword ptr [rbp - 0x138]
    r14 = v10513;

    // 0x180439de5: sbb rdi, r14
    rdi = v13681;

    // 0x180439df2: mov rax, qword ptr [rbp - 0x48]
    rax = v9212;

    // 0x180439df9: mov r10, qword ptr [rbp - 0x50]
    r10 = v9650;

    // 0x180439e00: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9680;

    // 0x180439e36: mov al, byte ptr [rbp - 0x30]
    rax = t114;

    // 0x180439e39: and al, byte ptr [rbp - 1]
    rax = t115;

    // 0x180439e3c: and al, byte ptr [rbp - 2]
    rax = t116;

    // 0x180439e3f: movzx ebx, al
    rbx = t117;

    // 0x180439e4d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11945;

    // 0x180439e5c: mov rax, rcx
    rax = v13842;

    // 0x180439e62: add rdx, rdi
    rdx = v13849;

    // 0x180439e65: add rax, r11
    rax = v13671;

    // 0x180439e93: mov rax, rcx
    rax = v13842;

    // 0x180439e99: add rdx, rsi
    rdx = v13908;

    // 0x180439ea6: add rax, rsi
    rax = v13929;

    // 0x180439eb3: adc rsi, rdx
    rsi = v13939;

    // 0x180439eb6: mov rdx, qword ptr [rbp - 0x188]
    rdx = v9375;

    // 0x180439ec1: mov rdi, qword ptr [rbp - 0x190]
    rdi = v9362;

    // 0x180439ecf: add rdx, rdi
    rdx = v13957;

    // 0x180439ed2: add rdx, rsi
    rdx = v13951;

    // 0x180439ee5: mov rax, qword ptr [rbp - 0x180]
    rax = v9698;

    // 0x180439eec: or rax, qword ptr [rbp - 0x80]
    rax = v14004;

    // 0x180439ef0: mov r8, qword ptr [rbp - 0x20]
    r8 = v12756;

    // 0x180439ef4: or rax, r8
    rax = v14006;

    // 0x180439ef7: or rax, r15
    rax = v14015;

    // 0x180439efa: mov rcx, rax
    rcx = v14022;

    // 0x180439f07: imul rax, rcx
    rax = v14031;

    // 0x180439f2f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12318;

    // 0x180439f41: add rax, rcx
    rax = v14070;

    // 0x180439f44: add rax, qword ptr [rbp - 0x100]
    rax = t118;

    // 0x180439f4f: sub rcx, rax
    rcx = v14066;

    // 0x180439f5c: add rdx, rcx
    rdx = v14100;

    // 0x180439f5f: add rcx, r9
    rcx = v13111;

    // 0x180439f62: mov r9, qword ptr [rbp - 0x10]
    r9 = v12809;

    // 0x180439f6a: sub rcx, rdx
    rcx = v14110;

    // 0x180439f88: add rcx, qword ptr [rbp - 0xc0]
    rcx = v9060;

    // 0x180439f8f: add rcx, rax
    rcx = v14148;

    // 0x180439f92: add rcx, rdx
    rcx = v14156;

    // 0x180439fa2: mov r10, qword ptr [rbp - 0x60]
    r10 = v13190;

    // 0x180439faa: add rax, rsi
    rax = v14174;

    // 0x180439fbf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11787;

    // 0x180439fdf: add rcx, rdx
    rcx = v14221;

    // 0x180439fe7: sub rdx, rcx
    rdx = v14217;

    // 0x180439ff4: add rsi, rdx
    rsi = v14243;

    // 0x180439ffc: or r8, rdi
    r8 = v14064;

    // 0x180439fff: sub rdx, rsi
    rdx = v14235;

    // 0x18043a00c: add rdi, rdx
    rdi = v14272;

    // 0x18043a013: sub rdx, rdi
    rdx = v14264;

    // 0x18043a020: add r8, rdx
    r8 = v14294;

    // 0x18043a027: sub rdx, r8
    rdx = v14286;

    // 0x18043a034: add r9, rdx
    r9 = v14316;

    // 0x18043a03b: add rax, qword ptr [rbp - 0xc8]
    rax = v9195;

    // 0x18043a042: add rax, rcx
    rax = v14330;

    // 0x18043a045: add rax, rsi
    rax = v14338;

    // 0x18043a048: add rax, rdi
    rax = v14346;

    // 0x18043a04b: add rax, r8
    rax = v14354;

    // 0x18043a04e: add rax, r9
    rax = v14362;

    // 0x18043a069: pop rbp
    rbp = v9033;

    // 0x1805709ab: mov rbp, rsp
    rbp = v14409;

    // 0x1805709b5: mov rax, qword ptr [r12]
    rax = v13220;

    // 0x1805709c0: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1805709c5: mov rax, qword ptr [r12 + 0x38]
    rax = v13327;

    // 0x1805709ce: mov rbx, qword ptr [r12 + 0x198]
    rbx = v14188;

    // 0x180570a08: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180570a17: mov r8, r15
    r8 = v14505;

    // 0x180570a1d: mov rdx, r8
    rdx = v14509;

    // 0x180570a30: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180570a3c: imul rdi, r13
    rdi = v14529;

    // 0x180570a46: mov rcx, qword ptr [r12 + 0x78]
    rcx = v13491;

    // 0x180570a52: mov rdx, qword ptr [r12 + 0x80]
    rdx = v13526;

    // 0x180570a61: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v13561;

    // 0x180570a70: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v13650;

    // 0x180570a7f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180570a8b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v13974;

    // 0x180570a9a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v13961;

    // 0x180570aa9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14047;

    // 0x180570ad3: mov rdx, r8
    rdx = v14509;

    // 0x180570ae6: imul rdi, r13
    rdi = v14699;

    // 0x180570b12: mov rdx, r8
    rdx = v14509;

    // 0x180570b25: imul rdx, r13
    rdx = v14763;

    // 0x180570b8b: mov rcx, rsi
    rcx = v14444;

    // 0x180570b8e: mov rax, rsi
    rax = v14444;

    // 0x180570b91: shr rax, 0x25
    rax = t119;

    // 0x180570b95: lea rdi, [rsi + 8]
    rdi = t120;

    // 0x180570baa: and rdx, rdi
    rdx = t121;

    // 0x180570bb1: adc eax, 0
    rax = t122;

    // 0x180570bb4: shl rax, 0x25
    rax = t123;

    // 0x180570bb8: or rax, rdx
    rax = t124;

    // 0x180570bbb: sub r15, rax
    r15 = t125;

    // 0x180570bbe: mov rdx, r13
    rdx = v14501;

    // 0x180570bc1: imul rdx, r15
    rdx = v15001;

    // 0x180570bf3: mov r14, rcx
    r14 = v14937;

    // 0x180570bf6: and r14, r9
    r14 = t126;

    // 0x180570bf9: and rdi, r9
    rdi = t127;

    // 0x180570bfc: mov r9, rcx
    r9 = v14937;

    // 0x180570bff: shr r9, 0x22
    r9 = t128;

    // 0x180570c06: adc r9d, 0
    r9 = t129;

    // 0x180570c0a: shl r9, 0x22
    r9 = t130;

    // 0x180570c0e: or r9, rdi
    r9 = t131;

    // 0x180570c11: sub r9, rax
    r9 = t132;

    // 0x180570c14: add rax, rdx
    rax = t133;

    // 0x180570c17: sub r9, rdx
    r9 = t134;

    // 0x180570c1a: mov rcx, rsi
    rcx = v15046;

    // 0x180570c21: add rax, r9
    rax = v15114;

    // 0x180570c3f: sub r15, rdx
    r15 = t135;

    // 0x180570c42: sub r15, r9
    r15 = v15185;

    // 0x180570c52: mov rax, r8
    rax = v14509;

    // 0x180570c6a: mov r9, rcx
    r9 = v15130;

    // 0x180570c7b: add rsi, rdx
    rsi = v15258;

    // 0x180570c8c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14648;

    // 0x180570c93: mov rax, rcx
    rax = v15287;

    // 0x180570cae: add rdx, rax
    rdx = v15309;

    // 0x180570cb9: add r14, rdx
    r14 = v15313;

    // 0x180570cd0: mov rax, r8
    rax = v14509;

    // 0x180570cea: add rcx, rdx
    rcx = v15377;

    // 0x180570cfe: mov rax, r8
    rax = v14509;

    // 0x180570d18: add rcx, rdx
    rcx = v15437;

    // 0x180570d4d: mov rax, r8
    rax = v14509;

    // 0x180570d67: add rcx, rdx
    rcx = v15527;

    // 0x180570dbd: imul r14, r13
    r14 = v15620;

    // 0x180570de8: sub r8, rdx
    r8 = v15671;

    // 0x180570dfb: add r14, rdx
    r14 = v15697;

    // 0x180570dfe: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15172;

    // 0x180570e06: add r14, rax
    r14 = v15705;

    // 0x180570e13: mov r8, r10
    r8 = v14729;

    // 0x180570e16: xor r8, rax
    r8 = v15727;

    // 0x180570e1d: mov rcx, r8
    rcx = v15738;

    // 0x180570e24: mov rdx, r8
    rdx = v15738;

    // 0x180570e3f: mov r12, r10
    r12 = v14729;

    // 0x180570e42: xor r12, r9
    r12 = v15767;

    // 0x180570e49: mov rcx, r12
    rcx = v15789;

    // 0x180570e50: mov rdi, r12
    rdi = v15789;

    // 0x180570e72: mov r9, r10
    r9 = v14729;

    // 0x180570e75: xor r9, r8
    r9 = v15840;

    // 0x180570e7c: mov rcx, r9
    rcx = v15851;

    // 0x180570e83: mov rax, r9
    rax = v15851;

    // 0x180570ea1: mov r9, r10
    r9 = v14729;

    // 0x180570ea4: xor r9, r8
    r9 = v15898;

    // 0x180570eab: mov rcx, r9
    rcx = v15909;

    // 0x180570eb2: mov r12, r9
    r12 = v15909;

    // 0x180570f0f: xor r10, r9
    r10 = v16022;

    // 0x180570f16: mov rcx, r10
    rcx = v16031;

    // 0x180570f1d: mov r12, r10
    r12 = v16031;

    // 0x180570f43: mov rsi, rdx
    rsi = v16095;

    // 0x180570f50: mov rdi, qword ptr [rbp - 0x88]
    rdi = v14661;

    // 0x180570f57: mov r10, rdi
    r10 = v16101;

    // 0x180570f5a: xor r10, r9
    r10 = v16099;

    // 0x180570f61: mov rcx, r10
    rcx = v16112;

    // 0x180570f68: mov rdx, r10
    rdx = v16112;

    // 0x180570f72: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v14919;

    // 0x180570f79: mov r12, qword ptr [rbp - 0xc0]
    r12 = v14801;

    // 0x180570f80: mov r11, qword ptr [rbp - 0x38]
    r11 = v14771;

    // 0x180570fa0: mov r10, rdi
    r10 = v16101;

    // 0x180570fa3: xor r10, r9
    r10 = v16183;

    // 0x180570faa: mov rcx, r10
    rcx = v16194;

    // 0x180570fb1: mov r8, r10
    r8 = v16194;

    // 0x180570fcf: mov r10, rdi
    r10 = v16101;

    // 0x180570fd2: xor r10, r9
    r10 = v16241;

    // 0x180570fd9: mov rcx, r10
    rcx = v16252;

    // 0x180570fe0: mov r11, r10
    r11 = v16252;

    // 0x180571012: mov rsi, rbx
    rsi = v14459;

    // 0x180571030: sub r9, rax
    r9 = v16363;

    // 0x180571033: imul r9, rsi
    r9 = v16365;

    // 0x18057104f: mov r11, rdi
    r11 = v16101;

    // 0x180571052: mov rbx, rdi
    rbx = v16101;

    // 0x180571055: xor r11, r10
    r11 = v16397;

    // 0x18057105c: mov rcx, r11
    rcx = v16410;

    // 0x180571063: mov r12, r11
    r12 = v16410;

    // 0x18057106d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15136;

    // 0x1805710ac: mov rdi, rsi
    rdi = v16505;

    // 0x1805710bd: mov r8, rbx
    r8 = v16401;

    // 0x1805710c0: xor r8, rsi
    r8 = v16525;

    // 0x1805710c7: mov rcx, r8
    rcx = v16536;

    // 0x1805710ce: mov r10, r8
    r10 = v16536;

    // 0x1805710e9: add r9, rax
    r9 = v16373;

    // 0x1805710ec: mov rax, r10
    rax = v16576;

    // 0x18057110d: mov r12, qword ptr [rbp - 0x100]
    r12 = v14444;

    // 0x180571114: mov rsi, r12
    rsi = v16628;

    // 0x180571117: xor rsi, rax
    rsi = t136;

    // 0x18057111a: imul rsi, rax
    rsi = t137;

    // 0x18057111e: mov rcx, rsi
    rcx = v16639;

    // 0x180571121: shr rcx, 0x3c
    rcx = t138;

    // 0x180571125: mov rdx, rsi
    rdx = v16639;

    // 0x180571128: shr rdx, 0x20
    rdx = t139;

    // 0x18057112c: shr rdx, cl
    rdx = t140;

    // 0x18057112f: add r15, r9
    r15 = v16594;

    // 0x180571132: xor rdx, rsi
    rdx = t141;

    // 0x180571135: imul rdx, rax
    rdx = t142;

    // 0x180571143: mov r9, r12
    r9 = v16628;

    // 0x180571146: xor r9, rsi
    r9 = t143;

    // 0x180571149: imul r9, rsi
    r9 = t144;

    // 0x18057114d: mov rcx, r9
    rcx = v16698;

    // 0x180571150: shr rcx, 0x3c
    rcx = t145;

    // 0x180571154: mov rax, r9
    rax = v16698;

    // 0x180571157: shr rax, 0x20
    rax = t146;

    // 0x18057115b: shr rax, cl
    rax = t147;

    // 0x18057115e: xor rax, r9
    rax = t148;

    // 0x180571161: imul rax, rsi
    rax = t149;

    // 0x180571165: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14459;

    // 0x180571184: xor rdx, rax
    rdx = t150;

    // 0x180571191: xor rcx, rdx
    rcx = t151;

    // 0x18057119b: movsd xmm1, qword ptr [rbp - 0xa8]
    zmm1 = 0x0;

    // 0x1805711bc: mov rsi, r12
    rsi = v16628;

    // 0x1805711bf: xor rsi, rdx
    rsi = t152;

    // 0x1805711c2: imul rsi, rdx
    rsi = t153;

    // 0x1805711c6: mov rcx, rsi
    rcx = v16822;

    // 0x1805711c9: shr rcx, 0x3c
    rcx = t154;

    // 0x1805711cd: mov r10, rsi
    r10 = v16822;

    // 0x1805711d0: shr r10, 0x20
    r10 = t155;

    // 0x1805711d4: shr r10, cl
    r10 = t156;

    // 0x1805711e1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15266;

    // 0x1805711e9: xor r10, rsi
    r10 = t157;

    // 0x1805711ec: imul r10, rdx
    r10 = t158;

    // 0x1805711f0: xor r10, rax
    r10 = t159;

    // 0x1805711fd: xor rcx, r10
    rcx = t160;

    // 0x180571215: mov rsi, r12
    rsi = v16628;

    // 0x180571218: xor rsi, rdx
    rsi = t161;

    // 0x18057121b: imul rsi, rdx
    rsi = t162;

    // 0x18057121f: mov rcx, rsi
    rcx = v16927;

    // 0x180571222: shr rcx, 0x3c
    rcx = t163;

    // 0x180571226: mov r10, rsi
    r10 = v16927;

    // 0x180571229: shr r10, 0x20
    r10 = t164;

    // 0x18057122d: shr r10, cl
    r10 = t165;

    // 0x18057123a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15385;

    // 0x180571242: xor r10, rsi
    r10 = t166;

    // 0x180571245: imul r10, rdx
    r10 = t167;

    // 0x180571249: xor r10, rax
    r10 = t168;

    // 0x180571256: xor rcx, r10
    rcx = t169;

    // 0x180571260: sete r8b
    r8 = t170;

    // 0x180571272: mov rsi, r12
    rsi = v16628;

    // 0x180571275: xor rsi, rdx
    rsi = t171;

    // 0x180571278: imul rsi, rdx
    rsi = t172;

    // 0x18057127c: mov rcx, rsi
    rcx = v17034;

    // 0x18057127f: shr rcx, 0x3c
    rcx = t173;

    // 0x180571283: mov r9, rsi
    r9 = v17034;

    // 0x180571286: shr r9, 0x20
    r9 = t174;

    // 0x18057128a: shr r9, cl
    r9 = t175;

    // 0x180571297: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15475;

    // 0x18057129e: mov r10, qword ptr [rbp - 0x30]
    r10 = v15445;

    // 0x1805712a6: xor r9, rsi
    r9 = t176;

    // 0x1805712a9: imul r9, rdx
    r9 = t177;

    // 0x1805712ad: xor r9, rax
    r9 = t178;

    // 0x1805712b7: mov rax, r9
    rax = v17091;

    // 0x1805712ba: sub rax, r15
    rax = t179;

    // 0x1805712bd: sub rax, r13
    rax = v17111;

    // 0x1805712ca: mov rsi, r12
    rsi = v16628;

    // 0x1805712cd: xor rsi, rdx
    rsi = t180;

    // 0x1805712d0: imul rsi, rdx
    rsi = t181;

    // 0x1805712d4: mov rcx, rsi
    rcx = v17138;

    // 0x1805712d7: shr rcx, 0x3c
    rcx = t182;

    // 0x1805712db: mov rbx, rsi
    rbx = v17138;

    // 0x1805712de: shr rbx, 0x20
    rbx = t183;

    // 0x1805712e2: shr rbx, cl
    rbx = t184;

    // 0x1805712ef: add r11, rax
    r11 = t185;

    // 0x1805712f2: xor rbx, rsi
    rbx = t186;

    // 0x1805712f5: imul rbx, rdx
    rbx = t187;

    // 0x180571303: mov rsi, r12
    rsi = v16628;

    // 0x180571306: xor rsi, rax
    rsi = t188;

    // 0x180571309: imul rsi, rax
    rsi = t189;

    // 0x18057130d: mov rcx, rsi
    rcx = v17199;

    // 0x180571310: shr rcx, 0x3c
    rcx = t190;

    // 0x180571314: mov rdi, rsi
    rdi = v17199;

    // 0x180571317: shr rdi, 0x20
    rdi = t191;

    // 0x18057131b: shr rdi, cl
    rdi = t192;

    // 0x18057131e: xor rdi, rsi
    rdi = t193;

    // 0x180571321: imul rdi, rax
    rdi = t194;

    // 0x180571325: mov cl, byte ptr [rbp - 1]
    rcx = t195;

    // 0x180571328: and cl, byte ptr [rbp - 0x20]
    rcx = t196;

    // 0x18057132b: and cl, r8b
    rcx = t197;

    // 0x18057132e: movzx eax, cl
    rax = t198;

    // 0x18057133c: mov rax, qword ptr [rbp - 0x40]
    rax = v15172;

    // 0x180571349: add rsi, r15
    rsi = v16668;

    // 0x180571364: xor rbx, rdi
    rbx = t199;

    // 0x180571382: mov rdx, r12
    rdx = v16628;

    // 0x180571385: xor rdx, rbx
    rdx = t200;

    // 0x180571388: imul rdx, rbx
    rdx = t201;

    // 0x18057138c: mov rcx, rdx
    rcx = v17361;

    // 0x18057138f: shr rcx, 0x3c
    rcx = t202;

    // 0x180571393: mov rax, rdx
    rax = v17361;

    // 0x180571396: shr rax, 0x20
    rax = t203;

    // 0x18057139a: shr rax, cl
    rax = t204;

    // 0x1805713a7: mov r9, qword ptr [rbp - 0x50]
    r9 = v15535;

    // 0x1805713ab: mov r10, qword ptr [rbp - 0x48]
    r10 = v15573;

    // 0x1805713b3: xor rax, rdx
    rax = t205;

    // 0x1805713b6: imul rax, rbx
    rax = t206;

    // 0x1805713ba: xor rax, rdi
    rax = t207;

    // 0x1805713ca: sete bl
    rbx = t208;

    // 0x1805713da: mov rax, r12
    rax = v16628;

    // 0x1805713dd: xor rax, r9
    rax = t209;

    // 0x1805713e0: imul rax, r9
    rax = t210;

    // 0x1805713e4: mov rcx, rax
    rcx = v17452;

    // 0x1805713e7: shr rcx, 0x3c
    rcx = t211;

    // 0x1805713eb: mov rdx, rax
    rdx = v17452;

    // 0x1805713ee: shr rdx, 0x20
    rdx = t212;

    // 0x1805713f2: shr rdx, cl
    rdx = t213;

    // 0x1805713ff: mov r10, qword ptr [rbp - 0x28]
    r10 = v14622;

    // 0x180571407: xor rdx, rax
    rdx = t214;

    // 0x18057140a: imul rdx, r9
    rdx = t215;

    // 0x18057140e: xor rdx, rdi
    rdx = t216;

    // 0x18057141e: sete r9b
    r9 = t217;

    // 0x180571430: mov rdx, r12
    rdx = v16628;

    // 0x180571433: xor rdx, rax
    rdx = t218;

    // 0x180571436: imul rdx, rax
    rdx = t219;

    // 0x18057143a: mov rcx, rdx
    rcx = v17541;

    // 0x18057143d: shr rcx, 0x3c
    rcx = t220;

    // 0x180571441: mov r14, rdx
    r14 = v17541;

    // 0x180571444: shr r14, 0x20
    r14 = t221;

    // 0x180571448: shr r14, cl
    r14 = t222;

    // 0x18057144b: xor r14, rdx
    r14 = t223;

    // 0x18057144e: imul r14, rax
    r14 = t224;

    // 0x180571452: xor r14, rdi
    r14 = t225;

    // 0x180571455: mov rax, r14
    rax = v17581;

    // 0x180571458: sub rax, r15
    rax = t226;

    // 0x18057145b: sub rax, r13
    rax = v17590;

    // 0x18057145e: sub rax, r11
    rax = v17598;

    // 0x180571461: sub rax, r8
    rax = v17606;

    // 0x18057146e: add rcx, rax
    rcx = t227;

    // 0x180571478: add rsi, r8
    rsi = v17632;

    // 0x180571488: mov eax, ebx
    rax = t228;

    // 0x18057148a: and al, byte ptr [rbp - 0x10]
    rax = t229;

    // 0x18057148d: and al, r9b
    rax = t230;

    // 0x180571490: movzx r11d, al
    r11 = t231;

    // 0x1805714a0: add rdx, rcx
    rdx = v17650;

    // 0x1805714a7: mov rax, qword ptr [rbp - 0xe0]
    rax = v16999;

    // 0x1805714ae: or rax, qword ptr [rbp - 0xf0]
    rax = t232;

    // 0x1805714b5: mov r8, qword ptr [rbp - 0x68]
    r8 = v14446;

    // 0x1805714b9: sub r8, r12
    r8 = t233;

    // 0x1805714bc: or r11, qword ptr [rbp - 0x18]
    r11 = v17312;

    // 0x1805714ca: or rax, qword ptr [rbp - 0xe8]
    rax = t234;

    // 0x1805714d1: setne dl
    rdx = t235;

    // 0x1805714d4: or dl, sil
    rdx = t236;

    // 0x1805714d7: and dl, cl
    rdx = t237;

    // 0x1805714d9: mov rbx, qword ptr [rbp - 0x70]
    rbx = v16505;

    // 0x1805714dd: mov rsi, rbx
    rsi = v17780;

    // 0x1805714e0: mov rax, qword ptr [rbp - 0x78]
    rax = v16345;

    // 0x1805714e4: or rsi, rax
    rsi = v17784;

    // 0x1805714e7: mov r9, qword ptr [rbp - 0x80]
    r9 = v16154;

    // 0x1805714f0: movzx ecx, dl
    rcx = t238;

    // 0x1805714f3: and ecx, edi
    rcx = t239;

    // 0x1805714f5: or rcx, r11
    rcx = v17809;

    // 0x1805714f8: mov rdx, r8
    rdx = v17731;

    // 0x1805714fb: imul rdx, rcx
    rdx = t240;

    // 0x1805714ff: add rdx, r12
    rdx = t241;

    // 0x180571506: mov r13, qword ptr [rbp - 0x138]
    r13 = v14570;

    // 0x18057150d: mov r8, qword ptr [rbp - 0xf8]
    r8 = v16441;

    // 0x180571514: sub r13, r8
    r13 = v17848;

    // 0x180571517: mov rdx, r9
    rdx = v17793;

    // 0x18057151e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15475;

    // 0x180571525: sub rdi, r8
    rdi = v17866;

    // 0x180571528: sub rdi, rdx
    rdi = v17868;

    // 0x18057152f: add rdi, rdx
    rdi = v17862;

    // 0x180571532: add r8, rdi
    r8 = v17888;

    // 0x180571535: mov r15, qword ptr [rbp - 0x30]
    r15 = v17259;

    // 0x180571539: or r15, qword ptr [rbp - 0x38]
    r15 = v16757;

    // 0x18057153d: sub r13, rdi
    r13 = v17852;

    // 0x180571547: add r8, rdi
    r8 = v17929;

    // 0x18057154a: sub r13, rdi
    r13 = v17913;

    // 0x180571551: add r13, r8
    r13 = v17933;

    // 0x180571554: mov r10, qword ptr [rbp - 0x148]
    r10 = v14583;

    // 0x18057155b: mov r8, qword ptr [rbp - 0x130]
    r8 = v14786;

    // 0x180571562: sub r10, r8
    r10 = t242;

    // 0x18057156f: add r10, rsi
    r10 = t243;

    // 0x180571572: mov rsi, r9
    rsi = v17793;

    // 0x180571586: sub rdx, rsi
    rdx = v17991;

    // 0x180571593: mov r12, qword ptr [rbp - 0x60]
    r12 = v14459;

    // 0x18057159d: imul rdx, rax
    rdx = v17999;

    // 0x1805715a1: sub rdi, rsi
    rdi = v18018;

    // 0x1805715c1: mov r9, qword ptr [rbp - 0x140]
    r9 = v14733;

    // 0x1805715c8: add r9, rsi
    r9 = v18065;

    // 0x1805715d5: sub rdi, r8
    rdi = v18087;

    // 0x1805715e5: add rdx, rsi
    rdx = v18026;

    // 0x1805715ec: sub r10, rdx
    r10 = t244;

    // 0x1805715ef: sub r10, r8
    r10 = v18125;

    // 0x1805715f2: sub r10, r9
    r10 = v18133;

    // 0x180571600: add rdx, r8
    rdx = v18153;

    // 0x180571603: add rdx, r9
    rdx = v18161;

    // 0x180571606: add rdx, r10
    rdx = v18169;

    // 0x180571609: mov rsi, qword ptr [rbp - 0x158]
    rsi = v14596;

    // 0x180571610: mov rax, qword ptr [rbp - 0x150]
    rax = v14609;

    // 0x180571617: sub rsi, rax
    rsi = t245;

    // 0x18057161a: imul rsi, rcx
    rsi = t246;

    // 0x18057161e: add rsi, rax
    rsi = t247;

    // 0x180571621: mov al, byte ptr [rbp - 0x20]
    rax = t248;

    // 0x180571624: and al, byte ptr [rbp - 5]
    rax = t249;

    // 0x180571627: and al, byte ptr [rbp - 1]
    rax = t250;

    // 0x18057162a: movzx eax, al
    rax = t251;

    // 0x18057162d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15130;

    // 0x180571633: mov rdi, qword ptr [rbp - 0x40]
    rdi = v15172;

    // 0x180571642: mov cl, byte ptr [rbp - 0x48]
    rcx = t252;

    // 0x180571645: and cl, byte ptr [rbp - 4]
    rcx = t253;

    // 0x180571648: and cl, byte ptr [rbp - 0x10]
    rcx = t254;

    // 0x18057164b: movzx ecx, cl
    rcx = t255;

    // 0x18057165c: mov rax, qword ptr [rbp - 0x110]
    rax = v16481;

    // 0x18057166a: mov rax, qword ptr [rbp - 0x98]
    rax = v13335;

    // 0x180571671: mov r8, qword ptr [rbp - 0x28]
    r8 = v17701;

    // 0x180571678: mov r8, qword ptr [rbp - 0x68]
    r8 = v17829;

    // 0x180571692: mov r8, rax
    r8 = v18317;

    // 0x1805716a0: or rdx, rcx
    rdx = v18290;

    // 0x1805716a3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v14635;

    // 0x1805716ae: mov rax, qword ptr [rbp - 0xa0]
    rax = v14648;

    // 0x1805716b8: mov rcx, rax
    rcx = v18413;

    // 0x1805716bb: mov rsi, rdx
    rsi = v18414;

    // 0x1805716be: add rsi, rdi
    rsi = v18407;

    // 0x1805716e0: add rdx, rdi
    rdx = v18443;

    // 0x1805716e3: add rdx, rsi
    rdx = v18432;

    // 0x1805716e6: add rax, qword ptr [rbp - 0xb0]
    rax = v15291;

    // 0x18057170c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14661;

    // 0x180571717: mov r8, qword ptr [rbp - 0xd8]
    r8 = v14919;

    // 0x18057171e: sub rcx, r8
    rcx = v18503;

    // 0x180571721: mov rdx, rcx
    rdx = v18511;

    // 0x180571724: mov r12, qword ptr [rbp - 0x80]
    r12 = v16154;

    // 0x18057172c: add r8, rdx
    r8 = v18523;

    // 0x180571739: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v14537;

    // 0x180571744: sub rsi, r8
    rsi = v18539;

    // 0x180571754: mov r10, qword ptr [rbp - 0x78]
    r10 = v16345;

    // 0x180571758: imul rdi, r10
    rdi = v18553;

    // 0x18057176a: sub rsi, r8
    rsi = v18569;

    // 0x18057176d: mov r9, r8
    r9 = v18527;

    // 0x180571780: add rdx, rdi
    rdx = v18563;

    // 0x180571786: mov r13, qword ptr [rbp - 0x70]
    r13 = v16505;

    // 0x18057178e: mov r11, qword ptr [rbp - 0x18]
    r11 = v17312;

    // 0x180571792: or r15, r11
    r15 = v18623;

    // 0x180571795: sub rcx, r8
    rcx = v18609;

    // 0x18057179c: sub rax, r9
    rax = v18505;

    // 0x18057179f: lea rdx, [r9 + rdi]
    rdx = v18563;

    // 0x1805717a6: add rdx, r8
    rdx = v18652;

    // 0x1805717a9: sub rax, r8
    rax = v18654;

    // 0x1805717ac: add rdx, rcx
    rdx = v18662;

    // 0x1805717af: sub rax, rcx
    rax = v18670;

    // 0x1805717b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v17679;

    // 0x1805717ba: add rax, rdx
    rax = v18678;

    // 0x1805717bd: mov r15, qword ptr [rbp - 0x98]
    r15 = v13335;

    // 0x1805717d5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v15978;

    // 0x1805717df: imul rax, r10
    rax = v18725;

    // 0x1805717e3: mov rsi, r10
    rsi = v18561;

    // 0x1805717e9: mov rdx, qword ptr [rbp - 0x120]
    rdx = v16576;

    // 0x180571804: add rcx, rax
    rcx = v18739;

    // 0x180571807: mov rdx, qword ptr [rbp - 0x108]
    rdx = v17091;

    // 0x18057180e: sub rdx, rcx
    rdx = t256;

    // 0x18057181b: add rax, rdx
    rax = t257;

    // 0x18057181e: mov r9, qword ptr [rbp - 0x30]
    r9 = v17259;

    // 0x180571826: sub r14, rcx
    r14 = t258;

    // 0x180571829: add rcx, rax
    rcx = v18771;

    // 0x18057182c: sub r14, rax
    r14 = v18805;

    // 0x180571840: mov r10, r11
    r10 = v18623;

    // 0x180571843: sub r14, rax
    r14 = v18821;

    // 0x180571850: add rdx, r14
    rdx = t259;

    // 0x18057185a: add rcx, rax
    rcx = v18863;

    // 0x18057186e: mov r11, r8
    r11 = v18694;

    // 0x180571871: add rax, rdx
    rax = v18881;

    // 0x1805718a1: add rcx, rdx
    rcx = v18926;

    // 0x1805718a4: imul rcx, rsi
    rcx = v18928;

    // 0x1805718bc: sub rdx, rsi
    rdx = v18940;

    // 0x1805718d1: sub rdx, rdi
    rdx = v18962;

    // 0x1805718e5: sub rdx, r8
    rdx = v18984;

    // 0x1805718f9: sub rdx, r9
    rdx = v19006;

    // 0x18057190d: add rax, rbx
    rax = v18537;

    // 0x180571913: add rax, rsi
    rax = v19058;

    // 0x180571916: add rax, rdi
    rax = v19066;

    // 0x180571919: add rax, r8
    rax = v19074;

    // 0x18057191c: add rax, r9
    rax = v19082;

    // 0x18057191f: add rax, r10
    rax = v19090;

    // 0x180571933: mov r12, r15
    r12 = v18708;

    // 0x18057193d: pop rbp
    rbp = v14404;

    // 0x180903201: mov rbp, rsp
    rbp = v19139;

    // 0x180903204: sub rsp, 0x390
    rsp = 0x7fff001feaa0;

    // 0x18090320b: mov r9, qword ptr [r12 + 0x78]
    r9 = v17953;

    // 0x180903210: mov r8, qword ptr [r12 + 0x170]
    r8 = v18700;

    // 0x18090323b: mov r15, qword ptr [r12 + 0x198]
    r15 = v18895;

    // 0x18090329b: add rdi, rbp
    rdi = v19151;

    // 0x1809032b8: imul rdi, r10
    rdi = v19289;

    // 0x1809032bc: add rax, rcx
    rax = v19167;

    // 0x1809032d3: mov r11, r8
    r11 = v19163;

    // 0x1809032e7: mov rdi, rcx
    rdi = v19327;

    // 0x1809032ea: mov r9, rcx
    r9 = v19327;

    // 0x1809032f4: mov rcx, rdi
    rcx = v19357;

    // 0x1809032fb: mov rdx, rdi
    rdx = v19357;

    // 0x18090330f: mov r8, r9
    r8 = v19348;

    // 0x180903319: mov rcx, r8
    rcx = v19397;

    // 0x180903320: mov r14, r8
    r14 = v19397;

    // 0x18090333e: mov r8, r9
    r8 = v19348;

    // 0x18090334c: mov rcx, r8
    rcx = v19466;

    // 0x180903353: mov rsi, r8
    rsi = v19466;

    // 0x180903371: mov rcx, r9
    rcx = v19511;

    // 0x180903378: mov r10, r9
    r10 = v19511;

    // 0x180903409: xor rdx, qword ptr [r12 + 0x120]
    rdx = t260;

    // 0x180903426: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180903432: mov rcx, qword ptr [r12]
    rcx = v18319;

    // 0x18090343d: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180903461: mov rcx, qword ptr [r12 + 0x38]
    rcx = v18332;

    // 0x18090346d: mov rcx, qword ptr [r12 + 0x80]
    rcx = v18177;

    // 0x18090347c: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x18090348b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x18090349a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809034a9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v18201;

    // 0x1809034b8: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1809034c7: mov rcx, qword ptr [r12 + 0x148]
    rcx = v13876;

    // 0x1809034d6: mov rdi, qword ptr [r12 + 0x140]
    rdi = v13868;

    // 0x1809034e5: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180903556: mov rcx, rdx
    rcx = v20002;

    // 0x180903584: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180903589: imul rcx, qword ptr [rbp - 0x200]
    rcx = v20010;

    // 0x1809035bf: mov r10, r8
    r10 = v20124;

    // 0x180903608: mov r14, r9
    r14 = v20248;

    // 0x18090366d: mov rsi, r14
    rsi = v20450;

    // 0x180903685: mov r8, rdx
    r8 = v20483;

    // 0x180903688: mov r14, qword ptr [rbp - 0x58]
    r14 = v19188;

    // 0x1809036a4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20124;

    // 0x180903730: mov r9, rdx
    r9 = v20757;

    // 0x180903733: xor r9, rdi
    r9 = v20764;

    // 0x18090373a: mov rcx, r9
    rcx = v20775;

    // 0x180903741: mov r8, r9
    r8 = v20775;

    // 0x180903748: shr r8, cl
    r8 = v20790;

    // 0x18090375f: mov r9, rdx
    r9 = v20757;

    // 0x180903762: xor r9, rdi
    r9 = v20822;

    // 0x180903769: mov rcx, r9
    rcx = v20833;

    // 0x180903770: mov rsi, r9
    rsi = v20833;

    // 0x180903777: shr rsi, cl
    rsi = v20848;

    // 0x18090379b: mov r9, rdx
    r9 = v20757;

    // 0x18090379e: xor r9, r8
    r9 = v20889;

    // 0x1809037a5: mov rcx, r9
    rcx = v20900;

    // 0x1809037ac: mov r10, r9
    r10 = v20900;

    // 0x1809037d7: xor rdx, r9
    rdx = v20956;

    // 0x1809037de: mov rcx, rdx
    rcx = v20965;

    // 0x1809037e5: mov r10, rdx
    r10 = v20965;

    // 0x18090383a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v20450;

    // 0x18090384c: mov r10, r13
    r10 = v19942;

    // 0x180903853: mov r9, r15
    r9 = v20041;

    // 0x18090385a: mov rdi, r15
    rdi = v20041;

    // 0x180903892: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20124;

    // 0x180903896: mov rcx, rdx
    rcx = v21273;

    // 0x180903914: mov rax, qword ptr [rbp - 0x30]
    rax = v20124;

    // 0x18090391e: mov rax, qword ptr [rbp - 0x10]
    rax = v20041;

    // 0x180903929: mov rax, qword ptr [rbp - 0x18]
    rax = v19942;

    // 0x18090399c: mov r12, qword ptr [rbp - 0x18]
    r12 = v19942;

    // 0x1809039a0: mov rsi, r12
    rsi = v21695;

    // 0x1809039a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20124;

    // 0x1809039b6: mov r11, qword ptr [rbp - 0x10]
    r11 = v20041;

    // 0x1809039ba: mov rcx, r11
    rcx = v21726;

    // 0x180903a13: mov rdx, r12
    rdx = v21695;

    // 0x180903a2a: mov r13, rdx
    r13 = v21891;

    // 0x180903a48: mov rsi, rdi
    rsi = v21941;

    // 0x180903a4b: xor rsi, rdx
    rsi = v21948;

    // 0x180903a52: mov rcx, rsi
    rcx = v21959;

    // 0x180903a59: mov r12, rsi
    r12 = v21959;

    // 0x180903a6d: mov r10, rdi
    r10 = v21941;

    // 0x180903a70: xor r10, r8
    r10 = v21988;

    // 0x180903a77: mov rcx, r10
    rcx = v21999;

    // 0x180903a7e: mov r11, r10
    r11 = v21999;

    // 0x180903ab0: mov r8, rdi
    r8 = v21941;

    // 0x180903ab3: xor r8, rsi
    r8 = v22066;

    // 0x180903aba: mov rcx, r8
    rcx = v22077;

    // 0x180903ac1: mov r10, r8
    r10 = v22077;

    // 0x180903aef: xor rdi, rdx
    rdi = v22140;

    // 0x180903af6: mov rcx, rdi
    rcx = v22149;

    // 0x180903afd: mov r8, rdi
    r8 = v22149;

    // 0x180903b40: mov r11, qword ptr [rbp - 0x58]
    r11 = v19188;

    // 0x180903bc8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v21106;

    // 0x180903bfe: mov rsi, rdi
    rsi = v22555;

    // 0x180903c01: xor rsi, rdx
    rsi = v22562;

    // 0x180903c08: mov rcx, rsi
    rcx = v22573;

    // 0x180903c0f: mov rax, rsi
    rax = v22573;

    // 0x180903c26: mov r9, rdi
    r9 = v22555;

    // 0x180903c29: xor r9, r8
    r9 = v22609;

    // 0x180903c30: mov rcx, r9
    rcx = v22620;

    // 0x180903c37: mov rsi, r9
    rsi = v22620;

    // 0x180903c59: mov r8, rdi
    r8 = v22555;

    // 0x180903c5c: xor r8, rdx
    r8 = v22671;

    // 0x180903c63: mov rcx, r8
    rcx = v22682;

    // 0x180903c6a: mov r10, r8
    r10 = v22682;

    // 0x180903ca5: xor rdi, rdx
    rdi = v22754;

    // 0x180903cac: mov rcx, rdi
    rcx = v22763;

    // 0x180903cb3: mov rsi, rdi
    rsi = v22763;

    // 0x180903d46: mov rdi, qword ptr [rbp - 0x18]
    rdi = v19942;

    // 0x180903d4a: mov rax, rdi
    rax = v23033;

    // 0x180903d51: mov r14, qword ptr [rbp - 0x10]
    r14 = v20041;

    // 0x180903d55: mov rcx, r14
    rcx = v23044;

    // 0x180903d63: mov rax, rdi
    rax = v23033;

    // 0x180903d6a: mov rcx, r14
    rcx = v23044;

    // 0x180903d82: mov r13, rdi
    r13 = v23111;

    // 0x180903d94: mov rdi, qword ptr [rbp - 0x30]
    rdi = v20124;

    // 0x180903d98: mov rsi, rdi
    rsi = v23136;

    // 0x180903db2: mov r12d, r8d
    r12 = 0x0;

    // 0x180903dc2: mov rsi, rdi
    rsi = v23136;

    // 0x180903dc5: mov r15, rdi
    r15 = v23136;

    // 0x180903e2f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v21873;

    // 0x180903e3c: mov r11, rcx
    r11 = v23369;

    // 0x180903e52: mov r9, rdi
    r9 = v23389;

    // 0x180903e55: xor r9, r8
    r9 = v23396;

    // 0x180903e5c: mov rcx, r9
    rcx = v23407;

    // 0x180903e63: mov rsi, r9
    rsi = v23407;

    // 0x180903e70: xor al, dl
    rax = 0x1;

    // 0x180903e75: imul rsi, r8
    rsi = 0xb61ece1bf0f39991;

    // 0x180903e83: mov r8, rdi
    r8 = v23389;

    // 0x180903e86: xor r8, rdx
    r8 = v23461;

    // 0x180903e8d: mov rcx, r8
    rcx = v23472;

    // 0x180903e94: mov r9, r8
    r9 = v23472;

    // 0x180903ea8: movabs rbx, 0xc67346b663955d35
    rbx = 0xc67346b663955d35;

    // 0x180903eb2: mov r8, rdi
    r8 = v23389;

    // 0x180903eb5: xor r8, rbx
    r8 = v23519;

    // 0x180903ebc: mov rcx, r8
    rcx = v23530;

    // 0x180903ec3: mov rdx, r8
    rdx = v23530;

    // 0x180903ed7: xor r10, r9
    r10 = 0x9da3ac8a5bc22e33;

    // 0x180903ee4: movabs r8, 0xb12e4ce5647534d1
    r8 = 0xb12e4ce5647534d1;

    // 0x180903eee: xor rdi, r8
    rdi = v23586;

    // 0x180903ef1: imul rdi, r8
    rdi = 0x75945cd699ef92a1;

    // 0x180903ef5: mov rcx, rdi
    rcx = v23595;

    // 0x180903efc: mov r9, rdi
    r9 = v23595;

    // 0x180903f13: or rcx, r10
    rcx = 0x9ff3edcadbf3ef7b;

    // 0x180903f1d: xor r9, rsi
    r9 = 0x5800f81bf535409;

    // 0x180903f2d: or rdx, rcx
    rdx = 0xdff3edcedbffffff;

    // 0x18040666d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x180406672;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee7f = t268;
    *(uint8_t*)0x7fff001fee7e = t269;
    *(uint8_t*)0x7fff001fee7d = t270;
    *(uint8_t*)0x7fff001fee7c = t271;
    *(uint8_t*)0x7fff001fee7b = t272;
    *(uint8_t*)0x7fff001fee7a = t273;
    *(uint8_t*)0x7fff001fee79 = t274;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001feebf = t282;
    *(uint8_t*)0x7fff001feebe = t283;
    *(uint8_t*)0x7fff001feebd = t284;
    *(uint8_t*)0x7fff001feebc = t285;
    *(uint8_t*)0x7fff001feebb = t286;
    *(uint8_t*)0x7fff001feeba = t287;
    *(uint8_t*)0x7fff001feeb9 = t288;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t289;
    *(uint8_t*)0x7fff001feec6 = t290;
    *(uint8_t*)0x7fff001feec5 = t291;
    *(uint8_t*)0x7fff001feec4 = t292;
    *(uint8_t*)0x7fff001feec3 = t293;
    *(uint8_t*)0x7fff001feec2 = t294;
    *(uint8_t*)0x7fff001feec1 = t295;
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
    *(uint8_t*)0x7fff001feee7 = t296;
    *(uint8_t*)0x7fff001feee6 = t297;
    *(uint8_t*)0x7fff001feee5 = t298;
    *(uint8_t*)0x7fff001feee4 = t299;
    *(uint8_t*)0x7fff001feee3 = t300;
    *(uint8_t*)0x7fff001feee2 = t301;
    *(uint8_t*)0x7fff001feee1 = t302;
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
    *(uint8_t*)0x7fff001feeff = t303;
    *(uint8_t*)0x7fff001feefe = t304;
    *(uint8_t*)0x7fff001feefd = t305;
    *(uint8_t*)0x7fff001feefc = t306;
    *(uint8_t*)0x7fff001feefb = t307;
    *(uint8_t*)0x7fff001feefa = t308;
    *(uint8_t*)0x7fff001feef9 = t309;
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
    *(uint8_t*)0x7fff001fef0f = t310;
    *(uint8_t*)0x7fff001fef0e = t311;
    *(uint8_t*)0x7fff001fef0d = t312;
    *(uint8_t*)0x7fff001fef0c = t313;
    *(uint8_t*)0x7fff001fef0b = t314;
    *(uint8_t*)0x7fff001fef0a = t315;
    *(uint8_t*)0x7fff001fef09 = t316;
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
    *(uint8_t*)0x7fff001fef37 = t317;
    *(uint8_t*)0x7fff001fef36 = t318;
    *(uint8_t*)0x7fff001fef35 = t319;
    *(uint8_t*)0x7fff001fef34 = t320;
    *(uint8_t*)0x7fff001fef33 = t321;
    *(uint8_t*)0x7fff001fef32 = t322;
    *(uint8_t*)0x7fff001fef31 = t323;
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
    *(uint8_t*)0x7fff001fef67 = t324;
    *(uint8_t*)0x7fff001fef66 = t325;
    *(uint8_t*)0x7fff001fef65 = t326;
    *(uint8_t*)0x7fff001fef64 = t327;
    *(uint8_t*)0x7fff001fef63 = t328;
    *(uint8_t*)0x7fff001fef62 = t329;
    *(uint8_t*)0x7fff001fef61 = t330;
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
    *(uint8_t*)0x7fff001fef7f = t331;
    *(uint8_t*)0x7fff001fef7e = t332;
    *(uint8_t*)0x7fff001fef7d = t333;
    *(uint8_t*)0x7fff001fef7c = t334;
    *(uint8_t*)0x7fff001fef7b = t335;
    *(uint8_t*)0x7fff001fef7a = t336;
    *(uint8_t*)0x7fff001fef79 = t337;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t338;
    *(uint8_t*)0x7fff001fefbe = t339;
    *(uint8_t*)0x7fff001fefbd = t340;
    *(uint8_t*)0x7fff001fefbc = t341;
    *(uint8_t*)0x7fff001fefbb = t342;
    *(uint8_t*)0x7fff001fefba = t343;
    *(uint8_t*)0x7fff001fefb9 = t344;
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

    // 0x18040667c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814ece11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814ece22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180434f11: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180434f20: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x180434f2c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t345;
    *(uint8_t*)0x7fff001fed1e = t346;
    *(uint8_t*)0x7fff001fed1d = t347;
    *(uint8_t*)0x7fff001fed1c = t348;
    *(uint8_t*)0x7fff001fed1b = t349;
    *(uint8_t*)0x7fff001fed1a = t350;
    *(uint8_t*)0x7fff001fed19 = t351;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x180434f38: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x180434f44: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x180434f53: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t359;
    *(uint8_t*)0x7fff001fed0e = t360;
    *(uint8_t*)0x7fff001fed0d = t361;
    *(uint8_t*)0x7fff001fed0c = t362;
    *(uint8_t*)0x7fff001fed0b = t363;
    *(uint8_t*)0x7fff001fed0a = t364;
    *(uint8_t*)0x7fff001fed09 = t365;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x180434f79: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x22a38b4f0d3b253f;

    // 0x180434f8c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x22a38b4f0d3b2540;

    // 0x180434f99: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2901;

    // 0x180434fa5: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2916;

    // 0x180434fb9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2899;

    // 0x180434fd5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t366;
    *(uint8_t*)0x7fff001fed06 = t367;
    *(uint8_t*)0x7fff001fed05 = t368;
    *(uint8_t*)0x7fff001fed04 = t369;
    *(uint8_t*)0x7fff001fed03 = t370;
    *(uint8_t*)0x7fff001fed02 = t371;
    *(uint8_t*)0x7fff001fed01 = t372;
    *(uint64_t*)0x7fff001fed00 = v2969;

    // 0x180434fee: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t373;
    *(uint8_t*)0x7fff001fed96 = t374;
    *(uint8_t*)0x7fff001fed95 = t375;
    *(uint8_t*)0x7fff001fed94 = t376;
    *(uint8_t*)0x7fff001fed93 = t377;
    *(uint8_t*)0x7fff001fed92 = t378;
    *(uint8_t*)0x7fff001fed91 = t379;
    *(uint64_t*)0x7fff001fed90 = v3002;

    // 0x180434ffd: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x1804350d5: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3160;

    // 0x1804350ec: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t380;
    *(uint8_t*)0x7fff001fedae = t381;
    *(uint8_t*)0x7fff001fedad = t382;
    *(uint8_t*)0x7fff001fedac = t383;
    *(uint8_t*)0x7fff001fedab = t384;
    *(uint8_t*)0x7fff001fedaa = t385;
    *(uint8_t*)0x7fff001feda9 = t386;
    *(uint64_t*)0x7fff001feda8 = v3269;

    // 0x180435135: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435142: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3375;

    // 0x18043516b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3422;

    // 0x180435176: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3439;

    // 0x18043518d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3461;

    // 0x18043519d: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1804351a4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3489;

    // 0x1804351ab: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1804351b9: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3542;

    // 0x1804351d7: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1804352f5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3969;

    // 0x180435333: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xffc00008;

    // 0x18043533f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4053;

    // 0x18043535c: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x18043538d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4190;

    // 0x18043539b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4210;

    // 0x1804353c9: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804353d6: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804353ea: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4229;

    // 0x1804353f4: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043540f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043541d: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435442: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043544f: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435478: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v4591;

    // 0x180435481: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v4610;

    // 0x180435490: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435499: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804354ac: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4683;

    // 0x1804354c2: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804354ca: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804354df: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804354f4: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4830;

    // 0x180435624: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5218;

    // 0x180435634: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v5240;

    // 0x18043565e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5270;

    // 0x18043576d: cmp rdx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v5612;

    // 0x180435785: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3032;

    // 0x18043578c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5674;

    // 0x180435790: cmp rdx, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = v5674;

    // 0x1804357a1: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5702;

    // 0x1804358b0: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v6049;

    // 0x1804358f4: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v6144;

    // 0x18043591b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6185;

    // 0x18043595b: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6260;

    // 0x18043596d: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v6286;

    // 0x18043599b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6346;

    // 0x1804359a3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6359;

    // 0x1804359aa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6372;

    // 0x180435a84: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6626;

    // 0x180435ad1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x846bffccaccb8a23;

    // 0x180435afe: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6743;

    // 0x180435b72: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v6909;

    // 0x180435b9b: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435ba3: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180435bcf: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435c1f: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435c27: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180435c57: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435c80: cmp qword ptr [rbp - 0xd8], 0
    *(bytes<0>*)<sym> = v6049;

    // 0x180435c95: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7408;

    // 0x180435cdb: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180435ce2: cmp rdi, rdx
    *(bytes<0>*)<sym> = v7495;

    // 0x180435d28: cmp r9, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180435d2f: cmp r8, rsi
    *(bytes<0>*)<sym> = v7587;

    // 0x180435d86: mov qword ptr [r14], r12
    *(uint64_t*)0x7fff001fee40 = v6909;

    // 0x180435d89: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t387;
    *(uint8_t*)0x7fff001fee7e = t388;
    *(uint8_t*)0x7fff001fee7d = t389;
    *(uint8_t*)0x7fff001fee7c = t390;
    *(uint8_t*)0x7fff001fee7b = t391;
    *(uint8_t*)0x7fff001fee7a = t392;
    *(uint8_t*)0x7fff001fee79 = t393;
    *(uint64_t*)0x7fff001fee78 = v7786;

    // 0x180435dab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7831;

    // 0x180435e17: cmp r8d, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435e35: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180435ead: cmp rdx, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = v8150;

    // 0x180435ec1: mov qword ptr [r14 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t394;
    *(uint8_t*)0x7fff001feebe = t395;
    *(uint8_t*)0x7fff001feebd = t396;
    *(uint8_t*)0x7fff001feebc = t397;
    *(uint8_t*)0x7fff001feebb = t398;
    *(uint8_t*)0x7fff001feeba = t399;
    *(uint8_t*)0x7fff001feeb9 = t400;
    *(uint64_t*)0x7fff001feeb8 = v7965;

    // 0x180435f3d: mov qword ptr [rbx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t401;
    *(uint8_t*)0x7fff001feec6 = t402;
    *(uint8_t*)0x7fff001feec5 = t403;
    *(uint8_t*)0x7fff001feec4 = t404;
    *(uint8_t*)0x7fff001feec3 = t405;
    *(uint8_t*)0x7fff001feec2 = t406;
    *(uint8_t*)0x7fff001feec1 = t407;
    *(uint64_t*)0x7fff001feec0 = v8404;

    // 0x180435fc4: mov qword ptr [rbx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t408;
    *(uint8_t*)0x7fff001fef0e = t409;
    *(uint8_t*)0x7fff001fef0d = t410;
    *(uint8_t*)0x7fff001fef0c = t411;
    *(uint8_t*)0x7fff001fef0b = t412;
    *(uint8_t*)0x7fff001fef0a = t413;
    *(uint8_t*)0x7fff001fef09 = t414;
    *(uint64_t*)0x7fff001fef08 = v8643;

    // 0x180436096: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t415;
    *(uint8_t*)0x7fff001fef66 = t416;
    *(uint8_t*)0x7fff001fef65 = t417;
    *(uint8_t*)0x7fff001fef64 = t418;
    *(uint8_t*)0x7fff001fef63 = t419;
    *(uint8_t*)0x7fff001fef62 = t420;
    *(uint8_t*)0x7fff001fef61 = t421;
    *(uint64_t*)0x7fff001fef60 = v8857;

    // 0x1804360b0: mov qword ptr [r12 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v8892;

    // 0x1804360cb: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8929;

    // 0x1804360e0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x48;
    *(uint8_t*)0x7fff001fefe6 = 0xa9;
    *(uint8_t*)0x7fff001fefe5 = 0x98;
    *(uint8_t*)0x7fff001fefe4 = 0xa1;
    *(uint8_t*)0x7fff001fefe3 = 0xa4;
    *(uint8_t*)0x7fff001fefe2 = 0x34;
    *(uint8_t*)0x7fff001fefe1 = 0x74;
    *(uint64_t*)0x7fff001fefe0 = v8950;

    // 0x180438e77: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v9033;

    // 0x180438e86: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9060;

    // 0x180438e92: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t429;
    *(uint8_t*)0x7fff001fed8e = t430;
    *(uint8_t*)0x7fff001fed8d = t431;
    *(uint8_t*)0x7fff001fed8c = t432;
    *(uint8_t*)0x7fff001fed8b = t433;
    *(uint8_t*)0x7fff001fed8a = t434;
    *(uint8_t*)0x7fff001fed89 = t435;
    *(uint64_t*)0x7fff001fed88 = v9073;

    // 0x180438e9e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t436;
    *(uint8_t*)0x7fff001fedb6 = t437;
    *(uint8_t*)0x7fff001fedb5 = t438;
    *(uint8_t*)0x7fff001fedb4 = t439;
    *(uint8_t*)0x7fff001fedb3 = t440;
    *(uint8_t*)0x7fff001fedb2 = t441;
    *(uint8_t*)0x7fff001fedb1 = t442;
    *(uint64_t*)0x7fff001fedb0 = v9086;

    // 0x180438ec3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4757377a9fce78d;

    // 0x180438eca: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v9127;

    // 0x180438edd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4757377a9fce78e;

    // 0x180438f14: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9195;

    // 0x180438f2d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t443;
    *(uint8_t*)0x7fff001fece6 = t444;
    *(uint8_t*)0x7fff001fece5 = t445;
    *(uint8_t*)0x7fff001fece4 = t446;
    *(uint8_t*)0x7fff001fece3 = t447;
    *(uint8_t*)0x7fff001fece2 = t448;
    *(uint8_t*)0x7fff001fece1 = t449;
    *(uint64_t*)0x7fff001fece0 = v9230;

    // 0x180438f45: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t450;
    *(uint8_t*)0x7fff001fed86 = t451;
    *(uint8_t*)0x7fff001fed85 = t452;
    *(uint8_t*)0x7fff001fed84 = t453;
    *(uint8_t*)0x7fff001fed83 = t454;
    *(uint8_t*)0x7fff001fed82 = t455;
    *(uint8_t*)0x7fff001fed81 = t456;
    *(uint64_t*)0x7fff001fed80 = v9245;

    // 0x180438f54: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t457;
    *(uint8_t*)0x7fff001fee06 = t458;
    *(uint8_t*)0x7fff001fee05 = t459;
    *(uint8_t*)0x7fff001fee04 = t460;
    *(uint8_t*)0x7fff001fee03 = t461;
    *(uint8_t*)0x7fff001fee02 = t462;
    *(uint8_t*)0x7fff001fee01 = t463;
    *(uint64_t*)0x7fff001fee00 = v9258;

    // 0x180438f60: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v9271;

    // 0x180438f6c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t471;
    *(uint8_t*)0x7fff001fecd6 = t472;
    *(uint8_t*)0x7fff001fecd5 = t473;
    *(uint8_t*)0x7fff001fecd4 = t474;
    *(uint8_t*)0x7fff001fecd3 = t475;
    *(uint8_t*)0x7fff001fecd2 = t476;
    *(uint8_t*)0x7fff001fecd1 = t477;
    *(uint64_t*)0x7fff001fecd0 = v9284;

    // 0x180438f7b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t478;
    *(uint8_t*)0x7fff001fecce = t479;
    *(uint8_t*)0x7fff001feccd = t480;
    *(uint8_t*)0x7fff001feccc = t481;
    *(uint8_t*)0x7fff001feccb = t482;
    *(uint8_t*)0x7fff001fecca = t483;
    *(uint8_t*)0x7fff001fecc9 = t484;
    *(uint64_t*)0x7fff001fecc8 = v9297;

    // 0x180438f8a: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v9310;

    // 0x180438f99: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t485;
    *(uint8_t*)0x7fff001fecee = t486;
    *(uint8_t*)0x7fff001feced = t487;
    *(uint8_t*)0x7fff001fecec = t488;
    *(uint8_t*)0x7fff001feceb = t489;
    *(uint8_t*)0x7fff001fecea = t490;
    *(uint8_t*)0x7fff001fece9 = t491;
    *(uint64_t*)0x7fff001fece8 = v9323;

    // 0x180438fa8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9336;

    // 0x180438fb7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9349;

    // 0x180438fc6: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9362;

    // 0x180438fd5: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9375;

    // 0x180438fe4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9388;

    // 0x180438ff0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9401;

    // 0x180438ffc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9414;

    // 0x180439000: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v8662;

    // 0x180439045: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9212;

    // 0x18043906c: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x60;

    // 0x180439083: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804390b0: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x77df0b21008d27a8;

    // 0x1804390b6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9650;

    // 0x1804390c7: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8a8ca986496bfe7e;

    // 0x1804390e7: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8a8ca986496bfe7d;

    // 0x1804390f3: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9698;

    // 0x180439127: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x31ce32c;

    // 0x180439140: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x22cc886;

    // 0x18043916a: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v9872;

    // 0x1804391af: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fed50 = v9940;

    // 0x180439239: mov qword ptr [r9 + rax], rsi
    *(uint64_t*)0x7fff001fed50 = v10083;

    // 0x180439271: mov qword ptr [r9 + rax], rcx
    *(uint64_t*)0x7fff001fed50 = v9940;

    // 0x1804392a9: movups xmmword ptr [r9 + rax], xmm1
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1804392d1: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v9920;

    // 0x180439309: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v9161;

    // 0x180439386: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v10490;

    // 0x180439392: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v10513;

    // 0x1804393ad: mov qword ptr [r11 + r10], rsi
    *(uint64_t*)0x7fff001fed50 = v10083;

    // 0x1804393bc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v10559;

    // 0x1804393c3: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v10578;

    // 0x1804393f9: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v10632;

    // 0x180439452: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10766;

    // 0x180439459: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10785;

    // 0x18043946b: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed50 = v10806;

    // 0x180439476: lea eax, [rsi + 8]
    *(bytes<0>*)<sym> = t492;

    // 0x180439479: and eax, 0x7fffff
    *(bytes<0>*)<sym> = t493;

    // 0x18043948a: cmp eax, 8
    *(bytes<0>*)<sym> = t494;

    // 0x180439491: add ecx, esi
    *(bytes<0>*)<sym> = t495;

    // 0x1804394a7: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t496;

    // 0x1804394b1: and r11d, esi
    *(bytes<0>*)<sym> = t497;

    // 0x1804394b4: add r11d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x1804394f5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t499;
    *(uint8_t*)0x7fff001fedd6 = t500;
    *(uint8_t*)0x7fff001fedd5 = t501;
    *(uint8_t*)0x7fff001fedd4 = t502;
    *(uint8_t*)0x7fff001fedd3 = t503;
    *(uint8_t*)0x7fff001fedd2 = t504;
    *(uint8_t*)0x7fff001fedd1 = t505;
    *(uint64_t*)0x7fff001fedd0 = v10993;

    // 0x18043951a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11027;

    // 0x18043952b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v9640;

    // 0x180439567: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v9680;

    // 0x1804395c6: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t506;
    *(uint8_t*)0x7fff001fed1e = t507;
    *(uint8_t*)0x7fff001fed1d = t508;
    *(uint8_t*)0x7fff001fed1c = t509;
    *(uint8_t*)0x7fff001fed1b = t510;
    *(uint8_t*)0x7fff001fed1a = t511;
    *(uint8_t*)0x7fff001fed19 = t512;
    *(uint64_t*)0x7fff001fed18 = v11226;

    // 0x18043964a: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v11379;

    // 0x180439659: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v11406;

    // 0x18043966d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x901246ab25dc330f;

    // 0x1804396b4: movups xmmword ptr [rcx + r12], xmm1
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x1804396cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x438f8b9841cc4d9;

    // 0x1804396e6: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180439718: movups xmmword ptr [rcx + rbx], xmm1
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x180439738: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2a2c33d1f58862d5;

    // 0x180439747: mov dword ptr [rbp - 0x94], esi
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1804397ae: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v11787;

    // 0x1804397c7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v11815;

    // 0x1804397e9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb2e6791eb7e15004;

    // 0x18043982d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x54c3f843cb2d62aa;

    // 0x180439837: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v11945;

    // 0x18043984b: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v11725;

    // 0x180439886: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd88f08627be8eb61;

    // 0x1804398e1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12157;

    // 0x18043996d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12318;

    // 0x180439985: cmp rdi, rax
    *(bytes<0>*)<sym> = t513;

    // 0x1804399c8: cmp rdi, rax
    *(bytes<0>*)<sym> = t514;

    // 0x1804399cf: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t515;
    *(uint8_t*)0x7fff001fee2e = t515;

    // 0x180439a0f: cmp rdi, rax
    *(bytes<0>*)<sym> = t516;

    // 0x180439a16: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t517;
    *(uint8_t*)0x7fff001fee2f = t517;

    // 0x180439a49: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t518;
    *(uint8_t*)0x7fff001fed36 = t519;
    *(uint8_t*)0x7fff001fed35 = t520;
    *(uint8_t*)0x7fff001fed34 = t521;
    *(uint8_t*)0x7fff001fed33 = t522;
    *(uint8_t*)0x7fff001fed32 = t523;
    *(uint8_t*)0x7fff001fed31 = t524;
    *(uint64_t*)0x7fff001fed30 = v12561;

    // 0x180439a56: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v12231;

    // 0x180439a60: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v12335;

    // 0x180439ad2: mov eax, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x180439adb: movzx eax, al
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x180439ae0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12756;

    // 0x180439b0d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12809;

    // 0x180439b25: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x96b6371f52f070aa;

    // 0x180439b2c: mov dword ptr [rbp - 0x8c], r14d
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180439b67: mov qword ptr [r9 + rcx], r12
    *(uint64_t*)0x7fff001fed50 = v12905;

    // 0x180439b7f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x263a3965bb3f3e6e;

    // 0x180439bc4: mov qword ptr [r12 + r9], rcx
    *(uint8_t*)0x7fff001fed57 = t528;
    *(uint8_t*)0x7fff001fed56 = t529;
    *(uint8_t*)0x7fff001fed55 = t530;
    *(uint8_t*)0x7fff001fed54 = t531;
    *(uint8_t*)0x7fff001fed53 = t532;
    *(uint8_t*)0x7fff001fed52 = t533;
    *(uint8_t*)0x7fff001fed51 = t534;
    *(uint64_t*)0x7fff001fed50 = v12992;

    // 0x180439be7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5164e1af97991a0e;

    // 0x180439c5f: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v13190;

    // 0x180439c69: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13212;

    // 0x180439c8c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13253;

    // 0x180439cc7: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v13220;

    // 0x180439ccb: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t535;
    *(uint8_t*)0x7fff001fee7e = t536;
    *(uint8_t*)0x7fff001fee7d = t537;
    *(uint8_t*)0x7fff001fee7c = t538;
    *(uint8_t*)0x7fff001fee7b = t539;
    *(uint8_t*)0x7fff001fee7a = t540;
    *(uint8_t*)0x7fff001fee79 = t541;
    *(uint64_t*)0x7fff001fee78 = v13327;

    // 0x180439d3c: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t542;
    *(uint8_t*)0x7fff001feebe = t543;
    *(uint8_t*)0x7fff001feebd = t544;
    *(uint8_t*)0x7fff001feebc = t545;
    *(uint8_t*)0x7fff001feebb = t546;
    *(uint8_t*)0x7fff001feeba = t547;
    *(uint8_t*)0x7fff001feeb9 = t548;
    *(uint64_t*)0x7fff001feeb8 = v13491;

    // 0x180439d59: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t549;
    *(uint8_t*)0x7fff001feec6 = t550;
    *(uint8_t*)0x7fff001feec5 = t551;
    *(uint8_t*)0x7fff001feec4 = t552;
    *(uint8_t*)0x7fff001feec3 = t553;
    *(uint8_t*)0x7fff001feec2 = t554;
    *(uint8_t*)0x7fff001feec1 = t555;
    *(uint64_t*)0x7fff001feec0 = v13526;

    // 0x180439d79: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t556;
    *(uint8_t*)0x7fff001fef0e = t557;
    *(uint8_t*)0x7fff001fef0d = t558;
    *(uint8_t*)0x7fff001fef0c = t559;
    *(uint8_t*)0x7fff001fef0b = t560;
    *(uint8_t*)0x7fff001fef0a = t561;
    *(uint8_t*)0x7fff001fef09 = t562;
    *(uint64_t*)0x7fff001fef08 = v13561;

    // 0x180439dbe: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t563;
    *(uint8_t*)0x7fff001fef36 = t564;
    *(uint8_t*)0x7fff001fef35 = t565;
    *(uint8_t*)0x7fff001fef34 = t566;
    *(uint8_t*)0x7fff001fef33 = t567;
    *(uint8_t*)0x7fff001fef32 = t568;
    *(uint8_t*)0x7fff001fef31 = t569;
    *(uint64_t*)0x7fff001fef30 = v13650;

    // 0x180439e3f: movzx ebx, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x180439e6b: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13868;

    // 0x180439e73: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v13876;

    // 0x180439ed5: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v13961;

    // 0x180439edd: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v13974;

    // 0x180439f1d: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v14047;

    // 0x180439fad: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14188;

    // 0x1805709aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t572;
    *(uint8_t*)0x7fff001fee36 = t573;
    *(uint8_t*)0x7fff001fee35 = t574;
    *(uint8_t*)0x7fff001fee34 = t575;
    *(uint8_t*)0x7fff001fee33 = t576;
    *(uint8_t*)0x7fff001fee32 = t577;
    *(uint8_t*)0x7fff001fee31 = t578;
    *(uint64_t*)0x7fff001fee30 = v14404;

    // 0x1805709b9: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v14431;

    // 0x1805709ca: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t579;
    *(uint8_t*)0x7fff001fedce = t580;
    *(uint8_t*)0x7fff001fedcd = t581;
    *(uint8_t*)0x7fff001fedcc = t582;
    *(uint8_t*)0x7fff001fedcb = t583;
    *(uint8_t*)0x7fff001fedca = t584;
    *(uint8_t*)0x7fff001fedc9 = t585;
    *(uint64_t*)0x7fff001fedc8 = v14446;

    // 0x1805709ed: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x197ce33e33652875;

    // 0x1805709f0: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180570a01: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x197ce33e33652876;

    // 0x180570a35: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v14537;

    // 0x180570a4b: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t586;
    *(uint8_t*)0x7fff001fecfe = t587;
    *(uint8_t*)0x7fff001fecfd = t588;
    *(uint8_t*)0x7fff001fecfc = t589;
    *(uint8_t*)0x7fff001fecfb = t590;
    *(uint8_t*)0x7fff001fecfa = t591;
    *(uint8_t*)0x7fff001fecf9 = t592;
    *(uint64_t*)0x7fff001fecf8 = v14570;

    // 0x180570a5a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t593;
    *(uint8_t*)0x7fff001fecee = t594;
    *(uint8_t*)0x7fff001feced = t595;
    *(uint8_t*)0x7fff001fecec = t596;
    *(uint8_t*)0x7fff001feceb = t597;
    *(uint8_t*)0x7fff001fecea = t598;
    *(uint8_t*)0x7fff001fece9 = t599;
    *(uint64_t*)0x7fff001fece8 = v14583;

    // 0x180570a69: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t600;
    *(uint8_t*)0x7fff001fecde = t601;
    *(uint8_t*)0x7fff001fecdd = t602;
    *(uint8_t*)0x7fff001fecdc = t603;
    *(uint8_t*)0x7fff001fecdb = t604;
    *(uint8_t*)0x7fff001fecda = t605;
    *(uint8_t*)0x7fff001fecd9 = t606;
    *(uint64_t*)0x7fff001fecd8 = v14596;

    // 0x180570a78: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t607;
    *(uint8_t*)0x7fff001fece6 = t608;
    *(uint8_t*)0x7fff001fece5 = t609;
    *(uint8_t*)0x7fff001fece4 = t610;
    *(uint8_t*)0x7fff001fece3 = t611;
    *(uint8_t*)0x7fff001fece2 = t612;
    *(uint8_t*)0x7fff001fece1 = t613;
    *(uint64_t*)0x7fff001fece0 = v14609;

    // 0x180570a87: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t614;
    *(uint8_t*)0x7fff001fee0e = t615;
    *(uint8_t*)0x7fff001fee0d = t616;
    *(uint8_t*)0x7fff001fee0c = t617;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v14622;

    // 0x180570a93: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14635;

    // 0x180570aa2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14648;

    // 0x180570ab1: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14661;

    // 0x180570b0b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xcc;
    *(uint8_t*)0x7fff001fecf6 = 0x98;
    *(uint8_t*)0x7fff001fecf5 = 0x63;
    *(uint8_t*)0x7fff001fecf4 = 0x84;
    *(uint8_t*)0x7fff001fecf3 = 0x9c;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0xbe;
    *(uint64_t*)0x7fff001fecf0 = v14733;

    // 0x180570b29: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v14771;

    // 0x180570b31: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xcc;
    *(uint8_t*)0x7fff001fed06 = 0x98;
    *(uint8_t*)0x7fff001fed05 = 0xe3;
    *(uint8_t*)0x7fff001fed04 = 0x83;
    *(uint8_t*)0x7fff001fed03 = 0x9c;
    *(uint8_t*)0x7fff001fed02 = 0xcf;
    *(uint8_t*)0x7fff001fed01 = 0xae;
    *(uint64_t*)0x7fff001fed00 = v14786;

    // 0x180570b45: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v14801;

    // 0x180570b69: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180570b73: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180570b84: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v14919;

    // 0x180570b99: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t621;
    *(uint8_t*)0x7fff001fed36 = t622;
    *(uint8_t*)0x7fff001fed35 = t623;
    *(uint8_t*)0x7fff001fed34 = t624;
    *(uint8_t*)0x7fff001fed33 = t625;
    *(uint8_t*)0x7fff001fed32 = t626;
    *(uint8_t*)0x7fff001fed31 = t627;
    *(uint64_t*)0x7fff001fed30 = v14444;

    // 0x180570bad: cmp rdx, 8
    *(bytes<0>*)<sym> = t628;

    // 0x180570bb1: adc eax, 0
    *(bytes<0>*)<sym> = t629;

    // 0x180570bcf: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xfa37559e3ddf705d;

    // 0x180570bd2: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180570be2: cmp rbx, r9
    *(bytes<0>*)<sym> = 0xfa37559e3ddf705e;

    // 0x180570c03: cmp rdi, r14
    *(bytes<0>*)<sym> = t630;

    // 0x180570c06: adc r9d, 0
    *(bytes<0>*)<sym> = t631;

    // 0x180570c24: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t632;
    *(uint8_t*)0x7fff001fee16 = t633;
    *(uint8_t*)0x7fff001fee15 = t634;
    *(uint8_t*)0x7fff001fee14 = t635;
    *(uint8_t*)0x7fff001fee13 = t636;
    *(uint8_t*)0x7fff001fee12 = t637;
    *(uint8_t*)0x7fff001fee11 = t638;
    *(uint64_t*)0x7fff001fee10 = v15136;

    // 0x180570c34: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbdf78ac9e30bb66c;

    // 0x180570c3b: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15172;

    // 0x180570c6d: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v15130;

    // 0x180570c7e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v15266;

    // 0x180570c99: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v15291;

    // 0x180570cbc: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v15325;

    // 0x180570ced: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15385;

    // 0x180570d1b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15445;

    // 0x180570d39: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15475;

    // 0x180570d6a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v15535;

    // 0x180570d8f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint64_t*)0x7fff001fede8 = v15573;

    // 0x180570e38: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v13335;

    // 0x180570ee7: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v15978;

    // 0x180570f3d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88b84095a6e93db9;

    // 0x180570f84: mov dword ptr [r11 + r12], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x180570f8b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16154;

    // 0x180571015: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x87;
    *(uint8_t*)0x7fff001fedd6 = 0x2b;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0x6d;
    *(uint64_t*)0x7fff001fedd0 = v14459;

    // 0x180571022: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16345;

    // 0x18057103a: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v16377;

    // 0x180571075: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v16441;

    // 0x180571096: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v16481;

    // 0x1805710af: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v16505;

    // 0x1805710e2: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xe8;
    *(uint8_t*)0x7fff001fed16 = 0xdd;
    *(uint8_t*)0x7fff001fed15 = 0x32;
    *(uint8_t*)0x7fff001fed14 = 0xc3;
    *(uint8_t*)0x7fff001fed13 = 0x20;
    *(uint8_t*)0x7fff001fed12 = 0xc9;
    *(uint8_t*)0x7fff001fed11 = 0x19;
    *(uint64_t*)0x7fff001fed10 = v16576;

    // 0x18057117c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16757;

    // 0x180571194: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t639;
    *(uint8_t*)0x7fff001fed46 = t640;
    *(uint8_t*)0x7fff001fed45 = t641;
    *(uint8_t*)0x7fff001fed44 = t642;
    *(uint8_t*)0x7fff001fed43 = t643;
    *(uint8_t*)0x7fff001fed42 = t644;
    *(uint8_t*)0x7fff001fed41 = t645;
    *(uint64_t*)0x7fff001fed40 = v16783;

    // 0x1805711e5: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x180571200: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t646;
    *(uint8_t*)0x7fff001fed4e = t647;
    *(uint8_t*)0x7fff001fed4d = t648;
    *(uint8_t*)0x7fff001fed4c = t649;
    *(uint8_t*)0x7fff001fed4b = t650;
    *(uint8_t*)0x7fff001fed4a = t651;
    *(uint8_t*)0x7fff001fed49 = t652;
    *(uint64_t*)0x7fff001fed48 = v16894;

    // 0x180571207: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t653;
    *(uint8_t*)0x7fff001fee2f = t653;

    // 0x18057123e: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x180571259: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t654;
    *(uint8_t*)0x7fff001fed56 = t655;
    *(uint8_t*)0x7fff001fed55 = t656;
    *(uint8_t*)0x7fff001fed54 = t657;
    *(uint8_t*)0x7fff001fed53 = t658;
    *(uint8_t*)0x7fff001fed52 = t659;
    *(uint8_t*)0x7fff001fed51 = t660;
    *(uint64_t*)0x7fff001fed50 = v16999;

    // 0x180571264: mov byte ptr [rbp - 5], r8b
    *(uint8_t*)0x7fff001fee2b = t661;
    *(uint8_t*)0x7fff001fee2b = t661;

    // 0x1805712a2: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint64_t*)0x7fff001ff15e = v17065;

    // 0x1805712b0: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t662;
    *(uint8_t*)0x7fff001fed2e = t663;
    *(uint8_t*)0x7fff001fed2d = t664;
    *(uint8_t*)0x7fff001fed2c = t665;
    *(uint8_t*)0x7fff001fed2b = t666;
    *(uint8_t*)0x7fff001fed2a = t667;
    *(uint8_t*)0x7fff001fed29 = t668;
    *(uint64_t*)0x7fff001fed28 = v17091;

    // 0x18057132e: movzx eax, cl
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x180571334: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v17259;

    // 0x18057135c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v17312;

    // 0x180571371: cmp rbx, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x1805713af: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x1;
    *(uint8_t*)0x7fff001ff1b3 = 0x80;
    *(uint8_t*)0x7fff001ff1b2 = 0x2f;
    *(uint8_t*)0x7fff001ff1b1 = 0x20;
    *(uint64_t*)0x7fff001ff1b0 = v17394;

    // 0x1805713c7: cmp rax, rcx
    *(bytes<0>*)<sym> = t672;

    // 0x180571403: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001ff047 = t673;
    *(uint8_t*)0x7fff001ff046 = t674;
    *(uint8_t*)0x7fff001ff045 = t675;
    *(uint8_t*)0x7fff001ff044 = t676;
    *(uint8_t*)0x7fff001ff043 = t677;
    *(uint8_t*)0x7fff001ff042 = t678;
    *(uint8_t*)0x7fff001ff041 = t679;
    *(uint64_t*)0x7fff001ff040 = v17483;

    // 0x18057141b: cmp rdx, rax
    *(bytes<0>*)<sym> = t680;

    // 0x180571422: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t681;
    *(uint8_t*)0x7fff001fee2c = t681;

    // 0x180571488: mov eax, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x180571490: movzx r11d, al
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x18057149c: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v17679;

    // 0x1805714a3: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x7c;
    *(uint8_t*)0x7fff001fee0e = 0x42;
    *(uint8_t*)0x7fff001fee0d = 0x85;
    *(uint8_t*)0x7fff001fee0b = 0xef;
    *(uint8_t*)0x7fff001fee0a = 0xf1;
    *(uint8_t*)0x7fff001fee09 = 0x3a;
    *(uint64_t*)0x7fff001fee08 = v17701;

    // 0x1805714f0: movzx ecx, dl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x1805714f3: and ecx, edi
    *(bytes<0>*)<sym> = t687;

    // 0x180571502: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t688;
    *(uint8_t*)0x7fff001fedce = t689;
    *(uint8_t*)0x7fff001fedcd = t690;
    *(uint8_t*)0x7fff001fedcc = t691;
    *(uint8_t*)0x7fff001fedcb = t692;
    *(uint8_t*)0x7fff001fedca = t693;
    *(uint8_t*)0x7fff001fedc9 = t694;
    *(uint64_t*)0x7fff001fedc8 = v17829;

    // 0x18057162a: movzx eax, al
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x18057164b: movzx ecx, cl
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x180571675: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = 0x7c;
    *(uint8_t*)0x7fff001fee46 = 0x42;
    *(uint8_t*)0x7fff001fee45 = 0x85;
    *(uint8_t*)0x7fff001fee44 = 0x58;
    *(uint8_t*)0x7fff001fee43 = 0xef;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v18319;

    // 0x18057167c: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t699;
    *(uint8_t*)0x7fff001fee7e = t700;
    *(uint8_t*)0x7fff001fee7d = t701;
    *(uint8_t*)0x7fff001fee7c = t702;
    *(uint8_t*)0x7fff001fee7b = t703;
    *(uint8_t*)0x7fff001fee7a = t704;
    *(uint8_t*)0x7fff001fee79 = t705;
    *(uint64_t*)0x7fff001fee78 = v18332;

    // 0x180571680: mov qword ptr [rax + 0x78], r13
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v17953;

    // 0x180571684: mov qword ptr [rax + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0xc8;
    *(uint8_t*)0x7fff001feec6 = 0xe;
    *(uint8_t*)0x7fff001feec5 = 0x51;
    *(uint8_t*)0x7fff001feec4 = 0xf0;
    *(uint8_t*)0x7fff001feec3 = 0x70;
    *(uint8_t*)0x7fff001feec2 = 0x79;
    *(uint8_t*)0x7fff001feec1 = 0xaa;
    *(uint64_t*)0x7fff001feec0 = v18177;

    // 0x18057168b: mov qword ptr [rax + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t706;
    *(uint8_t*)0x7fff001fef0e = t707;
    *(uint8_t*)0x7fff001fef0d = t708;
    *(uint8_t*)0x7fff001fef0c = t709;
    *(uint8_t*)0x7fff001fef0b = t710;
    *(uint8_t*)0x7fff001fef0a = t711;
    *(uint8_t*)0x7fff001fef09 = t712;
    *(uint64_t*)0x7fff001fef08 = v18201;

    // 0x1805716f4: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v18471;

    // 0x1805716fb: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v18463;

    // 0x1805717c4: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0xb1;
    *(uint8_t*)0x7fff001fefb6 = 0xe0;
    *(uint8_t*)0x7fff001fefb5 = 0xc1;
    *(uint8_t*)0x7fff001fefb4 = 0x51;
    *(uint8_t*)0x7fff001fefb3 = 0x55;
    *(uint8_t*)0x7fff001fefb2 = 0x87;
    *(uint8_t*)0x7fff001fefb1 = 0x6;
    *(uint64_t*)0x7fff001fefb0 = v18700;

    // 0x180571874: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x66;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0x65;
    *(uint8_t*)0x7fff001fefdc = 0x2a;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x54;
    *(uint8_t*)0x7fff001fefd9 = 0x46;
    *(uint64_t*)0x7fff001fefd8 = v18895;

    // 0x180903200: push rbp
    *(uint8_t*)0x7fff001fee37 = t713;
    *(uint8_t*)0x7fff001fee36 = t714;
    *(uint8_t*)0x7fff001fee35 = t715;
    *(uint8_t*)0x7fff001fee34 = t716;
    *(uint8_t*)0x7fff001fee33 = t717;
    *(uint8_t*)0x7fff001fee32 = t718;
    *(uint8_t*)0x7fff001fee31 = t719;
    *(uint64_t*)0x7fff001fee30 = v19134;

    // 0x180903234: mov qword ptr [rbp - 0x298], r9
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v19161;

    // 0x18090325a: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x1269d045ff2517d;

    // 0x18090325d: setb byte ptr [rbp - 0x1b8]
    *(uint8_t*)0x7fff001fec78 = 0x0;

    // 0x180903271: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x1269d045ff2517e;

    // 0x180903278: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v19230;

    // 0x1809032d6: mov qword ptr [rbp - 0x2d0], r8
    *(uint8_t*)0x7fff001feb67 = 0xb1;
    *(uint8_t*)0x7fff001feb66 = 0xe0;
    *(uint8_t*)0x7fff001feb65 = 0xc1;
    *(uint8_t*)0x7fff001feb64 = 0x51;
    *(uint8_t*)0x7fff001feb63 = 0x55;
    *(uint8_t*)0x7fff001feb62 = 0x87;
    *(uint8_t*)0x7fff001feb61 = 0x6;
    *(uint64_t*)0x7fff001feb60 = v19163;

    // 0x180903341: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xbd;
    *(uint8_t*)0x7fff001fedce = 0xc4;
    *(uint8_t*)0x7fff001fedcd = 0xe2;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0xc5;
    *(uint8_t*)0x7fff001fedca = 0xad;
    *(uint8_t*)0x7fff001fedc9 = 0x55;
    *(uint64_t*)0x7fff001fedc8 = v19348;

    // 0x180903391: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x1;
    *(uint8_t*)0x7fff001fecce = 0x47;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0xe3;
    *(uint8_t*)0x7fff001feccb = 0x87;
    *(uint8_t*)0x7fff001fecca = 0x67;
    *(uint8_t*)0x7fff001fecc9 = 0x27;
    *(uint64_t*)0x7fff001fecc8 = v19555;

    // 0x1809033ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93ff2fbefd2ef834;

    // 0x1809033b0: setne byte ptr [rbp - 0x79]
    *(uint8_t*)0x7fff001fedb7 = 0x1;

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
    *(uint64_t*)0x7fff001fec28 = v19656;

    // 0x1809033f5: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x66;
    *(uint8_t*)0x7fff001fedde = 0x7;
    *(uint8_t*)0x7fff001feddd = 0x65;
    *(uint8_t*)0x7fff001feddc = 0x2a;
    *(uint8_t*)0x7fff001feddb = 0x5f;
    *(uint8_t*)0x7fff001fedda = 0x54;
    *(uint8_t*)0x7fff001fedd9 = 0x46;
    *(uint64_t*)0x7fff001fedd8 = v19188;

    // 0x180903411: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t720;
    *(uint8_t*)0x7fff001feace = t721;
    *(uint8_t*)0x7fff001feacd = t722;
    *(uint8_t*)0x7fff001feacc = t723;
    *(uint8_t*)0x7fff001feacb = t724;
    *(uint8_t*)0x7fff001feaca = t725;
    *(uint8_t*)0x7fff001feac9 = t726;
    *(uint64_t*)0x7fff001feac8 = v19704;

    // 0x18090342b: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x1;
    *(uint8_t*)0x7fff001feab3 = 0x7f;
    *(uint8_t*)0x7fff001feab2 = 0xff;
    *(uint8_t*)0x7fff001feab1 = 0xb6;
    *(uint64_t*)0x7fff001feab0 = v19728;

    // 0x180903436: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x7c;
    *(uint8_t*)0x7fff001feb56 = 0x42;
    *(uint8_t*)0x7fff001feb55 = 0x85;
    *(uint8_t*)0x7fff001feb54 = 0x58;
    *(uint8_t*)0x7fff001feb53 = 0xef;
    *(uint8_t*)0x7fff001feb52 = 0xf1;
    *(uint8_t*)0x7fff001feb51 = 0x3a;
    *(uint64_t*)0x7fff001feb50 = v19747;

    // 0x180903442: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t727;
    *(uint8_t*)0x7fff001fec86 = t728;
    *(uint8_t*)0x7fff001fec85 = t729;
    *(uint8_t*)0x7fff001fec84 = t730;
    *(uint8_t*)0x7fff001fec83 = t731;
    *(uint8_t*)0x7fff001fec82 = t732;
    *(uint8_t*)0x7fff001fec81 = t733;
    *(uint64_t*)0x7fff001fec80 = v19760;

    // 0x18090344e: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v19773;

    // 0x18090345a: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v19786;

    // 0x180903466: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t734;
    *(uint8_t*)0x7fff001fead6 = t735;
    *(uint8_t*)0x7fff001fead5 = t736;
    *(uint8_t*)0x7fff001fead4 = t737;
    *(uint8_t*)0x7fff001fead3 = t738;
    *(uint8_t*)0x7fff001fead2 = t739;
    *(uint8_t*)0x7fff001fead1 = t740;
    *(uint64_t*)0x7fff001fead0 = v19799;

    // 0x180903475: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0xc8;
    *(uint8_t*)0x7fff001feb96 = 0xe;
    *(uint8_t*)0x7fff001feb95 = 0x51;
    *(uint8_t*)0x7fff001feb94 = 0xf0;
    *(uint8_t*)0x7fff001feb93 = 0x70;
    *(uint8_t*)0x7fff001feb92 = 0x79;
    *(uint8_t*)0x7fff001feb91 = 0xaa;
    *(uint64_t*)0x7fff001feb90 = v19812;

    // 0x180903484: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t741;
    *(uint8_t*)0x7fff001feac6 = t742;
    *(uint8_t*)0x7fff001feac5 = t743;
    *(uint8_t*)0x7fff001feac4 = t744;
    *(uint8_t*)0x7fff001feac3 = t745;
    *(uint8_t*)0x7fff001feac2 = t746;
    *(uint8_t*)0x7fff001feac1 = t747;
    *(uint64_t*)0x7fff001feac0 = v19825;

    // 0x180903493: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = t748;
    *(uint8_t*)0x7fff001feb5e = t749;
    *(uint8_t*)0x7fff001feb5d = t750;
    *(uint8_t*)0x7fff001feb5c = t751;
    *(uint8_t*)0x7fff001feb5b = t752;
    *(uint8_t*)0x7fff001feb5a = t753;
    *(uint8_t*)0x7fff001feb59 = t754;
    *(uint64_t*)0x7fff001feb58 = v19838;

    // 0x1809034a2: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xf0;
    *(uint64_t*)0x7fff001fec20 = v19851;

    // 0x1809034b1: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = t755;
    *(uint8_t*)0x7fff001feba6 = t756;
    *(uint8_t*)0x7fff001feba5 = t757;
    *(uint8_t*)0x7fff001feba4 = t758;
    *(uint8_t*)0x7fff001feba3 = t759;
    *(uint8_t*)0x7fff001feba2 = t760;
    *(uint8_t*)0x7fff001feba1 = t761;
    *(uint64_t*)0x7fff001feba0 = v19864;

    // 0x1809034c0: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = t762;
    *(uint8_t*)0x7fff001febae = t763;
    *(uint8_t*)0x7fff001febad = t764;
    *(uint8_t*)0x7fff001febac = t765;
    *(uint8_t*)0x7fff001febab = t766;
    *(uint8_t*)0x7fff001febaa = t767;
    *(uint8_t*)0x7fff001feba9 = t768;
    *(uint64_t*)0x7fff001feba8 = v19877;

    // 0x1809034cf: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v19890;

    // 0x1809034de: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v19903;

    // 0x1809034ed: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = t769;
    *(uint8_t*)0x7fff001feabe = t770;
    *(uint8_t*)0x7fff001feabd = t771;
    *(uint8_t*)0x7fff001feabc = t772;
    *(uint8_t*)0x7fff001feabb = t773;
    *(uint8_t*)0x7fff001feaba = t774;
    *(uint8_t*)0x7fff001feab9 = t775;
    *(uint64_t*)0x7fff001feab8 = v19916;

    // 0x1809034fc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v19929;

    // 0x18090352e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v19959;

    // 0x180903569: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x26;
    *(uint8_t*)0x7fff001fecd6 = 0x38;
    *(uint8_t*)0x7fff001fecd5 = 0xef;
    *(uint8_t*)0x7fff001fecd4 = 0x3a;
    *(uint8_t*)0x7fff001fecd3 = 0xa4;
    *(uint8_t*)0x7fff001fecd2 = 0xa4;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v20022;

    // 0x180903591: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x1c;
    *(uint8_t*)0x7fff001fec56 = 0x2;
    *(uint8_t*)0x7fff001fec55 = 0xae;
    *(uint8_t*)0x7fff001fec54 = 0xa3;
    *(uint8_t*)0x7fff001fec53 = 0x95;
    *(uint8_t*)0x7fff001fec52 = 0xcd;
    *(uint8_t*)0x7fff001fec51 = 0xa7;
    *(uint64_t*)0x7fff001fec50 = v20066;

    // 0x1809035a1: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1809035c2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v20124;

    // 0x1809035c9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20141;

    // 0x1809035e1: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809035ec: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180903619: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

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
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20450;

    // 0x180903697: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x41;

    // 0x1809036ab: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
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
    *(uint64_t*)0x7fff001fed70 = v20491;

    // 0x1809036d6: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036e7: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809036ed: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x180903706: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19942;

    // 0x180903819: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18090382e: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180903836: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x5f;
    *(uint8_t*)0x7fff001fee12 = 0x54;
    *(uint8_t*)0x7fff001fee11 = 0x46;
    *(uint64_t*)0x7fff001fee10 = v21106;

    // 0x180903856: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20041;

    // 0x180903870: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180903878: mov byte ptr [rbp - 0x24], al
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x18090387d: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18090389d: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21277;

    // 0x1809038bc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21328;

    // 0x1809038ca: mov qword ptr [rbp - 0x2c8], r12
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xee;
    *(uint64_t*)0x7fff001feb68 = v19124;

    // 0x1809038e6: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809038ed: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090391b: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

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
    *(uint64_t*)0x7fff001fed08 = v21668;

    // 0x1809039af: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21708;

    // 0x1809039d2: mov qword ptr [rbp - 0x340], r13
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v21606;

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
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21873;

    // 0x180903b6a: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21914;

    // 0x180903b78: mov byte ptr [rbp - 0x76], bl
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x180903ba5: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180903bcf: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x5f;
    *(uint8_t*)0x7fff001fedd2 = 0x54;
    *(uint8_t*)0x7fff001fedd1 = 0x45;
    *(uint32_t*)0x7fff001fedd0 = 0x5f5445c2;

    // 0x180903cdd: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180903d8d: mov byte ptr [rbp - 0x1d0], sil
    *(uint8_t*)0x7fff001fec60 = 0x0;

    // 0x180903d9f: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v23140;

    // 0x180903dbf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180903dcc: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v23192;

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
    *(uint64_t*)0x7fff001feaf8 = v23255;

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
```
