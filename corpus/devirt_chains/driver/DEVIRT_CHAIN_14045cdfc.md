# Devirtualized pseudocode — chain driver_14045cdfc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045cdfc` |
| seed | `0x294056960ef6a9ce` |
| insns_emulated | `4000` |
| expected_insns | `13822` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142b5c1d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3636 |
| raw mem_writes | 3071 |
| stmts after lifting | 6706 |
| constant-only writes before fold | 4011 |
| constant-only writes after fold  | 4011 |
| byte-stores coalesced | 315 |
| stmts killed by DCE | 3321 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x14049a4c8
   rdx = 0x322b7e342a95f516
   r12 = 0x7fff001fee40
   r13 = 0x1401b0ddb
   rsp = 0x7fff001fece0
   rip = 0x142b5c1dd
```

## CSE common sub-expressions

```
    t1 = (v2959 * v2818)
    t2 = (v2961 + v2050)
    t3 = (v4816 * v3075)
    t4 = zext<?>(v4824)
    t5 = zext<?>(v4827)
    t6 = zext<?>(v4835)
    t7 = (v4844 & 0xfffffffffff00000)
    t8 = (v4836 + (v4846 * 0x2))
    t9 = (v4855 & v4853)
   t10 = (v4853 + v4864)
   t11 = (v4874 & v4866)
   t12 = (v4818 >> 0x28)
   t13 = zext<?>(v4892)
   t14 = (v4883 >> 0x27)
   t15 = zext<?>(v4907)
   t16 = zext<?>(v4910)
   t17 = zext<?>(v4918)
   t18 = zext<?>(v4921)
   t19 = zext<?>(v4929)
   t20 = (v4937 >> 0x28)
   t21 = zext<?>(v4954)
   t22 = zext<?>(v4971)
   t23 = (v4972 << 0x28)
   t24 = (v4876 - v4987)
   t25 = (v4989 + v4980)
   t26 = (v5480 ^ v5476)
   t27 = (v5482 * v5476)
   t28 = (v5493 >> 0x3c)
   t29 = (v5502 >> 0x20)
   t30 = (v5504 >> (zext<64>(extract<7:0>(v5495)) & 0x3f))
   t31 = (v5511 ^ v5489)
   t32 = (v5526 * v5476)
   t33 = (v5539 ^ v5537)
   t34 = (v5541 * v5537)
   t35 = (v5552 >> 0x3c)
   t36 = (v5561 >> 0x20)
   t37 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t38 = (v5570 ^ v5548)
   t39 = (v5577 * v5537)
   t40 = (v5584 ^ v5533)
   t41 = (v5595 ^ v5588)
   t42 = (v5606 ^ v5604)
   t43 = (v5608 * v5604)
   t44 = (v5619 >> 0x3c)
   t45 = (v5628 >> 0x20)
   t46 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t47 = (v5637 ^ v5615)
   t48 = (v5644 * v5604)
   t49 = (v5651 ^ v5533)
   t50 = (v5662 ^ v5655)
   t51 = (v5673 ^ v5671)
   t52 = (v5675 * v5671)
   t53 = (v5686 >> 0x3c)
   t54 = (v5682 >> 0x20)
   t55 = (v5697 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t56 = (v5664 | v5597)
   t57 = (v5704 ^ v5688)
   t58 = (v5718 * v5671)
   t59 = (v5725 ^ v5533)
   t60 = (v5736 ^ v5729)
   t61 = (v5738 | v5711)
   t62 = concat(0x0, ((v5814 == 0) ? 0x1 : 0x0))
   t63 = (v6730 * v2818)
   t64 = (v6844 + v6732)
   t65 = (v6867 * v6869)
   t66 = (v6881 * v6877)
   t67 = (v6883 + v6871)
   t68 = (v6895 * v6869)
   t69 = (v6901 * v6877)
   t70 = (v6903 + v6897)
   t71 = (v7009 * v7011)
   t72 = -(v7040)
   t73 = (v7180 * v7178)
   t74 = (v7224 - v7093)
   t75 = (v7248 + v7240)
   t76 = (v10752 ^ v10748)
   t77 = (v10754 * v10748)
   t78 = (v10765 >> 0x3c)
   t79 = (v10774 >> 0x20)
   t80 = (v10776 >> (zext<64>(extract<7:0>(v10767)) & 0x3f))
   t81 = (v10783 ^ v10761)
   t82 = (v10799 ^ v10797)
   t83 = (v10801 * v10797)
   t84 = (v10812 >> 0x3c)
   t85 = (v10821 >> 0x20)
   t86 = (v10823 >> (zext<64>(extract<7:0>(v10814)) & 0x3f))
   t87 = (v10790 * v10748)
   t88 = (v10830 ^ v10808)
   t89 = (v10841 * v10797)
   t90 = (v10848 ^ v10837)
   t91 = (v10861 ^ v10859)
   t92 = (v10863 * v10859)
   t93 = (v10874 >> 0x3c)
   t94 = (v10883 >> 0x20)
   t95 = (v10885 >> (zext<64>(extract<7:0>(v10876)) & 0x3f))
   t96 = (v10899 ^ v10852)
   t97 = (v10892 ^ v10870)
   t98 = (v10908 * v10859)
   t99 = (v10915 ^ v10837)
  t100 = (v10926 ^ v10919)
  t101 = (v10928 | v10901)
  t102 = concat(extract<63:8>(v10963), ((v10968 == 1) ? 0x1 : 0x0))
  t103 = (v10974 ^ v10972)
  t104 = (v10976 * v10972)
  t105 = (v10987 >> 0x3c)
  t106 = (v10996 >> 0x20)
  t107 = (v10998 >> (zext<64>(extract<7:0>(v10989)) & 0x3f))
  t108 = (v11005 ^ v10983)
  t109 = (v11012 * v10972)
  t110 = (v11019 ^ v10837)
  t111 = concat(0x0, ((v11054 == 1) ? 0x1 : 0x0))
  t112 = (v11066 ^ v11064)
  t113 = (v11068 * v11064)
  t114 = (v11079 >> 0x3c)
  t115 = (v11088 >> 0x20)
  t116 = (v11090 >> (zext<64>(extract<7:0>(v11081)) & 0x3f))
  t117 = (v11097 ^ v11075)
  t118 = (v11113 * v11064)
  t119 = (v11120 ^ v10837)
  t120 = (v11142 - v10108)
  t121 = (v11194 + v11186)
  t122 = (v11781 * v11783)
  t123 = (v11785 + v11725)
  t124 = (v11725 + v11783)
  t125 = (v11789 - v11689)
  t126 = (v11797 - v11689)
  t127 = (v11829 - v11855)
  t128 = (v11837 - v11855)
  t129 = (v12917 * v12919)
  t130 = (v12931 * v12927)
  t131 = (v12927 * v12937)
  t132 = (v12939 + v12921)
  t133 = (v12951 * v12919)
  t134 = (v12937 * v12919)
  t135 = (v12961 * v12919)
  t136 = (v12953 + v12933)
  t137 = (v12933 - v12979)
  t138 = (v12957 + v12983)
  t139 = (v12963 + v12983)
  t140 = (v12943 + v13013)
  t141 = (v12967 - v13013)
  t142 = (v13579 + v13577)
  t143 = (v13671 - v13348)
  t144 = (v13673 - v13372)
  t145 = (v13739 + v13737)
  t146 = zext<?>(v15624)
  t147 = zext<?>(v15679)
  t148 = zext<?>(v15687)
  t149 = zext<?>(v15695)
  t150 = zext<?>(v15725)
  t151 = zext<?>(v15735)
  t152 = zext<?>(v15796)
  t153 = zext<?>(v15820)
  t154 = zext<?>(v15828)
  t155 = zext<?>(v15836)
  t156 = zext<?>(v15853)
  t157 = concat(extract<63:8>(v15736), 0x0)
  t158 = concat(extract<63:8>(v15797), 0x0)
  t159 = concat(extract<63:8>(v15854), extract<7:0>(v15853))
  t160 = zext<?>(v15991)
  t161 = zext<?>(v15994)
  t162 = zext<?>(v16002)
  t163 = zext<?>(v16010)
  t164 = zext<?>(v16027)
  t165 = zext<?>(v16036)
  t166 = (v17588 - v17194)
  t167 = (v17590 + v17581)
  t168 = (v17639 - v17635)
  t169 = (v17655 + v17647)
  t170 = (v17673 + v17691)
  t171 = -(v17691)
  t172 = (v18546 ^ v18542)
  t173 = (v18548 * v18542)
  t174 = (v18559 >> 0x3c)
  t175 = (v18568 >> 0x20)
  t176 = (v18570 >> (zext<64>(extract<7:0>(v18561)) & 0x3f))
  t177 = (v18577 ^ v18555)
  t178 = (v18594 * v18542)
  t179 = (v18607 ^ v18605)
  t180 = (v18609 * v18605)
  t181 = (v18620 >> 0x3c)
  t182 = (v18629 >> 0x20)
  t183 = (v18631 >> (zext<64>(extract<7:0>(v18622)) & 0x3f))
  t184 = (v18638 ^ v18616)
  t185 = (v18645 * v18605)
  t186 = (v18601 ^ v18652)
  t187 = (v18665 ^ v18663)
  t188 = (v18669 * v18663)
  t189 = (v18680 >> 0x3c)
  t190 = (v18689 >> 0x20)
  t191 = (v18691 >> (zext<64>(extract<7:0>(v18682)) & 0x3f))
  t192 = (v18705 ^ v18656)
  t193 = (v18698 ^ v18676)
  t194 = (v18727 * v18663)
  t195 = (v18734 ^ v18652)
  t196 = (v18745 ^ v18738)
  t197 = (v18820 | v18754)
  t198 = concat(extract<63:8>(v18714), ((v18827 == 1) ? 0x1 : 0x0))
  t199 = (v18833 ^ v18831)
  t200 = (v18835 * v18831)
  t201 = (v18846 >> 0x3c)
  t202 = (v18855 >> 0x20)
  t203 = (v18857 >> (zext<64>(extract<7:0>(v18848)) & 0x3f))
  t204 = (v18864 ^ v18842)
  t205 = (v18871 * v18831)
  t206 = concat(0x0, (0x1 & ((v18827 == 1) ? 0x1 : 0x0)))
  t207 = (v18878 ^ v18652)
  t208 = (v18898 ^ v18891)
  t209 = concat(0x0, ((v18912 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v18928)
  t211 = (v18931 ^ v18933)
  t212 = (v18935 * v18933)
  t213 = (v18946 >> 0x3c)
  t214 = (v18955 >> 0x20)
  t215 = (v18957 >> (zext<64>(extract<7:0>(v18948)) & 0x3f))
  t216 = zext<?>(v18971)
  t217 = (v18964 ^ v18942)
  t218 = (v18990 * v18933)
  t219 = (v18997 ^ v18652)
  t220 = (v19027 - v19019)
  t221 = (v19079 + v19029)
  t222 = (v19081 * v18972)
  t223 = (v19229 + v19019)
  t224 = (v19485 - v19366)
  t225 = (v19499 - v19366)
  t226 = (v19501 - v19495)
  t227 = (v19517 + v19509)
  t228 = (v19495 + v19788)
  t229 = (v19792 + v19366)
  t230 = (v19813 - v19794)
  t231 = (v19794 + v14233)
  t232 = (v19961 - v19366)
  t233 = (v19963 - v19495)
  t234 = (v19971 - v19788)
  t235 = (v19995 + v19987)
  t236 = (v20128 | v18788)
  t237 = (v20551 * v20130)
  t238 = (v20092 + v14372)
  t239 = (v20571 - v20559)
  t240 = (v20591 + v20587)
  t241 = (v20088 - v20593)
  t242 = (v20625 - v20559)
  t243 = (v20633 - v20587)
  t244 = (v20641 - v20611)
  t245 = (v20659 + v20657)
  t246 = (v20669 + v20587)
  t247 = (v20601 - v20611)
  t248 = (v20677 + v20611)
  t249 = (v20721 + v20713)
  t250 = zext<?>(v20758)
  t251 = zext<?>(v20761)
  t252 = zext<?>(v20769)
  t253 = zext<?>(v20780)
  t254 = zext<?>(v20785)
  t255 = zext<?>(v20793)
  t256 = zext<?>(v20802)
  t257 = zext<?>(v20811)
  t258 = zext<?>(v20820)
  t259 = (v20828 >> 0x1e)
  t260 = (v20837 >> 0x1d)
  t261 = zext<?>(v20846)
  t262 = concat(0x0, ((v20863 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((~(v20880) & ~(v20884)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v20888)
  t265 = zext<?>(v20899)
  t266 = zext<?>(v20904)
  t267 = zext<?>(v20913)
  t268 = (v20914 << 0x1e)
  t269 = (v20821 | v20924)
  t270 = zext<?>(v20940)
  t271 = zext<?>(v20948)
  t272 = (v20958 >> 0x3c)
  t273 = concat(extract<63:8>(v20889), ((v20972 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, (((v20863 == 1) ? 0x1 : 0x0) & ((v20972 == 1) ? 0x1 : 0x0)))
  t275 = concat(extract<63:8>(v20889), ((v20985 == 1) ? 0x1 : 0x0))
  t276 = concat(extract<63:8>(v20889), (((v20985 == 1) ? 0x1 : 0x0) | (((v20863 == 1) ? 0x1 : 0x0) & ((v20972 == 1) ? 0x1 : 0x0))))
  t277 = zext<?>(v21000)
  t278 = zext<?>(v21009)
  t279 = concat(extract<63:8>(v21010), ((v21023 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, ((((~(v20880) & ~(v20884)) == 1) ? 0x1 : 0x0) & ((v21023 == 1) ? 0x1 : 0x0)))
  t281 = concat(extract<63:8>(v21010), (((~(v21036) & ~(v21040)) == 1) ? 0x1 : 0x0))
  t282 = concat(extract<63:8>(v21010), ((((~(v21036) & ~(v21040)) == 1) ? 0x1 : 0x0) | ((((~(v20880) & ~(v20884)) == 1) ? 0x1 : 0x0) & ((v21023 == 1) ? 0x1 : 0x0))))
  t283 = concat(extract<63:8>(v20889), ((((v20985 == 1) ? 0x1 : 0x0) | (((v20863 == 1) ? 0x1 : 0x0) & ((v20972 == 1) ? 0x1 : 0x0))) + extract<7:0>(v20960)))
  t284 = concat(extract<63:8>(v20889), (((((v20985 == 1) ? 0x1 : 0x0) | (((v20863 == 1) ? 0x1 : 0x0) & ((v20972 == 1) ? 0x1 : 0x0))) + extract<7:0>(v20960)) - (((((~(v21036) & ~(v21040)) == 1) ? 0x1 : 0x0) | ((((~(v20880) & ~(v20884)) == 1) ? 0x1 : 0x0) & ((v21023 == 1) ? 0x1 : 0x0))) + zext<?>(v21059))))
  t285 = concat(extract<63:8>(v20889), ((((((v20985 == 1) ? 0x1 : 0x0) | (((v20863 == 1) ? 0x1 : 0x0) & ((v20972 == 1) ? 0x1 : 0x0))) + extract<7:0>(v20960)) - (((((~(v21036) & ~(v21040)) == 1) ? 0x1 : 0x0) | ((((~(v20880) & ~(v20884)) == 1) ? 0x1 : 0x0) & ((v21023 == 1) ? 0x1 : 0x0))) + zext<?>(v21059))) + 0x8))
  t286 = zext<?>(v21078)
  t287 = (v21079 << 0x3c)
  t288 = (v20931 & v21088)
  t289 = (v21099 + v21081)
  t290 = (v21180 * v21188)
  t291 = -(v21194)
  t292 = (v21208 + v21242)
  t293 = (v21242 + v21194)
  t294 = -(v21254)
  t295 = (v21326 | v21188)
  t296 = (v21333 | v16607)
  t297 = (v21349 | v21214)
  t298 = (v21356 | v21210)
  t299 = (v21316 * v21363)
  t300 = (v21370 + v17027)
  t301 = -(v20756)
  t302 = (v21776 * v21340)
  t303 = (v21778 + v21753)
  t304 = (v21782 - v21778)
  t305 = (v21768 - v21778)
  t306 = (v21790 + v21810)
  t307 = (v21800 - v21810)
  t308 = (v21879 * v21340)
  t309 = (v21887 + v21864)
  t310 = -(v21891)
  t311 = (v21915 - v21891)
  t312 = (v21891 + v21907)
  t313 = (v21922 - v21907)
  t314 = (v21940 - v21930)
  t315 = (v21972 + v21964)
  t316 = (v22011 - v22015)
  t317 = (v22025 + v22017)
  t318 = (v22041 - v22015)
  t319 = (v22096 - v22009)
  t320 = (v22098 - v16820)
  t321 = (v22114 + v22106)
  t322 = (v22116 * v21363)
  t323 = (v22124 + v16850)
  t324 = (v22286 - v22009)
  t325 = (v22288 - v21123)
  t326 = (v22306 + v22304)
  t327 = (v22316 | v18747)
  t328 = (v22318 | v18707)
  t329 = concat(0x76206a35fbbbbf, ((v22369 == 0) ? 0x1 : 0x0))
  t330 = concat(0x76206a35fbbbbf, (((v22369 == 0) ? 0x1 : 0x0) & 0xe8))
  t331 = zext<?>(v22388)
  t332 = zext<?>(v22393)
  t333 = (v22394 | v22342)
  t334 = (v22401 * v22308)
  t335 = (v22408 + v21153)
  t336 = (v22433 - v22431)
  t337 = (v22435 + v22422)
  t338 = (v22451 + v22443)
  t339 = (v22465 * v22431)
  t340 = (v22467 - v22461)
  t341 = (v22479 + v22461)
  t342 = (v22431 + v22483)
  t343 = -(v22483)
  t344 = zext<?>(v22532)
  t345 = zext<?>(v22552)
  t346 = zext<?>(v22581)
  t347 = zext<?>(v22589)
  t348 = zext<?>(v22616)
  t349 = zext<?>(v22624)
  t350 = zext<?>(v22632)
  t351 = (v22637 * v22633)
  t352 = (v22654 * v22633)
  t353 = zext<?>(v22717)
  t354 = zext<?>(v22722)
  t355 = zext<?>(v22730)
  t356 = zext<?>(v22733)
  t357 = zext<?>(v22741)
  t358 = zext<?>(v22750)
  t359 = zext<?>(v22753)
  t360 = zext<?>(v22761)
  t361 = zext<?>(v22770)
  t362 = zext<?>(v22773)
  t363 = zext<?>(v22782)
  t364 = (v22790 >> 0x1b)
  t365 = zext<?>(v22799)
  t366 = zext<?>(v22802)
  t367 = (v22810 >> 0x1a)
  t368 = zext<?>(v22819)
  t369 = concat(0x0, (((~(v22836) & ~(v22840)) == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v22869)
  t371 = zext<?>(v22880)
  t372 = zext<?>(v22889)
  t373 = (v22890 << 0x1b)
  t374 = (v22783 | v22900)
  t375 = zext<?>(v22916)
  t376 = zext<?>(v22924)
  t377 = (v22932 >> 0x36)
  t378 = (v22715 >> 0x35)
  t379 = zext<?>(v22948)
  t380 = zext<?>(v22956)
  t381 = zext<?>(v22965)
  t382 = concat(0x0, ((v22986 == 1) ? 0x1 : 0x0))
  t383 = zext<?>(v22990)
  t384 = concat(0x0, (((~(v23007) & ~(v23011)) == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v23015)
  t386 = zext<?>(v23023)
  t387 = concat(extract<63:16>(v22934), (extract<15:0>(v22934) + zext<?>(v23033)))
  t388 = zext<?>(v23227)
  t389 = (v22907 & v23236)
  t390 = zext<?>(v23245)
  t391 = (v23246 << 0x36)
  t392 = (v23238 + v23254)
  t393 = (v23261 + v22696)
  t394 = (v23269 * v20130)
  t395 = (v23283 - v23281)
  t396 = (v23293 - v23281)
  t397 = (v23295 + v22656)
  t398 = (v23303 - v23313)
  t399 = (v23329 + v23277)
  t400 = (v23337 + v23313)
  t401 = (v23345 + v23325)
  t402 = (v23372 + v19001)
  t403 = (v23374 * v23382)
  t404 = (v23388 - v23384)
  t405 = (v23398 + v23390)
  t406 = (v23410 + v23384)
  t407 = (v23422 - v23414)
  t408 = (v23438 - v23414)
  t409 = (v23458 + v23456)
  t410 = (v23414 + v14233)
  t411 = (v23484 + v23476)
  t412 = (v23557 * v23382)
  t413 = (v23547 - v23565)
  t414 = (v23577 + v23569)
  t415 = (v23569 - v23587)
  t416 = (v23599 + v23591)
  t417 = (v23591 - v23609)
  t418 = (v23621 + v23613)
  t419 = (v23643 + v23635)
  t420 = (v23665 + v23565)
  t421 = (v23673 + v23587)
  t422 = (v23681 + v23609)
  t423 = (v23713 + v23705)
  t424 = (v23715 + v23041)
  t425 = extract<63:56>(v2048)
  t426 = extract<55:48>(v2048)
  t427 = extract<47:40>(v2048)
  t428 = extract<39:32>(v2048)
  t429 = extract<31:24>(v2048)
  t430 = extract<23:16>(v2048)
  t431 = extract<15:8>(v2048)
  t432 = extract<63:56>(v2050)
  t433 = extract<55:48>(v2050)
  t434 = extract<47:40>(v2050)
  t435 = extract<39:32>(v2050)
  t436 = extract<31:24>(v2050)
  t437 = extract<23:16>(v2050)
  t438 = extract<15:8>(v2050)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2058)
  t447 = extract<55:48>(v2058)
  t448 = extract<47:40>(v2058)
  t449 = extract<39:32>(v2058)
  t450 = extract<31:24>(v2058)
  t451 = extract<23:16>(v2058)
  t452 = extract<15:8>(v2058)
  t453 = extract<63:56>(v2056)
  t454 = extract<55:48>(v2056)
  t455 = extract<47:40>(v2056)
  t456 = extract<39:32>(v2056)
  t457 = extract<31:24>(v2056)
  t458 = extract<23:16>(v2056)
  t459 = extract<15:8>(v2056)
  t460 = extract<63:56>(v2051)
  t461 = extract<55:48>(v2051)
  t462 = extract<47:40>(v2051)
  t463 = extract<39:32>(v2051)
  t464 = extract<31:24>(v2051)
  t465 = extract<23:16>(v2051)
  t466 = extract<15:8>(v2051)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2055)
  t475 = extract<55:48>(v2055)
  t476 = extract<47:40>(v2055)
  t477 = extract<39:32>(v2055)
  t478 = extract<31:24>(v2055)
  t479 = extract<23:16>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2403)
  t489 = extract<55:48>(v2403)
  t490 = extract<47:40>(v2403)
  t491 = extract<39:32>(v2403)
  t492 = extract<31:24>(v2403)
  t493 = extract<23:16>(v2403)
  t494 = extract<15:8>(v2403)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2049)
  t503 = extract<55:48>(v2049)
  t504 = extract<47:40>(v2049)
  t505 = extract<39:32>(v2049)
  t506 = extract<31:24>(v2049)
  t507 = extract<23:16>(v2049)
  t508 = extract<15:8>(v2049)
  t509 = extract<63:56>(v2818)
  t510 = extract<55:48>(v2818)
  t511 = extract<47:40>(v2818)
  t512 = extract<39:32>(v2818)
  t513 = extract<31:24>(v2818)
  t514 = extract<23:16>(v2818)
  t515 = extract<15:8>(v2818)
  t516 = extract<63:56>(v2831)
  t517 = extract<55:48>(v2831)
  t518 = extract<47:40>(v2831)
  t519 = extract<39:32>(v2831)
  t520 = extract<31:24>(v2831)
  t521 = extract<23:16>(v2831)
  t522 = extract<15:8>(v2831)
  t523 = extract<63:56>(v2965)
  t524 = extract<55:48>(v2965)
  t525 = extract<47:40>(v2965)
  t526 = extract<39:32>(v2965)
  t527 = extract<31:24>(v2965)
  t528 = extract<23:16>(v2965)
  t529 = extract<15:8>(v2965)
  t530 = extract<63:56>(v2997)
  t531 = extract<55:48>(v2997)
  t532 = extract<47:40>(v2997)
  t533 = extract<39:32>(v2997)
  t534 = extract<31:24>(v2997)
  t535 = extract<23:16>(v2997)
  t536 = extract<15:8>(v2997)
  t537 = extract<63:56>(v3023)
  t538 = extract<55:48>(v3023)
  t539 = extract<47:40>(v3023)
  t540 = extract<39:32>(v3023)
  t541 = extract<31:24>(v3023)
  t542 = extract<23:16>(v3023)
  t543 = extract<15:8>(v3023)
  t544 = extract<63:56>(v3036)
  t545 = extract<55:48>(v3036)
  t546 = extract<47:40>(v3036)
  t547 = extract<39:32>(v3036)
  t548 = extract<31:24>(v3036)
  t549 = extract<23:16>(v3036)
  t550 = extract<15:8>(v3036)
  t551 = extract<63:56>(v3049)
  t552 = extract<55:48>(v3049)
  t553 = extract<47:40>(v3049)
  t554 = extract<39:32>(v3049)
  t555 = extract<31:24>(v3049)
  t556 = extract<23:16>(v3049)
  t557 = extract<15:8>(v3049)
  t558 = extract<63:56>(v3075)
  t559 = extract<55:48>(v3075)
  t560 = extract<47:40>(v3075)
  t561 = extract<39:32>(v3075)
  t562 = extract<31:24>(v3075)
  t563 = extract<23:16>(v3075)
  t564 = extract<15:8>(v3075)
  t565 = extract<63:56>(v3088)
  t566 = extract<55:48>(v3088)
  t567 = extract<47:40>(v3088)
  t568 = extract<39:32>(v3088)
  t569 = extract<31:24>(v3088)
  t570 = extract<23:16>(v3088)
  t571 = extract<15:8>(v3088)
  t572 = extract<31:0>(v4818)
  t573 = (v4824 & 0xfffff)
  t574 = (v4827 + v4827)
  t575 = (extract<31:0>(v4885) & 0xfffff)
  t576 = extract<31:0>(v4900)
  t577 = (v4907 & 0x1)
  t578 = extract<31:0>((v4911 + (v4893 * 0x2)))
  t579 = (extract<31:0>(v4900) & 0xe00000)
  t580 = (v4921 | v4918)
  t581 = (v4857 - v4836)
  t582 = (v4929 + zext<?>(v4948))
  t583 = (v4876 - v4857)
  t584 = ((v4954 + extract<31:0>(v4939)) + zext<?>(v4965))
  t585 = extract<63:56>(v6848)
  t586 = extract<55:48>(v6848)
  t587 = extract<47:40>(v6848)
  t588 = extract<39:32>(v6848)
  t589 = extract<31:24>(v6848)
  t590 = extract<23:16>(v6848)
  t591 = extract<15:8>(v6848)
  t592 = extract<63:56>(v6919)
  t593 = extract<55:48>(v6919)
  t594 = extract<47:40>(v6919)
  t595 = extract<39:32>(v6919)
  t596 = extract<31:24>(v6919)
  t597 = extract<23:16>(v6919)
  t598 = extract<15:8>(v6919)
  t599 = extract<63:56>(v7021)
  t600 = extract<55:48>(v7021)
  t601 = extract<47:40>(v7021)
  t602 = extract<39:32>(v7021)
  t603 = extract<31:24>(v7021)
  t604 = extract<23:16>(v7021)
  t605 = extract<15:8>(v7021)
  t606 = extract<63:56>(v7056)
  t607 = extract<55:48>(v7056)
  t608 = extract<47:40>(v7056)
  t609 = extract<39:32>(v7056)
  t610 = extract<31:24>(v7056)
  t611 = extract<23:16>(v7056)
  t612 = extract<15:8>(v7056)
  t613 = extract<63:56>(v7190)
  t614 = extract<55:48>(v7190)
  t615 = extract<47:40>(v7190)
  t616 = extract<39:32>(v7190)
  t617 = extract<31:24>(v7190)
  t618 = extract<23:16>(v7190)
  t619 = extract<15:8>(v7190)
  t620 = extract<63:56>(v7262)
  t621 = extract<55:48>(v7262)
  t622 = extract<47:40>(v7262)
  t623 = extract<39:32>(v7262)
  t624 = extract<31:24>(v7262)
  t625 = extract<23:16>(v7262)
  t626 = extract<15:8>(v7262)
  t627 = extract<63:56>(v7544)
  t628 = extract<55:48>(v7544)
  t629 = extract<47:40>(v7544)
  t630 = extract<39:32>(v7544)
  t631 = extract<31:24>(v7544)
  t632 = extract<23:16>(v7544)
  t633 = extract<15:8>(v7544)
  t634 = extract<63:56>(v8390)
  t635 = extract<55:48>(v8390)
  t636 = extract<47:40>(v8390)
  t637 = extract<39:32>(v8390)
  t638 = extract<31:24>(v8390)
  t639 = extract<23:16>(v8390)
  t640 = extract<15:8>(v8390)
  t641 = extract<63:56>(v8416)
  t642 = extract<55:48>(v8416)
  t643 = extract<47:40>(v8416)
  t644 = extract<39:32>(v8416)
  t645 = extract<31:24>(v8416)
  t646 = extract<23:16>(v8416)
  t647 = extract<15:8>(v8416)
  t648 = extract<63:56>(v8455)
  t649 = extract<55:48>(v8455)
  t650 = extract<47:40>(v8455)
  t651 = extract<39:32>(v8455)
  t652 = extract<31:24>(v8455)
  t653 = extract<23:16>(v8455)
  t654 = extract<15:8>(v8455)
  t655 = extract<63:56>(v8468)
  t656 = extract<55:48>(v8468)
  t657 = extract<47:40>(v8468)
  t658 = extract<39:32>(v8468)
  t659 = extract<31:24>(v8468)
  t660 = extract<23:16>(v8468)
  t661 = extract<15:8>(v8468)
  t662 = (v11032 - v11039)
  t663 = extract<63:56>(v11124)
  t664 = extract<55:48>(v11124)
  t665 = extract<47:40>(v11124)
  t666 = extract<39:32>(v11124)
  t667 = extract<31:24>(v11124)
  t668 = extract<23:16>(v11124)
  t669 = extract<15:8>(v11124)
  t670 = extract<63:56>(v13111)
  t671 = extract<55:48>(v13111)
  t672 = extract<47:40>(v13111)
  t673 = extract<39:32>(v13111)
  t674 = extract<31:24>(v13111)
  t675 = extract<23:16>(v13111)
  t676 = extract<15:8>(v13111)
  t677 = extract<63:56>(v13317)
  t678 = extract<55:48>(v13317)
  t679 = extract<47:40>(v13317)
  t680 = extract<39:32>(v13317)
  t681 = extract<31:24>(v13317)
  t682 = extract<23:16>(v13317)
  t683 = extract<15:8>(v13317)
  t684 = extract<63:56>(v14044)
  t685 = extract<55:48>(v14044)
  t686 = extract<47:40>(v14044)
  t687 = extract<39:32>(v14044)
  t688 = extract<31:24>(v14044)
  t689 = extract<23:16>(v14044)
  t690 = extract<15:8>(v14044)
  t691 = extract<63:56>(v14307)
  t692 = extract<55:48>(v14307)
  t693 = extract<47:40>(v14307)
  t694 = extract<39:32>(v14307)
  t695 = extract<31:24>(v14307)
  t696 = extract<23:16>(v14307)
  t697 = extract<15:8>(v14307)
  t698 = extract<63:56>(v14320)
  t699 = extract<55:48>(v14320)
  t700 = extract<47:40>(v14320)
  t701 = extract<39:32>(v14320)
  t702 = extract<31:24>(v14320)
  t703 = extract<23:16>(v14320)
  t704 = extract<15:8>(v14320)
  t705 = extract<63:56>(v14372)
  t706 = extract<55:48>(v14372)
  t707 = extract<47:40>(v14372)
  t708 = extract<39:32>(v14372)
  t709 = extract<31:24>(v14372)
  t710 = extract<23:16>(v14372)
  t711 = extract<15:8>(v14372)
  t712 = extract<63:56>(v14385)
  t713 = extract<55:48>(v14385)
  t714 = extract<47:40>(v14385)
  t715 = extract<39:32>(v14385)
  t716 = extract<31:24>(v14385)
  t717 = extract<23:16>(v14385)
  t718 = extract<15:8>(v14385)
  t719 = extract<63:56>(v14411)
  t720 = extract<55:48>(v14411)
  t721 = extract<47:40>(v14411)
  t722 = extract<39:32>(v14411)
  t723 = extract<31:24>(v14411)
  t724 = extract<23:16>(v14411)
  t725 = extract<15:8>(v14411)
  t726 = extract<63:56>(v14437)
  t727 = extract<55:48>(v14437)
  t728 = extract<47:40>(v14437)
  t729 = extract<39:32>(v14437)
  t730 = extract<31:24>(v14437)
  t731 = extract<23:16>(v14437)
  t732 = extract<15:8>(v14437)
  t733 = extract<63:56>(v14450)
  t734 = extract<55:48>(v14450)
  t735 = extract<47:40>(v14450)
  t736 = extract<39:32>(v14450)
  t737 = extract<31:24>(v14450)
  t738 = extract<23:16>(v14450)
  t739 = extract<15:8>(v14450)
  t740 = extract<63:56>(v14463)
  t741 = extract<55:48>(v14463)
  t742 = extract<47:40>(v14463)
  t743 = extract<39:32>(v14463)
  t744 = extract<31:24>(v14463)
  t745 = extract<23:16>(v14463)
  t746 = extract<15:8>(v14463)
  t747 = extract<63:56>(v14849)
  t748 = extract<55:48>(v14849)
  t749 = extract<47:40>(v14849)
  t750 = extract<39:32>(v14849)
  t751 = extract<31:24>(v14849)
  t752 = extract<23:16>(v14849)
  t753 = extract<15:8>(v14849)
  t754 = extract<63:56>(v14895)
  t755 = extract<55:48>(v14895)
  t756 = extract<47:40>(v14895)
  t757 = extract<39:32>(v14895)
  t758 = extract<31:24>(v14895)
  t759 = extract<23:16>(v14895)
  t760 = extract<15:8>(v14895)
  t761 = extract<63:56>(v14939)
  t762 = extract<55:48>(v14939)
  t763 = extract<47:40>(v14939)
  t764 = extract<39:32>(v14939)
  t765 = extract<31:24>(v14939)
  t766 = extract<23:16>(v14939)
  t767 = extract<15:8>(v14939)
  t768 = extract<63:56>(v15038)
  t769 = extract<55:48>(v15038)
  t770 = extract<47:40>(v15038)
  t771 = extract<39:32>(v15038)
  t772 = extract<31:24>(v15038)
  t773 = extract<23:16>(v15038)
  t774 = extract<15:8>(v15038)
  t775 = extract<63:56>(v15082)
  t776 = extract<55:48>(v15082)
  t777 = extract<47:40>(v15082)
  t778 = extract<39:32>(v15082)
  t779 = extract<31:24>(v15082)
  t780 = extract<23:16>(v15082)
  t781 = extract<15:8>(v15082)
  t782 = extract<63:56>(v15126)
  t783 = extract<55:48>(v15126)
  t784 = extract<47:40>(v15126)
  t785 = extract<39:32>(v15126)
  t786 = extract<31:24>(v15126)
  t787 = extract<23:16>(v15126)
  t788 = extract<15:8>(v15126)
  t789 = extract<63:56>(v15170)
  t790 = extract<55:48>(v15170)
  t791 = extract<47:40>(v15170)
  t792 = extract<39:32>(v15170)
  t793 = extract<31:24>(v15170)
  t794 = extract<23:16>(v15170)
  t795 = extract<15:8>(v15170)
  t796 = (extract<31:0>(v14463) * 0x67ec80a9)
  t797 = (v15624 & 0x3fff)
  t798 = extract<63:56>(v15625)
  t799 = extract<55:48>(v15625)
  t800 = extract<47:40>(v15625)
  t801 = extract<39:32>(v15625)
  t802 = extract<31:24>(v15624)
  t803 = extract<23:16>(v15624)
  t804 = extract<15:8>(v15624)
  t805 = (v15624 >> 0xe)
  t806 = (v15725 & 0x3fff)
  t807 = (0x3fff & v15725)
  t808 = (v15725 << 0xe)
  t809 = (v15828 | v15695)
  t810 = (v15624 >> 0x1c)
  t811 = extract<7:0>(v15853)
  t812 = zext<?>(v15990)
  t813 = (v15991 << 0x1c)
  t814 = (v15836 & 0xfffffff)
  t815 = (v16002 | v15994)
  t816 = (0xaa5bba99 - v16010)
  t817 = (v16027 + 0x25a51fb3)
  t818 = extract<31:24>(v16010)
  t819 = extract<23:16>(v16010)
  t820 = extract<15:8>(v16010)
  t821 = extract<63:56>(v18707)
  t822 = extract<55:48>(v18707)
  t823 = extract<47:40>(v18707)
  t824 = extract<39:32>(v18707)
  t825 = extract<31:24>(v18707)
  t826 = extract<23:16>(v18707)
  t827 = extract<15:8>(v18707)
  t828 = extract<63:56>(v18747)
  t829 = extract<55:48>(v18747)
  t830 = extract<47:40>(v18747)
  t831 = extract<39:32>(v18747)
  t832 = extract<31:24>(v18747)
  t833 = extract<23:16>(v18747)
  t834 = extract<15:8>(v18747)
  t835 = extract<63:56>(v18907)
  t836 = extract<55:48>(v18907)
  t837 = extract<47:40>(v18907)
  t838 = extract<39:32>(v18907)
  t839 = extract<31:24>(v18907)
  t840 = extract<23:16>(v18907)
  t841 = extract<15:8>(v18907)
  t842 = (0x1 & ((v18827 == 1) ? 0x1 : 0x0))
  t843 = zext<?>(v18927)
  t844 = (extract<31:0>(v18925) & v18928)
  t845 = extract<63:56>(v18972)
  t846 = extract<55:48>(v18972)
  t847 = extract<47:40>(v18972)
  t848 = extract<39:32>(v18972)
  t849 = extract<31:24>(v18971)
  t850 = extract<23:16>(v18971)
  t851 = extract<15:8>(v18971)
  t852 = extract<63:56>(v19001)
  t853 = extract<55:48>(v19001)
  t854 = extract<47:40>(v19001)
  t855 = extract<39:32>(v19001)
  t856 = extract<31:24>(v19001)
  t857 = extract<23:16>(v19001)
  t858 = extract<15:8>(v19001)
  t859 = extract<63:56>(v20009)
  t860 = extract<55:48>(v20009)
  t861 = extract<47:40>(v20009)
  t862 = extract<39:32>(v20009)
  t863 = extract<31:24>(v20009)
  t864 = extract<23:16>(v20009)
  t865 = extract<15:8>(v20009)
  t866 = extract<63:56>(v20130)
  t867 = extract<55:48>(v20130)
  t868 = extract<47:40>(v20130)
  t869 = extract<39:32>(v20130)
  t870 = extract<31:24>(v20130)
  t871 = extract<23:16>(v20130)
  t872 = extract<15:8>(v20130)
  t873 = extract<63:56>(v20737)
  t874 = extract<55:48>(v20737)
  t875 = extract<47:40>(v20737)
  t876 = extract<39:32>(v20737)
  t877 = extract<31:24>(v20737)
  t878 = extract<23:16>(v20737)
  t879 = extract<15:8>(v20737)
  t880 = extract<31:0>(v20756)
  t881 = (v20758 & 0x1cd5876b)
  t882 = (v20761 + v20761)
  t883 = extract<31:0>((v20756 + v20778))
  t884 = (v20780 & 0x3fffffff)
  t885 = -(v20769)
  t886 = (v20793 + extract<31:0>(v20756))
  t887 = (v20802 + 0x3cd5876b)
  t888 = (v20811 & 0x3fffffff)
  t889 = (extract<31:0>(v20839) & 0x32a91127)
  t890 = (v20785 - 0x3cd5876b)
  t891 = (v20820 - v20785)
  t892 = (extract<31:0>(v20830) + extract<31:0>(v20869))
  t893 = extract<31:0>((v20889 + v20897))
  t894 = (v20899 - v20846)
  t895 = (v20904 - extract<31:0>(v20886))
  t896 = (v20899 & 0x3fffffff)
  t897 = (v20913 & 0x3fffffff)
  t898 = (v20888 & 0x3fffffff)
  t899 = (v20940 - 0x39548893)
  t900 = (v20846 + extract<31:0>(v20886))
  t901 = -(v21000)
  t902 = (v21009 & 0x3fffffff)
  t903 = (v20948 - v20940)
  t904 = ((((((v20985 == 1) ? 0x1 : 0x0) | (((v20863 == 1) ? 0x1 : 0x0) & ((v20972 == 1) ? 0x1 : 0x0))) + extract<7:0>(v20960)) - (((((~(v21036) & ~(v21040)) == 1) ? 0x1 : 0x0) | ((((~(v20880) & ~(v20884)) == 1) ? 0x1 : 0x0) & ((v21023 == 1) ? 0x1 : 0x0))) + zext<?>(v21059))) + 0x8)
  t905 = zext<?>(v21077)
  t906 = extract<63:56>(v21285)
  t907 = extract<55:48>(v21285)
  t908 = extract<47:40>(v21285)
  t909 = extract<39:32>(v21285)
  t910 = extract<31:24>(v21285)
  t911 = extract<23:16>(v21285)
  t912 = extract<15:8>(v21285)
  t913 = extract<63:56>(v21374)
  t914 = extract<55:48>(v21374)
  t915 = extract<47:40>(v21374)
  t916 = extract<39:32>(v21374)
  t917 = extract<31:24>(v21374)
  t918 = extract<23:16>(v21374)
  t919 = extract<15:8>(v21374)
  t920 = extract<63:56>(v21489)
  t921 = extract<55:48>(v21489)
  t922 = extract<47:40>(v21489)
  t923 = extract<39:32>(v21489)
  t924 = extract<31:24>(v21489)
  t925 = extract<23:16>(v21489)
  t926 = extract<15:8>(v21489)
  t927 = extract<63:56>(v21834)
  t928 = extract<55:48>(v21834)
  t929 = extract<47:40>(v21834)
  t930 = extract<39:32>(v21834)
  t931 = extract<31:24>(v21834)
  t932 = extract<23:16>(v21834)
  t933 = extract<15:8>(v21834)
  t934 = extract<63:56>(v21988)
  t935 = extract<55:48>(v21988)
  t936 = extract<47:40>(v21988)
  t937 = extract<39:32>(v21988)
  t938 = extract<31:24>(v21988)
  t939 = extract<23:16>(v21988)
  t940 = extract<15:8>(v21988)
  t941 = extract<63:56>(v22077)
  t942 = extract<55:48>(v22077)
  t943 = extract<47:40>(v22077)
  t944 = extract<39:32>(v22077)
  t945 = extract<31:24>(v22077)
  t946 = extract<23:16>(v22077)
  t947 = extract<15:8>(v22077)
  t948 = extract<63:56>(v22128)
  t949 = extract<55:48>(v22128)
  t950 = extract<47:40>(v22128)
  t951 = extract<39:32>(v22128)
  t952 = extract<31:24>(v22128)
  t953 = extract<23:16>(v22128)
  t954 = extract<15:8>(v22128)
  t955 = (((v22369 == 0) ? 0x1 : 0x0) & 0xe8)
  t956 = zext<?>(v22387)
  t957 = (v22388 | 0x1)
  t958 = (v15624 << 0x1f)
  t959 = (v22532 ^ v15624)
  t960 = (v22552 >> 0x3)
  t961 = (v22581 ^ v22552)
  t962 = (v22589 << 0x17)
  t963 = (v22616 ^ v22589)
  t964 = extract<63:56>(v22639)
  t965 = extract<55:48>(v22639)
  t966 = extract<47:40>(v22639)
  t967 = extract<39:32>(v22639)
  t968 = extract<31:24>(v22639)
  t969 = extract<23:16>(v22639)
  t970 = extract<15:8>(v22639)
  t971 = extract<63:56>(v22656)
  t972 = extract<55:48>(v22656)
  t973 = extract<47:40>(v22656)
  t974 = extract<39:32>(v22656)
  t975 = extract<31:24>(v22656)
  t976 = extract<23:16>(v22656)
  t977 = extract<15:8>(v22656)
  t978 = extract<63:56>(v22673)
  t979 = extract<55:48>(v22673)
  t980 = extract<47:40>(v22673)
  t981 = extract<39:32>(v22673)
  t982 = extract<31:24>(v22673)
  t983 = extract<23:16>(v22673)
  t984 = extract<15:8>(v22673)
  t985 = extract<63:56>(v22696)
  t986 = extract<55:48>(v22696)
  t987 = extract<47:40>(v22696)
  t988 = extract<39:32>(v22696)
  t989 = extract<31:24>(v22696)
  t990 = extract<23:16>(v22696)
  t991 = extract<15:8>(v22696)
  t992 = extract<31:0>(v22715)
  t993 = (v22717 & 0x7ffffff)
  t994 = (v22730 & 0x302491d)
  t995 = (v22733 + v22733)
  t996 = extract<31:0>((0x702491d + v22715))
  t997 = (v22750 & 0x7ffffff)
  t998 = -(v22741)
  t999 = extract<31:0>((v22715 + v22762))
  t1000 = (v22770 + 0x702491d)
  t1001 = (v22773 & 0x7ffffff)
  t1002 = extract<31:0>(v22792)
  t1003 = (v22799 & 0x7ffffff)
  t1004 = (extract<31:0>(v22812) & 0x30cd1f5)
  t1005 = (v22782 - v22753)
  t1006 = (v22753 - v22722)
  t1007 = ((extract<31:0>(v22792) + 0x18668fa) + zext<?>(v22863))
  t1008 = (v22869 - v22819)
  t1009 = (v22880 - extract<31:0>(v22842))
  t1010 = (v22889 & 0x7ffffff)
  t1011 = (v22869 & 0x7ffffff)
  t1012 = (extract<31:0>(v22941) & 0x350)
  t1013 = (v22819 + extract<31:0>(v22842))
  t1014 = -(v22956)
  t1015 = (v22965 & 0x7ffffff)
  t1016 = (extract<31:0>(v22988) & extract<31:0>(v22842))
  t1017 = (v22916 - v22924)
  t1018 = (extract<31:0>(v23013) | v22990)
  t1019 = (v23015 | v22948)
  t1020 = (v22924 - v22802)
  t1021 = extract<63:56>(v23041)
  t1022 = extract<55:48>(v23041)
  t1023 = extract<47:40>(v23041)
  t1024 = extract<39:32>(v23041)
  t1025 = extract<31:24>(v23041)
  t1026 = extract<23:16>(v23041)
  t1027 = extract<15:8>(v23041)
  t1028 = extract<63:56>(v23054)
  t1029 = extract<55:48>(v23054)
  t1030 = extract<47:40>(v23054)
  t1031 = extract<39:32>(v23054)
  t1032 = extract<31:24>(v23054)
  t1033 = extract<23:16>(v23054)
  t1034 = extract<15:8>(v23054)
  t1035 = extract<63:56>(v23067)
  t1036 = extract<55:48>(v23067)
  t1037 = extract<47:40>(v23067)
  t1038 = extract<39:32>(v23067)
  t1039 = extract<31:24>(v23067)
  t1040 = extract<23:16>(v23067)
  t1041 = extract<15:8>(v23067)
  t1042 = extract<63:56>(v23080)
  t1043 = extract<55:48>(v23080)
  t1044 = extract<47:40>(v23080)
  t1045 = extract<39:32>(v23080)
  t1046 = extract<31:24>(v23080)
  t1047 = extract<23:16>(v23080)
  t1048 = extract<15:8>(v23080)
  t1049 = extract<63:56>(v23093)
  t1050 = extract<55:48>(v23093)
  t1051 = extract<47:40>(v23093)
  t1052 = extract<39:32>(v23093)
  t1053 = extract<31:24>(v23093)
  t1054 = extract<23:16>(v23093)
  t1055 = extract<15:8>(v23093)
  t1056 = extract<63:56>(v23119)
  t1057 = extract<55:48>(v23119)
  t1058 = extract<47:40>(v23119)
  t1059 = extract<39:32>(v23119)
  t1060 = extract<31:24>(v23119)
  t1061 = extract<23:16>(v23119)
  t1062 = extract<15:8>(v23119)
  t1063 = extract<63:56>(v23132)
  t1064 = extract<55:48>(v23132)
  t1065 = extract<47:40>(v23132)
  t1066 = extract<39:32>(v23132)
  t1067 = extract<31:24>(v23132)
  t1068 = extract<23:16>(v23132)
  t1069 = extract<15:8>(v23132)
  t1070 = extract<63:56>(v23145)
  t1071 = extract<55:48>(v23145)
  t1072 = extract<47:40>(v23145)
  t1073 = extract<39:32>(v23145)
  t1074 = extract<31:24>(v23145)
  t1075 = extract<23:16>(v23145)
  t1076 = extract<15:8>(v23145)
  t1077 = extract<63:56>(v23158)
  t1078 = extract<55:48>(v23158)
  t1079 = extract<47:40>(v23158)
  t1080 = extract<39:32>(v23158)
  t1081 = extract<31:24>(v23158)
  t1082 = extract<23:16>(v23158)
  t1083 = extract<15:8>(v23158)
  t1084 = extract<63:56>(v22412)
  t1085 = extract<55:48>(v22412)
  t1086 = extract<47:40>(v22412)
  t1087 = extract<39:32>(v22412)
  t1088 = extract<31:24>(v22412)
  t1089 = extract<23:16>(v22412)
  t1090 = extract<15:8>(v22412)
  t1091 = extract<63:56>(v22544)
  t1092 = extract<55:48>(v22544)
  t1093 = extract<47:40>(v22544)
  t1094 = extract<39:32>(v22544)
  t1095 = extract<31:24>(v22544)
  t1096 = extract<23:16>(v22544)
  t1097 = extract<15:8>(v22544)
  t1098 = (extract<31:0>(v23208) - v23023)
  t1099 = (v23227 + 0x1a8)
  t1100 = extract<63:56>(v23353)
  t1101 = extract<55:48>(v23353)
  t1102 = extract<47:40>(v23353)
  t1103 = extract<39:32>(v23353)
  t1104 = extract<31:24>(v23353)
  t1105 = extract<23:16>(v23353)
  t1106 = extract<15:8>(v23353)
  t1107 = extract<63:56>(v23500)
  t1108 = extract<55:48>(v23500)
  t1109 = extract<47:40>(v23500)
  t1110 = extract<39:32>(v23500)
  t1111 = extract<31:24>(v23500)
  t1112 = extract<23:16>(v23500)
  t1113 = extract<15:8>(v23500)
  t1114 = extract<63:56>(v23739)
  t1115 = extract<55:48>(v23739)
  t1116 = extract<47:40>(v23739)
  t1117 = extract<39:32>(v23739)
  t1118 = extract<31:24>(v23739)
  t1119 = extract<23:16>(v23739)
  t1120 = extract<15:8>(v23739)
  t1121 = extract<63:56>(v23766)
  t1122 = extract<55:48>(v23766)
  t1123 = extract<47:40>(v23766)
  t1124 = extract<39:32>(v23766)
  t1125 = extract<31:24>(v23766)
  t1126 = extract<23:16>(v23766)
  t1127 = extract<15:8>(v23766)
  t1128 = extract<63:56>(v23779)
  t1129 = extract<55:48>(v23779)
  t1130 = extract<47:40>(v23779)
  t1131 = extract<39:32>(v23779)
  t1132 = extract<31:24>(v23779)
  t1133 = extract<23:16>(v23779)
  t1134 = extract<15:8>(v23779)
  t1135 = extract<63:56>(v23792)
  t1136 = extract<55:48>(v23792)
  t1137 = extract<47:40>(v23792)
  t1138 = extract<39:32>(v23792)
  t1139 = extract<31:24>(v23792)
  t1140 = extract<23:16>(v23792)
  t1141 = extract<15:8>(v23792)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418ffb0d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428ee3fd: mov rbp, rsp
    rbp = v2770;

    // 0x1428ee407: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1428ee41e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1428ee42a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1428ee436: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1428ee43e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1428ee46a: mov r13, rdi
    r13 = v2885;

    // 0x1428ee496: add rax, rdx
    rax = v2932;

    // 0x1428ee4a3: imul rcx, rsi
    rcx = t1;

    // 0x1428ee4a7: add rcx, qword ptr [r12 + 0x30]
    rcx = t2;

    // 0x1428ee4b3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1428ee4c2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428ee4d1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1428ee4e0: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1428ee4ef: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1428ee4fe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1428ee519: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1428ee528: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428ee55a: mov rdx, rdi
    rdx = v3116;

    // 0x1428ee55d: xor rdx, rax
    rdx = v3118;

    // 0x1428ee564: mov rcx, rdx
    rcx = v3129;

    // 0x1428ee56b: mov rsi, rdx
    rsi = v3129;

    // 0x1428ee572: shr rsi, cl
    rsi = v3144;

    // 0x1428ee586: mov rdx, rdi
    rdx = v3116;

    // 0x1428ee589: xor rdx, rax
    rdx = v3169;

    // 0x1428ee590: mov rcx, rdx
    rcx = v3180;

    // 0x1428ee597: mov r11, rdx
    r11 = v3180;

    // 0x1428ee5ee: mov rbx, rdi
    rbx = v3116;

    // 0x1428ee5f1: xor rbx, r11
    rbx = v3280;

    // 0x1428ee5f8: mov rcx, rbx
    rcx = v3291;

    // 0x1428ee5ff: mov r14, rbx
    r14 = v3291;

    // 0x1428ee632: mov r14, rdi
    r14 = v3116;

    // 0x1428ee635: xor r14, rbx
    r14 = v3362;

    // 0x1428ee63c: mov rcx, r14
    rcx = v3373;

    // 0x1428ee643: mov r15, r14
    r15 = v3373;

    // 0x1428ee64a: shr r15, cl
    r15 = v3388;

    // 0x1428ee68c: mov r11, rdi
    r11 = v3116;

    // 0x1428ee68f: xor r11, r9
    r11 = v3483;

    // 0x1428ee696: mov rcx, r11
    rcx = v3494;

    // 0x1428ee69d: mov rsi, r11
    rsi = v3494;

    // 0x1428ee6b4: mov rbx, rdi
    rbx = v3116;

    // 0x1428ee6b7: xor rbx, r11
    rbx = v3530;

    // 0x1428ee6be: mov rcx, rbx
    rcx = v3541;

    // 0x1428ee6c5: mov r14, rbx
    r14 = v3541;

    // 0x1428ee702: mov rbx, rdi
    rbx = v3116;

    // 0x1428ee705: xor rbx, r11
    rbx = v3621;

    // 0x1428ee70c: mov rcx, rbx
    rcx = v3632;

    // 0x1428ee713: mov r14, rbx
    r14 = v3632;

    // 0x1428ee727: mov r8, rsi
    r8 = v3570;

    // 0x1428ee751: mov r14, rdi
    r14 = v3116;

    // 0x1428ee754: xor r14, r11
    r14 = v3721;

    // 0x1428ee75b: mov rcx, r14
    rcx = v3732;

    // 0x1428ee762: mov r15, r14
    r15 = v3732;

    // 0x1428ee7ab: or rcx, r10
    rcx = v3470;

    // 0x1428ee7ae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3231;

    // 0x1428ee7b6: imul rcx, r11
    rcx = v3857;

    // 0x1428ee7ba: mov r14, qword ptr [rbp - 0x30]
    r14 = v2891;

    // 0x1428ee7c4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2844;

    // 0x1428ee7ce: mov r10, r13
    r10 = v2887;

    // 0x1428ee7d9: add rax, rdx
    rax = v3891;

    // 0x1428ee7f4: mov r13, qword ptr [rbp - 0x78]
    r13 = v2846;

    // 0x1428ee7fb: mov rax, r14
    rax = v3863;

    // 0x1428ee815: add r11, rcx
    r11 = v3963;

    // 0x1428ee81a: mov r10, rdx
    r10 = v3926;

    // 0x1428ee847: mov r12, rdi
    r12 = v3116;

    // 0x1428ee84a: xor r12, r15
    r12 = v4026;

    // 0x1428ee851: mov rcx, r12
    rcx = v4048;

    // 0x1428ee858: mov r14, r12
    r14 = v4048;

    // 0x1428ee878: mov r15, rdi
    r15 = v3116;

    // 0x1428ee87b: xor r15, rbx
    r15 = v4097;

    // 0x1428ee882: mov rcx, r15
    rcx = v4108;

    // 0x1428ee889: mov r12, r15
    r12 = v4108;

    // 0x1428ee8f2: mov r15, qword ptr [rbp - 0x30]
    r15 = v2891;

    // 0x1428ee8f6: mov rax, r15
    rax = v4258;

    // 0x1428ee909: mov r12, qword ptr [rbp - 0x18]
    r12 = v2887;

    // 0x1428ee911: mov r14, qword ptr [rbp - 0x28]
    r14 = v2844;

    // 0x1428ee918: add r11, rsi
    r11 = v4288;

    // 0x1428ee95b: mov rcx, r15
    rcx = v4258;

    // 0x1428ee95e: mov r8, r15
    r8 = v4258;

    // 0x1428ee978: mov r10, r14
    r10 = v4286;

    // 0x1428ee97b: add rax, rdx
    rax = v4416;

    // 0x1428ee996: mov rbx, rax
    rbx = v4436;

    // 0x1428ee999: xor rbx, r11
    rbx = v4438;

    // 0x1428ee9a0: mov rcx, rbx
    rcx = v4449;

    // 0x1428ee9a7: mov r9, rbx
    r9 = v4449;

    // 0x1428ee9bb: mov r14, rax
    r14 = v4436;

    // 0x1428ee9be: xor r14, rsi
    r14 = v4478;

    // 0x1428ee9c5: mov rcx, r14
    rcx = v4489;

    // 0x1428ee9cc: mov rdx, r14
    rdx = v4489;

    // 0x1428ee9fe: mov r9, rax
    r9 = v4436;

    // 0x1428eea01: xor r9, rsi
    r9 = v4556;

    // 0x1428eea08: mov rcx, r9
    rcx = v4567;

    // 0x1428eea0f: mov r11, r9
    r11 = v4567;

    // 0x1428eea4a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3231;

    // 0x1428eea54: or rcx, rbx
    rcx = v4549;

    // 0x1428eea65: mov rbx, rax
    rbx = v4436;

    // 0x1428eea68: xor rbx, rsi
    rbx = v4668;

    // 0x1428eea6f: mov rcx, rbx
    rcx = v4679;

    // 0x1428eea76: mov r15, rbx
    r15 = v4679;

    // 0x1428eeaa5: mov rsi, rdi
    rsi = v4644;

    // 0x1428eeaa8: imul rsi, rcx
    rsi = v4755;

    // 0x1428eeaac: mov r14, rcx
    r14 = v4740;

    // 0x1428eeabc: add r9, r11
    r9 = v4779;

    // 0x1428eeadf: imul r8, qword ptr [rbp - 0x90]
    r8 = t3;

    // 0x1428eeaec: mov edi, r8d
    rdi = t4;

    // 0x1428eeaef: and edi, ebx
    rdi = t5;

    // 0x1428eeaf1: add edi, edi
    rdi = t6;

    // 0x1428eeaf3: mov rcx, r8
    rcx = v4818;

    // 0x1428eeaf6: and rcx, 0xfffffffffff00000
    rcx = t7;

    // 0x1428eeafd: lea rsi, [rdi + rcx*2]
    rsi = t8;

    // 0x1428eeb0b: and r9, rsi
    r9 = t9;

    // 0x1428eeb0e: mov r15, qword ptr [rbp - 0x60]
    r15 = v3049;

    // 0x1428eeb12: add rsi, r15
    rsi = t10;

    // 0x1428eeb1f: and rcx, rsi
    rcx = t11;

    // 0x1428eeb22: mov r11, r8
    r11 = v4818;

    // 0x1428eeb25: shr r8, 0x28
    r8 = t12;

    // 0x1428eeb29: and r8d, ebx
    r8 = t13;

    // 0x1428eeb2c: shr r11, 0x27
    r11 = t14;

    // 0x1428eeb30: mov esi, r11d
    rsi = t15;

    // 0x1428eeb33: and esi, 1
    rsi = t16;

    // 0x1428eeb36: lea esi, [rsi + r8*2]
    rsi = t17;

    // 0x1428eeb3a: and r11d, 0xe00000
    r11 = t18;

    // 0x1428eeb41: or r11d, esi
    r11 = t19;

    // 0x1428eeb44: mov rsi, r15
    rsi = v4864;

    // 0x1428eeb47: shr rsi, 0x28
    rsi = t20;

    // 0x1428eeb4e: adc r11d, 0
    r11 = t21;

    // 0x1428eeb55: adc r11d, esi
    r11 = t22;

    // 0x1428eeb58: shl r11, 0x28
    r11 = t23;

    // 0x1428eeb63: sub rcx, r9
    rcx = t24;

    // 0x1428eeb66: add rcx, r11
    rcx = t25;

    // 0x1428eeb76: mov rdi, r10
    rdi = v4424;

    // 0x1428eebcc: xor rax, rsi
    rax = v5101;

    // 0x1428eebd3: mov rcx, rax
    rcx = v5110;

    // 0x1428eebda: mov rdi, rax
    rdi = v5110;

    // 0x1428eebee: mov r8, rdi
    r8 = v5150;

    // 0x1428eec01: mov r12, qword ptr [rbp - 0x80]
    r12 = v3116;

    // 0x1428eec05: mov rsi, r12
    rsi = v5170;

    // 0x1428eec08: xor rsi, rax
    rsi = v5168;

    // 0x1428eec0f: mov rcx, rsi
    rcx = v5181;

    // 0x1428eec16: mov rdx, rsi
    rdx = v5181;

    // 0x1428eec23: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3443;

    // 0x1428eec37: mov r11, r13
    r11 = v3930;

    // 0x1428eec44: mov r9, r8
    r9 = v5157;

    // 0x1428eec47: mov rsi, r8
    rsi = v5157;

    // 0x1428eec63: mov rdx, rsi
    rdx = v5289;

    // 0x1428eec77: mov r15, r9
    r15 = v5258;

    // 0x1428eec81: imul rcx, r14
    rcx = v5312;

    // 0x1428eec85: mov rsi, r8
    rsi = v5270;

    // 0x1428eec8f: mov r10, rdi
    r10 = v5214;

    // 0x1428eec96: add rsi, rcx
    rsi = v5333;

    // 0x1428eeca6: mov r8, r12
    r8 = v5170;

    // 0x1428eeca9: xor r8, rdi
    r8 = v5380;

    // 0x1428eecb0: mov rcx, r8
    rcx = v5391;

    // 0x1428eecb7: mov r9, r8
    r9 = v5391;

    // 0x1428eecd9: mov rbx, r9
    rbx = v5441;

    // 0x1428eece3: mov r13, r14
    r13 = v4761;

    // 0x1428eecea: mov r12, rcx
    r12 = v5470;

    // 0x1428eecf7: mov r10, qword ptr [rbp - 0x68]
    r10 = v2831;

    // 0x1428eecfb: mov r8, r10
    r8 = v5478;

    // 0x1428eecfe: xor r8, rdi
    r8 = t26;

    // 0x1428eed01: imul r8, rdi
    r8 = t27;

    // 0x1428eed05: mov rcx, r8
    rcx = v5489;

    // 0x1428eed08: shr rcx, 0x3c
    rcx = t28;

    // 0x1428eed0c: mov rdx, r8
    rdx = v5489;

    // 0x1428eed0f: shr rdx, 0x20
    rdx = t29;

    // 0x1428eed13: shr rdx, cl
    rdx = t30;

    // 0x1428eed16: add r12, rsi
    r12 = v5364;

    // 0x1428eed19: xor rdx, r8
    rdx = t31;

    // 0x1428eed1c: imul rdx, rdi
    rdx = t32;

    // 0x1428eed2a: mov rdi, r10
    rdi = v5478;

    // 0x1428eed2d: xor rdi, rsi
    rdi = t33;

    // 0x1428eed30: imul rdi, rsi
    rdi = t34;

    // 0x1428eed34: mov rcx, rdi
    rcx = v5548;

    // 0x1428eed37: shr rcx, 0x3c
    rcx = t35;

    // 0x1428eed3b: mov r8, rdi
    r8 = v5548;

    // 0x1428eed3e: shr r8, 0x20
    r8 = t36;

    // 0x1428eed42: shr r8, cl
    r8 = t37;

    // 0x1428eed45: xor r8, rdi
    r8 = t38;

    // 0x1428eed48: imul r8, rsi
    r8 = t39;

    // 0x1428eed4c: xor r8, rdx
    r8 = t40;

    // 0x1428eed59: xor rsi, r8
    rsi = t41;

    // 0x1428eed66: mov r8, r10
    r8 = v5478;

    // 0x1428eed69: xor r8, rdi
    r8 = t42;

    // 0x1428eed6c: imul r8, rdi
    r8 = t43;

    // 0x1428eed70: mov rcx, r8
    rcx = v5615;

    // 0x1428eed73: shr rcx, 0x3c
    rcx = t44;

    // 0x1428eed77: mov r9, r8
    r9 = v5615;

    // 0x1428eed7a: shr r9, 0x20
    r9 = t45;

    // 0x1428eed7e: shr r9, cl
    r9 = t46;

    // 0x1428eed81: xor r9, r8
    r9 = t47;

    // 0x1428eed84: imul r9, rdi
    r9 = t48;

    // 0x1428eed88: xor r9, rdx
    r9 = t49;

    // 0x1428eed95: xor rdi, r9
    rdi = t50;

    // 0x1428eeda2: mov r9, r10
    r9 = v5478;

    // 0x1428eeda5: xor r9, r8
    r9 = t51;

    // 0x1428eeda8: imul r9, r8
    r9 = t52;

    // 0x1428eedac: mov rcx, r9
    rcx = v5682;

    // 0x1428eedaf: mov r10, r9
    r10 = v5682;

    // 0x1428eedb2: shr rcx, 0x3c
    rcx = t53;

    // 0x1428eedb6: shr r9, 0x20
    r9 = t54;

    // 0x1428eedba: shr r9, cl
    r9 = t55;

    // 0x1428eedbd: or rdi, rsi
    rdi = t56;

    // 0x1428eedc0: xor r9, r10
    r9 = t57;

    // 0x1428eedc3: imul r9, r8
    r9 = t58;

    // 0x1428eedc7: xor r9, rdx
    r9 = t59;

    // 0x1428eedd4: xor rcx, r9
    rcx = t60;

    // 0x1428eeddb: mov r8, rbx
    r8 = v5448;

    // 0x1428eee04: or rcx, rdi
    rcx = t61;

    // 0x1428eee07: setne r9b
    r9 = t62;

    // 0x1428eee1f: lea r15, [r12 + r8]
    r15 = v5518;

    // 0x1428eee23: mov rax, rbx
    rax = v5838;

    // 0x1428eee40: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2805;

    // 0x1428eee47: mov rsi, r8
    rsi = v5881;

    // 0x1428eee51: mov rcx, rsi
    rcx = v5892;

    // 0x1428eee58: mov rax, rsi
    rax = v5892;

    // 0x1428eee6f: mov rdi, r8
    rdi = v5881;

    // 0x1428eee79: mov rcx, rdi
    rcx = v5939;

    // 0x1428eee80: mov r14, rdi
    r14 = v5939;

    // 0x1428eeea2: mov rsi, r8
    rsi = v5881;

    // 0x1428eeeac: mov rcx, rsi
    rcx = v6001;

    // 0x1428eeeb3: mov rdi, rsi
    rdi = v6001;

    // 0x1428eeeee: mov rsi, r8
    rsi = v5881;

    // 0x1428eeef8: mov rcx, rsi
    rcx = v6084;

    // 0x1428eeeff: mov rdi, rsi
    rdi = v6084;

    // 0x1428eef20: mov rbx, r13
    rbx = v5468;

    // 0x1428eef46: mov rdx, r15
    rdx = v5857;

    // 0x1428eef49: add rdx, r10
    rdx = v6206;

    // 0x1428eef6d: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3103;

    // 0x1428eef94: add rsi, rax
    rsi = v6276;

    // 0x1428eefa5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3926;

    // 0x1428eefac: mov r13, r10
    r13 = v6300;

    // 0x1428eefc1: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4157;

    // 0x1428eefda: mov rdx, r8
    rdx = v5881;

    // 0x1428eefe4: mov rcx, rdx
    rcx = v6335;

    // 0x1428eefeb: mov rax, rdx
    rax = v6335;

    // 0x1428eeff5: add r13, rsi
    r13 = v6286;

    // 0x1428eeff8: add r10, rsi
    r10 = v6286;

    // 0x1428eeffb: add rdi, rsi
    rdi = v6316;

    // 0x1428eeffe: add r9, rsi
    r9 = v6320;

    // 0x1428ef001: add rsi, r8
    rsi = v5881;

    // 0x1428ef004: mov rcx, qword ptr [rbp - 8]
    rcx = v6255;

    // 0x1428ef01c: sub rax, qword ptr [rbp - 0xb0]
    rax = v6431;

    // 0x1428ef023: sub rax, qword ptr [rbp - 0xa0]
    rax = v6439;

    // 0x1428ef02a: sub rax, r15
    rax = v6447;

    // 0x1428ef03a: mov rax, qword ptr [rbp - 0x48]
    rax = v6208;

    // 0x1428ef045: add rax, r15
    rax = v6475;

    // 0x1428ef048: mov r8, rax
    r8 = v6483;

    // 0x1428ef060: add rax, rdx
    rax = v6495;

    // 0x1428ef063: mov r14, rax
    r14 = v6518;

    // 0x1428ef078: add rax, r11
    rax = v6296;

    // 0x1428ef080: mov rdx, r10
    rdx = v6372;

    // 0x1428ef083: sub rdx, r13
    rdx = v6557;

    // 0x1428ef086: mov r10, qword ptr [rbp - 0x40]
    r10 = v5450;

    // 0x1428ef08e: sub rdi, r13
    rdi = v6380;

    // 0x1428ef091: sub rdi, rdx
    rdi = v6573;

    // 0x1428ef094: mov r8, rdx
    r8 = v6569;

    // 0x1428ef0a9: sub r9, r13
    r9 = v6388;

    // 0x1428ef0ac: sub r9, r8
    r9 = v6605;

    // 0x1428ef0af: sub r9, rdx
    r9 = v6613;

    // 0x1428ef0bf: sub rsi, r13
    rsi = v6396;

    // 0x1428ef0c2: add r13, rax
    r13 = v6545;

    // 0x1428ef0c5: sub rsi, r8
    rsi = v6639;

    // 0x1428ef0c8: add r13, r8
    r13 = v6589;

    // 0x1428ef0cb: sub rsi, rdx
    rsi = v6655;

    // 0x1428ef0ce: add r13, rdx
    r13 = v6601;

    // 0x1428ef0d1: mov r12, qword ptr [rbp - 0x58]
    r12 = v6153;

    // 0x1428ef0d9: sub rsi, rdi
    rsi = v6671;

    // 0x1428ef0dc: add r13, rdi
    r13 = v6689;

    // 0x1428ef0df: mov rdi, rcx
    rdi = v6406;

    // 0x1428ef0e2: or rdi, qword ptr [rbp - 0x10]
    rdi = v6188;

    // 0x1428ef0ea: add r13, rsi
    r13 = v6718;

    // 0x1428ef0f7: imul rdx, qword ptr [rbp - 0x110]
    rdx = t63;

    // 0x1428ef0ff: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3799;

    // 0x1428ef116: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2673;

    // 0x1428ef124: mov r13, rsi
    r13 = v6759;

    // 0x1428ef13b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5468;

    // 0x1428ef142: imul rsi, rcx
    rsi = v6789;

    // 0x1428ef151: mov r15, r10
    r15 = v6567;

    // 0x1428ef159: mov r8, rax
    r8 = v6828;

    // 0x1428ef15c: or r8, rdi
    r8 = v6835;

    // 0x1428ef15f: imul r8, qword ptr [rbp - 0x118]
    r8 = v2965;

    // 0x1428ef167: add r8, rdx
    r8 = t64;

    // 0x1428ef178: mov r10, qword ptr [rbp - 0x120]
    r10 = v2997;

    // 0x1428ef17f: imul rdx, r10
    rdx = t65;

    // 0x1428ef183: mov r8, rax
    r8 = v6828;

    // 0x1428ef186: imul r8, r10
    r8 = v6869;

    // 0x1428ef194: imul r9, r8
    r9 = t66;

    // 0x1428ef198: add r9, rdx
    r9 = t67;

    // 0x1428ef1a5: imul rdx, r10
    rdx = t68;

    // 0x1428ef1b3: imul r10, r8
    r10 = t69;

    // 0x1428ef1b7: add r10, rdx
    r10 = t70;

    // 0x1428ef1be: add r10, r9
    r10 = v6887;

    // 0x1428ef1e1: add rdx, r8
    rdx = v6944;

    // 0x1428ef1e4: imul rdx, rax
    rdx = v6946;

    // 0x1428ef1e8: mov r9, qword ptr [rbp - 0x128]
    r9 = v3010;

    // 0x1428ef206: add r8, r9
    r8 = v6986;

    // 0x1428ef21a: mov r8, qword ptr [rbp - 0x130]
    r8 = v3023;

    // 0x1428ef221: imul rdx, r8
    rdx = t71;

    // 0x1428ef229: add rdx, r8
    rdx = v7011;

    // 0x1428ef233: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3036;

    // 0x1428ef23a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5073;

    // 0x1428ef23e: sub rcx, rdx
    rcx = t72;

    // 0x1428ef245: add rcx, rdx
    rcx = v7040;

    // 0x1428ef259: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4801;

    // 0x1428ef261: mov r14, qword ptr [rbp - 0x140]
    r14 = v3088;

    // 0x1428ef268: add r14, r8
    r14 = v7083;

    // 0x1428ef26b: imul r14, rax
    r14 = v7085;

    // 0x1428ef279: imul rdx, rax
    rdx = v7097;

    // 0x1428ef287: imul r9, rax
    r9 = v7103;

    // 0x1428ef295: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3062;

    // 0x1428ef2b2: add r11, r10
    r11 = v7113;

    // 0x1428ef2d1: add rbx, r10
    rbx = v7137;

    // 0x1428ef2d8: add rbx, r11
    rbx = v7127;

    // 0x1428ef2e2: mov rax, qword ptr [rbp - 0x90]
    rax = v3075;

    // 0x1428ef2f3: imul r10, rax
    r10 = t73;

    // 0x1428ef2fb: add r10, rax
    r10 = v7178;

    // 0x1428ef321: add r10, r8
    r10 = v7217;

    // 0x1428ef324: add rax, r14
    rax = v7093;

    // 0x1428ef327: sub r10, r14
    r10 = t74;

    // 0x1428ef334: add r8, r10
    r8 = t75;

    // 0x1428ef33b: add r8, rax
    r8 = v7232;

    // 0x1428ef345: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5270;

    // 0x1428ef351: add rcx, rsi
    rcx = v6799;

    // 0x1428ef354: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5289;

    // 0x1428ef36c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5448;

    // 0x1428ef373: sub rsi, rax
    rsi = v7329;

    // 0x1428ef388: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5838;

    // 0x1428ef38f: sub rdi, rax
    rdi = v7361;

    // 0x1428ef392: sub rdi, rsi
    rdi = v7369;

    // 0x1428ef395: mov r8, rdi
    r8 = v7377;

    // 0x1428ef398: mov rdi, rsi
    rdi = v7355;

    // 0x1428ef3b3: add rcx, rax
    rcx = v7403;

    // 0x1428ef3b6: add rcx, rdi
    rcx = v7411;

    // 0x1428ef3c6: add rax, rsi
    rax = v7429;

    // 0x1428ef3e2: sub r9, rax
    r9 = v7105;

    // 0x1428ef3fe: add rdx, rax
    rdx = v7492;

    // 0x1428ef401: add rdx, rsi
    rdx = v7500;

    // 0x1428ef415: mov r12, r13
    r12 = v6783;

    // 0x1428ef41f: pop rbp
    rbp = v2057;

    // 0x1413368b1: mov rbp, rsp
    rbp = v7549;

    // 0x1413368bb: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1413368c7: mov rax, qword ptr [r12 + 0xf0]
    rax = v6990;

    // 0x1413368d6: mov r11, qword ptr [r12 + 0x198]
    r11 = v7437;

    // 0x141336905: mov rdx, r13
    rdx = v7627;

    // 0x141336908: mov rsi, r13
    rsi = v7627;

    // 0x14133690b: mov r8, r13
    r8 = v7627;

    // 0x14133690e: xor r8, rax
    r8 = v7629;

    // 0x141336915: mov rcx, r8
    rcx = v7644;

    // 0x14133691c: mov r9, r8
    r9 = v7644;

    // 0x141336944: xor rdx, rax
    rdx = v7693;

    // 0x14133694b: mov rcx, rdx
    rcx = v7702;

    // 0x141336952: mov r8, rdx
    r8 = v7702;

    // 0x141336966: mov rax, r9
    rax = v7689;

    // 0x141336980: xor rsi, r9
    rsi = v7760;

    // 0x141336987: mov rcx, rsi
    rcx = v7769;

    // 0x14133698e: mov r11, rsi
    r11 = v7769;

    // 0x1413369d1: mov r9, r13
    r9 = v7627;

    // 0x1413369de: xor r9, r11
    r9 = v7867;

    // 0x1413369e5: mov rcx, r9
    rcx = v7876;

    // 0x1413369ec: mov r14, r9
    r14 = v7876;

    // 0x141336a18: mov rsi, r13
    rsi = v7627;

    // 0x141336a25: xor rsi, r14
    rsi = v7957;

    // 0x141336a2c: mov rcx, rsi
    rcx = v7966;

    // 0x141336a33: mov r9, rsi
    r9 = v7966;

    // 0x141336a44: mov r14, r13
    r14 = v7627;

    // 0x141336a51: xor r14, r15
    r14 = v8008;

    // 0x141336a58: mov rcx, r14
    rcx = v8017;

    // 0x141336a5f: mov rax, r14
    rax = v8017;

    // 0x141336a80: mov r9, r13
    r9 = v7627;

    // 0x141336a8d: xor r9, r15
    r9 = v8075;

    // 0x141336a94: mov rcx, r9
    rcx = v8084;

    // 0x141336a9b: mov rsi, r12
    rsi = v7534;

    // 0x141336a9e: mov r12, r9
    r12 = v8084;

    // 0x141336acd: mov r14, r13
    r14 = v7627;

    // 0x141336ada: xor r14, r15
    r14 = v8171;

    // 0x141336ae1: mov rcx, r14
    rcx = v8180;

    // 0x141336ae8: mov r12, r14
    r12 = v8180;

    // 0x141336b14: or rdx, rax
    rdx = v7953;

    // 0x141336b1f: imul rdx, rcx
    rdx = v8266;

    // 0x141336b30: mov r14, qword ptr [rbp - 0x18]
    r14 = v7597;

    // 0x141336b3b: mov r12, r9
    r12 = v8291;

    // 0x141336b45: mov r9, rcx
    r9 = v8295;

    // 0x141336b48: mov r15, qword ptr [rbp - 0x28]
    r15 = v7571;

    // 0x141336b5f: add rdi, r10
    rdi = v8333;

    // 0x141336b69: mov rdx, qword ptr [rsi]
    rdx = v6526;

    // 0x141336b73: mov rdx, qword ptr [rsi + 8]
    rdx = v6722;

    // 0x141336b7b: mov rdx, qword ptr [rsi + 0x30]
    rdx = v6848;

    // 0x141336b86: mov rdx, qword ptr [rsi + 0xc0]
    rdx = v2390;

    // 0x141336b94: mov rdx, qword ptr [rsi + 0xe8]
    rdx = v6919;

    // 0x141336bb0: mov rdx, qword ptr [rsi + 0x128]
    rdx = v7159;

    // 0x141336bbe: mov rdx, qword ptr [rsi + 0x158]
    rdx = v7190;

    // 0x141336bcc: mov rdx, qword ptr [rsi + 0x170]
    rdx = v7262;

    // 0x141336bfd: mov r10, r12
    r10 = v8293;

    // 0x141336c19: mov r12, r14
    r12 = v8281;

    // 0x141336c38: mov rdx, r8
    rdx = v8573;

    // 0x141336c3b: or rdx, rax
    rdx = v8241;

    // 0x141336c49: sub rdi, r8
    rdi = v8606;

    // 0x141336c4f: add rcx, r8
    rcx = v8622;

    // 0x141336c56: add rcx, rdi
    rcx = v8630;

    // 0x141336c71: mov r10, rcx
    r10 = v8652;

    // 0x141336c74: mov rsi, rcx
    rsi = v8652;

    // 0x141336c77: xor r10, r8
    r10 = v8654;

    // 0x141336c7e: mov rcx, r10
    rcx = v8667;

    // 0x141336c85: mov rdi, r10
    rdi = v8667;

    // 0x141336c99: mov r14, rsi
    r14 = v8658;

    // 0x141336c9c: xor r14, r11
    r14 = v8696;

    // 0x141336ca3: mov rcx, r14
    rcx = v8707;

    // 0x141336caa: mov r15, r14
    r15 = v8707;

    // 0x141336cdc: mov r11, rsi
    r11 = v8658;

    // 0x141336cdf: xor r11, r8
    r11 = v8774;

    // 0x141336ce6: mov rcx, r11
    rcx = v8785;

    // 0x141336ced: mov r14, r11
    r14 = v8785;

    // 0x141336d2e: or rcx, r10
    rcx = v8767;

    // 0x141336d3f: mov r14, rsi
    r14 = v8658;

    // 0x141336d49: xor r14, r10
    r14 = v8884;

    // 0x141336d50: mov rcx, r14
    rcx = v8906;

    // 0x141336d57: mov r15, r14
    r15 = v8906;

    // 0x141336d83: or rdx, rcx
    rdx = v8967;

    // 0x141336d86: mov r12, rcx
    r12 = v8967;

    // 0x141336d89: imul rdx, rbx
    rdx = v8860;

    // 0x141336d9a: mov r10, rax
    r10 = v9011;

    // 0x141336d9d: mov rax, r13
    rax = v7627;

    // 0x141336daa: xor rax, rdx
    rax = v9023;

    // 0x141336db1: mov rcx, rax
    rcx = v9032;

    // 0x141336db8: mov r9, rax
    r9 = v9032;

    // 0x141336dc7: add r10, r8
    r10 = v9019;

    // 0x141336dd5: mov r14, r9
    r14 = v9091;

    // 0x141336dd8: mov r8, r13
    r8 = v7627;

    // 0x141336de5: xor r8, rax
    r8 = v9099;

    // 0x141336dec: mov rcx, r8
    rcx = v9108;

    // 0x141336df3: mov rdx, r8
    rdx = v9108;

    // 0x141336dfd: mov r9, r13
    r9 = v7627;

    // 0x141336e0a: xor r9, r10
    r9 = v9139;

    // 0x141336e11: mov rcx, r9
    rcx = v9148;

    // 0x141336e18: mov r11, r9
    r11 = v9148;

    // 0x141336e62: mov r8, r13
    r8 = v7627;

    // 0x141336e6f: xor r8, r10
    r8 = v9261;

    // 0x141336e76: mov rcx, r8
    rcx = v9270;

    // 0x141336e7d: mov r11, r8
    r11 = v9270;

    // 0x141336eac: or rcx, r9
    rcx = v9243;

    // 0x141336eb3: mov r9, r13
    r9 = v7627;

    // 0x141336ec4: xor r9, r10
    r9 = v9371;

    // 0x141336ecb: mov rcx, r9
    rcx = v9380;

    // 0x141336ed2: mov r11, r9
    r11 = v9380;

    // 0x141336f0c: mov r9, rsi
    r9 = v8658;

    // 0x141336f0f: xor r9, rdx
    r9 = v9462;

    // 0x141336f16: mov rcx, r9
    rcx = v9473;

    // 0x141336f1d: mov rsi, r9
    rsi = v9473;

    // 0x141336f3f: imul rax, r10
    rax = v9219;

    // 0x141336f43: mov rdi, rsi
    rdi = v9531;

    // 0x141336f53: xor r13, r9
    r13 = v9563;

    // 0x141336f5a: mov rcx, r13
    rcx = v9572;

    // 0x141336f61: mov r14, r13
    r14 = v9572;

    // 0x141336f83: mov r13, r12
    r13 = v8981;

    // 0x141336f8a: imul r15, r12
    r15 = v9603;

    // 0x141336f91: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7612;

    // 0x141336faf: mov r9, rax
    r9 = v9674;

    // 0x141336fb2: xor r9, r8
    r9 = v9676;

    // 0x141336fb9: mov rcx, r9
    rcx = v9687;

    // 0x141336fc0: mov rdi, r9
    rdi = v9687;

    // 0x141336fd7: mov r11, rax
    r11 = v9674;

    // 0x141336fda: xor r11, r10
    r11 = v9723;

    // 0x141336fe1: mov rcx, r11
    rcx = v9734;

    // 0x141336fe8: mov r9, r11
    r9 = v9734;

    // 0x14133700a: mov r10, rax
    r10 = v9674;

    // 0x14133700d: xor r10, r8
    r10 = v9785;

    // 0x141337014: mov rcx, r10
    rcx = v9796;

    // 0x14133701b: mov r11, r10
    r11 = v9796;

    // 0x141337032: mov rdx, rcx
    rdx = v9827;

    // 0x14133705a: mov r8, r14
    r8 = v9622;

    // 0x141337075: mov r12, qword ptr [rbp - 0x58]
    r12 = v8573;

    // 0x14133707f: mov rcx, r9
    rcx = v9867;

    // 0x141337092: mov r10, rax
    r10 = v9674;

    // 0x141337095: xor r10, r9
    r10 = v9934;

    // 0x14133709c: mov rcx, r10
    rcx = v9945;

    // 0x1413370a3: mov r11, r10
    r11 = v9945;

    // 0x1413370d0: mov rdx, rcx
    rdx = v10019;

    // 0x1413370dd: xor rax, r9
    rax = v10023;

    // 0x1413370e4: mov rcx, rax
    rcx = v10032;

    // 0x1413370eb: mov r10, rax
    r10 = v10032;

    // 0x14133710c: lea r9, [r15 + rsi]
    r9 = v9646;

    // 0x141337110: mov rax, r10
    rax = v10090;

    // 0x14133711d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7597;

    // 0x14133714c: lea rdx, [r9 + rcx]
    rdx = v10108;

    // 0x141337167: mov r10, r12
    r10 = v9910;

    // 0x141337178: add rsi, rcx
    rsi = v10162;

    // 0x14133717f: sub r8, rsi
    r8 = v9898;

    // 0x141337182: sub r8, r11
    r8 = v10261;

    // 0x141337192: mov rsi, rax
    rsi = v10279;

    // 0x14133719f: mov r9, qword ptr [rbp - 0x50]
    r9 = v8523;

    // 0x1413371a3: mov rbx, r9
    rbx = v10291;

    // 0x1413371a6: xor rbx, r8
    rbx = v10289;

    // 0x1413371ad: mov rcx, rbx
    rcx = v10302;

    // 0x1413371b4: mov rdi, rbx
    rdi = v10302;

    // 0x1413371bb: shr rdi, cl
    rdi = v10317;

    // 0x1413371c8: mov rax, r9
    rax = v10291;

    // 0x1413371cb: xor rax, r14
    rax = v10331;

    // 0x1413371d2: mov rcx, rax
    rcx = v10342;

    // 0x1413371d9: mov r12, rax
    r12 = v10342;

    // 0x14133720b: mov rbx, r9
    rbx = v10291;

    // 0x14133720e: xor rbx, r8
    rbx = v10409;

    // 0x141337215: mov rcx, rbx
    rcx = v10420;

    // 0x14133721c: mov r14, rbx
    r14 = v10420;

    // 0x14133723d: mov r12, rsi
    r12 = v10287;

    // 0x14133725f: mov rbx, r9
    rbx = v10291;

    // 0x141337262: xor rbx, rax
    rbx = v10509;

    // 0x141337269: mov rcx, rbx
    rcx = v10520;

    // 0x141337270: mov r14, rbx
    r14 = v10520;

    // 0x14133729c: mov r8, rax
    r8 = v10581;

    // 0x1413372a6: mov rax, qword ptr [rbp - 0x48]
    rax = v7627;

    // 0x1413372b4: xor rax, rdi
    rax = v10603;

    // 0x1413372bb: mov rcx, rax
    rcx = v10612;

    // 0x1413372c2: mov rsi, rax
    rsi = v10612;

    // 0x1413372de: add rdx, r11
    rdx = v10185;

    // 0x1413372e1: add rdx, r12
    rdx = v10670;

    // 0x1413372e4: mov rax, rsi
    rax = v10652;

    // 0x1413372f7: mov rax, r8
    rax = v10588;

    // 0x1413372fa: or rax, qword ptr [rbp - 8]
    rax = v8241;

    // 0x141337306: add rdx, r12
    rdx = v10678;

    // 0x141337320: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8468;

    // 0x141337327: mov rdx, rdi
    rdx = v10750;

    // 0x14133732a: xor rdx, r8
    rdx = t76;

    // 0x14133732d: imul rdx, r8
    rdx = t77;

    // 0x141337331: mov rcx, rdx
    rcx = v10761;

    // 0x141337334: shr rcx, 0x3c
    rcx = t78;

    // 0x141337338: mov rax, rdx
    rax = v10761;

    // 0x14133733b: shr rax, 0x20
    rax = t79;

    // 0x14133733f: shr rax, cl
    rax = t80;

    // 0x141337342: xor rax, rdx
    rax = t81;

    // 0x14133734f: mov r13, rdi
    r13 = v10750;

    // 0x141337352: xor r13, rdx
    r13 = t82;

    // 0x141337355: imul r13, rdx
    r13 = t83;

    // 0x141337359: mov rcx, r13
    rcx = v10808;

    // 0x14133735c: shr rcx, 0x3c
    rcx = t84;

    // 0x141337360: mov r14, r13
    r14 = v10808;

    // 0x141337363: shr r14, 0x20
    r14 = t85;

    // 0x141337367: shr r14, cl
    r14 = t86;

    // 0x14133736a: imul rax, r8
    rax = t87;

    // 0x14133736e: xor r14, r13
    r14 = t88;

    // 0x141337371: imul r14, rdx
    r14 = t89;

    // 0x141337375: xor r14, rax
    r14 = t90;

    // 0x141337382: mov r8, rdi
    r8 = v10750;

    // 0x141337385: xor r8, rdx
    r8 = t91;

    // 0x141337388: imul r8, rdx
    r8 = t92;

    // 0x14133738c: mov rcx, r8
    rcx = v10870;

    // 0x14133738f: shr rcx, 0x3c
    rcx = t93;

    // 0x141337393: mov r13, r8
    r13 = v10870;

    // 0x141337396: shr r13, 0x20
    r13 = t94;

    // 0x14133739a: shr r13, cl
    r13 = t95;

    // 0x1413373a7: xor rcx, r14
    rcx = t96;

    // 0x1413373aa: xor r13, r8
    r13 = t97;

    // 0x1413373ad: imul r13, rdx
    r13 = t98;

    // 0x1413373b1: xor r13, rax
    r13 = t99;

    // 0x1413373be: xor rdx, r13
    rdx = t100;

    // 0x1413373c1: mov r10, qword ptr [rbp - 0x18]
    r10 = v7597;

    // 0x1413373c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8293;

    // 0x1413373d9: or rdx, rcx
    rdx = t101;

    // 0x1413373dc: sete dl
    rdx = t102;

    // 0x1413373e9: mov r14, rdi
    r14 = v10750;

    // 0x1413373ec: xor r14, r8
    r14 = t103;

    // 0x1413373ef: imul r14, r8
    r14 = t104;

    // 0x1413373f3: mov rcx, r14
    rcx = v10983;

    // 0x1413373f6: shr rcx, 0x3c
    rcx = t105;

    // 0x1413373fa: mov r13, r14
    r13 = v10983;

    // 0x1413373fd: shr r13, 0x20
    r13 = t106;

    // 0x141337401: shr r13, cl
    r13 = t107;

    // 0x141337404: xor r13, r14
    r13 = t108;

    // 0x141337407: imul r13, r8
    r13 = t109;

    // 0x14133740e: mov r8, rsi
    r8 = v11023;

    // 0x141337411: xor r13, rax
    r13 = t110;

    // 0x14133742d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v9065;

    // 0x141337435: sete dl
    rdx = t111;

    // 0x141337442: mov r14, rdi
    r14 = v10750;

    // 0x141337445: xor r14, rsi
    r14 = t112;

    // 0x141337448: imul r14, rsi
    r14 = t113;

    // 0x14133744c: mov rcx, r14
    rcx = v11075;

    // 0x14133744f: shr rcx, 0x3c
    rcx = t114;

    // 0x141337453: mov rdi, r14
    rdi = v11075;

    // 0x141337456: shr rdi, 0x20
    rdi = t115;

    // 0x14133745a: shr rdi, cl
    rdi = t116;

    // 0x141337463: xor rdi, r14
    rdi = t117;

    // 0x141337466: imul rdi, rsi
    rdi = t118;

    // 0x14133746a: xor rdi, rax
    rdi = t119;

    // 0x141337474: mov rax, rdi
    rax = v11124;

    // 0x141337477: sub rax, qword ptr [rbp - 0xd0]
    rax = t120;

    // 0x14133747e: sub rax, qword ptr [rbp - 0xc0]
    rax = v11144;

    // 0x141337485: sub rax, r11
    rax = v11152;

    // 0x141337488: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10478;

    // 0x14133748f: sub rax, rsi
    rax = v11160;

    // 0x141337492: sub rax, r12
    rax = v11170;

    // 0x141337495: sub rax, r9
    rax = v11178;

    // 0x1413374a2: add rcx, rax
    rcx = t121;

    // 0x1413374ac: add r15, qword ptr [rbp - 0x70]
    r15 = v11204;

    // 0x1413374b0: add r15, r11
    r15 = v11212;

    // 0x1413374b3: add r15, rsi
    r15 = v11220;

    // 0x1413374b6: add r15, r12
    r15 = v11228;

    // 0x1413374b9: add r15, r9
    r15 = v11236;

    // 0x1413374c9: mov r12, rdx
    r12 = v11106;

    // 0x1413374d4: add rax, rcx
    rax = v11254;

    // 0x1413374e5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8377;

    // 0x141337515: add rdi, rcx
    rdi = v11323;

    // 0x141337518: or r12, rbx
    r12 = v10941;

    // 0x14133751f: add rdi, rax
    rdi = v11302;

    // 0x141337539: mov r11, qword ptr [rbp - 0x38]
    r11 = v9502;

    // 0x14133753d: mov rax, r11
    rax = v11377;

    // 0x141337560: add rax, rsi
    rax = v11373;

    // 0x141337583: add rsi, rdx
    rsi = v11387;

    // 0x141337586: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8981;

    // 0x14133758e: sub rdx, rcx
    rdx = v11387;

    // 0x141337591: add r9, rdx
    r9 = v11435;

    // 0x141337594: add rbx, rdx
    rbx = v11435;

    // 0x141337597: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8573;

    // 0x14133759f: add rcx, rdx
    rcx = v11461;

    // 0x1413375a2: add rax, rcx
    rax = v11465;

    // 0x1413375a5: sub rsi, rcx
    rsi = v11421;

    // 0x1413375a8: mov rcx, qword ptr [rbp - 8]
    rcx = v8241;

    // 0x1413375ac: or rcx, r12
    rcx = v11339;

    // 0x1413375af: or rcx, qword ptr [rbp - 0xc8]
    rcx = v10581;

    // 0x1413375b6: mov r10, rcx
    r10 = v11498;

    // 0x1413375bd: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8483;

    // 0x1413375c4: add rcx, rbx
    rcx = v11451;

    // 0x1413375c7: add rbx, qword ptr [rbp - 0xf8]
    rbx = v8390;

    // 0x1413375ce: sub r9, rdx
    r9 = v11443;

    // 0x1413375d1: sub rcx, rdx
    rcx = v11520;

    // 0x1413375d4: sub rbx, rdx
    rbx = v11528;

    // 0x1413375d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v10061;

    // 0x1413375df: add rax, r9
    rax = v11562;

    // 0x1413375e2: sub rsi, r9
    rsi = v11481;

    // 0x1413375e5: sub rcx, r9
    rcx = v11544;

    // 0x1413375e8: sub rbx, r9
    rbx = v11552;

    // 0x1413375eb: mov r14, qword ptr [rbp - 0x60]
    r14 = v10220;

    // 0x1413375f3: add rax, rsi
    rax = v11600;

    // 0x1413375f6: sub rcx, rsi
    rcx = v11582;

    // 0x1413375f9: sub rbx, rsi
    rbx = v11590;

    // 0x141337600: add rax, rcx
    rax = v11628;

    // 0x141337603: sub rbx, rcx
    rbx = v11620;

    // 0x14133760a: add rbx, rax
    rbx = v11632;

    // 0x14133761b: mov r15, qword ptr [rbp - 0x28]
    r15 = v7571;

    // 0x141337630: imul rsi, r11
    rsi = v11681;

    // 0x14133767b: mov rax, qword ptr [rbp - 0x50]
    rax = v8523;

    // 0x14133769f: add r10, r9
    r10 = v11725;

    // 0x1413376a2: add r11, r9
    r11 = v11725;

    // 0x1413376a5: add rbx, r9
    rbx = v11725;

    // 0x1413376b2: mov rdx, qword ptr [rbp - 0x118]
    rdx = v8416;

    // 0x1413376b9: imul rax, rdx
    rax = t122;

    // 0x1413376bd: add rax, r9
    rax = t123;

    // 0x1413376c0: add r9, rdx
    r9 = t124;

    // 0x1413376cc: sub rax, rsi
    rax = t125;

    // 0x1413376cf: sub r9, rsi
    r9 = t126;

    // 0x1413376d5: mov r15, qword ptr [rbp - 0x68]
    r15 = v8981;

    // 0x1413376d9: imul rcx, r15
    rcx = v11709;

    // 0x1413376e6: sub rax, rcx
    rax = t127;

    // 0x1413376e9: sub r9, rcx
    r9 = t128;

    // 0x1413376f3: sub r11, r10
    r11 = v11867;

    // 0x1413376f6: sub rbx, r10
    rbx = v11875;

    // 0x1413376f9: sub rax, r10
    rax = v11883;

    // 0x1413376fc: sub r9, r10
    r9 = v11891;

    // 0x1413376ff: add rsi, r10
    rsi = v11899;

    // 0x141337706: sub rbx, r11
    rbx = v11919;

    // 0x141337709: sub rax, r11
    rax = v11927;

    // 0x14133770c: sub r9, r11
    r9 = v11935;

    // 0x14133770f: add rsi, r11
    rsi = v11943;

    // 0x141337716: sub rax, rbx
    rax = v11963;

    // 0x141337719: sub r9, rbx
    r9 = v11971;

    // 0x14133771c: add rsi, rbx
    rsi = v11979;

    // 0x14133771f: mov r8, qword ptr [rbp - 0x30]
    r8 = v10708;

    // 0x141337723: or r8, rdi
    r8 = v11459;

    // 0x141337726: mov r11, rdi
    r11 = v11459;

    // 0x141337731: sub r9, rax
    r9 = v11999;

    // 0x141337734: add rsi, rax
    rsi = v12007;

    // 0x141337748: add rax, r9
    rax = v12059;

    // 0x14133775d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9502;

    // 0x141337761: mov rsi, rdi
    rsi = v12096;

    // 0x141337784: add rsi, rcx
    rsi = v12092;

    // 0x1413377a3: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7584;

    // 0x1413377ae: add rcx, r14
    rcx = v12126;

    // 0x1413377b1: mov r9, qword ptr [rbp - 0x98]
    r9 = v7612;

    // 0x1413377b8: add r9, r14
    r9 = v12126;

    // 0x1413377bb: add r14, rdx
    r14 = v12136;

    // 0x1413377be: add rcx, rax
    rcx = v12106;

    // 0x1413377c1: mov rdx, r15
    rdx = v11853;

    // 0x1413377c8: sub rax, rdx
    rax = v12106;

    // 0x1413377cb: add r13, rax
    r13 = v12182;

    // 0x1413377ce: add r9, rax
    r9 = v12182;

    // 0x1413377d1: add r14, rax
    r14 = v12182;

    // 0x1413377d8: add rdx, rax
    rdx = v12214;

    // 0x1413377db: add rsi, rdx
    rsi = v12218;

    // 0x1413377de: sub rcx, rdx
    rcx = v12168;

    // 0x1413377e1: sub r13, rax
    r13 = v12190;

    // 0x1413377e4: mov rdx, r9
    rdx = v12198;

    // 0x1413377e7: sub rdx, rax
    rdx = v12250;

    // 0x1413377ea: sub r14, rax
    r14 = v12206;

    // 0x1413377ed: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10061;

    // 0x1413377f5: add rsi, r13
    rsi = v12270;

    // 0x1413377f8: sub rcx, r13
    rcx = v12234;

    // 0x1413377fb: sub rdx, r13
    rdx = v12252;

    // 0x1413377fe: sub r14, r13
    r14 = v12260;

    // 0x141337801: mov r13, qword ptr [rbp - 0x60]
    r13 = v10220;

    // 0x141337809: add rsi, rcx
    rsi = v12308;

    // 0x14133780c: sub rdx, rcx
    rdx = v12290;

    // 0x14133780f: sub r14, rcx
    r14 = v12298;

    // 0x141337816: add rsi, rdx
    rsi = v12336;

    // 0x141337819: sub r14, rdx
    r14 = v12328;

    // 0x141337824: add r14, rsi
    r14 = v12340;

    // 0x141337831: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8429;

    // 0x14133783c: mov rax, rdi
    rax = v12096;

    // 0x14133785f: add rax, rcx
    rax = v12383;

    // 0x141337882: add rcx, rdi
    rcx = v12395;

    // 0x141337885: mov rsi, r15
    rsi = v11853;

    // 0x141337888: mov r12, r15
    r12 = v11853;

    // 0x14133788f: sub rdi, rsi
    rdi = v12395;

    // 0x141337892: add rdx, rdi
    rdx = v12445;

    // 0x141337895: add r9, rdi
    r9 = v12445;

    // 0x14133789c: add rsi, rdi
    rsi = v12469;

    // 0x14133789f: add rax, rsi
    rax = v12473;

    // 0x1413378a2: sub rcx, rsi
    rcx = v12429;

    // 0x1413378a5: sub rdx, rdi
    rdx = v12453;

    // 0x1413378a8: sub r9, rdi
    r9 = v12461;

    // 0x1413378af: add rax, rdx
    rax = v12513;

    // 0x1413378b2: sub rcx, rdx
    rcx = v12489;

    // 0x1413378b5: sub r9, rdx
    r9 = v12505;

    // 0x1413378bc: add rax, rcx
    rax = v12541;

    // 0x1413378bf: sub r9, rcx
    r9 = v12533;

    // 0x1413378c2: mov rcx, qword ptr [rbp - 8]
    rcx = v11498;

    // 0x1413378c6: or rcx, r11
    rcx = v12024;

    // 0x1413378cd: mov r10, r11
    r10 = v12024;

    // 0x1413378d4: add r9, rax
    r9 = v12545;

    // 0x1413378ef: mov rdi, qword ptr [rbp - 0x150]
    rdi = v8442;

    // 0x14133791e: lea rax, [rsi + rdx]
    rax = v12597;

    // 0x14133793c: sub r8, r15
    r8 = v12620;

    // 0x141337942: sub r11, rdx
    r11 = v12683;

    // 0x141337945: sub r11, rcx
    r11 = v12691;

    // 0x141337948: mov r12, qword ptr [rbp - 0x10]
    r12 = v10061;

    // 0x141337953: sub rbx, rcx
    rbx = v12713;

    // 0x141337956: sub rbx, r11
    rbx = v12721;

    // 0x14133796b: add rax, r8
    rax = v12675;

    // 0x141337971: sub rax, rdx
    rax = v12755;

    // 0x141337974: sub rax, rcx
    rax = v12763;

    // 0x141337977: sub rax, r11
    rax = v12771;

    // 0x14133797a: sub rax, rbx
    rax = v12779;

    // 0x141337982: add r8, rdi
    r8 = v12675;

    // 0x141337988: sub r8, rdx
    r8 = v12807;

    // 0x14133798b: add r15, qword ptr [rbp - 0x18]
    r15 = v12634;

    // 0x14133798f: sub r8, rcx
    r8 = v12815;

    // 0x141337992: add r15, rcx
    r15 = v12823;

    // 0x141337995: sub r8, r11
    r8 = v12831;

    // 0x141337998: add r15, r11
    r15 = v12839;

    // 0x14133799b: sub r8, rbx
    r8 = v12847;

    // 0x14133799e: add r15, rbx
    r15 = v12855;

    // 0x1413379a1: sub r8, rax
    r8 = v12863;

    // 0x1413379a4: add r15, rax
    r15 = v12871;

    // 0x1413379b9: add rax, r8
    rax = v12905;

    // 0x1413379c6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8455;

    // 0x1413379cd: imul rdx, rsi
    rdx = t129;

    // 0x1413379d1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9502;

    // 0x1413379d5: imul rcx, rsi
    rcx = v12919;

    // 0x1413379e3: imul r10, rcx
    r10 = t130;

    // 0x1413379f1: imul rcx, rdi
    rcx = t131;

    // 0x1413379f5: add rcx, rdx
    rcx = t132;

    // 0x141337a02: imul rdx, rsi
    rdx = t133;

    // 0x141337a06: imul rdi, rsi
    rdi = t134;

    // 0x141337a14: imul r8, rsi
    r8 = t135;

    // 0x141337a18: add rdx, r10
    rdx = t136;

    // 0x141337a1b: mov r11, qword ptr [rbp - 0x68]
    r11 = v8981;

    // 0x141337a1f: mov rsi, r11
    rsi = v12975;

    // 0x141337a22: imul rsi, rdx
    rsi = v12967;

    // 0x141337a26: sub r10, rsi
    r10 = t137;

    // 0x141337a29: add rdi, r10
    rdi = t138;

    // 0x141337a2c: add r8, r10
    r8 = t139;

    // 0x141337a2f: mov r13, qword ptr [rbp - 0x58]
    r13 = v8573;

    // 0x141337a37: add rsi, r10
    rsi = v12979;

    // 0x141337a3a: add rcx, rsi
    rcx = t140;

    // 0x141337a3d: sub rdx, rsi
    rdx = t141;

    // 0x141337a40: sub rdi, r10
    rdi = v12991;

    // 0x141337a43: sub r8, r10
    r8 = v12999;

    // 0x141337a46: mov r10, r12
    r10 = v12707;

    // 0x141337a4d: add rcx, rdi
    rcx = v13021;

    // 0x141337a50: sub rdx, rdi
    rdx = v13029;

    // 0x141337a53: sub r8, rdi
    r8 = v13045;

    // 0x141337a56: mov r12, qword ptr [rbp - 0x60]
    r12 = v10220;

    // 0x141337a5e: add rcx, rdx
    rcx = v13059;

    // 0x141337a61: sub r8, rdx
    r8 = v13075;

    // 0x141337a64: mov r15, qword ptr [rbp - 8]
    r15 = v12563;

    // 0x141337a6c: add r8, rcx
    r8 = v13089;

    // 0x141337a6f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10001;

    // 0x141337a7d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8658;

    // 0x141337a84: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8468;

    // 0x141337a8b: sub rbx, rsi
    rbx = v13130;

    // 0x141337a8e: or r15, r12
    r15 = v13083;

    // 0x141337a9a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8097;

    // 0x141337aa1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11279;

    // 0x141337aa8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11350;

    // 0x141337ab0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11652;

    // 0x141337ab8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12071;

    // 0x141337adf: mov rdi, rdx
    rdi = v13161;

    // 0x141337af8: mov rax, r11
    rax = v12975;

    // 0x141337aff: or rcx, r15
    rcx = v13299;

    // 0x141337b02: imul rcx, rbx
    rcx = v13132;

    // 0x141337b06: add rcx, rsi
    rcx = v13313;

    // 0x141337b21: mov r11, qword ptr [rbp - 0x38]
    r11 = v9502;

    // 0x141337b25: imul rdx, r11
    rdx = v13338;

    // 0x141337b29: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9531;

    // 0x141337b40: imul rsi, rax
    rsi = v13364;

    // 0x141337b48: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9622;

    // 0x141337b63: mov rdi, qword ptr [rbp - 0x130]
    rdi = v10090;

    // 0x141337b6d: sub rdi, r9
    rdi = v13404;

    // 0x141337b70: mov r8, rdi
    r8 = v13412;

    // 0x141337b84: mov r8, qword ptr [rbp - 0x110]
    r8 = v10166;

    // 0x141337b8e: sub r8, r9
    r8 = v13438;

    // 0x141337b91: sub r8, rdi
    r8 = v13446;

    // 0x141337b94: mov r10, r8
    r10 = v13454;

    // 0x141337bb0: sub rcx, r10
    rcx = v13380;

    // 0x141337bb3: sub rcx, r8
    rcx = v13491;

    // 0x141337bc7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10652;

    // 0x141337bd1: sub rcx, r9
    rcx = v13523;

    // 0x141337bd4: sub rcx, rdi
    rcx = v13531;

    // 0x141337bd7: sub rcx, r8
    rcx = v13539;

    // 0x141337bda: sub rcx, r10
    rcx = v13547;

    // 0x141337bef: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8403;

    // 0x141337bf6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11124;

    // 0x141337bfd: add r13, rcx
    r13 = t142;

    // 0x141337c0a: imul r15, r11
    r15 = v13589;

    // 0x141337c18: imul r11, r14
    r11 = v13595;

    // 0x141337c22: sub rcx, r9
    rcx = v13609;

    // 0x141337c25: sub rcx, rdi
    rcx = v13617;

    // 0x141337c28: sub rcx, r8
    rcx = v13625;

    // 0x141337c2b: sub rcx, r10
    rcx = v13633;

    // 0x141337c2e: sub rcx, rbx
    rcx = v13641;

    // 0x141337c46: mov rcx, r13
    rcx = v13581;

    // 0x141337c49: sub rcx, rdx
    rcx = t143;

    // 0x141337c4c: sub rcx, rsi
    rcx = t144;

    // 0x141337c4f: sub rcx, r9
    rcx = v13681;

    // 0x141337c52: sub rcx, rdi
    rcx = v13689;

    // 0x141337c55: sub rcx, r8
    rcx = v13697;

    // 0x141337c58: sub rcx, r10
    rcx = v13705;

    // 0x141337c5b: sub rcx, rbx
    rcx = v13713;

    // 0x141337c5e: sub rcx, r12
    rcx = v13721;

    // 0x141337c61: mov rdx, rcx
    rdx = v13729;

    // 0x141337c6e: add rcx, rdx
    rcx = t145;

    // 0x141337c7d: add rax, qword ptr [rbp - 8]
    rax = v13753;

    // 0x141337c81: add rax, r8
    rax = v13761;

    // 0x141337c84: add rax, r10
    rax = v13769;

    // 0x141337c87: add rax, rbx
    rax = v13777;

    // 0x141337c8a: add rax, r12
    rax = v13785;

    // 0x141337c9a: add rdx, rcx
    rdx = v13803;

    // 0x141337c9d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8097;

    // 0x141337cba: imul rcx, qword ptr [rbp - 0x68]
    rcx = v13834;

    // 0x141337cc2: mov rdx, r15
    rdx = v13840;

    // 0x141337cc5: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8573;

    // 0x141337ccd: sub r15, rdx
    r15 = v13840;

    // 0x141337cd8: sub r15, r14
    r15 = v13856;

    // 0x141337ce3: sub r15, rax
    r15 = v13876;

    // 0x141337cf7: sub r15, rsi
    r15 = v13896;

    // 0x141337d0c: sub r15, rdi
    r15 = v13918;

    // 0x141337d24: add r11, rdx
    r11 = v13962;

    // 0x141337d27: add r11, r14
    r11 = v13970;

    // 0x141337d2a: add r11, rax
    r11 = v13978;

    // 0x141337d2d: add r11, rsi
    r11 = v13986;

    // 0x141337d30: add r11, rdi
    r11 = v13994;

    // 0x141337d33: add r11, r8
    r11 = v14002;

    // 0x141337d4e: pop rbp
    rbp = v7544;

    // 0x14249856e: mov rbp, rsp
    rbp = v14049;

    // 0x142498578: mov rcx, qword ptr [r12 + 0x198]
    rcx = v13811;

    // 0x1424985eb: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14249860a: mov rcx, r9
    rcx = v14205;

    // 0x14249861d: mov rcx, qword ptr [r12]
    rcx = v13163;

    // 0x142498628: imul rdx, r8
    rdx = v14225;

    // 0x142498632: mov rsi, qword ptr [r12 + 8]
    rsi = v13176;

    // 0x142498644: mov rcx, qword ptr [r12 + 0x30]
    rcx = v13189;

    // 0x14249865c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142498665: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142498674: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142498683: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v13202;

    // 0x142498692: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v12371;

    // 0x14249869e: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7021;

    // 0x1424986ad: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7056;

    // 0x1424986bc: mov rdx, qword ptr [r12 + 0x108]
    rdx = v12587;

    // 0x1424986cb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1424986da: mov rdx, qword ptr [r12 + 0x128]
    rdx = v12909;

    // 0x1424986e9: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1424986f8: mov rdx, qword ptr [r12 + 0x158]
    rdx = v13111;

    // 0x142498704: mov rdx, qword ptr [r12 + 0x170]
    rdx = v13317;

    // 0x14249874f: mov rbx, r10
    rbx = v14478;

    // 0x142498756: mov rsi, r14
    rsi = v14482;

    // 0x14249877f: or rax, rdx
    rax = v14591;

    // 0x142498789: mov rdx, r14
    rdx = v14482;

    // 0x1424987c5: or rax, rdi
    rax = v14690;

    // 0x1424987cf: mov rdi, rcx
    rdi = v14713;

    // 0x1424987d2: sub rdi, rax
    rdi = v14715;

    // 0x1424987d9: imul rdi, r8
    rdi = v14717;

    // 0x1424987ee: mov r15, qword ptr [rbp - 0x60]
    r15 = v14071;

    // 0x142498805: imul rdi, r8
    rdi = v14774;

    // 0x142498809: mov r10, r13
    r10 = v14192;

    // 0x14249882d: mov rdx, r13
    rdx = v14192;

    // 0x142498847: mov rax, qword ptr [rbp - 0xb0]
    rax = v14385;

    // 0x142498852: mov rbx, rcx
    rbx = v14713;

    // 0x142498876: mov rax, qword ptr [rbp - 0x10]
    rax = v14307;

    // 0x14249889f: mov rax, qword ptr [rbp - 0x88]
    rax = v14372;

    // 0x1424988cf: mov rax, qword ptr [rbp - 0xa8]
    rax = v14294;

    // 0x1424988fb: mov rax, qword ptr [rbp - 0xe8]
    rax = v14320;

    // 0x142498927: mov rax, qword ptr [rbp - 0x78]
    rax = v14450;

    // 0x142498950: mov rax, qword ptr [rbp - 0x90]
    rax = v14411;

    // 0x14249897c: mov rax, qword ptr [rbp - 0xf8]
    rax = v14437;

    // 0x1424989ac: mov rdx, rbx
    rdx = v14862;

    // 0x1424989d0: mov r9, rcx
    r9 = v15265;

    // 0x1424989fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v14333;

    // 0x142498a1b: mov r12, r11
    r12 = v14171;

    // 0x142498a3a: mov rdi, r8
    rdi = v14806;

    // 0x142498a4a: mov r11, rdx
    r11 = v15233;

    // 0x142498a5b: or r13, rsi
    r13 = v15450;

    // 0x142498a92: or r13, rax
    r13 = v15529;

    // 0x142498a95: mov rax, r11
    rax = v15419;

    // 0x142498a98: sub rax, r13
    rax = v15552;

    // 0x142498a9b: imul rax, qword ptr [rbp - 0x20]
    rax = v15554;

    // 0x142498aa0: mov rcx, rax
    rcx = v15562;

    // 0x142498ab7: sub rax, r13
    rax = v15588;

    // 0x142498aca: mov rsi, rcx
    rsi = v15614;

    // 0x142498acd: imul r11d, dword ptr [rbp - 0x100], 0x67ec80a9
    r11 = t146;

    // 0x142498ad8: mov r14, qword ptr [rbp - 0x48]
    r14 = v14740;

    // 0x142498ae2: lea ecx, [r14 + r11]
    rcx = t146;

    // 0x142498ae6: mov ebx, ecx
    rbx = t146;

    // 0x142498ae8: sub ecx, r10d
    rcx = t146;

    // 0x142498aeb: sub ecx, r10d
    rcx = t146;

    // 0x142498aff: mov r12d, r11d
    r12 = t146;

    // 0x142498b02: and r12d, r8d
    r12 = t147;

    // 0x142498b05: and ebx, r8d
    rbx = t148;

    // 0x142498b08: and ecx, r8d
    rcx = t149;

    // 0x142498b11: mov esi, r11d
    rsi = t146;

    // 0x142498b1b: shr esi, 0xe
    rsi = t150;

    // 0x142498b1e: lea edx, [rdi + rsi]
    rdx = t150;

    // 0x142498b21: and esi, r8d
    rsi = t151;

    // 0x142498b3f: add edx, r9d
    rdx = t150;

    // 0x142498b42: mov ebx, edx
    rbx = t150;

    // 0x142498b44: and ebx, r8d
    rbx = t152;

    // 0x142498b47: sub edx, eax
    rdx = t150;

    // 0x142498b49: sub edx, r12d
    rdx = t150;

    // 0x142498b4c: and r8d, edx
    r8 = t153;

    // 0x142498b4f: shl edx, 0xe
    rdx = t154;

    // 0x142498b52: or edx, ecx
    rdx = t155;

    // 0x142498b58: mov ecx, r11d
    rcx = t146;

    // 0x142498b5b: shr ecx, 0x1c
    rcx = t156;

    // 0x142498b65: seta sil
    rsi = t157;

    // 0x142498b80: seta bl
    rbx = t158;

    // 0x142498b99: add cl, r14b
    rcx = t159;

    // 0x142498b9c: add cl, r9b
    rcx = t159;

    // 0x142498b9f: sub cl, r12b
    rcx = t159;

    // 0x142498ba2: movzx eax, cl
    rax = t160;

    // 0x142498ba5: shl eax, 0x1c
    rax = t161;

    // 0x142498ba8: and edx, 0xfffffff
    rdx = t162;

    // 0x142498bae: or edx, eax
    rdx = t163;

    // 0x142498bb8: sub eax, edx
    rax = t164;

    // 0x142498bba: add eax, 0x25a51fb3
    rax = t165;

    // 0x142498bbf: mov rdi, qword ptr [rbp - 0x28]
    rdi = v14171;

    // 0x142498bc6: add eax, edx
    rax = t163;

    // 0x142498bd2: mov rdx, r15
    rdx = v14755;

    // 0x142498bed: mov r15, qword ptr [rbp - 0x18]
    r15 = v14819;

    // 0x142498c05: mov rdi, rdx
    rdi = v16061;

    // 0x142498c23: mov rcx, qword ptr [rbp - 0x10]
    rcx = v15265;

    // 0x142498c27: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15356;

    // 0x142498c36: mov rdx, qword ptr [rbp - 0x40]
    rdx = v14192;

    // 0x142498c77: mov rbx, rdx
    rbx = v16221;

    // 0x142498c7a: xor rbx, rdi
    rbx = v16225;

    // 0x142498c81: mov rcx, rbx
    rcx = v16236;

    // 0x142498c88: mov r10, rbx
    r10 = v16236;

    // 0x142498c95: mov r11, r10
    r11 = v16265;

    // 0x142498ca2: mov r12, rdx
    r12 = v16221;

    // 0x142498ca5: xor r12, rbx
    r12 = v16274;

    // 0x142498cac: mov rcx, r12
    rcx = v16285;

    // 0x142498cb3: mov r10, r12
    r10 = v16285;

    // 0x142498cf5: mov rbx, rdx
    rbx = v16221;

    // 0x142498cf8: xor rbx, r10
    rbx = v16365;

    // 0x142498cff: mov rcx, rbx
    rcx = v16387;

    // 0x142498d06: mov r12, rbx
    r12 = v16387;

    // 0x142498d10: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15562;

    // 0x142498d14: add rcx, r13
    rcx = v16416;

    // 0x142498d17: mov r13, qword ptr [rbp - 0xd8]
    r13 = v15660;

    // 0x142498d5f: xor rdx, rdi
    rdx = v16509;

    // 0x142498d66: mov rcx, rdx
    rcx = v16518;

    // 0x142498d6d: mov rbx, rdx
    rbx = v16518;

    // 0x142498d95: movq xmm1, r9
    zmm1 = 0x0;

    // 0x142498d9a: punpcklqdq xmm0, xmm1
    zmm0 = 0x6982154d2fff392e;

    // 0x142498dc0: mov r15, r14
    r15 = v16152;

    // 0x142498dcd: mov rax, r15
    rax = v16639;

    // 0x142498dd0: mov r13, r15
    r13 = v16639;

    // 0x142498dd7: sub rax, r8
    rax = v16647;

    // 0x142498dda: mov r14, qword ptr [rbp - 0x20]
    r14 = v14190;

    // 0x142498dde: imul rax, r14
    rax = v16662;

    // 0x142498dec: mov r15, qword ptr [rbp - 0x60]
    r15 = v14071;

    // 0x142498df3: mov r12, qword ptr [rbp - 0x10]
    r12 = v16173;

    // 0x142498dfa: sub rcx, r8
    rcx = v16689;

    // 0x142498e2b: mov r9, qword ptr [rbp - 0x70]
    r9 = v14359;

    // 0x142498e40: add rdi, rcx
    rdi = v16753;

    // 0x142498e51: mov r9, qword ptr [rbp - 0x28]
    r9 = v14171;

    // 0x142498e59: add rdi, rcx
    rdi = v16771;

    // 0x142498e5c: mov r10, rdx
    r10 = v16637;

    // 0x142498e5f: add rdx, r8
    rdx = v16637;

    // 0x142498e66: mov r8, r9
    r8 = v16775;

    // 0x142498e8f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v14192;

    // 0x142498ea0: mov rsi, rcx
    rsi = v16850;

    // 0x142498eaa: mov rcx, r13
    rcx = v16649;

    // 0x142498ead: sub rcx, rsi
    rcx = v16883;

    // 0x142498eb0: imul rcx, r14
    rcx = v16885;

    // 0x142498ec4: sub r9, rsi
    r9 = v16906;

    // 0x142498f01: mov r13, qword ptr [rbp - 0xb8]
    r13 = v14333;

    // 0x142498f08: mov r9, r13
    r9 = v16976;

    // 0x142498f1f: add rsi, rbx
    rsi = v17007;

    // 0x142498f3e: add r10, r9
    r10 = v17027;

    // 0x142498f49: mov rdi, qword ptr [rax + rdx]
    rdi = v17046;

    // 0x142498f57: mov rdx, rdi
    rdx = v17067;

    // 0x142498f5a: mov r10, rdi
    r10 = v17067;

    // 0x142498f73: mov r9, rdx
    r9 = v17119;

    // 0x142498f7d: mov r9, r10
    r9 = v17082;

    // 0x142498fa8: mov r8, rbx
    r8 = v17007;

    // 0x142498fb5: mov r9, qword ptr [rbp - 0x18]
    r9 = v16639;

    // 0x142498fb9: mov rdx, r9
    rdx = v17216;

    // 0x142498fbc: sub rdx, rax
    rdx = v17218;

    // 0x142498fbf: add rax, rbx
    rax = v17007;

    // 0x142498fc2: mov r14, qword ptr [rbp - 0x20]
    r14 = v14190;

    // 0x142498fc6: imul rdx, r14
    rdx = v17220;

    // 0x142498fcd: mov rcx, qword ptr [rcx + rsi]
    rcx = v17046;

    // 0x142498fe5: mov rsi, rcx
    rsi = v17244;

    // 0x142499036: mov rcx, r9
    rcx = v17216;

    // 0x142499039: sub rcx, rax
    rcx = v17438;

    // 0x14249903c: add rax, r8
    rax = v17194;

    // 0x14249903f: imul rcx, r14
    rcx = v17440;

    // 0x14249904c: mov rax, r13
    rax = v16976;

    // 0x142499073: mov rcx, r9
    rcx = v17216;

    // 0x142499076: sub rcx, rdx
    rcx = v17517;

    // 0x142499079: add rdx, r8
    rdx = v17194;

    // 0x14249907c: imul rcx, r14
    rcx = v17519;

    // 0x1424990b2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14411;

    // 0x1424990b9: sub rdx, r8
    rdx = t166;

    // 0x1424990bc: add rdx, rcx
    rdx = t167;

    // 0x1424990c7: mov rsi, r9
    rsi = v17216;

    // 0x1424990ca: sub rsi, rax
    rsi = v17621;

    // 0x1424990cd: mov rcx, rsi
    rcx = v17623;

    // 0x1424990d0: mov rdi, rsi
    rdi = v17623;

    // 0x1424990d3: imul rcx, r14
    rcx = v17631;

    // 0x1424990d7: sub rdx, rax
    rdx = v17598;

    // 0x1424990da: sub rdx, rcx
    rdx = t168;

    // 0x1424990e7: add rsi, rdx
    rsi = t169;

    // 0x1424990ea: add rax, r8
    rax = v17194;

    // 0x1424990f0: mov rdx, rdi
    rdx = v17633;

    // 0x1424990f6: imul rsi, qword ptr [rbp - 0x30]
    rsi = v17657;

    // 0x1424990fb: add rax, rsi
    rax = t170;

    // 0x1424990fe: sub rdx, rsi
    rdx = t171;

    // 0x142499117: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16173;

    // 0x142499156: mov rcx, r8
    rcx = v17194;

    // 0x142499159: lea rbx, [r8 + r13]
    rbx = v17194;

    // 0x14249917b: mov r8, r9
    r8 = v17715;

    // 0x14249917e: xor r9, rdx
    r9 = v17808;

    // 0x142499185: mov rcx, r9
    rcx = v17819;

    // 0x14249918c: mov r15, r9
    r15 = v17819;

    // 0x1424991a3: mov r11, r8
    r11 = v17810;

    // 0x1424991a6: xor r11, r10
    r11 = v17855;

    // 0x1424991ad: mov rcx, r11
    rcx = v17866;

    // 0x1424991b4: mov r9, r11
    r9 = v17866;

    // 0x1424991d6: mov r11, r8
    r11 = v17810;

    // 0x1424991dd: mov rdx, r8
    rdx = v17810;

    // 0x1424991e0: xor rdx, rcx
    rdx = v17917;

    // 0x1424991e7: mov r8, rcx
    r8 = v17917;

    // 0x1424991ea: mov rcx, rdx
    rcx = v17941;

    // 0x1424991f1: mov r10, rdx
    r10 = v17941;

    // 0x142499208: mov r9, rcx
    r9 = v17974;

    // 0x142499230: mov rdx, rdi
    rdx = v17726;

    // 0x142499233: sub rdx, r13
    rdx = v18032;

    // 0x142499239: mov r12, qword ptr [rbp - 0x20]
    r12 = v14190;

    // 0x14249923d: imul rsi, r12
    rsi = v18042;

    // 0x142499244: mov r8, rbx
    r8 = v18056;

    // 0x142499249: or rcx, r9
    rcx = v17981;

    // 0x142499259: mov r10, r11
    r10 = v17919;

    // 0x14249925c: xor r10, r9
    r10 = v18082;

    // 0x142499263: mov rcx, r10
    rcx = v18093;

    // 0x14249926a: mov r11, r10
    r11 = v18093;

    // 0x14249929c: mov r9, rcx
    r9 = v18164;

    // 0x1424992a6: sub rax, r13
    rax = v18184;

    // 0x1424992b9: imul r14, r9
    r14 = v17800;

    // 0x1424992ca: mov r13, qword ptr [rbp - 0x60]
    r13 = v14071;

    // 0x1424992d7: mov r9, qword ptr [rbp - 0x30]
    r9 = v14141;

    // 0x1424992db: imul rcx, r9
    rcx = v18222;

    // 0x1424992f9: mov r11, rcx
    r11 = v18292;

    // 0x142499326: mov r8, r12
    r8 = v18050;

    // 0x142499329: imul rdx, r12
    rdx = v18330;

    // 0x14249934e: mov r10, qword ptr [rbp - 0x58]
    r10 = v16063;

    // 0x14249935c: imul rdi, r9
    rdi = v18365;

    // 0x142499360: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v14333;

    // 0x14249938d: mov rdi, rcx
    rdi = v18449;

    // 0x142499390: mov r12, qword ptr [rbp - 0x28]
    r12 = v14171;

    // 0x1424993a2: mov r9, qword ptr [rbp - 0xc8]
    r9 = v16221;

    // 0x1424993a9: xor r9, rax
    r9 = v18465;

    // 0x1424993b0: mov rcx, r9
    rcx = v18476;

    // 0x1424993b7: mov rsi, r9
    rsi = v18476;

    // 0x1424993c1: add rdi, rdx
    rdi = v18457;

    // 0x1424993e3: mov r10, qword ptr [rbp - 0x78]
    r10 = v14450;

    // 0x1424993e7: mov r9, r10
    r9 = v18544;

    // 0x1424993ea: xor r9, rdi
    r9 = t172;

    // 0x1424993ed: imul r9, rdi
    r9 = t173;

    // 0x1424993f1: mov rcx, r9
    rcx = v18555;

    // 0x1424993f4: shr rcx, 0x3c
    rcx = t174;

    // 0x1424993f8: mov rdx, r9
    rdx = v18555;

    // 0x1424993fb: shr rdx, 0x20
    rdx = t175;

    // 0x1424993ff: shr rdx, cl
    rdx = t176;

    // 0x14249940f: xor rdx, r9
    rdx = t177;

    // 0x142499412: imul rdx, rdi
    rdx = t178;

    // 0x142499420: mov r9, r10
    r9 = v18544;

    // 0x142499423: xor r9, rdi
    r9 = t179;

    // 0x142499426: imul r9, rdi
    r9 = t180;

    // 0x14249942a: mov rcx, r9
    rcx = v18616;

    // 0x14249942d: shr rcx, 0x3c
    rcx = t181;

    // 0x142499431: mov rsi, r9
    rsi = v18616;

    // 0x142499434: shr rsi, 0x20
    rsi = t182;

    // 0x142499438: shr rsi, cl
    rsi = t183;

    // 0x14249943b: xor rsi, r9
    rsi = t184;

    // 0x14249943e: imul rsi, rdi
    rsi = t185;

    // 0x142499442: xor rdx, rsi
    rdx = t186;

    // 0x14249944f: mov r9, r10
    r9 = v18544;

    // 0x142499452: mov r14, r10
    r14 = v18544;

    // 0x142499455: xor r9, rdi
    r9 = t187;

    // 0x142499458: imul r9, rdi
    r9 = t188;

    // 0x14249945c: mov rcx, r9
    rcx = v18676;

    // 0x14249945f: shr rcx, 0x3c
    rcx = t189;

    // 0x142499463: mov r10, r9
    r10 = v18676;

    // 0x142499466: shr r10, 0x20
    r10 = t190;

    // 0x14249946a: shr r10, cl
    r10 = t191;

    // 0x142499477: xor rcx, rdx
    rcx = t192;

    // 0x14249947a: mov rbx, rcx
    rbx = v18707;

    // 0x142499484: xor r10, r9
    r10 = t193;

    // 0x142499487: imul r10, rdi
    r10 = t194;

    // 0x14249948b: xor r10, rsi
    r10 = t195;

    // 0x142499498: xor rcx, r10
    rcx = t196;

    // 0x14249949b: mov rdi, rcx
    rdi = v18747;

    // 0x1424994c9: sub rdx, rax
    rdx = v18806;

    // 0x1424994cc: imul rdx, rcx
    rdx = v18808;

    // 0x1424994d0: mov rcx, rbx
    rcx = v18714;

    // 0x1424994d3: or rcx, rdi
    rcx = t197;

    // 0x1424994d6: sete bl
    rbx = t198;

    // 0x1424994e3: mov r9, r14
    r9 = v18667;

    // 0x1424994e6: xor r9, rdi
    r9 = t199;

    // 0x1424994e9: imul r9, rdi
    r9 = t200;

    // 0x1424994ed: mov rcx, r9
    rcx = v18842;

    // 0x1424994f0: shr rcx, 0x3c
    rcx = t201;

    // 0x1424994f4: mov r10, r9
    r10 = v18842;

    // 0x1424994f7: shr r10, 0x20
    r10 = t202;

    // 0x1424994fb: shr r10, cl
    r10 = t203;

    // 0x1424994fe: xor r10, r9
    r10 = t204;

    // 0x142499501: imul r10, rdi
    r10 = t205;

    // 0x142499505: mov rdi, r8
    rdi = v18338;

    // 0x142499508: and dil, bl
    rdi = t206;

    // 0x14249950b: xor r10, rsi
    r10 = t207;

    // 0x14249951b: xor r9, r10
    r9 = t208;

    // 0x142499525: sete r8b
    r8 = t209;

    // 0x142499529: movzx edi, dil
    rdi = t210;

    // 0x14249952d: mov r9, r14
    r9 = v18667;

    // 0x14249953a: xor r9, rbx
    r9 = t211;

    // 0x14249953d: imul r9, rbx
    r9 = t212;

    // 0x142499541: mov rcx, r9
    rcx = v18942;

    // 0x142499544: shr rcx, 0x3c
    rcx = t213;

    // 0x142499548: mov r11, r9
    r11 = v18942;

    // 0x14249954b: shr r11, 0x20
    r11 = t214;

    // 0x14249954f: shr r11, cl
    r11 = t215;

    // 0x142499552: and r8d, edi
    r8 = t216;

    // 0x14249955c: xor r11, r9
    r11 = t217;

    // 0x14249955f: imul r11, rbx
    r11 = t218;

    // 0x142499563: xor r11, rsi
    r11 = t219;

    // 0x14249956d: add rdx, rax
    rdx = v18816;

    // 0x142499570: mov rsi, r11
    rsi = v19001;

    // 0x142499573: sub rsi, rdx
    rsi = t220;

    // 0x142499580: mov r14, qword ptr [rbp - 0x38]
    r14 = v17810;

    // 0x142499584: mov r10, r14
    r10 = v19039;

    // 0x142499587: xor r10, r9
    r10 = v19037;

    // 0x14249958e: mov rcx, r10
    rcx = v19050;

    // 0x142499595: mov rdi, r10
    rdi = v19050;

    // 0x1424995a9: add r12, rsi
    r12 = t221;

    // 0x1424995bd: mov r10, r14
    r10 = v19039;

    // 0x1424995c0: xor r10, r9
    r10 = v19100;

    // 0x1424995c7: mov rcx, r10
    rcx = v19111;

    // 0x1424995ce: mov rsi, r10
    rsi = v19111;

    // 0x142499600: mov r9, r14
    r9 = v19039;

    // 0x142499603: xor r9, rdi
    r9 = v19178;

    // 0x14249960a: mov rcx, r9
    rcx = v19189;

    // 0x142499611: mov r10, r9
    r10 = v19189;

    // 0x142499622: imul r12, r8
    r12 = t222;

    // 0x14249964b: mov r10, r14
    r10 = v19039;

    // 0x14249964e: xor r10, r9
    r10 = v19265;

    // 0x142499655: mov rcx, r10
    rcx = v19276;

    // 0x14249965c: mov r11, r10
    r11 = v19276;

    // 0x14249968f: add r12, rdx
    r12 = t223;

    // 0x142499692: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14141;

    // 0x142499698: mov r9, rcx
    r9 = v19376;

    // 0x1424996a9: mov rsi, r14
    rsi = v19039;

    // 0x1424996ac: xor rsi, rdx
    rsi = v19396;

    // 0x1424996b3: mov rcx, rsi
    rcx = v19407;

    // 0x1424996ba: mov r8, rsi
    r8 = v19407;

    // 0x1424996c4: mov rax, qword ptr [rbp - 0x18]
    rax = v18164;

    // 0x1424996e9: sub rsi, r12
    rsi = t224;

    // 0x1424996ec: imul rsi, r9
    rsi = v19487;

    // 0x1424996f0: mov rcx, r8
    rcx = v19467;

    // 0x1424996f3: sub rcx, r12
    rcx = t225;

    // 0x1424996f6: sub rcx, rsi
    rcx = t226;

    // 0x142499703: add r14, rcx
    r14 = t227;

    // 0x142499710: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v14346;

    // 0x142499717: mov r9, rdx
    r9 = v19529;

    // 0x142499721: mov rcx, r9
    rcx = v19540;

    // 0x142499728: mov rdi, r9
    rdi = v19540;

    // 0x14249972f: shr rdi, cl
    rdi = v19555;

    // 0x14249973c: mov r11, rdx
    r11 = v19529;

    // 0x142499746: mov rcx, r11
    rcx = v19580;

    // 0x14249974d: mov rbx, r11
    rbx = v19580;

    // 0x14249977f: mov r10, rdx
    r10 = v19529;

    // 0x142499789: mov rcx, r10
    rcx = v19658;

    // 0x142499790: mov r11, r10
    r11 = v19658;

    // 0x142499797: shr r11, cl
    r11 = v19673;

    // 0x1424997bb: mov r11, rdx
    r11 = v19529;

    // 0x1424997c5: mov rcx, r11
    rcx = v19725;

    // 0x1424997cc: mov rbx, r11
    rbx = v19725;

    // 0x1424997f0: imul r14, rax
    r14 = v19519;

    // 0x1424997f4: lea r8, [rsi + r14]
    r8 = t228;

    // 0x1424997f8: add r8, r12
    r8 = t229;

    // 0x1424997fb: mov r15, qword ptr [rbp - 0x28]
    r15 = v14171;

    // 0x14249980f: sub r9, r8
    r9 = t230;

    // 0x142499812: add r8, qword ptr [rbp - 0x108]
    r8 = t231;

    // 0x142499824: add r8, r9
    r8 = v19823;

    // 0x142499839: mov r11, rdx
    r11 = v19529;

    // 0x142499843: mov rcx, r11
    rcx = v19883;

    // 0x14249984a: mov rbx, r11
    rbx = v19883;

    // 0x142499857: mov rdx, rax
    rdx = v19912;

    // 0x14249986f: mov rcx, rbx
    rcx = v19943;

    // 0x142499872: sub rcx, r12
    rcx = t232;

    // 0x142499875: sub rcx, rsi
    rcx = t233;

    // 0x142499878: sub rcx, r14
    rcx = t234;

    // 0x14249987b: sub rcx, r9
    rcx = v19979;

    // 0x142499888: add rax, rcx
    rax = t235;

    // 0x14249988f: add rax, r8
    rax = v19848;

    // 0x142499899: mov r8, qword ptr [rbp - 0x70]
    r8 = v14359;

    // 0x14249989d: mov rcx, r8
    rcx = v20028;

    // 0x1424998ae: mov rax, rcx
    rax = v20032;

    // 0x1424998b4: mov rdi, rax
    rdi = v20043;

    // 0x1424998c8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17539;

    // 0x1424998d9: mov r11, r14
    r11 = v20088;

    // 0x1424998dc: sub r11, qword ptr [rbp - 0x68]
    r11 = v20090;

    // 0x1424998e0: add rsi, r11
    rsi = v20092;

    // 0x142499902: mov rcx, qword ptr [rbp - 0x98]
    rcx = v18972;

    // 0x142499909: or rcx, qword ptr [rbp - 0x58]
    rcx = t236;

    // 0x142499911: add rax, rdi
    rax = v20048;

    // 0x142499941: mov r15, rax
    r15 = v20148;

    // 0x142499948: mov r8, rax
    r8 = v20148;

    // 0x142499987: mov r12, rax
    r12 = v20148;

    // 0x142499a0a: sub rdi, rsi
    rdi = v20543;

    // 0x142499a0d: imul rdi, qword ptr [rbp - 0x28]
    rdi = t237;

    // 0x142499a12: add r11, qword ptr [rbp - 0x88]
    r11 = t238;

    // 0x142499a19: sub r11, rsi
    r11 = v20563;

    // 0x142499a1c: sub r11, rdi
    r11 = t239;

    // 0x142499a1f: imul r11, qword ptr [rbp - 0x20]
    r11 = v20579;

    // 0x142499a24: lea rax, [rsi + rdi]
    rax = v20559;

    // 0x142499a28: add rax, r11
    rax = t240;

    // 0x142499a2b: sub r14, rax
    r14 = t241;

    // 0x142499a2e: mov rax, r14
    rax = v20601;

    // 0x142499a31: imul rax, qword ptr [rbp - 0x18]
    rax = v20609;

    // 0x142499a36: add rsi, qword ptr [rbp - 0x68]
    rsi = v14266;

    // 0x142499a3a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v16725;

    // 0x142499a41: sub rcx, rsi
    rcx = v20623;

    // 0x142499a44: sub rcx, rdi
    rcx = t242;

    // 0x142499a47: sub rcx, r11
    rcx = t243;

    // 0x142499a4a: sub rcx, rax
    rcx = t244;

    // 0x142499a4d: mov rdx, rcx
    rdx = v20649;

    // 0x142499a5a: add rcx, rdx
    rcx = t245;

    // 0x142499a5d: add rsi, rdi
    rsi = v20559;

    // 0x142499a60: add rsi, r11
    rsi = t246;

    // 0x142499a63: sub r14, rax
    r14 = t247;

    // 0x142499a66: add rsi, rax
    rsi = t248;

    // 0x142499a6e: sub r14, rcx
    r14 = v20685;

    // 0x142499a71: add rsi, rcx
    rsi = v20693;

    // 0x142499a7e: add rax, rsi
    rax = t249;

    // 0x142499a81: mov r11, qword ptr [rbp - 0x10]
    r11 = v19912;

    // 0x142499a89: add rax, r14
    rax = v20723;

    // 0x142499a93: mov r12, qword ptr [rbp - 0xe8]
    r12 = v14320;

    // 0x142499a9a: mov eax, r12d
    rax = t250;

    // 0x142499a9d: and eax, 0x1cd5876b
    rax = t251;

    // 0x142499aa2: add eax, eax
    rax = t252;

    // 0x142499aa9: lea ebx, [r12 + rdx]
    rbx = t253;

    // 0x142499ab2: and ebx, ecx
    rbx = t254;

    // 0x142499ab4: neg eax
    rax = t255;

    // 0x142499ab6: add eax, r12d
    rax = t256;

    // 0x142499ab9: add eax, 0x3cd5876b
    rax = t257;

    // 0x142499abe: and eax, ecx
    rax = t258;

    // 0x142499ac0: mov rdi, r12
    rdi = v20756;

    // 0x142499ac3: shr rdi, 0x1e
    rdi = t259;

    // 0x142499ac7: mov rcx, r12
    rcx = v20756;

    // 0x142499aca: shr rcx, 0x1d
    rcx = t260;

    // 0x142499ace: and ecx, 0x32a91127
    rcx = t261;

    // 0x142499ad8: setb sil
    rsi = t262;

    // 0x142499ae0: seta dl
    rdx = t263;

    // 0x142499ae3: add edi, esi
    rdi = t264;

    // 0x142499aeb: lea r10d, [rdi + r9]
    r10 = t265;

    // 0x142499aef: mov ebx, r10d
    rbx = t265;

    // 0x142499af2: sub r10d, ecx
    r10 = t266;

    // 0x142499af5: sub r10d, edx
    r10 = t267;

    // 0x142499af8: mov r8d, r10d
    r8 = t267;

    // 0x142499afb: shl r10, 0x1e
    r10 = t268;

    // 0x142499aff: or rax, r10
    rax = t269;

    // 0x142499b08: and ebx, r10d
    rbx = t270;

    // 0x142499b0b: and r8d, r10d
    r8 = t271;

    // 0x142499b14: mov r10, r12
    r10 = v20756;

    // 0x142499b17: shr r10, 0x3c
    r10 = t272;

    // 0x142499b21: sete dil
    rdi = t273;

    // 0x142499b25: and sil, dil
    rsi = t274;

    // 0x142499b2b: setb dil
    rdi = t275;

    // 0x142499b2f: or dil, sil
    rdi = t276;

    // 0x142499b32: add ecx, edx
    rcx = t277;

    // 0x142499b34: neg ecx
    rcx = t278;

    // 0x142499b3c: sete cl
    rcx = t279;

    // 0x142499b3f: and dl, cl
    rdx = t280;

    // 0x142499b44: seta cl
    rcx = t281;

    // 0x142499b47: or cl, dl
    rcx = t282;

    // 0x142499b49: add dil, r10b
    rdi = t283;

    // 0x142499b51: sbb dil, cl
    rdi = t284;

    // 0x142499b54: add dil, 8
    rdi = t285;

    // 0x142499b58: movzx ecx, dil
    rcx = t286;

    // 0x142499b5c: shl rcx, 0x3c
    rcx = t287;

    // 0x142499b6a: and rax, rdx
    rax = t288;

    // 0x142499b6d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v14281;

    // 0x142499b74: sub rax, rdx
    rax = v21090;

    // 0x142499b77: add rax, rcx
    rax = t289;

    // 0x142499b89: mov rbx, qword ptr [rbp - 0x60]
    rbx = v14071;

    // 0x142499ba1: mov r9, qword ptr [rbp - 0x40]
    r9 = v14192;

    // 0x142499bb2: sub rdi, rdx
    rdi = v21153;

    // 0x142499bb5: sub rdi, rax
    rdi = v21172;

    // 0x142499bb8: mov r15, qword ptr [rbp - 0x28]
    r15 = v20130;

    // 0x142499bbc: imul rdi, r15
    rdi = t290;

    // 0x142499bc0: add rdi, rax
    rdi = v21190;

    // 0x142499bd1: lea rax, [rdi + rdx]
    rax = v21194;

    // 0x142499bd5: mov r10, qword ptr [rbp - 0x20]
    r10 = v19376;

    // 0x142499bd9: mov rcx, r10
    rcx = v21210;

    // 0x142499bdc: mov r8, qword ptr [rbp - 0x18]
    r8 = v19438;

    // 0x142499bea: sub rsi, rdi
    rsi = t291;

    // 0x142499bed: imul rsi, rcx
    rsi = v21234;

    // 0x142499bf1: add rax, rsi
    rax = t292;

    // 0x142499bf4: add rsi, rdi
    rsi = t293;

    // 0x142499bf7: mov rdx, r11
    rdx = v20731;

    // 0x142499bfa: mov r14, qword ptr [rbp - 0x30]
    r14 = v19831;

    // 0x142499bfe: or rdx, r14
    rdx = v21264;

    // 0x142499c01: neg rsi
    rsi = t294;

    // 0x142499c08: add rsi, rax
    rsi = v21246;

    // 0x142499c12: mov rax, qword ptr [rbp - 0xa8]
    rax = v14294;

    // 0x142499c2d: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v16352;

    // 0x142499c3b: or rsi, r15
    rsi = t295;

    // 0x142499c3e: or rsi, qword ptr [rbp - 0x1b0]
    rsi = t296;

    // 0x142499c45: mov r15, rsi
    r15 = v21340;

    // 0x142499c48: or r15, rdx
    r15 = v21347;

    // 0x142499c4b: or r15, r8
    r15 = t297;

    // 0x142499c4e: or r15, r10
    r15 = t298;

    // 0x142499c51: imul rcx, r15
    rcx = t299;

    // 0x142499c55: add rcx, qword ptr [rbp - 0x1a0]
    rcx = t300;

    // 0x142499c8f: mov rcx, rbx
    rcx = v21121;

    // 0x142499c92: sub rdi, r8
    rdi = v21415;

    // 0x142499ca2: add r8, r9
    r8 = v21143;

    // 0x142499ca9: add rax, r8
    rax = v21442;

    // 0x142499cb3: mov rax, qword ptr [rbp - 0x68]
    rax = v14266;

    // 0x142499cb7: sub rax, r12
    rax = t301;

    // 0x142499cbe: mov r11, rdx
    r11 = v21266;

    // 0x142499cc1: add rax, r12
    rax = v20756;

    // 0x142499cc8: mov rax, qword ptr [rbp - 0x50]
    rax = v17539;

    // 0x142499cd2: mov r9, rax
    r9 = v21508;

    // 0x142499d6b: or rax, rdi
    rax = v21729;

    // 0x142499d78: mov r13, qword ptr [rbp - 0xa0]
    r13 = v14346;

    // 0x142499d86: mov r8, r13
    r8 = v21768;

    // 0x142499d89: imul r8, rsi
    r8 = t302;

    // 0x142499d90: lea r9, [r8 + rax]
    r9 = t303;

    // 0x142499d94: sub rdi, r8
    rdi = t304;

    // 0x142499d97: sub r13, r8
    r13 = t305;

    // 0x142499d9a: mov rax, qword ptr [rbp - 0x118]
    rax = v21216;

    // 0x142499da1: imul rdi, rax
    rdi = v21792;

    // 0x142499da5: add r9, rdi
    r9 = t306;

    // 0x142499da8: sub r13, rdi
    r13 = t307;

    // 0x142499daf: add r13, r9
    r13 = v21814;

    // 0x142499db9: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v17067;

    // 0x142499dd8: mov r9, qword ptr [rbp - 0x70]
    r9 = v14359;

    // 0x142499de3: imul r9, rsi
    r9 = t308;

    // 0x142499de7: add r9, rdi
    r9 = t309;

    // 0x142499dea: sub r8, r9
    r8 = t310;

    // 0x142499ded: imul r8, rax
    r8 = v21899;

    // 0x142499dfb: mov rbx, rcx
    rbx = v21422;

    // 0x142499e01: sub rdx, r9
    rdx = t311;

    // 0x142499e04: lea rdi, [r9 + r8]
    rdi = t312;

    // 0x142499e08: sub rdx, r8
    rdx = t313;

    // 0x142499e15: sub r8, rdi
    r8 = t314;

    // 0x142499e18: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19831;

    // 0x142499e20: add rdi, r8
    rdi = v21930;

    // 0x142499e23: sub rdx, r8
    rdx = v21932;

    // 0x142499e30: add rsi, rdx
    rsi = t315;

    // 0x142499e33: mov rax, qword ptr [rbp - 0x10]
    rax = v19912;

    // 0x142499e3b: add rsi, rdi
    rsi = v21956;

    // 0x142499e4c: mov r8, qword ptr [rbp - 0x40]
    r8 = v14192;

    // 0x142499e54: mov r9, qword ptr [rbp - 0x88]
    r9 = v14372;

    // 0x142499e5b: sub rdx, r9
    rdx = t316;

    // 0x142499e68: add rdi, rdx
    rdi = t317;

    // 0x142499e6f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16083;

    // 0x142499e76: sub rcx, r9
    rcx = t318;

    // 0x142499e79: sub rcx, rdi
    rcx = v22049;

    // 0x142499e80: add rcx, rdi
    rcx = v22035;

    // 0x142499e83: add rcx, r9
    rcx = v22015;

    // 0x142499e8a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v14385;

    // 0x142499e91: sub rdx, r8
    rdx = t319;

    // 0x142499e94: sub rdx, qword ptr [rbp - 0x1c8]
    rdx = t320;

    // 0x142499ea5: add rax, rdx
    rax = t321;

    // 0x142499ea8: imul rax, r15
    rax = t322;

    // 0x142499eac: add rax, qword ptr [rbp - 0xd8]
    rax = t323;

    // 0x142499ebc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v19325;

    // 0x142499ed5: mov rax, qword ptr [rbp - 0x178]
    rax = v18142;

    // 0x142499edc: or rax, qword ptr [rbp - 0x180]
    rax = v17974;

    // 0x142499eeb: or rax, qword ptr [rbp - 0x190]
    rax = v18014;

    // 0x142499efc: or rax, r11
    rax = v21487;

    // 0x142499f17: add rcx, rdx
    rcx = v22230;

    // 0x142499f41: add rax, rdx
    rax = v22261;

    // 0x142499f50: mov rax, qword ptr [rbp - 0xf8]
    rax = v14437;

    // 0x142499f57: sub rax, r8
    rax = t324;

    // 0x142499f5a: sub rax, qword ptr [rbp - 0x120]
    rax = t325;

    // 0x142499f61: mov rdx, rax
    rdx = v22296;

    // 0x142499f6e: add rax, rdx
    rax = t326;

    // 0x142499f71: mov rdi, qword ptr [rbp - 0x150]
    rdi = v18907;

    // 0x142499f78: or rdi, qword ptr [rbp - 0x158]
    rdi = t327;

    // 0x142499f7f: mov rcx, rbx
    rcx = v21913;

    // 0x142499f86: mov r8, qword ptr [rbp - 0x18]
    r8 = v19438;

    // 0x142499f8a: mov rsi, r8
    rsi = v22331;

    // 0x142499f8d: or rsi, r11
    rsi = v22333;

    // 0x142499f90: mov r10, rsi
    r10 = v22335;

    // 0x142499f9e: or rdi, qword ptr [rbp - 0x160]
    rdi = t328;

    // 0x142499fa5: setne bl
    rbx = t329;

    // 0x142499fa8: or bl, sil
    rbx = t329;

    // 0x142499fab: and bl, dl
    rbx = t330;

    // 0x142499fad: movzx r14d, bl
    r14 = t331;

    // 0x142499fb1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v19376;

    // 0x142499fb5: or r14d, edi
    r14 = t332;

    // 0x142499fb8: or r14, r10
    r14 = t333;

    // 0x142499fbb: imul r14, rax
    r14 = t334;

    // 0x142499fbf: add r14, qword ptr [rbp - 0x128]
    r14 = t335;

    // 0x142499fd3: mov rsi, rcx
    rsi = v22325;

    // 0x142499fd6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14450;

    // 0x142499fda: mov rdx, qword ptr [rbp - 0x90]
    rdx = v14411;

    // 0x142499fe1: sub rdx, rcx
    rdx = t336;

    // 0x142499fe4: add rdx, rax
    rdx = t337;

    // 0x142499ff1: add rax, rdx
    rax = t338;

    // 0x142499ff4: imul rax, rdi
    rax = v22453;

    // 0x14249a002: imul rdi, rcx
    rdi = t339;

    // 0x14249a006: sub rdi, rax
    rdi = t340;

    // 0x14249a009: imul rdi, r8
    rdi = v22471;

    // 0x14249a00d: add rdi, rax
    rdi = t341;

    // 0x14249a010: add rcx, rdi
    rcx = t342;

    // 0x14249a013: mov rdx, rcx
    rdx = v22491;

    // 0x14249a016: neg rdi
    rdi = t343;

    // 0x14249a019: mov r8, rsi
    r8 = v22429;

    // 0x14249a025: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v15625;

    // 0x14249a02c: mov eax, esi
    rax = t146;

    // 0x14249a02e: shl eax, cl
    rax = t344;

    // 0x14249a034: add rdi, rdx
    rdi = v22499;

    // 0x14249a037: xor eax, esi
    rax = t345;

    // 0x14249a039: mov rsi, r8
    rsi = v22509;

    // 0x14249a044: mov edx, eax
    rdx = t345;

    // 0x14249a046: shr edx, cl
    rdx = t346;

    // 0x14249a048: xor edx, eax
    rdx = t347;

    // 0x14249a04a: mov rcx, r8
    rcx = v22509;

    // 0x14249a053: mov eax, edx
    rax = t347;

    // 0x14249a055: shl eax, cl
    rax = t348;

    // 0x14249a057: xor eax, edx
    rax = t349;

    // 0x14249a059: rol eax, 0x1d
    rax = t350;

    // 0x14249a066: imul rcx, rax
    rcx = t351;

    // 0x14249a078: imul rcx, rax
    rcx = t352;

    // 0x14249a083: mov r10, qword ptr [rbp - 0x38]
    r10 = v17810;

    // 0x14249a087: add r10, rcx
    r10 = v22656;

    // 0x14249a093: sub rcx, r10
    rcx = v22656;

    // 0x14249a09a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v14320;

    // 0x14249a0a1: mov ecx, r11d
    rcx = t353;

    // 0x14249a0a9: and ecx, edx
    rcx = t354;

    // 0x14249a0ab: mov eax, r11d
    rax = t355;

    // 0x14249a0ae: and eax, 0x302491d
    rax = t356;

    // 0x14249a0b3: add eax, eax
    rax = t357;

    // 0x14249a0b5: lea r8d, [r11 + 0x702491d]
    r8 = t358;

    // 0x14249a0bc: and r8d, edx
    r8 = t359;

    // 0x14249a0bf: neg eax
    rax = t360;

    // 0x14249a0c1: lea ebx, [r11 + rax]
    rbx = t361;

    // 0x14249a0c5: add ebx, 0x702491d
    rbx = t362;

    // 0x14249a0cb: and ebx, edx
    rbx = t363;

    // 0x14249a0cd: mov rsi, r11
    rsi = v22715;

    // 0x14249a0d0: shr rsi, 0x1b
    rsi = t364;

    // 0x14249a0d4: mov r15d, esi
    r15 = t365;

    // 0x14249a0d7: and r15d, edx
    r15 = t366;

    // 0x14249a0da: mov rdx, r11
    rdx = v22715;

    // 0x14249a0dd: shr rdx, 0x1a
    rdx = t367;

    // 0x14249a0e1: and edx, 0x30cd1f5
    rdx = t368;

    // 0x14249a0ed: seta r9b
    r9 = t369;

    // 0x14249a0f1: mov rax, qword ptr [rbp - 0x1a8]
    rax = v18263;

    // 0x14249a0f8: mov r13, qword ptr [rbp - 0xc8]
    r13 = v18505;

    // 0x14249a0ff: mov r12, qword ptr [rbp - 0x170]
    r12 = v18767;

    // 0x14249a10d: adc esi, 0x18668fa
    rsi = t370;

    // 0x14249a113: mov ecx, esi
    rcx = t370;

    // 0x14249a115: sub ecx, edx
    rcx = t371;

    // 0x14249a117: sub ecx, r9d
    rcx = t372;

    // 0x14249a11a: mov r8d, ecx
    r8 = t372;

    // 0x14249a11d: shl rcx, 0x1b
    rcx = t373;

    // 0x14249a121: or rbx, rcx
    rbx = t374;

    // 0x14249a129: and r8d, eax
    r8 = t375;

    // 0x14249a12c: and esi, eax
    rsi = t376;

    // 0x14249a12e: mov rcx, r11
    rcx = v22715;

    // 0x14249a131: shr rcx, 0x36
    rcx = t377;

    // 0x14249a135: shr r11, 0x35
    r11 = t378;

    // 0x14249a139: and r11d, 0x350
    r11 = t379;

    // 0x14249a140: add edx, r9d
    rdx = t380;

    // 0x14249a143: neg edx
    rdx = t381;

    // 0x14249a14d: sete al
    rax = t382;

    // 0x14249a150: and eax, r9d
    rax = t383;

    // 0x14249a158: seta dl
    rdx = t384;

    // 0x14249a15b: or edx, eax
    rdx = t385;

    // 0x14249a15d: or edx, r11d
    rdx = t386;

    // 0x14249a163: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v13819;

    // 0x14249a16a: mov r15, qword ptr [rbp - 0x140]
    r15 = v20009;

    // 0x14249a175: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v20737;

    // 0x14249a181: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v21285;

    // 0x14249a18d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v21374;

    // 0x14249a199: mov rsi, qword ptr [rbp - 0x68]
    rsi = v21489;

    // 0x14249a1a5: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v21454;

    // 0x14249a1b4: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v21834;

    // 0x14249a1c3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v21988;

    // 0x14249a1cf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v22077;

    // 0x14249a1db: mov rsi, qword ptr [rbp - 0x88]
    rsi = v22128;

    // 0x14249a1ea: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v22240;

    // 0x14249a1f9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v22271;

    // 0x14249a20d: adc cx, 0
    rcx = t387;

    // 0x14249a219: sub ecx, edx
    rcx = t388;

    // 0x14249a225: and rbx, rax
    rbx = t389;

    // 0x14249a228: add ecx, 0x1a8
    rcx = t390;

    // 0x14249a22e: shl rcx, 0x36
    rcx = t391;

    // 0x14249a232: add rbx, rcx
    rbx = t392;

    // 0x14249a235: add rbx, qword ptr [rbp - 0x78]
    rbx = t393;

    // 0x14249a239: imul rbx, qword ptr [rbp - 0x28]
    rbx = t394;

    // 0x14249a23e: lea rax, [r10 + rbx]
    rax = v23277;

    // 0x14249a242: mov rdx, qword ptr [rbp - 0x38]
    rdx = v22673;

    // 0x14249a246: sub rdx, rax
    rdx = t395;

    // 0x14249a249: mov rcx, qword ptr [rbp - 0x100]
    rcx = v14463;

    // 0x14249a250: sub rcx, rax
    rcx = t396;

    // 0x14249a253: add rcx, qword ptr [rbp - 0x90]
    rcx = t397;

    // 0x14249a25a: mov r8, qword ptr [rbp - 0x20]
    r8 = v19376;

    // 0x14249a25e: imul rdx, r8
    rdx = v23285;

    // 0x14249a262: sub rcx, rdx
    rcx = t398;

    // 0x14249a265: imul rcx, qword ptr [rbp - 0x40]
    rcx = v23317;

    // 0x14249a26a: add r10, qword ptr [rbp - 0x60]
    r10 = v22639;

    // 0x14249a26e: add r10, rbx
    r10 = t399;

    // 0x14249a271: add r10, rdx
    r10 = t400;

    // 0x14249a274: add r10, rcx
    r10 = t401;

    // 0x14249a289: add rax, qword ptr [rbp - 0x188]
    rax = t402;

    // 0x14249a290: mov rdi, qword ptr [rbp - 0x98]
    rdi = v18972;

    // 0x14249a297: imul rax, rdi
    rax = t403;

    // 0x14249a29b: mov rdx, qword ptr [rbp - 0x168]
    rdx = v19467;

    // 0x14249a2a2: sub rdx, rax
    rdx = t404;

    // 0x14249a2af: add rcx, rdx
    rcx = t405;

    // 0x14249a2b2: mov r9, qword ptr [rbp - 0x18]
    r9 = v19438;

    // 0x14249a2b6: imul rcx, r9
    rcx = v23400;

    // 0x14249a2ba: add rcx, rax
    rcx = t406;

    // 0x14249a2c7: sub rax, rcx
    rax = t407;

    // 0x14249a2ca: mov r10, qword ptr [rbp - 0x30]
    r10 = v19831;

    // 0x14249a2d2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v19943;

    // 0x14249a2d9: sub rdx, rcx
    rdx = t408;

    // 0x14249a2dc: sub rdx, rax
    rdx = v23440;

    // 0x14249a2df: mov rsi, rdx
    rsi = v23448;

    // 0x14249a2ec: add rdx, rsi
    rdx = t409;

    // 0x14249a2ef: add rcx, qword ptr [rbp - 0x108]
    rcx = t410;

    // 0x14249a2f6: add rcx, rax
    rcx = v23468;

    // 0x14249a303: add rax, rcx
    rax = t411;

    // 0x14249a306: mov rbx, qword ptr [rbp - 0x10]
    rbx = v19912;

    // 0x14249a30e: add rax, rdx
    rax = v23486;

    // 0x14249a323: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16624;

    // 0x14249a343: add rcx, rdx
    rcx = v23533;

    // 0x14249a346: imul rcx, qword ptr [rbp - 0x58]
    rcx = v23535;

    // 0x14249a35b: imul rsi, rdi
    rsi = t412;

    // 0x14249a35f: sub rdx, rsi
    rdx = t413;

    // 0x14249a36c: add rdi, rdx
    rdi = t414;

    // 0x14249a36f: imul rdi, r8
    rdi = v23579;

    // 0x14249a373: sub rdx, rdi
    rdx = t415;

    // 0x14249a380: add r8, rdx
    r8 = t416;

    // 0x14249a383: imul r8, r9
    r8 = v23601;

    // 0x14249a387: sub rdx, r8
    rdx = t417;

    // 0x14249a394: add r9, rdx
    r9 = t418;

    // 0x14249a397: imul r9, r10
    r9 = 0x0;

    // 0x14249a39b: sub rdx, r9
    rdx = v23613;

    // 0x14249a3a8: add r10, rdx
    r10 = t419;

    // 0x14249a3ab: imul r10, rbx
    r10 = 0x0;

    // 0x14249a3af: add rax, qword ptr [rbp - 0xb8]
    rax = v14333;

    // 0x14249a3b9: add rax, rsi
    rax = t420;

    // 0x14249a3bc: add rax, rdi
    rax = t421;

    // 0x14249a3bf: add rax, r8
    rax = t422;

    // 0x14249a3c2: add rax, r9
    rax = v23689;

    // 0x14249a3c5: add rax, r10
    rax = v23697;

    // 0x14249a3d2: add rcx, rax
    rcx = t423;

    // 0x14249a3d5: add rcx, r15
    rcx = t424;

    // 0x14249a3df: pop rbp
    rbp = v14044;

    // 0x142b5c1b0: mov rbp, rsp
    rbp = v23744;

    // 0x142b5c1b3: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x142b5c1ba: mov rax, qword ptr [r12]
    rax = v23041;

    // 0x142b5c1c5: mov rax, qword ptr [r12 + 8]
    rax = v23054;

    // 0x142b5c1d1: mov rax, qword ptr [r12 + 0x30]
    rax = v23067;

    // 0x14045ce04: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xce;
    *(uint64_t*)0x7fff001fee38 = 0x14045ce09;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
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
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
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
    *(uint8_t*)0x7fff001fee97 = t439;
    *(uint8_t*)0x7fff001fee96 = t440;
    *(uint8_t*)0x7fff001fee95 = t441;
    *(uint8_t*)0x7fff001fee94 = t442;
    *(uint8_t*)0x7fff001fee93 = t443;
    *(uint8_t*)0x7fff001fee92 = t444;
    *(uint8_t*)0x7fff001fee91 = t445;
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
    *(uint8_t*)0x7fff001feecf = t446;
    *(uint8_t*)0x7fff001feece = t447;
    *(uint8_t*)0x7fff001feecd = t448;
    *(uint8_t*)0x7fff001feecc = t449;
    *(uint8_t*)0x7fff001feecb = t450;
    *(uint8_t*)0x7fff001feeca = t451;
    *(uint8_t*)0x7fff001feec9 = t452;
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
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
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
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t467;
    *(uint8_t*)0x7fff001fef3e = t468;
    *(uint8_t*)0x7fff001fef3d = t469;
    *(uint8_t*)0x7fff001fef3c = t470;
    *(uint8_t*)0x7fff001fef3b = t471;
    *(uint8_t*)0x7fff001fef3a = t472;
    *(uint8_t*)0x7fff001fef39 = t473;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t474;
    *(uint8_t*)0x7fff001fef46 = t475;
    *(uint8_t*)0x7fff001fef45 = t476;
    *(uint8_t*)0x7fff001fef44 = t477;
    *(uint8_t*)0x7fff001fef43 = t478;
    *(uint8_t*)0x7fff001fef42 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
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
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t488;
    *(uint8_t*)0x7fff001fef96 = t489;
    *(uint8_t*)0x7fff001fef95 = t490;
    *(uint8_t*)0x7fff001fef94 = t491;
    *(uint8_t*)0x7fff001fef93 = t492;
    *(uint8_t*)0x7fff001fef92 = t493;
    *(uint8_t*)0x7fff001fef91 = t494;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t495;
    *(uint8_t*)0x7fff001fef9e = t496;
    *(uint8_t*)0x7fff001fef9d = t497;
    *(uint8_t*)0x7fff001fef9c = t498;
    *(uint8_t*)0x7fff001fef9b = t499;
    *(uint8_t*)0x7fff001fef9a = t500;
    *(uint8_t*)0x7fff001fef99 = t501;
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
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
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

    // 0x14045ce13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418ffb1e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418ffb2f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428ee3fc: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428ee40b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1428ee417: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1428ee423: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t509;
    *(uint8_t*)0x7fff001fed26 = t510;
    *(uint8_t*)0x7fff001fed25 = t511;
    *(uint8_t*)0x7fff001fed24 = t512;
    *(uint8_t*)0x7fff001fed23 = t513;
    *(uint8_t*)0x7fff001fed22 = t514;
    *(uint8_t*)0x7fff001fed21 = t515;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x1428ee432: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t516;
    *(uint8_t*)0x7fff001fedce = t517;
    *(uint8_t*)0x7fff001fedcd = t518;
    *(uint8_t*)0x7fff001fedcc = t519;
    *(uint8_t*)0x7fff001fedcb = t520;
    *(uint8_t*)0x7fff001fedca = t521;
    *(uint8_t*)0x7fff001fedc9 = t522;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1428ee45f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf3706a268e4abc66;

    // 0x1428ee462: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2846;

    // 0x1428ee477: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2891;

    // 0x1428ee492: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2844;

    // 0x1428ee4ac: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t523;
    *(uint8_t*)0x7fff001fed1e = t524;
    *(uint8_t*)0x7fff001fed1d = t525;
    *(uint8_t*)0x7fff001fed1c = t526;
    *(uint8_t*)0x7fff001fed1b = t527;
    *(uint8_t*)0x7fff001fed1a = t528;
    *(uint8_t*)0x7fff001fed19 = t529;
    *(uint64_t*)0x7fff001fed18 = v2965;

    // 0x1428ee4bb: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2984;

    // 0x1428ee4ca: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t530;
    *(uint8_t*)0x7fff001fed16 = t531;
    *(uint8_t*)0x7fff001fed15 = t532;
    *(uint8_t*)0x7fff001fed14 = t533;
    *(uint8_t*)0x7fff001fed13 = t534;
    *(uint8_t*)0x7fff001fed12 = t535;
    *(uint8_t*)0x7fff001fed11 = t536;
    *(uint64_t*)0x7fff001fed10 = v2997;

    // 0x1428ee4d9: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3010;

    // 0x1428ee4e8: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t537;
    *(uint8_t*)0x7fff001fed06 = t538;
    *(uint8_t*)0x7fff001fed05 = t539;
    *(uint8_t*)0x7fff001fed04 = t540;
    *(uint8_t*)0x7fff001fed03 = t541;
    *(uint8_t*)0x7fff001fed02 = t542;
    *(uint8_t*)0x7fff001fed01 = t543;
    *(uint64_t*)0x7fff001fed00 = v3023;

    // 0x1428ee4f7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t544;
    *(uint8_t*)0x7fff001fecfe = t545;
    *(uint8_t*)0x7fff001fecfd = t546;
    *(uint8_t*)0x7fff001fecfc = t547;
    *(uint8_t*)0x7fff001fecfb = t548;
    *(uint8_t*)0x7fff001fecfa = t549;
    *(uint8_t*)0x7fff001fecf9 = t550;
    *(uint64_t*)0x7fff001fecf8 = v3036;

    // 0x1428ee506: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t551;
    *(uint8_t*)0x7fff001fedd6 = t552;
    *(uint8_t*)0x7fff001fedd5 = t553;
    *(uint8_t*)0x7fff001fedd4 = t554;
    *(uint8_t*)0x7fff001fedd3 = t555;
    *(uint8_t*)0x7fff001fedd2 = t556;
    *(uint8_t*)0x7fff001fedd1 = t557;
    *(uint64_t*)0x7fff001fedd0 = v3049;

    // 0x1428ee512: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3062;

    // 0x1428ee521: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t558;
    *(uint8_t*)0x7fff001feda6 = t559;
    *(uint8_t*)0x7fff001feda5 = t560;
    *(uint8_t*)0x7fff001feda4 = t561;
    *(uint8_t*)0x7fff001feda3 = t562;
    *(uint8_t*)0x7fff001feda2 = t563;
    *(uint8_t*)0x7fff001feda1 = t564;
    *(uint64_t*)0x7fff001feda0 = v3075;

    // 0x1428ee530: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t565;
    *(uint8_t*)0x7fff001fecf6 = t566;
    *(uint8_t*)0x7fff001fecf5 = t567;
    *(uint8_t*)0x7fff001fecf4 = t568;
    *(uint8_t*)0x7fff001fecf3 = t569;
    *(uint8_t*)0x7fff001fecf2 = t570;
    *(uint8_t*)0x7fff001fecf1 = t571;
    *(uint64_t*)0x7fff001fecf0 = v3088;

    // 0x1428ee546: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3103;

    // 0x1428ee5bf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3231;

    // 0x1428ee613: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3165;

    // 0x1428ee66d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3443;

    // 0x1428ee67b: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v3470;

    // 0x1428ee6ed: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3601;

    // 0x1428ee72a: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3570;

    // 0x1428ee73d: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3701;

    // 0x1428ee77a: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1428ee78d: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3799;

    // 0x1428ee7a3: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1428ee7a7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3823;

    // 0x1428ee7d1: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2887;

    // 0x1428ee81d: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3926;

    // 0x1428ee840: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x1428ee8aa: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4157;

    // 0x1428ee8cb: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3116;

    // 0x1428ee8e1: mov byte ptr [rsi + r11], al
    *(uint8_t*)0x7fff001ff05c = 0x0;

    // 0x1428ee94a: mov byte ptr [rcx + r11], al
    *(uint8_t*)0x7fff001ff047 = 0x0;

    // 0x1428eea94: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428eeacd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4801;

    // 0x1428eeaec: mov edi, r8d
    *(bytes<0>*)<sym> = t572;

    // 0x1428eeaef: and edi, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x1428eeaf1: add edi, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1428eeb29: and r8d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x1428eeb30: mov esi, r11d
    *(bytes<0>*)<sym> = t576;

    // 0x1428eeb33: and esi, 1
    *(bytes<0>*)<sym> = t577;

    // 0x1428eeb36: lea esi, [rsi + r8*2]
    *(bytes<0>*)<sym> = t578;

    // 0x1428eeb3a: and r11d, 0xe00000
    *(bytes<0>*)<sym> = t579;

    // 0x1428eeb41: or r11d, esi
    *(bytes<0>*)<sym> = t580;

    // 0x1428eeb4b: cmp r9, rdi
    *(bytes<0>*)<sym> = t581;

    // 0x1428eeb4e: adc r11d, 0
    *(bytes<0>*)<sym> = t582;

    // 0x1428eeb52: cmp rcx, r9
    *(bytes<0>*)<sym> = t583;

    // 0x1428eeb55: adc r11d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x1428eebb6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5073;

    // 0x1428eebbe: mov qword ptr [rsi + r9], r8
    *(uint64_t*)0x7fff001fece0 = v5061;

    // 0x1428eec5c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5270;

    // 0x1428eec66: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5289;

    // 0x1428eec7a: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v5258;

    // 0x1428eec92: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5214;

    // 0x1428eecdf: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5450;

    // 0x1428eedd7: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5448;

    // 0x1428eedde: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v5518;

    // 0x1428eedfa: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5787;

    // 0x1428eee1b: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v5838;

    // 0x1428eef23: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v5468;

    // 0x1428eef2d: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6153;

    // 0x1428eef35: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v6171;

    // 0x1428eef42: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6188;

    // 0x1428eef4c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6208;

    // 0x1428eef69: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6255;

    // 0x1428ef05c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6406;

    // 0x1428ef066: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6518;

    // 0x1428ef11d: mov qword ptr [rsi], r14
    *(uint64_t*)0x7fff001fee40 = v6526;

    // 0x1428ef120: mov qword ptr [rsi + 8], r13
    *(uint64_t*)0x7fff001fee48 = v6722;

    // 0x1428ef16a: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t585;
    *(uint8_t*)0x7fff001fee76 = t586;
    *(uint8_t*)0x7fff001fee75 = t587;
    *(uint8_t*)0x7fff001fee74 = t588;
    *(uint8_t*)0x7fff001fee73 = t589;
    *(uint8_t*)0x7fff001fee72 = t590;
    *(uint8_t*)0x7fff001fee71 = t591;
    *(uint64_t*)0x7fff001fee70 = v6848;

    // 0x1428ef1c1: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t592;
    *(uint8_t*)0x7fff001fef2e = t593;
    *(uint8_t*)0x7fff001fef2d = t594;
    *(uint8_t*)0x7fff001fef2c = t595;
    *(uint8_t*)0x7fff001fef2b = t596;
    *(uint8_t*)0x7fff001fef2a = t597;
    *(uint8_t*)0x7fff001fef29 = t598;
    *(uint64_t*)0x7fff001fef28 = v6919;

    // 0x1428ef209: mov qword ptr [r13 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6990;

    // 0x1428ef22c: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t599;
    *(uint8_t*)0x7fff001fef3e = t600;
    *(uint8_t*)0x7fff001fef3d = t601;
    *(uint8_t*)0x7fff001fef3c = t602;
    *(uint8_t*)0x7fff001fef3b = t603;
    *(uint8_t*)0x7fff001fef3a = t604;
    *(uint8_t*)0x7fff001fef39 = t605;
    *(uint64_t*)0x7fff001fef38 = v7021;

    // 0x1428ef248: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t606;
    *(uint8_t*)0x7fff001fef46 = t607;
    *(uint8_t*)0x7fff001fef45 = t608;
    *(uint8_t*)0x7fff001fef44 = t609;
    *(uint8_t*)0x7fff001fef43 = t610;
    *(uint8_t*)0x7fff001fef42 = t611;
    *(uint8_t*)0x7fff001fef41 = t612;
    *(uint64_t*)0x7fff001fef40 = v7056;

    // 0x1428ef2db: mov qword ptr [r13 + 0x128], rbx
    *(uint64_t*)0x7fff001fef68 = v7159;

    // 0x1428ef2fe: mov qword ptr [r13 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t613;
    *(uint8_t*)0x7fff001fef9e = t614;
    *(uint8_t*)0x7fff001fef9d = t615;
    *(uint8_t*)0x7fff001fef9c = t616;
    *(uint8_t*)0x7fff001fef9b = t617;
    *(uint8_t*)0x7fff001fef9a = t618;
    *(uint8_t*)0x7fff001fef99 = t619;
    *(uint64_t*)0x7fff001fef98 = v7190;

    // 0x1428ef33e: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t620;
    *(uint8_t*)0x7fff001fefb6 = t621;
    *(uint8_t*)0x7fff001fefb5 = t622;
    *(uint8_t*)0x7fff001fefb4 = t623;
    *(uint8_t*)0x7fff001fefb3 = t624;
    *(uint8_t*)0x7fff001fefb2 = t625;
    *(uint8_t*)0x7fff001fefb1 = t626;
    *(uint64_t*)0x7fff001fefb0 = v7262;

    // 0x1428ef3c9: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7437;

    // 0x1413368b0: push rbp
    *(uint8_t*)0x7fff001fee37 = t627;
    *(uint8_t*)0x7fff001fee36 = t628;
    *(uint8_t*)0x7fff001fee35 = t629;
    *(uint8_t*)0x7fff001fee34 = t630;
    *(uint8_t*)0x7fff001fee33 = t631;
    *(uint8_t*)0x7fff001fee32 = t632;
    *(uint8_t*)0x7fff001fee31 = t633;
    *(uint64_t*)0x7fff001fee30 = v7544;

    // 0x1413368c3: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v7571;

    // 0x1413368cf: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v7584;

    // 0x1413368de: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7597;

    // 0x1413368f0: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7612;

    // 0x1413369b9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7749;

    // 0x141336ab2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8053;

    // 0x141336b06: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbf94b024f6feb768;

    // 0x141336b17: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8241;

    // 0x141336b34: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa97866f2e6e8bee8;

    // 0x141336b62: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v8097;

    // 0x141336b6c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8364;

    // 0x141336b77: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8377;

    // 0x141336b7f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t634;
    *(uint8_t*)0x7fff001fed3e = t635;
    *(uint8_t*)0x7fff001fed3d = t636;
    *(uint8_t*)0x7fff001fed3c = t637;
    *(uint8_t*)0x7fff001fed3b = t638;
    *(uint8_t*)0x7fff001fed3a = t639;
    *(uint8_t*)0x7fff001fed39 = t640;
    *(uint64_t*)0x7fff001fed38 = v8390;

    // 0x141336b8d: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v8403;

    // 0x141336b9b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t641;
    *(uint8_t*)0x7fff001fed1e = t642;
    *(uint8_t*)0x7fff001fed1d = t643;
    *(uint8_t*)0x7fff001fed1c = t644;
    *(uint8_t*)0x7fff001fed1b = t645;
    *(uint8_t*)0x7fff001fed1a = t646;
    *(uint8_t*)0x7fff001fed19 = t647;
    *(uint64_t*)0x7fff001fed18 = v8416;

    // 0x141336ba9: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v8429;

    // 0x141336bb7: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v8442;

    // 0x141336bc5: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t648;
    *(uint8_t*)0x7fff001fecde = t649;
    *(uint8_t*)0x7fff001fecdd = t650;
    *(uint8_t*)0x7fff001fecdc = t651;
    *(uint8_t*)0x7fff001fecdb = t652;
    *(uint8_t*)0x7fff001fecda = t653;
    *(uint8_t*)0x7fff001fecd9 = t654;
    *(uint64_t*)0x7fff001fecd8 = v8455;

    // 0x141336bd3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t655;
    *(uint8_t*)0x7fff001feda6 = t656;
    *(uint8_t*)0x7fff001feda5 = t657;
    *(uint8_t*)0x7fff001feda4 = t658;
    *(uint8_t*)0x7fff001feda3 = t659;
    *(uint8_t*)0x7fff001feda2 = t660;
    *(uint8_t*)0x7fff001feda1 = t661;
    *(uint64_t*)0x7fff001feda0 = v8468;

    // 0x141336be8: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v8483;

    // 0x141336c00: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v8293;

    // 0x141336c08: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8523;

    // 0x141336c2b: test r11, r11
    *(bytes<0>*)<sym> = v7932;

    // 0x141336c34: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8573;

    // 0x141336d42: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v8658;

    // 0x141336d75: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141336dca: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v9065;

    // 0x141336e33: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v9199;

    // 0x141336e5c: mov dword ptr [rbp - 0x84], ecx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x141336eb6: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v7627;

    // 0x141336ef5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141336efb: mov dword ptr [rbp - 0x7c], edx
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x141336f2a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v9502;

    // 0x141336f38: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v9531;

    // 0x141336f86: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v8981;

    // 0x141337035: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v9827;

    // 0x141337053: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v9867;

    // 0x14133705d: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v9622;

    // 0x1413370c6: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v10001;

    // 0x1413370f7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10061;

    // 0x141337105: mov qword ptr [rbp - 0x130], r10
    *(uint64_t*)0x7fff001fed00 = v10090;

    // 0x141337116: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v10108;

    // 0x141337145: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v10166;

    // 0x141337150: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v10162;

    // 0x141337170: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10220;

    // 0x14133717b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v10242;

    // 0x141337244: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v10478;

    // 0x14133728e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdcf69376e09650b5;

    // 0x14133729f: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v10581;

    // 0x1413372d7: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v10652;

    // 0x1413372fe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10708;

    // 0x1413373d2: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v10941;

    // 0x141337420: cmp r13, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x14133746d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t663;
    *(uint8_t*)0x7fff001fed5e = t664;
    *(uint8_t*)0x7fff001fed5d = t665;
    *(uint8_t*)0x7fff001fed5c = t666;
    *(uint8_t*)0x7fff001fed5b = t667;
    *(uint8_t*)0x7fff001fed5a = t668;
    *(uint8_t*)0x7fff001fed59 = t669;
    *(uint64_t*)0x7fff001fed58 = v11124;

    // 0x1413374cc: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v11106;

    // 0x1413374d7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11279;

    // 0x141337522: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v11350;

    // 0x1413375b9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11498;

    // 0x14133760d: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v11652;

    // 0x14133772d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v12017;

    // 0x14133774b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12071;

    // 0x14133781c: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v11339;

    // 0x1413378c9: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v12563;

    // 0x141337922: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12634;

    // 0x141337aa5: mov qword ptr [rdx], rdi
    *(uint64_t*)0x7fff001fee40 = v13163;

    // 0x141337aac: mov qword ptr [rdx + 8], rdi
    *(uint64_t*)0x7fff001fee48 = v13176;

    // 0x141337ab4: mov qword ptr [rdx + 0x30], rdi
    *(uint64_t*)0x7fff001fee70 = v13189;

    // 0x141337abc: mov qword ptr [rdx + 0xe8], rdi
    *(uint64_t*)0x7fff001fef28 = v13202;

    // 0x141337ac3: mov qword ptr [rdx + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v12371;

    // 0x141337aca: mov qword ptr [rdx + 0x108], r9
    *(uint64_t*)0x7fff001fef48 = v12587;

    // 0x141337ad1: mov qword ptr [rdx + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v12909;

    // 0x141337ad8: mov qword ptr [rdx + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t670;
    *(uint8_t*)0x7fff001fef9e = t671;
    *(uint8_t*)0x7fff001fef9d = t672;
    *(uint8_t*)0x7fff001fef9c = t673;
    *(uint8_t*)0x7fff001fef9b = t674;
    *(uint8_t*)0x7fff001fef9a = t675;
    *(uint8_t*)0x7fff001fef99 = t676;
    *(uint64_t*)0x7fff001fef98 = v13111;

    // 0x141337b09: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t677;
    *(uint8_t*)0x7fff001fefb6 = t678;
    *(uint8_t*)0x7fff001fefb5 = t679;
    *(uint8_t*)0x7fff001fefb4 = t680;
    *(uint8_t*)0x7fff001fefb3 = t681;
    *(uint8_t*)0x7fff001fefb2 = t682;
    *(uint8_t*)0x7fff001fefb1 = t683;
    *(uint64_t*)0x7fff001fefb0 = v13317;

    // 0x141337bac: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13478;

    // 0x141337ca4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13811;

    // 0x14249856d: push rbp
    *(uint8_t*)0x7fff001fee37 = t684;
    *(uint8_t*)0x7fff001fee36 = t685;
    *(uint8_t*)0x7fff001fee35 = t686;
    *(uint8_t*)0x7fff001fee34 = t687;
    *(uint8_t*)0x7fff001fee33 = t688;
    *(uint8_t*)0x7fff001fee32 = t689;
    *(uint8_t*)0x7fff001fee31 = t690;
    *(uint64_t*)0x7fff001fee30 = v14044;

    // 0x142498580: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14071;

    // 0x14249858e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x30a63b23ba8bb1b7;

    // 0x142498591: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1424985a1: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdc7cd90adb5d769;

    // 0x1424985a7: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1424985b9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdc7cd90adb5d76a;

    // 0x1424985bf: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v14141;

    // 0x1424985d0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe8f5c2b28f20026a;

    // 0x1424985e4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x30a63b23ba8bb1b8;

    // 0x142498621: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x64;
    *(uint8_t*)0x7fff001fed2e = 0x6d;
    *(uint8_t*)0x7fff001fed2d = 0x81;
    *(uint8_t*)0x7fff001fed2c = 0x74;
    *(uint8_t*)0x7fff001fed2b = 0xeb;
    *(uint8_t*)0x7fff001fed2a = 0x34;
    *(uint8_t*)0x7fff001fed29 = 0xc;
    *(uint64_t*)0x7fff001fed28 = v14233;

    // 0x142498637: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v14266;

    // 0x142498649: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v14281;

    // 0x142498655: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v14294;

    // 0x142498661: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t691;
    *(uint8_t*)0x7fff001fee26 = t692;
    *(uint8_t*)0x7fff001fee25 = t693;
    *(uint8_t*)0x7fff001fee24 = t694;
    *(uint8_t*)0x7fff001fee23 = t695;
    *(uint8_t*)0x7fff001fee22 = t696;
    *(uint8_t*)0x7fff001fee21 = t697;
    *(uint64_t*)0x7fff001fee20 = v14307;

    // 0x14249866d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t698;
    *(uint8_t*)0x7fff001fed4e = t699;
    *(uint8_t*)0x7fff001fed4d = t700;
    *(uint8_t*)0x7fff001fed4c = t701;
    *(uint8_t*)0x7fff001fed4b = t702;
    *(uint8_t*)0x7fff001fed4a = t703;
    *(uint8_t*)0x7fff001fed49 = t704;
    *(uint64_t*)0x7fff001fed48 = v14320;

    // 0x14249867c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v14333;

    // 0x14249868b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v14346;

    // 0x14249869a: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v14359;

    // 0x1424986a6: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t705;
    *(uint8_t*)0x7fff001fedae = t706;
    *(uint8_t*)0x7fff001fedad = t707;
    *(uint8_t*)0x7fff001fedac = t708;
    *(uint8_t*)0x7fff001fedab = t709;
    *(uint8_t*)0x7fff001fedaa = t710;
    *(uint8_t*)0x7fff001feda9 = t711;
    *(uint64_t*)0x7fff001feda8 = v14372;

    // 0x1424986b5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t712;
    *(uint8_t*)0x7fff001fed86 = t713;
    *(uint8_t*)0x7fff001fed85 = t714;
    *(uint8_t*)0x7fff001fed84 = t715;
    *(uint8_t*)0x7fff001fed83 = t716;
    *(uint8_t*)0x7fff001fed82 = t717;
    *(uint8_t*)0x7fff001fed81 = t718;
    *(uint64_t*)0x7fff001fed80 = v14385;

    // 0x1424986c4: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14398;

    // 0x1424986d3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t719;
    *(uint8_t*)0x7fff001feda6 = t720;
    *(uint8_t*)0x7fff001feda5 = t721;
    *(uint8_t*)0x7fff001feda4 = t722;
    *(uint8_t*)0x7fff001feda3 = t723;
    *(uint8_t*)0x7fff001feda2 = t724;
    *(uint8_t*)0x7fff001feda1 = t725;
    *(uint64_t*)0x7fff001feda0 = v14411;

    // 0x1424986e2: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v14424;

    // 0x1424986f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t726;
    *(uint8_t*)0x7fff001fed3e = t727;
    *(uint8_t*)0x7fff001fed3d = t728;
    *(uint8_t*)0x7fff001fed3c = t729;
    *(uint8_t*)0x7fff001fed3b = t730;
    *(uint8_t*)0x7fff001fed3a = t731;
    *(uint8_t*)0x7fff001fed39 = t732;
    *(uint64_t*)0x7fff001fed38 = v14437;

    // 0x142498700: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t733;
    *(uint8_t*)0x7fff001fedbe = t734;
    *(uint8_t*)0x7fff001fedbd = t735;
    *(uint8_t*)0x7fff001fedbc = t736;
    *(uint8_t*)0x7fff001fedbb = t737;
    *(uint8_t*)0x7fff001fedba = t738;
    *(uint8_t*)0x7fff001fedb9 = t739;
    *(uint64_t*)0x7fff001fedb8 = v14450;

    // 0x14249870c: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t740;
    *(uint8_t*)0x7fff001fed36 = t741;
    *(uint8_t*)0x7fff001fed35 = t742;
    *(uint8_t*)0x7fff001fed34 = t743;
    *(uint8_t*)0x7fff001fed33 = t744;
    *(uint8_t*)0x7fff001fed32 = t745;
    *(uint8_t*)0x7fff001fed31 = t746;
    *(uint64_t*)0x7fff001fed30 = v14463;

    // 0x14249872f: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v13819;

    // 0x142498741: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142498761: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14249876c: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498790: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v14621;

    // 0x142498797: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14249879e: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424987d5: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v14190;

    // 0x1424987e0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14740;

    // 0x14249884e: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec37 = t747;
    *(uint8_t*)0x7fff001fec36 = t748;
    *(uint8_t*)0x7fff001fec35 = t749;
    *(uint8_t*)0x7fff001fec34 = t750;
    *(uint8_t*)0x7fff001fec33 = t751;
    *(uint8_t*)0x7fff001fec32 = t752;
    *(uint8_t*)0x7fff001fec31 = t753;
    *(uint64_t*)0x7fff001fec30 = v14849;

    // 0x14249887a: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fec37 = t754;
    *(uint8_t*)0x7fff001fec36 = t755;
    *(uint8_t*)0x7fff001fec35 = t756;
    *(uint8_t*)0x7fff001fec34 = t757;
    *(uint8_t*)0x7fff001fec33 = t758;
    *(uint8_t*)0x7fff001fec32 = t759;
    *(uint8_t*)0x7fff001fec31 = t760;
    *(uint64_t*)0x7fff001fec30 = v14895;

    // 0x1424988a6: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t761;
    *(uint8_t*)0x7fff001fec36 = t762;
    *(uint8_t*)0x7fff001fec35 = t763;
    *(uint8_t*)0x7fff001fec34 = t764;
    *(uint8_t*)0x7fff001fec33 = t765;
    *(uint8_t*)0x7fff001fec32 = t766;
    *(uint8_t*)0x7fff001fec31 = t767;
    *(uint64_t*)0x7fff001fec30 = v14939;

    // 0x1424988ba: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v14819;

    // 0x1424988d6: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fec30 = v14994;

    // 0x142498902: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t768;
    *(uint8_t*)0x7fff001fec36 = t769;
    *(uint8_t*)0x7fff001fec35 = t770;
    *(uint8_t*)0x7fff001fec34 = t771;
    *(uint8_t*)0x7fff001fec33 = t772;
    *(uint8_t*)0x7fff001fec32 = t773;
    *(uint8_t*)0x7fff001fec31 = t774;
    *(uint64_t*)0x7fff001fec30 = v15038;

    // 0x14249892b: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t775;
    *(uint8_t*)0x7fff001fec36 = t776;
    *(uint8_t*)0x7fff001fec35 = t777;
    *(uint8_t*)0x7fff001fec34 = t778;
    *(uint8_t*)0x7fff001fec33 = t779;
    *(uint8_t*)0x7fff001fec32 = t780;
    *(uint8_t*)0x7fff001fec31 = t781;
    *(uint64_t*)0x7fff001fec30 = v15082;

    // 0x142498957: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t782;
    *(uint8_t*)0x7fff001fec36 = t783;
    *(uint8_t*)0x7fff001fec35 = t784;
    *(uint8_t*)0x7fff001fec34 = t785;
    *(uint8_t*)0x7fff001fec33 = t786;
    *(uint8_t*)0x7fff001fec32 = t787;
    *(uint8_t*)0x7fff001fec31 = t788;
    *(uint64_t*)0x7fff001fec30 = v15126;

    // 0x142498983: mov qword ptr [rcx + rbx], rax
    *(uint8_t*)0x7fff001fec37 = t789;
    *(uint8_t*)0x7fff001fec36 = t790;
    *(uint8_t*)0x7fff001fec35 = t791;
    *(uint8_t*)0x7fff001fec34 = t792;
    *(uint8_t*)0x7fff001fec33 = t793;
    *(uint8_t*)0x7fff001fec32 = t794;
    *(uint8_t*)0x7fff001fec31 = t795;
    *(uint64_t*)0x7fff001fec30 = v15170;

    // 0x1424989c9: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v14192;

    // 0x1424989d3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15265;

    // 0x142498a26: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v15356;

    // 0x142498a2a: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v14171;

    // 0x142498a43: cmp dword ptr [rbp - 0x38], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498a4d: mov qword ptr [r9 + rdx], rcx
    *(uint64_t*)0x7fff001fec30 = v15297;

    // 0x142498a68: cmp dword ptr [rbp - 0x80], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498a6e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498aa3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15562;

    // 0x142498acd: imul r11d, dword ptr [rbp - 0x100], 0x67ec80a9
    *(bytes<0>*)<sym> = t796;

    // 0x142498af2: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v15660;

    // 0x142498b02: and r12d, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x142498b05: and ebx, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x142498b08: and ecx, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x142498b14: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = t798;
    *(uint8_t*)0x7fff001fec66 = t799;
    *(uint8_t*)0x7fff001fec65 = t800;
    *(uint8_t*)0x7fff001fec64 = t801;
    *(uint8_t*)0x7fff001fec63 = t802;
    *(uint8_t*)0x7fff001fec62 = t803;
    *(uint8_t*)0x7fff001fec61 = t804;
    *(uint64_t*)0x7fff001fec60 = v15625;

    // 0x142498b1b: shr esi, 0xe
    *(bytes<0>*)<sym> = t805;

    // 0x142498b21: and esi, r8d
    *(bytes<0>*)<sym> = t806;

    // 0x142498b2d: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b38: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b44: and ebx, r8d
    *(bytes<0>*)<sym> = t806;

    // 0x142498b4c: and r8d, edx
    *(bytes<0>*)<sym> = t807;

    // 0x142498b4f: shl edx, 0xe
    *(bytes<0>*)<sym> = t808;

    // 0x142498b52: or edx, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x142498b5b: shr ecx, 0x1c
    *(bytes<0>*)<sym> = t810;

    // 0x142498b62: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b6c: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b7c: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498b88: test eax, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142498ba2: movzx eax, cl
    *(bytes<0>*)<sym> = t811;
    *(bytes<0>*)<sym> = t812;

    // 0x142498ba5: shl eax, 0x1c
    *(bytes<0>*)<sym> = t813;

    // 0x142498ba8: and edx, 0xfffffff
    *(bytes<0>*)<sym> = t814;

    // 0x142498bae: or edx, eax
    *(bytes<0>*)<sym> = t815;

    // 0x142498bb8: sub eax, edx
    *(bytes<0>*)<sym> = t816;

    // 0x142498bba: add eax, 0x25a51fb3
    *(bytes<0>*)<sym> = t817;

    // 0x142498bd8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v16063;

    // 0x142498be9: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16083;

    // 0x142498c2b: mov qword ptr [rdx + r14], rcx
    *(uint64_t*)0x7fff001fec30 = v16154;

    // 0x142498c3d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16173;

    // 0x142498cdd: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v16352;

    // 0x142498cee: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v16221;

    // 0x142498d1e: mov dword ptr [r13 + rcx], eax
    *(uint8_t*)0x7fff001fec33 = t818;
    *(uint8_t*)0x7fff001fec32 = t819;
    *(uint8_t*)0x7fff001fec31 = t820;
    *(uint32_t*)0x7fff001fec30 = v16010;

    // 0x142498d2d: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v16314;

    // 0x142498d46: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v16480;

    // 0x142498d8d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9ebb958926cbc25a;

    // 0x142498d9e: movdqu xmmword ptr [r15 + r14], xmm0
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint128_t*)0x7fff001fec30 = 0x6982154d2fff392e;

    // 0x142498da8: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v16607;

    // 0x142498dd3: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v16639;

    // 0x142498e1a: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v16725;

    // 0x142498e6d: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fec30 = v16781;

    // 0x142498e7e: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0xba;
    *(uint8_t*)0x7fff001fec6e = 0x29;
    *(uint8_t*)0x7fff001fec6d = 0x92;
    *(uint8_t*)0x7fff001fec6c = 0x3d;
    *(uint8_t*)0x7fff001fec6b = 0x5a;
    *(uint8_t*)0x7fff001fec6a = 0xbf;
    *(uint8_t*)0x7fff001fec69 = 0x2c;
    *(uint64_t*)0x7fff001fec68 = v16820;

    // 0x142498e99: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd8;
    *(uint8_t*)0x7fff001fed5e = 0x5a;
    *(uint8_t*)0x7fff001fed5d = 0x45;
    *(uint8_t*)0x7fff001fed5c = 0x67;
    *(uint8_t*)0x7fff001fed5b = 0x89;
    *(uint8_t*)0x7fff001fed5a = 0x95;
    *(uint8_t*)0x7fff001fed59 = 0x50;
    *(uint64_t*)0x7fff001fed58 = v16850;

    // 0x142498f0e: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0xcf;
    *(uint8_t*)0x7fff001fec9e = 0xc4;
    *(uint8_t*)0x7fff001fec9d = 0xa8;
    *(uint8_t*)0x7fff001fec9c = 0x20;
    *(uint8_t*)0x7fff001fec9b = 0x41;
    *(uint8_t*)0x7fff001fec9a = 0xda;
    *(uint8_t*)0x7fff001fec99 = 0x45;
    *(uint64_t*)0x7fff001fec98 = v16968;

    // 0x142498f37: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x3b;
    *(uint8_t*)0x7fff001fec96 = 0xa2;
    *(uint8_t*)0x7fff001fec95 = 0x31;
    *(uint8_t*)0x7fff001fec94 = 0x57;
    *(uint8_t*)0x7fff001fec93 = 0x77;
    *(uint8_t*)0x7fff001fec92 = 0x8d;
    *(uint8_t*)0x7fff001fec91 = 0x91;
    *(uint64_t*)0x7fff001fec90 = v17027;

    // 0x142498f45: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001fec37 = 0x3b;
    *(uint8_t*)0x7fff001fec36 = 0xa2;
    *(uint8_t*)0x7fff001fec35 = 0x31;
    *(uint8_t*)0x7fff001fec34 = 0x57;
    *(uint8_t*)0x7fff001fec33 = 0x77;
    *(uint8_t*)0x7fff001fec32 = 0x8d;
    *(uint8_t*)0x7fff001fec31 = 0x91;
    *(uint64_t*)0x7fff001fec30 = v17046;

    // 0x142498f5d: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x3b;
    *(uint8_t*)0x7fff001fec7e = 0xa2;
    *(uint8_t*)0x7fff001fec7d = 0x31;
    *(uint8_t*)0x7fff001fec7c = 0x57;
    *(uint8_t*)0x7fff001fec7b = 0x77;
    *(uint8_t*)0x7fff001fec7a = 0x8d;
    *(uint8_t*)0x7fff001fec79 = 0x91;
    *(uint64_t*)0x7fff001fec78 = v17067;

    // 0x142498f6a: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x378d91c2;

    // 0x142498f84: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2e88c55d;

    // 0x142498ff1: cmp eax, edx
    *(bytes<0>*)<sym> = 0x10;

    // 0x142499006: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142499046: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe2;

    // 0x142499084: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17539;

    // 0x1424990c3: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16624;

    // 0x1424991d9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v17810;

    // 0x14249920b: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17974;

    // 0x142499229: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18014;

    // 0x14249928b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v18142;

    // 0x14249929f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v18164;

    // 0x1424992e2: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xed;
    *(uint64_t*)0x7fff001fec88 = v18263;

    // 0x1424993c4: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x1b;
    *(uint8_t*)0x7fff001fed69 = 0xd;
    *(uint64_t*)0x7fff001fed68 = v18505;

    // 0x14249947d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t821;
    *(uint8_t*)0x7fff001fecd6 = t822;
    *(uint8_t*)0x7fff001fecd5 = t823;
    *(uint8_t*)0x7fff001fecd4 = t824;
    *(uint8_t*)0x7fff001fecd3 = t825;
    *(uint8_t*)0x7fff001fecd2 = t826;
    *(uint8_t*)0x7fff001fecd1 = t827;
    *(uint64_t*)0x7fff001fecd0 = v18707;

    // 0x14249949e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t828;
    *(uint8_t*)0x7fff001fecde = t829;
    *(uint8_t*)0x7fff001fecdd = t830;
    *(uint8_t*)0x7fff001fecdc = t831;
    *(uint8_t*)0x7fff001fecdb = t832;
    *(uint8_t*)0x7fff001fecda = t833;
    *(uint8_t*)0x7fff001fecd9 = t834;
    *(uint64_t*)0x7fff001fecd8 = v18747;

    // 0x1424994a9: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18767;

    // 0x1424994bb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18788;

    // 0x14249951e: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t835;
    *(uint8_t*)0x7fff001fece6 = t836;
    *(uint8_t*)0x7fff001fece5 = t837;
    *(uint8_t*)0x7fff001fece4 = t838;
    *(uint8_t*)0x7fff001fece3 = t839;
    *(uint8_t*)0x7fff001fece2 = t840;
    *(uint8_t*)0x7fff001fece1 = t841;
    *(uint64_t*)0x7fff001fece0 = v18907;

    // 0x142499529: movzx edi, dil
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x142499552: and r8d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x142499555: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t845;
    *(uint8_t*)0x7fff001fed9e = t846;
    *(uint8_t*)0x7fff001fed9d = t847;
    *(uint8_t*)0x7fff001fed9c = t848;
    *(uint8_t*)0x7fff001fed9b = t849;
    *(uint8_t*)0x7fff001fed9a = t850;
    *(uint8_t*)0x7fff001fed99 = t851;
    *(uint64_t*)0x7fff001fed98 = v18972;

    // 0x142499566: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t852;
    *(uint8_t*)0x7fff001fecae = t853;
    *(uint8_t*)0x7fff001fecad = t854;
    *(uint8_t*)0x7fff001fecac = t855;
    *(uint8_t*)0x7fff001fecab = t856;
    *(uint8_t*)0x7fff001fecaa = t857;
    *(uint8_t*)0x7fff001feca9 = t858;
    *(uint64_t*)0x7fff001feca8 = v19001;

    // 0x1424995ef: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x5c;
    *(uint8_t*)0x7fff001fecfe = 0x19;
    *(uint8_t*)0x7fff001fecfd = 0x8c;
    *(uint8_t*)0x7fff001fecfc = 0x1b;
    *(uint8_t*)0x7fff001fecfb = 0xfd;
    *(uint8_t*)0x7fff001fecfa = 0x37;
    *(uint8_t*)0x7fff001fecf9 = 0x82;
    *(uint64_t*)0x7fff001fecf8 = v19160;

    // 0x14249963b: mov dword ptr [rbp - 0xec], ecx
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x14249967d: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x36;
    *(uint8_t*)0x7fff001fed06 = 0x67;
    *(uint8_t*)0x7fff001fed05 = 0x99;
    *(uint8_t*)0x7fff001fed04 = 0xf1;
    *(uint8_t*)0x7fff001fed03 = 0xe8;
    *(uint8_t*)0x7fff001fed02 = 0x95;
    *(uint8_t*)0x7fff001fed01 = 0xc8;
    *(uint64_t*)0x7fff001fed00 = v19325;

    // 0x14249969b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v19376;

    // 0x1424996ca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v19438;

    // 0x1424996d8: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xb;
    *(uint8_t*)0x7fff001fecce = 0x7d;
    *(uint8_t*)0x7fff001feccd = 0xc1;
    *(uint8_t*)0x7fff001feccc = 0xac;
    *(uint8_t*)0x7fff001feccb = 0xc6;
    *(uint8_t*)0x7fff001fecca = 0x36;
    *(uint8_t*)0x7fff001fecc9 = 0xd7;
    *(uint64_t*)0x7fff001fecc8 = v19467;

    // 0x14249981c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19831;

    // 0x14249985a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v19912;

    // 0x142499868: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x76;
    *(uint8_t*)0x7fff001fecee = 0x54;
    *(uint8_t*)0x7fff001feced = 0xc6;
    *(uint8_t*)0x7fff001fecec = 0x59;
    *(uint8_t*)0x7fff001feceb = 0xea;
    *(uint8_t*)0x7fff001fecea = 0x49;
    *(uint8_t*)0x7fff001fece9 = 0xf4;
    *(uint64_t*)0x7fff001fece8 = v19943;

    // 0x142499892: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t859;
    *(uint8_t*)0x7fff001fecf6 = t860;
    *(uint8_t*)0x7fff001fecf5 = t861;
    *(uint8_t*)0x7fff001fecf4 = t862;
    *(uint8_t*)0x7fff001fecf3 = t863;
    *(uint8_t*)0x7fff001fecf2 = t864;
    *(uint8_t*)0x7fff001fecf1 = t865;
    *(uint64_t*)0x7fff001fecf0 = v20009;

    // 0x14249990d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t866;
    *(uint8_t*)0x7fff001fee0e = t867;
    *(uint8_t*)0x7fff001fee0d = t868;
    *(uint8_t*)0x7fff001fee0c = t869;
    *(uint8_t*)0x7fff001fee0b = t870;
    *(uint8_t*)0x7fff001fee0a = t871;
    *(uint8_t*)0x7fff001fee09 = t872;
    *(uint64_t*)0x7fff001fee08 = v20130;

    // 0x142499958: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142499961: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999ac: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999bc: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999c8: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424999d7: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142499a8c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t873;
    *(uint8_t*)0x7fff001fed76 = t874;
    *(uint8_t*)0x7fff001fed75 = t875;
    *(uint8_t*)0x7fff001fed74 = t876;
    *(uint8_t*)0x7fff001fed73 = t877;
    *(uint8_t*)0x7fff001fed72 = t878;
    *(uint8_t*)0x7fff001fed71 = t879;
    *(uint64_t*)0x7fff001fed70 = v20737;

    // 0x142499a9a: mov eax, r12d
    *(bytes<0>*)<sym> = t880;

    // 0x142499a9d: and eax, 0x1cd5876b
    *(bytes<0>*)<sym> = t881;

    // 0x142499aa2: add eax, eax
    *(bytes<0>*)<sym> = t882;

    // 0x142499aa9: lea ebx, [r12 + rdx]
    *(bytes<0>*)<sym> = t883;

    // 0x142499ab2: and ebx, ecx
    *(bytes<0>*)<sym> = t884;

    // 0x142499ab4: neg eax
    *(bytes<0>*)<sym> = t885;

    // 0x142499ab6: add eax, r12d
    *(bytes<0>*)<sym> = t886;

    // 0x142499ab9: add eax, 0x3cd5876b
    *(bytes<0>*)<sym> = t887;

    // 0x142499abe: and eax, ecx
    *(bytes<0>*)<sym> = t888;

    // 0x142499ace: and ecx, 0x32a91127
    *(bytes<0>*)<sym> = t889;

    // 0x142499ad6: cmp ebx, edx
    *(bytes<0>*)<sym> = t890;

    // 0x142499ade: cmp eax, ebx
    *(bytes<0>*)<sym> = t891;

    // 0x142499ae3: add edi, esi
    *(bytes<0>*)<sym> = t892;

    // 0x142499aeb: lea r10d, [rdi + r9]
    *(bytes<0>*)<sym> = t893;

    // 0x142499af2: sub r10d, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x142499af5: sub r10d, edx
    *(bytes<0>*)<sym> = t895;

    // 0x142499b08: and ebx, r10d
    *(bytes<0>*)<sym> = t896;

    // 0x142499b0b: and r8d, r10d
    *(bytes<0>*)<sym> = t897;

    // 0x142499b1b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t898;

    // 0x142499b28: cmp ebx, r9d
    *(bytes<0>*)<sym> = t899;

    // 0x142499b32: add ecx, edx
    *(bytes<0>*)<sym> = t900;

    // 0x142499b34: neg ecx
    *(bytes<0>*)<sym> = t901;

    // 0x142499b36: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t902;

    // 0x142499b41: cmp r8d, ebx
    *(bytes<0>*)<sym> = t903;

    // 0x142499b58: movzx ecx, dil
    *(bytes<0>*)<sym> = t904;
    *(bytes<0>*)<sym> = t905;

    // 0x142499b90: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x25;
    *(uint8_t*)0x7fff001fed16 = 0xb0;
    *(uint8_t*)0x7fff001fed15 = 0xbf;
    *(uint8_t*)0x7fff001fed14 = 0x66;
    *(uint8_t*)0x7fff001fed13 = 0xd6;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0x5f;
    *(uint64_t*)0x7fff001fed10 = v21123;

    // 0x142499bab: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xb;
    *(uint8_t*)0x7fff001fed0e = 0x91;
    *(uint8_t*)0x7fff001fed0d = 0x71;
    *(uint8_t*)0x7fff001fed0c = 0x88;
    *(uint8_t*)0x7fff001fed0b = 0x25;
    *(uint8_t*)0x7fff001fed0a = 0xdf;
    *(uint8_t*)0x7fff001fed09 = 0x96;
    *(uint64_t*)0x7fff001fed08 = v21153;

    // 0x142499be3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21216;

    // 0x142499c0b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t906;
    *(uint8_t*)0x7fff001fed56 = t907;
    *(uint8_t*)0x7fff001fed55 = t908;
    *(uint8_t*)0x7fff001fed54 = t909;
    *(uint8_t*)0x7fff001fed53 = t910;
    *(uint8_t*)0x7fff001fed52 = t911;
    *(uint8_t*)0x7fff001fed51 = t912;
    *(uint64_t*)0x7fff001fed50 = v21285;

    // 0x142499c5c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t913;
    *(uint8_t*)0x7fff001fed8e = t914;
    *(uint8_t*)0x7fff001fed8d = t915;
    *(uint8_t*)0x7fff001fed8c = t916;
    *(uint8_t*)0x7fff001fed8b = t917;
    *(uint8_t*)0x7fff001fed8a = t918;
    *(uint8_t*)0x7fff001fed89 = t919;
    *(uint64_t*)0x7fff001fed88 = v21374;

    // 0x142499cac: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v21454;

    // 0x142499cc4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t920;
    *(uint8_t*)0x7fff001fedce = t921;
    *(uint8_t*)0x7fff001fedcd = t922;
    *(uint8_t*)0x7fff001fedcc = t923;
    *(uint8_t*)0x7fff001fedcb = t924;
    *(uint8_t*)0x7fff001fedca = t925;
    *(uint8_t*)0x7fff001fedc9 = t926;
    *(uint64_t*)0x7fff001fedc8 = v21489;

    // 0x142499cef: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xf78d91e2;

    // 0x142499cf8: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x1;

    // 0x142499d20: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2e88c55e;

    // 0x142499d2e: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x2e88c55e;

    // 0x142499d3c: test edi, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x11740000;

    // 0x142499d49: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xd1740000;

    // 0x142499db2: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t927;
    *(uint8_t*)0x7fff001fed96 = t928;
    *(uint8_t*)0x7fff001fed95 = t929;
    *(uint8_t*)0x7fff001fed94 = t930;
    *(uint8_t*)0x7fff001fed93 = t931;
    *(uint8_t*)0x7fff001fed92 = t932;
    *(uint8_t*)0x7fff001fed91 = t933;
    *(uint64_t*)0x7fff001fed90 = v21834;

    // 0x142499e3e: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t934;
    *(uint8_t*)0x7fff001fedc6 = t935;
    *(uint8_t*)0x7fff001fedc5 = t936;
    *(uint8_t*)0x7fff001fedc4 = t937;
    *(uint8_t*)0x7fff001fedc3 = t938;
    *(uint8_t*)0x7fff001fedc2 = t939;
    *(uint8_t*)0x7fff001fedc1 = t940;
    *(uint64_t*)0x7fff001fedc0 = v21988;

    // 0x142499e86: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t941;
    *(uint8_t*)0x7fff001fedb6 = t942;
    *(uint8_t*)0x7fff001fedb5 = t943;
    *(uint8_t*)0x7fff001fedb4 = t944;
    *(uint8_t*)0x7fff001fedb3 = t945;
    *(uint8_t*)0x7fff001fedb2 = t946;
    *(uint8_t*)0x7fff001fedb1 = t947;
    *(uint64_t*)0x7fff001fedb0 = v22077;

    // 0x142499eb3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t948;
    *(uint8_t*)0x7fff001fedae = t949;
    *(uint8_t*)0x7fff001fedad = t950;
    *(uint8_t*)0x7fff001fedac = t951;
    *(uint8_t*)0x7fff001fedab = t952;
    *(uint8_t*)0x7fff001fedaa = t953;
    *(uint8_t*)0x7fff001feda9 = t954;
    *(uint64_t*)0x7fff001feda8 = v22128;

    // 0x142499f22: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22240;

    // 0x142499f4c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22271;

    // 0x142499f93: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22335;

    // 0x142499fad: movzx r14d, bl
    *(bytes<0>*)<sym> = t955;
    *(bytes<0>*)<sym> = t956;

    // 0x142499fb5: or r14d, edi
    *(bytes<0>*)<sym> = t957;

    // 0x14249a02e: shl eax, cl
    *(bytes<0>*)<sym> = t958;

    // 0x14249a037: xor eax, esi
    *(bytes<0>*)<sym> = t959;

    // 0x14249a046: shr edx, cl
    *(bytes<0>*)<sym> = t960;

    // 0x14249a048: xor edx, eax
    *(bytes<0>*)<sym> = t961;

    // 0x14249a055: shl eax, cl
    *(bytes<0>*)<sym> = t962;

    // 0x14249a057: xor eax, edx
    *(bytes<0>*)<sym> = t963;

    // 0x14249a06a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t964;
    *(uint8_t*)0x7fff001fedd6 = t965;
    *(uint8_t*)0x7fff001fedd5 = t966;
    *(uint8_t*)0x7fff001fedd4 = t967;
    *(uint8_t*)0x7fff001fedd3 = t968;
    *(uint8_t*)0x7fff001fedd2 = t969;
    *(uint8_t*)0x7fff001fedd1 = t970;
    *(uint64_t*)0x7fff001fedd0 = v22639;

    // 0x14249a07c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t971;
    *(uint8_t*)0x7fff001feda6 = t972;
    *(uint8_t*)0x7fff001feda5 = t973;
    *(uint8_t*)0x7fff001feda4 = t974;
    *(uint8_t*)0x7fff001feda3 = t975;
    *(uint8_t*)0x7fff001feda2 = t976;
    *(uint8_t*)0x7fff001feda1 = t977;
    *(uint64_t*)0x7fff001feda0 = v22656;

    // 0x14249a08a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t978;
    *(uint8_t*)0x7fff001fedfe = t979;
    *(uint8_t*)0x7fff001fedfd = t980;
    *(uint8_t*)0x7fff001fedfc = t981;
    *(uint8_t*)0x7fff001fedfb = t982;
    *(uint8_t*)0x7fff001fedfa = t983;
    *(uint8_t*)0x7fff001fedf9 = t984;
    *(uint64_t*)0x7fff001fedf8 = v22673;

    // 0x14249a096: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t985;
    *(uint8_t*)0x7fff001fedbe = t986;
    *(uint8_t*)0x7fff001fedbd = t987;
    *(uint8_t*)0x7fff001fedbc = t988;
    *(uint8_t*)0x7fff001fedbb = t989;
    *(uint8_t*)0x7fff001fedba = t990;
    *(uint8_t*)0x7fff001fedb9 = t991;
    *(uint64_t*)0x7fff001fedb8 = v22696;

    // 0x14249a0a1: mov ecx, r11d
    *(bytes<0>*)<sym> = t992;

    // 0x14249a0a9: and ecx, edx
    *(bytes<0>*)<sym> = t993;

    // 0x14249a0ab: mov eax, r11d
    *(bytes<0>*)<sym> = t992;

    // 0x14249a0ae: and eax, 0x302491d
    *(bytes<0>*)<sym> = t994;

    // 0x14249a0b3: add eax, eax
    *(bytes<0>*)<sym> = t995;

    // 0x14249a0b5: lea r8d, [r11 + 0x702491d]
    *(bytes<0>*)<sym> = t996;

    // 0x14249a0bc: and r8d, edx
    *(bytes<0>*)<sym> = t997;

    // 0x14249a0bf: neg eax
    *(bytes<0>*)<sym> = t998;

    // 0x14249a0c1: lea ebx, [r11 + rax]
    *(bytes<0>*)<sym> = t999;

    // 0x14249a0c5: add ebx, 0x702491d
    *(bytes<0>*)<sym> = t1000;

    // 0x14249a0cb: and ebx, edx
    *(bytes<0>*)<sym> = t1001;

    // 0x14249a0d4: mov r15d, esi
    *(bytes<0>*)<sym> = t1002;

    // 0x14249a0d7: and r15d, edx
    *(bytes<0>*)<sym> = t1003;

    // 0x14249a0e1: and edx, 0x30cd1f5
    *(bytes<0>*)<sym> = t1004;

    // 0x14249a0ea: cmp ebx, r8d
    *(bytes<0>*)<sym> = t1005;

    // 0x14249a106: mov qword ptr [r12 + rax], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1b;
    *(uint8_t*)0x7fff001fed21 = 0xd;
    *(uint64_t*)0x7fff001fed20 = v22846;

    // 0x14249a10a: cmp r8d, ecx
    *(bytes<0>*)<sym> = t1006;

    // 0x14249a10d: adc esi, 0x18668fa
    *(bytes<0>*)<sym> = t1007;

    // 0x14249a115: sub ecx, edx
    *(bytes<0>*)<sym> = t1008;

    // 0x14249a117: sub ecx, r9d
    *(bytes<0>*)<sym> = t1009;

    // 0x14249a129: and r8d, eax
    *(bytes<0>*)<sym> = t1010;

    // 0x14249a12c: and esi, eax
    *(bytes<0>*)<sym> = t1011;

    // 0x14249a139: and r11d, 0x350
    *(bytes<0>*)<sym> = t1012;

    // 0x14249a140: add edx, r9d
    *(bytes<0>*)<sym> = t1013;

    // 0x14249a143: neg edx
    *(bytes<0>*)<sym> = t1014;

    // 0x14249a147: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t1015;

    // 0x14249a150: and eax, r9d
    *(bytes<0>*)<sym> = t1016;

    // 0x14249a155: cmp r8d, esi
    *(bytes<0>*)<sym> = t1017;

    // 0x14249a15b: or edx, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x14249a15d: or edx, r11d
    *(bytes<0>*)<sym> = t1019;

    // 0x14249a160: cmp esi, r15d
    *(bytes<0>*)<sym> = t1020;

    // 0x14249a171: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t1021;
    *(uint8_t*)0x7fff001fee46 = t1022;
    *(uint8_t*)0x7fff001fee45 = t1023;
    *(uint8_t*)0x7fff001fee44 = t1024;
    *(uint8_t*)0x7fff001fee43 = t1025;
    *(uint8_t*)0x7fff001fee42 = t1026;
    *(uint8_t*)0x7fff001fee41 = t1027;
    *(uint64_t*)0x7fff001fee40 = v23041;

    // 0x14249a17c: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1028;
    *(uint8_t*)0x7fff001fee4e = t1029;
    *(uint8_t*)0x7fff001fee4d = t1030;
    *(uint8_t*)0x7fff001fee4c = t1031;
    *(uint8_t*)0x7fff001fee4b = t1032;
    *(uint8_t*)0x7fff001fee4a = t1033;
    *(uint8_t*)0x7fff001fee49 = t1034;
    *(uint64_t*)0x7fff001fee48 = v23054;

    // 0x14249a188: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1035;
    *(uint8_t*)0x7fff001fee76 = t1036;
    *(uint8_t*)0x7fff001fee75 = t1037;
    *(uint8_t*)0x7fff001fee74 = t1038;
    *(uint8_t*)0x7fff001fee73 = t1039;
    *(uint8_t*)0x7fff001fee72 = t1040;
    *(uint8_t*)0x7fff001fee71 = t1041;
    *(uint64_t*)0x7fff001fee70 = v23067;

    // 0x14249a194: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t1042;
    *(uint8_t*)0x7fff001fee8e = t1043;
    *(uint8_t*)0x7fff001fee8d = t1044;
    *(uint8_t*)0x7fff001fee8c = t1045;
    *(uint8_t*)0x7fff001fee8b = t1046;
    *(uint8_t*)0x7fff001fee8a = t1047;
    *(uint8_t*)0x7fff001fee89 = t1048;
    *(uint64_t*)0x7fff001fee88 = v23080;

    // 0x14249a19d: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t1049;
    *(uint8_t*)0x7fff001feece = t1050;
    *(uint8_t*)0x7fff001feecd = t1051;
    *(uint8_t*)0x7fff001feecc = t1052;
    *(uint8_t*)0x7fff001feecb = t1053;
    *(uint8_t*)0x7fff001feeca = t1054;
    *(uint8_t*)0x7fff001feec9 = t1055;
    *(uint64_t*)0x7fff001feec8 = v23093;

    // 0x14249a1ac: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v23106;

    // 0x14249a1bb: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1056;
    *(uint8_t*)0x7fff001fef2e = t1057;
    *(uint8_t*)0x7fff001fef2d = t1058;
    *(uint8_t*)0x7fff001fef2c = t1059;
    *(uint8_t*)0x7fff001fef2b = t1060;
    *(uint8_t*)0x7fff001fef2a = t1061;
    *(uint8_t*)0x7fff001fef29 = t1062;
    *(uint64_t*)0x7fff001fef28 = v23119;

    // 0x14249a1c7: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t1063;
    *(uint8_t*)0x7fff001fef36 = t1064;
    *(uint8_t*)0x7fff001fef35 = t1065;
    *(uint8_t*)0x7fff001fef34 = t1066;
    *(uint8_t*)0x7fff001fef33 = t1067;
    *(uint8_t*)0x7fff001fef32 = t1068;
    *(uint8_t*)0x7fff001fef31 = t1069;
    *(uint64_t*)0x7fff001fef30 = v23132;

    // 0x14249a1d3: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t1070;
    *(uint8_t*)0x7fff001fef3e = t1071;
    *(uint8_t*)0x7fff001fef3d = t1072;
    *(uint8_t*)0x7fff001fef3c = t1073;
    *(uint8_t*)0x7fff001fef3b = t1074;
    *(uint8_t*)0x7fff001fef3a = t1075;
    *(uint8_t*)0x7fff001fef39 = t1076;
    *(uint64_t*)0x7fff001fef38 = v23145;

    // 0x14249a1e2: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1077;
    *(uint8_t*)0x7fff001fef46 = t1078;
    *(uint8_t*)0x7fff001fef45 = t1079;
    *(uint8_t*)0x7fff001fef44 = t1080;
    *(uint8_t*)0x7fff001fef43 = t1081;
    *(uint8_t*)0x7fff001fef42 = t1082;
    *(uint8_t*)0x7fff001fef41 = t1083;
    *(uint64_t*)0x7fff001fef40 = v23158;

    // 0x14249a1f1: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23171;

    // 0x14249a1fd: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23184;

    // 0x14249a205: mov qword ptr [r12 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t1084;
    *(uint8_t*)0x7fff001fef96 = t1085;
    *(uint8_t*)0x7fff001fef95 = t1086;
    *(uint8_t*)0x7fff001fef94 = t1087;
    *(uint8_t*)0x7fff001fef93 = t1088;
    *(uint8_t*)0x7fff001fef92 = t1089;
    *(uint8_t*)0x7fff001fef91 = t1090;
    *(uint64_t*)0x7fff001fef90 = v22412;

    // 0x14249a211: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t1091;
    *(uint8_t*)0x7fff001fef9e = t1092;
    *(uint8_t*)0x7fff001fef9d = t1093;
    *(uint8_t*)0x7fff001fef9c = t1094;
    *(uint8_t*)0x7fff001fef9b = t1095;
    *(uint8_t*)0x7fff001fef9a = t1096;
    *(uint8_t*)0x7fff001fef99 = t1097;
    *(uint64_t*)0x7fff001fef98 = v22544;

    // 0x14249a219: sub ecx, edx
    *(bytes<0>*)<sym> = t1098;

    // 0x14249a228: add ecx, 0x1a8
    *(bytes<0>*)<sym> = t1099;

    // 0x14249a277: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t1100;
    *(uint8_t*)0x7fff001fefb6 = t1101;
    *(uint8_t*)0x7fff001fefb5 = t1102;
    *(uint8_t*)0x7fff001fefb4 = t1103;
    *(uint8_t*)0x7fff001fefb3 = t1104;
    *(uint8_t*)0x7fff001fefb2 = t1105;
    *(uint8_t*)0x7fff001fefb1 = t1106;
    *(uint64_t*)0x7fff001fefb0 = v23353;

    // 0x14249a311: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1107;
    *(uint8_t*)0x7fff001fefde = t1108;
    *(uint8_t*)0x7fff001fefdd = t1109;
    *(uint8_t*)0x7fff001fefdc = t1110;
    *(uint8_t*)0x7fff001fefdb = t1111;
    *(uint8_t*)0x7fff001fefda = t1112;
    *(uint8_t*)0x7fff001fefd9 = t1113;
    *(uint64_t*)0x7fff001fefd8 = v23500;

    // 0x142b5c1af: push rbp
    *(uint8_t*)0x7fff001fee37 = t1114;
    *(uint8_t*)0x7fff001fee36 = t1115;
    *(uint8_t*)0x7fff001fee35 = t1116;
    *(uint8_t*)0x7fff001fee34 = t1117;
    *(uint8_t*)0x7fff001fee33 = t1118;
    *(uint8_t*)0x7fff001fee32 = t1119;
    *(uint8_t*)0x7fff001fee31 = t1120;
    *(uint64_t*)0x7fff001fee30 = v23739;

    // 0x142b5c1be: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1121;
    *(uint8_t*)0x7fff001fed8e = t1122;
    *(uint8_t*)0x7fff001fed8d = t1123;
    *(uint8_t*)0x7fff001fed8c = t1124;
    *(uint8_t*)0x7fff001fed8b = t1125;
    *(uint8_t*)0x7fff001fed8a = t1126;
    *(uint8_t*)0x7fff001fed89 = t1127;
    *(uint64_t*)0x7fff001fed88 = v23766;

    // 0x142b5c1ca: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1128;
    *(uint8_t*)0x7fff001fed46 = t1129;
    *(uint8_t*)0x7fff001fed45 = t1130;
    *(uint8_t*)0x7fff001fed44 = t1131;
    *(uint8_t*)0x7fff001fed43 = t1132;
    *(uint8_t*)0x7fff001fed42 = t1133;
    *(uint8_t*)0x7fff001fed41 = t1134;
    *(uint64_t*)0x7fff001fed40 = v23779;

    // 0x142b5c1d6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t1135;
    *(uint8_t*)0x7fff001fed4e = t1136;
    *(uint8_t*)0x7fff001fed4d = t1137;
    *(uint8_t*)0x7fff001fed4c = t1138;
    *(uint8_t*)0x7fff001fed4b = t1139;
    *(uint8_t*)0x7fff001fed4a = t1140;
    *(uint8_t*)0x7fff001fed49 = t1141;
    *(uint64_t*)0x7fff001fed48 = v23792;
```
