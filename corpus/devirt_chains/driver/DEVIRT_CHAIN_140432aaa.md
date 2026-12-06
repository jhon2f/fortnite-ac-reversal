# Devirtualized pseudocode — chain driver_140432aaa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432aaa` |
| seed | `0x9aba0da869f415b6` |
| insns_emulated | `4000` |
| expected_insns | `1226` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2519c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2308 |
| raw mem_writes | 4897 |
| stmts after lifting | 4331 |
| constant-only writes before fold | 2412 |
| constant-only writes after fold  | 2412 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1739 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x1
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2519e
```

## CSE common sub-expressions

```
    t1 = (v5295 * v3788)
    t2 = (v5297 - v5256)
    t3 = (v5301 + v5309)
    t4 = (v5276 - v5321)
    t5 = (v6709 * v6711)
    t6 = (v6711 - v6731)
    t7 = -(v6781)
    t8 = (v6739 - v6803)
    t9 = (v6869 - v6839)
   t10 = (v6877 - v6799)
   t11 = (v6799 + v6781)
   t12 = (v6893 + v6839)
   t13 = (v6981 - v6979)
   t14 = (v7015 - v6979)
   t15 = (v7017 - v7011)
   t16 = (v6983 - v7011)
   t17 = (v7011 + v6979)
   t18 = (v7041 + v7051)
   t19 = (v7033 - v7051)
   t20 = (v7025 - v7051)
   t21 = (v7055 + v7083)
   t22 = (v7071 - v7083)
   t23 = (v7063 - v7083)
   t24 = (v7304 - v7295)
   t25 = (v7324 & v7322)
   t26 = (v7333 & v7322)
   t27 = (v7342 >> 0x22)
   t28 = zext<?>(v7362)
   t29 = zext<?>(v7378)
   t30 = (v7322 & v7306)
   t31 = zext<?>(v7402)
   t32 = (v7403 << 0x22)
   t33 = (v7411 | v7387)
   t34 = (v7425 - v7418)
   t35 = (v7439 & v7441)
   t36 = (v7302 & v7441)
   t37 = (v7293 >> 0x2a)
   t38 = zext<?>(v7473)
   t39 = zext<?>(v7489)
   t40 = (v7306 & v7441)
   t41 = zext<?>(v7513)
   t42 = (v7514 << 0x2a)
   t43 = (v7535 | v7498)
   t44 = (v7542 - v7418)
   t45 = (v7435 + v7418)
   t46 = (v7549 - v7435)
   t47 = (v8068 + v8091)
   t48 = (v8091 & 0xffffffffffffff00)
   t49 = (v8104 | v8102)
   t50 = (v8113 * v8106)
   t51 = (v8115 + v8068)
   t52 = (v8135 + v3788)
   t53 = (v8137 + v8171)
   t54 = (v8306 + v8171)
   t55 = (v8326 - v8322)
   t56 = (v8334 + v8171)
   t57 = (v8363 + v8171)
   t58 = (v8407 - v8390)
   t59 = (v8415 + v8171)
   t60 = -(v8594)
   t61 = (v8431 - v8594)
   t62 = (v8314 - v8322)
   t63 = (v8681 - v8506)
   t64 = (v8729 + v8506)
   t65 = (v8786 - v8779)
   t66 = (v8788 + v8796)
   t67 = -(v8808)
   t68 = (v8814 - v8779)
   t69 = (v8822 + v8796)
   t70 = (v8798 - v8808)
   t71 = (v8842 - v8838)
   t72 = (v8808 + v8779)
   t73 = (v8862 + v8838)
   t74 = (v8878 + v8870)
   t75 = (v8880 + v8858)
   t76 = (v8703 + v5321)
   t77 = (v8915 + v8390)
   t78 = (v8923 + v8594)
   t79 = zext<?>(v9494)
   t80 = zext<?>(v9503)
   t81 = zext<?>(v9513)
   t82 = zext<?>(v9516)
   t83 = zext<?>(v9524)
   t84 = zext<?>(v9527)
   t85 = zext<?>(v9537)
   t86 = zext<?>(v9547)
   t87 = concat(0x0, (((~(v9564) & ~(v9568)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v9572)
   t89 = zext<?>(v9581)
   t90 = zext<?>(v9592)
   t91 = zext<?>(v9600)
   t92 = zext<?>(v9608)
   t93 = zext<?>(v9611)
   t94 = zext<?>(v9619)
   t95 = concat(extract<63:8>(v9620), (extract<7:0>(v9619) + extract<7:0>(v9611)))
   t96 = zext<?>(v9637)
   t97 = concat(extract<63:8>(v9548), (((~(v9647) & ~(v9651)) == 1) ? 0x1 : 0x0))
   t98 = concat(extract<63:8>(v9573), ((v9660 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v9564) & ~(v9568)) == 1) ? 0x1 : 0x0) & ((v9660 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v9564) & ~(v9568)) == 1) ? 0x1 : 0x0) & ((v9660 == 1) ? 0x1 : 0x0)) | (((~(v9647) & ~(v9651)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((((~(v9564) & ~(v9568)) == 1) ? 0x1 : 0x0) & ((v9660 == 1) ? 0x1 : 0x0)) | (((~(v9647) & ~(v9651)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9619) + extract<7:0>(v9611))))
  t102 = zext<?>(v9687)
  t103 = zext<?>(v9690)
  t104 = zext<?>(v9702)
  t105 = zext<?>(v9710)
  t106 = (v9720 ^ v9718)
  t107 = (v9722 * v9718)
  t108 = (v9733 >> 0x3c)
  t109 = (v9742 >> 0x20)
  t110 = (v9744 >> (zext<64>(extract<7:0>(v9735)) & 0x3f))
  t111 = (v9751 ^ v9729)
  t112 = (v9758 * v9718)
  t113 = (v9773 ^ v9771)
  t114 = (v9777 * v9771)
  t115 = (v9788 >> 0x3c)
  t116 = (v9797 >> 0x20)
  t117 = (v9799 >> (zext<64>(extract<7:0>(v9790)) & 0x3f))
  t118 = (v9806 ^ v9784)
  t119 = (v9813 * v9771)
  t120 = (v9820 ^ v9769)
  t121 = (v9833 ^ v9824)
  t122 = (v9844 ^ v9842)
  t123 = (v9857 * v9842)
  t124 = (v9868 >> 0x3c)
  t125 = (v9877 >> 0x20)
  t126 = (v9879 >> (zext<64>(extract<7:0>(v9870)) & 0x3f))
  t127 = (v9886 ^ v9864)
  t128 = (v9893 * v9842)
  t129 = (v9900 ^ v9831)
  t130 = (v9922 ^ v9904)
  t131 = (v9924 | v9835)
  t132 = concat(0x0, ((v9943 == 1) ? 0x1 : 0x0))
  t133 = (v9949 ^ v9947)
  t134 = (v9951 * v9947)
  t135 = (v9962 >> 0x3c)
  t136 = (v9971 >> 0x20)
  t137 = (v9973 >> (zext<64>(extract<7:0>(v9964)) & 0x3f))
  t138 = (v9980 ^ v9958)
  t139 = (v9987 * v9947)
  t140 = (v9994 ^ v9831)
  t141 = concat(0x0, ((v10013 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v10179)
  t143 = (v9435 * v10180)
  t144 = (v10212 + v10198)
  t145 = (v10119 - v10264)
  t146 = (v10279 + v10271)
  t147 = (v10335 >> 0x28)
  t148 = (0x8 + v9511)
  t149 = (v10344 & v10346)
  t150 = zext<?>(v10363)
  t151 = (v10364 << 0x28)
  t152 = (v10372 | v10348)
  t153 = (v10395 - v10379)
  t154 = (v10557 * v10609)
  t155 = (v10601 + v10611)
  t156 = (v10770 * v10609)
  t157 = (v10810 + v10818)
  t158 = (v10954 * v10609)
  t159 = (v10986 + v10994)
  t160 = (v12062 ^ v12058)
  t161 = (v12064 * v12058)
  t162 = (v12075 >> 0x3c)
  t163 = (v12084 >> 0x20)
  t164 = (v12086 >> (zext<64>(extract<7:0>(v12077)) & 0x3f))
  t165 = (v12093 ^ v12071)
  t166 = (v12109 ^ v12107)
  t167 = (v12111 * v12107)
  t168 = (v12122 >> 0x3c)
  t169 = (v12131 >> 0x20)
  t170 = (v12133 >> (zext<64>(extract<7:0>(v12124)) & 0x3f))
  t171 = (v12100 * v12058)
  t172 = (v12140 ^ v12118)
  t173 = (v12151 * v12107)
  t174 = (v12158 ^ v12147)
  t175 = (v12171 ^ v12169)
  t176 = (v12173 * v12169)
  t177 = (v12184 >> 0x3c)
  t178 = (v12193 >> 0x20)
  t179 = (v12195 >> (zext<64>(extract<7:0>(v12186)) & 0x3f))
  t180 = (v12209 ^ v12162)
  t181 = (v12202 ^ v12180)
  t182 = (v12218 * v12169)
  t183 = (v12225 ^ v12147)
  t184 = (v12236 ^ v12229)
  t185 = (v12238 | v12211)
  t186 = (v12254 ^ v12252)
  t187 = (v12256 * v12252)
  t188 = (v12267 >> 0x3c)
  t189 = (v12276 >> 0x20)
  t190 = (v12278 >> (zext<64>(extract<7:0>(v12269)) & 0x3f))
  t191 = (v12285 ^ v12263)
  t192 = (v12292 * v12252)
  t193 = (v12299 ^ v12147)
  t194 = (v12310 ^ v12303)
  t195 = (v12312 | v12245)
  t196 = concat(0x0, ((v12362 == 1) ? 0x1 : 0x0))
  t197 = (v12392 ^ v12390)
  t198 = (v12394 * v12390)
  t199 = (v12405 >> 0x3c)
  t200 = (v12414 >> 0x20)
  t201 = (v12416 >> (zext<64>(extract<7:0>(v12407)) & 0x3f))
  t202 = (v12423 ^ v12401)
  t203 = (v12430 * v12390)
  t204 = (v12437 ^ v12147)
  t205 = (v12441 - v12050)
  t206 = (v12464 + v12456)
  t207 = (v12817 ^ v12815)
  t208 = (v12819 * v12815)
  t209 = (v12830 >> 0x3c)
  t210 = (v12839 >> 0x20)
  t211 = (v12841 >> (zext<64>(extract<7:0>(v12832)) & 0x3f))
  t212 = (v12848 ^ v12826)
  t213 = (v12855 * v12815)
  t214 = (v12862 ^ v9831)
  t215 = (v12866 - v12766)
  t216 = (v12912 + v12904)
  t217 = (v13314 - v13332)
  t218 = (v13306 - v13332)
  t219 = (v13546 >> 0x28)
  t220 = zext<?>(v13564)
  t221 = zext<?>(v13567)
  t222 = (v13586 & v13577)
  t223 = (v13536 & v13577)
  t224 = zext<?>(v13617)
  t225 = zext<?>(v13636)
  t226 = (v13637 << 0x28)
  t227 = (v13663 - v13656)
  t228 = zext<?>(v13731)
  t229 = (v13732 << 0x28)
  t230 = -(v13715)
  t231 = (v13764 + v13757)
  t232 = zext<?>(v13804)
  t233 = zext<?>(v13812)
  t234 = zext<?>(v13874)
  t235 = (v13907 >> 0x1c)
  t236 = zext<?>(v13916)
  t237 = zext<?>(v13919)
  t238 = concat(0x0, (((~(v13936) & ~(v13940)) == 1) ? 0x1 : 0x0))
  t239 = concat(0x0, (((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v13961)
  t241 = zext<?>(v13972)
  t242 = zext<?>(v13981)
  t243 = (v13982 << 0x1c)
  t244 = zext<?>(v14008)
  t245 = zext<?>(v14016)
  t246 = (v13525 >> 0x38)
  t247 = concat(0x0, extract<7:0>(v14024))
  t248 = concat(0x0, (((~(v14049) & ~(v14053)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v14057)
  t250 = concat(extract<63:8>(v14058), ((v14071 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, ((((~(v13936) & ~(v13940)) == 1) ? 0x1 : 0x0) & ((v14071 == 1) ? 0x1 : 0x0)))
  t252 = concat(0x0, (((((~(v13936) & ~(v13940)) == 1) ? 0x1 : 0x0) & ((v14071 == 1) ? 0x1 : 0x0)) | (((~(v14049) & ~(v14053)) == 1) ? 0x1 : 0x0)))
  t253 = concat(extract<63:8>(v14058), (((~(v14091) & ~(v14095)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v14099)
  t255 = zext<?>(v14108)
  t256 = concat(extract<63:8>(v14009), ((v14122 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (extract<7:0>(v14024) + (((((~(v13936) & ~(v13940)) == 1) ? 0x1 : 0x0) & ((v14071 == 1) ? 0x1 : 0x0)) | (((~(v14049) & ~(v14053)) == 1) ? 0x1 : 0x0))))
  t258 = concat(0x0, ((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14122 == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, (((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14122 == 1) ? 0x1 : 0x0)) | (((~(v14091) & ~(v14095)) == 1) ? 0x1 : 0x0)))
  t260 = concat(0x0, ((((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14122 == 1) ? 0x1 : 0x0)) | (((~(v14091) & ~(v14095)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14024)))
  t261 = concat(0x0, ((extract<7:0>(v14024) + (((((~(v13936) & ~(v13940)) == 1) ? 0x1 : 0x0) & ((v14071 == 1) ? 0x1 : 0x0)) | (((~(v14049) & ~(v14053)) == 1) ? 0x1 : 0x0))) - ((((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14122 == 1) ? 0x1 : 0x0)) | (((~(v14091) & ~(v14095)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14024))))
  t262 = (v14172 & v13999)
  t263 = (v14174 - v13715)
  t264 = zext<?>(v14198)
  t265 = (v14199 << 0x38)
  t266 = (v14189 + v14201)
  t267 = (v14310 * v14312)
  t268 = zext<?>(v14383)
  t269 = zext<?>(v14392)
  t270 = (v14401 * v14393)
  t271 = (v14358 * v14352)
  t272 = (v14403 + v14415)
  t273 = (v14439 ^ v14435)
  t274 = (v14441 * v14435)
  t275 = (v14452 >> 0x3c)
  t276 = (v14461 >> 0x20)
  t277 = (v14463 >> (zext<64>(extract<7:0>(v14454)) & 0x3f))
  t278 = zext<?>(v14493)
  t279 = zext<?>(v14501)
  t280 = (v14508 ^ v14506)
  t281 = (v14510 * v14506)
  t282 = (v14521 >> 0x3c)
  t283 = (v14530 >> 0x20)
  t284 = (v14532 >> (zext<64>(extract<7:0>(v14523)) & 0x3f))
  t285 = zext<?>(v14546)
  t286 = zext<?>(v14554)
  t287 = zext<?>(v14559)
  t288 = zext<?>(v14569)
  t289 = zext<?>(v14574)
  t290 = zext<?>(v14582)
  t291 = zext<?>(v14590)
  t292 = zext<?>(v14593)
  t293 = zext<?>(v14604)
  t294 = zext<?>(v14615)
  t295 = zext<?>(v14623)
  t296 = zext<?>(v14628)
  t297 = zext<?>(v14638)
  t298 = zext<?>(v14650)
  t299 = concat(0x0, (((~(v14667) & ~(v14671)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v14675)
  t301 = zext<?>(v14684)
  t302 = zext<?>(v14693)
  t303 = zext<?>(v14701)
  t304 = zext<?>(v14709)
  t305 = zext<?>(v14717)
  t306 = zext<?>(v14725)
  t307 = concat(extract<63:8>(v14726), (extract<7:0>(v14725) + extract<7:0>(v14717)))
  t308 = concat(extract<63:8>(v14639), (((~(v14743) & ~(v14747)) == 1) ? 0x1 : 0x0))
  t309 = concat(extract<63:8>(v14676), ((v14832 == 1) ? 0x1 : 0x0))
  t310 = concat(0x0, ((((~(v14667) & ~(v14671)) == 1) ? 0x1 : 0x0) & ((v14832 == 1) ? 0x1 : 0x0)))
  t311 = concat(0x0, (((((~(v14667) & ~(v14671)) == 1) ? 0x1 : 0x0) & ((v14832 == 1) ? 0x1 : 0x0)) | (((~(v14743) & ~(v14747)) == 1) ? 0x1 : 0x0)))
  t312 = concat(0x0, ((((((~(v14667) & ~(v14671)) == 1) ? 0x1 : 0x0) & ((v14832 == 1) ? 0x1 : 0x0)) | (((~(v14743) & ~(v14747)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v14725) + extract<7:0>(v14717))))
  t313 = zext<?>(v14860)
  t314 = zext<?>(v14869)
  t315 = zext<?>(v14872)
  t316 = zext<?>(v14880)
  t317 = (v14881 + v14485)
  t318 = (v15030 - v15023)
  t319 = (v15032 + v15040)
  t320 = (v15076 - v15072)
  t321 = (v15084 + v15040)
  t322 = (v15682 * v15680)
  t323 = (v15688 >> 0x20)
  t324 = (v15697 >> 0x3c)
  t325 = (v15690 >> (zext<64>(extract<7:0>(v15699)) & 0x3f))
  t326 = (v15706 ^ v15684)
  t327 = (v15715 * v15680)
  t328 = (v15722 ^ v15676)
  t329 = (v15747 * v15726)
  t330 = -(v15749)
  t331 = (v15765 * v15726)
  t332 = (v15771 ^ v15676)
  t333 = (v15773 ^ v15767)
  t334 = (v15787 * v15726)
  t335 = (v15793 - v15789)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v3645)
  t421 = extract<55:48>(v3645)
  t422 = extract<47:40>(v3645)
  t423 = extract<39:32>(v3645)
  t424 = extract<31:24>(v3645)
  t425 = extract<23:16>(v3645)
  t426 = extract<15:8>(v3645)
  t427 = extract<63:56>(v3658)
  t428 = extract<55:48>(v3658)
  t429 = extract<47:40>(v3658)
  t430 = extract<39:32>(v3658)
  t431 = extract<31:24>(v3658)
  t432 = extract<23:16>(v3658)
  t433 = extract<15:8>(v3658)
  t434 = extract<63:56>(v3684)
  t435 = extract<55:48>(v3684)
  t436 = extract<47:40>(v3684)
  t437 = extract<39:32>(v3684)
  t438 = extract<31:24>(v3684)
  t439 = extract<23:16>(v3684)
  t440 = extract<15:8>(v3684)
  t441 = extract<63:56>(v3710)
  t442 = extract<55:48>(v3710)
  t443 = extract<47:40>(v3710)
  t444 = extract<39:32>(v3710)
  t445 = extract<31:24>(v3710)
  t446 = extract<23:16>(v3710)
  t447 = extract<15:8>(v3710)
  t448 = extract<63:56>(v3723)
  t449 = extract<55:48>(v3723)
  t450 = extract<47:40>(v3723)
  t451 = extract<39:32>(v3723)
  t452 = extract<31:24>(v3723)
  t453 = extract<23:16>(v3723)
  t454 = extract<15:8>(v3723)
  t455 = extract<63:56>(v3736)
  t456 = extract<55:48>(v3736)
  t457 = extract<47:40>(v3736)
  t458 = extract<39:32>(v3736)
  t459 = extract<31:24>(v3736)
  t460 = extract<23:16>(v3736)
  t461 = extract<15:8>(v3736)
  t462 = extract<63:56>(v3749)
  t463 = extract<55:48>(v3749)
  t464 = extract<47:40>(v3749)
  t465 = extract<39:32>(v3749)
  t466 = extract<31:24>(v3749)
  t467 = extract<23:16>(v3749)
  t468 = extract<15:8>(v3749)
  t469 = extract<63:56>(v3762)
  t470 = extract<55:48>(v3762)
  t471 = extract<47:40>(v3762)
  t472 = extract<39:32>(v3762)
  t473 = extract<31:24>(v3762)
  t474 = extract<23:16>(v3762)
  t475 = extract<15:8>(v3762)
  t476 = extract<63:56>(v3775)
  t477 = extract<55:48>(v3775)
  t478 = extract<47:40>(v3775)
  t479 = extract<39:32>(v3775)
  t480 = extract<31:24>(v3775)
  t481 = extract<23:16>(v3775)
  t482 = extract<15:8>(v3775)
  t483 = extract<63:56>(v3788)
  t484 = extract<55:48>(v3788)
  t485 = extract<47:40>(v3788)
  t486 = extract<39:32>(v3788)
  t487 = extract<31:24>(v3788)
  t488 = extract<23:16>(v3788)
  t489 = extract<15:8>(v3788)
  t490 = extract<63:56>(v5321)
  t491 = extract<55:48>(v5321)
  t492 = extract<47:40>(v5321)
  t493 = extract<39:32>(v5321)
  t494 = extract<31:24>(v5321)
  t495 = extract<23:16>(v5321)
  t496 = extract<15:8>(v5321)
  t497 = extract<63:56>(v5336)
  t498 = extract<55:48>(v5336)
  t499 = extract<47:40>(v5336)
  t500 = extract<39:32>(v5336)
  t501 = extract<31:24>(v5336)
  t502 = extract<23:16>(v5336)
  t503 = extract<15:8>(v5336)
  t504 = extract<63:56>(v5355)
  t505 = extract<55:48>(v5355)
  t506 = extract<47:40>(v5355)
  t507 = extract<39:32>(v5355)
  t508 = extract<31:24>(v5355)
  t509 = extract<23:16>(v5355)
  t510 = extract<15:8>(v5355)
  t511 = extract<63:56>(v6945)
  t512 = extract<55:48>(v6945)
  t513 = extract<47:40>(v6945)
  t514 = extract<39:32>(v6945)
  t515 = extract<31:24>(v6945)
  t516 = extract<23:16>(v6945)
  t517 = extract<15:8>(v6945)
  t518 = extract<63:56>(v7139)
  t519 = extract<55:48>(v7139)
  t520 = extract<47:40>(v7139)
  t521 = extract<39:32>(v7139)
  t522 = extract<31:24>(v7139)
  t523 = extract<23:16>(v7139)
  t524 = extract<15:8>(v7139)
  t525 = extract<31:0>(v7344)
  t526 = (v7335 - v7326)
  t527 = (extract<31:0>(v7344) + zext<?>(v7372))
  t528 = (v7335 - v7387)
  t529 = (v7378 - (v7362 + zext<?>(v7396)))
  t530 = extract<31:0>(v7457)
  t531 = (v7450 - v7498)
  t532 = (v7489 - (v7473 + zext<?>(v7507)))
  t533 = extract<63:56>(v7314)
  t534 = extract<55:48>(v7314)
  t535 = extract<47:40>(v7314)
  t536 = extract<39:32>(v7314)
  t537 = extract<31:24>(v7314)
  t538 = extract<23:16>(v7314)
  t539 = extract<15:8>(v7314)
  t540 = extract<63:56>(v7605)
  t541 = extract<55:48>(v7605)
  t542 = extract<47:40>(v7605)
  t543 = extract<39:32>(v7605)
  t544 = extract<31:24>(v7605)
  t545 = extract<23:16>(v7605)
  t546 = extract<15:8>(v7605)
  t547 = extract<63:56>(v8371)
  t548 = extract<55:48>(v8371)
  t549 = extract<47:40>(v8371)
  t550 = extract<39:32>(v8371)
  t551 = extract<31:24>(v8371)
  t552 = extract<23:16>(v8371)
  t553 = extract<15:8>(v8371)
  t554 = extract<63:56>(v8390)
  t555 = extract<55:48>(v8390)
  t556 = extract<47:40>(v8390)
  t557 = extract<39:32>(v8390)
  t558 = extract<31:24>(v8390)
  t559 = extract<23:16>(v8390)
  t560 = extract<15:8>(v8390)
  t561 = extract<63:56>(v8594)
  t562 = extract<55:48>(v8594)
  t563 = extract<47:40>(v8594)
  t564 = extract<39:32>(v8594)
  t565 = extract<31:24>(v8594)
  t566 = extract<23:16>(v8594)
  t567 = extract<15:8>(v8594)
  t568 = extract<63:56>(v8745)
  t569 = extract<55:48>(v8745)
  t570 = extract<47:40>(v8745)
  t571 = extract<39:32>(v8745)
  t572 = extract<31:24>(v8745)
  t573 = extract<23:16>(v8745)
  t574 = extract<15:8>(v8745)
  t575 = extract<63:56>(v7983)
  t576 = extract<55:48>(v7983)
  t577 = extract<47:40>(v7983)
  t578 = extract<39:32>(v7983)
  t579 = extract<31:24>(v7983)
  t580 = extract<23:16>(v7983)
  t581 = extract<15:8>(v7983)
  t582 = extract<63:56>(v8888)
  t583 = extract<55:48>(v8888)
  t584 = extract<47:40>(v8888)
  t585 = extract<39:32>(v8888)
  t586 = extract<31:24>(v8888)
  t587 = extract<23:16>(v8888)
  t588 = extract<15:8>(v8888)
  t589 = extract<63:56>(v8947)
  t590 = extract<55:48>(v8947)
  t591 = extract<47:40>(v8947)
  t592 = extract<39:32>(v8947)
  t593 = extract<31:24>(v8947)
  t594 = extract<23:16>(v8947)
  t595 = extract<15:8>(v8947)
  t596 = extract<63:56>(v9101)
  t597 = extract<55:48>(v9101)
  t598 = extract<47:40>(v9101)
  t599 = extract<39:32>(v9101)
  t600 = extract<31:24>(v9101)
  t601 = extract<23:16>(v9101)
  t602 = extract<15:8>(v9101)
  t603 = extract<63:56>(v9481)
  t604 = extract<55:48>(v9481)
  t605 = extract<47:40>(v9481)
  t606 = extract<39:32>(v9481)
  t607 = extract<31:24>(v9481)
  t608 = extract<23:16>(v9481)
  t609 = extract<15:8>(v9481)
  t610 = (0x13fdcad1 * extract<31:0>(v9481))
  t611 = (v9494 & 0x3fff)
  t612 = extract<31:0>((v9495 + v9511))
  t613 = (v9513 & 0x3fff)
  t614 = extract<31:0>(v9511)
  t615 = (v9524 >> 0xe)
  t616 = (v9494 >> 0xe)
  t617 = (v9537 & 0x3fff)
  t618 = (extract<15:0>(v9503) - extract<15:0>(v9516))
  t619 = (v9527 + extract<31:0>(v9570))
  t620 = (v9537 + v9572)
  t621 = (v9581 << 0xe)
  t622 = (v9592 | v9516)
  t623 = (v9608 >> 0x1c)
  t624 = (v9494 >> 0x1c)
  t625 = (v9581 & 0x3fff)
  t626 = (extract<15:0>(v9547) - extract<15:0>(v9637))
  t627 = (v9572 & 0x3fff)
  t628 = ((((((~(v9564) & ~(v9568)) == 1) ? 0x1 : 0x0) & ((v9660 == 1) ? 0x1 : 0x0)) | (((~(v9647) & ~(v9651)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v9619) + extract<7:0>(v9611)))
  t629 = zext<?>(v9686)
  t630 = (v9687 << 0x1c)
  t631 = (v9600 & 0xfffffff)
  t632 = (v9702 | v9690)
  t633 = extract<63:56>(v9775)
  t634 = extract<55:48>(v9775)
  t635 = extract<47:40>(v9775)
  t636 = extract<39:32>(v9775)
  t637 = extract<31:24>(v9710)
  t638 = extract<23:16>(v9710)
  t639 = extract<15:8>(v9710)
  t640 = extract<63:56>(v9831)
  t641 = extract<55:48>(v9831)
  t642 = extract<47:40>(v9831)
  t643 = extract<39:32>(v9831)
  t644 = extract<31:24>(v9831)
  t645 = extract<23:16>(v9831)
  t646 = extract<15:8>(v9831)
  t647 = (v9998 - v10005)
  t648 = extract<63:56>(v10039)
  t649 = extract<55:48>(v10039)
  t650 = extract<47:40>(v10039)
  t651 = extract<39:32>(v10039)
  t652 = extract<31:24>(v10039)
  t653 = extract<23:16>(v10039)
  t654 = extract<15:8>(v10039)
  t655 = extract<63:56>(v10052)
  t656 = extract<55:48>(v10052)
  t657 = extract<47:40>(v10052)
  t658 = extract<39:32>(v10052)
  t659 = extract<31:24>(v10052)
  t660 = extract<23:16>(v10052)
  t661 = extract<15:8>(v10052)
  t662 = extract<63:56>(v10080)
  t663 = extract<55:48>(v10080)
  t664 = extract<47:40>(v10080)
  t665 = extract<39:32>(v10080)
  t666 = extract<31:24>(v10080)
  t667 = extract<23:16>(v10080)
  t668 = extract<15:8>(v10080)
  t669 = extract<63:56>(v10106)
  t670 = extract<55:48>(v10106)
  t671 = extract<47:40>(v10106)
  t672 = extract<39:32>(v10106)
  t673 = extract<31:24>(v10106)
  t674 = extract<23:16>(v10106)
  t675 = extract<15:8>(v10106)
  t676 = extract<63:56>(v10121)
  t677 = extract<55:48>(v10121)
  t678 = extract<47:40>(v10121)
  t679 = extract<39:32>(v10121)
  t680 = extract<31:24>(v10121)
  t681 = extract<23:16>(v10121)
  t682 = extract<15:8>(v10121)
  t683 = extract<63:56>(v10134)
  t684 = extract<55:48>(v10134)
  t685 = extract<47:40>(v10134)
  t686 = extract<39:32>(v10134)
  t687 = extract<31:24>(v10134)
  t688 = extract<23:16>(v10134)
  t689 = extract<15:8>(v10134)
  t690 = extract<63:56>(v10147)
  t691 = extract<55:48>(v10147)
  t692 = extract<47:40>(v10147)
  t693 = extract<39:32>(v10147)
  t694 = extract<31:24>(v10147)
  t695 = extract<23:16>(v10147)
  t696 = extract<15:8>(v10147)
  t697 = (extract<31:0>(v10177) & extract<31:0>(v9945))
  t698 = extract<63:56>(v10180)
  t699 = extract<55:48>(v10180)
  t700 = extract<47:40>(v10180)
  t701 = extract<39:32>(v10180)
  t702 = extract<31:24>(v10179)
  t703 = extract<23:16>(v10179)
  t704 = extract<15:8>(v10179)
  t705 = extract<63:56>(v9511)
  t706 = extract<55:48>(v9511)
  t707 = extract<47:40>(v9511)
  t708 = extract<39:32>(v9511)
  t709 = extract<31:24>(v9511)
  t710 = extract<23:16>(v9511)
  t711 = extract<15:8>(v9511)
  t712 = (v10348 - 0x8)
  t713 = (extract<31:0>(v10337) + zext<?>(v10357))
  t714 = extract<63:56>(v13448)
  t715 = extract<55:48>(v13448)
  t716 = extract<47:40>(v13448)
  t717 = extract<39:32>(v13448)
  t718 = extract<31:24>(v13448)
  t719 = extract<23:16>(v13448)
  t720 = extract<15:8>(v13448)
  t721 = extract<31:0>(v13548)
  t722 = (v13564 - (v13567 + zext<?>(v13611)))
  t723 = (v13595 - v13588)
  t724 = (v13617 + zext<?>(v13628))
  t725 = (v13617 + zext<?>(v13725))
  t726 = extract<31:0>(v13525)
  t727 = extract<63:56>(v13844)
  t728 = extract<55:48>(v13844)
  t729 = extract<47:40>(v13844)
  t730 = extract<39:32>(v13844)
  t731 = extract<31:24>(v13844)
  t732 = extract<23:16>(v13844)
  t733 = extract<15:8>(v13844)
  t734 = (v13812 & 0xfffffff)
  t735 = extract<31:0>(v13909)
  t736 = -(v13874)
  t737 = (v13916 + extract<31:0>(v13942))
  t738 = (v13961 - v13919)
  t739 = (v13972 - extract<31:0>(v13959))
  t740 = (v13961 & 0xfffffff)
  t741 = (v13981 & 0xfffffff)
  t742 = -(v14008)
  t743 = (extract<31:0>(v13909) + extract<31:0>(v13942))
  t744 = (v14057 & 0xfffffff)
  t745 = (v14016 - v14008)
  t746 = (v13919 + extract<31:0>(v13959))
  t747 = -(v14099)
  t748 = (v14108 & 0xfffffff)
  t749 = ((extract<7:0>(v14024) + (((((~(v13936) & ~(v13940)) == 1) ? 0x1 : 0x0) & ((v14071 == 1) ? 0x1 : 0x0)) | (((~(v14049) & ~(v14053)) == 1) ? 0x1 : 0x0))) - ((((((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0) & ((v14122 == 1) ? 0x1 : 0x0)) | (((~(v14091) & ~(v14095)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14024)))
  t750 = zext<?>(v14197)
  t751 = (0xa63adc97 + extract<31:0>(v14352))
  t752 = (v14383 + 0x2dc71c5c)
  t753 = (extract<31:0>(v14448) ^ extract<31:0>(v14470))
  t754 = (0x4cdb9dcd * v14493)
  t755 = (extract<31:0>(v14517) ^ extract<31:0>(v14539))
  t756 = (0x24a64631 * v14546)
  t757 = (v14554 ^ v14501)
  t758 = extract<31:0>(v14567)
  t759 = (v14569 & 0x3fff)
  t760 = (v14559 ^ 0x32a1ba07)
  t761 = extract<31:0>((v14583 + v14352))
  t762 = (v14590 + 0xb5901c7d)
  t763 = (v14582 + 0xb5901c7d)
  t764 = (v14593 & 0x3fff)
  t765 = (v14623 >> 0xe)
  t766 = (v14628 & 0x3fff)
  t767 = (v14604 >> 0xe)
  t768 = (extract<15:0>(v14574) - extract<15:0>(v14615))
  t769 = (v14650 + extract<31:0>(v14673))
  t770 = (v14628 + v14675)
  t771 = (0x3fff & v14684)
  t772 = (v14684 << 0xe)
  t773 = (v14701 | v14615)
  t774 = (extract<31:0>(v14626) >> 0x1c)
  t775 = (v14604 >> 0x1c)
  t776 = (extract<15:0>(v14638) - extract<15:0>(v14693))
  t777 = extract<63:56>(v14777)
  t778 = extract<55:48>(v14777)
  t779 = extract<47:40>(v14777)
  t780 = extract<39:32>(v14777)
  t781 = extract<31:24>(v14777)
  t782 = extract<23:16>(v14777)
  t783 = extract<15:8>(v14777)
  t784 = extract<63:56>(v14230)
  t785 = extract<55:48>(v14230)
  t786 = extract<47:40>(v14230)
  t787 = extract<39:32>(v14230)
  t788 = extract<31:24>(v14230)
  t789 = extract<23:16>(v14230)
  t790 = extract<15:8>(v14230)
  t791 = (v14675 & 0x3fff)
  t792 = (v14709 & 0xfffffff)
  t793 = ((((((~(v14667) & ~(v14671)) == 1) ? 0x1 : 0x0) & ((v14832 == 1) ? 0x1 : 0x0)) | (((~(v14743) & ~(v14747)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v14725) + extract<7:0>(v14717)))
  t794 = zext<?>(v14868)
  t795 = (v14869 << 0x1c)
  t796 = (v14860 | v14872)
  t797 = extract<63:56>(v14902)
  t798 = extract<55:48>(v14902)
  t799 = extract<47:40>(v14902)
  t800 = extract<39:32>(v14902)
  t801 = extract<31:24>(v14902)
  t802 = extract<23:16>(v14902)
  t803 = extract<15:8>(v14902)
  t804 = extract<63:56>(v15554)
  t805 = extract<55:48>(v15554)
  t806 = extract<47:40>(v15554)
  t807 = extract<39:32>(v15554)
  t808 = extract<31:24>(v15554)
  t809 = extract<23:16>(v15554)
  t810 = extract<15:8>(v15554)
  t811 = extract<63:56>(v15562)
  t812 = extract<55:48>(v15562)
  t813 = extract<47:40>(v15562)
  t814 = extract<39:32>(v15562)
  t815 = extract<31:24>(v15562)
  t816 = extract<23:16>(v15562)
  t817 = extract<15:8>(v15562)
  t818 = extract<63:56>(v15594)
  t819 = extract<55:48>(v15594)
  t820 = extract<47:40>(v15594)
  t821 = extract<39:32>(v15594)
  t822 = extract<31:24>(v15594)
  t823 = extract<23:16>(v15594)
  t824 = extract<15:8>(v15594)
  t825 = extract<63:56>(v15592)
  t826 = extract<55:48>(v15592)
  t827 = extract<47:40>(v15592)
  t828 = extract<39:32>(v15592)
  t829 = extract<31:24>(v15592)
  t830 = extract<23:16>(v15592)
  t831 = extract<15:8>(v15592)
  t832 = extract<7:0>(v15740)
  t833 = (0x2 * extract<7:0>(v15740))
  t834 = (0x3 * extract<7:0>(v15740))
  t835 = (0x4 * extract<7:0>(v15740))
  t836 = (0x5 * extract<7:0>(v15740))
  t837 = (0x6 * extract<7:0>(v15740))
  t838 = (0x7 * extract<7:0>(v15740))
  t839 = (0x8 * extract<7:0>(v15740))
  t840 = (0x9 * extract<7:0>(v15740))
  t841 = (0xa * extract<7:0>(v15740))
  t842 = (0xb * extract<7:0>(v15740))
  t843 = (0xc * extract<7:0>(v15740))
  t844 = (0xd * extract<7:0>(v15740))
  t845 = (0xe * extract<7:0>(v15740))
  t846 = (0xf * extract<7:0>(v15740))
  t847 = (0x10 * extract<7:0>(v15740))
  t848 = (0x11 * extract<7:0>(v15740))
  t849 = (0x12 * extract<7:0>(v15740))
  t850 = (0x13 * extract<7:0>(v15740))
  t851 = (0x14 * extract<7:0>(v15740))
  t852 = (0x15 * extract<7:0>(v15740))
  t853 = (0x16 * extract<7:0>(v15740))
  t854 = (0x17 * extract<7:0>(v15740))
  t855 = (0x18 * extract<7:0>(v15740))
  t856 = (0x19 * extract<7:0>(v15740))
  t857 = (0x1a * extract<7:0>(v15740))
  t858 = (0x1b * extract<7:0>(v15740))
  t859 = (0x1c * extract<7:0>(v15740))
  t860 = (0x1d * extract<7:0>(v15740))
  t861 = (0x1e * extract<7:0>(v15740))
  t862 = (0x1f * extract<7:0>(v15740))
  t863 = (0x20 * extract<7:0>(v15740))
  t864 = (0x21 * extract<7:0>(v15740))
  t865 = (0x22 * extract<7:0>(v15740))
  t866 = (0x23 * extract<7:0>(v15740))
  t867 = (0x24 * extract<7:0>(v15740))
  t868 = (0x25 * extract<7:0>(v15740))
  t869 = (0x26 * extract<7:0>(v15740))
  t870 = (0x27 * extract<7:0>(v15740))
  t871 = (0x28 * extract<7:0>(v15740))
  t872 = (0x29 * extract<7:0>(v15740))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425fa498: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141123e87: mov rbp, rsp
    rbp = v2770;

    // 0x141123e91: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141123e99: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141123ea1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141123ec0: mov r15, rax
    r15 = v2809;

    // 0x141123edb: mov r10, rsi
    r10 = v2794;

    // 0x141123ede: xor r10, r8
    r10 = v2832;

    // 0x141123ee5: mov rcx, r10
    rcx = v2843;

    // 0x141123eec: mov r9, r10
    r9 = v2843;

    // 0x141123f0a: mov rbx, rsi
    rbx = v2794;

    // 0x141123f0d: xor rbx, r10
    rbx = v2891;

    // 0x141123f14: mov rcx, rbx
    rcx = v2902;

    // 0x141123f1b: mov rax, rbx
    rax = v2902;

    // 0x141123f46: mov rbx, rsi
    rbx = v2794;

    // 0x141123f49: xor rbx, r9
    rbx = v2958;

    // 0x141123f50: mov rcx, rbx
    rcx = v2969;

    // 0x141123f57: mov r14, rbx
    r14 = v2969;

    // 0x141123f7e: or rcx, r10
    rcx = v2951;

    // 0x141123f8e: mov r10, rsi
    r10 = v2794;

    // 0x141123f91: xor r10, r9
    r10 = v3052;

    // 0x141123f98: mov rcx, r10
    rcx = v3063;

    // 0x141123f9f: mov r14, r10
    r14 = v3063;

    // 0x141123fd2: imul rcx, rax
    rcx = v3120;

    // 0x141124019: imul rdi, r8
    rdi = v3221;

    // 0x141124027: mov rbx, rsi
    rbx = v2794;

    // 0x14112402a: xor rbx, r10
    rbx = v3249;

    // 0x141124031: mov rcx, rbx
    rcx = v3260;

    // 0x141124038: mov r9, rbx
    r9 = v3260;

    // 0x141124056: mov r10, rsi
    r10 = v2794;

    // 0x141124059: xor r10, rdi
    r10 = v3308;

    // 0x141124060: mov rcx, r10
    rcx = v3319;

    // 0x141124067: mov r8, r10
    r8 = v3319;

    // 0x14112406e: shr r8, cl
    r8 = v3334;

    // 0x141124092: mov r9, rsi
    r9 = v2794;

    // 0x141124095: xor r9, rdi
    r9 = v3375;

    // 0x14112409c: mov rcx, r9
    rcx = v3386;

    // 0x1411240a3: mov r10, r9
    r10 = v3386;

    // 0x1411240e4: or rcx, r15
    rcx = v3368;

    // 0x1411240f5: mov r15, rsi
    r15 = v2794;

    // 0x1411240f8: xor r15, r9
    r15 = v3488;

    // 0x1411240ff: mov rcx, r15
    rcx = v3499;

    // 0x141124106: mov r11, r12
    r11 = v2673;

    // 0x141124109: mov r12, r15
    r12 = v3499;

    // 0x141124143: imul rdi, rax
    rdi = v3582;

    // 0x141124173: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x14112417d: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x141124188: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x14112419b: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x1411241a6: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1411241b4: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1411241c2: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x1411241d0: mov r9, qword ptr [r11 + 0x100]
    r9 = v2055;

    // 0x1411241de: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x1411241ec: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x1411241fa: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x141124208: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x141124248: mov r10, rsi
    r10 = v2794;

    // 0x14112424b: xor r10, r9
    r10 = v3855;

    // 0x141124252: mov rcx, r10
    rcx = v3866;

    // 0x141124259: mov rdx, r10
    rdx = v3866;

    // 0x141124263: add rdi, rbx
    rdi = v3847;

    // 0x141124277: mov r10, rsi
    r10 = v2794;

    // 0x14112427a: xor r10, r9
    r10 = v3914;

    // 0x141124281: mov rcx, r10
    rcx = v3925;

    // 0x141124288: mov rax, r10
    rax = v3925;

    // 0x1411242b3: mov r10, rsi
    r10 = v2794;

    // 0x1411242b6: xor r10, rdx
    r10 = v3981;

    // 0x1411242bd: mov rcx, r10
    rcx = v3992;

    // 0x1411242c4: mov rbx, r10
    rbx = v3992;

    // 0x1411242ec: mov r10, rsi
    r10 = v2794;

    // 0x1411242f2: mov rdx, r8
    rdx = v3580;

    // 0x1411242f5: sub rdx, rsi
    rdx = v4069;

    // 0x1411242fa: or rcx, r9
    rcx = v3974;

    // 0x14112430a: mov r11, rsi
    r11 = v2794;

    // 0x14112430d: xor r11, r9
    r11 = v4095;

    // 0x141124314: mov rcx, r11
    rcx = v4106;

    // 0x14112431b: mov r15, r11
    r15 = v4106;

    // 0x14112435b: imul rdx, rax
    rdx = v4071;

    // 0x14112435f: mov r11, rax
    r11 = v4182;

    // 0x14112437c: mov rdi, rsi
    rdi = v2794;

    // 0x1411243a3: or rdi, r9
    rdi = v4248;

    // 0x1411243a6: mov rbx, r8
    rbx = v3580;

    // 0x1411243a9: mov rdx, r8
    rdx = v3580;

    // 0x1411243b2: imul rdx, r11
    rdx = v4296;

    // 0x1411243b6: mov rsi, r11
    rsi = v4193;

    // 0x1411243c4: mov r11, r12
    r11 = v3823;

    // 0x1411243d4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3697;

    // 0x1411243de: mov rcx, rbx
    rcx = v4350;

    // 0x1411243f1: mov rcx, r12
    rcx = v4348;

    // 0x141124407: mov r15, qword ptr [rbp - 0x48]
    r15 = v3562;

    // 0x14112440b: imul r9, r15
    r9 = v4370;

    // 0x14112441f: mov r9, rbx
    r9 = v4350;

    // 0x141124432: imul r10, rsi
    r10 = v4441;

    // 0x14112443c: mov r8, qword ptr [rbp - 0x10]
    r8 = v3179;

    // 0x141124440: imul rdx, r8
    rdx = v4412;

    // 0x14112446c: mov rdi, rbx
    rdi = v4350;

    // 0x14112448f: imul r10, r15
    r10 = v4528;

    // 0x1411244b6: mov rax, rsi
    rax = v4316;

    // 0x1411244bd: imul rdx, rsi
    rdx = v4585;

    // 0x1411244c4: imul rdi, r8
    rdi = v4558;

    // 0x1411244e8: mov r9, qword ptr [rbp - 0x70]
    r9 = v2809;

    // 0x1411244ec: mov rdi, r9
    rdi = v4665;

    // 0x14112450c: mov r10, r9
    r10 = v4665;

    // 0x14112451f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4679;

    // 0x141124527: imul rbx, r15
    rbx = v4708;

    // 0x14112455b: imul r10, rax
    r10 = v4777;

    // 0x141124569: sub rdi, rcx
    rdi = v4797;

    // 0x14112457d: add rsi, rcx
    rsi = v4827;

    // 0x141124584: add rsi, rax
    rsi = v4835;

    // 0x1411245b1: imul rdi, r8
    rdi = v4883;

    // 0x1411245f7: add rax, r10
    rax = v4948;

    // 0x141124608: mov r10, qword ptr [rbp - 0x20]
    r10 = v2794;

    // 0x14112460c: xor r10, rdi
    r10 = v4983;

    // 0x141124613: mov rcx, r10
    rcx = v4994;

    // 0x14112461a: mov r9, r10
    r9 = v4994;

    // 0x141124641: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3671;

    // 0x141124645: mov r10, rdx
    r10 = v5056;

    // 0x14112464f: mov rcx, r10
    rcx = v5067;

    // 0x141124656: mov r8, r10
    r8 = v5067;

    // 0x14112466a: mov r15, rdx
    r15 = v5056;

    // 0x14112466d: mov r14, rdx
    r14 = v5056;

    // 0x141124677: mov rcx, r15
    rcx = v5109;

    // 0x14112467e: mov rdx, r15
    rdx = v5109;

    // 0x1411246b0: mov r8, r14
    r8 = v5100;

    // 0x1411246ba: mov rcx, r8
    rcx = v5187;

    // 0x1411246c1: mov rbx, r8
    rbx = v5187;

    // 0x1411246f7: mov rbx, rdi
    rbx = v5256;

    // 0x14112470e: imul r8, qword ptr [rbp - 0x78]
    r8 = t1;

    // 0x141124713: sub r8, rdi
    r8 = t2;

    // 0x141124720: add r8, rdi
    r8 = t3;

    // 0x141124723: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3126;

    // 0x141124727: imul r8, rdi
    r8 = v5311;

    // 0x141124732: sub rbx, r8
    rbx = t4;

    // 0x14112473c: add r11, rbx
    r11 = v5336;

    // 0x141124750: imul r8, rdi
    r8 = v5376;

    // 0x141124766: mov r10, r14
    r10 = v5100;

    // 0x141124770: mov rcx, r10
    rcx = v5415;

    // 0x141124777: mov r15, r10
    r15 = v5415;

    // 0x1411247ab: mov rdi, rcx
    rdi = v5492;

    // 0x1411247b8: mov rsi, r14
    rsi = v5100;

    // 0x1411247c2: mov rcx, rsi
    rcx = v5507;

    // 0x1411247c9: mov r10, rsi
    r10 = v5507;

    // 0x1411247d3: mov rcx, rdi
    rcx = v5494;

    // 0x141124804: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x141124808: mov rdx, r9
    rdx = v5598;

    // 0x14112480b: xor rdx, rax
    rdx = v5596;

    // 0x141124812: mov rcx, rdx
    rcx = v5609;

    // 0x141124819: mov r10, rdx
    r10 = v5609;

    // 0x141124823: add rdi, r8
    rdi = v5384;

    // 0x141124837: mov rsi, r9
    rsi = v5598;

    // 0x14112483a: mov r14, r9
    r14 = v5598;

    // 0x14112483d: xor rsi, rax
    rsi = v5657;

    // 0x141124844: mov rcx, rsi
    rcx = v5670;

    // 0x14112484b: mov rdx, rsi
    rdx = v5670;

    // 0x14112485f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3179;

    // 0x141124877: imul r8, rax
    r8 = v5734;

    // 0x14112489b: mov r10, r9
    r10 = v5598;

    // 0x14112489e: xor r10, rax
    r10 = v5772;

    // 0x1411248a5: mov rcx, r10
    rcx = v5783;

    // 0x1411248ac: mov rbx, r10
    rbx = v5783;

    // 0x1411248df: mov rbx, r9
    rbx = v5598;

    // 0x1411248e2: xor rbx, r10
    rbx = v5856;

    // 0x1411248e9: mov rcx, rbx
    rcx = v5867;

    // 0x1411248f0: mov r15, rbx
    r15 = v5867;

    // 0x14112491d: mov r9, rcx
    r9 = v5935;

    // 0x141124931: mov rsi, r14
    rsi = v5661;

    // 0x141124934: xor rsi, rax
    rsi = v5955;

    // 0x14112493b: mov rcx, rsi
    rcx = v5966;

    // 0x141124942: mov r10, rsi
    r10 = v5966;

    // 0x14112495d: mov rax, r10
    rax = v6006;

    // 0x14112497d: mov rdx, r14
    rdx = v5661;

    // 0x141124980: xor rdx, rax
    rdx = v6052;

    // 0x141124987: mov rcx, rdx
    rcx = v6063;

    // 0x14112498e: mov r10, rdx
    r10 = v6063;

    // 0x141124998: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3562;

    // 0x1411249b9: mov rax, r10
    rax = v6123;

    // 0x1411249c2: sub rax, rsi
    rax = v6155;

    // 0x1411249d2: imul r14, rcx
    r14 = v6173;

    // 0x1411249d6: lea r10, [r8 + rsi]
    r10 = v5742;

    // 0x1411249eb: mov r13, r12
    r13 = v4505;

    // 0x1411249ee: xor r13, r15
    r13 = v6197;

    // 0x1411249f5: mov rcx, r13
    rcx = v6208;

    // 0x1411249fc: mov rax, r13
    rax = v6208;

    // 0x141124a24: mov r13, r12
    r13 = v4505;

    // 0x141124a27: xor r13, r15
    r13 = v6258;

    // 0x141124a2e: mov rcx, r13
    rcx = v6269;

    // 0x141124a35: mov rbx, r13
    rbx = v6269;

    // 0x141124a60: mov r9, r12
    r9 = v4505;

    // 0x141124a63: xor r9, r15
    r9 = v6325;

    // 0x141124a6a: mov rcx, r9
    rcx = v6336;

    // 0x141124a71: mov rax, r9
    rax = v6336;

    // 0x141124a8f: mov r11, r12
    r11 = v4505;

    // 0x141124a92: xor r11, r9
    r11 = v6383;

    // 0x141124a99: mov rcx, r11
    rcx = v6394;

    // 0x141124aa0: mov r15, r11
    r15 = v6394;

    // 0x141124ad1: mov r11, qword ptr [rbp - 0x88]
    r11 = v3619;

    // 0x141124adb: mov r15, qword ptr [rbp - 0x80]
    r15 = v2796;

    // 0x141124b09: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x141124b0d: mov r9, r13
    r9 = v6523;

    // 0x141124b10: xor r9, rax
    r9 = v6521;

    // 0x141124b17: mov rcx, r9
    rcx = v6534;

    // 0x141124b1e: mov r11, r9
    r11 = v6534;

    // 0x141124b3d: mov rax, r11
    rax = v6574;

    // 0x141124b46: sub rax, rsi
    rax = v6602;

    // 0x141124b4c: sub rax, rdx
    rax = v6618;

    // 0x141124b69: add rdi, rdx
    rdi = v6660;

    // 0x141124b7d: add r14, rcx
    r14 = v6678;

    // 0x141124b91: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3645;

    // 0x141124b98: imul rax, r8
    rax = t5;

    // 0x141124b9c: sub rax, r13
    rax = v6713;

    // 0x141124b9f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3126;

    // 0x141124ba3: imul rax, r11
    rax = v6717;

    // 0x141124ba7: add rax, r13
    rax = v6727;

    // 0x141124baa: sub r8, rax
    r8 = t6;

    // 0x141124bad: mov r10, qword ptr [rbp - 0x58]
    r10 = v5538;

    // 0x141124bb1: mov rsi, r10
    rsi = v6747;

    // 0x141124bc1: mov rdx, r12
    rdx = v4505;

    // 0x141124bc7: add rax, rsi
    rax = v6731;

    // 0x141124bca: sub rdx, rax
    rdx = t7;

    // 0x141124bcd: mov r9, qword ptr [rbp - 0x28]
    r9 = v5714;

    // 0x141124bd1: imul rdx, r9
    rdx = v6789;

    // 0x141124bd5: add rsi, rdx
    rsi = v6799;

    // 0x141124bd8: sub r8, rsi
    r8 = t8;

    // 0x141124bdb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5935;

    // 0x141124be2: or rsi, qword ptr [rbp - 0x48]
    rsi = v6094;

    // 0x141124bea: imul rsi, r8
    rsi = v6811;

    // 0x141124bf7: mov rdi, r12
    rdi = v4505;

    // 0x141124bfd: sub rdi, rax
    rdi = t7;

    // 0x141124c00: sub rdi, rsi
    rdi = t9;

    // 0x141124c03: sub rdi, rdx
    rdi = t10;

    // 0x141124c06: add rdx, rax
    rdx = t11;

    // 0x141124c09: mov rax, r8
    rax = v6811;

    // 0x141124c0f: add rdx, rsi
    rdx = t12;

    // 0x141124c12: mov r15, qword ptr [rbp - 0x38]
    r15 = v6479;

    // 0x141124c1a: sub rax, rdi
    rax = v6903;

    // 0x141124c1d: add rdx, rdi
    rdx = v6911;

    // 0x141124c24: add rdx, rax
    rdx = v6933;

    // 0x141124c27: mov rax, qword ptr [rbp - 0xb8]
    rax = v3512;

    // 0x141124c35: mov r14, rax
    r14 = v6953;

    // 0x141124c38: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3671;

    // 0x141124c3c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3658;

    // 0x141124c43: sub rdx, rdi
    rdx = t13;

    // 0x141124c46: mov rax, r11
    rax = v6725;

    // 0x141124c49: or rax, r10
    rax = v6991;

    // 0x141124c53: imul rax, rdx
    rax = v6983;

    // 0x141124c57: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3762;

    // 0x141124c5e: sub rsi, rdi
    rsi = t14;

    // 0x141124c61: sub rsi, rax
    rsi = t15;

    // 0x141124c64: sub rdx, rax
    rdx = t16;

    // 0x141124c67: add rax, rdi
    rax = t17;

    // 0x141124c6a: mov rcx, rsi
    rcx = v7025;

    // 0x141124c6d: imul rcx, r9
    rcx = v7049;

    // 0x141124c71: add rax, rcx
    rax = t18;

    // 0x141124c74: sub rdx, rcx
    rdx = t19;

    // 0x141124c77: sub rsi, rcx
    rsi = t20;

    // 0x141124c7a: mov rcx, rdx
    rcx = v7063;

    // 0x141124c7d: mov r8, qword ptr [rbp - 0x10]
    r8 = v6821;

    // 0x141124c81: imul rcx, r8
    rcx = v7079;

    // 0x141124c85: add rax, rcx
    rax = t21;

    // 0x141124c88: sub rsi, rcx
    rsi = t22;

    // 0x141124c8b: sub rdx, rcx
    rdx = t23;

    // 0x141124c92: mov r9, r15
    r9 = v6919;

    // 0x141124c95: add rax, rsi
    rax = v7087;

    // 0x141124c98: mov rcx, rdx
    rcx = v7103;

    // 0x141124c9b: sub rcx, rsi
    rcx = v7125;

    // 0x141124ca2: add rcx, rax
    rcx = v7117;

    // 0x141124ca9: sub rdi, r13
    rdi = v6979;

    // 0x141124cac: mov rax, qword ptr [rbp - 0x80]
    rax = v2796;

    // 0x141124cc0: or rcx, r8
    rcx = v7081;

    // 0x141124cc3: mov r15, rcx
    r15 = v7195;

    // 0x141124cc6: or r15, r9
    r15 = v7202;

    // 0x141124cc9: mov rsi, rbx
    rsi = v6514;

    // 0x141124cd0: or rsi, r15
    rsi = v7204;

    // 0x141124cd3: imul rsi, rdi
    rsi = v7158;

    // 0x141124cd7: add rsi, r13
    rsi = v7231;

    // 0x141124ce1: mov rax, qword ptr [rbp - 0x108]
    rax = v3684;

    // 0x141124ce8: sub rax, r13
    rax = v7261;

    // 0x141124cf1: or rdx, rbx
    rdx = v7273;

    // 0x141124cf4: imul rdx, rax
    rdx = v7263;

    // 0x141124cf8: mov rdi, r12
    rdi = v4505;

    // 0x141124cfb: mov rax, qword ptr [rbp - 0x110]
    rax = v3775;

    // 0x141124d02: or rdi, rax
    rdi = v7293;

    // 0x141124d05: lea r8, [r12 + rax]
    r8 = v7293;

    // 0x141124d09: mov rsi, r8
    rsi = v7302;

    // 0x141124d0c: sub rsi, rdi
    rsi = t24;

    // 0x141124d0f: add rdx, r13
    rdx = v7287;

    // 0x141124d1c: mov r9, rax
    r9 = v7293;

    // 0x141124d1f: and r9, rdi
    r9 = t25;

    // 0x141124d22: mov r11, r8
    r11 = v7302;

    // 0x141124d25: and r11, rdi
    r11 = t26;

    // 0x141124d28: mov rbx, rax
    rbx = v7293;

    // 0x141124d2b: shr rbx, 0x22
    rbx = t27;

    // 0x141124d2f: mov r10, r12
    r10 = v4505;

    // 0x141124d39: or r14d, ebx
    r14 = t28;

    // 0x141124d3f: adc r10d, ebx
    r10 = t29;

    // 0x141124d42: and rdi, rsi
    rdi = t30;

    // 0x141124d48: sbb r10d, r14d
    r10 = t31;

    // 0x141124d4b: shl r10, 0x22
    r10 = t32;

    // 0x141124d4f: or r10, rdi
    r10 = t33;

    // 0x141124d52: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3710;

    // 0x141124d59: sub r9, r10
    r9 = t34;

    // 0x141124d5c: imul rcx, r9
    rcx = v7427;

    // 0x141124d60: mov rdi, rax
    rdi = v7293;

    // 0x141124d6d: and rdi, r11
    rdi = t35;

    // 0x141124d70: and r8, r11
    r8 = t36;

    // 0x141124d73: shr rax, 0x2a
    rax = t37;

    // 0x141124d7e: or ebx, eax
    rbx = t38;

    // 0x141124d83: adc r12d, eax
    r12 = t39;

    // 0x141124d86: and rsi, r11
    rsi = t40;

    // 0x141124d8c: sbb r12d, ebx
    r12 = t41;

    // 0x141124d8f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3512;

    // 0x141124d9a: shl r12, 0x2a
    r12 = t42;

    // 0x141124d9e: or r12, rsi
    r12 = t43;

    // 0x141124da1: sub r12, r10
    r12 = t44;

    // 0x141124da4: lea rdx, [rcx + r10]
    rdx = t45;

    // 0x141124da8: sub r12, rcx
    r12 = t46;

    // 0x141124dab: mov rsi, r9
    rsi = v7427;

    // 0x141124db1: mov r11, qword ptr [rbp - 0x38]
    r11 = v6479;

    // 0x141124db9: add rdx, r12
    rdx = v7557;

    // 0x141124dbc: sub rsi, r12
    rsi = v7569;

    // 0x141124dbf: mov r9, qword ptr [rbp - 0x50]
    r9 = v6514;

    // 0x141124dc7: add rsi, rdx
    rsi = v7583;

    // 0x141124dec: lea rsi, [rdx + r13]
    rsi = v7635;

    // 0x141124df0: imul rsi, r15
    rsi = v7643;

    // 0x141124e02: add rax, rdx
    rax = v7635;

    // 0x141124e1c: add rdx, rax
    rdx = v7689;

    // 0x141124e29: mov rdi, r13
    rdi = v6523;

    // 0x141124e2c: xor rdi, rsi
    rdi = v7701;

    // 0x141124e33: mov rcx, rdi
    rcx = v7712;

    // 0x141124e3a: mov rax, rdi
    rax = v7712;

    // 0x141124e52: mov rdx, r13
    rdx = v6523;

    // 0x141124e5f: xor rdx, rsi
    rdx = v7765;

    // 0x141124e66: mov rcx, rdx
    rcx = v7774;

    // 0x141124e6d: mov rdi, rdx
    rdi = v7774;

    // 0x141124eba: mov rdx, r13
    rdx = v6523;

    // 0x141124ec7: xor rdx, rax
    rdx = v7866;

    // 0x141124ece: mov rcx, rdx
    rcx = v7875;

    // 0x141124ed5: mov rsi, rdx
    rsi = v7875;

    // 0x141124ee4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3736;

    // 0x141124eeb: sub rcx, r13
    rcx = v7915;

    // 0x141124eee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6821;

    // 0x141124ef2: or rdx, r11
    rdx = v7925;

    // 0x141124ef9: mov r15, qword ptr [rbp - 0x58]
    r15 = v5538;

    // 0x141124efd: mov r12, r15
    r12 = v7945;

    // 0x141124f00: or r12, qword ptr [rbp - 0x28]
    r12 = v5714;

    // 0x141124f04: mov r8, qword ptr [rbp - 0x40]
    r8 = v3126;

    // 0x141124f08: or r12, r8
    r12 = v7949;

    // 0x141124f0e: or r12, r9
    r12 = v7965;

    // 0x141124f11: imul r12, rcx
    r12 = v7917;

    // 0x141124f15: add r12, r13
    r12 = v7979;

    // 0x141124f18: mov rdx, r13
    rdx = v6523;

    // 0x141124f25: xor rdx, rsi
    rdx = v7993;

    // 0x141124f2c: mov rcx, rdx
    rcx = v8002;

    // 0x141124f33: mov rdi, rdx
    rdi = v8002;

    // 0x141124f44: imul r10, r8
    r10 = v7846;

    // 0x141124f4c: mov rdi, r8
    rdi = v7956;

    // 0x141124f4f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5276;

    // 0x141124f61: mov rax, qword ptr [rbp - 0xb0]
    rax = v3723;

    // 0x141124f68: lea rbx, [rdx + rax]
    rbx = t47;

    // 0x141124f6c: and rax, 0xffffffffffffff00
    rax = t48;

    // 0x141124f72: mov rcx, rax
    rcx = v8095;

    // 0x141124f79: or rax, rcx
    rax = t49;

    // 0x141124f86: imul r11, rax
    r11 = t50;

    // 0x141124f8d: add r11, rdx
    r11 = t51;

    // 0x141124f90: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5336;

    // 0x141124f97: add r10, qword ptr [rbp - 0x78]
    r10 = t52;

    // 0x141124f9b: mov rax, qword ptr [rbp - 0xd8]
    rax = v6006;

    // 0x141124fb3: mov rcx, r15
    rcx = v7945;

    // 0x141124fc4: lea r15, [r10 + r8]
    r15 = t53;

    // 0x141124fd6: imul rax, rdi
    rax = v8179;

    // 0x141124fef: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5935;

    // 0x141124ffa: sub rax, rdx
    rax = v8181;

    // 0x14112500a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5714;

    // 0x14112500e: imul rdi, rsi
    rdi = v8226;

    // 0x14112502a: mov r13, rdi
    r13 = v8269;

    // 0x141125034: mov rdi, rcx
    rdi = v8210;

    // 0x141125037: or rdi, rsi
    rdi = v8234;

    // 0x141125041: sub rbx, r14
    rbx = v8093;

    // 0x141125044: add rbx, r8
    rbx = t54;

    // 0x141125047: imul rdi, rbx
    rdi = v8314;

    // 0x14112504b: sub r11, r14
    r11 = v8127;

    // 0x14112504e: sub r11, rdi
    r11 = t55;

    // 0x141125051: add r11, r8
    r11 = t56;

    // 0x141125054: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5355;

    // 0x14112505f: sub rcx, r15
    rcx = v8350;

    // 0x141125062: add rcx, r8
    rcx = t57;

    // 0x141125069: imul rcx, rsi
    rcx = v8371;

    // 0x141125071: mov rdx, r10
    rdx = v8137;

    // 0x141125074: sub rdx, r15
    rdx = v8405;

    // 0x141125077: sub rdx, rcx
    rdx = t58;

    // 0x14112507a: add rdx, r8
    rdx = t59;

    // 0x14112507d: mov r8, rdx
    r8 = v8423;

    // 0x141125080: add r9, qword ptr [rbp - 0x68]
    r9 = v5036;

    // 0x141125084: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6123;

    // 0x14112509b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6094;

    // 0x14112509f: imul r10, rsi
    r10 = v8453;

    // 0x1411250a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6574;

    // 0x1411250c1: imul r11, rsi
    r11 = v8342;

    // 0x1411250c5: sub rax, r13
    rax = v8251;

    // 0x1411250d5: imul r15, rsi
    r15 = v8520;

    // 0x1411250e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6479;

    // 0x1411250f1: sub rax, r14
    rax = v8532;

    // 0x141125101: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6514;

    // 0x141125109: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6821;

    // 0x14112510d: imul rcx, r8
    rcx = v8431;

    // 0x141125115: mov rax, qword ptr [rbp - 0x18]
    rax = v8371;

    // 0x14112511d: sub rax, rcx
    rax = t60;

    // 0x141125128: sub r8, rcx
    r8 = t61;

    // 0x14112512b: sub r8, rax
    r8 = v8642;

    // 0x14112512e: mov rax, rsi
    rax = v8574;

    // 0x141125135: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8487;

    // 0x141125141: or rax, rdx
    rax = v8550;

    // 0x141125144: sub rbx, rdi
    rbx = t62;

    // 0x141125147: sub rbx, r11
    rbx = t63;

    // 0x14112515c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8049;

    // 0x141125163: add rcx, qword ptr [rbp - 0xa0]
    rcx = v8167;

    // 0x14112516a: add rcx, rdi
    rcx = v8322;

    // 0x14112516d: add rcx, r11
    rcx = t64;

    // 0x141125170: add rcx, rbx
    rcx = v8737;

    // 0x141125173: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3512;

    // 0x141125196: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3749;

    // 0x14112519d: sub rbx, rcx
    rbx = t65;

    // 0x1411251aa: add rbx, rdi
    rbx = t66;

    // 0x1411251ad: mov r11, qword ptr [rbp - 0x98]
    r11 = v6993;

    // 0x1411251b4: imul r11, rbx
    r11 = v8798;

    // 0x1411251b8: mov r12, qword ptr [rbp - 0x120]
    r12 = v4165;

    // 0x1411251bf: sub r12, r11
    r12 = t67;

    // 0x1411251c2: sub r12, rcx
    r12 = t68;

    // 0x1411251c5: add r12, rdi
    r12 = t69;

    // 0x1411251c8: imul r12, qword ptr [rbp - 0x28]
    r12 = v8830;

    // 0x1411251cd: sub rbx, r11
    rbx = t70;

    // 0x1411251d0: sub rbx, r12
    rbx = t71;

    // 0x1411251d3: imul rbx, qword ptr [rbp - 0x30]
    rbx = v8850;

    // 0x1411251d8: add r11, rcx
    r11 = t72;

    // 0x1411251db: add r11, r12
    r11 = t73;

    // 0x1411251e8: add rcx, r11
    rcx = t74;

    // 0x1411251eb: add rcx, rbx
    rcx = t75;

    // 0x1411251f5: add rax, qword ptr [rbp - 0x118]
    rax = t76;

    // 0x1411251fc: add rax, qword ptr [rbp - 0xa8]
    rax = v8907;

    // 0x141125203: add rax, qword ptr [rbp - 0x20]
    rax = t77;

    // 0x141125207: add rax, qword ptr [rbp - 0x10]
    rax = t78;

    // 0x14112520b: add rax, qword ptr [rbp - 0x18]
    rax = v8931;

    // 0x14112520f: add rax, r8
    rax = v8939;

    // 0x141125230: add rax, rsi
    rax = v8984;

    // 0x141125244: imul rax, qword ptr [rbp - 0x40]
    rax = v9011;

    // 0x141125250: add rax, qword ptr [rbp - 0x78]
    rax = v9017;

    // 0x141125258: add rax, qword ptr [rbp - 0xb0]
    rax = v9033;

    // 0x141125262: add rax, r14
    rax = v9049;

    // 0x141125265: add rax, r13
    rax = v9057;

    // 0x14112527c: mov r12, rdx
    r12 = v8753;

    // 0x141125286: pop rbp
    rbp = v2057;

    // 0x1408f4b92: mov rbp, rsp
    rbp = v9106;

    // 0x1408f4b9c: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8992;

    // 0x1408f4bd4: mov rsi, rdx
    rsi = v9170;

    // 0x1408f4bf1: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1408f4c12: mov rcx, rdx
    rcx = v9234;

    // 0x1408f4c15: or rcx, rsi
    rcx = v9172;

    // 0x1408f4c22: mov rax, r9
    rax = v9258;

    // 0x1408f4c3c: add r10, rdx
    r10 = v9290;

    // 0x1408f4c49: mov rdx, rdi
    rdx = v9128;

    // 0x1408f4c86: mov rsi, rdx
    rsi = v9308;

    // 0x1408f4c98: mov rax, r11
    rax = v9215;

    // 0x1408f4cb2: mov rax, rdx
    rax = v9391;

    // 0x1408f4cca: mov rax, qword ptr [r12 + 0xf8]
    rax = v8745;

    // 0x1408f4cd9: imul ecx, eax
    rcx = t79;

    // 0x1408f4ce1: mov r14d, ecx
    r14 = t79;

    // 0x1408f4ce4: and r14d, ebx
    r14 = t80;

    // 0x1408f4ce7: mov rsi, qword ptr [r12 + 0x50]
    rsi = v7314;

    // 0x1408f4cec: lea r13d, [rcx + rsi]
    r13 = t81;

    // 0x1408f4cf0: and r13d, ebx
    r13 = t82;

    // 0x1408f4cf3: mov r11d, esi
    r11 = t83;

    // 0x1408f4cf6: shr r11d, 0xe
    r11 = t84;

    // 0x1408f4cfa: mov eax, ecx
    rax = t79;

    // 0x1408f4cfc: shr eax, 0xe
    rax = t85;

    // 0x1408f4cff: mov edx, eax
    rdx = t85;

    // 0x1408f4d01: and edx, ebx
    rdx = t86;

    // 0x1408f4d09: seta bl
    rbx = t87;

    // 0x1408f4d0c: add r11d, ebx
    r11 = t88;

    // 0x1408f4d0f: add eax, r11d
    rax = t89;

    // 0x1408f4d12: mov r14d, eax
    r14 = t89;

    // 0x1408f4d15: shl eax, 0xe
    rax = t90;

    // 0x1408f4d18: or eax, r13d
    rax = t91;

    // 0x1408f4d1b: mov r13d, esi
    r13 = t92;

    // 0x1408f4d1e: shr r13d, 0x1c
    r13 = t93;

    // 0x1408f4d22: shr ecx, 0x1c
    rcx = t94;

    // 0x1408f4d25: add cl, r13b
    rcx = t95;

    // 0x1408f4d2e: and r14d, r13d
    r14 = t96;

    // 0x1408f4d35: seta dl
    rdx = t97;

    // 0x1408f4d3f: sete r11b
    r11 = t98;

    // 0x1408f4d43: and bl, r11b
    rbx = t99;

    // 0x1408f4d46: or bl, dl
    rbx = t100;

    // 0x1408f4d48: add bl, cl
    rbx = t101;

    // 0x1408f4d4a: movzx edx, bl
    rdx = t102;

    // 0x1408f4d4d: shl edx, 0x1c
    rdx = t103;

    // 0x1408f4d55: mov rbx, rax
    rbx = v9601;

    // 0x1408f4d58: and ebx, ecx
    rbx = t104;

    // 0x1408f4d5a: or ebx, edx
    rbx = t105;

    // 0x1408f4d66: mov r11, rbx
    r11 = v9711;

    // 0x1408f4d69: xor r11, rax
    r11 = t106;

    // 0x1408f4d6c: imul r11, rax
    r11 = t107;

    // 0x1408f4d70: mov rcx, r11
    rcx = v9729;

    // 0x1408f4d73: shr rcx, 0x3c
    rcx = t108;

    // 0x1408f4d77: mov rdx, r11
    rdx = v9729;

    // 0x1408f4d7a: shr rdx, 0x20
    rdx = t109;

    // 0x1408f4d7e: shr rdx, cl
    rdx = t110;

    // 0x1408f4d81: xor rdx, r11
    rdx = t111;

    // 0x1408f4d84: imul rdx, rax
    rdx = t112;

    // 0x1408f4d88: mov r14, rdx
    r14 = v9765;

    // 0x1408f4d95: mov r11, rbx
    r11 = v9711;

    // 0x1408f4d98: mov rdx, rbx
    rdx = v9711;

    // 0x1408f4d9b: xor r11, rax
    r11 = t113;

    // 0x1408f4d9e: imul r11, rax
    r11 = t114;

    // 0x1408f4da2: mov rcx, r11
    rcx = v9784;

    // 0x1408f4da5: shr rcx, 0x3c
    rcx = t115;

    // 0x1408f4da9: mov rbx, r11
    rbx = v9784;

    // 0x1408f4dac: shr rbx, 0x20
    rbx = t116;

    // 0x1408f4db0: shr rbx, cl
    rbx = t117;

    // 0x1408f4db3: xor rbx, r11
    rbx = t118;

    // 0x1408f4db6: imul rbx, rax
    rbx = t119;

    // 0x1408f4dba: xor rbx, r14
    rbx = t120;

    // 0x1408f4dbd: mov r13, r14
    r13 = v9769;

    // 0x1408f4dca: xor rax, rbx
    rax = t121;

    // 0x1408f4dd7: mov rbx, rdx
    rbx = v9775;

    // 0x1408f4de1: xor rbx, r11
    rbx = t122;

    // 0x1408f4de4: imul rbx, r11
    rbx = t123;

    // 0x1408f4de8: mov rcx, rbx
    rcx = v9864;

    // 0x1408f4deb: shr rcx, 0x3c
    rcx = t124;

    // 0x1408f4def: mov r14, rbx
    r14 = v9864;

    // 0x1408f4df2: shr r14, 0x20
    r14 = t125;

    // 0x1408f4df6: shr r14, cl
    r14 = t126;

    // 0x1408f4df9: xor r14, rbx
    r14 = t127;

    // 0x1408f4dfc: imul r14, r11
    r14 = t128;

    // 0x1408f4e00: xor r14, r13
    r14 = t129;

    // 0x1408f4e11: xor rcx, r14
    rcx = t130;

    // 0x1408f4e16: or rcx, rax
    rcx = t131;

    // 0x1408f4e19: sete bl
    rbx = t132;

    // 0x1408f4e26: mov r11, rdx
    r11 = v9775;

    // 0x1408f4e29: xor r11, rax
    r11 = t133;

    // 0x1408f4e2c: imul r11, rax
    r11 = t134;

    // 0x1408f4e30: mov rcx, r11
    rcx = v9958;

    // 0x1408f4e33: shr rcx, 0x3c
    rcx = t135;

    // 0x1408f4e37: mov r14, r11
    r14 = v9958;

    // 0x1408f4e3a: shr r14, 0x20
    r14 = t136;

    // 0x1408f4e3e: shr r14, cl
    r14 = t137;

    // 0x1408f4e41: xor r14, r11
    r14 = t138;

    // 0x1408f4e44: imul r14, rax
    r14 = t139;

    // 0x1408f4e48: xor r14, r13
    r14 = t140;

    // 0x1408f4e5f: mov rax, qword ptr [r12]
    rax = v6690;

    // 0x1408f4e6a: mov rax, qword ptr [r12 + 8]
    rax = v6945;

    // 0x1408f4e73: mov rax, qword ptr [r12 + 0x30]
    rax = v7139;

    // 0x1408f4e7c: mov rax, qword ptr [r12 + 0x48]
    rax = v7235;

    // 0x1408f4e85: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1408f4e8d: mov rax, qword ptr [r12 + 0xe8]
    rax = v7605;

    // 0x1408f4e9c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v7693;

    // 0x1408f4eab: mov rax, qword ptr [r12 + 0x100]
    rax = v7983;

    // 0x1408f4eba: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8888;

    // 0x1408f4ec2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1408f4ece: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1408f4edd: mov rax, qword ptr [r12 + 0x170]
    rax = v8947;

    // 0x1408f4f06: sete al
    rax = t141;

    // 0x1408f4f09: and eax, ebx
    rax = t142;

    // 0x1408f4f0f: imul r15, rax
    r15 = t143;

    // 0x1408f4f13: mov r13, qword ptr [rbp - 0x58]
    r13 = v9445;

    // 0x1408f4f1a: sub rdi, r9
    rdi = v10204;

    // 0x1408f4f1d: add rdi, r15
    rdi = t144;

    // 0x1408f4f20: mov r12, qword ptr [rbp - 0x60]
    r12 = v9215;

    // 0x1408f4f27: add r8, r9
    r8 = v10230;

    // 0x1408f4f2a: mov r15, qword ptr [rbp - 8]
    r15 = v9356;

    // 0x1408f4f32: add r8, rdi
    r8 = v10238;

    // 0x1408f4f3f: mov r10, qword ptr [rbp - 0x38]
    r10 = v9308;

    // 0x1408f4f46: sub rcx, rax
    rcx = t145;

    // 0x1408f4f53: add rdx, rcx
    rdx = t146;

    // 0x1408f4f67: add rcx, rdx
    rcx = v10291;

    // 0x1408f4f7c: mov rax, rsi
    rax = v9511;

    // 0x1408f4f7f: shr rax, 0x28
    rax = t147;

    // 0x1408f4f83: lea rcx, [rsi + 8]
    rcx = t148;

    // 0x1408f4f91: and rcx, rdx
    rcx = t149;

    // 0x1408f4f98: adc eax, 0
    rax = t150;

    // 0x1408f4f9b: shl rax, 0x28
    rax = t151;

    // 0x1408f4f9f: or rax, rcx
    rax = t152;

    // 0x1408f4faf: sub rdx, rax
    rdx = t153;

    // 0x1408f4fb5: imul rdx, rcx
    rdx = v10397;

    // 0x1408f4feb: mov rcx, r14
    rcx = v10078;

    // 0x1408f4ff1: mov rdx, rcx
    rdx = v10459;

    // 0x1408f500a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9202;

    // 0x1408f500e: imul rax, rbx
    rax = v10477;

    // 0x1408f5022: mov rdx, r14
    rdx = v10078;

    // 0x1408f504f: mov r15, qword ptr [rbp - 0x30]
    r15 = v9170;

    // 0x1408f5057: mov r11, r13
    r11 = v10202;

    // 0x1408f505a: mov rsi, r13
    rsi = v10202;

    // 0x1408f5060: sub rsi, rdi
    rsi = v10583;

    // 0x1408f5070: mov r13, qword ptr [rbp - 0x28]
    r13 = v10180;

    // 0x1408f5074: imul r9, r13
    r9 = t154;

    // 0x1408f5078: add r8, r9
    r8 = t155;

    // 0x1408f507e: add rax, rdi
    rax = v10623;

    // 0x1408f5081: mov r9, qword ptr [rbp - 8]
    r9 = v9356;

    // 0x1408f5089: add rax, r8
    rax = v10631;

    // 0x1408f50de: imul rax, rbx
    rax = v10704;

    // 0x1408f5116: mov rsi, r11
    rsi = v10579;

    // 0x1408f511c: sub rsi, rcx
    rsi = v10792;

    // 0x1408f512c: imul rdx, r13
    rdx = t156;

    // 0x1408f5130: add rdi, rdx
    rdi = t157;

    // 0x1408f5136: add rax, rcx
    rax = v10830;

    // 0x1408f513d: add rax, rdi
    rax = v10838;

    // 0x1408f516a: imul rsi, rbx
    rsi = v10886;

    // 0x1408f5181: mov r8, rsi
    r8 = v10898;

    // 0x1408f51af: mov rdi, r15
    rdi = v10573;

    // 0x1408f51b9: sub r11, rcx
    r11 = v10968;

    // 0x1408f51c9: imul rsi, r13
    rsi = t158;

    // 0x1408f51cd: add rdx, rsi
    rdx = t159;

    // 0x1408f51d3: add r8, rcx
    r8 = v11006;

    // 0x1408f51da: add r8, rdx
    r8 = v11014;

    // 0x1408f520b: imul rcx, rbx
    rcx = v11073;

    // 0x1408f520f: mov r15, rbx
    r15 = v10502;

    // 0x1408f5236: mov r12, rdi
    r12 = v10962;

    // 0x1408f5249: sub rdx, rsi
    rdx = v11137;

    // 0x1408f5260: add rcx, rsi
    rcx = v11163;

    // 0x1408f5274: add rdx, rdi
    rdx = v11181;

    // 0x1408f5288: mov r8, qword ptr [rbp - 0x90]
    r8 = v10655;

    // 0x1408f528f: mov rsi, r8
    rsi = v11214;

    // 0x1408f5292: xor rsi, rdx
    rsi = v11212;

    // 0x1408f5299: mov rcx, rsi
    rcx = v11225;

    // 0x1408f52a0: mov rdi, rsi
    rdi = v11225;

    // 0x1408f52b4: mov r10, r8
    r10 = v11214;

    // 0x1408f52b7: xor r10, r9
    r10 = v11254;

    // 0x1408f52be: mov rcx, r10
    rcx = v11265;

    // 0x1408f52c5: mov r11, r10
    r11 = v11265;

    // 0x1408f52e7: mov r9, r8
    r9 = v11214;

    // 0x1408f52ea: xor r9, rsi
    r9 = v11316;

    // 0x1408f52f1: mov rcx, r9
    rcx = v11327;

    // 0x1408f52f8: mov rdx, r9
    rdx = v11327;

    // 0x1408f5316: mov r9, r8
    r9 = v11214;

    // 0x1408f5319: xor r9, rsi
    r9 = v11374;

    // 0x1408f5320: mov rcx, r9
    rcx = v11385;

    // 0x1408f5327: mov r10, r9
    r10 = v11385;

    // 0x1408f537f: mov r10, r8
    r10 = v11214;

    // 0x1408f5382: xor r10, r9
    r10 = v11494;

    // 0x1408f5389: mov rcx, r10
    rcx = v11505;

    // 0x1408f5390: mov r11, r10
    r11 = v11505;

    // 0x1408f53bb: mov r14, rcx
    r14 = v11566;

    // 0x1408f53cc: mov r13, qword ptr [rbp - 0x48]
    r13 = v10065;

    // 0x1408f53d0: mov r9, r13
    r9 = v11588;

    // 0x1408f53da: mov rcx, r9
    rcx = v11599;

    // 0x1408f53e1: mov rdi, r9
    rdi = v11599;

    // 0x1408f53f5: mov r11, r13
    r11 = v11588;

    // 0x1408f53ff: mov rcx, r11
    rcx = v11639;

    // 0x1408f5406: mov rbx, r11
    rbx = v11639;

    // 0x1408f542e: mov r8, rcx
    r8 = v11699;

    // 0x1408f5442: mov r9, r13
    r9 = v11588;

    // 0x1408f544c: mov rcx, r9
    rcx = v11730;

    // 0x1408f5453: mov r10, r9
    r10 = v11730;

    // 0x1408f5474: mov r11, rcx
    r11 = v11779;

    // 0x1408f5488: mov r9, r13
    r9 = v11588;

    // 0x1408f5492: mov rcx, r9
    rcx = v11810;

    // 0x1408f5499: mov r10, r9
    r10 = v11810;

    // 0x1408f54ba: mov r10, rcx
    r10 = v11859;

    // 0x1408f54c8: mov r14, qword ptr [rbp - 0x38]
    r14 = v9308;

    // 0x1408f54e0: sub rsi, rdx
    rsi = v11905;

    // 0x1408f54e3: imul rsi, rcx
    rsi = v11907;

    // 0x1408f54e7: mov rcx, r11
    rcx = v11786;

    // 0x1408f54f7: mov rbx, r9
    rbx = v11942;

    // 0x1408f550b: mov rcx, r13
    rcx = v11955;

    // 0x1408f5512: mov r11, r13
    r11 = v11955;

    // 0x1408f552d: add rsi, rdx
    rsi = v11915;

    // 0x1408f5544: add rdx, rsi
    rdx = v12020;

    // 0x1408f5551: mov r15, qword ptr [rbp - 0x40]
    r15 = v9511;

    // 0x1408f5555: mov rdi, r15
    rdi = v12060;

    // 0x1408f5558: xor rdi, rsi
    rdi = t160;

    // 0x1408f555b: imul rdi, rsi
    rdi = t161;

    // 0x1408f555f: mov rcx, rdi
    rcx = v12071;

    // 0x1408f5562: shr rcx, 0x3c
    rcx = t162;

    // 0x1408f5566: mov r9, rdi
    r9 = v12071;

    // 0x1408f5569: shr r9, 0x20
    r9 = t163;

    // 0x1408f556d: shr r9, cl
    r9 = t164;

    // 0x1408f5570: xor r9, rdi
    r9 = t165;

    // 0x1408f557d: mov r11, r15
    r11 = v12060;

    // 0x1408f5580: xor r11, r10
    r11 = t166;

    // 0x1408f5583: imul r11, r10
    r11 = t167;

    // 0x1408f5587: mov rcx, r11
    rcx = v12118;

    // 0x1408f558a: shr rcx, 0x3c
    rcx = t168;

    // 0x1408f558e: mov rdi, r11
    rdi = v12118;

    // 0x1408f5591: shr rdi, 0x20
    rdi = t169;

    // 0x1408f5595: shr rdi, cl
    rdi = t170;

    // 0x1408f5598: imul r9, rsi
    r9 = t171;

    // 0x1408f559c: xor rdi, r11
    rdi = t172;

    // 0x1408f559f: imul rdi, r10
    rdi = t173;

    // 0x1408f55a3: xor rdi, r9
    rdi = t174;

    // 0x1408f55b0: mov r10, r15
    r10 = v12060;

    // 0x1408f55b3: xor r10, rsi
    r10 = t175;

    // 0x1408f55b6: imul r10, rsi
    r10 = t176;

    // 0x1408f55ba: mov rcx, r10
    rcx = v12180;

    // 0x1408f55bd: shr rcx, 0x3c
    rcx = t177;

    // 0x1408f55c1: mov r11, r10
    r11 = v12180;

    // 0x1408f55c4: shr r11, 0x20
    r11 = t178;

    // 0x1408f55c8: shr r11, cl
    r11 = t179;

    // 0x1408f55d5: xor rcx, rdi
    rcx = t180;

    // 0x1408f55d8: xor r11, r10
    r11 = t181;

    // 0x1408f55db: imul r11, rsi
    r11 = t182;

    // 0x1408f55df: xor r11, r9
    r11 = t183;

    // 0x1408f55ec: xor rsi, r11
    rsi = t184;

    // 0x1408f55ef: or rsi, rcx
    rsi = t185;

    // 0x1408f55fc: mov r10, r15
    r10 = v12060;

    // 0x1408f55ff: xor r10, rdi
    r10 = t186;

    // 0x1408f5602: imul r10, rdi
    r10 = t187;

    // 0x1408f5606: mov rcx, r10
    rcx = v12263;

    // 0x1408f5609: shr rcx, 0x3c
    rcx = t188;

    // 0x1408f560d: mov r11, r10
    r11 = v12263;

    // 0x1408f5610: shr r11, 0x20
    r11 = t189;

    // 0x1408f5614: shr r11, cl
    r11 = t190;

    // 0x1408f5617: xor r11, r10
    r11 = t191;

    // 0x1408f561a: imul r11, rdi
    r11 = t192;

    // 0x1408f561e: xor r11, r9
    r11 = t193;

    // 0x1408f562b: xor rcx, r11
    rcx = t194;

    // 0x1408f562e: mov r10, r12
    r10 = v11126;

    // 0x1408f5650: or rcx, rsi
    rcx = t195;

    // 0x1408f5667: sete r8b
    r8 = t196;

    // 0x1408f567c: mov r10, r15
    r10 = v12060;

    // 0x1408f567f: xor r10, rax
    r10 = t197;

    // 0x1408f5682: imul r10, rax
    r10 = t198;

    // 0x1408f5686: mov rcx, r10
    rcx = v12401;

    // 0x1408f5689: shr rcx, 0x3c
    rcx = t199;

    // 0x1408f568d: mov rsi, r10
    rsi = v12401;

    // 0x1408f5690: shr rsi, 0x20
    rsi = t200;

    // 0x1408f5694: shr rsi, cl
    rsi = t201;

    // 0x1408f5697: xor rsi, r10
    rsi = t202;

    // 0x1408f569a: imul rsi, rax
    rsi = t203;

    // 0x1408f569e: xor rsi, r9
    rsi = t204;

    // 0x1408f56a1: sub rsi, rdx
    rsi = t205;

    // 0x1408f56a4: sub rsi, rdi
    rsi = v12448;

    // 0x1408f56b1: add r9, rsi
    r9 = t206;

    // 0x1408f56be: mov r15, r11
    r15 = v12366;

    // 0x1408f56c1: mov rax, r11
    rax = v12366;

    // 0x1408f56c4: xor rax, r10
    rax = v12474;

    // 0x1408f56cb: mov rcx, rax
    rcx = v12487;

    // 0x1408f56d2: mov rsi, rax
    rsi = v12487;

    // 0x1408f56e9: mov rbx, r15
    rbx = v12476;

    // 0x1408f56ec: xor rbx, r11
    rbx = v12523;

    // 0x1408f56f3: mov rcx, rbx
    rcx = v12534;

    // 0x1408f56fa: mov rax, rbx
    rax = v12534;

    // 0x1408f571c: mov r11, r15
    r11 = v12476;

    // 0x1408f5723: xor r11, r10
    r11 = v12585;

    // 0x1408f572a: mov rcx, r11
    rcx = v12607;

    // 0x1408f5731: mov rbx, r11
    rbx = v12607;

    // 0x1408f576c: mov r11, r15
    r11 = v12476;

    // 0x1408f576f: xor r11, r10
    r11 = v12679;

    // 0x1408f5776: mov rcx, r11
    rcx = v12690;

    // 0x1408f577d: mov rbx, r11
    rbx = v12690;

    // 0x1408f57ac: lea rsi, [rdx + rdi]
    rsi = v12050;

    // 0x1408f57bd: sub rax, r9
    rax = v12770;

    // 0x1408f57c0: mov rcx, qword ptr [rbp - 8]
    rcx = v9356;

    // 0x1408f57c7: mov r15, qword ptr [rbp - 0x28]
    r15 = v10180;

    // 0x1408f57dc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9775;

    // 0x1408f57e3: xor r11, r10
    r11 = t207;

    // 0x1408f57e6: imul r11, r10
    r11 = t208;

    // 0x1408f57ea: mov rcx, r11
    rcx = v12826;

    // 0x1408f57ed: shr rcx, 0x3c
    rcx = t209;

    // 0x1408f57f1: mov rbx, r11
    rbx = v12826;

    // 0x1408f57f4: shr rbx, 0x20
    rbx = t210;

    // 0x1408f57f8: shr rbx, cl
    rbx = t211;

    // 0x1408f57fb: xor rbx, r11
    rbx = t212;

    // 0x1408f57fe: imul rbx, r10
    rbx = t213;

    // 0x1408f5802: xor rbx, qword ptr [rbp - 0x78]
    rbx = t214;

    // 0x1408f5806: sub rbx, rsi
    rbx = t215;

    // 0x1408f5811: sub rbx, r9
    rbx = v12873;

    // 0x1408f5814: sub rbx, rax
    rbx = v12896;

    // 0x1408f5821: add rcx, rbx
    rcx = t216;

    // 0x1408f582b: add rdx, rdi
    rdx = v12922;

    // 0x1408f582e: add rdx, r9
    rdx = v12930;

    // 0x1408f5831: add rdx, rax
    rdx = v12938;

    // 0x1408f5845: add rax, rcx
    rax = v12956;

    // 0x1408f584c: mov r11, qword ptr [rbp - 0x50]
    r11 = v10039;

    // 0x1408f5850: mov r12, qword ptr [rbp - 0x90]
    r12 = v10655;

    // 0x1408f5857: sub r11, r12
    r11 = v12987;

    // 0x1408f585a: mov r15, qword ptr [rbp - 0x60]
    r15 = v11566;

    // 0x1408f585e: mov rdx, r15
    rdx = v12999;

    // 0x1408f586e: mov r8, r12
    r8 = v12989;

    // 0x1408f5878: sub r8, rax
    r8 = v13026;

    // 0x1408f5880: add rdx, r8
    rdx = v13043;

    // 0x1408f5883: sub r11, rdx
    r11 = v12991;

    // 0x1408f588f: mov rdx, r12
    rdx = v12989;

    // 0x1408f5895: mov rsi, r11
    rsi = v13055;

    // 0x1408f5898: mov r10, qword ptr [rbp - 0x18]
    r10 = v11984;

    // 0x1408f58a0: sub rdx, rax
    rdx = v13082;

    // 0x1408f58a3: sub rdx, r8
    rdx = v13097;

    // 0x1408f58af: mov rdi, r12
    rdi = v12989;

    // 0x1408f58b5: sub rdx, rsi
    rdx = v13105;

    // 0x1408f58b8: mov r9, qword ptr [rbp - 0x10]
    r9 = v12340;

    // 0x1408f58c0: sub rdi, rax
    rdi = v13132;

    // 0x1408f58c3: sub rdi, r8
    rdi = v13153;

    // 0x1408f58c6: sub rdi, rsi
    rdi = v13161;

    // 0x1408f58cd: sub rdi, rdx
    rdi = v13169;

    // 0x1408f58d0: add r8, rax
    r8 = v13033;

    // 0x1408f58d3: mov rax, r11
    rax = v13055;

    // 0x1408f58d6: sub rax, rcx
    rax = v13195;

    // 0x1408f58d9: add r8, rcx
    r8 = v13177;

    // 0x1408f58dc: or r13, qword ptr [rbp - 0x30]
    r13 = v12372;

    // 0x1408f58e4: mov r11, r13
    r11 = v13213;

    // 0x1408f58eb: sub rdi, rax
    rdi = v13179;

    // 0x1408f58ee: add r8, rax
    r8 = v13220;

    // 0x1408f58f1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12797;

    // 0x1408f58f9: add r8, rdi
    r8 = v13255;

    // 0x1408f5900: mov r13, qword ptr [rbp - 0x58]
    r13 = v12476;

    // 0x1408f5904: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10052;

    // 0x1408f5908: sub rsi, r13
    rsi = v13280;

    // 0x1408f590b: mov rax, r15
    rax = v12999;

    // 0x1408f5912: mov rdx, qword ptr [rbp - 0x80]
    rdx = v10121;

    // 0x1408f5916: sub rdx, r13
    rdx = v13296;

    // 0x1408f5919: sub rdx, rax
    rdx = v13298;

    // 0x1408f591c: sub rsi, rax
    rsi = v13282;

    // 0x1408f591f: add rax, r13
    rax = v13278;

    // 0x1408f5922: mov rcx, rdx
    rcx = v13306;

    // 0x1408f5925: imul rcx, qword ptr [rbp - 0x20]
    rcx = v13330;

    // 0x1408f592a: add rax, rcx
    rax = v13332;

    // 0x1408f592d: sub rsi, rcx
    rsi = t217;

    // 0x1408f5930: sub rdx, rcx
    rdx = t218;

    // 0x1408f5933: mov rcx, rsi
    rcx = v13344;

    // 0x1408f593a: add rax, rcx
    rax = v13336;

    // 0x1408f593d: sub rdx, rcx
    rdx = v13352;

    // 0x1408f5940: sub rsi, rcx
    rsi = v13344;

    // 0x1408f5943: mov rcx, rdx
    rcx = v13374;

    // 0x1408f5946: mov r14, rdx
    r14 = v13374;

    // 0x1408f594d: add rax, rcx
    rax = v13366;

    // 0x1408f5950: sub rsi, rcx
    rsi = v13382;

    // 0x1408f5953: sub r14, rcx
    r14 = v13392;

    // 0x1408f595a: add rax, rsi
    rax = v13398;

    // 0x1408f595d: mov rcx, r14
    rcx = v13414;

    // 0x1408f5960: sub rcx, rsi
    rcx = v13434;

    // 0x1408f5967: add rcx, rax
    rcx = v13426;

    // 0x1408f5978: mov r8, qword ptr [rbp - 0x38]
    r8 = v9308;

    // 0x1408f597f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10065;

    // 0x1408f5997: add rdx, rcx
    rdx = v13478;

    // 0x1408f599e: mov r11, r12
    r11 = v12989;

    // 0x1408f59a1: mov rcx, r12
    rcx = v12989;

    // 0x1408f59a4: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10134;

    // 0x1408f59ab: or rcx, r12
    rcx = v13525;

    // 0x1408f59ae: lea r10, [r11 + r12]
    r10 = v13525;

    // 0x1408f59b2: mov rax, r10
    rax = v13534;

    // 0x1408f59b8: mov rdx, r12
    rdx = v13525;

    // 0x1408f59bb: shr rdx, 0x28
    rdx = t219;

    // 0x1408f59bf: mov rsi, r11
    rsi = v13521;

    // 0x1408f59c6: lea ecx, [rsi + rdx]
    rcx = t220;

    // 0x1408f59c9: or esi, edx
    rsi = t221;

    // 0x1408f59cb: mov rdx, r11
    rdx = v13521;

    // 0x1408f59db: mov r9, r12
    r9 = v13525;

    // 0x1408f59de: and r9, rdi
    r9 = t222;

    // 0x1408f59e1: and rax, rdi
    rax = t223;

    // 0x1408f59ea: sbb ecx, esi
    rcx = t224;

    // 0x1408f59ef: mov r15d, ecx
    r15 = t224;

    // 0x1408f59f2: adc r15d, 0
    r15 = t225;

    // 0x1408f59fb: shl r15, 0x28
    r15 = t226;

    // 0x1408f59ff: or r15, r10
    r15 = v13649;

    // 0x1408f5a02: mov r14, qword ptr [rbp - 0x88]
    r14 = v10080;

    // 0x1408f5a09: sub r14, r15
    r14 = t227;

    // 0x1408f5a14: or r13, qword ptr [rbp - 0xa0]
    r13 = v9234;

    // 0x1408f5a1b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v11984;

    // 0x1408f5a1f: or rdi, r13
    rdi = v13682;

    // 0x1408f5a26: mov rsi, r14
    rsi = v13665;

    // 0x1408f5a2d: add r15, rsi
    r15 = v13656;

    // 0x1408f5a33: adc ecx, 0
    rcx = t228;

    // 0x1408f5a40: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11026;

    // 0x1408f5a44: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v11193;

    // 0x1408f5a4f: shl rcx, 0x28
    rcx = t229;

    // 0x1408f5a53: sub r10, r15
    r10 = t230;

    // 0x1408f5a56: add r10, rcx
    r10 = t231;

    // 0x1408f5a5e: add rsi, r10
    rsi = v13780;

    // 0x1408f5a61: sub r14, rsi
    r14 = v13665;

    // 0x1408f5a64: mov rsi, r11
    rsi = v13521;

    // 0x1408f5a69: or eax, r12d
    rax = t232;

    // 0x1408f5a6c: lea r9d, [r11 + r12]
    r9 = t233;

    // 0x1408f5a70: mov edi, r9d
    rdi = t233;

    // 0x1408f5a76: mov rcx, r14
    rcx = v13792;

    // 0x1408f5a85: lea rax, [r15 + r10]
    rax = v13715;

    // 0x1408f5a89: add rax, rcx
    rax = v13842;

    // 0x1408f5a99: and edi, ecx
    rdi = t234;

    // 0x1408f5a9e: mov r8, r11
    r8 = v13521;

    // 0x1408f5aab: mov rdx, r12
    rdx = v13525;

    // 0x1408f5aae: shr rdx, 0x1c
    rdx = t235;

    // 0x1408f5ab2: lea ebx, [r8 + rdx]
    rbx = t236;

    // 0x1408f5ab6: or r8d, edx
    r8 = t237;

    // 0x1408f5abd: seta cl
    rcx = t238;

    // 0x1408f5ac5: seta al
    rax = t239;

    // 0x1408f5ac8: add ebx, ecx
    rbx = t240;

    // 0x1408f5aca: mov edi, ebx
    rdi = t240;

    // 0x1408f5acc: sub ebx, r8d
    rbx = t241;

    // 0x1408f5acf: sub ebx, eax
    rbx = t242;

    // 0x1408f5ad1: mov r11d, ebx
    r11 = t242;

    // 0x1408f5ad4: shl rbx, 0x1c
    rbx = t243;

    // 0x1408f5ad8: or r9, rbx
    r9 = v13992;

    // 0x1408f5ae0: and edi, ebx
    rdi = t244;

    // 0x1408f5ae2: and r11d, ebx
    r11 = t245;

    // 0x1408f5ae5: shr r12, 0x38
    r12 = t246;

    // 0x1408f5aef: or bl, r12b
    rbx = t247;

    // 0x1408f5af5: seta r14b
    r14 = t248;

    // 0x1408f5af9: add edx, ecx
    rdx = t249;

    // 0x1408f5b01: sete dl
    rdx = t250;

    // 0x1408f5b04: and cl, dl
    rcx = t251;

    // 0x1408f5b06: or cl, r14b
    rcx = t252;

    // 0x1408f5b0c: seta dl
    rdx = t253;

    // 0x1408f5b0f: add r8d, eax
    r8 = t254;

    // 0x1408f5b12: neg r8d
    r8 = t255;

    // 0x1408f5b1c: sete dil
    rdi = t256;

    // 0x1408f5b20: add sil, r12b
    rsi = t247;

    // 0x1408f5b23: add sil, cl
    rsi = t257;

    // 0x1408f5b26: and al, dil
    rax = t258;

    // 0x1408f5b29: or al, dl
    rax = t259;

    // 0x1408f5b2b: add al, bl
    rax = t260;

    // 0x1408f5b2d: sub sil, al
    rsi = t261;

    // 0x1408f5b3a: and r8, r9
    r8 = t262;

    // 0x1408f5b3d: sub r8, r15
    r8 = t263;

    // 0x1408f5b40: sub r8, r10
    r8 = v14181;

    // 0x1408f5b43: movzx eax, sil
    rax = t264;

    // 0x1408f5b47: shl rax, 0x38
    rax = t265;

    // 0x1408f5b4b: add r8, rax
    r8 = t266;

    // 0x1408f5b4e: sub r8, qword ptr [rbp - 0x88]
    r8 = v14208;

    // 0x1408f5b55: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12797;

    // 0x1408f5b5d: add r8, qword ptr [rbp - 0x70]
    r8 = v13844;

    // 0x1408f5b61: mov r11, qword ptr [rbp - 0x30]
    r11 = v12372;

    // 0x1408f5b65: or r11, qword ptr [rbp - 0x10]
    r11 = v12340;

    // 0x1408f5b69: mov rax, qword ptr [rbp - 0x20]
    rax = v11887;

    // 0x1408f5b6d: or rax, qword ptr [rbp - 0x18]
    rax = v14247;

    // 0x1408f5b71: or rax, r11
    rax = v14249;

    // 0x1408f5b74: or rax, rcx
    rax = v14256;

    // 0x1408f5b77: mov r9, qword ptr [rbp - 0x40]
    r9 = v12788;

    // 0x1408f5b7b: or rax, r9
    rax = v14263;

    // 0x1408f5b88: imul rcx, rax
    rcx = v14279;

    // 0x1408f5ba1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11859;

    // 0x1408f5bbd: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9481;

    // 0x1408f5bc4: imul rcx, rdi
    rcx = t267;

    // 0x1408f5bd2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9234;

    // 0x1408f5be3: or r13, r11
    r13 = v14240;

    // 0x1408f5be6: mov rsi, rdi
    rsi = v14312;

    // 0x1408f5bff: add r14, rcx
    r14 = v14314;

    // 0x1408f5c02: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9308;

    // 0x1408f5c0c: add ecx, esi
    rcx = t268;

    // 0x1408f5c0e: add ecx, 0x2dc71c5c
    rcx = t269;

    // 0x1408f5c1e: imul rdx, rcx
    rdx = t270;

    // 0x1408f5c26: imul rdi, rsi
    rdi = t271;

    // 0x1408f5c2a: add r13, rdi
    r13 = v14411;

    // 0x1408f5c2d: add rdx, r13
    rdx = t272;

    // 0x1408f5c3e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v9775;

    // 0x1408f5c45: mov rdi, r10
    rdi = v14437;

    // 0x1408f5c48: xor rdi, rax
    rdi = t273;

    // 0x1408f5c4b: imul rdi, rax
    rdi = t274;

    // 0x1408f5c4f: mov rcx, rdi
    rcx = v14448;

    // 0x1408f5c52: shr rcx, 0x3c
    rcx = t275;

    // 0x1408f5c56: mov r9, rdi
    r9 = v14448;

    // 0x1408f5c59: shr r9, 0x20
    r9 = t276;

    // 0x1408f5c5d: shr r9, cl
    r9 = t277;

    // 0x1408f5c60: add r14, rdx
    r14 = v14366;

    // 0x1408f5c63: sub r13, rdx
    r13 = v14415;

    // 0x1408f5c66: xor edi, r9d
    rdi = t278;

    // 0x1408f5c69: imul eax, edi
    rax = t279;

    // 0x1408f5c76: mov r9, r10
    r9 = v14437;

    // 0x1408f5c79: xor r9, rdx
    r9 = t280;

    // 0x1408f5c7c: imul r9, rdx
    r9 = t281;

    // 0x1408f5c80: mov rcx, r9
    rcx = v14517;

    // 0x1408f5c83: shr rcx, 0x3c
    rcx = t282;

    // 0x1408f5c87: mov rdi, r9
    rdi = v14517;

    // 0x1408f5c8a: shr rdi, 0x20
    rdi = t283;

    // 0x1408f5c8e: shr rdi, cl
    rdi = t284;

    // 0x1408f5c91: xor r9d, edi
    r9 = t285;

    // 0x1408f5c94: imul edx, r9d
    rdx = t286;

    // 0x1408f5c98: xor edx, eax
    rdx = t287;

    // 0x1408f5c9a: mov rdi, rsi
    rdi = v14352;

    // 0x1408f5c9d: mov r9d, edi
    r9 = t288;

    // 0x1408f5ca5: and r9d, eax
    r9 = t289;

    // 0x1408f5ca8: xor edx, 0x32a1ba07
    rdx = t290;

    // 0x1408f5cae: lea r10d, [rdx + rsi]
    r10 = t291;

    // 0x1408f5cb2: add r10d, 0xb5901c7d
    r10 = t292;

    // 0x1408f5cb9: mov ecx, edx
    rcx = t290;

    // 0x1408f5cbb: add ecx, 0xb5901c7d
    rcx = t293;

    // 0x1408f5cc6: and r10d, edx
    r10 = t294;

    // 0x1408f5cc9: mov eax, edi
    rax = t295;

    // 0x1408f5ccb: mov r12, rsi
    r12 = v14352;

    // 0x1408f5cce: shr eax, 0xe
    rax = t296;

    // 0x1408f5cd1: mov ebx, eax
    rbx = t296;

    // 0x1408f5cd3: and ebx, edx
    rbx = t297;

    // 0x1408f5cda: mov edi, ecx
    rdi = t293;

    // 0x1408f5cdc: shr edi, 0xe
    rdi = t298;

    // 0x1408f5ce5: seta dl
    rdx = t299;

    // 0x1408f5ce8: add edi, edx
    rdi = t300;

    // 0x1408f5cea: add eax, edi
    rax = t301;

    // 0x1408f5cec: and esi, eax
    rsi = t302;

    // 0x1408f5cee: shl eax, 0xe
    rax = t303;

    // 0x1408f5cf1: or eax, r10d
    rax = t304;

    // 0x1408f5cf4: shr r12d, 0x1c
    r12 = t305;

    // 0x1408f5cf8: shr ecx, 0x1c
    rcx = t306;

    // 0x1408f5cfb: add cl, r12b
    rcx = t307;

    // 0x1408f5d01: mov r12, qword ptr [rbp - 0xf0]
    r12 = v9091;

    // 0x1408f5d08: mov rsi, qword ptr [rbp - 8]
    rsi = v12968;

    // 0x1408f5d10: mov rsi, qword ptr [rbp - 0x78]
    rsi = v13259;

    // 0x1408f5d19: mov rsi, qword ptr [rbp - 0x80]
    rsi = v13448;

    // 0x1408f5d22: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13502;

    // 0x1408f5d3b: seta bl
    rbx = t308;

    // 0x1408f5d44: sete dil
    rdi = t309;

    // 0x1408f5d48: and dl, dil
    rdx = t310;

    // 0x1408f5d4b: or dl, bl
    rdx = t311;

    // 0x1408f5d4d: add dl, cl
    rdx = t312;

    // 0x1408f5d54: and eax, ecx
    rax = t313;

    // 0x1408f5d56: movzx ecx, dl
    rcx = t314;

    // 0x1408f5d59: shl ecx, 0x1c
    rcx = t315;

    // 0x1408f5d5c: or eax, ecx
    rax = t316;

    // 0x1408f5d5e: add rax, r13
    rax = t317;

    // 0x1408f5d61: mov r15, qword ptr [rbp - 0x28]
    r15 = v12797;

    // 0x1408f5d69: add rax, r14
    rax = v14477;

    // 0x1408f5d74: or r11, qword ptr [rbp - 0x68]
    r11 = v13691;

    // 0x1408f5d78: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10162;

    // 0x1408f5d7f: mov rax, qword ptr [rbp - 0x108]
    rax = v10106;

    // 0x1408f5d86: sub rax, rcx
    rax = v14930;

    // 0x1408f5d89: mov r13, qword ptr [rbp - 0x40]
    r13 = v12788;

    // 0x1408f5d8d: or r11, r13
    r11 = v14940;

    // 0x1408f5d9e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9308;

    // 0x1408f5da5: sub rax, rcx
    rax = v14957;

    // 0x1408f5da8: add rcx, r11
    rcx = v14949;

    // 0x1408f5dab: sub rax, r11
    rax = v14964;

    // 0x1408f5dbf: add rdx, rcx
    rdx = v14972;

    // 0x1408f5dd7: mov r8, qword ptr [rbp - 0x110]
    r8 = v10147;

    // 0x1408f5dde: sub r8, rcx
    r8 = t318;

    // 0x1408f5deb: lea rax, [r8 + rsi]
    rax = t319;

    // 0x1408f5def: mov r11, qword ptr [rbp - 0x60]
    r11 = v11566;

    // 0x1408f5df7: mov r9, qword ptr [rbp - 0x58]
    r9 = v12476;

    // 0x1408f5dfe: sub r9, rax
    r9 = v15052;

    // 0x1408f5e05: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11887;

    // 0x1408f5e09: imul rdx, rbx
    rdx = v15068;

    // 0x1408f5e0d: sub r8, rax
    r8 = v15032;

    // 0x1408f5e10: sub r8, rdx
    r8 = t320;

    // 0x1408f5e13: add r8, rsi
    r8 = t321;

    // 0x1408f5e16: mov rdi, r8
    rdi = v15092;

    // 0x1408f5e19: mov r14, qword ptr [rbp - 0x18]
    r14 = v11984;

    // 0x1408f5e24: sub r9, rdi
    r9 = v15108;

    // 0x1408f5e2a: mov rsi, r9
    rsi = v15124;

    // 0x1408f5e2d: mov r10, r9
    r10 = v15124;

    // 0x1408f5e30: mov r9, qword ptr [rbp - 0x10]
    r9 = v12340;

    // 0x1408f5e38: sub r8, rdi
    r8 = v15092;

    // 0x1408f5e3b: sub r8, rsi
    r8 = v15142;

    // 0x1408f5e43: add rax, rcx
    rax = v15023;

    // 0x1408f5e49: add rax, rdi
    rax = v15170;

    // 0x1408f5e4c: sub r10, rsi
    r10 = v15134;

    // 0x1408f5e4f: add rax, rsi
    rax = v15178;

    // 0x1408f5e52: sub r10, r8
    r10 = v15186;

    // 0x1408f5e55: add rax, r8
    rax = v15194;

    // 0x1408f5e69: add rcx, r10
    rcx = v15228;

    // 0x1408f5e7e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v11450;

    // 0x1408f5e8f: mov rdx, rcx
    rdx = v15263;

    // 0x1408f5ea3: add rcx, rax
    rcx = v15275;

    // 0x1408f5ed4: add rcx, rdx
    rcx = v15318;

    // 0x1408f5ed7: imul rcx, rbx
    rcx = v15320;

    // 0x1408f5eef: sub rdx, rsi
    rdx = v15332;

    // 0x1408f5f03: sub rdx, rdi
    rdx = v15354;

    // 0x1408f5f18: sub rdx, r8
    rdx = v15376;

    // 0x1408f5f2c: sub rdx, r9
    rdx = v15398;

    // 0x1408f5f40: add rax, qword ptr [rbp - 0x98]
    rax = v10078;

    // 0x1408f5f4a: add rax, rsi
    rax = v15450;

    // 0x1408f5f4d: add rax, rdi
    rax = v15458;

    // 0x1408f5f50: add rax, r8
    rax = v15466;

    // 0x1408f5f53: add rax, r9
    rax = v15474;

    // 0x1408f5f56: add rax, r10
    rax = v15482;

    // 0x1408f5f71: pop rbp
    rbp = v9101;

    // 0x1403f8151: mov rsp, r12
    rsp = v14749;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14764;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14777;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14790;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7314;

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
    r9 = v14230;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14295;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14902;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15002;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8888;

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
    rdx = v15232;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15548;

    // 0x14014ff7b: mov rax, rcx
    rax = v15542;

    // 0x14014ff88: mov r10, rsi
    r10 = v15676;

    // 0x14014ff8b: imul r10, r8
    r10 = t322;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15684;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t323;

    // 0x14014ff96: mov rcx, r10
    rcx = v15684;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t324;

    // 0x14014ff9d: shr rbx, cl
    rbx = t325;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15598;

    // 0x14014ffa3: xor rbx, r10
    rbx = t326;

    // 0x14014ffa6: imul rbx, r8
    rbx = t327;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t328;

    // 0x14014ffb1: or rax, r9
    rax = v15572;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t329;

    // 0x14014ffc9: neg rcx
    rcx = t330;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t331;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t332;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t333;

    // 0x14014fff8: imul rdx, rbx
    rdx = t334;

    // 0x140150003: sub r9, rdx
    r9 = t335;

    // 0x140150006: mov rdx, rax
    rdx = v15740;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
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
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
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
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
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
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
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
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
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
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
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
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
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

    // 0x140432ac1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425fa4a9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425fa4ba: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141123e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141123ec3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x141123f6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x141123fbd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141123fce: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3126;

    // 0x141123fe0: cmp r13, r9
    *(bytes<0>*)<sym> = 0x3773626dbee1ab79;

    // 0x141123ff4: cmp r13, r9
    *(bytes<0>*)<sym> = 0x3773626dbee1ab7a;

    // 0x141123ffb: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3179;

    // 0x141124009: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1411240b7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x141124127: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141124134: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3562;

    // 0x141124151: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe14b061a220d1f87;

    // 0x141124165: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe14b061a220d1f88;

    // 0x14112416c: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3512;

    // 0x141124176: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3632;

    // 0x141124181: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t420;
    *(uint8_t*)0x7fff001fed46 = t421;
    *(uint8_t*)0x7fff001fed45 = t422;
    *(uint8_t*)0x7fff001fed44 = t423;
    *(uint8_t*)0x7fff001fed43 = t424;
    *(uint8_t*)0x7fff001fed42 = t425;
    *(uint8_t*)0x7fff001fed41 = t426;
    *(uint64_t*)0x7fff001fed40 = v3645;

    // 0x14112418c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t427;
    *(uint8_t*)0x7fff001fed9e = t428;
    *(uint8_t*)0x7fff001fed9d = t429;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint8_t*)0x7fff001fed9b = t431;
    *(uint8_t*)0x7fff001fed9a = t432;
    *(uint8_t*)0x7fff001fed99 = t433;
    *(uint64_t*)0x7fff001fed98 = v3658;

    // 0x141124197: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3671;

    // 0x14112419f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t434;
    *(uint8_t*)0x7fff001fed2e = t435;
    *(uint8_t*)0x7fff001fed2d = t436;
    *(uint8_t*)0x7fff001fed2c = t437;
    *(uint8_t*)0x7fff001fed2b = t438;
    *(uint8_t*)0x7fff001fed2a = t439;
    *(uint8_t*)0x7fff001fed29 = t440;
    *(uint64_t*)0x7fff001fed28 = v3684;

    // 0x1411241ad: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x1411241bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t441;
    *(uint8_t*)0x7fff001fed96 = t442;
    *(uint8_t*)0x7fff001fed95 = t443;
    *(uint8_t*)0x7fff001fed94 = t444;
    *(uint8_t*)0x7fff001fed93 = t445;
    *(uint8_t*)0x7fff001fed92 = t446;
    *(uint8_t*)0x7fff001fed91 = t447;
    *(uint64_t*)0x7fff001fed90 = v3710;

    // 0x1411241c9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t448;
    *(uint8_t*)0x7fff001fed86 = t449;
    *(uint8_t*)0x7fff001fed85 = t450;
    *(uint8_t*)0x7fff001fed84 = t451;
    *(uint8_t*)0x7fff001fed83 = t452;
    *(uint8_t*)0x7fff001fed82 = t453;
    *(uint8_t*)0x7fff001fed81 = t454;
    *(uint64_t*)0x7fff001fed80 = v3723;

    // 0x1411241d7: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t455;
    *(uint8_t*)0x7fff001fed8e = t456;
    *(uint8_t*)0x7fff001fed8d = t457;
    *(uint8_t*)0x7fff001fed8c = t458;
    *(uint8_t*)0x7fff001fed8b = t459;
    *(uint8_t*)0x7fff001fed8a = t460;
    *(uint8_t*)0x7fff001fed89 = t461;
    *(uint64_t*)0x7fff001fed88 = v3736;

    // 0x1411241e5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t462;
    *(uint8_t*)0x7fff001fed0e = t463;
    *(uint8_t*)0x7fff001fed0d = t464;
    *(uint8_t*)0x7fff001fed0c = t465;
    *(uint8_t*)0x7fff001fed0b = t466;
    *(uint8_t*)0x7fff001fed0a = t467;
    *(uint8_t*)0x7fff001fed09 = t468;
    *(uint64_t*)0x7fff001fed08 = v3749;

    // 0x1411241f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t469;
    *(uint8_t*)0x7fff001fed36 = t470;
    *(uint8_t*)0x7fff001fed35 = t471;
    *(uint8_t*)0x7fff001fed34 = t472;
    *(uint8_t*)0x7fff001fed33 = t473;
    *(uint8_t*)0x7fff001fed32 = t474;
    *(uint8_t*)0x7fff001fed31 = t475;
    *(uint64_t*)0x7fff001fed30 = v3762;

    // 0x141124201: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t476;
    *(uint8_t*)0x7fff001fed26 = t477;
    *(uint8_t*)0x7fff001fed25 = t478;
    *(uint8_t*)0x7fff001fed24 = t479;
    *(uint8_t*)0x7fff001fed23 = t480;
    *(uint8_t*)0x7fff001fed22 = t481;
    *(uint8_t*)0x7fff001fed21 = t482;
    *(uint64_t*)0x7fff001fed20 = v3775;

    // 0x14112420f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t483;
    *(uint8_t*)0x7fff001fedbe = t484;
    *(uint8_t*)0x7fff001fedbd = t485;
    *(uint8_t*)0x7fff001fedbc = t486;
    *(uint8_t*)0x7fff001fedbb = t487;
    *(uint8_t*)0x7fff001fedba = t488;
    *(uint8_t*)0x7fff001fedb9 = t489;
    *(uint64_t*)0x7fff001fedb8 = v3788;

    // 0x14112421d: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fecff = t455;
    *(uint8_t*)0x7fff001fecfe = t456;
    *(uint8_t*)0x7fff001fecfd = t457;
    *(uint8_t*)0x7fff001fecfc = t458;
    *(uint8_t*)0x7fff001fecfb = t459;
    *(uint8_t*)0x7fff001fecfa = t460;
    *(uint8_t*)0x7fff001fecf9 = t461;
    *(uint64_t*)0x7fff001fecf8 = v3736;

    // 0x1411242d8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3961;

    // 0x141124339: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112434a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4165;

    // 0x141124378: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141124394: cmp r9, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411243c0: mov dword ptr [rdx + r12], ecx
    *(uint8_t*)0x7fff001fecfb = 0xcb;
    *(uint8_t*)0x7fff001fecfa = 0xb4;
    *(uint8_t*)0x7fff001fecf9 = 0xbb;
    *(uint32_t*)0x7fff001fecf8 = 0xcbb4bb08;

    // 0x1411244b9: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4316;

    // 0x1411245ec: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3619;

    // 0x141124633: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5036;

    // 0x1411246ec: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x1411246f3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5256;

    // 0x1411246fd: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v5276;

    // 0x14112472b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t490;
    *(uint8_t*)0x7fff001fed1e = t491;
    *(uint8_t*)0x7fff001fed1d = t492;
    *(uint8_t*)0x7fff001fed1c = t493;
    *(uint8_t*)0x7fff001fed1b = t494;
    *(uint8_t*)0x7fff001fed1a = t495;
    *(uint8_t*)0x7fff001fed19 = t496;
    *(uint64_t*)0x7fff001fed18 = v5321;

    // 0x141124735: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t497;
    *(uint8_t*)0x7fff001fed3e = t498;
    *(uint8_t*)0x7fff001fed3d = t499;
    *(uint8_t*)0x7fff001fed3c = t500;
    *(uint8_t*)0x7fff001fed3b = t501;
    *(uint8_t*)0x7fff001fed3a = t502;
    *(uint8_t*)0x7fff001fed39 = t503;
    *(uint64_t*)0x7fff001fed38 = v5336;

    // 0x14112473f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t504;
    *(uint8_t*)0x7fff001fee1e = t505;
    *(uint8_t*)0x7fff001fee1d = t506;
    *(uint8_t*)0x7fff001fee1c = t507;
    *(uint8_t*)0x7fff001fee1b = t508;
    *(uint8_t*)0x7fff001fee1a = t509;
    *(uint8_t*)0x7fff001fee19 = t510;
    *(uint64_t*)0x7fff001fee18 = v5355;

    // 0x14112478b: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v4971;

    // 0x1411247a5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x47510bc7f0cfb0fe;

    // 0x1411247d8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5538;

    // 0x141124866: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5714;

    // 0x14112488a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdd4bda24748c0d36;

    // 0x1411248cf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfc8fee79afa311b5;

    // 0x14112490e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa0d93e76426635bb;

    // 0x141124920: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5935;

    // 0x141124956: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v6006;

    // 0x14112499f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6094;

    // 0x1411249ae: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v6123;

    // 0x141124ae6: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6479;

    // 0x141124b36: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6574;

    // 0x141124b80: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6690;

    // 0x141124be6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6821;

    // 0x141124c2e: mov qword ptr [rax], r14
    *(uint64_t*)0x7fff001fee40 = v6690;

    // 0x141124c31: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v6945;

    // 0x141124c4c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6993;

    // 0x141124ca5: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v7139;

    // 0x141124ccc: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6514;

    // 0x141124cda: mov qword ptr [r14 + 0x48], rsi
    *(uint64_t*)0x7fff001fee88 = v7235;

    // 0x141124d39: or r14d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x141124d3c: cmp r11, r9
    *(bytes<0>*)<sym> = t526;

    // 0x141124d3f: adc r10d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x141124d45: cmp r11, rdi
    *(bytes<0>*)<sym> = t528;

    // 0x141124d48: sbb r10d, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x141124d7e: or ebx, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141124d80: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141124d83: adc r12d, eax
    *(bytes<0>*)<sym> = t530;

    // 0x141124d89: cmp r8, rsi
    *(bytes<0>*)<sym> = t531;

    // 0x141124d8c: sbb r12d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x141124d96: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t533;
    *(uint8_t*)0x7fff001fee96 = t534;
    *(uint8_t*)0x7fff001fee95 = t535;
    *(uint8_t*)0x7fff001fee94 = t536;
    *(uint8_t*)0x7fff001fee93 = t537;
    *(uint8_t*)0x7fff001fee92 = t538;
    *(uint8_t*)0x7fff001fee91 = t539;
    *(uint64_t*)0x7fff001fee90 = v7314;

    // 0x141124dca: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v7605;

    // 0x141124e44: mov qword ptr [r8 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7693;

    // 0x141124ef5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7927;

    // 0x141124f48: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v8049;

    // 0x141124feb: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8195;

    // 0x141125012: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8236;

    // 0x14112502d: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v8269;

    // 0x14112503a: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v8167;

    // 0x141125058: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v8175;

    // 0x141125065: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t547;
    *(uint8_t*)0x7fff001fee1e = t548;
    *(uint8_t*)0x7fff001fee1d = t549;
    *(uint8_t*)0x7fff001fee1c = t550;
    *(uint8_t*)0x7fff001fee1b = t551;
    *(uint8_t*)0x7fff001fee1a = t552;
    *(uint8_t*)0x7fff001fee19 = t553;
    *(uint64_t*)0x7fff001fee18 = v8371;

    // 0x14112506d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t554;
    *(uint8_t*)0x7fff001fee16 = t555;
    *(uint8_t*)0x7fff001fee15 = t556;
    *(uint8_t*)0x7fff001fee14 = t557;
    *(uint8_t*)0x7fff001fee13 = t558;
    *(uint8_t*)0x7fff001fee12 = t559;
    *(uint8_t*)0x7fff001fee11 = t560;
    *(uint64_t*)0x7fff001fee10 = v8390;

    // 0x1411250bd: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8487;

    // 0x141125105: or qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7927;

    // 0x141125111: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t561;
    *(uint8_t*)0x7fff001fee26 = t562;
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee24 = t564;
    *(uint8_t*)0x7fff001fee23 = t565;
    *(uint8_t*)0x7fff001fee22 = t566;
    *(uint8_t*)0x7fff001fee21 = t567;
    *(uint64_t*)0x7fff001fee20 = v8594;

    // 0x141125124: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8627;

    // 0x14112517a: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t568;
    *(uint8_t*)0x7fff001fef3e = t569;
    *(uint8_t*)0x7fff001fef3d = t570;
    *(uint8_t*)0x7fff001fef3c = t571;
    *(uint8_t*)0x7fff001fef3b = t572;
    *(uint8_t*)0x7fff001fef3a = t573;
    *(uint8_t*)0x7fff001fef39 = t574;
    *(uint64_t*)0x7fff001fef38 = v8745;

    // 0x141125181: mov qword ptr [rdx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t575;
    *(uint8_t*)0x7fff001fef46 = t576;
    *(uint8_t*)0x7fff001fef45 = t577;
    *(uint8_t*)0x7fff001fef44 = t578;
    *(uint8_t*)0x7fff001fef43 = t579;
    *(uint8_t*)0x7fff001fef42 = t580;
    *(uint8_t*)0x7fff001fef41 = t581;
    *(uint64_t*)0x7fff001fef40 = v7983;

    // 0x1411251ee: mov qword ptr [rdx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t582;
    *(uint8_t*)0x7fff001fef66 = t583;
    *(uint8_t*)0x7fff001fef65 = t584;
    *(uint8_t*)0x7fff001fef64 = t585;
    *(uint8_t*)0x7fff001fef63 = t586;
    *(uint8_t*)0x7fff001fef62 = t587;
    *(uint8_t*)0x7fff001fef61 = t588;
    *(uint64_t*)0x7fff001fef60 = v8888;

    // 0x141125212: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v8947;

    // 0x141125233: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8992;

    // 0x1408f4b91: push rbp
    *(uint8_t*)0x7fff001fee37 = t596;
    *(uint8_t*)0x7fff001fee36 = t597;
    *(uint8_t*)0x7fff001fee35 = t598;
    *(uint8_t*)0x7fff001fee34 = t599;
    *(uint8_t*)0x7fff001fee33 = t600;
    *(uint8_t*)0x7fff001fee32 = t601;
    *(uint8_t*)0x7fff001fee31 = t602;
    *(uint64_t*)0x7fff001fee30 = v9101;

    // 0x1408f4bbb: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf6a92ca8e074b87b;

    // 0x1408f4bce: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf6a92ca8e074b87c;

    // 0x1408f4bd7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9170;

    // 0x1408f4be7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1bf8aed47622a8ba;

    // 0x1408f4bed: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9202;

    // 0x1408f4c05: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1bf8aed47622a8b9;

    // 0x1408f4c0b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9234;

    // 0x1408f4c6f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc0da280641b8eaec;

    // 0x1408f4c75: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9356;

    // 0x1408f4c89: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xa9;
    *(uint8_t*)0x7fff001fedfe = 0xcb;
    *(uint8_t*)0x7fff001fedfd = 0x61;
    *(uint8_t*)0x7fff001fedfc = 0xf5;
    *(uint8_t*)0x7fff001fedfb = 0x5d;
    *(uint8_t*)0x7fff001fedfa = 0xf4;
    *(uint8_t*)0x7fff001fedf9 = 0x21;
    *(uint64_t*)0x7fff001fedf8 = v9308;

    // 0x1408f4c94: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v9215;

    // 0x1408f4c9e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9406;

    // 0x1408f4cb8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9445;

    // 0x1408f4cd2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t603;
    *(uint8_t*)0x7fff001fed3e = t604;
    *(uint8_t*)0x7fff001fed3d = t605;
    *(uint8_t*)0x7fff001fed3c = t606;
    *(uint8_t*)0x7fff001fed3b = t607;
    *(uint8_t*)0x7fff001fed3a = t608;
    *(uint8_t*)0x7fff001fed39 = t609;
    *(uint64_t*)0x7fff001fed38 = v9481;

    // 0x1408f4cd9: imul ecx, eax
    *(bytes<0>*)<sym> = t610;

    // 0x1408f4ce4: and r14d, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x1408f4cec: lea r13d, [rcx + rsi]
    *(bytes<0>*)<sym> = t612;

    // 0x1408f4cf0: and r13d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1408f4cf3: mov r11d, esi
    *(bytes<0>*)<sym> = t614;

    // 0x1408f4cf6: shr r11d, 0xe
    *(bytes<0>*)<sym> = t615;

    // 0x1408f4cfc: shr eax, 0xe
    *(bytes<0>*)<sym> = t616;

    // 0x1408f4d01: and edx, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x1408f4d05: cmp r14w, r13w
    *(bytes<0>*)<sym> = t618;

    // 0x1408f4d0c: add r11d, ebx
    *(bytes<0>*)<sym> = t619;

    // 0x1408f4d0f: add eax, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x1408f4d15: shl eax, 0xe
    *(bytes<0>*)<sym> = t621;

    // 0x1408f4d18: or eax, r13d
    *(bytes<0>*)<sym> = t622;

    // 0x1408f4d1b: mov r13d, esi
    *(bytes<0>*)<sym> = t614;

    // 0x1408f4d1e: shr r13d, 0x1c
    *(bytes<0>*)<sym> = t623;

    // 0x1408f4d22: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t624;

    // 0x1408f4d2e: and r14d, r13d
    *(bytes<0>*)<sym> = t625;

    // 0x1408f4d31: cmp dx, r14w
    *(bytes<0>*)<sym> = t626;

    // 0x1408f4d38: test r11d, 0x3fff
    *(bytes<0>*)<sym> = t627;

    // 0x1408f4d4a: movzx edx, bl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x1408f4d4d: shl edx, 0x1c
    *(bytes<0>*)<sym> = t630;

    // 0x1408f4d58: and ebx, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x1408f4d5a: or ebx, edx
    *(bytes<0>*)<sym> = t632;

    // 0x1408f4dda: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t633;
    *(uint8_t*)0x7fff001fed8e = t634;
    *(uint8_t*)0x7fff001fed8d = t635;
    *(uint8_t*)0x7fff001fed8c = t636;
    *(uint8_t*)0x7fff001fed8b = t637;
    *(uint8_t*)0x7fff001fed8a = t638;
    *(uint8_t*)0x7fff001fed89 = t639;
    *(uint64_t*)0x7fff001fed88 = v9775;

    // 0x1408f4e03: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t640;
    *(uint8_t*)0x7fff001fedbe = t641;
    *(uint8_t*)0x7fff001fedbd = t642;
    *(uint8_t*)0x7fff001fedbc = t643;
    *(uint8_t*)0x7fff001fedbb = t644;
    *(uint8_t*)0x7fff001fedba = t645;
    *(uint8_t*)0x7fff001fedb9 = t646;
    *(uint64_t*)0x7fff001fedb8 = v9831;

    // 0x1408f4e55: cmp r14, rax
    *(bytes<0>*)<sym> = t647;

    // 0x1408f4e58: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v9091;

    // 0x1408f4e63: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x78;
    *(uint8_t*)0x7fff001fed86 = 0xd;
    *(uint8_t*)0x7fff001fed85 = 0xca;
    *(uint8_t*)0x7fff001fed84 = 0xc1;
    *(uint8_t*)0x7fff001fed83 = 0xb;
    *(uint8_t*)0x7fff001fed82 = 0xcc;
    *(uint8_t*)0x7fff001fed81 = 0x39;
    *(uint64_t*)0x7fff001fed80 = v10026;

    // 0x1408f4e6f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t648;
    *(uint8_t*)0x7fff001fede6 = t649;
    *(uint8_t*)0x7fff001fede5 = t650;
    *(uint8_t*)0x7fff001fede4 = t651;
    *(uint8_t*)0x7fff001fede3 = t652;
    *(uint8_t*)0x7fff001fede2 = t653;
    *(uint8_t*)0x7fff001fede1 = t654;
    *(uint64_t*)0x7fff001fede0 = v10039;

    // 0x1408f4e78: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t655;
    *(uint8_t*)0x7fff001fedce = t656;
    *(uint8_t*)0x7fff001fedcd = t657;
    *(uint8_t*)0x7fff001fedcc = t658;
    *(uint8_t*)0x7fff001fedcb = t659;
    *(uint8_t*)0x7fff001fedca = t660;
    *(uint8_t*)0x7fff001fedc9 = t661;
    *(uint64_t*)0x7fff001fedc8 = v10052;

    // 0x1408f4e81: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10065;

    // 0x1408f4e95: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t662;
    *(uint8_t*)0x7fff001fedae = t663;
    *(uint8_t*)0x7fff001fedad = t664;
    *(uint8_t*)0x7fff001fedac = t665;
    *(uint8_t*)0x7fff001fedab = t666;
    *(uint8_t*)0x7fff001fedaa = t667;
    *(uint8_t*)0x7fff001feda9 = t668;
    *(uint64_t*)0x7fff001feda8 = v10080;

    // 0x1408f4ea4: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10093;

    // 0x1408f4eb3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t669;
    *(uint8_t*)0x7fff001fed2e = t670;
    *(uint8_t*)0x7fff001fed2d = t671;
    *(uint8_t*)0x7fff001fed2c = t672;
    *(uint8_t*)0x7fff001fed2b = t673;
    *(uint8_t*)0x7fff001fed2a = t674;
    *(uint8_t*)0x7fff001fed29 = t675;
    *(uint64_t*)0x7fff001fed28 = v10106;

    // 0x1408f4eca: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t676;
    *(uint8_t*)0x7fff001fedb6 = t677;
    *(uint8_t*)0x7fff001fedb5 = t678;
    *(uint8_t*)0x7fff001fedb4 = t679;
    *(uint8_t*)0x7fff001fedb3 = t680;
    *(uint8_t*)0x7fff001fedb2 = t681;
    *(uint8_t*)0x7fff001fedb1 = t682;
    *(uint64_t*)0x7fff001fedb0 = v10121;

    // 0x1408f4ed6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t683;
    *(uint8_t*)0x7fff001fed5e = t684;
    *(uint8_t*)0x7fff001fed5d = t685;
    *(uint8_t*)0x7fff001fed5c = t686;
    *(uint8_t*)0x7fff001fed5b = t687;
    *(uint8_t*)0x7fff001fed5a = t688;
    *(uint8_t*)0x7fff001fed59 = t689;
    *(uint64_t*)0x7fff001fed58 = v10134;

    // 0x1408f4ee5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t690;
    *(uint8_t*)0x7fff001fed26 = t691;
    *(uint8_t*)0x7fff001fed25 = t692;
    *(uint8_t*)0x7fff001fed24 = t693;
    *(uint8_t*)0x7fff001fed23 = t694;
    *(uint8_t*)0x7fff001fed22 = t695;
    *(uint8_t*)0x7fff001fed21 = t696;
    *(uint64_t*)0x7fff001fed20 = v10147;

    // 0x1408f4efa: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10162;

    // 0x1408f4f09: and eax, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1408f4f0b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t698;
    *(uint8_t*)0x7fff001fee0e = t699;
    *(uint8_t*)0x7fff001fee0d = t700;
    *(uint8_t*)0x7fff001fee0c = t701;
    *(uint8_t*)0x7fff001fee0b = t702;
    *(uint8_t*)0x7fff001fee0a = t703;
    *(uint8_t*)0x7fff001fee09 = t704;
    *(uint64_t*)0x7fff001fee08 = v10180;

    // 0x1408f4f74: mov qword ptr [rax + r8], rcx
    *(uint8_t*)0x7fff001ff087 = 0xff;
    *(uint8_t*)0x7fff001ff086 = 0xff;
    *(uint8_t*)0x7fff001ff085 = 0xff;
    *(uint8_t*)0x7fff001ff084 = 0xff;
    *(uint8_t*)0x7fff001ff083 = 0xff;
    *(uint8_t*)0x7fff001ff082 = 0xfb;
    *(uint8_t*)0x7fff001ff081 = 0x6c;
    *(uint64_t*)0x7fff001ff080 = v10303;

    // 0x1408f4f78: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t705;
    *(uint8_t*)0x7fff001fedf6 = t706;
    *(uint8_t*)0x7fff001fedf5 = t707;
    *(uint8_t*)0x7fff001fedf4 = t708;
    *(uint8_t*)0x7fff001fedf3 = t709;
    *(uint8_t*)0x7fff001fedf2 = t710;
    *(uint8_t*)0x7fff001fedf1 = t711;
    *(uint64_t*)0x7fff001fedf0 = v9511;

    // 0x1408f4f94: cmp rcx, 8
    *(bytes<0>*)<sym> = t712;

    // 0x1408f4f98: adc eax, 0
    *(bytes<0>*)<sym> = t713;

    // 0x1408f4fb9: mov dword ptr [rdx + rax], r11d
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1408f4fe4: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v10078;

    // 0x1408f509a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10655;

    // 0x1408f51dd: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v11026;

    // 0x1408f5277: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x14;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v11193;

    // 0x1408f5358: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x4f;
    *(uint8_t*)0x7fff001fed56 = 0x58;
    *(uint8_t*)0x7fff001fed55 = 0xc5;
    *(uint8_t*)0x7fff001fed54 = 0xc6;
    *(uint8_t*)0x7fff001fed53 = 0xa1;
    *(uint8_t*)0x7fff001fed52 = 0xf8;
    *(uint8_t*)0x7fff001fed51 = 0x36;
    *(uint64_t*)0x7fff001fed50 = v11450;

    // 0x1408f53ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x264908129c9b1734;

    // 0x1408f53be: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11566;

    // 0x1408f5431: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x50;
    *(uint8_t*)0x7fff001fed6e = 0x53;
    *(uint8_t*)0x7fff001fed6d = 0x52;
    *(uint8_t*)0x7fff001fed6c = 0xa5;
    *(uint8_t*)0x7fff001fed6b = 0x57;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xfe;
    *(uint64_t*)0x7fff001fed68 = v11699;

    // 0x1408f5477: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0x81;
    *(uint8_t*)0x7fff001fed75 = 0xb1;
    *(uint8_t*)0x7fff001fed74 = 0xca;
    *(uint8_t*)0x7fff001fed73 = 0xef;
    *(uint8_t*)0x7fff001fed72 = 0x5e;
    *(uint8_t*)0x7fff001fed71 = 0x34;
    *(uint64_t*)0x7fff001fed70 = v11779;

    // 0x1408f54bd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5b;
    *(uint8_t*)0x7fff001fed7e = 0xb0;
    *(uint8_t*)0x7fff001fed7d = 0x42;
    *(uint8_t*)0x7fff001fed7c = 0x3b;
    *(uint8_t*)0x7fff001fed7b = 0xd2;
    *(uint8_t*)0x7fff001fed7a = 0xae;
    *(uint8_t*)0x7fff001fed79 = 0xe2;
    *(uint64_t*)0x7fff001fed78 = v11859;

    // 0x1408f54d2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11887;

    // 0x1408f551f: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11984;

    // 0x1408f5648: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12340;

    // 0x1408f566e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12372;

    // 0x1408f571f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12476;

    // 0x1408f57ce: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12797;

    // 0x1408f580d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12788;

    // 0x1408f5848: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x76;
    *(uint8_t*)0x7fff001fee2e = 0x3;
    *(uint8_t*)0x7fff001fee2d = 0x75;
    *(uint8_t*)0x7fff001fee2c = 0x1f;
    *(uint8_t*)0x7fff001fee2b = 0x43;
    *(uint8_t*)0x7fff001fee2a = 0x50;
    *(uint8_t*)0x7fff001fee29 = 0xb4;
    *(uint64_t*)0x7fff001fee28 = v12968;

    // 0x1408f58e7: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13213;

    // 0x1408f58fc: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13259;

    // 0x1408f596a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t714;
    *(uint8_t*)0x7fff001fedb6 = t715;
    *(uint8_t*)0x7fff001fedb5 = t716;
    *(uint8_t*)0x7fff001fedb4 = t717;
    *(uint8_t*)0x7fff001fedb3 = t718;
    *(uint8_t*)0x7fff001fedb2 = t719;
    *(uint8_t*)0x7fff001fedb1 = t720;
    *(uint64_t*)0x7fff001fedb0 = v13448;

    // 0x1408f599a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v13502;

    // 0x1408f59c6: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t721;

    // 0x1408f59c9: or esi, edx
    *(bytes<0>*)<sym> = t721;

    // 0x1408f59e7: cmp rax, r10
    *(bytes<0>*)<sym> = v13595;

    // 0x1408f59ea: sbb ecx, esi
    *(bytes<0>*)<sym> = t722;

    // 0x1408f59ec: cmp rax, r9
    *(bytes<0>*)<sym> = t723;

    // 0x1408f59f2: adc r15d, 0
    *(bytes<0>*)<sym> = t724;

    // 0x1408f5a22: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13691;

    // 0x1408f5a30: cmp rax, rdx
    *(bytes<0>*)<sym> = v13595;

    // 0x1408f5a33: adc ecx, 0
    *(bytes<0>*)<sym> = t725;

    // 0x1408f5a4b: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13744;

    // 0x1408f5a69: or eax, r12d
    *(bytes<0>*)<sym> = t726;

    // 0x1408f5a6c: lea r9d, [r11 + r12]
    *(bytes<0>*)<sym> = t726;

    // 0x1408f5a7e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13827;

    // 0x1408f5a8c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t727;
    *(uint8_t*)0x7fff001fedc6 = t728;
    *(uint8_t*)0x7fff001fedc5 = t729;
    *(uint8_t*)0x7fff001fedc4 = t730;
    *(uint8_t*)0x7fff001fedc3 = t731;
    *(uint8_t*)0x7fff001fedc2 = t732;
    *(uint8_t*)0x7fff001fedc1 = t733;
    *(uint64_t*)0x7fff001fedc0 = v13844;

    // 0x1408f5a99: and edi, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x1408f5ab2: lea ebx, [r8 + rdx]
    *(bytes<0>*)<sym> = t735;

    // 0x1408f5ab6: or r8d, edx
    *(bytes<0>*)<sym> = t735;

    // 0x1408f5abb: cmp eax, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1408f5ac2: cmp r9d, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1408f5ac8: add ebx, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x1408f5acc: sub ebx, r8d
    *(bytes<0>*)<sym> = t738;

    // 0x1408f5acf: sub ebx, eax
    *(bytes<0>*)<sym> = t739;

    // 0x1408f5ae0: and edi, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x1408f5ae2: and r11d, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x1408f5af2: cmp r14d, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1408f5af9: add edx, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1408f5afb: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t744;

    // 0x1408f5b09: cmp r11d, edi
    *(bytes<0>*)<sym> = t745;

    // 0x1408f5b0f: add r8d, eax
    *(bytes<0>*)<sym> = t746;

    // 0x1408f5b12: neg r8d
    *(bytes<0>*)<sym> = t747;

    // 0x1408f5b15: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t748;

    // 0x1408f5b43: movzx eax, sil
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x1408f5c0c: add ecx, esi
    *(bytes<0>*)<sym> = t751;

    // 0x1408f5c0e: add ecx, 0x2dc71c5c
    *(bytes<0>*)<sym> = t752;

    // 0x1408f5c66: xor edi, r9d
    *(bytes<0>*)<sym> = t753;

    // 0x1408f5c69: imul eax, edi
    *(bytes<0>*)<sym> = t754;

    // 0x1408f5c91: xor r9d, edi
    *(bytes<0>*)<sym> = t755;

    // 0x1408f5c94: imul edx, r9d
    *(bytes<0>*)<sym> = t756;

    // 0x1408f5c98: xor edx, eax
    *(bytes<0>*)<sym> = t757;

    // 0x1408f5c9d: mov r9d, edi
    *(bytes<0>*)<sym> = t758;

    // 0x1408f5ca5: and r9d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x1408f5ca8: xor edx, 0x32a1ba07
    *(bytes<0>*)<sym> = t760;

    // 0x1408f5cae: lea r10d, [rdx + rsi]
    *(bytes<0>*)<sym> = t761;

    // 0x1408f5cb2: add r10d, 0xb5901c7d
    *(bytes<0>*)<sym> = t762;

    // 0x1408f5cbb: add ecx, 0xb5901c7d
    *(bytes<0>*)<sym> = t763;

    // 0x1408f5cc6: and r10d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x1408f5cc9: mov eax, edi
    *(bytes<0>*)<sym> = t758;

    // 0x1408f5cce: shr eax, 0xe
    *(bytes<0>*)<sym> = t765;

    // 0x1408f5cd3: and ebx, edx
    *(bytes<0>*)<sym> = t766;

    // 0x1408f5cdc: shr edi, 0xe
    *(bytes<0>*)<sym> = t767;

    // 0x1408f5ce1: cmp r9w, r10w
    *(bytes<0>*)<sym> = t768;

    // 0x1408f5ce8: add edi, edx
    *(bytes<0>*)<sym> = t769;

    // 0x1408f5cea: add eax, edi
    *(bytes<0>*)<sym> = t770;

    // 0x1408f5cec: and esi, eax
    *(bytes<0>*)<sym> = t771;

    // 0x1408f5cee: shl eax, 0xe
    *(bytes<0>*)<sym> = t772;

    // 0x1408f5cf1: or eax, r10d
    *(bytes<0>*)<sym> = t773;

    // 0x1408f5cf4: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t774;

    // 0x1408f5cf8: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t775;

    // 0x1408f5cfe: cmp bx, si
    *(bytes<0>*)<sym> = t776;

    // 0x1408f5d0c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x76;
    *(uint8_t*)0x7fff001fee46 = 0x3;
    *(uint8_t*)0x7fff001fee45 = 0x75;
    *(uint8_t*)0x7fff001fee44 = 0x1f;
    *(uint8_t*)0x7fff001fee43 = 0x43;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0xb4;
    *(uint64_t*)0x7fff001fee40 = v14751;

    // 0x1408f5d14: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14764;

    // 0x1408f5d1d: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t777;
    *(uint8_t*)0x7fff001fee76 = t778;
    *(uint8_t*)0x7fff001fee75 = t779;
    *(uint8_t*)0x7fff001fee74 = t780;
    *(uint8_t*)0x7fff001fee73 = t781;
    *(uint8_t*)0x7fff001fee72 = t782;
    *(uint8_t*)0x7fff001fee71 = t783;
    *(uint64_t*)0x7fff001fee70 = v14777;

    // 0x1408f5d26: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v14790;

    // 0x1408f5d2b: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t784;
    *(uint8_t*)0x7fff001fef2e = t785;
    *(uint8_t*)0x7fff001fef2d = t786;
    *(uint8_t*)0x7fff001fef2c = t787;
    *(uint8_t*)0x7fff001fef2b = t788;
    *(uint8_t*)0x7fff001fef2a = t789;
    *(uint8_t*)0x7fff001fef29 = t790;
    *(uint64_t*)0x7fff001fef28 = v14230;

    // 0x1408f5d33: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14295;

    // 0x1408f5d3e: test edi, 0x3fff
    *(bytes<0>*)<sym> = t791;

    // 0x1408f5d54: and eax, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x1408f5d56: movzx ecx, dl
    *(bytes<0>*)<sym> = t793;
    *(bytes<0>*)<sym> = t794;

    // 0x1408f5d59: shl ecx, 0x1c
    *(bytes<0>*)<sym> = t795;

    // 0x1408f5d5c: or eax, ecx
    *(bytes<0>*)<sym> = t796;

    // 0x1408f5d6c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t797;
    *(uint8_t*)0x7fff001fef3e = t798;
    *(uint8_t*)0x7fff001fef3d = t799;
    *(uint8_t*)0x7fff001fef3c = t800;
    *(uint8_t*)0x7fff001fef3b = t801;
    *(uint8_t*)0x7fff001fef3a = t802;
    *(uint8_t*)0x7fff001fef39 = t803;
    *(uint64_t*)0x7fff001fef38 = v14902;

    // 0x1408f5dc2: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v15002;

    // 0x1408f5e6c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15232;

    // 0x1408f5ea6: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15287;

    // 0x1403f8154: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403f8159;

    // 0x1403f8161: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403f8165;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t804;
    *(uint8_t*)0x7fff001feff6 = t805;
    *(uint8_t*)0x7fff001feff5 = t806;
    *(uint8_t*)0x7fff001feff4 = t807;
    *(uint8_t*)0x7fff001feff3 = t808;
    *(uint8_t*)0x7fff001feff2 = t809;
    *(uint8_t*)0x7fff001feff1 = t810;
    *(uint64_t*)0x7fff001feff0 = v15554;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t811;
    *(uint8_t*)0x7fff001fefee = t812;
    *(uint8_t*)0x7fff001fefed = t813;
    *(uint8_t*)0x7fff001fefec = t814;
    *(uint8_t*)0x7fff001fefeb = t815;
    *(uint8_t*)0x7fff001fefea = t816;
    *(uint8_t*)0x7fff001fefe9 = t817;
    *(uint64_t*)0x7fff001fefe8 = v15562;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t818;
    *(uint8_t*)0x7fff001fefe6 = t819;
    *(uint8_t*)0x7fff001fefe5 = t820;
    *(uint8_t*)0x7fff001fefe4 = t821;
    *(uint8_t*)0x7fff001fefe3 = t822;
    *(uint8_t*)0x7fff001fefe2 = t823;
    *(uint8_t*)0x7fff001fefe1 = t824;
    *(uint64_t*)0x7fff001fefe0 = v15594;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t825;
    *(uint8_t*)0x7fff001fefde = t826;
    *(uint8_t*)0x7fff001fefdd = t827;
    *(uint8_t*)0x7fff001fefdc = t828;
    *(uint8_t*)0x7fff001fefdb = t829;
    *(uint8_t*)0x7fff001fefda = t830;
    *(uint8_t*)0x7fff001fefd9 = t831;
    *(uint64_t*)0x7fff001fefd8 = v15592;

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
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;
```
