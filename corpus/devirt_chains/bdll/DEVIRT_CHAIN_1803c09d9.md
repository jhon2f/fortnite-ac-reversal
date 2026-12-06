# Devirtualized pseudocode — chain bdll_1803c09d9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c09d9` |
| seed | `0x32f9d3148476579b` |
| insns_emulated | `4000` |
| expected_insns | `3005` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2bb11267f88dc950` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2708 |
| raw mem_writes | 4580 |
| stmts after lifting | 5610 |
| constant-only writes before fold | 3385 |
| constant-only writes after fold  | 3385 |
| byte-stores coalesced | 291 |
| stmts killed by DCE | 2355 |
| CSE duplicate RHS avoided | 157 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.36 |

## Final register state (meta.final_regs)

```
   rax = 0x2bb11267f88dc272
   rcx = 0x7d31b83fa178550d
   rdx = 0x1fcf80dd6a7fca10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2bb11267f88dc952
```

## CSE common sub-expressions

```
    t1 = (v2851 - v2792)
    t2 = concat(extract<63:8>(v2054), 0x1)
    t3 = (v4375 * v4362)
    t4 = (v4381 >> 0x20)
    t5 = zext<?>(v4405)
    t6 = zext<?>(v4408)
    t7 = zext<?>(v4416)
    t8 = zext<?>(v4419)
    t9 = (v4434 >> 0x31)
   t10 = concat(extract<63:16>(v4436), (extract<15:0>(v4436) + zext<?>(v4445)))
   t11 = zext<?>(v4459)
   t12 = zext<?>(v4467)
   t13 = zext<?>(v4475)
   t14 = (v4483 >> 0x3f)
   t15 = zext<?>(v4492)
   t16 = concat(extract<63:8>(v4493), (extract<7:0>(v4485) ^ extract<7:0>(v4475)))
   t17 = (v4504 ^ v4502)
   t18 = (v4508 * v4502)
   t19 = (v4519 >> 0x3c)
   t20 = (v4528 >> 0x20)
   t21 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t22 = concat(extract<63:8>(v4493), ((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)))
   t23 = concat(extract<63:8>(v4493), (((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475)))
   t24 = (v4537 ^ v4515)
   t25 = (v4558 * v4502)
   t26 = (v4571 ^ v4569)
   t27 = (v4573 * v4569)
   t28 = (v4584 >> 0x3c)
   t29 = (v4593 >> 0x20)
   t30 = (v4595 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t31 = (v4602 ^ v4580)
   t32 = (v4609 * v4569)
   t33 = (v4616 ^ v4565)
   t34 = (v4629 ^ v4627)
   t35 = (v4642 * v4627)
   t36 = (v4653 >> 0x3c)
   t37 = (v4662 >> 0x20)
   t38 = (v4664 >> (zext<64>(extract<7:0>(v4655)) & 0x3f))
   t39 = (v4678 ^ v4620)
   t40 = (v4671 ^ v4649)
   t41 = (v4687 * v4627)
   t42 = (v4694 ^ v4565)
   t43 = (v4705 ^ v4698)
   t44 = (v4707 | v4680)
   t45 = (v4506 ^ v4721)
   t46 = (v4723 * v4721)
   t47 = (v4734 >> 0x3c)
   t48 = (v4743 >> 0x20)
   t49 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t50 = (v4752 ^ v4730)
   t51 = (v4759 * v4721)
   t52 = (v4766 ^ v4565)
   t53 = (v4777 ^ v4770)
   t54 = (v4779 | v4714)
   t55 = concat(extract<63:8>(v4493), ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475))))
   t56 = concat(extract<63:8>(v4714), ((v4791 == 0) ? 0x1 : 0x0))
   t57 = concat(extract<63:8>(v4714), (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475)))))
   t58 = zext<?>(v4804)
   t59 = concat(extract<63:8>(v4805), (extract<7:0>(v4485) ^ (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475))))))
   t60 = concat(extract<63:8>(v4805), ((extract<7:0>(v4485) ^ (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475))))) & extract<7:0>(v4485)))
   t61 = concat(extract<63:8>(v4805), (((extract<7:0>(v4485) ^ (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475))))) & extract<7:0>(v4485)) ^ (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475))))))
   t62 = zext<?>(v4836)
   t63 = zext<?>(v4839)
   t64 = concat(extract<63:8>(v4730), 0x1)
   t65 = zext<?>(v4990)
   t66 = concat(extract<63:8>(v4991), 0x1)
   t67 = (v5551 - v5122)
   t68 = zext<?>(v5582)
   t69 = zext<?>(v5585)
   t70 = zext<?>(v5602)
   t71 = zext<?>(v5605)
   t72 = (v5613 >> 0x19)
   t73 = zext<?>(v5624)
   t74 = zext<?>(v5627)
   t75 = zext<?>(v5652)
   t76 = zext<?>(v5668)
   t77 = (v5669 << 0x19)
   t78 = (v5683 | v5606)
   t79 = zext<?>(v5699)
   t80 = (v5707 >> 0x32)
   t81 = zext<?>(v5735)
   t82 = concat(extract<63:16>(v5736), (extract<15:0>(v5720) + zext<?>(v5729)))
   t83 = zext<?>(v5764)
   t84 = (v5765 << 0x32)
   t85 = (v5697 & v5774)
   t86 = (v5776 | v5767)
   t87 = (v5801 - v5783)
   t88 = zext<?>(v5861)
   t89 = zext<?>(v5864)
   t90 = concat(0x0, ((v5881 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5889)
   t92 = (v5892 << 0x19)
   t93 = (v5894 | v5865)
   t94 = concat(0x0, ((v5920 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5924)
   t96 = zext<?>(v5932)
   t97 = (v5933 << 0x32)
   t98 = (v5901 & v5774)
   t99 = (v5948 | v5941)
  t100 = (v5553 - v5962)
  t101 = zext<?>(v6771)
  t102 = zext<?>(v6776)
  t103 = zext<?>(v6794)
  t104 = zext<?>(v6797)
  t105 = (v6798 << 0x19)
  t106 = (v6808 | v6777)
  t107 = zext<?>(v6822)
  t108 = concat(extract<63:16>(v6838), (extract<15:0>(v6838) + zext<?>(v6832)))
  t109 = zext<?>(v6849)
  t110 = (v6850 << 0x32)
  t111 = (v6815 & v6859)
  t112 = (v6861 | v6852)
  t113 = zext<?>(v6888)
  t114 = zext<?>(v6891)
  t115 = zext<?>(v6901)
  t116 = zext<?>(v6909)
  t117 = zext<?>(v6918)
  t118 = zext<?>(v6926)
  t119 = zext<?>(v6929)
  t120 = zext<?>(v6937)
  t121 = zext<?>(v6945)
  t122 = zext<?>(v6961)
  t123 = zext<?>(v6969)
  t124 = zext<?>(v6981)
  t125 = zext<?>(v6992)
  t126 = (v7043 - v6875)
  t127 = zext<?>(v7092)
  t128 = zext<?>(v7102)
  t129 = zext<?>(v7110)
  t130 = zext<?>(v7122)
  t131 = zext<?>(v7130)
  t132 = zext<?>(v7139)
  t133 = zext<?>(v7148)
  t134 = zext<?>(v7157)
  t135 = zext<?>(v7160)
  t136 = zext<?>(v7173)
  t137 = zext<?>(v7181)
  t138 = zext<?>(v7189)
  t139 = concat(0x0, (((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7246)
  t141 = zext<?>(v7307)
  t142 = zext<?>(v7310)
  t143 = zext<?>(v7313)
  t144 = zext<?>(v7318)
  t145 = zext<?>(v7331)
  t146 = zext<?>(v7339)
  t147 = zext<?>(v7347)
  t148 = (v7279 >> 0x1a)
  t149 = zext<?>(v7364)
  t150 = zext<?>(v7383)
  t151 = concat(0x0, (((~(v7397) & ~(v7401)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v7405)
  t153 = zext<?>(v7416)
  t154 = zext<?>(v7425)
  t155 = zext<?>(v7451)
  t156 = zext<?>(v7462)
  t157 = zext<?>(v7470)
  t158 = zext<?>(v7478)
  t159 = zext<?>(v7488)
  t160 = zext<?>(v7496)
  t161 = zext<?>(v7540)
  t162 = zext<?>(v7547)
  t163 = concat(extract<63:16>(v7532), ((extract<15:0>(v7470) + extract<15:0>(v7244)) + zext<?>(v7557)))
  t164 = concat(0x0, (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7590)
  t166 = zext<?>(v7599)
  t167 = zext<?>(v7607)
  t168 = zext<?>(v7618)
  t169 = zext<?>(v7627)
  t170 = zext<?>(v7638)
  t171 = zext<?>(v7646)
  t172 = zext<?>(v7672)
  t173 = concat(extract<63:8>(v7673), extract<7:0>(v7672))
  t174 = zext<?>(v7697)
  t175 = zext<?>(v7722)
  t176 = zext<?>(v7730)
  t177 = zext<?>(v7738)
  t178 = zext<?>(v7747)
  t179 = concat(0x0, (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7767)
  t181 = concat(0x7f, ((v7781 == 1) ? 0x1 : 0x0))
  t182 = concat(0x0, ((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, (((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)))
  t184 = concat(0x0, ((((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7672)))
  t185 = concat(0x7f, (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v7768), 0x1)
  t187 = concat(0x0, (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7672)) - (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0)))
  t189 = zext<?>(v7852)
  t190 = zext<?>(v7860)
  t191 = concat(extract<63:8>(v7861), (extract<7:0>((v7842 + v7842)) | extract<7:0>(v7852)))
  t192 = concat(extract<63:8>(v7853), (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7893)
  t194 = zext<?>(v7901)
  t195 = concat(extract<63:8>(v7880), ((v7915 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, ((((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0) & ((v7915 == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, (((((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0) & ((v7915 == 1) ? 0x1 : 0x0)) | (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0)))
  t198 = concat(0x0, ((((((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0) & ((v7915 == 1) ? 0x1 : 0x0)) | (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7842 + v7842)) | extract<7:0>(v7852))))
  t199 = concat(0x0, ((((((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7672)) - (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0)) + zext<?>(v7943)))
  t200 = concat(0x0, (((((((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7672)) - (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0)) + zext<?>(v7943)) - ((((((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0) & ((v7915 == 1) ? 0x1 : 0x0)) | (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7842 + v7842)) | extract<7:0>(v7852)))))
  t201 = concat(0x0, ((((((((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7672)) - (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0)) + zext<?>(v7943)) - ((((((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0) & ((v7915 == 1) ? 0x1 : 0x0)) | (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7842 + v7842)) | extract<7:0>(v7852)))) + 0x1))
  t202 = zext<?>(v7973)
  t203 = zext<?>(v7976)
  t204 = zext<?>(v7986)
  t205 = zext<?>(v7994)
  t206 = zext<?>(v8004)
  t207 = zext<?>(v8015)
  t208 = zext<?>(v8033)
  t209 = zext<?>(v8036)
  t210 = (v8037 << 0x19)
  t211 = (v8047 | v8016)
  t212 = zext<?>(v8061)
  t213 = concat(extract<63:16>(v8077), (extract<15:0>(v8077) + zext<?>(v8071)))
  t214 = zext<?>(v8088)
  t215 = (v8089 << 0x32)
  t216 = (v8054 & v8098)
  t217 = (v8100 | v8091)
  t218 = (v8164 - v8114)
  t219 = zext<?>(v8851)
  t220 = zext<?>(v8862)
  t221 = zext<?>(v8880)
  t222 = zext<?>(v8883)
  t223 = (v8884 << 0x19)
  t224 = (v8894 | v8863)
  t225 = zext<?>(v8908)
  t226 = concat(extract<63:16>(v8924), (extract<15:0>(v8924) + zext<?>(v8918)))
  t227 = zext<?>(v8935)
  t228 = (v8936 << 0x32)
  t229 = (v8901 & v8945)
  t230 = (v8947 | v8938)
  t231 = (v8972 - v8954)
  t232 = concat(extract<63:8>(v9899), 0x1)
  t233 = zext<?>(v10108)
  t234 = zext<?>(v10119)
  t235 = concat(0x0, ((v10136 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v10146)
  t237 = (v10155 << 0x19)
  t238 = (v10157 | v10120)
  t239 = concat(0x0, ((v10183 == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v10187)
  t241 = zext<?>(v10195)
  t242 = (v10164 & v10204)
  t243 = (v10223 - v10225)
  t244 = (v10227 + v10206)
  t245 = (v10196 << 0x32)
  t246 = (v10235 + v10243)
  t247 = (v10215 + v2853)
  t248 = (v10280 + v10225)
  t249 = (v12212 - v12216)
  t250 = (v12234 * v12232)
  t251 = (v12281 | v12283)
  t252 = (v12279 + v12283)
  t253 = (v12292 - v12285)
  t254 = zext<?>(v12308)
  t255 = (v12298 + v12309)
  t256 = zext<?>(v12313)
  t257 = (v12311 - v12314)
  t258 = (v12353 - v12351)
  t259 = (v12433 & v12429)
  t260 = (v12296 & v12429)
  t261 = (v12306 & v12429)
  t262 = (v12321 & v12429)
  t263 = (v12431 >> 0x2a)
  t264 = (v12470 >> 0x2a)
  t265 = zext<?>(v12479)
  t266 = zext<?>(v12482)
  t267 = concat(0x0, (((~(v12499) & ~(v12503)) == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (((~(v12516) & ~(v12520)) == 1) ? 0x1 : 0x0))
  t269 = (v12323 & v12429)
  t270 = zext<?>(v12539)
  t271 = zext<?>(v12548)
  t272 = zext<?>(v12565)
  t273 = zext<?>(v12574)
  t274 = (v12575 << 0x2a)
  t275 = (v12524 - v12590)
  t276 = (v12592 + v12583)
  t277 = (v12612 + 0x1)
  t278 = (v12621 << 0x20)
  t279 = zext<?>(v12632)
  t280 = (v12623 | v12633)
  t281 = zext<?>(v12642)
  t282 = (v12635 & v12429)
  t283 = zext<?>(v12665)
  t284 = (v12666 << 0x2a)
  t285 = (v12650 - v12590)
  t286 = (v12698 + v12691)
  t287 = (v12791 - v12793)
  t288 = (v12817 * v4362)
  t289 = (v12819 - v12809)
  t290 = (v12834 - v12809)
  t291 = (v12866 + v12858)
  t292 = (v12876 - v12809)
  t293 = (v12951 * v5124)
  t294 = zext<?>(v12957)
  t295 = zext<?>(v12962)
  t296 = zext<?>(v12970)
  t297 = zext<?>(v12978)
  t298 = zext<?>(v12981)
  t299 = zext<?>(v12989)
  t300 = (v12992 >> 0x18)
  t301 = zext<?>(v13001)
  t302 = zext<?>(v13004)
  t303 = zext<?>(v13014)
  t304 = zext<?>(v13022)
  t305 = zext<?>(v13025)
  t306 = zext<?>(v13033)
  t307 = zext<?>(v13036)
  t308 = zext<?>(v13039)
  t309 = zext<?>(v13047)
  t310 = zext<?>(v13055)
  t311 = zext<?>(v13063)
  t312 = zext<?>(v13079)
  t313 = (v13080 << 0x18)
  t314 = (v12990 | v13090)
  t315 = zext<?>(v13106)
  t316 = (v12953 >> 0x30)
  t317 = zext<?>(v13121)
  t318 = zext<?>(v13124)
  t319 = zext<?>(v13132)
  t320 = zext<?>(v13140)
  t321 = zext<?>(v13148)
  t322 = concat(0x0, (((~(v13165) & ~(v13169)) == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v13181)
  t324 = zext<?>(v13184)
  t325 = zext<?>(v13187)
  t326 = (v13196 & v13097)
  t327 = (v13188 << 0x30)
  t328 = (v13198 | v13205)
  t329 = (v13219 * v13212)
  t330 = (v13308 * v5070)
  t331 = (v12878 >> 0x11)
  t332 = (v13328 & v13321)
  t333 = (v13337 & v13321)
  t334 = -(v13348)
  t335 = (v13364 & v13366)
  t336 = (v13339 + v13315)
  t337 = (v13375 & v13366)
  t338 = (v13384 + 0x10)
  t339 = (v13315 >> 0x2a)
  t340 = concat(0x0, (((~(v13410) & ~(v13414)) == 1) ? 0x1 : 0x0))
  t341 = (v13386 & v13366)
  t342 = zext<?>(v13433)
  t343 = (v13319 >> 0x3b)
  t344 = zext<?>(v13463)
  t345 = zext<?>(v13472)
  t346 = (v13473 << 0x2a)
  t347 = (v13418 - v13348)
  t348 = (v13490 + v13481)
  t349 = (v13582 - v13597)
  t350 = (v13629 + v13621)
  t351 = (v13461 - v13690)
  t352 = (v13708 - v13690)
  t353 = (v13731 + v13723)
  t354 = (v14036 - v14018)
  t355 = (v14038 + v14046)
  t356 = (v14904 + v14906)
  t357 = (v14900 - v14908)
  t358 = (v14916 + v14924)
  t359 = (v14934 - v14906)
  t360 = (v14964 + v14956)
  t361 = zext<?>(v15134)
  t362 = zext<?>(v15142)
  t363 = zext<?>(v15479)
  t364 = zext<?>(v15489)
  t365 = zext<?>(v15498)
  t366 = zext<?>(v15509)
  t367 = zext<?>(v15624)
  t368 = zext<?>(v15753)
  t369 = zext<?>(v15768)
  t370 = zext<?>(v15783)
  t371 = zext<?>(v15802)
  t372 = zext<?>(v15817)
  t373 = zext<?>(v15832)
  t374 = zext<?>(v16113)
  t375 = zext<?>(v16121)
  t376 = zext<?>(v16912)
  t377 = zext<?>(v17045)
  t378 = zext<?>(v17053)
  t379 = concat(0x0, (((~(v17085) & ~(v17089)) == 1) ? 0x1 : 0x0))
  t380 = zext<?>(v17103)
  t381 = zext<?>(v17238)
  t382 = zext<?>(v17241)
  t383 = zext<?>(v17250)
  t384 = zext<?>(v17259)
  t385 = (v17260 << 0x19)
  t386 = (v15833 | v17268)
  t387 = (v17275 & v17302)
  t388 = (v17318 * v17311)
  t389 = zext<?>(v17375)
  t390 = zext<?>(v17384)
  t391 = zext<?>(v17395)
  t392 = zext<?>(v17400)
  t393 = zext<?>(v17405)
  t394 = zext<?>(v17410)
  t395 = zext<?>(v17415)
  t396 = zext<?>(v17424)
  t397 = zext<?>(v17435)
  t398 = zext<?>(v17443)
  t399 = zext<?>(v17454)
  t400 = zext<?>(v17462)
  t401 = zext<?>(v17557)
  t402 = zext<?>(v17565)
  t403 = zext<?>(v17574)
  t404 = zext<?>(v17582)
  t405 = zext<?>(v17593)
  t406 = zext<?>(v17601)
  t407 = concat(0x0, (((~(v17618) & ~(v17622)) == 1) ? 0x1 : 0x0))
  t408 = zext<?>(v17634)
  t409 = zext<?>(v17645)
  t410 = zext<?>(v17653)
  t411 = zext<?>(v17713)
  t412 = zext<?>(v17738)
  t413 = zext<?>(v17746)
  t414 = zext<?>(v17757)
  t415 = zext<?>(v17775)
  t416 = zext<?>(v17783)
  t417 = zext<?>(v17812)
  t418 = zext<?>(v17911)
  t419 = zext<?>(v17919)
  t420 = zext<?>(v18037)
  t421 = zext<?>(v18153)
  t422 = zext<?>(v18161)
  t423 = zext<?>(v18227)
  t424 = zext<?>(v18275)
  t425 = (v18276 << 0x19)
  t426 = (v17813 | v18284)
  t427 = (v18291 & v18298)
  t428 = (v18315 * v18307)
  t429 = (v19278 * v19276)
  t430 = (v19284 >> 0x20)
  t431 = (v19293 >> 0x3c)
  t432 = (v19286 >> (zext<64>(extract<7:0>(v19295)) & 0x3f))
  t433 = (v19302 ^ v19280)
  t434 = (v19309 * v19276)
  t435 = (v19316 ^ v19118)
  t436 = (v19344 * v19320)
  t437 = (v19350 ^ v19118)
  t438 = (v19352 ^ v19346)
  t439 = (v19366 * v19320)
  t440 = (v19372 ^ v19368)
  t441 = (v19320 * v19274)
  t442 = (v19411 - v19407)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2792)
  t528 = extract<55:48>(v2792)
  t529 = extract<47:40>(v2792)
  t530 = extract<39:32>(v2792)
  t531 = extract<31:24>(v2792)
  t532 = extract<23:16>(v2792)
  t533 = extract<15:8>(v2792)
  t534 = extract<63:56>(v2853)
  t535 = extract<55:48>(v2853)
  t536 = extract<47:40>(v2853)
  t537 = extract<39:32>(v2853)
  t538 = extract<31:24>(v2853)
  t539 = extract<23:16>(v2853)
  t540 = extract<15:8>(v2853)
  t541 = extract<63:56>(v4362)
  t542 = extract<55:48>(v4362)
  t543 = extract<47:40>(v4362)
  t544 = extract<39:32>(v4362)
  t545 = extract<31:24>(v4362)
  t546 = extract<23:16>(v4362)
  t547 = extract<15:8>(v4362)
  t548 = extract<63:56>(v4377)
  t549 = extract<55:48>(v4377)
  t550 = extract<47:40>(v4377)
  t551 = extract<39:32>(v4377)
  t552 = extract<31:24>(v4377)
  t553 = extract<23:16>(v4377)
  t554 = extract<15:8>(v4377)
  t555 = extract<31:0>(v4396)
  t556 = (v4405 & 0x1ffff)
  t557 = extract<31:0>((0x1fff9 + v4396))
  t558 = (v4416 & 0x1ffff)
  t559 = (v4419 - v4408)
  t560 = (extract<31:0>(v4451) - 0x1)
  t561 = (v4459 >> 0xe)
  t562 = (v4467 & 0x1)
  t563 = extract<31:0>(v4485)
  t564 = extract<63:56>(v4506)
  t565 = extract<55:48>(v4506)
  t566 = extract<47:40>(v4506)
  t567 = extract<39:32>(v4506)
  t568 = extract<31:24>(v4506)
  t569 = extract<23:16>(v4506)
  t570 = extract<15:8>(v4506)
  t571 = (((extract<7:0>(v4485) ^ (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475))))) & extract<7:0>(v4485)) ^ (((v4791 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4485) ^ extract<7:0>(v4475)) & extract<7:0>(v4485)) ^ extract<7:0>(v4475)))))
  t572 = zext<?>(v4835)
  t573 = (v4836 & 0x1)
  t574 = extract<31:24>(v4839)
  t575 = extract<23:16>(v4839)
  t576 = extract<15:8>(v4839)
  t577 = extract<7:0>(v4839)
  t578 = extract<31:0>(v4938)
  t579 = extract<63:56>(v5040)
  t580 = extract<55:48>(v5040)
  t581 = extract<47:40>(v5040)
  t582 = extract<39:32>(v5040)
  t583 = extract<31:24>(v5040)
  t584 = extract<23:16>(v5040)
  t585 = extract<15:8>(v5040)
  t586 = extract<63:56>(v5070)
  t587 = extract<55:48>(v5070)
  t588 = extract<47:40>(v5070)
  t589 = extract<39:32>(v5070)
  t590 = extract<31:24>(v5070)
  t591 = extract<23:16>(v5070)
  t592 = extract<15:8>(v5070)
  t593 = extract<63:56>(v5096)
  t594 = extract<55:48>(v5096)
  t595 = extract<47:40>(v5096)
  t596 = extract<39:32>(v5096)
  t597 = extract<31:24>(v5096)
  t598 = extract<23:16>(v5096)
  t599 = extract<15:8>(v5096)
  t600 = extract<63:56>(v5109)
  t601 = extract<55:48>(v5109)
  t602 = extract<47:40>(v5109)
  t603 = extract<39:32>(v5109)
  t604 = extract<31:24>(v5109)
  t605 = extract<23:16>(v5109)
  t606 = extract<15:8>(v5109)
  t607 = extract<63:56>(v5124)
  t608 = extract<55:48>(v5124)
  t609 = extract<47:40>(v5124)
  t610 = extract<39:32>(v5124)
  t611 = extract<31:24>(v5124)
  t612 = extract<23:16>(v5124)
  t613 = extract<15:8>(v5124)
  t614 = extract<63:56>(v5137)
  t615 = extract<55:48>(v5137)
  t616 = extract<47:40>(v5137)
  t617 = extract<39:32>(v5137)
  t618 = extract<31:24>(v5137)
  t619 = extract<23:16>(v5137)
  t620 = extract<15:8>(v5137)
  t621 = extract<63:56>(v5563)
  t622 = extract<55:48>(v5563)
  t623 = extract<47:40>(v5563)
  t624 = extract<39:32>(v5563)
  t625 = extract<31:24>(v5563)
  t626 = extract<23:16>(v5563)
  t627 = extract<15:8>(v5563)
  t628 = extract<31:0>(v5122)
  t629 = (v5582 & 0x1ffffff)
  t630 = extract<31:24>(v5585)
  t631 = extract<23:16>(v5585)
  t632 = extract<15:8>(v5585)
  t633 = extract<31:0>((0x8 + v5122))
  t634 = (v5602 & 0x1ffffff)
  t635 = extract<31:0>(v5617)
  t636 = (v5624 & 0x1ffffff)
  t637 = extract<31:24>(v5627)
  t638 = extract<23:16>(v5627)
  t639 = extract<15:8>(v5627)
  t640 = (v5605 - v5585)
  t641 = extract<63:56>(v5617)
  t642 = extract<55:48>(v5617)
  t643 = extract<47:40>(v5617)
  t644 = extract<39:32>(v5617)
  t645 = extract<31:24>(v5617)
  t646 = extract<23:16>(v5617)
  t647 = extract<15:8>(v5617)
  t648 = (v5652 + zext<?>(v5646))
  t649 = (v5668 & 0x1ffffff)
  t650 = extract<63:56>(v5615)
  t651 = extract<55:48>(v5615)
  t652 = extract<47:40>(v5615)
  t653 = extract<39:32>(v5615)
  t654 = extract<31:24>(v5615)
  t655 = extract<23:16>(v5615)
  t656 = extract<15:8>(v5615)
  t657 = (v5699 - v5627)
  t658 = extract<31:0>(v5720)
  t659 = extract<63:56>(v5720)
  t660 = extract<55:48>(v5720)
  t661 = extract<47:40>(v5720)
  t662 = extract<39:32>(v5720)
  t663 = extract<31:24>(v5720)
  t664 = extract<23:16>(v5720)
  t665 = extract<15:8>(v5720)
  t666 = (extract<15:0>(v5720) + zext<?>(v5729))
  t667 = zext<?>(v5763)
  t668 = extract<63:56>(v5783)
  t669 = extract<55:48>(v5783)
  t670 = extract<47:40>(v5783)
  t671 = extract<39:32>(v5783)
  t672 = extract<31:24>(v5783)
  t673 = extract<23:16>(v5783)
  t674 = extract<15:8>(v5783)
  t675 = extract<63:56>(v5811)
  t676 = extract<55:48>(v5811)
  t677 = extract<47:40>(v5811)
  t678 = extract<39:32>(v5811)
  t679 = extract<31:24>(v5811)
  t680 = extract<23:16>(v5811)
  t681 = extract<15:8>(v5811)
  t682 = extract<31:0>((0xc + v5615))
  t683 = (v5861 & 0x1ffffff)
  t684 = (v5864 - 0xc)
  t685 = extract<31:0>((v5887 + v5655))
  t686 = (v5889 & 0x1ffffff)
  t687 = (extract<31:0>(v5922) & extract<31:0>(v5887))
  t688 = (v5924 + extract<31:0>(v5738))
  t689 = extract<63:56>(v5955)
  t690 = extract<55:48>(v5955)
  t691 = extract<47:40>(v5955)
  t692 = extract<39:32>(v5955)
  t693 = extract<31:24>(v5955)
  t694 = extract<23:16>(v5955)
  t695 = extract<15:8>(v5955)
  t696 = extract<63:56>(v6047)
  t697 = extract<55:48>(v6047)
  t698 = extract<47:40>(v6047)
  t699 = extract<39:32>(v6047)
  t700 = extract<31:24>(v6047)
  t701 = extract<23:16>(v6047)
  t702 = extract<15:8>(v6047)
  t703 = extract<31:0>((0x10 + v6769))
  t704 = (v6771 & 0x1ffffff)
  t705 = (v6776 - v5585)
  t706 = extract<31:0>(v6792)
  t707 = (v6794 + zext<?>(v6786))
  t708 = (v6797 & 0x1ffffff)
  t709 = (v6822 - v5627)
  t710 = (extract<15:0>(v6838) + zext<?>(v6832))
  t711 = zext<?>(v6848)
  t712 = extract<63:56>(v6868)
  t713 = extract<55:48>(v6868)
  t714 = extract<47:40>(v6868)
  t715 = extract<39:32>(v6868)
  t716 = extract<31:24>(v6868)
  t717 = extract<23:16>(v6868)
  t718 = extract<15:8>(v6868)
  t719 = extract<31:0>(v6769)
  t720 = (v6888 >> 0x2)
  t721 = (v6891 & 0xfff)
  t722 = (v6901 * 0xf6f)
  t723 = (v6909 << 0xc)
  t724 = (v6926 >> 0xe)
  t725 = (v6929 & 0xfff)
  t726 = (v6937 * 0xf59)
  t727 = extract<31:24>(v6937)
  t728 = extract<23:16>(v6937)
  t729 = extract<15:8>(v6937)
  t730 = (v6945 << 0xc)
  t731 = (v6901 * 0xf59)
  t732 = extract<31:24>(v6969)
  t733 = extract<23:16>(v6969)
  t734 = extract<15:8>(v6969)
  t735 = (v6961 + v6969)
  t736 = (v6981 + v6918)
  t737 = extract<63:56>(v7001)
  t738 = extract<55:48>(v7001)
  t739 = extract<47:40>(v7001)
  t740 = extract<39:32>(v7001)
  t741 = extract<31:24>(v6992)
  t742 = extract<23:16>(v6992)
  t743 = extract<15:8>(v6992)
  t744 = extract<63:56>(v7053)
  t745 = extract<55:48>(v7053)
  t746 = extract<47:40>(v7053)
  t747 = extract<39:32>(v7053)
  t748 = extract<31:24>(v7053)
  t749 = extract<23:16>(v7053)
  t750 = extract<15:8>(v7053)
  t751 = (v6981 & 0xffffff)
  t752 = (v6992 & 0xffffff)
  t753 = (v6992 & 0x7fff)
  t754 = (v6992 & 0x20ce)
  t755 = (v7122 + v7122)
  t756 = (0x20ce + v6992)
  t757 = -(v7130)
  t758 = extract<31:0>((v7035 + v7149))
  t759 = (v7157 + 0x20ce)
  t760 = (v7139 & 0x7fff)
  t761 = (v7160 & 0x7fff)
  t762 = extract<31:24>(v7189)
  t763 = extract<23:16>(v7189)
  t764 = extract<15:8>(v7189)
  t765 = -(extract<15:0>(v7110))
  t766 = extract<31:0>(v7244)
  t767 = extract<63:56>(v6914)
  t768 = extract<55:48>(v6914)
  t769 = extract<47:40>(v6914)
  t770 = extract<39:32>(v6914)
  t771 = extract<31:24>(v6901)
  t772 = extract<23:16>(v6901)
  t773 = extract<15:8>(v6901)
  t774 = extract<31:0>((v6914 + (v6914 * 0x8)))
  t775 = extract<31:0>((v6914 + (v7308 * 0x2)))
  t776 = (v6937 * 0xf6f)
  t777 = (v7313 + v7310)
  t778 = (v7102 >> 0xf)
  t779 = (v6945 >> 0xc)
  t780 = (v6909 >> 0xc)
  t781 = (extract<31:0>(v7355) & 0xff)
  t782 = extract<63:56>(v7365)
  t783 = extract<55:48>(v7365)
  t784 = extract<47:40>(v7365)
  t785 = extract<39:32>(v7365)
  t786 = extract<31:24>(v7364)
  t787 = extract<23:16>(v7364)
  t788 = extract<15:8>(v7364)
  t789 = (v7364 * 0xf59)
  t790 = (v6969 - v7092)
  t791 = (v7383 + v7318)
  t792 = (v7347 + v7339)
  t793 = (v7416 + v7405)
  t794 = extract<31:24>(v7102)
  t795 = extract<23:16>(v7102)
  t796 = extract<15:8>(v7102)
  t797 = extract<7:0>(v7102)
  t798 = (v7102 - v7092)
  t799 = ((v7425 + extract<31:0>(v7403)) + zext<?>(v7445))
  t800 = (v7451 << 0x9)
  t801 = (v7462 | v7331)
  t802 = (v7102 >> 0xe)
  t803 = (v7451 << 0xa)
  t804 = (v7488 | v7478)
  t805 = extract<31:0>((v7532 + v7247))
  t806 = (v7540 & 0x7fff)
  t807 = (extract<15:0>(v7181) - extract<15:0>(v7173))
  t808 = (extract<15:0>(v7189) - extract<15:0>(v7181))
  t809 = (v7540 + v7540)
  t810 = (v7590 & 0x3798)
  t811 = (extract<31:0>(v7563) + 0x5bcc)
  t812 = (v7607 - extract<31:0>(v7588))
  t813 = (v7618 - v7599)
  t814 = (v7627 << 0xf)
  t815 = (v7638 | v7189)
  t816 = extract<31:24>(v7451)
  t817 = extract<23:16>(v7451)
  t818 = extract<15:8>(v7451)
  t819 = (v7451 >> 0x6)
  t820 = (v7451 >> 0x5)
  t821 = (v7607 & 0x7fff)
  t822 = (v7627 & 0x7fff)
  t823 = (v7246 + v7470)
  t824 = (v7738 & 0x7fff)
  t825 = -(extract<15:0>(v7747))
  t826 = (v7470 + extract<31:0>(v7244))
  t827 = (v7767 & 0x7fff)
  t828 = (extract<15:0>(v7547) - extract<15:0>(v7747))
  t829 = (v7547 >> 0xe)
  t830 = extract<31:0>((v7842 + v7842))
  t831 = (extract<15:0>(v7730) - extract<15:0>(v7722))
  t832 = (v7599 | extract<31:0>(v7588))
  t833 = -(v7893)
  t834 = (v7901 & 0x7fff)
  t835 = (extract<15:0>(v7722) - extract<15:0>(v7547))
  t836 = ((((((((((~(v7238) & ~(v7242)) == 1) ? 0x1 : 0x0) & ((v7781 == 1) ? 0x1 : 0x0)) | (((~(v7759) & ~(v7763)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7672)) - (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0)) + zext<?>(v7943)) - ((((((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0) & ((v7915 == 1) ? 0x1 : 0x0)) | (((~(v7872) & ~(v7876)) == 1) ? 0x1 : 0x0)) + (extract<7:0>((v7842 + v7842)) | extract<7:0>(v7852)))) + 0x1)
  t837 = zext<?>(v7972)
  t838 = (v7973 << 0x1e)
  t839 = (v7646 & 0x3fffffff)
  t840 = (v7986 | v7976)
  t841 = (extract<31:0>(v8002) + 0x14)
  t842 = (v8004 & 0x1ffffff)
  t843 = (v8015 - v5585)
  t844 = extract<31:0>(v8031)
  t845 = (v8033 + zext<?>(v8025))
  t846 = (v8036 & 0x1ffffff)
  t847 = (v8061 - v5627)
  t848 = (extract<15:0>(v8077) + zext<?>(v8071))
  t849 = zext<?>(v8087)
  t850 = extract<63:56>(v8107)
  t851 = extract<55:48>(v8107)
  t852 = extract<47:40>(v8107)
  t853 = extract<39:32>(v8107)
  t854 = extract<31:24>(v8107)
  t855 = extract<23:16>(v8107)
  t856 = extract<15:8>(v8107)
  t857 = extract<63:56>(v8174)
  t858 = extract<55:48>(v8174)
  t859 = extract<47:40>(v8174)
  t860 = extract<39:32>(v8174)
  t861 = extract<31:24>(v8174)
  t862 = extract<23:16>(v8174)
  t863 = extract<15:8>(v8174)
  t864 = (extract<31:0>(v8849) + 0x18)
  t865 = (v8851 & 0x1ffffff)
  t866 = (v8862 - v5585)
  t867 = extract<31:0>(v8878)
  t868 = (v8880 + zext<?>(v8872))
  t869 = (v8883 & 0x1ffffff)
  t870 = (v8908 - v5627)
  t871 = (extract<15:0>(v8924) + zext<?>(v8918))
  t872 = zext<?>(v8934)
  t873 = extract<63:56>(v8954)
  t874 = extract<55:48>(v8954)
  t875 = extract<47:40>(v8954)
  t876 = extract<39:32>(v8954)
  t877 = extract<31:24>(v8954)
  t878 = extract<23:16>(v8954)
  t879 = extract<15:8>(v8954)
  t880 = extract<63:56>(v8982)
  t881 = extract<55:48>(v8982)
  t882 = extract<47:40>(v8982)
  t883 = extract<39:32>(v8982)
  t884 = extract<31:24>(v8982)
  t885 = extract<23:16>(v8982)
  t886 = extract<15:8>(v8982)
  t887 = extract<31:24>(v7994)
  t888 = extract<23:16>(v7994)
  t889 = extract<15:8>(v7994)
  t890 = (extract<31:0>(v10106) + 0x1c)
  t891 = (v10108 & 0x1ffffff)
  t892 = (v10119 - 0x1c)
  t893 = (extract<31:0>(v10144) + extract<31:0>(v10142))
  t894 = (v10146 & 0x1ffffff)
  t895 = (extract<31:0>(v10185) & extract<31:0>(v10142))
  t896 = (v10187 + extract<31:0>(v5720))
  t897 = extract<63:56>(v10304)
  t898 = extract<55:48>(v10304)
  t899 = extract<47:40>(v10304)
  t900 = extract<39:32>(v10304)
  t901 = extract<31:24>(v10304)
  t902 = extract<23:16>(v10304)
  t903 = extract<15:8>(v10304)
  t904 = extract<63:56>(v12260)
  t905 = extract<55:48>(v12260)
  t906 = extract<47:40>(v12260)
  t907 = extract<39:32>(v12260)
  t908 = extract<31:24>(v12260)
  t909 = extract<23:16>(v12260)
  t910 = extract<15:8>(v12260)
  t911 = extract<31:0>((0x1 + v12283))
  t912 = (extract<31:0>(v12298) & v12308)
  t913 = extract<63:56>(v12355)
  t914 = extract<55:48>(v12355)
  t915 = extract<47:40>(v12355)
  t916 = extract<39:32>(v12355)
  t917 = extract<31:24>(v12355)
  t918 = extract<23:16>(v12355)
  t919 = extract<15:8>(v12355)
  t920 = extract<31:0>(v12463)
  t921 = (v12479 | extract<31:0>(v12472))
  t922 = (v12435 - v12442)
  t923 = (v12449 - v12442)
  t924 = (v12456 - v12524)
  t925 = ((extract<31:0>(v12522) + v12482) + zext<?>(v12533))
  t926 = (extract<31:0>(v12463) + extract<31:0>(v12472))
  t927 = (v12456 - v12309)
  t928 = ((v12548 + extract<31:0>(v12505)) + zext<?>(v12559))
  t929 = (v12565 - v12539)
  t930 = extract<31:0>(v12630)
  t931 = (extract<31:0>(v12614) >> 0xa)
  t932 = (v12650 - v12633)
  t933 = (v12642 + zext<?>(v12659))
  t934 = extract<63:56>(v12772)
  t935 = extract<55:48>(v12772)
  t936 = extract<47:40>(v12772)
  t937 = extract<39:32>(v12772)
  t938 = extract<31:24>(v12772)
  t939 = extract<23:16>(v12772)
  t940 = extract<15:8>(v12772)
  t941 = extract<63:56>(v12930)
  t942 = extract<55:48>(v12930)
  t943 = extract<47:40>(v12930)
  t944 = extract<39:32>(v12930)
  t945 = extract<31:24>(v12930)
  t946 = extract<23:16>(v12930)
  t947 = extract<15:8>(v12930)
  t948 = extract<31:0>(v12953)
  t949 = (v12957 & 0xfff)
  t950 = (v12962 << 0x3)
  t951 = (v12978 & 0x1ff000)
  t952 = extract<31:0>((v12971 + (v12982 * 0x8)))
  t953 = extract<31:0>(v12994)
  t954 = (v13001 & 0xfff)
  t955 = (v13004 << 0x3)
  t956 = (v13022 & 0xfffff000)
  t957 = extract<31:0>((v13015 + (v13026 * 0x8)))
  t958 = (v13036 >> 0x15)
  t959 = (v13039 & 0x7)
  t960 = (v13047 | v13033)
  t961 = (v13033 & 0xfffff8)
  t962 = (v12989 - v12970)
  t963 = (v13055 + zext<?>(v13073))
  t964 = (v13079 & 0xffffff)
  t965 = extract<31:0>(v13114)
  t966 = (v13121 & 0xfff)
  t967 = (extract<31:0>(v12994) >> 0x15)
  t968 = (v13132 & 0x7)
  t969 = (extract<31:0>(v13114) & 0x1000)
  t970 = (v13014 - v13063)
  t971 = (v13106 - v13063)
  t972 = extract<31:0>((v13141 + (v13125 * 0x8)))
  t973 = extract<31:0>((v13182 + (v13149 * 0x8)))
  t974 = ((extract<31:0>(v13171) + v13184) + zext<?>(v13175))
  t975 = (v13368 - v13377)
  t976 = (v13418 - 0x10)
  t977 = ((extract<31:0>(v13416) + extract<31:0>(v13394)) + zext<?>(v13427))
  t978 = (v13339 - v13330)
  t979 = (extract<31:0>(v13442) + zext<?>(v13451))
  t980 = (v13463 + v13433)
  t981 = extract<63:56>(v13550)
  t982 = extract<55:48>(v13550)
  t983 = extract<47:40>(v13550)
  t984 = extract<39:32>(v13550)
  t985 = extract<31:24>(v13550)
  t986 = extract<23:16>(v13550)
  t987 = extract<15:8>(v13550)
  t988 = extract<63:56>(v13671)
  t989 = extract<55:48>(v13671)
  t990 = extract<47:40>(v13671)
  t991 = extract<39:32>(v13671)
  t992 = extract<31:24>(v13671)
  t993 = extract<23:16>(v13671)
  t994 = extract<15:8>(v13671)
  t995 = extract<63:56>(v13773)
  t996 = extract<55:48>(v13773)
  t997 = extract<47:40>(v13773)
  t998 = extract<39:32>(v13773)
  t999 = extract<31:24>(v13773)
  t1000 = extract<23:16>(v13773)
  t1001 = extract<15:8>(v13773)
  t1002 = extract<63:56>(v14048)
  t1003 = extract<55:48>(v14048)
  t1004 = extract<47:40>(v14048)
  t1005 = extract<39:32>(v14048)
  t1006 = extract<31:24>(v14048)
  t1007 = extract<23:16>(v14048)
  t1008 = extract<15:8>(v14048)
  t1009 = extract<63:56>(v14076)
  t1010 = extract<55:48>(v14076)
  t1011 = extract<47:40>(v14076)
  t1012 = extract<39:32>(v14076)
  t1013 = extract<31:24>(v14076)
  t1014 = extract<23:16>(v14076)
  t1015 = extract<15:8>(v14076)
  t1016 = extract<63:56>(v14978)
  t1017 = extract<55:48>(v14978)
  t1018 = extract<47:40>(v14978)
  t1019 = extract<39:32>(v14978)
  t1020 = extract<31:24>(v14978)
  t1021 = extract<23:16>(v14978)
  t1022 = extract<15:8>(v14978)
  t1023 = (v7451 << 0x18)
  t1024 = (v15134 + v7102)
  t1025 = (v15142 & 0x111ef6)
  t1026 = (v15142 + 0x111ef6)
  t1027 = (v15479 + v15479)
  t1028 = (v15489 - v15498)
  t1029 = (v15142 & 0x1ffffff)
  t1030 = extract<63:56>(v15625)
  t1031 = extract<55:48>(v15625)
  t1032 = extract<47:40>(v15625)
  t1033 = extract<39:32>(v15625)
  t1034 = extract<31:24>(v15624)
  t1035 = extract<23:16>(v15624)
  t1036 = extract<15:8>(v15624)
  t1037 = extract<31:24>(v15753)
  t1038 = extract<23:16>(v15753)
  t1039 = extract<15:8>(v15753)
  t1040 = extract<7:0>(v15753)
  t1041 = extract<31:24>(v15768)
  t1042 = extract<23:16>(v15768)
  t1043 = extract<15:8>(v15768)
  t1044 = extract<7:0>(v15768)
  t1045 = extract<63:56>(v15784)
  t1046 = extract<55:48>(v15784)
  t1047 = extract<47:40>(v15784)
  t1048 = extract<39:32>(v15784)
  t1049 = extract<31:24>(v15783)
  t1050 = extract<23:16>(v15783)
  t1051 = extract<15:8>(v15783)
  t1052 = extract<31:24>(v15802)
  t1053 = extract<23:16>(v15802)
  t1054 = extract<15:8>(v15802)
  t1055 = (v15489 & 0x1ffffff)
  t1056 = extract<31:24>(v15817)
  t1057 = extract<23:16>(v15817)
  t1058 = extract<15:8>(v15817)
  t1059 = (v15509 & 0x1ffffff)
  t1060 = (v7451 >> 0x1)
  t1061 = (v16113 & 0x7f)
  t1062 = (v16121 + zext<?>(v16906))
  t1063 = (v15783 >> 0x18)
  t1064 = extract<31:0>((v17046 + (v17035 * 0x2)))
  t1065 = (v15832 - v15817)
  t1066 = (v16912 & 0x4d)
  t1067 = (v15817 - v15802)
  t1068 = extract<63:56>(v17134)
  t1069 = extract<55:48>(v17134)
  t1070 = extract<47:40>(v17134)
  t1071 = extract<39:32>(v17134)
  t1072 = extract<31:24>(v17134)
  t1073 = extract<23:16>(v17134)
  t1074 = extract<15:8>(v17134)
  t1075 = extract<63:56>(v17147)
  t1076 = extract<55:48>(v17147)
  t1077 = extract<47:40>(v17147)
  t1078 = extract<39:32>(v17147)
  t1079 = extract<31:24>(v17147)
  t1080 = extract<23:16>(v17147)
  t1081 = extract<15:8>(v17147)
  t1082 = extract<63:56>(v17160)
  t1083 = extract<55:48>(v17160)
  t1084 = extract<47:40>(v17160)
  t1085 = extract<39:32>(v17160)
  t1086 = extract<31:24>(v17160)
  t1087 = extract<23:16>(v17160)
  t1088 = extract<15:8>(v17160)
  t1089 = extract<63:56>(v17173)
  t1090 = extract<55:48>(v17173)
  t1091 = extract<47:40>(v17173)
  t1092 = extract<39:32>(v17173)
  t1093 = extract<31:24>(v17173)
  t1094 = extract<23:16>(v17173)
  t1095 = extract<15:8>(v17173)
  t1096 = extract<63:56>(v17199)
  t1097 = extract<55:48>(v17199)
  t1098 = extract<47:40>(v17199)
  t1099 = extract<39:32>(v17199)
  t1100 = extract<31:24>(v17199)
  t1101 = extract<23:16>(v17199)
  t1102 = extract<15:8>(v17199)
  t1103 = extract<63:56>(v17212)
  t1104 = extract<55:48>(v17212)
  t1105 = extract<47:40>(v17212)
  t1106 = extract<39:32>(v17212)
  t1107 = extract<31:24>(v17212)
  t1108 = extract<23:16>(v17212)
  t1109 = extract<15:8>(v17212)
  t1110 = extract<63:56>(v17225)
  t1111 = extract<55:48>(v17225)
  t1112 = extract<47:40>(v17225)
  t1113 = extract<39:32>(v17225)
  t1114 = extract<31:24>(v17225)
  t1115 = extract<23:16>(v17225)
  t1116 = extract<15:8>(v17225)
  t1117 = extract<31:0>((v17091 + (v17104 * 0x2)))
  t1118 = (v16912 + zext<?>(v17113))
  t1119 = (v17241 - v17238)
  t1120 = (v17250 + 0x4d)
  t1121 = (0xf59 * v6937)
  t1122 = (0xf6f * v6937)
  t1123 = (0xf59 * v6901)
  t1124 = (0xf6f * v6901)
  t1125 = (v6901 * 0x13)
  t1126 = (0xf59 * v7364)
  t1127 = (v17410 + v17405)
  t1128 = (v17415 + v17384)
  t1129 = (v17375 >> 0xc)
  t1130 = (v17435 + v17424)
  t1131 = (v17400 >> 0xc)
  t1132 = (v17454 + v17443)
  t1133 = (v17375 << 0xc)
  t1134 = (v17557 + v17395)
  t1135 = (v17400 << 0xc)
  t1136 = (v17574 + v17565)
  t1137 = (v17565 & 0xffffff)
  t1138 = (0xffffff & v17582)
  t1139 = (v17395 - v17593)
  t1140 = (v17601 - v17593)
  t1141 = ((extract<31:0>(v17624) + v17462) + zext<?>(v17628))
  t1142 = (v17634 << 0x18)
  t1143 = (v17645 | v17601)
  t1144 = extract<31:0>((v17697 + v17654))
  t1145 = (0x9a111ef6 & v17582)
  t1146 = (v17738 + v17738)
  t1147 = (v17713 - v17746)
  t1148 = (v17653 & 0x1ffffff)
  t1149 = (v17713 & 0x1ffffff)
  t1150 = extract<31:24>(v17783)
  t1151 = extract<23:16>(v17783)
  t1152 = extract<15:8>(v17783)
  t1153 = (v17757 & 0x1ffffff)
  t1154 = (v17634 >> 0x1)
  t1155 = (v17911 & 0x7f)
  t1156 = (v17919 + 0x4d)
  t1157 = (v17634 & 0xff)
  t1158 = (v18153 & 0x9a)
  t1159 = (v17783 - v17775)
  t1160 = (v18037 + zext<?>(v18221))
  t1161 = extract<63:56>(v18236)
  t1162 = extract<55:48>(v18236)
  t1163 = extract<47:40>(v18236)
  t1164 = extract<39:32>(v18236)
  t1165 = extract<31:24>(v18236)
  t1166 = extract<23:16>(v18236)
  t1167 = extract<15:8>(v18236)
  t1168 = (v17783 - v17812)
  t1169 = (v18227 - (v18161 + zext<?>(v18269)))
  t1170 = extract<63:56>(v19124)
  t1171 = extract<55:48>(v19124)
  t1172 = extract<47:40>(v19124)
  t1173 = extract<39:32>(v19124)
  t1174 = extract<31:24>(v19124)
  t1175 = extract<23:16>(v19124)
  t1176 = extract<15:8>(v19124)
  t1177 = extract<63:56>(v19128)
  t1178 = extract<55:48>(v19128)
  t1179 = extract<47:40>(v19128)
  t1180 = extract<39:32>(v19128)
  t1181 = extract<31:24>(v19128)
  t1182 = extract<23:16>(v19128)
  t1183 = extract<15:8>(v19128)
  t1184 = extract<63:56>(v19148)
  t1185 = extract<55:48>(v19148)
  t1186 = extract<47:40>(v19148)
  t1187 = extract<39:32>(v19148)
  t1188 = extract<31:24>(v19148)
  t1189 = extract<23:16>(v19148)
  t1190 = extract<15:8>(v19148)
  t1191 = extract<63:56>(v19144)
  t1192 = extract<55:48>(v19144)
  t1193 = extract<47:40>(v19144)
  t1194 = extract<39:32>(v19144)
  t1195 = extract<31:24>(v19144)
  t1196 = extract<23:16>(v19144)
  t1197 = extract<15:8>(v19144)
  t1198 = extract<63:56>(v19102)
  t1199 = extract<55:48>(v19102)
  t1200 = extract<47:40>(v19102)
  t1201 = extract<39:32>(v19102)
  t1202 = extract<31:24>(v19102)
  t1203 = extract<23:16>(v19102)
  t1204 = extract<15:8>(v19102)
  t1205 = extract<63:56>(v19136)
  t1206 = extract<55:48>(v19136)
  t1207 = extract<47:40>(v19136)
  t1208 = extract<39:32>(v19136)
  t1209 = extract<31:24>(v19136)
  t1210 = extract<23:16>(v19136)
  t1211 = extract<15:8>(v19136)
  t1212 = extract<7:0>(v19413)
  t1213 = (0x2 * extract<7:0>(v19413))
  t1214 = (0x3 * extract<7:0>(v19413))
  t1215 = (0x4 * extract<7:0>(v19413))
  t1216 = (0x5 * extract<7:0>(v19413))
  t1217 = (0x6 * extract<7:0>(v19413))
  t1218 = (0x7 * extract<7:0>(v19413))
  t1219 = (0x8 * extract<7:0>(v19413))
  t1220 = (0x9 * extract<7:0>(v19413))
  t1221 = (0xa * extract<7:0>(v19413))
  t1222 = (0xb * extract<7:0>(v19413))
  t1223 = (0xc * extract<7:0>(v19413))
  t1224 = (0xd * extract<7:0>(v19413))
  t1225 = (0xe * extract<7:0>(v19413))
  t1226 = (0xf * extract<7:0>(v19413))
  t1227 = (0x10 * extract<7:0>(v19413))
  t1228 = (0x11 * extract<7:0>(v19413))
  t1229 = (0x12 * extract<7:0>(v19413))
  t1230 = (0x13 * extract<7:0>(v19413))
  t1231 = (0x14 * extract<7:0>(v19413))
  t1232 = (0x15 * extract<7:0>(v19413))
  t1233 = (0x16 * extract<7:0>(v19413))
  t1234 = (0x17 * extract<7:0>(v19413))
  t1235 = (0x18 * extract<7:0>(v19413))
  t1236 = (0x19 * extract<7:0>(v19413))
  t1237 = (0x1a * extract<7:0>(v19413))
  t1238 = (0x1b * extract<7:0>(v19413))
  t1239 = (0x1c * extract<7:0>(v19413))
  t1240 = (0x1d * extract<7:0>(v19413))
  t1241 = (0x1e * extract<7:0>(v19413))
  t1242 = (0x1f * extract<7:0>(v19413))
  t1243 = (0x20 * extract<7:0>(v19413))
  t1244 = (0x21 * extract<7:0>(v19413))
  t1245 = (0x22 * extract<7:0>(v19413))
  t1246 = (0x23 * extract<7:0>(v19413))
  t1247 = (0x24 * extract<7:0>(v19413))
  t1248 = (0x25 * extract<7:0>(v19413))
  t1249 = (0x26 * extract<7:0>(v19413))
  t1250 = (0x27 * extract<7:0>(v19413))
  t1251 = (0x28 * extract<7:0>(v19413))
  t1252 = (0x29 * extract<7:0>(v19413))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814c6f28: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18115d424: mov rbp, rsp
    rbp = v2770;

    // 0x18115d42e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18115d43a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18115d473: sub rsi, rdx
    rsi = t1;

    // 0x18115d4d3: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x18115d504: mov rdi, rax
    rdi = v3006;

    // 0x18115d507: mov r10, rax
    r10 = v3006;

    // 0x18115d50a: xor rdi, rsi
    rdi = v3021;

    // 0x18115d511: mov rcx, rdi
    rcx = v3034;

    // 0x18115d518: mov rax, rdi
    rax = v3034;

    // 0x18115d52c: mov r9, r10
    r9 = v3025;

    // 0x18115d52f: xor r9, r8
    r9 = v3063;

    // 0x18115d536: mov rcx, r9
    rcx = v3074;

    // 0x18115d53d: mov r11, r9
    r11 = v3074;

    // 0x18115d57d: mov rsi, r10
    rsi = v3025;

    // 0x18115d580: xor rsi, rax
    rsi = v3146;

    // 0x18115d587: mov rcx, rsi
    rcx = v3168;

    // 0x18115d58e: mov rdi, rsi
    rdi = v3168;

    // 0x18115d5b6: sete r14b
    r14 = t2;

    // 0x18115d5c4: mov rsi, r10
    rsi = v3025;

    // 0x18115d5c7: xor rsi, rax
    rsi = v3238;

    // 0x18115d5ce: mov rcx, rsi
    rcx = v3249;

    // 0x18115d5d5: mov rdi, rsi
    rdi = v3249;

    // 0x18115d61b: mov rsi, rcx
    rsi = v3330;

    // 0x18115d61e: mov rdi, rcx
    rdi = v3330;

    // 0x18115d621: xor rsi, rax
    rsi = v3334;

    // 0x18115d628: mov rcx, rsi
    rcx = v3347;

    // 0x18115d62f: mov rdx, rsi
    rdx = v3347;

    // 0x18115d64a: mov rsi, rdi
    rsi = v3338;

    // 0x18115d64d: mov r8, rdi
    r8 = v3338;

    // 0x18115d650: xor rsi, rax
    rsi = v3387;

    // 0x18115d657: mov rcx, rsi
    rcx = v3400;

    // 0x18115d65e: mov r15, rsi
    r15 = v3400;

    // 0x18115d67c: xor rdi, rsi
    rdi = v3436;

    // 0x18115d683: mov rcx, rdi
    rcx = v3456;

    // 0x18115d68a: mov r10, rdi
    r10 = v3456;

    // 0x18115d691: shr r10, cl
    r10 = v3471;

    // 0x18115d6a9: mov rsi, r8
    rsi = v3391;

    // 0x18115d6ac: xor rsi, rax
    rsi = v3500;

    // 0x18115d6b3: mov rcx, rsi
    rcx = v3511;

    // 0x18115d6ba: mov r11, rsi
    r11 = v3511;

    // 0x18115d6c1: shr r11, cl
    r11 = v3526;

    // 0x18115d6f2: mov rdi, r8
    rdi = v3564;

    // 0x18115d6f5: xor rdi, rsi
    rdi = v3568;

    // 0x18115d6fc: mov rcx, rdi
    rcx = v3579;

    // 0x18115d703: mov rbx, rdi
    rbx = v3579;

    // 0x18115d722: mov rsi, r8
    rsi = v3564;

    // 0x18115d725: mov rax, r8
    rax = v3564;

    // 0x18115d728: xor rsi, r12
    rsi = v3623;

    // 0x18115d72f: mov rcx, rsi
    rcx = v3636;

    // 0x18115d736: mov r9, rsi
    r9 = v3636;

    // 0x18115d73d: shr r9, cl
    r9 = v3651;

    // 0x18115d74d: mov rdi, r8
    rdi = v3564;

    // 0x18115d757: xor rdi, rsi
    rdi = v3672;

    // 0x18115d75e: mov rcx, rdi
    rcx = v3694;

    // 0x18115d765: mov r8, rdi
    r8 = v3694;

    // 0x18115d784: xor rax, r12
    rax = v3738;

    // 0x18115d78b: mov rcx, rax
    rcx = v3747;

    // 0x18115d792: mov rdi, rax
    rdi = v3747;

    // 0x18115d847: and r14b, byte ptr [rbp - 0x138]
    r14 = t2;

    // 0x18115d858: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3547;

    // 0x18115d85f: mov rbx, rsi
    rbx = v3999;

    // 0x18115d862: xor rbx, rax
    rbx = v3997;

    // 0x18115d869: mov rcx, rbx
    rcx = v4010;

    // 0x18115d870: mov r15, rbx
    r15 = v4010;

    // 0x18115d87e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3313;

    // 0x18115d899: mov rbx, rsi
    rbx = v3999;

    // 0x18115d89c: xor rbx, rax
    rbx = v4072;

    // 0x18115d8a3: mov rcx, rbx
    rcx = v4083;

    // 0x18115d8aa: mov r14, rbx
    r14 = v4083;

    // 0x18115d8cd: mov rcx, qword ptr [rbp - 0x198]
    rcx = v2971;

    // 0x18115d901: mov rdi, rsi
    rdi = v3999;

    // 0x18115d904: mov r15, rsi
    r15 = v3999;

    // 0x18115d907: xor r15, rax
    r15 = v4201;

    // 0x18115d90e: mov rcx, r15
    rcx = v4214;

    // 0x18115d915: mov r12, r15
    r12 = v4214;

    // 0x18115d948: mov r15, rdi
    r15 = v4203;

    // 0x18115d94b: xor r15, rax
    r15 = v4277;

    // 0x18115d952: mov rcx, r15
    rcx = v4288;

    // 0x18115d959: mov r12, r15
    r12 = v4288;

    // 0x18115d986: mov rax, qword ptr [rbp - 0x1a8]
    rax = v2673;

    // 0x18115d98d: mov rax, qword ptr [rax + 0x80]
    rax = v2049;

    // 0x18115d9a5: imul rcx, rax
    rcx = t3;

    // 0x18115d9a9: mov rsi, rcx
    rsi = v4377;

    // 0x18115d9ac: mov rdi, rcx
    rdi = v4377;

    // 0x18115d9b6: shr rsi, 0x20
    rsi = t4;

    // 0x18115d9bf: mov ecx, esi
    rcx = t5;

    // 0x18115d9c1: and ecx, eax
    rcx = t6;

    // 0x18115d9c3: lea r15d, [rsi + 0x1fff9]
    r15 = t7;

    // 0x18115d9ca: and r15d, eax
    r15 = t8;

    // 0x18115d9d0: mov rax, rdi
    rax = v4383;

    // 0x18115d9d3: shr rax, 0x31
    rax = t9;

    // 0x18115d9da: adc ax, 0
    rax = t10;

    // 0x18115d9de: dec eax
    rax = t11;

    // 0x18115d9e0: shr eax, 0xe
    rax = t12;

    // 0x18115d9e3: and eax, 1
    rax = t13;

    // 0x18115d9e6: mov r15, rdi
    r15 = v4383;

    // 0x18115d9e9: shr r15, 0x3f
    r15 = t14;

    // 0x18115d9ed: mov r12d, r15d
    r12 = t15;

    // 0x18115d9f0: xor r12b, al
    r12 = t16;

    // 0x18115d9fd: mov r13, rsi
    r13 = v4396;

    // 0x18115da00: mov rdi, rsi
    rdi = v4396;

    // 0x18115da03: xor r13, rdx
    r13 = t17;

    // 0x18115da06: imul r13, rdx
    r13 = t18;

    // 0x18115da0a: mov rcx, r13
    rcx = v4515;

    // 0x18115da0d: shr rcx, 0x3c
    rcx = t19;

    // 0x18115da11: mov rsi, r13
    rsi = v4515;

    // 0x18115da14: shr rsi, 0x20
    rsi = t20;

    // 0x18115da18: shr rsi, cl
    rsi = t21;

    // 0x18115da1b: and r12b, r15b
    r12 = t22;

    // 0x18115da1e: xor r12b, al
    r12 = t23;

    // 0x18115da21: xor rsi, r13
    rsi = t24;

    // 0x18115da24: imul rsi, rdx
    rsi = t25;

    // 0x18115da32: mov r13, rdi
    r13 = v4506;

    // 0x18115da35: xor r13, rdx
    r13 = t26;

    // 0x18115da38: imul r13, rdx
    r13 = t27;

    // 0x18115da3c: mov rcx, r13
    rcx = v4580;

    // 0x18115da3f: shr rcx, 0x3c
    rcx = t28;

    // 0x18115da43: mov rax, r13
    rax = v4580;

    // 0x18115da46: shr rax, 0x20
    rax = t29;

    // 0x18115da4a: shr rax, cl
    rax = t30;

    // 0x18115da4d: xor rax, r13
    rax = t31;

    // 0x18115da50: imul rax, rdx
    rax = t32;

    // 0x18115da54: xor rax, rsi
    rax = t33;

    // 0x18115da61: mov rdx, rdi
    rdx = v4506;

    // 0x18115da6b: xor rdx, r9
    rdx = t34;

    // 0x18115da6e: imul rdx, r9
    rdx = t35;

    // 0x18115da72: mov rcx, rdx
    rcx = v4649;

    // 0x18115da75: shr rcx, 0x3c
    rcx = t36;

    // 0x18115da79: mov r13, rdx
    r13 = v4649;

    // 0x18115da7c: shr r13, 0x20
    r13 = t37;

    // 0x18115da80: shr r13, cl
    r13 = t38;

    // 0x18115da8d: xor rcx, rax
    rcx = t39;

    // 0x18115da90: xor r13, rdx
    r13 = t40;

    // 0x18115da93: imul r13, r9
    r13 = t41;

    // 0x18115da97: xor r13, rsi
    r13 = t42;

    // 0x18115daa4: xor rax, r13
    rax = t43;

    // 0x18115daa7: or rax, rcx
    rax = t44;

    // 0x18115dab4: xor rdi, rdx
    rdi = t45;

    // 0x18115dab7: imul rdi, rdx
    rdi = t46;

    // 0x18115dabb: mov rcx, rdi
    rcx = v4730;

    // 0x18115dabe: shr rcx, 0x3c
    rcx = t47;

    // 0x18115dac2: mov r13, rdi
    r13 = v4730;

    // 0x18115dac5: shr r13, 0x20
    r13 = t48;

    // 0x18115dac9: shr r13, cl
    r13 = t49;

    // 0x18115dacc: xor r13, rdi
    r13 = t50;

    // 0x18115dacf: imul r13, rdx
    r13 = t51;

    // 0x18115dad3: xor r13, rsi
    r13 = t52;

    // 0x18115dae0: xor rcx, r13
    rcx = t53;

    // 0x18115dae3: or rcx, rax
    rcx = t54;

    // 0x18115dae6: not r12b
    r12 = t55;

    // 0x18115dae9: setne al
    rax = t56;

    // 0x18115daec: and al, r12b
    rax = t57;

    // 0x18115daef: mov ecx, r15d
    rcx = t58;

    // 0x18115daf2: xor cl, al
    rcx = t59;

    // 0x18115daf4: and cl, r15b
    rcx = t60;

    // 0x18115dafa: xor cl, al
    rcx = t61;

    // 0x18115dafc: movzx ecx, cl
    rcx = t62;

    // 0x18115daff: and ecx, dword ptr [rbp - 0x80]
    rcx = t63;

    // 0x18115db0c: or eax, ecx
    rax = t63;

    // 0x18115db0e: mov rsi, qword ptr [rbp - 0x198]
    rsi = v2971;

    // 0x18115db25: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4160;

    // 0x18115db2c: or rcx, rdx
    rcx = v4883;

    // 0x18115db36: mov rdx, rax
    rdx = v4865;

    // 0x18115db39: or rdx, rcx
    rdx = v4898;

    // 0x18115db46: mov dil, byte ptr [rbp - 0x58]
    rdi = t64;

    // 0x18115db5a: or r8, qword ptr [rbp - 0x50]
    r8 = v3877;

    // 0x18115db61: or r8, qword ptr [rbp - 0x10]
    r8 = v3853;

    // 0x18115db6b: mov r10d, edi
    r10 = t65;

    // 0x18115db78: or rax, rdx
    rax = v5004;

    // 0x18115db85: imul rcx, rax
    rcx = v5018;

    // 0x18115dba6: mov rax, qword ptr [rbp - 0x1a8]
    rax = v2673;

    // 0x18115dbad: imul rdx, qword ptr [rax + 0x38]
    rdx = v2050;

    // 0x18115dbbc: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x18115dbc6: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x18115dbd1: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x18115dbdc: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x18115dbe7: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x18115dbf5: mov r8, qword ptr [rax + 0xb8]
    r8 = v2054;

    // 0x18115dbfc: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x18115dc0a: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x18115dc3f: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x18115dc43: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2872;

    // 0x18115dc55: mov r9, qword ptr [rbp - 0x190]
    r9 = v2805;

    // 0x18115dc66: mov rcx, rdi
    rcx = v5223;

    // 0x18115dc79: or r10b, sil
    r10 = t66;

    // 0x18115dc80: imul rdx, rcx
    rdx = v5237;

    // 0x18115dc84: mov r10, rcx
    r10 = v5252;

    // 0x18115dc97: mov rsi, rdi
    rsi = v5223;

    // 0x18115dcaa: imul rcx, r10
    rcx = v5289;

    // 0x18115dcbe: mov rsi, rdi
    rsi = v5223;

    // 0x18115dcd1: imul r11, r10
    r11 = v5330;

    // 0x18115dce9: mov rsi, rdi
    rsi = v5223;

    // 0x18115dcfc: imul r11, r10
    r11 = v5382;

    // 0x18115dd17: mov rsi, rdi
    rsi = v5223;

    // 0x18115dd2a: imul r11, r10
    r11 = v5434;

    // 0x18115dd45: mov rsi, rdi
    rsi = v5223;

    // 0x18115dd58: mov rsi, r10
    rsi = v5258;

    // 0x18115dd5b: imul r11, r10
    r11 = v5486;

    // 0x18115dd76: mov r10, r9
    r10 = v5214;

    // 0x18115dd8a: mov rax, rdi
    rax = v5223;

    // 0x18115dd8d: mov r9, rdi
    r9 = v5223;

    // 0x18115dd90: sub rax, r8
    rax = t67;

    // 0x18115dd93: imul rax, rsi
    rax = v5555;

    // 0x18115dd9e: mov r14, rsi
    r14 = v5494;

    // 0x18115dda6: mov eax, r8d
    rax = t68;

    // 0x18115dda9: and eax, edi
    rax = t69;

    // 0x18115ddab: mov r11d, eax
    r11 = t69;

    // 0x18115ddb1: lea eax, [r8 + 8]
    rax = t70;

    // 0x18115ddb5: and eax, edi
    rax = t71;

    // 0x18115ddb7: mov rsi, r8
    rsi = v5122;

    // 0x18115ddba: mov r13, r8
    r13 = v5122;

    // 0x18115ddbd: shr rsi, 0x19
    rsi = t72;

    // 0x18115ddc1: mov ebx, esi
    rbx = t73;

    // 0x18115ddc3: and ebx, edi
    rbx = t74;

    // 0x18115ddd1: mov r8d, esi
    r8 = t75;

    // 0x18115ddd4: mov r11, rsi
    r11 = v5617;

    // 0x18115ddde: adc r8d, 0
    r8 = t76;

    // 0x18115ddef: mov edx, r8d
    rdx = t76;

    // 0x18115ddf2: shl r8, 0x19
    r8 = t77;

    // 0x18115ddf6: or r8, rax
    r8 = t78;

    // 0x18115ddf9: mov r12, r8
    r12 = v5690;

    // 0x18115ddfc: and edx, r15d
    rdx = t79;

    // 0x18115ddff: mov rsi, r13
    rsi = v5615;

    // 0x18115de06: shr rsi, 0x32
    rsi = t80;

    // 0x18115de0c: mov eax, esi
    rax = t81;

    // 0x18115de0e: mov rbx, rsi
    rbx = v5720;

    // 0x18115de15: adc ax, 0
    rax = t82;

    // 0x18115de27: movzx eax, ax
    rax = t83;

    // 0x18115de2a: shl rax, 0x32
    rax = t84;

    // 0x18115de38: and r12, rsi
    r12 = t85;

    // 0x18115de3b: or r12, rax
    r12 = t86;

    // 0x18115de45: mov rax, r9
    rax = v5553;

    // 0x18115de48: sub rax, r12
    rax = t87;

    // 0x18115de4b: imul rax, r14
    rax = v5803;

    // 0x18115de70: lea eax, [r13 + 0xc]
    rax = t88;

    // 0x18115de74: and eax, r15d
    rax = t89;

    // 0x18115de7c: setb cl
    rcx = t90;

    // 0x18115de7f: lea edx, [rcx + r11]
    rdx = t91;

    // 0x18115de83: mov r10, rdx
    r10 = v5890;

    // 0x18115de86: shl r10, 0x19
    r10 = t92;

    // 0x18115de8a: or r10, rax
    r10 = t93;

    // 0x18115de95: sete al
    rax = t94;

    // 0x18115de98: and eax, ecx
    rax = t95;

    // 0x18115de9a: add eax, ebx
    rax = t96;

    // 0x18115de9c: shl rax, 0x32
    rax = t97;

    // 0x18115dea0: and r10, rsi
    r10 = t98;

    // 0x18115dea3: or r10, rax
    r10 = t99;

    // 0x18115dea6: mov rsi, r10
    rsi = v5955;

    // 0x18115dead: mov rax, r8
    rax = v5761;

    // 0x18115deba: mov rdx, r8
    rdx = v5761;

    // 0x18115debd: mov r8, rdi
    r8 = v5679;

    // 0x18115dedd: sub r9, rsi
    r9 = t100;

    // 0x18115dee0: imul r9, r14
    r9 = v6039;

    // 0x18115dfaa: mov rax, qword ptr [rbp - 0x68]
    rax = v5988;

    // 0x18115dfb5: mov rax, qword ptr [rbp - 0x130]
    rax = v5679;

    // 0x18115e050: mov r8, qword ptr [rbp - 0x48]
    r8 = v5342;

    // 0x18115e062: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5394;

    // 0x18115e07e: mov r9, qword ptr [rbp - 0x200]
    r9 = v5446;

    // 0x18115e09a: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v5500;

    // 0x18115e0e0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5615;

    // 0x18115e0e4: lea eax, [rdi + 0x10]
    rax = t101;

    // 0x18115e0ec: and eax, esi
    rax = t102;

    // 0x18115e0f1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5617;

    // 0x18115e0f8: mov edx, ecx
    rdx = t103;

    // 0x18115e0fa: adc edx, 0
    rdx = t104;

    // 0x18115e0fd: mov ecx, edx
    rcx = t104;

    // 0x18115e0ff: shl rdx, 0x19
    rdx = t105;

    // 0x18115e103: or rdx, rax
    rdx = t106;

    // 0x18115e106: and ecx, esi
    rcx = t107;

    // 0x18115e10b: mov rax, qword ptr [rbp - 0x78]
    rax = v5720;

    // 0x18115e10f: adc ax, 0
    rax = t108;

    // 0x18115e113: movzx eax, ax
    rax = t109;

    // 0x18115e116: shl rax, 0x32
    rax = t110;

    // 0x18115e124: and rdx, rcx
    rdx = t111;

    // 0x18115e127: or rdx, rax
    rdx = t112;

    // 0x18115e12a: mov r14, rdx
    r14 = v6868;

    // 0x18115e134: mov eax, edi
    rax = t113;

    // 0x18115e136: shr eax, 2
    rax = t114;

    // 0x18115e13e: and eax, edx
    rax = t115;

    // 0x18115e140: imul r9d, eax, 0xf6f
    r9 = t116;

    // 0x18115e147: mov r10, rax
    r10 = v6902;

    // 0x18115e14a: mov ecx, r9d
    rcx = t116;

    // 0x18115e14d: shl ecx, 0xc
    rcx = t117;

    // 0x18115e150: mov eax, edi
    rax = t118;

    // 0x18115e152: shr eax, 0xe
    rax = t119;

    // 0x18115e155: and eax, edx
    rax = t120;

    // 0x18115e157: imul esi, eax, 0xf59
    rsi = t121;

    // 0x18115e15d: mov ebx, eax
    rbx = t120;

    // 0x18115e165: mov edx, esi
    rdx = t121;

    // 0x18115e167: shl edx, 0xc
    rdx = t122;

    // 0x18115e16a: imul eax, r10d, 0xf59
    rax = t123;

    // 0x18115e177: add edx, eax
    rdx = t124;

    // 0x18115e179: mov eax, edx
    rax = t124;

    // 0x18115e17b: add edx, ecx
    rdx = t125;

    // 0x18115e17d: mov rdi, rdx
    rdi = v6993;

    // 0x18115e187: lea ecx, [r11 + rdi]
    rcx = t125;

    // 0x18115e192: mov r8d, ecx
    r8 = t125;

    // 0x18115e195: sub ecx, edx
    rcx = t125;

    // 0x18115e19e: sub rdx, r14
    rdx = t126;

    // 0x18115e1a1: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v7045;

    // 0x18115e1c6: and eax, r12d
    rax = t127;

    // 0x18115e1c9: mov r13d, edi
    r13 = t125;

    // 0x18115e1cc: and r13d, r12d
    r13 = t128;

    // 0x18115e1cf: and r8d, r14d
    r8 = t129;

    // 0x18115e1d8: mov edi, ecx
    rdi = t125;

    // 0x18115e1da: and edi, r12d
    rdi = t130;

    // 0x18115e1dd: add edi, edi
    rdi = t131;

    // 0x18115e1df: add r12d, ecx
    r12 = t132;

    // 0x18115e1e2: neg edi
    rdi = t133;

    // 0x18115e1e4: lea edx, [rcx + rdi]
    rdx = t134;

    // 0x18115e1e7: add edx, 0x20ce
    rdx = t135;

    // 0x18115e1ed: mov r14d, ecx
    r14 = t125;

    // 0x18115e1f5: and r14d, ecx
    r14 = t136;

    // 0x18115e1f8: and r12d, ecx
    r12 = t137;

    // 0x18115e1fb: and edx, ecx
    rdx = t138;

    // 0x18115e21a: seta r11b
    r11 = t139;

    // 0x18115e21e: add edx, r11d
    rdx = t140;

    // 0x18115e231: mov r15, qword ptr [rbp - 0x10]
    r15 = v5615;

    // 0x18115e235: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5532;

    // 0x18115e239: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v5563;

    // 0x18115e24b: lea r8d, [r10 + r10*8]
    r8 = t141;

    // 0x18115e24f: lea r8d, [r10 + r8*2]
    r8 = t142;

    // 0x18115e253: imul r10d, ebx, 0xf6f
    r10 = t143;

    // 0x18115e25a: add r10d, r8d
    r10 = t144;

    // 0x18115e25d: mov ecx, r13d
    rcx = t128;

    // 0x18115e260: mov r8d, r13d
    r8 = t128;

    // 0x18115e263: shr r8d, 0xf
    r8 = t145;

    // 0x18115e267: shr esi, 0xc
    rsi = t146;

    // 0x18115e26a: shr r9d, 0xc
    r9 = t147;

    // 0x18115e26e: shr r15, 0x1a
    r15 = t148;

    // 0x18115e277: and r15d, ebx
    r15 = t149;

    // 0x18115e281: imul r15d, r15d, 0xf59
    r15 = t150;

    // 0x18115e291: seta r13b
    r13 = t151;

    // 0x18115e295: add r15d, r10d
    r15 = t152;

    // 0x18115e298: mov ebx, r9d
    rbx = t147;

    // 0x18115e29b: add ebx, esi
    rbx = t153;

    // 0x18115e29d: add ebx, r15d
    rbx = t154;

    // 0x18115e2a0: mov esi, ecx
    rsi = t128;

    // 0x18115e2aa: adc ebx, r13d
    rbx = t155;

    // 0x18115e2ad: mov ecx, ebx
    rcx = t155;

    // 0x18115e2af: shl ecx, 9
    rcx = t156;

    // 0x18115e2b2: or ecx, r8d
    rcx = t157;

    // 0x18115e2b5: shr esi, 0xe
    rsi = t158;

    // 0x18115e2b8: mov r8d, ebx
    r8 = t155;

    // 0x18115e2bb: shl r8d, 0xa
    r8 = t159;

    // 0x18115e2bf: or r8d, esi
    r8 = t160;

    // 0x18115e2c2: mov rax, qword ptr [rbp - 0x50]
    rax = v6613;

    // 0x18115e2d1: mov r10d, ecx
    r10 = t157;

    // 0x18115e2d4: sub r10d, r8d
    r10 = t157;

    // 0x18115e2d7: lea r9d, [r10 + rdx]
    r9 = t161;

    // 0x18115e2db: mov esi, r9d
    rsi = t161;

    // 0x18115e2e3: and esi, edi
    rsi = t162;

    // 0x18115e2e9: adc r10w, dx
    r10 = t163;

    // 0x18115e2f0: mov edi, dword ptr [rbp - 0x90]
    rdi = t138;

    // 0x18115e2fa: seta r14b
    r14 = t164;

    // 0x18115e2fe: add r9d, r9d
    r9 = t165;

    // 0x18115e301: and r9d, 0x3798
    r9 = t166;

    // 0x18115e308: add r10d, 0x5bcc
    r10 = t167;

    // 0x18115e30f: mov r12d, r10d
    r12 = t167;

    // 0x18115e312: sub r10d, r14d
    r10 = t168;

    // 0x18115e315: sub r10d, r9d
    r10 = t169;

    // 0x18115e318: mov r15d, r10d
    r15 = t169;

    // 0x18115e31b: shl r10d, 0xf
    r10 = t170;

    // 0x18115e31f: or r10d, edi
    r10 = t171;

    // 0x18115e32c: mov edi, ebx
    rdi = t155;

    // 0x18115e32e: shr edi, 6
    rdi = t172;

    // 0x18115e331: add dil, r13b
    rdi = t173;

    // 0x18115e33b: shr ebx, 5
    rbx = t174;

    // 0x18115e341: sub dil, bl
    rdi = t173;

    // 0x18115e349: and r12d, eax
    r12 = t175;

    // 0x18115e34c: and r15d, eax
    r15 = t176;

    // 0x18115e34f: add edx, ecx
    rdx = t177;

    // 0x18115e351: and edx, eax
    rdx = t178;

    // 0x18115e360: seta bl
    rbx = t179;

    // 0x18115e363: add ecx, r11d
    rcx = t180;

    // 0x18115e36c: sete al
    rax = t181;

    // 0x18115e36f: and r11b, al
    r11 = t182;

    // 0x18115e372: or r11b, bl
    r11 = t183;

    // 0x18115e375: add r11b, dil
    r11 = t184;

    // 0x18115e37b: seta al
    rax = t185;

    // 0x18115e385: sete cl
    rcx = t186;

    // 0x18115e390: or dl, al
    rdx = t187;

    // 0x18115e392: sub r11b, dl
    r11 = t188;

    // 0x18115e395: mov eax, esi
    rax = t162;

    // 0x18115e397: shr eax, 0xe
    rax = t189;

    // 0x18115e39a: lea ecx, [r11 + r11]
    rcx = t190;

    // 0x18115e39e: or cl, al
    rcx = t191;

    // 0x18115e3a4: seta al
    rax = t192;

    // 0x18115e3a7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5783;

    // 0x18115e3ae: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5811;

    // 0x18115e3be: or r9d, r14d
    r9 = t193;

    // 0x18115e3c1: neg r9d
    r9 = t194;

    // 0x18115e3cb: sete dl
    rdx = t195;

    // 0x18115e3ce: and r14b, dl
    r14 = t196;

    // 0x18115e3d1: or r14b, al
    r14 = t197;

    // 0x18115e3d4: add r14b, cl
    r14 = t198;

    // 0x18115e3db: adc r11b, 0
    r11 = t199;

    // 0x18115e3df: sub r11b, r14b
    r11 = t200;

    // 0x18115e3e2: inc r11b
    r11 = t201;

    // 0x18115e3e5: movzx eax, r11b
    rax = t202;

    // 0x18115e3e9: shl eax, 0x1e
    rax = t203;

    // 0x18115e3f1: and r10d, ecx
    r10 = t204;

    // 0x18115e3f4: or r10d, eax
    r10 = t205;

    // 0x18115e3f7: mov rax, qword ptr [rbp - 0x10]
    rax = v5615;

    // 0x18115e3fb: add eax, 0x14
    rax = t206;

    // 0x18115e403: and eax, esi
    rax = t207;

    // 0x18115e408: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5617;

    // 0x18115e40f: mov edx, ecx
    rdx = t208;

    // 0x18115e411: adc edx, 0
    rdx = t209;

    // 0x18115e414: mov ecx, edx
    rcx = t209;

    // 0x18115e416: shl rdx, 0x19
    rdx = t210;

    // 0x18115e41a: or rdx, rax
    rdx = t211;

    // 0x18115e41d: and ecx, esi
    rcx = t212;

    // 0x18115e422: mov rax, qword ptr [rbp - 0x78]
    rax = v5720;

    // 0x18115e426: adc ax, 0
    rax = t213;

    // 0x18115e42a: movzx eax, ax
    rax = t214;

    // 0x18115e42d: shl rax, 0x32
    rax = t215;

    // 0x18115e43b: and rdx, rcx
    rdx = t216;

    // 0x18115e43e: or rdx, rax
    rdx = t217;

    // 0x18115e441: mov rsi, rdx
    rsi = v8107;

    // 0x18115e44b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6636;

    // 0x18115e455: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6619;

    // 0x18115e462: mov rbx, rdx
    rbx = v8131;

    // 0x18115e465: mov rdx, rcx
    rdx = v8127;

    // 0x18115e477: sub rcx, rsi
    rcx = t218;

    // 0x18115e47a: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v8166;

    // 0x18115e48b: mov r8, rdx
    r8 = v8144;

    // 0x18115e566: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6636;

    // 0x18115e578: mov r9, qword ptr [rbp - 0x88]
    r9 = v6619;

    // 0x18115e5de: mov r9, qword ptr [rbp - 0x20]
    r9 = v5955;

    // 0x18115e5e2: mov r12, qword ptr [rbp - 0x110]
    r12 = v6047;

    // 0x18115e652: mov rax, qword ptr [rbp - 0x10]
    rax = v5615;

    // 0x18115e656: add eax, 0x18
    rax = t219;

    // 0x18115e65e: and eax, edx
    rax = t220;

    // 0x18115e663: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5617;

    // 0x18115e66a: mov esi, ecx
    rsi = t221;

    // 0x18115e66c: adc esi, 0
    rsi = t222;

    // 0x18115e66f: mov ecx, esi
    rcx = t222;

    // 0x18115e671: shl rsi, 0x19
    rsi = t223;

    // 0x18115e675: or rsi, rax
    rsi = t224;

    // 0x18115e678: and ecx, edx
    rcx = t225;

    // 0x18115e67d: mov rax, qword ptr [rbp - 0x78]
    rax = v5720;

    // 0x18115e681: adc ax, 0
    rax = t226;

    // 0x18115e685: movzx eax, ax
    rax = t227;

    // 0x18115e688: shl rax, 0x32
    rax = t228;

    // 0x18115e696: and rsi, rcx
    rsi = t229;

    // 0x18115e699: or rsi, rax
    rsi = t230;

    // 0x18115e6aa: sub rax, rsi
    rax = t231;

    // 0x18115e6ad: imul rax, qword ptr [rbp - 0xb0]
    rax = v8974;

    // 0x18115e6bc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5176;

    // 0x18115e6d3: mov rsi, rax
    rsi = v9010;

    // 0x18115e708: mov rax, qword ptr [rbp - 0x48]
    rax = v6653;

    // 0x18115e716: mov r15, rax
    r15 = v9106;

    // 0x18115e78e: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6868;

    // 0x18115e795: mov r8, qword ptr [rbp - 0x100]
    r8 = v7053;

    // 0x18115e7ea: mov r8, qword ptr [rbp - 0x70]
    r8 = v5176;

    // 0x18115e834: mov r13, qword ptr [rbp - 0x48]
    r13 = v6653;

    // 0x18115e86f: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9347;

    // 0x18115e912: mov rax, qword ptr [rbp - 0x60]
    rax = v9347;

    // 0x18115e92e: mov rax, qword ptr [rbp - 0xf8]
    rax = v8107;

    // 0x18115e935: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8174;

    // 0x18115e954: sete sil
    rsi = t232;

    // 0x18115e9b9: mov r9, qword ptr [rbp - 0x190]
    r9 = v2805;

    // 0x18115e9c3: mov rax, qword ptr [rbp - 0x10]
    rax = v5615;

    // 0x18115e9c7: add eax, 0x1c
    rax = t233;

    // 0x18115e9cf: and eax, ecx
    rax = t234;

    // 0x18115e9d6: setb cl
    rcx = t235;

    // 0x18115e9d9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5617;

    // 0x18115e9e0: add esi, ecx
    rsi = t236;

    // 0x18115e9e2: mov rdx, rsi
    rdx = v10147;

    // 0x18115e9e5: shl rdx, 0x19
    rdx = t237;

    // 0x18115e9e9: or rdx, rax
    rdx = t238;

    // 0x18115e9f4: sete al
    rax = t239;

    // 0x18115e9f7: and eax, ecx
    rax = t240;

    // 0x18115e9f9: add eax, dword ptr [rbp - 0x78]
    rax = t241;

    // 0x18115ea06: and rdx, rcx
    rdx = t242;

    // 0x18115ea16: mov rsi, rcx
    rsi = v10215;

    // 0x18115ea19: mov r8, qword ptr [rbp - 0x38]
    r8 = v2792;

    // 0x18115ea1d: sub rsi, r8
    rsi = t243;

    // 0x18115ea20: add rsi, rdx
    rsi = t244;

    // 0x18115ea23: shl rax, 0x32
    rax = t245;

    // 0x18115ea27: add rsi, rax
    rsi = t246;

    // 0x18115ea2a: add rcx, qword ptr [rbp - 0x1e0]
    rcx = t247;

    // 0x18115ea31: mov r14, qword ptr [rbp - 0x248]
    r14 = v2838;

    // 0x18115ea3c: sub rcx, rsi
    rcx = v10258;

    // 0x18115ea3f: mov rax, r10
    rax = v10099;

    // 0x18115ea42: add rax, r8
    rax = t248;

    // 0x18115ea45: add rax, rsi
    rax = v10282;

    // 0x18115ea48: mov r10, qword ptr [rbp - 0x198]
    r10 = v2971;

    // 0x18115ea53: add rax, rcx
    rax = v10290;

    // 0x18115ea77: mov r12, r9
    r12 = v10097;

    // 0x18115ea9b: add rcx, rdx
    rcx = v10371;

    // 0x18115eaaf: mov rcx, qword ptr [rbp - 0x208]
    rcx = v2984;

    // 0x18115eac1: add rdx, rax
    rdx = v10402;

    // 0x18115eac4: imul rdx, qword ptr [rbp - 0x80]
    rdx = v10404;

    // 0x18115eac9: mov r8, rdx
    r8 = v10412;

    // 0x18115ead6: mov rdx, rcx
    rdx = v10396;

    // 0x18115ead9: mov r15, rcx
    r15 = v10396;

    // 0x18115eadc: xor rdx, rax
    rdx = v10418;

    // 0x18115eae3: mov rcx, rdx
    rcx = v10431;

    // 0x18115eaea: mov rdi, rdx
    rdi = v10431;

    // 0x18115eaf4: mov r11, qword ptr [rbp - 0x98]
    r11 = v3025;

    // 0x18115eafb: mov rcx, r11
    rcx = v10460;

    // 0x18115eb0b: mov r13, r8
    r13 = v10474;

    // 0x18115eb1f: mov rdx, r15
    rdx = v10422;

    // 0x18115eb22: xor rdx, rax
    rdx = v10495;

    // 0x18115eb29: mov rcx, rdx
    rcx = v10506;

    // 0x18115eb30: mov rbx, rdx
    rbx = v10506;

    // 0x18115eb44: mov r8, r15
    r8 = v10422;

    // 0x18115eb47: xor r8, rsi
    r8 = v10535;

    // 0x18115eb4e: mov rcx, r8
    rcx = v10546;

    // 0x18115eb55: mov r9, r8
    r9 = v10546;

    // 0x18115eb87: mov rsi, r15
    rsi = v10422;

    // 0x18115eb8a: xor rsi, rax
    rsi = v10613;

    // 0x18115eb91: mov rcx, rsi
    rcx = v10624;

    // 0x18115eb98: mov r8, rsi
    r8 = v10624;

    // 0x18115ebed: mov rsi, r15
    rsi = v10422;

    // 0x18115ebf0: xor rsi, rdx
    rsi = v10739;

    // 0x18115ebf7: mov rcx, rsi
    rcx = v10750;

    // 0x18115ebfe: mov r9, rsi
    r9 = v10750;

    // 0x18115ec29: mov rdi, rcx
    rdi = v10811;

    // 0x18115ec3d: mov rsi, qword ptr [rbp - 0x258]
    rsi = v3338;

    // 0x18115ec44: xor rsi, rax
    rsi = v10831;

    // 0x18115ec4b: mov rcx, rsi
    rcx = v10842;

    // 0x18115ec52: mov rdx, rsi
    rdx = v10842;

    // 0x18115ec82: sub rsi, r8
    rsi = v10913;

    // 0x18115ec89: add rsi, r8
    rsi = v10889;

    // 0x18115ec8c: sub rdx, rsi
    rdx = v10882;

    // 0x18115ec99: mov r10, qword ptr [rbp - 0x160]
    r10 = v3564;

    // 0x18115eca0: mov r8, r10
    r8 = v10945;

    // 0x18115eca3: xor r8, rdi
    r8 = v10943;

    // 0x18115ecaa: mov rcx, r8
    rcx = v10956;

    // 0x18115ecb1: mov r9, r8
    r9 = v10956;

    // 0x18115ecfa: add rax, rsi
    rax = v10927;

    // 0x18115ecfd: mov rcx, r9
    rcx = v11006;

    // 0x18115ed00: sub rcx, rax
    rcx = v11072;

    // 0x18115ed1a: mov rdi, r11
    rdi = v10460;

    // 0x18115ed1d: xor rdi, rsi
    rdi = v11092;

    // 0x18115ed24: mov rcx, rdi
    rcx = v11103;

    // 0x18115ed2b: mov r8, rdi
    r8 = v11103;

    // 0x18115ed61: mov rcx, r8
    rcx = v11143;

    // 0x18115ed64: sub rcx, rax
    rcx = v11201;

    // 0x18115ed6b: sub rcx, rdx
    rcx = v11203;

    // 0x18115ed78: sub rdx, rsi
    rdx = v11221;

    // 0x18115ed80: sub rcx, rdx
    rcx = v11213;

    // 0x18115ed98: sub rcx, rdi
    rcx = v11235;

    // 0x18115eda8: add rsi, qword ptr [rbp - 0x250]
    rsi = v5057;

    // 0x18115edaf: add rsi, rdx
    rsi = v11275;

    // 0x18115edb2: add rsi, rdi
    rsi = v11283;

    // 0x18115edc2: mov r9, rcx
    r9 = v11301;

    // 0x18115edd7: mov r8, r10
    r8 = v10945;

    // 0x18115edda: mov rdi, r10
    rdi = v10945;

    // 0x18115eddd: xor rdi, rdx
    rdi = v11315;

    // 0x18115ede4: mov rcx, rdi
    rcx = v11328;

    // 0x18115edeb: mov rsi, rdi
    rsi = v11328;

    // 0x18115edf5: add r9, rax
    r9 = v11309;

    // 0x18115ee09: xor r8, rax
    r8 = v11376;

    // 0x18115ee10: mov rcx, r8
    rcx = v11385;

    // 0x18115ee17: mov r9, r8
    r9 = v11385;

    // 0x18115ee53: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6020;

    // 0x18115ee6a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v5679;

    // 0x18115ee8f: mov r11, rdi
    r11 = v11549;

    // 0x18115ee92: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5988;

    // 0x18115eed2: mov rax, qword ptr [rbp - 0x90]
    rax = v8954;

    // 0x18115eed9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8982;

    // 0x18115eeea: mov r13, r11
    r13 = v11556;

    // 0x18115ef0d: mov rdi, rcx
    rdi = v11465;

    // 0x18115ef17: mov rax, rcx
    rax = v11465;

    // 0x18115ef99: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v11465;

    // 0x18115efa0: mov rax, r13
    rax = v11943;

    // 0x18115efe3: mov rcx, r13
    rcx = v11943;

    // 0x18115f035: or r15, r14
    r15 = v12196;

    // 0x18115f046: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5070;

    // 0x18115f04d: sub rax, rcx
    rax = t249;

    // 0x18115f050: mov r11, qword ptr [rbp - 0x78]
    r11 = v11179;

    // 0x18115f062: mov rdx, rcx
    rdx = v12216;

    // 0x18115f065: imul rdx, rsi
    rdx = t250;

    // 0x18115f069: sub rdx, rax
    rdx = v12236;

    // 0x18115f06c: add rax, rcx
    rax = v12216;

    // 0x18115f077: add rdx, rax
    rdx = v12248;

    // 0x18115f081: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x18115f085: mov rax, rdx
    rax = v12279;

    // 0x18115f088: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4377;

    // 0x18115f08f: or rax, r12
    rax = t251;

    // 0x18115f092: lea rsi, [rdx + r12]
    rsi = t252;

    // 0x18115f096: mov r15, rdx
    r15 = v12279;

    // 0x18115f099: mov rdx, rsi
    rdx = v12292;

    // 0x18115f09c: sub rsi, rax
    rsi = t253;

    // 0x18115f09f: mov rdi, rsi
    rdi = v12298;

    // 0x18115f0a2: lea ecx, [r12 + 1]
    rcx = t254;

    // 0x18115f0a7: lea r10, [rsi + rcx]
    r10 = t255;

    // 0x18115f0ab: and esi, ecx
    rsi = t256;

    // 0x18115f0ad: mov r9, r10
    r9 = v12311;

    // 0x18115f0b0: sub r10, rsi
    r10 = t257;

    // 0x18115f0be: mov rax, qword ptr [rbp - 0x118]
    rax = v5137;

    // 0x18115f0c5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5096;

    // 0x18115f0cc: sub r14, rax
    r14 = t258;

    // 0x18115f0d6: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v10811;

    // 0x18115f0dd: mov r8, qword ptr [rbp - 0x60]
    r8 = v10895;

    // 0x18115f0e1: or rbx, r8
    rbx = v12376;

    // 0x18115f0eb: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11042;

    // 0x18115f0ef: or rsi, r11
    rsi = v12226;

    // 0x18115f0f6: mov r11, rsi
    r11 = v12398;

    // 0x18115f0f9: or r11, rbx
    r11 = v12378;

    // 0x18115f10a: mov rbx, r15
    rbx = v12294;

    // 0x18115f10d: mov r14, r15
    r14 = v12294;

    // 0x18115f110: and r14, rsi
    r14 = t259;

    // 0x18115f113: and rdx, rsi
    rdx = t260;

    // 0x18115f116: and rdi, rsi
    rdi = t261;

    // 0x18115f119: and r9, rsi
    r9 = t262;

    // 0x18115f11c: shr rbx, 0x2a
    rbx = t263;

    // 0x18115f120: mov r15, r12
    r15 = v12283;

    // 0x18115f123: shr r15, 0x2a
    r15 = t264;

    // 0x18115f127: mov r12d, ebx
    r12 = t265;

    // 0x18115f12a: or r12d, r15d
    r12 = t266;

    // 0x18115f133: seta r13b
    r13 = t267;

    // 0x18115f13d: seta r14b
    r14 = t268;

    // 0x18115f141: and r10, rsi
    r10 = t269;

    // 0x18115f147: adc r14d, r12d
    r14 = t270;

    // 0x18115f14a: add ebx, r15d
    rbx = t271;

    // 0x18115f150: adc ebx, r13d
    rbx = t272;

    // 0x18115f153: sub ebx, r14d
    rbx = t273;

    // 0x18115f156: shl rbx, 0x2a
    rbx = t274;

    // 0x18115f15a: lea rdx, [r11 + rax]
    rdx = v12351;

    // 0x18115f15e: sub r10, rdx
    r10 = t275;

    // 0x18115f161: add r10, rbx
    r10 = t276;

    // 0x18115f169: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v4506;

    // 0x18115f170: inc r9
    r9 = t277;

    // 0x18115f173: mov rax, r9
    rax = v12614;

    // 0x18115f176: shl rax, 0x20
    rax = t278;

    // 0x18115f17a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4377;

    // 0x18115f181: mov edi, r15d
    rdi = t279;

    // 0x18115f184: or rax, rdi
    rax = t280;

    // 0x18115f187: shr r9d, 0xa
    r9 = t281;

    // 0x18115f18b: and rax, rsi
    rax = t282;

    // 0x18115f191: adc r9d, 0
    r9 = t283;

    // 0x18115f19f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v10304;

    // 0x18115f1a6: mov r14, qword ptr [rbp - 0x148]
    r14 = v10375;

    // 0x18115f1b1: shl r9, 0x2a
    r9 = t284;

    // 0x18115f1b5: sub rax, rdx
    rax = t285;

    // 0x18115f1b8: add rax, r9
    rax = t286;

    // 0x18115f1bb: add rdx, r10
    rdx = v12590;

    // 0x18115f1be: sub rax, r10
    rax = v12706;

    // 0x18115f1c1: add r10, r11
    r10 = v12425;

    // 0x18115f1c4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v12355;

    // 0x18115f1cb: sub rdi, r10
    rdi = v12738;

    // 0x18115f1d6: add rdx, rax
    rdx = v12714;

    // 0x18115f1d9: sub rdi, rax
    rdi = v12740;

    // 0x18115f1e4: add rdi, rdx
    rdi = v12752;

    // 0x18115f1f8: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v5109;

    // 0x18115f1ff: sub rax, rdx
    rax = t287;

    // 0x18115f206: mov rcx, r8
    rcx = v12376;

    // 0x18115f209: add rax, rdx
    rax = v12793;

    // 0x18115f216: imul rdx, qword ptr [rbp - 0x1e8]
    rdx = t288;

    // 0x18115f23d: sub rdx, rax
    rdx = t289;

    // 0x18115f245: sub r9, rax
    r9 = t290;

    // 0x18115f248: sub r9, rdx
    r9 = v12850;

    // 0x18115f255: add rdi, r9
    rdi = t291;

    // 0x18115f258: mov r9, r15
    r9 = v12630;

    // 0x18115f25b: mov rsi, r15
    rsi = v12630;

    // 0x18115f25e: sub r9, rax
    r9 = t292;

    // 0x18115f261: add rax, rdx
    rax = v12809;

    // 0x18115f264: sub r9, rdx
    r9 = v12880;

    // 0x18115f26c: add rax, rdi
    rax = v12888;

    // 0x18115f26f: sub r9, rdi
    r9 = v12896;

    // 0x18115f272: mov r8, qword ptr [rbp - 0x178]
    r8 = v4918;

    // 0x18115f27d: add r9, rax
    r9 = v12908;

    // 0x18115f296: imul rdx, qword ptr [rbp - 0x120]
    rdx = t293;

    // 0x18115f29e: mov r11d, edx
    r11 = t294;

    // 0x18115f2a6: and r11d, ebx
    r11 = t295;

    // 0x18115f2a9: shl r11d, 3
    r11 = t296;

    // 0x18115f2ad: mov edi, edx
    rdi = t297;

    // 0x18115f2af: and edi, 0x1ff000
    rdi = t298;

    // 0x18115f2b5: lea edi, [r11 + rdi*8]
    rdi = t299;

    // 0x18115f2b9: mov r9, rdx
    r9 = v12953;

    // 0x18115f2bc: shr r9, 0x18
    r9 = t300;

    // 0x18115f2c0: mov r10d, r9d
    r10 = t301;

    // 0x18115f2c3: and r10d, ebx
    r10 = t302;

    // 0x18115f2cc: shl r10d, 3
    r10 = t303;

    // 0x18115f2d0: mov ebx, r9d
    rbx = t304;

    // 0x18115f2d3: and ebx, 0xfffff000
    rbx = t305;

    // 0x18115f2d9: lea ebx, [r10 + rbx*8]
    rbx = t306;

    // 0x18115f2dd: mov r14d, edx
    r14 = t307;

    // 0x18115f2e0: shr r14d, 0x15
    r14 = t308;

    // 0x18115f2e4: and r14d, 7
    r14 = t309;

    // 0x18115f2e8: or r14d, ebx
    r14 = t310;

    // 0x18115f2eb: and ebx, 0xfffff8
    rbx = t311;

    // 0x18115f2f4: adc r14d, 0
    r14 = t312;

    // 0x18115f2f8: mov r11d, r14d
    r11 = t312;

    // 0x18115f2fb: shl r14, 0x18
    r14 = t313;

    // 0x18115f2ff: or rdi, r14
    rdi = t314;

    // 0x18115f308: and r11d, r14d
    r11 = t315;

    // 0x18115f30b: shr rdx, 0x30
    rdx = t316;

    // 0x18115f30f: mov r14d, edx
    r14 = t317;

    // 0x18115f312: and r14d, r15d
    r14 = t318;

    // 0x18115f315: shr r9d, 0x15
    r9 = t319;

    // 0x18115f319: and r9d, 7
    r9 = t320;

    // 0x18115f31d: and edx, 0x1000
    rdx = t321;

    // 0x18115f329: seta r15b
    r15 = t322;

    // 0x18115f330: lea r9d, [r9 + r14*8]
    r9 = t323;

    // 0x18115f334: lea edx, [r9 + rdx*8]
    rdx = t324;

    // 0x18115f338: adc r15d, edx
    r15 = t325;

    // 0x18115f345: and rdx, rdi
    rdx = t326;

    // 0x18115f348: shl r15, 0x30
    r15 = t327;

    // 0x18115f34c: or rdx, r15
    rdx = t328;

    // 0x18115f359: imul rdi, rdx
    rdi = t329;

    // 0x18115f35d: mov r9, qword ptr [rbp - 0x128]
    r9 = v3547;

    // 0x18115f364: sub rdi, r9
    rdi = v13221;

    // 0x18115f367: mov r14, rcx
    r14 = v12807;

    // 0x18115f37c: sub rdx, rdi
    rdx = v13243;

    // 0x18115f384: add rdx, rdi
    rdx = v13237;

    // 0x18115f387: add r9, rdx
    r9 = v13259;

    // 0x18115f391: add rdx, r9
    rdx = v13267;

    // 0x18115f3a8: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t330;

    // 0x18115f3b0: mov r8, rsi
    r8 = v12878;

    // 0x18115f3b3: shr rsi, 0x11
    rsi = t331;

    // 0x18115f3c1: and rdx, rsi
    rdx = t332;

    // 0x18115f3ce: and rdi, rsi
    rdi = t333;

    // 0x18115f3d1: mov r10, qword ptr [rbp - 0x98]
    r10 = v3025;

    // 0x18115f3d8: mov r15, qword ptr [rbp - 0x10]
    r15 = v5615;

    // 0x18115f3dc: sub r10, r15
    r10 = t334;

    // 0x18115f3df: mov r13, qword ptr [rbp - 0x30]
    r13 = v4883;

    // 0x18115f3e7: mov rsi, rcx
    rsi = v13315;

    // 0x18115f3f4: and rsi, r11
    rsi = t335;

    // 0x18115f3f7: lea r9, [rdi + rcx]
    r9 = t336;

    // 0x18115f3fb: and r9, r11
    r9 = t337;

    // 0x18115f3fe: lea rax, [rdi + rcx]
    rax = t336;

    // 0x18115f402: add rax, 0x10
    rax = t338;

    // 0x18115f406: shr rcx, 0x2a
    rcx = t339;

    // 0x18115f40f: seta bl
    rbx = t340;

    // 0x18115f412: and rax, r11
    rax = t341;

    // 0x18115f419: adc ebx, ecx
    rbx = t342;

    // 0x18115f41b: shr r8, 0x3b
    r8 = t343;

    // 0x18115f429: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10680;

    // 0x18115f434: adc r8d, 0
    r8 = t344;

    // 0x18115f438: add r8d, ebx
    r8 = t345;

    // 0x18115f43b: shl r8, 0x2a
    r8 = t346;

    // 0x18115f43f: mov rdx, r15
    rdx = v13348;

    // 0x18115f442: sub rax, r15
    rax = t347;

    // 0x18115f445: add rax, r8
    rax = t348;

    // 0x18115f448: sub rax, r10
    rax = v13498;

    // 0x18115f44b: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4160;

    // 0x18115f456: add rax, r10
    rax = v13360;

    // 0x18115f459: add rdx, rax
    rdx = v13488;

    // 0x18115f45f: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4865;

    // 0x18115f46a: add rax, rdx
    rax = v13528;

    // 0x18115f47e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v11436;

    // 0x18115f496: mov r10, qword ptr [rbp - 0x80]
    r10 = v11042;

    // 0x18115f49a: mov rdx, r10
    rdx = v13586;

    // 0x18115f49d: or rdx, r14
    rdx = v13235;

    // 0x18115f4a0: mov r9, qword ptr [rbp - 0x120]
    r9 = v5124;

    // 0x18115f4bd: add r12, r9
    r12 = v13597;

    // 0x18115f4c0: sub rsi, r9
    rsi = t349;

    // 0x18115f4cd: add rdx, rsi
    rdx = t350;

    // 0x18115f4d0: add rdx, rax
    rdx = v13631;

    // 0x18115f4d8: add r12, rdx
    r12 = v13613;

    // 0x18115f4db: sub rax, rdx
    rax = v13609;

    // 0x18115f4e6: add rax, r12
    rax = v13651;

    // 0x18115f4f0: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5137;

    // 0x18115f4f7: sub rcx, rdx
    rcx = t351;

    // 0x18115f508: mov r9, qword ptr [rbp - 0x190]
    r9 = v2805;

    // 0x18115f512: sub rax, rdx
    rax = t352;

    // 0x18115f515: sub rax, rcx
    rax = v13715;

    // 0x18115f522: add rsi, rax
    rsi = t353;

    // 0x18115f529: add rsi, rcx
    rsi = v13700;

    // 0x18115f52c: add rdx, rsi
    rdx = v13690;

    // 0x18115f536: add rsi, rdx
    rsi = v13753;

    // 0x18115f55a: mov rax, qword ptr [rbp - 0x48]
    rax = v6653;

    // 0x18115f568: mov r12, rsi
    r12 = v13803;

    // 0x18115f56b: mov r15, rax
    r15 = v13811;

    // 0x18115f59d: mov rdi, rdx
    rdi = v13857;

    // 0x18115f5a5: mov rdx, qword ptr [rbp - 0x158]
    rdx = v9021;

    // 0x18115f5ce: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9423;

    // 0x18115f5f1: mov rdi, rsi
    rdi = v13972;

    // 0x18115f616: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x18115f61a: sub rcx, r11
    rcx = t354;

    // 0x18115f627: add rcx, r9
    rcx = t355;

    // 0x18115f62e: mov r9, qword ptr [rbp - 0x28]
    r9 = v12333;

    // 0x18115f632: or r9, r10
    r9 = v14067;

    // 0x18115f635: imul r9, rcx
    r9 = v14048;

    // 0x18115f6c6: mov rsi, rcx
    rsi = v14313;

    // 0x18115f6cd: mov r9, r12
    r9 = v13832;

    // 0x18115f6d4: mov r14, r12
    r14 = v13832;

    // 0x18115f7ef: or r8, rcx
    r8 = v14884;

    // 0x18115f800: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v14018;

    // 0x18115f807: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14076;

    // 0x18115f80b: add rcx, rsi
    rcx = t356;

    // 0x18115f80e: sub rax, rcx
    rax = t357;

    // 0x18115f81b: add rax, rdx
    rax = t358;

    // 0x18115f81e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14048;

    // 0x18115f822: sub rdx, rsi
    rdx = t359;

    // 0x18115f82a: sub rdx, rax
    rdx = v14936;

    // 0x18115f82d: add rax, rcx
    rax = v14908;

    // 0x18115f83a: add rcx, rax
    rcx = t360;

    // 0x18115f845: add rcx, rdx
    rcx = v14966;

    // 0x18115f84f: mov r9, qword ptr [rbp - 0x48]
    r9 = v6653;

    // 0x18115f85f: mov r11, qword ptr [rbp - 0x50]
    r11 = v6613;

    // 0x18115f869: mov rax, r11
    rax = v15011;

    // 0x18115f87d: mov r8, qword ptr [rbp - 0x68]
    r8 = v5988;

    // 0x18115f8b2: mov ecx, dword ptr [rbp - 0x58]
    rcx = t155;

    // 0x18115f8b5: shl ecx, 0x18
    rcx = t361;

    // 0x18115f8b8: add ecx, dword ptr [rbp - 0x13c]
    rcx = t362;

    // 0x18115f8be: mov rdi, rcx
    rdi = v15143;

    // 0x18115f8d2: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6619;

    // 0x18115f8e3: mov r15, rax
    r15 = v15028;

    // 0x18115f8eb: mov rbx, r9
    rbx = v15125;

    // 0x18115f8f0: mov rax, qword ptr [rbp - 0xb8]
    rax = v6636;

    // 0x18115f924: mov r10, r8
    r10 = v15233;

    // 0x18115f927: add r8d, edi
    r8 = t362;

    // 0x18115f92a: mov r14, rdi
    r14 = v15151;

    // 0x18115f951: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7001;

    // 0x18115f95d: sub r8d, eax
    r8 = t362;

    // 0x18115f963: add r11d, r8d
    r11 = t362;

    // 0x18115f966: sub r11d, ecx
    r11 = t362;

    // 0x18115f969: mov r13d, r8d
    r13 = t362;

    // 0x18115f96c: sub r8d, ecx
    r8 = t362;

    // 0x18115f96f: mov r12d, r8d
    r12 = t362;

    // 0x18115f97c: mov r10d, r11d
    r10 = t362;

    // 0x18115f97f: sub r11d, r8d
    r11 = t362;

    // 0x18115f987: mov esi, r11d
    rsi = t362;

    // 0x18115f98a: and esi, ecx
    rsi = t363;

    // 0x18115f98c: mov eax, r11d
    rax = t362;

    // 0x18115f98f: add r11d, ecx
    r11 = t364;

    // 0x18115f992: add esi, esi
    rsi = t365;

    // 0x18115f994: mov edi, r11d
    rdi = t364;

    // 0x18115f997: sub r11d, esi
    r11 = t366;

    // 0x18115f9a3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6619;

    // 0x18115f9d7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v15042;

    // 0x18115f9eb: mov r9, qword ptr [rbp - 0x98]
    r9 = v15112;

    // 0x18115f9f5: and r14d, esi
    r14 = t367;

    // 0x18115fa12: mov rbx, qword ptr [rbp - 0x28]
    rbx = v15267;

    // 0x18115fa22: mov rbx, qword ptr [rbp - 0x38]
    rbx = v15332;

    // 0x18115fa2f: mov rbx, qword ptr [rbp - 0x170]
    rbx = v15367;

    // 0x18115fa3e: and r10d, esi
    r10 = t368;

    // 0x18115fa48: and r13d, esi
    r13 = t369;

    // 0x18115fa52: and r12d, esi
    r12 = t370;

    // 0x18115fa5c: and eax, esi
    rax = t371;

    // 0x18115fa64: and edi, esi
    rdi = t372;

    // 0x18115fa6c: and r11d, esi
    r11 = t373;

    // 0x18115fa80: mov rax, qword ptr [rbp - 0xb8]
    rax = v6636;

    // 0x18115fabc: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11562;

    // 0x18115fae8: mov r14, r9
    r14 = v15617;

    // 0x18115fb21: mov esi, dword ptr [rbp - 0x58]
    rsi = t155;

    // 0x18115fb24: shr esi, 1
    rsi = t374;

    // 0x18115fb26: and esi, 0x7f
    rsi = t375;

    // 0x18115fb2b: mov r8, qword ptr [rbp - 0x28]
    r8 = v15675;

    // 0x18115fb45: mov r15, r8
    r15 = v16136;

    // 0x18115fb80: mov rdi, qword ptr [rbp - 0x38]
    rdi = v15707;

    // 0x18115fbb2: mov r9, qword ptr [rbp - 0x50]
    r9 = v15568;

    // 0x18115fbe4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6619;

    // 0x18115fbf7: mov ecx, dword ptr [rbp - 0x21c]
    rcx = t369;

    // 0x18115fc1e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11562;

    // 0x18115fc3d: mov r8, qword ptr [rbp - 0x38]
    r8 = v15707;

    // 0x18115fc6c: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6636;

    // 0x18115fcdc: mov r8d, dword ptr [rbp - 0x58]
    r8 = t155;

    // 0x18115fcf3: add eax, esi
    rax = t375;

    // 0x18115fcf5: add eax, ecx
    rax = t375;

    // 0x18115fcf7: add eax, r15d
    rax = t375;

    // 0x18115fcfa: sub eax, r14d
    rax = t375;

    // 0x18115fd00: sub eax, edi
    rax = t375;

    // 0x18115fd02: add eax, r13d
    rax = t375;

    // 0x18115fd05: sub eax, edx
    rax = t375;

    // 0x18115fd0a: add eax, dword ptr [rbp - 0x98]
    rax = t375;

    // 0x18115fd13: sub eax, r12d
    rax = t375;

    // 0x18115fd16: mov r12, qword ptr [rbp - 0x88]
    r12 = v16495;

    // 0x18115fd1d: sub eax, r12d
    rax = t375;

    // 0x18115fd24: sub eax, r10d
    rax = t375;

    // 0x18115fd27: mov edx, dword ptr [rbp - 0x220]
    rdx = t368;

    // 0x18115fd33: adc eax, 0
    rax = t376;

    // 0x18115fd3a: sub eax, r8d
    rax = t376;

    // 0x18115fd43: sbb eax, ebx
    rax = t376;

    // 0x18115fd45: add esi, ecx
    rsi = t375;

    // 0x18115fd47: add esi, dword ptr [rbp - 0x70]
    rsi = t375;

    // 0x18115fd4a: sub esi, r14d
    rsi = t375;

    // 0x18115fd4d: sub esi, r15d
    rsi = t375;

    // 0x18115fd50: add esi, r13d
    rsi = t375;

    // 0x18115fd53: sub esi, r9d
    rsi = t375;

    // 0x18115fd56: add esi, dword ptr [rbp - 0x98]
    rsi = t375;

    // 0x18115fd5c: sub esi, edi
    rsi = t375;

    // 0x18115fd5e: sub esi, r12d
    rsi = t375;

    // 0x18115fd61: sub esi, r10d
    rsi = t375;

    // 0x18115fd64: sub esi, r8d
    rsi = t375;

    // 0x18115fd67: sub esi, dword ptr [rbp - 0x58]
    rsi = t375;

    // 0x18115fd6a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15784;

    // 0x18115fd71: shr ecx, 0x18
    rcx = t377;

    // 0x18115fd74: lea ecx, [rcx + rsi*2]
    rcx = t378;

    // 0x18115fd85: mov esi, dword ptr [rbp - 0xf8]
    rsi = t372;

    // 0x18115fd8e: seta cl
    rcx = t379;

    // 0x18115fd91: sub eax, edx
    rax = t376;

    // 0x18115fd93: mov edx, eax
    rdx = t376;

    // 0x18115fd95: and edx, 0x4d
    rdx = t380;

    // 0x18115fd9e: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v2673;

    // 0x18115fda5: mov r8, qword ptr [rbp - 0x188]
    r8 = v11357;

    // 0x18115fdaf: mov r8, qword ptr [rbp - 0x160]
    r8 = v12260;

    // 0x18115fdba: mov r8, qword ptr [rbp - 0x280]
    r8 = v5040;

    // 0x18115fdc5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v12772;

    // 0x18115fdd0: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v12930;

    // 0x18115fdde: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v13287;

    // 0x18115fdec: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v13550;

    // 0x18115fdfa: mov r8, qword ptr [rbp - 0xf0]
    r8 = v13671;

    // 0x18115fe08: mov r8, qword ptr [rbp - 0xe0]
    r8 = v13773;

    // 0x18115fe16: lea ecx, [rcx + rdx*2]
    rcx = t381;

    // 0x18115fe19: adc eax, 0
    rax = t382;

    // 0x18115fe1c: sub eax, ecx
    rax = t383;

    // 0x18115fe1e: add eax, 0x4d
    rax = t384;

    // 0x18115fe21: shl rax, 0x19
    rax = t385;

    // 0x18115fe25: or r11, rax
    r11 = t386;

    // 0x18115fe47: and r11, rax
    r11 = t387;

    // 0x18115fe4a: or r11, rcx
    r11 = v17304;

    // 0x18115fe57: imul rdi, r11
    rdi = t388;

    // 0x18115fe93: mov esi, dword ptr [rbp - 0x1f0]
    rsi = t120;

    // 0x18115fe99: imul edx, esi
    rdx = t389;

    // 0x18115fea6: imul r8d, esi
    r8 = t390;

    // 0x18115feaa: mov r9d, r8d
    r9 = t390;

    // 0x18115feb0: mov rsi, qword ptr [rbp - 0x200]
    rsi = v6914;

    // 0x18115feb7: imul r8d, esi
    r8 = t391;

    // 0x18115febb: imul ecx, esi
    rcx = t392;

    // 0x18115febe: imul esi, dword ptr [rbp - 0xe8]
    rsi = t393;

    // 0x18115fec5: imul ebx, dword ptr [rbp - 0x1f8]
    rbx = t394;

    // 0x18115fecc: add ebx, esi
    rbx = t395;

    // 0x18115fece: add ebx, r9d
    rbx = t396;

    // 0x18115fed1: mov r9d, edx
    r9 = t389;

    // 0x18115fed4: shr edx, 0xc
    rdx = t397;

    // 0x18115fed7: add edx, ebx
    rdx = t398;

    // 0x18115fed9: mov esi, ecx
    rsi = t392;

    // 0x18115fedb: shr ecx, 0xc
    rcx = t399;

    // 0x18115fede: add ecx, edx
    rcx = t400;

    // 0x18115fee0: mov rdx, qword ptr [rbp - 0x208]
    rdx = v2984;

    // 0x18115fee7: sub rdi, rdx
    rdi = v17320;

    // 0x18115ff04: sub r10, rdi
    r10 = v17498;

    // 0x18115ff14: add rbx, r10
    rbx = v17510;

    // 0x18115ff24: shl r9d, 0xc
    r9 = t401;

    // 0x18115ff28: add r9d, r8d
    r9 = t402;

    // 0x18115ff2b: shl esi, 0xc
    rsi = t403;

    // 0x18115ff2e: add esi, r9d
    rsi = t404;

    // 0x18115ff37: and r9d, r10d
    r9 = t405;

    // 0x18115ff3a: and r10d, esi
    r10 = t406;

    // 0x18115ff42: seta dil
    rdi = t407;

    // 0x18115ff49: adc edi, ecx
    rdi = t408;

    // 0x18115ff4b: mov r9d, edi
    r9 = t408;

    // 0x18115ff4e: shl r9d, 0x18
    r9 = t409;

    // 0x18115ff52: or r9d, r10d
    r9 = t410;

    // 0x18115ff55: mov rcx, qword ptr [rbp - 0x170]
    rcx = v15367;

    // 0x18115ff76: lea r8d, [rax + r9]
    r8 = t411;

    // 0x18115ff7a: sub r8d, ecx
    r8 = t411;

    // 0x18115ff88: and eax, esi
    rax = t412;

    // 0x18115ff8a: add eax, eax
    rax = t413;

    // 0x18115ff8c: mov edx, r8d
    rdx = t411;

    // 0x18115ff8f: sub r8d, eax
    r8 = t414;

    // 0x18115ff9a: and r9d, eax
    r9 = t415;

    // 0x18115ff9d: and edx, eax
    rdx = t416;

    // 0x18115ffa7: and r8d, eax
    r8 = t417;

    // 0x18115ffaa: mov rax, r11
    rax = v17335;

    // 0x18115ffde: mov r14d, edi
    r14 = t408;

    // 0x18115ffe1: shr r14d, 1
    r14 = t418;

    // 0x18115ffe4: and r14d, 0x7f
    r14 = t419;

    // 0x181160021: add r14d, ecx
    r14 = t419;

    // 0x18116002b: add r14d, eax
    r14 = t420;

    // 0x181160063: and edi, edx
    rdi = t421;

    // 0x181160065: and edi, ecx
    rdi = t422;

    // 0x181160067: add r14d, r12d
    r14 = t420;

    // 0x18116006a: add r14d, r10d
    r14 = t420;

    // 0x18116006d: sub r14d, dword ptr [rbp - 0x88]
    r14 = t420;

    // 0x181160074: sub r14d, dword ptr [rbp - 0x50]
    r14 = t420;

    // 0x181160078: sub r14d, esi
    r14 = t420;

    // 0x18116007b: sub r14d, r11d
    r14 = t420;

    // 0x18116007e: mov edx, dword ptr [rbp - 0x30]
    rdx = t416;

    // 0x181160084: adc r14d, 0
    r14 = t423;

    // 0x181160088: mov rcx, qword ptr [rbp - 0x278]
    rcx = v14978;

    // 0x18116008f: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2673;

    // 0x18116009e: sub r14d, ebx
    r14 = t423;

    // 0x1811600a1: sub r14d, eax
    r14 = t423;

    // 0x1811600a7: sbb r14d, edi
    r14 = t424;

    // 0x1811600aa: shl r14, 0x19
    r14 = t425;

    // 0x1811600ae: or r8, r14
    r8 = t426;

    // 0x1811600bb: and r8, rax
    r8 = t427;

    // 0x1811600be: add r8, qword ptr [rbp - 0x58]
    r8 = v18300;

    // 0x1811600cc: imul rax, r8
    rax = t428;

    // 0x1811600d0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17510;

    // 0x1811600d4: add rdx, qword ptr [rbp - 0xc0]
    rdx = v17481;

    // 0x1811600db: mov rdi, qword ptr [rbp - 0x208]
    rdi = v2984;

    // 0x1811600e2: mov rsi, rdx
    rsi = v18323;

    // 0x1811600e5: sub rax, rdx
    rax = v18317;

    // 0x1811600e8: sub rax, rdi
    rax = v18335;

    // 0x1811600eb: mov rcx, rdi
    rcx = v18331;

    // 0x1811600fc: sub rcx, rsi
    rcx = v18355;

    // 0x1811600ff: mov r11, qword ptr [rbp - 0x78]
    r11 = v11179;

    // 0x181160107: mov rdx, qword ptr [rbp - 0x48]
    rdx = v17527;

    // 0x18116010b: add rdx, rax
    rdx = v18369;

    // 0x18116010e: sub rcx, rax
    rcx = v18359;

    // 0x181160119: add rcx, rdx
    rcx = v18375;

    // 0x181160124: mov rdx, qword ptr [rbp - 0x288]
    rdx = v5163;

    // 0x18116013c: mov r10, qword ptr [rbp - 0x290]
    r10 = v5150;

    // 0x181160156: mov rdi, qword ptr [rbp - 0x248]
    rdi = v2838;

    // 0x18116016c: mov r9, qword ptr [rbp - 0x260]
    r9 = v3964;

    // 0x181160183: or r8d, dword ptr [rbp - 0x230]
    r8 = t63;

    // 0x18116018a: mov rax, qword ptr [rbp - 0x198]
    rax = v2971;

    // 0x1811601aa: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2805;

    // 0x1811601b5: mov rax, r9
    rax = v18476;

    // 0x1811601b8: mov r14, qword ptr [rbp - 0x138]
    r14 = v4160;

    // 0x1811601ce: add rdx, r10
    rdx = v18594;

    // 0x1811601d1: add rax, qword ptr [rbp - 0x270]
    rax = v2916;

    // 0x1811601f9: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v10695;

    // 0x181160208: add rax, rcx
    rax = v18651;

    // 0x18116020b: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v11006;

    // 0x18116022f: mov r9, qword ptr [rbp - 0x298]
    r9 = v5083;

    // 0x181160236: mov rsi, r9
    rsi = v18702;

    // 0x18116023c: mov rdi, rsi
    rdi = v18706;

    // 0x18116023f: mov r10, qword ptr [rbp - 0x250]
    r10 = v5057;

    // 0x18116024c: mov rbx, r11
    rbx = v18367;

    // 0x181160253: sub rdi, rcx
    rdi = v18726;

    // 0x181160263: mov r8, qword ptr [rbp - 0x2a0]
    r8 = v4898;

    // 0x18116026e: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v11143;

    // 0x181160278: sub rsi, rcx
    rsi = v18766;

    // 0x18116027b: sub rsi, rdx
    rsi = v18774;

    // 0x18116028e: mov rsi, r10
    rsi = v18716;

    // 0x181160291: add rax, rcx
    rax = v18800;

    // 0x181160294: add rax, rdx
    rax = v18810;

    // 0x1811602a4: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v4865;

    // 0x1811602af: add rcx, rdi
    rcx = v18828;

    // 0x1811602cb: mov rdx, rsi
    rdx = v18808;

    // 0x1811602de: add rcx, rax
    rcx = v18887;

    // 0x1811602f3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v12378;

    // 0x18116031d: add rcx, rdi
    rcx = v18936;

    // 0x181160325: sub rdi, rcx
    rdi = v18932;

    // 0x181160332: add rdx, rdi
    rdx = v18958;

    // 0x181160339: sub rdi, rdx
    rdi = v18950;

    // 0x181160346: add rsi, rdi
    rsi = v18980;

    // 0x18116034d: sub rdi, rsi
    rdi = v18972;

    // 0x181160350: mov r8, rdi
    r8 = v18994;

    // 0x18116035d: add rdi, r8
    rdi = v19004;

    // 0x181160364: add rax, r9
    rax = v18702;

    // 0x181160367: add rax, rcx
    rax = v19018;

    // 0x18116036a: add rax, rdx
    rax = v19026;

    // 0x18116036d: add rax, rsi
    rax = v19034;

    // 0x181160370: add rax, rdi
    rax = v19042;

    // 0x18116038e: pop rbp
    rbp = v2057;

    // 0x1803ec2cf: mov rsp, r12
    rsp = v18238;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v17134;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v17147;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17160;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v17173;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v17186;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v17199;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v17212;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v17225;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18236;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18395;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18009c515: mov rsi, rcx
    rsi = v19116;

    // 0x18009c52c: mov r8, rdx
    r8 = v19118;

    // 0x18009c52f: imul r8, rax
    r8 = t429;

    // 0x18009c533: mov r15, r8
    r15 = v19280;

    // 0x18009c536: shr r15, 0x20
    r15 = t430;

    // 0x18009c53a: mov rcx, r8
    rcx = v19280;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t431;

    // 0x18009c541: shr r15, cl
    r15 = t432;

    // 0x18009c544: xor r15, r8
    r15 = t433;

    // 0x18009c547: imul r15, rax
    r15 = t434;

    // 0x18009c54b: xor r15, rdx
    r15 = t435;

    // 0x18009c569: imul rax, r15
    rax = t436;

    // 0x18009c577: xor rdi, rdx
    rdi = t437;

    // 0x18009c57a: xor rdi, rax
    rdi = t438;

    // 0x18009c587: imul rax, r15
    rax = t439;

    // 0x18009c595: xor rbx, rax
    rbx = t440;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t441;

    // 0x18009c5eb: sub rax, r15
    rax = t442;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v19359;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v19374;

    // 0x18009c5f8: pop rbx
    rbx = v19136;

    // 0x18009c5f9: pop rdi
    rdi = v19102;

    // 0x18009c5fa: pop rsi
    rsi = v19144;

    // 0x18009c5fb: pop r12
    r12 = v19138;

    // 0x18009c5fd: pop r13
    r13 = v19148;

    // 0x18009c5ff: pop r14
    r14 = v19128;

    // 0x18009c601: pop r15
    r15 = v19124;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c09f0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814c6f39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814c6f4a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18115d423: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18115d436: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t527;
    *(uint8_t*)0x7fff001fedfe = t528;
    *(uint8_t*)0x7fff001fedfd = t529;
    *(uint8_t*)0x7fff001fedfc = t530;
    *(uint8_t*)0x7fff001fedfb = t531;
    *(uint8_t*)0x7fff001fedfa = t532;
    *(uint8_t*)0x7fff001fedf9 = t533;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x18115d44c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeac0763009ca1723;

    // 0x18115d45f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeac0763009ca1724;

    // 0x18115d465: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v2838;

    // 0x18115d476: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t534;
    *(uint8_t*)0x7fff001fec56 = t535;
    *(uint8_t*)0x7fff001fec55 = t536;
    *(uint8_t*)0x7fff001fec54 = t537;
    *(uint8_t*)0x7fff001fec53 = t538;
    *(uint8_t*)0x7fff001fec52 = t539;
    *(uint8_t*)0x7fff001fec51 = t540;
    *(uint64_t*)0x7fff001fec50 = v2853;

    // 0x18115d481: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2872;

    // 0x18115d492: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x80;
    *(uint8_t*)0x7fff001feb8e = 0x4e;
    *(uint8_t*)0x7fff001feb8d = 0x7;
    *(uint8_t*)0x7fff001feb8c = 0x19;
    *(uint8_t*)0x7fff001feb8b = 0xb0;
    *(uint8_t*)0x7fff001feb8a = 0x8b;
    *(uint8_t*)0x7fff001feb89 = 0x1e;
    *(uint64_t*)0x7fff001feb88 = v2889;

    // 0x18115d4a8: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v2916;

    // 0x18115d4b3: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v2935;

    // 0x18115d4c6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe7799843dd992592;

    // 0x18115d4cc: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2971;

    // 0x18115d4db: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x18115d4f3: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2984;

    // 0x18115d562: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115d576: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3025;

    // 0x18115d5a2: mov qword ptr [rbp - 0x188], r11
    *(uint64_t*)0x7fff001feca8 = v3121;

    // 0x18115d5b3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115d5f5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115d5fb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3313;

    // 0x18115d675: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3338;

    // 0x18115d6cf: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3547;

    // 0x18115d750: mov qword ptr [rbp - 0x160], r8
    *(uint64_t*)0x7fff001fecd0 = v3564;

    // 0x18115d7a3: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v3383;

    // 0x18115d7b3: mov qword ptr [rbp - 0x1c8], rbx
    *(uint64_t*)0x7fff001fec68 = v3619;

    // 0x18115d7d0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3853;

    // 0x18115d7d4: sete byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18115d7e5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3877;

    // 0x18115d7e9: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18115d7fa: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18115d80d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3921;

    // 0x18115d817: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x18115d82f: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v3964;

    // 0x18115d843: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18115d884: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4043;

    // 0x18115d8bb: mov qword ptr [rbp - 0x190], r13
    *(uint8_t*)0x7fff001feca7 = 0xa9;
    *(uint8_t*)0x7fff001feca6 = 0xdd;
    *(uint8_t*)0x7fff001feca5 = 0xf;
    *(uint8_t*)0x7fff001feca4 = 0x89;
    *(uint8_t*)0x7fff001feca3 = 0x84;
    *(uint8_t*)0x7fff001feca2 = 0x85;
    *(uint8_t*)0x7fff001feca1 = 0x38;
    *(uint64_t*)0x7fff001feca0 = v2805;

    // 0x18115d8da: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4160;

    // 0x18115d8ee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda86cd212312d251;

    // 0x18115d8f4: mov byte ptr [rbp - 0x13], dl
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x18115d933: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf625373816dca8e8;

    // 0x18115d93a: mov byte ptr [rbp - 0x12], sil
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x18115d97d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1ea7918db504abf6;

    // 0x18115d983: mov byte ptr [rbp - 0x11], dl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x18115d994: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t541;
    *(uint8_t*)0x7fff001fec4e = t542;
    *(uint8_t*)0x7fff001fec4d = t543;
    *(uint8_t*)0x7fff001fec4c = t544;
    *(uint8_t*)0x7fff001fec4b = t545;
    *(uint8_t*)0x7fff001fec4a = t546;
    *(uint8_t*)0x7fff001fec49 = t547;
    *(uint64_t*)0x7fff001fec48 = v4362;

    // 0x18115d9af: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t548;
    *(uint8_t*)0x7fff001fed96 = t549;
    *(uint8_t*)0x7fff001fed95 = t550;
    *(uint8_t*)0x7fff001fed94 = t551;
    *(uint8_t*)0x7fff001fed93 = t552;
    *(uint8_t*)0x7fff001fed92 = t553;
    *(uint8_t*)0x7fff001fed91 = t554;
    *(uint64_t*)0x7fff001fed90 = v4377;

    // 0x18115d9bf: mov ecx, esi
    *(bytes<0>*)<sym> = t555;

    // 0x18115d9c1: and ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x18115d9c3: lea r15d, [rsi + 0x1fff9]
    *(bytes<0>*)<sym> = t557;

    // 0x18115d9ca: and r15d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x18115d9d7: cmp r15d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x18115d9de: dec eax
    *(bytes<0>*)<sym> = t560;

    // 0x18115d9e0: shr eax, 0xe
    *(bytes<0>*)<sym> = t561;

    // 0x18115d9e3: and eax, 1
    *(bytes<0>*)<sym> = t562;

    // 0x18115d9ed: mov r12d, r15d
    *(bytes<0>*)<sym> = t563;

    // 0x18115da64: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t564;
    *(uint8_t*)0x7fff001fec5e = t565;
    *(uint8_t*)0x7fff001fec5d = t566;
    *(uint8_t*)0x7fff001fec5c = t567;
    *(uint8_t*)0x7fff001fec5b = t568;
    *(uint8_t*)0x7fff001fec5a = t569;
    *(uint8_t*)0x7fff001fec59 = t570;
    *(uint64_t*)0x7fff001fec58 = v4506;

    // 0x18115daef: mov ecx, r15d
    *(bytes<0>*)<sym> = t563;

    // 0x18115dafc: movzx ecx, cl
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x18115daff: and ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t573;

    // 0x18115db02: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = t574;
    *(uint8_t*)0x7fff001fec02 = t575;
    *(uint8_t*)0x7fff001fec01 = t576;
    *(uint8_t*)0x7fff001fec00 = t577;
    *(uint32_t*)0x7fff001fec00 = v4839;

    // 0x18115db17: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4865;

    // 0x18115db21: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4883;

    // 0x18115db2f: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v4898;

    // 0x18115db3c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4918;

    // 0x18115db6b: mov r10d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x18115dbb2: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = t579;
    *(uint8_t*)0x7fff001febb6 = t580;
    *(uint8_t*)0x7fff001febb5 = t581;
    *(uint8_t*)0x7fff001febb4 = t582;
    *(uint8_t*)0x7fff001febb3 = t583;
    *(uint8_t*)0x7fff001febb2 = t584;
    *(uint8_t*)0x7fff001febb1 = t585;
    *(uint64_t*)0x7fff001febb0 = v5040;

    // 0x18115dbbf: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x8d;
    *(uint8_t*)0x7fff001febe6 = 0xc2;
    *(uint8_t*)0x7fff001febe5 = 0xd0;
    *(uint8_t*)0x7fff001febe4 = 0xfd;
    *(uint8_t*)0x7fff001febe3 = 0x7f;
    *(uint8_t*)0x7fff001febe2 = 0xf9;
    *(uint8_t*)0x7fff001febe1 = 0x4c;
    *(uint64_t*)0x7fff001febe0 = v5057;

    // 0x18115dbca: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t586;
    *(uint8_t*)0x7fff001fed66 = t587;
    *(uint8_t*)0x7fff001fed65 = t588;
    *(uint8_t*)0x7fff001fed64 = t589;
    *(uint8_t*)0x7fff001fed63 = t590;
    *(uint8_t*)0x7fff001fed62 = t591;
    *(uint8_t*)0x7fff001fed61 = t592;
    *(uint64_t*)0x7fff001fed60 = v5070;

    // 0x18115dbd5: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x7f;
    *(uint8_t*)0x7fff001feb9a = 0xff;
    *(uint8_t*)0x7fff001feb99 = 0xb6;
    *(uint64_t*)0x7fff001feb98 = v5083;

    // 0x18115dbe0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t593;
    *(uint8_t*)0x7fff001fed76 = t594;
    *(uint8_t*)0x7fff001fed75 = t595;
    *(uint8_t*)0x7fff001fed74 = t596;
    *(uint8_t*)0x7fff001fed73 = t597;
    *(uint8_t*)0x7fff001fed72 = t598;
    *(uint8_t*)0x7fff001fed71 = t599;
    *(uint64_t*)0x7fff001fed70 = v5096;

    // 0x18115dbee: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t600;
    *(uint8_t*)0x7fff001fec66 = t601;
    *(uint8_t*)0x7fff001fec65 = t602;
    *(uint8_t*)0x7fff001fec64 = t603;
    *(uint8_t*)0x7fff001fec63 = t604;
    *(uint8_t*)0x7fff001fec62 = t605;
    *(uint8_t*)0x7fff001fec61 = t606;
    *(uint64_t*)0x7fff001fec60 = v5109;

    // 0x18115dc03: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t607;
    *(uint8_t*)0x7fff001fed16 = t608;
    *(uint8_t*)0x7fff001fed15 = t609;
    *(uint8_t*)0x7fff001fed14 = t610;
    *(uint8_t*)0x7fff001fed13 = t611;
    *(uint8_t*)0x7fff001fed12 = t612;
    *(uint8_t*)0x7fff001fed11 = t613;
    *(uint64_t*)0x7fff001fed10 = v5124;

    // 0x18115dc11: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t614;
    *(uint8_t*)0x7fff001fed1e = t615;
    *(uint8_t*)0x7fff001fed1d = t616;
    *(uint8_t*)0x7fff001fed1c = t617;
    *(uint8_t*)0x7fff001fed1b = t618;
    *(uint8_t*)0x7fff001fed1a = t619;
    *(uint8_t*)0x7fff001fed19 = t620;
    *(uint64_t*)0x7fff001fed18 = v5137;

    // 0x18115dc1f: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v5150;

    // 0x18115dc2d: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v5163;

    // 0x18115dc3b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5176;

    // 0x18115dc47: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x18115dcd8: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5342;

    // 0x18115dd03: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5394;

    // 0x18115dd31: mov qword ptr [rbp - 0x200], r11
    *(uint64_t*)0x7fff001fec30 = v5446;

    // 0x18115dd62: mov qword ptr [rbp - 0x1f0], r11
    *(uint8_t*)0x7fff001fec47 = 0xf1;
    *(uint8_t*)0x7fff001fec46 = 0x62;
    *(uint8_t*)0x7fff001fec45 = 0x5e;
    *(uint8_t*)0x7fff001fec44 = 0x91;
    *(uint64_t*)0x7fff001fec40 = v5500;

    // 0x18115dd86: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5532;

    // 0x18115dd97: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t621;
    *(uint8_t*)0x7fff001fec3e = t622;
    *(uint8_t*)0x7fff001fec3d = t623;
    *(uint8_t*)0x7fff001fec3c = t624;
    *(uint8_t*)0x7fff001fec3b = t625;
    *(uint8_t*)0x7fff001fec3a = t626;
    *(uint8_t*)0x7fff001fec39 = t627;
    *(uint64_t*)0x7fff001fec38 = v5563;

    // 0x18115dda6: mov eax, r8d
    *(bytes<0>*)<sym> = t628;

    // 0x18115dda9: and eax, edi
    *(bytes<0>*)<sym> = t629;

    // 0x18115ddae: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = t630;
    *(uint8_t*)0x7fff001fedf2 = t631;
    *(uint8_t*)0x7fff001fedf1 = t632;
    *(uint32_t*)0x7fff001fedf0 = v5585;

    // 0x18115ddb1: lea eax, [r8 + 8]
    *(bytes<0>*)<sym> = t633;

    // 0x18115ddb5: and eax, edi
    *(bytes<0>*)<sym> = t634;

    // 0x18115ddc1: mov ebx, esi
    *(bytes<0>*)<sym> = t635;

    // 0x18115ddc3: and ebx, edi
    *(bytes<0>*)<sym> = t636;

    // 0x18115ddc5: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = t637;
    *(uint8_t*)0x7fff001fedd2 = t638;
    *(uint8_t*)0x7fff001fedd1 = t639;
    *(uint32_t*)0x7fff001fedd0 = v5627;

    // 0x18115ddce: cmp eax, r11d
    *(bytes<0>*)<sym> = t640;

    // 0x18115ddd1: mov r8d, esi
    *(bytes<0>*)<sym> = t635;

    // 0x18115ddd7: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t641;
    *(uint8_t*)0x7fff001fed5e = t642;
    *(uint8_t*)0x7fff001fed5d = t643;
    *(uint8_t*)0x7fff001fed5c = t644;
    *(uint8_t*)0x7fff001fed5b = t645;
    *(uint8_t*)0x7fff001fed5a = t646;
    *(uint8_t*)0x7fff001fed59 = t647;
    *(uint64_t*)0x7fff001fed58 = v5617;

    // 0x18115ddde: adc r8d, 0
    *(bytes<0>*)<sym> = t648;

    // 0x18115ddfc: and edx, r15d
    *(bytes<0>*)<sym> = t649;

    // 0x18115de02: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t650;
    *(uint8_t*)0x7fff001fee26 = t651;
    *(uint8_t*)0x7fff001fee25 = t652;
    *(uint8_t*)0x7fff001fee24 = t653;
    *(uint8_t*)0x7fff001fee23 = t654;
    *(uint8_t*)0x7fff001fee22 = t655;
    *(uint8_t*)0x7fff001fee21 = t656;
    *(uint64_t*)0x7fff001fee20 = v5615;

    // 0x18115de0a: cmp edx, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x18115de0c: mov eax, esi
    *(bytes<0>*)<sym> = t658;

    // 0x18115de11: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t659;
    *(uint8_t*)0x7fff001fedbe = t660;
    *(uint8_t*)0x7fff001fedbd = t661;
    *(uint8_t*)0x7fff001fedbc = t662;
    *(uint8_t*)0x7fff001fedbb = t663;
    *(uint8_t*)0x7fff001fedba = t664;
    *(uint8_t*)0x7fff001fedb9 = t665;
    *(uint64_t*)0x7fff001fedb8 = v5720;

    // 0x18115de27: movzx eax, ax
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x18115de3e: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t668;
    *(uint8_t*)0x7fff001fed8e = t669;
    *(uint8_t*)0x7fff001fed8d = t670;
    *(uint8_t*)0x7fff001fed8c = t671;
    *(uint8_t*)0x7fff001fed8b = t672;
    *(uint8_t*)0x7fff001fed8a = t673;
    *(uint8_t*)0x7fff001fed89 = t674;
    *(uint64_t*)0x7fff001fed88 = v5783;

    // 0x18115de4f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t675;
    *(uint8_t*)0x7fff001fed6e = t676;
    *(uint8_t*)0x7fff001fed6d = t677;
    *(uint8_t*)0x7fff001fed6c = t678;
    *(uint8_t*)0x7fff001fed6b = t679;
    *(uint8_t*)0x7fff001fed6a = t680;
    *(uint8_t*)0x7fff001fed69 = t681;
    *(uint64_t*)0x7fff001fed68 = v5811;

    // 0x18115de56: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v5578;

    // 0x18115de70: lea eax, [r13 + 0xc]
    *(bytes<0>*)<sym> = t682;

    // 0x18115de74: and eax, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x18115de79: cmp eax, 0xc
    *(bytes<0>*)<sym> = t684;

    // 0x18115de7f: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t685;

    // 0x18115de8f: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t686;

    // 0x18115de98: and eax, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x18115de9a: add eax, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x18115dea9: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t689;
    *(uint8_t*)0x7fff001fee16 = t690;
    *(uint8_t*)0x7fff001fee15 = t691;
    *(uint8_t*)0x7fff001fee14 = t692;
    *(uint8_t*)0x7fff001fee13 = t693;
    *(uint8_t*)0x7fff001fee12 = t694;
    *(uint8_t*)0x7fff001fee11 = t695;
    *(uint64_t*)0x7fff001fee10 = v5955;

    // 0x18115dec0: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5679;

    // 0x18115dec7: mov dword ptr [rbp - 0x170], ebx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x18115ded6: mov qword ptr [rbp - 0x1b8], r10
    *(uint64_t*)0x7fff001fec78 = v6020;

    // 0x18115dee4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t696;
    *(uint8_t*)0x7fff001fed26 = t697;
    *(uint8_t*)0x7fff001fed25 = t698;
    *(uint8_t*)0x7fff001fed24 = t699;
    *(uint8_t*)0x7fff001fed23 = t700;
    *(uint8_t*)0x7fff001fed22 = t701;
    *(uint8_t*)0x7fff001fed21 = t702;
    *(uint64_t*)0x7fff001fed20 = v6047;

    // 0x18115def2: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5988;

    // 0x18115df2c: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18115df41: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115df54: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115df5d: cmp r12w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115df71: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6295;

    // 0x18115df82: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115dfdc: cmp word ptr [rbp - 0x50], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115dfe8: test r10d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115dffb: test dword ptr [rbp - 0x88], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e010: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e019: cmp r12w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e025: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e042: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e06d: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6619;

    // 0x18115e089: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6636;

    // 0x18115e0a5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6653;

    // 0x18115e0b1: test edx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e0e4: lea eax, [rdi + 0x10]
    *(bytes<0>*)<sym> = t703;

    // 0x18115e0ec: and eax, esi
    *(bytes<0>*)<sym> = t704;

    // 0x18115e0ee: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t705;

    // 0x18115e0f8: mov edx, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x18115e0fa: adc edx, 0
    *(bytes<0>*)<sym> = t707;

    // 0x18115e106: and ecx, esi
    *(bytes<0>*)<sym> = t708;

    // 0x18115e108: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t709;

    // 0x18115e113: movzx eax, ax
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x18115e12d: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t712;
    *(uint8_t*)0x7fff001fece6 = t713;
    *(uint8_t*)0x7fff001fece5 = t714;
    *(uint8_t*)0x7fff001fece4 = t715;
    *(uint8_t*)0x7fff001fece3 = t716;
    *(uint8_t*)0x7fff001fece2 = t717;
    *(uint8_t*)0x7fff001fece1 = t718;
    *(uint64_t*)0x7fff001fece0 = v6868;

    // 0x18115e134: mov eax, edi
    *(bytes<0>*)<sym> = t719;

    // 0x18115e136: shr eax, 2
    *(bytes<0>*)<sym> = t720;

    // 0x18115e13e: and eax, edx
    *(bytes<0>*)<sym> = t721;

    // 0x18115e140: imul r9d, eax, 0xf6f
    *(bytes<0>*)<sym> = t722;

    // 0x18115e14d: shl ecx, 0xc
    *(bytes<0>*)<sym> = t723;

    // 0x18115e150: mov eax, edi
    *(bytes<0>*)<sym> = t719;

    // 0x18115e152: shr eax, 0xe
    *(bytes<0>*)<sym> = t724;

    // 0x18115e155: and eax, edx
    *(bytes<0>*)<sym> = t725;

    // 0x18115e157: imul esi, eax, 0xf59
    *(bytes<0>*)<sym> = t726;

    // 0x18115e15f: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = t727;
    *(uint8_t*)0x7fff001fec42 = t728;
    *(uint8_t*)0x7fff001fec41 = t729;
    *(uint32_t*)0x7fff001fec40 = v6937;

    // 0x18115e167: shl edx, 0xc
    *(bytes<0>*)<sym> = t730;

    // 0x18115e16a: imul eax, r10d, 0xf59
    *(bytes<0>*)<sym> = t731;

    // 0x18115e171: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = t732;
    *(uint8_t*)0x7fff001fed42 = t733;
    *(uint8_t*)0x7fff001fed41 = t734;
    *(uint32_t*)0x7fff001fed40 = v6969;

    // 0x18115e177: add edx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x18115e17b: add edx, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x18115e18b: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t737;
    *(uint8_t*)0x7fff001fecce = t738;
    *(uint8_t*)0x7fff001feccd = t739;
    *(uint8_t*)0x7fff001feccc = t740;
    *(uint8_t*)0x7fff001feccb = t741;
    *(uint8_t*)0x7fff001fecca = t742;
    *(uint8_t*)0x7fff001fecc9 = t743;
    *(uint64_t*)0x7fff001fecc8 = v7001;

    // 0x18115e1a9: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t744;
    *(uint8_t*)0x7fff001fed36 = t745;
    *(uint8_t*)0x7fff001fed35 = t746;
    *(uint8_t*)0x7fff001fed34 = t747;
    *(uint8_t*)0x7fff001fed33 = t748;
    *(uint8_t*)0x7fff001fed32 = t749;
    *(uint8_t*)0x7fff001fed31 = t750;
    *(uint64_t*)0x7fff001fed30 = v7053;

    // 0x18115e1b3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6613;

    // 0x18115e1c6: and eax, r12d
    *(bytes<0>*)<sym> = t751;

    // 0x18115e1cc: and r13d, r12d
    *(bytes<0>*)<sym> = t752;

    // 0x18115e1cf: and r8d, r14d
    *(bytes<0>*)<sym> = t753;

    // 0x18115e1da: and edi, r12d
    *(bytes<0>*)<sym> = t754;

    // 0x18115e1dd: add edi, edi
    *(bytes<0>*)<sym> = t755;

    // 0x18115e1df: add r12d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x18115e1e2: neg edi
    *(bytes<0>*)<sym> = t757;

    // 0x18115e1e4: lea edx, [rcx + rdi]
    *(bytes<0>*)<sym> = t758;

    // 0x18115e1e7: add edx, 0x20ce
    *(bytes<0>*)<sym> = t759;

    // 0x18115e1f5: and r14d, ecx
    *(bytes<0>*)<sym> = t753;

    // 0x18115e1f8: and r12d, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x18115e1fb: and edx, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x18115e1fd: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = t762;
    *(uint8_t*)0x7fff001feda2 = t763;
    *(uint8_t*)0x7fff001feda1 = t764;
    *(uint32_t*)0x7fff001feda0 = v7189;

    // 0x18115e216: cmp r15w, r8w
    *(bytes<0>*)<sym> = t765;

    // 0x18115e21e: add edx, r11d
    *(bytes<0>*)<sym> = t766;

    // 0x18115e223: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e22b: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18115e240: mov qword ptr [r8 + r15], rcx
    *(uint8_t*)0x7fff001febf7 = 0x76;
    *(uint8_t*)0x7fff001febf6 = 0xd0;
    *(uint8_t*)0x7fff001febf5 = 0x8;
    *(uint8_t*)0x7fff001febf4 = 0xc7;
    *(uint64_t*)0x7fff001febf0 = v7281;

    // 0x18115e244: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = t767;
    *(uint8_t*)0x7fff001fec36 = t768;
    *(uint8_t*)0x7fff001fec35 = t769;
    *(uint8_t*)0x7fff001fec34 = t770;
    *(uint8_t*)0x7fff001fec33 = t771;
    *(uint8_t*)0x7fff001fec32 = t772;
    *(uint8_t*)0x7fff001fec31 = t773;
    *(uint64_t*)0x7fff001fec30 = v6914;

    // 0x18115e24b: lea r8d, [r10 + r10*8]
    *(bytes<0>*)<sym> = t774;

    // 0x18115e24f: lea r8d, [r10 + r8*2]
    *(bytes<0>*)<sym> = t775;

    // 0x18115e253: imul r10d, ebx, 0xf6f
    *(bytes<0>*)<sym> = t776;

    // 0x18115e25a: add r10d, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x18115e263: shr r8d, 0xf
    *(bytes<0>*)<sym> = t778;

    // 0x18115e267: shr esi, 0xc
    *(bytes<0>*)<sym> = t779;

    // 0x18115e26a: shr r9d, 0xc
    *(bytes<0>*)<sym> = t780;

    // 0x18115e277: and r15d, ebx
    *(bytes<0>*)<sym> = t781;

    // 0x18115e27a: mov qword ptr [rbp - 0x1f8], r15
    *(uint8_t*)0x7fff001fec3f = t782;
    *(uint8_t*)0x7fff001fec3e = t783;
    *(uint8_t*)0x7fff001fec3d = t784;
    *(uint8_t*)0x7fff001fec3c = t785;
    *(uint8_t*)0x7fff001fec3b = t786;
    *(uint8_t*)0x7fff001fec3a = t787;
    *(uint8_t*)0x7fff001fec39 = t788;
    *(uint64_t*)0x7fff001fec38 = v7365;

    // 0x18115e281: imul r15d, r15d, 0xf59
    *(bytes<0>*)<sym> = t789;

    // 0x18115e28b: cmp dword ptr [rbp - 0xf0], eax
    *(bytes<0>*)<sym> = t790;

    // 0x18115e295: add r15d, r10d
    *(bytes<0>*)<sym> = t791;

    // 0x18115e29b: add ebx, esi
    *(bytes<0>*)<sym> = t792;

    // 0x18115e29d: add ebx, r15d
    *(bytes<0>*)<sym> = t793;

    // 0x18115e2a2: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = t794;
    *(uint8_t*)0x7fff001fecf6 = t795;
    *(uint8_t*)0x7fff001fecf5 = t796;
    *(uint8_t*)0x7fff001fecf4 = t797;
    *(uint32_t*)0x7fff001fecf4 = v7102;

    // 0x18115e2a8: cmp ecx, eax
    *(bytes<0>*)<sym> = t798;

    // 0x18115e2aa: adc ebx, r13d
    *(bytes<0>*)<sym> = t799;

    // 0x18115e2af: shl ecx, 9
    *(bytes<0>*)<sym> = t800;

    // 0x18115e2b2: or ecx, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x18115e2b5: shr esi, 0xe
    *(bytes<0>*)<sym> = t802;

    // 0x18115e2bb: shl r8d, 0xa
    *(bytes<0>*)<sym> = t803;

    // 0x18115e2bf: or r8d, esi
    *(bytes<0>*)<sym> = t804;

    // 0x18115e2d7: lea r9d, [r10 + rdx]
    *(bytes<0>*)<sym> = t805;

    // 0x18115e2e3: and esi, edi
    *(bytes<0>*)<sym> = t806;

    // 0x18115e2e5: cmp r12w, r14w
    *(bytes<0>*)<sym> = t807;

    // 0x18115e2f6: cmp di, r12w
    *(bytes<0>*)<sym> = t808;

    // 0x18115e2fe: add r9d, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x18115e301: and r9d, 0x3798
    *(bytes<0>*)<sym> = t810;

    // 0x18115e308: add r10d, 0x5bcc
    *(bytes<0>*)<sym> = t811;

    // 0x18115e312: sub r10d, r14d
    *(bytes<0>*)<sym> = t812;

    // 0x18115e315: sub r10d, r9d
    *(bytes<0>*)<sym> = t813;

    // 0x18115e31b: shl r10d, 0xf
    *(bytes<0>*)<sym> = t814;

    // 0x18115e31f: or r10d, edi
    *(bytes<0>*)<sym> = t815;

    // 0x18115e329: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = t816;
    *(uint8_t*)0x7fff001fedda = t817;
    *(uint8_t*)0x7fff001fedd9 = t818;
    *(uint32_t*)0x7fff001fedd8 = v7451;

    // 0x18115e32e: shr edi, 6
    *(bytes<0>*)<sym> = t819;

    // 0x18115e33b: shr ebx, 5
    *(bytes<0>*)<sym> = t820;

    // 0x18115e349: and r12d, eax
    *(bytes<0>*)<sym> = t821;

    // 0x18115e34c: and r15d, eax
    *(bytes<0>*)<sym> = t822;

    // 0x18115e34f: add edx, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x18115e351: and edx, eax
    *(bytes<0>*)<sym> = t824;

    // 0x18115e359: cmp word ptr [rbp - 0xf8], dx
    *(bytes<0>*)<sym> = t825;

    // 0x18115e363: add ecx, r11d
    *(bytes<0>*)<sym> = t826;

    // 0x18115e366: test ecx, 0x7fff
    *(bytes<0>*)<sym> = t827;

    // 0x18115e378: cmp si, dx
    *(bytes<0>*)<sym> = t828;

    // 0x18115e37e: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e397: shr eax, 0xe
    *(bytes<0>*)<sym> = t829;

    // 0x18115e39a: lea ecx, [r11 + r11]
    *(bytes<0>*)<sym> = t830;

    // 0x18115e3a0: cmp r15w, r12w
    *(bytes<0>*)<sym> = t831;

    // 0x18115e3be: or r9d, r14d
    *(bytes<0>*)<sym> = t832;

    // 0x18115e3c1: neg r9d
    *(bytes<0>*)<sym> = t833;

    // 0x18115e3c4: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t834;

    // 0x18115e3d7: cmp r12w, si
    *(bytes<0>*)<sym> = t835;

    // 0x18115e3e5: movzx eax, r11b
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x18115e3e9: shl eax, 0x1e
    *(bytes<0>*)<sym> = t838;

    // 0x18115e3f1: and r10d, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x18115e3f4: or r10d, eax
    *(bytes<0>*)<sym> = t840;

    // 0x18115e3fb: add eax, 0x14
    *(bytes<0>*)<sym> = t841;

    // 0x18115e403: and eax, esi
    *(bytes<0>*)<sym> = t842;

    // 0x18115e405: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t843;

    // 0x18115e40f: mov edx, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x18115e411: adc edx, 0
    *(bytes<0>*)<sym> = t845;

    // 0x18115e41d: and ecx, esi
    *(bytes<0>*)<sym> = t846;

    // 0x18115e41f: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t847;

    // 0x18115e42a: movzx eax, ax
    *(bytes<0>*)<sym> = t848;
    *(bytes<0>*)<sym> = t849;

    // 0x18115e444: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t850;
    *(uint8_t*)0x7fff001fed3e = t851;
    *(uint8_t*)0x7fff001fed3d = t852;
    *(uint8_t*)0x7fff001fed3c = t853;
    *(uint8_t*)0x7fff001fed3b = t854;
    *(uint8_t*)0x7fff001fed3a = t855;
    *(uint8_t*)0x7fff001fed39 = t856;
    *(uint64_t*)0x7fff001fed38 = v8107;

    // 0x18115e482: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t857;
    *(uint8_t*)0x7fff001fed46 = t858;
    *(uint8_t*)0x7fff001fed45 = t859;
    *(uint8_t*)0x7fff001fed44 = t860;
    *(uint8_t*)0x7fff001fed43 = t861;
    *(uint8_t*)0x7fff001fed42 = t862;
    *(uint8_t*)0x7fff001fed41 = t863;
    *(uint64_t*)0x7fff001fed40 = v8174;

    // 0x18115e4e6: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e4ee: cmp r11w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e50c: mov dword ptr [rbp - 0x108], edi
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18115e514: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e51f: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v8424;

    // 0x18115e530: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e58a: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v8563;

    // 0x18115e591: cmp word ptr [rbp - 0xc8], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e5a0: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e5b7: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e5be: test dword ptr [rbp - 0xe0], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e5d2: cmp word ptr [rbp - 0x108], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e5f8: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e60a: test esi, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e615: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e64c: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x160d3bed;

    // 0x18115e656: add eax, 0x18
    *(bytes<0>*)<sym> = t864;

    // 0x18115e65e: and eax, edx
    *(bytes<0>*)<sym> = t865;

    // 0x18115e660: cmp eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t866;

    // 0x18115e66a: mov esi, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x18115e66c: adc esi, 0
    *(bytes<0>*)<sym> = t868;

    // 0x18115e678: and ecx, edx
    *(bytes<0>*)<sym> = t869;

    // 0x18115e67a: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t870;

    // 0x18115e685: movzx eax, ax
    *(bytes<0>*)<sym> = t871;
    *(bytes<0>*)<sym> = t872;

    // 0x18115e69c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t873;
    *(uint8_t*)0x7fff001feda6 = t874;
    *(uint8_t*)0x7fff001feda5 = t875;
    *(uint8_t*)0x7fff001feda4 = t876;
    *(uint8_t*)0x7fff001feda3 = t877;
    *(uint8_t*)0x7fff001feda2 = t878;
    *(uint8_t*)0x7fff001feda1 = t879;
    *(uint64_t*)0x7fff001feda0 = v8954;

    // 0x18115e6b5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t880;
    *(uint8_t*)0x7fff001fed4e = t881;
    *(uint8_t*)0x7fff001fed4d = t882;
    *(uint8_t*)0x7fff001fed4c = t883;
    *(uint8_t*)0x7fff001fed4b = t884;
    *(uint8_t*)0x7fff001fed4a = t885;
    *(uint8_t*)0x7fff001fed49 = t886;
    *(uint64_t*)0x7fff001fed48 = v8982;

    // 0x18115e701: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v9087;

    // 0x18115e780: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e787: mov dword ptr [rbp - 0xb0], r15d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18115e79c: mov dword ptr [r8 + rcx], r10d
    *(uint8_t*)0x7fff001febf3 = t887;
    *(uint8_t*)0x7fff001febf2 = t888;
    *(uint8_t*)0x7fff001febf1 = t889;
    *(uint32_t*)0x7fff001febf0 = v7994;

    // 0x18115e7a6: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e7b5: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e7bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v9347;

    // 0x18115e7bf: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9021;

    // 0x18115e7fb: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9423;

    // 0x18115e809: cmp dword ptr [rbp - 0x40], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e819: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e821: mov dword ptr [rbp - 0x40], r14d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18115e860: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e876: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v9637;

    // 0x18115e8df: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e8f8: cmp word ptr [rbp - 0x150], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e904: test dword ptr [rbp - 0xe0], 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e91e: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e928: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e94d: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e95e: cmp word ptr [rbp - 0x148], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e96e: test ecx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115e9c7: add eax, 0x1c
    *(bytes<0>*)<sym> = t890;

    // 0x18115e9cf: and eax, ecx
    *(bytes<0>*)<sym> = t891;

    // 0x18115e9d3: cmp eax, 0x1c
    *(bytes<0>*)<sym> = t892;

    // 0x18115e9e0: add esi, ecx
    *(bytes<0>*)<sym> = t893;

    // 0x18115e9ee: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t894;

    // 0x18115e9f7: and eax, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x18115e9f9: add eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t896;

    // 0x18115ea56: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t897;
    *(uint8_t*)0x7fff001fed56 = t898;
    *(uint8_t*)0x7fff001fed55 = t899;
    *(uint8_t*)0x7fff001fed54 = t900;
    *(uint8_t*)0x7fff001fed53 = t901;
    *(uint8_t*)0x7fff001fed52 = t902;
    *(uint8_t*)0x7fff001fed51 = t903;
    *(uint64_t*)0x7fff001fed50 = v10304;

    // 0x18115ea9e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint64_t*)0x7fff001fece8 = v10375;

    // 0x18115ebbd: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v10680;

    // 0x18115ebc7: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x3a;
    *(uint8_t*)0x7fff001fec56 = 0x3d;
    *(uint8_t*)0x7fff001fec55 = 0xa0;
    *(uint8_t*)0x7fff001fec54 = 0x33;
    *(uint8_t*)0x7fff001fec53 = 0x74;
    *(uint8_t*)0x7fff001fec52 = 0x16;
    *(uint8_t*)0x7fff001fec51 = 0x5f;
    *(uint64_t*)0x7fff001fec50 = v10695;

    // 0x18115ec1c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x204adcab501d7f3b;

    // 0x18115ec2c: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v10811;

    // 0x18115ec74: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10895;

    // 0x18115ecd6: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0xc8;
    *(uint8_t*)0x7fff001fec6e = 0x10;
    *(uint8_t*)0x7fff001fec6d = 0xba;
    *(uint8_t*)0x7fff001fec6c = 0xd5;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0xa5;
    *(uint8_t*)0x7fff001fec69 = 0xe9;
    *(uint64_t*)0x7fff001fec68 = v11006;

    // 0x18115ecf2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11042;

    // 0x18115ed43: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x7e;
    *(uint8_t*)0x7fff001fec76 = 0x25;
    *(uint8_t*)0x7fff001fec75 = 0x47;
    *(uint8_t*)0x7fff001fec74 = 0x88;
    *(uint8_t*)0x7fff001fec73 = 0xf7;
    *(uint8_t*)0x7fff001fec72 = 0xc0;
    *(uint8_t*)0x7fff001fec71 = 0x17;
    *(uint64_t*)0x7fff001fec70 = v11143;

    // 0x18115ed59: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11179;

    // 0x18115edf8: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x5b;
    *(uint8_t*)0x7fff001fecae = 0x22;
    *(uint8_t*)0x7fff001fecad = 0x6a;
    *(uint8_t*)0x7fff001fecac = 0x3e;
    *(uint8_t*)0x7fff001fecab = 0x52;
    *(uint8_t*)0x7fff001fecaa = 0x96;
    *(uint8_t*)0x7fff001feca9 = 0xe6;
    *(uint64_t*)0x7fff001feca8 = v11357;

    // 0x18115ee32: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x20;
    *(uint8_t*)0x7fff001fed8e = 0x21;
    *(uint8_t*)0x7fff001fed8d = 0x3f;
    *(uint8_t*)0x7fff001fed8c = 0x83;
    *(uint8_t*)0x7fff001fed8b = 0xc1;
    *(uint8_t*)0x7fff001fed8a = 0xb8;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v11436;

    // 0x18115ee9d: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11562;

    // 0x18115eeab: mov dword ptr [rbp - 0x100], r12d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18115eeb7: mov dword ptr [rbp - 0x150], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18115eec3: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115eecc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115eee3: mov dword ptr [rdx + rax], esi
    *(uint8_t*)0x7fff001febf3 = 0x34;
    *(uint8_t*)0x7fff001febf2 = 0x94;
    *(uint8_t*)0x7fff001febf1 = 0x60;
    *(uint32_t*)0x7fff001febf0 = 0x3494600d;

    // 0x18115eeed: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11556;

    // 0x18115eef4: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v11666;

    // 0x18115ef10: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v11465;

    // 0x18115ef3a: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xff3d6aba;

    // 0x18115ef42: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115ef6e: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x3f;

    // 0x18115ef7c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115efaa: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115efc4: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x18115efd0: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3f;

    // 0x18115eff6: cmp dword ptr [rbp - 0x160], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f00b: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f07a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t904;
    *(uint8_t*)0x7fff001fecd6 = t905;
    *(uint8_t*)0x7fff001fecd5 = t906;
    *(uint8_t*)0x7fff001fecd4 = t907;
    *(uint8_t*)0x7fff001fecd3 = t908;
    *(uint8_t*)0x7fff001fecd2 = t909;
    *(uint8_t*)0x7fff001fecd1 = t910;
    *(uint64_t*)0x7fff001fecd0 = v12260;

    // 0x18115f0a2: lea ecx, [r12 + 1]
    *(bytes<0>*)<sym> = t911;

    // 0x18115f0ab: and esi, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x18115f0ba: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12333;

    // 0x18115f0cf: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t913;
    *(uint8_t*)0x7fff001fed76 = t914;
    *(uint8_t*)0x7fff001fed75 = t915;
    *(uint8_t*)0x7fff001fed74 = t916;
    *(uint8_t*)0x7fff001fed73 = t917;
    *(uint8_t*)0x7fff001fed72 = t918;
    *(uint8_t*)0x7fff001fed71 = t919;
    *(uint64_t*)0x7fff001fed70 = v12355;

    // 0x18115f0e4: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12378;

    // 0x18115f0f2: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12398;

    // 0x18115f127: mov r12d, ebx
    *(bytes<0>*)<sym> = t920;

    // 0x18115f12a: or r12d, r15d
    *(bytes<0>*)<sym> = t921;

    // 0x18115f130: cmp r14, rdx
    *(bytes<0>*)<sym> = t922;

    // 0x18115f13a: cmp rdi, rdx
    *(bytes<0>*)<sym> = t923;

    // 0x18115f144: cmp r9, r10
    *(bytes<0>*)<sym> = t924;

    // 0x18115f147: adc r14d, r12d
    *(bytes<0>*)<sym> = t925;

    // 0x18115f14a: add ebx, r15d
    *(bytes<0>*)<sym> = t926;

    // 0x18115f14d: cmp r9, rcx
    *(bytes<0>*)<sym> = t927;

    // 0x18115f150: adc ebx, r13d
    *(bytes<0>*)<sym> = t928;

    // 0x18115f153: sub ebx, r14d
    *(bytes<0>*)<sym> = t929;

    // 0x18115f181: mov edi, r15d
    *(bytes<0>*)<sym> = t930;

    // 0x18115f187: shr r9d, 0xa
    *(bytes<0>*)<sym> = t931;

    // 0x18115f18e: cmp rax, rdi
    *(bytes<0>*)<sym> = t932;

    // 0x18115f191: adc r9d, 0
    *(bytes<0>*)<sym> = t933;

    // 0x18115f1ad: mov qword ptr [rdi + rbx], r14
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v12678;

    // 0x18115f1e7: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t934;
    *(uint8_t*)0x7fff001fed76 = t935;
    *(uint8_t*)0x7fff001fed75 = t936;
    *(uint8_t*)0x7fff001fed74 = t937;
    *(uint8_t*)0x7fff001fed73 = t938;
    *(uint8_t*)0x7fff001fed72 = t939;
    *(uint8_t*)0x7fff001fed71 = t940;
    *(uint64_t*)0x7fff001fed70 = v12772;

    // 0x18115f280: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t941;
    *(uint8_t*)0x7fff001fec4e = t942;
    *(uint8_t*)0x7fff001fec4d = t943;
    *(uint8_t*)0x7fff001fec4c = t944;
    *(uint8_t*)0x7fff001fec4b = t945;
    *(uint8_t*)0x7fff001fec4a = t946;
    *(uint8_t*)0x7fff001fec49 = t947;
    *(uint64_t*)0x7fff001fec48 = v12930;

    // 0x18115f29e: mov r11d, edx
    *(bytes<0>*)<sym> = t948;

    // 0x18115f2a6: and r11d, ebx
    *(bytes<0>*)<sym> = t949;

    // 0x18115f2a9: shl r11d, 3
    *(bytes<0>*)<sym> = t950;

    // 0x18115f2ad: mov edi, edx
    *(bytes<0>*)<sym> = t948;

    // 0x18115f2af: and edi, 0x1ff000
    *(bytes<0>*)<sym> = t951;

    // 0x18115f2b5: lea edi, [r11 + rdi*8]
    *(bytes<0>*)<sym> = t952;

    // 0x18115f2c0: mov r10d, r9d
    *(bytes<0>*)<sym> = t953;

    // 0x18115f2c3: and r10d, ebx
    *(bytes<0>*)<sym> = t954;

    // 0x18115f2cc: shl r10d, 3
    *(bytes<0>*)<sym> = t955;

    // 0x18115f2d0: mov ebx, r9d
    *(bytes<0>*)<sym> = t953;

    // 0x18115f2d3: and ebx, 0xfffff000
    *(bytes<0>*)<sym> = t956;

    // 0x18115f2d9: lea ebx, [r10 + rbx*8]
    *(bytes<0>*)<sym> = t957;

    // 0x18115f2dd: mov r14d, edx
    *(bytes<0>*)<sym> = t948;

    // 0x18115f2e0: shr r14d, 0x15
    *(bytes<0>*)<sym> = t958;

    // 0x18115f2e4: and r14d, 7
    *(bytes<0>*)<sym> = t959;

    // 0x18115f2e8: or r14d, ebx
    *(bytes<0>*)<sym> = t960;

    // 0x18115f2eb: and ebx, 0xfffff8
    *(bytes<0>*)<sym> = t961;

    // 0x18115f2f1: cmp edi, r11d
    *(bytes<0>*)<sym> = t962;

    // 0x18115f2f4: adc r14d, 0
    *(bytes<0>*)<sym> = t963;

    // 0x18115f308: and r11d, r14d
    *(bytes<0>*)<sym> = t964;

    // 0x18115f30f: mov r14d, edx
    *(bytes<0>*)<sym> = t965;

    // 0x18115f312: and r14d, r15d
    *(bytes<0>*)<sym> = t966;

    // 0x18115f315: shr r9d, 0x15
    *(bytes<0>*)<sym> = t967;

    // 0x18115f319: and r9d, 7
    *(bytes<0>*)<sym> = t968;

    // 0x18115f31d: and edx, 0x1000
    *(bytes<0>*)<sym> = t969;

    // 0x18115f326: cmp r10d, ebx
    *(bytes<0>*)<sym> = t970;

    // 0x18115f32d: cmp r11d, ebx
    *(bytes<0>*)<sym> = t971;

    // 0x18115f330: lea r9d, [r9 + r14*8]
    *(bytes<0>*)<sym> = t972;

    // 0x18115f334: lea edx, [r9 + rdx*8]
    *(bytes<0>*)<sym> = t973;

    // 0x18115f338: adc r15d, edx
    *(bytes<0>*)<sym> = t974;

    // 0x18115f394: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13287;

    // 0x18115f40c: cmp rsi, r9
    *(bytes<0>*)<sym> = t975;

    // 0x18115f415: cmp rax, 0x10
    *(bytes<0>*)<sym> = t976;

    // 0x18115f419: adc ebx, ecx
    *(bytes<0>*)<sym> = t977;

    // 0x18115f41f: cmp rdi, rdx
    *(bytes<0>*)<sym> = t978;

    // 0x18115f434: adc r8d, 0
    *(bytes<0>*)<sym> = t979;

    // 0x18115f438: add r8d, ebx
    *(bytes<0>*)<sym> = t980;

    // 0x18115f46d: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t981;
    *(uint8_t*)0x7fff001fec66 = t982;
    *(uint8_t*)0x7fff001fec65 = t983;
    *(uint8_t*)0x7fff001fec64 = t984;
    *(uint8_t*)0x7fff001fec63 = t985;
    *(uint8_t*)0x7fff001fec62 = t986;
    *(uint8_t*)0x7fff001fec61 = t987;
    *(uint64_t*)0x7fff001fec60 = v13550;

    // 0x18115f4e9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t988;
    *(uint8_t*)0x7fff001fed46 = t989;
    *(uint8_t*)0x7fff001fed45 = t990;
    *(uint8_t*)0x7fff001fed44 = t991;
    *(uint8_t*)0x7fff001fed43 = t992;
    *(uint8_t*)0x7fff001fed42 = t993;
    *(uint8_t*)0x7fff001fed41 = t994;
    *(uint64_t*)0x7fff001fed40 = v13671;

    // 0x18115f539: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t995;
    *(uint8_t*)0x7fff001fed56 = t996;
    *(uint8_t*)0x7fff001fed55 = t997;
    *(uint8_t*)0x7fff001fed54 = t998;
    *(uint8_t*)0x7fff001fed53 = t999;
    *(uint8_t*)0x7fff001fed52 = t1000;
    *(uint8_t*)0x7fff001fed51 = t1001;
    *(uint64_t*)0x7fff001fed50 = v13773;

    // 0x18115f5b7: mov dword ptr [rbp - 0x1b0], esi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0xf;
    *(uint32_t*)0x7fff001fec80 = 0xf6f;

    // 0x18115f5c4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13917;

    // 0x18115f5d2: mov dword ptr [rbp - 0x22c], r14d
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0xf;
    *(uint8_t*)0x7fff001fec04 = 0x59;
    *(uint32_t*)0x7fff001fec04 = 0xf59;

    // 0x18115f60f: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v14018;

    // 0x18115f62a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1002;
    *(uint8_t*)0x7fff001fedfe = t1003;
    *(uint8_t*)0x7fff001fedfd = t1004;
    *(uint8_t*)0x7fff001fedfc = t1005;
    *(uint8_t*)0x7fff001fedfb = t1006;
    *(uint8_t*)0x7fff001fedfa = t1007;
    *(uint8_t*)0x7fff001fedf9 = t1008;
    *(uint64_t*)0x7fff001fedf8 = v14048;

    // 0x18115f639: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t1009;
    *(uint8_t*)0x7fff001fee0e = t1010;
    *(uint8_t*)0x7fff001fee0d = t1011;
    *(uint8_t*)0x7fff001fee0c = t1012;
    *(uint8_t*)0x7fff001fee0b = t1013;
    *(uint8_t*)0x7fff001fee0a = t1014;
    *(uint8_t*)0x7fff001fee09 = t1015;
    *(uint64_t*)0x7fff001fee08 = v14076;

    // 0x18115f664: mov dword ptr [rbp - 0x90], edi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18115f681: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f687: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f697: mov dword ptr [rbp - 0x148], esi
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x18115f6af: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x18115f6c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14313;

    // 0x18115f6d0: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v13832;

    // 0x18115f6f1: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xff6b9ff3;

    // 0x18115f6fb: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f729: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18115f735: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18115f740: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f74a: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f76d: shr qword ptr [rbp - 0x30], 0x32
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = 0x0;

    // 0x18115f774: cmp dword ptr [rbp - 0x10], r12d
    *(bytes<0>*)<sym> = 0xffffffe6;

    // 0x18115f780: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1a;

    // 0x18115f791: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f7a9: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f7c2: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115f848: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = t1016;
    *(uint8_t*)0x7fff001febbe = t1017;
    *(uint8_t*)0x7fff001febbd = t1018;
    *(uint8_t*)0x7fff001febbc = t1019;
    *(uint8_t*)0x7fff001febbb = t1020;
    *(uint8_t*)0x7fff001febba = t1021;
    *(uint8_t*)0x7fff001febb9 = t1022;
    *(uint64_t*)0x7fff001febb8 = v14978;

    // 0x18115f876: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v15042;

    // 0x18115f8a4: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v15112;

    // 0x18115f8b5: shl ecx, 0x18
    *(bytes<0>*)<sym> = t1023;

    // 0x18115f8b8: add ecx, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = t1024;

    // 0x18115f8fb: mov dword ptr [rbp - 0x13c], r8d
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x18115f90a: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v15214;

    // 0x18115f911: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v15267;

    // 0x18115f932: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15332;

    // 0x18115f941: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15367;

    // 0x18115f94b: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x18115f98a: and esi, ecx
    *(bytes<0>*)<sym> = t1025;

    // 0x18115f98f: add r11d, ecx
    *(bytes<0>*)<sym> = t1026;

    // 0x18115f992: add esi, esi
    *(bytes<0>*)<sym> = t1027;

    // 0x18115f997: sub r11d, esi
    *(bytes<0>*)<sym> = t1028;

    // 0x18115f9c6: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v15568;

    // 0x18115f9f5: and r14d, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x18115f9f8: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t1030;
    *(uint8_t*)0x7fff001fed9e = t1031;
    *(uint8_t*)0x7fff001fed9d = t1032;
    *(uint8_t*)0x7fff001fed9c = t1033;
    *(uint8_t*)0x7fff001fed9b = t1034;
    *(uint8_t*)0x7fff001fed9a = t1035;
    *(uint8_t*)0x7fff001fed99 = t1036;
    *(uint64_t*)0x7fff001fed98 = v15625;

    // 0x18115fa01: mov dword ptr [rbp - 0x224], ebx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x18115fa18: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15675;

    // 0x18115fa28: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15707;

    // 0x18115fa38: mov dword ptr [rbp - 0x128], ebx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x18115fa3e: and r10d, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x18115fa41: mov dword ptr [rbp - 0x220], r10d
    *(uint8_t*)0x7fff001fec13 = t1037;
    *(uint8_t*)0x7fff001fec12 = t1038;
    *(uint8_t*)0x7fff001fec11 = t1039;
    *(uint8_t*)0x7fff001fec10 = t1040;
    *(uint32_t*)0x7fff001fec10 = v15753;

    // 0x18115fa48: and r13d, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x18115fa4b: mov dword ptr [rbp - 0x21c], r13d
    *(uint8_t*)0x7fff001fec17 = t1041;
    *(uint8_t*)0x7fff001fec16 = t1042;
    *(uint8_t*)0x7fff001fec15 = t1043;
    *(uint8_t*)0x7fff001fec14 = t1044;
    *(uint32_t*)0x7fff001fec14 = v15768;

    // 0x18115fa52: and r12d, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x18115fa55: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t1045;
    *(uint8_t*)0x7fff001fed96 = t1046;
    *(uint8_t*)0x7fff001fed95 = t1047;
    *(uint8_t*)0x7fff001fed94 = t1048;
    *(uint8_t*)0x7fff001fed93 = t1049;
    *(uint8_t*)0x7fff001fed92 = t1050;
    *(uint8_t*)0x7fff001fed91 = t1051;
    *(uint64_t*)0x7fff001fed90 = v15784;

    // 0x18115fa5c: and eax, esi
    *(bytes<0>*)<sym> = t1029;

    // 0x18115fa5e: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = t1052;
    *(uint8_t*)0x7fff001fed12 = t1053;
    *(uint8_t*)0x7fff001fed11 = t1054;
    *(uint32_t*)0x7fff001fed10 = v15802;

    // 0x18115fa64: and edi, esi
    *(bytes<0>*)<sym> = t1055;

    // 0x18115fa66: mov dword ptr [rbp - 0xf8], edi
    *(uint8_t*)0x7fff001fed3b = t1056;
    *(uint8_t*)0x7fff001fed3a = t1057;
    *(uint8_t*)0x7fff001fed39 = t1058;
    *(uint32_t*)0x7fff001fed38 = v15817;

    // 0x18115fa6c: and r11d, esi
    *(bytes<0>*)<sym> = t1059;

    // 0x18115fa79: mov dword ptr [rbp - 0x130], r12d
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x18115fa8c: cmp dword ptr [rbp - 0x70], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fa95: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x18115fa9e: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115faaa: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fad4: mov dword ptr [rbp - 0x168], eax
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x18115fadc: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fae5: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fb0c: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18115fb12: mov dword ptr [rbp - 0x218], r15d
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x18115fb24: shr esi, 1
    *(bytes<0>*)<sym> = t1060;

    // 0x18115fb26: and esi, 0x7f
    *(bytes<0>*)<sym> = t1061;

    // 0x18115fb36: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fb3c: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18115fb41: cmp r8d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fb4b: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x18115fb5a: mov dword ptr [rbp - 0x20c], r13d
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x18115fb61: mov dword ptr [rbp - 0x210], ebx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x18115fb7a: mov dword ptr [rbp - 0x68], r8d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18115fb84: cmp edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fb8a: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18115fb92: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fb98: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x18115fbc4: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16021;

    // 0x18115fbce: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16050;

    // 0x18115fbf2: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18115fbfd: cmp dword ptr [rbp - 0x98], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fc06: mov dword ptr [rbp - 0x98], edx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18115fc16: cmp r13d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fc7b: cmp dword ptr [rbp - 0xa0], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fc8e: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v16495;

    // 0x18115fc99: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18115fcd6: mov dword ptr [rbp - 0xb8], ebx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18115fce3: mov dword ptr [rbp - 0x58], r8d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18115fd20: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16629;

    // 0x18115fd2d: cmp edx, dword ptr [rbp - 0x224]
    *(bytes<0>*)<sym> = v15753;

    // 0x18115fd33: adc eax, 0
    *(bytes<0>*)<sym> = t1062;

    // 0x18115fd3d: cmp edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18115fd71: shr ecx, 0x18
    *(bytes<0>*)<sym> = t1063;

    // 0x18115fd74: lea ecx, [rcx + rsi*2]
    *(bytes<0>*)<sym> = t1064;

    // 0x18115fd8b: cmp r11d, esi
    *(bytes<0>*)<sym> = t1065;

    // 0x18115fd95: and edx, 0x4d
    *(bytes<0>*)<sym> = t1066;

    // 0x18115fd98: cmp esi, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t1067;

    // 0x18115fdac: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0x22;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x3e;
    *(uint8_t*)0x7fff001fee43 = 0x52;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0xe6;
    *(uint64_t*)0x7fff001fee40 = v17121;

    // 0x18115fdb6: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1068;
    *(uint8_t*)0x7fff001fee4e = t1069;
    *(uint8_t*)0x7fff001fee4d = t1070;
    *(uint8_t*)0x7fff001fee4c = t1071;
    *(uint8_t*)0x7fff001fee4b = t1072;
    *(uint8_t*)0x7fff001fee4a = t1073;
    *(uint8_t*)0x7fff001fee49 = t1074;
    *(uint64_t*)0x7fff001fee48 = v17134;

    // 0x18115fdc1: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t1075;
    *(uint8_t*)0x7fff001fee7e = t1076;
    *(uint8_t*)0x7fff001fee7d = t1077;
    *(uint8_t*)0x7fff001fee7c = t1078;
    *(uint8_t*)0x7fff001fee7b = t1079;
    *(uint8_t*)0x7fff001fee7a = t1080;
    *(uint8_t*)0x7fff001fee79 = t1081;
    *(uint64_t*)0x7fff001fee78 = v17147;

    // 0x18115fdcc: mov qword ptr [rsi + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t1082;
    *(uint8_t*)0x7fff001feebe = t1083;
    *(uint8_t*)0x7fff001feebd = t1084;
    *(uint8_t*)0x7fff001feebc = t1085;
    *(uint8_t*)0x7fff001feebb = t1086;
    *(uint8_t*)0x7fff001feeba = t1087;
    *(uint8_t*)0x7fff001feeb9 = t1088;
    *(uint64_t*)0x7fff001feeb8 = v17160;

    // 0x18115fdd7: mov qword ptr [rsi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t1089;
    *(uint8_t*)0x7fff001feec6 = t1090;
    *(uint8_t*)0x7fff001feec5 = t1091;
    *(uint8_t*)0x7fff001feec4 = t1092;
    *(uint8_t*)0x7fff001feec3 = t1093;
    *(uint8_t*)0x7fff001feec2 = t1094;
    *(uint8_t*)0x7fff001feec1 = t1095;
    *(uint64_t*)0x7fff001feec0 = v17173;

    // 0x18115fde5: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v17186;

    // 0x18115fdf3: mov qword ptr [rsi + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t1096;
    *(uint8_t*)0x7fff001feefe = t1097;
    *(uint8_t*)0x7fff001feefd = t1098;
    *(uint8_t*)0x7fff001feefc = t1099;
    *(uint8_t*)0x7fff001feefb = t1100;
    *(uint8_t*)0x7fff001feefa = t1101;
    *(uint8_t*)0x7fff001feef9 = t1102;
    *(uint64_t*)0x7fff001feef8 = v17199;

    // 0x18115fe01: mov qword ptr [rsi + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t1103;
    *(uint8_t*)0x7fff001fef0e = t1104;
    *(uint8_t*)0x7fff001fef0d = t1105;
    *(uint8_t*)0x7fff001fef0c = t1106;
    *(uint8_t*)0x7fff001fef0b = t1107;
    *(uint8_t*)0x7fff001fef0a = t1108;
    *(uint8_t*)0x7fff001fef09 = t1109;
    *(uint64_t*)0x7fff001fef08 = v17212;

    // 0x18115fe0f: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1110;
    *(uint8_t*)0x7fff001fef36 = t1111;
    *(uint8_t*)0x7fff001fef35 = t1112;
    *(uint8_t*)0x7fff001fef34 = t1113;
    *(uint8_t*)0x7fff001fef33 = t1114;
    *(uint8_t*)0x7fff001fef32 = t1115;
    *(uint8_t*)0x7fff001fef31 = t1116;
    *(uint64_t*)0x7fff001fef30 = v17225;

    // 0x18115fe16: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t1117;

    // 0x18115fe19: adc eax, 0
    *(bytes<0>*)<sym> = t1118;

    // 0x18115fe1c: sub eax, ecx
    *(bytes<0>*)<sym> = t1119;

    // 0x18115fe1e: add eax, 0x4d
    *(bytes<0>*)<sym> = t1120;

    // 0x18115fe39: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17284;

    // 0x18115fe99: imul edx, esi
    *(bytes<0>*)<sym> = t1121;

    // 0x18115fea6: imul r8d, esi
    *(bytes<0>*)<sym> = t1122;

    // 0x18115feb7: imul r8d, esi
    *(bytes<0>*)<sym> = t1123;

    // 0x18115febb: imul ecx, esi
    *(bytes<0>*)<sym> = t1124;

    // 0x18115febe: imul esi, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1125;

    // 0x18115fec5: imul ebx, dword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = t1126;

    // 0x18115fecc: add ebx, esi
    *(bytes<0>*)<sym> = t1127;

    // 0x18115fece: add ebx, r9d
    *(bytes<0>*)<sym> = t1128;

    // 0x18115fed4: shr edx, 0xc
    *(bytes<0>*)<sym> = t1129;

    // 0x18115fed7: add edx, ebx
    *(bytes<0>*)<sym> = t1130;

    // 0x18115fedb: shr ecx, 0xc
    *(bytes<0>*)<sym> = t1131;

    // 0x18115fede: add ecx, edx
    *(bytes<0>*)<sym> = t1132;

    // 0x18115feef: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17481;

    // 0x18115ff0c: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17510;

    // 0x18115ff17: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17527;

    // 0x18115ff24: shl r9d, 0xc
    *(bytes<0>*)<sym> = t1133;

    // 0x18115ff28: add r9d, r8d
    *(bytes<0>*)<sym> = t1134;

    // 0x18115ff2b: shl esi, 0xc
    *(bytes<0>*)<sym> = t1135;

    // 0x18115ff2e: add esi, r9d
    *(bytes<0>*)<sym> = t1136;

    // 0x18115ff37: and r9d, r10d
    *(bytes<0>*)<sym> = t1137;

    // 0x18115ff3a: and r10d, esi
    *(bytes<0>*)<sym> = t1138;

    // 0x18115ff3f: cmp r8d, r9d
    *(bytes<0>*)<sym> = t1139;

    // 0x18115ff46: cmp r10d, r9d
    *(bytes<0>*)<sym> = t1140;

    // 0x18115ff49: adc edi, ecx
    *(bytes<0>*)<sym> = t1141;

    // 0x18115ff4e: shl r9d, 0x18
    *(bytes<0>*)<sym> = t1142;

    // 0x18115ff52: or r9d, r10d
    *(bytes<0>*)<sym> = t1143;

    // 0x18115ff76: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t1144;

    // 0x18115ff88: and eax, esi
    *(bytes<0>*)<sym> = t1145;

    // 0x18115ff8a: add eax, eax
    *(bytes<0>*)<sym> = t1146;

    // 0x18115ff8f: sub r8d, eax
    *(bytes<0>*)<sym> = t1147;

    // 0x18115ff9a: and r9d, eax
    *(bytes<0>*)<sym> = t1148;

    // 0x18115ff9d: and edx, eax
    *(bytes<0>*)<sym> = t1149;

    // 0x18115ff9f: mov dword ptr [rbp - 0x30], edx
    *(uint8_t*)0x7fff001fee03 = t1150;
    *(uint8_t*)0x7fff001fee02 = t1151;
    *(uint8_t*)0x7fff001fee01 = t1152;
    *(uint32_t*)0x7fff001fee00 = v17783;

    // 0x18115ffa7: and r8d, eax
    *(bytes<0>*)<sym> = t1153;

    // 0x18115ffe1: shr r14d, 1
    *(bytes<0>*)<sym> = t1154;

    // 0x18115ffe4: and r14d, 0x7f
    *(bytes<0>*)<sym> = t1155;

    // 0x18115ffeb: cmp dword ptr [rbp - 0x128], ebx
    *(bytes<0>*)<sym> = 0xffeee10a;

    // 0x18115fff8: cmp dword ptr [rbp - 0x158], ecx
    *(bytes<0>*)<sym> = 0xffeee10a;

    // 0x181160004: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181160018: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18116002b: add r14d, eax
    *(bytes<0>*)<sym> = t1156;

    // 0x181160063: and edi, edx
    *(bytes<0>*)<sym> = t1157;

    // 0x181160065: and edi, ecx
    *(bytes<0>*)<sym> = t1158;

    // 0x181160081: cmp edx, r9d
    *(bytes<0>*)<sym> = t1159;

    // 0x181160084: adc r14d, 0
    *(bytes<0>*)<sym> = t1160;

    // 0x181160096: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t1161;
    *(uint8_t*)0x7fff001fef66 = t1162;
    *(uint8_t*)0x7fff001fef65 = t1163;
    *(uint8_t*)0x7fff001fef64 = t1164;
    *(uint8_t*)0x7fff001fef63 = t1165;
    *(uint8_t*)0x7fff001fef62 = t1166;
    *(uint8_t*)0x7fff001fef61 = t1167;
    *(uint64_t*)0x7fff001fef60 = v18236;

    // 0x1811600a4: cmp edx, r8d
    *(bytes<0>*)<sym> = t1168;

    // 0x1811600a7: sbb r14d, edi
    *(bytes<0>*)<sym> = t1169;

    // 0x18116011c: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18395;

    // 0x1811601df: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v18619;

    // 0x1811601e7: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v18611;

    // 0x1811602b2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v18842;

    // 0x1811602e1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v18895;

    // 0x1803ec2d2: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1803ec2d7;

    // 0x1803ec2df: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1803ec2e4;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t1170;
    *(uint8_t*)0x7fff001feff6 = t1171;
    *(uint8_t*)0x7fff001feff5 = t1172;
    *(uint8_t*)0x7fff001feff4 = t1173;
    *(uint8_t*)0x7fff001feff3 = t1174;
    *(uint8_t*)0x7fff001feff2 = t1175;
    *(uint8_t*)0x7fff001feff1 = t1176;
    *(uint64_t*)0x7fff001feff0 = v19124;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t1177;
    *(uint8_t*)0x7fff001fefee = t1178;
    *(uint8_t*)0x7fff001fefed = t1179;
    *(uint8_t*)0x7fff001fefec = t1180;
    *(uint8_t*)0x7fff001fefeb = t1181;
    *(uint8_t*)0x7fff001fefea = t1182;
    *(uint8_t*)0x7fff001fefe9 = t1183;
    *(uint64_t*)0x7fff001fefe8 = v19128;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t1184;
    *(uint8_t*)0x7fff001fefe6 = t1185;
    *(uint8_t*)0x7fff001fefe5 = t1186;
    *(uint8_t*)0x7fff001fefe4 = t1187;
    *(uint8_t*)0x7fff001fefe3 = t1188;
    *(uint8_t*)0x7fff001fefe2 = t1189;
    *(uint8_t*)0x7fff001fefe1 = t1190;
    *(uint64_t*)0x7fff001fefe0 = v19148;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v19138;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1191;
    *(uint8_t*)0x7fff001fefd6 = t1192;
    *(uint8_t*)0x7fff001fefd5 = t1193;
    *(uint8_t*)0x7fff001fefd4 = t1194;
    *(uint8_t*)0x7fff001fefd3 = t1195;
    *(uint8_t*)0x7fff001fefd2 = t1196;
    *(uint8_t*)0x7fff001fefd1 = t1197;
    *(uint64_t*)0x7fff001fefd0 = v19144;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = t1198;
    *(uint8_t*)0x7fff001fefce = t1199;
    *(uint8_t*)0x7fff001fefcd = t1200;
    *(uint8_t*)0x7fff001fefcc = t1201;
    *(uint8_t*)0x7fff001fefcb = t1202;
    *(uint8_t*)0x7fff001fefca = t1203;
    *(uint8_t*)0x7fff001fefc9 = t1204;
    *(uint64_t*)0x7fff001fefc8 = v19102;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1205;
    *(uint8_t*)0x7fff001fefc6 = t1206;
    *(uint8_t*)0x7fff001fefc5 = t1207;
    *(uint8_t*)0x7fff001fefc4 = t1208;
    *(uint8_t*)0x7fff001fefc3 = t1209;
    *(uint8_t*)0x7fff001fefc2 = t1210;
    *(uint8_t*)0x7fff001fefc1 = t1211;
    *(uint64_t*)0x7fff001fefc0 = v19136;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x2bb11267f88dc272: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1212;
    *(uint8_t*)0x2bb11267f88dc272 = t1212;

    // 0x2bb11267f88dc274: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1213;
    *(uint8_t*)0x2bb11267f88dc272 = t1213;

    // 0x2bb11267f88dc276: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1214;
    *(uint8_t*)0x2bb11267f88dc272 = t1214;

    // 0x2bb11267f88dc278: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1215;
    *(uint8_t*)0x2bb11267f88dc272 = t1215;

    // 0x2bb11267f88dc27a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1216;
    *(uint8_t*)0x2bb11267f88dc272 = t1216;

    // 0x2bb11267f88dc27c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1217;
    *(uint8_t*)0x2bb11267f88dc272 = t1217;

    // 0x2bb11267f88dc27e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1218;
    *(uint8_t*)0x2bb11267f88dc272 = t1218;

    // 0x2bb11267f88dc280: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1219;
    *(uint8_t*)0x2bb11267f88dc272 = t1219;

    // 0x2bb11267f88dc282: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1220;
    *(uint8_t*)0x2bb11267f88dc272 = t1220;

    // 0x2bb11267f88dc284: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1221;
    *(uint8_t*)0x2bb11267f88dc272 = t1221;

    // 0x2bb11267f88dc286: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1222;
    *(uint8_t*)0x2bb11267f88dc272 = t1222;

    // 0x2bb11267f88dc288: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1223;
    *(uint8_t*)0x2bb11267f88dc272 = t1223;

    // 0x2bb11267f88dc28a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1224;
    *(uint8_t*)0x2bb11267f88dc272 = t1224;

    // 0x2bb11267f88dc28c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1225;
    *(uint8_t*)0x2bb11267f88dc272 = t1225;

    // 0x2bb11267f88dc28e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1226;
    *(uint8_t*)0x2bb11267f88dc272 = t1226;

    // 0x2bb11267f88dc290: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1227;
    *(uint8_t*)0x2bb11267f88dc272 = t1227;

    // 0x2bb11267f88dc292: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1228;
    *(uint8_t*)0x2bb11267f88dc272 = t1228;

    // 0x2bb11267f88dc294: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1229;
    *(uint8_t*)0x2bb11267f88dc272 = t1229;

    // 0x2bb11267f88dc296: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1230;
    *(uint8_t*)0x2bb11267f88dc272 = t1230;

    // 0x2bb11267f88dc298: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1231;
    *(uint8_t*)0x2bb11267f88dc272 = t1231;

    // 0x2bb11267f88dc29a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1232;
    *(uint8_t*)0x2bb11267f88dc272 = t1232;

    // 0x2bb11267f88dc29c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1233;
    *(uint8_t*)0x2bb11267f88dc272 = t1233;

    // 0x2bb11267f88dc29e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1234;
    *(uint8_t*)0x2bb11267f88dc272 = t1234;

    // 0x2bb11267f88dc2a0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1235;
    *(uint8_t*)0x2bb11267f88dc272 = t1235;

    // 0x2bb11267f88dc2a2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1236;
    *(uint8_t*)0x2bb11267f88dc272 = t1236;

    // 0x2bb11267f88dc2a4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1237;
    *(uint8_t*)0x2bb11267f88dc272 = t1237;

    // 0x2bb11267f88dc2a6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1238;
    *(uint8_t*)0x2bb11267f88dc272 = t1238;

    // 0x2bb11267f88dc2a8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1239;
    *(uint8_t*)0x2bb11267f88dc272 = t1239;

    // 0x2bb11267f88dc2aa: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1240;
    *(uint8_t*)0x2bb11267f88dc272 = t1240;

    // 0x2bb11267f88dc2ac: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1241;
    *(uint8_t*)0x2bb11267f88dc272 = t1241;

    // 0x2bb11267f88dc2ae: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1242;
    *(uint8_t*)0x2bb11267f88dc272 = t1242;

    // 0x2bb11267f88dc2b0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1243;
    *(uint8_t*)0x2bb11267f88dc272 = t1243;

    // 0x2bb11267f88dc2b2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1244;
    *(uint8_t*)0x2bb11267f88dc272 = t1244;

    // 0x2bb11267f88dc2b4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1245;
    *(uint8_t*)0x2bb11267f88dc272 = t1245;

    // 0x2bb11267f88dc2b6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1246;
    *(uint8_t*)0x2bb11267f88dc272 = t1246;

    // 0x2bb11267f88dc2b8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1247;
    *(uint8_t*)0x2bb11267f88dc272 = t1247;

    // 0x2bb11267f88dc2ba: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1248;
    *(uint8_t*)0x2bb11267f88dc272 = t1248;

    // 0x2bb11267f88dc2bc: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1249;
    *(uint8_t*)0x2bb11267f88dc272 = t1249;

    // 0x2bb11267f88dc2be: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1250;
    *(uint8_t*)0x2bb11267f88dc272 = t1250;

    // 0x2bb11267f88dc2c0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1251;
    *(uint8_t*)0x2bb11267f88dc272 = t1251;

    // 0x2bb11267f88dc2c2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t1252;
    *(uint8_t*)0x2bb11267f88dc272 = t1252;
```
