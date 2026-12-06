# Devirtualized pseudocode — chain driver_1403e4311

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e4311` |
| seed | `0x296ffba8bf2bf332` |
| insns_emulated | `4000` |
| expected_insns | `1178` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x92e408184cadab3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1550 |
| raw mem_writes | 8644 |
| stmts after lifting | 10194 |
| constant-only writes before fold | 8792 |
| constant-only writes after fold  | 8792 |
| byte-stores coalesced | 532 |
| stmts killed by DCE | 7718 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0xfc8c3c40595f3ee0
   rcx = 0x39fa634db6cf634a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fedd8
   rip = 0x92e408184cadab3e
```

## CSE common sub-expressions

```
    t1 = (v3097 - v3000)
    t2 = (v3101 - v3136)
    t3 = (v3151 + v3143)
    t4 = (v3136 + v3000)
    t5 = (v3091 + v3289)
    t6 = (v7112 - v7110)
    t7 = (v7297 - v7295)
    t8 = concat(extract<63:8>(v7114), 0x42)
    t9 = (v7345 + v7295)
   t10 = concat(extract<63:8>(v7114), 0x43)
   t11 = concat(extract<63:8>(v7349), 0x1)
   t12 = (v7552 & v7598)
   t13 = (v7541 >> 0x27)
   t14 = zext<?>(v7632)
   t15 = zext<?>(v7648)
   t16 = zext<?>(v7672)
   t17 = (v7673 << 0x27)
   t18 = (v7706 - v7699)
   t19 = (v7716 + v7699)
   t20 = (v7732 - v7594)
   t21 = (v7586 - v7594)
   t22 = zext<?>(v7856)
   t23 = (v7979 - v7977)
   t24 = (v8157 + v8155)
   t25 = zext<?>(v9733)
   t26 = zext<?>(v9810)
   t27 = zext<?>(v9963)
   t28 = zext<?>(v10192)
   t29 = zext<?>(v10231)
   t30 = zext<?>(v10422)
   t31 = zext<?>(v11714)
   t32 = zext<?>(v11943)
   t33 = zext<?>(v12172)
   t34 = zext<?>(v12211)
   t35 = zext<?>(v12402)
   t36 = zext<?>(v14182)
   t37 = zext<?>(v14373)
   t38 = extract<63:56>(v2048)
   t39 = extract<55:48>(v2048)
   t40 = extract<47:40>(v2048)
   t41 = extract<39:32>(v2048)
   t42 = extract<31:24>(v2048)
   t43 = extract<23:16>(v2048)
   t44 = extract<15:8>(v2048)
   t45 = extract<63:56>(v2050)
   t46 = extract<55:48>(v2050)
   t47 = extract<47:40>(v2050)
   t48 = extract<39:32>(v2050)
   t49 = extract<31:24>(v2050)
   t50 = extract<23:16>(v2050)
   t51 = extract<15:8>(v2050)
   t52 = extract<63:56>(v2054)
   t53 = extract<55:48>(v2054)
   t54 = extract<47:40>(v2054)
   t55 = extract<39:32>(v2054)
   t56 = extract<31:24>(v2054)
   t57 = extract<23:16>(v2054)
   t58 = extract<15:8>(v2054)
   t59 = extract<63:56>(v2058)
   t60 = extract<55:48>(v2058)
   t61 = extract<47:40>(v2058)
   t62 = extract<39:32>(v2058)
   t63 = extract<31:24>(v2058)
   t64 = extract<23:16>(v2058)
   t65 = extract<15:8>(v2058)
   t66 = extract<63:56>(v2056)
   t67 = extract<55:48>(v2056)
   t68 = extract<47:40>(v2056)
   t69 = extract<39:32>(v2056)
   t70 = extract<31:24>(v2056)
   t71 = extract<23:16>(v2056)
   t72 = extract<15:8>(v2056)
   t73 = extract<63:56>(v2051)
   t74 = extract<55:48>(v2051)
   t75 = extract<47:40>(v2051)
   t76 = extract<39:32>(v2051)
   t77 = extract<31:24>(v2051)
   t78 = extract<23:16>(v2051)
   t79 = extract<15:8>(v2051)
   t80 = extract<63:56>(v2053)
   t81 = extract<55:48>(v2053)
   t82 = extract<47:40>(v2053)
   t83 = extract<39:32>(v2053)
   t84 = extract<31:24>(v2053)
   t85 = extract<23:16>(v2053)
   t86 = extract<15:8>(v2053)
   t87 = extract<63:56>(v2055)
   t88 = extract<55:48>(v2055)
   t89 = extract<47:40>(v2055)
   t90 = extract<39:32>(v2055)
   t91 = extract<31:24>(v2055)
   t92 = extract<23:16>(v2055)
   t93 = extract<15:8>(v2055)
   t94 = extract<63:56>(v2057)
   t95 = extract<55:48>(v2057)
   t96 = extract<47:40>(v2057)
   t97 = extract<39:32>(v2057)
   t98 = extract<31:24>(v2057)
   t99 = extract<23:16>(v2057)
  t100 = extract<15:8>(v2057)
  t101 = extract<63:56>(v2403)
  t102 = extract<55:48>(v2403)
  t103 = extract<47:40>(v2403)
  t104 = extract<39:32>(v2403)
  t105 = extract<31:24>(v2403)
  t106 = extract<23:16>(v2403)
  t107 = extract<15:8>(v2403)
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2049)
  t116 = extract<55:48>(v2049)
  t117 = extract<47:40>(v2049)
  t118 = extract<39:32>(v2049)
  t119 = extract<31:24>(v2049)
  t120 = extract<23:16>(v2049)
  t121 = extract<15:8>(v2049)
  t122 = extract<63:56>(v2805)
  t123 = extract<55:48>(v2805)
  t124 = extract<47:40>(v2805)
  t125 = extract<39:32>(v2805)
  t126 = extract<31:24>(v2805)
  t127 = extract<23:16>(v2805)
  t128 = extract<15:8>(v2805)
  t129 = extract<63:56>(v2818)
  t130 = extract<55:48>(v2818)
  t131 = extract<47:40>(v2818)
  t132 = extract<39:32>(v2818)
  t133 = extract<31:24>(v2818)
  t134 = extract<23:16>(v2818)
  t135 = extract<15:8>(v2818)
  t136 = extract<63:56>(v2922)
  t137 = extract<55:48>(v2922)
  t138 = extract<47:40>(v2922)
  t139 = extract<39:32>(v2922)
  t140 = extract<31:24>(v2922)
  t141 = extract<23:16>(v2922)
  t142 = extract<15:8>(v2922)
  t143 = extract<63:56>(v2959)
  t144 = extract<55:48>(v2959)
  t145 = extract<47:40>(v2959)
  t146 = extract<39:32>(v2959)
  t147 = extract<31:24>(v2959)
  t148 = extract<23:16>(v2959)
  t149 = extract<15:8>(v2959)
  t150 = extract<63:56>(v2974)
  t151 = extract<55:48>(v2974)
  t152 = extract<47:40>(v2974)
  t153 = extract<39:32>(v2974)
  t154 = extract<31:24>(v2974)
  t155 = extract<23:16>(v2974)
  t156 = extract<15:8>(v2974)
  t157 = extract<63:56>(v3000)
  t158 = extract<55:48>(v3000)
  t159 = extract<47:40>(v3000)
  t160 = extract<39:32>(v3000)
  t161 = extract<31:24>(v3000)
  t162 = extract<23:16>(v3000)
  t163 = extract<15:8>(v3000)
  t164 = extract<63:56>(v3013)
  t165 = extract<55:48>(v3013)
  t166 = extract<47:40>(v3013)
  t167 = extract<39:32>(v3013)
  t168 = extract<31:24>(v3013)
  t169 = extract<23:16>(v3013)
  t170 = extract<15:8>(v3013)
  t171 = extract<63:56>(v3026)
  t172 = extract<55:48>(v3026)
  t173 = extract<47:40>(v3026)
  t174 = extract<39:32>(v3026)
  t175 = extract<31:24>(v3026)
  t176 = extract<23:16>(v3026)
  t177 = extract<15:8>(v3026)
  t178 = extract<63:56>(v3039)
  t179 = extract<55:48>(v3039)
  t180 = extract<47:40>(v3039)
  t181 = extract<39:32>(v3039)
  t182 = extract<31:24>(v3039)
  t183 = extract<23:16>(v3039)
  t184 = extract<15:8>(v3039)
  t185 = extract<63:56>(v3052)
  t186 = extract<55:48>(v3052)
  t187 = extract<47:40>(v3052)
  t188 = extract<39:32>(v3052)
  t189 = extract<31:24>(v3052)
  t190 = extract<23:16>(v3052)
  t191 = extract<15:8>(v3052)
  t192 = extract<63:56>(v3297)
  t193 = extract<55:48>(v3297)
  t194 = extract<47:40>(v3297)
  t195 = extract<39:32>(v3297)
  t196 = extract<31:24>(v3297)
  t197 = extract<23:16>(v3297)
  t198 = extract<15:8>(v3297)
  t199 = extract<63:56>(v7349)
  t200 = extract<55:48>(v7349)
  t201 = extract<47:40>(v7349)
  t202 = extract<39:32>(v7349)
  t203 = extract<31:24>(v7349)
  t204 = extract<23:16>(v7349)
  t205 = extract<15:8>(v7349)
  t206 = extract<31:0>(v7616)
  t207 = (extract<31:0>(v7616) + zext<?>(v7642))
  t208 = (v7648 - (v7632 + zext<?>(v7666)))
  t209 = extract<63:56>(v7576)
  t210 = extract<55:48>(v7576)
  t211 = extract<47:40>(v7576)
  t212 = extract<39:32>(v7576)
  t213 = extract<31:24>(v7576)
  t214 = extract<23:16>(v7576)
  t215 = extract<15:8>(v7576)
  t216 = extract<63:56>(v7788)
  t217 = extract<55:48>(v7788)
  t218 = extract<47:40>(v7788)
  t219 = extract<39:32>(v7788)
  t220 = extract<31:24>(v7788)
  t221 = extract<23:16>(v7788)
  t222 = extract<15:8>(v7788)
  t223 = extract<63:56>(v7728)
  t224 = extract<55:48>(v7728)
  t225 = extract<47:40>(v7728)
  t226 = extract<39:32>(v7728)
  t227 = extract<31:24>(v7728)
  t228 = extract<23:16>(v7728)
  t229 = extract<15:8>(v7728)
  t230 = (extract<31:0>(v7854) * 0x43684ec9)
  t231 = extract<63:56>(v7958)
  t232 = extract<55:48>(v7958)
  t233 = extract<47:40>(v7958)
  t234 = extract<39:32>(v7958)
  t235 = extract<31:24>(v7958)
  t236 = extract<23:16>(v7958)
  t237 = extract<15:8>(v7958)
  t238 = extract<63:56>(v8038)
  t239 = extract<55:48>(v8038)
  t240 = extract<47:40>(v8038)
  t241 = extract<39:32>(v8038)
  t242 = extract<31:24>(v8038)
  t243 = extract<23:16>(v8038)
  t244 = extract<15:8>(v8038)
  t245 = extract<63:56>(v8130)
  t246 = extract<55:48>(v8130)
  t247 = extract<47:40>(v8130)
  t248 = extract<39:32>(v8130)
  t249 = extract<31:24>(v8130)
  t250 = extract<23:16>(v8130)
  t251 = extract<15:8>(v8130)
  t252 = extract<63:56>(v8883)
  t253 = extract<55:48>(v8883)
  t254 = extract<47:40>(v8883)
  t255 = extract<39:32>(v8883)
  t256 = extract<31:24>(v8883)
  t257 = extract<23:16>(v8883)
  t258 = extract<15:8>(v8883)
  t259 = extract<63:56>(v8889)
  t260 = extract<55:48>(v8889)
  t261 = extract<47:40>(v8889)
  t262 = extract<39:32>(v8889)
  t263 = extract<31:24>(v8889)
  t264 = extract<23:16>(v8889)
  t265 = extract<15:8>(v8889)
  t266 = extract<63:56>(v8897)
  t267 = extract<55:48>(v8897)
  t268 = extract<47:40>(v8897)
  t269 = extract<39:32>(v8897)
  t270 = extract<31:24>(v8897)
  t271 = extract<23:16>(v8897)
  t272 = extract<15:8>(v8897)
  t273 = extract<63:56>(v8927)
  t274 = extract<55:48>(v8927)
  t275 = extract<47:40>(v8927)
  t276 = extract<39:32>(v8927)
  t277 = extract<31:24>(v8927)
  t278 = extract<23:16>(v8927)
  t279 = extract<15:8>(v8927)
  t280 = extract<63:56>(v8907)
  t281 = extract<55:48>(v8907)
  t282 = extract<47:40>(v8907)
  t283 = extract<39:32>(v8907)
  t284 = extract<31:24>(v8907)
  t285 = extract<23:16>(v8907)
  t286 = extract<15:8>(v8907)
  t287 = extract<63:56>(v8911)
  t288 = extract<55:48>(v8911)
  t289 = extract<47:40>(v8911)
  t290 = extract<39:32>(v8911)
  t291 = extract<31:24>(v8911)
  t292 = extract<23:16>(v8911)
  t293 = extract<15:8>(v8911)
  t294 = extract<63:56>(v8913)
  t295 = extract<55:48>(v8913)
  t296 = extract<47:40>(v8913)
  t297 = extract<39:32>(v8913)
  t298 = extract<31:24>(v8913)
  t299 = extract<23:16>(v8913)
  t300 = extract<15:8>(v8913)
  t301 = extract<63:56>(v9299)
  t302 = extract<55:48>(v9299)
  t303 = extract<47:40>(v9299)
  t304 = extract<39:32>(v9299)
  t305 = extract<31:24>(v9299)
  t306 = extract<23:16>(v9299)
  t307 = extract<15:8>(v9299)
  t308 = concat(v9020, v9021, v9022, v9023, v9024, v9025, v9026, v9027, v9001, v9002, v9003, v9004, v9005, v9006, v9007, v9008)
  t309 = concat(v9061, v9062, v9063, v9064, v9065, v9066, v9067, v9068, v9050, v9051, v9052, v9053, v9054, v9055, v9056, v9057)
  t310 = concat(v9167, v9168, v9169, v9170, v9171, v9172, v9173, v9174, v9129, v9130, v9131, v9132, v9133, v9134, v9135, v9136)
  t311 = concat(v9357, v9358, v9359, v9360, v9361, v9362, v9363, v9364, v9346, v9347, v9348, v9349, v9350, v9351, v9352, v9353)
  t312 = concat(v9379, v9380, v9381, v9382, v9383, v9384, v9385, v9386, v9368, v9369, v9370, v9371, v9372, v9373, v9374, v9375)
  t313 = concat(v9480, v9481, v9482, v9483, v9484, v9485, v9486, v9487, v9461, v9462, v9463, v9464, v9465, v9466, v9467, v9468)
  t314 = extract<63:56>(v10644)
  t315 = extract<55:48>(v10644)
  t316 = extract<47:40>(v10644)
  t317 = extract<39:32>(v10644)
  t318 = extract<31:24>(v10644)
  t319 = extract<23:16>(v10644)
  t320 = extract<15:8>(v10644)
  t321 = extract<63:56>(v10636)
  t322 = extract<55:48>(v10636)
  t323 = extract<47:40>(v10636)
  t324 = extract<39:32>(v10636)
  t325 = extract<31:24>(v10636)
  t326 = extract<23:16>(v10636)
  t327 = extract<15:8>(v10636)
  t328 = extract<63:56>(v10638)
  t329 = extract<55:48>(v10638)
  t330 = extract<47:40>(v10638)
  t331 = extract<39:32>(v10638)
  t332 = extract<31:24>(v10638)
  t333 = extract<23:16>(v10638)
  t334 = extract<15:8>(v10638)
  t335 = extract<63:56>(v10646)
  t336 = extract<55:48>(v10646)
  t337 = extract<47:40>(v10646)
  t338 = extract<39:32>(v10646)
  t339 = extract<31:24>(v10646)
  t340 = extract<23:16>(v10646)
  t341 = extract<15:8>(v10646)
  t342 = extract<63:56>(v10864)
  t343 = extract<55:48>(v10864)
  t344 = extract<47:40>(v10864)
  t345 = extract<39:32>(v10864)
  t346 = extract<31:24>(v10864)
  t347 = extract<23:16>(v10864)
  t348 = extract<15:8>(v10864)
  t349 = extract<63:56>(v10878)
  t350 = extract<55:48>(v10878)
  t351 = extract<47:40>(v10878)
  t352 = extract<39:32>(v10878)
  t353 = extract<31:24>(v10878)
  t354 = extract<23:16>(v10878)
  t355 = extract<15:8>(v10878)
  t356 = extract<63:56>(v10908)
  t357 = extract<55:48>(v10908)
  t358 = extract<47:40>(v10908)
  t359 = extract<39:32>(v10908)
  t360 = extract<31:24>(v10908)
  t361 = extract<23:16>(v10908)
  t362 = extract<15:8>(v10908)
  t363 = extract<63:56>(v10888)
  t364 = extract<55:48>(v10888)
  t365 = extract<47:40>(v10888)
  t366 = extract<39:32>(v10888)
  t367 = extract<31:24>(v10888)
  t368 = extract<23:16>(v10888)
  t369 = extract<15:8>(v10888)
  t370 = extract<63:56>(v10892)
  t371 = extract<55:48>(v10892)
  t372 = extract<47:40>(v10892)
  t373 = extract<39:32>(v10892)
  t374 = extract<31:24>(v10892)
  t375 = extract<23:16>(v10892)
  t376 = extract<15:8>(v10892)
  t377 = extract<63:56>(v11280)
  t378 = extract<55:48>(v11280)
  t379 = extract<47:40>(v11280)
  t380 = extract<39:32>(v11280)
  t381 = extract<31:24>(v11280)
  t382 = extract<23:16>(v11280)
  t383 = extract<15:8>(v11280)
  t384 = concat(v11001, v11002, v11003, v11004, v11005, v11006, v11007, v11008, v10982, v10983, v10984, v10985, v10986, v10987, v10988, v10989)
  t385 = concat(v11148, v11149, v11150, v11151, v11152, v11153, v11154, v11155, v11110, v11111, v11112, v11113, v11114, v11115, v11116, v11117)
  t386 = concat(v11338, v11339, v11340, v11341, v11342, v11343, v11344, v11345, v11327, v11328, v11329, v11330, v11331, v11332, v11333, v11334)
  t387 = concat(v11360, v11361, v11362, v11363, v11364, v11365, v11366, v11367, v11349, v11350, v11351, v11352, v11353, v11354, v11355, v11356)
  t388 = concat(v11461, v11462, v11463, v11464, v11465, v11466, v11467, v11468, v11442, v11443, v11444, v11445, v11446, v11447, v11448, v11449)
  t389 = extract<63:56>(v12612)
  t390 = extract<55:48>(v12612)
  t391 = extract<47:40>(v12612)
  t392 = extract<39:32>(v12612)
  t393 = extract<31:24>(v12612)
  t394 = extract<23:16>(v12612)
  t395 = extract<15:8>(v12612)
  t396 = extract<63:56>(v12882)
  t397 = extract<55:48>(v12882)
  t398 = extract<47:40>(v12882)
  t399 = extract<39:32>(v12882)
  t400 = extract<31:24>(v12882)
  t401 = extract<23:16>(v12882)
  t402 = extract<15:8>(v12882)
  t403 = extract<63:56>(v12866)
  t404 = extract<55:48>(v12866)
  t405 = extract<47:40>(v12866)
  t406 = extract<39:32>(v12866)
  t407 = extract<31:24>(v12866)
  t408 = extract<23:16>(v12866)
  t409 = extract<15:8>(v12866)
  t410 = extract<63:56>(v13254)
  t411 = extract<55:48>(v13254)
  t412 = extract<47:40>(v13254)
  t413 = extract<39:32>(v13254)
  t414 = extract<31:24>(v13254)
  t415 = extract<23:16>(v13254)
  t416 = extract<15:8>(v13254)
  t417 = concat(v13334, v13335, v13336, v13337, v13338, v13339, v13340, v13341, v13323, v13324, v13325, v13326, v13327, v13328, v13329, v13330)
  t418 = concat(v13435, v13436, v13437, v13438, v13439, v13440, v13441, v13442, v13416, v13417, v13418, v13419, v13420, v13421, v13422, v13423)
  t419 = extract<63:56>(v14611)
  t420 = extract<55:48>(v14611)
  t421 = extract<47:40>(v14611)
  t422 = extract<39:32>(v14611)
  t423 = extract<31:24>(v14611)
  t424 = extract<23:16>(v14611)
  t425 = extract<15:8>(v14611)
  t426 = extract<63:56>(v14617)
  t427 = extract<55:48>(v14617)
  t428 = extract<47:40>(v14617)
  t429 = extract<39:32>(v14617)
  t430 = extract<31:24>(v14617)
  t431 = extract<23:16>(v14617)
  t432 = extract<15:8>(v14617)
  t433 = extract<63:56>(v14903)
  t434 = extract<55:48>(v14903)
  t435 = extract<47:40>(v14903)
  t436 = extract<39:32>(v14903)
  t437 = extract<31:24>(v14903)
  t438 = extract<23:16>(v14903)
  t439 = extract<15:8>(v14903)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414fc5c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bf7f04: mov rbp, rsp
    rbp = v2770;

    // 0x141bf7f0e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bf7f19: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141bf7f22: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bf7f34: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141bf7f3c: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141bf7f7c: mov rcx, rdx
    rcx = v2890;

    // 0x141bf7f7f: mov r11, rdx
    r11 = v2890;

    // 0x141bf7f95: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141bf7fa5: mov r10, rdi
    r10 = v2888;

    // 0x141bf7fab: mov rdi, rsi
    rdi = v2844;

    // 0x141bf7fae: add rax, rdx
    rax = v2941;

    // 0x141bf7fb1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141bf7fc0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141bf7fc8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141bf7fd7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bf7fe3: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141bf7ff2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141bf8001: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141bf8010: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141bf801f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141bf804c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141bf8063: mov rax, r11
    rax = v2894;

    // 0x141bf8066: mov r14, r11
    r14 = v2894;

    // 0x141bf8069: sub rax, r8
    rax = t1;

    // 0x141bf806c: mov rcx, r10
    rcx = v2939;

    // 0x141bf8086: sub rax, rcx
    rax = t2;

    // 0x141bf8093: add rdx, rax
    rdx = t3;

    // 0x141bf809a: add rcx, r8
    rcx = t4;

    // 0x141bf809d: add rcx, rdx
    rcx = v3165;

    // 0x141bf80c4: mov rax, r9
    rax = v2972;

    // 0x141bf811c: add rsi, rdx
    rsi = t5;

    // 0x141bf8126: mov r11, rdx
    r11 = v3289;

    // 0x141bf8134: mov r13, r10
    r13 = v2939;

    // 0x141bf8151: mov r8, rsi
    r8 = v3363;

    // 0x141bf8154: mov r10, r14
    r10 = v3099;

    // 0x141bf8157: mov rdx, r14
    rdx = v3099;

    // 0x141bf8160: sub rdx, rcx
    rdx = v3379;

    // 0x141bf8173: add rax, rcx
    rax = v3405;

    // 0x141bf817a: mov r14, r8
    r14 = v3365;

    // 0x141bf817d: add rax, rsi
    rax = v3413;

    // 0x141bf818a: mov r8, r15
    r8 = v2846;

    // 0x141bf81cb: add rdx, rsi
    rdx = v3502;

    // 0x141bf81f3: mov rcx, r9
    rcx = v2972;

    // 0x141bf81fe: mov rsi, rax
    rsi = v3552;

    // 0x141bf8218: mov r13, r9
    r13 = v2972;

    // 0x141bf8222: mov r15, rbx
    r15 = v3581;

    // 0x141bf822f: imul rdi, r9
    rdi = v3566;

    // 0x141bf825b: mov rsi, rax
    rsi = v3552;

    // 0x141bf826e: imul rdi, r9
    rdi = v3667;

    // 0x141bf829a: mov rsi, rax
    rsi = v3552;

    // 0x141bf82ad: imul rdi, r9
    rdi = v3731;

    // 0x141bf82c4: mov rsi, rax
    rsi = v3552;

    // 0x141bf82d7: imul rdi, r9
    rdi = v3780;

    // 0x141bf8300: mov rdx, rax
    rdx = v3552;

    // 0x141bf8313: imul rsi, r9
    rsi = v3844;

    // 0x141bf832e: mov rdx, rax
    rdx = v3552;

    // 0x141bf8341: imul rsi, r9
    rsi = v3904;

    // 0x141bf836c: imul rdx, r9
    rdx = v3962;

    // 0x141bf8370: add rdi, r11
    rdi = v3316;

    // 0x141bf83ac: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2949;

    // 0x141bf83dd: add rsi, rcx
    rsi = v4098;

    // 0x141bf83fe: mov rax, r15
    rax = v3598;

    // 0x141bf840f: mov rax, r13
    rax = v3585;

    // 0x141bf8425: sub rdx, rcx
    rdx = v4189;

    // 0x141bf8448: sub rdi, rcx
    rdi = v4232;

    // 0x141bf844b: add rcx, r10
    rcx = v3367;

    // 0x141bf8459: add rcx, rsi
    rcx = v4248;

    // 0x141bf8460: sub rdi, rsi
    rdi = v4240;

    // 0x141bf8470: mov rbx, rcx
    rbx = v4300;

    // 0x141bf84a8: add r10, rdx
    r10 = v3367;

    // 0x141bf84af: sub rcx, rdx
    rcx = v4357;

    // 0x141bf84bf: mov rsi, rax
    rsi = v4398;

    // 0x141bf84c7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2987;

    // 0x141bf84cb: mov r10, rdx
    r10 = v4410;

    // 0x141bf84df: mov rax, r13
    rax = v4435;

    // 0x141bf84ed: mov r9, rdi
    r9 = v4448;

    // 0x141bf84ff: add r9, rcx
    r9 = v4461;

    // 0x141bf8509: mov r12, r9
    r12 = v4476;

    // 0x141bf850c: add r9, rax
    r9 = v4441;

    // 0x141bf8561: mov rcx, rsi
    rcx = v4555;

    // 0x141bf85de: mov rax, qword ptr [rbp - 0x70]
    rax = v2987;

    // 0x141bf85f1: mov rdx, rsi
    rdx = v4555;

    // 0x141bf8668: mov r14, qword ptr [rbp - 0x68]
    r14 = v3437;

    // 0x141bf8679: mov r10, rcx
    r10 = v5050;

    // 0x141bf869a: mov rax, qword ptr [rbp - 0x70]
    rax = v2987;

    // 0x141bf869e: mov rsi, rax
    rsi = v5109;

    // 0x141bf86a1: xor rsi, rdx
    rsi = v5107;

    // 0x141bf86a8: mov rcx, rsi
    rcx = v5120;

    // 0x141bf86af: mov r9, rsi
    r9 = v5120;

    // 0x141bf86c3: mov r8, rax
    r8 = v5109;

    // 0x141bf86c6: mov rbx, rax
    rbx = v5109;

    // 0x141bf86c9: xor r8, rdi
    r8 = v5149;

    // 0x141bf86d0: mov rcx, r8
    rcx = v5162;

    // 0x141bf86d7: mov rax, r8
    rax = v5162;

    // 0x141bf86f9: mov rsi, rbx
    rsi = v5153;

    // 0x141bf86fc: xor rsi, rdx
    rsi = v5213;

    // 0x141bf8703: mov rcx, rsi
    rcx = v5224;

    // 0x141bf870a: mov rdi, rsi
    rdi = v5224;

    // 0x141bf8723: add r11, r10
    r11 = v5084;

    // 0x141bf8759: mov r8, rdx
    r8 = v5339;

    // 0x141bf876d: mov r9, rbx
    r9 = v5153;

    // 0x141bf8770: mov rsi, rbx
    rsi = v5153;

    // 0x141bf8773: xor rsi, rdx
    rsi = v5354;

    // 0x141bf877a: mov rcx, rsi
    rcx = v5367;

    // 0x141bf8781: mov rdi, rsi
    rdi = v5367;

    // 0x141bf87b2: mov rsi, r9
    rsi = v5356;

    // 0x141bf87b5: xor rsi, rdx
    rsi = v5430;

    // 0x141bf87bc: mov rcx, rsi
    rcx = v5441;

    // 0x141bf87c3: mov rdi, rsi
    rdi = v5441;

    // 0x141bf87f5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3800;

    // 0x141bf880b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3864;

    // 0x141bf8824: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3924;

    // 0x141bf883d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4110;

    // 0x141bf885a: mov r8, r13
    r8 = v5569;

    // 0x141bf885d: xor r8, rax
    r8 = v5582;

    // 0x141bf8864: mov rcx, r8
    rcx = v5593;

    // 0x141bf886b: mov rsi, r8
    rsi = v5593;

    // 0x141bf8872: shr rsi, cl
    rsi = v5608;

    // 0x141bf8886: mov r9, r13
    r9 = v5569;

    // 0x141bf8889: xor r9, r8
    r9 = v5633;

    // 0x141bf8890: mov rcx, r9
    rcx = v5644;

    // 0x141bf8897: mov rax, r9
    rax = v5644;

    // 0x141bf88b8: mov r10, rcx
    r10 = v5693;

    // 0x141bf88cc: mov r8, r13
    r8 = v5569;

    // 0x141bf88cf: xor r8, rsi
    r8 = v5713;

    // 0x141bf88d6: mov rcx, r8
    rcx = v5724;

    // 0x141bf88dd: mov r9, r8
    r9 = v5724;

    // 0x141bf8915: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2939;

    // 0x141bf892c: sub rdx, r11
    rdx = v5837;

    // 0x141bf8933: mov rcx, r10
    rcx = v5700;

    // 0x141bf8946: mov r8, r13
    r8 = v5569;

    // 0x141bf8949: xor r8, rsi
    r8 = v5862;

    // 0x141bf8950: mov rcx, r8
    rcx = v5873;

    // 0x141bf8957: mov r10, r8
    r10 = v5873;

    // 0x141bf8961: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4271;

    // 0x141bf8965: mov r9, qword ptr [rbp - 0x50]
    r9 = v4516;

    // 0x141bf899c: mov rbx, rsi
    rbx = v5959;

    // 0x141bf89ad: mov r8, r13
    r8 = v5569;

    // 0x141bf89b0: xor r8, rsi
    r8 = v5979;

    // 0x141bf89b7: mov rcx, r8
    rcx = v5990;

    // 0x141bf89be: mov rdi, r8
    rdi = v5990;

    // 0x141bf89d9: add rdx, r11
    rdx = v5811;

    // 0x141bf89dc: mov rax, rdi
    rax = v6030;

    // 0x141bf89df: sub rax, rdx
    rax = v6056;

    // 0x141bf89f9: mov r10, r12
    r10 = v5906;

    // 0x141bf89fc: xor r10, rax
    r10 = v6076;

    // 0x141bf8a03: mov rcx, r10
    rcx = v6087;

    // 0x141bf8a0a: mov rsi, r10
    rsi = v6087;

    // 0x141bf8a18: add r8, rdx
    r8 = v6048;

    // 0x141bf8a2c: mov r10, r12
    r10 = v5906;

    // 0x141bf8a2f: xor r10, rdx
    r10 = v6139;

    // 0x141bf8a36: mov rcx, r10
    rcx = v6150;

    // 0x141bf8a3d: mov rax, r10
    rax = v6150;

    // 0x141bf8a5b: mov r10, r12
    r10 = v5906;

    // 0x141bf8a5e: xor r10, rdx
    r10 = v6197;

    // 0x141bf8a65: mov rcx, r10
    rcx = v6208;

    // 0x141bf8a6c: mov r11, r10
    r11 = v6208;

    // 0x141bf8a9a: mov rsi, r14
    rsi = v5059;

    // 0x141bf8aa7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3425;

    // 0x141bf8abb: sub r10, r8
    r10 = v6299;

    // 0x141bf8ac9: mov r14, r10
    r14 = v6322;

    // 0x141bf8adc: mov r10, r12
    r10 = v5906;

    // 0x141bf8adf: xor r10, rsi
    r10 = v6337;

    // 0x141bf8ae6: mov rcx, r10
    rcx = v6348;

    // 0x141bf8aed: mov rbx, r10
    rbx = v6348;

    // 0x141bf8b1f: mov r11, rsi
    r11 = v6418;

    // 0x141bf8b33: mov rsi, r12
    rsi = v5906;

    // 0x141bf8b36: xor rsi, rdx
    rsi = v6438;

    // 0x141bf8b3d: mov rcx, rsi
    rcx = v6449;

    // 0x141bf8b44: mov rdi, rsi
    rdi = v6449;

    // 0x141bf8b5f: mov rax, rdi
    rax = v6489;

    // 0x141bf8b62: sub rax, r8
    rax = v6507;

    // 0x141bf8b6c: sub rax, r14
    rax = v6509;

    // 0x141bf8b8d: mov rax, r12
    rax = v5906;

    // 0x141bf8b90: xor rax, rdi
    rax = v6557;

    // 0x141bf8b97: mov rcx, rax
    rcx = v6568;

    // 0x141bf8b9e: mov rdx, rax
    rdx = v6568;

    // 0x141bf8bb5: mov rbx, r12
    rbx = v5906;

    // 0x141bf8bb8: xor r12, r10
    r12 = v6604;

    // 0x141bf8bbf: mov rcx, r12
    rcx = v6615;

    // 0x141bf8bc6: mov rsi, r12
    rsi = v6615;

    // 0x141bf8bdf: mov rax, qword ptr [rbp - 0x68]
    rax = v3437;

    // 0x141bf8be5: mov r9, qword ptr [rbp - 0x88]
    r9 = v4024;

    // 0x141bf8bf3: add rdi, r8
    rdi = v6120;

    // 0x141bf8c00: sub r10, rdi
    r10 = v6686;

    // 0x141bf8c30: mov rax, rbx
    rax = v6606;

    // 0x141bf8c33: xor rax, rdx
    rax = v6736;

    // 0x141bf8c3a: mov rcx, rax
    rcx = v6747;

    // 0x141bf8c41: mov r12, rax
    r12 = v6747;

    // 0x141bf8c48: shr r12, cl
    r12 = v6762;

    // 0x141bf8c79: mov r12, rbx
    r12 = v6606;

    // 0x141bf8c80: xor r12, r8
    r12 = v6822;

    // 0x141bf8c87: mov rcx, r12
    rcx = v6844;

    // 0x141bf8c8e: mov rdx, r12
    rdx = v6844;

    // 0x141bf8ccd: mov rdx, rbx
    rdx = v6606;

    // 0x141bf8cd0: xor rdx, r8
    rdx = v6933;

    // 0x141bf8cd7: mov rcx, rdx
    rcx = v6944;

    // 0x141bf8cde: mov rax, rdx
    rax = v6944;

    // 0x141bf8ce8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4369;

    // 0x141bf8cec: mov r12, qword ptr [rbp - 0x30]
    r12 = v4531;

    // 0x141bf8cf0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v5268;

    // 0x141bf8d05: sub rax, qword ptr [rbp - 0xd0]
    rax = v7001;

    // 0x141bf8d0c: sub rax, qword ptr [rbp - 0xd8]
    rax = v7008;

    // 0x141bf8d13: sub rax, r15
    rax = v7016;

    // 0x141bf8d16: sub rax, r10
    rax = v7024;

    // 0x141bf8d26: add rdi, qword ptr [rbp - 0xc8]
    rdi = v2792;

    // 0x141bf8d2d: add rdi, r10
    rdi = v7050;

    // 0x141bf8d48: mov r15, rdx
    r15 = v7078;

    // 0x141bf8d4b: add rax, rcx
    rax = v7068;

    // 0x141bf8d52: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2831;

    // 0x141bf8d56: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x141bf8d5a: sub r8, rdi
    r8 = t6;

    // 0x141bf8d5d: mov rax, qword ptr [rbp - 0x50]
    rax = v5959;

    // 0x141bf8d61: or rax, qword ptr [rbp - 0x10]
    rax = v5819;

    // 0x141bf8d69: or rax, qword ptr [rbp - 0x60]
    rax = v5793;

    // 0x141bf8d71: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3437;

    // 0x141bf8d7b: mov rdx, r13
    rdx = v5569;

    // 0x141bf8d81: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6418;

    // 0x141bf8d88: mov r14, r9
    r14 = v7179;

    // 0x141bf8d8b: mov r11, qword ptr [rbp - 0x18]
    r11 = v6309;

    // 0x141bf8d8f: or r14, r11
    r14 = v7183;

    // 0x141bf8d92: lea rcx, [rax + rdi]
    rcx = v7110;

    // 0x141bf8d96: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6606;

    // 0x141bf8da4: add rcx, rsi
    rcx = v7192;

    // 0x141bf8da7: sub rdx, rsi
    rdx = v7208;

    // 0x141bf8daa: add rsi, rax
    rsi = v7149;

    // 0x141bf8dad: mov rax, r8
    rax = v7114;

    // 0x141bf8db0: sub rax, rsi
    rax = v7240;

    // 0x141bf8db3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6696;

    // 0x141bf8dbb: add rcx, rdx
    rcx = v7216;

    // 0x141bf8dbe: sub rax, rdx
    rax = v7242;

    // 0x141bf8dc5: add rax, rcx
    rax = v7256;

    // 0x141bf8dc8: mov rcx, rax
    rcx = v7276;

    // 0x141bf8dcb: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5935;

    // 0x141bf8dd9: mov rax, qword ptr [rbp - 0xc0]
    rax = v3039;

    // 0x141bf8de0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2818;

    // 0x141bf8de4: sub rdx, rax
    rdx = t7;

    // 0x141bf8dea: mov r8b, byte ptr [rbp - 2]
    r8 = t8;

    // 0x141bf8dfd: or r10, r15
    r10 = v7320;

    // 0x141bf8e00: imul rdx, r10
    rdx = v7299;

    // 0x141bf8e04: add rdx, rax
    rdx = t9;

    // 0x141bf8e07: mov rax, rdi
    rax = v7110;

    // 0x141bf8e0a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5535;

    // 0x141bf8e11: sub rax, rdi
    rax = v7357;

    // 0x141bf8e14: mov rbx, r15
    rbx = v7089;

    // 0x141bf8e17: or rbx, rsi
    rbx = v7250;

    // 0x141bf8e1e: or rbx, r9
    rbx = v7179;

    // 0x141bf8e25: mov rsi, rbx
    rsi = v7389;

    // 0x141bf8e28: or rsi, r11
    rsi = v7183;

    // 0x141bf8e2b: mov r9, rsi
    r9 = v7409;

    // 0x141bf8e35: or r8b, bl
    r8 = t10;

    // 0x141bf8e3f: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x141bf8e46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7091;

    // 0x141bf8e58: setne dl
    rdx = t11;

    // 0x141bf8e5b: or dl, bl
    rdx = t11;

    // 0x141bf8e5d: and dl, r8b
    rdx = t11;

    // 0x141bf8e63: mov r11, r9
    r11 = v7416;

    // 0x141bf8e66: or r11, rdx
    r11 = v7498;

    // 0x141bf8e69: imul rax, r11
    rax = v7361;

    // 0x141bf8e6d: add rax, rdi
    rax = v7509;

    // 0x141bf8e75: or r14, rdx
    r14 = v7498;

    // 0x141bf8e78: mov rdx, r13
    rdx = v5569;

    // 0x141bf8e7b: mov r9, qword ptr [rbp - 0x170]
    r9 = v2959;

    // 0x141bf8e82: or rdx, r9
    rdx = v7541;

    // 0x141bf8e85: lea r8, [r9 + r13]
    r8 = v7541;

    // 0x141bf8e89: mov rdi, r8
    rdi = v7550;

    // 0x141bf8e8f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v2922;

    // 0x141bf8e96: sub rsi, r13
    rsi = v7562;

    // 0x141bf8e99: imul rsi, r11
    rsi = v7564;

    // 0x141bf8e9d: add rsi, r13
    rsi = v7572;

    // 0x141bf8ea0: mov rdx, r9
    rdx = v7541;

    // 0x141bf8ea3: sub rdx, qword ptr [rbp - 0x58]
    rdx = v7584;

    // 0x141bf8ea7: imul r14, rdx
    r14 = v7586;

    // 0x141bf8eb5: mov rbx, r13
    rbx = v5569;

    // 0x141bf8ebb: and rdi, rcx
    rdi = t12;

    // 0x141bf8ebe: shr r9, 0x27
    r9 = t13;

    // 0x141bf8ec9: or eax, r9d
    rax = t14;

    // 0x141bf8ecf: adc r13d, r9d
    r13 = t15;

    // 0x141bf8ed8: sbb r13d, eax
    r13 = t16;

    // 0x141bf8ee0: shl r13, 0x27
    r13 = t17;

    // 0x141bf8ee4: or r13, r8
    r13 = v7692;

    // 0x141bf8ee7: mov rax, qword ptr [rbp - 0x180]
    rax = v2974;

    // 0x141bf8eee: sub rax, r13
    rax = t18;

    // 0x141bf8ef1: imul rax, r10
    rax = v7708;

    // 0x141bf8ef5: add rax, r13
    rax = t19;

    // 0x141bf8ef8: mov rcx, rax
    rcx = v7720;

    // 0x141bf8efb: mov rax, qword ptr [rbp - 0x58]
    rax = v5518;

    // 0x141bf8eff: sub r13, rax
    r13 = v7699;

    // 0x141bf8f02: add rax, r14
    rax = v7594;

    // 0x141bf8f05: sub r13, r14
    r13 = t20;

    // 0x141bf8f08: sub rdx, r14
    rdx = t21;

    // 0x141bf8f10: add rax, r13
    rax = v7740;

    // 0x141bf8f13: sub rdx, r13
    rdx = v7756;

    // 0x141bf8f1b: add rdx, rax
    rdx = v7768;

    // 0x141bf8f3b: imul rax, r11
    rax = v7816;

    // 0x141bf8f56: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3026;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    rax = t22;

    // 0x141bf8f63: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2987;

    // 0x141bf8f67: sub rax, rdi
    rax = v7857;

    // 0x141bf8f6a: mov r8, qword ptr [rbp - 0x28]
    r8 = v7124;

    // 0x141bf8f72: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5050;

    // 0x141bf8f79: sub rcx, rdi
    rcx = v7877;

    // 0x141bf8f7c: sub rcx, rax
    rcx = v7879;

    // 0x141bf8f7f: mov r9, qword ptr [rbp - 0x18]
    r9 = v6309;

    // 0x141bf8f87: add rcx, rax
    rcx = v7873;

    // 0x141bf8f96: add rcx, rax
    rcx = v7909;

    // 0x141bf8fa1: mov rax, qword ptr [rbp - 0x188]
    rax = v3000;

    // 0x141bf8fa8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5552;

    // 0x141bf8faf: sub rax, rcx
    rax = v7942;

    // 0x141bf8fb2: imul rax, r11
    rax = v7946;

    // 0x141bf8fb6: add rax, rcx
    rax = v7954;

    // 0x141bf8fc1: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3052;

    // 0x141bf8fc8: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3013;

    // 0x141bf8fcf: sub rsi, rcx
    rsi = t23;

    // 0x141bf8fd2: mov rax, qword ptr [rbp - 0x10]
    rax = v5819;

    // 0x141bf8fd6: or rax, r9
    rax = v7895;

    // 0x141bf8fdd: mov r14, qword ptr [rbp - 0x50]
    r14 = v5959;

    // 0x141bf8fe1: or rax, r14
    rax = v8009;

    // 0x141bf8fe4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6418;

    // 0x141bf8feb: or rax, r13
    rax = v8018;

    // 0x141bf8fee: or rax, qword ptr [rbp - 0x38]
    rax = v7371;

    // 0x141bf8ff6: add rax, rcx
    rax = v7977;

    // 0x141bf9001: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3697;

    // 0x141bf9008: sub rsi, rdi
    rsi = v8057;

    // 0x141bf900f: sub rdx, rdi
    rdx = v7854;

    // 0x141bf9016: sub rdx, rsi
    rdx = v8071;

    // 0x141bf9019: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7409;

    // 0x141bf9021: add rdx, rax
    rdx = v8079;

    // 0x141bf902c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3039;

    // 0x141bf9033: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3633;

    // 0x141bf903a: sub rax, rdx
    rax = v8114;

    // 0x141bf903d: imul rax, r11
    rax = v8118;

    // 0x141bf9041: add rax, rdx
    rax = v8126;

    // 0x141bf904c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3974;

    // 0x141bf9057: mov r11, qword ptr [rbp - 0x158]
    r11 = v3289;

    // 0x141bf905e: mov rax, rcx
    rax = v7977;

    // 0x141bf9061: add rax, r11
    rax = t24;

    // 0x141bf9064: sub rax, rdx
    rax = v8159;

    // 0x141bf907c: add rdx, rcx
    rdx = v8181;

    // 0x141bf907f: add rdx, rax
    rdx = v8189;

    // 0x141bf9094: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v3078;

    // 0x141bf90a3: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3065;

    // 0x141bf90ad: mov rax, qword ptr [rbp - 0x90]
    rax = v2939;

    // 0x141bf90b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v4024;

    // 0x141bf90c4: mov rdx, rax
    rdx = v8253;

    // 0x141bf90d3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v5339;

    // 0x141bf90df: mov r15, qword ptr [rbp - 0x68]
    r15 = v3437;

    // 0x141bf90e8: mov rdx, rbx
    rdx = v8293;

    // 0x141bf9102: mov rax, rdx
    rax = v8300;

    // 0x141bf9114: add rdx, r8
    rdx = v8352;

    // 0x141bf9117: add rax, rsi
    rax = v8218;

    // 0x141bf911a: adc rdx, rdi
    rdx = v8230;

    // 0x141bf912d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5793;

    // 0x141bf9131: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7991;

    // 0x141bf9135: or rsi, rdi
    rsi = v8407;

    // 0x141bf9138: or rsi, r14
    rsi = v8009;

    // 0x141bf913b: or rsi, r13
    rsi = v8018;

    // 0x141bf913e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3297;

    // 0x141bf9149: mov rdx, r11
    rdx = v8155;

    // 0x141bf914c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6606;

    // 0x141bf9150: add rdx, r9
    rdx = v8438;

    // 0x141bf9153: sub rdx, rsi
    rdx = v8442;

    // 0x141bf915b: sub rax, rsi
    rax = v8432;

    // 0x141bf915e: sub rax, rdx
    rax = v8462;

    // 0x141bf9166: add rsi, rcx
    rsi = v8181;

    // 0x141bf9169: add rsi, rdx
    rsi = v8482;

    // 0x141bf916c: add rsi, rax
    rsi = v8490;

    // 0x141bf9177: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x141bf917e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5287;

    // 0x141bf9199: mov r9, qword ptr [rbp - 0x108]
    r9 = v6489;

    // 0x141bf91a3: mov r11, qword ptr [rbp - 0x28]
    r11 = v7124;

    // 0x141bf91ab: sub r9, rcx
    r9 = v8543;

    // 0x141bf91bb: add rcx, rax
    rcx = v8521;

    // 0x141bf91cf: add rax, rdx
    rax = v8585;

    // 0x141bf9211: mov rdx, rsi
    rdx = v8517;

    // 0x141bf9214: mov r9, qword ptr [rbp - 0x98]
    r9 = v2949;

    // 0x141bf922b: add rcx, rax
    rcx = v8674;

    // 0x141bf925c: add rcx, rdx
    rcx = v8713;

    // 0x141bf9263: sub rdx, rcx
    rdx = v8709;

    // 0x141bf9270: add rsi, rdx
    rsi = v8735;

    // 0x141bf9278: sub rdx, rsi
    rdx = v8727;

    // 0x141bf9285: add rdi, rdx
    rdi = v8757;

    // 0x141bf928c: sub rdx, rdi
    rdx = v8749;

    // 0x141bf9299: add r8, rdx
    r8 = v8779;

    // 0x141bf92a1: add rax, r9
    rax = v8662;

    // 0x141bf92a4: add rax, rcx
    rax = v8793;

    // 0x141bf92a7: add rax, rsi
    rax = v8801;

    // 0x141bf92aa: add rax, rdi
    rax = v8809;

    // 0x141bf92ad: add rax, r8
    rax = v8817;

    // 0x141bf92c8: pop rbp
    rbp = v2057;

    // 0x140466605: mov rsp, r12
    rsp = v7445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7284;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7349;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7513;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7576;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7788;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7728;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7923;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7958;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8038;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8095;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8130;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8197;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8498;

    // 0x14038d2f8: pop rax
    rax = v8909;

    // 0x14038d313: pop rax
    rax = v9177;

    // 0x14038d3d5: pop rbx
    rbx = v8927;

    // 0x14038d3d6: pop rax
    rax = v9224;

    // 0x1414e58c8: mov rax, qword ptr [r12 + 0xb8]
    rax = v9286;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9602;

    // 0x14038efcd: mov rsp, r12
    rsp = v9569;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t25;
    zmm0 = t26;
    zmm0 = t27;
    zmm0 = t28;
    zmm0 = t29;
    zmm0 = t30;

    // 0x14038f004: mov r12, rsp
    r12 = v9642;

    // 0x14274adbd: mov rsi, qword ptr [r12 + 0x48]
    rsi = v8889;

    // 0x14274adc2: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8897;

    // 0x14274adda: mov r9, qword ptr [r12 + 0xf8]
    r9 = v8913;

    // 0x14274ade2: mov r10, qword ptr [r12 + 0x148]
    r10 = v9299;

    // 0x14049046e: mov rsp, r12
    rsp = v10613;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10766;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8883;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10650;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v8897;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8907;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10718;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8911;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10632;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9299;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10817;

    // 0x14038d2f8: pop rax
    rax = v10890;

    // 0x14038d313: pop rax
    rax = v11158;

    // 0x14038d3d5: pop rbx
    rbx = v10908;

    // 0x14038d3d6: pop rax
    rax = v11205;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v11267;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11583;

    // 0x14038efcd: mov rsp, r12
    rsp = v11550;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t31;
    zmm0 = t32;
    zmm0 = t33;
    zmm0 = t34;
    zmm0 = t35;

    // 0x14038f004: mov r12, rsp
    r12 = v11623;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10878;

    // 0x140394d5d: mov rsp, r12
    rsp = v12593;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12728;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12682;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12684;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12768;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10892;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11280;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12658;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12682;

    // 0x14038d2f8: pop rax
    rax = v12864;

    // 0x14038d313: pop rax
    rax = v13132;

    // 0x14038d3d5: pop rbx
    rbx = v12882;

    // 0x14038d3d6: pop rax
    rax = v13179;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v13241;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13557;

    // 0x14038efcd: mov rsp, r12
    rsp = v13524;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t36;
    zmm0 = t37;

    // 0x14038f004: mov r12, rsp
    r12 = v13597;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v12866;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v13254;

    // 0x1417c3275: pop rbp
    rbp = v12874;

    // 0x14044baf9: mov rsp, r12
    rsp = v14564;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v14765;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = 0x7fff001ff020;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14597;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v14726;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v12866;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = 0x600000000400;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v14595;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13254;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x42ce9fa23a13ff2ea66c13ef3dd23b9d;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14909;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14853;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14853;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14983;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14983;

    // 0x1401b08aa: shr rbx, cl
    rbx = v14989;

    // 0x1401b08b4: xor rbx, rdi
    rbx = 0x5988c2f68e1f82b0;

    // 0x1401b08d2: xor rcx, rax
    rcx = 0x39fa634db6cf634a;

    // 0x1401b08ed: xor r8, rax
    r8 = 0x111f20f7b278a57d;

    // 0x1401b08fa: imul rax, rbx
    rax = 0xfc8c3c40595f3ee0;

    // 0x1401b0905: sub r9, rax
    r9 = 0x92e408184cad9c52;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedd8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t38;
    *(uint8_t*)0x7fff001fee4e = t39;
    *(uint8_t*)0x7fff001fee4d = t40;
    *(uint8_t*)0x7fff001fee4c = t41;
    *(uint8_t*)0x7fff001fee4b = t42;
    *(uint8_t*)0x7fff001fee4a = t43;
    *(uint8_t*)0x7fff001fee49 = t44;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t45;
    *(uint8_t*)0x7fff001fee76 = t46;
    *(uint8_t*)0x7fff001fee75 = t47;
    *(uint8_t*)0x7fff001fee74 = t48;
    *(uint8_t*)0x7fff001fee73 = t49;
    *(uint8_t*)0x7fff001fee72 = t50;
    *(uint8_t*)0x7fff001fee71 = t51;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t52;
    *(uint8_t*)0x7fff001fee96 = t53;
    *(uint8_t*)0x7fff001fee95 = t54;
    *(uint8_t*)0x7fff001fee94 = t55;
    *(uint8_t*)0x7fff001fee93 = t56;
    *(uint8_t*)0x7fff001fee92 = t57;
    *(uint8_t*)0x7fff001fee91 = t58;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t59;
    *(uint8_t*)0x7fff001feece = t60;
    *(uint8_t*)0x7fff001feecd = t61;
    *(uint8_t*)0x7fff001feecc = t62;
    *(uint8_t*)0x7fff001feecb = t63;
    *(uint8_t*)0x7fff001feeca = t64;
    *(uint8_t*)0x7fff001feec9 = t65;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t66;
    *(uint8_t*)0x7fff001fee26 = t67;
    *(uint8_t*)0x7fff001fee25 = t68;
    *(uint8_t*)0x7fff001fee24 = t69;
    *(uint8_t*)0x7fff001fee23 = t70;
    *(uint8_t*)0x7fff001fee22 = t71;
    *(uint8_t*)0x7fff001fee21 = t72;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t73;
    *(uint8_t*)0x7fff001fef2e = t74;
    *(uint8_t*)0x7fff001fef2d = t75;
    *(uint8_t*)0x7fff001fef2c = t76;
    *(uint8_t*)0x7fff001fef2b = t77;
    *(uint8_t*)0x7fff001fef2a = t78;
    *(uint8_t*)0x7fff001fef29 = t79;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t80;
    *(uint8_t*)0x7fff001fef3e = t81;
    *(uint8_t*)0x7fff001fef3d = t82;
    *(uint8_t*)0x7fff001fef3c = t83;
    *(uint8_t*)0x7fff001fef3b = t84;
    *(uint8_t*)0x7fff001fef3a = t85;
    *(uint8_t*)0x7fff001fef39 = t86;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t87;
    *(uint8_t*)0x7fff001fef46 = t88;
    *(uint8_t*)0x7fff001fef45 = t89;
    *(uint8_t*)0x7fff001fef44 = t90;
    *(uint8_t*)0x7fff001fef43 = t91;
    *(uint8_t*)0x7fff001fef42 = t92;
    *(uint8_t*)0x7fff001fef41 = t93;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t94;
    *(uint8_t*)0x7fff001fef66 = t95;
    *(uint8_t*)0x7fff001fef65 = t96;
    *(uint8_t*)0x7fff001fef64 = t97;
    *(uint8_t*)0x7fff001fef63 = t98;
    *(uint8_t*)0x7fff001fef62 = t99;
    *(uint8_t*)0x7fff001fef61 = t100;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t101;
    *(uint8_t*)0x7fff001fef96 = t102;
    *(uint8_t*)0x7fff001fef95 = t103;
    *(uint8_t*)0x7fff001fef94 = t104;
    *(uint8_t*)0x7fff001fef93 = t105;
    *(uint8_t*)0x7fff001fef92 = t106;
    *(uint8_t*)0x7fff001fef91 = t107;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t108;
    *(uint8_t*)0x7fff001fef9e = t109;
    *(uint8_t*)0x7fff001fef9d = t110;
    *(uint8_t*)0x7fff001fef9c = t111;
    *(uint8_t*)0x7fff001fef9b = t112;
    *(uint8_t*)0x7fff001fef9a = t113;
    *(uint8_t*)0x7fff001fef99 = t114;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t115;
    *(uint8_t*)0x7fff001fefb6 = t116;
    *(uint8_t*)0x7fff001fefb5 = t117;
    *(uint8_t*)0x7fff001fefb4 = t118;
    *(uint8_t*)0x7fff001fefb3 = t119;
    *(uint8_t*)0x7fff001fefb2 = t120;
    *(uint8_t*)0x7fff001fefb1 = t121;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e4328: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414fc5d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414fc5e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bf7f03: push rbp
    *(uint8_t*)0x7fff001fee37 = t94;
    *(uint8_t*)0x7fff001fee36 = t95;
    *(uint8_t*)0x7fff001fee35 = t96;
    *(uint8_t*)0x7fff001fee34 = t97;
    *(uint8_t*)0x7fff001fee33 = t98;
    *(uint8_t*)0x7fff001fee32 = t99;
    *(uint8_t*)0x7fff001fee31 = t100;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bf7f12: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141bf7f1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t122;
    *(uint8_t*)0x7fff001fee0e = t123;
    *(uint8_t*)0x7fff001fee0d = t124;
    *(uint8_t*)0x7fff001fee0c = t125;
    *(uint8_t*)0x7fff001fee0b = t126;
    *(uint8_t*)0x7fff001fee0a = t127;
    *(uint8_t*)0x7fff001fee09 = t128;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141bf7f27: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t129;
    *(uint8_t*)0x7fff001fedfe = t130;
    *(uint8_t*)0x7fff001fedfd = t131;
    *(uint8_t*)0x7fff001fedfc = t132;
    *(uint8_t*)0x7fff001fedfb = t133;
    *(uint8_t*)0x7fff001fedfa = t134;
    *(uint8_t*)0x7fff001fedf9 = t135;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x141bf7f30: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141bf7f5b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe5b86f2c207fb08b;

    // 0x141bf7f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe5b86f2c207fb08c;

    // 0x141bf7f9a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t136;
    *(uint8_t*)0x7fff001fecbe = t137;
    *(uint8_t*)0x7fff001fecbd = t138;
    *(uint8_t*)0x7fff001fecbc = t139;
    *(uint8_t*)0x7fff001fecbb = t140;
    *(uint8_t*)0x7fff001fecba = t141;
    *(uint8_t*)0x7fff001fecb9 = t142;
    *(uint64_t*)0x7fff001fecb8 = v2922;

    // 0x141bf7fb9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t143;
    *(uint8_t*)0x7fff001fecc6 = t144;
    *(uint8_t*)0x7fff001fecc5 = t145;
    *(uint8_t*)0x7fff001fecc4 = t146;
    *(uint8_t*)0x7fff001fecc3 = t147;
    *(uint8_t*)0x7fff001fecc2 = t148;
    *(uint8_t*)0x7fff001fecc1 = t149;
    *(uint64_t*)0x7fff001fecc0 = v2959;

    // 0x141bf7fd0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t150;
    *(uint8_t*)0x7fff001fecb6 = t151;
    *(uint8_t*)0x7fff001fecb5 = t152;
    *(uint8_t*)0x7fff001fecb4 = t153;
    *(uint8_t*)0x7fff001fecb3 = t154;
    *(uint8_t*)0x7fff001fecb2 = t155;
    *(uint8_t*)0x7fff001fecb1 = t156;
    *(uint64_t*)0x7fff001fecb0 = v2974;

    // 0x141bf7fdf: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2987;

    // 0x141bf7feb: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t157;
    *(uint8_t*)0x7fff001fecae = t158;
    *(uint8_t*)0x7fff001fecad = t159;
    *(uint8_t*)0x7fff001fecac = t160;
    *(uint8_t*)0x7fff001fecab = t161;
    *(uint8_t*)0x7fff001fecaa = t162;
    *(uint8_t*)0x7fff001feca9 = t163;
    *(uint64_t*)0x7fff001feca8 = v3000;

    // 0x141bf7ffa: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t164;
    *(uint8_t*)0x7fff001fec8e = t165;
    *(uint8_t*)0x7fff001fec8d = t166;
    *(uint8_t*)0x7fff001fec8c = t167;
    *(uint8_t*)0x7fff001fec8b = t168;
    *(uint8_t*)0x7fff001fec8a = t169;
    *(uint8_t*)0x7fff001fec89 = t170;
    *(uint64_t*)0x7fff001fec88 = v3013;

    // 0x141bf8009: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t171;
    *(uint8_t*)0x7fff001feca6 = t172;
    *(uint8_t*)0x7fff001feca5 = t173;
    *(uint8_t*)0x7fff001feca4 = t174;
    *(uint8_t*)0x7fff001feca3 = t175;
    *(uint8_t*)0x7fff001feca2 = t176;
    *(uint8_t*)0x7fff001feca1 = t177;
    *(uint64_t*)0x7fff001feca0 = v3026;

    // 0x141bf8018: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t178;
    *(uint8_t*)0x7fff001fed76 = t179;
    *(uint8_t*)0x7fff001fed75 = t180;
    *(uint8_t*)0x7fff001fed74 = t181;
    *(uint8_t*)0x7fff001fed73 = t182;
    *(uint8_t*)0x7fff001fed72 = t183;
    *(uint8_t*)0x7fff001fed71 = t184;
    *(uint64_t*)0x7fff001fed70 = v3039;

    // 0x141bf8027: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t185;
    *(uint8_t*)0x7fff001fec96 = t186;
    *(uint8_t*)0x7fff001fec95 = t187;
    *(uint8_t*)0x7fff001fec94 = t188;
    *(uint8_t*)0x7fff001fec93 = t189;
    *(uint8_t*)0x7fff001fec92 = t190;
    *(uint8_t*)0x7fff001fec91 = t191;
    *(uint64_t*)0x7fff001fec90 = v3052;

    // 0x141bf8036: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v3065;

    // 0x141bf8045: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v3078;

    // 0x141bf8073: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0xf = 0x42;
    *(uint8_t*)0xe = 0xce;
    *(uint8_t*)0xd = 0x9f;
    *(uint8_t*)0xc = 0xa2;
    *(uint8_t*)0xb = 0x3a;
    *(uint8_t*)0xa = 0x13;
    *(uint8_t*)0x9 = 0xff;
    *(uint8_t*)0x8 = 0x2e;
    *(uint8_t*)0x7 = 0xa6;
    *(uint8_t*)0x6 = 0x6c;
    *(uint8_t*)0x5 = 0x13;
    *(uint8_t*)0x4 = 0xef;
    *(uint8_t*)0x3 = 0x3d;
    *(uint8_t*)0x2 = 0xd2;
    *(uint8_t*)0x1 = 0x3b;
    *(uint128_t*)0x0 = 0x42ce9fa23a13ff2ea66c13ef3dd23b9d;

    // 0x141bf80b7: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x13 = 0x3f;
    *(uint8_t*)0x12 = 0x6f;
    *(uint8_t*)0x11 = 0x50;
    *(uint8_t*)0x10 = 0xa3;
    *(uint32_t*)0x10 = 0x3f6f50a3;

    // 0x141bf8108: mov qword ptr [rbp - 0x198], r8
    *(uint64_t*)0x7fff001fec98 = v3268;

    // 0x141bf811f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t192;
    *(uint8_t*)0x7fff001fec86 = t193;
    *(uint8_t*)0x7fff001fec85 = t194;
    *(uint8_t*)0x7fff001fec84 = t195;
    *(uint8_t*)0x7fff001fec83 = t196;
    *(uint8_t*)0x7fff001fec82 = t197;
    *(uint8_t*)0x7fff001fec81 = t198;
    *(uint64_t*)0x7fff001fec80 = v3297;

    // 0x141bf8129: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v3289;

    // 0x141bf8137: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2939;

    // 0x141bf814a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x9a5a70651f1a87ec;

    // 0x141bf819d: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2949;

    // 0x141bf81d8: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x70;
    *(uint64_t*)0x7fff001ff008 = v3514;

    // 0x141bf821b: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v2972;

    // 0x141bf8247: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3633;

    // 0x141bf8286: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v3697;

    // 0x141bf82e1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3800;

    // 0x141bf831d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3864;

    // 0x141bf834b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3924;

    // 0x141bf8373: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3974;

    // 0x141bf8384: cmp r8, rax
    *(bytes<0>*)<sym> = 0x36bc680735166589;

    // 0x141bf8398: cmp r8, rax
    *(bytes<0>*)<sym> = 0x36bc68073516658a;

    // 0x141bf83cc: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v3598;

    // 0x141bf83e0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4110;

    // 0x141bf844e: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3425;

    // 0x141bf845c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4271;

    // 0x141bf847d: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3437;

    // 0x141bf84ab: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4369;

    // 0x141bf84fb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4461;

    // 0x141bf8502: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x141bf850f: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4024;

    // 0x141bf851a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4516;

    // 0x141bf8522: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4531;

    // 0x141bf8576: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8580: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85a8: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85bc: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85fa: cmp qword ptr [rbp - 0x58], r12
    *(bytes<0>*)<sym> = v4461;

    // 0x141bf8602: cmp rsi, r12
    *(bytes<0>*)<sym> = v4555;

    // 0x141bf8623: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8632: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf867c: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v5050;

    // 0x141bf8726: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v5268;

    // 0x141bf8730: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v5287;

    // 0x141bf8753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6558364cfc7e8f9d;

    // 0x141bf875c: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5339;

    // 0x141bf879f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb0d64a5f2e29af97;

    // 0x141bf87e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc67533bdd323e2f9;

    // 0x141bf87fd: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5518;

    // 0x141bf8813: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5535;

    // 0x141bf882c: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5552;

    // 0x141bf884a: mov dword ptr [rbp - 0xa4], ecx
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141bf88bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5693;

    // 0x141bf88fe: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5773;

    // 0x141bf890a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5793;

    // 0x141bf891e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5819;

    // 0x141bf8987: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5935;

    // 0x141bf899f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5959;

    // 0x141bf89d2: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v6030;

    // 0x141bf8ac1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6309;

    // 0x141bf8b0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x843b6c6dd2af257f;

    // 0x141bf8b22: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v6418;

    // 0x141bf8b58: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v6489;

    // 0x141bf8b65: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v6120;

    // 0x141bf8b6f: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v6326;

    // 0x141bf8c06: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6696;

    // 0x141bf8c1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2183341fd0ff0390;

    // 0x141bf8c61: cmp r12, rax
    *(bytes<0>*)<sym> = 0x324f3c2ff0b0911e;

    // 0x141bf8c69: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141bf8c7c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6606;

    // 0x141bf8cb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xddf5679c49e8f9a6;

    // 0x141bf8cbd: mov dword ptr [rbp - 0x9c], eax
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141bf8cf7: mov qword ptr [r12 + rcx], r11
    *(uint64_t*)0x7fff001fec60 = v6977;

    // 0x141bf8d4e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7091;

    // 0x141bf8d65: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7124;

    // 0x141bf8df9: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7089;

    // 0x141bf8e1a: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7371;

    // 0x141bf8e21: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v7389;

    // 0x141bf8e2e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7409;

    // 0x141bf8e4a: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v7447;

    // 0x141bf8e4e: mov qword ptr [r12 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v7284;

    // 0x141bf8e53: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
    *(uint64_t*)0x7fff001fee70 = v7349;

    // 0x141bf8e70: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v7513;

    // 0x141bf8ec9: or eax, r9d
    *(bytes<0>*)<sym> = t206;

    // 0x141bf8ecc: cmp rdi, rbx
    *(bytes<0>*)<sym> = v7609;

    // 0x141bf8ecf: adc r13d, r9d
    *(bytes<0>*)<sym> = t207;

    // 0x141bf8ed5: cmp rdi, r8
    *(bytes<0>*)<sym> = v7609;

    // 0x141bf8ed8: sbb r13d, eax
    *(bytes<0>*)<sym> = t208;

    // 0x141bf8edb: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
    *(uint64_t*)0x7fff001fee90 = v7576;

    // 0x141bf8f1e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
    *(uint64_t*)0x7fff001feec8 = v7788;

    // 0x141bf8f46: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v7824;

    // 0x141bf8f4e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v7728;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    *(bytes<0>*)<sym> = t230;

    // 0x141bf8f99: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7923;

    // 0x141bf8fb9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t231;
    *(uint8_t*)0x7fff001fef3e = t232;
    *(uint8_t*)0x7fff001fef3d = t233;
    *(uint8_t*)0x7fff001fef3c = t234;
    *(uint8_t*)0x7fff001fef3b = t235;
    *(uint8_t*)0x7fff001fef3a = t236;
    *(uint8_t*)0x7fff001fef39 = t237;
    *(uint64_t*)0x7fff001fef38 = v7958;

    // 0x141bf8fd9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7991;

    // 0x141bf8ff9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t238;
    *(uint8_t*)0x7fff001fef46 = t239;
    *(uint8_t*)0x7fff001fef45 = t240;
    *(uint8_t*)0x7fff001fef44 = t241;
    *(uint8_t*)0x7fff001fef43 = t242;
    *(uint8_t*)0x7fff001fef42 = t243;
    *(uint8_t*)0x7fff001fef41 = t244;
    *(uint64_t*)0x7fff001fef40 = v8038;

    // 0x141bf9024: mov qword ptr [r12 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v8095;

    // 0x141bf9044: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t245;
    *(uint8_t*)0x7fff001fef96 = t246;
    *(uint8_t*)0x7fff001fef95 = t247;
    *(uint8_t*)0x7fff001fef94 = t248;
    *(uint8_t*)0x7fff001fef93 = t249;
    *(uint8_t*)0x7fff001fef92 = t250;
    *(uint8_t*)0x7fff001fef91 = t251;
    *(uint64_t*)0x7fff001fef90 = v8130;

    // 0x141bf9082: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v8197;

    // 0x141bf911d: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8369;

    // 0x141bf9125: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8377;

    // 0x141bf916f: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8498;

    // 0x141bf91d2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8597;

    // 0x141bf91f4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8627;

    // 0x141bf922e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8682;

    // 0x140466615: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x140466619;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fee38 = v8877;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t252;
    *(uint8_t*)0x7fff001fee66 = t253;
    *(uint8_t*)0x7fff001fee65 = t254;
    *(uint8_t*)0x7fff001fee64 = t255;
    *(uint8_t*)0x7fff001fee63 = t256;
    *(uint8_t*)0x7fff001fee62 = t257;
    *(uint8_t*)0x7fff001fee61 = t258;
    *(uint64_t*)0x7fff001fee60 = v8883;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8887;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t259;
    *(uint8_t*)0x7fff001fee86 = t260;
    *(uint8_t*)0x7fff001fee85 = t261;
    *(uint8_t*)0x7fff001fee84 = t262;
    *(uint8_t*)0x7fff001fee83 = t263;
    *(uint8_t*)0x7fff001fee82 = t264;
    *(uint8_t*)0x7fff001fee81 = t265;
    *(uint64_t*)0x7fff001fee80 = v8889;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t266;
    *(uint8_t*)0x7fff001feebe = t267;
    *(uint8_t*)0x7fff001feebd = t268;
    *(uint8_t*)0x7fff001feebc = t269;
    *(uint8_t*)0x7fff001feebb = t270;
    *(uint8_t*)0x7fff001feeba = t271;
    *(uint8_t*)0x7fff001feeb9 = t272;
    *(uint64_t*)0x7fff001feeb8 = v8897;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8909;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9163;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9177;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9211;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9224;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t273;
    *(uint8_t*)0x7fff001fee1e = t274;
    *(uint8_t*)0x7fff001fee1d = t275;
    *(uint8_t*)0x7fff001fee1c = t276;
    *(uint8_t*)0x7fff001fee1b = t277;
    *(uint8_t*)0x7fff001fee1a = t278;
    *(uint8_t*)0x7fff001fee19 = t279;
    *(uint64_t*)0x7fff001fee18 = v8927;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9286;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t280;
    *(uint8_t*)0x7fff001fef1e = t281;
    *(uint8_t*)0x7fff001fef1d = t282;
    *(uint8_t*)0x7fff001fef1c = t283;
    *(uint8_t*)0x7fff001fef1b = t284;
    *(uint8_t*)0x7fff001fef1a = t285;
    *(uint8_t*)0x7fff001fef19 = t286;
    *(uint64_t*)0x7fff001fef18 = v8907;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9302;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v8911;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t294;
    *(uint8_t*)0x7fff001fef36 = t295;
    *(uint8_t*)0x7fff001fef35 = t296;
    *(uint8_t*)0x7fff001fef34 = t297;
    *(uint8_t*)0x7fff001fef33 = t298;
    *(uint8_t*)0x7fff001fef32 = t299;
    *(uint8_t*)0x7fff001fef31 = t300;
    *(uint64_t*)0x7fff001fef30 = v8913;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8915;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v8919;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8921;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t301;
    *(uint8_t*)0x7fff001fef86 = t302;
    *(uint8_t*)0x7fff001fef85 = t303;
    *(uint8_t*)0x7fff001fef84 = t304;
    *(uint8_t*)0x7fff001fef83 = t305;
    *(uint8_t*)0x7fff001fef82 = t306;
    *(uint8_t*)0x7fff001fef81 = t307;
    *(uint64_t*)0x7fff001fef80 = v9299;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v8929;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x42;
    *(uint8_t*)0x7fff001fef9e = 0xce;
    *(uint8_t*)0x7fff001fef9d = 0x9f;
    *(uint8_t*)0x7fff001fef9c = 0xa2;
    *(uint8_t*)0x7fff001fef9b = 0x3a;
    *(uint8_t*)0x7fff001fef9a = 0x13;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint128_t*)0x7fff001fef90 = 0x42ce9fa23a13ff2ea66c13ef3dd23b9d;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x7f;
    *(uint8_t*)0x7fff001fefa4 = 0xff;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x1f;
    *(uint8_t*)0x7fff001fefa1 = 0xf0;
    *(uint64_t*)0x7fff001fefa0 = v8933;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1414e58e3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9602;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9624;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t308;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v9020;
    *(uint8_t*)0x7fff001fedbe = v9021;
    *(uint8_t*)0x7fff001fedbd = v9022;
    *(uint8_t*)0x7fff001fedbc = v9023;
    *(uint8_t*)0x7fff001fedbb = v9024;
    *(uint8_t*)0x7fff001fedba = v9025;
    *(uint8_t*)0x7fff001fedb9 = v9026;
    *(uint8_t*)0x7fff001fedb7 = v9001;
    *(uint8_t*)0x7fff001fedb6 = v9002;
    *(uint8_t*)0x7fff001fedb5 = v9003;
    *(uint8_t*)0x7fff001fedb4 = v9004;
    *(uint8_t*)0x7fff001fedb3 = v9005;
    *(uint8_t*)0x7fff001fedb2 = v9006;
    *(uint8_t*)0x7fff001fedb1 = v9007;
    *(uint128_t*)0x7fff001fedb0 = v9733;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t309;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9061;
    *(uint8_t*)0x7fff001fedde = v9062;
    *(uint8_t*)0x7fff001feddd = v9063;
    *(uint8_t*)0x7fff001feddc = v9064;
    *(uint8_t*)0x7fff001feddb = v9065;
    *(uint8_t*)0x7fff001fedda = v9066;
    *(uint8_t*)0x7fff001fedd9 = v9067;
    *(uint8_t*)0x7fff001fedd7 = v9050;
    *(uint8_t*)0x7fff001fedd6 = v9051;
    *(uint8_t*)0x7fff001fedd5 = v9052;
    *(uint8_t*)0x7fff001fedd4 = v9053;
    *(uint8_t*)0x7fff001fedd3 = v9054;
    *(uint8_t*)0x7fff001fedd2 = v9055;
    *(uint8_t*)0x7fff001fedd1 = v9056;
    *(uint128_t*)0x7fff001fedd0 = v9810;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t310;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9167;
    *(uint8_t*)0x7fff001fee1e = v9168;
    *(uint8_t*)0x7fff001fee1d = v9169;
    *(uint8_t*)0x7fff001fee1c = v9170;
    *(uint8_t*)0x7fff001fee1b = v9171;
    *(uint8_t*)0x7fff001fee1a = v9172;
    *(uint8_t*)0x7fff001fee19 = v9173;
    *(uint8_t*)0x7fff001fee17 = v9129;
    *(uint8_t*)0x7fff001fee16 = v9130;
    *(uint8_t*)0x7fff001fee15 = v9131;
    *(uint8_t*)0x7fff001fee14 = v9132;
    *(uint8_t*)0x7fff001fee13 = v9133;
    *(uint8_t*)0x7fff001fee12 = v9134;
    *(uint8_t*)0x7fff001fee11 = v9135;
    *(uint128_t*)0x7fff001fee10 = v9963;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t311;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v9357;
    *(uint8_t*)0x7fff001fee7e = v9358;
    *(uint8_t*)0x7fff001fee7d = v9359;
    *(uint8_t*)0x7fff001fee7c = v9360;
    *(uint8_t*)0x7fff001fee7b = v9361;
    *(uint8_t*)0x7fff001fee7a = v9362;
    *(uint8_t*)0x7fff001fee79 = v9363;
    *(uint8_t*)0x7fff001fee77 = v9346;
    *(uint8_t*)0x7fff001fee76 = v9347;
    *(uint8_t*)0x7fff001fee75 = v9348;
    *(uint8_t*)0x7fff001fee74 = v9349;
    *(uint8_t*)0x7fff001fee73 = v9350;
    *(uint8_t*)0x7fff001fee72 = v9351;
    *(uint8_t*)0x7fff001fee71 = v9352;
    *(uint128_t*)0x7fff001fee70 = v10192;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t312;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9379;
    *(uint8_t*)0x7fff001fee8e = v9380;
    *(uint8_t*)0x7fff001fee8d = v9381;
    *(uint8_t*)0x7fff001fee8c = v9382;
    *(uint8_t*)0x7fff001fee8b = v9383;
    *(uint8_t*)0x7fff001fee8a = v9384;
    *(uint8_t*)0x7fff001fee89 = v9385;
    *(uint8_t*)0x7fff001fee87 = v9368;
    *(uint8_t*)0x7fff001fee86 = v9369;
    *(uint8_t*)0x7fff001fee85 = v9370;
    *(uint8_t*)0x7fff001fee84 = v9371;
    *(uint8_t*)0x7fff001fee83 = v9372;
    *(uint8_t*)0x7fff001fee82 = v9373;
    *(uint8_t*)0x7fff001fee81 = v9374;
    *(uint128_t*)0x7fff001fee80 = v10231;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t313;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9480;
    *(uint8_t*)0x7fff001feede = v9481;
    *(uint8_t*)0x7fff001feedd = v9482;
    *(uint8_t*)0x7fff001feedc = v9483;
    *(uint8_t*)0x7fff001feedb = v9484;
    *(uint8_t*)0x7fff001feeda = v9485;
    *(uint8_t*)0x7fff001feed9 = v9486;
    *(uint8_t*)0x7fff001feed7 = v9461;
    *(uint8_t*)0x7fff001feed6 = v9462;
    *(uint8_t*)0x7fff001feed5 = v9463;
    *(uint8_t*)0x7fff001feed4 = v9464;
    *(uint8_t*)0x7fff001feed3 = v9465;
    *(uint8_t*)0x7fff001feed2 = v9466;
    *(uint8_t*)0x7fff001feed1 = v9467;
    *(uint128_t*)0x7fff001feed0 = v10422;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feef0 = 0x7fff001ff02042ce9fa23a13ff2e;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274adfa: mov qword ptr [r8 - 8], r9
    *(uint8_t*)0x7fff001feff7 = t314;
    *(uint8_t*)0x7fff001feff6 = t315;
    *(uint8_t*)0x7fff001feff5 = t316;
    *(uint8_t*)0x7fff001feff4 = t317;
    *(uint8_t*)0x7fff001feff3 = t318;
    *(uint8_t*)0x7fff001feff2 = t319;
    *(uint8_t*)0x7fff001feff1 = t320;
    *(uint64_t*)0x7fff001feff0 = v10644;

    // 0x14274adfe: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t321;
    *(uint8_t*)0x7fff001fefee = t322;
    *(uint8_t*)0x7fff001fefed = t323;
    *(uint8_t*)0x7fff001fefec = t324;
    *(uint8_t*)0x7fff001fefeb = t325;
    *(uint8_t*)0x7fff001fefea = t326;
    *(uint8_t*)0x7fff001fefe9 = t327;
    *(uint64_t*)0x7fff001fefe8 = v10636;

    // 0x14274ae02: mov qword ptr [r8 - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v10634;

    // 0x14274ae06: mov qword ptr [r8 - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t328;
    *(uint8_t*)0x7fff001fefde = t329;
    *(uint8_t*)0x7fff001fefdd = t330;
    *(uint8_t*)0x7fff001fefdc = t331;
    *(uint8_t*)0x7fff001fefdb = t332;
    *(uint8_t*)0x7fff001fefda = t333;
    *(uint8_t*)0x7fff001fefd9 = t334;
    *(uint64_t*)0x7fff001fefd8 = v10638;

    // 0x14274ae0a: mov qword ptr [r8 - 0x28], r11
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint64_t*)0x7fff001fefd0 = v10648;

    // 0x14274ae0e: mov qword ptr [r8 - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t335;
    *(uint8_t*)0x7fff001fefce = t336;
    *(uint8_t*)0x7fff001fefcd = t337;
    *(uint8_t*)0x7fff001fefcc = t338;
    *(uint8_t*)0x7fff001fefcb = t339;
    *(uint8_t*)0x7fff001fefca = t340;
    *(uint8_t*)0x7fff001fefc9 = t341;
    *(uint64_t*)0x7fff001fefc8 = v10646;

    // 0x14274ae16: mov qword ptr [r8 - 0x68], 0xeacd96e
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0xe;
    *(uint8_t*)0x7fff001fef92 = 0xac;
    *(uint8_t*)0x7fff001fef91 = 0xd9;
    *(uint64_t*)0x7fff001fef90 = 0xeacd96e;

    // 0x14274ae1e: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v10718;

    // 0x14274ae2c: mov qword ptr [r8 - 0xa0], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x21;
    *(uint64_t*)0x7fff001fef58 = v10742;

    // 0x14274ae4d: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fed90 = v10766;

    // 0x14274ae51: mov qword ptr [r12 + 0x48], rbx
    *(uint64_t*)0x7fff001fedd8 = v10650;

    // 0x14274ae56: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v10718;

    // 0x14274ae5e: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fee88 = v10632;

    // 0x14274ae6a: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001feef8 = v10817;

    // 0x14049047e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x49;
    *(uint8_t*)0x7fff001fef49 = 0x4;
    *(uint64_t*)0x7fff001fef48 = 0x140490482;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed80 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed88 = v10858;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedb7 = t342;
    *(uint8_t*)0x7fff001fedb6 = t343;
    *(uint8_t*)0x7fff001fedb5 = t344;
    *(uint8_t*)0x7fff001fedb4 = t345;
    *(uint8_t*)0x7fff001fedb3 = t346;
    *(uint8_t*)0x7fff001fedb2 = t347;
    *(uint8_t*)0x7fff001fedb1 = t348;
    *(uint64_t*)0x7fff001fedb0 = v10864;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedc8 = v10868;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fedd0 = v10870;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee0f = t349;
    *(uint8_t*)0x7fff001fee0e = t350;
    *(uint8_t*)0x7fff001fee0d = t351;
    *(uint8_t*)0x7fff001fee0c = t352;
    *(uint8_t*)0x7fff001fee0b = t353;
    *(uint8_t*)0x7fff001fee0a = t354;
    *(uint8_t*)0x7fff001fee09 = t355;
    *(uint64_t*)0x7fff001fee08 = v10878;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed78 = v10890;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee10 = v11144;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed78 = v11158;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee28 = v11192;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed70 = v11205;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed6f = t356;
    *(uint8_t*)0x7fff001fed6e = t357;
    *(uint8_t*)0x7fff001fed6d = t358;
    *(uint8_t*)0x7fff001fed6c = t359;
    *(uint8_t*)0x7fff001fed6b = t360;
    *(uint8_t*)0x7fff001fed6a = t361;
    *(uint8_t*)0x7fff001fed69 = t362;
    *(uint64_t*)0x7fff001fed68 = v10908;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee40 = v11267;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee6f = t363;
    *(uint8_t*)0x7fff001fee6e = t364;
    *(uint8_t*)0x7fff001fee6d = t365;
    *(uint8_t*)0x7fff001fee6c = t366;
    *(uint8_t*)0x7fff001fee6b = t367;
    *(uint8_t*)0x7fff001fee6a = t368;
    *(uint8_t*)0x7fff001fee69 = t369;
    *(uint64_t*)0x7fff001fee68 = v10888;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee70 = v11283;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee7f = t370;
    *(uint8_t*)0x7fff001fee7e = t371;
    *(uint8_t*)0x7fff001fee7d = t372;
    *(uint8_t*)0x7fff001fee7c = t373;
    *(uint8_t*)0x7fff001fee7b = t374;
    *(uint8_t*)0x7fff001fee7a = t375;
    *(uint8_t*)0x7fff001fee79 = t376;
    *(uint64_t*)0x7fff001fee78 = v10892;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fee80 = v10894;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee88 = v10896;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint64_t*)0x7fff001feea0 = v10900;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feea8 = v10902;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feed7 = t377;
    *(uint8_t*)0x7fff001feed6 = t378;
    *(uint8_t*)0x7fff001feed5 = t379;
    *(uint8_t*)0x7fff001feed4 = t380;
    *(uint8_t*)0x7fff001feed3 = t381;
    *(uint8_t*)0x7fff001feed2 = t382;
    *(uint8_t*)0x7fff001feed1 = t383;
    *(uint64_t*)0x7fff001feed0 = v11280;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001feed8 = v10910;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feee7 = 0xa6;
    *(uint8_t*)0x7fff001feee6 = 0x6c;
    *(uint8_t*)0x7fff001feee5 = 0x13;
    *(uint8_t*)0x7fff001feee4 = 0xef;
    *(uint8_t*)0x7fff001feee3 = 0x3d;
    *(uint8_t*)0x7fff001feee2 = 0xd2;
    *(uint8_t*)0x7fff001feee1 = 0x3b;
    *(uint128_t*)0x7fff001feee0 = 0x42ce9fa23a13ff2ea66c13ef3dd23b9d;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x39;
    *(uint8_t*)0x7fff001feef1 = 0xcb;
    *(uint64_t*)0x7fff001feef0 = v10914;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef1f = 0xff;
    *(uint8_t*)0x7fff001fef1e = 0xff;
    *(uint8_t*)0x7fff001fef1d = 0xff;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0xff;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xff;
    *(uint64_t*)0x7fff001fef18 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0x89;
    *(uint64_t*)0x7fff001fef20 = v11583;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11605;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t384;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v11001;
    *(uint8_t*)0x7fff001fed4e = v11002;
    *(uint8_t*)0x7fff001fed4d = v11003;
    *(uint8_t*)0x7fff001fed4c = v11004;
    *(uint8_t*)0x7fff001fed4b = v11005;
    *(uint8_t*)0x7fff001fed4a = v11006;
    *(uint8_t*)0x7fff001fed49 = v11007;
    *(uint8_t*)0x7fff001fed47 = v10982;
    *(uint8_t*)0x7fff001fed46 = v10983;
    *(uint8_t*)0x7fff001fed45 = v10984;
    *(uint8_t*)0x7fff001fed44 = v10985;
    *(uint8_t*)0x7fff001fed43 = v10986;
    *(uint8_t*)0x7fff001fed42 = v10987;
    *(uint8_t*)0x7fff001fed41 = v10988;
    *(uint128_t*)0x7fff001fed40 = v11714;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t385;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v11148;
    *(uint8_t*)0x7fff001fedae = v11149;
    *(uint8_t*)0x7fff001fedad = v11150;
    *(uint8_t*)0x7fff001fedac = v11151;
    *(uint8_t*)0x7fff001fedab = v11152;
    *(uint8_t*)0x7fff001fedaa = v11153;
    *(uint8_t*)0x7fff001feda9 = v11154;
    *(uint8_t*)0x7fff001feda7 = v11110;
    *(uint8_t*)0x7fff001feda6 = v11111;
    *(uint8_t*)0x7fff001feda5 = v11112;
    *(uint8_t*)0x7fff001feda4 = v11113;
    *(uint8_t*)0x7fff001feda3 = v11114;
    *(uint8_t*)0x7fff001feda2 = v11115;
    *(uint8_t*)0x7fff001feda1 = v11116;
    *(uint128_t*)0x7fff001feda0 = v11943;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t386;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v11338;
    *(uint8_t*)0x7fff001fee0e = v11339;
    *(uint8_t*)0x7fff001fee0d = v11340;
    *(uint8_t*)0x7fff001fee0c = v11341;
    *(uint8_t*)0x7fff001fee0b = v11342;
    *(uint8_t*)0x7fff001fee0a = v11343;
    *(uint8_t*)0x7fff001fee09 = v11344;
    *(uint8_t*)0x7fff001fee07 = v11327;
    *(uint8_t*)0x7fff001fee06 = v11328;
    *(uint8_t*)0x7fff001fee05 = v11329;
    *(uint8_t*)0x7fff001fee04 = v11330;
    *(uint8_t*)0x7fff001fee03 = v11331;
    *(uint8_t*)0x7fff001fee02 = v11332;
    *(uint8_t*)0x7fff001fee01 = v11333;
    *(uint128_t*)0x7fff001fee00 = v12172;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t387;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v11360;
    *(uint8_t*)0x7fff001fee1e = v11361;
    *(uint8_t*)0x7fff001fee1d = v11362;
    *(uint8_t*)0x7fff001fee1c = v11363;
    *(uint8_t*)0x7fff001fee1b = v11364;
    *(uint8_t*)0x7fff001fee1a = v11365;
    *(uint8_t*)0x7fff001fee19 = v11366;
    *(uint8_t*)0x7fff001fee17 = v11349;
    *(uint8_t*)0x7fff001fee16 = v11350;
    *(uint8_t*)0x7fff001fee15 = v11351;
    *(uint8_t*)0x7fff001fee14 = v11352;
    *(uint8_t*)0x7fff001fee13 = v11353;
    *(uint8_t*)0x7fff001fee12 = v11354;
    *(uint8_t*)0x7fff001fee11 = v11355;
    *(uint128_t*)0x7fff001fee10 = v12211;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t388;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v11461;
    *(uint8_t*)0x7fff001fee6e = v11462;
    *(uint8_t*)0x7fff001fee6d = v11463;
    *(uint8_t*)0x7fff001fee6c = v11464;
    *(uint8_t*)0x7fff001fee6b = v11465;
    *(uint8_t*)0x7fff001fee6a = v11466;
    *(uint8_t*)0x7fff001fee69 = v11467;
    *(uint8_t*)0x7fff001fee67 = v11442;
    *(uint8_t*)0x7fff001fee66 = v11443;
    *(uint8_t*)0x7fff001fee65 = v11444;
    *(uint8_t*)0x7fff001fee64 = v11445;
    *(uint8_t*)0x7fff001fee63 = v11446;
    *(uint8_t*)0x7fff001fee62 = v11447;
    *(uint8_t*)0x7fff001fee61 = v11448;
    *(uint128_t*)0x7fff001fee60 = v12402;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x39cb2f42ce9fa23a13ff2e;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
    *(uint64_t*)0x7fff001fef40 = v12612;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v12618;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xd8;
    *(uint64_t*)0x7fff001fef30 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v12658;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v12684;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0xd;
    *(uint8_t*)0x7fff001feee9 = 0x1f;
    *(uint64_t*)0x7fff001feee8 = v12702;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fed20 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint64_t*)0x7fff001fed48 = v12728;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001feda0 = v12682;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001fee00 = v12684;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee08 = v12768;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fee70 = v12658;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee88 = v12682;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x39;
    *(uint8_t*)0x7fff001feed9 = 0x4d;
    *(uint64_t*)0x7fff001feed8 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed10 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v12832;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fed40 = v12838;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed58 = v12842;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fed60 = v12844;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed98 = v12852;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed08 = v12864;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feda0 = v13118;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed08 = v13132;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fedb8 = v13166;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed08 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed00 = v13179;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v12882;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedd0 = v13241;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12862;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee00 = v13257;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee0f = t403;
    *(uint8_t*)0x7fff001fee0e = t404;
    *(uint8_t*)0x7fff001fee0d = t405;
    *(uint8_t*)0x7fff001fee0c = t406;
    *(uint8_t*)0x7fff001fee0b = t407;
    *(uint8_t*)0x7fff001fee0a = t408;
    *(uint8_t*)0x7fff001fee09 = t409;
    *(uint64_t*)0x7fff001fee08 = v12866;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint64_t*)0x7fff001fee10 = v12868;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee18 = v12870;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v12874;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v12876;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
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

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee67 = t410;
    *(uint8_t*)0x7fff001fee66 = t411;
    *(uint8_t*)0x7fff001fee65 = t412;
    *(uint8_t*)0x7fff001fee64 = t413;
    *(uint8_t*)0x7fff001fee63 = t414;
    *(uint8_t*)0x7fff001fee62 = t415;
    *(uint8_t*)0x7fff001fee61 = t416;
    *(uint64_t*)0x7fff001fee60 = v13254;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee68 = v12884;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x42;
    *(uint8_t*)0x7fff001fee7e = 0xce;
    *(uint8_t*)0x7fff001fee7d = 0x9f;
    *(uint8_t*)0x7fff001fee7c = 0xa2;
    *(uint8_t*)0x7fff001fee7b = 0x3a;
    *(uint8_t*)0x7fff001fee7a = 0x13;
    *(uint8_t*)0x7fff001fee79 = 0xff;
    *(uint8_t*)0x7fff001fee77 = 0xa6;
    *(uint8_t*)0x7fff001fee76 = 0x6c;
    *(uint8_t*)0x7fff001fee75 = 0x13;
    *(uint8_t*)0x7fff001fee74 = 0xef;
    *(uint8_t*)0x7fff001fee73 = 0x3d;
    *(uint8_t*)0x7fff001fee72 = 0xd2;
    *(uint8_t*)0x7fff001fee71 = 0x3b;
    *(uint128_t*)0x7fff001fee70 = 0x42ce9fa23a13ff2ea66c13ef3dd23b9d;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xef;
    *(uint64_t*)0x7fff001fee80 = v12888;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feeb0 = v13557;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13579;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x7a;
    *(uint8_t*)0x7fff001fec8e = 0xce;
    *(uint8_t*)0x7fff001fec8d = 0x67;
    *(uint8_t*)0x7fff001fec8c = 0x34;
    *(uint8_t*)0x7fff001fec8b = 0x8b;
    *(uint8_t*)0x7fff001fec8a = 0xf5;
    *(uint8_t*)0x7fff001fec89 = 0xc6;
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x7ace67348bf5c6930000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint128_t*)0x7fff001feca0 = 0x7fff001ff0200000600000000400;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x200007fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint128_t*)0x7fff001fed00 = 0x7fff001feed8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x7fff001fef100000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t417;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v13334;
    *(uint8_t*)0x7fff001fed5e = v13335;
    *(uint8_t*)0x7fff001fed5d = v13336;
    *(uint8_t*)0x7fff001fed5c = v13337;
    *(uint8_t*)0x7fff001fed5b = v13338;
    *(uint8_t*)0x7fff001fed5a = v13339;
    *(uint8_t*)0x7fff001fed59 = v13340;
    *(uint8_t*)0x7fff001fed57 = v13323;
    *(uint8_t*)0x7fff001fed56 = v13324;
    *(uint8_t*)0x7fff001fed55 = v13325;
    *(uint8_t*)0x7fff001fed54 = v13326;
    *(uint8_t*)0x7fff001fed53 = v13327;
    *(uint8_t*)0x7fff001fed52 = v13328;
    *(uint8_t*)0x7fff001fed51 = v13329;
    *(uint128_t*)0x7fff001fed50 = v14182;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t418;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v13435;
    *(uint8_t*)0x7fff001fedae = v13436;
    *(uint8_t*)0x7fff001fedad = v13437;
    *(uint8_t*)0x7fff001fedac = v13438;
    *(uint8_t*)0x7fff001fedab = v13439;
    *(uint8_t*)0x7fff001fedaa = v13440;
    *(uint8_t*)0x7fff001feda9 = v13441;
    *(uint8_t*)0x7fff001feda7 = v13416;
    *(uint8_t*)0x7fff001feda6 = v13417;
    *(uint8_t*)0x7fff001feda5 = v13418;
    *(uint8_t*)0x7fff001feda4 = v13419;
    *(uint8_t*)0x7fff001feda3 = v13420;
    *(uint8_t*)0x7fff001feda2 = v13421;
    *(uint8_t*)0x7fff001feda1 = v13422;
    *(uint128_t*)0x7fff001feda0 = v14373;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0xa6;
    *(uint8_t*)0x7fff001fedbe = 0x6c;
    *(uint8_t*)0x7fff001fedbd = 0x13;
    *(uint8_t*)0x7fff001fedbc = 0xef;
    *(uint8_t*)0x7fff001fedbb = 0x3d;
    *(uint8_t*)0x7fff001fedba = 0xd2;
    *(uint8_t*)0x7fff001fedb9 = 0x3b;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0xa66c13ef3dd23b9d00007fff001fef30;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0x42;
    *(uint8_t*)0x7fff001fedc6 = 0xce;
    *(uint8_t*)0x7fff001fedc5 = 0x9f;
    *(uint8_t*)0x7fff001fedc4 = 0xa2;
    *(uint8_t*)0x7fff001fedc3 = 0x3a;
    *(uint8_t*)0x7fff001fedc2 = 0x13;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint128_t*)0x7fff001fedc0 = 0x7fff001fef0842ce9fa23a13ff2e;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12874;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint64_t*)0x7fff001feed0 = v14613;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x7f;
    *(uint8_t*)0x7fff001feecc = 0xff;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x1f;
    *(uint8_t*)0x7fff001feec9 = 0xf0;
    *(uint64_t*)0x7fff001feec8 = v14601;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001feec7 = t419;
    *(uint8_t*)0x7fff001feec6 = t420;
    *(uint8_t*)0x7fff001feec5 = t421;
    *(uint8_t*)0x7fff001feec4 = t422;
    *(uint8_t*)0x7fff001feec3 = t423;
    *(uint8_t*)0x7fff001feec2 = t424;
    *(uint8_t*)0x7fff001feec1 = t425;
    *(uint64_t*)0x7fff001feec0 = v14611;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v14599;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xef;
    *(uint64_t*)0x7fff001feeb0 = v14603;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v14619;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v14615;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fee9f = t426;
    *(uint8_t*)0x7fff001fee9e = t427;
    *(uint8_t*)0x7fff001fee9d = t428;
    *(uint8_t*)0x7fff001fee9c = t429;
    *(uint8_t*)0x7fff001fee9b = t430;
    *(uint8_t*)0x7fff001fee9a = t431;
    *(uint8_t*)0x7fff001fee99 = t432;
    *(uint64_t*)0x7fff001fee98 = v14617;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v14621;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0xe;
    *(uint8_t*)0x7fff001fee92 = 0xac;
    *(uint8_t*)0x7fff001fee91 = 0xc8;
    *(uint64_t*)0x7fff001fee90 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v14726;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x1b;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint64_t*)0x7fff001fee28 = v14750;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fec67 = 0x27;
    *(uint8_t*)0x7fff001fec66 = 0xac;
    *(uint8_t*)0x7fff001fec65 = 0xff;
    *(uint8_t*)0x7fff001fec64 = 0x92;
    *(uint8_t*)0x7fff001fec63 = 0x29;
    *(uint8_t*)0x7fff001fec62 = 0xb4;
    *(uint8_t*)0x7fff001fec61 = 0xd8;
    *(uint64_t*)0x7fff001fec60 = v14765;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fece7 = 0x7a;
    *(uint8_t*)0x7fff001fece6 = 0xce;
    *(uint8_t*)0x7fff001fece5 = 0x67;
    *(uint8_t*)0x7fff001fece4 = 0x34;
    *(uint8_t*)0x7fff001fece3 = 0x8b;
    *(uint8_t*)0x7fff001fece2 = 0xf5;
    *(uint8_t*)0x7fff001fece1 = 0xc6;
    *(uint64_t*)0x7fff001fece0 = v14597;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v14726;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14595;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0xbb;
    *(uint64_t*)0x7fff001fec58 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x44;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee17 = 0x7a;
    *(uint8_t*)0x7fff001fee16 = 0xce;
    *(uint8_t*)0x7fff001fee15 = 0x67;
    *(uint8_t*)0x7fff001fee14 = 0x34;
    *(uint8_t*)0x7fff001fee13 = 0x8b;
    *(uint8_t*)0x7fff001fee12 = 0xf5;
    *(uint8_t*)0x7fff001fee11 = 0xc6;
    *(uint64_t*)0x7fff001fee10 = v14873;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint64_t*)0x7fff001fee08 = v14905;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee07 = t433;
    *(uint8_t*)0x7fff001fee06 = t434;
    *(uint8_t*)0x7fff001fee05 = t435;
    *(uint8_t*)0x7fff001fee04 = t436;
    *(uint8_t*)0x7fff001fee03 = t437;
    *(uint8_t*)0x7fff001fee02 = t438;
    *(uint8_t*)0x7fff001fee01 = t439;
    *(uint64_t*)0x7fff001fee00 = v14903;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = 0x1401b090d;

    // 0x92e408184cadab3c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = 0x40;
```
