# Devirtualized pseudocode — chain driver_140498f43

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498f43` |
| seed | `0xef575ab64d5d3479` |
| insns_emulated | `4000` |
| expected_insns | `2165` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd253a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2063 |
| raw mem_writes | 5199 |
| stmts after lifting | 3870 |
| constant-only writes before fold | 2280 |
| constant-only writes after fold  | 2280 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1608 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd253a4
```

## CSE common sub-expressions

```
    t1 = (v5038 ^ v5036)
    t2 = (v5040 * v5036)
    t3 = (v5051 >> 0x3c)
    t4 = (v5060 >> 0x3c)
    t5 = zext<?>(v5071)
    t6 = (v5064 >> (zext<64>(extract<7:0>(v5053)) & 0x3f))
    t7 = (v5083 ^ v5081)
    t8 = (v5085 * v5081)
    t9 = (v5096 >> 0x3c)
   t10 = (v5105 >> 0x3c)
   t11 = zext<?>(v5116)
   t12 = (v5109 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t13 = (v5074 ^ v5047)
   t14 = (v5126 * v5036)
   t15 = (v5119 ^ v5092)
   t16 = (v5137 * v5081)
   t17 = (v5144 ^ v5133)
   t18 = (v5157 ^ v5155)
   t19 = (v5159 * v5155)
   t20 = (v5170 >> 0x3c)
   t21 = (v5179 >> 0x3c)
   t22 = zext<?>(v5190)
   t23 = (v5183 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t24 = (v5200 ^ v5148)
   t25 = (v5193 ^ v5166)
   t26 = (v5209 * v5155)
   t27 = (v5216 ^ v5133)
   t28 = (v5034 ^ v5227)
   t29 = (v5229 * v5227)
   t30 = (v5240 >> 0x3c)
   t31 = (v5249 >> 0x3c)
   t32 = zext<?>(v5260)
   t33 = (v5253 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t34 = (v5270 ^ v5220)
   t35 = (v5272 | v5202)
   t36 = (v5263 ^ v5236)
   t37 = (v5286 * v5227)
   t38 = (v5293 ^ v5133)
   t39 = (v5304 ^ v5297)
   t40 = (v5306 | v5279)
   t41 = concat(0x0, ((v5332 == 0) ? 0x1 : 0x0))
   t42 = (v5543 - v5545)
   t43 = concat(extract<63:8>(v5297), 0x26)
   t44 = zext<?>(v5599)
   t45 = zext<?>(v5648)
   t46 = (v5618 + v5545)
   t47 = (v6036 - v6038)
   t48 = (v6040 + v6027)
   t49 = (v6056 + v6048)
   t50 = (v6913 - v6813)
   t51 = (v6906 + v6915)
   t52 = (v6923 - v6863)
   t53 = (v6939 + v6931)
   t54 = (v6949 + v6863)
   t55 = (v6955 + v6767)
   t56 = (v7087 + 0xffffffffffffff70)
   t57 = -(v6955)
   t58 = (v7317 + v6779)
   t59 = (v7332 - v7324)
   t60 = (v7342 + v7334)
   t61 = (v7374 + v7324)
   t62 = (v7760 + v6915)
   t63 = (v7767 - v7775)
   t64 = (v7789 + v7781)
   t65 = (v9755 ^ v9751)
   t66 = (v9757 * v9751)
   t67 = (v9768 >> 0x3c)
   t68 = (v9794 >> 0x32)
   t69 = zext<?>(v9805)
   t70 = (v9798 >> (zext<64>(extract<7:0>(v9770)) & 0x3f))
   t71 = (v9808 ^ v9764)
   t72 = (v9824 ^ v9822)
   t73 = (v9828 * v9822)
   t74 = (v9839 >> 0x3c)
   t75 = (v9848 >> 0x32)
   t76 = zext<?>(v9859)
   t77 = (v9852 >> (zext<64>(extract<7:0>(v9841)) & 0x3f))
   t78 = (v9815 * v9751)
   t79 = (v9862 ^ v9835)
   t80 = (v9873 * v9822)
   t81 = (v9869 ^ v9880)
   t82 = (v9940 ^ v9933)
   t83 = (v9955 ^ v9953)
   t84 = (v9957 * v9953)
   t85 = (v9968 >> 0x3c)
   t86 = (v9977 >> 0x32)
   t87 = zext<?>(v9988)
   t88 = (v9981 >> (zext<64>(extract<7:0>(v9970)) & 0x3f))
   t89 = (v9991 ^ v9964)
   t90 = (v9998 * v9953)
   t91 = (v10005 ^ v9880)
   t92 = (v10016 ^ v10009)
   t93 = (v10018 | v9942)
   t94 = concat(0x391c9b291a8ec5, ((v10034 == 1) ? 0x1 : 0x0))
   t95 = (v10040 ^ v10038)
   t96 = (v10042 * v10038)
   t97 = (v10053 >> 0x3c)
   t98 = (v10062 >> 0x32)
   t99 = zext<?>(v10073)
  t100 = (v10066 >> (zext<64>(extract<7:0>(v10055)) & 0x3f))
  t101 = concat(0x391c9b291a8ec5, (((v10034 == 1) ? 0x1 : 0x0) & 0x1))
  t102 = (v10076 ^ v10049)
  t103 = (v10090 * v10038)
  t104 = (v10097 ^ v9880)
  t105 = concat(0x0, ((v10123 == 1) ? 0x1 : 0x0))
  t106 = (v10143 ^ v10141)
  t107 = (v10145 * v10141)
  t108 = (v10156 >> 0x3c)
  t109 = (v10165 >> 0x32)
  t110 = zext<?>(v10176)
  t111 = (v10169 >> (zext<64>(extract<7:0>(v10158)) & 0x3f))
  t112 = zext<?>(v10187)
  t113 = zext<?>(v10190)
  t114 = (v10179 ^ v10152)
  t115 = (v10209 * v10141)
  t116 = (v10216 ^ v9880)
  t117 = (v10238 - v9743)
  t118 = (v10240 - v10248)
  t119 = (v10258 + v10250)
  t120 = concat(extract<63:8>(v9826), 0x20)
  t121 = zext<?>(v10298)
  t122 = zext<?>(v10350)
  t123 = (v10260 * v10191)
  t124 = (v10397 + v10384)
  t125 = (v10407 - v10399)
  t126 = zext<?>(v10494)
  t127 = zext<?>(v10571)
  t128 = (v10639 + v10384)
  t129 = (v10399 + v10430)
  t130 = (v10647 + v10430)
  t131 = (v10671 + v10663)
  t132 = -(v10655)
  t133 = -(v10748)
  t134 = zext<?>(v10819)
  t135 = zext<?>(v10822)
  t136 = zext<?>(v10832)
  t137 = zext<?>(v10835)
  t138 = zext<?>(v10843)
  t139 = zext<?>(v10852)
  t140 = zext<?>(v10861)
  t141 = zext<?>(v10869)
  t142 = zext<?>(v10878)
  t143 = zext<?>(v10881)
  t144 = zext<?>(v10890)
  t145 = (v10898 >> 0x15)
  t146 = zext<?>(v10907)
  t147 = zext<?>(v10910)
  t148 = (v10918 >> 0x14)
  t149 = zext<?>(v10927)
  t150 = concat(0x0, (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v10960)
  t152 = zext<?>(v10971)
  t153 = zext<?>(v10980)
  t154 = (v10981 << 0x15)
  t155 = (v10891 | v10991)
  t156 = zext<?>(v11007)
  t157 = (v11015 >> 0x2a)
  t158 = zext<?>(v11024)
  t159 = zext<?>(v11027)
  t160 = (v10817 >> 0x29)
  t161 = zext<?>(v11042)
  t162 = zext<?>(v11050)
  t163 = concat(0x0, (((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v11075)
  t165 = zext<?>(v11083)
  t166 = concat(0x0, ((v11104 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v11108)
  t168 = zext<?>(v11111)
  t169 = zext<?>(v11119)
  t170 = zext<?>(v11152)
  t171 = (v11178 & v10998)
  t172 = zext<?>(v11189)
  t173 = zext<?>(v11198)
  t174 = (v11199 << 0x2a)
  t175 = (v11180 | v11209)
  t176 = (v11225 >> 0x3e)
  t177 = (v11223 >> 0x3f)
  t178 = zext<?>(v11241)
  t179 = zext<?>(v11251)
  t180 = zext<?>(v11259)
  t181 = concat(extract<63:8>(v11209), (((~(v11269) & ~(v11273)) == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v11209), ((((~(v11269) & ~(v11273)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v11241)))
  t183 = concat(0x0, (((v11104 == 1) ? 0x1 : 0x0) & (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, ((((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0) | (((v11104 == 1) ? 0x1 : 0x0) & (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0))))
  t185 = zext<?>(v11298)
  t186 = zext<?>(v11306)
  t187 = concat(extract<63:8>(v11307), ((v11320 == 1) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v11307), (((v11320 == 1) ? 0x1 : 0x0) & ((((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0) | (((v11104 == 1) ? 0x1 : 0x0) & (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0)))))
  t189 = concat(0x1fff, (((~(v11333) & ~(v11337)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x1fff, ((((~(v11333) & ~(v11337)) == 1) ? 0x1 : 0x0) | (((v11320 == 1) ? 0x1 : 0x0) & ((((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0) | (((v11104 == 1) ? 0x1 : 0x0) & (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0))))))
  t191 = concat(0x1fff, (((((~(v11333) & ~(v11337)) == 1) ? 0x1 : 0x0) | (((v11320 == 1) ? 0x1 : 0x0) & ((((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0) | (((v11104 == 1) ? 0x1 : 0x0) & (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v11269) & ~(v11273)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v11241))))
  t192 = zext<?>(v11356)
  t193 = (v11357 << 0x3f)
  t194 = ((extract<0:0>((v11216 >> 0x3f)) == 0) ? v11216 : (v11216 & (v11216 - 0x8000000000000000)))
  t195 = (v11367 + v11359)
  t196 = (v11369 + v11405)
  t197 = (v10766 + v11425)
  t198 = -(v11425)
  t199 = (v11415 - v11425)
  t200 = (v11453 | v9905)
  t201 = (v11462 * v11455)
  t202 = (v11429 + v11464)
  t203 = (v11445 - v11464)
  t204 = (v11437 - v11464)
  t205 = (v11470 + v11496)
  t206 = (v11486 - v11496)
  t207 = (v11552 * v11554)
  t208 = (v11560 | v11468)
  t209 = (v11589 * v11554)
  t210 = (v11602 * v11600)
  t211 = (v11604 + v11556)
  t212 = (v11596 * v11550)
  t213 = (v11620 * v11554)
  t214 = (v11554 * v11600)
  t215 = (v11622 + v7278)
  t216 = (v11630 + v11616)
  t217 = (v11626 + v11616)
  t218 = (v11608 + v11654)
  t219 = (v11646 - v11654)
  t220 = (v11724 * v11468)
  t221 = (v11732 + v11763)
  t222 = -(v11889)
  t223 = (v11889 + v12114)
  t224 = (v12114 + v11732)
  t225 = -(v12126)
  t226 = concat(extract<63:8>(v12118), ((v10023 == 0) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v11530), ((v9947 == 0) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v12118), (((v10023 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0)))
  t229 = concat(0x0, ((v10123 == 0) ? 0x1 : 0x0))
  t230 = concat(0x0, (((v10123 == 0) ? 0x1 : 0x0) | (((v10023 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))))
  t231 = concat(0x0, ((((v10123 == 0) ? 0x1 : 0x0) | (((v10023 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))) & 0xea))
  t232 = zext<?>(v12245)
  t233 = (v12246 | v12235)
  t234 = (v12266 * v12248)
  t235 = (v12293 - v12295)
  t236 = (v12297 * v12248)
  t237 = (v12305 + v12295)
  t238 = concat(extract<63:8>(v12248), 0x1)
  t239 = concat(extract<63:8>(v12248), ((v10123 == 0) ? 0x1 : 0x0))
  t240 = concat(extract<63:8>(v12248), (((v10123 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0)))
  t241 = concat(0x0, ((v10023 == 0) ? 0x1 : 0x0))
  t242 = concat(0x0, (((v10023 == 0) ? 0x1 : 0x0) | (((v10123 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))))
  t243 = concat(0x0, ((((v10023 == 0) ? 0x1 : 0x0) | (((v10123 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))) & 0xea))
  t244 = concat(0x0, (0x1 | ((((v10023 == 0) ? 0x1 : 0x0) | (((v10123 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))) & 0xea)))
  t245 = zext<?>(v12426)
  t246 = (v12436 * v12429)
  t247 = (v12429 * v12334)
  t248 = (v12442 + v12330)
  t249 = (v12438 + zext<?>(v12448))
  t250 = (v12649 - v12651)
  t251 = (v12653 * v12661)
  t252 = (v12663 + v12651)
  t253 = -(v12686)
  t254 = (v12690 * v12604)
  t255 = (v12704 - v12698)
  t256 = (v12698 + v12686)
  t257 = (v12728 + v12720)
  t258 = -(v12753)
  t259 = (v12769 - v12753)
  t260 = (v12771 - v12765)
  t261 = (v12779 * v12604)
  t262 = (v12787 + v12765)
  t263 = (v12753 + v12791)
  t264 = -(v12791)
  t265 = (v12815 + v12799)
  t266 = (v12838 - v12840)
  t267 = (v12842 * v12661)
  t268 = (v12850 + v12840)
  t269 = -(v12903)
  t270 = (v12686 + v12931)
  t271 = (v12921 + v12947)
  t272 = -(v12947)
  t273 = (v12969 - v12947)
  t274 = (v12985 * v12604)
  t275 = (v12951 + v12987)
  t276 = (v12977 - v12987)
  t277 = (v12959 - v12987)
  t278 = (v12991 + v13017)
  t279 = (v13007 - v13017)
  t280 = (v13110 * v12604)
  t281 = (v13118 + v13098)
  t282 = (v13138 + v13130)
  t283 = -(v13122)
  t284 = (v13192 * v12604)
  t285 = (v13204 + v13200)
  t286 = (v13237 + v10220)
  t287 = (v13259 - v13255)
  t288 = (v13275 + v13267)
  t289 = (v13277 * v10191)
  t290 = (v13311 + v13285)
  t291 = (v13384 * v12604)
  t292 = (v13374 - v13392)
  t293 = (v13404 + v13396)
  t294 = (v13396 - v13414)
  t295 = (v13438 + v13392)
  t296 = (v13446 + v13414)
  t297 = (v13462 + v10727)
  t298 = (v13478 + v13470)
  t299 = zext<?>(v13542)
  t300 = (v13655 * v13653)
  t301 = (v13661 >> 0x20)
  t302 = (v13670 >> 0x3c)
  t303 = (v13663 >> (zext<64>(extract<7:0>(v13672)) & 0x3f))
  t304 = (v13679 ^ v13657)
  t305 = (v13688 * v13653)
  t306 = (v13695 ^ v13649)
  t307 = (v13651 << 0x30)
  t308 = (v13720 * v13699)
  t309 = -(v13722)
  t310 = (v13738 * v13699)
  t311 = (v13744 ^ v13649)
  t312 = (v13746 ^ v13740)
  t313 = (v13760 * v13699)
  t314 = (v13766 - v13762)
  t315 = extract<63:56>(v2048)
  t316 = extract<55:48>(v2048)
  t317 = extract<47:40>(v2048)
  t318 = extract<39:32>(v2048)
  t319 = extract<31:24>(v2048)
  t320 = extract<23:16>(v2048)
  t321 = extract<15:8>(v2048)
  t322 = extract<63:56>(v2050)
  t323 = extract<55:48>(v2050)
  t324 = extract<47:40>(v2050)
  t325 = extract<39:32>(v2050)
  t326 = extract<31:24>(v2050)
  t327 = extract<23:16>(v2050)
  t328 = extract<15:8>(v2050)
  t329 = extract<63:56>(v2054)
  t330 = extract<55:48>(v2054)
  t331 = extract<47:40>(v2054)
  t332 = extract<39:32>(v2054)
  t333 = extract<31:24>(v2054)
  t334 = extract<23:16>(v2054)
  t335 = extract<15:8>(v2054)
  t336 = extract<63:56>(v2058)
  t337 = extract<55:48>(v2058)
  t338 = extract<47:40>(v2058)
  t339 = extract<39:32>(v2058)
  t340 = extract<31:24>(v2058)
  t341 = extract<23:16>(v2058)
  t342 = extract<15:8>(v2058)
  t343 = extract<63:56>(v2056)
  t344 = extract<55:48>(v2056)
  t345 = extract<47:40>(v2056)
  t346 = extract<39:32>(v2056)
  t347 = extract<31:24>(v2056)
  t348 = extract<23:16>(v2056)
  t349 = extract<15:8>(v2056)
  t350 = extract<63:56>(v2051)
  t351 = extract<55:48>(v2051)
  t352 = extract<47:40>(v2051)
  t353 = extract<39:32>(v2051)
  t354 = extract<31:24>(v2051)
  t355 = extract<23:16>(v2051)
  t356 = extract<15:8>(v2051)
  t357 = extract<63:56>(v2053)
  t358 = extract<55:48>(v2053)
  t359 = extract<47:40>(v2053)
  t360 = extract<39:32>(v2053)
  t361 = extract<31:24>(v2053)
  t362 = extract<23:16>(v2053)
  t363 = extract<15:8>(v2053)
  t364 = extract<63:56>(v2055)
  t365 = extract<55:48>(v2055)
  t366 = extract<47:40>(v2055)
  t367 = extract<39:32>(v2055)
  t368 = extract<31:24>(v2055)
  t369 = extract<23:16>(v2055)
  t370 = extract<15:8>(v2055)
  t371 = extract<63:56>(v2057)
  t372 = extract<55:48>(v2057)
  t373 = extract<47:40>(v2057)
  t374 = extract<39:32>(v2057)
  t375 = extract<31:24>(v2057)
  t376 = extract<23:16>(v2057)
  t377 = extract<15:8>(v2057)
  t378 = extract<63:56>(v2403)
  t379 = extract<55:48>(v2403)
  t380 = extract<47:40>(v2403)
  t381 = extract<39:32>(v2403)
  t382 = extract<31:24>(v2403)
  t383 = extract<23:16>(v2403)
  t384 = extract<15:8>(v2403)
  t385 = extract<63:56>(v2059)
  t386 = extract<55:48>(v2059)
  t387 = extract<47:40>(v2059)
  t388 = extract<39:32>(v2059)
  t389 = extract<31:24>(v2059)
  t390 = extract<23:16>(v2059)
  t391 = extract<15:8>(v2059)
  t392 = extract<63:56>(v2049)
  t393 = extract<55:48>(v2049)
  t394 = extract<47:40>(v2049)
  t395 = extract<39:32>(v2049)
  t396 = extract<31:24>(v2049)
  t397 = extract<23:16>(v2049)
  t398 = extract<15:8>(v2049)
  t399 = extract<31:0>(v5053)
  t400 = extract<31:0>(v5098)
  t401 = extract<31:0>(v5172)
  t402 = extract<31:0>(v5242)
  t403 = extract<31:0>(v5597)
  t404 = extract<63:56>(v5758)
  t405 = extract<55:48>(v5758)
  t406 = extract<47:40>(v5758)
  t407 = extract<39:32>(v5758)
  t408 = extract<31:24>(v5758)
  t409 = extract<23:16>(v5758)
  t410 = extract<15:8>(v5758)
  t411 = extract<63:56>(v6750)
  t412 = extract<55:48>(v6750)
  t413 = extract<47:40>(v6750)
  t414 = extract<39:32>(v6750)
  t415 = extract<31:24>(v6750)
  t416 = extract<23:16>(v6750)
  t417 = extract<15:8>(v6750)
  t418 = extract<63:56>(v7122)
  t419 = extract<55:48>(v7122)
  t420 = extract<47:40>(v7122)
  t421 = extract<39:32>(v7122)
  t422 = extract<31:24>(v7122)
  t423 = extract<23:16>(v7122)
  t424 = extract<15:8>(v7122)
  t425 = extract<63:56>(v7135)
  t426 = extract<55:48>(v7135)
  t427 = extract<47:40>(v7135)
  t428 = extract<39:32>(v7135)
  t429 = extract<31:24>(v7135)
  t430 = extract<23:16>(v7135)
  t431 = extract<15:8>(v7135)
  t432 = extract<63:56>(v7161)
  t433 = extract<55:48>(v7161)
  t434 = extract<47:40>(v7161)
  t435 = extract<39:32>(v7161)
  t436 = extract<31:24>(v7161)
  t437 = extract<23:16>(v7161)
  t438 = extract<15:8>(v7161)
  t439 = extract<63:56>(v7174)
  t440 = extract<55:48>(v7174)
  t441 = extract<47:40>(v7174)
  t442 = extract<39:32>(v7174)
  t443 = extract<31:24>(v7174)
  t444 = extract<23:16>(v7174)
  t445 = extract<15:8>(v7174)
  t446 = extract<63:56>(v7213)
  t447 = extract<55:48>(v7213)
  t448 = extract<47:40>(v7213)
  t449 = extract<39:32>(v7213)
  t450 = extract<31:24>(v7213)
  t451 = extract<23:16>(v7213)
  t452 = extract<15:8>(v7213)
  t453 = extract<63:56>(v7239)
  t454 = extract<55:48>(v7239)
  t455 = extract<47:40>(v7239)
  t456 = extract<39:32>(v7239)
  t457 = extract<31:24>(v7239)
  t458 = extract<23:16>(v7239)
  t459 = extract<15:8>(v7239)
  t460 = extract<63:56>(v7252)
  t461 = extract<55:48>(v7252)
  t462 = extract<47:40>(v7252)
  t463 = extract<39:32>(v7252)
  t464 = extract<31:24>(v7252)
  t465 = extract<23:16>(v7252)
  t466 = extract<15:8>(v7252)
  t467 = extract<63:56>(v7265)
  t468 = extract<55:48>(v7265)
  t469 = extract<47:40>(v7265)
  t470 = extract<39:32>(v7265)
  t471 = extract<31:24>(v7265)
  t472 = extract<23:16>(v7265)
  t473 = extract<15:8>(v7265)
  t474 = extract<63:56>(v7278)
  t475 = extract<55:48>(v7278)
  t476 = extract<47:40>(v7278)
  t477 = extract<39:32>(v7278)
  t478 = extract<31:24>(v7278)
  t479 = extract<23:16>(v7278)
  t480 = extract<15:8>(v7278)
  t481 = extract<63:56>(v7291)
  t482 = extract<55:48>(v7291)
  t483 = extract<47:40>(v7291)
  t484 = extract<39:32>(v7291)
  t485 = extract<31:24>(v7291)
  t486 = extract<23:16>(v7291)
  t487 = extract<15:8>(v7291)
  t488 = extract<31:0>(v9770)
  t489 = extract<31:0>(v9841)
  t490 = ((v9947 == 0) ? 0x1 : 0x0)
  t491 = extract<31:0>(v9970)
  t492 = ((v10023 == 0) ? 0x1 : 0x0)
  t493 = extract<31:0>(v10055)
  t494 = (v10101 - v10108)
  t495 = ((v10123 == 0) ? 0x1 : 0x0)
  t496 = extract<31:0>(v10158)
  t497 = (((v10034 == 1) ? 0x1 : 0x0) & 0x1)
  t498 = zext<?>(v10186)
  t499 = (extract<31:0>(v10135) & v10187)
  t500 = extract<63:56>(v10191)
  t501 = extract<55:48>(v10191)
  t502 = extract<47:40>(v10191)
  t503 = extract<39:32>(v10191)
  t504 = extract<31:24>(v10190)
  t505 = extract<23:16>(v10190)
  t506 = extract<15:8>(v10190)
  t507 = extract<63:56>(v10220)
  t508 = extract<55:48>(v10220)
  t509 = extract<47:40>(v10220)
  t510 = extract<39:32>(v10220)
  t511 = extract<31:24>(v10220)
  t512 = extract<23:16>(v10220)
  t513 = extract<15:8>(v10220)
  t514 = extract<31:0>(v10296)
  t515 = extract<63:56>(v10727)
  t516 = extract<55:48>(v10727)
  t517 = extract<47:40>(v10727)
  t518 = extract<39:32>(v10727)
  t519 = extract<31:24>(v10727)
  t520 = extract<23:16>(v10727)
  t521 = extract<15:8>(v10727)
  t522 = extract<63:56>(v10776)
  t523 = extract<55:48>(v10776)
  t524 = extract<47:40>(v10776)
  t525 = extract<39:32>(v10776)
  t526 = extract<31:24>(v10776)
  t527 = extract<23:16>(v10776)
  t528 = extract<15:8>(v10776)
  t529 = extract<31:0>(v10817)
  t530 = (v10819 & 0x1fffff)
  t531 = (v10832 & 0x73382)
  t532 = (v10835 + v10835)
  t533 = (0x73382 + extract<31:0>(v10817))
  t534 = (v10852 & 0x1fffff)
  t535 = -(v10843)
  t536 = extract<31:0>((v10817 + v10870))
  t537 = (v10878 + 0x73382)
  t538 = (v10881 & 0x1fffff)
  t539 = extract<31:0>(v10900)
  t540 = (v10907 & 0x1fffff)
  t541 = (extract<31:0>(v10920) & 0x116530)
  t542 = (v10890 - v10861)
  t543 = (v10861 - v10822)
  t544 = ((extract<31:0>(v10900) + 0x8b298) + zext<?>(v10954))
  t545 = (v10960 - v10927)
  t546 = (v10971 - extract<31:0>(v10950))
  t547 = (v10980 & 0x1fffff)
  t548 = extract<31:0>(v11017)
  t549 = (v11024 & 0x1fffff)
  t550 = (extract<31:0>(v11035) & 0x1f4b3a)
  t551 = (v10960 & 0x1fffff)
  t552 = (v11007 - v11050)
  t553 = (v10927 | extract<31:0>(v10950))
  t554 = -(v11075)
  t555 = (v11083 & 0x1fffff)
  t556 = extract<31:0>(v11106)
  t557 = (v11108 & extract<31:0>(v10950))
  t558 = (v11111 | extract<31:0>(v11073))
  t559 = (v11050 - v10910)
  t560 = ((extract<31:0>(v11017) + 0x1fa59d) + zext<?>(v11129))
  t561 = (v11152 - v11042)
  t562 = (v11189 - v11119)
  t563 = (extract<31:0>(v11234) ^ extract<31:0>(v11227))
  t564 = (v11198 & 0x1fffff)
  t565 = (v11152 & 0x1fffff)
  t566 = (v11027 - v11259)
  t567 = (v11119 | v11042)
  t568 = -(v11298)
  t569 = (v11306 & 0x1fffff)
  t570 = (v11251 - v11259)
  t571 = (((((~(v11333) & ~(v11337)) == 1) ? 0x1 : 0x0) | (((v11320 == 1) ? 0x1 : 0x0) & ((((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0) | (((v11104 == 1) ? 0x1 : 0x0) & (((~(v10944) & ~(v10948)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v11269) & ~(v11273)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v11241)))
  t572 = zext<?>(v11355)
  t573 = extract<63:56>(v11468)
  t574 = extract<55:48>(v11468)
  t575 = extract<47:40>(v11468)
  t576 = extract<39:32>(v11468)
  t577 = extract<31:24>(v11468)
  t578 = extract<23:16>(v11468)
  t579 = extract<15:8>(v11468)
  t580 = extract<63:56>(v11678)
  t581 = extract<55:48>(v11678)
  t582 = extract<47:40>(v11678)
  t583 = extract<39:32>(v11678)
  t584 = extract<31:24>(v11678)
  t585 = extract<23:16>(v11678)
  t586 = extract<15:8>(v11678)
  t587 = extract<63:56>(v11967)
  t588 = extract<55:48>(v11967)
  t589 = extract<47:40>(v11967)
  t590 = extract<39:32>(v11967)
  t591 = extract<31:24>(v11967)
  t592 = extract<23:16>(v11967)
  t593 = extract<15:8>(v11967)
  t594 = extract<63:56>(v11530)
  t595 = extract<55:48>(v11530)
  t596 = extract<47:40>(v11530)
  t597 = extract<39:32>(v11530)
  t598 = extract<31:24>(v11530)
  t599 = extract<23:16>(v11530)
  t600 = extract<15:8>(v11530)
  t601 = extract<63:56>(v11991)
  t602 = extract<55:48>(v11991)
  t603 = extract<47:40>(v11991)
  t604 = extract<39:32>(v11991)
  t605 = extract<31:24>(v11991)
  t606 = extract<23:16>(v11991)
  t607 = extract<15:8>(v11991)
  t608 = extract<63:56>(v12148)
  t609 = extract<55:48>(v12148)
  t610 = extract<47:40>(v12148)
  t611 = extract<39:32>(v12148)
  t612 = extract<31:24>(v12148)
  t613 = extract<23:16>(v12148)
  t614 = extract<15:8>(v12148)
  t615 = ((((v10123 == 0) ? 0x1 : 0x0) | (((v10023 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))) & 0xea)
  t616 = zext<?>(v12244)
  t617 = extract<63:56>(v12248)
  t618 = extract<55:48>(v12248)
  t619 = extract<47:40>(v12248)
  t620 = extract<39:32>(v12248)
  t621 = extract<31:24>(v12248)
  t622 = extract<23:16>(v12248)
  t623 = extract<15:8>(v12248)
  t624 = extract<63:56>(v12272)
  t625 = extract<55:48>(v12272)
  t626 = extract<47:40>(v12272)
  t627 = extract<39:32>(v12272)
  t628 = extract<31:24>(v12272)
  t629 = extract<23:16>(v12272)
  t630 = extract<15:8>(v12272)
  t631 = extract<63:56>(v12309)
  t632 = extract<55:48>(v12309)
  t633 = extract<47:40>(v12309)
  t634 = extract<39:32>(v12309)
  t635 = extract<31:24>(v12309)
  t636 = extract<23:16>(v12309)
  t637 = extract<15:8>(v12309)
  t638 = (0x1 | ((((v10023 == 0) ? 0x1 : 0x0) | (((v10123 == 0) ? 0x1 : 0x0) | ((v9947 == 0) ? 0x1 : 0x0))) & 0xea))
  t639 = zext<?>(v12425)
  t640 = extract<63:56>(v12446)
  t641 = extract<55:48>(v12446)
  t642 = extract<47:40>(v12446)
  t643 = extract<39:32>(v12446)
  t644 = extract<31:24>(v12446)
  t645 = extract<23:16>(v12446)
  t646 = extract<15:8>(v12446)
  t647 = extract<63:56>(v12454)
  t648 = extract<55:48>(v12454)
  t649 = extract<47:40>(v12454)
  t650 = extract<39:32>(v12454)
  t651 = extract<31:24>(v12454)
  t652 = extract<23:16>(v12454)
  t653 = extract<15:8>(v12454)
  t654 = extract<63:56>(v12667)
  t655 = extract<55:48>(v12667)
  t656 = extract<47:40>(v12667)
  t657 = extract<39:32>(v12667)
  t658 = extract<31:24>(v12667)
  t659 = extract<23:16>(v12667)
  t660 = extract<15:8>(v12667)
  t661 = extract<63:56>(v12732)
  t662 = extract<55:48>(v12732)
  t663 = extract<47:40>(v12732)
  t664 = extract<39:32>(v12732)
  t665 = extract<31:24>(v12732)
  t666 = extract<23:16>(v12732)
  t667 = extract<15:8>(v12732)
  t668 = extract<63:56>(v12819)
  t669 = extract<55:48>(v12819)
  t670 = extract<47:40>(v12819)
  t671 = extract<39:32>(v12819)
  t672 = extract<31:24>(v12819)
  t673 = extract<23:16>(v12819)
  t674 = extract<15:8>(v12819)
  t675 = extract<63:56>(v12854)
  t676 = extract<55:48>(v12854)
  t677 = extract<47:40>(v12854)
  t678 = extract<39:32>(v12854)
  t679 = extract<31:24>(v12854)
  t680 = extract<23:16>(v12854)
  t681 = extract<15:8>(v12854)
  t682 = extract<63:56>(v13043)
  t683 = extract<55:48>(v13043)
  t684 = extract<47:40>(v13043)
  t685 = extract<39:32>(v13043)
  t686 = extract<31:24>(v13043)
  t687 = extract<23:16>(v13043)
  t688 = extract<15:8>(v13043)
  t689 = extract<63:56>(v13162)
  t690 = extract<55:48>(v13162)
  t691 = extract<47:40>(v13162)
  t692 = extract<39:32>(v13162)
  t693 = extract<31:24>(v13162)
  t694 = extract<23:16>(v13162)
  t695 = extract<15:8>(v13162)
  t696 = extract<63:56>(v13206)
  t697 = extract<55:48>(v13206)
  t698 = extract<47:40>(v13206)
  t699 = extract<39:32>(v13206)
  t700 = extract<31:24>(v13206)
  t701 = extract<23:16>(v13206)
  t702 = extract<15:8>(v13206)
  t703 = extract<63:56>(v13319)
  t704 = extract<55:48>(v13319)
  t705 = extract<47:40>(v13319)
  t706 = extract<39:32>(v13319)
  t707 = extract<31:24>(v13319)
  t708 = extract<23:16>(v13319)
  t709 = extract<15:8>(v13319)
  t710 = concat(v12474, v12475, v12476, v12477, v12478, v12479, v12480, v12481, v12463, v12464, v12465, v12466, v12467, v12468, v12469, v12470)
  t711 = extract<63:56>(v13526)
  t712 = extract<55:48>(v13526)
  t713 = extract<47:40>(v13526)
  t714 = extract<39:32>(v13526)
  t715 = extract<31:24>(v13526)
  t716 = extract<23:16>(v13526)
  t717 = extract<15:8>(v13526)
  t718 = extract<63:56>(v13534)
  t719 = extract<55:48>(v13534)
  t720 = extract<47:40>(v13534)
  t721 = extract<39:32>(v13534)
  t722 = extract<31:24>(v13534)
  t723 = extract<23:16>(v13534)
  t724 = extract<15:8>(v13534)
  t725 = extract<63:56>(v13567)
  t726 = extract<55:48>(v13567)
  t727 = extract<47:40>(v13567)
  t728 = extract<39:32>(v13567)
  t729 = extract<31:24>(v13567)
  t730 = extract<23:16>(v13567)
  t731 = extract<15:8>(v13567)
  t732 = extract<63:56>(v13565)
  t733 = extract<55:48>(v13565)
  t734 = extract<47:40>(v13565)
  t735 = extract<39:32>(v13565)
  t736 = extract<31:24>(v13565)
  t737 = extract<23:16>(v13565)
  t738 = extract<15:8>(v13565)
  t739 = extract<7:0>(v13713)
  t740 = (0x2 * extract<7:0>(v13713))
  t741 = (0x3 * extract<7:0>(v13713))
  t742 = (0x4 * extract<7:0>(v13713))
  t743 = (0x5 * extract<7:0>(v13713))
  t744 = (0x6 * extract<7:0>(v13713))
  t745 = (0x7 * extract<7:0>(v13713))
  t746 = (0x8 * extract<7:0>(v13713))
  t747 = (0x9 * extract<7:0>(v13713))
  t748 = (0xa * extract<7:0>(v13713))
  t749 = (0xb * extract<7:0>(v13713))
  t750 = (0xc * extract<7:0>(v13713))
  t751 = (0xd * extract<7:0>(v13713))
  t752 = (0xe * extract<7:0>(v13713))
  t753 = (0xf * extract<7:0>(v13713))
  t754 = (0x10 * extract<7:0>(v13713))
  t755 = (0x11 * extract<7:0>(v13713))
  t756 = (0x12 * extract<7:0>(v13713))
  t757 = (0x13 * extract<7:0>(v13713))
  t758 = (0x14 * extract<7:0>(v13713))
  t759 = (0x15 * extract<7:0>(v13713))
  t760 = (0x16 * extract<7:0>(v13713))
  t761 = (0x17 * extract<7:0>(v13713))
  t762 = (0x18 * extract<7:0>(v13713))
  t763 = (0x19 * extract<7:0>(v13713))
  t764 = (0x1a * extract<7:0>(v13713))
  t765 = (0x1b * extract<7:0>(v13713))
  t766 = (0x1c * extract<7:0>(v13713))
  t767 = (0x1d * extract<7:0>(v13713))
  t768 = (0x1e * extract<7:0>(v13713))
  t769 = (0x1f * extract<7:0>(v13713))
  t770 = (0x20 * extract<7:0>(v13713))
  t771 = (0x21 * extract<7:0>(v13713))
  t772 = (0x22 * extract<7:0>(v13713))
  t773 = (0x23 * extract<7:0>(v13713))
  t774 = (0x24 * extract<7:0>(v13713))
  t775 = (0x25 * extract<7:0>(v13713))
  t776 = (0x26 * extract<7:0>(v13713))
  t777 = (0x27 * extract<7:0>(v13713))
  t778 = (0x28 * extract<7:0>(v13713))
  t779 = (0x29 * extract<7:0>(v13713))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140137f8a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409b6b11: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1409b6b19: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2757;

    // 0x1409b6b2b: mov rdi, rax
    rdi = v2816;

    // 0x1409b6b2e: mov r11, rax
    r11 = v2816;

    // 0x1409b6b31: xor rdi, rsi
    rdi = v2820;

    // 0x1409b6b38: mov rdx, rdi
    rdx = v2833;

    // 0x1409b6b46: mov r8, rdi
    r8 = v2833;

    // 0x1409b6b60: mov r10, r11
    r10 = v2824;

    // 0x1409b6b63: mov rbx, r11
    rbx = v2824;

    // 0x1409b6b66: xor r10, r9
    r10 = v2890;

    // 0x1409b6b6d: mov rdx, r10
    rdx = v2903;

    // 0x1409b6b74: mov rdi, r10
    rdi = v2903;

    // 0x1409b6ba3: xor r11, r10
    r11 = v2960;

    // 0x1409b6baa: mov rdx, r11
    rdx = v2969;

    // 0x1409b6bb1: mov r9, r11
    r9 = v2969;

    // 0x1409b6bdf: mov r11, rbx
    r11 = v2894;

    // 0x1409b6be2: mov r14, rbx
    r14 = v2894;

    // 0x1409b6bed: xor r11, r10
    r11 = v3030;

    // 0x1409b6bf4: mov rdx, r11
    rdx = v3054;

    // 0x1409b6bfb: mov rbx, r11
    rbx = v3054;

    // 0x1409b6c34: mov r9, r14
    r9 = v3034;

    // 0x1409b6c37: xor r9, r8
    r9 = v3137;

    // 0x1409b6c3e: mov rdx, r9
    rdx = v3148;

    // 0x1409b6c45: mov r10, r9
    r10 = v3148;

    // 0x1409b6c52: mov r13, qword ptr [r12 + 0x198]
    r13 = v2729;

    // 0x1409b6c91: mov rcx, r15
    rcx = v2818;

    // 0x1409b6cb7: mov r10, rax
    r10 = v3285;

    // 0x1409b6cd3: mov r9, r13
    r9 = v3181;

    // 0x1409b6cdd: mov rdx, r9
    rdx = v3318;

    // 0x1409b6cee: mov rax, r9
    rax = v3318;

    // 0x1409b6cfb: sub rdi, rsi
    rdi = v3305;

    // 0x1409b6d13: mov r10, r13
    r10 = v3181;

    // 0x1409b6d1d: mov rdx, r10
    rdx = v3402;

    // 0x1409b6d24: mov r8, r10
    r8 = v3402;

    // 0x1409b6d57: mov r10, r13
    r10 = v3181;

    // 0x1409b6d61: mov rdx, r10
    rdx = v3477;

    // 0x1409b6d68: mov r11, r10
    r11 = v3477;

    // 0x1409b6da1: mov r10, r13
    r10 = v3181;

    // 0x1409b6db0: mov rdx, r10
    rdx = v3572;

    // 0x1409b6db7: mov r11, r10
    r11 = v3572;

    // 0x1409b6df3: mov r15, r9
    r15 = v3633;

    // 0x1409b6dfd: mov rdx, r15
    rdx = v3652;

    // 0x1409b6e04: mov r14, r15
    r14 = v3652;

    // 0x1409b6e27: mov r12, r9
    r12 = v3633;

    // 0x1409b6e31: mov rdx, r12
    rdx = v3718;

    // 0x1409b6e38: mov r10, r12
    r10 = v3718;

    // 0x1409b6e75: mov r15, r9
    r15 = v3633;

    // 0x1409b6e7f: mov rdx, r15
    rdx = v3823;

    // 0x1409b6e86: mov r11, r15
    r11 = v3823;

    // 0x1409b6eae: mov rdx, r9
    rdx = v3883;

    // 0x1409b6eb5: mov r15, r9
    r15 = v3883;

    // 0x1409b6f00: mov r10, rax
    r10 = v3992;

    // 0x1409b6f19: mov rdx, r13
    rdx = v4021;

    // 0x1409b6f20: mov r11, r13
    r11 = v4021;

    // 0x1409b6f3f: add rdi, rsi
    rdi = v3233;

    // 0x1409b6f42: mov rax, r11
    rax = v4065;

    // 0x1409b6f45: sub rax, rdi
    rax = v4091;

    // 0x1409b6f59: mov r14, rcx
    r14 = v4111;

    // 0x1409b6f66: mov r13, qword ptr [rsp + 0x28]
    r13 = v2818;

    // 0x1409b6f71: mov rcx, qword ptr [rsp + 0x18]
    rcx = v2673;

    // 0x1409b6f76: mov r11, qword ptr [rcx + 0x1a0]
    r11 = v2742;

    // 0x1409b6f87: mov r10, r11
    r10 = v4133;

    // 0x1409b6f91: mov rsi, r10
    rsi = v4146;

    // 0x1409b6fa1: mov r8, r10
    r8 = v4146;

    // 0x1409b6fae: add r14, rdi
    r14 = v4083;

    // 0x1409b6fb1: mov r15, r14
    r15 = v4196;

    // 0x1409b6fc5: mov r9, r11
    r9 = v4133;

    // 0x1409b6fcf: mov rsi, r9
    rsi = v4228;

    // 0x1409b6fd6: mov r10, r9
    r10 = v4228;

    // 0x1409b7004: mov r10, r11
    r10 = v4133;

    // 0x1409b700e: mov rsi, r10
    rsi = v4299;

    // 0x1409b7015: mov r14, r10
    r14 = v4299;

    // 0x1409b7049: sub r9, r15
    r9 = v4368;

    // 0x1409b704c: mov r12, r15
    r12 = v4204;

    // 0x1409b705c: mov r15, r9
    r15 = v4393;

    // 0x1409b7070: mov r10, r11
    r10 = v4133;

    // 0x1409b707a: mov rsi, r10
    rsi = v4419;

    // 0x1409b7081: mov r14, r10
    r14 = v4419;

    // 0x1409b70b6: mov r9, rcx
    r9 = v4493;

    // 0x1409b70c8: mov rdi, r11
    rdi = v4133;

    // 0x1409b70d2: mov rsi, rdi
    rsi = v4524;

    // 0x1409b70d9: mov r10, rdi
    r10 = v4524;

    // 0x1409b70f5: mov rax, r10
    rax = v4568;

    // 0x1409b70f8: sub rax, r12
    rax = v4586;

    // 0x1409b70fb: mov rbp, r12
    rbp = v4378;

    // 0x1409b7103: sub rax, r15
    rax = v4588;

    // 0x1409b7153: mov r9, r11
    r9 = v4133;

    // 0x1409b715d: mov rsi, r9
    rsi = v4694;

    // 0x1409b7167: mov r8, r13
    r8 = v4119;

    // 0x1409b7170: mov rdi, r9
    rdi = v4694;

    // 0x1409b717d: xor rdi, r9
    rdi = v4694;

    // 0x1409b718e: mov r9, r11
    r9 = v4133;

    // 0x1409b7198: mov rsi, r9
    rsi = v4768;

    // 0x1409b719f: mov r10, r9
    r10 = v4768;

    // 0x1409b71ac: xor r10, r9
    r10 = v4768;

    // 0x1409b71cd: mov r9, r11
    r9 = v4133;

    // 0x1409b71d7: mov rsi, r9
    rsi = v4839;

    // 0x1409b71de: mov r14, r9
    r14 = v4839;

    // 0x1409b71eb: xor r14, r9
    r14 = v4839;

    // 0x1409b720c: mov r9, r11
    r9 = v4133;

    // 0x1409b7216: mov rsi, r9
    rsi = v4910;

    // 0x1409b721d: mov r14, r9
    r14 = v4910;

    // 0x1409b722d: xor r14, r9
    r14 = v4910;

    // 0x1409b724e: add r12, rbp
    r12 = v4596;

    // 0x1409b725b: sub r15, r12
    r15 = v4996;

    // 0x1409b7271: mov rax, qword ptr [rsp + 0x18]
    rax = v2673;

    // 0x1409b7276: mov r13, qword ptr [rax + 0x158]
    r13 = v2059;

    // 0x1409b7287: mov rsi, r13
    rsi = v5034;

    // 0x1409b728a: xor rsi, rdi
    rsi = t1;

    // 0x1409b728d: imul rsi, rdi
    rsi = t2;

    // 0x1409b7291: mov r9, rsi
    r9 = v5047;

    // 0x1409b7294: shr r9, 0x3c
    r9 = t3;

    // 0x1409b7298: mov rax, rsi
    rax = v5047;

    // 0x1409b729d: shr rax, cl
    rax = t4;

    // 0x1409b72a0: mov ecx, r9d
    rcx = t5;

    // 0x1409b72a3: shr rax, cl
    rax = t6;

    // 0x1409b72b0: mov r14, r13
    r14 = v5034;

    // 0x1409b72b3: xor r14, rbp
    r14 = t7;

    // 0x1409b72b6: imul r14, rbp
    r14 = t8;

    // 0x1409b72ba: mov rbx, r14
    rbx = v5092;

    // 0x1409b72bd: shr rbx, 0x3c
    rbx = t9;

    // 0x1409b72c1: mov r9, r14
    r9 = v5092;

    // 0x1409b72c6: shr r9, cl
    r9 = t10;

    // 0x1409b72c9: mov ecx, ebx
    rcx = t11;

    // 0x1409b72cb: shr r9, cl
    r9 = t12;

    // 0x1409b72ce: xor rax, rsi
    rax = t13;

    // 0x1409b72d1: imul rax, rdi
    rax = t14;

    // 0x1409b72d5: xor r9, r14
    r9 = t15;

    // 0x1409b72d8: imul r9, rbp
    r9 = t16;

    // 0x1409b72dc: xor r9, rax
    r9 = t17;

    // 0x1409b72e9: mov r14, r13
    r14 = v5034;

    // 0x1409b72ec: xor r14, rbx
    r14 = t18;

    // 0x1409b72ef: imul r14, rbx
    r14 = t19;

    // 0x1409b72f3: mov rsi, r14
    rsi = v5166;

    // 0x1409b72f6: shr rsi, 0x3c
    rsi = t20;

    // 0x1409b72fa: mov rdi, r14
    rdi = v5166;

    // 0x1409b72ff: shr rdi, cl
    rdi = t21;

    // 0x1409b7302: mov ecx, esi
    rcx = t22;

    // 0x1409b7304: shr rdi, cl
    rdi = t23;

    // 0x1409b7311: xor rbp, r9
    rbp = t24;

    // 0x1409b7314: xor rdi, r14
    rdi = t25;

    // 0x1409b7317: imul rdi, rbx
    rdi = t26;

    // 0x1409b731b: xor rdi, rax
    rdi = t27;

    // 0x1409b7328: xor r13, r9
    r13 = t28;

    // 0x1409b732b: imul r13, r9
    r13 = t29;

    // 0x1409b732f: mov rsi, r13
    rsi = v5236;

    // 0x1409b7332: shr rsi, 0x3c
    rsi = t30;

    // 0x1409b7336: mov rbx, r13
    rbx = v5236;

    // 0x1409b733b: shr rbx, cl
    rbx = t31;

    // 0x1409b733e: mov ecx, esi
    rcx = t32;

    // 0x1409b7340: shr rbx, cl
    rbx = t33;

    // 0x1409b734d: xor rcx, rdi
    rcx = t34;

    // 0x1409b7350: or rcx, rbp
    rcx = t35;

    // 0x1409b7353: xor rbx, r13
    rbx = t36;

    // 0x1409b7356: imul rbx, r9
    rbx = t37;

    // 0x1409b735a: xor rbx, rax
    rbx = t38;

    // 0x1409b7367: xor rax, rbx
    rax = t39;

    // 0x1409b7371: or rax, rcx
    rax = t40;

    // 0x1409b7374: setne sil
    rsi = t41;

    // 0x1409b737e: mov r8, rax
    r8 = v5338;

    // 0x1409b738b: mov rdi, r11
    rdi = v4133;

    // 0x1409b7395: mov rsi, rdi
    rsi = v5358;

    // 0x1409b739c: mov rbp, rdi
    rbp = v5358;

    // 0x1409b73a9: xor rbp, rdi
    rbp = v5358;

    // 0x1409b73b3: mov rax, rbp
    rax = v5402;

    // 0x1409b73b6: sub rax, qword ptr [rsp + 0x58]
    rax = v5409;

    // 0x1409b73bb: sub rax, qword ptr [rsp + 0x20]
    rax = v5411;

    // 0x1409b73c0: sub rax, qword ptr [rsp + 8]
    rax = v5419;

    // 0x1409b73c5: sub rax, r15
    rax = v5427;

    // 0x1409b73d5: mov rsi, qword ptr [rsp + 0x18]
    rsi = v2673;

    // 0x1409b73da: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1409b73e2: add r12, rax
    r12 = v5455;

    // 0x1409b73e5: add r12, r15
    r12 = v5468;

    // 0x1409b73f5: mov rdi, r8
    rdi = v5345;

    // 0x1409b7401: add rax, rcx
    rax = v5486;

    // 0x1409b7409: mov rax, qword ptr [rsp + 0x28]
    rax = v2818;

    // 0x1409b7416: mov r14, qword ptr [rsi + 8]
    r14 = v2048;

    // 0x1409b741a: mov r13, qword ptr [rsp + 0x60]
    r13 = v3181;

    // 0x1409b741f: sub r14, r13
    r14 = t42;

    // 0x1409b742a: or r8, rdi
    r8 = v5557;

    // 0x1409b7437: mov r9, r13
    r9 = v5545;

    // 0x1409b7441: mov rsi, r9
    rsi = v5582;

    // 0x1409b7448: mov r10, r9
    r10 = v5582;

    // 0x1409b744b: mov bl, byte ptr [rsp + 3]
    rbx = t43;

    // 0x1409b744f: mov ecx, ebx
    rcx = t44;

    // 0x1409b7459: imul r8, r14
    r8 = v5547;

    // 0x1409b7467: mov r15, r13
    r15 = v5545;

    // 0x1409b7471: mov rsi, r15
    rsi = v5633;

    // 0x1409b7478: mov r12, r15
    r12 = v5633;

    // 0x1409b747b: mov ecx, ebx
    rcx = t45;

    // 0x1409b74ad: add rax, qword ptr [rsp + 0x88]
    rax = v5705;

    // 0x1409b74b5: mov rcx, qword ptr [rsp + 0x38]
    rcx = v5006;

    // 0x1409b74be: mov rdi, qword ptr [rsp + 0x40]
    rdi = v4380;

    // 0x1409b74d9: add r8, r13
    r8 = t46;

    // 0x1409b750e: mov rdi, qword ptr [rsp + 0x78]
    rdi = v3799;

    // 0x1409b7516: or rdi, rcx
    rdi = v5788;

    // 0x1409b7519: mov r15, qword ptr [rsp + 0x30]
    r15 = v4493;

    // 0x1409b751e: or rdi, r15
    rdi = v5821;

    // 0x1409b7521: imul rdi, rax
    rdi = v5778;

    // 0x1409b752f: mov r12, r11
    r12 = v4133;

    // 0x1409b7539: mov rax, r12
    rax = v5852;

    // 0x1409b7540: mov r9, r12
    r9 = v5852;

    // 0x1409b754d: xor r9, r12
    r9 = v5852;

    // 0x1409b7565: mov rax, r11
    rax = v5905;

    // 0x1409b756c: mov r12, r11
    r12 = v5905;

    // 0x1409b7579: xor r12, r11
    r12 = v5905;

    // 0x1409b75bd: add r10, rcx
    r10 = v6013;

    // 0x1409b75cf: mov rbx, qword ptr [rsp + 0x18]
    rbx = v2673;

    // 0x1409b75d4: mov rdx, qword ptr [rbx + 0x120]
    rdx = v2057;

    // 0x1409b75db: mov rdi, qword ptr [rsp + 8]
    rdi = v5455;

    // 0x1409b75e0: sub rdx, rdi
    rdx = t47;

    // 0x1409b75e3: add rdx, rax
    rdx = t48;

    // 0x1409b75f0: add rcx, rdx
    rcx = t49;

    // 0x1409b75f9: mov rax, qword ptr [rsp + 0x80]
    rax = v4065;

    // 0x1409b7601: sub rax, rcx
    rax = v6070;

    // 0x1409b761a: mov r14, rdi
    r14 = v6090;

    // 0x1409b761d: sub r14, rcx
    r14 = v6102;

    // 0x1409b7620: sub r14, r11
    r14 = v6104;

    // 0x1409b7639: mov rdx, r13
    rdx = v5545;

    // 0x1409b7649: mov r12, r13
    r12 = v5545;

    // 0x1409b766e: mov r12, rbx
    r12 = v6034;

    // 0x1409b7671: mov rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x1409b7678: mov rbx, qword ptr [rsp + 0x20]
    rbx = v5511;

    // 0x1409b76ac: sub r8, rsi
    r8 = v6299;

    // 0x1409b76bc: add rsi, r11
    rsi = v6098;

    // 0x1409b76bf: sub rbp, rsi
    rbp = v5402;

    // 0x1409b76c2: sub rbp, rcx
    rbp = v6333;

    // 0x1409b76c5: mov r11, qword ptr [rsp + 0x38]
    r11 = v5006;

    // 0x1409b76ce: sub rbp, r9
    rbp = v6341;

    // 0x1409b76de: mov r10, qword ptr [rsp + 8]
    r10 = v5455;

    // 0x1409b76e3: add rcx, r10
    rcx = v6373;

    // 0x1409b76e6: add rcx, rsi
    rcx = v6375;

    // 0x1409b76e9: add rcx, r9
    rcx = v6383;

    // 0x1409b76f9: mov r14, qword ptr [rsp + 0x10]
    r14 = v5345;

    // 0x1409b7702: add rsi, r8
    rsi = v6401;

    // 0x1409b771d: mov r9, qword ptr [rsp + 0x30]
    r9 = v4493;

    // 0x1409b772d: sub rdx, rcx
    rdx = v6458;

    // 0x1409b7730: add rcx, r10
    rcx = v6373;

    // 0x1409b7747: add rsi, rdx
    rsi = v6486;

    // 0x1409b7776: mov rsi, qword ptr [rsp + 0x90]
    rsi = v3215;

    // 0x1409b779a: add rsi, rdx
    rsi = v6560;

    // 0x1409b77a3: sub rdx, rsi
    rdx = v6556;

    // 0x1409b77a6: mov rdi, qword ptr [rsp + 0x48]
    rdi = v3992;

    // 0x1409b77af: sub rdx, rdi
    rdx = v6574;

    // 0x1409b77b2: mov r10, rdi
    r10 = v6584;

    // 0x1409b77bf: add rdi, rdx
    rdi = v6598;

    // 0x1409b77c8: sub rdx, rdi
    rdx = v6588;

    // 0x1409b77d5: add r8, rdx
    r8 = v6620;

    // 0x1409b77dc: sub rdx, r8
    rdx = v6612;

    // 0x1409b77e9: add r9, rdx
    r9 = v6642;

    // 0x1409b77f0: sub rdx, r9
    rdx = v6634;

    // 0x1409b77f7: add rcx, rax
    rcx = v6228;

    // 0x1409b77fa: add rcx, rsi
    rcx = v6668;

    // 0x1409b77fd: add rcx, r10
    rcx = v6676;

    // 0x1409b7800: add rcx, rdi
    rcx = v6684;

    // 0x1409b7803: add rcx, r8
    rcx = v6692;

    // 0x1409b7806: add rcx, r9
    rcx = v6700;

    // 0x1409b7809: add rcx, rdx
    rcx = v6708;

    // 0x1409b7823: pop rbp
    rbp = v2057;

    // 0x1412156b5: mov rbp, rsp
    rbp = v6755;

    // 0x1412156bf: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1412156c7: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1412156cf: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6415;

    // 0x1412156f4: mov rdi, r13
    rdi = v6777;

    // 0x14121571b: imul rdi, rdx
    rdi = v6855;

    // 0x141215744: mov r8, rdx
    r8 = v6900;

    // 0x141215754: mov rcx, rax
    rcx = v6779;

    // 0x141215757: sub rcx, r11
    rcx = t50;

    // 0x14121575a: add r9, rcx
    r9 = t51;

    // 0x14121575d: sub r9, rdi
    r9 = t52;

    // 0x14121576a: add rdx, r9
    rdx = t53;

    // 0x14121576d: imul rdx, r8
    rdx = v6941;

    // 0x141215771: mov r14, r8
    r14 = v6902;

    // 0x141215774: add rdx, rdi
    rdx = t54;

    // 0x141215781: mov r8, rsi
    r8 = v6781;

    // 0x14121579f: mov r15, r9
    r15 = v6996;

    // 0x1412157bc: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1412157eb: imul r10, r14
    r10 = v7049;

    // 0x1412157f2: lea rdi, [rdx + rbp]
    rdi = t55;

    // 0x1412157f6: add rdi, -0x90
    rdi = t56;

    // 0x1412157fd: neg rdx
    rdx = t57;

    // 0x141215800: imul rdx, r15
    rdx = v7097;

    // 0x141215804: mov rsi, qword ptr [r12]
    rsi = v6230;

    // 0x14121580f: mov rsi, qword ptr [r12 + 8]
    rsi = v5758;

    // 0x141215818: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14121582d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141215839: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141215863: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141215872: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6017;

    // 0x141215881: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141215890: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14121589f: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1412158ae: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1412158bd: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1412158dd: add rdx, rax
    rdx = t58;

    // 0x1412158e0: mov rax, r11
    rax = v6813;

    // 0x1412158e3: sub rax, rdx
    rax = t59;

    // 0x1412158f0: add rdi, rax
    rdi = t60;

    // 0x1412158ff: imul rdi, rax
    rdi = v7344;

    // 0x141215903: add rdi, rdx
    rdi = t61;

    // 0x141215922: mov rdx, r11
    rdx = v6813;

    // 0x141215928: mov r9, rdx
    r9 = v7401;

    // 0x14121593b: imul r10, rax
    r10 = v7421;

    // 0x14121594f: mov rsi, qword ptr [r9 + rdi]
    rsi = v7079;

    // 0x141215967: mov r9, rdx
    r9 = v7401;

    // 0x14121597a: imul r10, rax
    r10 = v7485;

    // 0x14121598e: mov rsi, qword ptr [r9 + rdi]
    rsi = v7079;

    // 0x1412159a6: mov r9, rdx
    r9 = v7401;

    // 0x1412159b9: imul r10, rax
    r10 = v7549;

    // 0x1412159cd: mov rsi, qword ptr [r9 + rdi]
    rsi = v7079;

    // 0x1412159e5: mov r9, rdx
    r9 = v7401;

    // 0x1412159f8: imul r10, rax
    r10 = v7613;

    // 0x141215a10: mov rsi, qword ptr [r9 + rdi]
    rsi = v7079;

    // 0x141215a38: imul r9, rax
    r9 = v7686;

    // 0x141215a4c: mov rax, qword ptr [rax + rdi]
    rax = v7079;

    // 0x141215a64: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6817;

    // 0x141215a85: add rax, rcx
    rax = t62;

    // 0x141215a88: imul rdx, r14
    rdx = v7750;

    // 0x141215a8c: mov r10, r14
    r10 = v6953;

    // 0x141215a8f: sub rax, rdx
    rax = t63;

    // 0x141215a9c: add rcx, rax
    rcx = t64;

    // 0x141215aa2: imul rcx, r15
    rcx = v7791;

    // 0x141215ae3: mov rcx, r13
    rcx = v7862;

    // 0x141215b04: mov rbx, rsi
    rbx = v7811;

    // 0x141215b07: xor rbx, r11
    rbx = v7901;

    // 0x141215b0e: mov rdx, rbx
    rdx = v7912;

    // 0x141215b20: mov rdi, rbx
    rdi = v7912;

    // 0x141215b42: mov r12, rsi
    r12 = v7811;

    // 0x141215b45: xor r12, r14
    r12 = v7969;

    // 0x141215b4c: mov rdx, r12
    rdx = v7991;

    // 0x141215b53: mov rbx, r12
    rbx = v7991;

    // 0x141215b79: mov rdx, rsi
    rdx = v7811;

    // 0x141215b7c: xor rdx, r12
    rdx = v8046;

    // 0x141215b83: mov r14, rdx
    r14 = v8057;

    // 0x141215b8a: mov r11, rdx
    r11 = v8057;

    // 0x141215bbe: mov rdx, rsi
    rdx = v7811;

    // 0x141215bc1: xor rdx, rbx
    rdx = v8121;

    // 0x141215bc8: mov rax, rdx
    rax = v8132;

    // 0x141215bcf: mov r12, rdx
    r12 = v8132;

    // 0x141215c04: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7832;

    // 0x141215c0c: imul rcx, r10
    rcx = v8208;

    // 0x141215c14: mov r12, qword ptr [rbp - 0x80]
    r12 = v7018;

    // 0x141215c18: mov r9, r12
    r9 = v8236;

    // 0x141215c2b: mov rax, rsi
    rax = v7811;

    // 0x141215c32: mov rdi, rsi
    rdi = v7811;

    // 0x141215cad: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7882;

    // 0x141215cb5: mov rsi, rax
    rsi = v8462;

    // 0x141215cb8: add rcx, rdx
    rcx = v8419;

    // 0x141215ccc: mov r11, qword ptr [rbp - 0x20]
    r11 = v6817;

    // 0x141215d00: imul rdi, r10
    rdi = v8512;

    // 0x141215d07: mov r13, rdi
    r13 = v8555;

    // 0x141215d22: add r15, rdx
    r15 = v8571;

    // 0x141215d40: mov rdx, rcx
    rdx = v8621;

    // 0x141215d64: add r14, rcx
    r14 = v8651;

    // 0x141215d96: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7226;

    // 0x141215d9d: mov rdi, r12
    rdi = v8722;

    // 0x141215da0: xor rdi, r10
    rdi = v8720;

    // 0x141215da7: mov rsi, rdi
    rsi = v8733;

    // 0x141215db7: mov rax, rdi
    rax = v8733;

    // 0x141215dbc: shr rax, cl
    rax = v8763;

    // 0x141215dd1: mov r8, r12
    r8 = v8722;

    // 0x141215dd4: xor r8, rdi
    r8 = v8790;

    // 0x141215ddb: mov rsi, r8
    rsi = v8801;

    // 0x141215de2: mov r9, r8
    r9 = v8801;

    // 0x141215de7: shr r9, cl
    r9 = v8814;

    // 0x141215dfd: mov r11, r12
    r11 = v8722;

    // 0x141215e00: xor r11, r10
    r11 = v8838;

    // 0x141215e07: mov rsi, r11
    rsi = v8849;

    // 0x141215e0e: mov rbx, r11
    rbx = v8849;

    // 0x141215e13: shr rbx, cl
    rbx = v8862;

    // 0x141215e29: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6998;

    // 0x141215e2d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8472;

    // 0x141215e31: imul rsi, rcx
    rsi = v8906;

    // 0x141215e4a: imul r15, rcx
    r15 = v8594;

    // 0x141215e55: imul r14, rcx
    r14 = v8663;

    // 0x141215e9a: mov r10, r12
    r10 = v8722;

    // 0x141215e9d: xor r10, rdi
    r10 = v9038;

    // 0x141215ea4: mov rsi, r10
    rsi = v9049;

    // 0x141215eab: mov r11, r10
    r11 = v9049;

    // 0x141215eb0: shr r11, cl
    r11 = v9062;

    // 0x141215eef: mov r10, r12
    r10 = v8722;

    // 0x141215ef2: xor r10, r8
    r10 = v9145;

    // 0x141215ef9: mov rsi, r10
    rsi = v9156;

    // 0x141215f00: mov r11, r10
    r11 = v9156;

    // 0x141215f05: shr r11, cl
    r11 = v9169;

    // 0x141215f35: mov rax, rcx
    rax = v9244;

    // 0x141215f42: mov r11, r12
    r11 = v8722;

    // 0x141215f45: xor r11, r10
    r11 = v9248;

    // 0x141215f4c: mov rsi, r11
    rsi = v9259;

    // 0x141215f53: mov r15, qword ptr [rbp - 0x38]
    r15 = v6965;

    // 0x141215f60: mov r8, r11
    r8 = v9259;

    // 0x141215f6f: mov r9, rax
    r9 = v9311;

    // 0x141215f83: mov rbx, r12
    rbx = v8722;

    // 0x141215f86: xor rbx, rdi
    rbx = v9331;

    // 0x141215f8d: mov rsi, rbx
    rsi = v9342;

    // 0x141215f94: mov rax, rbx
    rax = v9342;

    // 0x141215fa1: xor r8, r11
    r8 = v9259;

    // 0x141215fa8: xor rax, rbx
    rax = v9342;

    // 0x141215fbc: mov r10, r12
    r10 = v8722;

    // 0x141215fbf: xor r10, rdi
    r10 = v9404;

    // 0x141215fc6: mov rsi, r10
    rsi = v9415;

    // 0x141215fcd: mov r11, r10
    r11 = v9415;

    // 0x141215fe7: xor r11, r10
    r11 = v9415;

    // 0x141216002: mov r9, qword ptr [rbp - 0x50]
    r9 = v6800;

    // 0x141216016: sub rdi, r13
    rdi = v9499;

    // 0x141216021: imul rdi, r8
    rdi = v9501;

    // 0x141216038: mov r10, r12
    r10 = v8722;

    // 0x14121603b: xor r10, r8
    r10 = v9542;

    // 0x141216042: mov rsi, r10
    rsi = v9553;

    // 0x141216049: mov r11, r10
    r11 = v9553;

    // 0x141216056: xor r11, r10
    r11 = v9553;

    // 0x14121607b: mov r9, rsi
    r9 = v9620;

    // 0x14121608f: xor r12, r8
    r12 = v9640;

    // 0x141216096: mov rsi, r12
    rsi = v9649;

    // 0x14121609d: mov rbx, r12
    rbx = v9649;

    // 0x1412160aa: xor rbx, r12
    rbx = v9649;

    // 0x1412160bb: add rdi, r13
    rdi = v9522;

    // 0x1412160be: mov rcx, rbx
    rcx = v9693;

    // 0x1412160d5: add rax, rdi
    rax = v9711;

    // 0x1412160e2: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7213;

    // 0x1412160e9: mov r10, rbx
    r10 = v9753;

    // 0x1412160ec: xor r10, rdi
    r10 = t65;

    // 0x1412160ef: imul r10, rdi
    r10 = t66;

    // 0x1412160f3: mov rsi, r10
    rsi = v9764;

    // 0x1412160f6: shr rsi, 0x3c
    rsi = t67;

    // 0x141216103: mov r8, r10
    r8 = v9764;

    // 0x141216108: shr r8, cl
    r8 = t68;

    // 0x14121610b: mov ecx, esi
    rcx = t69;

    // 0x14121610d: shr r8, cl
    r8 = t70;

    // 0x141216110: xor r8, r10
    r8 = t71;

    // 0x14121611d: mov r11, rbx
    r11 = v9753;

    // 0x141216120: mov r12, rbx
    r12 = v9753;

    // 0x141216123: xor r11, r10
    r11 = t72;

    // 0x141216126: imul r11, r10
    r11 = t73;

    // 0x14121612a: mov rsi, r11
    rsi = v9835;

    // 0x14121612d: shr rsi, 0x3c
    rsi = t74;

    // 0x141216131: mov rbx, r11
    rbx = v9835;

    // 0x141216136: shr rbx, cl
    rbx = t75;

    // 0x141216139: mov ecx, esi
    rcx = t76;

    // 0x14121613b: shr rbx, cl
    rbx = t77;

    // 0x14121613e: imul r8, rdi
    r8 = t78;

    // 0x141216142: xor rbx, r11
    rbx = t79;

    // 0x141216145: imul rbx, r10
    rbx = t80;

    // 0x141216149: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7779;

    // 0x141216166: imul rsi, rcx
    rsi = v9897;

    // 0x14121616e: xor r8, rbx
    r8 = t81;

    // 0x14121617b: xor r10, r8
    r10 = t82;

    // 0x14121618c: mov r11, r12
    r11 = v9826;

    // 0x14121618f: xor r11, r8
    r11 = t83;

    // 0x141216192: imul r11, r8
    r11 = t84;

    // 0x141216196: mov rsi, r11
    rsi = v9964;

    // 0x141216199: shr rsi, 0x3c
    rsi = t85;

    // 0x14121619d: mov r15, r11
    r15 = v9964;

    // 0x1412161a2: shr r15, cl
    r15 = t86;

    // 0x1412161a5: mov ecx, esi
    rcx = t87;

    // 0x1412161a7: shr r15, cl
    r15 = t88;

    // 0x1412161aa: xor r15, r11
    r15 = t89;

    // 0x1412161ad: imul r15, r8
    r15 = t90;

    // 0x1412161b1: xor r15, rbx
    r15 = t91;

    // 0x1412161be: xor rcx, r15
    rcx = t92;

    // 0x1412161c5: or rcx, r10
    rcx = t93;

    // 0x1412161c8: sete r8b
    r8 = t94;

    // 0x1412161d6: mov r11, r12
    r11 = v9826;

    // 0x1412161d9: xor r11, r10
    r11 = t95;

    // 0x1412161dc: imul r11, r10
    r11 = t96;

    // 0x1412161e0: mov rsi, r11
    rsi = v10049;

    // 0x1412161e3: shr rsi, 0x3c
    rsi = t97;

    // 0x1412161e7: mov r15, r11
    r15 = v10049;

    // 0x1412161ec: shr r15, cl
    r15 = t98;

    // 0x1412161ef: mov ecx, esi
    rcx = t99;

    // 0x1412161f1: shr r15, cl
    r15 = t100;

    // 0x1412161f4: and r8b, dil
    r8 = t101;

    // 0x1412161f7: xor r15, r11
    r15 = t102;

    // 0x1412161fa: imul r15, r10
    r15 = t103;

    // 0x1412161fe: xor r15, rbx
    r15 = t104;

    // 0x141216218: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8221;

    // 0x141216220: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8908;

    // 0x141216228: sete r13b
    r13 = t105;

    // 0x14121623a: mov r11, r12
    r11 = v9826;

    // 0x14121623d: xor r11, r10
    r11 = t106;

    // 0x141216240: imul r11, r10
    r11 = t107;

    // 0x141216244: mov rsi, r11
    rsi = v10152;

    // 0x141216247: shr rsi, 0x3c
    rsi = t108;

    // 0x14121624b: mov r15, r11
    r15 = v10152;

    // 0x141216250: shr r15, cl
    r15 = t109;

    // 0x141216253: mov ecx, esi
    rcx = t110;

    // 0x141216255: shr r15, cl
    r15 = t111;

    // 0x141216258: movzx ecx, r8b
    rcx = t112;

    // 0x14121625c: and r13d, ecx
    r13 = t113;

    // 0x141216263: xor r15, r11
    r15 = t114;

    // 0x141216266: imul r15, r10
    r15 = t115;

    // 0x14121626a: xor r15, rbx
    r15 = t116;

    // 0x141216274: mov rcx, r15
    rcx = v10220;

    // 0x141216277: sub rcx, rax
    rcx = t117;

    // 0x14121627a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9918;

    // 0x14121627e: sub rcx, rdi
    rcx = t118;

    // 0x14121628b: add r15, rcx
    r15 = t119;

    // 0x141216298: mov rsi, r9
    rsi = v10133;

    // 0x14121629b: mov r10, r9
    r10 = v10133;

    // 0x14121629e: xor r10, r8
    r10 = v10268;

    // 0x1412162a5: mov rdx, r10
    rdx = v10281;

    // 0x1412162ac: mov r14, r10
    r14 = v10281;

    // 0x1412162af: mov r12b, byte ptr [rbp - 0x68]
    r12 = t120;

    // 0x1412162b3: mov ecx, r12d
    rcx = t121;

    // 0x1412162cb: mov r11, r9
    r11 = v10133;

    // 0x1412162ce: xor r11, r10
    r11 = v10324;

    // 0x1412162d5: mov rdx, r11
    rdx = v10335;

    // 0x1412162dc: mov rbx, r11
    rbx = v10335;

    // 0x1412162df: mov ecx, r12d
    rcx = t122;

    // 0x1412162f5: imul r15, r13
    r15 = t123;

    // 0x1412162f9: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6998;

    // 0x141216304: add r13, r15
    r13 = t124;

    // 0x141216311: sub r10, r13
    r10 = t125;

    // 0x14121631b: imul r10, rcx
    r10 = v10409;

    // 0x141216348: mov r11, rsi
    r11 = v10270;

    // 0x14121634b: xor r11, r8
    r11 = v10457;

    // 0x141216352: mov rdx, r11
    rdx = v10479;

    // 0x141216359: mov rbx, r11
    rbx = v10479;

    // 0x14121635c: mov ecx, r12d
    rcx = t126;

    // 0x141216390: xor rsi, rdi
    rsi = v10547;

    // 0x141216397: mov rdx, rsi
    rdx = v10556;

    // 0x14121639e: mov rbx, rsi
    rbx = v10556;

    // 0x1412163a1: mov ecx, r12d
    rcx = t127;

    // 0x1412163d7: add rax, r15
    rax = t128;

    // 0x1412163da: add r13, r10
    r13 = t129;

    // 0x1412163dd: add rax, r10
    rax = t130;

    // 0x1412163ea: add rdx, rax
    rdx = t131;

    // 0x141216402: neg r13
    r13 = t132;

    // 0x141216409: add rdx, r13
    rdx = v10673;

    // 0x141216410: mov rax, qword ptr [rbp - 0xb0]
    rax = v9311;

    // 0x141216417: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7122;

    // 0x14121643b: add r15, rcx
    r15 = v10748;

    // 0x14121643e: mov rax, r13
    rax = v10762;

    // 0x141216441: sub rax, rcx
    rax = t133;

    // 0x14121644b: mov rax, qword ptr [rbp - 0xb8]
    rax = v9620;

    // 0x141216452: or rax, qword ptr [rbp - 0x58]
    rax = v9509;

    // 0x14121645f: mov r8, qword ptr [rbp - 0x78]
    r8 = v7174;

    // 0x141216463: mov edx, r8d
    rdx = t134;

    // 0x141216466: and edx, ecx
    rdx = t135;

    // 0x14121646d: mov eax, r8d
    rax = t136;

    // 0x141216470: and eax, esi
    rax = t137;

    // 0x141216472: add eax, eax
    rax = t138;

    // 0x141216474: add esi, r8d
    rsi = t139;

    // 0x141216477: and esi, ecx
    rsi = t140;

    // 0x141216479: neg eax
    rax = t141;

    // 0x14121647b: lea r9d, [r8 + rax]
    r9 = t142;

    // 0x14121647f: add r9d, 0x73382
    r9 = t143;

    // 0x141216486: and r9d, ecx
    r9 = t144;

    // 0x141216489: mov rax, r8
    rax = v10817;

    // 0x14121648c: shr rax, 0x15
    rax = t145;

    // 0x141216490: mov r11d, eax
    r11 = t146;

    // 0x141216493: and r11d, ecx
    r11 = t147;

    // 0x141216496: mov rcx, r8
    rcx = v10817;

    // 0x141216499: shr rcx, 0x14
    rcx = t148;

    // 0x14121649d: and ecx, 0x116530
    rcx = t149;

    // 0x1412164a9: seta r10b
    r10 = t150;

    // 0x1412164af: adc eax, 0x8b298
    rax = t151;

    // 0x1412164b4: mov edx, eax
    rdx = t151;

    // 0x1412164b6: sub edx, ecx
    rdx = t152;

    // 0x1412164b8: sub edx, r10d
    rdx = t153;

    // 0x1412164bb: mov esi, edx
    rsi = t153;

    // 0x1412164bd: shl rdx, 0x15
    rdx = t154;

    // 0x1412164c1: or r9, rdx
    r9 = t155;

    // 0x1412164c9: and esi, edx
    rsi = t156;

    // 0x1412164cb: mov r14, r8
    r14 = v10817;

    // 0x1412164ce: shr r14, 0x2a
    r14 = t157;

    // 0x1412164d2: mov r12d, r14d
    r12 = t158;

    // 0x1412164d5: and r12d, edx
    r12 = t159;

    // 0x1412164d8: shr r8, 0x29
    r8 = t160;

    // 0x1412164dc: and r8d, 0x1f4b3a
    r8 = t161;

    // 0x1412164e3: and eax, edx
    rax = t162;

    // 0x1412164e9: seta bl
    rbx = t163;

    // 0x1412164ec: or ecx, r10d
    rcx = t164;

    // 0x1412164ef: neg ecx
    rcx = t165;

    // 0x1412164f9: sete dil
    rdi = t166;

    // 0x1412164fd: mov ecx, edi
    rcx = t167;

    // 0x1412164ff: and ecx, r10d
    rcx = t168;

    // 0x141216502: or ecx, ebx
    rcx = t169;

    // 0x141216507: mov rax, qword ptr [rbp - 0xf0]
    rax = v8925;

    // 0x14121650e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8944;

    // 0x14121651d: adc r14d, 0x1fa59d
    r14 = t170;

    // 0x14121652b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8701;

    // 0x14121652f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v8959;

    // 0x141216544: and rax, r9
    rax = t171;

    // 0x141216547: mov r9d, r14d
    r9 = t170;

    // 0x14121654a: sub r9d, r8d
    r9 = t172;

    // 0x14121654d: sub r9d, ecx
    r9 = t173;

    // 0x141216550: mov esi, r9d
    rsi = t173;

    // 0x141216553: shl r9, 0x2a
    r9 = t174;

    // 0x141216557: or rax, r9
    rax = t175;

    // 0x14121655a: mov r11, qword ptr [rbp - 0x78]
    r11 = v7174;

    // 0x14121655e: mov rdx, r11
    rdx = v11223;

    // 0x141216561: shr rdx, 0x3e
    rdx = t176;

    // 0x141216565: shr r11, 0x3f
    r11 = t177;

    // 0x141216569: xor r11d, edx
    r11 = t178;

    // 0x141216571: and esi, edx
    rsi = t179;

    // 0x141216573: and r14d, edx
    r14 = t180;

    // 0x141216579: seta r9b
    r9 = t181;

    // 0x14121657d: xor r9b, r11b
    r9 = t182;

    // 0x141216580: and dil, r10b
    rdi = t183;

    // 0x141216583: or bl, dil
    rbx = t184;

    // 0x141216586: or ecx, r8d
    rcx = t185;

    // 0x141216589: neg ecx
    rcx = t186;

    // 0x141216591: sete cl
    rcx = t187;

    // 0x141216594: and cl, bl
    rcx = t188;

    // 0x141216599: seta dl
    rdx = t189;

    // 0x14121659c: or dl, cl
    rdx = t190;

    // 0x14121659e: xor dl, r9b
    rdx = t191;

    // 0x1412165a1: movzx ecx, dl
    rcx = t192;

    // 0x1412165a4: shl rcx, 0x3f
    rcx = t193;

    // 0x1412165a8: btr rax, 0x3f
    rax = t194;

    // 0x1412165ad: add rax, rcx
    rax = t195;

    // 0x1412165b0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6965;

    // 0x1412165ba: mov r10, qword ptr [rbp - 0x98]
    r10 = v10270;

    // 0x1412165c1: mov rdx, r10
    rdx = v11394;

    // 0x1412165c7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10776;

    // 0x1412165ce: add rax, rcx
    rax = t196;

    // 0x1412165d1: add rdx, rcx
    rdx = v11405;

    // 0x1412165d4: mov r8, qword ptr [rbp - 0x40]
    r8 = v10797;

    // 0x1412165d8: imul rax, r8
    rax = v11407;

    // 0x1412165dc: add r15, rax
    r15 = t197;

    // 0x1412165df: sub r13, rax
    r13 = t198;

    // 0x1412165e2: sub rdx, rax
    rdx = t199;

    // 0x1412165e5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10191;

    // 0x1412165e9: or rcx, qword ptr [rbp - 0x50]
    rcx = t200;

    // 0x1412165ed: mov rax, r13
    rax = v11437;

    // 0x1412165f0: imul rax, rcx
    rax = t201;

    // 0x1412165f4: mov rbx, rcx
    rbx = v11455;

    // 0x1412165f7: add r15, rax
    r15 = t202;

    // 0x1412165fa: sub rdx, rax
    rdx = t203;

    // 0x1412165fd: sub r13, rax
    r13 = t204;

    // 0x141216600: mov r9, qword ptr [rbp - 0x10]
    r9 = v10417;

    // 0x141216604: imul rdx, r9
    rdx = v11478;

    // 0x141216608: add r15, rdx
    r15 = t205;

    // 0x14121660b: sub r13, rdx
    r13 = t206;

    // 0x14121660e: mov r11, qword ptr [rbp - 0x18]
    r11 = v10697;

    // 0x141216616: add r13, r15
    r13 = v11500;

    // 0x141216619: mov r12, r13
    r12 = v11522;

    // 0x14121661c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9116;

    // 0x14121662a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9025;

    // 0x14121663f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7135;

    // 0x141216643: imul rdi, rcx
    rdi = t207;

    // 0x141216652: or rdx, rbx
    rdx = t208;

    // 0x141216655: imul rdx, rcx
    rdx = t209;

    // 0x141216663: mov rax, rdx
    rax = v11596;

    // 0x141216666: imul rax, r8
    rax = t210;

    // 0x14121666a: add rax, rdi
    rax = t211;

    // 0x14121666d: imul rdx, rsi
    rdx = t212;

    // 0x141216675: imul rsi, rcx
    rsi = t213;

    // 0x141216679: imul rcx, r8
    rcx = t214;

    // 0x14121667d: add rsi, qword ptr [rbp - 0xd0]
    rsi = t215;

    // 0x141216684: add rsi, rdx
    rsi = t216;

    // 0x141216687: add rcx, rdx
    rcx = t217;

    // 0x14121668a: imul rsi, r9
    rsi = v11638;

    // 0x14121668e: add rax, rsi
    rax = t218;

    // 0x141216691: sub rcx, rsi
    rcx = t219;

    // 0x141216698: add rcx, rax
    rcx = v11658;

    // 0x14121669f: mov r8, r10
    r8 = v11394;

    // 0x1412166a5: mov r9, qword ptr [rbp - 0x130]
    r9 = v7148;

    // 0x1412166b7: mov r15, qword ptr [rbp - 0x128]
    r15 = v7654;

    // 0x1412166c1: imul r15, rbx
    r15 = t220;

    // 0x1412166d3: mov r8, r9
    r8 = v11701;

    // 0x1412166d6: mov r13, r9
    r13 = v11701;

    // 0x1412166dd: mov r9, r10
    r9 = v11394;

    // 0x1412166e0: mov r11, r10
    r11 = v11394;

    // 0x141216719: or rdx, r10
    rdx = v11875;

    // 0x14121671c: lea rax, [r15 + r13]
    rax = t221;

    // 0x141216724: mov r10, r11
    r10 = v11774;

    // 0x14121674e: mov r14, qword ptr [rbp - 0x120]
    r14 = v6226;

    // 0x141216755: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10727;

    // 0x141216760: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11678;

    // 0x1412167a3: or r9, rdx
    r9 = v12088;

    // 0x1412167a6: mov rdx, r9
    rdx = v12095;

    // 0x1412167a9: sub rdx, rax
    rdx = t222;

    // 0x1412167ac: mov r10, qword ptr [rbp - 0x10]
    r10 = v10417;

    // 0x1412167b0: imul rdx, r10
    rdx = v12104;

    // 0x1412167b4: add rax, rdx
    rax = t223;

    // 0x1412167b7: add rdx, r15
    rdx = t224;

    // 0x1412167ba: neg rdx
    rdx = t225;

    // 0x1412167bd: mov r15, qword ptr [rbp - 0x18]
    r15 = v10697;

    // 0x1412167c5: add rdx, rax
    rdx = v12118;

    // 0x1412167cc: mov al, byte ptr [rbp - 2]
    rax = t226;

    // 0x1412167cf: mov r12b, byte ptr [rbp - 6]
    r12 = t227;

    // 0x1412167d3: or al, r12b
    rax = t228;

    // 0x1412167dd: or dil, byte ptr [rbp - 1]
    rdi = t229;

    // 0x1412167e1: or dil, al
    rdi = t230;

    // 0x1412167e4: mov r8, qword ptr [rbp - 0x148]
    r8 = v7161;

    // 0x1412167eb: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7811;

    // 0x1412167f2: sub r8, rcx
    r8 = v12196;

    // 0x1412167f5: mov rax, qword ptr [rbp - 0x38]
    rax = v6965;

    // 0x141216804: and dil, bl
    rdi = t231;

    // 0x141216807: or r15, r10
    r15 = v12112;

    // 0x14121680a: mov rdx, r10
    rdx = v12112;

    // 0x14121680d: movzx eax, dil
    rax = t232;

    // 0x141216811: or rax, r15
    rax = t233;

    // 0x141216818: mov rdi, r8
    rdi = v12200;

    // 0x14121681b: imul rdi, rax
    rdi = t234;

    // 0x14121681f: add rdi, rcx
    rdi = v12268;

    // 0x141216822: mov rcx, r14
    rcx = v11965;

    // 0x141216829: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7174;

    // 0x14121682d: mov r8, qword ptr [rbp - 0x140]
    r8 = v7579;

    // 0x141216834: sub rdi, r8
    rdi = t235;

    // 0x141216837: imul rdi, rax
    rdi = t236;

    // 0x14121683b: add rdi, r8
    rdi = t237;

    // 0x14121684f: mov r14, qword ptr [rbp - 0x158]
    r14 = v7200;

    // 0x14121685e: mov r13, qword ptr [rbp - 0x160]
    r13 = v7187;

    // 0x141216868: mov al, byte ptr [rbp - 4]
    rax = t238;

    // 0x14121686b: or al, byte ptr [rbp - 3]
    rax = t238;

    // 0x14121686e: or al, byte ptr [rbp - 5]
    rax = t238;

    // 0x141216871: and al, byte ptr [rbp - 0x60]
    rax = t238;

    // 0x14121687f: mov al, byte ptr [rbp - 1]
    rax = t239;

    // 0x141216882: or al, r12b
    rax = t240;

    // 0x141216885: or r11b, byte ptr [rbp - 2]
    r11 = t241;

    // 0x141216889: or r11b, al
    r11 = t242;

    // 0x14121688c: and r11b, bl
    r11 = t243;

    // 0x141216891: or bl, r11b
    rbx = t244;

    // 0x141216894: movzx r11d, bl
    r11 = t245;

    // 0x141216898: or r10, r11
    r10 = v12427;

    // 0x14121689b: mov r11, r13
    r11 = v12346;

    // 0x14121689e: imul r11, r10
    r11 = t246;

    // 0x1412168a2: imul r10, r14
    r10 = t247;

    // 0x1412168a6: add r10, rdi
    r10 = t248;

    // 0x1412168a9: adc r11, r8
    r11 = t249;

    // 0x1412168ba: mov r12, rcx
    r12 = v12280;

    // 0x1412168c1: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7213;

    // 0x1412168c8: sub rdi, r9
    rdi = v12493;

    // 0x1412168d2: or rsi, qword ptr [rbp - 0x18]
    rsi = v10697;

    // 0x1412168da: add rsi, r9
    rsi = v12095;

    // 0x1412168f2: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7226;

    // 0x1412168fd: mov rax, qword ptr [rbp - 0x20]
    rax = v11560;

    // 0x14121690f: mov r9, rax
    r9 = v12554;

    // 0x141216916: add r9, r8
    r9 = v12548;

    // 0x14121692b: add rdi, rax
    rdi = v12574;

    // 0x141216932: add rsi, rax
    rsi = v12574;

    // 0x141216935: mov r14, qword ptr [rbp - 0x70]
    r14 = v11468;

    // 0x14121693d: add r9, rdi
    r9 = v12606;

    // 0x141216940: sub rsi, rdi
    rsi = v12596;

    // 0x141216947: add rsi, r9
    rsi = v12610;

    // 0x141216951: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7239;

    // 0x141216958: mov rdi, qword ptr [rbp - 0x150]
    rdi = v7716;

    // 0x14121695f: sub rsi, rdi
    rsi = t250;

    // 0x141216962: mov rax, qword ptr [rbp - 0x30]
    rax = v12248;

    // 0x141216966: imul rsi, rax
    rsi = t251;

    // 0x14121696a: add rsi, rdi
    rsi = t252;

    // 0x141216974: mov r10, qword ptr [rbp - 0x180]
    r10 = v7252;

    // 0x14121697b: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10270;

    // 0x141216982: sub rdi, r10
    rdi = t253;

    // 0x141216985: imul rdi, r14
    rdi = t254;

    // 0x141216989: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7811;

    // 0x141216990: sub rsi, r10
    rsi = t253;

    // 0x141216993: sub rsi, rdi
    rsi = t255;

    // 0x141216996: add rdi, r10
    rdi = t256;

    // 0x141216999: imul rsi, r15
    rsi = v12712;

    // 0x14121699d: add rsi, rdi
    rsi = t257;

    // 0x1412169aa: mov rdi, qword ptr [rbp - 0x188]
    rdi = v7265;

    // 0x1412169b1: sub rsi, rdi
    rsi = t258;

    // 0x1412169b4: mov r13, qword ptr [rbp - 0x40]
    r13 = v10797;

    // 0x1412169b8: imul rsi, r13
    rsi = v12755;

    // 0x1412169bc: mov r8, qword ptr [rbp - 0x168]
    r8 = v7451;

    // 0x1412169c3: sub r8, rdi
    r8 = t259;

    // 0x1412169c6: sub r8, rsi
    r8 = t260;

    // 0x1412169c9: imul r8, r14
    r8 = t261;

    // 0x1412169cd: add r8, rsi
    r8 = t262;

    // 0x1412169d0: add rdi, r8
    rdi = t263;

    // 0x1412169d3: neg r8
    r8 = t264;

    // 0x1412169d6: imul r8, r15
    r8 = v12807;

    // 0x1412169da: add r8, rdi
    r8 = t265;

    // 0x1412169e4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7278;

    // 0x1412169eb: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7515;

    // 0x1412169f2: sub rdx, rsi
    rdx = t266;

    // 0x1412169f5: imul rdx, rax
    rdx = t267;

    // 0x1412169f9: add rdx, rsi
    rdx = t268;

    // 0x141216a0d: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7109;

    // 0x141216a17: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9311;

    // 0x141216a3e: mov rbx, qword ptr [rbp - 0x190]
    rbx = v7291;

    // 0x141216a65: add rdi, rbx
    rdi = v12903;

    // 0x141216a68: mov rsi, r9
    rsi = v12917;

    // 0x141216a6b: sub rsi, rbx
    rsi = t269;

    // 0x141216a6e: add r10, rsi
    r10 = t270;

    // 0x141216a71: imul r10, r13
    r10 = v12939;

    // 0x141216a75: add rdi, r10
    rdi = t271;

    // 0x141216a78: sub r9, r10
    r9 = t272;

    // 0x141216a7b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11139;

    // 0x141216a7f: add rsi, rbx
    rsi = v12931;

    // 0x141216a82: sub rsi, r10
    rsi = t273;

    // 0x141216a85: mov r10, r9
    r10 = v12959;

    // 0x141216a88: imul r10, r14
    r10 = t274;

    // 0x141216a8c: add rdi, r10
    rdi = t275;

    // 0x141216a8f: sub rsi, r10
    rsi = t276;

    // 0x141216a92: sub r9, r10
    r9 = t277;

    // 0x141216a95: mov r15, qword ptr [rbp - 0x10]
    r15 = v10417;

    // 0x141216a99: imul rsi, r15
    rsi = v12999;

    // 0x141216a9d: add rdi, rsi
    rdi = t278;

    // 0x141216aa0: sub r9, rsi
    r9 = t279;

    // 0x141216aa3: mov r10, qword ptr [rbp - 0x18]
    r10 = v10697;

    // 0x141216aab: add r9, rdi
    r9 = v13021;

    // 0x141216ab5: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9693;

    // 0x141216abc: sub rcx, r8
    rcx = v13062;

    // 0x141216acc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9620;

    // 0x141216ad7: add rsi, r8
    rsi = v12887;

    // 0x141216ada: mov r9, r11
    r9 = v12875;

    // 0x141216add: lea rdi, [r11 + rsi]
    rdi = v12875;

    // 0x141216af1: imul r8, r14
    r8 = t280;

    // 0x141216af5: add rsi, r8
    rsi = v13118;

    // 0x141216af8: add r8, rdi
    r8 = t281;

    // 0x141216b05: add rdi, r8
    rdi = t282;

    // 0x141216b08: neg rsi
    rsi = t283;

    // 0x141216b0f: mov r11, r10
    r11 = v13037;

    // 0x141216b12: add rdi, rsi
    rdi = v13140;

    // 0x141216b38: imul rdi, r14
    rdi = t284;

    // 0x141216b46: add rsi, rdi
    rsi = t285;

    // 0x141216b51: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7018;

    // 0x141216b55: add rax, rsi
    rax = v13225;

    // 0x141216b58: mov r10, qword ptr [rbp - 0x138]
    r10 = v8974;

    // 0x141216b6f: imul rdi, qword ptr [rbp - 0x50]
    rdi = v13247;

    // 0x141216b74: add rsi, qword ptr [rbp - 0x110]
    rsi = t286;

    // 0x141216b7b: sub rsi, rdi
    rsi = t287;

    // 0x141216b88: add r8, rsi
    r8 = t288;

    // 0x141216b8b: imul r8, qword ptr [rbp - 0x48]
    r8 = t289;

    // 0x141216b90: mov rsi, r10
    rsi = v13235;

    // 0x141216b99: mov rdi, rsi
    rdi = v13299;

    // 0x141216ba9: add rsi, r8
    rsi = t290;

    // 0x141216bbe: add rsi, rdx
    rsi = v13338;

    // 0x141216bc1: imul rsi, qword ptr [rbp - 0x58]
    rsi = v13340;

    // 0x141216bda: sub rdx, rdi
    rdx = v13352;

    // 0x141216bea: imul r8, r14
    r8 = t291;

    // 0x141216bee: sub rdx, r8
    rdx = t292;

    // 0x141216bfb: add rcx, rdx
    rcx = t293;

    // 0x141216bfe: imul rcx, r15
    rcx = v13406;

    // 0x141216c02: sub rdx, rcx
    rdx = t294;

    // 0x141216c0c: add rax, rdi
    rax = v13430;

    // 0x141216c0f: add rax, r8
    rax = t295;

    // 0x141216c12: add rax, rcx
    rax = t296;

    // 0x141216c15: add rax, rdx
    rax = v13454;

    // 0x141216c18: add rax, qword ptr [rbp - 0x28]
    rax = t297;

    // 0x141216c26: add rcx, rax
    rcx = t298;

    // 0x141216c30: pop rbp
    rbp = v6750;

    // 0x14049fb8e: mov rsp, r12
    rsp = v12484;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11530;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11991;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12148;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12272;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12309;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t299;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12523;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12630;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12667;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12732;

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
    rbx = v12819;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12854;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13043;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13520;

    // 0x14014ff7b: mov rax, rcx
    rax = v13514;

    // 0x14014ff88: mov r10, rsi
    r10 = v13649;

    // 0x14014ff8b: imul r10, r8
    r10 = t300;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13657;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t301;

    // 0x14014ff96: mov rcx, r10
    rcx = v13657;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t302;

    // 0x14014ff9d: shr rbx, cl
    rbx = t303;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13571;

    // 0x14014ffa3: xor rbx, r10
    rbx = t304;

    // 0x14014ffa6: imul rbx, r8
    rbx = t305;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t306;

    // 0x14014ffad: shl rax, 0x30
    rax = t307;

    // 0x14014ffb1: or rax, r9
    rax = v13706;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t308;

    // 0x14014ffc9: neg rcx
    rcx = t309;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t310;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t311;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t312;

    // 0x14014fff8: imul rdx, rbx
    rdx = t313;

    // 0x140150003: sub r9, rdx
    r9 = t314;

    // 0x140150006: mov rdx, rax
    rdx = v13713;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t315;
    *(uint8_t*)0x7fff001fee4e = t316;
    *(uint8_t*)0x7fff001fee4d = t317;
    *(uint8_t*)0x7fff001fee4c = t318;
    *(uint8_t*)0x7fff001fee4b = t319;
    *(uint8_t*)0x7fff001fee4a = t320;
    *(uint8_t*)0x7fff001fee49 = t321;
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
    *(uint8_t*)0x7fff001fee77 = t322;
    *(uint8_t*)0x7fff001fee76 = t323;
    *(uint8_t*)0x7fff001fee75 = t324;
    *(uint8_t*)0x7fff001fee74 = t325;
    *(uint8_t*)0x7fff001fee73 = t326;
    *(uint8_t*)0x7fff001fee72 = t327;
    *(uint8_t*)0x7fff001fee71 = t328;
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
    *(uint8_t*)0x7fff001fee97 = t329;
    *(uint8_t*)0x7fff001fee96 = t330;
    *(uint8_t*)0x7fff001fee95 = t331;
    *(uint8_t*)0x7fff001fee94 = t332;
    *(uint8_t*)0x7fff001fee93 = t333;
    *(uint8_t*)0x7fff001fee92 = t334;
    *(uint8_t*)0x7fff001fee91 = t335;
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
    *(uint8_t*)0x7fff001feecf = t336;
    *(uint8_t*)0x7fff001feece = t337;
    *(uint8_t*)0x7fff001feecd = t338;
    *(uint8_t*)0x7fff001feecc = t339;
    *(uint8_t*)0x7fff001feecb = t340;
    *(uint8_t*)0x7fff001feeca = t341;
    *(uint8_t*)0x7fff001feec9 = t342;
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
    *(uint8_t*)0x7fff001fee27 = t343;
    *(uint8_t*)0x7fff001fee26 = t344;
    *(uint8_t*)0x7fff001fee25 = t345;
    *(uint8_t*)0x7fff001fee24 = t346;
    *(uint8_t*)0x7fff001fee23 = t347;
    *(uint8_t*)0x7fff001fee22 = t348;
    *(uint8_t*)0x7fff001fee21 = t349;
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
    *(uint8_t*)0x7fff001fef2f = t350;
    *(uint8_t*)0x7fff001fef2e = t351;
    *(uint8_t*)0x7fff001fef2d = t352;
    *(uint8_t*)0x7fff001fef2c = t353;
    *(uint8_t*)0x7fff001fef2b = t354;
    *(uint8_t*)0x7fff001fef2a = t355;
    *(uint8_t*)0x7fff001fef29 = t356;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t357;
    *(uint8_t*)0x7fff001fef3e = t358;
    *(uint8_t*)0x7fff001fef3d = t359;
    *(uint8_t*)0x7fff001fef3c = t360;
    *(uint8_t*)0x7fff001fef3b = t361;
    *(uint8_t*)0x7fff001fef3a = t362;
    *(uint8_t*)0x7fff001fef39 = t363;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t364;
    *(uint8_t*)0x7fff001fef46 = t365;
    *(uint8_t*)0x7fff001fef45 = t366;
    *(uint8_t*)0x7fff001fef44 = t367;
    *(uint8_t*)0x7fff001fef43 = t368;
    *(uint8_t*)0x7fff001fef42 = t369;
    *(uint8_t*)0x7fff001fef41 = t370;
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
    *(uint8_t*)0x7fff001fef67 = t371;
    *(uint8_t*)0x7fff001fef66 = t372;
    *(uint8_t*)0x7fff001fef65 = t373;
    *(uint8_t*)0x7fff001fef64 = t374;
    *(uint8_t*)0x7fff001fef63 = t375;
    *(uint8_t*)0x7fff001fef62 = t376;
    *(uint8_t*)0x7fff001fef61 = t377;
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
    *(uint8_t*)0x7fff001fef97 = t378;
    *(uint8_t*)0x7fff001fef96 = t379;
    *(uint8_t*)0x7fff001fef95 = t380;
    *(uint8_t*)0x7fff001fef94 = t381;
    *(uint8_t*)0x7fff001fef93 = t382;
    *(uint8_t*)0x7fff001fef92 = t383;
    *(uint8_t*)0x7fff001fef91 = t384;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t385;
    *(uint8_t*)0x7fff001fef9e = t386;
    *(uint8_t*)0x7fff001fef9d = t387;
    *(uint8_t*)0x7fff001fef9c = t388;
    *(uint8_t*)0x7fff001fef9b = t389;
    *(uint8_t*)0x7fff001fef9a = t390;
    *(uint8_t*)0x7fff001fef99 = t391;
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
    *(uint8_t*)0x7fff001fefb7 = t392;
    *(uint8_t*)0x7fff001fefb6 = t393;
    *(uint8_t*)0x7fff001fefb5 = t394;
    *(uint8_t*)0x7fff001fefb4 = t395;
    *(uint8_t*)0x7fff001fefb3 = t396;
    *(uint8_t*)0x7fff001fefb2 = t397;
    *(uint8_t*)0x7fff001fefb1 = t398;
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

    // 0x140498f5a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140137f9b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140137fa9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140137fbb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140137fd0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1409b6b09: push rbp
    *(uint8_t*)0x7fff001fee37 = t371;
    *(uint8_t*)0x7fff001fee36 = t372;
    *(uint8_t*)0x7fff001fee35 = t373;
    *(uint8_t*)0x7fff001fee34 = t374;
    *(uint8_t*)0x7fff001fee33 = t375;
    *(uint8_t*)0x7fff001fee32 = t376;
    *(uint8_t*)0x7fff001fee31 = t377;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409b6be5: mov qword ptr [rsp + 0x88], rbx
    *(uint64_t*)0x7fff001fee20 = v2894;

    // 0x1409b6c6e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xca00e2ba24897a7;

    // 0x1409b6c7b: mov qword ptr [rsp + 0x90], rax
    *(uint64_t*)0x7fff001fee28 = v3215;

    // 0x1409b6c94: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd933945c87cb4c1;

    // 0x1409b6ca8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfd933945c87cb4c2;

    // 0x1409b6cb0: mov qword ptr [rsp + 0x28], r15
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x1409b6cba: mov qword ptr [rsp + 0x50], rax
    *(uint64_t*)0x7fff001fede8 = v3285;

    // 0x1409b6da4: mov qword ptr [rsp + 0x60], r13
    *(uint64_t*)0x7fff001fedf8 = v3181;

    // 0x1409b6dd8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x13a2f5bbbac7083f;

    // 0x1409b6e22: mov qword ptr [rsp + 0x18], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1409b6e66: mov qword ptr [rsp + 0x78], rcx
    *(uint64_t*)0x7fff001fee10 = v3799;

    // 0x1409b6eee: mov qword ptr [rsp + 0x68], rdx
    *(uint64_t*)0x7fff001fee00 = v3956;

    // 0x1409b6f03: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fede0 = v3992;

    // 0x1409b6f37: mov qword ptr [rsp + 0x80], r11
    *(uint64_t*)0x7fff001fee18 = v4065;

    // 0x1409b6f6b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9dfd45b2b8d3fa86;

    // 0x1409b7053: mov qword ptr [rsp + 0x40], rsi
    *(uint64_t*)0x7fff001fedd8 = v4380;

    // 0x1409b70a5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x18cbe18a8e98a312;

    // 0x1409b70b9: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fedc8 = v4493;

    // 0x1409b70f0: mov qword ptr [rsp + 0x70], r10
    *(uint64_t*)0x7fff001fee08 = v4568;

    // 0x1409b70fe: mov qword ptr [rsp + 0x58], r12
    *(uint64_t*)0x7fff001fedf0 = v4378;

    // 0x1409b7106: mov qword ptr [rsp + 0x20], r15
    *(uint64_t*)0x7fff001fedb8 = v4397;

    // 0x1409b711c: mov qword ptr [rsp + 8], rbx
    *(uint64_t*)0x7fff001feda0 = v4638;

    // 0x1409b712b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x803b7daf508dd13b;

    // 0x1409b713d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x803b7daf508dd13c;

    // 0x1409b7261: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fedd0 = v5006;

    // 0x1409b72a0: mov ecx, r9d
    *(bytes<0>*)<sym> = t399;

    // 0x1409b72c9: mov ecx, ebx
    *(bytes<0>*)<sym> = t400;

    // 0x1409b7302: mov ecx, esi
    *(bytes<0>*)<sym> = t401;

    // 0x1409b733e: mov ecx, esi
    *(bytes<0>*)<sym> = t402;

    // 0x1409b73dd: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001feda0 = v5455;

    // 0x1409b73f8: mov qword ptr [rsp + 0x10], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5345;

    // 0x1409b7404: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fedb8 = v5511;

    // 0x1409b744f: mov ecx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x1409b747b: mov ecx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x1409b7504: cmp qword ptr [rsp + 0x68], 0
    *(bytes<0>*)<sym> = v3956;

    // 0x1409b7656: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1409b766b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b767d: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v6230;

    // 0x1409b7681: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v5758;

    // 0x1409b7689: mov qword ptr [r12 + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6017;

    // 0x1409b7705: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6415;

    // 0x1409b774a: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6498;

    // 0x1409b7764: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v6527;

    // 0x1412156b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v6750;

    // 0x1412156e3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x547ca7e5113facdc;

    // 0x1412156e9: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6800;

    // 0x1412156fa: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6817;

    // 0x141215729: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x379396030c434df7;

    // 0x14121572f: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14121573e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x379396030c434df8;

    // 0x141215784: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xc1325e37f879ab9;

    // 0x141215798: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xc1325e37f879aba;

    // 0x1412157c4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v7018;

    // 0x141215808: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x13;
    *(uint8_t*)0x7fff001fed5e = 0xab;
    *(uint8_t*)0x7fff001fed5d = 0x2b;
    *(uint8_t*)0x7fff001fed5c = 0xb9;
    *(uint8_t*)0x7fff001fed5b = 0x9d;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0xe;
    *(uint64_t*)0x7fff001fed58 = v7109;

    // 0x141215814: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v7122;

    // 0x14121581d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t425;
    *(uint8_t*)0x7fff001fee06 = t426;
    *(uint8_t*)0x7fff001fee05 = t427;
    *(uint8_t*)0x7fff001fee04 = t428;
    *(uint8_t*)0x7fff001fee03 = t429;
    *(uint8_t*)0x7fff001fee02 = t430;
    *(uint8_t*)0x7fff001fee01 = t431;
    *(uint64_t*)0x7fff001fee00 = v7135;

    // 0x141215826: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v7148;

    // 0x141215832: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t432;
    *(uint8_t*)0x7fff001fecee = t433;
    *(uint8_t*)0x7fff001feced = t434;
    *(uint8_t*)0x7fff001fecec = t435;
    *(uint8_t*)0x7fff001feceb = t436;
    *(uint8_t*)0x7fff001fecea = t437;
    *(uint8_t*)0x7fff001fece9 = t438;
    *(uint64_t*)0x7fff001fece8 = v7161;

    // 0x141215841: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t439;
    *(uint8_t*)0x7fff001fedbe = t440;
    *(uint8_t*)0x7fff001fedbd = t441;
    *(uint8_t*)0x7fff001fedbc = t442;
    *(uint8_t*)0x7fff001fedbb = t443;
    *(uint8_t*)0x7fff001fedba = t444;
    *(uint8_t*)0x7fff001fedb9 = t445;
    *(uint64_t*)0x7fff001fedb8 = v7174;

    // 0x14121584d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7187;

    // 0x14121585c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7200;

    // 0x14121586b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t446;
    *(uint8_t*)0x7fff001fed96 = t447;
    *(uint8_t*)0x7fff001fed95 = t448;
    *(uint8_t*)0x7fff001fed94 = t449;
    *(uint8_t*)0x7fff001fed93 = t450;
    *(uint8_t*)0x7fff001fed92 = t451;
    *(uint8_t*)0x7fff001fed91 = t452;
    *(uint64_t*)0x7fff001fed90 = v7213;

    // 0x14121587a: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7226;

    // 0x141215889: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t453;
    *(uint8_t*)0x7fff001fecbe = t454;
    *(uint8_t*)0x7fff001fecbd = t455;
    *(uint8_t*)0x7fff001fecbc = t456;
    *(uint8_t*)0x7fff001fecbb = t457;
    *(uint8_t*)0x7fff001fecba = t458;
    *(uint8_t*)0x7fff001fecb9 = t459;
    *(uint64_t*)0x7fff001fecb8 = v7239;

    // 0x141215898: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t460;
    *(uint8_t*)0x7fff001fecb6 = t461;
    *(uint8_t*)0x7fff001fecb5 = t462;
    *(uint8_t*)0x7fff001fecb4 = t463;
    *(uint8_t*)0x7fff001fecb3 = t464;
    *(uint8_t*)0x7fff001fecb2 = t465;
    *(uint8_t*)0x7fff001fecb1 = t466;
    *(uint64_t*)0x7fff001fecb0 = v7252;

    // 0x1412158a7: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t467;
    *(uint8_t*)0x7fff001fecae = t468;
    *(uint8_t*)0x7fff001fecad = t469;
    *(uint8_t*)0x7fff001fecac = t470;
    *(uint8_t*)0x7fff001fecab = t471;
    *(uint8_t*)0x7fff001fecaa = t472;
    *(uint8_t*)0x7fff001feca9 = t473;
    *(uint64_t*)0x7fff001feca8 = v7265;

    // 0x1412158b6: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t474;
    *(uint8_t*)0x7fff001fed66 = t475;
    *(uint8_t*)0x7fff001fed65 = t476;
    *(uint8_t*)0x7fff001fed64 = t477;
    *(uint8_t*)0x7fff001fed63 = t478;
    *(uint8_t*)0x7fff001fed62 = t479;
    *(uint8_t*)0x7fff001fed61 = t480;
    *(uint64_t*)0x7fff001fed60 = v7278;

    // 0x1412158c5: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t481;
    *(uint8_t*)0x7fff001feca6 = t482;
    *(uint8_t*)0x7fff001feca5 = t483;
    *(uint8_t*)0x7fff001feca4 = t484;
    *(uint8_t*)0x7fff001feca3 = t485;
    *(uint8_t*)0x7fff001feca2 = t486;
    *(uint8_t*)0x7fff001feca1 = t487;
    *(uint64_t*)0x7fff001feca0 = v7291;

    // 0x1412158cc: mov qword ptr [rdx + rdi], r9
    *(uint8_t*)0x7fff001feda7 = 0xdc;
    *(uint8_t*)0x7fff001feda6 = 0xd7;
    *(uint8_t*)0x7fff001feda5 = 0xd;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x87;
    *(uint8_t*)0x7fff001feda2 = 0xbd;
    *(uint8_t*)0x7fff001feda1 = 0xd0;
    *(uint64_t*)0x7fff001feda0 = v7079;

    // 0x1412158f8: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6998;

    // 0x141215953: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xdc;
    *(uint8_t*)0x7fff001fecce = 0xd7;
    *(uint8_t*)0x7fff001feccd = 0xd;
    *(uint8_t*)0x7fff001feccc = 0x65;
    *(uint8_t*)0x7fff001feccb = 0x87;
    *(uint8_t*)0x7fff001fecca = 0xbd;
    *(uint8_t*)0x7fff001fecc9 = 0xd0;
    *(uint64_t*)0x7fff001fecc8 = v7451;

    // 0x141215992: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xdc;
    *(uint8_t*)0x7fff001fecc6 = 0xd7;
    *(uint8_t*)0x7fff001fecc5 = 0xd;
    *(uint8_t*)0x7fff001fecc4 = 0x65;
    *(uint8_t*)0x7fff001fecc3 = 0x87;
    *(uint8_t*)0x7fff001fecc2 = 0xbd;
    *(uint8_t*)0x7fff001fecc1 = 0xd0;
    *(uint64_t*)0x7fff001fecc0 = v7515;

    // 0x1412159d1: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xdc;
    *(uint8_t*)0x7fff001fecf6 = 0xd7;
    *(uint8_t*)0x7fff001fecf5 = 0xd;
    *(uint8_t*)0x7fff001fecf4 = 0x65;
    *(uint8_t*)0x7fff001fecf3 = 0x87;
    *(uint8_t*)0x7fff001fecf2 = 0xbd;
    *(uint8_t*)0x7fff001fecf1 = 0xd0;
    *(uint64_t*)0x7fff001fecf0 = v7579;

    // 0x1412159ff: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6777;

    // 0x141215a14: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xdc;
    *(uint8_t*)0x7fff001fed0e = 0xd7;
    *(uint8_t*)0x7fff001fed0d = 0xd;
    *(uint8_t*)0x7fff001fed0c = 0x65;
    *(uint8_t*)0x7fff001fed0b = 0x87;
    *(uint8_t*)0x7fff001fed0a = 0xbd;
    *(uint8_t*)0x7fff001fed09 = 0xd0;
    *(uint64_t*)0x7fff001fed08 = v7654;

    // 0x141215a50: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xdc;
    *(uint8_t*)0x7fff001fece6 = 0xd7;
    *(uint8_t*)0x7fff001fece5 = 0xd;
    *(uint8_t*)0x7fff001fece4 = 0x65;
    *(uint8_t*)0x7fff001fece3 = 0x87;
    *(uint8_t*)0x7fff001fece2 = 0xbd;
    *(uint8_t*)0x7fff001fece1 = 0xd0;
    *(uint64_t*)0x7fff001fece0 = v7716;

    // 0x141215ac7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7832;

    // 0x141215af6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7882;

    // 0x141215b3b: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v6226;

    // 0x141215c08: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v7779;

    // 0x141215c10: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8221;

    // 0x141215c3c: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7811;

    // 0x141215c4f: cmp ebx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x141215c59: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141215cbb: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8472;

    // 0x141215d1b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8470;

    // 0x141215d71: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xf0;
    *(uint8_t*)0x7fff001fedfe = 0xfa;
    *(uint8_t*)0x7fff001fedfd = 0x29;
    *(uint8_t*)0x7fff001fedfc = 0x20;
    *(uint8_t*)0x7fff001fedfb = 0x1d;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0x7b;
    *(uint64_t*)0x7fff001fedf8 = v6965;

    // 0x141215d88: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8701;

    // 0x141215e35: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8908;

    // 0x141215e43: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xe0;
    *(uint8_t*)0x7fff001fed46 = 0xa9;
    *(uint8_t*)0x7fff001fed45 = 0x6a;
    *(uint8_t*)0x7fff001fed44 = 0x64;
    *(uint8_t*)0x7fff001fed43 = 0x77;
    *(uint8_t*)0x7fff001fed42 = 0xe1;
    *(uint8_t*)0x7fff001fed41 = 0xc6;
    *(uint64_t*)0x7fff001fed40 = v8925;

    // 0x141215e4e: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x56;
    *(uint8_t*)0x7fff001fed4d = 0x95;
    *(uint8_t*)0x7fff001fed4c = 0x9c;
    *(uint8_t*)0x7fff001fed4b = 0xc8;
    *(uint8_t*)0x7fff001fed4a = 0x55;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v8944;

    // 0x141215e59: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x2;
    *(uint64_t*)0x7fff001fed38 = v8959;

    // 0x141215e63: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x38;
    *(uint8_t*)0x7fff001fecfe = 0xec;
    *(uint8_t*)0x7fff001fecfd = 0x4;
    *(uint8_t*)0x7fff001fecfc = 0xb3;
    *(uint8_t*)0x7fff001fecfb = 0x89;
    *(uint8_t*)0x7fff001fecfa = 0xa1;
    *(uint8_t*)0x7fff001fecf9 = 0x52;
    *(uint64_t*)0x7fff001fecf8 = v8974;

    // 0x141215e8c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9025;

    // 0x141215ed5: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9116;

    // 0x141215f25: cmp r11, rax
    *(bytes<0>*)<sym> = 0x773738d217b8d6d9;

    // 0x141215f2b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9231;

    // 0x141215f72: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9311;

    // 0x14121601d: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9509;

    // 0x14121606a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2bd1118432627c03;

    // 0x14121607e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9620;

    // 0x1412160b4: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0xd1;
    *(uint8_t*)0x7fff001fed1e = 0xb4;
    *(uint8_t*)0x7fff001fed1d = 0xd0;
    *(uint8_t*)0x7fff001fed1c = 0xb4;
    *(uint8_t*)0x7fff001fed1b = 0xb;
    *(uint8_t*)0x7fff001fed1a = 0xf4;
    *(uint8_t*)0x7fff001fed19 = 0x8b;
    *(uint64_t*)0x7fff001fed18 = v9693;

    // 0x14121610b: mov ecx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x141216139: mov ecx, esi
    *(bytes<0>*)<sym> = t489;

    // 0x141216162: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9905;

    // 0x14121616a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9918;

    // 0x14121617e: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee2a = t490;

    // 0x1412161a5: mov ecx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1412161c1: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t492;
    *(uint8_t*)0x7fff001fee2e = t492;

    // 0x1412161ef: mov ecx, esi
    *(bytes<0>*)<sym> = t493;

    // 0x14121620e: cmp r15, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x14121622c: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t495;
    *(uint8_t*)0x7fff001fee2f = t495;

    // 0x141216253: mov ecx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x141216258: movzx ecx, r8b
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x14121625c: and r13d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x14121625f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t500;
    *(uint8_t*)0x7fff001fedee = t501;
    *(uint8_t*)0x7fff001feded = t502;
    *(uint8_t*)0x7fff001fedec = t503;
    *(uint8_t*)0x7fff001fedeb = t504;
    *(uint8_t*)0x7fff001fedea = t505;
    *(uint8_t*)0x7fff001fede9 = t506;
    *(uint64_t*)0x7fff001fede8 = v10191;

    // 0x14121626d: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t507;
    *(uint8_t*)0x7fff001fed26 = t508;
    *(uint8_t*)0x7fff001fed25 = t509;
    *(uint8_t*)0x7fff001fed24 = t510;
    *(uint8_t*)0x7fff001fed23 = t511;
    *(uint8_t*)0x7fff001fed22 = t512;
    *(uint8_t*)0x7fff001fed21 = t513;
    *(uint64_t*)0x7fff001fed20 = v10220;

    // 0x1412162b3: mov ecx, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x1412162df: mov ecx, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x141216317: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10417;

    // 0x14121632c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x66c410a73be91dd6;

    // 0x141216333: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x141216341: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10270;

    // 0x14121635c: mov ecx, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x14121637b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1d24b672d9522ad7;

    // 0x141216382: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1412163a1: mov ecx, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x1412163c3: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xcd426df2b7ab7c02;

    // 0x1412163c9: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1412163fe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10697;

    // 0x14121640c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t515;
    *(uint8_t*)0x7fff001fee0e = t516;
    *(uint8_t*)0x7fff001fee0d = t517;
    *(uint8_t*)0x7fff001fee0c = t518;
    *(uint8_t*)0x7fff001fee0b = t519;
    *(uint8_t*)0x7fff001fee0a = t520;
    *(uint8_t*)0x7fff001fee09 = t521;
    *(uint64_t*)0x7fff001fee08 = v10727;

    // 0x141216444: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t522;
    *(uint8_t*)0x7fff001fed56 = t523;
    *(uint8_t*)0x7fff001fed55 = t524;
    *(uint8_t*)0x7fff001fed54 = t525;
    *(uint8_t*)0x7fff001fed53 = t526;
    *(uint8_t*)0x7fff001fed52 = t527;
    *(uint8_t*)0x7fff001fed51 = t528;
    *(uint64_t*)0x7fff001fed50 = v10776;

    // 0x141216456: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10797;

    // 0x141216463: mov edx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x141216466: and edx, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x14121646d: mov eax, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x141216470: and eax, esi
    *(bytes<0>*)<sym> = t531;

    // 0x141216472: add eax, eax
    *(bytes<0>*)<sym> = t532;

    // 0x141216474: add esi, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x141216477: and esi, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141216479: neg eax
    *(bytes<0>*)<sym> = t535;

    // 0x14121647b: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t536;

    // 0x14121647f: add r9d, 0x73382
    *(bytes<0>*)<sym> = t537;

    // 0x141216486: and r9d, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x141216490: mov r11d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141216493: and r11d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14121649d: and ecx, 0x116530
    *(bytes<0>*)<sym> = t541;

    // 0x1412164a6: cmp r9d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x1412164ad: cmp esi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x1412164af: adc eax, 0x8b298
    *(bytes<0>*)<sym> = t544;

    // 0x1412164b6: sub edx, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x1412164b8: sub edx, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x1412164c9: and esi, edx
    *(bytes<0>*)<sym> = t547;

    // 0x1412164d2: mov r12d, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x1412164d5: and r12d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1412164dc: and r8d, 0x1f4b3a
    *(bytes<0>*)<sym> = t550;

    // 0x1412164e3: and eax, edx
    *(bytes<0>*)<sym> = t551;

    // 0x1412164e7: cmp esi, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1412164ec: or ecx, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x1412164ef: neg ecx
    *(bytes<0>*)<sym> = t554;

    // 0x1412164f3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t555;

    // 0x1412164fd: mov ecx, edi
    *(bytes<0>*)<sym> = t556;

    // 0x1412164ff: and ecx, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x141216502: or ecx, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x141216504: cmp eax, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x141216519: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11139;

    // 0x14121651d: adc r14d, 0x1fa59d
    *(bytes<0>*)<sym> = t560;

    // 0x141216536: mov qword ptr [r11 + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11163;

    // 0x14121654a: sub r9d, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x14121654d: sub r9d, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141216569: xor r11d, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141216571: and esi, edx
    *(bytes<0>*)<sym> = t564;

    // 0x141216573: and r14d, edx
    *(bytes<0>*)<sym> = t565;

    // 0x141216576: cmp r12d, r14d
    *(bytes<0>*)<sym> = t566;

    // 0x141216586: or ecx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x141216589: neg ecx
    *(bytes<0>*)<sym> = t568;

    // 0x14121658b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t569;

    // 0x141216596: cmp esi, r14d
    *(bytes<0>*)<sym> = t570;

    // 0x1412165a1: movzx ecx, dl
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x14121664a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11560;

    // 0x14121664e: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t573;
    *(uint8_t*)0x7fff001fedc6 = t574;
    *(uint8_t*)0x7fff001fedc5 = t575;
    *(uint8_t*)0x7fff001fedc4 = t576;
    *(uint8_t*)0x7fff001fedc3 = t577;
    *(uint8_t*)0x7fff001fedc2 = t578;
    *(uint8_t*)0x7fff001fedc1 = t579;
    *(uint64_t*)0x7fff001fedc0 = v11468;

    // 0x14121669b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t580;
    *(uint8_t*)0x7fff001fee06 = t581;
    *(uint8_t*)0x7fff001fee05 = t582;
    *(uint8_t*)0x7fff001fee04 = t583;
    *(uint8_t*)0x7fff001fee03 = t584;
    *(uint8_t*)0x7fff001fee02 = t585;
    *(uint8_t*)0x7fff001fee01 = t586;
    *(uint64_t*)0x7fff001fee00 = v11678;

    // 0x1412166f5: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1412166fd: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141216731: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x14121673a: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x14121674b: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x141216759: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t587;
    *(uint8_t*)0x7fff001fee46 = t588;
    *(uint8_t*)0x7fff001fee45 = t589;
    *(uint8_t*)0x7fff001fee44 = t590;
    *(uint8_t*)0x7fff001fee43 = t591;
    *(uint8_t*)0x7fff001fee42 = t592;
    *(uint8_t*)0x7fff001fee41 = t593;
    *(uint64_t*)0x7fff001fee40 = v11967;

    // 0x14121675c: mov qword ptr [r14 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t594;
    *(uint8_t*)0x7fff001fee4e = t595;
    *(uint8_t*)0x7fff001fee4d = t596;
    *(uint8_t*)0x7fff001fee4c = t597;
    *(uint8_t*)0x7fff001fee4b = t598;
    *(uint8_t*)0x7fff001fee4a = t599;
    *(uint8_t*)0x7fff001fee49 = t600;
    *(uint64_t*)0x7fff001fee48 = v11530;

    // 0x141216764: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t601;
    *(uint8_t*)0x7fff001fee76 = t602;
    *(uint8_t*)0x7fff001fee75 = t603;
    *(uint8_t*)0x7fff001fee74 = t604;
    *(uint8_t*)0x7fff001fee73 = t605;
    *(uint8_t*)0x7fff001fee72 = t606;
    *(uint8_t*)0x7fff001fee71 = t607;
    *(uint64_t*)0x7fff001fee70 = v11991;

    // 0x141216771: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffd0000;

    // 0x1412167c8: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t608;
    *(uint8_t*)0x7fff001fee8e = t609;
    *(uint8_t*)0x7fff001fee8d = t610;
    *(uint8_t*)0x7fff001fee8c = t611;
    *(uint8_t*)0x7fff001fee8b = t612;
    *(uint8_t*)0x7fff001fee8a = t613;
    *(uint8_t*)0x7fff001fee89 = t614;
    *(uint64_t*)0x7fff001fee88 = v12148;

    // 0x14121680d: movzx eax, dil
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x141216814: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t617;
    *(uint8_t*)0x7fff001fee06 = t618;
    *(uint8_t*)0x7fff001fee05 = t619;
    *(uint8_t*)0x7fff001fee04 = t620;
    *(uint8_t*)0x7fff001fee03 = t621;
    *(uint8_t*)0x7fff001fee02 = t622;
    *(uint8_t*)0x7fff001fee01 = t623;
    *(uint64_t*)0x7fff001fee00 = v12248;

    // 0x141216825: mov qword ptr [r14 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t624;
    *(uint8_t*)0x7fff001fee96 = t625;
    *(uint8_t*)0x7fff001fee95 = t626;
    *(uint8_t*)0x7fff001fee94 = t627;
    *(uint8_t*)0x7fff001fee93 = t628;
    *(uint8_t*)0x7fff001fee92 = t629;
    *(uint8_t*)0x7fff001fee91 = t630;
    *(uint64_t*)0x7fff001fee90 = v12272;

    // 0x14121683e: mov qword ptr [r14 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t631;
    *(uint8_t*)0x7fff001feece = t632;
    *(uint8_t*)0x7fff001feecd = t633;
    *(uint8_t*)0x7fff001feecc = t634;
    *(uint8_t*)0x7fff001feecb = t635;
    *(uint8_t*)0x7fff001feeca = t636;
    *(uint8_t*)0x7fff001feec9 = t637;
    *(uint64_t*)0x7fff001feec8 = v12309;

    // 0x141216894: movzx r11d, bl
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x1412168ac: mov qword ptr [rcx + 0xd8], r10
    *(uint8_t*)0x7fff001fef1f = t640;
    *(uint8_t*)0x7fff001fef1e = t641;
    *(uint8_t*)0x7fff001fef1d = t642;
    *(uint8_t*)0x7fff001fef1c = t643;
    *(uint8_t*)0x7fff001fef1b = t644;
    *(uint8_t*)0x7fff001fef1a = t645;
    *(uint8_t*)0x7fff001fef19 = t646;
    *(uint64_t*)0x7fff001fef18 = v12446;

    // 0x1412168b3: mov qword ptr [rcx + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = t647;
    *(uint8_t*)0x7fff001fef26 = t648;
    *(uint8_t*)0x7fff001fef25 = t649;
    *(uint8_t*)0x7fff001fef24 = t650;
    *(uint8_t*)0x7fff001fef23 = t651;
    *(uint8_t*)0x7fff001fef22 = t652;
    *(uint8_t*)0x7fff001fef21 = t653;
    *(uint64_t*)0x7fff001fef20 = v12454;

    // 0x1412168dd: mov qword ptr [rcx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12523;

    // 0x14121694a: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12630;

    // 0x14121696d: mov qword ptr [rcx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t654;
    *(uint8_t*)0x7fff001fef3e = t655;
    *(uint8_t*)0x7fff001fef3d = t656;
    *(uint8_t*)0x7fff001fef3c = t657;
    *(uint8_t*)0x7fff001fef3b = t658;
    *(uint8_t*)0x7fff001fef3a = t659;
    *(uint8_t*)0x7fff001fef39 = t660;
    *(uint64_t*)0x7fff001fef38 = v12667;

    // 0x1412169a0: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t661;
    *(uint8_t*)0x7fff001fef46 = t662;
    *(uint8_t*)0x7fff001fef45 = t663;
    *(uint8_t*)0x7fff001fef44 = t664;
    *(uint8_t*)0x7fff001fef43 = t665;
    *(uint8_t*)0x7fff001fef42 = t666;
    *(uint8_t*)0x7fff001fef41 = t667;
    *(uint64_t*)0x7fff001fef40 = v12732;

    // 0x1412169dd: mov qword ptr [rcx + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t668;
    *(uint8_t*)0x7fff001fef96 = t669;
    *(uint8_t*)0x7fff001fef95 = t670;
    *(uint8_t*)0x7fff001fef94 = t671;
    *(uint8_t*)0x7fff001fef93 = t672;
    *(uint8_t*)0x7fff001fef92 = t673;
    *(uint8_t*)0x7fff001fef91 = t674;
    *(uint64_t*)0x7fff001fef90 = v12819;

    // 0x1412169fc: mov qword ptr [rcx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t675;
    *(uint8_t*)0x7fff001fef9e = t676;
    *(uint8_t*)0x7fff001fef9d = t677;
    *(uint8_t*)0x7fff001fef9c = t678;
    *(uint8_t*)0x7fff001fef9b = t679;
    *(uint8_t*)0x7fff001fef9a = t680;
    *(uint8_t*)0x7fff001fef99 = t681;
    *(uint64_t*)0x7fff001fef98 = v12854;

    // 0x141216aae: mov qword ptr [rcx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t682;
    *(uint8_t*)0x7fff001fefb6 = t683;
    *(uint8_t*)0x7fff001fefb5 = t684;
    *(uint8_t*)0x7fff001fefb4 = t685;
    *(uint8_t*)0x7fff001fefb3 = t686;
    *(uint8_t*)0x7fff001fefb2 = t687;
    *(uint8_t*)0x7fff001fefb1 = t688;
    *(uint64_t*)0x7fff001fefb0 = v13043;

    // 0x141216b15: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v13162;

    // 0x141216b49: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t696;
    *(uint8_t*)0x7fff001fefe6 = t697;
    *(uint8_t*)0x7fff001fefe5 = t698;
    *(uint8_t*)0x7fff001fefe4 = t699;
    *(uint8_t*)0x7fff001fefe3 = t700;
    *(uint8_t*)0x7fff001fefe2 = t701;
    *(uint8_t*)0x7fff001fefe1 = t702;
    *(uint64_t*)0x7fff001fefe0 = v13206;

    // 0x141216bac: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t703;
    *(uint8_t*)0x7fff001fefee = t704;
    *(uint8_t*)0x7fff001fefed = t705;
    *(uint8_t*)0x7fff001fefec = t706;
    *(uint8_t*)0x7fff001fefeb = t707;
    *(uint8_t*)0x7fff001fefea = t708;
    *(uint8_t*)0x7fff001fefe9 = t709;
    *(uint64_t*)0x7fff001fefe8 = v13319;

    // 0x14049fb91: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14049fb96;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t710;

    // 0x14049fb9e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14049fba2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t711;
    *(uint8_t*)0x7fff001feff6 = t712;
    *(uint8_t*)0x7fff001feff5 = t713;
    *(uint8_t*)0x7fff001feff4 = t714;
    *(uint8_t*)0x7fff001feff3 = t715;
    *(uint8_t*)0x7fff001feff2 = t716;
    *(uint8_t*)0x7fff001feff1 = t717;
    *(uint64_t*)0x7fff001feff0 = v13526;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t718;
    *(uint8_t*)0x7fff001fefee = t719;
    *(uint8_t*)0x7fff001fefed = t720;
    *(uint8_t*)0x7fff001fefec = t721;
    *(uint8_t*)0x7fff001fefeb = t722;
    *(uint8_t*)0x7fff001fefea = t723;
    *(uint8_t*)0x7fff001fefe9 = t724;
    *(uint64_t*)0x7fff001fefe8 = v13534;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t725;
    *(uint8_t*)0x7fff001fefe6 = t726;
    *(uint8_t*)0x7fff001fefe5 = t727;
    *(uint8_t*)0x7fff001fefe4 = t728;
    *(uint8_t*)0x7fff001fefe3 = t729;
    *(uint8_t*)0x7fff001fefe2 = t730;
    *(uint8_t*)0x7fff001fefe1 = t731;
    *(uint64_t*)0x7fff001fefe0 = v13567;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t732;
    *(uint8_t*)0x7fff001fefde = t733;
    *(uint8_t*)0x7fff001fefdd = t734;
    *(uint8_t*)0x7fff001fefdc = t735;
    *(uint8_t*)0x7fff001fefdb = t736;
    *(uint8_t*)0x7fff001fefda = t737;
    *(uint8_t*)0x7fff001fefd9 = t738;
    *(uint64_t*)0x7fff001fefd8 = v13565;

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
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;
```
