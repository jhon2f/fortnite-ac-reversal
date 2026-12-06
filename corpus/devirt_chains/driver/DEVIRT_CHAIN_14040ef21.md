# Devirtualized pseudocode — chain driver_14040ef21

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ef21` |
| seed | `0x27187bbb7c284e23` |
| insns_emulated | `4000` |
| expected_insns | `880` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141af6393` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3287 |
| raw mem_writes | 6056 |
| stmts after lifting | 9343 |
| constant-only writes before fold | 5836 |
| constant-only writes after fold  | 5836 |
| byte-stores coalesced | 664 |
| stmts killed by DCE | 4970 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1
   rdx = 0x464371a3dbffaadc
   r12 = 0x0
   r13 = 0xfaba0e3f1716a48
   rsp = 0x7fff001fece0
   rip = 0x141af639d
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2840)
    t2 = (v2854 - v2798)
    t3 = (v2864 + v2856)
    t4 = (v2798 + v2840)
    t5 = (v2846 - v2966)
    t6 = (v2981 + v2973)
    t7 = (v2966 + v2840)
    t8 = (v3623 ^ v3621)
    t9 = (v3625 * v3621)
   t10 = (v3636 >> 0x3c)
   t11 = (v3645 >> 0x20)
   t12 = (v3647 >> (zext<64>(extract<7:0>(v3638)) & 0x3f))
   t13 = (v3654 ^ v3632)
   t14 = (v3673 * v3621)
   t15 = (v3688 ^ v3686)
   t16 = (v3690 * v3686)
   t17 = (v3701 >> 0x3c)
   t18 = (v3710 >> 0x20)
   t19 = (v3712 >> (zext<64>(extract<7:0>(v3703)) & 0x3f))
   t20 = (v3728 ^ v3726)
   t21 = (v3730 * v3726)
   t22 = (v3741 >> 0x3c)
   t23 = (v3750 >> 0x20)
   t24 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t25 = (v3719 ^ v3697)
   t26 = (v3766 * v3686)
   t27 = (v3759 ^ v3737)
   t28 = (v3777 * v3726)
   t29 = (v3684 ^ v3773)
   t30 = (v3806 + v3788)
   t31 = (v3784 ^ v3773)
   t32 = (v3823 ^ v3816)
   t33 = concat(0x0, ((v3837 == 0) ? 0x1 : 0x0))
   t34 = (v3865 ^ v3852)
   t35 = (v3867 * v3852)
   t36 = (v3878 >> 0x3c)
   t37 = (v3887 >> 0x20)
   t38 = (v3889 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t39 = (v3896 ^ v3874)
   t40 = (v3903 * v3852)
   t41 = (v3910 ^ v3773)
   t42 = (v3921 ^ v3914)
   t43 = concat(0x0, ((v3935 == 0) ? 0x1 : 0x0))
   t44 = (v3930 | v3832)
   t45 = concat(0x0, ((v3962 == 1) ? 0x1 : 0x0))
   t46 = (v3619 ^ v3966)
   t47 = (v3968 * v3966)
   t48 = (v3979 >> 0x3c)
   t49 = (v3988 >> 0x20)
   t50 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t51 = (v3997 ^ v3975)
   t52 = (v4004 * v3966)
   t53 = (v4011 ^ v3773)
   t54 = concat(0x0, ((v4037 == 0) ? 0x1 : 0x0))
   t55 = concat(0x0, ((v4037 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4192)
   t57 = (v3808 * v4200)
   t58 = (v4530 - v4502)
   t59 = (v4677 - v4669)
   t60 = (v4687 + v4679)
   t61 = (v4711 ^ v4709)
   t62 = (v4713 * v4709)
   t63 = (v4724 >> 0x3c)
   t64 = (v4733 >> 0x20)
   t65 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t66 = (v4751 ^ v4749)
   t67 = (v4753 * v4749)
   t68 = (v4764 >> 0x3c)
   t69 = (v4773 >> 0x20)
   t70 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
   t71 = (v4742 ^ v4720)
   t72 = (v4789 * v4709)
   t73 = (v4782 ^ v4760)
   t74 = (v4800 * v4749)
   t75 = (v4796 ^ v4807)
   t76 = (v4818 ^ v4811)
   t77 = (v4829 ^ v4827)
   t78 = (v4831 * v4827)
   t79 = (v4842 >> 0x3c)
   t80 = (v4851 >> 0x20)
   t81 = (v4853 >> (zext<64>(extract<7:0>(v4844)) & 0x3f))
   t82 = (v4860 ^ v4838)
   t83 = (v4867 * v4827)
   t84 = (v4874 ^ v4807)
   t85 = (v4885 ^ v4878)
   t86 = (v4905 - v4701)
   t87 = (v4887 | v4820)
   t88 = concat(0x46b7af, ((v4937 == 1) ? 0x1 : 0x0))
   t89 = (v4943 ^ v4941)
   t90 = (v4945 * v4941)
   t91 = (v4956 >> 0x3c)
   t92 = (v4965 >> 0x20)
   t93 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
   t94 = (v4974 ^ v4952)
   t95 = (v4988 * v4941)
   t96 = (v4995 ^ v4807)
   t97 = concat(0x0, ((v5021 == 1) ? 0x1 : 0x0))
   t98 = (v4130 ^ v5025)
   t99 = (v5027 * v5025)
  t100 = (v5038 >> 0x3c)
  t101 = (v5047 >> 0x20)
  t102 = (v5049 >> (zext<64>(extract<7:0>(v5040)) & 0x3f))
  t103 = (v5056 ^ v5034)
  t104 = (v5085 * v5025)
  t105 = (v5092 ^ v4807)
  t106 = (v5096 - v4701)
  t107 = (v5119 + v5111)
  t108 = (v5415 - v5407)
  t109 = (v5475 * v5471)
  t110 = (v5477 + v4089)
  t111 = (v5556 - v4701)
  t112 = (v5590 + v5582)
  t113 = (v5407 + v4050)
  t114 = (v5616 + v5608)
  t115 = (v5666 * v5473)
  t116 = (v5690 * v5473)
  t117 = (v5668 + v5773)
  t118 = (v5697 - v5773)
  t119 = (v5481 - v5773)
  t120 = (v5927 * v5929)
  t121 = (v6042 | v4175)
  t122 = (v6051 | v6044)
  t123 = (v6060 * v5891)
  t124 = (v6099 + v6062)
  t125 = (v6143 + v6135)
  t126 = (v6259 * v6261)
  t127 = (v6332 - v6325)
  t128 = (v6342 + v6334)
  t129 = (v6569 * v5891)
  t130 = (v6894 + v6892)
  t131 = (v6898 - v6896)
  t132 = (v6912 - v6892)
  t133 = (v6930 + v6922)
  t134 = (v6948 + v6940)
  t135 = (v7049 + v7041)
  t136 = (v7071 + v7063)
  t137 = (v7093 + v7085)
  t138 = (v6571 + v3521)
  t139 = (v7155 + v7147)
  t140 = (v7157 + v5632)
  t141 = (v7349 * v7347)
  t142 = (v7355 >> 0x20)
  t143 = (v7364 >> 0x3c)
  t144 = (v7357 >> (zext<64>(extract<7:0>(v7366)) & 0x3f))
  t145 = (v7373 ^ v7351)
  t146 = (v7380 * v7347)
  t147 = (v7387 ^ v7341)
  t148 = (v7345 * v7391)
  t149 = -(v7398)
  t150 = zext<?>(v7421)
  t151 = zext<?>(v7426)
  t152 = zext<?>(v7454)
  t153 = concat(extract<63:8>(v7455), (extract<7:0>(v7454) ^ 0x89))
  t154 = zext<?>(v7466)
  t155 = zext<?>(v7474)
  t156 = concat(extract<63:8>(v7475), (extract<7:0>(v7474) ^ 0xd9))
  t157 = concat(extract<63:8>(v7475), ((extract<7:0>(v7474) ^ 0xd9) & extract<7:0>(v7466)))
  t158 = (v7343 * v7391)
  t159 = -(v7493)
  t160 = zext<?>(v7748)
  t161 = concat(extract<63:8>(v7896), 0x1)
  t162 = (v8674 + v7237)
  t163 = (v9051 - v8681)
  t164 = (v9053 + v9061)
  t165 = (v9069 + v8524)
  t166 = zext<?>(v9118)
  t167 = zext<?>(v9121)
  t168 = zext<?>(v9176)
  t169 = zext<?>(v9179)
  t170 = zext<?>(v9187)
  t171 = zext<?>(v9196)
  t172 = concat(0x0, extract<15:0>(v9121))
  t173 = zext<?>(v9232)
  t174 = zext<?>(v9240)
  t175 = zext<?>(v9517)
  t176 = zext<?>(v9526)
  t177 = (v10749 ^ v10747)
  t178 = (v10751 * v10747)
  t179 = (v10762 >> 0x3c)
  t180 = (v10771 >> 0x20)
  t181 = (v10773 >> (zext<64>(extract<7:0>(v10764)) & 0x3f))
  t182 = (v10789 ^ v10787)
  t183 = (v10791 * v10787)
  t184 = (v10802 >> 0x3c)
  t185 = (v10811 >> 0x20)
  t186 = (v10813 >> (zext<64>(extract<7:0>(v10804)) & 0x3f))
  t187 = (v10780 ^ v10758)
  t188 = (v10827 * v10747)
  t189 = (v10820 ^ v10798)
  t190 = (v10838 * v10787)
  t191 = (v10834 ^ v10845)
  t192 = (v10856 ^ v10849)
  t193 = (v10867 ^ v10865)
  t194 = (v10869 * v10865)
  t195 = (v10880 >> 0x3c)
  t196 = (v10889 >> 0x20)
  t197 = (v10891 >> (zext<64>(extract<7:0>(v10882)) & 0x3f))
  t198 = (v10898 ^ v10876)
  t199 = (v10905 * v10865)
  t200 = (v10912 ^ v10845)
  t201 = (v10923 ^ v10916)
  t202 = (v10925 | v10858)
  t203 = concat(extract<63:8>(v10858), ((v10959 == 1) ? 0x1 : 0x0))
  t204 = (v10965 ^ v10963)
  t205 = (v10967 * v10963)
  t206 = (v10978 >> 0x3c)
  t207 = (v10987 >> 0x20)
  t208 = (v10989 >> (zext<64>(extract<7:0>(v10980)) & 0x3f))
  t209 = concat(extract<63:8>(v10858), 0x0)
  t210 = (v10996 ^ v10974)
  t211 = (v11010 * v10963)
  t212 = (v11017 ^ v10845)
  t213 = concat(0x0, ((v11043 == 1) ? 0x1 : 0x0))
  t214 = (v9116 ^ v11047)
  t215 = (v11049 * v11047)
  t216 = (v11060 >> 0x3c)
  t217 = (v11069 >> 0x20)
  t218 = (v11071 >> (zext<64>(extract<7:0>(v11062)) & 0x3f))
  t219 = (v11078 ^ v11056)
  t220 = (v11094 * v11047)
  t221 = (v11101 ^ v10845)
  t222 = (v11168 + v11120)
  t223 = (v11342 & v11344)
  t224 = (v11346 + v11346)
  t225 = (v11344 + v11361)
  t226 = (v11363 - v11353)
  t227 = (v11375 - v11377)
  t228 = (v11365 & v11393)
  t229 = (v11402 >> 0x23)
  t230 = (v11411 >> 0x22)
  t231 = zext<?>(v11420)
  t232 = zext<?>(v11436)
  t233 = (v11367 & v11393)
  t234 = zext<?>(v11460)
  t235 = zext<?>(v11469)
  t236 = (v11470 << 0x23)
  t237 = (v11478 | v11445)
  t238 = (v11499 - v11485)
  t239 = (v11543 + v11485)
  t240 = (v11485 - v11566)
  t241 = (v11600 * v11602)
  t242 = (v11608 * v11602)
  t243 = (v11604 - v11566)
  t244 = (v11610 - v11566)
  t245 = -(v11820)
  t246 = (v11844 - v11834)
  t247 = (v11859 + v11851)
  t248 = -(v11834)
  t249 = (v12144 * v11568)
  t250 = zext<?>(v12166)
  t251 = zext<?>(v12169)
  t252 = zext<?>(v12177)
  t253 = zext<?>(v12180)
  t254 = zext<?>(v12188)
  t255 = zext<?>(v12197)
  t256 = zext<?>(v12200)
  t257 = zext<?>(v12208)
  t258 = zext<?>(v12217)
  t259 = zext<?>(v12220)
  t260 = zext<?>(v12229)
  t261 = (v12237 >> 0x1e)
  t262 = zext<?>(v12246)
  t263 = zext<?>(v12249)
  t264 = (v12257 >> 0x1d)
  t265 = zext<?>(v12266)
  t266 = concat(0x0, (((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v12316)
  t268 = zext<?>(v12327)
  t269 = zext<?>(v12336)
  t270 = (v12337 << 0x1e)
  t271 = (v12230 | v12347)
  t272 = zext<?>(v12363)
  t273 = zext<?>(v12371)
  t274 = (v12381 >> 0x3c)
  t275 = (v12379 >> 0x3b)
  t276 = concat(extract<63:8>(v12390), (extract<7:0>(v12390) & 0x3))
  t277 = concat(extract<63:8>(v12390), (((~(v12408) & ~(v12412)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v12416)
  t279 = concat(extract<63:8>(v12417), ((v12423 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, ((((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0) & ((v12423 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, (((((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0) & ((v12423 == 1) ? 0x1 : 0x0)) | (((~(v12408) & ~(v12412)) == 1) ? 0x1 : 0x0)))
  t282 = concat(0x0, ((((((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0) & ((v12423 == 1) ? 0x1 : 0x0)) | (((~(v12408) & ~(v12412)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v12390) & 0x3)))
  t283 = concat(extract<63:8>(v12383), (extract<7:0>(v12383) + zext<?>(v12451)))
  t284 = concat(extract<63:8>(v12383), ((extract<7:0>(v12383) + zext<?>(v12451)) - ((((((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0) & ((v12423 == 1) ? 0x1 : 0x0)) | (((~(v12408) & ~(v12412)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v12390) & 0x3))))
  t285 = (v12597 & v12354)
  t286 = concat(extract<63:8>(v12383), (((extract<7:0>(v12383) + zext<?>(v12451)) - ((((((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0) & ((v12423 == 1) ? 0x1 : 0x0)) | (((~(v12408) & ~(v12412)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v12390) & 0x3))) + 0x9))
  t287 = zext<?>(v12615)
  t288 = (v12616 << 0x3c)
  t289 = (v12599 | v12618)
  t290 = -(v12625)
  t291 = (v12737 - v12654)
  t292 = -(v12654)
  t293 = zext<?>(v14003)
  t294 = zext<?>(v14156)
  t295 = zext<?>(v14309)
  t296 = zext<?>(v14538)
  t297 = zext<?>(v14577)
  t298 = zext<?>(v14768)
  t299 = zext<?>(v14807)
  t300 = zext<?>(v14846)
  t301 = (0x8 + v15006)
  t302 = (0xa + v15006)
  t303 = concat(extract<63:8>(v13235), 0x1)
  t304 = (v15196 ^ v15194)
  t305 = (v15384 ^ v15024)
  t306 = (0x18 + v15386)
  t307 = (v15386 + 0x1a)
  t308 = (v15591 ^ v15024)
  t309 = (0x28 + v15593)
  t310 = (v15593 + 0x2a)
  t311 = (v15798 ^ v15024)
  t312 = (0x40 + v15800)
  t313 = (v15800 + 0x42)
  t314 = (v16005 ^ v15024)
  t315 = (0x50 + v16007)
  t316 = (v16007 + 0x52)
  t317 = (v16212 ^ v15024)
  t318 = (0x60 + v16214)
  t319 = (v16214 + 0x62)
  t320 = (v16419 ^ v15024)
  t321 = (0x70 + v16421)
  t322 = (v16421 + 0x72)
  t323 = (v16626 ^ v15024)
  t324 = (0x80 + v16628)
  t325 = (v16628 + 0x82)
  t326 = (v16833 ^ v15024)
  t327 = (0x98 + v16835)
  t328 = (v16835 + 0x9a)
  t329 = (v17040 ^ v15024)
  t330 = (0xa8 + v17042)
  t331 = (v17042 + 0xaa)
  t332 = (v17247 ^ v15024)
  t333 = (0xb8 + v17249)
  t334 = (v17249 + 0xba)
  t335 = (v17454 ^ v15024)
  t336 = (0xc8 + v17456)
  t337 = (v17456 + 0xca)
  t338 = (v17661 ^ v15024)
  t339 = (0xd8 + v17663)
  t340 = (v17663 + 0xda)
  t341 = (v17868 ^ v15024)
  t342 = (0xf0 + v17870)
  t343 = (v17870 + 0xf2)
  t344 = (v18075 ^ v15024)
  t345 = (0x100 + v18077)
  t346 = (v18077 + 0x102)
  t347 = (v18282 ^ v15024)
  t348 = (0x118 + v18284)
  t349 = (v18284 + 0x11a)
  t350 = (v18489 ^ v15024)
  t351 = (0x1b8 + v18491)
  t352 = (v18491 + 0x1ba)
  t353 = (v18696 ^ v15024)
  t354 = (0x1d0 + v18698)
  t355 = (v18698 + 0x1d2)
  t356 = (v18903 ^ v15024)
  t357 = (0x1e8 + v18905)
  t358 = (v18905 + 0x1ea)
  t359 = (v19088 ^ v19076)
  t360 = (0x130 + v19086)
  t361 = zext<?>(v19355)
  t362 = zext<?>(v19476)
  t363 = zext<?>(v19507)
  t364 = zext<?>(v19868)
  t365 = zext<?>(v19989)
  t366 = zext<?>(v20110)
  t367 = (v23596 * v21207)
  t368 = (v23676 >> 0x24)
  t369 = (v23661 + 0xc)
  t370 = (v23685 & v23693)
  t371 = zext<?>(v23710)
  t372 = (v23711 << 0x24)
  t373 = (v23695 - v23726)
  t374 = (v23728 + v23719)
  t375 = concat(extract<63:8>(v23719), v23658)
  t376 = (0xc + v23818)
  t377 = (v23831 & v23693)
  t378 = (v23818 >> 0x24)
  t379 = zext<?>(v23855)
  t380 = (v23833 - v23726)
  t381 = (v23856 << 0x24)
  t382 = (v23864 + v23872)
  t383 = zext<?>(v23887)
  t384 = concat(extract<63:8>(v23888), (v23658 >> 0x3))
  t385 = zext<?>(v23897)
  t386 = concat(extract<63:8>(v23898), (v23658 >> 0x2))
  t387 = concat(extract<63:8>(v23898), ((v23658 >> 0x2) & 0x4))
  t388 = zext<?>(v23914)
  t389 = concat(extract<63:8>(v23888), ((v23658 >> 0x3) + 0x2))
  t390 = zext<?>(v23925)
  t391 = concat(extract<63:8>(v23888), (((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)))
  t392 = zext<?>(v23936)
  t393 = concat(extract<63:8>(v23888), ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) << 0x3))
  t394 = zext<?>(v23946)
  t395 = concat(extract<63:8>(v23947), (v23658 & 0x7))
  t396 = concat(extract<63:8>(v23947), ((v23658 & 0x7) | ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) << 0x3)))
  t397 = concat(extract<63:8>(v23915), ((v23658 >> 0x3) & 0x7))
  t398 = concat(extract<63:8>(v23926), (((v23658 >> 0x3) + 0x2) & 0x7))
  t399 = concat(extract<63:8>(v23937), ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) & 0x7))
  t400 = concat(extract<63:8>(v23719), (v23658 >> 0x6))
  t401 = concat(extract<63:8>(v23719), ((v23658 >> 0x6) + zext<?>(v24022)))
  t402 = concat(extract<63:8>(v23719), (((v23658 >> 0x6) + zext<?>(v24022)) - zext<?>(v24038)))
  t403 = (v24135 ^ v24131)
  t404 = (v24137 * v24131)
  t405 = (v24148 >> 0x3c)
  t406 = (v24157 >> 0x20)
  t407 = (v24159 >> (zext<64>(extract<7:0>(v24150)) & 0x3f))
  t408 = (v24166 ^ v24144)
  t409 = (v24182 ^ v24180)
  t410 = (v24184 * v24180)
  t411 = (v24195 >> 0x3c)
  t412 = (v24204 >> 0x20)
  t413 = (v24206 >> (zext<64>(extract<7:0>(v24197)) & 0x3f))
  t414 = (v24173 * v24131)
  t415 = (v24213 ^ v24191)
  t416 = (v24224 * v24180)
  t417 = (v24237 ^ v24235)
  t418 = (v24239 * v24235)
  t419 = (v24250 >> 0x3c)
  t420 = (v24259 >> 0x20)
  t421 = (v24261 >> (zext<64>(extract<7:0>(v24252)) & 0x3f))
  t422 = (v24268 ^ v24246)
  t423 = (v24275 * v24235)
  t424 = (v24282 ^ v24220)
  t425 = (v24293 ^ v24286)
  t426 = (v24304 ^ v24302)
  t427 = (v24306 * v24302)
  t428 = (v24317 >> 0x3c)
  t429 = (v24326 >> 0x20)
  t430 = (v24328 >> (zext<64>(extract<7:0>(v24319)) & 0x3f))
  t431 = (v24335 ^ v24313)
  t432 = (v24342 * v24302)
  t433 = (v24349 ^ v24220)
  t434 = (v24360 ^ v24353)
  t435 = concat(extract<63:8>(v23719), ((((v23658 >> 0x6) + zext<?>(v24022)) - zext<?>(v24038)) << 0x6))
  t436 = concat(extract<63:8>(v23947), (((v23658 & 0x7) | ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) << 0x3)) & 0x3f))
  t437 = concat(extract<63:8>(v23947), ((((v23658 & 0x7) | ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) << 0x3)) & 0x3f) | ((((v23658 >> 0x6) + zext<?>(v24022)) - zext<?>(v24038)) << 0x6)))
  t438 = concat(extract<63:8>(v23947), (((((v23658 & 0x7) | ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) << 0x3)) & 0x3f) | ((((v23658 >> 0x6) + zext<?>(v24022)) - zext<?>(v24038)) << 0x6)) + 0x80))
  t439 = (v24231 ^ v24220)
  t440 = (v24435 + v24417)
  t441 = (v24362 | v24295)
  t442 = concat(0x0, ((v24457 == 1) ? 0x1 : 0x0))
  t443 = (v24463 ^ v24461)
  t444 = (v24465 * v24461)
  t445 = (v24476 >> 0x3c)
  t446 = (v24485 >> 0x20)
  t447 = (v24487 >> (zext<64>(extract<7:0>(v24478)) & 0x3f))
  t448 = (v24494 ^ v24472)
  t449 = (v24501 * v24461)
  t450 = (v24508 ^ v24220)
  t451 = concat(0x0, ((v24527 == 1) ? 0x1 : 0x0))
  t452 = zext<?>(v24533)
  t453 = extract<63:56>(v2048)
  t454 = extract<55:48>(v2048)
  t455 = extract<47:40>(v2048)
  t456 = extract<39:32>(v2048)
  t457 = extract<31:24>(v2048)
  t458 = extract<23:16>(v2048)
  t459 = extract<15:8>(v2048)
  t460 = extract<63:56>(v2050)
  t461 = extract<55:48>(v2050)
  t462 = extract<47:40>(v2050)
  t463 = extract<39:32>(v2050)
  t464 = extract<31:24>(v2050)
  t465 = extract<23:16>(v2050)
  t466 = extract<15:8>(v2050)
  t467 = extract<63:56>(v2054)
  t468 = extract<55:48>(v2054)
  t469 = extract<47:40>(v2054)
  t470 = extract<39:32>(v2054)
  t471 = extract<31:24>(v2054)
  t472 = extract<23:16>(v2054)
  t473 = extract<15:8>(v2054)
  t474 = extract<63:56>(v2058)
  t475 = extract<55:48>(v2058)
  t476 = extract<47:40>(v2058)
  t477 = extract<39:32>(v2058)
  t478 = extract<31:24>(v2058)
  t479 = extract<23:16>(v2058)
  t480 = extract<15:8>(v2058)
  t481 = extract<63:56>(v2056)
  t482 = extract<55:48>(v2056)
  t483 = extract<47:40>(v2056)
  t484 = extract<39:32>(v2056)
  t485 = extract<31:24>(v2056)
  t486 = extract<23:16>(v2056)
  t487 = extract<15:8>(v2056)
  t488 = extract<63:56>(v2051)
  t489 = extract<55:48>(v2051)
  t490 = extract<47:40>(v2051)
  t491 = extract<39:32>(v2051)
  t492 = extract<31:24>(v2051)
  t493 = extract<23:16>(v2051)
  t494 = extract<15:8>(v2051)
  t495 = extract<63:56>(v2053)
  t496 = extract<55:48>(v2053)
  t497 = extract<47:40>(v2053)
  t498 = extract<39:32>(v2053)
  t499 = extract<31:24>(v2053)
  t500 = extract<23:16>(v2053)
  t501 = extract<15:8>(v2053)
  t502 = extract<63:56>(v2055)
  t503 = extract<55:48>(v2055)
  t504 = extract<47:40>(v2055)
  t505 = extract<39:32>(v2055)
  t506 = extract<31:24>(v2055)
  t507 = extract<23:16>(v2055)
  t508 = extract<15:8>(v2055)
  t509 = extract<63:56>(v2057)
  t510 = extract<55:48>(v2057)
  t511 = extract<47:40>(v2057)
  t512 = extract<39:32>(v2057)
  t513 = extract<31:24>(v2057)
  t514 = extract<23:16>(v2057)
  t515 = extract<15:8>(v2057)
  t516 = extract<63:56>(v2403)
  t517 = extract<55:48>(v2403)
  t518 = extract<47:40>(v2403)
  t519 = extract<39:32>(v2403)
  t520 = extract<31:24>(v2403)
  t521 = extract<23:16>(v2403)
  t522 = extract<15:8>(v2403)
  t523 = extract<63:56>(v2059)
  t524 = extract<55:48>(v2059)
  t525 = extract<47:40>(v2059)
  t526 = extract<39:32>(v2059)
  t527 = extract<31:24>(v2059)
  t528 = extract<23:16>(v2059)
  t529 = extract<15:8>(v2059)
  t530 = extract<63:56>(v2049)
  t531 = extract<55:48>(v2049)
  t532 = extract<47:40>(v2049)
  t533 = extract<39:32>(v2049)
  t534 = extract<31:24>(v2049)
  t535 = extract<23:16>(v2049)
  t536 = extract<15:8>(v2049)
  t537 = extract<63:56>(v3788)
  t538 = extract<55:48>(v3788)
  t539 = extract<47:40>(v3788)
  t540 = extract<39:32>(v3788)
  t541 = extract<31:24>(v3788)
  t542 = extract<23:16>(v3788)
  t543 = extract<15:8>(v3788)
  t544 = extract<63:56>(v3619)
  t545 = extract<55:48>(v3619)
  t546 = extract<47:40>(v3619)
  t547 = extract<39:32>(v3619)
  t548 = extract<31:24>(v3619)
  t549 = extract<23:16>(v3619)
  t550 = extract<15:8>(v3619)
  t551 = (v4015 - v4022)
  t552 = extract<63:56>(v4063)
  t553 = extract<55:48>(v4063)
  t554 = extract<47:40>(v4063)
  t555 = extract<39:32>(v4063)
  t556 = extract<31:24>(v4063)
  t557 = extract<23:16>(v4063)
  t558 = extract<15:8>(v4063)
  t559 = extract<63:56>(v4076)
  t560 = extract<55:48>(v4076)
  t561 = extract<47:40>(v4076)
  t562 = extract<39:32>(v4076)
  t563 = extract<31:24>(v4076)
  t564 = extract<23:16>(v4076)
  t565 = extract<15:8>(v4076)
  t566 = extract<63:56>(v4091)
  t567 = extract<55:48>(v4091)
  t568 = extract<47:40>(v4091)
  t569 = extract<39:32>(v4091)
  t570 = extract<31:24>(v4091)
  t571 = extract<23:16>(v4091)
  t572 = extract<15:8>(v4091)
  t573 = extract<63:56>(v4104)
  t574 = extract<55:48>(v4104)
  t575 = extract<47:40>(v4104)
  t576 = extract<39:32>(v4104)
  t577 = extract<31:24>(v4104)
  t578 = extract<23:16>(v4104)
  t579 = extract<15:8>(v4104)
  t580 = extract<63:56>(v4132)
  t581 = extract<55:48>(v4132)
  t582 = extract<47:40>(v4132)
  t583 = extract<39:32>(v4132)
  t584 = extract<31:24>(v4132)
  t585 = extract<23:16>(v4132)
  t586 = extract<15:8>(v4132)
  t587 = (extract<31:0>(v4190) & extract<31:0>(v3964))
  t588 = extract<63:56>(v4193)
  t589 = extract<55:48>(v4193)
  t590 = extract<47:40>(v4193)
  t591 = extract<39:32>(v4193)
  t592 = extract<31:24>(v4192)
  t593 = extract<23:16>(v4192)
  t594 = extract<15:8>(v4192)
  t595 = (v4999 - v5006)
  t596 = extract<63:56>(v5632)
  t597 = extract<55:48>(v5632)
  t598 = extract<47:40>(v5632)
  t599 = extract<39:32>(v5632)
  t600 = extract<31:24>(v5632)
  t601 = extract<23:16>(v5632)
  t602 = extract<15:8>(v5632)
  t603 = extract<63:56>(v5640)
  t604 = extract<55:48>(v5640)
  t605 = extract<47:40>(v5640)
  t606 = extract<39:32>(v5640)
  t607 = extract<31:24>(v5640)
  t608 = extract<23:16>(v5640)
  t609 = extract<15:8>(v5640)
  t610 = extract<63:56>(v5855)
  t611 = extract<55:48>(v5855)
  t612 = extract<47:40>(v5855)
  t613 = extract<39:32>(v5855)
  t614 = extract<31:24>(v5855)
  t615 = extract<23:16>(v5855)
  t616 = extract<15:8>(v5855)
  t617 = extract<63:56>(v5935)
  t618 = extract<55:48>(v5935)
  t619 = extract<47:40>(v5935)
  t620 = extract<39:32>(v5935)
  t621 = extract<31:24>(v5935)
  t622 = extract<23:16>(v5935)
  t623 = extract<15:8>(v5935)
  t624 = extract<63:56>(v6081)
  t625 = extract<55:48>(v6081)
  t626 = extract<47:40>(v6081)
  t627 = extract<39:32>(v6081)
  t628 = extract<31:24>(v6081)
  t629 = extract<23:16>(v6081)
  t630 = extract<15:8>(v6081)
  t631 = extract<63:56>(v6271)
  t632 = extract<55:48>(v6271)
  t633 = extract<47:40>(v6271)
  t634 = extract<39:32>(v6271)
  t635 = extract<31:24>(v6271)
  t636 = extract<23:16>(v6271)
  t637 = extract<15:8>(v6271)
  t638 = extract<63:56>(v6962)
  t639 = extract<55:48>(v6962)
  t640 = extract<47:40>(v6962)
  t641 = extract<39:32>(v6962)
  t642 = extract<31:24>(v6962)
  t643 = extract<23:16>(v6962)
  t644 = extract<15:8>(v6962)
  t645 = extract<63:56>(v7213)
  t646 = extract<55:48>(v7213)
  t647 = extract<47:40>(v7213)
  t648 = extract<39:32>(v7213)
  t649 = extract<31:24>(v7213)
  t650 = extract<23:16>(v7213)
  t651 = extract<15:8>(v7213)
  t652 = extract<63:56>(v7221)
  t653 = extract<55:48>(v7221)
  t654 = extract<47:40>(v7221)
  t655 = extract<39:32>(v7221)
  t656 = extract<31:24>(v7221)
  t657 = extract<23:16>(v7221)
  t658 = extract<15:8>(v7221)
  t659 = extract<63:56>(v7253)
  t660 = extract<55:48>(v7253)
  t661 = extract<47:40>(v7253)
  t662 = extract<39:32>(v7253)
  t663 = extract<31:24>(v7253)
  t664 = extract<23:16>(v7253)
  t665 = extract<15:8>(v7253)
  t666 = extract<63:56>(v7251)
  t667 = extract<55:48>(v7251)
  t668 = extract<47:40>(v7251)
  t669 = extract<39:32>(v7251)
  t670 = extract<31:24>(v7251)
  t671 = extract<23:16>(v7251)
  t672 = extract<15:8>(v7251)
  t673 = (extract<31:0>(v7391) * 0x1e0ff9bd)
  t674 = (v7421 ^ 0x85f60866)
  t675 = (extract<31:0>(v7391) * 0x2f)
  t676 = (0x340 >> (zext<32>((extract<7:0>(v7454) ^ 0x89)) & 0x1f))
  t677 = (extract<31:0>(v7391) * 0xffffffc8)
  t678 = ((extract<7:0>(v7474) ^ 0xd9) & extract<7:0>(v7466))
  t679 = extract<63:56>(v7475)
  t680 = extract<55:48>(v7475)
  t681 = extract<47:40>(v7475)
  t682 = extract<39:32>(v7475)
  t683 = extract<31:24>(v7474)
  t684 = extract<23:16>(v7474)
  t685 = extract<15:8>(v7474)
  t686 = extract<63:56>(v7547)
  t687 = extract<55:48>(v7547)
  t688 = extract<47:40>(v7547)
  t689 = extract<39:32>(v7547)
  t690 = extract<31:24>(v7547)
  t691 = extract<23:16>(v7547)
  t692 = extract<15:8>(v7547)
  t693 = extract<63:56>(v7544)
  t694 = extract<55:48>(v7544)
  t695 = extract<47:40>(v7544)
  t696 = extract<39:32>(v7544)
  t697 = extract<31:24>(v7544)
  t698 = extract<23:16>(v7544)
  t699 = extract<15:8>(v7544)
  t700 = extract<63:56>(zext<?>(v7748))
  t701 = extract<55:48>(zext<?>(v7748))
  t702 = extract<47:40>(zext<?>(v7748))
  t703 = extract<39:32>(zext<?>(v7748))
  t704 = extract<31:24>(zext<?>(v7748))
  t705 = extract<23:16>(zext<?>(v7748))
  t706 = extract<15:8>(v7748)
  t707 = extract<63:56>(v7760)
  t708 = extract<55:48>(v7760)
  t709 = extract<47:40>(v7760)
  t710 = extract<39:32>(v7760)
  t711 = extract<31:24>(v7760)
  t712 = extract<23:16>(v7760)
  t713 = extract<63:56>(v7535)
  t714 = extract<55:48>(v7535)
  t715 = extract<47:40>(v7535)
  t716 = extract<39:32>(v7535)
  t717 = extract<31:24>(v7535)
  t718 = extract<23:16>(v7535)
  t719 = extract<15:8>(v7535)
  t720 = extract<63:56>(v7235)
  t721 = extract<55:48>(v7235)
  t722 = extract<47:40>(v7235)
  t723 = extract<39:32>(v7235)
  t724 = extract<31:24>(v7235)
  t725 = extract<23:16>(v7235)
  t726 = extract<15:8>(v7235)
  t727 = extract<63:56>(v7237)
  t728 = extract<55:48>(v7237)
  t729 = extract<47:40>(v7237)
  t730 = extract<39:32>(v7237)
  t731 = extract<31:24>(v7237)
  t732 = extract<23:16>(v7237)
  t733 = extract<15:8>(v7237)
  t734 = extract<63:56>(v7896)
  t735 = extract<55:48>(v7896)
  t736 = extract<47:40>(v7896)
  t737 = extract<39:32>(v7896)
  t738 = extract<31:24>(v7896)
  t739 = extract<23:16>(v7896)
  t740 = extract<15:8>(v7896)
  t741 = extract<63:56>(v7541)
  t742 = extract<55:48>(v7541)
  t743 = extract<47:40>(v7541)
  t744 = extract<39:32>(v7541)
  t745 = extract<31:24>(v7541)
  t746 = extract<23:16>(v7541)
  t747 = extract<15:8>(v7541)
  t748 = extract<63:56>(v8976)
  t749 = extract<55:48>(v8976)
  t750 = extract<47:40>(v8976)
  t751 = extract<39:32>(v8976)
  t752 = extract<31:24>(v8976)
  t753 = extract<23:16>(v8976)
  t754 = extract<15:8>(v8976)
  t755 = extract<31:0>(v9116)
  t756 = (v9118 >> 0x15)
  t757 = (v9176 & 0x1fffff)
  t758 = (v9187 & 0x1fffff)
  t759 = (extract<31:0>(v9224) << 0x15)
  t760 = (v9232 | v9196)
  t761 = extract<63:56>(v9300)
  t762 = extract<55:48>(v9300)
  t763 = extract<47:40>(v9300)
  t764 = extract<39:32>(v9300)
  t765 = extract<31:24>(v9300)
  t766 = extract<23:16>(v9300)
  t767 = extract<15:8>(v9300)
  t768 = extract<63:56>(v9354)
  t769 = extract<55:48>(v9354)
  t770 = extract<47:40>(v9354)
  t771 = extract<39:32>(v9354)
  t772 = extract<31:24>(v9354)
  t773 = extract<23:16>(v9354)
  t774 = extract<15:8>(v9354)
  t775 = extract<63:56>(v9248)
  t776 = extract<55:48>(v9248)
  t777 = extract<47:40>(v9248)
  t778 = extract<39:32>(v9248)
  t779 = extract<31:24>(v9240)
  t780 = extract<23:16>(v9240)
  t781 = extract<15:8>(v9240)
  t782 = (0x3dc3 - v9240)
  t783 = (v9517 + 0x40000000)
  t784 = extract<7:0>(v9240)
  t785 = (v11021 - v11028)
  t786 = (extract<31:0>(v11413) & 0xd0363e3)
  t787 = (v11395 - v11361)
  t788 = (extract<31:0>(v11404) + zext<?>(v11430))
  t789 = (v11395 - v11445)
  t790 = (v11436 - (v11420 + zext<?>(v11454)))
  t791 = (v11460 + 0x681b1f1)
  t792 = extract<63:56>(v11547)
  t793 = extract<55:48>(v11547)
  t794 = extract<47:40>(v11547)
  t795 = extract<39:32>(v11547)
  t796 = extract<31:24>(v11547)
  t797 = extract<23:16>(v11547)
  t798 = extract<15:8>(v11547)
  t799 = extract<63:56>(v12051)
  t800 = extract<55:48>(v12051)
  t801 = extract<47:40>(v12051)
  t802 = extract<39:32>(v12051)
  t803 = extract<31:0>(v12164)
  t804 = (v12166 & 0x3fffffff)
  t805 = (v12177 & 0x1d41136c)
  t806 = (v12180 + v12180)
  t807 = extract<31:0>((0x3d41136c + v11344))
  t808 = (v12197 & 0x3fffffff)
  t809 = -(v12188)
  t810 = extract<31:0>((v11344 + v12209))
  t811 = (v12217 + 0x3d41136c)
  t812 = (v12220 & 0x3fffffff)
  t813 = extract<31:0>(v12239)
  t814 = (v12246 & 0x3fffffff)
  t815 = (extract<31:0>(v12259) & 0xa2cf00b)
  t816 = (v12229 - v12200)
  t817 = (v12200 - v12169)
  t818 = ((extract<31:0>(v12239) + 0x25167805) + zext<?>(v12310))
  t819 = (v12316 - v12266)
  t820 = (v12327 - extract<31:0>(v12289))
  t821 = (v12336 & 0x3fffffff)
  t822 = (v12316 & 0x3fffffff)
  t823 = (v12363 - v12371)
  t824 = (v12266 + extract<31:0>(v12289))
  t825 = (v12371 - v12249)
  t826 = extract<63:56>(v11717)
  t827 = extract<55:48>(v11717)
  t828 = extract<47:40>(v11717)
  t829 = extract<39:32>(v11717)
  t830 = extract<31:24>(v11717)
  t831 = extract<23:16>(v11717)
  t832 = extract<15:8>(v11717)
  t833 = extract<63:56>(v12496)
  t834 = extract<55:48>(v12496)
  t835 = extract<47:40>(v12496)
  t836 = extract<39:32>(v12496)
  t837 = extract<31:24>(v12496)
  t838 = extract<23:16>(v12496)
  t839 = extract<15:8>(v12496)
  t840 = extract<63:56>(v12509)
  t841 = extract<55:48>(v12509)
  t842 = extract<47:40>(v12509)
  t843 = extract<39:32>(v12509)
  t844 = extract<31:24>(v12509)
  t845 = extract<23:16>(v12509)
  t846 = extract<15:8>(v12509)
  t847 = extract<63:56>(v12535)
  t848 = extract<55:48>(v12535)
  t849 = extract<47:40>(v12535)
  t850 = extract<39:32>(v12535)
  t851 = extract<63:56>(v12154)
  t852 = extract<55:48>(v12154)
  t853 = extract<47:40>(v12154)
  t854 = extract<39:32>(v12154)
  t855 = extract<31:24>(v12154)
  t856 = extract<23:16>(v12154)
  t857 = extract<15:8>(v12154)
  t858 = (((extract<7:0>(v12383) + zext<?>(v12451)) - ((((((~(v12283) & ~(v12287)) == 1) ? 0x1 : 0x0) & ((v12423 == 1) ? 0x1 : 0x0)) | (((~(v12408) & ~(v12412)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v12390) & 0x3))) + 0x9)
  t859 = zext<?>(v12614)
  t860 = extract<63:56>(v12877)
  t861 = extract<55:48>(v12877)
  t862 = extract<47:40>(v12877)
  t863 = extract<39:32>(v12877)
  t864 = extract<31:24>(v12877)
  t865 = extract<23:16>(v12877)
  t866 = extract<15:8>(v12877)
  t867 = extract<63:56>(v13223)
  t868 = extract<55:48>(v13223)
  t869 = extract<47:40>(v13223)
  t870 = extract<39:32>(v13223)
  t871 = extract<31:24>(v13223)
  t872 = extract<23:16>(v13223)
  t873 = extract<15:8>(v13223)
  t874 = extract<63:56>(v13235)
  t875 = extract<55:48>(v13235)
  t876 = extract<47:40>(v13235)
  t877 = extract<39:32>(v13235)
  t878 = extract<31:24>(v13235)
  t879 = extract<23:16>(v13235)
  t880 = extract<15:8>(v13235)
  t881 = extract<63:56>(v13243)
  t882 = extract<55:48>(v13243)
  t883 = extract<47:40>(v13243)
  t884 = extract<39:32>(v13243)
  t885 = extract<31:24>(v13243)
  t886 = extract<23:16>(v13243)
  t887 = extract<15:8>(v13243)
  t888 = extract<63:56>(v13255)
  t889 = extract<55:48>(v13255)
  t890 = extract<47:40>(v13255)
  t891 = extract<39:32>(v13255)
  t892 = extract<63:56>(v13523)
  t893 = extract<55:48>(v13523)
  t894 = extract<47:40>(v13523)
  t895 = extract<39:32>(v13523)
  t896 = extract<63:56>(v13570)
  t897 = extract<55:48>(v13570)
  t898 = extract<47:40>(v13570)
  t899 = extract<39:32>(v13570)
  t900 = extract<63:56>(v13273)
  t901 = extract<55:48>(v13273)
  t902 = extract<47:40>(v13273)
  t903 = extract<39:32>(v13273)
  t904 = extract<31:24>(v13273)
  t905 = extract<23:16>(v13273)
  t906 = extract<15:8>(v13273)
  t907 = extract<63:56>(v13648)
  t908 = extract<55:48>(v13648)
  t909 = extract<47:40>(v13648)
  t910 = extract<39:32>(v13648)
  t911 = extract<63:56>(v13257)
  t912 = extract<55:48>(v13257)
  t913 = extract<47:40>(v13257)
  t914 = extract<39:32>(v13257)
  t915 = extract<31:24>(v13257)
  t916 = extract<23:16>(v13257)
  t917 = extract<15:8>(v13257)
  t918 = extract<63:56>(v13259)
  t919 = extract<55:48>(v13259)
  t920 = extract<47:40>(v13259)
  t921 = extract<39:32>(v13259)
  t922 = extract<31:24>(v13259)
  t923 = extract<23:16>(v13259)
  t924 = extract<15:8>(v13259)
  t925 = extract<63:56>(v13645)
  t926 = extract<55:48>(v13645)
  t927 = extract<47:40>(v13645)
  t928 = extract<39:32>(v13645)
  t929 = extract<31:24>(v13645)
  t930 = extract<23:16>(v13645)
  t931 = extract<15:8>(v13645)
  t932 = extract<63:56>(v13275)
  t933 = extract<55:48>(v13275)
  t934 = extract<47:40>(v13275)
  t935 = extract<39:32>(v13275)
  t936 = extract<31:24>(v13275)
  t937 = extract<23:16>(v13275)
  t938 = extract<15:8>(v13275)
  t939 = extract<63:56>(v13279)
  t940 = extract<55:48>(v13279)
  t941 = extract<47:40>(v13279)
  t942 = extract<39:32>(v13279)
  t943 = extract<31:24>(v13279)
  t944 = extract<23:16>(v13279)
  t945 = extract<15:8>(v13279)
  t946 = concat(v13336, v13337, v13338, v13339, v13340, v13341, v13342, v13343, v13317, v13318, v13319, v13320, v13321, v13322, v13323, v13324)
  t947 = concat(v13407, v13408, v13409, v13410, v13411, v13412, v13413, v13414, v13396, v13397, v13398, v13399, v13400, v13401, v13402, v13403)
  t948 = concat(v13513, v13514, v13515, v13516, v13517, v13518, v13519, v13520, v13475, v13476, v13477, v13478, v13479, v13480, v13481, v13482)
  t949 = concat(v13703, v13704, v13705, v13706, v13707, v13708, v13709, v13710, v13692, v13693, v13694, v13695, v13696, v13697, v13698, v13699)
  t950 = concat(v13725, v13726, v13727, v13728, v13729, v13730, v13731, v13732, v13714, v13715, v13716, v13717, v13718, v13719, v13720, v13721)
  t951 = concat(v13826, v13827, v13828, v13829, v13830, v13831, v13832, v13833, v13807, v13808, v13809, v13810, v13811, v13812, v13813, v13814)
  t952 = concat(v13856, v13857, v13858, v13859, v13860, v13861, v13862, v13863, v13837, v13838, v13839, v13840, v13841, v13842, v13843, v13844)
  t953 = concat(v13867, v13868, v13869, v13870, v13871, v13872, v13873, v13874, v13848, v13849, v13850, v13851, v13852, v13853, v13854, v13855)
  t954 = extract<63:56>(v15018)
  t955 = extract<55:48>(v15018)
  t956 = extract<47:40>(v15018)
  t957 = extract<39:32>(v15018)
  t958 = extract<31:24>(v15018)
  t959 = extract<23:16>(v15018)
  t960 = extract<15:8>(v15018)
  t961 = extract<63:56>(v15008)
  t962 = extract<55:48>(v15008)
  t963 = extract<47:40>(v15008)
  t964 = extract<39:32>(v15008)
  t965 = extract<31:24>(v15008)
  t966 = extract<23:16>(v15008)
  t967 = extract<15:8>(v15008)
  t968 = extract<63:56>(v15010)
  t969 = extract<55:48>(v15010)
  t970 = extract<47:40>(v15010)
  t971 = extract<39:32>(v15010)
  t972 = extract<31:24>(v15010)
  t973 = extract<23:16>(v15010)
  t974 = extract<15:8>(v15010)
  t975 = extract<63:56>(v15022)
  t976 = extract<55:48>(v15022)
  t977 = extract<47:40>(v15022)
  t978 = extract<39:32>(v15022)
  t979 = extract<31:24>(v15022)
  t980 = extract<23:16>(v15022)
  t981 = extract<15:8>(v15022)
  t982 = extract<63:56>(v15020)
  t983 = extract<55:48>(v15020)
  t984 = extract<47:40>(v15020)
  t985 = extract<39:32>(v15020)
  t986 = extract<31:24>(v15020)
  t987 = extract<23:16>(v15020)
  t988 = extract<15:8>(v15020)
  t989 = extract<63:56>(v15236)
  t990 = extract<55:48>(v15236)
  t991 = extract<47:40>(v15236)
  t992 = extract<39:32>(v15236)
  t993 = extract<31:24>(v15236)
  t994 = extract<23:16>(v15236)
  t995 = extract<15:8>(v15236)
  t996 = extract<63:56>(v15175)
  t997 = extract<55:48>(v15175)
  t998 = extract<47:40>(v15175)
  t999 = extract<39:32>(v15175)
  t1000 = extract<31:24>(v15175)
  t1001 = extract<23:16>(v15175)
  t1002 = extract<15:8>(v15175)
  t1003 = extract<63:56>(v15024)
  t1004 = extract<55:48>(v15024)
  t1005 = extract<47:40>(v15024)
  t1006 = extract<39:32>(v15024)
  t1007 = extract<31:24>(v15024)
  t1008 = extract<23:16>(v15024)
  t1009 = extract<15:8>(v15024)
  t1010 = extract<63:56>(v15006)
  t1011 = extract<55:48>(v15006)
  t1012 = extract<47:40>(v15006)
  t1013 = extract<39:32>(v15006)
  t1014 = extract<31:24>(v15006)
  t1015 = extract<23:16>(v15006)
  t1016 = extract<15:8>(v15006)
  t1017 = extract<63:56>(v15145)
  t1018 = extract<55:48>(v15145)
  t1019 = extract<47:40>(v15145)
  t1020 = extract<39:32>(v15145)
  t1021 = extract<31:24>(v15145)
  t1022 = extract<23:16>(v15145)
  t1023 = extract<15:8>(v15145)
  t1024 = extract<63:56>(v15509)
  t1025 = extract<55:48>(v15509)
  t1026 = extract<47:40>(v15509)
  t1027 = extract<39:32>(v15509)
  t1028 = extract<31:24>(v15509)
  t1029 = extract<23:16>(v15509)
  t1030 = extract<15:8>(v15509)
  t1031 = extract<63:56>(v15458)
  t1032 = extract<55:48>(v15458)
  t1033 = extract<47:40>(v15458)
  t1034 = extract<39:32>(v15458)
  t1035 = extract<31:24>(v15458)
  t1036 = extract<23:16>(v15458)
  t1037 = extract<15:8>(v15458)
  t1038 = extract<63:56>(v15422)
  t1039 = extract<55:48>(v15422)
  t1040 = extract<47:40>(v15422)
  t1041 = extract<39:32>(v15422)
  t1042 = extract<31:24>(v15422)
  t1043 = extract<23:16>(v15422)
  t1044 = extract<15:8>(v15422)
  t1045 = extract<63:56>(v15716)
  t1046 = extract<55:48>(v15716)
  t1047 = extract<47:40>(v15716)
  t1048 = extract<39:32>(v15716)
  t1049 = extract<31:24>(v15716)
  t1050 = extract<23:16>(v15716)
  t1051 = extract<15:8>(v15716)
  t1052 = extract<63:56>(v15665)
  t1053 = extract<55:48>(v15665)
  t1054 = extract<47:40>(v15665)
  t1055 = extract<39:32>(v15665)
  t1056 = extract<31:24>(v15665)
  t1057 = extract<23:16>(v15665)
  t1058 = extract<15:8>(v15665)
  t1059 = extract<63:56>(v15629)
  t1060 = extract<55:48>(v15629)
  t1061 = extract<47:40>(v15629)
  t1062 = extract<39:32>(v15629)
  t1063 = extract<31:24>(v15629)
  t1064 = extract<23:16>(v15629)
  t1065 = extract<15:8>(v15629)
  t1066 = extract<63:56>(v15923)
  t1067 = extract<55:48>(v15923)
  t1068 = extract<47:40>(v15923)
  t1069 = extract<39:32>(v15923)
  t1070 = extract<31:24>(v15923)
  t1071 = extract<23:16>(v15923)
  t1072 = extract<15:8>(v15923)
  t1073 = extract<63:56>(v15872)
  t1074 = extract<55:48>(v15872)
  t1075 = extract<47:40>(v15872)
  t1076 = extract<39:32>(v15872)
  t1077 = extract<31:24>(v15872)
  t1078 = extract<23:16>(v15872)
  t1079 = extract<15:8>(v15872)
  t1080 = extract<63:56>(v15836)
  t1081 = extract<55:48>(v15836)
  t1082 = extract<47:40>(v15836)
  t1083 = extract<39:32>(v15836)
  t1084 = extract<31:24>(v15836)
  t1085 = extract<23:16>(v15836)
  t1086 = extract<15:8>(v15836)
  t1087 = extract<63:56>(v16130)
  t1088 = extract<55:48>(v16130)
  t1089 = extract<47:40>(v16130)
  t1090 = extract<39:32>(v16130)
  t1091 = extract<31:24>(v16130)
  t1092 = extract<23:16>(v16130)
  t1093 = extract<15:8>(v16130)
  t1094 = extract<63:56>(v16079)
  t1095 = extract<55:48>(v16079)
  t1096 = extract<47:40>(v16079)
  t1097 = extract<39:32>(v16079)
  t1098 = extract<31:24>(v16079)
  t1099 = extract<23:16>(v16079)
  t1100 = extract<15:8>(v16079)
  t1101 = extract<63:56>(v16043)
  t1102 = extract<55:48>(v16043)
  t1103 = extract<47:40>(v16043)
  t1104 = extract<39:32>(v16043)
  t1105 = extract<31:24>(v16043)
  t1106 = extract<23:16>(v16043)
  t1107 = extract<15:8>(v16043)
  t1108 = extract<63:56>(v16337)
  t1109 = extract<55:48>(v16337)
  t1110 = extract<47:40>(v16337)
  t1111 = extract<39:32>(v16337)
  t1112 = extract<31:24>(v16337)
  t1113 = extract<23:16>(v16337)
  t1114 = extract<15:8>(v16337)
  t1115 = extract<63:56>(v16286)
  t1116 = extract<55:48>(v16286)
  t1117 = extract<47:40>(v16286)
  t1118 = extract<39:32>(v16286)
  t1119 = extract<31:24>(v16286)
  t1120 = extract<23:16>(v16286)
  t1121 = extract<15:8>(v16286)
  t1122 = extract<63:56>(v16250)
  t1123 = extract<55:48>(v16250)
  t1124 = extract<47:40>(v16250)
  t1125 = extract<39:32>(v16250)
  t1126 = extract<31:24>(v16250)
  t1127 = extract<23:16>(v16250)
  t1128 = extract<15:8>(v16250)
  t1129 = extract<63:56>(v16544)
  t1130 = extract<55:48>(v16544)
  t1131 = extract<47:40>(v16544)
  t1132 = extract<39:32>(v16544)
  t1133 = extract<31:24>(v16544)
  t1134 = extract<23:16>(v16544)
  t1135 = extract<15:8>(v16544)
  t1136 = extract<63:56>(v16493)
  t1137 = extract<55:48>(v16493)
  t1138 = extract<47:40>(v16493)
  t1139 = extract<39:32>(v16493)
  t1140 = extract<31:24>(v16493)
  t1141 = extract<23:16>(v16493)
  t1142 = extract<15:8>(v16493)
  t1143 = extract<63:56>(v16457)
  t1144 = extract<55:48>(v16457)
  t1145 = extract<47:40>(v16457)
  t1146 = extract<39:32>(v16457)
  t1147 = extract<31:24>(v16457)
  t1148 = extract<23:16>(v16457)
  t1149 = extract<15:8>(v16457)
  t1150 = extract<63:56>(v16751)
  t1151 = extract<55:48>(v16751)
  t1152 = extract<47:40>(v16751)
  t1153 = extract<39:32>(v16751)
  t1154 = extract<31:24>(v16751)
  t1155 = extract<23:16>(v16751)
  t1156 = extract<15:8>(v16751)
  t1157 = extract<63:56>(v16700)
  t1158 = extract<55:48>(v16700)
  t1159 = extract<47:40>(v16700)
  t1160 = extract<39:32>(v16700)
  t1161 = extract<31:24>(v16700)
  t1162 = extract<23:16>(v16700)
  t1163 = extract<15:8>(v16700)
  t1164 = extract<63:56>(v16664)
  t1165 = extract<55:48>(v16664)
  t1166 = extract<47:40>(v16664)
  t1167 = extract<39:32>(v16664)
  t1168 = extract<31:24>(v16664)
  t1169 = extract<23:16>(v16664)
  t1170 = extract<15:8>(v16664)
  t1171 = extract<63:56>(v16958)
  t1172 = extract<55:48>(v16958)
  t1173 = extract<47:40>(v16958)
  t1174 = extract<39:32>(v16958)
  t1175 = extract<31:24>(v16958)
  t1176 = extract<23:16>(v16958)
  t1177 = extract<15:8>(v16958)
  t1178 = extract<63:56>(v16907)
  t1179 = extract<55:48>(v16907)
  t1180 = extract<47:40>(v16907)
  t1181 = extract<39:32>(v16907)
  t1182 = extract<31:24>(v16907)
  t1183 = extract<23:16>(v16907)
  t1184 = extract<15:8>(v16907)
  t1185 = extract<63:56>(v16871)
  t1186 = extract<55:48>(v16871)
  t1187 = extract<47:40>(v16871)
  t1188 = extract<39:32>(v16871)
  t1189 = extract<31:24>(v16871)
  t1190 = extract<23:16>(v16871)
  t1191 = extract<15:8>(v16871)
  t1192 = extract<63:56>(v17165)
  t1193 = extract<55:48>(v17165)
  t1194 = extract<47:40>(v17165)
  t1195 = extract<39:32>(v17165)
  t1196 = extract<31:24>(v17165)
  t1197 = extract<23:16>(v17165)
  t1198 = extract<15:8>(v17165)
  t1199 = extract<63:56>(v17114)
  t1200 = extract<55:48>(v17114)
  t1201 = extract<47:40>(v17114)
  t1202 = extract<39:32>(v17114)
  t1203 = extract<31:24>(v17114)
  t1204 = extract<23:16>(v17114)
  t1205 = extract<15:8>(v17114)
  t1206 = extract<63:56>(v17078)
  t1207 = extract<55:48>(v17078)
  t1208 = extract<47:40>(v17078)
  t1209 = extract<39:32>(v17078)
  t1210 = extract<31:24>(v17078)
  t1211 = extract<23:16>(v17078)
  t1212 = extract<15:8>(v17078)
  t1213 = extract<63:56>(v17372)
  t1214 = extract<55:48>(v17372)
  t1215 = extract<47:40>(v17372)
  t1216 = extract<39:32>(v17372)
  t1217 = extract<31:24>(v17372)
  t1218 = extract<23:16>(v17372)
  t1219 = extract<15:8>(v17372)
  t1220 = extract<63:56>(v17321)
  t1221 = extract<55:48>(v17321)
  t1222 = extract<47:40>(v17321)
  t1223 = extract<39:32>(v17321)
  t1224 = extract<31:24>(v17321)
  t1225 = extract<23:16>(v17321)
  t1226 = extract<15:8>(v17321)
  t1227 = extract<63:56>(v17285)
  t1228 = extract<55:48>(v17285)
  t1229 = extract<47:40>(v17285)
  t1230 = extract<39:32>(v17285)
  t1231 = extract<31:24>(v17285)
  t1232 = extract<23:16>(v17285)
  t1233 = extract<15:8>(v17285)
  t1234 = extract<63:56>(v17579)
  t1235 = extract<55:48>(v17579)
  t1236 = extract<47:40>(v17579)
  t1237 = extract<39:32>(v17579)
  t1238 = extract<31:24>(v17579)
  t1239 = extract<23:16>(v17579)
  t1240 = extract<15:8>(v17579)
  t1241 = extract<63:56>(v17528)
  t1242 = extract<55:48>(v17528)
  t1243 = extract<47:40>(v17528)
  t1244 = extract<39:32>(v17528)
  t1245 = extract<31:24>(v17528)
  t1246 = extract<23:16>(v17528)
  t1247 = extract<15:8>(v17528)
  t1248 = extract<63:56>(v17492)
  t1249 = extract<55:48>(v17492)
  t1250 = extract<47:40>(v17492)
  t1251 = extract<39:32>(v17492)
  t1252 = extract<31:24>(v17492)
  t1253 = extract<23:16>(v17492)
  t1254 = extract<15:8>(v17492)
  t1255 = extract<63:56>(v17786)
  t1256 = extract<55:48>(v17786)
  t1257 = extract<47:40>(v17786)
  t1258 = extract<39:32>(v17786)
  t1259 = extract<31:24>(v17786)
  t1260 = extract<23:16>(v17786)
  t1261 = extract<15:8>(v17786)
  t1262 = extract<63:56>(v17735)
  t1263 = extract<55:48>(v17735)
  t1264 = extract<47:40>(v17735)
  t1265 = extract<39:32>(v17735)
  t1266 = extract<31:24>(v17735)
  t1267 = extract<23:16>(v17735)
  t1268 = extract<15:8>(v17735)
  t1269 = extract<63:56>(v17699)
  t1270 = extract<55:48>(v17699)
  t1271 = extract<47:40>(v17699)
  t1272 = extract<39:32>(v17699)
  t1273 = extract<31:24>(v17699)
  t1274 = extract<23:16>(v17699)
  t1275 = extract<15:8>(v17699)
  t1276 = extract<63:56>(v17993)
  t1277 = extract<55:48>(v17993)
  t1278 = extract<47:40>(v17993)
  t1279 = extract<39:32>(v17993)
  t1280 = extract<31:24>(v17993)
  t1281 = extract<23:16>(v17993)
  t1282 = extract<15:8>(v17993)
  t1283 = extract<63:56>(v17942)
  t1284 = extract<55:48>(v17942)
  t1285 = extract<47:40>(v17942)
  t1286 = extract<39:32>(v17942)
  t1287 = extract<31:24>(v17942)
  t1288 = extract<23:16>(v17942)
  t1289 = extract<15:8>(v17942)
  t1290 = extract<63:56>(v17906)
  t1291 = extract<55:48>(v17906)
  t1292 = extract<47:40>(v17906)
  t1293 = extract<39:32>(v17906)
  t1294 = extract<31:24>(v17906)
  t1295 = extract<23:16>(v17906)
  t1296 = extract<15:8>(v17906)
  t1297 = extract<63:56>(v18200)
  t1298 = extract<55:48>(v18200)
  t1299 = extract<47:40>(v18200)
  t1300 = extract<39:32>(v18200)
  t1301 = extract<31:24>(v18200)
  t1302 = extract<23:16>(v18200)
  t1303 = extract<15:8>(v18200)
  t1304 = extract<63:56>(v18149)
  t1305 = extract<55:48>(v18149)
  t1306 = extract<47:40>(v18149)
  t1307 = extract<39:32>(v18149)
  t1308 = extract<31:24>(v18149)
  t1309 = extract<23:16>(v18149)
  t1310 = extract<15:8>(v18149)
  t1311 = extract<63:56>(v18113)
  t1312 = extract<55:48>(v18113)
  t1313 = extract<47:40>(v18113)
  t1314 = extract<39:32>(v18113)
  t1315 = extract<31:24>(v18113)
  t1316 = extract<23:16>(v18113)
  t1317 = extract<15:8>(v18113)
  t1318 = extract<63:56>(v18407)
  t1319 = extract<55:48>(v18407)
  t1320 = extract<47:40>(v18407)
  t1321 = extract<39:32>(v18407)
  t1322 = extract<31:24>(v18407)
  t1323 = extract<23:16>(v18407)
  t1324 = extract<15:8>(v18407)
  t1325 = extract<63:56>(v18356)
  t1326 = extract<55:48>(v18356)
  t1327 = extract<47:40>(v18356)
  t1328 = extract<39:32>(v18356)
  t1329 = extract<31:24>(v18356)
  t1330 = extract<23:16>(v18356)
  t1331 = extract<15:8>(v18356)
  t1332 = extract<63:56>(v18320)
  t1333 = extract<55:48>(v18320)
  t1334 = extract<47:40>(v18320)
  t1335 = extract<39:32>(v18320)
  t1336 = extract<31:24>(v18320)
  t1337 = extract<23:16>(v18320)
  t1338 = extract<15:8>(v18320)
  t1339 = extract<63:56>(v18614)
  t1340 = extract<55:48>(v18614)
  t1341 = extract<47:40>(v18614)
  t1342 = extract<39:32>(v18614)
  t1343 = extract<31:24>(v18614)
  t1344 = extract<23:16>(v18614)
  t1345 = extract<15:8>(v18614)
  t1346 = extract<63:56>(v18563)
  t1347 = extract<55:48>(v18563)
  t1348 = extract<47:40>(v18563)
  t1349 = extract<39:32>(v18563)
  t1350 = extract<31:24>(v18563)
  t1351 = extract<23:16>(v18563)
  t1352 = extract<15:8>(v18563)
  t1353 = extract<63:56>(v18527)
  t1354 = extract<55:48>(v18527)
  t1355 = extract<47:40>(v18527)
  t1356 = extract<39:32>(v18527)
  t1357 = extract<31:24>(v18527)
  t1358 = extract<23:16>(v18527)
  t1359 = extract<15:8>(v18527)
  t1360 = extract<63:56>(v18821)
  t1361 = extract<55:48>(v18821)
  t1362 = extract<47:40>(v18821)
  t1363 = extract<39:32>(v18821)
  t1364 = extract<31:24>(v18821)
  t1365 = extract<23:16>(v18821)
  t1366 = extract<15:8>(v18821)
  t1367 = extract<63:56>(v18770)
  t1368 = extract<55:48>(v18770)
  t1369 = extract<47:40>(v18770)
  t1370 = extract<39:32>(v18770)
  t1371 = extract<31:24>(v18770)
  t1372 = extract<23:16>(v18770)
  t1373 = extract<15:8>(v18770)
  t1374 = extract<63:56>(v18734)
  t1375 = extract<55:48>(v18734)
  t1376 = extract<47:40>(v18734)
  t1377 = extract<39:32>(v18734)
  t1378 = extract<31:24>(v18734)
  t1379 = extract<23:16>(v18734)
  t1380 = extract<15:8>(v18734)
  t1381 = extract<63:56>(v19026)
  t1382 = extract<55:48>(v19026)
  t1383 = extract<47:40>(v19026)
  t1384 = extract<39:32>(v19026)
  t1385 = extract<31:24>(v19026)
  t1386 = extract<23:16>(v19026)
  t1387 = extract<15:8>(v19026)
  t1388 = extract<63:56>(v18975)
  t1389 = extract<55:48>(v18975)
  t1390 = extract<47:40>(v18975)
  t1391 = extract<39:32>(v18975)
  t1392 = extract<31:24>(v18975)
  t1393 = extract<23:16>(v18975)
  t1394 = extract<15:8>(v18975)
  t1395 = extract<63:56>(v19114)
  t1396 = extract<55:48>(v19114)
  t1397 = extract<47:40>(v19114)
  t1398 = extract<39:32>(v19114)
  t1399 = extract<31:24>(v19114)
  t1400 = extract<23:16>(v19114)
  t1401 = extract<15:8>(v19114)
  t1402 = extract<63:56>(v19127)
  t1403 = extract<55:48>(v19127)
  t1404 = extract<47:40>(v19127)
  t1405 = extract<39:32>(v19127)
  t1406 = extract<31:24>(v19127)
  t1407 = extract<23:16>(v19127)
  t1408 = extract<15:8>(v19127)
  t1409 = extract<63:56>(v19218)
  t1410 = extract<55:48>(v19218)
  t1411 = extract<47:40>(v19218)
  t1412 = extract<39:32>(v19218)
  t1413 = extract<31:24>(v19218)
  t1414 = extract<23:16>(v19218)
  t1415 = extract<15:8>(v19218)
  t1416 = extract<63:56>(v19216)
  t1417 = extract<55:48>(v19216)
  t1418 = extract<47:40>(v19216)
  t1419 = extract<39:32>(v19216)
  t1420 = extract<31:24>(v19216)
  t1421 = extract<23:16>(v19216)
  t1422 = extract<15:8>(v19216)
  t1423 = extract<63:56>(v19212)
  t1424 = extract<55:48>(v19212)
  t1425 = extract<47:40>(v19212)
  t1426 = extract<39:32>(v19212)
  t1427 = extract<31:24>(v19212)
  t1428 = extract<23:16>(v19212)
  t1429 = extract<15:8>(v19212)
  t1430 = extract<63:56>(v19214)
  t1431 = extract<55:48>(v19214)
  t1432 = extract<47:40>(v19214)
  t1433 = extract<39:32>(v19214)
  t1434 = extract<31:24>(v19214)
  t1435 = extract<23:16>(v19214)
  t1436 = extract<15:8>(v19214)
  t1437 = extract<63:56>(v19220)
  t1438 = extract<55:48>(v19220)
  t1439 = extract<47:40>(v19220)
  t1440 = extract<39:32>(v19220)
  t1441 = extract<31:24>(v19220)
  t1442 = extract<23:16>(v19220)
  t1443 = extract<15:8>(v19220)
  t1444 = concat(v19297, v19298, v19299, v19300, v19301, v19302, v19303, v19304, v19286, v19287, v19288, v19289, v19290, v19291, v19292, v19293)
  t1445 = concat(v14811, v14812, v14813, v14814, v14815, v14816, v14817, v14818, v19275, v19276, v19277, v19278, v19279, v19280, v19281, v19282)
  t1446 = concat(v19264, v19265, v19266, v19267, v19268, v19269, v19270, v19271, v14780, v14781, v14782, v14783, v14784, v14785, v14786, v14787)
  t1447 = concat(v14313, v14314, v14315, v14316, v14317, v14318, v14319, v14320, v19234, v19235, v19236, v19237, v19238, v19239, v19240, v19241)
  t1448 = concat(v19223, v19224, v19225, v19226, v19227, v19228, v19229, v19230, v14168, v14169, v14170, v14171, v14172, v14173, v14174, v14175)
  t1449 = concat(v14007, v14008, v14009, v14010, v14011, v14012, v14013, v14014, v19029, v19030, v19031, v19032, v19033, v19034, v19035, v19036)
  t1450 = extract<63:56>(v20161)
  t1451 = extract<55:48>(v20161)
  t1452 = extract<47:40>(v20161)
  t1453 = extract<39:32>(v20161)
  t1454 = extract<31:24>(v20161)
  t1455 = extract<23:16>(v20161)
  t1456 = extract<15:8>(v20161)
  t1457 = extract<63:56>(v20199)
  t1458 = extract<55:48>(v20199)
  t1459 = extract<47:40>(v20199)
  t1460 = extract<39:32>(v20199)
  t1461 = extract<31:24>(v20199)
  t1462 = extract<23:16>(v20199)
  t1463 = extract<15:8>(v20199)
  t1464 = extract<63:56>(v20211)
  t1465 = extract<55:48>(v20211)
  t1466 = extract<47:40>(v20211)
  t1467 = extract<39:32>(v20211)
  t1468 = extract<31:24>(v20211)
  t1469 = extract<23:16>(v20211)
  t1470 = extract<15:8>(v20211)
  t1471 = extract<63:56>(v20219)
  t1472 = extract<55:48>(v20219)
  t1473 = extract<47:40>(v20219)
  t1474 = extract<39:32>(v20219)
  t1475 = extract<31:24>(v20219)
  t1476 = extract<23:16>(v20219)
  t1477 = extract<15:8>(v20219)
  t1478 = extract<63:56>(v20249)
  t1479 = extract<55:48>(v20249)
  t1480 = extract<47:40>(v20249)
  t1481 = extract<39:32>(v20249)
  t1482 = extract<31:24>(v20249)
  t1483 = extract<23:16>(v20249)
  t1484 = extract<15:8>(v20249)
  t1485 = extract<63:56>(v20233)
  t1486 = extract<55:48>(v20233)
  t1487 = extract<47:40>(v20233)
  t1488 = extract<39:32>(v20233)
  t1489 = extract<31:24>(v20233)
  t1490 = extract<23:16>(v20233)
  t1491 = extract<15:8>(v20233)
  t1492 = extract<63:56>(v20235)
  t1493 = extract<55:48>(v20235)
  t1494 = extract<47:40>(v20235)
  t1495 = extract<39:32>(v20235)
  t1496 = extract<31:24>(v20235)
  t1497 = extract<23:16>(v20235)
  t1498 = extract<15:8>(v20235)
  t1499 = extract<63:56>(v20610)
  t1500 = extract<55:48>(v20610)
  t1501 = extract<47:40>(v20610)
  t1502 = extract<39:32>(v20610)
  t1503 = extract<31:24>(v20610)
  t1504 = extract<23:16>(v20610)
  t1505 = extract<15:8>(v20610)
  t1506 = extract<63:56>(v20251)
  t1507 = extract<55:48>(v20251)
  t1508 = extract<47:40>(v20251)
  t1509 = extract<39:32>(v20251)
  t1510 = extract<31:24>(v20251)
  t1511 = extract<23:16>(v20251)
  t1512 = extract<15:8>(v20251)
  t1513 = extract<63:56>(v21207)
  t1514 = extract<55:48>(v21207)
  t1515 = extract<47:40>(v21207)
  t1516 = extract<39:32>(v21207)
  t1517 = extract<31:24>(v21207)
  t1518 = extract<23:16>(v21207)
  t1519 = extract<15:8>(v21207)
  t1520 = extract<63:56>(v21246)
  t1521 = extract<55:48>(v21246)
  t1522 = extract<47:40>(v21246)
  t1523 = extract<39:32>(v21246)
  t1524 = extract<31:24>(v21246)
  t1525 = extract<23:16>(v21246)
  t1526 = extract<15:8>(v21246)
  t1527 = extract<63:56>(v21259)
  t1528 = extract<55:48>(v21259)
  t1529 = extract<47:40>(v21259)
  t1530 = extract<39:32>(v21259)
  t1531 = extract<31:24>(v21259)
  t1532 = extract<23:16>(v21259)
  t1533 = extract<15:8>(v21259)
  t1534 = extract<63:56>(v21324)
  t1535 = extract<55:48>(v21324)
  t1536 = extract<47:40>(v21324)
  t1537 = extract<39:32>(v21324)
  t1538 = extract<31:24>(v21324)
  t1539 = extract<23:16>(v21324)
  t1540 = extract<15:8>(v21324)
  t1541 = extract<63:56>(v21337)
  t1542 = extract<55:48>(v21337)
  t1543 = extract<47:40>(v21337)
  t1544 = extract<39:32>(v21337)
  t1545 = extract<31:24>(v21337)
  t1546 = extract<23:16>(v21337)
  t1547 = extract<15:8>(v21337)
  t1548 = extract<63:56>(v23598)
  t1549 = extract<55:48>(v23598)
  t1550 = extract<47:40>(v23598)
  t1551 = extract<39:32>(v23598)
  t1552 = extract<31:24>(v23598)
  t1553 = extract<23:16>(v23598)
  t1554 = extract<15:8>(v23598)
  t1555 = extract<63:56>(v23648)
  t1556 = extract<55:48>(v23648)
  t1557 = extract<47:40>(v23648)
  t1558 = extract<39:32>(v23648)
  t1559 = extract<31:24>(v23648)
  t1560 = extract<23:16>(v23648)
  t1561 = extract<15:8>(v23648)
  t1562 = extract<63:56>(v23661)
  t1563 = extract<55:48>(v23661)
  t1564 = extract<47:40>(v23661)
  t1565 = extract<39:32>(v23661)
  t1566 = extract<31:24>(v23661)
  t1567 = extract<23:16>(v23661)
  t1568 = extract<15:8>(v23661)
  t1569 = (v23695 - 0xc)
  t1570 = (extract<31:0>(v23678) + zext<?>(v23704))
  t1571 = extract<63:56>(v23818)
  t1572 = extract<55:48>(v23818)
  t1573 = extract<47:40>(v23818)
  t1574 = extract<39:32>(v23818)
  t1575 = extract<31:24>(v23818)
  t1576 = extract<23:16>(v23818)
  t1577 = extract<15:8>(v23818)
  t1578 = (v23833 - 0xc)
  t1579 = (extract<31:0>(v23840) + zext<?>(v23849))
  t1580 = extract<31:0>(v23792)
  t1581 = extract<31:0>(v23890)
  t1582 = extract<31:0>(v23917)
  t1583 = extract<31:0>(v23928)
  t1584 = ((((v23658 >> 0x3) + 0x2) & 0x7) - ((v23658 >> 0x3) & 0x7))
  t1585 = ((((v23658 >> 0x3) + 0x2) & 0x7) - ((((v23658 >> 0x3) + 0x2) + ((v23658 >> 0x2) & 0x4)) & 0x7))
  t1586 = extract<63:56>(v24417)
  t1587 = extract<55:48>(v24417)
  t1588 = extract<47:40>(v24417)
  t1589 = extract<39:32>(v24417)
  t1590 = extract<31:24>(v24417)
  t1591 = extract<23:16>(v24417)
  t1592 = extract<15:8>(v24417)
  t1593 = (v24512 - v24519)
  t1594 = (extract<31:0>(v24531) & extract<31:0>(v24459))
  t1595 = extract<63:56>(v24534)
  t1596 = extract<55:48>(v24534)
  t1597 = extract<47:40>(v24534)
  t1598 = extract<39:32>(v24534)
  t1599 = extract<31:24>(v24533)
  t1600 = extract<23:16>(v24533)
  t1601 = extract<15:8>(v24533)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142740971: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aef9dc: mov rbp, rsp
    rbp = v2770;

    // 0x140aef9e6: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140aef9ee: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140aefa26: mov r9, rdx
    r9 = v2836;

    // 0x140aefa29: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140aefa38: mov rdx, rax
    rdx = v2842;

    // 0x140aefa3b: sub rdx, rcx
    rdx = t1;

    // 0x140aefa3e: mov rdi, rdx
    rdi = v2846;

    // 0x140aefa41: sub rdi, rsi
    rdi = t2;

    // 0x140aefa4e: add r8, rdi
    r8 = t3;

    // 0x140aefa55: mov r14, r9
    r14 = v2838;

    // 0x140aefa6c: mov rbx, r9
    rbx = v2897;

    // 0x140aefa7f: sub rdi, r8
    rdi = v2910;

    // 0x140aefa93: add rsi, rcx
    rsi = t4;

    // 0x140aefa96: add rsi, r8
    rsi = v2940;

    // 0x140aefa99: add rsi, r9
    rsi = v2948;

    // 0x140aefaa9: sub rdx, rdi
    rdx = t5;

    // 0x140aefab6: add r8, rdx
    r8 = t6;

    // 0x140aefad1: sub rdx, r8
    rdx = v3015;

    // 0x140aefae5: add rdi, rcx
    rdi = t7;

    // 0x140aefae8: add rdi, r8
    rdi = v3045;

    // 0x140aefaeb: add rdi, r9
    rdi = v3053;

    // 0x140aefafb: mov r8, r10
    r8 = v2792;

    // 0x140aefb3b: add r10, rcx
    r10 = v3071;

    // 0x140aefb52: mov r15, rdx
    r15 = v3138;

    // 0x140aefb69: sub rdx, rcx
    rdx = v3201;

    // 0x140aefb79: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140aefb84: add r10, rcx
    r10 = v3229;

    // 0x140aefb97: mov r9, rcx
    r9 = v3245;

    // 0x140aefbb4: mov r13, rbx
    r13 = v2899;

    // 0x140aefbbb: add r10, rax
    r10 = v3237;

    // 0x140aefbcf: add r8, rax
    r8 = v3344;

    // 0x140aefbd2: add rdx, r8
    rdx = v3348;

    // 0x140aefbe2: add rax, rax
    rax = v3366;

    // 0x140aefbef: lea rcx, [rdx + r8]
    rcx = v3381;

    // 0x140aefbf3: mov r9, rcx
    r9 = v3383;

    // 0x140aefbf6: sub rcx, rax
    rcx = v3383;

    // 0x140aefc06: mov rbx, r11
    rbx = v2794;

    // 0x140aefc1a: mov r14, rdx
    r14 = v3356;

    // 0x140aefc4d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140aefc5f: mov rdx, r14
    rdx = v3503;

    // 0x140aefc86: sub rdx, r8
    rdx = v3571;

    // 0x140aefc96: add r8, rcx
    r8 = v3534;

    // 0x140aefca6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140aefcb5: mov r9, rdx
    r9 = v3619;

    // 0x140aefcb8: xor r9, r8
    r9 = t8;

    // 0x140aefcbb: imul r9, r8
    r9 = t9;

    // 0x140aefcbf: mov rcx, r9
    rcx = v3632;

    // 0x140aefcc2: shr rcx, 0x3c
    rcx = t10;

    // 0x140aefcc6: mov r11, r9
    r11 = v3632;

    // 0x140aefcc9: shr r11, 0x20
    r11 = t11;

    // 0x140aefccd: shr r11, cl
    r11 = t12;

    // 0x140aefcd4: add r15, rax
    r15 = v3611;

    // 0x140aefcd7: xor r11, r9
    r11 = t13;

    // 0x140aefcda: imul r11, r8
    r11 = t14;

    // 0x140aefcde: mov r13, r11
    r13 = v3680;

    // 0x140aefceb: mov r9, rdx
    r9 = v3619;

    // 0x140aefcee: xor r9, r8
    r9 = t15;

    // 0x140aefcf1: imul r9, r8
    r9 = t16;

    // 0x140aefcf5: mov rcx, r9
    rcx = v3697;

    // 0x140aefcf8: shr rcx, 0x3c
    rcx = t17;

    // 0x140aefcfc: mov rax, r9
    rax = v3697;

    // 0x140aefcff: shr rax, 0x20
    rax = t18;

    // 0x140aefd03: shr rax, cl
    rax = t19;

    // 0x140aefd10: mov rbx, rdx
    rbx = v3619;

    // 0x140aefd13: xor rbx, r11
    rbx = t20;

    // 0x140aefd16: imul rbx, r11
    rbx = t21;

    // 0x140aefd1a: mov rcx, rbx
    rcx = v3737;

    // 0x140aefd1d: shr rcx, 0x3c
    rcx = t22;

    // 0x140aefd21: mov r14, rbx
    r14 = v3737;

    // 0x140aefd24: shr r14, 0x20
    r14 = t23;

    // 0x140aefd28: shr r14, cl
    r14 = t24;

    // 0x140aefd2b: xor rax, r9
    rax = t25;

    // 0x140aefd2e: imul rax, r8
    rax = t26;

    // 0x140aefd32: xor r14, rbx
    r14 = t27;

    // 0x140aefd35: imul r14, r11
    r14 = t28;

    // 0x140aefd39: xor r13, rax
    r13 = t29;

    // 0x140aefd4d: add r9, r13
    r9 = t30;

    // 0x140aefd50: xor r14, rax
    r14 = t31;

    // 0x140aefd5f: xor r8, r14
    r8 = t32;

    // 0x140aefd62: setne cl
    rcx = t33;

    // 0x140aefd7a: mov rbx, rdx
    rbx = v3619;

    // 0x140aefd7d: xor rbx, r11
    rbx = t34;

    // 0x140aefd80: imul rbx, r11
    rbx = t35;

    // 0x140aefd84: mov rcx, rbx
    rcx = v3874;

    // 0x140aefd87: shr rcx, 0x3c
    rcx = t36;

    // 0x140aefd8b: mov r14, rbx
    r14 = v3874;

    // 0x140aefd8e: shr r14, 0x20
    r14 = t37;

    // 0x140aefd92: shr r14, cl
    r14 = t38;

    // 0x140aefd95: xor r14, rbx
    r14 = t39;

    // 0x140aefd98: imul r14, r11
    r14 = t40;

    // 0x140aefd9c: xor r14, rax
    r14 = t41;

    // 0x140aefdac: xor rcx, r14
    rcx = t42;

    // 0x140aefdaf: setne r11b
    r11 = t43;

    // 0x140aefdb9: or rcx, r8
    rcx = t44;

    // 0x140aefdbc: sete bl
    rbx = t45;

    // 0x140aefdc9: xor rdx, r8
    rdx = t46;

    // 0x140aefdcc: imul rdx, r8
    rdx = t47;

    // 0x140aefdd0: mov rcx, rdx
    rcx = v3975;

    // 0x140aefdd3: shr rcx, 0x3c
    rcx = t48;

    // 0x140aefdd7: mov r14, rdx
    r14 = v3975;

    // 0x140aefdda: shr r14, 0x20
    r14 = t49;

    // 0x140aefdde: shr r14, cl
    r14 = t50;

    // 0x140aefde1: xor r14, rdx
    r14 = t51;

    // 0x140aefde4: imul r14, r8
    r14 = t52;

    // 0x140aefde8: xor r14, rax
    r14 = t53;

    // 0x140aefdfe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140aefe06: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140aefe12: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140aefe20: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140aefe2f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140aefe4d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140aefe55: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aefe8b: setne dl
    rdx = t54;

    // 0x140aefe9a: sete cl
    rcx = t55;

    // 0x140aefe9d: and ecx, ebx
    rcx = t56;

    // 0x140aefe9f: mov r12, rcx
    r12 = v4193;

    // 0x140aefeb3: mov rdi, r8
    rdi = v4089;

    // 0x140aefebd: mov rcx, rdi
    rcx = v4224;

    // 0x140aefec4: mov rsi, rdi
    rsi = v4224;

    // 0x140aefedb: mov r14, r8
    r14 = v4089;

    // 0x140aefee5: mov rcx, r14
    rcx = v4271;

    // 0x140aefeec: mov rdi, r14
    rdi = v4271;

    // 0x140aeff0e: mov rbx, r8
    rbx = v4089;

    // 0x140aeff18: mov rcx, rbx
    rcx = v4333;

    // 0x140aeff1f: mov r14, rbx
    r14 = v4333;

    // 0x140aeff54: mov r14, rcx
    r14 = v4402;

    // 0x140aeff68: mov r11, r8
    r11 = v4089;

    // 0x140aeff72: mov rcx, r11
    rcx = v4433;

    // 0x140aeff79: mov rbx, r11
    rbx = v4433;

    // 0x140aeff9a: mov rsi, rcx
    rsi = v4482;

    // 0x140aeffa4: imul r9, r12
    r9 = t57;

    // 0x140aeffa8: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x140aeffaf: mov r12, qword ptr [rbp - 8]
    r12 = v2878;

    // 0x140aeffc4: sub r11, r9
    r11 = t58;

    // 0x140aeffcb: mov rcx, r14
    rcx = v4409;

    // 0x140aeffe3: mov r14, r8
    r14 = v4089;

    // 0x140aeffed: mov rcx, r14
    rcx = v4580;

    // 0x140aefff4: mov rsi, r14
    rsi = v4580;

    // 0x140af0024: add r11, r9
    r11 = v4502;

    // 0x140af0027: mov rcx, rsi
    rcx = v4651;

    // 0x140af002a: sub rcx, r11
    rcx = t59;

    // 0x140af0037: add r12, rcx
    r12 = t60;

    // 0x140af003e: add r12, r11
    r12 = v4669;

    // 0x140af004b: mov r11, rax
    r11 = v4130;

    // 0x140af004e: xor r11, r10
    r11 = t61;

    // 0x140af0051: imul r11, r10
    r11 = t62;

    // 0x140af0055: mov rcx, r11
    rcx = v4720;

    // 0x140af0058: shr rcx, 0x3c
    rcx = t63;

    // 0x140af005c: mov rdi, r11
    rdi = v4720;

    // 0x140af005f: shr rdi, 0x20
    rdi = t64;

    // 0x140af0063: shr rdi, cl
    rdi = t65;

    // 0x140af0070: mov r14, rax
    r14 = v4130;

    // 0x140af0073: xor r14, rbx
    r14 = t66;

    // 0x140af0076: imul r14, rbx
    r14 = t67;

    // 0x140af007a: mov rcx, r14
    rcx = v4760;

    // 0x140af007d: shr rcx, 0x3c
    rcx = t68;

    // 0x140af0081: mov r9, r14
    r9 = v4760;

    // 0x140af0084: shr r9, 0x20
    r9 = t69;

    // 0x140af0088: shr r9, cl
    r9 = t70;

    // 0x140af008b: xor rdi, r11
    rdi = t71;

    // 0x140af008e: imul rdi, r10
    rdi = t72;

    // 0x140af0092: xor r9, r14
    r9 = t73;

    // 0x140af0095: imul r9, rbx
    r9 = t74;

    // 0x140af0099: xor rdi, r9
    rdi = t75;

    // 0x140af00a6: xor r10, rdi
    r10 = t76;

    // 0x140af00b3: mov r11, rax
    r11 = v4130;

    // 0x140af00b6: xor r11, rdi
    r11 = t77;

    // 0x140af00b9: imul r11, rdi
    r11 = t78;

    // 0x140af00bd: mov rcx, r11
    rcx = v4838;

    // 0x140af00c0: shr rcx, 0x3c
    rcx = t79;

    // 0x140af00c4: mov rbx, r11
    rbx = v4838;

    // 0x140af00c7: shr rbx, 0x20
    rbx = t80;

    // 0x140af00cb: shr rbx, cl
    rbx = t81;

    // 0x140af00ce: xor rbx, r11
    rbx = t82;

    // 0x140af00d1: imul rbx, rdi
    rbx = t83;

    // 0x140af00d5: xor rbx, r9
    rbx = t84;

    // 0x140af00e2: xor rcx, rbx
    rcx = t85;

    // 0x140af00e8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3138;

    // 0x140af00f8: sub rdi, r12
    rdi = t86;

    // 0x140af0106: or rcx, r10
    rcx = t87;

    // 0x140af0109: sete bl
    rbx = t88;

    // 0x140af0116: mov r11, rax
    r11 = v4130;

    // 0x140af0119: xor r11, r10
    r11 = t89;

    // 0x140af011c: imul r11, r10
    r11 = t90;

    // 0x140af0120: mov rcx, r11
    rcx = v4952;

    // 0x140af0123: shr rcx, 0x3c
    rcx = t91;

    // 0x140af0127: mov r14, r11
    r14 = v4952;

    // 0x140af012a: shr r14, 0x20
    r14 = t92;

    // 0x140af012e: shr r14, cl
    r14 = t93;

    // 0x140af0133: xor r14, r11
    r14 = t94;

    // 0x140af0136: imul r14, r10
    r14 = t95;

    // 0x140af013a: xor r14, r9
    r14 = t96;

    // 0x140af014c: sete dl
    rdx = t97;

    // 0x140af0159: xor rax, r10
    rax = t98;

    // 0x140af015c: imul rax, r10
    rax = t99;

    // 0x140af0160: mov rcx, rax
    rcx = v5034;

    // 0x140af0163: shr rcx, 0x3c
    rcx = t100;

    // 0x140af0167: mov r11, rax
    r11 = v5034;

    // 0x140af016a: shr r11, 0x20
    r11 = t101;

    // 0x140af016e: shr r11, cl
    r11 = t102;

    // 0x140af0176: mov rsi, rdx
    rsi = v5065;

    // 0x140af017d: xor r11, rax
    r11 = t103;

    // 0x140af0180: imul r11, r10
    r11 = t104;

    // 0x140af0184: xor r11, r9
    r11 = t105;

    // 0x140af0187: sub r11, r12
    r11 = t106;

    // 0x140af018a: sub r11, rdi
    r11 = v5103;

    // 0x140af0197: add rdx, r11
    rdx = t107;

    // 0x140af01a4: mov r11, r8
    r11 = v4089;

    // 0x140af01ae: mov rcx, r11
    rcx = v5140;

    // 0x140af01b5: mov r10, r11
    r10 = v5140;

    // 0x140af01c9: mov r15, r8
    r15 = v4089;

    // 0x140af01d3: mov rcx, r15
    rcx = v5180;

    // 0x140af01da: mov rbx, r15
    rbx = v5180;

    // 0x140af020c: mov r11, r8
    r11 = v4089;

    // 0x140af0216: mov rcx, r11
    rcx = v5258;

    // 0x140af021d: mov r14, r11
    r14 = v5258;

    // 0x140af0248: mov r14, r8
    r14 = v4089;

    // 0x140af0252: mov rcx, r14
    rcx = v5325;

    // 0x140af0259: mov r15, r14
    r15 = v5325;

    // 0x140af0281: mov rax, qword ptr [rbp - 0x18]
    rax = v2899;

    // 0x140af028b: mov r14, r13
    r14 = v4506;

    // 0x140af0292: add r10, r12
    r10 = v4701;

    // 0x140af029f: sub r13, r10
    r13 = t108;

    // 0x140af02c9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4063;

    // 0x140af02d0: mov r15, rsi
    r15 = v5473;

    // 0x140af02d3: imul r15, r9
    r15 = t109;

    // 0x140af02d7: add r15, r8
    r15 = t110;

    // 0x140af02eb: mov rcx, r8
    rcx = v5498;

    // 0x140af02f2: mov r11, r8
    r11 = v5498;

    // 0x140af030d: mov rax, r11
    rax = v5538;

    // 0x140af0310: sub rax, r12
    rax = t111;

    // 0x140af0313: sub rax, rdi
    rax = v5558;

    // 0x140af0316: sub rax, rdx
    rax = v5566;

    // 0x140af0319: sub rax, r13
    rax = v5574;

    // 0x140af0326: add rcx, rax
    rcx = t112;

    // 0x140af0329: add r10, qword ptr [rbp - 0x80]
    r10 = t113;

    // 0x140af032d: add r10, r13
    r10 = v5600;

    // 0x140af033a: add rax, r10
    rax = t114;

    // 0x140af033d: mov r10, qword ptr [rbp - 0x18]
    r10 = v5453;

    // 0x140af0345: add rax, rcx
    rax = v5618;

    // 0x140af0348: mov r8, rax
    r8 = v5632;

    // 0x140af0352: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4482;

    // 0x140af036f: imul rax, rsi
    rax = t115;

    // 0x140af0385: imul r9, rsi
    r9 = t116;

    // 0x140af038d: mov r14, qword ptr [rbp - 0x10]
    r14 = v5065;

    // 0x140af0391: mov r11, r14
    r11 = v5715;

    // 0x140af0394: mov rdi, qword ptr [rbp - 8]
    rdi = v5425;

    // 0x140af0398: or r11, rdi
    r11 = v5719;

    // 0x140af039f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4915;

    // 0x140af03a3: mov rbx, rsi
    rbx = v5739;

    // 0x140af03a6: or rbx, r10
    rbx = v5626;

    // 0x140af03a9: or rbx, r11
    rbx = v5721;

    // 0x140af03af: or rbx, rcx
    rbx = v5757;

    // 0x140af03b2: or rcx, rsi
    rcx = v5757;

    // 0x140af03b5: imul rcx, r15
    rcx = v5481;

    // 0x140af03b9: add rax, rcx
    rax = t117;

    // 0x140af03bc: sub r9, rcx
    r9 = t118;

    // 0x140af03bf: sub r15, rcx
    r15 = t119;

    // 0x140af03c2: mov rcx, r9
    rcx = v5785;

    // 0x140af03c9: add rax, rcx
    rax = v5777;

    // 0x140af03cc: sub r15, rcx
    r15 = v5793;

    // 0x140af03cf: sub r9, rcx
    r9 = v5785;

    // 0x140af03d6: add rax, r15
    rax = v5807;

    // 0x140af03d9: sub r9, r15
    r9 = v5823;

    // 0x140af03e0: add r9, rax
    r9 = v5835;

    // 0x140af03e3: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x140af03ee: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4147;

    // 0x140af03f2: mov rax, rdx
    rax = v5887;

    // 0x140af03f5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4193;

    // 0x140af041c: add r9, rdx
    r9 = v5887;

    // 0x140af041f: mov rax, r8
    rax = v5905;

    // 0x140af0422: sub rax, rdx
    rax = v5917;

    // 0x140af042f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4076;

    // 0x140af0433: imul r15, rdx
    r15 = t120;

    // 0x140af0437: add rdx, rax
    rdx = v5929;

    // 0x140af043e: add r15, rax
    r15 = v5931;

    // 0x140af0441: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4512;

    // 0x140af0445: or rdx, qword ptr [rbp - 0x70]
    rdx = v4622;

    // 0x140af0449: mov rdi, rsi
    rdi = v5891;

    // 0x140af044c: mov rax, qword ptr [rbp - 0x78]
    rax = v3227;

    // 0x140af0454: mov rcx, rdi
    rcx = v5975;

    // 0x140af0477: add r11, rdi
    r11 = v6000;

    // 0x140af047e: sub rdi, r11
    rdi = v6000;

    // 0x140af0481: mov r10, rdi
    r10 = v6016;

    // 0x140af0484: sub r10, rax
    r10 = v6024;

    // 0x140af0487: add r10, qword ptr [rbp - 0x40]
    r10 = v3503;

    // 0x140af048b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3839;

    // 0x140af048f: or rcx, qword ptr [rbp - 0xc0]
    rcx = t121;

    // 0x140af0496: mov rax, qword ptr [rbp - 0x50]
    rax = v3937;

    // 0x140af049a: or rax, rcx
    rax = t122;

    // 0x140af04a7: imul r13, rsi
    r13 = t123;

    // 0x140af04ab: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4915;

    // 0x140af04b3: mov r12, qword ptr [rbp - 8]
    r12 = v5425;

    // 0x140af04b7: or rax, r12
    rax = v6053;

    // 0x140af04ba: or rax, rcx
    rax = v6074;

    // 0x140af04cb: add rax, r13
    rax = t124;

    // 0x140af04da: sub r13, rax
    r13 = v6062;

    // 0x140af04e7: add rax, r13
    rax = t125;

    // 0x140af04f2: or rcx, r14
    rcx = v5715;

    // 0x140af04f5: or rcx, rdx
    rcx = v5964;

    // 0x140af04f8: mov rax, qword ptr [rbp - 0x28]
    rax = v5935;

    // 0x140af0500: add r9, rax
    r9 = v6184;

    // 0x140af0503: sub r8, rax
    r8 = v5905;

    // 0x140af0506: sub r15, rax
    r15 = v5954;

    // 0x140af050d: add r9, r8
    r9 = v6212;

    // 0x140af0510: sub r15, r8
    r15 = v6204;

    // 0x140af0513: mov r14, qword ptr [rbp - 0x18]
    r14 = v5453;

    // 0x140af051b: add r15, r9
    r15 = v6216;

    // 0x140af051e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2673;

    // 0x140af0530: mov rax, qword ptr [rbp - 0xd8]
    rax = v3619;

    // 0x140af0537: imul r8, rax
    r8 = t126;

    // 0x140af053f: add r8, rax
    r8 = v6261;

    // 0x140af0550: imul r8, rbx
    r8 = v6290;

    // 0x140af0561: imul r9, qword ptr [rbp - 0x108]
    r9 = v2792;

    // 0x140af057a: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140af0581: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4091;

    // 0x140af0588: sub rbx, r8
    rbx = t127;

    // 0x140af0595: add r9, rbx
    r9 = t128;

    // 0x140af05a5: mov r15, rcx
    r15 = v6175;

    // 0x140af05af: sub rbx, r15
    rbx = v6367;

    // 0x140af05bf: sub r9, r15
    r9 = v6344;

    // 0x140af05c2: add r15, r8
    r15 = v6325;

    // 0x140af05c9: sub r9, rax
    r9 = v6393;

    // 0x140af05cc: add r15, rax
    r15 = v6401;

    // 0x140af05e0: add rax, r9
    rax = v6439;

    // 0x140af05f9: mov r9, qword ptr [rbp - 0x78]
    r9 = v3227;

    // 0x140af05fd: add rax, r9
    rax = v6468;

    // 0x140af0600: add rax, r11
    rax = v6012;

    // 0x140af0603: add rax, r10
    rax = v6068;

    // 0x140af0606: sub rdi, r10
    rdi = v6016;

    // 0x140af0617: mov r9, qword ptr [rbp - 0x38]
    r9 = v5721;

    // 0x140af061f: add r8, rdi
    r8 = v6494;

    // 0x140af0622: add rax, r9
    rax = v6510;

    // 0x140af0625: sub r8, r9
    r8 = v6514;

    // 0x140af062c: add r8, rax
    r8 = v6522;

    // 0x140af0636: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4162;

    // 0x140af063d: mov rdi, rbx
    rdi = v6561;

    // 0x140af064e: imul rax, rsi
    rax = t129;

    // 0x140af0652: mov r10, qword ptr [rbp - 0x110]
    r10 = v3245;

    // 0x140af066b: add r9, r10
    r9 = v6575;

    // 0x140af066e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4104;

    // 0x140af0675: sub r11, r10
    r11 = v6595;

    // 0x140af0686: add r11, r10
    r11 = v6597;

    // 0x140af0689: mov r8, rcx
    r8 = v6175;

    // 0x140af0690: add r9, r8
    r9 = v6621;

    // 0x140af0693: sub r10, r8
    r10 = v6607;

    // 0x140af0696: sub r11, r8
    r11 = v6611;

    // 0x140af069d: add r9, r10
    r9 = v6649;

    // 0x140af06a0: sub r11, r10
    r11 = v6641;

    // 0x140af06a7: add r11, r9
    r11 = v6653;

    // 0x140af06bf: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4117;

    // 0x140af06ca: mov r11, qword ptr [rbp - 0x50]
    r11 = v6081;

    // 0x140af06ce: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5964;

    // 0x140af06d2: or r11, rsi
    r11 = v6702;

    // 0x140af06d5: mov r12, qword ptr [rbp - 0x10]
    r12 = v5065;

    // 0x140af06d9: or r11, r12
    r11 = v6706;

    // 0x140af06ee: add r10, r9
    r10 = v6698;

    // 0x140af0703: add r11, r9
    r11 = v6742;

    // 0x140af070a: add r11, r10
    r11 = v6732;

    // 0x140af0722: add r8, rbx
    r8 = v6561;

    // 0x140af0725: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4132;

    // 0x140af072c: sub r10, rbx
    r10 = v6795;

    // 0x140af073d: add r10, r9
    r10 = v6797;

    // 0x140af0744: add r8, rcx
    r8 = v6819;

    // 0x140af0747: sub r9, rcx
    r9 = v6807;

    // 0x140af074a: sub r10, rcx
    r10 = v6811;

    // 0x140af074d: mov r11, qword ptr [rbp - 8]
    r11 = v5425;

    // 0x140af0755: add r8, r9
    r8 = v6849;

    // 0x140af0758: sub r10, r9
    r10 = v6839;

    // 0x140af075f: add r10, r8
    r10 = v6853;

    // 0x140af0769: mov r8, qword ptr [rbp - 0x100]
    r8 = v3788;

    // 0x140af0770: mov r9, qword ptr [rbp - 0x80]
    r9 = v4050;

    // 0x140af0774: lea rcx, [r9 + r8]
    rcx = t130;

    // 0x140af0782: sub rdi, rcx
    rdi = t131;

    // 0x140af0789: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5538;

    // 0x140af0790: sub r10, r8
    r10 = t132;

    // 0x140af0793: sub r10, rdi
    r10 = v6914;

    // 0x140af07a0: add r8, r10
    r8 = t133;

    // 0x140af07a3: add rdi, rcx
    rdi = v6896;

    // 0x140af07b0: add rcx, rdi
    rcx = t134;

    // 0x140af07b7: add rcx, r8
    rcx = v6950;

    // 0x140af07f5: add rdi, rcx
    rdi = v7010;

    // 0x140af07ff: mov r9, rdx
    r9 = v6246;

    // 0x140af0802: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6153;

    // 0x140af0806: sub r13, rdx
    r13 = v6135;

    // 0x140af0813: add rcx, r13
    rcx = t135;

    // 0x140af081a: sub r13, rcx
    r13 = v7041;

    // 0x140af0827: add rdi, r13
    rdi = t136;

    // 0x140af082e: sub r13, rdi
    r13 = v7063;

    // 0x140af083b: add r8, r13
    r8 = t137;

    // 0x140af0842: add rax, qword ptr [rbp - 0x118]
    rax = t138;

    // 0x140af0849: add rax, qword ptr [rbp - 0x40]
    rax = v7107;

    // 0x140af084d: add rax, rdx
    rax = v7115;

    // 0x140af0850: add rax, rcx
    rax = v7123;

    // 0x140af0853: add rax, rdi
    rax = v7131;

    // 0x140af0856: add rax, r8
    rax = v7139;

    // 0x140af0863: add rcx, rax
    rcx = t139;

    // 0x140af0866: add rcx, qword ptr [rbp - 0xa0]
    rcx = t140;

    // 0x140af086d: mov r12, r9
    r12 = v7037;

    // 0x140af0877: pop rbp
    rbp = v2057;

    // 0x14043b926: mov rsp, r12
    rsp = v7173;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5855;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6238;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6271;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6443;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6542;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6673;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6762;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6873;

    // 0x1401b8067: mov r10, rdx
    r10 = v7257;

    // 0x1401b806a: mov r14, rcx
    r14 = v7201;

    // 0x1401b808b: mov rdx, rcx
    rdx = v7201;

    // 0x1401b808e: imul rdx, rax
    rdx = t141;

    // 0x1401b8092: mov rsi, rdx
    rsi = v7351;

    // 0x1401b8095: shr rsi, 0x20
    rsi = t142;

    // 0x1401b8099: mov rcx, rdx
    rcx = v7351;

    // 0x1401b809c: shr rcx, 0x3c
    rcx = t143;

    // 0x1401b80a0: shr rsi, cl
    rsi = t144;

    // 0x1401b80a3: xor rsi, rdx
    rsi = t145;

    // 0x1401b80a6: imul rsi, rax
    rsi = t146;

    // 0x1401b80aa: xor rsi, r14
    rsi = t147;

    // 0x1401b80ad: imul rbx, rsi
    rbx = t148;

    // 0x1401b80b8: neg rbx
    rbx = t149;

    // 0x1401b80d4: imul eax, esi, 0x1e0ff9bd
    rax = t150;

    // 0x1401b80da: xor eax, 0x85f60866
    rax = t151;

    // 0x1401b80e1: xchg rbx, rbp
    rbx = v7243;
    rbp = v7404;

    // 0x1401b80e6: xchg rbx, rbp
    rbx = v7442;
    rbp = v7445;

    // 0x1401b80eb: imul ecx, esi, 0x2f
    rcx = t152;

    // 0x1401b80ee: xor cl, 0x89
    rcx = t153;

    // 0x1401b80f1: shr eax, cl
    rax = t154;

    // 0x1401b80f3: imul ecx, esi, -0x38
    rcx = t155;

    // 0x1401b80f6: xor cl, 0xd9
    rcx = t156;

    // 0x1401b80f9: and cl, al
    rcx = t157;

    // 0x1401b80fb: imul rdi, rsi
    rdi = t158;

    // 0x1401b8106: neg rdi
    rdi = t159;

    // 0x1401b81ca: pop rbx
    rbx = v7251;

    // 0x1401b81cb: pop rbp
    rbp = v7243;

    // 0x1401b81cc: pop rdi
    rdi = v7253;

    // 0x1401b81cd: pop rsi
    rsi = v7221;

    // 0x1401b81ce: pop r14
    r14 = v7213;

    // 0x14038d0a5: pop rax
    rax = t160;

    // 0x14038d0ae: pop rax
    rax = v7533;

    // 0x14038d0c9: pop rax
    rax = v7774;

    // 0x14038d18b: pop rbx
    rbx = v7535;

    // 0x14038d18c: pop rax
    rax = v7821;

    // 0x141451909: mov rax, qword ptr [r12]
    rax = v8170;

    // 0x140b607d5: mov rbp, rsp
    rbp = v8263;

    // 0x140b607df: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7231;

    // 0x140b607e7: mov r11, qword ptr [r12 + 0xf0]
    r11 = v7899;

    // 0x140b607f3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v8224;

    // 0x140b60831: mov rdi, rcx
    rdi = v8285;

    // 0x140b60844: mov r9, rdi
    r9 = v8388;

    // 0x140b6084b: or r8, r9
    r8 = v8355;

    // 0x140b6084e: mov r9, rcx
    r9 = v8285;

    // 0x140b6087c: or r9, r10
    r9 = v8468;

    // 0x140b60889: sete bl
    rbx = t161;

    // 0x140b6089a: btr r9, 0x3f
    r9 = v8475;

    // 0x140b6089f: or r9, rcx
    r9 = v8522;

    // 0x140b608ba: mov rdi, rcx
    rdi = v8533;

    // 0x140b608bd: mov r11, rcx
    r11 = v8533;

    // 0x140b608c0: xor rdi, rsi
    rdi = v8537;

    // 0x140b608c7: mov rcx, rdi
    rcx = v8550;

    // 0x140b608ce: mov r8, rdi
    r8 = v8550;

    // 0x140b608e5: mov r10, r11
    r10 = v8541;

    // 0x140b608e8: mov r15, r11
    r15 = v8541;

    // 0x140b608eb: xor r10, rdi
    r10 = v8586;

    // 0x140b608f2: mov rcx, r10
    rcx = v8599;

    // 0x140b608f9: mov r14, r10
    r14 = v8599;

    // 0x140b60911: mov rbx, r9
    rbx = v8524;

    // 0x140b6092d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8300;

    // 0x140b60934: add r11, qword ptr [r12 + 0x100]
    r11 = t162;

    // 0x140b6095c: mov r14, r15
    r14 = v8590;

    // 0x140b6095f: mov rax, r15
    rax = v8590;

    // 0x140b60966: xor r14, r10
    r14 = v8715;

    // 0x140b6096d: mov rcx, r14
    rcx = v8739;

    // 0x140b60974: mov r15, r14
    r15 = v8739;

    // 0x140b609ad: xor rax, r14
    rax = v8823;

    // 0x140b609b4: mov rcx, rax
    rcx = v8832;

    // 0x140b609bb: mov r13, r12
    r13 = v8166;

    // 0x140b609be: mov r12, rax
    r12 = v8832;

    // 0x140b609ec: mov rdi, rcx
    rdi = v8902;

    // 0x140b60a01: or rdx, rcx
    rdx = v8330;

    // 0x140b60a04: or rdx, rdi
    rdx = v8946;

    // 0x140b60a11: imul rcx, rdx
    rcx = v8960;

    // 0x140b60a22: imul rdx, qword ptr [r13 + 0x50]
    rdx = v7547;

    // 0x140b60a65: sub rdx, r11
    rdx = t163;

    // 0x140b60a6f: lea rcx, [rdx + rsi]
    rcx = t164;

    // 0x140b60a77: sub rdx, rcx
    rdx = v9053;

    // 0x140b60a7a: add rdx, r9
    rdx = t165;

    // 0x140b60a7d: add rcx, r11
    rcx = v8681;

    // 0x140b60a85: add rcx, rdx
    rcx = v9085;

    // 0x140b60a88: mov rax, qword ptr [rbp - 0x48]
    rax = v8287;

    // 0x140b60a93: mov r8, qword ptr [r13 + 0xf8]
    r8 = v7235;

    // 0x140b60a9a: mov r10d, r8d
    r10 = t166;

    // 0x140b60a9d: shr r10d, 0x15
    r10 = t167;

    // 0x140b60aa1: add r10d, r9d
    r10 = t167;

    // 0x140b60ab6: add r9d, r10d
    r9 = t167;

    // 0x140b60ac7: mov r12d, r8d
    r12 = t168;

    // 0x140b60aca: and r12d, eax
    r12 = t169;

    // 0x140b60acd: add r15d, r8d
    r15 = t170;

    // 0x140b60ad0: and r15d, eax
    r15 = t171;

    // 0x140b60ae2: adc di, r9w
    rdi = t172;

    // 0x140b60ae6: shl edi, 0x15
    rdi = t173;

    // 0x140b60ae9: or edi, r15d
    rdi = t174;

    // 0x140b60aec: mov rdx, rdi
    rdx = v9241;

    // 0x140b60af6: mov r9, qword ptr [r13]
    r9 = v8203;

    // 0x140b60afe: mov rdi, qword ptr [r13 + 8]
    rdi = v7486;

    // 0x140b60b06: mov r14, qword ptr [r13 + 0x30]
    r14 = v7207;

    // 0x140b60b11: mov rdi, qword ptr [r13 + 0x88]
    rdi = v7544;

    // 0x140b60b1c: mov r11, qword ptr [r13 + 0xa8]
    r11 = v7808;

    // 0x140b60b23: mov r9, qword ptr [r13 + 0xc0]
    r9 = v7883;

    // 0x140b60b31: mov rdi, qword ptr [r13 + 0x108]
    rdi = v7239;

    // 0x140b60b3f: mov rdi, qword ptr [r13 + 0x128]
    rdi = v7339;

    // 0x140b60b4d: mov rdi, qword ptr [r13 + 0x150]
    rdi = v7896;

    // 0x140b60b5b: mov r9, qword ptr [r13 + 0x170]
    r9 = v7447;

    // 0x140b60bbb: sub ebx, edx
    rbx = t175;

    // 0x140b60bbd: add ebx, r9d
    rbx = t176;

    // 0x140b60bc0: mov rdi, qword ptr [rbp - 8]
    rdi = v8349;

    // 0x140b60bc7: add ebx, edx
    rbx = t174;

    // 0x140b60be0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8300;

    // 0x140b60bea: mov rcx, rsi
    rcx = v9569;

    // 0x140b60bfd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9008;

    // 0x140b60c01: or rcx, rdi
    rcx = v9597;

    // 0x140b60c04: imul r9, rcx
    r9 = v9589;

    // 0x140b60c18: mov rax, qword ptr [rcx + rax]
    rax = v3521;

    // 0x140b60c29: mov rdi, rdx
    rdi = v9560;

    // 0x140b60c4a: mov r15, rax
    r15 = v9628;

    // 0x140b60c4d: mov r12, rax
    r12 = v9628;

    // 0x140b60c57: mov rcx, r15
    rcx = v9683;

    // 0x140b60c5e: mov rdx, r15
    rdx = v9683;

    // 0x140b60c86: mov r14, rax
    r14 = v9628;

    // 0x140b60c90: mov rcx, r14
    rcx = v9744;

    // 0x140b60c97: mov r15, r14
    r15 = v9744;

    // 0x140b60cdb: mov r15, r12
    r15 = v9674;

    // 0x140b60cde: mov r13, r12
    r13 = v9674;

    // 0x140b60cec: mov rcx, r15
    rcx = v9853;

    // 0x140b60cf3: mov r12, r15
    r12 = v9853;

    // 0x140b60cfa: shr r12, cl
    r12 = v9868;

    // 0x140b60d35: mov r15, r13
    r15 = v9833;

    // 0x140b60d3f: mov rcx, r15
    rcx = v9956;

    // 0x140b60d46: mov r12, r15
    r12 = v9956;

    // 0x140b60d4d: shr r12, cl
    r12 = v9971;

    // 0x140b60d92: add rcx, rbx
    rcx = v10059;

    // 0x140b60d95: mov r12, qword ptr [rbp - 0x40]
    r12 = v9038;

    // 0x140b60da0: sub rsi, rcx
    rsi = v10085;

    // 0x140b60db3: add rax, rcx
    rax = v10111;

    // 0x140b60dbb: add rax, r9
    rax = v10119;

    // 0x140b60dcf: mov rax, qword ptr [rbp - 0x10]
    rax = v8300;

    // 0x140b60e0b: add rax, r9
    rax = v10198;

    // 0x140b60e1f: mov r13, qword ptr [rbp - 0x48]
    r13 = v8287;

    // 0x140b60e23: mov r10, r13
    r10 = v10231;

    // 0x140b60e26: xor r10, r9
    r10 = v10229;

    // 0x140b60e2d: mov rcx, r10
    rcx = v10242;

    // 0x140b60e34: mov r11, r10
    r11 = v10242;

    // 0x140b60e48: mov r14, r13
    r14 = v10231;

    // 0x140b60e4b: xor r14, rbx
    r14 = v10271;

    // 0x140b60e52: mov rcx, r14
    rcx = v10282;

    // 0x140b60e59: mov rsi, r14
    rsi = v10282;

    // 0x140b60e7b: mov rbx, r13
    rbx = v10231;

    // 0x140b60e7e: xor rbx, r10
    rbx = v10333;

    // 0x140b60e85: mov rcx, rbx
    rcx = v10344;

    // 0x140b60e8c: mov r9, rbx
    r9 = v10344;

    // 0x140b60eaa: mov rbx, r13
    rbx = v10231;

    // 0x140b60ead: xor rbx, r10
    rbx = v10391;

    // 0x140b60eb4: mov rcx, rbx
    rcx = v10402;

    // 0x140b60ebb: mov r14, rbx
    r14 = v10402;

    // 0x140b60f12: mov r14, r13
    r14 = v10231;

    // 0x140b60f15: xor r14, r10
    r14 = v10511;

    // 0x140b60f1c: mov rcx, r14
    rcx = v10522;

    // 0x140b60f23: mov r15, r14
    r15 = v10522;

    // 0x140b60f55: mov r10, qword ptr [rbp - 0x80]
    r10 = v9674;

    // 0x140b60f60: mov rcx, r10
    rcx = v10599;

    // 0x140b60f67: mov rax, r10
    rax = v10599;

    // 0x140b60f82: mov rcx, rax
    rcx = v10657;

    // 0x140b60f90: mov rdx, r12
    rdx = v10079;

    // 0x140b60f95: mov r11, qword ptr [rbp - 0x10]
    r11 = v8300;

    // 0x140b60fa6: sub rsi, r9
    rsi = v10694;

    // 0x140b60fb4: add rsi, r9
    rsi = v10677;

    // 0x140b60fb7: sub rcx, rsi
    rcx = v10664;

    // 0x140b60fd1: mov r14, r8
    r14 = v9116;

    // 0x140b60fd4: xor r14, rbx
    r14 = t177;

    // 0x140b60fd7: imul r14, rbx
    r14 = t178;

    // 0x140b60fdb: mov rcx, r14
    rcx = v10758;

    // 0x140b60fde: shr rcx, 0x3c
    rcx = t179;

    // 0x140b60fe2: mov r10, r14
    r10 = v10758;

    // 0x140b60fe5: shr r10, 0x20
    r10 = t180;

    // 0x140b60fe9: shr r10, cl
    r10 = t181;

    // 0x140b60ff6: mov r12, r8
    r12 = v9116;

    // 0x140b60ff9: xor r12, r15
    r12 = t182;

    // 0x140b60ffc: imul r12, r15
    r12 = t183;

    // 0x140b61000: mov rcx, r12
    rcx = v10798;

    // 0x140b61003: shr rcx, 0x3c
    rcx = t184;

    // 0x140b61007: mov r9, r12
    r9 = v10798;

    // 0x140b6100a: shr r9, 0x20
    r9 = t185;

    // 0x140b6100e: shr r9, cl
    r9 = t186;

    // 0x140b61011: xor r10, r14
    r10 = t187;

    // 0x140b61014: imul r10, rbx
    r10 = t188;

    // 0x140b61018: xor r9, r12
    r9 = t189;

    // 0x140b6101b: imul r9, r15
    r9 = t190;

    // 0x140b6101f: xor r10, r9
    r10 = t191;

    // 0x140b6102c: xor rbx, r10
    rbx = t192;

    // 0x140b61039: mov r14, r8
    r14 = v9116;

    // 0x140b6103c: xor r14, r10
    r14 = t193;

    // 0x140b6103f: imul r14, r10
    r14 = t194;

    // 0x140b61043: mov rcx, r14
    rcx = v10876;

    // 0x140b61046: shr rcx, 0x3c
    rcx = t195;

    // 0x140b6104a: mov r15, r14
    r15 = v10876;

    // 0x140b6104d: shr r15, 0x20
    r15 = t196;

    // 0x140b61051: shr r15, cl
    r15 = t197;

    // 0x140b61054: xor r15, r14
    r15 = t198;

    // 0x140b61057: imul r15, r10
    r15 = t199;

    // 0x140b6105b: xor r15, r9
    r15 = t200;

    // 0x140b61068: xor rcx, r15
    rcx = t201;

    // 0x140b61075: or rcx, rbx
    rcx = t202;

    // 0x140b61078: sete bl
    rbx = t203;

    // 0x140b61085: mov r14, r8
    r14 = v9116;

    // 0x140b61088: xor r14, r10
    r14 = t204;

    // 0x140b6108b: imul r14, r10
    r14 = t205;

    // 0x140b6108f: mov rcx, r14
    rcx = v10974;

    // 0x140b61092: shr rcx, 0x3c
    rcx = t206;

    // 0x140b61096: mov r15, r14
    r15 = v10974;

    // 0x140b61099: shr r15, 0x20
    r15 = t207;

    // 0x140b6109d: shr r15, cl
    r15 = t208;

    // 0x140b610a0: and bl, dl
    rbx = t209;

    // 0x140b610a2: xor r15, r14
    r15 = t210;

    // 0x140b610a5: imul r15, r10
    r15 = t211;

    // 0x140b610a9: xor r15, r9
    r15 = t212;

    // 0x140b610bc: sete r13b
    r13 = t213;

    // 0x140b610ca: xor r8, r10
    r8 = t214;

    // 0x140b610cd: imul r8, r10
    r8 = t215;

    // 0x140b610d1: mov rcx, r8
    rcx = v11056;

    // 0x140b610d4: shr rcx, 0x3c
    rcx = t216;

    // 0x140b610d8: mov rdi, r8
    rdi = v11056;

    // 0x140b610db: shr rdi, 0x20
    rdi = t217;

    // 0x140b610df: shr rdi, cl
    rdi = t218;

    // 0x140b610e8: xor rdi, r8
    rdi = t219;

    // 0x140b610eb: imul rdi, r10
    rdi = t220;

    // 0x140b610ef: xor rdi, r9
    rdi = t221;

    // 0x140b610f2: add rax, rsi
    rax = v10721;

    // 0x140b610f5: sub rdi, rax
    rdi = v11105;

    // 0x140b61102: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8590;

    // 0x140b61106: xor rsi, rdx
    rsi = v11128;

    // 0x140b6110d: mov rcx, rsi
    rcx = v11139;

    // 0x140b61114: mov r8, rsi
    r8 = v11139;

    // 0x140b61128: add rcx, rdi
    rcx = t222;

    // 0x140b6113e: mov rdx, r8
    rdx = v11189;

    // 0x140b61141: sub rdx, rax
    rdx = v11211;

    // 0x140b61144: add rax, rcx
    rax = v11207;

    // 0x140b61147: sub rdx, rcx
    rdx = v11213;

    // 0x140b6114a: mov rcx, qword ptr [rbp - 8]
    rcx = v8349;

    // 0x140b6115f: sub rcx, rax
    rcx = v11248;

    // 0x140b6116a: sub rdx, rcx
    rdx = v11229;

    // 0x140b6117a: add rax, qword ptr [rbp - 0x60]
    rax = v9261;

    // 0x140b6117e: add rax, rcx
    rax = v11291;

    // 0x140b6118e: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8902;

    // 0x140b61196: add rcx, rsi
    rcx = v11309;

    // 0x140b611a7: mov r12, qword ptr [rbp - 0x78]
    r12 = v9300;

    // 0x140b611ab: and rax, r12
    rax = t223;

    // 0x140b611ae: add rax, rax
    rax = t224;

    // 0x140b611bb: lea rdx, [r12 + rsi]
    rdx = t225;

    // 0x140b611bf: mov r8, rdx
    r8 = v11363;

    // 0x140b611c2: sub rdx, rax
    rdx = t226;

    // 0x140b611c5: mov r9, qword ptr [rbp - 0x20]
    r9 = v9274;

    // 0x140b611c9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v9354;

    // 0x140b611d0: sub r9, r11
    r9 = t227;

    // 0x140b611d3: mov rax, qword ptr [rbp - 0x30]
    rax = v10628;

    // 0x140b611e5: and r8, rcx
    r8 = t228;

    // 0x140b611e8: mov rdi, r12
    rdi = v11344;

    // 0x140b611eb: shr rdi, 0x23
    rdi = t229;

    // 0x140b611ef: mov r10, r12
    r10 = v11344;

    // 0x140b611f2: shr r10, 0x22
    r10 = t230;

    // 0x140b611f6: and r10d, 0xd0363e3
    r10 = t231;

    // 0x140b61200: adc edi, 0
    rdi = t232;

    // 0x140b61203: and rdx, rcx
    rdx = t233;

    // 0x140b61209: sbb edi, r10d
    rdi = t234;

    // 0x140b6120c: add edi, 0x681b1f1
    rdi = t235;

    // 0x140b61212: shl rdi, 0x23
    rdi = t236;

    // 0x140b61216: or rdi, rdx
    rdi = t237;

    // 0x140b61219: or rbx, r14
    rbx = v11246;

    // 0x140b6121c: mov rdx, r12
    rdx = v11344;

    // 0x140b6121f: sub rdx, rdi
    rdx = t238;

    // 0x140b61222: mov r8, qword ptr [rbp - 0x28]
    r8 = v9008;

    // 0x140b61226: or r8, r13
    r8 = v11509;

    // 0x140b61229: or r8, rbx
    r8 = v11511;

    // 0x140b6122c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8928;

    // 0x140b61230: or rsi, r8
    rsi = v11518;

    // 0x140b61233: mov r15, qword ptr [rbp - 0x68]
    r15 = v10932;

    // 0x140b61237: or rsi, r15
    rsi = v11527;

    // 0x140b6123a: imul rsi, rdx
    rsi = v11501;

    // 0x140b6123e: add rsi, rdi
    rsi = t239;

    // 0x140b61245: lea rdx, [rax + r11]
    rdx = v11377;

    // 0x140b61249: mov r14, r11
    r14 = v11377;

    // 0x140b6124c: sub rdi, rdx
    rdi = t240;

    // 0x140b6124f: mov r11, qword ptr [rbp - 0x70]
    r11 = v10704;

    // 0x140b61257: add rax, rdi
    rax = v11580;

    // 0x140b6125a: sub r9, rax
    r9 = v11379;

    // 0x140b61267: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9274;

    // 0x140b6126b: imul rax, rsi
    rax = t241;

    // 0x140b61279: imul r10, rsi
    r10 = t242;

    // 0x140b6127d: sub rax, rdx
    rax = t243;

    // 0x140b61280: sub r10, rdx
    r10 = t244;

    // 0x140b61283: add rdx, rdi
    rdx = v11566;

    // 0x140b61286: sub rax, rdi
    rax = v11614;

    // 0x140b61289: sub r10, rdi
    r10 = v11622;

    // 0x140b61290: add rdx, rax
    rdx = v11630;

    // 0x140b61293: sub r9, rax
    r9 = v11592;

    // 0x140b61296: sub r10, rax
    r10 = v11646;

    // 0x140b612a4: add rdx, r9
    rdx = v11658;

    // 0x140b612a7: sub r10, r9
    r10 = v11674;

    // 0x140b612ae: add r10, rdx
    r10 = v11697;

    // 0x140b612bb: mov rax, qword ptr [rbp - 0xe0]
    rax = v9287;

    // 0x140b612ca: add rcx, rax
    rcx = v11727;

    // 0x140b612d1: mov rax, qword ptr [rbp - 0xa8]
    rax = v9916;

    // 0x140b612df: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10027;

    // 0x140b612e9: or rcx, rax
    rcx = v11767;

    // 0x140b612f6: imul rax, rcx
    rax = v11781;

    // 0x140b61307: imul rcx, qword ptr [rbp - 0x98]
    rcx = v9313;

    // 0x140b6131d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8287;

    // 0x140b61325: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9248;

    // 0x140b6132c: sub rax, rcx
    rax = t245;

    // 0x140b61334: add rax, rcx
    rax = v11820;

    // 0x140b61345: sub rdx, rax
    rdx = t246;

    // 0x140b61352: add rcx, rdx
    rcx = t247;

    // 0x140b61367: sub rdx, rax
    rdx = t248;

    // 0x140b61378: sub rdi, rax
    rdi = t248;

    // 0x140b6137b: sub rsi, rax
    rsi = t248;

    // 0x140b6137e: mov r8, qword ptr [rbp - 0x38]
    r8 = v8590;

    // 0x140b61382: sub r8, rax
    r8 = t248;

    // 0x140b61385: add rax, rcx
    rax = v11834;

    // 0x140b61388: sub rdx, rcx
    rdx = v11879;

    // 0x140b6138b: sub rdi, rcx
    rdi = v11893;

    // 0x140b6138e: sub rsi, rcx
    rsi = v11901;

    // 0x140b61391: sub r8, rcx
    r8 = v11911;

    // 0x140b61398: add rax, rdx
    rax = v11919;

    // 0x140b6139b: sub rdi, rdx
    rdi = v11935;

    // 0x140b6139e: sub rsi, rdx
    rsi = v11943;

    // 0x140b613a1: sub r8, rdx
    r8 = v11951;

    // 0x140b613a8: add rax, rdi
    rax = v11963;

    // 0x140b613ab: sub rsi, rdi
    rsi = v11979;

    // 0x140b613ae: sub r8, rdi
    r8 = v11987;

    // 0x140b613b1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11246;

    // 0x140b613b9: add rax, rsi
    rax = v11999;

    // 0x140b613bc: sub r8, rsi
    r8 = v12015;

    // 0x140b613bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8902;

    // 0x140b613c7: add r8, rax
    r8 = v12029;

    // 0x140b613d8: mov rax, qword ptr [rbp - 0xf0]
    rax = v9328;

    // 0x140b613e7: add r11, rax
    r11 = v12072;

    // 0x140b613ea: mov rax, rcx
    rax = v12023;

    // 0x140b613ed: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v9341;

    // 0x140b61406: add rcx, rdi
    rcx = v12092;

    // 0x140b61425: add rdi, rsi
    rdi = v12114;

    // 0x140b6142c: add rdi, rcx
    rdi = v12104;

    // 0x140b61439: imul rsi, r14
    rsi = t249;

    // 0x140b61441: add rsi, r14
    rsi = v11568;

    // 0x140b61449: mov r9, r12
    r9 = v11344;

    // 0x140b6144c: mov r13d, r9d
    r13 = t250;

    // 0x140b6144f: and r13d, ecx
    r13 = t251;

    // 0x140b61452: mov eax, r9d
    rax = t252;

    // 0x140b61455: and eax, 0x1d41136c
    rax = t253;

    // 0x140b6145a: add eax, eax
    rax = t254;

    // 0x140b6145c: lea edx, [r12 + 0x3d41136c]
    rdx = t255;

    // 0x140b61464: and edx, ecx
    rdx = t256;

    // 0x140b61466: neg eax
    rax = t257;

    // 0x140b61468: lea r8d, [r12 + rax]
    r8 = t258;

    // 0x140b6146c: add r8d, 0x3d41136c
    r8 = t259;

    // 0x140b61473: and r8d, ecx
    r8 = t260;

    // 0x140b61476: mov r15, r12
    r15 = v11344;

    // 0x140b61479: shr r15, 0x1e
    r15 = t261;

    // 0x140b6147d: mov ebx, r15d
    rbx = t262;

    // 0x140b61480: and ebx, ecx
    rbx = t263;

    // 0x140b61482: mov rcx, r12
    rcx = v11344;

    // 0x140b61485: shr rcx, 0x1d
    rcx = t264;

    // 0x140b61489: and ecx, 0xa2cf00b
    rcx = t265;

    // 0x140b61494: seta al
    rax = t266;

    // 0x140b614a1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v10131;

    // 0x140b614a8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10210;

    // 0x140b614b6: adc r15d, 0x25167805
    r15 = t267;

    // 0x140b614bd: mov edx, r15d
    rdx = t267;

    // 0x140b614c0: sub edx, ecx
    rdx = t268;

    // 0x140b614c2: sub edx, eax
    rdx = t269;

    // 0x140b614c4: mov r12d, edx
    r12 = t269;

    // 0x140b614c7: shl rdx, 0x1e
    rdx = t270;

    // 0x140b614cb: or r8, rdx
    r8 = t271;

    // 0x140b614d3: and r12d, edx
    r12 = t272;

    // 0x140b614d6: and r15d, edx
    r15 = t273;

    // 0x140b614d9: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9300;

    // 0x140b614dd: mov r9, rdx
    r9 = v12379;

    // 0x140b614e0: shr r9, 0x3c
    r9 = t274;

    // 0x140b614e4: shr rdx, 0x3b
    rdx = t275;

    // 0x140b614e8: and dl, 3
    rdx = t276;

    // 0x140b614eb: mov r13, rdx
    r13 = v12397;

    // 0x140b614f1: seta dl
    rdx = t277;

    // 0x140b614f4: add ecx, eax
    rcx = t278;

    // 0x140b614f6: sete cl
    rcx = t279;

    // 0x140b614f9: and al, cl
    rax = t280;

    // 0x140b614fb: or al, dl
    rax = t281;

    // 0x140b614fd: add al, r13b
    rax = t282;

    // 0x140b61503: mov r12, qword ptr [rbp - 0x100]
    r12 = v8845;

    // 0x140b6150a: mov rcx, qword ptr [rbp - 8]
    rcx = v11323;

    // 0x140b61517: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11737;

    // 0x140b61520: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8976;

    // 0x140b6152c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11547;

    // 0x140b61538: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11797;

    // 0x140b61544: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12051;

    // 0x140b61560: adc r9b, 0
    r9 = t283;

    // 0x140b6156c: sub r9b, al
    r9 = t284;

    // 0x140b61579: and rcx, r8
    rcx = t285;

    // 0x140b6157c: add r9b, 9
    r9 = t286;

    // 0x140b61580: movzx eax, r9b
    rax = t287;

    // 0x140b61584: shl rax, 0x3c
    rax = t288;

    // 0x140b61588: or rcx, rax
    rcx = t289;

    // 0x140b61595: mov rbx, qword ptr [rbp - 0x108]
    rbx = v9367;

    // 0x140b615a0: sub rax, rcx
    rax = t290;

    // 0x140b615a3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10628;

    // 0x140b615ab: add rax, rcx
    rax = v12625;

    // 0x140b615ae: mov r15, qword ptr [rbp - 0xd0]
    r15 = v10467;

    // 0x140b615b5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9261;

    // 0x140b615c9: mov r13, qword ptr [rbp - 0x68]
    r13 = v10932;

    // 0x140b615e9: lea r8, [r9 + rdi]
    r8 = v12696;

    // 0x140b615ed: mov r11, qword ptr [rbp - 0x70]
    r11 = v10704;

    // 0x140b615f5: sub r9, r8
    r9 = v12692;

    // 0x140b61602: add r10, r9
    r10 = v12714;

    // 0x140b61605: mov rsi, r13
    rsi = v12684;

    // 0x140b6160c: or rsi, r11
    rsi = v12700;

    // 0x140b6160f: mov r13, qword ptr [rbp - 0x80]
    r13 = v9674;

    // 0x140b61613: sub r13, rax
    r13 = t291;

    // 0x140b61636: sub rbx, rax
    rbx = t292;

    // 0x140b61639: sub rsi, rax
    rsi = t292;

    // 0x140b6163c: sub r11, rax
    r11 = t292;

    // 0x140b6163f: add rax, r13
    rax = v12654;

    // 0x140b61642: sub rbx, r13
    rbx = v12763;

    // 0x140b61645: sub rsi, r13
    rsi = v12771;

    // 0x140b61648: sub r11, r13
    r11 = v12779;

    // 0x140b6164b: mov r14, qword ptr [rbp - 0x90]
    r14 = v11087;

    // 0x140b61656: add rax, rbx
    rax = v12787;

    // 0x140b61659: sub rsi, rbx
    rsi = v12803;

    // 0x140b6165c: sub r11, rbx
    r11 = v12811;

    // 0x140b6165f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11246;

    // 0x140b61667: add rax, rsi
    rax = v12825;

    // 0x140b6166a: sub r11, rsi
    r11 = v12841;

    // 0x140b6166d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8902;

    // 0x140b61675: add r11, rax
    r11 = v12855;

    // 0x140b61680: mov r13, qword ptr [rbp - 0x40]
    r13 = v11189;

    // 0x140b61687: add rcx, rdx
    rcx = v12666;

    // 0x140b6168a: sub r13, rdx
    r13 = v12898;

    // 0x140b6169e: sub r13, rax
    r13 = v12914;

    // 0x140b616ae: add rax, rcx
    rax = v12906;

    // 0x140b616c2: add rcx, rdx
    rcx = v12964;

    // 0x140b616d7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9261;

    // 0x140b616ec: add rcx, rax
    rcx = v13011;

    // 0x140b61722: sub r9, r10
    r9 = v12706;

    // 0x140b61725: add rdi, r9
    rdi = v12696;

    // 0x140b6172c: sub r9, rdi
    r9 = v13067;

    // 0x140b61739: add rcx, r9
    rcx = v13095;

    // 0x140b61740: sub r9, rcx
    r9 = v13087;

    // 0x140b6174d: add rdx, r9
    rdx = v13117;

    // 0x140b61754: add rax, qword ptr [rbp - 0x88]
    rax = v9315;

    // 0x140b6175b: add rax, r8
    rax = v13131;

    // 0x140b6175e: add rax, r10
    rax = v13139;

    // 0x140b61761: add rax, rdi
    rax = v13147;

    // 0x140b61764: add rax, rcx
    rax = v13155;

    // 0x140b61767: add rax, rdx
    rax = v13163;

    // 0x140b61782: pop rbp
    rbp = v7538;

    // 0x1403d4af0: mov rsp, r12
    rsp = v12457;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11717;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12483;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7211;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12496;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12509;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7231;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12535;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7235;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7237;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12082;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7538;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12136;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12154;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7541;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12877;

    // 0x14038d2f8: pop rax
    rax = v13255;

    // 0x14038d313: pop rax
    rax = v13523;

    // 0x14038d3d5: pop rbx
    rbx = v13273;

    // 0x14038d3d6: pop rax
    rax = v13570;

    // 0x1401ffbe7: mov rax, qword ptr [r12 + 0xb8]
    rax = v13632;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13948;

    // 0x14038efcd: mov rsp, r12
    rsp = v13915;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;
    zmm0 = t296;
    zmm0 = t297;
    zmm0 = t298;
    zmm0 = t299;
    zmm0 = t300;

    // 0x14038f004: mov r12, rsp
    r12 = v13988;

    // 0x141dbc31b: mov rbp, rsp
    rbp = v14980;

    // 0x141dbc31f: mov rcx, qword ptr [r12]
    rcx = v13223;

    // 0x141dbc323: mov r10, qword ptr [r12 + 0x48]
    r10 = v13235;

    // 0x141dbc328: mov rdi, qword ptr [r12 + 0x80]
    rdi = v13243;

    // 0x141dbc349: mov r8, qword ptr [r12 + 0xf8]
    r8 = v13259;

    // 0x141dbc351: mov r9, qword ptr [r12 + 0x148]
    r9 = v13645;

    // 0x141dbc359: mov r11, qword ptr [r12 + 0x150]
    r11 = v13275;

    // 0x141dbc361: mov rsi, qword ptr [r12 + 0x168]
    rsi = v13279;

    // 0x141dbc398: lea r9, [rcx + 8]
    r9 = t301;

    // 0x141dbc39c: lea rbx, [rcx + 0xa]
    rbx = t302;

    // 0x141dbc3a3: sete r14b
    r14 = t303;

    // 0x141dbc3ab: mov r15, r9
    r15 = v15126;

    // 0x141dbc3ae: cmove r15, rdi
    r15 = v15139;

    // 0x141dbc3b2: cmove r8, rsi
    r8 = v15024;

    // 0x141dbc3c9: cmovne rbx, rdi
    rbx = v15139;

    // 0x141dbc3cd: cmovne r9, r10
    r9 = v15008;

    // 0x141dbc3e5: mov r15, rsi
    r15 = v15024;

    // 0x141dbc3e8: xor r15, r10
    r15 = t304;

    // 0x141dbc40c: cmovne r14, rbx
    r14 = v15232;

    // 0x141dbc410: cmovne r15, rcx
    r15 = v15006;

    // 0x141dbc450: cmove rax, rdi
    rax = v15217;

    // 0x141dbc458: pop rbp
    rbp = v13265;

    // 0x142a19aae: mov rbp, rsp
    rbp = v15352;

    // 0x142a19ab2: mov rcx, qword ptr [r12]
    rcx = v15236;

    // 0x142a19ab6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x142a19ac6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x142a19ace: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x142a19ad6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t305;

    // 0x142a19ae2: lea r8, [r9 + 0x18]
    r8 = t306;

    // 0x142a19ae6: add r9, 0x1a
    r9 = t307;

    // 0x142a19af1: mov r11, r8
    r11 = v15397;

    // 0x142a19af4: cmove r11, r10
    r11 = v15414;

    // 0x142a19afb: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15145;

    // 0x142a19b17: cmovne r9, r10
    r9 = v15414;

    // 0x142a19b1b: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15175;

    // 0x142a19b42: cmovne rsi, r10
    rsi = v15414;

    // 0x142a19b49: cmovne rdx, rcx
    rdx = v15378;

    // 0x142a19b5e: cmove rax, r11
    rax = v15481;

    // 0x142a19b66: pop rbp
    rbp = v15347;

    // 0x1401dd1be: mov rbp, rsp
    rbp = v15559;

    // 0x1401dd1c2: mov rcx, qword ptr [r12]
    rcx = v15509;

    // 0x1401dd1c6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x1401dd1d6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x1401dd1de: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x1401dd1e6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t308;

    // 0x1401dd1f2: lea r8, [r9 + 0x28]
    r8 = t309;

    // 0x1401dd1f6: add r9, 0x2a
    r9 = t310;

    // 0x1401dd201: mov r11, r8
    r11 = v15604;

    // 0x1401dd204: cmove r11, r10
    r11 = v15621;

    // 0x1401dd20b: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15422;

    // 0x1401dd227: cmovne r9, r10
    r9 = v15621;

    // 0x1401dd22b: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15458;

    // 0x1401dd252: cmovne rsi, r10
    rsi = v15621;

    // 0x1401dd259: cmovne rdx, rcx
    rdx = v15585;

    // 0x1401dd26e: cmove rax, r11
    rax = v15688;

    // 0x1401dd276: pop rbp
    rbp = v15554;

    // 0x1417f5b5a: mov rbp, rsp
    rbp = v15766;

    // 0x1417f5b5e: mov rcx, qword ptr [r12]
    rcx = v15716;

    // 0x1417f5b62: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x1417f5b72: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x1417f5b7a: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x1417f5b82: xor rdx, qword ptr [r12 + 0x80]
    rdx = t311;

    // 0x1417f5b8e: lea r8, [r9 + 0x40]
    r8 = t312;

    // 0x1417f5b92: add r9, 0x42
    r9 = t313;

    // 0x1417f5b9d: mov r11, r8
    r11 = v15811;

    // 0x1417f5ba0: cmove r11, r10
    r11 = v15828;

    // 0x1417f5ba7: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15629;

    // 0x1417f5bc3: cmovne r9, r10
    r9 = v15828;

    // 0x1417f5bc7: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15665;

    // 0x1417f5bee: cmovne rsi, r10
    rsi = v15828;

    // 0x1417f5bf5: cmovne rdx, rcx
    rdx = v15792;

    // 0x1417f5c0a: cmove rax, r11
    rax = v15895;

    // 0x1417f5c12: pop rbp
    rbp = v15761;

    // 0x141ed6c7e: mov rbp, rsp
    rbp = v15973;

    // 0x141ed6c82: mov rcx, qword ptr [r12]
    rcx = v15923;

    // 0x141ed6c86: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x141ed6c96: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x141ed6c9e: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x141ed6ca6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t314;

    // 0x141ed6cb2: lea r8, [r9 + 0x50]
    r8 = t315;

    // 0x141ed6cb6: add r9, 0x52
    r9 = t316;

    // 0x141ed6cc1: mov r11, r8
    r11 = v16018;

    // 0x141ed6cc4: cmove r11, r10
    r11 = v16035;

    // 0x141ed6ccb: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v15836;

    // 0x141ed6ce7: cmovne r9, r10
    r9 = v16035;

    // 0x141ed6ceb: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v15872;

    // 0x141ed6d12: cmovne rsi, r10
    rsi = v16035;

    // 0x141ed6d19: cmovne rdx, rcx
    rdx = v15999;

    // 0x141ed6d2e: cmove rax, r11
    rax = v16102;

    // 0x141ed6d36: pop rbp
    rbp = v15968;

    // 0x1417864ba: mov rbp, rsp
    rbp = v16180;

    // 0x1417864be: mov rcx, qword ptr [r12]
    rcx = v16130;

    // 0x1417864c2: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x1417864d2: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x1417864da: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x1417864e2: xor rdx, qword ptr [r12 + 0x80]
    rdx = t317;

    // 0x1417864ee: lea r8, [r9 + 0x60]
    r8 = t318;

    // 0x1417864f2: add r9, 0x62
    r9 = t319;

    // 0x1417864fd: mov r11, r8
    r11 = v16225;

    // 0x141786500: cmove r11, r10
    r11 = v16242;

    // 0x141786507: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16043;

    // 0x141786523: cmovne r9, r10
    r9 = v16242;

    // 0x141786527: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16079;

    // 0x14178654e: cmovne rsi, r10
    rsi = v16242;

    // 0x141786555: cmovne rdx, rcx
    rdx = v16206;

    // 0x14178656a: cmove rax, r11
    rax = v16309;

    // 0x141786572: pop rbp
    rbp = v16175;

    // 0x1429ed1b8: mov rbp, rsp
    rbp = v16387;

    // 0x1429ed1bc: mov rcx, qword ptr [r12]
    rcx = v16337;

    // 0x1429ed1c0: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x1429ed1d0: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x1429ed1d8: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x1429ed1e0: xor rdx, qword ptr [r12 + 0x80]
    rdx = t320;

    // 0x1429ed1ec: lea r8, [r9 + 0x70]
    r8 = t321;

    // 0x1429ed1f0: add r9, 0x72
    r9 = t322;

    // 0x1429ed1fb: mov r11, r8
    r11 = v16432;

    // 0x1429ed1fe: cmove r11, r10
    r11 = v16449;

    // 0x1429ed205: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16250;

    // 0x1429ed221: cmovne r9, r10
    r9 = v16449;

    // 0x1429ed225: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16286;

    // 0x1429ed24c: cmovne rsi, r10
    rsi = v16449;

    // 0x1429ed253: cmovne rdx, rcx
    rdx = v16413;

    // 0x1429ed268: cmove rax, r11
    rax = v16516;

    // 0x1429ed270: pop rbp
    rbp = v16382;

    // 0x142b49f3e: mov rbp, rsp
    rbp = v16594;

    // 0x142b49f42: mov rcx, qword ptr [r12]
    rcx = v16544;

    // 0x142b49f46: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x142b49f56: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x142b49f5e: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x142b49f66: xor rdx, qword ptr [r12 + 0x80]
    rdx = t323;

    // 0x142b49f75: lea r8, [r9 + 0x80]
    r8 = t324;

    // 0x142b49f7c: add r9, 0x82
    r9 = t325;

    // 0x142b49f8a: mov r11, r8
    r11 = v16639;

    // 0x142b49f8d: cmove r11, r10
    r11 = v16656;

    // 0x142b49f94: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16457;

    // 0x142b49fb0: cmovne r9, r10
    r9 = v16656;

    // 0x142b49fb4: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16493;

    // 0x142b49fdb: cmovne rsi, r10
    rsi = v16656;

    // 0x142b49fe2: cmovne rdx, rcx
    rdx = v16620;

    // 0x142b49ff7: cmove rax, r11
    rax = v16723;

    // 0x142b49fff: pop rbp
    rbp = v16589;

    // 0x140236ec4: mov rbp, rsp
    rbp = v16801;

    // 0x140236ec8: mov rcx, qword ptr [r12]
    rcx = v16751;

    // 0x140236ecc: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x140236edc: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x140236ee4: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x140236eec: xor rdx, qword ptr [r12 + 0x80]
    rdx = t326;

    // 0x140236efb: lea r8, [r9 + 0x98]
    r8 = t327;

    // 0x140236f02: add r9, 0x9a
    r9 = t328;

    // 0x140236f10: mov r11, r8
    r11 = v16846;

    // 0x140236f13: cmove r11, r10
    r11 = v16863;

    // 0x140236f1a: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16664;

    // 0x140236f36: cmovne r9, r10
    r9 = v16863;

    // 0x140236f3a: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16700;

    // 0x140236f61: cmovne rsi, r10
    rsi = v16863;

    // 0x140236f68: cmovne rdx, rcx
    rdx = v16827;

    // 0x140236f7d: cmove rax, r11
    rax = v16930;

    // 0x140236f85: pop rbp
    rbp = v16796;

    // 0x1429a779e: mov rbp, rsp
    rbp = v17008;

    // 0x1429a77a2: mov rcx, qword ptr [r12]
    rcx = v16958;

    // 0x1429a77a6: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x1429a77b6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x1429a77be: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x1429a77c6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t329;

    // 0x1429a77d5: lea r8, [r9 + 0xa8]
    r8 = t330;

    // 0x1429a77dc: add r9, 0xaa
    r9 = t331;

    // 0x1429a77ea: mov r11, r8
    r11 = v17053;

    // 0x1429a77ed: cmove r11, r10
    r11 = v17070;

    // 0x1429a77f4: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v16871;

    // 0x1429a7810: cmovne r9, r10
    r9 = v17070;

    // 0x1429a7814: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v16907;

    // 0x1429a783b: cmovne rsi, r10
    rsi = v17070;

    // 0x1429a7842: cmovne rdx, rcx
    rdx = v17034;

    // 0x1429a7857: cmove rax, r11
    rax = v17137;

    // 0x1429a785f: pop rbp
    rbp = v17003;

    // 0x141077536: mov rbp, rsp
    rbp = v17215;

    // 0x14107753a: mov rcx, qword ptr [r12]
    rcx = v17165;

    // 0x14107753e: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x14107754e: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x141077556: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x14107755e: xor rdx, qword ptr [r12 + 0x80]
    rdx = t332;

    // 0x14107756d: lea r8, [r9 + 0xb8]
    r8 = t333;

    // 0x141077574: add r9, 0xba
    r9 = t334;

    // 0x141077582: mov r11, r8
    r11 = v17260;

    // 0x141077585: cmove r11, r10
    r11 = v17277;

    // 0x14107758c: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17078;

    // 0x1410775a8: cmovne r9, r10
    r9 = v17277;

    // 0x1410775ac: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17114;

    // 0x1410775d3: cmovne rsi, r10
    rsi = v17277;

    // 0x1410775da: cmovne rdx, rcx
    rdx = v17241;

    // 0x1410775ef: cmove rax, r11
    rax = v17344;

    // 0x1410775f7: pop rbp
    rbp = v17210;

    // 0x14018e73d: mov rbp, rsp
    rbp = v17422;

    // 0x14018e741: mov rcx, qword ptr [r12]
    rcx = v17372;

    // 0x14018e745: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x14018e755: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x14018e75d: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x14018e765: xor rdx, qword ptr [r12 + 0x80]
    rdx = t335;

    // 0x14018e774: lea r8, [r9 + 0xc8]
    r8 = t336;

    // 0x14018e77b: add r9, 0xca
    r9 = t337;

    // 0x14018e789: mov r11, r8
    r11 = v17467;

    // 0x14018e78c: cmove r11, r10
    r11 = v17484;

    // 0x14018e793: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17285;

    // 0x14018e7af: cmovne r9, r10
    r9 = v17484;

    // 0x14018e7b3: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17321;

    // 0x14018e7da: cmovne rsi, r10
    rsi = v17484;

    // 0x14018e7e1: cmovne rdx, rcx
    rdx = v17448;

    // 0x14018e7f6: cmove rax, r11
    rax = v17551;

    // 0x14018e7fe: pop rbp
    rbp = v17417;

    // 0x14014e38e: mov rbp, rsp
    rbp = v17629;

    // 0x14014e392: mov rcx, qword ptr [r12]
    rcx = v17579;

    // 0x14014e396: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x14014e3a6: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x14014e3ae: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x14014e3b6: xor rdx, qword ptr [r12 + 0x80]
    rdx = t338;

    // 0x14014e3c5: lea r8, [r9 + 0xd8]
    r8 = t339;

    // 0x14014e3cc: add r9, 0xda
    r9 = t340;

    // 0x14014e3da: mov r11, r8
    r11 = v17674;

    // 0x14014e3dd: cmove r11, r10
    r11 = v17691;

    // 0x14014e3e4: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17492;

    // 0x14014e400: cmovne r9, r10
    r9 = v17691;

    // 0x14014e404: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17528;

    // 0x14014e42b: cmovne rsi, r10
    rsi = v17691;

    // 0x14014e432: cmovne rdx, rcx
    rdx = v17655;

    // 0x14014e447: cmove rax, r11
    rax = v17758;

    // 0x14014e44f: pop rbp
    rbp = v17624;

    // 0x14011357c: mov rbp, rsp
    rbp = v17836;

    // 0x140113580: mov rcx, qword ptr [r12]
    rcx = v17786;

    // 0x140113584: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x140113594: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x14011359c: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x1401135a4: xor rdx, qword ptr [r12 + 0x80]
    rdx = t341;

    // 0x1401135b3: lea r8, [r9 + 0xf0]
    r8 = t342;

    // 0x1401135ba: add r9, 0xf2
    r9 = t343;

    // 0x1401135c8: mov r11, r8
    r11 = v17881;

    // 0x1401135cb: cmove r11, r10
    r11 = v17898;

    // 0x1401135d2: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17699;

    // 0x1401135ee: cmovne r9, r10
    r9 = v17898;

    // 0x1401135f2: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17735;

    // 0x140113619: cmovne rsi, r10
    rsi = v17898;

    // 0x140113620: cmovne rdx, rcx
    rdx = v17862;

    // 0x140113635: cmove rax, r11
    rax = v17965;

    // 0x14011363d: pop rbp
    rbp = v17831;

    // 0x14013f4ec: mov rbp, rsp
    rbp = v18043;

    // 0x14013f4f0: mov rcx, qword ptr [r12]
    rcx = v17993;

    // 0x14013f4f4: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x14013f504: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x14013f50c: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x14013f514: xor rdx, qword ptr [r12 + 0x80]
    rdx = t344;

    // 0x14013f523: lea r8, [r9 + 0x100]
    r8 = t345;

    // 0x14013f52a: add r9, 0x102
    r9 = t346;

    // 0x14013f538: mov r11, r8
    r11 = v18088;

    // 0x14013f53b: cmove r11, r10
    r11 = v18105;

    // 0x14013f542: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v17906;

    // 0x14013f55e: cmovne r9, r10
    r9 = v18105;

    // 0x14013f562: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v17942;

    // 0x14013f589: cmovne rsi, r10
    rsi = v18105;

    // 0x14013f590: cmovne rdx, rcx
    rdx = v18069;

    // 0x14013f5a5: cmove rax, r11
    rax = v18172;

    // 0x14013f5ad: pop rbp
    rbp = v18038;

    // 0x142543a1e: mov rbp, rsp
    rbp = v18250;

    // 0x142543a22: mov rcx, qword ptr [r12]
    rcx = v18200;

    // 0x142543a26: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x142543a36: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x142543a3e: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x142543a46: xor rdx, qword ptr [r12 + 0x80]
    rdx = t347;

    // 0x142543a55: lea r8, [r9 + 0x118]
    r8 = t348;

    // 0x142543a5c: add r9, 0x11a
    r9 = t349;

    // 0x142543a6a: mov r11, r8
    r11 = v18295;

    // 0x142543a6d: cmove r11, r10
    r11 = v18312;

    // 0x142543a74: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v18113;

    // 0x142543a90: cmovne r9, r10
    r9 = v18312;

    // 0x142543a94: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v18149;

    // 0x142543abb: cmovne rsi, r10
    rsi = v18312;

    // 0x142543ac2: cmovne rdx, rcx
    rdx = v18276;

    // 0x142543ad7: cmove rax, r11
    rax = v18379;

    // 0x142543adf: pop rbp
    rbp = v18245;

    // 0x142b1ce23: mov rbp, rsp
    rbp = v18457;

    // 0x142b1ce27: mov rcx, qword ptr [r12]
    rcx = v18407;

    // 0x142b1ce2b: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x142b1ce3b: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x142b1ce43: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x142b1ce4b: xor rdx, qword ptr [r12 + 0x80]
    rdx = t350;

    // 0x142b1ce5a: lea r8, [r9 + 0x1b8]
    r8 = t351;

    // 0x142b1ce61: add r9, 0x1ba
    r9 = t352;

    // 0x142b1ce6f: mov r11, r8
    r11 = v18502;

    // 0x142b1ce72: cmove r11, r10
    r11 = v18519;

    // 0x142b1ce79: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v18320;

    // 0x142b1ce95: cmovne r9, r10
    r9 = v18519;

    // 0x142b1ce99: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v18356;

    // 0x142b1cec0: cmovne rsi, r10
    rsi = v18519;

    // 0x142b1cec7: cmovne rdx, rcx
    rdx = v18483;

    // 0x142b1cedc: cmove rax, r11
    rax = v18586;

    // 0x142b1cee4: pop rbp
    rbp = v18452;

    // 0x141358b94: mov rbp, rsp
    rbp = v18664;

    // 0x141358b98: mov rcx, qword ptr [r12]
    rcx = v18614;

    // 0x141358b9c: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x141358bac: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x141358bb4: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x141358bbc: xor rdx, qword ptr [r12 + 0x80]
    rdx = t353;

    // 0x141358bcb: lea r8, [r9 + 0x1d0]
    r8 = t354;

    // 0x141358bd2: add r9, 0x1d2
    r9 = t355;

    // 0x141358be0: mov r11, r8
    r11 = v18709;

    // 0x141358be3: cmove r11, r10
    r11 = v18726;

    // 0x141358bea: cmove rdi, qword ptr [r12 + 0x168]
    rdi = v18527;

    // 0x141358c06: cmovne r9, r10
    r9 = v18726;

    // 0x141358c0a: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v18563;

    // 0x141358c31: cmovne rsi, r10
    rsi = v18726;

    // 0x141358c38: cmovne rdx, rcx
    rdx = v18690;

    // 0x141358c4d: cmove rax, r11
    rax = v18793;

    // 0x141358c55: pop rbp
    rbp = v18659;

    // 0x14015a20f: mov rbp, rsp
    rbp = v18871;

    // 0x14015a213: mov rcx, qword ptr [r12]
    rcx = v18821;

    // 0x14015a217: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v15205;

    // 0x14015a227: mov rdx, qword ptr [r12 + 0x148]
    rdx = v15194;

    // 0x14015a22f: mov r9, qword ptr [r12 + 0x150]
    r9 = v15006;

    // 0x14015a237: xor rdx, qword ptr [r12 + 0x80]
    rdx = t356;

    // 0x14015a246: lea r8, [r9 + 0x1e8]
    r8 = t357;

    // 0x14015a257: mov r11, r8
    r11 = v18916;

    // 0x14015a25a: cmove r11, r10
    r11 = v18927;

    // 0x14015a25e: add r9, 0x1ea
    r9 = t358;

    // 0x14015a278: cmovne r9, r10
    r9 = v18927;

    // 0x14015a27c: cmovne r8, qword ptr [r12 + 0x48]
    r8 = v18770;

    // 0x14015a2a3: cmovne rsi, r10
    rsi = v18927;

    // 0x14015a2aa: cmovne rdx, rcx
    rdx = v18897;

    // 0x14015a2bf: cmove rax, r11
    rax = v18998;

    // 0x14015a2c7: pop rbp
    rbp = v18866;

    // 0x140ef9648: mov rcx, qword ptr [r12 + 0x80]
    rcx = v15024;

    // 0x140ef9668: mov rdi, qword ptr [r12 + 0x148]
    rdi = v15194;

    // 0x140ef9670: mov r8, qword ptr [r12 + 0x150]
    r8 = v15006;

    // 0x140ef9678: mov r9, rdi
    r9 = v19084;

    // 0x140ef967b: xor r9, rcx
    r9 = t359;

    // 0x140ef9689: lea r8, [r8 + 0x130]
    r8 = t360;

    // 0x140ef9690: cmove r8, qword ptr [r12 + 0x48]
    r8 = v18975;

    // 0x140ef969b: cmove r9, rcx
    r9 = v19076;

    // 0x140ef969f: cmovne rsi, r10
    rsi = v19082;

    // 0x140ef96a3: cmovne rdx, r10
    rdx = v19080;

    // 0x140ef96b7: cmove r10, rdi
    r10 = v19084;

    // 0x140ef96d5: cmove rdx, rcx
    rdx = v19179;

    // 0x141200e79: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v15205;

    // 0x141200e95: mov rdx, qword ptr [rcx + 0x60]
    rdx = v15020;

    // 0x141200e99: mov rsi, qword ptr [rcx + 0x68]
    rsi = v15022;

    // 0x141200e9d: mov rdi, qword ptr [rcx + 0x70]
    rdi = v15010;

    // 0x141200ea1: mov r8, qword ptr [rcx + 0x78]
    r8 = v15008;

    // 0x141200ea5: mov rcx, qword ptr [rcx + 0x80]
    rcx = v15018;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v19307;

    // 0x14038d534: mov rsp, r12
    rsp = v14961;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t361;
    zmm0 = t362;
    zmm0 = t363;
    zmm0 = t297;
    zmm0 = t364;
    zmm0 = t365;
    zmm0 = t366;

    // 0x14038d56b: mov r12, rsp
    r12 = v20133;

    // 0x1400102ba: mov rax, qword ptr [r12 + 0x190]
    rax = v19220;

    // 0x14047480c: mov rsp, r12
    rsp = v20142;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v19026;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v19218;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v19216;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v13257;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v20161;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v19212;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v19214;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v20231;

    // 0x14038d0c9: pop rax
    rax = v20488;

    // 0x14038d18b: pop rbx
    rbx = v20249;

    // 0x14038d18c: pop rax
    rax = v20535;

    // 0x1411068be: mov rax, qword ptr [r12]
    rax = v20884;

    // 0x141af58c0: mov rbp, rsp
    rbp = v20977;

    // 0x141af58c3: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x141af58ca: mov r8, qword ptr [r12 + 0xa8]
    r8 = v20522;

    // 0x141af58d2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v20597;

    // 0x141af58e1: mov r9, qword ptr [r12 + 0x198]
    r9 = v20938;

    // 0x141af592f: mov rcx, r11
    rcx = v21087;

    // 0x141af5949: mov r10, r8
    r10 = v20999;

    // 0x141af594c: add rax, rdx
    rax = v21119;

    // 0x141af5979: mov rsi, rcx
    rsi = v21166;

    // 0x141af598c: mov rcx, qword ptr [r12]
    rcx = v20917;

    // 0x141af599b: mov rcx, qword ptr [r12 + 8]
    rcx = v20199;

    // 0x141af59a4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v20205;

    // 0x141af59b0: mov rcx, qword ptr [r12 + 0x48]
    rcx = v20209;

    // 0x141af59bc: mov rcx, qword ptr [r12 + 0x50]
    rcx = v20211;

    // 0x141af59c5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v20219;

    // 0x141af59d1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v20229;

    // 0x141af59e0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v20613;

    // 0x141af59ec: mov rcx, qword ptr [r12 + 0x108]
    rcx = v20237;

    // 0x141af59fb: mov rcx, qword ptr [r12 + 0x128]
    rcx = v20243;

    // 0x141af5a0a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v20610;

    // 0x141af5a19: mov rcx, qword ptr [r12 + 0x158]
    rcx = v20251;

    // 0x141af5a25: mov rcx, qword ptr [r12 + 0x170]
    rcx = v20255;

    // 0x141af5a42: or rdi, r13
    rdi = v21042;

    // 0x141af5a49: mov r14, r11
    r14 = v21087;

    // 0x141af5a64: imul r14, rdi
    r14 = v21417;

    // 0x141af5a87: mov r12, rcx
    r12 = v21472;

    // 0x141af5ab5: add rax, rdx
    rax = v21506;

    // 0x141af5af0: mov rdx, rax
    rdx = v21523;

    // 0x141af5b3f: mov r14, r10
    r14 = v21127;

    // 0x141af5b53: mov r12, r9
    r12 = v21014;

    // 0x141af5b71: mov rax, rdx
    rax = v21798;

    // 0x141af5b74: mov r10, qword ptr [rbp - 0x18]
    r10 = v21072;

    // 0x141af5b8c: sub rdx, rax
    rdx = v21834;

    // 0x141af5b9c: add rax, rcx
    rax = v21756;

    // 0x141af5b9f: mov r9, rcx
    r9 = v21756;

    // 0x141af5bb4: mov r8, rsi
    r8 = v21874;

    // 0x141af5bcf: lea rcx, [rsi + rax]
    rcx = v21874;

    // 0x141af5bd6: mov rdx, rsi
    rdx = v21874;

    // 0x141af5bea: or rax, rcx
    rax = v21902;

    // 0x141af5bf7: mov r15, r9
    r15 = v21868;

    // 0x141af5bfd: imul r15, qword ptr [rbp - 0x30]
    r15 = v21978;

    // 0x141af5c38: add rcx, r9
    rcx = v21868;

    // 0x141af5c3b: mov r10, r9
    r10 = v21868;

    // 0x141af5c5d: mov rax, r15
    rax = v22072;

    // 0x141af5ca0: mov rsi, rdx
    rsi = v22178;

    // 0x141af5cc3: mov r10, r13
    r10 = v21205;

    // 0x141af5d4b: mov r14, rdx
    r14 = v22460;

    // 0x141af5d8d: mov r13, qword ptr [rbp - 0x58]
    r13 = v20999;

    // 0x141af5d94: mov rsi, r14
    rsi = v22601;

    // 0x141af5db2: mov r10, r8
    r10 = v22451;

    // 0x141af5dd1: mov rdi, rax
    rdi = v22671;

    // 0x141af5ddb: mov rbx, r8
    rbx = v22684;

    // 0x141af5de1: mov r11, rax
    r11 = v22671;

    // 0x141af5e20: mov rdx, rdi
    rdx = v22810;

    // 0x141af5e2a: mov rcx, rdx
    rcx = v22828;

    // 0x141af5e31: mov r11, rdx
    r11 = v22828;

    // 0x141af5e48: mov r10, rdi
    r10 = v22810;

    // 0x141af5e52: mov rcx, r10
    rcx = v22875;

    // 0x141af5e59: mov rdx, r10
    rdx = v22875;

    // 0x141af5e7b: mov r10, rdi
    r10 = v22810;

    // 0x141af5e85: mov rcx, r10
    rcx = v22937;

    // 0x141af5e8c: mov r15, r10
    r15 = v22937;

    // 0x141af5ece: mov rcx, rdi
    rcx = v23018;

    // 0x141af5ed5: mov r11, rdi
    r11 = v23018;

    // 0x141af5f13: mov rax, qword ptr [rbp - 8]
    rax = v21417;

    // 0x141af5f17: sub rax, rsi
    rax = v23132;

    // 0x141af5f1a: imul rax, qword ptr [rbp - 0x30]
    rax = v23134;

    // 0x141af5f23: add rsi, qword ptr [rbp - 0x80]
    rsi = v21472;

    // 0x141af5f27: mov rdx, r13
    rdx = v22599;

    // 0x141af5f3e: mov r12, qword ptr [rbp - 0x38]
    r12 = v21768;

    // 0x141af5f61: mov r11, rcx
    r11 = v23198;

    // 0x141af5f64: mov rbx, rcx
    rbx = v23198;

    // 0x141af5f6e: mov rcx, r11
    rcx = v23215;

    // 0x141af5f75: mov r9, r11
    r9 = v23215;

    // 0x141af5f9d: mov r8, rbx
    r8 = v23206;

    // 0x141af5fa7: mov rcx, r8
    rcx = v23276;

    // 0x141af5fae: mov r11, r8
    r11 = v23276;

    // 0x141af5fcc: mov r8, rbx
    r8 = v23206;

    // 0x141af5fcf: mov r15, rbx
    r15 = v23206;

    // 0x141af5fd9: mov rcx, r8
    rcx = v23336;

    // 0x141af5fe0: mov rbx, r8
    rbx = v23336;

    // 0x141af6015: mov rbx, r10
    rbx = v23167;

    // 0x141af6033: mov r8, r15
    r8 = v23327;

    // 0x141af6036: mov r13, r15
    r13 = v23327;

    // 0x141af6047: mov rcx, r8
    rcx = v23464;

    // 0x141af604e: mov r15, r8
    r15 = v23464;

    // 0x141af606f: mov rax, qword ptr [rbp - 8]
    rax = v23142;

    // 0x141af6088: mov rsi, rax
    rsi = v23540;

    // 0x141af60a8: mov rcx, rsi
    rcx = v23547;

    // 0x141af60af: add rdi, rbx
    rdi = v23416;

    // 0x141af60b2: mov r8, qword ptr [rbp - 0x48]
    r8 = v21205;

    // 0x141af60c4: imul r9, qword ptr [rbp - 0x68]
    r9 = t367;

    // 0x141af60d0: mov rsi, r10
    rsi = v23414;

    // 0x141af60db: mov r9, rcx
    r9 = v23576;

    // 0x141af60de: add rax, rbx
    rax = v23416;

    // 0x141af60e1: mov rcx, rax
    rcx = v23632;

    // 0x141af60e8: mov r10, r8
    r10 = v23590;

    // 0x141af60eb: mov r8, qword ptr [rbp - 0x28]
    r8 = v21337;

    // 0x141af60f3: mov rcx, qword ptr [rdi + rsi]
    rcx = v23648;

    // 0x141af60fe: mov r8, rsi
    r8 = v23613;

    // 0x141af6101: mov rsi, rcx
    rsi = v23661;

    // 0x141af6104: shr rsi, 0x24
    rsi = t368;

    // 0x141af6108: add rcx, 0xc
    rcx = t369;

    // 0x141af6116: and rcx, r12
    rcx = t370;

    // 0x141af611d: adc esi, 0
    rsi = t371;

    // 0x141af6120: shl rsi, 0x24
    rsi = t372;

    // 0x141af612b: sub rcx, r11
    rcx = t373;

    // 0x141af612e: add rcx, rsi
    rcx = t374;

    // 0x141af6147: add rdi, qword ptr [rbp - 0x60]
    rdi = v21798;

    // 0x141af614f: mov r14, r9
    r14 = v23630;

    // 0x141af6152: add rcx, rbx
    rcx = v23416;

    // 0x141af6159: mov sil, byte ptr [rcx + r8]
    rsi = t375;

    // 0x141af6162: sub rax, rdi
    rax = v23632;

    // 0x141af6165: add rdi, r8
    rdi = v23674;

    // 0x141af616c: mov rax, qword ptr [rax + rdi]
    rax = v23648;

    // 0x141af6174: lea r15, [rax + 0xc]
    r15 = t376;

    // 0x141af6178: and r15, r12
    r15 = t377;

    // 0x141af617b: shr rax, 0x24
    rax = t378;

    // 0x141af6183: adc eax, 0
    rax = t379;

    // 0x141af6186: sub r15, r11
    r15 = t380;

    // 0x141af6189: shl rax, 0x24
    rax = t381;

    // 0x141af618d: add r15, rax
    r15 = t382;

    // 0x141af6190: mov eax, esi
    rax = t383;

    // 0x141af6192: shr al, 3
    rax = t384;

    // 0x141af6195: mov ecx, esi
    rcx = t385;

    // 0x141af6197: shr cl, 2
    rcx = t386;

    // 0x141af619a: and cl, 4
    rcx = t387;

    // 0x141af619d: mov r9d, eax
    r9 = t388;

    // 0x141af61a0: add al, 2
    rax = t389;

    // 0x141af61a2: mov r11d, eax
    r11 = t390;

    // 0x141af61a5: add al, cl
    rax = t391;

    // 0x141af61a7: mov ecx, eax
    rcx = t392;

    // 0x141af61a9: shl al, 3
    rax = t393;

    // 0x141af61ac: mov edi, esi
    rdi = t394;

    // 0x141af61ae: and dil, 7
    rdi = t395;

    // 0x141af61b2: or dil, al
    rdi = t396;

    // 0x141af61bd: add r15, rbx
    r15 = v23416;

    // 0x141af61c0: imul r15, r10
    r15 = 0x0;

    // 0x141af61c4: mov r12, r10
    r12 = v23646;

    // 0x141af61c7: and r9b, 7
    r9 = t397;

    // 0x141af61cb: and r11b, 7
    r11 = t398;

    // 0x141af61cf: and cl, 7
    rcx = t399;

    // 0x141af61d2: shr sil, 6
    rsi = t400;

    // 0x141af61d9: adc sil, 0
    rsi = t401;

    // 0x141af61e0: sbb sil, 0
    rsi = t402;

    // 0x141af61ee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v21768;

    // 0x141af6209: add r8, rbx
    r8 = v23416;

    // 0x141af623e: mov r10, qword ptr [rbp - 0x50]
    r10 = v21246;

    // 0x141af6242: mov r11, r10
    r11 = v24133;

    // 0x141af6245: xor r11, rdx
    r11 = t403;

    // 0x141af6248: imul r11, rdx
    r11 = t404;

    // 0x141af624c: mov rcx, r11
    rcx = v24144;

    // 0x141af624f: shr rcx, 0x3c
    rcx = t405;

    // 0x141af6253: mov rax, r11
    rax = v24144;

    // 0x141af6256: shr rax, 0x20
    rax = t406;

    // 0x141af625a: shr rax, cl
    rax = t407;

    // 0x141af625d: xor rax, r11
    rax = t408;

    // 0x141af626a: mov rbx, r10
    rbx = v24133;

    // 0x141af626d: xor rbx, r11
    rbx = t409;

    // 0x141af6270: imul rbx, r11
    rbx = t410;

    // 0x141af6274: mov rcx, rbx
    rcx = v24191;

    // 0x141af6277: shr rcx, 0x3c
    rcx = t411;

    // 0x141af627b: mov r9, rbx
    r9 = v24191;

    // 0x141af627e: shr r9, 0x20
    r9 = t412;

    // 0x141af6282: shr r9, cl
    r9 = t413;

    // 0x141af6285: imul rax, rdx
    rax = t414;

    // 0x141af6289: xor r9, rbx
    r9 = t415;

    // 0x141af628c: imul r9, r11
    r9 = t416;

    // 0x141af629a: mov r11, r10
    r11 = v24133;

    // 0x141af629d: xor r11, rdx
    r11 = t417;

    // 0x141af62a0: imul r11, rdx
    r11 = t418;

    // 0x141af62a4: mov rcx, r11
    rcx = v24246;

    // 0x141af62a7: shr rcx, 0x3c
    rcx = t419;

    // 0x141af62ab: mov rbx, r11
    rbx = v24246;

    // 0x141af62ae: shr rbx, 0x20
    rbx = t420;

    // 0x141af62b2: shr rbx, cl
    rbx = t421;

    // 0x141af62b5: xor rbx, r11
    rbx = t422;

    // 0x141af62b8: imul rbx, rdx
    rbx = t423;

    // 0x141af62bc: xor rbx, rax
    rbx = t424;

    // 0x141af62c9: xor r11, rbx
    r11 = t425;

    // 0x141af62d6: mov rbx, r10
    rbx = v24133;

    // 0x141af62d9: xor rbx, rdx
    rbx = t426;

    // 0x141af62dc: imul rbx, rdx
    rbx = t427;

    // 0x141af62e0: mov rcx, rbx
    rcx = v24313;

    // 0x141af62e3: shr rcx, 0x3c
    rcx = t428;

    // 0x141af62e7: mov r14, rbx
    r14 = v24313;

    // 0x141af62ea: shr r14, 0x20
    r14 = t429;

    // 0x141af62ee: shr r14, cl
    r14 = t430;

    // 0x141af62f1: xor r14, rbx
    r14 = t431;

    // 0x141af62f4: imul r14, rdx
    r14 = t432;

    // 0x141af62f8: xor r14, rax
    r14 = t433;

    // 0x141af6305: xor rcx, r14
    rcx = t434;

    // 0x141af6308: shl sil, 6
    rsi = t435;

    // 0x141af630c: and dil, 0x3f
    rdi = t436;

    // 0x141af6310: or dil, sil
    rdi = t437;

    // 0x141af6313: add dil, 0x80
    rdi = t438;

    // 0x141af6326: xor r9, rax
    r9 = t439;

    // 0x141af633a: add rdx, r9
    rdx = t440;

    // 0x141af633f: or rcx, r11
    rcx = t441;

    // 0x141af6342: sete sil
    rsi = t442;

    // 0x141af6350: mov rdi, r10
    rdi = v24133;

    // 0x141af6353: xor rdi, r11
    rdi = t443;

    // 0x141af6356: imul rdi, r11
    rdi = t444;

    // 0x141af635a: mov rcx, rdi
    rcx = v24472;

    // 0x141af635d: shr rcx, 0x3c
    rcx = t445;

    // 0x141af6361: mov rbx, rdi
    rbx = v24472;

    // 0x141af6364: shr rbx, 0x20
    rbx = t446;

    // 0x141af6368: shr rbx, cl
    rbx = t447;

    // 0x141af636b: xor rbx, rdi
    rbx = t448;

    // 0x141af636e: imul rbx, r11
    rbx = t449;

    // 0x141af6372: xor rbx, rax
    rbx = t450;

    // 0x141af6387: sete al
    rax = t451;

    // 0x141af638a: and eax, esi
    rax = t452;

    // 0x141af638c: mov r8, rax
    r8 = v24534;

    // 0x141af6393: movabs r11, 0x1ac6ddaeda76e477
    r11 = 0x1ac6ddaeda76e477;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t467;
    *(uint8_t*)0x7fff001fee96 = t468;
    *(uint8_t*)0x7fff001fee95 = t469;
    *(uint8_t*)0x7fff001fee94 = t470;
    *(uint8_t*)0x7fff001fee93 = t471;
    *(uint8_t*)0x7fff001fee92 = t472;
    *(uint8_t*)0x7fff001fee91 = t473;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t474;
    *(uint8_t*)0x7fff001feece = t475;
    *(uint8_t*)0x7fff001feecd = t476;
    *(uint8_t*)0x7fff001feecc = t477;
    *(uint8_t*)0x7fff001feecb = t478;
    *(uint8_t*)0x7fff001feeca = t479;
    *(uint8_t*)0x7fff001feec9 = t480;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t488;
    *(uint8_t*)0x7fff001fef2e = t489;
    *(uint8_t*)0x7fff001fef2d = t490;
    *(uint8_t*)0x7fff001fef2c = t491;
    *(uint8_t*)0x7fff001fef2b = t492;
    *(uint8_t*)0x7fff001fef2a = t493;
    *(uint8_t*)0x7fff001fef29 = t494;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t495;
    *(uint8_t*)0x7fff001fef3e = t496;
    *(uint8_t*)0x7fff001fef3d = t497;
    *(uint8_t*)0x7fff001fef3c = t498;
    *(uint8_t*)0x7fff001fef3b = t499;
    *(uint8_t*)0x7fff001fef3a = t500;
    *(uint8_t*)0x7fff001fef39 = t501;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t502;
    *(uint8_t*)0x7fff001fef46 = t503;
    *(uint8_t*)0x7fff001fef45 = t504;
    *(uint8_t*)0x7fff001fef44 = t505;
    *(uint8_t*)0x7fff001fef43 = t506;
    *(uint8_t*)0x7fff001fef42 = t507;
    *(uint8_t*)0x7fff001fef41 = t508;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t516;
    *(uint8_t*)0x7fff001fef96 = t517;
    *(uint8_t*)0x7fff001fef95 = t518;
    *(uint8_t*)0x7fff001fef94 = t519;
    *(uint8_t*)0x7fff001fef93 = t520;
    *(uint8_t*)0x7fff001fef92 = t521;
    *(uint8_t*)0x7fff001fef91 = t522;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t523;
    *(uint8_t*)0x7fff001fef9e = t524;
    *(uint8_t*)0x7fff001fef9d = t525;
    *(uint8_t*)0x7fff001fef9c = t526;
    *(uint8_t*)0x7fff001fef9b = t527;
    *(uint8_t*)0x7fff001fef9a = t528;
    *(uint8_t*)0x7fff001fef99 = t529;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t530;
    *(uint8_t*)0x7fff001fefb6 = t531;
    *(uint8_t*)0x7fff001fefb5 = t532;
    *(uint8_t*)0x7fff001fefb4 = t533;
    *(uint8_t*)0x7fff001fefb3 = t534;
    *(uint8_t*)0x7fff001fefb2 = t535;
    *(uint8_t*)0x7fff001fefb1 = t536;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14040ef38: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142740982: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142740993: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aef9db: push rbp
    *(uint8_t*)0x7fff001fee37 = t509;
    *(uint8_t*)0x7fff001fee36 = t510;
    *(uint8_t*)0x7fff001fee35 = t511;
    *(uint8_t*)0x7fff001fee34 = t512;
    *(uint8_t*)0x7fff001fee33 = t513;
    *(uint8_t*)0x7fff001fee32 = t514;
    *(uint8_t*)0x7fff001fee31 = t515;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aefa0d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdb773867facb2b37;

    // 0x140aefa20: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdb773867facb2b38;

    // 0x140aefa65: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x842aa409d71a2a28;

    // 0x140aefabd: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x140aefafe: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x140aefb28: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbdda77e40f1f4520;

    // 0x140aefb55: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3138;

    // 0x140aefb89: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3227;

    // 0x140aefb9a: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3245;

    // 0x140aefbb7: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2899;

    // 0x140aefc09: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140aefc2b: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aefc35: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aefc49: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3503;

    // 0x140aefc55: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3521;

    // 0x140aefd3c: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t537;
    *(uint8_t*)0x7fff001fed36 = t538;
    *(uint8_t*)0x7fff001fed35 = t539;
    *(uint8_t*)0x7fff001fed34 = t540;
    *(uint8_t*)0x7fff001fed33 = t541;
    *(uint8_t*)0x7fff001fed32 = t542;
    *(uint8_t*)0x7fff001fed31 = t543;
    *(uint64_t*)0x7fff001fed30 = v3788;

    // 0x140aefd65: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3839;

    // 0x140aefd73: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t544;
    *(uint8_t*)0x7fff001fed5e = t545;
    *(uint8_t*)0x7fff001fed5d = t546;
    *(uint8_t*)0x7fff001fed5c = t547;
    *(uint8_t*)0x7fff001fed5b = t548;
    *(uint8_t*)0x7fff001fed5a = t549;
    *(uint8_t*)0x7fff001fed59 = t550;
    *(uint64_t*)0x7fff001fed58 = v3619;

    // 0x140aefdb3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3937;

    // 0x140aefdf7: cmp r14, rax
    *(bytes<0>*)<sym> = t551;

    // 0x140aefdfa: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x140aefe02: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4050;

    // 0x140aefe0b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t552;
    *(uint8_t*)0x7fff001fed8e = t553;
    *(uint8_t*)0x7fff001fed8d = t554;
    *(uint8_t*)0x7fff001fed8c = t555;
    *(uint8_t*)0x7fff001fed8b = t556;
    *(uint8_t*)0x7fff001fed8a = t557;
    *(uint8_t*)0x7fff001fed89 = t558;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x140aefe17: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t559;
    *(uint8_t*)0x7fff001fee0e = t560;
    *(uint8_t*)0x7fff001fee0d = t561;
    *(uint8_t*)0x7fff001fee0c = t562;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v4076;

    // 0x140aefe28: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t566;
    *(uint8_t*)0x7fff001fed66 = t567;
    *(uint8_t*)0x7fff001fed65 = t568;
    *(uint8_t*)0x7fff001fed64 = t569;
    *(uint8_t*)0x7fff001fed63 = t570;
    *(uint8_t*)0x7fff001fed62 = t571;
    *(uint8_t*)0x7fff001fed61 = t572;
    *(uint64_t*)0x7fff001fed60 = v4091;

    // 0x140aefe37: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t573;
    *(uint8_t*)0x7fff001fed4e = t574;
    *(uint8_t*)0x7fff001fed4d = t575;
    *(uint8_t*)0x7fff001fed4c = t576;
    *(uint8_t*)0x7fff001fed4b = t577;
    *(uint8_t*)0x7fff001fed4a = t578;
    *(uint8_t*)0x7fff001fed49 = t579;
    *(uint64_t*)0x7fff001fed48 = v4104;

    // 0x140aefe46: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4117;

    // 0x140aefe5d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t580;
    *(uint8_t*)0x7fff001fed3e = t581;
    *(uint8_t*)0x7fff001fed3d = t582;
    *(uint8_t*)0x7fff001fed3c = t583;
    *(uint8_t*)0x7fff001fed3b = t584;
    *(uint8_t*)0x7fff001fed3a = t585;
    *(uint8_t*)0x7fff001fed39 = t586;
    *(uint64_t*)0x7fff001fed38 = v4132;

    // 0x140aefe72: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4147;

    // 0x140aefe84: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4162;

    // 0x140aefe8e: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4175;

    // 0x140aefe9d: and ecx, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x140aefea2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t588;
    *(uint8_t*)0x7fff001fed86 = t589;
    *(uint8_t*)0x7fff001fed85 = t590;
    *(uint8_t*)0x7fff001fed84 = t591;
    *(uint8_t*)0x7fff001fed83 = t592;
    *(uint8_t*)0x7fff001fed82 = t593;
    *(uint8_t*)0x7fff001fed81 = t594;
    *(uint64_t*)0x7fff001fed80 = v4193;

    // 0x140aeff36: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4364;

    // 0x140aeff57: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4402;

    // 0x140aeff9d: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4482;

    // 0x140aeffb6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4512;

    // 0x140af0008: mov qword ptr [rcx + r10], r15
    *(uint64_t*)0x7fff001ff008 = v3665;

    // 0x140af000f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4622;

    // 0x140af001d: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v4651;

    // 0x140af00fe: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4915;

    // 0x140af0149: cmp r14, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x140af0179: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5065;

    // 0x140af02a6: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5425;

    // 0x140af02bb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5453;

    // 0x140af0306: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v5538;

    // 0x140af034b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t596;
    *(uint8_t*)0x7fff001fed96 = t597;
    *(uint8_t*)0x7fff001fed95 = t598;
    *(uint8_t*)0x7fff001fed94 = t599;
    *(uint8_t*)0x7fff001fed93 = t600;
    *(uint8_t*)0x7fff001fed92 = t601;
    *(uint8_t*)0x7fff001fed91 = t602;
    *(uint64_t*)0x7fff001fed90 = v5632;

    // 0x140af039b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5721;

    // 0x140af03e7: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t603;
    *(uint8_t*)0x7fff001fee46 = t604;
    *(uint8_t*)0x7fff001fee45 = t605;
    *(uint8_t*)0x7fff001fee44 = t606;
    *(uint8_t*)0x7fff001fee43 = t607;
    *(uint8_t*)0x7fff001fee42 = t608;
    *(uint8_t*)0x7fff001fee41 = t609;
    *(uint64_t*)0x7fff001fee40 = v5640;

    // 0x140af03ea: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t610;
    *(uint8_t*)0x7fff001fee4e = t611;
    *(uint8_t*)0x7fff001fee4d = t612;
    *(uint8_t*)0x7fff001fee4c = t613;
    *(uint8_t*)0x7fff001fee4b = t614;
    *(uint8_t*)0x7fff001fee4a = t615;
    *(uint8_t*)0x7fff001fee49 = t616;
    *(uint64_t*)0x7fff001fee48 = v5855;

    // 0x140af043a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t617;
    *(uint8_t*)0x7fff001fee0e = t618;
    *(uint8_t*)0x7fff001fee0d = t619;
    *(uint8_t*)0x7fff001fee0c = t620;
    *(uint8_t*)0x7fff001fee0b = t621;
    *(uint8_t*)0x7fff001fee0a = t622;
    *(uint8_t*)0x7fff001fee09 = t623;
    *(uint64_t*)0x7fff001fee08 = v5935;

    // 0x140af0457: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5975;

    // 0x140af04bd: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t624;
    *(uint8_t*)0x7fff001fede6 = t625;
    *(uint8_t*)0x7fff001fede5 = t626;
    *(uint8_t*)0x7fff001fede4 = t627;
    *(uint8_t*)0x7fff001fede3 = t628;
    *(uint8_t*)0x7fff001fede2 = t629;
    *(uint8_t*)0x7fff001fede1 = t630;
    *(uint64_t*)0x7fff001fede0 = v6081;

    // 0x140af04ce: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v5964;

    // 0x140af04d6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6120;

    // 0x140af04ee: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6153;

    // 0x140af0522: mov qword ptr [rdx + 0x30], r15
    *(uint64_t*)0x7fff001fee70 = v6238;

    // 0x140af0542: mov qword ptr [rdx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t631;
    *(uint8_t*)0x7fff001fee96 = t632;
    *(uint8_t*)0x7fff001fee95 = t633;
    *(uint8_t*)0x7fff001fee94 = t634;
    *(uint8_t*)0x7fff001fee93 = t635;
    *(uint8_t*)0x7fff001fee92 = t636;
    *(uint8_t*)0x7fff001fee91 = t637;
    *(uint64_t*)0x7fff001fee90 = v6271;

    // 0x140af0569: mov qword ptr [rdx + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v6306;

    // 0x140af05e3: mov qword ptr [rdx + 0xe8], rax
    *(uint64_t*)0x7fff001fef28 = v6443;

    // 0x140af062f: mov qword ptr [rdx + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6542;

    // 0x140af06aa: mov qword ptr [rdx + 0x120], r11
    *(uint64_t*)0x7fff001fef60 = v6673;

    // 0x140af070d: mov qword ptr [rdx + 0x128], r11
    *(uint64_t*)0x7fff001fef68 = v6762;

    // 0x140af0762: mov qword ptr [rdx + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v6873;

    // 0x140af07ba: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t638;
    *(uint8_t*)0x7fff001fefde = t639;
    *(uint8_t*)0x7fff001fefdd = t640;
    *(uint8_t*)0x7fff001fefdc = t641;
    *(uint8_t*)0x7fff001fefdb = t642;
    *(uint8_t*)0x7fff001fefda = t643;
    *(uint8_t*)0x7fff001fefd9 = t644;
    *(uint64_t*)0x7fff001fefd8 = v6962;

    // 0x140af07cb: mov qword ptr [rdx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6981;

    // 0x140af07f8: mov qword ptr [rdx + 0x1a8], rdi
    *(uint64_t*)0x7fff001fefe8 = v7018;

    // 0x1401b8061: push r14
    *(uint8_t*)0x7fff001feff7 = t645;
    *(uint8_t*)0x7fff001feff6 = t646;
    *(uint8_t*)0x7fff001feff5 = t647;
    *(uint8_t*)0x7fff001feff4 = t648;
    *(uint8_t*)0x7fff001feff3 = t649;
    *(uint8_t*)0x7fff001feff2 = t650;
    *(uint8_t*)0x7fff001feff1 = t651;
    *(uint64_t*)0x7fff001feff0 = v7213;

    // 0x1401b8063: push rsi
    *(uint8_t*)0x7fff001fefef = t652;
    *(uint8_t*)0x7fff001fefee = t653;
    *(uint8_t*)0x7fff001fefed = t654;
    *(uint8_t*)0x7fff001fefec = t655;
    *(uint8_t*)0x7fff001fefeb = t656;
    *(uint8_t*)0x7fff001fefea = t657;
    *(uint8_t*)0x7fff001fefe9 = t658;
    *(uint64_t*)0x7fff001fefe8 = v7221;

    // 0x1401b8064: push rdi
    *(uint8_t*)0x7fff001fefe7 = t659;
    *(uint8_t*)0x7fff001fefe6 = t660;
    *(uint8_t*)0x7fff001fefe5 = t661;
    *(uint8_t*)0x7fff001fefe4 = t662;
    *(uint8_t*)0x7fff001fefe3 = t663;
    *(uint8_t*)0x7fff001fefe2 = t664;
    *(uint8_t*)0x7fff001fefe1 = t665;
    *(uint64_t*)0x7fff001fefe0 = v7253;

    // 0x1401b8065: push rbp
    *(uint64_t*)0x7fff001fefd8 = v7243;

    // 0x1401b8066: push rbx
    *(uint8_t*)0x7fff001fefd7 = t666;
    *(uint8_t*)0x7fff001fefd6 = t667;
    *(uint8_t*)0x7fff001fefd5 = t668;
    *(uint8_t*)0x7fff001fefd4 = t669;
    *(uint8_t*)0x7fff001fefd3 = t670;
    *(uint8_t*)0x7fff001fefd2 = t671;
    *(uint8_t*)0x7fff001fefd1 = t672;
    *(uint64_t*)0x7fff001fefd0 = v7251;

    // 0x1401b80bb: cmp byte ptr [rax + rbx], 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1401b80d4: imul eax, esi, 0x1e0ff9bd
    *(bytes<0>*)<sym> = t673;

    // 0x1401b80da: xor eax, 0x85f60866
    *(bytes<0>*)<sym> = t674;

    // 0x1401b80eb: imul ecx, esi, 0x2f
    *(bytes<0>*)<sym> = t675;

    // 0x1401b80f1: shr eax, cl
    *(bytes<0>*)<sym> = t676;

    // 0x1401b80f3: imul ecx, esi, -0x38
    *(bytes<0>*)<sym> = t677;

    // 0x1401b8109: mov byte ptr [rax + rdi], cl
    *(uint8_t*)0x33b64aecc58062b9 = t678;
    *(uint8_t*)0x33b64aecc58062b9 = t678;

    // 0x1401b8113: mov byte ptr [rax + rbx], 1
    *(uint8_t*)0x5e420f68b4ec3aa2 = 0x1;

    // 0x1401b8117: test cl, cl
    *(bytes<0>*)<sym> = t678;

    // 0x1401b8163: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t679;
    *(uint8_t*)0x7fff001fee4e = t680;
    *(uint8_t*)0x7fff001fee4d = t681;
    *(uint8_t*)0x7fff001fee4c = t682;
    *(uint8_t*)0x7fff001fee4b = t683;
    *(uint8_t*)0x7fff001fee4a = t684;
    *(uint8_t*)0x7fff001fee49 = t685;
    *(uint64_t*)0x7fff001fee48 = v7486;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v7207;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v7211;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t686;
    *(uint8_t*)0x7fff001fee96 = t687;
    *(uint8_t*)0x7fff001fee95 = t688;
    *(uint8_t*)0x7fff001fee94 = t689;
    *(uint8_t*)0x7fff001fee93 = t690;
    *(uint8_t*)0x7fff001fee92 = t691;
    *(uint8_t*)0x7fff001fee91 = t692;
    *(uint64_t*)0x7fff001fee90 = v7547;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t693;
    *(uint8_t*)0x7fff001feece = t694;
    *(uint8_t*)0x7fff001feecd = t695;
    *(uint8_t*)0x7fff001feecc = t696;
    *(uint8_t*)0x7fff001feecb = t697;
    *(uint8_t*)0x7fff001feeca = t698;
    *(uint8_t*)0x7fff001feec9 = t699;
    *(uint64_t*)0x7fff001feec8 = v7544;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7533;

    // 0x14038d0a4: pushfq
    *(uint8_t*)0x7fff001fee2f = t700;
    *(uint8_t*)0x7fff001fee2e = t701;
    *(uint8_t*)0x7fff001fee2d = t702;
    *(uint8_t*)0x7fff001fee2c = t703;
    *(uint8_t*)0x7fff001fee2b = t704;
    *(uint8_t*)0x7fff001fee2a = t705;
    *(uint8_t*)0x7fff001fee29 = t706;
    *(uint64_t*)0x7fff001fee28 = t160;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = t707;
    *(uint8_t*)0x7fff001feed6 = t708;
    *(uint8_t*)0x7fff001feed5 = t709;
    *(uint8_t*)0x7fff001feed4 = t710;
    *(uint8_t*)0x7fff001feed3 = t711;
    *(uint8_t*)0x7fff001feed2 = t712;
    *(uint8_t*)0x7fff001feed1 = t706;
    *(uint64_t*)0x7fff001feed0 = v7760;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v7774;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7808;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v7821;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v7535;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v7883;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v7231;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7899;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t720;
    *(uint8_t*)0x7fff001fef3e = t721;
    *(uint8_t*)0x7fff001fef3d = t722;
    *(uint8_t*)0x7fff001fef3c = t723;
    *(uint8_t*)0x7fff001fef3b = t724;
    *(uint8_t*)0x7fff001fef3a = t725;
    *(uint8_t*)0x7fff001fef39 = t726;
    *(uint64_t*)0x7fff001fef38 = v7235;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t727;
    *(uint8_t*)0x7fff001fef46 = t728;
    *(uint8_t*)0x7fff001fef45 = t729;
    *(uint8_t*)0x7fff001fef44 = t730;
    *(uint8_t*)0x7fff001fef43 = t731;
    *(uint8_t*)0x7fff001fef42 = t732;
    *(uint8_t*)0x7fff001fef41 = t733;
    *(uint64_t*)0x7fff001fef40 = v7237;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7239;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint64_t*)0x7fff001fef60 = v7538;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7339;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t734;
    *(uint8_t*)0x7fff001fef96 = t735;
    *(uint8_t*)0x7fff001fef95 = t736;
    *(uint8_t*)0x7fff001fef94 = t737;
    *(uint8_t*)0x7fff001fef93 = t738;
    *(uint8_t*)0x7fff001fef92 = t739;
    *(uint8_t*)0x7fff001fef91 = t740;
    *(uint64_t*)0x7fff001fef90 = v7896;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t741;
    *(uint8_t*)0x7fff001fef9e = t742;
    *(uint8_t*)0x7fff001fef9d = t743;
    *(uint8_t*)0x7fff001fef9c = t744;
    *(uint8_t*)0x7fff001fef9b = t745;
    *(uint8_t*)0x7fff001fef9a = t746;
    *(uint8_t*)0x7fff001fef99 = t747;
    *(uint64_t*)0x7fff001fef98 = v7541;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v7447;

    // 0x14043b951: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8170;

    // 0x14145191a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8203;

    // 0x14145192b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8224;

    // 0x140b607d4: push rbp
    *(uint64_t*)0x7fff001fee30 = v7538;

    // 0x140b607ef: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v8287;

    // 0x140b607fb: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8300;

    // 0x140b6080b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6cc9d656eac23ee1;

    // 0x140b6081e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6cc9d656eac23ee2;

    // 0x140b6083a: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b60858: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b60883: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b60917: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v8349;

    // 0x140b6094b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xec62c0666874fd97;

    // 0x140b60962: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v8590;

    // 0x140b6098b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8628;

    // 0x140b6099c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9812e7560e86a270;

    // 0x140b609dc: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xba6b583df56e8aca;

    // 0x140b609ef: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8902;

    // 0x140b609fd: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8928;

    // 0x140b60a27: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t748;
    *(uint8_t*)0x7fff001fed26 = t749;
    *(uint8_t*)0x7fff001fed25 = t750;
    *(uint8_t*)0x7fff001fed24 = t751;
    *(uint8_t*)0x7fff001fed23 = t752;
    *(uint8_t*)0x7fff001fed22 = t753;
    *(uint8_t*)0x7fff001fed21 = t754;
    *(uint64_t*)0x7fff001fed20 = v8976;

    // 0x140b60a3a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf72e3c6f82aec29f;

    // 0x140b60a40: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9008;

    // 0x140b60a50: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf72e3c6f82aec2a0;

    // 0x140b60a57: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9038;

    // 0x140b60a9a: mov r10d, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x140b60a9d: shr r10d, 0x15
    *(bytes<0>*)<sym> = t756;

    // 0x140b60ac7: mov r12d, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x140b60aca: and r12d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x140b60acd: add r15d, r8d
    *(bytes<0>*)<sym> = t755;

    // 0x140b60ad0: and r15d, eax
    *(bytes<0>*)<sym> = t758;

    // 0x140b60ad3: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b60adf: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b60ae6: shl edi, 0x15
    *(bytes<0>*)<sym> = t759;

    // 0x140b60ae9: or edi, r15d
    *(bytes<0>*)<sym> = t760;

    // 0x140b60aef: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v8845;

    // 0x140b60afa: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9261;

    // 0x140b60b02: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t679;
    *(uint8_t*)0x7fff001fee16 = t680;
    *(uint8_t*)0x7fff001fee15 = t681;
    *(uint8_t*)0x7fff001fee14 = t682;
    *(uint8_t*)0x7fff001fee13 = t683;
    *(uint8_t*)0x7fff001fee12 = t684;
    *(uint8_t*)0x7fff001fee11 = t685;
    *(uint64_t*)0x7fff001fee10 = v9274;

    // 0x140b60b0a: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v9287;

    // 0x140b60b18: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t761;
    *(uint8_t*)0x7fff001fedbe = t762;
    *(uint8_t*)0x7fff001fedbd = t763;
    *(uint8_t*)0x7fff001fedbc = t764;
    *(uint8_t*)0x7fff001fedbb = t765;
    *(uint8_t*)0x7fff001fedba = t766;
    *(uint8_t*)0x7fff001fedb9 = t767;
    *(uint64_t*)0x7fff001fedb8 = v9300;

    // 0x140b60b2a: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v9315;

    // 0x140b60b38: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v9328;

    // 0x140b60b46: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9341;

    // 0x140b60b54: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t768;
    *(uint8_t*)0x7fff001fed7e = t769;
    *(uint8_t*)0x7fff001fed7d = t770;
    *(uint8_t*)0x7fff001fed7c = t771;
    *(uint8_t*)0x7fff001fed7b = t772;
    *(uint8_t*)0x7fff001fed7a = t773;
    *(uint8_t*)0x7fff001fed79 = t774;
    *(uint64_t*)0x7fff001fed78 = v9354;

    // 0x140b60b62: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v9367;

    // 0x140b60b9e: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b60ba6: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x3dc3;

    // 0x140b60bb4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t775;
    *(uint8_t*)0x7fff001fed5e = t776;
    *(uint8_t*)0x7fff001fed5d = t777;
    *(uint8_t*)0x7fff001fed5c = t778;
    *(uint8_t*)0x7fff001fed5b = t779;
    *(uint8_t*)0x7fff001fed5a = t780;
    *(uint8_t*)0x7fff001fed59 = t781;
    *(uint64_t*)0x7fff001fed58 = v9248;

    // 0x140b60bbb: sub ebx, edx
    *(bytes<0>*)<sym> = t782;

    // 0x140b60bbd: add ebx, r9d
    *(bytes<0>*)<sym> = t783;

    // 0x140b60bd3: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x7 = t779;
    *(uint8_t*)0x6 = t780;
    *(uint8_t*)0x5 = t781;
    *(uint8_t*)0x4 = t784;
    *(uint32_t*)0x4 = v9240;

    // 0x140b60c36: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v9313;

    // 0x140b60cca: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9816;

    // 0x140b60ce1: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v9674;

    // 0x140b60d1a: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v9916;

    // 0x140b60d69: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3a1f955ad3d0356f;

    // 0x140b60d70: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v10027;

    // 0x140b60dbe: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v10131;

    // 0x140b60e0e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v10210;

    // 0x140b60eec: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v10467;

    // 0x140b60f44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa989cacbf3f948e1;

    // 0x140b60f74: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10628;

    // 0x140b60f85: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x5d;
    *(uint8_t*)0x7fff001fed4e = 0x63;
    *(uint8_t*)0x7fff001fed4d = 0x5;
    *(uint8_t*)0x7fff001fed4c = 0xc5;
    *(uint8_t*)0x7fff001fed4b = 0xcd;
    *(uint8_t*)0x7fff001fed4a = 0x3a;
    *(uint8_t*)0x7fff001fed49 = 0x9e;
    *(uint64_t*)0x7fff001fed48 = v10657;

    // 0x140b60fac: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10704;

    // 0x140b6106d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v10932;

    // 0x140b610b9: cmp r15, rcx
    *(bytes<0>*)<sym> = t785;

    // 0x140b61136: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v11189;

    // 0x140b61166: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v11246;

    // 0x140b61199: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v11323;

    // 0x140b611f6: and r10d, 0xd0363e3
    *(bytes<0>*)<sym> = t786;

    // 0x140b611fd: cmp r8, rsi
    *(bytes<0>*)<sym> = t787;

    // 0x140b61200: adc edi, 0
    *(bytes<0>*)<sym> = t788;

    // 0x140b61206: cmp r8, rdx
    *(bytes<0>*)<sym> = t789;

    // 0x140b61209: sbb edi, r10d
    *(bytes<0>*)<sym> = t790;

    // 0x140b6120c: add edi, 0x681b1f1
    *(bytes<0>*)<sym> = t791;

    // 0x140b61241: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t792;
    *(uint8_t*)0x7fff001fedde = t793;
    *(uint8_t*)0x7fff001feddd = t794;
    *(uint8_t*)0x7fff001feddc = t795;
    *(uint8_t*)0x7fff001feddb = t796;
    *(uint8_t*)0x7fff001fedda = t797;
    *(uint8_t*)0x7fff001fedd9 = t798;
    *(uint64_t*)0x7fff001fedd8 = v11547;

    // 0x140b6129d: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v11087;

    // 0x140b612cd: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11737;

    // 0x140b6130f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v11797;

    // 0x140b613ca: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t799;
    *(uint8_t*)0x7fff001fedfe = t800;
    *(uint8_t*)0x7fff001fedfd = t801;
    *(uint8_t*)0x7fff001fedfc = t802;
    *(uint8_t*)0x7fff001fedfb = t779;
    *(uint8_t*)0x7fff001fedfa = t780;
    *(uint8_t*)0x7fff001fedf9 = t781;
    *(uint64_t*)0x7fff001fedf8 = v12051;

    // 0x140b6144c: mov r13d, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x140b6144f: and r13d, ecx
    *(bytes<0>*)<sym> = t804;

    // 0x140b61452: mov eax, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x140b61455: and eax, 0x1d41136c
    *(bytes<0>*)<sym> = t805;

    // 0x140b6145a: add eax, eax
    *(bytes<0>*)<sym> = t806;

    // 0x140b6145c: lea edx, [r12 + 0x3d41136c]
    *(bytes<0>*)<sym> = t807;

    // 0x140b61464: and edx, ecx
    *(bytes<0>*)<sym> = t808;

    // 0x140b61466: neg eax
    *(bytes<0>*)<sym> = t809;

    // 0x140b61468: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t810;

    // 0x140b6146c: add r8d, 0x3d41136c
    *(bytes<0>*)<sym> = t811;

    // 0x140b61473: and r8d, ecx
    *(bytes<0>*)<sym> = t812;

    // 0x140b6147d: mov ebx, r15d
    *(bytes<0>*)<sym> = t813;

    // 0x140b61480: and ebx, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x140b61489: and ecx, 0xa2cf00b
    *(bytes<0>*)<sym> = t815;

    // 0x140b61491: cmp r8d, edx
    *(bytes<0>*)<sym> = t816;

    // 0x140b614af: mov qword ptr [r12 + r14], r9
    *(uint64_t*)0x7fff001ff008 = v12295;

    // 0x140b614b3: cmp edx, r13d
    *(bytes<0>*)<sym> = t817;

    // 0x140b614b6: adc r15d, 0x25167805
    *(bytes<0>*)<sym> = t818;

    // 0x140b614c0: sub edx, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x140b614c2: sub edx, eax
    *(bytes<0>*)<sym> = t820;

    // 0x140b614d3: and r12d, edx
    *(bytes<0>*)<sym> = t821;

    // 0x140b614d6: and r15d, edx
    *(bytes<0>*)<sym> = t822;

    // 0x140b614ee: cmp r12d, r15d
    *(bytes<0>*)<sym> = t823;

    // 0x140b614f4: add ecx, eax
    *(bytes<0>*)<sym> = t824;

    // 0x140b61500: cmp r15d, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x140b6150e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12459;

    // 0x140b61512: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t826;
    *(uint8_t*)0x7fff001fee4e = t827;
    *(uint8_t*)0x7fff001fee4d = t828;
    *(uint8_t*)0x7fff001fee4c = t829;
    *(uint8_t*)0x7fff001fee4b = t830;
    *(uint8_t*)0x7fff001fee4a = t831;
    *(uint8_t*)0x7fff001fee49 = t832;
    *(uint64_t*)0x7fff001fee48 = v11717;

    // 0x140b6151b: mov qword ptr [r12 + 0x30], rcx
    *(uint64_t*)0x7fff001fee70 = v12483;

    // 0x140b61527: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t833;
    *(uint8_t*)0x7fff001fee96 = t834;
    *(uint8_t*)0x7fff001fee95 = t835;
    *(uint8_t*)0x7fff001fee94 = t836;
    *(uint8_t*)0x7fff001fee93 = t837;
    *(uint8_t*)0x7fff001fee92 = t838;
    *(uint8_t*)0x7fff001fee91 = t839;
    *(uint64_t*)0x7fff001fee90 = v12496;

    // 0x140b61530: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t840;
    *(uint8_t*)0x7fff001feece = t841;
    *(uint8_t*)0x7fff001feecd = t842;
    *(uint8_t*)0x7fff001feecc = t843;
    *(uint8_t*)0x7fff001feecb = t844;
    *(uint8_t*)0x7fff001feeca = t845;
    *(uint8_t*)0x7fff001feec9 = t846;
    *(uint64_t*)0x7fff001feec8 = v12509;

    // 0x140b6153c: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v12522;

    // 0x140b61548: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t847;
    *(uint8_t*)0x7fff001fef36 = t848;
    *(uint8_t*)0x7fff001fef35 = t849;
    *(uint8_t*)0x7fff001fef34 = t850;
    *(uint8_t*)0x7fff001fef33 = t779;
    *(uint8_t*)0x7fff001fef32 = t780;
    *(uint8_t*)0x7fff001fef31 = t781;
    *(uint64_t*)0x7fff001fef30 = v12535;

    // 0x140b61550: mov qword ptr [r12 + 0x108], r11
    *(uint64_t*)0x7fff001fef48 = v12082;

    // 0x140b61558: mov qword ptr [r12 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v12136;

    // 0x140b61564: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t851;
    *(uint8_t*)0x7fff001fef96 = t852;
    *(uint8_t*)0x7fff001fef95 = t853;
    *(uint8_t*)0x7fff001fef94 = t854;
    *(uint8_t*)0x7fff001fef93 = t855;
    *(uint8_t*)0x7fff001fef92 = t856;
    *(uint8_t*)0x7fff001fef91 = t857;
    *(uint64_t*)0x7fff001fef90 = v12154;

    // 0x140b61580: movzx eax, r9b
    *(bytes<0>*)<sym> = t858;
    *(bytes<0>*)<sym> = t859;

    // 0x140b61678: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t860;
    *(uint8_t*)0x7fff001fefb6 = t861;
    *(uint8_t*)0x7fff001fefb5 = t862;
    *(uint8_t*)0x7fff001fefb4 = t863;
    *(uint8_t*)0x7fff001fefb3 = t864;
    *(uint8_t*)0x7fff001fefb2 = t865;
    *(uint8_t*)0x7fff001fefb1 = t866;
    *(uint64_t*)0x7fff001fefb0 = v12877;

    // 0x140b616c5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12976;

    // 0x140b616ef: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13013;

    // 0x140b6170b: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13042;

    // 0x1403d4b00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4b04;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t867;
    *(uint8_t*)0x7fff001fee3e = t868;
    *(uint8_t*)0x7fff001fee3d = t869;
    *(uint8_t*)0x7fff001fee3c = t870;
    *(uint8_t*)0x7fff001fee3b = t871;
    *(uint8_t*)0x7fff001fee3a = t872;
    *(uint8_t*)0x7fff001fee39 = t873;
    *(uint64_t*)0x7fff001fee38 = v13223;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint64_t*)0x7fff001fee60 = v13229;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v13233;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t874;
    *(uint8_t*)0x7fff001fee86 = t875;
    *(uint8_t*)0x7fff001fee85 = t876;
    *(uint8_t*)0x7fff001fee84 = t877;
    *(uint8_t*)0x7fff001fee83 = t878;
    *(uint8_t*)0x7fff001fee82 = t879;
    *(uint8_t*)0x7fff001fee81 = t880;
    *(uint64_t*)0x7fff001fee80 = v13235;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t881;
    *(uint8_t*)0x7fff001feebe = t882;
    *(uint8_t*)0x7fff001feebd = t883;
    *(uint8_t*)0x7fff001feebc = t884;
    *(uint8_t*)0x7fff001feebb = t885;
    *(uint8_t*)0x7fff001feeba = t886;
    *(uint8_t*)0x7fff001feeb9 = t887;
    *(uint64_t*)0x7fff001feeb8 = v13243;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t888;
    *(uint8_t*)0x7fff001fee2e = t889;
    *(uint8_t*)0x7fff001fee2d = t890;
    *(uint8_t*)0x7fff001fee2c = t891;
    *(uint8_t*)0x7fff001fee2b = t779;
    *(uint8_t*)0x7fff001fee2a = t780;
    *(uint8_t*)0x7fff001fee29 = t781;
    *(uint64_t*)0x7fff001fee28 = v13255;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v13509;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t892;
    *(uint8_t*)0x7fff001fee2e = t893;
    *(uint8_t*)0x7fff001fee2d = t894;
    *(uint8_t*)0x7fff001fee2c = t895;
    *(uint8_t*)0x7fff001fee2b = t779;
    *(uint8_t*)0x7fff001fee2a = t780;
    *(uint8_t*)0x7fff001fee29 = t781;
    *(uint64_t*)0x7fff001fee28 = v13523;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v13557;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t896;
    *(uint8_t*)0x7fff001fee26 = t897;
    *(uint8_t*)0x7fff001fee25 = t898;
    *(uint8_t*)0x7fff001fee24 = t899;
    *(uint8_t*)0x7fff001fee23 = t779;
    *(uint8_t*)0x7fff001fee22 = t780;
    *(uint8_t*)0x7fff001fee21 = t781;
    *(uint64_t*)0x7fff001fee20 = v13570;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t900;
    *(uint8_t*)0x7fff001fee1e = t901;
    *(uint8_t*)0x7fff001fee1d = t902;
    *(uint8_t*)0x7fff001fee1c = t903;
    *(uint8_t*)0x7fff001fee1b = t904;
    *(uint8_t*)0x7fff001fee1a = t905;
    *(uint8_t*)0x7fff001fee19 = t906;
    *(uint64_t*)0x7fff001fee18 = v13273;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v13632;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint64_t*)0x7fff001fef18 = v13253;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t907;
    *(uint8_t*)0x7fff001fef26 = t908;
    *(uint8_t*)0x7fff001fef25 = t909;
    *(uint8_t*)0x7fff001fef24 = t910;
    *(uint8_t*)0x7fff001fef23 = t779;
    *(uint8_t*)0x7fff001fef22 = t780;
    *(uint8_t*)0x7fff001fef21 = t781;
    *(uint64_t*)0x7fff001fef20 = v13648;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t911;
    *(uint8_t*)0x7fff001fef2e = t912;
    *(uint8_t*)0x7fff001fef2d = t913;
    *(uint8_t*)0x7fff001fef2c = t914;
    *(uint8_t*)0x7fff001fef2b = t915;
    *(uint8_t*)0x7fff001fef2a = t916;
    *(uint8_t*)0x7fff001fef29 = t917;
    *(uint64_t*)0x7fff001fef28 = v13257;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t918;
    *(uint8_t*)0x7fff001fef36 = t919;
    *(uint8_t*)0x7fff001fef35 = t920;
    *(uint8_t*)0x7fff001fef34 = t921;
    *(uint8_t*)0x7fff001fef33 = t922;
    *(uint8_t*)0x7fff001fef32 = t923;
    *(uint8_t*)0x7fff001fef31 = t924;
    *(uint64_t*)0x7fff001fef30 = v13259;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v13261;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint64_t*)0x7fff001fef50 = v13265;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v13267;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t925;
    *(uint8_t*)0x7fff001fef86 = t926;
    *(uint8_t*)0x7fff001fef85 = t927;
    *(uint8_t*)0x7fff001fef84 = t928;
    *(uint8_t*)0x7fff001fef83 = t929;
    *(uint8_t*)0x7fff001fef82 = t930;
    *(uint8_t*)0x7fff001fef81 = t931;
    *(uint64_t*)0x7fff001fef80 = v13645;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t932;
    *(uint8_t*)0x7fff001fef8e = t933;
    *(uint8_t*)0x7fff001fef8d = t934;
    *(uint8_t*)0x7fff001fef8c = t935;
    *(uint8_t*)0x7fff001fef8b = t936;
    *(uint8_t*)0x7fff001fef8a = t937;
    *(uint8_t*)0x7fff001fef89 = t938;
    *(uint64_t*)0x7fff001fef88 = v13275;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t939;
    *(uint8_t*)0x7fff001fefa6 = t940;
    *(uint8_t*)0x7fff001fefa5 = t941;
    *(uint8_t*)0x7fff001fefa4 = t942;
    *(uint8_t*)0x7fff001fefa3 = t943;
    *(uint8_t*)0x7fff001fefa2 = t944;
    *(uint8_t*)0x7fff001fefa1 = t945;
    *(uint64_t*)0x7fff001fefa0 = v13279;

    // 0x1401ffbef: mov qword ptr [r12 + 0x190], 0xffffffffffffff78
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff78;

    // 0x1401ffc02: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v13948;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13970;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t946;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v13336;
    *(uint8_t*)0x7fff001fedbe = v13337;
    *(uint8_t*)0x7fff001fedbd = v13338;
    *(uint8_t*)0x7fff001fedbc = v13339;
    *(uint8_t*)0x7fff001fedbb = v13340;
    *(uint8_t*)0x7fff001fedba = v13341;
    *(uint8_t*)0x7fff001fedb9 = v13342;
    *(uint8_t*)0x7fff001fedb7 = v13317;
    *(uint8_t*)0x7fff001fedb6 = v13318;
    *(uint8_t*)0x7fff001fedb5 = v13319;
    *(uint8_t*)0x7fff001fedb4 = v13320;
    *(uint8_t*)0x7fff001fedb3 = v13321;
    *(uint8_t*)0x7fff001fedb2 = v13322;
    *(uint8_t*)0x7fff001fedb1 = v13323;
    *(uint128_t*)0x7fff001fedb0 = v14003;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t947;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v13407;
    *(uint8_t*)0x7fff001fedfe = v13408;
    *(uint8_t*)0x7fff001fedfd = v13409;
    *(uint8_t*)0x7fff001fedfc = v13410;
    *(uint8_t*)0x7fff001fedfb = v13411;
    *(uint8_t*)0x7fff001fedfa = v13412;
    *(uint8_t*)0x7fff001fedf9 = v13413;
    *(uint8_t*)0x7fff001fedf7 = v13396;
    *(uint8_t*)0x7fff001fedf6 = v13397;
    *(uint8_t*)0x7fff001fedf5 = v13398;
    *(uint8_t*)0x7fff001fedf4 = v13399;
    *(uint8_t*)0x7fff001fedf3 = v13400;
    *(uint8_t*)0x7fff001fedf2 = v13401;
    *(uint8_t*)0x7fff001fedf1 = v13402;
    *(uint128_t*)0x7fff001fedf0 = v14156;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t948;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v13513;
    *(uint8_t*)0x7fff001fee3e = v13514;
    *(uint8_t*)0x7fff001fee3d = v13515;
    *(uint8_t*)0x7fff001fee3c = v13516;
    *(uint8_t*)0x7fff001fee3b = v13517;
    *(uint8_t*)0x7fff001fee3a = v13518;
    *(uint8_t*)0x7fff001fee39 = v13519;
    *(uint8_t*)0x7fff001fee37 = v13475;
    *(uint8_t*)0x7fff001fee36 = v13476;
    *(uint8_t*)0x7fff001fee35 = v13477;
    *(uint8_t*)0x7fff001fee34 = v13478;
    *(uint8_t*)0x7fff001fee33 = v13479;
    *(uint8_t*)0x7fff001fee32 = v13480;
    *(uint8_t*)0x7fff001fee31 = v13481;
    *(uint128_t*)0x7fff001fee30 = v14309;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t949;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v13703;
    *(uint8_t*)0x7fff001fee9e = v13704;
    *(uint8_t*)0x7fff001fee9d = v13705;
    *(uint8_t*)0x7fff001fee9c = v13706;
    *(uint8_t*)0x7fff001fee9b = v13707;
    *(uint8_t*)0x7fff001fee9a = v13708;
    *(uint8_t*)0x7fff001fee99 = v13709;
    *(uint8_t*)0x7fff001fee97 = v13692;
    *(uint8_t*)0x7fff001fee96 = v13693;
    *(uint8_t*)0x7fff001fee95 = v13694;
    *(uint8_t*)0x7fff001fee94 = v13695;
    *(uint8_t*)0x7fff001fee93 = v13696;
    *(uint8_t*)0x7fff001fee92 = v13697;
    *(uint8_t*)0x7fff001fee91 = v13698;
    *(uint128_t*)0x7fff001fee90 = v14538;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t950;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v13725;
    *(uint8_t*)0x7fff001feeae = v13726;
    *(uint8_t*)0x7fff001feead = v13727;
    *(uint8_t*)0x7fff001feeac = v13728;
    *(uint8_t*)0x7fff001feeab = v13729;
    *(uint8_t*)0x7fff001feeaa = v13730;
    *(uint8_t*)0x7fff001feea9 = v13731;
    *(uint8_t*)0x7fff001feea7 = v13714;
    *(uint8_t*)0x7fff001feea6 = v13715;
    *(uint8_t*)0x7fff001feea5 = v13716;
    *(uint8_t*)0x7fff001feea4 = v13717;
    *(uint8_t*)0x7fff001feea3 = v13718;
    *(uint8_t*)0x7fff001feea2 = v13719;
    *(uint8_t*)0x7fff001feea1 = v13720;
    *(uint128_t*)0x7fff001feea0 = v14577;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t951;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v13826;
    *(uint8_t*)0x7fff001feefe = v13827;
    *(uint8_t*)0x7fff001feefd = v13828;
    *(uint8_t*)0x7fff001feefc = v13829;
    *(uint8_t*)0x7fff001feefb = v13830;
    *(uint8_t*)0x7fff001feefa = v13831;
    *(uint8_t*)0x7fff001feef9 = v13832;
    *(uint8_t*)0x7fff001feef7 = v13807;
    *(uint8_t*)0x7fff001feef6 = v13808;
    *(uint8_t*)0x7fff001feef5 = v13809;
    *(uint8_t*)0x7fff001feef4 = v13810;
    *(uint8_t*)0x7fff001feef3 = v13811;
    *(uint8_t*)0x7fff001feef2 = v13812;
    *(uint8_t*)0x7fff001feef1 = v13813;
    *(uint128_t*)0x7fff001feef0 = v14768;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t952;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v13856;
    *(uint8_t*)0x7fff001fef0e = v13857;
    *(uint8_t*)0x7fff001fef0d = v13858;
    *(uint8_t*)0x7fff001fef0c = v13859;
    *(uint8_t*)0x7fff001fef0b = v13860;
    *(uint8_t*)0x7fff001fef0a = v13861;
    *(uint8_t*)0x7fff001fef09 = v13862;
    *(uint8_t*)0x7fff001fef07 = v13837;
    *(uint8_t*)0x7fff001fef06 = v13838;
    *(uint8_t*)0x7fff001fef05 = v13839;
    *(uint8_t*)0x7fff001fef04 = v13840;
    *(uint8_t*)0x7fff001fef03 = v13841;
    *(uint8_t*)0x7fff001fef02 = v13842;
    *(uint8_t*)0x7fff001fef01 = v13843;
    *(uint128_t*)0x7fff001fef00 = v14807;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t953;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v13867;
    *(uint8_t*)0x7fff001fef1e = v13868;
    *(uint8_t*)0x7fff001fef1d = v13869;
    *(uint8_t*)0x7fff001fef1c = v13870;
    *(uint8_t*)0x7fff001fef1b = v13871;
    *(uint8_t*)0x7fff001fef1a = v13872;
    *(uint8_t*)0x7fff001fef19 = v13873;
    *(uint8_t*)0x7fff001fef17 = v13848;
    *(uint8_t*)0x7fff001fef16 = v13849;
    *(uint8_t*)0x7fff001fef15 = v13850;
    *(uint8_t*)0x7fff001fef14 = v13851;
    *(uint8_t*)0x7fff001fef13 = v13852;
    *(uint8_t*)0x7fff001fef12 = v13853;
    *(uint8_t*)0x7fff001fef11 = v13854;
    *(uint128_t*)0x7fff001fef10 = v14846;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbc31a: push rbp
    *(uint64_t*)0x7fff001feda0 = v13265;

    // 0x141dbc31e: push rax
    *(uint64_t*)0x7fff001fed98 = v13970;

    // 0x141dbc369: mov qword ptr [rdx - 8], r8
    *(uint8_t*)0x7fff001feff7 = t954;
    *(uint8_t*)0x7fff001feff6 = t955;
    *(uint8_t*)0x7fff001feff5 = t956;
    *(uint8_t*)0x7fff001feff4 = t957;
    *(uint8_t*)0x7fff001feff3 = t958;
    *(uint8_t*)0x7fff001feff2 = t959;
    *(uint8_t*)0x7fff001feff1 = t960;
    *(uint64_t*)0x7fff001feff0 = v15018;

    // 0x141dbc36d: mov qword ptr [rdx - 0x10], r10
    *(uint8_t*)0x7fff001fefef = t961;
    *(uint8_t*)0x7fff001fefee = t962;
    *(uint8_t*)0x7fff001fefed = t963;
    *(uint8_t*)0x7fff001fefec = t964;
    *(uint8_t*)0x7fff001fefeb = t965;
    *(uint8_t*)0x7fff001fefea = t966;
    *(uint8_t*)0x7fff001fefe9 = t967;
    *(uint64_t*)0x7fff001fefe8 = v15008;

    // 0x141dbc371: mov qword ptr [rdx - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t968;
    *(uint8_t*)0x7fff001fefe6 = t969;
    *(uint8_t*)0x7fff001fefe5 = t970;
    *(uint8_t*)0x7fff001fefe4 = t971;
    *(uint8_t*)0x7fff001fefe3 = t972;
    *(uint8_t*)0x7fff001fefe2 = t973;
    *(uint8_t*)0x7fff001fefe1 = t974;
    *(uint64_t*)0x7fff001fefe0 = v15010;

    // 0x141dbc375: mov qword ptr [rdx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = t975;
    *(uint8_t*)0x7fff001fefde = t976;
    *(uint8_t*)0x7fff001fefdd = t977;
    *(uint8_t*)0x7fff001fefdc = t978;
    *(uint8_t*)0x7fff001fefdb = t979;
    *(uint8_t*)0x7fff001fefda = t980;
    *(uint8_t*)0x7fff001fefd9 = t981;
    *(uint64_t*)0x7fff001fefd8 = v15022;

    // 0x141dbc379: mov qword ptr [rdx - 0x28], r9
    *(uint8_t*)0x7fff001fefd7 = t982;
    *(uint8_t*)0x7fff001fefd6 = t983;
    *(uint8_t*)0x7fff001fefd5 = t984;
    *(uint8_t*)0x7fff001fefd4 = t985;
    *(uint8_t*)0x7fff001fefd3 = t986;
    *(uint8_t*)0x7fff001fefd2 = t987;
    *(uint8_t*)0x7fff001fefd1 = t988;
    *(uint64_t*)0x7fff001fefd0 = v15020;

    // 0x141dbc37d: movups xmmword ptr [rdx - 0x38], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x141dbc38d: mov qword ptr [rax + 0x373f55], r11
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v15100;

    // 0x141dbc3a0: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dbc3b6: cmp word ptr [r15], 0
    *(bytes<0>*)<sym> = 0xff78;

    // 0x141dbc3c6: test r15b, r15b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141dbc3d1: cmp word ptr [rbx], 0
    *(bytes<0>*)<sym> = 0xff78;

    // 0x141dbc406: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141dbc414: mov qword ptr [r14], r13
    *(uint64_t*)0x7fff001fed98 = v15213;

    // 0x141dbc417: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fedb7 = t989;
    *(uint8_t*)0x7fff001fedb6 = t990;
    *(uint8_t*)0x7fff001fedb5 = t991;
    *(uint8_t*)0x7fff001fedb4 = t992;
    *(uint8_t*)0x7fff001fedb3 = t993;
    *(uint8_t*)0x7fff001fedb2 = t994;
    *(uint8_t*)0x7fff001fedb1 = t995;
    *(uint64_t*)0x7fff001fedb0 = v15236;

    // 0x141dbc41b: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fedff = t996;
    *(uint8_t*)0x7fff001fedfe = t997;
    *(uint8_t*)0x7fff001fedfd = t998;
    *(uint8_t*)0x7fff001fedfc = t999;
    *(uint8_t*)0x7fff001fedfb = t1000;
    *(uint8_t*)0x7fff001fedfa = t1001;
    *(uint8_t*)0x7fff001fedf9 = t1002;
    *(uint64_t*)0x7fff001fedf8 = v15175;

    // 0x141dbc420: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001fee37 = t1003;
    *(uint8_t*)0x7fff001fee36 = t1004;
    *(uint8_t*)0x7fff001fee35 = t1005;
    *(uint8_t*)0x7fff001fee34 = t1006;
    *(uint8_t*)0x7fff001fee33 = t1007;
    *(uint8_t*)0x7fff001fee32 = t1008;
    *(uint8_t*)0x7fff001fee31 = t1009;
    *(uint64_t*)0x7fff001fee30 = v15024;

    // 0x141dbc428: mov qword ptr [r12 + 0xa0], rdx
    *(uint64_t*)0x7fff001fee50 = v15205;

    // 0x141dbc430: mov qword ptr [r12 + 0xe8], r11
    *(uint64_t*)0x7fff001fee98 = v15100;

    // 0x141dbc438: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001feef8 = v15194;

    // 0x141dbc440: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef07 = t1010;
    *(uint8_t*)0x7fff001fef06 = t1011;
    *(uint8_t*)0x7fff001fef05 = t1012;
    *(uint8_t*)0x7fff001fef04 = t1013;
    *(uint8_t*)0x7fff001fef03 = t1014;
    *(uint8_t*)0x7fff001fef02 = t1015;
    *(uint8_t*)0x7fff001fef01 = t1016;
    *(uint64_t*)0x7fff001fef00 = v15006;

    // 0x141dbc448: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fef1f = t1017;
    *(uint8_t*)0x7fff001fef1e = t1018;
    *(uint8_t*)0x7fff001fef1d = t1019;
    *(uint8_t*)0x7fff001fef1c = t1020;
    *(uint8_t*)0x7fff001fef1b = t1021;
    *(uint8_t*)0x7fff001fef1a = t1022;
    *(uint8_t*)0x7fff001fef19 = t1023;
    *(uint64_t*)0x7fff001fef18 = v15145;

    // 0x142a19aad: push rbp
    *(uint64_t*)0x7fff001feda0 = v15347;

    // 0x142a19ab1: push rax
    *(uint64_t*)0x7fff001fed98 = v15337;

    // 0x142a19aea: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a19b04: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x3b78;

    // 0x142a19b14: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a19b21: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x3b78;

    // 0x142a19b40: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142a19b46: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15477;

    // 0x142a19b4d: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1024;
    *(uint8_t*)0x7fff001fedb6 = t1025;
    *(uint8_t*)0x7fff001fedb5 = t1026;
    *(uint8_t*)0x7fff001fedb4 = t1027;
    *(uint8_t*)0x7fff001fedb3 = t1028;
    *(uint8_t*)0x7fff001fedb2 = t1029;
    *(uint8_t*)0x7fff001fedb1 = t1030;
    *(uint64_t*)0x7fff001fedb0 = v15509;

    // 0x142a19b51: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1031;
    *(uint8_t*)0x7fff001fedfe = t1032;
    *(uint8_t*)0x7fff001fedfd = t1033;
    *(uint8_t*)0x7fff001fedfc = t1034;
    *(uint8_t*)0x7fff001fedfb = t1035;
    *(uint8_t*)0x7fff001fedfa = t1036;
    *(uint8_t*)0x7fff001fedf9 = t1037;
    *(uint64_t*)0x7fff001fedf8 = v15458;

    // 0x142a19b56: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1038;
    *(uint8_t*)0x7fff001fef1e = t1039;
    *(uint8_t*)0x7fff001fef1d = t1040;
    *(uint8_t*)0x7fff001fef1c = t1041;
    *(uint8_t*)0x7fff001fef1b = t1042;
    *(uint8_t*)0x7fff001fef1a = t1043;
    *(uint8_t*)0x7fff001fef19 = t1044;
    *(uint64_t*)0x7fff001fef18 = v15422;

    // 0x1401dd1bd: push rbp
    *(uint64_t*)0x7fff001feda0 = v15554;

    // 0x1401dd1c1: push rax
    *(uint64_t*)0x7fff001fed98 = v15544;

    // 0x1401dd1fa: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401dd214: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xb8f6;

    // 0x1401dd224: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401dd231: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xb8f6;

    // 0x1401dd250: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401dd256: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15684;

    // 0x1401dd25d: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1045;
    *(uint8_t*)0x7fff001fedb6 = t1046;
    *(uint8_t*)0x7fff001fedb5 = t1047;
    *(uint8_t*)0x7fff001fedb4 = t1048;
    *(uint8_t*)0x7fff001fedb3 = t1049;
    *(uint8_t*)0x7fff001fedb2 = t1050;
    *(uint8_t*)0x7fff001fedb1 = t1051;
    *(uint64_t*)0x7fff001fedb0 = v15716;

    // 0x1401dd261: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1052;
    *(uint8_t*)0x7fff001fedfe = t1053;
    *(uint8_t*)0x7fff001fedfd = t1054;
    *(uint8_t*)0x7fff001fedfc = t1055;
    *(uint8_t*)0x7fff001fedfb = t1056;
    *(uint8_t*)0x7fff001fedfa = t1057;
    *(uint8_t*)0x7fff001fedf9 = t1058;
    *(uint64_t*)0x7fff001fedf8 = v15665;

    // 0x1401dd266: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1059;
    *(uint8_t*)0x7fff001fef1e = t1060;
    *(uint8_t*)0x7fff001fef1d = t1061;
    *(uint8_t*)0x7fff001fef1c = t1062;
    *(uint8_t*)0x7fff001fef1b = t1063;
    *(uint8_t*)0x7fff001fef1a = t1064;
    *(uint8_t*)0x7fff001fef19 = t1065;
    *(uint64_t*)0x7fff001fef18 = v15629;

    // 0x1417f5b59: push rbp
    *(uint64_t*)0x7fff001feda0 = v15761;

    // 0x1417f5b5d: push rax
    *(uint64_t*)0x7fff001fed98 = v15751;

    // 0x1417f5b96: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417f5bb0: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xb7fa;

    // 0x1417f5bc0: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417f5bcd: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xb7fa;

    // 0x1417f5bec: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1417f5bf2: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v15891;

    // 0x1417f5bf9: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1066;
    *(uint8_t*)0x7fff001fedb6 = t1067;
    *(uint8_t*)0x7fff001fedb5 = t1068;
    *(uint8_t*)0x7fff001fedb4 = t1069;
    *(uint8_t*)0x7fff001fedb3 = t1070;
    *(uint8_t*)0x7fff001fedb2 = t1071;
    *(uint8_t*)0x7fff001fedb1 = t1072;
    *(uint64_t*)0x7fff001fedb0 = v15923;

    // 0x1417f5bfd: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1073;
    *(uint8_t*)0x7fff001fedfe = t1074;
    *(uint8_t*)0x7fff001fedfd = t1075;
    *(uint8_t*)0x7fff001fedfc = t1076;
    *(uint8_t*)0x7fff001fedfb = t1077;
    *(uint8_t*)0x7fff001fedfa = t1078;
    *(uint8_t*)0x7fff001fedf9 = t1079;
    *(uint64_t*)0x7fff001fedf8 = v15872;

    // 0x1417f5c02: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1080;
    *(uint8_t*)0x7fff001fef1e = t1081;
    *(uint8_t*)0x7fff001fef1d = t1082;
    *(uint8_t*)0x7fff001fef1c = t1083;
    *(uint8_t*)0x7fff001fef1b = t1084;
    *(uint8_t*)0x7fff001fef1a = t1085;
    *(uint8_t*)0x7fff001fef19 = t1086;
    *(uint64_t*)0x7fff001fef18 = v15836;

    // 0x141ed6c7d: push rbp
    *(uint64_t*)0x7fff001feda0 = v15968;

    // 0x141ed6c81: push rax
    *(uint64_t*)0x7fff001fed98 = v15958;

    // 0x141ed6cba: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ed6cd4: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x6e08;

    // 0x141ed6ce4: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ed6cf1: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x6e08;

    // 0x141ed6d10: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141ed6d16: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16098;

    // 0x141ed6d1d: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1087;
    *(uint8_t*)0x7fff001fedb6 = t1088;
    *(uint8_t*)0x7fff001fedb5 = t1089;
    *(uint8_t*)0x7fff001fedb4 = t1090;
    *(uint8_t*)0x7fff001fedb3 = t1091;
    *(uint8_t*)0x7fff001fedb2 = t1092;
    *(uint8_t*)0x7fff001fedb1 = t1093;
    *(uint64_t*)0x7fff001fedb0 = v16130;

    // 0x141ed6d21: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1094;
    *(uint8_t*)0x7fff001fedfe = t1095;
    *(uint8_t*)0x7fff001fedfd = t1096;
    *(uint8_t*)0x7fff001fedfc = t1097;
    *(uint8_t*)0x7fff001fedfb = t1098;
    *(uint8_t*)0x7fff001fedfa = t1099;
    *(uint8_t*)0x7fff001fedf9 = t1100;
    *(uint64_t*)0x7fff001fedf8 = v16079;

    // 0x141ed6d26: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1101;
    *(uint8_t*)0x7fff001fef1e = t1102;
    *(uint8_t*)0x7fff001fef1d = t1103;
    *(uint8_t*)0x7fff001fef1c = t1104;
    *(uint8_t*)0x7fff001fef1b = t1105;
    *(uint8_t*)0x7fff001fef1a = t1106;
    *(uint8_t*)0x7fff001fef19 = t1107;
    *(uint64_t*)0x7fff001fef18 = v16043;

    // 0x1417864b9: push rbp
    *(uint64_t*)0x7fff001feda0 = v16175;

    // 0x1417864bd: push rax
    *(uint64_t*)0x7fff001fed98 = v16165;

    // 0x1417864f6: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141786510: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x900c;

    // 0x141786520: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14178652d: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x900c;

    // 0x14178654c: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141786552: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16305;

    // 0x141786559: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1108;
    *(uint8_t*)0x7fff001fedb6 = t1109;
    *(uint8_t*)0x7fff001fedb5 = t1110;
    *(uint8_t*)0x7fff001fedb4 = t1111;
    *(uint8_t*)0x7fff001fedb3 = t1112;
    *(uint8_t*)0x7fff001fedb2 = t1113;
    *(uint8_t*)0x7fff001fedb1 = t1114;
    *(uint64_t*)0x7fff001fedb0 = v16337;

    // 0x14178655d: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1115;
    *(uint8_t*)0x7fff001fedfe = t1116;
    *(uint8_t*)0x7fff001fedfd = t1117;
    *(uint8_t*)0x7fff001fedfc = t1118;
    *(uint8_t*)0x7fff001fedfb = t1119;
    *(uint8_t*)0x7fff001fedfa = t1120;
    *(uint8_t*)0x7fff001fedf9 = t1121;
    *(uint64_t*)0x7fff001fedf8 = v16286;

    // 0x141786562: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1122;
    *(uint8_t*)0x7fff001fef1e = t1123;
    *(uint8_t*)0x7fff001fef1d = t1124;
    *(uint8_t*)0x7fff001fef1c = t1125;
    *(uint8_t*)0x7fff001fef1b = t1126;
    *(uint8_t*)0x7fff001fef1a = t1127;
    *(uint8_t*)0x7fff001fef19 = t1128;
    *(uint64_t*)0x7fff001fef18 = v16250;

    // 0x1429ed1b7: push rbp
    *(uint64_t*)0x7fff001feda0 = v16382;

    // 0x1429ed1bb: push rax
    *(uint64_t*)0x7fff001fed98 = v16372;

    // 0x1429ed1f4: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429ed20e: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x289d;

    // 0x1429ed21e: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429ed22b: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x289d;

    // 0x1429ed24a: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429ed250: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16512;

    // 0x1429ed257: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1129;
    *(uint8_t*)0x7fff001fedb6 = t1130;
    *(uint8_t*)0x7fff001fedb5 = t1131;
    *(uint8_t*)0x7fff001fedb4 = t1132;
    *(uint8_t*)0x7fff001fedb3 = t1133;
    *(uint8_t*)0x7fff001fedb2 = t1134;
    *(uint8_t*)0x7fff001fedb1 = t1135;
    *(uint64_t*)0x7fff001fedb0 = v16544;

    // 0x1429ed25b: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1136;
    *(uint8_t*)0x7fff001fedfe = t1137;
    *(uint8_t*)0x7fff001fedfd = t1138;
    *(uint8_t*)0x7fff001fedfc = t1139;
    *(uint8_t*)0x7fff001fedfb = t1140;
    *(uint8_t*)0x7fff001fedfa = t1141;
    *(uint8_t*)0x7fff001fedf9 = t1142;
    *(uint64_t*)0x7fff001fedf8 = v16493;

    // 0x1429ed260: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1143;
    *(uint8_t*)0x7fff001fef1e = t1144;
    *(uint8_t*)0x7fff001fef1d = t1145;
    *(uint8_t*)0x7fff001fef1c = t1146;
    *(uint8_t*)0x7fff001fef1b = t1147;
    *(uint8_t*)0x7fff001fef1a = t1148;
    *(uint8_t*)0x7fff001fef19 = t1149;
    *(uint64_t*)0x7fff001fef18 = v16457;

    // 0x142b49f3d: push rbp
    *(uint64_t*)0x7fff001feda0 = v16589;

    // 0x142b49f41: push rax
    *(uint64_t*)0x7fff001fed98 = v16579;

    // 0x142b49f83: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b49f9d: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x9975;

    // 0x142b49fad: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b49fba: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x9975;

    // 0x142b49fd9: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b49fdf: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16719;

    // 0x142b49fe6: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1150;
    *(uint8_t*)0x7fff001fedb6 = t1151;
    *(uint8_t*)0x7fff001fedb5 = t1152;
    *(uint8_t*)0x7fff001fedb4 = t1153;
    *(uint8_t*)0x7fff001fedb3 = t1154;
    *(uint8_t*)0x7fff001fedb2 = t1155;
    *(uint8_t*)0x7fff001fedb1 = t1156;
    *(uint64_t*)0x7fff001fedb0 = v16751;

    // 0x142b49fea: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1157;
    *(uint8_t*)0x7fff001fedfe = t1158;
    *(uint8_t*)0x7fff001fedfd = t1159;
    *(uint8_t*)0x7fff001fedfc = t1160;
    *(uint8_t*)0x7fff001fedfb = t1161;
    *(uint8_t*)0x7fff001fedfa = t1162;
    *(uint8_t*)0x7fff001fedf9 = t1163;
    *(uint64_t*)0x7fff001fedf8 = v16700;

    // 0x142b49fef: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1164;
    *(uint8_t*)0x7fff001fef1e = t1165;
    *(uint8_t*)0x7fff001fef1d = t1166;
    *(uint8_t*)0x7fff001fef1c = t1167;
    *(uint8_t*)0x7fff001fef1b = t1168;
    *(uint8_t*)0x7fff001fef1a = t1169;
    *(uint8_t*)0x7fff001fef19 = t1170;
    *(uint64_t*)0x7fff001fef18 = v16664;

    // 0x140236ec3: push rbp
    *(uint64_t*)0x7fff001feda0 = v16796;

    // 0x140236ec7: push rax
    *(uint64_t*)0x7fff001fed98 = v16786;

    // 0x140236f09: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140236f23: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x7c65;

    // 0x140236f33: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140236f40: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x7c65;

    // 0x140236f5f: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140236f65: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v16926;

    // 0x140236f6c: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1171;
    *(uint8_t*)0x7fff001fedb6 = t1172;
    *(uint8_t*)0x7fff001fedb5 = t1173;
    *(uint8_t*)0x7fff001fedb4 = t1174;
    *(uint8_t*)0x7fff001fedb3 = t1175;
    *(uint8_t*)0x7fff001fedb2 = t1176;
    *(uint8_t*)0x7fff001fedb1 = t1177;
    *(uint64_t*)0x7fff001fedb0 = v16958;

    // 0x140236f70: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1178;
    *(uint8_t*)0x7fff001fedfe = t1179;
    *(uint8_t*)0x7fff001fedfd = t1180;
    *(uint8_t*)0x7fff001fedfc = t1181;
    *(uint8_t*)0x7fff001fedfb = t1182;
    *(uint8_t*)0x7fff001fedfa = t1183;
    *(uint8_t*)0x7fff001fedf9 = t1184;
    *(uint64_t*)0x7fff001fedf8 = v16907;

    // 0x140236f75: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1185;
    *(uint8_t*)0x7fff001fef1e = t1186;
    *(uint8_t*)0x7fff001fef1d = t1187;
    *(uint8_t*)0x7fff001fef1c = t1188;
    *(uint8_t*)0x7fff001fef1b = t1189;
    *(uint8_t*)0x7fff001fef1a = t1190;
    *(uint8_t*)0x7fff001fef19 = t1191;
    *(uint64_t*)0x7fff001fef18 = v16871;

    // 0x1429a779d: push rbp
    *(uint64_t*)0x7fff001feda0 = v17003;

    // 0x1429a77a1: push rax
    *(uint64_t*)0x7fff001fed98 = v16993;

    // 0x1429a77e3: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429a77fd: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xce6;

    // 0x1429a780d: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429a781a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xce6;

    // 0x1429a7839: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1429a783f: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17133;

    // 0x1429a7846: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1192;
    *(uint8_t*)0x7fff001fedb6 = t1193;
    *(uint8_t*)0x7fff001fedb5 = t1194;
    *(uint8_t*)0x7fff001fedb4 = t1195;
    *(uint8_t*)0x7fff001fedb3 = t1196;
    *(uint8_t*)0x7fff001fedb2 = t1197;
    *(uint8_t*)0x7fff001fedb1 = t1198;
    *(uint64_t*)0x7fff001fedb0 = v17165;

    // 0x1429a784a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1199;
    *(uint8_t*)0x7fff001fedfe = t1200;
    *(uint8_t*)0x7fff001fedfd = t1201;
    *(uint8_t*)0x7fff001fedfc = t1202;
    *(uint8_t*)0x7fff001fedfb = t1203;
    *(uint8_t*)0x7fff001fedfa = t1204;
    *(uint8_t*)0x7fff001fedf9 = t1205;
    *(uint64_t*)0x7fff001fedf8 = v17114;

    // 0x1429a784f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1206;
    *(uint8_t*)0x7fff001fef1e = t1207;
    *(uint8_t*)0x7fff001fef1d = t1208;
    *(uint8_t*)0x7fff001fef1c = t1209;
    *(uint8_t*)0x7fff001fef1b = t1210;
    *(uint8_t*)0x7fff001fef1a = t1211;
    *(uint8_t*)0x7fff001fef19 = t1212;
    *(uint64_t*)0x7fff001fef18 = v17078;

    // 0x141077535: push rbp
    *(uint64_t*)0x7fff001feda0 = v17210;

    // 0x141077539: push rax
    *(uint64_t*)0x7fff001fed98 = v17200;

    // 0x14107757b: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141077595: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x6a81;

    // 0x1410775a5: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410775b2: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x6a81;

    // 0x1410775d1: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1410775d7: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17340;

    // 0x1410775de: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1213;
    *(uint8_t*)0x7fff001fedb6 = t1214;
    *(uint8_t*)0x7fff001fedb5 = t1215;
    *(uint8_t*)0x7fff001fedb4 = t1216;
    *(uint8_t*)0x7fff001fedb3 = t1217;
    *(uint8_t*)0x7fff001fedb2 = t1218;
    *(uint8_t*)0x7fff001fedb1 = t1219;
    *(uint64_t*)0x7fff001fedb0 = v17372;

    // 0x1410775e2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1220;
    *(uint8_t*)0x7fff001fedfe = t1221;
    *(uint8_t*)0x7fff001fedfd = t1222;
    *(uint8_t*)0x7fff001fedfc = t1223;
    *(uint8_t*)0x7fff001fedfb = t1224;
    *(uint8_t*)0x7fff001fedfa = t1225;
    *(uint8_t*)0x7fff001fedf9 = t1226;
    *(uint64_t*)0x7fff001fedf8 = v17321;

    // 0x1410775e7: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1227;
    *(uint8_t*)0x7fff001fef1e = t1228;
    *(uint8_t*)0x7fff001fef1d = t1229;
    *(uint8_t*)0x7fff001fef1c = t1230;
    *(uint8_t*)0x7fff001fef1b = t1231;
    *(uint8_t*)0x7fff001fef1a = t1232;
    *(uint8_t*)0x7fff001fef19 = t1233;
    *(uint64_t*)0x7fff001fef18 = v17285;

    // 0x14018e73c: push rbp
    *(uint64_t*)0x7fff001feda0 = v17417;

    // 0x14018e740: push rax
    *(uint64_t*)0x7fff001fed98 = v17407;

    // 0x14018e782: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14018e79c: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x48f;

    // 0x14018e7ac: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14018e7b9: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x48f;

    // 0x14018e7d8: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14018e7de: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17547;

    // 0x14018e7e5: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1234;
    *(uint8_t*)0x7fff001fedb6 = t1235;
    *(uint8_t*)0x7fff001fedb5 = t1236;
    *(uint8_t*)0x7fff001fedb4 = t1237;
    *(uint8_t*)0x7fff001fedb3 = t1238;
    *(uint8_t*)0x7fff001fedb2 = t1239;
    *(uint8_t*)0x7fff001fedb1 = t1240;
    *(uint64_t*)0x7fff001fedb0 = v17579;

    // 0x14018e7e9: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1241;
    *(uint8_t*)0x7fff001fedfe = t1242;
    *(uint8_t*)0x7fff001fedfd = t1243;
    *(uint8_t*)0x7fff001fedfc = t1244;
    *(uint8_t*)0x7fff001fedfb = t1245;
    *(uint8_t*)0x7fff001fedfa = t1246;
    *(uint8_t*)0x7fff001fedf9 = t1247;
    *(uint64_t*)0x7fff001fedf8 = v17528;

    // 0x14018e7ee: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1248;
    *(uint8_t*)0x7fff001fef1e = t1249;
    *(uint8_t*)0x7fff001fef1d = t1250;
    *(uint8_t*)0x7fff001fef1c = t1251;
    *(uint8_t*)0x7fff001fef1b = t1252;
    *(uint8_t*)0x7fff001fef1a = t1253;
    *(uint8_t*)0x7fff001fef19 = t1254;
    *(uint64_t*)0x7fff001fef18 = v17492;

    // 0x14014e38d: push rbp
    *(uint64_t*)0x7fff001feda0 = v17624;

    // 0x14014e391: push rax
    *(uint64_t*)0x7fff001fed98 = v17614;

    // 0x14014e3d3: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14014e3ed: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x51c8;

    // 0x14014e3fd: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14014e40a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x51c8;

    // 0x14014e429: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14014e42f: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17754;

    // 0x14014e436: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1255;
    *(uint8_t*)0x7fff001fedb6 = t1256;
    *(uint8_t*)0x7fff001fedb5 = t1257;
    *(uint8_t*)0x7fff001fedb4 = t1258;
    *(uint8_t*)0x7fff001fedb3 = t1259;
    *(uint8_t*)0x7fff001fedb2 = t1260;
    *(uint8_t*)0x7fff001fedb1 = t1261;
    *(uint64_t*)0x7fff001fedb0 = v17786;

    // 0x14014e43a: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1262;
    *(uint8_t*)0x7fff001fedfe = t1263;
    *(uint8_t*)0x7fff001fedfd = t1264;
    *(uint8_t*)0x7fff001fedfc = t1265;
    *(uint8_t*)0x7fff001fedfb = t1266;
    *(uint8_t*)0x7fff001fedfa = t1267;
    *(uint8_t*)0x7fff001fedf9 = t1268;
    *(uint64_t*)0x7fff001fedf8 = v17735;

    // 0x14014e43f: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1269;
    *(uint8_t*)0x7fff001fef1e = t1270;
    *(uint8_t*)0x7fff001fef1d = t1271;
    *(uint8_t*)0x7fff001fef1c = t1272;
    *(uint8_t*)0x7fff001fef1b = t1273;
    *(uint8_t*)0x7fff001fef1a = t1274;
    *(uint8_t*)0x7fff001fef19 = t1275;
    *(uint64_t*)0x7fff001fef18 = v17699;

    // 0x14011357b: push rbp
    *(uint64_t*)0x7fff001feda0 = v17831;

    // 0x14011357f: push rax
    *(uint64_t*)0x7fff001fed98 = v17821;

    // 0x1401135c1: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401135db: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x443;

    // 0x1401135eb: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1401135f8: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x443;

    // 0x140113617: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14011361d: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v17961;

    // 0x140113624: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1276;
    *(uint8_t*)0x7fff001fedb6 = t1277;
    *(uint8_t*)0x7fff001fedb5 = t1278;
    *(uint8_t*)0x7fff001fedb4 = t1279;
    *(uint8_t*)0x7fff001fedb3 = t1280;
    *(uint8_t*)0x7fff001fedb2 = t1281;
    *(uint8_t*)0x7fff001fedb1 = t1282;
    *(uint64_t*)0x7fff001fedb0 = v17993;

    // 0x140113628: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1283;
    *(uint8_t*)0x7fff001fedfe = t1284;
    *(uint8_t*)0x7fff001fedfd = t1285;
    *(uint8_t*)0x7fff001fedfc = t1286;
    *(uint8_t*)0x7fff001fedfb = t1287;
    *(uint8_t*)0x7fff001fedfa = t1288;
    *(uint8_t*)0x7fff001fedf9 = t1289;
    *(uint64_t*)0x7fff001fedf8 = v17942;

    // 0x14011362d: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1290;
    *(uint8_t*)0x7fff001fef1e = t1291;
    *(uint8_t*)0x7fff001fef1d = t1292;
    *(uint8_t*)0x7fff001fef1c = t1293;
    *(uint8_t*)0x7fff001fef1b = t1294;
    *(uint8_t*)0x7fff001fef1a = t1295;
    *(uint8_t*)0x7fff001fef19 = t1296;
    *(uint64_t*)0x7fff001fef18 = v17906;

    // 0x14013f4eb: push rbp
    *(uint64_t*)0x7fff001feda0 = v18038;

    // 0x14013f4ef: push rax
    *(uint64_t*)0x7fff001fed98 = v18028;

    // 0x14013f531: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013f54b: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x3d28;

    // 0x14013f55b: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14013f568: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x3d28;

    // 0x14013f587: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14013f58d: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18168;

    // 0x14013f594: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1297;
    *(uint8_t*)0x7fff001fedb6 = t1298;
    *(uint8_t*)0x7fff001fedb5 = t1299;
    *(uint8_t*)0x7fff001fedb4 = t1300;
    *(uint8_t*)0x7fff001fedb3 = t1301;
    *(uint8_t*)0x7fff001fedb2 = t1302;
    *(uint8_t*)0x7fff001fedb1 = t1303;
    *(uint64_t*)0x7fff001fedb0 = v18200;

    // 0x14013f598: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1304;
    *(uint8_t*)0x7fff001fedfe = t1305;
    *(uint8_t*)0x7fff001fedfd = t1306;
    *(uint8_t*)0x7fff001fedfc = t1307;
    *(uint8_t*)0x7fff001fedfb = t1308;
    *(uint8_t*)0x7fff001fedfa = t1309;
    *(uint8_t*)0x7fff001fedf9 = t1310;
    *(uint64_t*)0x7fff001fedf8 = v18149;

    // 0x14013f59d: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1311;
    *(uint8_t*)0x7fff001fef1e = t1312;
    *(uint8_t*)0x7fff001fef1d = t1313;
    *(uint8_t*)0x7fff001fef1c = t1314;
    *(uint8_t*)0x7fff001fef1b = t1315;
    *(uint8_t*)0x7fff001fef1a = t1316;
    *(uint8_t*)0x7fff001fef19 = t1317;
    *(uint64_t*)0x7fff001fef18 = v18113;

    // 0x142543a1d: push rbp
    *(uint64_t*)0x7fff001feda0 = v18245;

    // 0x142543a21: push rax
    *(uint64_t*)0x7fff001fed98 = v18235;

    // 0x142543a63: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142543a7d: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x142543a8d: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142543a9a: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xfb51;

    // 0x142543ab9: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142543abf: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18375;

    // 0x142543ac6: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1318;
    *(uint8_t*)0x7fff001fedb6 = t1319;
    *(uint8_t*)0x7fff001fedb5 = t1320;
    *(uint8_t*)0x7fff001fedb4 = t1321;
    *(uint8_t*)0x7fff001fedb3 = t1322;
    *(uint8_t*)0x7fff001fedb2 = t1323;
    *(uint8_t*)0x7fff001fedb1 = t1324;
    *(uint64_t*)0x7fff001fedb0 = v18407;

    // 0x142543aca: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1325;
    *(uint8_t*)0x7fff001fedfe = t1326;
    *(uint8_t*)0x7fff001fedfd = t1327;
    *(uint8_t*)0x7fff001fedfc = t1328;
    *(uint8_t*)0x7fff001fedfb = t1329;
    *(uint8_t*)0x7fff001fedfa = t1330;
    *(uint8_t*)0x7fff001fedf9 = t1331;
    *(uint64_t*)0x7fff001fedf8 = v18356;

    // 0x142543acf: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1332;
    *(uint8_t*)0x7fff001fef1e = t1333;
    *(uint8_t*)0x7fff001fef1d = t1334;
    *(uint8_t*)0x7fff001fef1c = t1335;
    *(uint8_t*)0x7fff001fef1b = t1336;
    *(uint8_t*)0x7fff001fef1a = t1337;
    *(uint8_t*)0x7fff001fef19 = t1338;
    *(uint64_t*)0x7fff001fef18 = v18320;

    // 0x142b1ce22: push rbp
    *(uint64_t*)0x7fff001feda0 = v18452;

    // 0x142b1ce26: push rax
    *(uint64_t*)0x7fff001fed98 = v18442;

    // 0x142b1ce68: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b1ce82: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x8eee;

    // 0x142b1ce92: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b1ce9f: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x8eee;

    // 0x142b1cebe: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b1cec4: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18582;

    // 0x142b1cecb: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1339;
    *(uint8_t*)0x7fff001fedb6 = t1340;
    *(uint8_t*)0x7fff001fedb5 = t1341;
    *(uint8_t*)0x7fff001fedb4 = t1342;
    *(uint8_t*)0x7fff001fedb3 = t1343;
    *(uint8_t*)0x7fff001fedb2 = t1344;
    *(uint8_t*)0x7fff001fedb1 = t1345;
    *(uint64_t*)0x7fff001fedb0 = v18614;

    // 0x142b1cecf: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1346;
    *(uint8_t*)0x7fff001fedfe = t1347;
    *(uint8_t*)0x7fff001fedfd = t1348;
    *(uint8_t*)0x7fff001fedfc = t1349;
    *(uint8_t*)0x7fff001fedfb = t1350;
    *(uint8_t*)0x7fff001fedfa = t1351;
    *(uint8_t*)0x7fff001fedf9 = t1352;
    *(uint64_t*)0x7fff001fedf8 = v18563;

    // 0x142b1ced4: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1353;
    *(uint8_t*)0x7fff001fef1e = t1354;
    *(uint8_t*)0x7fff001fef1d = t1355;
    *(uint8_t*)0x7fff001fef1c = t1356;
    *(uint8_t*)0x7fff001fef1b = t1357;
    *(uint8_t*)0x7fff001fef1a = t1358;
    *(uint8_t*)0x7fff001fef19 = t1359;
    *(uint64_t*)0x7fff001fef18 = v18527;

    // 0x141358b93: push rbp
    *(uint64_t*)0x7fff001feda0 = v18659;

    // 0x141358b97: push rax
    *(uint64_t*)0x7fff001fed98 = v18649;

    // 0x141358bd9: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141358bf3: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0xc125;

    // 0x141358c03: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x141358c10: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0xc125;

    // 0x141358c2f: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141358c35: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18789;

    // 0x141358c3c: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1360;
    *(uint8_t*)0x7fff001fedb6 = t1361;
    *(uint8_t*)0x7fff001fedb5 = t1362;
    *(uint8_t*)0x7fff001fedb4 = t1363;
    *(uint8_t*)0x7fff001fedb3 = t1364;
    *(uint8_t*)0x7fff001fedb2 = t1365;
    *(uint8_t*)0x7fff001fedb1 = t1366;
    *(uint64_t*)0x7fff001fedb0 = v18821;

    // 0x141358c40: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1367;
    *(uint8_t*)0x7fff001fedfe = t1368;
    *(uint8_t*)0x7fff001fedfd = t1369;
    *(uint8_t*)0x7fff001fedfc = t1370;
    *(uint8_t*)0x7fff001fedfb = t1371;
    *(uint8_t*)0x7fff001fedfa = t1372;
    *(uint8_t*)0x7fff001fedf9 = t1373;
    *(uint64_t*)0x7fff001fedf8 = v18770;

    // 0x141358c45: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fef1f = t1374;
    *(uint8_t*)0x7fff001fef1e = t1375;
    *(uint8_t*)0x7fff001fef1d = t1376;
    *(uint8_t*)0x7fff001fef1c = t1377;
    *(uint8_t*)0x7fff001fef1b = t1378;
    *(uint8_t*)0x7fff001fef1a = t1379;
    *(uint8_t*)0x7fff001fef19 = t1380;
    *(uint64_t*)0x7fff001fef18 = v18734;

    // 0x14015a20e: push rbp
    *(uint64_t*)0x7fff001feda0 = v18866;

    // 0x14015a212: push rax
    *(uint64_t*)0x7fff001fed98 = v18856;

    // 0x14015a24d: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14015a265: cmp word ptr [r11], 0
    *(bytes<0>*)<sym> = 0x5e2d;

    // 0x14015a275: test r11b, r11b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14015a282: cmp word ptr [r9], 0
    *(bytes<0>*)<sym> = 0x5e2d;

    // 0x14015a2a1: test bl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14015a2a7: mov qword ptr [rsi], r9
    *(uint64_t*)0x7fff001fed98 = v18994;

    // 0x14015a2ae: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fedb7 = t1381;
    *(uint8_t*)0x7fff001fedb6 = t1382;
    *(uint8_t*)0x7fff001fedb5 = t1383;
    *(uint8_t*)0x7fff001fedb4 = t1384;
    *(uint8_t*)0x7fff001fedb3 = t1385;
    *(uint8_t*)0x7fff001fedb2 = t1386;
    *(uint8_t*)0x7fff001fedb1 = t1387;
    *(uint64_t*)0x7fff001fedb0 = v19026;

    // 0x14015a2b2: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1388;
    *(uint8_t*)0x7fff001fedfe = t1389;
    *(uint8_t*)0x7fff001fedfd = t1390;
    *(uint8_t*)0x7fff001fedfc = t1391;
    *(uint8_t*)0x7fff001fedfb = t1392;
    *(uint8_t*)0x7fff001fedfa = t1393;
    *(uint8_t*)0x7fff001fedf9 = t1394;
    *(uint64_t*)0x7fff001fedf8 = v18975;

    // 0x14015a2b7: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fef18 = v18914;

    // 0x140ef9681: cmp dword ptr [r8 + 0x128], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef9696: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1395;
    *(uint8_t*)0x7fff001fedfe = t1396;
    *(uint8_t*)0x7fff001fedfd = t1397;
    *(uint8_t*)0x7fff001fedfc = t1398;
    *(uint8_t*)0x7fff001fedfb = t1399;
    *(uint8_t*)0x7fff001fedfa = t1400;
    *(uint8_t*)0x7fff001fedf9 = t1401;
    *(uint64_t*)0x7fff001fedf8 = v19114;

    // 0x140ef96a7: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee37 = t1402;
    *(uint8_t*)0x7fff001fee36 = t1403;
    *(uint8_t*)0x7fff001fee35 = t1404;
    *(uint8_t*)0x7fff001fee34 = t1405;
    *(uint8_t*)0x7fff001fee33 = t1406;
    *(uint8_t*)0x7fff001fee32 = t1407;
    *(uint8_t*)0x7fff001fee31 = t1408;
    *(uint64_t*)0x7fff001fee30 = v19127;

    // 0x140ef96af: mov qword ptr [r12 + 0xd0], rdx
    *(uint64_t*)0x7fff001fee80 = v19131;

    // 0x140ef96bb: mov qword ptr [r12 + 0xd8], rsi
    *(uint64_t*)0x7fff001fee88 = v19129;

    // 0x140ef96c3: mov qword ptr [r12 + 0x148], r10
    *(uint64_t*)0x7fff001feef8 = v19155;

    // 0x141200e89: mov qword ptr [rcx + 0x48], 0
    *(uint64_t*)0x7fff001fefb8 = 0x0;

    // 0x141200eac: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fedff = t1409;
    *(uint8_t*)0x7fff001fedfe = t1410;
    *(uint8_t*)0x7fff001fedfd = t1411;
    *(uint8_t*)0x7fff001fedfc = t1412;
    *(uint8_t*)0x7fff001fedfb = t1413;
    *(uint8_t*)0x7fff001fedfa = t1414;
    *(uint8_t*)0x7fff001fedf9 = t1415;
    *(uint64_t*)0x7fff001fedf8 = v19218;

    // 0x141200eb1: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fee37 = t1416;
    *(uint8_t*)0x7fff001fee36 = t1417;
    *(uint8_t*)0x7fff001fee35 = t1418;
    *(uint8_t*)0x7fff001fee34 = t1419;
    *(uint8_t*)0x7fff001fee33 = t1420;
    *(uint8_t*)0x7fff001fee32 = t1421;
    *(uint8_t*)0x7fff001fee31 = t1422;
    *(uint64_t*)0x7fff001fee30 = v19216;

    // 0x141200eb9: movups xmmword ptr [r12 + 0xd0], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x141200ec2: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001feeff = t1423;
    *(uint8_t*)0x7fff001feefe = t1424;
    *(uint8_t*)0x7fff001feefd = t1425;
    *(uint8_t*)0x7fff001feefc = t1426;
    *(uint8_t*)0x7fff001feefb = t1427;
    *(uint8_t*)0x7fff001feefa = t1428;
    *(uint8_t*)0x7fff001feef9 = t1429;
    *(uint64_t*)0x7fff001feef8 = v19212;

    // 0x141200eca: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef07 = t1430;
    *(uint8_t*)0x7fff001fef06 = t1431;
    *(uint8_t*)0x7fff001fef05 = t1432;
    *(uint8_t*)0x7fff001fef04 = t1433;
    *(uint8_t*)0x7fff001fef03 = t1434;
    *(uint8_t*)0x7fff001fef02 = t1435;
    *(uint8_t*)0x7fff001fef01 = t1436;
    *(uint64_t*)0x7fff001fef00 = v19214;

    // 0x141200ed2: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef47 = t1437;
    *(uint8_t*)0x7fff001fef46 = t1438;
    *(uint8_t*)0x7fff001fef45 = t1439;
    *(uint8_t*)0x7fff001fef44 = t1440;
    *(uint8_t*)0x7fff001fef43 = t1441;
    *(uint8_t*)0x7fff001fef42 = t1442;
    *(uint8_t*)0x7fff001fef41 = t1443;
    *(uint64_t*)0x7fff001fef40 = v19220;

    // 0x141200eed: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef50 = v19307;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v19329;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1444;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v19297;
    *(uint8_t*)0x7fff001fefd6 = v19298;
    *(uint8_t*)0x7fff001fefd5 = v19299;
    *(uint8_t*)0x7fff001fefd4 = v19300;
    *(uint8_t*)0x7fff001fefd3 = v19301;
    *(uint8_t*)0x7fff001fefd2 = v19302;
    *(uint8_t*)0x7fff001fefd1 = v19303;
    *(uint8_t*)0x7fff001fefcf = v19286;
    *(uint8_t*)0x7fff001fefce = v19287;
    *(uint8_t*)0x7fff001fefcd = v19288;
    *(uint8_t*)0x7fff001fefcc = v19289;
    *(uint8_t*)0x7fff001fefcb = v19290;
    *(uint8_t*)0x7fff001fefca = v19291;
    *(uint8_t*)0x7fff001fefc9 = v19292;
    *(uint128_t*)0x7fff001fefc8 = v19355;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1445;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v14811;
    *(uint8_t*)0x7fff001fef96 = v14812;
    *(uint8_t*)0x7fff001fef95 = v14813;
    *(uint8_t*)0x7fff001fef94 = v14814;
    *(uint8_t*)0x7fff001fef93 = v14815;
    *(uint8_t*)0x7fff001fef92 = v14816;
    *(uint8_t*)0x7fff001fef91 = v14817;
    *(uint8_t*)0x7fff001fef8f = v19275;
    *(uint8_t*)0x7fff001fef8e = v19276;
    *(uint8_t*)0x7fff001fef8d = v19277;
    *(uint8_t*)0x7fff001fef8c = v19278;
    *(uint8_t*)0x7fff001fef8b = v19279;
    *(uint8_t*)0x7fff001fef8a = v19280;
    *(uint8_t*)0x7fff001fef89 = v19281;
    *(uint128_t*)0x7fff001fef88 = v19476;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1446;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v19264;
    *(uint8_t*)0x7fff001fef86 = v19265;
    *(uint8_t*)0x7fff001fef85 = v19266;
    *(uint8_t*)0x7fff001fef84 = v19267;
    *(uint8_t*)0x7fff001fef83 = v19268;
    *(uint8_t*)0x7fff001fef82 = v19269;
    *(uint8_t*)0x7fff001fef81 = v19270;
    *(uint8_t*)0x7fff001fef7f = v14780;
    *(uint8_t*)0x7fff001fef7e = v14781;
    *(uint8_t*)0x7fff001fef7d = v14782;
    *(uint8_t*)0x7fff001fef7c = v14783;
    *(uint8_t*)0x7fff001fef7b = v14784;
    *(uint8_t*)0x7fff001fef7a = v14785;
    *(uint8_t*)0x7fff001fef79 = v14786;
    *(uint128_t*)0x7fff001fef78 = v19507;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = v13725;
    *(uint8_t*)0x7fff001fef36 = v13726;
    *(uint8_t*)0x7fff001fef35 = v13727;
    *(uint8_t*)0x7fff001fef34 = v13728;
    *(uint8_t*)0x7fff001fef33 = v13729;
    *(uint8_t*)0x7fff001fef32 = v13730;
    *(uint8_t*)0x7fff001fef31 = v13731;
    *(uint8_t*)0x7fff001fef2f = v13714;
    *(uint8_t*)0x7fff001fef2e = v13715;
    *(uint8_t*)0x7fff001fef2d = v13716;
    *(uint8_t*)0x7fff001fef2c = v13717;
    *(uint8_t*)0x7fff001fef2b = v13718;
    *(uint8_t*)0x7fff001fef2a = v13719;
    *(uint8_t*)0x7fff001fef29 = v13720;
    *(uint128_t*)0x7fff001fef28 = v14577;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1447;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v14313;
    *(uint8_t*)0x7fff001feec6 = v14314;
    *(uint8_t*)0x7fff001feec5 = v14315;
    *(uint8_t*)0x7fff001feec4 = v14316;
    *(uint8_t*)0x7fff001feec3 = v14317;
    *(uint8_t*)0x7fff001feec2 = v14318;
    *(uint8_t*)0x7fff001feec1 = v14319;
    *(uint8_t*)0x7fff001feebf = v19234;
    *(uint8_t*)0x7fff001feebe = v19235;
    *(uint8_t*)0x7fff001feebd = v19236;
    *(uint8_t*)0x7fff001feebc = v19237;
    *(uint8_t*)0x7fff001feebb = v19238;
    *(uint8_t*)0x7fff001feeba = v19239;
    *(uint8_t*)0x7fff001feeb9 = v19240;
    *(uint128_t*)0x7fff001feeb8 = v19868;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1448;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v19223;
    *(uint8_t*)0x7fff001fee86 = v19224;
    *(uint8_t*)0x7fff001fee85 = v19225;
    *(uint8_t*)0x7fff001fee84 = v19226;
    *(uint8_t*)0x7fff001fee83 = v19227;
    *(uint8_t*)0x7fff001fee82 = v19228;
    *(uint8_t*)0x7fff001fee81 = v19229;
    *(uint8_t*)0x7fff001fee7f = v14168;
    *(uint8_t*)0x7fff001fee7e = v14169;
    *(uint8_t*)0x7fff001fee7d = v14170;
    *(uint8_t*)0x7fff001fee7c = v14171;
    *(uint8_t*)0x7fff001fee7b = v14172;
    *(uint8_t*)0x7fff001fee7a = v14173;
    *(uint8_t*)0x7fff001fee79 = v14174;
    *(uint128_t*)0x7fff001fee78 = v19989;
    *(uint128_t*)0x7fff001fee68 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1449;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee47 = v14007;
    *(uint8_t*)0x7fff001fee46 = v14008;
    *(uint8_t*)0x7fff001fee45 = v14009;
    *(uint8_t*)0x7fff001fee44 = v14010;
    *(uint8_t*)0x7fff001fee43 = v14011;
    *(uint8_t*)0x7fff001fee42 = v14012;
    *(uint8_t*)0x7fff001fee41 = v14013;
    *(uint8_t*)0x7fff001fee3f = v19029;
    *(uint8_t*)0x7fff001fee3e = v19030;
    *(uint8_t*)0x7fff001fee3d = v19031;
    *(uint8_t*)0x7fff001fee3c = v19032;
    *(uint8_t*)0x7fff001fee3b = v19033;
    *(uint8_t*)0x7fff001fee3a = v19034;
    *(uint8_t*)0x7fff001fee39 = v19035;
    *(uint128_t*)0x7fff001fee38 = v20110;

    // 0x1400102c2: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t1450;
    *(uint8_t*)0x7fff001fef36 = t1451;
    *(uint8_t*)0x7fff001fef35 = t1452;
    *(uint8_t*)0x7fff001fef34 = t1453;
    *(uint8_t*)0x7fff001fef33 = t1454;
    *(uint8_t*)0x7fff001fef32 = t1455;
    *(uint8_t*)0x7fff001fef31 = t1456;
    *(uint64_t*)0x7fff001fef30 = v20161;

    // 0x1403d4b0c: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4b11;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1457;
    *(uint8_t*)0x7fff001fee4e = t1458;
    *(uint8_t*)0x7fff001fee4d = t1459;
    *(uint8_t*)0x7fff001fee4c = t1460;
    *(uint8_t*)0x7fff001fee4b = t1461;
    *(uint8_t*)0x7fff001fee4a = t1462;
    *(uint8_t*)0x7fff001fee49 = t1463;
    *(uint64_t*)0x7fff001fee48 = v20199;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v20205;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v20209;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1464;
    *(uint8_t*)0x7fff001fee96 = t1465;
    *(uint8_t*)0x7fff001fee95 = t1466;
    *(uint8_t*)0x7fff001fee94 = t1467;
    *(uint8_t*)0x7fff001fee93 = t1468;
    *(uint8_t*)0x7fff001fee92 = t1469;
    *(uint8_t*)0x7fff001fee91 = t1470;
    *(uint64_t*)0x7fff001fee90 = v20211;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1471;
    *(uint8_t*)0x7fff001feece = t1472;
    *(uint8_t*)0x7fff001feecd = t1473;
    *(uint8_t*)0x7fff001feecc = t1474;
    *(uint8_t*)0x7fff001feecb = t1475;
    *(uint8_t*)0x7fff001feeca = t1476;
    *(uint8_t*)0x7fff001feec9 = t1477;
    *(uint64_t*)0x7fff001feec8 = v20219;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v20231;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v20474;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v20488;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v20522;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v20535;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1478;
    *(uint8_t*)0x7fff001fee26 = t1479;
    *(uint8_t*)0x7fff001fee25 = t1480;
    *(uint8_t*)0x7fff001fee24 = t1481;
    *(uint8_t*)0x7fff001fee23 = t1482;
    *(uint8_t*)0x7fff001fee22 = t1483;
    *(uint8_t*)0x7fff001fee21 = t1484;
    *(uint64_t*)0x7fff001fee20 = v20249;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v20597;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v20229;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v20613;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1485;
    *(uint8_t*)0x7fff001fef3e = t1486;
    *(uint8_t*)0x7fff001fef3d = t1487;
    *(uint8_t*)0x7fff001fef3c = t1488;
    *(uint8_t*)0x7fff001fef3b = t1489;
    *(uint8_t*)0x7fff001fef3a = t1490;
    *(uint8_t*)0x7fff001fef39 = t1491;
    *(uint64_t*)0x7fff001fef38 = v20233;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1492;
    *(uint8_t*)0x7fff001fef46 = t1493;
    *(uint8_t*)0x7fff001fef45 = t1494;
    *(uint8_t*)0x7fff001fef44 = t1495;
    *(uint8_t*)0x7fff001fef43 = t1496;
    *(uint8_t*)0x7fff001fef42 = t1497;
    *(uint8_t*)0x7fff001fef41 = t1498;
    *(uint64_t*)0x7fff001fef40 = v20235;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v20237;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v20241;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20243;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1499;
    *(uint8_t*)0x7fff001fef96 = t1500;
    *(uint8_t*)0x7fff001fef95 = t1501;
    *(uint8_t*)0x7fff001fef94 = t1502;
    *(uint8_t*)0x7fff001fef93 = t1503;
    *(uint8_t*)0x7fff001fef92 = t1504;
    *(uint8_t*)0x7fff001fef91 = t1505;
    *(uint64_t*)0x7fff001fef90 = v20610;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1506;
    *(uint8_t*)0x7fff001fef9e = t1507;
    *(uint8_t*)0x7fff001fef9d = t1508;
    *(uint8_t*)0x7fff001fef9c = t1509;
    *(uint8_t*)0x7fff001fef9b = t1510;
    *(uint8_t*)0x7fff001fef9a = t1511;
    *(uint8_t*)0x7fff001fef99 = t1512;
    *(uint64_t*)0x7fff001fef98 = v20251;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20255;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d4b1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v20884;

    // 0x1411068cf: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1b;
    *(uint8_t*)0x7fff001fee46 = 0x1b;
    *(uint8_t*)0x7fff001fee45 = 0xce;
    *(uint8_t*)0x7fff001fee44 = 0xf7;
    *(uint8_t*)0x7fff001fee43 = 0x1a;
    *(uint8_t*)0x7fff001fee42 = 0xc;
    *(uint8_t*)0x7fff001fee41 = 0x21;
    *(uint64_t*)0x7fff001fee40 = v20917;

    // 0x1411068e0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5c;
    *(uint8_t*)0x7fff001fefde = 0x73;
    *(uint8_t*)0x7fff001fefdd = 0xaa;
    *(uint8_t*)0x7fff001fefdc = 0xc1;
    *(uint8_t*)0x7fff001fefdb = 0x50;
    *(uint8_t*)0x7fff001fefda = 0x8c;
    *(uint8_t*)0x7fff001fefd9 = 0xdc;
    *(uint64_t*)0x7fff001fefd8 = v20938;

    // 0x141af58bf: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v20241;

    // 0x141af58da: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v21001;

    // 0x141af5902: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xef6950b032581c79;

    // 0x141af5909: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21042;

    // 0x141af591d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xef6950b032581c7a;

    // 0x141af5924: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21072;

    // 0x141af5989: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb77b7081bc65ff70;

    // 0x141af5990: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x1b;
    *(uint8_t*)0x7fff001fed5e = 0x1b;
    *(uint8_t*)0x7fff001fed5d = 0xce;
    *(uint8_t*)0x7fff001fed5c = 0xf7;
    *(uint8_t*)0x7fff001fed5b = 0x1a;
    *(uint8_t*)0x7fff001fed5a = 0xc;
    *(uint8_t*)0x7fff001fed59 = 0x21;
    *(uint64_t*)0x7fff001fed58 = v21192;

    // 0x141af59a0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t1513;
    *(uint8_t*)0x7fff001fedce = t1514;
    *(uint8_t*)0x7fff001fedcd = t1515;
    *(uint8_t*)0x7fff001fedcc = t1516;
    *(uint8_t*)0x7fff001fedcb = t1517;
    *(uint8_t*)0x7fff001fedca = t1518;
    *(uint8_t*)0x7fff001fedc9 = t1519;
    *(uint64_t*)0x7fff001fedc8 = v21207;

    // 0x141af59a9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21220;

    // 0x141af59b5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v21233;

    // 0x141af59c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1520;
    *(uint8_t*)0x7fff001fede6 = t1521;
    *(uint8_t*)0x7fff001fede5 = t1522;
    *(uint8_t*)0x7fff001fede4 = t1523;
    *(uint8_t*)0x7fff001fede3 = t1524;
    *(uint8_t*)0x7fff001fede2 = t1525;
    *(uint8_t*)0x7fff001fede1 = t1526;
    *(uint64_t*)0x7fff001fede0 = v21246;

    // 0x141af59cd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1527;
    *(uint8_t*)0x7fff001fedbe = t1528;
    *(uint8_t*)0x7fff001fedbd = t1529;
    *(uint8_t*)0x7fff001fedbc = t1530;
    *(uint8_t*)0x7fff001fedbb = t1531;
    *(uint8_t*)0x7fff001fedba = t1532;
    *(uint8_t*)0x7fff001fedb9 = t1533;
    *(uint64_t*)0x7fff001fedb8 = v21259;

    // 0x141af59d9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21272;

    // 0x141af59e8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xef;
    *(uint64_t*)0x7fff001fedf0 = v21285;

    // 0x141af59f4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21298;

    // 0x141af5a03: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21311;

    // 0x141af5a12: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t1534;
    *(uint8_t*)0x7fff001fed66 = t1535;
    *(uint8_t*)0x7fff001fed65 = t1536;
    *(uint8_t*)0x7fff001fed64 = t1537;
    *(uint8_t*)0x7fff001fed63 = t1538;
    *(uint8_t*)0x7fff001fed62 = t1539;
    *(uint8_t*)0x7fff001fed61 = t1540;
    *(uint64_t*)0x7fff001fed60 = v21324;

    // 0x141af5a21: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1541;
    *(uint8_t*)0x7fff001fee0e = t1542;
    *(uint8_t*)0x7fff001fee0d = t1543;
    *(uint8_t*)0x7fff001fee0c = t1544;
    *(uint8_t*)0x7fff001fee0b = t1545;
    *(uint8_t*)0x7fff001fee0a = t1546;
    *(uint8_t*)0x7fff001fee09 = t1547;
    *(uint64_t*)0x7fff001fee08 = v21337;

    // 0x141af5a2d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v21350;

    // 0x141af5a3e: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1a;
    *(uint8_t*)0x7fff001ff009 = 0xbb;
    *(uint64_t*)0x7fff001ff008 = v21156;

    // 0x141af5a45: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v21376;

    // 0x141af5a4c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v21173;

    // 0x141af5a60: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v21417;

    // 0x141af5a68: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v20880;

    // 0x141af5a7c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v20999;

    // 0x141af5a8a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v21472;

    // 0x141af5ad5: cmp dx, cx
    *(bytes<0>*)<sym> = 0x32f;

    // 0x141af5afd: cmp cx, si
    *(bytes<0>*)<sym> = 0x27b;

    // 0x141af5b20: cmp di, r8w
    *(bytes<0>*)<sym> = 0x28;

    // 0x141af5b59: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xb4;
    *(uint8_t*)0x7fff001fee16 = 0x58;
    *(uint8_t*)0x7fff001fee15 = 0x41;
    *(uint8_t*)0x7fff001fee14 = 0x1f;
    *(uint8_t*)0x7fff001fee13 = 0xc0;
    *(uint8_t*)0x7fff001fee12 = 0x84;
    *(uint8_t*)0x7fff001fee11 = 0x4b;
    *(uint64_t*)0x7fff001fee10 = v21770;

    // 0x141af5b6d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x4e;
    *(uint8_t*)0x7fff001fedd6 = 0x47;
    *(uint8_t*)0x7fff001fedd5 = 0x98;
    *(uint8_t*)0x7fff001fedd4 = 0x57;
    *(uint8_t*)0x7fff001fedd3 = 0xf0;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0x25;
    *(uint64_t*)0x7fff001fedd0 = v21798;

    // 0x141af5be1: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af5c1d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x5c;
    *(uint8_t*)0x7fff001fedfe = 0x73;
    *(uint8_t*)0x7fff001fedfd = 0xaa;
    *(uint8_t*)0x7fff001fedfc = 0xc1;
    *(uint8_t*)0x7fff001fedfb = 0x50;
    *(uint8_t*)0x7fff001fedfa = 0x8c;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v21768;

    // 0x141af5c64: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xffffffffc5c5a920;

    // 0x141af5cb0: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xffffffffc5c5a920;

    // 0x141af5cc6: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21205;

    // 0x141af5ce1: cmp dx, ax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141af5cff: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af5d1e: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af5d4e: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22460;

    // 0x141af5d72: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af5d79: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af5db5: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xc2;
    *(uint8_t*)0x7fff001fece2 = 0x89;
    *(uint8_t*)0x7fff001fece1 = 0xef;
    *(uint64_t*)0x7fff001fece0 = v22451;

    // 0x141af5dea: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141af5df0: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffff3d7610ba;

    // 0x141af5df7: mov dword ptr [r15 + rcx], edx
    *(uint32_t*)0x7fff001fedc0 = 0xc289ef45;

    // 0x141af5f0b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23115;

    // 0x141af5f1f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v23142;

    // 0x141af6001: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x72;
    *(uint8_t*)0x7fff001fed16 = 0x80;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0x43;
    *(uint8_t*)0x7fff001fed13 = 0x9a;
    *(uint8_t*)0x7fff001fed12 = 0x65;
    *(uint8_t*)0x7fff001fed11 = 0x52;
    *(uint64_t*)0x7fff001fed10 = v23261;

    // 0x141af6039: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0xf;
    *(uint8_t*)0x7fff001fed46 = 0xab;
    *(uint8_t*)0x7fff001fed45 = 0xa0;
    *(uint8_t*)0x7fff001fed44 = 0xe3;
    *(uint8_t*)0x7fff001fed43 = 0xf1;
    *(uint8_t*)0x7fff001fed42 = 0x71;
    *(uint8_t*)0x7fff001fed41 = 0x6a;
    *(uint64_t*)0x7fff001fed40 = v23327;

    // 0x141af606c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x38c4aaa64baeaa39;

    // 0x141af6076: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0xc2;
    *(uint8_t*)0x7fff001fed0a = 0x89;
    *(uint8_t*)0x7fff001fed09 = 0xef;
    *(uint64_t*)0x7fff001fed08 = v23523;

    // 0x141af60c9: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t1548;
    *(uint8_t*)0x7fff001fed26 = t1549;
    *(uint8_t*)0x7fff001fed25 = t1550;
    *(uint8_t*)0x7fff001fed24 = t1551;
    *(uint8_t*)0x7fff001fed23 = t1552;
    *(uint8_t*)0x7fff001fed22 = t1553;
    *(uint8_t*)0x7fff001fed21 = t1554;
    *(uint64_t*)0x7fff001fed20 = v23598;

    // 0x141af60d3: mov qword ptr [rdi + r10], r9
    *(uint8_t*)0x7fff001fedc7 = t1548;
    *(uint8_t*)0x7fff001fedc6 = t1549;
    *(uint8_t*)0x7fff001fedc5 = t1550;
    *(uint8_t*)0x7fff001fedc4 = t1551;
    *(uint8_t*)0x7fff001fedc3 = t1552;
    *(uint8_t*)0x7fff001fedc2 = t1553;
    *(uint8_t*)0x7fff001fedc1 = t1554;
    *(uint64_t*)0x7fff001fedc0 = v23598;

    // 0x141af60ef: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fedc7 = t1555;
    *(uint8_t*)0x7fff001fedc6 = t1556;
    *(uint8_t*)0x7fff001fedc5 = t1557;
    *(uint8_t*)0x7fff001fedc4 = t1558;
    *(uint8_t*)0x7fff001fedc3 = t1559;
    *(uint8_t*)0x7fff001fedc2 = t1560;
    *(uint8_t*)0x7fff001fedc1 = t1561;
    *(uint64_t*)0x7fff001fedc0 = v23648;

    // 0x141af60f7: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t1562;
    *(uint8_t*)0x7fff001fecee = t1563;
    *(uint8_t*)0x7fff001feced = t1564;
    *(uint8_t*)0x7fff001fecec = t1565;
    *(uint8_t*)0x7fff001feceb = t1566;
    *(uint8_t*)0x7fff001fecea = t1567;
    *(uint8_t*)0x7fff001fece9 = t1568;
    *(uint64_t*)0x7fff001fece8 = v23661;

    // 0x141af6119: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t1569;

    // 0x141af611d: adc esi, 0
    *(bytes<0>*)<sym> = t1570;

    // 0x141af6170: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1571;
    *(uint8_t*)0x7fff001fedb6 = t1572;
    *(uint8_t*)0x7fff001fedb5 = t1573;
    *(uint8_t*)0x7fff001fedb4 = t1574;
    *(uint8_t*)0x7fff001fedb3 = t1575;
    *(uint8_t*)0x7fff001fedb2 = t1576;
    *(uint8_t*)0x7fff001fedb1 = t1577;
    *(uint64_t*)0x7fff001fedb0 = v23818;

    // 0x141af617f: cmp r15, 0xc
    *(bytes<0>*)<sym> = t1578;

    // 0x141af6183: adc eax, 0
    *(bytes<0>*)<sym> = t1579;

    // 0x141af6190: mov eax, esi
    *(bytes<0>*)<sym> = t1580;

    // 0x141af6195: mov ecx, esi
    *(bytes<0>*)<sym> = t1580;

    // 0x141af619d: mov r9d, eax
    *(bytes<0>*)<sym> = t1581;

    // 0x141af61a2: mov r11d, eax
    *(bytes<0>*)<sym> = t1582;

    // 0x141af61a7: mov ecx, eax
    *(bytes<0>*)<sym> = t1583;

    // 0x141af61ac: mov edi, esi
    *(bytes<0>*)<sym> = t1580;

    // 0x141af61b5: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23778;

    // 0x141af61d6: cmp r11b, r9b
    *(bytes<0>*)<sym> = t1584;

    // 0x141af61dd: cmp r11b, cl
    *(bytes<0>*)<sym> = t1585;

    // 0x141af622d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x63;
    *(uint8_t*)0x7fff001fed2e = 0x27;
    *(uint8_t*)0x7fff001fed2d = 0x4;
    *(uint8_t*)0x7fff001fed2c = 0x8e;
    *(uint8_t*)0x7fff001fed2b = 0x1f;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x94;
    *(uint64_t*)0x7fff001fed28 = v24112;

    // 0x141af631f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v24402;

    // 0x141af6329: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t1586;
    *(uint8_t*)0x7fff001fecf6 = t1587;
    *(uint8_t*)0x7fff001fecf5 = t1588;
    *(uint8_t*)0x7fff001fecf4 = t1589;
    *(uint8_t*)0x7fff001fecf3 = t1590;
    *(uint8_t*)0x7fff001fecf2 = t1591;
    *(uint8_t*)0x7fff001fecf1 = t1592;
    *(uint64_t*)0x7fff001fecf0 = v24417;

    // 0x141af637f: cmp rbx, rax
    *(bytes<0>*)<sym> = t1593;

    // 0x141af638a: and eax, esi
    *(bytes<0>*)<sym> = t1594;

    // 0x141af638f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1595;
    *(uint8_t*)0x7fff001fee06 = t1596;
    *(uint8_t*)0x7fff001fee05 = t1597;
    *(uint8_t*)0x7fff001fee04 = t1598;
    *(uint8_t*)0x7fff001fee03 = t1599;
    *(uint8_t*)0x7fff001fee02 = t1600;
    *(uint8_t*)0x7fff001fee01 = t1601;
    *(uint64_t*)0x7fff001fee00 = v24534;
```
