# Devirtualized pseudocode — chain bdll_180400264

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180400264` |
| seed | `0xa598547040f95101` |
| insns_emulated | `4000` |
| expected_insns | `678` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe8c054530461cd7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1712 |
| raw mem_writes | 6481 |
| stmts after lifting | 4147 |
| constant-only writes before fold | 2202 |
| constant-only writes after fold  | 2202 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 1659 |
| CSE duplicate RHS avoided | 122 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.78 |

## Final register state (meta.final_regs)

```
   rax = 0xfe8c054530460cb9
   rcx = 0x0
   rdx = 0x5dd7206d3ce202a
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe8c054530461cd9
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2849)
    t2 = (v3639 ^ v3637)
    t3 = (v3643 * v3637)
    t4 = (v3654 >> 0x3c)
    t5 = (v3663 >> 0x20)
    t6 = (v3665 >> (zext<64>(extract<7:0>(v3656)) & 0x3f))
    t7 = (v3672 ^ v3650)
    t8 = (v3688 ^ v3686)
    t9 = (v3690 * v3686)
   t10 = (v3701 >> 0x3c)
   t11 = (v3710 >> 0x20)
   t12 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t13 = (v3679 * v3637)
   t14 = (v3719 ^ v3697)
   t15 = (v3730 * v3686)
   t16 = (v3726 ^ v3737)
   t17 = (v3750 ^ v3748)
   t18 = (v3752 * v3748)
   t19 = (v3763 >> 0x3c)
   t20 = (v3772 >> 0x20)
   t21 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t22 = (v3788 ^ v3741)
   t23 = (v3781 ^ v3759)
   t24 = (v3797 * v3748)
   t25 = (v3804 ^ v3737)
   t26 = (v3815 ^ v3808)
   t27 = (v3817 | v3790)
   t28 = concat(0xc123da, ((v3875 == 1) ? 0x1 : 0x0))
   t29 = (v3881 ^ v3879)
   t30 = (v3894 * v3879)
   t31 = (v3905 >> 0x3c)
   t32 = (v3914 >> 0x20)
   t33 = (v3916 >> (zext<64>(extract<7:0>(v3907)) & 0x3f))
   t34 = (v3923 ^ v3901)
   t35 = (v3930 * v3879)
   t36 = (v3937 ^ v3737)
   t37 = concat(0x0, ((v3963 == 1) ? 0x1 : 0x0))
   t38 = (v3993 ^ v3991)
   t39 = (v3995 * v3991)
   t40 = (v4006 >> 0x3c)
   t41 = (v4015 >> 0x20)
   t42 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t43 = (v4024 ^ v4002)
   t44 = (v4031 * v3991)
   t45 = (v4038 ^ v3737)
   t46 = (v3833 + v4042)
   t47 = (v4081 + v4073)
   t48 = (v4831 - v4494)
   t49 = (v4846 + v4838)
   t50 = (v4896 - v4509)
   t51 = (v4920 - v4912)
   t52 = (v4938 - v4912)
   t53 = (v4945 - v4930)
   t54 = (v4961 + v4953)
   t55 = -(v4912)
   t56 = (v4912 + v4930)
   t57 = (v4979 - v4930)
   t58 = (v4987 - v4930)
   t59 = -(v5057)
   t60 = (v5131 - v4511)
   t61 = (v5155 - v5145)
   t62 = (v5145 + v5165)
   t63 = (v5191 & v5187)
   t64 = (v5193 + v5193)
   t65 = (v5189 + v5187)
   t66 = (v5208 - v5200)
   t67 = (v5210 & v5220)
   t68 = (v5212 & v5220)
   t69 = -(v5179)
   t70 = (v5250 >> 0x24)
   t71 = (v5248 >> 0x23)
   t72 = zext<?>(v5266)
   t73 = concat(0x0, (((~(v5285) & ~(v5289)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v5293)
   t75 = zext<?>(v5309)
   t76 = zext<?>(v5318)
   t77 = zext<?>(v5327)
   t78 = (v5328 << 0x24)
   t79 = (v5336 | v5229)
   t80 = (v5350 * v5343)
   t81 = (v5343 - v5171)
   t82 = (v5352 - v5171)
   t83 = concat(extract<63:8>(v5294), 0x1)
   t84 = concat(extract<63:8>(v5294), 0x0)
   t85 = (v5754 + v5746)
   t86 = (v6194 * v6192)
   t87 = (v6200 >> 0x20)
   t88 = (v6209 >> 0x3c)
   t89 = (v6202 >> (zext<64>(extract<7:0>(v6211)) & 0x3f))
   t90 = (v6218 ^ v6196)
   t91 = (v6225 * v6192)
   t92 = (v6232 ^ v6092)
   t93 = (v6243 * v6236)
   t94 = (v6249 ^ v6245)
   t95 = (v6258 * v6236)
   t96 = (v6264 ^ v6260)
   t97 = (v6273 * v6236)
   t98 = (v6279 ^ v6275)
   t99 = (v6288 * v6236)
  t100 = (v6294 ^ v6290)
  t101 = (v6313 * v6190)
  t102 = extract<127:64>((zext<?>(v6313) * zext<?>(v6190)))
  t103 = extract<63:0>(bvudiv(concat(v6316, v6315), zext<?>(v6281)))
  t104 = extract<63:0>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t105 = (v6333 * v6190)
  t106 = extract<127:64>((zext<?>(v6333) * zext<?>(v6190)))
  t107 = (v6352 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
  t108 = extract<63:0>(bvudiv(concat(v6361, v6335), zext<?>(v6281)))
  t109 = extract<63:0>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t110 = zext<?>(v6436)
  t111 = (v8174 ^ v8172)
  t112 = (v8178 * v8172)
  t113 = (v8189 >> 0x3c)
  t114 = (v8198 >> 0x20)
  t115 = (v8200 >> (zext<64>(extract<7:0>(v8191)) & 0x3f))
  t116 = (v8207 ^ v8185)
  t117 = (v8225 ^ v8221)
  t118 = (v8227 * v8221)
  t119 = (v8238 >> 0x3c)
  t120 = (v8247 >> 0x20)
  t121 = (v8249 >> (zext<64>(extract<7:0>(v8240)) & 0x3f))
  t122 = (v8214 * v8172)
  t123 = (v8256 ^ v8234)
  t124 = (v8267 * v8221)
  t125 = (v8263 ^ v8274)
  t126 = (v8287 ^ v8285)
  t127 = (v8289 * v8285)
  t128 = (v8300 >> 0x3c)
  t129 = (v8309 >> 0x20)
  t130 = (v8311 >> (zext<64>(extract<7:0>(v8302)) & 0x3f))
  t131 = (v8325 + v8278)
  t132 = (v8318 ^ v8296)
  t133 = (v8335 * v8285)
  t134 = (v8342 ^ v8274)
  t135 = (v8353 ^ v8346)
  t136 = (v8364 ^ v8362)
  t137 = (v8377 * v8362)
  t138 = (v8388 >> 0x3c)
  t139 = (v8397 >> 0x20)
  t140 = (v8399 >> (zext<64>(extract<7:0>(v8390)) & 0x3f))
  t141 = (v8406 ^ v8384)
  t142 = (v8413 * v8362)
  t143 = (v8420 ^ v8274)
  t144 = (v8431 ^ v8424)
  t145 = (v8433 | v8355)
  t146 = concat(0x0, ((v8452 == 1) ? 0x1 : 0x0))
  t147 = (v8458 ^ v8456)
  t148 = (v8460 * v8456)
  t149 = (v8471 >> 0x3c)
  t150 = (v8480 >> 0x20)
  t151 = (v8482 >> (zext<64>(extract<7:0>(v8473)) & 0x3f))
  t152 = (v8489 ^ v8467)
  t153 = (v8496 * v8456)
  t154 = (v8503 ^ v8274)
  t155 = concat(0x0, ((v8522 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v8528)
  t157 = (v8551 ^ v8549)
  t158 = (v8553 * v8549)
  t159 = (v8564 >> 0x3c)
  t160 = (v8573 >> 0x20)
  t161 = (v8575 >> (zext<64>(extract<7:0>(v8566)) & 0x3f))
  t162 = (v8591 ^ v8589)
  t163 = (v8593 * v8589)
  t164 = (v8604 >> 0x3c)
  t165 = (v8613 >> 0x20)
  t166 = (v8615 >> (zext<64>(extract<7:0>(v8606)) & 0x3f))
  t167 = (v8582 ^ v8560)
  t168 = (v8629 * v8549)
  t169 = (v8622 ^ v8600)
  t170 = (v8640 * v8589)
  t171 = (v8327 * v8529)
  t172 = (v8675 - v8651)
  t173 = (v8636 ^ v8647)
  t174 = (v8696 ^ v8689)
  t175 = concat(0x0, ((v8710 == 0) ? 0x1 : 0x0))
  t176 = (v8727 ^ v8725)
  t177 = (v8729 * v8725)
  t178 = (v8740 >> 0x3c)
  t179 = (v8749 >> 0x20)
  t180 = (v8751 >> (zext<64>(extract<7:0>(v8742)) & 0x3f))
  t181 = (v8758 ^ v8736)
  t182 = (v8910 * v8725)
  t183 = (v8917 ^ v8647)
  t184 = (v8928 ^ v8921)
  t185 = concat(0x0, ((v8942 == 0) ? 0x1 : 0x0))
  t186 = (v8937 | v8705)
  t187 = concat(extract<63:8>(v8957), ((v8962 == 1) ? 0x1 : 0x0))
  t188 = (v8979 ^ v8966)
  t189 = (v8981 * v8966)
  t190 = (v8992 >> 0x3c)
  t191 = (v9001 >> 0x20)
  t192 = (v9003 >> (zext<64>(extract<7:0>(v8994)) & 0x3f))
  t193 = (v9010 ^ v8988)
  t194 = (v9017 * v8966)
  t195 = concat(0x0, (0x1 & ((v8962 == 1) ? 0x1 : 0x0)))
  t196 = (v9024 ^ v8647)
  t197 = concat(0x0, ((v9057 == 0) ? 0x1 : 0x0))
  t198 = concat(0x0, ((v9057 == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v9198)
  t200 = zext<?>(v9201)
  t201 = (v8547 ^ v9222)
  t202 = (v9224 * v9222)
  t203 = (v9235 >> 0x3c)
  t204 = (v9244 >> 0x20)
  t205 = (v9246 >> (zext<64>(extract<7:0>(v9237)) & 0x3f))
  t206 = (v9253 ^ v9231)
  t207 = (v9260 * v9222)
  t208 = (v9267 ^ v8647)
  t209 = (v8685 + v8651)
  t210 = (v9297 - v9289)
  t211 = (v9307 + v9299)
  t212 = (v9309 * v9209)
  t213 = (v9317 + v9289)
  t214 = (v9553 - v9361)
  t215 = (v9769 - v9361)
  t216 = (v9771 - v9565)
  t217 = (v9787 + v9779)
  t218 = (v9801 + v9361)
  t219 = (v9853 - v9803)
  t220 = (v10176 - v9361)
  t221 = (v10183 - v9565)
  t222 = (v10191 - v10021)
  t223 = (v10215 + v10207)
  t224 = (v9361 + v8776)
  t225 = (v10225 + v9565)
  t226 = (v10241 + v10021)
  t227 = (v10257 + v10249)
  t228 = (v10292 * v10294)
  t229 = (v10300 * v10296)
  t230 = (v10306 * v10296)
  t231 = (v10302 + v10294)
  t232 = (v10334 - v10294)
  t233 = (v10336 + v10308)
  t234 = (v10319 + v10352)
  t235 = (v10308 - v10352)
  t236 = (v10385 + v10369)
  t237 = (v10410 - v10417)
  t238 = (v10427 + v10419)
  t239 = (v10437 | v10439)
  t240 = (v10429 * v10441)
  t241 = (v10470 - v10417)
  t242 = (v10472 - v10459)
  t243 = (v10459 + v10417)
  t244 = (v10496 + v10488)
  t245 = zext<?>(v10521)
  t246 = zext<?>(v10524)
  t247 = zext<?>(v10532)
  t248 = zext<?>(v10535)
  t249 = zext<?>(v10543)
  t250 = zext<?>(v10552)
  t251 = zext<?>(v10555)
  t252 = zext<?>(v10563)
  t253 = zext<?>(v10572)
  t254 = zext<?>(v10581)
  t255 = zext<?>(v10590)
  t256 = (v10598 >> 0x1f)
  t257 = zext<?>(v10607)
  t258 = zext<?>(v10610)
  t259 = (v10618 >> 0x1e)
  t260 = zext<?>(v10627)
  t261 = concat(0x0, (((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v10660)
  t263 = zext<?>(v10671)
  t264 = zext<?>(v10680)
  t265 = (v10681 << 0x1f)
  t266 = (v10591 | v10691)
  t267 = zext<?>(v10705)
  t268 = zext<?>(v10713)
  t269 = (v10723 >> 0x3e)
  t270 = (v10721 >> 0x3d)
  t271 = concat(extract<63:8>(v10732), (extract<7:0>(v10732) & 0x2))
  t272 = zext<?>(v10746)
  t273 = zext<?>(v10755)
  t274 = concat(extract<63:8>(v10556), ((v10769 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v10556), (((~(v10782) & ~(v10786)) == 1) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v10556), ((((~(v10782) & ~(v10786)) == 1) ? 0x1 : 0x0) | ((((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0))))
  t278 = concat(extract<63:8>(v10556), (((((~(v10782) & ~(v10786)) == 1) ? 0x1 : 0x0) | ((((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10732) & 0x2)))
  t279 = concat(extract<63:8>(v10725), (extract<7:0>(v10725) + zext<?>(v10806)))
  t280 = (v10820 & v10698)
  t281 = concat(extract<63:8>(v10725), ((extract<7:0>(v10725) + zext<?>(v10806)) - (((((~(v10782) & ~(v10786)) == 1) ? 0x1 : 0x0) | ((((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10732) & 0x2))))
  t282 = concat(extract<63:8>(v10725), (((extract<7:0>(v10725) + zext<?>(v10806)) - (((((~(v10782) & ~(v10786)) == 1) ? 0x1 : 0x0) | ((((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10732) & 0x2))) + 0x1))
  t283 = zext<?>(v10845)
  t284 = (v10846 << 0x3e)
  t285 = (v10822 | v10848)
  t286 = (v10862 * v10855)
  t287 = (v10855 - v10868)
  t288 = (v10880 + v10868)
  t289 = (v10864 - v10884)
  t290 = (v10892 * v10900)
  t291 = (v10906 - v10884)
  t292 = zext<?>(v10916)
  t293 = (v10917 - v10884)
  t294 = (v10884 + v10902)
  t295 = (v10908 - v10902)
  t296 = (v10919 - v10902)
  t297 = (v10927 + v10955)
  t298 = (v10943 - v10955)
  t299 = (v10975 + v10959)
  t300 = (v10998 - v11000)
  t301 = (v11014 + v11000)
  t302 = (v10417 - v11050)
  t303 = concat(extract<63:8>(v10556), 0x0)
  t304 = (v11078 * v11082)
  t305 = (v11088 * v11084)
  t306 = (v11090 + v11082)
  t307 = (v11102 - v11082)
  t308 = (v11112 * v11084)
  t309 = (v11104 + v11114)
  t310 = (v11094 + v11126)
  t311 = (v11114 - v11126)
  t312 = (v11146 + v11130)
  t313 = (v11196 + v11050)
  t314 = (v11251 * v11080)
  t315 = (v11243 + v11259)
  t316 = (v11265 - v11259)
  t317 = (v11259 + v11239)
  t318 = (v11229 - v11289)
  t319 = (v11273 + v11305)
  t320 = (v11297 - v11305)
  t321 = (v11336 + v11309)
  t322 = (v11080 * v11385)
  t323 = (v11391 * v11387)
  t324 = (v11393 + v11385)
  t325 = (v11405 - v11385)
  t326 = (v11415 * v11387)
  t327 = (v11407 + v11417)
  t328 = (v11397 + v11429)
  t329 = (v11417 - v11429)
  t330 = (v11449 + v11433)
  t331 = (v11481 | v11474)
  t332 = (v11490 | v11483)
  t333 = (v11501 * v11503)
  t334 = (v11492 | v10953)
  t335 = (v11509 * v11503)
  t336 = (v11522 * v11516)
  t337 = (v11524 + v11505)
  t338 = (v11516 * v11499)
  t339 = (v11581 << 0x20)
  t340 = (v11520 * v11579)
  t341 = (v11606 & v11633)
  t342 = zext<?>(v11660)
  t343 = zext<?>(v11685)
  t344 = (v11608 & v11633)
  t345 = (v11717 << 0x21)
  t346 = (v11719 | v11694)
  t347 = (v11735 & v11733)
  t348 = (v11726 >> 0x15)
  t349 = (v11744 & v11733)
  t350 = (v11737 * 0xb6ac0)
  t351 = (v11762 << 0x15)
  t352 = (v11737 * 0x18e353)
  t353 = (v11764 + v11771)
  t354 = (v11751 * 0x18e353)
  t355 = (v11798 << 0x15)
  t356 = (v11800 + v11786)
  t357 = (v11786 & v11815)
  t358 = (v11815 & v11807)
  t359 = zext<?>(v11831)
  t360 = zext<?>(v11834)
  t361 = (v11835 + v11835)
  t362 = (v11807 + v11850)
  t363 = (v11852 - v11842)
  t364 = (v11860 & v11633)
  t365 = (v11862 & v11633)
  t366 = concat(0x0, (((~(v11893) & ~(v11897)) == 1) ? 0x1 : 0x0))
  t367 = (v11901 >> 0x21)
  t368 = zext<?>(v11912)
  t369 = zext<?>(v11920)
  t370 = (v11758 >> 0x15)
  t371 = (v11794 >> 0x15)
  t372 = zext<?>(v11942)
  t373 = zext<?>(v11950)
  t374 = zext<?>(v11958)
  t375 = concat(0x0, (((~(v11972) & ~(v11976)) == 1) ? 0x1 : 0x0))
  t376 = zext<?>(v11980)
  t377 = zext<?>(v11985)
  t378 = zext<?>(v11994)
  t379 = zext<?>(v11999)
  t380 = zext<?>(v12008)
  t381 = zext<?>(v12013)
  t382 = zext<?>(v12022)
  t383 = zext<?>(v12031)
  t384 = zext<?>(v12048)
  t385 = (v11824 >> 0x20)
  t386 = zext<?>(v12066)
  t387 = zext<?>(v12074)
  t388 = zext<?>(v12082)
  t389 = zext<?>(v12090)
  t390 = zext<?>(v12098)
  t391 = zext<?>(v12248)
  t392 = zext<?>(v12257)
  t393 = (v11877 + v11616)
  t394 = zext<?>(v12274)
  t395 = (v12275 << 0x21)
  t396 = (v12266 + v12283)
  t397 = (v12290 + v11547)
  t398 = (v12308 + v11528)
  t399 = zext<?>(v12331)
  t400 = (v12334 - v12332)
  t401 = (v12344 * v12336)
  t402 = (v12350 - v12332)
  t403 = (v12332 + v12346)
  t404 = (v12352 - v12346)
  t405 = (v12336 - v12346)
  t406 = (v12360 + v12386)
  t407 = (v12376 - v12386)
  t408 = (v12406 + v12390)
  t409 = (v12431 + v12429)
  t410 = (v12441 - v12433)
  t411 = (v12453 + v12443)
  t412 = (v12463 + v12451)
  t413 = (v12465 + v12473)
  t414 = (v12579 * v12581)
  t415 = (v12587 * v12581)
  t416 = (v12593 + v12589)
  t417 = (v12589 - v12603)
  t418 = (v12615 + v12607)
  t419 = (v12617 * v9202)
  t420 = (v12607 - v12625)
  t421 = (v12637 + v12629)
  t422 = (v12629 - v12647)
  t423 = (v12659 + v12651)
  t424 = (v12583 + v12540)
  t425 = (v12673 + v12603)
  t426 = (v12681 + v12625)
  t427 = (v12689 + v12647)
  t428 = (v12697 + v12669)
  t429 = (v12713 + v12705)
  t430 = (v12715 + v12118)
  t431 = extract<63:56>(v2059)
  t432 = extract<55:48>(v2059)
  t433 = extract<47:40>(v2059)
  t434 = extract<39:32>(v2059)
  t435 = extract<31:24>(v2059)
  t436 = extract<23:16>(v2059)
  t437 = extract<15:8>(v2059)
  t438 = extract<63:56>(v2050)
  t439 = extract<55:48>(v2050)
  t440 = extract<47:40>(v2050)
  t441 = extract<39:32>(v2050)
  t442 = extract<31:24>(v2050)
  t443 = extract<23:16>(v2050)
  t444 = extract<15:8>(v2050)
  t445 = extract<63:56>(v2056)
  t446 = extract<55:48>(v2056)
  t447 = extract<47:40>(v2056)
  t448 = extract<39:32>(v2056)
  t449 = extract<31:24>(v2056)
  t450 = extract<23:16>(v2056)
  t451 = extract<15:8>(v2056)
  t452 = extract<63:56>(v2048)
  t453 = extract<55:48>(v2048)
  t454 = extract<47:40>(v2048)
  t455 = extract<39:32>(v2048)
  t456 = extract<31:24>(v2048)
  t457 = extract<23:16>(v2048)
  t458 = extract<15:8>(v2048)
  t459 = extract<63:56>(v2049)
  t460 = extract<55:48>(v2049)
  t461 = extract<47:40>(v2049)
  t462 = extract<39:32>(v2049)
  t463 = extract<31:24>(v2049)
  t464 = extract<23:16>(v2049)
  t465 = extract<15:8>(v2049)
  t466 = extract<63:56>(v2055)
  t467 = extract<55:48>(v2055)
  t468 = extract<47:40>(v2055)
  t469 = extract<39:32>(v2055)
  t470 = extract<31:24>(v2055)
  t471 = extract<23:16>(v2055)
  t472 = extract<15:8>(v2055)
  t473 = extract<63:56>(v2054)
  t474 = extract<55:48>(v2054)
  t475 = extract<47:40>(v2054)
  t476 = extract<39:32>(v2054)
  t477 = extract<31:24>(v2054)
  t478 = extract<23:16>(v2054)
  t479 = extract<15:8>(v2054)
  t480 = extract<63:56>(v2051)
  t481 = extract<55:48>(v2051)
  t482 = extract<47:40>(v2051)
  t483 = extract<39:32>(v2051)
  t484 = extract<31:24>(v2051)
  t485 = extract<23:16>(v2051)
  t486 = extract<15:8>(v2051)
  t487 = extract<63:56>(v2247)
  t488 = extract<55:48>(v2247)
  t489 = extract<47:40>(v2247)
  t490 = extract<39:32>(v2247)
  t491 = extract<31:24>(v2247)
  t492 = extract<23:16>(v2247)
  t493 = extract<15:8>(v2247)
  t494 = extract<63:56>(v2058)
  t495 = extract<55:48>(v2058)
  t496 = extract<47:40>(v2058)
  t497 = extract<39:32>(v2058)
  t498 = extract<31:24>(v2058)
  t499 = extract<23:16>(v2058)
  t500 = extract<15:8>(v2058)
  t501 = extract<63:56>(v2053)
  t502 = extract<55:48>(v2053)
  t503 = extract<47:40>(v2053)
  t504 = extract<39:32>(v2053)
  t505 = extract<31:24>(v2053)
  t506 = extract<23:16>(v2053)
  t507 = extract<15:8>(v2053)
  t508 = extract<63:56>(v2057)
  t509 = extract<55:48>(v2057)
  t510 = extract<47:40>(v2057)
  t511 = extract<39:32>(v2057)
  t512 = extract<31:24>(v2057)
  t513 = extract<23:16>(v2057)
  t514 = extract<15:8>(v2057)
  t515 = extract<63:56>(v2805)
  t516 = extract<55:48>(v2805)
  t517 = extract<47:40>(v2805)
  t518 = extract<39:32>(v2805)
  t519 = extract<31:24>(v2805)
  t520 = extract<23:16>(v2805)
  t521 = extract<15:8>(v2805)
  t522 = extract<63:56>(v3641)
  t523 = extract<55:48>(v3641)
  t524 = extract<47:40>(v3641)
  t525 = extract<39:32>(v3641)
  t526 = extract<31:24>(v3641)
  t527 = extract<23:16>(v3641)
  t528 = extract<15:8>(v3641)
  t529 = (v3948 - v3955)
  t530 = extract<63:56>(v4042)
  t531 = extract<55:48>(v4042)
  t532 = extract<47:40>(v4042)
  t533 = extract<39:32>(v4042)
  t534 = extract<31:24>(v4042)
  t535 = extract<23:16>(v4042)
  t536 = extract<15:8>(v4042)
  t537 = extract<63:56>(v4481)
  t538 = extract<55:48>(v4481)
  t539 = extract<47:40>(v4481)
  t540 = extract<39:32>(v4481)
  t541 = extract<31:24>(v4481)
  t542 = extract<23:16>(v4481)
  t543 = extract<15:8>(v4481)
  t544 = extract<63:56>(v4513)
  t545 = extract<55:48>(v4513)
  t546 = extract<47:40>(v4513)
  t547 = extract<39:32>(v4513)
  t548 = extract<31:24>(v4513)
  t549 = extract<23:16>(v4513)
  t550 = extract<15:8>(v4513)
  t551 = extract<63:56>(v4526)
  t552 = extract<55:48>(v4526)
  t553 = extract<47:40>(v4526)
  t554 = extract<39:32>(v4526)
  t555 = extract<31:24>(v4526)
  t556 = extract<23:16>(v4526)
  t557 = extract<15:8>(v4526)
  t558 = (extract<31:0>(v5259) & 0x9ca044c)
  t559 = (v5229 - v5222)
  t560 = (extract<31:0>(v5291) | v5266)
  t561 = (v5222 - v5187)
  t562 = (extract<31:0>(v5252) + zext<?>(v5303))
  t563 = (v5309 - v5293)
  t564 = (v5318 + 0xce50226)
  t565 = extract<63:56>(v4879)
  t566 = extract<55:48>(v4879)
  t567 = extract<47:40>(v4879)
  t568 = extract<39:32>(v4879)
  t569 = extract<31:24>(v4879)
  t570 = extract<23:16>(v4879)
  t571 = extract<15:8>(v4879)
  t572 = extract<63:56>(v5123)
  t573 = extract<55:48>(v5123)
  t574 = extract<47:40>(v5123)
  t575 = extract<39:32>(v5123)
  t576 = extract<31:24>(v5123)
  t577 = extract<23:16>(v5123)
  t578 = extract<15:8>(v5123)
  t579 = extract<63:56>(v5416)
  t580 = extract<55:48>(v5416)
  t581 = extract<47:40>(v5416)
  t582 = extract<39:32>(v5416)
  t583 = extract<31:24>(v5416)
  t584 = extract<23:16>(v5416)
  t585 = extract<15:8>(v5416)
  t586 = extract<63:56>(v6076)
  t587 = extract<55:48>(v6076)
  t588 = extract<47:40>(v6076)
  t589 = extract<39:32>(v6076)
  t590 = extract<31:24>(v6076)
  t591 = extract<23:16>(v6076)
  t592 = extract<15:8>(v6076)
  t593 = extract<63:56>(v6110)
  t594 = extract<55:48>(v6110)
  t595 = extract<47:40>(v6110)
  t596 = extract<39:32>(v6110)
  t597 = extract<31:24>(v6110)
  t598 = extract<23:16>(v6110)
  t599 = extract<15:8>(v6110)
  t600 = (v6266 & v6251)
  t601 = (v6266 - v6296)
  t602 = extract<63:56>(v6390)
  t603 = extract<55:48>(v6390)
  t604 = extract<47:40>(v6390)
  t605 = extract<39:32>(v6390)
  t606 = extract<31:24>(v6390)
  t607 = extract<23:16>(v6390)
  t608 = extract<15:8>(v6390)
  t609 = extract<63:56>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t610 = extract<55:48>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t611 = extract<47:40>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t612 = extract<39:32>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t613 = extract<31:24>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t614 = extract<23:16>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t615 = extract<15:8>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t616 = extract<63:56>(zext<?>(v6436))
  t617 = extract<55:48>(zext<?>(v6436))
  t618 = extract<47:40>(zext<?>(v6436))
  t619 = extract<39:32>(zext<?>(v6436))
  t620 = extract<31:24>(zext<?>(v6436))
  t621 = extract<23:16>(zext<?>(v6436))
  t622 = extract<15:8>(v6436)
  t623 = extract<63:56>(v6448)
  t624 = extract<55:48>(v6448)
  t625 = extract<47:40>(v6448)
  t626 = extract<39:32>(v6448)
  t627 = extract<31:24>(v6448)
  t628 = extract<23:16>(v6448)
  t629 = extract<63:56>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t630 = extract<55:48>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t631 = extract<47:40>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t632 = extract<39:32>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t633 = extract<31:24>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t634 = extract<23:16>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t635 = extract<15:8>(bvurem(concat(v6361, v6335), zext<?>(v6281)))
  t636 = extract<63:56>(v6387)
  t637 = extract<55:48>(v6387)
  t638 = extract<47:40>(v6387)
  t639 = extract<39:32>(v6387)
  t640 = extract<31:24>(v6387)
  t641 = extract<23:16>(v6387)
  t642 = extract<15:8>(v6387)
  t643 = extract<63:56>(v6251)
  t644 = extract<55:48>(v6251)
  t645 = extract<47:40>(v6251)
  t646 = extract<39:32>(v6251)
  t647 = extract<31:24>(v6251)
  t648 = extract<23:16>(v6251)
  t649 = extract<15:8>(v6251)
  t650 = extract<63:56>(v6281)
  t651 = extract<55:48>(v6281)
  t652 = extract<47:40>(v6281)
  t653 = extract<39:32>(v6281)
  t654 = extract<31:24>(v6281)
  t655 = extract<23:16>(v6281)
  t656 = extract<15:8>(v6281)
  t657 = extract<63:56>(v6098)
  t658 = extract<55:48>(v6098)
  t659 = extract<47:40>(v6098)
  t660 = extract<39:32>(v6098)
  t661 = extract<31:24>(v6098)
  t662 = extract<23:16>(v6098)
  t663 = extract<15:8>(v6098)
  t664 = extract<63:56>(v6102)
  t665 = extract<55:48>(v6102)
  t666 = extract<47:40>(v6102)
  t667 = extract<39:32>(v6102)
  t668 = extract<31:24>(v6102)
  t669 = extract<23:16>(v6102)
  t670 = extract<15:8>(v6102)
  t671 = extract<63:56>(v6586)
  t672 = extract<55:48>(v6586)
  t673 = extract<47:40>(v6586)
  t674 = extract<39:32>(v6586)
  t675 = extract<31:24>(v6586)
  t676 = extract<23:16>(v6586)
  t677 = extract<15:8>(v6586)
  t678 = extract<63:56>(v6122)
  t679 = extract<55:48>(v6122)
  t680 = extract<47:40>(v6122)
  t681 = extract<39:32>(v6122)
  t682 = extract<31:24>(v6122)
  t683 = extract<23:16>(v6122)
  t684 = extract<15:8>(v6122)
  t685 = extract<63:56>(v6132)
  t686 = extract<55:48>(v6132)
  t687 = extract<47:40>(v6132)
  t688 = extract<39:32>(v6132)
  t689 = extract<31:24>(v6132)
  t690 = extract<23:16>(v6132)
  t691 = extract<15:8>(v6132)
  t692 = extract<63:56>(v6382)
  t693 = extract<55:48>(v6382)
  t694 = extract<47:40>(v6382)
  t695 = extract<39:32>(v6382)
  t696 = extract<31:24>(v6382)
  t697 = extract<23:16>(v6382)
  t698 = extract<15:8>(v6382)
  t699 = extract<63:56>(v8176)
  t700 = extract<55:48>(v8176)
  t701 = extract<47:40>(v8176)
  t702 = extract<39:32>(v8176)
  t703 = extract<31:24>(v8176)
  t704 = extract<23:16>(v8176)
  t705 = extract<15:8>(v8176)
  t706 = (v8507 - v8514)
  t707 = (extract<31:0>(v8526) & extract<31:0>(v8454))
  t708 = extract<63:56>(v8529)
  t709 = extract<55:48>(v8529)
  t710 = extract<47:40>(v8529)
  t711 = extract<39:32>(v8529)
  t712 = extract<31:24>(v8528)
  t713 = extract<23:16>(v8528)
  t714 = extract<15:8>(v8528)
  t715 = extract<63:56>(v8802)
  t716 = extract<55:48>(v8802)
  t717 = extract<47:40>(v8802)
  t718 = extract<39:32>(v8802)
  t719 = extract<31:24>(v8802)
  t720 = extract<23:16>(v8802)
  t721 = extract<15:8>(v8802)
  t722 = extract<63:56>(v8828)
  t723 = extract<55:48>(v8828)
  t724 = extract<47:40>(v8828)
  t725 = extract<39:32>(v8828)
  t726 = extract<31:24>(v8828)
  t727 = extract<23:16>(v8828)
  t728 = extract<15:8>(v8828)
  t729 = extract<63:56>(v8841)
  t730 = extract<55:48>(v8841)
  t731 = extract<47:40>(v8841)
  t732 = extract<39:32>(v8841)
  t733 = extract<31:24>(v8841)
  t734 = extract<23:16>(v8841)
  t735 = extract<15:8>(v8841)
  t736 = extract<63:56>(v8867)
  t737 = extract<55:48>(v8867)
  t738 = extract<47:40>(v8867)
  t739 = extract<39:32>(v8867)
  t740 = extract<31:24>(v8867)
  t741 = extract<23:16>(v8867)
  t742 = extract<15:8>(v8867)
  t743 = extract<63:56>(v8880)
  t744 = extract<55:48>(v8880)
  t745 = extract<47:40>(v8880)
  t746 = extract<39:32>(v8880)
  t747 = extract<31:24>(v8880)
  t748 = extract<23:16>(v8880)
  t749 = extract<15:8>(v8880)
  t750 = (v9035 - v9042)
  t751 = (0x1 & ((v8962 == 1) ? 0x1 : 0x0))
  t752 = zext<?>(v9197)
  t753 = (extract<31:0>(v9195) & v9198)
  t754 = extract<63:56>(v9202)
  t755 = extract<55:48>(v9202)
  t756 = extract<47:40>(v9202)
  t757 = extract<39:32>(v9202)
  t758 = extract<31:24>(v9201)
  t759 = extract<23:16>(v9201)
  t760 = extract<15:8>(v9201)
  t761 = extract<63:56>(v9271)
  t762 = extract<55:48>(v9271)
  t763 = extract<47:40>(v9271)
  t764 = extract<39:32>(v9271)
  t765 = extract<31:24>(v9271)
  t766 = extract<23:16>(v9271)
  t767 = extract<15:8>(v9271)
  t768 = extract<63:56>(v10271)
  t769 = extract<55:48>(v10271)
  t770 = extract<47:40>(v10271)
  t771 = extract<39:32>(v10271)
  t772 = extract<31:24>(v10271)
  t773 = extract<23:16>(v10271)
  t774 = extract<15:8>(v10271)
  t775 = extract<63:56>(v10389)
  t776 = extract<55:48>(v10389)
  t777 = extract<47:40>(v10389)
  t778 = extract<39:32>(v10389)
  t779 = extract<31:24>(v10389)
  t780 = extract<23:16>(v10389)
  t781 = extract<15:8>(v10389)
  t782 = extract<63:56>(v10441)
  t783 = extract<55:48>(v10441)
  t784 = extract<47:40>(v10441)
  t785 = extract<39:32>(v10441)
  t786 = extract<31:24>(v10441)
  t787 = extract<23:16>(v10441)
  t788 = extract<15:8>(v10441)
  t789 = extract<63:56>(v10500)
  t790 = extract<55:48>(v10500)
  t791 = extract<47:40>(v10500)
  t792 = extract<39:32>(v10500)
  t793 = extract<31:24>(v10500)
  t794 = extract<23:16>(v10500)
  t795 = extract<15:8>(v10500)
  t796 = extract<31:0>(v10294)
  t797 = (v10521 & 0x7fffffff)
  t798 = (v10532 & 0x1cdb8e82)
  t799 = (v10535 + v10535)
  t800 = extract<31:0>((0x5cdb8e82 + v10294))
  t801 = (v10552 & 0x7fffffff)
  t802 = -(v10543)
  t803 = (v10563 + extract<31:0>(v10294))
  t804 = (v10572 + 0x5cdb8e82)
  t805 = (v10581 & 0x7fffffff)
  t806 = extract<31:0>(v10600)
  t807 = (v10607 & 0x7fffffff)
  t808 = (extract<31:0>(v10620) & 0x45950ae1)
  t809 = (v10590 - v10555)
  t810 = (v10555 - v10524)
  t811 = ((extract<31:0>(v10600) + 0x22ca8570) + zext<?>(v10654))
  t812 = (v10660 - v10627)
  t813 = (v10671 - extract<31:0>(v10650))
  t814 = (v10680 & 0x7fffffff)
  t815 = (v10660 & 0x7fffffff)
  t816 = (v10627 + extract<31:0>(v10650))
  t817 = -(v10746)
  t818 = (v10755 & 0x7fffffff)
  t819 = (v10705 - v10713)
  t820 = (v10713 - v10610)
  t821 = (((extract<7:0>(v10725) + zext<?>(v10806)) - (((((~(v10782) & ~(v10786)) == 1) ? 0x1 : 0x0) | ((((~(v10644) & ~(v10648)) == 1) ? 0x1 : 0x0) & ((v10769 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v10732) & 0x2))) + 0x1)
  t822 = zext<?>(v10844)
  t823 = extract<31:0>(v8880)
  t824 = extract<63:56>(v10979)
  t825 = extract<55:48>(v10979)
  t826 = extract<47:40>(v10979)
  t827 = extract<39:32>(v10979)
  t828 = extract<31:24>(v10979)
  t829 = extract<23:16>(v10979)
  t830 = extract<15:8>(v10979)
  t831 = extract<63:56>(v11031)
  t832 = extract<55:48>(v11031)
  t833 = extract<47:40>(v11031)
  t834 = extract<39:32>(v11031)
  t835 = extract<31:24>(v11031)
  t836 = extract<23:16>(v11031)
  t837 = extract<15:8>(v11031)
  t838 = extract<63:56>(v11150)
  t839 = extract<55:48>(v11150)
  t840 = extract<47:40>(v11150)
  t841 = extract<39:32>(v11150)
  t842 = extract<31:24>(v11150)
  t843 = extract<23:16>(v11150)
  t844 = extract<15:8>(v11150)
  t845 = extract<63:56>(v11202)
  t846 = extract<55:48>(v11202)
  t847 = extract<47:40>(v11202)
  t848 = extract<39:32>(v11202)
  t849 = extract<31:24>(v11202)
  t850 = extract<23:16>(v11202)
  t851 = extract<15:8>(v11202)
  t852 = extract<63:56>(v11453)
  t853 = extract<55:48>(v11453)
  t854 = extract<47:40>(v11453)
  t855 = extract<39:32>(v11453)
  t856 = extract<31:24>(v11453)
  t857 = extract<23:16>(v11453)
  t858 = extract<15:8>(v11453)
  t859 = extract<63:56>(v11528)
  t860 = extract<55:48>(v11528)
  t861 = extract<47:40>(v11528)
  t862 = extract<39:32>(v11528)
  t863 = extract<31:24>(v11528)
  t864 = extract<23:16>(v11528)
  t865 = extract<15:8>(v11528)
  t866 = extract<63:56>(v11547)
  t867 = extract<55:48>(v11547)
  t868 = extract<47:40>(v11547)
  t869 = extract<39:32>(v11547)
  t870 = extract<31:24>(v11547)
  t871 = extract<23:16>(v11547)
  t872 = extract<15:8>(v11547)
  t873 = extract<63:56>(v11616)
  t874 = extract<55:48>(v11616)
  t875 = extract<47:40>(v11616)
  t876 = extract<39:32>(v11616)
  t877 = extract<31:24>(v11616)
  t878 = extract<23:16>(v11616)
  t879 = extract<15:8>(v11616)
  t880 = (extract<31:0>(bvurem(concat(v6316, v6315), zext<?>(v6281))) >> 0x1)
  t881 = (v11660 + zext<?>(v11679))
  t882 = extract<63:56>(v11771)
  t883 = extract<55:48>(v11771)
  t884 = extract<47:40>(v11771)
  t885 = extract<39:32>(v11771)
  t886 = extract<31:24>(v11771)
  t887 = extract<23:16>(v11771)
  t888 = extract<15:8>(v11771)
  t889 = extract<31:0>(v11807)
  t890 = (v11831 & 0x30460cb9)
  t891 = (v11877 - v11870)
  t892 = (v11685 >> 0x9)
  t893 = (v11912 & 0x1fffff)
  t894 = (v11685 >> 0x1e)
  t895 = (v11942 & 0x1)
  t896 = (v11950 * 0x6a600000)
  t897 = (v11771 - v11817)
  t898 = (v11920 * 0x5818e353)
  t899 = (v11980 + v11958)
  t900 = (extract<31:0>(v11737) * 0xffea0908)
  t901 = (v11985 + v11994)
  t902 = (extract<31:0>(v11751) * 0x210b6ac0)
  t903 = (v11999 + v12008)
  t904 = (extract<31:0>(v11928) + v12013)
  t905 = (extract<31:0>(v11935) + v12022)
  t906 = (v11824 - v11817)
  t907 = ((extract<31:0>(v11978) + v12031) + zext<?>(v12042))
  t908 = (v12048 << 0xa)
  t909 = (extract<31:0>(v12057) | v12066)
  t910 = (v12074 & 0x1a749c4e)
  t911 = (v12082 | extract<31:0>(v11899))
  t912 = (v12048 << 0x9)
  t913 = (v11870 - v12106)
  t914 = extract<63:56>(v12118)
  t915 = extract<55:48>(v12118)
  t916 = extract<47:40>(v12118)
  t917 = extract<39:32>(v12118)
  t918 = extract<31:24>(v12118)
  t919 = extract<23:16>(v12118)
  t920 = extract<15:8>(v12118)
  t921 = extract<63:56>(v12131)
  t922 = extract<55:48>(v12131)
  t923 = extract<47:40>(v12131)
  t924 = extract<39:32>(v12131)
  t925 = extract<31:24>(v12131)
  t926 = extract<23:16>(v12131)
  t927 = extract<15:8>(v12131)
  t928 = extract<63:56>(v12144)
  t929 = extract<55:48>(v12144)
  t930 = extract<47:40>(v12144)
  t931 = extract<39:32>(v12144)
  t932 = extract<31:24>(v12144)
  t933 = extract<23:16>(v12144)
  t934 = extract<15:8>(v12144)
  t935 = extract<63:56>(v12157)
  t936 = extract<55:48>(v12157)
  t937 = extract<47:40>(v12157)
  t938 = extract<39:32>(v12157)
  t939 = extract<31:24>(v12157)
  t940 = extract<23:16>(v12157)
  t941 = extract<15:8>(v12157)
  t942 = extract<63:56>(v12170)
  t943 = extract<55:48>(v12170)
  t944 = extract<47:40>(v12170)
  t945 = extract<39:32>(v12170)
  t946 = extract<31:24>(v12170)
  t947 = extract<23:16>(v12170)
  t948 = extract<15:8>(v12170)
  t949 = extract<63:56>(v12183)
  t950 = extract<55:48>(v12183)
  t951 = extract<47:40>(v12183)
  t952 = extract<39:32>(v12183)
  t953 = extract<31:24>(v12183)
  t954 = extract<23:16>(v12183)
  t955 = extract<15:8>(v12183)
  t956 = extract<63:56>(v12196)
  t957 = extract<55:48>(v12196)
  t958 = extract<47:40>(v12196)
  t959 = extract<39:32>(v12196)
  t960 = extract<31:24>(v12196)
  t961 = extract<23:16>(v12196)
  t962 = extract<15:8>(v12196)
  t963 = extract<63:56>(v11340)
  t964 = extract<55:48>(v11340)
  t965 = extract<47:40>(v11340)
  t966 = extract<39:32>(v11340)
  t967 = extract<31:24>(v11340)
  t968 = extract<23:16>(v11340)
  t969 = extract<15:8>(v11340)
  t970 = extract<63:56>(v12233)
  t971 = extract<55:48>(v12233)
  t972 = extract<47:40>(v12233)
  t973 = extract<39:32>(v12233)
  t974 = extract<31:24>(v12233)
  t975 = extract<23:16>(v12233)
  t976 = extract<15:8>(v12233)
  t977 = ((extract<31:0>(v11903) + v12098) + zext<?>(v12110))
  t978 = (v12248 - v12090)
  t979 = (v12257 + 0xd3a4e27)
  t980 = extract<63:56>(v12312)
  t981 = extract<55:48>(v12312)
  t982 = extract<47:40>(v12312)
  t983 = extract<39:32>(v12312)
  t984 = extract<31:24>(v12312)
  t985 = extract<23:16>(v12312)
  t986 = extract<15:8>(v12312)
  t987 = extract<31:0>(bvurem(concat(v6316, v6315), zext<?>(v6281)))
  t988 = extract<63:56>(v12410)
  t989 = extract<55:48>(v12410)
  t990 = extract<47:40>(v12410)
  t991 = extract<39:32>(v12410)
  t992 = extract<31:24>(v12410)
  t993 = extract<23:16>(v12410)
  t994 = extract<15:8>(v12410)
  t995 = extract<63:56>(v12477)
  t996 = extract<55:48>(v12477)
  t997 = extract<47:40>(v12477)
  t998 = extract<39:32>(v12477)
  t999 = extract<31:24>(v12477)
  t1000 = extract<23:16>(v12477)
  t1001 = extract<15:8>(v12477)
  t1002 = extract<7:0>(v12811)
  t1003 = (0x2 * extract<7:0>(v12811))
  t1004 = (0x3 * extract<7:0>(v12811))
  t1005 = (0x4 * extract<7:0>(v12811))
  t1006 = (0x5 * extract<7:0>(v12811))
  t1007 = (0x6 * extract<7:0>(v12811))
  t1008 = (0x7 * extract<7:0>(v12811))
  t1009 = (0x8 * extract<7:0>(v12811))
  t1010 = (0x9 * extract<7:0>(v12811))
  t1011 = (0xa * extract<7:0>(v12811))
  t1012 = (0xb * extract<7:0>(v12811))
  t1013 = (0xc * extract<7:0>(v12811))
  t1014 = (0xd * extract<7:0>(v12811))
  t1015 = (0xe * extract<7:0>(v12811))
  t1016 = (0xf * extract<7:0>(v12811))
  t1017 = (0x10 * extract<7:0>(v12811))
  t1018 = (0x11 * extract<7:0>(v12811))
  t1019 = (0x12 * extract<7:0>(v12811))
  t1020 = (0x13 * extract<7:0>(v12811))
  t1021 = (0x14 * extract<7:0>(v12811))
  t1022 = (0x15 * extract<7:0>(v12811))
  t1023 = (0x16 * extract<7:0>(v12811))
  t1024 = (0x17 * extract<7:0>(v12811))
  t1025 = (0x18 * extract<7:0>(v12811))
  t1026 = (0x19 * extract<7:0>(v12811))
  t1027 = (0x1a * extract<7:0>(v12811))
  t1028 = (0x1b * extract<7:0>(v12811))
  t1029 = (0x1c * extract<7:0>(v12811))
  t1030 = (0x1d * extract<7:0>(v12811))
  t1031 = (0x1e * extract<7:0>(v12811))
  t1032 = (0x1f * extract<7:0>(v12811))
  t1033 = (0x20 * extract<7:0>(v12811))
  t1034 = (0x21 * extract<7:0>(v12811))
  t1035 = (0x22 * extract<7:0>(v12811))
  t1036 = (0x23 * extract<7:0>(v12811))
  t1037 = (0x24 * extract<7:0>(v12811))
  t1038 = (0x25 * extract<7:0>(v12811))
  t1039 = (0x26 * extract<7:0>(v12811))
  t1040 = (0x27 * extract<7:0>(v12811))
  t1041 = (0x28 * extract<7:0>(v12811))
  t1042 = (0x29 * extract<7:0>(v12811))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813986ee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a7c908: mov rbp, rsp
    rbp = v2783;

    // 0x180a7c912: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180a7c921: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x180a7c929: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x180a7c933: mov rsi, rax
    rsi = v2818;

    // 0x180a7c948: sub rdx, r8
    rdx = t1;

    // 0x180a7c94f: mov r9, rdx
    r9 = v2859;

    // 0x180a7c956: mov rdx, rax
    rdx = v2842;

    // 0x180a7c983: mov r11, rcx
    r11 = v2911;

    // 0x180a7c986: mov r10, rcx
    r10 = v2911;

    // 0x180a7c98c: sub r11, r9
    r11 = v2917;

    // 0x180a7c98f: imul r11, rax
    r11 = v2925;

    // 0x180a7c9ba: mov rcx, rsi
    rcx = v2824;

    // 0x180a7c9e3: mov r15, rdi
    r15 = v3051;

    // 0x180a7c9f8: mov r9, r8
    r9 = v3061;

    // 0x180a7ca02: mov rcx, r9
    rcx = v3074;

    // 0x180a7ca09: mov rdi, r9
    rdi = v3074;

    // 0x180a7ca1d: mov r11, r8
    r11 = v3061;

    // 0x180a7ca20: mov rbx, r8
    rbx = v3061;

    // 0x180a7ca2a: mov rcx, r11
    rcx = v3116;

    // 0x180a7ca31: mov r8, r11
    r8 = v3116;

    // 0x180a7ca72: add r9, r12
    r9 = v3199;

    // 0x180a7ca81: imul r9, rcx
    r9 = v3201;

    // 0x180a7ca9c: mov r10, rbx
    r10 = v3107;

    // 0x180a7caa6: mov rcx, r10
    rcx = v3270;

    // 0x180a7caad: mov r11, r10
    r11 = v3270;

    // 0x180a7cac7: mov rsi, rcx
    rsi = v3309;

    // 0x180a7cae1: mov r11, rcx
    r11 = v3339;

    // 0x180a7caf5: mov r9, rbx
    r9 = v3107;

    // 0x180a7caf8: mov r13, rbx
    r13 = v3107;

    // 0x180a7cb09: mov rcx, r9
    rcx = v3383;

    // 0x180a7cb10: mov r10, r9
    r10 = v3383;

    // 0x180a7cb55: mov rcx, r11
    rcx = v3346;

    // 0x180a7cb68: mov r9, r13
    r9 = v3363;

    // 0x180a7cb72: mov rcx, r9
    rcx = v3504;

    // 0x180a7cb79: mov r11, r9
    r11 = v3504;

    // 0x180a7cbb7: mov r9, rsi
    r9 = v3317;

    // 0x180a7cbcf: mov r10, qword ptr [rbp - 0x30]
    r10 = v2820;

    // 0x180a7cbd9: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x180a7cbdd: mov rcx, qword ptr [r15 + 0xa0]
    rcx = v2055;

    // 0x180a7cbee: mov rdi, rcx
    rdi = v3635;

    // 0x180a7cbf1: mov rsi, rcx
    rsi = v3635;

    // 0x180a7cbf4: xor rdi, r11
    rdi = t2;

    // 0x180a7cbf7: imul rdi, r11
    rdi = t3;

    // 0x180a7cbfb: mov rcx, rdi
    rcx = v3650;

    // 0x180a7cbfe: shr rcx, 0x3c
    rcx = t4;

    // 0x180a7cc02: mov r8, rdi
    r8 = v3650;

    // 0x180a7cc05: shr r8, 0x20
    r8 = t5;

    // 0x180a7cc09: shr r8, cl
    r8 = t6;

    // 0x180a7cc0c: xor r8, rdi
    r8 = t7;

    // 0x180a7cc19: mov r14, rsi
    r14 = v3641;

    // 0x180a7cc1c: xor r14, rbx
    r14 = t8;

    // 0x180a7cc1f: imul r14, rbx
    r14 = t9;

    // 0x180a7cc23: mov rcx, r14
    rcx = v3697;

    // 0x180a7cc26: shr rcx, 0x3c
    rcx = t10;

    // 0x180a7cc2a: mov rdi, r14
    rdi = v3697;

    // 0x180a7cc2d: shr rdi, 0x20
    rdi = t11;

    // 0x180a7cc31: shr rdi, cl
    rdi = t12;

    // 0x180a7cc34: imul r8, r11
    r8 = t13;

    // 0x180a7cc38: xor rdi, r14
    rdi = t14;

    // 0x180a7cc3b: imul rdi, rbx
    rdi = t15;

    // 0x180a7cc3f: xor r8, rdi
    r8 = t16;

    // 0x180a7cc4c: mov rbx, rsi
    rbx = v3641;

    // 0x180a7cc4f: xor rbx, r11
    rbx = t17;

    // 0x180a7cc52: imul rbx, r11
    rbx = t18;

    // 0x180a7cc56: mov rcx, rbx
    rcx = v3759;

    // 0x180a7cc59: shr rcx, 0x3c
    rcx = t19;

    // 0x180a7cc5d: mov r14, rbx
    r14 = v3759;

    // 0x180a7cc60: shr r14, 0x20
    r14 = t20;

    // 0x180a7cc64: shr r14, cl
    r14 = t21;

    // 0x180a7cc71: xor rcx, r8
    rcx = t22;

    // 0x180a7cc74: xor r14, rbx
    r14 = t23;

    // 0x180a7cc77: imul r14, r11
    r14 = t24;

    // 0x180a7cc7b: xor r14, rdi
    r14 = t25;

    // 0x180a7cc88: xor r8, r14
    r8 = t26;

    // 0x180a7cc90: sub r12, r9
    r12 = v3251;

    // 0x180a7ccab: mov r13, r9
    r13 = v3864;

    // 0x180a7ccae: or r8, rcx
    r8 = t27;

    // 0x180a7ccb1: sete bl
    rbx = t28;

    // 0x180a7ccbe: mov r11, rsi
    r11 = v3641;

    // 0x180a7ccc8: xor r11, r8
    r11 = t29;

    // 0x180a7cccb: imul r11, r8
    r11 = t30;

    // 0x180a7cccf: mov rcx, r11
    rcx = v3901;

    // 0x180a7ccd2: shr rcx, 0x3c
    rcx = t31;

    // 0x180a7ccd6: mov r14, r11
    r14 = v3901;

    // 0x180a7ccd9: shr r14, 0x20
    r14 = t32;

    // 0x180a7ccdd: shr r14, cl
    r14 = t33;

    // 0x180a7cce0: xor r14, r11
    r14 = t34;

    // 0x180a7cce3: imul r14, r8
    r14 = t35;

    // 0x180a7cce9: xor r14, rdi
    r14 = t36;

    // 0x180a7ccfe: sete cl
    rcx = t37;

    // 0x180a7cd06: mov rdx, rcx
    rdx = v3971;

    // 0x180a7cd17: mov r8, rsi
    r8 = v3641;

    // 0x180a7cd1a: xor r8, rax
    r8 = t38;

    // 0x180a7cd1d: imul r8, rax
    r8 = t39;

    // 0x180a7cd21: mov rcx, r8
    rcx = v4002;

    // 0x180a7cd24: shr rcx, 0x3c
    rcx = t40;

    // 0x180a7cd28: mov r9, r8
    r9 = v4002;

    // 0x180a7cd2b: shr r9, 0x20
    r9 = t41;

    // 0x180a7cd2f: shr r9, cl
    r9 = t42;

    // 0x180a7cd32: xor r9, r8
    r9 = t43;

    // 0x180a7cd35: imul r9, rax
    r9 = t44;

    // 0x180a7cd39: xor r9, rdi
    r9 = t45;

    // 0x180a7cd43: lea rax, [r12 + r9]
    rax = t46;

    // 0x180a7cd4b: sub rax, r13
    rax = v4060;

    // 0x180a7cd58: add rcx, rax
    rcx = t47;

    // 0x180a7cd6e: mov r11, r12
    r11 = v3833;

    // 0x180a7cd71: sub r11, rax
    r11 = v4119;

    // 0x180a7cd74: mov r8, r15
    r8 = v3633;

    // 0x180a7cd77: mov rax, qword ptr [r15 + 0x170]
    rax = v2411;

    // 0x180a7cd88: mov r14, rax
    r14 = v4131;

    // 0x180a7cd8b: xor r14, rbx
    r14 = v4133;

    // 0x180a7cd92: mov rcx, r14
    rcx = v4144;

    // 0x180a7cd99: mov rsi, r14
    rsi = v4144;

    // 0x180a7cdc1: mov r14, rax
    r14 = v4131;

    // 0x180a7cdc4: xor r14, rbx
    r14 = v4194;

    // 0x180a7cdcb: mov rcx, r14
    rcx = v4205;

    // 0x180a7cdd2: mov r11, r14
    r11 = v4205;

    // 0x180a7cdf0: mov r14, rax
    r14 = v4131;

    // 0x180a7cdf3: mov rdx, rax
    rdx = v4131;

    // 0x180a7cdf6: xor r14, rbx
    r14 = v4252;

    // 0x180a7cdfd: mov rcx, r14
    rcx = v4265;

    // 0x180a7ce04: mov r15, r14
    r15 = v4265;

    // 0x180a7ce35: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2976;

    // 0x180a7ce57: mov r14, rdx
    r14 = v4256;

    // 0x180a7ce5a: mov r10, rdx
    r10 = v4256;

    // 0x180a7ce64: xor r14, r11
    r14 = v4367;

    // 0x180a7ce6b: mov rcx, r14
    rcx = v4391;

    // 0x180a7ce72: mov r15, r14
    r15 = v4391;

    // 0x180a7ce9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2859;

    // 0x180a7cea3: lea rcx, [rcx + rax]
    rcx = v4462;

    // 0x180a7cea7: mov r11, qword ptr [r8]
    r11 = v2710;

    // 0x180a7ceb1: mov rdx, qword ptr [r8 + 8]
    rdx = v2059;

    // 0x180a7cebc: mov r14, qword ptr [r8 + 0x38]
    r14 = v2050;

    // 0x180a7cec0: mov rdx, qword ptr [r8 + 0x50]
    rdx = v2234;

    // 0x180a7cec8: mov r9, qword ptr [r8 + 0x78]
    r9 = v2048;

    // 0x180a7cecc: mov r15, qword ptr [r8 + 0x80]
    r15 = v2049;

    // 0x180a7ced3: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v2247;

    // 0x180a7cee1: mov rax, qword ptr [r8 + 0x120]
    rax = v2058;

    // 0x180a7ceef: mov rax, qword ptr [rbp - 0x18]
    rax = v2933;

    // 0x180a7cf05: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3450;

    // 0x180a7cf1e: xor r10, r8
    r10 = v4573;

    // 0x180a7cf25: mov rcx, r10
    rcx = v4582;

    // 0x180a7cf2c: mov rdx, r10
    rdx = v4582;

    // 0x180a7cf4c: sub r12, qword ptr [rbp - 0x78]
    r12 = v4649;

    // 0x180a7cf50: sub r12, qword ptr [rbp - 0x80]
    r12 = v4657;

    // 0x180a7cf54: sub r12, r13
    r12 = v4665;

    // 0x180a7cf64: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3467;

    // 0x180a7cf6b: add rcx, r11
    rcx = v4468;

    // 0x180a7cf75: add rcx, qword ptr [rbp - 0xa0]
    rcx = v4701;

    // 0x180a7cf7c: add rcx, qword ptr [rbp - 0x88]
    rcx = v4709;

    // 0x180a7cf83: add rcx, r13
    rcx = v4717;

    // 0x180a7cf86: mov rdx, rcx
    rdx = v4725;

    // 0x180a7cf96: mov rsi, rdi
    rsi = v4613;

    // 0x180a7cfa1: add rcx, rax
    rcx = v4737;

    // 0x180a7cfa8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3971;

    // 0x180a7cfac: mov rax, qword ptr [rbp - 0x48]
    rax = v3851;

    // 0x180a7cfb0: or rdx, rax
    rdx = v4783;

    // 0x180a7cfd7: add rdi, r14
    rdi = v4494;

    // 0x180a7cfe4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2820;

    // 0x180a7cfeb: sub rdx, r14
    rdx = t48;

    // 0x180a7cff8: add rcx, rdx
    rcx = t49;

    // 0x180a7cffb: add rcx, r8
    rcx = v4848;

    // 0x180a7cffe: mov rdx, rsi
    rdx = v4745;

    // 0x180a7d001: mov r13, qword ptr [rbp - 0x68]
    r13 = v4341;

    // 0x180a7d005: or rdx, r13
    rdx = v4866;

    // 0x180a7d00c: add rcx, rdi
    rcx = v4819;

    // 0x180a7d00f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3584;

    // 0x180a7d016: or rdx, qword ptr [rbp - 0xf0]
    rdx = v3211;

    // 0x180a7d01d: mov r10, qword ptr [rbp - 0x110]
    r10 = v2805;

    // 0x180a7d024: sub r10, r9
    r10 = t50;

    // 0x180a7d027: mov r12, qword ptr [rbp - 0x58]
    r12 = v2876;

    // 0x180a7d02f: add r9, r10
    r9 = v4509;

    // 0x180a7d032: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3107;

    // 0x180a7d039: sub r11, r9
    r11 = t51;

    // 0x180a7d03c: imul r11, rdx
    r11 = v4922;

    // 0x180a7d040: mov r14, rdx
    r14 = v4889;

    // 0x180a7d050: sub rdx, r9
    rdx = t52;

    // 0x180a7d053: sub rdx, r11
    rdx = t53;

    // 0x180a7d060: add r8, rdx
    r8 = t54;

    // 0x180a7d06d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4558;

    // 0x180a7d075: sub rdx, r9
    rdx = t55;

    // 0x180a7d078: sub rdi, r9
    rdi = t55;

    // 0x180a7d07b: lea rsi, [r9 + r11]
    rsi = t56;

    // 0x180a7d07f: add r10, r11
    r10 = v4930;

    // 0x180a7d082: sub rdx, r11
    rdx = t57;

    // 0x180a7d085: sub rdi, r11
    rdi = t58;

    // 0x180a7d08c: add rsi, r8
    rsi = v4995;

    // 0x180a7d08f: add r10, r8
    r10 = v4997;

    // 0x180a7d092: sub rdx, r8
    rdx = v5005;

    // 0x180a7d095: sub rdi, r8
    rdi = v5013;

    // 0x180a7d098: mov r8, r10
    r8 = v5033;

    // 0x180a7d09b: neg r8
    r8 = t59;

    // 0x180a7d0a3: add rsi, r8
    rsi = v5025;

    // 0x180a7d0a6: sub rdx, r8
    rdx = v5041;

    // 0x180a7d0a9: sub rdi, r8
    rdi = v5049;

    // 0x180a7d0b0: mov rbx, r13
    rbx = v4866;

    // 0x180a7d0b3: add rsi, rdx
    rsi = v5071;

    // 0x180a7d0b6: sub rdi, rdx
    rdi = v5087;

    // 0x180a7d0b9: mov r13, qword ptr [rbp - 0x60]
    r13 = v4613;

    // 0x180a7d0c1: add rdi, rsi
    rdi = v5101;

    // 0x180a7d0c4: mov rax, qword ptr [rbp - 0x90]
    rax = v4513;

    // 0x180a7d0cb: sub rax, r15
    rax = t60;

    // 0x180a7d0d2: add r15, rax
    r15 = v4511;

    // 0x180a7d0d5: mov rdx, rax
    rdx = v5141;

    // 0x180a7d0d8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3641;

    // 0x180a7d0df: sub rax, r15
    rax = t61;

    // 0x180a7d0e2: imul rax, r14
    rax = v5157;

    // 0x180a7d0e6: mov r12, r14
    r12 = v4934;

    // 0x180a7d0e9: add r15, rax
    r15 = t62;

    // 0x180a7d0ec: add rax, rdx
    rax = v5165;

    // 0x180a7d0f9: mov r9, qword ptr [rbp - 0x98]
    r9 = v4481;

    // 0x180a7d100: mov rsi, r9
    rsi = v5189;

    // 0x180a7d103: and rsi, r8
    rsi = t63;

    // 0x180a7d106: add rsi, rsi
    rsi = t64;

    // 0x180a7d109: lea rdx, [r9 + r8]
    rdx = t65;

    // 0x180a7d10d: mov r11, rdx
    r11 = v5208;

    // 0x180a7d110: sub rdx, rsi
    rdx = t66;

    // 0x180a7d11d: and r11, rsi
    r11 = t67;

    // 0x180a7d120: and rdx, rsi
    rdx = t68;

    // 0x180a7d123: neg rax
    rax = t69;

    // 0x180a7d12b: mov rsi, r9
    rsi = v5189;

    // 0x180a7d12e: mov r10, r9
    r10 = v5189;

    // 0x180a7d131: shr r10, 0x24
    r10 = t70;

    // 0x180a7d135: shr rsi, 0x23
    rsi = t71;

    // 0x180a7d139: and esi, 0x9ca044c
    rsi = t72;

    // 0x180a7d13f: mov r9, rsi
    r9 = v5267;

    // 0x180a7d147: seta sil
    rsi = t73;

    // 0x180a7d14b: or esi, r9d
    rsi = t74;

    // 0x180a7d151: adc r10d, 0
    r10 = t75;

    // 0x180a7d155: sub r10d, esi
    r10 = t76;

    // 0x180a7d158: add r10d, 0xce50226
    r10 = t77;

    // 0x180a7d15f: shl r10, 0x24
    r10 = t78;

    // 0x180a7d163: or r10, rdx
    r10 = t79;

    // 0x180a7d170: imul r8, r10
    r8 = t80;

    // 0x180a7d174: sub r10, r15
    r10 = t81;

    // 0x180a7d177: sub r8, r15
    r8 = t82;

    // 0x180a7d17a: lea rdx, [r15 + rax]
    rdx = v5171;

    // 0x180a7d17e: sub r10, rax
    r10 = v5356;

    // 0x180a7d181: sub r8, rax
    r8 = v5364;

    // 0x180a7d184: mov r11, rbx
    r11 = v5099;

    // 0x180a7d18b: add rdx, r10
    rdx = v5372;

    // 0x180a7d18e: sub r8, r10
    r8 = v5382;

    // 0x180a7d195: add r8, rdx
    r8 = v5396;

    // 0x180a7d198: mov rax, qword ptr [rbp - 0x100]
    rax = v3560;

    // 0x180a7d1a6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2820;

    // 0x180a7d1ae: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4256;

    // 0x180a7d1b8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4526;

    // 0x180a7d1bf: sub r15, rdx
    r15 = v5443;

    // 0x180a7d1d0: mov r14, qword ptr [rbp - 0x50]
    r14 = v2673;

    // 0x180a7d1d4: mov rax, qword ptr [rbp - 0x18]
    rax = v4762;

    // 0x180a7d1ea: setne sil
    rsi = t83;

    // 0x180a7d1fc: mov rax, qword ptr [rbp - 0xb8]
    rax = v4541;

    // 0x180a7d203: sub r9, rax
    r9 = v5439;

    // 0x180a7d21c: add r8, rax
    r8 = v5525;

    // 0x180a7d21f: or sil, r10b
    rsi = t83;

    // 0x180a7d222: and sil, bl
    rsi = t84;

    // 0x180a7d225: sub rdi, r8
    rdi = v5521;

    // 0x180a7d228: mov rax, qword ptr [rbp - 0x10]
    rax = v4785;

    // 0x180a7d230: or rax, r11
    rax = v5390;

    // 0x180a7d237: or rsi, r13
    rsi = v5117;

    // 0x180a7d23a: or rsi, rax
    rsi = v5595;

    // 0x180a7d241: add rsi, rdx
    rsi = v5441;

    // 0x180a7d255: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2824;

    // 0x180a7d260: sub rdx, r8
    rdx = v5643;

    // 0x180a7d263: sub rax, r8
    rax = v5645;

    // 0x180a7d26a: sub rdx, rdi
    rdx = v5649;

    // 0x180a7d26d: sub rax, rdi
    rax = v5657;

    // 0x180a7d274: add rsi, rdx
    rsi = v5683;

    // 0x180a7d277: sub rax, rdx
    rax = v5675;

    // 0x180a7d27e: add rax, rsi
    rax = v5687;

    // 0x180a7d292: mov rbx, qword ptr [rbp - 0x28]
    rbx = v4496;

    // 0x180a7d299: mov r9, qword ptr [rbp - 0x48]
    r9 = v3851;

    // 0x180a7d2a1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4042;

    // 0x180a7d2a8: sub rcx, rax
    rcx = v5744;

    // 0x180a7d2b5: add rdx, rcx
    rdx = t85;

    // 0x180a7d2b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3971;

    // 0x180a7d2c0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4468;

    // 0x180a7d2c7: add rax, rdi
    rax = v5770;

    // 0x180a7d2ca: add rax, rdx
    rax = v5772;

    // 0x180a7d2eb: add rsi, rdx
    rsi = v5800;

    // 0x180a7d31f: mov rax, qword ptr [rbp - 0x58]
    rax = v2876;

    // 0x180a7d33f: add rax, rdi
    rax = v5884;

    // 0x180a7d342: imul rax, r12
    rax = v5886;

    // 0x180a7d35a: sub rdi, rdx
    rdi = v5898;

    // 0x180a7d35d: mov rsi, rcx
    rsi = v5764;

    // 0x180a7d364: sub rdi, rsi
    rdi = v5920;

    // 0x180a7d367: mov r10, rsi
    r10 = v5930;

    // 0x180a7d37b: sub rdi, rsi
    rdi = v5934;

    // 0x180a7d37e: mov r9, rdi
    r9 = v5958;

    // 0x180a7d392: add r8, rbx
    r8 = v5728;

    // 0x180a7d398: add r8, rdx
    r8 = v5990;

    // 0x180a7d39b: add r8, r10
    r8 = v5998;

    // 0x180a7d39e: add r8, rsi
    r8 = v6006;

    // 0x180a7d3a1: add r8, rdi
    r8 = v6014;

    // 0x180a7d3b5: mov r12, r14
    r12 = v5469;

    // 0x180a7d3bf: pop rbp
    rbp = v2057;

    // 0x1803da793: mov rsp, r12
    rsp = v6048;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v4879;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5123;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5416;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5622;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5707;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18000fc45: mov r8, rcx
    r8 = v6090;

    // 0x18000fc52: mov r10, rdx
    r10 = v6092;

    // 0x18000fc55: imul r10, r9
    r10 = t86;

    // 0x18000fc59: mov rax, r10
    rax = v6196;

    // 0x18000fc5c: shr rax, 0x20
    rax = t87;

    // 0x18000fc60: mov rcx, r10
    rcx = v6196;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t88;

    // 0x18000fc67: shr rax, cl
    rax = t89;

    // 0x18000fc6a: xor rax, r10
    rax = t90;

    // 0x18000fc6d: imul rax, r9
    rax = t91;

    // 0x18000fc71: xor rax, rdx
    rax = t92;

    // 0x18000fc7e: imul rdx, rax
    rdx = t93;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t94;

    // 0x18000fc99: imul rdx, rax
    rdx = t95;

    // 0x18000fca7: xor r10, rdx
    r10 = t96;

    // 0x18000fcb4: imul rdx, rax
    rdx = t97;

    // 0x18000fcc2: xor r11, rdx
    r11 = t98;

    // 0x18000fccf: imul rdx, rax
    rdx = t99;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t100;

    // 0x18000fce0: mov r9, rcx
    r9 = v6251;

    // 0x18000fce8: mov rax, r9
    rax = v6303;

    // 0x18000fceb: mul r8
    rax = t101;
    rdx = t102;

    // 0x18000fcee: div r11
    rax = t103;
    rdx = t104;

    // 0x18000fcf3: mov r9, rdx
    r9 = v6321;

    // 0x18000fcfa: mov rax, r8
    rax = v6190;

    // 0x18000fcfd: mul r8
    rax = t105;
    rdx = t106;

    // 0x18000fd04: add rdx, rdi
    rdx = v6336;

    // 0x18000fd07: mov rbx, r10
    rbx = v6266;

    // 0x18000fd0a: shr rbx, cl
    rbx = t107;

    // 0x18000fd0d: add rdx, rdi
    rdx = v6344;

    // 0x18000fd10: div r11
    rax = t108;
    rdx = t109;

    // 0x18000fd13: mov r8, rdx
    r8 = v6370;

    // 0x18000fd19: mov r10, rbx
    r10 = v6354;

    // 0x18000fd1e: mov rax, r9
    rax = v6330;

    // 0x18000fd21: pop rbx
    rbx = v6110;

    // 0x18000fd22: pop rdi
    rdi = v6076;

    // 0x18000fd23: pop rsi
    rsi = v6118;

    // 0x18039013d: pop rax
    rax = t110;

    // 0x180390143: pop rax
    rax = v6385;

    // 0x18039025e: pop rbx
    rbx = v6387;

    // 0x18039025f: pop rax
    rax = v6462;

    // 0x1803901b4: pop rax
    rax = v6589;

    // 0x1801bca84: mov rax, qword ptr [r12]
    rax = v7016;

    // 0x180b816cd: mov rbp, rsp
    rbp = v7109;

    // 0x180b816d7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v6737;

    // 0x180b816df: mov r14, qword ptr [r12 + 0x198]
    r14 = v7070;

    // 0x180b81719: mov r13, rsi
    r13 = v7180;

    // 0x180b81734: mov r10, rdx
    r10 = v7161;

    // 0x180b81741: mov rdx, rdi
    rdx = v7211;

    // 0x180b81747: mov rsi, rdx
    rsi = v7215;

    // 0x180b8175a: imul r8, rax
    r8 = v7235;

    // 0x180b81793: mov rsi, rdx
    rsi = v7215;

    // 0x180b817a6: imul r8, rax
    r8 = v7325;

    // 0x180b817c1: mov rsi, rdx
    rsi = v7215;

    // 0x180b817d4: imul r8, rax
    r8 = v7385;

    // 0x180b817ef: mov rsi, rdx
    rsi = v7215;

    // 0x180b81802: imul r8, rax
    r8 = v7445;

    // 0x180b8181d: mov rsi, rdx
    rsi = v7215;

    // 0x180b81830: imul r8, rax
    r8 = v7505;

    // 0x180b8185b: imul rsi, rax
    rsi = v7563;

    // 0x180b818a1: mov rsi, rdx
    rsi = v7658;

    // 0x180b818a4: mov rbx, qword ptr [r12 + 0x50]
    rbx = v6573;

    // 0x180b818ac: mov rdx, rdi
    rdx = v7664;

    // 0x180b818bf: mov rdx, rax
    rdx = v7684;

    // 0x180b818c2: imul rdx, rsi
    rdx = v7692;

    // 0x180b818c6: mov r11, rsi
    r11 = v7660;

    // 0x180b818f8: imul r8, r13
    r8 = v7743;

    // 0x180b81902: imul rax, r10
    rax = v7779;

    // 0x180b8191a: mov rdx, rdi
    rdx = v7664;

    // 0x180b8192d: mov rdx, rax
    rdx = v7839;

    // 0x180b81930: imul rdx, r11
    rdx = v7847;

    // 0x180b81934: mov r15, r11
    r15 = v7698;

    // 0x180b8196e: imul r11, r13
    r11 = v7890;

    // 0x180b81978: imul rax, r10
    rax = v7948;

    // 0x180b819ae: mov r11, qword ptr [r12 + 0xf8]
    r11 = v6112;

    // 0x180b819d4: imul r8, r15
    r8 = v8049;

    // 0x180b819f1: imul rcx, r13
    rcx = v8096;

    // 0x180b81a0b: imul rdx, r10
    rdx = v8134;

    // 0x180b81a12: mov rcx, qword ptr [r12 + 8]
    rcx = v6390;

    // 0x180b81a21: mov rax, rcx
    rax = v8170;

    // 0x180b81a24: mov rsi, rcx
    rsi = v8170;

    // 0x180b81a27: xor rax, rdi
    rax = t111;

    // 0x180b81a2a: imul rax, rdi
    rax = t112;

    // 0x180b81a2e: mov rcx, rax
    rcx = v8185;

    // 0x180b81a31: shr rcx, 0x3c
    rcx = t113;

    // 0x180b81a35: mov rdx, rax
    rdx = v8185;

    // 0x180b81a38: shr rdx, 0x20
    rdx = t114;

    // 0x180b81a3c: shr rdx, cl
    rdx = t115;

    // 0x180b81a3f: xor rdx, rax
    rdx = t116;

    // 0x180b81a4c: mov r14, r12
    r14 = v7012;

    // 0x180b81a4f: mov r12, rsi
    r12 = v8176;

    // 0x180b81a52: xor r12, r11
    r12 = t117;

    // 0x180b81a55: imul r12, r11
    r12 = t118;

    // 0x180b81a59: mov rcx, r12
    rcx = v8234;

    // 0x180b81a5c: shr rcx, 0x3c
    rcx = t119;

    // 0x180b81a60: mov rax, r12
    rax = v8234;

    // 0x180b81a63: shr rax, 0x20
    rax = t120;

    // 0x180b81a67: shr rax, cl
    rax = t121;

    // 0x180b81a6a: imul rdx, rdi
    rdx = t122;

    // 0x180b81a6e: xor rax, r12
    rax = t123;

    // 0x180b81a71: imul rax, r11
    rax = t124;

    // 0x180b81a75: xor rdx, rax
    rdx = t125;

    // 0x180b81a82: mov rbx, rsi
    rbx = v8176;

    // 0x180b81a85: xor rbx, rdi
    rbx = t126;

    // 0x180b81a88: imul rbx, rdi
    rbx = t127;

    // 0x180b81a8c: mov rcx, rbx
    rcx = v8296;

    // 0x180b81a8f: shr rcx, 0x3c
    rcx = t128;

    // 0x180b81a93: mov r12, rbx
    r12 = v8296;

    // 0x180b81a96: shr r12, 0x20
    r12 = t129;

    // 0x180b81a9a: shr r12, cl
    r12 = t130;

    // 0x180b81aa7: add r13, rdx
    r13 = t131;

    // 0x180b81aaa: xor r12, rbx
    r12 = t132;

    // 0x180b81aad: imul r12, rdi
    r12 = t133;

    // 0x180b81ab1: xor r12, rax
    r12 = t134;

    // 0x180b81abe: xor rdi, r12
    rdi = t135;

    // 0x180b81acb: mov rbx, rsi
    rbx = v8176;

    // 0x180b81ad5: xor rbx, rdx
    rbx = t136;

    // 0x180b81ad8: imul rbx, rdx
    rbx = t137;

    // 0x180b81adc: mov rcx, rbx
    rcx = v8384;

    // 0x180b81adf: shr rcx, 0x3c
    rcx = t138;

    // 0x180b81ae3: mov r12, rbx
    r12 = v8384;

    // 0x180b81ae6: shr r12, 0x20
    r12 = t139;

    // 0x180b81aea: shr r12, cl
    r12 = t140;

    // 0x180b81aed: xor r12, rbx
    r12 = t141;

    // 0x180b81af0: imul r12, rdx
    r12 = t142;

    // 0x180b81af4: xor r12, rax
    r12 = t143;

    // 0x180b81b01: xor rcx, r12
    rcx = t144;

    // 0x180b81b06: or rcx, rdi
    rcx = t145;

    // 0x180b81b09: sete dl
    rdx = t146;

    // 0x180b81b16: mov rbx, rsi
    rbx = v8176;

    // 0x180b81b19: xor rbx, rdi
    rbx = t147;

    // 0x180b81b1c: imul rbx, rdi
    rbx = t148;

    // 0x180b81b20: mov rcx, rbx
    rcx = v8467;

    // 0x180b81b23: shr rcx, 0x3c
    rcx = t149;

    // 0x180b81b27: mov r12, rbx
    r12 = v8467;

    // 0x180b81b2a: shr r12, 0x20
    r12 = t150;

    // 0x180b81b2e: shr r12, cl
    r12 = t151;

    // 0x180b81b31: xor r12, rbx
    r12 = t152;

    // 0x180b81b34: imul r12, rdi
    r12 = t153;

    // 0x180b81b38: xor r12, rax
    r12 = t154;

    // 0x180b81b4d: sete dil
    rdi = t155;

    // 0x180b81b51: and edi, edx
    rdi = t156;

    // 0x180b81b5a: mov r11, qword ptr [r14 + 0x170]
    r11 = v6750;

    // 0x180b81b6b: mov r12, r11
    r12 = v8547;

    // 0x180b81b6e: xor r12, r10
    r12 = t157;

    // 0x180b81b71: imul r12, r10
    r12 = t158;

    // 0x180b81b75: mov rcx, r12
    rcx = v8560;

    // 0x180b81b78: shr rcx, 0x3c
    rcx = t159;

    // 0x180b81b7c: mov rax, r12
    rax = v8560;

    // 0x180b81b7f: shr rax, 0x20
    rax = t160;

    // 0x180b81b83: shr rax, cl
    rax = t161;

    // 0x180b81b90: mov rdx, r11
    rdx = v8547;

    // 0x180b81b93: xor rdx, rbx
    rdx = t162;

    // 0x180b81b96: imul rdx, rbx
    rdx = t163;

    // 0x180b81b9a: mov rcx, rdx
    rcx = v8600;

    // 0x180b81b9d: shr rcx, 0x3c
    rcx = t164;

    // 0x180b81ba1: mov rsi, rdx
    rsi = v8600;

    // 0x180b81ba4: shr rsi, 0x20
    rsi = t165;

    // 0x180b81ba8: shr rsi, cl
    rsi = t166;

    // 0x180b81bab: xor rax, r12
    rax = t167;

    // 0x180b81bae: imul rax, r10
    rax = t168;

    // 0x180b81bb2: xor rsi, rdx
    rsi = t169;

    // 0x180b81bb5: imul rsi, rbx
    rsi = t170;

    // 0x180b81bb9: imul r13, rdi
    r13 = t171;

    // 0x180b81bbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7133;

    // 0x180b81bd5: sub rdi, r13
    rdi = t172;

    // 0x180b81bd8: imul rdi, rcx
    rdi = v8677;

    // 0x180b81bdc: xor rax, rsi
    rax = t173;

    // 0x180b81beb: xor r12, rax
    r12 = t174;

    // 0x180b81bee: setne cl
    rcx = t175;

    // 0x180b81c02: mov rdx, r11
    rdx = v8547;

    // 0x180b81c05: xor rdx, rax
    rdx = t176;

    // 0x180b81c08: imul rdx, rax
    rdx = t177;

    // 0x180b81c0c: mov rcx, rdx
    rcx = v8736;

    // 0x180b81c0f: shr rcx, 0x3c
    rcx = t178;

    // 0x180b81c13: mov rbx, rdx
    rbx = v8736;

    // 0x180b81c16: shr rbx, 0x20
    rbx = t179;

    // 0x180b81c1a: shr rbx, cl
    rbx = t180;

    // 0x180b81c24: mov r10, qword ptr [r14]
    r10 = v7049;

    // 0x180b81c2e: mov r10, qword ptr [r14 + 0x38]
    r10 = v6372;

    // 0x180b81c39: mov r10, qword ptr [r14 + 0x78]
    r10 = v6251;

    // 0x180b81c41: mov r10, qword ptr [r14 + 0x80]
    r10 = v6370;

    // 0x180b81c4f: mov r10, qword ptr [r14 + 0xb8]
    r10 = v6102;

    // 0x180b81c5d: mov r10, qword ptr [r14 + 0xf0]
    r10 = v6586;

    // 0x180b81c68: mov r10, qword ptr [r14 + 0x120]
    r10 = v6393;

    // 0x180b81c73: mov r10, qword ptr [r14 + 0x138]
    r10 = v6122;

    // 0x180b81c81: mov r10, qword ptr [r14 + 0x178]
    r10 = v6132;

    // 0x180b81c99: mov r10, qword ptr [rbp - 8]
    r10 = v7255;

    // 0x180b81c9d: mov r14, qword ptr [rbp - 0x30]
    r14 = v7285;

    // 0x180b81ca5: xor rbx, rdx
    rbx = t181;

    // 0x180b81ca8: imul rbx, rax
    rbx = t182;

    // 0x180b81cac: xor rbx, rsi
    rbx = t183;

    // 0x180b81cbb: xor rax, rbx
    rax = t184;

    // 0x180b81cbe: setne cl
    rcx = t185;

    // 0x180b81cc8: or rax, r12
    rax = t186;

    // 0x180b81ccb: sete al
    rax = t187;

    // 0x180b81cdf: mov rbx, r11
    rbx = v8547;

    // 0x180b81ce2: xor rbx, rdx
    rbx = t188;

    // 0x180b81ce5: imul rbx, rdx
    rbx = t189;

    // 0x180b81ce9: mov rcx, rbx
    rcx = v8988;

    // 0x180b81cec: shr rcx, 0x3c
    rcx = t190;

    // 0x180b81cf0: mov r12, rbx
    r12 = v8988;

    // 0x180b81cf3: shr r12, 0x20
    r12 = t191;

    // 0x180b81cf7: shr r12, cl
    r12 = t192;

    // 0x180b81cfa: xor r12, rbx
    r12 = t193;

    // 0x180b81cfd: imul r12, rdx
    r12 = t194;

    // 0x180b81d01: and r15b, al
    r15 = t195;

    // 0x180b81d04: xor r12, rsi
    r12 = t196;

    // 0x180b81d20: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7345;

    // 0x180b81d24: mov rax, qword ptr [rax + rdx]
    rax = v8897;

    // 0x180b81d39: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7405;

    // 0x180b81d3d: mov rax, qword ptr [rax + rdx]
    rax = v8897;

    // 0x180b81d52: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7465;

    // 0x180b81d56: mov rax, qword ptr [rax + rdx]
    rax = v8897;

    // 0x180b81d68: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7525;

    // 0x180b81d6c: mov rax, qword ptr [rax + rdx]
    rax = v8897;

    // 0x180b81d81: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7583;

    // 0x180b81d85: mov rax, qword ptr [rax + rdx]
    rax = v8897;

    // 0x180b81d9a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7799;

    // 0x180b81d9e: mov rax, qword ptr [rax + rdx]
    rax = v8897;

    // 0x180b81db0: mov rax, qword ptr [rax + r9]
    rax = v8897;

    // 0x180b81dc2: mov r9, qword ptr [rax + r8]
    r9 = v8897;

    // 0x180b81dc6: setne cl
    rcx = t197;

    // 0x180b81dd2: sete cl
    rcx = t198;

    // 0x180b81dd5: movzx eax, r15b
    rax = t199;

    // 0x180b81dd9: and ecx, eax
    rcx = t200;

    // 0x180b81ddb: mov r10, rcx
    r10 = v9202;

    // 0x180b81dec: xor r11, rax
    r11 = t201;

    // 0x180b81def: imul r11, rax
    r11 = t202;

    // 0x180b81df3: mov rcx, r11
    rcx = v9231;

    // 0x180b81df6: shr rcx, 0x3c
    rcx = t203;

    // 0x180b81dfa: mov r8, r11
    r8 = v9231;

    // 0x180b81dfd: shr r8, 0x20
    r8 = t204;

    // 0x180b81e01: shr r8, cl
    r8 = t205;

    // 0x180b81e04: xor r8, r11
    r8 = t206;

    // 0x180b81e07: imul r8, rax
    r8 = t207;

    // 0x180b81e0b: xor r8, rsi
    r8 = t208;

    // 0x180b81e12: add rdi, r13
    rdi = t209;

    // 0x180b81e15: mov rax, r8
    rax = v9271;

    // 0x180b81e18: sub rax, rdi
    rax = t210;

    // 0x180b81e25: add rsi, rax
    rsi = t211;

    // 0x180b81e28: imul rsi, r10
    rsi = t212;

    // 0x180b81e36: mov r8, r9
    r8 = v9178;

    // 0x180b81e40: mov rcx, r8
    rcx = v9332;

    // 0x180b81e47: mov rdx, r8
    rdx = v9332;

    // 0x180b81e51: add rsi, rdi
    rsi = t213;

    // 0x180b81e65: mov r8, r9
    r8 = v9178;

    // 0x180b81e6f: mov rcx, r8
    rcx = v9391;

    // 0x180b81e76: mov rax, r8
    rax = v9391;

    // 0x180b81e97: mov r10, rcx
    r10 = v9440;

    // 0x180b81eab: mov rdi, r9
    rdi = v9178;

    // 0x180b81eae: mov r11, r9
    r11 = v9178;

    // 0x180b81eb8: mov rcx, rdi
    rcx = v9473;

    // 0x180b81ebf: mov r8, rdi
    r8 = v9473;

    // 0x180b81ee7: mov r12, qword ptr [rbp - 0x18]
    r12 = v7133;

    // 0x180b81eee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7182;

    // 0x180b81eff: sub rbx, rsi
    rbx = t214;

    // 0x180b81f06: imul rbx, r13
    rbx = v9555;

    // 0x180b81f0a: mov rcx, r10
    rcx = v9447;

    // 0x180b81f2b: mov rcx, r9
    rcx = v9607;

    // 0x180b81f32: mov r10, r9
    r10 = v9607;

    // 0x180b81f68: mov r8, rdi
    r8 = v9680;

    // 0x180b81f79: mov rdi, r11
    rdi = v9464;

    // 0x180b81f83: mov rcx, rdi
    rcx = v9711;

    // 0x180b81f8a: mov r9, rdi
    r9 = v9711;

    // 0x180b81fa2: mov rax, r9
    rax = v9751;

    // 0x180b81fa5: sub rax, rsi
    rax = t215;

    // 0x180b81fa8: sub rax, rbx
    rax = t216;

    // 0x180b81fb5: add r9, rax
    r9 = t217;

    // 0x180b81fbc: lea rax, [rbx + r9]
    rax = v9565;

    // 0x180b81fc0: add rax, rsi
    rax = t218;

    // 0x180b81fcd: mov r14, qword ptr [rbp - 0x28]
    r14 = v8854;

    // 0x180b81fd1: mov r10, r14
    r10 = v9813;

    // 0x180b81fd4: xor r10, rdi
    r10 = v9811;

    // 0x180b81fdb: mov rcx, r10
    rcx = v9824;

    // 0x180b81fe2: mov r11, r10
    r11 = v9824;

    // 0x180b81ff6: sub r8, rax
    r8 = t219;

    // 0x180b8200a: mov rdi, r14
    rdi = v9813;

    // 0x180b8200d: xor rdi, rax
    rdi = v9874;

    // 0x180b82014: mov rcx, rdi
    rcx = v9885;

    // 0x180b8201b: mov r10, rdi
    r10 = v9885;

    // 0x180b82046: mov r10, r14
    r10 = v9813;

    // 0x180b82049: xor r10, rdi
    r10 = v9941;

    // 0x180b82050: mov rcx, r10
    rcx = v9952;

    // 0x180b82057: mov r15, r10
    r15 = v9952;

    // 0x180b8207b: mov r15, qword ptr [rbp - 0x20]
    r15 = v7207;

    // 0x180b82086: imul r8, r10
    r8 = v9855;

    // 0x180b8209d: mov rax, r14
    rax = v9813;

    // 0x180b820a0: xor rax, rdi
    rax = v10041;

    // 0x180b820a7: mov rcx, rax
    rcx = v10052;

    // 0x180b820ae: mov r15, rax
    r15 = v10052;

    // 0x180b820e0: xor r14, rax
    r14 = v10118;

    // 0x180b820e7: mov rcx, r14
    rcx = v10127;

    // 0x180b820ee: mov r15, r14
    r15 = v10127;

    // 0x180b82108: sub r15, rsi
    r15 = t220;

    // 0x180b8210b: sub r15, rbx
    r15 = t221;

    // 0x180b8210e: sub r15, r8
    r15 = t222;

    // 0x180b82111: sub r15, r9
    r15 = v10199;

    // 0x180b8211e: add rax, r15
    rax = t223;

    // 0x180b82121: add rsi, qword ptr [rbp - 0xd0]
    rsi = t224;

    // 0x180b82128: add rsi, rbx
    rsi = t225;

    // 0x180b8212b: add rsi, r9
    rsi = v10233;

    // 0x180b8212e: add rsi, r8
    rsi = t226;

    // 0x180b8213b: add rcx, rsi
    rcx = t227;

    // 0x180b82142: add rcx, rax
    rcx = v10259;

    // 0x180b82149: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9202;

    // 0x180b8214d: mov rcx, rdx
    rcx = v10290;

    // 0x180b82150: mov r14, qword ptr [rbp - 0xf8]
    r14 = v8176;

    // 0x180b82157: imul rcx, r14
    rcx = t228;

    // 0x180b82165: imul rax, rcx
    rax = t229;

    // 0x180b82173: imul rsi, rcx
    rsi = t230;

    // 0x180b82177: or r12, r10
    r12 = v10019;

    // 0x180b8217a: add rax, r14
    rax = t231;

    // 0x180b8217d: or r13, qword ptr [rbp - 0x38]
    r13 = v9563;

    // 0x180b82181: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9097;

    // 0x180b82185: sub rcx, r14
    rcx = t232;

    // 0x180b82188: add rcx, rsi
    rcx = t233;

    // 0x180b8218b: imul rcx, r13
    rcx = v10344;

    // 0x180b8218f: mov r8, r13
    r8 = v10327;

    // 0x180b82196: add rax, rcx
    rax = t234;

    // 0x180b82199: sub rsi, rcx
    rsi = t235;

    // 0x180b8219c: imul rsi, r12
    rsi = v10377;

    // 0x180b821a0: add rsi, rax
    rsi = t236;

    // 0x180b821b8: mov r15, qword ptr [rbp - 0x98]
    r15 = v8828;

    // 0x180b821bf: sub rax, r15
    rax = t237;

    // 0x180b821cc: add rcx, rax
    rcx = t238;

    // 0x180b821cf: mov rax, rdx
    rax = v10290;

    // 0x180b821d2: mov r13, qword ptr [rbp - 0xb8]
    r13 = v8657;

    // 0x180b821d9: or rax, r13
    rax = t239;

    // 0x180b821e0: imul rcx, rax
    rcx = t240;

    // 0x180b821e7: mov rax, qword ptr [rbp - 0xa0]
    rax = v8789;

    // 0x180b821ee: sub rax, r15
    rax = t241;

    // 0x180b821f1: sub rax, rcx
    rax = t242;

    // 0x180b821f4: add rcx, r15
    rcx = t243;

    // 0x180b821f7: imul rax, r8
    rax = v10480;

    // 0x180b821fb: add rax, rcx
    rax = t244;

    // 0x180b8220a: mov edi, r14d
    rdi = t245;

    // 0x180b8220d: and edi, edx
    rdi = t246;

    // 0x180b8220f: mov eax, r14d
    rax = t247;

    // 0x180b82212: and eax, 0x1cdb8e82
    rax = t248;

    // 0x180b82217: add eax, eax
    rax = t249;

    // 0x180b82219: lea ebx, [r14 + 0x5cdb8e82]
    rbx = t250;

    // 0x180b82220: and ebx, edx
    rbx = t251;

    // 0x180b82222: neg eax
    rax = t252;

    // 0x180b82224: add eax, r14d
    rax = t253;

    // 0x180b82227: add eax, 0x5cdb8e82
    rax = t254;

    // 0x180b8222c: and eax, edx
    rax = t255;

    // 0x180b8222e: mov rcx, r14
    rcx = v10294;

    // 0x180b82231: shr rcx, 0x1f
    rcx = t256;

    // 0x180b82235: mov esi, ecx
    rsi = t257;

    // 0x180b82237: and esi, edx
    rsi = t258;

    // 0x180b82239: mov r10, r14
    r10 = v10294;

    // 0x180b8223c: shr r10, 0x1e
    r10 = t259;

    // 0x180b82240: and r10d, 0x45950ae1
    r10 = t260;

    // 0x180b8224c: seta r9b
    r9 = t261;

    // 0x180b82252: adc ecx, 0x22ca8570
    rcx = t262;

    // 0x180b82258: mov r11d, ecx
    r11 = t262;

    // 0x180b8225b: sub r11d, r10d
    r11 = t263;

    // 0x180b8225e: sub r11d, r9d
    r11 = t264;

    // 0x180b82261: mov edi, r11d
    rdi = t264;

    // 0x180b82264: shl r11, 0x1f
    r11 = t265;

    // 0x180b82268: or rax, r11
    rax = t266;

    // 0x180b8226b: and edi, edx
    rdi = t267;

    // 0x180b8226d: and ecx, edx
    rcx = t268;

    // 0x180b8226f: mov r11, r14
    r11 = v10294;

    // 0x180b82272: mov rdx, r14
    rdx = v10294;

    // 0x180b82275: shr rdx, 0x3e
    rdx = t269;

    // 0x180b82279: shr r11, 0x3d
    r11 = t270;

    // 0x180b8227d: and r11b, 2
    r11 = t271;

    // 0x180b82281: add r10d, r9d
    r10 = t272;

    // 0x180b82284: neg r10d
    r10 = t273;

    // 0x180b8228e: sete bl
    rbx = t274;

    // 0x180b82291: and r9b, bl
    r9 = t275;

    // 0x180b82296: seta bl
    rbx = t276;

    // 0x180b82299: or bl, r9b
    rbx = t277;

    // 0x180b8229c: or bl, r11b
    rbx = t278;

    // 0x180b822a1: adc dl, 0
    rdx = t279;

    // 0x180b822ae: and rcx, rax
    rcx = t280;

    // 0x180b822b1: sub dl, bl
    rdx = t281;

    // 0x180b822b3: inc dl
    rdx = t282;

    // 0x180b822b5: movzx eax, dl
    rax = t283;

    // 0x180b822b8: shl rax, 0x3e
    rax = t284;

    // 0x180b822bc: or rcx, rax
    rcx = t285;

    // 0x180b822c9: imul rax, rcx
    rax = t286;

    // 0x180b822cd: mov rdx, qword ptr [rbp - 8]
    rdx = v9148;

    // 0x180b822d1: sub rcx, rdx
    rcx = t287;

    // 0x180b822d4: mov rdi, r13
    rdi = v10439;

    // 0x180b822d7: imul rcx, r13
    rcx = v10870;

    // 0x180b822db: add rcx, rdx
    rcx = t288;

    // 0x180b822de: sub rax, rcx
    rax = t289;

    // 0x180b822e1: mov r10, qword ptr [rbp - 0x10]
    r10 = v9202;

    // 0x180b822e5: imul rax, r10
    rax = t290;

    // 0x180b822e9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8802;

    // 0x180b822ed: sub rdx, rcx
    rdx = t291;

    // 0x180b822f0: mov esi, dword ptr [rbp - 0xc8]
    rsi = t292;

    // 0x180b822f6: sub rsi, rcx
    rsi = t293;

    // 0x180b822f9: add rcx, rax
    rcx = t294;

    // 0x180b822fc: sub rdx, rax
    rdx = t295;

    // 0x180b822ff: sub rsi, rax
    rsi = t296;

    // 0x180b82302: mov rax, rdx
    rax = v10935;

    // 0x180b82305: mov r13, qword ptr [rbp - 0x20]
    r13 = v10327;

    // 0x180b82309: imul rax, r13
    rax = v10951;

    // 0x180b8230d: add rcx, rax
    rcx = t297;

    // 0x180b82310: sub rsi, rax
    rsi = t298;

    // 0x180b82313: imul rsi, r12
    rsi = v10967;

    // 0x180b82317: add rsi, rcx
    rsi = t299;

    // 0x180b8231e: mov rax, qword ptr [rbp - 0xa8]
    rax = v8815;

    // 0x180b82325: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9178;

    // 0x180b82329: sub rax, rcx
    rax = t300;

    // 0x180b8232c: imul rax, r8
    rax = v11002;

    // 0x180b82330: mov rsi, rax
    rsi = v11010;

    // 0x180b82333: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9656;

    // 0x180b82341: mov r9, qword ptr [rbp - 0x18]
    r9 = v7133;

    // 0x180b8234a: add rsi, rcx
    rsi = t301;

    // 0x180b82354: mov r14, qword ptr [rbp - 0x50]
    r14 = v9163;

    // 0x180b82358: sub r15, r14
    r15 = t302;

    // 0x180b8235b: mov bl, byte ptr [rbp - 0x88]
    rbx = t303;

    // 0x180b8236d: mov rdx, r10
    rdx = v10900;

    // 0x180b82370: mov r8, r10
    r8 = v10900;

    // 0x180b82373: mov r10, qword ptr [rbp - 0x60]
    r10 = v8841;

    // 0x180b82377: imul rdx, r10
    rdx = t304;

    // 0x180b82385: imul rsi, rdx
    rsi = t305;

    // 0x180b82389: add rsi, r10
    rsi = t306;

    // 0x180b8238c: mov r11, qword ptr [rbp - 0x108]
    r11 = v9063;

    // 0x180b82393: sub r11, r10
    r11 = t307;

    // 0x180b823a0: imul r10, rdx
    r10 = t308;

    // 0x180b823a4: add r11, r10
    r11 = t309;

    // 0x180b823a7: imul r11, r13
    r11 = v11118;

    // 0x180b823ab: add rsi, r11
    rsi = t310;

    // 0x180b823ae: sub r10, r11
    r10 = t311;

    // 0x180b823b1: imul r10, r12
    r10 = v11138;

    // 0x180b823b5: add r10, rsi
    r10 = t312;

    // 0x180b823c3: or rax, r12
    rax = v10312;

    // 0x180b823c6: mov rbx, r12
    rbx = v10312;

    // 0x180b823c9: mov rcx, r15
    rcx = v11052;

    // 0x180b823cc: imul rcx, rax
    rcx = v11194;

    // 0x180b823d0: mov rsi, r14
    rsi = v11050;

    // 0x180b823d3: add rcx, r14
    rcx = t313;

    // 0x180b823e7: mov r12, qword ptr [rbp - 0x80]
    r12 = v8026;

    // 0x180b823f2: mov rdx, r12
    rdx = v11229;

    // 0x180b823f5: imul rdx, rdi
    rdx = v11237;

    // 0x180b823ff: imul rcx, r8
    rcx = t314;

    // 0x180b82403: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9131;

    // 0x180b8240d: add rsi, rcx
    rsi = t315;

    // 0x180b82410: sub rdi, rcx
    rdi = t316;

    // 0x180b82413: add rcx, rdx
    rcx = t317;

    // 0x180b82416: sub r12, rcx
    r12 = t318;

    // 0x180b82419: imul rdi, r13
    rdi = v11281;

    // 0x180b8241d: add rsi, rdi
    rsi = t319;

    // 0x180b82420: sub r12, rdi
    r12 = t320;

    // 0x180b8242a: imul r12, rbx
    r12 = v11317;

    // 0x180b8242e: add r12, rsi
    r12 = t321;

    // 0x180b82431: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8854;

    // 0x180b82435: mov rdx, rdi
    rdx = v11348;

    // 0x180b82438: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9114;

    // 0x180b82442: imul rdx, rax
    rdx = v11354;

    // 0x180b82450: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8867;

    // 0x180b82457: imul r8, rdx
    r8 = t322;

    // 0x180b82465: imul rcx, r8
    rcx = t323;

    // 0x180b82469: add rcx, rdx
    rcx = t324;

    // 0x180b8246c: mov rsi, qword ptr [rbp - 8]
    rsi = v9148;

    // 0x180b82470: sub rsi, rdx
    rsi = t325;

    // 0x180b8247d: imul rdx, r8
    rdx = t326;

    // 0x180b82481: add rsi, rdx
    rsi = t327;

    // 0x180b82484: imul rsi, r13
    rsi = v11421;

    // 0x180b82488: add rcx, rsi
    rcx = t328;

    // 0x180b8248b: sub rdx, rsi
    rdx = t329;

    // 0x180b8248e: imul rdx, rbx
    rdx = v11441;

    // 0x180b82492: add rdx, rcx
    rdx = t330;

    // 0x180b82499: mov rax, qword ptr [rbp - 0x128]
    rax = v8944;

    // 0x180b824a0: or rax, qword ptr [rbp - 0x90]
    rax = v11472;

    // 0x180b824a7: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9180;

    // 0x180b824ab: or rcx, rax
    rcx = t331;

    // 0x180b824ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8712;

    // 0x180b824b5: or rsi, rcx
    rsi = t332;

    // 0x180b824c6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8547;

    // 0x180b824cd: imul rcx, rdx
    rcx = t333;

    // 0x180b824d1: or rsi, r13
    rsi = t334;

    // 0x180b824d4: imul rsi, rdx
    rsi = t335;

    // 0x180b824e6: imul r8, rsi
    r8 = t336;

    // 0x180b824ea: add r8, rcx
    r8 = t337;

    // 0x180b824f4: imul rsi, rax
    rsi = t338;

    // 0x180b8250c: mov rsi, rdx
    rsi = v11503;

    // 0x180b8250f: mov rcx, rdx
    rcx = v11503;

    // 0x180b82512: shl rcx, 0x20
    rcx = t339;

    // 0x180b82516: or rax, rcx
    rax = v11583;

    // 0x180b82519: lea rdx, [rax + rdi]
    rdx = v11590;

    // 0x180b82520: mov rcx, rdx
    rcx = v11597;

    // 0x180b82523: sub rdx, rax
    rdx = v11597;

    // 0x180b82526: imul r10, rsi
    r10 = t340;

    // 0x180b8252e: mov r13, rsi
    r13 = v11579;

    // 0x180b8253b: mov rsi, rdi
    rsi = v11348;

    // 0x180b82541: and rcx, rax
    rcx = t341;

    // 0x180b82548: mov r8, rdi
    r8 = v11651;

    // 0x180b8254b: shr r13d, 1
    r13 = t342;

    // 0x180b8254e: mov edi, r13d
    rdi = t342;

    // 0x180b82557: adc r13d, r8d
    r13 = t343;

    // 0x180b8255a: and rdx, rax
    rdx = t344;

    // 0x180b82560: sbb r13d, edi
    r13 = t343;

    // 0x180b82563: mov rdi, r13
    rdi = v11709;

    // 0x180b82566: shl rdi, 0x21
    rdi = t345;

    // 0x180b8256a: or rdi, rdx
    rdi = t346;

    // 0x180b82572: mov r9, rdi
    r9 = v11726;

    // 0x180b82575: and r9, rdx
    r9 = t347;

    // 0x180b82578: shr rdi, 0x15
    rdi = t348;

    // 0x180b8257c: and rdi, rdx
    rdi = t349;

    // 0x180b8257f: imul rdx, r9, 0xb6ac0
    rdx = t350;

    // 0x180b82586: mov r8, rdx
    r8 = v11758;

    // 0x180b82589: shl r8, 0x15
    r8 = t351;

    // 0x180b8258d: imul rcx, r9, 0x18e353
    rcx = t352;

    // 0x180b82598: add r8, rcx
    r8 = t353;

    // 0x180b8259b: imul rsi, rdi, 0x18e353
    rsi = t354;

    // 0x180b825a2: mov r11, rsi
    r11 = v11794;

    // 0x180b825a5: shl r11, 0x15
    r11 = t355;

    // 0x180b825a9: add r11, r8
    r11 = t356;

    // 0x180b825b6: and r8, r10
    r8 = t357;

    // 0x180b825b9: and r10, r11
    r10 = t358;

    // 0x180b825bc: mov ebx, r11d
    rbx = t359;

    // 0x180b825bf: and ebx, 0x30460cb9
    rbx = t360;

    // 0x180b825c5: add rbx, rbx
    rbx = t361;

    // 0x180b825cd: add r11, rcx
    r11 = t362;

    // 0x180b825d0: mov r14, r11
    r14 = v11852;

    // 0x180b825d3: sub r11, rbx
    r11 = t363;

    // 0x180b825d6: and r14, rax
    r14 = t364;

    // 0x180b825d9: and r11, rax
    r11 = t365;

    // 0x180b825e2: seta r15b
    r15 = t366;

    // 0x180b825e6: mov rcx, r10
    rcx = v11824;

    // 0x180b825e9: shr rcx, 0x21
    rcx = t367;

    // 0x180b825ed: mov eax, r13d
    rax = t343;

    // 0x180b825f0: shr eax, 9
    rax = t368;

    // 0x180b825f3: and eax, 0x1fffff
    rax = t369;

    // 0x180b825f8: shr rdx, 0x15
    rdx = t370;

    // 0x180b825fc: shr rsi, 0x15
    rsi = t371;

    // 0x180b82600: shr r13d, 0x1e
    r13 = t372;

    // 0x180b82604: and r13d, 1
    r13 = t373;

    // 0x180b82608: imul ebx, r13d, 0x6a600000
    rbx = t374;

    // 0x180b82616: seta r13b
    r13 = t375;

    // 0x180b8261a: imul eax, eax, 0x5818e353
    rax = t376;

    // 0x180b82620: add eax, ebx
    rax = t377;

    // 0x180b82622: imul ebx, r9d, 0xffea0908
    rbx = t378;

    // 0x180b82629: add eax, ebx
    rax = t379;

    // 0x180b8262b: imul edi, edi, 0x210b6ac0
    rdi = t380;

    // 0x180b82631: add eax, edi
    rax = t381;

    // 0x180b82633: add edx, eax
    rdx = t382;

    // 0x180b82635: add esi, edx
    rsi = t383;

    // 0x180b8263a: adc r13d, esi
    r13 = t384;

    // 0x180b8263d: shr r10, 0x20
    r10 = t385;

    // 0x180b82641: mov eax, r13d
    rax = t384;

    // 0x180b82644: shl r13d, 0xa
    r13 = t386;

    // 0x180b82648: or r10d, r13d
    r10 = t387;

    // 0x180b8264b: and r10d, 0x1a749c4e
    r10 = t388;

    // 0x180b82652: or r10d, r15d
    r10 = t389;

    // 0x180b82655: shl eax, 9
    rax = t390;

    // 0x180b82660: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8223;

    // 0x180b82667: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10271;

    // 0x180b8266e: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10389;

    // 0x180b82679: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10500;

    // 0x180b82684: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10979;

    // 0x180b8268c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11031;

    // 0x180b8269a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v11202;

    // 0x180b826a8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11150;

    // 0x180b826ba: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11366;

    // 0x180b826c8: mov rsi, qword ptr [rbp - 8]
    rsi = v11453;

    // 0x180b826d3: mov r12, rdx
    r12 = v12116;

    // 0x180b826d6: adc ecx, eax
    rcx = t391;

    // 0x180b826d8: sub ecx, r10d
    rcx = t392;

    // 0x180b826db: add r11, qword ptr [rbp - 0x80]
    r11 = t393;

    // 0x180b826df: add ecx, 0xd3a4e27
    rcx = t394;

    // 0x180b826e5: shl rcx, 0x21
    rcx = t395;

    // 0x180b826e9: add r11, rcx
    r11 = t396;

    // 0x180b826ec: add r11, qword ptr [rbp - 0xb0]
    r11 = t397;

    // 0x180b826f3: mov r10, qword ptr [rbp - 0xd8]
    r10 = v11192;

    // 0x180b826fa: imul r11, r10
    r11 = v12298;

    // 0x180b826fe: add r11, qword ptr [rbp - 0x90]
    r11 = t398;

    // 0x180b8270c: mov eax, dword ptr [rbp - 0xc0]
    rax = t399;

    // 0x180b82712: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8880;

    // 0x180b82719: sub rcx, rax
    rcx = t400;

    // 0x180b8271c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10441;

    // 0x180b82720: imul rsi, rcx
    rsi = t401;

    // 0x180b82724: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9080;

    // 0x180b8272b: sub rdx, rax
    rdx = t402;

    // 0x180b8272e: add rax, rsi
    rax = t403;

    // 0x180b82731: sub rdx, rsi
    rdx = t404;

    // 0x180b82734: sub rcx, rsi
    rcx = t405;

    // 0x180b82737: mov r8, qword ptr [rbp - 0x20]
    r8 = v10327;

    // 0x180b8273b: imul rdx, r8
    rdx = v12368;

    // 0x180b8273f: add rax, rdx
    rax = t406;

    // 0x180b82742: sub rcx, rdx
    rcx = t407;

    // 0x180b82745: imul rcx, r10
    rcx = v12398;

    // 0x180b82749: add rcx, rax
    rcx = t408;

    // 0x180b82754: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8776;

    // 0x180b8275b: mov rax, qword ptr [rbp - 0x78]
    rax = v9271;

    // 0x180b8275f: add rax, rdx
    rax = t409;

    // 0x180b82762: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9178;

    // 0x180b82766: sub rcx, rax
    rcx = t410;

    // 0x180b82769: mov rsi, rax
    rsi = v12433;

    // 0x180b82776: add rax, rcx
    rax = t411;

    // 0x180b82783: add rcx, rsi
    rcx = t412;

    // 0x180b82786: imul rax, r8
    rax = v12455;

    // 0x180b8278a: add rcx, rax
    rcx = t413;

    // 0x180b827cb: mov r9, qword ptr [rbp - 0x148]
    r9 = v7662;

    // 0x180b827e2: add rcx, rax
    rcx = v12552;

    // 0x180b827f7: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8529;

    // 0x180b827fe: imul rax, rcx
    rax = t414;

    // 0x180b8280c: imul rdx, rcx
    rdx = t415;

    // 0x180b8281a: add rcx, rdx
    rcx = t416;

    // 0x180b8281d: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v12595;

    // 0x180b82825: sub rdx, rcx
    rdx = t417;

    // 0x180b82832: add rsi, rdx
    rsi = t418;

    // 0x180b82835: imul rsi, qword ptr [rbp - 0x10]
    rsi = t419;

    // 0x180b8283a: sub rdx, rsi
    rdx = t420;

    // 0x180b82847: add rdi, rdx
    rdi = t421;

    // 0x180b8284a: imul rdi, r8
    rdi = v12639;

    // 0x180b8284e: sub rdx, rdi
    rdx = t422;

    // 0x180b8285b: add r8, rdx
    r8 = t423;

    // 0x180b8285e: imul r8, r10
    r8 = v12661;

    // 0x180b82862: add rax, r9
    rax = t424;

    // 0x180b82865: add rax, rcx
    rax = t425;

    // 0x180b82868: add rax, rsi
    rax = t426;

    // 0x180b8286b: add rax, rdi
    rax = t427;

    // 0x180b8286e: add rax, r8
    rax = t428;

    // 0x180b8287b: add rcx, rax
    rcx = t429;

    // 0x180b8287e: add rcx, rbx
    rcx = t430;

    // 0x180b82888: pop rbp
    rbp = v6132;

    // 0x1803e333f: mov rsp, r12
    rsp = v12246;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12131;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12144;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12157;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12170;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6281;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6098;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12183;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6330;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12196;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11340;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12220;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12233;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12312;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12410;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6382;

    // 0x1803e334f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t438;
    *(uint8_t*)0x7fff001fee7e = t439;
    *(uint8_t*)0x7fff001fee7d = t440;
    *(uint8_t*)0x7fff001fee7c = t441;
    *(uint8_t*)0x7fff001fee7b = t442;
    *(uint8_t*)0x7fff001fee7a = t443;
    *(uint8_t*)0x7fff001fee79 = t444;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t445;
    *(uint8_t*)0x7fff001fee26 = t446;
    *(uint8_t*)0x7fff001fee25 = t447;
    *(uint8_t*)0x7fff001fee24 = t448;
    *(uint8_t*)0x7fff001fee23 = t449;
    *(uint8_t*)0x7fff001fee22 = t450;
    *(uint8_t*)0x7fff001fee21 = t451;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t452;
    *(uint8_t*)0x7fff001feebe = t453;
    *(uint8_t*)0x7fff001feebd = t454;
    *(uint8_t*)0x7fff001feebc = t455;
    *(uint8_t*)0x7fff001feebb = t456;
    *(uint8_t*)0x7fff001feeba = t457;
    *(uint8_t*)0x7fff001feeb9 = t458;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t459;
    *(uint8_t*)0x7fff001feec6 = t460;
    *(uint8_t*)0x7fff001feec5 = t461;
    *(uint8_t*)0x7fff001feec4 = t462;
    *(uint8_t*)0x7fff001feec3 = t463;
    *(uint8_t*)0x7fff001feec2 = t464;
    *(uint8_t*)0x7fff001feec1 = t465;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t466;
    *(uint8_t*)0x7fff001feee6 = t467;
    *(uint8_t*)0x7fff001feee5 = t468;
    *(uint8_t*)0x7fff001feee4 = t469;
    *(uint8_t*)0x7fff001feee3 = t470;
    *(uint8_t*)0x7fff001feee2 = t471;
    *(uint8_t*)0x7fff001feee1 = t472;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t473;
    *(uint8_t*)0x7fff001feefe = t474;
    *(uint8_t*)0x7fff001feefd = t475;
    *(uint8_t*)0x7fff001feefc = t476;
    *(uint8_t*)0x7fff001feefb = t477;
    *(uint8_t*)0x7fff001feefa = t478;
    *(uint8_t*)0x7fff001feef9 = t479;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t480;
    *(uint8_t*)0x7fff001fef0e = t481;
    *(uint8_t*)0x7fff001fef0d = t482;
    *(uint8_t*)0x7fff001fef0c = t483;
    *(uint8_t*)0x7fff001fef0b = t484;
    *(uint8_t*)0x7fff001fef0a = t485;
    *(uint8_t*)0x7fff001fef09 = t486;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t487;
    *(uint8_t*)0x7fff001fef36 = t488;
    *(uint8_t*)0x7fff001fef35 = t489;
    *(uint8_t*)0x7fff001fef34 = t490;
    *(uint8_t*)0x7fff001fef33 = t491;
    *(uint8_t*)0x7fff001fef32 = t492;
    *(uint8_t*)0x7fff001fef31 = t493;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t501;
    *(uint8_t*)0x7fff001fef7e = t502;
    *(uint8_t*)0x7fff001fef7d = t503;
    *(uint8_t*)0x7fff001fef7c = t504;
    *(uint8_t*)0x7fff001fef7b = t505;
    *(uint8_t*)0x7fff001fef7a = t506;
    *(uint8_t*)0x7fff001fef79 = t507;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t508;
    *(uint8_t*)0x7fff001fefbe = t509;
    *(uint8_t*)0x7fff001fefbd = t510;
    *(uint8_t*)0x7fff001fefbc = t511;
    *(uint8_t*)0x7fff001fefbb = t512;
    *(uint8_t*)0x7fff001fefba = t513;
    *(uint8_t*)0x7fff001fefb9 = t514;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x18040027b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813986ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18139870d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181398722: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180a7c907: push rbp
    *(uint8_t*)0x7fff001fee37 = t508;
    *(uint8_t*)0x7fff001fee36 = t509;
    *(uint8_t*)0x7fff001fee35 = t510;
    *(uint8_t*)0x7fff001fee34 = t511;
    *(uint8_t*)0x7fff001fee33 = t512;
    *(uint8_t*)0x7fff001fee32 = t513;
    *(uint8_t*)0x7fff001fee31 = t514;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a7c91a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t515;
    *(uint8_t*)0x7fff001fed26 = t516;
    *(uint8_t*)0x7fff001fed25 = t517;
    *(uint8_t*)0x7fff001fed24 = t518;
    *(uint8_t*)0x7fff001fed23 = t519;
    *(uint8_t*)0x7fff001fed22 = t520;
    *(uint8_t*)0x7fff001fed21 = t521;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x180a7c939: mov dword ptr [rbp - 0x3c], ecx
    *(uint32_t*)0x7fff001fedf4 = 0x10eabb2;

    // 0x180a7c952: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2859;

    // 0x180a7c963: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f6ea6d04557e60d;

    // 0x180a7c976: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1f6ea6d04557e60e;

    // 0x180a7c993: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2933;

    // 0x180a7c9a4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xead32d9ee85c3386;

    // 0x180a7c9a7: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x180a7c9af: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2976;

    // 0x180a7c9b3: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v2824;

    // 0x180a7c9d2: cmp rdi, 0x40
    *(bytes<0>*)<sym> = 0xa43aaec9c;

    // 0x180a7ca58: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x180a7ca60: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2876;

    // 0x180a7ca7a: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3211;

    // 0x180a7ca85: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3229;

    // 0x180a7cae4: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3339;

    // 0x180a7cafb: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v3107;

    // 0x180a7cb31: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3432;

    // 0x180a7cb3c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3450;

    // 0x180a7cb4e: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3467;

    // 0x180a7cb9c: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3560;

    // 0x180a7cbb0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3584;

    // 0x180a7cbbe: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v3604;

    // 0x180a7cbd3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfc757f72ac0db478;

    // 0x180a7cca3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3851;

    // 0x180a7ccc1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v3641;

    // 0x180a7ccf6: cmp r14, rax
    *(bytes<0>*)<sym> = t529;

    // 0x180a7cd09: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3971;

    // 0x180a7cd3c: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = t530;
    *(uint8_t*)0x7fff001fed3e = t531;
    *(uint8_t*)0x7fff001fed3d = t532;
    *(uint8_t*)0x7fff001fed3c = t533;
    *(uint8_t*)0x7fff001fed3b = t534;
    *(uint8_t*)0x7fff001fed3a = t535;
    *(uint8_t*)0x7fff001fed39 = t536;
    *(uint64_t*)0x7fff001fed38 = v4042;

    // 0x180a7cd47: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v3868;

    // 0x180a7cd5f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4091;

    // 0x180a7cd67: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4106;

    // 0x180a7ce3f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4341;

    // 0x180a7ce5d: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4256;

    // 0x180a7ce95: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xff4a725cdb536558;

    // 0x180a7ceaa: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4468;

    // 0x180a7ceb5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t537;
    *(uint8_t*)0x7fff001fed9e = t538;
    *(uint8_t*)0x7fff001fed9d = t539;
    *(uint8_t*)0x7fff001fed9c = t540;
    *(uint8_t*)0x7fff001fed9b = t541;
    *(uint8_t*)0x7fff001fed9a = t542;
    *(uint8_t*)0x7fff001fed99 = t543;
    *(uint64_t*)0x7fff001fed98 = v4481;

    // 0x180a7cec4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4496;

    // 0x180a7ceda: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t544;
    *(uint8_t*)0x7fff001feda6 = t545;
    *(uint8_t*)0x7fff001feda5 = t546;
    *(uint8_t*)0x7fff001feda4 = t547;
    *(uint8_t*)0x7fff001feda3 = t548;
    *(uint8_t*)0x7fff001feda2 = t549;
    *(uint8_t*)0x7fff001feda1 = t550;
    *(uint64_t*)0x7fff001feda0 = v4513;

    // 0x180a7cee8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t551;
    *(uint8_t*)0x7fff001fed86 = t552;
    *(uint8_t*)0x7fff001fed85 = t553;
    *(uint8_t*)0x7fff001fed84 = t554;
    *(uint8_t*)0x7fff001fed83 = t555;
    *(uint8_t*)0x7fff001fed82 = t556;
    *(uint8_t*)0x7fff001fed81 = t557;
    *(uint64_t*)0x7fff001fed80 = v4526;

    // 0x180a7cef7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4541;

    // 0x180a7cf0c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4558;

    // 0x180a7cf45: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4631;

    // 0x180a7cf99: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4613;

    // 0x180a7cfa4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4762;

    // 0x180a7cfb3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4785;

    // 0x180a7d139: and esi, 0x9ca044c
    *(bytes<0>*)<sym> = t558;

    // 0x180a7d144: cmp rdx, r11
    *(bytes<0>*)<sym> = t559;

    // 0x180a7d14b: or esi, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x180a7d14e: cmp r11, r8
    *(bytes<0>*)<sym> = t561;

    // 0x180a7d151: adc r10d, 0
    *(bytes<0>*)<sym> = t562;

    // 0x180a7d155: sub r10d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x180a7d158: add r10d, 0xce50226
    *(bytes<0>*)<sym> = t564;

    // 0x180a7d1d8: mov qword ptr [r14], rax
    *(uint64_t*)0x7fff001fee40 = v5471;

    // 0x180a7d1db: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t565;
    *(uint8_t*)0x7fff001fee7e = t566;
    *(uint8_t*)0x7fff001fee7d = t567;
    *(uint8_t*)0x7fff001fee7c = t568;
    *(uint8_t*)0x7fff001fee7b = t569;
    *(uint8_t*)0x7fff001fee7a = t570;
    *(uint8_t*)0x7fff001fee79 = t571;
    *(uint64_t*)0x7fff001fee78 = v4879;

    // 0x180a7d1df: mov qword ptr [r14 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t572;
    *(uint8_t*)0x7fff001feebe = t573;
    *(uint8_t*)0x7fff001feebd = t574;
    *(uint8_t*)0x7fff001feebc = t575;
    *(uint8_t*)0x7fff001feebb = t576;
    *(uint8_t*)0x7fff001feeba = t577;
    *(uint8_t*)0x7fff001feeb9 = t578;
    *(uint64_t*)0x7fff001feeb8 = v5123;

    // 0x180a7d1e3: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t579;
    *(uint8_t*)0x7fff001feec6 = t580;
    *(uint8_t*)0x7fff001feec5 = t581;
    *(uint8_t*)0x7fff001feec4 = t582;
    *(uint8_t*)0x7fff001feec3 = t583;
    *(uint8_t*)0x7fff001feec2 = t584;
    *(uint8_t*)0x7fff001feec1 = t585;
    *(uint64_t*)0x7fff001feec0 = v5416;

    // 0x180a7d244: mov qword ptr [r14 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v5622;

    // 0x180a7d281: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v5707;

    // 0x180a7d2ee: mov qword ptr [r14 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5812;

    // 0x180a7d306: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5841;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v6118;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefea = t591;
    *(uint8_t*)0x7fff001fefe9 = t592;
    *(uint64_t*)0x7fff001fefe8 = v6076;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t593;
    *(uint8_t*)0x7fff001fefe6 = t594;
    *(uint8_t*)0x7fff001fefe5 = t595;
    *(uint8_t*)0x7fff001fefe4 = t596;
    *(uint8_t*)0x7fff001fefe3 = t597;
    *(uint8_t*)0x7fff001fefe2 = t598;
    *(uint8_t*)0x7fff001fefe1 = t599;
    *(uint64_t*)0x7fff001fefe0 = v6110;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t601;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t602;
    *(uint8_t*)0x7fff001fee4e = t603;
    *(uint8_t*)0x7fff001fee4d = t604;
    *(uint8_t*)0x7fff001fee4c = t605;
    *(uint8_t*)0x7fff001fee4b = t606;
    *(uint8_t*)0x7fff001fee4a = t607;
    *(uint8_t*)0x7fff001fee49 = t608;
    *(uint64_t*)0x7fff001fee48 = v6390;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t609;
    *(uint8_t*)0x7fff001fee36 = t610;
    *(uint8_t*)0x7fff001fee35 = t611;
    *(uint8_t*)0x7fff001fee34 = t612;
    *(uint8_t*)0x7fff001fee33 = t613;
    *(uint8_t*)0x7fff001fee32 = t614;
    *(uint8_t*)0x7fff001fee31 = t615;
    *(uint64_t*)0x7fff001fee30 = v6385;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t616;
    *(uint8_t*)0x7fff001fee2e = t617;
    *(uint8_t*)0x7fff001fee2d = t618;
    *(uint8_t*)0x7fff001fee2c = t619;
    *(uint8_t*)0x7fff001fee2b = t620;
    *(uint8_t*)0x7fff001fee2a = t621;
    *(uint8_t*)0x7fff001fee29 = t622;
    *(uint64_t*)0x7fff001fee28 = t110;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t623;
    *(uint8_t*)0x7fff001fee56 = t624;
    *(uint8_t*)0x7fff001fee55 = t625;
    *(uint8_t*)0x7fff001fee54 = t626;
    *(uint8_t*)0x7fff001fee53 = t627;
    *(uint8_t*)0x7fff001fee52 = t628;
    *(uint8_t*)0x7fff001fee51 = t622;
    *(uint64_t*)0x7fff001fee50 = v6448;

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
    *(uint8_t*)0x7fff001fee7f = t629;
    *(uint8_t*)0x7fff001fee7e = t630;
    *(uint8_t*)0x7fff001fee7d = t631;
    *(uint8_t*)0x7fff001fee7c = t632;
    *(uint8_t*)0x7fff001fee7b = t633;
    *(uint8_t*)0x7fff001fee7a = t634;
    *(uint8_t*)0x7fff001fee79 = t635;
    *(uint64_t*)0x7fff001fee78 = v6372;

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
    *(uint8_t*)0x7fff001fee2f = t609;
    *(uint8_t*)0x7fff001fee2e = t610;
    *(uint8_t*)0x7fff001fee2d = t611;
    *(uint8_t*)0x7fff001fee2c = t612;
    *(uint8_t*)0x7fff001fee2b = t613;
    *(uint8_t*)0x7fff001fee2a = t614;
    *(uint8_t*)0x7fff001fee29 = t615;
    *(uint64_t*)0x7fff001fee28 = v6462;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t636;
    *(uint8_t*)0x7fff001fee26 = t637;
    *(uint8_t*)0x7fff001fee25 = t638;
    *(uint8_t*)0x7fff001fee24 = t639;
    *(uint8_t*)0x7fff001fee23 = t640;
    *(uint8_t*)0x7fff001fee22 = t641;
    *(uint8_t*)0x7fff001fee21 = t642;
    *(uint64_t*)0x7fff001fee20 = v6387;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6573;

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
    *(uint8_t*)0x7fff001feebf = t643;
    *(uint8_t*)0x7fff001feebe = t644;
    *(uint8_t*)0x7fff001feebd = t645;
    *(uint8_t*)0x7fff001feebc = t646;
    *(uint8_t*)0x7fff001feebb = t647;
    *(uint8_t*)0x7fff001feeba = t648;
    *(uint8_t*)0x7fff001feeb9 = t649;
    *(uint64_t*)0x7fff001feeb8 = v6251;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t629;
    *(uint8_t*)0x7fff001feec6 = t630;
    *(uint8_t*)0x7fff001feec5 = t631;
    *(uint8_t*)0x7fff001feec4 = t632;
    *(uint8_t*)0x7fff001feec3 = t633;
    *(uint8_t*)0x7fff001feec2 = t634;
    *(uint8_t*)0x7fff001feec1 = t635;
    *(uint64_t*)0x7fff001feec0 = v6370;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t650;
    *(uint8_t*)0x7fff001feece = t651;
    *(uint8_t*)0x7fff001feecd = t652;
    *(uint8_t*)0x7fff001feecc = t653;
    *(uint8_t*)0x7fff001feecb = t654;
    *(uint8_t*)0x7fff001feeca = t655;
    *(uint8_t*)0x7fff001feec9 = t656;
    *(uint64_t*)0x7fff001feec8 = v6281;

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
    *(uint8_t*)0x7fff001feee7 = t657;
    *(uint8_t*)0x7fff001feee6 = t658;
    *(uint8_t*)0x7fff001feee5 = t659;
    *(uint8_t*)0x7fff001feee4 = t660;
    *(uint8_t*)0x7fff001feee3 = t661;
    *(uint8_t*)0x7fff001feee2 = t662;
    *(uint8_t*)0x7fff001feee1 = t663;
    *(uint64_t*)0x7fff001feee0 = v6098;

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
    *(uint8_t*)0x7fff001feeff = t664;
    *(uint8_t*)0x7fff001feefe = t665;
    *(uint8_t*)0x7fff001feefd = t666;
    *(uint8_t*)0x7fff001feefc = t667;
    *(uint8_t*)0x7fff001feefb = t668;
    *(uint8_t*)0x7fff001feefa = t669;
    *(uint8_t*)0x7fff001feef9 = t670;
    *(uint64_t*)0x7fff001feef8 = v6102;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t609;
    *(uint8_t*)0x7fff001fee36 = t610;
    *(uint8_t*)0x7fff001fee35 = t611;
    *(uint8_t*)0x7fff001fee34 = t612;
    *(uint8_t*)0x7fff001fee33 = t613;
    *(uint8_t*)0x7fff001fee32 = t614;
    *(uint8_t*)0x7fff001fee31 = t615;
    *(uint64_t*)0x7fff001fee30 = v6589;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v6737;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t609;
    *(uint8_t*)0x7fff001fef0e = t610;
    *(uint8_t*)0x7fff001fef0d = t611;
    *(uint8_t*)0x7fff001fef0c = t612;
    *(uint8_t*)0x7fff001fef0b = t613;
    *(uint8_t*)0x7fff001fef0a = t614;
    *(uint8_t*)0x7fff001fef09 = t615;
    *(uint64_t*)0x7fff001fef08 = v6330;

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
    *(uint8_t*)0x7fff001fef37 = t671;
    *(uint8_t*)0x7fff001fef36 = t672;
    *(uint8_t*)0x7fff001fef35 = t673;
    *(uint8_t*)0x7fff001fef34 = t674;
    *(uint8_t*)0x7fff001fef33 = t675;
    *(uint8_t*)0x7fff001fef32 = t676;
    *(uint8_t*)0x7fff001fef31 = t677;
    *(uint64_t*)0x7fff001fef30 = v6586;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6112;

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
    *(uint64_t*)0x7fff001fef60 = v6393;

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
    *(uint8_t*)0x7fff001fef7f = t678;
    *(uint8_t*)0x7fff001fef7e = t679;
    *(uint8_t*)0x7fff001fef7d = t680;
    *(uint8_t*)0x7fff001fef7c = t681;
    *(uint8_t*)0x7fff001fef7b = t682;
    *(uint8_t*)0x7fff001fef7a = t683;
    *(uint8_t*)0x7fff001fef79 = t684;
    *(uint64_t*)0x7fff001fef78 = v6122;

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
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v6750;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t685;
    *(uint8_t*)0x7fff001fefbe = t686;
    *(uint8_t*)0x7fff001fefbd = t687;
    *(uint8_t*)0x7fff001fefbc = t688;
    *(uint8_t*)0x7fff001fefbb = t689;
    *(uint8_t*)0x7fff001fefba = t690;
    *(uint8_t*)0x7fff001fefb9 = t691;
    *(uint64_t*)0x7fff001fefb8 = v6132;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t692;
    *(uint8_t*)0x7fff001fefd6 = t693;
    *(uint8_t*)0x7fff001fefd5 = t694;
    *(uint8_t*)0x7fff001fefd4 = t695;
    *(uint8_t*)0x7fff001fefd3 = t696;
    *(uint8_t*)0x7fff001fefd2 = t697;
    *(uint8_t*)0x7fff001fefd1 = t698;
    *(uint64_t*)0x7fff001fefd0 = v6382;

    // 0x1803da7bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7016;

    // 0x1801bca95: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7049;

    // 0x1801bcaa6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7070;

    // 0x180b816cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t685;
    *(uint8_t*)0x7fff001fee36 = t686;
    *(uint8_t*)0x7fff001fee35 = t687;
    *(uint8_t*)0x7fff001fee34 = t688;
    *(uint8_t*)0x7fff001fee33 = t689;
    *(uint8_t*)0x7fff001fee32 = t690;
    *(uint8_t*)0x7fff001fee31 = t691;
    *(uint64_t*)0x7fff001fee30 = v6132;

    // 0x180b81700: cmp r14, rax
    *(bytes<0>*)<sym> = 0x315e7f95160825e;

    // 0x180b81712: cmp r14, rax
    *(bytes<0>*)<sym> = 0x78e8b1648d856868;

    // 0x180b81726: cmp r14, rax
    *(bytes<0>*)<sym> = 0x78e8b1648d856867;

    // 0x180b81764: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v7255;

    // 0x180b81782: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v7285;

    // 0x180b817b0: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7345;

    // 0x180b817de: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7405;

    // 0x180b8180c: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v7465;

    // 0x180b8183a: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v7525;

    // 0x180b81865: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v7583;

    // 0x180b81882: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8e9d186dc2875ec3;

    // 0x180b81888: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7628;

    // 0x180b8189b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x8e9d186dc2875ec4;

    // 0x180b81909: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v7799;

    // 0x180b8195d: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v7662;

    // 0x180b8196a: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v7182;

    // 0x180b8197c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7207;

    // 0x180b819aa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0xfd;
    *(uint8_t*)0x7fff001fee1e = 0xc4;
    *(uint8_t*)0x7fff001fee1d = 0x4b;
    *(uint8_t*)0x7fff001fee1c = 0x54;
    *(uint8_t*)0x7fff001fee1b = 0xa6;
    *(uint8_t*)0x7fff001fee1a = 0x98;
    *(uint8_t*)0x7fff001fee19 = 0x79;
    *(uint64_t*)0x7fff001fee18 = v7133;

    // 0x180b819b6: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v8026;

    // 0x180b81ace: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t699;
    *(uint8_t*)0x7fff001fed3e = t700;
    *(uint8_t*)0x7fff001fed3d = t701;
    *(uint8_t*)0x7fff001fed3c = t702;
    *(uint8_t*)0x7fff001fed3b = t703;
    *(uint8_t*)0x7fff001fed3a = t704;
    *(uint8_t*)0x7fff001fed39 = t705;
    *(uint64_t*)0x7fff001fed38 = v8176;

    // 0x180b81b45: cmp r12, rax
    *(bytes<0>*)<sym> = t706;

    // 0x180b81b51: and edi, edx
    *(bytes<0>*)<sym> = t707;

    // 0x180b81b53: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t708;
    *(uint8_t*)0x7fff001fecf6 = t709;
    *(uint8_t*)0x7fff001fecf5 = t710;
    *(uint8_t*)0x7fff001fecf4 = t711;
    *(uint8_t*)0x7fff001fecf3 = t712;
    *(uint8_t*)0x7fff001fecf2 = t713;
    *(uint8_t*)0x7fff001fecf1 = t714;
    *(uint64_t*)0x7fff001fecf0 = v8529;

    // 0x180b81bc4: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8657;

    // 0x180b81bf1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8712;

    // 0x180b81c1d: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v8223;

    // 0x180b81c27: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x85;
    *(uint8_t*)0x7fff001fed66 = 0x46;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0x4a;
    *(uint8_t*)0x7fff001fed61 = 0x90;
    *(uint64_t*)0x7fff001fed60 = v8776;

    // 0x180b81c32: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t629;
    *(uint8_t*)0x7fff001fed96 = t630;
    *(uint8_t*)0x7fff001fed95 = t631;
    *(uint8_t*)0x7fff001fed94 = t632;
    *(uint8_t*)0x7fff001fed93 = t633;
    *(uint8_t*)0x7fff001fed92 = t634;
    *(uint8_t*)0x7fff001fed91 = t635;
    *(uint64_t*)0x7fff001fed90 = v8789;

    // 0x180b81c3d: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t715;
    *(uint8_t*)0x7fff001fedde = t716;
    *(uint8_t*)0x7fff001feddd = t717;
    *(uint8_t*)0x7fff001feddc = t718;
    *(uint8_t*)0x7fff001feddb = t719;
    *(uint8_t*)0x7fff001fedda = t720;
    *(uint8_t*)0x7fff001fedd9 = t721;
    *(uint64_t*)0x7fff001fedd8 = v8802;

    // 0x180b81c48: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t629;
    *(uint8_t*)0x7fff001fed8e = t630;
    *(uint8_t*)0x7fff001fed8d = t631;
    *(uint8_t*)0x7fff001fed8c = t632;
    *(uint8_t*)0x7fff001fed8b = t633;
    *(uint8_t*)0x7fff001fed8a = t634;
    *(uint8_t*)0x7fff001fed89 = t635;
    *(uint64_t*)0x7fff001fed88 = v8815;

    // 0x180b81c56: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t722;
    *(uint8_t*)0x7fff001fed9e = t723;
    *(uint8_t*)0x7fff001fed9d = t724;
    *(uint8_t*)0x7fff001fed9c = t725;
    *(uint8_t*)0x7fff001fed9b = t726;
    *(uint8_t*)0x7fff001fed9a = t727;
    *(uint8_t*)0x7fff001fed99 = t728;
    *(uint64_t*)0x7fff001fed98 = v8828;

    // 0x180b81c64: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t729;
    *(uint8_t*)0x7fff001fedd6 = t730;
    *(uint8_t*)0x7fff001fedd5 = t731;
    *(uint8_t*)0x7fff001fedd4 = t732;
    *(uint8_t*)0x7fff001fedd3 = t733;
    *(uint8_t*)0x7fff001fedd2 = t734;
    *(uint8_t*)0x7fff001fedd1 = t735;
    *(uint64_t*)0x7fff001fedd0 = v8841;

    // 0x180b81c6f: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v8854;

    // 0x180b81c7a: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t736;
    *(uint8_t*)0x7fff001fed16 = t737;
    *(uint8_t*)0x7fff001fed15 = t738;
    *(uint8_t*)0x7fff001fed14 = t739;
    *(uint8_t*)0x7fff001fed13 = t740;
    *(uint8_t*)0x7fff001fed12 = t741;
    *(uint8_t*)0x7fff001fed11 = t742;
    *(uint64_t*)0x7fff001fed10 = v8867;

    // 0x180b81c88: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t743;
    *(uint8_t*)0x7fff001fed6e = t744;
    *(uint8_t*)0x7fff001fed6d = t745;
    *(uint8_t*)0x7fff001fed6c = t746;
    *(uint8_t*)0x7fff001fed6b = t747;
    *(uint8_t*)0x7fff001fed6a = t748;
    *(uint8_t*)0x7fff001fed69 = t749;
    *(uint64_t*)0x7fff001fed68 = v8880;

    // 0x180b81ca1: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fece7 = 0xec;
    *(uint8_t*)0x7fff001fece6 = 0x82;
    *(uint8_t*)0x7fff001fece5 = 0xcb;
    *(uint8_t*)0x7fff001fece4 = 0x10;
    *(uint8_t*)0x7fff001fece3 = 0x39;
    *(uint8_t*)0x7fff001fece2 = 0x2b;
    *(uint8_t*)0x7fff001fece1 = 0x62;
    *(uint64_t*)0x7fff001fece0 = v8897;

    // 0x180b81cc1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8944;

    // 0x180b81cd8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t609;
    *(uint8_t*)0x7fff001fed76 = t610;
    *(uint8_t*)0x7fff001fed75 = t611;
    *(uint8_t*)0x7fff001fed74 = t612;
    *(uint8_t*)0x7fff001fed73 = t613;
    *(uint8_t*)0x7fff001fed72 = t614;
    *(uint8_t*)0x7fff001fed71 = t615;
    *(uint64_t*)0x7fff001fed70 = v8547;

    // 0x180b81d13: cmp r12, rax
    *(bytes<0>*)<sym> = t750;

    // 0x180b81d28: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xec;
    *(uint8_t*)0x7fff001fed2e = 0x82;
    *(uint8_t*)0x7fff001fed2d = 0xcb;
    *(uint8_t*)0x7fff001fed2c = 0x10;
    *(uint8_t*)0x7fff001fed2b = 0x39;
    *(uint8_t*)0x7fff001fed2a = 0x2b;
    *(uint8_t*)0x7fff001fed29 = 0x62;
    *(uint64_t*)0x7fff001fed28 = v9063;

    // 0x180b81d41: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xec;
    *(uint8_t*)0x7fff001fed06 = 0x82;
    *(uint8_t*)0x7fff001fed05 = 0xcb;
    *(uint8_t*)0x7fff001fed04 = 0x10;
    *(uint8_t*)0x7fff001fed03 = 0x39;
    *(uint8_t*)0x7fff001fed02 = 0x2b;
    *(uint8_t*)0x7fff001fed01 = 0x62;
    *(uint64_t*)0x7fff001fed00 = v9080;

    // 0x180b81d5a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9097;

    // 0x180b81d70: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xec;
    *(uint8_t*)0x7fff001fed1e = 0x82;
    *(uint8_t*)0x7fff001fed1d = 0xcb;
    *(uint8_t*)0x7fff001fed1c = 0x10;
    *(uint8_t*)0x7fff001fed1b = 0x39;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0x62;
    *(uint64_t*)0x7fff001fed18 = v9114;

    // 0x180b81d89: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xec;
    *(uint8_t*)0x7fff001fed26 = 0x82;
    *(uint8_t*)0x7fff001fed25 = 0xcb;
    *(uint8_t*)0x7fff001fed24 = 0x10;
    *(uint8_t*)0x7fff001fed23 = 0x39;
    *(uint8_t*)0x7fff001fed22 = 0x2b;
    *(uint8_t*)0x7fff001fed21 = 0x62;
    *(uint64_t*)0x7fff001fed20 = v9131;

    // 0x180b81da2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9148;

    // 0x180b81db4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xec;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xcb;
    *(uint8_t*)0x7fff001fede4 = 0x10;
    *(uint8_t*)0x7fff001fede3 = 0x39;
    *(uint8_t*)0x7fff001fede2 = 0x2b;
    *(uint8_t*)0x7fff001fede1 = 0x62;
    *(uint64_t*)0x7fff001fede0 = v9163;

    // 0x180b81dc9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9180;

    // 0x180b81dd5: movzx eax, r15b
    *(bytes<0>*)<sym> = t751;
    *(bytes<0>*)<sym> = t752;

    // 0x180b81dd9: and ecx, eax
    *(bytes<0>*)<sym> = t753;

    // 0x180b81dde: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t754;
    *(uint8_t*)0x7fff001fee26 = t755;
    *(uint8_t*)0x7fff001fee25 = t756;
    *(uint8_t*)0x7fff001fee24 = t757;
    *(uint8_t*)0x7fff001fee23 = t758;
    *(uint8_t*)0x7fff001fee22 = t759;
    *(uint8_t*)0x7fff001fee21 = t760;
    *(uint64_t*)0x7fff001fee20 = v9202;

    // 0x180b81e0e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t761;
    *(uint8_t*)0x7fff001fedbe = t762;
    *(uint8_t*)0x7fff001fedbd = t763;
    *(uint8_t*)0x7fff001fedbc = t764;
    *(uint8_t*)0x7fff001fedbb = t765;
    *(uint8_t*)0x7fff001fedba = t766;
    *(uint8_t*)0x7fff001fedb9 = t767;
    *(uint64_t*)0x7fff001fedb8 = v9271;

    // 0x180b81e9a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x1;
    *(uint8_t*)0x7fff001fed4e = 0x28;
    *(uint8_t*)0x7fff001fed4d = 0xd3;
    *(uint8_t*)0x7fff001fed4c = 0x12;
    *(uint8_t*)0x7fff001fed4b = 0x25;
    *(uint8_t*)0x7fff001fed4a = 0xdf;
    *(uint8_t*)0x7fff001fed49 = 0x30;
    *(uint64_t*)0x7fff001fed48 = v9440;

    // 0x180b81ee0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x3f;
    *(uint8_t*)0x7fff001fed46 = 0xab;
    *(uint8_t*)0x7fff001fed45 = 0x9e;
    *(uint8_t*)0x7fff001fed44 = 0xa4;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0xfb;
    *(uint64_t*)0x7fff001fed40 = v9522;

    // 0x180b81f20: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0xec;
    *(uint8_t*)0x7fff001fee06 = 0x82;
    *(uint8_t*)0x7fff001fee05 = 0xcb;
    *(uint8_t*)0x7fff001fee04 = 0x10;
    *(uint8_t*)0x7fff001fee03 = 0x39;
    *(uint8_t*)0x7fff001fee02 = 0x2b;
    *(uint8_t*)0x7fff001fee01 = 0x62;
    *(uint64_t*)0x7fff001fee00 = v9178;

    // 0x180b81f53: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x70;
    *(uint8_t*)0x7fff001fed56 = 0x5c;
    *(uint8_t*)0x7fff001fed55 = 0xe9;
    *(uint8_t*)0x7fff001fed54 = 0x69;
    *(uint8_t*)0x7fff001fed53 = 0x33;
    *(uint8_t*)0x7fff001fed52 = 0xf;
    *(uint8_t*)0x7fff001fed51 = 0x16;
    *(uint64_t*)0x7fff001fed50 = v9656;

    // 0x180b81f6b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9680;

    // 0x180b81f9e: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x24;
    *(uint8_t*)0x7fff001fedc6 = 0x93;
    *(uint8_t*)0x7fff001fedc5 = 0xe5;
    *(uint8_t*)0x7fff001fedc4 = 0xaf;
    *(uint8_t*)0x7fff001fedc3 = 0xbb;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v9751;

    // 0x180b820cf: cmp r15, rax
    *(bytes<0>*)<sym> = 0x60e264b2966a21a3;

    // 0x180b82145: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t768;
    *(uint8_t*)0x7fff001fedee = t769;
    *(uint8_t*)0x7fff001feded = t770;
    *(uint8_t*)0x7fff001fedec = t771;
    *(uint8_t*)0x7fff001fedeb = t772;
    *(uint8_t*)0x7fff001fedea = t773;
    *(uint8_t*)0x7fff001fede9 = t774;
    *(uint64_t*)0x7fff001fede8 = v10271;

    // 0x180b82192: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10327;

    // 0x180b821a3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t775;
    *(uint8_t*)0x7fff001fed36 = t776;
    *(uint8_t*)0x7fff001fed35 = t777;
    *(uint8_t*)0x7fff001fed34 = t778;
    *(uint8_t*)0x7fff001fed33 = t779;
    *(uint8_t*)0x7fff001fed32 = t780;
    *(uint8_t*)0x7fff001fed31 = t781;
    *(uint64_t*)0x7fff001fed30 = v10389;

    // 0x180b821dc: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t782;
    *(uint8_t*)0x7fff001fedf6 = t783;
    *(uint8_t*)0x7fff001fedf5 = t784;
    *(uint8_t*)0x7fff001fedf4 = t785;
    *(uint8_t*)0x7fff001fedf3 = t786;
    *(uint8_t*)0x7fff001fedf2 = t787;
    *(uint8_t*)0x7fff001fedf1 = t788;
    *(uint64_t*)0x7fff001fedf0 = v10441;

    // 0x180b821fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t789;
    *(uint8_t*)0x7fff001fed96 = t790;
    *(uint8_t*)0x7fff001fed95 = t791;
    *(uint8_t*)0x7fff001fed94 = t792;
    *(uint8_t*)0x7fff001fed93 = t793;
    *(uint8_t*)0x7fff001fed92 = t794;
    *(uint8_t*)0x7fff001fed91 = t795;
    *(uint64_t*)0x7fff001fed90 = v10500;

    // 0x180b8220a: mov edi, r14d
    *(bytes<0>*)<sym> = t796;

    // 0x180b8220d: and edi, edx
    *(bytes<0>*)<sym> = t797;

    // 0x180b8220f: mov eax, r14d
    *(bytes<0>*)<sym> = t796;

    // 0x180b82212: and eax, 0x1cdb8e82
    *(bytes<0>*)<sym> = t798;

    // 0x180b82217: add eax, eax
    *(bytes<0>*)<sym> = t799;

    // 0x180b82219: lea ebx, [r14 + 0x5cdb8e82]
    *(bytes<0>*)<sym> = t800;

    // 0x180b82220: and ebx, edx
    *(bytes<0>*)<sym> = t801;

    // 0x180b82222: neg eax
    *(bytes<0>*)<sym> = t802;

    // 0x180b82224: add eax, r14d
    *(bytes<0>*)<sym> = t803;

    // 0x180b82227: add eax, 0x5cdb8e82
    *(bytes<0>*)<sym> = t804;

    // 0x180b8222c: and eax, edx
    *(bytes<0>*)<sym> = t805;

    // 0x180b82235: mov esi, ecx
    *(bytes<0>*)<sym> = t806;

    // 0x180b82237: and esi, edx
    *(bytes<0>*)<sym> = t807;

    // 0x180b82240: and r10d, 0x45950ae1
    *(bytes<0>*)<sym> = t808;

    // 0x180b8224a: cmp eax, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x180b82250: cmp ebx, edi
    *(bytes<0>*)<sym> = t810;

    // 0x180b82252: adc ecx, 0x22ca8570
    *(bytes<0>*)<sym> = t811;

    // 0x180b8225b: sub r11d, r10d
    *(bytes<0>*)<sym> = t812;

    // 0x180b8225e: sub r11d, r9d
    *(bytes<0>*)<sym> = t813;

    // 0x180b8226b: and edi, edx
    *(bytes<0>*)<sym> = t814;

    // 0x180b8226d: and ecx, edx
    *(bytes<0>*)<sym> = t815;

    // 0x180b82281: add r10d, r9d
    *(bytes<0>*)<sym> = t816;

    // 0x180b82284: neg r10d
    *(bytes<0>*)<sym> = t817;

    // 0x180b82287: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t818;

    // 0x180b82294: cmp edi, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x180b8229f: cmp ecx, esi
    *(bytes<0>*)<sym> = t820;

    // 0x180b822b5: movzx eax, dl
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x180b822f0: mov esi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t823;

    // 0x180b8231a: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t824;
    *(uint8_t*)0x7fff001fedde = t825;
    *(uint8_t*)0x7fff001feddd = t826;
    *(uint8_t*)0x7fff001feddc = t827;
    *(uint8_t*)0x7fff001feddb = t828;
    *(uint8_t*)0x7fff001fedda = t829;
    *(uint8_t*)0x7fff001fedd9 = t830;
    *(uint64_t*)0x7fff001fedd8 = v10979;

    // 0x180b8234d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t831;
    *(uint8_t*)0x7fff001fed8e = t832;
    *(uint8_t*)0x7fff001fed8d = t833;
    *(uint8_t*)0x7fff001fed8c = t834;
    *(uint8_t*)0x7fff001fed8b = t835;
    *(uint8_t*)0x7fff001fed8a = t836;
    *(uint8_t*)0x7fff001fed89 = t837;
    *(uint64_t*)0x7fff001fed88 = v11031;

    // 0x180b823b8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t838;
    *(uint8_t*)0x7fff001fedd6 = t839;
    *(uint8_t*)0x7fff001fedd5 = t840;
    *(uint8_t*)0x7fff001fedd4 = t841;
    *(uint8_t*)0x7fff001fedd3 = t842;
    *(uint8_t*)0x7fff001fedd2 = t843;
    *(uint8_t*)0x7fff001fedd1 = t844;
    *(uint64_t*)0x7fff001fedd0 = v11150;

    // 0x180b823d6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t845;
    *(uint8_t*)0x7fff001fed9e = t846;
    *(uint8_t*)0x7fff001fed9d = t847;
    *(uint8_t*)0x7fff001fed9c = t848;
    *(uint8_t*)0x7fff001fed9b = t849;
    *(uint8_t*)0x7fff001fed9a = t850;
    *(uint8_t*)0x7fff001fed99 = t851;
    *(uint64_t*)0x7fff001fed98 = v11202;

    // 0x180b82423: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11192;

    // 0x180b82449: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11366;

    // 0x180b82495: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t852;
    *(uint8_t*)0x7fff001fee2e = t853;
    *(uint8_t*)0x7fff001fee2d = t854;
    *(uint8_t*)0x7fff001fee2c = t855;
    *(uint8_t*)0x7fff001fee2b = t856;
    *(uint8_t*)0x7fff001fee2a = t857;
    *(uint8_t*)0x7fff001fee29 = t858;
    *(uint64_t*)0x7fff001fee28 = v11453;

    // 0x180b824ed: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t859;
    *(uint8_t*)0x7fff001feda6 = t860;
    *(uint8_t*)0x7fff001feda5 = t861;
    *(uint8_t*)0x7fff001feda4 = t862;
    *(uint8_t*)0x7fff001feda3 = t863;
    *(uint8_t*)0x7fff001feda2 = t864;
    *(uint8_t*)0x7fff001feda1 = t865;
    *(uint64_t*)0x7fff001feda0 = v11528;

    // 0x180b824f8: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t866;
    *(uint8_t*)0x7fff001fed86 = t867;
    *(uint8_t*)0x7fff001fed85 = t868;
    *(uint8_t*)0x7fff001fed84 = t869;
    *(uint8_t*)0x7fff001fed83 = t870;
    *(uint8_t*)0x7fff001fed82 = t871;
    *(uint8_t*)0x7fff001fed81 = t872;
    *(uint64_t*)0x7fff001fed80 = v11547;

    // 0x180b8252a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t873;
    *(uint8_t*)0x7fff001fedb6 = t874;
    *(uint8_t*)0x7fff001fedb5 = t875;
    *(uint8_t*)0x7fff001fedb4 = t876;
    *(uint8_t*)0x7fff001fedb3 = t877;
    *(uint8_t*)0x7fff001fedb2 = t878;
    *(uint8_t*)0x7fff001fedb1 = t879;
    *(uint64_t*)0x7fff001fedb0 = v11616;

    // 0x180b8254b: shr r13d, 1
    *(bytes<0>*)<sym> = t880;

    // 0x180b82554: cmp rcx, rsi
    *(bytes<0>*)<sym> = v11644;

    // 0x180b82557: adc r13d, r8d
    *(bytes<0>*)<sym> = t881;

    // 0x180b8255d: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b82594: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t882;
    *(uint8_t*)0x7fff001fee0e = t883;
    *(uint8_t*)0x7fff001fee0d = t884;
    *(uint8_t*)0x7fff001fee0c = t885;
    *(uint8_t*)0x7fff001fee0b = t886;
    *(uint8_t*)0x7fff001fee0a = t887;
    *(uint8_t*)0x7fff001fee09 = t888;
    *(uint64_t*)0x7fff001fee08 = v11771;

    // 0x180b825bc: mov ebx, r11d
    *(bytes<0>*)<sym> = t889;

    // 0x180b825bf: and ebx, 0x30460cb9
    *(bytes<0>*)<sym> = t890;

    // 0x180b825df: cmp r11, r14
    *(bytes<0>*)<sym> = t891;

    // 0x180b825f0: shr eax, 9
    *(bytes<0>*)<sym> = t892;

    // 0x180b825f3: and eax, 0x1fffff
    *(bytes<0>*)<sym> = t893;

    // 0x180b82600: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t894;

    // 0x180b82604: and r13d, 1
    *(bytes<0>*)<sym> = t895;

    // 0x180b82608: imul ebx, r13d, 0x6a600000
    *(bytes<0>*)<sym> = t896;

    // 0x180b82612: cmp qword ptr [rbp - 0x28], r8
    *(bytes<0>*)<sym> = t897;

    // 0x180b8261a: imul eax, eax, 0x5818e353
    *(bytes<0>*)<sym> = t898;

    // 0x180b82620: add eax, ebx
    *(bytes<0>*)<sym> = t899;

    // 0x180b82622: imul ebx, r9d, 0xffea0908
    *(bytes<0>*)<sym> = t900;

    // 0x180b82629: add eax, ebx
    *(bytes<0>*)<sym> = t901;

    // 0x180b8262b: imul edi, edi, 0x210b6ac0
    *(bytes<0>*)<sym> = t902;

    // 0x180b82631: add eax, edi
    *(bytes<0>*)<sym> = t903;

    // 0x180b82633: add edx, eax
    *(bytes<0>*)<sym> = t904;

    // 0x180b82635: add esi, edx
    *(bytes<0>*)<sym> = t905;

    // 0x180b82637: cmp r10, r8
    *(bytes<0>*)<sym> = t906;

    // 0x180b8263a: adc r13d, esi
    *(bytes<0>*)<sym> = t907;

    // 0x180b82644: shl r13d, 0xa
    *(bytes<0>*)<sym> = t908;

    // 0x180b82648: or r10d, r13d
    *(bytes<0>*)<sym> = t909;

    // 0x180b8264b: and r10d, 0x1a749c4e
    *(bytes<0>*)<sym> = t910;

    // 0x180b82652: or r10d, r15d
    *(bytes<0>*)<sym> = t911;

    // 0x180b82655: shl eax, 9
    *(bytes<0>*)<sym> = t912;

    // 0x180b8265d: cmp r14, rdx
    *(bytes<0>*)<sym> = t913;

    // 0x180b8266b: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = t914;
    *(uint8_t*)0x7fff001fee46 = t915;
    *(uint8_t*)0x7fff001fee45 = t916;
    *(uint8_t*)0x7fff001fee44 = t917;
    *(uint8_t*)0x7fff001fee43 = t918;
    *(uint8_t*)0x7fff001fee42 = t919;
    *(uint8_t*)0x7fff001fee41 = t920;
    *(uint64_t*)0x7fff001fee40 = v12118;

    // 0x180b82675: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t921;
    *(uint8_t*)0x7fff001fee4e = t922;
    *(uint8_t*)0x7fff001fee4d = t923;
    *(uint8_t*)0x7fff001fee4c = t924;
    *(uint8_t*)0x7fff001fee4b = t925;
    *(uint8_t*)0x7fff001fee4a = t926;
    *(uint8_t*)0x7fff001fee49 = t927;
    *(uint64_t*)0x7fff001fee48 = v12131;

    // 0x180b82680: mov qword ptr [rdx + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t928;
    *(uint8_t*)0x7fff001fee7e = t929;
    *(uint8_t*)0x7fff001fee7d = t930;
    *(uint8_t*)0x7fff001fee7c = t931;
    *(uint8_t*)0x7fff001fee7b = t932;
    *(uint8_t*)0x7fff001fee7a = t933;
    *(uint8_t*)0x7fff001fee79 = t934;
    *(uint64_t*)0x7fff001fee78 = v12144;

    // 0x180b82688: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t935;
    *(uint8_t*)0x7fff001feebe = t936;
    *(uint8_t*)0x7fff001feebd = t937;
    *(uint8_t*)0x7fff001feebc = t938;
    *(uint8_t*)0x7fff001feebb = t939;
    *(uint8_t*)0x7fff001feeba = t940;
    *(uint8_t*)0x7fff001feeb9 = t941;
    *(uint64_t*)0x7fff001feeb8 = v12157;

    // 0x180b82693: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t942;
    *(uint8_t*)0x7fff001feec6 = t943;
    *(uint8_t*)0x7fff001feec5 = t944;
    *(uint8_t*)0x7fff001feec4 = t945;
    *(uint8_t*)0x7fff001feec3 = t946;
    *(uint8_t*)0x7fff001feec2 = t947;
    *(uint8_t*)0x7fff001feec1 = t948;
    *(uint64_t*)0x7fff001feec0 = v12170;

    // 0x180b826a1: mov qword ptr [rdx + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t949;
    *(uint8_t*)0x7fff001feefe = t950;
    *(uint8_t*)0x7fff001feefd = t951;
    *(uint8_t*)0x7fff001feefc = t952;
    *(uint8_t*)0x7fff001feefb = t953;
    *(uint8_t*)0x7fff001feefa = t954;
    *(uint8_t*)0x7fff001feef9 = t955;
    *(uint64_t*)0x7fff001feef8 = v12183;

    // 0x180b826ac: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t956;
    *(uint8_t*)0x7fff001fef36 = t957;
    *(uint8_t*)0x7fff001fef35 = t958;
    *(uint8_t*)0x7fff001fef34 = t959;
    *(uint8_t*)0x7fff001fef33 = t960;
    *(uint8_t*)0x7fff001fef32 = t961;
    *(uint8_t*)0x7fff001fef31 = t962;
    *(uint64_t*)0x7fff001fef30 = v12196;

    // 0x180b826b3: mov qword ptr [rdx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t963;
    *(uint8_t*)0x7fff001fef3e = t964;
    *(uint8_t*)0x7fff001fef3d = t965;
    *(uint8_t*)0x7fff001fef3c = t966;
    *(uint8_t*)0x7fff001fef3b = t967;
    *(uint8_t*)0x7fff001fef3a = t968;
    *(uint8_t*)0x7fff001fef39 = t969;
    *(uint64_t*)0x7fff001fef38 = v11340;

    // 0x180b826c1: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12220;

    // 0x180b826cc: mov qword ptr [rdx + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t970;
    *(uint8_t*)0x7fff001fef7e = t971;
    *(uint8_t*)0x7fff001fef7d = t972;
    *(uint8_t*)0x7fff001fef7c = t973;
    *(uint8_t*)0x7fff001fef7b = t974;
    *(uint8_t*)0x7fff001fef7a = t975;
    *(uint8_t*)0x7fff001fef79 = t976;
    *(uint64_t*)0x7fff001fef78 = v12233;

    // 0x180b826d6: adc ecx, eax
    *(bytes<0>*)<sym> = t977;

    // 0x180b826d8: sub ecx, r10d
    *(bytes<0>*)<sym> = t978;

    // 0x180b826df: add ecx, 0xd3a4e27
    *(bytes<0>*)<sym> = t979;

    // 0x180b82705: mov qword ptr [rdx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t980;
    *(uint8_t*)0x7fff001fefb6 = t981;
    *(uint8_t*)0x7fff001fefb5 = t982;
    *(uint8_t*)0x7fff001fefb4 = t983;
    *(uint8_t*)0x7fff001fefb3 = t984;
    *(uint8_t*)0x7fff001fefb2 = t985;
    *(uint8_t*)0x7fff001fefb1 = t986;
    *(uint64_t*)0x7fff001fefb0 = v12312;

    // 0x180b8270c: mov eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t987;

    // 0x180b8274c: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t988;
    *(uint8_t*)0x7fff001fefbe = t989;
    *(uint8_t*)0x7fff001fefbd = t990;
    *(uint8_t*)0x7fff001fefbc = t991;
    *(uint8_t*)0x7fff001fefbb = t992;
    *(uint8_t*)0x7fff001fefba = t993;
    *(uint8_t*)0x7fff001fefb9 = t994;
    *(uint64_t*)0x7fff001fefb8 = v12410;

    // 0x180b8278d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t995;
    *(uint8_t*)0x7fff001fefde = t996;
    *(uint8_t*)0x7fff001fefdd = t997;
    *(uint8_t*)0x7fff001fefdc = t998;
    *(uint8_t*)0x7fff001fefdb = t999;
    *(uint8_t*)0x7fff001fefda = t1000;
    *(uint8_t*)0x7fff001fefd9 = t1001;
    *(uint64_t*)0x7fff001fefd8 = v12477;

    // 0x180b827b0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x28;
    *(uint8_t*)0x7fff001fefe6 = 0x7c;
    *(uint8_t*)0x7fff001fefe5 = 0xc4;
    *(uint8_t*)0x7fff001fefe4 = 0xef;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0x1a;
    *(uint8_t*)0x7fff001fefe1 = 0x6b;
    *(uint64_t*)0x7fff001fefe0 = v12507;

    // 0x180b827e5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x63;
    *(uint64_t*)0x7fff001fefe8 = v12560;

    // 0x1803e3342: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x33;
    *(uint64_t*)0x7fff001fee38 = 0x1803e3347;

    // 0x1803e334f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x33;
    *(uint64_t*)0x7fff001feff8 = 0x1803e3351;

    // 0xfe8c054530460cb9: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1002;
    *(uint8_t*)0xfe8c054530460cb9 = t1002;

    // 0xfe8c054530460cbb: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1003;
    *(uint8_t*)0xfe8c054530460cb9 = t1003;

    // 0xfe8c054530460cbd: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1004;
    *(uint8_t*)0xfe8c054530460cb9 = t1004;

    // 0xfe8c054530460cbf: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1005;
    *(uint8_t*)0xfe8c054530460cb9 = t1005;

    // 0xfe8c054530460cc1: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1006;
    *(uint8_t*)0xfe8c054530460cb9 = t1006;

    // 0xfe8c054530460cc3: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1007;
    *(uint8_t*)0xfe8c054530460cb9 = t1007;

    // 0xfe8c054530460cc5: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1008;
    *(uint8_t*)0xfe8c054530460cb9 = t1008;

    // 0xfe8c054530460cc7: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1009;
    *(uint8_t*)0xfe8c054530460cb9 = t1009;

    // 0xfe8c054530460cc9: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1010;
    *(uint8_t*)0xfe8c054530460cb9 = t1010;

    // 0xfe8c054530460ccb: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1011;
    *(uint8_t*)0xfe8c054530460cb9 = t1011;

    // 0xfe8c054530460ccd: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1012;
    *(uint8_t*)0xfe8c054530460cb9 = t1012;

    // 0xfe8c054530460ccf: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1013;
    *(uint8_t*)0xfe8c054530460cb9 = t1013;

    // 0xfe8c054530460cd1: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1014;
    *(uint8_t*)0xfe8c054530460cb9 = t1014;

    // 0xfe8c054530460cd3: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1015;
    *(uint8_t*)0xfe8c054530460cb9 = t1015;

    // 0xfe8c054530460cd5: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1016;
    *(uint8_t*)0xfe8c054530460cb9 = t1016;

    // 0xfe8c054530460cd7: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1017;
    *(uint8_t*)0xfe8c054530460cb9 = t1017;

    // 0xfe8c054530460cd9: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1018;
    *(uint8_t*)0xfe8c054530460cb9 = t1018;

    // 0xfe8c054530460cdb: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1019;
    *(uint8_t*)0xfe8c054530460cb9 = t1019;

    // 0xfe8c054530460cdd: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1020;
    *(uint8_t*)0xfe8c054530460cb9 = t1020;

    // 0xfe8c054530460cdf: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1021;
    *(uint8_t*)0xfe8c054530460cb9 = t1021;

    // 0xfe8c054530460ce1: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1022;
    *(uint8_t*)0xfe8c054530460cb9 = t1022;

    // 0xfe8c054530460ce3: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1023;
    *(uint8_t*)0xfe8c054530460cb9 = t1023;

    // 0xfe8c054530460ce5: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1024;
    *(uint8_t*)0xfe8c054530460cb9 = t1024;

    // 0xfe8c054530460ce7: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1025;
    *(uint8_t*)0xfe8c054530460cb9 = t1025;

    // 0xfe8c054530460ce9: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1026;
    *(uint8_t*)0xfe8c054530460cb9 = t1026;

    // 0xfe8c054530460ceb: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1027;
    *(uint8_t*)0xfe8c054530460cb9 = t1027;

    // 0xfe8c054530460ced: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1028;
    *(uint8_t*)0xfe8c054530460cb9 = t1028;

    // 0xfe8c054530460cef: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1029;
    *(uint8_t*)0xfe8c054530460cb9 = t1029;

    // 0xfe8c054530460cf1: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1030;
    *(uint8_t*)0xfe8c054530460cb9 = t1030;

    // 0xfe8c054530460cf3: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1031;
    *(uint8_t*)0xfe8c054530460cb9 = t1031;

    // 0xfe8c054530460cf5: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1032;
    *(uint8_t*)0xfe8c054530460cb9 = t1032;

    // 0xfe8c054530460cf7: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1033;
    *(uint8_t*)0xfe8c054530460cb9 = t1033;

    // 0xfe8c054530460cf9: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1034;
    *(uint8_t*)0xfe8c054530460cb9 = t1034;

    // 0xfe8c054530460cfb: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1035;
    *(uint8_t*)0xfe8c054530460cb9 = t1035;

    // 0xfe8c054530460cfd: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1036;
    *(uint8_t*)0xfe8c054530460cb9 = t1036;

    // 0xfe8c054530460cff: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1037;
    *(uint8_t*)0xfe8c054530460cb9 = t1037;

    // 0xfe8c054530460d01: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1038;
    *(uint8_t*)0xfe8c054530460cb9 = t1038;

    // 0xfe8c054530460d03: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1039;
    *(uint8_t*)0xfe8c054530460cb9 = t1039;

    // 0xfe8c054530460d05: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1040;
    *(uint8_t*)0xfe8c054530460cb9 = t1040;

    // 0xfe8c054530460d07: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1041;
    *(uint8_t*)0xfe8c054530460cb9 = t1041;

    // 0xfe8c054530460d09: add byte ptr [rax], al
    *(uint8_t*)0xfe8c054530460cb9 = t1042;
    *(uint8_t*)0xfe8c054530460cb9 = t1042;
```
