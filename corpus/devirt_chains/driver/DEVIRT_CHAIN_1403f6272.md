# Devirtualized pseudocode — chain driver_1403f6272

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f6272` |
| seed | `0x327268331ed93501` |
| insns_emulated | `3064` |
| expected_insns | `2900` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2760 |
| raw mem_writes | 2403 |
| stmts after lifting | 5163 |
| constant-only writes before fold | 2881 |
| constant-only writes after fold  | 2881 |
| byte-stores coalesced | 250 |
| stmts killed by DCE | 2182 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2996 * v2994)
    t2 = (v2998 + v2051)
    t3 = (v3289 * v3149)
    t4 = (v3351 * v3201)
    t5 = (v3370 & v3368)
    t6 = (0xc + v3353)
    t7 = (v3379 & v3368)
    t8 = (v3353 >> 0x28)
    t9 = zext<?>(v3415)
   t10 = (v3416 << 0x28)
   t11 = (v3381 - v3388)
   t12 = (v3431 + v3424)
   t13 = (v3923 + v3392)
   t14 = zext<?>(v4084)
   t15 = (v4087 * v3084)
   t16 = zext<?>(v4104)
   t17 = zext<?>(v4119)
   t18 = concat(v3309, v3310, v3311, v3312, v4131, v4132, v4133, v4134)
   t19 = zext<?>(v4267)
   t20 = zext<?>(v4270)
   t21 = zext<?>(v4278)
   t22 = zext<?>(v4281)
   t23 = (v4289 >> 0x17)
   t24 = zext<?>(v4300)
   t25 = zext<?>(v4303)
   t26 = zext<?>(v4319)
   t27 = (v4320 << 0x17)
   t28 = (v4282 | v4330)
   t29 = zext<?>(v4344)
   t30 = (v4352 >> 0x2e)
   t31 = zext<?>(v4369)
   t32 = (v4370 << 0x2e)
   t33 = (v4337 & v4385)
   t34 = (v4387 - v4082)
   t35 = (v4394 + v4378)
   t36 = (v4962 ^ v4960)
   t37 = (v4964 * v4960)
   t38 = (v4975 >> 0x3c)
   t39 = (v4984 >> 0x20)
   t40 = (v4986 >> (zext<64>(extract<7:0>(v4977)) & 0x3f))
   t41 = (v4993 ^ v4971)
   t42 = (v5009 ^ v5007)
   t43 = (v5011 * v5007)
   t44 = (v5022 >> 0x3c)
   t45 = (v5031 >> 0x20)
   t46 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t47 = (v5000 * v4960)
   t48 = (v5040 ^ v5018)
   t49 = (v5051 * v5007)
   t50 = (v5047 ^ v5058)
   t51 = (v5071 ^ v5069)
   t52 = (v5073 * v5069)
   t53 = (v5084 >> 0x3c)
   t54 = (v5093 >> 0x20)
   t55 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
   t56 = (v5109 ^ v5062)
   t57 = (v5102 ^ v5080)
   t58 = (v5118 * v5069)
   t59 = (v5125 ^ v5058)
   t60 = (v5136 ^ v5129)
   t61 = (v5138 | v5111)
   t62 = concat(0x0, ((v5190 == 1) ? 0x1 : 0x0))
   t63 = (v5207 ^ v5205)
   t64 = (v5220 * v5205)
   t65 = (v5231 >> 0x3c)
   t66 = (v5240 >> 0x20)
   t67 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t68 = (v5249 ^ v5227)
   t69 = (v5256 * v5205)
   t70 = (v5263 ^ v5058)
   t71 = (v5283 ^ v5276)
   t72 = concat(0x0, ((v5297 == 1) ? 0x1 : 0x0))
   t73 = (v5318 ^ v5316)
   t74 = (v5320 * v5316)
   t75 = (v5331 >> 0x3c)
   t76 = (v5340 >> 0x20)
   t77 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
   t78 = (v5349 ^ v5327)
   t79 = (v5374 * v5316)
   t80 = (v5381 ^ v5058)
   t81 = (v5421 + v5413)
   t82 = (v5879 ^ v5875)
   t83 = (v5881 * v5875)
   t84 = (v5892 >> 0x3c)
   t85 = (v5901 >> 0x20)
   t86 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
   t87 = (v5919 ^ v5917)
   t88 = (v5921 * v5917)
   t89 = (v5932 >> 0x3c)
   t90 = (v5941 >> 0x20)
   t91 = (v5943 >> (zext<64>(extract<7:0>(v5934)) & 0x3f))
   t92 = (v5910 ^ v5888)
   t93 = (v5957 * v5875)
   t94 = (v5950 ^ v5928)
   t95 = (v5968 * v5917)
   t96 = (v5964 ^ v5975)
   t97 = (v5986 ^ v5979)
   t98 = (v5997 ^ v5995)
   t99 = (v5999 * v5995)
  t100 = (v6010 >> 0x3c)
  t101 = (v6019 >> 0x20)
  t102 = (v6021 >> (zext<64>(extract<7:0>(v6012)) & 0x3f))
  t103 = (v6028 ^ v6006)
  t104 = (v6035 * v5995)
  t105 = (v6042 ^ v5975)
  t106 = (v6053 ^ v6046)
  t107 = (v6055 | v5988)
  t108 = (v6071 ^ v6069)
  t109 = (v6073 * v6069)
  t110 = (v6084 >> 0x3c)
  t111 = (v6093 >> 0x20)
  t112 = (v6095 >> (zext<64>(extract<7:0>(v6086)) & 0x3f))
  t113 = (v6102 ^ v6080)
  t114 = (v6109 * v6069)
  t115 = (v6116 ^ v5975)
  t116 = (v6127 ^ v6120)
  t117 = (v6129 | v6062)
  t118 = concat(0x0, ((v6213 == 0) ? 0x1 : 0x0))
  t119 = (v6343 * v6345)
  t120 = (v6351 * v6345)
  t121 = (v6339 + v6345)
  t122 = (v6339 - v6384)
  t123 = (v6347 + v6388)
  t124 = (v6353 + v6388)
  t125 = (v6357 - v6384)
  t126 = (v6384 + v6438)
  t127 = zext<?>(v6518)
  t128 = zext<?>(v6523)
  t129 = zext<?>(v6533)
  t130 = zext<?>(v6536)
  t131 = (v6544 >> 0x17)
  t132 = zext<?>(v6553)
  t133 = zext<?>(v6556)
  t134 = (v6566 >> 0x17)
  t135 = concat(0x0, (((~(v6584) & ~(v6588)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v6592)
  t137 = zext<?>(v6601)
  t138 = zext<?>(v6610)
  t139 = (v6602 << 0x17)
  t140 = (v6537 | v6618)
  t141 = (v6516 >> 0x2e)
  t142 = (v6639 >> 0x2e)
  t143 = zext<?>(v6648)
  t144 = concat(0x0, (((~(v6666) & ~(v6670)) == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, ((v6686 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6690)
  t147 = zext<?>(v6698)
  t148 = zext<?>(v6706)
  t149 = (v6625 & v6715)
  t150 = (v6707 << 0x2e)
  t151 = (v6717 | v6724)
  t152 = (v6738 - v6731)
  t153 = (v6804 + v6731)
  t154 = (v6531 + v6859)
  t155 = zext<?>(v6901)
  t156 = (v6906 * v6902)
  t157 = (v6908 + v6859)
  t158 = (v6978 | v5185)
  t159 = concat(0xb7e11b05e65714, ((v6985 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, (0x1 | ((v6985 == 0) ? 0x1 : 0x0)))
  t161 = zext<?>(v7047)
  t162 = zext<?>(v7050)
  t163 = (v7092 * v3084)
  t164 = (v7094 * v7074)
  t165 = (v7098 + v4089)
  t166 = (v7151 * v7134)
  t167 = (v7222 * v7204)
  t168 = (v7273 * v7134)
  t169 = (v7286 + v7280)
  t170 = zext<?>(v7319)
  t171 = (v7324 * v7320)
  t172 = (v7330 * v7320)
  t173 = -(v7561)
  t174 = (v7585 + v7602)
  t175 = (v7596 + v7602)
  t176 = (v7705 * v3149)
  t177 = (v7707 * v7074)
  t178 = (v7711 + v3291)
  t179 = (v7950 + v7942)
  t180 = zext<?>(v8031)
  t181 = (v8036 * v8032)
  t182 = (v8042 * v8032)
  t183 = -(v8011)
  t184 = (v8038 + v8055)
  t185 = (v8049 + v8055)
  t186 = (v8085 * v8011)
  t187 = (v8210 * v8180)
  t188 = (v8180 * v8244)
  t189 = (v8341 * v8029)
  t190 = (v8347 * v8029)
  t191 = (v8416 - v8418)
  t192 = (v8428 + v8418)
  t193 = zext<?>(v11188)
  t194 = zext<?>(v11191)
  t195 = (v11199 >> 0x18)
  t196 = concat(0x0, (((~(v11250) & ~(v11254)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v11258)
  t198 = zext<?>(v11267)
  t199 = (v11268 << 0x18)
  t200 = (v11192 | v11272)
  t201 = zext<?>(v11288)
  t202 = (v11201 >> 0x30)
  t203 = concat(0x0, (((~(v11312) & ~(v11316)) == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((v11449 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v11453)
  t206 = zext<?>(v11461)
  t207 = zext<?>(v11469)
  t208 = (v11470 << 0x30)
  t209 = (v11279 & v11485)
  t210 = (v11487 | v11478)
  t211 = (v11533 - v11503)
  t212 = (v12210 * v11383)
  t213 = zext<?>(v12221)
  t214 = zext<?>(v12226)
  t215 = zext<?>(v12234)
  t216 = zext<?>(v12237)
  t217 = (v12245 >> 0x18)
  t218 = zext<?>(v12254)
  t219 = zext<?>(v12257)
  t220 = zext<?>(v12273)
  t221 = (v12274 << 0x18)
  t222 = (v12238 | v12284)
  t223 = zext<?>(v12298)
  t224 = (v12217 >> 0x30)
  t225 = concat(extract<63:16>(v12306), (extract<15:0>(v12306) + zext<?>(v12315)))
  t226 = zext<?>(v12330)
  t227 = (v12331 << 0x30)
  t228 = (v12291 & v12340)
  t229 = (v12342 - v12349)
  t230 = (v12351 + v12333)
  t231 = concat(v5210, v5211, v5212, v5213, v12624, v12625, v12626, v12627)
  t232 = (v13170 - v13143)
  t233 = (v13143 + v12349)
  t234 = (v13298 ^ v13296)
  t235 = (v13300 * v13296)
  t236 = (v13311 >> 0x3c)
  t237 = (v13320 >> 0x20)
  t238 = (v13322 >> (zext<64>(extract<7:0>(v13313)) & 0x3f))
  t239 = (v13329 ^ v13307)
  t240 = (v13355 * v13296)
  t241 = (v13368 ^ v13366)
  t242 = (v13370 * v13366)
  t243 = (v13381 >> 0x3c)
  t244 = (v13390 >> 0x20)
  t245 = (v13392 >> (zext<64>(extract<7:0>(v13383)) & 0x3f))
  t246 = (v13399 ^ v13377)
  t247 = (v13406 * v13366)
  t248 = (v13413 ^ v13362)
  t249 = (v13424 ^ v13417)
  t250 = (v13435 ^ v13433)
  t251 = (v13437 * v13433)
  t252 = (v13448 >> 0x3c)
  t253 = (v13457 >> 0x20)
  t254 = (v13459 >> (zext<64>(extract<7:0>(v13450)) & 0x3f))
  t255 = (v13466 ^ v13444)
  t256 = (v13473 * v13433)
  t257 = (v13480 ^ v13362)
  t258 = (v13491 ^ v13484)
  t259 = (v13500 | v13426)
  t260 = concat(0x0, ((v13577 == 1) ? 0x1 : 0x0))
  t261 = (v13605 ^ v13592)
  t262 = (v13607 * v13592)
  t263 = (v13618 >> 0x3c)
  t264 = (v13627 >> 0x20)
  t265 = (v13629 >> (zext<64>(extract<7:0>(v13620)) & 0x3f))
  t266 = (v13636 ^ v13614)
  t267 = (v13643 * v13592)
  t268 = (v13650 ^ v13362)
  t269 = (v13661 ^ v13654)
  t270 = concat(0x0, ((v13668 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v13685)
  t272 = (v13697 ^ v13695)
  t273 = (v13699 * v13695)
  t274 = (v13710 >> 0x3c)
  t275 = (v13719 >> 0x20)
  t276 = (v13721 >> (zext<64>(extract<7:0>(v13712)) & 0x3f))
  t277 = (v13728 ^ v13706)
  t278 = (v13742 * v13695)
  t279 = (v13784 ^ v13362)
  t280 = zext<?>(v13841)
  t281 = (v13870 + v13795)
  t282 = (v13872 + v13866)
  t283 = (v13880 * v13842)
  t284 = (v13557 + v13888)
  t285 = (v13866 - v13888)
  t286 = (v13910 * v11396)
  t287 = (v13918 ^ v13916)
  t288 = (v13920 * v13916)
  t289 = (v13931 >> 0x3c)
  t290 = (v13940 >> 0x20)
  t291 = (v13942 >> (zext<64>(extract<7:0>(v13933)) & 0x3f))
  t292 = (v13958 ^ v13956)
  t293 = (v13960 * v13956)
  t294 = (v13971 >> 0x3c)
  t295 = (v13980 >> 0x20)
  t296 = (v13982 >> (zext<64>(extract<7:0>(v13973)) & 0x3f))
  t297 = (v13949 ^ v13927)
  t298 = (v13989 ^ v13967)
  t299 = (v14003 * v13956)
  t300 = (v13996 * v13916)
  t301 = (v14010 ^ v14014)
  t302 = (v14025 ^ v14018)
  t303 = (v14036 ^ v14034)
  t304 = (v14038 * v14034)
  t305 = (v14049 >> 0x3c)
  t306 = (v14058 >> 0x20)
  t307 = (v14060 >> (zext<64>(extract<7:0>(v14051)) & 0x3f))
  t308 = (v14067 ^ v14045)
  t309 = (v14074 * v14034)
  t310 = (v14081 ^ v14014)
  t311 = (v14092 ^ v14085)
  t312 = (v14114 + v13900)
  t313 = (v14094 | v14027)
  t314 = concat(0x0, ((v14156 == 1) ? 0x1 : 0x0))
  t315 = (v14162 ^ v14160)
  t316 = (v14164 * v14160)
  t317 = (v14175 >> 0x3c)
  t318 = (v14184 >> 0x20)
  t319 = (v14186 >> (zext<64>(extract<7:0>(v14177)) & 0x3f))
  t320 = (v14193 ^ v14171)
  t321 = (v14200 * v14160)
  t322 = (v14207 ^ v14014)
  t323 = concat(0x0, ((v14233 == 1) ? 0x1 : 0x0))
  t324 = (v13912 ^ v14239)
  t325 = (v14241 * v14239)
  t326 = (v14252 >> 0x3c)
  t327 = (v14261 >> 0x20)
  t328 = (v14263 >> (zext<64>(extract<7:0>(v14254)) & 0x3f))
  t329 = zext<?>(v14277)
  t330 = (v14270 ^ v14248)
  t331 = (v14296 * v14239)
  t332 = (v14303 ^ v14014)
  t333 = (v14333 + v14307)
  t334 = (v14335 + v14325)
  t335 = (v14343 * v14278)
  t336 = (v14372 + v13788)
  t337 = (v14419 - v14376)
  t338 = (v14429 + v14400)
  t339 = (v14431 + v14421)
  t340 = (v14459 + v14451)
  t341 = (v14136 + v14376)
  t342 = (v14666 + v14698)
  t343 = (v14325 + v14901)
  t344 = (v14919 - v14376)
  t345 = (v14935 - v14698)
  t346 = (v14951 + v14943)
  t347 = (v15004 + v15000)
  t348 = concat(0x0, ((v15037 == 0) ? 0x1 : 0x0))
  t349 = (v15072 * v15006)
  t350 = (v15090 - v15079)
  t351 = (v15094 * v14278)
  t352 = (v15102 + v15079)
  t353 = (v14990 + v15106)
  t354 = (v15000 - v15106)
  t355 = (v15456 - v15106)
  t356 = (v15466 + v15448)
  t357 = (v15448 + v15492)
  t358 = (v15484 + v15520)
  t359 = (v15510 - v15520)
  t360 = (v15609 * v15631)
  t361 = (v15645 - v15633)
  t362 = (v15647 + v15641)
  t363 = (v15587 + v15667)
  t364 = (v15679 - v15667)
  t365 = (v15693 - v15633)
  t366 = (v15683 + v15623)
  t367 = (v15717 - v15633)
  t368 = (v15735 * v15751)
  t369 = (v15669 + v15753)
  t370 = (v15709 - v15753)
  t371 = (v15743 - v15753)
  t372 = (v15819 + v15785)
  t373 = (v15847 * v15833)
  t374 = (v15853 - v15492)
  t375 = (v15855 + v15843)
  t376 = (v15833 * v15871)
  t377 = (v15873 + v15492)
  t378 = (v15863 * v15631)
  t379 = (v15877 + v15885)
  t380 = (v15849 - v15885)
  t381 = (v15871 * v15492)
  t382 = (v15907 + v15899)
  t383 = (v15919 * v15492)
  t384 = (v15899 - v15492)
  t385 = (v15927 + v15946)
  t386 = (v15921 + v15972)
  t387 = (v15988 * v15751)
  t388 = (v15964 + v15996)
  t389 = (v15980 - v15996)
  t390 = (v15972 - v15996)
  t391 = (v16048 + v16030)
  t392 = (v16106 * v15889)
  t393 = (v16078 - v16108)
  t394 = (v16126 + v16112)
  t395 = (v16134 - v16088)
  t396 = (v16098 + v16116)
  t397 = (v16116 - v16088)
  t398 = (v16166 + v16108)
  t399 = (v16186 * v16212)
  t400 = (v16194 - v16230)
  t401 = (v16202 + v16230)
  t402 = (v16250 + v16242)
  t403 = (v16252 + v16260)
  t404 = (v16281 - v16283)
  t405 = (v16274 | (v13663 | v15021))
  t406 = concat(0x0, ((v16305 == 0) ? 0x1 : 0x0))
  t407 = zext<?>(v16309)
  t408 = (v16310 | v16046)
  t409 = (v16317 * v16285)
  t410 = (v16324 + v16283)
  t411 = (v16590 + v13788)
  t412 = (v16633 - v11396)
  t413 = (v16784 * v16767)
  t414 = (v16790 * v16769)
  t415 = (v16786 + v16792)
  t416 = (v16804 * v16749)
  t417 = (v16818 + v16647)
  t418 = (v16814 - v16820)
  t419 = (v16839 * v16749)
  t420 = (v16851 + v16670)
  t421 = (v16853 * v16749)
  t422 = (v16749 * v16724)
  t423 = (v16676 + v16876)
  t424 = (v16619 - v16880)
  t425 = (v16902 + v16900)
  t426 = (v16724 - v16900)
  t427 = (v16922 - v16876)
  t428 = (v16930 - v16876)
  t429 = (v16954 * v14278)
  t430 = (v16974 + v16970)
  t431 = (v16912 - v16970)
  t432 = (v16962 - v16970)
  t433 = (v17020 + v17004)
  t434 = (v17051 + v17053)
  t435 = (v17075 * v17055)
  t436 = (v17047 + v17077)
  t437 = (v17067 - v17077)
  t438 = (v17055 - v17077)
  t439 = (v17129 * v17131)
  t440 = (v17133 + v17137)
  t441 = (v17137 * v17131)
  t442 = (v16792 - v16806)
  t443 = (v17147 + v17151)
  t444 = (v16796 - v17171)
  t445 = (v17179 * v17187)
  t446 = (v17187 | v17193)
  t447 = (v17127 * v17195)
  t448 = (v17202 + v17111)
  t449 = (v17139 + v17171)
  t450 = (v17227 + v17189)
  t451 = (v17235 - v17189)
  t452 = (v17261 + v17243)
  t453 = (v17288 - v17292)
  t454 = (v17294 - v16847)
  t455 = (v17324 * v17326)
  t456 = (v16647 + v17316)
  t457 = (v17334 - v17316)
  t458 = (v17316 + v17292)
  t459 = (v17346 - v17292)
  t460 = (v17328 - v17338)
  t461 = (v17364 * v17372)
  t462 = (v17354 + v17374)
  t463 = (v17356 - v17374)
  t464 = (v17374 + v17338)
  t465 = -(v17416)
  t466 = (v17432 + v17408)
  t467 = concat(extract<63:8>(v17408), 0x7f)
  t468 = concat(extract<63:8>(v17408), 0x80)
  t469 = (v17468 - v17466)
  t470 = (v16670 - v17529)
  t471 = (v17521 + v17531)
  t472 = (v17551 + v17531)
  t473 = (v17571 + v17569)
  t474 = (v17573 * v17372)
  t475 = (v17585 + v17531)
  t476 = (v17595 - v17581)
  t477 = (v17613 + v17611)
  t478 = (v17531 + v14901)
  t479 = (v17637 - v17581)
  t480 = (v17661 + v17653)
  t481 = (v17673 + v17529)
  t482 = (v17689 + v17581)
  t483 = (v17713 + v17705)
  t484 = (v17766 * v17372)
  t485 = (v17760 - v17774)
  t486 = (v17778 + v17784)
  t487 = (v17814 + v17804)
  t488 = (v17804 - v17824)
  t489 = (v17838 + v17836)
  t490 = (v17852 + v17774)
  t491 = (v17868 + v17824)
  t492 = (v17892 + v17884)
  t493 = (v17894 + v14965)
  t494 = (v18088 * v18086)
  t495 = (v18094 >> 0x20)
  t496 = (v18103 >> 0x3c)
  t497 = (v18112 >> (zext<64>(extract<7:0>(v18105)) & 0x3f))
  t498 = (v18114 ^ v18090)
  t499 = (v18129 * v18086)
  t500 = (v18136 ^ v18084)
  t501 = (v18096 >> (zext<64>(extract<7:0>(v18105)) & 0x3f))
  t502 = (v18147 ^ v18090)
  t503 = (v18154 * v18086)
  t504 = (v18161 ^ v18084)
  t505 = (v18172 * v18165)
  t506 = (v18178 ^ v18174)
  t507 = (v18204 * v18140)
  t508 = -(v18206)
  t509 = (v18237 * v18165)
  t510 = (v18243 ^ v18239)
  t511 = (v18252 * v18140)
  t512 = -(v18254)
  t513 = (v18180 + v17994)
  t514 = (v18289 * v18165)
  t515 = (v18295 ^ v18291)
  t516 = concat(extract<63:8>(v18304), 0x0)
  t517 = concat(extract<63:8>(v18304), 0x8)
  t518 = extract<63:56>(v2048)
  t519 = extract<55:48>(v2048)
  t520 = extract<47:40>(v2048)
  t521 = extract<39:32>(v2048)
  t522 = extract<31:24>(v2048)
  t523 = extract<23:16>(v2048)
  t524 = extract<15:8>(v2048)
  t525 = extract<63:56>(v2050)
  t526 = extract<55:48>(v2050)
  t527 = extract<47:40>(v2050)
  t528 = extract<39:32>(v2050)
  t529 = extract<31:24>(v2050)
  t530 = extract<23:16>(v2050)
  t531 = extract<15:8>(v2050)
  t532 = extract<63:56>(v2054)
  t533 = extract<55:48>(v2054)
  t534 = extract<47:40>(v2054)
  t535 = extract<39:32>(v2054)
  t536 = extract<31:24>(v2054)
  t537 = extract<23:16>(v2054)
  t538 = extract<15:8>(v2054)
  t539 = extract<63:56>(v2058)
  t540 = extract<55:48>(v2058)
  t541 = extract<47:40>(v2058)
  t542 = extract<39:32>(v2058)
  t543 = extract<31:24>(v2058)
  t544 = extract<23:16>(v2058)
  t545 = extract<15:8>(v2058)
  t546 = extract<63:56>(v2056)
  t547 = extract<55:48>(v2056)
  t548 = extract<47:40>(v2056)
  t549 = extract<39:32>(v2056)
  t550 = extract<31:24>(v2056)
  t551 = extract<23:16>(v2056)
  t552 = extract<15:8>(v2056)
  t553 = extract<63:56>(v2051)
  t554 = extract<55:48>(v2051)
  t555 = extract<47:40>(v2051)
  t556 = extract<39:32>(v2051)
  t557 = extract<31:24>(v2051)
  t558 = extract<23:16>(v2051)
  t559 = extract<15:8>(v2051)
  t560 = extract<63:56>(v2053)
  t561 = extract<55:48>(v2053)
  t562 = extract<47:40>(v2053)
  t563 = extract<39:32>(v2053)
  t564 = extract<31:24>(v2053)
  t565 = extract<23:16>(v2053)
  t566 = extract<15:8>(v2053)
  t567 = extract<63:56>(v2055)
  t568 = extract<55:48>(v2055)
  t569 = extract<47:40>(v2055)
  t570 = extract<39:32>(v2055)
  t571 = extract<31:24>(v2055)
  t572 = extract<23:16>(v2055)
  t573 = extract<15:8>(v2055)
  t574 = extract<63:56>(v2057)
  t575 = extract<55:48>(v2057)
  t576 = extract<47:40>(v2057)
  t577 = extract<39:32>(v2057)
  t578 = extract<31:24>(v2057)
  t579 = extract<23:16>(v2057)
  t580 = extract<15:8>(v2057)
  t581 = extract<63:56>(v2403)
  t582 = extract<55:48>(v2403)
  t583 = extract<47:40>(v2403)
  t584 = extract<39:32>(v2403)
  t585 = extract<31:24>(v2403)
  t586 = extract<23:16>(v2403)
  t587 = extract<15:8>(v2403)
  t588 = extract<63:56>(v2059)
  t589 = extract<55:48>(v2059)
  t590 = extract<47:40>(v2059)
  t591 = extract<39:32>(v2059)
  t592 = extract<31:24>(v2059)
  t593 = extract<23:16>(v2059)
  t594 = extract<15:8>(v2059)
  t595 = extract<63:56>(v2049)
  t596 = extract<55:48>(v2049)
  t597 = extract<47:40>(v2049)
  t598 = extract<39:32>(v2049)
  t599 = extract<31:24>(v2049)
  t600 = extract<23:16>(v2049)
  t601 = extract<15:8>(v2049)
  t602 = extract<63:56>(v2871)
  t603 = extract<55:48>(v2871)
  t604 = extract<47:40>(v2871)
  t605 = extract<39:32>(v2871)
  t606 = extract<31:24>(v2871)
  t607 = extract<23:16>(v2871)
  t608 = extract<15:8>(v2871)
  t609 = extract<63:56>(v3013)
  t610 = extract<55:48>(v3013)
  t611 = extract<47:40>(v3013)
  t612 = extract<39:32>(v3013)
  t613 = extract<31:24>(v3013)
  t614 = extract<23:16>(v3013)
  t615 = extract<15:8>(v3013)
  t616 = extract<63:56>(v3045)
  t617 = extract<55:48>(v3045)
  t618 = extract<47:40>(v3045)
  t619 = extract<39:32>(v3045)
  t620 = extract<31:24>(v3045)
  t621 = extract<23:16>(v3045)
  t622 = extract<15:8>(v3045)
  t623 = extract<63:56>(v3058)
  t624 = extract<55:48>(v3058)
  t625 = extract<47:40>(v3058)
  t626 = extract<39:32>(v3058)
  t627 = extract<31:24>(v3058)
  t628 = extract<23:16>(v3058)
  t629 = extract<15:8>(v3058)
  t630 = extract<63:56>(v3084)
  t631 = extract<55:48>(v3084)
  t632 = extract<47:40>(v3084)
  t633 = extract<39:32>(v3084)
  t634 = extract<31:24>(v3084)
  t635 = extract<23:16>(v3084)
  t636 = extract<15:8>(v3084)
  t637 = extract<63:56>(v3097)
  t638 = extract<55:48>(v3097)
  t639 = extract<47:40>(v3097)
  t640 = extract<39:32>(v3097)
  t641 = extract<31:24>(v3097)
  t642 = extract<23:16>(v3097)
  t643 = extract<15:8>(v3097)
  t644 = extract<63:56>(v3136)
  t645 = extract<55:48>(v3136)
  t646 = extract<47:40>(v3136)
  t647 = extract<39:32>(v3136)
  t648 = extract<31:24>(v3136)
  t649 = extract<23:16>(v3136)
  t650 = extract<15:8>(v3136)
  t651 = extract<63:56>(v3149)
  t652 = extract<55:48>(v3149)
  t653 = extract<47:40>(v3149)
  t654 = extract<39:32>(v3149)
  t655 = extract<31:24>(v3149)
  t656 = extract<23:16>(v3149)
  t657 = extract<15:8>(v3149)
  t658 = extract<63:56>(v3175)
  t659 = extract<55:48>(v3175)
  t660 = extract<47:40>(v3175)
  t661 = extract<39:32>(v3175)
  t662 = extract<31:24>(v3175)
  t663 = extract<23:16>(v3175)
  t664 = extract<15:8>(v3175)
  t665 = extract<63:56>(v3201)
  t666 = extract<55:48>(v3201)
  t667 = extract<47:40>(v3201)
  t668 = extract<39:32>(v3201)
  t669 = extract<31:24>(v3201)
  t670 = extract<23:16>(v3201)
  t671 = extract<15:8>(v3201)
  t672 = extract<63:56>(v3214)
  t673 = extract<55:48>(v3214)
  t674 = extract<47:40>(v3214)
  t675 = extract<39:32>(v3214)
  t676 = extract<31:24>(v3214)
  t677 = extract<23:16>(v3214)
  t678 = extract<15:8>(v3214)
  t679 = extract<63:56>(v3291)
  t680 = extract<55:48>(v3291)
  t681 = extract<47:40>(v3291)
  t682 = extract<39:32>(v3291)
  t683 = extract<31:24>(v3291)
  t684 = extract<23:16>(v3291)
  t685 = extract<15:8>(v3291)
  t686 = extract<63:56>(v3353)
  t687 = extract<55:48>(v3353)
  t688 = extract<47:40>(v3353)
  t689 = extract<39:32>(v3353)
  t690 = extract<31:24>(v3353)
  t691 = extract<23:16>(v3353)
  t692 = extract<15:8>(v3353)
  t693 = (v3381 - v3372)
  t694 = (extract<31:0>(v3400) + zext<?>(v3409))
  t695 = extract<31:0>(v3291)
  t696 = extract<63:56>(v4089)
  t697 = extract<55:48>(v4089)
  t698 = extract<47:40>(v4089)
  t699 = extract<39:32>(v4089)
  t700 = extract<31:24>(v4089)
  t701 = extract<23:16>(v4089)
  t702 = extract<15:8>(v4089)
  t703 = (v4084 - extract<31:0>(v4089))
  t704 = extract<31:0>(v4089)
  t705 = extract<31:0>(v4265)
  t706 = (v4267 & 0x7fffff)
  t707 = extract<31:0>((0x30 + v4265))
  t708 = (v4278 & 0x7fffff)
  t709 = extract<31:0>(v4293)
  t710 = (v4300 & 0x7fffff)
  t711 = (v4281 - v4270)
  t712 = (extract<31:0>(v4293) + zext<?>(v4313))
  t713 = (v4319 & 0x7fffff)
  t714 = (v4344 - v4303)
  t715 = (extract<31:0>(v4354) + zext<?>(v4363))
  t716 = extract<63:56>(v5185)
  t717 = extract<55:48>(v5185)
  t718 = extract<47:40>(v5185)
  t719 = extract<39:32>(v5185)
  t720 = extract<31:24>(v5185)
  t721 = extract<23:16>(v5185)
  t722 = extract<15:8>(v5185)
  t723 = extract<63:56>(v5292)
  t724 = extract<55:48>(v5292)
  t725 = extract<47:40>(v5292)
  t726 = extract<39:32>(v5292)
  t727 = extract<31:24>(v5292)
  t728 = extract<23:16>(v5292)
  t729 = extract<15:8>(v5292)
  t730 = extract<63:56>(v5385)
  t731 = extract<55:48>(v5385)
  t732 = extract<47:40>(v5385)
  t733 = extract<39:32>(v5385)
  t734 = extract<31:24>(v5385)
  t735 = extract<23:16>(v5385)
  t736 = extract<15:8>(v5385)
  t737 = extract<31:0>(v6516)
  t738 = (v6518 & 0x7fffff)
  t739 = extract<31:0>((v6516 + v6531))
  t740 = (v6533 & 0x7fffff)
  t741 = extract<31:0>(v6546)
  t742 = (v6553 & 0x7fffff)
  t743 = (v6523 - v6536)
  t744 = (extract<31:0>(v6568) + extract<31:0>(v6590))
  t745 = (extract<31:0>(v6546) + v6592)
  t746 = (0x7fffff & v6601)
  t747 = (extract<31:0>(v6641) + extract<31:0>(v6632))
  t748 = (v6556 - v6610)
  t749 = (v6592 & 0x7fffff)
  t750 = (extract<31:0>(v6688) & extract<31:0>(v6590))
  t751 = (v6690 | extract<31:0>(v6672))
  t752 = (v6698 + v6648)
  t753 = (extract<31:0>(v3175) * 0xb77852f9)
  t754 = extract<63:56>(v6508)
  t755 = extract<55:48>(v6508)
  t756 = extract<47:40>(v6508)
  t757 = extract<39:32>(v6508)
  t758 = extract<31:24>(v6508)
  t759 = extract<23:16>(v6508)
  t760 = extract<15:8>(v6508)
  t761 = extract<63:56>(v6808)
  t762 = extract<55:48>(v6808)
  t763 = extract<47:40>(v6808)
  t764 = extract<39:32>(v6808)
  t765 = extract<31:24>(v6808)
  t766 = extract<23:16>(v6808)
  t767 = extract<15:8>(v6808)
  t768 = (0x1 | ((v6985 == 0) ? 0x1 : 0x0))
  t769 = zext<?>(v7046)
  t770 = (0x1 & v7047)
  t771 = extract<63:56>(v7074)
  t772 = extract<55:48>(v7074)
  t773 = extract<47:40>(v7074)
  t774 = extract<39:32>(v7074)
  t775 = extract<31:24>(v7050)
  t776 = extract<23:16>(v7050)
  t777 = extract<15:8>(v7050)
  t778 = extract<63:56>(v7102)
  t779 = extract<55:48>(v7102)
  t780 = extract<47:40>(v7102)
  t781 = extract<39:32>(v7102)
  t782 = extract<31:24>(v7102)
  t783 = extract<23:16>(v7102)
  t784 = extract<15:8>(v7102)
  t785 = extract<63:56>(v7250)
  t786 = extract<55:48>(v7250)
  t787 = extract<47:40>(v7250)
  t788 = extract<39:32>(v7250)
  t789 = extract<31:24>(v7250)
  t790 = extract<23:16>(v7250)
  t791 = extract<15:8>(v7250)
  t792 = extract<63:56>(v7290)
  t793 = extract<55:48>(v7290)
  t794 = extract<47:40>(v7290)
  t795 = extract<39:32>(v7290)
  t796 = extract<31:24>(v7290)
  t797 = extract<23:16>(v7290)
  t798 = extract<15:8>(v7290)
  t799 = (extract<31:0>(v7204) * 0xe49e78ef)
  t800 = extract<63:56>(v7686)
  t801 = extract<55:48>(v7686)
  t802 = extract<47:40>(v7686)
  t803 = extract<39:32>(v7686)
  t804 = extract<31:24>(v7686)
  t805 = extract<23:16>(v7686)
  t806 = extract<15:8>(v7686)
  t807 = extract<63:56>(v7715)
  t808 = extract<55:48>(v7715)
  t809 = extract<47:40>(v7715)
  t810 = extract<39:32>(v7715)
  t811 = extract<31:24>(v7715)
  t812 = extract<23:16>(v7715)
  t813 = extract<15:8>(v7715)
  t814 = (extract<31:0>(v8029) * 0x5a246ff5)
  t815 = extract<63:56>(v8159)
  t816 = extract<55:48>(v8159)
  t817 = extract<47:40>(v8159)
  t818 = extract<39:32>(v8159)
  t819 = extract<31:24>(v8159)
  t820 = extract<23:16>(v8159)
  t821 = extract<15:8>(v8159)
  t822 = extract<63:56>(v8284)
  t823 = extract<55:48>(v8284)
  t824 = extract<47:40>(v8284)
  t825 = extract<39:32>(v8284)
  t826 = extract<31:24>(v8284)
  t827 = extract<23:16>(v8284)
  t828 = extract<15:8>(v8284)
  t829 = extract<63:56>(v8397)
  t830 = extract<55:48>(v8397)
  t831 = extract<47:40>(v8397)
  t832 = extract<39:32>(v8397)
  t833 = extract<31:24>(v8397)
  t834 = extract<23:16>(v8397)
  t835 = extract<15:8>(v8397)
  t836 = extract<63:56>(v8432)
  t837 = extract<55:48>(v8432)
  t838 = extract<47:40>(v8432)
  t839 = extract<39:32>(v8432)
  t840 = extract<31:24>(v8432)
  t841 = extract<23:16>(v8432)
  t842 = extract<15:8>(v8432)
  t843 = extract<63:56>(v8776)
  t844 = extract<55:48>(v8776)
  t845 = extract<47:40>(v8776)
  t846 = extract<39:32>(v8776)
  t847 = extract<31:24>(v8776)
  t848 = extract<23:16>(v8776)
  t849 = extract<15:8>(v8776)
  t850 = extract<31:0>((v11186 + v11171))
  t851 = (v11188 & 0xffffff)
  t852 = extract<63:56>(v11186)
  t853 = extract<55:48>(v11186)
  t854 = extract<47:40>(v11186)
  t855 = extract<39:32>(v11186)
  t856 = extract<31:24>(v11186)
  t857 = extract<23:16>(v11186)
  t858 = extract<15:8>(v11186)
  t859 = (0xc26400 - v11191)
  t860 = (extract<31:0>(v11214) + extract<31:0>(v11256))
  t861 = extract<31:0>((v11259 + v11234))
  t862 = (v11267 & 0xffffff)
  t863 = (0xd9 - v11288)
  t864 = extract<63:56>(v11331)
  t865 = extract<55:48>(v11331)
  t866 = extract<47:40>(v11331)
  t867 = extract<39:32>(v11331)
  t868 = extract<31:24>(v11331)
  t869 = extract<23:16>(v11331)
  t870 = extract<15:8>(v11331)
  t871 = extract<63:56>(v11344)
  t872 = extract<55:48>(v11344)
  t873 = extract<47:40>(v11344)
  t874 = extract<39:32>(v11344)
  t875 = extract<31:24>(v11344)
  t876 = extract<23:16>(v11344)
  t877 = extract<15:8>(v11344)
  t878 = extract<63:56>(v11370)
  t879 = extract<55:48>(v11370)
  t880 = extract<47:40>(v11370)
  t881 = extract<39:32>(v11370)
  t882 = extract<31:24>(v11370)
  t883 = extract<23:16>(v11370)
  t884 = extract<15:8>(v11370)
  t885 = extract<63:56>(v11383)
  t886 = extract<55:48>(v11383)
  t887 = extract<47:40>(v11383)
  t888 = extract<39:32>(v11383)
  t889 = extract<31:24>(v11383)
  t890 = extract<23:16>(v11383)
  t891 = extract<15:8>(v11383)
  t892 = extract<63:56>(v11396)
  t893 = extract<55:48>(v11396)
  t894 = extract<47:40>(v11396)
  t895 = extract<39:32>(v11396)
  t896 = extract<31:24>(v11396)
  t897 = extract<23:16>(v11396)
  t898 = extract<15:8>(v11396)
  t899 = extract<63:56>(v11409)
  t900 = extract<55:48>(v11409)
  t901 = extract<47:40>(v11409)
  t902 = extract<39:32>(v11409)
  t903 = extract<31:24>(v11409)
  t904 = extract<23:16>(v11409)
  t905 = extract<15:8>(v11409)
  t906 = (v11258 & 0xffffff)
  t907 = (extract<31:0>(v11451) & extract<31:0>(v11256))
  t908 = (v11453 | extract<31:0>(v11435))
  t909 = (v11461 + extract<31:0>(v11296))
  t910 = extract<31:0>(v12217)
  t911 = (v12221 & 0xffffff)
  t912 = extract<31:0>((0x8 + v12217))
  t913 = (v12234 & 0xffffff)
  t914 = extract<31:0>(v12247)
  t915 = (v12254 & 0xffffff)
  t916 = (v12237 - v12226)
  t917 = (extract<31:0>(v12247) + zext<?>(v12267))
  t918 = (v12273 & 0xffffff)
  t919 = (v12298 - v12257)
  t920 = (extract<15:0>(v12306) + zext<?>(v12315))
  t921 = zext<?>(v12329)
  t922 = extract<63:56>(v13182)
  t923 = extract<55:48>(v13182)
  t924 = extract<47:40>(v13182)
  t925 = extract<39:32>(v13182)
  t926 = extract<31:24>(v13182)
  t927 = extract<23:16>(v13182)
  t928 = extract<15:8>(v13182)
  t929 = extract<63:56>(v13504)
  t930 = extract<55:48>(v13504)
  t931 = extract<47:40>(v13504)
  t932 = extract<39:32>(v13504)
  t933 = extract<31:24>(v13504)
  t934 = extract<23:16>(v13504)
  t935 = extract<15:8>(v13504)
  t936 = extract<63:56>(v13572)
  t937 = extract<55:48>(v13572)
  t938 = extract<47:40>(v13572)
  t939 = extract<39:32>(v13572)
  t940 = extract<31:24>(v13572)
  t941 = extract<23:16>(v13572)
  t942 = extract<15:8>(v13572)
  t943 = extract<63:56>(v13663)
  t944 = extract<55:48>(v13663)
  t945 = extract<47:40>(v13663)
  t946 = extract<39:32>(v13663)
  t947 = extract<31:24>(v13663)
  t948 = extract<23:16>(v13663)
  t949 = extract<15:8>(v13663)
  t950 = (extract<31:0>(v13683) & extract<31:0>(v13590))
  t951 = extract<63:56>(v13788)
  t952 = extract<55:48>(v13788)
  t953 = extract<47:40>(v13788)
  t954 = extract<39:32>(v13788)
  t955 = extract<31:24>(v13788)
  t956 = extract<23:16>(v13788)
  t957 = extract<15:8>(v13788)
  t958 = (0x1 & v13685)
  t959 = extract<63:56>(v13842)
  t960 = extract<55:48>(v13842)
  t961 = extract<47:40>(v13842)
  t962 = extract<39:32>(v13842)
  t963 = extract<31:24>(v13841)
  t964 = extract<23:16>(v13841)
  t965 = extract<15:8>(v13841)
  t966 = (v14211 - v14218)
  t967 = (extract<31:0>(v14237) & extract<31:0>(v14158))
  t968 = extract<63:56>(v14278)
  t969 = extract<55:48>(v14278)
  t970 = extract<47:40>(v14278)
  t971 = extract<39:32>(v14278)
  t972 = extract<31:24>(v14277)
  t973 = extract<23:16>(v14277)
  t974 = extract<15:8>(v14277)
  t975 = extract<63:56>(v14307)
  t976 = extract<55:48>(v14307)
  t977 = extract<47:40>(v14307)
  t978 = extract<39:32>(v14307)
  t979 = extract<31:24>(v14307)
  t980 = extract<23:16>(v14307)
  t981 = extract<15:8>(v14307)
  t982 = extract<63:56>(v14400)
  t983 = extract<55:48>(v14400)
  t984 = extract<47:40>(v14400)
  t985 = extract<39:32>(v14400)
  t986 = extract<31:24>(v14400)
  t987 = extract<23:16>(v14400)
  t988 = extract<15:8>(v14400)
  t989 = extract<63:56>(v14702)
  t990 = extract<55:48>(v14702)
  t991 = extract<47:40>(v14702)
  t992 = extract<39:32>(v14702)
  t993 = extract<31:24>(v14702)
  t994 = extract<23:16>(v14702)
  t995 = extract<15:8>(v14702)
  t996 = extract<63:56>(v14965)
  t997 = extract<55:48>(v14965)
  t998 = extract<47:40>(v14965)
  t999 = extract<39:32>(v14965)
  t1000 = extract<31:24>(v14965)
  t1001 = extract<23:16>(v14965)
  t1002 = extract<15:8>(v14965)
  t1003 = extract<63:56>((v13663 | v15021))
  t1004 = extract<55:48>((v13663 | v15021))
  t1005 = extract<47:40>((v13663 | v15021))
  t1006 = extract<39:32>((v13663 | v15021))
  t1007 = extract<31:24>((v13663 | v15021))
  t1008 = extract<23:16>((v13663 | v15021))
  t1009 = extract<15:8>((v13663 | v15021))
  t1010 = (v13663 | v15021)
  t1011 = extract<63:56>(v15546)
  t1012 = extract<55:48>(v15546)
  t1013 = extract<47:40>(v15546)
  t1014 = extract<39:32>(v15546)
  t1015 = extract<31:24>(v15546)
  t1016 = extract<23:16>(v15546)
  t1017 = extract<15:8>(v15546)
  t1018 = extract<63:56>(v16212)
  t1019 = extract<55:48>(v16212)
  t1020 = extract<47:40>(v16212)
  t1021 = extract<39:32>(v16212)
  t1022 = (extract<31:0>(v16307) & v14277)
  t1023 = extract<63:56>(v16496)
  t1024 = extract<55:48>(v16496)
  t1025 = extract<47:40>(v16496)
  t1026 = extract<39:32>(v16496)
  t1027 = extract<31:24>(v16496)
  t1028 = extract<23:16>(v16496)
  t1029 = extract<15:8>(v16496)
  t1030 = extract<63:56>(v16509)
  t1031 = extract<55:48>(v16509)
  t1032 = extract<47:40>(v16509)
  t1033 = extract<39:32>(v16509)
  t1034 = extract<31:24>(v16509)
  t1035 = extract<23:16>(v16509)
  t1036 = extract<15:8>(v16509)
  t1037 = extract<63:56>(v15823)
  t1038 = extract<55:48>(v15823)
  t1039 = extract<47:40>(v15823)
  t1040 = extract<39:32>(v15823)
  t1041 = extract<31:24>(v15823)
  t1042 = extract<23:16>(v15823)
  t1043 = extract<15:8>(v15823)
  t1044 = extract<63:56>(v16052)
  t1045 = extract<55:48>(v16052)
  t1046 = extract<47:40>(v16052)
  t1047 = extract<39:32>(v16052)
  t1048 = extract<31:24>(v16052)
  t1049 = extract<23:16>(v16052)
  t1050 = extract<15:8>(v16052)
  t1051 = extract<63:56>(v16264)
  t1052 = extract<55:48>(v16264)
  t1053 = extract<47:40>(v16264)
  t1054 = extract<39:32>(v16264)
  t1055 = extract<31:24>(v16264)
  t1056 = extract<23:16>(v16264)
  t1057 = extract<15:8>(v16264)
  t1058 = extract<63:56>(v16328)
  t1059 = extract<55:48>(v16328)
  t1060 = extract<47:40>(v16328)
  t1061 = extract<39:32>(v16328)
  t1062 = extract<31:24>(v16328)
  t1063 = extract<23:16>(v16328)
  t1064 = extract<15:8>(v16328)
  t1065 = extract<63:56>(v16592)
  t1066 = extract<55:48>(v16592)
  t1067 = extract<47:40>(v16592)
  t1068 = extract<39:32>(v16592)
  t1069 = extract<31:24>(v16592)
  t1070 = extract<23:16>(v16592)
  t1071 = extract<15:8>(v16592)
  t1072 = extract<63:56>(v16749)
  t1073 = extract<55:48>(v16749)
  t1074 = extract<47:40>(v16749)
  t1075 = extract<39:32>(v16749)
  t1076 = extract<63:56>(v16769)
  t1077 = extract<55:48>(v16769)
  t1078 = extract<47:40>(v16769)
  t1079 = extract<39:32>(v16769)
  t1080 = extract<31:24>(v16769)
  t1081 = extract<23:16>(v16769)
  t1082 = extract<15:8>(v16769)
  t1083 = extract<63:56>(v16820)
  t1084 = extract<55:48>(v16820)
  t1085 = extract<47:40>(v16820)
  t1086 = extract<39:32>(v16820)
  t1087 = extract<31:24>(v16820)
  t1088 = extract<23:16>(v16820)
  t1089 = extract<15:8>(v16820)
  t1090 = extract<63:56>(v16861)
  t1091 = extract<55:48>(v16861)
  t1092 = extract<47:40>(v16861)
  t1093 = extract<39:32>(v16861)
  t1094 = extract<31:24>(v16861)
  t1095 = extract<23:16>(v16861)
  t1096 = extract<15:8>(v16861)
  t1097 = extract<63:56>(v17024)
  t1098 = extract<55:48>(v17024)
  t1099 = extract<47:40>(v17024)
  t1100 = extract<39:32>(v17024)
  t1101 = extract<31:24>(v17024)
  t1102 = extract<23:16>(v17024)
  t1103 = extract<15:8>(v17024)
  t1104 = extract<63:56>(v17206)
  t1105 = extract<55:48>(v17206)
  t1106 = extract<47:40>(v17206)
  t1107 = extract<39:32>(v17206)
  t1108 = extract<31:24>(v17206)
  t1109 = extract<23:16>(v17206)
  t1110 = extract<15:8>(v17206)
  t1111 = extract<63:56>(v17265)
  t1112 = extract<55:48>(v17265)
  t1113 = extract<47:40>(v17265)
  t1114 = extract<39:32>(v17265)
  t1115 = extract<31:24>(v17265)
  t1116 = extract<23:16>(v17265)
  t1117 = extract<15:8>(v17265)
  t1118 = extract<63:56>(v17436)
  t1119 = extract<55:48>(v17436)
  t1120 = extract<47:40>(v17436)
  t1121 = extract<39:32>(v17436)
  t1122 = extract<31:24>(v17436)
  t1123 = extract<23:16>(v17436)
  t1124 = extract<15:8>(v17436)
  t1125 = extract<63:56>(v17727)
  t1126 = extract<55:48>(v17727)
  t1127 = extract<47:40>(v17727)
  t1128 = extract<39:32>(v17727)
  t1129 = extract<31:24>(v17727)
  t1130 = extract<23:16>(v17727)
  t1131 = extract<15:8>(v17727)
  t1132 = extract<63:56>(v17974)
  t1133 = extract<55:48>(v17974)
  t1134 = extract<47:40>(v17974)
  t1135 = extract<39:32>(v17974)
  t1136 = extract<31:24>(v17974)
  t1137 = extract<23:16>(v17974)
  t1138 = extract<15:8>(v17974)
  t1139 = extract<63:56>(v17950)
  t1140 = extract<55:48>(v17950)
  t1141 = extract<47:40>(v17950)
  t1142 = extract<39:32>(v17950)
  t1143 = extract<31:24>(v17950)
  t1144 = extract<23:16>(v17950)
  t1145 = extract<15:8>(v17950)
  t1146 = extract<63:56>(v17958)
  t1147 = extract<55:48>(v17958)
  t1148 = extract<47:40>(v17958)
  t1149 = extract<39:32>(v17958)
  t1150 = extract<31:24>(v17958)
  t1151 = extract<23:16>(v17958)
  t1152 = extract<15:8>(v17958)
  t1153 = extract<63:56>(v17990)
  t1154 = extract<55:48>(v17990)
  t1155 = extract<47:40>(v17990)
  t1156 = extract<39:32>(v17990)
  t1157 = extract<31:24>(v17990)
  t1158 = extract<23:16>(v17990)
  t1159 = extract<15:8>(v17990)
  t1160 = extract<63:56>(v17988)
  t1161 = extract<55:48>(v17988)
  t1162 = extract<47:40>(v17988)
  t1163 = extract<39:32>(v17988)
  t1164 = extract<31:24>(v17988)
  t1165 = extract<23:16>(v17988)
  t1166 = extract<15:8>(v17988)
  t1167 = extract<63:56>(-(v18245))
  t1168 = extract<55:48>(-(v18245))
  t1169 = extract<47:40>(-(v18245))
  t1170 = extract<39:32>(-(v18245))
  t1171 = extract<31:24>(-(v18245))
  t1172 = extract<23:16>(-(v18245))
  t1173 = extract<15:8>(-(v18245))
  t1174 = -(v18245)
  t1175 = (v18304 - 0x40)
  t1176 = (v18304 - 0x320)
  t1177 = extract<63:56>(v18285)
  t1178 = extract<55:48>(v18285)
  t1179 = extract<47:40>(v18285)
  t1180 = extract<39:32>(v18285)
  t1181 = extract<31:24>(v18285)
  t1182 = extract<23:16>(v18285)
  t1183 = extract<15:8>(v18285)
  t1184 = extract<63:56>(v18304)
  t1185 = extract<55:48>(v18304)
  t1186 = extract<47:40>(v18304)
  t1187 = extract<39:32>(v18304)
  t1188 = extract<31:24>(v18304)
  t1189 = extract<23:16>(v18304)
  t1190 = extract<15:8>(v18304)
  t1191 = extract<63:56>(v18312)
  t1192 = extract<55:48>(v18312)
  t1193 = extract<47:40>(v18312)
  t1194 = extract<39:32>(v18312)
  t1195 = extract<31:24>(v18312)
  t1196 = extract<23:16>(v18312)
  t1197 = extract<15:8>(v18312)
  t1198 = extract<63:56>(v18333)
  t1199 = extract<55:48>(v18333)
  t1200 = extract<47:40>(v18333)
  t1201 = extract<39:32>(v18333)
  t1202 = extract<31:24>(v18333)
  t1203 = extract<23:16>(v18333)
  t1204 = extract<15:8>(v18333)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142438831: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14189c91a: mov rbp, rsp
    rbp = v2770;

    // 0x14189c924: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14189c92c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14189c948: mov rbx, rax
    rbx = v2805;

    // 0x14189c94b: mov r13, rax
    r13 = v2805;

    // 0x14189c951: mov rdx, rbx
    rdx = v2811;

    // 0x14189c977: mov r9, rdi
    r9 = v2856;

    // 0x14189c97e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14189c9bd: mov rsi, r12
    rsi = v2673;

    // 0x14189c9c0: mov r12, r8
    r12 = v2931;

    // 0x14189c9c3: or r12, r9
    r12 = v2946;

    // 0x14189c9c6: imul rax, r12
    rax = v2831;

    // 0x14189c9f4: mov rax, rdi
    rax = v2871;

    // 0x14189c9f7: imul rax, r8
    rax = t1;

    // 0x14189ca02: add rax, qword ptr [rsi + 0xe8]
    rax = t2;

    // 0x14189ca10: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x14189ca1a: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x14189ca22: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x14189ca32: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x14189ca3a: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x14189ca48: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x14189ca56: mov rax, qword ptr [rsi + 0xf0]
    rax = v2406;

    // 0x14189ca64: mov rax, qword ptr [rsi + 0xf8]
    rax = v2053;

    // 0x14189ca72: mov r8, qword ptr [rsi + 0x100]
    r8 = v2055;

    // 0x14189ca8e: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x14189caa4: mov rdi, qword ptr [rsi + 0x150]
    rdi = v2403;

    // 0x14189cab2: mov rax, qword ptr [rsi + 0x170]
    rax = v2049;

    // 0x14189cadb: mov rcx, rbx
    rcx = v2811;

    // 0x14189caee: imul rdx, r12
    rdx = v3261;

    // 0x14189cb02: imul rdx, r8
    rdx = t3;

    // 0x14189cb3f: imul rsi, rdi
    rsi = t4;

    // 0x14189cb51: mov rcx, rsi
    rcx = v3353;

    // 0x14189cb54: and rcx, rax
    rcx = t5;

    // 0x14189cb57: lea r11, [rsi + 0xc]
    r11 = t6;

    // 0x14189cb5b: and r11, rax
    r11 = t7;

    // 0x14189cb65: mov r15, rax
    r15 = v3388;

    // 0x14189cb6b: shr rsi, 0x28
    rsi = t8;

    // 0x14189cb72: adc esi, 0
    rsi = t9;

    // 0x14189cb75: shl rsi, 0x28
    rsi = t10;

    // 0x14189cb79: sub r11, rax
    r11 = t11;

    // 0x14189cb97: mov rdi, r9
    rdi = v3445;

    // 0x14189cba1: mov rcx, rdi
    rcx = v3458;

    // 0x14189cba8: mov rax, rdi
    rax = v3458;

    // 0x14189cbaf: shr rax, cl
    rax = v3473;

    // 0x14189cbb2: add r11, rsi
    r11 = t12;

    // 0x14189cbc6: mov rdi, r9
    rdi = v3445;

    // 0x14189cbd0: mov rcx, rdi
    rcx = v3517;

    // 0x14189cbd7: mov rdx, rdi
    rdx = v3517;

    // 0x14189cc02: mov r8, r9
    r8 = v3445;

    // 0x14189cc0c: mov rcx, r8
    rcx = v3584;

    // 0x14189cc13: mov rdi, r8
    rdi = v3584;

    // 0x14189cc45: mov rcx, r9
    rcx = v3649;

    // 0x14189cc4c: mov r8, r9
    r8 = v3649;

    // 0x14189ccea: imul r11, rax
    r11 = v3487;

    // 0x14189ccee: mov rdi, rax
    rdi = v3921;

    // 0x14189ccf5: add r11, r15
    r11 = t13;

    // 0x14189cd05: mov rcx, r10
    rcx = v2792;

    // 0x14189cd43: imul rsi, r12
    rsi = v4006;

    // 0x14189cd47: imul rdx, rdi
    rdx = v3979;

    // 0x14189cd5a: mov rsi, qword ptr [rbp - 8]
    rsi = v3336;

    // 0x14189cd62: add rax, rcx
    rax = v4056;

    // 0x14189cd70: mov ecx, dword ptr [r11 + r15]
    rcx = t14;

    // 0x14189cd7e: imul rdx, qword ptr [rbp - 0x50]
    rdx = t15;

    // 0x14189cd87: sub ecx, edx
    rcx = t16;

    // 0x14189cd8c: mov r9, rsi
    r9 = v4064;

    // 0x14189cd8f: add ecx, edx
    rcx = t17;

    // 0x14189cdab: mov rcx, rbx
    rcx = v2811;

    // 0x14189cdbe: imul rdx, r12
    rdx = v4158;

    // 0x14189cdd2: mov rsi, qword ptr [rcx + rax]
    rsi = t18;

    // 0x14189cdea: mov rcx, rbx
    rcx = v2811;

    // 0x14189cdfd: imul rdx, r12
    rdx = v4222;

    // 0x14189ce1b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3175;

    // 0x14189ce1f: mov eax, esi
    rax = t19;

    // 0x14189ce21: and eax, r8d
    rax = t20;

    // 0x14189ce24: lea ecx, [rsi + 0x30]
    rcx = t21;

    // 0x14189ce27: and ecx, r8d
    rcx = t22;

    // 0x14189ce2a: mov rdx, rsi
    rdx = v4265;

    // 0x14189ce2d: mov rdi, rsi
    rdi = v4265;

    // 0x14189ce30: shr rdx, 0x17
    rdx = t23;

    // 0x14189ce34: mov esi, edx
    rsi = t24;

    // 0x14189ce36: and esi, r8d
    rsi = t25;

    // 0x14189ce3b: adc edx, 0
    rdx = t26;

    // 0x14189ce3e: mov eax, edx
    rax = t26;

    // 0x14189ce40: shl rdx, 0x17
    rdx = t27;

    // 0x14189ce44: or rcx, rdx
    rcx = t28;

    // 0x14189ce47: and eax, r8d
    rax = t29;

    // 0x14189ce4a: mov rdx, rdi
    rdx = v4291;

    // 0x14189ce4d: shr rdx, 0x2e
    rdx = t30;

    // 0x14189ce53: adc edx, 0
    rdx = t31;

    // 0x14189ce56: shl rdx, 0x2e
    rdx = t32;

    // 0x14189ce64: and rcx, rax
    rcx = t33;

    // 0x14189ce67: sub rcx, r15
    rcx = t34;

    // 0x14189ce6a: add rcx, rdx
    rcx = t35;

    // 0x14189ce90: mov rdx, r14
    rdx = v2794;

    // 0x14189ce96: mov r14, qword ptr [rbp - 0x28]
    r14 = v2901;

    // 0x14189ce9e: sub r10, rcx
    r10 = v4454;

    // 0x14189ceb3: add rax, rcx
    rax = v4464;

    // 0x14189ceb6: lea rcx, [rax + rbp]
    rcx = v2782;

    // 0x14189cec8: mov r15, qword ptr [rax + rcx]
    r15 = v4188;

    // 0x14189ced9: imul rax, r12
    rax = v4524;

    // 0x14189ceed: mov r12, rdx
    r12 = v4452;

    // 0x14189cf1c: mov r13, qword ptr [rbp - 0x18]
    r13 = v3071;

    // 0x14189cf20: mov rsi, r13
    rsi = v4588;

    // 0x14189cf2a: mov rcx, rsi
    rcx = v4599;

    // 0x14189cf31: mov r10, rsi
    r10 = v4599;

    // 0x14189cf48: mov rdi, r13
    rdi = v4588;

    // 0x14189cf52: mov rcx, rdi
    rcx = v4646;

    // 0x14189cf59: mov rdx, rdi
    rdx = v4646;

    // 0x14189cf78: mov rsi, r13
    rsi = v4588;

    // 0x14189cf82: mov rcx, rsi
    rcx = v4701;

    // 0x14189cf89: mov rdi, rsi
    rdi = v4701;

    // 0x14189cfb4: mov rdi, r13
    rdi = v4588;

    // 0x14189cfbe: mov rcx, rdi
    rcx = v4768;

    // 0x14189cfc5: mov r8, rdi
    r8 = v4768;

    // 0x14189d010: mov rdi, r13
    rdi = v4588;

    // 0x14189d01a: mov rcx, rdi
    rcx = v4879;

    // 0x14189d021: mov r8, rdi
    r8 = v4879;

    // 0x14189d04c: mov rdx, rax
    rdx = v4940;

    // 0x14189d060: mov rdi, r15
    rdi = v4520;

    // 0x14189d063: xor rdi, rax
    rdi = t36;

    // 0x14189d066: imul rdi, rax
    rdi = t37;

    // 0x14189d06a: mov rcx, rdi
    rcx = v4971;

    // 0x14189d06d: shr rcx, 0x3c
    rcx = t38;

    // 0x14189d071: mov rsi, rdi
    rsi = v4971;

    // 0x14189d074: shr rsi, 0x20
    rsi = t39;

    // 0x14189d078: shr rsi, cl
    rsi = t40;

    // 0x14189d07b: xor rsi, rdi
    rsi = t41;

    // 0x14189d088: mov r8, r15
    r8 = v4520;

    // 0x14189d08b: xor r8, rdi
    r8 = t42;

    // 0x14189d08e: imul r8, rdi
    r8 = t43;

    // 0x14189d092: mov rcx, r8
    rcx = v5018;

    // 0x14189d095: shr rcx, 0x3c
    rcx = t44;

    // 0x14189d099: mov r10, r8
    r10 = v5018;

    // 0x14189d09c: shr r10, 0x20
    r10 = t45;

    // 0x14189d0a0: shr r10, cl
    r10 = t46;

    // 0x14189d0a3: imul rsi, rax
    rsi = t47;

    // 0x14189d0a7: xor r10, r8
    r10 = t48;

    // 0x14189d0aa: imul r10, rdi
    r10 = t49;

    // 0x14189d0ae: xor rsi, r10
    rsi = t50;

    // 0x14189d0bb: mov rdi, r15
    rdi = v4520;

    // 0x14189d0be: xor rdi, rax
    rdi = t51;

    // 0x14189d0c1: imul rdi, rax
    rdi = t52;

    // 0x14189d0c5: mov rcx, rdi
    rcx = v5080;

    // 0x14189d0c8: shr rcx, 0x3c
    rcx = t53;

    // 0x14189d0cc: mov r8, rdi
    r8 = v5080;

    // 0x14189d0cf: shr r8, 0x20
    r8 = t54;

    // 0x14189d0d3: shr r8, cl
    r8 = t55;

    // 0x14189d0e0: xor rcx, rsi
    rcx = t56;

    // 0x14189d0e3: xor r8, rdi
    r8 = t57;

    // 0x14189d0e6: imul r8, rax
    r8 = t58;

    // 0x14189d0ea: xor r8, r10
    r8 = t59;

    // 0x14189d0f7: xor rsi, r8
    rsi = t60;

    // 0x14189d101: mov rdx, r14
    rdx = v4462;

    // 0x14189d114: sub rbx, r9
    rbx = v5171;

    // 0x14189d11b: or rsi, rcx
    rsi = t61;

    // 0x14189d125: sete al
    rax = t62;

    // 0x14189d132: mov rdi, r15
    rdi = v4520;

    // 0x14189d13c: xor rdi, rsi
    rdi = t63;

    // 0x14189d13f: imul rdi, rsi
    rdi = t64;

    // 0x14189d143: mov rcx, rdi
    rcx = v5227;

    // 0x14189d146: shr rcx, 0x3c
    rcx = t65;

    // 0x14189d14a: mov r8, rdi
    r8 = v5227;

    // 0x14189d14d: shr r8, 0x20
    r8 = t66;

    // 0x14189d151: shr r8, cl
    r8 = t67;

    // 0x14189d154: xor r8, rdi
    r8 = t68;

    // 0x14189d157: imul r8, rsi
    r8 = t69;

    // 0x14189d15b: mov rcx, r14
    rcx = v4462;

    // 0x14189d160: xor r8, r10
    r8 = t70;

    // 0x14189d16f: xor rax, r8
    rax = t71;

    // 0x14189d179: sete dl
    rdx = t72;

    // 0x14189d17c: mov r8, rdx
    r8 = v5310;

    // 0x14189d18c: mov rdi, r15
    rdi = v4520;

    // 0x14189d18f: xor rdi, rsi
    rdi = t73;

    // 0x14189d192: imul rdi, rsi
    rdi = t74;

    // 0x14189d196: mov rcx, rdi
    rcx = v5327;

    // 0x14189d199: shr rcx, 0x3c
    rcx = t75;

    // 0x14189d19d: mov rdx, rdi
    rdx = v5327;

    // 0x14189d1a0: shr rdx, 0x20
    rdx = t76;

    // 0x14189d1a4: shr rdx, cl
    rdx = t77;

    // 0x14189d1ae: xor rdx, rdi
    rdx = t78;

    // 0x14189d1b1: imul rdx, rsi
    rdx = t79;

    // 0x14189d1b5: xor rdx, r10
    rdx = t80;

    // 0x14189d1bf: add rbx, r9
    rbx = v5145;

    // 0x14189d1c2: mov rax, rdx
    rax = v5385;

    // 0x14189d1c5: sub rax, rbx
    rax = v5411;

    // 0x14189d1d2: add r9, rax
    r9 = t81;

    // 0x14189d1d9: add r9, rbx
    r9 = v5403;

    // 0x14189d1e6: mov r15, qword ptr [rbp - 0x38]
    r15 = v3188;

    // 0x14189d1ea: mov rdi, r15
    rdi = v5445;

    // 0x14189d1ed: xor rdi, rax
    rdi = v5443;

    // 0x14189d1f4: mov rcx, rdi
    rcx = v5456;

    // 0x14189d1fb: mov rsi, rdi
    rsi = v5456;

    // 0x14189d212: mov r10, r15
    r10 = v5445;

    // 0x14189d215: xor r10, r8
    r10 = v5492;

    // 0x14189d21c: mov rcx, r10
    rcx = v5503;

    // 0x14189d223: mov rdi, r10
    rdi = v5503;

    // 0x14189d245: mov r8, r15
    r8 = v5445;

    // 0x14189d248: xor r8, rax
    r8 = v5554;

    // 0x14189d24f: mov rcx, r8
    rcx = v5565;

    // 0x14189d256: mov r10, r8
    r10 = v5565;

    // 0x14189d287: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2856;

    // 0x14189d298: sub r10, r9
    r10 = v5641;

    // 0x14189d2b9: mov r8, r15
    r8 = v5445;

    // 0x14189d2bc: xor r8, rdi
    r8 = v5684;

    // 0x14189d2c3: mov rcx, r8
    rcx = v5695;

    // 0x14189d2ca: mov rbx, r8
    rbx = v5695;

    // 0x14189d2f8: mov r11, rcx
    r11 = v5758;

    // 0x14189d309: mov rdi, r15
    rdi = v5445;

    // 0x14189d30c: xor rdi, rax
    rdi = v5778;

    // 0x14189d313: mov rcx, rdi
    rcx = v5789;

    // 0x14189d31a: mov rdx, rdi
    rdx = v5789;

    // 0x14189d335: mov rax, rdx
    rax = v5829;

    // 0x14189d338: sub rax, r9
    rax = v5847;

    // 0x14189d33b: sub rax, r10
    rax = v5849;

    // 0x14189d355: mov r13, qword ptr [rbp - 0x48]
    r13 = v3353;

    // 0x14189d359: mov rax, r13
    rax = v5877;

    // 0x14189d35c: xor rax, r8
    rax = t82;

    // 0x14189d35f: imul rax, r8
    rax = t83;

    // 0x14189d363: mov rcx, rax
    rcx = v5888;

    // 0x14189d366: shr rcx, 0x3c
    rcx = t84;

    // 0x14189d36a: mov rbx, rax
    rbx = v5888;

    // 0x14189d36d: shr rbx, 0x20
    rbx = t85;

    // 0x14189d371: shr rbx, cl
    rbx = t86;

    // 0x14189d37e: mov rsi, r13
    rsi = v5877;

    // 0x14189d381: xor rsi, r15
    rsi = t87;

    // 0x14189d384: imul rsi, r15
    rsi = t88;

    // 0x14189d388: mov rcx, rsi
    rcx = v5928;

    // 0x14189d38b: shr rcx, 0x3c
    rcx = t89;

    // 0x14189d38f: mov rdx, rsi
    rdx = v5928;

    // 0x14189d392: shr rdx, 0x20
    rdx = t90;

    // 0x14189d396: shr rdx, cl
    rdx = t91;

    // 0x14189d399: xor rbx, rax
    rbx = t92;

    // 0x14189d39c: imul rbx, r8
    rbx = t93;

    // 0x14189d3a0: xor rdx, rsi
    rdx = t94;

    // 0x14189d3a3: imul rdx, r15
    rdx = t95;

    // 0x14189d3a7: xor rbx, rdx
    rbx = t96;

    // 0x14189d3b4: xor rax, rbx
    rax = t97;

    // 0x14189d3c1: mov r8, r13
    r8 = v5877;

    // 0x14189d3c4: xor r8, rsi
    r8 = t98;

    // 0x14189d3c7: imul r8, rsi
    r8 = t99;

    // 0x14189d3cb: mov rcx, r8
    rcx = v6006;

    // 0x14189d3ce: shr rcx, 0x3c
    rcx = t100;

    // 0x14189d3d2: mov r15, r8
    r15 = v6006;

    // 0x14189d3d5: shr r15, 0x20
    r15 = t101;

    // 0x14189d3d9: shr r15, cl
    r15 = t102;

    // 0x14189d3dc: xor r15, r8
    r15 = t103;

    // 0x14189d3df: imul r15, rsi
    r15 = t104;

    // 0x14189d3e3: xor r15, rdx
    r15 = t105;

    // 0x14189d3f0: xor rbx, r15
    rbx = t106;

    // 0x14189d3f3: or rbx, rax
    rbx = t107;

    // 0x14189d400: mov r8, r13
    r8 = v5877;

    // 0x14189d403: xor r8, rax
    r8 = t108;

    // 0x14189d406: imul r8, rax
    r8 = t109;

    // 0x14189d40a: mov rcx, r8
    rcx = v6080;

    // 0x14189d40d: shr rcx, 0x3c
    rcx = t110;

    // 0x14189d411: mov rsi, r8
    rsi = v6080;

    // 0x14189d414: shr rsi, 0x20
    rsi = t111;

    // 0x14189d418: shr rsi, cl
    rsi = t112;

    // 0x14189d41b: xor rsi, r8
    rsi = t113;

    // 0x14189d41e: imul rsi, rax
    rsi = t114;

    // 0x14189d422: xor rsi, rdx
    rsi = t115;

    // 0x14189d42f: xor rax, rsi
    rax = t116;

    // 0x14189d440: mov r8, qword ptr [rbp - 8]
    r8 = v3336;

    // 0x14189d44b: add rsi, rdi
    rsi = v6136;

    // 0x14189d458: sub rcx, rsi
    rcx = v6172;

    // 0x14189d462: mov r13, rdx
    r13 = v6182;

    // 0x14189d46c: or rax, rbx
    rax = t117;

    // 0x14189d46f: setne r11b
    r11 = t118;

    // 0x14189d473: mov rax, qword ptr [rbp - 0x60]
    rax = v3921;

    // 0x14189d480: add rsi, rcx
    rsi = v6184;

    // 0x14189d48d: sub rax, rsi
    rax = v6243;

    // 0x14189d490: add r9, qword ptr [rbp - 0xb8]
    r9 = v3032;

    // 0x14189d497: add r9, r10
    r9 = v6253;

    // 0x14189d49a: add r9, rdi
    r9 = v6261;

    // 0x14189d49d: add r9, rcx
    r9 = v6269;

    // 0x14189d4b5: add rcx, rax
    rcx = v6287;

    // 0x14189d4cb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3071;

    // 0x14189d4cf: mov r8, rdi
    r8 = v6335;

    // 0x14189d4e0: mov rax, qword ptr [rbp - 0x40]
    rax = v3045;

    // 0x14189d4e4: imul rcx, rax
    rcx = t119;

    // 0x14189d4f2: imul r10, rax
    r10 = t120;

    // 0x14189d4f6: lea rsi, [r8 + rax]
    rsi = t121;

    // 0x14189d502: or r14, qword ptr [rbp - 0x58]
    r14 = v2931;

    // 0x14189d506: mov r9, qword ptr [rbp - 0x70]
    r9 = v5356;

    // 0x14189d50a: or r9, r14
    r9 = v6368;

    // 0x14189d50d: imul r9, rsi
    r9 = v6357;

    // 0x14189d511: sub r8, r9
    r8 = t122;

    // 0x14189d514: add rcx, r8
    rcx = t123;

    // 0x14189d517: add r10, r8
    r10 = t124;

    // 0x14189d51a: mov r15, qword ptr [rbp - 0x78]
    r15 = v5651;

    // 0x14189d522: sub rsi, r9
    rsi = t125;

    // 0x14189d525: sub rsi, rcx
    rsi = v6418;

    // 0x14189d53a: add r9, rax
    r9 = t126;

    // 0x14189d53d: sub r10, rcx
    r10 = v6404;

    // 0x14189d540: add r9, rcx
    r9 = v6442;

    // 0x14189d548: sub rsi, r10
    rsi = v6426;

    // 0x14189d54b: add r9, r10
    r9 = v6458;

    // 0x14189d54e: or r11, r13
    r11 = v6188;

    // 0x14189d559: add r9, rsi
    r9 = v6478;

    // 0x14189d55c: mov r11, qword ptr [rbp - 0x98]
    r11 = v3097;

    // 0x14189d563: mov edx, r11d
    rdx = t127;

    // 0x14189d56b: and edx, esi
    rdx = t128;

    // 0x14189d56d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4520;

    // 0x14189d574: lea ecx, [r11 + r13]
    rcx = t129;

    // 0x14189d578: and ecx, esi
    rcx = t130;

    // 0x14189d57a: mov r12, r11
    r12 = v6516;

    // 0x14189d57d: shr r12, 0x17
    r12 = t131;

    // 0x14189d581: mov edi, r12d
    rdi = t132;

    // 0x14189d584: and edi, esi
    rdi = t133;

    // 0x14189d58b: mov r10, r13
    r10 = v6531;

    // 0x14189d58e: shr r10, 0x17
    r10 = t134;

    // 0x14189d596: seta sil
    rsi = t135;

    // 0x14189d59a: add r10d, esi
    r10 = t136;

    // 0x14189d59d: add r12d, r10d
    r12 = t137;

    // 0x14189d5a0: and eax, r12d
    rax = t138;

    // 0x14189d5a3: shl r12, 0x17
    r12 = t139;

    // 0x14189d5a7: or rcx, r12
    rcx = t140;

    // 0x14189d5aa: shr r11, 0x2e
    r11 = t141;

    // 0x14189d5ae: mov r12, r13
    r12 = v6531;

    // 0x14189d5b1: shr r12, 0x2e
    r12 = t142;

    // 0x14189d5b5: add r12d, r11d
    r12 = t143;

    // 0x14189d5bc: seta dl
    rdx = t144;

    // 0x14189d5c8: sete al
    rax = t145;

    // 0x14189d5cb: and eax, esi
    rax = t146;

    // 0x14189d5cd: or eax, edx
    rax = t147;

    // 0x14189d5cf: add eax, r12d
    rax = t148;

    // 0x14189d5dc: and rcx, rdx
    rcx = t149;

    // 0x14189d5df: shl rax, 0x2e
    rax = t150;

    // 0x14189d5e3: or rcx, rax
    rcx = t151;

    // 0x14189d5e6: mov r12, qword ptr [rbp - 0x20]
    r12 = v3058;

    // 0x14189d5ea: sub r12, rcx
    r12 = t152;

    // 0x14189d5ed: mov r10, qword ptr [rbp - 0x28]
    r10 = v5758;

    // 0x14189d5f1: or r10, r15
    r10 = v6412;

    // 0x14189d5f4: mov rax, r14
    rax = v6368;

    // 0x14189d5f7: mov r11, qword ptr [rbp - 0x38]
    r11 = v6182;

    // 0x14189d5fb: or rax, r11
    rax = v6757;

    // 0x14189d5fe: or rax, r10
    rax = v6761;

    // 0x14189d601: mov rsi, qword ptr [rbp - 8]
    rsi = v6228;

    // 0x14189d605: or rax, rsi
    rax = v6768;

    // 0x14189d608: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5356;

    // 0x14189d60c: or rax, rdx
    rax = v6777;

    // 0x14189d613: imul r12, rax
    r12 = v6740;

    // 0x14189d617: add r12, rcx
    r12 = t153;

    // 0x14189d61a: mov rax, rdx
    rax = v6784;

    // 0x14189d61d: or rax, qword ptr [rbp - 0x30]
    rax = v5153;

    // 0x14189d625: mov r15, qword ptr [rbp - 0x18]
    r15 = v3071;

    // 0x14189d638: mov rax, rbx
    rax = v6853;

    // 0x14189d63e: add r13, rax
    r13 = t154;

    // 0x14189d653: sub rbx, r13
    rbx = v6853;

    // 0x14189d656: add rbx, rcx
    rbx = v6881;

    // 0x14189d659: imul ecx, dword ptr [rbp - 0x80], 0xb77852f9
    rcx = t155;

    // 0x14189d66a: imul rdx, rcx
    rdx = t156;

    // 0x14189d66e: add rdx, rax
    rdx = t157;

    // 0x14189d671: sub rdx, r13
    rdx = v6912;

    // 0x14189d674: add r8, r15
    r8 = v6836;

    // 0x14189d677: add r8, r13
    r8 = v6928;

    // 0x14189d67a: mov r15, r11
    r15 = v6759;

    // 0x14189d681: sub rdx, rbx
    rdx = v6920;

    // 0x14189d684: add r8, rbx
    r8 = v6936;

    // 0x14189d68b: add r8, rdx
    r8 = v6958;

    // 0x14189d68e: mov rax, qword ptr [rbp - 0xd8]
    rax = v5292;

    // 0x14189d695: or rax, qword ptr [rbp - 0xe0]
    rax = t158;

    // 0x14189d69c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2944;

    // 0x14189d6a3: mov rax, qword ptr [rbp - 0x48]
    rax = v6310;

    // 0x14189d6b7: setne al
    rax = t159;

    // 0x14189d6ba: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2931;

    // 0x14189d6be: or cl, al
    rcx = t160;

    // 0x14189d6c0: movzx eax, cl
    rax = t161;

    // 0x14189d6c3: and r14d, eax
    r14 = t162;

    // 0x14189d6c6: mov rcx, r10
    rcx = v6750;

    // 0x14189d6c9: or rcx, r11
    rcx = v6759;

    // 0x14189d6cc: or rcx, rsi
    rcx = v6775;

    // 0x14189d6cf: or rcx, r14
    rcx = v7051;

    // 0x14189d6e0: imul rax, qword ptr [rbp - 0x50]
    rax = t163;

    // 0x14189d6e5: imul rax, rcx
    rax = t164;

    // 0x14189d6e9: add rax, qword ptr [rbp - 0x68]
    rax = t165;

    // 0x14189d6f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6818;

    // 0x14189d6f9: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2871;

    // 0x14189d712: imul rdx, r11
    rdx = t166;

    // 0x14189d72b: add rdx, rax
    rdx = v7153;

    // 0x14189d736: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3097;

    // 0x14189d767: imul r8, rdi
    r8 = t167;

    // 0x14189d76b: add rcx, r8
    rcx = v7224;

    // 0x14189d76e: add rax, rdi
    rax = v7204;

    // 0x14189d771: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6486;

    // 0x14189d779: add rcx, rax
    rcx = v7236;

    // 0x14189d77c: mov rsi, r13
    rsi = v6987;

    // 0x14189d793: imul rax, r11
    rax = t168;

    // 0x14189d797: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3013;

    // 0x14189d79e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v7284;

    // 0x14189d7a3: add rcx, rax
    rcx = t169;

    // 0x14189d7b7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3123;

    // 0x14189d7be: mov rax, rdx
    rax = v7311;

    // 0x14189d7c5: imul r8d, edi, 0xe49e78ef
    r8 = t170;

    // 0x14189d7d6: imul rbx, r8
    rbx = t171;

    // 0x14189d7dd: imul rcx, r8
    rcx = t172;

    // 0x14189d7f2: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4188;

    // 0x14189d7f9: sub rdi, rdx
    rdi = v7350;

    // 0x14189d801: sub rax, rdi
    rax = v7315;

    // 0x14189d804: mov r9, qword ptr [rbp - 0x70]
    r9 = v5356;

    // 0x14189d810: add rdi, rax
    rdi = v7374;

    // 0x14189d817: sub rbx, r12
    rbx = v7326;

    // 0x14189d81a: sub rcx, r12
    rcx = v7337;

    // 0x14189d81d: sub r8, r12
    r8 = v7343;

    // 0x14189d820: mov r11, qword ptr [rbp - 0x78]
    r11 = v5651;

    // 0x14189d828: sub rcx, rbx
    rcx = v7398;

    // 0x14189d82b: mov r10, qword ptr [rbp - 0x28]
    r10 = v5758;

    // 0x14189d833: sub r8, rbx
    r8 = v7406;

    // 0x14189d836: sub r8, rcx
    r8 = v7434;

    // 0x14189d854: sub r8, rdi
    r8 = v7462;

    // 0x14189d857: add rax, r14
    rax = v7378;

    // 0x14189d85a: sub r8, rbx
    r8 = v7466;

    // 0x14189d85d: add rax, rbx
    rax = v7416;

    // 0x14189d860: sub r8, rcx
    r8 = v7482;

    // 0x14189d863: add rax, rcx
    rax = v7430;

    // 0x14189d86a: sub r8, r12
    r8 = v7498;

    // 0x14189d86d: add rax, r12
    rax = v7514;

    // 0x14189d870: mov r13, qword ptr [rbp - 8]
    r13 = v6228;

    // 0x14189d878: add rax, r8
    rax = v7536;

    // 0x14189d882: mov rax, r9
    rax = v7372;

    // 0x14189d885: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3136;

    // 0x14189d8c8: mov rbx, rcx
    rbx = v7569;

    // 0x14189d8cb: sub rbx, rdx
    rbx = t173;

    // 0x14189d8ce: add r14, rbx
    r14 = t174;

    // 0x14189d8d1: add r8, rbx
    r8 = t175;

    // 0x14189d8d8: sub r8, r14
    r8 = v7618;

    // 0x14189d8db: sub rcx, r14
    rcx = v7569;

    // 0x14189d8de: add rax, rdx
    rax = v7561;

    // 0x14189d8e1: add rax, r14
    rax = v7646;

    // 0x14189d8e8: sub rcx, r8
    rcx = v7638;

    // 0x14189d8eb: add rax, r8
    rax = v7654;

    // 0x14189d8f3: add rax, rcx
    rax = v7674;

    // 0x14189d907: imul rax, qword ptr [rbp - 0x128]
    rax = t176;

    // 0x14189d90f: imul rax, qword ptr [rbp - 0x58]
    rax = t177;

    // 0x14189d914: add rax, qword ptr [rbp - 0x120]
    rax = t178;

    // 0x14189d922: mov rax, r9
    rax = v7372;

    // 0x14189d925: mov r14, r9
    r14 = v7372;

    // 0x14189d928: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3162;

    // 0x14189d94f: add rcx, rdx
    rcx = v7738;

    // 0x14189d960: add rax, r8
    rax = v7752;

    // 0x14189d967: add rcx, rax
    rcx = v7778;

    // 0x14189d96a: sub r8, rax
    r8 = v7752;

    // 0x14189d997: add rax, r8
    rax = v7790;

    // 0x14189d99a: add r9, r8
    r9 = v7790;

    // 0x14189d99d: add rbx, r8
    rbx = v7790;

    // 0x14189d9a4: mov r8, r10
    r8 = v7428;

    // 0x14189d9a7: add rcx, rax
    rcx = v7840;

    // 0x14189d9aa: sub r9, rax
    r9 = v7824;

    // 0x14189d9ad: sub rbx, rax
    rbx = v7832;

    // 0x14189d9b4: add rcx, r9
    rcx = v7870;

    // 0x14189d9b7: sub rbx, r9
    rbx = v7862;

    // 0x14189d9be: add rbx, rcx
    rbx = v7874;

    // 0x14189d9d9: mov rax, qword ptr [rbp - 0x90]
    rax = v4940;

    // 0x14189d9e8: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5385;

    // 0x14189d9ef: sub rcx, rdx
    rcx = v7940;

    // 0x14189d9fc: add r10, rcx
    r10 = t179;

    // 0x14189da17: add r11, rdi
    r11 = v7966;

    // 0x14189da23: sub rdi, r11
    rdi = v7962;

    // 0x14189da30: lea rax, [rdi + rbx]
    rax = v7992;

    // 0x14189da3c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3175;

    // 0x14189da60: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2871;

    // 0x14189da67: imul edx, r15d, 0x5a246ff5
    rdx = t180;

    // 0x14189da78: imul rcx, rdx
    rcx = t181;

    // 0x14189da7f: imul rax, rdx
    rax = t182;

    // 0x14189da83: mov rdx, r12
    rdx = v8019;

    // 0x14189da86: sub rdx, rsi
    rdx = t183;

    // 0x14189da89: add rcx, rdx
    rcx = t184;

    // 0x14189da8c: add rax, rdx
    rax = t185;

    // 0x14189da8f: mov r13, qword ptr [rbp - 0x78]
    r13 = v5651;

    // 0x14189daa1: imul rdx, rsi
    rdx = t186;

    // 0x14189daa5: sub r12, rcx
    r12 = v8019;

    // 0x14189daa8: add r12, rdx
    r12 = v8087;

    // 0x14189daab: add r14, rsi
    r14 = v8011;

    // 0x14189daae: sub rax, rcx
    rax = v8071;

    // 0x14189dab1: add r14, rcx
    r14 = v8107;

    // 0x14189dab4: mov rsi, r8
    rsi = v7844;

    // 0x14189dabb: sub r12, rax
    r12 = v8099;

    // 0x14189dabe: add r14, rax
    r14 = v8123;

    // 0x14189dac1: mov r9, qword ptr [rbp - 0x10]
    r9 = v6486;

    // 0x14189dac9: add r14, r12
    r14 = v8145;

    // 0x14189dacc: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2944;

    // 0x14189dada: mov r14, qword ptr [rbp - 0x138]
    r14 = v3201;

    // 0x14189dae1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7121;

    // 0x14189daf7: mov rdx, rcx
    rdx = v8184;

    // 0x14189db08: add rax, r14
    rax = v8180;

    // 0x14189db15: imul rdx, r14
    rdx = t187;

    // 0x14189db19: add rdx, rcx
    rdx = v8212;

    // 0x14189db20: add rax, rdx
    rax = v8202;

    // 0x14189db23: sub rcx, rdx
    rcx = v8198;

    // 0x14189db30: imul r14, rdx
    r14 = t188;

    // 0x14189db34: add r14, rcx
    r14 = v8246;

    // 0x14189db3b: mov r12, rsi
    r12 = v8131;

    // 0x14189db3e: add rax, rcx
    rax = v8228;

    // 0x14189db41: sub r14, rcx
    r14 = v8250;

    // 0x14189db48: add r14, rax
    r14 = v8264;

    // 0x14189db52: mov r14, r8
    r14 = v8167;

    // 0x14189db64: add rdx, r15
    rdx = v8029;

    // 0x14189db67: mov rax, qword ptr [rbp - 0x60]
    rax = v7189;

    // 0x14189db6b: add rdx, rax
    rdx = v8311;

    // 0x14189db6e: mov r8, rdx
    r8 = v8321;

    // 0x14189db71: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7166;

    // 0x14189db75: sub rsi, rax
    rsi = v8331;

    // 0x14189db82: imul rax, r15
    rax = t189;

    // 0x14189db90: imul rcx, r15
    rcx = t190;

    // 0x14189db94: add rax, rsi
    rax = v8343;

    // 0x14189db97: add rcx, rsi
    rcx = v8349;

    // 0x14189db9a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6182;

    // 0x14189dba2: add r8, rax
    r8 = v8329;

    // 0x14189dba5: sub rcx, rax
    rcx = v8361;

    // 0x14189dba8: mov r9, qword ptr [rbp - 8]
    r9 = v6228;

    // 0x14189dbb0: add rcx, r8
    rcx = v8375;

    // 0x14189dbba: mov rax, qword ptr [rbp - 0x140]
    rax = v3214;

    // 0x14189dbc1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3136;

    // 0x14189dbc8: sub rax, rcx
    rax = t191;

    // 0x14189dbcb: imul rax, qword ptr [rbp - 0x40]
    rax = v8420;

    // 0x14189dbd0: add rax, rcx
    rax = t192;

    // 0x14189dbda: add r10, qword ptr [rbp - 0x18]
    r10 = v7925;

    // 0x14189dbe8: sub rax, r10
    rax = v8459;

    // 0x14189dbef: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5829;

    // 0x14189dbf6: sub rcx, r10
    rcx = v8473;

    // 0x14189dbf9: sub rcx, rax
    rcx = v8475;

    // 0x14189dbfc: mov rdx, rcx
    rdx = v8483;

    // 0x14189dc0c: add rax, r10
    rax = v8451;

    // 0x14189dc13: add rax, rcx
    rax = v8511;

    // 0x14189dc20: sub rcx, rax
    rcx = v8523;

    // 0x14189dc27: mov r8, rsi
    r8 = v8369;

    // 0x14189dc2a: add rcx, rax
    rcx = v8515;

    // 0x14189dc37: sub rax, rcx
    rax = v8547;

    // 0x14189dc3a: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3032;

    // 0x14189dc52: add rdx, rax
    rdx = v8567;

    // 0x14189dc6e: mov r10, qword ptr [rbp - 0x30]
    r10 = v7996;

    // 0x14189dc72: sub rdi, r10
    rdi = v7984;

    // 0x14189dc7f: add rsi, rdi
    rsi = v8614;

    // 0x14189dc86: sub rdi, rsi
    rdi = v8606;

    // 0x14189dc89: add rbx, rdi
    rbx = v7992;

    // 0x14189dc90: sub rdi, rbx
    rdi = v8628;

    // 0x14189dc9d: add rax, rdi
    rax = v8656;

    // 0x14189dca4: sub rdi, rax
    rdi = v8648;

    // 0x14189dcb1: add rcx, rdi
    rcx = v8678;

    // 0x14189dcb8: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3110;

    // 0x14189dcbf: add rdx, r11
    rdx = v8692;

    // 0x14189dcc2: add rdx, r10
    rdx = v8700;

    // 0x14189dcc5: add rdx, rsi
    rdx = v8708;

    // 0x14189dcc8: add rdx, rbx
    rdx = v8716;

    // 0x14189dccb: add rdx, rax
    rdx = v8724;

    // 0x14189dcce: add rdx, rcx
    rdx = v8732;

    // 0x14189dce2: mov r12, r14
    r12 = v8303;

    // 0x14189dcec: pop rbp
    rbp = v2057;

    // 0x142456922: mov rbp, rsp
    rbp = v8781;

    // 0x14245692c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142456938: mov rdx, qword ptr [r12 + 0x108]
    rdx = v7894;

    // 0x142456947: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8579;

    // 0x1424569a6: imul rcx, rsi
    rcx = v8926;

    // 0x1424569c4: mov rsi, rcx
    rsi = v8967;

    // 0x1424569e6: mov rdi, rsi
    rdi = v8973;

    // 0x142456b2c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8973;

    // 0x142456b3a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9021;

    // 0x142456bb8: mov rax, qword ptr [rbp - 0x40]
    rax = v9407;

    // 0x142456c01: mov r9, qword ptr [rbp - 0x18]
    r9 = v9387;

    // 0x142456ee0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8766;

    // 0x142456ee7: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v7540;

    // 0x142456f03: add rcx, qword ptr [rbp - 0x30]
    rcx = v8897;

    // 0x142456f0a: mov r9, rax
    r9 = v11029;

    // 0x142456f34: imul rax, qword ptr [rbp - 0x48]
    rax = v11088;

    // 0x142456f4e: add rcx, rdi
    rcx = v11140;

    // 0x142456f51: mov rsi, qword ptr [r8 + 0x48]
    rsi = v6970;

    // 0x142456f74: mov rdi, qword ptr [r8 + 0x100]
    rdi = v7715;

    // 0x142456f7b: lea r9d, [rdi + r14]
    r9 = t193;

    // 0x142456f7f: and r9d, ebx
    r9 = t194;

    // 0x142456f82: mov r10, rdi
    r10 = v11186;

    // 0x142456f85: mov r15, rdi
    r15 = v11186;

    // 0x142456f8f: shr r10, 0x18
    r10 = t195;

    // 0x142456fa6: seta bl
    rbx = t196;

    // 0x142456fa9: add r10d, ebx
    r10 = t197;

    // 0x142456fac: lea esi, [r10 + r12]
    rsi = t198;

    // 0x142456fb0: mov r13d, esi
    r13 = t198;

    // 0x142456fb3: shl rsi, 0x18
    rsi = t199;

    // 0x142456fb7: or r9, rsi
    r9 = t200;

    // 0x142456fbf: and r13d, esi
    r13 = t201;

    // 0x142456fc2: shr r15, 0x30
    r15 = t202;

    // 0x142456fcb: mov r11, qword ptr [r8]
    r11 = v6989;

    // 0x142456fd5: mov r11, qword ptr [r8 + 8]
    r11 = v6508;

    // 0x142456fdd: mov r11, qword ptr [r8 + 0x88]
    r11 = v7250;

    // 0x142456feb: mov r11, qword ptr [r8 + 0xc0]
    r11 = v2390;

    // 0x142456ff9: mov r11, qword ptr [r8 + 0x120]
    r11 = v8159;

    // 0x142457007: mov r11, qword ptr [r8 + 0x150]
    r11 = v8284;

    // 0x142457012: mov r11, qword ptr [r8 + 0x158]
    r11 = v8397;

    // 0x14245701d: mov r11, qword ptr [r8 + 0x170]
    r11 = v8432;

    // 0x142457035: mov r11, qword ptr [rbp - 0x50]
    r11 = v8946;

    // 0x142457041: seta sil
    rsi = t203;

    // 0x14245704e: sete al
    rax = t204;

    // 0x142457051: and eax, ebx
    rax = t205;

    // 0x142457053: or eax, esi
    rax = t206;

    // 0x142457055: add eax, r15d
    rax = t207;

    // 0x142457058: shl rax, 0x30
    rax = t208;

    // 0x142457066: and r9, rcx
    r9 = t209;

    // 0x142457073: or r9, rax
    r9 = t210;

    // 0x14245708d: sub rsi, r9
    rsi = t211;

    // 0x142457090: mov r13, qword ptr [rbp - 0x48]
    r13 = v8882;

    // 0x142457094: imul rsi, r13
    rsi = v11535;

    // 0x1424570fa: mov r9, rcx
    r9 = v11645;

    // 0x142457162: mov r8, qword ptr [rbp - 0x68]
    r8 = v8829;

    // 0x142457169: mov r12, qword ptr [rbp - 0x30]
    r12 = v8897;

    // 0x14245716d: mov rcx, r12
    rcx = v11912;

    // 0x142457180: mov r10, r13
    r10 = v11543;

    // 0x142457183: imul rdx, r13
    rdx = v11926;

    // 0x142457187: mov r11, qword ptr [rbp - 0x28]
    r11 = v8803;

    // 0x1424571b6: mov r14, rsi
    r14 = v11960;

    // 0x142457222: mov rdx, r12
    rdx = v11912;

    // 0x142457235: imul rcx, r10
    rcx = v12173;

    // 0x142457250: imul rcx, qword ptr [rbp - 0x60]
    rcx = t212;

    // 0x142457255: mov esi, ecx
    rsi = t213;

    // 0x14245725c: and esi, edx
    rsi = t214;

    // 0x14245725e: lea r14d, [rcx + 8]
    r14 = t215;

    // 0x142457262: and r14d, edx
    r14 = t216;

    // 0x142457265: mov rbx, rcx
    rbx = v12217;

    // 0x142457268: shr rbx, 0x18
    rbx = t217;

    // 0x14245726c: mov r15d, ebx
    r15 = t218;

    // 0x14245726f: and r15d, edx
    r15 = t219;

    // 0x142457275: adc ebx, 0
    rbx = t220;

    // 0x142457278: mov esi, ebx
    rsi = t220;

    // 0x14245727a: shl rbx, 0x18
    rbx = t221;

    // 0x14245727e: or r14, rbx
    r14 = t222;

    // 0x142457281: and esi, edx
    rsi = t223;

    // 0x142457283: shr rcx, 0x30
    rcx = t224;

    // 0x14245728a: adc cx, 0
    rcx = t225;

    // 0x14245728e: movzx ebx, cx
    rbx = t226;

    // 0x142457291: shl rbx, 0x30
    rbx = t227;

    // 0x14245729f: and r14, rcx
    r14 = t228;

    // 0x1424572a9: sub r14, r10
    r14 = t229;

    // 0x1424572b6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11100;

    // 0x1424572ba: mov rsi, rdx
    rsi = v12361;

    // 0x1424572bd: xor rsi, r15
    rsi = v12359;

    // 0x1424572c4: mov rcx, rsi
    rcx = v12372;

    // 0x1424572cb: mov r12, rsi
    r12 = v12372;

    // 0x1424572d5: add r14, rbx
    r14 = t230;

    // 0x1424572e9: mov rbx, rdx
    rbx = v12361;

    // 0x1424572ec: xor rbx, rsi
    rbx = v12420;

    // 0x1424572f3: mov rcx, rbx
    rcx = v12431;

    // 0x1424572fa: mov r15, rbx
    r15 = v12431;

    // 0x142457325: mov r11, rdx
    r11 = v12361;

    // 0x142457328: xor r11, rbx
    r11 = v12487;

    // 0x14245732f: mov rcx, r11
    rcx = v12498;

    // 0x142457336: mov r15, r11
    r15 = v12498;

    // 0x142457370: mov r11, rdx
    r11 = v12361;

    // 0x142457373: xor r11, rsi
    r11 = v12581;

    // 0x14245737a: mov rcx, r11
    rcx = v12592;

    // 0x142457381: mov r15, r11
    r15 = v12592;

    // 0x1424573c8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v11960;

    // 0x1424573cf: mov rsi, r9
    rsi = v12679;

    // 0x1424573d9: mov rcx, rsi
    rcx = v12690;

    // 0x1424573e0: mov r15, rsi
    r15 = v12690;

    // 0x142457402: mov r11, r9
    r11 = v12679;

    // 0x14245740c: mov rcx, r11
    rcx = v12759;

    // 0x142457413: mov rdx, r11
    rdx = v12759;

    // 0x14245743e: mov r11, r9
    r11 = v12679;

    // 0x142457448: mov rcx, r11
    rcx = v12826;

    // 0x14245744f: mov r15, r11
    r15 = v12826;

    // 0x14245746d: mov rax, r9
    rax = v12679;

    // 0x142457477: mov rcx, rax
    rcx = v12884;

    // 0x14245747e: mov r11, rax
    r11 = v12884;

    // 0x1424574e4: mov r9, qword ptr [rcx + r13]
    r9 = t231;

    // 0x1424574f1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11121;

    // 0x1424574fc: mov rsi, rdx
    rsi = v13041;

    // 0x142457524: mov rax, rbx
    rax = v13132;

    // 0x142457527: or rax, r8
    rax = v13134;

    // 0x14245752a: imul r14, rax
    r14 = v12401;

    // 0x14245753c: mov rdi, rcx
    rdi = v13158;

    // 0x142457542: mov rdx, rdi
    rdx = v13162;

    // 0x142457545: sub rdx, r14
    rdx = t232;

    // 0x142457548: mov r11, rdx
    r11 = v13172;

    // 0x14245754b: add r14, r10
    r14 = t233;

    // 0x142457552: imul rsi, rax
    rsi = v13049;

    // 0x142457560: mov r14, rdi
    r14 = v13224;

    // 0x14245756d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8829;

    // 0x142457574: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8803;

    // 0x14245758b: mov r10, rax
    r10 = v13265;

    // 0x1424575ac: mov r8, rax
    r8 = v13286;

    // 0x1424575b9: mov rdi, r9
    rdi = v13019;

    // 0x1424575bc: xor rdi, rsi
    rdi = t234;

    // 0x1424575bf: imul rdi, rsi
    rdi = t235;

    // 0x1424575c3: mov rcx, rdi
    rcx = v13307;

    // 0x1424575c6: shr rcx, 0x3c
    rcx = t236;

    // 0x1424575ca: mov rax, rdi
    rax = v13307;

    // 0x1424575cd: shr rax, 0x20
    rax = t237;

    // 0x1424575d1: shr rax, cl
    rax = t238;

    // 0x1424575de: xor rax, rdi
    rax = t239;

    // 0x1424575e1: imul rax, rsi
    rax = t240;

    // 0x1424575ef: mov rsi, r9
    rsi = v13019;

    // 0x1424575f2: xor rsi, rdx
    rsi = t241;

    // 0x1424575f5: imul rsi, rdx
    rsi = t242;

    // 0x1424575f9: mov rcx, rsi
    rcx = v13377;

    // 0x1424575fc: shr rcx, 0x3c
    rcx = t243;

    // 0x142457600: mov rdi, rsi
    rdi = v13377;

    // 0x142457603: shr rdi, 0x20
    rdi = t244;

    // 0x142457607: shr rdi, cl
    rdi = t245;

    // 0x14245760a: xor rdi, rsi
    rdi = t246;

    // 0x14245760d: imul rdi, rdx
    rdi = t247;

    // 0x142457611: xor rdi, rax
    rdi = t248;

    // 0x14245761e: xor rdx, rdi
    rdx = t249;

    // 0x14245762b: mov rdi, r9
    rdi = v13019;

    // 0x14245762e: xor rdi, rsi
    rdi = t250;

    // 0x142457631: imul rdi, rsi
    rdi = t251;

    // 0x142457635: mov rcx, rdi
    rcx = v13444;

    // 0x142457638: shr rcx, 0x3c
    rcx = t252;

    // 0x14245763c: mov r8, rdi
    r8 = v13444;

    // 0x14245763f: shr r8, 0x20
    r8 = t253;

    // 0x142457643: shr r8, cl
    r8 = t254;

    // 0x142457646: xor r8, rdi
    r8 = t255;

    // 0x142457649: imul r8, rsi
    r8 = t256;

    // 0x14245764d: xor r8, rax
    r8 = t257;

    // 0x14245765a: xor rcx, r8
    rcx = t258;

    // 0x14245765d: mov rsi, rcx
    rsi = v13493;

    // 0x142457660: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8882;

    // 0x142457664: imul r11, rcx
    r11 = v13180;

    // 0x14245766f: imul r14, rcx
    r14 = v13232;

    // 0x14245767a: imul r10, rcx
    r10 = v13273;

    // 0x14245768f: mov r13, rbx
    r13 = v13132;

    // 0x142457692: imul r13, rcx
    r13 = v13549;

    // 0x14245769f: or rsi, rdx
    rsi = t259;

    // 0x1424576a6: sete dil
    rdi = t260;

    // 0x1424576bb: mov rsi, r9
    rsi = v13019;

    // 0x1424576be: xor rsi, rdx
    rsi = t261;

    // 0x1424576c1: imul rsi, rdx
    rsi = t262;

    // 0x1424576c5: mov rcx, rsi
    rcx = v13614;

    // 0x1424576c8: shr rcx, 0x3c
    rcx = t263;

    // 0x1424576cc: mov r11, rsi
    r11 = v13614;

    // 0x1424576cf: shr r11, 0x20
    r11 = t264;

    // 0x1424576d3: shr r11, cl
    r11 = t265;

    // 0x1424576d6: xor r11, rsi
    r11 = t266;

    // 0x1424576d9: imul r11, rdx
    r11 = t267;

    // 0x1424576dd: xor r11, rax
    r11 = t268;

    // 0x1424576ea: xor rcx, r11
    rcx = t269;

    // 0x1424576f9: sete cl
    rcx = t270;

    // 0x1424576fc: and ecx, edi
    rcx = t271;

    // 0x1424576fe: mov r10, rcx
    r10 = v13686;

    // 0x14245770b: mov rsi, r9
    rsi = v13019;

    // 0x14245770e: xor rsi, rdx
    rsi = t272;

    // 0x142457711: imul rsi, rdx
    rsi = t273;

    // 0x142457715: mov rcx, rsi
    rcx = v13706;

    // 0x142457718: shr rcx, 0x3c
    rcx = t274;

    // 0x14245771c: mov rdi, rsi
    rdi = v13706;

    // 0x14245771f: shr rdi, 0x20
    rdi = t275;

    // 0x142457723: shr rdi, cl
    rdi = t276;

    // 0x142457726: xor rdi, rsi
    rdi = t277;

    // 0x142457729: mov r9, rdi
    r9 = v13735;

    // 0x142457736: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11100;

    // 0x14245773a: xor rdi, rsi
    rdi = v13744;

    // 0x142457741: mov rcx, rdi
    rcx = v13755;

    // 0x142457748: mov r8, rdi
    r8 = v13755;

    // 0x142457752: imul r9, rdx
    r9 = t278;

    // 0x142457756: xor r9, rax
    r9 = t279;

    // 0x142457759: mov r11, r9
    r11 = v13788;

    // 0x14245776a: mov r9, r8
    r9 = v13819;

    // 0x142457773: and edx, r10d
    rdx = t280;

    // 0x142457790: imul r8, rbx
    r8 = v13864;

    // 0x14245779e: add rcx, r11
    rcx = t281;

    // 0x1424577a1: add rcx, r8
    rcx = t282;

    // 0x1424577a4: imul rcx, rdx
    rcx = t283;

    // 0x1424577a8: add r13, rcx
    r13 = t284;

    // 0x1424577ab: sub r8, rcx
    r8 = t285;

    // 0x1424577bc: imul rdx, qword ptr [rbp - 0x58]
    rdx = t286;

    // 0x1424577cb: mov rdi, rdx
    rdi = v13912;

    // 0x1424577ce: xor rdi, rax
    rdi = t287;

    // 0x1424577d1: imul rdi, rax
    rdi = t288;

    // 0x1424577d5: mov rcx, rdi
    rcx = v13927;

    // 0x1424577d8: shr rcx, 0x3c
    rcx = t289;

    // 0x1424577dc: mov rsi, rdi
    rsi = v13927;

    // 0x1424577df: shr rsi, 0x20
    rsi = t290;

    // 0x1424577e3: shr rsi, cl
    rsi = t291;

    // 0x1424577f0: mov rbx, rdx
    rbx = v13912;

    // 0x1424577f3: xor rbx, r11
    rbx = t292;

    // 0x1424577f6: imul rbx, r11
    rbx = t293;

    // 0x1424577fa: mov rcx, rbx
    rcx = v13967;

    // 0x1424577fd: shr rcx, 0x3c
    rcx = t294;

    // 0x142457801: mov r12, rbx
    r12 = v13967;

    // 0x142457804: shr r12, 0x20
    r12 = t295;

    // 0x142457808: shr r12, cl
    r12 = t296;

    // 0x14245780b: xor rsi, rdi
    rsi = t297;

    // 0x14245780e: xor r12, rbx
    r12 = t298;

    // 0x142457811: imul r12, r11
    r12 = t299;

    // 0x142457815: imul rsi, rax
    rsi = t300;

    // 0x142457819: xor r12, rsi
    r12 = t301;

    // 0x142457826: xor r15, r12
    r15 = t302;

    // 0x142457833: mov r11, rdx
    r11 = v13912;

    // 0x142457836: xor r11, rdi
    r11 = t303;

    // 0x142457839: imul r11, rdi
    r11 = t304;

    // 0x14245783d: mov rcx, r11
    rcx = v14045;

    // 0x142457840: shr rcx, 0x3c
    rcx = t305;

    // 0x142457844: mov rbx, r11
    rbx = v14045;

    // 0x142457847: shr rbx, 0x20
    rbx = t306;

    // 0x14245784b: shr rbx, cl
    rbx = t307;

    // 0x14245784e: xor rbx, r11
    rbx = t308;

    // 0x142457851: imul rbx, rdi
    rbx = t309;

    // 0x142457855: xor rbx, rsi
    rbx = t310;

    // 0x142457862: xor rcx, rbx
    rcx = t311;

    // 0x142457879: add rdi, r8
    rdi = t312;

    // 0x14245787c: mov rax, qword ptr [rbp - 0x30]
    rax = v12719;

    // 0x142457884: add r13, rdi
    r13 = v13892;

    // 0x142457889: or rcx, r15
    rcx = t313;

    // 0x14245788c: sete bl
    rbx = t314;

    // 0x142457899: mov r15, rdx
    r15 = v13912;

    // 0x14245789c: xor r15, r11
    r15 = t315;

    // 0x14245789f: imul r15, r11
    r15 = t316;

    // 0x1424578a3: mov rcx, r15
    rcx = v14171;

    // 0x1424578a6: shr rcx, 0x3c
    rcx = t317;

    // 0x1424578aa: mov r12, r15
    r12 = v14171;

    // 0x1424578ad: shr r12, 0x20
    r12 = t318;

    // 0x1424578b1: shr r12, cl
    r12 = t319;

    // 0x1424578b4: xor r12, r15
    r12 = t320;

    // 0x1424578b7: imul r12, r11
    r12 = t321;

    // 0x1424578bb: xor r12, rsi
    r12 = t322;

    // 0x1424578ce: sete r11b
    r11 = t323;

    // 0x1424578d2: mov r12, r11
    r12 = v14235;

    // 0x1424578df: xor rdx, r11
    rdx = t324;

    // 0x1424578e2: imul rdx, r11
    rdx = t325;

    // 0x1424578e6: mov rcx, rdx
    rcx = v14248;

    // 0x1424578e9: shr rcx, 0x3c
    rcx = t326;

    // 0x1424578ed: mov r15, rdx
    r15 = v14248;

    // 0x1424578f0: shr r15, 0x20
    r15 = t327;

    // 0x1424578f4: shr r15, cl
    r15 = t328;

    // 0x1424578f7: and r12d, ebx
    r12 = t329;

    // 0x1424578fe: xor r15, rdx
    r15 = t330;

    // 0x142457901: imul r15, r11
    r15 = t331;

    // 0x142457905: xor r15, rsi
    r15 = t332;

    // 0x14245790f: sub r8, rdi
    r8 = v13900;

    // 0x14245791c: add rdi, r15
    rdi = t333;

    // 0x14245791f: add rdi, r8
    rdi = t334;

    // 0x142457922: mov r14, qword ptr [rbp - 0x68]
    r14 = v8829;

    // 0x142457932: mov rdx, r9
    rdx = v13826;

    // 0x142457938: imul rdi, r12
    rdi = t335;

    // 0x14245793c: mov r9, r10
    r9 = v13693;

    // 0x142457946: add rdx, qword ptr [rbp - 0x38]
    rdx = t336;

    // 0x142457951: mov rcx, r8
    rcx = v14325;

    // 0x142457954: sub rcx, rdi
    rcx = t337;

    // 0x142457961: add rsi, rdx
    rsi = t338;

    // 0x142457964: add rsi, rcx
    rsi = t339;

    // 0x14245796b: sub rcx, rsi
    rcx = v14421;

    // 0x142457978: add r9, rcx
    r9 = t340;

    // 0x142457985: mov r10, qword ptr [rbp - 0x88]
    r10 = v11038;

    // 0x14245798c: mov r15, r10
    r15 = v14471;

    // 0x14245798f: xor r15, rbx
    r15 = v14469;

    // 0x142457996: mov rcx, r15
    rcx = v14482;

    // 0x14245799d: mov r12, r15
    r12 = v14482;

    // 0x1424579b1: mov rdx, r10
    rdx = v14471;

    // 0x1424579b4: xor rdx, r11
    rdx = v14511;

    // 0x1424579bb: mov rcx, rdx
    rcx = v14522;

    // 0x1424579c2: mov rax, rdx
    rax = v14522;

    // 0x1424579f4: mov r15, r10
    r15 = v14471;

    // 0x1424579f7: mov rdx, r10
    rdx = v14471;

    // 0x1424579fa: xor rdx, rax
    rdx = v14589;

    // 0x142457a01: mov rcx, rdx
    rcx = v14602;

    // 0x142457a08: mov r11, rdx
    r11 = v14602;

    // 0x142457a29: add r13, rdi
    r13 = t341;

    // 0x142457a2c: add r13, rsi
    r13 = v14658;

    // 0x142457a33: mov r10, qword ptr [rbp - 0x48]
    r10 = v8882;

    // 0x142457a3e: imul r9, r14
    r9 = v14461;

    // 0x142457a42: add r13, r9
    r13 = t342;

    // 0x142457a5c: mov r11, r15
    r11 = v14591;

    // 0x142457a5f: xor r11, rdx
    r11 = v14730;

    // 0x142457a66: mov rcx, r11
    rcx = v14741;

    // 0x142457a6d: mov rbx, r11
    rbx = v14741;

    // 0x142457a77: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13182;

    // 0x142457a7b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v13504;

    // 0x142457a86: mov r14, qword ptr [rbp - 0x70]
    r14 = v13205;

    // 0x142457a8a: mov r13, qword ptr [rbp - 0x100]
    r13 = v13519;

    // 0x142457a9d: mov rdx, r10
    rdx = v14678;

    // 0x142457abf: mov r10, rcx
    r10 = v14830;

    // 0x142457ad0: mov rdx, r15
    rdx = v14591;

    // 0x142457ad3: xor rdx, rax
    rdx = v14850;

    // 0x142457ada: mov rcx, rdx
    rcx = v14861;

    // 0x142457ae1: mov rbx, rdx
    rbx = v14861;

    // 0x142457afc: add r8, rbx
    r8 = t343;

    // 0x142457aff: sub r8, rdi
    r8 = t344;

    // 0x142457b02: sub r8, rsi
    r8 = v14927;

    // 0x142457b05: sub r8, r9
    r8 = t345;

    // 0x142457b12: add rax, r8
    rax = t346;

    // 0x142457b19: add rax, qword ptr [rbp - 0xf8]
    rax = v14702;

    // 0x142457b2e: mov r14, qword ptr [rbp - 0x50]
    r14 = v12134;

    // 0x142457b32: mov r15, r14
    r15 = v14986;

    // 0x142457b43: mov rdx, r14
    rdx = v14986;

    // 0x142457b46: mov r8, r14
    r8 = v14986;

    // 0x142457b4d: mov r11, qword ptr [rbp - 0x20]
    r11 = v11331;

    // 0x142457b51: add r11, rdx
    r11 = t347;

    // 0x142457b56: mov rax, qword ptr [rbp - 0x80]
    rax = v13572;

    // 0x142457b61: setne cl
    rcx = t348;

    // 0x142457b64: or rcx, qword ptr [rbp - 0x30]
    rcx = v15039;

    // 0x142457b68: mov r14, qword ptr [rbp - 0x18]
    r14 = v13132;

    // 0x142457b79: or rcx, rdi
    rcx = v15041;

    // 0x142457b7c: imul rcx, r11
    rcx = t349;

    // 0x142457b87: sub r13, rcx
    r13 = t350;

    // 0x142457b8a: imul r13, qword ptr [rbp - 0x28]
    r13 = t351;

    // 0x142457b8f: add r13, rcx
    r13 = t352;

    // 0x142457b92: mov r9, qword ptr [rbp - 0x40]
    r9 = v11100;

    // 0x142457b96: mov rdi, r9
    rdi = v15114;

    // 0x142457ba3: xor rdi, rax
    rdi = v15118;

    // 0x142457baa: mov rcx, rdi
    rcx = v15127;

    // 0x142457bb1: mov r8, rdi
    r8 = v15127;

    // 0x142457bcb: mov r8, r9
    r8 = v15114;

    // 0x142457bce: xor r8, rdi
    r8 = v15167;

    // 0x142457bd5: mov rcx, r8
    rcx = v15178;

    // 0x142457bd8: mov r9, r8
    r9 = v15178;

    // 0x142457bef: add r15, r13
    r15 = t353;

    // 0x142457bf8: mov rax, qword ptr [rbp - 0xe8]
    rax = v11960;

    // 0x142457c62: mov r10, qword ptr [rbp - 0x110]
    r10 = v13336;

    // 0x142457c69: mov r12, qword ptr [rbp - 0x108]
    r12 = v13534;

    // 0x142457c98: mov rdi, rax
    rdi = v15439;

    // 0x142457c9b: sub rdx, r13
    rdx = t354;

    // 0x142457c9e: mov rax, r11
    rax = v15006;

    // 0x142457ca1: sub rax, r13
    rax = t355;

    // 0x142457ca8: add rsi, rdx
    rsi = t356;

    // 0x142457cab: mov r8, qword ptr [rbp - 0x10]
    r8 = v14382;

    // 0x142457cb3: add r15, rsi
    r15 = v15225;

    // 0x142457cb6: mov r13, qword ptr [rbp - 0x148]
    r13 = v11344;

    // 0x142457cbd: add rdx, r13
    rdx = t357;

    // 0x142457cc0: sub rdx, rsi
    rdx = v15494;

    // 0x142457cc3: sub rax, rsi
    rax = v15458;

    // 0x142457cc6: mov r10, qword ptr [rbp - 0x68]
    r10 = v14680;

    // 0x142457cca: imul rdx, r10
    rdx = v15502;

    // 0x142457cce: add r15, rdx
    r15 = t358;

    // 0x142457cd1: sub rax, rdx
    rax = t359;

    // 0x142457cd4: mov r11, qword ptr [rbp - 0x78]
    r11 = v14830;

    // 0x142457cdc: add rax, r15
    rax = v15524;

    // 0x142457ced: mov rbx, qword ptr [rbp - 0x50]
    rbx = v12134;

    // 0x142457cf5: mov r12, r14
    r12 = v15048;

    // 0x142457cf8: mov rcx, r14
    rcx = v15048;

    // 0x142457cfb: imul rcx, rbx
    rcx = v15567;

    // 0x142457d28: mov rcx, rbx
    rcx = v15567;

    // 0x142457d43: mov r15, qword ptr [rbp - 0xe0]
    r15 = v13842;

    // 0x142457d4a: imul rax, r15
    rax = t360;

    // 0x142457d58: mov r14, rdi
    r14 = v15446;

    // 0x142457d5f: mov rcx, rbx
    rcx = v15623;

    // 0x142457d62: sub rcx, rax
    rcx = t361;

    // 0x142457d65: add rcx, rsi
    rcx = t362;

    // 0x142457d6d: lea rdi, [rax + rcx]
    rdi = v15633;

    // 0x142457d71: add rdx, rdi
    rdx = t363;

    // 0x142457d82: sub rsi, rdi
    rsi = t364;

    // 0x142457d85: mov rdi, qword ptr [rbp - 0x150]
    rdi = v11171;

    // 0x142457d8f: sub rdi, rax
    rdi = t365;

    // 0x142457d92: add rsi, rbx
    rsi = t366;

    // 0x142457d9c: sub rbx, rax
    rbx = t367;

    // 0x142457d9f: mov rax, rdi
    rax = v15701;

    // 0x142457da2: sub rax, rcx
    rax = v15733;

    // 0x142457da5: sub rbx, rcx
    rbx = v15725;

    // 0x142457da8: mov r9, qword ptr [rbp - 0x28]
    r9 = v14278;

    // 0x142457dac: imul rax, r9
    rax = t368;

    // 0x142457db0: add rdx, rax
    rdx = t369;

    // 0x142457db3: sub rsi, rax
    rsi = t370;

    // 0x142457db6: sub rbx, rax
    rbx = t371;

    // 0x142457dbd: add rdx, rsi
    rdx = v15757;

    // 0x142457dc0: sub rbx, rsi
    rbx = v15773;

    // 0x142457dc3: or r11, r10
    r11 = v15518;

    // 0x142457dca: imul rbx, r11
    rbx = v15793;

    // 0x142457dce: add rbx, rdx
    rbx = t372;

    // 0x142457dd1: mov rcx, r12
    rcx = v15573;

    // 0x142457dd4: imul rcx, r13
    rcx = v15492;

    // 0x142457de2: mov r11, qword ptr [rbp - 0x50]
    r11 = v12134;

    // 0x142457de6: mov rsi, r11
    rsi = v15839;

    // 0x142457df7: imul rax, rcx
    rax = t373;

    // 0x142457dfb: mov rdi, rax
    rdi = v15849;

    // 0x142457dfe: sub rdi, r13
    rdi = t374;

    // 0x142457e01: add rdi, rsi
    rdi = t375;

    // 0x142457e0e: imul rcx, rsi
    rcx = t376;

    // 0x142457e12: add rcx, r13
    rcx = t377;

    // 0x142457e15: imul rdi, r15
    rdi = t378;

    // 0x142457e19: mov r12, r15
    r12 = v15631;

    // 0x142457e1c: add rcx, rdi
    rcx = t379;

    // 0x142457e1f: sub rax, rdi
    rax = t380;

    // 0x142457e22: imul rsi, r13
    rsi = t381;

    // 0x142457e26: add rsi, rax
    rsi = t382;

    // 0x142457e33: imul r8, r13
    r8 = t383;

    // 0x142457e37: mov rdi, rax
    rdi = v15899;

    // 0x142457e3a: sub rax, r13
    rax = t384;

    // 0x142457e45: add rax, rdx
    rax = t385;

    // 0x142457e48: mov r13, qword ptr [rbp - 0x30]
    r13 = v12719;

    // 0x142457e50: add rcx, rsi
    rcx = v15891;

    // 0x142457e53: sub rdi, rsi
    rdi = v15925;

    // 0x142457e56: sub rax, rsi
    rax = v15950;

    // 0x142457e59: add r8, rdi
    r8 = t386;

    // 0x142457e5c: imul r8, r9
    r8 = t387;

    // 0x142457e60: add rcx, r8
    rcx = t388;

    // 0x142457e63: sub rax, r8
    rax = t389;

    // 0x142457e66: sub rdi, r8
    rdi = t390;

    // 0x142457e69: mov r9, qword ptr [rbp - 0x10]
    r9 = v14382;

    // 0x142457e71: add rcx, rax
    rcx = v16000;

    // 0x142457e74: sub rdi, rax
    rdi = v16016;

    // 0x142457e77: mov r15, qword ptr [rbp - 0x48]
    r15 = v15801;

    // 0x142457e7b: imul rdi, r15
    rdi = v16038;

    // 0x142457e7f: add rdi, rcx
    rdi = t391;

    // 0x142457e8c: mov rax, r11
    rax = v15839;

    // 0x142457e93: mov r11, qword ptr [rbp - 0x88]
    r11 = v11038;

    // 0x142457e9a: sub rax, r11
    rax = v16064;

    // 0x142457eaa: imul rax, qword ptr [rbp - 0x18]
    rax = v16080;

    // 0x142457ec4: imul rdx, r12
    rdx = t392;

    // 0x142457ecc: sub rcx, rdx
    rcx = t393;

    // 0x142457ecf: mov rsi, rcx
    rsi = v16116;

    // 0x142457ed2: sub rsi, r11
    rsi = v16124;

    // 0x142457ed5: add rsi, r8
    rsi = t394;

    // 0x142457ed8: sub rsi, rax
    rsi = t395;

    // 0x142457edb: add r10, rcx
    r10 = t396;

    // 0x142457ede: sub rcx, rax
    rcx = t397;

    // 0x142457ee1: add rax, r11
    rax = v16088;

    // 0x142457ee4: add rax, rdx
    rax = t398;

    // 0x142457eeb: sub r10, rsi
    r10 = v16150;

    // 0x142457eee: sub rcx, rsi
    rcx = v16158;

    // 0x142457ef1: add rax, rsi
    rax = v16174;

    // 0x142457ef4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14278;

    // 0x142457ef8: or r9, rsi
    r9 = v16210;

    // 0x142457f02: imul r10, r9
    r10 = t399;

    // 0x142457f06: sub rcx, r10
    rcx = t400;

    // 0x142457f09: add rax, r10
    rax = t401;

    // 0x142457f16: add r8, rax
    r8 = t402;

    // 0x142457f19: imul rcx, r15
    rcx = v16234;

    // 0x142457f1d: add r8, rcx
    r8 = t403;

    // 0x142457f20: mov rdx, qword ptr [rbp - 0x138]
    rdx = v12657;

    // 0x142457f2e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v11186;

    // 0x142457f35: mov r10, qword ptr [rbp - 0x118]
    r10 = v13019;

    // 0x142457f3c: sub rcx, r10
    rcx = t404;

    // 0x142457f41: or rdx, qword ptr [rbp - 0xf0]
    rdx = t405;

    // 0x142457f48: setne al
    rax = t406;

    // 0x142457f4b: and eax, esi
    rax = t407;

    // 0x142457f4d: or rax, r15
    rax = t408;

    // 0x142457f50: imul rax, rcx
    rax = t409;

    // 0x142457f54: add rax, r10
    rax = t410;

    // 0x142457f64: mov r10, qword ptr [rbp - 0x168]
    r10 = v11686;

    // 0x142457f6e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v11645;

    // 0x142457f8a: mov r11, rsi
    r11 = v16382;

    // 0x142457f90: mov rsi, rdx
    rsi = v16402;

    // 0x142457fb8: or rsi, r10
    rsi = v16437;

    // 0x142457fe5: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8766;

    // 0x142457fec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v14965;

    // 0x142457ff3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15546;

    // 0x142458020: or r8, r10
    r8 = v16437;

    // 0x14245802d: add rcx, qword ptr [rbp - 0x38]
    rcx = t411;

    // 0x142458043: mov rcx, r9
    rcx = v16459;

    // 0x142458053: mov r11, qword ptr [rbp - 0x50]
    r11 = v12134;

    // 0x142458057: mov rbx, r11
    rbx = v16629;

    // 0x14245805e: sub rbx, qword ptr [rbp - 0x58]
    rbx = t412;

    // 0x142458062: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13132;

    // 0x142458066: imul rbx, rdi
    rbx = v16637;

    // 0x142458074: imul rax, rdi
    rax = v16651;

    // 0x142458089: imul r13, rdi
    r13 = v16668;

    // 0x14245808d: mov r9, rdi
    r9 = v16645;

    // 0x142458090: imul rdi, rdx
    rdi = v16619;

    // 0x1424580cb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v13842;

    // 0x1424580d6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11383;

    // 0x1424580da: imul r9, rsi
    r9 = v16767;

    // 0x1424580ec: imul r12, rsi
    r12 = t413;

    // 0x1424580fa: imul rsi, r9
    rsi = t414;

    // 0x1424580fe: add r12, rsi
    r12 = t415;

    // 0x142458101: mov r9, r12
    r9 = v16796;

    // 0x142458104: imul r9, rcx
    r9 = t416;

    // 0x142458108: mov r15, r11
    r15 = v16629;

    // 0x142458119: mov r14, qword ptr [rbp - 0x58]
    r14 = v11396;

    // 0x14245811d: add r14, rbx
    r14 = t417;

    // 0x142458124: sub r11, r14
    r11 = t418;

    // 0x142458127: imul r11, rcx
    r11 = t419;

    // 0x14245812b: mov r14, qword ptr [rbp - 0x20]
    r14 = v16592;

    // 0x14245812f: add r14, r13
    r14 = t420;

    // 0x142458132: imul r14, rcx
    r14 = t421;

    // 0x14245813a: imul rcx, rax
    rcx = t422;

    // 0x14245813e: add rdi, rcx
    rdi = t423;

    // 0x142458141: sub rdx, rdi
    rdx = t424;

    // 0x142458149: lea rdi, [rcx + rdx]
    rdi = v16876;

    // 0x14245814d: mov r14, qword ptr [rbp - 0x90]
    r14 = v16680;

    // 0x142458154: add r14, rdi
    r14 = t425;

    // 0x142458157: sub rax, rdi
    rax = t426;

    // 0x14245815a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16705;

    // 0x142458164: add rdi, qword ptr [rbp - 0x190]
    rdi = v16920;

    // 0x14245816b: sub r8, rcx
    r8 = t427;

    // 0x14245816e: sub rdi, rcx
    rdi = t428;

    // 0x142458171: sub r8, rdx
    r8 = v16938;

    // 0x142458174: sub rdi, rdx
    rdi = v16946;

    // 0x142458177: imul r8, qword ptr [rbp - 0x28]
    r8 = t429;

    // 0x14245817c: mov rcx, r14
    rcx = v16904;

    // 0x14245817f: add rcx, r8
    rcx = t430;

    // 0x142458182: sub rax, r8
    rax = t431;

    // 0x142458185: sub rdi, r8
    rdi = t432;

    // 0x14245818d: add rcx, rax
    rcx = v16976;

    // 0x142458190: sub rdi, rax
    rdi = v16992;

    // 0x142458193: imul rdi, qword ptr [rbp - 0x48]
    rdi = v17012;

    // 0x142458198: add rdi, rcx
    rdi = t433;

    // 0x14245819b: mov rax, qword ptr [rbp - 0xc0]
    rax = v8766;

    // 0x1424581b7: mov rcx, qword ptr [rbp - 0x180]
    rcx = v11370;

    // 0x1424581be: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16734;

    // 0x1424581c2: add rcx, rdx
    rcx = t434;

    // 0x1424581cd: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16749;

    // 0x1424581d1: imul rdx, rcx
    rdx = t435;

    // 0x1424581d5: add r15, rdx
    r15 = t436;

    // 0x1424581d8: sub rax, rdx
    rax = t437;

    // 0x1424581db: sub rcx, rdx
    rcx = t438;

    // 0x1424581de: mov r8, qword ptr [rbp - 0x30]
    r8 = v12719;

    // 0x1424581e6: add r15, rax
    r15 = v17081;

    // 0x1424581e9: sub rcx, rax
    rcx = v17097;

    // 0x1424581ec: mov rdi, rcx
    rdi = v17119;

    // 0x1424581ef: mov rax, qword ptr [rbp - 0x18]
    rax = v16769;

    // 0x1424581fd: imul rax, rcx
    rax = t439;

    // 0x142458201: mov r14, qword ptr [rbp - 0x60]
    r14 = v11383;

    // 0x142458205: add rax, r14
    rax = t440;

    // 0x142458208: imul r14, rcx
    r14 = t441;

    // 0x14245820c: sub rsi, r9
    rsi = t442;

    // 0x14245820f: add r14, rsi
    r14 = t443;

    // 0x142458216: add r9, r14
    r9 = v16806;

    // 0x142458219: sub r12, r9
    r12 = t444;

    // 0x14245821c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16212;

    // 0x142458223: imul r12, rcx
    r12 = t445;

    // 0x142458227: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15801;

    // 0x14245822b: or rcx, rdx
    rcx = t446;

    // 0x14245822e: imul rdi, rcx
    rdi = t447;

    // 0x142458232: add rdi, r15
    rdi = t448;

    // 0x142458235: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8766;

    // 0x142458243: add rax, r9
    rax = t449;

    // 0x142458246: sub rsi, r14
    rsi = v17151;

    // 0x142458249: add rax, r12
    rax = t450;

    // 0x14245824c: sub rsi, r12
    rsi = t451;

    // 0x14245824f: mov rdi, rdx
    rdi = v17193;

    // 0x142458252: imul rsi, rdx
    rsi = v17251;

    // 0x142458256: add rsi, rax
    rsi = t452;

    // 0x142458260: mov r14, rcx
    r14 = v17214;

    // 0x142458263: mov rdx, qword ptr [rbp - 0x40]
    rdx = v15639;

    // 0x14245826b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v16820;

    // 0x14245826f: sub r10, rsi
    r10 = t453;

    // 0x142458272: sub r10, r11
    r10 = t454;

    // 0x142458279: mov r15, r8
    r15 = v17105;

    // 0x14245827c: add r10, r11
    r10 = v16847;

    // 0x14245827f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v11396;

    // 0x14245828d: imul rcx, rax
    rcx = t455;

    // 0x14245829f: add rbx, r10
    rbx = t456;

    // 0x1424582a2: sub rdx, r10
    rdx = t457;

    // 0x1424582a5: lea rax, [r10 + rsi]
    rax = t458;

    // 0x1424582a9: sub rdx, rsi
    rdx = t459;

    // 0x1424582ac: sub rcx, rbx
    rcx = t460;

    // 0x1424582af: mov r8, qword ptr [rbp - 0x28]
    r8 = v14278;

    // 0x1424582b3: imul rcx, r8
    rcx = t461;

    // 0x1424582b7: add rax, rcx
    rax = t462;

    // 0x1424582ba: sub rdx, rcx
    rdx = t463;

    // 0x1424582bd: add rcx, rbx
    rcx = t464;

    // 0x1424582c0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14382;

    // 0x1424582c8: add rax, rdx
    rax = v17378;

    // 0x1424582cb: add rcx, rdx
    rcx = v17394;

    // 0x1424582ce: neg rcx
    rcx = t465;

    // 0x1424582d1: imul rcx, rdi
    rcx = v17424;

    // 0x1424582d5: add rcx, rax
    rcx = t466;

    // 0x1424582df: mov al, byte ptr [rbp - 1]
    rax = t467;

    // 0x1424582e2: not al
    rax = t468;

    // 0x1424582e4: or al, byte ptr [rbp - 2]
    rax = t468;

    // 0x1424582e7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11156;

    // 0x1424582ee: mov rdx, qword ptr [rbp - 0x188]
    rdx = v11409;

    // 0x1424582f5: sub rdx, rcx
    rdx = t469;

    // 0x1424582fe: mov r9, qword ptr [rbp - 0x78]
    r9 = v14830;

    // 0x142458302: or rax, r9
    rax = v17487;

    // 0x142458309: add rax, rcx
    rax = v17466;

    // 0x142458324: mov r11, qword ptr [rbp - 0x20]
    r11 = v16861;

    // 0x142458328: sub r13, r11
    r13 = t470;

    // 0x14245832b: add rax, r13
    rax = t471;

    // 0x142458332: mov rcx, qword ptr [rbp - 0x130]
    rcx = v14307;

    // 0x142458339: add rcx, r13
    rcx = t472;

    // 0x14245833c: sub rcx, rax
    rcx = v17553;

    // 0x14245833f: mov rdx, rcx
    rdx = v17561;

    // 0x14245834c: add rcx, rdx
    rcx = t473;

    // 0x14245834f: imul rcx, r8
    rcx = t474;

    // 0x142458353: mov rdx, qword ptr [rbp - 0x128]
    rdx = v14400;

    // 0x14245835a: add rdx, r13
    rdx = t475;

    // 0x14245835d: sub rdx, rax
    rdx = v17587;

    // 0x142458360: sub rdx, rcx
    rdx = t476;

    // 0x142458363: mov rdi, rdx
    rdi = v17603;

    // 0x142458370: add rdx, rdi
    rdx = t477;

    // 0x142458373: add r13, qword ptr [rbp - 0xc8]
    r13 = t478;

    // 0x14245837e: mov rdi, rsi
    rdi = v17402;

    // 0x142458381: sub r13, rax
    r13 = v17623;

    // 0x142458384: sub r13, rcx
    r13 = t479;

    // 0x142458387: sub r13, rdx
    r13 = v17645;

    // 0x142458394: add rsi, r13
    rsi = t480;

    // 0x142458397: mov r10, qword ptr [rbp - 0xb8]
    r10 = v16653;

    // 0x1424583a5: add r10, r11
    r10 = t481;

    // 0x1424583a8: add r10, rax
    r10 = v17681;

    // 0x1424583ab: add r10, rcx
    r10 = t482;

    // 0x1424583ae: add r10, rdx
    r10 = v17697;

    // 0x1424583bb: add rax, r10
    rax = t483;

    // 0x1424583c2: add rax, rsi
    rax = v17715;

    // 0x1424583de: mov rax, qword ptr [rbp - 0x170]
    rax = v13136;

    // 0x1424583e5: imul rsi, rax
    rsi = v17750;

    // 0x1424583f6: imul rcx, r8
    rcx = t484;

    // 0x142458404: imul rax, rdx
    rax = v17778;

    // 0x142458408: sub rsi, rcx
    rsi = t485;

    // 0x14245840b: add rdx, rsi
    rdx = t486;

    // 0x142458412: sub rsi, rdx
    rsi = v17784;

    // 0x142458415: mov r8, rdx
    r8 = v17800;

    // 0x142458422: add rdx, rsi
    rdx = t487;

    // 0x142458425: imul rdx, qword ptr [rbp - 0x68]
    rdx = v17816;

    // 0x14245842a: sub rsi, rdx
    rsi = t488;

    // 0x14245842d: mov rdi, rsi
    rdi = v17828;

    // 0x14245843a: add rsi, rdi
    rsi = t489;

    // 0x142458448: add rax, rcx
    rax = t490;

    // 0x14245844b: add rax, r8
    rax = v17860;

    // 0x14245844e: add rax, rdx
    rax = t491;

    // 0x142458451: add rax, rsi
    rax = v17876;

    // 0x14245845e: add rcx, rax
    rcx = t492;

    // 0x142458461: add rcx, qword ptr [rbp - 0x70]
    rcx = t493;

    // 0x142458465: mov r12, r14
    r12 = v17284;

    // 0x14245846f: pop rbp
    rbp = v8776;

    // 0x140415c0c: mov rsp, r12
    rsp = v17910;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16509;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6808;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v15823;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7102;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16052;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7290;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16264;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7686;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16328;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v17024;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v17206;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v17265;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v17436;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17500;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v17938;

    // 0x1401b0df3: mov r8, rcx
    r8 = v17938;

    // 0x1401b0df6: imul r8, rax
    r8 = t494;

    // 0x1401b0dfa: mov r14, r8
    r14 = v18090;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t495;

    // 0x1401b0e01: mov rcx, r8
    rcx = v18090;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t496;

    // 0x1401b0e08: mov r15, r14
    r15 = v18096;

    // 0x1401b0e0b: shr r15, cl
    r15 = t497;

    // 0x1401b0e17: xor r15, r8
    r15 = t498;

    // 0x1401b0e1a: imul r15, rax
    r15 = t499;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t500;

    // 0x1401b0e21: shr r14, cl
    r14 = t501;

    // 0x1401b0e24: xor r14, r8
    r14 = t502;

    // 0x1401b0e27: imul r14, rax
    r14 = t503;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t504;

    // 0x1401b0e38: imul rcx, r14
    rcx = t505;

    // 0x1401b0e46: xor rax, rcx
    rax = t506;

    // 0x1401b0e51: sub r8, rcx
    r8 = v18189;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t507;

    // 0x1401b0e69: neg rcx
    rcx = t508;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t509;

    // 0x1401b0e89: xor r8, rcx
    r8 = t510;

    // 0x1401b0e96: imul rcx, r15
    rcx = t511;

    // 0x1401b0ea1: neg rcx
    rcx = t512;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t513;

    // 0x1401b0eba: imul rcx, r14
    rcx = t514;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t515;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v18297;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v18285;

    // 0x14027c200: mov rax, rcx
    rax = v18312;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t516;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t517;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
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
    *(uint8_t*)0x7fff001fee77 = t525;
    *(uint8_t*)0x7fff001fee76 = t526;
    *(uint8_t*)0x7fff001fee75 = t527;
    *(uint8_t*)0x7fff001fee74 = t528;
    *(uint8_t*)0x7fff001fee73 = t529;
    *(uint8_t*)0x7fff001fee72 = t530;
    *(uint8_t*)0x7fff001fee71 = t531;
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
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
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
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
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
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t553;
    *(uint8_t*)0x7fff001fef2e = t554;
    *(uint8_t*)0x7fff001fef2d = t555;
    *(uint8_t*)0x7fff001fef2c = t556;
    *(uint8_t*)0x7fff001fef2b = t557;
    *(uint8_t*)0x7fff001fef2a = t558;
    *(uint8_t*)0x7fff001fef29 = t559;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t560;
    *(uint8_t*)0x7fff001fef3e = t561;
    *(uint8_t*)0x7fff001fef3d = t562;
    *(uint8_t*)0x7fff001fef3c = t563;
    *(uint8_t*)0x7fff001fef3b = t564;
    *(uint8_t*)0x7fff001fef3a = t565;
    *(uint8_t*)0x7fff001fef39 = t566;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t567;
    *(uint8_t*)0x7fff001fef46 = t568;
    *(uint8_t*)0x7fff001fef45 = t569;
    *(uint8_t*)0x7fff001fef44 = t570;
    *(uint8_t*)0x7fff001fef43 = t571;
    *(uint8_t*)0x7fff001fef42 = t572;
    *(uint8_t*)0x7fff001fef41 = t573;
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
    *(uint8_t*)0x7fff001fef67 = t574;
    *(uint8_t*)0x7fff001fef66 = t575;
    *(uint8_t*)0x7fff001fef65 = t576;
    *(uint8_t*)0x7fff001fef64 = t577;
    *(uint8_t*)0x7fff001fef63 = t578;
    *(uint8_t*)0x7fff001fef62 = t579;
    *(uint8_t*)0x7fff001fef61 = t580;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t581;
    *(uint8_t*)0x7fff001fef96 = t582;
    *(uint8_t*)0x7fff001fef95 = t583;
    *(uint8_t*)0x7fff001fef94 = t584;
    *(uint8_t*)0x7fff001fef93 = t585;
    *(uint8_t*)0x7fff001fef92 = t586;
    *(uint8_t*)0x7fff001fef91 = t587;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t588;
    *(uint8_t*)0x7fff001fef9e = t589;
    *(uint8_t*)0x7fff001fef9d = t590;
    *(uint8_t*)0x7fff001fef9c = t591;
    *(uint8_t*)0x7fff001fef9b = t592;
    *(uint8_t*)0x7fff001fef9a = t593;
    *(uint8_t*)0x7fff001fef99 = t594;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t595;
    *(uint8_t*)0x7fff001fefb6 = t596;
    *(uint8_t*)0x7fff001fefb5 = t597;
    *(uint8_t*)0x7fff001fefb4 = t598;
    *(uint8_t*)0x7fff001fefb3 = t599;
    *(uint8_t*)0x7fff001fefb2 = t600;
    *(uint8_t*)0x7fff001fefb1 = t601;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f6289: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142438842: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142438853: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14189c919: push rbp
    *(uint8_t*)0x7fff001fee37 = t574;
    *(uint8_t*)0x7fff001fee36 = t575;
    *(uint8_t*)0x7fff001fee35 = t576;
    *(uint8_t*)0x7fff001fee34 = t577;
    *(uint8_t*)0x7fff001fee33 = t578;
    *(uint8_t*)0x7fff001fee32 = t579;
    *(uint8_t*)0x7fff001fee31 = t580;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14189c970: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xa649d1bc4f48c560;

    // 0x14189c97a: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2856;

    // 0x14189c986: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t602;
    *(uint8_t*)0x7fff001fed8e = t603;
    *(uint8_t*)0x7fff001fed8d = t604;
    *(uint8_t*)0x7fff001fed8c = t605;
    *(uint8_t*)0x7fff001fed8b = t606;
    *(uint8_t*)0x7fff001fed8a = t607;
    *(uint8_t*)0x7fff001fed89 = t608;
    *(uint64_t*)0x7fff001fed88 = v2871;

    // 0x14189c99a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe48ac2c690c37744;

    // 0x14189c9a1: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2901;

    // 0x14189c9b2: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xe48ac2c690c37743;

    // 0x14189c9b9: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2931;

    // 0x14189c9fb: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2944;

    // 0x14189ca09: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t609;
    *(uint8_t*)0x7fff001fed1e = t610;
    *(uint8_t*)0x7fff001fed1d = t611;
    *(uint8_t*)0x7fff001fed1c = t612;
    *(uint8_t*)0x7fff001fed1b = t613;
    *(uint8_t*)0x7fff001fed1a = t614;
    *(uint8_t*)0x7fff001fed19 = t615;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x14189ca13: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3032;

    // 0x14189ca1e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t616;
    *(uint8_t*)0x7fff001fedf6 = t617;
    *(uint8_t*)0x7fff001fedf5 = t618;
    *(uint8_t*)0x7fff001fedf4 = t619;
    *(uint8_t*)0x7fff001fedf3 = t620;
    *(uint8_t*)0x7fff001fedf2 = t621;
    *(uint8_t*)0x7fff001fedf1 = t622;
    *(uint64_t*)0x7fff001fedf0 = v3045;

    // 0x14189ca26: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t623;
    *(uint8_t*)0x7fff001fee16 = t624;
    *(uint8_t*)0x7fff001fee15 = t625;
    *(uint8_t*)0x7fff001fee14 = t626;
    *(uint8_t*)0x7fff001fee13 = t627;
    *(uint8_t*)0x7fff001fee12 = t628;
    *(uint8_t*)0x7fff001fee11 = t629;
    *(uint64_t*)0x7fff001fee10 = v3058;

    // 0x14189ca2e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3071;

    // 0x14189ca36: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t630;
    *(uint8_t*)0x7fff001fede6 = t631;
    *(uint8_t*)0x7fff001fede5 = t632;
    *(uint8_t*)0x7fff001fede4 = t633;
    *(uint8_t*)0x7fff001fede3 = t634;
    *(uint8_t*)0x7fff001fede2 = t635;
    *(uint8_t*)0x7fff001fede1 = t636;
    *(uint64_t*)0x7fff001fede0 = v3084;

    // 0x14189ca41: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t637;
    *(uint8_t*)0x7fff001fed9e = t638;
    *(uint8_t*)0x7fff001fed9d = t639;
    *(uint8_t*)0x7fff001fed9c = t640;
    *(uint8_t*)0x7fff001fed9b = t641;
    *(uint8_t*)0x7fff001fed9a = t642;
    *(uint8_t*)0x7fff001fed99 = t643;
    *(uint64_t*)0x7fff001fed98 = v3097;

    // 0x14189ca4f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3110;

    // 0x14189ca5d: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3123;

    // 0x14189ca6b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t644;
    *(uint8_t*)0x7fff001fed86 = t645;
    *(uint8_t*)0x7fff001fed85 = t646;
    *(uint8_t*)0x7fff001fed84 = t647;
    *(uint8_t*)0x7fff001fed83 = t648;
    *(uint8_t*)0x7fff001fed82 = t649;
    *(uint8_t*)0x7fff001fed81 = t650;
    *(uint64_t*)0x7fff001fed80 = v3136;

    // 0x14189ca79: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t651;
    *(uint8_t*)0x7fff001fed0e = t652;
    *(uint8_t*)0x7fff001fed0d = t653;
    *(uint8_t*)0x7fff001fed0c = t654;
    *(uint8_t*)0x7fff001fed0b = t655;
    *(uint8_t*)0x7fff001fed0a = t656;
    *(uint8_t*)0x7fff001fed09 = t657;
    *(uint64_t*)0x7fff001fed08 = v3149;

    // 0x14189ca87: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3162;

    // 0x14189ca95: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t658;
    *(uint8_t*)0x7fff001fedb6 = t659;
    *(uint8_t*)0x7fff001fedb5 = t660;
    *(uint8_t*)0x7fff001fedb4 = t661;
    *(uint8_t*)0x7fff001fedb3 = t662;
    *(uint8_t*)0x7fff001fedb2 = t663;
    *(uint8_t*)0x7fff001fedb1 = t664;
    *(uint64_t*)0x7fff001fedb0 = v3175;

    // 0x14189caa0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x14189caab: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t665;
    *(uint8_t*)0x7fff001fecfe = t666;
    *(uint8_t*)0x7fff001fecfd = t667;
    *(uint8_t*)0x7fff001fecfc = t668;
    *(uint8_t*)0x7fff001fecfb = t669;
    *(uint8_t*)0x7fff001fecfa = t670;
    *(uint8_t*)0x7fff001fecf9 = t671;
    *(uint64_t*)0x7fff001fecf8 = v3201;

    // 0x14189cab9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t672;
    *(uint8_t*)0x7fff001fecf6 = t673;
    *(uint8_t*)0x7fff001fecf5 = t674;
    *(uint8_t*)0x7fff001fecf4 = t675;
    *(uint8_t*)0x7fff001fecf3 = t676;
    *(uint8_t*)0x7fff001fecf2 = t677;
    *(uint8_t*)0x7fff001fecf1 = t678;
    *(uint64_t*)0x7fff001fecf0 = v3214;

    // 0x14189caca: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed68 = v2986;

    // 0x14189cb06: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t679;
    *(uint8_t*)0x7fff001fed16 = t680;
    *(uint8_t*)0x7fff001fed15 = t681;
    *(uint8_t*)0x7fff001fed14 = t682;
    *(uint8_t*)0x7fff001fed13 = t683;
    *(uint8_t*)0x7fff001fed12 = t684;
    *(uint8_t*)0x7fff001fed11 = t685;
    *(uint64_t*)0x7fff001fed10 = v3291;

    // 0x14189cb17: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed6f = t679;
    *(uint8_t*)0x7fff001fed6e = t680;
    *(uint8_t*)0x7fff001fed6d = t681;
    *(uint8_t*)0x7fff001fed6c = t682;
    *(uint8_t*)0x7fff001fed6b = t683;
    *(uint8_t*)0x7fff001fed6a = t684;
    *(uint8_t*)0x7fff001fed69 = t685;
    *(uint64_t*)0x7fff001fed68 = v3291;

    // 0x14189cb27: cmp r14, rax
    *(bytes<0>*)<sym> = 0x7698cef7b9f8ccda;

    // 0x14189cb2d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3336;

    // 0x14189cb43: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t686;
    *(uint8_t*)0x7fff001fedee = t687;
    *(uint8_t*)0x7fff001feded = t688;
    *(uint8_t*)0x7fff001fedec = t689;
    *(uint8_t*)0x7fff001fedeb = t690;
    *(uint8_t*)0x7fff001fedea = t691;
    *(uint8_t*)0x7fff001fede9 = t692;
    *(uint64_t*)0x7fff001fede8 = v3353;

    // 0x14189cb6f: cmp r11, rcx
    *(bytes<0>*)<sym> = t693;

    // 0x14189cb72: adc esi, 0
    *(bytes<0>*)<sym> = t694;

    // 0x14189cc89: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x14189cca8: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfffffc9f;

    // 0x14189ccb1: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x49f;

    // 0x14189ccf1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3921;

    // 0x14189cd70: mov ecx, dword ptr [r11 + r15]
    *(bytes<0>*)<sym> = t695;

    // 0x14189cd83: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t696;
    *(uint8_t*)0x7fff001fedce = t697;
    *(uint8_t*)0x7fff001fedcd = t698;
    *(uint8_t*)0x7fff001fedcc = t699;
    *(uint8_t*)0x7fff001fedcb = t700;
    *(uint8_t*)0x7fff001fedca = t701;
    *(uint8_t*)0x7fff001fedc9 = t702;
    *(uint64_t*)0x7fff001fedc8 = v4089;

    // 0x14189cd87: sub ecx, edx
    *(bytes<0>*)<sym> = t703;

    // 0x14189cd8f: add ecx, edx
    *(bytes<0>*)<sym> = t704;

    // 0x14189cd9b: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed6b = t700;
    *(uint8_t*)0x7fff001fed6a = t701;
    *(uint8_t*)0x7fff001fed69 = t702;
    *(uint32_t*)0x7fff001fed68 = v4119;

    // 0x14189cdd6: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = v3309;
    *(uint8_t*)0x7fff001fed2e = v3310;
    *(uint8_t*)0x7fff001fed2d = v3311;
    *(uint8_t*)0x7fff001fed2c = v3312;
    *(uint8_t*)0x7fff001fed2b = v4131;
    *(uint8_t*)0x7fff001fed2a = v4132;
    *(uint8_t*)0x7fff001fed29 = v4133;
    *(uint64_t*)0x7fff001fed28 = v4188;

    // 0x14189ce11: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed6f = v3309;
    *(uint8_t*)0x7fff001fed6e = v3310;
    *(uint8_t*)0x7fff001fed6d = v3311;
    *(uint8_t*)0x7fff001fed6c = v3312;
    *(uint8_t*)0x7fff001fed6b = v4131;
    *(uint8_t*)0x7fff001fed6a = v4132;
    *(uint8_t*)0x7fff001fed69 = v4133;
    *(uint64_t*)0x7fff001fed68 = v4188;

    // 0x14189ce1f: mov eax, esi
    *(bytes<0>*)<sym> = t705;

    // 0x14189ce21: and eax, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x14189ce24: lea ecx, [rsi + 0x30]
    *(bytes<0>*)<sym> = t707;

    // 0x14189ce27: and ecx, r8d
    *(bytes<0>*)<sym> = t708;

    // 0x14189ce34: mov esi, edx
    *(bytes<0>*)<sym> = t709;

    // 0x14189ce36: and esi, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x14189ce39: cmp ecx, eax
    *(bytes<0>*)<sym> = t711;

    // 0x14189ce3b: adc edx, 0
    *(bytes<0>*)<sym> = t712;

    // 0x14189ce47: and eax, r8d
    *(bytes<0>*)<sym> = t713;

    // 0x14189ce51: cmp eax, esi
    *(bytes<0>*)<sym> = t714;

    // 0x14189ce53: adc edx, 0
    *(bytes<0>*)<sym> = t715;

    // 0x14189cf0e: mov qword ptr [rax + r11], rcx
    *(uint64_t*)0x7fff001fed68 = v4565;

    // 0x14189cfe9: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v4824;

    // 0x14189d03f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe035c8fb4f38fdf2;

    // 0x14189d04f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4940;

    // 0x14189d106: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5153;

    // 0x14189d11e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t716;
    *(uint8_t*)0x7fff001fed56 = t717;
    *(uint8_t*)0x7fff001fed55 = t718;
    *(uint8_t*)0x7fff001fed54 = t719;
    *(uint8_t*)0x7fff001fed53 = t720;
    *(uint8_t*)0x7fff001fed52 = t721;
    *(uint8_t*)0x7fff001fed51 = t722;
    *(uint64_t*)0x7fff001fed50 = v5185;

    // 0x14189d135: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = v3309;
    *(uint8_t*)0x7fff001fed66 = v3310;
    *(uint8_t*)0x7fff001fed65 = v3311;
    *(uint8_t*)0x7fff001fed64 = v3312;
    *(uint8_t*)0x7fff001fed63 = v4131;
    *(uint8_t*)0x7fff001fed62 = v4132;
    *(uint8_t*)0x7fff001fed61 = v4133;
    *(uint64_t*)0x7fff001fed60 = v4520;

    // 0x14189d172: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t723;
    *(uint8_t*)0x7fff001fed5e = t724;
    *(uint8_t*)0x7fff001fed5d = t725;
    *(uint8_t*)0x7fff001fed5c = t726;
    *(uint8_t*)0x7fff001fed5b = t727;
    *(uint8_t*)0x7fff001fed5a = t728;
    *(uint8_t*)0x7fff001fed59 = t729;
    *(uint64_t*)0x7fff001fed58 = v5292;

    // 0x14189d1aa: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5356;

    // 0x14189d1b8: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t730;
    *(uint8_t*)0x7fff001fed3e = t731;
    *(uint8_t*)0x7fff001fed3d = t732;
    *(uint8_t*)0x7fff001fed3c = t733;
    *(uint8_t*)0x7fff001fed3b = t734;
    *(uint8_t*)0x7fff001fed3a = t735;
    *(uint8_t*)0x7fff001fed39 = t736;
    *(uint64_t*)0x7fff001fed38 = v5385;

    // 0x14189d29e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5651;

    // 0x14189d2e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c0fa556ead0f184;

    // 0x14189d2fb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5758;

    // 0x14189d32e: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5829;

    // 0x14189d436: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v4553;

    // 0x14189d465: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6182;

    // 0x14189d4b1: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6228;

    // 0x14189d4b8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6310;

    // 0x14189d551: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6486;

    // 0x14189d563: mov edx, r11d
    *(bytes<0>*)<sym> = t737;

    // 0x14189d56b: and edx, esi
    *(bytes<0>*)<sym> = t738;

    // 0x14189d574: lea ecx, [r11 + r13]
    *(bytes<0>*)<sym> = t739;

    // 0x14189d578: and ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x14189d581: mov edi, r12d
    *(bytes<0>*)<sym> = t741;

    // 0x14189d584: and edi, esi
    *(bytes<0>*)<sym> = t742;

    // 0x14189d594: cmp edx, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x14189d59a: add r10d, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14189d59d: add r12d, r10d
    *(bytes<0>*)<sym> = t745;

    // 0x14189d5a0: and eax, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x14189d5b5: add r12d, r11d
    *(bytes<0>*)<sym> = t747;

    // 0x14189d5ba: cmp edi, eax
    *(bytes<0>*)<sym> = t748;

    // 0x14189d5c1: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t749;

    // 0x14189d5cb: and eax, esi
    *(bytes<0>*)<sym> = t750;

    // 0x14189d5cd: or eax, edx
    *(bytes<0>*)<sym> = t751;

    // 0x14189d5cf: add eax, r12d
    *(bytes<0>*)<sym> = t752;

    // 0x14189d60f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6786;

    // 0x14189d621: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6818;

    // 0x14189d659: imul ecx, dword ptr [rbp - 0x80], 0xb77852f9
    *(bytes<0>*)<sym> = t753;

    // 0x14189d6a7: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v6989;

    // 0x14189d6ab: mov qword ptr [r13 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t754;
    *(uint8_t*)0x7fff001fee4e = t755;
    *(uint8_t*)0x7fff001fee4d = t756;
    *(uint8_t*)0x7fff001fee4c = t757;
    *(uint8_t*)0x7fff001fee4b = t758;
    *(uint8_t*)0x7fff001fee4a = t759;
    *(uint8_t*)0x7fff001fee49 = t760;
    *(uint64_t*)0x7fff001fee48 = v6508;

    // 0x14189d6af: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t761;
    *(uint8_t*)0x7fff001fee76 = t762;
    *(uint8_t*)0x7fff001fee75 = t763;
    *(uint8_t*)0x7fff001fee74 = t764;
    *(uint8_t*)0x7fff001fee73 = t765;
    *(uint8_t*)0x7fff001fee72 = t766;
    *(uint8_t*)0x7fff001fee71 = t767;
    *(uint64_t*)0x7fff001fee70 = v6808;

    // 0x14189d6b3: mov qword ptr [r13 + 0x48], r8
    *(uint64_t*)0x7fff001fee88 = v6970;

    // 0x14189d6c0: movzx eax, cl
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x14189d6c3: and r14d, eax
    *(bytes<0>*)<sym> = t770;

    // 0x14189d6d2: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t771;
    *(uint8_t*)0x7fff001fedde = t772;
    *(uint8_t*)0x7fff001feddd = t773;
    *(uint8_t*)0x7fff001feddc = t774;
    *(uint8_t*)0x7fff001feddb = t775;
    *(uint8_t*)0x7fff001fedda = t776;
    *(uint8_t*)0x7fff001fedd9 = t777;
    *(uint64_t*)0x7fff001fedd8 = v7074;

    // 0x14189d6ed: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t778;
    *(uint8_t*)0x7fff001fee96 = t779;
    *(uint8_t*)0x7fff001fee95 = t780;
    *(uint8_t*)0x7fff001fee94 = t781;
    *(uint8_t*)0x7fff001fee93 = t782;
    *(uint8_t*)0x7fff001fee92 = t783;
    *(uint8_t*)0x7fff001fee91 = t784;
    *(uint64_t*)0x7fff001fee90 = v7102;

    // 0x14189d6f5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7121;

    // 0x14189d704: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7136;

    // 0x14189d727: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7166;

    // 0x14189d732: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v7189;

    // 0x14189d77f: mov qword ptr [r13 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t785;
    *(uint8_t*)0x7fff001feece = t786;
    *(uint8_t*)0x7fff001feecd = t787;
    *(uint8_t*)0x7fff001feecc = t788;
    *(uint8_t*)0x7fff001feecb = t789;
    *(uint8_t*)0x7fff001feeca = t790;
    *(uint8_t*)0x7fff001feec9 = t791;
    *(uint64_t*)0x7fff001feec8 = v7250;

    // 0x14189d7a6: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t792;
    *(uint8_t*)0x7fff001fef2e = t793;
    *(uint8_t*)0x7fff001fef2d = t794;
    *(uint8_t*)0x7fff001fef2c = t795;
    *(uint8_t*)0x7fff001fef2b = t796;
    *(uint8_t*)0x7fff001fef2a = t797;
    *(uint8_t*)0x7fff001fef29 = t798;
    *(uint64_t*)0x7fff001fef28 = v7290;

    // 0x14189d7c5: imul r8d, edi, 0xe49e78ef
    *(bytes<0>*)<sym> = t799;

    // 0x14189d87b: mov qword ptr [rsi + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7540;

    // 0x14189d8f6: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t800;
    *(uint8_t*)0x7fff001fef3e = t801;
    *(uint8_t*)0x7fff001fef3d = t802;
    *(uint8_t*)0x7fff001fef3c = t803;
    *(uint8_t*)0x7fff001fef3b = t804;
    *(uint8_t*)0x7fff001fef3a = t805;
    *(uint8_t*)0x7fff001fef39 = t806;
    *(uint64_t*)0x7fff001fef38 = v7686;

    // 0x14189d91b: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t807;
    *(uint8_t*)0x7fff001fef46 = t808;
    *(uint8_t*)0x7fff001fef45 = t809;
    *(uint8_t*)0x7fff001fef44 = t810;
    *(uint8_t*)0x7fff001fef43 = t811;
    *(uint8_t*)0x7fff001fef42 = t812;
    *(uint8_t*)0x7fff001fef41 = t813;
    *(uint64_t*)0x7fff001fef40 = v7715;

    // 0x14189d9c1: mov qword ptr [rsi + 0x108], rbx
    *(uint64_t*)0x7fff001fef48 = v7894;

    // 0x14189d9e4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7925;

    // 0x14189da38: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7996;

    // 0x14189da67: imul edx, r15d, 0x5a246ff5
    *(bytes<0>*)<sym> = t814;

    // 0x14189dad3: mov qword ptr [r8 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t815;
    *(uint8_t*)0x7fff001fef66 = t816;
    *(uint8_t*)0x7fff001fef65 = t817;
    *(uint8_t*)0x7fff001fef64 = t818;
    *(uint8_t*)0x7fff001fef63 = t819;
    *(uint8_t*)0x7fff001fef62 = t820;
    *(uint8_t*)0x7fff001fef61 = t821;
    *(uint64_t*)0x7fff001fef60 = v8159;

    // 0x14189db4b: mov qword ptr [r8 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t822;
    *(uint8_t*)0x7fff001fef96 = t823;
    *(uint8_t*)0x7fff001fef95 = t824;
    *(uint8_t*)0x7fff001fef94 = t825;
    *(uint8_t*)0x7fff001fef93 = t826;
    *(uint8_t*)0x7fff001fef92 = t827;
    *(uint8_t*)0x7fff001fef91 = t828;
    *(uint64_t*)0x7fff001fef90 = v8284;

    // 0x14189dbb3: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t829;
    *(uint8_t*)0x7fff001fef9e = t830;
    *(uint8_t*)0x7fff001fef9d = t831;
    *(uint8_t*)0x7fff001fef9c = t832;
    *(uint8_t*)0x7fff001fef9b = t833;
    *(uint8_t*)0x7fff001fef9a = t834;
    *(uint8_t*)0x7fff001fef99 = t835;
    *(uint64_t*)0x7fff001fef98 = v8397;

    // 0x14189dbd3: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v8432;

    // 0x14189dc55: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8579;

    // 0x142456921: push rbp
    *(uint8_t*)0x7fff001fee37 = t843;
    *(uint8_t*)0x7fff001fee36 = t844;
    *(uint8_t*)0x7fff001fee35 = t845;
    *(uint8_t*)0x7fff001fee34 = t846;
    *(uint8_t*)0x7fff001fee33 = t847;
    *(uint8_t*)0x7fff001fee32 = t848;
    *(uint8_t*)0x7fff001fee31 = t849;
    *(uint64_t*)0x7fff001fee30 = v8776;

    // 0x142456934: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8803;

    // 0x142456940: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8816;

    // 0x14245694f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8829;

    // 0x14245696a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x88b1e251eb820f9;

    // 0x14245696d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14245697d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x88b1e251eb820fa;

    // 0x142456984: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8882;

    // 0x142456992: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8897;

    // 0x1424569b0: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v8946;

    // 0x1424569cd: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x1424569e9: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8973;

    // 0x1424569f2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9021;

    // 0x142456a1b: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142456a2c: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456a36: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456a5a: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142456a62: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142456aa1: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v8766;

    // 0x142456ad2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9387;

    // 0x142456adc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9407;

    // 0x142456ae8: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456aee: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x142456b17: cmp dword ptr [rbp - 0x38], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b1d: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b48: cmp word ptr [rbp - 0x58], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b57: test edi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b67: cmp bx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456b74: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456c05: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0xf650;

    // 0x142456c1c: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456c29: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456c2b: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x326c;

    // 0x142456c37: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9916;

    // 0x142456c80: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x142456cc8: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0xa6b;

    // 0x142456cd6: test ax, ax
    *(bytes<0>*)<sym> = 0x7;

    // 0x142456ce2: cmp word ptr [rbp - 0x10], r13w
    *(bytes<0>*)<sym> = 0xfff9;

    // 0x142456cf2: test bx, bx
    *(bytes<0>*)<sym> = 0x8;

    // 0x142456cfb: cmp r11w, r13w
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x142456d34: cmp dx, r11w
    *(bytes<0>*)<sym> = 0xf800;

    // 0x142456d3f: cmp dx, r13w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x142456d6f: cmp dx, r8w
    *(bytes<0>*)<sym> = 0xa;

    // 0x142456d83: cmp dx, ax
    *(bytes<0>*)<sym> = 0x4;

    // 0x142456e11: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x41c000;

    // 0x142456e1f: cmp cx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456e27: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142456e41: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xff89c000;

    // 0x142456e54: cmp ax, bx
    *(bytes<0>*)<sym> = 0xce9f;

    // 0x142456e6e: cmp bx, si
    *(bytes<0>*)<sym> = 0xff13;

    // 0x142456eb2: cmp r8w, di
    *(bytes<0>*)<sym> = 0xc800;

    // 0x142456ebd: cmp bx, dx
    *(bytes<0>*)<sym> = 0x39c0;

    // 0x142456eee: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v11038;

    // 0x142456f0d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v11029;

    // 0x142456f30: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11100;

    // 0x142456f47: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11121;

    // 0x142456f55: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v11156;

    // 0x142456f7b: lea r9d, [rdi + r14]
    *(bytes<0>*)<sym> = t850;

    // 0x142456f7f: and r9d, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x142456f88: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t852;
    *(uint8_t*)0x7fff001fecbe = t853;
    *(uint8_t*)0x7fff001fecbd = t854;
    *(uint8_t*)0x7fff001fecbc = t855;
    *(uint8_t*)0x7fff001fecbb = t856;
    *(uint8_t*)0x7fff001fecba = t857;
    *(uint8_t*)0x7fff001fecb9 = t858;
    *(uint64_t*)0x7fff001fecb8 = v11186;

    // 0x142456f96: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0xd3;
    *(uint8_t*)0x7fff001fece6 = 0xcb;
    *(uint8_t*)0x7fff001fece5 = 0xa8;
    *(uint8_t*)0x7fff001fece4 = 0xaf;
    *(uint8_t*)0x7fff001fece3 = 0xd9;
    *(uint8_t*)0x7fff001fece2 = 0xc2;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v11171;

    // 0x142456fa3: cmp esi, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x142456fa9: add r10d, ebx
    *(bytes<0>*)<sym> = t860;

    // 0x142456fac: lea esi, [r10 + r12]
    *(bytes<0>*)<sym> = t861;

    // 0x142456fbf: and r13d, esi
    *(bytes<0>*)<sym> = t862;

    // 0x142456fc8: cmp r12d, r13d
    *(bytes<0>*)<sym> = t863;

    // 0x142456fce: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0xe1;
    *(uint8_t*)0x7fff001fed8d = 0x1b;
    *(uint8_t*)0x7fff001fed8c = 0x5;
    *(uint8_t*)0x7fff001fed8b = 0xe6;
    *(uint8_t*)0x7fff001fed8a = 0x57;
    *(uint8_t*)0x7fff001fed89 = 0x14;
    *(uint64_t*)0x7fff001fed88 = v11318;

    // 0x142456fd9: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t864;
    *(uint8_t*)0x7fff001fee16 = t865;
    *(uint8_t*)0x7fff001fee15 = t866;
    *(uint8_t*)0x7fff001fee14 = t867;
    *(uint8_t*)0x7fff001fee13 = t868;
    *(uint8_t*)0x7fff001fee12 = t869;
    *(uint8_t*)0x7fff001fee11 = t870;
    *(uint64_t*)0x7fff001fee10 = v11331;

    // 0x142456fe4: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t871;
    *(uint8_t*)0x7fff001fecee = t872;
    *(uint8_t*)0x7fff001feced = t873;
    *(uint8_t*)0x7fff001fecec = t874;
    *(uint8_t*)0x7fff001feceb = t875;
    *(uint8_t*)0x7fff001fecea = t876;
    *(uint8_t*)0x7fff001fece9 = t877;
    *(uint64_t*)0x7fff001fece8 = v11344;

    // 0x142456ff2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v11357;

    // 0x142457000: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t878;
    *(uint8_t*)0x7fff001fecb6 = t879;
    *(uint8_t*)0x7fff001fecb5 = t880;
    *(uint8_t*)0x7fff001fecb4 = t881;
    *(uint8_t*)0x7fff001fecb3 = t882;
    *(uint8_t*)0x7fff001fecb2 = t883;
    *(uint8_t*)0x7fff001fecb1 = t884;
    *(uint64_t*)0x7fff001fecb0 = v11370;

    // 0x14245700e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t885;
    *(uint8_t*)0x7fff001fedd6 = t886;
    *(uint8_t*)0x7fff001fedd5 = t887;
    *(uint8_t*)0x7fff001fedd4 = t888;
    *(uint8_t*)0x7fff001fedd3 = t889;
    *(uint8_t*)0x7fff001fedd2 = t890;
    *(uint8_t*)0x7fff001fedd1 = t891;
    *(uint64_t*)0x7fff001fedd0 = v11383;

    // 0x142457019: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t892;
    *(uint8_t*)0x7fff001fedde = t893;
    *(uint8_t*)0x7fff001feddd = t894;
    *(uint8_t*)0x7fff001feddc = t895;
    *(uint8_t*)0x7fff001feddb = t896;
    *(uint8_t*)0x7fff001fedda = t897;
    *(uint8_t*)0x7fff001fedd9 = t898;
    *(uint64_t*)0x7fff001fedd8 = v11396;

    // 0x142457024: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t899;
    *(uint8_t*)0x7fff001fecae = t900;
    *(uint8_t*)0x7fff001fecad = t901;
    *(uint8_t*)0x7fff001fecac = t902;
    *(uint8_t*)0x7fff001fecab = t903;
    *(uint8_t*)0x7fff001fecaa = t904;
    *(uint8_t*)0x7fff001feca9 = t905;
    *(uint64_t*)0x7fff001feca8 = v11409;

    // 0x142457047: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t906;

    // 0x142457051: and eax, ebx
    *(bytes<0>*)<sym> = t907;

    // 0x142457053: or eax, esi
    *(bytes<0>*)<sym> = t908;

    // 0x142457055: add eax, r15d
    *(bytes<0>*)<sym> = t909;

    // 0x1424570af: cmp bl, r10b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1424570b7: cmp bl, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1424570d1: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0xe;
    *(uint8_t*)0x7fff001fed5e = 0x70;
    *(uint8_t*)0x7fff001fed5d = 0xc8;
    *(uint8_t*)0x7fff001fed5c = 0xdd;
    *(uint32_t*)0x7fff001fed5c = 0xe70c8dd;

    // 0x1424570d7: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11433;

    // 0x1424570e2: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xe;
    *(uint8_t*)0x7fff001fecca = 0x70;
    *(uint8_t*)0x7fff001fecc9 = 0xc8;
    *(uint64_t*)0x7fff001fecc8 = v11686;

    // 0x1424570fd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xe;
    *(uint8_t*)0x7fff001fecda = 0x70;
    *(uint8_t*)0x7fff001fecd9 = 0xc8;
    *(uint64_t*)0x7fff001fecd8 = v11645;

    // 0x142457109: cmp di, dx
    *(bytes<0>*)<sym> = 0xf800;

    // 0x142457116: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14245712d: test ebx, ebx
    *(bytes<0>*)<sym> = 0x39c3;

    // 0x142457139: cmp bx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424571a9: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x8dd;

    // 0x1424571b9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xe;
    *(uint8_t*)0x7fff001fed4a = 0x70;
    *(uint8_t*)0x7fff001fed49 = 0xc8;
    *(uint64_t*)0x7fff001fed48 = v11960;

    // 0x1424571c3: mov dword ptr [rbp - 0x98], edi
    *(uint32_t*)0x7fff001fed98 = 0x39c3;

    // 0x1424571ce: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x39c3;

    // 0x1424571d6: cmp dx, 1
    *(bytes<0>*)<sym> = 0x8dd;

    // 0x1424571f2: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1424571fa: cmp cx, 1
    *(bytes<0>*)<sym> = 0x39de;

    // 0x142457211: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v12134;

    // 0x142457255: mov esi, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x14245725c: and esi, edx
    *(bytes<0>*)<sym> = t911;

    // 0x14245725e: lea r14d, [rcx + 8]
    *(bytes<0>*)<sym> = t912;

    // 0x142457262: and r14d, edx
    *(bytes<0>*)<sym> = t913;

    // 0x14245726c: mov r15d, ebx
    *(bytes<0>*)<sym> = t914;

    // 0x14245726f: and r15d, edx
    *(bytes<0>*)<sym> = t915;

    // 0x142457272: cmp r14d, esi
    *(bytes<0>*)<sym> = t916;

    // 0x142457275: adc ebx, 0
    *(bytes<0>*)<sym> = t917;

    // 0x142457281: and esi, edx
    *(bytes<0>*)<sym> = t918;

    // 0x142457287: cmp esi, r15d
    *(bytes<0>*)<sym> = t919;

    // 0x14245728e: movzx ebx, cx
    *(bytes<0>*)<sym> = t920;
    *(bytes<0>*)<sym> = t921;

    // 0x14245735c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xee;
    *(uint8_t*)0x7fff001fecf6 = 0xf7;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0x7d;
    *(uint8_t*)0x7fff001fecf3 = 0x73;
    *(uint8_t*)0x7fff001fecf2 = 0xee;
    *(uint8_t*)0x7fff001fecf1 = 0x6e;
    *(uint64_t*)0x7fff001fecf0 = v12561;

    // 0x1424573b3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x90;
    *(uint8_t*)0x7fff001fecfe = 0xf9;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x7e;
    *(uint8_t*)0x7fff001fecfb = 0x8a;
    *(uint8_t*)0x7fff001fecfa = 0x15;
    *(uint8_t*)0x7fff001fecf9 = 0xd3;
    *(uint64_t*)0x7fff001fecf8 = v12657;

    // 0x1424573ed: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12719;

    // 0x1424574c0: cmp cx, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x2;

    // 0x1424574d6: cmp cx, word ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x14245752e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13136;

    // 0x14245754e: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t922;
    *(uint8_t*)0x7fff001fedbe = t923;
    *(uint8_t*)0x7fff001fedbd = t924;
    *(uint8_t*)0x7fff001fedbc = t925;
    *(uint8_t*)0x7fff001fedbb = t926;
    *(uint8_t*)0x7fff001fedba = t927;
    *(uint8_t*)0x7fff001fedb9 = t928;
    *(uint64_t*)0x7fff001fedb8 = v13182;

    // 0x142457559: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v13205;

    // 0x1424575d7: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x1b;
    *(uint8_t*)0x7fff001fed21 = 0xd;
    *(uint64_t*)0x7fff001fed20 = v13336;

    // 0x142457668: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t929;
    *(uint8_t*)0x7fff001fed6e = t930;
    *(uint8_t*)0x7fff001fed6d = t931;
    *(uint8_t*)0x7fff001fed6c = t932;
    *(uint8_t*)0x7fff001fed6b = t933;
    *(uint8_t*)0x7fff001fed6a = t934;
    *(uint8_t*)0x7fff001fed69 = t935;
    *(uint64_t*)0x7fff001fed68 = v13504;

    // 0x142457673: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x80;
    *(uint8_t*)0x7fff001fed36 = 0x3f;
    *(uint8_t*)0x7fff001fed35 = 0x9b;
    *(uint8_t*)0x7fff001fed34 = 0xb6;
    *(uint8_t*)0x7fff001fed33 = 0xdc;
    *(uint8_t*)0x7fff001fed32 = 0xfc;
    *(uint8_t*)0x7fff001fed31 = 0xb3;
    *(uint64_t*)0x7fff001fed30 = v13519;

    // 0x14245767e: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x2;
    *(uint64_t*)0x7fff001fed28 = v13534;

    // 0x1424576a2: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t936;
    *(uint8_t*)0x7fff001fedb6 = t937;
    *(uint8_t*)0x7fff001fedb5 = t938;
    *(uint8_t*)0x7fff001fedb4 = t939;
    *(uint8_t*)0x7fff001fedb3 = t940;
    *(uint8_t*)0x7fff001fedb2 = t941;
    *(uint8_t*)0x7fff001fedb1 = t942;
    *(uint64_t*)0x7fff001fedb0 = v13572;

    // 0x1424576b4: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = v5210;
    *(uint8_t*)0x7fff001fed1e = v5211;
    *(uint8_t*)0x7fff001fed1d = v5212;
    *(uint8_t*)0x7fff001fed1c = v5213;
    *(uint8_t*)0x7fff001fed1b = v12624;
    *(uint8_t*)0x7fff001fed1a = v12625;
    *(uint8_t*)0x7fff001fed19 = v12626;
    *(uint64_t*)0x7fff001fed18 = v13019;

    // 0x1424576ed: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t943;
    *(uint8_t*)0x7fff001fed46 = t944;
    *(uint8_t*)0x7fff001fed45 = t945;
    *(uint8_t*)0x7fff001fed44 = t946;
    *(uint8_t*)0x7fff001fed43 = t947;
    *(uint8_t*)0x7fff001fed42 = t948;
    *(uint8_t*)0x7fff001fed41 = t949;
    *(uint64_t*)0x7fff001fed40 = v13663;

    // 0x1424576fc: and ecx, edi
    *(bytes<0>*)<sym> = t950;

    // 0x14245775c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t951;
    *(uint8_t*)0x7fff001fedfe = t952;
    *(uint8_t*)0x7fff001fedfd = t953;
    *(uint8_t*)0x7fff001fedfc = t954;
    *(uint8_t*)0x7fff001fedfb = t955;
    *(uint8_t*)0x7fff001fedfa = t956;
    *(uint8_t*)0x7fff001fedf9 = t957;
    *(uint64_t*)0x7fff001fedf8 = v13788;

    // 0x14245776d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v13132;

    // 0x142457773: and edx, r10d
    *(bytes<0>*)<sym> = t958;

    // 0x142457776: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t959;
    *(uint8_t*)0x7fff001fed56 = t960;
    *(uint8_t*)0x7fff001fed55 = t961;
    *(uint8_t*)0x7fff001fed54 = t962;
    *(uint8_t*)0x7fff001fed53 = t963;
    *(uint8_t*)0x7fff001fed52 = t964;
    *(uint8_t*)0x7fff001fed51 = t965;
    *(uint64_t*)0x7fff001fed50 = v13842;

    // 0x14245786f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf5;
    *(uint8_t*)0x7fff001fed16 = 0xe2;
    *(uint8_t*)0x7fff001fed15 = 0xf2;
    *(uint8_t*)0x7fff001fed14 = 0x31;
    *(uint8_t*)0x7fff001fed13 = 0xfa;
    *(uint8_t*)0x7fff001fed12 = 0xec;
    *(uint8_t*)0x7fff001fed11 = 0x96;
    *(uint64_t*)0x7fff001fed10 = v13826;

    // 0x1424578cb: cmp r12, rcx
    *(bytes<0>*)<sym> = t966;

    // 0x1424578f7: and r12d, ebx
    *(bytes<0>*)<sym> = t967;

    // 0x1424578fa: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t968;
    *(uint8_t*)0x7fff001fee0e = t969;
    *(uint8_t*)0x7fff001fee0d = t970;
    *(uint8_t*)0x7fff001fee0c = t971;
    *(uint8_t*)0x7fff001fee0b = t972;
    *(uint8_t*)0x7fff001fee0a = t973;
    *(uint8_t*)0x7fff001fee09 = t974;
    *(uint64_t*)0x7fff001fee08 = v14278;

    // 0x142457908: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t975;
    *(uint8_t*)0x7fff001fed06 = t976;
    *(uint8_t*)0x7fff001fed05 = t977;
    *(uint8_t*)0x7fff001fed04 = t978;
    *(uint8_t*)0x7fff001fed03 = t979;
    *(uint8_t*)0x7fff001fed02 = t980;
    *(uint8_t*)0x7fff001fed01 = t981;
    *(uint64_t*)0x7fff001fed00 = v14307;

    // 0x142457942: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14382;

    // 0x14245794a: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t982;
    *(uint8_t*)0x7fff001fed0e = t983;
    *(uint8_t*)0x7fff001fed0d = t984;
    *(uint8_t*)0x7fff001fed0c = t985;
    *(uint8_t*)0x7fff001fed0b = t986;
    *(uint8_t*)0x7fff001fed0a = t987;
    *(uint8_t*)0x7fff001fed09 = t988;
    *(uint64_t*)0x7fff001fed08 = v14400;

    // 0x142457a2f: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x7f;

    // 0x142457a3a: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14680;

    // 0x142457a45: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t989;
    *(uint8_t*)0x7fff001fed3e = t990;
    *(uint8_t*)0x7fff001fed3d = t991;
    *(uint8_t*)0x7fff001fed3c = t992;
    *(uint8_t*)0x7fff001fed3b = t993;
    *(uint8_t*)0x7fff001fed3a = t994;
    *(uint8_t*)0x7fff001fed39 = t995;
    *(uint64_t*)0x7fff001fed38 = v14702;

    // 0x142457a91: mov dword ptr [r13 + r14], ecx
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0xc8;
    *(uint32_t*)0x7fff001fed60 = 0xe70c8de;

    // 0x142457aaf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4d677dcad035644b;

    // 0x142457ac2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14830;

    // 0x142457af5: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x3;
    *(uint8_t*)0x7fff001fed6e = 0xa4;
    *(uint8_t*)0x7fff001fed6d = 0x76;
    *(uint8_t*)0x7fff001fed6c = 0x35;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0x84;
    *(uint8_t*)0x7fff001fed69 = 0x44;
    *(uint64_t*)0x7fff001fed68 = v14901;

    // 0x142457b20: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t996;
    *(uint8_t*)0x7fff001fedc6 = t997;
    *(uint8_t*)0x7fff001fedc5 = t998;
    *(uint8_t*)0x7fff001fedc4 = t999;
    *(uint8_t*)0x7fff001fedc3 = t1000;
    *(uint8_t*)0x7fff001fedc2 = t1001;
    *(uint8_t*)0x7fff001fedc1 = t1002;
    *(uint64_t*)0x7fff001fedc0 = v14965;

    // 0x142457b5a: or qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1003;
    *(uint8_t*)0x7fff001fed46 = t1004;
    *(uint8_t*)0x7fff001fed45 = t1005;
    *(uint8_t*)0x7fff001fed44 = t1006;
    *(uint8_t*)0x7fff001fed43 = t1007;
    *(uint8_t*)0x7fff001fed42 = t1008;
    *(uint8_t*)0x7fff001fed41 = t1009;
    *(uint64_t*)0x7fff001fed40 = t1010;

    // 0x142457b75: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v15059;

    // 0x142457c2e: cmp r8w, bx
    *(bytes<0>*)<sym> = 0xf723;

    // 0x142457c54: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x63d;

    // 0x142457c70: mov qword ptr [r12 + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v15375;

    // 0x142457c74: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x39c3;

    // 0x142457cdf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1011;
    *(uint8_t*)0x7fff001fee16 = t1012;
    *(uint8_t*)0x7fff001fee15 = t1013;
    *(uint8_t*)0x7fff001fee14 = t1014;
    *(uint8_t*)0x7fff001fee13 = t1015;
    *(uint8_t*)0x7fff001fee12 = t1016;
    *(uint8_t*)0x7fff001fee11 = t1017;
    *(uint64_t*)0x7fff001fee10 = v15546;

    // 0x142457dc6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15801;

    // 0x142457e3d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x65;
    *(uint8_t*)0x7fff001fedf2 = 0x92;
    *(uint8_t*)0x7fff001fedf1 = 0xf6;
    *(uint64_t*)0x7fff001fedf0 = v15639;

    // 0x142457efb: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t1018;
    *(uint8_t*)0x7fff001fed9e = t1019;
    *(uint8_t*)0x7fff001fed9d = t1020;
    *(uint8_t*)0x7fff001fed9c = t1021;
    *(uint8_t*)0x7fff001fed9b = t972;
    *(uint8_t*)0x7fff001fed9a = t973;
    *(uint8_t*)0x7fff001fed99 = t974;
    *(uint64_t*)0x7fff001fed98 = v16212;

    // 0x142457f4b: and eax, esi
    *(bytes<0>*)<sym> = t1022;

    // 0x142457f7a: cmp dword ptr [rbp - 0x160], edx
    *(bytes<0>*)<sym> = 0xff8f3800;

    // 0x142457f85: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142457fd9: test r11d, r11d
    *(bytes<0>*)<sym> = 0xe;

    // 0x142457fe2: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142457ff0: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t1023;
    *(uint8_t*)0x7fff001fee46 = t1024;
    *(uint8_t*)0x7fff001fee45 = t1025;
    *(uint8_t*)0x7fff001fee44 = t1026;
    *(uint8_t*)0x7fff001fee43 = t1027;
    *(uint8_t*)0x7fff001fee42 = t1028;
    *(uint8_t*)0x7fff001fee41 = t1029;
    *(uint64_t*)0x7fff001fee40 = v16496;

    // 0x142457ff7: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1030;
    *(uint8_t*)0x7fff001fee4e = t1031;
    *(uint8_t*)0x7fff001fee4d = t1032;
    *(uint8_t*)0x7fff001fee4c = t1033;
    *(uint8_t*)0x7fff001fee4b = t1034;
    *(uint8_t*)0x7fff001fee4a = t1035;
    *(uint8_t*)0x7fff001fee49 = t1036;
    *(uint64_t*)0x7fff001fee48 = v16509;

    // 0x142457ffb: mov qword ptr [rcx + 0x48], rbx
    *(uint8_t*)0x7fff001fee8f = t1037;
    *(uint8_t*)0x7fff001fee8e = t1038;
    *(uint8_t*)0x7fff001fee8d = t1039;
    *(uint8_t*)0x7fff001fee8c = t1040;
    *(uint8_t*)0x7fff001fee8b = t1041;
    *(uint8_t*)0x7fff001fee8a = t1042;
    *(uint8_t*)0x7fff001fee89 = t1043;
    *(uint64_t*)0x7fff001fee88 = v15823;

    // 0x142457fff: mov qword ptr [rcx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t1044;
    *(uint8_t*)0x7fff001feece = t1045;
    *(uint8_t*)0x7fff001feecd = t1046;
    *(uint8_t*)0x7fff001feecc = t1047;
    *(uint8_t*)0x7fff001feecb = t1048;
    *(uint8_t*)0x7fff001feeca = t1049;
    *(uint8_t*)0x7fff001feec9 = t1050;
    *(uint64_t*)0x7fff001feec8 = v16052;

    // 0x142458006: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1051;
    *(uint8_t*)0x7fff001fef36 = t1052;
    *(uint8_t*)0x7fff001fef35 = t1053;
    *(uint8_t*)0x7fff001fef34 = t1054;
    *(uint8_t*)0x7fff001fef33 = t1055;
    *(uint8_t*)0x7fff001fef32 = t1056;
    *(uint8_t*)0x7fff001fef31 = t1057;
    *(uint64_t*)0x7fff001fef30 = v16264;

    // 0x14245800d: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t1058;
    *(uint8_t*)0x7fff001fef46 = t1059;
    *(uint8_t*)0x7fff001fef45 = t1060;
    *(uint8_t*)0x7fff001fef44 = t1061;
    *(uint8_t*)0x7fff001fef43 = t1062;
    *(uint8_t*)0x7fff001fef42 = t1063;
    *(uint8_t*)0x7fff001fef41 = t1064;
    *(uint64_t*)0x7fff001fef40 = v16328;

    // 0x142458031: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t1065;
    *(uint8_t*)0x7fff001fee16 = t1066;
    *(uint8_t*)0x7fff001fee15 = t1067;
    *(uint8_t*)0x7fff001fee14 = t1068;
    *(uint8_t*)0x7fff001fee13 = t1069;
    *(uint8_t*)0x7fff001fee12 = t1070;
    *(uint8_t*)0x7fff001fee11 = t1071;
    *(uint64_t*)0x7fff001fee10 = v16592;

    // 0x142458078: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0x82;
    *(uint8_t*)0x7fff001fed7d = 0x4e;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0x19;
    *(uint8_t*)0x7fff001fed79 = 0xe8;
    *(uint64_t*)0x7fff001fed78 = v16653;

    // 0x142458097: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x28;
    *(uint8_t*)0x7fff001feda6 = 0xbc;
    *(uint8_t*)0x7fff001feda5 = 0xb4;
    *(uint8_t*)0x7fff001feda4 = 0x7c;
    *(uint8_t*)0x7fff001feda3 = 0xe;
    *(uint8_t*)0x7fff001feda2 = 0x34;
    *(uint8_t*)0x7fff001feda1 = 0xb7;
    *(uint64_t*)0x7fff001feda0 = v16680;

    // 0x1424580af: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xd7;
    *(uint8_t*)0x7fff001fedae = 0x43;
    *(uint8_t*)0x7fff001fedad = 0x4b;
    *(uint8_t*)0x7fff001fedac = 0x83;
    *(uint8_t*)0x7fff001fedab = 0xf1;
    *(uint8_t*)0x7fff001fedaa = 0xcb;
    *(uint8_t*)0x7fff001feda9 = 0x48;
    *(uint64_t*)0x7fff001feda8 = v16705;

    // 0x1424580c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x3f;
    *(uint8_t*)0x7fff001fedfe = 0x83;
    *(uint8_t*)0x7fff001fedfd = 0x73;
    *(uint8_t*)0x7fff001fedfc = 0xe7;
    *(uint8_t*)0x7fff001fedfb = 0x35;
    *(uint8_t*)0x7fff001fedfa = 0xcd;
    *(uint8_t*)0x7fff001fedf9 = 0x36;
    *(uint64_t*)0x7fff001fedf8 = v16734;

    // 0x1424580d2: or qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t1072;
    *(uint8_t*)0x7fff001fedb6 = t1073;
    *(uint8_t*)0x7fff001fedb5 = t1074;
    *(uint8_t*)0x7fff001fedb4 = t1075;
    *(uint8_t*)0x7fff001fedb3 = t963;
    *(uint8_t*)0x7fff001fedb2 = t964;
    *(uint8_t*)0x7fff001fedb1 = t965;
    *(uint64_t*)0x7fff001fedb0 = v16749;

    // 0x1424580de: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t1076;
    *(uint8_t*)0x7fff001fee1e = t1077;
    *(uint8_t*)0x7fff001fee1d = t1078;
    *(uint8_t*)0x7fff001fee1c = t1079;
    *(uint8_t*)0x7fff001fee1b = t1080;
    *(uint8_t*)0x7fff001fee1a = t1081;
    *(uint8_t*)0x7fff001fee19 = t1082;
    *(uint64_t*)0x7fff001fee18 = v16769;

    // 0x142458120: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t1083;
    *(uint8_t*)0x7fff001fede6 = t1084;
    *(uint8_t*)0x7fff001fede5 = t1085;
    *(uint8_t*)0x7fff001fede4 = t1086;
    *(uint8_t*)0x7fff001fede3 = t1087;
    *(uint8_t*)0x7fff001fede2 = t1088;
    *(uint8_t*)0x7fff001fede1 = t1089;
    *(uint64_t*)0x7fff001fede0 = v16820;

    // 0x142458136: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t1090;
    *(uint8_t*)0x7fff001fee16 = t1091;
    *(uint8_t*)0x7fff001fee15 = t1092;
    *(uint8_t*)0x7fff001fee14 = t1093;
    *(uint8_t*)0x7fff001fee13 = t1094;
    *(uint8_t*)0x7fff001fee12 = t1095;
    *(uint8_t*)0x7fff001fee11 = t1096;
    *(uint64_t*)0x7fff001fee10 = v16861;

    // 0x1424581a2: mov qword ptr [rax + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = t1097;
    *(uint8_t*)0x7fff001fef4e = t1098;
    *(uint8_t*)0x7fff001fef4d = t1099;
    *(uint8_t*)0x7fff001fef4c = t1100;
    *(uint8_t*)0x7fff001fef4b = t1101;
    *(uint8_t*)0x7fff001fef4a = t1102;
    *(uint8_t*)0x7fff001fef49 = t1103;
    *(uint64_t*)0x7fff001fef48 = v17024;

    // 0x14245823c: mov qword ptr [rcx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1104;
    *(uint8_t*)0x7fff001fef66 = t1105;
    *(uint8_t*)0x7fff001fef65 = t1106;
    *(uint8_t*)0x7fff001fef64 = t1107;
    *(uint8_t*)0x7fff001fef63 = t1108;
    *(uint8_t*)0x7fff001fef62 = t1109;
    *(uint8_t*)0x7fff001fef61 = t1110;
    *(uint64_t*)0x7fff001fef60 = v17206;

    // 0x142458259: mov qword ptr [rcx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t1111;
    *(uint8_t*)0x7fff001fef96 = t1112;
    *(uint8_t*)0x7fff001fef95 = t1113;
    *(uint8_t*)0x7fff001fef94 = t1114;
    *(uint8_t*)0x7fff001fef93 = t1115;
    *(uint8_t*)0x7fff001fef92 = t1116;
    *(uint8_t*)0x7fff001fef91 = t1117;
    *(uint64_t*)0x7fff001fef90 = v17265;

    // 0x1424582d8: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1118;
    *(uint8_t*)0x7fff001fef9e = t1119;
    *(uint8_t*)0x7fff001fef9d = t1120;
    *(uint8_t*)0x7fff001fef9c = t1121;
    *(uint8_t*)0x7fff001fef9b = t1122;
    *(uint8_t*)0x7fff001fef9a = t1123;
    *(uint8_t*)0x7fff001fef99 = t1124;
    *(uint64_t*)0x7fff001fef98 = v17436;

    // 0x14245830c: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint64_t*)0x7fff001fefb0 = v17500;

    // 0x1424583c5: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1125;
    *(uint8_t*)0x7fff001fefde = t1126;
    *(uint8_t*)0x7fff001fefdd = t1127;
    *(uint8_t*)0x7fff001fefdc = t1128;
    *(uint8_t*)0x7fff001fefdb = t1129;
    *(uint8_t*)0x7fff001fefda = t1130;
    *(uint8_t*)0x7fff001fefd9 = t1131;
    *(uint64_t*)0x7fff001fefd8 = v17727;

    // 0x140415c0f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x140415c14;

    // 0x140415c1c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x140415c20;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t1132;
    *(uint8_t*)0x7fff001feff6 = t1133;
    *(uint8_t*)0x7fff001feff5 = t1134;
    *(uint8_t*)0x7fff001feff4 = t1135;
    *(uint8_t*)0x7fff001feff3 = t1136;
    *(uint8_t*)0x7fff001feff2 = t1137;
    *(uint8_t*)0x7fff001feff1 = t1138;
    *(uint64_t*)0x7fff001feff0 = v17974;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t1139;
    *(uint8_t*)0x7fff001fefee = t1140;
    *(uint8_t*)0x7fff001fefed = t1141;
    *(uint8_t*)0x7fff001fefec = t1142;
    *(uint8_t*)0x7fff001fefeb = t1143;
    *(uint8_t*)0x7fff001fefea = t1144;
    *(uint8_t*)0x7fff001fefe9 = t1145;
    *(uint64_t*)0x7fff001fefe8 = v17950;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1146;
    *(uint8_t*)0x7fff001fefe6 = t1147;
    *(uint8_t*)0x7fff001fefe5 = t1148;
    *(uint8_t*)0x7fff001fefe4 = t1149;
    *(uint8_t*)0x7fff001fefe3 = t1150;
    *(uint8_t*)0x7fff001fefe2 = t1151;
    *(uint8_t*)0x7fff001fefe1 = t1152;
    *(uint64_t*)0x7fff001fefe0 = v17958;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t1153;
    *(uint8_t*)0x7fff001fefde = t1154;
    *(uint8_t*)0x7fff001fefdd = t1155;
    *(uint8_t*)0x7fff001fefdc = t1156;
    *(uint8_t*)0x7fff001fefdb = t1157;
    *(uint8_t*)0x7fff001fefda = t1158;
    *(uint8_t*)0x7fff001fefd9 = t1159;
    *(uint64_t*)0x7fff001fefd8 = v17990;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1160;
    *(uint8_t*)0x7fff001fefd6 = t1161;
    *(uint8_t*)0x7fff001fefd5 = t1162;
    *(uint8_t*)0x7fff001fefd4 = t1163;
    *(uint8_t*)0x7fff001fefd3 = t1164;
    *(uint8_t*)0x7fff001fefd2 = t1165;
    *(uint8_t*)0x7fff001fefd1 = t1166;
    *(uint64_t*)0x7fff001fefd0 = v17988;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v17994;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v18196;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t1167;
    *(uint8_t*)0xbd3692db420d234d = t1168;
    *(uint8_t*)0xbd3692db420d234c = t1169;
    *(uint8_t*)0xbd3692db420d234b = t1170;
    *(uint8_t*)0xbd3692db420d234a = t1171;
    *(uint8_t*)0xbd3692db420d2349 = t1172;
    *(uint8_t*)0xbd3692db420d2348 = t1173;
    *(uint64_t*)0xbd3692db420d2347 = t1174;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1175;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1176;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t1177;
    *(uint8_t*)0x7fff001fefa6 = t1178;
    *(uint8_t*)0x7fff001fefa5 = t1179;
    *(uint8_t*)0x7fff001fefa4 = t1180;
    *(uint8_t*)0x7fff001fefa3 = t1181;
    *(uint8_t*)0x7fff001fefa2 = t1182;
    *(uint8_t*)0x7fff001fefa1 = t1183;
    *(uint64_t*)0x7fff001fefa0 = v18285;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v18337;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t1184;
    *(uint8_t*)0x7fff001fef8e = t1185;
    *(uint8_t*)0x7fff001fef8d = t1186;
    *(uint8_t*)0x7fff001fef8c = t1187;
    *(uint8_t*)0x7fff001fef8b = t1188;
    *(uint8_t*)0x7fff001fef8a = t1189;
    *(uint8_t*)0x7fff001fef89 = t1190;
    *(uint64_t*)0x7fff001fef88 = v18304;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v18339;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t1191;
    *(uint8_t*)0x7fff001fef7e = t1192;
    *(uint8_t*)0x7fff001fef7d = t1193;
    *(uint8_t*)0x7fff001fef7c = t1194;
    *(uint8_t*)0x7fff001fef7b = t1195;
    *(uint8_t*)0x7fff001fef7a = t1196;
    *(uint8_t*)0x7fff001fef79 = t1197;
    *(uint64_t*)0x7fff001fef78 = v18312;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t1198;
    *(uint8_t*)0x7fff001fef76 = t1199;
    *(uint8_t*)0x7fff001fef75 = t1200;
    *(uint8_t*)0x7fff001fef74 = t1201;
    *(uint8_t*)0x7fff001fef73 = t1202;
    *(uint8_t*)0x7fff001fef72 = t1203;
    *(uint8_t*)0x7fff001fef71 = t1204;
    *(uint64_t*)0x7fff001fef70 = v18333;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18287;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
