# Devirtualized pseudocode — chain driver_1403a2296

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a2296` |
| seed | `0x65d4be104d14e2c8` |
| insns_emulated | `2751` |
| expected_insns | `1187` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404032ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2427 |
| raw mem_writes | 2705 |
| stmts after lifting | 5132 |
| constant-only writes before fold | 2919 |
| constant-only writes after fold  | 2919 |
| byte-stores coalesced | 282 |
| stmts killed by DCE | 2228 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff090
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2937 - v2870)
    t2 = (v5774 ^ v5770)
    t3 = (v5776 * v5770)
    t4 = (v5787 >> 0x3c)
    t5 = (v5796 >> 0x20)
    t6 = (v5798 >> (zext<64>(extract<7:0>(v5789)) & 0x3f))
    t7 = (v5814 ^ v5812)
    t8 = (v5816 * v5812)
    t9 = (v5827 >> 0x3c)
   t10 = (v5836 >> 0x20)
   t11 = (v5838 >> (zext<64>(extract<7:0>(v5829)) & 0x3f))
   t12 = (v5805 ^ v5783)
   t13 = (v5852 * v5770)
   t14 = (v5845 ^ v5823)
   t15 = (v5863 * v5812)
   t16 = (v5870 ^ v5859)
   t17 = concat(0x0, ((v5920 == 1) ? 0x1 : 0x0))
   t18 = (v5939 ^ v5937)
   t19 = (v5941 * v5937)
   t20 = (v5952 >> 0x3c)
   t21 = (v5961 >> 0x20)
   t22 = (v5963 >> (zext<64>(extract<7:0>(v5954)) & 0x3f))
   t23 = (v5970 ^ v5948)
   t24 = (v5977 * v5937)
   t25 = zext<?>(v5988)
   t26 = (v5984 ^ v5859)
   t27 = concat(0x0, ((v6020 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v6024)
   t29 = (v6036 ^ v6034)
   t30 = (v6038 * v6034)
   t31 = (v6049 >> 0x3c)
   t32 = (v6058 >> 0x20)
   t33 = (v6060 >> (zext<64>(extract<7:0>(v6051)) & 0x3f))
   t34 = (v6067 ^ v6045)
   t35 = (v6074 * v6034)
   t36 = (v6081 ^ v5859)
   t37 = concat(0x0, ((v6107 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6111)
   t39 = (v5772 ^ v6121)
   t40 = (v6123 * v6121)
   t41 = (v6134 >> 0x3c)
   t42 = (v6143 >> 0x20)
   t43 = (v6145 >> (zext<64>(extract<7:0>(v6136)) & 0x3f))
   t44 = zext<?>(v6161)
   t45 = (v6152 ^ v6130)
   t46 = (v6189 * v6121)
   t47 = (v6196 ^ v5859)
   t48 = (v6218 - v5623)
   t49 = (v6252 + v6244)
   t50 = zext<?>(v6315)
   t51 = zext<?>(v6318)
   t52 = zext<?>(v6326)
   t53 = zext<?>(v6335)
   t54 = zext<?>(v6340)
   t55 = zext<?>(v6348)
   t56 = zext<?>(v6357)
   t57 = zext<?>(v6366)
   t58 = zext<?>(v6375)
   t59 = (v6383 >> 0x1a)
   t60 = (v6392 >> 0x19)
   t61 = zext<?>(v6403)
   t62 = concat(0x0, ((v6420 == 1) ? 0x1 : 0x0))
   t63 = concat(0x0, (((~(v6437) & ~(v6441)) == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v6445)
   t65 = zext<?>(v6456)
   t66 = zext<?>(v6461)
   t67 = zext<?>(v6469)
   t68 = zext<?>(v6478)
   t69 = zext<?>(v6487)
   t70 = (v6479 << 0x1a)
   t71 = (v6376 | v6495)
   t72 = (v6509 >> 0x34)
   t73 = (v6394 >> 0x33)
   t74 = zext<?>(v6525)
   t75 = concat(0x0, ((v6545 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6549)
   t77 = concat(0x0, ((v6566 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v6574)
   t79 = concat(0x0, (((~(v6591) & ~(v6595)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6616)
   t81 = zext<?>(v6624)
   t82 = concat(0x0, ((v6645 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6649)
   t84 = zext<?>(v6657)
   t85 = zext<?>(v6665)
   t86 = zext<?>(v6674)
   t87 = zext<?>(v6683)
   t88 = (v6692 & v6502)
   t89 = zext<?>(v6701)
   t90 = (v6702 << 0x34)
   t91 = (v6694 | v6710)
   t92 = (v6987 * v6983)
   t93 = (v6985 - v6717)
   t94 = (v6989 - v7021)
   t95 = (v7021 + v7033)
   t96 = (v7045 - v7037)
   t97 = (v7047 + 0xffffffffffffffc8)
   t98 = -(v7037)
   t99 = (v6995 + v7077)
  t100 = (v7001 + v7097)
  t101 = (v7005 - v7113)
  t102 = (v7198 - v6717)
  t103 = (v7212 - v6717)
  t104 = (v7208 + v6717)
  t105 = (v7214 - v7208)
  t106 = (v7200 - v7208)
  t107 = (v7405 - v7352)
  t108 = (v7407 + 0x61)
  t109 = (v7692 - v7694)
  t110 = (0xffffffffffffff9f + (v7352 + v7737))
  t111 = concat(extract<63:8>(v7752), 0x1)
  t112 = (v7807 + v7694)
  t113 = (v8177 - v8179)
  t114 = (v8181 + 0x38)
  t115 = (v8197 + v8179)
  t116 = (v8201 + 0xffffffffffffffc8)
  t117 = zext<?>(v8270)
  t118 = zext<?>(v8280)
  t119 = (v8408 & v8410)
  t120 = (v8412 + v8412)
  t121 = (v8410 + v8427)
  t122 = (v8429 - v8419)
  t123 = (v8431 & v8441)
  t124 = (v8450 >> 0x25)
  t125 = (v8459 >> 0x24)
  t126 = zext<?>(v8468)
  t127 = zext<?>(v8484)
  t128 = (v8433 & v8441)
  t129 = zext<?>(v8508)
  t130 = zext<?>(v8517)
  t131 = (v8518 << 0x25)
  t132 = (v8535 + v8526)
  t133 = (v8608 + v6200)
  t134 = (v9452 ^ v9450)
  t135 = (v9454 * v9450)
  t136 = (v9465 >> 0x3c)
  t137 = (v9474 >> 0x20)
  t138 = (v9476 >> (zext<64>(extract<7:0>(v9467)) & 0x3f))
  t139 = (v9483 ^ v9461)
  t140 = (v9505 * v9450)
  t141 = (v9518 ^ v9516)
  t142 = (v9520 * v9516)
  t143 = (v9531 >> 0x3c)
  t144 = (v9540 >> 0x20)
  t145 = (v9542 >> (zext<64>(extract<7:0>(v9533)) & 0x3f))
  t146 = (v9549 ^ v9527)
  t147 = (v9556 * v9516)
  t148 = (v9512 ^ v9563)
  t149 = (v9574 + v9567)
  t150 = (v9586 ^ v9584)
  t151 = (v9588 * v9584)
  t152 = (v9599 >> 0x3c)
  t153 = (v9608 >> 0x20)
  t154 = (v9610 >> (zext<64>(extract<7:0>(v9601)) & 0x3f))
  t155 = (v9617 ^ v9595)
  t156 = (v9624 * v9584)
  t157 = (v9631 ^ v9563)
  t158 = (v9644 ^ v9642)
  t159 = (v9646 * v9642)
  t160 = (v9657 >> 0x3c)
  t161 = (v9666 >> 0x20)
  t162 = (v9668 >> (zext<64>(extract<7:0>(v9659)) & 0x3f))
  t163 = (v9682 ^ v9635)
  t164 = (v9675 ^ v9653)
  t165 = (v9691 * v9642)
  t166 = (v9698 ^ v9563)
  t167 = (v9709 ^ v9702)
  t168 = (v9711 | v9684)
  t169 = concat(0x0, ((v9730 == 1) ? 0x1 : 0x0))
  t170 = (v9448 ^ v9734)
  t171 = (v9736 * v9734)
  t172 = (v9747 >> 0x3c)
  t173 = (v9756 >> 0x20)
  t174 = (v9758 >> (zext<64>(extract<7:0>(v9749)) & 0x3f))
  t175 = (v9765 ^ v9743)
  t176 = (v9772 * v9734)
  t177 = (v9779 ^ v9563)
  t178 = concat(0x0, ((v9798 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v9804)
  t180 = (v9805 * v9576)
  t181 = -(v10110)
  t182 = (v10133 - v9816)
  t183 = (v10135 + 0x75d9d)
  t184 = (v10593 - v10155)
  t185 = (v10414 + v10595)
  t186 = (v10656 + v10648)
  t187 = (v10648 + v10854)
  t188 = (v10872 - v10683)
  t189 = (v10893 + v10885)
  t190 = (v10920 - v10907)
  t191 = (v10934 ^ v10932)
  t192 = (v10938 * v10932)
  t193 = (v10949 >> 0x3c)
  t194 = (v10958 >> 0x20)
  t195 = (v10960 >> (zext<64>(extract<7:0>(v10951)) & 0x3f))
  t196 = (v10974 + v10922)
  t197 = (v10967 ^ v10945)
  t198 = (v10984 * v10932)
  t199 = (v10997 ^ v10995)
  t200 = (v11001 * v10995)
  t201 = (v11012 >> 0x3c)
  t202 = (v11021 >> 0x20)
  t203 = (v11023 >> (zext<64>(extract<7:0>(v11014)) & 0x3f))
  t204 = (v11030 ^ v11008)
  t205 = (v11037 * v10995)
  t206 = (v11044 ^ v10991)
  t207 = (v10936 ^ v11055)
  t208 = (v11057 * v11055)
  t209 = (v11068 >> 0x3c)
  t210 = (v11077 >> 0x20)
  t211 = (v11079 >> (zext<64>(extract<7:0>(v11070)) & 0x3f))
  t212 = (v11093 ^ v11048)
  t213 = (v11086 ^ v11064)
  t214 = (v11102 * v11055)
  t215 = (v11109 ^ v10991)
  t216 = (v11120 ^ v11113)
  t217 = (v11122 | v11095)
  t218 = (v11138 ^ v11136)
  t219 = (v11153 * v11136)
  t220 = (v11164 >> 0x3c)
  t221 = (v11173 >> 0x20)
  t222 = (v11175 >> (zext<64>(extract<7:0>(v11166)) & 0x3f))
  t223 = (v11182 ^ v11160)
  t224 = (v11189 * v11136)
  t225 = (v11196 ^ v10991)
  t226 = (v11207 ^ v11200)
  t227 = (v11209 | v11129)
  t228 = concat(0x0, ((v11256 == 1) ? 0x1 : 0x0))
  t229 = (v11262 ^ v11260)
  t230 = (v11264 * v11260)
  t231 = (v11275 >> 0x3c)
  t232 = (v11284 >> 0x20)
  t233 = (v11286 >> (zext<64>(extract<7:0>(v11277)) & 0x3f))
  t234 = (v11293 ^ v11271)
  t235 = (v11391 * v11260)
  t236 = (v11398 ^ v10991)
  t237 = (v10648 + v11402)
  t238 = (v11420 - v10683)
  t239 = (v11452 + v11444)
  t240 = (v11313 + v11462)
  t241 = (v11466 + v11464)
  t242 = (v11476 + v10907)
  t243 = (v11492 + v11515)
  t244 = (v11563 * v11559)
  t245 = (v11565 + v11326)
  t246 = (v11577 * v11326)
  t247 = (v11583 * v11559)
  t248 = (v11585 + v11579)
  t249 = (v11625 - v11627)
  t250 = concat(extract<63:8>(v11579), 0x0)
  t251 = concat(extract<63:8>(v11569), 0x1)
  t252 = concat(extract<63:8>(v11569), 0x0)
  t253 = (v11702 + v11627)
  t254 = concat(extract<63:8>(v11608), 0x1)
  t255 = concat(extract<63:8>(v11608), 0x0)
  t256 = (v12077 - v12079)
  t257 = (v12089 - v12091)
  t258 = (v12069 + v12093)
  t259 = (v12113 - v12109)
  t260 = (v12123 + v12115)
  t261 = (v12081 + v11402)
  t262 = (v12137 - v12109)
  t263 = (v12161 + v12153)
  t264 = (v12177 + v12175)
  t265 = (v12179 + v12109)
  t266 = (v12211 + v12203)
  t267 = (v12213 + 0x1db8e)
  t268 = (v12366 + v11867)
  t269 = (v11869 + v12394)
  t270 = zext<?>(v12540)
  t271 = zext<?>(v12631)
  t272 = zext<?>(v12692)
  t273 = zext<?>(v12723)
  t274 = zext<?>(v12754)
  t275 = zext<?>(v12935)
  t276 = zext<?>(v13026)
  t277 = zext<?>(v13087)
  t278 = zext<?>(v13178)
  t279 = (v12400 + v12394)
  t280 = (v13201 & 0xfffffffffffffff0)
  t281 = (v13212 - 0x8)
  t282 = (v13231 + v13229)
  t283 = (v13252 + v13229)
  t284 = (v13233 + 0x140003dc3)
  t285 = (v13281 + v13273)
  t286 = (v13219 - 0x8)
  t287 = (v13293 - 0x128)
  t288 = concat(0x0, (((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0))
  t289 = concat(0x0, ((v13537 == 1) ? 0x1 : 0x0))
  t290 = (v13549 ^ v13416)
  t291 = (v13558 + v13551)
  t292 = zext<?>(v13579)
  t293 = concat(extract<63:8>(v13580), (((v13537 == 1) ? 0x1 : 0x0) | (((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0)))
  t294 = (0xfffffffffffffed8 + v13305)
  t295 = (v13591 - v13474)
  t296 = zext<?>(v13604)
  t297 = (v13595 * v13605)
  t298 = (v13735 - v13706)
  t299 = (v13737 * v13605)
  t300 = (v13593 - v13841)
  t301 = (v13871 ^ v13869)
  t302 = (v13873 * v13869)
  t303 = (v13884 >> 0x3c)
  t304 = (v13893 >> 0x20)
  t305 = (v13895 >> (zext<64>(extract<7:0>(v13886)) & 0x3f))
  t306 = (v13859 * v13605)
  t307 = (v13902 ^ v13880)
  t308 = (v13924 * v13869)
  t309 = (v13937 ^ v13935)
  t310 = (v13939 * v13935)
  t311 = (v13950 >> 0x3c)
  t312 = (v13959 >> 0x20)
  t313 = (v13961 >> (zext<64>(extract<7:0>(v13952)) & 0x3f))
  t314 = (v13968 ^ v13946)
  t315 = (v13975 * v13935)
  t316 = (v13931 ^ v13982)
  t317 = (v13993 + v13986)
  t318 = (v14005 ^ v14003)
  t319 = (v14007 * v14003)
  t320 = (v14018 >> 0x3c)
  t321 = (v14027 >> 0x20)
  t322 = (v14029 >> (zext<64>(extract<7:0>(v14020)) & 0x3f))
  t323 = (v14036 ^ v14014)
  t324 = (v14043 * v14003)
  t325 = (v14050 ^ v13982)
  t326 = (v14063 ^ v14061)
  t327 = (v14065 * v14061)
  t328 = (v14076 >> 0x3c)
  t329 = (v14085 >> 0x20)
  t330 = (v14087 >> (zext<64>(extract<7:0>(v14078)) & 0x3f))
  t331 = (v14101 ^ v14054)
  t332 = (v14094 ^ v14072)
  t333 = (v14110 * v14061)
  t334 = (v14117 ^ v13982)
  t335 = (v14128 ^ v14121)
  t336 = (v14130 | v14103)
  t337 = concat(0x0, ((v14149 == 1) ? 0x1 : 0x0))
  t338 = (v13867 ^ v14153)
  t339 = (v14155 * v14153)
  t340 = (v14166 >> 0x3c)
  t341 = (v14175 >> 0x20)
  t342 = (v14177 >> (zext<64>(extract<7:0>(v14168)) & 0x3f))
  t343 = (v14184 ^ v14162)
  t344 = (v14191 * v14153)
  t345 = (v14198 ^ v13982)
  t346 = concat(0x0, ((v14217 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v14223)
  t348 = (v14224 * v13995)
  t349 = concat(0x0, (((~(v14262) & ~(v14266)) == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v14483)
  t351 = concat(extract<63:8>(v14484), (extract<7:0>(v13416) ^ 0x1))
  t352 = zext<?>(v14497)
  t353 = zext<?>(v14502)
  t354 = -(v14532)
  t355 = (v14555 - v14235)
  t356 = (v14557 + 0x75d9d)
  t357 = (v14565 * v14503)
  t358 = concat(extract<63:8>(v14503), 0x0)
  t359 = (v15015 - v14577)
  t360 = (v14836 + v15017)
  t361 = zext<?>(v15059)
  t362 = concat(0x0, (((~(v13523) & ~(v13527)) == 1) ? 0x1 : 0x0))
  t363 = concat(extract<63:8>(v15060), (extract<7:0>(v14500) & (((~(v13523) & ~(v13527)) == 1) ? 0x1 : 0x0)))
  t364 = (v15079 + v15071)
  t365 = zext<?>(v15090)
  t366 = (v15081 * v15091)
  t367 = (v15071 + v15279)
  t368 = (v15297 - v15108)
  t369 = (v15318 + v15310)
  t370 = (v15345 - v15332)
  t371 = (v15359 ^ v15357)
  t372 = (v15363 * v15357)
  t373 = (v15374 >> 0x3c)
  t374 = (v15383 >> 0x20)
  t375 = (v15385 >> (zext<64>(extract<7:0>(v15376)) & 0x3f))
  t376 = (v15399 + v15347)
  t377 = (v15392 ^ v15370)
  t378 = (v15409 * v15357)
  t379 = (v15422 ^ v15420)
  t380 = (v15426 * v15420)
  t381 = (v15437 >> 0x3c)
  t382 = (v15446 >> 0x20)
  t383 = (v15448 >> (zext<64>(extract<7:0>(v15439)) & 0x3f))
  t384 = (v15455 ^ v15433)
  t385 = (v15462 * v15420)
  t386 = (v15469 ^ v15416)
  t387 = (v15361 ^ v15480)
  t388 = (v15482 * v15480)
  t389 = (v15493 >> 0x3c)
  t390 = (v15502 >> 0x20)
  t391 = (v15504 >> (zext<64>(extract<7:0>(v15495)) & 0x3f))
  t392 = (v15518 ^ v15473)
  t393 = (v15511 ^ v15489)
  t394 = (v15527 * v15480)
  t395 = (v15534 ^ v15416)
  t396 = (v15545 ^ v15538)
  t397 = (v15547 | v15520)
  t398 = (v15563 ^ v15561)
  t399 = (v15578 * v15561)
  t400 = (v15589 >> 0x3c)
  t401 = (v15598 >> 0x20)
  t402 = (v15600 >> (zext<64>(extract<7:0>(v15591)) & 0x3f))
  t403 = (v15607 ^ v15585)
  t404 = (v15614 * v15561)
  t405 = (v15621 ^ v15416)
  t406 = (v15632 ^ v15625)
  t407 = zext<?>(v15641)
  t408 = concat(extract<63:8>(v15642), (extract<7:0>(v14500) & (((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0)))
  t409 = zext<?>(v15654)
  t410 = (v15401 * v15655)
  t411 = (v15634 | v15554)
  t412 = concat(0x0, ((v15684 == 1) ? 0x1 : 0x0))
  t413 = (v15690 ^ v15688)
  t414 = (v15692 * v15688)
  t415 = (v15703 >> 0x3c)
  t416 = (v15712 >> 0x20)
  t417 = (v15714 >> (zext<64>(extract<7:0>(v15705)) & 0x3f))
  t418 = zext<?>(v15812)
  t419 = (v15721 ^ v15699)
  t420 = (v15820 * v15688)
  t421 = (v15827 ^ v15416)
  t422 = (v15071 + v15831)
  t423 = (v15849 - v15108)
  t424 = (v15865 - v15668)
  t425 = (v15881 + v15873)
  t426 = (v15741 + v15891)
  t427 = (v15895 + v15893)
  t428 = (v15905 + v15332)
  t429 = (v15913 + v15668)
  t430 = (v15883 * v15813)
  t431 = (v15921 + v15944)
  t432 = (v15946 + v15940)
  t433 = (v15986 * v15754)
  t434 = (v15992 * v15988)
  t435 = (v15994 + v15754)
  t436 = (v16006 * v15754)
  t437 = (v16012 * v15988)
  t438 = (v16014 + v16008)
  t439 = (v15813 | v15655)
  t440 = (v16018 * v16026)
  t441 = (v16033 + v15998)
  t442 = concat(extract<63:8>(v15795), (extract<7:0>(v13416) ^ 0x1))
  t443 = zext<?>(v16068)
  t444 = concat(extract<63:8>(v16008), ((v14241 == 1) ? 0x1 : 0x0))
  t445 = concat(extract<63:8>(v16069), ((extract<7:0>(v13416) ^ 0x1) | ((v14241 == 1) ? 0x1 : 0x0)))
  t446 = concat(extract<63:8>(v15998), 0x1)
  t447 = concat(extract<63:8>(v15998), (0x1 | ((v14241 == 1) ? 0x1 : 0x0)))
  t448 = concat(extract<63:8>(v15998), ((0x1 | ((v14241 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13416) ^ 0x1) | ((v14241 == 1) ? 0x1 : 0x0))))
  t449 = (v15977 | v16026)
  t450 = zext<?>(v16117)
  t451 = (v16109 | v16118)
  t452 = (v16127 * v16058)
  t453 = (v16146 * v16148)
  t454 = (v16154 * v16150)
  t455 = (v16156 + v16148)
  t456 = (v16176 * v16150)
  t457 = (v16178 + v16172)
  t458 = (v16182 * v16026)
  t459 = (v16190 + v16168)
  t460 = -(v16091)
  t461 = concat(extract<63:8>(v15795), ((extract<7:0>(v13416) ^ 0x1) | ((v13537 == 1) ? 0x1 : 0x0)))
  t462 = concat(extract<63:8>(v16037), 0x1)
  t463 = concat(extract<63:8>(v16037), (0x1 | ((v13537 == 1) ? 0x1 : 0x0)))
  t464 = concat(extract<63:8>(v16037), ((0x1 | ((v13537 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13416) ^ 0x1) | ((v13537 == 1) ? 0x1 : 0x0))))
  t465 = zext<?>(v16375)
  t466 = (v16376 | v16026)
  t467 = (v16378 * v16269)
  t468 = (v16385 + v16091)
  t469 = (v16408 ^ v16410)
  t470 = (v16297 - v16412)
  t471 = (v16427 + v16419)
  t472 = (v16429 * v15979)
  t473 = (v16437 + v16412)
  t474 = (v16449 - v16441)
  t475 = (v16459 + v16441)
  t476 = (v16451 * v16026)
  t477 = (v16461 + v16469)
  t478 = (v16492 ^ v16410)
  t479 = (v16501 + v16494)
  t480 = (v16511 - v16513)
  t481 = (v16523 - v16525)
  t482 = (v16503 + v16527)
  t483 = (v16535 * v15979)
  t484 = (v16547 - v16543)
  t485 = (v16557 + v16549)
  t486 = (v16559 * v15655)
  t487 = (v16515 + v15831)
  t488 = (v16571 - v16543)
  t489 = (v16579 - v16567)
  t490 = (v16595 + v16587)
  t491 = (v16597 * v15813)
  t492 = (v16513 + v16525)
  t493 = (v16611 + v16609)
  t494 = (v16613 + v16543)
  t495 = (v16621 + v16567)
  t496 = (v16629 + v16605)
  t497 = (v16645 + v16637)
  t498 = (v16647 + 0x1db8e)
  t499 = (v16609 + v16645)
  t500 = (v16718 * v16711)
  t501 = (v16711 * v16724)
  t502 = (v16730 + v16726)
  t503 = (v16732 * v15979)
  t504 = (v16726 - v16740)
  t505 = (v16744 + v16752)
  t506 = (v16754 + 0xea573)
  t507 = (v16762 * v16026)
  t508 = (v16720 + v16513)
  t509 = (v16774 + v16740)
  t510 = (v16782 + v16770)
  t511 = (v16798 + v16790)
  t512 = (v16800 + v16299)
  t513 = (v13307 + 0x128)
  t514 = (v16816 + 0x8)
  t515 = (v16828 - 0x8)
  t516 = (v16830 + 0x8)
  t517 = (0x1c0 + v16905)
  t518 = (v16906 + 0x8)
  t519 = extract<63:56>(v2048)
  t520 = extract<55:48>(v2048)
  t521 = extract<47:40>(v2048)
  t522 = extract<39:32>(v2048)
  t523 = extract<31:24>(v2048)
  t524 = extract<23:16>(v2048)
  t525 = extract<15:8>(v2048)
  t526 = extract<63:56>(v2050)
  t527 = extract<55:48>(v2050)
  t528 = extract<47:40>(v2050)
  t529 = extract<39:32>(v2050)
  t530 = extract<31:24>(v2050)
  t531 = extract<23:16>(v2050)
  t532 = extract<15:8>(v2050)
  t533 = extract<63:56>(v2054)
  t534 = extract<55:48>(v2054)
  t535 = extract<47:40>(v2054)
  t536 = extract<39:32>(v2054)
  t537 = extract<31:24>(v2054)
  t538 = extract<23:16>(v2054)
  t539 = extract<15:8>(v2054)
  t540 = extract<63:56>(v2058)
  t541 = extract<55:48>(v2058)
  t542 = extract<47:40>(v2058)
  t543 = extract<39:32>(v2058)
  t544 = extract<31:24>(v2058)
  t545 = extract<23:16>(v2058)
  t546 = extract<15:8>(v2058)
  t547 = extract<63:56>(v2056)
  t548 = extract<55:48>(v2056)
  t549 = extract<47:40>(v2056)
  t550 = extract<39:32>(v2056)
  t551 = extract<31:24>(v2056)
  t552 = extract<23:16>(v2056)
  t553 = extract<15:8>(v2056)
  t554 = extract<63:56>(v2051)
  t555 = extract<55:48>(v2051)
  t556 = extract<47:40>(v2051)
  t557 = extract<39:32>(v2051)
  t558 = extract<31:24>(v2051)
  t559 = extract<23:16>(v2051)
  t560 = extract<15:8>(v2051)
  t561 = extract<63:56>(v2053)
  t562 = extract<55:48>(v2053)
  t563 = extract<47:40>(v2053)
  t564 = extract<39:32>(v2053)
  t565 = extract<31:24>(v2053)
  t566 = extract<23:16>(v2053)
  t567 = extract<15:8>(v2053)
  t568 = extract<63:56>(v2055)
  t569 = extract<55:48>(v2055)
  t570 = extract<47:40>(v2055)
  t571 = extract<39:32>(v2055)
  t572 = extract<31:24>(v2055)
  t573 = extract<23:16>(v2055)
  t574 = extract<15:8>(v2055)
  t575 = extract<63:56>(v2057)
  t576 = extract<55:48>(v2057)
  t577 = extract<47:40>(v2057)
  t578 = extract<39:32>(v2057)
  t579 = extract<31:24>(v2057)
  t580 = extract<23:16>(v2057)
  t581 = extract<15:8>(v2057)
  t582 = extract<63:56>(v2403)
  t583 = extract<55:48>(v2403)
  t584 = extract<47:40>(v2403)
  t585 = extract<39:32>(v2403)
  t586 = extract<31:24>(v2403)
  t587 = extract<23:16>(v2403)
  t588 = extract<15:8>(v2403)
  t589 = extract<63:56>(v2059)
  t590 = extract<55:48>(v2059)
  t591 = extract<47:40>(v2059)
  t592 = extract<39:32>(v2059)
  t593 = extract<31:24>(v2059)
  t594 = extract<23:16>(v2059)
  t595 = extract<15:8>(v2059)
  t596 = extract<63:56>(v2049)
  t597 = extract<55:48>(v2049)
  t598 = extract<47:40>(v2049)
  t599 = extract<39:32>(v2049)
  t600 = extract<31:24>(v2049)
  t601 = extract<23:16>(v2049)
  t602 = extract<15:8>(v2049)
  t603 = extract<63:56>(v2805)
  t604 = extract<55:48>(v2805)
  t605 = extract<47:40>(v2805)
  t606 = extract<39:32>(v2805)
  t607 = extract<31:24>(v2805)
  t608 = extract<23:16>(v2805)
  t609 = extract<15:8>(v2805)
  t610 = extract<63:56>(v2818)
  t611 = extract<55:48>(v2818)
  t612 = extract<47:40>(v2818)
  t613 = extract<39:32>(v2818)
  t614 = extract<31:24>(v2818)
  t615 = extract<23:16>(v2818)
  t616 = extract<15:8>(v2818)
  t617 = extract<63:56>(v2870)
  t618 = extract<55:48>(v2870)
  t619 = extract<47:40>(v2870)
  t620 = extract<39:32>(v2870)
  t621 = extract<31:24>(v2870)
  t622 = extract<23:16>(v2870)
  t623 = extract<15:8>(v2870)
  t624 = extract<63:56>(v2951)
  t625 = extract<55:48>(v2951)
  t626 = extract<47:40>(v2951)
  t627 = extract<39:32>(v2951)
  t628 = extract<31:24>(v2951)
  t629 = extract<23:16>(v2951)
  t630 = extract<15:8>(v2951)
  t631 = extract<63:56>(v2977)
  t632 = extract<55:48>(v2977)
  t633 = extract<47:40>(v2977)
  t634 = extract<39:32>(v2977)
  t635 = extract<31:24>(v2977)
  t636 = extract<23:16>(v2977)
  t637 = extract<15:8>(v2977)
  t638 = extract<63:56>(v3029)
  t639 = extract<55:48>(v3029)
  t640 = extract<47:40>(v3029)
  t641 = extract<39:32>(v3029)
  t642 = extract<31:24>(v3029)
  t643 = extract<23:16>(v3029)
  t644 = extract<15:8>(v3029)
  t645 = (v5898 - v5905)
  t646 = extract<31:0>(v5924)
  t647 = (v5998 - v6005)
  t648 = extract<31:0>(v6022)
  t649 = (v6085 - v6092)
  t650 = extract<31:0>(v6109)
  t651 = ((v6107 == 1) ? 0x1 : 0x0)
  t652 = (v6024 & v6111)
  t653 = extract<63:56>(v6200)
  t654 = extract<55:48>(v6200)
  t655 = extract<47:40>(v6200)
  t656 = extract<39:32>(v6200)
  t657 = extract<31:24>(v6200)
  t658 = extract<23:16>(v6200)
  t659 = extract<15:8>(v6200)
  t660 = extract<31:0>(v6313)
  t661 = (v6315 & 0x19f01c5)
  t662 = (v6318 + v6318)
  t663 = extract<31:0>((v6313 + v6311))
  t664 = (v6335 & 0x3ffffff)
  t665 = -(v6326)
  t666 = (v6348 + extract<31:0>(v6313))
  t667 = (v6357 + 0x19f01c5)
  t668 = (v6366 & 0x3ffffff)
  t669 = (extract<31:0>(v6396) & 0x356afda)
  t670 = (v6340 - 0x19f01c5)
  t671 = (v6375 - v6340)
  t672 = (extract<31:0>(v6385) + extract<31:0>(v6426))
  t673 = extract<31:0>((v6446 + v6454))
  t674 = (v6456 & 0x3ffffff)
  t675 = (v6456 - v6403)
  t676 = (v6469 - extract<31:0>(v6443))
  t677 = (0x3ffffff & v6478)
  t678 = (extract<31:0>(v6518) & 0x7a7)
  t679 = (v6445 & 0x3ffffff)
  t680 = (extract<31:0>(v6547) & extract<31:0>(v6426))
  t681 = (v6461 - 0x3ab57ed)
  t682 = (extract<31:0>(v6572) | v6549)
  t683 = (v6487 - v6461)
  t684 = (v6403 | extract<31:0>(v6443))
  t685 = -(v6616)
  t686 = (v6624 & 0x3ffffff)
  t687 = (extract<31:0>(v6647) & extract<31:0>(v6443))
  t688 = (v6649 | extract<31:0>(v6597))
  t689 = (v6657 + v6525)
  t690 = (v6574 + extract<31:0>(v6511))
  t691 = (v6674 - v6665)
  t692 = (v6683 + 0xbd3)
  t693 = extract<63:56>(v7306)
  t694 = extract<55:48>(v7306)
  t695 = extract<47:40>(v7306)
  t696 = extract<39:32>(v7306)
  t697 = extract<31:24>(v7306)
  t698 = extract<23:16>(v7306)
  t699 = extract<15:8>(v7306)
  t700 = extract<63:56>(v7483)
  t701 = extract<55:48>(v7483)
  t702 = extract<47:40>(v7483)
  t703 = extract<39:32>(v7483)
  t704 = extract<31:24>(v7483)
  t705 = extract<23:16>(v7483)
  t706 = extract<15:8>(v7483)
  t707 = extract<63:56>(v7181)
  t708 = extract<55:48>(v7181)
  t709 = extract<47:40>(v7181)
  t710 = extract<39:32>(v7181)
  t711 = extract<31:24>(v7181)
  t712 = extract<23:16>(v7181)
  t713 = extract<15:8>(v7181)
  t714 = extract<63:56>(v7739)
  t715 = extract<55:48>(v7739)
  t716 = extract<47:40>(v7739)
  t717 = extract<39:32>(v7739)
  t718 = extract<31:24>(v7739)
  t719 = extract<23:16>(v7739)
  t720 = extract<15:8>(v7739)
  t721 = extract<63:56>(v7752)
  t722 = extract<55:48>(v7752)
  t723 = extract<47:40>(v7752)
  t724 = extract<39:32>(v7752)
  t725 = extract<31:24>(v7752)
  t726 = extract<23:16>(v7752)
  t727 = extract<15:8>(v7752)
  t728 = extract<63:56>(v7811)
  t729 = extract<55:48>(v7811)
  t730 = extract<47:40>(v7811)
  t731 = extract<39:32>(v7811)
  t732 = extract<31:24>(v7811)
  t733 = extract<23:16>(v7811)
  t734 = extract<15:8>(v7811)
  t735 = extract<63:56>(v8209)
  t736 = extract<55:48>(v8209)
  t737 = extract<47:40>(v8209)
  t738 = extract<39:32>(v8209)
  t739 = extract<31:24>(v8209)
  t740 = extract<23:16>(v8209)
  t741 = extract<15:8>(v8209)
  t742 = (extract<31:0>(v8268) & extract<31:0>(v6022))
  t743 = (extract<31:0>(v8461) & 0x3b82d23)
  t744 = (v8443 - v8427)
  t745 = (extract<31:0>(v8452) + zext<?>(v8478))
  t746 = (v8443 - v8493)
  t747 = (v8484 - (v8468 + zext<?>(v8502)))
  t748 = (v8508 + 0x5dc1691)
  t749 = extract<63:56>(v8872)
  t750 = extract<55:48>(v8872)
  t751 = extract<47:40>(v8872)
  t752 = extract<39:32>(v8872)
  t753 = extract<31:24>(v8872)
  t754 = extract<23:16>(v8872)
  t755 = extract<15:8>(v8872)
  t756 = (v9783 - v9790)
  t757 = (extract<31:0>(v9802) & extract<31:0>(v9732))
  t758 = extract<63:56>(v9816)
  t759 = extract<55:48>(v9816)
  t760 = extract<47:40>(v9816)
  t761 = extract<39:32>(v9816)
  t762 = extract<31:24>(v9816)
  t763 = extract<23:16>(v9816)
  t764 = extract<15:8>(v9816)
  t765 = extract<63:56>(v10112)
  t766 = extract<55:48>(v10112)
  t767 = extract<47:40>(v10112)
  t768 = extract<39:32>(v10112)
  t769 = extract<31:24>(v10112)
  t770 = extract<23:16>(v10112)
  t771 = extract<15:8>(v10112)
  t772 = extract<63:56>(v10151)
  t773 = extract<55:48>(v10151)
  t774 = extract<47:40>(v10151)
  t775 = extract<39:32>(v10151)
  t776 = extract<31:24>(v10151)
  t777 = extract<23:16>(v10151)
  t778 = extract<15:8>(v10151)
  t779 = extract<63:56>(v10683)
  t780 = extract<55:48>(v10683)
  t781 = extract<47:40>(v10683)
  t782 = extract<39:32>(v10683)
  t783 = extract<31:24>(v10683)
  t784 = extract<23:16>(v10683)
  t785 = extract<15:8>(v10683)
  t786 = extract<63:56>(v10907)
  t787 = extract<55:48>(v10907)
  t788 = extract<47:40>(v10907)
  t789 = extract<39:32>(v10907)
  t790 = extract<31:24>(v10907)
  t791 = extract<23:16>(v10907)
  t792 = extract<15:8>(v10907)
  t793 = extract<63:56>(v10999)
  t794 = extract<55:48>(v10999)
  t795 = extract<47:40>(v10999)
  t796 = extract<39:32>(v10999)
  t797 = extract<31:24>(v10999)
  t798 = extract<23:16>(v10999)
  t799 = extract<15:8>(v10999)
  t800 = extract<63:56>(v11341)
  t801 = extract<55:48>(v11341)
  t802 = extract<47:40>(v11341)
  t803 = extract<39:32>(v11341)
  t804 = extract<31:24>(v11341)
  t805 = extract<23:16>(v11341)
  t806 = extract<15:8>(v11341)
  t807 = extract<63:56>(v11402)
  t808 = extract<55:48>(v11402)
  t809 = extract<47:40>(v11402)
  t810 = extract<39:32>(v11402)
  t811 = extract<31:24>(v11402)
  t812 = extract<23:16>(v11402)
  t813 = extract<15:8>(v11402)
  t814 = extract<63:56>(v11525)
  t815 = extract<55:48>(v11525)
  t816 = extract<47:40>(v11525)
  t817 = extract<39:32>(v11525)
  t818 = extract<31:24>(v11525)
  t819 = extract<23:16>(v11525)
  t820 = extract<15:8>(v11525)
  t821 = extract<63:56>(v11867)
  t822 = extract<55:48>(v11867)
  t823 = extract<47:40>(v11867)
  t824 = extract<39:32>(v11867)
  t825 = extract<31:24>(v11867)
  t826 = extract<23:16>(v11867)
  t827 = extract<15:8>(v11867)
  t828 = extract<63:56>(v11608)
  t829 = extract<55:48>(v11608)
  t830 = extract<47:40>(v11608)
  t831 = extract<39:32>(v11608)
  t832 = extract<31:24>(v11608)
  t833 = extract<23:16>(v11608)
  t834 = extract<15:8>(v11608)
  t835 = extract<63:56>(v11706)
  t836 = extract<55:48>(v11706)
  t837 = extract<47:40>(v11706)
  t838 = extract<39:32>(v11706)
  t839 = extract<31:24>(v11706)
  t840 = extract<23:16>(v11706)
  t841 = extract<15:8>(v11706)
  t842 = extract<63:56>(v12215)
  t843 = extract<55:48>(v12215)
  t844 = extract<47:40>(v12215)
  t845 = extract<39:32>(v12215)
  t846 = extract<31:24>(v12215)
  t847 = extract<23:16>(v12215)
  t848 = extract<15:8>(v12215)
  t849 = concat(v11964, v11965, v11966, v11967, v11968, v11969, v11970, v11971, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t850 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t851 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t852 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v11916, v11917, v11918, v11919, v11920, v11921, v11922, v11923)
  t853 = concat(v7820, v7821, v7822, v7823, v7824, v7825, v7826, v7827, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t854 = concat(v11894, v11895, v11896, v11897, v11898, v11899, v11900, v11901, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t855 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t856 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v7742, v7743, v7744, v7745, v7746, v7747, v7748, v7749)
  t857 = concat(v11883, v11884, v11885, v11886, v11887, v11888, v11889, v11890, v11872, v11873, v11874, v11875, v11876, v11877, v11878, v11879)
  t858 = extract<63:56>(v13233)
  t859 = extract<55:48>(v13233)
  t860 = extract<47:40>(v13233)
  t861 = extract<39:32>(v13233)
  t862 = extract<31:24>(v13233)
  t863 = extract<23:16>(v13233)
  t864 = extract<15:8>(v13233)
  t865 = extract<63:56>(v13254)
  t866 = extract<55:48>(v13254)
  t867 = extract<47:40>(v13254)
  t868 = extract<39:32>(v13254)
  t869 = extract<31:24>(v13254)
  t870 = extract<23:16>(v13254)
  t871 = extract<15:8>(v13254)
  t872 = extract<63:56>(v12390)
  t873 = extract<55:48>(v12390)
  t874 = extract<47:40>(v12390)
  t875 = extract<39:32>(v12390)
  t876 = extract<31:24>(v12390)
  t877 = extract<23:16>(v12390)
  t878 = extract<15:8>(v12390)
  t879 = (v13416 - v13487)
  t880 = (v13416 - v13519)
  t881 = (v13416 - v13533)
  t882 = ((v13537 == 1) ? 0x1 : 0x0)
  t883 = extract<63:56>(v13560)
  t884 = extract<55:48>(v13560)
  t885 = extract<47:40>(v13560)
  t886 = extract<39:32>(v13560)
  t887 = extract<31:24>(v13560)
  t888 = extract<23:16>(v13560)
  t889 = extract<15:8>(v13560)
  t890 = extract<31:0>(v13543)
  t891 = (((v13537 == 1) ? 0x1 : 0x0) | (((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0))
  t892 = zext<?>(v13603)
  t893 = extract<63:56>(v13607)
  t894 = extract<55:48>(v13607)
  t895 = extract<47:40>(v13607)
  t896 = extract<39:32>(v13607)
  t897 = extract<31:24>(v13607)
  t898 = extract<23:16>(v13607)
  t899 = extract<15:8>(v13607)
  t900 = extract<63:56>(v13745)
  t901 = extract<55:48>(v13745)
  t902 = extract<47:40>(v13745)
  t903 = extract<39:32>(v13745)
  t904 = extract<31:24>(v13745)
  t905 = extract<23:16>(v13745)
  t906 = extract<15:8>(v13745)
  t907 = extract<63:56>(v13909)
  t908 = extract<55:48>(v13909)
  t909 = extract<47:40>(v13909)
  t910 = extract<39:32>(v13909)
  t911 = extract<31:24>(v13909)
  t912 = extract<23:16>(v13909)
  t913 = extract<15:8>(v13909)
  t914 = (v14202 - v14209)
  t915 = (extract<31:0>(v14221) & extract<31:0>(v14151))
  t916 = (v13416 - v14237)
  t917 = ((v14241 == 1) ? 0x1 : 0x0)
  t918 = (v13416 - v14251)
  t919 = extract<31:0>(v13416)
  t920 = (extract<7:0>(v13416) ^ 0x1)
  t921 = (v14497 & extract<31:0>(v14268))
  t922 = extract<63:56>(v14503)
  t923 = extract<55:48>(v14503)
  t924 = extract<47:40>(v14503)
  t925 = extract<39:32>(v14503)
  t926 = extract<31:24>(v14502)
  t927 = extract<23:16>(v14502)
  t928 = extract<15:8>(v14502)
  t929 = extract<63:56>(v14235)
  t930 = extract<55:48>(v14235)
  t931 = extract<47:40>(v14235)
  t932 = extract<39:32>(v14235)
  t933 = extract<31:24>(v14235)
  t934 = extract<23:16>(v14235)
  t935 = extract<15:8>(v14235)
  t936 = extract<63:56>(v14534)
  t937 = extract<55:48>(v14534)
  t938 = extract<47:40>(v14534)
  t939 = extract<39:32>(v14534)
  t940 = extract<31:24>(v14534)
  t941 = extract<23:16>(v14534)
  t942 = extract<15:8>(v14534)
  t943 = extract<63:56>(v14573)
  t944 = extract<55:48>(v14573)
  t945 = extract<47:40>(v14573)
  t946 = extract<39:32>(v14573)
  t947 = extract<31:24>(v14573)
  t948 = extract<23:16>(v14573)
  t949 = extract<15:8>(v14573)
  t950 = extract<63:56>(v14500)
  t951 = extract<55:48>(v14500)
  t952 = extract<47:40>(v14500)
  t953 = extract<39:32>(v14500)
  t954 = extract<31:24>(v14500)
  t955 = extract<23:16>(v14500)
  t956 = extract<15:8>(v14500)
  t957 = extract<31:0>(v14500)
  t958 = (extract<7:0>(v14500) & (((~(v13523) & ~(v13527)) == 1) ? 0x1 : 0x0))
  t959 = zext<?>(v15089)
  t960 = extract<63:56>(v15091)
  t961 = extract<55:48>(v15091)
  t962 = extract<47:40>(v15091)
  t963 = extract<39:32>(v15091)
  t964 = extract<31:24>(v15090)
  t965 = extract<23:16>(v15090)
  t966 = extract<15:8>(v15090)
  t967 = extract<63:56>(v15108)
  t968 = extract<55:48>(v15108)
  t969 = extract<47:40>(v15108)
  t970 = extract<39:32>(v15108)
  t971 = extract<31:24>(v15108)
  t972 = extract<23:16>(v15108)
  t973 = extract<15:8>(v15108)
  t974 = extract<63:56>(v15332)
  t975 = extract<55:48>(v15332)
  t976 = extract<47:40>(v15332)
  t977 = extract<39:32>(v15332)
  t978 = extract<31:24>(v15332)
  t979 = extract<23:16>(v15332)
  t980 = extract<15:8>(v15332)
  t981 = extract<63:56>(v15424)
  t982 = extract<55:48>(v15424)
  t983 = extract<47:40>(v15424)
  t984 = extract<39:32>(v15424)
  t985 = extract<31:24>(v15424)
  t986 = extract<23:16>(v15424)
  t987 = extract<15:8>(v15424)
  t988 = (extract<7:0>(v14500) & (((~(v13498) & ~(v13502)) == 1) ? 0x1 : 0x0))
  t989 = zext<?>(v15653)
  t990 = extract<63:56>(v15655)
  t991 = extract<55:48>(v15655)
  t992 = extract<47:40>(v15655)
  t993 = extract<39:32>(v15655)
  t994 = extract<31:24>(v15654)
  t995 = extract<23:16>(v15654)
  t996 = extract<15:8>(v15654)
  t997 = extract<63:56>(v13210)
  t998 = extract<55:48>(v13210)
  t999 = extract<47:40>(v13210)
  t1000 = extract<39:32>(v13210)
  t1001 = extract<31:24>(v13210)
  t1002 = extract<23:16>(v13210)
  t1003 = extract<15:8>(v13210)
  t1004 = extract<63:56>(v15741)
  t1005 = extract<55:48>(v15741)
  t1006 = extract<47:40>(v15741)
  t1007 = extract<39:32>(v15741)
  t1008 = extract<31:24>(v15741)
  t1009 = extract<23:16>(v15741)
  t1010 = extract<15:8>(v15741)
  t1011 = extract<63:56>(v15795)
  t1012 = extract<55:48>(v15795)
  t1013 = extract<47:40>(v15795)
  t1014 = extract<39:32>(v15795)
  t1015 = extract<31:24>(v15795)
  t1016 = extract<23:16>(v15795)
  t1017 = extract<15:8>(v15795)
  t1018 = (extract<31:0>(v15644) & extract<31:0>(v15686))
  t1019 = extract<63:56>(v15831)
  t1020 = extract<55:48>(v15831)
  t1021 = extract<47:40>(v15831)
  t1022 = extract<39:32>(v15831)
  t1023 = extract<31:24>(v15831)
  t1024 = extract<23:16>(v15831)
  t1025 = extract<15:8>(v15831)
  t1026 = extract<63:56>(v15813)
  t1027 = extract<55:48>(v15813)
  t1028 = extract<47:40>(v15813)
  t1029 = extract<39:32>(v15813)
  t1030 = extract<31:24>(v15812)
  t1031 = extract<23:16>(v15812)
  t1032 = extract<15:8>(v15812)
  t1033 = extract<63:56>(v15954)
  t1034 = extract<55:48>(v15954)
  t1035 = extract<47:40>(v15954)
  t1036 = extract<39:32>(v15954)
  t1037 = extract<31:24>(v15954)
  t1038 = extract<23:16>(v15954)
  t1039 = extract<15:8>(v15954)
  t1040 = extract<31:0>(v16066)
  t1041 = ((0x1 | ((v14241 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13416) ^ 0x1) | ((v14241 == 1) ? 0x1 : 0x0)))
  t1042 = zext<?>(v16116)
  t1043 = extract<63:56>(v16299)
  t1044 = extract<55:48>(v16299)
  t1045 = extract<47:40>(v16299)
  t1046 = extract<39:32>(v16299)
  t1047 = extract<31:24>(v16299)
  t1048 = extract<23:16>(v16299)
  t1049 = extract<15:8>(v16299)
  t1050 = extract<63:56>(v16037)
  t1051 = extract<55:48>(v16037)
  t1052 = extract<47:40>(v16037)
  t1053 = extract<39:32>(v16037)
  t1054 = extract<31:24>(v16037)
  t1055 = extract<23:16>(v16037)
  t1056 = extract<15:8>(v16037)
  t1057 = extract<63:56>(v16138)
  t1058 = extract<55:48>(v16138)
  t1059 = extract<47:40>(v16138)
  t1060 = extract<39:32>(v16138)
  t1061 = extract<31:24>(v16138)
  t1062 = extract<23:16>(v16138)
  t1063 = extract<15:8>(v16138)
  t1064 = extract<63:56>(v16194)
  t1065 = extract<55:48>(v16194)
  t1066 = extract<47:40>(v16194)
  t1067 = extract<39:32>(v16194)
  t1068 = extract<31:24>(v16194)
  t1069 = extract<23:16>(v16194)
  t1070 = extract<15:8>(v16194)
  t1071 = ((0x1 | ((v13537 == 1) ? 0x1 : 0x0)) & ((extract<7:0>(v13416) ^ 0x1) | ((v13537 == 1) ? 0x1 : 0x0)))
  t1072 = zext<?>(v16374)
  t1073 = extract<63:56>(v16389)
  t1074 = extract<55:48>(v16389)
  t1075 = extract<47:40>(v16389)
  t1076 = extract<39:32>(v16389)
  t1077 = extract<31:24>(v16389)
  t1078 = extract<23:16>(v16389)
  t1079 = extract<15:8>(v16389)
  t1080 = extract<63:56>(v16473)
  t1081 = extract<55:48>(v16473)
  t1082 = extract<47:40>(v16473)
  t1083 = extract<39:32>(v16473)
  t1084 = extract<31:24>(v16473)
  t1085 = extract<23:16>(v16473)
  t1086 = extract<15:8>(v16473)
  t1087 = extract<63:56>(v16649)
  t1088 = extract<55:48>(v16649)
  t1089 = extract<47:40>(v16649)
  t1090 = extract<39:32>(v16649)
  t1091 = extract<31:24>(v16649)
  t1092 = extract<23:16>(v16649)
  t1093 = extract<15:8>(v16649)
  t1094 = extract<63:56>(v16690)
  t1095 = extract<55:48>(v16690)
  t1096 = extract<47:40>(v16690)
  t1097 = extract<39:32>(v16690)
  t1098 = extract<31:24>(v16690)
  t1099 = extract<23:16>(v16690)
  t1100 = extract<15:8>(v16690)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421835c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b1d426: mov rbp, rsp
    rbp = v2770;

    // 0x141b1d430: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b1d43b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b1d447: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141b1d453: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141b1d45b: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141b1d487: mov r10, rsi
    r10 = v2866;

    // 0x141b1d48a: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141b1d4ad: mov rsi, rcx
    rsi = v2831;

    // 0x141b1d4b0: mov r9, rcx
    r9 = v2831;

    // 0x141b1d4bd: mov r13, rsi
    r13 = v2909;

    // 0x141b1d4cd: mov rax, r14
    rax = v2883;

    // 0x141b1d4d0: sub rax, rdx
    rax = t1;

    // 0x141b1d4d7: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x141b1d4e3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141b1d4f2: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141b1d501: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141b1d52e: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141b1d5a9: mov rcx, rax
    rcx = v3131;

    // 0x141b1d5c4: mov rdx, rsi
    rdx = v2964;

    // 0x141b1d5de: mov r11, r10
    r11 = v2868;

    // 0x141b1d61e: mov rax, rdx
    rax = v3295;

    // 0x141b1d621: mov r10, rdx
    r10 = v3295;

    // 0x141b1d657: mov rax, rcx
    rax = v3361;

    // 0x141b1d661: mov rdx, rcx
    rdx = v3361;

    // 0x141b1d673: add rdx, rax
    rdx = v3380;

    // 0x141b1d68a: mov rdx, rcx
    rdx = v3428;

    // 0x141b1d68d: mov r11, rcx
    r11 = v3428;

    // 0x141b1d697: mov rcx, rdx
    rcx = v3443;

    // 0x141b1d69e: mov rbx, rdx
    rbx = v3443;

    // 0x141b1d6b5: mov rsi, r11
    rsi = v3434;

    // 0x141b1d6b8: mov r15, r11
    r15 = v3434;

    // 0x141b1d6c2: mov rcx, rsi
    rcx = v3492;

    // 0x141b1d6c9: mov r11, rsi
    r11 = v3492;

    // 0x141b1d70b: mov rdx, r15
    rdx = v3483;

    // 0x141b1d719: mov rcx, rdx
    rcx = v3601;

    // 0x141b1d720: mov rsi, rdx
    rsi = v3601;

    // 0x141b1d727: shr rsi, cl
    rsi = v3616;

    // 0x141b1d764: mov rdx, r15
    rdx = v3483;

    // 0x141b1d76e: mov rcx, rdx
    rcx = v3708;

    // 0x141b1d775: mov rsi, rdx
    rsi = v3708;

    // 0x141b1d7a7: mov rcx, rax
    rcx = v3791;

    // 0x141b1d7c7: mov rdi, rdx
    rdi = v3824;

    // 0x141b1d7ce: add rax, r9
    rax = v3816;

    // 0x141b1d7f0: mov r14, r10
    r14 = v3299;

    // 0x141b1d82d: mov r9, r8
    r9 = v3860;

    // 0x141b1d837: mov rcx, r9
    rcx = v4009;

    // 0x141b1d83e: mov r11, r9
    r11 = v4009;

    // 0x141b1d855: mov r15, r8
    r15 = v3860;

    // 0x141b1d85f: mov rcx, r15
    rcx = v4056;

    // 0x141b1d866: mov r9, r15
    r9 = v4056;

    // 0x141b1d888: mov rbx, r8
    rbx = v3860;

    // 0x141b1d892: mov rcx, rbx
    rcx = v4118;

    // 0x141b1d899: mov r15, rbx
    r15 = v4118;

    // 0x141b1d8db: mov rcx, r8
    rcx = v4199;

    // 0x141b1d8e2: mov rbx, r8
    rbx = v4199;

    // 0x141b1d91d: or r11, rdi
    r11 = v3835;

    // 0x141b1d920: mov r9, r14
    r9 = v3900;

    // 0x141b1d92b: add rax, r13
    rax = v2925;

    // 0x141b1d932: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2868;

    // 0x141b1d948: mov r10, qword ptr [rbp - 0x50]
    r10 = v2833;

    // 0x141b1d97f: add rax, r13
    rax = v2925;

    // 0x141b1d992: lea r15, [rax + r13]
    r15 = v2925;

    // 0x141b1d9a6: add rax, r13
    rax = v2925;

    // 0x141b1d9c8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3042;

    // 0x141b1d9cf: mov r8, rsi
    r8 = v4526;

    // 0x141b1d9d2: xor r8, rdx
    r8 = v4524;

    // 0x141b1d9d9: mov rcx, r8
    rcx = v4537;

    // 0x141b1d9e0: mov rax, r8
    rax = v4537;

    // 0x141b1da1a: mov r12, rsi
    r12 = v4526;

    // 0x141b1da1d: mov r13, rsi
    r13 = v4526;

    // 0x141b1da20: xor r12, rdx
    r12 = v4605;

    // 0x141b1da27: mov rcx, r12
    rcx = v4629;

    // 0x141b1da2e: mov rbx, r12
    rbx = v4629;

    // 0x141b1da3f: mov r8, qword ptr [rbp - 0x18]
    r8 = v4436;

    // 0x141b1da56: mov r10, qword ptr [rbp - 0x40]
    r10 = v4496;

    // 0x141b1da7c: mov rdx, r13
    rdx = v4620;

    // 0x141b1da7f: xor rdx, rdi
    rdx = v4722;

    // 0x141b1da86: mov rcx, rdx
    rcx = v4733;

    // 0x141b1da8d: mov rax, rdx
    rax = v4733;

    // 0x141b1dab4: or rcx, rsi
    rcx = v4711;

    // 0x141b1dad1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4338;

    // 0x141b1dae2: mov r8, rcx
    r8 = v4813;

    // 0x141b1daf2: mov rsi, r13
    rsi = v4620;

    // 0x141b1daf5: xor rsi, rdx
    rsi = v4863;

    // 0x141b1dafc: mov rcx, rsi
    rcx = v4874;

    // 0x141b1db03: mov rdi, rsi
    rdi = v4874;

    // 0x141b1db36: mov rax, qword ptr [rbp - 0x48]
    rax = v3900;

    // 0x141b1db46: imul r9, rcx
    r9 = v4586;

    // 0x141b1db4a: mov r12, rcx
    r12 = v4943;

    // 0x141b1db64: mov r13, qword ptr [rbp - 0x58]
    r13 = v2868;

    // 0x141b1db70: add r9, rax
    r9 = v5015;

    // 0x141b1db84: mov r8, qword ptr [rbp - 0x50]
    r8 = v2833;

    // 0x141b1dbc0: add rcx, rdx
    rcx = v5090;

    // 0x141b1dbd4: mov r10, qword ptr [rbp - 0x88]
    r10 = v3042;

    // 0x141b1dbdb: mov rax, r10
    rax = v5123;

    // 0x141b1dbde: xor rax, rsi
    rax = v5121;

    // 0x141b1dbe5: mov rcx, rax
    rcx = v5134;

    // 0x141b1dbec: mov rdx, rax
    rdx = v5134;

    // 0x141b1dc03: mov r9, r10
    r9 = v5123;

    // 0x141b1dc06: xor r9, rdi
    r9 = v5170;

    // 0x141b1dc0d: mov rcx, r9
    rcx = v5181;

    // 0x141b1dc14: mov rax, r9
    rax = v5181;

    // 0x141b1dc36: mov r9, r10
    r9 = v5123;

    // 0x141b1dc39: mov r11, r10
    r11 = v5123;

    // 0x141b1dc3c: xor r9, rdi
    r9 = v5232;

    // 0x141b1dc43: mov rcx, r9
    rcx = v5245;

    // 0x141b1dc4a: mov r10, r9
    r10 = v5245;

    // 0x141b1dc51: shr r10, cl
    r10 = v5260;

    // 0x141b1dc82: mov r9, r11
    r9 = v5236;

    // 0x141b1dc85: xor r9, rdx
    r9 = v5311;

    // 0x141b1dc8c: mov rcx, r9
    rcx = v5322;

    // 0x141b1dc93: mov r10, r9
    r10 = v5322;

    // 0x141b1dcc6: mov r9, r11
    r9 = v5236;

    // 0x141b1dcc9: xor r9, rdi
    r9 = v5394;

    // 0x141b1dcd0: mov rcx, r9
    rcx = v5405;

    // 0x141b1dcd7: mov r10, r9
    r10 = v5405;

    // 0x141b1dd02: mov r9, rax
    r9 = v5466;

    // 0x141b1dd13: mov rdx, r11
    rdx = v5236;

    // 0x141b1dd16: xor rdx, rax
    rdx = v5486;

    // 0x141b1dd1d: mov rcx, rdx
    rcx = v5497;

    // 0x141b1dd24: mov rdi, rdx
    rdi = v5497;

    // 0x141b1dd43: mov rax, rdi
    rax = v5537;

    // 0x141b1dd46: sub rax, rsi
    rax = v5559;

    // 0x141b1dd56: imul r10, r12
    r10 = v5571;

    // 0x141b1dd64: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3483;

    // 0x141b1dd6f: mov rcx, rdx
    rcx = v5594;

    // 0x141b1dd76: mov rdi, rdx
    rdi = v5594;

    // 0x141b1dd80: add r10, rsi
    r10 = v5579;

    // 0x141b1ddb3: mov rax, qword ptr [rbp - 0x90]
    rax = v4292;

    // 0x141b1ddbd: lea r12, [r10 + rdx]
    r12 = v5623;

    // 0x141b1dde0: add r12, r15
    r12 = v5705;

    // 0x141b1dde3: mov rax, rdi
    rax = v5642;

    // 0x141b1de00: mov r14, qword ptr [rbp - 0x80]
    r14 = v3029;

    // 0x141b1de04: mov rdi, r14
    rdi = v5772;

    // 0x141b1de07: xor rdi, rsi
    rdi = t2;

    // 0x141b1de0a: imul rdi, rsi
    rdi = t3;

    // 0x141b1de0e: mov rcx, rdi
    rcx = v5783;

    // 0x141b1de11: shr rcx, 0x3c
    rcx = t4;

    // 0x141b1de15: mov rax, rdi
    rax = v5783;

    // 0x141b1de18: shr rax, 0x20
    rax = t5;

    // 0x141b1de1c: shr rax, cl
    rax = t6;

    // 0x141b1de29: mov r9, r14
    r9 = v5772;

    // 0x141b1de2c: xor r9, r8
    r9 = t7;

    // 0x141b1de2f: imul r9, r8
    r9 = t8;

    // 0x141b1de33: mov rcx, r9
    rcx = v5823;

    // 0x141b1de36: shr rcx, 0x3c
    rcx = t9;

    // 0x141b1de3a: mov rbx, r9
    rbx = v5823;

    // 0x141b1de3d: shr rbx, 0x20
    rbx = t10;

    // 0x141b1de41: shr rbx, cl
    rbx = t11;

    // 0x141b1de44: xor rax, rdi
    rax = t12;

    // 0x141b1de47: imul rax, rsi
    rax = t13;

    // 0x141b1de4b: xor rbx, r9
    rbx = t14;

    // 0x141b1de4e: imul rbx, r8
    rbx = t15;

    // 0x141b1de52: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3824;

    // 0x141b1de61: xor rbx, rax
    rbx = t16;

    // 0x141b1de73: sete sil
    rsi = t17;

    // 0x141b1de77: mov r9, rsi
    r9 = v5922;

    // 0x141b1de8b: mov rdi, r14
    rdi = v5772;

    // 0x141b1de8e: xor rdi, rsi
    rdi = t18;

    // 0x141b1de91: imul rdi, rsi
    rdi = t19;

    // 0x141b1de95: mov rcx, rdi
    rcx = v5948;

    // 0x141b1de98: shr rcx, 0x3c
    rcx = t20;

    // 0x141b1de9c: mov r8, rdi
    r8 = v5948;

    // 0x141b1de9f: shr r8, 0x20
    r8 = t21;

    // 0x141b1dea3: shr r8, cl
    r8 = t22;

    // 0x141b1dea6: xor r8, rdi
    r8 = t23;

    // 0x141b1dea9: imul r8, rsi
    r8 = t24;

    // 0x141b1dead: mov esi, r9d
    rsi = t25;

    // 0x141b1deb3: xor r8, rax
    r8 = t26;

    // 0x141b1dec5: sete dil
    rdi = t27;

    // 0x141b1dec9: mov ebx, edi
    rbx = t28;

    // 0x141b1dedb: mov r8, r14
    r8 = v5772;

    // 0x141b1dede: xor r8, rdi
    r8 = t29;

    // 0x141b1dee1: imul r8, rdi
    r8 = t30;

    // 0x141b1dee5: mov rcx, r8
    rcx = v6045;

    // 0x141b1dee8: shr rcx, 0x3c
    rcx = t31;

    // 0x141b1deec: mov r9, r8
    r9 = v6045;

    // 0x141b1deef: shr r9, 0x20
    r9 = t32;

    // 0x141b1def3: shr r9, cl
    r9 = t33;

    // 0x141b1def6: xor r9, r8
    r9 = t34;

    // 0x141b1def9: imul r9, rdi
    r9 = t35;

    // 0x141b1defd: xor r9, rax
    r9 = t36;

    // 0x141b1df0f: sete dil
    rdi = t37;

    // 0x141b1df13: mov r13d, edi
    r13 = t38;

    // 0x141b1df26: xor r14, rdi
    r14 = t39;

    // 0x141b1df29: imul r14, rdi
    r14 = t40;

    // 0x141b1df2d: mov rcx, r14
    rcx = v6130;

    // 0x141b1df30: shr rcx, 0x3c
    rcx = t41;

    // 0x141b1df34: mov r9, r14
    r9 = v6130;

    // 0x141b1df37: shr r9, 0x20
    r9 = t42;

    // 0x141b1df3b: shr r9, cl
    r9 = t43;

    // 0x141b1df3e: mov ecx, ebx
    rcx = t28;

    // 0x141b1df40: and ecx, r13d
    rcx = t44;

    // 0x141b1df45: mov rsi, rcx
    rsi = v6169;

    // 0x141b1df4f: xor r9, r14
    r9 = t45;

    // 0x141b1df52: imul r9, rdi
    r9 = t46;

    // 0x141b1df56: xor r9, rax
    r9 = t47;

    // 0x141b1df60: mov rax, r9
    rax = v6200;

    // 0x141b1df63: sub rax, r10
    rax = t48;

    // 0x141b1df66: sub rax, rdx
    rax = v6220;

    // 0x141b1df69: sub rax, r15
    rax = v6228;

    // 0x141b1df6c: sub rax, r11
    rax = v6236;

    // 0x141b1df79: add rcx, rax
    rcx = t49;

    // 0x141b1df83: add r12, r11
    r12 = v6262;

    // 0x141b1df97: add r12, rcx
    r12 = v6284;

    // 0x141b1dfa3: mov r8, qword ptr [rbp - 0x60]
    r8 = v2951;

    // 0x141b1dfa7: mov eax, r8d
    rax = t50;

    // 0x141b1dfaa: and eax, esi
    rax = t51;

    // 0x141b1dfac: add eax, eax
    rax = t52;

    // 0x141b1dfae: lea ebx, [r8 + rsi]
    rbx = t53;

    // 0x141b1dfb7: and ebx, ecx
    rbx = t54;

    // 0x141b1dfb9: neg eax
    rax = t55;

    // 0x141b1dfbb: add eax, r8d
    rax = t56;

    // 0x141b1dfbe: add eax, 0x19f01c5
    rax = t57;

    // 0x141b1dfc3: and eax, ecx
    rax = t58;

    // 0x141b1dfc5: mov rdi, r8
    rdi = v6313;

    // 0x141b1dfc8: shr rdi, 0x1a
    rdi = t59;

    // 0x141b1dfcc: mov rdx, r8
    rdx = v6313;

    // 0x141b1dfcf: mov r11, r8
    r11 = v6313;

    // 0x141b1dfd2: shr rdx, 0x19
    rdx = t60;

    // 0x141b1dfd6: and edx, 0x356afda
    rdx = t61;

    // 0x141b1dfe1: setb r10b
    r10 = t62;

    // 0x141b1dfe9: seta sil
    rsi = t63;

    // 0x141b1dfed: add edi, r10d
    rdi = t64;

    // 0x141b1dff6: lea r8d, [rdi + r14]
    r8 = t65;

    // 0x141b1dffa: mov r9d, r8d
    r9 = t65;

    // 0x141b1dffd: and r9d, ecx
    r9 = t66;

    // 0x141b1e000: sub r8d, edx
    r8 = t67;

    // 0x141b1e003: sub r8d, esi
    r8 = t68;

    // 0x141b1e006: and ecx, r8d
    rcx = t69;

    // 0x141b1e009: shl r8, 0x1a
    r8 = t70;

    // 0x141b1e00d: or rax, r8
    rax = t71;

    // 0x141b1e010: mov r8, r11
    r8 = v6394;

    // 0x141b1e013: shr r8, 0x34
    r8 = t72;

    // 0x141b1e017: shr r11, 0x33
    r11 = t73;

    // 0x141b1e01b: and r11d, 0x7a7
    r11 = t74;

    // 0x141b1e02a: sete bl
    rbx = t75;

    // 0x141b1e02d: and ebx, r10d
    rbx = t76;

    // 0x141b1e036: setb r10b
    r10 = t77;

    // 0x141b1e03a: or r10d, ebx
    r10 = t78;

    // 0x141b1e042: seta dil
    rdi = t79;

    // 0x141b1e050: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5023;

    // 0x141b1e057: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5102;

    // 0x141b1e062: or edx, esi
    rdx = t80;

    // 0x141b1e064: neg edx
    rdx = t81;

    // 0x141b1e06e: sete cl
    rcx = t82;

    // 0x141b1e071: and ecx, esi
    rcx = t83;

    // 0x141b1e073: or ecx, edi
    rcx = t84;

    // 0x141b1e075: add ecx, r11d
    rcx = t85;

    // 0x141b1e078: add r10d, r8d
    r10 = t86;

    // 0x141b1e07b: sub r10d, ecx
    r10 = t87;

    // 0x141b1e088: and r12, rax
    r12 = t88;

    // 0x141b1e08b: add r10d, 0xbd3
    r10 = t89;

    // 0x141b1e092: shl r10, 0x34
    r10 = t90;

    // 0x141b1e096: or r12, r10
    r12 = t91;

    // 0x141b1e0a3: mov r8, qword ptr [rbp - 0x10]
    r8 = v3483;

    // 0x141b1e0a7: mov rdi, r8
    rdi = v6726;

    // 0x141b1e0b1: mov rcx, rdi
    rcx = v6737;

    // 0x141b1e0b8: mov rsi, rdi
    rsi = v6737;

    // 0x141b1e0d6: mov rcx, r8
    rcx = v6782;

    // 0x141b1e0dd: mov r15, r8
    r15 = v6782;

    // 0x141b1e124: mov rax, qword ptr [rbp - 0x70]
    rax = v3323;

    // 0x141b1e133: mov rax, r13
    rax = v6844;

    // 0x141b1e13e: mov rcx, r14
    rcx = v6890;

    // 0x141b1e148: mov rax, r14
    rax = v6890;

    // 0x141b1e175: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2805;

    // 0x141b1e17c: mov r8, r10
    r8 = v6985;

    // 0x141b1e17f: imul r8, rsi
    r8 = t92;

    // 0x141b1e191: sub r10, r12
    r10 = t93;

    // 0x141b1e194: mov rsi, r10
    rsi = v7005;

    // 0x141b1e197: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5466;

    // 0x141b1e19f: lea rdi, [rsi + r12]
    rdi = v6717;

    // 0x141b1e1a3: sub r8, rdi
    r8 = t94;

    // 0x141b1e1a6: mov r9, qword ptr [rbp - 0x18]
    r9 = v4943;

    // 0x141b1e1aa: imul r8, r9
    r8 = v7023;

    // 0x141b1e1ae: add rdi, r8
    rdi = t95;

    // 0x141b1e1b1: mov r11, qword ptr [rbp - 0x38]
    r11 = v2831;

    // 0x141b1e1b5: sub r11, rdi
    r11 = t96;

    // 0x141b1e1b8: add r11, -0x38
    r11 = t97;

    // 0x141b1e1c1: lea rbx, [rdi + r11]
    rbx = v7037;

    // 0x141b1e1c5: neg rdi
    rdi = t98;

    // 0x141b1e1c8: sub rdi, r11
    rdi = v7069;

    // 0x141b1e1cb: add rcx, rdi
    rcx = t99;

    // 0x141b1e1d3: sub rdi, rcx
    rdi = v7077;

    // 0x141b1e1d6: add rax, rdi
    rax = t100;

    // 0x141b1e1d9: add r8, rsi
    r8 = v7033;

    // 0x141b1e1dc: sub r10, r8
    r10 = t101;

    // 0x141b1e1df: sub r10, r11
    r10 = v7121;

    // 0x141b1e1e2: add rbx, rcx
    rbx = v7067;

    // 0x141b1e1e5: sub r10, rcx
    r10 = v7129;

    // 0x141b1e1e8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5876;

    // 0x141b1e1f0: add rbx, rax
    rbx = v7137;

    // 0x141b1e1f3: sub r10, rax
    r10 = v7145;

    // 0x141b1e1f6: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6169;

    // 0x141b1e201: add r10, rbx
    r10 = v7159;

    // 0x141b1e204: mov rax, rdx
    rax = v7015;

    // 0x141b1e207: or rax, r9
    rax = v7031;

    // 0x141b1e20a: mov r9, qword ptr [rbp - 0x60]
    r9 = v2951;

    // 0x141b1e20e: sub r9, r12
    r9 = t102;

    // 0x141b1e211: imul rax, r9
    rax = v7200;

    // 0x141b1e215: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3029;

    // 0x141b1e219: sub rcx, r12
    rcx = t103;

    // 0x141b1e21c: lea rdx, [rax + r12]
    rdx = t104;

    // 0x141b1e220: sub rcx, rax
    rcx = t105;

    // 0x141b1e223: sub r9, rax
    r9 = t106;

    // 0x141b1e226: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5679;

    // 0x141b1e22e: add rdx, rcx
    rdx = v7222;

    // 0x141b1e231: sub r9, rcx
    r9 = v7232;

    // 0x141b1e234: mov rax, rdi
    rax = v7153;

    // 0x141b1e237: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5725;

    // 0x141b1e23b: or rax, rdi
    rax = v7264;

    // 0x141b1e242: or rax, r8
    rax = v7175;

    // 0x141b1e24d: add r9, rdx
    r9 = v7246;

    // 0x141b1e26b: mov r11, qword ptr [rbp - 0x38]
    r11 = v2831;

    // 0x141b1e26f: mov rax, r11
    rax = v7352;

    // 0x141b1e294: add r8, rax
    r8 = v7356;

    // 0x141b1e2b1: mov r12, qword ptr [rbp - 0x98]
    r12 = v2818;

    // 0x141b1e2b8: sub r12, r11
    r12 = t107;

    // 0x141b1e2bb: add r12, 0x61
    r12 = t108;

    // 0x141b1e2bf: mov rsi, r12
    rsi = v7415;

    // 0x141b1e2c2: mov rax, qword ptr [rbp - 0x50]
    rax = v2833;

    // 0x141b1e2d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7284;

    // 0x141b1e2dd: or rdx, rax
    rdx = v7445;

    // 0x141b1e2e4: imul rsi, rdx
    rsi = v7423;

    // 0x141b1e2f9: add rdx, r9
    rdx = v7498;

    // 0x141b1e300: add r8, rdx
    r8 = v7378;

    // 0x141b1e30d: mov rdi, rcx
    rdi = v7397;

    // 0x141b1e31a: mov rsi, r11
    rsi = v7352;

    // 0x141b1e342: sub r9, rdx
    r9 = v7368;

    // 0x141b1e345: add rax, r9
    rax = v7597;

    // 0x141b1e34c: add rbx, r9
    rbx = v7617;

    // 0x141b1e354: add r8, rax
    r8 = v7512;

    // 0x141b1e357: sub rbx, rax
    rbx = v7621;

    // 0x141b1e35a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6169;

    // 0x141b1e365: add rbx, r8
    rbx = v7633;

    // 0x141b1e368: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3668;

    // 0x141b1e376: mov rax, qword ptr [rbp - 0x90]
    rax = v4292;

    // 0x141b1e387: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2977;

    // 0x141b1e38e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2805;

    // 0x141b1e395: sub rdx, r8
    rdx = t109;

    // 0x141b1e39f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2673;

    // 0x141b1e3a6: mov rax, qword ptr [rbp - 0x48]
    rax = v6292;

    // 0x141b1e3b1: mov rax, qword ptr [rbp - 0x98]
    rax = v7483;

    // 0x141b1e3b8: lea rax, [r11 + rax - 0x61]
    rax = t110;

    // 0x141b1e3c1: mov rax, qword ptr [rbp - 0x60]
    rax = v7306;

    // 0x141b1e3d3: mov r11, rsi
    r11 = v7711;

    // 0x141b1e3d6: setne al
    rax = t111;

    // 0x141b1e3d9: or al, cl
    rax = t111;

    // 0x141b1e3e6: mov r12, rdi
    r12 = v7649;

    // 0x141b1e3e9: imul rax, rdx
    rax = v7696;

    // 0x141b1e3ed: add rax, r8
    rax = t112;

    // 0x141b1e401: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2833;

    // 0x141b1e415: mov rdx, qword ptr [rbp - 0x148]
    rdx = v2990;

    // 0x141b1e41c: mov rbx, rdx
    rbx = v7850;

    // 0x141b1e42f: mov r10, qword ptr [rbp - 0x40]
    r10 = v5466;

    // 0x141b1e445: add rax, r10
    rax = v7834;

    // 0x141b1e44e: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7900;

    // 0x141b1e456: mov r9, rdx
    r9 = v7908;

    // 0x141b1e4ad: mov r15, qword ptr [rbp - 0x28]
    r15 = v5679;

    // 0x141b1e4b5: add rax, rdx
    rax = v7912;

    // 0x141b1e4c5: mov r13, qword ptr [rbp - 0x20]
    r13 = v5725;

    // 0x141b1e4cd: add rax, rsi
    rax = v8042;

    // 0x141b1e4d6: add r9, r10
    r9 = v7920;

    // 0x141b1e4dc: sub rbx, rdx
    rbx = v8098;

    // 0x141b1e4df: sub rbx, rsi
    rbx = v8106;

    // 0x141b1e4e2: mov r9, qword ptr [rbp - 0x30]
    r9 = v5876;

    // 0x141b1e4ea: sub rbx, r14
    rbx = v8114;

    // 0x141b1e4ed: add r14, rax
    r14 = v8066;

    // 0x141b1e501: add rax, rbx
    rax = v8154;

    // 0x141b1e50b: mov rax, qword ptr [rbp - 0x150]
    rax = v2870;

    // 0x141b1e512: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2831;

    // 0x141b1e516: sub rax, rcx
    rax = t113;

    // 0x141b1e519: add rax, 0x38
    rax = t114;

    // 0x141b1e51d: imul rax, qword ptr [rbp - 0x68]
    rax = v8189;

    // 0x141b1e522: add rax, rcx
    rax = t115;

    // 0x141b1e525: add rax, -0x38
    rax = t116;

    // 0x141b1e530: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3016;

    // 0x141b1e548: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3003;

    // 0x141b1e562: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5922;

    // 0x141b1e569: and edx, dword ptr [rbp - 0xa0]
    rdx = t117;

    // 0x141b1e56f: mov rax, qword ptr [rbp - 0x58]
    rax = v2868;

    // 0x141b1e573: mov edi, dword ptr [rbp - 0x9c]
    rdi = t118;

    // 0x141b1e57d: or rdx, qword ptr [rbp - 0x70]
    rdx = v7445;

    // 0x141b1e581: mov r8, rdx
    r8 = v8297;

    // 0x141b1e584: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4292;

    // 0x141b1e595: mov rax, qword ptr [rbp - 0x138]
    rax = v3791;

    // 0x141b1e5a4: or rax, r8
    rax = v8304;

    // 0x141b1e5a7: or rax, rdi
    rax = v8340;

    // 0x141b1e5ae: mul rcx
    rax = v8252;

    // 0x141b1e5b1: or rdx, rsi
    rdx = v8354;

    // 0x141b1e5da: mov r8, qword ptr [rbp - 0x80]
    r8 = v3029;

    // 0x141b1e5de: and rcx, r8
    rcx = t119;

    // 0x141b1e5e1: add rcx, rcx
    rcx = t120;

    // 0x141b1e5ee: lea rax, [r8 + rdx]
    rax = t121;

    // 0x141b1e5f2: mov rsi, rax
    rsi = v8429;

    // 0x141b1e5f5: sub rax, rcx
    rax = t122;

    // 0x141b1e602: and rsi, r10
    rsi = t123;

    // 0x141b1e605: mov rcx, r8
    rcx = v8410;

    // 0x141b1e608: shr rcx, 0x25
    rcx = t124;

    // 0x141b1e60c: mov rdi, r8
    rdi = v8410;

    // 0x141b1e60f: shr rdi, 0x24
    rdi = t125;

    // 0x141b1e613: and edi, 0x3b82d23
    rdi = t126;

    // 0x141b1e61c: adc ecx, 0
    rcx = t127;

    // 0x141b1e61f: and rax, r10
    rax = t128;

    // 0x141b1e625: sbb ecx, edi
    rcx = t129;

    // 0x141b1e627: add ecx, 0x5dc1691
    rcx = t130;

    // 0x141b1e62d: shl rcx, 0x25
    rcx = t131;

    // 0x141b1e631: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3042;

    // 0x141b1e638: sub rax, rsi
    rax = v8493;

    // 0x141b1e63b: add rax, rcx
    rax = t132;

    // 0x141b1e642: mov rdx, r8
    rdx = v8410;

    // 0x141b1e645: sub rdx, rsi
    rdx = v8555;

    // 0x141b1e648: sub rdx, rax
    rdx = v8557;

    // 0x141b1e650: add rdx, rax
    rdx = v8551;

    // 0x141b1e653: add rdx, rsi
    rdx = v8533;

    // 0x141b1e667: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2792;

    // 0x141b1e671: add rax, qword ptr [rbp - 0xf8]
    rax = t133;

    // 0x141b1e686: add rcx, rax
    rcx = v8628;

    // 0x141b1e69a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5537;

    // 0x141b1e6a8: add rax, rcx
    rax = v8651;

    // 0x141b1e6ab: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5642;

    // 0x141b1e6d6: add rdx, rcx
    rdx = v8707;

    // 0x141b1e6e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4943;

    // 0x141b1e6ee: imul rsi, rdx
    rsi = v8736;

    // 0x141b1e70d: imul rdx, rcx
    rdx = v8756;

    // 0x141b1e711: sub rsi, rax
    rsi = v8738;

    // 0x141b1e71c: sub rsi, rcx
    rsi = v8762;

    // 0x141b1e73e: add rdx, rax
    rdx = v8812;

    // 0x141b1e741: add rdx, rcx
    rdx = v8820;

    // 0x141b1e744: add rdx, rsi
    rdx = v8828;

    // 0x141b1e758: mov r12, r11
    r12 = v7776;

    // 0x141b1e762: pop rbp
    rbp = v2057;

    // 0x14267080e: mov rbp, rsp
    rbp = v8877;

    // 0x142670818: mov rax, qword ptr [r12 + 0xa8]
    rax = v7655;

    // 0x142670841: mov rax, rcx
    rax = v8921;

    // 0x142670844: mov rsi, rcx
    rsi = v8921;

    // 0x142670866: mov r10, r8
    r10 = v8982;

    // 0x142670870: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v8715;

    // 0x1426708a2: or r14, r8
    r14 = v9044;

    // 0x1426708a5: mov r15, r14
    r15 = v9051;

    // 0x1426708c3: mov r14, r10
    r14 = v9088;

    // 0x14267091b: mov r13, r10
    r13 = v9172;

    // 0x14267091e: mov r14, r10
    r14 = v9172;

    // 0x142670964: or r15, r9
    r15 = v9280;

    // 0x14267097b: mov rcx, r14
    rcx = v9176;

    // 0x142670996: mov rdx, rax
    rdx = v9358;

    // 0x1426709b7: or r10, rax
    r10 = v9406;

    // 0x1426709c4: mov rax, qword ptr [r12 + 0xe8]
    rax = v7811;

    // 0x1426709d6: mov rsi, rax
    rsi = v9448;

    // 0x1426709d9: xor rsi, rdx
    rsi = t134;

    // 0x1426709dc: imul rsi, rdx
    rsi = t135;

    // 0x1426709e0: mov rcx, rsi
    rcx = v9461;

    // 0x1426709e3: shr rcx, 0x3c
    rcx = t136;

    // 0x1426709e7: mov rdi, rsi
    rdi = v9461;

    // 0x1426709ea: shr rdi, 0x20
    rdi = t137;

    // 0x1426709ee: shr rdi, cl
    rdi = t138;

    // 0x1426709fc: xor rdi, rsi
    rdi = t139;

    // 0x1426709ff: imul rdi, rdx
    rdi = t140;

    // 0x142670a0d: mov r8, rax
    r8 = v9448;

    // 0x142670a10: xor r8, rdx
    r8 = t141;

    // 0x142670a13: imul r8, rdx
    r8 = t142;

    // 0x142670a17: mov rcx, r8
    rcx = v9527;

    // 0x142670a1a: shr rcx, 0x3c
    rcx = t143;

    // 0x142670a1e: mov rsi, r8
    rsi = v9527;

    // 0x142670a21: shr rsi, 0x20
    rsi = t144;

    // 0x142670a25: shr rsi, cl
    rsi = t145;

    // 0x142670a28: xor rsi, r8
    rsi = t146;

    // 0x142670a2b: imul rsi, rdx
    rsi = t147;

    // 0x142670a2f: xor rdi, rsi
    rdi = t148;

    // 0x142670a3c: add rdx, rdi
    rdx = t149;

    // 0x142670a49: mov r9, rax
    r9 = v9448;

    // 0x142670a4c: xor r9, r8
    r9 = t150;

    // 0x142670a4f: imul r9, r8
    r9 = t151;

    // 0x142670a53: mov rcx, r9
    rcx = v9595;

    // 0x142670a56: shr rcx, 0x3c
    rcx = t152;

    // 0x142670a5a: mov rdi, r9
    rdi = v9595;

    // 0x142670a5d: shr rdi, 0x20
    rdi = t153;

    // 0x142670a61: shr rdi, cl
    rdi = t154;

    // 0x142670a64: xor rdi, r9
    rdi = t155;

    // 0x142670a67: imul rdi, r8
    rdi = t156;

    // 0x142670a6b: xor rdi, rsi
    rdi = t157;

    // 0x142670a78: mov r9, rax
    r9 = v9448;

    // 0x142670a7b: xor r9, r8
    r9 = t158;

    // 0x142670a7e: imul r9, r8
    r9 = t159;

    // 0x142670a82: mov rcx, r9
    rcx = v9653;

    // 0x142670a85: shr rcx, 0x3c
    rcx = t160;

    // 0x142670a89: mov r10, r9
    r10 = v9653;

    // 0x142670a8c: shr r10, 0x20
    r10 = t161;

    // 0x142670a90: shr r10, cl
    r10 = t162;

    // 0x142670a9d: xor rcx, rdi
    rcx = t163;

    // 0x142670aa0: xor r10, r9
    r10 = t164;

    // 0x142670aa3: imul r10, r8
    r10 = t165;

    // 0x142670aa7: xor r10, rsi
    r10 = t166;

    // 0x142670ab4: xor r8, r10
    r8 = t167;

    // 0x142670ab9: or r8, rcx
    r8 = t168;

    // 0x142670abc: sete dil
    rdi = t169;

    // 0x142670aca: xor rax, r8
    rax = t170;

    // 0x142670acd: imul rax, r8
    rax = t171;

    // 0x142670ad1: mov rcx, rax
    rcx = v9743;

    // 0x142670ad4: shr rcx, 0x3c
    rcx = t172;

    // 0x142670ad8: mov r9, rax
    r9 = v9743;

    // 0x142670adb: shr r9, 0x20
    r9 = t173;

    // 0x142670adf: shr r9, cl
    r9 = t174;

    // 0x142670ae2: xor r9, rax
    r9 = t175;

    // 0x142670ae5: imul r9, r8
    r9 = t176;

    // 0x142670ae9: xor r9, rsi
    r9 = t177;

    // 0x142670afe: sete al
    rax = t178;

    // 0x142670b01: and eax, edi
    rax = t179;

    // 0x142670b03: imul rax, rdx
    rax = t180;

    // 0x142670b07: mov r10, rax
    r10 = v9812;

    // 0x142670b2d: mov rax, qword ptr [r12 + 0x170]
    rax = v8585;

    // 0x142670b3f: mov r8, rax
    r8 = v9851;

    // 0x142670b42: xor r8, rdi
    r8 = v9853;

    // 0x142670b49: mov rcx, r8
    rcx = v9864;

    // 0x142670b50: mov rsi, r8
    rsi = v9864;

    // 0x142670b57: shr rsi, cl
    rsi = v9879;

    // 0x142670b6b: mov r8, rax
    r8 = v9851;

    // 0x142670b6e: xor r8, rdi
    r8 = v9904;

    // 0x142670b75: mov rcx, r8
    rcx = v9915;

    // 0x142670b7c: mov r9, r8
    r9 = v9915;

    // 0x142670b9d: mov r14, rcx
    r14 = v9964;

    // 0x142670bb1: mov r8, rax
    r8 = v9851;

    // 0x142670bb4: xor r8, rdi
    r8 = v9984;

    // 0x142670bbb: mov rcx, r8
    rcx = v9995;

    // 0x142670bc2: mov r9, r8
    r9 = v9995;

    // 0x142670be3: mov r8, rcx
    r8 = v10044;

    // 0x142670bf9: mov rbx, r11
    rbx = v9000;

    // 0x142670c09: mov rcx, r10
    rcx = v9816;

    // 0x142670c0c: neg rcx
    rcx = t181;

    // 0x142670c0f: mov r11, rcx
    r11 = v10112;

    // 0x142670c23: sub rcx, r10
    rcx = t182;

    // 0x142670c26: add rcx, 0x75d9d
    rcx = t183;

    // 0x142670c2d: imul rcx, rdi
    rcx = v10143;

    // 0x142670c31: mov r15, rcx
    r15 = v10151;

    // 0x142670c38: mov rcx, r14
    rcx = v9971;

    // 0x142670c4c: mov r9, rax
    r9 = v9851;

    // 0x142670c4f: xor r9, r8
    r9 = v10179;

    // 0x142670c56: mov rcx, r9
    rcx = v10190;

    // 0x142670c5d: mov r10, r9
    r10 = v10190;

    // 0x142670c96: mov r9, rdi
    r9 = v10270;

    // 0x142670caa: xor rax, rdx
    rax = v10290;

    // 0x142670cb1: mov rcx, rax
    rcx = v10299;

    // 0x142670cb8: mov rdi, rax
    rdi = v10299;

    // 0x142670ccc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8158;

    // 0x142670cf6: mov r8, rax
    r8 = v10368;

    // 0x142670cf9: xor r8, rsi
    r8 = v10372;

    // 0x142670d00: mov rcx, r8
    rcx = v10383;

    // 0x142670d07: mov rdx, r8
    rdx = v10383;

    // 0x142670d2f: mov rdi, rax
    rdi = v10368;

    // 0x142670d32: xor rdi, rsi
    rdi = v10433;

    // 0x142670d39: mov rcx, rdi
    rcx = v10444;

    // 0x142670d40: mov r8, rdi
    r8 = v10444;

    // 0x142670d61: mov r10, rcx
    r10 = v10493;

    // 0x142670d75: mov rdi, rax
    rdi = v10368;

    // 0x142670d78: xor rdi, rsi
    rdi = v10513;

    // 0x142670d7f: mov rcx, rdi
    rcx = v10524;

    // 0x142670d86: mov r8, rdi
    r8 = v10524;

    // 0x142670da7: mov rsi, rcx
    rsi = v10573;

    // 0x142670db1: mov r8, r11
    r8 = v10120;

    // 0x142670db4: sub r8, r15
    r8 = t184;

    // 0x142670db7: add r14, r8
    r14 = t185;

    // 0x142670dd2: sub r8, r14
    r8 = v10595;

    // 0x142670ddf: add rdi, r8
    rdi = t186;

    // 0x142670dec: imul rdi, rcx
    rdi = v10658;

    // 0x142670df0: mov r11, rdi
    r11 = v10679;

    // 0x142670df3: mov rcx, r10
    rcx = v10500;

    // 0x142670e07: mov r10, rax
    r10 = v10368;

    // 0x142670e0a: xor r10, rdi
    r10 = v10696;

    // 0x142670e11: mov rcx, r10
    rcx = v10707;

    // 0x142670e18: mov r14, r10
    r14 = v10707;

    // 0x142670e60: xor rax, rsi
    rax = v10805;

    // 0x142670e67: mov rcx, rax
    rcx = v10814;

    // 0x142670e6e: mov r9, rax
    r9 = v10814;

    // 0x142670e89: lea rax, [r8 + r9]
    rax = t187;

    // 0x142670e91: sub rax, r11
    rax = t188;

    // 0x142670e9e: add r9, rax
    r9 = t189;

    // 0x142670ea5: lea rax, [r11 + r9]
    rax = v10683;

    // 0x142670ead: mov rdx, r8
    rdx = v10648;

    // 0x142670eb0: sub rdx, rax
    rdx = t190;

    // 0x142670eb3: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7752;

    // 0x142670ec5: mov rax, rcx
    rax = v10930;

    // 0x142670ec8: mov r10, rcx
    r10 = v10930;

    // 0x142670ecb: xor rax, rdi
    rax = t191;

    // 0x142670ece: imul rax, rdi
    rax = t192;

    // 0x142670ed2: mov rcx, rax
    rcx = v10945;

    // 0x142670ed5: shr rcx, 0x3c
    rcx = t193;

    // 0x142670ed9: mov rsi, rax
    rsi = v10945;

    // 0x142670edc: shr rsi, 0x20
    rsi = t194;

    // 0x142670ee0: shr rsi, cl
    rsi = t195;

    // 0x142670eed: add r13, rdx
    r13 = t196;

    // 0x142670ef0: xor rsi, rax
    rsi = t197;

    // 0x142670ef3: imul rsi, rdi
    rsi = t198;

    // 0x142670f01: mov rdi, r10
    rdi = v10936;

    // 0x142670f04: mov r11, r10
    r11 = v10936;

    // 0x142670f07: xor rdi, rax
    rdi = t199;

    // 0x142670f0a: imul rdi, rax
    rdi = t200;

    // 0x142670f0e: mov rcx, rdi
    rcx = v11008;

    // 0x142670f11: shr rcx, 0x3c
    rcx = t201;

    // 0x142670f15: mov rdx, rdi
    rdx = v11008;

    // 0x142670f18: shr rdx, 0x20
    rdx = t202;

    // 0x142670f1c: shr rdx, cl
    rdx = t203;

    // 0x142670f1f: xor rdx, rdi
    rdx = t204;

    // 0x142670f22: imul rdx, rax
    rdx = t205;

    // 0x142670f26: xor rdx, rsi
    rdx = t206;

    // 0x142670f33: xor r10, rax
    r10 = t207;

    // 0x142670f36: imul r10, rax
    r10 = t208;

    // 0x142670f3a: mov rcx, r10
    rcx = v11064;

    // 0x142670f3d: shr rcx, 0x3c
    rcx = t209;

    // 0x142670f41: mov rdi, r10
    rdi = v11064;

    // 0x142670f44: shr rdi, 0x20
    rdi = t210;

    // 0x142670f48: shr rdi, cl
    rdi = t211;

    // 0x142670f55: xor rcx, rdx
    rcx = t212;

    // 0x142670f58: xor rdi, r10
    rdi = t213;

    // 0x142670f5b: imul rdi, rax
    rdi = t214;

    // 0x142670f5f: xor rdi, rsi
    rdi = t215;

    // 0x142670f6c: xor rdx, rdi
    rdx = t216;

    // 0x142670f6f: or rdx, rcx
    rdx = t217;

    // 0x142670f7c: mov rdi, r11
    rdi = v10999;

    // 0x142670f7f: mov r14, r11
    r14 = v10999;

    // 0x142670f86: xor rdi, rax
    rdi = t218;

    // 0x142670f89: imul rdi, rax
    rdi = t219;

    // 0x142670f8d: mov rcx, rdi
    rcx = v11160;

    // 0x142670f90: shr rcx, 0x3c
    rcx = t220;

    // 0x142670f94: mov r10, rdi
    r10 = v11160;

    // 0x142670f97: shr r10, 0x20
    r10 = t221;

    // 0x142670f9b: shr r10, cl
    r10 = t222;

    // 0x142670f9e: xor r10, rdi
    r10 = t223;

    // 0x142670fa1: imul r10, rax
    r10 = t224;

    // 0x142670fa5: xor r10, rsi
    r10 = t225;

    // 0x142670fb2: xor rcx, r10
    rcx = t226;

    // 0x142670fb7: mov r11, qword ptr [rbp - 0x28]
    r11 = v9088;

    // 0x142670fcb: or rcx, rdx
    rcx = t227;

    // 0x142670fce: sete al
    rax = t228;

    // 0x142670fdb: mov r10, r14
    r10 = v11140;

    // 0x142670fde: xor r10, rdx
    r10 = t229;

    // 0x142670fe1: imul r10, rdx
    r10 = t230;

    // 0x142670fe5: mov rcx, r10
    rcx = v11271;

    // 0x142670fe8: shr rcx, 0x3c
    rcx = t231;

    // 0x142670fec: mov rdi, r10
    rdi = v11271;

    // 0x142670fef: shr rdi, 0x20
    rdi = t232;

    // 0x142670ff3: shr rdi, cl
    rdi = t233;

    // 0x142670ff6: mov rbx, r12
    rbx = v8862;

    // 0x142670ffd: mov rcx, qword ptr [r12]
    rcx = v7713;

    // 0x142671005: mov r12, qword ptr [r12 + 8]
    r12 = v7181;

    // 0x14267100a: mov r14, qword ptr [rbx + 0xc0]
    r14 = v2390;

    // 0x142671015: mov r14, qword ptr [rbx + 0x158]
    r14 = v8209;

    // 0x142671020: mov rbx, qword ptr [rbx + 0x198]
    rbx = v8630;

    // 0x14267102b: mov r15, qword ptr [rbp - 0x18]
    r15 = v9144;

    // 0x14267102f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v9051;

    // 0x142671036: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v9188;

    // 0x142671044: xor rdi, r10
    rdi = t234;

    // 0x142671047: imul rdi, rdx
    rdi = t235;

    // 0x14267104b: xor rdi, rsi
    rdi = t236;

    // 0x142671052: add r8, rdi
    r8 = t237;

    // 0x142671055: sub r8, qword ptr [rbp - 0x58]
    r8 = t238;

    // 0x142671059: sub r8, r9
    r8 = v11428;

    // 0x14267105c: sub r8, r13
    r8 = v11436;

    // 0x142671069: add rax, r8
    rax = t239;

    // 0x14267106c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9816;

    // 0x142671070: lea rsi, [rcx + rdx]
    rsi = t240;

    // 0x142671074: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10151;

    // 0x142671078: add rcx, rsi
    rcx = t241;

    // 0x14267107b: add rcx, qword ptr [rbp - 0x88]
    rcx = v11468;

    // 0x142671082: add rcx, qword ptr [rbp - 0x68]
    rcx = t242;

    // 0x142671086: add rcx, r13
    rcx = v11484;

    // 0x14267109b: add rcx, rdx
    rcx = t243;

    // 0x14267109e: add rcx, rax
    rcx = v11517;

    // 0x1426710a5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10787;

    // 0x1426710a9: mov r8, rbx
    r8 = v11544;

    // 0x1426710ac: mov r13, qword ptr [rbp - 0x90]
    r13 = v10666;

    // 0x1426710b3: or r8, r13
    r8 = v11548;

    // 0x1426710b6: mov rsi, r8
    rsi = v11550;

    // 0x1426710b9: imul rsi, r12
    rsi = v11326;

    // 0x1426710c7: imul r9, rsi
    r9 = t244;

    // 0x1426710cb: add r9, r12
    r9 = t245;

    // 0x1426710d8: imul r10, r12
    r10 = t246;

    // 0x1426710e6: imul rax, rsi
    rax = t247;

    // 0x1426710ea: add rax, r10
    rax = t248;

    // 0x1426710ed: or r11, qword ptr [rbp - 0x10]
    r11 = v11227;

    // 0x1426710f5: add rax, r9
    rax = v11569;

    // 0x1426710f8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10246;

    // 0x142671106: mov r12, qword ptr [rbp - 0x48]
    r12 = v10999;

    // 0x14267110a: mov r14, qword ptr [rbp - 0x40]
    r14 = v11354;

    // 0x14267110e: sub r12, r14
    r12 = t249;

    // 0x142671118: mov r10b, byte ptr [rbp - 2]
    r10 = t250;

    // 0x142671126: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9287;

    // 0x14267112d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9326;

    // 0x142671138: setne r9b
    r9 = t251;

    // 0x14267113c: or r9b, r10b
    r9 = t251;

    // 0x14267113f: and r9b, cl
    r9 = t252;

    // 0x142671142: or r13, r11
    r13 = v11548;

    // 0x142671149: or r13, rcx
    r13 = v11679;

    // 0x14267114c: or r13, rbx
    r13 = v11688;

    // 0x14267114f: imul r13, r12
    r13 = v11629;

    // 0x142671153: add r13, r14
    r13 = t253;

    // 0x142671156: mov r9, r8
    r9 = v11550;

    // 0x142671159: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8899;

    // 0x142671160: imul r9, rdx
    r9 = v11716;

    // 0x142671175: mov r14, rcx
    r14 = v11728;

    // 0x14267119b: add rcx, r14
    rcx = v11736;

    // 0x14267119e: mov r9, r8
    r9 = v11550;

    // 0x1426711a1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10346;

    // 0x1426711ba: add r10, rdx
    r10 = v11772;

    // 0x1426711bd: mov rbx, r10
    rbx = v11784;

    // 0x1426711dc: add r14, r10
    r14 = v11796;

    // 0x1426711e3: add r14, rbx
    r14 = v11792;

    // 0x1426711e6: mov r9, qword ptr [rbp - 0x98]
    r9 = v10763;

    // 0x1426711f4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v11341;

    // 0x1426711f8: sub rsi, rdi
    rsi = v11835;

    // 0x142671208: mov r9, qword ptr [rbp - 0x118]
    r9 = v9422;

    // 0x14267120f: mov r10, qword ptr [rbp - 0x110]
    r10 = v9490;

    // 0x14267121a: mov r10, qword ptr [rbp - 0x20]
    r10 = v11525;

    // 0x14267121e: mov r12, qword ptr [rbp - 0x60]
    r12 = v8862;

    // 0x142671243: setne al
    rax = t254;

    // 0x142671246: or al, bl
    rax = t254;

    // 0x142671248: and al, r15b
    rax = t255;

    // 0x14267124e: or rax, r11
    rax = v11597;

    // 0x142671255: add rax, rdi
    rax = v11661;

    // 0x14267126a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10079;

    // 0x142671281: imul rcx, r8
    rcx = v11995;

    // 0x1426712a6: add rsi, rax
    rsi = v12035;

    // 0x1426712cb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10112;

    // 0x1426712d2: mov r9, qword ptr [rbp - 0x80]
    r9 = v11328;

    // 0x1426712d6: sub rdx, r9
    rdx = t256;

    // 0x1426712d9: mov rcx, rdx
    rcx = v12081;

    // 0x1426712dc: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11313;

    // 0x1426712e0: sub rcx, rbx
    rcx = t257;

    // 0x1426712e3: add rax, rcx
    rax = t258;

    // 0x1426712e6: imul rax, r8
    rax = v12101;

    // 0x1426712ea: mov rcx, rdx
    rcx = v12081;

    // 0x1426712ed: sub rcx, rax
    rcx = t259;

    // 0x1426712fa: add rsi, rcx
    rsi = t260;

    // 0x142671302: add rdx, qword ptr [rbp - 0x18]
    rdx = t261;

    // 0x142671306: sub rdx, rax
    rdx = t262;

    // 0x142671309: sub rdx, rsi
    rdx = v12145;

    // 0x142671316: add rcx, rdx
    rcx = t263;

    // 0x142671322: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9816;

    // 0x142671326: add rdi, rdx
    rdi = t264;

    // 0x142671329: add rdi, rax
    rdi = t265;

    // 0x14267132c: add rdi, rsi
    rdi = v12187;

    // 0x14267132f: add rdi, rcx
    rdi = v12195;

    // 0x14267133c: lea rcx, [rax + rdi]
    rcx = t266;

    // 0x142671340: add rcx, 0x1db8e
    rcx = t267;

    // 0x142671368: add rdx, rcx
    rdx = v12248;

    // 0x142671373: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10270;

    // 0x14267137a: or rdx, qword ptr [rbp - 0xe8]
    rdx = v10081;

    // 0x14267138b: imul rax, rdx
    rax = v12284;

    // 0x142671399: imul rdx, rcx
    rdx = v12290;

    // 0x1426713aa: imul rcx, r8
    rcx = v12298;

    // 0x1426713cf: add rax, rdx
    rax = v12348;

    // 0x1426713df: add rcx, r10
    rcx = t268;

    // 0x1426713e9: pop rbp
    rbp = v8872;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12215;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v12256;

    // 0x14038d65a: mov rsp, r12
    rsp = v11869;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t269;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t270;
    zmm0 = t271;
    zmm0 = t272;
    zmm0 = t273;
    zmm0 = t274;
    zmm0 = t275;
    zmm0 = t276;
    zmm0 = t277;
    zmm0 = t278;

    // 0x14038d675: add rsp, rax
    rsp = t279;

    // 0x14038d691: mov r12, rsp
    r12 = v13201;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t280;

    // 0x14038d698: sub rsp, 8
    rsp = t281;

    // 0x1425d005b: mov rax, qword ptr [r12]
    rax = v11867;

    // 0x1425d0069: add rcx, rax
    rcx = t282;

    // 0x1425d007a: add rdx, rax
    rdx = t283;

    // 0x1425d0085: add rcx, qword ptr [r12 + 0xc0]
    rcx = t284;

    // 0x1425d0097: add rax, rcx
    rax = t285;

    // 0x14267080d: push rbp
    rsp = t286;

    // 0x14267080e: mov rbp, rsp
    rbp = v13293;

    // 0x142670811: sub rsp, 0x128
    rsp = t287;

    // 0x142670841: mov rax, rcx
    rax = v13337;

    // 0x142670844: mov rsi, rcx
    rsi = v13337;

    // 0x142670866: mov r10, r8
    r10 = v13398;

    // 0x142670870: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v13254;

    // 0x1426708a5: mov r15, r14
    r15 = v13467;

    // 0x1426708bf: seta r10b
    r10 = t288;

    // 0x1426708c3: mov r14, r10
    r14 = v13504;

    // 0x1426708e8: setb r10b
    r10 = t289;

    // 0x1426708fa: xor r8, r11
    r8 = t290;

    // 0x142670907: add r13, r8
    r13 = t291;

    // 0x14267090e: mov r8d, r10d
    r8 = t292;

    // 0x142670911: or r8b, r14b
    r8 = t293;

    // 0x142670914: lea r10, [rbp - 0x128]
    r10 = t294;

    // 0x14267091b: mov r13, r10
    r13 = v13589;

    // 0x14267091e: mov r14, r10
    r14 = v13589;

    // 0x142670921: sub r13, r15
    r13 = t295;

    // 0x142670924: movzx r8d, r8b
    r8 = t296;

    // 0x142670928: imul r13, r8
    r13 = t297;

    // 0x14267097b: mov rcx, r14
    rcx = v13593;

    // 0x14267097e: sub rcx, r15
    rcx = t298;

    // 0x142670981: imul rcx, r8
    rcx = t299;

    // 0x142670996: mov rdx, rax
    rdx = v13777;

    // 0x1426709c1: sub r14, r10
    r14 = t300;

    // 0x1426709c4: mov rax, qword ptr [r12 + 0xe8]
    rax = v7811;

    // 0x1426709d6: mov rsi, rax
    rsi = v13867;

    // 0x1426709d9: xor rsi, rdx
    rsi = t301;

    // 0x1426709dc: imul rsi, rdx
    rsi = t302;

    // 0x1426709e0: mov rcx, rsi
    rcx = v13880;

    // 0x1426709e3: shr rcx, 0x3c
    rcx = t303;

    // 0x1426709e7: mov rdi, rsi
    rdi = v13880;

    // 0x1426709ea: shr rdi, 0x20
    rdi = t304;

    // 0x1426709ee: shr rdi, cl
    rdi = t305;

    // 0x1426709f1: imul r14, r8
    r14 = t306;

    // 0x1426709fc: xor rdi, rsi
    rdi = t307;

    // 0x1426709ff: imul rdi, rdx
    rdi = t308;

    // 0x142670a0d: mov r8, rax
    r8 = v13867;

    // 0x142670a10: xor r8, rdx
    r8 = t309;

    // 0x142670a13: imul r8, rdx
    r8 = t310;

    // 0x142670a17: mov rcx, r8
    rcx = v13946;

    // 0x142670a1a: shr rcx, 0x3c
    rcx = t311;

    // 0x142670a1e: mov rsi, r8
    rsi = v13946;

    // 0x142670a21: shr rsi, 0x20
    rsi = t312;

    // 0x142670a25: shr rsi, cl
    rsi = t313;

    // 0x142670a28: xor rsi, r8
    rsi = t314;

    // 0x142670a2b: imul rsi, rdx
    rsi = t315;

    // 0x142670a2f: xor rdi, rsi
    rdi = t316;

    // 0x142670a3c: add rdx, rdi
    rdx = t317;

    // 0x142670a49: mov r9, rax
    r9 = v13867;

    // 0x142670a4c: xor r9, r8
    r9 = t318;

    // 0x142670a4f: imul r9, r8
    r9 = t319;

    // 0x142670a53: mov rcx, r9
    rcx = v14014;

    // 0x142670a56: shr rcx, 0x3c
    rcx = t320;

    // 0x142670a5a: mov rdi, r9
    rdi = v14014;

    // 0x142670a5d: shr rdi, 0x20
    rdi = t321;

    // 0x142670a61: shr rdi, cl
    rdi = t322;

    // 0x142670a64: xor rdi, r9
    rdi = t323;

    // 0x142670a67: imul rdi, r8
    rdi = t324;

    // 0x142670a6b: xor rdi, rsi
    rdi = t325;

    // 0x142670a78: mov r9, rax
    r9 = v13867;

    // 0x142670a7b: xor r9, r8
    r9 = t326;

    // 0x142670a7e: imul r9, r8
    r9 = t327;

    // 0x142670a82: mov rcx, r9
    rcx = v14072;

    // 0x142670a85: shr rcx, 0x3c
    rcx = t328;

    // 0x142670a89: mov r10, r9
    r10 = v14072;

    // 0x142670a8c: shr r10, 0x20
    r10 = t329;

    // 0x142670a90: shr r10, cl
    r10 = t330;

    // 0x142670a9d: xor rcx, rdi
    rcx = t331;

    // 0x142670aa0: xor r10, r9
    r10 = t332;

    // 0x142670aa3: imul r10, r8
    r10 = t333;

    // 0x142670aa7: xor r10, rsi
    r10 = t334;

    // 0x142670ab4: xor r8, r10
    r8 = t335;

    // 0x142670ab9: or r8, rcx
    r8 = t336;

    // 0x142670abc: sete dil
    rdi = t337;

    // 0x142670aca: xor rax, r8
    rax = t338;

    // 0x142670acd: imul rax, r8
    rax = t339;

    // 0x142670ad1: mov rcx, rax
    rcx = v14162;

    // 0x142670ad4: shr rcx, 0x3c
    rcx = t340;

    // 0x142670ad8: mov r9, rax
    r9 = v14162;

    // 0x142670adb: shr r9, 0x20
    r9 = t341;

    // 0x142670adf: shr r9, cl
    r9 = t342;

    // 0x142670ae2: xor r9, rax
    r9 = t343;

    // 0x142670ae5: imul r9, r8
    r9 = t344;

    // 0x142670ae9: xor r9, rsi
    r9 = t345;

    // 0x142670afe: sete al
    rax = t346;

    // 0x142670b01: and eax, edi
    rax = t347;

    // 0x142670b03: imul rax, rdx
    rax = t348;

    // 0x142670b07: mov r10, rax
    r10 = v14231;

    // 0x142670b2a: seta dl
    rdx = t349;

    // 0x142670b3f: mov r8, rax
    r8 = v14270;

    // 0x142670b42: xor r8, rdi
    r8 = v14272;

    // 0x142670b49: mov rcx, r8
    rcx = v14283;

    // 0x142670b50: mov rsi, r8
    rsi = v14283;

    // 0x142670b57: shr rsi, cl
    rsi = v14298;

    // 0x142670b6b: mov r8, rax
    r8 = v14270;

    // 0x142670b6e: xor r8, rdi
    r8 = v14323;

    // 0x142670b75: mov rcx, r8
    rcx = v14334;

    // 0x142670b7c: mov r9, r8
    r9 = v14334;

    // 0x142670b9d: mov r14, rcx
    r14 = v14383;

    // 0x142670bb1: mov r8, rax
    r8 = v14270;

    // 0x142670bb4: xor r8, rdi
    r8 = v14403;

    // 0x142670bbb: mov rcx, r8
    rcx = v14414;

    // 0x142670bc2: mov r9, r8
    r9 = v14414;

    // 0x142670be3: mov r8, rcx
    r8 = v14463;

    // 0x142670bed: mov ecx, r11d
    rcx = t350;

    // 0x142670bf0: xor cl, 1
    rcx = t351;

    // 0x142670bf6: mov edi, r11d
    rdi = t352;

    // 0x142670bf9: mov rbx, r11
    rbx = v13416;

    // 0x142670bfc: and edi, edx
    rdi = t353;

    // 0x142670c09: mov rcx, r10
    rcx = v14235;

    // 0x142670c0c: neg rcx
    rcx = t354;

    // 0x142670c0f: mov r11, rcx
    r11 = v14534;

    // 0x142670c23: sub rcx, r10
    rcx = t355;

    // 0x142670c26: add rcx, 0x75d9d
    rcx = t356;

    // 0x142670c2d: imul rcx, rdi
    rcx = t357;

    // 0x142670c31: mov r15, rcx
    r15 = v14573;

    // 0x142670c38: mov rcx, r14
    rcx = v14390;

    // 0x142670c3e: sete dil
    rdi = t358;

    // 0x142670c4c: mov r9, rax
    r9 = v14270;

    // 0x142670c4f: xor r9, r8
    r9 = v14601;

    // 0x142670c56: mov rcx, r9
    rcx = v14612;

    // 0x142670c5d: mov r10, r9
    r10 = v14612;

    // 0x142670c96: mov r9, rdi
    r9 = v14692;

    // 0x142670caa: xor rax, rdx
    rax = v14712;

    // 0x142670cb1: mov rcx, rax
    rcx = v14721;

    // 0x142670cb8: mov rdi, rax
    rdi = v14721;

    // 0x142670cf6: mov r8, rax
    r8 = v14790;

    // 0x142670cf9: xor r8, rsi
    r8 = v14794;

    // 0x142670d00: mov rcx, r8
    rcx = v14805;

    // 0x142670d07: mov rdx, r8
    rdx = v14805;

    // 0x142670d2f: mov rdi, rax
    rdi = v14790;

    // 0x142670d32: xor rdi, rsi
    rdi = v14855;

    // 0x142670d39: mov rcx, rdi
    rcx = v14866;

    // 0x142670d40: mov r8, rdi
    r8 = v14866;

    // 0x142670d61: mov r10, rcx
    r10 = v14915;

    // 0x142670d75: mov rdi, rax
    rdi = v14790;

    // 0x142670d78: xor rdi, rsi
    rdi = v14935;

    // 0x142670d7f: mov rcx, rdi
    rcx = v14946;

    // 0x142670d86: mov r8, rdi
    r8 = v14946;

    // 0x142670da7: mov rsi, rcx
    rsi = v14995;

    // 0x142670db1: mov r8, r11
    r8 = v14542;

    // 0x142670db4: sub r8, r15
    r8 = t359;

    // 0x142670db7: add r14, r8
    r14 = t360;

    // 0x142670dc9: mov ecx, ebx
    rcx = t361;

    // 0x142670dcb: mov r9b, byte ptr [rbp - 0x10]
    r9 = t362;

    // 0x142670dcf: and cl, r9b
    rcx = t363;

    // 0x142670dd2: sub r8, r14
    r8 = v15017;

    // 0x142670ddf: add rdi, r8
    rdi = t364;

    // 0x142670de2: movzx ecx, cl
    rcx = t365;

    // 0x142670dec: imul rdi, rcx
    rdi = t366;

    // 0x142670df0: mov r11, rdi
    r11 = v15104;

    // 0x142670df3: mov rcx, r10
    rcx = v14922;

    // 0x142670e07: mov r10, rax
    r10 = v14790;

    // 0x142670e0a: xor r10, rdi
    r10 = v15121;

    // 0x142670e11: mov rcx, r10
    rcx = v15132;

    // 0x142670e18: mov r14, r10
    r14 = v15132;

    // 0x142670e60: xor rax, rsi
    rax = v15230;

    // 0x142670e67: mov rcx, rax
    rcx = v15239;

    // 0x142670e6e: mov r9, rax
    r9 = v15239;

    // 0x142670e89: lea rax, [r8 + r9]
    rax = t367;

    // 0x142670e91: sub rax, r11
    rax = t368;

    // 0x142670e9e: add r9, rax
    r9 = t369;

    // 0x142670ea5: lea rax, [r11 + r9]
    rax = v15108;

    // 0x142670ead: mov rdx, r8
    rdx = v15071;

    // 0x142670eb0: sub rdx, rax
    rdx = t370;

    // 0x142670eb3: mov rcx, qword ptr [r12 + 0x88]
    rcx = v11706;

    // 0x142670ec5: mov rax, rcx
    rax = v15355;

    // 0x142670ec8: mov r10, rcx
    r10 = v15355;

    // 0x142670ecb: xor rax, rdi
    rax = t371;

    // 0x142670ece: imul rax, rdi
    rax = t372;

    // 0x142670ed2: mov rcx, rax
    rcx = v15370;

    // 0x142670ed5: shr rcx, 0x3c
    rcx = t373;

    // 0x142670ed9: mov rsi, rax
    rsi = v15370;

    // 0x142670edc: shr rsi, 0x20
    rsi = t374;

    // 0x142670ee0: shr rsi, cl
    rsi = t375;

    // 0x142670eed: add r13, rdx
    r13 = t376;

    // 0x142670ef0: xor rsi, rax
    rsi = t377;

    // 0x142670ef3: imul rsi, rdi
    rsi = t378;

    // 0x142670f01: mov rdi, r10
    rdi = v15361;

    // 0x142670f04: mov r11, r10
    r11 = v15361;

    // 0x142670f07: xor rdi, rax
    rdi = t379;

    // 0x142670f0a: imul rdi, rax
    rdi = t380;

    // 0x142670f0e: mov rcx, rdi
    rcx = v15433;

    // 0x142670f11: shr rcx, 0x3c
    rcx = t381;

    // 0x142670f15: mov rdx, rdi
    rdx = v15433;

    // 0x142670f18: shr rdx, 0x20
    rdx = t382;

    // 0x142670f1c: shr rdx, cl
    rdx = t383;

    // 0x142670f1f: xor rdx, rdi
    rdx = t384;

    // 0x142670f22: imul rdx, rax
    rdx = t385;

    // 0x142670f26: xor rdx, rsi
    rdx = t386;

    // 0x142670f33: xor r10, rax
    r10 = t387;

    // 0x142670f36: imul r10, rax
    r10 = t388;

    // 0x142670f3a: mov rcx, r10
    rcx = v15489;

    // 0x142670f3d: shr rcx, 0x3c
    rcx = t389;

    // 0x142670f41: mov rdi, r10
    rdi = v15489;

    // 0x142670f44: shr rdi, 0x20
    rdi = t390;

    // 0x142670f48: shr rdi, cl
    rdi = t391;

    // 0x142670f55: xor rcx, rdx
    rcx = t392;

    // 0x142670f58: xor rdi, r10
    rdi = t393;

    // 0x142670f5b: imul rdi, rax
    rdi = t394;

    // 0x142670f5f: xor rdi, rsi
    rdi = t395;

    // 0x142670f6c: xor rdx, rdi
    rdx = t396;

    // 0x142670f6f: or rdx, rcx
    rdx = t397;

    // 0x142670f7c: mov rdi, r11
    rdi = v15424;

    // 0x142670f7f: mov r14, r11
    r14 = v15424;

    // 0x142670f86: xor rdi, rax
    rdi = t398;

    // 0x142670f89: imul rdi, rax
    rdi = t399;

    // 0x142670f8d: mov rcx, rdi
    rcx = v15585;

    // 0x142670f90: shr rcx, 0x3c
    rcx = t400;

    // 0x142670f94: mov r10, rdi
    r10 = v15585;

    // 0x142670f97: shr r10, 0x20
    r10 = t401;

    // 0x142670f9b: shr r10, cl
    r10 = t402;

    // 0x142670f9e: xor r10, rdi
    r10 = t403;

    // 0x142670fa1: imul r10, rax
    r10 = t404;

    // 0x142670fa5: xor r10, rsi
    r10 = t405;

    // 0x142670fb2: xor rcx, r10
    rcx = t406;

    // 0x142670fb5: mov eax, ebx
    rax = t407;

    // 0x142670fb7: mov r11, qword ptr [rbp - 0x28]
    r11 = v13504;

    // 0x142670fbb: and al, r11b
    rax = t408;

    // 0x142670fbe: movzx eax, al
    rax = t409;

    // 0x142670fc5: imul r13, rax
    r13 = t410;

    // 0x142670fcb: or rcx, rdx
    rcx = t411;

    // 0x142670fce: sete al
    rax = t412;

    // 0x142670fdb: mov r10, r14
    r10 = v15565;

    // 0x142670fde: xor r10, rdx
    r10 = t413;

    // 0x142670fe1: imul r10, rdx
    r10 = t414;

    // 0x142670fe5: mov rcx, r10
    rcx = v15699;

    // 0x142670fe8: shr rcx, 0x3c
    rcx = t415;

    // 0x142670fec: mov rdi, r10
    rdi = v15699;

    // 0x142670fef: shr rdi, 0x20
    rdi = t416;

    // 0x142670ff3: shr rdi, cl
    rdi = t417;

    // 0x142670ff6: mov rbx, r12
    rbx = v13210;

    // 0x142670ffd: mov rcx, qword ptr [r12]
    rcx = v13233;

    // 0x142671005: mov r12, qword ptr [r12 + 8]
    r12 = v11608;

    // 0x14267102b: mov r15, qword ptr [rbp - 0x18]
    r15 = v13560;

    // 0x14267102f: mov r14, qword ptr [rbp - 0xf8]
    r14 = v13467;

    // 0x142671036: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v13607;

    // 0x142671041: and r11d, eax
    r11 = t418;

    // 0x142671044: xor rdi, r10
    rdi = t419;

    // 0x142671047: imul rdi, rdx
    rdi = t420;

    // 0x14267104b: xor rdi, rsi
    rdi = t421;

    // 0x142671052: add r8, rdi
    r8 = t422;

    // 0x142671055: sub r8, qword ptr [rbp - 0x58]
    r8 = t423;

    // 0x142671059: sub r8, r9
    r8 = v15857;

    // 0x14267105c: sub r8, r13
    r8 = t424;

    // 0x142671069: add rax, r8
    rax = t425;

    // 0x14267106c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14235;

    // 0x142671070: lea rsi, [rcx + rdx]
    rsi = t426;

    // 0x142671074: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14573;

    // 0x142671078: add rcx, rsi
    rcx = t427;

    // 0x14267107b: add rcx, qword ptr [rbp - 0x88]
    rcx = v15897;

    // 0x142671082: add rcx, qword ptr [rbp - 0x68]
    rcx = t428;

    // 0x142671086: add rcx, r13
    rcx = t429;

    // 0x14267108d: imul rax, r11
    rax = t430;

    // 0x14267109b: add rcx, rdx
    rcx = t431;

    // 0x14267109e: add rcx, rax
    rcx = t432;

    // 0x1426710a5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v15212;

    // 0x1426710a9: mov r8, rbx
    r8 = v15973;

    // 0x1426710ac: mov r13, qword ptr [rbp - 0x90]
    r13 = v15091;

    // 0x1426710b3: or r8, r13
    r8 = v15977;

    // 0x1426710b6: mov rsi, r8
    rsi = v15979;

    // 0x1426710b9: imul rsi, r12
    rsi = t433;

    // 0x1426710c7: imul r9, rsi
    r9 = t434;

    // 0x1426710cb: add r9, r12
    r9 = t435;

    // 0x1426710d8: imul r10, r12
    r10 = t436;

    // 0x1426710e6: imul rax, rsi
    rax = t437;

    // 0x1426710ea: add rax, r10
    rax = t438;

    // 0x1426710ed: or r11, qword ptr [rbp - 0x10]
    r11 = t439;

    // 0x1426710f1: imul rax, r11
    rax = t440;

    // 0x1426710f5: add rax, r9
    rax = t441;

    // 0x1426710f8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14668;

    // 0x142671106: mov r12, qword ptr [rbp - 0x48]
    r12 = v15424;

    // 0x14267110a: mov r14, qword ptr [rbp - 0x40]
    r14 = v15782;

    // 0x14267110e: sub r12, r14
    r12 = v16054;

    // 0x142671111: mov r15b, byte ptr [rbp - 1]
    r15 = t442;

    // 0x142671115: mov ecx, r15d
    rcx = t443;

    // 0x142671118: mov r10b, byte ptr [rbp - 2]
    r10 = t444;

    // 0x14267111c: or cl, r10b
    rcx = t445;

    // 0x142671126: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13706;

    // 0x14267112d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13745;

    // 0x142671134: mov rdi, qword ptr [rsi + rdx]
    rdi = v15795;

    // 0x142671138: setne r9b
    r9 = t446;

    // 0x14267113c: or r9b, r10b
    r9 = t447;

    // 0x14267113f: and r9b, cl
    r9 = t448;

    // 0x142671142: or r13, r11
    r13 = t449;

    // 0x142671145: movzx ecx, r9b
    rcx = t450;

    // 0x142671149: or r13, rcx
    r13 = t451;

    // 0x14267114c: or r13, rbx
    r13 = v16120;

    // 0x14267114f: imul r13, r12
    r13 = t452;

    // 0x142671153: add r13, r14
    r13 = v16134;

    // 0x142671156: mov r9, r8
    r9 = v15979;

    // 0x142671159: mov rdx, qword ptr [rbp - 0x120]
    rdx = v13315;

    // 0x142671160: imul r9, rdx
    r9 = t453;

    // 0x14267116e: imul rcx, r9
    rcx = t454;

    // 0x142671172: add rcx, rdx
    rcx = t455;

    // 0x142671175: mov r14, rcx
    r14 = v16160;

    // 0x142671190: imul rcx, r9
    rcx = t456;

    // 0x142671194: add rcx, r10
    rcx = t457;

    // 0x142671197: imul rcx, r11
    rcx = t458;

    // 0x14267119b: add rcx, r14
    rcx = t459;

    // 0x14267119e: mov r9, r8
    r9 = v15979;

    // 0x1426711a1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v14768;

    // 0x1426711ba: add r10, rdx
    r10 = v16204;

    // 0x1426711bd: mov rbx, r10
    rbx = v16216;

    // 0x1426711dc: add r14, r10
    r14 = v16228;

    // 0x1426711e3: add r14, rbx
    r14 = v16224;

    // 0x1426711e6: mov r9, qword ptr [rbp - 0x98]
    r9 = v15188;

    // 0x1426711f4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15769;

    // 0x1426711f8: sub rsi, rdi
    rsi = t460;

    // 0x1426711fb: mov bl, byte ptr [rbp - 3]
    rbx = t289;

    // 0x1426711fe: or r15b, bl
    r15 = t461;

    // 0x142671208: mov r9, qword ptr [rbp - 0x118]
    r9 = v13841;

    // 0x14267120f: mov r10, qword ptr [rbp - 0x110]
    r10 = v13909;

    // 0x142671216: mov r9, qword ptr [r10 + r9]
    r9 = v15795;

    // 0x14267121a: mov r10, qword ptr [rbp - 0x20]
    r10 = v15954;

    // 0x14267121e: mov r12, qword ptr [rbp - 0x60]
    r12 = v13210;

    // 0x142671243: setne al
    rax = t462;

    // 0x142671246: or al, bl
    rax = t463;

    // 0x142671248: and al, r15b
    rax = t464;

    // 0x14267124b: movzx eax, al
    rax = t465;

    // 0x14267124e: or rax, r11
    rax = t466;

    // 0x142671251: imul rax, rsi
    rax = t467;

    // 0x142671255: add rax, rdi
    rax = t468;

    // 0x14267126a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v14500;

    // 0x14267126e: xor rax, rdx
    rax = t469;

    // 0x142671271: sub r9, rax
    r9 = t470;

    // 0x14267127e: add rcx, r9
    rcx = t471;

    // 0x142671281: imul rcx, r8
    rcx = t472;

    // 0x142671285: add rcx, rax
    rcx = t473;

    // 0x142671292: sub rax, rcx
    rax = t474;

    // 0x14267129f: add rsi, rcx
    rsi = t475;

    // 0x1426712a2: imul rax, r11
    rax = t476;

    // 0x1426712a6: add rsi, rax
    rsi = t477;

    // 0x1426712bb: xor rcx, rdx
    rcx = t478;

    // 0x1426712c8: add rax, rcx
    rax = t479;

    // 0x1426712cb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14534;

    // 0x1426712d2: mov r9, qword ptr [rbp - 0x80]
    r9 = v15756;

    // 0x1426712d6: sub rdx, r9
    rdx = t480;

    // 0x1426712d9: mov rcx, rdx
    rcx = v16515;

    // 0x1426712dc: mov rbx, qword ptr [rbp - 0x70]
    rbx = v15741;

    // 0x1426712e0: sub rcx, rbx
    rcx = t481;

    // 0x1426712e3: add rax, rcx
    rax = t482;

    // 0x1426712e6: imul rax, r8
    rax = t483;

    // 0x1426712ea: mov rcx, rdx
    rcx = v16515;

    // 0x1426712ed: sub rcx, rax
    rcx = t484;

    // 0x1426712fa: add rsi, rcx
    rsi = t485;

    // 0x1426712fd: imul rsi, qword ptr [rbp - 0x10]
    rsi = t486;

    // 0x142671302: add rdx, qword ptr [rbp - 0x18]
    rdx = t487;

    // 0x142671306: sub rdx, rax
    rdx = t488;

    // 0x142671309: sub rdx, rsi
    rdx = t489;

    // 0x142671316: add rcx, rdx
    rcx = t490;

    // 0x142671319: imul rcx, qword ptr [rbp - 0x28]
    rcx = t491;

    // 0x14267131e: lea rdx, [r9 + rbx]
    rdx = t492;

    // 0x142671322: mov rdi, qword ptr [rbp - 0x38]
    rdi = v14235;

    // 0x142671326: add rdi, rdx
    rdi = t493;

    // 0x142671329: add rdi, rax
    rdi = t494;

    // 0x14267132c: add rdi, rsi
    rdi = t495;

    // 0x14267132f: add rdi, rcx
    rdi = t496;

    // 0x14267133c: lea rcx, [rax + rdi]
    rcx = t497;

    // 0x142671340: add rcx, 0x1db8e
    rcx = t498;

    // 0x142671365: add rdx, rax
    rdx = t499;

    // 0x142671368: add rdx, rcx
    rdx = v16682;

    // 0x142671373: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v14692;

    // 0x14267137a: or rdx, qword ptr [rbp - 0xe8]
    rdx = v14503;

    // 0x14267138b: imul rax, rdx
    rax = t500;

    // 0x142671399: imul rdx, rcx
    rdx = t501;

    // 0x1426713a7: add rcx, rdx
    rcx = t502;

    // 0x1426713aa: imul rcx, r8
    rcx = t503;

    // 0x1426713ae: sub rdx, rcx
    rdx = t504;

    // 0x1426713bb: add rdx, rsi
    rdx = t505;

    // 0x1426713be: add rdx, 0xea573
    rdx = t506;

    // 0x1426713c5: imul rdx, r11
    rdx = t507;

    // 0x1426713c9: add rax, r9
    rax = t508;

    // 0x1426713cc: add rax, rcx
    rax = t509;

    // 0x1426713cf: add rax, rdx
    rax = t510;

    // 0x1426713dc: add rcx, rax
    rcx = t511;

    // 0x1426713df: add rcx, r10
    rcx = t512;

    // 0x1426713e2: add rsp, 0x128
    rsp = t513;

    // 0x1426713e9: pop rbp
    rbp = v12390;
    rsp = t514;

    // 0x1404032ba: mov rsp, r12
    rsp = v16301;

    // 0x1404032bd: call 0x14038d18e
    rsp = t515;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16037;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7739;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16138;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7811;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16250;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16389;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = 0x0;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t516;

    // 0x1404032c2: lea rsp, [rsp + 0x1c0]
    rsp = t517;

    // 0x1404032ca: ret
    rsp = t518;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t526;
    *(uint8_t*)0x7fff001fee76 = t527;
    *(uint8_t*)0x7fff001fee75 = t528;
    *(uint8_t*)0x7fff001fee74 = t529;
    *(uint8_t*)0x7fff001fee73 = t530;
    *(uint8_t*)0x7fff001fee72 = t531;
    *(uint8_t*)0x7fff001fee71 = t532;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t533;
    *(uint8_t*)0x7fff001fee96 = t534;
    *(uint8_t*)0x7fff001fee95 = t535;
    *(uint8_t*)0x7fff001fee94 = t536;
    *(uint8_t*)0x7fff001fee93 = t537;
    *(uint8_t*)0x7fff001fee92 = t538;
    *(uint8_t*)0x7fff001fee91 = t539;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t540;
    *(uint8_t*)0x7fff001feece = t541;
    *(uint8_t*)0x7fff001feecd = t542;
    *(uint8_t*)0x7fff001feecc = t543;
    *(uint8_t*)0x7fff001feecb = t544;
    *(uint8_t*)0x7fff001feeca = t545;
    *(uint8_t*)0x7fff001feec9 = t546;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t547;
    *(uint8_t*)0x7fff001fee26 = t548;
    *(uint8_t*)0x7fff001fee25 = t549;
    *(uint8_t*)0x7fff001fee24 = t550;
    *(uint8_t*)0x7fff001fee23 = t551;
    *(uint8_t*)0x7fff001fee22 = t552;
    *(uint8_t*)0x7fff001fee21 = t553;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t554;
    *(uint8_t*)0x7fff001fef2e = t555;
    *(uint8_t*)0x7fff001fef2d = t556;
    *(uint8_t*)0x7fff001fef2c = t557;
    *(uint8_t*)0x7fff001fef2b = t558;
    *(uint8_t*)0x7fff001fef2a = t559;
    *(uint8_t*)0x7fff001fef29 = t560;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t561;
    *(uint8_t*)0x7fff001fef3e = t562;
    *(uint8_t*)0x7fff001fef3d = t563;
    *(uint8_t*)0x7fff001fef3c = t564;
    *(uint8_t*)0x7fff001fef3b = t565;
    *(uint8_t*)0x7fff001fef3a = t566;
    *(uint8_t*)0x7fff001fef39 = t567;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t568;
    *(uint8_t*)0x7fff001fef46 = t569;
    *(uint8_t*)0x7fff001fef45 = t570;
    *(uint8_t*)0x7fff001fef44 = t571;
    *(uint8_t*)0x7fff001fef43 = t572;
    *(uint8_t*)0x7fff001fef42 = t573;
    *(uint8_t*)0x7fff001fef41 = t574;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t575;
    *(uint8_t*)0x7fff001fef66 = t576;
    *(uint8_t*)0x7fff001fef65 = t577;
    *(uint8_t*)0x7fff001fef64 = t578;
    *(uint8_t*)0x7fff001fef63 = t579;
    *(uint8_t*)0x7fff001fef62 = t580;
    *(uint8_t*)0x7fff001fef61 = t581;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t582;
    *(uint8_t*)0x7fff001fef96 = t583;
    *(uint8_t*)0x7fff001fef95 = t584;
    *(uint8_t*)0x7fff001fef94 = t585;
    *(uint8_t*)0x7fff001fef93 = t586;
    *(uint8_t*)0x7fff001fef92 = t587;
    *(uint8_t*)0x7fff001fef91 = t588;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t589;
    *(uint8_t*)0x7fff001fef9e = t590;
    *(uint8_t*)0x7fff001fef9d = t591;
    *(uint8_t*)0x7fff001fef9c = t592;
    *(uint8_t*)0x7fff001fef9b = t593;
    *(uint8_t*)0x7fff001fef9a = t594;
    *(uint8_t*)0x7fff001fef99 = t595;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a22ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421835d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421835e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b1d425: push rbp
    *(uint8_t*)0x7fff001fee37 = t575;
    *(uint8_t*)0x7fff001fee36 = t576;
    *(uint8_t*)0x7fff001fee35 = t577;
    *(uint8_t*)0x7fff001fee34 = t578;
    *(uint8_t*)0x7fff001fee33 = t579;
    *(uint8_t*)0x7fff001fee32 = t580;
    *(uint8_t*)0x7fff001fee31 = t581;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b1d434: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141b1d440: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t603;
    *(uint8_t*)0x7fff001fed6e = t604;
    *(uint8_t*)0x7fff001fed6d = t605;
    *(uint8_t*)0x7fff001fed6c = t606;
    *(uint8_t*)0x7fff001fed6b = t607;
    *(uint8_t*)0x7fff001fed6a = t608;
    *(uint8_t*)0x7fff001fed69 = t609;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x141b1d44c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t610;
    *(uint8_t*)0x7fff001fed9e = t611;
    *(uint8_t*)0x7fff001fed9d = t612;
    *(uint8_t*)0x7fff001fed9c = t613;
    *(uint8_t*)0x7fff001fed9b = t614;
    *(uint8_t*)0x7fff001fed9a = t615;
    *(uint8_t*)0x7fff001fed99 = t616;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x141b1d46d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6882c04425263757;

    // 0x141b1d480: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6882c04425263758;

    // 0x141b1d492: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t617;
    *(uint8_t*)0x7fff001fece6 = t618;
    *(uint8_t*)0x7fff001fece5 = t619;
    *(uint8_t*)0x7fff001fece4 = t620;
    *(uint8_t*)0x7fff001fece3 = t621;
    *(uint8_t*)0x7fff001fece2 = t622;
    *(uint8_t*)0x7fff001fece1 = t623;
    *(uint64_t*)0x7fff001fece0 = v2870;

    // 0x141b1d4b3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x141b1d4df: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t624;
    *(uint8_t*)0x7fff001fedd6 = t625;
    *(uint8_t*)0x7fff001fedd5 = t626;
    *(uint8_t*)0x7fff001fedd4 = t627;
    *(uint8_t*)0x7fff001fedd3 = t628;
    *(uint8_t*)0x7fff001fedd2 = t629;
    *(uint8_t*)0x7fff001fedd1 = t630;
    *(uint64_t*)0x7fff001fedd0 = v2951;

    // 0x141b1d4eb: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2964;

    // 0x141b1d4fa: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t631;
    *(uint8_t*)0x7fff001fecf6 = t632;
    *(uint8_t*)0x7fff001fecf5 = t633;
    *(uint8_t*)0x7fff001fecf4 = t634;
    *(uint8_t*)0x7fff001fecf3 = t635;
    *(uint8_t*)0x7fff001fecf2 = t636;
    *(uint8_t*)0x7fff001fecf1 = t637;
    *(uint64_t*)0x7fff001fecf0 = v2977;

    // 0x141b1d509: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2990;

    // 0x141b1d518: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3003;

    // 0x141b1d527: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3016;

    // 0x141b1d536: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t638;
    *(uint8_t*)0x7fff001fedb6 = t639;
    *(uint8_t*)0x7fff001fedb5 = t640;
    *(uint8_t*)0x7fff001fedb4 = t641;
    *(uint8_t*)0x7fff001fedb3 = t642;
    *(uint8_t*)0x7fff001fedb2 = t643;
    *(uint8_t*)0x7fff001fedb1 = t644;
    *(uint64_t*)0x7fff001fedb0 = v3029;

    // 0x141b1d53e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3042;

    // 0x141b1d549: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x7fff001fecc7 = t624;
    *(uint8_t*)0x7fff001fecc6 = t625;
    *(uint8_t*)0x7fff001fecc5 = t626;
    *(uint8_t*)0x7fff001fecc4 = t627;
    *(uint8_t*)0x7fff001fecc3 = t628;
    *(uint8_t*)0x7fff001fecc2 = t629;
    *(uint8_t*)0x7fff001fecc1 = t630;
    *(uint64_t*)0x7fff001fecc0 = v2951;

    // 0x141b1d56e: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001fecc7 = t617;
    *(uint8_t*)0x7fff001fecc6 = t618;
    *(uint8_t*)0x7fff001fecc5 = t619;
    *(uint8_t*)0x7fff001fecc4 = t620;
    *(uint8_t*)0x7fff001fecc3 = t621;
    *(uint8_t*)0x7fff001fecc2 = t622;
    *(uint8_t*)0x7fff001fecc1 = t623;
    *(uint64_t*)0x7fff001fecc0 = v2870;

    // 0x141b1d5b3: mov qword ptr [rcx + r14], rdx
    *(uint64_t*)0x7fff001fecc0 = v3150;

    // 0x141b1d5e1: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2868;

    // 0x141b1d5e5: mov qword ptr [rsi + r14], rax
    *(uint64_t*)0x7fff001fecc0 = v3131;

    // 0x141b1d5f3: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x141b1d63d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3323;

    // 0x141b1d676: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3407;

    // 0x141b1d6f0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x70;
    *(uint8_t*)0x7fff001fed06 = 0xe4;
    *(uint8_t*)0x7fff001fed05 = 0xf2;
    *(uint8_t*)0x7fff001fed04 = 0xac;
    *(uint8_t*)0x7fff001fed03 = 0xec;
    *(uint8_t*)0x7fff001fed02 = 0x99;
    *(uint8_t*)0x7fff001fed01 = 0x78;
    *(uint64_t*)0x7fff001fed00 = v3552;

    // 0x141b1d6fb: mov dword ptr [rbp - 0xa8], edi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141b1d70e: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3483;

    // 0x141b1d734: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3521;

    // 0x141b1d747: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x6d;
    *(uint8_t*)0x7fff001fed0e = 0xa7;
    *(uint8_t*)0x7fff001fed0d = 0x1c;
    *(uint8_t*)0x7fff001fed0c = 0x41;
    *(uint8_t*)0x7fff001fed0b = 0xae;
    *(uint8_t*)0x7fff001fed0a = 0x7a;
    *(uint8_t*)0x7fff001fed09 = 0x14;
    *(uint64_t*)0x7fff001fed08 = v3668;

    // 0x141b1d754: mov dword ptr [rbp - 0xa4], eax
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141b1d79d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3773;

    // 0x141b1d7aa: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3791;

    // 0x141b1d7ca: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3824;

    // 0x141b1d7fd: cmp eax, 1
    *(bytes<0>*)<sym> = 0x7fcf;

    // 0x141b1d809: cmp edx, eax
    *(bytes<0>*)<sym> = 0x7fd0;

    // 0x141b1d916: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4292;

    // 0x141b1d93a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4338;

    // 0x141b1d94f: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v4357;

    // 0x141b1d965: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4384;

    // 0x141b1d970: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4403;

    // 0x141b1d986: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4436;

    // 0x141b1d99e: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3900;

    // 0x141b1d9ad: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4496;

    // 0x141b1da13: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141b1dad9: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0x43;
    *(uint8_t*)0x7fff001fecc6 = 0xd2;
    *(uint8_t*)0x7fff001fecc5 = 0xaf;
    *(uint8_t*)0x7fff001fecc4 = 0xda;
    *(uint8_t*)0x7fff001fecc3 = 0x16;
    *(uint8_t*)0x7fff001fecc2 = 0xb0;
    *(uint8_t*)0x7fff001fecc1 = 0x8a;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffff43d2afda16b08a90;

    // 0x141b1db25: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b1db4d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4943;

    // 0x141b1db73: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v5023;

    // 0x141b1dbc3: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v5102;

    // 0x141b1dcf5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe4d3f7706b0f2222;

    // 0x141b1dd05: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5466;

    // 0x141b1dd38: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v5537;

    // 0x141b1dd8e: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v5642;

    // 0x141b1ddab: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5679;

    // 0x141b1ddd8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5725;

    // 0x141b1de59: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5876;

    // 0x141b1de70: cmp rbx, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x141b1de7a: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v5922;

    // 0x141b1dead: mov esi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x141b1dec2: cmp r8, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x141b1dec9: mov ebx, edi
    *(bytes<0>*)<sym> = t648;

    // 0x141b1decb: mov dword ptr [rbp - 0xa0], edi
    *(uint32_t*)0x7fff001fed90 = t648;

    // 0x141b1df0c: cmp r9, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x141b1df13: mov r13d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x141b1df16: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed94 = t651;
    *(uint32_t*)0x7fff001fed94 = t650;

    // 0x141b1df40: and ecx, r13d
    *(bytes<0>*)<sym> = t652;

    // 0x141b1df48: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6169;

    // 0x141b1df59: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t653;
    *(uint8_t*)0x7fff001fed3e = t654;
    *(uint8_t*)0x7fff001fed3d = t655;
    *(uint8_t*)0x7fff001fed3c = t656;
    *(uint8_t*)0x7fff001fed3b = t657;
    *(uint8_t*)0x7fff001fed3a = t658;
    *(uint8_t*)0x7fff001fed39 = t659;
    *(uint64_t*)0x7fff001fed38 = v6200;

    // 0x141b1df9a: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v6292;

    // 0x141b1dfa7: mov eax, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x141b1dfaa: and eax, esi
    *(bytes<0>*)<sym> = t661;

    // 0x141b1dfac: add eax, eax
    *(bytes<0>*)<sym> = t662;

    // 0x141b1dfae: lea ebx, [r8 + rsi]
    *(bytes<0>*)<sym> = t663;

    // 0x141b1dfb7: and ebx, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x141b1dfb9: neg eax
    *(bytes<0>*)<sym> = t665;

    // 0x141b1dfbb: add eax, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x141b1dfbe: add eax, 0x19f01c5
    *(bytes<0>*)<sym> = t667;

    // 0x141b1dfc3: and eax, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x141b1dfd6: and edx, 0x356afda
    *(bytes<0>*)<sym> = t669;

    // 0x141b1dfdf: cmp ebx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141b1dfe7: cmp eax, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x141b1dfed: add edi, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x141b1dff6: lea r8d, [rdi + r14]
    *(bytes<0>*)<sym> = t673;

    // 0x141b1dffd: and r9d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x141b1e000: sub r8d, edx
    *(bytes<0>*)<sym> = t675;

    // 0x141b1e003: sub r8d, esi
    *(bytes<0>*)<sym> = t676;

    // 0x141b1e006: and ecx, r8d
    *(bytes<0>*)<sym> = t677;

    // 0x141b1e01b: and r11d, 0x7a7
    *(bytes<0>*)<sym> = t678;

    // 0x141b1e024: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t679;

    // 0x141b1e02d: and ebx, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x141b1e033: cmp r9d, r14d
    *(bytes<0>*)<sym> = t681;

    // 0x141b1e03a: or r10d, ebx
    *(bytes<0>*)<sym> = t682;

    // 0x141b1e03f: cmp ecx, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x141b1e05e: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x1b;
    *(uint8_t*)0x7fff001fecb1 = 0xd;
    *(uint64_t*)0x7fff001fecb0 = v6603;

    // 0x141b1e062: or edx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x141b1e064: neg edx
    *(bytes<0>*)<sym> = t685;

    // 0x141b1e068: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t686;

    // 0x141b1e071: and ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x141b1e073: or ecx, edi
    *(bytes<0>*)<sym> = t688;

    // 0x141b1e075: add ecx, r11d
    *(bytes<0>*)<sym> = t689;

    // 0x141b1e078: add r10d, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x141b1e07b: sub r10d, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x141b1e08b: add r10d, 0xbd3
    *(bytes<0>*)<sym> = t692;

    // 0x141b1e23e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7266;

    // 0x141b1e245: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7284;

    // 0x141b1e250: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t693;
    *(uint8_t*)0x7fff001fedd6 = t694;
    *(uint8_t*)0x7fff001fedd5 = t695;
    *(uint8_t*)0x7fff001fedd4 = t696;
    *(uint8_t*)0x7fff001fedd3 = t697;
    *(uint8_t*)0x7fff001fedd2 = t698;
    *(uint8_t*)0x7fff001fedd1 = t699;
    *(uint64_t*)0x7fff001fedd0 = v7306;

    // 0x141b1e2d5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v7445;

    // 0x141b1e2e0: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7465;

    // 0x141b1e2e8: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t700;
    *(uint8_t*)0x7fff001fed9e = t701;
    *(uint8_t*)0x7fff001fed9d = t702;
    *(uint8_t*)0x7fff001fed9c = t703;
    *(uint8_t*)0x7fff001fed9b = t704;
    *(uint8_t*)0x7fff001fed9a = t705;
    *(uint8_t*)0x7fff001fed99 = t706;
    *(uint64_t*)0x7fff001fed98 = v7483;

    // 0x141b1e325: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x141b1e3aa: mov qword ptr [rsi], rax
    *(uint64_t*)0x7fff001fee40 = v7713;

    // 0x141b1e3ad: mov qword ptr [rsi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v7181;

    // 0x141b1e3bd: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t714;
    *(uint8_t*)0x7fff001fee76 = t715;
    *(uint8_t*)0x7fff001fee75 = t716;
    *(uint8_t*)0x7fff001fee74 = t717;
    *(uint8_t*)0x7fff001fee73 = t718;
    *(uint8_t*)0x7fff001fee72 = t719;
    *(uint8_t*)0x7fff001fee71 = t720;
    *(uint64_t*)0x7fff001fee70 = v7739;

    // 0x141b1e3c5: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t721;
    *(uint8_t*)0x7fff001feece = t722;
    *(uint8_t*)0x7fff001feecd = t723;
    *(uint8_t*)0x7fff001feecc = t724;
    *(uint8_t*)0x7fff001feecb = t725;
    *(uint8_t*)0x7fff001feeca = t726;
    *(uint8_t*)0x7fff001feec9 = t727;
    *(uint64_t*)0x7fff001feec8 = v7752;

    // 0x141b1e3cc: mov qword ptr [rsi + 0xa8], rbx
    *(uint64_t*)0x7fff001feee8 = v7655;

    // 0x141b1e3f0: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t728;
    *(uint8_t*)0x7fff001fef2e = t729;
    *(uint8_t*)0x7fff001fef2d = t730;
    *(uint8_t*)0x7fff001fef2c = t731;
    *(uint8_t*)0x7fff001fef2b = t732;
    *(uint8_t*)0x7fff001fef2a = t733;
    *(uint8_t*)0x7fff001fef29 = t734;
    *(uint64_t*)0x7fff001fef28 = v7811;

    // 0x141b1e504: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v8158;

    // 0x141b1e529: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t735;
    *(uint8_t*)0x7fff001fef9e = t736;
    *(uint8_t*)0x7fff001fef9d = t737;
    *(uint8_t*)0x7fff001fef9c = t738;
    *(uint8_t*)0x7fff001fef9b = t739;
    *(uint8_t*)0x7fff001fef9a = t740;
    *(uint8_t*)0x7fff001fef99 = t741;
    *(uint64_t*)0x7fff001fef98 = v8209;

    // 0x141b1e569: and edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t742;

    // 0x141b1e573: mov edi, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t650;

    // 0x141b1e5c2: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8378;

    // 0x141b1e5c9: mov qword ptr [r11 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8370;

    // 0x141b1e613: and edi, 0x3b82d23
    *(bytes<0>*)<sym> = t743;

    // 0x141b1e619: cmp rsi, rdx
    *(bytes<0>*)<sym> = t744;

    // 0x141b1e61c: adc ecx, 0
    *(bytes<0>*)<sym> = t745;

    // 0x141b1e622: cmp rsi, rax
    *(bytes<0>*)<sym> = t746;

    // 0x141b1e625: sbb ecx, edi
    *(bytes<0>*)<sym> = t747;

    // 0x141b1e627: add ecx, 0x5dc1691
    *(bytes<0>*)<sym> = t748;

    // 0x141b1e656: mov qword ptr [r11 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8585;

    // 0x141b1e689: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8630;

    // 0x141b1e6d9: mov qword ptr [r11 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8715;

    // 0x14267080d: push rbp
    *(uint8_t*)0x7fff001fee37 = t749;
    *(uint8_t*)0x7fff001fee36 = t750;
    *(uint8_t*)0x7fff001fee35 = t751;
    *(uint8_t*)0x7fff001fee34 = t752;
    *(uint8_t*)0x7fff001fee33 = t753;
    *(uint8_t*)0x7fff001fee32 = t754;
    *(uint8_t*)0x7fff001fee31 = t755;
    *(uint64_t*)0x7fff001fee30 = v8872;

    // 0x142670820: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x60;
    *(uint8_t*)0x7fff001fed16 = 0x3c;
    *(uint8_t*)0x7fff001fed15 = 0x31;
    *(uint8_t*)0x7fff001fed14 = 0xcf;
    *(uint8_t*)0x7fff001fed13 = 0x46;
    *(uint8_t*)0x7fff001fed12 = 0x81;
    *(uint8_t*)0x7fff001fed11 = 0x30;
    *(uint64_t*)0x7fff001fed10 = v8899;

    // 0x14267085a: cmp r14d, 0x48
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x14267087c: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x1426708a8: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v9051;

    // 0x1426708bc: cmp r11, r8
    *(bytes<0>*)<sym> = 0xab29e76c37d5c298;

    // 0x1426708c6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v9088;

    // 0x1426708d4: cmp r11, r8
    *(bytes<0>*)<sym> = 0x18bcb3c2e26b59a8;

    // 0x1426708e5: cmp r11, r8
    *(bytes<0>*)<sym> = 0x18bcb3c2e26b59a7;

    // 0x14267090a: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v9144;

    // 0x14267092c: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9188;

    // 0x14267093a: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x78;

    // 0x142670951: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142670967: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v9287;

    // 0x142670985: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9326;

    // 0x14267098e: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x1426709a0: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x1426709ba: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v9422;

    // 0x1426709f5: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9490;

    // 0x142670af6: cmp r9, rax
    *(bytes<0>*)<sym> = t756;

    // 0x142670b01: and eax, edi
    *(bytes<0>*)<sym> = t757;

    // 0x142670b14: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6fa49d62acb04799;

    // 0x142670b27: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6fa49d62acb0479a;

    // 0x142670ba0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x14;
    *(uint8_t*)0x7fff001fed66 = 0x82;
    *(uint8_t*)0x7fff001fed65 = 0xae;
    *(uint8_t*)0x7fff001fed64 = 0x39;
    *(uint8_t*)0x7fff001fed63 = 0xda;
    *(uint8_t*)0x7fff001fed62 = 0x42;
    *(uint8_t*)0x7fff001fed61 = 0xaf;
    *(uint64_t*)0x7fff001fed60 = v9964;

    // 0x142670be6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xa3;
    *(uint8_t*)0x7fff001fed5e = 0xec;
    *(uint8_t*)0x7fff001fed5d = 0x6e;
    *(uint8_t*)0x7fff001fed5c = 0x20;
    *(uint8_t*)0x7fff001fed5b = 0x2;
    *(uint8_t*)0x7fff001fed5a = 0x96;
    *(uint8_t*)0x7fff001fed59 = 0xbf;
    *(uint64_t*)0x7fff001fed58 = v10044;

    // 0x142670bfe: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10081;

    // 0x142670c05: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t758;
    *(uint8_t*)0x7fff001fedfe = t759;
    *(uint8_t*)0x7fff001fedfd = t760;
    *(uint8_t*)0x7fff001fedfc = t761;
    *(uint8_t*)0x7fff001fedfb = t762;
    *(uint8_t*)0x7fff001fedfa = t763;
    *(uint8_t*)0x7fff001fedf9 = t764;
    *(uint64_t*)0x7fff001fedf8 = v9816;

    // 0x142670c12: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t765;
    *(uint8_t*)0x7fff001fed6e = t766;
    *(uint8_t*)0x7fff001fed6d = t767;
    *(uint8_t*)0x7fff001fed6c = t768;
    *(uint8_t*)0x7fff001fed6b = t769;
    *(uint8_t*)0x7fff001fed6a = t770;
    *(uint8_t*)0x7fff001fed69 = t771;
    *(uint64_t*)0x7fff001fed68 = v10112;

    // 0x142670c34: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t772;
    *(uint8_t*)0x7fff001fee16 = t773;
    *(uint8_t*)0x7fff001fee15 = t774;
    *(uint8_t*)0x7fff001fee14 = t775;
    *(uint8_t*)0x7fff001fee13 = t776;
    *(uint8_t*)0x7fff001fee12 = t777;
    *(uint8_t*)0x7fff001fee11 = t778;
    *(uint64_t*)0x7fff001fee10 = v10151;

    // 0x142670c81: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xad;
    *(uint8_t*)0x7fff001fed76 = 0x89;
    *(uint8_t*)0x7fff001fed75 = 0x6;
    *(uint8_t*)0x7fff001fed74 = 0x47;
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0x54;
    *(uint8_t*)0x7fff001fed71 = 0x32;
    *(uint64_t*)0x7fff001fed70 = v10246;

    // 0x142670c99: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10270;

    // 0x142670cd4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10346;

    // 0x142670d64: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10493;

    // 0x142670daa: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10573;

    // 0x142670dbe: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v10611;

    // 0x142670dc5: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v10079;

    // 0x142670de5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10666;

    // 0x142670e3c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10763;

    // 0x142670e52: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v10787;

    // 0x142670e82: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x5e;
    *(uint8_t*)0x7fff001fed86 = 0xc6;
    *(uint8_t*)0x7fff001fed85 = 0x52;
    *(uint8_t*)0x7fff001fed84 = 0xa4;
    *(uint8_t*)0x7fff001fed83 = 0x83;
    *(uint8_t*)0x7fff001fed82 = 0x4d;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint64_t*)0x7fff001fed80 = v10854;

    // 0x142670e8d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t779;
    *(uint8_t*)0x7fff001fedde = t780;
    *(uint8_t*)0x7fff001feddd = t781;
    *(uint8_t*)0x7fff001feddc = t782;
    *(uint8_t*)0x7fff001feddb = t783;
    *(uint8_t*)0x7fff001fedda = t784;
    *(uint8_t*)0x7fff001fedd9 = t785;
    *(uint64_t*)0x7fff001fedd8 = v10683;

    // 0x142670ea9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t786;
    *(uint8_t*)0x7fff001fedce = t787;
    *(uint8_t*)0x7fff001fedcd = t788;
    *(uint8_t*)0x7fff001fedcc = t789;
    *(uint8_t*)0x7fff001fedcb = t790;
    *(uint8_t*)0x7fff001fedca = t791;
    *(uint8_t*)0x7fff001fedc9 = t792;
    *(uint64_t*)0x7fff001fedc8 = v10907;

    // 0x142670f82: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t793;
    *(uint8_t*)0x7fff001fedee = t794;
    *(uint8_t*)0x7fff001feded = t795;
    *(uint8_t*)0x7fff001fedec = t796;
    *(uint8_t*)0x7fff001fedeb = t797;
    *(uint8_t*)0x7fff001fedea = t798;
    *(uint8_t*)0x7fff001fede9 = t799;
    *(uint64_t*)0x7fff001fede8 = v10999;

    // 0x142670fc1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11227;

    // 0x142670ff9: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v8862;

    // 0x142671001: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v11313;

    // 0x142671011: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v11328;

    // 0x14267101c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t800;
    *(uint8_t*)0x7fff001fede6 = t801;
    *(uint8_t*)0x7fff001fede5 = t802;
    *(uint8_t*)0x7fff001fede4 = t803;
    *(uint8_t*)0x7fff001fede3 = t804;
    *(uint8_t*)0x7fff001fede2 = t805;
    *(uint8_t*)0x7fff001fede1 = t806;
    *(uint64_t*)0x7fff001fede0 = v11341;

    // 0x142671027: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v11354;

    // 0x14267103d: mov qword ptr [rbx + r14], r15
    *(uint64_t*)0x7fff001ff048 = v11367;

    // 0x14267104e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t807;
    *(uint8_t*)0x7fff001fee1e = t808;
    *(uint8_t*)0x7fff001fee1d = t809;
    *(uint8_t*)0x7fff001fee1c = t810;
    *(uint8_t*)0x7fff001fee1b = t811;
    *(uint8_t*)0x7fff001fee1a = t812;
    *(uint8_t*)0x7fff001fee19 = t813;
    *(uint64_t*)0x7fff001fee18 = v11402;

    // 0x142671089: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v11384;

    // 0x1426710a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t814;
    *(uint8_t*)0x7fff001fee16 = t815;
    *(uint8_t*)0x7fff001fee15 = t816;
    *(uint8_t*)0x7fff001fee14 = t817;
    *(uint8_t*)0x7fff001fee13 = t818;
    *(uint8_t*)0x7fff001fee12 = t819;
    *(uint8_t*)0x7fff001fee11 = t820;
    *(uint64_t*)0x7fff001fee10 = v11525;

    // 0x142671222: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t821;
    *(uint8_t*)0x7fff001fee46 = t822;
    *(uint8_t*)0x7fff001fee45 = t823;
    *(uint8_t*)0x7fff001fee44 = t824;
    *(uint8_t*)0x7fff001fee43 = t825;
    *(uint8_t*)0x7fff001fee42 = t826;
    *(uint8_t*)0x7fff001fee41 = t827;
    *(uint64_t*)0x7fff001fee40 = v11867;

    // 0x142671226: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t828;
    *(uint8_t*)0x7fff001fee4e = t829;
    *(uint8_t*)0x7fff001fee4d = t830;
    *(uint8_t*)0x7fff001fee4c = t831;
    *(uint8_t*)0x7fff001fee4b = t832;
    *(uint8_t*)0x7fff001fee4a = t833;
    *(uint8_t*)0x7fff001fee49 = t834;
    *(uint64_t*)0x7fff001fee48 = v11608;

    // 0x14267122b: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t835;
    *(uint8_t*)0x7fff001feece = t836;
    *(uint8_t*)0x7fff001feecd = t837;
    *(uint8_t*)0x7fff001feecc = t838;
    *(uint8_t*)0x7fff001feecb = t839;
    *(uint8_t*)0x7fff001feeca = t840;
    *(uint8_t*)0x7fff001feec9 = t841;
    *(uint64_t*)0x7fff001feec8 = v11706;

    // 0x142671233: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v11762;

    // 0x14267123b: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v11818;

    // 0x142671258: mov qword ptr [r12 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v11955;

    // 0x1426712a9: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12039;

    // 0x142671347: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t842;
    *(uint8_t*)0x7fff001fefe6 = t843;
    *(uint8_t*)0x7fff001fefe5 = t844;
    *(uint8_t*)0x7fff001fefe4 = t845;
    *(uint8_t*)0x7fff001fefe3 = t846;
    *(uint8_t*)0x7fff001fefe2 = t847;
    *(uint8_t*)0x7fff001fefe1 = t848;
    *(uint64_t*)0x7fff001fefe0 = v12215;

    // 0x14267136b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v12256;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v12394;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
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
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t849;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v11964;
    *(uint8_t*)0x7fff001ff026 = v11965;
    *(uint8_t*)0x7fff001ff025 = v11966;
    *(uint8_t*)0x7fff001ff024 = v11967;
    *(uint8_t*)0x7fff001ff023 = v11968;
    *(uint8_t*)0x7fff001ff022 = v11969;
    *(uint8_t*)0x7fff001ff021 = v11970;
    *(uint8_t*)0x7fff001ff01f = v2584;
    *(uint8_t*)0x7fff001ff01e = v2585;
    *(uint8_t*)0x7fff001ff01d = v2586;
    *(uint8_t*)0x7fff001ff01c = v2587;
    *(uint8_t*)0x7fff001ff01b = v2588;
    *(uint8_t*)0x7fff001ff01a = v2589;
    *(uint8_t*)0x7fff001ff019 = v2590;
    *(uint128_t*)0x7fff001ff018 = v12540;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t850;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2535;
    *(uint8_t*)0x7fff001feff6 = v2536;
    *(uint8_t*)0x7fff001feff5 = v2537;
    *(uint8_t*)0x7fff001feff4 = v2538;
    *(uint8_t*)0x7fff001feff3 = v2539;
    *(uint8_t*)0x7fff001feff2 = v2540;
    *(uint8_t*)0x7fff001feff1 = v2541;
    *(uint8_t*)0x7fff001feff0 = v2542;
    *(uint8_t*)0x7fff001fefef = v2524;
    *(uint8_t*)0x7fff001fefee = v2525;
    *(uint8_t*)0x7fff001fefed = v2526;
    *(uint8_t*)0x7fff001fefec = v2527;
    *(uint8_t*)0x7fff001fefeb = v2528;
    *(uint8_t*)0x7fff001fefea = v2529;
    *(uint8_t*)0x7fff001fefe9 = v2530;
    *(uint128_t*)0x7fff001fefe8 = v12631;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t851;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2494;
    *(uint8_t*)0x7fff001fefd6 = v2495;
    *(uint8_t*)0x7fff001fefd5 = v2496;
    *(uint8_t*)0x7fff001fefd4 = v2497;
    *(uint8_t*)0x7fff001fefd3 = v2498;
    *(uint8_t*)0x7fff001fefd2 = v2499;
    *(uint8_t*)0x7fff001fefd1 = v2500;
    *(uint8_t*)0x7fff001fefd0 = v2501;
    *(uint8_t*)0x7fff001fefcf = v2483;
    *(uint8_t*)0x7fff001fefce = v2484;
    *(uint8_t*)0x7fff001fefcd = v2485;
    *(uint8_t*)0x7fff001fefcc = v2486;
    *(uint8_t*)0x7fff001fefcb = v2487;
    *(uint8_t*)0x7fff001fefca = v2488;
    *(uint8_t*)0x7fff001fefc9 = v2489;
    *(uint128_t*)0x7fff001fefc8 = v12692;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t852;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2472;
    *(uint8_t*)0x7fff001fefc6 = v2473;
    *(uint8_t*)0x7fff001fefc5 = v2474;
    *(uint8_t*)0x7fff001fefc4 = v2475;
    *(uint8_t*)0x7fff001fefc3 = v2476;
    *(uint8_t*)0x7fff001fefc2 = v2477;
    *(uint8_t*)0x7fff001fefc1 = v2478;
    *(uint8_t*)0x7fff001fefc0 = v2479;
    *(uint8_t*)0x7fff001fefbf = v11916;
    *(uint8_t*)0x7fff001fefbe = v11917;
    *(uint8_t*)0x7fff001fefbd = v11918;
    *(uint8_t*)0x7fff001fefbc = v11919;
    *(uint8_t*)0x7fff001fefbb = v11920;
    *(uint8_t*)0x7fff001fefba = v11921;
    *(uint8_t*)0x7fff001fefb9 = v11922;
    *(uint128_t*)0x7fff001fefb8 = v12723;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t853;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v7820;
    *(uint8_t*)0x7fff001fefb6 = v7821;
    *(uint8_t*)0x7fff001fefb5 = v7822;
    *(uint8_t*)0x7fff001fefb4 = v7823;
    *(uint8_t*)0x7fff001fefb3 = v7824;
    *(uint8_t*)0x7fff001fefb2 = v7825;
    *(uint8_t*)0x7fff001fefb1 = v7826;
    *(uint8_t*)0x7fff001fefaf = v2431;
    *(uint8_t*)0x7fff001fefae = v2432;
    *(uint8_t*)0x7fff001fefad = v2433;
    *(uint8_t*)0x7fff001fefac = v2434;
    *(uint8_t*)0x7fff001fefab = v2435;
    *(uint8_t*)0x7fff001fefaa = v2436;
    *(uint8_t*)0x7fff001fefa9 = v2437;
    *(uint128_t*)0x7fff001fefa8 = v12754;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x3d;
    *(uint128_t*)0x7fff001fef88 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t854;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v11894;
    *(uint8_t*)0x7fff001fef56 = v11895;
    *(uint8_t*)0x7fff001fef55 = v11896;
    *(uint8_t*)0x7fff001fef54 = v11897;
    *(uint8_t*)0x7fff001fef53 = v11898;
    *(uint8_t*)0x7fff001fef52 = v11899;
    *(uint8_t*)0x7fff001fef51 = v11900;
    *(uint8_t*)0x7fff001fef4f = v2214;
    *(uint8_t*)0x7fff001fef4e = v2215;
    *(uint8_t*)0x7fff001fef4d = v2216;
    *(uint8_t*)0x7fff001fef4c = v2217;
    *(uint8_t*)0x7fff001fef4b = v2218;
    *(uint8_t*)0x7fff001fef4a = v2219;
    *(uint8_t*)0x7fff001fef49 = v2220;
    *(uint128_t*)0x7fff001fef48 = v12935;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t855;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2184;
    *(uint8_t*)0x7fff001fef26 = v2185;
    *(uint8_t*)0x7fff001fef25 = v2186;
    *(uint8_t*)0x7fff001fef24 = v2187;
    *(uint8_t*)0x7fff001fef23 = v2188;
    *(uint8_t*)0x7fff001fef22 = v2189;
    *(uint8_t*)0x7fff001fef21 = v2190;
    *(uint8_t*)0x7fff001fef20 = v2191;
    *(uint8_t*)0x7fff001fef1f = v2165;
    *(uint8_t*)0x7fff001fef1e = v2166;
    *(uint8_t*)0x7fff001fef1d = v2167;
    *(uint8_t*)0x7fff001fef1c = v2168;
    *(uint8_t*)0x7fff001fef1b = v2169;
    *(uint8_t*)0x7fff001fef1a = v2170;
    *(uint8_t*)0x7fff001fef19 = v2171;
    *(uint128_t*)0x7fff001fef18 = v13026;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x60;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x4;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t856;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2143;
    *(uint8_t*)0x7fff001fef06 = v2144;
    *(uint8_t*)0x7fff001fef05 = v2145;
    *(uint8_t*)0x7fff001fef04 = v2146;
    *(uint8_t*)0x7fff001fef03 = v2147;
    *(uint8_t*)0x7fff001fef02 = v2148;
    *(uint8_t*)0x7fff001fef01 = v2149;
    *(uint8_t*)0x7fff001feeff = v7742;
    *(uint8_t*)0x7fff001feefe = v7743;
    *(uint8_t*)0x7fff001feefd = v7744;
    *(uint8_t*)0x7fff001feefc = v7745;
    *(uint8_t*)0x7fff001feefb = v7746;
    *(uint8_t*)0x7fff001feefa = v7747;
    *(uint8_t*)0x7fff001feef9 = v7748;
    *(uint128_t*)0x7fff001feef8 = v13087;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t857;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v11883;
    *(uint8_t*)0x7fff001feed6 = v11884;
    *(uint8_t*)0x7fff001feed5 = v11885;
    *(uint8_t*)0x7fff001feed4 = v11886;
    *(uint8_t*)0x7fff001feed3 = v11887;
    *(uint8_t*)0x7fff001feed2 = v11888;
    *(uint8_t*)0x7fff001feed1 = v11889;
    *(uint8_t*)0x7fff001feecf = v11872;
    *(uint8_t*)0x7fff001feece = v11873;
    *(uint8_t*)0x7fff001feecd = v11874;
    *(uint8_t*)0x7fff001feecc = v11875;
    *(uint8_t*)0x7fff001feecb = v11876;
    *(uint8_t*)0x7fff001feeca = v11877;
    *(uint8_t*)0x7fff001feec9 = v11878;
    *(uint128_t*)0x7fff001feec8 = v13178;

    // 0x1425d006c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feecf = t858;
    *(uint8_t*)0x7fff001feece = t859;
    *(uint8_t*)0x7fff001feecd = t860;
    *(uint8_t*)0x7fff001feecc = t861;
    *(uint8_t*)0x7fff001feecb = t862;
    *(uint8_t*)0x7fff001feeca = t863;
    *(uint8_t*)0x7fff001feec9 = t864;
    *(uint64_t*)0x7fff001feec8 = v13233;

    // 0x1425d007d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = t865;
    *(uint8_t*)0x7fff001ff06e = t866;
    *(uint8_t*)0x7fff001ff06d = t867;
    *(uint8_t*)0x7fff001ff06c = t868;
    *(uint8_t*)0x7fff001ff06b = t869;
    *(uint8_t*)0x7fff001ff06a = t870;
    *(uint8_t*)0x7fff001ff069 = t871;
    *(uint64_t*)0x7fff001ff068 = v13254;

    // 0x14267080d: push rbp
    *(uint8_t*)0x7fff001feeb7 = t872;
    *(uint8_t*)0x7fff001feeb6 = t873;
    *(uint8_t*)0x7fff001feeb5 = t874;
    *(uint8_t*)0x7fff001feeb4 = t875;
    *(uint8_t*)0x7fff001feeb3 = t876;
    *(uint8_t*)0x7fff001feeb2 = t877;
    *(uint8_t*)0x7fff001feeb1 = t878;
    *(uint64_t*)0x7fff001feeb0 = v12390;

    // 0x142670820: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v13315;

    // 0x14267085a: cmp r14d, 0x48
    *(bytes<0>*)<sym> = 0x3361b000;

    // 0x14267087c: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0xad5244;

    // 0x1426708a8: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fedbf = 0x80;
    *(uint8_t*)0x7fff001fedbe = 0x2b;
    *(uint8_t*)0x7fff001fedbd = 0x54;
    *(uint8_t*)0x7fff001fedbc = 0x91;
    *(uint8_t*)0x7fff001fedbb = 0x33;
    *(uint8_t*)0x7fff001fedba = 0x61;
    *(uint8_t*)0x7fff001fedb9 = 0xb0;
    *(uint64_t*)0x7fff001fedb8 = v13467;

    // 0x1426708bc: cmp r11, r8
    *(bytes<0>*)<sym> = t879;

    // 0x1426708c6: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee88 = v13504;

    // 0x1426708d4: cmp r11, r8
    *(bytes<0>*)<sym> = t880;

    // 0x1426708e5: cmp r11, r8
    *(bytes<0>*)<sym> = t881;

    // 0x1426708ec: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001feead = t882;
    *(uint8_t*)0x7fff001feead = t882;

    // 0x14267090a: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee9f = t883;
    *(uint8_t*)0x7fff001fee9e = t884;
    *(uint8_t*)0x7fff001fee9d = t885;
    *(uint8_t*)0x7fff001fee9c = t886;
    *(uint8_t*)0x7fff001fee9b = t887;
    *(uint8_t*)0x7fff001fee9a = t888;
    *(uint8_t*)0x7fff001fee99 = t889;
    *(uint64_t*)0x7fff001fee98 = v13560;

    // 0x14267090e: mov r8d, r10d
    *(bytes<0>*)<sym> = t890;

    // 0x142670924: movzx r8d, r8b
    *(bytes<0>*)<sym> = t891;
    *(bytes<0>*)<sym> = t892;

    // 0x14267092c: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fedc7 = t893;
    *(uint8_t*)0x7fff001fedc6 = t894;
    *(uint8_t*)0x7fff001fedc5 = t895;
    *(uint8_t*)0x7fff001fedc4 = t896;
    *(uint8_t*)0x7fff001fedc3 = t897;
    *(uint8_t*)0x7fff001fedc2 = t898;
    *(uint8_t*)0x7fff001fedc1 = t899;
    *(uint64_t*)0x7fff001fedc0 = v13607;

    // 0x14267093a: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x78;

    // 0x142670951: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142670967: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fedaf = 0x80;
    *(uint8_t*)0x7fff001fedae = 0x2b;
    *(uint8_t*)0x7fff001fedad = 0x54;
    *(uint8_t*)0x7fff001fedac = 0x91;
    *(uint8_t*)0x7fff001fedab = 0x33;
    *(uint8_t*)0x7fff001fedaa = 0x61;
    *(uint8_t*)0x7fff001feda9 = 0xb0;
    *(uint64_t*)0x7fff001feda8 = v13706;

    // 0x142670985: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fedb7 = t900;
    *(uint8_t*)0x7fff001fedb6 = t901;
    *(uint8_t*)0x7fff001fedb5 = t902;
    *(uint8_t*)0x7fff001fedb4 = t903;
    *(uint8_t*)0x7fff001fedb3 = t904;
    *(uint8_t*)0x7fff001fedb2 = t905;
    *(uint8_t*)0x7fff001fedb1 = t906;
    *(uint64_t*)0x7fff001fedb0 = v13745;

    // 0x14267098e: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x3361b000;

    // 0x1426709a0: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0xad5244;

    // 0x1426709ba: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed9f = 0x80;
    *(uint8_t*)0x7fff001fed9e = 0x2b;
    *(uint8_t*)0x7fff001fed9d = 0x54;
    *(uint8_t*)0x7fff001fed9c = 0x91;
    *(uint8_t*)0x7fff001fed9b = 0x33;
    *(uint8_t*)0x7fff001fed9a = 0x61;
    *(uint8_t*)0x7fff001fed99 = 0xb0;
    *(uint64_t*)0x7fff001fed98 = v13841;

    // 0x1426709f5: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001feda7 = t907;
    *(uint8_t*)0x7fff001feda6 = t908;
    *(uint8_t*)0x7fff001feda5 = t909;
    *(uint8_t*)0x7fff001feda4 = t910;
    *(uint8_t*)0x7fff001feda3 = t911;
    *(uint8_t*)0x7fff001feda2 = t912;
    *(uint8_t*)0x7fff001feda1 = t913;
    *(uint64_t*)0x7fff001feda0 = v13909;

    // 0x142670af6: cmp r9, rax
    *(bytes<0>*)<sym> = t914;

    // 0x142670b01: and eax, edi
    *(bytes<0>*)<sym> = t915;

    // 0x142670b14: cmp r11, rax
    *(bytes<0>*)<sym> = t916;

    // 0x142670b17: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001feeae = t917;
    *(uint8_t*)0x7fff001feeae = t917;

    // 0x142670b27: cmp r11, rax
    *(bytes<0>*)<sym> = t918;

    // 0x142670ba0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fede7 = 0x14;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xae;
    *(uint8_t*)0x7fff001fede4 = 0x39;
    *(uint8_t*)0x7fff001fede3 = 0xda;
    *(uint8_t*)0x7fff001fede2 = 0x42;
    *(uint8_t*)0x7fff001fede1 = 0xaf;
    *(uint64_t*)0x7fff001fede0 = v14383;

    // 0x142670be6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001feddf = 0xa3;
    *(uint8_t*)0x7fff001fedde = 0xec;
    *(uint8_t*)0x7fff001feddd = 0x6e;
    *(uint8_t*)0x7fff001feddc = 0x20;
    *(uint8_t*)0x7fff001feddb = 0x2;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0xbf;
    *(uint64_t*)0x7fff001fedd8 = v14463;

    // 0x142670bed: mov ecx, r11d
    *(bytes<0>*)<sym> = t919;

    // 0x142670bf3: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001feeaf = t920;
    *(uint8_t*)0x7fff001feeaf = t920;

    // 0x142670bf6: mov edi, r11d
    *(bytes<0>*)<sym> = t919;

    // 0x142670bfc: and edi, edx
    *(bytes<0>*)<sym> = t921;

    // 0x142670bfe: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fedcf = t922;
    *(uint8_t*)0x7fff001fedce = t923;
    *(uint8_t*)0x7fff001fedcd = t924;
    *(uint8_t*)0x7fff001fedcc = t925;
    *(uint8_t*)0x7fff001fedcb = t926;
    *(uint8_t*)0x7fff001fedca = t927;
    *(uint8_t*)0x7fff001fedc9 = t928;
    *(uint64_t*)0x7fff001fedc8 = v14503;

    // 0x142670c05: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t929;
    *(uint8_t*)0x7fff001fee7e = t930;
    *(uint8_t*)0x7fff001fee7d = t931;
    *(uint8_t*)0x7fff001fee7c = t932;
    *(uint8_t*)0x7fff001fee7b = t933;
    *(uint8_t*)0x7fff001fee7a = t934;
    *(uint8_t*)0x7fff001fee79 = t935;
    *(uint64_t*)0x7fff001fee78 = v14235;

    // 0x142670c12: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fedef = t936;
    *(uint8_t*)0x7fff001fedee = t937;
    *(uint8_t*)0x7fff001feded = t938;
    *(uint8_t*)0x7fff001fedec = t939;
    *(uint8_t*)0x7fff001fedeb = t940;
    *(uint8_t*)0x7fff001fedea = t941;
    *(uint8_t*)0x7fff001fede9 = t942;
    *(uint64_t*)0x7fff001fede8 = v14534;

    // 0x142670c34: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee97 = t943;
    *(uint8_t*)0x7fff001fee96 = t944;
    *(uint8_t*)0x7fff001fee95 = t945;
    *(uint8_t*)0x7fff001fee94 = t946;
    *(uint8_t*)0x7fff001fee93 = t947;
    *(uint8_t*)0x7fff001fee92 = t948;
    *(uint8_t*)0x7fff001fee91 = t949;
    *(uint64_t*)0x7fff001fee90 = v14573;

    // 0x142670c81: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xad;
    *(uint8_t*)0x7fff001fedf6 = 0x89;
    *(uint8_t*)0x7fff001fedf5 = 0x6;
    *(uint8_t*)0x7fff001fedf4 = 0x47;
    *(uint8_t*)0x7fff001fedf3 = 0xe;
    *(uint8_t*)0x7fff001fedf2 = 0x54;
    *(uint8_t*)0x7fff001fedf1 = 0x32;
    *(uint64_t*)0x7fff001fedf0 = v14668;

    // 0x142670c99: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14692;

    // 0x142670cd4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14768;

    // 0x142670d64: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee17 = 0x15;
    *(uint8_t*)0x7fff001fee16 = 0xc9;
    *(uint8_t*)0x7fff001fee15 = 0x72;
    *(uint8_t*)0x7fff001fee14 = 0x64;
    *(uint8_t*)0x7fff001fee13 = 0x93;
    *(uint8_t*)0x7fff001fee12 = 0x9b;
    *(uint8_t*)0x7fff001fee11 = 0x3a;
    *(uint64_t*)0x7fff001fee10 = v14915;

    // 0x142670daa: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee0f = 0xac;
    *(uint8_t*)0x7fff001fee0e = 0x64;
    *(uint8_t*)0x7fff001fee0d = 0x76;
    *(uint8_t*)0x7fff001fee0c = 0x35;
    *(uint8_t*)0x7fff001fee0b = 0xe6;
    *(uint8_t*)0x7fff001fee0a = 0xc9;
    *(uint8_t*)0x7fff001fee09 = 0xc9;
    *(uint64_t*)0x7fff001fee08 = v14995;

    // 0x142670dbe: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15033;

    // 0x142670dc5: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fee3f = t950;
    *(uint8_t*)0x7fff001fee3e = t951;
    *(uint8_t*)0x7fff001fee3d = t952;
    *(uint8_t*)0x7fff001fee3c = t953;
    *(uint8_t*)0x7fff001fee3b = t954;
    *(uint8_t*)0x7fff001fee3a = t955;
    *(uint8_t*)0x7fff001fee39 = t956;
    *(uint64_t*)0x7fff001fee38 = v14500;

    // 0x142670dc9: mov ecx, ebx
    *(bytes<0>*)<sym> = t957;

    // 0x142670de2: movzx ecx, cl
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x142670de5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee27 = t960;
    *(uint8_t*)0x7fff001fee26 = t961;
    *(uint8_t*)0x7fff001fee25 = t962;
    *(uint8_t*)0x7fff001fee24 = t963;
    *(uint8_t*)0x7fff001fee23 = t964;
    *(uint8_t*)0x7fff001fee22 = t965;
    *(uint8_t*)0x7fff001fee21 = t966;
    *(uint64_t*)0x7fff001fee20 = v15091;

    // 0x142670e3c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee1f = 0xf3;
    *(uint8_t*)0x7fff001fee1e = 0x63;
    *(uint8_t*)0x7fff001fee1d = 0x53;
    *(uint8_t*)0x7fff001fee1c = 0xaf;
    *(uint8_t*)0x7fff001fee1b = 0x2c;
    *(uint8_t*)0x7fff001fee1a = 0x83;
    *(uint8_t*)0x7fff001fee19 = 0xad;
    *(uint64_t*)0x7fff001fee18 = v15188;

    // 0x142670e52: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v15212;

    // 0x142670e82: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fee07 = 0x5e;
    *(uint8_t*)0x7fff001fee06 = 0xc6;
    *(uint8_t*)0x7fff001fee05 = 0x52;
    *(uint8_t*)0x7fff001fee04 = 0xa4;
    *(uint8_t*)0x7fff001fee03 = 0x83;
    *(uint8_t*)0x7fff001fee02 = 0x4d;
    *(uint8_t*)0x7fff001fee01 = 0xd0;
    *(uint64_t*)0x7fff001fee00 = v15279;

    // 0x142670e8d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fee5f = t967;
    *(uint8_t*)0x7fff001fee5e = t968;
    *(uint8_t*)0x7fff001fee5d = t969;
    *(uint8_t*)0x7fff001fee5c = t970;
    *(uint8_t*)0x7fff001fee5b = t971;
    *(uint8_t*)0x7fff001fee5a = t972;
    *(uint8_t*)0x7fff001fee59 = t973;
    *(uint64_t*)0x7fff001fee58 = v15108;

    // 0x142670ea9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee4f = t974;
    *(uint8_t*)0x7fff001fee4e = t975;
    *(uint8_t*)0x7fff001fee4d = t976;
    *(uint8_t*)0x7fff001fee4c = t977;
    *(uint8_t*)0x7fff001fee4b = t978;
    *(uint8_t*)0x7fff001fee4a = t979;
    *(uint8_t*)0x7fff001fee49 = t980;
    *(uint64_t*)0x7fff001fee48 = v15332;

    // 0x142670f82: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee6f = t981;
    *(uint8_t*)0x7fff001fee6e = t982;
    *(uint8_t*)0x7fff001fee6d = t983;
    *(uint8_t*)0x7fff001fee6c = t984;
    *(uint8_t*)0x7fff001fee6b = t985;
    *(uint8_t*)0x7fff001fee6a = t986;
    *(uint8_t*)0x7fff001fee69 = t987;
    *(uint64_t*)0x7fff001fee68 = v15424;

    // 0x142670fb5: mov eax, ebx
    *(bytes<0>*)<sym> = t957;

    // 0x142670fbe: movzx eax, al
    *(bytes<0>*)<sym> = t988;
    *(bytes<0>*)<sym> = t989;

    // 0x142670fc1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feea7 = t990;
    *(uint8_t*)0x7fff001feea6 = t991;
    *(uint8_t*)0x7fff001feea5 = t992;
    *(uint8_t*)0x7fff001feea4 = t993;
    *(uint8_t*)0x7fff001feea3 = t994;
    *(uint8_t*)0x7fff001feea2 = t995;
    *(uint8_t*)0x7fff001feea1 = t996;
    *(uint64_t*)0x7fff001feea0 = v15655;

    // 0x142670ff9: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fee57 = t997;
    *(uint8_t*)0x7fff001fee56 = t998;
    *(uint8_t*)0x7fff001fee55 = t999;
    *(uint8_t*)0x7fff001fee54 = t1000;
    *(uint8_t*)0x7fff001fee53 = t1001;
    *(uint8_t*)0x7fff001fee52 = t1002;
    *(uint8_t*)0x7fff001fee51 = t1003;
    *(uint64_t*)0x7fff001fee50 = v13210;

    // 0x142671001: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fee47 = t1004;
    *(uint8_t*)0x7fff001fee46 = t1005;
    *(uint8_t*)0x7fff001fee45 = t1006;
    *(uint8_t*)0x7fff001fee44 = t1007;
    *(uint8_t*)0x7fff001fee43 = t1008;
    *(uint8_t*)0x7fff001fee42 = t1009;
    *(uint8_t*)0x7fff001fee41 = t1010;
    *(uint64_t*)0x7fff001fee40 = v15741;

    // 0x142671011: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x3d;
    *(uint64_t*)0x7fff001fee30 = v15756;

    // 0x14267101c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v15769;

    // 0x142671027: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v15782;

    // 0x14267103d: mov qword ptr [rbx + r14], r15
    *(uint8_t*)0x7fff001fed8f = t1011;
    *(uint8_t*)0x7fff001fed8e = t1012;
    *(uint8_t*)0x7fff001fed8d = t1013;
    *(uint8_t*)0x7fff001fed8c = t1014;
    *(uint8_t*)0x7fff001fed8b = t1015;
    *(uint8_t*)0x7fff001fed8a = t1016;
    *(uint8_t*)0x7fff001fed89 = t1017;
    *(uint64_t*)0x7fff001fed88 = v15795;

    // 0x142671041: and r11d, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x14267104e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee9f = t1019;
    *(uint8_t*)0x7fff001fee9e = t1020;
    *(uint8_t*)0x7fff001fee9d = t1021;
    *(uint8_t*)0x7fff001fee9c = t1022;
    *(uint8_t*)0x7fff001fee9b = t1023;
    *(uint8_t*)0x7fff001fee9a = t1024;
    *(uint8_t*)0x7fff001fee99 = t1025;
    *(uint64_t*)0x7fff001fee98 = v15831;

    // 0x142671089: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee8f = t1026;
    *(uint8_t*)0x7fff001fee8e = t1027;
    *(uint8_t*)0x7fff001fee8d = t1028;
    *(uint8_t*)0x7fff001fee8c = t1029;
    *(uint8_t*)0x7fff001fee8b = t1030;
    *(uint8_t*)0x7fff001fee8a = t1031;
    *(uint8_t*)0x7fff001fee89 = t1032;
    *(uint64_t*)0x7fff001fee88 = v15813;

    // 0x1426710a1: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee97 = t1033;
    *(uint8_t*)0x7fff001fee96 = t1034;
    *(uint8_t*)0x7fff001fee95 = t1035;
    *(uint8_t*)0x7fff001fee94 = t1036;
    *(uint8_t*)0x7fff001fee93 = t1037;
    *(uint8_t*)0x7fff001fee92 = t1038;
    *(uint8_t*)0x7fff001fee91 = t1039;
    *(uint64_t*)0x7fff001fee90 = v15954;

    // 0x142671115: mov ecx, r15d
    *(bytes<0>*)<sym> = t1040;

    // 0x142671145: movzx ecx, r9b
    *(bytes<0>*)<sym> = t1041;
    *(bytes<0>*)<sym> = t1042;

    // 0x142671222: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001feecf = t1043;
    *(uint8_t*)0x7fff001feece = t1044;
    *(uint8_t*)0x7fff001feecd = t1045;
    *(uint8_t*)0x7fff001feecc = t1046;
    *(uint8_t*)0x7fff001feecb = t1047;
    *(uint8_t*)0x7fff001feeca = t1048;
    *(uint8_t*)0x7fff001feec9 = t1049;
    *(uint64_t*)0x7fff001feec8 = v16299;

    // 0x142671226: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001feed7 = t1050;
    *(uint8_t*)0x7fff001feed6 = t1051;
    *(uint8_t*)0x7fff001feed5 = t1052;
    *(uint8_t*)0x7fff001feed4 = t1053;
    *(uint8_t*)0x7fff001feed3 = t1054;
    *(uint8_t*)0x7fff001feed2 = t1055;
    *(uint8_t*)0x7fff001feed1 = t1056;
    *(uint64_t*)0x7fff001feed0 = v16037;

    // 0x14267122b: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001fef57 = t1057;
    *(uint8_t*)0x7fff001fef56 = t1058;
    *(uint8_t*)0x7fff001fef55 = t1059;
    *(uint8_t*)0x7fff001fef54 = t1060;
    *(uint8_t*)0x7fff001fef53 = t1061;
    *(uint8_t*)0x7fff001fef52 = t1062;
    *(uint8_t*)0x7fff001fef51 = t1063;
    *(uint64_t*)0x7fff001fef50 = v16138;

    // 0x142671233: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001fef77 = t1064;
    *(uint8_t*)0x7fff001fef76 = t1065;
    *(uint8_t*)0x7fff001fef75 = t1066;
    *(uint8_t*)0x7fff001fef74 = t1067;
    *(uint8_t*)0x7fff001fef73 = t1068;
    *(uint8_t*)0x7fff001fef72 = t1069;
    *(uint8_t*)0x7fff001fef71 = t1070;
    *(uint64_t*)0x7fff001fef70 = v16194;

    // 0x14267123b: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16250;

    // 0x14267124b: movzx eax, al
    *(bytes<0>*)<sym> = t1071;
    *(bytes<0>*)<sym> = t1072;

    // 0x142671258: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001ff027 = t1073;
    *(uint8_t*)0x7fff001ff026 = t1074;
    *(uint8_t*)0x7fff001ff025 = t1075;
    *(uint8_t*)0x7fff001ff024 = t1076;
    *(uint8_t*)0x7fff001ff023 = t1077;
    *(uint8_t*)0x7fff001ff022 = t1078;
    *(uint8_t*)0x7fff001ff021 = t1079;
    *(uint64_t*)0x7fff001ff020 = v16389;

    // 0x1426712a9: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff067 = t1080;
    *(uint8_t*)0x7fff001ff066 = t1081;
    *(uint8_t*)0x7fff001ff065 = t1082;
    *(uint8_t*)0x7fff001ff064 = t1083;
    *(uint8_t*)0x7fff001ff063 = t1084;
    *(uint8_t*)0x7fff001ff062 = t1085;
    *(uint8_t*)0x7fff001ff061 = t1086;
    *(uint64_t*)0x7fff001ff060 = v16473;

    // 0x142671347: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff06f = t1087;
    *(uint8_t*)0x7fff001ff06e = t1088;
    *(uint8_t*)0x7fff001ff06d = t1089;
    *(uint8_t*)0x7fff001ff06c = t1090;
    *(uint8_t*)0x7fff001ff06b = t1091;
    *(uint8_t*)0x7fff001ff06a = t1092;
    *(uint8_t*)0x7fff001ff069 = t1093;
    *(uint64_t*)0x7fff001ff068 = v16649;

    // 0x14267136b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff077 = t1094;
    *(uint8_t*)0x7fff001ff076 = t1095;
    *(uint8_t*)0x7fff001ff075 = t1096;
    *(uint8_t*)0x7fff001ff074 = t1097;
    *(uint8_t*)0x7fff001ff073 = t1098;
    *(uint8_t*)0x7fff001ff072 = t1099;
    *(uint8_t*)0x7fff001ff071 = t1100;
    *(uint64_t*)0x7fff001ff070 = v16690;

    // 0x1404032bd: call 0x14038d18e
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x40;
    *(uint8_t*)0x7fff001feec2 = 0x40;
    *(uint8_t*)0x7fff001feec1 = 0x32;
    *(uint64_t*)0x7fff001feec0 = 0x1404032c2;
```
