# Devirtualized pseudocode — chain bdll_1803f2ed3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f2ed3` |
| seed | `0x3cb94af735085546` |
| insns_emulated | `4000` |
| expected_insns | `2985` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb302d9679ea96f42` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1649 |
| raw mem_writes | 5978 |
| stmts after lifting | 3359 |
| constant-only writes before fold | 1547 |
| constant-only writes after fold  | 1547 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 942 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.01 |

## Final register state (meta.final_regs)

```
   rax = 0xa0a2168b2eb1afe0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xb302d9679ea96f44
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = zext<?>(v3898)
    t3 = zext<?>(v3901)
    t4 = zext<?>(v3916)
    t5 = zext<?>(v3919)
    t6 = (v3927 >> 0x17)
    t7 = zext<?>(v3938)
    t8 = zext<?>(v3943)
    t9 = concat(0x0, ((v3967 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3975)
   t11 = (v3986 << 0x17)
   t12 = (v3988 | v3920)
   t13 = (v4002 >> 0x2e)
   t14 = concat(0x0, ((v4036 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v4040)
   t16 = zext<?>(v4061)
   t17 = (v4062 << 0x2e)
   t18 = (v3995 & v4077)
   t19 = (v4079 | v4070)
   t20 = (v4097 - v4086)
   t21 = (v4086 - v4093)
   t22 = zext<?>(v4135)
   t23 = zext<?>(v4305)
   t24 = zext<?>(v4329)
   t25 = zext<?>(v4355)
   t26 = concat(0x0, (((~(v4372) & ~(v4376)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4399)
   t28 = zext<?>(v4404)
   t29 = concat(0x0, (((~(v4421) & ~(v4425)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4429)
   t31 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4456)
   t33 = zext<?>(v4464)
   t34 = zext<?>(v4472)
   t35 = zext<?>(v4481)
   t36 = zext<?>(v4492)
   t37 = concat(0x0, ((v4509 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4517)
   t39 = concat(0x0, ((v4532 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4536)
   t41 = zext<?>(v4544)
   t42 = zext<?>(v4553)
   t43 = zext<?>(v4561)
   t44 = zext<?>(v4571)
   t45 = zext<?>(v4574)
   t46 = concat(0x0, ((v4595 == 0) ? 0x1 : 0x0))
   t47 = zext<?>(v4599)
   t48 = zext<?>(v4610)
   t49 = concat(0x0, ((v4638 == 0) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v4638 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4644)
   t52 = zext<?>(v4652)
   t53 = zext<?>(v4662)
   t54 = zext<?>(v4673)
   t55 = concat(0x0, (((~(v4701) & ~(v4705)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4709)
   t57 = zext<?>(v4712)
   t58 = zext<?>(v4742)
   t59 = concat(0x0, (((~(v4759) & ~(v4763)) == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, ((v4772 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4778)
   t62 = zext<?>(v4786)
   t63 = zext<?>(v4802)
   t64 = zext<?>(v4811)
   t65 = zext<?>(v4833)
   t66 = zext<?>(v4841)
   t67 = concat(extract<63:8>(v4849), (extract<7:0>(v4841) & extract<7:0>(v4561)))
   t68 = concat(extract<63:8>(v4849), ((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561)))
   t69 = (v4400 << 0x17)
   t70 = (v4874 | v4356)
   t71 = (v4473 << 0x2e)
   t72 = (v4881 & v4895)
   t73 = (v4897 | v4888)
   t74 = (v4913 ^ v4911)
   t75 = (v4915 * v4911)
   t76 = (v4926 >> 0x3c)
   t77 = (v4935 >> 0x20)
   t78 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
   t79 = (v4953 ^ v4951)
   t80 = (v4955 * v4951)
   t81 = (v4966 >> 0x3c)
   t82 = (v4975 >> 0x20)
   t83 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t84 = (v4944 ^ v4922)
   t85 = (v4991 * v4911)
   t86 = (v4984 ^ v4962)
   t87 = (v5002 * v4951)
   t88 = (v4998 ^ v5009)
   t89 = (v5020 ^ v5013)
   t90 = (v5031 ^ v5029)
   t91 = (v5033 * v5029)
   t92 = (v5044 >> 0x3c)
   t93 = (v5053 >> 0x20)
   t94 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
   t95 = (v5062 ^ v5040)
   t96 = (v5069 * v5029)
   t97 = (v5076 ^ v5009)
   t98 = (v5087 ^ v5080)
   t99 = (v5089 | v5022)
  t100 = (v4904 ^ v5103)
  t101 = (v5105 * v5103)
  t102 = (v5116 >> 0x3c)
  t103 = (v5125 >> 0x20)
  t104 = (v5127 >> (zext<64>(extract<7:0>(v5118)) & 0x3f))
  t105 = (v5134 ^ v5112)
  t106 = (v5141 * v5103)
  t107 = (v5148 ^ v5009)
  t108 = (v5159 ^ v5152)
  t109 = (v5161 | v5096)
  t110 = concat(extract<63:8>(v4849), ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561))))
  t111 = concat(extract<63:8>(v5168), ((v5173 == 0) ? 0x1 : 0x0))
  t112 = concat(extract<63:8>(v5168), (((v5173 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561)))))
  t113 = concat(extract<63:8>(v5186), (extract<7:0>(v4841) & (((v5173 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561))))))
  t114 = concat(extract<63:8>(v5186), ((extract<7:0>(v4841) & (((v5173 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561))))) ^ (((v5173 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561))))))
  t115 = zext<?>(v5203)
  t116 = (v5204 | v3702)
  t117 = (v4099 * v5217)
  t118 = (v5224 + v4107)
  t119 = (v5350 - v5242)
  t120 = (v5362 - v5348)
  t121 = (v5396 | v5217)
  t122 = (v5570 | v5563)
  t123 = (v5577 * v5364)
  t124 = (v5584 + v5352)
  t125 = zext<?>(v5600)
  t126 = zext<?>(v5605)
  t127 = concat(0x0, ((v5622 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5632)
  t129 = (v5635 << 0x17)
  t130 = (v5637 | v5606)
  t131 = concat(0x0, ((v5663 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v5667)
  t133 = zext<?>(v5679)
  t134 = (v5680 << 0x2e)
  t135 = (v5644 & v5695)
  t136 = (v5697 | v5688)
  t137 = (v5845 - v5776)
  t138 = (v5776 - v5675)
  t139 = (v5217 | v5901)
  t140 = (v6126 | v6117)
  t141 = (v6140 * v6133)
  t142 = (v6142 + v5855)
  t143 = zext<?>(v6500)
  t144 = zext<?>(v6507)
  t145 = concat(0x0, (((~(v6524) & ~(v6528)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6534)
  t147 = zext<?>(v6543)
  t148 = zext<?>(v6561)
  t149 = zext<?>(v6580)
  t150 = zext<?>(v6607)
  t151 = zext<?>(v6622)
  t152 = zext<?>(v6630)
  t153 = zext<?>(v6639)
  t154 = zext<?>(v6657)
  t155 = zext<?>(v6666)
  t156 = concat(0x0, (((~(v6685) & ~(v6689)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6726)
  t158 = zext<?>(v6754)
  t159 = zext<?>(v6763)
  t160 = zext<?>(v6771)
  t161 = concat(extract<63:8>(v6781), (extract<7:0>(v4841) & extract<7:0>(v6771)))
  t162 = concat(extract<63:8>(v6781), ((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771)))
  t163 = (v6616 << 0x17)
  t164 = (v6797 | v6581)
  t165 = zext<?>(v6811)
  t166 = (v6812 << 0x2e)
  t167 = (v6804 & v6827)
  t168 = (v6829 | v6820)
  t169 = (v6845 ^ v6843)
  t170 = (v6847 * v6843)
  t171 = (v6858 >> 0x3c)
  t172 = (v6867 >> 0x20)
  t173 = (v6869 >> (zext<64>(extract<7:0>(v6860)) & 0x3f))
  t174 = (v6876 ^ v6854)
  t175 = (v6892 ^ v6890)
  t176 = (v6894 * v6890)
  t177 = (v6905 >> 0x3c)
  t178 = (v6914 >> 0x20)
  t179 = (v6916 >> (zext<64>(extract<7:0>(v6907)) & 0x3f))
  t180 = (v6883 * v6843)
  t181 = (v6923 ^ v6901)
  t182 = (v6934 * v6890)
  t183 = (v6941 ^ v6930)
  t184 = (v6954 ^ v6952)
  t185 = (v6956 * v6952)
  t186 = (v6967 >> 0x3c)
  t187 = (v6976 >> 0x20)
  t188 = (v6978 >> (zext<64>(extract<7:0>(v6969)) & 0x3f))
  t189 = (v6992 ^ v6945)
  t190 = (v6985 ^ v6963)
  t191 = (v7001 * v6952)
  t192 = (v7008 ^ v6930)
  t193 = (v7019 ^ v7012)
  t194 = (v7021 | v6994)
  t195 = (v6836 ^ v7035)
  t196 = (v7037 * v7035)
  t197 = (v7048 >> 0x3c)
  t198 = (v7057 >> 0x20)
  t199 = (v7059 >> (zext<64>(extract<7:0>(v7050)) & 0x3f))
  t200 = (v7066 ^ v7044)
  t201 = (v7073 * v7035)
  t202 = (v7080 ^ v6930)
  t203 = (v7091 ^ v7084)
  t204 = (v7093 | v7028)
  t205 = concat(extract<63:8>(v7028), ((v7105 == 0) ? 0x1 : 0x0))
  t206 = (v6491 | v6133)
  t207 = concat(extract<63:8>(v6781), ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771))))
  t208 = concat(extract<63:8>(v7028), (((v7105 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771)))))
  t209 = concat(extract<63:8>(v7125), (extract<7:0>(v4841) & (((v7105 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771))))))
  t210 = concat(extract<63:8>(v7125), ((extract<7:0>(v4841) & (((v7105 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771))))) ^ (((v7105 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771))))))
  t211 = zext<?>(v7142)
  t212 = (v7109 | v7143)
  t213 = (v7145 * v6175)
  t214 = (v7166 + v7152)
  t215 = zext<?>(v7201)
  t216 = zext<?>(v7212)
  t217 = zext<?>(v7230)
  t218 = (v7231 << 0x17)
  t219 = (v7241 | v7213)
  t220 = zext<?>(v7255)
  t221 = zext<?>(v7273)
  t222 = (v7274 << 0x2e)
  t223 = (v7248 & v7289)
  t224 = (v7291 | v7282)
  t225 = (v8420 ^ v8416)
  t226 = (v8422 * v8416)
  t227 = (v8433 >> 0x3c)
  t228 = (v8442 >> 0x20)
  t229 = (v8444 >> (zext<64>(extract<7:0>(v8435)) & 0x3f))
  t230 = (v8451 ^ v8429)
  t231 = (v8476 * v8416)
  t232 = (v8489 ^ v8487)
  t233 = (v8491 * v8487)
  t234 = (v8502 >> 0x3c)
  t235 = (v8511 >> 0x20)
  t236 = (v8513 >> (zext<64>(extract<7:0>(v8504)) & 0x3f))
  t237 = (v8520 ^ v8498)
  t238 = (v8527 * v8487)
  t239 = (v8534 ^ v8483)
  t240 = (v8547 ^ v8545)
  t241 = (v8549 * v8545)
  t242 = (v8560 >> 0x3c)
  t243 = (v8569 >> 0x20)
  t244 = (v8571 >> (zext<64>(extract<7:0>(v8562)) & 0x3f))
  t245 = (v8585 ^ v8538)
  t246 = (v8578 ^ v8556)
  t247 = (v8594 * v8545)
  t248 = (v8601 ^ v8483)
  t249 = (v8612 ^ v8605)
  t250 = concat(extract<63:8>(v8623), (v5202 & 0x1))
  t251 = zext<?>(v8633)
  t252 = (v8614 | v8587)
  t253 = concat(extract<63:8>(v8662), ((v8667 == 1) ? 0x1 : 0x0))
  t254 = (v8673 ^ v8671)
  t255 = (v8675 * v8671)
  t256 = (v8686 >> 0x3c)
  t257 = (v8695 >> 0x20)
  t258 = (v8697 >> (zext<64>(extract<7:0>(v8688)) & 0x3f))
  t259 = (v8704 ^ v8682)
  t260 = (v8728 * v8671)
  t261 = concat(extract<63:8>(v8662), (((v8667 == 1) ? 0x1 : 0x0) & 0x1))
  t262 = (v8735 ^ v8483)
  t263 = concat(0x0, ((v8761 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v8768)
  t265 = zext<?>(v8771)
  t266 = (v8783 ^ v8781)
  t267 = (v8785 * v8781)
  t268 = (v8796 >> 0x3c)
  t269 = (v8805 >> 0x20)
  t270 = (v8807 >> (zext<64>(extract<7:0>(v8798)) & 0x3f))
  t271 = (v8814 ^ v8792)
  t272 = (v8821 * v8781)
  t273 = (v8870 ^ v8483)
  t274 = (v8874 - v7367)
  t275 = (v8910 - v8918)
  t276 = (v8940 + v8930)
  t277 = (v8970 + v8962)
  t278 = zext<?>(v8988)
  t279 = (v8972 * v8989)
  t280 = (v9019 - v9007)
  t281 = (v9035 + v9027)
  t282 = zext<?>(v9056)
  t283 = (v9089 - v9007)
  t284 = (v9097 - v9064)
  t285 = (v9113 + v9105)
  t286 = (v9155 + v9007)
  t287 = (v9163 + v9064)
  t288 = (v9179 + v9171)
  t289 = (v9115 * v9057)
  t290 = (v9181 + v9189)
  t291 = (v9245 ^ v9241)
  t292 = (v9247 * v9241)
  t293 = (v9258 >> 0x3c)
  t294 = (v9267 >> 0x20)
  t295 = (v9269 >> (zext<64>(extract<7:0>(v9260)) & 0x3f))
  t296 = (v9276 ^ v9254)
  t297 = (v9290 * v9241)
  t298 = (v9303 ^ v9301)
  t299 = (v9305 * v9301)
  t300 = (v9316 >> 0x3c)
  t301 = (v9325 >> 0x20)
  t302 = (v9327 >> (zext<64>(extract<7:0>(v9318)) & 0x3f))
  t303 = (v9334 ^ v9312)
  t304 = (v9341 * v9301)
  t305 = (v9348 ^ v9297)
  t306 = (v9370 ^ v9352)
  t307 = (v9372 + v9390)
  t308 = zext<?>(v9396)
  t309 = zext<?>(v9399)
  t310 = zext<?>(v9407)
  t311 = zext<?>(v9416)
  t312 = zext<?>(v9423)
  t313 = (v9432 >> 0x16)
  t314 = (v9441 >> 0x16)
  t315 = zext<?>(v9450)
  t316 = (v9479 | v9057)
  t317 = (v9481 | v9472)
  t318 = (v9508 | v8989)
  t319 = (v9510 | v9488)
  t320 = (v9462 * v9526)
  t321 = (v9556 - v3864)
  t322 = (v9506 | v9577)
  t323 = (v9595 * v9558)
  t324 = zext<?>(v9619)
  t325 = zext<?>(v9624)
  t326 = zext<?>(v9632)
  t327 = zext<?>(v9640)
  t328 = (v9617 >> 0x17)
  t329 = (v9655 >> 0x17)
  t330 = zext<?>(v9664)
  t331 = zext<?>(v9667)
  t332 = concat(0x0, (((~(v9686) & ~(v9690)) == 1) ? 0x1 : 0x0))
  t333 = concat(0x0, (((~(v9703) & ~(v9707)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v9711)
  t335 = zext<?>(v9722)
  t336 = zext<?>(v9730)
  t337 = zext<?>(v9739)
  t338 = zext<?>(v9748)
  t339 = (v9740 << 0x17)
  t340 = (v9641 | v9756)
  t341 = (v9772 >> 0x2d)
  t342 = (v9392 >> 0x2d)
  t343 = zext<?>(v9790)
  t344 = (v9798 >> 0x2e)
  t345 = (v9781 >> 0x2e)
  t346 = concat(0x0, (((~(v9823) & ~(v9827)) == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v9831)
  t348 = concat(0x0, ((v9852 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v9856)
  t350 = zext<?>(v9864)
  t351 = concat(0x0, (((~(v9881) & ~(v9885)) == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v9889)
  t353 = zext<?>(v9898)
  t354 = concat(0x0, ((v9919 == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v9923)
  t356 = zext<?>(v9931)
  t357 = zext<?>(v9939)
  t358 = zext<?>(v9948)
  t359 = zext<?>(v9957)
  t360 = zext<?>(v9966)
  t361 = (v9967 << 0x2e)
  t362 = (v9763 & v9982)
  t363 = (v9984 | v9975)
  t364 = (v10009 - v10011)
  t365 = (v10013 - v9613)
  t366 = (v10029 - v9613)
  t367 = (v9613 + v10011)
  t368 = (v10041 * v10043)
  t369 = (v10039 + v10045)
  t370 = (v10031 - v10045)
  t371 = (v10021 - v10045)
  t372 = (v10049 + v10075)
  t373 = (v10065 - v10075)
  t374 = (v10087 * v10095)
  t375 = (v10097 + v10079)
  t376 = (v10120 - v10113)
  t377 = (v10122 + v10130)
  t378 = (v10140 * v10132)
  t379 = (v10146 - v10113)
  t380 = (v10148 - v10142)
  t381 = (v10156 + v10130)
  t382 = (v10184 * v10043)
  t383 = (v10190 - v10142)
  t384 = (v10192 - v10186)
  t385 = (v10172 - v10186)
  t386 = (v10216 + v10186)
  t387 = (v10208 - v10232)
  t388 = (v10224 + v10232)
  t389 = (v10236 * v10095)
  t390 = (v10244 + v10252)
  t391 = (v10281 | v10043)
  t392 = (v10288 | v9488)
  t393 = (v10304 - v10302)
  t394 = (v10316 * v10306)
  t395 = (v10323 + v10302)
  t396 = (v10346 ^ v3877)
  t397 = (v10361 - v10354)
  t398 = (v10363 * v9526)
  t399 = (v10371 + v10354)
  t400 = (v10403 & 0xffffffffffffff00)
  t401 = (v10412 | v10405)
  t402 = (v10423 * v10421)
  t403 = (v10414 * v10471)
  t404 = (v10497 - v10515)
  t405 = (v10011 + v10519)
  t406 = (v10505 - v10515)
  t407 = (v10675 + v10519)
  t408 = (v10709 + v10701)
  t409 = (v10719 ^ v9352)
  t410 = (v10721 + v10519)
  t411 = (v10776 * v8634)
  t412 = (v10760 - v10778)
  t413 = (v10790 + v10782)
  t414 = (v10515 + v10479)
  t415 = (v10768 - v10778)
  t416 = (v10816 + v10778)
  t417 = (v10840 * v10842)
  t418 = (v10824 - v10844)
  t419 = (v10792 - v10844)
  t420 = (v10832 + v10844)
  t421 = (v10856 - v10874)
  t422 = (v10864 + v10874)
  t423 = (v10878 * v10894)
  t424 = (v10886 + v10896)
  t425 = (v10919 - v10917)
  t426 = concat(extract<63:8>(v10900), 0x0)
  t427 = (v11045 * v10921)
  t428 = (v11052 + v10917)
  t429 = (v11117 << 0x17)
  t430 = (v11126 | v11119)
  t431 = (v11128 & v11135)
  t432 = (v11144 << 0x2e)
  t433 = (v11137 | v11146)
  t434 = (v11153 * v11075)
  t435 = (v11188 - v11182)
  t436 = (v11172 - v11210)
  t437 = (v11220 * v11236)
  t438 = (v11228 - v11182)
  t439 = (v11250 - v11238)
  t440 = (v11258 + v11266)
  t441 = -(v11182)
  t442 = (v11212 + v11238)
  t443 = (v11284 - v11238)
  t444 = (v11308 * v11043)
  t445 = (v11292 + v11310)
  t446 = (v11300 - v11310)
  t447 = (v11268 - v11310)
  t448 = (v11314 + v11338)
  t449 = (v11350 - v11338)
  t450 = (v11352 * v10894)
  t451 = (v11360 + v11342)
  t452 = (v11591 * v11043)
  t453 = (v11581 - v11593)
  t454 = (v11573 + v11597)
  t455 = (v11597 - v11613)
  t456 = (v11617 + v11589)
  t457 = (v11625 * v10894)
  t458 = (v11645 + v11593)
  t459 = (v11653 + v11613)
  t460 = (v11661 + v11633)
  t461 = (v11677 + v11669)
  t462 = (v11679 + v9204)
  t463 = (v11873 * v11871)
  t464 = (v11879 >> 0x20)
  t465 = (v11888 >> 0x3c)
  t466 = (v11881 >> (zext<64>(extract<7:0>(v11890)) & 0x3f))
  t467 = (v11897 ^ v11875)
  t468 = (v11906 * v11871)
  t469 = (v11913 ^ v11869)
  t470 = (v11924 * v11917)
  t471 = -(v11926)
  t472 = (v11942 * v11917)
  t473 = -(v11944)
  t474 = (v11960 * v11917)
  t475 = -(v11962)
  t476 = (v11978 * v11917)
  t477 = (v11984 ^ v11869)
  t478 = (v11986 ^ v11980)
  t479 = (v12000 * v11917)
  t480 = (v12006 - v12002)
  t481 = extract<63:56>(v2059)
  t482 = extract<55:48>(v2059)
  t483 = extract<47:40>(v2059)
  t484 = extract<39:32>(v2059)
  t485 = extract<31:24>(v2059)
  t486 = extract<23:16>(v2059)
  t487 = extract<15:8>(v2059)
  t488 = extract<63:56>(v2050)
  t489 = extract<55:48>(v2050)
  t490 = extract<47:40>(v2050)
  t491 = extract<39:32>(v2050)
  t492 = extract<31:24>(v2050)
  t493 = extract<23:16>(v2050)
  t494 = extract<15:8>(v2050)
  t495 = extract<63:56>(v2056)
  t496 = extract<55:48>(v2056)
  t497 = extract<47:40>(v2056)
  t498 = extract<39:32>(v2056)
  t499 = extract<31:24>(v2056)
  t500 = extract<23:16>(v2056)
  t501 = extract<15:8>(v2056)
  t502 = extract<63:56>(v2048)
  t503 = extract<55:48>(v2048)
  t504 = extract<47:40>(v2048)
  t505 = extract<39:32>(v2048)
  t506 = extract<31:24>(v2048)
  t507 = extract<23:16>(v2048)
  t508 = extract<15:8>(v2048)
  t509 = extract<63:56>(v2049)
  t510 = extract<55:48>(v2049)
  t511 = extract<47:40>(v2049)
  t512 = extract<39:32>(v2049)
  t513 = extract<31:24>(v2049)
  t514 = extract<23:16>(v2049)
  t515 = extract<15:8>(v2049)
  t516 = extract<63:56>(v2055)
  t517 = extract<55:48>(v2055)
  t518 = extract<47:40>(v2055)
  t519 = extract<39:32>(v2055)
  t520 = extract<31:24>(v2055)
  t521 = extract<23:16>(v2055)
  t522 = extract<15:8>(v2055)
  t523 = extract<63:56>(v2054)
  t524 = extract<55:48>(v2054)
  t525 = extract<47:40>(v2054)
  t526 = extract<39:32>(v2054)
  t527 = extract<31:24>(v2054)
  t528 = extract<23:16>(v2054)
  t529 = extract<15:8>(v2054)
  t530 = extract<63:56>(v2051)
  t531 = extract<55:48>(v2051)
  t532 = extract<47:40>(v2051)
  t533 = extract<39:32>(v2051)
  t534 = extract<31:24>(v2051)
  t535 = extract<23:16>(v2051)
  t536 = extract<15:8>(v2051)
  t537 = extract<63:56>(v2247)
  t538 = extract<55:48>(v2247)
  t539 = extract<47:40>(v2247)
  t540 = extract<39:32>(v2247)
  t541 = extract<31:24>(v2247)
  t542 = extract<23:16>(v2247)
  t543 = extract<15:8>(v2247)
  t544 = extract<63:56>(v2058)
  t545 = extract<55:48>(v2058)
  t546 = extract<47:40>(v2058)
  t547 = extract<39:32>(v2058)
  t548 = extract<31:24>(v2058)
  t549 = extract<23:16>(v2058)
  t550 = extract<15:8>(v2058)
  t551 = extract<63:56>(v2053)
  t552 = extract<55:48>(v2053)
  t553 = extract<47:40>(v2053)
  t554 = extract<39:32>(v2053)
  t555 = extract<31:24>(v2053)
  t556 = extract<23:16>(v2053)
  t557 = extract<15:8>(v2053)
  t558 = extract<63:56>(v2057)
  t559 = extract<55:48>(v2057)
  t560 = extract<47:40>(v2057)
  t561 = extract<39:32>(v2057)
  t562 = extract<31:24>(v2057)
  t563 = extract<23:16>(v2057)
  t564 = extract<15:8>(v2057)
  t565 = extract<63:56>(v3786)
  t566 = extract<55:48>(v3786)
  t567 = extract<47:40>(v3786)
  t568 = extract<39:32>(v3786)
  t569 = extract<31:24>(v3786)
  t570 = extract<23:16>(v3786)
  t571 = extract<15:8>(v3786)
  t572 = extract<63:56>(v3799)
  t573 = extract<55:48>(v3799)
  t574 = extract<47:40>(v3799)
  t575 = extract<39:32>(v3799)
  t576 = extract<31:24>(v3799)
  t577 = extract<23:16>(v3799)
  t578 = extract<15:8>(v3799)
  t579 = extract<63:56>(v3812)
  t580 = extract<55:48>(v3812)
  t581 = extract<47:40>(v3812)
  t582 = extract<39:32>(v3812)
  t583 = extract<31:24>(v3812)
  t584 = extract<23:16>(v3812)
  t585 = extract<15:8>(v3812)
  t586 = extract<63:56>(v3825)
  t587 = extract<55:48>(v3825)
  t588 = extract<47:40>(v3825)
  t589 = extract<39:32>(v3825)
  t590 = extract<31:24>(v3825)
  t591 = extract<23:16>(v3825)
  t592 = extract<15:8>(v3825)
  t593 = extract<63:56>(v3838)
  t594 = extract<55:48>(v3838)
  t595 = extract<47:40>(v3838)
  t596 = extract<39:32>(v3838)
  t597 = extract<31:24>(v3838)
  t598 = extract<23:16>(v3838)
  t599 = extract<15:8>(v3838)
  t600 = extract<63:56>(v3851)
  t601 = extract<55:48>(v3851)
  t602 = extract<47:40>(v3851)
  t603 = extract<39:32>(v3851)
  t604 = extract<31:24>(v3851)
  t605 = extract<23:16>(v3851)
  t606 = extract<15:8>(v3851)
  t607 = extract<63:56>(v3864)
  t608 = extract<55:48>(v3864)
  t609 = extract<47:40>(v3864)
  t610 = extract<39:32>(v3864)
  t611 = extract<31:24>(v3864)
  t612 = extract<23:16>(v3864)
  t613 = extract<15:8>(v3864)
  t614 = extract<63:56>(v3877)
  t615 = extract<55:48>(v3877)
  t616 = extract<47:40>(v3877)
  t617 = extract<39:32>(v3877)
  t618 = extract<31:24>(v3877)
  t619 = extract<23:16>(v3877)
  t620 = extract<15:8>(v3877)
  t621 = extract<31:0>(v3890)
  t622 = (v3898 & 0x7fffff)
  t623 = extract<31:24>(v3901)
  t624 = extract<23:16>(v3901)
  t625 = extract<15:8>(v3901)
  t626 = extract<31:0>((0x4 + v3890))
  t627 = (v3916 & 0x7fffff)
  t628 = extract<31:0>(v3931)
  t629 = (v3938 & 0x7fffff)
  t630 = extract<31:24>(v3943)
  t631 = extract<23:16>(v3943)
  t632 = extract<15:8>(v3943)
  t633 = (v3919 - 0x4)
  t634 = (extract<31:0>(v3931) + extract<31:0>(v3973))
  t635 = (v3975 & 0x7fffff)
  t636 = (extract<31:0>(v4038) & extract<31:0>(v3973))
  t637 = extract<63:56>(v4017)
  t638 = extract<55:48>(v4017)
  t639 = extract<47:40>(v4017)
  t640 = extract<39:32>(v4017)
  t641 = extract<31:24>(v4017)
  t642 = extract<23:16>(v4017)
  t643 = extract<15:8>(v4017)
  t644 = (v4040 + extract<31:0>(v4048))
  t645 = extract<31:0>(v4048)
  t646 = extract<63:56>(v4136)
  t647 = extract<55:48>(v4136)
  t648 = extract<47:40>(v4136)
  t649 = extract<39:32>(v4136)
  t650 = extract<31:24>(v4048)
  t651 = extract<23:16>(v4048)
  t652 = extract<15:8>(v4048)
  t653 = extract<31:0>(v3984)
  t654 = extract<63:56>(v3984)
  t655 = extract<55:48>(v3984)
  t656 = extract<47:40>(v3984)
  t657 = extract<39:32>(v3984)
  t658 = extract<31:24>(v3984)
  t659 = extract<23:16>(v3984)
  t660 = extract<15:8>(v3984)
  t661 = extract<31:0>(v4004)
  t662 = (v4329 & 0x7fffff)
  t663 = (v3901 - v4355)
  t664 = extract<63:56>(v4380)
  t665 = extract<55:48>(v4380)
  t666 = extract<47:40>(v4380)
  t667 = extract<39:32>(v4380)
  t668 = extract<31:0>((v4380 + v4378))
  t669 = (v4399 & 0x7fffff)
  t670 = (v3943 - v4404)
  t671 = extract<31:0>(v4378)
  t672 = (v4429 & 0x7fffff)
  t673 = (extract<31:0>(v4454) & extract<31:0>(v4378))
  t674 = (v4456 | extract<31:0>(v4427))
  t675 = (v4464 + v4135)
  t676 = (v4329 + 0xc)
  t677 = (v4481 & 0x7fffff)
  t678 = (v4492 - 0xc)
  t679 = extract<31:0>((v4400 + v4515))
  t680 = (v4517 & 0x7fffff)
  t681 = (extract<31:0>(v4534) & extract<31:0>(v4515))
  t682 = (v4536 + v4472)
  t683 = (v4544 >> 0x11)
  t684 = (v4553 & 0x1)
  t685 = extract<31:0>(v4569)
  t686 = -(v4571)
  t687 = (v4574 & 0x7fffff)
  t688 = (extract<31:0>(v4308) + extract<31:0>(v4597))
  t689 = -(v4599)
  t690 = (v4610 & 0x7fffff)
  t691 = (extract<31:0>(v4642) & extract<31:0>(v4597))
  t692 = (v4644 | extract<31:0>(v4640))
  t693 = -(extract<31:0>(v4569))
  t694 = (v4662 & 0x7fffff)
  t695 = extract<63:56>(v4674)
  t696 = extract<55:48>(v4674)
  t697 = extract<47:40>(v4674)
  t698 = extract<39:32>(v4674)
  t699 = extract<31:24>(v4673)
  t700 = extract<23:16>(v4673)
  t701 = extract<15:8>(v4673)
  t702 = -(v4673)
  t703 = extract<31:0>(v4707)
  t704 = (v4709 - v4599)
  t705 = extract<63:56>(v4721)
  t706 = extract<55:48>(v4721)
  t707 = extract<47:40>(v4721)
  t708 = extract<39:32>(v4721)
  t709 = extract<31:24>(v4712)
  t710 = extract<23:16>(v4712)
  t711 = extract<15:8>(v4712)
  t712 = (v4712 & 0x7fffff)
  t713 = -(v4742)
  t714 = (extract<31:0>(v4776) & extract<31:0>(v4707))
  t715 = (v4778 | extract<31:0>(v4765))
  t716 = (v4652 + extract<31:0>(v4017))
  t717 = (v4786 - v4802)
  t718 = extract<63:56>(v4812)
  t719 = extract<55:48>(v4812)
  t720 = extract<47:40>(v4812)
  t721 = extract<39:32>(v4812)
  t722 = extract<31:24>(v4811)
  t723 = extract<23:16>(v4811)
  t724 = extract<15:8>(v4811)
  t725 = (v4811 >> 0x11)
  t726 = (v4833 & 0x1)
  t727 = extract<31:24>(v4841)
  t728 = extract<23:16>(v4841)
  t729 = extract<15:8>(v4841)
  t730 = extract<7:0>(v4841)
  t731 = ((extract<7:0>(v4841) & (((v5173 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561))))) ^ (((v5173 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v4561)) ^ extract<7:0>(v4561)))))
  t732 = zext<?>(v5202)
  t733 = extract<63:56>(v5204)
  t734 = extract<55:48>(v5204)
  t735 = extract<47:40>(v5204)
  t736 = extract<39:32>(v5204)
  t737 = extract<31:24>(v5203)
  t738 = extract<23:16>(v5203)
  t739 = extract<15:8>(v5203)
  t740 = extract<31:0>((0xa + v5348))
  t741 = (v5600 & 0x7fffff)
  t742 = (v5605 - 0xa)
  t743 = extract<31:0>((v5628 + v5630))
  t744 = (v5632 & 0x7fffff)
  t745 = (extract<31:0>(v5665) & extract<31:0>(v5628))
  t746 = (v5667 + extract<31:0>(v4017))
  t747 = extract<31:0>(v6498)
  t748 = (v6500 & 0x7fffff)
  t749 = (v3901 - v6507)
  t750 = (extract<31:0>(v6532) + extract<31:0>(v6530))
  t751 = (v6534 & 0x7fffff)
  t752 = (v6543 - v3943)
  t753 = (v4135 + zext<?>(v6553))
  t754 = (v4305 + extract<31:0>(v6530))
  t755 = (v6607 & 0x7fffff)
  t756 = (v6500 + 0xc)
  t757 = (v6630 & 0x7fffff)
  t758 = (v6639 - v6580)
  t759 = (v6607 + zext<?>(v6649))
  t760 = (v6657 & 0x7fffff)
  t761 = (v6543 - v6622)
  t762 = extract<31:0>(v6691)
  t763 = (v6666 - v6622)
  t764 = ((v6561 + v6726) + zext<?>(v6744))
  t765 = (v6754 >> 0x11)
  t766 = (v6763 & 0x1)
  t767 = (v6561 + v6726)
  t768 = ((extract<7:0>(v4841) & (((v7105 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771))))) ^ (((v7105 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4841) & extract<7:0>(v6771)) ^ extract<7:0>(v6771)))))
  t769 = zext<?>(v7141)
  t770 = extract<63:56>(v7184)
  t771 = extract<55:48>(v7184)
  t772 = extract<47:40>(v7184)
  t773 = extract<39:32>(v7184)
  t774 = extract<31:24>(v7184)
  t775 = extract<23:16>(v7184)
  t776 = extract<15:8>(v7184)
  t777 = (extract<31:0>(v7199) + 0xc)
  t778 = (v7201 & 0x7fffff)
  t779 = (v7212 - v3901)
  t780 = (extract<31:0>(v7228) + zext<?>(v7222))
  t781 = (v7230 & 0x7fffff)
  t782 = (v7255 - v3943)
  t783 = (extract<31:0>(v7271) + zext<?>(v7265))
  t784 = extract<63:56>(v7298)
  t785 = extract<55:48>(v7298)
  t786 = extract<47:40>(v7298)
  t787 = extract<39:32>(v7298)
  t788 = extract<31:24>(v7298)
  t789 = extract<23:16>(v7298)
  t790 = extract<15:8>(v7298)
  t791 = (v5202 & 0x1)
  t792 = zext<?>(v8632)
  t793 = extract<63:56>(v8634)
  t794 = extract<55:48>(v8634)
  t795 = extract<47:40>(v8634)
  t796 = extract<39:32>(v8634)
  t797 = extract<31:24>(v8633)
  t798 = extract<23:16>(v8633)
  t799 = extract<15:8>(v8633)
  t800 = extract<63:56>(v8711)
  t801 = extract<55:48>(v8711)
  t802 = extract<47:40>(v8711)
  t803 = extract<39:32>(v8711)
  t804 = extract<31:24>(v8711)
  t805 = extract<23:16>(v8711)
  t806 = extract<15:8>(v8711)
  t807 = (v8746 - v8753)
  t808 = (((v8667 == 1) ? 0x1 : 0x0) & 0x1)
  t809 = zext<?>(v8767)
  t810 = (extract<31:0>(v8765) & v8768)
  t811 = (v5203 & v8771)
  t812 = extract<63:56>(v8989)
  t813 = extract<55:48>(v8989)
  t814 = extract<47:40>(v8989)
  t815 = extract<39:32>(v8989)
  t816 = extract<31:24>(v8988)
  t817 = extract<23:16>(v8988)
  t818 = extract<15:8>(v8988)
  t819 = (v8771 & 0x1)
  t820 = extract<63:56>(v9057)
  t821 = extract<55:48>(v9057)
  t822 = extract<47:40>(v9057)
  t823 = extract<39:32>(v9057)
  t824 = extract<31:24>(v9056)
  t825 = extract<23:16>(v9056)
  t826 = extract<15:8>(v9056)
  t827 = extract<63:56>(v9204)
  t828 = extract<55:48>(v9204)
  t829 = extract<47:40>(v9204)
  t830 = extract<39:32>(v9204)
  t831 = extract<31:24>(v9204)
  t832 = extract<23:16>(v9204)
  t833 = extract<15:8>(v9204)
  t834 = extract<63:56>(v9352)
  t835 = extract<55:48>(v9352)
  t836 = extract<47:40>(v9352)
  t837 = extract<39:32>(v9352)
  t838 = extract<31:24>(v9352)
  t839 = extract<23:16>(v9352)
  t840 = extract<15:8>(v9352)
  t841 = extract<63:56>(v9372)
  t842 = extract<55:48>(v9372)
  t843 = extract<47:40>(v9372)
  t844 = extract<39:32>(v9372)
  t845 = extract<31:24>(v9372)
  t846 = extract<23:16>(v9372)
  t847 = extract<15:8>(v9372)
  t848 = extract<31:0>(v9394)
  t849 = (v9396 & extract<31:0>(v9392))
  t850 = (v9399 + v9399)
  t851 = extract<31:0>((v9392 + v9394))
  t852 = (v9416 - v9407)
  t853 = (extract<31:0>(v9434) & extract<31:0>(v9443))
  t854 = extract<63:56>(v9488)
  t855 = extract<55:48>(v9488)
  t856 = extract<47:40>(v9488)
  t857 = extract<39:32>(v9488)
  t858 = extract<31:24>(v9488)
  t859 = extract<23:16>(v9488)
  t860 = extract<15:8>(v9488)
  t861 = extract<63:56>(v9537)
  t862 = extract<55:48>(v9537)
  t863 = extract<47:40>(v9537)
  t864 = extract<39:32>(v9537)
  t865 = extract<31:24>(v9537)
  t866 = extract<23:16>(v9537)
  t867 = extract<15:8>(v9537)
  t868 = extract<63:56>(v9558)
  t869 = extract<55:48>(v9558)
  t870 = extract<47:40>(v9558)
  t871 = extract<39:32>(v9558)
  t872 = extract<31:24>(v9558)
  t873 = extract<23:16>(v9558)
  t874 = extract<15:8>(v9558)
  t875 = extract<63:56>(v9577)
  t876 = extract<55:48>(v9577)
  t877 = extract<47:40>(v9577)
  t878 = extract<39:32>(v9577)
  t879 = extract<63:56>(v9595)
  t880 = extract<55:48>(v9595)
  t881 = extract<47:40>(v9595)
  t882 = extract<39:32>(v9595)
  t883 = extract<31:24>(v9595)
  t884 = extract<23:16>(v9595)
  t885 = extract<15:8>(v9595)
  t886 = extract<31:0>(v9617)
  t887 = (v9619 & 0x7fffff)
  t888 = (v9416 & 0x7fffff)
  t889 = (v9423 & 0x7fffff)
  t890 = extract<31:0>((v9657 + v9648))
  t891 = (extract<31:0>(v9648) & 0x7fffff)
  t892 = (v9624 - v9632)
  t893 = (v9640 - v9632)
  t894 = (v9664 + extract<31:0>(v9692))
  t895 = (v9711 & 0x7fffff)
  t896 = (v9711 - v9450)
  t897 = (v9730 - extract<31:0>(v9709))
  t898 = (0x7fffff & v9739)
  t899 = (extract<31:0>(v9774) & extract<31:0>(v9783))
  t900 = (v9667 - v9722)
  t901 = (extract<31:0>(v9657) + extract<31:0>(v9692))
  t902 = (v9831 & 0x7fffff)
  t903 = (extract<31:0>(v9854) & extract<31:0>(v9692))
  t904 = (v9856 | extract<31:0>(v9829))
  t905 = (v9748 - v9722)
  t906 = (v9450 + extract<31:0>(v9709))
  t907 = -(v9889)
  t908 = (v9898 & 0x7fffff)
  t909 = (extract<31:0>(v9921) & extract<31:0>(v9709))
  t910 = (v9923 | extract<31:0>(v9887))
  t911 = (v9931 + v9790)
  t912 = (extract<31:0>(v9807) + extract<31:0>(v9800))
  t913 = (v9948 + v9864)
  t914 = (v9957 - v9939)
  t915 = extract<63:56>(v9991)
  t916 = extract<55:48>(v9991)
  t917 = extract<47:40>(v9991)
  t918 = extract<39:32>(v9991)
  t919 = extract<31:24>(v9991)
  t920 = extract<23:16>(v9991)
  t921 = extract<15:8>(v9991)
  t922 = extract<63:56>(v10256)
  t923 = extract<55:48>(v10256)
  t924 = extract<47:40>(v10256)
  t925 = extract<39:32>(v10256)
  t926 = extract<31:24>(v10256)
  t927 = extract<23:16>(v10256)
  t928 = extract<15:8>(v10256)
  t929 = extract<63:56>(v10375)
  t930 = extract<55:48>(v10375)
  t931 = extract<47:40>(v10375)
  t932 = extract<39:32>(v10375)
  t933 = extract<31:24>(v10375)
  t934 = extract<23:16>(v10375)
  t935 = extract<15:8>(v10375)
  t936 = extract<63:56>(v10938)
  t937 = extract<55:48>(v10938)
  t938 = extract<47:40>(v10938)
  t939 = extract<39:32>(v10938)
  t940 = extract<31:24>(v10938)
  t941 = extract<23:16>(v10938)
  t942 = extract<15:8>(v10938)
  t943 = extract<63:56>(v10951)
  t944 = extract<55:48>(v10951)
  t945 = extract<47:40>(v10951)
  t946 = extract<39:32>(v10951)
  t947 = extract<31:24>(v10951)
  t948 = extract<23:16>(v10951)
  t949 = extract<15:8>(v10951)
  t950 = extract<63:56>(v10101)
  t951 = extract<55:48>(v10101)
  t952 = extract<47:40>(v10101)
  t953 = extract<39:32>(v10101)
  t954 = extract<31:24>(v10101)
  t955 = extract<23:16>(v10101)
  t956 = extract<15:8>(v10101)
  t957 = extract<63:56>(v10975)
  t958 = extract<55:48>(v10975)
  t959 = extract<47:40>(v10975)
  t960 = extract<39:32>(v10975)
  t961 = extract<31:24>(v10975)
  t962 = extract<23:16>(v10975)
  t963 = extract<15:8>(v10975)
  t964 = extract<63:56>(v10327)
  t965 = extract<55:48>(v10327)
  t966 = extract<47:40>(v10327)
  t967 = extract<39:32>(v10327)
  t968 = extract<31:24>(v10327)
  t969 = extract<23:16>(v10327)
  t970 = extract<15:8>(v10327)
  t971 = extract<63:56>(v10999)
  t972 = extract<55:48>(v10999)
  t973 = extract<47:40>(v10999)
  t974 = extract<39:32>(v10999)
  t975 = extract<31:24>(v10999)
  t976 = extract<23:16>(v10999)
  t977 = extract<15:8>(v10999)
  t978 = extract<63:56>(v10900)
  t979 = extract<55:48>(v10900)
  t980 = extract<47:40>(v10900)
  t981 = extract<39:32>(v10900)
  t982 = extract<31:24>(v10900)
  t983 = extract<23:16>(v10900)
  t984 = extract<15:8>(v10900)
  t985 = extract<63:56>(v11056)
  t986 = extract<55:48>(v11056)
  t987 = extract<47:40>(v11056)
  t988 = extract<39:32>(v11056)
  t989 = extract<31:24>(v11056)
  t990 = extract<23:16>(v11056)
  t991 = extract<15:8>(v11056)
  t992 = extract<63:56>(v11364)
  t993 = extract<55:48>(v11364)
  t994 = extract<47:40>(v11364)
  t995 = extract<39:32>(v11364)
  t996 = extract<31:24>(v11364)
  t997 = extract<23:16>(v11364)
  t998 = extract<15:8>(v11364)
  t999 = extract<63:56>(v11745)
  t1000 = extract<55:48>(v11745)
  t1001 = extract<47:40>(v11745)
  t1002 = extract<39:32>(v11745)
  t1003 = extract<31:24>(v11745)
  t1004 = extract<23:16>(v11745)
  t1005 = extract<15:8>(v11745)
  t1006 = extract<63:56>(v11749)
  t1007 = extract<55:48>(v11749)
  t1008 = extract<47:40>(v11749)
  t1009 = extract<39:32>(v11749)
  t1010 = extract<31:24>(v11749)
  t1011 = extract<23:16>(v11749)
  t1012 = extract<15:8>(v11749)
  t1013 = extract<63:56>(v11765)
  t1014 = extract<55:48>(v11765)
  t1015 = extract<47:40>(v11765)
  t1016 = extract<39:32>(v11765)
  t1017 = extract<31:24>(v11765)
  t1018 = extract<23:16>(v11765)
  t1019 = extract<15:8>(v11765)
  t1020 = extract<63:56>(v11723)
  t1021 = extract<55:48>(v11723)
  t1022 = extract<47:40>(v11723)
  t1023 = extract<39:32>(v11723)
  t1024 = extract<31:24>(v11723)
  t1025 = extract<23:16>(v11723)
  t1026 = extract<15:8>(v11723)
  t1027 = extract<63:56>(v11757)
  t1028 = extract<55:48>(v11757)
  t1029 = extract<47:40>(v11757)
  t1030 = extract<39:32>(v11757)
  t1031 = extract<31:24>(v11757)
  t1032 = extract<23:16>(v11757)
  t1033 = extract<15:8>(v11757)
  t1034 = extract<7:0>(v12002)
  t1035 = (0x2 * extract<7:0>(v12002))
  t1036 = (0x3 * extract<7:0>(v12002))
  t1037 = (0x4 * extract<7:0>(v12002))
  t1038 = (0x5 * extract<7:0>(v12002))
  t1039 = (0x6 * extract<7:0>(v12002))
  t1040 = (0x7 * extract<7:0>(v12002))
  t1041 = (0x8 * extract<7:0>(v12002))
  t1042 = (0x9 * extract<7:0>(v12002))
  t1043 = (0xa * extract<7:0>(v12002))
  t1044 = (0xb * extract<7:0>(v12002))
  t1045 = (0xc * extract<7:0>(v12002))
  t1046 = (0xd * extract<7:0>(v12002))
  t1047 = (0xe * extract<7:0>(v12002))
  t1048 = (0xf * extract<7:0>(v12002))
  t1049 = (0x10 * extract<7:0>(v12002))
  t1050 = (0x11 * extract<7:0>(v12002))
  t1051 = (0x12 * extract<7:0>(v12002))
  t1052 = (0x13 * extract<7:0>(v12002))
  t1053 = (0x14 * extract<7:0>(v12002))
  t1054 = (0x15 * extract<7:0>(v12002))
  t1055 = (0x16 * extract<7:0>(v12002))
  t1056 = (0x17 * extract<7:0>(v12002))
  t1057 = (0x18 * extract<7:0>(v12002))
  t1058 = (0x19 * extract<7:0>(v12002))
  t1059 = (0x1a * extract<7:0>(v12002))
  t1060 = (0x1b * extract<7:0>(v12002))
  t1061 = (0x1c * extract<7:0>(v12002))
  t1062 = (0x1d * extract<7:0>(v12002))
  t1063 = (0x1e * extract<7:0>(v12002))
  t1064 = (0x1f * extract<7:0>(v12002))
  t1065 = (0x20 * extract<7:0>(v12002))
  t1066 = (0x21 * extract<7:0>(v12002))
  t1067 = (0x22 * extract<7:0>(v12002))
  t1068 = (0x23 * extract<7:0>(v12002))
  t1069 = (0x24 * extract<7:0>(v12002))
  t1070 = (0x25 * extract<7:0>(v12002))
  t1071 = (0x26 * extract<7:0>(v12002))
  t1072 = (0x27 * extract<7:0>(v12002))
  t1073 = (0x28 * extract<7:0>(v12002))
  t1074 = (0x29 * extract<7:0>(v12002))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ef4516: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18142b0c8: mov rbp, rsp
    rbp = v2770;

    // 0x18142b0da: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x18142b0e2: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18142b128: mov rsi, rdi
    rsi = v2794;

    // 0x18142b12b: xor rsi, rdx
    rsi = v2857;

    // 0x18142b132: mov rcx, rsi
    rcx = v2868;

    // 0x18142b139: mov r10, rsi
    r10 = v2868;

    // 0x18142b143: imul rax, r14
    rax = v2849;

    // 0x18142b14e: mov r15, r10
    r15 = v2908;

    // 0x18142b154: mov rbx, r9
    rbx = v2796;

    // 0x18142b168: mov rsi, rdi
    rsi = v2794;

    // 0x18142b16b: mov r10, rdi
    r10 = v2794;

    // 0x18142b16e: xor rsi, rdx
    rsi = v2929;

    // 0x18142b175: mov rcx, rsi
    rcx = v2942;

    // 0x18142b17c: mov rdi, rsi
    rdi = v2942;

    // 0x18142b18d: mov r9, r8
    r9 = v2971;

    // 0x18142b1c4: mov rdi, r10
    rdi = v2933;

    // 0x18142b1c7: xor rdi, rsi
    rdi = v3049;

    // 0x18142b1ce: mov rcx, rdi
    rcx = v3060;

    // 0x18142b1d5: mov r8, rdi
    r8 = v3060;

    // 0x18142b21a: mov r8, r10
    r8 = v2933;

    // 0x18142b21d: mov r11, r10
    r11 = v2933;

    // 0x18142b227: xor r8, rdi
    r8 = v3164;

    // 0x18142b22e: mov rcx, r8
    rcx = v3188;

    // 0x18142b235: mov r9, r8
    r9 = v3188;

    // 0x18142b265: or rcx, rsi
    rcx = v3257;

    // 0x18142b26b: mov r10, rcx
    r10 = v3266;

    // 0x18142b282: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x18142b2a9: mov r9, rcx
    r9 = v3326;

    // 0x18142b2ac: mov rbx, rcx
    rbx = v3326;

    // 0x18142b2af: xor r9, r8
    r9 = v3328;

    // 0x18142b2b6: mov rcx, r9
    rcx = v3341;

    // 0x18142b2bd: mov r11, r9
    r11 = v3341;

    // 0x18142b2e5: mov r8, rbx
    r8 = v3332;

    // 0x18142b2e8: mov r15, rbx
    r15 = v3332;

    // 0x18142b2eb: xor r8, rdi
    r8 = v3391;

    // 0x18142b2f2: mov rcx, r8
    rcx = v3404;

    // 0x18142b2f9: mov r9, r8
    r9 = v3404;

    // 0x18142b30d: mov rbx, r11
    rbx = v3387;

    // 0x18142b31a: mov r8, r15
    r8 = v3395;

    // 0x18142b324: xor r8, rdi
    r8 = v3453;

    // 0x18142b32b: mov rcx, r8
    rcx = v3475;

    // 0x18142b332: mov r11, r8
    r11 = v3475;

    // 0x18142b349: mov r9, rcx
    r9 = v3506;

    // 0x18142b382: mov rcx, r10
    rcx = v3273;

    // 0x18142b385: imul rcx, rdi
    rcx = v3575;

    // 0x18142b397: mov rcx, r8
    rcx = v3557;

    // 0x18142b39a: or rcx, r9
    rcx = v3513;

    // 0x18142b3ab: mov r9, r15
    r9 = v3395;

    // 0x18142b3ae: xor r9, r8
    r9 = v3620;

    // 0x18142b3b5: mov rcx, r9
    rcx = v3631;

    // 0x18142b3bc: mov r11, r9
    r11 = v3631;

    // 0x18142b3ee: mov rdi, rcx
    rdi = v3702;

    // 0x18142b413: imul rsi, rdi
    rsi = v3372;

    // 0x18142b41a: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18142b425: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18142b431: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x18142b43d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18142b449: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18142b458: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18142b467: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x18142b476: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18142b485: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x18142b491: mov rax, qword ptr [rax + r10]
    rax = t1;

    // 0x18142b495: imul rcx, r14
    rcx = v3765;

    // 0x18142b49e: mov edx, eax
    rdx = t2;

    // 0x18142b4a0: and edx, esi
    rdx = t3;

    // 0x18142b4a5: lea edx, [rax + 4]
    rdx = t4;

    // 0x18142b4a8: and edx, esi
    rdx = t5;

    // 0x18142b4aa: mov rdi, rax
    rdi = v3890;

    // 0x18142b4ad: mov r11, rax
    r11 = v3890;

    // 0x18142b4b0: shr rdi, 0x17
    rdi = t6;

    // 0x18142b4b4: mov eax, edi
    rax = t7;

    // 0x18142b4b6: mov r8, rdi
    r8 = v3931;

    // 0x18142b4b9: and eax, esi
    rax = t8;

    // 0x18142b4c3: setb sil
    rsi = t9;

    // 0x18142b4c7: add edi, esi
    rdi = t10;

    // 0x18142b4c9: mov r13, r8
    r13 = v3941;

    // 0x18142b4cc: mov r9, rdi
    r9 = v3976;

    // 0x18142b4cf: shl r9, 0x17
    r9 = t11;

    // 0x18142b4d3: or r9, rdx
    r9 = t12;

    // 0x18142b4d6: mov rax, r11
    rax = v3929;

    // 0x18142b4d9: mov r14, r11
    r14 = v3929;

    // 0x18142b4e0: shr rax, 0x2e
    rax = t13;

    // 0x18142b4ec: sete dl
    rdx = t14;

    // 0x18142b4ef: and edx, esi
    rdx = t15;

    // 0x18142b4f1: mov rsi, rax
    rsi = v4017;

    // 0x18142b4f8: add edx, esi
    rdx = t16;

    // 0x18142b4fa: shl rdx, 0x2e
    rdx = t17;

    // 0x18142b508: and r9, rax
    r9 = t18;

    // 0x18142b50b: or r9, rdx
    r9 = t19;

    // 0x18142b50e: mov rax, r10
    rax = v3722;

    // 0x18142b51c: sub r10, r9
    r10 = t20;

    // 0x18142b51f: sub r9, rax
    r9 = t21;

    // 0x18142b522: mov rax, rcx
    rax = v4095;

    // 0x18142b52d: sub esi, eax
    rsi = t22;

    // 0x18142b533: mov r8, rcx
    r8 = v4095;

    // 0x18142b592: mov r12d, esi
    r12 = t22;

    // 0x18142b595: sub r12d, eax
    r12 = t22;

    // 0x18142b598: mov eax, r13d
    rax = t23;

    // 0x18142b59b: mov rsi, r13
    rsi = v3984;

    // 0x18142b5a2: sub eax, r8d
    rax = t23;

    // 0x18142b5a5: sub r14d, ecx
    r14 = t24;

    // 0x18142b5a8: mov rdi, rcx
    rdi = v4095;

    // 0x18142b5b2: mov r15d, r14d
    r15 = t24;

    // 0x18142b5ba: and r15d, ecx
    r15 = t25;

    // 0x18142b5c4: seta r13b
    r13 = t26;

    // 0x18142b5c8: sub eax, edx
    rax = t23;

    // 0x18142b5ce: lea edx, [rax + r13]
    rdx = t27;

    // 0x18142b5d2: mov r11d, edx
    r11 = t27;

    // 0x18142b5d5: and r11d, ecx
    r11 = t28;

    // 0x18142b5de: seta cl
    rcx = t29;

    // 0x18142b5e1: mov eax, r13d
    rax = t30;

    // 0x18142b5e4: sub eax, ebx
    rax = t30;

    // 0x18142b5ee: sete r11b
    r11 = t31;

    // 0x18142b5f2: and r11d, r13d
    r11 = t32;

    // 0x18142b5f5: or r11d, ecx
    r11 = t33;

    // 0x18142b5f8: add r11d, r12d
    r11 = t34;

    // 0x18142b5fb: add r14d, 0xc
    r14 = t35;

    // 0x18142b604: and r14d, eax
    r14 = t36;

    // 0x18142b60d: setb al
    rax = t37;

    // 0x18142b610: lea ecx, [rdx + rax]
    rcx = t38;

    // 0x18142b61c: sete r12b
    r12 = t39;

    // 0x18142b620: and r12d, eax
    r12 = t40;

    // 0x18142b623: add r12d, r11d
    r12 = t41;

    // 0x18142b626: shr r12d, 0x11
    r12 = t42;

    // 0x18142b62a: and r12d, 1
    r12 = t43;

    // 0x18142b62e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3929;

    // 0x18142b632: mov eax, ebx
    rax = t44;

    // 0x18142b634: neg eax
    rax = t45;

    // 0x18142b63d: setne cl
    rcx = t46;

    // 0x18142b640: add esi, ecx
    rsi = t47;

    // 0x18142b642: mov r13d, esi
    r13 = t47;

    // 0x18142b645: neg r13d
    r13 = t48;

    // 0x18142b654: setne al
    rax = t49;

    // 0x18142b657: sete r14b
    r14 = t50;

    // 0x18142b65b: and r14d, ecx
    r14 = t51;

    // 0x18142b65e: or r14d, eax
    r14 = t52;

    // 0x18142b663: sub ecx, ebx
    rcx = t53;

    // 0x18142b66a: and ecx, edi
    rcx = t54;

    // 0x18142b678: seta al
    rax = t55;

    // 0x18142b67b: mov ecx, eax
    rcx = t56;

    // 0x18142b67d: sub ecx, esi
    rcx = t57;

    // 0x18142b67f: add r8d, ecx
    r8 = t57;

    // 0x18142b689: mov esi, r8d
    rsi = t57;

    // 0x18142b68c: and esi, edi
    rsi = t58;

    // 0x18142b693: seta bl
    rbx = t59;

    // 0x18142b6a1: sete cl
    rcx = t60;

    // 0x18142b6a4: and ecx, eax
    rcx = t61;

    // 0x18142b6a6: or ecx, ebx
    rcx = t62;

    // 0x18142b6a8: add ecx, dword ptr [rbp - 0x28]
    rcx = t62;

    // 0x18142b6ab: add r14d, dword ptr [rbp - 8]
    r14 = t63;

    // 0x18142b6af: sub ecx, r14d
    rcx = t64;

    // 0x18142b6b9: mov eax, ecx
    rax = t64;

    // 0x18142b6bb: shr eax, 0x11
    rax = t65;

    // 0x18142b6be: and eax, 1
    rax = t66;

    // 0x18142b6c1: mov r8d, eax
    r8 = t66;

    // 0x18142b6c4: mov r13d, eax
    r13 = t66;

    // 0x18142b6cd: and r8b, r12b
    r8 = t67;

    // 0x18142b6d0: xor r8b, r12b
    r8 = t68;

    // 0x18142b6d3: shl rdx, 0x17
    rdx = t69;

    // 0x18142b6d7: or rdx, r15
    rdx = t70;

    // 0x18142b6da: shl r11, 0x2e
    r11 = t71;

    // 0x18142b6e8: and rdx, rax
    rdx = t72;

    // 0x18142b6eb: or rdx, r11
    rdx = t73;

    // 0x18142b6f8: mov r14, rdx
    r14 = v4904;

    // 0x18142b6fb: xor r14, rbx
    r14 = t74;

    // 0x18142b6fe: imul r14, rbx
    r14 = t75;

    // 0x18142b702: mov rcx, r14
    rcx = v4922;

    // 0x18142b705: shr rcx, 0x3c
    rcx = t76;

    // 0x18142b709: mov r11, r14
    r11 = v4922;

    // 0x18142b70c: shr r11, 0x20
    r11 = t77;

    // 0x18142b710: shr r11, cl
    r11 = t78;

    // 0x18142b71d: mov rsi, rdx
    rsi = v4904;

    // 0x18142b720: xor rsi, rax
    rsi = t79;

    // 0x18142b723: imul rsi, rax
    rsi = t80;

    // 0x18142b727: mov rcx, rsi
    rcx = v4962;

    // 0x18142b72a: shr rcx, 0x3c
    rcx = t81;

    // 0x18142b72e: mov rdi, rsi
    rdi = v4962;

    // 0x18142b731: shr rdi, 0x20
    rdi = t82;

    // 0x18142b735: shr rdi, cl
    rdi = t83;

    // 0x18142b738: xor r11, r14
    r11 = t84;

    // 0x18142b73b: imul r11, rbx
    r11 = t85;

    // 0x18142b73f: xor rdi, rsi
    rdi = t86;

    // 0x18142b742: imul rdi, rax
    rdi = t87;

    // 0x18142b746: xor r11, rdi
    r11 = t88;

    // 0x18142b753: xor rax, r11
    rax = t89;

    // 0x18142b760: mov r11, rdx
    r11 = v4904;

    // 0x18142b763: xor r11, rsi
    r11 = t90;

    // 0x18142b766: imul r11, rsi
    r11 = t91;

    // 0x18142b76a: mov rcx, r11
    rcx = v5040;

    // 0x18142b76d: shr rcx, 0x3c
    rcx = t92;

    // 0x18142b771: mov rbx, r11
    rbx = v5040;

    // 0x18142b774: shr rbx, 0x20
    rbx = t93;

    // 0x18142b778: shr rbx, cl
    rbx = t94;

    // 0x18142b77b: xor rbx, r11
    rbx = t95;

    // 0x18142b77e: imul rbx, rsi
    rbx = t96;

    // 0x18142b782: xor rbx, rdi
    rbx = t97;

    // 0x18142b78f: xor rsi, rbx
    rsi = t98;

    // 0x18142b792: or rsi, rax
    rsi = t99;

    // 0x18142b79f: xor rdx, rax
    rdx = t100;

    // 0x18142b7a2: imul rdx, rax
    rdx = t101;

    // 0x18142b7a6: mov rcx, rdx
    rcx = v5112;

    // 0x18142b7a9: shr rcx, 0x3c
    rcx = t102;

    // 0x18142b7ad: mov r11, rdx
    r11 = v5112;

    // 0x18142b7b0: shr r11, 0x20
    r11 = t103;

    // 0x18142b7b4: shr r11, cl
    r11 = t104;

    // 0x18142b7b7: xor r11, rdx
    r11 = t105;

    // 0x18142b7ba: imul r11, rax
    r11 = t106;

    // 0x18142b7be: xor r11, rdi
    r11 = t107;

    // 0x18142b7cb: xor rax, r11
    rax = t108;

    // 0x18142b7ce: or rax, rsi
    rax = t109;

    // 0x18142b7d1: not r8b
    r8 = t110;

    // 0x18142b7d4: setne al
    rax = t111;

    // 0x18142b7d7: and al, r8b
    rax = t112;

    // 0x18142b7da: mov ecx, r13d
    rcx = t66;

    // 0x18142b7dd: and cl, al
    rcx = t113;

    // 0x18142b7df: xor cl, al
    rcx = t114;

    // 0x18142b7e1: movzx r12d, cl
    r12 = t115;

    // 0x18142b7e9: or r12, qword ptr [rbp - 0x68]
    r12 = t116;

    // 0x18142b7ed: imul r10, r12
    r10 = t117;

    // 0x18142b7f1: add r10, r9
    r10 = t118;

    // 0x18142b7f4: mov r15, qword ptr [rbp - 0x30]
    r15 = v2845;

    // 0x18142b7f8: imul r10, r15
    r10 = v5228;

    // 0x18142b80e: mov rdi, rdx
    rdi = v5244;

    // 0x18142b811: xor rdi, rsi
    rdi = v5246;

    // 0x18142b818: mov rcx, rdi
    rcx = v5257;

    // 0x18142b81f: mov rax, rdi
    rax = v5257;

    // 0x18142b836: mov r8, rdx
    r8 = v5244;

    // 0x18142b839: xor r8, rdi
    r8 = v5293;

    // 0x18142b840: mov rcx, r8
    rcx = v5304;

    // 0x18142b847: mov r9, r8
    r9 = v5304;

    // 0x18142b85c: mov r14, qword ptr [rbp - 0x38]
    r14 = v3929;

    // 0x18142b860: mov rdi, r14
    rdi = v5348;

    // 0x18142b863: sub rdi, r11
    rdi = t119;

    // 0x18142b86d: mov r8, r13
    r8 = v5360;

    // 0x18142b870: sub r8, r14
    r8 = t120;

    // 0x18142b893: mov r10, rdx
    r10 = v5244;

    // 0x18142b896: xor r10, r9
    r10 = v5398;

    // 0x18142b89d: mov rcx, r10
    rcx = v5409;

    // 0x18142b8a4: mov rbx, r10
    rbx = v5409;

    // 0x18142b8d6: mov r10, rdx
    r10 = v5244;

    // 0x18142b8e0: xor r10, r9
    r10 = v5475;

    // 0x18142b8e7: mov rcx, r10
    rcx = v5497;

    // 0x18142b8ee: mov rbx, r10
    rbx = v5497;

    // 0x18142b914: or rcx, r11
    rcx = v5561;

    // 0x18142b917: or rsi, r12
    rsi = t121;

    // 0x18142b91a: or rsi, rcx
    rsi = t122;

    // 0x18142b91d: imul rsi, r8
    rsi = t123;

    // 0x18142b921: add rsi, rdi
    rsi = t124;

    // 0x18142b924: imul rsi, r15
    rsi = v5588;

    // 0x18142b928: lea ecx, [r14 + 0xa]
    rcx = t125;

    // 0x18142b931: and ecx, eax
    rcx = t126;

    // 0x18142b939: setb r8b
    r8 = t127;

    // 0x18142b93d: mov rax, qword ptr [rbp - 0x50]
    rax = v3984;

    // 0x18142b941: lea r9d, [r8 + rax]
    r9 = t128;

    // 0x18142b945: mov rax, r9
    rax = v5633;

    // 0x18142b948: shl rax, 0x17
    rax = t129;

    // 0x18142b94c: or rax, rcx
    rax = t130;

    // 0x18142b958: sete dil
    rdi = t131;

    // 0x18142b95c: and edi, r8d
    rdi = t132;

    // 0x18142b967: add edi, dword ptr [rbp - 8]
    rdi = t133;

    // 0x18142b96a: shl rdi, 0x2e
    rdi = t134;

    // 0x18142b978: and rax, rcx
    rax = t135;

    // 0x18142b989: or r14, rdx
    r14 = v5244;

    // 0x18142b996: mov r8, r14
    r8 = v5729;

    // 0x18142b999: xor r8, rsi
    r8 = v5736;

    // 0x18142b9a0: mov rcx, r8
    rcx = v5747;

    // 0x18142b9a7: mov r11, r8
    r11 = v5747;

    // 0x18142b9b1: or rax, rdi
    rax = t136;

    // 0x18142b9c5: mov rdi, r14
    rdi = v5729;

    // 0x18142b9c8: xor rdi, rsi
    rdi = v5794;

    // 0x18142b9cf: mov rcx, rdi
    rcx = v5805;

    // 0x18142b9d6: mov rbx, rdi
    rbx = v5805;

    // 0x18142b9e7: mov rdx, r13
    rdx = v5360;

    // 0x18142b9ea: sub rdx, rax
    rdx = t137;

    // 0x18142b9ed: sub rax, r9
    rax = t138;

    // 0x18142b9f0: mov r8, r9
    r8 = v5675;

    // 0x18142ba0f: mov r11, rcx
    r11 = v5899;

    // 0x18142ba23: mov rdi, r14
    rdi = v5729;

    // 0x18142ba26: xor rdi, rsi
    rdi = v5914;

    // 0x18142ba2d: mov rcx, rdi
    rcx = v5925;

    // 0x18142ba34: mov r9, rdi
    r9 = v5925;

    // 0x18142ba61: mov r10, rcx
    r10 = v5999;

    // 0x18142ba75: mov rdi, r14
    rdi = v5729;

    // 0x18142ba78: xor rdi, rsi
    rdi = v6014;

    // 0x18142ba7f: mov rcx, rdi
    rcx = v6025;

    // 0x18142ba86: mov r9, rdi
    r9 = v6025;

    // 0x18142babd: or r12, r11
    r12 = t139;

    // 0x18142bac0: mov r11, r10
    r11 = v6001;

    // 0x18142bac6: or r11, r12
    r11 = t140;

    // 0x18142bac9: mov rcx, rdx
    rcx = v5847;

    // 0x18142bacc: imul rcx, r11
    rcx = t141;

    // 0x18142bad0: add rcx, rax
    rcx = t142;

    // 0x18142bae4: mov rax, qword ptr [rbp - 0x70]
    rax = v3299;

    // 0x18142baff: imul rcx, r15
    rcx = v6146;

    // 0x18142bb12: mov r10, rcx
    r10 = v6198;

    // 0x18142bb15: mov r15, rcx
    r15 = v6198;

    // 0x18142bb18: xor r10, rax
    r10 = v6200;

    // 0x18142bb1f: mov rcx, r10
    rcx = v6213;

    // 0x18142bb26: mov rdi, r10
    rdi = v6213;

    // 0x18142bb3a: mov r9, r15
    r9 = v6204;

    // 0x18142bb3d: xor r9, rsi
    r9 = v6242;

    // 0x18142bb44: mov rcx, r9
    rcx = v6253;

    // 0x18142bb4b: mov rdx, r9
    rdx = v6253;

    // 0x18142bb7d: mov rdi, r15
    rdi = v6204;

    // 0x18142bb80: xor rdi, rsi
    rdi = v6320;

    // 0x18142bb87: mov rcx, rdi
    rcx = v6331;

    // 0x18142bb8e: mov r9, rdi
    r9 = v6331;

    // 0x18142bbb1: or rcx, rax
    rcx = v6313;

    // 0x18142bbc2: mov rsi, r15
    rsi = v6204;

    // 0x18142bbc9: xor rsi, rax
    rsi = v6403;

    // 0x18142bbd0: mov rcx, rsi
    rcx = v6425;

    // 0x18142bbd7: mov r9, rsi
    r9 = v6425;

    // 0x18142bc02: mov rax, qword ptr [rbp - 0x38]
    rax = v3929;

    // 0x18142bc06: lea edi, [r15 + rax]
    rdi = t143;

    // 0x18142bc0a: mov ecx, edi
    rcx = t143;

    // 0x18142bc12: and ecx, r15d
    rcx = t144;

    // 0x18142bc1b: seta r9b
    r9 = t145;

    // 0x18142bc1f: mov rax, qword ptr [rbp - 0x50]
    rax = v3984;

    // 0x18142bc23: add eax, r9d
    rax = t146;

    // 0x18142bc26: and eax, r15d
    rax = t147;

    // 0x18142bc2c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4136;

    // 0x18142bc30: adc esi, 0
    rsi = t148;

    // 0x18142bc33: sub edi, dword ptr [rbp - 0x150]
    rdi = t143;

    // 0x18142bc39: mov edx, edi
    rdx = t143;

    // 0x18142bc3b: and edx, r15d
    rdx = t149;

    // 0x18142bc47: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4380;

    // 0x18142bc4b: add ecx, r9d
    rcx = t150;

    // 0x18142bc4e: lea r10d, [rcx + r12]
    r10 = t150;

    // 0x18142bc52: mov r9, rcx
    r9 = v6608;

    // 0x18142bc55: mov ecx, r10d
    rcx = t150;

    // 0x18142bc58: and ecx, r15d
    rcx = t151;

    // 0x18142bc5b: add edi, 0xc
    rdi = t152;

    // 0x18142bc5e: and edi, r15d
    rdi = t153;

    // 0x18142bc63: mov rdi, r9
    rdi = v6618;

    // 0x18142bc66: adc edi, r12d
    rdi = t154;

    // 0x18142bc69: and edi, r15d
    rdi = t155;

    // 0x18142bc6c: mov r15, rdi
    r15 = v6667;

    // 0x18142bc73: seta dil
    rdi = t156;

    // 0x18142bc90: or eax, edi
    rax = t157;

    // 0x18142bc92: sub esi, dword ptr [rbp - 0x98]
    rsi = t148;

    // 0x18142bc9b: mov ecx, esi
    rcx = t148;

    // 0x18142bc9d: mov rdi, rsi
    rdi = v6734;

    // 0x18142bca0: adc ecx, eax
    rcx = t158;

    // 0x18142bca2: shr ecx, 0x11
    rcx = t159;

    // 0x18142bca5: and ecx, 1
    rcx = t160;

    // 0x18142bca8: mov esi, dword ptr [rbp - 0xe4]
    rsi = t66;

    // 0x18142bcae: mov r15d, esi
    r15 = t66;

    // 0x18142bcb1: and r15b, cl
    r15 = t161;

    // 0x18142bcb4: xor r15b, cl
    r15 = t162;

    // 0x18142bcb7: shl r10, 0x17
    r10 = t163;

    // 0x18142bcbb: or r10, rdx
    r10 = t164;

    // 0x18142bcbe: add edi, eax
    rdi = t165;

    // 0x18142bcc0: shl rdi, 0x2e
    rdi = t166;

    // 0x18142bcce: and r10, rax
    r10 = t167;

    // 0x18142bcd1: or r10, rdi
    r10 = t168;

    // 0x18142bcde: mov rdx, r10
    rdx = v6836;

    // 0x18142bce1: xor rdx, rax
    rdx = t169;

    // 0x18142bce4: imul rdx, rax
    rdx = t170;

    // 0x18142bce8: mov rcx, rdx
    rcx = v6854;

    // 0x18142bceb: shr rcx, 0x3c
    rcx = t171;

    // 0x18142bcef: mov r9, rdx
    r9 = v6854;

    // 0x18142bcf2: shr r9, 0x20
    r9 = t172;

    // 0x18142bcf6: shr r9, cl
    r9 = t173;

    // 0x18142bcf9: xor r9, rdx
    r9 = t174;

    // 0x18142bd06: mov r12, r10
    r12 = v6836;

    // 0x18142bd09: xor r12, rdi
    r12 = t175;

    // 0x18142bd0c: imul r12, rdi
    r12 = t176;

    // 0x18142bd10: mov rcx, r12
    rcx = v6901;

    // 0x18142bd13: shr rcx, 0x3c
    rcx = t177;

    // 0x18142bd17: mov rdx, r12
    rdx = v6901;

    // 0x18142bd1a: shr rdx, 0x20
    rdx = t178;

    // 0x18142bd1e: shr rdx, cl
    rdx = t179;

    // 0x18142bd21: imul r9, rax
    r9 = t180;

    // 0x18142bd25: xor rdx, r12
    rdx = t181;

    // 0x18142bd28: imul rdx, rdi
    rdx = t182;

    // 0x18142bd2c: xor rdx, r9
    rdx = t183;

    // 0x18142bd39: mov rdi, r10
    rdi = v6836;

    // 0x18142bd3c: xor rdi, rax
    rdi = t184;

    // 0x18142bd3f: imul rdi, rax
    rdi = t185;

    // 0x18142bd43: mov rcx, rdi
    rcx = v6963;

    // 0x18142bd46: shr rcx, 0x3c
    rcx = t186;

    // 0x18142bd4a: mov r12, rdi
    r12 = v6963;

    // 0x18142bd4d: shr r12, 0x20
    r12 = t187;

    // 0x18142bd51: shr r12, cl
    r12 = t188;

    // 0x18142bd5e: xor rcx, rdx
    rcx = t189;

    // 0x18142bd61: xor r12, rdi
    r12 = t190;

    // 0x18142bd64: imul r12, rax
    r12 = t191;

    // 0x18142bd68: xor r12, r9
    r12 = t192;

    // 0x18142bd75: xor rax, r12
    rax = t193;

    // 0x18142bd78: or rax, rcx
    rax = t194;

    // 0x18142bd85: xor r10, rdx
    r10 = t195;

    // 0x18142bd88: imul r10, rdx
    r10 = t196;

    // 0x18142bd8c: mov rcx, r10
    rcx = v7044;

    // 0x18142bd8f: shr rcx, 0x3c
    rcx = t197;

    // 0x18142bd93: mov rdi, r10
    rdi = v7044;

    // 0x18142bd96: shr rdi, 0x20
    rdi = t198;

    // 0x18142bd9a: shr rdi, cl
    rdi = t199;

    // 0x18142bd9d: xor rdi, r10
    rdi = t200;

    // 0x18142bda0: imul rdi, rdx
    rdi = t201;

    // 0x18142bda4: xor rdi, r9
    rdi = t202;

    // 0x18142bdb1: xor rcx, rdi
    rcx = t203;

    // 0x18142bdb4: or rcx, rax
    rcx = t204;

    // 0x18142bdb7: setne al
    rax = t205;

    // 0x18142bdba: or r8, r11
    r8 = t206;

    // 0x18142bdbd: not r15b
    r15 = t207;

    // 0x18142bdc0: and al, r15b
    rax = t208;

    // 0x18142bdc3: mov ecx, esi
    rcx = t66;

    // 0x18142bdc5: and cl, al
    rcx = t209;

    // 0x18142bdc7: xor cl, al
    rcx = t210;

    // 0x18142bdc9: movzx r10d, cl
    r10 = t211;

    // 0x18142bdcd: or r8, r10
    r8 = t212;

    // 0x18142bdd0: imul r8, qword ptr [rbp - 0x130]
    r8 = t213;

    // 0x18142bdec: add rax, r8
    rax = t214;

    // 0x18142bdef: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2845;

    // 0x18142bdf3: imul rax, rsi
    rax = v7174;

    // 0x18142bdfb: mov rax, qword ptr [rbp - 0x38]
    rax = v3929;

    // 0x18142bdff: add eax, 0xc
    rax = t215;

    // 0x18142be07: and eax, edi
    rax = t216;

    // 0x18142be0c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3984;

    // 0x18142be10: adc edx, 0
    rdx = t217;

    // 0x18142be13: mov ecx, edx
    rcx = t217;

    // 0x18142be15: shl rdx, 0x17
    rdx = t218;

    // 0x18142be19: or rdx, rax
    rdx = t219;

    // 0x18142be1c: and ecx, edi
    rcx = t220;

    // 0x18142be21: mov rax, qword ptr [rbp - 8]
    rax = v4017;

    // 0x18142be25: adc eax, 0
    rax = t221;

    // 0x18142be28: shl rax, 0x2e
    rax = t222;

    // 0x18142be36: and rdx, rcx
    rdx = t223;

    // 0x18142be39: or rdx, rax
    rdx = t224;

    // 0x18142be4a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2933;

    // 0x18142be51: xor rdx, rax
    rdx = v7316;

    // 0x18142be58: mov rcx, rdx
    rcx = v7327;

    // 0x18142be5f: mov r15, rdx
    r15 = v7327;

    // 0x18142be81: imul rax, qword ptr [rbp - 0x118]
    rax = v7376;

    // 0x18142be89: mov r8, rax
    r8 = v7384;

    // 0x18142be90: mov rax, qword ptr [rbp - 0x138]
    rax = v5981;

    // 0x18142beae: xor r14, rdx
    r14 = v7419;

    // 0x18142beb5: mov rcx, r14
    rcx = v7428;

    // 0x18142bebc: mov rsi, r14
    rsi = v7428;

    // 0x18142bec9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6089;

    // 0x18142bee0: mov rcx, rsi
    rcx = v7479;

    // 0x18142bef6: mov rax, rdi
    rax = v7461;

    // 0x18142bf05: sub rcx, rdx
    rcx = v7507;

    // 0x18142bf1c: mov r8, qword ptr [rbp - 0x70]
    r8 = v6204;

    // 0x18142bf24: add r8, qword ptr [rbp - 0x148]
    r8 = v5244;

    // 0x18142bf35: mov rdx, r8
    rdx = v7598;

    // 0x18142bf38: xor rdx, rdi
    rdx = v7606;

    // 0x18142bf3f: mov rcx, rdx
    rcx = v7617;

    // 0x18142bf46: mov rax, rdx
    rax = v7617;

    // 0x18142bf5d: mov r10, r8
    r10 = v7598;

    // 0x18142bf60: xor r10, rdx
    r10 = v7653;

    // 0x18142bf67: mov rcx, r10
    rcx = v7664;

    // 0x18142bf6e: mov r9, r10
    r9 = v7664;

    // 0x18142bf90: mov r13, qword ptr [rbp - 0x88]
    r13 = v5704;

    // 0x18142bf97: mov rbx, r13
    rbx = v7717;

    // 0x18142bf9a: xor rbx, rdx
    rbx = v7715;

    // 0x18142bfa1: mov rcx, rbx
    rcx = v7728;

    // 0x18142bfa8: mov rdi, rbx
    rdi = v7728;

    // 0x18142bfaf: shr rdi, cl
    rdi = v7743;

    // 0x18142bfd4: mov rdx, r13
    rdx = v7717;

    // 0x18142bfd7: xor rdx, rax
    rdx = v7788;

    // 0x18142bfde: mov rcx, rdx
    rcx = v7799;

    // 0x18142bfe5: mov rbx, rdx
    rbx = v7799;

    // 0x18142bfec: shr rbx, cl
    rbx = v7814;

    // 0x18142c003: mov r14, r8
    r14 = v7598;

    // 0x18142c006: xor r14, rdx
    r14 = v7846;

    // 0x18142c00d: mov rcx, r14
    rcx = v7857;

    // 0x18142c014: mov rax, r14
    rax = v7857;

    // 0x18142c03f: mov rdx, r13
    rdx = v7717;

    // 0x18142c042: xor rdx, rdi
    rdx = v7913;

    // 0x18142c049: mov rcx, rdx
    rcx = v7924;

    // 0x18142c050: mov r14, rdx
    r14 = v7924;

    // 0x18142c088: mov rdi, r13
    rdi = v7717;

    // 0x18142c08b: xor rdi, rdx
    rdi = v7989;

    // 0x18142c092: mov rcx, rdi
    rcx = v8000;

    // 0x18142c099: mov r14, rdi
    r14 = v8000;

    // 0x18142c0a0: shr r14, cl
    r14 = v8015;

    // 0x18142c0c4: mov rsi, r8
    rsi = v7598;

    // 0x18142c0c7: xor rsi, rdi
    rsi = v8056;

    // 0x18142c0ce: mov rcx, rsi
    rcx = v8067;

    // 0x18142c0d5: mov r14, rsi
    r14 = v8067;

    // 0x18142c111: mov r10, qword ptr [rbp - 0x30]
    r10 = v2845;

    // 0x18142c12b: xor r8, rax
    r8 = v8196;

    // 0x18142c132: mov rcx, r8
    rcx = v8205;

    // 0x18142c139: mov rdx, r8
    rdx = v8205;

    // 0x18142c154: xor r13, rax
    r13 = v8245;

    // 0x18142c15b: mov rcx, r13
    rcx = v8254;

    // 0x18142c162: mov rdi, r13
    rdi = v8254;

    // 0x18142c180: mov rax, qword ptr [rbp - 8]
    rax = v7538;

    // 0x18142c184: add rax, qword ptr [rbp - 0x10]
    rax = v7384;

    // 0x18142c19a: mov rax, rdi
    rax = v8340;

    // 0x18142c1a7: sub rax, r11
    rax = v8367;

    // 0x18142c1bb: add r14, r11
    r14 = v8355;

    // 0x18142c1c8: mov r11, qword ptr [rbp - 0x38]
    r11 = v3929;

    // 0x18142c1cc: mov rsi, r11
    rsi = v8418;

    // 0x18142c1cf: xor rsi, rdx
    rsi = t225;

    // 0x18142c1d2: imul rsi, rdx
    rsi = t226;

    // 0x18142c1d6: mov rcx, rsi
    rcx = v8429;

    // 0x18142c1d9: shr rcx, 0x3c
    rcx = t227;

    // 0x18142c1dd: mov rdi, rsi
    rdi = v8429;

    // 0x18142c1e0: shr rdi, 0x20
    rdi = t228;

    // 0x18142c1e4: shr rdi, cl
    rdi = t229;

    // 0x18142c1f4: sub rax, rbx
    rax = v8460;

    // 0x18142c1f7: xor rdi, rsi
    rdi = t230;

    // 0x18142c1fa: imul rdi, rdx
    rdi = t231;

    // 0x18142c208: mov r8, r11
    r8 = v8418;

    // 0x18142c20b: xor r8, rsi
    r8 = t232;

    // 0x18142c20e: imul r8, rsi
    r8 = t233;

    // 0x18142c212: mov rcx, r8
    rcx = v8498;

    // 0x18142c215: shr rcx, 0x3c
    rcx = t234;

    // 0x18142c219: mov rdx, r8
    rdx = v8498;

    // 0x18142c21c: shr rdx, 0x20
    rdx = t235;

    // 0x18142c220: shr rdx, cl
    rdx = t236;

    // 0x18142c223: xor rdx, r8
    rdx = t237;

    // 0x18142c226: imul rdx, rsi
    rdx = t238;

    // 0x18142c22a: xor rdx, rdi
    rdx = t239;

    // 0x18142c237: mov r8, r11
    r8 = v8418;

    // 0x18142c23a: xor r8, rsi
    r8 = t240;

    // 0x18142c23d: imul r8, rsi
    r8 = t241;

    // 0x18142c241: mov rcx, r8
    rcx = v8556;

    // 0x18142c244: shr rcx, 0x3c
    rcx = t242;

    // 0x18142c248: mov r9, r8
    r9 = v8556;

    // 0x18142c24b: shr r9, 0x20
    r9 = t243;

    // 0x18142c24f: shr r9, cl
    r9 = t244;

    // 0x18142c25c: xor rcx, rdx
    rcx = t245;

    // 0x18142c25f: xor r9, r8
    r9 = t246;

    // 0x18142c262: imul r9, rsi
    r9 = t247;

    // 0x18142c266: xor r9, rdi
    r9 = t248;

    // 0x18142c273: xor rdx, r9
    rdx = t249;

    // 0x18142c276: mov r13, qword ptr [rbp - 0x28]
    r13 = v5204;

    // 0x18142c27a: mov esi, r13d
    rsi = t115;

    // 0x18142c27d: and sil, r10b
    rsi = t250;

    // 0x18142c280: movzx esi, sil
    rsi = t251;

    // 0x18142c293: or rdx, rcx
    rdx = t252;

    // 0x18142c296: sete dl
    rdx = t253;

    // 0x18142c2a3: mov r8, r11
    r8 = v8418;

    // 0x18142c2a6: xor r8, rsi
    r8 = t254;

    // 0x18142c2a9: imul r8, rsi
    r8 = t255;

    // 0x18142c2ad: mov rcx, r8
    rcx = v8682;

    // 0x18142c2b0: shr rcx, 0x3c
    rcx = t256;

    // 0x18142c2b4: mov r9, r8
    r9 = v8682;

    // 0x18142c2b7: shr r9, 0x20
    r9 = t257;

    // 0x18142c2bb: shr r9, cl
    r9 = t258;

    // 0x18142c2be: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7298;

    // 0x18142c2c6: mov rax, qword ptr [rbp - 0x60]
    rax = v7184;

    // 0x18142c2ce: xor r9, r8
    r9 = t259;

    // 0x18142c2d1: imul r9, rsi
    r9 = t260;

    // 0x18142c2d5: and dl, r10b
    rdx = t261;

    // 0x18142c2d8: xor r9, rdi
    r9 = t262;

    // 0x18142c2ed: sete sil
    rsi = t263;

    // 0x18142c2f1: movzx ecx, dl
    rcx = t264;

    // 0x18142c2f4: and esi, ecx
    rsi = t265;

    // 0x18142c2f6: mov r12, rsi
    r12 = v8772;

    // 0x18142c303: mov r8, r11
    r8 = v8418;

    // 0x18142c306: xor r8, r10
    r8 = t266;

    // 0x18142c309: imul r8, r10
    r8 = t267;

    // 0x18142c30d: mov rcx, r8
    rcx = v8792;

    // 0x18142c310: shr rcx, 0x3c
    rcx = t268;

    // 0x18142c314: mov rdx, r8
    rdx = v8792;

    // 0x18142c317: shr rdx, 0x20
    rdx = t269;

    // 0x18142c31b: shr rdx, cl
    rdx = t270;

    // 0x18142c31e: xor rdx, r8
    rdx = t271;

    // 0x18142c32b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3395;

    // 0x18142c332: xor rsi, r8
    rsi = v8828;

    // 0x18142c339: mov rax, rsi
    rax = v8839;

    // 0x18142c340: mov r9, rsi
    r9 = v8839;

    // 0x18142c34c: imul rdx, r10
    rdx = t272;

    // 0x18142c350: xor rdx, rdi
    rdx = t273;

    // 0x18142c368: sub rdx, r15
    rdx = t274;

    // 0x18142c36b: mov r10, qword ptr [rbp - 8]
    r10 = v8321;

    // 0x18142c36f: sub rdx, r10
    rdx = t275;

    // 0x18142c372: mov r11, qword ptr [rbp - 0x58]
    r11 = v8107;

    // 0x18142c376: sub rdx, r11
    rdx = v8920;

    // 0x18142c379: mov rsi, r9
    rsi = v8892;

    // 0x18142c37f: add rsi, rdx
    rsi = t276;

    // 0x18142c382: sub rdx, rbx
    rdx = v8930;

    // 0x18142c385: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8647;

    // 0x18142c38c: sub rdx, rdi
    rdx = v8952;

    // 0x18142c399: add rax, rdx
    rax = t277;

    // 0x18142c39f: and r13d, r12d
    r13 = t278;

    // 0x18142c3a6: imul rax, r13
    rax = t279;

    // 0x18142c3aa: sub r9, rbx
    r9 = v8980;

    // 0x18142c3ad: sub r9, rdi
    r9 = v9011;

    // 0x18142c3b0: sub r9, rax
    r9 = t280;

    // 0x18142c3bd: add rcx, r9
    rcx = t281;

    // 0x18142c3c0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2845;

    // 0x18142c3c4: mov r8, qword ptr [rbp - 0x68]
    r8 = v3702;

    // 0x18142c3cb: and r12d, r8d
    r12 = t282;

    // 0x18142c3ce: imul rcx, rdx
    rcx = v9037;

    // 0x18142c3d2: mov r14, rdx
    r14 = v9049;

    // 0x18142c3d9: sub rsi, rbx
    rsi = v8944;

    // 0x18142c3dc: sub rsi, rdi
    rsi = v9081;

    // 0x18142c3df: sub rsi, rax
    rsi = t283;

    // 0x18142c3e2: sub rsi, rcx
    rsi = t284;

    // 0x18142c3ef: add rdx, rsi
    rdx = t285;

    // 0x18142c3fc: add r15, r11
    r15 = v9131;

    // 0x18142c3ff: add r15, rbx
    r15 = v9139;

    // 0x18142c402: add r15, rdi
    r15 = v9147;

    // 0x18142c405: add r15, rax
    r15 = t286;

    // 0x18142c408: add r15, rcx
    r15 = t287;

    // 0x18142c415: add rax, r15
    rax = t288;

    // 0x18142c418: imul rdx, r12
    rdx = t289;

    // 0x18142c420: add rax, rdx
    rax = t290;

    // 0x18142c427: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5999;

    // 0x18142c435: mov r8, qword ptr [rbp - 0x20]
    r8 = v6104;

    // 0x18142c439: or r8, qword ptr [rbp - 0x120]
    r8 = v9232;

    // 0x18142c44a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3929;

    // 0x18142c44e: mov rsi, rdi
    rsi = v9243;

    // 0x18142c451: xor rsi, rdx
    rsi = t291;

    // 0x18142c454: imul rsi, rdx
    rsi = t292;

    // 0x18142c458: mov rcx, rsi
    rcx = v9254;

    // 0x18142c45b: shr rcx, 0x3c
    rcx = t293;

    // 0x18142c45f: mov rax, rsi
    rax = v9254;

    // 0x18142c462: shr rax, 0x20
    rax = t294;

    // 0x18142c466: shr rax, cl
    rax = t295;

    // 0x18142c46c: xor rax, rsi
    rax = t296;

    // 0x18142c46f: imul rax, rdx
    rax = t297;

    // 0x18142c47d: mov rsi, rdi
    rsi = v9243;

    // 0x18142c480: xor rsi, rdx
    rsi = t298;

    // 0x18142c483: imul rsi, rdx
    rsi = t299;

    // 0x18142c487: mov rcx, rsi
    rcx = v9312;

    // 0x18142c48a: shr rcx, 0x3c
    rcx = t300;

    // 0x18142c48e: mov rdi, rsi
    rdi = v9312;

    // 0x18142c491: shr rdi, 0x20
    rdi = t301;

    // 0x18142c495: shr rdi, cl
    rdi = t302;

    // 0x18142c498: xor rdi, rsi
    rdi = t303;

    // 0x18142c49b: imul rdi, rdx
    rdi = t304;

    // 0x18142c49f: xor rdi, rax
    rdi = t305;

    // 0x18142c4b3: xor rcx, rdi
    rcx = t306;

    // 0x18142c4c7: lea rsi, [rcx + rax]
    rsi = t307;

    // 0x18142c4cb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3877;

    // 0x18142c4cf: mov eax, ecx
    rax = t308;

    // 0x18142c4d1: and eax, esi
    rax = t309;

    // 0x18142c4d3: add eax, eax
    rax = t310;

    // 0x18142c4d5: lea r15d, [rsi + rcx]
    r15 = t311;

    // 0x18142c4d9: mov r10, rcx
    r10 = v9394;

    // 0x18142c4dc: mov edx, r15d
    rdx = t311;

    // 0x18142c4df: sub r15d, eax
    r15 = t312;

    // 0x18142c4e2: mov r11, rcx
    r11 = v9394;

    // 0x18142c4e5: shr r11, 0x16
    r11 = t313;

    // 0x18142c4e9: mov rax, rsi
    rax = v9392;

    // 0x18142c4ec: shr rax, 0x16
    rax = t314;

    // 0x18142c4f0: and r11d, eax
    r11 = t315;

    // 0x18142c4f3: mov rax, qword ptr [rbp - 0xc8]
    rax = v3799;

    // 0x18142c4fa: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6204;

    // 0x18142c4fe: sub rax, rcx
    rax = v9458;

    // 0x18142c501: mov r9, qword ptr [rbp - 0x10]
    r9 = v8634;

    // 0x18142c505: or r9, qword ptr [rbp - 0x40]
    r9 = v9470;

    // 0x18142c509: mov rbx, r14
    rbx = v9068;

    // 0x18142c50c: or rbx, r12
    rbx = t316;

    // 0x18142c50f: or rbx, r9
    rbx = t317;

    // 0x18142c516: mov r12, r8
    r12 = v9283;

    // 0x18142c519: mov r13, r8
    r13 = v9283;

    // 0x18142c51c: or r13, qword ptr [rbp - 0x28]
    r13 = t318;

    // 0x18142c520: or r13, rbx
    r13 = t319;

    // 0x18142c523: mov r8, qword ptr [rbp - 0x18]
    r8 = v7571;

    // 0x18142c527: or r13, r8
    r13 = v9517;

    // 0x18142c52a: imul rax, r13
    rax = t320;

    // 0x18142c52e: add rax, rcx
    rax = v9533;

    // 0x18142c538: mov rax, qword ptr [rbp - 0xd0]
    rax = v3812;

    // 0x18142c53f: sub rax, qword ptr [rbp - 0xf0]
    rax = t321;

    // 0x18142c54d: or r9, r8
    r9 = v9472;

    // 0x18142c557: or r12, r9
    r12 = t322;

    // 0x18142c55e: imul r12, rax
    r12 = t323;

    // 0x18142c562: mov rax, r10
    rax = v9419;

    // 0x18142c565: mov ecx, eax
    rcx = t324;

    // 0x18142c56d: and ecx, r8d
    rcx = t325;

    // 0x18142c570: and edx, r8d
    rdx = t326;

    // 0x18142c573: and r15d, r8d
    r15 = t327;

    // 0x18142c576: shr rax, 0x17
    rax = t328;

    // 0x18142c57a: mov rbx, rsi
    rbx = v9392;

    // 0x18142c57d: shr rbx, 0x17
    rbx = t329;

    // 0x18142c581: lea edi, [rbx + rax]
    rdi = t330;

    // 0x18142c584: and eax, r8d
    rax = t331;

    // 0x18142c592: seta r14b
    r14 = t332;

    // 0x18142c59c: seta r9b
    r9 = t333;

    // 0x18142c5a0: add edi, r14d
    rdi = t334;

    // 0x18142c5a3: mov r8d, edi
    r8 = t334;

    // 0x18142c5a6: and r8d, r10d
    r8 = t335;

    // 0x18142c5a9: sub edi, r11d
    rdi = t336;

    // 0x18142c5ac: sub edi, r9d
    rdi = t337;

    // 0x18142c5af: and r10d, edi
    r10 = t338;

    // 0x18142c5b2: shl rdi, 0x17
    rdi = t339;

    // 0x18142c5b6: or r15, rdi
    r15 = t340;

    // 0x18142c5b9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3877;

    // 0x18142c5bd: mov rdx, rcx
    rdx = v9770;

    // 0x18142c5c0: shr rdx, 0x2d
    rdx = t341;

    // 0x18142c5c4: mov rdi, rsi
    rdi = v9392;

    // 0x18142c5c7: shr rsi, 0x2d
    rsi = t342;

    // 0x18142c5cb: and edx, esi
    rdx = t343;

    // 0x18142c5cd: mov rsi, rcx
    rsi = v9770;

    // 0x18142c5d0: shr rsi, 0x2e
    rsi = t344;

    // 0x18142c5d4: shr rdi, 0x2e
    rdi = t345;

    // 0x18142c5dd: seta cl
    rcx = t346;

    // 0x18142c5e0: add ebx, r14d
    rbx = t347;

    // 0x18142c5eb: sete al
    rax = t348;

    // 0x18142c5ee: and eax, r14d
    rax = t349;

    // 0x18142c5f1: or eax, ecx
    rax = t350;

    // 0x18142c5f8: seta cl
    rcx = t351;

    // 0x18142c5fb: add r11d, r9d
    r11 = t352;

    // 0x18142c5fe: neg r11d
    r11 = t353;

    // 0x18142c60a: sete bl
    rbx = t354;

    // 0x18142c60d: and ebx, r9d
    rbx = t355;

    // 0x18142c610: or ebx, ecx
    rbx = t356;

    // 0x18142c612: add ebx, edx
    rbx = t357;

    // 0x18142c614: add edi, esi
    rdi = t358;

    // 0x18142c616: add edi, eax
    rdi = t359;

    // 0x18142c618: sub edi, ebx
    rdi = t360;

    // 0x18142c61a: shl rdi, 0x2e
    rdi = t361;

    // 0x18142c628: and r15, rax
    r15 = t362;

    // 0x18142c62b: or r15, rdi
    r15 = t363;

    // 0x18142c632: mov r11, r15
    r11 = v9991;

    // 0x18142c635: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3864;

    // 0x18142c63c: sub r11, r15
    r11 = t364;

    // 0x18142c63f: sub r11, r12
    r11 = t365;

    // 0x18142c642: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9558;

    // 0x18142c649: sub rdx, r12
    rdx = t366;

    // 0x18142c64c: lea rax, [r12 + r15]
    rax = t367;

    // 0x18142c650: mov rcx, r11
    rcx = v10021;

    // 0x18142c653: mov r12, qword ptr [rbp - 0x28]
    r12 = v8989;

    // 0x18142c657: imul rcx, r12
    rcx = t368;

    // 0x18142c65b: add rax, rcx
    rax = t369;

    // 0x18142c65e: sub rdx, rcx
    rdx = t370;

    // 0x18142c661: sub r11, rcx
    r11 = t371;

    // 0x18142c664: mov r9, qword ptr [rbp - 0x30]
    r9 = v9049;

    // 0x18142c668: imul rdx, r9
    rdx = v10057;

    // 0x18142c66c: add rax, rdx
    rax = t372;

    // 0x18142c66f: sub r11, rdx
    r11 = t373;

    // 0x18142c672: mov r10, qword ptr [rbp - 0x68]
    r10 = v9057;

    // 0x18142c676: imul r11, r10
    r11 = t374;

    // 0x18142c67a: add r11, rax
    r11 = t375;

    // 0x18142c687: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2796;

    // 0x18142c691: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3825;

    // 0x18142c698: sub rdi, rax
    rdi = t376;

    // 0x18142c6a5: add rdi, rcx
    rdi = t377;

    // 0x18142c6a8: mov r8, qword ptr [rbp - 0x20]
    r8 = v9595;

    // 0x18142c6ac: imul r8, rdi
    r8 = t378;

    // 0x18142c6b0: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3786;

    // 0x18142c6b7: sub rsi, rax
    rsi = t379;

    // 0x18142c6ba: sub rsi, r8
    rsi = t380;

    // 0x18142c6bd: add rsi, rcx
    rsi = t381;

    // 0x18142c6c0: mov rcx, rsi
    rcx = v10164;

    // 0x18142c6d0: mov rax, rsi
    rax = v10164;

    // 0x18142c6d3: imul rax, r12
    rax = t382;

    // 0x18142c6d7: mov rsi, rdi
    rsi = v10132;

    // 0x18142c6da: sub rsi, r8
    rsi = t383;

    // 0x18142c6dd: sub rsi, rax
    rsi = t384;

    // 0x18142c6e0: sub rcx, rax
    rcx = t385;

    // 0x18142c6e3: add r8, rbx
    r8 = v10142;

    // 0x18142c6e6: add r8, rax
    r8 = t386;

    // 0x18142c6e9: imul rsi, r9
    rsi = v10200;

    // 0x18142c6ed: sub rcx, rsi
    rcx = t387;

    // 0x18142c6f0: add r8, rsi
    r8 = t388;

    // 0x18142c6f3: imul rcx, r10
    rcx = t389;

    // 0x18142c6f7: add r8, rcx
    r8 = t390;

    // 0x18142c6fe: mov r8, qword ptr [rbp - 0x100]
    r8 = v2971;

    // 0x18142c705: mov r14, r8
    r14 = v10275;

    // 0x18142c708: mov r10, qword ptr [rbp - 0x48]
    r10 = v7461;

    // 0x18142c70c: or r14, r10
    r14 = v10277;

    // 0x18142c70f: or r14, r12
    r14 = t391;

    // 0x18142c712: or r14, qword ptr [rbp - 0x58]
    r14 = t392;

    // 0x18142c716: mov rax, qword ptr [rbp - 0x168]
    rax = v3838;

    // 0x18142c71d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3929;

    // 0x18142c721: sub rcx, rax
    rcx = t393;

    // 0x18142c724: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7571;

    // 0x18142c728: or r14, rdi
    r14 = v10295;

    // 0x18142c72b: imul r14, rcx
    r14 = t394;

    // 0x18142c72f: add r14, rax
    r14 = t395;

    // 0x18142c74c: xor rcx, qword ptr [rbp - 0x78]
    rcx = t396;

    // 0x18142c750: mov rax, qword ptr [rbp - 0xd8]
    rax = v3851;

    // 0x18142c757: sub rax, rcx
    rax = t397;

    // 0x18142c75a: imul rax, r13
    rax = t398;

    // 0x18142c75e: add rax, rcx
    rax = t399;

    // 0x18142c768: mov rax, rdx
    rax = v10111;

    // 0x18142c76d: mov rcx, r15
    rcx = v10011;

    // 0x18142c770: and rcx, 0xffffffffffffff00
    rcx = t400;

    // 0x18142c77a: or rax, rcx
    rax = t401;

    // 0x18142c787: mov rcx, rax
    rcx = v10414;

    // 0x18142c78a: imul rcx, r9
    rcx = t402;

    // 0x18142c790: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3237;

    // 0x18142c7a1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3149;

    // 0x18142c7c7: add r13, rcx
    r13 = v10425;

    // 0x18142c7ca: imul rax, rdx
    rax = t403;

    // 0x18142c7d6: add rdx, rax
    rdx = v10487;

    // 0x18142c7d9: add rbx, rdx
    rbx = v10497;

    // 0x18142c7dc: mov rax, rbx
    rax = v10505;

    // 0x18142c7df: imul rax, r8
    rax = v10513;

    // 0x18142c7e3: sub rdx, rax
    rdx = t404;

    // 0x18142c7e6: add r15, rdx
    r15 = t405;

    // 0x18142c7ed: sub rbx, rax
    rbx = t406;

    // 0x18142c7f0: sub rbx, r15
    rbx = v10539;

    // 0x18142c7fd: mov r12, qword ptr [rbp - 0x70]
    r12 = v6204;

    // 0x18142c801: mov r9, r12
    r9 = v10557;

    // 0x18142c804: xor r9, rsi
    r9 = v10555;

    // 0x18142c80b: mov rcx, r9
    rcx = v10568;

    // 0x18142c812: mov r8, r9
    r8 = v10568;

    // 0x18142c829: xor r12, r9
    r12 = v10604;

    // 0x18142c830: mov rcx, r12
    rcx = v10613;

    // 0x18142c837: mov r10, r12
    r10 = v10613;

    // 0x18142c86a: mov rsi, rdi
    rsi = v10314;

    // 0x18142c871: add rcx, rdx
    rcx = t407;

    // 0x18142c874: sub rcx, r15
    rcx = v10685;

    // 0x18142c877: sub rcx, rsi
    rcx = v10693;

    // 0x18142c884: add rdi, rcx
    rdi = t408;

    // 0x18142c891: xor r8, qword ptr [rbp - 0xa0]
    r8 = t409;

    // 0x18142c898: add r8, rdx
    r8 = t410;

    // 0x18142c89b: mov r12, qword ptr [rbp - 0x40]
    r12 = v8178;

    // 0x18142c8a3: sub r8, r15
    r8 = v10728;

    // 0x18142c8a6: sub r8, rsi
    r8 = v10742;

    // 0x18142c8ad: sub r8, rdi
    r8 = v10750;

    // 0x18142c8b0: sub rbx, rdx
    rbx = v10547;

    // 0x18142c8b3: mov rsi, rbx
    rsi = v10768;

    // 0x18142c8b6: imul rsi, qword ptr [rbp - 0x10]
    rsi = t411;

    // 0x18142c8bb: sub r8, rsi
    r8 = t412;

    // 0x18142c8c8: add rcx, r8
    rcx = t413;

    // 0x18142c8cb: add rax, r13
    rax = t414;

    // 0x18142c8ce: add rax, r15
    rax = v10800;

    // 0x18142c8d1: add rax, rdx
    rax = v10808;

    // 0x18142c8d4: sub rbx, rsi
    rbx = t415;

    // 0x18142c8d7: add rax, rsi
    rax = t416;

    // 0x18142c8da: mov rdx, rcx
    rdx = v10792;

    // 0x18142c8dd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8989;

    // 0x18142c8e1: imul rdx, rsi
    rdx = t417;

    // 0x18142c8e5: sub rbx, rdx
    rbx = t418;

    // 0x18142c8e8: sub rcx, rdx
    rcx = t419;

    // 0x18142c8eb: add rax, rdx
    rax = t420;

    // 0x18142c8ee: mov r15, qword ptr [rbp - 0x30]
    r15 = v9049;

    // 0x18142c8f2: imul rbx, r15
    rbx = v10848;

    // 0x18142c8f6: sub rcx, rbx
    rcx = t421;

    // 0x18142c8f9: add rax, rbx
    rax = t422;

    // 0x18142c8fc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9057;

    // 0x18142c900: imul rcx, rbx
    rcx = t423;

    // 0x18142c904: add rax, rcx
    rax = t424;

    // 0x18142c907: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3680;

    // 0x18142c90e: or rcx, qword ptr [rbp - 0x1a8]
    rcx = v3557;

    // 0x18142c915: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3877;

    // 0x18142c919: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9991;

    // 0x18142c91d: sub rdi, rdx
    rdi = t425;

    // 0x18142c920: or rcx, qword ptr [rbp - 0x1b0]
    rcx = v3506;

    // 0x18142c927: mov r9, qword ptr [rbp - 0x188]
    r9 = v2673;

    // 0x18142c92e: mov rcx, qword ptr [rbp - 8]
    rcx = v9204;

    // 0x18142c935: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9537;

    // 0x18142c944: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10256;

    // 0x18142c956: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10375;

    // 0x18142c96b: setne al
    rax = t426;

    // 0x18142c96e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2815;

    // 0x18142c97c: mov r14, rsi
    r14 = v10842;

    // 0x18142c97f: or eax, ebx
    rax = t282;

    // 0x18142c981: imul rax, rdi
    rax = t427;

    // 0x18142c985: add rax, rdx
    rax = t428;

    // 0x18142c999: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2933;

    // 0x18142c9a0: mov rcx, rdi
    rcx = v11077;

    // 0x18142c9a7: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10449;

    // 0x18142c9c4: add rax, rcx
    rax = v11081;

    // 0x18142c9d3: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4721;

    // 0x18142c9da: shl rsi, 0x17
    rsi = t429;

    // 0x18142c9de: mov r10, qword ptr [rbp - 0x180]
    r10 = v4674;

    // 0x18142c9e5: or r10, rsi
    r10 = t430;

    // 0x18142c9f2: and r10, rsi
    r10 = t431;

    // 0x18142c9f5: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4812;

    // 0x18142c9fc: shl rsi, 0x2e
    rsi = t432;

    // 0x18142ca00: or r10, rsi
    r10 = t433;

    // 0x18142ca03: imul r10, rdx
    r10 = t434;

    // 0x18142ca07: add rdi, rcx
    rdi = v11113;

    // 0x18142ca0a: add r10, rdi
    r10 = v11160;

    // 0x18142ca0d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2971;

    // 0x18142ca14: imul rsi, r10
    rsi = v11172;

    // 0x18142ca18: mov r8, qword ptr [rbp - 0x50]
    r8 = v7298;

    // 0x18142ca1c: add r8, rdi
    r8 = v11186;

    // 0x18142ca1f: sub r8, rsi
    r8 = t435;

    // 0x18142ca22: mov r11, qword ptr [rbp - 0x48]
    r11 = v7461;

    // 0x18142ca2a: lea rdx, [rsi + r8]
    rdx = v11182;

    // 0x18142ca2e: add rax, rdx
    rax = v11210;

    // 0x18142ca31: sub r10, rdx
    r10 = t436;

    // 0x18142ca34: add rdi, qword ptr [rbp - 0xb8]
    rdi = v9372;

    // 0x18142ca3b: mov r13, qword ptr [rbp - 0xa8]
    r13 = v9577;

    // 0x18142ca42: imul r10, r13
    r10 = t437;

    // 0x18142ca46: sub rdi, rsi
    rdi = t438;

    // 0x18142ca49: sub rdi, r8
    rdi = v11242;

    // 0x18142ca4c: sub rdi, r10
    rdi = t439;

    // 0x18142ca59: add rdi, rdx
    rdi = t440;

    // 0x18142ca5c: sub rcx, rsi
    rcx = t441;

    // 0x18142ca5f: sub rcx, r8
    rcx = v11276;

    // 0x18142ca62: add rax, r10
    rax = t442;

    // 0x18142ca65: sub rcx, r10
    rcx = t443;

    // 0x18142ca68: mov rdx, rdi
    rdx = v11268;

    // 0x18142ca6b: imul rdx, r14
    rdx = t444;

    // 0x18142ca6f: add rax, rdx
    rax = t445;

    // 0x18142ca72: sub rcx, rdx
    rcx = t446;

    // 0x18142ca75: sub rdi, rdx
    rdi = t447;

    // 0x18142ca78: imul rcx, r15
    rcx = v11322;

    // 0x18142ca7c: add rax, rcx
    rax = t448;

    // 0x18142ca7f: mov rdx, rdi
    rdx = v11330;

    // 0x18142ca82: sub rdx, rcx
    rdx = t449;

    // 0x18142ca85: imul rdx, rbx
    rdx = t450;

    // 0x18142ca89: add rdx, rax
    rdx = t451;

    // 0x18142caba: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8340;

    // 0x18142cac8: sub rcx, rax
    rcx = v11412;

    // 0x18142cacb: mov rdx, rcx
    rdx = v11420;

    // 0x18142cadf: add rcx, rax
    rcx = v11406;

    // 0x18142cae2: mov rax, rcx
    rax = v11444;

    // 0x18142caed: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8892;

    // 0x18142caf4: sub rdx, rcx
    rdx = v11466;

    // 0x18142caf7: sub rdx, rax
    rdx = v11468;

    // 0x18142cafa: mov rsi, rdx
    rsi = v11476;

    // 0x18142cb0a: add rcx, qword ptr [rbp - 0x110]
    rcx = v3773;

    // 0x18142cb11: add rcx, rax
    rcx = v11496;

    // 0x18142cb25: add rax, rdx
    rax = v11514;

    // 0x18142cb39: imul rcx, qword ptr [rbp - 0x118]
    rcx = v11545;

    // 0x18142cb52: sub rcx, rax
    rcx = v11547;

    // 0x18142cb67: sub rcx, rdx
    rcx = v11565;

    // 0x18142cb78: imul rdi, r14
    rdi = t452;

    // 0x18142cb7c: sub rcx, rdi
    rcx = t453;

    // 0x18142cb7f: add r8, rcx
    r8 = t454;

    // 0x18142cb82: imul r8, r15
    r8 = v11605;

    // 0x18142cb86: sub rcx, r8
    rcx = t455;

    // 0x18142cb89: add rcx, rsi
    rcx = t456;

    // 0x18142cb8c: imul rcx, rbx
    rcx = t457;

    // 0x18142cb90: add rax, qword ptr [rbp - 0x1b8]
    rax = v3583;

    // 0x18142cb97: add rax, rdx
    rax = v11637;

    // 0x18142cb9a: add rax, rdi
    rax = t458;

    // 0x18142cb9d: add rax, r8
    rax = t459;

    // 0x18142cba0: add rax, rcx
    rax = t460;

    // 0x18142cbad: add rcx, rax
    rcx = t461;

    // 0x18142cbb0: add rcx, qword ptr [rbp - 8]
    rcx = t462;

    // 0x18142cbb4: mov r12, r9
    r12 = v10936;

    // 0x18142cbbe: pop rbp
    rbp = v2057;

    // 0x1803ee951: mov rsp, r12
    rsp = v11695;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10951;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10101;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10975;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10327;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10999;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10900;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11056;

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
    rax = v11364;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v11737;

    // 0x180198970: mov r8, rcx
    r8 = v11737;

    // 0x180198973: imul r8, rax
    r8 = t463;

    // 0x180198977: mov r14, r8
    r14 = v11875;

    // 0x18019897a: shr r14, 0x20
    r14 = t464;

    // 0x18019897e: mov rcx, r8
    rcx = v11875;

    // 0x180198981: shr rcx, 0x3c
    rcx = t465;

    // 0x180198985: shr r14, cl
    r14 = t466;

    // 0x180198988: mov rsi, rdx
    rsi = v11739;

    // 0x18019898b: xor r14, r8
    r14 = t467;

    // 0x18019898e: imul r14, rax
    r14 = t468;

    // 0x180198992: xor r14, rdi
    r14 = t469;

    // 0x18019899f: imul rax, r14
    rax = t470;

    // 0x1801989aa: neg rax
    rax = t471;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t472;

    // 0x1801989c6: neg rax
    rax = t473;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t474;

    // 0x1801989e2: neg rax
    rax = t475;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t476;

    // 0x180198a01: xor r8, rdi
    r8 = t477;

    // 0x180198a04: xor r8, rax
    r8 = t478;

    // 0x180198a11: imul rax, r14
    rax = t479;

    // 0x180198a1c: sub r9, rax
    r9 = t480;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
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
    *(uint8_t*)0x7fff001fee7f = t488;
    *(uint8_t*)0x7fff001fee7e = t489;
    *(uint8_t*)0x7fff001fee7d = t490;
    *(uint8_t*)0x7fff001fee7c = t491;
    *(uint8_t*)0x7fff001fee7b = t492;
    *(uint8_t*)0x7fff001fee7a = t493;
    *(uint8_t*)0x7fff001fee79 = t494;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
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
    *(uint8_t*)0x7fff001feebf = t502;
    *(uint8_t*)0x7fff001feebe = t503;
    *(uint8_t*)0x7fff001feebd = t504;
    *(uint8_t*)0x7fff001feebc = t505;
    *(uint8_t*)0x7fff001feebb = t506;
    *(uint8_t*)0x7fff001feeba = t507;
    *(uint8_t*)0x7fff001feeb9 = t508;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t509;
    *(uint8_t*)0x7fff001feec6 = t510;
    *(uint8_t*)0x7fff001feec5 = t511;
    *(uint8_t*)0x7fff001feec4 = t512;
    *(uint8_t*)0x7fff001feec3 = t513;
    *(uint8_t*)0x7fff001feec2 = t514;
    *(uint8_t*)0x7fff001feec1 = t515;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t516;
    *(uint8_t*)0x7fff001feee6 = t517;
    *(uint8_t*)0x7fff001feee5 = t518;
    *(uint8_t*)0x7fff001feee4 = t519;
    *(uint8_t*)0x7fff001feee3 = t520;
    *(uint8_t*)0x7fff001feee2 = t521;
    *(uint8_t*)0x7fff001feee1 = t522;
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
    *(uint8_t*)0x7fff001feeff = t523;
    *(uint8_t*)0x7fff001feefe = t524;
    *(uint8_t*)0x7fff001feefd = t525;
    *(uint8_t*)0x7fff001feefc = t526;
    *(uint8_t*)0x7fff001feefb = t527;
    *(uint8_t*)0x7fff001feefa = t528;
    *(uint8_t*)0x7fff001feef9 = t529;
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
    *(uint8_t*)0x7fff001fef0f = t530;
    *(uint8_t*)0x7fff001fef0e = t531;
    *(uint8_t*)0x7fff001fef0d = t532;
    *(uint8_t*)0x7fff001fef0c = t533;
    *(uint8_t*)0x7fff001fef0b = t534;
    *(uint8_t*)0x7fff001fef0a = t535;
    *(uint8_t*)0x7fff001fef09 = t536;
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
    *(uint8_t*)0x7fff001fef37 = t537;
    *(uint8_t*)0x7fff001fef36 = t538;
    *(uint8_t*)0x7fff001fef35 = t539;
    *(uint8_t*)0x7fff001fef34 = t540;
    *(uint8_t*)0x7fff001fef33 = t541;
    *(uint8_t*)0x7fff001fef32 = t542;
    *(uint8_t*)0x7fff001fef31 = t543;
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
    *(uint8_t*)0x7fff001fef67 = t544;
    *(uint8_t*)0x7fff001fef66 = t545;
    *(uint8_t*)0x7fff001fef65 = t546;
    *(uint8_t*)0x7fff001fef64 = t547;
    *(uint8_t*)0x7fff001fef63 = t548;
    *(uint8_t*)0x7fff001fef62 = t549;
    *(uint8_t*)0x7fff001fef61 = t550;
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
    *(uint8_t*)0x7fff001fef7f = t551;
    *(uint8_t*)0x7fff001fef7e = t552;
    *(uint8_t*)0x7fff001fef7d = t553;
    *(uint8_t*)0x7fff001fef7c = t554;
    *(uint8_t*)0x7fff001fef7b = t555;
    *(uint8_t*)0x7fff001fef7a = t556;
    *(uint8_t*)0x7fff001fef79 = t557;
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
    *(uint8_t*)0x7fff001fefbf = t558;
    *(uint8_t*)0x7fff001fefbe = t559;
    *(uint8_t*)0x7fff001fefbd = t560;
    *(uint8_t*)0x7fff001fefbc = t561;
    *(uint8_t*)0x7fff001fefbb = t562;
    *(uint8_t*)0x7fff001fefba = t563;
    *(uint8_t*)0x7fff001fefb9 = t564;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f2eea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ef4527: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ef4538: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18142b0c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t558;
    *(uint8_t*)0x7fff001fee36 = t559;
    *(uint8_t*)0x7fff001fee35 = t560;
    *(uint8_t*)0x7fff001fee34 = t561;
    *(uint8_t*)0x7fff001fee33 = t562;
    *(uint8_t*)0x7fff001fee32 = t563;
    *(uint8_t*)0x7fff001fee31 = t564;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18142b0f6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x77bd12c9ee5bc9df;

    // 0x18142b0fc: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2815;

    // 0x18142b110: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x77bd12c9ee5bc9e0;

    // 0x18142b157: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0xe1;
    *(uint8_t*)0x7fff001fed3e = 0xcd;
    *(uint8_t*)0x7fff001fed3d = 0x51;
    *(uint8_t*)0x7fff001fed3c = 0x7;
    *(uint8_t*)0x7fff001fed3b = 0xde;
    *(uint8_t*)0x7fff001fed3a = 0x92;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v2796;

    // 0x18142b189: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2845;

    // 0x18142b190: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2971;

    // 0x18142b1b0: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x6;
    *(uint8_t*)0x7fff001fec96 = 0xd4;
    *(uint8_t*)0x7fff001fec95 = 0xf7;
    *(uint8_t*)0x7fff001fec94 = 0x5e;
    *(uint8_t*)0x7fff001fec93 = 0xdb;
    *(uint8_t*)0x7fff001fec92 = 0xb2;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v3029;

    // 0x18142b1ec: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2912;

    // 0x18142b1fe: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd263acef6c5ea02f;

    // 0x18142b205: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3149;

    // 0x18142b220: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2933;

    // 0x18142b256: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xc1;
    *(uint8_t*)0x7fff001feca6 = 0x7e;
    *(uint8_t*)0x7fff001feca5 = 0x4b;
    *(uint8_t*)0x7fff001feca4 = 0x77;
    *(uint8_t*)0x7fff001feca3 = 0x79;
    *(uint8_t*)0x7fff001feca2 = 0x3a;
    *(uint8_t*)0x7fff001feca1 = 0xdf;
    *(uint64_t*)0x7fff001feca0 = v3237;

    // 0x18142b26e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3266;

    // 0x18142b294: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3299;

    // 0x18142b31d: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v3395;

    // 0x18142b34c: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3506;

    // 0x18142b35d: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3451;

    // 0x18142b371: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3557;

    // 0x18142b38e: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xac;
    *(uint8_t*)0x7fff001fec7e = 0x39;
    *(uint8_t*)0x7fff001fec7d = 0x20;
    *(uint8_t*)0x7fff001fec7c = 0xe3;
    *(uint8_t*)0x7fff001fec7b = 0x10;
    *(uint8_t*)0x7fff001fec7a = 0xe7;
    *(uint8_t*)0x7fff001fec79 = 0x19;
    *(uint64_t*)0x7fff001fec78 = v3583;

    // 0x18142b3dd: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3680;

    // 0x18142b3f1: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3702;

    // 0x18142b3fc: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v3724;

    // 0x18142b41e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xae;
    *(uint8_t*)0x7fff001fed26 = 0x4e;
    *(uint8_t*)0x7fff001fed25 = 0x82;
    *(uint8_t*)0x7fff001fed24 = 0xa8;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xcc;
    *(uint8_t*)0x7fff001fed21 = 0xea;
    *(uint64_t*)0x7fff001fed20 = v3773;

    // 0x18142b42a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t565;
    *(uint8_t*)0x7fff001fecd6 = t566;
    *(uint8_t*)0x7fff001fecd5 = t567;
    *(uint8_t*)0x7fff001fecd4 = t568;
    *(uint8_t*)0x7fff001fecd3 = t569;
    *(uint8_t*)0x7fff001fecd2 = t570;
    *(uint8_t*)0x7fff001fecd1 = t571;
    *(uint64_t*)0x7fff001fecd0 = v3786;

    // 0x18142b436: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t572;
    *(uint8_t*)0x7fff001fed6e = t573;
    *(uint8_t*)0x7fff001fed6d = t574;
    *(uint8_t*)0x7fff001fed6c = t575;
    *(uint8_t*)0x7fff001fed6b = t576;
    *(uint8_t*)0x7fff001fed6a = t577;
    *(uint8_t*)0x7fff001fed69 = t578;
    *(uint64_t*)0x7fff001fed68 = v3799;

    // 0x18142b442: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t579;
    *(uint8_t*)0x7fff001fed66 = t580;
    *(uint8_t*)0x7fff001fed65 = t581;
    *(uint8_t*)0x7fff001fed64 = t582;
    *(uint8_t*)0x7fff001fed63 = t583;
    *(uint8_t*)0x7fff001fed62 = t584;
    *(uint8_t*)0x7fff001fed61 = t585;
    *(uint64_t*)0x7fff001fed60 = v3812;

    // 0x18142b451: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t586;
    *(uint8_t*)0x7fff001fecde = t587;
    *(uint8_t*)0x7fff001fecdd = t588;
    *(uint8_t*)0x7fff001fecdc = t589;
    *(uint8_t*)0x7fff001fecdb = t590;
    *(uint8_t*)0x7fff001fecda = t591;
    *(uint8_t*)0x7fff001fecd9 = t592;
    *(uint64_t*)0x7fff001fecd8 = v3825;

    // 0x18142b460: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t593;
    *(uint8_t*)0x7fff001fecce = t594;
    *(uint8_t*)0x7fff001feccd = t595;
    *(uint8_t*)0x7fff001feccc = t596;
    *(uint8_t*)0x7fff001feccb = t597;
    *(uint8_t*)0x7fff001fecca = t598;
    *(uint8_t*)0x7fff001fecc9 = t599;
    *(uint64_t*)0x7fff001fecc8 = v3838;

    // 0x18142b46f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t600;
    *(uint8_t*)0x7fff001fed5e = t601;
    *(uint8_t*)0x7fff001fed5d = t602;
    *(uint8_t*)0x7fff001fed5c = t603;
    *(uint8_t*)0x7fff001fed5b = t604;
    *(uint8_t*)0x7fff001fed5a = t605;
    *(uint8_t*)0x7fff001fed59 = t606;
    *(uint64_t*)0x7fff001fed58 = v3851;

    // 0x18142b47e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t607;
    *(uint8_t*)0x7fff001fed46 = t608;
    *(uint8_t*)0x7fff001fed45 = t609;
    *(uint8_t*)0x7fff001fed44 = t610;
    *(uint8_t*)0x7fff001fed43 = t611;
    *(uint8_t*)0x7fff001fed42 = t612;
    *(uint8_t*)0x7fff001fed41 = t613;
    *(uint64_t*)0x7fff001fed40 = v3864;

    // 0x18142b48d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t614;
    *(uint8_t*)0x7fff001fedbe = t615;
    *(uint8_t*)0x7fff001fedbd = t616;
    *(uint8_t*)0x7fff001fedbc = t617;
    *(uint8_t*)0x7fff001fedbb = t618;
    *(uint8_t*)0x7fff001fedba = t619;
    *(uint8_t*)0x7fff001fedb9 = t620;
    *(uint64_t*)0x7fff001fedb8 = v3877;

    // 0x18142b49e: mov edx, eax
    *(bytes<0>*)<sym> = t621;

    // 0x18142b4a0: and edx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x18142b4a2: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t623;
    *(uint8_t*)0x7fff001fee22 = t624;
    *(uint8_t*)0x7fff001fee21 = t625;
    *(uint32_t*)0x7fff001fee20 = v3901;

    // 0x18142b4a5: lea edx, [rax + 4]
    *(bytes<0>*)<sym> = t626;

    // 0x18142b4a8: and edx, esi
    *(bytes<0>*)<sym> = t627;

    // 0x18142b4b4: mov eax, edi
    *(bytes<0>*)<sym> = t628;

    // 0x18142b4b9: and eax, esi
    *(bytes<0>*)<sym> = t629;

    // 0x18142b4bb: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t630;
    *(uint8_t*)0x7fff001fee1a = t631;
    *(uint8_t*)0x7fff001fee19 = t632;
    *(uint32_t*)0x7fff001fee18 = v3943;

    // 0x18142b4c0: cmp edx, 4
    *(bytes<0>*)<sym> = t633;

    // 0x18142b4c7: add edi, esi
    *(bytes<0>*)<sym> = t634;

    // 0x18142b4dc: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = v1039;
    *(uint8_t*)0x7fff001fedfe = v1037;
    *(uint8_t*)0x7fff001fedfd = v1035;
    *(uint8_t*)0x7fff001fedfc = v1033;
    *(uint8_t*)0x7fff001fedfb = v1031;
    *(uint8_t*)0x7fff001fedfa = v1029;
    *(uint8_t*)0x7fff001fedf9 = v1027;
    *(uint64_t*)0x7fff001fedf8 = v3929;

    // 0x18142b4e6: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t635;

    // 0x18142b4ef: and edx, esi
    *(bytes<0>*)<sym> = t636;

    // 0x18142b4f4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t637;
    *(uint8_t*)0x7fff001fee2e = t638;
    *(uint8_t*)0x7fff001fee2d = t639;
    *(uint8_t*)0x7fff001fee2c = t640;
    *(uint8_t*)0x7fff001fee2b = t641;
    *(uint8_t*)0x7fff001fee2a = t642;
    *(uint8_t*)0x7fff001fee29 = t643;
    *(uint64_t*)0x7fff001fee28 = v4017;

    // 0x18142b4f8: add edx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x18142b529: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4117;

    // 0x18142b52d: sub esi, eax
    *(bytes<0>*)<sym> = t645;

    // 0x18142b52f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t646;
    *(uint8_t*)0x7fff001fedd6 = t647;
    *(uint8_t*)0x7fff001fedd5 = t648;
    *(uint8_t*)0x7fff001fedd4 = t649;
    *(uint8_t*)0x7fff001fedd3 = t650;
    *(uint8_t*)0x7fff001fedd2 = t651;
    *(uint8_t*)0x7fff001fedd1 = t652;
    *(uint64_t*)0x7fff001fedd0 = v4136;

    // 0x18142b544: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x18142b54b: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18142b554: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142b563: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18142b56e: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142b585: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x18142b58b: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x18142b598: mov eax, r13d
    *(bytes<0>*)<sym> = t653;

    // 0x18142b59e: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t654;
    *(uint8_t*)0x7fff001fede6 = t655;
    *(uint8_t*)0x7fff001fede5 = t656;
    *(uint8_t*)0x7fff001fede4 = t657;
    *(uint8_t*)0x7fff001fede3 = t658;
    *(uint8_t*)0x7fff001fede2 = t659;
    *(uint8_t*)0x7fff001fede1 = t660;
    *(uint64_t*)0x7fff001fede0 = v3984;

    // 0x18142b5a5: sub r14d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x18142b5ab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4095;

    // 0x18142b5ba: and r15d, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x18142b5c0: cmp dword ptr [rbp - 0x10], r15d
    *(bytes<0>*)<sym> = t663;

    // 0x18142b5ca: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t664;
    *(uint8_t*)0x7fff001fedde = t665;
    *(uint8_t*)0x7fff001feddd = t666;
    *(uint8_t*)0x7fff001feddc = t667;
    *(uint8_t*)0x7fff001feddb = t658;
    *(uint8_t*)0x7fff001fedda = t659;
    *(uint8_t*)0x7fff001fedd9 = t660;
    *(uint64_t*)0x7fff001fedd8 = v4380;

    // 0x18142b5ce: lea edx, [rax + r13]
    *(bytes<0>*)<sym> = t668;

    // 0x18142b5d5: and r11d, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x18142b5da: cmp dword ptr [rbp - 0x18], r11d
    *(bytes<0>*)<sym> = t670;

    // 0x18142b5e1: mov eax, r13d
    *(bytes<0>*)<sym> = t671;

    // 0x18142b5e9: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t672;

    // 0x18142b5f2: and r11d, r13d
    *(bytes<0>*)<sym> = t673;

    // 0x18142b5f5: or r11d, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x18142b5f8: add r11d, r12d
    *(bytes<0>*)<sym> = t675;

    // 0x18142b5fb: add r14d, 0xc
    *(bytes<0>*)<sym> = t676;

    // 0x18142b604: and r14d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x18142b609: cmp r14d, 0xc
    *(bytes<0>*)<sym> = t678;

    // 0x18142b610: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t679;

    // 0x18142b616: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t680;

    // 0x18142b620: and r12d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x18142b623: add r12d, r11d
    *(bytes<0>*)<sym> = t682;

    // 0x18142b626: shr r12d, 0x11
    *(bytes<0>*)<sym> = t683;

    // 0x18142b62a: and r12d, 1
    *(bytes<0>*)<sym> = t684;

    // 0x18142b632: mov eax, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x18142b634: neg eax
    *(bytes<0>*)<sym> = t686;

    // 0x18142b638: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t687;

    // 0x18142b640: add esi, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x18142b645: neg r13d
    *(bytes<0>*)<sym> = t689;

    // 0x18142b64d: test r13d, 0x7fffff
    *(bytes<0>*)<sym> = t690;

    // 0x18142b65b: and r14d, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x18142b65e: or r14d, eax
    *(bytes<0>*)<sym> = t692;

    // 0x18142b663: sub ecx, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x18142b66a: and ecx, edi
    *(bytes<0>*)<sym> = t694;

    // 0x18142b66c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t695;
    *(uint8_t*)0x7fff001fecb6 = t696;
    *(uint8_t*)0x7fff001fecb5 = t697;
    *(uint8_t*)0x7fff001fecb4 = t698;
    *(uint8_t*)0x7fff001fecb3 = t699;
    *(uint8_t*)0x7fff001fecb2 = t700;
    *(uint8_t*)0x7fff001fecb1 = t701;
    *(uint64_t*)0x7fff001fecb0 = v4674;

    // 0x18142b675: cmp dword ptr [rbp - 0x48], ecx
    *(bytes<0>*)<sym> = t702;

    // 0x18142b67b: mov ecx, eax
    *(bytes<0>*)<sym> = t703;

    // 0x18142b67d: sub ecx, esi
    *(bytes<0>*)<sym> = t704;

    // 0x18142b682: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t705;
    *(uint8_t*)0x7fff001fecbe = t706;
    *(uint8_t*)0x7fff001fecbd = t707;
    *(uint8_t*)0x7fff001fecbc = t708;
    *(uint8_t*)0x7fff001fecbb = t709;
    *(uint8_t*)0x7fff001fecba = t710;
    *(uint8_t*)0x7fff001fecb9 = t711;
    *(uint64_t*)0x7fff001fecb8 = v4721;

    // 0x18142b68c: and esi, edi
    *(bytes<0>*)<sym> = t712;

    // 0x18142b690: cmp dword ptr [rbp - 0x20], esi
    *(bytes<0>*)<sym> = t713;

    // 0x18142b696: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = t712;

    // 0x18142b6a4: and ecx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x18142b6a6: or ecx, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x18142b6ab: add r14d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t716;

    // 0x18142b6af: sub ecx, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x18142b6b2: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t718;
    *(uint8_t*)0x7fff001fecc6 = t719;
    *(uint8_t*)0x7fff001fecc5 = t720;
    *(uint8_t*)0x7fff001fecc4 = t721;
    *(uint8_t*)0x7fff001fecc3 = t722;
    *(uint8_t*)0x7fff001fecc2 = t723;
    *(uint8_t*)0x7fff001fecc1 = t724;
    *(uint64_t*)0x7fff001fecc0 = v4812;

    // 0x18142b6bb: shr eax, 0x11
    *(bytes<0>*)<sym> = t725;

    // 0x18142b6be: and eax, 1
    *(bytes<0>*)<sym> = t726;

    // 0x18142b6c7: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = t727;
    *(uint8_t*)0x7fff001fed4e = t728;
    *(uint8_t*)0x7fff001fed4d = t729;
    *(uint8_t*)0x7fff001fed4c = t730;
    *(uint32_t*)0x7fff001fed4c = v4841;

    // 0x18142b7e1: movzx r12d, cl
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x18142b7e5: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t733;
    *(uint8_t*)0x7fff001fee0e = t734;
    *(uint8_t*)0x7fff001fee0d = t735;
    *(uint8_t*)0x7fff001fee0c = t736;
    *(uint8_t*)0x7fff001fee0b = t737;
    *(uint8_t*)0x7fff001fee0a = t738;
    *(uint8_t*)0x7fff001fee09 = t739;
    *(uint64_t*)0x7fff001fee08 = v5204;

    // 0x18142b882: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4891d7700ac27b18;

    // 0x18142b8c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x86eb2874029eb527;

    // 0x18142b8d9: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5244;

    // 0x18142b90e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xecda1da89d373d;

    // 0x18142b928: lea ecx, [r14 + 0xa]
    *(bytes<0>*)<sym> = t740;

    // 0x18142b931: and ecx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x18142b936: cmp ecx, 0xa
    *(bytes<0>*)<sym> = t742;

    // 0x18142b941: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t743;

    // 0x18142b951: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t744;

    // 0x18142b95c: and edi, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x18142b967: add edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t746;

    // 0x18142b97e: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5704;

    // 0x18142ba05: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xd5;
    *(uint8_t*)0x7fff001fecf6 = 0xfd;
    *(uint8_t*)0x7fff001fecf5 = 0x40;
    *(uint8_t*)0x7fff001fecf4 = 0xdc;
    *(uint8_t*)0x7fff001fecf3 = 0x73;
    *(uint8_t*)0x7fff001fecf2 = 0xa5;
    *(uint8_t*)0x7fff001fecf1 = 0x8c;
    *(uint64_t*)0x7fff001fecf0 = v5881;

    // 0x18142ba12: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5899;

    // 0x18142ba57: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xd4;
    *(uint8_t*)0x7fff001fecfe = 0x1a;
    *(uint8_t*)0x7fff001fecfd = 0x4d;
    *(uint8_t*)0x7fff001fecfc = 0x1e;
    *(uint8_t*)0x7fff001fecfb = 0xb9;
    *(uint8_t*)0x7fff001fecfa = 0xe4;
    *(uint8_t*)0x7fff001fecf9 = 0x81;
    *(uint64_t*)0x7fff001fecf8 = v5981;

    // 0x18142ba64: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5999;

    // 0x18142baa6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5a14749a516d35a5;

    // 0x18142baad: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6089;

    // 0x18142bab9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6104;

    // 0x18142baf8: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint64_t*)0x7fff001fed00 = v6175;

    // 0x18142bbc5: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6204;

    // 0x18142bbf8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142bc06: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t747;

    // 0x18142bc12: and ecx, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x18142bc18: cmp dword ptr [rbp - 0x10], ecx
    *(bytes<0>*)<sym> = t749;

    // 0x18142bc23: add eax, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x18142bc26: and eax, r15d
    *(bytes<0>*)<sym> = t751;

    // 0x18142bc29: cmp eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t752;

    // 0x18142bc30: adc esi, 0
    *(bytes<0>*)<sym> = t753;

    // 0x18142bc3b: and edx, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x18142bc41: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142bc4b: add ecx, r9d
    *(bytes<0>*)<sym> = t754;

    // 0x18142bc58: and ecx, r15d
    *(bytes<0>*)<sym> = t755;

    // 0x18142bc5b: add edi, 0xc
    *(bytes<0>*)<sym> = t756;

    // 0x18142bc5e: and edi, r15d
    *(bytes<0>*)<sym> = t757;

    // 0x18142bc61: cmp edi, edx
    *(bytes<0>*)<sym> = t758;

    // 0x18142bc66: adc edi, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x18142bc69: and edi, r15d
    *(bytes<0>*)<sym> = t760;

    // 0x18142bc71: cmp eax, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x18142bc83: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142bc90: or eax, edi
    *(bytes<0>*)<sym> = t762;

    // 0x18142bc98: cmp r15d, ecx
    *(bytes<0>*)<sym> = t763;

    // 0x18142bca0: adc ecx, eax
    *(bytes<0>*)<sym> = t764;

    // 0x18142bca2: shr ecx, 0x11
    *(bytes<0>*)<sym> = t765;

    // 0x18142bca5: and ecx, 1
    *(bytes<0>*)<sym> = t766;

    // 0x18142bcbe: add edi, eax
    *(bytes<0>*)<sym> = t767;

    // 0x18142bdc9: movzx r10d, cl
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x18142bdf7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t770;
    *(uint8_t*)0x7fff001fedd6 = t771;
    *(uint8_t*)0x7fff001fedd5 = t772;
    *(uint8_t*)0x7fff001fedd4 = t773;
    *(uint8_t*)0x7fff001fedd3 = t774;
    *(uint8_t*)0x7fff001fedd2 = t775;
    *(uint8_t*)0x7fff001fedd1 = t776;
    *(uint64_t*)0x7fff001fedd0 = v7184;

    // 0x18142bdff: add eax, 0xc
    *(bytes<0>*)<sym> = t777;

    // 0x18142be07: and eax, edi
    *(bytes<0>*)<sym> = t778;

    // 0x18142be09: cmp eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t779;

    // 0x18142be10: adc edx, 0
    *(bytes<0>*)<sym> = t780;

    // 0x18142be1c: and ecx, edi
    *(bytes<0>*)<sym> = t781;

    // 0x18142be1e: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t782;

    // 0x18142be25: adc eax, 0
    *(bytes<0>*)<sym> = t783;

    // 0x18142be3c: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t784;
    *(uint8_t*)0x7fff001fede6 = t785;
    *(uint8_t*)0x7fff001fede5 = t786;
    *(uint8_t*)0x7fff001fede4 = t787;
    *(uint8_t*)0x7fff001fede3 = t788;
    *(uint8_t*)0x7fff001fede2 = t789;
    *(uint8_t*)0x7fff001fede1 = t790;
    *(uint64_t*)0x7fff001fede0 = v7298;

    // 0x18142be8c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7384;

    // 0x18142bed9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xa7;
    *(uint8_t*)0x7fff001fed86 = 0x55;
    *(uint8_t*)0x7fff001fed85 = 0x8e;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0x11;
    *(uint8_t*)0x7fff001fed82 = 0x6;
    *(uint8_t*)0x7fff001fed81 = 0xd2;
    *(uint64_t*)0x7fff001fed80 = v7479;

    // 0x18142bef9: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7461;

    // 0x18142bf01: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7538;

    // 0x18142bf18: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7571;

    // 0x18142bfbf: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7759;

    // 0x18142c0fa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9302af59b4b3625e;

    // 0x18142c11d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8178;

    // 0x18142c16f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xe0;
    *(uint8_t*)0x7fff001feda6 = 0x57;
    *(uint8_t*)0x7fff001feda5 = 0x6d;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0x85;
    *(uint8_t*)0x7fff001feda2 = 0x5b;
    *(uint8_t*)0x7fff001feda1 = 0x45;
    *(uint64_t*)0x7fff001feda0 = v8283;

    // 0x18142c188: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8321;

    // 0x18142c18f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x68;
    *(uint8_t*)0x7fff001fed9e = 0xc7;
    *(uint8_t*)0x7fff001fed9d = 0x53;
    *(uint8_t*)0x7fff001fed9c = 0x1f;
    *(uint8_t*)0x7fff001fed9b = 0x6d;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0xb0;
    *(uint64_t*)0x7fff001fed98 = v8340;

    // 0x18142c1a3: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8107;

    // 0x18142c280: movzx esi, sil
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x18142c284: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t793;
    *(uint8_t*)0x7fff001fee26 = t794;
    *(uint8_t*)0x7fff001fee25 = t795;
    *(uint8_t*)0x7fff001fee24 = t796;
    *(uint8_t*)0x7fff001fee23 = t797;
    *(uint8_t*)0x7fff001fee22 = t798;
    *(uint8_t*)0x7fff001fee21 = t799;
    *(uint64_t*)0x7fff001fee20 = v8634;

    // 0x18142c28c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8647;

    // 0x18142c2ca: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fed0f = t800;
    *(uint8_t*)0x7fff001fed0e = t801;
    *(uint8_t*)0x7fff001fed0d = t802;
    *(uint8_t*)0x7fff001fed0c = t803;
    *(uint8_t*)0x7fff001fed0b = t804;
    *(uint8_t*)0x7fff001fed0a = t805;
    *(uint8_t*)0x7fff001fed09 = t806;
    *(uint64_t*)0x7fff001fed08 = v8711;

    // 0x18142c2e5: cmp r9, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x18142c2f1: movzx ecx, dl
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x18142c2f4: and esi, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x18142c361: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x84;
    *(uint8_t*)0x7fff001fed76 = 0x72;
    *(uint8_t*)0x7fff001fed75 = 0x29;
    *(uint8_t*)0x7fff001fed74 = 0xc9;
    *(uint8_t*)0x7fff001fed73 = 0x9b;
    *(uint8_t*)0x7fff001fed72 = 0x1c;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v8892;

    // 0x18142c39f: and r13d, r12d
    *(bytes<0>*)<sym> = t811;

    // 0x18142c3a2: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t812;
    *(uint8_t*)0x7fff001fee0e = t813;
    *(uint8_t*)0x7fff001fee0d = t814;
    *(uint8_t*)0x7fff001fee0c = t815;
    *(uint8_t*)0x7fff001fee0b = t816;
    *(uint8_t*)0x7fff001fee0a = t817;
    *(uint8_t*)0x7fff001fee09 = t818;
    *(uint64_t*)0x7fff001fee08 = v8989;

    // 0x18142c3cb: and r12d, r8d
    *(bytes<0>*)<sym> = t819;

    // 0x18142c3d5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9049;

    // 0x18142c41c: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = t820;
    *(uint8_t*)0x7fff001fedce = t821;
    *(uint8_t*)0x7fff001fedcd = t822;
    *(uint8_t*)0x7fff001fedcc = t823;
    *(uint8_t*)0x7fff001fedcb = t824;
    *(uint8_t*)0x7fff001fedca = t825;
    *(uint8_t*)0x7fff001fedc9 = t826;
    *(uint64_t*)0x7fff001fedc8 = v9057;

    // 0x18142c423: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t827;
    *(uint8_t*)0x7fff001fee2e = t828;
    *(uint8_t*)0x7fff001fee2d = t829;
    *(uint8_t*)0x7fff001fee2c = t830;
    *(uint8_t*)0x7fff001fee2b = t831;
    *(uint8_t*)0x7fff001fee2a = t832;
    *(uint8_t*)0x7fff001fee29 = t833;
    *(uint64_t*)0x7fff001fee28 = v9204;

    // 0x18142c4a2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t834;
    *(uint8_t*)0x7fff001fed96 = t835;
    *(uint8_t*)0x7fff001fed95 = t836;
    *(uint8_t*)0x7fff001fed94 = t837;
    *(uint8_t*)0x7fff001fed93 = t838;
    *(uint8_t*)0x7fff001fed92 = t839;
    *(uint8_t*)0x7fff001fed91 = t840;
    *(uint64_t*)0x7fff001fed90 = v9352;

    // 0x18142c4b6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t841;
    *(uint8_t*)0x7fff001fed7e = t842;
    *(uint8_t*)0x7fff001fed7d = t843;
    *(uint8_t*)0x7fff001fed7c = t844;
    *(uint8_t*)0x7fff001fed7b = t845;
    *(uint8_t*)0x7fff001fed7a = t846;
    *(uint8_t*)0x7fff001fed79 = t847;
    *(uint64_t*)0x7fff001fed78 = v9372;

    // 0x18142c4cf: mov eax, ecx
    *(bytes<0>*)<sym> = t848;

    // 0x18142c4d1: and eax, esi
    *(bytes<0>*)<sym> = t849;

    // 0x18142c4d3: add eax, eax
    *(bytes<0>*)<sym> = t850;

    // 0x18142c4d5: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t851;

    // 0x18142c4df: sub r15d, eax
    *(bytes<0>*)<sym> = t852;

    // 0x18142c4f0: and r11d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x18142c512: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t854;
    *(uint8_t*)0x7fff001fedde = t855;
    *(uint8_t*)0x7fff001feddd = t856;
    *(uint8_t*)0x7fff001feddc = t857;
    *(uint8_t*)0x7fff001feddb = t858;
    *(uint8_t*)0x7fff001fedda = t859;
    *(uint8_t*)0x7fff001fedd9 = t860;
    *(uint64_t*)0x7fff001fedd8 = v9488;

    // 0x18142c531: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t861;
    *(uint8_t*)0x7fff001fed6e = t862;
    *(uint8_t*)0x7fff001fed6d = t863;
    *(uint8_t*)0x7fff001fed6c = t864;
    *(uint8_t*)0x7fff001fed6b = t865;
    *(uint8_t*)0x7fff001fed6a = t866;
    *(uint8_t*)0x7fff001fed69 = t867;
    *(uint64_t*)0x7fff001fed68 = v9537;

    // 0x18142c546: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t868;
    *(uint8_t*)0x7fff001fed66 = t869;
    *(uint8_t*)0x7fff001fed65 = t870;
    *(uint8_t*)0x7fff001fed64 = t871;
    *(uint8_t*)0x7fff001fed63 = t872;
    *(uint8_t*)0x7fff001fed62 = t873;
    *(uint8_t*)0x7fff001fed61 = t874;
    *(uint64_t*)0x7fff001fed60 = v9558;

    // 0x18142c550: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t875;
    *(uint8_t*)0x7fff001fed8e = t876;
    *(uint8_t*)0x7fff001fed8d = t877;
    *(uint8_t*)0x7fff001fed8c = t878;
    *(uint8_t*)0x7fff001fed8b = t797;
    *(uint8_t*)0x7fff001fed8a = t798;
    *(uint8_t*)0x7fff001fed89 = t799;
    *(uint64_t*)0x7fff001fed88 = v9577;

    // 0x18142c55a: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t879;
    *(uint8_t*)0x7fff001fee16 = t880;
    *(uint8_t*)0x7fff001fee15 = t881;
    *(uint8_t*)0x7fff001fee14 = t882;
    *(uint8_t*)0x7fff001fee13 = t883;
    *(uint8_t*)0x7fff001fee12 = t884;
    *(uint8_t*)0x7fff001fee11 = t885;
    *(uint64_t*)0x7fff001fee10 = v9595;

    // 0x18142c565: mov ecx, eax
    *(bytes<0>*)<sym> = t886;

    // 0x18142c56d: and ecx, r8d
    *(bytes<0>*)<sym> = t887;

    // 0x18142c570: and edx, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x18142c573: and r15d, r8d
    *(bytes<0>*)<sym> = t889;

    // 0x18142c581: lea edi, [rbx + rax]
    *(bytes<0>*)<sym> = t890;

    // 0x18142c584: and eax, r8d
    *(bytes<0>*)<sym> = t891;

    // 0x18142c590: cmp ecx, edx
    *(bytes<0>*)<sym> = t892;

    // 0x18142c599: cmp r15d, edx
    *(bytes<0>*)<sym> = t893;

    // 0x18142c5a0: add edi, r14d
    *(bytes<0>*)<sym> = t894;

    // 0x18142c5a6: and r8d, r10d
    *(bytes<0>*)<sym> = t895;

    // 0x18142c5a9: sub edi, r11d
    *(bytes<0>*)<sym> = t896;

    // 0x18142c5ac: sub edi, r9d
    *(bytes<0>*)<sym> = t897;

    // 0x18142c5af: and r10d, edi
    *(bytes<0>*)<sym> = t898;

    // 0x18142c5cb: and edx, esi
    *(bytes<0>*)<sym> = t899;

    // 0x18142c5da: cmp eax, r8d
    *(bytes<0>*)<sym> = t900;

    // 0x18142c5e0: add ebx, r14d
    *(bytes<0>*)<sym> = t901;

    // 0x18142c5e5: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t902;

    // 0x18142c5ee: and eax, r14d
    *(bytes<0>*)<sym> = t903;

    // 0x18142c5f1: or eax, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x18142c5f5: cmp r10d, r8d
    *(bytes<0>*)<sym> = t905;

    // 0x18142c5fb: add r11d, r9d
    *(bytes<0>*)<sym> = t906;

    // 0x18142c5fe: neg r11d
    *(bytes<0>*)<sym> = t907;

    // 0x18142c603: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t908;

    // 0x18142c60d: and ebx, r9d
    *(bytes<0>*)<sym> = t909;

    // 0x18142c610: or ebx, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x18142c612: add ebx, edx
    *(bytes<0>*)<sym> = t911;

    // 0x18142c614: add edi, esi
    *(bytes<0>*)<sym> = t912;

    // 0x18142c616: add edi, eax
    *(bytes<0>*)<sym> = t913;

    // 0x18142c618: sub edi, ebx
    *(bytes<0>*)<sym> = t914;

    // 0x18142c62e: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t915;
    *(uint8_t*)0x7fff001fedd6 = t916;
    *(uint8_t*)0x7fff001fedd5 = t917;
    *(uint8_t*)0x7fff001fedd4 = t918;
    *(uint8_t*)0x7fff001fedd3 = t919;
    *(uint8_t*)0x7fff001fedd2 = t920;
    *(uint8_t*)0x7fff001fedd1 = t921;
    *(uint64_t*)0x7fff001fedd0 = v9991;

    // 0x18142c6fa: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t922;
    *(uint8_t*)0x7fff001fee16 = t923;
    *(uint8_t*)0x7fff001fee15 = t924;
    *(uint8_t*)0x7fff001fee14 = t925;
    *(uint8_t*)0x7fff001fee13 = t926;
    *(uint8_t*)0x7fff001fee12 = t927;
    *(uint8_t*)0x7fff001fee11 = t928;
    *(uint64_t*)0x7fff001fee10 = v10256;

    // 0x18142c761: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t929;
    *(uint8_t*)0x7fff001fed5e = t930;
    *(uint8_t*)0x7fff001fed5d = t931;
    *(uint8_t*)0x7fff001fed5c = t932;
    *(uint8_t*)0x7fff001fed5b = t933;
    *(uint8_t*)0x7fff001fed5a = t934;
    *(uint8_t*)0x7fff001fed59 = t935;
    *(uint64_t*)0x7fff001fed58 = v10375;

    // 0x18142c7aa: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10449;

    // 0x18142c932: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t936;
    *(uint8_t*)0x7fff001fee46 = t937;
    *(uint8_t*)0x7fff001fee45 = t938;
    *(uint8_t*)0x7fff001fee44 = t939;
    *(uint8_t*)0x7fff001fee43 = t940;
    *(uint8_t*)0x7fff001fee42 = t941;
    *(uint8_t*)0x7fff001fee41 = t942;
    *(uint64_t*)0x7fff001fee40 = v10938;

    // 0x18142c93c: mov qword ptr [r9 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t943;
    *(uint8_t*)0x7fff001fee7e = t944;
    *(uint8_t*)0x7fff001fee7d = t945;
    *(uint8_t*)0x7fff001fee7c = t946;
    *(uint8_t*)0x7fff001fee7b = t947;
    *(uint8_t*)0x7fff001fee7a = t948;
    *(uint8_t*)0x7fff001fee79 = t949;
    *(uint64_t*)0x7fff001fee78 = v10951;

    // 0x18142c940: mov qword ptr [r9 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t950;
    *(uint8_t*)0x7fff001feebe = t951;
    *(uint8_t*)0x7fff001feebd = t952;
    *(uint8_t*)0x7fff001feebc = t953;
    *(uint8_t*)0x7fff001feebb = t954;
    *(uint8_t*)0x7fff001feeba = t955;
    *(uint8_t*)0x7fff001feeb9 = t956;
    *(uint64_t*)0x7fff001feeb8 = v10101;

    // 0x18142c948: mov qword ptr [r9 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t957;
    *(uint8_t*)0x7fff001feec6 = t958;
    *(uint8_t*)0x7fff001feec5 = t959;
    *(uint8_t*)0x7fff001feec4 = t960;
    *(uint8_t*)0x7fff001feec3 = t961;
    *(uint8_t*)0x7fff001feec2 = t962;
    *(uint8_t*)0x7fff001feec1 = t963;
    *(uint64_t*)0x7fff001feec0 = v10975;

    // 0x18142c94f: mov qword ptr [r9 + 0xb8], r14
    *(uint8_t*)0x7fff001feeff = t964;
    *(uint8_t*)0x7fff001feefe = t965;
    *(uint8_t*)0x7fff001feefd = t966;
    *(uint8_t*)0x7fff001feefc = t967;
    *(uint8_t*)0x7fff001feefb = t968;
    *(uint8_t*)0x7fff001feefa = t969;
    *(uint8_t*)0x7fff001feef9 = t970;
    *(uint64_t*)0x7fff001feef8 = v10327;

    // 0x18142c95d: mov qword ptr [r9 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t971;
    *(uint8_t*)0x7fff001fef0e = t972;
    *(uint8_t*)0x7fff001fef0d = t973;
    *(uint8_t*)0x7fff001fef0c = t974;
    *(uint8_t*)0x7fff001fef0b = t975;
    *(uint8_t*)0x7fff001fef0a = t976;
    *(uint8_t*)0x7fff001fef09 = t977;
    *(uint64_t*)0x7fff001fef08 = v10999;

    // 0x18142c964: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t978;
    *(uint8_t*)0x7fff001fef36 = t979;
    *(uint8_t*)0x7fff001fef35 = t980;
    *(uint8_t*)0x7fff001fef34 = t981;
    *(uint8_t*)0x7fff001fef33 = t982;
    *(uint8_t*)0x7fff001fef32 = t983;
    *(uint8_t*)0x7fff001fef31 = t984;
    *(uint64_t*)0x7fff001fef30 = v10900;

    // 0x18142c988: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t985;
    *(uint8_t*)0x7fff001fef66 = t986;
    *(uint8_t*)0x7fff001fef65 = t987;
    *(uint8_t*)0x7fff001fef64 = t988;
    *(uint8_t*)0x7fff001fef63 = t989;
    *(uint8_t*)0x7fff001fef62 = t990;
    *(uint8_t*)0x7fff001fef61 = t991;
    *(uint64_t*)0x7fff001fef60 = v11056;

    // 0x18142ca8c: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t992;
    *(uint8_t*)0x7fff001fefb6 = t993;
    *(uint8_t*)0x7fff001fefb5 = t994;
    *(uint8_t*)0x7fff001fefb4 = t995;
    *(uint8_t*)0x7fff001fefb3 = t996;
    *(uint8_t*)0x7fff001fefb2 = t997;
    *(uint8_t*)0x7fff001fefb1 = t998;
    *(uint64_t*)0x7fff001fefb0 = v11364;

    // 0x18142ca9d: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11383;

    // 0x18142cb28: mov qword ptr [r9 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11526;

    // 0x1803ee954: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ee959;

    // 0x1803ee961: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ee966;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t999;
    *(uint8_t*)0x7fff001feff6 = t1000;
    *(uint8_t*)0x7fff001feff5 = t1001;
    *(uint8_t*)0x7fff001feff4 = t1002;
    *(uint8_t*)0x7fff001feff3 = t1003;
    *(uint8_t*)0x7fff001feff2 = t1004;
    *(uint8_t*)0x7fff001feff1 = t1005;
    *(uint64_t*)0x7fff001feff0 = v11745;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t1006;
    *(uint8_t*)0x7fff001fefee = t1007;
    *(uint8_t*)0x7fff001fefed = t1008;
    *(uint8_t*)0x7fff001fefec = t1009;
    *(uint8_t*)0x7fff001fefeb = t1010;
    *(uint8_t*)0x7fff001fefea = t1011;
    *(uint8_t*)0x7fff001fefe9 = t1012;
    *(uint64_t*)0x7fff001fefe8 = v11749;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1013;
    *(uint8_t*)0x7fff001fefe6 = t1014;
    *(uint8_t*)0x7fff001fefe5 = t1015;
    *(uint8_t*)0x7fff001fefe4 = t1016;
    *(uint8_t*)0x7fff001fefe3 = t1017;
    *(uint8_t*)0x7fff001fefe2 = t1018;
    *(uint8_t*)0x7fff001fefe1 = t1019;
    *(uint64_t*)0x7fff001fefe0 = v11765;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t1020;
    *(uint8_t*)0x7fff001fefde = t1021;
    *(uint8_t*)0x7fff001fefdd = t1022;
    *(uint8_t*)0x7fff001fefdc = t1023;
    *(uint8_t*)0x7fff001fefdb = t1024;
    *(uint8_t*)0x7fff001fefda = t1025;
    *(uint8_t*)0x7fff001fefd9 = t1026;
    *(uint64_t*)0x7fff001fefd8 = v11723;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1027;
    *(uint8_t*)0x7fff001fefd6 = t1028;
    *(uint8_t*)0x7fff001fefd5 = t1029;
    *(uint8_t*)0x7fff001fefd4 = t1030;
    *(uint8_t*)0x7fff001fefd3 = t1031;
    *(uint8_t*)0x7fff001fefd2 = t1032;
    *(uint8_t*)0x7fff001fefd1 = t1033;
    *(uint64_t*)0x7fff001fefd0 = v11757;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xb302d9679ea95e46: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1034;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1034;

    // 0xb302d9679ea95e48: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1035;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1035;

    // 0xb302d9679ea95e4a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1036;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1036;

    // 0xb302d9679ea95e4c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1037;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1037;

    // 0xb302d9679ea95e4e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1038;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1038;

    // 0xb302d9679ea95e50: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1039;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1039;

    // 0xb302d9679ea95e52: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1040;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1040;

    // 0xb302d9679ea95e54: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1041;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1041;

    // 0xb302d9679ea95e56: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1042;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1042;

    // 0xb302d9679ea95e58: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1043;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1043;

    // 0xb302d9679ea95e5a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1044;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1044;

    // 0xb302d9679ea95e5c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1045;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1045;

    // 0xb302d9679ea95e5e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1046;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1046;

    // 0xb302d9679ea95e60: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1047;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1047;

    // 0xb302d9679ea95e62: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1048;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1048;

    // 0xb302d9679ea95e64: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1049;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1049;

    // 0xb302d9679ea95e66: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1050;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1050;

    // 0xb302d9679ea95e68: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1051;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1051;

    // 0xb302d9679ea95e6a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1052;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1052;

    // 0xb302d9679ea95e6c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1053;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1053;

    // 0xb302d9679ea95e6e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1054;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1054;

    // 0xb302d9679ea95e70: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1055;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1055;

    // 0xb302d9679ea95e72: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1056;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1056;

    // 0xb302d9679ea95e74: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1057;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1057;

    // 0xb302d9679ea95e76: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1058;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1058;

    // 0xb302d9679ea95e78: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1059;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1059;

    // 0xb302d9679ea95e7a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1060;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1060;

    // 0xb302d9679ea95e7c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1061;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1061;

    // 0xb302d9679ea95e7e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1062;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1062;

    // 0xb302d9679ea95e80: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1063;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1063;

    // 0xb302d9679ea95e82: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1064;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1064;

    // 0xb302d9679ea95e84: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1065;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1065;

    // 0xb302d9679ea95e86: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1066;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1066;

    // 0xb302d9679ea95e88: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1067;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1067;

    // 0xb302d9679ea95e8a: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1068;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1068;

    // 0xb302d9679ea95e8c: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1069;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1069;

    // 0xb302d9679ea95e8e: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1070;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1070;

    // 0xb302d9679ea95e90: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1071;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1071;

    // 0xb302d9679ea95e92: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1072;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1072;

    // 0xb302d9679ea95e94: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1073;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1073;

    // 0xb302d9679ea95e96: add byte ptr [rax], al
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1074;
    *(uint8_t*)0xa0a2168b2eb1afe0 = t1074;
```
