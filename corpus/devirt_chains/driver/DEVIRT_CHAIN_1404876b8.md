# Devirtualized pseudocode — chain driver_1404876b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404876b8` |
| seed | `0x9143ececb8beea1d` |
| insns_emulated | `4000` |
| expected_insns | `2207` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bbc08` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1972 |
| raw mem_writes | 5589 |
| stmts after lifting | 4017 |
| constant-only writes before fold | 2037 |
| constant-only writes after fold  | 2037 |
| byte-stores coalesced | 198 |
| stmts killed by DCE | 1402 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bbc0a
```

## CSE common sub-expressions

```
    t1 = (v3366 * v3353)
    t2 = (v3341 + v3368)
    t3 = (v3322 & v3383)
    t4 = (v3420 * v3402)
    t5 = (v3880 & v3505)
    t6 = (v3895 + v3895)
    t7 = (v3910 + v3505)
    t8 = (v3912 - v3902)
    t9 = (v3930 & v3752)
   t10 = (v3920 & v3752)
   t11 = (v3957 >> 0x28)
   t12 = (v3882 >> 0x27)
   t13 = zext<?>(v3984)
   t14 = zext<?>(v3998)
   t15 = zext<?>(v4016)
   t16 = zext<?>(v4030)
   t17 = (v3922 & v3752)
   t18 = zext<?>(v4054)
   t19 = zext<?>(v4076)
   t20 = (v4077 << 0x28)
   t21 = (v4085 | v4039)
   t22 = (v4262 & v4264)
   t23 = (v4266 + v4266)
   t24 = (v4281 + v4264)
   t25 = (v4283 - v4273)
   t26 = (v4291 & v4301)
   t27 = zext<?>(v4310)
   t28 = zext<?>(v4313)
   t29 = zext<?>(v4331)
   t30 = zext<?>(v4334)
   t31 = (v4293 & v4301)
   t32 = zext<?>(v4358)
   t33 = zext<?>(v4380)
   t34 = (v4381 << 0x28)
   t35 = (v4389 | v4343)
   t36 = (v5564 * v3353)
   t37 = (v5566 + v3402)
   t38 = (v5578 >> 0x3f)
   t39 = (v5587 >> 0x3f)
   t40 = (v5596 >> 0x3f)
   t41 = zext<?>(v5616)
   t42 = zext<?>(v5624)
   t43 = concat(extract<63:8>(v5625), (extract<7:0>(v5598) ^ extract<7:0>(v5580)))
   t44 = concat(extract<63:8>(v5625), ((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)))
   t45 = concat(extract<63:8>(v5625), (((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580)))
   t46 = (v5650 ^ v5648)
   t47 = (v5652 * v5648)
   t48 = (v5663 >> 0x3c)
   t49 = (v5672 >> 0x20)
   t50 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t51 = (v5690 ^ v5688)
   t52 = (v5692 * v5688)
   t53 = (v5703 >> 0x3c)
   t54 = (v5712 >> 0x20)
   t55 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t56 = (v5681 ^ v5659)
   t57 = (v5728 * v5648)
   t58 = (v5721 ^ v5699)
   t59 = (v5739 * v5688)
   t60 = (v5746 ^ v5735)
   t61 = (v5757 ^ v5750)
   t62 = (v5768 ^ v5766)
   t63 = (v5770 * v5766)
   t64 = (v5781 >> 0x3c)
   t65 = (v5790 >> 0x20)
   t66 = (v5792 >> (zext<64>(extract<7:0>(v5783)) & 0x3f))
   t67 = (v5799 ^ v5777)
   t68 = (v5806 * v5766)
   t69 = (v5813 ^ v5735)
   t70 = (v5824 ^ v5817)
   t71 = (v5826 | v5759)
   t72 = (v5570 ^ v5840)
   t73 = (v5842 * v5840)
   t74 = (v5853 >> 0x3c)
   t75 = (v5862 >> 0x20)
   t76 = (v5864 >> (zext<64>(extract<7:0>(v5855)) & 0x3f))
   t77 = (v5871 ^ v5849)
   t78 = (v5878 * v5840)
   t79 = (v5885 ^ v5735)
   t80 = (v5896 ^ v5889)
   t81 = (v5898 | v5833)
   t82 = concat(extract<63:8>(v5625), ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580))))
   t83 = concat(extract<63:8>(v5933), ((v5938 == 0) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v5933), (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580)))))
   t85 = concat(extract<63:8>(v5951), (extract<7:0>(v5951) ^ (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580))))))
   t86 = concat(extract<63:8>(v5951), ((extract<7:0>(v5951) ^ (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580))))) & extract<7:0>(v5616)))
   t87 = concat(extract<63:8>(v5951), (((extract<7:0>(v5951) ^ (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580))))) & extract<7:0>(v5616)) ^ (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580))))))
   t88 = zext<?>(v5975)
   t89 = (v6138 * v6140)
   t90 = (v6180 * v6140)
   t91 = concat(extract<63:8>(v6172), 0xac)
   t92 = concat(extract<63:8>(v6140), 0x1)
   t93 = concat(extract<63:8>(v6172), 0xad)
   t94 = (v6275 * v6277)
   t95 = (v6283 * v6277)
   t96 = (v6221 + v6277)
   t97 = (v6279 + v6221)
   t98 = (v6285 + v6221)
   t99 = (v6291 - v6343)
  t100 = (v6299 - v6343)
  t101 = (v6343 + v6212)
  t102 = (v6404 + v6396)
  t103 = (v6453 + v3505)
  t104 = (v6455 + v6449)
  t105 = (v6473 + v6515)
  t106 = (v6548 + v6563)
  t107 = (v6571 * v6563)
  t108 = (v6573 + v6548)
  t109 = (v6577 - v6567)
  t110 = (v6567 + v6587)
  t111 = (v6607 + v6599)
  t112 = (v6974 - v6967)
  t113 = (v6984 + v6976)
  t114 = concat(extract<63:8>(v6976), 0x1)
  t115 = concat(extract<63:8>(v6976), 0xad)
  t116 = (v7056 * v7058)
  t117 = (v7064 * v7058)
  t118 = (v7060 + v7052)
  t119 = (v7066 - v7052)
  t120 = (v7111 & v7113)
  t121 = (v7115 + v7115)
  t122 = (v7130 + v7113)
  t123 = (v7132 - v7122)
  t124 = (v7140 & v7150)
  t125 = zext<?>(v7161)
  t126 = zext<?>(v7164)
  t127 = zext<?>(v7182)
  t128 = zext<?>(v7185)
  t129 = (v7142 & v7150)
  t130 = zext<?>(v7209)
  t131 = zext<?>(v7218)
  t132 = (v7219 << 0x28)
  t133 = (v7227 | v7194)
  t134 = (v7241 * v7234)
  t135 = (v7247 * v7234)
  t136 = (v7249 + v3572)
  t137 = (v7261 + v7243)
  t138 = (v7286 & v7284)
  t139 = (v7113 + v7284)
  t140 = (v7288 + v7288)
  t141 = (v7295 - v7303)
  t142 = (v7311 & v7150)
  t143 = (v7313 & v7150)
  t144 = zext<?>(v7335)
  t145 = (v7343 >> 0x6)
  t146 = concat(0x0, (((~(v7361) & ~(v7365)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v7369)
  t148 = zext<?>(v7387)
  t149 = zext<?>(v7396)
  t150 = zext<?>(v7405)
  t151 = (v7406 << 0x28)
  t152 = (v7414 | v7328)
  t153 = (v7428 * v7421)
  t154 = (v7436 * v7434)
  t155 = (v7442 * v7444)
  t156 = (v7444 + v7438)
  t157 = (v7446 + v7438)
  t158 = (v7430 + v7475)
  t159 = (v7458 - v7475)
  t160 = (v7450 - v7475)
  t161 = (v7550 - v7552)
  t162 = (v7580 + v7548)
  t163 = (v7596 * v7548)
  t164 = (v7602 * v7590)
  t165 = (v7608 + v7580)
  t166 = (v7598 + v7580)
  t167 = (v7604 + v7580)
  t168 = (v7648 - v7592)
  t169 = (v7618 - v7592)
  t170 = (v7626 - v7592)
  t171 = (v7644 + v7592)
  t172 = (v9119 - v9121)
  t173 = (v9209 - v9217)
  t174 = (v9242 + v9234)
  t175 = (v9217 + v9121)
  t176 = (v9500 ^ v9496)
  t177 = (v9502 * v9496)
  t178 = (v9513 >> 0x3c)
  t179 = (v9522 >> 0x20)
  t180 = (v9524 >> (zext<64>(extract<7:0>(v9515)) & 0x3f))
  t181 = (v9531 ^ v9509)
  t182 = (v9548 * v9496)
  t183 = (v9561 ^ v9559)
  t184 = (v9563 * v9559)
  t185 = (v9574 >> 0x3c)
  t186 = (v9583 >> 0x20)
  t187 = (v9585 >> (zext<64>(extract<7:0>(v9576)) & 0x3f))
  t188 = (v9592 ^ v9570)
  t189 = (v9610 ^ v9608)
  t190 = (v9612 * v9608)
  t191 = (v9623 >> 0x3c)
  t192 = (v9632 >> 0x20)
  t193 = (v9634 >> (zext<64>(extract<7:0>(v9625)) & 0x3f))
  t194 = (v9606 * v9559)
  t195 = (v9641 ^ v9619)
  t196 = (v9652 * v9608)
  t197 = (v9659 ^ v9555)
  t198 = (v9672 ^ v9670)
  t199 = (v9674 * v9670)
  t200 = (v9685 >> 0x3c)
  t201 = (v9694 >> 0x20)
  t202 = (v9696 >> (zext<64>(extract<7:0>(v9687)) & 0x3f))
  t203 = (v9710 ^ v9663)
  t204 = (v9703 ^ v9681)
  t205 = (v9719 * v9670)
  t206 = (v9726 ^ v9555)
  t207 = (v9737 ^ v9730)
  t208 = (v9648 ^ v9555)
  t209 = (v9813 + v9795)
  t210 = (v9739 | v9712)
  t211 = concat(0x0, ((v9835 == 1) ? 0x1 : 0x0))
  t212 = (v9841 ^ v9839)
  t213 = (v9843 * v9839)
  t214 = (v9854 >> 0x3c)
  t215 = (v9863 >> 0x20)
  t216 = (v9865 >> (zext<64>(extract<7:0>(v9856)) & 0x3f))
  t217 = (v9872 ^ v9850)
  t218 = (v9879 * v9839)
  t219 = (v9886 ^ v9555)
  t220 = concat(0x0, ((v9905 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v9911)
  t222 = (v9815 * v9912)
  t223 = (v10268 - v9953)
  t224 = (v10294 + v10286)
  t225 = (v10608 ^ v10604)
  t226 = (v10610 * v10604)
  t227 = (v10621 >> 0x3c)
  t228 = (v10630 >> 0x20)
  t229 = (v10632 >> (zext<64>(extract<7:0>(v10623)) & 0x3f))
  t230 = (v10639 ^ v10617)
  t231 = (v10658 * v10604)
  t232 = (v10671 ^ v10669)
  t233 = (v10673 * v10669)
  t234 = (v10684 >> 0x3c)
  t235 = (v10693 >> 0x20)
  t236 = (v10695 >> (zext<64>(extract<7:0>(v10686)) & 0x3f))
  t237 = (v10702 ^ v10680)
  t238 = (v10709 * v10669)
  t239 = (v10753 - v10650)
  t240 = (v10716 ^ v10665)
  t241 = (v10774 ^ v10767)
  t242 = concat(0x0, ((v10788 == 0) ? 0x1 : 0x0))
  t243 = (v10805 ^ v10803)
  t244 = (v10807 * v10803)
  t245 = (v10818 >> 0x3c)
  t246 = (v10827 >> 0x20)
  t247 = (v10829 >> (zext<64>(extract<7:0>(v10820)) & 0x3f))
  t248 = (v10836 ^ v10814)
  t249 = (v10843 * v10803)
  t250 = (v10850 ^ v10665)
  t251 = (v10861 ^ v10854)
  t252 = concat(0x0, ((v10875 == 0) ? 0x1 : 0x0))
  t253 = (v10892 ^ v10890)
  t254 = (v10894 * v10890)
  t255 = (v10905 >> 0x3c)
  t256 = (v10914 >> 0x20)
  t257 = (v10916 >> (zext<64>(extract<7:0>(v10907)) & 0x3f))
  t258 = (v10923 ^ v10901)
  t259 = (v10930 * v10890)
  t260 = (v10937 ^ v10665)
  t261 = (v10948 ^ v10941)
  t262 = concat(0x0, ((v10962 == 0) ? 0x1 : 0x0))
  t263 = (v10870 | v10783)
  t264 = (v10977 | v10957)
  t265 = concat(0x0, ((v10996 == 1) ? 0x1 : 0x0))
  t266 = (v11004 ^ v11002)
  t267 = (v11006 * v11002)
  t268 = (v11017 >> 0x3c)
  t269 = (v11026 >> 0x20)
  t270 = (v11028 >> (zext<64>(extract<7:0>(v11019)) & 0x3f))
  t271 = zext<?>(v11042)
  t272 = (v11035 ^ v11013)
  t273 = (v11061 * v11002)
  t274 = (v11068 ^ v10665)
  t275 = (v11090 - v10650)
  t276 = (v11092 - v10763)
  t277 = (v11108 + v11100)
  t278 = (v11110 * v11043)
  t279 = (v10763 + v11118)
  t280 = (v11133 + v10650)
  t281 = (v11154 - v11146)
  t282 = (v11146 + v11177)
  t283 = (v11191 ^ v11189)
  t284 = (v11193 * v11189)
  t285 = (v11204 >> 0x3c)
  t286 = (v11213 >> 0x20)
  t287 = (v11215 >> (zext<64>(extract<7:0>(v11206)) & 0x3f))
  t288 = (v11229 - v11181)
  t289 = (v11222 ^ v11200)
  t290 = (v11239 * v11189)
  t291 = (v11252 ^ v11250)
  t292 = (v11254 * v11250)
  t293 = (v11265 >> 0x3c)
  t294 = (v11274 >> 0x20)
  t295 = (v11276 >> (zext<64>(extract<7:0>(v11267)) & 0x3f))
  t296 = (v11283 ^ v11261)
  t297 = (v11290 * v11250)
  t298 = (v11246 ^ v11297)
  t299 = (v11310 ^ v11308)
  t300 = (v11312 * v11308)
  t301 = (v11323 >> 0x3c)
  t302 = (v11332 >> 0x20)
  t303 = (v11334 >> (zext<64>(extract<7:0>(v11325)) & 0x3f))
  t304 = (v11348 ^ v11301)
  t305 = (v11341 ^ v11319)
  t306 = (v11357 * v11308)
  t307 = (v11364 ^ v11297)
  t308 = (v11375 ^ v11368)
  t309 = (v11377 | v11350)
  t310 = (v11393 ^ v11391)
  t311 = (v11395 * v11391)
  t312 = (v11406 >> 0x3c)
  t313 = (v11415 >> 0x20)
  t314 = (v11417 >> (zext<64>(extract<7:0>(v11408)) & 0x3f))
  t315 = (v11424 ^ v11402)
  t316 = (v11431 * v11391)
  t317 = (v11438 ^ v11297)
  t318 = (v11449 ^ v11442)
  t319 = (v11451 | v11384)
  t320 = concat(0x0, ((v11482 == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v11488)
  t322 = (v11500 ^ v11498)
  t323 = (v11502 * v11498)
  t324 = (v11513 >> 0x3c)
  t325 = (v11522 >> 0x20)
  t326 = (v11524 >> (zext<64>(extract<7:0>(v11515)) & 0x3f))
  t327 = (v11531 ^ v11509)
  t328 = (v11538 * v11498)
  t329 = (v11545 ^ v11297)
  t330 = (v11549 - v10650)
  t331 = (v11556 - v10763)
  t332 = (v11564 - v11118)
  t333 = (v11572 - v11177)
  t334 = (v11596 + v11588)
  t335 = (v10650 + v8237)
  t336 = (v11606 + v11133)
  t337 = (v11614 + v11177)
  t338 = (v11638 + v11630)
  t339 = (v11598 * v11496)
  t340 = (v11640 + v11648)
  t341 = (v11688 + v11705)
  t342 = (v11707 * v11698)
  t343 = (v11715 | v10735)
  t344 = (v11724 + v11688)
  t345 = (v11726 - v11709)
  t346 = (v11745 * v11717)
  t347 = (v11825 - v11709)
  t348 = (v11843 * v11705)
  t349 = (v11835 - v11753)
  t350 = (v11845 + v11688)
  t351 = (v11857 - v11709)
  t352 = (v11865 - v11753)
  t353 = (v11709 + v11767)
  t354 = (v11881 + v11753)
  t355 = (v11849 + v11686)
  t356 = (v11873 - v11909)
  t357 = (v11897 - v11909)
  t358 = (v11889 + v11909)
  t359 = (v11941 * v11496)
  t360 = (v11949 + v11957)
  t361 = (v11969 * v11971)
  t362 = (v11977 * v11973)
  t363 = (v11979 + v11971)
  t364 = (v11991 - v11971)
  t365 = (v12001 * v11973)
  t366 = (v11993 + v12003)
  t367 = (v11983 + v12017)
  t368 = (v12003 - v12017)
  t369 = (v12007 - v12017)
  t370 = (v12068 * v11496)
  t371 = (v12087 + v12060)
  t372 = (v11713 * v12099)
  t373 = (v12105 * v12101)
  t374 = (v12107 + v12099)
  t375 = -(v12099)
  t376 = (v12129 * v12101)
  t377 = (v12131 + v12121)
  t378 = (v12161 | v11907)
  t379 = (v12135 * v12163)
  t380 = (v12170 + v12111)
  t381 = concat(extract<63:8>(v12417), 0x0)
  t382 = -(v12498)
  t383 = zext<?>(v12540)
  t384 = (v12541 * v12508)
  t385 = (v12548 + v12498)
  t386 = (v11698 | v12589)
  t387 = (v12598 * v12581)
  t388 = (v12604 - v12600)
  t389 = (v12612 * v12620)
  t390 = (v12581 - v12600)
  t391 = (v12626 - v12622)
  t392 = (v12600 + v11759)
  t393 = (v12642 + v12622)
  t394 = (v12634 * v12163)
  t395 = (v12650 + v12658)
  t396 = -(v12681)
  t397 = (v12685 * v12163)
  t398 = (v12693 + v12681)
  t399 = (v12716 | v10790)
  t400 = (v12725 | v12718)
  t401 = (v12734 | v12529)
  t402 = (v12741 | v12750)
  t403 = (v12759 * v12752)
  t404 = (v12765 + v12761)
  t405 = (v12790 * v12792)
  t406 = (v12798 + v12794)
  t407 = (v12833 + v12825)
  t408 = (v12862 | v12620)
  t409 = (v12869 | v12750)
  t410 = (v12883 - v12885)
  t411 = (v12895 | v12876)
  t412 = (v12876 | v12792)
  t413 = (v12911 * v12887)
  t414 = (v12918 + v12885)
  t415 = (v12897 | v12945)
  t416 = (v12959 * v12952)
  t417 = (v12965 + v12961)
  t418 = (v12967 * v8513)
  t419 = (v12990 * v12992)
  t420 = (v12992 + v12998)
  t421 = (v12994 + v12998)
  t422 = (v12591 * v13000)
  t423 = (v13020 - v13016)
  t424 = (v13008 - v13016)
  t425 = (v13038 * v12620)
  t426 = (v13030 - v13046)
  t427 = (v13050 + v13058)
  t428 = (v13000 - v13016)
  t429 = (v13016 + v11759)
  t430 = (v13068 - v13046)
  t431 = (v13076 + v13046)
  t432 = (v13084 - v13102)
  t433 = (v13060 - v13102)
  t434 = (v13092 + v13102)
  t435 = (v13136 * v11496)
  t436 = (v13144 + v13152)
  t437 = (v13202 + v9795)
  t438 = (v13210 * v9912)
  t439 = (v13188 - v13218)
  t440 = (v13230 + v13222)
  t441 = (v13252 + v13244)
  t442 = (v13254 * v13262)
  t443 = (v13198 - v13218)
  t444 = (v13276 - v13264)
  t445 = (v13292 + v13284)
  t446 = (v13304 + v13218)
  t447 = (v13320 + v13264)
  t448 = (v13336 + v13328)
  t449 = (v13413 * v13262)
  t450 = (v13439 + v13449)
  t451 = (v13487 + v11072)
  t452 = (v13514 * v9912)
  t453 = (v12825 - v13520)
  t454 = (v13530 + v13522)
  t455 = (v13532 * v13447)
  t456 = (v13522 - v13540)
  t457 = (v13552 + v13544)
  t458 = (v13544 - v13562)
  t459 = (v13574 + v13566)
  t460 = (v13596 + v13588)
  t461 = (v13598 * v11496)
  t462 = (v13516 + v13302)
  t463 = (v13618 + v13520)
  t464 = (v13626 + v13540)
  t465 = (v13634 + v13562)
  t466 = (v13650 + v13606)
  t467 = (v13666 + v13658)
  t468 = (v13668 + v11652)
  t469 = (v13850 * v13848)
  t470 = (v13856 >> 0x20)
  t471 = (v13865 >> 0x3c)
  t472 = (v13858 >> (zext<64>(extract<7:0>(v13867)) & 0x3f))
  t473 = (v13874 ^ v13852)
  t474 = (v13883 * v13848)
  t475 = (v13890 ^ v13844)
  t476 = (v13846 << 0x30)
  t477 = (v13901 | v13740)
  t478 = (v13915 * v13894)
  t479 = -(v13917)
  t480 = (v13933 * v13894)
  t481 = (v13939 ^ v13844)
  t482 = (v13941 ^ v13935)
  t483 = (v13955 * v13894)
  t484 = (v13961 - v13957)
  t485 = extract<63:56>(v2048)
  t486 = extract<55:48>(v2048)
  t487 = extract<47:40>(v2048)
  t488 = extract<39:32>(v2048)
  t489 = extract<31:24>(v2048)
  t490 = extract<23:16>(v2048)
  t491 = extract<15:8>(v2048)
  t492 = extract<63:56>(v2050)
  t493 = extract<55:48>(v2050)
  t494 = extract<47:40>(v2050)
  t495 = extract<39:32>(v2050)
  t496 = extract<31:24>(v2050)
  t497 = extract<23:16>(v2050)
  t498 = extract<15:8>(v2050)
  t499 = extract<63:56>(v2054)
  t500 = extract<55:48>(v2054)
  t501 = extract<47:40>(v2054)
  t502 = extract<39:32>(v2054)
  t503 = extract<31:24>(v2054)
  t504 = extract<23:16>(v2054)
  t505 = extract<15:8>(v2054)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2056)
  t514 = extract<55:48>(v2056)
  t515 = extract<47:40>(v2056)
  t516 = extract<39:32>(v2056)
  t517 = extract<31:24>(v2056)
  t518 = extract<23:16>(v2056)
  t519 = extract<15:8>(v2056)
  t520 = extract<63:56>(v2051)
  t521 = extract<55:48>(v2051)
  t522 = extract<47:40>(v2051)
  t523 = extract<39:32>(v2051)
  t524 = extract<31:24>(v2051)
  t525 = extract<23:16>(v2051)
  t526 = extract<15:8>(v2051)
  t527 = extract<63:56>(v2053)
  t528 = extract<55:48>(v2053)
  t529 = extract<47:40>(v2053)
  t530 = extract<39:32>(v2053)
  t531 = extract<31:24>(v2053)
  t532 = extract<23:16>(v2053)
  t533 = extract<15:8>(v2053)
  t534 = extract<63:56>(v2055)
  t535 = extract<55:48>(v2055)
  t536 = extract<47:40>(v2055)
  t537 = extract<39:32>(v2055)
  t538 = extract<31:24>(v2055)
  t539 = extract<23:16>(v2055)
  t540 = extract<15:8>(v2055)
  t541 = extract<63:56>(v2057)
  t542 = extract<55:48>(v2057)
  t543 = extract<47:40>(v2057)
  t544 = extract<39:32>(v2057)
  t545 = extract<31:24>(v2057)
  t546 = extract<23:16>(v2057)
  t547 = extract<15:8>(v2057)
  t548 = extract<63:56>(v2403)
  t549 = extract<55:48>(v2403)
  t550 = extract<47:40>(v2403)
  t551 = extract<39:32>(v2403)
  t552 = extract<31:24>(v2403)
  t553 = extract<23:16>(v2403)
  t554 = extract<15:8>(v2403)
  t555 = extract<63:56>(v2059)
  t556 = extract<55:48>(v2059)
  t557 = extract<47:40>(v2059)
  t558 = extract<39:32>(v2059)
  t559 = extract<31:24>(v2059)
  t560 = extract<23:16>(v2059)
  t561 = extract<15:8>(v2059)
  t562 = extract<63:56>(v2049)
  t563 = extract<55:48>(v2049)
  t564 = extract<47:40>(v2049)
  t565 = extract<39:32>(v2049)
  t566 = extract<31:24>(v2049)
  t567 = extract<23:16>(v2049)
  t568 = extract<15:8>(v2049)
  t569 = extract<63:56>(v3353)
  t570 = extract<55:48>(v3353)
  t571 = extract<47:40>(v3353)
  t572 = extract<39:32>(v3353)
  t573 = extract<31:24>(v3353)
  t574 = extract<23:16>(v3353)
  t575 = extract<15:8>(v3353)
  t576 = extract<63:56>(v3368)
  t577 = extract<55:48>(v3368)
  t578 = extract<47:40>(v3368)
  t579 = extract<39:32>(v3368)
  t580 = extract<31:24>(v3368)
  t581 = extract<23:16>(v3368)
  t582 = extract<15:8>(v3368)
  t583 = extract<63:56>(v3383)
  t584 = extract<55:48>(v3383)
  t585 = extract<47:40>(v3383)
  t586 = extract<39:32>(v3383)
  t587 = extract<31:24>(v3383)
  t588 = extract<23:16>(v3383)
  t589 = extract<15:8>(v3383)
  t590 = extract<63:56>(v3402)
  t591 = extract<55:48>(v3402)
  t592 = extract<47:40>(v3402)
  t593 = extract<39:32>(v3402)
  t594 = extract<31:24>(v3402)
  t595 = extract<23:16>(v3402)
  t596 = extract<15:8>(v3402)
  t597 = extract<63:56>(v3426)
  t598 = extract<55:48>(v3426)
  t599 = extract<47:40>(v3426)
  t600 = extract<39:32>(v3426)
  t601 = extract<31:24>(v3426)
  t602 = extract<23:16>(v3426)
  t603 = extract<15:8>(v3426)
  t604 = extract<63:56>(v3466)
  t605 = extract<55:48>(v3466)
  t606 = extract<47:40>(v3466)
  t607 = extract<39:32>(v3466)
  t608 = extract<31:24>(v3466)
  t609 = extract<23:16>(v3466)
  t610 = extract<15:8>(v3466)
  t611 = extract<63:56>(v3479)
  t612 = extract<55:48>(v3479)
  t613 = extract<47:40>(v3479)
  t614 = extract<39:32>(v3479)
  t615 = extract<31:24>(v3479)
  t616 = extract<23:16>(v3479)
  t617 = extract<15:8>(v3479)
  t618 = extract<63:56>(v3507)
  t619 = extract<55:48>(v3507)
  t620 = extract<47:40>(v3507)
  t621 = extract<39:32>(v3507)
  t622 = extract<31:24>(v3507)
  t623 = extract<23:16>(v3507)
  t624 = extract<15:8>(v3507)
  t625 = extract<63:56>(v3533)
  t626 = extract<55:48>(v3533)
  t627 = extract<47:40>(v3533)
  t628 = extract<39:32>(v3533)
  t629 = extract<31:24>(v3533)
  t630 = extract<23:16>(v3533)
  t631 = extract<15:8>(v3533)
  t632 = extract<63:56>(v3559)
  t633 = extract<55:48>(v3559)
  t634 = extract<47:40>(v3559)
  t635 = extract<39:32>(v3559)
  t636 = extract<31:24>(v3559)
  t637 = extract<23:16>(v3559)
  t638 = extract<15:8>(v3559)
  t639 = extract<63:56>(v3572)
  t640 = extract<55:48>(v3572)
  t641 = extract<47:40>(v3572)
  t642 = extract<39:32>(v3572)
  t643 = extract<31:24>(v3572)
  t644 = extract<23:16>(v3572)
  t645 = extract<15:8>(v3572)
  t646 = extract<63:56>(v3585)
  t647 = extract<55:48>(v3585)
  t648 = extract<47:40>(v3585)
  t649 = extract<39:32>(v3585)
  t650 = extract<31:24>(v3585)
  t651 = extract<23:16>(v3585)
  t652 = extract<15:8>(v3585)
  t653 = extract<63:56>(v3505)
  t654 = extract<55:48>(v3505)
  t655 = extract<47:40>(v3505)
  t656 = extract<39:32>(v3505)
  t657 = extract<31:24>(v3505)
  t658 = extract<23:16>(v3505)
  t659 = extract<15:8>(v3505)
  t660 = extract<63:56>(v3932)
  t661 = extract<55:48>(v3932)
  t662 = extract<47:40>(v3932)
  t663 = extract<39:32>(v3932)
  t664 = extract<31:24>(v3932)
  t665 = extract<23:16>(v3932)
  t666 = extract<15:8>(v3932)
  t667 = extract<31:0>(v3966)
  t668 = extract<63:56>(v3966)
  t669 = extract<55:48>(v3966)
  t670 = extract<47:40>(v3966)
  t671 = extract<39:32>(v3966)
  t672 = extract<31:24>(v3966)
  t673 = extract<23:16>(v3966)
  t674 = extract<15:8>(v3966)
  t675 = (v3984 & 0x7fd3ed)
  t676 = (v3950 - v4006)
  t677 = extract<31:0>(v3959)
  t678 = extract<63:56>(v3959)
  t679 = extract<55:48>(v3959)
  t680 = extract<47:40>(v3959)
  t681 = extract<39:32>(v3959)
  t682 = extract<31:24>(v3959)
  t683 = extract<23:16>(v3959)
  t684 = extract<15:8>(v3959)
  t685 = (v4016 + zext<?>(v4010))
  t686 = (v3950 - v4039)
  t687 = (v4030 - (v3998 + zext<?>(v4048)))
  t688 = (v4054 + 0x3fe9f6)
  t689 = (v4310 & 0x3f132d)
  t690 = (v4303 - v4321)
  t691 = (v4331 + zext<?>(v4325))
  t692 = (v4303 - v4343)
  t693 = (v4334 - (v4313 + zext<?>(v4352)))
  t694 = extract<63:56>(v4092)
  t695 = extract<55:48>(v4092)
  t696 = extract<47:40>(v4092)
  t697 = extract<39:32>(v4092)
  t698 = extract<31:24>(v4092)
  t699 = extract<23:16>(v4092)
  t700 = extract<15:8>(v4092)
  t701 = (v4358 + 0x1f8996)
  t702 = extract<63:56>(v5128)
  t703 = extract<55:48>(v5128)
  t704 = extract<47:40>(v5128)
  t705 = extract<39:32>(v5128)
  t706 = extract<31:24>(v5128)
  t707 = extract<23:16>(v5128)
  t708 = extract<15:8>(v5128)
  t709 = extract<63:56>(v4396)
  t710 = extract<55:48>(v4396)
  t711 = extract<47:40>(v4396)
  t712 = extract<39:32>(v4396)
  t713 = extract<31:24>(v4396)
  t714 = extract<23:16>(v4396)
  t715 = extract<15:8>(v4396)
  t716 = extract<63:56>(v5598)
  t717 = extract<55:48>(v5598)
  t718 = extract<47:40>(v5598)
  t719 = extract<39:32>(v5598)
  t720 = extract<31:24>(v5598)
  t721 = extract<23:16>(v5598)
  t722 = extract<15:8>(v5598)
  t723 = (extract<31:0>(v5589) ^ extract<31:0>(v5598))
  t724 = extract<31:0>(v5598)
  t725 = (((extract<7:0>(v5951) ^ (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580))))) & extract<7:0>(v5616)) ^ (((v5938 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5598) ^ extract<7:0>(v5580)) & extract<7:0>(v5616)) ^ extract<7:0>(v5580)))))
  t726 = zext<?>(v5974)
  t727 = extract<63:56>(v6202)
  t728 = extract<55:48>(v6202)
  t729 = extract<47:40>(v6202)
  t730 = extract<39:32>(v6202)
  t731 = extract<31:24>(v6202)
  t732 = extract<23:16>(v6202)
  t733 = extract<15:8>(v6202)
  t734 = extract<63:56>(v6420)
  t735 = extract<55:48>(v6420)
  t736 = extract<47:40>(v6420)
  t737 = extract<39:32>(v6420)
  t738 = extract<31:24>(v6420)
  t739 = extract<23:16>(v6420)
  t740 = extract<15:8>(v6420)
  t741 = extract<63:56>(v6519)
  t742 = extract<55:48>(v6519)
  t743 = extract<47:40>(v6519)
  t744 = extract<39:32>(v6519)
  t745 = extract<31:24>(v6519)
  t746 = extract<23:16>(v6519)
  t747 = extract<15:8>(v6519)
  t748 = extract<63:56>(v6628)
  t749 = extract<55:48>(v6628)
  t750 = extract<47:40>(v6628)
  t751 = extract<39:32>(v6628)
  t752 = extract<31:24>(v6628)
  t753 = extract<23:16>(v6628)
  t754 = extract<15:8>(v6628)
  t755 = extract<63:56>(v6874)
  t756 = extract<55:48>(v6874)
  t757 = extract<47:40>(v6874)
  t758 = extract<39:32>(v6874)
  t759 = extract<31:24>(v6874)
  t760 = extract<23:16>(v6874)
  t761 = extract<15:8>(v6874)
  t762 = extract<63:56>(v7008)
  t763 = extract<55:48>(v7008)
  t764 = extract<47:40>(v7008)
  t765 = extract<39:32>(v7008)
  t766 = extract<31:24>(v7008)
  t767 = extract<23:16>(v7008)
  t768 = extract<15:8>(v7008)
  t769 = extract<63:56>(v7092)
  t770 = extract<55:48>(v7092)
  t771 = extract<47:40>(v7092)
  t772 = extract<39:32>(v7092)
  t773 = extract<31:24>(v7092)
  t774 = extract<23:16>(v7092)
  t775 = extract<15:8>(v7092)
  t776 = extract<31:0>(v7159)
  t777 = (v7161 & 0x1de925)
  t778 = (v7152 - v3932)
  t779 = extract<31:0>(v7180)
  t780 = (v7182 + zext<?>(v7174))
  t781 = (v7152 - v7194)
  t782 = (v7185 - (v7164 + zext<?>(v7203)))
  t783 = (v7209 + 0xff8ef492)
  t784 = extract<63:56>(v7265)
  t785 = extract<55:48>(v7265)
  t786 = extract<47:40>(v7265)
  t787 = extract<39:32>(v7265)
  t788 = extract<31:24>(v7265)
  t789 = extract<23:16>(v7265)
  t790 = extract<15:8>(v7265)
  t791 = (extract<31:0>(v7159) & 0x7f146a)
  t792 = (v7328 - v7321)
  t793 = (extract<31:0>(v7367) | v7335)
  t794 = (v7345 - 0x76fe23d3)
  t795 = (extract<31:0>(v7385) + zext<?>(v7379))
  t796 = (v7387 - v7369)
  t797 = (v7396 + 0xffbf8a35)
  t798 = extract<63:56>(v7529)
  t799 = extract<55:48>(v7529)
  t800 = extract<47:40>(v7529)
  t801 = extract<39:32>(v7529)
  t802 = extract<31:24>(v7529)
  t803 = extract<23:16>(v7529)
  t804 = extract<15:8>(v7529)
  t805 = extract<63:56>(v7738)
  t806 = extract<55:48>(v7738)
  t807 = extract<47:40>(v7738)
  t808 = extract<39:32>(v7738)
  t809 = extract<31:24>(v7738)
  t810 = extract<23:16>(v7738)
  t811 = extract<15:8>(v7738)
  t812 = extract<63:56>(v8210)
  t813 = extract<55:48>(v8210)
  t814 = extract<47:40>(v8210)
  t815 = extract<39:32>(v8210)
  t816 = extract<31:24>(v8210)
  t817 = extract<23:16>(v8210)
  t818 = extract<15:8>(v8210)
  t819 = extract<63:56>(v8250)
  t820 = extract<55:48>(v8250)
  t821 = extract<47:40>(v8250)
  t822 = extract<39:32>(v8250)
  t823 = extract<31:24>(v8250)
  t824 = extract<23:16>(v8250)
  t825 = extract<15:8>(v8250)
  t826 = extract<63:56>(v8263)
  t827 = extract<55:48>(v8263)
  t828 = extract<47:40>(v8263)
  t829 = extract<39:32>(v8263)
  t830 = extract<31:24>(v8263)
  t831 = extract<23:16>(v8263)
  t832 = extract<15:8>(v8263)
  t833 = extract<63:56>(v8420)
  t834 = extract<55:48>(v8420)
  t835 = extract<47:40>(v8420)
  t836 = extract<39:32>(v8420)
  t837 = extract<31:24>(v8420)
  t838 = extract<23:16>(v8420)
  t839 = extract<15:8>(v8420)
  t840 = extract<63:56>(v8433)
  t841 = extract<55:48>(v8433)
  t842 = extract<47:40>(v8433)
  t843 = extract<39:32>(v8433)
  t844 = extract<31:24>(v8433)
  t845 = extract<23:16>(v8433)
  t846 = extract<15:8>(v8433)
  t847 = extract<63:56>(v8448)
  t848 = extract<55:48>(v8448)
  t849 = extract<47:40>(v8448)
  t850 = extract<39:32>(v8448)
  t851 = extract<31:24>(v8448)
  t852 = extract<23:16>(v8448)
  t853 = extract<15:8>(v8448)
  t854 = extract<63:56>(v8474)
  t855 = extract<55:48>(v8474)
  t856 = extract<47:40>(v8474)
  t857 = extract<39:32>(v8474)
  t858 = extract<31:24>(v8474)
  t859 = extract<23:16>(v8474)
  t860 = extract<15:8>(v8474)
  t861 = extract<63:56>(v8500)
  t862 = extract<55:48>(v8500)
  t863 = extract<47:40>(v8500)
  t864 = extract<39:32>(v8500)
  t865 = extract<31:24>(v8500)
  t866 = extract<23:16>(v8500)
  t867 = extract<15:8>(v8500)
  t868 = extract<63:56>(v8513)
  t869 = extract<55:48>(v8513)
  t870 = extract<47:40>(v8513)
  t871 = extract<39:32>(v8513)
  t872 = extract<31:24>(v8513)
  t873 = extract<23:16>(v8513)
  t874 = extract<15:8>(v8513)
  t875 = extract<63:56>(v8526)
  t876 = extract<55:48>(v8526)
  t877 = extract<47:40>(v8526)
  t878 = extract<39:32>(v8526)
  t879 = extract<31:24>(v8526)
  t880 = extract<23:16>(v8526)
  t881 = extract<15:8>(v8526)
  t882 = extract<63:56>(v9795)
  t883 = extract<55:48>(v9795)
  t884 = extract<47:40>(v9795)
  t885 = extract<39:32>(v9795)
  t886 = extract<31:24>(v9795)
  t887 = extract<23:16>(v9795)
  t888 = extract<15:8>(v9795)
  t889 = (v9890 - v9897)
  t890 = (extract<31:0>(v9909) & extract<31:0>(v9837))
  t891 = extract<63:56>(v9912)
  t892 = extract<55:48>(v9912)
  t893 = extract<47:40>(v9912)
  t894 = extract<39:32>(v9912)
  t895 = extract<31:24>(v9911)
  t896 = extract<23:16>(v9911)
  t897 = extract<15:8>(v9911)
  t898 = (extract<31:0>(v11000) & 0x1)
  t899 = extract<63:56>(v11043)
  t900 = extract<55:48>(v11043)
  t901 = extract<47:40>(v11043)
  t902 = extract<39:32>(v11043)
  t903 = extract<31:24>(v11042)
  t904 = extract<23:16>(v11042)
  t905 = extract<15:8>(v11042)
  t906 = extract<63:56>(v11072)
  t907 = extract<55:48>(v11072)
  t908 = extract<47:40>(v11072)
  t909 = extract<39:32>(v11072)
  t910 = extract<31:24>(v11072)
  t911 = extract<23:16>(v11072)
  t912 = extract<15:8>(v11072)
  t913 = extract<63:56>(v11133)
  t914 = extract<55:48>(v11133)
  t915 = extract<47:40>(v11133)
  t916 = extract<39:32>(v11133)
  t917 = extract<31:24>(v11133)
  t918 = extract<23:16>(v11133)
  t919 = extract<15:8>(v11133)
  t920 = (extract<31:0>(v11486) & 0x1)
  t921 = extract<63:56>(v11652)
  t922 = extract<55:48>(v11652)
  t923 = extract<47:40>(v11652)
  t924 = extract<39:32>(v11652)
  t925 = extract<31:24>(v11652)
  t926 = extract<23:16>(v11652)
  t927 = extract<15:8>(v11652)
  t928 = extract<63:56>(v11496)
  t929 = extract<55:48>(v11496)
  t930 = extract<47:40>(v11496)
  t931 = extract<39:32>(v11496)
  t932 = extract<31:24>(v11488)
  t933 = extract<23:16>(v11488)
  t934 = extract<15:8>(v11488)
  t935 = extract<63:56>(v12143)
  t936 = extract<55:48>(v12143)
  t937 = extract<47:40>(v12143)
  t938 = extract<39:32>(v12143)
  t939 = extract<63:56>(v12417)
  t940 = extract<55:48>(v12417)
  t941 = extract<47:40>(v12417)
  t942 = extract<39:32>(v12417)
  t943 = extract<31:24>(v12417)
  t944 = extract<23:16>(v12417)
  t945 = extract<15:8>(v12417)
  t946 = extract<63:56>(v11961)
  t947 = extract<55:48>(v11961)
  t948 = extract<47:40>(v11961)
  t949 = extract<39:32>(v11961)
  t950 = extract<31:24>(v11961)
  t951 = extract<23:16>(v11961)
  t952 = extract<15:8>(v11961)
  t953 = extract<63:56>(v12091)
  t954 = extract<55:48>(v12091)
  t955 = extract<47:40>(v12091)
  t956 = extract<39:32>(v12091)
  t957 = extract<31:24>(v12091)
  t958 = extract<23:16>(v12091)
  t959 = extract<15:8>(v12091)
  t960 = extract<63:56>(v12174)
  t961 = extract<55:48>(v12174)
  t962 = extract<47:40>(v12174)
  t963 = extract<39:32>(v12174)
  t964 = extract<31:24>(v12174)
  t965 = extract<23:16>(v12174)
  t966 = extract<15:8>(v12174)
  t967 = (0x1 | v11488)
  t968 = extract<63:56>(v12552)
  t969 = extract<55:48>(v12552)
  t970 = extract<47:40>(v12552)
  t971 = extract<39:32>(v12552)
  t972 = extract<31:24>(v12552)
  t973 = extract<23:16>(v12552)
  t974 = extract<15:8>(v12552)
  t975 = extract<63:56>(v12662)
  t976 = extract<55:48>(v12662)
  t977 = extract<47:40>(v12662)
  t978 = extract<39:32>(v12662)
  t979 = extract<31:24>(v12662)
  t980 = extract<23:16>(v12662)
  t981 = extract<15:8>(v12662)
  t982 = extract<63:56>(v12697)
  t983 = extract<55:48>(v12697)
  t984 = extract<47:40>(v12697)
  t985 = extract<39:32>(v12697)
  t986 = extract<31:24>(v12697)
  t987 = extract<23:16>(v12697)
  t988 = extract<15:8>(v12697)
  t989 = extract<63:56>(v12845)
  t990 = extract<55:48>(v12845)
  t991 = extract<47:40>(v12845)
  t992 = extract<39:32>(v12845)
  t993 = extract<31:24>(v12845)
  t994 = extract<23:16>(v12845)
  t995 = extract<15:8>(v12845)
  t996 = extract<63:56>(v12922)
  t997 = extract<55:48>(v12922)
  t998 = extract<47:40>(v12922)
  t999 = extract<39:32>(v12922)
  t1000 = extract<31:24>(v12922)
  t1001 = extract<23:16>(v12922)
  t1002 = extract<15:8>(v12922)
  t1003 = extract<63:56>(v12975)
  t1004 = extract<55:48>(v12975)
  t1005 = extract<47:40>(v12975)
  t1006 = extract<39:32>(v12975)
  t1007 = extract<31:24>(v12975)
  t1008 = extract<23:16>(v12975)
  t1009 = extract<15:8>(v12975)
  t1010 = extract<63:56>(v13156)
  t1011 = extract<55:48>(v13156)
  t1012 = extract<47:40>(v13156)
  t1013 = extract<39:32>(v13156)
  t1014 = extract<31:24>(v13156)
  t1015 = extract<23:16>(v13156)
  t1016 = extract<15:8>(v13156)
  t1017 = extract<63:56>(v13350)
  t1018 = extract<55:48>(v13350)
  t1019 = extract<47:40>(v13350)
  t1020 = extract<39:32>(v13350)
  t1021 = extract<31:24>(v13350)
  t1022 = extract<23:16>(v13350)
  t1023 = extract<15:8>(v13350)
  t1024 = extract<63:56>(v13453)
  t1025 = extract<55:48>(v13453)
  t1026 = extract<47:40>(v13453)
  t1027 = extract<39:32>(v13453)
  t1028 = extract<31:24>(v13453)
  t1029 = extract<23:16>(v13453)
  t1030 = extract<15:8>(v13453)
  t1031 = extract<63:56>(v13495)
  t1032 = extract<55:48>(v13495)
  t1033 = extract<47:40>(v13495)
  t1034 = extract<39:32>(v13495)
  t1035 = extract<31:24>(v13495)
  t1036 = extract<23:16>(v13495)
  t1037 = extract<15:8>(v13495)
  t1038 = extract<63:56>(v13722)
  t1039 = extract<55:48>(v13722)
  t1040 = extract<47:40>(v13722)
  t1041 = extract<39:32>(v13722)
  t1042 = extract<31:24>(v13722)
  t1043 = extract<23:16>(v13722)
  t1044 = extract<15:8>(v13722)
  t1045 = extract<63:56>(v13730)
  t1046 = extract<55:48>(v13730)
  t1047 = extract<47:40>(v13730)
  t1048 = extract<39:32>(v13730)
  t1049 = extract<31:24>(v13730)
  t1050 = extract<23:16>(v13730)
  t1051 = extract<15:8>(v13730)
  t1052 = extract<63:56>(v13762)
  t1053 = extract<55:48>(v13762)
  t1054 = extract<47:40>(v13762)
  t1055 = extract<39:32>(v13762)
  t1056 = extract<31:24>(v13762)
  t1057 = extract<23:16>(v13762)
  t1058 = extract<15:8>(v13762)
  t1059 = extract<63:56>(v13760)
  t1060 = extract<55:48>(v13760)
  t1061 = extract<47:40>(v13760)
  t1062 = extract<39:32>(v13760)
  t1063 = extract<31:24>(v13760)
  t1064 = extract<23:16>(v13760)
  t1065 = extract<15:8>(v13760)
  t1066 = extract<7:0>(v13908)
  t1067 = (0x2 * extract<7:0>(v13908))
  t1068 = (0x3 * extract<7:0>(v13908))
  t1069 = (0x4 * extract<7:0>(v13908))
  t1070 = (0x5 * extract<7:0>(v13908))
  t1071 = (0x6 * extract<7:0>(v13908))
  t1072 = (0x7 * extract<7:0>(v13908))
  t1073 = (0x8 * extract<7:0>(v13908))
  t1074 = (0x9 * extract<7:0>(v13908))
  t1075 = (0xa * extract<7:0>(v13908))
  t1076 = (0xb * extract<7:0>(v13908))
  t1077 = (0xc * extract<7:0>(v13908))
  t1078 = (0xd * extract<7:0>(v13908))
  t1079 = (0xe * extract<7:0>(v13908))
  t1080 = (0xf * extract<7:0>(v13908))
  t1081 = (0x10 * extract<7:0>(v13908))
  t1082 = (0x11 * extract<7:0>(v13908))
  t1083 = (0x12 * extract<7:0>(v13908))
  t1084 = (0x13 * extract<7:0>(v13908))
  t1085 = (0x14 * extract<7:0>(v13908))
  t1086 = (0x15 * extract<7:0>(v13908))
  t1087 = (0x16 * extract<7:0>(v13908))
  t1088 = (0x17 * extract<7:0>(v13908))
  t1089 = (0x18 * extract<7:0>(v13908))
  t1090 = (0x19 * extract<7:0>(v13908))
  t1091 = (0x1a * extract<7:0>(v13908))
  t1092 = (0x1b * extract<7:0>(v13908))
  t1093 = (0x1c * extract<7:0>(v13908))
  t1094 = (0x1d * extract<7:0>(v13908))
  t1095 = (0x1e * extract<7:0>(v13908))
  t1096 = (0x1f * extract<7:0>(v13908))
  t1097 = (0x20 * extract<7:0>(v13908))
  t1098 = (0x21 * extract<7:0>(v13908))
  t1099 = (0x22 * extract<7:0>(v13908))
  t1100 = (0x23 * extract<7:0>(v13908))
  t1101 = (0x24 * extract<7:0>(v13908))
  t1102 = (0x25 * extract<7:0>(v13908))
  t1103 = (0x26 * extract<7:0>(v13908))
  t1104 = (0x27 * extract<7:0>(v13908))
  t1105 = (0x28 * extract<7:0>(v13908))
  t1106 = (0x29 * extract<7:0>(v13908))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142bb1a04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415e1220: mov rbp, rsp
    rbp = v2809;

    // 0x1415e122a: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1415e1232: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1415e123a: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x1415e1270: mov rsi, r10
    rsi = v2833;

    // 0x1415e1273: xor rsi, rax
    rsi = v2866;

    // 0x1415e127a: mov rcx, rsi
    rcx = v2877;

    // 0x1415e1281: mov r11, rsi
    r11 = v2877;

    // 0x1415e1298: mov r8, r10
    r8 = v2833;

    // 0x1415e129b: mov r14, r10
    r14 = v2833;

    // 0x1415e129e: xor r8, rsi
    r8 = v2913;

    // 0x1415e12a5: mov rcx, r8
    rcx = v2926;

    // 0x1415e12ac: mov r10, r8
    r10 = v2926;

    // 0x1415e12e7: mov r8, r14
    r8 = v2917;

    // 0x1415e12ee: xor r8, rax
    r8 = v3006;

    // 0x1415e12f5: mov rcx, r8
    rcx = v3028;

    // 0x1415e12fc: mov r10, r8
    r10 = v3028;

    // 0x1415e132b: or rcx, rsi
    rcx = v2986;

    // 0x1415e133b: mov r8, r14
    r8 = v2917;

    // 0x1415e133e: xor r8, rsi
    r8 = v3120;

    // 0x1415e1345: mov rcx, r8
    rcx = v3131;

    // 0x1415e134c: mov r10, r8
    r10 = v3131;

    // 0x1415e138d: imul rcx, rsi
    rcx = v3230;

    // 0x1415e1404: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1415e141d: imul rcx, r8
    rcx = t1;

    // 0x1415e1428: add rsi, rcx
    rsi = t2;

    // 0x1415e142f: and r10, rsi
    r10 = t3;

    // 0x1415e1443: imul rcx, r10
    rcx = t4;

    // 0x1415e1447: add rcx, qword ptr [r12 + 0x128]
    rcx = v3422;

    // 0x1415e1456: add rdx, rdi
    rdx = v3303;

    // 0x1415e1459: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1415e1464: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1415e1470: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1415e1485: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x1415e148a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1415e1499: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1415e14a8: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1415e14c6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1415e14d5: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1415e14e4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1415e14f3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1415e1502: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x1415e1534: mov r10, r13
    r10 = v2835;

    // 0x1415e154f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3212;

    // 0x1415e1553: imul rdi, rsi
    rdi = v3678;

    // 0x1415e156f: add rdx, rcx
    rdx = v3721;

    // 0x1415e157c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2917;

    // 0x1415e1580: mov rcx, rdi
    rcx = v3754;

    // 0x1415e159b: or rdi, r8
    rdi = v3767;

    // 0x1415e15bc: imul r10, rsi
    r10 = v3830;

    // 0x1415e15d0: add rcx, r8
    rcx = v3860;

    // 0x1415e15dd: mov rsi, r15
    rsi = v3505;

    // 0x1415e15e4: and r8, r15
    r8 = t5;

    // 0x1415e15e7: add r8, r8
    r8 = t6;

    // 0x1415e15f4: add r10, r15
    r10 = t7;

    // 0x1415e15f7: mov r15, r10
    r15 = v3912;

    // 0x1415e15fa: sub r10, r8
    r10 = t8;

    // 0x1415e15fd: mov r8, rsi
    r8 = v3882;

    // 0x1415e1600: and r8, r13
    r8 = t9;

    // 0x1415e160a: and r15, r13
    r15 = t10;

    // 0x1415e160d: mov r14, rsi
    r14 = v3882;

    // 0x1415e1610: shr r14, 0x28
    r14 = t11;

    // 0x1415e1614: shr rsi, 0x27
    rsi = t12;

    // 0x1415e161f: mov r12d, esi
    r12 = t13;

    // 0x1415e1629: and r12d, 0x7fd3ed
    r12 = t14;

    // 0x1415e163d: mov r8d, r14d
    r8 = t15;

    // 0x1415e1647: adc r8d, 0
    r8 = t16;

    // 0x1415e164b: and r10, r13
    r10 = t17;

    // 0x1415e1651: sbb r8d, r12d
    r8 = t18;

    // 0x1415e1662: add r8d, 0x3fe9f6
    r8 = t19;

    // 0x1415e1669: shl r8, 0x28
    r8 = t20;

    // 0x1415e166d: or r8, r10
    r8 = t21;

    // 0x1415e167a: mov r12, qword ptr [rbp - 0x28]
    r12 = v2835;

    // 0x1415e1692: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3212;

    // 0x1415e1696: imul rdi, rbx
    rdi = v4120;

    // 0x1415e16a0: mov r10, qword ptr [rbp - 0x78]
    r10 = v2831;

    // 0x1415e16aa: mov r13, qword ptr [rbp - 0x10]
    r13 = v3267;

    // 0x1415e16b2: add r15, rdx
    r15 = v4154;

    // 0x1415e16d5: imul r9, rbx
    r9 = v4195;

    // 0x1415e16e6: add rdi, rdx
    rdi = v4231;

    // 0x1415e16f7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3505;

    // 0x1415e16fb: and rax, rdi
    rax = t22;

    // 0x1415e16fe: add rax, rax
    rax = t23;

    // 0x1415e170b: add rdx, rdi
    rdx = t24;

    // 0x1415e170e: mov r10, rdx
    r10 = v4283;

    // 0x1415e1711: sub rdx, rax
    rdx = t25;

    // 0x1415e171e: and r10, rdi
    r10 = t26;

    // 0x1415e1721: mov eax, esi
    rax = t27;

    // 0x1415e1723: and eax, 0x3f132d
    rax = t28;

    // 0x1415e1735: mov r9d, r14d
    r9 = t29;

    // 0x1415e1738: adc r9d, 0
    r9 = t30;

    // 0x1415e173c: and rdx, rdi
    rdx = t31;

    // 0x1415e1742: sbb r9d, eax
    r9 = t32;

    // 0x1415e1753: add r9d, 0x1f8996
    r9 = t33;

    // 0x1415e175a: shl r9, 0x28
    r9 = t34;

    // 0x1415e175e: or r9, rdx
    r9 = t35;

    // 0x1415e176b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2917;

    // 0x1415e176f: xor rdx, rax
    rdx = v4403;

    // 0x1415e1776: mov rcx, rdx
    rcx = v4414;

    // 0x1415e177d: mov rdi, rdx
    rdi = v4414;

    // 0x1415e1791: mov rsi, rdi
    rsi = v4454;

    // 0x1415e17a5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3611;

    // 0x1415e17ac: mov rax, rdi
    rax = v4476;

    // 0x1415e17b6: mov rcx, rax
    rcx = v4487;

    // 0x1415e17bd: mov rdx, rax
    rdx = v4487;

    // 0x1415e17d4: mov r11, rdi
    r11 = v4476;

    // 0x1415e17d7: mov r14, rdi
    r14 = v4476;

    // 0x1415e17e1: mov rcx, r11
    rcx = v4536;

    // 0x1415e17e8: mov rax, r11
    rax = v4536;

    // 0x1415e180a: mov r10, rdi
    r10 = v4476;

    // 0x1415e1814: mov rcx, r10
    rcx = v4598;

    // 0x1415e181b: mov r11, r10
    r11 = v4598;

    // 0x1415e1849: mov r10, rdx
    r10 = v4656;

    // 0x1415e1859: imul rdx, rbx
    rdx = v4667;

    // 0x1415e185d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2835;

    // 0x1415e186b: mov rsi, r13
    rsi = v4162;

    // 0x1415e189d: mov r12, r14
    r12 = v4527;

    // 0x1415e18a7: mov rcx, r12
    rcx = v4761;

    // 0x1415e18ae: mov r13, r12
    r13 = v4761;

    // 0x1415e18de: mov rbx, rcx
    rbx = v4842;

    // 0x1415e18eb: mov r12, r14
    r12 = v4527;

    // 0x1415e18f5: mov rcx, r12
    rcx = v4857;

    // 0x1415e18fc: mov rsi, r12
    rsi = v4857;

    // 0x1415e1921: add r8, rdx
    r8 = v4675;

    // 0x1415e1924: mov rax, rsi
    rax = v4917;

    // 0x1415e193b: add rdi, r8
    rdi = v4935;

    // 0x1415e1944: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3267;

    // 0x1415e1969: mov r12, rcx
    r12 = v5034;

    // 0x1415e1976: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2835;

    // 0x1415e19a3: mov r14, qword ptr [rbp - 0x30]
    r14 = v3492;

    // 0x1415e19a7: mov r8, r14
    r8 = v5086;

    // 0x1415e19b1: mov rcx, r8
    rcx = v5097;

    // 0x1415e19b8: mov rax, r8
    rax = v5097;

    // 0x1415e19cc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3505;

    // 0x1415e19e5: mov r8, r14
    r8 = v5086;

    // 0x1415e19ef: mov rcx, r8
    rcx = v5163;

    // 0x1415e19f6: mov r10, r8
    r10 = v5163;

    // 0x1415e1a21: mov r11, r14
    r11 = v5086;

    // 0x1415e1a2b: mov rcx, r11
    rcx = v5230;

    // 0x1415e1a32: mov r8, r11
    r8 = v5230;

    // 0x1415e1a50: mov r11, r14
    r11 = v5086;

    // 0x1415e1a5a: mov rcx, r11
    rcx = v5288;

    // 0x1415e1a61: mov r15, r11
    r15 = v5288;

    // 0x1415e1a98: mov r11, r12
    r11 = v5038;

    // 0x1415e1aa2: add r12, rdi
    r12 = v4967;

    // 0x1415e1ad4: mov r8, r14
    r8 = v5086;

    // 0x1415e1ade: mov rcx, r8
    rcx = v5455;

    // 0x1415e1ae5: mov rdx, r8
    rdx = v5455;

    // 0x1415e1af9: mov r10, qword ptr [rbp - 0x50]
    r10 = v4243;

    // 0x1415e1b0f: mov rax, rdx
    rax = v5510;

    // 0x1415e1b15: sub rax, r11
    rax = v5530;

    // 0x1415e1b18: sub rax, rbx
    rax = v5538;

    // 0x1415e1b32: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t36;

    // 0x1415e1b3a: add rdx, qword ptr [rbp - 0xa0]
    rdx = t37;

    // 0x1415e1b41: mov rcx, rdx
    rcx = v5570;

    // 0x1415e1b44: shr rcx, 0x3f
    rcx = t38;

    // 0x1415e1b48: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3368;

    // 0x1415e1b4f: shr r8, 0x3f
    r8 = t39;

    // 0x1415e1b53: mov rax, qword ptr [rbp - 0x18]
    rax = v3383;

    // 0x1415e1b57: shr rax, 0x3f
    rax = t40;

    // 0x1415e1b5f: xor r8d, eax
    r8 = t41;

    // 0x1415e1b62: mov r14d, eax
    r14 = t42;

    // 0x1415e1b65: xor r14b, cl
    r14 = t43;

    // 0x1415e1b68: and r14b, r8b
    r14 = t44;

    // 0x1415e1b6b: xor r14b, cl
    r14 = t45;

    // 0x1415e1b78: mov r9, rdx
    r9 = v5570;

    // 0x1415e1b7b: xor r9, r15
    r9 = t46;

    // 0x1415e1b7e: imul r9, r15
    r9 = t47;

    // 0x1415e1b82: mov rcx, r9
    rcx = v5659;

    // 0x1415e1b85: shr rcx, 0x3c
    rcx = t48;

    // 0x1415e1b89: mov rsi, r9
    rsi = v5659;

    // 0x1415e1b8c: shr rsi, 0x20
    rsi = t49;

    // 0x1415e1b90: shr rsi, cl
    rsi = t50;

    // 0x1415e1b9d: mov rax, rdx
    rax = v5570;

    // 0x1415e1ba0: xor rax, r10
    rax = t51;

    // 0x1415e1ba3: imul rax, r10
    rax = t52;

    // 0x1415e1ba7: mov rcx, rax
    rcx = v5699;

    // 0x1415e1baa: shr rcx, 0x3c
    rcx = t53;

    // 0x1415e1bae: mov r13, rax
    r13 = v5699;

    // 0x1415e1bb1: shr r13, 0x20
    r13 = t54;

    // 0x1415e1bb5: shr r13, cl
    r13 = t55;

    // 0x1415e1bb8: xor rsi, r9
    rsi = t56;

    // 0x1415e1bbb: imul rsi, r15
    rsi = t57;

    // 0x1415e1bbf: xor r13, rax
    r13 = t58;

    // 0x1415e1bc2: imul r13, r10
    r13 = t59;

    // 0x1415e1bc6: xor r13, rsi
    r13 = t60;

    // 0x1415e1bd3: xor rax, r13
    rax = t61;

    // 0x1415e1be0: mov r10, rdx
    r10 = v5570;

    // 0x1415e1be3: xor r10, r9
    r10 = t62;

    // 0x1415e1be6: imul r10, r9
    r10 = t63;

    // 0x1415e1bea: mov rcx, r10
    rcx = v5777;

    // 0x1415e1bed: shr rcx, 0x3c
    rcx = t64;

    // 0x1415e1bf1: mov r15, r10
    r15 = v5777;

    // 0x1415e1bf4: shr r15, 0x20
    r15 = t65;

    // 0x1415e1bf8: shr r15, cl
    r15 = t66;

    // 0x1415e1bfb: xor r15, r10
    r15 = t67;

    // 0x1415e1bfe: imul r15, r9
    r15 = t68;

    // 0x1415e1c02: xor r15, rsi
    r15 = t69;

    // 0x1415e1c0f: xor r10, r15
    r10 = t70;

    // 0x1415e1c12: or r10, rax
    r10 = t71;

    // 0x1415e1c1f: xor rdx, rax
    rdx = t72;

    // 0x1415e1c22: imul rdx, rax
    rdx = t73;

    // 0x1415e1c26: mov rcx, rdx
    rcx = v5849;

    // 0x1415e1c29: shr rcx, 0x3c
    rcx = t74;

    // 0x1415e1c2d: mov r9, rdx
    r9 = v5849;

    // 0x1415e1c30: shr r9, 0x20
    r9 = t75;

    // 0x1415e1c34: shr r9, cl
    r9 = t76;

    // 0x1415e1c37: xor r9, rdx
    r9 = t77;

    // 0x1415e1c3a: imul r9, rax
    r9 = t78;

    // 0x1415e1c3e: xor r9, rsi
    r9 = t79;

    // 0x1415e1c4b: xor rax, r9
    rax = t80;

    // 0x1415e1c4e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5431;

    // 0x1415e1c5b: mov r15, rcx
    r15 = v5909;

    // 0x1415e1c62: or rax, r10
    rax = t81;

    // 0x1415e1c65: not r14b
    r14 = t82;

    // 0x1415e1c68: setne al
    rax = t83;

    // 0x1415e1c6b: and al, r14b
    rax = t84;

    // 0x1415e1c6e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5598;

    // 0x1415e1c72: xor cl, al
    rcx = t85;

    // 0x1415e1c74: and cl, r8b
    rcx = t86;

    // 0x1415e1c77: xor cl, al
    rcx = t87;

    // 0x1415e1c79: movzx eax, cl
    rax = t88;

    // 0x1415e1c7e: mov rdx, rax
    rdx = v5978;

    // 0x1415e1c81: add r12, rbx
    r12 = v5382;

    // 0x1415e1c84: add r12, r11
    r12 = v5987;

    // 0x1415e1c9b: add rdi, qword ptr [rbp - 0xb8]
    rdi = v6013;

    // 0x1415e1ca2: add rdi, rbx
    rdi = v6021;

    // 0x1415e1ca5: add rdi, r11
    rdi = v6029;

    // 0x1415e1cb9: mov r11, rdx
    r11 = v5985;

    // 0x1415e1cc0: add rcx, rax
    rcx = v6047;

    // 0x1415e1cc3: mov r10, rcx
    r10 = v6072;

    // 0x1415e1cca: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4698;

    // 0x1415e1cce: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5011;

    // 0x1415e1cd2: or rsi, rdi
    rsi = v6095;

    // 0x1415e1cd5: mov r13, rsi
    r13 = v6097;

    // 0x1415e1cd8: or r13, qword ptr [rbp - 0x20]
    r13 = v5400;

    // 0x1415e1cdc: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2993;

    // 0x1415e1ce3: or r9, r13
    r9 = v6106;

    // 0x1415e1ce6: or r9, qword ptr [rbp - 0xe8]
    r9 = v3195;

    // 0x1415e1ced: or r9, qword ptr [rbp - 0xf0]
    r9 = v3091;

    // 0x1415e1d02: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3466;

    // 0x1415e1d09: imul rdx, rcx
    rdx = t89;

    // 0x1415e1d0d: or r9, r15
    r9 = v5920;

    // 0x1415e1d10: mov r15, qword ptr [rbp - 0x70]
    r15 = v4888;

    // 0x1415e1d14: or r9, r15
    r9 = v6153;

    // 0x1415e1d29: add r8, rdx
    r8 = v6142;

    // 0x1415e1d36: imul rdx, rcx
    rdx = t90;

    // 0x1415e1d3e: add r9, rdx
    r9 = v6182;

    // 0x1415e1d45: add r9, r8
    r9 = v6172;

    // 0x1415e1d63: mov r8b, byte ptr [rbp - 1]
    r8 = t91;

    // 0x1415e1d67: mov cl, byte ptr [rbp - 3]
    rcx = t92;

    // 0x1415e1d6a: or r8b, cl
    r8 = t93;

    // 0x1415e1d6d: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4824;

    // 0x1415e1d7b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1415e1d98: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3479;

    // 0x1415e1d9f: imul r10, r9
    r10 = t94;

    // 0x1415e1dad: imul r11, r9
    r11 = t95;

    // 0x1415e1db1: lea r14, [rax + r9]
    r14 = t96;

    // 0x1415e1db5: add r10, rax
    r10 = t97;

    // 0x1415e1db8: add r11, rax
    r11 = t98;

    // 0x1415e1dcb: imul r14, rax
    r14 = v6289;

    // 0x1415e1dcf: sub r10, r14
    r10 = t99;

    // 0x1415e1dd2: sub r11, r14
    r11 = t100;

    // 0x1415e1dd5: add r14, rdx
    r14 = t101;

    // 0x1415e1dd8: mov r8, qword ptr [rbp - 0x10]
    r8 = v5909;

    // 0x1415e1ddc: mov r9, r8
    r9 = v6371;

    // 0x1415e1ddf: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5400;

    // 0x1415e1de3: or r9, rdi
    r9 = v6375;

    // 0x1415e1dea: sub r11, r10
    r11 = v6355;

    // 0x1415e1ded: add r14, r10
    r14 = v6363;

    // 0x1415e1dfa: add rdx, r14
    rdx = t102;

    // 0x1415e1dfd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5985;

    // 0x1415e1e05: add rdx, r11
    rdx = v6406;

    // 0x1415e1e17: mov rax, qword ptr [rbp - 0x78]
    rax = v2831;

    // 0x1415e1e37: add r11, qword ptr [rbp - 0x38]
    r11 = t103;

    // 0x1415e1e3b: add r11, r10
    r11 = t104;

    // 0x1415e1e4b: mov rdx, r15
    rdx = v6153;

    // 0x1415e1e4e: or rdx, qword ptr [rbp - 0x40]
    rdx = v3212;

    // 0x1415e1e52: or r13, r8
    r13 = v6371;

    // 0x1415e1e55: mov r15, r8
    r15 = v6371;

    // 0x1415e1e58: or r13, rdx
    r13 = v6483;

    // 0x1415e1e5b: or r13, rcx
    r13 = v6499;

    // 0x1415e1e5e: mov r8, rcx
    r8 = v6414;

    // 0x1415e1e61: imul r11, r13
    r11 = v6463;

    // 0x1415e1e65: add r10, r11
    r10 = t105;

    // 0x1415e1e77: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3520;

    // 0x1415e1e8f: or rsi, rdx
    rsi = v6483;

    // 0x1415e1e92: mov rax, qword ptr [rbp - 0x100]
    rax = v3507;

    // 0x1415e1e99: lea r10, [r11 + rax]
    r10 = t106;

    // 0x1415e1e9d: imul rsi, r10
    rsi = v6565;

    // 0x1415e1eab: imul r10, rax
    r10 = t107;

    // 0x1415e1eaf: add r10, r11
    r10 = t108;

    // 0x1415e1ec0: sub r10, rsi
    r10 = t109;

    // 0x1415e1ec3: add rsi, r11
    rsi = t110;

    // 0x1415e1ed0: add r11, rsi
    r11 = t111;

    // 0x1415e1ed3: or r9, r8
    r9 = v6513;

    // 0x1415e1eda: add r11, r10
    r11 = v6609;

    // 0x1415e1ee5: mov rax, qword ptr [rbp - 0x60]
    rax = v2917;

    // 0x1415e1ee9: mov r10, rax
    r10 = v6647;

    // 0x1415e1eec: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3598;

    // 0x1415e1f05: mov r11, rcx
    r11 = v6651;

    // 0x1415e1f10: add rsi, r11
    rsi = v6669;

    // 0x1415e1f13: add r10, rcx
    r10 = v6651;

    // 0x1415e1f32: add r10, rsi
    r10 = v6677;

    // 0x1415e1f43: add rbx, rsi
    rbx = v6677;

    // 0x1415e1f54: add r14, rsi
    r14 = v6677;

    // 0x1415e1f57: add rsi, rax
    rsi = v6677;

    // 0x1415e1f5a: mov rcx, rax
    rcx = v6647;

    // 0x1415e1f5d: imul rsi, qword ptr [rbp - 0x18]
    rsi = v6741;

    // 0x1415e1f6e: mov rsi, rdi
    rsi = v6375;

    // 0x1415e1f75: sub rbx, r10
    rbx = v6763;

    // 0x1415e1f78: sub r14, r10
    r14 = v6771;

    // 0x1415e1f7b: add r11, r10
    r11 = v6789;

    // 0x1415e1f82: sub r14, rbx
    r14 = v6801;

    // 0x1415e1f85: add r11, rbx
    r11 = v6817;

    // 0x1415e1f8c: add r11, r14
    r11 = v6837;

    // 0x1415e1f97: mov rax, qword ptr [rbp - 0x130]
    rax = v3533;

    // 0x1415e1f9e: sub rax, rcx
    rax = v6860;

    // 0x1415e1fa1: imul rax, r13
    rax = v6862;

    // 0x1415e1fa5: add rax, rcx
    rax = v6870;

    // 0x1415e1fb0: mov rax, qword ptr [rbp - 0x140]
    rax = v3546;

    // 0x1415e1fc9: add r10, rax
    r10 = v6893;

    // 0x1415e1fe8: add rbx, r11
    rbx = v6915;

    // 0x1415e1feb: mov rsi, r8
    rsi = v6513;

    // 0x1415e1fee: or rsi, r15
    rsi = v6497;

    // 0x1415e1ff5: add rsi, r10
    rsi = v6905;

    // 0x1415e200e: mov rax, qword ptr [rbp - 0x148]
    rax = v3559;

    // 0x1415e2015: sub rax, rsi
    rax = t112;

    // 0x1415e2022: add r10, rax
    r10 = t113;

    // 0x1415e2032: imul r10, r13
    r10 = v6986;

    // 0x1415e2036: add r11, r10
    r11 = v7004;

    // 0x1415e2041: mov al, byte ptr [rbp - 2]
    rax = t114;

    // 0x1415e2044: or al, byte ptr [rbp - 1]
    rax = t115;

    // 0x1415e204d: or rsi, r15
    rsi = v7038;

    // 0x1415e2050: imul rsi, qword ptr [rbp - 0x150]
    rsi = v3426;

    // 0x1415e2062: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3402;

    // 0x1415e2069: imul r10, rbx
    r10 = t116;

    // 0x1415e2077: imul r11, rbx
    r11 = t117;

    // 0x1415e207b: add r10, rsi
    r10 = t118;

    // 0x1415e207e: sub r11, rsi
    r11 = t119;

    // 0x1415e2085: mov r15, r8
    r15 = v6513;

    // 0x1415e2088: add r11, r10
    r11 = v7070;

    // 0x1415e209d: mov r8, qword ptr [rbp - 0x38]
    r8 = v3505;

    // 0x1415e20a1: and rsi, r8
    rsi = t120;

    // 0x1415e20a4: add rsi, rsi
    rsi = t121;

    // 0x1415e20b1: add r10, r8
    r10 = t122;

    // 0x1415e20b4: mov r11, r10
    r11 = v7132;

    // 0x1415e20b7: sub r10, rsi
    r10 = t123;

    // 0x1415e20c4: and r11, rax
    r11 = t124;

    // 0x1415e20c7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3966;

    // 0x1415e20ce: mov esi, ecx
    rsi = t125;

    // 0x1415e20d0: and esi, 0x1de925
    rsi = t126;

    // 0x1415e20dd: mov r14, qword ptr [rbp - 0x108]
    r14 = v3959;

    // 0x1415e20e4: mov ebx, r14d
    rbx = t127;

    // 0x1415e20e7: adc ebx, 0
    rbx = t128;

    // 0x1415e20ea: and r10, rax
    r10 = t129;

    // 0x1415e20f0: sbb ebx, esi
    rbx = t130;

    // 0x1415e20f2: add ebx, 0xff8ef492
    rbx = t131;

    // 0x1415e20f8: shl rbx, 0x28
    rbx = t132;

    // 0x1415e20fc: or rbx, r10
    rbx = t133;

    // 0x1415e2109: imul rsi, rbx
    rsi = t134;

    // 0x1415e2117: imul r10, rbx
    r10 = t135;

    // 0x1415e211b: add r10, qword ptr [rbp - 0x158]
    r10 = t136;

    // 0x1415e2122: imul r10, r13
    r10 = v7253;

    // 0x1415e2126: add r10, rsi
    r10 = t137;

    // 0x1415e213b: mov rdi, r8
    rdi = v7113;

    // 0x1415e213e: and rdi, rsi
    rdi = t138;

    // 0x1415e2141: add r8, rsi
    r8 = t139;

    // 0x1415e2144: add rdi, rdi
    rdi = t140;

    // 0x1415e2147: mov rsi, r8
    rsi = v7295;

    // 0x1415e214a: sub r8, rdi
    r8 = t141;

    // 0x1415e214d: and rsi, rax
    rsi = t142;

    // 0x1415e2150: and r8, rax
    r8 = t143;

    // 0x1415e2153: and ecx, 0x7f146a
    rcx = t144;

    // 0x1415e2159: mov rdi, rsi
    rdi = v7321;

    // 0x1415e215c: shr rdi, 6
    rdi = t145;

    // 0x1415e2165: seta bl
    rbx = t146;

    // 0x1415e2168: or ebx, ecx
    rbx = t147;

    // 0x1415e2171: mov rdi, r14
    rdi = v7180;

    // 0x1415e2174: adc edi, 0
    rdi = t148;

    // 0x1415e2177: sub edi, ebx
    rdi = t149;

    // 0x1415e2179: add edi, 0xffbf8a35
    rdi = t150;

    // 0x1415e217f: shl rdi, 0x28
    rdi = t151;

    // 0x1415e2183: or rdi, r8
    rdi = t152;

    // 0x1415e2190: imul rsi, rdi
    rsi = t153;

    // 0x1415e2194: mov r10, rdi
    r10 = v7421;

    // 0x1415e21a1: imul rdi, r10
    rdi = t154;

    // 0x1415e21af: mov r11, qword ptr [rbp - 0x160]
    r11 = v3585;

    // 0x1415e21b6: imul r10, r11
    r10 = t155;

    // 0x1415e21ba: add r11, rdi
    r11 = t156;

    // 0x1415e21bd: add r10, rdi
    r10 = t157;

    // 0x1415e21c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4698;

    // 0x1415e21c4: or rdx, rcx
    rdx = v6483;

    // 0x1415e21c7: imul rdx, r11
    rdx = v7450;

    // 0x1415e21cb: add rsi, rdx
    rsi = t158;

    // 0x1415e21ce: sub r10, rdx
    r10 = t159;

    // 0x1415e21d1: sub r11, rdx
    r11 = t160;

    // 0x1415e21d4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5011;

    // 0x1415e21dc: add rsi, r10
    rsi = v7479;

    // 0x1415e21df: sub r11, r10
    r11 = v7495;

    // 0x1415e21e6: add r11, rsi
    r11 = v7509;

    // 0x1415e21f1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3353;

    // 0x1415e21f8: mov rdx, rdi
    rdx = v7548;

    // 0x1415e21fb: mov r10, qword ptr [rbp - 0x88]
    r10 = v3611;

    // 0x1415e2202: sub rdx, r10
    rdx = t161;

    // 0x1415e2214: mov rsi, r10
    rsi = v7552;

    // 0x1415e2217: mov r11, r10
    r11 = v7552;

    // 0x1415e2222: add r8, rsi
    r8 = v7572;

    // 0x1415e2225: lea rsi, [r8 + rdi]
    rsi = t162;

    // 0x1415e2229: mov r10, rdi
    r10 = v7548;

    // 0x1415e222c: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7588;

    // 0x1415e223b: imul rax, rdi
    rax = t163;

    // 0x1415e2249: imul rdi, r10
    rdi = t164;

    // 0x1415e224d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3368;

    // 0x1415e2254: add r10, r8
    r10 = t165;

    // 0x1415e2257: add rax, r8
    rax = t166;

    // 0x1415e225a: add rdi, r8
    rdi = t167;

    // 0x1415e225d: add rdx, r11
    rdx = v7570;

    // 0x1415e226e: mov rdx, r10
    rdx = v7610;

    // 0x1415e2271: sub rdx, rsi
    rdx = t168;

    // 0x1415e2274: sub rax, rsi
    rax = t169;

    // 0x1415e2277: sub rdi, rsi
    rdi = t170;

    // 0x1415e227a: add r8, rsi
    r8 = t171;

    // 0x1415e227d: mov r13, qword ptr [rbp - 0x20]
    r13 = v5400;

    // 0x1415e2285: sub rax, rdx
    rax = v7658;

    // 0x1415e2288: sub rdi, rdx
    rdi = v7666;

    // 0x1415e228b: add r8, rdx
    r8 = v7674;

    // 0x1415e228e: mov r9, qword ptr [rbp - 0x10]
    r9 = v5909;

    // 0x1415e2296: sub rdi, rax
    rdi = v7696;

    // 0x1415e2299: add r8, rax
    r8 = v7704;

    // 0x1415e22a0: add r8, rdi
    r8 = v7726;

    // 0x1415e22bc: mov r15, qword ptr [rbp - 0x40]
    r15 = v3212;

    // 0x1415e22c0: imul rax, r15
    rax = v7759;

    // 0x1415e22d5: add rdx, rax
    rdx = v7769;

    // 0x1415e22d8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4917;

    // 0x1415e22ef: mov r14, qword ptr [rbp - 0x70]
    r14 = v4888;

    // 0x1415e22f7: add rax, rdx
    rax = v7787;

    // 0x1415e22fa: mov rsi, rax
    rsi = v7821;

    // 0x1415e2300: mov rdi, rsi
    rdi = v7831;

    // 0x1415e2303: mov r11, qword ptr [rbp - 0x98]
    r11 = v3453;

    // 0x1415e232c: sub rsi, rdx
    rsi = v7831;

    // 0x1415e2340: sub rsi, r8
    rsi = v7875;

    // 0x1415e234a: sub rsi, rdi
    rsi = v7897;

    // 0x1415e235d: add rax, rdx
    rax = v7935;

    // 0x1415e2360: add rax, r8
    rax = v7943;

    // 0x1415e2363: add rax, rdi
    rax = v7951;

    // 0x1415e2373: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5985;

    // 0x1415e237b: add rdx, r10
    rdx = v7969;

    // 0x1415e23a5: imul rax, r15
    rax = v8023;

    // 0x1415e23b3: imul rsi, r15
    rsi = v8029;

    // 0x1415e23c1: or r14, qword ptr [rbp - 0x58]
    r14 = v4698;

    // 0x1415e23cd: sub rsi, r14
    rsi = v8031;

    // 0x1415e23e1: sub rsi, rdi
    rsi = v8050;

    // 0x1415e23f5: sub rsi, r8
    rsi = v8072;

    // 0x1415e23ff: sub rsi, rdx
    rsi = v8094;

    // 0x1415e241a: add rax, r14
    rax = v8136;

    // 0x1415e241d: add rax, rdi
    rax = v8144;

    // 0x1415e2420: add rax, r8
    rax = v8152;

    // 0x1415e2423: add rax, rdx
    rax = v8160;

    // 0x1415e2426: add rax, r10
    rax = v8168;

    // 0x1415e2441: pop rbp
    rbp = v2057;

    // 0x1428717c3: mov rbp, rsp
    rbp = v8215;

    // 0x1428717cd: mov rax, qword ptr [r12]
    rax = v6080;

    // 0x1428717d8: mov rax, qword ptr [r12 + 8]
    rax = v6202;

    // 0x1428717e4: mov rax, qword ptr [r12 + 0x30]
    rax = v6420;

    // 0x1428717f0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1428717fc: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7983;

    // 0x142871827: mov r8, rdx
    r8 = v8322;

    // 0x14287187b: imul rdx, r8
    rdx = v8366;

    // 0x14287187f: mov rdi, r8
    rdi = v8324;

    // 0x142871882: mov rax, qword ptr [r12 + 0x50]
    rax = v6519;

    // 0x14287188b: mov rax, qword ptr [r12 + 0x88]
    rax = v6628;

    // 0x142871897: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14287189f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428718ae: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6841;

    // 0x1428718bd: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v6874;

    // 0x1428718cc: mov rcx, qword ptr [r12 + 0x108]
    rcx = v6946;

    // 0x1428718db: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7265;

    // 0x1428718ea: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7529;

    // 0x1428718f9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7738;

    // 0x142871923: mov r11, r8
    r11 = v8552;

    // 0x142871933: mov r15, rax
    r15 = v8539;

    // 0x142871936: xor r15, r14
    r15 = v8570;

    // 0x14287193d: mov rcx, r15
    rcx = v8581;

    // 0x142871944: mov rbx, r15
    rbx = v8581;

    // 0x14287196c: mov r15, rax
    r15 = v8539;

    // 0x14287196f: xor r15, r14
    r15 = v8631;

    // 0x142871976: mov rcx, r15
    rcx = v8642;

    // 0x14287197d: mov r11, r15
    r11 = v8642;

    // 0x14287199b: mov r15, rax
    r15 = v8539;

    // 0x14287199e: xor r15, r14
    r15 = v8689;

    // 0x1428719a5: mov rcx, r15
    rcx = v8700;

    // 0x1428719b3: mov r12, r15
    r12 = v8700;

    // 0x1428719ee: mov r15, rax
    r15 = v8539;

    // 0x1428719f1: xor r15, r14
    r15 = v8783;

    // 0x1428719f8: mov rcx, r15
    rcx = v8794;

    // 0x1428719ff: mov r12, r15
    r12 = v8794;

    // 0x142871a20: imul r9, rdi
    r9 = v8393;

    // 0x142871a28: mov rcx, r13
    rcx = v8446;

    // 0x142871a45: mov r11, rax
    r11 = v8539;

    // 0x142871a4c: mov r14, rax
    r14 = v8539;

    // 0x142871a57: mov r12, rax
    r12 = v8539;

    // 0x142871a8c: mov r14, r12
    r14 = v8925;

    // 0x142871acd: mov r15, rax
    r15 = v9097;

    // 0x142871ad0: add r11, rdx
    r11 = v9054;

    // 0x142871ad3: mov r13, rdi
    r13 = v8418;

    // 0x142871ad6: imul r11, rdi
    r11 = v9105;

    // 0x142871ada: mov r10, qword ptr [rbp - 0x88]
    r10 = v8513;

    // 0x142871ae8: sub r10, rdi
    r10 = t172;

    // 0x142871b13: mov rax, rsi
    rax = v8289;

    // 0x142871b39: imul r10, rdx
    r10 = v9123;

    // 0x142871b3d: mov r12, rdx
    r12 = v9180;

    // 0x142871b44: sub rbx, r10
    rbx = t173;

    // 0x142871b51: add rcx, rbx
    rcx = t174;

    // 0x142871b5c: add rcx, r14
    rcx = v9244;

    // 0x142871b72: add r10, rdi
    r10 = t175;

    // 0x142871b75: mov r9, rdi
    r9 = v9121;

    // 0x142871b78: imul rcx, r13
    rcx = v9267;

    // 0x142871b8d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8337;

    // 0x142871bae: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8276;

    // 0x142871bd3: imul rsi, r12
    rsi = v9338;

    // 0x142871bf5: add rsi, r10
    rsi = v9434;

    // 0x142871bf8: mov r14, rsi
    r14 = v9446;

    // 0x142871c08: mov r12, rax
    r12 = v9178;

    // 0x142871c0f: sub rdi, r11
    rdi = v9467;

    // 0x142871c12: mov rax, r11
    rax = v9315;

    // 0x142871c26: mov r9, qword ptr [rbp - 0x30]
    r9 = v8433;

    // 0x142871c2a: mov r10, r9
    r10 = v9498;

    // 0x142871c2d: xor r10, r8
    r10 = t176;

    // 0x142871c30: imul r10, r8
    r10 = t177;

    // 0x142871c34: mov rcx, r10
    rcx = v9509;

    // 0x142871c37: shr rcx, 0x3c
    rcx = t178;

    // 0x142871c3b: mov rsi, r10
    rsi = v9509;

    // 0x142871c3e: shr rsi, 0x20
    rsi = t179;

    // 0x142871c42: shr rsi, cl
    rsi = t180;

    // 0x142871c52: xor rsi, r10
    rsi = t181;

    // 0x142871c55: imul rsi, r8
    rsi = t182;

    // 0x142871c63: mov r8, r9
    r8 = v9498;

    // 0x142871c66: xor r8, rdi
    r8 = t183;

    // 0x142871c69: imul r8, rdi
    r8 = t184;

    // 0x142871c6d: mov rcx, r8
    rcx = v9570;

    // 0x142871c70: shr rcx, 0x3c
    rcx = t185;

    // 0x142871c74: mov r10, r8
    r10 = v9570;

    // 0x142871c77: shr r10, 0x20
    r10 = t186;

    // 0x142871c7b: shr r10, cl
    r10 = t187;

    // 0x142871c7e: xor r10, r8
    r10 = t188;

    // 0x142871c81: mov rbx, r10
    rbx = v9599;

    // 0x142871c8e: mov r11, r9
    r11 = v9498;

    // 0x142871c91: xor r11, r10
    r11 = t189;

    // 0x142871c94: imul r11, r10
    r11 = t190;

    // 0x142871c98: mov rcx, r11
    rcx = v9619;

    // 0x142871c9b: shr rcx, 0x3c
    rcx = t191;

    // 0x142871c9f: mov r8, r11
    r8 = v9619;

    // 0x142871ca2: shr r8, 0x20
    r8 = t192;

    // 0x142871ca6: shr r8, cl
    r8 = t193;

    // 0x142871ca9: imul rbx, rdi
    rbx = t194;

    // 0x142871cad: xor r8, r11
    r8 = t195;

    // 0x142871cb0: imul r8, r10
    r8 = t196;

    // 0x142871cb4: xor r8, rsi
    r8 = t197;

    // 0x142871cc1: mov r10, r9
    r10 = v9498;

    // 0x142871cc4: xor r10, rdi
    r10 = t198;

    // 0x142871cc7: imul r10, rdi
    r10 = t199;

    // 0x142871ccb: mov rcx, r10
    rcx = v9681;

    // 0x142871cce: shr rcx, 0x3c
    rcx = t200;

    // 0x142871cd2: mov r11, r10
    r11 = v9681;

    // 0x142871cd5: shr r11, 0x20
    r11 = t201;

    // 0x142871cd9: shr r11, cl
    r11 = t202;

    // 0x142871ce6: xor rcx, r8
    rcx = t203;

    // 0x142871ce9: xor r11, r10
    r11 = t204;

    // 0x142871cec: imul r11, rdi
    r11 = t205;

    // 0x142871cf0: xor r11, rsi
    r11 = t206;

    // 0x142871cfd: xor r8, r11
    r8 = t207;

    // 0x142871d04: imul r14, r13
    r14 = v9454;

    // 0x142871d0f: imul r15, r13
    r15 = v9540;

    // 0x142871d13: add r15, rax
    r15 = v9772;

    // 0x142871d1d: xor rbx, rsi
    rbx = t208;

    // 0x142871d31: add rdi, rbx
    rdi = t209;

    // 0x142871d36: or r8, rcx
    r8 = t210;

    // 0x142871d39: sete bl
    rbx = t211;

    // 0x142871d46: mov r10, r9
    r10 = v9498;

    // 0x142871d49: xor r10, r8
    r10 = t212;

    // 0x142871d4c: imul r10, r8
    r10 = t213;

    // 0x142871d50: mov rcx, r10
    rcx = v9850;

    // 0x142871d53: shr rcx, 0x3c
    rcx = t214;

    // 0x142871d57: mov r11, r10
    r11 = v9850;

    // 0x142871d5a: shr r11, 0x20
    r11 = t215;

    // 0x142871d5e: shr r11, cl
    r11 = t216;

    // 0x142871d61: xor r11, r10
    r11 = t217;

    // 0x142871d64: imul r11, r8
    r11 = t218;

    // 0x142871d68: xor r11, rsi
    r11 = t219;

    // 0x142871d7d: sete al
    rax = t220;

    // 0x142871d80: and eax, ebx
    rax = t221;

    // 0x142871da4: imul rdi, rax
    rdi = t222;

    // 0x142871dad: mov r8, qword ptr [rbp - 0x58]
    r8 = v8401;

    // 0x142871dbd: mov r14, r8
    r14 = v9959;

    // 0x142871dc0: mov r9, r8
    r9 = v9959;

    // 0x142871dcd: mov r8, rcx
    r8 = v9949;

    // 0x142871dec: mov r11, r9
    r11 = v9981;

    // 0x142871e39: mov rsi, rax
    rsi = v10157;

    // 0x142871e43: mov rcx, rsi
    rcx = v10175;

    // 0x142871e4a: mov r9, rsi
    r9 = v10175;

    // 0x142871e61: mov r11, rax
    r11 = v10157;

    // 0x142871e6b: mov rcx, r11
    rcx = v10222;

    // 0x142871e72: mov rsi, r11
    rsi = v10222;

    // 0x142871e79: shr rsi, cl
    rsi = v10237;

    // 0x142871e87: mov rcx, r9
    rcx = v10251;

    // 0x142871e94: sub rcx, rdi
    rcx = t223;

    // 0x142871ea1: add r14, rcx
    r14 = t224;

    // 0x142871eae: mov r10, rax
    r10 = v10157;

    // 0x142871eb8: mov rcx, r10
    rcx = v10315;

    // 0x142871ebf: mov r11, r10
    r11 = v10315;

    // 0x142871ef6: mov r11, rax
    r11 = v10157;

    // 0x142871f00: mov rcx, r11
    rcx = v10402;

    // 0x142871f07: mov rbx, r11
    rbx = v10402;

    // 0x142871f4f: mov rcx, rax
    rcx = v10503;

    // 0x142871f56: mov r10, rax
    r10 = v10503;

    // 0x142871f8d: mov r9, rax
    r9 = v10584;

    // 0x142871f9e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8420;

    // 0x142871fa2: mov r8, rbx
    r8 = v10606;

    // 0x142871fa5: xor r8, rsi
    r8 = t225;

    // 0x142871fa8: imul r8, rsi
    r8 = t226;

    // 0x142871fac: mov rcx, r8
    rcx = v10617;

    // 0x142871faf: shr rcx, 0x3c
    rcx = t227;

    // 0x142871fb3: mov rax, r8
    rax = v10617;

    // 0x142871fb6: shr rax, 0x20
    rax = t228;

    // 0x142871fba: shr rax, cl
    rax = t229;

    // 0x142871fc1: add r14, rdi
    r14 = v9953;

    // 0x142871fc4: xor rax, r8
    rax = t230;

    // 0x142871fc7: imul rax, rsi
    rax = t231;

    // 0x142871fd5: mov rdi, rbx
    rdi = v10606;

    // 0x142871fd8: xor rdi, rsi
    rdi = t232;

    // 0x142871fdb: imul rdi, rsi
    rdi = t233;

    // 0x142871fdf: mov rcx, rdi
    rcx = v10680;

    // 0x142871fe2: shr rcx, 0x3c
    rcx = t234;

    // 0x142871fe6: mov r10, rdi
    r10 = v10680;

    // 0x142871fe9: shr r10, 0x20
    r10 = t235;

    // 0x142871fed: shr r10, cl
    r10 = t236;

    // 0x142871ff0: xor r10, rdi
    r10 = t237;

    // 0x142871ff3: imul r10, rsi
    r10 = t238;

    // 0x142871ffe: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9180;

    // 0x142872012: sub r8, r14
    r8 = t239;

    // 0x142872015: imul r8, rcx
    r8 = v10755;

    // 0x142872019: xor r10, rax
    r10 = t240;

    // 0x142872028: xor rsi, r10
    rsi = t241;

    // 0x14287202b: setne cl
    rcx = t242;

    // 0x14287203f: mov r10, rbx
    r10 = v10606;

    // 0x142872042: xor r10, rdi
    r10 = t243;

    // 0x142872045: imul r10, rdi
    r10 = t244;

    // 0x142872049: mov rcx, r10
    rcx = v10814;

    // 0x14287204c: shr rcx, 0x3c
    rcx = t245;

    // 0x142872050: mov r11, r10
    r11 = v10814;

    // 0x142872053: shr r11, 0x20
    r11 = t246;

    // 0x142872057: shr r11, cl
    r11 = t247;

    // 0x14287205a: xor r11, r10
    r11 = t248;

    // 0x14287205d: imul r11, rdi
    r11 = t249;

    // 0x142872061: xor r11, rax
    r11 = t250;

    // 0x142872070: xor rdi, r11
    rdi = t251;

    // 0x142872073: setne cl
    rcx = t252;

    // 0x142872087: mov r11, rbx
    r11 = v10606;

    // 0x14287208a: xor r11, r10
    r11 = t253;

    // 0x14287208d: imul r11, r10
    r11 = t254;

    // 0x142872091: mov rcx, r11
    rcx = v10901;

    // 0x142872094: shr rcx, 0x3c
    rcx = t255;

    // 0x142872098: mov r15, r11
    r15 = v10901;

    // 0x14287209b: shr r15, 0x20
    r15 = t256;

    // 0x14287209f: shr r15, cl
    r15 = t257;

    // 0x1428720a2: xor r15, r11
    r15 = t258;

    // 0x1428720a5: imul r15, r10
    r15 = t259;

    // 0x1428720a9: xor r15, rax
    r15 = t260;

    // 0x1428720b9: xor rcx, r15
    rcx = t261;

    // 0x1428720bc: setne r9b
    r9 = t262;

    // 0x1428720c7: or rdi, rsi
    rdi = t263;

    // 0x1428720cc: or rdi, rcx
    rdi = t264;

    // 0x1428720cf: sete sil
    rsi = t265;

    // 0x1428720d3: mov r9, rsi
    r9 = v10998;

    // 0x1428720e0: mov rdi, rbx
    rdi = v10606;

    // 0x1428720e3: xor rdi, rsi
    rdi = t266;

    // 0x1428720e6: imul rdi, rsi
    rdi = t267;

    // 0x1428720ea: mov rcx, rdi
    rcx = v11013;

    // 0x1428720ed: shr rcx, 0x3c
    rcx = t268;

    // 0x1428720f1: mov r10, rdi
    r10 = v11013;

    // 0x1428720f4: shr r10, 0x20
    r10 = t269;

    // 0x1428720f8: shr r10, cl
    r10 = t270;

    // 0x1428720fb: and r9d, edx
    r9 = t271;

    // 0x142872102: xor r10, rdi
    r10 = t272;

    // 0x142872105: imul r10, rsi
    r10 = t273;

    // 0x142872109: xor r10, rax
    r10 = t274;

    // 0x142872113: mov rax, r10
    rax = v11072;

    // 0x142872116: sub rax, r14
    rax = t275;

    // 0x142872119: sub rax, r8
    rax = t276;

    // 0x142872126: add rdi, rax
    rdi = t277;

    // 0x142872129: imul rdi, r9
    rdi = t278;

    // 0x14287212d: mov r11, qword ptr [rbp - 0x18]
    r11 = v9113;

    // 0x142872137: lea rax, [r8 + rdi]
    rax = t279;

    // 0x14287213f: add rax, r14
    rax = t280;

    // 0x14287214c: sub rsi, rax
    rsi = t281;

    // 0x142872156: imul rsi, rcx
    rsi = v11156;

    // 0x14287215a: add rax, rsi
    rax = t282;

    // 0x142872167: mov r15, rbx
    r15 = v10606;

    // 0x14287216a: xor r15, r10
    r15 = t283;

    // 0x14287216d: imul r15, r10
    r15 = t284;

    // 0x142872171: mov rcx, r15
    rcx = v11200;

    // 0x142872174: shr rcx, 0x3c
    rcx = t285;

    // 0x142872178: mov r12, r15
    r12 = v11200;

    // 0x14287217b: shr r12, 0x20
    r12 = t286;

    // 0x14287217f: shr r12, cl
    r12 = t287;

    // 0x14287218c: sub rdx, rax
    rdx = t288;

    // 0x14287218f: xor r12, r15
    r12 = t289;

    // 0x142872192: imul r12, r10
    r12 = t290;

    // 0x1428721a0: mov r15, rbx
    r15 = v10606;

    // 0x1428721a3: xor r15, r10
    r15 = t291;

    // 0x1428721a6: imul r15, r10
    r15 = t292;

    // 0x1428721aa: mov rcx, r15
    rcx = v11261;

    // 0x1428721ad: shr rcx, 0x3c
    rcx = t293;

    // 0x1428721b1: mov rax, r15
    rax = v11261;

    // 0x1428721b4: shr rax, 0x20
    rax = t294;

    // 0x1428721b8: shr rax, cl
    rax = t295;

    // 0x1428721bb: xor rax, r15
    rax = t296;

    // 0x1428721be: imul rax, r10
    rax = t297;

    // 0x1428721c2: xor r12, rax
    r12 = t298;

    // 0x1428721cf: mov r15, rbx
    r15 = v10606;

    // 0x1428721d2: xor r15, r10
    r15 = t299;

    // 0x1428721d5: imul r15, r10
    r15 = t300;

    // 0x1428721d9: mov rcx, r15
    rcx = v11319;

    // 0x1428721dc: shr rcx, 0x3c
    rcx = t301;

    // 0x1428721e0: mov r13, r15
    r13 = v11319;

    // 0x1428721e3: shr r13, 0x20
    r13 = t302;

    // 0x1428721e7: shr r13, cl
    r13 = t303;

    // 0x1428721f4: xor rcx, r12
    rcx = t304;

    // 0x1428721f7: xor r13, r15
    r13 = t305;

    // 0x1428721fa: imul r13, r10
    r13 = t306;

    // 0x1428721fe: xor r13, rax
    r13 = t307;

    // 0x14287220b: xor r10, r13
    r10 = t308;

    // 0x14287220e: or r10, rcx
    r10 = t309;

    // 0x14287221b: mov r12, rbx
    r12 = v10606;

    // 0x14287221e: xor r12, r15
    r12 = t310;

    // 0x142872221: imul r12, r15
    r12 = t311;

    // 0x142872225: mov rcx, r12
    rcx = v11402;

    // 0x142872228: shr rcx, 0x3c
    rcx = t312;

    // 0x14287222c: mov r13, r12
    r13 = v11402;

    // 0x14287222f: shr r13, 0x20
    r13 = t313;

    // 0x142872233: shr r13, cl
    r13 = t314;

    // 0x142872236: xor r13, r12
    r13 = t315;

    // 0x142872239: imul r13, r15
    r13 = t316;

    // 0x14287223d: xor r13, rax
    r13 = t317;

    // 0x14287224a: xor rcx, r13
    rcx = t318;

    // 0x14287224d: mov r9, qword ptr [rbp - 0x50]
    r9 = v9103;

    // 0x14287225f: mov r13, r9
    r13 = v11469;

    // 0x142872262: or rcx, r10
    rcx = t319;

    // 0x14287226a: sete cl
    rcx = t320;

    // 0x14287226d: and ecx, r11d
    rcx = t321;

    // 0x142872270: mov r11, rcx
    r11 = v11489;

    // 0x14287227d: mov r9, rbx
    r9 = v10606;

    // 0x142872280: xor r9, r10
    r9 = t322;

    // 0x142872283: imul r9, r10
    r9 = t323;

    // 0x142872287: mov rcx, r9
    rcx = v11509;

    // 0x14287228a: shr rcx, 0x3c
    rcx = t324;

    // 0x14287228e: mov r15, r9
    r15 = v11509;

    // 0x142872291: shr r15, 0x20
    r15 = t325;

    // 0x142872295: shr r15, cl
    r15 = t326;

    // 0x142872298: xor r15, r9
    r15 = t327;

    // 0x14287229b: imul r15, r10
    r15 = t328;

    // 0x14287229f: xor r15, rax
    r15 = t329;

    // 0x1428722a2: sub r15, r14
    r15 = t330;

    // 0x1428722a5: sub r15, r8
    r15 = t331;

    // 0x1428722a8: sub r15, rdi
    r15 = t332;

    // 0x1428722ab: sub r15, rsi
    r15 = t333;

    // 0x1428722ae: sub r15, rdx
    r15 = v11580;

    // 0x1428722bb: add rax, r15
    rax = t334;

    // 0x1428722be: add r14, qword ptr [rbp - 0x90]
    r14 = t335;

    // 0x1428722c5: add r14, qword ptr [rbp - 0x38]
    r14 = t336;

    // 0x1428722c9: add r14, rsi
    r14 = t337;

    // 0x1428722cc: add r14, rdx
    r14 = v11622;

    // 0x1428722d9: add rcx, r14
    rcx = t338;

    // 0x1428722dc: imul rax, r11
    rax = t339;

    // 0x1428722e0: add rcx, rax
    rcx = t340;

    // 0x1428722f1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9465;

    // 0x142872302: mov r8, rax
    r8 = v11682;

    // 0x142872305: mov rbx, rax
    rbx = v11682;

    // 0x14287230b: mov r14, qword ptr [rbp - 0x78]
    r14 = v10584;

    // 0x14287230f: or r14, qword ptr [rbp - 0x10]
    r14 = v9912;

    // 0x142872313: mov r9, qword ptr [rbp - 0x118]
    r9 = v8250;

    // 0x14287231a: lea r12, [r8 + r9]
    r12 = t341;

    // 0x14287231e: imul r12, r14
    r12 = t342;

    // 0x142872322: mov r10, qword ptr [rbp - 0x20]
    r10 = v11043;

    // 0x142872326: mov rax, r10
    rax = v11713;

    // 0x142872329: or rax, qword ptr [rbp - 0x70]
    rax = t343;

    // 0x14287232d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8433;

    // 0x142872331: add rdi, r8
    rdi = t344;

    // 0x142872338: sub rdi, r12
    rdi = t345;

    // 0x14287233b: imul rdi, rax
    rdi = t346;

    // 0x14287234c: mov r15, rax
    r15 = v11759;

    // 0x142872365: mov rax, qword ptr [rbp - 0x48]
    rax = v9288;

    // 0x14287236c: mov rcx, rdx
    rcx = v11780;

    // 0x14287236f: sub rcx, r12
    rcx = t347;

    // 0x142872372: add rcx, rax
    rcx = v11827;

    // 0x14287237f: imul rax, r9
    rax = t348;

    // 0x142872383: sub rcx, rdi
    rcx = t349;

    // 0x142872386: add rax, r8
    rax = t350;

    // 0x142872389: sub rax, r12
    rax = t351;

    // 0x14287238c: sub rax, rdi
    rax = t352;

    // 0x14287238f: add r12, r15
    r12 = t353;

    // 0x142872392: add r12, rdi
    r12 = t354;

    // 0x142872395: add rcx, rbx
    rcx = t355;

    // 0x142872398: mov rdx, rcx
    rdx = v11897;

    // 0x14287239b: mov r9, qword ptr [rbp - 0x28]
    r9 = v11164;

    // 0x14287239f: imul rdx, r9
    rdx = v11905;

    // 0x1428723a3: sub rax, rdx
    rax = t356;

    // 0x1428723a6: sub rcx, rdx
    rcx = t357;

    // 0x1428723a9: add r12, rdx
    r12 = t358;

    // 0x1428723b0: sub rcx, rax
    rcx = v11921;

    // 0x1428723b3: add r12, rax
    r12 = v11929;

    // 0x1428723b6: imul rcx, r11
    rcx = t359;

    // 0x1428723ba: add r12, rcx
    r12 = t360;

    // 0x1428723bd: mov rcx, r10
    rcx = v11713;

    // 0x1428723c0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v8263;

    // 0x1428723c7: imul rcx, rdx
    rcx = t361;

    // 0x1428723d5: imul rax, rcx
    rax = t362;

    // 0x1428723d9: add rax, rdx
    rax = t363;

    // 0x1428723dc: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8401;

    // 0x1428723e0: sub rdi, rdx
    rdi = t364;

    // 0x1428723ed: imul rdx, rcx
    rdx = t365;

    // 0x1428723f1: add rdi, rdx
    rdi = t366;

    // 0x1428723f4: mov rcx, rdi
    rcx = v12007;

    // 0x1428723f7: imul rcx, r9
    rcx = v12015;

    // 0x1428723fb: add rax, rcx
    rax = t367;

    // 0x1428723fe: sub rdx, rcx
    rdx = t368;

    // 0x142872401: sub rdi, rcx
    rdi = t369;

    // 0x14287240f: add rax, rdx
    rax = v12021;

    // 0x142872412: sub rdi, rdx
    rdi = v12037;

    // 0x142872419: imul rdi, r11
    rdi = t370;

    // 0x14287241d: add rdi, rax
    rdi = t371;

    // 0x142872420: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8433;

    // 0x142872424: imul r10, rdx
    r10 = t372;

    // 0x142872432: imul rcx, r10
    rcx = t373;

    // 0x142872436: add rcx, rdx
    rcx = t374;

    // 0x142872439: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8539;

    // 0x142872440: sub rsi, rdx
    rsi = t375;

    // 0x14287244d: imul r8, r10
    r8 = t376;

    // 0x142872451: add r8, rsi
    r8 = t377;

    // 0x142872454: or r13, r11
    r13 = v11496;

    // 0x14287245b: mov r11, r13
    r11 = v12143;

    // 0x14287245e: or r11, r9
    r11 = t378;

    // 0x142872461: imul r8, r11
    r8 = t379;

    // 0x142872465: add r8, rcx
    r8 = t380;

    // 0x142872468: mov r9, qword ptr [rbp - 0x48]
    r9 = v9288;

    // 0x142872476: mov r15, r9
    r15 = v12182;

    // 0x1428724a1: mov rax, qword ptr [rbp - 0xe0]
    rax = v9405;

    // 0x1428724a8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9757;

    // 0x1428724af: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9776;

    // 0x1428724dd: or r9, rsi
    r9 = v12321;

    // 0x14287250c: mov r15, qword ptr [rbp - 0x128]
    r15 = v6249;

    // 0x142872513: mov rax, qword ptr [rbp - 0x40]
    rax = v11652;

    // 0x142872522: seta al
    rax = t381;

    // 0x14287252c: or al, dl
    rax = t381;

    // 0x142872546: mov rdx, qword ptr [rbp - 0x148]
    rdx = v8448;

    // 0x14287254d: sub rcx, rdx
    rcx = t382;

    // 0x142872550: add rcx, rax
    rcx = v12500;

    // 0x142872553: mov rax, qword ptr [rbp - 0x50]
    rax = v9103;

    // 0x14287255f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11164;

    // 0x142872565: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11496;

    // 0x142872569: or eax, esi
    rax = t383;

    // 0x14287256b: imul rax, rcx
    rax = t384;

    // 0x14287256f: add rax, rdx
    rax = t385;

    // 0x142872583: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8461;

    // 0x14287258e: mov r8, qword ptr [rbp - 0x38]
    r8 = v11688;

    // 0x142872592: add rcx, r8
    rcx = v12579;

    // 0x142872595: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10735;

    // 0x142872599: or r14, rsi
    r14 = t386;

    // 0x14287259c: mov rdx, r14
    rdx = v12591;

    // 0x14287259f: imul rdx, rcx
    rdx = t387;

    // 0x1428725a3: add rax, r8
    rax = v12579;

    // 0x1428725a6: sub rax, rdx
    rax = t388;

    // 0x1428725a9: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11043;

    // 0x1428725ad: imul rax, rbx
    rax = t389;

    // 0x1428725b1: sub rcx, rdx
    rcx = t390;

    // 0x1428725b4: sub rcx, rax
    rcx = t391;

    // 0x1428725b7: add rdx, qword ptr [rbp - 0x60]
    rdx = t392;

    // 0x1428725bb: add rdx, rax
    rdx = t393;

    // 0x1428725be: imul rcx, r11
    rcx = t394;

    // 0x1428725c2: add rdx, rcx
    rdx = t395;

    // 0x1428725cc: mov rax, qword ptr [rbp - 0x158]
    rax = v8474;

    // 0x1428725d3: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9275;

    // 0x1428725da: sub rcx, rax
    rcx = t396;

    // 0x1428725dd: imul rcx, r11
    rcx = t397;

    // 0x1428725e1: add rcx, rax
    rcx = t398;

    // 0x1428725eb: mov rax, qword ptr [rbp - 0xb8]
    rax = v10877;

    // 0x1428725f2: or rax, qword ptr [rbp - 0xc0]
    rax = t399;

    // 0x1428725f9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10964;

    // 0x142872600: or rcx, rax
    rcx = t400;

    // 0x142872603: or rcx, qword ptr [rbp - 0x120]
    rcx = v12727;

    // 0x14287260a: or rcx, rdi
    rcx = t401;

    // 0x14287260d: mov r8, rdi
    r8 = v12529;

    // 0x142872610: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12143;

    // 0x142872614: or rcx, rdx
    rcx = t402;

    // 0x142872621: imul rax, rcx
    rax = t403;

    // 0x14287262f: add rcx, rax
    rcx = t404;

    // 0x14287264b: mov r9, qword ptr [rbp - 0x10]
    r9 = v9912;

    // 0x14287264f: imul rdi, r9
    rdi = t405;

    // 0x14287265d: add rax, rdi
    rax = t406;

    // 0x142872660: mov r11, qword ptr [rbp - 0x78]
    r11 = v10584;

    // 0x14287266c: sub rdi, rax
    rdi = v12794;

    // 0x142872679: add rax, rdi
    rax = t407;

    // 0x14287267c: mov rcx, rsi
    rcx = v12589;

    // 0x14287267f: imul rax, rsi
    rax = v12835;

    // 0x142872687: mov rax, r8
    rax = v12748;

    // 0x14287268a: or rcx, r8
    rcx = v12843;

    // 0x14287268d: or rcx, rbx
    rcx = t408;

    // 0x142872690: or rcx, rdx
    rcx = t409;

    // 0x142872693: mov rdx, qword ptr [rbp - 0x170]
    rdx = v8500;

    // 0x14287269a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8401;

    // 0x14287269e: sub rdx, rsi
    rdx = t410;

    // 0x1428726a1: mov r8, qword ptr [rbp - 0xf8]
    r8 = v10378;

    // 0x1428726a8: or r8, rcx
    r8 = t411;

    // 0x1428726ab: or rcx, r9
    rcx = t412;

    // 0x1428726ae: or rcx, r11
    rcx = v12904;

    // 0x1428726b1: imul rcx, rdx
    rcx = t413;

    // 0x1428726b5: add rcx, rsi
    rcx = t414;

    // 0x1428726b8: mov r12, r15
    r12 = v12415;

    // 0x1428726c2: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10465;

    // 0x1428726d0: or r8, rcx
    r8 = t415;

    // 0x1428726dd: imul rcx, r8
    rcx = t416;

    // 0x1428726eb: add rdx, rcx
    rdx = t417;

    // 0x1428726ee: imul rdx, qword ptr [rbp - 0x88]
    rdx = t418;

    // 0x142872707: mov rdx, qword ptr [rbp - 0x178]
    rdx = v8526;

    // 0x14287270e: imul rcx, rdx
    rcx = t419;

    // 0x142872712: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11688;

    // 0x142872716: add rdx, rsi
    rdx = t420;

    // 0x142872719: add rcx, rsi
    rcx = t421;

    // 0x14287271c: imul r14, rdx
    r14 = t422;

    // 0x142872720: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11780;

    // 0x142872727: sub rsi, r14
    rsi = t423;

    // 0x14287272a: add rsi, qword ptr [rbp - 0x138]
    rsi = v13022;

    // 0x142872731: sub rcx, r14
    rcx = t424;

    // 0x142872734: imul rcx, rbx
    rcx = t425;

    // 0x142872738: sub rsi, rcx
    rsi = t426;

    // 0x142872745: add rsi, r8
    rsi = t427;

    // 0x142872748: sub rdx, r14
    rdx = t428;

    // 0x14287274b: add r14, qword ptr [rbp - 0x60]
    r14 = t429;

    // 0x14287274f: sub rdx, rcx
    rdx = t430;

    // 0x142872752: add r14, rcx
    r14 = t431;

    // 0x142872755: mov rcx, rsi
    rcx = v13060;

    // 0x142872758: imul rcx, rax
    rcx = v13100;

    // 0x14287275c: sub rdx, rcx
    rdx = t432;

    // 0x14287275f: sub rsi, rcx
    rsi = t433;

    // 0x142872762: add r14, rcx
    r14 = t434;

    // 0x142872765: mov r13, qword ptr [rbp - 0xa0]
    r13 = v11475;

    // 0x142872770: sub rsi, rdx
    rsi = v13114;

    // 0x142872773: add r14, rdx
    r14 = v13122;

    // 0x142872776: imul rsi, qword ptr [rbp - 0x18]
    rsi = t435;

    // 0x14287277b: add r14, rsi
    r14 = t436;

    // 0x142872793: mov r15, qword ptr [rbp - 0x168]
    r15 = v8877;

    // 0x14287279a: mov rdx, r15
    rdx = v13184;

    // 0x1428727a0: mov rbx, qword ptr [rbp - 0x90]
    rbx = v8237;

    // 0x1428727b8: add r8, qword ptr [rbp - 0x140]
    r8 = t437;

    // 0x1428727bf: imul r8, qword ptr [rbp - 0x10]
    r8 = t438;

    // 0x1428727c4: sub rdx, r8
    rdx = t439;

    // 0x1428727d1: add r9, rdx
    r9 = t440;

    // 0x1428727d8: sub rdx, r9
    rdx = v13222;

    // 0x1428727e5: add r10, rdx
    r10 = t441;

    // 0x1428727e8: mov rax, qword ptr [rbp - 0x20]
    rax = v11043;

    // 0x1428727ec: imul r10, rax
    r10 = t442;

    // 0x1428727f0: sub rsi, r8
    rsi = t443;

    // 0x1428727f3: sub rsi, r9
    rsi = v13268;

    // 0x1428727f6: sub rsi, r10
    rsi = t444;

    // 0x142872803: add rdx, rsi
    rdx = t445;

    // 0x142872806: mov r14, qword ptr [rbp - 0x80]
    r14 = v8446;

    // 0x14287280d: add rcx, r8
    rcx = t446;

    // 0x142872810: add rcx, r9
    rcx = v13312;

    // 0x142872813: add rcx, r10
    rcx = t447;

    // 0x142872820: add rsi, rcx
    rsi = t448;

    // 0x142872827: add rsi, rdx
    rsi = v13338;

    // 0x142872832: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10268;

    // 0x14287284d: mov rsi, r15
    rsi = v13184;

    // 0x142872850: sub rsi, rcx
    rsi = v13393;

    // 0x142872863: add rcx, rbx
    rcx = v13196;

    // 0x142872876: mov r9, rax
    r9 = v13262;

    // 0x142872879: imul rdx, rax
    rdx = t449;

    // 0x14287287d: add rsi, rdx
    rsi = t450;

    // 0x1428728a7: add rcx, qword ptr [rbp - 0xd8]
    rcx = t451;

    // 0x1428728c0: imul rcx, qword ptr [rbp - 0x10]
    rcx = t452;

    // 0x1428728c5: mov rax, qword ptr [rbp - 0x48]
    rax = v12845;

    // 0x1428728c9: sub rdi, rax
    rdi = t453;

    // 0x1428728d6: add rdx, rdi
    rdx = t454;

    // 0x1428728d9: imul rdx, r9
    rdx = t455;

    // 0x1428728dd: sub rdi, rdx
    rdi = t456;

    // 0x1428728ea: add rsi, rdi
    rsi = t457;

    // 0x1428728ed: imul rsi, qword ptr [rbp - 0x28]
    rsi = v13554;

    // 0x1428728f2: sub rdi, rsi
    rdi = t458;

    // 0x1428728ff: add r8, rdi
    r8 = t459;

    // 0x142872906: sub rdi, r8
    rdi = v13566;

    // 0x142872913: add r9, rdi
    r9 = t460;

    // 0x142872916: imul r9, qword ptr [rbp - 0x18]
    r9 = t461;

    // 0x14287291b: add rcx, r14
    rcx = t462;

    // 0x14287291e: add rcx, qword ptr [rbp - 0x50]
    rcx = v13610;

    // 0x142872922: add rcx, rax
    rcx = t463;

    // 0x142872925: add rcx, rdx
    rcx = t464;

    // 0x142872928: add rcx, rsi
    rcx = t465;

    // 0x14287292b: add rcx, r8
    rcx = v13642;

    // 0x14287292e: add rcx, r9
    rcx = t466;

    // 0x14287293b: add rax, rcx
    rax = t467;

    // 0x14287293e: add rax, qword ptr [rbp - 0x40]
    rax = t468;

    // 0x142872949: pop rbp
    rbp = v8210;

    // 0x140397fc0: mov rsp, r12
    rsp = v12930;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11961;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12091;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6519;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12174;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12552;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12662;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12697;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12775;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7008;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7092;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12922;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12975;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13156;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13716;

    // 0x14014ff7b: mov rax, rcx
    rax = v13710;

    // 0x14014ff88: mov r10, rsi
    r10 = v13844;

    // 0x14014ff8b: imul r10, r8
    r10 = t469;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13852;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t470;

    // 0x14014ff96: mov rcx, r10
    rcx = v13852;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t471;

    // 0x14014ff9d: shr rbx, cl
    rbx = t472;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13766;

    // 0x14014ffa3: xor rbx, r10
    rbx = t473;

    // 0x14014ffa6: imul rbx, r8
    rbx = t474;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t475;

    // 0x14014ffad: shl rax, 0x30
    rax = t476;

    // 0x14014ffb1: or rax, r9
    rax = t477;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t478;

    // 0x14014ffc9: neg rcx
    rcx = t479;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t480;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t481;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t482;

    // 0x14014fff8: imul rdx, rbx
    rdx = t483;

    // 0x140150003: sub r9, rdx
    r9 = t484;

    // 0x140150006: mov rdx, rax
    rdx = v13908;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t485;
    *(uint8_t*)0x7fff001fee4e = t486;
    *(uint8_t*)0x7fff001fee4d = t487;
    *(uint8_t*)0x7fff001fee4c = t488;
    *(uint8_t*)0x7fff001fee4b = t489;
    *(uint8_t*)0x7fff001fee4a = t490;
    *(uint8_t*)0x7fff001fee49 = t491;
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
    *(uint8_t*)0x7fff001fee77 = t492;
    *(uint8_t*)0x7fff001fee76 = t493;
    *(uint8_t*)0x7fff001fee75 = t494;
    *(uint8_t*)0x7fff001fee74 = t495;
    *(uint8_t*)0x7fff001fee73 = t496;
    *(uint8_t*)0x7fff001fee72 = t497;
    *(uint8_t*)0x7fff001fee71 = t498;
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
    *(uint8_t*)0x7fff001fee97 = t499;
    *(uint8_t*)0x7fff001fee96 = t500;
    *(uint8_t*)0x7fff001fee95 = t501;
    *(uint8_t*)0x7fff001fee94 = t502;
    *(uint8_t*)0x7fff001fee93 = t503;
    *(uint8_t*)0x7fff001fee92 = t504;
    *(uint8_t*)0x7fff001fee91 = t505;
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
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee26 = t514;
    *(uint8_t*)0x7fff001fee25 = t515;
    *(uint8_t*)0x7fff001fee24 = t516;
    *(uint8_t*)0x7fff001fee23 = t517;
    *(uint8_t*)0x7fff001fee22 = t518;
    *(uint8_t*)0x7fff001fee21 = t519;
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
    *(uint8_t*)0x7fff001fef2f = t520;
    *(uint8_t*)0x7fff001fef2e = t521;
    *(uint8_t*)0x7fff001fef2d = t522;
    *(uint8_t*)0x7fff001fef2c = t523;
    *(uint8_t*)0x7fff001fef2b = t524;
    *(uint8_t*)0x7fff001fef2a = t525;
    *(uint8_t*)0x7fff001fef29 = t526;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t527;
    *(uint8_t*)0x7fff001fef3e = t528;
    *(uint8_t*)0x7fff001fef3d = t529;
    *(uint8_t*)0x7fff001fef3c = t530;
    *(uint8_t*)0x7fff001fef3b = t531;
    *(uint8_t*)0x7fff001fef3a = t532;
    *(uint8_t*)0x7fff001fef39 = t533;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t534;
    *(uint8_t*)0x7fff001fef46 = t535;
    *(uint8_t*)0x7fff001fef45 = t536;
    *(uint8_t*)0x7fff001fef44 = t537;
    *(uint8_t*)0x7fff001fef43 = t538;
    *(uint8_t*)0x7fff001fef42 = t539;
    *(uint8_t*)0x7fff001fef41 = t540;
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
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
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
    *(uint8_t*)0x7fff001fef97 = t548;
    *(uint8_t*)0x7fff001fef96 = t549;
    *(uint8_t*)0x7fff001fef95 = t550;
    *(uint8_t*)0x7fff001fef94 = t551;
    *(uint8_t*)0x7fff001fef93 = t552;
    *(uint8_t*)0x7fff001fef92 = t553;
    *(uint8_t*)0x7fff001fef91 = t554;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t555;
    *(uint8_t*)0x7fff001fef9e = t556;
    *(uint8_t*)0x7fff001fef9d = t557;
    *(uint8_t*)0x7fff001fef9c = t558;
    *(uint8_t*)0x7fff001fef9b = t559;
    *(uint8_t*)0x7fff001fef9a = t560;
    *(uint8_t*)0x7fff001fef99 = t561;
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
    *(uint8_t*)0x7fff001fefb7 = t562;
    *(uint8_t*)0x7fff001fefb6 = t563;
    *(uint8_t*)0x7fff001fefb5 = t564;
    *(uint8_t*)0x7fff001fefb4 = t565;
    *(uint8_t*)0x7fff001fefb3 = t566;
    *(uint8_t*)0x7fff001fefb2 = t567;
    *(uint8_t*)0x7fff001fefb1 = t568;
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

    // 0x1404876cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142bb1a15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142bb1a23: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142bb1a35: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142bb1a47: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142bb1a5c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1415e121f: push rbp
    *(uint8_t*)0x7fff001fee37 = t541;
    *(uint8_t*)0x7fff001fee36 = t542;
    *(uint8_t*)0x7fff001fee35 = t543;
    *(uint8_t*)0x7fff001fee34 = t544;
    *(uint8_t*)0x7fff001fee33 = t545;
    *(uint8_t*)0x7fff001fee32 = t546;
    *(uint8_t*)0x7fff001fee31 = t547;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415e12d6: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2993;

    // 0x1415e12ea: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2917;

    // 0x1415e1322: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3091;

    // 0x1415e136c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415e1373: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3195;

    // 0x1415e1385: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3212;

    // 0x1415e139b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfee2465112bdade3;

    // 0x1415e139e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1415e13af: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfee2465112bdade4;

    // 0x1415e140c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t569;
    *(uint8_t*)0x7fff001fed8e = t570;
    *(uint8_t*)0x7fff001fed8d = t571;
    *(uint8_t*)0x7fff001fed8c = t572;
    *(uint8_t*)0x7fff001fed8b = t573;
    *(uint8_t*)0x7fff001fed8a = t574;
    *(uint8_t*)0x7fff001fed89 = t575;
    *(uint64_t*)0x7fff001fed88 = v3353;

    // 0x1415e1421: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t576;
    *(uint8_t*)0x7fff001fed86 = t577;
    *(uint8_t*)0x7fff001fed85 = t578;
    *(uint8_t*)0x7fff001fed84 = t579;
    *(uint8_t*)0x7fff001fed83 = t580;
    *(uint8_t*)0x7fff001fed82 = t581;
    *(uint8_t*)0x7fff001fed81 = t582;
    *(uint64_t*)0x7fff001fed80 = v3368;

    // 0x1415e142b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t583;
    *(uint8_t*)0x7fff001fee1e = t584;
    *(uint8_t*)0x7fff001fee1d = t585;
    *(uint8_t*)0x7fff001fee1c = t586;
    *(uint8_t*)0x7fff001fee1b = t587;
    *(uint8_t*)0x7fff001fee1a = t588;
    *(uint8_t*)0x7fff001fee19 = t589;
    *(uint64_t*)0x7fff001fee18 = v3383;

    // 0x1415e1432: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v3402;

    // 0x1415e144f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t597;
    *(uint8_t*)0x7fff001fece6 = t598;
    *(uint8_t*)0x7fff001fece5 = t599;
    *(uint8_t*)0x7fff001fece4 = t600;
    *(uint8_t*)0x7fff001fece3 = t601;
    *(uint8_t*)0x7fff001fece2 = t602;
    *(uint8_t*)0x7fff001fece1 = t603;
    *(uint64_t*)0x7fff001fece0 = v3426;

    // 0x1415e145d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xc5;
    *(uint8_t*)0x7fff001fed9e = 0x27;
    *(uint8_t*)0x7fff001fed9d = 0x91;
    *(uint8_t*)0x7fff001fed9c = 0xb;
    *(uint8_t*)0x7fff001fed9b = 0x1;
    *(uint8_t*)0x7fff001fed9a = 0x9c;
    *(uint8_t*)0x7fff001fed99 = 0x90;
    *(uint64_t*)0x7fff001fed98 = v3453;

    // 0x1415e1469: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t604;
    *(uint8_t*)0x7fff001fed5e = t605;
    *(uint8_t*)0x7fff001fed5d = t606;
    *(uint8_t*)0x7fff001fed5c = t607;
    *(uint8_t*)0x7fff001fed5b = t608;
    *(uint8_t*)0x7fff001fed5a = t609;
    *(uint8_t*)0x7fff001fed59 = t610;
    *(uint64_t*)0x7fff001fed58 = v3466;

    // 0x1415e1475: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t611;
    *(uint8_t*)0x7fff001fed56 = t612;
    *(uint8_t*)0x7fff001fed55 = t613;
    *(uint8_t*)0x7fff001fed54 = t614;
    *(uint8_t*)0x7fff001fed53 = t615;
    *(uint8_t*)0x7fff001fed52 = t616;
    *(uint8_t*)0x7fff001fed51 = t617;
    *(uint64_t*)0x7fff001fed50 = v3479;

    // 0x1415e1481: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3492;

    // 0x1415e1492: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t618;
    *(uint8_t*)0x7fff001fed36 = t619;
    *(uint8_t*)0x7fff001fed35 = t620;
    *(uint8_t*)0x7fff001fed34 = t621;
    *(uint8_t*)0x7fff001fed33 = t622;
    *(uint8_t*)0x7fff001fed32 = t623;
    *(uint8_t*)0x7fff001fed31 = t624;
    *(uint64_t*)0x7fff001fed30 = v3507;

    // 0x1415e14a1: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3520;

    // 0x1415e14b0: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t625;
    *(uint8_t*)0x7fff001fed06 = t626;
    *(uint8_t*)0x7fff001fed05 = t627;
    *(uint8_t*)0x7fff001fed04 = t628;
    *(uint8_t*)0x7fff001fed03 = t629;
    *(uint8_t*)0x7fff001fed02 = t630;
    *(uint8_t*)0x7fff001fed01 = t631;
    *(uint64_t*)0x7fff001fed00 = v3533;

    // 0x1415e14bf: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3546;

    // 0x1415e14ce: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t632;
    *(uint8_t*)0x7fff001fecee = t633;
    *(uint8_t*)0x7fff001feced = t634;
    *(uint8_t*)0x7fff001fecec = t635;
    *(uint8_t*)0x7fff001feceb = t636;
    *(uint8_t*)0x7fff001fecea = t637;
    *(uint8_t*)0x7fff001fece9 = t638;
    *(uint64_t*)0x7fff001fece8 = v3559;

    // 0x1415e14dd: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t639;
    *(uint8_t*)0x7fff001fecde = t640;
    *(uint8_t*)0x7fff001fecdd = t641;
    *(uint8_t*)0x7fff001fecdc = t642;
    *(uint8_t*)0x7fff001fecdb = t643;
    *(uint8_t*)0x7fff001fecda = t644;
    *(uint8_t*)0x7fff001fecd9 = t645;
    *(uint64_t*)0x7fff001fecd8 = v3572;

    // 0x1415e14ec: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t646;
    *(uint8_t*)0x7fff001fecd6 = t647;
    *(uint8_t*)0x7fff001fecd5 = t648;
    *(uint8_t*)0x7fff001fecd4 = t649;
    *(uint8_t*)0x7fff001fecd3 = t650;
    *(uint8_t*)0x7fff001fecd2 = t651;
    *(uint8_t*)0x7fff001fecd1 = t652;
    *(uint64_t*)0x7fff001fecd0 = v3585;

    // 0x1415e14fb: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3598;

    // 0x1415e150a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3611;

    // 0x1415e1519: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x3fdfb115;

    // 0x1415e1526: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001feccf = t639;
    *(uint8_t*)0x7fff001fecce = t640;
    *(uint8_t*)0x7fff001feccd = t641;
    *(uint8_t*)0x7fff001feccc = t642;
    *(uint8_t*)0x7fff001feccb = t643;
    *(uint8_t*)0x7fff001fecca = t644;
    *(uint8_t*)0x7fff001fecc9 = t645;
    *(uint64_t*)0x7fff001fecc8 = v3572;

    // 0x1415e1537: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x1415e155d: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x1415e1567: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3267;

    // 0x1415e1591: cmp r8, rcx
    *(bytes<0>*)<sym> = v3767;

    // 0x1415e15e0: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t653;
    *(uint8_t*)0x7fff001fedfe = t654;
    *(uint8_t*)0x7fff001fedfd = t655;
    *(uint8_t*)0x7fff001fedfc = t656;
    *(uint8_t*)0x7fff001fedfb = t657;
    *(uint8_t*)0x7fff001fedfa = t658;
    *(uint8_t*)0x7fff001fedf9 = t659;
    *(uint64_t*)0x7fff001fedf8 = v3505;

    // 0x1415e1603: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t660;
    *(uint8_t*)0x7fff001fecfe = t661;
    *(uint8_t*)0x7fff001fecfd = t662;
    *(uint8_t*)0x7fff001fecfc = t663;
    *(uint8_t*)0x7fff001fecfb = t664;
    *(uint8_t*)0x7fff001fecfa = t665;
    *(uint8_t*)0x7fff001fecf9 = t666;
    *(uint64_t*)0x7fff001fecf8 = v3932;

    // 0x1415e1618: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1415e161f: mov r12d, esi
    *(bytes<0>*)<sym> = t667;

    // 0x1415e1622: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t668;
    *(uint8_t*)0x7fff001fed1e = t669;
    *(uint8_t*)0x7fff001fed1d = t670;
    *(uint8_t*)0x7fff001fed1c = t671;
    *(uint8_t*)0x7fff001fed1b = t672;
    *(uint8_t*)0x7fff001fed1a = t673;
    *(uint8_t*)0x7fff001fed19 = t674;
    *(uint64_t*)0x7fff001fed18 = v3966;

    // 0x1415e1629: and r12d, 0x7fd3ed
    *(bytes<0>*)<sym> = t675;

    // 0x1415e163a: cmp r15, r8
    *(bytes<0>*)<sym> = t676;

    // 0x1415e163d: mov r8d, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x1415e1640: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t678;
    *(uint8_t*)0x7fff001fed2e = t679;
    *(uint8_t*)0x7fff001fed2d = t680;
    *(uint8_t*)0x7fff001fed2c = t681;
    *(uint8_t*)0x7fff001fed2b = t682;
    *(uint8_t*)0x7fff001fed2a = t683;
    *(uint8_t*)0x7fff001fed29 = t684;
    *(uint64_t*)0x7fff001fed28 = v3959;

    // 0x1415e1647: adc r8d, 0
    *(bytes<0>*)<sym> = t685;

    // 0x1415e164e: cmp r15, r10
    *(bytes<0>*)<sym> = t686;

    // 0x1415e1651: sbb r8d, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x1415e165e: mov qword ptr [r15 + rdx], rdi
    *(uint64_t*)0x7fff001fecc8 = v3804;

    // 0x1415e1662: add r8d, 0x3fe9f6
    *(bytes<0>*)<sym> = t688;

    // 0x1415e16e9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4243;

    // 0x1415e1721: mov eax, esi
    *(bytes<0>*)<sym> = t667;

    // 0x1415e1723: and eax, 0x3f132d
    *(bytes<0>*)<sym> = t689;

    // 0x1415e1732: cmp r10, r9
    *(bytes<0>*)<sym> = t690;

    // 0x1415e1735: mov r9d, r14d
    *(bytes<0>*)<sym> = t677;

    // 0x1415e1738: adc r9d, 0
    *(bytes<0>*)<sym> = t691;

    // 0x1415e173f: cmp r10, rdx
    *(bytes<0>*)<sym> = t692;

    // 0x1415e1742: sbb r9d, eax
    *(bytes<0>*)<sym> = t693;

    // 0x1415e174f: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001feccf = t694;
    *(uint8_t*)0x7fff001fecce = t695;
    *(uint8_t*)0x7fff001feccd = t696;
    *(uint8_t*)0x7fff001feccc = t697;
    *(uint8_t*)0x7fff001feccb = t698;
    *(uint8_t*)0x7fff001fecca = t699;
    *(uint8_t*)0x7fff001fecc9 = t700;
    *(uint64_t*)0x7fff001fecc8 = v4092;

    // 0x1415e1753: add r9d, 0x1f8996
    *(bytes<0>*)<sym> = t701;

    // 0x1415e1794: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v4454;

    // 0x1415e1870: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4698;

    // 0x1415e1888: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v4730;

    // 0x1415e18d4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4824;

    // 0x1415e190c: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4888;

    // 0x1415e191a: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v4917;

    // 0x1415e194d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4993;

    // 0x1415e1954: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5011;

    // 0x1415e197a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe7be0e162d5de48f;

    // 0x1415e197d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1415e198d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe7be0e162d5de490;

    // 0x1415e1996: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1415e19d0: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001feccf = t702;
    *(uint8_t*)0x7fff001fecce = t703;
    *(uint8_t*)0x7fff001feccd = t704;
    *(uint8_t*)0x7fff001feccc = t705;
    *(uint8_t*)0x7fff001feccb = t706;
    *(uint8_t*)0x7fff001fecca = t707;
    *(uint8_t*)0x7fff001fecc9 = t708;
    *(uint64_t*)0x7fff001fecc8 = v5128;

    // 0x1415e1a9b: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v5038;

    // 0x1415e1ab6: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5400;

    // 0x1415e1ac6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5431;

    // 0x1415e1afd: mov qword ptr [rcx + r10], r9
    *(uint8_t*)0x7fff001feccf = t709;
    *(uint8_t*)0x7fff001fecce = t710;
    *(uint8_t*)0x7fff001feccd = t711;
    *(uint8_t*)0x7fff001feccc = t712;
    *(uint8_t*)0x7fff001feccb = t713;
    *(uint8_t*)0x7fff001fecca = t714;
    *(uint8_t*)0x7fff001fecc9 = t715;
    *(uint64_t*)0x7fff001fecc8 = v4396;

    // 0x1415e1b0b: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5510;

    // 0x1415e1b5b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t716;
    *(uint8_t*)0x7fff001fee1e = t717;
    *(uint8_t*)0x7fff001fee1d = t718;
    *(uint8_t*)0x7fff001fee1c = t719;
    *(uint8_t*)0x7fff001fee1b = t720;
    *(uint8_t*)0x7fff001fee1a = t721;
    *(uint8_t*)0x7fff001fee19 = t722;
    *(uint64_t*)0x7fff001fee18 = v5598;

    // 0x1415e1b5f: xor r8d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x1415e1b62: mov r14d, eax
    *(bytes<0>*)<sym> = t724;

    // 0x1415e1c5e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5909;

    // 0x1415e1c79: movzx eax, cl
    *(bytes<0>*)<sym> = t725;
    *(bytes<0>*)<sym> = t726;

    // 0x1415e1cbc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5985;

    // 0x1415e1cc6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6072;

    // 0x1415e1d82: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v6080;

    // 0x1415e1d86: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t727;
    *(uint8_t*)0x7fff001fee4e = t728;
    *(uint8_t*)0x7fff001fee4d = t729;
    *(uint8_t*)0x7fff001fee4c = t730;
    *(uint8_t*)0x7fff001fee4b = t731;
    *(uint8_t*)0x7fff001fee4a = t732;
    *(uint8_t*)0x7fff001fee49 = t733;
    *(uint64_t*)0x7fff001fee48 = v6202;

    // 0x1415e1dc7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6330;

    // 0x1415e1e08: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t734;
    *(uint8_t*)0x7fff001fee76 = t735;
    *(uint8_t*)0x7fff001fee75 = t736;
    *(uint8_t*)0x7fff001fee74 = t737;
    *(uint8_t*)0x7fff001fee73 = t738;
    *(uint8_t*)0x7fff001fee72 = t739;
    *(uint8_t*)0x7fff001fee71 = t740;
    *(uint64_t*)0x7fff001fee70 = v6420;

    // 0x1415e1e68: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t741;
    *(uint8_t*)0x7fff001fee96 = t742;
    *(uint8_t*)0x7fff001fee95 = t743;
    *(uint8_t*)0x7fff001fee94 = t744;
    *(uint8_t*)0x7fff001fee93 = t745;
    *(uint8_t*)0x7fff001fee92 = t746;
    *(uint8_t*)0x7fff001fee91 = t747;
    *(uint64_t*)0x7fff001fee90 = v6519;

    // 0x1415e1edd: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t748;
    *(uint8_t*)0x7fff001feece = t749;
    *(uint8_t*)0x7fff001feecd = t750;
    *(uint8_t*)0x7fff001feecc = t751;
    *(uint8_t*)0x7fff001feecb = t752;
    *(uint8_t*)0x7fff001feeca = t753;
    *(uint8_t*)0x7fff001feec9 = t754;
    *(uint64_t*)0x7fff001feec8 = v6628;

    // 0x1415e1f8f: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v6841;

    // 0x1415e1fa8: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t755;
    *(uint8_t*)0x7fff001fef3e = t756;
    *(uint8_t*)0x7fff001fef3d = t757;
    *(uint8_t*)0x7fff001fef3c = t758;
    *(uint8_t*)0x7fff001fef3b = t759;
    *(uint8_t*)0x7fff001fef3a = t760;
    *(uint8_t*)0x7fff001fef39 = t761;
    *(uint64_t*)0x7fff001fef38 = v6874;

    // 0x1415e1ff8: mov qword ptr [r12 + 0x108], rsi
    *(uint64_t*)0x7fff001fef48 = v6946;

    // 0x1415e2039: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t762;
    *(uint8_t*)0x7fff001fef66 = t763;
    *(uint8_t*)0x7fff001fef65 = t764;
    *(uint8_t*)0x7fff001fef64 = t765;
    *(uint8_t*)0x7fff001fef63 = t766;
    *(uint8_t*)0x7fff001fef62 = t767;
    *(uint8_t*)0x7fff001fef61 = t768;
    *(uint64_t*)0x7fff001fef60 = v7008;

    // 0x1415e208b: mov qword ptr [r12 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = t769;
    *(uint8_t*)0x7fff001fef6e = t770;
    *(uint8_t*)0x7fff001fef6d = t771;
    *(uint8_t*)0x7fff001fef6c = t772;
    *(uint8_t*)0x7fff001fef6b = t773;
    *(uint8_t*)0x7fff001fef6a = t774;
    *(uint8_t*)0x7fff001fef69 = t775;
    *(uint64_t*)0x7fff001fef68 = v7092;

    // 0x1415e20ce: mov esi, ecx
    *(bytes<0>*)<sym> = t776;

    // 0x1415e20d0: and esi, 0x1de925
    *(bytes<0>*)<sym> = t777;

    // 0x1415e20d6: cmp r11, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t778;

    // 0x1415e20e4: mov ebx, r14d
    *(bytes<0>*)<sym> = t779;

    // 0x1415e20e7: adc ebx, 0
    *(bytes<0>*)<sym> = t780;

    // 0x1415e20ed: cmp r11, r10
    *(bytes<0>*)<sym> = t781;

    // 0x1415e20f0: sbb ebx, esi
    *(bytes<0>*)<sym> = t782;

    // 0x1415e20f2: add ebx, 0xff8ef492
    *(bytes<0>*)<sym> = t783;

    // 0x1415e2129: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t784;
    *(uint8_t*)0x7fff001fef96 = t785;
    *(uint8_t*)0x7fff001fef95 = t786;
    *(uint8_t*)0x7fff001fef94 = t787;
    *(uint8_t*)0x7fff001fef93 = t788;
    *(uint8_t*)0x7fff001fef92 = t789;
    *(uint8_t*)0x7fff001fef91 = t790;
    *(uint64_t*)0x7fff001fef90 = v7265;

    // 0x1415e2153: and ecx, 0x7f146a
    *(bytes<0>*)<sym> = t791;

    // 0x1415e2162: cmp r8, rsi
    *(bytes<0>*)<sym> = t792;

    // 0x1415e2168: or ebx, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x1415e216a: cmp rdi, 0x76fe23d3
    *(bytes<0>*)<sym> = t794;

    // 0x1415e2174: adc edi, 0
    *(bytes<0>*)<sym> = t795;

    // 0x1415e2177: sub edi, ebx
    *(bytes<0>*)<sym> = t796;

    // 0x1415e2179: add edi, 0xffbf8a35
    *(bytes<0>*)<sym> = t797;

    // 0x1415e21e9: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t798;
    *(uint8_t*)0x7fff001fef9e = t799;
    *(uint8_t*)0x7fff001fef9d = t800;
    *(uint8_t*)0x7fff001fef9c = t801;
    *(uint8_t*)0x7fff001fef9b = t802;
    *(uint8_t*)0x7fff001fef9a = t803;
    *(uint8_t*)0x7fff001fef99 = t804;
    *(uint64_t*)0x7fff001fef98 = v7529;

    // 0x1415e22a3: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t805;
    *(uint8_t*)0x7fff001fefb6 = t806;
    *(uint8_t*)0x7fff001fefb5 = t807;
    *(uint8_t*)0x7fff001fefb4 = t808;
    *(uint8_t*)0x7fff001fefb3 = t809;
    *(uint8_t*)0x7fff001fefb2 = t810;
    *(uint8_t*)0x7fff001fefb1 = t811;
    *(uint64_t*)0x7fff001fefb0 = v7738;

    // 0x1415e237e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7983;

    // 0x1415e2393: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8004;

    // 0x1428717c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t812;
    *(uint8_t*)0x7fff001fee36 = t813;
    *(uint8_t*)0x7fff001fee35 = t814;
    *(uint8_t*)0x7fff001fee34 = t815;
    *(uint8_t*)0x7fff001fee33 = t816;
    *(uint8_t*)0x7fff001fee32 = t817;
    *(uint8_t*)0x7fff001fee31 = t818;
    *(uint64_t*)0x7fff001fee30 = v8210;

    // 0x1428717d1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x47;
    *(uint8_t*)0x7fff001feda6 = 0xd3;
    *(uint8_t*)0x7fff001feda5 = 0xa6;
    *(uint8_t*)0x7fff001feda4 = 0x67;
    *(uint8_t*)0x7fff001feda3 = 0xc7;
    *(uint8_t*)0x7fff001feda2 = 0x1b;
    *(uint8_t*)0x7fff001feda1 = 0xa2;
    *(uint64_t*)0x7fff001feda0 = v8237;

    // 0x1428717dd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t819;
    *(uint8_t*)0x7fff001fed1e = t820;
    *(uint8_t*)0x7fff001fed1d = t821;
    *(uint8_t*)0x7fff001fed1c = t822;
    *(uint8_t*)0x7fff001fed1b = t823;
    *(uint8_t*)0x7fff001fed1a = t824;
    *(uint8_t*)0x7fff001fed19 = t825;
    *(uint64_t*)0x7fff001fed18 = v8250;

    // 0x1428717e9: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t826;
    *(uint8_t*)0x7fff001fed06 = t827;
    *(uint8_t*)0x7fff001fed05 = t828;
    *(uint8_t*)0x7fff001fed04 = t829;
    *(uint8_t*)0x7fff001fed03 = t830;
    *(uint8_t*)0x7fff001fed02 = t831;
    *(uint8_t*)0x7fff001fed01 = t832;
    *(uint64_t*)0x7fff001fed00 = v8263;

    // 0x1428717f8: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8276;

    // 0x14287180e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x656a428120018273;

    // 0x142871811: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142871821: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x656a428120018274;

    // 0x142871844: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8337;

    // 0x142871877: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v8401;

    // 0x142871887: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t833;
    *(uint8_t*)0x7fff001fedf6 = t834;
    *(uint8_t*)0x7fff001fedf5 = t835;
    *(uint8_t*)0x7fff001fedf4 = t836;
    *(uint8_t*)0x7fff001fedf3 = t837;
    *(uint8_t*)0x7fff001fedf2 = t838;
    *(uint8_t*)0x7fff001fedf1 = t839;
    *(uint64_t*)0x7fff001fedf0 = v8420;

    // 0x142871893: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t840;
    *(uint8_t*)0x7fff001fee06 = t841;
    *(uint8_t*)0x7fff001fee05 = t842;
    *(uint8_t*)0x7fff001fee04 = t843;
    *(uint8_t*)0x7fff001fee03 = t844;
    *(uint8_t*)0x7fff001fee02 = t845;
    *(uint8_t*)0x7fff001fee01 = t846;
    *(uint64_t*)0x7fff001fee00 = v8433;

    // 0x1428718a7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t847;
    *(uint8_t*)0x7fff001fecee = t848;
    *(uint8_t*)0x7fff001feced = t849;
    *(uint8_t*)0x7fff001fecec = t850;
    *(uint8_t*)0x7fff001feceb = t851;
    *(uint8_t*)0x7fff001fecea = t852;
    *(uint8_t*)0x7fff001fece9 = t853;
    *(uint64_t*)0x7fff001fece8 = v8448;

    // 0x1428718b6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8461;

    // 0x1428718c5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t854;
    *(uint8_t*)0x7fff001fecde = t855;
    *(uint8_t*)0x7fff001fecdd = t856;
    *(uint8_t*)0x7fff001fecdc = t857;
    *(uint8_t*)0x7fff001fecdb = t858;
    *(uint8_t*)0x7fff001fecda = t859;
    *(uint8_t*)0x7fff001fecd9 = t860;
    *(uint64_t*)0x7fff001fecd8 = v8474;

    // 0x1428718d4: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8487;

    // 0x1428718e3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t861;
    *(uint8_t*)0x7fff001fecc6 = t862;
    *(uint8_t*)0x7fff001fecc5 = t863;
    *(uint8_t*)0x7fff001fecc4 = t864;
    *(uint8_t*)0x7fff001fecc3 = t865;
    *(uint8_t*)0x7fff001fecc2 = t866;
    *(uint8_t*)0x7fff001fecc1 = t867;
    *(uint64_t*)0x7fff001fecc0 = v8500;

    // 0x1428718f2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t868;
    *(uint8_t*)0x7fff001fedae = t869;
    *(uint8_t*)0x7fff001fedad = t870;
    *(uint8_t*)0x7fff001fedac = t871;
    *(uint8_t*)0x7fff001fedab = t872;
    *(uint8_t*)0x7fff001fedaa = t873;
    *(uint8_t*)0x7fff001feda9 = t874;
    *(uint64_t*)0x7fff001feda8 = v8513;

    // 0x142871901: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t875;
    *(uint8_t*)0x7fff001fecbe = t876;
    *(uint8_t*)0x7fff001fecbd = t877;
    *(uint8_t*)0x7fff001fecbc = t878;
    *(uint8_t*)0x7fff001fecbb = t879;
    *(uint8_t*)0x7fff001fecba = t880;
    *(uint8_t*)0x7fff001fecb9 = t881;
    *(uint64_t*)0x7fff001fecb8 = v8526;

    // 0x1428719ac: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v6249;

    // 0x142871a24: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v8446;

    // 0x142871a38: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xfe;
    *(uint8_t*)0x7fff001feccb = 0xbf;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xc2;
    *(uint64_t*)0x7fff001fecc8 = v8877;

    // 0x142871a5a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8539;

    // 0x142871a6c: cmp r15d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142871a77: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142871af7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x78e3141151df4405;

    // 0x142871afd: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9148;

    // 0x142871b10: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x78e3141151df4406;

    // 0x142871b40: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9180;

    // 0x142871b54: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v9103;

    // 0x142871b63: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9275;

    // 0x142871b6e: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9288;

    // 0x142871bda: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x75;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0x2a;
    *(uint8_t*)0x7fff001fed54 = 0x58;
    *(uint8_t*)0x7fff001fed53 = 0xe2;
    *(uint8_t*)0x7fff001fed52 = 0x74;
    *(uint8_t*)0x7fff001fed51 = 0xc2;
    *(uint64_t*)0x7fff001fed50 = v9405;

    // 0x142871c15: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9315;

    // 0x142871d00: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v9113;

    // 0x142871d08: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x8a;
    *(uint8_t*)0x7fff001fed66 = 0xc0;
    *(uint8_t*)0x7fff001fed65 = 0x55;
    *(uint8_t*)0x7fff001fed64 = 0xa6;
    *(uint8_t*)0x7fff001fed63 = 0x1d;
    *(uint8_t*)0x7fff001fed62 = 0xab;
    *(uint8_t*)0x7fff001fed61 = 0x2d;
    *(uint64_t*)0x7fff001fed60 = v9757;

    // 0x142871d16: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v9776;

    // 0x142871d20: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t882;
    *(uint8_t*)0x7fff001fecf6 = t883;
    *(uint8_t*)0x7fff001fecf5 = t884;
    *(uint8_t*)0x7fff001fecf4 = t885;
    *(uint8_t*)0x7fff001fecf3 = t886;
    *(uint8_t*)0x7fff001fecf2 = t887;
    *(uint8_t*)0x7fff001fecf1 = t888;
    *(uint64_t*)0x7fff001fecf0 = v9795;

    // 0x142871d75: cmp r11, rcx
    *(bytes<0>*)<sym> = t889;

    // 0x142871d80: and eax, ebx
    *(bytes<0>*)<sym> = t890;

    // 0x142871d82: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t891;
    *(uint8_t*)0x7fff001fee26 = t892;
    *(uint8_t*)0x7fff001fee25 = t893;
    *(uint8_t*)0x7fff001fee24 = t894;
    *(uint8_t*)0x7fff001fee23 = t895;
    *(uint8_t*)0x7fff001fee22 = t896;
    *(uint8_t*)0x7fff001fee21 = t897;
    *(uint64_t*)0x7fff001fee20 = v9912;

    // 0x142871dd6: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xfe143000;

    // 0x142871dfd: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfd8c3da4;

    // 0x142871e07: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x273c25c;

    // 0x142871e8d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x9f;
    *(uint8_t*)0x7fff001fed2e = 0xb3;
    *(uint8_t*)0x7fff001fed2d = 0xc9;
    *(uint8_t*)0x7fff001fed2c = 0xeb;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x8b;
    *(uint8_t*)0x7fff001fed29 = 0x1;
    *(uint64_t*)0x7fff001fed28 = v10268;

    // 0x142871ee5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10378;

    // 0x142871f2f: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10465;

    // 0x142871f76: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfb6244f08c44fe3b;

    // 0x142871f7c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10567;

    // 0x142871f90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10584;

    // 0x142871ff7: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0xb1;
    *(uint8_t*)0x7fff001fedce = 0xad;
    *(uint8_t*)0x7fff001fedcd = 0x4b;
    *(uint8_t*)0x7fff001fedcc = 0x9c;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0xa6;
    *(uint8_t*)0x7fff001fedc9 = 0x60;
    *(uint64_t*)0x7fff001fedc8 = v9465;

    // 0x142872004: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10735;

    // 0x14287202e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10790;

    // 0x142872076: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10877;

    // 0x1428720c0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10964;

    // 0x1428720fb: and r9d, edx
    *(bytes<0>*)<sym> = t898;

    // 0x1428720fe: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t899;
    *(uint8_t*)0x7fff001fee16 = t900;
    *(uint8_t*)0x7fff001fee15 = t901;
    *(uint8_t*)0x7fff001fee14 = t902;
    *(uint8_t*)0x7fff001fee13 = t903;
    *(uint8_t*)0x7fff001fee12 = t904;
    *(uint8_t*)0x7fff001fee11 = t905;
    *(uint64_t*)0x7fff001fee10 = v11043;

    // 0x14287210c: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t906;
    *(uint8_t*)0x7fff001fed5e = t907;
    *(uint8_t*)0x7fff001fed5d = t908;
    *(uint8_t*)0x7fff001fed5c = t909;
    *(uint8_t*)0x7fff001fed5b = t910;
    *(uint8_t*)0x7fff001fed5a = t911;
    *(uint8_t*)0x7fff001fed59 = t912;
    *(uint64_t*)0x7fff001fed58 = v11072;

    // 0x14287213b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t913;
    *(uint8_t*)0x7fff001fedfe = t914;
    *(uint8_t*)0x7fff001fedfd = t915;
    *(uint8_t*)0x7fff001fedfc = t916;
    *(uint8_t*)0x7fff001fedfb = t917;
    *(uint8_t*)0x7fff001fedfa = t918;
    *(uint8_t*)0x7fff001fedf9 = t919;
    *(uint64_t*)0x7fff001fedf8 = v11133;

    // 0x142872152: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11164;

    // 0x14287226d: and ecx, r11d
    *(bytes<0>*)<sym> = t920;

    // 0x1428722e3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t921;
    *(uint8_t*)0x7fff001fedf6 = t922;
    *(uint8_t*)0x7fff001fedf5 = t923;
    *(uint8_t*)0x7fff001fedf4 = t924;
    *(uint8_t*)0x7fff001fedf3 = t925;
    *(uint8_t*)0x7fff001fedf2 = t926;
    *(uint8_t*)0x7fff001fedf1 = t927;
    *(uint64_t*)0x7fff001fedf0 = v11652;

    // 0x142872334: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x91;
    *(uint8_t*)0x7fff001fedfe = 0x73;
    *(uint8_t*)0x7fff001fedfd = 0x57;
    *(uint8_t*)0x7fff001fedfc = 0x97;
    *(uint8_t*)0x7fff001fedfb = 0x51;
    *(uint8_t*)0x7fff001fedfa = 0x86;
    *(uint8_t*)0x7fff001fedf9 = 0x9e;
    *(uint64_t*)0x7fff001fedf8 = v11688;

    // 0x14287234f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x6e;
    *(uint8_t*)0x7fff001fedd6 = 0x8c;
    *(uint8_t*)0x7fff001fedd5 = 0xa8;
    *(uint8_t*)0x7fff001fedd4 = 0x68;
    *(uint8_t*)0x7fff001fedd3 = 0xae;
    *(uint8_t*)0x7fff001fedd2 = 0x79;
    *(uint8_t*)0x7fff001fedd1 = 0x61;
    *(uint64_t*)0x7fff001fedd0 = v11759;

    // 0x142872356: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xf6;
    *(uint8_t*)0x7fff001fed8e = 0x5;
    *(uint8_t*)0x7fff001fed8d = 0x2b;
    *(uint8_t*)0x7fff001fed8c = 0xb7;
    *(uint8_t*)0x7fff001fed8b = 0x41;
    *(uint8_t*)0x7fff001fed8a = 0x3;
    *(uint8_t*)0x7fff001fed89 = 0x6b;
    *(uint64_t*)0x7fff001fed88 = v11780;

    // 0x142872408: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11475;

    // 0x142872415: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t928;
    *(uint8_t*)0x7fff001fee1e = t929;
    *(uint8_t*)0x7fff001fee1d = t930;
    *(uint8_t*)0x7fff001fee1c = t931;
    *(uint8_t*)0x7fff001fee1b = t932;
    *(uint8_t*)0x7fff001fee1a = t933;
    *(uint8_t*)0x7fff001fee19 = t934;
    *(uint64_t*)0x7fff001fee18 = v11496;

    // 0x142872457: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t935;
    *(uint8_t*)0x7fff001fee06 = t936;
    *(uint8_t*)0x7fff001fee05 = t937;
    *(uint8_t*)0x7fff001fee04 = t938;
    *(uint8_t*)0x7fff001fee03 = t932;
    *(uint8_t*)0x7fff001fee02 = t933;
    *(uint8_t*)0x7fff001fee01 = t934;
    *(uint64_t*)0x7fff001fee00 = v12143;

    // 0x142872490: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287249c: cmp esi, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1428724b6: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12264;

    // 0x1428724e0: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428724ee: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428724fe: test r13d, 0xff00001
    *(bytes<0>*)<sym> = 0xff00001;

    // 0x14287250a: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x142872517: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = t939;
    *(uint8_t*)0x7fff001fee46 = t940;
    *(uint8_t*)0x7fff001fee45 = t941;
    *(uint8_t*)0x7fff001fee44 = t942;
    *(uint8_t*)0x7fff001fee43 = t943;
    *(uint8_t*)0x7fff001fee42 = t944;
    *(uint8_t*)0x7fff001fee41 = t945;
    *(uint64_t*)0x7fff001fee40 = v12417;

    // 0x14287251a: mov qword ptr [r15 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t946;
    *(uint8_t*)0x7fff001fee4e = t947;
    *(uint8_t*)0x7fff001fee4d = t948;
    *(uint8_t*)0x7fff001fee4c = t949;
    *(uint8_t*)0x7fff001fee4b = t950;
    *(uint8_t*)0x7fff001fee4a = t951;
    *(uint8_t*)0x7fff001fee49 = t952;
    *(uint64_t*)0x7fff001fee48 = v11961;

    // 0x14287251e: mov qword ptr [r15 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t953;
    *(uint8_t*)0x7fff001fee76 = t954;
    *(uint8_t*)0x7fff001fee75 = t955;
    *(uint8_t*)0x7fff001fee74 = t956;
    *(uint8_t*)0x7fff001fee73 = t957;
    *(uint8_t*)0x7fff001fee72 = t958;
    *(uint8_t*)0x7fff001fee71 = t959;
    *(uint64_t*)0x7fff001fee70 = v12091;

    // 0x142872525: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t960;
    *(uint8_t*)0x7fff001feece = t961;
    *(uint8_t*)0x7fff001feecd = t962;
    *(uint8_t*)0x7fff001feecc = t963;
    *(uint8_t*)0x7fff001feecb = t964;
    *(uint8_t*)0x7fff001feeca = t965;
    *(uint8_t*)0x7fff001feec9 = t966;
    *(uint64_t*)0x7fff001feec8 = v12174;

    // 0x142872569: or eax, esi
    *(bytes<0>*)<sym> = t967;

    // 0x142872572: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t968;
    *(uint8_t*)0x7fff001fef2e = t969;
    *(uint8_t*)0x7fff001fef2d = t970;
    *(uint8_t*)0x7fff001fef2c = t971;
    *(uint8_t*)0x7fff001fef2b = t972;
    *(uint8_t*)0x7fff001fef2a = t973;
    *(uint8_t*)0x7fff001fef29 = t974;
    *(uint64_t*)0x7fff001fef28 = v12552;

    // 0x1428725c5: mov qword ptr [r15 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t975;
    *(uint8_t*)0x7fff001fef36 = t976;
    *(uint8_t*)0x7fff001fef35 = t977;
    *(uint8_t*)0x7fff001fef34 = t978;
    *(uint8_t*)0x7fff001fef33 = t979;
    *(uint8_t*)0x7fff001fef32 = t980;
    *(uint8_t*)0x7fff001fef31 = t981;
    *(uint64_t*)0x7fff001fef30 = v12662;

    // 0x1428725e4: mov qword ptr [r15 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t982;
    *(uint8_t*)0x7fff001fef3e = t983;
    *(uint8_t*)0x7fff001fef3d = t984;
    *(uint8_t*)0x7fff001fef3c = t985;
    *(uint8_t*)0x7fff001fef3b = t986;
    *(uint8_t*)0x7fff001fef3a = t987;
    *(uint8_t*)0x7fff001fef39 = t988;
    *(uint64_t*)0x7fff001fef38 = v12697;

    // 0x14287263a: mov qword ptr [r15 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12775;

    // 0x142872668: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12810;

    // 0x142872683: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t989;
    *(uint8_t*)0x7fff001fedee = t990;
    *(uint8_t*)0x7fff001feded = t991;
    *(uint8_t*)0x7fff001fedec = t992;
    *(uint8_t*)0x7fff001fedeb = t993;
    *(uint8_t*)0x7fff001fedea = t994;
    *(uint8_t*)0x7fff001fede9 = t995;
    *(uint64_t*)0x7fff001fede8 = v12845;

    // 0x1428726bb: mov qword ptr [r15 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t996;
    *(uint8_t*)0x7fff001fef96 = t997;
    *(uint8_t*)0x7fff001fef95 = t998;
    *(uint8_t*)0x7fff001fef94 = t999;
    *(uint8_t*)0x7fff001fef93 = t1000;
    *(uint8_t*)0x7fff001fef92 = t1001;
    *(uint8_t*)0x7fff001fef91 = t1002;
    *(uint64_t*)0x7fff001fef90 = v12922;

    // 0x1428726f6: mov qword ptr [r15 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1003;
    *(uint8_t*)0x7fff001fef9e = t1004;
    *(uint8_t*)0x7fff001fef9d = t1005;
    *(uint8_t*)0x7fff001fef9c = t1006;
    *(uint8_t*)0x7fff001fef9b = t1007;
    *(uint8_t*)0x7fff001fef9a = t1008;
    *(uint8_t*)0x7fff001fef99 = t1009;
    *(uint64_t*)0x7fff001fef98 = v12975;

    // 0x14287277e: mov qword ptr [r15 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t1010;
    *(uint8_t*)0x7fff001fefb6 = t1011;
    *(uint8_t*)0x7fff001fefb5 = t1012;
    *(uint8_t*)0x7fff001fefb4 = t1013;
    *(uint8_t*)0x7fff001fefb3 = t1014;
    *(uint8_t*)0x7fff001fefb2 = t1015;
    *(uint8_t*)0x7fff001fefb1 = t1016;
    *(uint64_t*)0x7fff001fefb0 = v13156;

    // 0x14287282a: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t1017;
    *(uint8_t*)0x7fff001fefde = t1018;
    *(uint8_t*)0x7fff001fefdd = t1019;
    *(uint8_t*)0x7fff001fefdc = t1020;
    *(uint8_t*)0x7fff001fefdb = t1021;
    *(uint8_t*)0x7fff001fefda = t1022;
    *(uint8_t*)0x7fff001fefd9 = t1023;
    *(uint64_t*)0x7fff001fefd8 = v13350;

    // 0x142872880: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1024;
    *(uint8_t*)0x7fff001fefe6 = t1025;
    *(uint8_t*)0x7fff001fefe5 = t1026;
    *(uint8_t*)0x7fff001fefe4 = t1027;
    *(uint8_t*)0x7fff001fefe3 = t1028;
    *(uint8_t*)0x7fff001fefe2 = t1029;
    *(uint8_t*)0x7fff001fefe1 = t1030;
    *(uint64_t*)0x7fff001fefe0 = v13453;

    // 0x142872892: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v13472;

    // 0x1428728ae: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1031;
    *(uint8_t*)0x7fff001feff6 = t1032;
    *(uint8_t*)0x7fff001feff5 = t1033;
    *(uint8_t*)0x7fff001feff4 = t1034;
    *(uint8_t*)0x7fff001feff3 = t1035;
    *(uint8_t*)0x7fff001feff2 = t1036;
    *(uint8_t*)0x7fff001feff1 = t1037;
    *(uint64_t*)0x7fff001feff0 = v13495;

    // 0x140397fc3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x7f;
    *(uint64_t*)0x7fff001fee38 = 0x140397fc8;

    // 0x140397fd0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x7f;
    *(uint64_t*)0x7fff001feff8 = 0x140397fd4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1038;
    *(uint8_t*)0x7fff001feff6 = t1039;
    *(uint8_t*)0x7fff001feff5 = t1040;
    *(uint8_t*)0x7fff001feff4 = t1041;
    *(uint8_t*)0x7fff001feff3 = t1042;
    *(uint8_t*)0x7fff001feff2 = t1043;
    *(uint8_t*)0x7fff001feff1 = t1044;
    *(uint64_t*)0x7fff001feff0 = v13722;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1045;
    *(uint8_t*)0x7fff001fefee = t1046;
    *(uint8_t*)0x7fff001fefed = t1047;
    *(uint8_t*)0x7fff001fefec = t1048;
    *(uint8_t*)0x7fff001fefeb = t1049;
    *(uint8_t*)0x7fff001fefea = t1050;
    *(uint8_t*)0x7fff001fefe9 = t1051;
    *(uint64_t*)0x7fff001fefe8 = v13730;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1052;
    *(uint8_t*)0x7fff001fefe6 = t1053;
    *(uint8_t*)0x7fff001fefe5 = t1054;
    *(uint8_t*)0x7fff001fefe4 = t1055;
    *(uint8_t*)0x7fff001fefe3 = t1056;
    *(uint8_t*)0x7fff001fefe2 = t1057;
    *(uint8_t*)0x7fff001fefe1 = t1058;
    *(uint64_t*)0x7fff001fefe0 = v13762;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1059;
    *(uint8_t*)0x7fff001fefde = t1060;
    *(uint8_t*)0x7fff001fefdd = t1061;
    *(uint8_t*)0x7fff001fefdc = t1062;
    *(uint8_t*)0x7fff001fefdb = t1063;
    *(uint8_t*)0x7fff001fefda = t1064;
    *(uint8_t*)0x7fff001fefd9 = t1065;
    *(uint64_t*)0x7fff001fefd8 = v13760;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;
```
