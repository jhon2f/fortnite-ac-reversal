# Devirtualized pseudocode — chain driver_140417892

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140417892` |
| seed | `0x365e19d212f1ed71` |
| insns_emulated | `4000` |
| expected_insns | `950` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd33c89baad3a81b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1827 |
| raw mem_writes | 6201 |
| stmts after lifting | 4240 |
| constant-only writes before fold | 2165 |
| constant-only writes after fold  | 2165 |
| byte-stores coalesced | 230 |
| stmts killed by DCE | 1637 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x281fc27482fc7148
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd33c89baad3a81ba
```

## CSE common sub-expressions

```
    t1 = (v3994 ^ v3992)
    t2 = (v3998 * v3992)
    t3 = (v4009 >> 0x3c)
    t4 = (v4018 >> 0x20)
    t5 = (v4020 >> (zext<64>(extract<7:0>(v4011)) & 0x3f))
    t6 = (v4036 ^ v4034)
    t7 = (v4038 * v4034)
    t8 = (v4049 >> 0x3c)
    t9 = (v4058 >> 0x20)
   t10 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t11 = (v4027 ^ v4005)
   t12 = (v4074 * v3992)
   t13 = (v4067 ^ v4045)
   t14 = (v4085 * v4034)
   t15 = (v4098 ^ v4096)
   t16 = (v4100 * v4096)
   t17 = (v4111 >> 0x3c)
   t18 = (v4120 >> 0x20)
   t19 = (v4122 >> (zext<64>(extract<7:0>(v4113)) & 0x3f))
   t20 = (v4129 ^ v4107)
   t21 = (v4136 * v4096)
   t22 = (v4143 ^ v4081)
   t23 = (v4156 ^ v4154)
   t24 = (v4171 * v4154)
   t25 = (v4182 >> 0x3c)
   t26 = (v4191 >> 0x20)
   t27 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
   t28 = (v4207 ^ v4147)
   t29 = (v4200 ^ v4178)
   t30 = (v4216 * v4154)
   t31 = (v4223 ^ v4081)
   t32 = (v4234 ^ v4227)
   t33 = (v4092 ^ v4081)
   t34 = (v4261 + v4243)
   t35 = (v4236 | v4209)
   t36 = concat(0x0, ((v4283 == 1) ? 0x1 : 0x0))
   t37 = (v4289 ^ v4287)
   t38 = (v4291 * v4287)
   t39 = (v4302 >> 0x3c)
   t40 = (v4311 >> 0x20)
   t41 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
   t42 = (v4320 ^ v4298)
   t43 = (v4327 * v4287)
   t44 = (v4334 ^ v4081)
   t45 = concat(extract<63:8>(v4304), 0x9e)
   t46 = concat(0x0, ((v4360 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4526)
   t48 = (v4263 * v4527)
   t49 = (v4826 - v4809)
   t50 = (v4944 - v4951)
   t51 = (v4967 + v4959)
   t52 = (v5187 - v4981)
   t53 = (v5411 - v4981)
   t54 = (v4461 ^ v5440)
   t55 = (v5444 * v5440)
   t56 = (v5455 >> 0x3c)
   t57 = (v5464 >> 0x20)
   t58 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t59 = (v5480 + v5421)
   t60 = (v5473 ^ v5451)
   t61 = (v5490 * v5440)
   t62 = (v5503 ^ v5501)
   t63 = (v5505 * v5501)
   t64 = (v5516 >> 0x3c)
   t65 = (v5525 >> 0x20)
   t66 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
   t67 = (v5534 ^ v5512)
   t68 = (v5541 * v5501)
   t69 = (v5548 ^ v5497)
   t70 = (v5561 ^ v5559)
   t71 = (v5563 * v5559)
   t72 = (v5574 >> 0x3c)
   t73 = (v5583 >> 0x20)
   t74 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t75 = (v5599 ^ v5552)
   t76 = (v5592 ^ v5570)
   t77 = (v5608 * v5559)
   t78 = (v5615 ^ v5497)
   t79 = (v5626 ^ v5619)
   t80 = (v5660 - v5652)
   t81 = (v5628 | v5601)
   t82 = concat(0x42c46523234c43, ((v5692 == 1) ? 0x1 : 0x0))
   t83 = (v5715 ^ v5713)
   t84 = (v5719 * v5713)
   t85 = (v5730 >> 0x3c)
   t86 = (v5739 >> 0x20)
   t87 = (v5741 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
   t88 = (v5748 ^ v5726)
   t89 = (v5779 * v5713)
   t90 = (v5786 ^ v5497)
   t91 = concat(0x0, ((v5805 == 1) ? 0x1 : 0x0))
   t92 = (v5833 ^ v5820)
   t93 = (v5835 * v5820)
   t94 = (v5846 >> 0x3c)
   t95 = (v5855 >> 0x20)
   t96 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
   t97 = (v5864 ^ v5842)
   t98 = (v5871 * v5820)
   t99 = (v5878 ^ v5497)
  t100 = (v5882 - v4981)
  t101 = (v5921 + v5913)
  t102 = (v5652 + v4368)
  t103 = (v5947 + v5939)
  t104 = (v6005 - v6003)
  t105 = (v6017 * v6007)
  t106 = (v6003 + v6019)
  t107 = (v5995 ^ v5717)
  t108 = (v6040 - v6023)
  t109 = (v6007 - v6098)
  t110 = -(v6023)
  t111 = (v6122 - v6023)
  t112 = (v6287 << 0x2)
  t113 = (v6296 - v6289)
  t114 = (v6298 * v6015)
  t115 = (v6323 - v6289)
  t116 = (v6330 - v6317)
  t117 = (v6346 + v6338)
  t118 = (v6368 & v6370)
  t119 = (v6372 + v6372)
  t120 = (v6370 + v6387)
  t121 = (v6389 - v6379)
  t122 = (v6391 & v6401)
  t123 = (v6410 >> 0x24)
  t124 = (v6370 >> 0x23)
  t125 = zext<?>(v6426)
  t126 = zext<?>(v6442)
  t127 = (v6393 & v6401)
  t128 = zext<?>(v6466)
  t129 = zext<?>(v6475)
  t130 = (v6476 << 0x24)
  t131 = (v6451 - v6289)
  t132 = (v6504 + v6484)
  t133 = (v6531 - v6360)
  t134 = (v6541 - v6360)
  t135 = (v6360 + v6491)
  t136 = (v6691 - v6698)
  t137 = (v6681 & v6401)
  t138 = (v6670 >> 0x24)
  t139 = zext<?>(v6744)
  t140 = zext<?>(v6760)
  t141 = zext<?>(v6784)
  t142 = (v6785 << 0x24)
  t143 = -(v6698)
  t144 = (v6808 + v6793)
  t145 = concat(extract<63:8>(v6838), 0x9e)
  t146 = concat(extract<63:8>(v6721), 0x1)
  t147 = concat(extract<63:8>(v6858), 0x1)
  t148 = (v6976 * v6978)
  t149 = (v6984 + v6980)
  t150 = (v7006 + v6998)
  t151 = (v7034 - v6289)
  t152 = (v7057 - v7055)
  t153 = (v7078 * v7059)
  t154 = (v7055 + v7080)
  t155 = (v7109 - v7084)
  t156 = (v7130 * v7036)
  t157 = (v7141 - v7137)
  t158 = -(v7084)
  t159 = (v7196 + v7188)
  t160 = (v7305 + v7137)
  t161 = (v7315 - v7137)
  t162 = (v7384 - v7376)
  t163 = (v7437 - v7435)
  t164 = (v7447 + v7439)
  t165 = (v7435 + v4368)
  t166 = (v7467 + v7465)
  t167 = (v7502 * v7500)
  t168 = (v7500 + v7508)
  t169 = (v7536 + v7528)
  t170 = (v7558 + v7550)
  t171 = (v7504 + v2796)
  t172 = (v7628 + v7620)
  t173 = (v7630 + v5963)
  t174 = zext<?>(v7967)
  t175 = (v9053 & v9051)
  t176 = (v9062 >> 0x1a)
  t177 = (v9075 & v9051)
  t178 = (v9082 * 0x225cee5)
  t179 = (v9093 << 0x1a)
  t180 = (v9055 * 0x355181)
  t181 = (v9106 << 0x1a)
  t182 = (v9055 * 0x225cee5)
  t183 = (v9108 + v9115)
  t184 = (v9119 + v9095)
  t185 = (v9127 & v9152)
  t186 = (v9152 & v9129)
  t187 = zext<?>(v9170)
  t188 = zext<?>(v9173)
  t189 = zext<?>(v9181)
  t190 = zext<?>(v9190)
  t191 = zext<?>(v9199)
  t192 = zext<?>(v9208)
  t193 = zext<?>(v9217)
  t194 = zext<?>(v9226)
  t195 = zext<?>(v9231)
  t196 = zext<?>(v9239)
  t197 = zext<?>(v9247)
  t198 = concat(0x0, (((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v9272)
  t200 = zext<?>(v9277)
  t201 = zext<?>(v9282)
  t202 = (v9089 >> 0x1a)
  t203 = zext<?>(v9298)
  t204 = (v9049 >> 0x34)
  t205 = zext<?>(v9314)
  t206 = (v9102 >> 0x1a)
  t207 = zext<?>(v9326)
  t208 = zext<?>(v9335)
  t209 = (v9344 >> 0x1c)
  t210 = concat(0x0, (((~(v9362) & ~(v9366)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v9378)
  t212 = zext<?>(v9389)
  t213 = zext<?>(v9397)
  t214 = (v9161 >> 0x1b)
  t215 = zext<?>(v9414)
  t216 = zext<?>(v9422)
  t217 = zext<?>(v9432)
  t218 = zext<?>(v9440)
  t219 = zext<?>(v9456)
  t220 = zext<?>(v9467)
  t221 = zext<?>(v9475)
  t222 = zext<?>(v9484)
  t223 = zext<?>(v9493)
  t224 = (v9485 << 0x1c)
  t225 = (v9248 | v9501)
  t226 = zext<?>(v9517)
  t227 = zext<?>(v9525)
  t228 = concat(extract<63:8>(v9526), (extract<7:0>(v9525) & 0x68))
  t229 = zext<?>(v9540)
  t230 = zext<?>(v9548)
  t231 = concat(extract<63:8>(v9549), ((v9562 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0)))
  t233 = concat(extract<63:8>(v9494), (((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v9494), ((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) | ((((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0))))
  t235 = concat(extract<63:8>(v9494), (((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) | ((((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9525) & 0x68)))
  t236 = concat(extract<63:8>(v9518), (extract<7:0>(v9517) + zext<?>(v9599)))
  t237 = (v9613 & v9508)
  t238 = concat(extract<63:8>(v9518), ((extract<7:0>(v9517) + zext<?>(v9599)) - (((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) | ((((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9525) & 0x68))))
  t239 = concat(extract<63:8>(v9518), (((extract<7:0>(v9517) + zext<?>(v9599)) - (((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) | ((((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9525) & 0x68))) + 0xb4))
  t240 = zext<?>(v9639)
  t241 = (v9640 << 0x38)
  t242 = (v9615 | v9642)
  t243 = (v9683 - v9675)
  t244 = (v9693 + v9685)
  t245 = (v9742 ^ v9740)
  t246 = (v9746 * v9740)
  t247 = (v9757 >> 0x3c)
  t248 = (v9766 >> 0x20)
  t249 = (v9768 >> (zext<64>(extract<7:0>(v9759)) & 0x3f))
  t250 = (v9784 ^ v9782)
  t251 = (v9786 * v9782)
  t252 = (v9797 >> 0x3c)
  t253 = (v9806 >> 0x20)
  t254 = (v9808 >> (zext<64>(extract<7:0>(v9799)) & 0x3f))
  t255 = (v9775 ^ v9753)
  t256 = (v9822 * v9740)
  t257 = (v9815 ^ v9793)
  t258 = (v9833 * v9782)
  t259 = (v9846 ^ v9844)
  t260 = (v9848 * v9844)
  t261 = (v9859 >> 0x3c)
  t262 = (v9868 >> 0x20)
  t263 = (v9870 >> (zext<64>(extract<7:0>(v9861)) & 0x3f))
  t264 = (v9877 ^ v9855)
  t265 = (v9884 * v9844)
  t266 = (v9891 ^ v9829)
  t267 = (v9904 ^ v9902)
  t268 = (v9919 * v9902)
  t269 = (v9930 >> 0x3c)
  t270 = (v9939 >> 0x20)
  t271 = (v9941 >> (zext<64>(extract<7:0>(v9932)) & 0x3f))
  t272 = (v9955 ^ v9895)
  t273 = (v9948 ^ v9926)
  t274 = (v9964 * v9902)
  t275 = (v9971 ^ v9829)
  t276 = (v9982 ^ v9975)
  t277 = (v9840 ^ v9829)
  t278 = (v10009 + v9991)
  t279 = (v9984 | v9957)
  t280 = concat(0x0, ((v10031 == 1) ? 0x1 : 0x0))
  t281 = (v10037 ^ v10035)
  t282 = (v10039 * v10035)
  t283 = (v10050 >> 0x3c)
  t284 = (v10059 >> 0x20)
  t285 = (v10061 >> (zext<64>(extract<7:0>(v10052)) & 0x3f))
  t286 = (v10068 ^ v10046)
  t287 = (v10075 * v10035)
  t288 = (v10082 ^ v9829)
  t289 = concat(extract<63:8>(v10052), 0x9f)
  t290 = concat(0x0, ((v10108 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v10274)
  t292 = (v10011 * v10275)
  t293 = (v10574 - v10557)
  t294 = (v10597 + v10557)
  t295 = (v10692 - v10699)
  t296 = (v10715 + v10707)
  t297 = (v10935 - v10729)
  t298 = (v11159 - v10729)
  t299 = (v11161 - v10958)
  t300 = (v10209 ^ v11188)
  t301 = (v11192 * v11188)
  t302 = (v11203 >> 0x3c)
  t303 = (v11212 >> 0x20)
  t304 = (v11214 >> (zext<64>(extract<7:0>(v11205)) & 0x3f))
  t305 = (v11228 + v11169)
  t306 = (v11221 ^ v11199)
  t307 = (v11238 * v11188)
  t308 = (v11251 ^ v11249)
  t309 = (v11253 * v11249)
  t310 = (v11264 >> 0x3c)
  t311 = (v11273 >> 0x20)
  t312 = (v11275 >> (zext<64>(extract<7:0>(v11266)) & 0x3f))
  t313 = (v11282 ^ v11260)
  t314 = (v11289 * v11249)
  t315 = (v11296 ^ v11245)
  t316 = (v11309 ^ v11307)
  t317 = (v11311 * v11307)
  t318 = (v11322 >> 0x3c)
  t319 = (v11331 >> 0x20)
  t320 = (v11333 >> (zext<64>(extract<7:0>(v11324)) & 0x3f))
  t321 = (v11347 ^ v11300)
  t322 = (v11340 ^ v11318)
  t323 = (v11356 * v11307)
  t324 = (v11363 ^ v11245)
  t325 = (v11374 ^ v11367)
  t326 = (v11398 + v10729)
  t327 = (v11408 - v11400)
  t328 = (v11376 | v11349)
  t329 = concat(0x42c3e525635fce, ((v11440 == 1) ? 0x1 : 0x0))
  t330 = (v11463 ^ v11461)
  t331 = (v11467 * v11461)
  t332 = (v11478 >> 0x3c)
  t333 = (v11487 >> 0x20)
  t334 = (v11489 >> (zext<64>(extract<7:0>(v11480)) & 0x3f))
  t335 = (v11496 ^ v11474)
  t336 = (v11527 * v11461)
  t337 = (v11534 ^ v11245)
  t338 = concat(0x0, ((v11553 == 1) ? 0x1 : 0x0))
  t339 = (v11581 ^ v11568)
  t340 = (v11583 * v11568)
  t341 = (v11594 >> 0x3c)
  t342 = (v11603 >> 0x20)
  t343 = (v11605 >> (zext<64>(extract<7:0>(v11596)) & 0x3f))
  t344 = (v11612 ^ v11590)
  t345 = (v11619 * v11568)
  t346 = (v11626 ^ v11245)
  t347 = (v11630 - v10729)
  t348 = (v11637 - v10958)
  t349 = (v11669 + v11661)
  t350 = (v11400 + v10116)
  t351 = (v11695 + v11687)
  t352 = (v11753 - v11751)
  t353 = (v11765 * v11755)
  t354 = (v11751 + v11767)
  t355 = (v11743 ^ v11465)
  t356 = (v11788 - v11771)
  t357 = (v11767 + v11803)
  t358 = (v11755 - v11846)
  t359 = -(v11771)
  t360 = (v11870 - v11771)
  t361 = (v11771 + v11803)
  t362 = (v11862 - v11803)
  t363 = (v11872 - v11803)
  t364 = (v11880 + v11900)
  t365 = (v11912 - v11900)
  t366 = (v11890 - v11900)
  t367 = (v12035 << 0x34)
  t368 = (v12044 - v12037)
  t369 = (v12046 * v11763)
  t370 = (v12071 - v12037)
  t371 = (v12078 - v12065)
  t372 = (v12094 + v12086)
  t373 = (v12104 + v12065)
  t374 = (v12116 & v12118)
  t375 = (v12120 + v12120)
  t376 = (v12118 + v12135)
  t377 = (v12137 - v12127)
  t378 = (v12139 & v12149)
  t379 = (v12158 >> 0x24)
  t380 = (v12118 >> 0x23)
  t381 = zext<?>(v12174)
  t382 = zext<?>(v12190)
  t383 = (v12141 & v12149)
  t384 = zext<?>(v12214)
  t385 = zext<?>(v12223)
  t386 = (v12224 << 0x24)
  t387 = (v12199 - v12037)
  t388 = (v12252 + v12232)
  t389 = (v12279 - v12108)
  t390 = (v12289 - v12108)
  t391 = (v12108 + v12239)
  t392 = (v12299 + v12309)
  t393 = (v12291 - v12309)
  t394 = (v12439 - v12446)
  t395 = (v12429 & v12149)
  t396 = (v12418 >> 0x24)
  t397 = zext<?>(v12492)
  t398 = zext<?>(v12508)
  t399 = zext<?>(v12532)
  t400 = (v12533 << 0x24)
  t401 = -(v12446)
  t402 = (v12548 - v12456)
  t403 = (v12556 + v12541)
  t404 = (v12572 + v12456)
  t405 = (v12446 + v12578)
  t406 = -(v12578)
  t407 = concat(extract<63:8>(v12586), 0x9f)
  t408 = concat(extract<63:8>(v12625), 0x9f)
  t409 = (v12623 - v12629)
  t410 = concat(extract<63:8>(v12469), 0x0)
  t411 = concat(extract<63:8>(v12606), 0x1)
  t412 = (v12724 * v12726)
  t413 = (v12732 + v12728)
  t414 = (v12728 - v12742)
  t415 = (v12754 + v12746)
  t416 = concat(extract<63:8>(v12606), 0x0)
  t417 = (v12782 - v12037)
  t418 = (v12805 - v12803)
  t419 = (v12826 * v12807)
  t420 = (v12803 + v12828)
  t421 = (v12857 - v12832)
  t422 = (v12872 | v12726)
  t423 = (v12878 * v12784)
  t424 = (v12889 - v12885)
  t425 = -(v12832)
  t426 = (v12905 - v12874)
  t427 = (v12944 + v12936)
  t428 = (v12629 + v12978)
  t429 = (v12976 - v12978)
  t430 = (v12998 - v12982)
  t431 = (v13053 + v12885)
  t432 = (v13063 - v12885)
  t433 = (v13055 + v12899)
  t434 = (v13065 - v12899)
  t435 = (v12832 + v12874)
  t436 = (v12874 + v12828)
  t437 = (v13132 - v13124)
  t438 = (v13116 + v13142)
  t439 = (v13134 - v13142)
  t440 = (v13185 - v13183)
  t441 = (v13195 + v13187)
  t442 = (v13183 + v10116)
  t443 = (v13215 + v13213)
  t444 = (v13250 * v13248)
  t445 = (v12936 - v12954)
  t446 = (v13248 + v13256)
  t447 = (v13284 + v13276)
  t448 = (v13306 + v13298)
  t449 = (v13252 + v8508)
  t450 = (v13320 + v12742)
  t451 = (v13336 + v12954)
  t452 = (v13376 + v13368)
  t453 = (v13378 + v11711)
  t454 = (v13560 * v13558)
  t455 = (v13566 >> 0x20)
  t456 = (v13575 >> 0x3c)
  t457 = (v13568 >> (zext<64>(extract<7:0>(v13577)) & 0x3f))
  t458 = (v13584 ^ v13562)
  t459 = (v13593 * v13558)
  t460 = (v13600 ^ v13554)
  t461 = (v13556 << 0x30)
  t462 = (v13611 | v13450)
  t463 = (v13625 * v13604)
  t464 = -(v13627)
  t465 = (v13643 * v13604)
  t466 = (v13649 ^ v13554)
  t467 = (v13651 ^ v13645)
  t468 = (v13665 * v13604)
  t469 = (v13671 - v13667)
  t470 = extract<63:56>(v2048)
  t471 = extract<55:48>(v2048)
  t472 = extract<47:40>(v2048)
  t473 = extract<39:32>(v2048)
  t474 = extract<31:24>(v2048)
  t475 = extract<23:16>(v2048)
  t476 = extract<15:8>(v2048)
  t477 = extract<63:56>(v2050)
  t478 = extract<55:48>(v2050)
  t479 = extract<47:40>(v2050)
  t480 = extract<39:32>(v2050)
  t481 = extract<31:24>(v2050)
  t482 = extract<23:16>(v2050)
  t483 = extract<15:8>(v2050)
  t484 = extract<63:56>(v2054)
  t485 = extract<55:48>(v2054)
  t486 = extract<47:40>(v2054)
  t487 = extract<39:32>(v2054)
  t488 = extract<31:24>(v2054)
  t489 = extract<23:16>(v2054)
  t490 = extract<15:8>(v2054)
  t491 = extract<63:56>(v2058)
  t492 = extract<55:48>(v2058)
  t493 = extract<47:40>(v2058)
  t494 = extract<39:32>(v2058)
  t495 = extract<31:24>(v2058)
  t496 = extract<23:16>(v2058)
  t497 = extract<15:8>(v2058)
  t498 = extract<63:56>(v2056)
  t499 = extract<55:48>(v2056)
  t500 = extract<47:40>(v2056)
  t501 = extract<39:32>(v2056)
  t502 = extract<31:24>(v2056)
  t503 = extract<23:16>(v2056)
  t504 = extract<15:8>(v2056)
  t505 = extract<63:56>(v2051)
  t506 = extract<55:48>(v2051)
  t507 = extract<47:40>(v2051)
  t508 = extract<39:32>(v2051)
  t509 = extract<31:24>(v2051)
  t510 = extract<23:16>(v2051)
  t511 = extract<15:8>(v2051)
  t512 = extract<63:56>(v2053)
  t513 = extract<55:48>(v2053)
  t514 = extract<47:40>(v2053)
  t515 = extract<39:32>(v2053)
  t516 = extract<31:24>(v2053)
  t517 = extract<23:16>(v2053)
  t518 = extract<15:8>(v2053)
  t519 = extract<63:56>(v2055)
  t520 = extract<55:48>(v2055)
  t521 = extract<47:40>(v2055)
  t522 = extract<39:32>(v2055)
  t523 = extract<31:24>(v2055)
  t524 = extract<23:16>(v2055)
  t525 = extract<15:8>(v2055)
  t526 = extract<63:56>(v2057)
  t527 = extract<55:48>(v2057)
  t528 = extract<47:40>(v2057)
  t529 = extract<39:32>(v2057)
  t530 = extract<31:24>(v2057)
  t531 = extract<23:16>(v2057)
  t532 = extract<15:8>(v2057)
  t533 = extract<63:56>(v2403)
  t534 = extract<55:48>(v2403)
  t535 = extract<47:40>(v2403)
  t536 = extract<39:32>(v2403)
  t537 = extract<31:24>(v2403)
  t538 = extract<23:16>(v2403)
  t539 = extract<15:8>(v2403)
  t540 = extract<63:56>(v2059)
  t541 = extract<55:48>(v2059)
  t542 = extract<47:40>(v2059)
  t543 = extract<39:32>(v2059)
  t544 = extract<31:24>(v2059)
  t545 = extract<23:16>(v2059)
  t546 = extract<15:8>(v2059)
  t547 = extract<63:56>(v2049)
  t548 = extract<55:48>(v2049)
  t549 = extract<47:40>(v2049)
  t550 = extract<39:32>(v2049)
  t551 = extract<31:24>(v2049)
  t552 = extract<23:16>(v2049)
  t553 = extract<15:8>(v2049)
  t554 = extract<63:56>(v3996)
  t555 = extract<55:48>(v3996)
  t556 = extract<47:40>(v3996)
  t557 = extract<39:32>(v3996)
  t558 = extract<31:24>(v3996)
  t559 = extract<23:16>(v3996)
  t560 = extract<15:8>(v3996)
  t561 = extract<63:56>(v4243)
  t562 = extract<55:48>(v4243)
  t563 = extract<47:40>(v4243)
  t564 = extract<39:32>(v4243)
  t565 = extract<31:24>(v4243)
  t566 = extract<23:16>(v4243)
  t567 = extract<15:8>(v4243)
  t568 = (v4338 - v4345)
  t569 = extract<63:56>(v4381)
  t570 = extract<55:48>(v4381)
  t571 = extract<47:40>(v4381)
  t572 = extract<39:32>(v4381)
  t573 = extract<31:24>(v4381)
  t574 = extract<23:16>(v4381)
  t575 = extract<15:8>(v4381)
  t576 = extract<63:56>(v4394)
  t577 = extract<55:48>(v4394)
  t578 = extract<47:40>(v4394)
  t579 = extract<39:32>(v4394)
  t580 = extract<31:24>(v4394)
  t581 = extract<23:16>(v4394)
  t582 = extract<15:8>(v4394)
  t583 = extract<63:56>(v4409)
  t584 = extract<55:48>(v4409)
  t585 = extract<47:40>(v4409)
  t586 = extract<39:32>(v4409)
  t587 = extract<31:24>(v4409)
  t588 = extract<23:16>(v4409)
  t589 = extract<15:8>(v4409)
  t590 = extract<63:56>(v4422)
  t591 = extract<55:48>(v4422)
  t592 = extract<47:40>(v4422)
  t593 = extract<39:32>(v4422)
  t594 = extract<31:24>(v4422)
  t595 = extract<23:16>(v4422)
  t596 = extract<15:8>(v4422)
  t597 = extract<63:56>(v4435)
  t598 = extract<55:48>(v4435)
  t599 = extract<47:40>(v4435)
  t600 = extract<39:32>(v4435)
  t601 = extract<31:24>(v4435)
  t602 = extract<23:16>(v4435)
  t603 = extract<15:8>(v4435)
  t604 = extract<63:56>(v4448)
  t605 = extract<55:48>(v4448)
  t606 = extract<47:40>(v4448)
  t607 = extract<39:32>(v4448)
  t608 = extract<31:24>(v4448)
  t609 = extract<23:16>(v4448)
  t610 = extract<15:8>(v4448)
  t611 = extract<63:56>(v4463)
  t612 = extract<55:48>(v4463)
  t613 = extract<47:40>(v4463)
  t614 = extract<39:32>(v4463)
  t615 = extract<31:24>(v4463)
  t616 = extract<23:16>(v4463)
  t617 = extract<15:8>(v4463)
  t618 = (extract<31:0>(v4484) & extract<31:0>(v4285))
  t619 = extract<63:56>(v4527)
  t620 = extract<55:48>(v4527)
  t621 = extract<47:40>(v4527)
  t622 = extract<39:32>(v4527)
  t623 = extract<31:24>(v4526)
  t624 = extract<23:16>(v4526)
  t625 = extract<15:8>(v4526)
  t626 = (v5790 - v5797)
  t627 = extract<63:56>(v5717)
  t628 = extract<55:48>(v5717)
  t629 = extract<47:40>(v5717)
  t630 = extract<39:32>(v5717)
  t631 = extract<31:24>(v5717)
  t632 = extract<23:16>(v5717)
  t633 = extract<15:8>(v5717)
  t634 = extract<63:56>(v5963)
  t635 = extract<55:48>(v5963)
  t636 = extract<47:40>(v5963)
  t637 = extract<39:32>(v5963)
  t638 = extract<31:24>(v5963)
  t639 = extract<23:16>(v5963)
  t640 = extract<15:8>(v5963)
  t641 = extract<63:56>(v6251)
  t642 = extract<55:48>(v6251)
  t643 = extract<47:40>(v6251)
  t644 = extract<39:32>(v6251)
  t645 = extract<31:24>(v6251)
  t646 = extract<23:16>(v6251)
  t647 = extract<15:8>(v6251)
  t648 = extract<63:56>(v6298)
  t649 = extract<55:48>(v6298)
  t650 = extract<47:40>(v6298)
  t651 = extract<39:32>(v6298)
  t652 = extract<31:24>(v6298)
  t653 = extract<23:16>(v6298)
  t654 = extract<15:8>(v6298)
  t655 = (extract<31:0>(v6419) & 0x80b61f)
  t656 = (v6403 - v6387)
  t657 = (extract<31:0>(v6412) + zext<?>(v6436))
  t658 = (v6403 - v6451)
  t659 = (v6442 - (v6426 + zext<?>(v6460)))
  t660 = (v6466 + 0x8405b0f)
  t661 = extract<63:56>(v6289)
  t662 = extract<55:48>(v6289)
  t663 = extract<47:40>(v6289)
  t664 = extract<39:32>(v6289)
  t665 = extract<31:24>(v6289)
  t666 = extract<23:16>(v6289)
  t667 = extract<15:8>(v6289)
  t668 = extract<63:56>(v6512)
  t669 = extract<55:48>(v6512)
  t670 = extract<47:40>(v6512)
  t671 = extract<39:32>(v6512)
  t672 = extract<31:24>(v6512)
  t673 = extract<23:16>(v6512)
  t674 = extract<15:8>(v6512)
  t675 = extract<31:0>(v6735)
  t676 = (extract<31:0>(v6735) + zext<?>(v6754))
  t677 = (v6760 - (v6744 + zext<?>(v6778)))
  t678 = extract<63:56>(v6926)
  t679 = extract<55:48>(v6926)
  t680 = extract<47:40>(v6926)
  t681 = extract<39:32>(v6926)
  t682 = extract<31:24>(v6926)
  t683 = extract<23:16>(v6926)
  t684 = extract<15:8>(v6926)
  t685 = extract<63:56>(v6939)
  t686 = extract<55:48>(v6939)
  t687 = extract<47:40>(v6939)
  t688 = extract<39:32>(v6939)
  t689 = extract<31:24>(v6939)
  t690 = extract<23:16>(v6939)
  t691 = extract<15:8>(v6939)
  t692 = extract<63:56>(v6612)
  t693 = extract<55:48>(v6612)
  t694 = extract<47:40>(v6612)
  t695 = extract<39:32>(v6612)
  t696 = extract<31:24>(v6612)
  t697 = extract<23:16>(v6612)
  t698 = extract<15:8>(v6612)
  t699 = extract<63:56>(v6858)
  t700 = extract<55:48>(v6858)
  t701 = extract<47:40>(v6858)
  t702 = extract<39:32>(v6858)
  t703 = extract<31:24>(v6858)
  t704 = extract<23:16>(v6858)
  t705 = extract<15:8>(v6858)
  t706 = extract<63:56>(v7036)
  t707 = extract<55:48>(v7036)
  t708 = extract<47:40>(v7036)
  t709 = extract<39:32>(v7036)
  t710 = extract<31:24>(v7036)
  t711 = extract<23:16>(v7036)
  t712 = extract<15:8>(v7036)
  t713 = extract<63:56>(v7059)
  t714 = extract<55:48>(v7059)
  t715 = extract<47:40>(v7059)
  t716 = extract<39:32>(v7059)
  t717 = extract<31:24>(v7059)
  t718 = extract<23:16>(v7059)
  t719 = extract<15:8>(v7059)
  t720 = extract<63:56>(v7347)
  t721 = extract<55:48>(v7347)
  t722 = extract<47:40>(v7347)
  t723 = extract<39:32>(v7347)
  t724 = extract<31:24>(v7347)
  t725 = extract<23:16>(v7347)
  t726 = extract<15:8>(v7347)
  t727 = extract<63:56>(v7416)
  t728 = extract<55:48>(v7416)
  t729 = extract<47:40>(v7416)
  t730 = extract<39:32>(v7416)
  t731 = extract<31:24>(v7416)
  t732 = extract<23:16>(v7416)
  t733 = extract<15:8>(v7416)
  t734 = extract<63:56>(v7481)
  t735 = extract<55:48>(v7481)
  t736 = extract<47:40>(v7481)
  t737 = extract<39:32>(v7481)
  t738 = extract<31:24>(v7481)
  t739 = extract<23:16>(v7481)
  t740 = (v7678 - 0x8)
  t741 = extract<63:56>(v7672)
  t742 = extract<55:48>(v7672)
  t743 = extract<47:40>(v7672)
  t744 = extract<39:32>(v7672)
  t745 = extract<31:24>(v7672)
  t746 = extract<23:16>(v7672)
  t747 = extract<15:8>(v7672)
  t748 = extract<63:56>(v7678)
  t749 = extract<55:48>(v7678)
  t750 = extract<47:40>(v7678)
  t751 = extract<39:32>(v7678)
  t752 = extract<31:24>(v7678)
  t753 = extract<23:16>(v7678)
  t754 = extract<15:8>(v7678)
  t755 = extract<63:56>(v7684)
  t756 = extract<55:48>(v7684)
  t757 = extract<47:40>(v7684)
  t758 = extract<39:32>(v7684)
  t759 = extract<31:24>(v7684)
  t760 = extract<23:16>(v7684)
  t761 = extract<15:8>(v7684)
  t762 = extract<63:56>(v7692)
  t763 = extract<55:48>(v7692)
  t764 = extract<47:40>(v7692)
  t765 = extract<39:32>(v7692)
  t766 = extract<31:24>(v7692)
  t767 = extract<23:16>(v7692)
  t768 = extract<15:8>(v7692)
  t769 = extract<63:56>(v7750)
  t770 = extract<55:48>(v7750)
  t771 = extract<47:40>(v7750)
  t772 = extract<39:32>(v7750)
  t773 = extract<31:24>(v7750)
  t774 = extract<23:16>(v7750)
  t775 = extract<15:8>(v7750)
  t776 = extract<63:56>(zext<?>(v7967))
  t777 = extract<55:48>(zext<?>(v7967))
  t778 = extract<47:40>(zext<?>(v7967))
  t779 = extract<39:32>(zext<?>(v7967))
  t780 = extract<31:24>(zext<?>(v7967))
  t781 = extract<23:16>(zext<?>(v7967))
  t782 = extract<15:8>(v7967)
  t783 = extract<63:56>(v7979)
  t784 = extract<55:48>(v7979)
  t785 = extract<47:40>(v7979)
  t786 = extract<39:32>(v7979)
  t787 = extract<31:24>(v7979)
  t788 = extract<23:16>(v7979)
  t789 = extract<63:56>(v7993)
  t790 = extract<55:48>(v7993)
  t791 = extract<47:40>(v7993)
  t792 = extract<39:32>(v7993)
  t793 = extract<31:24>(v7993)
  t794 = extract<23:16>(v7993)
  t795 = extract<15:8>(v7993)
  t796 = extract<63:56>(v8040)
  t797 = extract<55:48>(v8040)
  t798 = extract<47:40>(v8040)
  t799 = extract<39:32>(v8040)
  t800 = extract<31:24>(v8040)
  t801 = extract<23:16>(v8040)
  t802 = extract<15:8>(v8040)
  t803 = extract<63:56>(v7722)
  t804 = extract<55:48>(v7722)
  t805 = extract<47:40>(v7722)
  t806 = extract<39:32>(v7722)
  t807 = extract<31:24>(v7722)
  t808 = extract<23:16>(v7722)
  t809 = extract<15:8>(v7722)
  t810 = extract<63:56>(v7702)
  t811 = extract<55:48>(v7702)
  t812 = extract<47:40>(v7702)
  t813 = extract<39:32>(v7702)
  t814 = extract<31:24>(v7702)
  t815 = extract<23:16>(v7702)
  t816 = extract<15:8>(v7702)
  t817 = extract<63:56>(v8118)
  t818 = extract<55:48>(v8118)
  t819 = extract<47:40>(v8118)
  t820 = extract<39:32>(v8118)
  t821 = extract<31:24>(v8118)
  t822 = extract<23:16>(v8118)
  t823 = extract<15:8>(v8118)
  t824 = extract<63:56>(v7706)
  t825 = extract<55:48>(v7706)
  t826 = extract<47:40>(v7706)
  t827 = extract<39:32>(v7706)
  t828 = extract<31:24>(v7706)
  t829 = extract<23:16>(v7706)
  t830 = extract<15:8>(v7706)
  t831 = extract<63:56>(v7708)
  t832 = extract<55:48>(v7708)
  t833 = extract<47:40>(v7708)
  t834 = extract<39:32>(v7708)
  t835 = extract<31:24>(v7708)
  t836 = extract<23:16>(v7708)
  t837 = extract<15:8>(v7708)
  t838 = extract<63:56>(v7714)
  t839 = extract<55:48>(v7714)
  t840 = extract<47:40>(v7714)
  t841 = extract<39:32>(v7714)
  t842 = extract<31:24>(v7714)
  t843 = extract<23:16>(v7714)
  t844 = extract<15:8>(v7714)
  t845 = extract<63:56>(v8115)
  t846 = extract<55:48>(v8115)
  t847 = extract<47:40>(v8115)
  t848 = extract<39:32>(v8115)
  t849 = extract<31:24>(v8115)
  t850 = extract<23:16>(v8115)
  t851 = extract<15:8>(v8115)
  t852 = extract<63:56>(v7724)
  t853 = extract<55:48>(v7724)
  t854 = extract<47:40>(v7724)
  t855 = extract<39:32>(v7724)
  t856 = extract<31:24>(v7724)
  t857 = extract<23:16>(v7724)
  t858 = extract<15:8>(v7724)
  t859 = extract<63:56>(v7728)
  t860 = extract<55:48>(v7728)
  t861 = extract<47:40>(v7728)
  t862 = extract<39:32>(v7728)
  t863 = extract<31:24>(v7728)
  t864 = extract<23:16>(v7728)
  t865 = extract<15:8>(v7728)
  t866 = extract<63:56>(v9049)
  t867 = extract<55:48>(v9049)
  t868 = extract<47:40>(v9049)
  t869 = extract<39:32>(v9049)
  t870 = extract<31:24>(v9049)
  t871 = extract<23:16>(v9049)
  t872 = extract<15:8>(v9049)
  t873 = extract<31:0>(v9129)
  t874 = (v9170 & 0x7c8ba93)
  t875 = (v9173 + v9173)
  t876 = (0x7c8ba93 + extract<31:0>(v9129))
  t877 = -(v9181)
  t878 = (v9199 + extract<31:0>(v9129))
  t879 = (v9208 + 0x7c8ba93)
  t880 = (v9226 & 0xfffffff)
  t881 = (v9190 & 0xfffffff)
  t882 = (v9217 & 0xfffffff)
  t883 = (v9247 - v9239)
  t884 = (extract<31:0>(v9082) * 0x355181)
  t885 = (extract<31:0>(v9055) * 0x4ce)
  t886 = (v9277 + v9272)
  t887 = (extract<31:0>(v9291) + v9282)
  t888 = (extract<31:0>(v9307) * 0x225cee5)
  t889 = (extract<31:0>(v9319) + v9314)
  t890 = (v9326 + v9298)
  t891 = (v9115 - v9154)
  t892 = (v9161 - v9154)
  t893 = ((extract<31:0>(v9368) + v9335) + zext<?>(v9372))
  t894 = (v9378 << 0x18)
  t895 = (extract<31:0>(v9346) | v9389)
  t896 = (v9378 << 0x19)
  t897 = (extract<31:0>(v9405) | v9414)
  t898 = (v9397 & 0xfffffff)
  t899 = (v9422 & 0xe7dcf58)
  t900 = (v9239 - v9231)
  t901 = ((v9397 + 0x73ee7ac) + zext<?>(v9450))
  t902 = (v9456 & 0xfffffff)
  t903 = (v9456 - extract<31:0>(v9270))
  t904 = (v9475 - v9440)
  t905 = (0xfffffff & v9484)
  t906 = (v9378 >> 0x4)
  t907 = (v9378 >> 0x3)
  t908 = (v9440 | extract<31:0>(v9270))
  t909 = -(v9540)
  t910 = (v9548 & 0xfffffff)
  t911 = (v9493 - v9467)
  t912 = (v9467 - v9432)
  t913 = (((extract<7:0>(v9517) + zext<?>(v9599)) - (((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) | ((((~(v9264) & ~(v9268)) == 1) ? 0x1 : 0x0) & ((v9562 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9525) & 0x68))) + 0xb4)
  t914 = zext<?>(v9638)
  t915 = extract<63:56>(v9649)
  t916 = extract<55:48>(v9649)
  t917 = extract<47:40>(v9649)
  t918 = extract<39:32>(v9649)
  t919 = extract<31:24>(v9649)
  t920 = extract<23:16>(v9649)
  t921 = extract<15:8>(v9649)
  t922 = extract<63:56>(v9744)
  t923 = extract<55:48>(v9744)
  t924 = extract<47:40>(v9744)
  t925 = extract<39:32>(v9744)
  t926 = extract<31:24>(v9744)
  t927 = extract<23:16>(v9744)
  t928 = extract<15:8>(v9744)
  t929 = extract<63:56>(v9991)
  t930 = extract<55:48>(v9991)
  t931 = extract<47:40>(v9991)
  t932 = extract<39:32>(v9991)
  t933 = extract<31:24>(v9991)
  t934 = extract<23:16>(v9991)
  t935 = extract<15:8>(v9991)
  t936 = (v10086 - v10093)
  t937 = extract<63:56>(v10129)
  t938 = extract<55:48>(v10129)
  t939 = extract<47:40>(v10129)
  t940 = extract<39:32>(v10129)
  t941 = extract<31:24>(v10129)
  t942 = extract<23:16>(v10129)
  t943 = extract<15:8>(v10129)
  t944 = extract<63:56>(v10142)
  t945 = extract<55:48>(v10142)
  t946 = extract<47:40>(v10142)
  t947 = extract<39:32>(v10142)
  t948 = extract<31:24>(v10142)
  t949 = extract<23:16>(v10142)
  t950 = extract<15:8>(v10142)
  t951 = extract<63:56>(v10157)
  t952 = extract<55:48>(v10157)
  t953 = extract<47:40>(v10157)
  t954 = extract<39:32>(v10157)
  t955 = extract<31:24>(v10157)
  t956 = extract<23:16>(v10157)
  t957 = extract<15:8>(v10157)
  t958 = extract<63:56>(v10170)
  t959 = extract<55:48>(v10170)
  t960 = extract<47:40>(v10170)
  t961 = extract<39:32>(v10170)
  t962 = extract<31:24>(v10170)
  t963 = extract<23:16>(v10170)
  t964 = extract<15:8>(v10170)
  t965 = extract<63:56>(v10183)
  t966 = extract<55:48>(v10183)
  t967 = extract<47:40>(v10183)
  t968 = extract<39:32>(v10183)
  t969 = extract<31:24>(v10183)
  t970 = extract<23:16>(v10183)
  t971 = extract<15:8>(v10183)
  t972 = extract<63:56>(v10196)
  t973 = extract<55:48>(v10196)
  t974 = extract<47:40>(v10196)
  t975 = extract<39:32>(v10196)
  t976 = extract<31:24>(v10196)
  t977 = extract<23:16>(v10196)
  t978 = extract<15:8>(v10196)
  t979 = extract<63:56>(v10211)
  t980 = extract<55:48>(v10211)
  t981 = extract<47:40>(v10211)
  t982 = extract<39:32>(v10211)
  t983 = extract<31:24>(v10211)
  t984 = extract<23:16>(v10211)
  t985 = extract<15:8>(v10211)
  t986 = (extract<31:0>(v10232) & extract<31:0>(v10033))
  t987 = extract<63:56>(v10275)
  t988 = extract<55:48>(v10275)
  t989 = extract<47:40>(v10275)
  t990 = extract<39:32>(v10275)
  t991 = extract<31:24>(v10274)
  t992 = extract<23:16>(v10274)
  t993 = extract<15:8>(v10274)
  t994 = extract<63:56>(v10958)
  t995 = extract<55:48>(v10958)
  t996 = extract<47:40>(v10958)
  t997 = extract<39:32>(v10958)
  t998 = extract<31:24>(v10958)
  t999 = extract<23:16>(v10958)
  t1000 = extract<15:8>(v10958)
  t1001 = (v11538 - v11545)
  t1002 = extract<63:56>(v11465)
  t1003 = extract<55:48>(v11465)
  t1004 = extract<47:40>(v11465)
  t1005 = extract<39:32>(v11465)
  t1006 = extract<31:24>(v11465)
  t1007 = extract<23:16>(v11465)
  t1008 = extract<15:8>(v11465)
  t1009 = extract<63:56>(v11711)
  t1010 = extract<55:48>(v11711)
  t1011 = extract<47:40>(v11711)
  t1012 = extract<39:32>(v11711)
  t1013 = extract<31:24>(v11711)
  t1014 = extract<23:16>(v11711)
  t1015 = extract<15:8>(v11711)
  t1016 = extract<63:56>(v11999)
  t1017 = extract<55:48>(v11999)
  t1018 = extract<47:40>(v11999)
  t1019 = extract<39:32>(v11999)
  t1020 = extract<31:24>(v11999)
  t1021 = extract<23:16>(v11999)
  t1022 = extract<15:8>(v11999)
  t1023 = extract<63:56>(v12046)
  t1024 = extract<55:48>(v12046)
  t1025 = extract<47:40>(v12046)
  t1026 = extract<39:32>(v12046)
  t1027 = extract<31:24>(v12046)
  t1028 = extract<23:16>(v12046)
  t1029 = extract<15:8>(v12046)
  t1030 = (extract<31:0>(v12167) & 0x80b61f)
  t1031 = (v12151 - v12135)
  t1032 = (extract<31:0>(v12160) + zext<?>(v12184))
  t1033 = (v12151 - v12199)
  t1034 = (v12190 - (v12174 + zext<?>(v12208)))
  t1035 = (v12214 + 0x8405b0f)
  t1036 = extract<63:56>(v12037)
  t1037 = extract<55:48>(v12037)
  t1038 = extract<47:40>(v12037)
  t1039 = extract<39:32>(v12037)
  t1040 = extract<31:24>(v12037)
  t1041 = extract<23:16>(v12037)
  t1042 = extract<15:8>(v12037)
  t1043 = extract<63:56>(v12260)
  t1044 = extract<55:48>(v12260)
  t1045 = extract<47:40>(v12260)
  t1046 = extract<39:32>(v12260)
  t1047 = extract<31:24>(v12260)
  t1048 = extract<23:16>(v12260)
  t1049 = extract<15:8>(v12260)
  t1050 = extract<31:0>(v12483)
  t1051 = (extract<31:0>(v12483) + zext<?>(v12502))
  t1052 = (v12508 - (v12492 + zext<?>(v12526)))
  t1053 = extract<63:56>(v12637)
  t1054 = extract<55:48>(v12637)
  t1055 = extract<47:40>(v12637)
  t1056 = extract<39:32>(v12637)
  t1057 = extract<31:24>(v12637)
  t1058 = extract<23:16>(v12637)
  t1059 = extract<15:8>(v12637)
  t1060 = extract<63:56>(v12674)
  t1061 = extract<55:48>(v12674)
  t1062 = extract<47:40>(v12674)
  t1063 = extract<39:32>(v12674)
  t1064 = extract<31:24>(v12674)
  t1065 = extract<23:16>(v12674)
  t1066 = extract<15:8>(v12674)
  t1067 = extract<63:56>(v12687)
  t1068 = extract<55:48>(v12687)
  t1069 = extract<47:40>(v12687)
  t1070 = extract<39:32>(v12687)
  t1071 = extract<31:24>(v12687)
  t1072 = extract<23:16>(v12687)
  t1073 = extract<15:8>(v12687)
  t1074 = extract<63:56>(v12360)
  t1075 = extract<55:48>(v12360)
  t1076 = extract<47:40>(v12360)
  t1077 = extract<39:32>(v12360)
  t1078 = extract<31:24>(v12360)
  t1079 = extract<23:16>(v12360)
  t1080 = extract<15:8>(v12360)
  t1081 = extract<63:56>(v12606)
  t1082 = extract<55:48>(v12606)
  t1083 = extract<47:40>(v12606)
  t1084 = extract<39:32>(v12606)
  t1085 = extract<31:24>(v12606)
  t1086 = extract<23:16>(v12606)
  t1087 = extract<15:8>(v12606)
  t1088 = extract<63:56>(v12784)
  t1089 = extract<55:48>(v12784)
  t1090 = extract<47:40>(v12784)
  t1091 = extract<39:32>(v12784)
  t1092 = extract<31:24>(v12784)
  t1093 = extract<23:16>(v12784)
  t1094 = extract<15:8>(v12784)
  t1095 = extract<63:56>(v12807)
  t1096 = extract<55:48>(v12807)
  t1097 = extract<47:40>(v12807)
  t1098 = extract<39:32>(v12807)
  t1099 = extract<31:24>(v12807)
  t1100 = extract<23:16>(v12807)
  t1101 = extract<15:8>(v12807)
  t1102 = extract<63:56>(v12921)
  t1103 = extract<55:48>(v12921)
  t1104 = extract<47:40>(v12921)
  t1105 = extract<39:32>(v12921)
  t1106 = extract<31:24>(v12921)
  t1107 = extract<23:16>(v12921)
  t1108 = extract<15:8>(v12921)
  t1109 = extract<63:56>(v13032)
  t1110 = extract<55:48>(v13032)
  t1111 = extract<47:40>(v13032)
  t1112 = extract<39:32>(v13032)
  t1113 = extract<31:24>(v13032)
  t1114 = extract<23:16>(v13032)
  t1115 = extract<15:8>(v13032)
  t1116 = extract<63:56>(v13095)
  t1117 = extract<55:48>(v13095)
  t1118 = extract<47:40>(v13095)
  t1119 = extract<39:32>(v13095)
  t1120 = extract<31:24>(v13095)
  t1121 = extract<23:16>(v13095)
  t1122 = extract<15:8>(v13095)
  t1123 = extract<63:56>(v13164)
  t1124 = extract<55:48>(v13164)
  t1125 = extract<47:40>(v13164)
  t1126 = extract<39:32>(v13164)
  t1127 = extract<31:24>(v13164)
  t1128 = extract<23:16>(v13164)
  t1129 = extract<15:8>(v13164)
  t1130 = extract<63:56>(v13229)
  t1131 = extract<55:48>(v13229)
  t1132 = extract<47:40>(v13229)
  t1133 = extract<39:32>(v13229)
  t1134 = extract<31:24>(v13229)
  t1135 = extract<23:16>(v13229)
  t1136 = extract<63:56>(v13432)
  t1137 = extract<55:48>(v13432)
  t1138 = extract<47:40>(v13432)
  t1139 = extract<39:32>(v13432)
  t1140 = extract<31:24>(v13432)
  t1141 = extract<23:16>(v13432)
  t1142 = extract<15:8>(v13432)
  t1143 = extract<63:56>(v13440)
  t1144 = extract<55:48>(v13440)
  t1145 = extract<47:40>(v13440)
  t1146 = extract<39:32>(v13440)
  t1147 = extract<31:24>(v13440)
  t1148 = extract<23:16>(v13440)
  t1149 = extract<15:8>(v13440)
  t1150 = extract<63:56>(v13472)
  t1151 = extract<55:48>(v13472)
  t1152 = extract<47:40>(v13472)
  t1153 = extract<39:32>(v13472)
  t1154 = extract<31:24>(v13472)
  t1155 = extract<23:16>(v13472)
  t1156 = extract<15:8>(v13472)
  t1157 = extract<63:56>(v13470)
  t1158 = extract<55:48>(v13470)
  t1159 = extract<47:40>(v13470)
  t1160 = extract<39:32>(v13470)
  t1161 = extract<31:24>(v13470)
  t1162 = extract<23:16>(v13470)
  t1163 = extract<7:0>(v13618)
  t1164 = (0x2 * extract<7:0>(v13618))
  t1165 = (0x3 * extract<7:0>(v13618))
  t1166 = (0x4 * extract<7:0>(v13618))
  t1167 = (0x5 * extract<7:0>(v13618))
  t1168 = (0x6 * extract<7:0>(v13618))
  t1169 = (0x7 * extract<7:0>(v13618))
  t1170 = (0x8 * extract<7:0>(v13618))
  t1171 = (0x9 * extract<7:0>(v13618))
  t1172 = (0xa * extract<7:0>(v13618))
  t1173 = (0xb * extract<7:0>(v13618))
  t1174 = (0xc * extract<7:0>(v13618))
  t1175 = (0xd * extract<7:0>(v13618))
  t1176 = (0xe * extract<7:0>(v13618))
  t1177 = (0xf * extract<7:0>(v13618))
  t1178 = (0x10 * extract<7:0>(v13618))
  t1179 = (0x11 * extract<7:0>(v13618))
  t1180 = (0x12 * extract<7:0>(v13618))
  t1181 = (0x13 * extract<7:0>(v13618))
  t1182 = (0x14 * extract<7:0>(v13618))
  t1183 = (0x15 * extract<7:0>(v13618))
  t1184 = (0x16 * extract<7:0>(v13618))
  t1185 = (0x17 * extract<7:0>(v13618))
  t1186 = (0x18 * extract<7:0>(v13618))
  t1187 = (0x19 * extract<7:0>(v13618))
  t1188 = (0x1a * extract<7:0>(v13618))
  t1189 = (0x1b * extract<7:0>(v13618))
  t1190 = (0x1c * extract<7:0>(v13618))
  t1191 = (0x1d * extract<7:0>(v13618))
  t1192 = (0x1e * extract<7:0>(v13618))
  t1193 = (0x1f * extract<7:0>(v13618))
  t1194 = (0x20 * extract<7:0>(v13618))
  t1195 = (0x21 * extract<7:0>(v13618))
  t1196 = (0x22 * extract<7:0>(v13618))
  t1197 = (0x23 * extract<7:0>(v13618))
  t1198 = (0x24 * extract<7:0>(v13618))
  t1199 = (0x25 * extract<7:0>(v13618))
  t1200 = (0x26 * extract<7:0>(v13618))
  t1201 = (0x27 * extract<7:0>(v13618))
  t1202 = (0x28 * extract<7:0>(v13618))
  t1203 = (0x29 * extract<7:0>(v13618))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef0f6e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d494d1: mov rbp, rsp
    rbp = v2774;

    // 0x141d494db: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d494e3: mov r8, qword ptr [r12 + 0x199]
    r8 = v2735;

    // 0x141d4951c: mov r10, rdx
    r10 = v2845;

    // 0x141d49531: mov r9, rcx
    r9 = v2826;

    // 0x141d49545: mov rdx, rcx
    rdx = v2885;

    // 0x141d49558: imul rsi, rax
    rsi = v2905;

    // 0x141d4958a: imul rdx, rax
    rdx = v2974;

    // 0x141d495e9: mov rdi, rdx
    rdi = v3053;

    // 0x141d495fd: add rsi, rax
    rsi = v3015;

    // 0x141d49614: mov r11, r10
    r11 = v2847;

    // 0x141d4962b: sub rcx, rax
    rcx = v3160;

    // 0x141d4963b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141d49651: add rsi, rax
    rsi = v3203;

    // 0x141d49654: add rsi, rdx
    rsi = v3211;

    // 0x141d49690: add rdx, rax
    rdx = v3240;

    // 0x141d496b4: mov r8, rcx
    r8 = v3327;

    // 0x141d496b7: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141d496c4: mov rcx, r12
    rcx = v3337;

    // 0x141d496ca: mov rax, r12
    rax = v3337;

    // 0x141d496df: mov rdi, r15
    rdi = v3377;

    // 0x141d496ed: mov r9, r10
    r9 = v3390;

    // 0x141d496fb: add r9, r13
    r9 = v3403;

    // 0x141d496fe: mov rsi, r9
    rsi = v3407;

    // 0x141d49701: add r9, rdi
    r9 = v3383;

    // 0x141d4977c: mov rcx, r8
    rcx = v3449;

    // 0x141d4982b: add rdx, qword ptr [rbp - 0x10]
    rdx = v3919;

    // 0x141d4982f: mov rax, rsi
    rax = v3901;

    // 0x141d49854: add rax, rcx
    rax = v3957;

    // 0x141d4985b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2673;

    // 0x141d4985f: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x141d49870: mov rsi, rcx
    rsi = v3990;

    // 0x141d49873: mov r10, rcx
    r10 = v3990;

    // 0x141d49876: xor rsi, rax
    rsi = t1;

    // 0x141d49879: imul rsi, rax
    rsi = t2;

    // 0x141d4987d: mov rcx, rsi
    rcx = v4005;

    // 0x141d49880: shr rcx, 0x3c
    rcx = t3;

    // 0x141d49884: mov rdx, rsi
    rdx = v4005;

    // 0x141d49887: shr rdx, 0x20
    rdx = t4;

    // 0x141d4988b: shr rdx, cl
    rdx = t5;

    // 0x141d49898: mov r8, r10
    r8 = v3996;

    // 0x141d4989b: xor r8, rdi
    r8 = t6;

    // 0x141d4989e: imul r8, rdi
    r8 = t7;

    // 0x141d498a2: mov rcx, r8
    rcx = v4045;

    // 0x141d498a5: shr rcx, 0x3c
    rcx = t8;

    // 0x141d498a9: mov r9, r8
    r9 = v4045;

    // 0x141d498ac: shr r9, 0x20
    r9 = t9;

    // 0x141d498b0: shr r9, cl
    r9 = t10;

    // 0x141d498b3: xor rdx, rsi
    rdx = t11;

    // 0x141d498b6: imul rdx, rax
    rdx = t12;

    // 0x141d498ba: xor r9, r8
    r9 = t13;

    // 0x141d498bd: imul r9, rdi
    r9 = t14;

    // 0x141d498cb: mov rdi, r10
    rdi = v3996;

    // 0x141d498ce: xor rdi, rsi
    rdi = t15;

    // 0x141d498d1: imul rdi, rsi
    rdi = t16;

    // 0x141d498d5: mov rcx, rdi
    rcx = v4107;

    // 0x141d498d8: shr rcx, 0x3c
    rcx = t17;

    // 0x141d498dc: mov rax, rdi
    rax = v4107;

    // 0x141d498df: shr rax, 0x20
    rax = t18;

    // 0x141d498e3: shr rax, cl
    rax = t19;

    // 0x141d498e6: xor rax, rdi
    rax = t20;

    // 0x141d498e9: imul rax, rsi
    rax = t21;

    // 0x141d498ed: xor rax, rdx
    rax = t22;

    // 0x141d498fa: mov rdi, r10
    rdi = v3996;

    // 0x141d498fd: mov r11, r10
    r11 = v3996;

    // 0x141d49904: xor rdi, rsi
    rdi = t23;

    // 0x141d49907: imul rdi, rsi
    rdi = t24;

    // 0x141d4990b: mov rcx, rdi
    rcx = v4178;

    // 0x141d4990e: shr rcx, 0x3c
    rcx = t25;

    // 0x141d49912: mov r8, rdi
    r8 = v4178;

    // 0x141d49915: shr r8, 0x20
    r8 = t26;

    // 0x141d49919: shr r8, cl
    r8 = t27;

    // 0x141d49926: xor rcx, rax
    rcx = t28;

    // 0x141d49929: xor r8, rdi
    r8 = t29;

    // 0x141d4992c: imul r8, rsi
    r8 = t30;

    // 0x141d49930: xor r8, rdx
    r8 = t31;

    // 0x141d4993d: xor rax, r8
    rax = t32;

    // 0x141d49940: xor r9, rdx
    r9 = t33;

    // 0x141d49954: add r10, r9
    r10 = t34;

    // 0x141d49959: or rax, rcx
    rax = t35;

    // 0x141d4995c: sete dil
    rdi = t36;

    // 0x141d4996a: mov rsi, r11
    rsi = v4158;

    // 0x141d4996d: xor rsi, rax
    rsi = t37;

    // 0x141d49970: imul rsi, rax
    rsi = t38;

    // 0x141d49974: mov rcx, rsi
    rcx = v4298;

    // 0x141d49977: shr rcx, 0x3c
    rcx = t39;

    // 0x141d4997b: mov r8, rsi
    r8 = v4298;

    // 0x141d4997e: shr r8, 0x20
    r8 = t40;

    // 0x141d49982: shr r8, cl
    r8 = t41;

    // 0x141d49985: xor r8, rsi
    r8 = t42;

    // 0x141d49988: imul r8, rax
    r8 = t43;

    // 0x141d4998c: xor r8, rdx
    r8 = t44;

    // 0x141d4999e: mov cl, byte ptr [rbx + 0x198]
    rcx = t45;

    // 0x141d499a7: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x141d499b1: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x141d499b9: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141d499c5: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141d499d0: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x141d499de: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x141d499e9: mov rcx, qword ptr [rbx + 0x100]
    rcx = v2055;

    // 0x141d499f4: mov r12, qword ptr [rbx + 0x158]
    r12 = v2059;

    // 0x141d499fb: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x141d49a10: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2936;

    // 0x141d49a18: sete dl
    rdx = t46;

    // 0x141d49a1b: mov rbx, rdx
    rbx = v4482;

    // 0x141d49a28: mov rsi, r11
    rsi = v4407;

    // 0x141d49a32: mov rcx, rsi
    rcx = v4497;

    // 0x141d49a39: mov rax, rsi
    rax = v4497;

    // 0x141d49a43: and ebx, edi
    rbx = t47;

    // 0x141d49a5a: mov rsi, r11
    rsi = v4407;

    // 0x141d49a64: mov rcx, rsi
    rcx = v4567;

    // 0x141d49a6b: mov rdi, rsi
    rdi = v4567;

    // 0x141d49a8c: mov r14, rcx
    r14 = v4616;

    // 0x141d49aa0: mov rdi, r11
    rdi = v4407;

    // 0x141d49aaa: mov rcx, rdi
    rcx = v4647;

    // 0x141d49ab1: mov rdx, rdi
    rdx = v4647;

    // 0x141d49acf: mov rdi, r11
    rdi = v4407;

    // 0x141d49ad2: mov r8, r11
    r8 = v4407;

    // 0x141d49ae3: mov rcx, rdi
    rcx = v4718;

    // 0x141d49aea: mov r11, rdi
    r11 = v4718;

    // 0x141d49b01: mov r15, rcx
    r15 = v4749;

    // 0x141d49b22: mov rsi, rcx
    rsi = v4789;

    // 0x141d49b2c: imul r10, rbx
    r10 = t48;

    // 0x141d49b30: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3053;

    // 0x141d49b36: mov rbx, qword ptr [rbp - 0x98]
    rbx = v2798;

    // 0x141d49b49: sub rdx, r10
    rdx = t49;

    // 0x141d49b5a: mov rcx, r15
    rcx = v4756;

    // 0x141d49b6d: mov r14, rcx
    r14 = v4873;

    // 0x141d49b7e: mov rdi, r8
    rdi = v4698;

    // 0x141d49b88: mov rcx, rdi
    rcx = v4904;

    // 0x141d49b8f: mov r11, rdi
    r11 = v4904;

    // 0x141d49ba3: add rdx, r10
    rdx = v4809;

    // 0x141d49ba6: sub r11, rdx
    r11 = t50;

    // 0x141d49bb3: add r10, r11
    r10 = t51;

    // 0x141d49bba: add r10, rdx
    r10 = v4951;

    // 0x141d49bc7: mov rdi, r9
    rdi = v4480;

    // 0x141d49bca: xor rdi, rsi
    rdi = v4989;

    // 0x141d49bd1: mov rcx, rdi
    rcx = v5000;

    // 0x141d49bd8: mov rdx, rdi
    rdx = v5000;

    // 0x141d49bec: mov r15, r9
    r15 = v4480;

    // 0x141d49bef: xor r15, r11
    r15 = v5029;

    // 0x141d49bf6: mov rcx, r15
    rcx = v5040;

    // 0x141d49bfd: mov rax, r15
    rax = v5040;

    // 0x141d49c2f: mov rdi, r9
    rdi = v4480;

    // 0x141d49c32: xor rdi, rdx
    rdi = v5107;

    // 0x141d49c39: mov rcx, rdi
    rcx = v5118;

    // 0x141d49c40: mov r11, rdi
    r11 = v5118;

    // 0x141d49c63: mov r14, rbx
    r14 = v4817;

    // 0x141d49c66: mov r8, qword ptr [rbp - 0x20]
    r8 = v2847;

    // 0x141d49c77: sub rdi, r10
    rdi = t52;

    // 0x141d49c98: mov r11, r9
    r11 = v4480;

    // 0x141d49ca2: xor r11, rsi
    r11 = v5223;

    // 0x141d49ca9: mov rcx, r11
    rcx = v5245;

    // 0x141d49cb0: mov r15, r11
    r15 = v5245;

    // 0x141d49cda: mov r8, rsi
    r8 = v5316;

    // 0x141d49ce7: mov r11, r9
    r11 = v4480;

    // 0x141d49cea: xor r11, rsi
    r11 = v5320;

    // 0x141d49cf1: mov rcx, r11
    rcx = v5331;

    // 0x141d49cf8: mov rbx, r11
    rbx = v5331;

    // 0x141d49d08: mov r9, r8
    r9 = v5362;

    // 0x141d49d23: mov rdx, rbx
    rdx = v5393;

    // 0x141d49d26: sub rdx, r10
    rdx = t53;

    // 0x141d49d29: sub rdx, rdi
    rdx = v5413;

    // 0x141d49d3d: mov r8, r12
    r8 = v4461;

    // 0x141d49d40: xor r12, r11
    r12 = t54;

    // 0x141d49d43: imul r12, r11
    r12 = t55;

    // 0x141d49d47: mov rcx, r12
    rcx = v5451;

    // 0x141d49d4a: shr rcx, 0x3c
    rcx = t56;

    // 0x141d49d4e: mov rax, r12
    rax = v5451;

    // 0x141d49d51: shr rax, 0x20
    rax = t57;

    // 0x141d49d55: shr rax, cl
    rax = t58;

    // 0x141d49d62: add rsi, rdx
    rsi = t59;

    // 0x141d49d65: xor rax, r12
    rax = t60;

    // 0x141d49d68: imul rax, r11
    rax = t61;

    // 0x141d49d76: mov r12, r8
    r12 = v5442;

    // 0x141d49d79: xor r12, r11
    r12 = t62;

    // 0x141d49d7c: imul r12, r11
    r12 = t63;

    // 0x141d49d80: mov rcx, r12
    rcx = v5512;

    // 0x141d49d83: shr rcx, 0x3c
    rcx = t64;

    // 0x141d49d87: mov rdx, r12
    rdx = v5512;

    // 0x141d49d8a: shr rdx, 0x20
    rdx = t65;

    // 0x141d49d8e: shr rdx, cl
    rdx = t66;

    // 0x141d49d91: xor rdx, r12
    rdx = t67;

    // 0x141d49d94: imul rdx, r11
    rdx = t68;

    // 0x141d49d98: xor rdx, rax
    rdx = t69;

    // 0x141d49da5: mov r12, r8
    r12 = v5442;

    // 0x141d49da8: xor r12, r11
    r12 = t70;

    // 0x141d49dab: imul r12, r11
    r12 = t71;

    // 0x141d49daf: mov rcx, r12
    rcx = v5570;

    // 0x141d49db2: shr rcx, 0x3c
    rcx = t72;

    // 0x141d49db6: mov r13, r12
    r13 = v5570;

    // 0x141d49db9: shr r13, 0x20
    r13 = t73;

    // 0x141d49dbd: shr r13, cl
    r13 = t74;

    // 0x141d49dca: xor rcx, rdx
    rcx = t75;

    // 0x141d49dcd: xor r13, r12
    r13 = t76;

    // 0x141d49dd0: imul r13, r11
    r13 = t77;

    // 0x141d49dd4: xor r13, rax
    r13 = t78;

    // 0x141d49de1: xor r11, r13
    r11 = t79;

    // 0x141d49deb: mov r15, qword ptr [rbp - 0x18]
    r15 = v2826;

    // 0x141d49df6: add r13, r10
    r13 = v4981;

    // 0x141d49e03: sub rdx, r13
    rdx = t80;

    // 0x141d49e12: or r11, rcx
    r11 = t81;

    // 0x141d49e1f: mov r11, qword ptr [rbp - 0x30]
    r11 = v2994;

    // 0x141d49e2b: sete r11b
    r11 = t82;

    // 0x141d49e39: mov r14, r8
    r14 = v5442;

    // 0x141d49e3c: mov rdi, r8
    rdi = v5442;

    // 0x141d49e3f: xor r14, r12
    r14 = t83;

    // 0x141d49e42: imul r14, r12
    r14 = t84;

    // 0x141d49e46: mov rcx, r14
    rcx = v5726;

    // 0x141d49e49: shr rcx, 0x3c
    rcx = t85;

    // 0x141d49e4d: mov rbx, r14
    rbx = v5726;

    // 0x141d49e50: shr rbx, 0x20
    rbx = t86;

    // 0x141d49e54: shr rbx, cl
    rbx = t87;

    // 0x141d49e61: mov r8, qword ptr [rbp - 0x50]
    r8 = v3219;

    // 0x141d49e65: mov r9, qword ptr [rbp - 0x48]
    r9 = v3969;

    // 0x141d49e70: xor rbx, r14
    rbx = t88;

    // 0x141d49e73: imul rbx, r12
    rbx = t89;

    // 0x141d49e77: xor rbx, rax
    rbx = t90;

    // 0x141d49e8d: sete r8b
    r8 = t91;

    // 0x141d49ea9: mov rbx, rdi
    rbx = v5717;

    // 0x141d49eac: xor rbx, r11
    rbx = t92;

    // 0x141d49eaf: imul rbx, r11
    rbx = t93;

    // 0x141d49eb3: mov rcx, rbx
    rcx = v5842;

    // 0x141d49eb6: shr rcx, 0x3c
    rcx = t94;

    // 0x141d49eba: mov r14, rbx
    r14 = v5842;

    // 0x141d49ebd: shr r14, 0x20
    r14 = t95;

    // 0x141d49ec1: shr r14, cl
    r14 = t96;

    // 0x141d49ec4: xor r14, rbx
    r14 = t97;

    // 0x141d49ec7: imul r14, r11
    r14 = t98;

    // 0x141d49ecb: xor r14, rax
    r14 = t99;

    // 0x141d49ece: sub r14, r10
    r14 = t100;

    // 0x141d49ed1: sub r14, qword ptr [rbp - 0xb8]
    r14 = v5889;

    // 0x141d49ed8: sub r14, rsi
    r14 = v5897;

    // 0x141d49edb: sub r14, rdx
    r14 = v5905;

    // 0x141d49ee8: add rax, r14
    rax = t101;

    // 0x141d49eeb: add r13, qword ptr [rbp - 0xa8]
    r13 = t102;

    // 0x141d49ef2: add r13, rdx
    r13 = v5931;

    // 0x141d49eff: add rcx, r13
    rcx = t103;

    // 0x141d49f06: mov r9, r8
    r9 = v5813;

    // 0x141d49f09: add rcx, rax
    rcx = v5949;

    // 0x141d49f1a: mov r13, qword ptr [rbp - 0x98]
    r13 = v2798;

    // 0x141d49f31: mov r8, qword ptr [rbp - 0x60]
    r8 = v3996;

    // 0x141d49f35: mov r10, qword ptr [rbp - 0x68]
    r10 = v4381;

    // 0x141d49f39: sub r10, r8
    r10 = t104;

    // 0x141d49f3c: mov r14, qword ptr [rbp - 0x28]
    r14 = v4527;

    // 0x141d49f40: mov rsi, r14
    rsi = v6015;

    // 0x141d49f43: imul rsi, r10
    rsi = t105;

    // 0x141d49f47: add r8, rsi
    r8 = t106;

    // 0x141d49f4a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4873;

    // 0x141d49f4e: or rcx, qword ptr [rbp - 0xa0]
    rcx = v4836;

    // 0x141d49f55: xor rax, rdi
    rax = t107;

    // 0x141d49f58: sub rax, r8
    rax = t108;

    // 0x141d49f5f: mov r11, rcx
    r11 = v6033;

    // 0x141d49f6f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4480;

    // 0x141d49f79: add rsi, rax
    rsi = v6019;

    // 0x141d49f7c: sub r10, rsi
    r10 = t109;

    // 0x141d49f7f: sub rdx, r8
    rdx = t110;

    // 0x141d49f82: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4435;

    // 0x141d49f86: sub rsi, r8
    rsi = t111;

    // 0x141d49f89: lea rcx, [r8 + rax]
    rcx = v6023;

    // 0x141d49f8d: sub rdx, rax
    rdx = v6114;

    // 0x141d49f90: sub rsi, rax
    rsi = v6124;

    // 0x141d49f93: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5197;

    // 0x141d49f9e: add rcx, rdx
    rcx = v6132;

    // 0x141d49fa1: mov r8, r10
    r8 = v6106;

    // 0x141d49fa4: sub r8, rdx
    r8 = v6164;

    // 0x141d49fa7: sub rsi, rdx
    rsi = v6142;

    // 0x141d49faa: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5362;

    // 0x141d49fb1: mov rax, rbx
    rax = v6182;

    // 0x141d49fb8: add rcx, rax
    rcx = v6156;

    // 0x141d49fbb: sub rsi, rax
    rsi = v6174;

    // 0x141d49fbe: sub r8, rax
    r8 = v6166;

    // 0x141d49fc1: mov r15, qword ptr [rbp - 0x20]
    r15 = v5670;

    // 0x141d49fc9: add rcx, rsi
    rcx = v6190;

    // 0x141d49fcc: sub r8, rsi
    r8 = v6206;

    // 0x141d49fd7: add r8, rcx
    r8 = v6220;

    // 0x141d49fe7: mov r8, qword ptr [rbp - 0x10]
    r8 = v4448;

    // 0x141d49feb: shl r8, cl
    r8 = t112;

    // 0x141d49fee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4394;

    // 0x141d49ff2: sub rcx, r8
    rcx = t113;

    // 0x141d49ff9: imul rcx, r14
    rcx = t114;

    // 0x141d4a00a: sub rdx, r8
    rdx = t115;

    // 0x141d4a00d: sub rdx, rcx
    rdx = t116;

    // 0x141d4a01a: add rax, rdx
    rax = t117;

    // 0x141d4a021: add rax, rcx
    rax = v6317;

    // 0x141d4a02e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5717;

    // 0x141d4a035: and rcx, r14
    rcx = t118;

    // 0x141d4a038: add rcx, rcx
    rcx = t119;

    // 0x141d4a045: lea r10, [r14 + rdx]
    r10 = t120;

    // 0x141d4a049: mov rsi, r10
    rsi = v6389;

    // 0x141d4a04c: sub r10, rcx
    r10 = t121;

    // 0x141d4a059: and rsi, r11
    rsi = t122;

    // 0x141d4a05c: mov rdi, r14
    rdi = v6370;

    // 0x141d4a05f: shr rdi, 0x24
    rdi = t123;

    // 0x141d4a063: shr r14, 0x23
    r14 = t124;

    // 0x141d4a067: and r14d, 0x80b61f
    r14 = t125;

    // 0x141d4a071: adc edi, 0
    rdi = t126;

    // 0x141d4a074: and r10, r11
    r10 = t127;

    // 0x141d4a07a: sbb edi, r14d
    rdi = t128;

    // 0x141d4a07d: add edi, 0x8405b0f
    rdi = t129;

    // 0x141d4a083: shl rdi, 0x24
    rdi = t130;

    // 0x141d4a087: mov rcx, r8
    rcx = v6289;

    // 0x141d4a08e: sub r10, r8
    r10 = t131;

    // 0x141d4a091: add r10, rdi
    r10 = t132;

    // 0x141d4a098: mov rdx, r10
    rdx = v6512;

    // 0x141d4a09b: sub rdx, rax
    rdx = t133;

    // 0x141d4a09e: mov r8, qword ptr [rbp - 0x38]
    r8 = v6298;

    // 0x141d4a0a2: sub r8, rax
    r8 = t134;

    // 0x141d4a0a5: add rax, rcx
    rax = t135;

    // 0x141d4a0a8: mov rcx, r12
    rcx = v6150;

    // 0x141d4a0af: add rax, rdx
    rax = v6551;

    // 0x141d4a0b2: sub r8, rdx
    r8 = v6543;

    // 0x141d4a0b5: mov r10, r9
    r10 = v5961;

    // 0x141d4a0b8: or r10, r15
    r10 = v6214;

    // 0x141d4a0bb: or r10, rbx
    r10 = v6182;

    // 0x141d4a0c6: add r8, rax
    r8 = v6565;

    // 0x141d4a104: mov r9, qword ptr [rbp - 0x90]
    r9 = v4480;

    // 0x141d4a10b: mov rbx, r9
    rbx = v6666;

    // 0x141d4a10e: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4409;

    // 0x141d4a115: or rbx, r15
    rbx = v6670;

    // 0x141d4a118: lea rdi, [r9 + r15]
    rdi = v6670;

    // 0x141d4a11c: mov r14, rdi
    r14 = v6679;

    // 0x141d4a125: mov rax, qword ptr [rbp - 0xf8]
    rax = v4422;

    // 0x141d4a12c: sub rsi, rax
    rsi = t136;

    // 0x141d4a134: mov rbx, r9
    rbx = v6666;

    // 0x141d4a13a: and r14, r11
    r14 = t137;

    // 0x141d4a141: shr r15, 0x24
    r15 = t138;

    // 0x141d4a148: or r12d, r15d
    r12 = t139;

    // 0x141d4a14e: adc r9d, r15d
    r9 = t140;

    // 0x141d4a157: sbb r9d, r12d
    r9 = t141;

    // 0x141d4a15a: shl r9, 0x24
    r9 = t142;

    // 0x141d4a15e: sub rdi, rax
    rdi = t143;

    // 0x141d4a161: sub rdi, rsi
    rdi = v6800;

    // 0x141d4a164: add rdi, r9
    rdi = t144;

    // 0x141d4a16b: mov r12, rcx
    r12 = v6559;

    // 0x141d4a16e: add rdi, rsi
    rdi = v6708;

    // 0x141d4a171: add rax, rdi
    rax = v6698;

    // 0x141d4a17b: add rdi, rax
    rdi = v6838;

    // 0x141d4a17e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4789;

    // 0x141d4a18c: mov r9, qword ptr [rbp - 0x80]
    r9 = v3337;

    // 0x141d4a190: mov rsi, r9
    rsi = v6875;

    // 0x141d4a193: mov al, byte ptr [rbp - 1]
    rax = t145;

    // 0x141d4a19c: mov r11, r13
    r11 = v5984;

    // 0x141d4a1a8: mov r14b, byte ptr [rbp - 2]
    r14 = t146;

    // 0x141d4a1b6: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x141d4a1ba: mov rax, qword ptr [rbp - 0x18]
    rax = v5963;

    // 0x141d4a1c1: mov rax, qword ptr [rbp - 0x68]
    rax = v6251;

    // 0x141d4a1d4: setne dil
    rdi = t147;

    // 0x141d4a1e2: mov r15, qword ptr [rbp - 0x28]
    r15 = v4527;

    // 0x141d4a1e6: imul rbx, r15
    rbx = t148;

    // 0x141d4a1f4: add r9, rbx
    r9 = t149;

    // 0x141d4a1ff: sub rbx, r9
    rbx = v6980;

    // 0x141d4a20c: add r13, rbx
    r13 = t150;

    // 0x141d4a214: or dil, r14b
    rdi = t147;

    // 0x141d4a217: and dil, cl
    rdi = t147;

    // 0x141d4a21a: mov r8, qword ptr [rbp - 0x10]
    r8 = v4448;

    // 0x141d4a21e: sub r8, qword ptr [rbp - 0x40]
    r8 = t151;

    // 0x141d4a226: mov rax, qword ptr [rbp - 0x100]
    rax = v4407;

    // 0x141d4a22d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4463;

    // 0x141d4a231: sub rcx, rax
    rcx = t152;

    // 0x141d4a238: mov r14, r15
    r14 = v6978;

    // 0x141d4a23b: imul r14, rcx
    r14 = t153;

    // 0x141d4a23f: add rax, r14
    rax = t154;

    // 0x141d4a250: sub rdx, rax
    rdx = t155;

    // 0x141d4a253: mov r10, qword ptr [rbp - 0x48]
    r10 = v6033;

    // 0x141d4a25b: or r10, r15
    r10 = v6978;

    // 0x141d4a25e: imul r10, r8
    r10 = t156;

    // 0x141d4a262: mov r11, qword ptr [rbp - 0x60]
    r11 = v6512;

    // 0x141d4a266: sub r11, r10
    r11 = t157;

    // 0x141d4a26d: mov r8, qword ptr [rbp - 0x30]
    r8 = v5698;

    // 0x141d4a271: sub r8, rax
    r8 = t158;

    // 0x141d4a274: sub r8, rdx
    r8 = v7157;

    // 0x141d4a27f: sub rbx, r13
    rbx = v6998;

    // 0x141d4a28c: add r8, rbx
    r8 = t159;

    // 0x141d4a29a: mov r15, qword ptr [rbp - 0x88]
    r15 = v5362;

    // 0x141d4a2a1: or rdi, r15
    rdi = v7217;

    // 0x141d4a2a4: mov r12, qword ptr [rbp - 0x80]
    r12 = v6889;

    // 0x141d4a2a8: imul rdi, r12
    rdi = v7228;

    // 0x141d4a2b2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3901;

    // 0x141d4a2b9: sub rdi, rsi
    rdi = v7250;

    // 0x141d4a2c1: add rsi, rdi
    rsi = v7260;

    // 0x141d4a2c4: sub r12, rdi
    r12 = v7242;

    // 0x141d4a2cc: add r12, rsi
    r12 = v7264;

    // 0x141d4a2cf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x141d4a2da: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6289;

    // 0x141d4a2de: add rdi, r10
    rdi = t160;

    // 0x141d4a2e1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7036;

    // 0x141d4a2e5: sub rsi, r10
    rsi = t161;

    // 0x141d4a2e8: add rdi, r11
    rdi = v7307;

    // 0x141d4a2eb: sub rsi, r11
    rsi = v7317;

    // 0x141d4a2ee: mov r10, qword ptr [rbp - 0x38]
    r10 = v6590;

    // 0x141d4a2f6: add rsi, rdi
    rsi = v7325;

    // 0x141d4a2f9: mov r12, rcx
    r12 = v7292;

    // 0x141d4a303: add rax, rdx
    rax = v7084;

    // 0x141d4a306: add rdx, r14
    rdx = v7080;

    // 0x141d4a309: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7059;

    // 0x141d4a30d: sub rsi, rdx
    rsi = t162;

    // 0x141d4a310: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7173;

    // 0x141d4a314: add rax, rcx
    rax = v7368;

    // 0x141d4a317: sub rsi, rcx
    rsi = v7386;

    // 0x141d4a31e: add rsi, rax
    rsi = v7396;

    // 0x141d4a329: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4243;

    // 0x141d4a330: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5393;

    // 0x141d4a337: sub rsi, rdx
    rsi = t163;

    // 0x141d4a344: add rax, rsi
    rax = t164;

    // 0x141d4a347: add rdx, qword ptr [rbp - 0xa8]
    rdx = t165;

    // 0x141d4a34e: mov rsi, rdx
    rsi = v7457;

    // 0x141d4a35b: add rdx, rsi
    rdx = t166;

    // 0x141d4a362: add rdx, rax
    rdx = v7469;

    // 0x141d4a377: mov rax, qword ptr [rbp - 0x28]
    rax = v4527;

    // 0x141d4a37b: imul rax, rdx
    rax = t167;

    // 0x141d4a37f: sub rbx, r8
    rbx = v7188;

    // 0x141d4a382: add rdx, rbx
    rdx = t168;

    // 0x141d4a389: sub rbx, rdx
    rbx = v7508;

    // 0x141d4a396: add rsi, rbx
    rsi = t169;

    // 0x141d4a39e: sub rbx, rsi
    rbx = v7528;

    // 0x141d4a3ab: add rdi, rbx
    rdi = t170;

    // 0x141d4a3b3: add rax, qword ptr [rbp - 0xb0]
    rax = t171;

    // 0x141d4a3ba: add rax, r9
    rax = v7572;

    // 0x141d4a3bd: add rax, r13
    rax = v7580;

    // 0x141d4a3c0: add rax, r8
    rax = v7588;

    // 0x141d4a3c3: add rax, rdx
    rax = v7596;

    // 0x141d4a3c6: add rax, rsi
    rax = v7604;

    // 0x141d4a3c9: add rax, rdi
    rax = v7612;

    // 0x141d4a3d6: add rcx, rax
    rcx = t172;

    // 0x141d4a3d9: add rcx, qword ptr [rbp - 0x18]
    rcx = t173;

    // 0x141d4a3e4: pop rbp
    rbp = v2057;

    // 0x1403eef1d: mov rsp, r12
    rsp = v7355;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6939;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6612;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6858;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7284;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7347;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7416;

    // 0x14027bf40: mov rax, rcx
    rax = v7672;

    // 0x14038d0a5: pop rax
    rax = t174;

    // 0x14038d0ae: pop rax
    rax = v7750;

    // 0x14038d0c9: pop rax
    rax = v7993;

    // 0x14038d18b: pop rbx
    rbx = v7722;

    // 0x14038d18c: pop rax
    rax = v8040;

    // 0x142728ab7: mov rax, qword ptr [r12]
    rax = v8389;

    // 0x141d494d1: mov rbp, rsp
    rbp = v8486;

    // 0x141d494db: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v8102;

    // 0x141d494e3: mov r8, qword ptr [r12 + 0x199]
    r8 = v8447;

    // 0x141d4951c: mov r10, rdx
    r10 = v8557;

    // 0x141d49531: mov r9, rcx
    r9 = v8538;

    // 0x141d49545: mov rdx, rcx
    rdx = v8597;

    // 0x141d49566: add r11, rsi
    r11 = v8629;

    // 0x141d49591: add rsi, rdx
    rsi = v8698;

    // 0x141d495e5: imul rsi, rdx
    rsi = v8786;

    // 0x141d495e9: mov rdi, rdx
    rdi = v8765;

    // 0x141d49610: imul rax, r10
    rax = v8838;

    // 0x141d49614: mov r11, r10
    r11 = v8559;

    // 0x141d4963b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v8027;

    // 0x141d49654: add rsi, rdx
    rsi = v8923;

    // 0x141d4968c: imul rdx, rdi
    rdx = v8989;

    // 0x141d496b4: mov r8, rcx
    r8 = v9039;

    // 0x141d496b7: mov r12, qword ptr [r12 + 0xf0]
    r12 = v8118;

    // 0x141d496c4: mov rcx, r12
    rcx = v9049;

    // 0x141d496c7: and rcx, rsi
    rcx = t175;

    // 0x141d496ca: mov rax, r12
    rax = v9049;

    // 0x141d496d1: shr rax, 0x1a
    rax = t176;

    // 0x141d496d5: and rax, rsi
    rax = t177;

    // 0x141d496d8: imul r15, rax, 0x225cee5
    r15 = t178;

    // 0x141d496df: mov rdi, r15
    rdi = v9089;

    // 0x141d496e2: shl rdi, 0x1a
    rdi = t179;

    // 0x141d496e6: imul r10, rcx, 0x355181
    r10 = t180;

    // 0x141d496ed: mov r9, r10
    r9 = v9102;

    // 0x141d496f0: shl r9, 0x1a
    r9 = t181;

    // 0x141d496f4: imul r13, rcx, 0x225cee5
    r13 = t182;

    // 0x141d496fb: add r9, r13
    r9 = t183;

    // 0x141d496fe: mov rsi, r9
    rsi = v9119;

    // 0x141d49701: add r9, rdi
    r9 = t184;

    // 0x141d49704: imul r8, r11
    r8 = v9047;

    // 0x141d49716: and rsi, r8
    rsi = t185;

    // 0x141d49719: and r8, r9
    r8 = t186;

    // 0x141d49722: mov edi, r9d
    rdi = t187;

    // 0x141d49725: and edi, r14d
    rdi = t188;

    // 0x141d49728: add edi, edi
    rdi = t189;

    // 0x141d4972a: add r14d, r9d
    r14 = t190;

    // 0x141d4972d: neg edi
    rdi = t191;

    // 0x141d4972f: add edi, r9d
    rdi = t192;

    // 0x141d49732: add edi, 0x7c8ba93
    rdi = t193;

    // 0x141d49738: mov r11d, r9d
    r11 = t194;

    // 0x141d49740: and r11d, ebx
    r11 = t195;

    // 0x141d49743: and r14d, ebx
    r14 = t196;

    // 0x141d49746: and edi, ebx
    rdi = t197;

    // 0x141d4974e: seta r9b
    r9 = t198;

    // 0x141d49752: imul eax, eax, 0x355181
    rax = t199;

    // 0x141d49758: imul ecx, ecx, 0x4ce
    rcx = t200;

    // 0x141d4975e: add ecx, eax
    rcx = t201;

    // 0x141d49760: shr r15, 0x1a
    r15 = t202;

    // 0x141d49764: add r15d, ecx
    r15 = t203;

    // 0x141d49767: shr r12, 0x34
    r12 = t204;

    // 0x141d4976b: imul eax, r12d, 0x225cee5
    rax = t205;

    // 0x141d49772: shr r10, 0x1a
    r10 = t206;

    // 0x141d49776: add r10d, eax
    r10 = t207;

    // 0x141d49779: add r10d, r15d
    r10 = t208;

    // 0x141d4977c: mov rcx, r8
    rcx = v9161;

    // 0x141d4977f: shr rcx, 0x1c
    rcx = t209;

    // 0x141d49789: seta r15b
    r15 = t210;

    // 0x141d49790: adc r15d, r10d
    r15 = t211;

    // 0x141d49793: mov eax, r15d
    rax = t211;

    // 0x141d49796: shl eax, 0x18
    rax = t212;

    // 0x141d49799: or ecx, eax
    rcx = t213;

    // 0x141d4979b: shr r8, 0x1b
    r8 = t214;

    // 0x141d4979f: mov eax, r15d
    rax = t211;

    // 0x141d497a2: shl eax, 0x19
    rax = t215;

    // 0x141d497a5: or r8d, eax
    r8 = t216;

    // 0x141d497a8: mov eax, ecx
    rax = t213;

    // 0x141d497aa: and eax, ebx
    rax = t217;

    // 0x141d497ac: and r8d, 0xe7dcf58
    r8 = t218;

    // 0x141d497b6: adc ecx, 0x73ee7ac
    rcx = t219;

    // 0x141d497bc: mov esi, ecx
    rsi = t219;

    // 0x141d497be: and esi, ebx
    rsi = t220;

    // 0x141d497c0: sub ecx, r9d
    rcx = t221;

    // 0x141d497c3: sub ecx, r8d
    rcx = t222;

    // 0x141d497c6: and ebx, ecx
    rbx = t223;

    // 0x141d497c8: shl rcx, 0x1c
    rcx = t224;

    // 0x141d497cc: or rdi, rcx
    rdi = t225;

    // 0x141d497cf: mov ecx, r15d
    rcx = t211;

    // 0x141d497d2: shr ecx, 4
    rcx = t226;

    // 0x141d497d5: shr r15d, 3
    r15 = t227;

    // 0x141d497d9: and r15b, 0x68
    r15 = t228;

    // 0x141d497dd: or r8d, r9d
    r8 = t229;

    // 0x141d497e0: neg r8d
    r8 = t230;

    // 0x141d497ea: sete r8b
    r8 = t231;

    // 0x141d497ee: and r9b, r8b
    r9 = t232;

    // 0x141d497f3: seta bl
    rbx = t233;

    // 0x141d497f6: or bl, r9b
    rbx = t234;

    // 0x141d497f9: or bl, r15b
    rbx = t235;

    // 0x141d497fe: adc cl, 0
    rcx = t236;

    // 0x141d4980b: and rsi, rdi
    rsi = t237;

    // 0x141d4980e: sub cl, bl
    rcx = t238;

    // 0x141d49810: add cl, 0xb4
    rcx = t239;

    // 0x141d49813: movzx eax, cl
    rax = t240;

    // 0x141d49816: shl rax, 0x38
    rax = t241;

    // 0x141d4981a: or rsi, rax
    rsi = t242;

    // 0x141d4982f: mov rax, rsi
    rax = v9649;

    // 0x141d49832: sub rax, rdx
    rax = t243;

    // 0x141d4983f: add rcx, rax
    rcx = t244;

    // 0x141d49854: add rax, rcx
    rax = v9705;

    // 0x141d4985b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8385;

    // 0x141d4985f: mov rcx, qword ptr [rbx + 0x88]
    rcx = v7692;

    // 0x141d49870: mov rsi, rcx
    rsi = v9738;

    // 0x141d49873: mov r10, rcx
    r10 = v9738;

    // 0x141d49876: xor rsi, rax
    rsi = t245;

    // 0x141d49879: imul rsi, rax
    rsi = t246;

    // 0x141d4987d: mov rcx, rsi
    rcx = v9753;

    // 0x141d49880: shr rcx, 0x3c
    rcx = t247;

    // 0x141d49884: mov rdx, rsi
    rdx = v9753;

    // 0x141d49887: shr rdx, 0x20
    rdx = t248;

    // 0x141d4988b: shr rdx, cl
    rdx = t249;

    // 0x141d49898: mov r8, r10
    r8 = v9744;

    // 0x141d4989b: xor r8, rdi
    r8 = t250;

    // 0x141d4989e: imul r8, rdi
    r8 = t251;

    // 0x141d498a2: mov rcx, r8
    rcx = v9793;

    // 0x141d498a5: shr rcx, 0x3c
    rcx = t252;

    // 0x141d498a9: mov r9, r8
    r9 = v9793;

    // 0x141d498ac: shr r9, 0x20
    r9 = t253;

    // 0x141d498b0: shr r9, cl
    r9 = t254;

    // 0x141d498b3: xor rdx, rsi
    rdx = t255;

    // 0x141d498b6: imul rdx, rax
    rdx = t256;

    // 0x141d498ba: xor r9, r8
    r9 = t257;

    // 0x141d498bd: imul r9, rdi
    r9 = t258;

    // 0x141d498cb: mov rdi, r10
    rdi = v9744;

    // 0x141d498ce: xor rdi, rsi
    rdi = t259;

    // 0x141d498d1: imul rdi, rsi
    rdi = t260;

    // 0x141d498d5: mov rcx, rdi
    rcx = v9855;

    // 0x141d498d8: shr rcx, 0x3c
    rcx = t261;

    // 0x141d498dc: mov rax, rdi
    rax = v9855;

    // 0x141d498df: shr rax, 0x20
    rax = t262;

    // 0x141d498e3: shr rax, cl
    rax = t263;

    // 0x141d498e6: xor rax, rdi
    rax = t264;

    // 0x141d498e9: imul rax, rsi
    rax = t265;

    // 0x141d498ed: xor rax, rdx
    rax = t266;

    // 0x141d498fa: mov rdi, r10
    rdi = v9744;

    // 0x141d498fd: mov r11, r10
    r11 = v9744;

    // 0x141d49904: xor rdi, rsi
    rdi = t267;

    // 0x141d49907: imul rdi, rsi
    rdi = t268;

    // 0x141d4990b: mov rcx, rdi
    rcx = v9926;

    // 0x141d4990e: shr rcx, 0x3c
    rcx = t269;

    // 0x141d49912: mov r8, rdi
    r8 = v9926;

    // 0x141d49915: shr r8, 0x20
    r8 = t270;

    // 0x141d49919: shr r8, cl
    r8 = t271;

    // 0x141d49926: xor rcx, rax
    rcx = t272;

    // 0x141d49929: xor r8, rdi
    r8 = t273;

    // 0x141d4992c: imul r8, rsi
    r8 = t274;

    // 0x141d49930: xor r8, rdx
    r8 = t275;

    // 0x141d4993d: xor rax, r8
    rax = t276;

    // 0x141d49940: xor r9, rdx
    r9 = t277;

    // 0x141d49954: add r10, r9
    r10 = t278;

    // 0x141d49959: or rax, rcx
    rax = t279;

    // 0x141d4995c: sete dil
    rdi = t280;

    // 0x141d4996a: mov rsi, r11
    rsi = v9906;

    // 0x141d4996d: xor rsi, rax
    rsi = t281;

    // 0x141d49970: imul rsi, rax
    rsi = t282;

    // 0x141d49974: mov rcx, rsi
    rcx = v10046;

    // 0x141d49977: shr rcx, 0x3c
    rcx = t283;

    // 0x141d4997b: mov r8, rsi
    r8 = v10046;

    // 0x141d4997e: shr r8, 0x20
    r8 = t284;

    // 0x141d49982: shr r8, cl
    r8 = t285;

    // 0x141d49985: xor r8, rsi
    r8 = t286;

    // 0x141d49988: imul r8, rax
    r8 = t287;

    // 0x141d4998c: xor r8, rdx
    r8 = t288;

    // 0x141d4999e: mov cl, byte ptr [rbx + 0x198]
    rcx = t289;

    // 0x141d499a7: mov rcx, qword ptr [rbx]
    rcx = v8422;

    // 0x141d499b1: mov rcx, qword ptr [rbx + 8]
    rcx = v7672;

    // 0x141d499b9: mov rcx, qword ptr [rbx + 0x30]
    rcx = v7678;

    // 0x141d499c1: mov r11, qword ptr [rbx + 0x48]
    r11 = v7682;

    // 0x141d499c5: mov rcx, qword ptr [rbx + 0x50]
    rcx = v7684;

    // 0x141d499d0: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v7702;

    // 0x141d499de: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v7706;

    // 0x141d499e9: mov rcx, qword ptr [rbx + 0x100]
    rcx = v7708;

    // 0x141d499f4: mov r12, qword ptr [rbx + 0x158]
    r12 = v7724;

    // 0x141d499fb: mov rcx, qword ptr [rbx + 0x170]
    rcx = v7728;

    // 0x141d49a10: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8648;

    // 0x141d49a18: sete dl
    rdx = t290;

    // 0x141d49a1b: mov rbx, rdx
    rbx = v10230;

    // 0x141d49a28: mov rsi, r11
    rsi = v10155;

    // 0x141d49a32: mov rcx, rsi
    rcx = v10245;

    // 0x141d49a39: mov rax, rsi
    rax = v10245;

    // 0x141d49a43: and ebx, edi
    rbx = t291;

    // 0x141d49a5a: mov rsi, r11
    rsi = v10155;

    // 0x141d49a64: mov rcx, rsi
    rcx = v10315;

    // 0x141d49a6b: mov rdi, rsi
    rdi = v10315;

    // 0x141d49a8c: mov r14, rcx
    r14 = v10364;

    // 0x141d49aa0: mov rdi, r11
    rdi = v10155;

    // 0x141d49aaa: mov rcx, rdi
    rcx = v10395;

    // 0x141d49ab1: mov rdx, rdi
    rdx = v10395;

    // 0x141d49acf: mov rdi, r11
    rdi = v10155;

    // 0x141d49ad2: mov r8, r11
    r8 = v10155;

    // 0x141d49ae3: mov rcx, rdi
    rcx = v10466;

    // 0x141d49aea: mov r11, rdi
    r11 = v10466;

    // 0x141d49b01: mov r15, rcx
    r15 = v10497;

    // 0x141d49b22: mov rsi, rcx
    rsi = v10537;

    // 0x141d49b2c: imul r10, rbx
    r10 = t292;

    // 0x141d49b30: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8765;

    // 0x141d49b36: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8510;

    // 0x141d49b49: sub rdx, r10
    rdx = t293;

    // 0x141d49b56: imul rdx, rcx
    rdx = v10576;

    // 0x141d49b5a: mov rcx, r15
    rcx = v10504;

    // 0x141d49b6d: mov r14, rcx
    r14 = v10621;

    // 0x141d49b7e: mov rdi, r8
    rdi = v10446;

    // 0x141d49b88: mov rcx, rdi
    rcx = v10652;

    // 0x141d49b8f: mov r11, rdi
    r11 = v10652;

    // 0x141d49ba3: add rdx, r10
    rdx = t294;

    // 0x141d49ba6: sub r11, rdx
    r11 = t295;

    // 0x141d49bb3: add r10, r11
    r10 = t296;

    // 0x141d49bba: add r10, rdx
    r10 = v10699;

    // 0x141d49bc7: mov rdi, r9
    rdi = v10228;

    // 0x141d49bca: xor rdi, rsi
    rdi = v10737;

    // 0x141d49bd1: mov rcx, rdi
    rcx = v10748;

    // 0x141d49bd8: mov rdx, rdi
    rdx = v10748;

    // 0x141d49bec: mov r15, r9
    r15 = v10228;

    // 0x141d49bef: xor r15, r11
    r15 = v10777;

    // 0x141d49bf6: mov rcx, r15
    rcx = v10788;

    // 0x141d49bfd: mov rax, r15
    rax = v10788;

    // 0x141d49c2f: mov rdi, r9
    rdi = v10228;

    // 0x141d49c32: xor rdi, rdx
    rdi = v10855;

    // 0x141d49c39: mov rcx, rdi
    rcx = v10866;

    // 0x141d49c40: mov r11, rdi
    r11 = v10866;

    // 0x141d49c63: mov r14, rbx
    r14 = v10565;

    // 0x141d49c66: mov r8, qword ptr [rbp - 0x20]
    r8 = v8559;

    // 0x141d49c77: sub rdi, r10
    rdi = t297;

    // 0x141d49c84: imul rdi, rdx
    rdi = v10937;

    // 0x141d49c98: mov r11, r9
    r11 = v10228;

    // 0x141d49ca2: xor r11, rsi
    r11 = v10971;

    // 0x141d49ca9: mov rcx, r11
    rcx = v10993;

    // 0x141d49cb0: mov r15, r11
    r15 = v10993;

    // 0x141d49cda: mov r8, rsi
    r8 = v11064;

    // 0x141d49ce7: mov r11, r9
    r11 = v10228;

    // 0x141d49cea: xor r11, rsi
    r11 = v11068;

    // 0x141d49cf1: mov rcx, r11
    rcx = v11079;

    // 0x141d49cf8: mov rbx, r11
    rbx = v11079;

    // 0x141d49d08: mov r9, r8
    r9 = v11110;

    // 0x141d49d23: mov rdx, rbx
    rdx = v11141;

    // 0x141d49d26: sub rdx, r10
    rdx = t298;

    // 0x141d49d29: sub rdx, rdi
    rdx = t299;

    // 0x141d49d3d: mov r8, r12
    r8 = v10209;

    // 0x141d49d40: xor r12, r11
    r12 = t300;

    // 0x141d49d43: imul r12, r11
    r12 = t301;

    // 0x141d49d47: mov rcx, r12
    rcx = v11199;

    // 0x141d49d4a: shr rcx, 0x3c
    rcx = t302;

    // 0x141d49d4e: mov rax, r12
    rax = v11199;

    // 0x141d49d51: shr rax, 0x20
    rax = t303;

    // 0x141d49d55: shr rax, cl
    rax = t304;

    // 0x141d49d62: add rsi, rdx
    rsi = t305;

    // 0x141d49d65: xor rax, r12
    rax = t306;

    // 0x141d49d68: imul rax, r11
    rax = t307;

    // 0x141d49d76: mov r12, r8
    r12 = v11190;

    // 0x141d49d79: xor r12, r11
    r12 = t308;

    // 0x141d49d7c: imul r12, r11
    r12 = t309;

    // 0x141d49d80: mov rcx, r12
    rcx = v11260;

    // 0x141d49d83: shr rcx, 0x3c
    rcx = t310;

    // 0x141d49d87: mov rdx, r12
    rdx = v11260;

    // 0x141d49d8a: shr rdx, 0x20
    rdx = t311;

    // 0x141d49d8e: shr rdx, cl
    rdx = t312;

    // 0x141d49d91: xor rdx, r12
    rdx = t313;

    // 0x141d49d94: imul rdx, r11
    rdx = t314;

    // 0x141d49d98: xor rdx, rax
    rdx = t315;

    // 0x141d49da5: mov r12, r8
    r12 = v11190;

    // 0x141d49da8: xor r12, r11
    r12 = t316;

    // 0x141d49dab: imul r12, r11
    r12 = t317;

    // 0x141d49daf: mov rcx, r12
    rcx = v11318;

    // 0x141d49db2: shr rcx, 0x3c
    rcx = t318;

    // 0x141d49db6: mov r13, r12
    r13 = v11318;

    // 0x141d49db9: shr r13, 0x20
    r13 = t319;

    // 0x141d49dbd: shr r13, cl
    r13 = t320;

    // 0x141d49dca: xor rcx, rdx
    rcx = t321;

    // 0x141d49dcd: xor r13, r12
    r13 = t322;

    // 0x141d49dd0: imul r13, r11
    r13 = t323;

    // 0x141d49dd4: xor r13, rax
    r13 = t324;

    // 0x141d49de1: xor r11, r13
    r11 = t325;

    // 0x141d49deb: mov r15, qword ptr [rbp - 0x18]
    r15 = v8538;

    // 0x141d49df2: lea r13, [rdi + rsi]
    r13 = v10958;

    // 0x141d49df6: add r13, r10
    r13 = t326;

    // 0x141d49e03: sub rdx, r13
    rdx = t327;

    // 0x141d49e12: or r11, rcx
    r11 = t328;

    // 0x141d49e1f: mov r11, qword ptr [rbp - 0x30]
    r11 = v8706;

    // 0x141d49e2b: sete r11b
    r11 = t329;

    // 0x141d49e39: mov r14, r8
    r14 = v11190;

    // 0x141d49e3c: mov rdi, r8
    rdi = v11190;

    // 0x141d49e3f: xor r14, r12
    r14 = t330;

    // 0x141d49e42: imul r14, r12
    r14 = t331;

    // 0x141d49e46: mov rcx, r14
    rcx = v11474;

    // 0x141d49e49: shr rcx, 0x3c
    rcx = t332;

    // 0x141d49e4d: mov rbx, r14
    rbx = v11474;

    // 0x141d49e50: shr rbx, 0x20
    rbx = t333;

    // 0x141d49e54: shr rbx, cl
    rbx = t334;

    // 0x141d49e61: mov r8, qword ptr [rbp - 0x50]
    r8 = v8931;

    // 0x141d49e65: mov r9, qword ptr [rbp - 0x48]
    r9 = v9717;

    // 0x141d49e70: xor rbx, r14
    rbx = t335;

    // 0x141d49e73: imul rbx, r12
    rbx = t336;

    // 0x141d49e77: xor rbx, rax
    rbx = t337;

    // 0x141d49e8d: sete r8b
    r8 = t338;

    // 0x141d49ea9: mov rbx, rdi
    rbx = v11465;

    // 0x141d49eac: xor rbx, r11
    rbx = t339;

    // 0x141d49eaf: imul rbx, r11
    rbx = t340;

    // 0x141d49eb3: mov rcx, rbx
    rcx = v11590;

    // 0x141d49eb6: shr rcx, 0x3c
    rcx = t341;

    // 0x141d49eba: mov r14, rbx
    r14 = v11590;

    // 0x141d49ebd: shr r14, 0x20
    r14 = t342;

    // 0x141d49ec1: shr r14, cl
    r14 = t343;

    // 0x141d49ec4: xor r14, rbx
    r14 = t344;

    // 0x141d49ec7: imul r14, r11
    r14 = t345;

    // 0x141d49ecb: xor r14, rax
    r14 = t346;

    // 0x141d49ece: sub r14, r10
    r14 = t347;

    // 0x141d49ed1: sub r14, qword ptr [rbp - 0xb8]
    r14 = t348;

    // 0x141d49ed8: sub r14, rsi
    r14 = v11645;

    // 0x141d49edb: sub r14, rdx
    r14 = v11653;

    // 0x141d49ee8: add rax, r14
    rax = t349;

    // 0x141d49eeb: add r13, qword ptr [rbp - 0xa8]
    r13 = t350;

    // 0x141d49ef2: add r13, rdx
    r13 = v11679;

    // 0x141d49eff: add rcx, r13
    rcx = t351;

    // 0x141d49f06: mov r9, r8
    r9 = v11561;

    // 0x141d49f09: add rcx, rax
    rcx = v11697;

    // 0x141d49f1a: mov r13, qword ptr [rbp - 0x98]
    r13 = v8510;

    // 0x141d49f31: mov r8, qword ptr [rbp - 0x60]
    r8 = v9744;

    // 0x141d49f35: mov r10, qword ptr [rbp - 0x68]
    r10 = v10129;

    // 0x141d49f39: sub r10, r8
    r10 = t352;

    // 0x141d49f3c: mov r14, qword ptr [rbp - 0x28]
    r14 = v10275;

    // 0x141d49f40: mov rsi, r14
    rsi = v11763;

    // 0x141d49f43: imul rsi, r10
    rsi = t353;

    // 0x141d49f47: add r8, rsi
    r8 = t354;

    // 0x141d49f4a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10621;

    // 0x141d49f4e: or rcx, qword ptr [rbp - 0xa0]
    rcx = v10584;

    // 0x141d49f55: xor rax, rdi
    rax = t355;

    // 0x141d49f58: sub rax, r8
    rax = t356;

    // 0x141d49f5b: imul rax, rcx
    rax = v11795;

    // 0x141d49f5f: mov r11, rcx
    r11 = v11781;

    // 0x141d49f6f: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10228;

    // 0x141d49f79: add rsi, rax
    rsi = t357;

    // 0x141d49f7c: sub r10, rsi
    r10 = t358;

    // 0x141d49f7f: sub rdx, r8
    rdx = t359;

    // 0x141d49f82: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10183;

    // 0x141d49f86: sub rsi, r8
    rsi = t360;

    // 0x141d49f89: lea rcx, [r8 + rax]
    rcx = t361;

    // 0x141d49f8d: sub rdx, rax
    rdx = t362;

    // 0x141d49f90: sub rsi, rax
    rsi = t363;

    // 0x141d49f93: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10945;

    // 0x141d49f9a: imul rdx, r12
    rdx = v11882;

    // 0x141d49f9e: add rcx, rdx
    rcx = t364;

    // 0x141d49fa1: mov r8, r10
    r8 = v11854;

    // 0x141d49fa4: sub r8, rdx
    r8 = t365;

    // 0x141d49fa7: sub rsi, rdx
    rsi = t366;

    // 0x141d49faa: mov rbx, qword ptr [rbp - 0x88]
    rbx = v11110;

    // 0x141d49fb1: mov rax, rbx
    rax = v11930;

    // 0x141d49fb8: add rcx, rax
    rcx = v11904;

    // 0x141d49fbb: sub rsi, rax
    rsi = v11922;

    // 0x141d49fbe: sub r8, rax
    r8 = v11914;

    // 0x141d49fc1: mov r15, qword ptr [rbp - 0x20]
    r15 = v11418;

    // 0x141d49fc9: add rcx, rsi
    rcx = v11938;

    // 0x141d49fcc: sub r8, rsi
    r8 = v11954;

    // 0x141d49fd7: add r8, rcx
    r8 = v11968;

    // 0x141d49fe7: mov r8, qword ptr [rbp - 0x10]
    r8 = v10196;

    // 0x141d49feb: shl r8, cl
    r8 = t367;

    // 0x141d49fee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10142;

    // 0x141d49ff2: sub rcx, r8
    rcx = t368;

    // 0x141d49ff9: imul rcx, r14
    rcx = t369;

    // 0x141d4a00a: sub rdx, r8
    rdx = t370;

    // 0x141d4a00d: sub rdx, rcx
    rdx = t371;

    // 0x141d4a01a: add rax, rdx
    rax = t372;

    // 0x141d4a01d: imul rax, r11
    rax = v12096;

    // 0x141d4a021: add rax, rcx
    rax = t373;

    // 0x141d4a02e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v11465;

    // 0x141d4a035: and rcx, r14
    rcx = t374;

    // 0x141d4a038: add rcx, rcx
    rcx = t375;

    // 0x141d4a045: lea r10, [r14 + rdx]
    r10 = t376;

    // 0x141d4a049: mov rsi, r10
    rsi = v12137;

    // 0x141d4a04c: sub r10, rcx
    r10 = t377;

    // 0x141d4a059: and rsi, r11
    rsi = t378;

    // 0x141d4a05c: mov rdi, r14
    rdi = v12118;

    // 0x141d4a05f: shr rdi, 0x24
    rdi = t379;

    // 0x141d4a063: shr r14, 0x23
    r14 = t380;

    // 0x141d4a067: and r14d, 0x80b61f
    r14 = t381;

    // 0x141d4a071: adc edi, 0
    rdi = t382;

    // 0x141d4a074: and r10, r11
    r10 = t383;

    // 0x141d4a07a: sbb edi, r14d
    rdi = t384;

    // 0x141d4a07d: add edi, 0x8405b0f
    rdi = t385;

    // 0x141d4a083: shl rdi, 0x24
    rdi = t386;

    // 0x141d4a087: mov rcx, r8
    rcx = v12037;

    // 0x141d4a08e: sub r10, r8
    r10 = t387;

    // 0x141d4a091: add r10, rdi
    r10 = t388;

    // 0x141d4a098: mov rdx, r10
    rdx = v12260;

    // 0x141d4a09b: sub rdx, rax
    rdx = t389;

    // 0x141d4a09e: mov r8, qword ptr [rbp - 0x38]
    r8 = v12046;

    // 0x141d4a0a2: sub r8, rax
    r8 = t390;

    // 0x141d4a0a5: add rax, rcx
    rax = t391;

    // 0x141d4a0a8: mov rcx, r12
    rcx = v11898;

    // 0x141d4a0ab: imul rdx, r12
    rdx = v12281;

    // 0x141d4a0af: add rax, rdx
    rax = t392;

    // 0x141d4a0b2: sub r8, rdx
    r8 = t393;

    // 0x141d4a0b5: mov r10, r9
    r10 = v11709;

    // 0x141d4a0b8: or r10, r15
    r10 = v11962;

    // 0x141d4a0bb: or r10, rbx
    r10 = v11930;

    // 0x141d4a0c6: add r8, rax
    r8 = v12313;

    // 0x141d4a104: mov r9, qword ptr [rbp - 0x90]
    r9 = v10228;

    // 0x141d4a10b: mov rbx, r9
    rbx = v12414;

    // 0x141d4a10e: mov r15, qword ptr [rbp - 0xf0]
    r15 = v10157;

    // 0x141d4a115: or rbx, r15
    rbx = v12418;

    // 0x141d4a118: lea rdi, [r9 + r15]
    rdi = v12418;

    // 0x141d4a11c: mov r14, rdi
    r14 = v12427;

    // 0x141d4a125: mov rax, qword ptr [rbp - 0xf8]
    rax = v10170;

    // 0x141d4a12c: sub rsi, rax
    rsi = t394;

    // 0x141d4a12f: imul rsi, qword ptr [rbp - 0x48]
    rsi = v12448;

    // 0x141d4a134: mov rbx, r9
    rbx = v12414;

    // 0x141d4a13a: and r14, r11
    r14 = t395;

    // 0x141d4a141: shr r15, 0x24
    r15 = t396;

    // 0x141d4a148: or r12d, r15d
    r12 = t397;

    // 0x141d4a14e: adc r9d, r15d
    r9 = t398;

    // 0x141d4a157: sbb r9d, r12d
    r9 = t399;

    // 0x141d4a15a: shl r9, 0x24
    r9 = t400;

    // 0x141d4a15e: sub rdi, rax
    rdi = t401;

    // 0x141d4a161: sub rdi, rsi
    rdi = t402;

    // 0x141d4a164: add rdi, r9
    rdi = t403;

    // 0x141d4a167: imul rdi, rcx
    rdi = v12564;

    // 0x141d4a16b: mov r12, rcx
    r12 = v12307;

    // 0x141d4a16e: add rdi, rsi
    rdi = t404;

    // 0x141d4a171: add rax, rdi
    rax = t405;

    // 0x141d4a174: neg rdi
    rdi = t406;

    // 0x141d4a17b: add rdi, rax
    rdi = v12586;

    // 0x141d4a17e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10537;

    // 0x141d4a18c: mov r9, qword ptr [rbp - 0x80]
    r9 = v9049;

    // 0x141d4a190: mov rsi, r9
    rsi = v12623;

    // 0x141d4a193: mov al, byte ptr [rbp - 1]
    rax = t407;

    // 0x141d4a196: mov sil, al
    rsi = t408;

    // 0x141d4a19c: mov r11, r13
    r11 = v11732;

    // 0x141d4a1a1: sub r9, rsi
    r9 = t409;

    // 0x141d4a1a8: mov r14b, byte ptr [rbp - 2]
    r14 = t410;

    // 0x141d4a1b6: mov r9, qword ptr [rbp - 0x70]
    r9 = v8385;

    // 0x141d4a1ba: mov rax, qword ptr [rbp - 0x18]
    rax = v11711;

    // 0x141d4a1c1: mov rax, qword ptr [rbp - 0x68]
    rax = v11999;

    // 0x141d4a1d4: setne dil
    rdi = t411;

    // 0x141d4a1e2: mov r15, qword ptr [rbp - 0x28]
    r15 = v10275;

    // 0x141d4a1e6: imul rbx, r15
    rbx = t412;

    // 0x141d4a1f4: add r9, rbx
    r9 = t413;

    // 0x141d4a1f7: imul r9, qword ptr [rbp - 0xa0]
    r9 = v12734;

    // 0x141d4a1ff: sub rbx, r9
    rbx = t414;

    // 0x141d4a20c: add r13, rbx
    r13 = t415;

    // 0x141d4a214: or dil, r14b
    rdi = t411;

    // 0x141d4a217: and dil, cl
    rdi = t416;

    // 0x141d4a21a: mov r8, qword ptr [rbp - 0x10]
    r8 = v10196;

    // 0x141d4a21e: sub r8, qword ptr [rbp - 0x40]
    r8 = t417;

    // 0x141d4a226: mov rax, qword ptr [rbp - 0x100]
    rax = v10155;

    // 0x141d4a22d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10211;

    // 0x141d4a231: sub rcx, rax
    rcx = t418;

    // 0x141d4a238: mov r14, r15
    r14 = v12726;

    // 0x141d4a23b: imul r14, rcx
    r14 = t419;

    // 0x141d4a23f: add rax, r14
    rax = t420;

    // 0x141d4a250: sub rdx, rax
    rdx = t421;

    // 0x141d4a253: mov r10, qword ptr [rbp - 0x48]
    r10 = v11781;

    // 0x141d4a257: imul rdx, r10
    rdx = v12864;

    // 0x141d4a25b: or r10, r15
    r10 = t422;

    // 0x141d4a25e: imul r10, r8
    r10 = t423;

    // 0x141d4a262: mov r11, qword ptr [rbp - 0x60]
    r11 = v12260;

    // 0x141d4a266: sub r11, r10
    r11 = t424;

    // 0x141d4a269: imul r11, r12
    r11 = v12891;

    // 0x141d4a26d: mov r8, qword ptr [rbp - 0x30]
    r8 = v11446;

    // 0x141d4a271: sub r8, rax
    r8 = t425;

    // 0x141d4a274: sub r8, rdx
    r8 = t426;

    // 0x141d4a277: imul r8, r12
    r8 = v12913;

    // 0x141d4a27f: sub rbx, r13
    rbx = v12746;

    // 0x141d4a28c: add r8, rbx
    r8 = t427;

    // 0x141d4a28f: imul r8, r12
    r8 = v12946;

    // 0x141d4a29a: mov r15, qword ptr [rbp - 0x88]
    r15 = v11110;

    // 0x141d4a2a1: or rdi, r15
    rdi = v12965;

    // 0x141d4a2a4: mov r12, qword ptr [rbp - 0x80]
    r12 = v12637;

    // 0x141d4a2a8: imul rdi, r12
    rdi = v12976;

    // 0x141d4a2ac: add rsi, rdi
    rsi = t428;

    // 0x141d4a2af: sub r12, rdi
    r12 = t429;

    // 0x141d4a2b2: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9649;

    // 0x141d4a2b9: sub rdi, rsi
    rdi = t430;

    // 0x141d4a2c1: add rsi, rdi
    rsi = v12982;

    // 0x141d4a2c4: sub r12, rdi
    r12 = v12990;

    // 0x141d4a2cc: add r12, rsi
    r12 = v13012;

    // 0x141d4a2cf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8385;

    // 0x141d4a2da: mov rdi, qword ptr [rbp - 0x40]
    rdi = v12037;

    // 0x141d4a2de: add rdi, r10
    rdi = t431;

    // 0x141d4a2e1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12784;

    // 0x141d4a2e5: sub rsi, r10
    rsi = t432;

    // 0x141d4a2e8: add rdi, r11
    rdi = t433;

    // 0x141d4a2eb: sub rsi, r11
    rsi = t434;

    // 0x141d4a2ee: mov r10, qword ptr [rbp - 0x38]
    r10 = v12338;

    // 0x141d4a2f6: add rsi, rdi
    rsi = v13073;

    // 0x141d4a2f9: mov r12, rcx
    r12 = v13040;

    // 0x141d4a303: add rax, rdx
    rax = t435;

    // 0x141d4a306: add rdx, r14
    rdx = t436;

    // 0x141d4a309: mov rsi, qword ptr [rbp - 0x78]
    rsi = v12807;

    // 0x141d4a30d: sub rsi, rdx
    rsi = t437;

    // 0x141d4a310: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12921;

    // 0x141d4a314: add rax, rcx
    rax = t438;

    // 0x141d4a317: sub rsi, rcx
    rsi = t439;

    // 0x141d4a31e: add rsi, rax
    rsi = v13144;

    // 0x141d4a329: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9991;

    // 0x141d4a330: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11141;

    // 0x141d4a337: sub rsi, rdx
    rsi = t440;

    // 0x141d4a344: add rax, rsi
    rax = t441;

    // 0x141d4a347: add rdx, qword ptr [rbp - 0xa8]
    rdx = t442;

    // 0x141d4a34e: mov rsi, rdx
    rsi = v13205;

    // 0x141d4a35b: add rdx, rsi
    rdx = t443;

    // 0x141d4a362: add rdx, rax
    rdx = v13217;

    // 0x141d4a377: mov rax, qword ptr [rbp - 0x28]
    rax = v10275;

    // 0x141d4a37b: imul rax, rdx
    rax = t444;

    // 0x141d4a37f: sub rbx, r8
    rbx = t445;

    // 0x141d4a382: add rdx, rbx
    rdx = t446;

    // 0x141d4a389: sub rbx, rdx
    rbx = v13256;

    // 0x141d4a396: add rsi, rbx
    rsi = t447;

    // 0x141d4a39e: sub rbx, rsi
    rbx = v13276;

    // 0x141d4a3ab: add rdi, rbx
    rdi = t448;

    // 0x141d4a3b3: add rax, qword ptr [rbp - 0xb0]
    rax = t449;

    // 0x141d4a3ba: add rax, r9
    rax = t450;

    // 0x141d4a3bd: add rax, r13
    rax = v13328;

    // 0x141d4a3c0: add rax, r8
    rax = t451;

    // 0x141d4a3c3: add rax, rdx
    rax = v13344;

    // 0x141d4a3c6: add rax, rsi
    rax = v13352;

    // 0x141d4a3c9: add rax, rdi
    rax = v13360;

    // 0x141d4a3d6: add rcx, rax
    rcx = t452;

    // 0x141d4a3d9: add rcx, qword ptr [rbp - 0x18]
    rcx = t453;

    // 0x141d4a3e4: pop rbp
    rbp = v7714;

    // 0x140413a05: mov rsp, r12
    rsp = v13103;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12687;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12360;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7682;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7684;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7692;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12606;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13032;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7706;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13095;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7710;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7714;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7716;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8115;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7724;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13164;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13426;

    // 0x14014ff7b: mov rax, rcx
    rax = v13420;

    // 0x14014ff88: mov r10, rsi
    r10 = v13554;

    // 0x14014ff8b: imul r10, r8
    r10 = t454;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13562;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t455;

    // 0x14014ff96: mov rcx, r10
    rcx = v13562;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t456;

    // 0x14014ff9d: shr rbx, cl
    rbx = t457;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13476;

    // 0x14014ffa3: xor rbx, r10
    rbx = t458;

    // 0x14014ffa6: imul rbx, r8
    rbx = t459;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t460;

    // 0x14014ffad: shl rax, 0x30
    rax = t461;

    // 0x14014ffb1: or rax, r9
    rax = t462;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t463;

    // 0x14014ffc9: neg rcx
    rcx = t464;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t465;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t466;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t467;

    // 0x14014fff8: imul rdx, rbx
    rdx = t468;

    // 0x140150003: sub r9, rdx
    r9 = t469;

    // 0x140150006: mov rdx, rax
    rdx = v13618;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t484;
    *(uint8_t*)0x7fff001fee96 = t485;
    *(uint8_t*)0x7fff001fee95 = t486;
    *(uint8_t*)0x7fff001fee94 = t487;
    *(uint8_t*)0x7fff001fee93 = t488;
    *(uint8_t*)0x7fff001fee92 = t489;
    *(uint8_t*)0x7fff001fee91 = t490;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t491;
    *(uint8_t*)0x7fff001feece = t492;
    *(uint8_t*)0x7fff001feecd = t493;
    *(uint8_t*)0x7fff001feecc = t494;
    *(uint8_t*)0x7fff001feecb = t495;
    *(uint8_t*)0x7fff001feeca = t496;
    *(uint8_t*)0x7fff001feec9 = t497;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t498;
    *(uint8_t*)0x7fff001fee26 = t499;
    *(uint8_t*)0x7fff001fee25 = t500;
    *(uint8_t*)0x7fff001fee24 = t501;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t505;
    *(uint8_t*)0x7fff001fef2e = t506;
    *(uint8_t*)0x7fff001fef2d = t507;
    *(uint8_t*)0x7fff001fef2c = t508;
    *(uint8_t*)0x7fff001fef2b = t509;
    *(uint8_t*)0x7fff001fef2a = t510;
    *(uint8_t*)0x7fff001fef29 = t511;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t512;
    *(uint8_t*)0x7fff001fef3e = t513;
    *(uint8_t*)0x7fff001fef3d = t514;
    *(uint8_t*)0x7fff001fef3c = t515;
    *(uint8_t*)0x7fff001fef3b = t516;
    *(uint8_t*)0x7fff001fef3a = t517;
    *(uint8_t*)0x7fff001fef39 = t518;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t519;
    *(uint8_t*)0x7fff001fef46 = t520;
    *(uint8_t*)0x7fff001fef45 = t521;
    *(uint8_t*)0x7fff001fef44 = t522;
    *(uint8_t*)0x7fff001fef43 = t523;
    *(uint8_t*)0x7fff001fef42 = t524;
    *(uint8_t*)0x7fff001fef41 = t525;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t526;
    *(uint8_t*)0x7fff001fef66 = t527;
    *(uint8_t*)0x7fff001fef65 = t528;
    *(uint8_t*)0x7fff001fef64 = t529;
    *(uint8_t*)0x7fff001fef63 = t530;
    *(uint8_t*)0x7fff001fef62 = t531;
    *(uint8_t*)0x7fff001fef61 = t532;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t533;
    *(uint8_t*)0x7fff001fef96 = t534;
    *(uint8_t*)0x7fff001fef95 = t535;
    *(uint8_t*)0x7fff001fef94 = t536;
    *(uint8_t*)0x7fff001fef93 = t537;
    *(uint8_t*)0x7fff001fef92 = t538;
    *(uint8_t*)0x7fff001fef91 = t539;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t540;
    *(uint8_t*)0x7fff001fef9e = t541;
    *(uint8_t*)0x7fff001fef9d = t542;
    *(uint8_t*)0x7fff001fef9c = t543;
    *(uint8_t*)0x7fff001fef9b = t544;
    *(uint8_t*)0x7fff001fef9a = t545;
    *(uint8_t*)0x7fff001fef99 = t546;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t547;
    *(uint8_t*)0x7fff001fefb6 = t548;
    *(uint8_t*)0x7fff001fefb5 = t549;
    *(uint8_t*)0x7fff001fefb4 = t550;
    *(uint8_t*)0x7fff001fefb3 = t551;
    *(uint8_t*)0x7fff001fefb2 = t552;
    *(uint8_t*)0x7fff001fefb1 = t553;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404178a9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef0f7f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef0f99: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x141d494d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t526;
    *(uint8_t*)0x7fff001fee36 = t527;
    *(uint8_t*)0x7fff001fee35 = t528;
    *(uint8_t*)0x7fff001fee34 = t529;
    *(uint8_t*)0x7fff001fee33 = t530;
    *(uint8_t*)0x7fff001fee32 = t531;
    *(uint8_t*)0x7fff001fee31 = t532;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d49504: cmp r8, rax
    *(bytes<0>*)<sym> = 0x43fad74578b46b1c;

    // 0x141d49516: cmp r8, rax
    *(bytes<0>*)<sym> = 0xaa898f5d2d79af60;

    // 0x141d49529: cmp r8, rax
    *(bytes<0>*)<sym> = 0xaa898f5d2d79af5f;

    // 0x141d49534: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x141d4955f: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2796;

    // 0x141d49569: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2936;

    // 0x141d49594: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2994;

    // 0x141d495af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe963898cff5602cf;

    // 0x141d495c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe963898cff5602d0;

    // 0x141d495ec: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3053;

    // 0x141d49617: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2847;

    // 0x141d49643: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3186;

    // 0x141d49657: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3219;

    // 0x141d49675: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v2798;

    // 0x141d496a3: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141d496cd: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3337;

    // 0x141d49708: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3425;

    // 0x141d4974b: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d49786: cmp r13, rsi
    *(bytes<0>*)<sym> = v3403;

    // 0x141d4978d: cmp r8, rsi
    *(bytes<0>*)<sym> = v3449;

    // 0x141d497b3: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x7c8ba93;

    // 0x141d497e3: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d497f1: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d497fc: cmp esi, eax
    *(bytes<0>*)<sym> = 0x73ee7ac;

    // 0x141d4981d: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3901;

    // 0x141d49857: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3969;

    // 0x141d49900: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t554;
    *(uint8_t*)0x7fff001fedd6 = t555;
    *(uint8_t*)0x7fff001fedd5 = t556;
    *(uint8_t*)0x7fff001fedd4 = t557;
    *(uint8_t*)0x7fff001fedd3 = t558;
    *(uint8_t*)0x7fff001fedd2 = t559;
    *(uint8_t*)0x7fff001fedd1 = t560;
    *(uint64_t*)0x7fff001fedd0 = v3996;

    // 0x141d49943: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t561;
    *(uint8_t*)0x7fff001fed2e = t562;
    *(uint8_t*)0x7fff001fed2d = t563;
    *(uint8_t*)0x7fff001fed2c = t564;
    *(uint8_t*)0x7fff001fed2b = t565;
    *(uint8_t*)0x7fff001fed2a = t566;
    *(uint8_t*)0x7fff001fed29 = t567;
    *(uint64_t*)0x7fff001fed28 = v4243;

    // 0x141d4999b: cmp r8, rax
    *(bytes<0>*)<sym> = t568;

    // 0x141d499aa: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4368;

    // 0x141d499b5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t569;
    *(uint8_t*)0x7fff001fedce = t570;
    *(uint8_t*)0x7fff001fedcd = t571;
    *(uint8_t*)0x7fff001fedcc = t572;
    *(uint8_t*)0x7fff001fedcb = t573;
    *(uint8_t*)0x7fff001fedca = t574;
    *(uint8_t*)0x7fff001fedc9 = t575;
    *(uint64_t*)0x7fff001fedc8 = v4381;

    // 0x141d499bd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t576;
    *(uint8_t*)0x7fff001fedfe = t577;
    *(uint8_t*)0x7fff001fedfd = t578;
    *(uint8_t*)0x7fff001fedfc = t579;
    *(uint8_t*)0x7fff001fedfb = t580;
    *(uint8_t*)0x7fff001fedfa = t581;
    *(uint8_t*)0x7fff001fedf9 = t582;
    *(uint64_t*)0x7fff001fedf8 = v4394;

    // 0x141d499c9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t583;
    *(uint8_t*)0x7fff001fed46 = t584;
    *(uint8_t*)0x7fff001fed45 = t585;
    *(uint8_t*)0x7fff001fed44 = t586;
    *(uint8_t*)0x7fff001fed43 = t587;
    *(uint8_t*)0x7fff001fed42 = t588;
    *(uint8_t*)0x7fff001fed41 = t589;
    *(uint64_t*)0x7fff001fed40 = v4409;

    // 0x141d499d7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t590;
    *(uint8_t*)0x7fff001fed3e = t591;
    *(uint8_t*)0x7fff001fed3d = t592;
    *(uint8_t*)0x7fff001fed3c = t593;
    *(uint8_t*)0x7fff001fed3b = t594;
    *(uint8_t*)0x7fff001fed3a = t595;
    *(uint8_t*)0x7fff001fed39 = t596;
    *(uint64_t*)0x7fff001fed38 = v4422;

    // 0x141d499e5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t597;
    *(uint8_t*)0x7fff001fedf6 = t598;
    *(uint8_t*)0x7fff001fedf5 = t599;
    *(uint8_t*)0x7fff001fedf4 = t600;
    *(uint8_t*)0x7fff001fedf3 = t601;
    *(uint8_t*)0x7fff001fedf2 = t602;
    *(uint8_t*)0x7fff001fedf1 = t603;
    *(uint64_t*)0x7fff001fedf0 = v4435;

    // 0x141d499f0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t604;
    *(uint8_t*)0x7fff001fee26 = t605;
    *(uint8_t*)0x7fff001fee25 = t606;
    *(uint8_t*)0x7fff001fee24 = t607;
    *(uint8_t*)0x7fff001fee23 = t608;
    *(uint8_t*)0x7fff001fee22 = t609;
    *(uint8_t*)0x7fff001fee21 = t610;
    *(uint64_t*)0x7fff001fee20 = v4448;

    // 0x141d49a02: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t611;
    *(uint8_t*)0x7fff001fedbe = t612;
    *(uint8_t*)0x7fff001fedbd = t613;
    *(uint8_t*)0x7fff001fedbc = t614;
    *(uint8_t*)0x7fff001fedbb = t615;
    *(uint8_t*)0x7fff001fedba = t616;
    *(uint8_t*)0x7fff001fedb9 = t617;
    *(uint64_t*)0x7fff001fedb8 = v4463;

    // 0x141d49a43: and ebx, edi
    *(bytes<0>*)<sym> = t618;

    // 0x141d49a45: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t619;
    *(uint8_t*)0x7fff001fee0e = t620;
    *(uint8_t*)0x7fff001fee0d = t621;
    *(uint8_t*)0x7fff001fee0c = t622;
    *(uint8_t*)0x7fff001fee0b = t623;
    *(uint8_t*)0x7fff001fee0a = t624;
    *(uint8_t*)0x7fff001fee09 = t625;
    *(uint64_t*)0x7fff001fee08 = v4527;

    // 0x141d49a8f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4616;

    // 0x141d49ad5: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v4407;

    // 0x141d49b04: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4749;

    // 0x141d49b25: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4789;

    // 0x141d49b4f: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4836;

    // 0x141d49b70: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4873;

    // 0x141d49c7d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5197;

    // 0x141d49c9b: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4480;

    // 0x141d49cd3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x448bfe790312de0b;

    // 0x141d49d0b: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v5362;

    // 0x141d49d1c: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v5393;

    // 0x141d49d2c: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5210;

    // 0x141d49e0a: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5670;

    // 0x141d49e27: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5698;

    // 0x141d49e69: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001ff008 = v5759;

    // 0x141d49e84: cmp rbx, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x141d49ea2: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t627;
    *(uint8_t*)0x7fff001fed76 = t628;
    *(uint8_t*)0x7fff001fed75 = t629;
    *(uint8_t*)0x7fff001fed74 = t630;
    *(uint8_t*)0x7fff001fed73 = t631;
    *(uint8_t*)0x7fff001fed72 = t632;
    *(uint8_t*)0x7fff001fed71 = t633;
    *(uint64_t*)0x7fff001fed70 = v5717;

    // 0x141d49f0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t634;
    *(uint8_t*)0x7fff001fee1e = t635;
    *(uint8_t*)0x7fff001fee1d = t636;
    *(uint8_t*)0x7fff001fee1c = t637;
    *(uint8_t*)0x7fff001fee1b = t638;
    *(uint8_t*)0x7fff001fee1a = t639;
    *(uint8_t*)0x7fff001fee19 = t640;
    *(uint64_t*)0x7fff001fee18 = v5963;

    // 0x141d49f62: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6033;

    // 0x141d49fd3: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v5961;

    // 0x141d49fda: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t641;
    *(uint8_t*)0x7fff001fedce = t642;
    *(uint8_t*)0x7fff001fedcd = t643;
    *(uint8_t*)0x7fff001fedcc = t644;
    *(uint8_t*)0x7fff001fedcb = t645;
    *(uint8_t*)0x7fff001fedca = t646;
    *(uint8_t*)0x7fff001fedc9 = t647;
    *(uint64_t*)0x7fff001fedc8 = v6251;

    // 0x141d49ff5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t648;
    *(uint8_t*)0x7fff001fedfe = t649;
    *(uint8_t*)0x7fff001fedfd = t650;
    *(uint8_t*)0x7fff001fedfc = t651;
    *(uint8_t*)0x7fff001fedfb = t652;
    *(uint8_t*)0x7fff001fedfa = t653;
    *(uint8_t*)0x7fff001fedf9 = t654;
    *(uint64_t*)0x7fff001fedf8 = v6298;

    // 0x141d4a067: and r14d, 0x80b61f
    *(bytes<0>*)<sym> = t655;

    // 0x141d4a06e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t656;

    // 0x141d4a071: adc edi, 0
    *(bytes<0>*)<sym> = t657;

    // 0x141d4a077: cmp rsi, r10
    *(bytes<0>*)<sym> = t658;

    // 0x141d4a07a: sbb edi, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x141d4a07d: add edi, 0x8405b0f
    *(bytes<0>*)<sym> = t660;

    // 0x141d4a08a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t661;
    *(uint8_t*)0x7fff001fedf6 = t662;
    *(uint8_t*)0x7fff001fedf5 = t663;
    *(uint8_t*)0x7fff001fedf4 = t664;
    *(uint8_t*)0x7fff001fedf3 = t665;
    *(uint8_t*)0x7fff001fedf2 = t666;
    *(uint8_t*)0x7fff001fedf1 = t667;
    *(uint64_t*)0x7fff001fedf0 = v6289;

    // 0x141d4a094: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t668;
    *(uint8_t*)0x7fff001fedd6 = t669;
    *(uint8_t*)0x7fff001fedd5 = t670;
    *(uint8_t*)0x7fff001fedd4 = t671;
    *(uint8_t*)0x7fff001fedd3 = t672;
    *(uint8_t*)0x7fff001fedd2 = t673;
    *(uint8_t*)0x7fff001fedd1 = t674;
    *(uint64_t*)0x7fff001fedd0 = v6512;

    // 0x141d4a0c2: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6590;

    // 0x141d4a148: or r12d, r15d
    *(bytes<0>*)<sym> = t675;

    // 0x141d4a14b: cmp r14, rbx
    *(bytes<0>*)<sym> = v6721;

    // 0x141d4a14e: adc r9d, r15d
    *(bytes<0>*)<sym> = t676;

    // 0x141d4a154: cmp r14, rdi
    *(bytes<0>*)<sym> = v6721;

    // 0x141d4a157: sbb r9d, r12d
    *(bytes<0>*)<sym> = t677;

    // 0x141d4a1a4: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6889;

    // 0x141d4a1be: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t678;
    *(uint8_t*)0x7fff001fee46 = t679;
    *(uint8_t*)0x7fff001fee45 = t680;
    *(uint8_t*)0x7fff001fee44 = t681;
    *(uint8_t*)0x7fff001fee43 = t682;
    *(uint8_t*)0x7fff001fee42 = t683;
    *(uint8_t*)0x7fff001fee41 = t684;
    *(uint64_t*)0x7fff001fee40 = v6926;

    // 0x141d4a1c5: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t685;
    *(uint8_t*)0x7fff001fee4e = t686;
    *(uint8_t*)0x7fff001fee4d = t687;
    *(uint8_t*)0x7fff001fee4c = t688;
    *(uint8_t*)0x7fff001fee4b = t689;
    *(uint8_t*)0x7fff001fee4a = t690;
    *(uint8_t*)0x7fff001fee49 = t691;
    *(uint64_t*)0x7fff001fee48 = v6939;

    // 0x141d4a1c9: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t692;
    *(uint8_t*)0x7fff001fee76 = t693;
    *(uint8_t*)0x7fff001fee75 = t694;
    *(uint8_t*)0x7fff001fee74 = t695;
    *(uint8_t*)0x7fff001fee73 = t696;
    *(uint8_t*)0x7fff001fee72 = t697;
    *(uint8_t*)0x7fff001fee71 = t698;
    *(uint64_t*)0x7fff001fee70 = v6612;

    // 0x141d4a1cd: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t699;
    *(uint8_t*)0x7fff001fef2e = t700;
    *(uint8_t*)0x7fff001fef2d = t701;
    *(uint8_t*)0x7fff001fef2c = t702;
    *(uint8_t*)0x7fff001fef2b = t703;
    *(uint8_t*)0x7fff001fef2a = t704;
    *(uint8_t*)0x7fff001fef29 = t705;
    *(uint64_t*)0x7fff001fef28 = v6858;

    // 0x141d4a222: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t706;
    *(uint8_t*)0x7fff001fee26 = t707;
    *(uint8_t*)0x7fff001fee25 = t708;
    *(uint8_t*)0x7fff001fee24 = t709;
    *(uint8_t*)0x7fff001fee23 = t710;
    *(uint8_t*)0x7fff001fee22 = t711;
    *(uint8_t*)0x7fff001fee21 = t712;
    *(uint64_t*)0x7fff001fee20 = v7036;

    // 0x141d4a234: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t713;
    *(uint8_t*)0x7fff001fedbe = t714;
    *(uint8_t*)0x7fff001fedbd = t715;
    *(uint8_t*)0x7fff001fedbc = t716;
    *(uint8_t*)0x7fff001fedbb = t717;
    *(uint8_t*)0x7fff001fedba = t718;
    *(uint8_t*)0x7fff001fedb9 = t719;
    *(uint64_t*)0x7fff001fedb8 = v7059;

    // 0x141d4a27b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7173;

    // 0x141d4a2d3: mov qword ptr [rcx + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v7284;

    // 0x141d4a2fc: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t720;
    *(uint8_t*)0x7fff001fef46 = t721;
    *(uint8_t*)0x7fff001fef45 = t722;
    *(uint8_t*)0x7fff001fef44 = t723;
    *(uint8_t*)0x7fff001fef43 = t724;
    *(uint8_t*)0x7fff001fef42 = t725;
    *(uint8_t*)0x7fff001fef41 = t726;
    *(uint64_t*)0x7fff001fef40 = v7347;

    // 0x141d4a321: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t727;
    *(uint8_t*)0x7fff001fefb6 = t728;
    *(uint8_t*)0x7fff001fefb5 = t729;
    *(uint8_t*)0x7fff001fefb4 = t730;
    *(uint8_t*)0x7fff001fefb3 = t731;
    *(uint8_t*)0x7fff001fefb2 = t732;
    *(uint8_t*)0x7fff001fefb1 = t733;
    *(uint64_t*)0x7fff001fefb0 = v7416;

    // 0x141d4a365: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t734;
    *(uint8_t*)0x7fff001fefde = t735;
    *(uint8_t*)0x7fff001fefdd = t736;
    *(uint8_t*)0x7fff001fefdc = t737;
    *(uint8_t*)0x7fff001fefdb = t738;
    *(uint8_t*)0x7fff001fefda = t739;
    *(uint64_t*)0x7fff001fefd8 = v7481;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = t740;

    // 0x14027bf80: test r8, r8
    *(bytes<0>*)<sym> = v7678;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t741;
    *(uint8_t*)0x7fff001fee4e = t742;
    *(uint8_t*)0x7fff001fee4d = t743;
    *(uint8_t*)0x7fff001fee4c = t744;
    *(uint8_t*)0x7fff001fee4b = t745;
    *(uint8_t*)0x7fff001fee4a = t746;
    *(uint8_t*)0x7fff001fee49 = t747;
    *(uint64_t*)0x7fff001fee48 = v7672;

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
    *(uint8_t*)0x7fff001fee77 = t748;
    *(uint8_t*)0x7fff001fee76 = t749;
    *(uint8_t*)0x7fff001fee75 = t750;
    *(uint8_t*)0x7fff001fee74 = t751;
    *(uint8_t*)0x7fff001fee73 = t752;
    *(uint8_t*)0x7fff001fee72 = t753;
    *(uint8_t*)0x7fff001fee71 = t754;
    *(uint64_t*)0x7fff001fee70 = v7678;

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
    *(uint64_t*)0x7fff001fee88 = v7682;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t755;
    *(uint8_t*)0x7fff001fee96 = t756;
    *(uint8_t*)0x7fff001fee95 = t757;
    *(uint8_t*)0x7fff001fee94 = t758;
    *(uint8_t*)0x7fff001fee93 = t759;
    *(uint8_t*)0x7fff001fee92 = t760;
    *(uint8_t*)0x7fff001fee91 = t761;
    *(uint64_t*)0x7fff001fee90 = v7684;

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
    *(uint8_t*)0x7fff001feecf = t762;
    *(uint8_t*)0x7fff001feece = t763;
    *(uint8_t*)0x7fff001feecd = t764;
    *(uint8_t*)0x7fff001feecc = t765;
    *(uint8_t*)0x7fff001feecb = t766;
    *(uint8_t*)0x7fff001feeca = t767;
    *(uint8_t*)0x7fff001feec9 = t768;
    *(uint64_t*)0x7fff001feec8 = v7692;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t769;
    *(uint8_t*)0x7fff001fee36 = t770;
    *(uint8_t*)0x7fff001fee35 = t771;
    *(uint8_t*)0x7fff001fee34 = t772;
    *(uint8_t*)0x7fff001fee33 = t773;
    *(uint8_t*)0x7fff001fee32 = t774;
    *(uint8_t*)0x7fff001fee31 = t775;
    *(uint64_t*)0x7fff001fee30 = v7750;

    // 0x14038d0a4: pushfq
    *(uint8_t*)0x7fff001fee2f = t776;
    *(uint8_t*)0x7fff001fee2e = t777;
    *(uint8_t*)0x7fff001fee2d = t778;
    *(uint8_t*)0x7fff001fee2c = t779;
    *(uint8_t*)0x7fff001fee2b = t780;
    *(uint8_t*)0x7fff001fee2a = t781;
    *(uint8_t*)0x7fff001fee29 = t782;
    *(uint64_t*)0x7fff001fee28 = t174;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = t783;
    *(uint8_t*)0x7fff001feed6 = t784;
    *(uint8_t*)0x7fff001feed5 = t785;
    *(uint8_t*)0x7fff001feed4 = t786;
    *(uint8_t*)0x7fff001feed3 = t787;
    *(uint8_t*)0x7fff001feed2 = t788;
    *(uint8_t*)0x7fff001feed1 = t782;
    *(uint64_t*)0x7fff001feed0 = v7979;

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
    *(uint8_t*)0x7fff001fee37 = t789;
    *(uint8_t*)0x7fff001fee36 = t790;
    *(uint8_t*)0x7fff001fee35 = t791;
    *(uint8_t*)0x7fff001fee34 = t792;
    *(uint8_t*)0x7fff001fee33 = t793;
    *(uint8_t*)0x7fff001fee32 = t794;
    *(uint8_t*)0x7fff001fee31 = t795;
    *(uint64_t*)0x7fff001fee30 = v7993;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8027;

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
    *(uint8_t*)0x7fff001fee2f = t796;
    *(uint8_t*)0x7fff001fee2e = t797;
    *(uint8_t*)0x7fff001fee2d = t798;
    *(uint8_t*)0x7fff001fee2c = t799;
    *(uint8_t*)0x7fff001fee2b = t800;
    *(uint8_t*)0x7fff001fee2a = t801;
    *(uint8_t*)0x7fff001fee29 = t802;
    *(uint64_t*)0x7fff001fee28 = v8040;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t803;
    *(uint8_t*)0x7fff001fee26 = t804;
    *(uint8_t*)0x7fff001fee25 = t805;
    *(uint8_t*)0x7fff001fee24 = t806;
    *(uint8_t*)0x7fff001fee23 = t807;
    *(uint8_t*)0x7fff001fee22 = t808;
    *(uint8_t*)0x7fff001fee21 = t809;
    *(uint64_t*)0x7fff001fee20 = v7722;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8102;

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
    *(uint8_t*)0x7fff001fef2f = t810;
    *(uint8_t*)0x7fff001fef2e = t811;
    *(uint8_t*)0x7fff001fef2d = t812;
    *(uint8_t*)0x7fff001fef2c = t813;
    *(uint8_t*)0x7fff001fef2b = t814;
    *(uint8_t*)0x7fff001fef2a = t815;
    *(uint8_t*)0x7fff001fef29 = t816;
    *(uint64_t*)0x7fff001fef28 = v7702;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t817;
    *(uint8_t*)0x7fff001fef36 = t818;
    *(uint8_t*)0x7fff001fef35 = t819;
    *(uint8_t*)0x7fff001fef34 = t820;
    *(uint8_t*)0x7fff001fef33 = t821;
    *(uint8_t*)0x7fff001fef32 = t822;
    *(uint8_t*)0x7fff001fef31 = t823;
    *(uint64_t*)0x7fff001fef30 = v8118;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t824;
    *(uint8_t*)0x7fff001fef3e = t825;
    *(uint8_t*)0x7fff001fef3d = t826;
    *(uint8_t*)0x7fff001fef3c = t827;
    *(uint8_t*)0x7fff001fef3b = t828;
    *(uint8_t*)0x7fff001fef3a = t829;
    *(uint8_t*)0x7fff001fef39 = t830;
    *(uint64_t*)0x7fff001fef38 = v7706;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t831;
    *(uint8_t*)0x7fff001fef46 = t832;
    *(uint8_t*)0x7fff001fef45 = t833;
    *(uint8_t*)0x7fff001fef44 = t834;
    *(uint8_t*)0x7fff001fef43 = t835;
    *(uint8_t*)0x7fff001fef42 = t836;
    *(uint8_t*)0x7fff001fef41 = t837;
    *(uint64_t*)0x7fff001fef40 = v7708;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7710;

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
    *(uint8_t*)0x7fff001fef67 = t838;
    *(uint8_t*)0x7fff001fef66 = t839;
    *(uint8_t*)0x7fff001fef65 = t840;
    *(uint8_t*)0x7fff001fef64 = t841;
    *(uint8_t*)0x7fff001fef63 = t842;
    *(uint8_t*)0x7fff001fef62 = t843;
    *(uint8_t*)0x7fff001fef61 = t844;
    *(uint64_t*)0x7fff001fef60 = v7714;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7716;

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
    *(uint8_t*)0x7fff001fef97 = t845;
    *(uint8_t*)0x7fff001fef96 = t846;
    *(uint8_t*)0x7fff001fef95 = t847;
    *(uint8_t*)0x7fff001fef94 = t848;
    *(uint8_t*)0x7fff001fef93 = t849;
    *(uint8_t*)0x7fff001fef92 = t850;
    *(uint8_t*)0x7fff001fef91 = t851;
    *(uint64_t*)0x7fff001fef90 = v8115;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t852;
    *(uint8_t*)0x7fff001fef9e = t853;
    *(uint8_t*)0x7fff001fef9d = t854;
    *(uint8_t*)0x7fff001fef9c = t855;
    *(uint8_t*)0x7fff001fef9b = t856;
    *(uint8_t*)0x7fff001fef9a = t857;
    *(uint8_t*)0x7fff001fef99 = t858;
    *(uint64_t*)0x7fff001fef98 = v7724;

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
    *(uint8_t*)0x7fff001fefb7 = t859;
    *(uint8_t*)0x7fff001fefb6 = t860;
    *(uint8_t*)0x7fff001fefb5 = t861;
    *(uint8_t*)0x7fff001fefb4 = t862;
    *(uint8_t*)0x7fff001fefb3 = t863;
    *(uint8_t*)0x7fff001fefb2 = t864;
    *(uint8_t*)0x7fff001fefb1 = t865;
    *(uint64_t*)0x7fff001fefb0 = v7728;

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

    // 0x1403eef48: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8389;

    // 0x142728ac8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8422;

    // 0x142728ae2: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v8447;

    // 0x141d494d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t838;
    *(uint8_t*)0x7fff001fee36 = t839;
    *(uint8_t*)0x7fff001fee35 = t840;
    *(uint8_t*)0x7fff001fee34 = t841;
    *(uint8_t*)0x7fff001fee33 = t842;
    *(uint8_t*)0x7fff001fee32 = t843;
    *(uint8_t*)0x7fff001fee31 = t844;
    *(uint64_t*)0x7fff001fee30 = v7714;

    // 0x141d49504: cmp r8, rax
    *(bytes<0>*)<sym> = 0xea4fece8787e13ee;

    // 0x141d49516: cmp r8, rax
    *(bytes<0>*)<sym> = 0x50dea5002d435832;

    // 0x141d49529: cmp r8, rax
    *(bytes<0>*)<sym> = 0x50dea5002d435831;

    // 0x141d49534: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8538;

    // 0x141d4955f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v8508;

    // 0x141d49569: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v8648;

    // 0x141d49594: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8706;

    // 0x141d495af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8fb89f2fff1faba1;

    // 0x141d495b2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141d495c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8fb89f2fff1faba2;

    // 0x141d495ec: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8765;

    // 0x141d49617: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v8559;

    // 0x141d49643: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v8898;

    // 0x141d49657: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8931;

    // 0x141d49675: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0x61;
    *(uint8_t*)0x7fff001fed9c = 0x49;
    *(uint8_t*)0x7fff001fed9b = 0x3c;
    *(uint8_t*)0x7fff001fed9a = 0x92;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v8510;

    // 0x141d496a3: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8385;

    // 0x141d496cd: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t866;
    *(uint8_t*)0x7fff001fedb6 = t867;
    *(uint8_t*)0x7fff001fedb5 = t868;
    *(uint8_t*)0x7fff001fedb4 = t869;
    *(uint8_t*)0x7fff001fedb3 = t870;
    *(uint8_t*)0x7fff001fedb2 = t871;
    *(uint8_t*)0x7fff001fedb1 = t872;
    *(uint64_t*)0x7fff001fedb0 = v9049;

    // 0x141d49708: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9137;

    // 0x141d49722: mov edi, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x141d49725: and edi, r14d
    *(bytes<0>*)<sym> = t874;

    // 0x141d49728: add edi, edi
    *(bytes<0>*)<sym> = t875;

    // 0x141d4972a: add r14d, r9d
    *(bytes<0>*)<sym> = t876;

    // 0x141d4972d: neg edi
    *(bytes<0>*)<sym> = t877;

    // 0x141d4972f: add edi, r9d
    *(bytes<0>*)<sym> = t878;

    // 0x141d49732: add edi, 0x7c8ba93
    *(bytes<0>*)<sym> = t879;

    // 0x141d49738: mov r11d, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x141d49740: and r11d, ebx
    *(bytes<0>*)<sym> = t880;

    // 0x141d49743: and r14d, ebx
    *(bytes<0>*)<sym> = t881;

    // 0x141d49746: and edi, ebx
    *(bytes<0>*)<sym> = t882;

    // 0x141d4974b: cmp edi, r14d
    *(bytes<0>*)<sym> = t883;

    // 0x141d49752: imul eax, eax, 0x355181
    *(bytes<0>*)<sym> = t884;

    // 0x141d49758: imul ecx, ecx, 0x4ce
    *(bytes<0>*)<sym> = t885;

    // 0x141d4975e: add ecx, eax
    *(bytes<0>*)<sym> = t886;

    // 0x141d49764: add r15d, ecx
    *(bytes<0>*)<sym> = t887;

    // 0x141d4976b: imul eax, r12d, 0x225cee5
    *(bytes<0>*)<sym> = t888;

    // 0x141d49776: add r10d, eax
    *(bytes<0>*)<sym> = t889;

    // 0x141d49779: add r10d, r15d
    *(bytes<0>*)<sym> = t890;

    // 0x141d49786: cmp r13, rsi
    *(bytes<0>*)<sym> = t891;

    // 0x141d4978d: cmp r8, rsi
    *(bytes<0>*)<sym> = t892;

    // 0x141d49790: adc r15d, r10d
    *(bytes<0>*)<sym> = t893;

    // 0x141d49796: shl eax, 0x18
    *(bytes<0>*)<sym> = t894;

    // 0x141d49799: or ecx, eax
    *(bytes<0>*)<sym> = t895;

    // 0x141d497a2: shl eax, 0x19
    *(bytes<0>*)<sym> = t896;

    // 0x141d497a5: or r8d, eax
    *(bytes<0>*)<sym> = t897;

    // 0x141d497aa: and eax, ebx
    *(bytes<0>*)<sym> = t898;

    // 0x141d497ac: and r8d, 0xe7dcf58
    *(bytes<0>*)<sym> = t899;

    // 0x141d497b3: cmp r14d, r11d
    *(bytes<0>*)<sym> = t900;

    // 0x141d497b6: adc ecx, 0x73ee7ac
    *(bytes<0>*)<sym> = t901;

    // 0x141d497be: and esi, ebx
    *(bytes<0>*)<sym> = t902;

    // 0x141d497c0: sub ecx, r9d
    *(bytes<0>*)<sym> = t903;

    // 0x141d497c3: sub ecx, r8d
    *(bytes<0>*)<sym> = t904;

    // 0x141d497c6: and ebx, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x141d497d2: shr ecx, 4
    *(bytes<0>*)<sym> = t906;

    // 0x141d497d5: shr r15d, 3
    *(bytes<0>*)<sym> = t907;

    // 0x141d497dd: or r8d, r9d
    *(bytes<0>*)<sym> = t908;

    // 0x141d497e0: neg r8d
    *(bytes<0>*)<sym> = t909;

    // 0x141d497e3: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t910;

    // 0x141d497f1: cmp ebx, esi
    *(bytes<0>*)<sym> = t911;

    // 0x141d497fc: cmp esi, eax
    *(bytes<0>*)<sym> = t912;

    // 0x141d49813: movzx eax, cl
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x141d4981d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t915;
    *(uint8_t*)0x7fff001fed1e = t916;
    *(uint8_t*)0x7fff001fed1d = t917;
    *(uint8_t*)0x7fff001fed1c = t918;
    *(uint8_t*)0x7fff001fed1b = t919;
    *(uint8_t*)0x7fff001fed1a = t920;
    *(uint8_t*)0x7fff001fed19 = t921;
    *(uint64_t*)0x7fff001fed18 = v9649;

    // 0x141d49857: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9717;

    // 0x141d49900: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t922;
    *(uint8_t*)0x7fff001fedd6 = t923;
    *(uint8_t*)0x7fff001fedd5 = t924;
    *(uint8_t*)0x7fff001fedd4 = t925;
    *(uint8_t*)0x7fff001fedd3 = t926;
    *(uint8_t*)0x7fff001fedd2 = t927;
    *(uint8_t*)0x7fff001fedd1 = t928;
    *(uint64_t*)0x7fff001fedd0 = v9744;

    // 0x141d49943: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t929;
    *(uint8_t*)0x7fff001fed2e = t930;
    *(uint8_t*)0x7fff001fed2d = t931;
    *(uint8_t*)0x7fff001fed2c = t932;
    *(uint8_t*)0x7fff001fed2b = t933;
    *(uint8_t*)0x7fff001fed2a = t934;
    *(uint8_t*)0x7fff001fed29 = t935;
    *(uint64_t*)0x7fff001fed28 = v9991;

    // 0x141d4999b: cmp r8, rax
    *(bytes<0>*)<sym> = t936;

    // 0x141d499a4: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x9f;

    // 0x141d499aa: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd2;
    *(uint8_t*)0x7fff001fed8e = 0x34;
    *(uint8_t*)0x7fff001fed8d = 0x73;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0xa0;
    *(uint8_t*)0x7fff001fed8a = 0x6c;
    *(uint8_t*)0x7fff001fed89 = 0x83;
    *(uint64_t*)0x7fff001fed88 = v10116;

    // 0x141d499b5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t937;
    *(uint8_t*)0x7fff001fedce = t938;
    *(uint8_t*)0x7fff001fedcd = t939;
    *(uint8_t*)0x7fff001fedcc = t940;
    *(uint8_t*)0x7fff001fedcb = t941;
    *(uint8_t*)0x7fff001fedca = t942;
    *(uint8_t*)0x7fff001fedc9 = t943;
    *(uint64_t*)0x7fff001fedc8 = v10129;

    // 0x141d499bd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t944;
    *(uint8_t*)0x7fff001fedfe = t945;
    *(uint8_t*)0x7fff001fedfd = t946;
    *(uint8_t*)0x7fff001fedfc = t947;
    *(uint8_t*)0x7fff001fedfb = t948;
    *(uint8_t*)0x7fff001fedfa = t949;
    *(uint8_t*)0x7fff001fedf9 = t950;
    *(uint64_t*)0x7fff001fedf8 = v10142;

    // 0x141d499c9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t951;
    *(uint8_t*)0x7fff001fed46 = t952;
    *(uint8_t*)0x7fff001fed45 = t953;
    *(uint8_t*)0x7fff001fed44 = t954;
    *(uint8_t*)0x7fff001fed43 = t955;
    *(uint8_t*)0x7fff001fed42 = t956;
    *(uint8_t*)0x7fff001fed41 = t957;
    *(uint64_t*)0x7fff001fed40 = v10157;

    // 0x141d499d7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t958;
    *(uint8_t*)0x7fff001fed3e = t959;
    *(uint8_t*)0x7fff001fed3d = t960;
    *(uint8_t*)0x7fff001fed3c = t961;
    *(uint8_t*)0x7fff001fed3b = t962;
    *(uint8_t*)0x7fff001fed3a = t963;
    *(uint8_t*)0x7fff001fed39 = t964;
    *(uint64_t*)0x7fff001fed38 = v10170;

    // 0x141d499e5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t965;
    *(uint8_t*)0x7fff001fedf6 = t966;
    *(uint8_t*)0x7fff001fedf5 = t967;
    *(uint8_t*)0x7fff001fedf4 = t968;
    *(uint8_t*)0x7fff001fedf3 = t969;
    *(uint8_t*)0x7fff001fedf2 = t970;
    *(uint8_t*)0x7fff001fedf1 = t971;
    *(uint64_t*)0x7fff001fedf0 = v10183;

    // 0x141d499f0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t972;
    *(uint8_t*)0x7fff001fee26 = t973;
    *(uint8_t*)0x7fff001fee25 = t974;
    *(uint8_t*)0x7fff001fee24 = t975;
    *(uint8_t*)0x7fff001fee23 = t976;
    *(uint8_t*)0x7fff001fee22 = t977;
    *(uint8_t*)0x7fff001fee21 = t978;
    *(uint64_t*)0x7fff001fee20 = v10196;

    // 0x141d49a02: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t979;
    *(uint8_t*)0x7fff001fedbe = t980;
    *(uint8_t*)0x7fff001fedbd = t981;
    *(uint8_t*)0x7fff001fedbc = t982;
    *(uint8_t*)0x7fff001fedbb = t983;
    *(uint8_t*)0x7fff001fedba = t984;
    *(uint8_t*)0x7fff001fedb9 = t985;
    *(uint64_t*)0x7fff001fedb8 = v10211;

    // 0x141d49a43: and ebx, edi
    *(bytes<0>*)<sym> = t986;

    // 0x141d49a45: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t987;
    *(uint8_t*)0x7fff001fee0e = t988;
    *(uint8_t*)0x7fff001fee0d = t989;
    *(uint8_t*)0x7fff001fee0c = t990;
    *(uint8_t*)0x7fff001fee0b = t991;
    *(uint8_t*)0x7fff001fee0a = t992;
    *(uint8_t*)0x7fff001fee09 = t993;
    *(uint64_t*)0x7fff001fee08 = v10275;

    // 0x141d49a8f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xcf;
    *(uint8_t*)0x7fff001fed5e = 0xb5;
    *(uint8_t*)0x7fff001fed5d = 0xf4;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x37;
    *(uint8_t*)0x7fff001fed5a = 0x96;
    *(uint8_t*)0x7fff001fed59 = 0xc3;
    *(uint64_t*)0x7fff001fed58 = v10364;

    // 0x141d49ad5: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x60;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v10155;

    // 0x141d49b04: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xcb;
    *(uint8_t*)0x7fff001fed56 = 0xc7;
    *(uint8_t*)0x7fff001fed55 = 0xba;
    *(uint8_t*)0x7fff001fed54 = 0x49;
    *(uint8_t*)0x7fff001fed53 = 0xd4;
    *(uint8_t*)0x7fff001fed52 = 0x9e;
    *(uint8_t*)0x7fff001fed51 = 0xe2;
    *(uint64_t*)0x7fff001fed50 = v10497;

    // 0x141d49b25: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xde;
    *(uint8_t*)0x7fff001fed66 = 0xc7;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0xa6;
    *(uint8_t*)0x7fff001fed63 = 0xfb;
    *(uint8_t*)0x7fff001fed62 = 0xa9;
    *(uint8_t*)0x7fff001fed61 = 0x27;
    *(uint64_t*)0x7fff001fed60 = v10537;

    // 0x141d49b4f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10584;

    // 0x141d49b70: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10621;

    // 0x141d49c7d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10945;

    // 0x141d49c9b: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10228;

    // 0x141d49cd3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x448bfe790312de0b;

    // 0x141d49d0b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11110;

    // 0x141d49d1c: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x9a;
    *(uint8_t*)0x7fff001fed4e = 0x5d;
    *(uint8_t*)0x7fff001fed4d = 0x4b;
    *(uint8_t*)0x7fff001fed4c = 0xab;
    *(uint8_t*)0x7fff001fed4b = 0xd1;
    *(uint8_t*)0x7fff001fed4a = 0x60;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v11141;

    // 0x141d49d2c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t994;
    *(uint8_t*)0x7fff001fed7e = t995;
    *(uint8_t*)0x7fff001fed7d = t996;
    *(uint8_t*)0x7fff001fed7c = t997;
    *(uint8_t*)0x7fff001fed7b = t998;
    *(uint8_t*)0x7fff001fed7a = t999;
    *(uint8_t*)0x7fff001fed79 = t1000;
    *(uint64_t*)0x7fff001fed78 = v10958;

    // 0x141d49e0a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11418;

    // 0x141d49e27: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11446;

    // 0x141d49e69: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11507;

    // 0x141d49e84: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1001;

    // 0x141d49ea2: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t1002;
    *(uint8_t*)0x7fff001fed76 = t1003;
    *(uint8_t*)0x7fff001fed75 = t1004;
    *(uint8_t*)0x7fff001fed74 = t1005;
    *(uint8_t*)0x7fff001fed73 = t1006;
    *(uint8_t*)0x7fff001fed72 = t1007;
    *(uint8_t*)0x7fff001fed71 = t1008;
    *(uint64_t*)0x7fff001fed70 = v11465;

    // 0x141d49f0c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1009;
    *(uint8_t*)0x7fff001fee1e = t1010;
    *(uint8_t*)0x7fff001fee1d = t1011;
    *(uint8_t*)0x7fff001fee1c = t1012;
    *(uint8_t*)0x7fff001fee1b = t1013;
    *(uint8_t*)0x7fff001fee1a = t1014;
    *(uint8_t*)0x7fff001fee19 = t1015;
    *(uint64_t*)0x7fff001fee18 = v11711;

    // 0x141d49f62: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11781;

    // 0x141d49fd3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11709;

    // 0x141d49fda: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t1016;
    *(uint8_t*)0x7fff001fedce = t1017;
    *(uint8_t*)0x7fff001fedcd = t1018;
    *(uint8_t*)0x7fff001fedcc = t1019;
    *(uint8_t*)0x7fff001fedcb = t1020;
    *(uint8_t*)0x7fff001fedca = t1021;
    *(uint8_t*)0x7fff001fedc9 = t1022;
    *(uint64_t*)0x7fff001fedc8 = v11999;

    // 0x141d49ff5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1023;
    *(uint8_t*)0x7fff001fedfe = t1024;
    *(uint8_t*)0x7fff001fedfd = t1025;
    *(uint8_t*)0x7fff001fedfc = t1026;
    *(uint8_t*)0x7fff001fedfb = t1027;
    *(uint8_t*)0x7fff001fedfa = t1028;
    *(uint8_t*)0x7fff001fedf9 = t1029;
    *(uint64_t*)0x7fff001fedf8 = v12046;

    // 0x141d4a067: and r14d, 0x80b61f
    *(bytes<0>*)<sym> = t1030;

    // 0x141d4a06e: cmp rsi, rdx
    *(bytes<0>*)<sym> = t1031;

    // 0x141d4a071: adc edi, 0
    *(bytes<0>*)<sym> = t1032;

    // 0x141d4a077: cmp rsi, r10
    *(bytes<0>*)<sym> = t1033;

    // 0x141d4a07a: sbb edi, r14d
    *(bytes<0>*)<sym> = t1034;

    // 0x141d4a07d: add edi, 0x8405b0f
    *(bytes<0>*)<sym> = t1035;

    // 0x141d4a08a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t1036;
    *(uint8_t*)0x7fff001fedf6 = t1037;
    *(uint8_t*)0x7fff001fedf5 = t1038;
    *(uint8_t*)0x7fff001fedf4 = t1039;
    *(uint8_t*)0x7fff001fedf3 = t1040;
    *(uint8_t*)0x7fff001fedf2 = t1041;
    *(uint8_t*)0x7fff001fedf1 = t1042;
    *(uint64_t*)0x7fff001fedf0 = v12037;

    // 0x141d4a094: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t1043;
    *(uint8_t*)0x7fff001fedd6 = t1044;
    *(uint8_t*)0x7fff001fedd5 = t1045;
    *(uint8_t*)0x7fff001fedd4 = t1046;
    *(uint8_t*)0x7fff001fedd3 = t1047;
    *(uint8_t*)0x7fff001fedd2 = t1048;
    *(uint8_t*)0x7fff001fedd1 = t1049;
    *(uint64_t*)0x7fff001fedd0 = v12260;

    // 0x141d4a0c2: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12338;

    // 0x141d4a148: or r12d, r15d
    *(bytes<0>*)<sym> = t1050;

    // 0x141d4a14b: cmp r14, rbx
    *(bytes<0>*)<sym> = v12469;

    // 0x141d4a14e: adc r9d, r15d
    *(bytes<0>*)<sym> = t1051;

    // 0x141d4a154: cmp r14, rdi
    *(bytes<0>*)<sym> = v12469;

    // 0x141d4a157: sbb r9d, r12d
    *(bytes<0>*)<sym> = t1052;

    // 0x141d4a1a4: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t1053;
    *(uint8_t*)0x7fff001fedb6 = t1054;
    *(uint8_t*)0x7fff001fedb5 = t1055;
    *(uint8_t*)0x7fff001fedb4 = t1056;
    *(uint8_t*)0x7fff001fedb3 = t1057;
    *(uint8_t*)0x7fff001fedb2 = t1058;
    *(uint8_t*)0x7fff001fedb1 = t1059;
    *(uint64_t*)0x7fff001fedb0 = v12637;

    // 0x141d4a1be: mov qword ptr [r9], rax
    *(uint8_t*)0x7fff001fee47 = t1060;
    *(uint8_t*)0x7fff001fee46 = t1061;
    *(uint8_t*)0x7fff001fee45 = t1062;
    *(uint8_t*)0x7fff001fee44 = t1063;
    *(uint8_t*)0x7fff001fee43 = t1064;
    *(uint8_t*)0x7fff001fee42 = t1065;
    *(uint8_t*)0x7fff001fee41 = t1066;
    *(uint64_t*)0x7fff001fee40 = v12674;

    // 0x141d4a1c5: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1067;
    *(uint8_t*)0x7fff001fee4e = t1068;
    *(uint8_t*)0x7fff001fee4d = t1069;
    *(uint8_t*)0x7fff001fee4c = t1070;
    *(uint8_t*)0x7fff001fee4b = t1071;
    *(uint8_t*)0x7fff001fee4a = t1072;
    *(uint8_t*)0x7fff001fee49 = t1073;
    *(uint64_t*)0x7fff001fee48 = v12687;

    // 0x141d4a1c9: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t1074;
    *(uint8_t*)0x7fff001fee76 = t1075;
    *(uint8_t*)0x7fff001fee75 = t1076;
    *(uint8_t*)0x7fff001fee74 = t1077;
    *(uint8_t*)0x7fff001fee73 = t1078;
    *(uint8_t*)0x7fff001fee72 = t1079;
    *(uint8_t*)0x7fff001fee71 = t1080;
    *(uint64_t*)0x7fff001fee70 = v12360;

    // 0x141d4a1cd: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t1081;
    *(uint8_t*)0x7fff001fef2e = t1082;
    *(uint8_t*)0x7fff001fef2d = t1083;
    *(uint8_t*)0x7fff001fef2c = t1084;
    *(uint8_t*)0x7fff001fef2b = t1085;
    *(uint8_t*)0x7fff001fef2a = t1086;
    *(uint8_t*)0x7fff001fef29 = t1087;
    *(uint64_t*)0x7fff001fef28 = v12606;

    // 0x141d4a222: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t1088;
    *(uint8_t*)0x7fff001fee26 = t1089;
    *(uint8_t*)0x7fff001fee25 = t1090;
    *(uint8_t*)0x7fff001fee24 = t1091;
    *(uint8_t*)0x7fff001fee23 = t1092;
    *(uint8_t*)0x7fff001fee22 = t1093;
    *(uint8_t*)0x7fff001fee21 = t1094;
    *(uint64_t*)0x7fff001fee20 = v12784;

    // 0x141d4a234: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1095;
    *(uint8_t*)0x7fff001fedbe = t1096;
    *(uint8_t*)0x7fff001fedbd = t1097;
    *(uint8_t*)0x7fff001fedbc = t1098;
    *(uint8_t*)0x7fff001fedbb = t1099;
    *(uint8_t*)0x7fff001fedba = t1100;
    *(uint8_t*)0x7fff001fedb9 = t1101;
    *(uint64_t*)0x7fff001fedb8 = v12807;

    // 0x141d4a27b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t1102;
    *(uint8_t*)0x7fff001fee06 = t1103;
    *(uint8_t*)0x7fff001fee05 = t1104;
    *(uint8_t*)0x7fff001fee04 = t1105;
    *(uint8_t*)0x7fff001fee03 = t1106;
    *(uint8_t*)0x7fff001fee02 = t1107;
    *(uint8_t*)0x7fff001fee01 = t1108;
    *(uint64_t*)0x7fff001fee00 = v12921;

    // 0x141d4a2d3: mov qword ptr [rcx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t1109;
    *(uint8_t*)0x7fff001fef36 = t1110;
    *(uint8_t*)0x7fff001fef35 = t1111;
    *(uint8_t*)0x7fff001fef34 = t1112;
    *(uint8_t*)0x7fff001fef33 = t1113;
    *(uint8_t*)0x7fff001fef32 = t1114;
    *(uint8_t*)0x7fff001fef31 = t1115;
    *(uint64_t*)0x7fff001fef30 = v13032;

    // 0x141d4a2fc: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1116;
    *(uint8_t*)0x7fff001fef46 = t1117;
    *(uint8_t*)0x7fff001fef45 = t1118;
    *(uint8_t*)0x7fff001fef44 = t1119;
    *(uint8_t*)0x7fff001fef43 = t1120;
    *(uint8_t*)0x7fff001fef42 = t1121;
    *(uint8_t*)0x7fff001fef41 = t1122;
    *(uint64_t*)0x7fff001fef40 = v13095;

    // 0x141d4a321: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1123;
    *(uint8_t*)0x7fff001fefb6 = t1124;
    *(uint8_t*)0x7fff001fefb5 = t1125;
    *(uint8_t*)0x7fff001fefb4 = t1126;
    *(uint8_t*)0x7fff001fefb3 = t1127;
    *(uint8_t*)0x7fff001fefb2 = t1128;
    *(uint8_t*)0x7fff001fefb1 = t1129;
    *(uint64_t*)0x7fff001fefb0 = v13164;

    // 0x141d4a365: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1130;
    *(uint8_t*)0x7fff001fefde = t1131;
    *(uint8_t*)0x7fff001fefdd = t1132;
    *(uint8_t*)0x7fff001fefdc = t1133;
    *(uint8_t*)0x7fff001fefdb = t1134;
    *(uint8_t*)0x7fff001fefda = t1135;
    *(uint64_t*)0x7fff001fefd8 = v13229;

    // 0x140413a08: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x140413a0d;

    // 0x140413a15: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x140413a19;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1136;
    *(uint8_t*)0x7fff001feff6 = t1137;
    *(uint8_t*)0x7fff001feff5 = t1138;
    *(uint8_t*)0x7fff001feff4 = t1139;
    *(uint8_t*)0x7fff001feff3 = t1140;
    *(uint8_t*)0x7fff001feff2 = t1141;
    *(uint8_t*)0x7fff001feff1 = t1142;
    *(uint64_t*)0x7fff001feff0 = v13432;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1143;
    *(uint8_t*)0x7fff001fefee = t1144;
    *(uint8_t*)0x7fff001fefed = t1145;
    *(uint8_t*)0x7fff001fefec = t1146;
    *(uint8_t*)0x7fff001fefeb = t1147;
    *(uint8_t*)0x7fff001fefea = t1148;
    *(uint8_t*)0x7fff001fefe9 = t1149;
    *(uint64_t*)0x7fff001fefe8 = v13440;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1150;
    *(uint8_t*)0x7fff001fefe6 = t1151;
    *(uint8_t*)0x7fff001fefe5 = t1152;
    *(uint8_t*)0x7fff001fefe4 = t1153;
    *(uint8_t*)0x7fff001fefe3 = t1154;
    *(uint8_t*)0x7fff001fefe2 = t1155;
    *(uint8_t*)0x7fff001fefe1 = t1156;
    *(uint64_t*)0x7fff001fefe0 = v13472;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1157;
    *(uint8_t*)0x7fff001fefde = t1158;
    *(uint8_t*)0x7fff001fefdd = t1159;
    *(uint8_t*)0x7fff001fefdc = t1160;
    *(uint8_t*)0x7fff001fefdb = t1161;
    *(uint8_t*)0x7fff001fefda = t1162;
    *(uint64_t*)0x7fff001fefd8 = v13470;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xd33c89baad3a729c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0xd33c89baad3a729e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0xd33c89baad3a72a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0xd33c89baad3a72a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0xd33c89baad3a72a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0xd33c89baad3a72a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0xd33c89baad3a72a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0xd33c89baad3a72aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0xd33c89baad3a72ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0xd33c89baad3a72ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0xd33c89baad3a72b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0xd33c89baad3a72b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0xd33c89baad3a72b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0xd33c89baad3a72b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0xd33c89baad3a72b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0xd33c89baad3a72ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0xd33c89baad3a72bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0xd33c89baad3a72be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0xd33c89baad3a72c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0xd33c89baad3a72c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0xd33c89baad3a72c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0xd33c89baad3a72c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0xd33c89baad3a72c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0xd33c89baad3a72ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0xd33c89baad3a72cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;

    // 0xd33c89baad3a72ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1188;
    *(uint8_t*)0x0 = t1188;

    // 0xd33c89baad3a72d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1189;
    *(uint8_t*)0x0 = t1189;

    // 0xd33c89baad3a72d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1190;
    *(uint8_t*)0x0 = t1190;

    // 0xd33c89baad3a72d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1191;
    *(uint8_t*)0x0 = t1191;

    // 0xd33c89baad3a72d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1192;
    *(uint8_t*)0x0 = t1192;

    // 0xd33c89baad3a72d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1193;
    *(uint8_t*)0x0 = t1193;

    // 0xd33c89baad3a72da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1194;
    *(uint8_t*)0x0 = t1194;

    // 0xd33c89baad3a72dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1195;
    *(uint8_t*)0x0 = t1195;

    // 0xd33c89baad3a72de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1196;
    *(uint8_t*)0x0 = t1196;

    // 0xd33c89baad3a72e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1197;
    *(uint8_t*)0x0 = t1197;

    // 0xd33c89baad3a72e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1198;
    *(uint8_t*)0x0 = t1198;

    // 0xd33c89baad3a72e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1199;
    *(uint8_t*)0x0 = t1199;

    // 0xd33c89baad3a72e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1200;
    *(uint8_t*)0x0 = t1200;

    // 0xd33c89baad3a72e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1201;
    *(uint8_t*)0x0 = t1201;

    // 0xd33c89baad3a72ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1202;
    *(uint8_t*)0x0 = t1202;

    // 0xd33c89baad3a72ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1203;
    *(uint8_t*)0x0 = t1203;
```
