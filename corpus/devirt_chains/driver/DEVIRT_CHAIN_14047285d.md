# Devirtualized pseudocode — chain driver_14047285d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047285d` |
| seed | `0xbefc88c151d63ef3` |
| insns_emulated | `2126` |
| expected_insns | `1348` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1904 |
| raw mem_writes | 1962 |
| stmts after lifting | 3866 |
| constant-only writes before fold | 2166 |
| constant-only writes after fold  | 2166 |
| byte-stores coalesced | 201 |
| stmts killed by DCE | 1462 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = -(v3408)
    t2 = (v3435 + v3454)
    t3 = -(v3464)
    t4 = (v3498 - v3408)
    t5 = (v3500 + v2059)
    t6 = (v5076 - v5022)
    t7 = (v5092 - v5088)
    t8 = (v5108 + v5100)
    t9 = (v5110 + v5120)
   t10 = (v5159 - v5088)
   t11 = (v5182 + v5178)
   t12 = (v5088 + v5022)
   t13 = (v5198 + v5208)
   t14 = (v5190 - v5208)
   t15 = (v5228 + v5220)
   t16 = -(v6787)
   t17 = (v6801 + v3631)
   t18 = -(v6817)
   t19 = (v6881 - v6787)
   t20 = (v6907 * v6787)
   t21 = (v6913 + v6821)
   t22 = (v6947 - v6943)
   t23 = (v6955 - v6943)
   t24 = (v6989 + v6817)
   t25 = (v6821 - v6963)
   t26 = (v6997 + v6963)
   t27 = (v6971 - v7023)
   t28 = (v6979 - v7023)
   t29 = (v7013 + v7023)
   t30 = (v7109 * v7117)
   t31 = (v7119 + v7123)
   t32 = (v7133 - v7155)
   t33 = (v7141 - v7151)
   t34 = (v7169 - v7165)
   t35 = (v7185 - v7151)
   t36 = (v7203 + v3464)
   t37 = (v7211 + v7155)
   t38 = (v7231 - v7165)
   t39 = (v7219 + v7165)
   t40 = concat(extract<63:8>(v7165), 0x1)
   t41 = concat(extract<63:8>(v7165), 0xab)
   t42 = zext<?>(v7585)
   t43 = zext<?>(v7593)
   t44 = zext<?>(v7602)
   t45 = (v7631 - v7613)
   t46 = (v7633 + v7641)
   t47 = zext<?>(v7664)
   t48 = zext<?>(v7669)
   t49 = zext<?>(v7677)
   t50 = zext<?>(v7685)
   t51 = (v7706 >> 0x16)
   t52 = zext<?>(v7717)
   t53 = zext<?>(v7720)
   t54 = zext<?>(v7728)
   t55 = zext<?>(v7731)
   t56 = concat(0x0, (((~(v7748) & ~(v7752)) == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((~(v7765) & ~(v7769)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v7773)
   t59 = zext<?>(v7784)
   t60 = zext<?>(v7792)
   t61 = zext<?>(v7801)
   t62 = zext<?>(v7810)
   t63 = (v7802 << 0x16)
   t64 = (v7686 | v7818)
   t65 = (v7832 >> 0x2c)
   t66 = zext<?>(v7852)
   t67 = concat(0x0, (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v7877)
   t69 = concat(0x0, ((v7898 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v7902)
   t71 = zext<?>(v7910)
   t72 = concat(0x0, (((~(v7927) & ~(v7931)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v7989)
   t74 = zext<?>(v7998)
   t75 = concat(0x0, ((v8019 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v8023)
   t77 = zext<?>(v8031)
   t78 = zext<?>(v8039)
   t79 = zext<?>(v8048)
   t80 = zext<?>(v8057)
   t81 = zext<?>(v8066)
   t82 = (v7825 & v8075)
   t83 = (v8067 << 0x2c)
   t84 = (v8077 + v8114)
   t85 = (v8122 + v8084)
   t86 = (v7643 - v8144)
   t87 = (v8162 | v8164)
   t88 = (v8160 + v8164)
   t89 = (v8173 - v8166)
   t90 = (v8195 & v8193)
   t91 = (v8175 & v8193)
   t92 = (v8164 >> 0x24)
   t93 = zext<?>(v8227)
   t94 = zext<?>(v8243)
   t95 = (v8177 & v8193)
   t96 = zext<?>(v8267)
   t97 = (v8252 + v8114)
   t98 = (v8268 << 0x24)
   t99 = (v8291 + v8299)
  t100 = (v8306 - v8189)
  t101 = (v8314 - v8140)
  t102 = (v8140 + v8093)
  t103 = (v8152 - v8189)
  t104 = (v8330 + v8189)
  t105 = (v8376 + v8368)
  t106 = (v8517 * v8513)
  t107 = (v8536 * v8530)
  t108 = (v8530 * v8547)
  t109 = (v8549 + v8519)
  t110 = (v8697 * v8534)
  t111 = (v8534 * v8547)
  t112 = (v8699 + v8543)
  t113 = (v8543 - v8723)
  t114 = (v8727 + v8703)
  t115 = (v8863 + v8707)
  t116 = (v8879 - v8723)
  t117 = (v8895 + v8887)
  t118 = (v8723 + v8553)
  t119 = (v8963 - v8961)
  t120 = (v8957 - v8961)
  t121 = (v8979 - v8975)
  t122 = (v8995 + v8987)
  t123 = (v9005 + v8975)
  t124 = -(v9040)
  t125 = (v9028 + v9054)
  t126 = -(v9070)
  t127 = (v9093 - v9040)
  t128 = (v9095 + v5244)
  t129 = (v9117 * v9040)
  t130 = (v9123 + v9085)
  t131 = (v9085 - v9147)
  t132 = (v9135 - v9143)
  t133 = (v9185 - v9170)
  t134 = (v9201 - v9143)
  t135 = (v9357 - v9170)
  t136 = (v9445 + v9009)
  t137 = -(v9009)
  t138 = (v9539 + v9070)
  t139 = (v9547 + v9147)
  t140 = (v9555 + v9170)
  t141 = (v10688 ^ v10686)
  t142 = (v10692 * v10686)
  t143 = (v10703 >> 0x3c)
  t144 = (v10712 >> 0x20)
  t145 = (v10714 >> (zext<64>(extract<7:0>(v10705)) & 0x3f))
  t146 = (v10730 ^ v10728)
  t147 = (v10732 * v10728)
  t148 = (v10743 >> 0x3c)
  t149 = (v10752 >> 0x20)
  t150 = (v10754 >> (zext<64>(extract<7:0>(v10745)) & 0x3f))
  t151 = (v10721 ^ v10699)
  t152 = (v10768 * v10686)
  t153 = (v10761 ^ v10739)
  t154 = (v10779 * v10728)
  t155 = (v10775 ^ v10786)
  t156 = (v10797 + v10790)
  t157 = (v10809 ^ v10807)
  t158 = (v10811 * v10807)
  t159 = (v10822 >> 0x3c)
  t160 = (v10831 >> 0x20)
  t161 = (v10833 >> (zext<64>(extract<7:0>(v10824)) & 0x3f))
  t162 = (v10840 ^ v10818)
  t163 = (v10847 * v10807)
  t164 = (v10854 ^ v10786)
  t165 = (v10865 ^ v10858)
  t166 = (v10876 ^ v10874)
  t167 = (v10889 * v10874)
  t168 = (v10900 >> 0x3c)
  t169 = (v10909 >> 0x20)
  t170 = (v10911 >> (zext<64>(extract<7:0>(v10902)) & 0x3f))
  t171 = (v10918 ^ v10896)
  t172 = (v10925 * v10874)
  t173 = (v10932 ^ v10786)
  t174 = (v10943 ^ v10936)
  t175 = (v10945 | v10867)
  t176 = concat(0x0, ((v10964 == 1) ? 0x1 : 0x0))
  t177 = (v10970 ^ v10968)
  t178 = (v10972 * v10968)
  t179 = (v10983 >> 0x3c)
  t180 = (v10992 >> 0x20)
  t181 = (v10994 >> (zext<64>(extract<7:0>(v10985)) & 0x3f))
  t182 = (v11001 ^ v10979)
  t183 = (v11008 * v10968)
  t184 = (v11015 ^ v10786)
  t185 = concat(0x0, ((v11041 == 1) ? 0x1 : 0x0))
  t186 = (v11058 * v11045)
  t187 = (v11066 ^ v11064)
  t188 = (v11070 * v11064)
  t189 = (v11081 >> 0x3c)
  t190 = (v11090 >> 0x20)
  t191 = (v11092 >> (zext<64>(extract<7:0>(v11083)) & 0x3f))
  t192 = zext<?>(v11106)
  t193 = (v11107 * v10799)
  t194 = (v11099 ^ v11077)
  t195 = (v11118 * v11064)
  t196 = (v11131 ^ v11129)
  t197 = (v11135 * v11129)
  t198 = (v11146 >> 0x3c)
  t199 = (v11155 >> 0x20)
  t200 = (v11157 >> (zext<64>(extract<7:0>(v11148)) & 0x3f))
  t201 = (v11164 ^ v11142)
  t202 = (v11171 * v11129)
  t203 = (v11125 ^ v11178)
  t204 = (v11068 ^ v11189)
  t205 = (v11202 * v11189)
  t206 = (v11213 >> 0x3c)
  t207 = (v11222 >> 0x20)
  t208 = (v11224 >> (zext<64>(extract<7:0>(v11215)) & 0x3f))
  t209 = (v11238 ^ v11182)
  t210 = (v11231 ^ v11209)
  t211 = (v11247 * v11189)
  t212 = (v11254 ^ v11178)
  t213 = (v11267 ^ v11265)
  t214 = (v11269 * v11265)
  t215 = (v11280 >> 0x3c)
  t216 = (v11289 >> 0x20)
  t217 = (v11291 >> (zext<64>(extract<7:0>(v11282)) & 0x3f))
  t218 = (v11305 ^ v11258)
  t219 = (v11298 ^ v11276)
  t220 = (v11314 * v11265)
  t221 = (v11325 + v11114)
  t222 = (v11321 ^ v11178)
  t223 = (v11353 ^ v11346)
  t224 = concat(0x0, ((v11367 == 1) ? 0x1 : 0x0))
  t225 = (v11379 ^ v11377)
  t226 = (v11383 * v11377)
  t227 = (v11394 >> 0x3c)
  t228 = (v11403 >> 0x20)
  t229 = (v11405 >> (zext<64>(extract<7:0>(v11396)) & 0x3f))
  t230 = (v11412 ^ v11390)
  t231 = (v11419 * v11377)
  t232 = (v11432 ^ v11430)
  t233 = (v11436 * v11430)
  t234 = (v11447 >> 0x3c)
  t235 = (v11456 >> 0x20)
  t236 = (v11458 >> (zext<64>(extract<7:0>(v11449)) & 0x3f))
  t237 = (v11465 ^ v11443)
  t238 = (v11472 * v11430)
  t239 = (v11426 ^ v11479)
  t240 = (v11490 ^ v11483)
  t241 = (v11381 ^ v11499)
  t242 = (v11512 * v11499)
  t243 = (v11523 >> 0x3c)
  t244 = (v11532 >> 0x20)
  t245 = (v11534 >> (zext<64>(extract<7:0>(v11525)) & 0x3f))
  t246 = (v11541 ^ v11519)
  t247 = (v11548 * v11499)
  t248 = (v11555 ^ v11479)
  t249 = (v11568 ^ v11566)
  t250 = (v11570 * v11566)
  t251 = (v11581 >> 0x3c)
  t252 = (v11590 >> 0x20)
  t253 = (v11592 >> (zext<64>(extract<7:0>(v11583)) & 0x3f))
  t254 = (v11606 ^ v11559)
  t255 = (v11608 | v11492)
  t256 = (v11599 ^ v11577)
  t257 = (v11622 * v11566)
  t258 = (v11629 ^ v11479)
  t259 = (v11640 ^ v11633)
  t260 = (v11642 | v11615)
  t261 = concat(0x0, ((v11667 == 1) ? 0x1 : 0x0))
  t262 = (v11307 | v11240)
  t263 = (v11362 | v11682)
  t264 = concat(0x0, ((v11759 == 0) ? 0x1 : 0x0))
  t265 = concat(0x0, (((v11759 == 0) ? 0x1 : 0x0) & 0xf6))
  t266 = zext<?>(v11778)
  t267 = (v11799 * v11781)
  t268 = (v11805 + v11801)
  t269 = (v11807 * v8925)
  t270 = (v11841 - v11114)
  t271 = (v11843 + 0x79ca6)
  t272 = concat(0x0, ((v11881 == 1) ? 0x1 : 0x0))
  t273 = concat(0x0, (0x1 & ((v11881 == 1) ? 0x1 : 0x0)))
  t274 = zext<?>(v11893)
  t275 = (v11900 ^ v11896)
  t276 = (v11902 * v11896)
  t277 = (v11913 >> 0x3c)
  t278 = (v11922 >> 0x20)
  t279 = (v11924 >> (zext<64>(extract<7:0>(v11915)) & 0x3f))
  t280 = zext<?>(v11938)
  t281 = (v11931 ^ v11909)
  t282 = (v11946 * v11896)
  t283 = (v11953 ^ v11178)
  t284 = (v11114 + v11859)
  t285 = (v11957 - v11964)
  t286 = (v11980 + v11972)
  t287 = (v11982 * v11939)
  t288 = (v12005 - v11964)
  t289 = (v12007 - v11990)
  t290 = (v12025 ^ v12023)
  t291 = (v12027 * v12023)
  t292 = (v12038 >> 0x3c)
  t293 = (v12047 >> 0x20)
  t294 = (v12049 >> (zext<64>(extract<7:0>(v12040)) & 0x3f))
  t295 = (v12056 ^ v12034)
  t296 = (v12063 * v12023)
  t297 = (v12070 ^ v11479)
  t298 = (v12074 - v11964)
  t299 = (v12081 - v11990)
  t300 = (v12109 + v12101)
  t301 = (v11859 + v11327)
  t302 = (v12119 + v11990)
  t303 = (v12143 + v12135)
  t304 = zext<?>(v12180)
  t305 = zext<?>(v12183)
  t306 = zext<?>(v12191)
  t307 = zext<?>(v12200)
  t308 = zext<?>(v12205)
  t309 = (v12214 >> 0x1e)
  t310 = (v12223 >> 0x1e)
  t311 = zext<?>(v12232)
  t312 = (v11939 | v11863)
  t313 = zext<?>(v12260)
  t314 = zext<?>(v12263)
  t315 = zext<?>(v12271)
  t316 = zext<?>(v12279)
  t317 = (v12287 >> 0x1f)
  t318 = (v12296 >> 0x1f)
  t319 = zext<?>(v12305)
  t320 = zext<?>(v12308)
  t321 = zext<?>(v12316)
  t322 = concat(0x0, (((~(v12334) & ~(v12338)) == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, (((~(v12351) & ~(v12355)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v12391)
  t325 = zext<?>(v12402)
  t326 = zext<?>(v12410)
  t327 = zext<?>(v12419)
  t328 = zext<?>(v12428)
  t329 = (v12420 << 0x1f)
  t330 = (v12280 | v12436)
  t331 = (v12178 >> 0x3d)
  t332 = (v11898 >> 0x3d)
  t333 = zext<?>(v12468)
  t334 = (v12450 >> 0x3e)
  t335 = (v12459 >> 0x3e)
  t336 = concat(extract<63:8>(v12309), (((~(v12492) & ~(v12496)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v12500)
  t338 = concat(extract<63:8>(v12501), ((v12514 == 1) ? 0x1 : 0x0))
  t339 = concat(0x0, ((((~(v12334) & ~(v12338)) == 1) ? 0x1 : 0x0) & ((v12514 == 1) ? 0x1 : 0x0)))
  t340 = concat(0x0, (((((~(v12334) & ~(v12338)) == 1) ? 0x1 : 0x0) & ((v12514 == 1) ? 0x1 : 0x0)) | (((~(v12492) & ~(v12496)) == 1) ? 0x1 : 0x0)))
  t341 = concat(extract<63:8>(v12429), (((~(v12534) & ~(v12538)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v12542)
  t343 = zext<?>(v12551)
  t344 = concat(extract<63:8>(v12309), ((v12565 == 1) ? 0x1 : 0x0))
  t345 = concat(0x0, ((((~(v12351) & ~(v12355)) == 1) ? 0x1 : 0x0) & ((v12565 == 1) ? 0x1 : 0x0)))
  t346 = concat(0x0, (((((~(v12351) & ~(v12355)) == 1) ? 0x1 : 0x0) & ((v12565 == 1) ? 0x1 : 0x0)) | (((~(v12534) & ~(v12538)) == 1) ? 0x1 : 0x0)))
  t347 = concat(0x0, ((((((~(v12351) & ~(v12355)) == 1) ? 0x1 : 0x0) & ((v12565 == 1) ? 0x1 : 0x0)) | (((~(v12534) & ~(v12538)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12468)))
  t348 = concat(extract<63:8>(v12483), (extract<7:0>(v12483) + extract<7:0>(v12476)))
  t349 = concat(extract<63:8>(v12483), ((extract<7:0>(v12483) + extract<7:0>(v12476)) + (((((~(v12334) & ~(v12338)) == 1) ? 0x1 : 0x0) & ((v12514 == 1) ? 0x1 : 0x0)) | (((~(v12492) & ~(v12496)) == 1) ? 0x1 : 0x0))))
  t350 = concat(extract<63:8>(v12483), (((extract<7:0>(v12483) + extract<7:0>(v12476)) + (((((~(v12334) & ~(v12338)) == 1) ? 0x1 : 0x0) & ((v12514 == 1) ? 0x1 : 0x0)) | (((~(v12492) & ~(v12496)) == 1) ? 0x1 : 0x0))) - ((((((~(v12351) & ~(v12355)) == 1) ? 0x1 : 0x0) & ((v12565 == 1) ? 0x1 : 0x0)) | (((~(v12534) & ~(v12538)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12468))))
  t351 = (v12615 & v12443)
  t352 = zext<?>(v12625)
  t353 = (v12626 << 0x3e)
  t354 = (v12617 | v12628)
  t355 = (v12642 - v12635)
  t356 = (v12644 * v12652)
  t357 = (v12654 + v12635)
  t358 = (v12635 - v12668)
  t359 = (v12670 * v12240)
  t360 = (v12682 - v12668)
  t361 = (v12668 + v12678)
  t362 = (v12684 - v12678)
  t363 = (v12372 - v12807)
  t364 = (v12809 * v12652)
  t365 = (v12817 + v12807)
  t366 = (v12874 + v11327)
  t367 = (v12917 * v11939)
  t368 = (v12911 - v12925)
  t369 = (v12937 + v12929)
  t370 = (v12961 + v12959)
  t371 = (v12975 + v12925)
  t372 = (v13007 + v12999)
  t373 = (v13009 + v12724)
  t374 = (v13201 * v13199)
  t375 = (v13207 >> 0x20)
  t376 = (v13216 >> 0x3c)
  t377 = (v13225 >> (zext<64>(extract<7:0>(v13218)) & 0x3f))
  t378 = (v13227 ^ v13203)
  t379 = (v13242 * v13199)
  t380 = (v13249 ^ v13197)
  t381 = (v13209 >> (zext<64>(extract<7:0>(v13218)) & 0x3f))
  t382 = (v13260 ^ v13203)
  t383 = (v13267 * v13199)
  t384 = (v13274 ^ v13197)
  t385 = (v13285 * v13278)
  t386 = (v13291 ^ v13287)
  t387 = (v13317 * v13253)
  t388 = -(v13319)
  t389 = (v13350 * v13278)
  t390 = (v13356 ^ v13352)
  t391 = (v13365 * v13253)
  t392 = -(v13367)
  t393 = (v13293 + v13107)
  t394 = (v13402 * v13278)
  t395 = (v13408 ^ v13404)
  t396 = concat(extract<63:8>(v13417), 0x0)
  t397 = concat(extract<63:8>(v13417), 0x8)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v3408)
  t483 = extract<55:48>(v3408)
  t484 = extract<47:40>(v3408)
  t485 = extract<39:32>(v3408)
  t486 = extract<31:24>(v3408)
  t487 = extract<23:16>(v3408)
  t488 = extract<15:8>(v3408)
  t489 = extract<63:56>(v3464)
  t490 = extract<55:48>(v3464)
  t491 = extract<47:40>(v3464)
  t492 = extract<39:32>(v3464)
  t493 = extract<31:24>(v3464)
  t494 = extract<23:16>(v3464)
  t495 = extract<15:8>(v3464)
  t496 = extract<63:56>(v3479)
  t497 = extract<55:48>(v3479)
  t498 = extract<47:40>(v3479)
  t499 = extract<39:32>(v3479)
  t500 = extract<31:24>(v3479)
  t501 = extract<23:16>(v3479)
  t502 = extract<15:8>(v3479)
  t503 = extract<63:56>(v3508)
  t504 = extract<55:48>(v3508)
  t505 = extract<47:40>(v3508)
  t506 = extract<39:32>(v3508)
  t507 = extract<31:24>(v3508)
  t508 = extract<23:16>(v3508)
  t509 = extract<15:8>(v3508)
  t510 = extract<63:56>(v3540)
  t511 = extract<55:48>(v3540)
  t512 = extract<47:40>(v3540)
  t513 = extract<39:32>(v3540)
  t514 = extract<31:24>(v3540)
  t515 = extract<23:16>(v3540)
  t516 = extract<15:8>(v3540)
  t517 = extract<63:56>(v3553)
  t518 = extract<55:48>(v3553)
  t519 = extract<47:40>(v3553)
  t520 = extract<39:32>(v3553)
  t521 = extract<31:24>(v3553)
  t522 = extract<23:16>(v3553)
  t523 = extract<15:8>(v3553)
  t524 = extract<63:56>(v3566)
  t525 = extract<55:48>(v3566)
  t526 = extract<47:40>(v3566)
  t527 = extract<39:32>(v3566)
  t528 = extract<31:24>(v3566)
  t529 = extract<23:16>(v3566)
  t530 = extract<15:8>(v3566)
  t531 = extract<63:56>(v3592)
  t532 = extract<55:48>(v3592)
  t533 = extract<47:40>(v3592)
  t534 = extract<39:32>(v3592)
  t535 = extract<31:24>(v3592)
  t536 = extract<23:16>(v3592)
  t537 = extract<15:8>(v3592)
  t538 = extract<63:56>(v3605)
  t539 = extract<55:48>(v3605)
  t540 = extract<47:40>(v3605)
  t541 = extract<39:32>(v3605)
  t542 = extract<31:24>(v3605)
  t543 = extract<23:16>(v3605)
  t544 = extract<15:8>(v3605)
  t545 = extract<63:56>(v3618)
  t546 = extract<55:48>(v3618)
  t547 = extract<47:40>(v3618)
  t548 = extract<39:32>(v3618)
  t549 = extract<31:24>(v3618)
  t550 = extract<23:16>(v3618)
  t551 = extract<15:8>(v3618)
  t552 = extract<63:56>(v3631)
  t553 = extract<55:48>(v3631)
  t554 = extract<47:40>(v3631)
  t555 = extract<39:32>(v3631)
  t556 = extract<31:24>(v3631)
  t557 = extract<23:16>(v3631)
  t558 = extract<15:8>(v3631)
  t559 = extract<63:56>(v3644)
  t560 = extract<55:48>(v3644)
  t561 = extract<47:40>(v3644)
  t562 = extract<39:32>(v3644)
  t563 = extract<31:24>(v3644)
  t564 = extract<23:16>(v3644)
  t565 = extract<15:8>(v3644)
  t566 = extract<63:56>(v7090)
  t567 = extract<55:48>(v7090)
  t568 = extract<47:40>(v7090)
  t569 = extract<39:32>(v7090)
  t570 = extract<31:24>(v7090)
  t571 = extract<23:16>(v7090)
  t572 = extract<15:8>(v7090)
  t573 = extract<63:56>(v7267)
  t574 = extract<55:48>(v7267)
  t575 = extract<47:40>(v7267)
  t576 = extract<39:32>(v7267)
  t577 = extract<31:24>(v7267)
  t578 = extract<23:16>(v7267)
  t579 = extract<15:8>(v7267)
  t580 = extract<63:56>(v7382)
  t581 = extract<55:48>(v7382)
  t582 = extract<47:40>(v7382)
  t583 = extract<39:32>(v7382)
  t584 = extract<31:24>(v7382)
  t585 = extract<23:16>(v7382)
  t586 = extract<15:8>(v7382)
  t587 = (0x1000000 | extract<31:0>(v7583))
  t588 = extract<31:0>((v7579 + v7583))
  t589 = (v7593 - v7585)
  t590 = extract<31:0>(v7598)
  t591 = (v7664 & 0x3fffff)
  t592 = (v7593 & 0x3fffff)
  t593 = (v7602 & 0x3fffff)
  t594 = extract<31:0>(v7710)
  t595 = (v7717 & 0x3fffff)
  t596 = extract<31:0>((v7699 + v7710))
  t597 = (extract<31:0>(v7710) | 0x4)
  t598 = (v7669 - v7677)
  t599 = (v7685 - v7677)
  t600 = (v7728 + extract<31:0>(v7754))
  t601 = (v7773 & 0x3fffff)
  t602 = (v7773 - v7731)
  t603 = (v7792 - extract<31:0>(v7771))
  t604 = (0x3fffff & v7801)
  t605 = extract<31:0>(v7834)
  t606 = (v7720 - v7784)
  t607 = (0x4 + extract<31:0>(v7754))
  t608 = (v7877 & 0x3fffff)
  t609 = (extract<31:0>(v7900) & extract<31:0>(v7754))
  t610 = (v7902 | extract<31:0>(v7875))
  t611 = (v7810 - v7784)
  t612 = extract<63:56>(v7948)
  t613 = extract<55:48>(v7948)
  t614 = extract<47:40>(v7948)
  t615 = extract<39:32>(v7948)
  t616 = extract<31:24>(v7948)
  t617 = extract<23:16>(v7948)
  t618 = extract<15:8>(v7948)
  t619 = extract<63:56>(v7961)
  t620 = extract<55:48>(v7961)
  t621 = extract<47:40>(v7961)
  t622 = extract<39:32>(v7961)
  t623 = extract<31:24>(v7961)
  t624 = extract<23:16>(v7961)
  t625 = extract<15:8>(v7961)
  t626 = extract<63:56>(v7974)
  t627 = extract<55:48>(v7974)
  t628 = extract<47:40>(v7974)
  t629 = extract<39:32>(v7974)
  t630 = extract<31:24>(v7974)
  t631 = extract<23:16>(v7974)
  t632 = extract<15:8>(v7974)
  t633 = (v7731 + extract<31:0>(v7771))
  t634 = -(v7989)
  t635 = (v7998 & 0x3fffff)
  t636 = (extract<31:0>(v8021) & extract<31:0>(v7771))
  t637 = (v8023 | extract<31:0>(v7987))
  t638 = (v8031 + v7852)
  t639 = (v8048 + v7910)
  t640 = (v8057 - v8039)
  t641 = extract<31:0>(v8211)
  t642 = (v8204 - v8197)
  t643 = (extract<31:0>(v8211) + zext<?>(v8237))
  t644 = (v8204 - v8252)
  t645 = (v8243 - (v8227 + zext<?>(v8261)))
  t646 = extract<63:56>(v8392)
  t647 = extract<55:48>(v8392)
  t648 = extract<47:40>(v8392)
  t649 = extract<39:32>(v8392)
  t650 = extract<31:24>(v8392)
  t651 = extract<23:16>(v8392)
  t652 = extract<15:8>(v8392)
  t653 = extract<63:56>(v8925)
  t654 = extract<55:48>(v8925)
  t655 = extract<47:40>(v8925)
  t656 = extract<39:32>(v8925)
  t657 = extract<31:24>(v8925)
  t658 = extract<23:16>(v8925)
  t659 = extract<15:8>(v8925)
  t660 = extract<63:56>(v9070)
  t661 = extract<55:48>(v9070)
  t662 = extract<47:40>(v9070)
  t663 = extract<39:32>(v9070)
  t664 = extract<31:24>(v9070)
  t665 = extract<23:16>(v9070)
  t666 = extract<15:8>(v9070)
  t667 = extract<63:56>(v9147)
  t668 = extract<55:48>(v9147)
  t669 = extract<47:40>(v9147)
  t670 = extract<39:32>(v9147)
  t671 = extract<31:24>(v9147)
  t672 = extract<23:16>(v9147)
  t673 = extract<15:8>(v9147)
  t674 = extract<63:56>(v9170)
  t675 = extract<55:48>(v9170)
  t676 = extract<47:40>(v9170)
  t677 = extract<39:32>(v9170)
  t678 = extract<31:24>(v9170)
  t679 = extract<23:16>(v9170)
  t680 = extract<15:8>(v9170)
  t681 = extract<63:56>(v9467)
  t682 = extract<55:48>(v9467)
  t683 = extract<47:40>(v9467)
  t684 = extract<39:32>(v9467)
  t685 = extract<31:24>(v9467)
  t686 = extract<23:16>(v9467)
  t687 = extract<15:8>(v9467)
  t688 = extract<63:56>(v9579)
  t689 = extract<55:48>(v9579)
  t690 = extract<47:40>(v9579)
  t691 = extract<39:32>(v9579)
  t692 = extract<31:24>(v9579)
  t693 = extract<23:16>(v9579)
  t694 = extract<15:8>(v9579)
  t695 = extract<63:56>(v9727)
  t696 = extract<55:48>(v9727)
  t697 = extract<47:40>(v9727)
  t698 = extract<39:32>(v9727)
  t699 = extract<31:24>(v9727)
  t700 = extract<23:16>(v9727)
  t701 = extract<15:8>(v9727)
  t702 = extract<63:56>(v10690)
  t703 = extract<55:48>(v10690)
  t704 = extract<47:40>(v10690)
  t705 = extract<39:32>(v10690)
  t706 = extract<31:24>(v10690)
  t707 = extract<23:16>(v10690)
  t708 = extract<15:8>(v10690)
  t709 = (v11019 - v11026)
  t710 = extract<63:56>(v11045)
  t711 = extract<55:48>(v11045)
  t712 = extract<47:40>(v11045)
  t713 = extract<39:32>(v11045)
  t714 = extract<31:24>(v11045)
  t715 = extract<23:16>(v11045)
  t716 = extract<15:8>(v11045)
  t717 = (extract<31:0>(v11043) & extract<31:0>(v10966))
  t718 = extract<63:56>(v11068)
  t719 = extract<55:48>(v11068)
  t720 = extract<47:40>(v11068)
  t721 = extract<39:32>(v11068)
  t722 = extract<31:24>(v11068)
  t723 = extract<23:16>(v11068)
  t724 = extract<15:8>(v11068)
  t725 = extract<63:56>(v11327)
  t726 = extract<55:48>(v11327)
  t727 = extract<47:40>(v11327)
  t728 = extract<39:32>(v11327)
  t729 = extract<31:24>(v11327)
  t730 = extract<23:16>(v11327)
  t731 = extract<15:8>(v11327)
  t732 = extract<63:56>(v11381)
  t733 = extract<55:48>(v11381)
  t734 = extract<47:40>(v11381)
  t735 = extract<39:32>(v11381)
  t736 = extract<31:24>(v11381)
  t737 = extract<23:16>(v11381)
  t738 = extract<15:8>(v11381)
  t739 = (((v11759 == 0) ? 0x1 : 0x0) & 0xf6)
  t740 = zext<?>(v11777)
  t741 = extract<63:56>(v11781)
  t742 = extract<55:48>(v11781)
  t743 = extract<47:40>(v11781)
  t744 = extract<39:32>(v11781)
  t745 = extract<31:24>(v11778)
  t746 = extract<23:16>(v11778)
  t747 = extract<15:8>(v11778)
  t748 = extract<63:56>(v11815)
  t749 = extract<55:48>(v11815)
  t750 = extract<47:40>(v11815)
  t751 = extract<39:32>(v11815)
  t752 = extract<31:24>(v11815)
  t753 = extract<23:16>(v11815)
  t754 = extract<15:8>(v11815)
  t755 = (0x1 & ((v11881 == 1) ? 0x1 : 0x0))
  t756 = zext<?>(v11892)
  t757 = (extract<31:0>(v11371) & v11893)
  t758 = extract<63:56>(v11939)
  t759 = extract<55:48>(v11939)
  t760 = extract<47:40>(v11939)
  t761 = extract<39:32>(v11939)
  t762 = extract<31:24>(v11938)
  t763 = extract<23:16>(v11938)
  t764 = extract<15:8>(v11938)
  t765 = extract<63:56>(v12157)
  t766 = extract<55:48>(v12157)
  t767 = extract<47:40>(v12157)
  t768 = extract<39:32>(v12157)
  t769 = extract<31:24>(v12157)
  t770 = extract<23:16>(v12157)
  t771 = extract<15:8>(v12157)
  t772 = extract<31:0>(v11898)
  t773 = (v12180 & extract<31:0>(v12178))
  t774 = (v12183 + v12183)
  t775 = extract<31:0>((v11898 + v12178))
  t776 = (v12200 - v12191)
  t777 = (extract<31:0>(v12216) & extract<31:0>(v12225))
  t778 = extract<63:56>(v12240)
  t779 = extract<55:48>(v12240)
  t780 = extract<47:40>(v12240)
  t781 = extract<39:32>(v12240)
  t782 = extract<31:24>(v12240)
  t783 = extract<23:16>(v12240)
  t784 = extract<15:8>(v12240)
  t785 = (v12260 & 0x7fffffff)
  t786 = (v12200 & 0x7fffffff)
  t787 = (v12205 & 0x7fffffff)
  t788 = extract<31:0>(v12298)
  t789 = (v12305 & 0x7fffffff)
  t790 = (extract<31:0>(v12298) + extract<31:0>(v12289))
  t791 = (v12263 - v12271)
  t792 = (v12279 - v12271)
  t793 = (v12316 + extract<31:0>(v12340))
  t794 = (v12391 & 0x7fffffff)
  t795 = (v12391 - v12232)
  t796 = (v12410 - extract<31:0>(v12357))
  t797 = (0x7fffffff & v12419)
  t798 = (extract<31:0>(v12452) & extract<31:0>(v12461))
  t799 = (v12308 - v12402)
  t800 = (extract<31:0>(v12289) + extract<31:0>(v12340))
  t801 = (v12500 & 0x7fffffff)
  t802 = (v12428 - v12402)
  t803 = (v12232 + extract<31:0>(v12357))
  t804 = -(v12542)
  t805 = (v12551 & 0x7fffffff)
  t806 = (((extract<7:0>(v12483) + extract<7:0>(v12476)) + (((((~(v12334) & ~(v12338)) == 1) ? 0x1 : 0x0) & ((v12514 == 1) ? 0x1 : 0x0)) | (((~(v12492) & ~(v12496)) == 1) ? 0x1 : 0x0))) - ((((((~(v12351) & ~(v12355)) == 1) ? 0x1 : 0x0) & ((v12565 == 1) ? 0x1 : 0x0)) | (((~(v12534) & ~(v12538)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12468)))
  t807 = zext<?>(v12624)
  t808 = extract<63:56>(v12724)
  t809 = extract<55:48>(v12724)
  t810 = extract<47:40>(v12724)
  t811 = extract<39:32>(v12724)
  t812 = extract<31:24>(v12724)
  t813 = extract<23:16>(v12724)
  t814 = extract<15:8>(v12724)
  t815 = extract<63:56>(v12714)
  t816 = extract<55:48>(v12714)
  t817 = extract<47:40>(v12714)
  t818 = extract<39:32>(v12714)
  t819 = extract<31:24>(v12714)
  t820 = extract<23:16>(v12714)
  t821 = extract<15:8>(v12714)
  t822 = extract<63:56>(v12783)
  t823 = extract<55:48>(v12783)
  t824 = extract<47:40>(v12783)
  t825 = extract<39:32>(v12783)
  t826 = extract<31:24>(v12783)
  t827 = extract<23:16>(v12783)
  t828 = extract<15:8>(v12783)
  t829 = extract<63:56>(v12666)
  t830 = extract<55:48>(v12666)
  t831 = extract<47:40>(v12666)
  t832 = extract<39:32>(v12666)
  t833 = extract<31:24>(v12666)
  t834 = extract<23:16>(v12666)
  t835 = extract<15:8>(v12666)
  t836 = extract<63:56>(v12821)
  t837 = extract<55:48>(v12821)
  t838 = extract<47:40>(v12821)
  t839 = extract<39:32>(v12821)
  t840 = extract<31:24>(v12821)
  t841 = extract<23:16>(v12821)
  t842 = extract<15:8>(v12821)
  t843 = extract<63:56>(v12882)
  t844 = extract<55:48>(v12882)
  t845 = extract<47:40>(v12882)
  t846 = extract<39:32>(v12882)
  t847 = extract<31:24>(v12882)
  t848 = extract<23:16>(v12882)
  t849 = extract<15:8>(v12882)
  t850 = extract<63:56>(v13087)
  t851 = extract<55:48>(v13087)
  t852 = extract<47:40>(v13087)
  t853 = extract<39:32>(v13087)
  t854 = extract<31:24>(v13087)
  t855 = extract<23:16>(v13087)
  t856 = extract<15:8>(v13087)
  t857 = extract<63:56>(v13063)
  t858 = extract<55:48>(v13063)
  t859 = extract<47:40>(v13063)
  t860 = extract<39:32>(v13063)
  t861 = extract<31:24>(v13063)
  t862 = extract<23:16>(v13063)
  t863 = extract<15:8>(v13063)
  t864 = extract<63:56>(v13071)
  t865 = extract<55:48>(v13071)
  t866 = extract<47:40>(v13071)
  t867 = extract<39:32>(v13071)
  t868 = extract<31:24>(v13071)
  t869 = extract<23:16>(v13071)
  t870 = extract<15:8>(v13071)
  t871 = extract<63:56>(v13103)
  t872 = extract<55:48>(v13103)
  t873 = extract<47:40>(v13103)
  t874 = extract<39:32>(v13103)
  t875 = extract<31:24>(v13103)
  t876 = extract<23:16>(v13103)
  t877 = extract<15:8>(v13103)
  t878 = extract<63:56>(v13101)
  t879 = extract<55:48>(v13101)
  t880 = extract<47:40>(v13101)
  t881 = extract<39:32>(v13101)
  t882 = extract<31:24>(v13101)
  t883 = extract<23:16>(v13101)
  t884 = extract<15:8>(v13101)
  t885 = extract<63:56>(-(v13358))
  t886 = extract<55:48>(-(v13358))
  t887 = extract<47:40>(-(v13358))
  t888 = extract<39:32>(-(v13358))
  t889 = extract<31:24>(-(v13358))
  t890 = extract<23:16>(-(v13358))
  t891 = extract<15:8>(-(v13358))
  t892 = -(v13358)
  t893 = (v13417 - 0x40)
  t894 = (v13417 - 0x320)
  t895 = extract<63:56>(v13398)
  t896 = extract<55:48>(v13398)
  t897 = extract<47:40>(v13398)
  t898 = extract<39:32>(v13398)
  t899 = extract<31:24>(v13398)
  t900 = extract<23:16>(v13398)
  t901 = extract<15:8>(v13398)
  t902 = extract<63:56>(v13417)
  t903 = extract<55:48>(v13417)
  t904 = extract<47:40>(v13417)
  t905 = extract<39:32>(v13417)
  t906 = extract<31:24>(v13417)
  t907 = extract<23:16>(v13417)
  t908 = extract<15:8>(v13417)
  t909 = extract<63:56>(v13425)
  t910 = extract<55:48>(v13425)
  t911 = extract<47:40>(v13425)
  t912 = extract<39:32>(v13425)
  t913 = extract<31:24>(v13425)
  t914 = extract<23:16>(v13425)
  t915 = extract<15:8>(v13425)
  t916 = extract<63:56>(v13446)
  t917 = extract<55:48>(v13446)
  t918 = extract<47:40>(v13446)
  t919 = extract<39:32>(v13446)
  t920 = extract<31:24>(v13446)
  t921 = extract<23:16>(v13446)
  t922 = extract<15:8>(v13446)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14158a3e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c69ba7: mov rbp, rsp
    rbp = v2770;

    // 0x140c69bb1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140c69bb9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140c69bc1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140c69c53: add rax, rsi
    rax = v2949;

    // 0x140c69c72: mov rdi, r9
    rdi = v2794;

    // 0x140c69c75: xor rdi, rsi
    rdi = v2984;

    // 0x140c69c7c: mov rcx, rdi
    rcx = v2995;

    // 0x140c69c83: mov r8, rdi
    r8 = v2995;

    // 0x140c69c94: mov rbx, r8
    rbx = v3031;

    // 0x140c69ca1: mov rdi, r9
    rdi = v2794;

    // 0x140c69ca4: xor r9, r8
    r9 = v3037;

    // 0x140c69cab: mov rcx, r9
    rcx = v3048;

    // 0x140c69cb2: mov rsi, r9
    rsi = v3048;

    // 0x140c69cb9: shr rsi, cl
    rsi = v3063;

    // 0x140c69cc6: mov r11, rdi
    r11 = v3039;

    // 0x140c69cc9: mov r15, rdi
    r15 = v3039;

    // 0x140c69ccc: xor r11, r10
    r11 = v3077;

    // 0x140c69cd3: mov rcx, r11
    rcx = v3090;

    // 0x140c69cda: mov rdi, r11
    rdi = v3090;

    // 0x140c69ce1: shr rdi, cl
    rdi = v3105;

    // 0x140c69cfc: mov r9, r15
    r9 = v3081;

    // 0x140c69cff: xor r9, r8
    r9 = v3141;

    // 0x140c69d06: mov rcx, r9
    rcx = v3152;

    // 0x140c69d0d: mov r10, r9
    r10 = v3152;

    // 0x140c69db5: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140c69dba: mov r8, rcx
    r8 = v3359;

    // 0x140c69dd3: mov rcx, r9
    rcx = v3429;

    // 0x140c69dd6: sub rcx, rdi
    rcx = t1;

    // 0x140c69de5: add rcx, r10
    rcx = t2;

    // 0x140c69de8: imul rcx, rsi
    rcx = v3456;

    // 0x140c69df3: sub r9, rcx
    r9 = t3;

    // 0x140c69dfd: mov rcx, r9
    rcx = v3479;

    // 0x140c69e00: sub rcx, rdi
    rcx = t4;

    // 0x140c69e03: add rcx, qword ptr [r12 + 0x158]
    rcx = t5;

    // 0x140c69e12: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c69e1d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c69e29: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c69e35: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c69e44: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c69e53: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c69e62: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c69e71: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140c69e80: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c69e8f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c69ed2: mov rcx, r13
    rcx = v2792;

    // 0x140c69ef3: imul rcx, rdx
    rcx = v3733;

    // 0x140c69ef7: mov rax, rsi
    rax = v3659;

    // 0x140c69f04: mov rdi, rax
    rdi = v3745;

    // 0x140c69f07: mov r9, rax
    r9 = v3745;

    // 0x140c69f18: mov rax, rdi
    rax = v3792;

    // 0x140c69f1f: or rax, rsi
    rax = v3757;

    // 0x140c69f22: mov rsi, r9
    rsi = v3766;

    // 0x140c69f54: add rax, r8
    rax = v3874;

    // 0x140c69f57: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2868;

    // 0x140c69f5b: imul rax, rdx
    rax = v3882;

    // 0x140c69f72: mov rbx, r15
    rbx = v3081;

    // 0x140c69f75: mov rdi, r15
    rdi = v3081;

    // 0x140c69fb5: mov rcx, r8
    rcx = v3954;

    // 0x140c69fb8: imul rcx, rdx
    rcx = v4014;

    // 0x140c69fcd: mov rsi, r15
    rsi = v3081;

    // 0x140c69fd0: xor rsi, rax
    rsi = v4039;

    // 0x140c69fd7: mov rcx, rsi
    rcx = v4050;

    // 0x140c69fde: mov rdx, rsi
    rdx = v4050;

    // 0x140c69ff5: mov rdi, r15
    rdi = v3081;

    // 0x140c69ff8: xor rdi, rsi
    rdi = v4086;

    // 0x140c69fff: mov rcx, rdi
    rcx = v4097;

    // 0x140c6a006: mov r8, rdi
    r8 = v4097;

    // 0x140c6a00d: shr r8, cl
    r8 = v4112;

    // 0x140c6a022: mov rax, r13
    rax = v4141;

    // 0x140c6a025: sub rax, r9
    rax = v4143;

    // 0x140c6a052: mov rdi, r15
    rdi = v3081;

    // 0x140c6a055: xor rdi, rsi
    rdi = v4191;

    // 0x140c6a05c: mov rcx, rdi
    rcx = v4202;

    // 0x140c6a063: mov r8, rdi
    r8 = v4202;

    // 0x140c6a0a8: mov rdi, r15
    rdi = v3081;

    // 0x140c6a0ab: xor rdi, rsi
    rdi = v4303;

    // 0x140c6a0b2: mov rcx, rdi
    rcx = v4314;

    // 0x140c6a0b9: mov r8, rdi
    r8 = v4314;

    // 0x140c6a0f4: imul rax, rdx
    rax = v4145;

    // 0x140c6a0f8: mov r8, rdx
    r8 = v4394;

    // 0x140c6a0ff: mov rcx, rdx
    rcx = v4407;

    // 0x140c6a109: sub rcx, r9
    rcx = v4409;

    // 0x140c6a10f: add rax, r9
    rax = v4401;

    // 0x140c6a112: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2904;

    // 0x140c6a12c: mov r11, r13
    r11 = v4141;

    // 0x140c6a136: imul r11, r8
    r11 = v4489;

    // 0x140c6a141: mov r9, rdx
    r9 = v4407;

    // 0x140c6a144: mov rsi, rdx
    rsi = v4407;

    // 0x140c6a162: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3579;

    // 0x140c6a16c: mov rcx, r13
    rcx = v4558;

    // 0x140c6a192: imul rdx, r8
    rdx = v4578;

    // 0x140c6a1aa: mov r12, r13
    r12 = v4558;

    // 0x140c6a1ba: mov rax, rbx
    rax = v3921;

    // 0x140c6a1bd: xor rax, r10
    rax = v4654;

    // 0x140c6a1c4: mov rcx, rax
    rcx = v4665;

    // 0x140c6a1cb: mov rdx, rax
    rdx = v4665;

    // 0x140c6a1f3: mov r10, rbx
    r10 = v3921;

    // 0x140c6a1f6: xor r10, rax
    r10 = v4715;

    // 0x140c6a1fd: mov rcx, r10
    rcx = v4726;

    // 0x140c6a204: mov r12, r10
    r12 = v4726;

    // 0x140c6a222: mov rax, rbx
    rax = v3921;

    // 0x140c6a229: xor rax, r14
    rax = v4773;

    // 0x140c6a230: mov rcx, rax
    rcx = v4795;

    // 0x140c6a237: mov r10, rax
    r10 = v4795;

    // 0x140c6a269: mov r14, qword ptr [rbp - 0x60]
    r14 = v2868;

    // 0x140c6a26d: imul rdi, r14
    rdi = v4616;

    // 0x140c6a273: or rdx, rcx
    rdx = v4826;

    // 0x140c6a283: mov r10, rbx
    r10 = v3921;

    // 0x140c6a286: xor r10, rdx
    r10 = v4890;

    // 0x140c6a28d: mov rcx, r10
    rcx = v4901;

    // 0x140c6a294: mov rbx, r10
    rbx = v4901;

    // 0x140c6a2ca: imul r8, rcx
    r8 = v4696;

    // 0x140c6a2ce: mov r11, rcx
    r11 = v4975;

    // 0x140c6a2ef: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2838;

    // 0x140c6a30c: mov r9, qword ptr [rbp - 0x50]
    r9 = v2796;

    // 0x140c6a313: mov rax, r13
    rax = v4558;

    // 0x140c6a326: mov rax, qword ptr [rbp - 0xe8]
    rax = v3618;

    // 0x140c6a32d: sub rax, rbx
    rax = t6;

    // 0x140c6a330: mov r10, qword ptr [rbp - 0x80]
    r10 = v2982;

    // 0x140c6a334: imul rax, r10
    rax = v5078;

    // 0x140c6a33b: sub rdx, rax
    rdx = t7;

    // 0x140c6a348: add rcx, rdx
    rcx = t8;

    // 0x140c6a34b: mov r8, qword ptr [rbp - 0x88]
    r8 = v4405;

    // 0x140c6a352: imul rsi, r8
    rsi = v5068;

    // 0x140c6a356: add rcx, rsi
    rcx = t9;

    // 0x140c6a37d: imul rsi, r11
    rsi = v5151;

    // 0x140c6a381: sub rdx, rax
    rdx = t10;

    // 0x140c6a384: add rdx, rsi
    rdx = t11;

    // 0x140c6a387: add rax, rbx
    rax = t12;

    // 0x140c6a38a: mov rbx, r14
    rbx = v4868;

    // 0x140c6a38d: imul rcx, r14
    rcx = v5124;

    // 0x140c6a391: add rax, rcx
    rax = t13;

    // 0x140c6a394: sub rdx, rcx
    rdx = t14;

    // 0x140c6a3a1: add rcx, rdx
    rcx = t15;

    // 0x140c6a3a8: mov r13, rdi
    r13 = v5026;

    // 0x140c6a3c3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3704;

    // 0x140c6a3e7: mov r15, r9
    r15 = v5047;

    // 0x140c6a3f5: mov rcx, rsi
    rcx = v5299;

    // 0x140c6a3f8: mov r9, rsi
    r9 = v5299;

    // 0x140c6a40b: imul rsi, r8
    rsi = v5321;

    // 0x140c6a40f: imul rax, r10
    rax = v5278;

    // 0x140c6a453: imul rsi, r11
    rsi = v5390;

    // 0x140c6a45a: imul rcx, rbx
    rcx = v5363;

    // 0x140c6a48b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3579;

    // 0x140c6a4a8: imul rdx, rbx
    rdx = v5495;

    // 0x140c6a4c3: add rdi, rdx
    rdi = v5542;

    // 0x140c6a4d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3921;

    // 0x140c6a4d4: xor rsi, rdx
    rsi = v5562;

    // 0x140c6a4db: mov rcx, rsi
    rcx = v5573;

    // 0x140c6a4e2: mov r8, rsi
    r8 = v5573;

    // 0x140c6a505: mov r14, qword ptr [rbp - 0x40]
    r14 = v3454;

    // 0x140c6a509: mov rdx, r14
    rdx = v5630;

    // 0x140c6a513: mov rcx, rdx
    rcx = v5641;

    // 0x140c6a51a: mov rsi, rdx
    rsi = v5641;

    // 0x140c6a528: mov r11, r8
    r11 = v5670;

    // 0x140c6a543: mov rdi, r14
    rdi = v5630;

    // 0x140c6a54d: mov rcx, rdi
    rcx = v5712;

    // 0x140c6a554: mov rax, rdi
    rax = v5712;

    // 0x140c6a57f: mov r8, r14
    r8 = v5630;

    // 0x140c6a589: mov rcx, r8
    rcx = v5779;

    // 0x140c6a590: mov rsi, r8
    rsi = v5779;

    // 0x140c6a5ae: mov r8, r14
    r8 = v5630;

    // 0x140c6a5b8: mov rcx, r8
    rcx = v5837;

    // 0x140c6a5bf: mov r9, r8
    r9 = v5837;

    // 0x140c6a5fd: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3359;

    // 0x140c6a61d: sub rsi, rdx
    rsi = v5938;

    // 0x140c6a620: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5940;

    // 0x140c6a63a: mov r9, rcx
    r9 = v5967;

    // 0x140c6a64b: mov r8, r14
    r8 = v5630;

    // 0x140c6a655: mov rcx, r8
    rcx = v5998;

    // 0x140c6a658: mov r11, r8
    r11 = v5998;

    // 0x140c6a670: add rsi, rdx
    rsi = v5948;

    // 0x140c6a687: add rdx, rsi
    rdx = v6045;

    // 0x140c6a694: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4958;

    // 0x140c6a69b: mov rdi, r10
    rdi = v6085;

    // 0x140c6a6a5: mov rcx, rdi
    rcx = v6096;

    // 0x140c6a6ac: mov rax, rdi
    rax = v6096;

    // 0x140c6a6c0: mov r9, r10
    r9 = v6085;

    // 0x140c6a6c3: mov r11, r10
    r11 = v6085;

    // 0x140c6a6cd: mov rcx, r9
    rcx = v6138;

    // 0x140c6a6d4: mov r10, r9
    r10 = v6138;

    // 0x140c6a6fc: mov r14, rcx
    r14 = v6198;

    // 0x140c6a710: mov rdi, r11
    rdi = v6129;

    // 0x140c6a713: mov r10, r11
    r10 = v6129;

    // 0x140c6a71d: mov rcx, rdi
    rcx = v6231;

    // 0x140c6a724: mov r9, rdi
    r9 = v6231;

    // 0x140c6a74e: imul rdi, rcx
    rdi = v6282;

    // 0x140c6a77b: mov rcx, r10
    rcx = v6348;

    // 0x140c6a782: mov r11, r10
    r11 = v6348;

    // 0x140c6a7b5: mov r8, rbx
    r8 = v5206;

    // 0x140c6a7c9: mov r14, r8
    r14 = v6454;

    // 0x140c6a7da: mov rax, qword ptr [rbp - 0x48]
    rax = v3921;

    // 0x140c6a7de: mov r9, rax
    r9 = v6476;

    // 0x140c6a7e1: xor r9, r8
    r9 = v6474;

    // 0x140c6a7e8: mov rcx, r9
    rcx = v6487;

    // 0x140c6a7ef: mov r10, r9
    r10 = v6487;

    // 0x140c6a7f6: shr r10, cl
    r10 = v6502;

    // 0x140c6a80b: mov rcx, r10
    rcx = v6527;

    // 0x140c6a824: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2838;

    // 0x140c6a82a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4986;

    // 0x140c6a83a: mov r10, rax
    r10 = v6476;

    // 0x140c6a83d: xor r10, r9
    r10 = v6593;

    // 0x140c6a844: mov rcx, r10
    rcx = v6604;

    // 0x140c6a84b: mov r11, r10
    r11 = v6604;

    // 0x140c6a866: imul r8, r14
    r8 = v6565;

    // 0x140c6a871: mov r9, r11
    r9 = v6644;

    // 0x140c6a892: sub r9, rdx
    r9 = v6694;

    // 0x140c6a8a9: add rcx, rdx
    rcx = v6736;

    // 0x140c6a8bd: mov rbx, rsi
    rbx = v6586;

    // 0x140c6a8c0: add rdx, rdi
    rdx = v6754;

    // 0x140c6a8c7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3540;

    // 0x140c6a8e0: mov rdi, rdx
    rdi = v6795;

    // 0x140c6a8e3: sub rdi, r11
    rdi = t16;

    // 0x140c6a8e6: add rdi, qword ptr [rbp - 0x110]
    rdi = t17;

    // 0x140c6a8ed: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6809;

    // 0x140c6a8f2: sub rdx, rdi
    rdx = t18;

    // 0x140c6a8fe: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5032;

    // 0x140c6a905: mov r9, r8
    r9 = v6846;

    // 0x140c6a917: mov rcx, rdx
    rcx = v6821;

    // 0x140c6a91a: sub rcx, r11
    rcx = t19;

    // 0x140c6a91d: add r9, rcx
    r9 = v6883;

    // 0x140c6a920: add r8, rcx
    r8 = v6883;

    // 0x140c6a931: imul r10, r11
    r10 = t20;

    // 0x140c6a935: add r10, rdx
    r10 = t21;

    // 0x140c6a938: mov rcx, rdx
    rcx = v6821;

    // 0x140c6a93b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5967;

    // 0x140c6a943: sub r9, rcx
    r9 = v6891;

    // 0x140c6a946: mov r12, qword ptr [rbp - 0x40]
    r12 = v6290;

    // 0x140c6a94a: imul r9, r12
    r9 = v6933;

    // 0x140c6a94e: sub r8, rcx
    r8 = v6899;

    // 0x140c6a951: sub r10, rcx
    r10 = v6917;

    // 0x140c6a954: add rcx, r9
    rcx = v6943;

    // 0x140c6a957: sub r8, r9
    r8 = t22;

    // 0x140c6a95a: sub r10, r9
    r10 = t23;

    // 0x140c6a95d: mov r9, r13
    r9 = v6909;

    // 0x140c6a960: add r9, r11
    r9 = v6787;

    // 0x140c6a963: add r9, rdi
    r9 = t24;

    // 0x140c6a966: sub rdx, rcx
    rdx = t25;

    // 0x140c6a969: add r9, rcx
    r9 = t26;

    // 0x140c6a96c: mov rax, qword ptr [rbp - 0x60]
    rax = v6454;

    // 0x140c6a970: imul rdx, rax
    rdx = v7005;

    // 0x140c6a974: sub r8, rdx
    r8 = t27;

    // 0x140c6a977: sub r10, rdx
    r10 = t28;

    // 0x140c6a97a: add r9, rdx
    r9 = t29;

    // 0x140c6a97d: mov rsi, r14
    rsi = v6712;

    // 0x140c6a988: sub r10, r8
    r10 = v7035;

    // 0x140c6a98b: add r9, r8
    r9 = v7043;

    // 0x140c6a98e: mov r13, rbx
    r13 = v6766;

    // 0x140c6a995: add r9, r10
    r9 = v7076;

    // 0x140c6a9a9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3412;

    // 0x140c6a9b1: mov r14, qword ptr [rbp - 0x148]
    r14 = v3408;

    // 0x140c6a9b8: imul rdx, r14
    rdx = t30;

    // 0x140c6a9bc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3479;

    // 0x140c6a9c3: add rdx, rdi
    rdx = t31;

    // 0x140c6a9c6: mov rcx, rdi
    rcx = v7123;

    // 0x140c6a9cd: mov r11, qword ptr [rbp - 0x158]
    r11 = v3508;

    // 0x140c6a9d4: sub r11, rdi
    r11 = v7139;

    // 0x140c6a9d7: mov r8, r11
    r8 = v7141;

    // 0x140c6a9da: imul r8, r12
    r8 = v7149;

    // 0x140c6a9de: lea r9, [rdi + r8]
    r9 = v7151;

    // 0x140c6a9e2: sub rcx, r9
    rcx = t32;

    // 0x140c6a9e5: imul rcx, rax
    rcx = v7157;

    // 0x140c6a9e9: sub r11, r8
    r11 = t33;

    // 0x140c6a9ec: sub r11, rcx
    r11 = t34;

    // 0x140c6a9ef: sub rdx, rdi
    rdx = v7125;

    // 0x140c6a9f2: sub rdx, r8
    rdx = t35;

    // 0x140c6a9f5: mov rax, rbx
    rax = v7113;

    // 0x140c6a9f8: add rax, r14
    rax = v7117;

    // 0x140c6a9fb: add rax, qword ptr [rbp - 0x160]
    rax = t36;

    // 0x140c6aa02: add rax, r9
    rax = t37;

    // 0x140c6aa09: sub rdx, r11
    rdx = v7193;

    // 0x140c6aa0c: sub rdx, rcx
    rdx = t38;

    // 0x140c6aa0f: add rax, rcx
    rax = t39;

    // 0x140c6aa12: add rax, r11
    rax = v7247;

    // 0x140c6aa19: add rax, rdx
    rax = v7255;

    // 0x140c6aa20: mov rax, qword ptr [rbp - 0x48]
    rax = v3921;

    // 0x140c6aa24: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3553;

    // 0x140c6aa2b: sub r9, rax
    r9 = v7288;

    // 0x140c6aa32: mov cl, byte ptr [rbp - 0xc8]
    rcx = t40;

    // 0x140c6aa38: or cl, dil
    rcx = t41;

    // 0x140c6aa45: or rcx, r13
    rcx = v7313;

    // 0x140c6aa4c: imul rcx, r9
    rcx = v7290;

    // 0x140c6aa50: mov rsi, rcx
    rsi = v7338;

    // 0x140c6aa58: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3678;

    // 0x140c6aa5f: mov rdx, r9
    rdx = v7353;

    // 0x140c6aa62: or rdx, rcx
    rdx = v7346;

    // 0x140c6aa65: mov r11, rdx
    r11 = v7357;

    // 0x140c6aa68: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4269;

    // 0x140c6aa6f: or rcx, qword ptr [rbp - 0x140]
    rcx = v4169;

    // 0x140c6aa7d: add rsi, rax
    rsi = v7342;

    // 0x140c6aa8d: or rcx, qword ptr [rbp - 0x130]
    rcx = v4363;

    // 0x140c6aa9b: mov rax, qword ptr [rbp - 0x120]
    rax = v6397;

    // 0x140c6aab6: mov rdx, rax
    rdx = v7455;

    // 0x140c6aaf7: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140c6ab03: add rdx, rax
    rdx = v7550;

    // 0x140c6ab0d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5032;

    // 0x140c6ab16: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3566;

    // 0x140c6ab1d: or eax, ecx
    rax = t42;

    // 0x140c6ab1f: lea esi, [rdx + rcx]
    rsi = t43;

    // 0x140c6ab22: mov r9, rdx
    r9 = v7579;

    // 0x140c6ab25: mov rdi, rcx
    rdi = v7583;

    // 0x140c6ab28: mov ecx, esi
    rcx = t43;

    // 0x140c6ab2a: sub esi, eax
    rsi = t44;

    // 0x140c6ab3e: mov r13, qword ptr [rbp - 0x170]
    r13 = v3592;

    // 0x140c6ab45: sub r13, rax
    r13 = t45;

    // 0x140c6ab52: add r13, rax
    r13 = t46;

    // 0x140c6ab55: mov r15, qword ptr [rbp - 0x10]
    r15 = v5967;

    // 0x140c6ab59: or r15, r11
    r15 = v7364;

    // 0x140c6ab60: mov edx, edi
    rdx = t47;

    // 0x140c6ab67: and edx, eax
    rdx = t48;

    // 0x140c6ab69: and ecx, eax
    rcx = t49;

    // 0x140c6ab6b: and esi, eax
    rsi = t50;

    // 0x140c6ab73: mov r8, r9
    r8 = v7596;

    // 0x140c6ab76: mov rax, r9
    rax = v7596;

    // 0x140c6ab7d: mov r12, rdi
    r12 = v7598;

    // 0x140c6ab80: mov r14, rdi
    r14 = v7598;

    // 0x140c6ab83: shr r12, 0x16
    r12 = t51;

    // 0x140c6ab87: mov r9d, r12d
    r9 = t52;

    // 0x140c6ab8a: and r9d, r10d
    r9 = t53;

    // 0x140c6ab8d: lea r11d, [r8 + r12]
    r11 = t54;

    // 0x140c6ab91: or r12d, r8d
    r12 = t55;

    // 0x140c6ab98: seta dil
    rdi = t56;

    // 0x140c6aba0: seta bl
    rbx = t57;

    // 0x140c6aba3: add r11d, edi
    r11 = t58;

    // 0x140c6aba6: mov ecx, r11d
    rcx = t58;

    // 0x140c6aba9: and ecx, r10d
    rcx = t59;

    // 0x140c6abac: sub r11d, r12d
    r11 = t60;

    // 0x140c6abaf: sub r11d, ebx
    r11 = t61;

    // 0x140c6abb2: and r10d, r11d
    r10 = t62;

    // 0x140c6abb5: shl r11, 0x16
    r11 = t63;

    // 0x140c6abb9: or rsi, r11
    rsi = t64;

    // 0x140c6abbc: mov rdx, r14
    rdx = v7708;

    // 0x140c6abbf: shr rdx, 0x2c
    rdx = t65;

    // 0x140c6abc3: mov r11, rax
    r11 = v7697;

    // 0x140c6abcd: or r14d, edx
    r14 = t66;

    // 0x140c6abd5: seta al
    rax = t67;

    // 0x140c6abd8: add r8d, edi
    r8 = t68;

    // 0x140c6abe5: sete r9b
    r9 = t69;

    // 0x140c6abe9: and r9d, edi
    r9 = t70;

    // 0x140c6abec: or r9d, eax
    r9 = t71;

    // 0x140c6abf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x140c6abf8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6768;

    // 0x140c6abff: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7090;

    // 0x140c6ac0a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7267;

    // 0x140c6ac12: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7382;

    // 0x140c6ac1d: seta al
    rax = t72;

    // 0x140c6ac20: add r12d, ebx
    r12 = t73;

    // 0x140c6ac23: neg r12d
    r12 = t74;

    // 0x140c6ac2f: sete cl
    rcx = t75;

    // 0x140c6ac32: and ecx, ebx
    rcx = t76;

    // 0x140c6ac34: or ecx, eax
    rcx = t77;

    // 0x140c6ac36: add ecx, r14d
    rcx = t78;

    // 0x140c6ac39: add r11d, edx
    r11 = t79;

    // 0x140c6ac3c: add r11d, r9d
    r11 = t80;

    // 0x140c6ac3f: sub r11d, ecx
    r11 = t81;

    // 0x140c6ac4c: and rsi, rax
    rsi = t82;

    // 0x140c6ac4f: shl r11, 0x2c
    r11 = t83;

    // 0x140c6ac53: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7613;

    // 0x140c6ac57: add rcx, r15
    rcx = v8091;

    // 0x140c6ac6b: add rsi, r12
    rsi = t84;

    // 0x140c6ac6e: add rsi, r11
    rsi = t85;

    // 0x140c6ac71: mov r14, qword ptr [rbp - 0x40]
    r14 = v6290;

    // 0x140c6ac75: imul rsi, r14
    rsi = v8130;

    // 0x140c6ac79: add r15, rsi
    r15 = v8140;

    // 0x140c6ac7c: sub r13, r15
    r13 = t86;

    // 0x140c6ac7f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5032;

    // 0x140c6ac86: mov rcx, r10
    rcx = v8160;

    // 0x140c6ac89: mov r9, qword ptr [rbp - 0x100]
    r9 = v3566;

    // 0x140c6ac90: or rcx, r9
    rcx = t87;

    // 0x140c6ac93: lea rax, [r10 + r9]
    rax = t88;

    // 0x140c6ac97: mov rdx, rax
    rdx = v8173;

    // 0x140c6ac9a: sub rax, rcx
    rax = t89;

    // 0x140c6ac9d: mov r11, qword ptr [rbp - 0x60]
    r11 = v6454;

    // 0x140c6aca1: mov rcx, r11
    rcx = v8185;

    // 0x140c6aca4: imul rcx, r13
    rcx = v8152;

    // 0x140c6acb2: mov r8, r9
    r8 = v8164;

    // 0x140c6acb5: and r8, rdi
    r8 = t90;

    // 0x140c6acb8: and rdx, rdi
    rdx = t91;

    // 0x140c6acbb: shr r9, 0x24
    r9 = t92;

    // 0x140c6acc6: or ebx, r9d
    rbx = t93;

    // 0x140c6accc: adc r10d, r9d
    r10 = t94;

    // 0x140c6accf: and rax, rdi
    rax = t95;

    // 0x140c6acd5: sbb r10d, ebx
    r10 = t96;

    // 0x140c6acd8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7560;

    // 0x140c6acdf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x140c6acea: add rax, r12
    rax = t97;

    // 0x140c6aced: shl r10, 0x24
    r10 = t98;

    // 0x140c6acf1: add rax, r10
    rax = t99;

    // 0x140c6acf4: sub rax, rcx
    rax = t100;

    // 0x140c6acf7: sub rax, rsi
    rax = t101;

    // 0x140c6acfa: add rsi, qword ptr [rbp - 0x38]
    rsi = t102;

    // 0x140c6acfe: sub r13, rcx
    r13 = t103;

    // 0x140c6ad01: add rsi, rcx
    rsi = t104;

    // 0x140c6ad04: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6712;

    // 0x140c6ad0c: sub r13, rax
    r13 = v8338;

    // 0x140c6ad0f: add rsi, rax
    rsi = v8346;

    // 0x140c6ad1c: add rax, rsi
    rax = t105;

    // 0x140c6ad1f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7084;

    // 0x140c6ad27: add rax, r13
    rax = v8378;

    // 0x140c6ad2a: mov rsi, rdi
    rsi = v8278;

    // 0x140c6ad34: mov rax, qword ptr [rbp - 0x10]
    rax = v5967;

    // 0x140c6ad38: or rax, r14
    rax = v8138;

    // 0x140c6ad3b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7364;

    // 0x140c6ad42: or r8, rdx
    r8 = v8354;

    // 0x140c6ad45: or r8, rcx
    r8 = v8386;

    // 0x140c6ad48: or r8, rax
    r8 = v8415;

    // 0x140c6ad4b: mov rdi, rax
    rdi = v8415;

    // 0x140c6ad55: mov r13, r11
    r13 = v8185;

    // 0x140c6ad58: imul r8, qword ptr [rbp - 0x180]
    r8 = v3954;

    // 0x140c6ad6e: mov r9, qword ptr [rbp - 0x190]
    r9 = v3328;

    // 0x140c6ad79: or r9, qword ptr [rbp - 0x198]
    r9 = v8492;

    // 0x140c6ad91: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3605;

    // 0x140c6ad98: mov rax, rcx
    rax = v8515;

    // 0x140c6ad9b: imul rax, rsi
    rax = t106;

    // 0x140c6ada2: imul r9, rcx
    r9 = v8515;

    // 0x140c6ada6: mov r12, rcx
    r12 = v8515;

    // 0x140c6adac: imul rsi, r9
    rsi = t107;

    // 0x140c6adba: imul r9, rdi
    r9 = t108;

    // 0x140c6adbe: add r9, rax
    r9 = t109;

    // 0x140c6adcb: mov r15, qword ptr [rbp - 0x48]
    r15 = v3921;

    // 0x140c6adcf: mov r8, r15
    r8 = v8563;

    // 0x140c6add2: xor r8, rax
    r8 = v8561;

    // 0x140c6add9: mov rcx, r8
    rcx = v8574;

    // 0x140c6ade0: mov r11, r8
    r11 = v8574;

    // 0x140c6adf4: mov r14, r15
    r14 = v8563;

    // 0x140c6adf7: xor r14, rbx
    r14 = v8603;

    // 0x140c6adfe: mov rcx, r14
    rcx = v8614;

    // 0x140c6ae05: mov r10, r14
    r10 = v8614;

    // 0x140c6ae4c: imul rax, r12
    rax = t110;

    // 0x140c6ae50: imul r12, rdi
    r12 = t111;

    // 0x140c6ae54: add rax, rsi
    rax = t112;

    // 0x140c6ae57: add r11, rax
    r11 = v8707;

    // 0x140c6ae5a: imul r11, r13
    r11 = v8715;

    // 0x140c6ae5e: sub rsi, r11
    rsi = t113;

    // 0x140c6ae61: add rsi, r12
    rsi = t114;

    // 0x140c6ae6e: mov r8, r15
    r8 = v8563;

    // 0x140c6ae71: xor r8, rdi
    r8 = v8743;

    // 0x140c6ae78: mov rcx, r8
    rcx = v8754;

    // 0x140c6ae7f: mov rbx, r8
    rbx = v8754;

    // 0x140c6ae9a: mov r8, r15
    r8 = v8563;

    // 0x140c6ae9d: xor r8, rdi
    r8 = v8794;

    // 0x140c6aea4: mov rcx, r8
    rcx = v8805;

    // 0x140c6aea7: mov r14, r8
    r14 = v8805;

    // 0x140c6aeda: add rcx, rax
    rcx = t115;

    // 0x140c6aee2: sub rcx, rsi
    rcx = v8867;

    // 0x140c6aee5: sub rcx, r11
    rcx = t116;

    // 0x140c6aef2: add rax, rcx
    rax = t117;

    // 0x140c6aef5: add r11, r9
    r11 = t118;

    // 0x140c6aef8: add r11, rsi
    r11 = v8905;

    // 0x140c6af00: add r11, rax
    r11 = v8913;

    // 0x140c6af03: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x140c6af29: mov rax, qword ptr [rbp - 0xe8]
    rax = v3618;

    // 0x140c6af30: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4958;

    // 0x140c6af37: sub rdx, rax
    rdx = t119;

    // 0x140c6af3a: mov r8, qword ptr [rbp - 0x40]
    r8 = v6290;

    // 0x140c6af3e: imul rdx, r8
    rdx = v8965;

    // 0x140c6af42: sub rcx, rax
    rcx = t120;

    // 0x140c6af45: sub rcx, rdx
    rcx = t121;

    // 0x140c6af52: add rbx, rcx
    rbx = t122;

    // 0x140c6af55: imul rbx, r13
    rbx = v8997;

    // 0x140c6af59: add rbx, rdx
    rbx = t123;

    // 0x140c6af77: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3359;

    // 0x140c6af7e: mov r9, rdx
    r9 = v9036;

    // 0x140c6af81: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3644;

    // 0x140c6af9a: mov rax, r11
    rax = v9048;

    // 0x140c6af9d: sub rax, rcx
    rax = t124;

    // 0x140c6afa0: add rsi, rax
    rsi = t125;

    // 0x140c6afa3: imul rsi, qword ptr [rbp - 0x28]
    rsi = v9062;

    // 0x140c6afac: sub r11, rsi
    r11 = t126;

    // 0x140c6afaf: mov r14, r11
    r14 = v9085;

    // 0x140c6afb2: sub r14, rcx
    r14 = t127;

    // 0x140c6afb5: add r14, qword ptr [rbp - 0x168]
    r14 = t128;

    // 0x140c6afbc: mov rax, qword ptr [rbp - 0x10]
    rax = v5967;

    // 0x140c6afd2: imul r10, rcx
    r10 = t129;

    // 0x140c6afd6: add r10, r11
    r10 = t130;

    // 0x140c6afd9: sub r14, rax
    r14 = v9103;

    // 0x140c6afdc: imul r8, r14
    r8 = v9135;

    // 0x140c6afe0: lea rcx, [rax + r8]
    rcx = v9143;

    // 0x140c6afe8: mov rsi, rax
    rsi = v9113;

    // 0x140c6afeb: sub r11, rcx
    r11 = t131;

    // 0x140c6afee: imul r11, r13
    r11 = v9162;

    // 0x140c6aff6: sub r14, r8
    r14 = t132;

    // 0x140c6aff9: sub r14, r11
    r14 = t133;

    // 0x140c6affc: sub r10, rsi
    r10 = v9127;

    // 0x140c6afff: sub r10, r8
    r10 = t134;

    // 0x140c6b013: mov rax, rdx
    rax = v9036;

    // 0x140c6b01a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6527;

    // 0x140c6b021: sub rdx, r15
    rdx = v9233;

    // 0x140c6b031: imul r12, r13
    r12 = v9245;

    // 0x140c6b035: mov rcx, r13
    rcx = v8465;

    // 0x140c6b038: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6644;

    // 0x140c6b03f: sub rdx, r15
    rdx = v9259;

    // 0x140c6b06a: add r11, r13
    r11 = v9293;

    // 0x140c6b06d: imul r11, qword ptr [rbp - 0x28]
    r11 = v9295;

    // 0x140c6b082: imul r8, qword ptr [rbp - 0x58]
    r8 = v9317;

    // 0x140c6b097: imul rdi, rcx
    rdi = v9339;

    // 0x140c6b09b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6712;

    // 0x140c6b0a3: sub r10, r14
    r10 = v9209;

    // 0x140c6b0a6: sub r10, qword ptr [rbp - 0x10]
    r10 = t135;

    // 0x140c6b0aa: mov rax, qword ptr [rbp - 0x20]
    rax = v7084;

    // 0x140c6b0ce: sub r13, rsi
    r13 = v9394;

    // 0x140c6b0e2: or rax, rcx
    rax = v9351;

    // 0x140c6b0e5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3618;

    // 0x140c6b0ec: add rcx, rbx
    rcx = t136;

    // 0x140c6b0ef: neg rbx
    rbx = t137;

    // 0x140c6b0f6: add rbx, rcx
    rbx = v9447;

    // 0x140c6b0f9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x140c6b104: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7455;

    // 0x140c6b10e: or rbx, rax
    rbx = v9438;

    // 0x140c6b111: mov rax, qword ptr [rbp - 0x110]
    rax = v3631;

    // 0x140c6b118: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3766;

    // 0x140c6b11f: sub rax, rcx
    rax = v9504;

    // 0x140c6b126: add rbx, rcx
    rbx = v9506;

    // 0x140c6b130: add r9, qword ptr [rbp - 0x108]
    r9 = v3644;

    // 0x140c6b137: add r9, qword ptr [rbp - 0x48]
    r9 = t138;

    // 0x140c6b13b: add r9, qword ptr [rbp - 0x50]
    r9 = t139;

    // 0x140c6b13f: add r9, qword ptr [rbp - 0x10]
    r9 = t140;

    // 0x140c6b143: add r9, r14
    r9 = v9563;

    // 0x140c6b146: add r9, r10
    r9 = v9571;

    // 0x140c6b150: add r15, qword ptr [rbp - 0x118]
    r15 = v3527;

    // 0x140c6b167: add rax, qword ptr [rbp - 0x28]
    rax = v9616;

    // 0x140c6b172: mov rax, qword ptr [rbp - 0xd8]
    rax = v3359;

    // 0x140c6b187: add rax, qword ptr [rbp - 0xe0]
    rax = v3579;

    // 0x140c6b197: add rax, rsi
    rax = v9675;

    // 0x140c6b19a: add rax, r13
    rax = v9683;

    // 0x140c6b1ae: mov r12, rdx
    r12 = v9475;

    // 0x140c6b1b8: pop rbp
    rbp = v2057;

    // 0x141082d81: mov rbp, rsp
    rbp = v9732;

    // 0x141082d8b: mov rax, qword ptr [r12 + 0xa8]
    rax = v8276;

    // 0x141082d93: mov r9, qword ptr [r12 + 0x198]
    r9 = v9624;

    // 0x141082dc3: mov r13, qword ptr [r12 + 0xf0]
    r13 = v8471;

    // 0x141082df2: imul rdx, rsi
    rdx = v9833;

    // 0x141082e13: mov r8, rdi
    r8 = v9881;

    // 0x141082e27: mov r10, r9
    r10 = v9756;

    // 0x141082e41: mov rdi, rax
    rdi = v9936;

    // 0x141082e4d: mov rbx, r13
    rbx = v9802;

    // 0x141082e5a: mov rdx, r9
    rdx = v9968;

    // 0x141082e6f: mov rcx, r14
    rcx = v9995;

    // 0x141082e81: add rcx, rax
    rcx = v10008;

    // 0x141082e84: mov r11, rcx
    r11 = v10023;

    // 0x141082e87: add rcx, rdx
    rcx = v9974;

    // 0x141082ede: mov r8, rdx
    r8 = v10085;

    // 0x141082f5b: mov rax, qword ptr [rbp - 0x40]
    rax = v9802;

    // 0x141082f6f: mov r9, rdx
    r9 = v10085;

    // 0x141082fbc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9717;

    // 0x141082fc0: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x141082ff7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10058;

    // 0x141082ffe: mov rax, rdx
    rax = v10603;

    // 0x14108301e: mov rdx, qword ptr [rbx + 8]
    rdx = v7948;

    // 0x141083027: add rax, rcx
    rax = v10653;

    // 0x14108303b: mov rdi, rdx
    rdi = v10661;

    // 0x14108303e: mov r10, rdx
    r10 = v10661;

    // 0x141083041: xor rdi, rax
    rdi = t141;

    // 0x141083044: imul rdi, rax
    rdi = t142;

    // 0x141083048: mov rcx, rdi
    rcx = v10699;

    // 0x14108304b: shr rcx, 0x3c
    rcx = t143;

    // 0x14108304f: mov rsi, rdi
    rsi = v10699;

    // 0x141083052: shr rsi, 0x20
    rsi = t144;

    // 0x141083056: shr rsi, cl
    rsi = t145;

    // 0x141083063: mov r9, rdx
    r9 = v10661;

    // 0x141083066: xor r9, r8
    r9 = t146;

    // 0x141083069: imul r9, r8
    r9 = t147;

    // 0x14108306d: mov rcx, r9
    rcx = v10739;

    // 0x141083070: shr rcx, 0x3c
    rcx = t148;

    // 0x141083074: mov rdx, r9
    rdx = v10739;

    // 0x141083077: shr rdx, 0x20
    rdx = t149;

    // 0x14108307b: shr rdx, cl
    rdx = t150;

    // 0x14108307e: xor rsi, rdi
    rsi = t151;

    // 0x141083081: imul rsi, rax
    rsi = t152;

    // 0x141083085: xor rdx, r9
    rdx = t153;

    // 0x141083088: imul rdx, r8
    rdx = t154;

    // 0x14108308c: xor rsi, rdx
    rsi = t155;

    // 0x141083099: add rax, rsi
    rax = t156;

    // 0x1410830a6: mov rdi, r10
    rdi = v10690;

    // 0x1410830a9: xor rdi, rsi
    rdi = t157;

    // 0x1410830ac: imul rdi, rsi
    rdi = t158;

    // 0x1410830b0: mov rcx, rdi
    rcx = v10818;

    // 0x1410830b3: shr rcx, 0x3c
    rcx = t159;

    // 0x1410830b7: mov r8, rdi
    r8 = v10818;

    // 0x1410830ba: shr r8, 0x20
    r8 = t160;

    // 0x1410830be: shr r8, cl
    r8 = t161;

    // 0x1410830c1: xor r8, rdi
    r8 = t162;

    // 0x1410830c4: imul r8, rsi
    r8 = t163;

    // 0x1410830c8: xor r8, rdx
    r8 = t164;

    // 0x1410830d5: xor rsi, r8
    rsi = t165;

    // 0x1410830e2: mov r8, r10
    r8 = v10690;

    // 0x1410830ec: xor r8, rdi
    r8 = t166;

    // 0x1410830ef: imul r8, rdi
    r8 = t167;

    // 0x1410830f3: mov rcx, r8
    rcx = v10896;

    // 0x1410830f6: shr rcx, 0x3c
    rcx = t168;

    // 0x1410830fa: mov r9, r8
    r9 = v10896;

    // 0x1410830fd: shr r9, 0x20
    r9 = t169;

    // 0x141083101: shr r9, cl
    r9 = t170;

    // 0x141083104: xor r9, r8
    r9 = t171;

    // 0x141083107: imul r9, rdi
    r9 = t172;

    // 0x14108310b: xor r9, rdx
    r9 = t173;

    // 0x141083118: xor rcx, r9
    rcx = t174;

    // 0x14108311d: or rcx, rsi
    rcx = t175;

    // 0x141083120: sete dil
    rdi = t176;

    // 0x14108312e: mov r8, r10
    r8 = v10690;

    // 0x141083131: xor r8, rsi
    r8 = t177;

    // 0x141083134: imul r8, rsi
    r8 = t178;

    // 0x141083138: mov rcx, r8
    rcx = v10979;

    // 0x14108313b: shr rcx, 0x3c
    rcx = t179;

    // 0x14108313f: mov r9, r8
    r9 = v10979;

    // 0x141083142: shr r9, 0x20
    r9 = t180;

    // 0x141083146: shr r9, cl
    r9 = t181;

    // 0x141083149: xor r9, r8
    r9 = t182;

    // 0x14108314c: imul r9, rsi
    r9 = t183;

    // 0x141083150: xor r9, rdx
    r9 = t184;

    // 0x141083162: sete sil
    rsi = t185;

    // 0x141083166: mov rcx, qword ptr [rbx + 0x100]
    rcx = v9467;

    // 0x14108317e: imul r8, rcx
    r8 = t186;

    // 0x14108318c: mov r9, r8
    r9 = v11060;

    // 0x14108318f: mov r10, r8
    r10 = v11060;

    // 0x141083192: xor r9, rdx
    r9 = t187;

    // 0x141083195: imul r9, rdx
    r9 = t188;

    // 0x141083199: mov rcx, r9
    rcx = v11077;

    // 0x14108319c: shr rcx, 0x3c
    rcx = t189;

    // 0x1410831a0: mov r8, r9
    r8 = v11077;

    // 0x1410831a3: shr r8, 0x20
    r8 = t190;

    // 0x1410831a7: shr r8, cl
    r8 = t191;

    // 0x1410831aa: and esi, edi
    rsi = t192;

    // 0x1410831ac: imul rsi, rax
    rsi = t193;

    // 0x1410831b0: xor r8, r9
    r8 = t194;

    // 0x1410831b3: imul r8, rdx
    r8 = t195;

    // 0x1410831c1: mov rdi, r10
    rdi = v11068;

    // 0x1410831c4: mov r11, r10
    r11 = v11068;

    // 0x1410831c7: xor rdi, rax
    rdi = t196;

    // 0x1410831ca: imul rdi, rax
    rdi = t197;

    // 0x1410831ce: mov rcx, rdi
    rcx = v11142;

    // 0x1410831d1: shr rcx, 0x3c
    rcx = t198;

    // 0x1410831d5: mov rdx, rdi
    rdx = v11142;

    // 0x1410831d8: shr rdx, 0x20
    rdx = t199;

    // 0x1410831dc: shr rdx, cl
    rdx = t200;

    // 0x1410831df: xor rdx, rdi
    rdx = t201;

    // 0x1410831e2: imul rdx, rax
    rdx = t202;

    // 0x1410831e6: xor r8, rdx
    r8 = t203;

    // 0x1410831f7: xor r10, r9
    r10 = t204;

    // 0x1410831fa: imul r10, r9
    r10 = t205;

    // 0x1410831fe: mov rcx, r10
    rcx = v11209;

    // 0x141083201: shr rcx, 0x3c
    rcx = t206;

    // 0x141083205: mov rax, r10
    rax = v11209;

    // 0x141083208: shr rax, 0x20
    rax = t207;

    // 0x14108320c: shr rax, cl
    rax = t208;

    // 0x141083219: xor rdi, r8
    rdi = t209;

    // 0x14108321c: xor rax, r10
    rax = t210;

    // 0x14108321f: imul rax, r9
    rax = t211;

    // 0x141083223: xor rax, rdx
    rax = t212;

    // 0x141083230: mov r10, r11
    r10 = v11133;

    // 0x141083233: xor r10, r8
    r10 = t213;

    // 0x141083236: imul r10, r8
    r10 = t214;

    // 0x14108323a: mov rcx, r10
    rcx = v11276;

    // 0x14108323d: shr rcx, 0x3c
    rcx = t215;

    // 0x141083241: mov r11, r10
    r11 = v11276;

    // 0x141083244: shr r11, 0x20
    r11 = t216;

    // 0x141083248: shr r11, cl
    r11 = t217;

    // 0x141083255: xor r9, rax
    r9 = t218;

    // 0x141083258: xor r11, r10
    r11 = t219;

    // 0x14108325b: imul r11, r8
    r11 = t220;

    // 0x14108325f: mov rcx, qword ptr [rbx]
    rcx = v7935;

    // 0x141083262: add rcx, rsi
    rcx = t221;

    // 0x141083269: xor r11, rdx
    r11 = t222;

    // 0x141083278: xor r8, r11
    r8 = t223;

    // 0x14108327b: sete cl
    rcx = t224;

    // 0x14108327e: mov r13, rcx
    r13 = v11369;

    // 0x141083281: mov rcx, qword ptr [rbx + 0x50]
    rcx = v7974;

    // 0x141083285: mov r12, rbx
    r12 = v10546;

    // 0x141083292: mov r10, rcx
    r10 = v11373;

    // 0x141083295: mov r14, rcx
    r14 = v11373;

    // 0x141083298: xor r10, rax
    r10 = t225;

    // 0x14108329b: imul r10, rax
    r10 = t226;

    // 0x14108329f: mov rcx, r10
    rcx = v11390;

    // 0x1410832a2: shr rcx, 0x3c
    rcx = t227;

    // 0x1410832a6: mov r11, r10
    r11 = v11390;

    // 0x1410832a9: shr r11, 0x20
    r11 = t228;

    // 0x1410832ad: shr r11, cl
    r11 = t229;

    // 0x1410832b0: xor r11, r10
    r11 = t230;

    // 0x1410832b3: imul r11, rax
    r11 = t231;

    // 0x1410832c1: mov rbx, r14
    rbx = v11381;

    // 0x1410832c4: mov r15, r14
    r15 = v11381;

    // 0x1410832c7: xor rbx, r10
    rbx = t232;

    // 0x1410832ca: imul rbx, r10
    rbx = t233;

    // 0x1410832ce: mov rcx, rbx
    rcx = v11443;

    // 0x1410832d1: shr rcx, 0x3c
    rcx = t234;

    // 0x1410832d5: mov rax, rbx
    rax = v11443;

    // 0x1410832d8: shr rax, 0x20
    rax = t235;

    // 0x1410832dc: shr rax, cl
    rax = t236;

    // 0x1410832df: xor rax, rbx
    rax = t237;

    // 0x1410832e2: imul rax, r10
    rax = t238;

    // 0x1410832e6: xor r11, rax
    r11 = t239;

    // 0x1410832f3: xor r10, r11
    r10 = t240;

    // 0x141083304: xor r14, rbx
    r14 = t241;

    // 0x141083307: imul r14, rbx
    r14 = t242;

    // 0x14108330b: mov rcx, r14
    rcx = v11519;

    // 0x14108330e: shr rcx, 0x3c
    rcx = t243;

    // 0x141083312: mov r11, r14
    r11 = v11519;

    // 0x141083315: shr r11, 0x20
    r11 = t244;

    // 0x141083319: shr r11, cl
    r11 = t245;

    // 0x14108331c: xor r11, r14
    r11 = t246;

    // 0x14108331f: imul r11, rbx
    r11 = t247;

    // 0x141083323: xor r11, rax
    r11 = t248;

    // 0x141083330: mov r14, r15
    r14 = v11434;

    // 0x141083333: xor r14, rbx
    r14 = t249;

    // 0x141083336: imul r14, rbx
    r14 = t250;

    // 0x14108333a: mov rcx, r14
    rcx = v11577;

    // 0x14108333d: shr rcx, 0x3c
    rcx = t251;

    // 0x141083341: mov r15, r14
    r15 = v11577;

    // 0x141083344: shr r15, 0x20
    r15 = t252;

    // 0x141083348: shr r15, cl
    r15 = t253;

    // 0x141083355: xor rcx, r11
    rcx = t254;

    // 0x141083358: or rcx, r10
    rcx = t255;

    // 0x14108335b: xor r15, r14
    r15 = t256;

    // 0x14108335e: imul r15, rbx
    r15 = t257;

    // 0x141083362: xor r15, rax
    r15 = t258;

    // 0x14108336f: xor r10, r15
    r10 = t259;

    // 0x141083372: mov r14, qword ptr [rbp - 0x10]
    r14 = v9881;

    // 0x141083379: mov r11, qword ptr [rbp - 0x38]
    r11 = v9756;

    // 0x141083380: or r10, rcx
    r10 = t260;

    // 0x141083388: sete cl
    rcx = t261;

    // 0x14108338e: mov r10, rcx
    r10 = v11673;

    // 0x141083391: or r9, rdi
    r9 = t262;

    // 0x141083397: mov r15, r11
    r15 = v11653;

    // 0x14108339f: mov rbx, r10
    rbx = v11680;

    // 0x1410833a2: mov r11, r10
    r11 = v11680;

    // 0x1410833a9: or rbx, rdi
    rbx = v11695;

    // 0x1410833ac: mov r10, rbx
    r10 = v11712;

    // 0x1410833b3: mov r14, rdi
    r14 = v11695;

    // 0x1410833c1: or r8, r9
    r8 = t263;

    // 0x1410833c4: setne bl
    rbx = t264;

    // 0x1410833c7: or bl, dil
    rbx = t264;

    // 0x1410833ca: and bl, cl
    rbx = t265;

    // 0x1410833cc: movzx edi, bl
    rdi = t266;

    // 0x1410833cf: or rdi, r10
    rdi = v11779;

    // 0x1410833e0: imul rcx, rdi
    rcx = t267;

    // 0x1410833ee: add rdi, rcx
    rdi = t268;

    // 0x1410833f1: imul rdi, qword ptr [r12 + 0xf8]
    rdi = t269;

    // 0x141083401: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9789;

    // 0x141083411: sub rbx, rsi
    rbx = t270;

    // 0x141083414: add rbx, 0x79ca6
    rbx = t271;

    // 0x14108341b: imul rbx, rcx
    rbx = v11851;

    // 0x14108341f: mov r15, rcx
    r15 = v11834;

    // 0x141083429: sete cl
    rcx = t272;

    // 0x14108342c: and dil, cl
    rdi = t273;

    // 0x14108342f: movzx edi, dil
    rdi = t274;

    // 0x14108343d: mov r12, qword ptr [rbp - 0x68]
    r12 = v11068;

    // 0x141083441: mov r9, r12
    r9 = v11898;

    // 0x141083444: xor r9, r8
    r9 = t275;

    // 0x141083447: imul r9, r8
    r9 = t276;

    // 0x14108344b: mov rcx, r9
    rcx = v11909;

    // 0x14108344e: shr rcx, 0x3c
    rcx = t277;

    // 0x141083452: mov r10, r9
    r10 = v11909;

    // 0x141083455: shr r10, 0x20
    r10 = t278;

    // 0x141083459: shr r10, cl
    r10 = t279;

    // 0x14108345c: and r13d, edi
    r13 = t280;

    // 0x14108345f: xor r10, r9
    r10 = t281;

    // 0x141083462: imul r10, r8
    r10 = t282;

    // 0x141083466: xor r10, rdx
    r10 = t283;

    // 0x141083469: add rsi, rbx
    rsi = t284;

    // 0x14108346c: sub r10, rsi
    r10 = t285;

    // 0x141083479: add rdx, r10
    rdx = t286;

    // 0x14108347c: imul rdx, r13
    rdx = t287;

    // 0x14108348e: sub rdi, rsi
    rdi = t288;

    // 0x141083491: sub rdi, rdx
    rdi = t289;

    // 0x14108349e: mov r9, qword ptr [rbp - 8]
    r9 = v11381;

    // 0x1410834a2: xor r9, r8
    r9 = t290;

    // 0x1410834a5: imul r9, r8
    r9 = t291;

    // 0x1410834a9: mov rcx, r9
    rcx = v12034;

    // 0x1410834ac: shr rcx, 0x3c
    rcx = t292;

    // 0x1410834b0: mov r10, r9
    r10 = v12034;

    // 0x1410834b3: shr r10, 0x20
    r10 = t293;

    // 0x1410834b7: shr r10, cl
    r10 = t294;

    // 0x1410834ba: xor r10, r9
    r10 = t295;

    // 0x1410834bd: imul r10, r8
    r10 = t296;

    // 0x1410834c1: xor r10, rax
    r10 = t297;

    // 0x1410834c4: sub r10, rsi
    r10 = t298;

    // 0x1410834cb: sub r10, rdx
    r10 = t299;

    // 0x1410834ce: sub r10, rdi
    r10 = v12093;

    // 0x1410834db: add rax, r10
    rax = t300;

    // 0x1410834de: add rbx, qword ptr [rbp - 0x18]
    rbx = t301;

    // 0x1410834e2: add rbx, rdx
    rbx = t302;

    // 0x1410834e5: add rbx, rdi
    rbx = v12127;

    // 0x1410834f2: add rcx, rbx
    rcx = t303;

    // 0x1410834f9: add rcx, rax
    rcx = v12145;

    // 0x141083500: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9717;

    // 0x141083504: mov r8, qword ptr [rdi + 0x150]
    r8 = v2403;

    // 0x14108350b: mov eax, r12d
    rax = t304;

    // 0x14108350e: and eax, r8d
    rax = t305;

    // 0x141083511: add eax, eax
    rax = t306;

    // 0x141083513: lea r11d, [r12 + r8]
    r11 = t307;

    // 0x141083517: mov r10d, r11d
    r10 = t307;

    // 0x14108351a: sub r11d, eax
    r11 = t308;

    // 0x14108351d: mov r9, r8
    r9 = v12178;

    // 0x141083520: shr r9, 0x1e
    r9 = t309;

    // 0x141083524: mov rax, r12
    rax = v11898;

    // 0x141083527: shr rax, 0x1e
    rax = t310;

    // 0x14108352b: and r9d, eax
    r9 = t311;

    // 0x14108352e: or r13, r15
    r13 = t312;

    // 0x14108353a: mov eax, r12d
    rax = t313;

    // 0x14108353d: and eax, edx
    rax = t314;

    // 0x14108353f: and r10d, edx
    r10 = t315;

    // 0x141083542: and r11d, edx
    r11 = t316;

    // 0x141083545: mov rsi, r8
    rsi = v12178;

    // 0x141083548: shr rsi, 0x1f
    rsi = t317;

    // 0x14108354c: mov r14, r12
    r14 = v11898;

    // 0x14108354f: shr r14, 0x1f
    r14 = t318;

    // 0x141083553: mov ebx, r14d
    rbx = t319;

    // 0x141083556: and ebx, edx
    rbx = t320;

    // 0x141083558: add r14d, esi
    r14 = t321;

    // 0x141083560: seta cl
    rcx = t322;

    // 0x141083568: seta al
    rax = t323;

    // 0x141083573: mov r15, qword ptr [rdi + 0x170]
    r15 = v9579;

    // 0x14108357a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9845;

    // 0x141083581: mov r10, qword ptr [rbp - 0xb0]
    r10 = v10041;

    // 0x141083588: mov r13, qword ptr [rbp - 0x90]
    r13 = v10667;

    // 0x141083593: add r14d, ecx
    r14 = t324;

    // 0x141083596: mov edi, r14d
    rdi = t324;

    // 0x141083599: and edi, edx
    rdi = t325;

    // 0x14108359b: sub r14d, r9d
    r14 = t326;

    // 0x14108359e: sub r14d, eax
    r14 = t327;

    // 0x1410835a1: and edx, r14d
    rdx = t328;

    // 0x1410835a4: shl r14, 0x1f
    r14 = t329;

    // 0x1410835a8: or r11, r14
    r11 = t330;

    // 0x1410835ab: mov r10, r8
    r10 = v12178;

    // 0x1410835ae: shr r8, 0x3d
    r8 = t331;

    // 0x1410835b2: mov r14, r12
    r14 = v11898;

    // 0x1410835b5: shr r12, 0x3d
    r12 = t332;

    // 0x1410835b9: and r8d, r12d
    r8 = t333;

    // 0x1410835bc: shr r10, 0x3e
    r10 = t334;

    // 0x1410835c0: shr r14, 0x3e
    r14 = t335;

    // 0x1410835c6: seta bl
    rbx = t336;

    // 0x1410835c9: add esi, ecx
    rsi = t337;

    // 0x1410835d1: sete sil
    rsi = t338;

    // 0x1410835d5: and cl, sil
    rcx = t339;

    // 0x1410835d8: or cl, bl
    rcx = t340;

    // 0x1410835dc: seta dl
    rdx = t341;

    // 0x1410835df: add r9d, eax
    r9 = t342;

    // 0x1410835e2: neg r9d
    r9 = t343;

    // 0x1410835ec: sete bl
    rbx = t344;

    // 0x1410835ef: and al, bl
    rax = t345;

    // 0x1410835f1: or al, dl
    rax = t346;

    // 0x1410835f3: add al, r8b
    rax = t347;

    // 0x1410835f6: add r14b, r10b
    r14 = t348;

    // 0x1410835f9: add r14b, cl
    r14 = t349;

    // 0x1410835fc: sub r14b, al
    r14 = t350;

    // 0x141083609: and rax, r11
    rax = t351;

    // 0x14108360c: movzx ecx, r14b
    rcx = t352;

    // 0x141083610: shl rcx, 0x3e
    rcx = t353;

    // 0x141083614: or rax, rcx
    rax = t354;

    // 0x141083617: mov rcx, qword ptr [rbp - 0x88]
    rcx = v11045;

    // 0x14108361e: sub rcx, rax
    rcx = t355;

    // 0x141083621: mov r9, qword ptr [rbp - 0x20]
    r9 = v11781;

    // 0x141083625: imul rcx, r9
    rcx = t356;

    // 0x141083629: add rcx, rax
    rcx = t357;

    // 0x14108362c: mov rdx, rcx
    rdx = v12658;

    // 0x14108362f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10690;

    // 0x141083636: sub rax, rcx
    rax = t358;

    // 0x141083639: imul rax, qword ptr [rbp - 0x50]
    rax = t359;

    // 0x14108363e: mov rsi, qword ptr [rbp - 8]
    rsi = v11381;

    // 0x141083642: sub rsi, rcx
    rsi = t360;

    // 0x141083645: add rcx, rax
    rcx = t361;

    // 0x141083648: sub rsi, rax
    rsi = t362;

    // 0x14108364b: mov r8, qword ptr [rbp - 0x80]
    r8 = v11712;

    // 0x141083653: add rsi, rcx
    rsi = v12692;

    // 0x141083656: mov r12, qword ptr [rbp - 0x30]
    r12 = v9717;

    // 0x14108365a: mov r10, qword ptr [rbp - 0x28]
    r10 = v12157;

    // 0x141083667: mov rax, qword ptr [rbp - 0x40]
    rax = v9802;

    // 0x14108366b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10603;

    // 0x141083672: sub rcx, rax
    rcx = v12750;

    // 0x141083679: add rcx, rax
    rcx = v12748;

    // 0x141083684: mov rax, qword ptr [rbp - 0x10]
    rax = v11815;

    // 0x141083698: mov rax, qword ptr [rbp - 0x48]
    rax = v12359;

    // 0x14108369c: sub r15, rax
    r15 = t363;

    // 0x14108369f: imul r15, r9
    r15 = t364;

    // 0x1410836a3: add r15, rax
    r15 = t365;

    // 0x1410836db: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10548;

    // 0x1410836e5: add rax, qword ptr [rbp - 0x18]
    rax = t366;

    // 0x1410836fb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11834;

    // 0x1410836ff: imul rax, rsi
    rax = v12901;

    // 0x14108370d: imul rsi, rcx
    rsi = v12909;

    // 0x14108371e: imul rcx, qword ptr [rbp - 0x60]
    rcx = t367;

    // 0x141083723: sub rsi, rcx
    rsi = t368;

    // 0x141083730: add rdx, rsi
    rdx = t369;

    // 0x141083738: sub rsi, rdx
    rsi = v12929;

    // 0x14108373b: mov r9, rsi
    r9 = v12951;

    // 0x141083748: add rsi, r9
    rsi = t370;

    // 0x141083753: add rax, rcx
    rax = t371;

    // 0x141083756: add rax, rdx
    rax = v12983;

    // 0x141083759: add rax, rsi
    rax = v12991;

    // 0x141083766: add rcx, rax
    rcx = t372;

    // 0x141083769: add rcx, r10
    rcx = t373;

    // 0x141083773: pop rbp
    rbp = v9727;

    // 0x1404071c3: mov rsp, r12
    rsp = v12722;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12714;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7961;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7974;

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
    r9 = v8392;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12764;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12783;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12666;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9520;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12821;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v13051;

    // 0x1401b0df3: mov r8, rcx
    r8 = v13051;

    // 0x1401b0df6: imul r8, rax
    r8 = t374;

    // 0x1401b0dfa: mov r14, r8
    r14 = v13203;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t375;

    // 0x1401b0e01: mov rcx, r8
    rcx = v13203;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t376;

    // 0x1401b0e08: mov r15, r14
    r15 = v13209;

    // 0x1401b0e0b: shr r15, cl
    r15 = t377;

    // 0x1401b0e17: xor r15, r8
    r15 = t378;

    // 0x1401b0e1a: imul r15, rax
    r15 = t379;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t380;

    // 0x1401b0e21: shr r14, cl
    r14 = t381;

    // 0x1401b0e24: xor r14, r8
    r14 = t382;

    // 0x1401b0e27: imul r14, rax
    r14 = t383;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t384;

    // 0x1401b0e38: imul rcx, r14
    rcx = t385;

    // 0x1401b0e46: xor rax, rcx
    rax = t386;

    // 0x1401b0e51: sub r8, rcx
    r8 = v13302;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t387;

    // 0x1401b0e69: neg rcx
    rcx = t388;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t389;

    // 0x1401b0e89: xor r8, rcx
    r8 = t390;

    // 0x1401b0e96: imul rcx, r15
    rcx = t391;

    // 0x1401b0ea1: neg rcx
    rcx = t392;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t393;

    // 0x1401b0eba: imul rcx, r14
    rcx = t394;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t395;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v13410;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v13398;

    // 0x14027c200: mov rax, rcx
    rax = v13425;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t396;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t397;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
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
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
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
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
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
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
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
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140472874: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14158a3f6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14158a407: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c69ba6: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c69be0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5d767d783353239;

    // 0x140c69bf6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5d767d78335323a;

    // 0x140c69bfd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x140c69c0d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2676bf55fc492930;

    // 0x140c69c14: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2868;

    // 0x140c69c22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2676bf55fc49292f;

    // 0x140c69c31: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x140c69c62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2f3b050ae2c67762;

    // 0x140c69d1e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3035;

    // 0x140c69d3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x64e615da764690b0;

    // 0x140c69d41: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3248;

    // 0x140c69d4e: mov dword ptr [rbp - 0xec], ebx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140c69d63: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x90ce6d342aba67ae;

    // 0x140c69d6a: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3296;

    // 0x140c69d80: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa819391bf64b45f6;

    // 0x140c69d87: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3328;

    // 0x140c69d98: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c69da1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3359;

    // 0x140c69dab: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2982;

    // 0x140c69db1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3390;

    // 0x140c69dc1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x140c69dd9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t482;
    *(uint8_t*)0x7fff001fecee = t483;
    *(uint8_t*)0x7fff001feced = t484;
    *(uint8_t*)0x7fff001fecec = t485;
    *(uint8_t*)0x7fff001feceb = t486;
    *(uint8_t*)0x7fff001fecea = t487;
    *(uint8_t*)0x7fff001fece9 = t488;
    *(uint64_t*)0x7fff001fece8 = v3408;

    // 0x140c69dec: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t489;
    *(uint8_t*)0x7fff001fecd6 = t490;
    *(uint8_t*)0x7fff001fecd5 = t491;
    *(uint8_t*)0x7fff001fecd4 = t492;
    *(uint8_t*)0x7fff001fecd3 = t493;
    *(uint8_t*)0x7fff001fecd2 = t494;
    *(uint8_t*)0x7fff001fecd1 = t495;
    *(uint64_t*)0x7fff001fecd0 = v3464;

    // 0x140c69df6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t496;
    *(uint8_t*)0x7fff001fece6 = t497;
    *(uint8_t*)0x7fff001fece5 = t498;
    *(uint8_t*)0x7fff001fece4 = t499;
    *(uint8_t*)0x7fff001fece3 = t500;
    *(uint8_t*)0x7fff001fece2 = t501;
    *(uint8_t*)0x7fff001fece1 = t502;
    *(uint64_t*)0x7fff001fece0 = v3479;

    // 0x140c69e0b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t503;
    *(uint8_t*)0x7fff001fecde = t504;
    *(uint8_t*)0x7fff001fecdd = t505;
    *(uint8_t*)0x7fff001fecdc = t506;
    *(uint8_t*)0x7fff001fecdb = t507;
    *(uint8_t*)0x7fff001fecda = t508;
    *(uint8_t*)0x7fff001fecd9 = t509;
    *(uint64_t*)0x7fff001fecd8 = v3508;

    // 0x140c69e16: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xf5;
    *(uint8_t*)0x7fff001fed1e = 0xf8;
    *(uint8_t*)0x7fff001fed1d = 0xe4;
    *(uint8_t*)0x7fff001fed1c = 0x7f;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0xdc;
    *(uint8_t*)0x7fff001fed19 = 0xa7;
    *(uint64_t*)0x7fff001fed18 = v3527;

    // 0x140c69e22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t510;
    *(uint8_t*)0x7fff001fed96 = t511;
    *(uint8_t*)0x7fff001fed95 = t512;
    *(uint8_t*)0x7fff001fed94 = t513;
    *(uint8_t*)0x7fff001fed93 = t514;
    *(uint8_t*)0x7fff001fed92 = t515;
    *(uint8_t*)0x7fff001fed91 = t516;
    *(uint64_t*)0x7fff001fed90 = v3540;

    // 0x140c69e2e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t517;
    *(uint8_t*)0x7fff001fed86 = t518;
    *(uint8_t*)0x7fff001fed85 = t519;
    *(uint8_t*)0x7fff001fed84 = t520;
    *(uint8_t*)0x7fff001fed83 = t521;
    *(uint8_t*)0x7fff001fed82 = t522;
    *(uint8_t*)0x7fff001fed81 = t523;
    *(uint64_t*)0x7fff001fed80 = v3553;

    // 0x140c69e3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t524;
    *(uint8_t*)0x7fff001fed36 = t525;
    *(uint8_t*)0x7fff001fed35 = t526;
    *(uint8_t*)0x7fff001fed34 = t527;
    *(uint8_t*)0x7fff001fed33 = t528;
    *(uint8_t*)0x7fff001fed32 = t529;
    *(uint8_t*)0x7fff001fed31 = t530;
    *(uint64_t*)0x7fff001fed30 = v3566;

    // 0x140c69e4c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3579;

    // 0x140c69e5b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t531;
    *(uint8_t*)0x7fff001fecc6 = t532;
    *(uint8_t*)0x7fff001fecc5 = t533;
    *(uint8_t*)0x7fff001fecc4 = t534;
    *(uint8_t*)0x7fff001fecc3 = t535;
    *(uint8_t*)0x7fff001fecc2 = t536;
    *(uint8_t*)0x7fff001fecc1 = t537;
    *(uint64_t*)0x7fff001fecc0 = v3592;

    // 0x140c69e6a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t538;
    *(uint8_t*)0x7fff001fecae = t539;
    *(uint8_t*)0x7fff001fecad = t540;
    *(uint8_t*)0x7fff001fecac = t541;
    *(uint8_t*)0x7fff001fecab = t542;
    *(uint8_t*)0x7fff001fecaa = t543;
    *(uint8_t*)0x7fff001feca9 = t544;
    *(uint64_t*)0x7fff001feca8 = v3605;

    // 0x140c69e79: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t545;
    *(uint8_t*)0x7fff001fed4e = t546;
    *(uint8_t*)0x7fff001fed4d = t547;
    *(uint8_t*)0x7fff001fed4c = t548;
    *(uint8_t*)0x7fff001fed4b = t549;
    *(uint8_t*)0x7fff001fed4a = t550;
    *(uint8_t*)0x7fff001fed49 = t551;
    *(uint64_t*)0x7fff001fed48 = v3618;

    // 0x140c69e88: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t552;
    *(uint8_t*)0x7fff001fed26 = t553;
    *(uint8_t*)0x7fff001fed25 = t554;
    *(uint8_t*)0x7fff001fed24 = t555;
    *(uint8_t*)0x7fff001fed23 = t556;
    *(uint8_t*)0x7fff001fed22 = t557;
    *(uint8_t*)0x7fff001fed21 = t558;
    *(uint64_t*)0x7fff001fed20 = v3631;

    // 0x140c69e97: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t559;
    *(uint8_t*)0x7fff001fed2e = t560;
    *(uint8_t*)0x7fff001fed2d = t561;
    *(uint8_t*)0x7fff001fed2c = t562;
    *(uint8_t*)0x7fff001fed2b = t563;
    *(uint8_t*)0x7fff001fed2a = t564;
    *(uint8_t*)0x7fff001fed29 = t565;
    *(uint64_t*)0x7fff001fed28 = v3644;

    // 0x140c69eb8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2f3b050ae2c67761;

    // 0x140c69ebe: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3678;

    // 0x140c69edc: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3704;

    // 0x140c69f10: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c69f2c: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c69f78: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140c69f8f: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x87;
    *(uint8_t*)0x7fff001fecb6 = 0xd3;
    *(uint8_t*)0x7fff001fecb5 = 0xd4;
    *(uint8_t*)0x7fff001fecb4 = 0xf9;
    *(uint8_t*)0x7fff001fecb3 = 0xa4;
    *(uint8_t*)0x7fff001fecb2 = 0xfa;
    *(uint8_t*)0x7fff001fecb1 = 0x56;
    *(uint64_t*)0x7fff001fecb0 = v3954;

    // 0x140c69fa6: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x78;
    *(uint8_t*)0x7fff001fecbe = 0x2c;
    *(uint8_t*)0x7fff001fecbd = 0x2b;
    *(uint8_t*)0x7fff001fecbc = 0x6;
    *(uint8_t*)0x7fff001fecbb = 0x5b;
    *(uint8_t*)0x7fff001fecba = 0x5;
    *(uint8_t*)0x7fff001fecb9 = 0xa9;
    *(uint64_t*)0x7fff001fecb8 = v3983;

    // 0x140c69fbf: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4020;

    // 0x140c6a03a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4169;

    // 0x140c6a077: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4126;

    // 0x140c6a08a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4269;

    // 0x140c6a097: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140c6a0da: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4363;

    // 0x140c6a0e9: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140c6a102: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3766;

    // 0x140c6a129: mov dword ptr [rcx + rax], esi
    *(uint32_t*)0x7fff001fec80 = 0x1000000;

    // 0x140c6a12f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3454;

    // 0x140c6a13a: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4405;

    // 0x140c6a15e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x140c6a1a6: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x140c6a225: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3921;

    // 0x140c6a2b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6a2b9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x1;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4958;

    // 0x140c6a2fb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x1;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5032;

    // 0x140c6a379: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4986;

    // 0x140c6a3af: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x1;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5244;

    // 0x140c6a4f0: mov qword ptr [rax + r9], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x14;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v5554;

    // 0x140c6a52b: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5670;

    // 0x140c6a63d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5967;

    // 0x140c6a6ff: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x54;
    *(uint8_t*)0x7fff001fed0e = 0x81;
    *(uint8_t*)0x7fff001fed0d = 0x7e;
    *(uint8_t*)0x7fff001fed0c = 0xd4;
    *(uint8_t*)0x7fff001fed0b = 0xc0;
    *(uint8_t*)0x7fff001fed0a = 0x21;
    *(uint8_t*)0x7fff001fed09 = 0x93;
    *(uint64_t*)0x7fff001fed08 = v6198;

    // 0x140c6a74a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6290;

    // 0x140c6a767: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c6a7a3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x5;
    *(uint8_t*)0x7fff001fed16 = 0x16;
    *(uint8_t*)0x7fff001fed15 = 0x53;
    *(uint8_t*)0x7fff001fed14 = 0x7b;
    *(uint8_t*)0x7fff001fed13 = 0xc0;
    *(uint8_t*)0x7fff001fed12 = 0x62;
    *(uint8_t*)0x7fff001fed11 = 0x89;
    *(uint64_t*)0x7fff001fed10 = v6397;

    // 0x140c6a7cc: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6454;

    // 0x140c6a804: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v6527;

    // 0x140c6a85f: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6644;

    // 0x140c6a8c3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6768;

    // 0x140c6a980: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6712;

    // 0x140c6a998: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t566;
    *(uint8_t*)0x7fff001fed96 = t567;
    *(uint8_t*)0x7fff001fed95 = t568;
    *(uint8_t*)0x7fff001fed94 = t569;
    *(uint8_t*)0x7fff001fed93 = t570;
    *(uint8_t*)0x7fff001fed92 = t571;
    *(uint8_t*)0x7fff001fed91 = t572;
    *(uint64_t*)0x7fff001fed90 = v7090;

    // 0x140c6aa1c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t573;
    *(uint8_t*)0x7fff001fedde = t574;
    *(uint8_t*)0x7fff001feddd = t575;
    *(uint8_t*)0x7fff001feddc = t576;
    *(uint8_t*)0x7fff001feddb = t577;
    *(uint8_t*)0x7fff001fedda = t578;
    *(uint8_t*)0x7fff001fedd9 = t579;
    *(uint64_t*)0x7fff001fedd8 = v7267;

    // 0x140c6aa48: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7084;

    // 0x140c6aa80: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t580;
    *(uint8_t*)0x7fff001fed7e = t581;
    *(uint8_t*)0x7fff001fed7d = t582;
    *(uint8_t*)0x7fff001fed7c = t583;
    *(uint8_t*)0x7fff001fed7b = t584;
    *(uint8_t*)0x7fff001fed7a = t585;
    *(uint8_t*)0x7fff001fed79 = t586;
    *(uint64_t*)0x7fff001fed78 = v7382;

    // 0x140c6aab9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7455;

    // 0x140c6aac3: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v7364;

    // 0x140c6aad1: mov dword ptr [rbp - 0x2c], ecx
    *(uint32_t*)0x7fff001fee04 = 0xaa;

    // 0x140c6ab06: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v7560;

    // 0x140c6ab1d: or eax, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x140c6ab1f: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t588;

    // 0x140c6ab2a: sub esi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140c6ab3a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7613;

    // 0x140c6ab60: mov edx, edi
    *(bytes<0>*)<sym> = t590;

    // 0x140c6ab67: and edx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x140c6ab69: and ecx, eax
    *(bytes<0>*)<sym> = t592;

    // 0x140c6ab6b: and esi, eax
    *(bytes<0>*)<sym> = t593;

    // 0x140c6ab87: mov r9d, r12d
    *(bytes<0>*)<sym> = t594;

    // 0x140c6ab8a: and r9d, r10d
    *(bytes<0>*)<sym> = t595;

    // 0x140c6ab8d: lea r11d, [r8 + r12]
    *(bytes<0>*)<sym> = t596;

    // 0x140c6ab91: or r12d, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x140c6ab96: cmp edx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x140c6ab9e: cmp esi, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x140c6aba3: add r11d, edi
    *(bytes<0>*)<sym> = t600;

    // 0x140c6aba9: and ecx, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x140c6abac: sub r11d, r12d
    *(bytes<0>*)<sym> = t602;

    // 0x140c6abaf: sub r11d, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x140c6abb2: and r10d, r11d
    *(bytes<0>*)<sym> = t604;

    // 0x140c6abcd: or r14d, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140c6abd2: cmp r9d, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140c6abd8: add r8d, edi
    *(bytes<0>*)<sym> = t607;

    // 0x140c6abde: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t608;

    // 0x140c6abe9: and r9d, edi
    *(bytes<0>*)<sym> = t609;

    // 0x140c6abec: or r9d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x140c6abf1: cmp r10d, ecx
    *(bytes<0>*)<sym> = t611;

    // 0x140c6abfc: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v7935;

    // 0x140c6ac06: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v7948;

    // 0x140c6ac0e: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v7961;

    // 0x140c6ac19: mov qword ptr [rcx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t626;
    *(uint8_t*)0x7fff001fee96 = t627;
    *(uint8_t*)0x7fff001fee95 = t628;
    *(uint8_t*)0x7fff001fee94 = t629;
    *(uint8_t*)0x7fff001fee93 = t630;
    *(uint8_t*)0x7fff001fee92 = t631;
    *(uint8_t*)0x7fff001fee91 = t632;
    *(uint64_t*)0x7fff001fee90 = v7974;

    // 0x140c6ac20: add r12d, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x140c6ac23: neg r12d
    *(bytes<0>*)<sym> = t634;

    // 0x140c6ac28: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t635;

    // 0x140c6ac32: and ecx, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x140c6ac34: or ecx, eax
    *(bytes<0>*)<sym> = t637;

    // 0x140c6ac36: add ecx, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x140c6ac39: add r11d, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140c6ac3c: add r11d, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x140c6ac3f: sub r11d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x140c6ac5a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8093;

    // 0x140c6acc6: or ebx, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x140c6acc9: cmp rdx, r8
    *(bytes<0>*)<sym> = t642;

    // 0x140c6accc: adc r10d, r9d
    *(bytes<0>*)<sym> = t643;

    // 0x140c6acd2: cmp rdx, rax
    *(bytes<0>*)<sym> = t644;

    // 0x140c6acd5: sbb r10d, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x140c6ace3: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8276;

    // 0x140c6ad2d: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t646;
    *(uint8_t*)0x7fff001fef2e = t647;
    *(uint8_t*)0x7fff001fef2d = t648;
    *(uint8_t*)0x7fff001fef2c = t649;
    *(uint8_t*)0x7fff001fef2b = t650;
    *(uint8_t*)0x7fff001fef2a = t651;
    *(uint8_t*)0x7fff001fef29 = t652;
    *(uint64_t*)0x7fff001fef28 = v8392;

    // 0x140c6ad4e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8415;

    // 0x140c6ad67: mov qword ptr [rsi + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v8471;

    // 0x140c6af07: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t653;
    *(uint8_t*)0x7fff001fef3e = t654;
    *(uint8_t*)0x7fff001fef3d = t655;
    *(uint8_t*)0x7fff001fef3c = t656;
    *(uint8_t*)0x7fff001fef3b = t657;
    *(uint8_t*)0x7fff001fef3a = t658;
    *(uint8_t*)0x7fff001fef39 = t659;
    *(uint64_t*)0x7fff001fef38 = v8925;

    // 0x140c6afa8: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t660;
    *(uint8_t*)0x7fff001fedee = t661;
    *(uint8_t*)0x7fff001feded = t662;
    *(uint8_t*)0x7fff001fedec = t663;
    *(uint8_t*)0x7fff001fedeb = t664;
    *(uint8_t*)0x7fff001fedea = t665;
    *(uint8_t*)0x7fff001fede9 = t666;
    *(uint64_t*)0x7fff001fede8 = v9070;

    // 0x140c6afe4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t667;
    *(uint8_t*)0x7fff001fede6 = t668;
    *(uint8_t*)0x7fff001fede5 = t669;
    *(uint8_t*)0x7fff001fede4 = t670;
    *(uint8_t*)0x7fff001fede3 = t671;
    *(uint8_t*)0x7fff001fede2 = t672;
    *(uint8_t*)0x7fff001fede1 = t673;
    *(uint64_t*)0x7fff001fede0 = v9147;

    // 0x140c6aff2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t674;
    *(uint8_t*)0x7fff001fee26 = t675;
    *(uint8_t*)0x7fff001fee25 = t676;
    *(uint8_t*)0x7fff001fee24 = t677;
    *(uint8_t*)0x7fff001fee23 = t678;
    *(uint8_t*)0x7fff001fee22 = t679;
    *(uint8_t*)0x7fff001fee21 = t680;
    *(uint64_t*)0x7fff001fee20 = v9170;

    // 0x140c6b0b6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9379;

    // 0x140c6b0fd: mov qword ptr [rdx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t681;
    *(uint8_t*)0x7fff001fef46 = t682;
    *(uint8_t*)0x7fff001fef45 = t683;
    *(uint8_t*)0x7fff001fef44 = t684;
    *(uint8_t*)0x7fff001fef43 = t685;
    *(uint8_t*)0x7fff001fef42 = t686;
    *(uint8_t*)0x7fff001fef41 = t687;
    *(uint64_t*)0x7fff001fef40 = v9467;

    // 0x140c6b129: mov qword ptr [rdx + 0x120], rbx
    *(uint64_t*)0x7fff001fef60 = v9520;

    // 0x140c6b149: mov qword ptr [rdx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t688;
    *(uint8_t*)0x7fff001fefb6 = t689;
    *(uint8_t*)0x7fff001fefb5 = t690;
    *(uint8_t*)0x7fff001fefb4 = t691;
    *(uint8_t*)0x7fff001fefb3 = t692;
    *(uint8_t*)0x7fff001fefb2 = t693;
    *(uint8_t*)0x7fff001fefb1 = t694;
    *(uint64_t*)0x7fff001fefb0 = v9579;

    // 0x140c6b16b: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9624;

    // 0x141082d80: push rbp
    *(uint8_t*)0x7fff001fee37 = t695;
    *(uint8_t*)0x7fff001fee36 = t696;
    *(uint8_t*)0x7fff001fee35 = t697;
    *(uint8_t*)0x7fff001fee34 = t698;
    *(uint8_t*)0x7fff001fee33 = t699;
    *(uint8_t*)0x7fff001fee32 = t700;
    *(uint8_t*)0x7fff001fee31 = t701;
    *(uint64_t*)0x7fff001fee30 = v9727;

    // 0x141082da5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d7f68899696ac5d;

    // 0x141082db8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5d7f68899696ac5e;

    // 0x141082dbf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9789;

    // 0x141082df9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v9845;

    // 0x141082e0c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcd6e15990b02687e;

    // 0x141082e16: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v9881;

    // 0x141082e2a: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x92;
    *(uint8_t*)0x7fff001fedfe = 0xae;
    *(uint8_t*)0x7fff001fedfd = 0xbf;
    *(uint8_t*)0x7fff001fedfc = 0xca;
    *(uint8_t*)0x7fff001fedfb = 0x67;
    *(uint8_t*)0x7fff001fedfa = 0x56;
    *(uint8_t*)0x7fff001fedf9 = 0x30;
    *(uint64_t*)0x7fff001fedf8 = v9756;

    // 0x141082e49: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9802;

    // 0x141082e7d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10008;

    // 0x141082e8e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10041;

    // 0x141082ea2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10058;

    // 0x141082eef: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v9717;

    // 0x141082ef6: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f00: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f24: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f36: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082f78: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v10008;

    // 0x141082f83: cmp r11, rdx
    *(bytes<0>*)<sym> = v10078;

    // 0x141082fa3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082faf: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141082fc7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v10548;

    // 0x141082ff0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x37;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x16;
    *(uint8_t*)0x7fff001fed94 = 0xa2;
    *(uint8_t*)0x7fff001fed93 = 0xce;
    *(uint8_t*)0x7fff001fed92 = 0xab;
    *(uint8_t*)0x7fff001fed91 = 0x3f;
    *(uint64_t*)0x7fff001fed90 = v10603;

    // 0x14108302a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x1b;
    *(uint8_t*)0x7fff001feda1 = 0xd;
    *(uint64_t*)0x7fff001feda0 = v10667;

    // 0x1410830e5: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t702;
    *(uint8_t*)0x7fff001fed9e = t703;
    *(uint8_t*)0x7fff001fed9d = t704;
    *(uint8_t*)0x7fff001fed9c = t705;
    *(uint8_t*)0x7fff001fed9b = t706;
    *(uint8_t*)0x7fff001fed9a = t707;
    *(uint8_t*)0x7fff001fed99 = t708;
    *(uint64_t*)0x7fff001fed98 = v10690;

    // 0x14108315f: cmp r9, rcx
    *(bytes<0>*)<sym> = t709;

    // 0x14108316d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t710;
    *(uint8_t*)0x7fff001fedae = t711;
    *(uint8_t*)0x7fff001fedad = t712;
    *(uint8_t*)0x7fff001fedac = t713;
    *(uint8_t*)0x7fff001fedab = t714;
    *(uint8_t*)0x7fff001fedaa = t715;
    *(uint8_t*)0x7fff001feda9 = t716;
    *(uint64_t*)0x7fff001feda8 = v11045;

    // 0x1410831aa: and esi, edi
    *(bytes<0>*)<sym> = t717;

    // 0x1410831f3: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t718;
    *(uint8_t*)0x7fff001fedce = t719;
    *(uint8_t*)0x7fff001fedcd = t720;
    *(uint8_t*)0x7fff001fedcc = t721;
    *(uint8_t*)0x7fff001fedcb = t722;
    *(uint8_t*)0x7fff001fedca = t723;
    *(uint8_t*)0x7fff001fedc9 = t724;
    *(uint64_t*)0x7fff001fedc8 = v11068;

    // 0x141083265: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t725;
    *(uint8_t*)0x7fff001fee1e = t726;
    *(uint8_t*)0x7fff001fee1d = t727;
    *(uint8_t*)0x7fff001fee1c = t728;
    *(uint8_t*)0x7fff001fee1b = t729;
    *(uint8_t*)0x7fff001fee1a = t730;
    *(uint8_t*)0x7fff001fee19 = t731;
    *(uint64_t*)0x7fff001fee18 = v11327;

    // 0x141083300: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t732;
    *(uint8_t*)0x7fff001fee2e = t733;
    *(uint8_t*)0x7fff001fee2d = t734;
    *(uint8_t*)0x7fff001fee2c = t735;
    *(uint8_t*)0x7fff001fee2b = t736;
    *(uint8_t*)0x7fff001fee2a = t737;
    *(uint8_t*)0x7fff001fee29 = t738;
    *(uint64_t*)0x7fff001fee28 = v11381;

    // 0x1410833a5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11680;

    // 0x1410833af: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11712;

    // 0x1410833b6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11695;

    // 0x1410833cc: movzx edi, bl
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x1410833d2: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t741;
    *(uint8_t*)0x7fff001fee16 = t742;
    *(uint8_t*)0x7fff001fee15 = t743;
    *(uint8_t*)0x7fff001fee14 = t744;
    *(uint8_t*)0x7fff001fee13 = t745;
    *(uint8_t*)0x7fff001fee12 = t746;
    *(uint8_t*)0x7fff001fee11 = t747;
    *(uint64_t*)0x7fff001fee10 = v11781;

    // 0x1410833fa: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t748;
    *(uint8_t*)0x7fff001fee26 = t749;
    *(uint8_t*)0x7fff001fee25 = t750;
    *(uint8_t*)0x7fff001fee24 = t751;
    *(uint8_t*)0x7fff001fee23 = t752;
    *(uint8_t*)0x7fff001fee22 = t753;
    *(uint8_t*)0x7fff001fee21 = t754;
    *(uint64_t*)0x7fff001fee20 = v11815;

    // 0x141083422: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11834;

    // 0x141083426: test r9, r9
    *(bytes<0>*)<sym> = v11682;

    // 0x14108342f: movzx edi, dil
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x14108345c: and r13d, edi
    *(bytes<0>*)<sym> = t757;

    // 0x141083480: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t758;
    *(uint8_t*)0x7fff001fedd6 = t759;
    *(uint8_t*)0x7fff001fedd5 = t760;
    *(uint8_t*)0x7fff001fedd4 = t761;
    *(uint8_t*)0x7fff001fedd3 = t762;
    *(uint8_t*)0x7fff001fedd2 = t763;
    *(uint8_t*)0x7fff001fedd1 = t764;
    *(uint64_t*)0x7fff001fedd0 = v11939;

    // 0x1410834fc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t765;
    *(uint8_t*)0x7fff001fee0e = t766;
    *(uint8_t*)0x7fff001fee0d = t767;
    *(uint8_t*)0x7fff001fee0c = t768;
    *(uint8_t*)0x7fff001fee0b = t769;
    *(uint8_t*)0x7fff001fee0a = t770;
    *(uint8_t*)0x7fff001fee09 = t771;
    *(uint64_t*)0x7fff001fee08 = v12157;

    // 0x14108350b: mov eax, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x14108350e: and eax, r8d
    *(bytes<0>*)<sym> = t773;

    // 0x141083511: add eax, eax
    *(bytes<0>*)<sym> = t774;

    // 0x141083513: lea r11d, [r12 + r8]
    *(bytes<0>*)<sym> = t775;

    // 0x14108351a: sub r11d, eax
    *(bytes<0>*)<sym> = t776;

    // 0x14108352b: and r9d, eax
    *(bytes<0>*)<sym> = t777;

    // 0x141083531: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t778;
    *(uint8_t*)0x7fff001fede6 = t779;
    *(uint8_t*)0x7fff001fede5 = t780;
    *(uint8_t*)0x7fff001fede4 = t781;
    *(uint8_t*)0x7fff001fede3 = t782;
    *(uint8_t*)0x7fff001fede2 = t783;
    *(uint8_t*)0x7fff001fede1 = t784;
    *(uint64_t*)0x7fff001fede0 = v12240;

    // 0x14108353a: mov eax, r12d
    *(bytes<0>*)<sym> = t772;

    // 0x14108353d: and eax, edx
    *(bytes<0>*)<sym> = t785;

    // 0x14108353f: and r10d, edx
    *(bytes<0>*)<sym> = t786;

    // 0x141083542: and r11d, edx
    *(bytes<0>*)<sym> = t787;

    // 0x141083553: mov ebx, r14d
    *(bytes<0>*)<sym> = t788;

    // 0x141083556: and ebx, edx
    *(bytes<0>*)<sym> = t789;

    // 0x141083558: add r14d, esi
    *(bytes<0>*)<sym> = t790;

    // 0x14108355d: cmp eax, r10d
    *(bytes<0>*)<sym> = t791;

    // 0x141083565: cmp r11d, r10d
    *(bytes<0>*)<sym> = t792;

    // 0x14108356f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v12359;

    // 0x14108358f: mov qword ptr [r10 + rdi], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v12378;

    // 0x141083593: add r14d, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x141083599: and edi, edx
    *(bytes<0>*)<sym> = t794;

    // 0x14108359b: sub r14d, r9d
    *(bytes<0>*)<sym> = t795;

    // 0x14108359e: sub r14d, eax
    *(bytes<0>*)<sym> = t796;

    // 0x1410835a1: and edx, r14d
    *(bytes<0>*)<sym> = t797;

    // 0x1410835b9: and r8d, r12d
    *(bytes<0>*)<sym> = t798;

    // 0x1410835c4: cmp ebx, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1410835c9: add esi, ecx
    *(bytes<0>*)<sym> = t800;

    // 0x1410835cb: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t801;

    // 0x1410835da: cmp edx, edi
    *(bytes<0>*)<sym> = t802;

    // 0x1410835df: add r9d, eax
    *(bytes<0>*)<sym> = t803;

    // 0x1410835e2: neg r9d
    *(bytes<0>*)<sym> = t804;

    // 0x1410835e5: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t805;

    // 0x14108360c: movzx ecx, r14b
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x14108365e: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t808;
    *(uint8_t*)0x7fff001fee46 = t809;
    *(uint8_t*)0x7fff001fee45 = t810;
    *(uint8_t*)0x7fff001fee44 = t811;
    *(uint8_t*)0x7fff001fee43 = t812;
    *(uint8_t*)0x7fff001fee42 = t813;
    *(uint8_t*)0x7fff001fee41 = t814;
    *(uint64_t*)0x7fff001fee40 = v12724;

    // 0x141083662: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t815;
    *(uint8_t*)0x7fff001fee4e = t816;
    *(uint8_t*)0x7fff001fee4d = t817;
    *(uint8_t*)0x7fff001fee4c = t818;
    *(uint8_t*)0x7fff001fee4b = t819;
    *(uint8_t*)0x7fff001fee4a = t820;
    *(uint8_t*)0x7fff001fee49 = t821;
    *(uint64_t*)0x7fff001fee48 = v12714;

    // 0x14108367c: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v12764;

    // 0x141083688: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t822;
    *(uint8_t*)0x7fff001fef3e = t823;
    *(uint8_t*)0x7fff001fef3d = t824;
    *(uint8_t*)0x7fff001fef3c = t825;
    *(uint8_t*)0x7fff001fef3b = t826;
    *(uint8_t*)0x7fff001fef3a = t827;
    *(uint8_t*)0x7fff001fef39 = t828;
    *(uint64_t*)0x7fff001fef38 = v12783;

    // 0x141083690: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t829;
    *(uint8_t*)0x7fff001fef46 = t830;
    *(uint8_t*)0x7fff001fef45 = t831;
    *(uint8_t*)0x7fff001fef44 = t832;
    *(uint8_t*)0x7fff001fef43 = t833;
    *(uint8_t*)0x7fff001fef42 = t834;
    *(uint8_t*)0x7fff001fef41 = t835;
    *(uint64_t*)0x7fff001fef40 = v12666;

    // 0x1410836a6: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v12821;

    // 0x1410836c9: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12851;

    // 0x1410836e9: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t843;
    *(uint8_t*)0x7fff001fefe6 = t844;
    *(uint8_t*)0x7fff001fefe5 = t845;
    *(uint8_t*)0x7fff001fefe4 = t846;
    *(uint8_t*)0x7fff001fefe3 = t847;
    *(uint8_t*)0x7fff001fefe2 = t848;
    *(uint8_t*)0x7fff001fefe1 = t849;
    *(uint64_t*)0x7fff001fefe0 = v12882;

    // 0x1404071c6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1404071cb;

    // 0x1404071d3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1404071d7;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t850;
    *(uint8_t*)0x7fff001feff6 = t851;
    *(uint8_t*)0x7fff001feff5 = t852;
    *(uint8_t*)0x7fff001feff4 = t853;
    *(uint8_t*)0x7fff001feff3 = t854;
    *(uint8_t*)0x7fff001feff2 = t855;
    *(uint8_t*)0x7fff001feff1 = t856;
    *(uint64_t*)0x7fff001feff0 = v13087;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t857;
    *(uint8_t*)0x7fff001fefee = t858;
    *(uint8_t*)0x7fff001fefed = t859;
    *(uint8_t*)0x7fff001fefec = t860;
    *(uint8_t*)0x7fff001fefeb = t861;
    *(uint8_t*)0x7fff001fefea = t862;
    *(uint8_t*)0x7fff001fefe9 = t863;
    *(uint64_t*)0x7fff001fefe8 = v13063;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t864;
    *(uint8_t*)0x7fff001fefe6 = t865;
    *(uint8_t*)0x7fff001fefe5 = t866;
    *(uint8_t*)0x7fff001fefe4 = t867;
    *(uint8_t*)0x7fff001fefe3 = t868;
    *(uint8_t*)0x7fff001fefe2 = t869;
    *(uint8_t*)0x7fff001fefe1 = t870;
    *(uint64_t*)0x7fff001fefe0 = v13071;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t871;
    *(uint8_t*)0x7fff001fefde = t872;
    *(uint8_t*)0x7fff001fefdd = t873;
    *(uint8_t*)0x7fff001fefdc = t874;
    *(uint8_t*)0x7fff001fefdb = t875;
    *(uint8_t*)0x7fff001fefda = t876;
    *(uint8_t*)0x7fff001fefd9 = t877;
    *(uint64_t*)0x7fff001fefd8 = v13103;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t878;
    *(uint8_t*)0x7fff001fefd6 = t879;
    *(uint8_t*)0x7fff001fefd5 = t880;
    *(uint8_t*)0x7fff001fefd4 = t881;
    *(uint8_t*)0x7fff001fefd3 = t882;
    *(uint8_t*)0x7fff001fefd2 = t883;
    *(uint8_t*)0x7fff001fefd1 = t884;
    *(uint64_t*)0x7fff001fefd0 = v13101;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v13107;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x7d39559b8cfdb1f2 = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1f1 = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1f0 = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ef = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ee = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ed = 0x0;
    *(uint8_t*)0x7d39559b8cfdb1ec = 0x0;
    *(uint64_t*)0x7d39559b8cfdb1eb = v13309;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbdd442e6e3362262 = t885;
    *(uint8_t*)0xbdd442e6e3362261 = t886;
    *(uint8_t*)0xbdd442e6e3362260 = t887;
    *(uint8_t*)0xbdd442e6e336225f = t888;
    *(uint8_t*)0xbdd442e6e336225e = t889;
    *(uint8_t*)0xbdd442e6e336225d = t890;
    *(uint8_t*)0xbdd442e6e336225c = t891;
    *(uint64_t*)0xbdd442e6e336225b = t892;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t893;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t894;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t895;
    *(uint8_t*)0x7fff001fefa6 = t896;
    *(uint8_t*)0x7fff001fefa5 = t897;
    *(uint8_t*)0x7fff001fefa4 = t898;
    *(uint8_t*)0x7fff001fefa3 = t899;
    *(uint8_t*)0x7fff001fefa2 = t900;
    *(uint8_t*)0x7fff001fefa1 = t901;
    *(uint64_t*)0x7fff001fefa0 = v13398;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v13450;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t902;
    *(uint8_t*)0x7fff001fef8e = t903;
    *(uint8_t*)0x7fff001fef8d = t904;
    *(uint8_t*)0x7fff001fef8c = t905;
    *(uint8_t*)0x7fff001fef8b = t906;
    *(uint8_t*)0x7fff001fef8a = t907;
    *(uint8_t*)0x7fff001fef89 = t908;
    *(uint64_t*)0x7fff001fef88 = v13417;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v13452;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t909;
    *(uint8_t*)0x7fff001fef7e = t910;
    *(uint8_t*)0x7fff001fef7d = t911;
    *(uint8_t*)0x7fff001fef7c = t912;
    *(uint8_t*)0x7fff001fef7b = t913;
    *(uint8_t*)0x7fff001fef7a = t914;
    *(uint8_t*)0x7fff001fef79 = t915;
    *(uint64_t*)0x7fff001fef78 = v13425;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t916;
    *(uint8_t*)0x7fff001fef76 = t917;
    *(uint8_t*)0x7fff001fef75 = t918;
    *(uint8_t*)0x7fff001fef74 = t919;
    *(uint8_t*)0x7fff001fef73 = t920;
    *(uint8_t*)0x7fff001fef72 = t921;
    *(uint8_t*)0x7fff001fef71 = t922;
    *(uint64_t*)0x7fff001fef70 = v13446;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13400;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
