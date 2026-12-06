# Devirtualized pseudocode — chain driver_14042b6a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042b6a8` |
| seed | `0x9f08923d5518a67d` |
| insns_emulated | `4000` |
| expected_insns | `2439` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3491a2d40f493564` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2279 |
| raw mem_writes | 5249 |
| stmts after lifting | 4678 |
| constant-only writes before fold | 2501 |
| constant-only writes after fold  | 2501 |
| byte-stores coalesced | 237 |
| stmts killed by DCE | 1798 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2458793dee8cab21
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x3491a2d40f493566
```

## CSE common sub-expressions

```
    t1 = (v3873 ^ v2055)
    t2 = (v3928 & 0xffffffffffffff00)
    t3 = (v3948 | v3941)
    t4 = (v4169 * v3957)
    t5 = (v4163 + v4171)
    t6 = (v4933 & v4929)
    t7 = (0x13 + v4931)
    t8 = (v4953 & v4929)
    t9 = (v4962 >> 0x29)
   t10 = zext<?>(v4979)
   t11 = zext<?>(v4995)
   t12 = (v4996 << 0x29)
   t13 = (v5004 | v4955)
   t14 = (v4740 - v5011)
   t15 = (v5032 - v5011)
   t16 = (v5011 + v5028)
   t17 = (v5034 - v5028)
   t18 = concat(extract<63:8>(v5042), 0x0)
   t19 = (0x30 + v4931)
   t20 = (v5229 & v4929)
   t21 = zext<?>(v5246)
   t22 = (v5247 << 0x29)
   t23 = (v5255 | v5231)
   t24 = (v5863 ^ v5859)
   t25 = (v5865 * v5859)
   t26 = (v5876 >> 0x3c)
   t27 = (v5885 >> 0x20)
   t28 = zext<?>(v5898)
   t29 = (v5891 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t30 = (v5901 ^ v5872)
   t31 = (v5917 ^ v5915)
   t32 = (v5921 * v5915)
   t33 = (v5932 >> 0x3c)
   t34 = (v5941 >> 0x20)
   t35 = zext<?>(v5952)
   t36 = (v5945 >> (zext<64>(extract<7:0>(v5934)) & 0x3f))
   t37 = (v5908 * v5859)
   t38 = (v5955 ^ v5928)
   t39 = (v5966 * v5915)
   t40 = (v5962 ^ v5973)
   t41 = (v5986 ^ v5984)
   t42 = (v5988 * v5984)
   t43 = (v5999 >> 0x3c)
   t44 = (v6008 >> 0x20)
   t45 = zext<?>(v6019)
   t46 = (v6012 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
   t47 = (v6029 ^ v5977)
   t48 = (v6022 ^ v5995)
   t49 = (v6038 * v5984)
   t50 = (v6045 ^ v5973)
   t51 = (v6058 ^ v6056)
   t52 = (v6060 * v6056)
   t53 = (v6071 >> 0x3c)
   t54 = (v6080 >> 0x20)
   t55 = zext<?>(v6091)
   t56 = (v6084 >> (zext<64>(extract<7:0>(v6073)) & 0x3f))
   t57 = (v6101 ^ v6049)
   t58 = (v6103 | v6031)
   t59 = (v6094 ^ v6067)
   t60 = (v6117 * v6056)
   t61 = (v6124 ^ v5973)
   t62 = (v6135 ^ v6128)
   t63 = (v6137 | v6110)
   t64 = concat(0x0, ((v6230 == 0) ? 0x1 : 0x0))
   t65 = (v7155 + v7151)
   t66 = (v7151 + v3885)
   t67 = (v7145 + v7177)
   t68 = (v7165 - v7177)
   t69 = (v7157 - v7177)
   t70 = (v7294 * v3950)
   t71 = (v7300 + v3928)
   t72 = (v7296 + v7312)
   t73 = (v7324 - v7312)
   t74 = (v7302 - v7312)
   t75 = (v7409 - v7407)
   t76 = (v7435 + v7407)
   t77 = (v7622 * v7624)
   t78 = (v7794 * v7818)
   t79 = (v7882 - v7862)
   t80 = (v7902 + v7862)
   t81 = (v7918 + v7910)
   t82 = (v8026 + 0x20)
   t83 = (v8028 & v8036)
   t84 = (v8045 - v8019)
   t85 = (v8047 + v8055)
   t86 = zext<?>(v8081)
   t87 = (v8082 << 0x29)
   t88 = (v8038 - v8067)
   t89 = (v8097 + v8090)
   t90 = (v8105 - v8019)
   t91 = (v8113 + v8055)
   t92 = (v8067 + v8019)
   t93 = (v8169 + v8161)
   t94 = (v8835 - v8786)
   t95 = (v8891 - v8786)
   t96 = (v8906 + v8884)
   t97 = (v8914 - v8845)
   t98 = (v8930 + v8922)
   t99 = (v8845 + v8786)
  t100 = zext<?>(v9305)
  t101 = zext<?>(v9851)
  t102 = (v9050 >> 0xc)
  t103 = (v9984 & v9980)
  t104 = (0x18 + v9982)
  t105 = (v9993 & v9980)
  t106 = (v10002 >> 0x24)
  t107 = zext<?>(v10019)
  t108 = (v10020 << 0x24)
  t109 = (v9995 - v8833)
  t110 = (v10035 + v10028)
  t111 = (v8833 + v10068)
  t112 = (v10060 - v10068)
  t113 = (v10099 + v10091)
  t114 = (v10644 ^ v10640)
  t115 = (v10646 * v10640)
  t116 = (v10657 >> 0x3c)
  t117 = (v10696 >> 0x1a)
  t118 = zext<?>(v10707)
  t119 = (v10700 >> (zext<64>(extract<7:0>(v10659)) & 0x3f))
  t120 = (v10710 ^ v10653)
  t121 = (v10717 * v10640)
  t122 = (v10730 ^ v10728)
  t123 = (v10734 * v10728)
  t124 = (v10745 >> 0x3c)
  t125 = (v10754 >> 0x1a)
  t126 = zext<?>(v10767)
  t127 = (v10760 >> (zext<64>(extract<7:0>(v10747)) & 0x3f))
  t128 = (v10770 ^ v10741)
  t129 = (v10777 * v10728)
  t130 = (v10724 ^ v10784)
  t131 = concat(0x3e79cabe115360, ((v10847 == 1) ? 0x1 : 0x0))
  t132 = (v10857 ^ v10855)
  t133 = (v10859 * v10855)
  t134 = (v10870 >> 0x3c)
  t135 = (v10879 >> 0x1a)
  t136 = zext<?>(v10892)
  t137 = (v10885 >> (zext<64>(extract<7:0>(v10872)) & 0x3f))
  t138 = (v10895 ^ v10866)
  t139 = (v10902 * v10855)
  t140 = (v10909 ^ v10784)
  t141 = concat(0x0, ((v10935 == 1) ? 0x1 : 0x0))
  t142 = (v10954 ^ v10952)
  t143 = (v10958 * v10952)
  t144 = (v10969 >> 0x3c)
  t145 = (v10978 >> 0x1a)
  t146 = zext<?>(v10995)
  t147 = (v10988 >> (zext<64>(extract<7:0>(v10971)) & 0x3f))
  t148 = (v10998 ^ v10965)
  t149 = (v11005 * v10952)
  t150 = concat(0x3e79cabe115360, (((v10847 == 1) ? 0x1 : 0x0) & ((v10935 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x3e79cabe115360, ((((v10847 == 1) ? 0x1 : 0x0) & ((v10935 == 1) ? 0x1 : 0x0)) & 0x1))
  t152 = (v11012 ^ v10784)
  t153 = concat(0x0, ((v11052 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v11056)
  t155 = (v10956 ^ v11066)
  t156 = (v11068 * v11066)
  t157 = (v11079 >> 0x3c)
  t158 = (v11088 >> 0x1a)
  t159 = zext<?>(v11099)
  t160 = (v11092 >> (zext<64>(extract<7:0>(v11081)) & 0x3f))
  t161 = (v11102 ^ v11075)
  t162 = (v11109 * v11066)
  t163 = (v11116 ^ v10784)
  t164 = (v11146 - v11138)
  t165 = (v11156 + v11148)
  t166 = zext<?>(v11167)
  t167 = zext<?>(v11170)
  t168 = (v11158 * v11171)
  t169 = (v11189 + v11138)
  t170 = (v11207 ^ v11203)
  t171 = (v11209 * v11203)
  t172 = (v11220 >> 0x3c)
  t173 = zext<?>(v11259)
  t174 = (v11252 >> (zext<64>(extract<7:0>(v11222)) & 0x3f))
  t175 = (v11262 ^ v11216)
  t176 = (v11278 ^ v11276)
  t177 = (v11282 * v11276)
  t178 = (v11293 >> 0x3c)
  t179 = zext<?>(v11313)
  t180 = (v11306 >> (zext<64>(extract<7:0>(v11295)) & 0x3f))
  t181 = (v11269 * v11203)
  t182 = (v11316 ^ v11289)
  t183 = (v11327 * v11276)
  t184 = (v11349 - v11201)
  t185 = (v11323 ^ v11334)
  t186 = concat(extract<63:8>(v11289), ((v11393 == 1) ? 0x1 : 0x0))
  t187 = (v11403 ^ v11401)
  t188 = (v11405 * v11401)
  t189 = (v11416 >> 0x3c)
  t190 = zext<?>(v11436)
  t191 = (v11429 >> (zext<64>(extract<7:0>(v11418)) & 0x3f))
  t192 = (v11439 ^ v11412)
  t193 = (v11446 * v11401)
  t194 = (v11453 ^ v11334)
  t195 = concat(0x0, ((v11479 == 1) ? 0x1 : 0x0))
  t196 = (v11498 ^ v11496)
  t197 = (v11502 * v11496)
  t198 = (v11513 >> 0x3c)
  t199 = zext<?>(v11533)
  t200 = (v11526 >> (zext<64>(extract<7:0>(v11515)) & 0x3f))
  t201 = (v11536 ^ v11509)
  t202 = (v11543 * v11496)
  t203 = concat(extract<63:8>(v11289), (((v11393 == 1) ? 0x1 : 0x0) & ((v11479 == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v11289), ((((v11393 == 1) ? 0x1 : 0x0) & ((v11479 == 1) ? 0x1 : 0x0)) & 0x1))
  t205 = (v11550 ^ v11334)
  t206 = concat(0x0, ((v11590 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v11594)
  t208 = (v11606 ^ v11604)
  t209 = (v11608 * v11604)
  t210 = (v11619 >> 0x3c)
  t211 = zext<?>(v11639)
  t212 = (v11632 >> (zext<64>(extract<7:0>(v11621)) & 0x3f))
  t213 = (v11642 ^ v11615)
  t214 = (v11649 * v11604)
  t215 = (v11656 ^ v11334)
  t216 = (v11678 - v11201)
  t217 = (v11693 - v11376)
  t218 = (v11722 + v11714)
  t219 = (v11736 ^ v11732)
  t220 = (v11738 * v11732)
  t221 = (v11749 >> 0x3c)
  t222 = (v11777 >> 0x20)
  t223 = zext<?>(v11788)
  t224 = (v11781 >> (zext<64>(extract<7:0>(v11751)) & 0x3f))
  t225 = (v11791 ^ v11745)
  t226 = (v11798 * v11732)
  t227 = (v11811 ^ v11809)
  t228 = (v11813 * v11809)
  t229 = (v11824 >> 0x3c)
  t230 = (v11833 >> 0x20)
  t231 = zext<?>(v11844)
  t232 = (v11837 >> (zext<64>(extract<7:0>(v11826)) & 0x3f))
  t233 = (v11847 ^ v11820)
  t234 = (v11854 * v11809)
  t235 = zext<?>(v11866)
  t236 = zext<?>(v11869)
  t237 = (v11724 * v11870)
  t238 = (v11701 + v11888)
  t239 = (v11903 + v11680)
  t240 = (v11939 - v11905)
  t241 = (v11905 + v8760)
  t242 = (v11949 + v11970)
  t243 = (v11861 ^ v11805)
  t244 = concat(extract<63:8>(v11888), ((v11997 == 1) ? 0x1 : 0x0))
  t245 = (v12007 ^ v12005)
  t246 = (v12011 * v12005)
  t247 = (v12022 >> 0x3c)
  t248 = (v12031 >> 0x20)
  t249 = zext<?>(v12042)
  t250 = (v12035 >> (zext<64>(extract<7:0>(v12024)) & 0x3f))
  t251 = (v12045 ^ v12018)
  t252 = (v12052 * v12005)
  t253 = (v12059 ^ v11805)
  t254 = concat(0x0, ((v12085 == 1) ? 0x1 : 0x0))
  t255 = (v12104 ^ v12102)
  t256 = (v12106 * v12102)
  t257 = (v12117 >> 0x3c)
  t258 = (v12126 >> 0x20)
  t259 = zext<?>(v12137)
  t260 = (v12130 >> (zext<64>(extract<7:0>(v12119)) & 0x3f))
  t261 = (v12140 ^ v12113)
  t262 = (v12164 * v12102)
  t263 = zext<?>(v12175)
  t264 = concat(extract<63:8>(v12176), (((v11997 == 1) ? 0x1 : 0x0) & ((v12085 == 1) ? 0x1 : 0x0)))
  t265 = concat(extract<63:8>(v12176), ((((v11997 == 1) ? 0x1 : 0x0) & ((v12085 == 1) ? 0x1 : 0x0)) & 0x1))
  t266 = (v12171 ^ v11805)
  t267 = concat(0x0, ((v12214 == 1) ? 0x1 : 0x0))
  t268 = (v12220 ^ v12218)
  t269 = (v12224 * v12218)
  t270 = (v12235 >> 0x3c)
  t271 = (v12244 >> 0x20)
  t272 = zext<?>(v12255)
  t273 = (v12248 >> (zext<64>(extract<7:0>(v12237)) & 0x3f))
  t274 = (v12258 ^ v12231)
  t275 = (v12265 * v12218)
  t276 = (v12272 ^ v11805)
  t277 = (v12294 - v11201)
  t278 = (v12296 - v11376)
  t279 = (v12304 - v11888)
  t280 = (v12312 - v11970)
  t281 = (v12328 + v12320)
  t282 = zext<?>(v12339)
  t283 = zext<?>(v12342)
  t284 = (v12330 * v12343)
  t285 = (v12350 + v11974)
  t286 = (v12377 * v12379)
  t287 = concat(extract<63:8>(v12009), 0x28)
  t288 = (v12412 * v12379)
  t289 = (v12433 * v12427)
  t290 = (v12435 + v12381)
  t291 = (v12379 * v12431)
  t292 = (v12427 * v12375)
  t293 = (v12451 + v12447)
  t294 = (v12463 * v12465)
  t295 = (v12467 + v12455)
  t296 = (v12465 + v12455)
  t297 = (v12471 - v12489)
  t298 = (v12489 + v12439)
  t299 = (v12493 * v12354)
  t300 = (v12501 + v12509)
  t301 = (v12532 | v12354)
  t302 = (v12541 | v12534)
  t303 = (v12563 * v12543)
  t304 = (v12569 + v12565)
  t305 = (v12579 * v12581)
  t306 = (v12571 * v12581)
  t307 = (v12581 - v12602)
  t308 = (v12583 - v12602)
  t309 = (v12602 + v12612)
  t310 = (v12616 - v12612)
  t311 = (v12632 * v12354)
  t312 = (v12653 + v12624)
  t313 = zext<?>(v12665)
  t314 = concat(extract<63:8>(v12666), 0x28)
  t315 = (v12698 * v12679)
  t316 = (v12734 * v12640)
  t317 = (v12738 + v12732)
  t318 = concat(0x0, (((v12214 == 1) ? 0x1 : 0x0) & ((v11997 == 1) ? 0x1 : 0x0)))
  t319 = concat(0x0, ((((v12214 == 1) ? 0x1 : 0x0) & ((v11997 == 1) ? 0x1 : 0x0)) & v10442))
  t320 = zext<?>(v12789)
  t321 = zext<?>(v12794)
  t322 = (v12820 * v12813)
  t323 = (v12813 * v12754)
  t324 = (v12826 + v12750)
  t325 = ((v12822 + v12762) + zext<?>(v12832))
  t326 = (v12861 - v12868)
  t327 = (v12878 + v12870)
  t328 = (v12880 * v12550)
  t329 = (v12888 + v12868)
  t330 = (v13490 * v13492)
  t331 = (v13500 | v13502)
  t332 = -(v13494)
  t333 = (v13521 - v13470)
  t334 = (v13529 * v13504)
  t335 = (v13482 - v13494)
  t336 = (v13549 - v13537)
  t337 = (v13541 - v13494)
  t338 = (v13565 - v13470)
  t339 = (v13581 + v13494)
  t340 = (v13573 - v13537)
  t341 = (v13589 + v13537)
  t342 = (v13557 - v13615)
  t343 = (v13605 + v13615)
  t344 = (v13619 * v13635)
  t345 = (v13627 + v13637)
  t346 = (v13662 * v13664)
  t347 = (v13672 | v13492)
  t348 = (v13679 * v13664)
  t349 = (v13692 * v13690)
  t350 = (v13694 + v13666)
  t351 = (v13686 * v13660)
  t352 = (v13710 * v13664)
  t353 = (v13712 + v13706)
  t354 = (v13698 + v13724)
  t355 = (v13706 - v13724)
  t356 = (v13744 * v13664)
  t357 = (v13664 * v13690)
  t358 = (v13746 + v13736)
  t359 = (v13750 + v13736)
  t360 = (v13754 * v13498)
  t361 = (v13728 + v13770)
  t362 = (v13782 - v13770)
  t363 = (v13784 * v13792)
  t364 = (v13794 + v13774)
  t365 = (v13817 * v13819)
  t366 = (v13821 * v13635)
  t367 = (v13825 + v13819)
  t368 = (v13848 * v13850)
  t369 = (v13852 * v13792)
  t370 = (v13856 + v13850)
  t371 = zext<?>(v13903)
  t372 = (v13994 * v13996)
  t373 = (v14002 * v13996)
  t374 = (v14010 * v14004)
  t375 = (v14012 + v13998)
  t376 = (v13996 * v14008)
  t377 = (v14004 * v13992)
  t378 = (v14028 + v14024)
  t379 = (v14061 + v14032)
  t380 = (v14071 + v14032)
  t381 = (v14083 - v14091)
  t382 = (v14103 + v14095)
  t383 = (v14091 + v14016)
  t384 = (v14105 * v13635)
  t385 = (v14113 + v14121)
  t386 = zext<?>(v14187)
  t387 = concat(extract<63:8>(v14188), (((v11052 == 1) ? 0x1 : 0x0) & ((v10847 == 1) ? 0x1 : 0x0)))
  t388 = concat(extract<63:8>(v14188), ((((v11052 == 1) ? 0x1 : 0x0) & ((v10847 == 1) ? 0x1 : 0x0)) & 0x1))
  t389 = zext<?>(v14205)
  t390 = zext<?>(v14210)
  t391 = zext<?>(v14225)
  t392 = zext<?>(v14300)
  t393 = concat(extract<63:8>(v14301), (((v11590 == 1) ? 0x1 : 0x0) & ((v11393 == 1) ? 0x1 : 0x0)))
  t394 = concat(extract<63:8>(v14301), ((((v11590 == 1) ? 0x1 : 0x0) & ((v11393 == 1) ? 0x1 : 0x0)) & 0x1))
  t395 = zext<?>(v14327)
  t396 = zext<?>(v14332)
  t397 = zext<?>(v14340)
  t398 = (v14619 - v14611)
  t399 = (v14629 + v14621)
  t400 = (v14631 * v14639)
  t401 = (v14647 - v14641)
  t402 = (v14669 - v14611)
  t403 = (v14671 - v14641)
  t404 = (v14679 - v14665)
  t405 = (v14697 + v14695)
  t406 = (v14699 * v14707)
  t407 = (v14713 - v14611)
  t408 = (v14715 - v14641)
  t409 = (v14723 - v14665)
  t410 = (v14731 - v14709)
  t411 = (v14749 + v14747)
  t412 = (v14759 + v14641)
  t413 = (v14767 + v14665)
  t414 = (v14775 + v14709)
  t415 = (v14791 + v14783)
  t416 = (v14751 * v14801)
  t417 = (v14793 + v14803)
  t418 = (v14862 * v14639)
  t419 = (v14852 - v14870)
  t420 = (v14882 + v14874)
  t421 = (v14874 - v14892)
  t422 = (v14904 + v14896)
  t423 = (v14906 * v14707)
  t424 = (v14896 - v14914)
  t425 = (v14926 + v14918)
  t426 = (v14918 - v14936)
  t427 = (v14948 + v14940)
  t428 = (v14950 * v14801)
  t429 = (v14970 + v14870)
  t430 = (v14978 + v14892)
  t431 = (v14986 + v14914)
  t432 = (v14994 + v14936)
  t433 = (v15002 + v14958)
  t434 = (v15018 + v15010)
  t435 = (v15020 + v12356)
  t436 = zext<?>(v15090)
  t437 = (v15205 * v15203)
  t438 = (v15211 >> 0x20)
  t439 = (v15220 >> 0x3c)
  t440 = (v15213 >> (zext<64>(extract<7:0>(v15222)) & 0x3f))
  t441 = (v15229 ^ v15207)
  t442 = (v15238 * v15203)
  t443 = (v15245 ^ v15201)
  t444 = (v15236 << 0xc)
  t445 = (v15256 | v9852)
  t446 = (v15270 * v15249)
  t447 = (v15276 ^ v15201)
  t448 = (v15278 ^ v15272)
  t449 = (v15292 * v15249)
  t450 = (v15298 - v15294)
  t451 = extract<63:56>(v2048)
  t452 = extract<55:48>(v2048)
  t453 = extract<47:40>(v2048)
  t454 = extract<39:32>(v2048)
  t455 = extract<31:24>(v2048)
  t456 = extract<23:16>(v2048)
  t457 = extract<15:8>(v2048)
  t458 = extract<63:56>(v2050)
  t459 = extract<55:48>(v2050)
  t460 = extract<47:40>(v2050)
  t461 = extract<39:32>(v2050)
  t462 = extract<31:24>(v2050)
  t463 = extract<23:16>(v2050)
  t464 = extract<15:8>(v2050)
  t465 = extract<63:56>(v2054)
  t466 = extract<55:48>(v2054)
  t467 = extract<47:40>(v2054)
  t468 = extract<39:32>(v2054)
  t469 = extract<31:24>(v2054)
  t470 = extract<23:16>(v2054)
  t471 = extract<15:8>(v2054)
  t472 = extract<63:56>(v2058)
  t473 = extract<55:48>(v2058)
  t474 = extract<47:40>(v2058)
  t475 = extract<39:32>(v2058)
  t476 = extract<31:24>(v2058)
  t477 = extract<23:16>(v2058)
  t478 = extract<15:8>(v2058)
  t479 = extract<63:56>(v2056)
  t480 = extract<55:48>(v2056)
  t481 = extract<47:40>(v2056)
  t482 = extract<39:32>(v2056)
  t483 = extract<31:24>(v2056)
  t484 = extract<23:16>(v2056)
  t485 = extract<15:8>(v2056)
  t486 = extract<63:56>(v2051)
  t487 = extract<55:48>(v2051)
  t488 = extract<47:40>(v2051)
  t489 = extract<39:32>(v2051)
  t490 = extract<31:24>(v2051)
  t491 = extract<23:16>(v2051)
  t492 = extract<15:8>(v2051)
  t493 = extract<63:56>(v2053)
  t494 = extract<55:48>(v2053)
  t495 = extract<47:40>(v2053)
  t496 = extract<39:32>(v2053)
  t497 = extract<31:24>(v2053)
  t498 = extract<23:16>(v2053)
  t499 = extract<15:8>(v2053)
  t500 = extract<63:56>(v2055)
  t501 = extract<55:48>(v2055)
  t502 = extract<47:40>(v2055)
  t503 = extract<39:32>(v2055)
  t504 = extract<31:24>(v2055)
  t505 = extract<23:16>(v2055)
  t506 = extract<15:8>(v2055)
  t507 = extract<63:56>(v2057)
  t508 = extract<55:48>(v2057)
  t509 = extract<47:40>(v2057)
  t510 = extract<39:32>(v2057)
  t511 = extract<31:24>(v2057)
  t512 = extract<23:16>(v2057)
  t513 = extract<15:8>(v2057)
  t514 = extract<63:56>(v2403)
  t515 = extract<55:48>(v2403)
  t516 = extract<47:40>(v2403)
  t517 = extract<39:32>(v2403)
  t518 = extract<31:24>(v2403)
  t519 = extract<23:16>(v2403)
  t520 = extract<15:8>(v2403)
  t521 = extract<63:56>(v2059)
  t522 = extract<55:48>(v2059)
  t523 = extract<47:40>(v2059)
  t524 = extract<39:32>(v2059)
  t525 = extract<31:24>(v2059)
  t526 = extract<23:16>(v2059)
  t527 = extract<15:8>(v2059)
  t528 = extract<63:56>(v2049)
  t529 = extract<55:48>(v2049)
  t530 = extract<47:40>(v2049)
  t531 = extract<39:32>(v2049)
  t532 = extract<31:24>(v2049)
  t533 = extract<23:16>(v2049)
  t534 = extract<15:8>(v2049)
  t535 = extract<63:56>(v3885)
  t536 = extract<55:48>(v3885)
  t537 = extract<47:40>(v3885)
  t538 = extract<39:32>(v3885)
  t539 = extract<31:24>(v3885)
  t540 = extract<23:16>(v3885)
  t541 = extract<15:8>(v3885)
  t542 = extract<63:56>(v3928)
  t543 = extract<55:48>(v3928)
  t544 = extract<47:40>(v3928)
  t545 = extract<39:32>(v3928)
  t546 = extract<31:24>(v3928)
  t547 = extract<23:16>(v3928)
  t548 = extract<15:8>(v3928)
  t549 = extract<63:56>(v3950)
  t550 = extract<55:48>(v3950)
  t551 = extract<47:40>(v3950)
  t552 = extract<39:32>(v3950)
  t553 = extract<31:24>(v3950)
  t554 = extract<23:16>(v3950)
  t555 = extract<15:8>(v3950)
  t556 = extract<63:56>(v3983)
  t557 = extract<55:48>(v3983)
  t558 = extract<47:40>(v3983)
  t559 = extract<39:32>(v3983)
  t560 = extract<31:24>(v3983)
  t561 = extract<23:16>(v3983)
  t562 = extract<15:8>(v3983)
  t563 = extract<63:56>(v4009)
  t564 = extract<55:48>(v4009)
  t565 = extract<47:40>(v4009)
  t566 = extract<39:32>(v4009)
  t567 = extract<31:24>(v4009)
  t568 = extract<23:16>(v4009)
  t569 = extract<15:8>(v4009)
  t570 = extract<63:56>(v4022)
  t571 = extract<55:48>(v4022)
  t572 = extract<47:40>(v4022)
  t573 = extract<39:32>(v4022)
  t574 = extract<31:24>(v4022)
  t575 = extract<23:16>(v4022)
  t576 = extract<15:8>(v4022)
  t577 = extract<63:56>(v4048)
  t578 = extract<55:48>(v4048)
  t579 = extract<47:40>(v4048)
  t580 = extract<39:32>(v4048)
  t581 = extract<31:24>(v4048)
  t582 = extract<23:16>(v4048)
  t583 = extract<15:8>(v4048)
  t584 = extract<63:56>(v4061)
  t585 = extract<55:48>(v4061)
  t586 = extract<47:40>(v4061)
  t587 = extract<39:32>(v4061)
  t588 = extract<31:24>(v4061)
  t589 = extract<23:16>(v4061)
  t590 = extract<15:8>(v4061)
  t591 = extract<63:56>(v4074)
  t592 = extract<55:48>(v4074)
  t593 = extract<47:40>(v4074)
  t594 = extract<39:32>(v4074)
  t595 = extract<31:24>(v4074)
  t596 = extract<23:16>(v4074)
  t597 = extract<15:8>(v4074)
  t598 = extract<63:56>(v4113)
  t599 = extract<55:48>(v4113)
  t600 = extract<47:40>(v4113)
  t601 = extract<39:32>(v4113)
  t602 = extract<31:24>(v4113)
  t603 = extract<23:16>(v4113)
  t604 = extract<15:8>(v4113)
  t605 = extract<63:56>(v4171)
  t606 = extract<55:48>(v4171)
  t607 = extract<47:40>(v4171)
  t608 = extract<39:32>(v4171)
  t609 = extract<31:24>(v4171)
  t610 = extract<23:16>(v4171)
  t611 = extract<15:8>(v4171)
  t612 = extract<63:56>(v4186)
  t613 = extract<55:48>(v4186)
  t614 = extract<47:40>(v4186)
  t615 = extract<39:32>(v4186)
  t616 = extract<31:24>(v4186)
  t617 = extract<23:16>(v4186)
  t618 = extract<15:8>(v4186)
  t619 = extract<63:56>(v4935)
  t620 = extract<55:48>(v4935)
  t621 = extract<47:40>(v4935)
  t622 = extract<39:32>(v4935)
  t623 = extract<31:24>(v4935)
  t624 = extract<23:16>(v4935)
  t625 = extract<15:8>(v4935)
  t626 = (v4955 - v4935)
  t627 = extract<31:0>(v4964)
  t628 = extract<63:56>(v4964)
  t629 = extract<55:48>(v4964)
  t630 = extract<47:40>(v4964)
  t631 = extract<39:32>(v4964)
  t632 = extract<31:24>(v4964)
  t633 = extract<23:16>(v4964)
  t634 = extract<15:8>(v4964)
  t635 = (v4979 + zext<?>(v4973))
  t636 = (v5231 - 0x30)
  t637 = (extract<31:0>(v4982) + zext<?>(v5240))
  t638 = extract<63:56>(v5262)
  t639 = extract<55:48>(v5262)
  t640 = extract<47:40>(v5262)
  t641 = extract<39:32>(v5262)
  t642 = extract<31:24>(v5262)
  t643 = extract<23:16>(v5262)
  t644 = extract<15:8>(v5262)
  t645 = extract<31:0>(v5878)
  t646 = extract<31:0>(v5934)
  t647 = extract<31:0>(v6001)
  t648 = extract<31:0>(v6073)
  t649 = extract<63:56>(v7262)
  t650 = extract<55:48>(v7262)
  t651 = extract<47:40>(v7262)
  t652 = extract<39:32>(v7262)
  t653 = extract<31:24>(v7262)
  t654 = extract<23:16>(v7262)
  t655 = extract<15:8>(v7262)
  t656 = extract<63:56>(v7366)
  t657 = extract<55:48>(v7366)
  t658 = extract<47:40>(v7366)
  t659 = extract<39:32>(v7366)
  t660 = extract<31:24>(v7366)
  t661 = extract<23:16>(v7366)
  t662 = extract<15:8>(v7366)
  t663 = extract<63:56>(v7439)
  t664 = extract<55:48>(v7439)
  t665 = extract<47:40>(v7439)
  t666 = extract<39:32>(v7439)
  t667 = extract<31:24>(v7439)
  t668 = extract<23:16>(v7439)
  t669 = extract<15:8>(v7439)
  t670 = extract<63:56>(v7636)
  t671 = extract<55:48>(v7636)
  t672 = extract<47:40>(v7636)
  t673 = extract<39:32>(v7636)
  t674 = extract<31:24>(v7636)
  t675 = extract<23:16>(v7636)
  t676 = extract<15:8>(v7636)
  t677 = extract<63:56>(v7928)
  t678 = extract<55:48>(v7928)
  t679 = extract<47:40>(v7928)
  t680 = extract<39:32>(v7928)
  t681 = extract<31:24>(v7928)
  t682 = extract<23:16>(v7928)
  t683 = extract<15:8>(v7928)
  t684 = (v8038 - v4935)
  t685 = (extract<31:0>(v8079) + zext<?>(v8073))
  t686 = extract<63:56>(v8179)
  t687 = extract<55:48>(v8179)
  t688 = extract<47:40>(v8179)
  t689 = extract<39:32>(v8179)
  t690 = extract<31:24>(v8179)
  t691 = extract<23:16>(v8179)
  t692 = extract<15:8>(v8179)
  t693 = extract<63:56>(v8733)
  t694 = extract<55:48>(v8733)
  t695 = extract<47:40>(v8733)
  t696 = extract<39:32>(v8733)
  t697 = extract<31:24>(v8733)
  t698 = extract<23:16>(v8733)
  t699 = extract<15:8>(v8733)
  t700 = extract<63:56>(v8773)
  t701 = extract<55:48>(v8773)
  t702 = extract<47:40>(v8773)
  t703 = extract<39:32>(v8773)
  t704 = extract<31:24>(v8773)
  t705 = extract<23:16>(v8773)
  t706 = extract<15:8>(v8773)
  t707 = extract<63:56>(v8786)
  t708 = extract<55:48>(v8786)
  t709 = extract<47:40>(v8786)
  t710 = extract<39:32>(v8786)
  t711 = extract<31:24>(v8786)
  t712 = extract<23:16>(v8786)
  t713 = extract<15:8>(v8786)
  t714 = extract<63:56>(v8940)
  t715 = extract<55:48>(v8940)
  t716 = extract<47:40>(v8940)
  t717 = extract<39:32>(v8940)
  t718 = extract<31:24>(v8940)
  t719 = extract<23:16>(v8940)
  t720 = extract<15:8>(v8940)
  t721 = extract<63:56>(v8983)
  t722 = extract<55:48>(v8983)
  t723 = extract<47:40>(v8983)
  t724 = extract<39:32>(v8983)
  t725 = extract<31:24>(v8983)
  t726 = extract<23:16>(v8983)
  t727 = extract<15:8>(v8983)
  t728 = extract<63:56>(v9024)
  t729 = extract<55:48>(v9024)
  t730 = extract<47:40>(v9024)
  t731 = extract<39:32>(v9024)
  t732 = extract<31:24>(v9024)
  t733 = extract<23:16>(v9024)
  t734 = extract<15:8>(v9024)
  t735 = extract<63:56>(v9052)
  t736 = extract<55:48>(v9052)
  t737 = extract<47:40>(v9052)
  t738 = extract<39:32>(v9052)
  t739 = extract<31:24>(v9052)
  t740 = extract<23:16>(v9052)
  t741 = extract<15:8>(v9052)
  t742 = extract<63:56>(v9065)
  t743 = extract<55:48>(v9065)
  t744 = extract<47:40>(v9065)
  t745 = extract<39:32>(v9065)
  t746 = extract<31:24>(v9065)
  t747 = extract<23:16>(v9065)
  t748 = extract<15:8>(v9065)
  t749 = extract<63:56>(v9078)
  t750 = extract<55:48>(v9078)
  t751 = extract<47:40>(v9078)
  t752 = extract<39:32>(v9078)
  t753 = extract<31:24>(v9078)
  t754 = extract<23:16>(v9078)
  t755 = extract<15:8>(v9078)
  t756 = extract<63:56>(v9117)
  t757 = extract<55:48>(v9117)
  t758 = extract<47:40>(v9117)
  t759 = extract<39:32>(v9117)
  t760 = extract<31:24>(v9117)
  t761 = extract<23:16>(v9117)
  t762 = extract<15:8>(v9117)
  t763 = (extract<31:0>(v9078) * 0x73)
  t764 = extract<7:0>(v9305)
  t765 = (0xfff & extract<31:0>(v9050))
  t766 = extract<63:56>(v9859)
  t767 = extract<55:48>(v9859)
  t768 = extract<47:40>(v9859)
  t769 = extract<39:32>(v9859)
  t770 = extract<31:24>(v9859)
  t771 = extract<23:16>(v9859)
  t772 = extract<15:8>(v9859)
  t773 = extract<63:56>(v9852)
  t774 = extract<55:48>(v9852)
  t775 = extract<47:40>(v9852)
  t776 = extract<39:32>(v9852)
  t777 = extract<31:24>(v9851)
  t778 = extract<23:16>(v9851)
  t779 = extract<15:8>(v9851)
  t780 = (v9995 - v9986)
  t781 = (extract<31:0>(v10004) + zext<?>(v10013))
  t782 = extract<63:56>(v10072)
  t783 = extract<55:48>(v10072)
  t784 = extract<47:40>(v10072)
  t785 = extract<39:32>(v10072)
  t786 = extract<31:24>(v10072)
  t787 = extract<23:16>(v10072)
  t788 = extract<15:8>(v10072)
  t789 = extract<63:56>(v10101)
  t790 = extract<55:48>(v10101)
  t791 = extract<47:40>(v10101)
  t792 = extract<39:32>(v10101)
  t793 = extract<31:24>(v10101)
  t794 = extract<23:16>(v10101)
  t795 = extract<15:8>(v10101)
  t796 = extract<63:56>(v10447)
  t797 = extract<55:48>(v10447)
  t798 = extract<47:40>(v10447)
  t799 = extract<39:32>(v10447)
  t800 = extract<31:24>(v10447)
  t801 = extract<23:16>(v10447)
  t802 = extract<15:8>(v10447)
  t803 = extract<31:0>(v10659)
  t804 = extract<31:0>(v10747)
  t805 = (v10832 - v10839)
  t806 = ((v10847 == 1) ? 0x1 : 0x0)
  t807 = extract<31:0>(v10872)
  t808 = (v10913 - v10920)
  t809 = extract<31:0>(v10971)
  t810 = (v11030 - v11037)
  t811 = extract<31:0>(v11054)
  t812 = extract<31:0>(v11081)
  t813 = extract<63:56>(v11120)
  t814 = extract<55:48>(v11120)
  t815 = extract<47:40>(v11120)
  t816 = extract<39:32>(v11120)
  t817 = extract<31:24>(v11120)
  t818 = extract<23:16>(v11120)
  t819 = extract<15:8>(v11120)
  t820 = ((((v10847 == 1) ? 0x1 : 0x0) & ((v10935 == 1) ? 0x1 : 0x0)) & 0x1)
  t821 = zext<?>(v11166)
  t822 = (v11167 & v11056)
  t823 = extract<63:56>(v11171)
  t824 = extract<55:48>(v11171)
  t825 = extract<47:40>(v11171)
  t826 = extract<39:32>(v11171)
  t827 = extract<31:24>(v11170)
  t828 = extract<23:16>(v11170)
  t829 = extract<15:8>(v11170)
  t830 = extract<31:0>(v11222)
  t831 = extract<31:0>(v11295)
  t832 = (v11378 - v11385)
  t833 = ((v11393 == 1) ? 0x1 : 0x0)
  t834 = extract<31:0>(v11418)
  t835 = (v11457 - v11464)
  t836 = extract<31:0>(v11515)
  t837 = (v11568 - v11575)
  t838 = extract<31:0>(v11592)
  t839 = ((v11590 == 1) ? 0x1 : 0x0)
  t840 = extract<31:0>(v11621)
  t841 = extract<63:56>(v11660)
  t842 = extract<55:48>(v11660)
  t843 = extract<47:40>(v11660)
  t844 = extract<39:32>(v11660)
  t845 = extract<31:24>(v11660)
  t846 = extract<23:16>(v11660)
  t847 = extract<15:8>(v11660)
  t848 = extract<63:56>(v11201)
  t849 = extract<55:48>(v11201)
  t850 = extract<47:40>(v11201)
  t851 = extract<39:32>(v11201)
  t852 = extract<31:24>(v11201)
  t853 = extract<23:16>(v11201)
  t854 = extract<15:8>(v11201)
  t855 = extract<63:56>(v11376)
  t856 = extract<55:48>(v11376)
  t857 = extract<47:40>(v11376)
  t858 = extract<39:32>(v11376)
  t859 = extract<31:24>(v11376)
  t860 = extract<23:16>(v11376)
  t861 = extract<15:8>(v11376)
  t862 = extract<31:0>(v11751)
  t863 = extract<31:0>(v11826)
  t864 = ((((v11393 == 1) ? 0x1 : 0x0) & ((v11479 == 1) ? 0x1 : 0x0)) & 0x1)
  t865 = zext<?>(v11865)
  t866 = (v11866 & v11594)
  t867 = extract<63:56>(v11870)
  t868 = extract<55:48>(v11870)
  t869 = extract<47:40>(v11870)
  t870 = extract<39:32>(v11870)
  t871 = extract<31:24>(v11869)
  t872 = extract<23:16>(v11869)
  t873 = extract<15:8>(v11869)
  t874 = extract<63:56>(v11888)
  t875 = extract<55:48>(v11888)
  t876 = extract<47:40>(v11888)
  t877 = extract<39:32>(v11888)
  t878 = extract<31:24>(v11888)
  t879 = extract<23:16>(v11888)
  t880 = extract<15:8>(v11888)
  t881 = (v11982 - v11989)
  t882 = ((v11997 == 1) ? 0x1 : 0x0)
  t883 = extract<31:0>(v12024)
  t884 = (v12063 - v12070)
  t885 = extract<31:0>(v12119)
  t886 = extract<31:0>(v11999)
  t887 = (v12192 - v12199)
  t888 = extract<31:0>(v12237)
  t889 = extract<63:56>(v12276)
  t890 = extract<55:48>(v12276)
  t891 = extract<47:40>(v12276)
  t892 = extract<39:32>(v12276)
  t893 = extract<31:24>(v12276)
  t894 = extract<23:16>(v12276)
  t895 = extract<15:8>(v12276)
  t896 = ((((v11997 == 1) ? 0x1 : 0x0) & ((v12085 == 1) ? 0x1 : 0x0)) & 0x1)
  t897 = zext<?>(v12338)
  t898 = (v12339 & extract<31:0>(v12216))
  t899 = extract<63:56>(v12356)
  t900 = extract<55:48>(v12356)
  t901 = extract<47:40>(v12356)
  t902 = extract<39:32>(v12356)
  t903 = extract<31:24>(v12356)
  t904 = extract<23:16>(v12356)
  t905 = extract<15:8>(v12356)
  t906 = extract<63:56>(v12405)
  t907 = extract<55:48>(v12405)
  t908 = extract<47:40>(v12405)
  t909 = extract<39:32>(v12405)
  t910 = extract<63:56>(v12513)
  t911 = extract<55:48>(v12513)
  t912 = extract<47:40>(v12513)
  t913 = extract<39:32>(v12513)
  t914 = extract<31:24>(v12513)
  t915 = extract<23:16>(v12513)
  t916 = extract<15:8>(v12513)
  t917 = extract<63:56>(v12534)
  t918 = extract<55:48>(v12534)
  t919 = extract<47:40>(v12534)
  t920 = extract<39:32>(v12534)
  t921 = extract<31:24>(v12534)
  t922 = extract<23:16>(v12534)
  t923 = extract<15:8>(v12534)
  t924 = extract<63:56>(v12587)
  t925 = extract<55:48>(v12587)
  t926 = extract<47:40>(v12587)
  t927 = extract<39:32>(v12587)
  t928 = extract<31:24>(v12587)
  t929 = extract<23:16>(v12587)
  t930 = extract<15:8>(v12587)
  t931 = extract<63:56>(v12354)
  t932 = extract<55:48>(v12354)
  t933 = extract<47:40>(v12354)
  t934 = extract<39:32>(v12354)
  t935 = extract<31:24>(v12342)
  t936 = extract<23:16>(v12342)
  t937 = extract<15:8>(v12342)
  t938 = extract<31:0>(v12387)
  t939 = extract<63:56>(v12711)
  t940 = extract<55:48>(v12711)
  t941 = extract<47:40>(v12711)
  t942 = extract<39:32>(v12711)
  t943 = extract<31:24>(v12711)
  t944 = extract<23:16>(v12711)
  t945 = extract<15:8>(v12711)
  t946 = ((((v12214 == 1) ? 0x1 : 0x0) & ((v11997 == 1) ? 0x1 : 0x0)) & v10442)
  t947 = zext<?>(v12788)
  t948 = (extract<31:0>(v12792) & v12789)
  t949 = extract<63:56>(v12795)
  t950 = extract<55:48>(v12795)
  t951 = extract<47:40>(v12795)
  t952 = extract<39:32>(v12795)
  t953 = extract<31:24>(v12794)
  t954 = extract<23:16>(v12794)
  t955 = extract<15:8>(v12794)
  t956 = extract<63:56>(v12838)
  t957 = extract<55:48>(v12838)
  t958 = extract<47:40>(v12838)
  t959 = extract<39:32>(v12838)
  t960 = extract<31:24>(v12838)
  t961 = extract<23:16>(v12838)
  t962 = extract<15:8>(v12838)
  t963 = extract<63:56>(v13304)
  t964 = extract<55:48>(v13304)
  t965 = extract<47:40>(v13304)
  t966 = extract<39:32>(v13304)
  t967 = extract<31:24>(v13304)
  t968 = extract<23:16>(v13304)
  t969 = extract<15:8>(v13304)
  t970 = extract<63:56>(v13317)
  t971 = extract<55:48>(v13317)
  t972 = extract<47:40>(v13317)
  t973 = extract<39:32>(v13317)
  t974 = extract<31:24>(v13317)
  t975 = extract<23:16>(v13317)
  t976 = extract<15:8>(v13317)
  t977 = extract<63:56>(v12657)
  t978 = extract<55:48>(v12657)
  t979 = extract<47:40>(v12657)
  t980 = extract<39:32>(v12657)
  t981 = extract<31:24>(v12657)
  t982 = extract<23:16>(v12657)
  t983 = extract<15:8>(v12657)
  t984 = extract<63:56>(v13341)
  t985 = extract<55:48>(v13341)
  t986 = extract<47:40>(v13341)
  t987 = extract<39:32>(v13341)
  t988 = extract<31:24>(v13341)
  t989 = extract<23:16>(v13341)
  t990 = extract<15:8>(v13341)
  t991 = extract<63:56>(v13354)
  t992 = extract<55:48>(v13354)
  t993 = extract<47:40>(v13354)
  t994 = extract<39:32>(v13354)
  t995 = extract<31:24>(v13354)
  t996 = extract<23:16>(v13354)
  t997 = extract<15:8>(v13354)
  t998 = extract<63:56>(v12742)
  t999 = extract<55:48>(v12742)
  t1000 = extract<47:40>(v12742)
  t1001 = extract<39:32>(v12742)
  t1002 = extract<31:24>(v12742)
  t1003 = extract<23:16>(v12742)
  t1004 = extract<15:8>(v12742)
  t1005 = extract<63:56>(v13378)
  t1006 = extract<55:48>(v13378)
  t1007 = extract<47:40>(v13378)
  t1008 = extract<39:32>(v13378)
  t1009 = extract<31:24>(v13378)
  t1010 = extract<23:16>(v13378)
  t1011 = extract<15:8>(v13378)
  t1012 = extract<63:56>(v12830)
  t1013 = extract<55:48>(v12830)
  t1014 = extract<47:40>(v12830)
  t1015 = extract<39:32>(v12830)
  t1016 = extract<31:24>(v12830)
  t1017 = extract<23:16>(v12830)
  t1018 = extract<15:8>(v12830)
  t1019 = extract<63:56>(v12892)
  t1020 = extract<55:48>(v12892)
  t1021 = extract<47:40>(v12892)
  t1022 = extract<39:32>(v12892)
  t1023 = extract<31:24>(v12892)
  t1024 = extract<23:16>(v12892)
  t1025 = extract<15:8>(v12892)
  t1026 = extract<63:56>(v13641)
  t1027 = extract<55:48>(v13641)
  t1028 = extract<47:40>(v13641)
  t1029 = extract<39:32>(v13641)
  t1030 = extract<31:24>(v13641)
  t1031 = extract<23:16>(v13641)
  t1032 = extract<15:8>(v13641)
  t1033 = extract<63:56>(v13798)
  t1034 = extract<55:48>(v13798)
  t1035 = extract<47:40>(v13798)
  t1036 = extract<39:32>(v13798)
  t1037 = extract<31:24>(v13798)
  t1038 = extract<23:16>(v13798)
  t1039 = extract<15:8>(v13798)
  t1040 = extract<63:56>(v13829)
  t1041 = extract<55:48>(v13829)
  t1042 = extract<47:40>(v13829)
  t1043 = extract<39:32>(v13829)
  t1044 = extract<31:24>(v13829)
  t1045 = extract<23:16>(v13829)
  t1046 = extract<15:8>(v13829)
  t1047 = (0x1 | v12794)
  t1048 = extract<63:56>(v13904)
  t1049 = extract<55:48>(v13904)
  t1050 = extract<47:40>(v13904)
  t1051 = extract<39:32>(v13904)
  t1052 = extract<31:24>(v13903)
  t1053 = extract<23:16>(v13903)
  t1054 = extract<15:8>(v13903)
  t1055 = extract<63:56>(v13860)
  t1056 = extract<55:48>(v13860)
  t1057 = extract<47:40>(v13860)
  t1058 = extract<39:32>(v13860)
  t1059 = extract<31:24>(v13860)
  t1060 = extract<23:16>(v13860)
  t1061 = extract<15:8>(v13860)
  t1062 = extract<63:56>(v14125)
  t1063 = extract<55:48>(v14125)
  t1064 = extract<47:40>(v14125)
  t1065 = extract<39:32>(v14125)
  t1066 = extract<31:24>(v14125)
  t1067 = extract<23:16>(v14125)
  t1068 = extract<15:8>(v14125)
  t1069 = ((((v11052 == 1) ? 0x1 : 0x0) & ((v10847 == 1) ? 0x1 : 0x0)) & 0x1)
  t1070 = zext<?>(v14204)
  t1071 = (extract<31:0>(v14208) & v14205)
  t1072 = (v14210 | 0x1)
  t1073 = ((((v11590 == 1) ? 0x1 : 0x0) & ((v11393 == 1) ? 0x1 : 0x0)) & 0x1)
  t1074 = zext<?>(v14326)
  t1075 = (extract<31:0>(v14330) & v14327)
  t1076 = (v14332 | 0x1)
  t1077 = extract<63:56>(v14807)
  t1078 = extract<55:48>(v14807)
  t1079 = extract<47:40>(v14807)
  t1080 = extract<39:32>(v14807)
  t1081 = extract<31:24>(v14807)
  t1082 = extract<23:16>(v14807)
  t1083 = extract<15:8>(v14807)
  t1084 = concat(v13381, v13382, v13383, v13384, v13385, v13386, v13387, v13388, v13392, v13393, v13394, v13395, v13396, v13397, v13398, v13399)
  t1085 = extract<63:56>(v15074)
  t1086 = extract<55:48>(v15074)
  t1087 = extract<47:40>(v15074)
  t1088 = extract<39:32>(v15074)
  t1089 = extract<31:24>(v15074)
  t1090 = extract<23:16>(v15074)
  t1091 = extract<15:8>(v15074)
  t1092 = extract<63:56>(v15082)
  t1093 = extract<55:48>(v15082)
  t1094 = extract<47:40>(v15082)
  t1095 = extract<39:32>(v15082)
  t1096 = extract<31:24>(v15082)
  t1097 = extract<23:16>(v15082)
  t1098 = extract<15:8>(v15082)
  t1099 = extract<63:56>(v15115)
  t1100 = extract<55:48>(v15115)
  t1101 = extract<47:40>(v15115)
  t1102 = extract<39:32>(v15115)
  t1103 = extract<31:24>(v15115)
  t1104 = extract<23:16>(v15115)
  t1105 = extract<15:8>(v15115)
  t1106 = extract<63:56>(v15113)
  t1107 = extract<55:48>(v15113)
  t1108 = extract<47:40>(v15113)
  t1109 = extract<39:32>(v15113)
  t1110 = extract<31:24>(v15113)
  t1111 = extract<23:16>(v15113)
  t1112 = extract<15:8>(v15113)
  t1113 = extract<7:0>(v15294)
  t1114 = (0x2 * extract<7:0>(v15294))
  t1115 = (0x3 * extract<7:0>(v15294))
  t1116 = (0x4 * extract<7:0>(v15294))
  t1117 = (0x5 * extract<7:0>(v15294))
  t1118 = (0x6 * extract<7:0>(v15294))
  t1119 = (0x7 * extract<7:0>(v15294))
  t1120 = (0x8 * extract<7:0>(v15294))
  t1121 = (0x9 * extract<7:0>(v15294))
  t1122 = (0xa * extract<7:0>(v15294))
  t1123 = (0xb * extract<7:0>(v15294))
  t1124 = (0xc * extract<7:0>(v15294))
  t1125 = (0xd * extract<7:0>(v15294))
  t1126 = (0xe * extract<7:0>(v15294))
  t1127 = (0xf * extract<7:0>(v15294))
  t1128 = (0x10 * extract<7:0>(v15294))
  t1129 = (0x11 * extract<7:0>(v15294))
  t1130 = (0x12 * extract<7:0>(v15294))
  t1131 = (0x13 * extract<7:0>(v15294))
  t1132 = (0x14 * extract<7:0>(v15294))
  t1133 = (0x15 * extract<7:0>(v15294))
  t1134 = (0x16 * extract<7:0>(v15294))
  t1135 = (0x17 * extract<7:0>(v15294))
  t1136 = (0x18 * extract<7:0>(v15294))
  t1137 = (0x19 * extract<7:0>(v15294))
  t1138 = (0x1a * extract<7:0>(v15294))
  t1139 = (0x1b * extract<7:0>(v15294))
  t1140 = (0x1c * extract<7:0>(v15294))
  t1141 = (0x1d * extract<7:0>(v15294))
  t1142 = (0x1e * extract<7:0>(v15294))
  t1143 = (0x1f * extract<7:0>(v15294))
  t1144 = (0x20 * extract<7:0>(v15294))
  t1145 = (0x21 * extract<7:0>(v15294))
  t1146 = (0x22 * extract<7:0>(v15294))
  t1147 = (0x23 * extract<7:0>(v15294))
  t1148 = (0x24 * extract<7:0>(v15294))
  t1149 = (0x25 * extract<7:0>(v15294))
  t1150 = (0x26 * extract<7:0>(v15294))
  t1151 = (0x27 * extract<7:0>(v15294))
  t1152 = (0x28 * extract<7:0>(v15294))
  t1153 = (0x29 * extract<7:0>(v15294))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410ea369: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141443d91: mov rbp, rsp
    rbp = v2770;

    // 0x141443d9b: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141443da7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141443db6: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141443dcb: mov r15, rax
    r15 = v2822;

    // 0x141443ddf: mov rdi, rcx
    rdi = v2842;

    // 0x141443de2: mov r13, rcx
    r13 = v2842;

    // 0x141443de5: xor rdi, rsi
    rdi = v2844;

    // 0x141443dec: mov rdx, rdi
    rdx = v2857;

    // 0x141443dfe: mov r8, rdi
    r8 = v2857;

    // 0x141443e13: mov r11, r8
    r11 = v2914;

    // 0x141443e20: mov rdi, r13
    rdi = v2848;

    // 0x141443e23: xor rdi, rsi
    rdi = v2920;

    // 0x141443e2a: mov rdx, rdi
    rdx = v2931;

    // 0x141443e31: mov r8, rdi
    r8 = v2931;

    // 0x141443e60: mov r8, r13
    r8 = v2848;

    // 0x141443e63: xor r8, rdi
    r8 = v2991;

    // 0x141443e6a: mov rdx, r8
    rdx = v3002;

    // 0x141443e71: mov r10, r8
    r10 = v3002;

    // 0x141443e80: shr r10, cl
    r10 = v3023;

    // 0x141443e94: mov r8, r11
    r8 = v2918;

    // 0x141443eba: or rcx, rsi
    rcx = v2984;

    // 0x141443ecb: mov r10, r13
    r10 = v2848;

    // 0x141443ece: xor r10, rsi
    r10 = v3115;

    // 0x141443ed5: mov rdx, r10
    rdx = v3126;

    // 0x141443edc: mov rbx, r10
    rbx = v3126;

    // 0x141443f17: imul rdx, rcx
    rdx = v3220;

    // 0x141443f5b: mov rcx, r9
    rcx = v2818;

    // 0x141443f62: mov r9, r12
    r9 = v2673;

    // 0x141443f65: mov r12, rax
    r12 = v3048;

    // 0x141443f75: mov rdi, r13
    rdi = v2848;

    // 0x141443f78: mov r15, r13
    r15 = v2848;

    // 0x141443f7b: xor r15, rdx
    r15 = v3331;

    // 0x141443f82: mov rsi, r15
    rsi = v3344;

    // 0x141443f8f: mov r8, r15
    r8 = v3344;

    // 0x141443fb3: mov rsi, r13
    rsi = v2848;

    // 0x141443fb6: xor rsi, r12
    rsi = v3404;

    // 0x141443fbd: mov r14, rsi
    r14 = v3415;

    // 0x141443fc4: mov r13, rsi
    r13 = v3415;

    // 0x141444005: mov r15, rdi
    r15 = v3333;

    // 0x141444008: xor r15, rdx
    r15 = v3496;

    // 0x14144400f: mov rsi, r15
    rsi = v3518;

    // 0x141444016: mov r12, r15
    r12 = v3518;

    // 0x14144405c: xor rdi, rdx
    rdi = v3614;

    // 0x141444063: mov rsi, rdi
    rsi = v3623;

    // 0x14144406a: mov r15, rdi
    r15 = v3623;

    // 0x1414440a2: imul rbx, rax
    rbx = v3396;

    // 0x1414440b3: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2822;

    // 0x1414440b7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3222;

    // 0x1414440c4: mov r13, qword ptr [rbp - 0x18]
    r13 = v3284;

    // 0x1414440d8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2818;

    // 0x1414440ed: mov r8, rdx
    r8 = v3795;

    // 0x1414440f0: mov r14, rdx
    r14 = v3795;

    // 0x1414440f3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2792;

    // 0x141444104: sub r11, rcx
    r11 = v3830;

    // 0x14144410a: add rbx, rcx
    rbx = v3846;

    // 0x14144412b: xor rdx, qword ptr [r9 + 0x100]
    rdx = t1;

    // 0x141444139: add rbx, r11
    rbx = v3854;

    // 0x141444144: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x14144414f: and rdx, 0xffffffffffffff00
    rdx = t2;

    // 0x141444159: or rcx, rdx
    rcx = t3;

    // 0x14144415c: mov rdx, rcx
    rdx = v3950;

    // 0x141444166: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x141444170: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x141444186: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2054;

    // 0x141444191: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x14144419f: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x1414441ad: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x1414441bb: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x1414441c9: mov rcx, qword ptr [r9 + 0x158]
    rcx = v2059;

    // 0x1414441f3: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x141444224: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v2053;

    // 0x141444243: imul rax, rdx
    rax = t4;

    // 0x14144424e: add rsi, rax
    rsi = t5;

    // 0x14144426a: mov r8, r9
    r8 = v4167;

    // 0x141444286: mov r15, r8
    r15 = v4229;

    // 0x141444299: or rax, rcx
    rax = v4220;

    // 0x14144429e: mov r8, r9
    r8 = v4167;

    // 0x1414442b6: mov rdi, r8
    rdi = v4323;

    // 0x1414442d4: or rax, rcx
    rax = v4379;

    // 0x1414442e1: mov r10, qword ptr [rbp - 0x58]
    r10 = v3191;

    // 0x1414442e5: imul rcx, r10
    rcx = v4395;

    // 0x1414442e9: mov rdx, r14
    rdx = v3799;

    // 0x141444313: or rax, rcx
    rax = v4443;

    // 0x141444330: mov r15, r8
    r15 = v4439;

    // 0x141444333: xor r15, r11
    r15 = v4523;

    // 0x14144433a: mov rsi, r15
    rsi = v4534;

    // 0x141444341: mov rdi, r15
    rdi = v4534;

    // 0x141444353: or rax, rdx
    rax = v4516;

    // 0x141444360: mov r12, r8
    r12 = v4439;

    // 0x141444363: xor r12, rdx
    r12 = v4576;

    // 0x14144436a: mov rsi, r12
    rsi = v4587;

    // 0x141444371: mov r14, r12
    r14 = v4587;

    // 0x1414443a1: mov r11, r8
    r11 = v4439;

    // 0x1414443a4: xor r11, rdx
    r11 = v4649;

    // 0x1414443ab: mov rsi, r11
    rsi = v4671;

    // 0x1414443b2: mov r15, r11
    r15 = v4671;

    // 0x1414443eb: mov rdi, r9
    rdi = v4740;

    // 0x1414443f4: or rdx, rcx
    rdx = v4706;

    // 0x141444405: mov r15, r8
    r15 = v4439;

    // 0x141444408: xor r15, rdx
    r15 = v4768;

    // 0x14144440f: mov rsi, r15
    rsi = v4779;

    // 0x141444416: mov r12, r15
    r12 = v4779;

    // 0x141444454: imul rdi, rcx
    rdi = v4744;

    // 0x14144445f: mov rcx, r8
    rcx = v4884;

    // 0x141444485: mov r12, qword ptr [rbp - 0x88]
    r12 = v4022;

    // 0x14144448c: mov rsi, r12
    rsi = v4931;

    // 0x14144448f: and rsi, r13
    rsi = t6;

    // 0x141444499: lea rax, [r12 + 0x13]
    rax = t7;

    // 0x14144449e: and rax, r13
    rax = t8;

    // 0x1414444a1: mov rdx, r12
    rdx = v4931;

    // 0x1414444a4: shr rdx, 0x29
    rdx = t9;

    // 0x1414444ab: mov ecx, edx
    rcx = t10;

    // 0x1414444ad: mov r15, rdx
    r15 = v4964;

    // 0x1414444b7: adc ecx, 0
    rcx = t11;

    // 0x1414444ba: shl rcx, 0x29
    rcx = t12;

    // 0x1414444be: or rcx, rax
    rcx = t13;

    // 0x1414444c1: sub r9, rcx
    r9 = t14;

    // 0x1414444c4: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3697;

    // 0x1414444c8: imul r9, rbx
    r9 = v5018;

    // 0x1414444cc: mov rdx, r8
    rdx = v4884;

    // 0x1414444cf: sub rdx, rcx
    rdx = t15;

    // 0x1414444d2: add rcx, r9
    rcx = t16;

    // 0x1414444d5: sub rdx, r9
    rdx = t17;

    // 0x1414444d8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3254;

    // 0x1414444df: or r8, qword ptr [rbp - 0x20]
    r8 = v5058;

    // 0x1414444e3: imul rdx, r8
    rdx = v5050;

    // 0x1414444e7: mov cl, byte ptr [rdx + rcx]
    rcx = t18;

    // 0x1414444f4: mov r11, qword ptr [rbp - 0x50]
    r11 = v2818;

    // 0x141444508: mov r10, qword ptr [rbp - 0x80]
    r10 = v3048;

    // 0x141444510: imul rdi, rbx
    rdi = v5096;

    // 0x141444514: mov r9, qword ptr [rbp - 0x78]
    r9 = v3803;

    // 0x14144451e: mov rax, qword ptr [rbp - 0x10]
    rax = v2792;

    // 0x141444528: imul rsi, r8
    rsi = v5112;

    // 0x14144455a: mov rdi, r10
    rdi = v5094;

    // 0x14144455d: imul rsi, rbx
    rsi = v5175;

    // 0x141444564: mov r10, r9
    r10 = v5102;

    // 0x141444570: imul rdx, r8
    rdx = v5193;

    // 0x141444577: lea rdx, [r12 + 0x30]
    rdx = t19;

    // 0x14144457c: and rdx, r13
    rdx = t20;

    // 0x141444583: adc r15d, 0
    r15 = t21;

    // 0x141444587: shl r15, 0x29
    r15 = t22;

    // 0x14144458b: or r15, rdx
    r15 = t23;

    // 0x1414445c1: imul rsi, rbx
    rsi = v5312;

    // 0x1414445d1: imul rdx, r8
    rdx = v5326;

    // 0x1414445e2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4167;

    // 0x141444608: imul rsi, rbx
    rsi = v5396;

    // 0x141444615: mov r9, rax
    r9 = v5120;

    // 0x14144461b: imul rdx, r8
    rdx = v5410;

    // 0x141444652: mov rsi, rdi
    rsi = v5177;

    // 0x141444658: imul rsi, rbx
    rsi = v5492;

    // 0x141444662: imul rdx, r8
    rdx = v5512;

    // 0x1414446ab: mov rdx, r9
    rdx = v5426;

    // 0x1414446f3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4439;

    // 0x1414446fa: xor rdx, rax
    rdx = v5665;

    // 0x141444701: mov rsi, rdx
    rsi = v5676;

    // 0x141444708: mov rdi, rdx
    rdi = v5676;

    // 0x14144472b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3333;

    // 0x14144472f: xor rdx, rax
    rdx = v5722;

    // 0x141444736: mov rsi, rdx
    rsi = v5733;

    // 0x14144473d: mov r8, rdx
    r8 = v5733;

    // 0x141444748: shr r8, cl
    r8 = v5750;

    // 0x14144476e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v5815;

    // 0x141444773: mov rdx, r8
    rdx = v5795;

    // 0x14144478b: add rax, rcx
    rax = v5823;

    // 0x141444798: mov r8, qword ptr [rbp - 0x88]
    r8 = v4022;

    // 0x14144479f: mov rdx, r8
    rdx = v5861;

    // 0x1414447a2: xor rdx, r10
    rdx = t24;

    // 0x1414447a5: imul rdx, r10
    rdx = t25;

    // 0x1414447a9: mov rsi, rdx
    rsi = v5872;

    // 0x1414447ac: shr rsi, 0x3c
    rsi = t26;

    // 0x1414447b0: mov r9, rdx
    r9 = v5872;

    // 0x1414447b8: shr r9, cl
    r9 = t27;

    // 0x1414447bb: mov ecx, esi
    rcx = t28;

    // 0x1414447bd: shr r9, cl
    r9 = t29;

    // 0x1414447c0: xor r9, rdx
    r9 = t30;

    // 0x1414447cd: mov rdi, r8
    rdi = v5861;

    // 0x1414447d0: mov r15, r8
    r15 = v5861;

    // 0x1414447d3: xor rdi, rdx
    rdi = t31;

    // 0x1414447d6: imul rdi, rdx
    rdi = t32;

    // 0x1414447da: mov rsi, rdi
    rsi = v5928;

    // 0x1414447dd: shr rsi, 0x3c
    rsi = t33;

    // 0x1414447e1: mov r8, rdi
    r8 = v5928;

    // 0x1414447e6: shr r8, cl
    r8 = t34;

    // 0x1414447e9: mov ecx, esi
    rcx = t35;

    // 0x1414447eb: shr r8, cl
    r8 = t36;

    // 0x1414447ee: imul r9, r10
    r9 = t37;

    // 0x1414447f2: xor r8, rdi
    r8 = t38;

    // 0x1414447f5: imul r8, rdx
    r8 = t39;

    // 0x1414447f9: xor r9, r8
    r9 = t40;

    // 0x141444806: mov r11, r15
    r11 = v5919;

    // 0x141444809: xor r11, rdx
    r11 = t41;

    // 0x14144480c: imul r11, rdx
    r11 = t42;

    // 0x141444810: mov rsi, r11
    rsi = v5995;

    // 0x141444813: shr rsi, 0x3c
    rsi = t43;

    // 0x141444817: mov r10, r11
    r10 = v5995;

    // 0x14144481c: shr r10, cl
    r10 = t44;

    // 0x14144481f: mov ecx, esi
    rcx = t45;

    // 0x141444821: shr r10, cl
    r10 = t46;

    // 0x14144482e: xor rdi, r9
    rdi = t47;

    // 0x141444831: xor r10, r11
    r10 = t48;

    // 0x141444834: imul r10, rdx
    r10 = t49;

    // 0x141444838: xor r10, r8
    r10 = t50;

    // 0x141444845: mov r9, r15
    r9 = v5919;

    // 0x141444848: xor r9, rdx
    r9 = t51;

    // 0x14144484b: imul r9, rdx
    r9 = t52;

    // 0x14144484f: mov rsi, r9
    rsi = v6067;

    // 0x141444852: shr rsi, 0x3c
    rsi = t53;

    // 0x141444856: mov r11, r9
    r11 = v6067;

    // 0x14144485b: shr r11, cl
    r11 = t54;

    // 0x14144485e: mov ecx, esi
    rcx = t55;

    // 0x141444860: shr r11, cl
    r11 = t56;

    // 0x14144486d: xor rcx, r10
    rcx = t57;

    // 0x141444870: or rcx, rdi
    rcx = t58;

    // 0x141444873: xor r11, r9
    r11 = t59;

    // 0x141444876: imul r11, rdx
    r11 = t60;

    // 0x14144487a: xor r11, r8
    r11 = t61;

    // 0x141444887: xor rdx, r11
    rdx = t62;

    // 0x14144488a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3782;

    // 0x141444896: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5646;

    // 0x1414448a2: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1414448a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3284;

    // 0x1414448c4: mov r14, r8
    r14 = v6212;

    // 0x1414448c9: or rdx, rcx
    rdx = t63;

    // 0x1414448cc: setne dil
    rdi = t64;

    // 0x1414448d0: mov r11, rdi
    r11 = v6232;

    // 0x1414448d6: mov r8, rsi
    r8 = v6236;

    // 0x1414448e3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3333;

    // 0x1414448e7: xor rcx, rdx
    rcx = v6245;

    // 0x1414448ee: mov rsi, rcx
    rsi = v6256;

    // 0x1414448f5: mov r9, rcx
    r9 = v6256;

    // 0x1414448f8: mov rdi, rcx
    rdi = v6256;

    // 0x14144490c: mov r8, r11
    r8 = v6298;

    // 0x141444922: mov rcx, r9
    rcx = v6329;

    // 0x141444928: mov rdi, r14
    rdi = v6216;

    // 0x141444932: sub rcx, r14
    rcx = v6349;

    // 0x14144494c: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3996;

    // 0x141444953: mov r11, r15
    r11 = v6390;

    // 0x14144495d: mov rsi, r11
    rsi = v6401;

    // 0x141444967: mov r9, r10
    r9 = v6178;

    // 0x141444970: mov r14, r11
    r14 = v6401;

    // 0x141444989: add rcx, rax
    rcx = v5851;

    // 0x1414449a3: mov rsi, r15
    rsi = v6390;

    // 0x1414449ad: mov rdi, rsi
    rdi = v6499;

    // 0x1414449b4: mov r10, rsi
    r10 = v6499;

    // 0x1414449dc: mov r8, r15
    r8 = v6390;

    // 0x1414449e6: mov rsi, r8
    rsi = v6572;

    // 0x1414449ed: mov r11, r8
    r11 = v6572;

    // 0x141444a21: mov r8, qword ptr [rbp - 0x20]
    r8 = v3782;

    // 0x141444a30: mov r11, rdi
    r11 = v6652;

    // 0x141444a48: mov r10, r15
    r10 = v6390;

    // 0x141444a52: mov rsi, r10
    rsi = v6691;

    // 0x141444a59: mov r12, r10
    r12 = v6691;

    // 0x141444a8f: mov r9, rsi
    r9 = v6765;

    // 0x141444a9c: mov rcx, r15
    rcx = v6390;

    // 0x141444aa6: mov rsi, rcx
    rsi = v6785;

    // 0x141444aad: mov r15, rcx
    r15 = v6785;

    // 0x141444ab0: mov r8, rcx
    r8 = v6785;

    // 0x141444ac7: mov rcx, r15
    rcx = v6831;

    // 0x141444acd: sub rcx, qword ptr [rbp - 0xd8]
    rcx = v6840;

    // 0x141444ad4: sub rcx, r13
    rcx = v6848;

    // 0x141444ad7: sub rcx, rbx
    rcx = v6856;

    // 0x141444aee: add rax, qword ptr [rbp - 0x28]
    rax = v6882;

    // 0x141444af2: add rax, rbx
    rax = v6890;

    // 0x141444b06: mov r8, r9
    r8 = v6772;

    // 0x141444b0d: add rcx, rdx
    rcx = v6908;

    // 0x141444b10: mov r10, rcx
    r10 = v6933;

    // 0x141444b17: mov rax, qword ptr [rbp - 0x48]
    rax = v4167;

    // 0x141444b1b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4916;

    // 0x141444b39: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4229;

    // 0x141444b51: mov rdx, rdi
    rdx = v7036;

    // 0x141444b58: or rax, rdx
    rax = v6985;

    // 0x141444b75: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6146;

    // 0x141444b84: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6163;

    // 0x141444ba0: or rax, rdx
    rax = v7122;

    // 0x141444bbf: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3983;

    // 0x141444bc6: add rsi, rdx
    rsi = t65;

    // 0x141444bc9: add rdx, qword ptr [rbp - 0x130]
    rdx = t66;

    // 0x141444bd0: mov rax, rsi
    rax = v7157;

    // 0x141444bd3: mov r13, qword ptr [rbp - 0x90]
    r13 = v4862;

    // 0x141444bda: imul rax, r13
    rax = v7173;

    // 0x141444bde: add rcx, rax
    rcx = t67;

    // 0x141444be1: sub rdx, rax
    rdx = t68;

    // 0x141444be4: sub rsi, rax
    rsi = t69;

    // 0x141444be7: mov r14, qword ptr [rbp - 0x38]
    r14 = v6184;

    // 0x141444bef: add rcx, rdx
    rcx = v7181;

    // 0x141444bf2: sub rsi, rdx
    rsi = v7197;

    // 0x141444bf5: or r8, r11
    r8 = v6658;

    // 0x141444bf8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6298;

    // 0x141444bfc: mov rax, rbx
    rax = v7234;

    // 0x141444bff: or rax, r8
    rax = v7227;

    // 0x141444c02: mov rdx, rsi
    rdx = v7219;

    // 0x141444c0d: add rdx, rcx
    rdx = v7211;

    // 0x141444c10: mov r11, qword ptr [rbp - 0x128]
    r11 = v3319;

    // 0x141444c28: imul rcx, qword ptr [rbp - 0x118]
    rcx = t70;

    // 0x141444c30: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4171;

    // 0x141444c37: add rsi, qword ptr [rbp - 0x148]
    rsi = t71;

    // 0x141444c3e: mov rdx, r13
    rdx = v7175;

    // 0x141444c41: imul rdx, rsi
    rdx = v7302;

    // 0x141444c45: add rcx, rdx
    rcx = t72;

    // 0x141444c48: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4186;

    // 0x141444c4f: sub rdi, rdx
    rdi = t73;

    // 0x141444c52: sub rsi, rdx
    rsi = t74;

    // 0x141444c59: add rcx, rdi
    rcx = v7316;

    // 0x141444c5c: sub rsi, rdi
    rsi = v7334;

    // 0x141444c63: add rsi, rcx
    rsi = v7346;

    // 0x141444c6a: mov r12, qword ptr [rbp - 0x50]
    r12 = v2818;

    // 0x141444c79: or rcx, qword ptr [rbp - 0xa8]
    rcx = v3254;

    // 0x141444c80: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4009;

    // 0x141444c87: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4048;

    // 0x141444c8e: sub rsi, rdx
    rsi = t75;

    // 0x141444c91: or rcx, r8
    rcx = v7400;

    // 0x141444c94: mov rax, rbx
    rax = v7234;

    // 0x141444c97: or rcx, rbx
    rcx = v7419;

    // 0x141444c9a: imul rcx, rsi
    rcx = v7411;

    // 0x141444c9e: add rcx, rdx
    rcx = t76;

    // 0x141444cb2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4439;

    // 0x141444cbd: mov r9, qword ptr [rbp - 0x198]
    r9 = v2805;

    // 0x141444cc4: add r9, rdx
    r9 = v7462;

    // 0x141444cc7: mov rcx, r13
    rcx = v7175;

    // 0x141444cce: sub rdx, rcx
    rdx = v7462;

    // 0x141444cd1: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5262;

    // 0x141444cd8: add rbx, rdx
    rbx = v7490;

    // 0x141444cdf: sub r9, rcx
    r9 = v7468;

    // 0x141444ce2: sub r9, rbx
    r9 = v7504;

    // 0x141444cf2: add rdi, rdx
    rdi = v7522;

    // 0x141444cf9: sub rdi, rbx
    rdi = v7529;

    // 0x141444cfc: sub rdi, r9
    rdi = v7541;

    // 0x141444d1a: add rcx, rdi
    rcx = v7569;

    // 0x141444d1d: add rcx, rbx
    rcx = v7500;

    // 0x141444d20: add rcx, r9
    rcx = v7537;

    // 0x141444d27: add rcx, rdx
    rcx = v7597;

    // 0x141444d2a: mov r13, r11
    r13 = v7270;

    // 0x141444d3e: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4061;

    // 0x141444d45: imul r9, rcx
    r9 = t77;

    // 0x141444d49: mov r11, qword ptr [rbp - 0x30]
    r11 = v6772;

    // 0x141444d51: add r9, rcx
    r9 = v7624;

    // 0x141444d5e: mov r14, rsi
    r14 = v7460;

    // 0x141444d61: xor r14, rdi
    r14 = v7644;

    // 0x141444d68: mov rdx, r14
    rdx = v7655;

    // 0x141444d6f: mov rbx, r14
    rbx = v7655;

    // 0x141444d95: mov rcx, rsi
    rcx = v7460;

    // 0x141444d98: xor rcx, r9
    rcx = v7708;

    // 0x141444d9f: mov rdx, rcx
    rdx = v7719;

    // 0x141444da6: mov r14, rcx
    r14 = v7719;

    // 0x141444da9: mov rsi, rcx
    rsi = v7719;

    // 0x141444dfd: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4074;

    // 0x141444e04: imul rdx, rsi
    rdx = t78;

    // 0x141444e15: add rdx, rbx
    rdx = v7820;

    // 0x141444e18: add rbx, rsi
    rbx = v7818;

    // 0x141444e20: sub rdx, rdi
    rdx = v7834;

    // 0x141444e23: imul rdx, qword ptr [rbp - 0x58]
    rdx = v7854;

    // 0x141444e28: mov r14, qword ptr [rbp - 0x38]
    r14 = v6184;

    // 0x141444e2c: or r8, r14
    r8 = v7866;

    // 0x141444e2f: or r8, rax
    r8 = v7426;

    // 0x141444e32: sub rbx, rdi
    rbx = v7842;

    // 0x141444e35: sub rbx, rdx
    rbx = t79;

    // 0x141444e3c: add rdi, rcx
    rdi = v7787;

    // 0x141444e3f: add rdi, rdx
    rdi = t80;

    // 0x141444e4c: add rcx, rdi
    rcx = t81;

    // 0x141444e4f: add rcx, rbx
    rcx = v7920;

    // 0x141444e63: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4100;

    // 0x141444e6a: sub rcx, rsi
    rcx = v7949;

    // 0x141444e72: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4087;

    // 0x141444e79: sbb r8, rdx
    r8 = v7961;

    // 0x141444e7c: mov rdi, r12
    rdi = v7385;

    // 0x141444e7f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3782;

    // 0x141444e86: mov rbx, r11
    rbx = v7630;

    // 0x141444e89: or rbx, r12
    rbx = v7977;

    // 0x141444e94: add rbx, rsi
    rbx = v7951;

    // 0x141444ea7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4022;

    // 0x141444eae: add rsi, 0x20
    rsi = t82;

    // 0x141444ebc: and rsi, rdx
    rsi = t83;

    // 0x141444ebf: mov r9, qword ptr [rbp - 0x180]
    r9 = v4113;

    // 0x141444ec6: sub r9, rcx
    r9 = t84;

    // 0x141444ed3: add r9, rdi
    r9 = t85;

    // 0x141444ed6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4862;

    // 0x141444edd: imul rdx, r9
    rdx = v8057;

    // 0x141444ee8: mov r10, qword ptr [rbp - 0x108]
    r10 = v4964;

    // 0x141444eef: adc r10d, 0
    r10 = t86;

    // 0x141444ef3: shl r10, 0x29
    r10 = t87;

    // 0x141444ef7: sub rsi, rdx
    rsi = t88;

    // 0x141444efa: add rsi, r10
    rsi = t89;

    // 0x141444efd: sub rsi, rcx
    rsi = t90;

    // 0x141444f00: add rsi, rdi
    rsi = t91;

    // 0x141444f07: sub r9, rsi
    r9 = v8057;

    // 0x141444f12: add rdx, rcx
    rdx = t92;

    // 0x141444f15: add rdx, rsi
    rdx = v8153;

    // 0x141444f22: add r14, rdx
    r14 = t93;

    // 0x141444f25: add r14, r9
    r14 = v8171;

    // 0x141444f32: mov rax, qword ptr [rbp - 0x10]
    rax = v7107;

    // 0x141444f44: mov rsi, rax
    rsi = v8189;

    // 0x141444f4a: mov rdi, rax
    rdi = v8199;

    // 0x141444f4d: mov rcx, rdx
    rcx = v8200;

    // 0x141444f53: mov r10, qword ptr [rbp - 0x188]
    r10 = v4139;

    // 0x141444f5a: sub rdi, r10
    rdi = v8204;

    // 0x141444f5d: mov r11, qword ptr [rbp - 0x190]
    r11 = v4126;

    // 0x141444f64: sbb rcx, r11
    rcx = v8208;

    // 0x141444f76: mov rbx, rdi
    rbx = v8251;

    // 0x141444f79: add rbx, r10
    rbx = v8216;

    // 0x141444f7c: mov r12, rcx
    r12 = v8247;

    // 0x141444f9a: mov rax, rsi
    rax = v8197;

    // 0x141444fa3: sub rax, r10
    rax = v8285;

    // 0x141444fa6: sbb rdx, r11
    rdx = v8290;

    // 0x141444fb0: sub rax, rdi
    rax = v8298;

    // 0x141444fb3: sbb rdx, rcx
    rdx = v8306;

    // 0x141444fbd: mov r9, qword ptr [rbp - 0x30]
    r9 = v6772;

    // 0x141444fc9: add rax, rbx
    rax = v8257;

    // 0x141444feb: imul rax, qword ptr [rbp - 0x40]
    rax = v8402;

    // 0x141444ff0: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5795;

    // 0x141445009: add rcx, rax
    rcx = v8410;

    // 0x14144500c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6329;

    // 0x141445020: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6298;

    // 0x141445028: lea rdx, [rcx + rax]
    rdx = v8438;

    // 0x14144503c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6652;

    // 0x141445044: sub r15, rax
    r15 = v8474;

    // 0x141445047: sub r15, rcx
    r15 = v8498;

    // 0x14144505e: add rdx, rcx
    rdx = v8524;

    // 0x141445072: add rcx, rax
    rcx = v8542;

    // 0x141445086: mov r8, qword ptr [rbp - 0x90]
    r8 = v4862;

    // 0x14144508d: imul rax, r8
    rax = v8573;

    // 0x1414450a3: sub rax, rcx
    rax = v8577;

    // 0x1414450b7: sub rax, rdx
    rax = v8595;

    // 0x1414450d5: imul r8, rdi
    r8 = v8639;

    // 0x1414450d9: sub rax, rsi
    rax = v8617;

    // 0x1414450ea: add r8, rcx
    r8 = v8665;

    // 0x1414450ed: add r8, rdx
    r8 = v8673;

    // 0x1414450f0: add r8, rsi
    r8 = v8681;

    // 0x1414450f3: add r8, rax
    r8 = v8689;

    // 0x141445107: mov r12, r13
    r12 = v7609;

    // 0x141445111: pop rbp
    rbp = v2057;

    // 0x140c24d03: mov rbp, rsp
    rbp = v8738;

    // 0x140c24d0d: mov rax, qword ptr [r12]
    rax = v6941;

    // 0x140c24d18: mov rax, qword ptr [r12 + 8]
    rax = v7262;

    // 0x140c24d21: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x140c24d2a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140c24d32: mov r13, qword ptr [r12 + 0x198]
    r13 = v8554;

    // 0x140c24d5a: mov rax, r14
    rax = v8833;

    // 0x140c24d5d: sub rax, r8
    rax = t94;

    // 0x140c24d60: imul rax, rcx
    rax = v8837;

    // 0x140c24d95: mov rdx, rdi
    rdx = v8799;

    // 0x140c24d98: mov r15, rdi
    r15 = v8799;

    // 0x140c24da2: sub rdx, r8
    rdx = t95;

    // 0x140c24da5: add rdx, rcx
    rdx = t96;

    // 0x140c24da8: sub rdx, rax
    rdx = t97;

    // 0x140c24db5: add rcx, rdx
    rcx = t98;

    // 0x140c24db8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v7366;

    // 0x140c24dc4: lea rdx, [rax + r8]
    rdx = t99;

    // 0x140c24dc8: imul rcx, rsi
    rcx = v8932;

    // 0x140c24ddc: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140c24de8: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140c24e0e: mov rax, qword ptr [r12 + 0xe8]
    rax = v7439;

    // 0x140c24e1a: mov rax, qword ptr [r12 + 0xf0]
    rax = v7601;

    // 0x140c24e26: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x140c24e2e: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7636;

    // 0x140c24e3d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140c24e4c: mov r11, qword ptr [r12 + 0x158]
    r11 = v7928;

    // 0x140c24e5b: mov rdi, qword ptr [r12 + 0x168]
    rdi = v8009;

    // 0x140c24e6a: mov rdi, qword ptr [r12 + 0x160]
    rdi = v8001;

    // 0x140c24e79: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8179;

    // 0x140c24e88: mov rdi, qword ptr [r12 + 0x180]
    rdi = v8370;

    // 0x140c24e97: mov rdi, qword ptr [r12 + 0x178]
    rdi = v8362;

    // 0x140c24eb8: mov r9, rax
    r9 = v9156;

    // 0x140c24ed8: or rcx, r9
    rcx = v9171;

    // 0x140c24efc: add rdx, rcx
    rdx = v9285;

    // 0x140c24eff: imul rdx, rsi
    rdx = v9293;

    // 0x140c24f03: imul ecx, r11d, 0x73
    rcx = t100;

    // 0x140c24f18: mov rdx, r10
    rdx = v8996;

    // 0x140c24f35: imul rcx, rsi
    rcx = v9354;

    // 0x140c24f4c: mov rdx, r15
    rdx = v8893;

    // 0x140c24f62: imul rdi, rsi
    rdi = v9397;

    // 0x140c24f89: imul rdi, rsi
    rdi = v9447;

    // 0x140c24fbd: imul rdi, rsi
    rdi = v9502;

    // 0x140c25023: imul rdi, rsi
    rdi = v9609;

    // 0x140c2504a: imul rdi, rsi
    rdi = v9659;

    // 0x140c25071: imul rdi, rsi
    rdi = v9709;

    // 0x140c25098: imul rdi, rsi
    rdi = v9759;

    // 0x140c250d9: and r9d, r8d
    r9 = t101;

    // 0x140c250dc: shr r8, cl
    r8 = t102;

    // 0x140c250e6: imul rdi, rsi
    rdi = v9809;

    // 0x140c2510b: imul rcx, rsi
    rcx = v9911;

    // 0x140c25133: mov r11, rdi
    r11 = v9954;

    // 0x140c2514b: mov r9, qword ptr [rbp - 0x10]
    r9 = v8983;

    // 0x140c2514f: mov rcx, r9
    rcx = v9982;

    // 0x140c25152: and rcx, rax
    rcx = t103;

    // 0x140c25155: lea rdi, [r9 + 0x18]
    rdi = t104;

    // 0x140c25159: and rdi, rax
    rdi = t105;

    // 0x140c2515c: mov rax, r9
    rax = v9982;

    // 0x140c2515f: shr rax, 0x24
    rax = t106;

    // 0x140c25166: adc eax, 0
    rax = t107;

    // 0x140c25169: shl rax, 0x24
    rax = t108;

    // 0x140c2516d: sub rdi, r14
    rdi = t109;

    // 0x140c25170: add rdi, rax
    rdi = t110;

    // 0x140c25183: imul rdi, r11
    rdi = v10043;

    // 0x140c25187: add r14, rdi
    r14 = t111;

    // 0x140c2518e: sub rax, rdi
    rax = t112;

    // 0x140c2519b: add rcx, rax
    rcx = t113;

    // 0x140c251ce: add rdi, rax
    rdi = v10139;

    // 0x140c251db: mov r8, qword ptr [rbp - 0x20]
    r8 = v8970;

    // 0x140c251df: mov r9, r8
    r9 = v10163;

    // 0x140c251e9: mov rdx, r9
    rdx = v10174;

    // 0x140c251f7: mov r10, r9
    r10 = v10174;

    // 0x140c25211: mov r11, r8
    r11 = v10163;

    // 0x140c2521b: mov rdx, r11
    rdx = v10242;

    // 0x140c25222: mov r9, r11
    r9 = v10242;

    // 0x140c2523d: mov r15, r8
    r15 = v10163;

    // 0x140c25247: mov rdx, r15
    rdx = v10290;

    // 0x140c2524e: mov rbx, r15
    rbx = v10290;

    // 0x140c25262: mov r12, r9
    r12 = v10330;

    // 0x140c25279: mov r11, r8
    r11 = v10163;

    // 0x140c25283: mov rdx, r11
    rdx = v10365;

    // 0x140c2528a: mov r14, r11
    r14 = v10365;

    // 0x140c252bf: mov r9, qword ptr [rbp - 0x18]
    r9 = v10101;

    // 0x140c252c3: imul r9, rsi
    r9 = v10445;

    // 0x140c252e1: imul rdi, rsi
    rdi = v10153;

    // 0x140c252e5: add rdi, r9
    rdi = v10479;

    // 0x140c2531c: mov rdx, r8
    rdx = v10555;

    // 0x140c25323: mov r14, r8
    r14 = v10555;

    // 0x140c25351: mov rsi, rax
    rsi = v10620;

    // 0x140c25362: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8983;

    // 0x140c25366: mov r8, rdi
    r8 = v10642;

    // 0x140c25369: xor r8, rax
    r8 = t114;

    // 0x140c2536c: imul r8, rax
    r8 = t115;

    // 0x140c25370: mov rdx, r8
    rdx = v10653;

    // 0x140c25373: shr rdx, 0x3c
    rdx = t116;

    // 0x140c25377: mov r14, r13
    r14 = v8801;

    // 0x140c25387: mov r10, r8
    r10 = v10653;

    // 0x140c2538c: shr r10, cl
    r10 = t117;

    // 0x140c2538f: mov ecx, edx
    rcx = t118;

    // 0x140c25391: shr r10, cl
    r10 = t119;

    // 0x140c25394: xor r10, r8
    r10 = t120;

    // 0x140c25397: imul r10, rax
    r10 = t121;

    // 0x140c253a5: mov r11, rdi
    r11 = v10642;

    // 0x140c253a8: mov r9, rdi
    r9 = v10642;

    // 0x140c253ab: xor r11, rax
    r11 = t122;

    // 0x140c253ae: imul r11, rax
    r11 = t123;

    // 0x140c253b2: mov rdx, r11
    rdx = v10741;

    // 0x140c253b5: shr rdx, 0x3c
    rdx = t124;

    // 0x140c253b9: mov r8, r11
    r8 = v10741;

    // 0x140c253c0: shr r8, cl
    r8 = t125;

    // 0x140c253c3: mov ecx, edx
    rcx = t126;

    // 0x140c253c5: shr r8, cl
    r8 = t127;

    // 0x140c253c8: xor r8, r11
    r8 = t128;

    // 0x140c253cb: imul r8, rax
    r8 = t129;

    // 0x140c253cf: mov r13, r15
    r13 = v10522;

    // 0x140c253d6: mov r15, qword ptr [rbp - 0xd8]
    r15 = v8820;

    // 0x140c253ed: sub rax, r13
    rax = v10805;

    // 0x140c253fa: imul rax, rcx
    rax = v10807;

    // 0x140c253fe: xor r10, r8
    r10 = t130;

    // 0x140c2540e: sete r12b
    r12 = t131;

    // 0x140c25420: mov r11, r9
    r11 = v10732;

    // 0x140c25423: xor r11, r10
    r11 = t132;

    // 0x140c25426: imul r11, r10
    r11 = t133;

    // 0x140c2542a: mov rdx, r11
    rdx = v10866;

    // 0x140c2542d: shr rdx, 0x3c
    rdx = t134;

    // 0x140c25431: mov rbx, r11
    rbx = v10866;

    // 0x140c25438: shr rbx, cl
    rbx = t135;

    // 0x140c2543b: mov ecx, edx
    rcx = t136;

    // 0x140c2543d: shr rbx, cl
    rbx = t137;

    // 0x140c25440: xor rbx, r11
    rbx = t138;

    // 0x140c25443: imul rbx, r10
    rbx = t139;

    // 0x140c25447: xor rbx, r8
    rbx = t140;

    // 0x140c25459: sete dl
    rdx = t141;

    // 0x140c2545c: mov rdi, rdx
    rdi = v10937;

    // 0x140c25470: mov r11, r9
    r11 = v10732;

    // 0x140c25473: mov r10, r9
    r10 = v10732;

    // 0x140c25476: xor r11, rbx
    r11 = t142;

    // 0x140c25479: imul r11, rbx
    r11 = t143;

    // 0x140c2547d: mov rdx, r11
    rdx = v10965;

    // 0x140c25480: shr rdx, 0x3c
    rdx = t144;

    // 0x140c25484: mov r14, r11
    r14 = v10965;

    // 0x140c25490: shr r14, cl
    r14 = t145;

    // 0x140c25493: mov ecx, edx
    rcx = t146;

    // 0x140c25495: shr r14, cl
    r14 = t147;

    // 0x140c25498: xor r14, r11
    r14 = t148;

    // 0x140c2549b: imul r14, rbx
    r14 = t149;

    // 0x140c2549f: and r12b, dil
    r12 = t150;

    // 0x140c254a2: and r12b, r15b
    r12 = t151;

    // 0x140c254a5: xor r14, r8
    r14 = t152;

    // 0x140c254b7: sete dl
    rdx = t153;

    // 0x140c254ba: mov edi, edx
    rdi = t154;

    // 0x140c254cc: xor r10, r14
    r10 = t155;

    // 0x140c254cf: imul r10, r14
    r10 = t156;

    // 0x140c254d3: mov rdx, r10
    rdx = v11075;

    // 0x140c254d6: shr rdx, 0x3c
    rdx = t157;

    // 0x140c254da: mov rsi, r10
    rsi = v11075;

    // 0x140c254e0: shr rsi, cl
    rsi = t158;

    // 0x140c254e3: mov ecx, edx
    rcx = t159;

    // 0x140c254e5: shr rsi, cl
    rsi = t160;

    // 0x140c254e8: xor rsi, r10
    rsi = t161;

    // 0x140c254eb: imul rsi, r14
    rsi = t162;

    // 0x140c254ef: xor rsi, r8
    rsi = t163;

    // 0x140c254f9: add rax, r13
    rax = v10828;

    // 0x140c254fc: mov rcx, rsi
    rcx = v11120;

    // 0x140c254ff: sub rcx, rax
    rcx = t164;

    // 0x140c2550c: add rdx, rcx
    rdx = t165;

    // 0x140c2550f: movzx ecx, r12b
    rcx = t166;

    // 0x140c25513: and ecx, edi
    rcx = t167;

    // 0x140c2551c: imul rdx, rcx
    rdx = t168;

    // 0x140c25520: add rdx, rax
    rdx = t169;

    // 0x140c25523: mov r15, rdx
    r15 = v11193;

    // 0x140c25530: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8786;

    // 0x140c25534: mov rax, rsi
    rax = v11205;

    // 0x140c25537: xor rax, r10
    rax = t170;

    // 0x140c2553a: imul rax, r10
    rax = t171;

    // 0x140c2553e: mov r8, rax
    r8 = v11216;

    // 0x140c25541: shr r8, 0x3c
    r8 = t172;

    // 0x140c25545: mov r14, qword ptr [rbp - 0x40]
    r14 = v8801;

    // 0x140c25552: mov r9, rax
    r9 = v11216;

    // 0x140c25557: shr r9, cl
    r9 = v11248;

    // 0x140c2555a: mov ecx, r8d
    rcx = t173;

    // 0x140c2555d: shr r9, cl
    r9 = t174;

    // 0x140c25560: xor r9, rax
    r9 = t175;

    // 0x140c2556d: mov rbx, rsi
    rbx = v11205;

    // 0x140c25570: mov rdi, rsi
    rdi = v11205;

    // 0x140c25573: xor rbx, r11
    rbx = t176;

    // 0x140c25576: imul rbx, r11
    rbx = t177;

    // 0x140c2557a: mov r8, rbx
    r8 = v11289;

    // 0x140c2557d: shr r8, 0x3c
    r8 = t178;

    // 0x140c25581: mov rax, rbx
    rax = v11289;

    // 0x140c25586: shr rax, cl
    rax = v11302;

    // 0x140c25589: mov ecx, r8d
    rcx = t179;

    // 0x140c2558c: shr rax, cl
    rax = t180;

    // 0x140c2558f: imul r9, r10
    r9 = t181;

    // 0x140c25593: xor rax, rbx
    rax = t182;

    // 0x140c25596: imul rax, r11
    rax = t183;

    // 0x140c2559a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9954;

    // 0x140c255b0: sub r8, r15
    r8 = t184;

    // 0x140c255bd: imul r8, rcx
    r8 = v11351;

    // 0x140c255c1: mov r13, r8
    r13 = v11372;

    // 0x140c255c4: xor r9, rax
    r9 = t185;

    // 0x140c255d4: sete bl
    rbx = t186;

    // 0x140c255e4: mov r10, rdi
    r10 = v11280;

    // 0x140c255e7: xor r10, r9
    r10 = t187;

    // 0x140c255ea: imul r10, r9
    r10 = t188;

    // 0x140c255ee: mov r8, r10
    r8 = v11412;

    // 0x140c255f1: shr r8, 0x3c
    r8 = t189;

    // 0x140c255f5: mov r11, r10
    r11 = v11412;

    // 0x140c255fa: shr r11, cl
    r11 = v11425;

    // 0x140c255fd: mov ecx, r8d
    rcx = t190;

    // 0x140c25600: shr r11, cl
    r11 = t191;

    // 0x140c25603: xor r11, r10
    r11 = t192;

    // 0x140c25606: imul r11, r9
    r11 = t193;

    // 0x140c2560a: xor r11, rax
    r11 = t194;

    // 0x140c2561d: sete r8b
    r8 = t195;

    // 0x140c25621: mov r14, r8
    r14 = v11481;

    // 0x140c25635: mov r10, rdi
    r10 = v11280;

    // 0x140c25638: mov r12, rdi
    r12 = v11280;

    // 0x140c2563b: xor r10, r9
    r10 = t196;

    // 0x140c2563e: imul r10, r9
    r10 = t197;

    // 0x140c25642: mov r8, r10
    r8 = v11509;

    // 0x140c25645: shr r8, 0x3c
    r8 = t198;

    // 0x140c25649: mov r11, r10
    r11 = v11509;

    // 0x140c2564e: shr r11, cl
    r11 = v11522;

    // 0x140c25651: mov ecx, r8d
    rcx = t199;

    // 0x140c25654: shr r11, cl
    r11 = t200;

    // 0x140c25657: xor r11, r10
    r11 = t201;

    // 0x140c2565a: imul r11, r9
    r11 = t202;

    // 0x140c2565e: and bl, r14b
    rbx = t203;

    // 0x140c25661: and bl, sil
    rbx = t204;

    // 0x140c25664: xor r11, rax
    r11 = t205;

    // 0x140c25676: sete sil
    rsi = t206;

    // 0x140c2567a: mov edi, esi
    rdi = t207;

    // 0x140c2568c: mov r10, r12
    r10 = v11500;

    // 0x140c2568f: xor r10, r9
    r10 = t208;

    // 0x140c25692: imul r10, r9
    r10 = t209;

    // 0x140c25696: mov r8, r10
    r8 = v11615;

    // 0x140c25699: shr r8, 0x3c
    r8 = t210;

    // 0x140c2569d: mov rsi, r10
    rsi = v11615;

    // 0x140c256a2: shr rsi, cl
    rsi = v11628;

    // 0x140c256a5: mov ecx, r8d
    rcx = t211;

    // 0x140c256a8: shr rsi, cl
    rsi = t212;

    // 0x140c256ab: xor rsi, r10
    rsi = t213;

    // 0x140c256ae: imul rsi, r9
    rsi = t214;

    // 0x140c256b2: xor rsi, rax
    rsi = t215;

    // 0x140c256bc: mov rax, rsi
    rax = v11660;

    // 0x140c256bf: mov r10, r15
    r10 = v11201;

    // 0x140c256c9: sub rax, r15
    rax = t216;

    // 0x140c256cc: mov r12, r13
    r12 = v11376;

    // 0x140c256d3: sub rax, r13
    rax = t217;

    // 0x140c256e0: add r13, rax
    r13 = t218;

    // 0x140c256ed: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8983;

    // 0x140c256f1: mov r11, rsi
    r11 = v11734;

    // 0x140c256f4: xor r11, rax
    r11 = t219;

    // 0x140c256f7: imul r11, rax
    r11 = t220;

    // 0x140c256fb: mov r8, r11
    r8 = v11745;

    // 0x140c256fe: shr r8, 0x3c
    r8 = t221;

    // 0x140c25702: mov r15, qword ptr [rbp - 0x40]
    r15 = v8801;

    // 0x140c2570f: mov r9, r11
    r9 = v11745;

    // 0x140c25714: shr r9, cl
    r9 = t222;

    // 0x140c25717: mov ecx, r8d
    rcx = t223;

    // 0x140c2571a: shr r9, cl
    r9 = t224;

    // 0x140c2571d: xor r9, r11
    r9 = t225;

    // 0x140c25720: imul r9, rax
    r9 = t226;

    // 0x140c2572e: mov r11, rsi
    r11 = v11734;

    // 0x140c25731: xor r11, rax
    r11 = t227;

    // 0x140c25734: imul r11, rax
    r11 = t228;

    // 0x140c25738: mov r8, r11
    r8 = v11820;

    // 0x140c2573b: shr r8, 0x3c
    r8 = t229;

    // 0x140c2573f: mov r14, r11
    r14 = v11820;

    // 0x140c25744: shr r14, cl
    r14 = t230;

    // 0x140c25747: mov ecx, r8d
    rcx = t231;

    // 0x140c2574a: shr r14, cl
    r14 = t232;

    // 0x140c2574d: xor r14, r11
    r14 = t233;

    // 0x140c25750: imul r14, rax
    r14 = t234;

    // 0x140c25754: movzx eax, bl
    rax = t235;

    // 0x140c25757: and eax, edi
    rax = t236;

    // 0x140c25760: imul r13, rax
    r13 = t237;

    // 0x140c25768: lea r11, [r12 + r13]
    r11 = t238;

    // 0x140c2576c: add r11, r10
    r11 = t239;

    // 0x140c2576f: mov rax, r15
    rax = v11758;

    // 0x140c2577c: mov r10, qword ptr [rbp - 0x28]
    r10 = v8880;

    // 0x140c2578d: sub rbx, r11
    rbx = t240;

    // 0x140c25790: add r11, qword ptr [rbp - 0xf0]
    r11 = t241;

    // 0x140c257a1: imul rbx, rax
    rbx = v11941;

    // 0x140c257a5: add r11, rbx
    r11 = t242;

    // 0x140c257a8: xor r14, r9
    r14 = t243;

    // 0x140c257b8: sete r13b
    r13 = t244;

    // 0x140c257ca: mov r8, rsi
    r8 = v11734;

    // 0x140c257cd: mov rdi, rsi
    rdi = v11734;

    // 0x140c257d0: xor r8, r14
    r8 = t245;

    // 0x140c257d3: imul r8, r14
    r8 = t246;

    // 0x140c257d7: mov rax, r8
    rax = v12018;

    // 0x140c257da: shr rax, 0x3c
    rax = t247;

    // 0x140c257de: mov r12, r8
    r12 = v12018;

    // 0x140c257e3: shr r12, cl
    r12 = t248;

    // 0x140c257e6: mov ecx, eax
    rcx = t249;

    // 0x140c257e8: shr r12, cl
    r12 = t250;

    // 0x140c257eb: xor r12, r8
    r12 = t251;

    // 0x140c257ee: imul r12, r14
    r12 = t252;

    // 0x140c257f2: xor r12, r9
    r12 = t253;

    // 0x140c25804: sete cl
    rcx = t254;

    // 0x140c25807: mov rax, rcx
    rax = v12087;

    // 0x140c2581b: mov r14, rsi
    r14 = v11734;

    // 0x140c2581e: xor r14, r15
    r14 = t255;

    // 0x140c25821: imul r14, r15
    r14 = t256;

    // 0x140c25825: mov r8, r14
    r8 = v12113;

    // 0x140c25828: shr r8, 0x3c
    r8 = t257;

    // 0x140c2582c: mov r12, r14
    r12 = v12113;

    // 0x140c25831: shr r12, cl
    r12 = t258;

    // 0x140c25834: mov ecx, r8d
    rcx = t259;

    // 0x140c25837: shr r12, cl
    r12 = t260;

    // 0x140c2583a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10072;

    // 0x140c2583e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10447;

    // 0x140c25842: mov r8, qword ptr [rbp - 0x68]
    r8 = v10483;

    // 0x140c2584a: xor r12, r14
    r12 = t261;

    // 0x140c2584d: imul r12, r15
    r12 = t262;

    // 0x140c25851: mov esi, r13d
    rsi = t263;

    // 0x140c25854: and sil, al
    rsi = t264;

    // 0x140c25857: and sil, r10b
    rsi = t265;

    // 0x140c2585a: xor r12, r9
    r12 = t266;

    // 0x140c2586d: sete r15b
    r15 = t267;

    // 0x140c2587b: mov r14, rdi
    r14 = v12009;

    // 0x140c2587e: mov r13, rdi
    r13 = v12009;

    // 0x140c25881: xor r14, rax
    r14 = t268;

    // 0x140c25884: imul r14, rax
    r14 = t269;

    // 0x140c25888: mov r8, r14
    r8 = v12231;

    // 0x140c2588b: shr r8, 0x3c
    r8 = t270;

    // 0x140c2588f: mov r12, r14
    r12 = v12231;

    // 0x140c25894: shr r12, cl
    r12 = t271;

    // 0x140c25897: mov ecx, r8d
    rcx = t272;

    // 0x140c2589a: shr r12, cl
    r12 = t273;

    // 0x140c2589d: xor r12, r14
    r12 = t274;

    // 0x140c258a0: imul r12, rax
    r12 = t275;

    // 0x140c258a4: xor r12, r9
    r12 = t276;

    // 0x140c258ab: mov rax, r12
    rax = v12276;

    // 0x140c258ae: sub rax, qword ptr [rbp - 0xf8]
    rax = t277;

    // 0x140c258b5: sub rax, qword ptr [rbp - 0x50]
    rax = t278;

    // 0x140c258b9: sub rax, qword ptr [rbp - 0x58]
    rax = t279;

    // 0x140c258bd: sub rax, rbx
    rax = t280;

    // 0x140c258ca: add rcx, rax
    rcx = t281;

    // 0x140c258cd: movzx eax, sil
    rax = t282;

    // 0x140c258d1: and eax, r15d
    rax = t283;

    // 0x140c258d4: imul rcx, rax
    rcx = t284;

    // 0x140c258d8: mov r10, rax
    r10 = v12343;

    // 0x140c258db: add rcx, r11
    rcx = t285;

    // 0x140c258f0: mov r8, qword ptr [rbp - 0x70]
    r8 = v8773;

    // 0x140c258f4: imul rcx, r8
    rcx = t286;

    // 0x140c258fb: mov dil, byte ptr [rbp - 2]
    rdi = t287;

    // 0x140c25908: or rsi, qword ptr [rbp - 0x98]
    rsi = v11870;

    // 0x140c2590f: mov rdx, rsi
    rdx = v12405;

    // 0x140c25912: mov r11, rsi
    r11 = v12405;

    // 0x140c25919: imul rdx, r8
    rdx = t288;

    // 0x140c2592b: imul r9, rdx
    r9 = t289;

    // 0x140c2592f: add r9, rcx
    r9 = t290;

    // 0x140c25932: imul r8, rsi
    r8 = t291;

    // 0x140c25936: imul rdx, rax
    rdx = t292;

    // 0x140c2593a: add rdx, r8
    rdx = t293;

    // 0x140c25947: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9065;

    // 0x140c2594e: imul rax, rcx
    rax = t294;

    // 0x140c25952: add rax, rdx
    rax = t295;

    // 0x140c25955: add rcx, rdx
    rcx = t296;

    // 0x140c25958: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11957;

    // 0x140c2595f: imul rcx, rdx
    rcx = v12479;

    // 0x140c25963: sub rax, rcx
    rax = t297;

    // 0x140c25966: add rcx, r9
    rcx = t298;

    // 0x140c25969: imul rax, r10
    rax = t299;

    // 0x140c2596d: add rcx, rax
    rcx = t300;

    // 0x140c25974: mov rcx, rdx
    rcx = v12487;

    // 0x140c25977: or rcx, r10
    rcx = t301;

    // 0x140c2597a: mov rax, r11
    rax = v12414;

    // 0x140c2597d: or rax, rcx
    rax = t302;

    // 0x140c25980: mov r14, rcx
    r14 = v12534;

    // 0x140c25991: imul rcx, rax
    rcx = t303;

    // 0x140c2599f: add rsi, rcx
    rsi = t304;

    // 0x140c259ac: mov rax, qword ptr [rbp - 0x38]
    rax = v8786;

    // 0x140c259b0: imul rbx, rax
    rbx = t305;

    // 0x140c259b4: imul rsi, rax
    rsi = t306;

    // 0x140c259bc: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8940;

    // 0x140c259c3: sub rax, rcx
    rax = t307;

    // 0x140c259c6: imul rax, rdx
    rax = v12604;

    // 0x140c259ca: sub rbx, rcx
    rbx = t308;

    // 0x140c259cd: add rcx, rax
    rcx = t309;

    // 0x140c259d0: sub rbx, rax
    rbx = t310;

    // 0x140c259d3: mov rdx, r10
    rdx = v12354;

    // 0x140c259da: imul rbx, r10
    rbx = t311;

    // 0x140c259de: add rbx, rcx
    rbx = t312;

    // 0x140c259e1: mov eax, edi
    rax = t313;

    // 0x140c259e3: or al, byte ptr [rbp - 0x78]
    rax = t314;

    // 0x140c259e6: mov r10, qword ptr [rbp - 0x120]
    r10 = v9156;

    // 0x140c259ed: mov rcx, r13
    rcx = v12222;

    // 0x140c259f0: sub rcx, r10
    rcx = v12677;

    // 0x140c259f9: mov rsi, rax
    rsi = v12689;

    // 0x140c259fc: or rsi, rdx
    rsi = v12640;

    // 0x140c259ff: imul rsi, rcx
    rsi = t315;

    // 0x140c25a08: add rsi, r10
    rsi = v12705;

    // 0x140c25a19: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8799;

    // 0x140c25a24: imul r11, rdx
    r11 = t316;

    // 0x140c25a28: add r11, rcx
    r11 = t317;

    // 0x140c25a30: mov r8, qword ptr [rbp - 0x138]
    r8 = v9011;

    // 0x140c25a3f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v8998;

    // 0x140c25a49: and r15b, byte ptr [rbp - 3]
    r15 = t318;

    // 0x140c25a4d: and r15b, byte ptr [rbp - 0x28]
    r15 = t319;

    // 0x140c25a51: movzx esi, r15b
    rsi = t320;

    // 0x140c25a55: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12087;

    // 0x140c25a5c: and edi, esi
    rdi = t321;

    // 0x140c25a65: or rdi, rax
    rdi = v12795;

    // 0x140c25a68: mov rax, r9
    rax = v12766;

    // 0x140c25a6b: imul rax, rdi
    rax = t322;

    // 0x140c25a6f: imul rdi, r8
    rdi = t323;

    // 0x140c25a73: add rdi, rcx
    rdi = t324;

    // 0x140c25a76: adc rax, rdx
    rax = t325;

    // 0x140c25a8a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8801;

    // 0x140c25a91: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9024;

    // 0x140c25a95: sub rax, rcx
    rax = t326;

    // 0x140c25aa2: add r9, rax
    r9 = t327;

    // 0x140c25aa5: imul r9, r14
    r9 = t328;

    // 0x140c25aa9: add r9, rcx
    r9 = t329;

    // 0x140c25b0d: mov r14, r8
    r14 = v12981;

    // 0x140c25b10: xor r14, r10
    r14 = v12983;

    // 0x140c25b17: mov rdx, r14
    rdx = v12994;

    // 0x140c25b1e: mov rsi, r14
    rsi = v12994;

    // 0x140c25b3d: mov rdx, r8
    rdx = v12981;

    // 0x140c25b40: xor rdx, r13
    rdx = v13036;

    // 0x140c25b47: mov r12, rdx
    r12 = v13047;

    // 0x140c25b4e: mov r14, rdx
    r14 = v13047;

    // 0x140c25b75: mov r12, r8
    r12 = v12981;

    // 0x140c25b78: xor r12, r10
    r12 = v13102;

    // 0x140c25b7f: mov rdx, r12
    rdx = v13113;

    // 0x140c25b86: mov r13, r12
    r13 = v13113;

    // 0x140c25bb8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9037;

    // 0x140c25bc0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10620;

    // 0x140c25be0: xor r8, r10
    r8 = v13225;

    // 0x140c25be7: mov rdx, r8
    rdx = v13234;

    // 0x140c25bee: mov r15, r8
    r15 = v13234;

    // 0x140c25c15: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8723;

    // 0x140c25c1c: mov r8, qword ptr [rbp - 0x18]
    r8 = v12356;

    // 0x140c25c23: mov r8, qword ptr [rbp - 0x58]
    r8 = v12513;

    // 0x140c25c2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v12587;

    // 0x140c25c37: mov r8, qword ptr [rbp - 0x38]
    r8 = v12711;

    // 0x140c25c49: mov r8, qword ptr [rbp - 0xa0]
    r8 = v12838;

    // 0x140c25c65: mov r11, rcx
    r11 = v13302;

    // 0x140c25c73: add rdx, qword ptr [rbp - 0x80]
    rdx = v12925;

    // 0x140c25c85: sub rax, rsi
    rax = v12919;

    // 0x140c25c92: add rcx, rax
    rcx = v13450;

    // 0x140c25c98: mov r9, qword ptr [rbp - 0xc8]
    r9 = v10815;

    // 0x140c25c9f: imul rcx, r9
    rcx = v13460;

    // 0x140c25ca3: add rsi, rcx
    rsi = v13470;

    // 0x140c25ca9: mov rdx, r12
    rdx = v13482;

    // 0x140c25cac: mov r10, qword ptr [rbp - 0xc0]
    r10 = v11171;

    // 0x140c25cb3: imul rdx, r10
    rdx = t330;

    // 0x140c25cb7: mov r14, qword ptr [rbp - 0x98]
    r14 = v11870;

    // 0x140c25cbe: mov rsi, r14
    rsi = v13498;

    // 0x140c25cc1: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v11359;

    // 0x140c25cc8: or rsi, rbx
    rsi = t331;

    // 0x140c25ccb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10464;

    // 0x140c25cd2: add rdi, rax
    rdi = v13442;

    // 0x140c25cd5: sub rdi, rdx
    rdi = t332;

    // 0x140c25cd8: sub rdi, rcx
    rdi = t333;

    // 0x140c25cdb: imul rdi, rsi
    rdi = t334;

    // 0x140c25cdf: add rax, qword ptr [rbp - 0x140]
    rax = v9859;

    // 0x140c25ce6: sub r12, rdx
    r12 = t335;

    // 0x140c25ce9: sub r12, rdi
    r12 = t336;

    // 0x140c25cec: sub rax, rdx
    rax = t337;

    // 0x140c25cef: sub rax, rcx
    rax = t338;

    // 0x140c25cf2: add rcx, qword ptr [rbp - 0x10]
    rcx = v13470;

    // 0x140c25cf6: add rcx, rdx
    rcx = t339;

    // 0x140c25cf9: sub rax, rdi
    rax = t340;

    // 0x140c25cfc: add rcx, rdi
    rcx = t341;

    // 0x140c25cff: mov r15, qword ptr [rbp - 0x88]
    r15 = v11957;

    // 0x140c25d06: imul rax, r15
    rax = v13597;

    // 0x140c25d0a: sub r12, rax
    r12 = t342;

    // 0x140c25d0d: add rcx, rax
    rcx = t343;

    // 0x140c25d10: mov r13, qword ptr [rbp - 0x30]
    r13 = v12354;

    // 0x140c25d14: imul r12, r13
    r12 = t344;

    // 0x140c25d18: add rcx, r12
    rcx = t345;

    // 0x140c25d30: mov r8, qword ptr [rbp - 0x160]
    r8 = v9052;

    // 0x140c25d37: imul rdi, r8
    rdi = t346;

    // 0x140c25d3b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10620;

    // 0x140c25d3f: or rcx, r9
    rcx = v13468;

    // 0x140c25d42: or rcx, r10
    rcx = t347;

    // 0x140c25d45: imul rcx, r8
    rcx = t348;

    // 0x140c25d53: mov rax, rcx
    rax = v13686;

    // 0x140c25d56: imul rax, rdx
    rax = t349;

    // 0x140c25d5a: add rax, rdi
    rax = t350;

    // 0x140c25d5d: imul rcx, rsi
    rcx = t351;

    // 0x140c25d6b: imul rsi, r8
    rsi = t352;

    // 0x140c25d6f: add rsi, rcx
    rsi = t353;

    // 0x140c25d72: imul rsi, rbx
    rsi = v13716;

    // 0x140c25d76: add rax, rsi
    rax = t354;

    // 0x140c25d79: sub rcx, rsi
    rcx = t355;

    // 0x140c25d86: imul rsi, r8
    rsi = t356;

    // 0x140c25d8a: imul r8, rdx
    r8 = t357;

    // 0x140c25d8e: add rsi, rcx
    rsi = t358;

    // 0x140c25d91: add r8, rcx
    r8 = t359;

    // 0x140c25d94: imul rsi, r14
    rsi = t360;

    // 0x140c25d98: add rax, rsi
    rax = t361;

    // 0x140c25d9b: mov rcx, r8
    rcx = v13762;

    // 0x140c25d9e: sub rcx, rsi
    rcx = t362;

    // 0x140c25da1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12534;

    // 0x140c25da5: imul rcx, rdx
    rcx = t363;

    // 0x140c25da9: add rcx, rax
    rcx = t364;

    // 0x140c25dbd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9065;

    // 0x140c25dc4: imul rax, rcx
    rax = t365;

    // 0x140c25dc8: imul rax, r13
    rax = t366;

    // 0x140c25dcc: add rax, rcx
    rax = t367;

    // 0x140c25de0: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9078;

    // 0x140c25de7: imul rax, rcx
    rax = t368;

    // 0x140c25deb: imul rax, rdx
    rax = t369;

    // 0x140c25def: add rax, rcx
    rax = t370;

    // 0x140c25df2: mov rsi, qword ptr [rbp - 0x170]
    rsi = v9104;

    // 0x140c25df9: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9525;

    // 0x140c25e00: sub rdi, rsi
    rdi = v13870;

    // 0x140c25e03: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9091;

    // 0x140c25e0a: mov r8, qword ptr [rbp - 0x158]
    r8 = v9546;

    // 0x140c25e11: sbb r8, rdx
    r8 = v13882;

    // 0x140c25e14: mov rbx, qword ptr [rbp - 0x28]
    rbx = v8880;

    // 0x140c25e18: mov r10, qword ptr [rbp - 0x40]
    r10 = v8801;

    // 0x140c25e1f: or ebx, dword ptr [rbp - 0x90]
    rbx = t371;

    // 0x140c25e29: mov r9, qword ptr [rbp - 0xd8]
    r9 = v8820;

    // 0x140c25e3e: add rdi, rsi
    rdi = v13868;

    // 0x140c25e59: mov rbx, r11
    rbx = v13413;

    // 0x140c25e6a: mov r8, qword ptr [rbp - 0x180]
    r8 = v9117;

    // 0x140c25e71: imul rsi, r8
    rsi = t372;

    // 0x140c25e75: mov r11, qword ptr [rbp - 0x60]
    r11 = v12405;

    // 0x140c25e79: imul r11, r8
    r11 = t373;

    // 0x140c25e8b: imul rax, r11
    rax = t374;

    // 0x140c25e8f: add rax, rsi
    rax = t375;

    // 0x140c25e92: imul r8, rdi
    r8 = t376;

    // 0x140c25e96: imul r11, rdx
    r11 = t377;

    // 0x140c25e9a: add r11, r8
    r11 = t378;

    // 0x140c25eaa: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8799;

    // 0x140c25ecf: add rsi, r11
    rsi = t379;

    // 0x140c25ed2: add rdx, r11
    rdx = t380;

    // 0x140c25ed5: imul rsi, r15
    rsi = v14075;

    // 0x140c25ed9: sub rdx, rsi
    rdx = t381;

    // 0x140c25ee6: add rdi, rdx
    rdi = t382;

    // 0x140c25ee9: add rsi, rax
    rsi = t383;

    // 0x140c25eec: imul rdi, r13
    rdi = t384;

    // 0x140c25ef0: add rsi, rdi
    rsi = t385;

    // 0x140c25f04: mov r14, qword ptr [rbp - 0x190]
    r14 = v9143;

    // 0x140c25f0b: mov rdi, r14
    rdi = v14146;

    // 0x140c25f1c: mov rax, r14
    rax = v14146;

    // 0x140c25f22: mov r8, rax
    r8 = v14158;

    // 0x140c25f25: add rdx, rdi
    rdx = v14150;

    // 0x140c25f28: mov r13, qword ptr [rbp - 0x198]
    r13 = v9130;

    // 0x140c25f33: add rsi, rdx
    rsi = v14165;

    // 0x140c25f36: mov eax, dword ptr [rbp - 0xa8]
    rax = t386;

    // 0x140c25f3c: and al, byte ptr [rbp - 5]
    rax = t387;

    // 0x140c25f3f: and al, r9b
    rax = t388;

    // 0x140c25f42: movzx eax, al
    rax = t389;

    // 0x140c25f45: mov r12, qword ptr [rbp - 0x118]
    r12 = v10937;

    // 0x140c25f4c: and r12d, eax
    r12 = t390;

    // 0x140c25f52: or r12d, ecx
    r12 = t391;

    // 0x140c25f55: mov r9, r12
    r9 = v14226;

    // 0x140c25f66: mov rdi, r12
    rdi = v14235;

    // 0x140c25f77: mov rax, r12
    rax = v14235;

    // 0x140c25f7d: mov rcx, rax
    rcx = v14251;

    // 0x140c25f80: add rdx, rdi
    rdx = v14243;

    // 0x140c25f87: mov r11, r9
    r11 = v14266;

    // 0x140c25f8e: add r11, rdx
    r11 = v14258;

    // 0x140c25f91: add rcx, r8
    rcx = v14163;

    // 0x140c25f97: mov edx, dword ptr [rbp - 0xa4]
    rdx = t392;

    // 0x140c25f9d: and dl, byte ptr [rbp - 4]
    rdx = t393;

    // 0x140c25fa0: mov rax, qword ptr [rbp - 0xd0]
    rax = v9954;

    // 0x140c25fa7: and dl, al
    rdx = t394;

    // 0x140c25fac: movzx edx, dl
    rdx = t395;

    // 0x140c25faf: mov r10, qword ptr [rbp - 0x100]
    r10 = v11481;

    // 0x140c25fb6: and r10d, edx
    r10 = t396;

    // 0x140c25fb9: or r10d, eax
    r10 = t397;

    // 0x140c25fc6: mov rax, r14
    rax = v14146;

    // 0x140c25fcc: mov r8, rax
    r8 = v14352;

    // 0x140c25fdd: add rdx, rax
    rdx = v14361;

    // 0x140c25fe4: add rsi, rdx
    rsi = v14365;

    // 0x140c25ff5: mov rax, r12
    rax = v14235;

    // 0x140c25ffb: mov rdi, rax
    rdi = v14393;

    // 0x140c25ffe: add rdx, r15
    rdx = v14385;

    // 0x140c26005: add r9, rdx
    r9 = v14400;

    // 0x140c26008: add r8, rax
    r8 = v14393;

    // 0x140c26016: add rcx, r8
    rcx = v14440;

    // 0x140c2602a: mov rax, r14
    rax = v14146;

    // 0x140c2603a: add rdx, r10
    rdx = v14462;

    // 0x140c2603d: mov r10, r13
    r10 = v14173;

    // 0x140c26044: add r10, rdx
    r10 = v14475;

    // 0x140c26047: add rax, rdi
    rax = v14398;

    // 0x140c2604d: sub rax, r8
    rax = v14497;

    // 0x140c26050: sbb r10, rsi
    r10 = v14505;

    // 0x140c26053: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13904;

    // 0x140c2605f: add rax, rcx
    rax = v14444;

    // 0x140c26065: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8723;

    // 0x140c2608d: mov r8, qword ptr [rbp - 0x20]
    r8 = v10620;

    // 0x140c2609f: sub rax, rcx
    rax = v14595;

    // 0x140c260a2: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v10815;

    // 0x140c260a9: imul rax, rbx
    rax = v14597;

    // 0x140c260ad: add rax, rcx
    rax = v14607;

    // 0x140c260b0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11120;

    // 0x140c260b7: sub rdx, rax
    rdx = t398;

    // 0x140c260c4: add rcx, rdx
    rcx = t399;

    // 0x140c260c7: mov r11, qword ptr [rbp - 0xc0]
    r11 = v11171;

    // 0x140c260ce: imul rcx, r11
    rcx = t400;

    // 0x140c260df: sub rdx, rcx
    rdx = t401;

    // 0x140c260e2: mov r14, qword ptr [rbp - 0xb0]
    r14 = v11359;

    // 0x140c260e9: imul rdx, r14
    rdx = v14655;

    // 0x140c260ed: mov rsi, qword ptr [rbp - 0x110]
    rsi = v11660;

    // 0x140c260f4: sub rsi, rax
    rsi = t402;

    // 0x140c260f7: sub rsi, rcx
    rsi = t403;

    // 0x140c260fa: sub rsi, rdx
    rsi = t404;

    // 0x140c260fd: mov rdi, rsi
    rdi = v14687;

    // 0x140c2610a: add rsi, rdi
    rsi = t405;

    // 0x140c2610d: mov r9, qword ptr [rbp - 0x98]
    r9 = v11870;

    // 0x140c26114: imul rsi, r9
    rsi = t406;

    // 0x140c26118: mov rdi, qword ptr [rbp - 0x68]
    rdi = v12276;

    // 0x140c2611c: sub rdi, rax
    rdi = t407;

    // 0x140c2611f: sub rdi, rcx
    rdi = t408;

    // 0x140c26122: sub rdi, rdx
    rdi = t409;

    // 0x140c26125: sub rdi, rsi
    rdi = t410;

    // 0x140c26128: mov r10, rdi
    r10 = v14739;

    // 0x140c26135: add rdi, r10
    rdi = t411;

    // 0x140c2613f: add rax, rcx
    rax = t412;

    // 0x140c26142: add rax, rdx
    rax = t413;

    // 0x140c26145: add rax, rsi
    rax = t414;

    // 0x140c26152: add rcx, rax
    rcx = t415;

    // 0x140c26155: mov r15, qword ptr [rbp - 0x30]
    r15 = v12354;

    // 0x140c26159: imul rdi, r15
    rdi = t416;

    // 0x140c2615d: add rcx, rdi
    rcx = t417;

    // 0x140c2618e: add rcx, rdx
    rcx = v14838;

    // 0x140c26191: imul rcx, rbx
    rcx = v14840;

    // 0x140c261a5: imul rsi, r11
    rsi = t418;

    // 0x140c261a9: sub rdx, rsi
    rdx = t419;

    // 0x140c261b6: add rdi, rdx
    rdi = t420;

    // 0x140c261b9: imul rdi, r14
    rdi = v14884;

    // 0x140c261bd: sub rdx, rdi
    rdx = t421;

    // 0x140c261ca: add r8, rdx
    r8 = t422;

    // 0x140c261cd: imul r8, r9
    r8 = t423;

    // 0x140c261d1: sub rdx, r8
    rdx = t424;

    // 0x140c261de: add r9, rdx
    r9 = t425;

    // 0x140c261e1: imul r9, qword ptr [rbp - 0x88]
    r9 = v14928;

    // 0x140c261e9: sub rdx, r9
    rdx = t426;

    // 0x140c261f6: add r10, rdx
    r10 = t427;

    // 0x140c261f9: imul r10, r15
    r10 = t428;

    // 0x140c261fd: add rax, qword ptr [rbp - 0x188]
    rax = v8996;

    // 0x140c26207: add rax, rsi
    rax = t429;

    // 0x140c2620a: add rax, rdi
    rax = t430;

    // 0x140c2620d: add rax, r8
    rax = t431;

    // 0x140c26210: add rax, r9
    rax = t432;

    // 0x140c26213: add rax, r10
    rax = t433;

    // 0x140c26220: add rcx, rax
    rcx = t434;

    // 0x140c26223: add rcx, qword ptr [rbp - 0x18]
    rcx = t435;

    // 0x140c2622e: pop rbp
    rbp = v8733;

    // 0x1403d3b79: mov rsp, r12
    rsp = v14555;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13317;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12657;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13341;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13354;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t436;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12892;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13641;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13798;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13829;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13860;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14125;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140233e83: mov rdi, r9
    rdi = v15093;

    // 0x140233e86: mov rsi, rdx
    rsi = v15119;

    // 0x140233e89: mov rax, rcx
    rax = v15062;

    // 0x140233e96: mov r9, rcx
    r9 = v15062;

    // 0x140233e99: imul r9, rdx
    r9 = t437;

    // 0x140233e9d: mov r14, r9
    r14 = v15207;

    // 0x140233ea0: shr r14, 0x20
    r14 = t438;

    // 0x140233ea4: mov rcx, r9
    rcx = v15207;

    // 0x140233ea7: shr rcx, 0x3c
    rcx = t439;

    // 0x140233eab: shr r14, cl
    r14 = t440;

    // 0x140233eae: mov rbx, qword ptr [rsp + 0x70]
    rbx = v9859;

    // 0x140233eb3: xor r14, r9
    r14 = t441;

    // 0x140233eb6: imul r14, rdx
    r14 = t442;

    // 0x140233eba: xor r14, rax
    r14 = t443;

    // 0x140233ebd: shl rbx, 0xc
    rbx = t444;

    // 0x140233ec1: or rbx, qword ptr [rsp + 0x78]
    rbx = t445;

    // 0x140233ed0: imul rdx, r14
    rdx = t446;

    // 0x140233ede: xor rcx, rax
    rcx = t447;

    // 0x140233ee1: xor rcx, rdx
    rcx = t448;

    // 0x140233eee: imul rax, r14
    rax = t449;

    // 0x140233ef9: sub r9, rax
    r9 = t450;

    // 0x140233efc: mov rdx, r8
    rdx = v15068;

    // 0x140233eff: mov r8, rbx
    r8 = v15263;

    // 0x140233f02: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t451;
    *(uint8_t*)0x7fff001fee4e = t452;
    *(uint8_t*)0x7fff001fee4d = t453;
    *(uint8_t*)0x7fff001fee4c = t454;
    *(uint8_t*)0x7fff001fee4b = t455;
    *(uint8_t*)0x7fff001fee4a = t456;
    *(uint8_t*)0x7fff001fee49 = t457;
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
    *(uint8_t*)0x7fff001fee77 = t458;
    *(uint8_t*)0x7fff001fee76 = t459;
    *(uint8_t*)0x7fff001fee75 = t460;
    *(uint8_t*)0x7fff001fee74 = t461;
    *(uint8_t*)0x7fff001fee73 = t462;
    *(uint8_t*)0x7fff001fee72 = t463;
    *(uint8_t*)0x7fff001fee71 = t464;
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
    *(uint8_t*)0x7fff001fee97 = t465;
    *(uint8_t*)0x7fff001fee96 = t466;
    *(uint8_t*)0x7fff001fee95 = t467;
    *(uint8_t*)0x7fff001fee94 = t468;
    *(uint8_t*)0x7fff001fee93 = t469;
    *(uint8_t*)0x7fff001fee92 = t470;
    *(uint8_t*)0x7fff001fee91 = t471;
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
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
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
    *(uint8_t*)0x7fff001fef2f = t486;
    *(uint8_t*)0x7fff001fef2e = t487;
    *(uint8_t*)0x7fff001fef2d = t488;
    *(uint8_t*)0x7fff001fef2c = t489;
    *(uint8_t*)0x7fff001fef2b = t490;
    *(uint8_t*)0x7fff001fef2a = t491;
    *(uint8_t*)0x7fff001fef29 = t492;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t493;
    *(uint8_t*)0x7fff001fef3e = t494;
    *(uint8_t*)0x7fff001fef3d = t495;
    *(uint8_t*)0x7fff001fef3c = t496;
    *(uint8_t*)0x7fff001fef3b = t497;
    *(uint8_t*)0x7fff001fef3a = t498;
    *(uint8_t*)0x7fff001fef39 = t499;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t500;
    *(uint8_t*)0x7fff001fef46 = t501;
    *(uint8_t*)0x7fff001fef45 = t502;
    *(uint8_t*)0x7fff001fef44 = t503;
    *(uint8_t*)0x7fff001fef43 = t504;
    *(uint8_t*)0x7fff001fef42 = t505;
    *(uint8_t*)0x7fff001fef41 = t506;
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
    *(uint8_t*)0x7fff001fef67 = t507;
    *(uint8_t*)0x7fff001fef66 = t508;
    *(uint8_t*)0x7fff001fef65 = t509;
    *(uint8_t*)0x7fff001fef64 = t510;
    *(uint8_t*)0x7fff001fef63 = t511;
    *(uint8_t*)0x7fff001fef62 = t512;
    *(uint8_t*)0x7fff001fef61 = t513;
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
    *(uint8_t*)0x7fff001fef97 = t514;
    *(uint8_t*)0x7fff001fef96 = t515;
    *(uint8_t*)0x7fff001fef95 = t516;
    *(uint8_t*)0x7fff001fef94 = t517;
    *(uint8_t*)0x7fff001fef93 = t518;
    *(uint8_t*)0x7fff001fef92 = t519;
    *(uint8_t*)0x7fff001fef91 = t520;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t521;
    *(uint8_t*)0x7fff001fef9e = t522;
    *(uint8_t*)0x7fff001fef9d = t523;
    *(uint8_t*)0x7fff001fef9c = t524;
    *(uint8_t*)0x7fff001fef9b = t525;
    *(uint8_t*)0x7fff001fef9a = t526;
    *(uint8_t*)0x7fff001fef99 = t527;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t528;
    *(uint8_t*)0x7fff001fefb6 = t529;
    *(uint8_t*)0x7fff001fefb5 = t530;
    *(uint8_t*)0x7fff001fefb4 = t531;
    *(uint8_t*)0x7fff001fefb3 = t532;
    *(uint8_t*)0x7fff001fefb2 = t533;
    *(uint8_t*)0x7fff001fefb1 = t534;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14042b6bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410ea37a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410ea38b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141443d90: push rbp
    *(uint8_t*)0x7fff001fee37 = t507;
    *(uint8_t*)0x7fff001fee36 = t508;
    *(uint8_t*)0x7fff001fee35 = t509;
    *(uint8_t*)0x7fff001fee34 = t510;
    *(uint8_t*)0x7fff001fee33 = t511;
    *(uint8_t*)0x7fff001fee32 = t512;
    *(uint8_t*)0x7fff001fee31 = t513;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141443da3: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x141443daf: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v2805;

    // 0x141443dce: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141443e97: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2918;

    // 0x141443efe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141443f0b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3191;

    // 0x141443f0f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3048;

    // 0x141443f1b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3222;

    // 0x141443f2b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdc06e87d8d2110b9;

    // 0x141443f31: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3254;

    // 0x141443f44: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdc06e87d8d2110ba;

    // 0x141443f4a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3284;

    // 0x141443f5e: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x141443ff0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444001: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3333;

    // 0x141444030: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3455;

    // 0x14144403e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144404f: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x14144408b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444096: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14144409e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3697;

    // 0x1414440dc: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x58b4abf7d9a9063c;

    // 0x1414440e2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3782;

    // 0x1414440fa: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3803;

    // 0x141444132: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t535;
    *(uint8_t*)0x7fff001fed06 = t536;
    *(uint8_t*)0x7fff001fed05 = t537;
    *(uint8_t*)0x7fff001fed04 = t538;
    *(uint8_t*)0x7fff001fed03 = t539;
    *(uint8_t*)0x7fff001fed02 = t540;
    *(uint8_t*)0x7fff001fed01 = t541;
    *(uint64_t*)0x7fff001fed00 = v3885;

    // 0x141444148: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t542;
    *(uint8_t*)0x7fff001fecee = t543;
    *(uint8_t*)0x7fff001feced = t544;
    *(uint8_t*)0x7fff001fecec = t545;
    *(uint8_t*)0x7fff001feceb = t546;
    *(uint8_t*)0x7fff001fecea = t547;
    *(uint8_t*)0x7fff001fece9 = t548;
    *(uint64_t*)0x7fff001fece8 = v3928;

    // 0x14144415f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t549;
    *(uint8_t*)0x7fff001fed1e = t550;
    *(uint8_t*)0x7fff001fed1d = t551;
    *(uint8_t*)0x7fff001fed1c = t552;
    *(uint8_t*)0x7fff001fed1b = t553;
    *(uint8_t*)0x7fff001fed1a = t554;
    *(uint8_t*)0x7fff001fed19 = t555;
    *(uint64_t*)0x7fff001fed18 = v3950;

    // 0x141444169: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x141444174: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t556;
    *(uint8_t*)0x7fff001fed26 = t557;
    *(uint8_t*)0x7fff001fed25 = t558;
    *(uint8_t*)0x7fff001fed24 = t559;
    *(uint8_t*)0x7fff001fed23 = t560;
    *(uint8_t*)0x7fff001fed22 = t561;
    *(uint8_t*)0x7fff001fed21 = t562;
    *(uint64_t*)0x7fff001fed20 = v3983;

    // 0x14144417f: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3996;

    // 0x14144418a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t563;
    *(uint8_t*)0x7fff001fecde = t564;
    *(uint8_t*)0x7fff001fecdd = t565;
    *(uint8_t*)0x7fff001fecdc = t566;
    *(uint8_t*)0x7fff001fecdb = t567;
    *(uint8_t*)0x7fff001fecda = t568;
    *(uint8_t*)0x7fff001fecd9 = t569;
    *(uint64_t*)0x7fff001fecd8 = v4009;

    // 0x141444198: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t570;
    *(uint8_t*)0x7fff001fedae = t571;
    *(uint8_t*)0x7fff001fedad = t572;
    *(uint8_t*)0x7fff001fedac = t573;
    *(uint8_t*)0x7fff001fedab = t574;
    *(uint8_t*)0x7fff001fedaa = t575;
    *(uint8_t*)0x7fff001feda9 = t576;
    *(uint64_t*)0x7fff001feda8 = v4022;

    // 0x1414441a6: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4035;

    // 0x1414441b4: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t577;
    *(uint8_t*)0x7fff001fece6 = t578;
    *(uint8_t*)0x7fff001fece5 = t579;
    *(uint8_t*)0x7fff001fece4 = t580;
    *(uint8_t*)0x7fff001fece3 = t581;
    *(uint8_t*)0x7fff001fece2 = t582;
    *(uint8_t*)0x7fff001fece1 = t583;
    *(uint64_t*)0x7fff001fece0 = v4048;

    // 0x1414441c2: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t584;
    *(uint8_t*)0x7fff001fecd6 = t585;
    *(uint8_t*)0x7fff001fecd5 = t586;
    *(uint8_t*)0x7fff001fecd4 = t587;
    *(uint8_t*)0x7fff001fecd3 = t588;
    *(uint8_t*)0x7fff001fecd2 = t589;
    *(uint8_t*)0x7fff001fecd1 = t590;
    *(uint64_t*)0x7fff001fecd0 = v4061;

    // 0x1414441d0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t591;
    *(uint8_t*)0x7fff001fecce = t592;
    *(uint8_t*)0x7fff001feccd = t593;
    *(uint8_t*)0x7fff001feccc = t594;
    *(uint8_t*)0x7fff001feccb = t595;
    *(uint8_t*)0x7fff001fecca = t596;
    *(uint8_t*)0x7fff001fecc9 = t597;
    *(uint64_t*)0x7fff001fecc8 = v4074;

    // 0x1414441de: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v4087;

    // 0x1414441ec: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4100;

    // 0x1414441fa: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t598;
    *(uint8_t*)0x7fff001fecb6 = t599;
    *(uint8_t*)0x7fff001fecb5 = t600;
    *(uint8_t*)0x7fff001fecb4 = t601;
    *(uint8_t*)0x7fff001fecb3 = t602;
    *(uint8_t*)0x7fff001fecb2 = t603;
    *(uint8_t*)0x7fff001fecb1 = t604;
    *(uint64_t*)0x7fff001fecb0 = v4113;

    // 0x141444208: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v4126;

    // 0x141444216: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v4139;

    // 0x14144421d: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v3319;

    // 0x141444247: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t605;
    *(uint8_t*)0x7fff001fed16 = t606;
    *(uint8_t*)0x7fff001fed15 = t607;
    *(uint8_t*)0x7fff001fed14 = t608;
    *(uint8_t*)0x7fff001fed13 = t609;
    *(uint8_t*)0x7fff001fed12 = t610;
    *(uint8_t*)0x7fff001fed11 = t611;
    *(uint64_t*)0x7fff001fed10 = v4171;

    // 0x141444251: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t612;
    *(uint8_t*)0x7fff001fecfe = t613;
    *(uint8_t*)0x7fff001fecfd = t614;
    *(uint8_t*)0x7fff001fecfc = t615;
    *(uint8_t*)0x7fff001fecfb = t616;
    *(uint8_t*)0x7fff001fecfa = t617;
    *(uint8_t*)0x7fff001fecf9 = t618;
    *(uint64_t*)0x7fff001fecf8 = v4186;

    // 0x141444278: cmp eax, edx
    *(bytes<0>*)<sym> = 0x6;

    // 0x14144427d: mov dword ptr [rbp - 0x94], edx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x141444289: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4229;

    // 0x1414442a1: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4167;

    // 0x1414442a9: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414442ad: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1414442b9: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4323;

    // 0x141444304: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x14;

    // 0x141444318: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14144439a: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v4439;

    // 0x141444438: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444446: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4844;

    // 0x14144444d: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4862;

    // 0x141444474: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4916;

    // 0x141444492: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t619;
    *(uint8_t*)0x7fff001fecf6 = t620;
    *(uint8_t*)0x7fff001fecf5 = t621;
    *(uint8_t*)0x7fff001fecf4 = t622;
    *(uint8_t*)0x7fff001fecf3 = t623;
    *(uint8_t*)0x7fff001fecf2 = t624;
    *(uint8_t*)0x7fff001fecf1 = t625;
    *(uint64_t*)0x7fff001fecf0 = v4935;

    // 0x1414444a8: cmp rax, rsi
    *(bytes<0>*)<sym> = t626;

    // 0x1414444ab: mov ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x1414444b0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t628;
    *(uint8_t*)0x7fff001fed2e = t629;
    *(uint8_t*)0x7fff001fed2d = t630;
    *(uint8_t*)0x7fff001fed2c = t631;
    *(uint8_t*)0x7fff001fed2b = t632;
    *(uint8_t*)0x7fff001fed2a = t633;
    *(uint8_t*)0x7fff001fed29 = t634;
    *(uint64_t*)0x7fff001fed28 = v4964;

    // 0x1414444b7: adc ecx, 0
    *(bytes<0>*)<sym> = t635;

    // 0x14144457f: cmp rdx, 0x30
    *(bytes<0>*)<sym> = t636;

    // 0x141444583: adc r15d, 0
    *(bytes<0>*)<sym> = t637;

    // 0x14144458e: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t638;
    *(uint8_t*)0x7fff001fed4e = t639;
    *(uint8_t*)0x7fff001fed4d = t640;
    *(uint8_t*)0x7fff001fed4c = t641;
    *(uint8_t*)0x7fff001fed4b = t642;
    *(uint8_t*)0x7fff001fed4a = t643;
    *(uint8_t*)0x7fff001fed49 = t644;
    *(uint64_t*)0x7fff001fed48 = v5262;

    // 0x14144459f: mov qword ptr [rdx + rcx], r15
    *(uint8_t*)0x7fff001fed67 = t638;
    *(uint8_t*)0x7fff001fed66 = t639;
    *(uint8_t*)0x7fff001fed65 = t640;
    *(uint8_t*)0x7fff001fed64 = t641;
    *(uint8_t*)0x7fff001fed63 = t642;
    *(uint8_t*)0x7fff001fed62 = t643;
    *(uint8_t*)0x7fff001fed61 = t644;
    *(uint64_t*)0x7fff001fed60 = v5262;

    // 0x1414445e6: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed60 = v5364;

    // 0x14144469a: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed60 = v5567;

    // 0x1414446e5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5646;

    // 0x14144474e: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5766;

    // 0x14144475d: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5795;

    // 0x1414447bb: mov ecx, esi
    *(bytes<0>*)<sym> = t645;

    // 0x1414447e9: mov ecx, esi
    *(bytes<0>*)<sym> = t646;

    // 0x14144481f: mov ecx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x14144485e: mov ecx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x141444892: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6146;

    // 0x14144489e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6163;

    // 0x1414448af: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6184;

    // 0x14144490f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6298;

    // 0x14144491e: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6329;

    // 0x14144492b: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v6216;

    // 0x141444985: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6457;

    // 0x141444a33: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6652;

    // 0x141444a7d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x547862e4cdb2464e;

    // 0x141444b09: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6772;

    // 0x141444b13: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6933;

    // 0x141444b33: cmp ecx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444b49: cmp eax, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444b5d: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444b68: cmp esi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141444b8b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7107;

    // 0x141444c09: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7238;

    // 0x141444c17: mov qword ptr [r11], r10
    *(uint64_t*)0x7fff001fee40 = v6941;

    // 0x141444c1a: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v7262;

    // 0x141444c66: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t656;
    *(uint8_t*)0x7fff001fee76 = t657;
    *(uint8_t*)0x7fff001fee75 = t658;
    *(uint8_t*)0x7fff001fee74 = t659;
    *(uint8_t*)0x7fff001fee73 = t660;
    *(uint8_t*)0x7fff001fee72 = t661;
    *(uint8_t*)0x7fff001fee71 = t662;
    *(uint64_t*)0x7fff001fee70 = v7366;

    // 0x141444ca1: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t663;
    *(uint8_t*)0x7fff001fef2e = t664;
    *(uint8_t*)0x7fff001fef2d = t665;
    *(uint8_t*)0x7fff001fef2c = t666;
    *(uint8_t*)0x7fff001fef2b = t667;
    *(uint8_t*)0x7fff001fef2a = t668;
    *(uint8_t*)0x7fff001fef29 = t669;
    *(uint64_t*)0x7fff001fef28 = v7439;

    // 0x141444d2d: mov qword ptr [r11 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7601;

    // 0x141444d81: mov qword ptr [r13 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t670;
    *(uint8_t*)0x7fff001fef66 = t671;
    *(uint8_t*)0x7fff001fef65 = t672;
    *(uint8_t*)0x7fff001fef64 = t673;
    *(uint8_t*)0x7fff001fef63 = t674;
    *(uint8_t*)0x7fff001fef62 = t675;
    *(uint8_t*)0x7fff001fef61 = t676;
    *(uint64_t*)0x7fff001fef60 = v7636;

    // 0x141444e52: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t677;
    *(uint8_t*)0x7fff001fef9e = t678;
    *(uint8_t*)0x7fff001fef9d = t679;
    *(uint8_t*)0x7fff001fef9c = t680;
    *(uint8_t*)0x7fff001fef9b = t681;
    *(uint8_t*)0x7fff001fef9a = t682;
    *(uint8_t*)0x7fff001fef99 = t683;
    *(uint64_t*)0x7fff001fef98 = v7928;

    // 0x141444ee1: cmp rsi, qword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = t684;

    // 0x141444eef: adc r10d, 0
    *(bytes<0>*)<sym> = t685;

    // 0x141444f67: mov qword ptr [r13 + 0x160], rbx
    *(uint64_t*)0x7fff001fefa0 = v8001;

    // 0x141444fa9: mov qword ptr [r13 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v8009;

    // 0x141444fb6: mov qword ptr [r13 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v8179;

    // 0x141444fcf: mov qword ptr [r13 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8362;

    // 0x141444fd6: mov qword ptr [r13 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8370;

    // 0x141445075: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8554;

    // 0x140c24d02: push rbp
    *(uint8_t*)0x7fff001fee37 = t693;
    *(uint8_t*)0x7fff001fee36 = t694;
    *(uint8_t*)0x7fff001fee35 = t695;
    *(uint8_t*)0x7fff001fee34 = t696;
    *(uint8_t*)0x7fff001fee33 = t697;
    *(uint8_t*)0x7fff001fee32 = t698;
    *(uint8_t*)0x7fff001fee31 = t699;
    *(uint64_t*)0x7fff001fee30 = v8733;

    // 0x140c24d11: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x89;
    *(uint8_t*)0x7fff001fed46 = 0x46;
    *(uint8_t*)0x7fff001fed45 = 0xd4;
    *(uint8_t*)0x7fff001fed44 = 0x77;
    *(uint8_t*)0x7fff001fed43 = 0x4d;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v8760;

    // 0x140c24d1d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t700;
    *(uint8_t*)0x7fff001fedc6 = t701;
    *(uint8_t*)0x7fff001fedc5 = t702;
    *(uint8_t*)0x7fff001fedc4 = t703;
    *(uint8_t*)0x7fff001fedc3 = t704;
    *(uint8_t*)0x7fff001fedc2 = t705;
    *(uint8_t*)0x7fff001fedc1 = t706;
    *(uint64_t*)0x7fff001fedc0 = v8773;

    // 0x140c24d26: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t707;
    *(uint8_t*)0x7fff001fedfe = t708;
    *(uint8_t*)0x7fff001fedfd = t709;
    *(uint8_t*)0x7fff001fedfc = t710;
    *(uint8_t*)0x7fff001fedfb = t711;
    *(uint8_t*)0x7fff001fedfa = t712;
    *(uint8_t*)0x7fff001fedf9 = t713;
    *(uint64_t*)0x7fff001fedf8 = v8786;

    // 0x140c24d46: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3c18c6856e310d4e;

    // 0x140c24d4c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8820;

    // 0x140c24d6e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x46a7ecb0826f5fb;

    // 0x140c24d81: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x46a7ecb0826f5fc;

    // 0x140c24d9b: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v8799;

    // 0x140c24dbd: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t714;
    *(uint8_t*)0x7fff001fed0e = t715;
    *(uint8_t*)0x7fff001fed0d = t716;
    *(uint8_t*)0x7fff001fed0c = t717;
    *(uint8_t*)0x7fff001fed0b = t718;
    *(uint8_t*)0x7fff001fed0a = t719;
    *(uint8_t*)0x7fff001fed09 = t720;
    *(uint64_t*)0x7fff001fed08 = v8940;

    // 0x140c24dcc: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v8723;

    // 0x140c24dd8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8970;

    // 0x140c24de4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t721;
    *(uint8_t*)0x7fff001fee26 = t722;
    *(uint8_t*)0x7fff001fee25 = t723;
    *(uint8_t*)0x7fff001fee24 = t724;
    *(uint8_t*)0x7fff001fee23 = t725;
    *(uint8_t*)0x7fff001fee22 = t726;
    *(uint8_t*)0x7fff001fee21 = t727;
    *(uint64_t*)0x7fff001fee20 = v8983;

    // 0x140c24df8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8998;

    // 0x140c24e07: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9011;

    // 0x140c24e16: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t728;
    *(uint8_t*)0x7fff001fedb6 = t729;
    *(uint8_t*)0x7fff001fedb5 = t730;
    *(uint8_t*)0x7fff001fedb4 = t731;
    *(uint8_t*)0x7fff001fedb3 = t732;
    *(uint8_t*)0x7fff001fedb2 = t733;
    *(uint8_t*)0x7fff001fedb1 = t734;
    *(uint64_t*)0x7fff001fedb0 = v9024;

    // 0x140c24e22: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9037;

    // 0x140c24e36: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t735;
    *(uint8_t*)0x7fff001fecd6 = t736;
    *(uint8_t*)0x7fff001fecd5 = t737;
    *(uint8_t*)0x7fff001fecd4 = t738;
    *(uint8_t*)0x7fff001fecd3 = t739;
    *(uint8_t*)0x7fff001fecd2 = t740;
    *(uint8_t*)0x7fff001fecd1 = t741;
    *(uint64_t*)0x7fff001fecd0 = v9052;

    // 0x140c24e45: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t742;
    *(uint8_t*)0x7fff001fed4e = t743;
    *(uint8_t*)0x7fff001fed4d = t744;
    *(uint8_t*)0x7fff001fed4c = t745;
    *(uint8_t*)0x7fff001fed4b = t746;
    *(uint8_t*)0x7fff001fed4a = t747;
    *(uint8_t*)0x7fff001fed49 = t748;
    *(uint64_t*)0x7fff001fed48 = v9065;

    // 0x140c24e54: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = t749;
    *(uint8_t*)0x7fff001fecce = t750;
    *(uint8_t*)0x7fff001feccd = t751;
    *(uint8_t*)0x7fff001feccc = t752;
    *(uint8_t*)0x7fff001feccb = t753;
    *(uint8_t*)0x7fff001fecca = t754;
    *(uint8_t*)0x7fff001fecc9 = t755;
    *(uint64_t*)0x7fff001fecc8 = v9078;

    // 0x140c24e63: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v9091;

    // 0x140c24e72: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9104;

    // 0x140c24e81: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t756;
    *(uint8_t*)0x7fff001fecb6 = t757;
    *(uint8_t*)0x7fff001fecb5 = t758;
    *(uint8_t*)0x7fff001fecb4 = t759;
    *(uint8_t*)0x7fff001fecb3 = t760;
    *(uint8_t*)0x7fff001fecb2 = t761;
    *(uint8_t*)0x7fff001fecb1 = t762;
    *(uint64_t*)0x7fff001fecb0 = v9117;

    // 0x140c24e90: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9130;

    // 0x140c24e9f: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9143;

    // 0x140c24ebb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9156;

    // 0x140c24ecb: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x34;

    // 0x140c24edf: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c24f03: imul ecx, r11d, 0x73
    *(bytes<0>*)<sym> = t763;

    // 0x140c24f07: mov byte ptr [rdx + r14], cl
    *(uint8_t*)0x34 = t764;
    *(uint8_t*)0x34 = t764;

    // 0x140c24f1b: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v8996;

    // 0x140c24f66: movdqu xmmword ptr [rdi + r14], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x10;
    *(uint8_t*)0x7fff001ff13e = 0x32;
    *(uint8_t*)0x7fff001ff13d = 0x54;
    *(uint8_t*)0x7fff001ff13c = 0x76;
    *(uint8_t*)0x7fff001ff13b = 0x98;
    *(uint8_t*)0x7fff001ff13a = 0xba;
    *(uint8_t*)0x7fff001ff139 = 0xdc;
    *(uint8_t*)0x7fff001ff138 = 0xfe;
    *(uint8_t*)0x7fff001ff137 = 0xef;
    *(uint8_t*)0x7fff001ff136 = 0xcd;
    *(uint8_t*)0x7fff001ff135 = 0xab;
    *(uint8_t*)0x7fff001ff134 = 0x89;
    *(uint8_t*)0x7fff001ff133 = 0x67;
    *(uint8_t*)0x7fff001ff132 = 0x45;
    *(uint8_t*)0x7fff001ff131 = 0x23;
    *(uint128_t*)0x7fff001ff130 = 0x1032547698badcfeefcdab8967452301;

    // 0x140c24f9c: mov dword ptr [rdi + r14], ecx
    *(uint8_t*)0x7fff001ff143 = 0xc3;
    *(uint8_t*)0x7fff001ff142 = 0xd2;
    *(uint8_t*)0x7fff001ff141 = 0xe1;
    *(uint8_t*)0x7fff001ff140 = 0xf0;
    *(uint32_t*)0x7fff001ff140 = 0xc3d2e1f0;

    // 0x140c24fdb: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9525;

    // 0x140c24feb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9546;

    // 0x140c25000: movdqu xmmword ptr [rdi + r14], xmm1
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x140c25027: movdqu xmmword ptr [rdi + r14], xmm1
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x140c2504e: movdqu xmmword ptr [rdi + r14], xmm1
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x140c25075: movdqu xmmword ptr [rdi + r14], xmm1
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint128_t*)0x7fff001ff178 = 0x0;

    // 0x140c2509c: movdqu xmmword ptr [rdi + r14], xmm1
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint128_t*)0x7fff001ff184 = 0x0;

    // 0x140c250d9: and r9d, r8d
    *(bytes<0>*)<sym> = t765;

    // 0x140c250df: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t766;
    *(uint8_t*)0x7fff001fecf6 = t767;
    *(uint8_t*)0x7fff001fecf5 = t768;
    *(uint8_t*)0x7fff001fecf4 = t769;
    *(uint8_t*)0x7fff001fecf3 = t770;
    *(uint8_t*)0x7fff001fecf2 = t771;
    *(uint8_t*)0x7fff001fecf1 = t772;
    *(uint64_t*)0x7fff001fecf0 = v9859;

    // 0x140c250ea: mov qword ptr [rdi + r14], r8
    *(uint8_t*)0x7fff001ff027 = t766;
    *(uint8_t*)0x7fff001ff026 = t767;
    *(uint8_t*)0x7fff001ff025 = t768;
    *(uint8_t*)0x7fff001ff024 = t769;
    *(uint8_t*)0x7fff001ff023 = t770;
    *(uint8_t*)0x7fff001ff022 = t771;
    *(uint8_t*)0x7fff001ff021 = t772;
    *(uint64_t*)0x7fff001ff020 = v9859;

    // 0x140c25119: cmp r13, rax
    *(bytes<0>*)<sym> = 0x171df4ee686fefa5;

    // 0x140c2512c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x171df4ee686fefa6;

    // 0x140c25136: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9954;

    // 0x140c2513d: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001ff02f = t773;
    *(uint8_t*)0x7fff001ff02e = t774;
    *(uint8_t*)0x7fff001ff02d = t775;
    *(uint8_t*)0x7fff001ff02c = t776;
    *(uint8_t*)0x7fff001ff02b = t777;
    *(uint8_t*)0x7fff001ff02a = t778;
    *(uint8_t*)0x7fff001ff029 = t779;
    *(uint64_t*)0x7fff001ff028 = v9852;

    // 0x140c25163: cmp rdi, rcx
    *(bytes<0>*)<sym> = t780;

    // 0x140c25166: adc eax, 0
    *(bytes<0>*)<sym> = t781;

    // 0x140c2518a: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t782;
    *(uint8_t*)0x7fff001fee06 = t783;
    *(uint8_t*)0x7fff001fee05 = t784;
    *(uint8_t*)0x7fff001fee04 = t785;
    *(uint8_t*)0x7fff001fee03 = t786;
    *(uint8_t*)0x7fff001fee02 = t787;
    *(uint8_t*)0x7fff001fee01 = t788;
    *(uint64_t*)0x7fff001fee00 = v10072;

    // 0x140c2519e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t789;
    *(uint8_t*)0x7fff001fee1e = t790;
    *(uint8_t*)0x7fff001fee1d = t791;
    *(uint8_t*)0x7fff001fee1c = t792;
    *(uint8_t*)0x7fff001fee1b = t793;
    *(uint8_t*)0x7fff001fee1a = t794;
    *(uint8_t*)0x7fff001fee19 = t795;
    *(uint64_t*)0x7fff001fee18 = v10101;

    // 0x140c252bb: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8880;

    // 0x140c252c7: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t796;
    *(uint8_t*)0x7fff001fee1e = t797;
    *(uint8_t*)0x7fff001fee1d = t798;
    *(uint8_t*)0x7fff001fee1c = t799;
    *(uint8_t*)0x7fff001fee1b = t800;
    *(uint8_t*)0x7fff001fee1a = t801;
    *(uint8_t*)0x7fff001fee19 = t802;
    *(uint64_t*)0x7fff001fee18 = v10447;

    // 0x140c252da: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10464;

    // 0x140c252e8: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v10483;

    // 0x140c252ef: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x3e;
    *(uint8_t*)0x7fff001fecee = 0x79;
    *(uint8_t*)0x7fff001feced = 0xca;
    *(uint8_t*)0x7fff001fecec = 0xbe;
    *(uint8_t*)0x7fff001feceb = 0x11;
    *(uint8_t*)0x7fff001fecea = 0x53;
    *(uint8_t*)0x7fff001fece9 = 0x60;
    *(uint64_t*)0x7fff001fece8 = v10502;

    // 0x140c25344: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf2936779f63c3ddd;

    // 0x140c25354: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10620;

    // 0x140c2537a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xf8;
    *(uint8_t*)0x7fff001fedf6 = 0x4;
    *(uint8_t*)0x7fff001fedf5 = 0x8c;
    *(uint8_t*)0x7fff001fedf4 = 0xab;
    *(uint8_t*)0x7fff001fedf3 = 0x89;
    *(uint8_t*)0x7fff001fedf2 = 0x22;
    *(uint8_t*)0x7fff001fedf1 = 0x24;
    *(uint64_t*)0x7fff001fedf0 = v8801;

    // 0x140c2538f: mov ecx, edx
    *(bytes<0>*)<sym> = t803;

    // 0x140c253c3: mov ecx, edx
    *(bytes<0>*)<sym> = t804;

    // 0x140c253f3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10815;

    // 0x140c2540b: cmp r10, rcx
    *(bytes<0>*)<sym> = t805;

    // 0x140c25412: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t806;
    *(uint8_t*)0x7fff001fee2b = t806;

    // 0x140c2543b: mov ecx, edx
    *(bytes<0>*)<sym> = t807;

    // 0x140c25456: cmp rbx, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x140c2545f: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10937;

    // 0x140c2548c: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x140c25493: mov ecx, edx
    *(bytes<0>*)<sym> = t809;

    // 0x140c254b4: cmp r14, rcx
    *(bytes<0>*)<sym> = t810;

    // 0x140c254ba: mov edi, edx
    *(bytes<0>*)<sym> = t811;

    // 0x140c254bc: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t811;

    // 0x140c254e3: mov ecx, edx
    *(bytes<0>*)<sym> = t812;

    // 0x140c254f2: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t813;
    *(uint8_t*)0x7fff001fed06 = t814;
    *(uint8_t*)0x7fff001fed05 = t815;
    *(uint8_t*)0x7fff001fed04 = t816;
    *(uint8_t*)0x7fff001fed03 = t817;
    *(uint8_t*)0x7fff001fed02 = t818;
    *(uint8_t*)0x7fff001fed01 = t819;
    *(uint64_t*)0x7fff001fed00 = v11120;

    // 0x140c2550f: movzx ecx, r12b
    *(bytes<0>*)<sym> = t820;
    *(bytes<0>*)<sym> = t821;

    // 0x140c25513: and ecx, edi
    *(bytes<0>*)<sym> = t822;

    // 0x140c25515: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t823;
    *(uint8_t*)0x7fff001fed76 = t824;
    *(uint8_t*)0x7fff001fed75 = t825;
    *(uint8_t*)0x7fff001fed74 = t826;
    *(uint8_t*)0x7fff001fed73 = t827;
    *(uint8_t*)0x7fff001fed72 = t828;
    *(uint8_t*)0x7fff001fed71 = t829;
    *(uint64_t*)0x7fff001fed70 = v11171;

    // 0x140c2555a: mov ecx, r8d
    *(bytes<0>*)<sym> = t830;

    // 0x140c25589: mov ecx, r8d
    *(bytes<0>*)<sym> = t831;

    // 0x140c255b6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11359;

    // 0x140c255d1: cmp r9, rcx
    *(bytes<0>*)<sym> = t832;

    // 0x140c255d7: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = t833;
    *(uint8_t*)0x7fff001fee2c = t833;

    // 0x140c255fd: mov ecx, r8d
    *(bytes<0>*)<sym> = t834;

    // 0x140c2561a: cmp r11, rcx
    *(bytes<0>*)<sym> = t835;

    // 0x140c25624: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11481;

    // 0x140c25651: mov ecx, r8d
    *(bytes<0>*)<sym> = t836;

    // 0x140c25673: cmp r11, rcx
    *(bytes<0>*)<sym> = t837;

    // 0x140c2567a: mov edi, esi
    *(bytes<0>*)<sym> = t838;

    // 0x140c2567c: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t839;
    *(uint32_t*)0x7fff001fed8c = t838;

    // 0x140c256a5: mov ecx, r8d
    *(bytes<0>*)<sym> = t840;

    // 0x140c256b5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t841;
    *(uint8_t*)0x7fff001fed26 = t842;
    *(uint8_t*)0x7fff001fed25 = t843;
    *(uint8_t*)0x7fff001fed24 = t844;
    *(uint8_t*)0x7fff001fed23 = t845;
    *(uint8_t*)0x7fff001fed22 = t846;
    *(uint8_t*)0x7fff001fed21 = t847;
    *(uint64_t*)0x7fff001fed20 = v11660;

    // 0x140c256c2: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t848;
    *(uint8_t*)0x7fff001fed3e = t849;
    *(uint8_t*)0x7fff001fed3d = t850;
    *(uint8_t*)0x7fff001fed3c = t851;
    *(uint8_t*)0x7fff001fed3b = t852;
    *(uint8_t*)0x7fff001fed3a = t853;
    *(uint8_t*)0x7fff001fed39 = t854;
    *(uint64_t*)0x7fff001fed38 = v11201;

    // 0x140c256cf: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t855;
    *(uint8_t*)0x7fff001fede6 = t856;
    *(uint8_t*)0x7fff001fede5 = t857;
    *(uint8_t*)0x7fff001fede4 = t858;
    *(uint8_t*)0x7fff001fede3 = t859;
    *(uint8_t*)0x7fff001fede2 = t860;
    *(uint8_t*)0x7fff001fede1 = t861;
    *(uint64_t*)0x7fff001fede0 = v11376;

    // 0x140c25717: mov ecx, r8d
    *(bytes<0>*)<sym> = t862;

    // 0x140c25747: mov ecx, r8d
    *(bytes<0>*)<sym> = t863;

    // 0x140c25754: movzx eax, bl
    *(bytes<0>*)<sym> = t864;
    *(bytes<0>*)<sym> = t865;

    // 0x140c25757: and eax, edi
    *(bytes<0>*)<sym> = t866;

    // 0x140c25759: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t867;
    *(uint8_t*)0x7fff001fed9e = t868;
    *(uint8_t*)0x7fff001fed9d = t869;
    *(uint8_t*)0x7fff001fed9c = t870;
    *(uint8_t*)0x7fff001fed9b = t871;
    *(uint8_t*)0x7fff001fed9a = t872;
    *(uint8_t*)0x7fff001fed99 = t873;
    *(uint64_t*)0x7fff001fed98 = v11870;

    // 0x140c25764: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t874;
    *(uint8_t*)0x7fff001fedde = t875;
    *(uint8_t*)0x7fff001feddd = t876;
    *(uint8_t*)0x7fff001feddc = t877;
    *(uint8_t*)0x7fff001feddb = t878;
    *(uint8_t*)0x7fff001fedda = t879;
    *(uint8_t*)0x7fff001fedd9 = t880;
    *(uint64_t*)0x7fff001fedd8 = v11888;

    // 0x140c25777: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x28;

    // 0x140c2579a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11957;

    // 0x140c257b5: cmp r14, rcx
    *(bytes<0>*)<sym> = t881;

    // 0x140c257bc: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = t882;
    *(uint8_t*)0x7fff001fee2d = t882;

    // 0x140c257e6: mov ecx, eax
    *(bytes<0>*)<sym> = t883;

    // 0x140c25801: cmp r12, rax
    *(bytes<0>*)<sym> = t884;

    // 0x140c2580a: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12087;

    // 0x140c25834: mov ecx, r8d
    *(bytes<0>*)<sym> = t885;

    // 0x140c25846: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v12151;

    // 0x140c25851: mov esi, r13d
    *(bytes<0>*)<sym> = t886;

    // 0x140c2586a: cmp r12, rax
    *(bytes<0>*)<sym> = t887;

    // 0x140c25897: mov ecx, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x140c258a7: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t889;
    *(uint8_t*)0x7fff001fedce = t890;
    *(uint8_t*)0x7fff001fedcd = t891;
    *(uint8_t*)0x7fff001fedcc = t892;
    *(uint8_t*)0x7fff001fedcb = t893;
    *(uint8_t*)0x7fff001fedca = t894;
    *(uint8_t*)0x7fff001fedc9 = t895;
    *(uint64_t*)0x7fff001fedc8 = v12276;

    // 0x140c258cd: movzx eax, sil
    *(bytes<0>*)<sym> = t896;
    *(bytes<0>*)<sym> = t897;

    // 0x140c258d1: and eax, r15d
    *(bytes<0>*)<sym> = t898;

    // 0x140c258de: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t899;
    *(uint8_t*)0x7fff001fee1e = t900;
    *(uint8_t*)0x7fff001fee1d = t901;
    *(uint8_t*)0x7fff001fee1c = t902;
    *(uint8_t*)0x7fff001fee1b = t903;
    *(uint8_t*)0x7fff001fee1a = t904;
    *(uint8_t*)0x7fff001fee19 = t905;
    *(uint64_t*)0x7fff001fee18 = v12356;

    // 0x140c25915: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t906;
    *(uint8_t*)0x7fff001fedd6 = t907;
    *(uint8_t*)0x7fff001fedd5 = t908;
    *(uint8_t*)0x7fff001fedd4 = t909;
    *(uint8_t*)0x7fff001fedd3 = t871;
    *(uint8_t*)0x7fff001fedd2 = t872;
    *(uint8_t*)0x7fff001fedd1 = t873;
    *(uint64_t*)0x7fff001fedd0 = v12405;

    // 0x140c25970: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t910;
    *(uint8_t*)0x7fff001fedde = t911;
    *(uint8_t*)0x7fff001feddd = t912;
    *(uint8_t*)0x7fff001feddc = t913;
    *(uint8_t*)0x7fff001feddb = t914;
    *(uint8_t*)0x7fff001fedda = t915;
    *(uint8_t*)0x7fff001fedd9 = t916;
    *(uint64_t*)0x7fff001fedd8 = v12513;

    // 0x140c25983: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t917;
    *(uint8_t*)0x7fff001fedc6 = t918;
    *(uint8_t*)0x7fff001fedc5 = t919;
    *(uint8_t*)0x7fff001fedc4 = t920;
    *(uint8_t*)0x7fff001fedc3 = t921;
    *(uint8_t*)0x7fff001fedc2 = t922;
    *(uint8_t*)0x7fff001fedc1 = t923;
    *(uint64_t*)0x7fff001fedc0 = v12534;

    // 0x140c259b8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t924;
    *(uint8_t*)0x7fff001fede6 = t925;
    *(uint8_t*)0x7fff001fede5 = t926;
    *(uint8_t*)0x7fff001fede4 = t927;
    *(uint8_t*)0x7fff001fede3 = t928;
    *(uint8_t*)0x7fff001fede2 = t929;
    *(uint8_t*)0x7fff001fede1 = t930;
    *(uint64_t*)0x7fff001fede0 = v12587;

    // 0x140c259d6: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t931;
    *(uint8_t*)0x7fff001fee06 = t932;
    *(uint8_t*)0x7fff001fee05 = t933;
    *(uint8_t*)0x7fff001fee04 = t934;
    *(uint8_t*)0x7fff001fee03 = t935;
    *(uint8_t*)0x7fff001fee02 = t936;
    *(uint8_t*)0x7fff001fee01 = t937;
    *(uint64_t*)0x7fff001fee00 = v12354;

    // 0x140c259e1: mov eax, edi
    *(bytes<0>*)<sym> = t938;

    // 0x140c25a0b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t939;
    *(uint8_t*)0x7fff001fedfe = t940;
    *(uint8_t*)0x7fff001fedfd = t941;
    *(uint8_t*)0x7fff001fedfc = t942;
    *(uint8_t*)0x7fff001fedfb = t943;
    *(uint8_t*)0x7fff001fedfa = t944;
    *(uint8_t*)0x7fff001fedf9 = t945;
    *(uint64_t*)0x7fff001fedf8 = v12711;

    // 0x140c25a51: movzx esi, r15b
    *(bytes<0>*)<sym> = t946;
    *(bytes<0>*)<sym> = t947;

    // 0x140c25a5c: and edi, esi
    *(bytes<0>*)<sym> = t948;

    // 0x140c25a5e: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t949;
    *(uint8_t*)0x7fff001feda6 = t950;
    *(uint8_t*)0x7fff001feda5 = t951;
    *(uint8_t*)0x7fff001feda4 = t952;
    *(uint8_t*)0x7fff001feda3 = t953;
    *(uint8_t*)0x7fff001feda2 = t954;
    *(uint8_t*)0x7fff001feda1 = t955;
    *(uint64_t*)0x7fff001feda0 = v12795;

    // 0x140c25a79: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t956;
    *(uint8_t*)0x7fff001fed96 = t957;
    *(uint8_t*)0x7fff001fed95 = t958;
    *(uint8_t*)0x7fff001fed94 = t959;
    *(uint8_t*)0x7fff001fed93 = t960;
    *(uint8_t*)0x7fff001fed92 = t961;
    *(uint8_t*)0x7fff001fed91 = t962;
    *(uint64_t*)0x7fff001fed90 = v12838;

    // 0x140c25aba: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12902;

    // 0x140c25ad9: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x49;
    *(uint8_t*)0x7fff001fedb6 = 0xef;
    *(uint8_t*)0x7fff001fedb5 = 0x2a;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0x29;
    *(uint8_t*)0x7fff001fedb2 = 0xae;
    *(uint8_t*)0x7fff001fedb1 = 0xa4;
    *(uint64_t*)0x7fff001fedb0 = v12925;

    // 0x140c25afa: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x5f;
    *(uint8_t*)0x7fff001fedbe = 0x7e;
    *(uint8_t*)0x7fff001fedbd = 0x2b;
    *(uint8_t*)0x7fff001fedbc = 0x94;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x71;
    *(uint8_t*)0x7fff001fedb9 = 0xc;
    *(uint64_t*)0x7fff001fedb8 = v12962;

    // 0x140c25bc8: add qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13188;

    // 0x140c25c12: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7e20c7cdd9de4146;

    // 0x140c25c20: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t963;
    *(uint8_t*)0x7fff001fee46 = t964;
    *(uint8_t*)0x7fff001fee45 = t965;
    *(uint8_t*)0x7fff001fee44 = t966;
    *(uint8_t*)0x7fff001fee43 = t967;
    *(uint8_t*)0x7fff001fee42 = t968;
    *(uint8_t*)0x7fff001fee41 = t969;
    *(uint64_t*)0x7fff001fee40 = v13304;

    // 0x140c25c27: mov qword ptr [rcx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t970;
    *(uint8_t*)0x7fff001fee4e = t971;
    *(uint8_t*)0x7fff001fee4d = t972;
    *(uint8_t*)0x7fff001fee4c = t973;
    *(uint8_t*)0x7fff001fee4b = t974;
    *(uint8_t*)0x7fff001fee4a = t975;
    *(uint8_t*)0x7fff001fee49 = t976;
    *(uint64_t*)0x7fff001fee48 = v13317;

    // 0x140c25c2b: mov qword ptr [rcx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t977;
    *(uint8_t*)0x7fff001fee76 = t978;
    *(uint8_t*)0x7fff001fee75 = t979;
    *(uint8_t*)0x7fff001fee74 = t980;
    *(uint8_t*)0x7fff001fee73 = t981;
    *(uint8_t*)0x7fff001fee72 = t982;
    *(uint8_t*)0x7fff001fee71 = t983;
    *(uint64_t*)0x7fff001fee70 = v12657;

    // 0x140c25c33: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t984;
    *(uint8_t*)0x7fff001fee96 = t985;
    *(uint8_t*)0x7fff001fee95 = t986;
    *(uint8_t*)0x7fff001fee94 = t987;
    *(uint8_t*)0x7fff001fee93 = t988;
    *(uint8_t*)0x7fff001fee92 = t989;
    *(uint8_t*)0x7fff001fee91 = t990;
    *(uint64_t*)0x7fff001fee90 = v13341;

    // 0x140c25c3b: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t991;
    *(uint8_t*)0x7fff001feece = t992;
    *(uint8_t*)0x7fff001feecd = t993;
    *(uint8_t*)0x7fff001feecc = t994;
    *(uint8_t*)0x7fff001feecb = t995;
    *(uint8_t*)0x7fff001feeca = t996;
    *(uint8_t*)0x7fff001feec9 = t997;
    *(uint64_t*)0x7fff001feec8 = v13354;

    // 0x140c25c42: mov qword ptr [rcx + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t998;
    *(uint8_t*)0x7fff001feeee = t999;
    *(uint8_t*)0x7fff001feeed = t1000;
    *(uint8_t*)0x7fff001feeec = t1001;
    *(uint8_t*)0x7fff001feeeb = t1002;
    *(uint8_t*)0x7fff001feeea = t1003;
    *(uint8_t*)0x7fff001feee9 = t1004;
    *(uint64_t*)0x7fff001feee8 = v12742;

    // 0x140c25c50: mov qword ptr [rcx + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = t1005;
    *(uint8_t*)0x7fff001fef26 = t1006;
    *(uint8_t*)0x7fff001fef25 = t1007;
    *(uint8_t*)0x7fff001fef24 = t1008;
    *(uint8_t*)0x7fff001fef23 = t1009;
    *(uint8_t*)0x7fff001fef22 = t1010;
    *(uint8_t*)0x7fff001fef21 = t1011;
    *(uint64_t*)0x7fff001fef20 = v13378;

    // 0x140c25c57: mov qword ptr [rcx + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = t1012;
    *(uint8_t*)0x7fff001fef1e = t1013;
    *(uint8_t*)0x7fff001fef1d = t1014;
    *(uint8_t*)0x7fff001fef1c = t1015;
    *(uint8_t*)0x7fff001fef1b = t1016;
    *(uint8_t*)0x7fff001fef1a = t1017;
    *(uint8_t*)0x7fff001fef19 = t1018;
    *(uint64_t*)0x7fff001fef18 = v12830;

    // 0x140c25c5e: mov qword ptr [rcx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t1019;
    *(uint8_t*)0x7fff001fef2e = t1020;
    *(uint8_t*)0x7fff001fef2d = t1021;
    *(uint8_t*)0x7fff001fef2c = t1022;
    *(uint8_t*)0x7fff001fef2b = t1023;
    *(uint8_t*)0x7fff001fef2a = t1024;
    *(uint8_t*)0x7fff001fef29 = t1025;
    *(uint64_t*)0x7fff001fef28 = v12892;

    // 0x140c25d1b: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t1026;
    *(uint8_t*)0x7fff001fef36 = t1027;
    *(uint8_t*)0x7fff001fef35 = t1028;
    *(uint8_t*)0x7fff001fef34 = t1029;
    *(uint8_t*)0x7fff001fef33 = t1030;
    *(uint8_t*)0x7fff001fef32 = t1031;
    *(uint8_t*)0x7fff001fef31 = t1032;
    *(uint64_t*)0x7fff001fef30 = v13641;

    // 0x140c25dac: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1033;
    *(uint8_t*)0x7fff001fef66 = t1034;
    *(uint8_t*)0x7fff001fef65 = t1035;
    *(uint8_t*)0x7fff001fef64 = t1036;
    *(uint8_t*)0x7fff001fef63 = t1037;
    *(uint8_t*)0x7fff001fef62 = t1038;
    *(uint8_t*)0x7fff001fef61 = t1039;
    *(uint64_t*)0x7fff001fef60 = v13798;

    // 0x140c25dcf: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t1040;
    *(uint8_t*)0x7fff001fef96 = t1041;
    *(uint8_t*)0x7fff001fef95 = t1042;
    *(uint8_t*)0x7fff001fef94 = t1043;
    *(uint8_t*)0x7fff001fef93 = t1044;
    *(uint8_t*)0x7fff001fef92 = t1045;
    *(uint8_t*)0x7fff001fef91 = t1046;
    *(uint64_t*)0x7fff001fef90 = v13829;

    // 0x140c25e1f: or ebx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t1047;

    // 0x140c25e25: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t1048;
    *(uint8_t*)0x7fff001fee0e = t1049;
    *(uint8_t*)0x7fff001fee0d = t1050;
    *(uint8_t*)0x7fff001fee0c = t1051;
    *(uint8_t*)0x7fff001fee0b = t1052;
    *(uint8_t*)0x7fff001fee0a = t1053;
    *(uint8_t*)0x7fff001fee09 = t1054;
    *(uint64_t*)0x7fff001fee08 = v13904;

    // 0x140c25e44: mov qword ptr [r11 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1055;
    *(uint8_t*)0x7fff001fef9e = t1056;
    *(uint8_t*)0x7fff001fef9d = t1057;
    *(uint8_t*)0x7fff001fef9c = t1058;
    *(uint8_t*)0x7fff001fef9b = t1059;
    *(uint8_t*)0x7fff001fef9a = t1060;
    *(uint8_t*)0x7fff001fef99 = t1061;
    *(uint64_t*)0x7fff001fef98 = v13860;

    // 0x140c25e4b: mov qword ptr [r11 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v13949;

    // 0x140c25e52: mov qword ptr [r11 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13941;

    // 0x140c25ef3: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1062;
    *(uint8_t*)0x7fff001fefb6 = t1063;
    *(uint8_t*)0x7fff001fefb5 = t1064;
    *(uint8_t*)0x7fff001fefb4 = t1065;
    *(uint8_t*)0x7fff001fefb3 = t1066;
    *(uint8_t*)0x7fff001fefb2 = t1067;
    *(uint8_t*)0x7fff001fefb1 = t1068;
    *(uint64_t*)0x7fff001fefb0 = v14125;

    // 0x140c25f36: mov eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t811;

    // 0x140c25f42: movzx eax, al
    *(bytes<0>*)<sym> = t1069;
    *(bytes<0>*)<sym> = t1070;

    // 0x140c25f4c: and r12d, eax
    *(bytes<0>*)<sym> = t1071;

    // 0x140c25f52: or r12d, ecx
    *(bytes<0>*)<sym> = t1072;

    // 0x140c25f97: mov edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t838;

    // 0x140c25fac: movzx edx, dl
    *(bytes<0>*)<sym> = t1073;
    *(bytes<0>*)<sym> = t1074;

    // 0x140c25fb6: and r10d, edx
    *(bytes<0>*)<sym> = t1075;

    // 0x140c25fb9: or r10d, eax
    *(bytes<0>*)<sym> = t1076;

    // 0x140c2606c: mov qword ptr [r12 + 0x180], r10
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14547;

    // 0x140c26074: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v14539;

    // 0x140c26160: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1077;
    *(uint8_t*)0x7fff001fefde = t1078;
    *(uint8_t*)0x7fff001fefdd = t1079;
    *(uint8_t*)0x7fff001fefdc = t1080;
    *(uint8_t*)0x7fff001fefdb = t1081;
    *(uint8_t*)0x7fff001fefda = t1082;
    *(uint8_t*)0x7fff001fefd9 = t1083;
    *(uint64_t*)0x7fff001fefd8 = v14807;

    // 0x1403d3b7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d3b81;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t1084;

    // 0x1403d3b89: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1403d3b8d;

    // 0x140233e7a: push r14
    *(uint8_t*)0x7fff001feff7 = t1085;
    *(uint8_t*)0x7fff001feff6 = t1086;
    *(uint8_t*)0x7fff001feff5 = t1087;
    *(uint8_t*)0x7fff001feff4 = t1088;
    *(uint8_t*)0x7fff001feff3 = t1089;
    *(uint8_t*)0x7fff001feff2 = t1090;
    *(uint8_t*)0x7fff001feff1 = t1091;
    *(uint64_t*)0x7fff001feff0 = v15074;

    // 0x140233e7c: push rsi
    *(uint8_t*)0x7fff001fefef = t1092;
    *(uint8_t*)0x7fff001fefee = t1093;
    *(uint8_t*)0x7fff001fefed = t1094;
    *(uint8_t*)0x7fff001fefec = t1095;
    *(uint8_t*)0x7fff001fefeb = t1096;
    *(uint8_t*)0x7fff001fefea = t1097;
    *(uint8_t*)0x7fff001fefe9 = t1098;
    *(uint64_t*)0x7fff001fefe8 = v15082;

    // 0x140233e7d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1099;
    *(uint8_t*)0x7fff001fefe6 = t1100;
    *(uint8_t*)0x7fff001fefe5 = t1101;
    *(uint8_t*)0x7fff001fefe4 = t1102;
    *(uint8_t*)0x7fff001fefe3 = t1103;
    *(uint8_t*)0x7fff001fefe2 = t1104;
    *(uint8_t*)0x7fff001fefe1 = t1105;
    *(uint64_t*)0x7fff001fefe0 = v15115;

    // 0x140233e7e: push rbx
    *(uint8_t*)0x7fff001fefdf = t1106;
    *(uint8_t*)0x7fff001fefde = t1107;
    *(uint8_t*)0x7fff001fefdd = t1108;
    *(uint8_t*)0x7fff001fefdc = t1109;
    *(uint8_t*)0x7fff001fefdb = t1110;
    *(uint8_t*)0x7fff001fefda = t1111;
    *(uint8_t*)0x7fff001fefd9 = t1112;
    *(uint64_t*)0x7fff001fefd8 = v15113;

    // 0x140233f02: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x23;
    *(uint8_t*)0x7fff001fefa9 = 0x3f;
    *(uint64_t*)0x7fff001fefa8 = 0x140233f05;

    // 0x3491a2d40f4929f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x3491a2d40f4929f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x3491a2d40f4929f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x3491a2d40f4929f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x3491a2d40f4929fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x3491a2d40f4929fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x3491a2d40f4929fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x3491a2d40f492a00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x3491a2d40f492a02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x3491a2d40f492a04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x3491a2d40f492a06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x3491a2d40f492a08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x3491a2d40f492a0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x3491a2d40f492a0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x3491a2d40f492a0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x3491a2d40f492a10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x3491a2d40f492a12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x3491a2d40f492a14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x3491a2d40f492a16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x3491a2d40f492a18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x3491a2d40f492a1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x3491a2d40f492a1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x3491a2d40f492a1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x3491a2d40f492a20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x3491a2d40f492a22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x3491a2d40f492a24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x3491a2d40f492a26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x3491a2d40f492a28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x3491a2d40f492a2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x3491a2d40f492a2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x3491a2d40f492a2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x3491a2d40f492a30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x3491a2d40f492a32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x3491a2d40f492a34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x3491a2d40f492a36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x3491a2d40f492a38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x3491a2d40f492a3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x3491a2d40f492a3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x3491a2d40f492a3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x3491a2d40f492a40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x3491a2d40f492a42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;
```
