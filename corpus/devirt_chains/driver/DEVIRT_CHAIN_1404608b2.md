# Devirtualized pseudocode — chain driver_1404608b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404608b2` |
| seed | `0x1943156b70b47b05` |
| insns_emulated | `2691` |
| expected_insns | `2546` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2332 |
| raw mem_writes | 2925 |
| stmts after lifting | 5257 |
| constant-only writes before fold | 3155 |
| constant-only writes after fold  | 3155 |
| byte-stores coalesced | 279 |
| stmts killed by DCE | 2143 |
| CSE duplicate RHS avoided | 123 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3141 + v3645)
    t2 = (v3143 + v3705)
    t3 = (v3762 - v3764)
    t4 = (v3776 + v3766)
    t5 = (v3791 + v3783)
    t6 = (v3814 + v3766)
    t7 = (v3829 + v3821)
    t8 = (v3852 + v3766)
    t9 = (v3867 + v3859)
   t10 = (v3890 + v3766)
   t11 = (v3905 + v3897)
   t12 = (v3934 + v3766)
   t13 = (v3949 + v3941)
   t14 = (v6541 >> 0x2)
   t15 = zext<?>(v6569)
   t16 = zext<?>(v6631)
   t17 = zext<?>(v6670)
   t18 = zext<?>(v6721)
   t19 = zext<?>(v6736)
   t20 = zext<?>(v6746)
   t21 = zext<?>(v6758)
   t22 = zext<?>(v6766)
   t23 = zext<?>(v6775)
   t24 = zext<?>(v6778)
   t25 = zext<?>(v6786)
   t26 = concat(extract<63:16>(v6694), extract<15:0>(v6631))
   t27 = zext<?>(v6827)
   t28 = zext<?>(v6836)
   t29 = zext<?>(v6847)
   t30 = zext<?>(v6855)
   t31 = concat(0x0, (((~(v6883) & ~(v6887)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v6899)
   t33 = concat(extract<63:16>(v6694), (extract<15:0>(v6631) + zext<?>(v6893)))
   t34 = zext<?>(v6910)
   t35 = zext<?>(v6996)
   t36 = zext<?>(v8245)
   t37 = concat(extract<63:8>(v8246), extract<7:0>(v8245))
   t38 = concat(0x0, extract<7:0>(v8245))
   t39 = zext<?>(v8340)
   t40 = concat(extract<63:8>(v8341), (extract<7:0>(v8245) & 0x1))
   t41 = concat(extract<63:8>(v8341), (0x2 * (extract<7:0>(v8245) & 0x1)))
   t42 = concat(0x0, (extract<7:0>(v8245) - (0x2 * (extract<7:0>(v8245) & 0x1))))
   t43 = zext<?>(v8366)
   t44 = concat(extract<63:8>(v8367), (extract<7:0>((0x1 + v8358)) & 0xe))
   t45 = concat(0x0, ((extract<7:0>(v8245) - (0x2 * (extract<7:0>(v8245) & 0x1))) - (extract<7:0>((0x1 + v8358)) & 0xe)))
   t46 = zext<?>(v8532)
   t47 = zext<?>(v8559)
   t48 = zext<?>(v8582)
   t49 = zext<?>(v8599)
   t50 = concat(extract<63:8>(v8600), (extract<7:0>((0xf + v8376)) & 0x1f))
   t51 = concat(0x0, (((extract<7:0>(v8245) - (0x2 * (extract<7:0>(v8245) & 0x1))) - (extract<7:0>((0x1 + v8358)) & 0xe)) + 0xe))
   t52 = concat(0x0, ((((extract<7:0>(v8245) - (0x2 * (extract<7:0>(v8245) & 0x1))) - (extract<7:0>((0x1 + v8358)) & 0xe)) + 0xe) & 0x1f))
   t53 = concat(extract<63:8>(v8583), ((v8630 == 0) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v8583), (((v8630 == 0) ? 0x1 : 0x0) - zext<?>(v8636)))
   t55 = concat(extract<63:8>(v8583), ((((v8630 == 0) ? 0x1 : 0x0) - zext<?>(v8636)) << 0x5))
   t56 = concat(extract<63:8>(v8583), (((((v8630 == 0) ? 0x1 : 0x0) - zext<?>(v8636)) << 0x5) | (extract<7:0>((0xf + v8376)) & 0x1f)))
   t57 = zext<?>(v8674)
   t58 = zext<?>(v8682)
   t59 = zext<?>(v8693)
   t60 = zext<?>(v8704)
   t61 = zext<?>(v8740)
   t62 = zext<?>(v9347)
   t63 = concat(extract<63:16>(v9461), (extract<15:0>(v6631) + zext<?>(v9473)))
   t64 = zext<?>(v9662)
   t65 = zext<?>(v9681)
   t66 = zext<?>(v9697)
   t67 = zext<?>(v9711)
   t68 = concat(extract<63:16>(v9663), (extract<15:0>(v6631) + zext<?>(v9473)))
   t69 = zext<?>(v9735)
   t70 = zext<?>(v9744)
   t71 = zext<?>(v9751)
   t72 = zext<?>(v9763)
   t73 = concat(extract<63:16>(v9752), (extract<15:0>(v9751) + zext<?>(v9775)))
   t74 = concat(extract<63:16>(v9801), ((extract<15:0>(v6631) + zext<?>(v9473)) + zext<?>(v9795)))
   t75 = zext<?>(v9811)
   t76 = zext<?>(v9820)
   t77 = zext<?>(v9828)
   t78 = zext<?>(v9837)
   t79 = concat(extract<63:8>(v9783), (((((v8630 == 0) ? 0x1 : 0x0) - zext<?>(v8636)) << 0x5) | (extract<7:0>((0xf + v8376)) & 0x1f)))
   t80 = zext<?>(v9848)
   t81 = zext<?>(v9858)
   t82 = zext<?>(v9861)
   t83 = zext<?>(v9869)
   t84 = zext<?>(v9880)
   t85 = zext<?>(v9893)
   t86 = zext<?>(v9901)
   t87 = zext<?>(v9911)
   t88 = zext<?>(v9919)
   t89 = zext<?>(v9929)
   t90 = zext<?>(v9939)
   t91 = zext<?>(v9947)
   t92 = zext<?>(v9956)
   t93 = zext<?>(v9967)
   t94 = zext<?>(v9977)
   t95 = zext<?>(v9986)
   t96 = concat(extract<63:16>(v9902), (extract<15:0>(v9901) + zext<?>(v9996)))
   t97 = zext<?>(v10018)
   t98 = concat(extract<63:16>(v9987), ((extract<15:0>(v9986) + (extract<15:0>(v6631) + zext<?>(v9473))) + zext<?>(v10012)))
   t99 = zext<?>(v10029)
  t100 = zext<?>(v10038)
  t101 = zext<?>(v10046)
  t102 = zext<?>(v10049)
  t103 = zext<?>(v10057)
  t104 = concat(extract<63:16>(v10050), (extract<15:0>(v10049) + zext<?>(v10067)))
  t105 = concat(extract<63:16>(v10030), (extract<15:0>(v10029) + zext<?>(v10083)))
  t106 = zext<?>(v10097)
  t107 = zext<?>(v10106)
  t108 = zext<?>(v10117)
  t109 = zext<?>(v10125)
  t110 = zext<?>(v10137)
  t111 = zext<?>(v10147)
  t112 = zext<?>(v10155)
  t113 = zext<?>(v10163)
  t114 = zext<?>(v10171)
  t115 = zext<?>(v10179)
  t116 = zext<?>(v10184)
  t117 = zext<?>(v10193)
  t118 = zext<?>(v10198)
  t119 = zext<?>(v10207)
  t120 = zext<?>(v10214)
  t121 = zext<?>(v10222)
  t122 = zext<?>(v10231)
  t123 = zext<?>(v10238)
  t124 = zext<?>(v10246)
  t125 = zext<?>(v10255)
  t126 = zext<?>(v10260)
  t127 = zext<?>(v10268)
  t128 = zext<?>(v10277)
  t129 = zext<?>(v10285)
  t130 = zext<?>(v10298)
  t131 = zext<?>(v10308)
  t132 = zext<?>(v10318)
  t133 = zext<?>(v10328)
  t134 = zext<?>(v10333)
  t135 = zext<?>(v10343)
  t136 = zext<?>(v10353)
  t137 = concat(0x0, (((~(v10370) & ~(v10374)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v10378)
  t139 = concat(0x0, (((~(v10396) & ~(v10400)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v10404)
  t141 = zext<?>(v10413)
  t142 = concat(extract<63:16>(v10354), (extract<15:0>(v10353) + zext<?>(v10423)))
  t143 = zext<?>(v10437)
  t144 = zext<?>(v10448)
  t145 = zext<?>(v10453)
  t146 = zext<?>(v10461)
  t147 = zext<?>(v10470)
  t148 = zext<?>(v10478)
  t149 = zext<?>(v10486)
  t150 = zext<?>(v10495)
  t151 = zext<?>(v10504)
  t152 = zext<?>(v10515)
  t153 = zext<?>(v10526)
  t154 = zext<?>(v10534)
  t155 = zext<?>(v10544)
  t156 = zext<?>(v10552)
  t157 = zext<?>(v10562)
  t158 = zext<?>(v10570)
  t159 = zext<?>(v10581)
  t160 = zext<?>(v10591)
  t161 = zext<?>(v10602)
  t162 = zext<?>(v10611)
  t163 = zext<?>(v10621)
  t164 = zext<?>(v10631)
  t165 = zext<?>(v10639)
  t166 = zext<?>(v10642)
  t167 = zext<?>(v10652)
  t168 = zext<?>(v10662)
  t169 = zext<?>(v10672)
  t170 = zext<?>(v10680)
  t171 = zext<?>(v10690)
  t172 = concat(extract<63:16>(v10643), (extract<15:0>(v10642) + zext<?>(v10700)))
  t173 = concat(extract<63:16>(v10681), ((extract<15:0>(v10680) + extract<15:0>(v10437)) + zext<?>(v10716)))
  t174 = zext<?>(v10730)
  t175 = zext<?>(v10739)
  t176 = zext<?>(v10749)
  t177 = zext<?>(v10757)
  t178 = zext<?>(v10766)
  t179 = zext<?>(v10784)
  t180 = zext<?>(v10793)
  t181 = zext<?>(v10801)
  t182 = zext<?>(v10804)
  t183 = zext<?>(v10813)
  t184 = zext<?>(v10821)
  t185 = zext<?>(v10824)
  t186 = concat(extract<63:16>(v10825), (extract<15:0>(v10824) + zext<?>(v10834)))
  t187 = concat(extract<63:16>(v10731), (extract<15:0>(v10730) + zext<?>(v10850)))
  t188 = zext<?>(v10864)
  t189 = zext<?>(v10873)
  t190 = zext<?>(v10884)
  t191 = zext<?>(v10892)
  t192 = zext<?>(v10901)
  t193 = zext<?>(v10912)
  t194 = zext<?>(v10920)
  t195 = zext<?>(v10928)
  t196 = zext<?>(v10937)
  t197 = zext<?>(v10948)
  t198 = zext<?>(v10959)
  t199 = concat(extract<63:16>(v10874), ((extract<15:0>(v10873) + 0x6da) + zext<?>(v10969)))
  t200 = zext<?>(v10983)
  t201 = concat(extract<63:16>(v10874), (((extract<15:0>(v10873) + 0x6da) + zext<?>(v10969)) - zext<?>(v10995)))
  t202 = zext<?>(v11009)
  t203 = zext<?>(v11012)
  t204 = zext<?>(v11020)
  t205 = zext<?>(v11030)
  t206 = zext<?>(v11040)
  t207 = zext<?>(v11048)
  t208 = zext<?>(v11063)
  t209 = zext<?>(v11070)
  t210 = zext<?>(v11078)
  t211 = zext<?>(v11083)
  t212 = zext<?>(v11092)
  t213 = zext<?>(v11099)
  t214 = zext<?>(v11107)
  t215 = zext<?>(v11110)
  t216 = zext<?>(v11121)
  t217 = zext<?>(v11131)
  t218 = concat(extract<63:8>(v11139), (extract<7:0>(v11131) & 0x2))
  t219 = concat(extract<63:8>(v11139), (0x2 * (extract<7:0>(v11131) & 0x2)))
  t220 = zext<?>(v11156)
  t221 = concat(extract<63:8>(v11157), (extract<7:0>((0x2 + v11132)) - (0x2 * (extract<7:0>(v11131) & 0x2))))
  t222 = zext<?>(v11169)
  t223 = zext<?>(v11180)
  t224 = zext<?>(v11188)
  t225 = zext<?>(v11198)
  t226 = concat(extract<63:8>(v11159), (extract<7:0>((0x2 + v11132)) & 0x1f))
  t227 = zext<?>(v11215)
  t228 = concat(extract<63:8>(v11216), (extract<7:0>(v11215) + zext<?>(v11225)))
  t229 = concat(extract<63:8>(v11157), ((extract<7:0>((0x2 + v11132)) - (0x2 * (extract<7:0>(v11131) & 0x2))) & 0x1f))
  t230 = concat(extract<63:8>(v11216), ((extract<7:0>(v11215) + zext<?>(v11225)) - zext<?>(v11248)))
  t231 = concat(extract<63:8>(v11216), (((extract<7:0>(v11215) + zext<?>(v11225)) - zext<?>(v11248)) << 0x5))
  t232 = concat(extract<63:8>(v11216), ((((extract<7:0>(v11215) + zext<?>(v11225)) - zext<?>(v11248)) << 0x5) | ((extract<7:0>((0x2 + v11132)) - (0x2 * (extract<7:0>(v11131) & 0x2))) & 0x1f)))
  t233 = zext<?>(v11304)
  t234 = zext<?>(v11307)
  t235 = zext<?>(v11315)
  t236 = zext<?>(v11324)
  t237 = zext<?>(v11332)
  t238 = zext<?>(v11340)
  t239 = zext<?>(v11345)
  t240 = zext<?>(v11354)
  t241 = zext<?>(v11359)
  t242 = zext<?>(v11368)
  t243 = zext<?>(v11376)
  t244 = zext<?>(v11385)
  t245 = zext<?>(v11393)
  t246 = zext<?>(v11454)
  t247 = concat(0x0, (((~(v11471) & ~(v11475)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v11479)
  t249 = concat(0x0, (((~(v11497) & ~(v11501)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v11505)
  t251 = zext<?>(v11514)
  t252 = concat(extract<63:16>(v11455), (extract<15:0>(v11454) + zext<?>(v11524)))
  t253 = zext<?>(v11555)
  t254 = zext<?>(v11558)
  t255 = zext<?>(v11569)
  t256 = zext<?>(v11577)
  t257 = zext<?>(v11586)
  t258 = zext<?>(v11597)
  t259 = zext<?>(v11605)
  t260 = zext<?>(v11615)
  t261 = zext<?>(v11624)
  t262 = zext<?>(v11632)
  t263 = zext<?>(v11640)
  t264 = zext<?>(v11648)
  t265 = zext<?>(v11658)
  t266 = concat(extract<63:16>(v11649), (extract<15:0>(v11648) + zext<?>(v11668)))
  t267 = zext<?>(v11682)
  t268 = concat(extract<63:16>(v11649), ((extract<15:0>(v11648) + zext<?>(v11668)) - zext<?>(v11692)))
  t269 = zext<?>(v11706)
  t270 = zext<?>(v11714)
  t271 = (v11754 ^ v11750)
  t272 = (v11756 * v11750)
  t273 = (v11767 >> 0x3c)
  t274 = (v11776 >> 0x20)
  t275 = (v11778 >> (zext<64>(extract<7:0>(v11769)) & 0x3f))
  t276 = (v11785 ^ v11763)
  t277 = (v11802 * v11750)
  t278 = (v11815 ^ v11813)
  t279 = (v11817 * v11813)
  t280 = (v11828 >> 0x3c)
  t281 = (v11837 >> 0x20)
  t282 = (v11839 >> (zext<64>(extract<7:0>(v11830)) & 0x3f))
  t283 = (v11846 ^ v11824)
  t284 = (v11864 ^ v11862)
  t285 = (v11868 * v11862)
  t286 = (v11879 >> 0x3c)
  t287 = (v11888 >> 0x20)
  t288 = (v11890 >> (zext<64>(extract<7:0>(v11881)) & 0x3f))
  t289 = (v11860 * v11813)
  t290 = (v11897 ^ v11875)
  t291 = (v11908 * v11862)
  t292 = (v11904 ^ v11809)
  t293 = (v11978 + v11960)
  t294 = (v11915 ^ v11809)
  t295 = (v11995 ^ v11988)
  t296 = concat(0x0, ((v12009 == 0) ? 0x1 : 0x0))
  t297 = (v12026 ^ v12024)
  t298 = (v12028 * v12024)
  t299 = (v12039 >> 0x3c)
  t300 = (v12048 >> 0x20)
  t301 = (v12050 >> (zext<64>(extract<7:0>(v12041)) & 0x3f))
  t302 = (v12057 ^ v12035)
  t303 = (v12094 * v12024)
  t304 = (v12101 ^ v11809)
  t305 = (v12112 ^ v12105)
  t306 = concat(0x0, ((v12126 == 0) ? 0x1 : 0x0))
  t307 = (v12121 | v12004)
  t308 = concat(0x0, ((v12153 == 1) ? 0x1 : 0x0))
  t309 = (v12159 ^ v12157)
  t310 = (v12161 * v12157)
  t311 = (v12172 >> 0x3c)
  t312 = (v12181 >> 0x20)
  t313 = (v12183 >> (zext<64>(extract<7:0>(v12174)) & 0x3f))
  t314 = (v12190 ^ v12168)
  t315 = (v12226 * v12157)
  t316 = (v12233 ^ v11809)
  t317 = concat(0x0, ((v12266 == 0) ? 0x1 : 0x0))
  t318 = concat(0x0, ((v12266 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v12342)
  t320 = (v11980 * v12350)
  t321 = (v12642 - v12614)
  t322 = (v12652 + v12614)
  t323 = (v12773 - v12765)
  t324 = (v12783 + v12775)
  t325 = -(v13077)
  t326 = (v13087 - v12837)
  t327 = (v13240 - v13110)
  t328 = (v13252 + v13242)
  t329 = (v13079 - v13272)
  t330 = (v13288 + v13280)
  t331 = zext<?>(v13524)
  t332 = zext<?>(v13533)
  t333 = (v13786 + v13776)
  t334 = (v12837 + v2805)
  t335 = (v13802 + v13272)
  t336 = (v13826 + v13818)
  t337 = (v13879 * v13881)
  t338 = (v13900 * v3102)
  t339 = (v13917 - v13883)
  t340 = (v13902 + v13919)
  t341 = (v13919 - v13935)
  t342 = (v13881 - v13883)
  t343 = (v13972 - v13935)
  t344 = (v13980 - v13968)
  t345 = (v14000 - v13883)
  t346 = (v14002 - v13935)
  t347 = (v14010 - v13968)
  t348 = (v14036 + v14026)
  t349 = (v14062 + v14060)
  t350 = (v13883 + v2912)
  t351 = (v14072 + v13935)
  t352 = (v14080 + v13968)
  t353 = (v14293 * v14295)
  t354 = (v14305 * v14301)
  t355 = (v14307 + v14297)
  t356 = (v14319 * v14301)
  t357 = (v14327 * v14325)
  t358 = (v14333 * v14295)
  t359 = (v14329 + v14344)
  t360 = (v14346 + v14321)
  t361 = (v14340 + v14321)
  t362 = (v14311 + v14372)
  t363 = (v14362 - v14372)
  t364 = (v14452 | v12128)
  t365 = (v14461 | v14454)
  t366 = (v14515 | v14481)
  t367 = (v14531 * v14524)
  t368 = (v14537 + v14533)
  t369 = (v14539 * v2959)
  t370 = zext<?>(v14608)
  t371 = (v14481 | v14670)
  t372 = (v14686 * v14344)
  t373 = (v14692 + v14344)
  t374 = (v14688 + v14692)
  t375 = (v14694 * v14679)
  t376 = (v14696 - v14704)
  t377 = (v14704 + v2912)
  t378 = (v14759 * v14751)
  t379 = (v14857 * v14670)
  t380 = (v14855 - v14859)
  t381 = (v14871 - v14789)
  t382 = (v14847 + v14863)
  t383 = (v14863 + v4007)
  t384 = (v14915 - v14833)
  t385 = (v14923 - v14833)
  t386 = (v14889 - v14833)
  t387 = (v14931 - v14833)
  t388 = (v14971 + v3295)
  t389 = (v14881 - v14983)
  t390 = (v14947 - v14983)
  t391 = (v14955 - v14983)
  t392 = (v14963 - v14983)
  t393 = (v14973 + v14983)
  t394 = (v14995 - v15031)
  t395 = (v15043 - v15031)
  t396 = (v15011 - v15031)
  t397 = (v15019 + v15031)
  t398 = (v15142 | v14472)
  t399 = (v15153 * v15155)
  t400 = (v15144 * v15155)
  t401 = (v15165 * v15161)
  t402 = (v15167 + v15157)
  t403 = (v15179 * v15155)
  t404 = (v15161 * v15151)
  t405 = (v15185 + v15181)
  t406 = (v15220 * v14524)
  t407 = (v15226 + v15222)
  t408 = (v16184 * v3102)
  t409 = (v16213 >> 0x28)
  t410 = (v16190 + v13902)
  t411 = (v16241 * v16215)
  t412 = (v16247 * v16215)
  t413 = (v16243 - v16211)
  t414 = (v16249 - v16211)
  t415 = (v16314 + v16316)
  t416 = (v16330 * v16332)
  t417 = (v16334 + v16316)
  t418 = (v16346 * v16332)
  t419 = (v16332 + v16316)
  t420 = (v16348 + v16316)
  t421 = (v16368 - v16326)
  t422 = (v16338 - v16326)
  t423 = (v16352 - v16326)
  t424 = (v16360 - v16326)
  t425 = (v16326 + v3685)
  t426 = (v16378 - v16410)
  t427 = (v16386 - v16410)
  t428 = (v16394 - v16410)
  t429 = (v16402 + v16410)
  t430 = (v16498 + v16490)
  t431 = (v16533 - v16531)
  t432 = (v16543 + v16535)
  t433 = (v16567 - v16559)
  t434 = (v16577 + v16569)
  t435 = (v16599 - v16591)
  t436 = (v16621 - v16613)
  t437 = (v16631 + v16623)
  t438 = (v16613 + v2805)
  t439 = (v16653 + v16645)
  t440 = (v16682 * v16684)
  t441 = (v16690 * v16684)
  t442 = (v16696 + v16692)
  t443 = (v16692 - v16706)
  t444 = (v16710 + v16718)
  t445 = (v16734 + v16726)
  t446 = (v16726 - v16744)
  t447 = (v16718 + v16748)
  t448 = (v16776 + v16768)
  t449 = (v16686 + v3024)
  t450 = (v16790 + v16706)
  t451 = (v16806 + v16744)
  t452 = (v16838 + v16830)
  t453 = (v16840 + v15957)
  t454 = (v17155 * v17153)
  t455 = (v17161 >> 0x20)
  t456 = (v17170 >> 0x3c)
  t457 = (v17163 >> (zext<64>(extract<7:0>(v17172)) & 0x3f))
  t458 = (v17179 ^ v17157)
  t459 = (v17188 * v17153)
  t460 = (v17195 ^ v17151)
  t461 = (v17206 * v17199)
  t462 = (v17212 ^ v17208)
  t463 = concat(extract<63:8>(v17214), 0x0)
  t464 = concat(extract<63:8>(v17214), 0x8)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2058)
  t487 = extract<55:48>(v2058)
  t488 = extract<47:40>(v2058)
  t489 = extract<39:32>(v2058)
  t490 = extract<31:24>(v2058)
  t491 = extract<23:16>(v2058)
  t492 = extract<15:8>(v2058)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2403)
  t529 = extract<55:48>(v2403)
  t530 = extract<47:40>(v2403)
  t531 = extract<39:32>(v2403)
  t532 = extract<31:24>(v2403)
  t533 = extract<23:16>(v2403)
  t534 = extract<15:8>(v2403)
  t535 = extract<63:56>(v2059)
  t536 = extract<55:48>(v2059)
  t537 = extract<47:40>(v2059)
  t538 = extract<39:32>(v2059)
  t539 = extract<31:24>(v2059)
  t540 = extract<23:16>(v2059)
  t541 = extract<15:8>(v2059)
  t542 = extract<63:56>(v2049)
  t543 = extract<55:48>(v2049)
  t544 = extract<47:40>(v2049)
  t545 = extract<39:32>(v2049)
  t546 = extract<31:24>(v2049)
  t547 = extract<23:16>(v2049)
  t548 = extract<15:8>(v2049)
  t549 = extract<63:56>(v2946)
  t550 = extract<55:48>(v2946)
  t551 = extract<47:40>(v2946)
  t552 = extract<39:32>(v2946)
  t553 = extract<31:24>(v2946)
  t554 = extract<23:16>(v2946)
  t555 = extract<15:8>(v2946)
  t556 = extract<63:56>(v2972)
  t557 = extract<55:48>(v2972)
  t558 = extract<47:40>(v2972)
  t559 = extract<39:32>(v2972)
  t560 = extract<31:24>(v2972)
  t561 = extract<23:16>(v2972)
  t562 = extract<15:8>(v2972)
  t563 = extract<63:56>(v3011)
  t564 = extract<55:48>(v3011)
  t565 = extract<47:40>(v3011)
  t566 = extract<39:32>(v3011)
  t567 = extract<31:24>(v3011)
  t568 = extract<23:16>(v3011)
  t569 = extract<15:8>(v3011)
  t570 = extract<63:56>(v3037)
  t571 = extract<55:48>(v3037)
  t572 = extract<47:40>(v3037)
  t573 = extract<39:32>(v3037)
  t574 = extract<31:24>(v3037)
  t575 = extract<23:16>(v3037)
  t576 = extract<15:8>(v3037)
  t577 = extract<63:56>(v3063)
  t578 = extract<55:48>(v3063)
  t579 = extract<47:40>(v3063)
  t580 = extract<39:32>(v3063)
  t581 = extract<31:24>(v3063)
  t582 = extract<23:16>(v3063)
  t583 = extract<15:8>(v3063)
  t584 = extract<63:56>(v3102)
  t585 = extract<55:48>(v3102)
  t586 = extract<47:40>(v3102)
  t587 = extract<39:32>(v3102)
  t588 = extract<31:24>(v3102)
  t589 = extract<23:16>(v3102)
  t590 = extract<15:8>(v3102)
  t591 = extract<63:56>(v3115)
  t592 = extract<55:48>(v3115)
  t593 = extract<47:40>(v3115)
  t594 = extract<39:32>(v3115)
  t595 = extract<31:24>(v3115)
  t596 = extract<23:16>(v3115)
  t597 = extract<15:8>(v3115)
  t598 = extract<63:56>(v3128)
  t599 = extract<55:48>(v3128)
  t600 = extract<47:40>(v3128)
  t601 = extract<39:32>(v3128)
  t602 = extract<31:24>(v3128)
  t603 = extract<23:16>(v3128)
  t604 = extract<15:8>(v3128)
  t605 = extract<63:56>(v3664)
  t606 = extract<55:48>(v3664)
  t607 = extract<47:40>(v3664)
  t608 = extract<39:32>(v3664)
  t609 = extract<31:24>(v3664)
  t610 = extract<23:16>(v3664)
  t611 = extract<15:8>(v3664)
  t612 = extract<63:56>(v3724)
  t613 = extract<55:48>(v3724)
  t614 = extract<47:40>(v3724)
  t615 = extract<39:32>(v3724)
  t616 = extract<31:24>(v3724)
  t617 = extract<23:16>(v3724)
  t618 = extract<15:8>(v3724)
  t619 = extract<63:56>(v3793)
  t620 = extract<55:48>(v3793)
  t621 = extract<47:40>(v3793)
  t622 = extract<39:32>(v3793)
  t623 = extract<31:24>(v3793)
  t624 = extract<23:16>(v3793)
  t625 = extract<15:8>(v3793)
  t626 = extract<63:56>(v3831)
  t627 = extract<55:48>(v3831)
  t628 = extract<47:40>(v3831)
  t629 = extract<39:32>(v3831)
  t630 = extract<31:24>(v3831)
  t631 = extract<23:16>(v3831)
  t632 = extract<15:8>(v3831)
  t633 = extract<63:56>(v3869)
  t634 = extract<55:48>(v3869)
  t635 = extract<47:40>(v3869)
  t636 = extract<39:32>(v3869)
  t637 = extract<31:24>(v3869)
  t638 = extract<23:16>(v3869)
  t639 = extract<15:8>(v3869)
  t640 = (extract<31:0>(v6543) * 0xd3e66e0d)
  t641 = (v6569 >> 0x14)
  t642 = extract<63:56>(v6632)
  t643 = extract<55:48>(v6632)
  t644 = extract<47:40>(v6632)
  t645 = extract<39:32>(v6632)
  t646 = extract<31:24>(v6631)
  t647 = extract<23:16>(v6631)
  t648 = extract<15:8>(v6631)
  t649 = (v6569 >> 0x13)
  t650 = extract<31:24>(v6670)
  t651 = extract<23:16>(v6670)
  t652 = extract<15:8>(v6670)
  t653 = extract<7:0>(v6670)
  t654 = (v6569 & 0xfffff)
  t655 = extract<31:24>(v6721)
  t656 = extract<23:16>(v6721)
  t657 = extract<15:8>(v6721)
  t658 = extract<7:0>(v6721)
  t659 = (v6569 & 0x3e017)
  t660 = (v6758 + v6758)
  t661 = extract<31:0>((v6599 + v6756))
  t662 = (v6775 & 0xfffff)
  t663 = -(v6766)
  t664 = (v6569 + v6786)
  t665 = (v6827 + 0x3e017)
  t666 = (extract<31:0>(v6819) & 0x251)
  t667 = (v6836 & 0xfffff)
  t668 = extract<63:56>(v6856)
  t669 = extract<55:48>(v6856)
  t670 = extract<47:40>(v6856)
  t671 = extract<39:32>(v6856)
  t672 = extract<31:24>(v6855)
  t673 = extract<23:16>(v6855)
  t674 = extract<15:8>(v6855)
  t675 = (v6855 - v6778)
  t676 = (v6778 - 0x3e017)
  t677 = extract<31:0>((v6889 + (v6848 * 0x2)))
  t678 = (extract<31:0>(v6902) - v6899)
  t679 = (v6910 << 0x14)
  t680 = extract<63:56>(v6997)
  t681 = extract<55:48>(v6997)
  t682 = extract<47:40>(v6997)
  t683 = extract<39:32>(v6997)
  t684 = extract<31:24>(v6996)
  t685 = extract<23:16>(v6996)
  t686 = extract<15:8>(v6996)
  t687 = extract<31:24>(v6569)
  t688 = extract<23:16>(v6569)
  t689 = extract<15:8>(v6569)
  t690 = extract<63:56>(v7912)
  t691 = extract<55:48>(v7912)
  t692 = extract<47:40>(v7912)
  t693 = extract<39:32>(v7912)
  t694 = (v6569 >> 0x1f)
  t695 = extract<31:0>(v8332)
  t696 = extract<31:0>((0x1 + v8358))
  t697 = extract<31:24>(v8532)
  t698 = extract<23:16>(v8532)
  t699 = extract<15:8>(v8532)
  t700 = extract<31:24>((v6569 & 0xfffff))
  t701 = extract<23:16>((v6569 & 0xfffff))
  t702 = extract<15:8>((v6569 & 0xfffff))
  t703 = extract<63:56>(v8560)
  t704 = extract<55:48>(v8560)
  t705 = extract<47:40>(v8560)
  t706 = extract<39:32>(v8560)
  t707 = extract<31:24>(v8559)
  t708 = extract<23:16>(v8559)
  t709 = extract<15:8>(v8559)
  t710 = extract<31:24>(v8582)
  t711 = extract<23:16>(v8582)
  t712 = extract<15:8>(v8582)
  t713 = extract<31:0>((0xf + v8376))
  t714 = (((((extract<7:0>(v8245) - (0x2 * (extract<7:0>(v8245) & 0x1))) - (extract<7:0>((0x1 + v8358)) & 0xe)) + 0xe) & 0x1f) - 0x1f)
  t715 = (((((extract<7:0>(v8245) - (0x2 * (extract<7:0>(v8245) & 0x1))) - (extract<7:0>((0x1 + v8358)) & 0xe)) + 0xe) & 0x1f) - (extract<7:0>((0xf + v8376)) & 0x1f))
  t716 = (((((v8630 == 0) ? 0x1 : 0x0) - zext<?>(v8636)) << 0x5) | (extract<7:0>((0xf + v8376)) & 0x1f))
  t717 = (v6569 & 0x33e70)
  t718 = (v8674 + v8674)
  t719 = (0xb3e70 + v6569)
  t720 = (v8693 - v8682)
  t721 = extract<63:56>(v8705)
  t722 = extract<55:48>(v8705)
  t723 = extract<47:40>(v8705)
  t724 = extract<39:32>(v8705)
  t725 = extract<31:24>(v8704)
  t726 = extract<23:16>(v8704)
  t727 = extract<15:8>(v8704)
  t728 = (v8693 & 0xfffff)
  t729 = extract<31:24>(v8740)
  t730 = extract<23:16>(v8740)
  t731 = extract<15:8>(v8740)
  t732 = extract<7:0>(v8740)
  t733 = extract<63:56>(v8985)
  t734 = extract<55:48>(v8985)
  t735 = extract<47:40>(v8985)
  t736 = extract<39:32>(v8985)
  t737 = extract<31:0>(v9479)
  t738 = (v8559 >> 0x13)
  t739 = extract<31:0>((v9682 + (v9689 * 0x2)))
  t740 = (v8582 >> 0x13)
  t741 = extract<31:0>(v9727)
  t742 = extract<31:0>((v9712 + (v9736 * 0x2)))
  t743 = (v9744 & 0x8d3)
  t744 = (v8704 & 0xfffff)
  t745 = (v8740 - v9763)
  t746 = (v8740 - 0xb3e70)
  t747 = (extract<31:0>(v9803) - extract<31:0>(v9783))
  t748 = (v9811 << 0x14)
  t749 = (v9820 + v9763)
  t750 = (v9828 + 0xc6900000)
  t751 = (v9837 >> (zext<32>((((((v8630 == 0) ? 0x1 : 0x0) - zext<?>(v8636)) << 0x5) | (extract<7:0>((0xf + v8376)) & 0x1f))) & 0x1f))
  t752 = extract<31:0>((v9849 + v9856))
  t753 = (v6569 & v9848)
  t754 = (v9861 + v9861)
  t755 = (v9858 - v9869)
  t756 = (v9848 >> 0x13)
  t757 = (v9893 & v9744)
  t758 = (v9848 & 0xfffff)
  t759 = (v9858 & 0xfffff)
  t760 = (0x33e70 & v9880)
  t761 = (v9880 & 0xfffff)
  t762 = (v9929 + v9929)
  t763 = (0xb3e70 + v9880)
  t764 = (v9956 & 0xfffff)
  t765 = -(v9947)
  t766 = (v9848 >> 0x14)
  t767 = (v9919 - v9939)
  t768 = (v9919 - v9911)
  t769 = extract<31:0>((0xb3e70 + (v9881 + v9978)))
  t770 = (extract<31:0>(v10021) - extract<31:0>(v10002))
  t771 = (v9939 >> 0x13)
  t772 = extract<31:0>((v10039 + (v10030 * 0x2)))
  t773 = (v10046 & 0x8d3)
  t774 = (v10018 & 0xfffff)
  t775 = (v9967 - v10057)
  t776 = (v9967 - 0xb3e70)
  t777 = (extract<31:0>(v10089) - extract<31:0>(v10073))
  t778 = (v10097 + 0xc69)
  t779 = (v10106 << 0x14)
  t780 = (v10117 | v10057)
  t781 = (v10125 & 0x3fff8000)
  t782 = (v10125 & 0x7fff)
  t783 = (v10137 >> 0xf)
  t784 = (v10106 >> 0xa)
  t785 = (v10163 & 0x3)
  t786 = (v10171 * 0x279f)
  t787 = (v10179 + v10147)
  t788 = (v10155 * 0x3051)
  t789 = (v10193 + v10184)
  t790 = (v10147 * 0x3051)
  t791 = (v10207 >> 0xf)
  t792 = (v10214 + v10198)
  t793 = (v10155 * 0x279f)
  t794 = (v10231 >> 0xf)
  t795 = (v10238 + v10222)
  t796 = (v10147 * 0x279f)
  t797 = (v10231 << 0xf)
  t798 = (v10260 + v10255)
  t799 = (v10207 << 0xf)
  t800 = (v10277 + v10268)
  t801 = (v10268 & 0x3fffffff)
  t802 = (v10285 & 0x3fffffff)
  t803 = (v10285 & 0xfffff)
  t804 = extract<31:0>((v10286 + v10326))
  t805 = (v10328 & 0xfffff)
  t806 = (v10333 >> 0x7)
  t807 = (v10308 >> 0x14)
  t808 = (v10255 - v10298)
  t809 = (extract<31:0>(v10376) + v10246)
  t810 = (v10298 - v10308)
  t811 = (extract<31:0>(v10402) + v10378)
  t812 = (v10404 << 0xa)
  t813 = (v10333 - v10318)
  t814 = (extract<31:0>(v10429) + v10413)
  t815 = extract<31:0>((v10438 + v10446))
  t816 = (v10448 << 0xd)
  t817 = (v10285 + v10343)
  t818 = (v10343 | v10453)
  t819 = (v10470 & v10328)
  t820 = (v10461 + 0x9c057)
  t821 = (v10486 + v10453)
  t822 = (v10478 + v10478)
  t823 = (v10495 - v10504)
  t824 = (v10515 & 0x3ff)
  t825 = (v10526 << 0x9)
  t826 = (v10515 << 0x9)
  t827 = (v10544 & 0x80000)
  t828 = (v10534 & v10515)
  t829 = (v10562 + v10562)
  t830 = extract<31:0>((v10553 + v10535))
  t831 = extract<31:24>((v10553 + v10535))
  t832 = extract<23:16>((v10553 + v10535))
  t833 = extract<15:8>((v10553 + v10535))
  t834 = (v10515 + v10581)
  t835 = (v10591 - v10570)
  t836 = (v10448 & 0xfff)
  t837 = (v10611 >> 0x6)
  t838 = (v10333 >> 0x13)
  t839 = extract<31:0>((0xdb4 + (v10632 + (v10438 * 0x2))))
  t840 = (v10639 & v10621)
  t841 = (v10515 & 0xfffff)
  t842 = (v10602 & 0xfffff)
  t843 = (v10662 >> 0xd)
  t844 = (v10611 >> 0x7)
  t845 = (v10495 & 0xfffff)
  t846 = (v10690 - v10652)
  t847 = (v10690 - v10333)
  t848 = (extract<31:0>(v10722) - extract<31:0>(v10706))
  t849 = (v10591 & 0xfffff)
  t850 = (v10652 >> 0xb)
  t851 = (0x6da + v10730)
  t852 = (v10757 << 0x9)
  t853 = (v10581 - v10534)
  t854 = ((v10766 + v10749) + zext<?>(v10778))
  t855 = (v10652 >> 0x13)
  t856 = extract<31:0>((v10794 + (v10731 * 0x2)))
  t857 = (v10801 + 0xdb4)
  t858 = (v10552 >> 0x13)
  t859 = extract<31:0>((v10814 + (v10785 * 0x2)))
  t860 = (v10821 & v10804)
  t861 = (v10739 - v10662)
  t862 = (v10739 - v10581)
  t863 = (extract<31:0>(v10856) + v10784)
  t864 = (v10864 - extract<31:0>(v10840))
  t865 = (v10873 << 0x7)
  t866 = (v10884 + v10672)
  t867 = (v10892 + 0x36d00)
  t868 = (v10901 & 0x7ffff)
  t869 = (v10901 & v10602)
  t870 = (v10920 + v10920)
  t871 = (v10602 + v10912)
  t872 = (v10937 - v10928)
  t873 = (v10937 & 0xfffff)
  t874 = (v10959 - v10912)
  t875 = (v10948 & 0xfffff)
  t876 = (v10959 - v10983)
  t877 = extract<31:0>(v11001)
  t878 = (v11009 << 0x14)
  t879 = (v11012 | v10983)
  t880 = (0x3fff8000 & v11020)
  t881 = (v11020 & 0x7fff)
  t882 = (v11030 >> 0xf)
  t883 = extract<31:24>(v11048)
  t884 = extract<23:16>(v11048)
  t885 = extract<15:8>(v11048)
  t886 = (v11048 * 0x183d)
  t887 = (v11063 << 0xf)
  t888 = (v11040 * 0x183d)
  t889 = (v11070 + v11078)
  t890 = (v11040 * 0x7312)
  t891 = (v11092 << 0xf)
  t892 = extract<31:0>((v11100 + v11084))
  t893 = (v11107 + 0x4a6b3)
  t894 = (v11110 & 0xfffff)
  t895 = (v11121 >> 0x8)
  t896 = extract<31:0>((0x2 + v11132))
  t897 = (v11099 + v11083)
  t898 = (v11083 & 0x3fffffff)
  t899 = (0x3fffffff & v11169)
  t900 = (v11169 & 0xfffff)
  t901 = (v11110 >> 0xd)
  t902 = ((extract<7:0>((0x2 + v11132)) & 0x1f) - 0x2)
  t903 = ((extract<7:0>((0x2 + v11132)) & 0x1f) - ((extract<7:0>((0x2 + v11132)) - (0x2 * (extract<7:0>(v11131) & 0x2))) & 0x1f))
  t904 = extract<31:24>(v11215)
  t905 = extract<23:16>(v11215)
  t906 = extract<15:8>(v11215)
  t907 = ((((extract<7:0>(v11215) + zext<?>(v11225)) - zext<?>(v11248)) << 0x5) | ((extract<7:0>((0x2 + v11132)) - (0x2 * (extract<7:0>(v11131) & 0x2))) & 0x1f))
  t908 = extract<31:0>(v11269)
  t909 = extract<31:0>((v11041 + v11041))
  t910 = (v11040 << 0xf)
  t911 = (v11307 - v11304)
  t912 = (extract<31:0>(v11001) >> 0xa)
  t913 = (v11324 & 0x3)
  t914 = (v11332 * 0x183d)
  t915 = (v11340 + v11315)
  t916 = (v11048 * 0x7312)
  t917 = (v11354 + v11345)
  t918 = (v11063 >> 0xf)
  t919 = (v11368 + v11359)
  t920 = (v11092 >> 0xf)
  t921 = (v11385 + v11376)
  t922 = (v11188 >> 0x14)
  t923 = (v11078 - v11180)
  t924 = (extract<31:0>(v11477) + v11393)
  t925 = (v11180 - v11188)
  t926 = (extract<31:0>(v11503) + v11479)
  t927 = (v11505 << 0xa)
  t928 = (v11121 - v11198)
  t929 = extract<31:0>((v11530 + v11515))
  t930 = (v11555 + 0x55c)
  t931 = (v11558 << 0xc)
  t932 = (v11569 + v11131)
  t933 = (v11577 + 0x2)
  t934 = (v11110 >> 0x7)
  t935 = (v11597 & 0x4)
  t936 = (v11586 - v11605)
  t937 = (v11110 << 0x4)
  t938 = (v11558 >> 0x8)
  t939 = (v11632 & 0xf)
  t940 = (v11640 | v11624)
  t941 = (v11586 & 0xfffff)
  t942 = (v11658 - 0x2)
  t943 = (v11615 & 0xfffff)
  t944 = (v11658 - v11682)
  t945 = (extract<31:0>(v11698) << 0x14)
  t946 = (v11706 | v11682)
  t947 = extract<31:24>(v11714)
  t948 = extract<23:16>(v11714)
  t949 = extract<15:8>(v11714)
  t950 = extract<63:56>(v11960)
  t951 = extract<55:48>(v11960)
  t952 = extract<47:40>(v11960)
  t953 = extract<39:32>(v11960)
  t954 = extract<31:24>(v11960)
  t955 = extract<23:16>(v11960)
  t956 = extract<15:8>(v11960)
  t957 = (v12237 - v12244)
  t958 = (extract<31:0>(v12289) & extract<31:0>(v12155))
  t959 = extract<63:56>(v12343)
  t960 = extract<55:48>(v12343)
  t961 = extract<47:40>(v12343)
  t962 = extract<39:32>(v12343)
  t963 = extract<31:24>(v12342)
  t964 = extract<23:16>(v12342)
  t965 = extract<15:8>(v12342)
  t966 = (v6996 + v6855)
  t967 = (v13524 + 0xa5100000)
  t968 = extract<31:24>(v13533)
  t969 = extract<23:16>(v13533)
  t970 = extract<15:8>(v13533)
  t971 = extract<63:56>(v13860)
  t972 = extract<55:48>(v13860)
  t973 = extract<47:40>(v13860)
  t974 = extract<39:32>(v13860)
  t975 = extract<31:24>(v13860)
  t976 = extract<23:16>(v13860)
  t977 = extract<15:8>(v13860)
  t978 = extract<63:56>(v13902)
  t979 = extract<55:48>(v13902)
  t980 = extract<47:40>(v13902)
  t981 = extract<39:32>(v13902)
  t982 = extract<31:24>(v13902)
  t983 = extract<23:16>(v13902)
  t984 = extract<15:8>(v13902)
  t985 = extract<63:56>(v14116)
  t986 = extract<55:48>(v14116)
  t987 = extract<47:40>(v14116)
  t988 = extract<39:32>(v14116)
  t989 = extract<31:24>(v14116)
  t990 = extract<23:16>(v14116)
  t991 = extract<15:8>(v14116)
  t992 = extract<63:56>(v14433)
  t993 = extract<55:48>(v14433)
  t994 = extract<47:40>(v14433)
  t995 = extract<39:32>(v14433)
  t996 = extract<31:24>(v14433)
  t997 = extract<23:16>(v14433)
  t998 = extract<15:8>(v14433)
  t999 = extract<63:56>(v14497)
  t1000 = extract<55:48>(v14497)
  t1001 = extract<47:40>(v14497)
  t1002 = extract<39:32>(v14497)
  t1003 = extract<31:24>(v14497)
  t1004 = extract<23:16>(v14497)
  t1005 = extract<15:8>(v14497)
  t1006 = extract<63:56>(v14547)
  t1007 = extract<55:48>(v14547)
  t1008 = extract<47:40>(v14547)
  t1009 = extract<39:32>(v14547)
  t1010 = extract<31:24>(v14547)
  t1011 = extract<23:16>(v14547)
  t1012 = extract<15:8>(v14547)
  t1013 = extract<63:56>(v14728)
  t1014 = extract<55:48>(v14728)
  t1015 = extract<47:40>(v14728)
  t1016 = extract<39:32>(v14728)
  t1017 = extract<31:24>(v14728)
  t1018 = extract<23:16>(v14728)
  t1019 = extract<15:8>(v14728)
  t1020 = extract<63:56>(v14770)
  t1021 = extract<55:48>(v14770)
  t1022 = extract<47:40>(v14770)
  t1023 = extract<39:32>(v14770)
  t1024 = extract<31:24>(v14770)
  t1025 = extract<23:16>(v14770)
  t1026 = extract<15:8>(v14770)
  t1027 = extract<63:56>(v15123)
  t1028 = extract<55:48>(v15123)
  t1029 = extract<47:40>(v15123)
  t1030 = extract<39:32>(v15123)
  t1031 = extract<31:24>(v15123)
  t1032 = extract<23:16>(v15123)
  t1033 = extract<15:8>(v15123)
  t1034 = extract<63:56>(v15201)
  t1035 = extract<55:48>(v15201)
  t1036 = extract<47:40>(v15201)
  t1037 = extract<39:32>(v15201)
  t1038 = extract<31:24>(v15201)
  t1039 = extract<23:16>(v15201)
  t1040 = extract<15:8>(v15201)
  t1041 = extract<63:56>(v15957)
  t1042 = extract<55:48>(v15957)
  t1043 = extract<47:40>(v15957)
  t1044 = extract<39:32>(v15957)
  t1045 = extract<31:24>(v15957)
  t1046 = extract<23:16>(v15957)
  t1047 = extract<15:8>(v15957)
  t1048 = extract<63:56>(v15970)
  t1049 = extract<55:48>(v15970)
  t1050 = extract<47:40>(v15970)
  t1051 = extract<39:32>(v15970)
  t1052 = extract<31:24>(v15970)
  t1053 = extract<23:16>(v15970)
  t1054 = extract<15:8>(v15970)
  t1055 = extract<63:56>(v16009)
  t1056 = extract<55:48>(v16009)
  t1057 = extract<47:40>(v16009)
  t1058 = extract<39:32>(v16009)
  t1059 = extract<31:24>(v16009)
  t1060 = extract<23:16>(v16009)
  t1061 = extract<15:8>(v16009)
  t1062 = extract<63:56>(v16022)
  t1063 = extract<55:48>(v16022)
  t1064 = extract<47:40>(v16022)
  t1065 = extract<39:32>(v16022)
  t1066 = extract<31:24>(v16022)
  t1067 = extract<23:16>(v16022)
  t1068 = extract<15:8>(v16022)
  t1069 = extract<63:56>(v16061)
  t1070 = extract<55:48>(v16061)
  t1071 = extract<47:40>(v16061)
  t1072 = extract<39:32>(v16061)
  t1073 = extract<31:24>(v16061)
  t1074 = extract<23:16>(v16061)
  t1075 = extract<15:8>(v16061)
  t1076 = extract<63:56>(v16087)
  t1077 = extract<55:48>(v16087)
  t1078 = extract<47:40>(v16087)
  t1079 = extract<39:32>(v16087)
  t1080 = extract<31:24>(v16087)
  t1081 = extract<23:16>(v16087)
  t1082 = extract<15:8>(v16087)
  t1083 = extract<63:56>(v16100)
  t1084 = extract<55:48>(v16100)
  t1085 = extract<47:40>(v16100)
  t1086 = extract<39:32>(v16100)
  t1087 = extract<31:24>(v16100)
  t1088 = extract<23:16>(v16100)
  t1089 = extract<15:8>(v16100)
  t1090 = extract<63:56>(v16113)
  t1091 = extract<55:48>(v16113)
  t1092 = extract<47:40>(v16113)
  t1093 = extract<39:32>(v16113)
  t1094 = extract<31:24>(v16113)
  t1095 = extract<23:16>(v16113)
  t1096 = extract<15:8>(v16113)
  t1097 = extract<63:56>(v16222)
  t1098 = extract<55:48>(v16222)
  t1099 = extract<47:40>(v16222)
  t1100 = extract<39:32>(v16222)
  t1101 = extract<31:24>(v16222)
  t1102 = extract<23:16>(v16222)
  t1103 = extract<15:8>(v16222)
  t1104 = extract<63:56>(v16295)
  t1105 = extract<55:48>(v16295)
  t1106 = extract<47:40>(v16295)
  t1107 = extract<39:32>(v16295)
  t1108 = extract<31:24>(v16295)
  t1109 = extract<23:16>(v16295)
  t1110 = extract<15:8>(v16295)
  t1111 = extract<63:56>(v16512)
  t1112 = extract<55:48>(v16512)
  t1113 = extract<47:40>(v16512)
  t1114 = extract<39:32>(v16512)
  t1115 = extract<31:24>(v16512)
  t1116 = extract<23:16>(v16512)
  t1117 = extract<15:8>(v16512)
  t1118 = extract<63:56>(v16663)
  t1119 = extract<55:48>(v16663)
  t1120 = extract<47:40>(v16663)
  t1121 = extract<39:32>(v16663)
  t1122 = extract<31:24>(v16663)
  t1123 = extract<23:16>(v16663)
  t1124 = extract<15:8>(v16663)
  t1125 = extract<63:56>(v16918)
  t1126 = extract<55:48>(v16918)
  t1127 = extract<47:40>(v16918)
  t1128 = extract<39:32>(v16918)
  t1129 = extract<31:24>(v16918)
  t1130 = extract<23:16>(v16918)
  t1131 = extract<15:8>(v16918)
  t1132 = extract<63:56>(v16894)
  t1133 = extract<55:48>(v16894)
  t1134 = extract<47:40>(v16894)
  t1135 = extract<39:32>(v16894)
  t1136 = extract<31:24>(v16894)
  t1137 = extract<23:16>(v16894)
  t1138 = extract<15:8>(v16894)
  t1139 = extract<63:56>(v16916)
  t1140 = extract<55:48>(v16916)
  t1141 = extract<47:40>(v16916)
  t1142 = extract<39:32>(v16916)
  t1143 = extract<31:24>(v16916)
  t1144 = extract<23:16>(v16916)
  t1145 = extract<15:8>(v16916)
  t1146 = extract<63:56>(v16892)
  t1147 = extract<55:48>(v16892)
  t1148 = extract<47:40>(v16892)
  t1149 = extract<39:32>(v16892)
  t1150 = extract<31:24>(v16892)
  t1151 = extract<23:16>(v16892)
  t1152 = extract<15:8>(v16892)
  t1153 = extract<63:56>(v16902)
  t1154 = extract<55:48>(v16902)
  t1155 = extract<47:40>(v16902)
  t1156 = extract<39:32>(v16902)
  t1157 = extract<31:24>(v16902)
  t1158 = extract<23:16>(v16902)
  t1159 = extract<15:8>(v16902)
  t1160 = extract<63:56>(v16934)
  t1161 = extract<55:48>(v16934)
  t1162 = extract<47:40>(v16934)
  t1163 = extract<39:32>(v16934)
  t1164 = extract<31:24>(v16934)
  t1165 = extract<23:16>(v16934)
  t1166 = extract<15:8>(v16934)
  t1167 = extract<63:56>(v16932)
  t1168 = extract<55:48>(v16932)
  t1169 = extract<47:40>(v16932)
  t1170 = extract<39:32>(v16932)
  t1171 = extract<31:24>(v16932)
  t1172 = extract<23:16>(v16932)
  t1173 = extract<15:8>(v16932)
  t1174 = (v17214 - 0x40)
  t1175 = (v17214 - 0x320)
  t1176 = extract<63:56>(v17149)
  t1177 = extract<55:48>(v17149)
  t1178 = extract<47:40>(v17149)
  t1179 = extract<39:32>(v17149)
  t1180 = extract<31:24>(v17149)
  t1181 = extract<23:16>(v17149)
  t1182 = extract<15:8>(v17149)
  t1183 = extract<63:56>(v17214)
  t1184 = extract<55:48>(v17214)
  t1185 = extract<47:40>(v17214)
  t1186 = extract<39:32>(v17214)
  t1187 = extract<31:24>(v17214)
  t1188 = extract<23:16>(v17214)
  t1189 = extract<15:8>(v17214)
  t1190 = extract<63:56>(v17151)
  t1191 = extract<55:48>(v17151)
  t1192 = extract<47:40>(v17151)
  t1193 = extract<39:32>(v17151)
  t1194 = extract<31:24>(v17151)
  t1195 = extract<23:16>(v17151)
  t1196 = extract<15:8>(v17151)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b7a7ba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14087a6b3: mov rbp, rsp
    rbp = v2770;

    // 0x14087a6c9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14087a6d4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14087a6ee: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14087a732: mov rcx, r8
    rcx = v2870;

    // 0x14087a745: imul rcx, r14
    rcx = v2890;

    // 0x14087a759: mov rdi, rsi
    rdi = v2912;

    // 0x14087a76f: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14087a787: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14087a7ab: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14087a7ba: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14087a7c9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14087a7d8: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14087a7e7: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14087a814: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14087a823: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14087a832: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14087a841: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14087a846: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14087a85f: mov rsi, r8
    rsi = v2870;

    // 0x14087a872: imul rdi, r14
    rdi = v3185;

    // 0x14087a8a5: mov rcx, r8
    rcx = v2870;

    // 0x14087a8ab: mov rdi, rsi
    rdi = v3241;

    // 0x14087a8c2: imul rcx, r14
    rcx = v3273;

    // 0x14087a8ee: mov rsi, r8
    rsi = v2870;

    // 0x14087a901: imul rdi, r14
    rdi = v3354;

    // 0x14087a926: mov rsi, r8
    rsi = v2870;

    // 0x14087a939: imul rdi, r14
    rdi = v3424;

    // 0x14087a95e: mov rsi, r8
    rsi = v2870;

    // 0x14087a971: imul rdi, r14
    rdi = v3494;

    // 0x14087a990: mov rcx, r9
    rcx = v2818;

    // 0x14087a9a0: mov rsi, rcx
    rsi = v3575;

    // 0x14087a9b7: mov rax, r8
    rax = v2870;

    // 0x14087a9ca: imul rcx, r14
    rcx = v3617;

    // 0x14087a9de: add r10, r11
    r10 = t1;

    // 0x14087aa10: add rdx, rcx
    rdx = t2;

    // 0x14087aa2e: mov rax, r15
    rax = v3011;

    // 0x14087aa38: sub rax, rcx
    rax = t3;

    // 0x14087aa48: add rcx, rax
    rcx = t4;

    // 0x14087aa55: add rdx, rcx
    rdx = t5;

    // 0x14087aa69: add rcx, rax
    rcx = t6;

    // 0x14087aa76: add rdx, rcx
    rdx = t7;

    // 0x14087aa8a: add rcx, rax
    rcx = t8;

    // 0x14087aa97: add rdx, rcx
    rdx = t9;

    // 0x14087aaab: add rcx, rax
    rcx = t10;

    // 0x14087aab8: add r11, rcx
    r11 = t11;

    // 0x14087aabb: mov rcx, r10
    rcx = v3760;

    // 0x14087aad3: add rcx, rax
    rcx = t12;

    // 0x14087aae0: add rsi, rcx
    rsi = t13;

    // 0x14087ab01: mov rdx, r14
    rdx = v2866;

    // 0x14087ab0b: imul rcx, r14
    rcx = v3978;

    // 0x14087ab1d: mov rbx, r9
    rbx = v3999;

    // 0x14087ab20: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2818;

    // 0x14087ab41: add r15, rax
    r15 = v4050;

    // 0x14087ab58: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2959;

    // 0x14087ab8c: mov r8, qword ptr [rbp - 8]
    r8 = v3793;

    // 0x14087ab98: mov r8, qword ptr [rbp - 0x60]
    r8 = v3831;

    // 0x14087aba4: mov r8, qword ptr [rbp - 0x20]
    r8 = v3869;

    // 0x14087abc7: mov r11, r10
    r11 = v3760;

    // 0x14087abca: add rbx, rcx
    rbx = v4090;

    // 0x14087abd4: mov rcx, rax
    rcx = v4129;

    // 0x14087abd7: imul rcx, rdx
    rcx = v4243;

    // 0x14087ac40: imul rdi, rbx
    rdi = v4352;

    // 0x14087ac4e: add r15, rax
    r15 = v4396;

    // 0x14087ac6d: mov rcx, r9
    rcx = v3999;

    // 0x14087ac70: mov r15, r9
    r15 = v3999;

    // 0x14087ac89: mov rdi, rcx
    rdi = v4460;

    // 0x14087ac95: or rdx, rax
    rdx = v4449;

    // 0x14087aca0: mov rsi, r15
    rsi = v4458;

    // 0x14087accb: add rdx, rax
    rdx = v4579;

    // 0x14087ad03: mov r13, rdi
    r13 = v4497;

    // 0x14087ad0a: mov rdx, rcx
    rdx = v4671;

    // 0x14087ad11: or r10, rdx
    r10 = v4647;

    // 0x14087ad2d: mov rcx, r10
    rcx = v4695;

    // 0x14087ad36: add rcx, rax
    rcx = v4755;

    // 0x14087ad39: mov r14, rcx
    r14 = v4763;

    // 0x14087ad3c: mov rax, qword ptr [rbp - 8]
    rax = v4139;

    // 0x14087ad48: mov rax, qword ptr [rbp - 0x60]
    rax = v4156;

    // 0x14087ad50: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4173;

    // 0x14087ad66: mov r8, rdx
    r8 = v4794;

    // 0x14087ad69: mov rdx, rax
    rdx = v4790;

    // 0x14087ad82: mov rdi, rax
    rdi = v4854;

    // 0x14087ad8f: mov r9, rax
    r9 = v4876;

    // 0x14087adf5: mov r9, rcx
    r9 = v4833;

    // 0x14087ae7e: mov rdx, rcx
    rdx = v5257;

    // 0x14087ae85: or r8, rdx
    r8 = v5233;

    // 0x14087aeb4: add r8, rax
    r8 = v5319;

    // 0x14087aeb7: mov r10, r8
    r10 = v5327;

    // 0x14087aeba: mov rax, qword ptr [rbp - 0xb8]
    rax = v4188;

    // 0x14087aec5: mov r13, r15
    r13 = v4458;

    // 0x14087af71: mov r12, r9
    r12 = v5339;

    // 0x14087af95: mov rbx, r13
    rbx = v5341;

    // 0x14087afd4: mov r9, rcx
    r9 = v5762;

    // 0x14087b04d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4497;

    // 0x14087b053: mov rdx, rcx
    rdx = v5987;

    // 0x14087b05a: or r8, rdx
    r8 = v5961;

    // 0x14087b068: mov r10, qword ptr [rbp - 0x38]
    r10 = v4534;

    // 0x14087b08d: add r8, rax
    r8 = v6057;

    // 0x14087b090: mov rdx, r8
    rdx = v6065;

    // 0x14087b093: mov rax, qword ptr [rbp - 0x78]
    rax = v3917;

    // 0x14087b09c: mov r15, qword ptr [rbp - 0x68]
    r15 = v4775;

    // 0x14087b0a9: mov r11, rax
    r11 = v6077;

    // 0x14087b187: mov r8, r13
    r8 = v5341;

    // 0x14087b194: mov r15, qword ptr [rbp - 0x18]
    r15 = v4497;

    // 0x14087b1a4: or rdx, rax
    rdx = v6435;

    // 0x14087b1cf: add rdx, rax
    rdx = v6523;

    // 0x14087b1d2: mov r9, rdx
    r9 = v6531;

    // 0x14087b1d5: mov r14, qword ptr [rbp - 0x1f8]
    r14 = v3115;

    // 0x14087b1dc: shr r14, 2
    r14 = t14;

    // 0x14087b1e0: mov r13, qword ptr [rbp - 0x118]
    r13 = v2824;

    // 0x14087b1f4: imul r14d, eax
    r14 = t15;

    // 0x14087b1f8: mov rax, qword ptr [rbp - 0x30]
    rax = v4203;

    // 0x14087b208: lea ecx, [r12 + r14]
    rcx = t15;

    // 0x14087b20c: mov edx, ecx
    rdx = t15;

    // 0x14087b20e: sub ecx, ebx
    rcx = t15;

    // 0x14087b216: mov rdi, rax
    rdi = v6609;

    // 0x14087b220: mov eax, r14d
    rax = t15;

    // 0x14087b223: shr eax, 0x14
    rax = t16;

    // 0x14087b226: mov rsi, rax
    rsi = v6632;

    // 0x14087b239: mov eax, r14d
    rax = t15;

    // 0x14087b23c: shr eax, 0x13
    rax = t17;

    // 0x14087b247: lea eax, [rdi + rsi]
    rax = t16;

    // 0x14087b24a: sub eax, ebx
    rax = t16;

    // 0x14087b258: mov esi, r14d
    rsi = t15;

    // 0x14087b260: and esi, edi
    rsi = t18;

    // 0x14087b268: and edx, edi
    rdx = t19;

    // 0x14087b26a: mov ebx, ecx
    rbx = t15;

    // 0x14087b26c: and ebx, edi
    rbx = t20;

    // 0x14087b26e: mov r9d, ecx
    r9 = t15;

    // 0x14087b277: and r9d, r10d
    r9 = t21;

    // 0x14087b27a: add r9d, r9d
    r9 = t22;

    // 0x14087b27d: lea r11d, [rcx + r10]
    r11 = t23;

    // 0x14087b281: and r11d, edi
    r11 = t24;

    // 0x14087b284: neg r9d
    r9 = t25;

    // 0x14087b289: adc ax, 0
    rax = t26;

    // 0x14087b28f: sbb ax, 0
    rax = t26;

    // 0x14087b293: add ecx, r9d
    rcx = t27;

    // 0x14087b296: add ecx, 0x3e017
    rcx = t28;

    // 0x14087b29c: mov r9, rax
    r9 = v6819;

    // 0x14087b29f: and eax, 0x251
    rax = t29;

    // 0x14087b2a4: and ecx, edi
    rcx = t30;

    // 0x14087b2b2: seta dl
    rdx = t31;

    // 0x14087b2b8: lea eax, [rdx + rax*2]
    rax = t32;

    // 0x14087b2bb: adc r9w, 0
    r9 = t33;

    // 0x14087b2c0: sub r9d, eax
    r9 = t34;

    // 0x14087b2ed: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2866;

    // 0x14087b2f4: imul rcx, rdi
    rcx = v6947;

    // 0x14087b318: shl r9d, 0x14
    r9 = t35;

    // 0x14087b323: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4280;

    // 0x14087b327: imul rax, rsi
    rax = v6988;

    // 0x14087b349: or rdx, r9
    rdx = v7025;

    // 0x14087b352: mov r15, qword ptr [rbp - 0x38]
    r15 = v4534;

    // 0x14087b369: mov r9, qword ptr [rbp - 0x110]
    r9 = v3556;

    // 0x14087b37d: add r9, rdx
    r9 = v7112;

    // 0x14087b39a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3760;

    // 0x14087b3a2: add rcx, rdx
    rcx = v7163;

    // 0x14087b3d6: imul rax, rdi
    rax = v7224;

    // 0x14087b3fa: imul r9, rsi
    r9 = v7263;

    // 0x14087b40e: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v3024;

    // 0x14087b43f: add rcx, r10
    rcx = v7338;

    // 0x14087b45e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4497;

    // 0x14087b464: mov rdx, rcx
    rdx = v7399;

    // 0x14087b46b: or r9, rdx
    r9 = v7373;

    // 0x14087b49a: add r9, rax
    r9 = v7467;

    // 0x14087b4a1: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5339;

    // 0x14087b4aa: mov r8, qword ptr [rbp - 0x60]
    r8 = v4820;

    // 0x14087b4b3: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4818;

    // 0x14087b4c9: mov r15, qword ptr [rbp - 0x68]
    r15 = v4775;

    // 0x14087b4d3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6100;

    // 0x14087b52f: lea edx, [rax + r14]
    rdx = t15;

    // 0x14087b536: sub edx, r10d
    rdx = t15;

    // 0x14087b54c: sub edx, ebx
    rdx = t15;

    // 0x14087b561: sub edx, r9d
    rdx = t15;

    // 0x14087b56f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5415;

    // 0x14087b576: lea r10d, [rdx + r9]
    r10 = t15;

    // 0x14087b57a: sub r10d, eax
    r10 = t15;

    // 0x14087b583: sub edx, eax
    rdx = t15;

    // 0x14087b585: mov r13d, edx
    r13 = t15;

    // 0x14087b58d: mov edi, r10d
    rdi = t15;

    // 0x14087b590: sub r10d, edx
    r10 = t15;

    // 0x14087b5a5: mov r10, rax
    r10 = v7942;

    // 0x14087b5fa: mov rcx, r15
    rcx = v7951;

    // 0x14087b632: shr r14d, 0x1f
    r14 = t36;

    // 0x14087b63f: sub r14b, bl
    r14 = t37;

    // 0x14087b642: add dl, r14b
    rdx = t38;

    // 0x14087b645: sub dl, sil
    rdx = t38;

    // 0x14087b648: sub dl, r8b
    rdx = t38;

    // 0x14087b64b: sub dl, al
    rdx = t38;

    // 0x14087b64d: sub dl, r10b
    rdx = t38;

    // 0x14087b653: sub dl, r9b
    rdx = t38;

    // 0x14087b656: mov eax, edx
    rax = t39;

    // 0x14087b658: and al, 1
    rax = t40;

    // 0x14087b65a: add al, al
    rax = t41;

    // 0x14087b65c: sub dl, al
    rdx = t42;

    // 0x14087b65e: lea eax, [rdx + 1]
    rax = t43;

    // 0x14087b661: and al, 0xe
    rax = t44;

    // 0x14087b663: sub dl, al
    rdx = t45;

    // 0x14087b665: mov rax, qword ptr [rbp - 0x58]
    rax = v7475;

    // 0x14087b681: mov r8, qword ptr [rbp - 0x128]
    r8 = v7594;

    // 0x14087b695: mov r14, qword ptr [rbp - 0x208]
    r14 = v7639;

    // 0x14087b6a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7728;

    // 0x14087b6b4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7787;

    // 0x14087b6c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7838;

    // 0x14087b6cb: and edi, eax
    rdi = t46;

    // 0x14087b6d6: and r13d, eax
    r13 = t47;

    // 0x14087b6e0: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7912;

    // 0x14087b6e7: mov ecx, edi
    rcx = t15;

    // 0x14087b6e9: and ecx, eax
    rcx = t48;

    // 0x14087b6f6: lea eax, [rdx + 0xf]
    rax = t49;

    // 0x14087b6f9: and al, 0x1f
    rax = t50;

    // 0x14087b6fb: add dl, 0xe
    rdx = t51;

    // 0x14087b6fe: and dl, 0x1f
    rdx = t52;

    // 0x14087b704: setne cl
    rcx = t53;

    // 0x14087b709: sbb cl, 0
    rcx = t54;

    // 0x14087b70c: shl cl, 5
    rcx = t55;

    // 0x14087b70f: or cl, al
    rcx = t56;

    // 0x14087b71c: mov rdx, rdi
    rdx = v8578;

    // 0x14087b71f: mov eax, edx
    rax = t15;

    // 0x14087b721: and eax, ecx
    rax = t57;

    // 0x14087b723: add eax, eax
    rax = t58;

    // 0x14087b72a: add ecx, edi
    rcx = t59;

    // 0x14087b72c: mov edx, ecx
    rdx = t59;

    // 0x14087b72e: sub ecx, eax
    rcx = t60;

    // 0x14087b743: and edx, esi
    rdx = t61;

    // 0x14087b75c: mov rax, qword ptr [rbp - 0xd0]
    rax = v4876;

    // 0x14087b763: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6236;

    // 0x14087b77c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5608;

    // 0x14087b785: mov rax, qword ptr [rbp - 0x70]
    rax = v4854;

    // 0x14087b7a5: mov rax, r8
    rax = v8414;

    // 0x14087b7f3: mov rax, qword ptr [rbp - 0x20]
    rax = v6632;

    // 0x14087b7f7: add eax, edi
    rax = t16;

    // 0x14087b800: mov r15, qword ptr [rbp - 0x30]
    r15 = v8450;

    // 0x14087b815: mov r12, qword ptr [rbp - 0x218]
    r12 = v5762;

    // 0x14087b81f: add r12d, eax
    r12 = t16;

    // 0x14087b830: mov rax, r14
    rax = v8432;

    // 0x14087b84e: sub r12d, r9d
    r12 = t16;

    // 0x14087b851: sub r12d, r13d
    r12 = t16;

    // 0x14087b856: mov r14, qword ptr [rbp - 0x38]
    r14 = v8482;

    // 0x14087b864: add r12d, eax
    r12 = t16;

    // 0x14087b870: mov rax, qword ptr [rbp - 0xf0]
    rax = v6236;

    // 0x14087b87a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5608;

    // 0x14087b8a5: mov r8, rcx
    r8 = v9278;

    // 0x14087b8bb: sub r12d, esi
    r12 = t16;

    // 0x14087b8be: sub r12d, ecx
    r12 = t16;

    // 0x14087b8c4: mov r15d, dword ptr [rbp - 0xe8]
    r15 = t62;

    // 0x14087b8d6: add r12d, r9d
    r12 = t16;

    // 0x14087b8db: mov r10, qword ptr [rbp - 0x40]
    r10 = v8514;

    // 0x14087b910: sub r12d, edx
    r12 = t16;

    // 0x14087b913: sub r12d, ebx
    r12 = t16;

    // 0x14087b916: mov r8d, dword ptr [rbp - 0x68]
    r8 = t46;

    // 0x14087b921: adc r12w, 0
    r12 = t63;

    // 0x14087b929: mov r14, qword ptr [rbp - 0x120]
    r14 = v8560;

    // 0x14087b95c: mov r10, qword ptr [rbp - 0x20]
    r10 = v8985;

    // 0x14087b960: add r10d, eax
    r10 = t16;

    // 0x14087b963: sub r10d, r11d
    r10 = t16;

    // 0x14087b966: sub r10d, r13d
    r10 = t16;

    // 0x14087b969: add r10d, r15d
    r10 = t16;

    // 0x14087b96c: sub r10d, esi
    r10 = t16;

    // 0x14087b96f: sub r10d, ecx
    r10 = t16;

    // 0x14087b972: add r10d, r9d
    r10 = t16;

    // 0x14087b975: sub r10d, edx
    r10 = t16;

    // 0x14087b978: sub r10d, ebx
    r10 = t16;

    // 0x14087b97b: sub r12d, r8d
    r12 = t64;

    // 0x14087b97e: sub r10d, r8d
    r10 = t16;

    // 0x14087b981: mov rax, r14
    rax = v9494;

    // 0x14087b984: shr eax, 0x13
    rax = t65;

    // 0x14087b987: sub r10d, edi
    r10 = t16;

    // 0x14087b98a: lea eax, [rax + r10*2]
    rax = t66;

    // 0x14087b994: mov edx, dword ptr [rbp - 0x130]
    rdx = t48;

    // 0x14087b99a: mov ecx, edx
    rcx = t48;

    // 0x14087b99c: shr ecx, 0x13
    rcx = t67;

    // 0x14087b9a2: sbb r12w, di
    r12 = t68;

    // 0x14087b9a6: sub r12d, eax
    r12 = t69;

    // 0x14087b9a9: lea edx, [rcx + r12*2]
    rdx = t70;

    // 0x14087b9b2: mov ecx, edx
    rcx = t70;

    // 0x14087b9b4: and ecx, eax
    rcx = t71;

    // 0x14087b9b6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v8705;

    // 0x14087b9c2: and esi, edi
    rsi = t72;

    // 0x14087b9c4: mov ebx, dword ptr [rbp - 0x88]
    rbx = t61;

    // 0x14087b9cc: mov rdi, rsi
    rdi = v9764;

    // 0x14087b9cf: adc cx, 0
    rcx = t73;

    // 0x14087b9dc: mov esi, r12d
    rsi = t69;

    // 0x14087b9df: adc si, 0
    rsi = t74;

    // 0x14087b9e3: sub esi, ecx
    rsi = t75;

    // 0x14087b9e5: shl esi, 0x14
    rsi = t76;

    // 0x14087b9e8: add esi, edi
    rsi = t77;

    // 0x14087b9ea: add esi, 0xc6900000
    rsi = t78;

    // 0x14087b9f0: mov cl, byte ptr [rbp - 0x84]
    rcx = t79;

    // 0x14087b9f6: shr esi, cl
    rsi = t80;

    // 0x14087b9f8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7912;

    // 0x14087b9ff: lea edi, [rsi + rcx]
    rdi = t81;

    // 0x14087ba02: and ecx, esi
    rcx = t82;

    // 0x14087ba04: add ecx, ecx
    rcx = t83;

    // 0x14087ba06: mov ebx, edi
    rbx = t81;

    // 0x14087ba08: sub edi, ecx
    rdi = t84;

    // 0x14087ba0a: mov r8d, esi
    r8 = t80;

    // 0x14087ba0d: mov ecx, esi
    rcx = t80;

    // 0x14087ba0f: shr esi, 0x13
    rsi = t85;

    // 0x14087ba12: and esi, edx
    rsi = t86;

    // 0x14087ba19: and r8d, edx
    r8 = t87;

    // 0x14087ba1c: and ebx, edx
    rbx = t88;

    // 0x14087ba24: and r14d, edi
    r14 = t89;

    // 0x14087ba27: mov r10d, edi
    r10 = t84;

    // 0x14087ba2a: and r10d, edx
    r10 = t90;

    // 0x14087ba2d: add r14d, r14d
    r14 = t91;

    // 0x14087ba30: add r9d, edi
    r9 = t92;

    // 0x14087ba39: and r9d, edx
    r9 = t93;

    // 0x14087ba42: neg r14d
    r14 = t94;

    // 0x14087ba45: shr ecx, 0x14
    rcx = t95;

    // 0x14087ba4b: adc si, 0
    rsi = t96;

    // 0x14087ba52: lea edx, [rdi + r14 + 0xb3e70]
    rdx = t97;

    // 0x14087ba5a: adc cx, r12w
    rcx = t98;

    // 0x14087ba5e: sub ecx, esi
    rcx = t99;

    // 0x14087ba60: shr r10d, 0x13
    r10 = t100;

    // 0x14087ba64: lea esi, [r10 + rcx*2]
    rsi = t101;

    // 0x14087ba68: and esi, eax
    rsi = t102;

    // 0x14087ba6a: and edx, r13d
    rdx = t103;

    // 0x14087ba70: adc si, 0
    rsi = t104;

    // 0x14087ba77: adc cx, 0
    rcx = t105;

    // 0x14087ba7b: sub ecx, esi
    rcx = t106;

    // 0x14087ba7d: add ecx, 0xc69
    rcx = t107;

    // 0x14087ba83: mov esi, ecx
    rsi = t107;

    // 0x14087ba85: shl esi, 0x14
    rsi = t108;

    // 0x14087ba88: or esi, edx
    rsi = t109;

    // 0x14087ba8f: mov edi, esi
    rdi = t109;

    // 0x14087ba91: and edi, eax
    rdi = t110;

    // 0x14087ba98: and esi, eax
    rsi = t111;

    // 0x14087ba9a: shr edi, 0xf
    rdi = t112;

    // 0x14087ba9d: shr ecx, 0xa
    rcx = t113;

    // 0x14087baa0: and ecx, 3
    rcx = t114;

    // 0x14087baa3: imul ecx, ecx, 0x279f
    rcx = t115;

    // 0x14087baa9: add ecx, esi
    rcx = t116;

    // 0x14087baab: imul ebx, edi, 0x3051
    rbx = t117;

    // 0x14087bab1: add ebx, ecx
    rbx = t118;

    // 0x14087bab3: imul ecx, esi, 0x3051
    rcx = t119;

    // 0x14087bab9: mov edx, ecx
    rdx = t119;

    // 0x14087babb: shr ecx, 0xf
    rcx = t120;

    // 0x14087babe: add ecx, ebx
    rcx = t121;

    // 0x14087bac0: imul r10d, edi, 0x279f
    r10 = t122;

    // 0x14087bac7: mov edi, r10d
    rdi = t122;

    // 0x14087baca: shr r10d, 0xf
    r10 = t123;

    // 0x14087bace: add r10d, ecx
    r10 = t124;

    // 0x14087bad1: imul esi, esi, 0x279f
    rsi = t125;

    // 0x14087bad7: shl edi, 0xf
    rdi = t126;

    // 0x14087bada: add edi, esi
    rdi = t127;

    // 0x14087badc: shl edx, 0xf
    rdx = t128;

    // 0x14087badf: add edx, edi
    rdx = t129;

    // 0x14087bae1: mov r11d, edi
    r11 = t127;

    // 0x14087bae9: and r11d, eax
    r11 = t130;

    // 0x14087baec: mov r14d, edx
    r14 = t129;

    // 0x14087baef: and r14d, eax
    r14 = t131;

    // 0x14087baf2: mov r15d, edx
    r15 = t129;

    // 0x14087baf5: and r15d, r13d
    r15 = t132;

    // 0x14087bafd: lea r9d, [rdx + rdi]
    r9 = t133;

    // 0x14087bb01: mov ebx, r9d
    rbx = t133;

    // 0x14087bb04: and ebx, r13d
    rbx = t134;

    // 0x14087bb07: mov ecx, ebx
    rcx = t134;

    // 0x14087bb09: shr ecx, 7
    rcx = t135;

    // 0x14087bb0c: mov r8d, r14d
    r8 = t131;

    // 0x14087bb0f: shr r8d, 0x14
    r8 = t136;

    // 0x14087bb19: seta r12b
    r12 = t137;

    // 0x14087bb1d: add r12d, r10d
    r12 = t138;

    // 0x14087bb25: seta sil
    rsi = t139;

    // 0x14087bb29: add esi, r12d
    rsi = t140;

    // 0x14087bb2c: shl esi, 0xa
    rsi = t141;

    // 0x14087bb32: adc r8w, 0
    r8 = t142;

    // 0x14087bb37: add r8d, esi
    r8 = t143;

    // 0x14087bb3f: lea r10d, [r8 + rsi]
    r10 = t144;

    // 0x14087bb43: mov r15d, r10d
    r15 = t144;

    // 0x14087bb46: shl r10d, 0xd
    r10 = t145;

    // 0x14087bb4a: add edx, ecx
    rdx = t146;

    // 0x14087bb4c: or ecx, r10d
    rcx = t147;

    // 0x14087bb4f: and ecx, r9d
    rcx = t148;

    // 0x14087bb52: add edx, edi
    rdx = t149;

    // 0x14087bb54: add edx, r10d
    rdx = t150;

    // 0x14087bb57: add ecx, ecx
    rcx = t151;

    // 0x14087bb59: mov r9d, edx
    r9 = t150;

    // 0x14087bb5c: sub r9d, ecx
    r9 = t152;

    // 0x14087bb5f: mov r14d, r9d
    r14 = t152;

    // 0x14087bb62: and r14d, 0x3ff
    r14 = t153;

    // 0x14087bb69: shl r14d, 9
    r14 = t154;

    // 0x14087bb6d: mov r10d, r9d
    r10 = t152;

    // 0x14087bb70: shl r10d, 9
    r10 = t155;

    // 0x14087bb74: and r10d, 0x80000
    r10 = t156;

    // 0x14087bb7b: mov ecx, r14d
    rcx = t154;

    // 0x14087bb7e: and ecx, r9d
    rcx = t157;

    // 0x14087bb81: add ecx, ecx
    rcx = t158;

    // 0x14087bb83: mov r12d, r9d
    r12 = t152;

    // 0x14087bb86: lea eax, [r10 + r14]
    rax = t159;

    // 0x14087bb8d: add r9d, eax
    r9 = t160;

    // 0x14087bb90: mov edi, r9d
    rdi = t160;

    // 0x14087bb93: sub edi, ecx
    rdi = t161;

    // 0x14087bb95: and r15d, 0xfff
    r15 = t162;

    // 0x14087bb9c: mov ecx, r15d
    rcx = t162;

    // 0x14087bb9f: shr r15d, 6
    r15 = t163;

    // 0x14087bba3: mov r13d, ebx
    r13 = t134;

    // 0x14087bba6: shr r13d, 0x13
    r13 = t164;

    // 0x14087bbaa: lea eax, [r13 + r8*2 + 0xdb4]
    rax = t165;

    // 0x14087bbb2: and eax, r15d
    rax = t166;

    // 0x14087bbbb: and r12d, r15d
    r12 = t167;

    // 0x14087bbbe: mov r13d, edi
    r13 = t161;

    // 0x14087bbc1: and r13d, r15d
    r13 = t168;

    // 0x14087bbc4: mov r15d, r13d
    r15 = t168;

    // 0x14087bbc7: shr r15d, 0xd
    r15 = t169;

    // 0x14087bbcb: shr ecx, 7
    rcx = t170;

    // 0x14087bbd4: and edx, r11d
    rdx = t171;

    // 0x14087bbda: adc ax, 0
    rax = t172;

    // 0x14087bbe0: adc cx, r8w
    rcx = t173;

    // 0x14087bbe4: sub ecx, eax
    rcx = t174;

    // 0x14087bbe6: and r9d, r11d
    r9 = t175;

    // 0x14087bbe9: mov eax, r12d
    rax = t167;

    // 0x14087bbec: shr eax, 0xb
    rax = t176;

    // 0x14087bbef: add esi, ecx
    rsi = t177;

    // 0x14087bbf1: shl esi, 9
    rsi = t178;

    // 0x14087bbf4: mov ebx, dword ptr [rbp - 8]
    rbx = t159;

    // 0x14087bbfa: adc esi, eax
    rsi = t179;

    // 0x14087bbfc: shr r12d, 0x13
    r12 = t180;

    // 0x14087bc00: lea eax, [r12 + rcx*2]
    rax = t181;

    // 0x14087bc04: add eax, 0xdb4
    rax = t182;

    // 0x14087bc09: shr r10d, 0x13
    r10 = t183;

    // 0x14087bc0d: lea edx, [r10 + rsi*2]
    rdx = t184;

    // 0x14087bc11: and edx, eax
    rdx = t185;

    // 0x14087bc16: adc dx, 0
    rdx = t186;

    // 0x14087bc1d: adc cx, 0
    rcx = t187;

    // 0x14087bc21: add ecx, esi
    rcx = t188;

    // 0x14087bc23: sub ecx, edx
    rcx = t189;

    // 0x14087bc25: mov eax, ecx
    rax = t189;

    // 0x14087bc27: shl eax, 7
    rax = t190;

    // 0x14087bc2a: add eax, r15d
    rax = t191;

    // 0x14087bc2d: add eax, 0x36d00
    rax = t192;

    // 0x14087bc32: mov edx, eax
    rdx = t192;

    // 0x14087bc34: and edx, 0x7ffff
    rdx = t193;

    // 0x14087bc3a: and eax, edi
    rax = t194;

    // 0x14087bc3c: add eax, eax
    rax = t195;

    // 0x14087bc3e: add edi, edx
    rdi = t196;

    // 0x14087bc40: mov esi, edi
    rsi = t196;

    // 0x14087bc42: sub edi, eax
    rdi = t197;

    // 0x14087bc49: and esi, eax
    rsi = t198;

    // 0x14087bc4d: adc cx, 0x6da
    rcx = t199;

    // 0x14087bc52: and edi, eax
    rdi = t200;

    // 0x14087bc5c: sbb cx, 0
    rcx = t201;

    // 0x14087bc60: mov r10d, ecx
    r10 = t202;

    // 0x14087bc63: shl r10d, 0x14
    r10 = t203;

    // 0x14087bc67: or r10d, edi
    r10 = t204;

    // 0x14087bc6f: and edx, r10d
    rdx = t205;

    // 0x14087bc77: and r10d, eax
    r10 = t206;

    // 0x14087bc7a: shr edx, 0xf
    rdx = t207;

    // 0x14087bc80: imul r9d, edx, 0x183d
    r9 = t208;

    // 0x14087bc87: mov r14d, r9d
    r14 = t208;

    // 0x14087bc8a: shl r14d, 0xf
    r14 = t209;

    // 0x14087bc8e: imul edi, r10d, 0x183d
    rdi = t210;

    // 0x14087bc95: add r14d, edi
    r14 = t211;

    // 0x14087bc98: imul ebx, r10d, 0x7312
    rbx = t212;

    // 0x14087bc9f: mov r11d, ebx
    r11 = t212;

    // 0x14087bca2: shl r11d, 0xf
    r11 = t213;

    // 0x14087bca6: lea edx, [r11 + r14]
    rdx = t214;

    // 0x14087bcaa: add edx, 0x4a6b3
    rdx = t215;

    // 0x14087bcb0: mov r8d, edx
    r8 = t215;

    // 0x14087bcb3: and r8d, r15d
    r8 = t216;

    // 0x14087bcb6: mov esi, r8d
    rsi = t216;

    // 0x14087bcb9: shr esi, 8
    rsi = t217;

    // 0x14087bcbc: mov eax, esi
    rax = t217;

    // 0x14087bcbe: and al, 2
    rax = t218;

    // 0x14087bcc0: add al, al
    rax = t219;

    // 0x14087bcc2: lea r15d, [rsi + 2]
    r15 = t220;

    // 0x14087bcc6: mov r12d, r15d
    r12 = t220;

    // 0x14087bcc9: sub r15b, al
    r15 = t221;

    // 0x14087bccc: add r11d, r14d
    r11 = t222;

    // 0x14087bcd5: and r14d, r13d
    r14 = t223;

    // 0x14087bcd8: and r13d, r11d
    r13 = t224;

    // 0x14087bce0: and r11d, eax
    r11 = t225;

    // 0x14087bce3: and r12b, 0x1f
    r12 = t226;

    // 0x14087bce7: mov eax, edx
    rax = t215;

    // 0x14087bce9: shr eax, 0xd
    rax = t227;

    // 0x14087bcf0: adc al, 0
    rax = t228;

    // 0x14087bcf2: and r15b, 0x1f
    r15 = t229;

    // 0x14087bcf9: sbb al, 0
    rax = t230;

    // 0x14087bcfb: shl al, 5
    rax = t231;

    // 0x14087bcfe: or al, r15b
    rax = t232;

    // 0x14087bd0e: mov r12, qword ptr [rbp - 0x118]
    r12 = v2824;

    // 0x14087bd25: lea eax, [r10 + r10]
    rax = t233;

    // 0x14087bd29: shl r10d, 0xf
    r10 = t234;

    // 0x14087bd2d: sub r10d, eax
    r10 = t235;

    // 0x14087bd30: shr ecx, 0xa
    rcx = t236;

    // 0x14087bd33: and ecx, 3
    rcx = t237;

    // 0x14087bd36: imul eax, ecx, 0x183d
    rax = t238;

    // 0x14087bd3c: add eax, r10d
    rax = t239;

    // 0x14087bd3f: imul ecx, dword ptr [rbp - 8], 0x7312
    rcx = t240;

    // 0x14087bd46: add ecx, eax
    rcx = t241;

    // 0x14087bd48: shr r9d, 0xf
    r9 = t242;

    // 0x14087bd4c: add r9d, ecx
    r9 = t243;

    // 0x14087bd4f: shr ebx, 0xf
    rbx = t244;

    // 0x14087bd52: add ebx, r9d
    rbx = t245;

    // 0x14087bd74: mov rcx, r15
    rcx = v11296;

    // 0x14087bd7a: mov r15, qword ptr [rbp - 0x48]
    r15 = v3760;

    // 0x14087bd89: mov ecx, r13d
    rcx = t224;

    // 0x14087bd8c: shr ecx, 0x14
    rcx = t246;

    // 0x14087bd95: seta r9b
    r9 = t247;

    // 0x14087bd99: add r9d, ebx
    r9 = t248;

    // 0x14087bda1: seta dil
    rdi = t249;

    // 0x14087bda5: add edi, r9d
    rdi = t250;

    // 0x14087bda8: shl edi, 0xa
    rdi = t251;

    // 0x14087bdae: adc cx, 0
    rcx = t252;

    // 0x14087bdbc: mov r9, qword ptr [rbp - 0x160]
    r9 = v4062;

    // 0x14087bdc3: mov r10, qword ptr [rbp - 0x150]
    r10 = v4224;

    // 0x14087bdce: lea ebx, [rcx + rdi]
    rbx = t253;

    // 0x14087bdd1: add ebx, 0x55c
    rbx = t254;

    // 0x14087bdd7: mov ecx, ebx
    rcx = t254;

    // 0x14087bdd9: shl ecx, 0xc
    rcx = t255;

    // 0x14087bddc: add ecx, esi
    rcx = t256;

    // 0x14087bdde: add ecx, 2
    rcx = t257;

    // 0x14087bde1: mov esi, edx
    rsi = t215;

    // 0x14087bde3: shr esi, 7
    rsi = t258;

    // 0x14087bde6: and esi, 4
    rsi = t259;

    // 0x14087bde9: mov edi, ecx
    rdi = t257;

    // 0x14087bdeb: sub edi, esi
    rdi = t260;

    // 0x14087bded: shl edx, 4
    rdx = t261;

    // 0x14087bdf0: shr ebx, 8
    rbx = t262;

    // 0x14087bdf3: and ebx, 0xf
    rbx = t263;

    // 0x14087bdf6: or ebx, edx
    rbx = t264;

    // 0x14087bdfd: and ecx, edx
    rcx = t265;

    // 0x14087be02: adc bx, 0
    rbx = t266;

    // 0x14087be06: and edi, edx
    rdi = t267;

    // 0x14087be0a: sbb bx, 0
    rbx = t268;

    // 0x14087be0e: shl ebx, 0x14
    rbx = t269;

    // 0x14087be11: or ebx, edi
    rbx = t270;

    // 0x14087be33: mov r10, rdx
    r10 = v11740;

    // 0x14087be40: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v2972;

    // 0x14087be47: mov rdi, r8
    rdi = v11752;

    // 0x14087be4a: xor rdi, rsi
    rdi = t271;

    // 0x14087be4d: imul rdi, rsi
    rdi = t272;

    // 0x14087be51: mov rcx, rdi
    rcx = v11763;

    // 0x14087be54: shr rcx, 0x3c
    rcx = t273;

    // 0x14087be58: mov rdx, rdi
    rdx = v11763;

    // 0x14087be5b: shr rdx, 0x20
    rdx = t274;

    // 0x14087be5f: shr rdx, cl
    rdx = t275;

    // 0x14087be65: mov rbx, r10
    rbx = v11792;

    // 0x14087be68: xor rdx, rdi
    rdx = t276;

    // 0x14087be6b: imul rdx, rsi
    rdx = t277;

    // 0x14087be79: mov rsi, r8
    rsi = v11752;

    // 0x14087be7c: xor rsi, rax
    rsi = t278;

    // 0x14087be7f: imul rsi, rax
    rsi = t279;

    // 0x14087be83: mov rcx, rsi
    rcx = v11824;

    // 0x14087be86: shr rcx, 0x3c
    rcx = t280;

    // 0x14087be8a: mov rdi, rsi
    rdi = v11824;

    // 0x14087be8d: shr rdi, 0x20
    rdi = t281;

    // 0x14087be91: shr rdi, cl
    rdi = t282;

    // 0x14087be94: xor rdi, rsi
    rdi = t283;

    // 0x14087be97: mov r10, rdi
    r10 = v11853;

    // 0x14087bea4: mov rdi, r8
    rdi = v11752;

    // 0x14087bea7: mov r11, r8
    r11 = v11752;

    // 0x14087beaa: xor rdi, rsi
    rdi = t284;

    // 0x14087bead: imul rdi, rsi
    rdi = t285;

    // 0x14087beb1: mov rcx, rdi
    rcx = v11875;

    // 0x14087beb4: shr rcx, 0x3c
    rcx = t286;

    // 0x14087beb8: mov r8, rdi
    r8 = v11875;

    // 0x14087bebb: shr r8, 0x20
    r8 = t287;

    // 0x14087bebf: shr r8, cl
    r8 = t288;

    // 0x14087bec2: imul r10, rax
    r10 = t289;

    // 0x14087bec6: xor r8, rdi
    r8 = t290;

    // 0x14087bec9: imul r8, rsi
    r8 = t291;

    // 0x14087bedb: mov r14, r12
    r14 = v11285;

    // 0x14087beeb: xor r10, rdx
    r10 = t292;

    // 0x14087beff: add rax, r10
    rax = t293;

    // 0x14087bf02: xor r8, rdx
    r8 = t294;

    // 0x14087bf11: xor rdi, r8
    rdi = t295;

    // 0x14087bf14: setne cl
    rcx = t296;

    // 0x14087bf28: mov r8, r11
    r8 = v11866;

    // 0x14087bf2b: xor r8, rsi
    r8 = t297;

    // 0x14087bf2e: imul r8, rsi
    r8 = t298;

    // 0x14087bf32: mov rcx, r8
    rcx = v12035;

    // 0x14087bf35: shr rcx, 0x3c
    rcx = t299;

    // 0x14087bf39: mov r9, r8
    r9 = v12035;

    // 0x14087bf3c: shr r9, 0x20
    r9 = t300;

    // 0x14087bf40: shr r9, cl
    r9 = t301;

    // 0x14087bf4d: mov r10, qword ptr [rbp - 0x178]
    r10 = v4408;

    // 0x14087bf63: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4595;

    // 0x14087bf74: xor r9, r8
    r9 = t302;

    // 0x14087bf77: imul r9, rsi
    r9 = t303;

    // 0x14087bf7b: xor r9, rdx
    r9 = t304;

    // 0x14087bf8a: xor rcx, r9
    rcx = t305;

    // 0x14087bf8d: setne sil
    rsi = t306;

    // 0x14087bf9a: or rcx, rdi
    rcx = t307;

    // 0x14087bf9d: sete sil
    rsi = t308;

    // 0x14087bfab: mov r8, r11
    r8 = v11866;

    // 0x14087bfae: xor r8, rdi
    r8 = t309;

    // 0x14087bfb1: imul r8, rdi
    r8 = t310;

    // 0x14087bfb5: mov rcx, r8
    rcx = v12168;

    // 0x14087bfb8: shr rcx, 0x3c
    rcx = t311;

    // 0x14087bfbc: mov r9, r8
    r9 = v12168;

    // 0x14087bfbf: shr r9, 0x20
    r9 = t312;

    // 0x14087bfc3: shr r9, cl
    r9 = t313;

    // 0x14087bfc6: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5150;

    // 0x14087bfcd: mov r10, qword ptr [rbp - 0x138]
    r10 = v5211;

    // 0x14087bfdd: mov r10, qword ptr [rbp - 0x148]
    r10 = v4971;

    // 0x14087bfe8: xor r9, r8
    r9 = t314;

    // 0x14087bfeb: imul r9, rdi
    r9 = t315;

    // 0x14087bfef: xor r9, rdx
    r9 = t316;

    // 0x14087c005: mov rcx, qword ptr [rbp - 0x230]
    rcx = v5837;

    // 0x14087c00c: mov rdx, qword ptr [rbp - 0x220]
    rdx = v5939;

    // 0x14087c01a: setne r10b
    r10 = t317;

    // 0x14087c022: sete r8b
    r8 = t318;

    // 0x14087c026: mov r10, r8
    r10 = v12287;

    // 0x14087c033: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2959;

    // 0x14087c03a: mov r9, r12
    r9 = v12293;

    // 0x14087c044: mov rcx, r9
    rcx = v12304;

    // 0x14087c04b: mov rdx, r9
    rdx = v12304;

    // 0x14087c055: mov rcx, qword ptr [rbp - 0x258]
    rcx = v5463;

    // 0x14087c060: and r10d, esi
    r10 = t319;

    // 0x14087c063: mov r11, r10
    r11 = v12343;

    // 0x14087c07b: mov r8, r12
    r8 = v12293;

    // 0x14087c085: mov rcx, r8
    rcx = v12385;

    // 0x14087c08c: mov rdi, r8
    rdi = v12385;

    // 0x14087c0aa: mov r9, r12
    r9 = v12293;

    // 0x14087c0b4: mov rcx, r9
    rcx = v12443;

    // 0x14087c0bb: mov rsi, r9
    rsi = v12443;

    // 0x14087c0d2: mov r10, rcx
    r10 = v12474;

    // 0x14087c0f0: mov r8, r12
    r8 = v12293;

    // 0x14087c0fa: mov rcx, r8
    rcx = v12523;

    // 0x14087c101: mov r9, r8
    r9 = v12523;

    // 0x14087c118: mov rbx, rcx
    rbx = v12554;

    // 0x14087c139: mov r8, rcx
    r8 = v12594;

    // 0x14087c143: imul rax, r11
    rax = t320;

    // 0x14087c147: mov r11, r14
    r11 = v11936;

    // 0x14087c14d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2866;

    // 0x14087c167: sub rsi, rax
    rsi = t321;

    // 0x14087c16a: imul rsi, rcx
    rsi = v12644;

    // 0x14087c16e: mov rcx, rbx
    rcx = v12561;

    // 0x14087c181: mov r9, rcx
    r9 = v12676;

    // 0x14087c195: mov r8, r12
    r8 = v12293;

    // 0x14087c19f: mov rcx, r8
    rcx = v12707;

    // 0x14087c1a6: mov r10, r8
    r10 = v12707;

    // 0x14087c1be: add rsi, rax
    rsi = t322;

    // 0x14087c1c1: mov rax, r10
    rax = v12747;

    // 0x14087c1c4: sub rax, rsi
    rax = t323;

    // 0x14087c1d1: add r14, rax
    r14 = t324;

    // 0x14087c1e2: mov r8, r12
    r8 = v12293;

    // 0x14087c1ec: mov rcx, r8
    rcx = v12808;

    // 0x14087c1f3: mov rdi, r8
    rdi = v12808;

    // 0x14087c1fd: add r14, rsi
    r14 = v12765;

    // 0x14087c211: mov rsi, r12
    rsi = v12293;

    // 0x14087c21b: mov rcx, rsi
    rcx = v12867;

    // 0x14087c222: mov r8, rsi
    r8 = v12867;

    // 0x14087c24d: mov r9, r12
    r9 = v12293;

    // 0x14087c257: mov rcx, r9
    rcx = v12934;

    // 0x14087c25e: mov rsi, r9
    rsi = v12934;

    // 0x14087c27c: mov r9, r12
    r9 = v12293;

    // 0x14087c286: mov rcx, r9
    rcx = v12992;

    // 0x14087c28d: mov r10, r9
    r10 = v12992;

    // 0x14087c2be: mov r10, qword ptr [rbp - 0x80]
    r10 = v4280;

    // 0x14087c2c8: mov r15, r11
    r15 = v12618;

    // 0x14087c2cb: mov rax, r14
    rax = v12837;

    // 0x14087c2ce: neg rax
    rax = t325;

    // 0x14087c2db: sub r13, r14
    r13 = t326;

    // 0x14087c2e5: imul r13, rdx
    r13 = v13089;

    // 0x14087c2ef: mov rcx, qword ptr [rbp - 0x260]
    rcx = v6353;

    // 0x14087c2f6: mov rdx, qword ptr [rbp - 0x250]
    rdx = v6411;

    // 0x14087c308: mov rdx, r9
    rdx = v13134;

    // 0x14087c31c: mov r9, r12
    r9 = v12293;

    // 0x14087c326: mov rcx, r9
    rcx = v13153;

    // 0x14087c32d: mov r11, r9
    r11 = v13153;

    // 0x14087c337: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6112;

    // 0x14087c360: mov r8, rax
    r8 = v13079;

    // 0x14087c363: sub r8, r13
    r8 = t327;

    // 0x14087c373: add r9, r8
    r9 = t328;

    // 0x14087c37a: add r13, r9
    r13 = v13110;

    // 0x14087c37d: sub rax, r13
    rax = t329;

    // 0x14087c38a: add rcx, rax
    rcx = t330;

    // 0x14087c38d: mov rsi, rcx
    rsi = v13290;

    // 0x14087c39a: mov r12, qword ptr [rbp - 0x78]
    r12 = v6100;

    // 0x14087c39e: mov r10, r12
    r10 = v13302;

    // 0x14087c3a1: xor r10, rax
    r10 = v13300;

    // 0x14087c3a8: mov rcx, r10
    rcx = v13313;

    // 0x14087c3af: mov rdx, r10
    rdx = v13313;

    // 0x14087c3c6: mov r11, r12
    r11 = v13302;

    // 0x14087c3c9: xor r11, r10
    r11 = v13349;

    // 0x14087c3d0: mov rcx, r11
    rcx = v13360;

    // 0x14087c3d7: mov rbx, r11
    rbx = v13360;

    // 0x14087c3ef: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3760;

    // 0x14087c428: mov r11, r12
    r11 = v13302;

    // 0x14087c42b: xor r11, r10
    r11 = v13480;

    // 0x14087c432: mov rcx, r11
    rcx = v13491;

    // 0x14087c439: mov rbx, r11
    rbx = v13491;

    // 0x14087c443: mov rax, qword ptr [rbp - 0x248]
    rax = v6856;

    // 0x14087c44a: mov rcx, qword ptr [rbp - 0x240]
    rcx = v6997;

    // 0x14087c451: add ecx, eax
    rcx = t331;

    // 0x14087c453: add ecx, 0xa5100000
    rcx = t332;

    // 0x14087c459: mov rax, qword ptr [rbp - 0x268]
    rax = v6702;

    // 0x14087c497: mov rbx, r12
    rbx = v13302;

    // 0x14087c49a: xor rbx, r11
    rbx = v13587;

    // 0x14087c4a1: mov rcx, rbx
    rcx = v13598;

    // 0x14087c4a8: mov r15, rbx
    r15 = v13598;

    // 0x14087c4bc: mov rax, qword ptr [rbp - 0x238]
    rax = v7177;

    // 0x14087c4c3: mov r10, qword ptr [rbp - 0x228]
    r10 = v7350;

    // 0x14087c4d5: mov rax, qword ptr [rbp - 0x70]
    rax = v13467;

    // 0x14087c502: xor r12, r15
    r12 = v13699;

    // 0x14087c509: mov rcx, r12
    rcx = v13708;

    // 0x14087c510: mov r10, r12
    r10 = v13708;

    // 0x14087c52b: sub r8, r9
    r8 = v13242;

    // 0x14087c52e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13428;

    // 0x14087c532: sub r8, rcx
    r8 = v13766;

    // 0x14087c542: add rax, r8
    rax = t333;

    // 0x14087c545: add r14, qword ptr [rbp - 0x200]
    r14 = t334;

    // 0x14087c54c: add r14, r13
    r14 = t335;

    // 0x14087c54f: add r14, rcx
    r14 = v13810;

    // 0x14087c55c: add rcx, r14
    rcx = t336;

    // 0x14087c56d: add rcx, rax
    rcx = v13828;

    // 0x14087c577: mov r10, qword ptr [rbp - 0x20]
    r10 = v12343;

    // 0x14087c57b: mov rdx, qword ptr [rbp - 0x278]
    rdx = v3664;

    // 0x14087c582: imul r10, rdx
    r10 = t337;

    // 0x14087c586: mov r12, qword ptr [rbp - 0xd8]
    r12 = v12676;

    // 0x14087c58d: mov rbx, r12
    rbx = v13887;

    // 0x14087c590: mov r15, qword ptr [rbp - 0xd0]
    r15 = v12624;

    // 0x14087c597: or rbx, r15
    rbx = v13891;

    // 0x14087c5a4: imul rcx, qword ptr [rbp - 0x1f0]
    rcx = t338;

    // 0x14087c5b3: mov rax, qword ptr [rbp - 0x100]
    rax = v3645;

    // 0x14087c5ba: sub rax, r10
    rax = t339;

    // 0x14087c5bd: add rcx, rax
    rcx = t340;

    // 0x14087c5c0: imul rcx, rbx
    rcx = v13927;

    // 0x14087c5c8: sub rax, rcx
    rax = t341;

    // 0x14087c5cb: add rax, qword ptr [rbp - 0x30]
    rax = v13950;

    // 0x14087c5cf: mov r13, qword ptr [rbp - 0x38]
    r13 = v13097;

    // 0x14087c5d3: imul rax, r13
    rax = v13958;

    // 0x14087c5d7: sub rdx, r10
    rdx = t342;

    // 0x14087c5da: sub rdx, rcx
    rdx = t343;

    // 0x14087c5dd: sub rdx, rax
    rdx = t344;

    // 0x14087c5e5: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3575;

    // 0x14087c5ec: sub rsi, r10
    rsi = t345;

    // 0x14087c5ef: sub rsi, rcx
    rsi = t346;

    // 0x14087c5f2: sub rsi, rax
    rsi = t347;

    // 0x14087c5f5: sub rsi, rdx
    rsi = v14018;

    // 0x14087c5f8: mov r8, rdx
    r8 = v13996;

    // 0x14087c605: add rdx, rsi
    rdx = t348;

    // 0x14087c608: mov r14, qword ptr [rbp - 0x40]
    r14 = v13415;

    // 0x14087c610: sub rsi, rdx
    rsi = v14026;

    // 0x14087c613: mov r9, rsi
    r9 = v14052;

    // 0x14087c620: add rsi, r9
    rsi = t349;

    // 0x14087c623: add r10, qword ptr [rbp - 0x108]
    r10 = t350;

    // 0x14087c62a: add r10, rcx
    r10 = t351;

    // 0x14087c62d: add r10, rax
    r10 = t352;

    // 0x14087c630: add r10, r8
    r10 = v14088;

    // 0x14087c633: add r10, rdx
    r10 = v14096;

    // 0x14087c63a: add r10, rsi
    r10 = v14104;

    // 0x14087c64b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3760;

    // 0x14087c656: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13467;

    // 0x14087c671: or r8, rax
    r8 = v14180;

    // 0x14087c674: or r8, rsi
    r8 = v14182;

    // 0x14087c681: imul rcx, r8
    rcx = v14196;

    // 0x14087c68f: mov rax, r8
    rax = v14189;

    // 0x14087c692: mul rdx
    rax = v14202;

    // 0x14087c695: or rdx, rcx
    rdx = v14198;

    // 0x14087c6b2: mov rdx, qword ptr [rbp - 0x188]
    rdx = v2933;

    // 0x14087c6bd: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2792;

    // 0x14087c6cf: add rdx, rsi
    rdx = v14246;

    // 0x14087c6d2: add rdx, rcx
    rdx = v14240;

    // 0x14087c6e3: mov rax, qword ptr [rbp - 0x190]
    rax = v2946;

    // 0x14087c6ea: imul rcx, rax
    rcx = t353;

    // 0x14087c6ee: imul rbx, rax
    rbx = v14295;

    // 0x14087c6fc: imul rsi, rbx
    rsi = t354;

    // 0x14087c700: add rsi, rcx
    rsi = t355;

    // 0x14087c70d: imul rcx, rbx
    rcx = t356;

    // 0x14087c71b: mov rdx, rax
    rdx = v14295;

    // 0x14087c71e: imul rdx, r10
    rdx = t357;

    // 0x14087c725: imul r10, rax
    r10 = t358;

    // 0x14087c729: mov r9, qword ptr [rbp - 0x280]
    r9 = v3011;

    // 0x14087c730: add rdx, r9
    rdx = t359;

    // 0x14087c733: add rdx, rcx
    rdx = t360;

    // 0x14087c736: add r10, rcx
    r10 = t361;

    // 0x14087c739: mov rdi, r13
    rdi = v13966;

    // 0x14087c73c: imul rdx, r13
    rdx = v14354;

    // 0x14087c740: add rsi, rdx
    rsi = t362;

    // 0x14087c743: sub r10, rdx
    r10 = t363;

    // 0x14087c746: mov r13, qword ptr [rbp - 0x78]
    r13 = v13838;

    // 0x14087c74a: mov rdx, r13
    rdx = v14392;

    // 0x14087c74d: mov rcx, r14
    rcx = v14046;

    // 0x14087c750: or rdx, r14
    rdx = v14046;

    // 0x14087c753: mov rax, rdx
    rax = v14398;

    // 0x14087c756: mov r11, rdx
    r11 = v14398;

    // 0x14087c759: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13193;

    // 0x14087c75d: or rax, rdx
    rax = v14409;

    // 0x14087c76b: add r10, rsi
    r10 = v14376;

    // 0x14087c775: mov r10, qword ptr [rbp - 0x150]
    r10 = v12011;

    // 0x14087c77c: or r10, qword ptr [rbp - 0xc8]
    r10 = t364;

    // 0x14087c783: mov rax, qword ptr [rbp - 8]
    rax = v12274;

    // 0x14087c787: or rax, r10
    rax = t365;

    // 0x14087c78a: mov r14, rdi
    r14 = v14370;

    // 0x14087c790: mov rbx, r14
    rbx = v14472;

    // 0x14087c793: or rbx, rcx
    rbx = v14479;

    // 0x14087c796: mov rsi, rdx
    rsi = v14409;

    // 0x14087c799: or rsi, r12
    rsi = v13887;

    // 0x14087c79c: or rax, rsi
    rax = v14463;

    // 0x14087c7a3: mov rcx, rax
    rcx = v14497;

    // 0x14087c7a6: or rcx, rbx
    rcx = t366;

    // 0x14087c7a9: or rcx, r13
    rcx = v14517;

    // 0x14087c7b6: imul rax, rcx
    rax = t367;

    // 0x14087c7c4: add rdx, rax
    rdx = t368;

    // 0x14087c7c7: imul rdx, qword ptr [rbp - 0xe0]
    rdx = t369;

    // 0x14087c7e0: imul rdi, r8
    rdi = v14562;

    // 0x14087c7ee: mov rax, r8
    rax = v14189;

    // 0x14087c7f1: mul rdx
    rax = v14568;

    // 0x14087c7f4: or rdx, rdi
    rdx = v14564;

    // 0x14087c811: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8386;

    // 0x14087c81c: mov r8d, dword ptr [rbp - 0x24]
    r8 = t370;

    // 0x14087c824: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v2998;

    // 0x14087c82f: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v2985;

    // 0x14087c841: add rdx, r8
    rdx = v14623;

    // 0x14087c844: add rdx, rdi
    rdx = v14617;

    // 0x14087c84e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12343;

    // 0x14087c852: or rbx, rdi
    rbx = t371;

    // 0x14087c855: or rbx, rsi
    rbx = v14672;

    // 0x14087c862: imul rax, r9
    rax = t372;

    // 0x14087c866: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3645;

    // 0x14087c86d: lea rdx, [rsi + r9]
    rdx = t373;

    // 0x14087c871: add rax, rsi
    rax = t374;

    // 0x14087c874: imul rdx, rbx
    rdx = t375;

    // 0x14087c878: sub rax, rdx
    rax = t376;

    // 0x14087c87b: add rdx, qword ptr [rbp - 0x108]
    rdx = t377;

    // 0x14087c886: add rdx, rax
    rdx = v14716;

    // 0x14087c890: mov rax, qword ptr [rbp - 0x2b8]
    rax = v3037;

    // 0x14087c897: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12068;

    // 0x14087c89b: sub rax, rdx
    rax = v14747;

    // 0x14087c89e: or rbx, r13
    rbx = v14679;

    // 0x14087c8a1: imul rbx, rax
    rbx = t378;

    // 0x14087c8a5: add rbx, rdx
    rbx = v14766;

    // 0x14087c8ac: mov rax, qword ptr [rbp - 0xc0]
    rax = v2818;

    // 0x14087c8c5: mov r15, r11
    r15 = v14407;

    // 0x14087c8cf: add rdx, rax
    rdx = v14789;

    // 0x14087c8d9: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v3241;

    // 0x14087c8e0: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3556;

    // 0x14087c8ea: mov r8, qword ptr [rbp - 0x298]
    r8 = v3050;

    // 0x14087c8f1: add rbx, r8
    rbx = v14837;

    // 0x14087c902: imul r12, rdi
    r12 = t379;

    // 0x14087c906: sub r9, r12
    r9 = t380;

    // 0x14087c909: mov rdx, r9
    rdx = v14863;

    // 0x14087c90c: sub rdx, rax
    rdx = t381;

    // 0x14087c90f: add rbx, r9
    rbx = t382;

    // 0x14087c912: add r9, qword ptr [rbp - 0x2a0]
    r9 = t383;

    // 0x14087c943: add rdi, rdx
    rdi = v14873;

    // 0x14087c946: add rax, rdx
    rax = v14873;

    // 0x14087c949: add rsi, rdx
    rsi = v14873;

    // 0x14087c94c: sub rdi, r11
    rdi = t384;

    // 0x14087c94f: sub rax, r11
    rax = t385;

    // 0x14087c952: sub r9, r11
    r9 = t386;

    // 0x14087c955: sub rsi, r11
    rsi = t387;

    // 0x14087c958: mov r8, r12
    r8 = v14859;

    // 0x14087c95b: add r8, qword ptr [rbp - 0x2c0]
    r8 = t388;

    // 0x14087c962: mov r12, qword ptr [rbp - 0x80]
    r12 = v13893;

    // 0x14087c966: imul rdi, r12
    rdi = v14939;

    // 0x14087c96a: sub rbx, rdi
    rbx = t389;

    // 0x14087c96d: sub rax, rdi
    rax = t390;

    // 0x14087c970: sub r9, rdi
    r9 = t391;

    // 0x14087c973: sub rsi, rdi
    rsi = t392;

    // 0x14087c976: add r8, rdi
    r8 = t393;

    // 0x14087c979: mov rdi, rbx
    rdi = v14987;

    // 0x14087c97c: mov rbx, qword ptr [rbp - 0x38]
    rbx = v13097;

    // 0x14087c980: imul rdi, rbx
    rdi = v15027;

    // 0x14087c984: sub rax, rdi
    rax = t394;

    // 0x14087c987: mov rdx, r9
    rdx = v15003;

    // 0x14087c98a: sub rdx, rdi
    rdx = t395;

    // 0x14087c98d: sub rsi, rdi
    rsi = t396;

    // 0x14087c990: add r8, rdi
    r8 = t397;

    // 0x14087c993: mov r9, qword ptr [rbp - 0x18]
    r9 = v13193;

    // 0x14087c99b: sub rdx, rax
    rdx = v15045;

    // 0x14087c99e: sub rsi, rax
    rsi = v15053;

    // 0x14087c9a1: add r8, rax
    r8 = v15061;

    // 0x14087c9a9: sub rsi, rdx
    rsi = v15083;

    // 0x14087c9ac: add r8, rdx
    r8 = v15091;

    // 0x14087c9b3: add r8, rsi
    r8 = v15111;

    // 0x14087c9bd: mov r8, qword ptr [rbp - 8]
    r8 = v14497;

    // 0x14087c9c1: or r8, r14
    r8 = t398;

    // 0x14087c9d2: mov rdi, qword ptr [rbp - 0x2c8]
    rdi = v3063;

    // 0x14087c9d9: imul rdx, rdi
    rdx = t399;

    // 0x14087c9dd: imul r8, rdi
    r8 = t400;

    // 0x14087c9eb: imul rsi, r8
    rsi = t401;

    // 0x14087c9ef: add rsi, rdx
    rsi = t402;

    // 0x14087c9fc: imul rdx, rdi
    rdx = t403;

    // 0x14087ca00: imul r8, rax
    r8 = t404;

    // 0x14087ca04: add r8, rdx
    r8 = t405;

    // 0x14087ca0b: add r8, rsi
    r8 = v15171;

    // 0x14087ca1c: imul rax, rcx
    rax = t406;

    // 0x14087ca2a: add rcx, rax
    rcx = t407;

    // 0x14087ca3c: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v3089;

    // 0x14087ca43: mov rax, rcx
    rax = v15251;

    // 0x14087ca67: add r14, rcx
    r14 = v15251;

    // 0x14087ca78: add rax, r11
    rax = v15267;

    // 0x14087ca7f: add r14, rax
    r14 = v15293;

    // 0x14087ca82: sub r11, rax
    r11 = v15267;

    // 0x14087ca85: mov rax, r11
    rax = v15305;

    // 0x14087ca8c: add r14, rax
    r14 = v15315;

    // 0x14087ca8f: sub r11, rax
    r11 = v15305;

    // 0x14087caa0: add rax, r11
    rax = v15327;

    // 0x14087caa7: add r14, rax
    r14 = v15349;

    // 0x14087caaa: add rax, rcx
    rax = v15251;

    // 0x14087caad: sub r11, rax
    r11 = v15327;

    // 0x14087cab5: mov rdx, qword ptr [rbp - 0x288]
    rdx = v5031;

    // 0x14087cac2: mov rsi, rdx
    rsi = v15379;

    // 0x14087cacc: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4818;

    // 0x14087cafc: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4798;

    // 0x14087cb1f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11437;

    // 0x14087cb26: mov r8d, dword ptr [rbp - 0xf0]
    r8 = t270;

    // 0x14087cb31: mov r13, qword ptr [rbp - 0x270]
    r13 = v7949;

    // 0x14087cb38: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7972;

    // 0x14087cb8e: mov r13, qword ptr [rbp - 0xe8]
    r13 = v11919;

    // 0x14087cba5: mov r13, qword ptr [rbp - 0x60]
    r13 = v7972;

    // 0x14087cbbb: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v15475;

    // 0x14087cc04: or r9, rax
    r9 = v15829;

    // 0x14087cc23: add rcx, r11
    rcx = v15862;

    // 0x14087cc26: add rax, r11
    rax = v15868;

    // 0x14087cc29: mov r9, qword ptr [rbp - 0x40]
    r9 = v13415;

    // 0x14087cc31: add r14, rcx
    r14 = v15890;

    // 0x14087cc34: sub rax, rcx
    rax = v15880;

    // 0x14087cc37: mov r11, qword ptr [rbp - 0x78]
    r11 = v13838;

    // 0x14087cc3f: add rax, r14
    rax = v15894;

    // 0x14087cc42: mov rsi, qword ptr [rbp - 0x170]
    rsi = v12594;

    // 0x14087cc50: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2824;

    // 0x14087cc67: mov r12, qword ptr [rbp - 0x290]
    r12 = v2673;

    // 0x14087cc6e: mov r10, qword ptr [rbp - 0x148]
    r10 = v13860;

    // 0x14087cc79: mov r8, qword ptr [rbp - 0x180]
    r8 = v14116;

    // 0x14087cc85: mov r8, qword ptr [rbp - 0x70]
    r8 = v14274;

    // 0x14087cc8e: mov r8, qword ptr [rbp - 0x48]
    r8 = v14250;

    // 0x14087cc97: mov r8, qword ptr [rbp - 0x190]
    r8 = v14433;

    // 0x14087cca3: mov r8, qword ptr [rbp - 0xe0]
    r8 = v14547;

    // 0x14087ccaf: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v14651;

    // 0x14087ccbb: mov r8, qword ptr [rbp - 0x58]
    r8 = v14627;

    // 0x14087ccc4: mov r8, qword ptr [rbp - 0x108]
    r8 = v14728;

    // 0x14087ccd3: mov r8, qword ptr [rbp - 0x100]
    r8 = v14814;

    // 0x14087cce2: mov r8, qword ptr [rbp - 0x30]
    r8 = v14770;

    // 0x14087ccee: mov r8, qword ptr [rbp - 0xc0]
    r8 = v15123;

    // 0x14087ccfd: mov r8, qword ptr [rbp - 8]
    r8 = v15201;

    // 0x14087cd09: mov r8, qword ptr [rbp - 0x110]
    r8 = v15236;

    // 0x14087cd2a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v13097;

    // 0x14087cd2e: or rax, rbx
    rax = v16168;

    // 0x14087cd31: or rax, qword ptr [rbp - 0x198]
    rax = v16170;

    // 0x14087cd42: imul rdx, qword ptr [rbp - 0x1f0]
    rdx = t408;

    // 0x14087cd4a: imul rdx, rax
    rdx = v16186;

    // 0x14087cd4e: mov rcx, rdi
    rcx = v15933;

    // 0x14087cd57: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3115;

    // 0x14087cd5e: mov rax, rsi
    rax = v16211;

    // 0x14087cd61: shr rax, cl
    rax = t409;

    // 0x14087cd64: add rdx, qword ptr [rbp - 0x158]
    rdx = t410;

    // 0x14087cd7d: imul rcx, rax
    rcx = t411;

    // 0x14087cd8b: imul rdx, rax
    rdx = t412;

    // 0x14087cd8f: sub rcx, rsi
    rcx = t413;

    // 0x14087cd96: mov r8, r9
    r8 = v15888;

    // 0x14087cd99: sub rdx, rsi
    rdx = t414;

    // 0x14087cd9c: sub rdx, rcx
    rdx = v16267;

    // 0x14087cda3: add rdx, rcx
    rdx = v16261;

    // 0x14087cda6: add rdx, rsi
    rdx = v16211;

    // 0x14087cdb1: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v2972;

    // 0x14087cdb8: mov rdi, qword ptr [rbp - 0x2e0]
    rdi = v3705;

    // 0x14087cdbf: add rsi, rdi
    rsi = t415;

    // 0x14087cdc2: imul rsi, qword ptr [rbp - 0x80]
    rsi = v16318;

    // 0x14087cdd1: mov rdx, qword ptr [rbp - 0x2f8]
    rdx = v3128;

    // 0x14087cdd8: imul rax, rdx
    rax = t416;

    // 0x14087cddc: add rax, rdi
    rax = t417;

    // 0x14087cde9: imul rcx, rdx
    rcx = t418;

    // 0x14087cded: add rdx, rdi
    rdx = t419;

    // 0x14087cdf0: add rcx, rdi
    rcx = t420;

    // 0x14087cdf3: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v3724;

    // 0x14087cdfa: sub rdi, rsi
    rdi = t421;

    // 0x14087cdfd: sub rax, rsi
    rax = t422;

    // 0x14087ce00: sub rdx, rsi
    rdx = t423;

    // 0x14087ce03: sub rcx, rsi
    rcx = t424;

    // 0x14087ce06: add rsi, qword ptr [rbp - 0x2f0]
    rsi = t425;

    // 0x14087ce0d: imul rdi, rbx
    rdi = v16370;

    // 0x14087ce11: sub rax, rdi
    rax = t426;

    // 0x14087ce14: sub rdx, rdi
    rdx = t427;

    // 0x14087ce17: sub rcx, rdi
    rcx = t428;

    // 0x14087ce1a: add rsi, rdi
    rsi = t429;

    // 0x14087ce1d: mov r9, qword ptr [rbp - 0x18]
    r9 = v13193;

    // 0x14087ce25: sub rdx, rax
    rdx = v16422;

    // 0x14087ce28: sub rcx, rax
    rcx = v16430;

    // 0x14087ce2b: add rsi, rax
    rsi = v16438;

    // 0x14087ce2e: mov rdi, r8
    rdi = v16265;

    // 0x14087ce35: sub rcx, rdx
    rcx = v16460;

    // 0x14087ce38: add rsi, rdx
    rsi = v16468;

    // 0x14087ce45: add rax, rsi
    rax = t430;

    // 0x14087ce4c: add rax, rcx
    rax = v16500;

    // 0x14087ce57: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11960;

    // 0x14087ce5e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12747;

    // 0x14087ce62: sub rdx, rcx
    rdx = t431;

    // 0x14087ce6f: add rax, rdx
    rax = t432;

    // 0x14087ce72: mov r8, qword ptr [rbp - 0xd8]
    r8 = v12676;

    // 0x14087ce7d: add rax, rcx
    rax = v16531;

    // 0x14087ce80: mov rdx, qword ptr [rbp - 0x168]
    rdx = v13222;

    // 0x14087ce87: sub rdx, rax
    rdx = t433;

    // 0x14087ce94: add rcx, rdx
    rcx = t434;

    // 0x14087ce9b: add rcx, rax
    rcx = v16559;

    // 0x14087cea8: sub rax, rcx
    rax = t435;

    // 0x14087ceaf: add rax, rcx
    rax = v16591;

    // 0x14087ceb2: mov rdx, qword ptr [rbp - 0x160]
    rdx = v13748;

    // 0x14087ceb9: sub rdx, rax
    rdx = t436;

    // 0x14087cec6: add rcx, rdx
    rcx = t437;

    // 0x14087cecd: add rax, qword ptr [rbp - 0x200]
    rax = t438;

    // 0x14087cede: add rdx, rax
    rdx = t439;

    // 0x14087cee1: add rdx, rcx
    rdx = v16655;

    // 0x14087cef6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12343;

    // 0x14087cefa: imul rax, rcx
    rax = t440;

    // 0x14087cf08: imul rsi, rcx
    rsi = t441;

    // 0x14087cf16: add rcx, rsi
    rcx = t442;

    // 0x14087cf19: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v16698;

    // 0x14087cf21: sub rsi, rcx
    rsi = t443;

    // 0x14087cf2e: lea rdi, [rsi + rdx]
    rdi = t444;

    // 0x14087cf36: sub rsi, rdi
    rsi = v16710;

    // 0x14087cf43: add r8, rsi
    r8 = t445;

    // 0x14087cf46: imul r8, rbx
    r8 = v16736;

    // 0x14087cf4a: sub rsi, r8
    rsi = t446;

    // 0x14087cf4d: add rdx, rsi
    rdx = t447;

    // 0x14087cf54: sub rsi, rdx
    rsi = v16748;

    // 0x14087cf61: add r9, rsi
    r9 = t448;

    // 0x14087cf6c: add rax, qword ptr [rbp - 0x1e8]
    rax = t449;

    // 0x14087cf73: add rax, rcx
    rax = t450;

    // 0x14087cf76: add rax, rdi
    rax = v16798;

    // 0x14087cf79: add rax, r8
    rax = t451;

    // 0x14087cf7c: add rax, rdx
    rax = v16814;

    // 0x14087cf7f: add rax, r9
    rax = v16822;

    // 0x14087cf8c: add rcx, rax
    rcx = t452;

    // 0x14087cf8f: add rcx, r10
    rcx = t453;

    // 0x14087cf99: pop rbp
    rbp = v2057;

    // 0x1403f50e3: mov rsp, r12
    rsp = v15955;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15970;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16009;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v16022;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16061;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16087;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16100;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16113;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v16126;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15916;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16222;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16295;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16512;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v16888;

    // 0x140043b5b: mov rdi, rdx
    rdi = v16938;

    // 0x140043b5e: mov rbx, rcx
    rbx = v16882;

    // 0x140043b6b: mov rdx, rcx
    rdx = v16882;

    // 0x140043b6e: imul rdx, rax
    rdx = t454;

    // 0x140043b72: mov r15, rdx
    r15 = v17157;

    // 0x140043b75: shr r15, 0x20
    r15 = t455;

    // 0x140043b79: mov rcx, rdx
    rcx = v17157;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t456;

    // 0x140043b80: shr r15, cl
    r15 = t457;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t458;

    // 0x140043b90: imul r15, rax
    r15 = t459;

    // 0x140043b94: xor r15, rbx
    r15 = t460;

    // 0x140043ba1: imul rax, r15
    rax = t461;

    // 0x140043baf: xor r8, rax
    r8 = t462;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v17228;

    // 0x14027c200: mov rax, rcx
    rax = v17230;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t463;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t464;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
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
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404608c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b7a7cb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b7a7dc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14087a6b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14087a6c2: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v2792;

    // 0x14087a6cd: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x54;
    *(uint8_t*)0x7fff001fec36 = 0x1d;
    *(uint8_t*)0x7fff001fec35 = 0x8f;
    *(uint8_t*)0x7fff001fec34 = 0x8b;
    *(uint8_t*)0x7fff001fec33 = 0xa3;
    *(uint8_t*)0x7fff001fec32 = 0x50;
    *(uint8_t*)0x7fff001fec31 = 0x12;
    *(uint64_t*)0x7fff001fec30 = v2805;

    // 0x14087a70d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x36219cc4402314fd;

    // 0x14087a710: setb byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x14087a721: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x36219cc4402314fe;

    // 0x14087a75c: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v2912;

    // 0x14087a768: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v2933;

    // 0x14087a774: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t549;
    *(uint8_t*)0x7fff001feca6 = t550;
    *(uint8_t*)0x7fff001feca5 = t551;
    *(uint8_t*)0x7fff001feca4 = t552;
    *(uint8_t*)0x7fff001feca3 = t553;
    *(uint8_t*)0x7fff001feca2 = t554;
    *(uint8_t*)0x7fff001feca1 = t555;
    *(uint64_t*)0x7fff001feca0 = v2946;

    // 0x14087a780: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v2959;

    // 0x14087a78c: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t556;
    *(uint8_t*)0x7fff001fec56 = t557;
    *(uint8_t*)0x7fff001fec55 = t558;
    *(uint8_t*)0x7fff001fec54 = t559;
    *(uint8_t*)0x7fff001fec53 = t560;
    *(uint8_t*)0x7fff001fec52 = t561;
    *(uint8_t*)0x7fff001fec51 = t562;
    *(uint64_t*)0x7fff001fec50 = v2972;

    // 0x14087a798: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v2985;

    // 0x14087a7a4: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v2998;

    // 0x14087a7b3: mov qword ptr [rbp - 0x280], r15
    *(uint8_t*)0x7fff001febb7 = t563;
    *(uint8_t*)0x7fff001febb6 = t564;
    *(uint8_t*)0x7fff001febb5 = t565;
    *(uint8_t*)0x7fff001febb4 = t566;
    *(uint8_t*)0x7fff001febb3 = t567;
    *(uint8_t*)0x7fff001febb2 = t568;
    *(uint8_t*)0x7fff001febb1 = t569;
    *(uint64_t*)0x7fff001febb0 = v3011;

    // 0x14087a7c2: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x1;
    *(uint8_t*)0x7fff001fec4b = 0x40;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x3d;
    *(uint64_t*)0x7fff001fec48 = v3024;

    // 0x14087a7d1: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = t570;
    *(uint8_t*)0x7fff001feb7e = t571;
    *(uint8_t*)0x7fff001feb7d = t572;
    *(uint8_t*)0x7fff001feb7c = t573;
    *(uint8_t*)0x7fff001feb7b = t574;
    *(uint8_t*)0x7fff001feb7a = t575;
    *(uint8_t*)0x7fff001feb79 = t576;
    *(uint64_t*)0x7fff001feb78 = v3037;

    // 0x14087a7e0: mov qword ptr [rbp - 0x298], rbx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v3050;

    // 0x14087a7ef: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = t577;
    *(uint8_t*)0x7fff001feb6e = t578;
    *(uint8_t*)0x7fff001feb6d = t579;
    *(uint8_t*)0x7fff001feb6c = t580;
    *(uint8_t*)0x7fff001feb6b = t581;
    *(uint8_t*)0x7fff001feb6a = t582;
    *(uint8_t*)0x7fff001feb69 = t583;
    *(uint64_t*)0x7fff001feb68 = v3063;

    // 0x14087a7fe: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v3076;

    // 0x14087a80d: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v3089;

    // 0x14087a81c: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t584;
    *(uint8_t*)0x7fff001fec46 = t585;
    *(uint8_t*)0x7fff001fec45 = t586;
    *(uint8_t*)0x7fff001fec44 = t587;
    *(uint8_t*)0x7fff001fec43 = t588;
    *(uint8_t*)0x7fff001fec42 = t589;
    *(uint8_t*)0x7fff001fec41 = t590;
    *(uint64_t*)0x7fff001fec40 = v3102;

    // 0x14087a82b: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t591;
    *(uint8_t*)0x7fff001fec3e = t592;
    *(uint8_t*)0x7fff001fec3d = t593;
    *(uint8_t*)0x7fff001fec3c = t594;
    *(uint8_t*)0x7fff001fec3b = t595;
    *(uint8_t*)0x7fff001fec3a = t596;
    *(uint8_t*)0x7fff001fec39 = t597;
    *(uint64_t*)0x7fff001fec38 = v3115;

    // 0x14087a83a: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = t598;
    *(uint8_t*)0x7fff001feb3e = t599;
    *(uint8_t*)0x7fff001feb3d = t600;
    *(uint8_t*)0x7fff001feb3c = t601;
    *(uint8_t*)0x7fff001feb3b = t602;
    *(uint8_t*)0x7fff001feb3a = t603;
    *(uint8_t*)0x7fff001feb39 = t604;
    *(uint64_t*)0x7fff001feb38 = v3128;

    // 0x14087a8ae: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x22;
    *(uint8_t*)0x7fff001feb8e = 0x46;
    *(uint8_t*)0x7fff001feb8d = 0xf4;
    *(uint8_t*)0x7fff001feb8c = 0xc8;
    *(uint8_t*)0x7fff001feb8b = 0x5c;
    *(uint8_t*)0x7fff001feb8a = 0x89;
    *(uint8_t*)0x7fff001feb89 = 0xde;
    *(uint64_t*)0x7fff001feb88 = v3241;

    // 0x14087a8d6: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x95;
    *(uint8_t*)0x7fff001feb76 = 0x70;
    *(uint8_t*)0x7fff001feb75 = 0x14;
    *(uint8_t*)0x7fff001feb74 = 0x85;
    *(uint8_t*)0x7fff001feb73 = 0x96;
    *(uint8_t*)0x7fff001feb72 = 0x60;
    *(uint8_t*)0x7fff001feb71 = 0x93;
    *(uint64_t*)0x7fff001feb70 = v3295;

    // 0x14087a989: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2818;

    // 0x14087a996: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3556;

    // 0x14087a9a3: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3575;

    // 0x14087a9d7: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v3645;

    // 0x14087a9e1: mov qword ptr [rbp - 0x278], r10
    *(uint8_t*)0x7fff001febbf = t605;
    *(uint8_t*)0x7fff001febbe = t606;
    *(uint8_t*)0x7fff001febbd = t607;
    *(uint8_t*)0x7fff001febbc = t608;
    *(uint8_t*)0x7fff001febbb = t609;
    *(uint8_t*)0x7fff001febba = t610;
    *(uint8_t*)0x7fff001febb9 = t611;
    *(uint64_t*)0x7fff001febb8 = v3664;

    // 0x14087a9f5: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0xff;
    *(uint8_t*)0x7fff001feb46 = 0xe0;
    *(uint8_t*)0x7fff001feb45 = 0xb2;
    *(uint8_t*)0x7fff001feb44 = 0x89;
    *(uint8_t*)0x7fff001feb43 = 0x5;
    *(uint8_t*)0x7fff001feb42 = 0xd1;
    *(uint8_t*)0x7fff001feb41 = 0x18;
    *(uint64_t*)0x7fff001feb40 = v3685;

    // 0x14087aa09: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x51;
    *(uint8_t*)0x7fff001feb56 = 0x90;
    *(uint8_t*)0x7fff001feb55 = 0x73;
    *(uint8_t*)0x7fff001feb54 = 0x77;
    *(uint8_t*)0x7fff001feb53 = 0x99;
    *(uint8_t*)0x7fff001feb52 = 0x40;
    *(uint8_t*)0x7fff001feb51 = 0xe4;
    *(uint64_t*)0x7fff001feb50 = v3705;

    // 0x14087aa13: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = t612;
    *(uint8_t*)0x7fff001feb4e = t613;
    *(uint8_t*)0x7fff001feb4d = t614;
    *(uint8_t*)0x7fff001feb4c = t615;
    *(uint8_t*)0x7fff001feb4b = t616;
    *(uint8_t*)0x7fff001feb4a = t617;
    *(uint8_t*)0x7fff001feb49 = t618;
    *(uint64_t*)0x7fff001feb48 = v3724;

    // 0x14087aa27: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd61580b7c908629e;

    // 0x14087aa58: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t619;
    *(uint8_t*)0x7fff001fee2e = t620;
    *(uint8_t*)0x7fff001fee2d = t621;
    *(uint8_t*)0x7fff001fee2c = t622;
    *(uint8_t*)0x7fff001fee2b = t623;
    *(uint8_t*)0x7fff001fee2a = t624;
    *(uint8_t*)0x7fff001fee29 = t625;
    *(uint64_t*)0x7fff001fee28 = v3793;

    // 0x14087aa79: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t626;
    *(uint8_t*)0x7fff001fedd6 = t627;
    *(uint8_t*)0x7fff001fedd5 = t628;
    *(uint8_t*)0x7fff001fedd4 = t629;
    *(uint8_t*)0x7fff001fedd3 = t630;
    *(uint8_t*)0x7fff001fedd2 = t631;
    *(uint8_t*)0x7fff001fedd1 = t632;
    *(uint64_t*)0x7fff001fedd0 = v3831;

    // 0x14087aa9a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t633;
    *(uint8_t*)0x7fff001fee16 = t634;
    *(uint8_t*)0x7fff001fee15 = t635;
    *(uint8_t*)0x7fff001fee14 = t636;
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint64_t*)0x7fff001fee10 = v3869;

    // 0x14087aac2: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3917;

    // 0x14087ab04: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v2866;

    // 0x14087ab2a: mov qword ptr [rbp - 0x2a0], rbx
    *(uint8_t*)0x7fff001feb97 = 0xff;
    *(uint8_t*)0x7fff001feb96 = 0xff;
    *(uint8_t*)0x7fff001feb95 = 0x80;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0xff;
    *(uint8_t*)0x7fff001feb92 = 0xe0;
    *(uint8_t*)0x7fff001feb91 = 0x10;
    *(uint64_t*)0x7fff001feb90 = v4007;

    // 0x14087ab44: mov qword ptr [rbp - 0x160], r15
    *(uint64_t*)0x7fff001fecd0 = v4062;

    // 0x14087ab94: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4139;

    // 0x14087aba0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4156;

    // 0x14087abac: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4173;

    // 0x14087abb4: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4188;

    // 0x14087abbf: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4203;

    // 0x14087abcd: mov qword ptr [rbp - 0x150], rbx
    *(uint64_t*)0x7fff001fece0 = v4224;

    // 0x14087abe5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x696d443c15de0e1;

    // 0x14087abe8: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14087abf8: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x696d443c15de0e2;

    // 0x14087abfe: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4280;

    // 0x14087ac0c: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14087ac1d: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x8d;
    *(uint8_t*)0x7fff001fed1e = 0x93;
    *(uint8_t*)0x7fff001fed1d = 0x5a;
    *(uint8_t*)0x7fff001fed1c = 0xbb;
    *(uint8_t*)0x7fff001fed1b = 0x5c;
    *(uint8_t*)0x7fff001fed1a = 0xf7;
    *(uint8_t*)0x7fff001fed19 = 0x2e;
    *(uint64_t*)0x7fff001fed18 = v2824;

    // 0x14087ac51: mov qword ptr [rbp - 0x178], r15
    *(uint64_t*)0x7fff001fecb8 = v4408;

    // 0x14087ac64: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14087ac7d: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14087ac85: cmp edx, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x14087aca7: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087acd2: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v4595;

    // 0x14087acd9: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3760;

    // 0x14087acea: mov dword ptr [rbp - 0x168], eax
    *(uint32_t*)0x7fff001fecc8 = 0xd47f8804;

    // 0x14087acf9: cmp r10d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087ad06: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4497;

    // 0x14087ad14: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087ad22: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4534;

    // 0x14087ad44: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4775;

    // 0x14087ad5c: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v4798;

    // 0x14087ad71: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x14087ad79: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4820;

    // 0x14087ad85: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4854;

    // 0x14087ad92: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4876;

    // 0x14087ad9c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4818;

    // 0x14087adcd: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v4971;

    // 0x14087addd: mov dword ptr [rbp - 0x1cc], eax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x14087ae0b: mov qword ptr [rbp - 0x288], r9
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v5031;

    // 0x14087ae17: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087ae1f: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087ae3b: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x2;
    *(uint8_t*)0x7fff001fecf1 = 0x6b;
    *(uint64_t*)0x7fff001fecf0 = v5150;

    // 0x14087ae45: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087ae4c: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x26b0a;

    // 0x14087ae5e: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5211;

    // 0x14087ae73: cmp r8d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087ae88: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087af02: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v5415;

    // 0x14087af1f: mov qword ptr [rbp - 0x258], r10
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5463;

    // 0x14087af3c: mov dword ptr [rbp - 0x1d0], esi
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x14087af4b: mov qword ptr [rbp - 0x290], r12
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x7f;
    *(uint8_t*)0x7fff001feba4 = 0xff;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x1f;
    *(uint8_t*)0x7fff001feba1 = 0xee;
    *(uint64_t*)0x7fff001feba0 = v2673;

    // 0x14087af74: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5339;

    // 0x14087af81: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5608;

    // 0x14087af88: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087afbc: cmp dword ptr [rbp - 8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087afc2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087afc9: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14087afd7: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v5762;

    // 0x14087afe8: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x14087b000: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x7;
    *(uint8_t*)0x7fff001fec01 = 0x32;
    *(uint64_t*)0x7fff001fec00 = v5837;

    // 0x14087b009: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b014: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b022: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x73237;

    // 0x14087b031: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v5939;

    // 0x14087b046: cmp r8d, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b05d: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b0b7: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v6112;

    // 0x14087b0c9: mov dword ptr [rbp - 0x1b8], r9d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x14087b0fd: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v6100;

    // 0x14087b113: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6236;

    // 0x14087b121: mov dword ptr [rbp - 0x1c0], r12d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14087b12e: mov dword ptr [rbp - 0x1c8], ebx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x14087b137: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b13e: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b160: mov qword ptr [rbp - 0x260], r14
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0xc;
    *(uint8_t*)0x7fff001febd1 = 0x59;
    *(uint64_t*)0x7fff001febd0 = v6353;

    // 0x14087b167: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b16e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b17c: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v6411;

    // 0x14087b191: cmp edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x18;

    // 0x14087b1a9: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b1f4: imul r14d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x14087b219: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6609;

    // 0x14087b223: shr eax, 0x14
    *(bytes<0>*)<sym> = t641;

    // 0x14087b229: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t642;
    *(uint8_t*)0x7fff001fee16 = t643;
    *(uint8_t*)0x7fff001fee15 = t644;
    *(uint8_t*)0x7fff001fee14 = t645;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v6632;

    // 0x14087b233: mov dword ptr [rbp - 0x1bc], ebx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x14087b23c: shr eax, 0x13
    *(bytes<0>*)<sym> = t649;

    // 0x14087b23f: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = t650;
    *(uint8_t*)0x7fff001fec6e = t651;
    *(uint8_t*)0x7fff001fec6d = t652;
    *(uint8_t*)0x7fff001fec6c = t653;
    *(uint32_t*)0x7fff001fec6c = v6670;

    // 0x14087b251: mov qword ptr [rbp - 0x268], r9
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v6702;

    // 0x14087b260: and esi, edi
    *(bytes<0>*)<sym> = t654;

    // 0x14087b262: mov dword ptr [rbp - 0x1b4], esi
    *(uint8_t*)0x7fff001fec7f = t655;
    *(uint8_t*)0x7fff001fec7e = t656;
    *(uint8_t*)0x7fff001fec7d = t657;
    *(uint8_t*)0x7fff001fec7c = t658;
    *(uint32_t*)0x7fff001fec7c = v6721;

    // 0x14087b268: and edx, edi
    *(bytes<0>*)<sym> = t654;

    // 0x14087b26c: and ebx, edi
    *(bytes<0>*)<sym> = t654;

    // 0x14087b277: and r9d, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x14087b27a: add r9d, r9d
    *(bytes<0>*)<sym> = t660;

    // 0x14087b27d: lea r11d, [rcx + r10]
    *(bytes<0>*)<sym> = t661;

    // 0x14087b281: and r11d, edi
    *(bytes<0>*)<sym> = t662;

    // 0x14087b284: neg r9d
    *(bytes<0>*)<sym> = t663;

    // 0x14087b287: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b28d: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b293: add ecx, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x14087b296: add ecx, 0x3e017
    *(bytes<0>*)<sym> = t665;

    // 0x14087b29f: and eax, 0x251
    *(bytes<0>*)<sym> = t666;

    // 0x14087b2a4: and ecx, edi
    *(bytes<0>*)<sym> = t667;

    // 0x14087b2a6: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t668;
    *(uint8_t*)0x7fff001febee = t669;
    *(uint8_t*)0x7fff001febed = t670;
    *(uint8_t*)0x7fff001febec = t671;
    *(uint8_t*)0x7fff001febeb = t672;
    *(uint8_t*)0x7fff001febea = t673;
    *(uint8_t*)0x7fff001febe9 = t674;
    *(uint64_t*)0x7fff001febe8 = v6856;

    // 0x14087b2af: cmp ecx, r11d
    *(bytes<0>*)<sym> = t675;

    // 0x14087b2b5: cmp r11d, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x14087b2b8: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t677;

    // 0x14087b2c0: sub r9d, eax
    *(bytes<0>*)<sym> = t678;

    // 0x14087b318: shl r9d, 0x14
    *(bytes<0>*)<sym> = t679;

    // 0x14087b31c: mov qword ptr [rbp - 0x240], r9
    *(uint8_t*)0x7fff001febf7 = t680;
    *(uint8_t*)0x7fff001febf6 = t681;
    *(uint8_t*)0x7fff001febf5 = t682;
    *(uint8_t*)0x7fff001febf4 = t683;
    *(uint8_t*)0x7fff001febf3 = t684;
    *(uint8_t*)0x7fff001febf2 = t685;
    *(uint8_t*)0x7fff001febf1 = t686;
    *(uint64_t*)0x7fff001febf0 = v6997;

    // 0x14087b338: cmp edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x14087b34f: cmp ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b3a5: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x7e;
    *(uint8_t*)0x7fff001febfe = 0xdc;
    *(uint8_t*)0x7fff001febfd = 0xc0;
    *(uint8_t*)0x7fff001febfc = 0xd3;
    *(uint8_t*)0x7fff001febfb = 0xba;
    *(uint8_t*)0x7fff001febfa = 0xfd;
    *(uint8_t*)0x7fff001febf9 = 0xb5;
    *(uint64_t*)0x7fff001febf8 = v7177;

    // 0x14087b442: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x40;
    *(uint8_t*)0x7fff001fec0a = 0x4;
    *(uint8_t*)0x7fff001fec09 = 0x3b;
    *(uint64_t*)0x7fff001fec08 = v7350;

    // 0x14087b457: cmp r9d, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b46e: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b49d: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7475;

    // 0x14087b4db: mov dword ptr [rbp - 0x120], r9d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x14087b4ef: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v7594;

    // 0x14087b4fd: mov dword ptr [rbp - 0x1b0], edx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14087b50a: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v7639;

    // 0x14087b51b: mov dword ptr [rbp - 0x1ac], r9d
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x14087b53b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7728;

    // 0x14087b551: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7787;

    // 0x14087b566: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v7838;

    // 0x14087b57d: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = t687;
    *(uint8_t*)0x7fff001fed4a = t688;
    *(uint8_t*)0x7fff001fed49 = t689;
    *(uint32_t*)0x7fff001fed48 = v6569;

    // 0x14087b593: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t690;
    *(uint8_t*)0x7fff001fed8e = t691;
    *(uint8_t*)0x7fff001fed8d = t692;
    *(uint8_t*)0x7fff001fed8c = t693;
    *(uint8_t*)0x7fff001fed8b = t687;
    *(uint8_t*)0x7fff001fed8a = t688;
    *(uint8_t*)0x7fff001fed89 = t689;
    *(uint64_t*)0x7fff001fed88 = v7912;

    // 0x14087b5b9: mov qword ptr [rbp - 0x270], r10
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7949;

    // 0x14087b5e1: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7972;

    // 0x14087b632: shr r14d, 0x1f
    *(bytes<0>*)<sym> = t694;

    // 0x14087b656: mov eax, edx
    *(bytes<0>*)<sym> = t695;

    // 0x14087b65e: lea eax, [rdx + 1]
    *(bytes<0>*)<sym> = t696;

    // 0x14087b66e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8386;

    // 0x14087b6ad: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8450;

    // 0x14087b6ba: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8482;

    // 0x14087b6be: and dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14087b6c7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8514;

    // 0x14087b6cb: and edi, eax
    *(bytes<0>*)<sym> = t654;

    // 0x14087b6cd: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = t697;
    *(uint8_t*)0x7fff001fedca = t698;
    *(uint8_t*)0x7fff001fedc9 = t699;
    *(uint32_t*)0x7fff001fedc8 = v8532;

    // 0x14087b6d0: and dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = t700;
    *(uint8_t*)0x7fff001fed4a = t701;
    *(uint8_t*)0x7fff001fed49 = t702;
    *(uint32_t*)0x7fff001fed48 = t654;

    // 0x14087b6d6: and r13d, eax
    *(bytes<0>*)<sym> = t654;

    // 0x14087b6d9: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t703;
    *(uint8_t*)0x7fff001fed16 = t704;
    *(uint8_t*)0x7fff001fed15 = t705;
    *(uint8_t*)0x7fff001fed14 = t706;
    *(uint8_t*)0x7fff001fed13 = t707;
    *(uint8_t*)0x7fff001fed12 = t708;
    *(uint8_t*)0x7fff001fed11 = t709;
    *(uint64_t*)0x7fff001fed10 = v8560;

    // 0x14087b6e9: and ecx, eax
    *(bytes<0>*)<sym> = t654;

    // 0x14087b6eb: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = t710;
    *(uint8_t*)0x7fff001fed02 = t711;
    *(uint8_t*)0x7fff001fed01 = t712;
    *(uint32_t*)0x7fff001fed00 = v8582;

    // 0x14087b6f6: lea eax, [rdx + 0xf]
    *(bytes<0>*)<sym> = t713;

    // 0x14087b701: cmp dl, 0x1f
    *(bytes<0>*)<sym> = t714;

    // 0x14087b707: cmp dl, al
    *(bytes<0>*)<sym> = t715;

    // 0x14087b711: mov byte ptr [rbp - 0x84], cl
    *(uint8_t*)0x7fff001fedac = t716;
    *(uint8_t*)0x7fff001fedac = t716;

    // 0x14087b721: and eax, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x14087b723: add eax, eax
    *(bytes<0>*)<sym> = t718;

    // 0x14087b72a: add ecx, edi
    *(bytes<0>*)<sym> = t719;

    // 0x14087b72e: sub ecx, eax
    *(bytes<0>*)<sym> = t720;

    // 0x14087b730: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t721;
    *(uint8_t*)0x7fff001fed0e = t722;
    *(uint8_t*)0x7fff001fed0d = t723;
    *(uint8_t*)0x7fff001fed0c = t724;
    *(uint8_t*)0x7fff001fed0b = t725;
    *(uint8_t*)0x7fff001fed0a = t726;
    *(uint8_t*)0x7fff001fed09 = t727;
    *(uint64_t*)0x7fff001fed08 = v8705;

    // 0x14087b743: and edx, esi
    *(bytes<0>*)<sym> = t728;

    // 0x14087b745: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = t729;
    *(uint8_t*)0x7fff001fedaa = t730;
    *(uint8_t*)0x7fff001feda9 = t731;
    *(uint8_t*)0x7fff001feda8 = t732;
    *(uint32_t*)0x7fff001feda8 = v8740;

    // 0x14087b74e: cmp dword ptr [rbp - 0x1cc], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b798: cmp dword ptr [rbp - 0x8c], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b7a8: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b7b1: cmp dword ptr [rbp - 0x1b8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b7c1: mov dword ptr [rbp - 0x8c], r8d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x14087b7cb: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b7f9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t733;
    *(uint8_t*)0x7fff001fee16 = t734;
    *(uint8_t*)0x7fff001fee15 = t735;
    *(uint8_t*)0x7fff001fee14 = t736;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v8985;

    // 0x14087b807: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b80e: mov dword ptr [rbp - 0xc8], r9d
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x14087b824: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b85a: cmp r14d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b869: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b8c4: mov r15d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t654;

    // 0x14087b8cb: cmp dword ptr [rbp - 0x1b4], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b8df: cmp r10d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b91a: cmp r8d, dword ptr [rbp - 0x1d0]
    *(bytes<0>*)<sym> = v8532;

    // 0x14087b930: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b97b: sub r12d, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x14087b984: shr eax, 0x13
    *(bytes<0>*)<sym> = t738;

    // 0x14087b98a: lea eax, [rax + r10*2]
    *(bytes<0>*)<sym> = t739;

    // 0x14087b99c: shr ecx, 0x13
    *(bytes<0>*)<sym> = t740;

    // 0x14087b99f: cmp dword ptr [rbp - 0x68], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087b9a6: sub r12d, eax
    *(bytes<0>*)<sym> = t741;

    // 0x14087b9a9: lea edx, [rcx + r12*2]
    *(bytes<0>*)<sym> = t742;

    // 0x14087b9b4: and ecx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x14087b9c2: and esi, edi
    *(bytes<0>*)<sym> = t744;

    // 0x14087b9ca: cmp ebx, esi
    *(bytes<0>*)<sym> = t745;

    // 0x14087b9d9: cmp ebx, r9d
    *(bytes<0>*)<sym> = t746;

    // 0x14087b9e3: sub esi, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x14087b9e5: shl esi, 0x14
    *(bytes<0>*)<sym> = t748;

    // 0x14087b9e8: add esi, edi
    *(bytes<0>*)<sym> = t749;

    // 0x14087b9ea: add esi, 0xc6900000
    *(bytes<0>*)<sym> = t750;

    // 0x14087b9f6: shr esi, cl
    *(bytes<0>*)<sym> = t751;

    // 0x14087b9ff: lea edi, [rsi + rcx]
    *(bytes<0>*)<sym> = t752;

    // 0x14087ba02: and ecx, esi
    *(bytes<0>*)<sym> = t753;

    // 0x14087ba04: add ecx, ecx
    *(bytes<0>*)<sym> = t754;

    // 0x14087ba08: sub edi, ecx
    *(bytes<0>*)<sym> = t755;

    // 0x14087ba0f: shr esi, 0x13
    *(bytes<0>*)<sym> = t756;

    // 0x14087ba12: and esi, edx
    *(bytes<0>*)<sym> = t757;

    // 0x14087ba19: and r8d, edx
    *(bytes<0>*)<sym> = t758;

    // 0x14087ba1c: and ebx, edx
    *(bytes<0>*)<sym> = t759;

    // 0x14087ba24: and r14d, edi
    *(bytes<0>*)<sym> = t760;

    // 0x14087ba2a: and r10d, edx
    *(bytes<0>*)<sym> = t761;

    // 0x14087ba2d: add r14d, r14d
    *(bytes<0>*)<sym> = t762;

    // 0x14087ba30: add r9d, edi
    *(bytes<0>*)<sym> = t763;

    // 0x14087ba39: and r9d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x14087ba42: neg r14d
    *(bytes<0>*)<sym> = t765;

    // 0x14087ba45: shr ecx, 0x14
    *(bytes<0>*)<sym> = t766;

    // 0x14087ba48: cmp ebx, r10d
    *(bytes<0>*)<sym> = t767;

    // 0x14087ba4f: cmp ebx, r8d
    *(bytes<0>*)<sym> = t768;

    // 0x14087ba52: lea edx, [rdi + r14 + 0xb3e70]
    *(bytes<0>*)<sym> = t769;

    // 0x14087ba5e: sub ecx, esi
    *(bytes<0>*)<sym> = t770;

    // 0x14087ba60: shr r10d, 0x13
    *(bytes<0>*)<sym> = t771;

    // 0x14087ba64: lea esi, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t772;

    // 0x14087ba68: and esi, eax
    *(bytes<0>*)<sym> = t773;

    // 0x14087ba6a: and edx, r13d
    *(bytes<0>*)<sym> = t774;

    // 0x14087ba6d: cmp r9d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x14087ba74: cmp r9d, r11d
    *(bytes<0>*)<sym> = t776;

    // 0x14087ba7b: sub ecx, esi
    *(bytes<0>*)<sym> = t777;

    // 0x14087ba7d: add ecx, 0xc69
    *(bytes<0>*)<sym> = t778;

    // 0x14087ba85: shl esi, 0x14
    *(bytes<0>*)<sym> = t779;

    // 0x14087ba88: or esi, edx
    *(bytes<0>*)<sym> = t780;

    // 0x14087ba91: and edi, eax
    *(bytes<0>*)<sym> = t781;

    // 0x14087ba98: and esi, eax
    *(bytes<0>*)<sym> = t782;

    // 0x14087ba9a: shr edi, 0xf
    *(bytes<0>*)<sym> = t783;

    // 0x14087ba9d: shr ecx, 0xa
    *(bytes<0>*)<sym> = t784;

    // 0x14087baa0: and ecx, 3
    *(bytes<0>*)<sym> = t785;

    // 0x14087baa3: imul ecx, ecx, 0x279f
    *(bytes<0>*)<sym> = t786;

    // 0x14087baa9: add ecx, esi
    *(bytes<0>*)<sym> = t787;

    // 0x14087baab: imul ebx, edi, 0x3051
    *(bytes<0>*)<sym> = t788;

    // 0x14087bab1: add ebx, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x14087bab3: imul ecx, esi, 0x3051
    *(bytes<0>*)<sym> = t790;

    // 0x14087babb: shr ecx, 0xf
    *(bytes<0>*)<sym> = t791;

    // 0x14087babe: add ecx, ebx
    *(bytes<0>*)<sym> = t792;

    // 0x14087bac0: imul r10d, edi, 0x279f
    *(bytes<0>*)<sym> = t793;

    // 0x14087baca: shr r10d, 0xf
    *(bytes<0>*)<sym> = t794;

    // 0x14087bace: add r10d, ecx
    *(bytes<0>*)<sym> = t795;

    // 0x14087bad1: imul esi, esi, 0x279f
    *(bytes<0>*)<sym> = t796;

    // 0x14087bad7: shl edi, 0xf
    *(bytes<0>*)<sym> = t797;

    // 0x14087bada: add edi, esi
    *(bytes<0>*)<sym> = t798;

    // 0x14087badc: shl edx, 0xf
    *(bytes<0>*)<sym> = t799;

    // 0x14087badf: add edx, edi
    *(bytes<0>*)<sym> = t800;

    // 0x14087bae9: and r11d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x14087baef: and r14d, eax
    *(bytes<0>*)<sym> = t802;

    // 0x14087baf5: and r15d, r13d
    *(bytes<0>*)<sym> = t803;

    // 0x14087bafd: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t804;

    // 0x14087bb04: and ebx, r13d
    *(bytes<0>*)<sym> = t805;

    // 0x14087bb09: shr ecx, 7
    *(bytes<0>*)<sym> = t806;

    // 0x14087bb0f: shr r8d, 0x14
    *(bytes<0>*)<sym> = t807;

    // 0x14087bb16: cmp esi, r11d
    *(bytes<0>*)<sym> = t808;

    // 0x14087bb1d: add r12d, r10d
    *(bytes<0>*)<sym> = t809;

    // 0x14087bb22: cmp r11d, r14d
    *(bytes<0>*)<sym> = t810;

    // 0x14087bb29: add esi, r12d
    *(bytes<0>*)<sym> = t811;

    // 0x14087bb2c: shl esi, 0xa
    *(bytes<0>*)<sym> = t812;

    // 0x14087bb2f: cmp ebx, r15d
    *(bytes<0>*)<sym> = t813;

    // 0x14087bb37: add r8d, esi
    *(bytes<0>*)<sym> = t814;

    // 0x14087bb3f: lea r10d, [r8 + rsi]
    *(bytes<0>*)<sym> = t815;

    // 0x14087bb46: shl r10d, 0xd
    *(bytes<0>*)<sym> = t816;

    // 0x14087bb4a: add edx, ecx
    *(bytes<0>*)<sym> = t817;

    // 0x14087bb4c: or ecx, r10d
    *(bytes<0>*)<sym> = t818;

    // 0x14087bb4f: and ecx, r9d
    *(bytes<0>*)<sym> = t819;

    // 0x14087bb52: add edx, edi
    *(bytes<0>*)<sym> = t820;

    // 0x14087bb54: add edx, r10d
    *(bytes<0>*)<sym> = t821;

    // 0x14087bb57: add ecx, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x14087bb5c: sub r9d, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x14087bb62: and r14d, 0x3ff
    *(bytes<0>*)<sym> = t824;

    // 0x14087bb69: shl r14d, 9
    *(bytes<0>*)<sym> = t825;

    // 0x14087bb70: shl r10d, 9
    *(bytes<0>*)<sym> = t826;

    // 0x14087bb74: and r10d, 0x80000
    *(bytes<0>*)<sym> = t827;

    // 0x14087bb7e: and ecx, r9d
    *(bytes<0>*)<sym> = t828;

    // 0x14087bb81: add ecx, ecx
    *(bytes<0>*)<sym> = t829;

    // 0x14087bb86: lea eax, [r10 + r14]
    *(bytes<0>*)<sym> = t830;

    // 0x14087bb8a: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t831;
    *(uint8_t*)0x7fff001fee2a = t832;
    *(uint8_t*)0x7fff001fee29 = t833;
    *(uint32_t*)0x7fff001fee28 = v10581;

    // 0x14087bb8d: add r9d, eax
    *(bytes<0>*)<sym> = t834;

    // 0x14087bb93: sub edi, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x14087bb95: and r15d, 0xfff
    *(bytes<0>*)<sym> = t836;

    // 0x14087bb9f: shr r15d, 6
    *(bytes<0>*)<sym> = t837;

    // 0x14087bba6: shr r13d, 0x13
    *(bytes<0>*)<sym> = t838;

    // 0x14087bbaa: lea eax, [r13 + r8*2 + 0xdb4]
    *(bytes<0>*)<sym> = t839;

    // 0x14087bbb2: and eax, r15d
    *(bytes<0>*)<sym> = t840;

    // 0x14087bbbb: and r12d, r15d
    *(bytes<0>*)<sym> = t841;

    // 0x14087bbc1: and r13d, r15d
    *(bytes<0>*)<sym> = t842;

    // 0x14087bbc7: shr r15d, 0xd
    *(bytes<0>*)<sym> = t843;

    // 0x14087bbcb: shr ecx, 7
    *(bytes<0>*)<sym> = t844;

    // 0x14087bbd4: and edx, r11d
    *(bytes<0>*)<sym> = t845;

    // 0x14087bbd7: cmp edx, r12d
    *(bytes<0>*)<sym> = t846;

    // 0x14087bbde: cmp edx, ebx
    *(bytes<0>*)<sym> = t847;

    // 0x14087bbe4: sub ecx, eax
    *(bytes<0>*)<sym> = t848;

    // 0x14087bbe6: and r9d, r11d
    *(bytes<0>*)<sym> = t849;

    // 0x14087bbec: shr eax, 0xb
    *(bytes<0>*)<sym> = t850;

    // 0x14087bbef: add esi, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x14087bbf1: shl esi, 9
    *(bytes<0>*)<sym> = t852;

    // 0x14087bbf7: cmp ebx, r14d
    *(bytes<0>*)<sym> = t853;

    // 0x14087bbfa: adc esi, eax
    *(bytes<0>*)<sym> = t854;

    // 0x14087bbfc: shr r12d, 0x13
    *(bytes<0>*)<sym> = t855;

    // 0x14087bc00: lea eax, [r12 + rcx*2]
    *(bytes<0>*)<sym> = t856;

    // 0x14087bc04: add eax, 0xdb4
    *(bytes<0>*)<sym> = t857;

    // 0x14087bc09: shr r10d, 0x13
    *(bytes<0>*)<sym> = t858;

    // 0x14087bc0d: lea edx, [r10 + rsi*2]
    *(bytes<0>*)<sym> = t859;

    // 0x14087bc11: and edx, eax
    *(bytes<0>*)<sym> = t860;

    // 0x14087bc13: cmp r9d, r13d
    *(bytes<0>*)<sym> = t861;

    // 0x14087bc1a: cmp r9d, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x14087bc21: add ecx, esi
    *(bytes<0>*)<sym> = t863;

    // 0x14087bc23: sub ecx, edx
    *(bytes<0>*)<sym> = t864;

    // 0x14087bc27: shl eax, 7
    *(bytes<0>*)<sym> = t865;

    // 0x14087bc2a: add eax, r15d
    *(bytes<0>*)<sym> = t866;

    // 0x14087bc2d: add eax, 0x36d00
    *(bytes<0>*)<sym> = t867;

    // 0x14087bc34: and edx, 0x7ffff
    *(bytes<0>*)<sym> = t868;

    // 0x14087bc3a: and eax, edi
    *(bytes<0>*)<sym> = t869;

    // 0x14087bc3c: add eax, eax
    *(bytes<0>*)<sym> = t870;

    // 0x14087bc3e: add edi, edx
    *(bytes<0>*)<sym> = t871;

    // 0x14087bc42: sub edi, eax
    *(bytes<0>*)<sym> = t872;

    // 0x14087bc49: and esi, eax
    *(bytes<0>*)<sym> = t873;

    // 0x14087bc4b: cmp esi, edx
    *(bytes<0>*)<sym> = t874;

    // 0x14087bc52: and edi, eax
    *(bytes<0>*)<sym> = t875;

    // 0x14087bc5a: cmp esi, edi
    *(bytes<0>*)<sym> = t876;

    // 0x14087bc60: mov r10d, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x14087bc63: shl r10d, 0x14
    *(bytes<0>*)<sym> = t878;

    // 0x14087bc67: or r10d, edi
    *(bytes<0>*)<sym> = t879;

    // 0x14087bc6f: and edx, r10d
    *(bytes<0>*)<sym> = t880;

    // 0x14087bc77: and r10d, eax
    *(bytes<0>*)<sym> = t881;

    // 0x14087bc7a: shr edx, 0xf
    *(bytes<0>*)<sym> = t882;

    // 0x14087bc7d: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t883;
    *(uint8_t*)0x7fff001fee2a = t884;
    *(uint8_t*)0x7fff001fee29 = t885;
    *(uint32_t*)0x7fff001fee28 = v11048;

    // 0x14087bc80: imul r9d, edx, 0x183d
    *(bytes<0>*)<sym> = t886;

    // 0x14087bc8a: shl r14d, 0xf
    *(bytes<0>*)<sym> = t887;

    // 0x14087bc8e: imul edi, r10d, 0x183d
    *(bytes<0>*)<sym> = t888;

    // 0x14087bc95: add r14d, edi
    *(bytes<0>*)<sym> = t889;

    // 0x14087bc98: imul ebx, r10d, 0x7312
    *(bytes<0>*)<sym> = t890;

    // 0x14087bca2: shl r11d, 0xf
    *(bytes<0>*)<sym> = t891;

    // 0x14087bca6: lea edx, [r11 + r14]
    *(bytes<0>*)<sym> = t892;

    // 0x14087bcaa: add edx, 0x4a6b3
    *(bytes<0>*)<sym> = t893;

    // 0x14087bcb3: and r8d, r15d
    *(bytes<0>*)<sym> = t894;

    // 0x14087bcb9: shr esi, 8
    *(bytes<0>*)<sym> = t895;

    // 0x14087bcc2: lea r15d, [rsi + 2]
    *(bytes<0>*)<sym> = t896;

    // 0x14087bccc: add r11d, r14d
    *(bytes<0>*)<sym> = t897;

    // 0x14087bcd5: and r14d, r13d
    *(bytes<0>*)<sym> = t898;

    // 0x14087bcd8: and r13d, r11d
    *(bytes<0>*)<sym> = t899;

    // 0x14087bce0: and r11d, eax
    *(bytes<0>*)<sym> = t900;

    // 0x14087bce9: shr eax, 0xd
    *(bytes<0>*)<sym> = t901;

    // 0x14087bcec: cmp r12b, 2
    *(bytes<0>*)<sym> = t902;

    // 0x14087bcf6: cmp r12b, r15b
    *(bytes<0>*)<sym> = t903;

    // 0x14087bd01: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0f = t904;
    *(uint8_t*)0x7fff001fee0e = t905;
    *(uint8_t*)0x7fff001fee0d = t906;
    *(uint8_t*)0x7fff001fee0c = t907;
    *(uint32_t*)0x7fff001fee0c = t908;

    // 0x14087bd25: lea eax, [r10 + r10]
    *(bytes<0>*)<sym> = t909;

    // 0x14087bd29: shl r10d, 0xf
    *(bytes<0>*)<sym> = t910;

    // 0x14087bd2d: sub r10d, eax
    *(bytes<0>*)<sym> = t911;

    // 0x14087bd30: shr ecx, 0xa
    *(bytes<0>*)<sym> = t912;

    // 0x14087bd33: and ecx, 3
    *(bytes<0>*)<sym> = t913;

    // 0x14087bd36: imul eax, ecx, 0x183d
    *(bytes<0>*)<sym> = t914;

    // 0x14087bd3c: add eax, r10d
    *(bytes<0>*)<sym> = t915;

    // 0x14087bd3f: imul ecx, dword ptr [rbp - 8], 0x7312
    *(bytes<0>*)<sym> = t916;

    // 0x14087bd46: add ecx, eax
    *(bytes<0>*)<sym> = t917;

    // 0x14087bd48: shr r9d, 0xf
    *(bytes<0>*)<sym> = t918;

    // 0x14087bd4c: add r9d, ecx
    *(bytes<0>*)<sym> = t919;

    // 0x14087bd4f: shr ebx, 0xf
    *(bytes<0>*)<sym> = t920;

    // 0x14087bd52: add ebx, r9d
    *(bytes<0>*)<sym> = t921;

    // 0x14087bd82: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11437;

    // 0x14087bd8c: shr ecx, 0x14
    *(bytes<0>*)<sym> = t922;

    // 0x14087bd92: cmp edi, r14d
    *(bytes<0>*)<sym> = t923;

    // 0x14087bd99: add r9d, ebx
    *(bytes<0>*)<sym> = t924;

    // 0x14087bd9e: cmp r14d, r13d
    *(bytes<0>*)<sym> = t925;

    // 0x14087bda5: add edi, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x14087bda8: shl edi, 0xa
    *(bytes<0>*)<sym> = t927;

    // 0x14087bdab: cmp r8d, r11d
    *(bytes<0>*)<sym> = t928;

    // 0x14087bdca: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11542;

    // 0x14087bdce: lea ebx, [rcx + rdi]
    *(bytes<0>*)<sym> = t929;

    // 0x14087bdd1: add ebx, 0x55c
    *(bytes<0>*)<sym> = t930;

    // 0x14087bdd9: shl ecx, 0xc
    *(bytes<0>*)<sym> = t931;

    // 0x14087bddc: add ecx, esi
    *(bytes<0>*)<sym> = t932;

    // 0x14087bdde: add ecx, 2
    *(bytes<0>*)<sym> = t933;

    // 0x14087bde3: shr esi, 7
    *(bytes<0>*)<sym> = t934;

    // 0x14087bde6: and esi, 4
    *(bytes<0>*)<sym> = t935;

    // 0x14087bdeb: sub edi, esi
    *(bytes<0>*)<sym> = t936;

    // 0x14087bded: shl edx, 4
    *(bytes<0>*)<sym> = t937;

    // 0x14087bdf0: shr ebx, 8
    *(bytes<0>*)<sym> = t938;

    // 0x14087bdf3: and ebx, 0xf
    *(bytes<0>*)<sym> = t939;

    // 0x14087bdf6: or ebx, edx
    *(bytes<0>*)<sym> = t940;

    // 0x14087bdfd: and ecx, edx
    *(bytes<0>*)<sym> = t941;

    // 0x14087bdff: cmp ecx, 2
    *(bytes<0>*)<sym> = t942;

    // 0x14087be06: and edi, edx
    *(bytes<0>*)<sym> = t943;

    // 0x14087be08: cmp ecx, edi
    *(bytes<0>*)<sym> = t944;

    // 0x14087be0e: shl ebx, 0x14
    *(bytes<0>*)<sym> = t945;

    // 0x14087be11: or ebx, edi
    *(bytes<0>*)<sym> = t946;

    // 0x14087be13: mov dword ptr [rbp - 0xf0], ebx
    *(uint8_t*)0x7fff001fed43 = t947;
    *(uint8_t*)0x7fff001fed42 = t948;
    *(uint8_t*)0x7fff001fed41 = t949;
    *(uint32_t*)0x7fff001fed40 = v11714;

    // 0x14087bed1: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11919;

    // 0x14087bee8: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x77;
    *(uint8_t*)0x7fff001fede6 = 0xf8;
    *(uint8_t*)0x7fff001fede5 = 0x91;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint32_t*)0x7fff001fede4 = 0x77f89137;

    // 0x14087beee: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t950;
    *(uint8_t*)0x7fff001fed7e = t951;
    *(uint8_t*)0x7fff001fed7d = t952;
    *(uint8_t*)0x7fff001fed7c = t953;
    *(uint8_t*)0x7fff001fed7b = t954;
    *(uint8_t*)0x7fff001fed7a = t955;
    *(uint8_t*)0x7fff001fed79 = t956;
    *(uint64_t*)0x7fff001fed78 = v11960;

    // 0x14087bf17: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12011;

    // 0x14087bf58: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12068;

    // 0x14087bf91: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12128;

    // 0x14087c002: cmp r9, rcx
    *(bytes<0>*)<sym> = t957;

    // 0x14087c01e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v12274;

    // 0x14087c060: and r10d, esi
    *(bytes<0>*)<sym> = t958;

    // 0x14087c066: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t959;
    *(uint8_t*)0x7fff001fee16 = t960;
    *(uint8_t*)0x7fff001fee15 = t961;
    *(uint8_t*)0x7fff001fee14 = t962;
    *(uint8_t*)0x7fff001fee13 = t963;
    *(uint8_t*)0x7fff001fee12 = t964;
    *(uint8_t*)0x7fff001fee11 = t965;
    *(uint64_t*)0x7fff001fee10 = v12343;

    // 0x14087c0d5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xfa;
    *(uint8_t*)0x7fff001fed8e = 0x7f;
    *(uint8_t*)0x7fff001fed8d = 0x16;
    *(uint8_t*)0x7fff001fed8c = 0x5f;
    *(uint8_t*)0x7fff001fed8b = 0x2;
    *(uint8_t*)0x7fff001fed8a = 0xe4;
    *(uint8_t*)0x7fff001fed89 = 0x34;
    *(uint64_t*)0x7fff001fed88 = v12474;

    // 0x14087c11b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x88;
    *(uint8_t*)0x7fff001fecbe = 0x1;
    *(uint8_t*)0x7fff001fecbd = 0xcd;
    *(uint8_t*)0x7fff001fecbc = 0xc7;
    *(uint8_t*)0x7fff001fecbb = 0xc1;
    *(uint8_t*)0x7fff001fecba = 0xcc;
    *(uint8_t*)0x7fff001fecb9 = 0xd6;
    *(uint64_t*)0x7fff001fecb8 = v12554;

    // 0x14087c13c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x1c;
    *(uint8_t*)0x7fff001fecc6 = 0xb0;
    *(uint8_t*)0x7fff001fecc5 = 0x28;
    *(uint8_t*)0x7fff001fecc4 = 0xa9;
    *(uint8_t*)0x7fff001fecc3 = 0x66;
    *(uint8_t*)0x7fff001fecc2 = 0x93;
    *(uint8_t*)0x7fff001fecc1 = 0xbe;
    *(uint64_t*)0x7fff001fecc0 = v12594;

    // 0x14087c156: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12624;

    // 0x14087c184: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12676;

    // 0x14087c1ba: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0xc4;
    *(uint8_t*)0x7fff001fedce = 0x69;
    *(uint8_t*)0x7fff001fedcd = 0xe6;
    *(uint8_t*)0x7fff001fedcc = 0xe3;
    *(uint8_t*)0x7fff001fedcb = 0x6a;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0x34;
    *(uint64_t*)0x7fff001fedc8 = v12747;

    // 0x14087c2e1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13097;

    // 0x14087c34b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13193;

    // 0x14087c359: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x5c;
    *(uint8_t*)0x7fff001fecce = 0x3b;
    *(uint8_t*)0x7fff001feccd = 0x38;
    *(uint8_t*)0x7fff001feccc = 0xc1;
    *(uint8_t*)0x7fff001feccb = 0xc2;
    *(uint8_t*)0x7fff001fecca = 0x13;
    *(uint8_t*)0x7fff001fecc9 = 0x16;
    *(uint64_t*)0x7fff001fecc8 = v13222;

    // 0x14087c3f9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13415;

    // 0x14087c401: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v13428;

    // 0x14087c414: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x65690b7e0b7f9414;

    // 0x14087c41a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13467;

    // 0x14087c451: add ecx, eax
    *(bytes<0>*)<sym> = t966;

    // 0x14087c453: add ecx, 0xa5100000
    *(bytes<0>*)<sym> = t967;

    // 0x14087c467: mov dword ptr [rax + r15], ecx
    *(uint8_t*)0x7fff001fed93 = t968;
    *(uint8_t*)0x7fff001fed92 = t969;
    *(uint8_t*)0x7fff001fed91 = t970;
    *(uint32_t*)0x7fff001fed90 = v13533;

    // 0x14087c47f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x19aa20fe89f7dfb3;

    // 0x14087c4ca: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v13631;

    // 0x14087c4f1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x34ffaa33a18a16f9;

    // 0x14087c524: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x49;
    *(uint8_t*)0x7fff001fecd6 = 0x3c;
    *(uint8_t*)0x7fff001fecd5 = 0x7c;
    *(uint8_t*)0x7fff001fecd4 = 0x36;
    *(uint8_t*)0x7fff001fecd3 = 0x91;
    *(uint8_t*)0x7fff001fecd2 = 0x18;
    *(uint8_t*)0x7fff001fecd1 = 0xea;
    *(uint64_t*)0x7fff001fecd0 = v13748;

    // 0x14087c569: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13838;

    // 0x14087c570: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t971;
    *(uint8_t*)0x7fff001fecee = t972;
    *(uint8_t*)0x7fff001feced = t973;
    *(uint8_t*)0x7fff001fecec = t974;
    *(uint8_t*)0x7fff001feceb = t975;
    *(uint8_t*)0x7fff001fecea = t976;
    *(uint8_t*)0x7fff001fece9 = t977;
    *(uint64_t*)0x7fff001fece8 = v13860;

    // 0x14087c5ac: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t978;
    *(uint8_t*)0x7fff001fecde = t979;
    *(uint8_t*)0x7fff001fecdd = t980;
    *(uint8_t*)0x7fff001fecdc = t981;
    *(uint8_t*)0x7fff001fecdb = t982;
    *(uint8_t*)0x7fff001fecda = t983;
    *(uint8_t*)0x7fff001fecd9 = t984;
    *(uint64_t*)0x7fff001fecd8 = v13902;

    // 0x14087c5c4: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13893;

    // 0x14087c63d: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t985;
    *(uint8_t*)0x7fff001fecb6 = t986;
    *(uint8_t*)0x7fff001fecb5 = t987;
    *(uint8_t*)0x7fff001fecb4 = t988;
    *(uint8_t*)0x7fff001fecb3 = t989;
    *(uint8_t*)0x7fff001fecb2 = t990;
    *(uint8_t*)0x7fff001fecb1 = t991;
    *(uint64_t*)0x7fff001fecb0 = v14116;

    // 0x14087c6cb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14250;

    // 0x14087c6d5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14274;

    // 0x14087c760: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14411;

    // 0x14087c76e: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = t992;
    *(uint8_t*)0x7fff001feca6 = t993;
    *(uint8_t*)0x7fff001feca5 = t994;
    *(uint8_t*)0x7fff001feca4 = t995;
    *(uint8_t*)0x7fff001feca3 = t996;
    *(uint8_t*)0x7fff001feca2 = t997;
    *(uint8_t*)0x7fff001feca1 = t998;
    *(uint64_t*)0x7fff001feca0 = v14433;

    // 0x14087c79f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t999;
    *(uint8_t*)0x7fff001fee2e = t1000;
    *(uint8_t*)0x7fff001fee2d = t1001;
    *(uint8_t*)0x7fff001fee2c = t1002;
    *(uint8_t*)0x7fff001fee2b = t1003;
    *(uint8_t*)0x7fff001fee2a = t1004;
    *(uint8_t*)0x7fff001fee29 = t1005;
    *(uint64_t*)0x7fff001fee28 = v14497;

    // 0x14087c7cf: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1006;
    *(uint8_t*)0x7fff001fed56 = t1007;
    *(uint8_t*)0x7fff001fed55 = t1008;
    *(uint8_t*)0x7fff001fed54 = t1009;
    *(uint8_t*)0x7fff001fed53 = t1010;
    *(uint8_t*)0x7fff001fed52 = t1011;
    *(uint8_t*)0x7fff001fed51 = t1012;
    *(uint64_t*)0x7fff001fed50 = v14547;

    // 0x14087c81c: mov r8d, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t908;

    // 0x14087c83d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14627;

    // 0x14087c847: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v14651;

    // 0x14087c889: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t1013;
    *(uint8_t*)0x7fff001fed2e = t1014;
    *(uint8_t*)0x7fff001fed2d = t1015;
    *(uint8_t*)0x7fff001fed2c = t1016;
    *(uint8_t*)0x7fff001fed2b = t1017;
    *(uint8_t*)0x7fff001fed2a = t1018;
    *(uint8_t*)0x7fff001fed29 = t1019;
    *(uint64_t*)0x7fff001fed28 = v14728;

    // 0x14087c8a8: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t1020;
    *(uint8_t*)0x7fff001fee06 = t1021;
    *(uint8_t*)0x7fff001fee05 = t1022;
    *(uint8_t*)0x7fff001fee04 = t1023;
    *(uint8_t*)0x7fff001fee03 = t1024;
    *(uint8_t*)0x7fff001fee02 = t1025;
    *(uint8_t*)0x7fff001fee01 = t1026;
    *(uint64_t*)0x7fff001fee00 = v14770;

    // 0x14087c8c8: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v14407;

    // 0x14087c8d2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v14814;

    // 0x14087c9b6: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t1027;
    *(uint8_t*)0x7fff001fed76 = t1028;
    *(uint8_t*)0x7fff001fed75 = t1029;
    *(uint8_t*)0x7fff001fed74 = t1030;
    *(uint8_t*)0x7fff001fed73 = t1031;
    *(uint8_t*)0x7fff001fed72 = t1032;
    *(uint8_t*)0x7fff001fed71 = t1033;
    *(uint64_t*)0x7fff001fed70 = v15123;

    // 0x14087ca0e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t1034;
    *(uint8_t*)0x7fff001fee2e = t1035;
    *(uint8_t*)0x7fff001fee2d = t1036;
    *(uint8_t*)0x7fff001fee2c = t1037;
    *(uint8_t*)0x7fff001fee2b = t1038;
    *(uint8_t*)0x7fff001fee2a = t1039;
    *(uint8_t*)0x7fff001fee29 = t1040;
    *(uint64_t*)0x7fff001fee28 = v15201;

    // 0x14087ca35: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15236;

    // 0x14087cb06: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v15475;

    // 0x14087cb11: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087cb19: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087cb2d: mov dword ptr [rcx + r10], r8d
    *(uint8_t*)0x7fff001fed93 = t947;
    *(uint8_t*)0x7fff001fed92 = t948;
    *(uint8_t*)0x7fff001fed91 = t949;
    *(uint32_t*)0x7fff001fed90 = v11714;

    // 0x14087cb4f: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14087cb55: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x3e026b0a;

    // 0x14087cb66: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087cb7a: mov dword ptr [rbp - 0xb0], r15d
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x14087cb88: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087cba0: mov dword ptr [r13 + r15], r12d
    *(uint8_t*)0x7fff001fed93 = 0x77;
    *(uint8_t*)0x7fff001fed92 = 0xf8;
    *(uint8_t*)0x7fff001fed91 = 0x91;
    *(uint32_t*)0x7fff001fed90 = 0x77f89137;

    // 0x14087cbb5: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087cbd6: cmp dword ptr [rbp - 0xb0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14087cbe5: cmp ebx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x1;

    // 0x14087cc75: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t1041;
    *(uint8_t*)0x7fff001fee46 = t1042;
    *(uint8_t*)0x7fff001fee45 = t1043;
    *(uint8_t*)0x7fff001fee44 = t1044;
    *(uint8_t*)0x7fff001fee43 = t1045;
    *(uint8_t*)0x7fff001fee42 = t1046;
    *(uint8_t*)0x7fff001fee41 = t1047;
    *(uint64_t*)0x7fff001fee40 = v15957;

    // 0x14087cc80: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1048;
    *(uint8_t*)0x7fff001fee4e = t1049;
    *(uint8_t*)0x7fff001fee4d = t1050;
    *(uint8_t*)0x7fff001fee4c = t1051;
    *(uint8_t*)0x7fff001fee4b = t1052;
    *(uint8_t*)0x7fff001fee4a = t1053;
    *(uint8_t*)0x7fff001fee49 = t1054;
    *(uint64_t*)0x7fff001fee48 = v15970;

    // 0x14087cc89: mov qword ptr [r12 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v15983;

    // 0x14087cc92: mov qword ptr [r12 + 0x10], r8
    *(uint64_t*)0x7fff001fee50 = v15996;

    // 0x14087cc9e: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t1055;
    *(uint8_t*)0x7fff001fee76 = t1056;
    *(uint8_t*)0x7fff001fee75 = t1057;
    *(uint8_t*)0x7fff001fee74 = t1058;
    *(uint8_t*)0x7fff001fee73 = t1059;
    *(uint8_t*)0x7fff001fee72 = t1060;
    *(uint8_t*)0x7fff001fee71 = t1061;
    *(uint64_t*)0x7fff001fee70 = v16009;

    // 0x14087ccaa: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t1062;
    *(uint8_t*)0x7fff001fee8e = t1063;
    *(uint8_t*)0x7fff001fee8d = t1064;
    *(uint8_t*)0x7fff001fee8c = t1065;
    *(uint8_t*)0x7fff001fee8b = t1066;
    *(uint8_t*)0x7fff001fee8a = t1067;
    *(uint8_t*)0x7fff001fee89 = t1068;
    *(uint64_t*)0x7fff001fee88 = v16022;

    // 0x14087ccb6: mov qword ptr [r12 + 0x60], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v16035;

    // 0x14087ccbf: mov qword ptr [r12 + 0x58], r8
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v16048;

    // 0x14087cccb: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t1069;
    *(uint8_t*)0x7fff001feece = t1070;
    *(uint8_t*)0x7fff001feecd = t1071;
    *(uint8_t*)0x7fff001feecc = t1072;
    *(uint8_t*)0x7fff001feecb = t1073;
    *(uint8_t*)0x7fff001feeca = t1074;
    *(uint8_t*)0x7fff001feec9 = t1075;
    *(uint64_t*)0x7fff001feec8 = v16061;

    // 0x14087ccda: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v16074;

    // 0x14087cce6: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t1076;
    *(uint8_t*)0x7fff001fef2e = t1077;
    *(uint8_t*)0x7fff001fef2d = t1078;
    *(uint8_t*)0x7fff001fef2c = t1079;
    *(uint8_t*)0x7fff001fef2b = t1080;
    *(uint8_t*)0x7fff001fef2a = t1081;
    *(uint8_t*)0x7fff001fef29 = t1082;
    *(uint64_t*)0x7fff001fef28 = v16087;

    // 0x14087ccf5: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1083;
    *(uint8_t*)0x7fff001fef36 = t1084;
    *(uint8_t*)0x7fff001fef35 = t1085;
    *(uint8_t*)0x7fff001fef34 = t1086;
    *(uint8_t*)0x7fff001fef33 = t1087;
    *(uint8_t*)0x7fff001fef32 = t1088;
    *(uint8_t*)0x7fff001fef31 = t1089;
    *(uint64_t*)0x7fff001fef30 = v16100;

    // 0x14087cd01: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t1090;
    *(uint8_t*)0x7fff001fef46 = t1091;
    *(uint8_t*)0x7fff001fef45 = t1092;
    *(uint8_t*)0x7fff001fef44 = t1093;
    *(uint8_t*)0x7fff001fef43 = t1094;
    *(uint8_t*)0x7fff001fef42 = t1095;
    *(uint8_t*)0x7fff001fef41 = t1096;
    *(uint64_t*)0x7fff001fef40 = v16113;

    // 0x14087cd10: mov qword ptr [r12 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v16126;

    // 0x14087cd18: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15916;

    // 0x14087cd6b: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1097;
    *(uint8_t*)0x7fff001fef96 = t1098;
    *(uint8_t*)0x7fff001fef95 = t1099;
    *(uint8_t*)0x7fff001fef94 = t1100;
    *(uint8_t*)0x7fff001fef93 = t1101;
    *(uint8_t*)0x7fff001fef92 = t1102;
    *(uint8_t*)0x7fff001fef91 = t1103;
    *(uint64_t*)0x7fff001fef90 = v16222;

    // 0x14087cda9: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1104;
    *(uint8_t*)0x7fff001fef9e = t1105;
    *(uint8_t*)0x7fff001fef9d = t1106;
    *(uint8_t*)0x7fff001fef9c = t1107;
    *(uint8_t*)0x7fff001fef9b = t1108;
    *(uint8_t*)0x7fff001fef9a = t1109;
    *(uint8_t*)0x7fff001fef99 = t1110;
    *(uint64_t*)0x7fff001fef98 = v16295;

    // 0x14087ce4f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1111;
    *(uint8_t*)0x7fff001fefb6 = t1112;
    *(uint8_t*)0x7fff001fefb5 = t1113;
    *(uint8_t*)0x7fff001fefb4 = t1114;
    *(uint8_t*)0x7fff001fefb3 = t1115;
    *(uint8_t*)0x7fff001fefb2 = t1116;
    *(uint8_t*)0x7fff001fefb1 = t1117;
    *(uint64_t*)0x7fff001fefb0 = v16512;

    // 0x14087cee4: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1118;
    *(uint8_t*)0x7fff001fefde = t1119;
    *(uint8_t*)0x7fff001fefdd = t1120;
    *(uint8_t*)0x7fff001fefdc = t1121;
    *(uint8_t*)0x7fff001fefdb = t1122;
    *(uint8_t*)0x7fff001fefda = t1123;
    *(uint8_t*)0x7fff001fefd9 = t1124;
    *(uint64_t*)0x7fff001fefd8 = v16663;

    // 0x1403f50e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1403f50eb;

    // 0x1403f50f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1403f50f7;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t1125;
    *(uint8_t*)0x7fff001feff6 = t1126;
    *(uint8_t*)0x7fff001feff5 = t1127;
    *(uint8_t*)0x7fff001feff4 = t1128;
    *(uint8_t*)0x7fff001feff3 = t1129;
    *(uint8_t*)0x7fff001feff2 = t1130;
    *(uint8_t*)0x7fff001feff1 = t1131;
    *(uint64_t*)0x7fff001feff0 = v16918;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t1132;
    *(uint8_t*)0x7fff001fefee = t1133;
    *(uint8_t*)0x7fff001fefed = t1134;
    *(uint8_t*)0x7fff001fefec = t1135;
    *(uint8_t*)0x7fff001fefeb = t1136;
    *(uint8_t*)0x7fff001fefea = t1137;
    *(uint8_t*)0x7fff001fefe9 = t1138;
    *(uint64_t*)0x7fff001fefe8 = v16894;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t1139;
    *(uint8_t*)0x7fff001fefe6 = t1140;
    *(uint8_t*)0x7fff001fefe5 = t1141;
    *(uint8_t*)0x7fff001fefe4 = t1142;
    *(uint8_t*)0x7fff001fefe3 = t1143;
    *(uint8_t*)0x7fff001fefe2 = t1144;
    *(uint8_t*)0x7fff001fefe1 = t1145;
    *(uint64_t*)0x7fff001fefe0 = v16916;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = t1146;
    *(uint8_t*)0x7fff001fefde = t1147;
    *(uint8_t*)0x7fff001fefdd = t1148;
    *(uint8_t*)0x7fff001fefdc = t1149;
    *(uint8_t*)0x7fff001fefdb = t1150;
    *(uint8_t*)0x7fff001fefda = t1151;
    *(uint8_t*)0x7fff001fefd9 = t1152;
    *(uint64_t*)0x7fff001fefd8 = v16892;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1153;
    *(uint8_t*)0x7fff001fefd6 = t1154;
    *(uint8_t*)0x7fff001fefd5 = t1155;
    *(uint8_t*)0x7fff001fefd4 = t1156;
    *(uint8_t*)0x7fff001fefd3 = t1157;
    *(uint8_t*)0x7fff001fefd2 = t1158;
    *(uint8_t*)0x7fff001fefd1 = t1159;
    *(uint64_t*)0x7fff001fefd0 = v16902;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t1160;
    *(uint8_t*)0x7fff001fefce = t1161;
    *(uint8_t*)0x7fff001fefcd = t1162;
    *(uint8_t*)0x7fff001fefcc = t1163;
    *(uint8_t*)0x7fff001fefcb = t1164;
    *(uint8_t*)0x7fff001fefca = t1165;
    *(uint8_t*)0x7fff001fefc9 = t1166;
    *(uint64_t*)0x7fff001fefc8 = v16934;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1167;
    *(uint8_t*)0x7fff001fefc6 = t1168;
    *(uint8_t*)0x7fff001fefc5 = t1169;
    *(uint8_t*)0x7fff001fefc4 = t1170;
    *(uint8_t*)0x7fff001fefc3 = t1171;
    *(uint8_t*)0x7fff001fefc2 = t1172;
    *(uint8_t*)0x7fff001fefc1 = t1173;
    *(uint64_t*)0x7fff001fefc0 = v16932;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1174;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1175;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t1176;
    *(uint8_t*)0x7fff001fee86 = t1177;
    *(uint8_t*)0x7fff001fee85 = t1178;
    *(uint8_t*)0x7fff001fee84 = t1179;
    *(uint8_t*)0x7fff001fee83 = t1180;
    *(uint8_t*)0x7fff001fee82 = t1181;
    *(uint8_t*)0x7fff001fee81 = t1182;
    *(uint64_t*)0x7fff001fee80 = v17149;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v17255;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t1183;
    *(uint8_t*)0x7fff001fee6e = t1184;
    *(uint8_t*)0x7fff001fee6d = t1185;
    *(uint8_t*)0x7fff001fee6c = t1186;
    *(uint8_t*)0x7fff001fee6b = t1187;
    *(uint8_t*)0x7fff001fee6a = t1188;
    *(uint8_t*)0x7fff001fee69 = t1189;
    *(uint64_t*)0x7fff001fee68 = v17214;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v17257;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v17230;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v17251;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t1190;
    *(uint8_t*)0x7fff001fee16 = t1191;
    *(uint8_t*)0x7fff001fee15 = t1192;
    *(uint8_t*)0x7fff001fee14 = t1193;
    *(uint8_t*)0x7fff001fee13 = t1194;
    *(uint8_t*)0x7fff001fee12 = t1195;
    *(uint8_t*)0x7fff001fee11 = t1196;
    *(uint64_t*)0x7fff001fee10 = v17151;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint8_t*)0x7fff001fee08 = 0xff;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
