# Devirtualized pseudocode — chain driver_14042543e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042543e` |
| seed | `0x3aa33ff9a01ac6cd` |
| insns_emulated | `4000` |
| expected_insns | `1852` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33668` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1759 |
| raw mem_writes | 5578 |
| stmts after lifting | 3244 |
| constant-only writes before fold | 1708 |
| constant-only writes after fold  | 1708 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 1123 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba3366a
```

## CSE common sub-expressions

```
    t1 = (v6115 * v2805)
    t2 = zext<?>(v6121)
    t3 = zext<?>(v6124)
    t4 = zext<?>(v6132)
    t5 = zext<?>(v6135)
    t6 = (v6176 >> 0x1f)
    t7 = zext<?>(v6185)
    t8 = zext<?>(v6188)
    t9 = concat(0x0, (((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v6213)
   t11 = zext<?>(v6216)
   t12 = (v6217 << 0x1f)
   t13 = (v6136 | v6221)
   t14 = zext<?>(v6235)
   t15 = (v6250 >> 0x3e)
   t16 = concat(0x0, extract<7:0>(v6252))
   t17 = concat(extract<63:8>(v6189), (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0))
   t18 = concat(extract<63:8>(v6214), ((v6282 == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0)))
   t21 = concat(0x0, ((((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6252)))
   t22 = zext<?>(v6309)
   t23 = (v6310 << 0x3e)
   t24 = (v6228 & v6319)
   t25 = (v6321 | v6312)
   t26 = (v6355 - v6328)
   t27 = zext<?>(v6541)
   t28 = zext<?>(v6544)
   t29 = concat(0x0, (((~(v6592) & ~(v6596)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v6600)
   t31 = (v6609 << 0x1f)
   t32 = (v6545 | v6619)
   t33 = zext<?>(v6650)
   t34 = concat(extract<63:8>(v6651), (((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0))
   t35 = concat(extract<63:8>(v6252), ((v6673 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((((~(v6592) & ~(v6596)) == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, (((((~(v6592) & ~(v6596)) == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)) | (((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, ((((((~(v6592) & ~(v6596)) == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)) | (((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6252)))
   t39 = zext<?>(v6700)
   t40 = (v6701 << 0x3e)
   t41 = (v6626 & v6710)
   t42 = (v6712 | v6703)
   t43 = (v6726 * v3059)
   t44 = zext<?>(v6741)
   t45 = zext<?>(v6786)
   t46 = zext<?>(v6794)
   t47 = (v6802 - v6719)
   t48 = zext<?>(v6823)
   t49 = zext<?>(v6826)
   t50 = concat(extract<63:16>(v6827), (extract<15:0>(v6826) + zext<?>(v6859)))
   t51 = zext<?>(v6873)
   t52 = zext<?>(v6882)
   t53 = zext<?>(v6890)
   t54 = (v6931 * v2805)
   t55 = (v6939 ^ v6937)
   t56 = (v6943 * v6937)
   t57 = (v6954 >> 0x3c)
   t58 = (v6963 >> 0x20)
   t59 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
   t60 = (v6972 ^ v6950)
   t61 = (v6989 * v6937)
   t62 = (v7002 ^ v7000)
   t63 = (v7004 * v7000)
   t64 = (v7015 >> 0x3c)
   t65 = (v7024 >> 0x20)
   t66 = (v7026 >> (zext<64>(extract<7:0>(v7017)) & 0x3f))
   t67 = (v7033 ^ v7011)
   t68 = (v7040 * v7000)
   t69 = (v6996 ^ v7047)
   t70 = (v7058 ^ v7051)
   t71 = (v7069 ^ v7067)
   t72 = (v7082 * v7067)
   t73 = (v7093 >> 0x3c)
   t74 = (v7102 >> 0x20)
   t75 = (v7104 >> (zext<64>(extract<7:0>(v7095)) & 0x3f))
   t76 = (v7111 ^ v7089)
   t77 = (v7118 * v7067)
   t78 = (v7125 ^ v7047)
   t79 = (v7147 ^ v7129)
   t80 = (v7149 | v7060)
   t81 = concat(0x0, ((v7168 == 1) ? 0x1 : 0x0))
   t82 = (v7174 ^ v7172)
   t83 = (v7176 * v7172)
   t84 = (v7187 >> 0x3c)
   t85 = (v7196 >> 0x20)
   t86 = (v7198 >> (zext<64>(extract<7:0>(v7189)) & 0x3f))
   t87 = (v7205 ^ v7183)
   t88 = (v7219 * v7172)
   t89 = (v7226 ^ v7047)
   t90 = concat(0x0, ((v7245 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v7251)
   t92 = (v6981 * v7252)
   t93 = (v7291 - v7259)
   t94 = (v7370 * v7274)
   t95 = (v7384 + v7343)
   t96 = (v7388 - v7380)
   t97 = (v7427 - v7406)
   t98 = (v7443 + v7435)
   t99 = (v7461 + v7406)
  t100 = (v7469 + v7477)
  t101 = (v7517 >> 0x25)
  t102 = (v7578 + v7586)
  t103 = (v7594 & v7519)
  t104 = (v7969 + v7967)
  t105 = (v7578 - v7590)
  t106 = (v7590 + v7568)
  t107 = (v8063 + v8055)
  t108 = (v8047 + v8029)
  t109 = (v8065 + v8123)
  t110 = (v8518 ^ v8516)
  t111 = (v8520 * v8516)
  t112 = (v8531 >> 0x3c)
  t113 = (v8540 >> 0x20)
  t114 = (v8542 >> (zext<64>(extract<7:0>(v8533)) & 0x3f))
  t115 = (v8549 ^ v8527)
  t116 = (v8576 * v8516)
  t117 = (v8583 ^ v7047)
  t118 = (v8648 + v8587)
  t119 = (v8683 - v8679)
  t120 = (v8693 + v8685)
  t121 = zext<?>(v8894)
  t122 = (v8695 * v8895)
  t123 = (v9102 - v8913)
  t124 = (v9118 + v9110)
  t125 = (v8679 + v8913)
  t126 = (v9145 - v9132)
  t127 = (v9163 + v9155)
  t128 = (v9177 ^ v9173)
  t129 = (v9179 * v9173)
  t130 = (v9190 >> 0x3c)
  t131 = (v9199 >> 0x20)
  t132 = (v9201 >> (zext<64>(extract<7:0>(v9192)) & 0x3f))
  t133 = (v9217 ^ v9215)
  t134 = (v9219 * v9215)
  t135 = (v9230 >> 0x3c)
  t136 = (v9239 >> 0x20)
  t137 = (v9241 >> (zext<64>(extract<7:0>(v9232)) & 0x3f))
  t138 = (v9208 ^ v9186)
  t139 = (v9255 * v9173)
  t140 = (v9248 ^ v9226)
  t141 = (v9266 * v9215)
  t142 = (v9262 ^ v9273)
  t143 = (v9284 ^ v9277)
  t144 = (v9295 ^ v9293)
  t145 = (v9297 * v9293)
  t146 = (v9308 >> 0x3c)
  t147 = (v9317 >> 0x20)
  t148 = (v9319 >> (zext<64>(extract<7:0>(v9310)) & 0x3f))
  t149 = (v9326 ^ v9304)
  t150 = (v9333 * v9293)
  t151 = (v9340 ^ v9273)
  t152 = (v9351 ^ v9344)
  t153 = (v9353 | v9286)
  t154 = concat(extract<63:8>(v9388), ((v9393 == 1) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v9388), (((v9393 == 1) ? 0x1 : 0x0) & 0x1))
  t156 = (v9406 ^ v9404)
  t157 = (v9408 * v9404)
  t158 = (v9419 >> 0x3c)
  t159 = (v9428 >> 0x20)
  t160 = (v9430 >> (zext<64>(extract<7:0>(v9421)) & 0x3f))
  t161 = (v9437 ^ v9415)
  t162 = (v9444 * v9404)
  t163 = (v9451 ^ v9273)
  t164 = concat(0x0, ((v9470 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v9477)
  t166 = zext<?>(v9480)
  t167 = (v9492 ^ v9490)
  t168 = (v9494 * v9490)
  t169 = (v9505 >> 0x3c)
  t170 = (v9514 >> 0x20)
  t171 = (v9516 >> (zext<64>(extract<7:0>(v9507)) & 0x3f))
  t172 = (v9523 ^ v9501)
  t173 = (v9530 * v9490)
  t174 = (v9537 ^ v9273)
  t175 = (v8648 + v9541)
  t176 = (v9559 - v8679)
  t177 = (v9567 - v8913)
  t178 = (v9583 - v9384)
  t179 = (v9599 + v9591)
  t180 = (v9619 + v9132)
  t181 = (v9635 + v9384)
  t182 = (v9601 * v9488)
  t183 = (v9643 + v9651)
  t184 = (v9717 - v9745)
  t185 = (v9767 + v9765)
  t186 = (v9783 - v9749)
  t187 = (v9790 - v9777)
  t188 = (v9806 + v9798)
  t189 = (v9825 - v9749)
  t190 = (v9827 + v9818)
  t191 = (v9808 * v9843)
  t192 = (v9835 - v9777)
  t193 = (v9849 - v9845)
  t194 = (v9865 + v9857)
  t195 = (v9877 - v9749)
  t196 = (v9889 - v9749)
  t197 = (v9749 + v9777)
  t198 = (v9879 - v9777)
  t199 = (v9893 - v9777)
  t200 = (v9901 + v9845)
  t201 = (v9909 - v9845)
  t202 = (v9917 - v9845)
  t203 = (v9955 + v9981)
  t204 = (v9971 - v9981)
  t205 = (v9993 * v9655)
  t206 = (v10001 + v9985)
  t207 = zext<?>(v10015)
  t208 = zext<?>(v10020)
  t209 = zext<?>(v10030)
  t210 = zext<?>(v10033)
  t211 = zext<?>(v10041)
  t212 = zext<?>(v10050)
  t213 = zext<?>(v10059)
  t214 = zext<?>(v10067)
  t215 = zext<?>(v10076)
  t216 = zext<?>(v10085)
  t217 = zext<?>(v10094)
  t218 = (v10102 >> 0x1f)
  t219 = zext<?>(v10111)
  t220 = zext<?>(v10114)
  t221 = (v10124 >> 0x1e)
  t222 = zext<?>(v10135)
  t223 = concat(0x0, (((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v10168)
  t225 = zext<?>(v10179)
  t226 = zext<?>(v10188)
  t227 = (v10189 << 0x1f)
  t228 = (v10095 | v10199)
  t229 = zext<?>(v10213)
  t230 = (v10126 >> 0x3e)
  t231 = zext<?>(v10228)
  t232 = concat(extract<63:8>(v10214), (((~(v10238) & ~(v10242)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v10246)
  t234 = zext<?>(v10254)
  t235 = concat(extract<63:8>(v10255), ((v10268 == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, ((((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, (((((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10238) & ~(v10242)) == 1) ? 0x1 : 0x0)))
  t238 = concat(extract<63:8>(v10221), (extract<7:0>(v10221) + zext<?>(v10288)))
  t239 = concat(extract<63:8>(v10221), ((extract<7:0>(v10221) + zext<?>(v10288)) - (((((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10238) & ~(v10242)) == 1) ? 0x1 : 0x0))))
  t240 = concat(extract<63:8>(v10221), (((extract<7:0>(v10221) + zext<?>(v10288)) - (((((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10238) & ~(v10242)) == 1) ? 0x1 : 0x0))) + 0x2))
  t241 = zext<?>(v10319)
  t242 = (v10320 << 0x3e)
  t243 = (v10206 & v10329)
  t244 = (v10331 | v10322)
  t245 = (v10370 | v10372)
  t246 = (v10354 | v10374)
  t247 = (v10399 - v10338)
  t248 = (v10401 * v10392)
  t249 = (v10417 - v10338)
  t250 = (v10409 + v10338)
  t251 = (v10424 - v10413)
  t252 = (v10448 + v10440)
  t253 = (v10458 | v9979)
  t254 = (v10450 * v10460)
  t255 = (v10467 + v10432)
  t256 = (v10580 * v10363)
  t257 = -(v10588)
  t258 = (v10600 + v10588)
  t259 = (v10608 * v10471)
  t260 = (v10616 + v10624)
  t261 = (0xb23a0 + (v10804 + v10806))
  t262 = concat(extract<63:8>(v10005), 0x0)
  t263 = concat(extract<63:8>(v10484), 0x0)
  t264 = (v10927 ^ v10923)
  t265 = (v10929 * v10923)
  t266 = (v10940 >> 0x3c)
  t267 = (v10949 >> 0x20)
  t268 = (v10951 >> (zext<64>(extract<7:0>(v10942)) & 0x3f))
  t269 = zext<?>(v10965)
  t270 = zext<?>(v10973)
  t271 = (v10980 ^ v10978)
  t272 = (v10982 * v10978)
  t273 = (v10993 >> 0x3c)
  t274 = (v10989 >> 0x20)
  t275 = (v11004 >> (zext<64>(extract<7:0>(v10997)) & 0x3f))
  t276 = zext<?>(v11018)
  t277 = zext<?>(v11026)
  t278 = zext<?>(v11031)
  t279 = concat(extract<63:8>(v11041), (extract<7:0>(v11031) ^ 0xf7))
  t280 = concat(extract<63:8>(v11041), ((extract<7:0>(v11031) ^ 0xf7) + 0xc6))
  t281 = zext<?>(v11060)
  t282 = zext<?>(v11063)
  t283 = concat(extract<63:8>(v11032), (extract<7:0>(v11031) ^ 0x21))
  t284 = concat(extract<63:8>(v11032), ((extract<7:0>(v11031) ^ 0x21) + 0x76))
  t285 = zext<?>(v11086)
  t286 = zext<?>(v11096)
  t287 = zext<?>(v11099)
  t288 = zext<?>(v11121)
  t289 = (v11129 * v11122)
  t290 = (v11153 - v11149)
  t291 = (v11147 - v11149)
  t292 = (v11169 * v11185)
  t293 = (v11161 + v11187)
  t294 = (v11177 - v11187)
  t295 = (v11268 * v11185)
  t296 = (v11239 - v11276)
  t297 = (v11290 - v11222)
  t298 = (v11298 - v11249)
  t299 = zext<?>(v11347)
  t300 = zext<?>(v11350)
  t301 = zext<?>(v11358)
  t302 = zext<?>(v11377)
  t303 = zext<?>(v11385)
  t304 = zext<?>(v11412)
  t305 = zext<?>(v11420)
  t306 = zext<?>(v11448)
  t307 = (v11459 * v11449)
  t308 = (v11461 - v11428)
  t309 = (v11479 - v11428)
  t310 = (v11481 - v11475)
  t311 = (v11489 * v11497)
  t312 = (v11449 - v11428)
  t313 = (v11514 - v11475)
  t314 = (v11522 - v11499)
  t315 = (v11597 * v11497)
  t316 = (v11587 - v11605)
  t317 = (v11628 + v11609)
  t318 = (v11210 * v11644)
  t319 = (v11651 + v11191)
  t320 = (v11678 + v11280)
  t321 = (v11680 + v11280)
  t322 = (v11684 - v11700)
  t323 = (v11692 - v11700)
  t324 = (v11276 + v11700)
  t325 = (v11734 - v11752)
  t326 = (v11742 + v11752)
  t327 = (v11772 + v11764)
  t328 = (v11756 * v11782)
  t329 = (v11774 + v11784)
  t330 = (v11809 + v11817)
  t331 = (v11827 | v11642)
  t332 = (v11836 | v11829)
  t333 = (v11838 * v11819)
  t334 = (v11845 + v3897)
  t335 = (v11868 * v11829)
  t336 = (v11876 + v11870)
  t337 = (v11878 * v3020)
  t338 = (v11901 * v11874)
  t339 = (v11907 + v11903)
  t340 = (v11909 * v3033)
  t341 = (v11934 - v11428)
  t342 = (v11936 - v11475)
  t343 = (v11944 - v11952)
  t344 = (v11962 * v11642)
  t345 = (v11475 + v11428)
  t346 = (v11974 + v11952)
  t347 = (v11990 + v11970)
  t348 = (v12053 - v12045)
  t349 = (v12063 + v12055)
  t350 = (v12065 * v8895)
  t351 = (v12077 - v12045)
  t352 = (v12079 - v12073)
  t353 = (v12097 + v12095)
  t354 = (v12107 + v12073)
  t355 = (v12123 + v12115)
  t356 = (v12099 * v11782)
  t357 = (v12125 + v12133)
  t358 = (v12172 + v12164)
  t359 = (v12164 - v12182)
  t360 = (v12186 + v12194)
  t361 = (v12196 * v11782)
  t362 = (v12224 + v11605)
  t363 = (v12240 + v12182)
  t364 = (v12248 + v12204)
  t365 = (v12264 + v12256)
  t366 = (v12266 + v10808)
  t367 = extract<63:56>(v2048)
  t368 = extract<55:48>(v2048)
  t369 = extract<47:40>(v2048)
  t370 = extract<39:32>(v2048)
  t371 = extract<31:24>(v2048)
  t372 = extract<23:16>(v2048)
  t373 = extract<15:8>(v2048)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2054)
  t382 = extract<55:48>(v2054)
  t383 = extract<47:40>(v2054)
  t384 = extract<39:32>(v2054)
  t385 = extract<31:24>(v2054)
  t386 = extract<23:16>(v2054)
  t387 = extract<15:8>(v2054)
  t388 = extract<63:56>(v2058)
  t389 = extract<55:48>(v2058)
  t390 = extract<47:40>(v2058)
  t391 = extract<39:32>(v2058)
  t392 = extract<31:24>(v2058)
  t393 = extract<23:16>(v2058)
  t394 = extract<15:8>(v2058)
  t395 = extract<63:56>(v2056)
  t396 = extract<55:48>(v2056)
  t397 = extract<47:40>(v2056)
  t398 = extract<39:32>(v2056)
  t399 = extract<31:24>(v2056)
  t400 = extract<23:16>(v2056)
  t401 = extract<15:8>(v2056)
  t402 = extract<63:56>(v2051)
  t403 = extract<55:48>(v2051)
  t404 = extract<47:40>(v2051)
  t405 = extract<39:32>(v2051)
  t406 = extract<31:24>(v2051)
  t407 = extract<23:16>(v2051)
  t408 = extract<15:8>(v2051)
  t409 = extract<63:56>(v2053)
  t410 = extract<55:48>(v2053)
  t411 = extract<47:40>(v2053)
  t412 = extract<39:32>(v2053)
  t413 = extract<31:24>(v2053)
  t414 = extract<23:16>(v2053)
  t415 = extract<15:8>(v2053)
  t416 = extract<63:56>(v2055)
  t417 = extract<55:48>(v2055)
  t418 = extract<47:40>(v2055)
  t419 = extract<39:32>(v2055)
  t420 = extract<31:24>(v2055)
  t421 = extract<23:16>(v2055)
  t422 = extract<15:8>(v2055)
  t423 = extract<63:56>(v2057)
  t424 = extract<55:48>(v2057)
  t425 = extract<47:40>(v2057)
  t426 = extract<39:32>(v2057)
  t427 = extract<31:24>(v2057)
  t428 = extract<23:16>(v2057)
  t429 = extract<15:8>(v2057)
  t430 = extract<63:56>(v2403)
  t431 = extract<55:48>(v2403)
  t432 = extract<47:40>(v2403)
  t433 = extract<39:32>(v2403)
  t434 = extract<31:24>(v2403)
  t435 = extract<23:16>(v2403)
  t436 = extract<15:8>(v2403)
  t437 = extract<63:56>(v2059)
  t438 = extract<55:48>(v2059)
  t439 = extract<47:40>(v2059)
  t440 = extract<39:32>(v2059)
  t441 = extract<31:24>(v2059)
  t442 = extract<23:16>(v2059)
  t443 = extract<15:8>(v2059)
  t444 = extract<63:56>(v2049)
  t445 = extract<55:48>(v2049)
  t446 = extract<47:40>(v2049)
  t447 = extract<39:32>(v2049)
  t448 = extract<31:24>(v2049)
  t449 = extract<23:16>(v2049)
  t450 = extract<15:8>(v2049)
  t451 = extract<63:56>(v2805)
  t452 = extract<55:48>(v2805)
  t453 = extract<47:40>(v2805)
  t454 = extract<39:32>(v2805)
  t455 = extract<31:24>(v2805)
  t456 = extract<23:16>(v2805)
  t457 = extract<15:8>(v2805)
  t458 = extract<63:56>(v2818)
  t459 = extract<55:48>(v2818)
  t460 = extract<47:40>(v2818)
  t461 = extract<39:32>(v2818)
  t462 = extract<31:24>(v2818)
  t463 = extract<23:16>(v2818)
  t464 = extract<15:8>(v2818)
  t465 = extract<63:56>(v2955)
  t466 = extract<55:48>(v2955)
  t467 = extract<47:40>(v2955)
  t468 = extract<39:32>(v2955)
  t469 = extract<31:24>(v2955)
  t470 = extract<23:16>(v2955)
  t471 = extract<15:8>(v2955)
  t472 = extract<63:56>(v2981)
  t473 = extract<55:48>(v2981)
  t474 = extract<47:40>(v2981)
  t475 = extract<39:32>(v2981)
  t476 = extract<31:24>(v2981)
  t477 = extract<23:16>(v2981)
  t478 = extract<15:8>(v2981)
  t479 = extract<63:56>(v3007)
  t480 = extract<55:48>(v3007)
  t481 = extract<47:40>(v3007)
  t482 = extract<39:32>(v3007)
  t483 = extract<31:24>(v3007)
  t484 = extract<23:16>(v3007)
  t485 = extract<15:8>(v3007)
  t486 = extract<63:56>(v3020)
  t487 = extract<55:48>(v3020)
  t488 = extract<47:40>(v3020)
  t489 = extract<39:32>(v3020)
  t490 = extract<31:24>(v3020)
  t491 = extract<23:16>(v3020)
  t492 = extract<15:8>(v3020)
  t493 = extract<63:56>(v3033)
  t494 = extract<55:48>(v3033)
  t495 = extract<47:40>(v3033)
  t496 = extract<39:32>(v3033)
  t497 = extract<31:24>(v3033)
  t498 = extract<23:16>(v3033)
  t499 = extract<15:8>(v3033)
  t500 = extract<63:56>(v3046)
  t501 = extract<55:48>(v3046)
  t502 = extract<47:40>(v3046)
  t503 = extract<39:32>(v3046)
  t504 = extract<31:24>(v3046)
  t505 = extract<23:16>(v3046)
  t506 = extract<15:8>(v3046)
  t507 = extract<63:56>(v3059)
  t508 = extract<55:48>(v3059)
  t509 = extract<47:40>(v3059)
  t510 = extract<39:32>(v3059)
  t511 = extract<31:24>(v3059)
  t512 = extract<23:16>(v3059)
  t513 = extract<15:8>(v3059)
  t514 = extract<31:0>(v6117)
  t515 = (v6121 & 0x7ffffffc)
  t516 = (v6132 & 0x7fffffff)
  t517 = extract<31:0>(v6178)
  t518 = (v6185 & 0x7fffffff)
  t519 = (v6124 - v6135)
  t520 = extract<31:0>(v6211)
  t521 = extract<31:0>((v6214 + v6178))
  t522 = (v6216 & 0x7fffffff)
  t523 = (v6188 - v6235)
  t524 = (v6213 & 0x7fffffff)
  t525 = ((((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6282 == 1) ? 0x1 : 0x0)) | (((~(v6269) & ~(v6273)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6252))
  t526 = zext<?>(v6308)
  t527 = (v6541 & 0x7fffffff)
  t528 = -(v6544)
  t529 = (extract<31:0>(v6178) + extract<31:0>(v6598))
  t530 = (v6600 & 0x7fffffff)
  t531 = -(v6650)
  t532 = ((((((~(v6592) & ~(v6596)) == 1) ? 0x1 : 0x0) & ((v6673 == 1) ? 0x1 : 0x0)) | (((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6252))
  t533 = zext<?>(v6699)
  t534 = extract<31:0>(v6728)
  t535 = extract<63:56>(v6728)
  t536 = extract<55:48>(v6728)
  t537 = extract<47:40>(v6728)
  t538 = extract<39:32>(v6728)
  t539 = extract<31:24>(v6728)
  t540 = extract<23:16>(v6728)
  t541 = extract<15:8>(v6728)
  t542 = (v6741 & 0x7ffff)
  t543 = extract<31:0>(v6744)
  t544 = (v6823 >> 0x13)
  t545 = extract<31:0>(v6865)
  t546 = (v6873 << 0x13)
  t547 = (v6882 | v6794)
  t548 = extract<63:56>(v6941)
  t549 = extract<55:48>(v6941)
  t550 = extract<47:40>(v6941)
  t551 = extract<39:32>(v6941)
  t552 = extract<31:24>(v6941)
  t553 = extract<23:16>(v6941)
  t554 = extract<15:8>(v6941)
  t555 = extract<63:56>(v7047)
  t556 = extract<55:48>(v7047)
  t557 = extract<47:40>(v7047)
  t558 = extract<39:32>(v7047)
  t559 = extract<31:24>(v7047)
  t560 = extract<23:16>(v7047)
  t561 = extract<15:8>(v7047)
  t562 = extract<31:24>(v6890)
  t563 = extract<23:16>(v6890)
  t564 = extract<15:8>(v6890)
  t565 = (v7230 - v7237)
  t566 = (extract<31:0>(v7249) & extract<31:0>(v7170))
  t567 = extract<63:56>(v7259)
  t568 = extract<55:48>(v7259)
  t569 = extract<47:40>(v7259)
  t570 = extract<39:32>(v7259)
  t571 = extract<31:24>(v7259)
  t572 = extract<23:16>(v7259)
  t573 = extract<15:8>(v7259)
  t574 = extract<63:56>(v7252)
  t575 = extract<55:48>(v7252)
  t576 = extract<47:40>(v7252)
  t577 = extract<39:32>(v7252)
  t578 = extract<31:24>(v7251)
  t579 = extract<23:16>(v7251)
  t580 = extract<15:8>(v7251)
  t581 = extract<63:56>(v7307)
  t582 = extract<55:48>(v7307)
  t583 = extract<47:40>(v7307)
  t584 = extract<39:32>(v7307)
  t585 = extract<31:24>(v7307)
  t586 = extract<23:16>(v7307)
  t587 = extract<15:8>(v7307)
  t588 = extract<63:56>(v7481)
  t589 = extract<55:48>(v7481)
  t590 = extract<47:40>(v7481)
  t591 = extract<39:32>(v7481)
  t592 = extract<31:24>(v7481)
  t593 = extract<23:16>(v7481)
  t594 = extract<15:8>(v7481)
  t595 = extract<63:56>(v8127)
  t596 = extract<55:48>(v8127)
  t597 = extract<47:40>(v8127)
  t598 = extract<39:32>(v8127)
  t599 = extract<31:24>(v8127)
  t600 = extract<23:16>(v8127)
  t601 = extract<15:8>(v8127)
  t602 = extract<63:56>(v8587)
  t603 = extract<55:48>(v8587)
  t604 = extract<47:40>(v8587)
  t605 = extract<39:32>(v8587)
  t606 = extract<31:24>(v8587)
  t607 = extract<23:16>(v8587)
  t608 = extract<15:8>(v8587)
  t609 = (v7251 & 0x1)
  t610 = extract<63:56>(v8895)
  t611 = extract<55:48>(v8895)
  t612 = extract<47:40>(v8895)
  t613 = extract<39:32>(v8895)
  t614 = extract<31:24>(v8894)
  t615 = extract<23:16>(v8894)
  t616 = extract<15:8>(v8894)
  t617 = extract<63:56>(v9132)
  t618 = extract<55:48>(v9132)
  t619 = extract<47:40>(v9132)
  t620 = extract<39:32>(v9132)
  t621 = extract<31:24>(v9132)
  t622 = extract<23:16>(v9132)
  t623 = extract<15:8>(v9132)
  t624 = (v9455 - v9462)
  t625 = (((v9393 == 1) ? 0x1 : 0x0) & 0x1)
  t626 = zext<?>(v9476)
  t627 = (extract<31:0>(v9474) & v9477)
  t628 = extract<63:56>(v9541)
  t629 = extract<55:48>(v9541)
  t630 = extract<47:40>(v9541)
  t631 = extract<39:32>(v9541)
  t632 = extract<31:24>(v9541)
  t633 = extract<23:16>(v9541)
  t634 = extract<15:8>(v9541)
  t635 = extract<63:56>(v9488)
  t636 = extract<55:48>(v9488)
  t637 = extract<47:40>(v9488)
  t638 = extract<39:32>(v9488)
  t639 = extract<31:24>(v9480)
  t640 = extract<23:16>(v9480)
  t641 = extract<15:8>(v9480)
  t642 = extract<63:56>(v9668)
  t643 = extract<55:48>(v9668)
  t644 = extract<47:40>(v9668)
  t645 = extract<39:32>(v9668)
  t646 = extract<31:24>(v9668)
  t647 = extract<23:16>(v9668)
  t648 = extract<15:8>(v9668)
  t649 = extract<31:0>(v10013)
  t650 = (v10015 & 0x7fffffff)
  t651 = (v10030 & 0x10cebcaf)
  t652 = (v10033 + v10033)
  t653 = (0x10cebcaf + extract<31:0>(v10013))
  t654 = (v10050 & 0x7fffffff)
  t655 = -(v10041)
  t656 = (v10067 + extract<31:0>(v10013))
  t657 = (v10076 + 0x10cebcaf)
  t658 = (v10085 & 0x7fffffff)
  t659 = extract<31:0>(v10104)
  t660 = (v10111 & 0x7fffffff)
  t661 = (extract<31:0>(v10128) & 0x66a74756)
  t662 = (v10094 - v10059)
  t663 = (v10059 - v10020)
  t664 = ((extract<31:0>(v10104) + 0x3353a3ab) + zext<?>(v10162))
  t665 = (v10168 - v10135)
  t666 = (v10179 - extract<31:0>(v10158))
  t667 = (v10188 & 0x7fffffff)
  t668 = (v10168 & 0x7fffffff)
  t669 = (v10213 - v10228)
  t670 = (v10135 | extract<31:0>(v10158))
  t671 = -(v10246)
  t672 = (v10254 & 0x7fffffff)
  t673 = (v10228 - v10114)
  t674 = (((extract<7:0>(v10221) + zext<?>(v10288)) - (((((~(v10152) & ~(v10156)) == 1) ? 0x1 : 0x0) & ((v10268 == 1) ? 0x1 : 0x0)) | (((~(v10238) & ~(v10242)) == 1) ? 0x1 : 0x0))) + 0x2)
  t675 = zext<?>(v10318)
  t676 = extract<63:56>(v10374)
  t677 = extract<55:48>(v10374)
  t678 = extract<47:40>(v10374)
  t679 = extract<39:32>(v10374)
  t680 = extract<31:24>(v10374)
  t681 = extract<23:16>(v10374)
  t682 = extract<15:8>(v10374)
  t683 = extract<63:56>(v10460)
  t684 = extract<55:48>(v10460)
  t685 = extract<47:40>(v10460)
  t686 = extract<39:32>(v10460)
  t687 = extract<31:24>(v10460)
  t688 = extract<23:16>(v10460)
  t689 = extract<15:8>(v10460)
  t690 = extract<63:56>(v10808)
  t691 = extract<55:48>(v10808)
  t692 = extract<47:40>(v10808)
  t693 = extract<39:32>(v10808)
  t694 = extract<31:24>(v10808)
  t695 = extract<23:16>(v10808)
  t696 = extract<15:8>(v10808)
  t697 = extract<63:56>(v10005)
  t698 = extract<55:48>(v10005)
  t699 = extract<47:40>(v10005)
  t700 = extract<39:32>(v10005)
  t701 = extract<31:24>(v10005)
  t702 = extract<23:16>(v10005)
  t703 = extract<15:8>(v10005)
  t704 = extract<63:56>(v10484)
  t705 = extract<55:48>(v10484)
  t706 = extract<47:40>(v10484)
  t707 = extract<39:32>(v10484)
  t708 = extract<31:24>(v10484)
  t709 = extract<23:16>(v10484)
  t710 = extract<15:8>(v10484)
  t711 = extract<63:56>(v10628)
  t712 = extract<55:48>(v10628)
  t713 = extract<47:40>(v10628)
  t714 = extract<39:32>(v10628)
  t715 = extract<31:24>(v10628)
  t716 = extract<23:16>(v10628)
  t717 = extract<15:8>(v10628)
  t718 = (extract<31:0>(v10936) ^ extract<31:0>(v10958))
  t719 = (0xddd37377 * v10965)
  t720 = (extract<31:0>(v10995) ^ extract<31:0>(v11011))
  t721 = (0xb1a8b563 * v11018)
  t722 = (v11026 ^ v10973)
  t723 = extract<31:0>(v11058)
  t724 = (v11060 << (zext<32>(((extract<7:0>(v11031) ^ 0xf7) + 0xc6)) & 0x1f))
  t725 = (v11063 ^ extract<31:0>(v11058))
  t726 = extract<31:0>(v11078)
  t727 = (v11086 >> (zext<32>(((extract<7:0>(v11031) ^ 0x21) + 0x76)) & 0x1f))
  t728 = (v11099 ^ v11086)
  t729 = extract<63:56>(v11191)
  t730 = extract<55:48>(v11191)
  t731 = extract<47:40>(v11191)
  t732 = extract<39:32>(v11191)
  t733 = extract<31:24>(v11191)
  t734 = extract<23:16>(v11191)
  t735 = extract<15:8>(v11191)
  t736 = (v11347 << 0x1f)
  t737 = (v11350 ^ extract<31:0>(v11058))
  t738 = (v11358 >> 0x15)
  t739 = (v11377 ^ v11358)
  t740 = (v11385 << 0x1f)
  t741 = (v11412 ^ v11385)
  t742 = extract<63:56>(v11499)
  t743 = extract<55:48>(v11499)
  t744 = extract<47:40>(v11499)
  t745 = extract<39:32>(v11499)
  t746 = extract<31:24>(v11499)
  t747 = extract<23:16>(v11499)
  t748 = extract<15:8>(v11499)
  t749 = extract<63:56>(v11609)
  t750 = extract<55:48>(v11609)
  t751 = extract<47:40>(v11609)
  t752 = extract<39:32>(v11609)
  t753 = extract<31:24>(v11609)
  t754 = extract<23:16>(v11609)
  t755 = extract<15:8>(v11609)
  t756 = extract<63:56>(v11655)
  t757 = extract<55:48>(v11655)
  t758 = extract<47:40>(v11655)
  t759 = extract<39:32>(v11655)
  t760 = extract<31:24>(v11655)
  t761 = extract<23:16>(v11655)
  t762 = extract<15:8>(v11655)
  t763 = extract<63:56>(v11788)
  t764 = extract<55:48>(v11788)
  t765 = extract<47:40>(v11788)
  t766 = extract<39:32>(v11788)
  t767 = extract<31:24>(v11788)
  t768 = extract<23:16>(v11788)
  t769 = extract<15:8>(v11788)
  t770 = extract<63:56>(v11849)
  t771 = extract<55:48>(v11849)
  t772 = extract<47:40>(v11849)
  t773 = extract<39:32>(v11849)
  t774 = extract<31:24>(v11849)
  t775 = extract<23:16>(v11849)
  t776 = extract<15:8>(v11849)
  t777 = extract<63:56>(v11886)
  t778 = extract<55:48>(v11886)
  t779 = extract<47:40>(v11886)
  t780 = extract<39:32>(v11886)
  t781 = extract<31:24>(v11886)
  t782 = extract<23:16>(v11886)
  t783 = extract<15:8>(v11886)
  t784 = extract<63:56>(v11917)
  t785 = extract<55:48>(v11917)
  t786 = extract<47:40>(v11917)
  t787 = extract<39:32>(v11917)
  t788 = extract<31:24>(v11917)
  t789 = extract<23:16>(v11917)
  t790 = extract<15:8>(v11917)
  t791 = extract<63:56>(v11998)
  t792 = extract<55:48>(v11998)
  t793 = extract<47:40>(v11998)
  t794 = extract<39:32>(v11998)
  t795 = extract<31:24>(v11998)
  t796 = extract<23:16>(v11998)
  t797 = extract<15:8>(v11998)
  t798 = extract<63:56>(v12137)
  t799 = extract<55:48>(v12137)
  t800 = extract<47:40>(v12137)
  t801 = extract<39:32>(v12137)
  t802 = extract<31:24>(v12137)
  t803 = extract<23:16>(v12137)
  t804 = extract<15:8>(v12137)
  t805 = extract<7:0>(v12342)
  t806 = (0x2 * extract<7:0>(v12342))
  t807 = (0x3 * extract<7:0>(v12342))
  t808 = (0x4 * extract<7:0>(v12342))
  t809 = (0x5 * extract<7:0>(v12342))
  t810 = (0x6 * extract<7:0>(v12342))
  t811 = (0x7 * extract<7:0>(v12342))
  t812 = (0x8 * extract<7:0>(v12342))
  t813 = (0x9 * extract<7:0>(v12342))
  t814 = (0xa * extract<7:0>(v12342))
  t815 = (0xb * extract<7:0>(v12342))
  t816 = (0xc * extract<7:0>(v12342))
  t817 = (0xd * extract<7:0>(v12342))
  t818 = (0xe * extract<7:0>(v12342))
  t819 = (0xf * extract<7:0>(v12342))
  t820 = (0x10 * extract<7:0>(v12342))
  t821 = (0x11 * extract<7:0>(v12342))
  t822 = (0x12 * extract<7:0>(v12342))
  t823 = (0x13 * extract<7:0>(v12342))
  t824 = (0x14 * extract<7:0>(v12342))
  t825 = (0x15 * extract<7:0>(v12342))
  t826 = (0x16 * extract<7:0>(v12342))
  t827 = (0x17 * extract<7:0>(v12342))
  t828 = (0x18 * extract<7:0>(v12342))
  t829 = (0x19 * extract<7:0>(v12342))
  t830 = (0x1a * extract<7:0>(v12342))
  t831 = (0x1b * extract<7:0>(v12342))
  t832 = (0x1c * extract<7:0>(v12342))
  t833 = (0x1d * extract<7:0>(v12342))
  t834 = (0x1e * extract<7:0>(v12342))
  t835 = (0x1f * extract<7:0>(v12342))
  t836 = (0x20 * extract<7:0>(v12342))
  t837 = (0x21 * extract<7:0>(v12342))
  t838 = (0x22 * extract<7:0>(v12342))
  t839 = (0x23 * extract<7:0>(v12342))
  t840 = (0x24 * extract<7:0>(v12342))
  t841 = (0x25 * extract<7:0>(v12342))
  t842 = (0x26 * extract<7:0>(v12342))
  t843 = (0x27 * extract<7:0>(v12342))
  t844 = (0x28 * extract<7:0>(v12342))
  t845 = (0x29 * extract<7:0>(v12342))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14015a9be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cbf938: mov rbp, rsp
    rbp = v2770;

    // 0x140cbf942: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140cbf94d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140cbf956: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140cbf962: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140cbf96a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140cbf9a3: mov r8, rdi
    r8 = v2875;

    // 0x140cbf9b0: mov rcx, rsi
    rcx = v2881;

    // 0x140cbf9cf: imul rdi, r8
    rdi = v2901;

    // 0x140cbf9d3: mov r10, r8
    r10 = v2877;

    // 0x140cbf9e3: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140cbf9f2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140cbfa01: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140cbfa10: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140cbfa1f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140cbfa2e: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140cbfa3d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140cbfa4c: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140cbfa5b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140cbfa85: mov rdi, rsi
    rdi = v2881;

    // 0x140cbfa98: imul r8, r10
    r8 = v3097;

    // 0x140cbfa9c: mov r13, r10
    r13 = v2926;

    // 0x140cbfab9: or rdi, rax
    rdi = v3074;

    // 0x140cbfac6: mov r8, rdi
    r8 = v3140;

    // 0x140cbfac9: xor r8, r9
    r8 = v3147;

    // 0x140cbfad0: mov rcx, r8
    rcx = v3158;

    // 0x140cbfad7: mov rax, r8
    rax = v3158;

    // 0x140cbfaee: mov r11, rdi
    r11 = v3140;

    // 0x140cbfaf1: xor r11, r10
    r11 = v3194;

    // 0x140cbfaf8: mov rcx, r11
    rcx = v3205;

    // 0x140cbfaff: mov r8, r11
    r8 = v3205;

    // 0x140cbfb21: mov r10, rdi
    r10 = v3140;

    // 0x140cbfb24: xor r10, r9
    r10 = v3256;

    // 0x140cbfb2b: mov rcx, r10
    rcx = v3267;

    // 0x140cbfb32: mov r11, r10
    r11 = v3267;

    // 0x140cbfb6d: mov r12, rdx
    r12 = v2833;

    // 0x140cbfb77: mov rax, rbx
    rax = v2831;

    // 0x140cbfb7d: mov r15, rdx
    r15 = v3347;

    // 0x140cbfb8f: or r14, rcx
    r14 = v3298;

    // 0x140cbfb9f: xor rdi, r11
    rdi = v3383;

    // 0x140cbfba6: mov rcx, rdi
    rcx = v3392;

    // 0x140cbfbad: mov r14, rdi
    r14 = v3392;

    // 0x140cbfbe4: imul rcx, rdx
    rcx = v3471;

    // 0x140cbfbf1: mov rdx, rax
    rdx = v3345;

    // 0x140cbfc02: imul r10, r13
    r10 = v3496;

    // 0x140cbfc21: mov r10, rdi
    r10 = v3558;

    // 0x140cbfc24: xor r10, r9
    r10 = v3560;

    // 0x140cbfc2b: mov rcx, r10
    rcx = v3571;

    // 0x140cbfc32: mov r8, r10
    r8 = v3571;

    // 0x140cbfc4d: mov r11, rdi
    r11 = v3558;

    // 0x140cbfc50: xor r11, r10
    r11 = v3611;

    // 0x140cbfc57: mov rcx, r11
    rcx = v3622;

    // 0x140cbfc5e: mov r9, r11
    r9 = v3622;

    // 0x140cbfc7c: mov r11, rdi
    r11 = v3558;

    // 0x140cbfc7f: xor r11, r10
    r11 = v3669;

    // 0x140cbfc86: mov rcx, r11
    rcx = v3680;

    // 0x140cbfc8d: mov rbx, r11
    rbx = v3680;

    // 0x140cbfcd8: or r8, rcx
    r8 = v3711;

    // 0x140cbfce9: xor rdi, rbx
    rdi = v3780;

    // 0x140cbfcf0: mov rcx, rdi
    rcx = v3789;

    // 0x140cbfcf7: mov r14, rdi
    r14 = v3789;

    // 0x140cbfd20: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3453;

    // 0x140cbfd31: imul rcx, rdi
    rcx = v3881;

    // 0x140cbfd57: imul rdi, r13
    rdi = v3929;

    // 0x140cbfd6c: mov r14, rax
    r14 = v3949;

    // 0x140cbfd6f: xor r14, r11
    r14 = v3951;

    // 0x140cbfd76: mov rcx, r14
    rcx = v3962;

    // 0x140cbfd7d: mov r10, r14
    r10 = v3962;

    // 0x140cbfd98: mov r15, rax
    r15 = v3949;

    // 0x140cbfd9b: xor r15, r11
    r15 = v4002;

    // 0x140cbfda2: mov rcx, r15
    rcx = v4013;

    // 0x140cbfda9: mov r14, r15
    r14 = v4013;

    // 0x140cbfdd4: mov r11, rax
    r11 = v3949;

    // 0x140cbfdd7: xor r11, r10
    r11 = v4069;

    // 0x140cbfdde: mov rcx, r11
    rcx = v4080;

    // 0x140cbfde5: mov r15, r11
    r15 = v4080;

    // 0x140cbfe10: mov rdx, r12
    rdx = v3341;

    // 0x140cbfe2a: or r10, r13
    r10 = v4062;

    // 0x140cbfe3b: xor rax, r13
    rax = v4184;

    // 0x140cbfe42: mov rcx, rax
    rcx = v4193;

    // 0x140cbfe49: mov rdi, rax
    rdi = v4193;

    // 0x140cbfe79: mov r13, qword ptr [rbp - 0x48]
    r13 = v3453;

    // 0x140cbfe80: mov rax, qword ptr [rbp - 0x10]
    rax = v3355;

    // 0x140cbfe88: imul rdi, rbx
    rdi = v4292;

    // 0x140cbfe92: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3345;

    // 0x140cbfe9f: imul r15, qword ptr [rbp - 0x18]
    r15 = v4306;

    // 0x140cbfec1: or r9, r8
    r9 = v3771;

    // 0x140cbfec8: or rcx, r10
    rcx = v4175;

    // 0x140cbfee8: mov r10, rax
    r10 = v4381;

    // 0x140cbfeeb: xor r10, rdi
    r10 = v4385;

    // 0x140cbfef2: mov rcx, r10
    rcx = v4396;

    // 0x140cbfef9: mov r8, r10
    r8 = v4396;

    // 0x140cbff14: mov r10, rax
    r10 = v4381;

    // 0x140cbff17: xor r10, rdi
    r10 = v4436;

    // 0x140cbff1e: mov rcx, r10
    rcx = v4447;

    // 0x140cbff25: mov r11, r10
    r11 = v4447;

    // 0x140cbff50: mov r11, rax
    r11 = v4381;

    // 0x140cbff57: xor r11, rdi
    r11 = v4503;

    // 0x140cbff5e: mov rcx, r11
    rcx = v4525;

    // 0x140cbff65: mov r12, r11
    r12 = v4525;

    // 0x140cbff9c: xor rax, rdi
    rax = v4608;

    // 0x140cbffa3: mov rcx, rax
    rcx = v4617;

    // 0x140cbffaa: mov r12, rax
    r12 = v4617;

    // 0x140cbffcb: or rax, r10
    rax = v4496;

    // 0x140cbffd4: or r11, rax
    r11 = v4673;

    // 0x140cbffe4: mov r8, qword ptr [rbp - 0x10]
    r8 = v3355;

    // 0x140cbffec: imul rcx, r10
    rcx = v4725;

    // 0x140cbfff0: mov rax, qword ptr [rbp - 0x38]
    rax = v2881;

    // 0x140cbfffd: mov rdx, rsi
    rdx = v4314;

    // 0x140cc0003: mov r13, qword ptr [rbp - 0x18]
    r13 = v3109;

    // 0x140cc0007: imul r14, r13
    r14 = v4741;

    // 0x140cc0026: mov r14, r9
    r14 = v4783;

    // 0x140cc0029: xor r14, rbx
    r14 = v4785;

    // 0x140cc0030: mov rcx, r14
    rcx = v4796;

    // 0x140cc0037: mov r11, r14
    r11 = v4796;

    // 0x140cc004b: mov r15, r9
    r15 = v4783;

    // 0x140cc004e: xor r15, rdi
    r15 = v4825;

    // 0x140cc0055: mov rcx, r15
    rcx = v4836;

    // 0x140cc005c: mov r12, r15
    r12 = v4836;

    // 0x140cc008e: mov r14, r9
    r14 = v4783;

    // 0x140cc0091: xor r14, rdi
    r14 = v4903;

    // 0x140cc0098: mov rcx, r14
    rcx = v4914;

    // 0x140cc009f: mov r15, r14
    r15 = v4914;

    // 0x140cc00ca: mov rsi, qword ptr [rbp - 8]
    rsi = v3341;

    // 0x140cc00e1: mov r12, rdi
    r12 = v4991;

    // 0x140cc00ee: or rcx, rbx
    rcx = v4896;

    // 0x140cc00ff: xor r9, rdi
    r9 = v5028;

    // 0x140cc0106: mov rcx, r9
    rcx = v5037;

    // 0x140cc010d: mov rbx, r9
    rbx = v5037;

    // 0x140cc0149: imul rcx, rdi
    rcx = v5130;

    // 0x140cc0154: imul rdi, r13
    rdi = v5138;

    // 0x140cc017e: mov rbx, r11
    rbx = v5179;

    // 0x140cc0181: xor rbx, rdi
    rbx = v5181;

    // 0x140cc0188: mov rcx, rbx
    rcx = v5192;

    // 0x140cc018f: mov r14, rbx
    r14 = v5192;

    // 0x140cc01aa: mov r15, r11
    r15 = v5179;

    // 0x140cc01ad: xor r15, rdi
    r15 = v5232;

    // 0x140cc01b4: mov rcx, r15
    rcx = v5243;

    // 0x140cc01bb: mov rbx, r15
    rbx = v5243;

    // 0x140cc01d9: mov r15, r11
    r15 = v5179;

    // 0x140cc01dc: xor r15, rdi
    r15 = v5290;

    // 0x140cc01e3: mov rcx, r15
    rcx = v5301;

    // 0x140cc01ea: mov r12, r15
    r12 = v5301;

    // 0x140cc0235: or rdi, rcx
    rdi = v5332;

    // 0x140cc0246: xor r11, rdi
    r11 = v5401;

    // 0x140cc024d: mov rcx, r11
    rcx = v5410;

    // 0x140cc0254: mov r13, r11
    r13 = v5410;

    // 0x140cc0287: imul r10, rcx
    r10 = v5497;

    // 0x140cc0297: mov r12, qword ptr [rbp - 0x18]
    r12 = v3109;

    // 0x140cc029b: imul r15, r12
    r15 = v5511;

    // 0x140cc02bb: mov r9, rsi
    r9 = v5551;

    // 0x140cc02be: xor r9, rdi
    r9 = v5553;

    // 0x140cc02c5: mov rcx, r9
    rcx = v5564;

    // 0x140cc02cc: mov r10, r9
    r10 = v5564;

    // 0x140cc02e7: mov r11, rsi
    r11 = v5551;

    // 0x140cc02ea: xor r11, rdi
    r11 = v5604;

    // 0x140cc02f1: mov rcx, r11
    rcx = v5615;

    // 0x140cc02f8: mov r9, r11
    r9 = v5615;

    // 0x140cc0316: mov r14, rsi
    r14 = v5551;

    // 0x140cc0319: xor r14, rdi
    r14 = v5662;

    // 0x140cc0320: mov rcx, r14
    rcx = v5673;

    // 0x140cc0327: mov r11, r14
    r11 = v5673;

    // 0x140cc0352: xor rsi, rdi
    rsi = v5729;

    // 0x140cc0359: mov rcx, rsi
    rcx = v5738;

    // 0x140cc0360: mov r10, rsi
    r10 = v5738;

    // 0x140cc0377: or r14, r15
    r14 = v5704;

    // 0x140cc039b: mov r15, qword ptr [rbp - 8]
    r15 = v3341;

    // 0x140cc03a9: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2968;

    // 0x140cc03c3: or rdi, r14
    rdi = v5776;

    // 0x140cc03d8: mov r8, qword ptr [rbp - 0x70]
    r8 = v4595;

    // 0x140cc03ea: mov rax, r8
    rax = v5899;

    // 0x140cc03f9: imul r10, rax
    r10 = v5937;

    // 0x140cc03fd: mov rdi, rdx
    rdi = v4757;

    // 0x140cc0403: mov r14, r11
    r14 = v5823;

    // 0x140cc0406: mov r8, rdi
    r8 = v5945;

    // 0x140cc042c: imul r11, r12
    r11 = v5992;

    // 0x140cc045e: imul r9, rdx
    r9 = v6049;

    // 0x140cc048f: imul r10, qword ptr [rbp - 0x30]
    r10 = t1;

    // 0x140cc0494: mov eax, r10d
    rax = t2;

    // 0x140cc0497: and eax, 0x7ffffffc
    rax = t3;

    // 0x140cc049c: lea esi, [r9 + r10]
    rsi = t4;

    // 0x140cc04a0: and esi, r12d
    rsi = t5;

    // 0x140cc04a3: mov r11, r9
    r11 = v6095;

    // 0x140cc04ae: mov rbx, r11
    rbx = v6156;

    // 0x140cc04b8: mov r8, r10
    r8 = v6117;

    // 0x140cc04bb: shr r8, 0x1f
    r8 = t6;

    // 0x140cc04bf: mov r14d, r8d
    r14 = t7;

    // 0x140cc04c2: and r14d, r12d
    r14 = t8;

    // 0x140cc04ca: seta r11b
    r11 = t9;

    // 0x140cc04ce: lea eax, [r11 + rbx]
    rax = t10;

    // 0x140cc04d2: lea ebx, [rax + r8]
    rbx = t11;

    // 0x140cc04d6: mov r15d, ebx
    r15 = t11;

    // 0x140cc04d9: shl rbx, 0x1f
    rbx = t12;

    // 0x140cc04dd: or rsi, rbx
    rsi = t13;

    // 0x140cc04e0: and r15d, r12d
    r15 = t14;

    // 0x140cc04e7: mov rbx, r10
    rbx = v6117;

    // 0x140cc04ea: shr rbx, 0x3e
    rbx = t15;

    // 0x140cc04ee: add r9b, bl
    r9 = t16;

    // 0x140cc04f4: seta r14b
    r14 = t17;

    // 0x140cc04fd: sete al
    rax = t18;

    // 0x140cc0500: and r11b, al
    r11 = t19;

    // 0x140cc0503: or r11b, r14b
    r11 = t20;

    // 0x140cc0506: add r11b, r9b
    r11 = t21;

    // 0x140cc0509: movzx eax, r11b
    rax = t22;

    // 0x140cc050d: shl rax, 0x3e
    rax = t23;

    // 0x140cc051b: and rsi, r11
    rsi = t24;

    // 0x140cc051e: or rsi, rax
    rsi = t25;

    // 0x140cc0533: sub rax, rsi
    rax = t26;

    // 0x140cc053a: imul rax, r9
    rax = v6357;

    // 0x140cc053e: mov r12, r9
    r12 = v6365;

    // 0x140cc0555: mov r9, qword ptr [rbp - 8]
    r9 = v3341;

    // 0x140cc056c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6407;

    // 0x140cc0597: imul r15, qword ptr [rbp - 0x18]
    r15 = v6454;

    // 0x140cc05af: imul r14, rdx
    r14 = v6482;

    // 0x140cc05cf: lea r15d, [rcx + r10]
    r15 = t27;

    // 0x140cc05d3: and r15d, r11d
    r15 = t28;

    // 0x140cc05d6: mov rdi, rcx
    rdi = v6528;

    // 0x140cc05d9: mov rdx, rcx
    rdx = v6528;

    // 0x140cc05f2: seta cl
    rcx = t29;

    // 0x140cc05f5: add r8d, ecx
    r8 = t30;

    // 0x140cc05f8: add edi, r8d
    rdi = t30;

    // 0x140cc05fb: mov eax, edi
    rax = t30;

    // 0x140cc05fd: shl rdi, 0x1f
    rdi = t31;

    // 0x140cc0601: or r15, rdi
    r15 = t32;

    // 0x140cc0604: mov rdi, rdx
    rdi = v6554;

    // 0x140cc060b: add dil, bl
    rdi = t16;

    // 0x140cc060e: and eax, r11d
    rax = t33;

    // 0x140cc0614: seta al
    rax = t34;

    // 0x140cc061e: sete bl
    rbx = t35;

    // 0x140cc0621: and cl, bl
    rcx = t36;

    // 0x140cc0623: or cl, al
    rcx = t37;

    // 0x140cc0625: add cl, dil
    rcx = t38;

    // 0x140cc0628: movzx eax, cl
    rax = t39;

    // 0x140cc062b: shl rax, 0x3e
    rax = t40;

    // 0x140cc0639: and r15, rcx
    r15 = t41;

    // 0x140cc063c: or r15, rax
    r15 = t42;

    // 0x140cc0649: imul rax, qword ptr [rbp - 0xe0]
    rax = t43;

    // 0x140cc0655: lea ecx, [rsi + rax]
    rcx = t44;

    // 0x140cc0658: mov rdx, rax
    rdx = v6728;

    // 0x140cc065f: mov r9d, ecx
    r9 = t44;

    // 0x140cc0662: sub ecx, edi
    rcx = t44;

    // 0x140cc0664: sub ecx, edi
    rcx = t44;

    // 0x140cc0671: and r9d, eax
    r9 = t45;

    // 0x140cc0674: and ecx, eax
    rcx = t46;

    // 0x140cc067d: sub r10, r15
    r10 = t47;

    // 0x140cc0680: imul r10, r12
    r10 = v6804;

    // 0x140cc0687: mov ebx, edx
    rbx = t48;

    // 0x140cc0689: shr ebx, 0x13
    rbx = t49;

    // 0x140cc0699: adc bx, si
    rbx = t50;

    // 0x140cc069c: sub ebx, edi
    rbx = t51;

    // 0x140cc069e: shl ebx, 0x13
    rbx = t52;

    // 0x140cc06a1: or ebx, ecx
    rbx = t53;

    // 0x140cc06ad: mov r12, qword ptr [rbp - 8]
    r12 = v3341;

    // 0x140cc06b4: mov r14, qword ptr [rbp - 0x98]
    r14 = v3345;

    // 0x140cc06bb: mov r9, r14
    r9 = v6909;

    // 0x140cc06d5: imul rsi, qword ptr [rbp - 0x30]
    rsi = t54;

    // 0x140cc06e4: mov r11, rsi
    r11 = v6933;

    // 0x140cc06e7: mov r13, rsi
    r13 = v6933;

    // 0x140cc06ea: xor r11, rdi
    r11 = t55;

    // 0x140cc06ed: imul r11, rdi
    r11 = t56;

    // 0x140cc06f1: mov rcx, r11
    rcx = v6950;

    // 0x140cc06f4: shr rcx, 0x3c
    rcx = t57;

    // 0x140cc06f8: mov rsi, r11
    rsi = v6950;

    // 0x140cc06fb: shr rsi, 0x20
    rsi = t58;

    // 0x140cc06ff: shr rsi, cl
    rsi = t59;

    // 0x140cc070f: xor rsi, r11
    rsi = t60;

    // 0x140cc0712: imul rsi, rdi
    rsi = t61;

    // 0x140cc0720: mov rdi, r13
    rdi = v6941;

    // 0x140cc0723: xor rdi, rax
    rdi = t62;

    // 0x140cc0726: imul rdi, rax
    rdi = t63;

    // 0x140cc072a: mov rcx, rdi
    rcx = v7011;

    // 0x140cc072d: shr rcx, 0x3c
    rcx = t64;

    // 0x140cc0731: mov rdx, rdi
    rdx = v7011;

    // 0x140cc0734: shr rdx, 0x20
    rdx = t65;

    // 0x140cc0738: shr rdx, cl
    rdx = t66;

    // 0x140cc073b: xor rdx, rdi
    rdx = t67;

    // 0x140cc073e: imul rdx, rax
    rdx = t68;

    // 0x140cc0742: xor rsi, rdx
    rsi = t69;

    // 0x140cc074f: xor rax, rsi
    rax = t70;

    // 0x140cc075c: mov rdi, r13
    rdi = v6941;

    // 0x140cc0763: xor rdi, rsi
    rdi = t71;

    // 0x140cc0766: imul rdi, rsi
    rdi = t72;

    // 0x140cc076a: mov rcx, rdi
    rcx = v7089;

    // 0x140cc076d: shr rcx, 0x3c
    rcx = t73;

    // 0x140cc0771: mov r11, rdi
    r11 = v7089;

    // 0x140cc0774: shr r11, 0x20
    r11 = t74;

    // 0x140cc0778: shr r11, cl
    r11 = t75;

    // 0x140cc077b: xor r11, rdi
    r11 = t76;

    // 0x140cc077e: imul r11, rsi
    r11 = t77;

    // 0x140cc0782: xor r11, rdx
    r11 = t78;

    // 0x140cc0793: xor rcx, r11
    rcx = t79;

    // 0x140cc0798: or rcx, rax
    rcx = t80;

    // 0x140cc079b: sete sil
    rsi = t81;

    // 0x140cc07a9: mov rdi, r13
    rdi = v6941;

    // 0x140cc07ac: xor rdi, rax
    rdi = t82;

    // 0x140cc07af: imul rdi, rax
    rdi = t83;

    // 0x140cc07b3: mov rcx, rdi
    rcx = v7183;

    // 0x140cc07b6: shr rcx, 0x3c
    rcx = t84;

    // 0x140cc07ba: mov r11, rdi
    r11 = v7183;

    // 0x140cc07bd: shr r11, 0x20
    r11 = t85;

    // 0x140cc07c1: shr r11, cl
    r11 = t86;

    // 0x140cc07c8: xor r11, rdi
    r11 = t87;

    // 0x140cc07cb: imul r11, rax
    r11 = t88;

    // 0x140cc07cf: xor r11, rdx
    r11 = t89;

    // 0x140cc07e4: sete al
    rax = t90;

    // 0x140cc07e7: and eax, esi
    rax = t91;

    // 0x140cc07e9: imul r8, rax
    r8 = t92;

    // 0x140cc07f1: mov rdi, rax
    rdi = v7252;

    // 0x140cc0809: sub rax, r8
    rax = t93;

    // 0x140cc080c: imul rax, qword ptr [rbp - 0x88]
    rax = v7299;

    // 0x140cc0825: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3355;

    // 0x140cc0856: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5919;

    // 0x140cc085a: imul rdx, rcx
    rdx = v7343;

    // 0x140cc085e: imul rax, rdi
    rax = t94;

    // 0x140cc0862: add rax, rcx
    rax = t95;

    // 0x140cc0865: sub rax, rdx
    rax = t96;

    // 0x140cc0868: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3109;

    // 0x140cc086c: imul rax, rdi
    rax = v7396;

    // 0x140cc0883: sub rcx, rax
    rcx = t97;

    // 0x140cc0890: add rsi, rcx
    rsi = t98;

    // 0x140cc0899: add r10, rax
    r10 = t99;

    // 0x140cc089c: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7445;

    // 0x140cc08a1: add r10, rsi
    r10 = t100;

    // 0x140cc08a8: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2994;

    // 0x140cc08af: mov rax, rdx
    rax = v7500;

    // 0x140cc08b6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3033;

    // 0x140cc08c1: mov r9, rcx
    r9 = v7511;

    // 0x140cc08c4: mov rsi, rcx
    rsi = v7511;

    // 0x140cc08c7: shr r9, 0x25
    r9 = t101;

    // 0x140cc08cf: add r9, rax
    r9 = v7513;

    // 0x140cc08e7: mov rcx, rdx
    rcx = v7500;

    // 0x140cc090b: mov rax, qword ptr [rbp - 0xe8]
    rax = v3020;

    // 0x140cc0912: lea r14, [r8 + rax]
    r14 = t102;

    // 0x140cc0916: imul r14, rdi
    r14 = v7588;

    // 0x140cc0927: and rax, rsi
    rax = t103;

    // 0x140cc092d: mov r11, r9
    r11 = v7532;

    // 0x140cc0938: add r9, rax
    r9 = v7610;

    // 0x140cc0969: mov r13, r9
    r13 = v7631;

    // 0x140cc0970: mov rdx, r9
    rdx = v7631;

    // 0x140cc09b3: mov rcx, r9
    rcx = v7631;

    // 0x140cc0a0b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7259;

    // 0x140cc0a0f: lea r12, [rbx + rdi]
    r12 = t104;

    // 0x140cc0a41: sub r8, r14
    r8 = t105;

    // 0x140cc0a44: add r14, r10
    r14 = t106;

    // 0x140cc0a51: add rdx, r14
    rdx = t107;

    // 0x140cc0a54: add r8, rcx
    r8 = t108;

    // 0x140cc0a61: mov r10, qword ptr [rbp - 0x40]
    r10 = v4381;

    // 0x140cc0a65: mov rdi, r10
    rdi = v8083;

    // 0x140cc0a68: xor rdi, rsi
    rdi = v8081;

    // 0x140cc0a6f: mov rcx, rdi
    rcx = v8094;

    // 0x140cc0a76: mov rax, rdi
    rax = v8094;

    // 0x140cc0a80: imul r8, qword ptr [rbp - 0x60]
    r8 = v8073;

    // 0x140cc0a85: add rdx, r8
    rdx = t109;

    // 0x140cc0a99: mov r8, r10
    r8 = v8083;

    // 0x140cc0a9c: xor r8, rdi
    r8 = v8146;

    // 0x140cc0aa3: mov rcx, r8
    rcx = v8157;

    // 0x140cc0aaa: mov rsi, r8
    rsi = v8157;

    // 0x140cc0ac8: mov r8, r10
    r8 = v8083;

    // 0x140cc0acb: xor r8, rdi
    r8 = v8204;

    // 0x140cc0ad2: mov rcx, r8
    rcx = v8215;

    // 0x140cc0ad9: mov r9, r8
    r9 = v8215;

    // 0x140cc0b11: mov r11, qword ptr [rbp - 0x20]
    r11 = v5919;

    // 0x140cc0b15: mov r8, r11
    r8 = v8282;

    // 0x140cc0b18: imul r8, rsi
    r8 = v8280;

    // 0x140cc0b3b: mov rdi, r10
    rdi = v8083;

    // 0x140cc0b3e: xor rdi, rsi
    rdi = v8328;

    // 0x140cc0b45: mov rcx, rdi
    rcx = v8339;

    // 0x140cc0b4c: mov r9, rdi
    r9 = v8339;

    // 0x140cc0b53: shr r9, cl
    r9 = v8354;

    // 0x140cc0b56: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7542;

    // 0x140cc0b5d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7307;

    // 0x140cc0b88: mov r9, rcx
    r9 = v8428;

    // 0x140cc0b95: mov rdi, r10
    rdi = v8083;

    // 0x140cc0b98: xor rdi, rsi
    rdi = v8432;

    // 0x140cc0b9f: mov rcx, rdi
    rcx = v8443;

    // 0x140cc0ba6: mov r10, rdi
    r10 = v8443;

    // 0x140cc0bba: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7481;

    // 0x140cc0bda: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6941;

    // 0x140cc0bde: xor rsi, rdx
    rsi = t110;

    // 0x140cc0be1: imul rsi, rdx
    rsi = t111;

    // 0x140cc0be5: mov rcx, rsi
    rcx = v8527;

    // 0x140cc0be8: shr rcx, 0x3c
    rcx = t112;

    // 0x140cc0bec: mov rdi, rsi
    rdi = v8527;

    // 0x140cc0bef: shr rdi, 0x20
    rdi = t113;

    // 0x140cc0bf3: shr rdi, cl
    rdi = t114;

    // 0x140cc0bf6: mov rcx, r10
    rcx = v8512;

    // 0x140cc0c03: xor rdi, rsi
    rdi = t115;

    // 0x140cc0c06: imul rdi, rdx
    rdi = t116;

    // 0x140cc0c0a: xor rdi, qword ptr [rbp - 0x80]
    rdi = t117;

    // 0x140cc0c28: imul r10, r11
    r10 = v8609;

    // 0x140cc0c40: mov r9, qword ptr [rbp - 0x18]
    r9 = v3109;

    // 0x140cc0c4a: sub r10, rbx
    r10 = v8611;

    // 0x140cc0c61: imul r12, rax
    r12 = v8658;

    // 0x140cc0c65: lea rax, [r10 + rdi]
    rax = t118;

    // 0x140cc0c69: sub rax, r12
    rax = t119;

    // 0x140cc0c76: add r15, rax
    r15 = t120;

    // 0x140cc0c83: mov r8, qword ptr [rbp - 0x58]
    r8 = v6095;

    // 0x140cc0c87: mov rsi, r8
    rsi = v8705;

    // 0x140cc0c8a: xor rsi, rdx
    rsi = v8703;

    // 0x140cc0c91: mov rcx, rsi
    rcx = v8716;

    // 0x140cc0c98: mov rax, rsi
    rax = v8716;

    // 0x140cc0caf: mov r14, r8
    r14 = v8705;

    // 0x140cc0cb2: xor r14, rdi
    r14 = v8752;

    // 0x140cc0cb9: mov rcx, r14
    rcx = v8763;

    // 0x140cc0cc0: mov rsi, r14
    rsi = v8763;

    // 0x140cc0ce2: mov rdi, r8
    rdi = v8705;

    // 0x140cc0ce5: xor rdi, rdx
    rdi = v8814;

    // 0x140cc0cec: mov rcx, rdi
    rcx = v8825;

    // 0x140cc0cf3: mov r14, rdi
    r14 = v8825;

    // 0x140cc0d21: mov rsi, r9
    rsi = v8637;

    // 0x140cc0d24: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7252;

    // 0x140cc0d28: and edi, esi
    rdi = t121;

    // 0x140cc0d2e: imul r15, rdi
    r15 = t122;

    // 0x140cc0d45: mov rdi, r8
    rdi = v8705;

    // 0x140cc0d48: mov r9, r8
    r9 = v8705;

    // 0x140cc0d4b: xor rdi, rsi
    rdi = v8933;

    // 0x140cc0d52: mov rcx, rdi
    rcx = v8946;

    // 0x140cc0d59: mov r14, rdi
    r14 = v8946;

    // 0x140cc0d80: mov r8, rsi
    r8 = v9010;

    // 0x140cc0d8d: mov rdi, r9
    rdi = v8937;

    // 0x140cc0d90: xor rdi, rsi
    rdi = v9014;

    // 0x140cc0d97: mov rcx, rdi
    rcx = v9025;

    // 0x140cc0d9e: mov r14, rdi
    r14 = v9025;

    // 0x140cc0dae: mov rcx, r8
    rcx = v9056;

    // 0x140cc0dc5: sub r14, r15
    r14 = t123;

    // 0x140cc0dd2: add r8, r14
    r8 = t124;

    // 0x140cc0dd9: lea rcx, [r12 + r15]
    rcx = t125;

    // 0x140cc0de4: mov rax, r10
    rax = v8648;

    // 0x140cc0de7: sub rax, rcx
    rax = t126;

    // 0x140cc0dea: sub rax, r8
    rax = v9147;

    // 0x140cc0df7: add r9, rax
    r9 = t127;

    // 0x140cc0e04: mov r11, qword ptr [rbp - 0x150]
    r11 = v3046;

    // 0x140cc0e0b: mov rax, r11
    rax = v9175;

    // 0x140cc0e0e: xor rax, r13
    rax = t128;

    // 0x140cc0e11: imul rax, r13
    rax = t129;

    // 0x140cc0e15: mov rcx, rax
    rcx = v9186;

    // 0x140cc0e18: shr rcx, 0x3c
    rcx = t130;

    // 0x140cc0e1c: mov r14, rax
    r14 = v9186;

    // 0x140cc0e1f: shr r14, 0x20
    r14 = t131;

    // 0x140cc0e23: shr r14, cl
    r14 = t132;

    // 0x140cc0e30: mov rdx, r11
    rdx = v9175;

    // 0x140cc0e33: xor rdx, rdi
    rdx = t133;

    // 0x140cc0e36: imul rdx, rdi
    rdx = t134;

    // 0x140cc0e3a: mov rcx, rdx
    rcx = v9226;

    // 0x140cc0e3d: shr rcx, 0x3c
    rcx = t135;

    // 0x140cc0e41: mov rsi, rdx
    rsi = v9226;

    // 0x140cc0e44: shr rsi, 0x20
    rsi = t136;

    // 0x140cc0e48: shr rsi, cl
    rsi = t137;

    // 0x140cc0e4b: xor r14, rax
    r14 = t138;

    // 0x140cc0e4e: imul r14, r13
    r14 = t139;

    // 0x140cc0e52: xor rsi, rdx
    rsi = t140;

    // 0x140cc0e55: imul rsi, rdi
    rsi = t141;

    // 0x140cc0e59: xor r14, rsi
    r14 = t142;

    // 0x140cc0e66: xor r13, r14
    r13 = t143;

    // 0x140cc0e73: mov rdx, r11
    rdx = v9175;

    // 0x140cc0e76: xor rdx, rax
    rdx = t144;

    // 0x140cc0e79: imul rdx, rax
    rdx = t145;

    // 0x140cc0e7d: mov rcx, rdx
    rcx = v9304;

    // 0x140cc0e80: shr rcx, 0x3c
    rcx = t146;

    // 0x140cc0e84: mov rdi, rdx
    rdi = v9304;

    // 0x140cc0e87: shr rdi, 0x20
    rdi = t147;

    // 0x140cc0e8b: shr rdi, cl
    rdi = t148;

    // 0x140cc0e8e: xor rdi, rdx
    rdi = t149;

    // 0x140cc0e91: imul rdi, rax
    rdi = t150;

    // 0x140cc0e95: xor rdi, rsi
    rdi = t151;

    // 0x140cc0ea2: xor rax, rdi
    rax = t152;

    // 0x140cc0ea5: mov rcx, qword ptr [rbp - 8]
    rcx = v3341;

    // 0x140cc0ea9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6021;

    // 0x140cc0eb6: imul r9, rcx
    r9 = v9165;

    // 0x140cc0eba: or rax, r13
    rax = t153;

    // 0x140cc0ebd: sete al
    rax = t154;

    // 0x140cc0ec0: and al, dl
    rax = t155;

    // 0x140cc0ecc: mov rdi, r11
    rdi = v9175;

    // 0x140cc0ecf: xor rdi, rdx
    rdi = t156;

    // 0x140cc0ed2: imul rdi, rdx
    rdi = t157;

    // 0x140cc0ed6: mov rcx, rdi
    rcx = v9415;

    // 0x140cc0ed9: shr rcx, 0x3c
    rcx = t158;

    // 0x140cc0edd: mov r14, rdi
    r14 = v9415;

    // 0x140cc0ee0: shr r14, 0x20
    r14 = t159;

    // 0x140cc0ee4: shr r14, cl
    r14 = t160;

    // 0x140cc0ee7: xor r14, rdi
    r14 = t161;

    // 0x140cc0eea: imul r14, rdx
    r14 = t162;

    // 0x140cc0eee: xor r14, rsi
    r14 = t163;

    // 0x140cc0f03: sete cl
    rcx = t164;

    // 0x140cc0f06: movzx eax, al
    rax = t165;

    // 0x140cc0f09: and ecx, eax
    rcx = t166;

    // 0x140cc0f0b: mov rdi, rcx
    rdi = v9481;

    // 0x140cc0f18: mov rdx, r11
    rdx = v9175;

    // 0x140cc0f1b: xor rdx, rax
    rdx = t167;

    // 0x140cc0f1e: imul rdx, rax
    rdx = t168;

    // 0x140cc0f22: mov rcx, rdx
    rcx = v9501;

    // 0x140cc0f25: shr rcx, 0x3c
    rcx = t169;

    // 0x140cc0f29: mov r11, rdx
    r11 = v9501;

    // 0x140cc0f2c: shr r11, 0x20
    r11 = t170;

    // 0x140cc0f30: shr r11, cl
    r11 = t171;

    // 0x140cc0f33: xor r11, rdx
    r11 = t172;

    // 0x140cc0f36: imul r11, rax
    r11 = t173;

    // 0x140cc0f3a: xor r11, rsi
    r11 = t174;

    // 0x140cc0f41: add r10, r11
    r10 = t175;

    // 0x140cc0f44: sub r10, r12
    r10 = t176;

    // 0x140cc0f47: sub r10, r15
    r10 = t177;

    // 0x140cc0f4a: sub r10, r8
    r10 = v9575;

    // 0x140cc0f4d: sub r10, r9
    r10 = t178;

    // 0x140cc0f5a: add rax, r10
    rax = t179;

    // 0x140cc0f5d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8286;

    // 0x140cc0f68: add rcx, rbx
    rcx = v9611;

    // 0x140cc0f6b: add rcx, qword ptr [rbp - 0xf8]
    rcx = t180;

    // 0x140cc0f72: add rcx, r8
    rcx = v9627;

    // 0x140cc0f75: add rcx, r9
    rcx = t181;

    // 0x140cc0f78: imul rax, rdi
    rax = t182;

    // 0x140cc0f7c: mov r9, rdi
    r9 = v9488;

    // 0x140cc0f83: add rcx, rax
    rcx = t183;

    // 0x140cc0f8a: mov rdi, qword ptr [rbp - 8]
    rdi = v3341;

    // 0x140cc0f96: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6095;

    // 0x140cc0f9d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x140cc0fa1: sub rcx, rdx
    rcx = v9715;

    // 0x140cc0fa4: mov rax, qword ptr [rbp - 0x20]
    rax = v5919;

    // 0x140cc0fa8: or rax, qword ptr [rbp - 0x10]
    rax = v9725;

    // 0x140cc0fb0: imul rax, rcx
    rax = v9717;

    // 0x140cc0fb4: add rdx, rax
    rdx = v9745;

    // 0x140cc0fb7: sub rcx, rax
    rcx = t184;

    // 0x140cc0fba: mov rax, rcx
    rax = v9757;

    // 0x140cc0fc7: add rcx, rax
    rcx = t185;

    // 0x140cc0fca: imul rcx, qword ptr [rbp - 0x40]
    rcx = v9769;

    // 0x140cc0fdc: sub rax, rdx
    rax = t186;

    // 0x140cc0fdf: sub rax, rcx
    rax = t187;

    // 0x140cc0fec: add rsi, rax
    rsi = t188;

    // 0x140cc0ffc: mov r8, qword ptr [rbp - 0x38]
    r8 = v6941;

    // 0x140cc1000: sub r8, rdx
    r8 = t189;

    // 0x140cc1003: add r8, rax
    r8 = t190;

    // 0x140cc1006: mov r12, qword ptr [rbp - 0x28]
    r12 = v8895;

    // 0x140cc100a: imul rsi, r12
    rsi = t191;

    // 0x140cc100e: sub r8, rcx
    r8 = t192;

    // 0x140cc1011: sub r8, rsi
    r8 = t193;

    // 0x140cc101e: add rdi, r8
    rdi = t194;

    // 0x140cc1021: mov r10, qword ptr [rbp - 0x90]
    r10 = v2909;

    // 0x140cc1028: mov r8, r10
    r8 = v9875;

    // 0x140cc102b: sub r8, rdx
    r8 = t195;

    // 0x140cc103c: sub rax, rdx
    rax = t196;

    // 0x140cc103f: add rdx, rcx
    rdx = t197;

    // 0x140cc1042: sub r8, rcx
    r8 = t198;

    // 0x140cc1045: sub rax, rcx
    rax = t199;

    // 0x140cc1048: add rdx, rsi
    rdx = t200;

    // 0x140cc104b: sub r8, rsi
    r8 = t201;

    // 0x140cc104e: sub rax, rsi
    rax = t202;

    // 0x140cc1051: mov r13, qword ptr [rbp - 0x78]
    r13 = v9056;

    // 0x140cc1059: add rdx, rdi
    rdx = v9925;

    // 0x140cc105c: sub r8, rdi
    r8 = v9933;

    // 0x140cc105f: sub rax, rdi
    rax = v9941;

    // 0x140cc1062: mov r11, qword ptr [rbp - 0x80]
    r11 = v9371;

    // 0x140cc1066: imul r8, r11
    r8 = v9963;

    // 0x140cc106a: add rdx, r8
    rdx = t203;

    // 0x140cc106d: sub rax, r8
    rax = t204;

    // 0x140cc1070: imul rax, r9
    rax = t205;

    // 0x140cc1074: add rax, rdx
    rax = t206;

    // 0x140cc1077: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2955;

    // 0x140cc107e: mov r9d, edi
    r9 = t207;

    // 0x140cc1086: and r9d, ebx
    r9 = t208;

    // 0x140cc108f: mov ecx, edi
    rcx = t209;

    // 0x140cc1091: and ecx, r10d
    rcx = t210;

    // 0x140cc1094: add ecx, ecx
    rcx = t211;

    // 0x140cc1096: add r10d, edi
    r10 = t212;

    // 0x140cc1099: and r10d, ebx
    r10 = t213;

    // 0x140cc109c: neg ecx
    rcx = t214;

    // 0x140cc109e: add ecx, edi
    rcx = t215;

    // 0x140cc10a0: add ecx, 0x10cebcaf
    rcx = t216;

    // 0x140cc10a6: and ecx, ebx
    rcx = t217;

    // 0x140cc10a8: mov rdx, rdi
    rdx = v10013;

    // 0x140cc10ab: shr rdx, 0x1f
    rdx = t218;

    // 0x140cc10af: mov esi, edx
    rsi = t219;

    // 0x140cc10b1: and esi, ebx
    rsi = t220;

    // 0x140cc10b9: mov r8, rdi
    r8 = v10013;

    // 0x140cc10bc: mov r14, rdi
    r14 = v10013;

    // 0x140cc10bf: shr r8, 0x1e
    r8 = t221;

    // 0x140cc10c3: and r8d, 0x66a74756
    r8 = t222;

    // 0x140cc10cf: seta dil
    rdi = t223;

    // 0x140cc10d6: adc edx, 0x3353a3ab
    rdx = t224;

    // 0x140cc10dc: mov r9d, edx
    r9 = t224;

    // 0x140cc10df: sub r9d, r8d
    r9 = t225;

    // 0x140cc10e2: sub r9d, edi
    r9 = t226;

    // 0x140cc10e5: mov ebx, r9d
    rbx = t226;

    // 0x140cc10e8: shl r9, 0x1f
    r9 = t227;

    // 0x140cc10ec: or rcx, r9
    rcx = t228;

    // 0x140cc10ef: and ebx, r15d
    rbx = t229;

    // 0x140cc10f2: shr r14, 0x3e
    r14 = t230;

    // 0x140cc10f6: and edx, r15d
    rdx = t231;

    // 0x140cc10fb: seta bl
    rbx = t232;

    // 0x140cc10fe: or r8d, edi
    r8 = t233;

    // 0x140cc1101: neg r8d
    r8 = t234;

    // 0x140cc110b: sete r8b
    r8 = t235;

    // 0x140cc110f: and dil, r8b
    rdi = t236;

    // 0x140cc1112: or dil, bl
    rdi = t237;

    // 0x140cc1117: adc r14b, 0
    r14 = t238;

    // 0x140cc111b: sub r14b, dil
    r14 = t239;

    // 0x140cc111e: add r14b, 2
    r14 = t240;

    // 0x140cc1122: movzx edx, r14b
    rdx = t241;

    // 0x140cc1126: shl rdx, 0x3e
    rdx = t242;

    // 0x140cc1134: and rcx, r15
    rcx = t243;

    // 0x140cc1137: or rcx, rdx
    rcx = t244;

    // 0x140cc113a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8487;

    // 0x140cc113e: or rdx, qword ptr [rbp - 0x48]
    rdx = v3453;

    // 0x140cc1146: mov rdi, r13
    rdi = v9949;

    // 0x140cc1149: or rdi, r12
    rdi = v9843;

    // 0x140cc114c: mov rsi, rdi
    rsi = v10363;

    // 0x140cc114f: mov r9, qword ptr [rbp - 0x40]
    r9 = v8666;

    // 0x140cc1153: or rsi, r9
    rsi = t245;

    // 0x140cc115a: or rdx, rsi
    rdx = t246;

    // 0x140cc115d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2818;

    // 0x140cc1164: sub rsi, rcx
    rsi = t247;

    // 0x140cc1167: imul rsi, rdx
    rsi = t248;

    // 0x140cc116b: mov r8, rsi
    r8 = v10409;

    // 0x140cc117c: sub rdx, rcx
    rdx = t249;

    // 0x140cc117f: add rsi, rcx
    rsi = t250;

    // 0x140cc1182: sub rdx, r8
    rdx = t251;

    // 0x140cc118f: add rcx, rdx
    rcx = t252;

    // 0x140cc1192: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9488;

    // 0x140cc1196: or rdx, r11
    rdx = t253;

    // 0x140cc1199: imul rcx, rdx
    rcx = t254;

    // 0x140cc119d: mov r11, rdx
    r11 = v10460;

    // 0x140cc11a7: add rcx, rsi
    rcx = t255;

    // 0x140cc11aa: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2909;

    // 0x140cc11b1: mov r8, rsi
    r8 = v10492;

    // 0x140cc11c8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v8410;

    // 0x140cc1203: mov rsi, r13
    rsi = v10559;

    // 0x140cc1206: imul rsi, r8
    rsi = v10506;

    // 0x140cc1214: imul r10, rdi
    r10 = t256;

    // 0x140cc1222: sub r8, r10
    r8 = t257;

    // 0x140cc1225: add rsi, r10
    rsi = t258;

    // 0x140cc1228: imul r8, r11
    r8 = t259;

    // 0x140cc122c: add rsi, r8
    rsi = t260;

    // 0x140cc1235: mov r11, qword ptr [rbp - 0x128]
    r11 = v6156;

    // 0x140cc1242: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6095;

    // 0x140cc1268: mov rbx, r11
    rbx = v10638;

    // 0x140cc1271: mov r14, rbx
    r14 = v10698;

    // 0x140cc128d: or rdx, r11
    rdx = v10742;

    // 0x140cc12b5: mov r11, qword ptr [rbp - 0x50]
    r11 = v9668;

    // 0x140cc12b9: lea r9, [r9 + r11 + 0xb23a0]
    r9 = t261;

    // 0x140cc12c5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2673;

    // 0x140cc12db: seta al
    rax = t262;

    // 0x140cc12eb: sete cl
    rcx = t263;

    // 0x140cc1304: mov r9, qword ptr [rbp - 0x38]
    r9 = v6941;

    // 0x140cc1308: mov rax, r9
    rax = v10925;

    // 0x140cc130b: xor rax, rsi
    rax = t264;

    // 0x140cc130e: imul rax, rsi
    rax = t265;

    // 0x140cc1312: mov rcx, rax
    rcx = v10936;

    // 0x140cc1315: shr rcx, 0x3c
    rcx = t266;

    // 0x140cc1319: mov r8, rax
    r8 = v10936;

    // 0x140cc131c: shr r8, 0x20
    r8 = t267;

    // 0x140cc1320: shr r8, cl
    r8 = t268;

    // 0x140cc1323: xor eax, r8d
    rax = t269;

    // 0x140cc1326: imul esi, eax
    rsi = t270;

    // 0x140cc1333: mov r8, r9
    r8 = v10925;

    // 0x140cc1336: xor r8, rax
    r8 = t271;

    // 0x140cc1339: imul r8, rax
    r8 = t272;

    // 0x140cc133d: mov rcx, r8
    rcx = v10989;

    // 0x140cc1340: mov r9, r8
    r9 = v10989;

    // 0x140cc1343: shr rcx, 0x3c
    rcx = t273;

    // 0x140cc1347: shr r8, 0x20
    r8 = t274;

    // 0x140cc134b: shr r8, cl
    r8 = t275;

    // 0x140cc134e: xor r9d, r8d
    r9 = t276;

    // 0x140cc1351: imul eax, r9d
    rax = t277;

    // 0x140cc1355: xor eax, esi
    rax = t278;

    // 0x140cc135b: mov ecx, eax
    rcx = t278;

    // 0x140cc135d: xor cl, 0xf7
    rcx = t279;

    // 0x140cc1360: add cl, 0xc6
    rcx = t280;

    // 0x140cc1363: mov r14, qword ptr [rbp - 0x68]
    r14 = v6728;

    // 0x140cc1367: mov edi, r14d
    rdi = t281;

    // 0x140cc136a: shl edi, cl
    rdi = t282;

    // 0x140cc136c: xor al, 0x21
    rax = t283;

    // 0x140cc136e: add al, 0x76
    rax = t284;

    // 0x140cc1370: xor edi, r14d
    rdi = t285;

    // 0x140cc1373: mov r8d, edi
    r8 = t285;

    // 0x140cc1376: mov ecx, eax
    rcx = t286;

    // 0x140cc1378: shr r8d, cl
    r8 = t287;

    // 0x140cc137f: or rdx, rsi
    rdx = v11107;

    // 0x140cc1382: xor r8d, edi
    r8 = t288;

    // 0x140cc138f: imul rax, r8
    rax = t289;

    // 0x140cc1393: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2981;

    // 0x140cc139a: sub rsi, rdx
    rsi = v11135;

    // 0x140cc139d: mov rcx, rsi
    rcx = v11137;

    // 0x140cc13a0: mov r15, rsi
    r15 = v11137;

    // 0x140cc13a3: imul rcx, r13
    rcx = v11145;

    // 0x140cc13a7: sub rax, rdx
    rax = v11131;

    // 0x140cc13aa: add rdx, rcx
    rdx = v11149;

    // 0x140cc13ad: sub rax, rcx
    rax = t290;

    // 0x140cc13b0: sub r15, rcx
    r15 = t291;

    // 0x140cc13b3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8895;

    // 0x140cc13b7: imul rax, rsi
    rax = t292;

    // 0x140cc13bb: add rdx, rax
    rdx = t293;

    // 0x140cc13c2: sub r15, rax
    r15 = t294;

    // 0x140cc13cf: mov rdx, qword ptr [rbp - 8]
    rdx = v3341;

    // 0x140cc13d6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2994;

    // 0x140cc13ed: imul rcx, r13
    rcx = v11241;

    // 0x140cc1406: imul rdi, rsi
    rdi = t295;

    // 0x140cc140a: sub r9, rdi
    r9 = t296;

    // 0x140cc140d: mov r10, qword ptr [rbp - 0x88]
    r10 = v7542;

    // 0x140cc1414: add r10, r9
    r10 = v11280;

    // 0x140cc1417: sub r10, rax
    r10 = t297;

    // 0x140cc141a: sub r10, rcx
    r10 = t298;

    // 0x140cc141d: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3059;

    // 0x140cc1424: mov r8, qword ptr [rbp - 0x130]
    r8 = v6528;

    // 0x140cc142b: sub r13, r8
    r13 = v11314;

    // 0x140cc142e: imul r13, qword ptr [rbp - 0x30]
    r13 = v11318;

    // 0x140cc143b: mov eax, r14d
    rax = t299;

    // 0x140cc143e: shl eax, cl
    rax = t300;

    // 0x140cc1440: xor eax, r14d
    rax = t301;

    // 0x140cc1448: mov esi, eax
    rsi = t301;

    // 0x140cc144a: shr esi, cl
    rsi = t302;

    // 0x140cc144c: xor esi, eax
    rsi = t303;

    // 0x140cc144e: mov rcx, rdx
    rcx = v11220;

    // 0x140cc1457: mov edx, esi
    rdx = t303;

    // 0x140cc1459: shl edx, cl
    rdx = t304;

    // 0x140cc145b: xor edx, esi
    rdx = t305;

    // 0x140cc145d: add r13, r8
    r13 = v11326;

    // 0x140cc1472: rol edx, 0x1c
    rdx = t306;

    // 0x140cc1475: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9056;

    // 0x140cc1487: imul rax, rdx
    rax = t307;

    // 0x140cc148b: sub rax, r13
    rax = t308;

    // 0x140cc148e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8666;

    // 0x140cc1492: imul rax, rcx
    rax = v11465;

    // 0x140cc1496: mov rsi, r14
    rsi = v11058;

    // 0x140cc1499: sub rsi, r13
    rsi = t309;

    // 0x140cc149c: sub rsi, rax
    rsi = t310;

    // 0x140cc149f: mov r8, qword ptr [rbp - 0x28]
    r8 = v8895;

    // 0x140cc14a3: imul rsi, r8
    rsi = t311;

    // 0x140cc14ab: sub rdx, r13
    rdx = t312;

    // 0x140cc14ae: sub rdx, rax
    rdx = t313;

    // 0x140cc14b1: sub rdx, rsi
    rdx = t314;

    // 0x140cc14b8: imul r12, qword ptr [rbp - 0x20]
    r12 = v11440;

    // 0x140cc14d0: sub r12, r14
    r12 = v11542;

    // 0x140cc14e0: imul rsi, rcx
    rsi = v11564;

    // 0x140cc14f8: imul r11, r8
    r11 = t315;

    // 0x140cc14fc: sub r12, r11
    r12 = t316;

    // 0x140cc150d: add r8, r12
    r8 = t317;

    // 0x140cc1514: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10460;

    // 0x140cc151b: or rbx, rsi
    rbx = v11642;

    // 0x140cc151e: imul r15, rbx
    r15 = t318;

    // 0x140cc1522: add r15, qword ptr [rbp - 0x38]
    r15 = t319;

    // 0x140cc1526: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2673;

    // 0x140cc153e: mov r15, qword ptr [rbp - 0x120]
    r15 = v8029;

    // 0x140cc1549: add r15, r9
    r15 = t320;

    // 0x140cc154c: add rbx, r9
    rbx = t321;

    // 0x140cc154f: mov r9, qword ptr [rbp - 0x58]
    r9 = v11253;

    // 0x140cc1553: sub r15, r9
    r15 = t322;

    // 0x140cc1556: sub rbx, r9
    rbx = t323;

    // 0x140cc1559: add rdi, r9
    rdi = t324;

    // 0x140cc155c: sub r15, r10
    r15 = v11702;

    // 0x140cc155f: sub rbx, r10
    rbx = v11710;

    // 0x140cc1562: add rdi, r10
    rdi = v11718;

    // 0x140cc1565: mov r12, qword ptr [rbp - 0x80]
    r12 = v9371;

    // 0x140cc1569: imul r15, r12
    r15 = v11726;

    // 0x140cc156d: sub rbx, r15
    rbx = t325;

    // 0x140cc1570: add rdi, r15
    rdi = t326;

    // 0x140cc157d: add r10, rdi
    r10 = t327;

    // 0x140cc1580: mov r15, qword ptr [rbp - 0x18]
    r15 = v9488;

    // 0x140cc1584: imul rbx, r15
    rbx = t328;

    // 0x140cc1588: add r10, rbx
    r10 = t329;

    // 0x140cc1592: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3756;

    // 0x140cc15a0: mov r10, qword ptr [rbp - 0x178]
    r10 = v3007;

    // 0x140cc15a7: add rdi, r10
    rdi = t330;

    // 0x140cc15aa: mov r9, qword ptr [rbp - 0x48]
    r9 = v10374;

    // 0x140cc15ae: or r9, rsi
    r9 = t331;

    // 0x140cc15b1: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10541;

    // 0x140cc15b8: or rbx, r9
    rbx = t332;

    // 0x140cc15bb: imul rbx, rdi
    rbx = t333;

    // 0x140cc15bf: add rbx, qword ptr [rbp - 0x170]
    rbx = t334;

    // 0x140cc15d7: imul rdi, r9
    rdi = t335;

    // 0x140cc15db: mov rbx, r9
    rbx = v11829;

    // 0x140cc15e8: add r9, rdi
    r9 = t336;

    // 0x140cc15eb: imul r9, qword ptr [rbp - 0xe8]
    r9 = t337;

    // 0x140cc1604: imul rdi, rbx
    rdi = t338;

    // 0x140cc1612: add r9, rdi
    r9 = t339;

    // 0x140cc1615: imul r9, qword ptr [rbp - 0xd0]
    r9 = t340;

    // 0x140cc1624: mov rbx, rcx
    rbx = v11663;

    // 0x140cc1627: mov rdi, r10
    rdi = v11817;

    // 0x140cc162a: sub rdi, r13
    rdi = t341;

    // 0x140cc162d: sub rdi, rax
    rdi = t342;

    // 0x140cc1630: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11499;

    // 0x140cc1634: sub rdi, rcx
    rdi = t343;

    // 0x140cc1637: sub rdi, rdx
    rdi = v11954;

    // 0x140cc163a: imul rdi, rsi
    rdi = t344;

    // 0x140cc163e: add rax, r13
    rax = t345;

    // 0x140cc1641: add rax, rcx
    rax = t346;

    // 0x140cc1644: add rax, rdx
    rax = v11982;

    // 0x140cc1647: add rax, rdi
    rax = t347;

    // 0x140cc1671: sub rdx, rax
    rdx = v12031;

    // 0x140cc1674: imul rdx, qword ptr [rbp - 0x40]
    rdx = v12033;

    // 0x140cc1679: add rdx, rax
    rdx = v12041;

    // 0x140cc167c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v8587;

    // 0x140cc1683: sub rdi, rdx
    rdi = t348;

    // 0x140cc1690: add rax, rdi
    rax = t349;

    // 0x140cc1693: imul rax, qword ptr [rbp - 0x28]
    rax = t350;

    // 0x140cc1698: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9541;

    // 0x140cc169c: sub rdi, rdx
    rdi = t351;

    // 0x140cc169f: sub rdi, rax
    rdi = t352;

    // 0x140cc16a2: mov r9, rdi
    r9 = v12087;

    // 0x140cc16af: add rdi, r9
    rdi = t353;

    // 0x140cc16b9: add rdx, rax
    rdx = t354;

    // 0x140cc16c6: add rax, rdx
    rax = t355;

    // 0x140cc16c9: imul rdi, r15
    rdi = t356;

    // 0x140cc16cd: add rax, rdi
    rax = t357;

    // 0x140cc16e1: imul rdi, qword ptr [rbp - 0x20]
    rdi = v12156;

    // 0x140cc16e6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11609;

    // 0x140cc16ea: sub rdx, r8
    rdx = v12162;

    // 0x140cc16f7: add rax, rdx
    rax = t358;

    // 0x140cc16fa: imul rax, r12
    rax = v12174;

    // 0x140cc16fe: sub rdx, rax
    rdx = t359;

    // 0x140cc170b: add rdx, rcx
    rdx = t360;

    // 0x140cc170e: imul rdx, r15
    rdx = t361;

    // 0x140cc1719: add rdi, r14
    rdi = v12208;

    // 0x140cc1720: add rdi, r11
    rdi = t362;

    // 0x140cc1723: add rdi, r8
    rdi = v12232;

    // 0x140cc1726: add rdi, rax
    rdi = t363;

    // 0x140cc1729: add rdi, rdx
    rdi = t364;

    // 0x140cc1736: add rax, rdi
    rax = t365;

    // 0x140cc1739: add rax, qword ptr [rbp - 0x70]
    rax = t366;

    // 0x140cc173d: mov r12, rbx
    r12 = v11932;

    // 0x140cc1747: pop rbp
    rbp = v2057;

    // 0x1403b4471: mov rsp, r12
    rsp = v12282;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10005;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10484;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10628;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v11655;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11788;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11849;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11886;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11917;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11998;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403b4481: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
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
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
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
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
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
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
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
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t409;
    *(uint8_t*)0x7fff001fef3e = t410;
    *(uint8_t*)0x7fff001fef3d = t411;
    *(uint8_t*)0x7fff001fef3c = t412;
    *(uint8_t*)0x7fff001fef3b = t413;
    *(uint8_t*)0x7fff001fef3a = t414;
    *(uint8_t*)0x7fff001fef39 = t415;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t416;
    *(uint8_t*)0x7fff001fef46 = t417;
    *(uint8_t*)0x7fff001fef45 = t418;
    *(uint8_t*)0x7fff001fef44 = t419;
    *(uint8_t*)0x7fff001fef43 = t420;
    *(uint8_t*)0x7fff001fef42 = t421;
    *(uint8_t*)0x7fff001fef41 = t422;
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
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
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
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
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
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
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

    // 0x140425455: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015a9cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015a9e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cbf937: push rbp
    *(uint8_t*)0x7fff001fee37 = t423;
    *(uint8_t*)0x7fff001fee36 = t424;
    *(uint8_t*)0x7fff001fee35 = t425;
    *(uint8_t*)0x7fff001fee34 = t426;
    *(uint8_t*)0x7fff001fee33 = t427;
    *(uint8_t*)0x7fff001fee32 = t428;
    *(uint8_t*)0x7fff001fee31 = t429;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cbf946: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x4f;
    *(uint8_t*)0x7fff001fed46 = 0xa3;
    *(uint8_t*)0x7fff001fed45 = 0x99;
    *(uint8_t*)0x7fff001fed44 = 0xcf;
    *(uint8_t*)0x7fff001fed43 = 0x68;
    *(uint8_t*)0x7fff001fed42 = 0x6b;
    *(uint8_t*)0x7fff001fed41 = 0x34;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x140cbf952: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t451;
    *(uint8_t*)0x7fff001fee06 = t452;
    *(uint8_t*)0x7fff001fee05 = t453;
    *(uint8_t*)0x7fff001fee04 = t454;
    *(uint8_t*)0x7fff001fee03 = t455;
    *(uint8_t*)0x7fff001fee02 = t456;
    *(uint8_t*)0x7fff001fee01 = t457;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140cbf95b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t458;
    *(uint8_t*)0x7fff001fed7e = t459;
    *(uint8_t*)0x7fff001fed7d = t460;
    *(uint8_t*)0x7fff001fed7c = t461;
    *(uint8_t*)0x7fff001fed7b = t462;
    *(uint8_t*)0x7fff001fed7a = t463;
    *(uint8_t*)0x7fff001fed79 = t464;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x140cbf989: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x12a3739df3350db3;

    // 0x140cbf99c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x12a3739df3350db4;

    // 0x140cbf9c8: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2909;

    // 0x140cbf9dc: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140cbf9eb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t465;
    *(uint8_t*)0x7fff001fecde = t466;
    *(uint8_t*)0x7fff001fecdd = t467;
    *(uint8_t*)0x7fff001fecdc = t468;
    *(uint8_t*)0x7fff001fecdb = t469;
    *(uint8_t*)0x7fff001fecda = t470;
    *(uint8_t*)0x7fff001fecd9 = t471;
    *(uint64_t*)0x7fff001fecd8 = v2955;

    // 0x140cbf9fa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2968;

    // 0x140cbfa09: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t472;
    *(uint8_t*)0x7fff001fecd6 = t473;
    *(uint8_t*)0x7fff001fecd5 = t474;
    *(uint8_t*)0x7fff001fecd4 = t475;
    *(uint8_t*)0x7fff001fecd3 = t476;
    *(uint8_t*)0x7fff001fecd2 = t477;
    *(uint8_t*)0x7fff001fecd1 = t478;
    *(uint64_t*)0x7fff001fecd0 = v2981;

    // 0x140cbfa18: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2994;

    // 0x140cbfa27: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t479;
    *(uint8_t*)0x7fff001fecbe = t480;
    *(uint8_t*)0x7fff001fecbd = t481;
    *(uint8_t*)0x7fff001fecbc = t482;
    *(uint8_t*)0x7fff001fecbb = t483;
    *(uint8_t*)0x7fff001fecba = t484;
    *(uint8_t*)0x7fff001fecb9 = t485;
    *(uint64_t*)0x7fff001fecb8 = v3007;

    // 0x140cbfa36: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t486;
    *(uint8_t*)0x7fff001fed4e = t487;
    *(uint8_t*)0x7fff001fed4d = t488;
    *(uint8_t*)0x7fff001fed4c = t489;
    *(uint8_t*)0x7fff001fed4b = t490;
    *(uint8_t*)0x7fff001fed4a = t491;
    *(uint8_t*)0x7fff001fed49 = t492;
    *(uint64_t*)0x7fff001fed48 = v3020;

    // 0x140cbfa45: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t493;
    *(uint8_t*)0x7fff001fed66 = t494;
    *(uint8_t*)0x7fff001fed65 = t495;
    *(uint8_t*)0x7fff001fed64 = t496;
    *(uint8_t*)0x7fff001fed63 = t497;
    *(uint8_t*)0x7fff001fed62 = t498;
    *(uint8_t*)0x7fff001fed61 = t499;
    *(uint64_t*)0x7fff001fed60 = v3033;

    // 0x140cbfa54: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t500;
    *(uint8_t*)0x7fff001fece6 = t501;
    *(uint8_t*)0x7fff001fece5 = t502;
    *(uint8_t*)0x7fff001fece4 = t503;
    *(uint8_t*)0x7fff001fece3 = t504;
    *(uint8_t*)0x7fff001fece2 = t505;
    *(uint8_t*)0x7fff001fece1 = t506;
    *(uint64_t*)0x7fff001fece0 = v3046;

    // 0x140cbfa63: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t507;
    *(uint8_t*)0x7fff001fed56 = t508;
    *(uint8_t*)0x7fff001fed55 = t509;
    *(uint8_t*)0x7fff001fed54 = t510;
    *(uint8_t*)0x7fff001fed53 = t511;
    *(uint8_t*)0x7fff001fed52 = t512;
    *(uint8_t*)0x7fff001fed51 = t513;
    *(uint64_t*)0x7fff001fed50 = v3059;

    // 0x140cbfbcb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cbfbd8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3453;

    // 0x140cbfbe0: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3355;

    // 0x140cbfbf4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v3345;

    // 0x140cbfbfe: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3109;

    // 0x140cbfd26: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xfe;
    *(uint8_t*)0x7fff001fecce = 0xd0;
    *(uint8_t*)0x7fff001feccd = 0x42;
    *(uint8_t*)0x7fff001feccc = 0x5c;
    *(uint8_t*)0x7fff001feccb = 0x5d;
    *(uint8_t*)0x7fff001fecca = 0xd4;
    *(uint8_t*)0x7fff001fecc9 = 0xd1;
    *(uint64_t*)0x7fff001fecc8 = v3756;

    // 0x140cbfd45: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x1;
    *(uint8_t*)0x7fff001fecc6 = 0x30;
    *(uint8_t*)0x7fff001fecc5 = 0x3d;
    *(uint8_t*)0x7fff001fecc4 = 0xa2;
    *(uint8_t*)0x7fff001fecc3 = 0xa2;
    *(uint8_t*)0x7fff001fecc2 = 0x4b;
    *(uint8_t*)0x7fff001fecc1 = 0x1e;
    *(uint64_t*)0x7fff001fecc0 = v3897;

    // 0x140cbfd50: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2881;

    // 0x140cbfe13: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v3341;

    // 0x140cbfe74: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140cbff53: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4381;

    // 0x140cbff8e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4595;

    // 0x140cbffce: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4673;

    // 0x140cc00e4: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xd4;
    *(uint8_t*)0x7fff001fecfe = 0x99;
    *(uint8_t*)0x7fff001fecfd = 0xd4;
    *(uint8_t*)0x7fff001fecfc = 0x14;
    *(uint8_t*)0x7fff001fecfb = 0xe9;
    *(uint8_t*)0x7fff001fecfa = 0xbe;
    *(uint8_t*)0x7fff001fecf9 = 0xfc;
    *(uint64_t*)0x7fff001fecf8 = v4991;

    // 0x140cc012e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc013e: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x15;
    *(uint8_t*)0x7fff001fecf6 = 0xb1;
    *(uint8_t*)0x7fff001fecf5 = 0x42;
    *(uint8_t*)0x7fff001fecf4 = 0x9b;
    *(uint8_t*)0x7fff001fecf3 = 0xa2;
    *(uint8_t*)0x7fff001fecf2 = 0x2b;
    *(uint8_t*)0x7fff001fecf1 = 0x4b;
    *(uint64_t*)0x7fff001fecf0 = v4983;

    // 0x140cc0165: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xea;
    *(uint8_t*)0x7fff001fecee = 0x4f;
    *(uint8_t*)0x7fff001feced = 0x3d;
    *(uint8_t*)0x7fff001fecec = 0x63;
    *(uint8_t*)0x7fff001feceb = 0x5d;
    *(uint8_t*)0x7fff001fecea = 0xf4;
    *(uint8_t*)0x7fff001fece9 = 0xa4;
    *(uint64_t*)0x7fff001fece8 = v5152;

    // 0x140cc0274: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc03cf: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v4673;

    // 0x140cc03e6: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5899;

    // 0x140cc03f1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5919;

    // 0x140cc043c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x48b29ea8a0b129a;

    // 0x140cc047f: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140cc0494: mov eax, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x140cc0497: and eax, 0x7ffffffc
    *(bytes<0>*)<sym> = t515;

    // 0x140cc049c: lea esi, [r9 + r10]
    *(bytes<0>*)<sym> = t514;

    // 0x140cc04a0: and esi, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x140cc04a6: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6095;

    // 0x140cc04b1: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6156;

    // 0x140cc04bf: mov r14d, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x140cc04c2: and r14d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x140cc04c8: cmp eax, esi
    *(bytes<0>*)<sym> = t519;

    // 0x140cc04ce: lea eax, [r11 + rbx]
    *(bytes<0>*)<sym> = t520;

    // 0x140cc04d2: lea ebx, [rax + r8]
    *(bytes<0>*)<sym> = t521;

    // 0x140cc04e0: and r15d, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x140cc04f1: cmp r14d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x140cc04f8: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t524;

    // 0x140cc0509: movzx eax, r11b
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x140cc0525: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6021;

    // 0x140cc0541: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v6365;

    // 0x140cc05cf: lea r15d, [rcx + r10]
    *(bytes<0>*)<sym> = t514;

    // 0x140cc05d3: and r15d, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x140cc05dc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6528;

    // 0x140cc05ef: cmp eax, r15d
    *(bytes<0>*)<sym> = t528;

    // 0x140cc05f5: add r8d, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x140cc060e: and eax, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x140cc0611: cmp r10d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x140cc0617: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t530;

    // 0x140cc0628: movzx eax, cl
    *(bytes<0>*)<sym> = t532;
    *(bytes<0>*)<sym> = t533;

    // 0x140cc0655: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t534;

    // 0x140cc065b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t535;
    *(uint8_t*)0x7fff001fedce = t536;
    *(uint8_t*)0x7fff001fedcd = t537;
    *(uint8_t*)0x7fff001fedcc = t538;
    *(uint8_t*)0x7fff001fedcb = t539;
    *(uint8_t*)0x7fff001fedca = t540;
    *(uint8_t*)0x7fff001fedc9 = t541;
    *(uint64_t*)0x7fff001fedc8 = v6728;

    // 0x140cc0671: and r9d, eax
    *(bytes<0>*)<sym> = t542;

    // 0x140cc0674: and ecx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x140cc0687: mov ebx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x140cc0689: shr ebx, 0x13
    *(bytes<0>*)<sym> = t544;

    // 0x140cc068f: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc0696: cmp r9d, r11d
    *(bytes<0>*)<sym> = v6786;

    // 0x140cc069c: sub ebx, edi
    *(bytes<0>*)<sym> = t545;

    // 0x140cc069e: shl ebx, 0x13
    *(bytes<0>*)<sym> = t546;

    // 0x140cc06a1: or ebx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x140cc075f: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t548;
    *(uint8_t*)0x7fff001fedfe = t549;
    *(uint8_t*)0x7fff001fedfd = t550;
    *(uint8_t*)0x7fff001fedfc = t551;
    *(uint8_t*)0x7fff001fedfb = t552;
    *(uint8_t*)0x7fff001fedfa = t553;
    *(uint8_t*)0x7fff001fedf9 = t554;
    *(uint64_t*)0x7fff001fedf8 = v6941;

    // 0x140cc0785: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t555;
    *(uint8_t*)0x7fff001fedb6 = t556;
    *(uint8_t*)0x7fff001fedb5 = t557;
    *(uint8_t*)0x7fff001fedb4 = t558;
    *(uint8_t*)0x7fff001fedb3 = t559;
    *(uint8_t*)0x7fff001fedb2 = t560;
    *(uint8_t*)0x7fff001fedb1 = t561;
    *(uint64_t*)0x7fff001fedb0 = v7047;

    // 0x140cc07c4: mov dword ptr [r10 + r15], ebx
    *(uint8_t*)0x7fff001fed83 = t562;
    *(uint8_t*)0x7fff001fed82 = t563;
    *(uint8_t*)0x7fff001fed81 = t564;
    *(uint32_t*)0x7fff001fed80 = v6890;

    // 0x140cc07dc: cmp r11, rax
    *(bytes<0>*)<sym> = t565;

    // 0x140cc07e7: and eax, esi
    *(bytes<0>*)<sym> = t566;

    // 0x140cc07ed: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t567;
    *(uint8_t*)0x7fff001fede6 = t568;
    *(uint8_t*)0x7fff001fede5 = t569;
    *(uint8_t*)0x7fff001fede4 = t570;
    *(uint8_t*)0x7fff001fede3 = t571;
    *(uint8_t*)0x7fff001fede2 = t572;
    *(uint8_t*)0x7fff001fede1 = t573;
    *(uint64_t*)0x7fff001fede0 = v7259;

    // 0x140cc07f4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t574;
    *(uint8_t*)0x7fff001fee0e = t575;
    *(uint8_t*)0x7fff001fee0d = t576;
    *(uint8_t*)0x7fff001fee0c = t577;
    *(uint8_t*)0x7fff001fee0b = t578;
    *(uint8_t*)0x7fff001fee0a = t579;
    *(uint8_t*)0x7fff001fee09 = t580;
    *(uint64_t*)0x7fff001fee08 = v7252;

    // 0x140cc0814: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t581;
    *(uint8_t*)0x7fff001fedbe = t582;
    *(uint8_t*)0x7fff001fedbd = t583;
    *(uint8_t*)0x7fff001fedbc = t584;
    *(uint8_t*)0x7fff001fedbb = t585;
    *(uint8_t*)0x7fff001fedba = t586;
    *(uint8_t*)0x7fff001fedb9 = t587;
    *(uint64_t*)0x7fff001fedb8 = v7307;

    // 0x140cc08a4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t588;
    *(uint8_t*)0x7fff001fee26 = t589;
    *(uint8_t*)0x7fff001fee25 = t590;
    *(uint8_t*)0x7fff001fee24 = t591;
    *(uint8_t*)0x7fff001fee23 = t592;
    *(uint8_t*)0x7fff001fee22 = t593;
    *(uint8_t*)0x7fff001fee21 = t594;
    *(uint64_t*)0x7fff001fee20 = v7481;

    // 0x140cc08e0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7542;

    // 0x140cc097f: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc0988: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc09cb: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc09e1: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc09f2: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc0a01: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc0a3a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x98;
    *(uint8_t*)0x7fff001fed16 = 0x31;
    *(uint8_t*)0x7fff001fed15 = 0xca;
    *(uint8_t*)0x7fff001fed14 = 0xe2;
    *(uint8_t*)0x7fff001fed13 = 0x7b;
    *(uint8_t*)0x7fff001fed12 = 0xa3;
    *(uint8_t*)0x7fff001fed11 = 0x26;
    *(uint64_t*)0x7fff001fed10 = v8029;

    // 0x140cc0b1c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v8286;

    // 0x140cc0b26: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0x5f;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xf3;
    *(uint8_t*)0x7fff001fed2b = 0xbf;
    *(uint8_t*)0x7fff001fed2a = 0x7f;
    *(uint8_t*)0x7fff001fed29 = 0x3f;
    *(uint64_t*)0x7fff001fed28 = v8308;

    // 0x140cc0b61: mov qword ptr [rbx + r12], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8368;

    // 0x140cc0b7e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xd6;
    *(uint8_t*)0x7fff001fed36 = 0x98;
    *(uint8_t*)0x7fff001fed35 = 0x88;
    *(uint8_t*)0x7fff001fed34 = 0x12;
    *(uint8_t*)0x7fff001fed33 = 0x4;
    *(uint8_t*)0x7fff001fed32 = 0xc9;
    *(uint8_t*)0x7fff001fed31 = 0x13;
    *(uint64_t*)0x7fff001fed30 = v8410;

    // 0x140cc0bbe: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001ff00f = t595;
    *(uint8_t*)0x7fff001ff00e = t596;
    *(uint8_t*)0x7fff001ff00d = t597;
    *(uint8_t*)0x7fff001ff00c = t598;
    *(uint8_t*)0x7fff001ff00b = t599;
    *(uint8_t*)0x7fff001ff00a = t600;
    *(uint8_t*)0x7fff001ff009 = t601;
    *(uint64_t*)0x7fff001ff008 = v8127;

    // 0x140cc0bc5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8487;

    // 0x140cc0bfc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x73;
    *(uint8_t*)0x7fff001fed1e = 0x1f;
    *(uint8_t*)0x7fff001fed1d = 0xd9;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0xdc;
    *(uint8_t*)0x7fff001fed1a = 0x67;
    *(uint8_t*)0x7fff001fed19 = 0xf9;
    *(uint64_t*)0x7fff001fed18 = v8558;

    // 0x140cc0c0e: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t602;
    *(uint8_t*)0x7fff001fed26 = t603;
    *(uint8_t*)0x7fff001fed25 = t604;
    *(uint8_t*)0x7fff001fed24 = t605;
    *(uint8_t*)0x7fff001fed23 = t606;
    *(uint8_t*)0x7fff001fed22 = t607;
    *(uint8_t*)0x7fff001fed21 = t608;
    *(uint64_t*)0x7fff001fed20 = v8587;

    // 0x140cc0c5d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8666;

    // 0x140cc0d28: and edi, esi
    *(bytes<0>*)<sym> = t609;

    // 0x140cc0d2a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t610;
    *(uint8_t*)0x7fff001fee0e = t611;
    *(uint8_t*)0x7fff001fee0d = t612;
    *(uint8_t*)0x7fff001fee0c = t613;
    *(uint8_t*)0x7fff001fee0b = t614;
    *(uint8_t*)0x7fff001fee0a = t615;
    *(uint8_t*)0x7fff001fee09 = t616;
    *(uint64_t*)0x7fff001fee08 = v8895;

    // 0x140cc0d79: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb81a1d3bac5bdf50;

    // 0x140cc0db1: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9056;

    // 0x140cc0ddd: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t617;
    *(uint8_t*)0x7fff001fed3e = t618;
    *(uint8_t*)0x7fff001fed3d = t619;
    *(uint8_t*)0x7fff001fed3c = t620;
    *(uint8_t*)0x7fff001fed3b = t621;
    *(uint8_t*)0x7fff001fed3a = t622;
    *(uint8_t*)0x7fff001fed39 = t623;
    *(uint64_t*)0x7fff001fed38 = v9132;

    // 0x140cc0eb2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9371;

    // 0x140cc0efb: cmp r14, rcx
    *(bytes<0>*)<sym> = t624;

    // 0x140cc0f06: movzx eax, al
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x140cc0f09: and ecx, eax
    *(bytes<0>*)<sym> = t627;

    // 0x140cc0f3d: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t628;
    *(uint8_t*)0x7fff001fedd6 = t629;
    *(uint8_t*)0x7fff001fedd5 = t630;
    *(uint8_t*)0x7fff001fedd4 = t631;
    *(uint8_t*)0x7fff001fedd3 = t632;
    *(uint8_t*)0x7fff001fedd2 = t633;
    *(uint8_t*)0x7fff001fedd1 = t634;
    *(uint64_t*)0x7fff001fedd0 = v9541;

    // 0x140cc0f7f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t635;
    *(uint8_t*)0x7fff001fee1e = t636;
    *(uint8_t*)0x7fff001fee1d = t637;
    *(uint8_t*)0x7fff001fee1c = t638;
    *(uint8_t*)0x7fff001fee1b = t639;
    *(uint8_t*)0x7fff001fee1a = t640;
    *(uint8_t*)0x7fff001fee19 = t641;
    *(uint64_t*)0x7fff001fee18 = v9488;

    // 0x140cc0f86: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t642;
    *(uint8_t*)0x7fff001fede6 = t643;
    *(uint8_t*)0x7fff001fede5 = t644;
    *(uint8_t*)0x7fff001fede4 = t645;
    *(uint8_t*)0x7fff001fede3 = t646;
    *(uint8_t*)0x7fff001fede2 = t647;
    *(uint8_t*)0x7fff001fede1 = t648;
    *(uint64_t*)0x7fff001fede0 = v9668;

    // 0x140cc0fac: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9727;

    // 0x140cc107e: mov r9d, edi
    *(bytes<0>*)<sym> = t649;

    // 0x140cc1086: and r9d, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x140cc108f: mov ecx, edi
    *(bytes<0>*)<sym> = t649;

    // 0x140cc1091: and ecx, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x140cc1094: add ecx, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x140cc1096: add r10d, edi
    *(bytes<0>*)<sym> = t653;

    // 0x140cc1099: and r10d, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x140cc109c: neg ecx
    *(bytes<0>*)<sym> = t655;

    // 0x140cc109e: add ecx, edi
    *(bytes<0>*)<sym> = t656;

    // 0x140cc10a0: add ecx, 0x10cebcaf
    *(bytes<0>*)<sym> = t657;

    // 0x140cc10a6: and ecx, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x140cc10af: mov esi, edx
    *(bytes<0>*)<sym> = t659;

    // 0x140cc10b1: and esi, ebx
    *(bytes<0>*)<sym> = t660;

    // 0x140cc10c3: and r8d, 0x66a74756
    *(bytes<0>*)<sym> = t661;

    // 0x140cc10cc: cmp ecx, r10d
    *(bytes<0>*)<sym> = t662;

    // 0x140cc10d3: cmp r10d, r9d
    *(bytes<0>*)<sym> = t663;

    // 0x140cc10d6: adc edx, 0x3353a3ab
    *(bytes<0>*)<sym> = t664;

    // 0x140cc10df: sub r9d, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x140cc10e2: sub r9d, edi
    *(bytes<0>*)<sym> = t666;

    // 0x140cc10ef: and ebx, r15d
    *(bytes<0>*)<sym> = t667;

    // 0x140cc10f6: and edx, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x140cc10f9: cmp ebx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x140cc10fe: or r8d, edi
    *(bytes<0>*)<sym> = t670;

    // 0x140cc1101: neg r8d
    *(bytes<0>*)<sym> = t671;

    // 0x140cc1104: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t672;

    // 0x140cc1115: cmp edx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x140cc1122: movzx edx, r14b
    *(bytes<0>*)<sym> = t674;
    *(bytes<0>*)<sym> = t675;

    // 0x140cc1156: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t676;
    *(uint8_t*)0x7fff001fedee = t677;
    *(uint8_t*)0x7fff001feded = t678;
    *(uint8_t*)0x7fff001fedec = t679;
    *(uint8_t*)0x7fff001fedeb = t680;
    *(uint8_t*)0x7fff001fedea = t681;
    *(uint8_t*)0x7fff001fede9 = t682;
    *(uint64_t*)0x7fff001fede8 = v10374;

    // 0x140cc11a0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t683;
    *(uint8_t*)0x7fff001fed7e = t684;
    *(uint8_t*)0x7fff001fed7d = t685;
    *(uint8_t*)0x7fff001fed7c = t686;
    *(uint8_t*)0x7fff001fed7b = t687;
    *(uint8_t*)0x7fff001fed7a = t688;
    *(uint8_t*)0x7fff001fed79 = t689;
    *(uint64_t*)0x7fff001fed78 = v10460;

    // 0x140cc11f9: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10541;

    // 0x140cc1254: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc125e: cmp dword ptr [rbp - 0xbc], ebx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x140cc1290: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc1297: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cc12a8: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x140cc12c1: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t690;
    *(uint8_t*)0x7fff001fedc6 = t691;
    *(uint8_t*)0x7fff001fedc5 = t692;
    *(uint8_t*)0x7fff001fedc4 = t693;
    *(uint8_t*)0x7fff001fedc3 = t694;
    *(uint8_t*)0x7fff001fedc2 = t695;
    *(uint8_t*)0x7fff001fedc1 = t696;
    *(uint64_t*)0x7fff001fedc0 = v10808;

    // 0x140cc12cc: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t690;
    *(uint8_t*)0x7fff001fee46 = t691;
    *(uint8_t*)0x7fff001fee45 = t692;
    *(uint8_t*)0x7fff001fee44 = t693;
    *(uint8_t*)0x7fff001fee43 = t694;
    *(uint8_t*)0x7fff001fee42 = t695;
    *(uint8_t*)0x7fff001fee41 = t696;
    *(uint64_t*)0x7fff001fee40 = v10808;

    // 0x140cc12cf: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t697;
    *(uint8_t*)0x7fff001fee4e = t698;
    *(uint8_t*)0x7fff001fee4d = t699;
    *(uint8_t*)0x7fff001fee4c = t700;
    *(uint8_t*)0x7fff001fee4b = t701;
    *(uint8_t*)0x7fff001fee4a = t702;
    *(uint8_t*)0x7fff001fee49 = t703;
    *(uint64_t*)0x7fff001fee48 = v10005;

    // 0x140cc12d3: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t704;
    *(uint8_t*)0x7fff001fee76 = t705;
    *(uint8_t*)0x7fff001fee75 = t706;
    *(uint8_t*)0x7fff001fee74 = t707;
    *(uint8_t*)0x7fff001fee73 = t708;
    *(uint8_t*)0x7fff001fee72 = t709;
    *(uint8_t*)0x7fff001fee71 = t710;
    *(uint64_t*)0x7fff001fee70 = v10484;

    // 0x140cc12d7: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t711;
    *(uint8_t*)0x7fff001fee8e = t712;
    *(uint8_t*)0x7fff001fee8d = t713;
    *(uint8_t*)0x7fff001fee8c = t714;
    *(uint8_t*)0x7fff001fee8b = t715;
    *(uint8_t*)0x7fff001fee8a = t716;
    *(uint8_t*)0x7fff001fee89 = t717;
    *(uint64_t*)0x7fff001fee88 = v10628;

    // 0x140cc12e4: test r8d, 0x7ffe0001
    *(bytes<0>*)<sym> = 0x7ffe0001;

    // 0x140cc1323: xor eax, r8d
    *(bytes<0>*)<sym> = t718;

    // 0x140cc1326: imul esi, eax
    *(bytes<0>*)<sym> = t719;

    // 0x140cc134e: xor r9d, r8d
    *(bytes<0>*)<sym> = t720;

    // 0x140cc1351: imul eax, r9d
    *(bytes<0>*)<sym> = t721;

    // 0x140cc1355: xor eax, esi
    *(bytes<0>*)<sym> = t722;

    // 0x140cc1367: mov edi, r14d
    *(bytes<0>*)<sym> = t723;

    // 0x140cc136a: shl edi, cl
    *(bytes<0>*)<sym> = t724;

    // 0x140cc1370: xor edi, r14d
    *(bytes<0>*)<sym> = t725;

    // 0x140cc1376: mov ecx, eax
    *(bytes<0>*)<sym> = t726;

    // 0x140cc1378: shr r8d, cl
    *(bytes<0>*)<sym> = t727;

    // 0x140cc1382: xor r8d, edi
    *(bytes<0>*)<sym> = t728;

    // 0x140cc13be: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t729;
    *(uint8_t*)0x7fff001fedfe = t730;
    *(uint8_t*)0x7fff001fedfd = t731;
    *(uint8_t*)0x7fff001fedfc = t732;
    *(uint8_t*)0x7fff001fedfb = t733;
    *(uint8_t*)0x7fff001fedfa = t734;
    *(uint8_t*)0x7fff001fedf9 = t735;
    *(uint64_t*)0x7fff001fedf8 = v11191;

    // 0x140cc13f5: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xbd;
    *(uint8_t*)0x7fff001fedde = 0x6a;
    *(uint8_t*)0x7fff001feddd = 0x2b;
    *(uint8_t*)0x7fff001feddc = 0xa2;
    *(uint8_t*)0x7fff001feddb = 0xbe;
    *(uint8_t*)0x7fff001fedda = 0x46;
    *(uint8_t*)0x7fff001fedd9 = 0x8c;
    *(uint64_t*)0x7fff001fedd8 = v11253;

    // 0x140cc143b: mov eax, r14d
    *(bytes<0>*)<sym> = t723;

    // 0x140cc143e: shl eax, cl
    *(bytes<0>*)<sym> = t736;

    // 0x140cc1440: xor eax, r14d
    *(bytes<0>*)<sym> = t737;

    // 0x140cc144a: shr esi, cl
    *(bytes<0>*)<sym> = t738;

    // 0x140cc144c: xor esi, eax
    *(bytes<0>*)<sym> = t739;

    // 0x140cc1459: shl edx, cl
    *(bytes<0>*)<sym> = t740;

    // 0x140cc145b: xor edx, esi
    *(bytes<0>*)<sym> = t741;

    // 0x140cc14a7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t742;
    *(uint8_t*)0x7fff001fedce = t743;
    *(uint8_t*)0x7fff001fedcd = t744;
    *(uint8_t*)0x7fff001fedcc = t745;
    *(uint8_t*)0x7fff001fedcb = t746;
    *(uint8_t*)0x7fff001fedca = t747;
    *(uint8_t*)0x7fff001fedc9 = t748;
    *(uint64_t*)0x7fff001fedc8 = v11499;

    // 0x140cc14e4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x3;
    *(uint8_t*)0x7fff001fee2e = 0x30;
    *(uint8_t*)0x7fff001fee2d = 0x5b;
    *(uint8_t*)0x7fff001fee2c = 0x7e;
    *(uint8_t*)0x7fff001fee2b = 0x89;
    *(uint8_t*)0x7fff001fee2a = 0xe2;
    *(uint8_t*)0x7fff001fee29 = 0x34;
    *(uint64_t*)0x7fff001fee28 = v11572;

    // 0x140cc14ff: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t749;
    *(uint8_t*)0x7fff001fee06 = t750;
    *(uint8_t*)0x7fff001fee05 = t751;
    *(uint8_t*)0x7fff001fee04 = t752;
    *(uint8_t*)0x7fff001fee03 = t753;
    *(uint8_t*)0x7fff001fee02 = t754;
    *(uint8_t*)0x7fff001fee01 = t755;
    *(uint64_t*)0x7fff001fee00 = v11609;

    // 0x140cc152d: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t756;
    *(uint8_t*)0x7fff001fef2e = t757;
    *(uint8_t*)0x7fff001fef2d = t758;
    *(uint8_t*)0x7fff001fef2c = t759;
    *(uint8_t*)0x7fff001fef2b = t760;
    *(uint8_t*)0x7fff001fef2a = t761;
    *(uint8_t*)0x7fff001fef29 = t762;
    *(uint64_t*)0x7fff001fef28 = v11655;

    // 0x140cc158b: mov qword ptr [rcx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t763;
    *(uint8_t*)0x7fff001fef36 = t764;
    *(uint8_t*)0x7fff001fef35 = t765;
    *(uint8_t*)0x7fff001fef34 = t766;
    *(uint8_t*)0x7fff001fef33 = t767;
    *(uint8_t*)0x7fff001fef32 = t768;
    *(uint8_t*)0x7fff001fef31 = t769;
    *(uint64_t*)0x7fff001fef30 = v11788;

    // 0x140cc15c6: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t770;
    *(uint8_t*)0x7fff001fef3e = t771;
    *(uint8_t*)0x7fff001fef3d = t772;
    *(uint8_t*)0x7fff001fef3c = t773;
    *(uint8_t*)0x7fff001fef3b = t774;
    *(uint8_t*)0x7fff001fef3a = t775;
    *(uint8_t*)0x7fff001fef39 = t776;
    *(uint64_t*)0x7fff001fef38 = v11849;

    // 0x140cc15f3: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t777;
    *(uint8_t*)0x7fff001fef46 = t778;
    *(uint8_t*)0x7fff001fef45 = t779;
    *(uint8_t*)0x7fff001fef44 = t780;
    *(uint8_t*)0x7fff001fef43 = t781;
    *(uint8_t*)0x7fff001fef42 = t782;
    *(uint8_t*)0x7fff001fef41 = t783;
    *(uint64_t*)0x7fff001fef40 = v11886;

    // 0x140cc161d: mov qword ptr [rcx + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t784;
    *(uint8_t*)0x7fff001fef96 = t785;
    *(uint8_t*)0x7fff001fef95 = t786;
    *(uint8_t*)0x7fff001fef94 = t787;
    *(uint8_t*)0x7fff001fef93 = t788;
    *(uint8_t*)0x7fff001fef92 = t789;
    *(uint8_t*)0x7fff001fef91 = t790;
    *(uint64_t*)0x7fff001fef90 = v11917;

    // 0x140cc164a: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t791;
    *(uint8_t*)0x7fff001fefb6 = t792;
    *(uint8_t*)0x7fff001fefb5 = t793;
    *(uint8_t*)0x7fff001fefb4 = t794;
    *(uint8_t*)0x7fff001fefb3 = t795;
    *(uint8_t*)0x7fff001fefb2 = t796;
    *(uint8_t*)0x7fff001fefb1 = t797;
    *(uint64_t*)0x7fff001fefb0 = v11998;

    // 0x140cc16d0: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t798;
    *(uint8_t*)0x7fff001fefde = t799;
    *(uint8_t*)0x7fff001fefdd = t800;
    *(uint8_t*)0x7fff001fefdc = t801;
    *(uint8_t*)0x7fff001fefdb = t802;
    *(uint8_t*)0x7fff001fefda = t803;
    *(uint8_t*)0x7fff001fefd9 = t804;
    *(uint64_t*)0x7fff001fefd8 = v12137;

    // 0x1403b4474: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4479;

    // 0x1403b4481: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4485;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t805;
    *(uint8_t*)0x9831cae27ba3261c = t805;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t806;
    *(uint8_t*)0x9831cae27ba3261c = t806;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t807;
    *(uint8_t*)0x9831cae27ba3261c = t807;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t808;
    *(uint8_t*)0x9831cae27ba3261c = t808;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t809;
    *(uint8_t*)0x9831cae27ba3261c = t809;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t810;
    *(uint8_t*)0x9831cae27ba3261c = t810;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t811;
    *(uint8_t*)0x9831cae27ba3261c = t811;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t812;
    *(uint8_t*)0x9831cae27ba3261c = t812;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t813;
    *(uint8_t*)0x9831cae27ba3261c = t813;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t814;
    *(uint8_t*)0x9831cae27ba3261c = t814;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t815;
    *(uint8_t*)0x9831cae27ba3261c = t815;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t816;
    *(uint8_t*)0x9831cae27ba3261c = t816;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t817;
    *(uint8_t*)0x9831cae27ba3261c = t817;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t818;
    *(uint8_t*)0x9831cae27ba3261c = t818;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t819;
    *(uint8_t*)0x9831cae27ba3261c = t819;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t820;
    *(uint8_t*)0x9831cae27ba3261c = t820;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t821;
    *(uint8_t*)0x9831cae27ba3261c = t821;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t822;
    *(uint8_t*)0x9831cae27ba3261c = t822;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t823;
    *(uint8_t*)0x9831cae27ba3261c = t823;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t824;
    *(uint8_t*)0x9831cae27ba3261c = t824;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t825;
    *(uint8_t*)0x9831cae27ba3261c = t825;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t826;
    *(uint8_t*)0x9831cae27ba3261c = t826;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t827;
    *(uint8_t*)0x9831cae27ba3261c = t827;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t828;
    *(uint8_t*)0x9831cae27ba3261c = t828;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t829;
    *(uint8_t*)0x9831cae27ba3261c = t829;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t830;
    *(uint8_t*)0x9831cae27ba3261c = t830;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t831;
    *(uint8_t*)0x9831cae27ba3261c = t831;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t832;
    *(uint8_t*)0x9831cae27ba3261c = t832;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t833;
    *(uint8_t*)0x9831cae27ba3261c = t833;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t834;
    *(uint8_t*)0x9831cae27ba3261c = t834;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t835;
    *(uint8_t*)0x9831cae27ba3261c = t835;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t836;
    *(uint8_t*)0x9831cae27ba3261c = t836;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t837;
    *(uint8_t*)0x9831cae27ba3261c = t837;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t838;
    *(uint8_t*)0x9831cae27ba3261c = t838;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t839;
    *(uint8_t*)0x9831cae27ba3261c = t839;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t840;
    *(uint8_t*)0x9831cae27ba3261c = t840;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t841;
    *(uint8_t*)0x9831cae27ba3261c = t841;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t842;
    *(uint8_t*)0x9831cae27ba3261c = t842;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t843;
    *(uint8_t*)0x9831cae27ba3261c = t843;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t844;
    *(uint8_t*)0x9831cae27ba3261c = t844;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t845;
    *(uint8_t*)0x9831cae27ba3261c = t845;
```
