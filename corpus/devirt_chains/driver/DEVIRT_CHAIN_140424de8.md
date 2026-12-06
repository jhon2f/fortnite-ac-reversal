# Devirtualized pseudocode — chain driver_140424de8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424de8` |
| seed | `0xaa3ce66d034569e2` |
| insns_emulated | `2456` |
| expected_insns | `2311` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2187 |
| raw mem_writes | 2029 |
| stmts after lifting | 4216 |
| constant-only writes before fold | 2759 |
| constant-only writes after fold  | 2759 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1869 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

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
    t1 = (v3006 * v2993)
    t2 = zext<?>(v3012)
    t3 = zext<?>(v3015)
    t4 = zext<?>(v3025)
    t5 = zext<?>(v3028)
    t6 = zext<?>(v3036)
    t7 = zext<?>(v3039)
    t8 = concat(extract<63:16>(v3016), (extract<15:0>(v3015) + zext<?>(v3049)))
    t9 = zext<?>(v3063)
   t10 = zext<?>(v3071)
   t11 = zext<?>(v3079)
   t12 = zext<?>(v3098)
   t13 = zext<?>(v3101)
   t14 = concat(extract<63:8>(v3109), (extract<7:0>(v3101) ^ extract<7:0>(v3079)))
   t15 = concat(extract<63:8>(v3109), ((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)))
   t16 = concat(extract<63:8>(v3109), (((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079)))
   t17 = zext<?>(v3132)
   t18 = (v3137 ^ v3135)
   t19 = (v3139 * v3135)
   t20 = (v3150 >> 0x3c)
   t21 = (v3176 >> 0x32)
   t22 = zext<?>(v3187)
   t23 = (v3180 >> (zext<64>(extract<7:0>(v3152)) & 0x3f))
   t24 = (v3190 ^ v3146)
   t25 = (v3197 * v3135)
   t26 = (v3210 ^ v3208)
   t27 = (v3212 * v3208)
   t28 = (v3223 >> 0x3c)
   t29 = (v3232 >> 0x32)
   t30 = zext<?>(v3243)
   t31 = (v3236 >> (zext<64>(extract<7:0>(v3225)) & 0x3f))
   t32 = (v3246 ^ v3219)
   t33 = (v3253 * v3208)
   t34 = (v3204 ^ v3260)
   t35 = (v3271 ^ v3264)
   t36 = (v3282 ^ v3280)
   t37 = (v3284 * v3280)
   t38 = (v3295 >> 0x3c)
   t39 = (v3315 >> 0x32)
   t40 = zext<?>(v3330)
   t41 = (v3323 >> (zext<64>(extract<7:0>(v3297)) & 0x3f))
   t42 = (v3333 ^ v3291)
   t43 = (v3340 * v3280)
   t44 = (v3347 ^ v3260)
   t45 = (v3358 ^ v3351)
   t46 = (v3360 | v3273)
   t47 = (v3133 ^ v3374)
   t48 = (v3376 * v3374)
   t49 = (v3387 >> 0x3c)
   t50 = (v3396 >> 0x32)
   t51 = zext<?>(v3407)
   t52 = (v3400 >> (zext<64>(extract<7:0>(v3389)) & 0x3f))
   t53 = (v3410 ^ v3383)
   t54 = (v3417 * v3374)
   t55 = (v3424 ^ v3260)
   t56 = (v3435 ^ v3428)
   t57 = (v3437 | v3367)
   t58 = concat(extract<63:8>(v3109), ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079))))
   t59 = concat(extract<63:8>(v3444), ((v3449 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v3444), (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079)))))
   t61 = concat(extract<63:8>(v3462), (extract<7:0>(v3101) ^ (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079))))))
   t62 = concat(extract<63:8>(v3462), ((extract<7:0>(v3101) ^ (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079))))) & extract<7:0>(v3101)))
   t63 = concat(extract<63:8>(v3462), (((extract<7:0>(v3101) ^ (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079))))) & extract<7:0>(v3101)) ^ (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079))))))
   t64 = zext<?>(v3504)
   t65 = (v2981 * v3505)
   t66 = (v3488 + v3518)
   t67 = (v5150 * v5196)
   t68 = (v5212 + v5198)
   t69 = zext<?>(v5254)
   t70 = zext<?>(v5257)
   t71 = zext<?>(v5285)
   t72 = zext<?>(v5290)
   t73 = concat(0x0, (((~(v5307) & ~(v5311)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v5315)
   t75 = (v5324 << 0x1c)
   t76 = (v5258 | v5334)
   t77 = zext<?>(v5348)
   t78 = concat(0x1f87, (((~(v5367) & ~(v5371)) == 1) ? 0x1 : 0x0))
   t79 = concat(0x7f8000, ((v5382 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, ((((~(v5307) & ~(v5311)) == 1) ? 0x1 : 0x0) & ((v5382 == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, (((((~(v5307) & ~(v5311)) == 1) ? 0x1 : 0x0) & ((v5382 == 1) ? 0x1 : 0x0)) | (((~(v5367) & ~(v5371)) == 1) ? 0x1 : 0x0)))
   t82 = zext<?>(v5409)
   t83 = (v5410 << 0x38)
   t84 = (v5341 & v5419)
   t85 = (v5421 | v5412)
   t86 = (v5446 - v5428)
   t87 = (v5428 - v5437)
   t88 = (v5448 * v5196)
   t89 = zext<?>(v5468)
   t90 = zext<?>(v5471)
   t91 = (v5464 + v5456)
   t92 = concat(extract<63:8>(v5489), (extract<7:0>(v5471) & 0x7))
   t93 = zext<?>(v5498)
   t94 = zext<?>(v5516)
   t95 = concat(extract<63:8>(v5499), (extract<7:0>((v5472 + v5487)) - extract<7:0>((v5491 + v5491))))
   t96 = concat(extract<63:8>(v5514), (extract<7:0>((v5472 + v5487)) & 0x1f))
   t97 = concat(extract<63:8>(v5501), (extract<7:0>(v5471) >> 0x5))
   t98 = concat(extract<63:8>(v5489), ((extract<7:0>(v5471) & 0x7) >> 0x4))
   t99 = concat(extract<63:8>(v5501), ((extract<7:0>(v5471) >> 0x5) + zext<?>(v5572)))
  t100 = concat(extract<63:8>(v5499), ((extract<7:0>((v5472 + v5487)) - extract<7:0>((v5491 + v5491))) & 0x1f))
  t101 = concat(extract<63:8>(v5501), (((extract<7:0>(v5471) >> 0x5) + zext<?>(v5572)) - (((extract<7:0>(v5471) & 0x7) >> 0x4) + zext<?>(v5595))))
  t102 = concat(extract<63:8>(v5501), ((((extract<7:0>(v5471) >> 0x5) + zext<?>(v5572)) - (((extract<7:0>(v5471) & 0x7) >> 0x4) + zext<?>(v5595))) << 0x5))
  t103 = concat(extract<63:8>(v5501), (((((extract<7:0>(v5471) >> 0x5) + zext<?>(v5572)) - (((extract<7:0>(v5471) & 0x7) >> 0x4) + zext<?>(v5595))) << 0x5) | ((extract<7:0>((v5472 + v5487)) - extract<7:0>((v5491 + v5491))) & 0x1f)))
  t104 = zext<?>(v5627)
  t105 = zext<?>(v5643)
  t106 = zext<?>(v5651)
  t107 = zext<?>(v5660)
  t108 = zext<?>(v5665)
  t109 = zext<?>(v5676)
  t110 = zext<?>(v5684)
  t111 = concat(extract<63:16>(v5685), (extract<15:0>(v5684) + zext<?>(v5694)))
  t112 = zext<?>(v5708)
  t113 = concat(extract<63:16>(v5685), ((extract<15:0>(v5684) + zext<?>(v5694)) - zext<?>(v5720)))
  t114 = zext<?>(v5734)
  t115 = zext<?>(v5742)
  t116 = (v5782 * v5196)
  t117 = (v5800 + v5808)
  t118 = zext<?>(v5850)
  t119 = zext<?>(v5865)
  t120 = zext<?>(v5873)
  t121 = concat(extract<63:16>(v5851), (extract<15:0>(v5850) + zext<?>(v5883)))
  t122 = zext<?>(v5897)
  t123 = zext<?>(v5905)
  t124 = concat(0xfbff4fedffdfff, (0x1 | v3503))
  t125 = zext<?>(v6296)
  t126 = (v6297 * v5938)
  t127 = (v6315 + v6299)
  t128 = (v6489 - v6487)
  t129 = (v6491 + v6478)
  t130 = (v6507 + v6499)
  t131 = (v6517 * v6535)
  t132 = (v6558 * v6535)
  t133 = (v6546 + v6572)
  t134 = (v6566 + v6572)
  t135 = (v6602 ^ v6598)
  t136 = (v6604 * v6598)
  t137 = (v6615 >> 0x3c)
  t138 = (v6641 >> 0x20)
  t139 = zext<?>(v6652)
  t140 = (v6645 >> (zext<64>(extract<7:0>(v6617)) & 0x3f))
  t141 = (v6655 ^ v6611)
  t142 = (v6662 * v6598)
  t143 = (v6675 ^ v6673)
  t144 = (v6677 * v6673)
  t145 = (v6688 >> 0x3c)
  t146 = (v6697 >> 0x20)
  t147 = zext<?>(v6708)
  t148 = (v6701 >> (zext<64>(extract<7:0>(v6690)) & 0x3f))
  t149 = (v6711 ^ v6684)
  t150 = (v6718 * v6673)
  t151 = (v6669 ^ v6725)
  t152 = (v6736 + v6729)
  t153 = (v6748 ^ v6746)
  t154 = (v6750 * v6746)
  t155 = (v6761 >> 0x3c)
  t156 = (v6770 >> 0x20)
  t157 = zext<?>(v6781)
  t158 = (v6774 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
  t159 = (v6784 ^ v6757)
  t160 = (v6791 * v6746)
  t161 = (v6798 ^ v6725)
  t162 = (v6809 ^ v6802)
  t163 = (v6820 ^ v6818)
  t164 = (v6822 * v6818)
  t165 = (v6833 >> 0x3c)
  t166 = (v6842 >> 0x20)
  t167 = zext<?>(v6853)
  t168 = (v6846 >> (zext<64>(extract<7:0>(v6835)) & 0x3f))
  t169 = (v6856 ^ v6829)
  t170 = (v6863 * v6818)
  t171 = (v6870 ^ v6725)
  t172 = (v6881 ^ v6874)
  t173 = (v6883 | v6811)
  t174 = concat(0x0, ((v6936 == 1) ? 0x1 : 0x0))
  t175 = (v6600 ^ v6940)
  t176 = (v6942 * v6940)
  t177 = (v6953 >> 0x3c)
  t178 = (v6962 >> 0x20)
  t179 = zext<?>(v6973)
  t180 = (v6966 >> (zext<64>(extract<7:0>(v6955)) & 0x3f))
  t181 = (v6976 ^ v6949)
  t182 = (v6983 * v6940)
  t183 = (v6990 ^ v6725)
  t184 = concat(0x0, ((v7009 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7015)
  t186 = (v6738 * v7023)
  t187 = (v7168 - v7144)
  t188 = (v7131 - v7182)
  t189 = (v7198 + v7190)
  t190 = (v7698 - v7690)
  t191 = (v7719 + v7700)
  t192 = (v8203 - v8195)
  t193 = (v8213 + v8205)
  t194 = concat(extract<63:8>(v8223), 0x0)
  t195 = (v8371 - v8352)
  t196 = (v8676 - v7690)
  t197 = (v8710 + v8702)
  t198 = (v8720 + v3532)
  t199 = (v8833 * v8776)
  t200 = (v8863 * v8865)
  t201 = (v8865 - v8871)
  t202 = (v8873 * v8797)
  t203 = (v8881 + v8871)
  t204 = -(v8885)
  t205 = -(v8909)
  t206 = (v8867 - v8909)
  t207 = zext<?>(v9132)
  t208 = zext<?>(v9140)
  t209 = zext<?>(v9149)
  t210 = zext<?>(v9160)
  t211 = zext<?>(v9188)
  t212 = zext<?>(v9196)
  t213 = zext<?>(v9204)
  t214 = zext<?>(v9212)
  t215 = zext<?>(v9230)
  t216 = zext<?>(v9249)
  t217 = (v9258 << 0x1c)
  t218 = (v9205 | v9260)
  t219 = concat(extract<63:8>(v9250), (((~(v9297) & ~(v9301)) == 1) ? 0x1 : 0x0))
  t220 = concat(extract<63:16>(v9250), (zext<16>((((~(v9297) & ~(v9301)) == 1) ? 0x1 : 0x0)) * 0xbd))
  t221 = concat(extract<63:8>(v9305), (extract<7:0>((zext<16>((((~(v9297) & ~(v9301)) == 1) ? 0x1 : 0x0)) * 0xbd)) + zext<?>(v9311)))
  t222 = zext<?>(v9326)
  t223 = (v9327 << 0x38)
  t224 = (v9267 & v9336)
  t225 = (v9338 | v9329)
  t226 = (v9352 * v9345)
  t227 = concat(extract<63:8>(v9017), 0xf2)
  t228 = zext<?>(v9388)
  t229 = zext<?>(v9448)
  t230 = zext<?>(v9523)
  t231 = concat(extract<63:8>(v9528), (extract<7:0>(v9523) | 0xaa))
  t232 = zext<?>(v9537)
  t233 = concat(extract<63:8>(v9538), (extract<7:0>((v9524 + v9496)) - (extract<7:0>(v9523) | 0xaa)))
  t234 = (v9354 - v3597)
  t235 = concat(extract<63:8>(v9540), (extract<7:0>((v9524 + v9496)) & 0x1f))
  t236 = zext<?>(v9600)
  t237 = concat(extract<63:8>(v9608), (extract<7:0>(v9600) | 0x5))
  t238 = concat(extract<63:8>(v9601), ((extract<7:0>(v9600) + 0x5) + zext<?>(v9619)))
  t239 = concat(extract<63:8>(v9538), ((extract<7:0>((v9524 + v9496)) - (extract<7:0>(v9523) | 0xaa)) & 0x1f))
  t240 = concat(extract<63:8>(v9601), (((extract<7:0>(v9600) + 0x5) + zext<?>(v9619)) - ((extract<7:0>(v9600) | 0x5) + zext<?>(v9642))))
  t241 = concat(extract<63:8>(v9601), ((((extract<7:0>(v9600) + 0x5) + zext<?>(v9619)) - ((extract<7:0>(v9600) | 0x5) + zext<?>(v9642))) << 0x5))
  t242 = concat(extract<63:8>(v9601), (((((extract<7:0>(v9600) + 0x5) + zext<?>(v9619)) - ((extract<7:0>(v9600) | 0x5) + zext<?>(v9642))) << 0x5) | ((extract<7:0>((v9524 + v9496)) - (extract<7:0>(v9523) | 0xaa)) & 0x1f)))
  t243 = zext<?>(v12321)
  t244 = zext<?>(v12333)
  t245 = zext<?>(v12341)
  t246 = zext<?>(v12350)
  t247 = zext<?>(v12357)
  t248 = zext<?>(v12366)
  t249 = zext<?>(v12374)
  t250 = zext<?>(v12382)
  t251 = concat(0x0, (((~(v12399) & ~(v12403)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v12407)
  t253 = zext<?>(v12426)
  t254 = (v12452 << 0x1c)
  t255 = (v12375 | v12454)
  t256 = concat(0x5, ((v12473 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((((~(v12399) & ~(v12403)) == 1) ? 0x1 : 0x0) & ((v12473 == 1) ? 0x1 : 0x0)))
  t258 = concat(extract<63:8>(v12408), (((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0))
  t259 = concat(extract<63:16>(v12408), (zext<16>((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0)) * 0xbd))
  t260 = concat(extract<63:8>(v12494), (extract<7:0>((zext<16>((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0)) * 0xbd)) + ((((~(v12399) & ~(v12403)) == 1) ? 0x1 : 0x0) & ((v12473 == 1) ? 0x1 : 0x0))))
  t261 = zext<?>(v12507)
  t262 = (v12508 << 0x38)
  t263 = (v12461 & v12517)
  t264 = (v12519 | v12510)
  t265 = (v12533 * v12526)
  t266 = (v12539 * v12526)
  t267 = (v12535 - v12549)
  t268 = (v12565 * v12545)
  t269 = (v12541 - v12595)
  t270 = (v12611 * v12545)
  t271 = (v12617 * v12545)
  t272 = (v12834 * v12832)
  t273 = (0x2350e + (v13503 + v13505))
  t274 = concat(extract<63:8>(v12729), 0x0)
  t275 = (v13894 * v5906)
  t276 = (v13902 + v13910)
  t277 = (v13912 * v7016)
  t278 = (v13918 - v13914)
  t279 = (v13920 + v13896)
  t280 = zext<?>(v13947)
  t281 = zext<?>(v13950)
  t282 = zext<?>(v13972)
  t283 = concat(0x0, ((0x12d + extract<15:0>(v5850)) + zext<?>(v13993)))
  t284 = zext<?>(v14018)
  t285 = zext<?>(v14026)
  t286 = (v14034 * v14027)
  t287 = (v14040 * v14027)
  t288 = (v14046 * v13910)
  t289 = (v14052 * v13910)
  t290 = (v14058 + v13902)
  t291 = (v14048 + v13902)
  t292 = (v14054 + v13902)
  t293 = (v13902 - v14084)
  t294 = (v14036 + v14086)
  t295 = (v14106 + v14042)
  t296 = (v14060 - v13914)
  t297 = (v14068 - v13914)
  t298 = (v14076 - v13914)
  t299 = (v13886 + v14084)
  t300 = (v14298 + v14290)
  t301 = (v14518 * v14520)
  t302 = (v14526 * v14520)
  t303 = (v13503 + v14528)
  t304 = (v14544 + v14552)
  t305 = (v14567 + v14575)
  t306 = (v14552 + v14583)
  t307 = (v14603 + v14575)
  t308 = (v14522 + v3584)
  t309 = (v14671 + v14663)
  t310 = (v14673 + v13507)
  t311 = (v14988 * v14986)
  t312 = (v14994 >> 0x20)
  t313 = (v15003 >> 0x3c)
  t314 = (v14996 >> (zext<64>(extract<7:0>(v15005)) & 0x3f))
  t315 = (v15012 ^ v14990)
  t316 = (v15021 * v14986)
  t317 = (v15028 ^ v14984)
  t318 = (v15039 * v15032)
  t319 = (v15045 ^ v15041)
  t320 = concat(extract<63:8>(v15047), 0x0)
  t321 = concat(extract<63:8>(v15047), 0x8)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v2993)
  t407 = extract<55:48>(v2993)
  t408 = extract<47:40>(v2993)
  t409 = extract<39:32>(v2993)
  t410 = extract<31:24>(v2993)
  t411 = extract<23:16>(v2993)
  t412 = extract<15:8>(v2993)
  t413 = extract<31:0>(v3008)
  t414 = (v3012 >> 0x15)
  t415 = (v3025 & 0x1fffff)
  t416 = extract<31:0>((0x1f8001 + v3008))
  t417 = (v3036 & 0x1fffff)
  t418 = (v3039 - v3028)
  t419 = (extract<31:0>(v3055) - 0x1)
  t420 = (v3063 >> 0xa)
  t421 = (v3071 & 0x1)
  t422 = extract<63:56>(v3008)
  t423 = extract<55:48>(v3008)
  t424 = extract<47:40>(v3008)
  t425 = extract<39:32>(v3008)
  t426 = extract<31:24>(v3008)
  t427 = extract<23:16>(v3008)
  t428 = extract<15:8>(v3008)
  t429 = (v3098 >> 0x1f)
  t430 = extract<31:0>(v3152)
  t431 = extract<31:0>(v3225)
  t432 = extract<31:0>(v3297)
  t433 = extract<31:0>(v3389)
  t434 = (((extract<7:0>(v3101) ^ (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079))))) & extract<7:0>(v3101)) ^ (((v3449 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3101) ^ extract<7:0>(v3079)) & extract<7:0>(v3101)) ^ extract<7:0>(v3079)))))
  t435 = zext<?>(v3503)
  t436 = extract<63:56>(v3505)
  t437 = extract<55:48>(v3505)
  t438 = extract<47:40>(v3505)
  t439 = extract<39:32>(v3505)
  t440 = extract<31:24>(v3504)
  t441 = extract<23:16>(v3504)
  t442 = extract<15:8>(v3504)
  t443 = extract<63:56>(v3545)
  t444 = extract<55:48>(v3545)
  t445 = extract<47:40>(v3545)
  t446 = extract<39:32>(v3545)
  t447 = extract<31:24>(v3545)
  t448 = extract<23:16>(v3545)
  t449 = extract<15:8>(v3545)
  t450 = extract<63:56>(v3558)
  t451 = extract<55:48>(v3558)
  t452 = extract<47:40>(v3558)
  t453 = extract<39:32>(v3558)
  t454 = extract<31:24>(v3558)
  t455 = extract<23:16>(v3558)
  t456 = extract<15:8>(v3558)
  t457 = extract<63:56>(v3571)
  t458 = extract<55:48>(v3571)
  t459 = extract<47:40>(v3571)
  t460 = extract<39:32>(v3571)
  t461 = extract<31:24>(v3571)
  t462 = extract<23:16>(v3571)
  t463 = extract<15:8>(v3571)
  t464 = extract<63:56>(v3597)
  t465 = extract<55:48>(v3597)
  t466 = extract<47:40>(v3597)
  t467 = extract<39:32>(v3597)
  t468 = extract<31:24>(v3597)
  t469 = extract<23:16>(v3597)
  t470 = extract<15:8>(v3597)
  t471 = extract<63:56>(v3623)
  t472 = extract<55:48>(v3623)
  t473 = extract<47:40>(v3623)
  t474 = extract<39:32>(v3623)
  t475 = extract<31:24>(v3623)
  t476 = extract<23:16>(v3623)
  t477 = extract<15:8>(v3623)
  t478 = extract<63:56>(v3662)
  t479 = extract<55:48>(v3662)
  t480 = extract<47:40>(v3662)
  t481 = extract<39:32>(v3662)
  t482 = extract<31:24>(v3662)
  t483 = extract<23:16>(v3662)
  t484 = extract<15:8>(v3662)
  t485 = extract<31:0>(v5252)
  t486 = (v5254 & 0xfffffff)
  t487 = (v5285 >> 0x1c)
  t488 = -(v5257)
  t489 = (v5290 + extract<31:0>(v5313))
  t490 = (v5315 & 0xfffffff)
  t491 = -(v5348)
  t492 = (((((~(v5307) & ~(v5311)) == 1) ? 0x1 : 0x0) & ((v5382 == 1) ? 0x1 : 0x0)) | (((~(v5367) & ~(v5371)) == 1) ? 0x1 : 0x0))
  t493 = zext<?>(v5408)
  t494 = extract<31:0>((v5288 * 0x8))
  t495 = (0x1bf8707 >> (zext<32>(extract<7:0>((v5288 * 0x8))) & 0x1f))
  t496 = extract<31:0>((v5472 + v5487))
  t497 = extract<63:56>(v5472)
  t498 = extract<55:48>(v5472)
  t499 = extract<47:40>(v5472)
  t500 = extract<39:32>(v5472)
  t501 = extract<31:24>(v5471)
  t502 = extract<23:16>(v5471)
  t503 = extract<15:8>(v5471)
  t504 = extract<31:0>((v5491 + v5491))
  t505 = ((extract<7:0>((v5472 + v5487)) & 0x1f) - 0x7)
  t506 = ((extract<7:0>((v5472 + v5487)) & 0x1f) - ((extract<7:0>((v5472 + v5487)) - extract<7:0>((v5491 + v5491))) & 0x1f))
  t507 = (((((extract<7:0>(v5471) >> 0x5) + zext<?>(v5572)) - (((extract<7:0>(v5471) & 0x7) >> 0x4) + zext<?>(v5595))) << 0x5) | ((extract<7:0>((v5472 + v5487)) - extract<7:0>((v5491 + v5491))) & 0x1f))
  t508 = concat(v5440, v5441, v5442, v5624)
  t509 = (v5627 & 0x7)
  t510 = (v5643 + v5643)
  t511 = extract<31:0>((v5628 + v5487))
  t512 = (v5660 - v5651)
  t513 = (v5660 & 0x1fffff)
  t514 = (v5627 >> 0x15)
  t515 = (v5676 - 0x7)
  t516 = (v5665 & 0x1fffff)
  t517 = (v5676 - v5708)
  t518 = (extract<31:0>(v5726) << 0x15)
  t519 = (v5734 | v5708)
  t520 = extract<31:24>(v5742)
  t521 = extract<23:16>(v5742)
  t522 = extract<15:8>(v5742)
  t523 = extract<7:0>(v5742)
  t524 = extract<63:56>(v5835)
  t525 = extract<55:48>(v5835)
  t526 = extract<47:40>(v5835)
  t527 = extract<39:32>(v5835)
  t528 = (v5742 >> 0x15)
  t529 = extract<31:24>(v5850)
  t530 = extract<23:16>(v5850)
  t531 = extract<15:8>(v5850)
  t532 = extract<7:0>(v5850)
  t533 = (v5742 + 0x1)
  t534 = (v5865 & 0x1fffff)
  t535 = (v5873 - 0x1)
  t536 = (extract<31:0>(v5889) << 0x15)
  t537 = (v5897 | v5873)
  t538 = extract<63:56>(v5906)
  t539 = extract<55:48>(v5906)
  t540 = extract<47:40>(v5906)
  t541 = extract<39:32>(v5906)
  t542 = extract<31:24>(v5905)
  t543 = extract<23:16>(v5905)
  t544 = extract<15:8>(v5905)
  t545 = (0x1 | v3503)
  t546 = zext<?>(v6295)
  t547 = extract<31:0>(v6617)
  t548 = extract<31:0>(v6690)
  t549 = extract<31:0>(v6763)
  t550 = extract<31:0>(v6835)
  t551 = extract<31:0>(v6955)
  t552 = (v6994 - v7001)
  t553 = (extract<31:0>(v7013) & extract<31:0>(v6938))
  t554 = extract<63:56>(v7016)
  t555 = extract<55:48>(v7016)
  t556 = extract<47:40>(v7016)
  t557 = extract<39:32>(v7016)
  t558 = extract<31:24>(v7015)
  t559 = extract<23:16>(v7015)
  t560 = extract<15:8>(v7015)
  t561 = extract<7:0>(v5905)
  t562 = extract<63:56>(v7690)
  t563 = extract<55:48>(v7690)
  t564 = extract<47:40>(v7690)
  t565 = extract<39:32>(v7690)
  t566 = extract<31:24>(v7690)
  t567 = extract<23:16>(v7690)
  t568 = extract<15:8>(v7690)
  t569 = extract<63:56>(v8352)
  t570 = extract<55:48>(v8352)
  t571 = extract<47:40>(v8352)
  t572 = extract<39:32>(v8352)
  t573 = extract<31:24>(v8352)
  t574 = extract<23:16>(v8352)
  t575 = extract<15:8>(v8352)
  t576 = extract<63:56>(v8753)
  t577 = extract<55:48>(v8753)
  t578 = extract<47:40>(v8753)
  t579 = extract<39:32>(v8753)
  t580 = extract<31:24>(v8753)
  t581 = extract<23:16>(v8753)
  t582 = extract<15:8>(v8753)
  t583 = extract<63:56>(v8844)
  t584 = extract<55:48>(v8844)
  t585 = extract<47:40>(v8844)
  t586 = extract<39:32>(v8844)
  t587 = extract<31:24>(v8844)
  t588 = extract<23:16>(v8844)
  t589 = extract<15:8>(v8844)
  t590 = extract<63:56>(v9017)
  t591 = extract<55:48>(v9017)
  t592 = extract<47:40>(v9017)
  t593 = extract<39:32>(v9017)
  t594 = extract<31:24>(v9017)
  t595 = extract<23:16>(v9017)
  t596 = extract<15:8>(v9017)
  t597 = extract<63:56>(v9093)
  t598 = extract<55:48>(v9093)
  t599 = extract<47:40>(v9093)
  t600 = extract<39:32>(v9093)
  t601 = extract<31:24>(v9093)
  t602 = extract<23:16>(v9093)
  t603 = extract<15:8>(v9093)
  t604 = (v5471 & 0x7)
  t605 = (v9132 + v9132)
  t606 = (0x7 + v5471)
  t607 = (v9149 - v9140)
  t608 = (v5471 & 0xfffffff)
  t609 = (v9149 & 0xfffffff)
  t610 = (v9160 & 0xfffffff)
  t611 = (v5471 >> 0x1c)
  t612 = (v9196 - v9188)
  t613 = (v9212 + zext<?>(v9222))
  t614 = (v9196 - v9204)
  t615 = (v9230 - zext<?>(v9241))
  t616 = (v9249 - v9230)
  t617 = (v9230 - v9212)
  t618 = (extract<7:0>((zext<16>((((~(v9297) & ~(v9301)) == 1) ? 0x1 : 0x0)) * 0xbd)) + zext<?>(v9311))
  t619 = zext<?>(v9325)
  t620 = extract<31:0>(v9386)
  t621 = (0x5bafcb7b * extract<31:0>(v3008))
  t622 = extract<31:0>((v9524 + v9496))
  t623 = (v9523 >> 0x5)
  t624 = ((extract<7:0>((v9524 + v9496)) & 0x1f) - 0xa)
  t625 = ((extract<7:0>((v9524 + v9496)) & 0x1f) - ((extract<7:0>((v9524 + v9496)) - (extract<7:0>(v9523) | 0xaa)) & 0x1f))
  t626 = extract<63:56>(v9601)
  t627 = extract<55:48>(v9601)
  t628 = extract<47:40>(v9601)
  t629 = extract<39:32>(v9601)
  t630 = extract<31:24>(v9600)
  t631 = extract<23:16>(v9600)
  t632 = extract<15:8>(v9600)
  t633 = (0xf233ff5a >> (zext<32>((((((extract<7:0>(v9600) + 0x5) + zext<?>(v9619)) - ((extract<7:0>(v9600) | 0x5) + zext<?>(v9642))) << 0x5) | ((extract<7:0>((v9524 + v9496)) - (extract<7:0>(v9523) | 0xaa)) & 0x1f))) & 0x1f))
  t634 = (v12321 & 0x7)
  t635 = (v12333 + v12333)
  t636 = extract<31:0>((v12322 + v12331))
  t637 = (v12350 - v12341)
  t638 = (v12350 & 0xfffffff)
  t639 = (v12357 & 0xfffffff)
  t640 = (v12321 >> 0x1c)
  t641 = (0x7 - v12366)
  t642 = (v12382 + extract<31:0>(v12405))
  t643 = (v12366 - v12374)
  t644 = (v12407 - zext<?>(v12418))
  t645 = (v12426 - v12407)
  t646 = (extract<7:0>((zext<16>((((~(v12486) & ~(v12490)) == 1) ? 0x1 : 0x0)) * 0xbd)) + ((((~(v12399) & ~(v12403)) == 1) ? 0x1 : 0x0) & ((v12473 == 1) ? 0x1 : 0x0)))
  t647 = zext<?>(v12506)
  t648 = extract<63:56>(v13507)
  t649 = extract<55:48>(v13507)
  t650 = extract<47:40>(v13507)
  t651 = extract<39:32>(v13507)
  t652 = extract<31:24>(v13507)
  t653 = extract<23:16>(v13507)
  t654 = extract<15:8>(v13507)
  t655 = extract<63:56>(v13533)
  t656 = extract<55:48>(v13533)
  t657 = extract<47:40>(v13533)
  t658 = extract<39:32>(v13533)
  t659 = extract<31:24>(v13533)
  t660 = extract<23:16>(v13533)
  t661 = extract<15:8>(v13533)
  t662 = extract<63:56>(v13546)
  t663 = extract<55:48>(v13546)
  t664 = extract<47:40>(v13546)
  t665 = extract<39:32>(v13546)
  t666 = extract<31:24>(v13546)
  t667 = extract<23:16>(v13546)
  t668 = extract<15:8>(v13546)
  t669 = extract<63:56>(v13559)
  t670 = extract<55:48>(v13559)
  t671 = extract<47:40>(v13559)
  t672 = extract<39:32>(v13559)
  t673 = extract<31:24>(v13559)
  t674 = extract<23:16>(v13559)
  t675 = extract<15:8>(v13559)
  t676 = extract<63:56>(v12729)
  t677 = extract<55:48>(v12729)
  t678 = extract<47:40>(v12729)
  t679 = extract<39:32>(v12729)
  t680 = extract<31:24>(v12729)
  t681 = extract<23:16>(v12729)
  t682 = extract<15:8>(v12729)
  t683 = extract<31:0>((v13938 + v13945))
  t684 = (v13947 + 0x7dc632a9)
  t685 = (v13950 & 0x1fffff)
  t686 = (v13972 - 0xf397e)
  t687 = (extract<31:0>(v13999) << 0x15)
  t688 = (v14018 | v13972)
  t689 = extract<63:56>(v14314)
  t690 = extract<55:48>(v14314)
  t691 = extract<47:40>(v14314)
  t692 = extract<39:32>(v14314)
  t693 = extract<31:24>(v14314)
  t694 = extract<23:16>(v14314)
  t695 = extract<15:8>(v14314)
  t696 = extract<63:56>(v14751)
  t697 = extract<55:48>(v14751)
  t698 = extract<47:40>(v14751)
  t699 = extract<39:32>(v14751)
  t700 = extract<31:24>(v14751)
  t701 = extract<23:16>(v14751)
  t702 = extract<15:8>(v14751)
  t703 = extract<63:56>(v14727)
  t704 = extract<55:48>(v14727)
  t705 = extract<47:40>(v14727)
  t706 = extract<39:32>(v14727)
  t707 = extract<31:24>(v14727)
  t708 = extract<23:16>(v14727)
  t709 = extract<15:8>(v14727)
  t710 = extract<63:56>(v14749)
  t711 = extract<55:48>(v14749)
  t712 = extract<47:40>(v14749)
  t713 = extract<39:32>(v14749)
  t714 = extract<31:24>(v14749)
  t715 = extract<23:16>(v14749)
  t716 = extract<15:8>(v14749)
  t717 = extract<63:56>(v14735)
  t718 = extract<55:48>(v14735)
  t719 = extract<47:40>(v14735)
  t720 = extract<39:32>(v14735)
  t721 = extract<31:24>(v14735)
  t722 = extract<23:16>(v14735)
  t723 = extract<15:8>(v14735)
  t724 = extract<63:56>(v14767)
  t725 = extract<55:48>(v14767)
  t726 = extract<47:40>(v14767)
  t727 = extract<39:32>(v14767)
  t728 = extract<31:24>(v14767)
  t729 = extract<23:16>(v14767)
  t730 = extract<15:8>(v14767)
  t731 = extract<63:56>(v14765)
  t732 = extract<55:48>(v14765)
  t733 = extract<47:40>(v14765)
  t734 = extract<39:32>(v14765)
  t735 = extract<31:24>(v14765)
  t736 = extract<23:16>(v14765)
  t737 = extract<15:8>(v14765)
  t738 = (v15047 - 0x40)
  t739 = (v15047 - 0x320)
  t740 = extract<63:56>(v14982)
  t741 = extract<55:48>(v14982)
  t742 = extract<47:40>(v14982)
  t743 = extract<39:32>(v14982)
  t744 = extract<31:24>(v14982)
  t745 = extract<23:16>(v14982)
  t746 = extract<15:8>(v14982)
  t747 = extract<63:56>(v15047)
  t748 = extract<55:48>(v15047)
  t749 = extract<47:40>(v15047)
  t750 = extract<39:32>(v15047)
  t751 = extract<31:24>(v15047)
  t752 = extract<23:16>(v15047)
  t753 = extract<15:8>(v15047)
  t754 = extract<63:56>(v14984)
  t755 = extract<55:48>(v14984)
  t756 = extract<47:40>(v14984)
  t757 = extract<39:32>(v14984)
  t758 = extract<31:24>(v14984)
  t759 = extract<23:16>(v14984)
  t760 = extract<15:8>(v14984)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415b2c36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405c372b: mov rbp, rsp
    rbp = v2770;

    // 0x1405c3735: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1405c3744: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1405c3774: mov rdi, rdx
    rdi = v2854;

    // 0x1405c3782: mov rdx, rsi
    rdx = v2792;

    // 0x1405c37e3: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1405c37fc: imul rdi, rax
    rdi = t1;

    // 0x1405c3800: mov eax, edi
    rax = t2;

    // 0x1405c3802: shr eax, 0x15
    rax = t3;

    // 0x1405c380a: mov ecx, edi
    rcx = t4;

    // 0x1405c380c: and ecx, ebx
    rcx = t5;

    // 0x1405c380e: lea esi, [rdi + 0x1f8001]
    rsi = t6;

    // 0x1405c3814: and esi, ebx
    rsi = t7;

    // 0x1405c3818: adc ax, 0
    rax = t8;

    // 0x1405c381c: dec eax
    rax = t9;

    // 0x1405c381e: shr eax, 0xa
    rax = t10;

    // 0x1405c3821: and eax, 1
    rax = t11;

    // 0x1405c382b: mov ebx, edi
    rbx = t12;

    // 0x1405c382d: shr ebx, 0x1f
    rbx = t13;

    // 0x1405c3830: mov r10d, ebx
    r10 = t13;

    // 0x1405c3833: xor r10b, al
    r10 = t14;

    // 0x1405c3836: and r10b, bl
    r10 = t15;

    // 0x1405c3839: xor r10b, al
    r10 = t16;

    // 0x1405c383c: mov r11d, edi
    r11 = t17;

    // 0x1405c3849: mov r14, r11
    r14 = v3133;

    // 0x1405c384c: xor r14, rsi
    r14 = t18;

    // 0x1405c384f: imul r14, rsi
    r14 = t19;

    // 0x1405c3853: mov rax, r14
    rax = v3146;

    // 0x1405c3856: shr rax, 0x3c
    rax = t20;

    // 0x1405c3865: mov rdi, r14
    rdi = v3146;

    // 0x1405c386b: shr rdi, cl
    rdi = t21;

    // 0x1405c386e: mov ecx, eax
    rcx = t22;

    // 0x1405c3870: shr rdi, cl
    rdi = t23;

    // 0x1405c3873: xor rdi, r14
    rdi = t24;

    // 0x1405c3876: imul rdi, rsi
    rdi = t25;

    // 0x1405c3884: mov r15, r11
    r15 = v3133;

    // 0x1405c3887: xor r15, r14
    r15 = t26;

    // 0x1405c388a: imul r15, r14
    r15 = t27;

    // 0x1405c388e: mov rax, r15
    rax = v3219;

    // 0x1405c3891: shr rax, 0x3c
    rax = t28;

    // 0x1405c3895: mov rsi, r15
    rsi = v3219;

    // 0x1405c389b: shr rsi, cl
    rsi = t29;

    // 0x1405c389e: mov ecx, eax
    rcx = t30;

    // 0x1405c38a0: shr rsi, cl
    rsi = t31;

    // 0x1405c38a3: xor rsi, r15
    rsi = t32;

    // 0x1405c38a6: imul rsi, r14
    rsi = t33;

    // 0x1405c38aa: xor rdi, rsi
    rdi = t34;

    // 0x1405c38b7: xor r14, rdi
    r14 = t35;

    // 0x1405c38c4: mov r15, r11
    r15 = v3133;

    // 0x1405c38c7: xor r15, rdi
    r15 = t36;

    // 0x1405c38ca: imul r15, rdi
    r15 = t37;

    // 0x1405c38ce: mov rax, r15
    rax = v3291;

    // 0x1405c38d1: shr rax, 0x3c
    rax = t38;

    // 0x1405c38dc: mov r12, r15
    r12 = v3291;

    // 0x1405c38e6: shr r12, cl
    r12 = t39;

    // 0x1405c38e9: mov ecx, eax
    rcx = t40;

    // 0x1405c38eb: shr r12, cl
    r12 = t41;

    // 0x1405c38ee: xor r12, r15
    r12 = t42;

    // 0x1405c38f1: imul r12, rdi
    r12 = t43;

    // 0x1405c38f5: xor r12, rsi
    r12 = t44;

    // 0x1405c3902: xor rdi, r12
    rdi = t45;

    // 0x1405c3905: or rdi, r14
    rdi = t46;

    // 0x1405c3912: xor r11, r14
    r11 = t47;

    // 0x1405c3915: imul r11, r14
    r11 = t48;

    // 0x1405c3919: mov rax, r11
    rax = v3383;

    // 0x1405c391c: shr rax, 0x3c
    rax = t49;

    // 0x1405c3920: mov r15, r11
    r15 = v3383;

    // 0x1405c3926: shr r15, cl
    r15 = t50;

    // 0x1405c3929: mov ecx, eax
    rcx = t51;

    // 0x1405c392b: shr r15, cl
    r15 = t52;

    // 0x1405c392e: xor r15, r11
    r15 = t53;

    // 0x1405c3931: imul r15, r14
    r15 = t54;

    // 0x1405c3935: xor r15, rsi
    r15 = t55;

    // 0x1405c3942: xor rax, r15
    rax = t56;

    // 0x1405c3945: or rax, rdi
    rax = t57;

    // 0x1405c3948: not r10b
    r10 = t58;

    // 0x1405c394b: setne al
    rax = t59;

    // 0x1405c394e: and al, r10b
    rax = t60;

    // 0x1405c3951: mov ecx, ebx
    rcx = t13;

    // 0x1405c3953: xor cl, al
    rcx = t61;

    // 0x1405c3955: and cl, bl
    rcx = t62;

    // 0x1405c3968: xor cl, al
    rcx = t63;

    // 0x1405c396a: movzx eax, cl
    rax = t64;

    // 0x1405c3971: imul r9, rax
    r9 = t65;

    // 0x1405c3975: add rsi, r9
    rsi = t66;

    // 0x1405c3978: mov r13, qword ptr [rbp - 0x198]
    r13 = v2673;

    // 0x1405c397f: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1405c398a: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x1405c3995: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x1405c39a0: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x1405c39ae: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x1405c39bc: mov rax, qword ptr [r13 + 0xe8]
    rax = v2051;

    // 0x1405c39ca: mov rax, qword ptr [r13 + 0xf0]
    rax = v2406;

    // 0x1405c39d8: mov rax, qword ptr [r13 + 0xf8]
    rax = v2053;

    // 0x1405c3a02: mov rax, qword ptr [r13 + 0x158]
    rax = v2059;

    // 0x1405c3a3a: mov rsi, rax
    rsi = v3705;

    // 0x1405c3a7a: mov r8, rcx
    r8 = v3847;

    // 0x1405c3d84: mov r8, qword ptr [rbp - 0x180]
    r8 = v3610;

    // 0x1405c3d8f: add rsi, qword ptr [rbp - 0x30]
    rsi = v2952;

    // 0x1405c3dc9: mov r14, qword ptr [rbp - 0x58]
    r14 = v3505;

    // 0x1405c3dcd: imul rdi, r14
    rdi = t67;

    // 0x1405c3dd1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2873;

    // 0x1405c3dd8: add r8, rax
    r8 = v5204;

    // 0x1405c3ddb: add r8, rdi
    r8 = t68;

    // 0x1405c3de1: mov r15, qword ptr [rbp - 0x10]
    r15 = v2854;

    // 0x1405c3de9: mov r10, qword ptr [rbp - 0x78]
    r10 = v3677;

    // 0x1405c3df3: mov rax, qword ptr [rbp - 0x110]
    rax = v3008;

    // 0x1405c3dfa: lea r9d, [r10 + rax]
    r9 = t69;

    // 0x1405c3dfe: and r9d, r13d
    r9 = t70;

    // 0x1405c3e01: mov rdi, r10
    rdi = v5241;

    // 0x1405c3e04: mov r12, r10
    r12 = v5241;

    // 0x1405c3e10: mov r11d, eax
    r11 = t71;

    // 0x1405c3e13: mov r10, rax
    r10 = v5252;

    // 0x1405c3e16: shr r11d, 0x1c
    r11 = t72;

    // 0x1405c3e1f: seta al
    rax = t73;

    // 0x1405c3e22: add r11d, eax
    r11 = t74;

    // 0x1405c3e25: add edi, r11d
    rdi = t74;

    // 0x1405c3e28: mov esi, edi
    rsi = t74;

    // 0x1405c3e2a: shl rdi, 0x1c
    rdi = t75;

    // 0x1405c3e2e: or r9, rdi
    r9 = t76;

    // 0x1405c3e31: and esi, r13d
    rsi = t77;

    // 0x1405c3e34: mov rdi, r12
    rdi = v5267;

    // 0x1405c3e44: seta cl
    rcx = t78;

    // 0x1405c3e4a: sete dl
    rdx = t79;

    // 0x1405c3e4d: and al, dl
    rax = t80;

    // 0x1405c3e4f: or al, cl
    rax = t81;

    // 0x1405c3e51: add al, dil
    rax = t81;

    // 0x1405c3e54: movzx eax, al
    rax = t82;

    // 0x1405c3e57: shl rax, 0x38
    rax = t83;

    // 0x1405c3e65: and r9, rcx
    r9 = t84;

    // 0x1405c3e68: or r9, rax
    r9 = t85;

    // 0x1405c3e6b: mov r11, qword ptr [rbp - 0x50]
    r11 = v3690;

    // 0x1405c3e81: sub rax, r9
    rax = t86;

    // 0x1405c3e84: sub r9, r12
    r9 = t87;

    // 0x1405c3e87: imul rax, r14
    rax = t88;

    // 0x1405c3e8b: lea ecx, [r10*8]
    rcx = t89;

    // 0x1405c3e93: shr esi, cl
    rsi = t90;

    // 0x1405c3e95: add rax, r9
    rax = t91;

    // 0x1405c3e9d: mov edx, esi
    rdx = t90;

    // 0x1405c3e9f: and dl, r9b
    rdx = t92;

    // 0x1405c3ea2: lea ecx, [rsi + r9]
    rcx = t93;

    // 0x1405c3ea6: mov r8, rsi
    r8 = v5472;

    // 0x1405c3eb0: mov ebx, ecx
    rbx = t93;

    // 0x1405c3eb2: lea esi, [rdx + rdx]
    rsi = t94;

    // 0x1405c3eb5: sub cl, sil
    rcx = t95;

    // 0x1405c3ec3: and bl, 0x1f
    rbx = t96;

    // 0x1405c3ecd: shr r8b, 5
    r8 = t97;

    // 0x1405c3ed1: shr dl, 4
    rdx = t98;

    // 0x1405c3ed7: adc r8b, dil
    r8 = t99;

    // 0x1405c3eda: and cl, 0x1f
    rcx = t100;

    // 0x1405c3edf: sbb r8b, dl
    r8 = t101;

    // 0x1405c3ee2: shl r8b, 5
    r8 = t102;

    // 0x1405c3ee6: or r8b, cl
    r8 = t103;

    // 0x1405c3eed: mov eax, dword ptr [r11 + r12]
    rax = t104;

    // 0x1405c3ef1: mov ecx, eax
    rcx = t104;

    // 0x1405c3efa: and ecx, r9d
    rcx = t105;

    // 0x1405c3efd: add ecx, ecx
    rcx = t106;

    // 0x1405c3eff: lea edx, [rax + r9]
    rdx = t107;

    // 0x1405c3f03: mov esi, edx
    rsi = t107;

    // 0x1405c3f05: sub edx, ecx
    rdx = t108;

    // 0x1405c3f0c: and esi, ecx
    rsi = t109;

    // 0x1405c3f0e: shr eax, 0x15
    rax = t110;

    // 0x1405c3f14: adc ax, 0
    rax = t111;

    // 0x1405c3f18: and edx, ecx
    rdx = t112;

    // 0x1405c3f21: sbb ax, 0
    rax = t113;

    // 0x1405c3f25: shl eax, 0x15
    rax = t114;

    // 0x1405c3f28: or eax, edx
    rax = t115;

    // 0x1405c3f38: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x1405c3f3f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2952;

    // 0x1405c3f43: mov rcx, rsi
    rcx = v5768;

    // 0x1405c3f67: imul rdx, r14
    rdx = t116;

    // 0x1405c3f6b: add rcx, rdx
    rcx = t117;

    // 0x1405c3f76: mov eax, dword ptr [rcx + r12]
    rax = t115;

    // 0x1405c3f81: mov ecx, eax
    rcx = t115;

    // 0x1405c3f83: shr ecx, 0x15
    rcx = t118;

    // 0x1405c3f8c: inc eax
    rax = t119;

    // 0x1405c3f8e: and eax, ebx
    rax = t120;

    // 0x1405c3f93: adc cx, 0
    rcx = t121;

    // 0x1405c3f97: shl ecx, 0x15
    rcx = t122;

    // 0x1405c3f9a: or ecx, eax
    rcx = t123;

    // 0x1405c3fa3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2894;

    // 0x1405c3faa: mov rax, rsi
    rax = v5768;

    // 0x1405c3fc7: mov r15, qword ptr [rbp - 0x38]
    r15 = v5181;

    // 0x1405c3fcb: mov rdi, r15
    rdi = v5948;

    // 0x1405c3fce: xor rdi, rsi
    rdi = v5946;

    // 0x1405c3fd5: mov rax, rdi
    rax = v5959;

    // 0x1405c3fdc: mov rdx, rdi
    rdx = v5959;

    // 0x1405c3fff: mov rdi, r15
    rdi = v5948;

    // 0x1405c4002: xor rdi, rsi
    rdi = v6005;

    // 0x1405c4009: mov rax, rdi
    rax = v6016;

    // 0x1405c4010: mov r11, rdi
    r11 = v6016;

    // 0x1405c401b: shr r11, cl
    r11 = v6033;

    // 0x1405c4057: mov r8, r15
    r8 = v5948;

    // 0x1405c405a: mov r12, r15
    r12 = v5948;

    // 0x1405c405d: xor r8, rdx
    r8 = v6101;

    // 0x1405c4064: mov rax, r8
    rax = v6114;

    // 0x1405c406b: mov rbx, r8
    rbx = v6114;

    // 0x1405c40a5: xor r12, rbx
    r12 = v6192;

    // 0x1405c40ac: mov rax, r12
    rax = v6201;

    // 0x1405c40b3: mov r13, r12
    r13 = v6201;

    // 0x1405c40e8: mov r9, qword ptr [rbp - 0x58]
    r9 = v3505;

    // 0x1405c40ec: or al, r9b
    rax = t124;

    // 0x1405c40ef: movzx eax, al
    rax = t125;

    // 0x1405c40f2: imul rax, r14
    rax = t126;

    // 0x1405c40f6: mov rdx, r10
    rdx = v5924;

    // 0x1405c4109: add rcx, rax
    rcx = t127;

    // 0x1405c410c: mov r10, qword ptr [rbp - 0x10]
    r10 = v2854;

    // 0x1405c4114: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2792;

    // 0x1405c411e: add rsi, rcx
    rsi = v6339;

    // 0x1405c412f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2805;

    // 0x1405c413d: mov rax, r8
    rax = v6377;

    // 0x1405c415a: add rdi, rcx
    rdi = v6411;

    // 0x1405c4199: mov rdi, rbx
    rdi = v6368;

    // 0x1405c41a3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3623;

    // 0x1405c41aa: sub rcx, r10
    rcx = t128;

    // 0x1405c41ad: add rcx, rax
    rcx = t129;

    // 0x1405c41ba: add rax, rcx
    rax = t130;

    // 0x1405c41bd: mov rcx, rax
    rcx = v6509;

    // 0x1405c41cd: or rax, r9
    rax = v6286;

    // 0x1405c41d0: imul rcx, rax
    rcx = t131;

    // 0x1405c41d4: mov r15, rcx
    r15 = v6542;

    // 0x1405c41d7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5160;

    // 0x1405c41e4: imul rcx, rax
    rcx = t132;

    // 0x1405c41e8: mov rax, r10
    rax = v6487;

    // 0x1405c41ee: add r15, rax
    r15 = t133;

    // 0x1405c41f1: add rcx, rax
    rcx = t134;

    // 0x1405c41f4: mov r10, rcx
    r10 = v6588;

    // 0x1405c4201: mov r9, qword ptr [rbp - 0x80]
    r9 = v3662;

    // 0x1405c4205: mov rbx, r9
    rbx = v6600;

    // 0x1405c4208: xor rbx, r8
    rbx = t135;

    // 0x1405c420b: imul rbx, r8
    rbx = t136;

    // 0x1405c420f: mov rsi, rbx
    rsi = v6611;

    // 0x1405c4212: shr rsi, 0x3c
    rsi = t137;

    // 0x1405c421c: mov rdi, rbx
    rdi = v6611;

    // 0x1405c4221: shr rdi, cl
    rdi = t138;

    // 0x1405c4224: mov ecx, esi
    rcx = t139;

    // 0x1405c4226: shr rdi, cl
    rdi = t140;

    // 0x1405c4229: xor rdi, rbx
    rdi = t141;

    // 0x1405c422c: imul rdi, r8
    rdi = t142;

    // 0x1405c423a: mov r14, r9
    r14 = v6600;

    // 0x1405c423d: xor r14, rbx
    r14 = t143;

    // 0x1405c4240: imul r14, rbx
    r14 = t144;

    // 0x1405c4244: mov rsi, r14
    rsi = v6684;

    // 0x1405c4247: shr rsi, 0x3c
    rsi = t145;

    // 0x1405c424b: mov r8, r14
    r8 = v6684;

    // 0x1405c4250: shr r8, cl
    r8 = t146;

    // 0x1405c4253: mov ecx, esi
    rcx = t147;

    // 0x1405c4255: shr r8, cl
    r8 = t148;

    // 0x1405c4258: xor r8, r14
    r8 = t149;

    // 0x1405c425b: imul r8, rbx
    r8 = t150;

    // 0x1405c425f: xor rdi, r8
    rdi = t151;

    // 0x1405c426c: add rdx, rdi
    rdx = t152;

    // 0x1405c4279: mov rbx, r9
    rbx = v6600;

    // 0x1405c427c: xor rbx, rdi
    rbx = t153;

    // 0x1405c427f: imul rbx, rdi
    rbx = t154;

    // 0x1405c4283: mov rsi, rbx
    rsi = v6757;

    // 0x1405c4286: shr rsi, 0x3c
    rsi = t155;

    // 0x1405c428a: mov r13, rbx
    r13 = v6757;

    // 0x1405c428f: shr r13, cl
    r13 = t156;

    // 0x1405c4292: mov ecx, esi
    rcx = t157;

    // 0x1405c4294: shr r13, cl
    r13 = t158;

    // 0x1405c4297: xor r13, rbx
    r13 = t159;

    // 0x1405c429a: imul r13, rdi
    r13 = t160;

    // 0x1405c429e: xor r13, r8
    r13 = t161;

    // 0x1405c42ab: xor rbx, r13
    rbx = t162;

    // 0x1405c42b8: mov rsi, r9
    rsi = v6600;

    // 0x1405c42bb: xor rsi, rdi
    rsi = t163;

    // 0x1405c42be: imul rsi, rdi
    rsi = t164;

    // 0x1405c42c2: mov r14, rsi
    r14 = v6829;

    // 0x1405c42c5: shr r14, 0x3c
    r14 = t165;

    // 0x1405c42c9: mov r13, rsi
    r13 = v6829;

    // 0x1405c42ce: shr r13, cl
    r13 = t166;

    // 0x1405c42d1: mov ecx, r14d
    rcx = t167;

    // 0x1405c42d4: shr r13, cl
    r13 = t168;

    // 0x1405c42d7: xor r13, rsi
    r13 = t169;

    // 0x1405c42da: imul r13, rdi
    r13 = t170;

    // 0x1405c42de: xor r13, r8
    r13 = t171;

    // 0x1405c42eb: xor rcx, r13
    rcx = t172;

    // 0x1405c42ee: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2854;

    // 0x1405c4301: mov r15, rsi
    r15 = v6890;

    // 0x1405c430d: or rcx, rbx
    rcx = t173;

    // 0x1405c4310: sete dil
    rdi = t174;

    // 0x1405c431e: xor r9, rbx
    r9 = t175;

    // 0x1405c4321: imul r9, rbx
    r9 = t176;

    // 0x1405c4325: mov rsi, r9
    rsi = v6949;

    // 0x1405c4328: shr rsi, 0x3c
    rsi = t177;

    // 0x1405c432c: mov r14, r9
    r14 = v6949;

    // 0x1405c4331: shr r14, cl
    r14 = t178;

    // 0x1405c4334: mov ecx, esi
    rcx = t179;

    // 0x1405c4336: shr r14, cl
    r14 = t180;

    // 0x1405c4339: xor r14, r9
    r14 = t181;

    // 0x1405c433c: imul r14, rbx
    r14 = t182;

    // 0x1405c4340: xor r14, r8
    r14 = t183;

    // 0x1405c4355: sete al
    rax = t184;

    // 0x1405c4358: and eax, edi
    rax = t185;

    // 0x1405c435a: mov r9, rax
    r9 = v7016;

    // 0x1405c4370: mov r10, rax
    r10 = v7047;

    // 0x1405c4381: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5181;

    // 0x1405c4385: xor rdi, rsi
    rdi = v7067;

    // 0x1405c438c: mov rax, rdi
    rax = v7078;

    // 0x1405c4393: mov r8, rdi
    r8 = v7078;

    // 0x1405c43ad: mov rax, r8
    rax = v7124;

    // 0x1405c43b7: imul rdx, r9
    rdx = t186;

    // 0x1405c43bb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1405c43d0: sub r11, rdx
    r11 = t187;

    // 0x1405c43d7: add r11, rdx
    r11 = v7144;

    // 0x1405c43da: sub rax, r11
    rax = t188;

    // 0x1405c43e7: add r15, rax
    r15 = t189;

    // 0x1405c440a: mov rdi, r12
    rdi = v7212;

    // 0x1405c440d: xor rdi, rsi
    rdi = v7216;

    // 0x1405c4414: mov rax, rdi
    rax = v7227;

    // 0x1405c441b: mov rdx, rdi
    rdx = v7227;

    // 0x1405c4435: mov r9, r12
    r9 = v7212;

    // 0x1405c4438: xor r9, rdi
    r9 = v7267;

    // 0x1405c443f: mov rax, r9
    rax = v7278;

    // 0x1405c4446: mov r8, r9
    r8 = v7278;

    // 0x1405c4450: shr r8, cl
    r8 = v7295;

    // 0x1405c4488: mov r9, r12
    r9 = v7212;

    // 0x1405c448b: xor r9, rdx
    r9 = v7366;

    // 0x1405c4492: mov rax, r9
    rax = v7377;

    // 0x1405c4499: mov r14, r9
    r14 = v7377;

    // 0x1405c44da: mov r9, r12
    r9 = v7212;

    // 0x1405c44dd: xor r9, rdx
    r9 = v7466;

    // 0x1405c44e4: mov rax, r9
    rax = v7477;

    // 0x1405c44eb: mov r13, r9
    r13 = v7477;

    // 0x1405c4518: mov rax, qword ptr [rbp - 0x188]
    rax = v5906;

    // 0x1405c4526: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5820;

    // 0x1405c4537: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6347;

    // 0x1405c454d: mov rsi, rcx
    rsi = v7591;

    // 0x1405c455a: xor r12, r9
    r12 = v7595;

    // 0x1405c4561: mov rax, r12
    rax = v7604;

    // 0x1405c4568: mov r10, r12
    r10 = v7604;

    // 0x1405c4593: mov rbx, r15
    rbx = v7326;

    // 0x1405c4596: add rbx, r11
    rbx = v7182;

    // 0x1405c4599: mov rax, r10
    rax = v7670;

    // 0x1405c459c: sub rax, rbx
    rax = t190;

    // 0x1405c45b0: add rcx, rax
    rcx = t191;

    // 0x1405c45b3: mov r11, rcx
    r11 = v7721;

    // 0x1405c45c0: mov r8, rdx
    r8 = v7576;

    // 0x1405c45c3: xor r8, r9
    r8 = v7731;

    // 0x1405c45ca: mov rax, r8
    rax = v7742;

    // 0x1405c45d1: mov rdi, r8
    rdi = v7742;

    // 0x1405c45ec: mov r15, rdx
    r15 = v7576;

    // 0x1405c45ef: xor r15, r10
    r15 = v7782;

    // 0x1405c45f6: mov rax, r15
    rax = v7793;

    // 0x1405c45fd: mov r8, r15
    r8 = v7793;

    // 0x1405c4642: mov r10, rdx
    r10 = v7576;

    // 0x1405c4645: xor r10, rdi
    r10 = v7882;

    // 0x1405c464c: mov rax, r10
    rax = v7893;

    // 0x1405c4653: mov r15, r10
    r15 = v7893;

    // 0x1405c4688: mov r15, rdx
    r15 = v7576;

    // 0x1405c4692: xor r15, r10
    r15 = v7963;

    // 0x1405c4699: mov rax, r15
    rax = v7985;

    // 0x1405c46a0: mov r12, r15
    r12 = v7985;

    // 0x1405c46ca: mov r12, rcx
    r12 = v8053;

    // 0x1405c46d7: mov r15, rdx
    r15 = v7576;

    // 0x1405c46da: xor r15, r10
    r15 = v8057;

    // 0x1405c46e1: mov rax, r15
    rax = v8068;

    // 0x1405c46e8: mov r13, r15
    r13 = v8068;

    // 0x1405c46f3: shr r13, cl
    r13 = v8085;

    // 0x1405c4707: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x1405c471c: mov rdx, r12
    rdx = v8156;

    // 0x1405c4734: add r11, rbx
    r11 = v7690;

    // 0x1405c4737: mov rax, r13
    rax = v8176;

    // 0x1405c473a: sub rax, r11
    rax = t192;

    // 0x1405c4747: add r8, rax
    r8 = t193;

    // 0x1405c474a: mov r12, qword ptr [rbp - 0x58]
    r12 = v3505;

    // 0x1405c474e: and r12b, byte ptr [rbp - 0x10]
    r12 = t194;

    // 0x1405c475c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3677;

    // 0x1405c4760: mov r10, rsi
    r10 = v8234;

    // 0x1405c4763: xor r10, r9
    r10 = v8232;

    // 0x1405c476a: mov rax, r10
    rax = v8245;

    // 0x1405c4771: mov rdi, r10
    rdi = v8245;

    // 0x1405c477f: shr rdi, cl
    rdi = v8264;

    // 0x1405c4793: mov r10, rsi
    r10 = v8234;

    // 0x1405c4796: xor r10, r9
    r10 = v8291;

    // 0x1405c479d: mov rax, r10
    rax = v8302;

    // 0x1405c47a4: mov r15, r10
    r15 = v8302;

    // 0x1405c47c1: add r11, r8
    r11 = v8195;

    // 0x1405c47d2: sub r9, r11
    r9 = t195;

    // 0x1405c47f7: mov r11, rsi
    r11 = v8234;

    // 0x1405c47fa: mov r12, rsi
    r12 = v8234;

    // 0x1405c47fd: xor r12, r10
    r12 = v8406;

    // 0x1405c4804: mov rax, r12
    rax = v8419;

    // 0x1405c480b: mov r13, r12
    r13 = v8419;

    // 0x1405c483d: mov rax, r11
    rax = v8408;

    // 0x1405c4840: xor rax, r10
    rax = v8482;

    // 0x1405c4847: mov rdi, rax
    rdi = v8493;

    // 0x1405c484e: mov r13, rax
    r13 = v8493;

    // 0x1405c4893: mov r13, r11
    r13 = v8408;

    // 0x1405c4896: mov rbx, r11
    rbx = v8408;

    // 0x1405c4899: xor rbx, r10
    rbx = v8592;

    // 0x1405c48a0: mov rax, rbx
    rax = v8605;

    // 0x1405c48a7: mov rsi, rbx
    rsi = v8605;

    // 0x1405c48cc: mov rax, rsi
    rax = v8658;

    // 0x1405c48cf: sub rax, qword ptr [rbp - 0xa8]
    rax = t196;

    // 0x1405c48d6: sub rax, qword ptr [rbp - 0xb0]
    rax = v8678;

    // 0x1405c48dd: sub rax, r8
    rax = v8686;

    // 0x1405c48e0: sub rax, r9
    rax = v8694;

    // 0x1405c48ed: add rcx, rax
    rcx = t197;

    // 0x1405c48f0: mov r11, qword ptr [rbp - 0x58]
    r11 = v8352;

    // 0x1405c48f4: add r11, qword ptr [rbp - 0x1a0]
    r11 = t198;

    // 0x1405c48fb: add r11, r9
    r11 = v8722;

    // 0x1405c4909: add r11, rcx
    r11 = v8730;

    // 0x1405c4910: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3545;

    // 0x1405c4917: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7576;

    // 0x1405c491e: sub rcx, rdx
    rcx = v8772;

    // 0x1405c4921: mov rax, r14
    rax = v8350;

    // 0x1405c4924: or rax, r12
    rax = v8640;

    // 0x1405c4927: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7150;

    // 0x1405c492b: mov r8, rsi
    r8 = v8793;

    // 0x1405c492e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7016;

    // 0x1405c4935: or r8, rdi
    r8 = v8797;

    // 0x1405c4938: mov r11, qword ptr [rbp - 0x20]
    r11 = v7641;

    // 0x1405c493c: or r8, r11
    r8 = v8799;

    // 0x1405c493f: mov r9, qword ptr [rbp - 0x80]
    r9 = v7047;

    // 0x1405c4943: or r8, r9
    r8 = v8808;

    // 0x1405c4946: or r8, rax
    r8 = v8817;

    // 0x1405c4949: mov r15, qword ptr [rbp - 0x90]
    r15 = v8156;

    // 0x1405c4950: or r8, r15
    r8 = v8824;

    // 0x1405c4953: imul r8, rcx
    r8 = t199;

    // 0x1405c4957: add r8, rdx
    r8 = v8840;

    // 0x1405c496b: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3558;

    // 0x1405c4972: imul rcx, rbx
    rcx = t200;

    // 0x1405c4976: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3571;

    // 0x1405c497d: sub rbx, r10
    rbx = t201;

    // 0x1405c4980: imul rbx, rdi
    rbx = t202;

    // 0x1405c4984: add rbx, r10
    rbx = t203;

    // 0x1405c4987: sub r13, rbx
    r13 = t204;

    // 0x1405c498a: mov rdi, r13
    rdi = v8893;

    // 0x1405c4991: mov r12, rsi
    r12 = v8793;

    // 0x1405c4994: add rbx, rdi
    rbx = v8885;

    // 0x1405c4997: sub rdx, rbx
    rdx = t205;

    // 0x1405c499a: mov r8, rdx
    r8 = v8917;

    // 0x1405c49a1: sub rcx, rbx
    rcx = t206;

    // 0x1405c49a4: sub rcx, r8
    rcx = v8931;

    // 0x1405c49af: add r8, rdi
    r8 = v8903;

    // 0x1405c49b2: sub r13, r8
    r13 = v8893;

    // 0x1405c49b5: sub r13, rcx
    r13 = v8961;

    // 0x1405c49b8: sub rdx, r9
    rdx = v8917;

    // 0x1405c49bb: add rbx, r9
    rbx = v8909;

    // 0x1405c49c2: sub r13, rdx
    r13 = v8969;

    // 0x1405c49c5: add rbx, rdx
    rbx = v8985;

    // 0x1405c49cc: add rbx, r13
    rbx = v9005;

    // 0x1405c49d6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7578;

    // 0x1405c49e1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7444;

    // 0x1405c49eb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7353;

    // 0x1405c49f5: or rdx, rax
    rdx = v9056;

    // 0x1405c49f8: or rdx, r15
    rdx = v9063;

    // 0x1405c4a05: imul rax, rdx
    rax = v9077;

    // 0x1405c4a16: imul rcx, r10
    rcx = v8871;

    // 0x1405c4a2b: imul rax, rdx
    rax = v9108;

    // 0x1405c4a3c: mov rsi, rcx
    rsi = v9116;

    // 0x1405c4a3f: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5472;

    // 0x1405c4a46: mov eax, edi
    rax = t90;

    // 0x1405c4a48: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5487;

    // 0x1405c4a4f: and eax, ecx
    rax = t207;

    // 0x1405c4a51: add eax, eax
    rax = t208;

    // 0x1405c4a53: add ecx, edi
    rcx = t209;

    // 0x1405c4a55: mov edx, ecx
    rdx = t209;

    // 0x1405c4a57: sub ecx, eax
    rcx = t210;

    // 0x1405c4a59: imul rsi, qword ptr [rbp - 0x108]
    rsi = v2792;

    // 0x1405c4a68: mov eax, edi
    rax = t90;

    // 0x1405c4a6f: and eax, esi
    rax = t211;

    // 0x1405c4a71: and edx, esi
    rdx = t212;

    // 0x1405c4a73: and ecx, esi
    rcx = t213;

    // 0x1405c4a75: shr edi, 0x1c
    rdi = t214;

    // 0x1405c4a7a: mov esi, edi
    rsi = t214;

    // 0x1405c4a7c: adc esi, 0
    rsi = t215;

    // 0x1405c4a81: mov eax, esi
    rax = t215;

    // 0x1405c4a83: sbb eax, 0
    rax = t216;

    // 0x1405c4a86: mov rdx, rax
    rdx = v9250;

    // 0x1405c4a89: shl rdx, 0x1c
    rdx = t217;

    // 0x1405c4a8d: or rcx, rdx
    rcx = t218;

    // 0x1405c4a90: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x1405c4a9f: seta al
    rax = t219;

    // 0x1405c4aa2: mul dl
    rax = t220;

    // 0x1405c4aa6: adc al, 0
    rax = t221;

    // 0x1405c4aa8: movzx eax, al
    rax = t222;

    // 0x1405c4aab: shl rax, 0x38
    rax = t223;

    // 0x1405c4ab9: and rcx, rdx
    rcx = t224;

    // 0x1405c4abc: or rcx, rax
    rcx = t225;

    // 0x1405c4ac9: imul r9, rcx
    r9 = t226;

    // 0x1405c4ad7: mov r8, qword ptr [rbp - 0x38]
    r8 = v5181;

    // 0x1405c4adb: mov rsi, r8
    rsi = v9360;

    // 0x1405c4ade: xor rsi, rdx
    rsi = v9358;

    // 0x1405c4ae5: mov rax, rsi
    rax = v9371;

    // 0x1405c4aec: mov rdi, rsi
    rdi = v9371;

    // 0x1405c4aef: mov bl, byte ptr [rbp - 0x48]
    rbx = t227;

    // 0x1405c4af2: mov ecx, ebx
    rcx = t228;

    // 0x1405c4b03: mov r10, rdi
    r10 = v9414;

    // 0x1405c4b10: mov rcx, r8
    rcx = v9360;

    // 0x1405c4b13: xor rcx, rdx
    rcx = v9420;

    // 0x1405c4b1a: mov rax, rcx
    rax = v9431;

    // 0x1405c4b21: mov rsi, rcx
    rsi = v9431;

    // 0x1405c4b24: mov rdi, rcx
    rdi = v9431;

    // 0x1405c4b27: mov ecx, ebx
    rcx = t229;

    // 0x1405c4b38: mov rax, rsi
    rax = v9474;

    // 0x1405c4b49: mov r11, rax
    r11 = v9480;

    // 0x1405c4b5a: imul r8d, dword ptr [rbp - 0x110]
    r8 = t230;

    // 0x1405c4b62: mov eax, r8d
    rax = t230;

    // 0x1405c4b65: or al, dl
    rax = t231;

    // 0x1405c4b67: lea ecx, [r8 + rdx]
    rcx = t232;

    // 0x1405c4b6b: mov edi, ecx
    rdi = t232;

    // 0x1405c4b6d: sub cl, al
    rcx = t233;

    // 0x1405c4b6f: sub r9, qword ptr [rbp - 0x190]
    r9 = t234;

    // 0x1405c4b88: and dil, 0x1f
    rdi = t235;

    // 0x1405c4b91: mov r9, r8
    r9 = v9524;

    // 0x1405c4b94: shr r9d, 5
    r9 = t236;

    // 0x1405c4b98: mov r8d, r9d
    r8 = t236;

    // 0x1405c4b9b: or r8b, bl
    r8 = t237;

    // 0x1405c4ba1: adc r9b, bl
    r9 = t238;

    // 0x1405c4ba4: and cl, 0x1f
    rcx = t239;

    // 0x1405c4baa: sbb r9b, r8b
    r9 = t240;

    // 0x1405c4bad: shl r9b, 5
    r9 = t241;

    // 0x1405c4bb1: or r9b, cl
    r9 = t242;

    // 0x1405c4bd8: mov r12, rsi
    r12 = v9699;

    // 0x1405c4c04: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3731;

    // 0x1405c4c27: mov r14, r10
    r14 = v9681;

    // 0x1405c4cc5: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3729;

    // 0x1405c4cd9: mov rcx, rdx
    rcx = v10059;

    // 0x1405c4cec: mov r8, rcx
    r8 = v10117;

    // 0x1405c4d77: mov rax, qword ptr [rbp - 0x48]
    rax = v9506;

    // 0x1405c4d83: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x1405c4d9b: mov rax, qword ptr [rbp - 0x70]
    rax = v9880;

    // 0x1405c4eb6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9731;

    // 0x1405c4edd: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9880;

    // 0x1405c4fc2: mov r14, qword ptr [rbp - 0x48]
    r14 = v9506;

    // 0x1405c4fe4: mov r8, r9
    r8 = v11209;

    // 0x1405c500d: mov rcx, r14
    rcx = v11190;

    // 0x1405c50e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11266;

    // 0x1405c51a1: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v9707;

    // 0x1405c51af: mov r9, rdx
    r9 = v12029;

    // 0x1405c5213: mov rax, qword ptr [rbp - 0xa8]
    rax = v9815;

    // 0x1405c526a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9663;

    // 0x1405c5271: shr eax, cl
    rax = t243;

    // 0x1405c5273: mov edx, eax
    rdx = t243;

    // 0x1405c5275: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5487;

    // 0x1405c527c: and edx, esi
    rdx = t244;

    // 0x1405c527e: add edx, edx
    rdx = t245;

    // 0x1405c5280: lea ecx, [rax + rsi]
    rcx = t246;

    // 0x1405c5283: mov rdi, rsi
    rdi = v12331;

    // 0x1405c5286: mov esi, ecx
    rsi = t246;

    // 0x1405c5288: sub ecx, edx
    rcx = t247;

    // 0x1405c528a: and esi, r11d
    rsi = t248;

    // 0x1405c528d: and ecx, r11d
    rcx = t249;

    // 0x1405c5290: shr eax, 0x1c
    rax = t250;

    // 0x1405c5297: seta dl
    rdx = t251;

    // 0x1405c529a: add eax, edx
    rax = t252;

    // 0x1405c529e: mov esi, eax
    rsi = t252;

    // 0x1405c52a0: sbb esi, 0
    rsi = t253;

    // 0x1405c52ad: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v6419;

    // 0x1405c52b4: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v6457;

    // 0x1405c52bf: mov rdi, rsi
    rdi = v12427;

    // 0x1405c52c2: shl rdi, 0x1c
    rdi = t254;

    // 0x1405c52c6: or rcx, rdi
    rcx = t255;

    // 0x1405c52cb: sete bl
    rbx = t256;

    // 0x1405c52ce: and dl, bl
    rdx = t257;

    // 0x1405c52d2: seta al
    rax = t258;

    // 0x1405c52d5: mul byte ptr [rbp - 0x78]
    rax = t259;

    // 0x1405c52d8: add al, dl
    rax = t260;

    // 0x1405c52da: movzx eax, al
    rax = t261;

    // 0x1405c52dd: shl rax, 0x38
    rax = t262;

    // 0x1405c52eb: and rcx, r12
    rcx = t263;

    // 0x1405c52ee: or rcx, rax
    rcx = t264;

    // 0x1405c52fb: imul rsi, rcx
    rsi = t265;

    // 0x1405c5309: imul rax, rcx
    rax = t266;

    // 0x1405c530d: mov r9, qword ptr [rbp - 0x190]
    r9 = v3597;

    // 0x1405c5314: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9558;

    // 0x1405c531b: lea rdx, [r8 + r9]
    rdx = v12545;

    // 0x1405c531f: sub rsi, rdx
    rsi = t267;

    // 0x1405c5322: mov r15, qword ptr [rbp - 0x80]
    r15 = v7047;

    // 0x1405c5334: imul rcx, r9
    rcx = t268;

    // 0x1405c5338: add r8, rsi
    r8 = v12561;

    // 0x1405c533b: sub rcx, r8
    rcx = v12567;

    // 0x1405c533e: mov r10, r8
    r10 = v12571;

    // 0x1405c534a: add rdi, rdx
    rdi = v12549;

    // 0x1405c534d: sub rax, rdi
    rax = t269;

    // 0x1405c535a: imul rdi, r9
    rdi = t270;

    // 0x1405c5368: imul r8, r9
    r8 = t271;

    // 0x1405c536c: sub rdi, r10
    rdi = v12613;

    // 0x1405c536f: sub r8, r10
    r8 = v12619;

    // 0x1405c5372: add rsi, rdx
    rsi = v12549;

    // 0x1405c5375: sub rdi, rcx
    rdi = v12623;

    // 0x1405c5378: sub r8, rcx
    r8 = v12631;

    // 0x1405c537b: add rsi, rcx
    rsi = v12639;

    // 0x1405c537e: mov r14, qword ptr [rbp - 0x90]
    r14 = v8156;

    // 0x1405c5389: sub rdi, rax
    rdi = v12647;

    // 0x1405c538c: sub r8, rax
    r8 = v12655;

    // 0x1405c538f: add rsi, rax
    rsi = v12663;

    // 0x1405c5392: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8350;

    // 0x1405c539a: sub r8, rdi
    r8 = v12685;

    // 0x1405c539d: add rsi, rdi
    rsi = v12693;

    // 0x1405c53a0: mov r13, qword ptr [rbp - 0x98]
    r13 = v8640;

    // 0x1405c53ab: add rsi, r8
    rsi = v12715;

    // 0x1405c53d3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7150;

    // 0x1405c53db: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3610;

    // 0x1405c53e2: add rax, rcx
    rax = v12764;

    // 0x1405c53f3: mov r9, r8
    r9 = v12776;

    // 0x1405c53f6: sub r9, rcx
    r9 = v12780;

    // 0x1405c53f9: mov rdi, rcx
    rdi = v12764;

    // 0x1405c540a: add rdx, r9
    rdx = v12748;

    // 0x1405c540d: mov r10, r15
    r10 = v12559;

    // 0x1405c5414: sub r8, r10
    r8 = v12776;

    // 0x1405c5417: add r8, rcx
    r8 = v12794;

    // 0x1405c5421: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6892;

    // 0x1405c5428: mov ecx, dword ptr [rcx + r12]
    rcx = t123;

    // 0x1405c5436: imul rdi, rcx
    rdi = t272;

    // 0x1405c543a: add rdi, r9
    rdi = v12836;

    // 0x1405c543d: add rax, r10
    rax = v12808;

    // 0x1405c5440: sub rdi, r10
    rdi = v12840;

    // 0x1405c5443: sub rdx, r10
    rdx = v12798;

    // 0x1405c5446: mov r9, qword ptr [rbp - 0x20]
    r9 = v7641;

    // 0x1405c544e: add rax, r8
    rax = v12874;

    // 0x1405c5451: sub rdi, r8
    rdi = v12856;

    // 0x1405c5454: sub rdx, r8
    rdx = v12864;

    // 0x1405c5457: mov r8, r14
    r8 = v12671;

    // 0x1405c545e: add rax, r8
    rax = v12904;

    // 0x1405c5461: sub rdx, r8
    rdx = v12894;

    // 0x1405c5464: sub rdi, r8
    rdi = v12886;

    // 0x1405c546b: add rax, rdx
    rax = v12932;

    // 0x1405c546e: sub rdi, rdx
    rdi = v12924;

    // 0x1405c5475: add rdi, rax
    rdi = v12936;

    // 0x1405c5478: or r15, r9
    r15 = v12872;

    // 0x1405c547b: mov r10, qword ptr [rbp - 0x200]
    r10 = v3636;

    // 0x1405c54a2: add r15, r10
    r15 = v12971;

    // 0x1405c54b7: add r8, rdx
    r8 = v12979;

    // 0x1405c54ba: add r10, rdx
    r10 = v12979;

    // 0x1405c54bd: mov rdx, r14
    rdx = v12671;

    // 0x1405c54c4: add r15, rdx
    r15 = v13025;

    // 0x1405c54c7: sub r10, rdx
    r10 = v13015;

    // 0x1405c54ca: sub r8, rdx
    r8 = v13007;

    // 0x1405c54d1: add r15, r10
    r15 = v13053;

    // 0x1405c54d4: sub r8, r10
    r8 = v13045;

    // 0x1405c54db: add r8, r15
    r8 = v13057;

    // 0x1405c54de: mov r12, qword ptr [rbp - 0x170]
    r12 = v3729;

    // 0x1405c54f9: mov r11, qword ptr [rbp - 0x1f8]
    r11 = v3847;

    // 0x1405c5513: mov r9, qword ptr [rbp - 0x208]
    r9 = v3801;

    // 0x1405c5521: mov r14, r9
    r14 = v13143;

    // 0x1405c5534: mov r9, qword ptr [rbp - 0x100]
    r9 = v6907;

    // 0x1405c554d: mov r9, rcx
    r9 = v13208;

    // 0x1405c5554: or r11, r9
    r11 = v13218;

    // 0x1405c5576: mov rcx, r11
    rcx = v13225;

    // 0x1405c5586: or rcx, rax
    rcx = v13288;

    // 0x1405c5597: mov r13, qword ptr [rbp - 0xc0]
    r13 = v10063;

    // 0x1405c55ae: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10117;

    // 0x1405c55c2: sub r9, qword ptr [rbp - 0x118]
    r9 = v13315;

    // 0x1405c55f1: mov r14, r11
    r14 = v13437;

    // 0x1405c55f8: or r15, r14
    r15 = v13447;

    // 0x1405c5617: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8753;

    // 0x1405c561b: lea rcx, [rdx + rcx + 0x2350e]
    rcx = t273;

    // 0x1405c5627: mov r12, qword ptr [rbp - 0x198]
    r12 = v2673;

    // 0x1405c5632: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8844;

    // 0x1405c563e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9017;

    // 0x1405c564a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9093;

    // 0x1405c5659: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9169;

    // 0x1405c5680: seta sil
    rsi = t274;

    // 0x1405c56aa: or r15, rax
    r15 = v13667;

    // 0x1405c56c9: mov r11, qword ptr [rbp - 0x118]
    r11 = v3649;

    // 0x1405c56d4: sub rsi, rdi
    rsi = v13683;

    // 0x1405c56d7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7047;

    // 0x1405c56ed: add r9, rsi
    r9 = v13707;

    // 0x1405c56f0: sub rbx, r9
    rbx = v13713;

    // 0x1405c56fc: add r8, rdi
    r8 = v13695;

    // 0x1405c56ff: sub rax, r8
    rax = v13689;

    // 0x1405c571e: sub r8, r9
    r8 = v13757;

    // 0x1405c5721: sub r10, r9
    r10 = v13763;

    // 0x1405c5724: add rsi, rdi
    rsi = v13695;

    // 0x1405c5727: sub r8, rbx
    r8 = v13767;

    // 0x1405c572a: sub r10, rbx
    r10 = v13775;

    // 0x1405c572d: add rsi, rbx
    rsi = v13733;

    // 0x1405c5730: mov r13, qword ptr [rbp - 0x90]
    r13 = v8156;

    // 0x1405c573b: sub r8, rax
    r8 = v13791;

    // 0x1405c573e: sub r10, rax
    r10 = v13799;

    // 0x1405c5741: add rsi, rax
    rsi = v13817;

    // 0x1405c5749: sub r10, r8
    r10 = v13829;

    // 0x1405c574c: add rsi, r8
    rsi = v13845;

    // 0x1405c5757: add rsi, r10
    rsi = v13865;

    // 0x1405c5779: imul r10, qword ptr [rbp - 0x188]
    r10 = t275;

    // 0x1405c578e: mov r14, qword ptr [rbp - 0x210]
    r14 = v2993;

    // 0x1405c5795: lea r8, [r9 + r14]
    r8 = t276;

    // 0x1405c5799: imul r8, qword ptr [rbp - 0xa0]
    r8 = t277;

    // 0x1405c57a1: mov rdi, r9
    rdi = v13902;

    // 0x1405c57a4: sub rdi, r8
    rdi = t278;

    // 0x1405c57a7: add rdi, r10
    rdi = t279;

    // 0x1405c57aa: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9681;

    // 0x1405c57b8: mov r10, qword ptr [rbp - 0x1f0]
    r10 = v5835;

    // 0x1405c57bf: lea ebx, [r11 + r10]
    rbx = t280;

    // 0x1405c57c3: add ebx, 0x7dc632a9
    rbx = t281;

    // 0x1405c57dc: and ebx, r15d
    rbx = t282;

    // 0x1405c57eb: adc r10w, word ptr [rbp - 0x158]
    r10 = t283;

    // 0x1405c57fb: shl r10d, 0x15
    r10 = t284;

    // 0x1405c57ff: or r10d, ebx
    r10 = t285;

    // 0x1405c580c: imul rsi, r10
    rsi = t286;

    // 0x1405c581a: imul rbx, r10
    rbx = t287;

    // 0x1405c5828: imul r10, r14
    r10 = t288;

    // 0x1405c5836: imul r11, r14
    r11 = t289;

    // 0x1405c583a: mov r15, qword ptr [rbp - 0x110]
    r15 = v3008;

    // 0x1405c5841: add r15, r9
    r15 = t290;

    // 0x1405c5844: add r10, r9
    r10 = t291;

    // 0x1405c5847: add r11, r9
    r11 = t292;

    // 0x1405c584a: lea r14, [r8 + rdi]
    r14 = v13914;

    // 0x1405c584e: sub r9, r14
    r9 = t293;

    // 0x1405c5851: add rsi, r9
    rsi = t294;

    // 0x1405c5858: sub r9, rsi
    r9 = v14086;

    // 0x1405c585b: add r9, rbx
    r9 = t295;

    // 0x1405c585e: sub r15, r8
    r15 = t296;

    // 0x1405c5861: sub r10, r8
    r10 = t297;

    // 0x1405c5864: sub r11, r8
    r11 = t298;

    // 0x1405c5867: sub r15, rdi
    r15 = v14122;

    // 0x1405c586a: sub r10, rdi
    r10 = v14130;

    // 0x1405c586d: sub r11, rdi
    r11 = v14138;

    // 0x1405c5870: add rax, r14
    rax = t299;

    // 0x1405c5873: sub r15, rsi
    r15 = v14146;

    // 0x1405c5876: sub r10, rsi
    r10 = v14154;

    // 0x1405c5879: sub r11, rsi
    r11 = v14162;

    // 0x1405c587c: add rax, rsi
    rax = v14170;

    // 0x1405c587f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7641;

    // 0x1405c5887: sub r9, r15
    r9 = v14114;

    // 0x1405c588a: sub r10, r15
    r10 = v14186;

    // 0x1405c588d: sub r11, r15
    r11 = v14194;

    // 0x1405c5890: add rax, r15
    rax = v14202;

    // 0x1405c5897: sub r10, r9
    r10 = v14224;

    // 0x1405c589a: sub r11, r9
    r11 = v14232;

    // 0x1405c589d: add rax, r9
    rax = v14240;

    // 0x1405c58a0: mov r8, qword ptr [rbp - 0x50]
    r8 = v8350;

    // 0x1405c58a8: sub r11, r10
    r11 = v14260;

    // 0x1405c58ab: add rax, r10
    rax = v14268;

    // 0x1405c58b8: add rsi, rax
    rsi = t300;

    // 0x1405c58bb: mov r9, qword ptr [rbp - 0x98]
    r9 = v8640;

    // 0x1405c58c6: add rsi, r11
    rsi = v14300;

    // 0x1405c58e6: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v7670;

    // 0x1405c58ed: sub rdi, rax
    rdi = v14347;

    // 0x1405c5901: mov r15, rbx
    r15 = v14210;

    // 0x1405c5904: add rsi, rax
    rsi = v14343;

    // 0x1405c5907: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v8176;

    // 0x1405c590e: sub rdi, rsi
    rdi = v14381;

    // 0x1405c5922: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v8658;

    // 0x1405c5929: sub rdi, rsi
    rdi = v14405;

    // 0x1405c592c: add rsi, rax
    rsi = v14401;

    // 0x1405c592f: sub rdi, rax
    rdi = v14407;

    // 0x1405c593c: sub rax, rsi
    rax = v14431;

    // 0x1405c5943: mov r11, r8
    r11 = v14276;

    // 0x1405c5946: sub rdi, rax
    rdi = v14423;

    // 0x1405c5949: mov r8, rdi
    r8 = v14447;

    // 0x1405c5959: add rsi, qword ptr [rbp - 0x1a0]
    rsi = v3532;

    // 0x1405c5960: add rsi, rax
    rsi = v14467;

    // 0x1405c5974: mov rbx, r9
    rbx = v14308;

    // 0x1405c5977: add rax, rdi
    rax = v14485;

    // 0x1405c598c: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7016;

    // 0x1405c5993: imul rax, rdi
    rax = t301;

    // 0x1405c59a1: imul rsi, rdi
    rsi = t302;

    // 0x1405c59a5: add rdx, rsi
    rdx = t303;

    // 0x1405c59ad: sub rsi, rdx
    rsi = v14528;

    // 0x1405c59ba: lea r8, [rsi + rdi]
    r8 = t304;

    // 0x1405c59c2: or r13, r15
    r13 = v14371;

    // 0x1405c59c5: sub rsi, r8
    rsi = v14544;

    // 0x1405c59d2: lea r10, [rsi + r9]
    r10 = t305;

    // 0x1405c59da: sub rsi, r10
    rsi = v14567;

    // 0x1405c59dd: add rdi, rsi
    rdi = t306;

    // 0x1405c59e4: sub rsi, rdi
    rsi = v14583;

    // 0x1405c59e7: add rsi, r9
    rsi = t307;

    // 0x1405c59ee: add rax, qword ptr [rbp - 0x1a8]
    rax = t308;

    // 0x1405c59f5: add rax, rdx
    rax = v14623;

    // 0x1405c59f8: add rax, r8
    rax = v14631;

    // 0x1405c59fb: add rax, r10
    rax = v14639;

    // 0x1405c59fe: add rax, rdi
    rax = v14647;

    // 0x1405c5a01: add rax, rsi
    rax = v14655;

    // 0x1405c5a0e: add rdx, rax
    rdx = t309;

    // 0x1405c5a11: add rdx, qword ptr [rbp - 0x10]
    rdx = t310;

    // 0x1405c5a1c: pop rbp
    rbp = v2057;

    // 0x1403bcf44: mov rsp, r12
    rsp = v13520;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13533;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13546;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13559;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12729;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12956;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13077;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13869;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v14721;

    // 0x140043b5b: mov rdi, rdx
    rdi = v14771;

    // 0x140043b5e: mov rbx, rcx
    rbx = v14715;

    // 0x140043b6b: mov rdx, rcx
    rdx = v14715;

    // 0x140043b6e: imul rdx, rax
    rdx = t311;

    // 0x140043b72: mov r15, rdx
    r15 = v14990;

    // 0x140043b75: shr r15, 0x20
    r15 = t312;

    // 0x140043b79: mov rcx, rdx
    rcx = v14990;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t313;

    // 0x140043b80: shr r15, cl
    r15 = t314;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t315;

    // 0x140043b90: imul r15, rax
    r15 = t316;

    // 0x140043b94: xor r15, rbx
    r15 = t317;

    // 0x140043ba1: imul rax, r15
    rax = t318;

    // 0x140043baf: xor r8, rax
    r8 = t319;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v15061;

    // 0x14027c200: mov rax, rcx
    rax = v15063;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t320;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t321;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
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
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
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
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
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
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140424dff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415b2c47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415b2c58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405c372a: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405c373d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1405c3758: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdac907c8e8875a95;

    // 0x1405c375e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2824;

    // 0x1405c376e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdac907c8e8875a96;

    // 0x1405c3777: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x1405c3788: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2873;

    // 0x1405c3799: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2894;

    // 0x1405c37bd: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x2e;
    *(uint8_t*)0x7fff001fedf6 = 0x58;
    *(uint8_t*)0x7fff001fedf5 = 0xa5;
    *(uint8_t*)0x7fff001fedf4 = 0xf1;
    *(uint8_t*)0x7fff001fedf3 = 0xd4;
    *(uint8_t*)0x7fff001fedf2 = 0x3e;
    *(uint8_t*)0x7fff001fedf1 = 0x48;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1405c37cb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2952;

    // 0x1405c37eb: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t406;
    *(uint8_t*)0x7fff001fec26 = t407;
    *(uint8_t*)0x7fff001fec25 = t408;
    *(uint8_t*)0x7fff001fec24 = t409;
    *(uint8_t*)0x7fff001fec23 = t410;
    *(uint8_t*)0x7fff001fec22 = t411;
    *(uint8_t*)0x7fff001fec21 = t412;
    *(uint64_t*)0x7fff001fec20 = v2993;

    // 0x1405c3800: mov eax, edi
    *(bytes<0>*)<sym> = t413;

    // 0x1405c3802: shr eax, 0x15
    *(bytes<0>*)<sym> = t414;

    // 0x1405c380a: mov ecx, edi
    *(bytes<0>*)<sym> = t413;

    // 0x1405c380c: and ecx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1405c380e: lea esi, [rdi + 0x1f8001]
    *(bytes<0>*)<sym> = t416;

    // 0x1405c3814: and esi, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x1405c3816: cmp esi, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1405c381c: dec eax
    *(bytes<0>*)<sym> = t419;

    // 0x1405c381e: shr eax, 0xa
    *(bytes<0>*)<sym> = t420;

    // 0x1405c3821: and eax, 1
    *(bytes<0>*)<sym> = t421;

    // 0x1405c3824: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t422;
    *(uint8_t*)0x7fff001fed26 = t423;
    *(uint8_t*)0x7fff001fed25 = t424;
    *(uint8_t*)0x7fff001fed24 = t425;
    *(uint8_t*)0x7fff001fed23 = t426;
    *(uint8_t*)0x7fff001fed22 = t427;
    *(uint8_t*)0x7fff001fed21 = t428;
    *(uint64_t*)0x7fff001fed20 = v3008;

    // 0x1405c382b: mov ebx, edi
    *(bytes<0>*)<sym> = t413;

    // 0x1405c382d: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t429;

    // 0x1405c383c: mov r11d, edi
    *(bytes<0>*)<sym> = t413;

    // 0x1405c386e: mov ecx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x1405c389e: mov ecx, eax
    *(bytes<0>*)<sym> = t431;

    // 0x1405c38d5: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x1405c38e9: mov ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x1405c3929: mov ecx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x1405c396a: movzx eax, cl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x1405c396d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t436;
    *(uint8_t*)0x7fff001fedde = t437;
    *(uint8_t*)0x7fff001feddd = t438;
    *(uint8_t*)0x7fff001feddc = t439;
    *(uint8_t*)0x7fff001feddb = t440;
    *(uint8_t*)0x7fff001fedda = t441;
    *(uint8_t*)0x7fff001fedd9 = t442;
    *(uint64_t*)0x7fff001fedd8 = v3505;

    // 0x1405c3983: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xf4;
    *(uint8_t*)0x7fff001fec96 = 0xe7;
    *(uint8_t*)0x7fff001fec95 = 0x3;
    *(uint8_t*)0x7fff001fec94 = 0x4d;
    *(uint8_t*)0x7fff001fec93 = 0xf3;
    *(uint8_t*)0x7fff001fec92 = 0x3e;
    *(uint8_t*)0x7fff001fec91 = 0x9a;
    *(uint64_t*)0x7fff001fec90 = v3532;

    // 0x1405c398e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t443;
    *(uint8_t*)0x7fff001fed56 = t444;
    *(uint8_t*)0x7fff001fed55 = t445;
    *(uint8_t*)0x7fff001fed54 = t446;
    *(uint8_t*)0x7fff001fed53 = t447;
    *(uint8_t*)0x7fff001fed52 = t448;
    *(uint8_t*)0x7fff001fed51 = t449;
    *(uint64_t*)0x7fff001fed50 = v3545;

    // 0x1405c3999: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t450;
    *(uint8_t*)0x7fff001fed4e = t451;
    *(uint8_t*)0x7fff001fed4d = t452;
    *(uint8_t*)0x7fff001fed4c = t453;
    *(uint8_t*)0x7fff001fed4b = t454;
    *(uint8_t*)0x7fff001fed4a = t455;
    *(uint8_t*)0x7fff001fed49 = t456;
    *(uint64_t*)0x7fff001fed48 = v3558;

    // 0x1405c39a7: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t457;
    *(uint8_t*)0x7fff001fed46 = t458;
    *(uint8_t*)0x7fff001fed45 = t459;
    *(uint8_t*)0x7fff001fed44 = t460;
    *(uint8_t*)0x7fff001fed43 = t461;
    *(uint8_t*)0x7fff001fed42 = t462;
    *(uint8_t*)0x7fff001fed41 = t463;
    *(uint64_t*)0x7fff001fed40 = v3571;

    // 0x1405c39b5: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v3584;

    // 0x1405c39c3: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t464;
    *(uint8_t*)0x7fff001feca6 = t465;
    *(uint8_t*)0x7fff001feca5 = t466;
    *(uint8_t*)0x7fff001feca4 = t467;
    *(uint8_t*)0x7fff001feca3 = t468;
    *(uint8_t*)0x7fff001feca2 = t469;
    *(uint8_t*)0x7fff001feca1 = t470;
    *(uint64_t*)0x7fff001feca0 = v3597;

    // 0x1405c39d1: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3610;

    // 0x1405c39df: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t471;
    *(uint8_t*)0x7fff001fed9e = t472;
    *(uint8_t*)0x7fff001fed9d = t473;
    *(uint8_t*)0x7fff001fed9c = t474;
    *(uint8_t*)0x7fff001fed9b = t475;
    *(uint8_t*)0x7fff001fed9a = t476;
    *(uint8_t*)0x7fff001fed99 = t477;
    *(uint64_t*)0x7fff001fed98 = v3623;

    // 0x1405c39ed: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3636;

    // 0x1405c39fb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3649;

    // 0x1405c3a09: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v3662;

    // 0x1405c3a18: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3677;

    // 0x1405c3a21: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3690;

    // 0x1405c3a40: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3731;

    // 0x1405c3a4a: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe4;

    // 0x1405c3a52: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1405c3a60: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3801;

    // 0x1405c3a70: mov dword ptr [rbp - 0x15c], edx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint32_t*)0x7fff001fecd4 = 0x0;

    // 0x1405c3a7d: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3847;

    // 0x1405c3a91: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3729;

    // 0x1405c3ab9: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c3abf: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c3b80: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c3b86: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c3b8f: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x1a644d;

    // 0x1405c3be9: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfff04000;

    // 0x1405c3bf0: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffa644d;

    // 0x1405c3c60: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x13c44d;

    // 0x1405c3c66: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x812;

    // 0x1405c3c81: cmp eax, edi
    *(bytes<0>*)<sym> = 0xe0000;

    // 0x1405c3cbc: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x44000;

    // 0x1405c3cc3: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xfff3f144;

    // 0x1405c3d53: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xadc000;

    // 0x1405c3d59: cmp edi, esi
    *(bytes<0>*)<sym> = 0xdc00000;

    // 0x1405c3d62: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x93ccb;

    // 0x1405c3db0: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5160;

    // 0x1405c3dc5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5181;

    // 0x1405c3dfa: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t485;

    // 0x1405c3dfe: and r9d, r13d
    *(bytes<0>*)<sym> = t486;

    // 0x1405c3e10: mov r11d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1405c3e16: shr r11d, 0x1c
    *(bytes<0>*)<sym> = t487;

    // 0x1405c3e1c: cmp esi, r9d
    *(bytes<0>*)<sym> = t488;

    // 0x1405c3e22: add r11d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x1405c3e31: and esi, r13d
    *(bytes<0>*)<sym> = t490;

    // 0x1405c3e3b: cmp ebx, esi
    *(bytes<0>*)<sym> = t491;

    // 0x1405c3e47: test r11d, r11d
    *(bytes<0>*)<sym> = v5315;

    // 0x1405c3e54: movzx eax, al
    *(bytes<0>*)<sym> = t492;
    *(bytes<0>*)<sym> = t493;

    // 0x1405c3e8b: lea ecx, [r10*8]
    *(bytes<0>*)<sym> = t494;

    // 0x1405c3e93: shr esi, cl
    *(bytes<0>*)<sym> = t495;

    // 0x1405c3ea2: lea ecx, [rsi + r9]
    *(bytes<0>*)<sym> = t496;

    // 0x1405c3ea9: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t497;
    *(uint8_t*)0x7fff001fed66 = t498;
    *(uint8_t*)0x7fff001fed65 = t499;
    *(uint8_t*)0x7fff001fed64 = t500;
    *(uint8_t*)0x7fff001fed63 = t501;
    *(uint8_t*)0x7fff001fed62 = t502;
    *(uint8_t*)0x7fff001fed61 = t503;
    *(uint64_t*)0x7fff001fed60 = v5472;

    // 0x1405c3eb2: lea esi, [rdx + rdx]
    *(bytes<0>*)<sym> = t504;

    // 0x1405c3ed4: cmp bl, sil
    *(bytes<0>*)<sym> = t505;

    // 0x1405c3edd: cmp bl, cl
    *(bytes<0>*)<sym> = t506;

    // 0x1405c3ee9: mov byte ptr [rax + r12], r8b
    *(uint8_t*)0x7fff001feda8 = t507;
    *(uint8_t*)0x7fff001feda8 = t507;

    // 0x1405c3eed: mov eax, dword ptr [r11 + r12]
    *(bytes<0>*)<sym> = t508;

    // 0x1405c3ef3: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5487;

    // 0x1405c3efa: and ecx, r9d
    *(bytes<0>*)<sym> = t509;

    // 0x1405c3efd: add ecx, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x1405c3eff: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t511;

    // 0x1405c3f05: sub edx, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1405c3f0c: and esi, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x1405c3f0e: shr eax, 0x15
    *(bytes<0>*)<sym> = t514;

    // 0x1405c3f11: cmp esi, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x1405c3f18: and edx, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1405c3f1f: cmp esi, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1405c3f25: shl eax, 0x15
    *(bytes<0>*)<sym> = t518;

    // 0x1405c3f28: or eax, edx
    *(bytes<0>*)<sym> = t519;

    // 0x1405c3f2a: mov dword ptr [r11 + r12], eax
    *(uint8_t*)0x7fff001fedab = t520;
    *(uint8_t*)0x7fff001fedaa = t521;
    *(uint8_t*)0x7fff001feda9 = t522;
    *(uint8_t*)0x7fff001feda8 = t523;
    *(uint32_t*)0x7fff001feda8 = v5742;

    // 0x1405c3f72: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5820;

    // 0x1405c3f7a: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t524;
    *(uint8_t*)0x7fff001fec46 = t525;
    *(uint8_t*)0x7fff001fec45 = t526;
    *(uint8_t*)0x7fff001fec44 = t527;
    *(uint8_t*)0x7fff001fec43 = t520;
    *(uint8_t*)0x7fff001fec42 = t521;
    *(uint8_t*)0x7fff001fec41 = t522;
    *(uint64_t*)0x7fff001fec40 = v5835;

    // 0x1405c3f83: shr ecx, 0x15
    *(bytes<0>*)<sym> = t528;

    // 0x1405c3f86: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = t529;
    *(uint8_t*)0x7fff001fecda = t530;
    *(uint8_t*)0x7fff001fecd9 = t531;
    *(uint8_t*)0x7fff001fecd8 = t532;
    *(uint32_t*)0x7fff001fecd8 = v5850;

    // 0x1405c3f8c: inc eax
    *(bytes<0>*)<sym> = t533;

    // 0x1405c3f8e: and eax, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x1405c3f90: cmp eax, 1
    *(bytes<0>*)<sym> = t535;

    // 0x1405c3f97: shl ecx, 0x15
    *(bytes<0>*)<sym> = t536;

    // 0x1405c3f9a: or ecx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x1405c3f9c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t538;
    *(uint8_t*)0x7fff001fecae = t539;
    *(uint8_t*)0x7fff001fecad = t540;
    *(uint8_t*)0x7fff001fecac = t541;
    *(uint8_t*)0x7fff001fecab = t542;
    *(uint8_t*)0x7fff001fecaa = t543;
    *(uint8_t*)0x7fff001feca9 = t544;
    *(uint64_t*)0x7fff001feca8 = v5906;

    // 0x1405c4047: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1405c40ef: movzx eax, al
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x1405c4121: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6347;

    // 0x1405c415d: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x9d;
    *(uint8_t*)0x7fff001fec5e = 0x36;
    *(uint8_t*)0x7fff001fec5d = 0x8;
    *(uint8_t*)0x7fff001fec5c = 0xdb;
    *(uint8_t*)0x7fff001fec5b = 0xcc;
    *(uint8_t*)0x7fff001fec5a = 0x86;
    *(uint8_t*)0x7fff001fec59 = 0x22;
    *(uint64_t*)0x7fff001fec58 = v6419;

    // 0x1405c4185: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x40;
    *(uint8_t*)0x7fff001fec62 = 0x4;
    *(uint8_t*)0x7fff001fec61 = 0x3b;
    *(uint64_t*)0x7fff001fec60 = v6457;

    // 0x1405c4224: mov ecx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x1405c4253: mov ecx, esi
    *(bytes<0>*)<sym> = t548;

    // 0x1405c4292: mov ecx, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1405c42d1: mov ecx, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x1405c42f6: mov qword ptr [rbp - 0x1c8], r15
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v6892;

    // 0x1405c4304: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6907;

    // 0x1405c4334: mov ecx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1405c434d: cmp r14, rax
    *(bytes<0>*)<sym> = t552;

    // 0x1405c4358: and eax, edi
    *(bytes<0>*)<sym> = t553;

    // 0x1405c435d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t554;
    *(uint8_t*)0x7fff001fed96 = t555;
    *(uint8_t*)0x7fff001fed95 = t556;
    *(uint8_t*)0x7fff001fed94 = t557;
    *(uint8_t*)0x7fff001fed93 = t558;
    *(uint8_t*)0x7fff001fed92 = t559;
    *(uint8_t*)0x7fff001fed91 = t560;
    *(uint64_t*)0x7fff001fed90 = v7016;

    // 0x1405c4373: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7047;

    // 0x1405c43b0: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x6c;
    *(uint8_t*)0x7fff001fecbe = 0x3d;
    *(uint8_t*)0x7fff001fecbd = 0x2b;
    *(uint8_t*)0x7fff001fecbc = 0x44;
    *(uint8_t*)0x7fff001fecbb = 0xc4;
    *(uint8_t*)0x7fff001fecba = 0xc;
    *(uint8_t*)0x7fff001fecb9 = 0xea;
    *(uint64_t*)0x7fff001fecb8 = v7124;

    // 0x1405c43c2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7150;

    // 0x1405c4477: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7353;

    // 0x1405c44c2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v7444;

    // 0x1405c4515: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d740bc3271d4c36;

    // 0x1405c452a: mov dword ptr [rsi + rdx], eax
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint8_t*)0x7fff001feda8 = t561;
    *(uint32_t*)0x7fff001feda8 = v5905;

    // 0x1405c4543: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v7578;

    // 0x1405c457e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7641;

    // 0x1405c458c: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec4f = 0xe3;
    *(uint8_t*)0x7fff001fec4e = 0xfa;
    *(uint8_t*)0x7fff001fec4d = 0x83;
    *(uint8_t*)0x7fff001fec4c = 0x3;
    *(uint8_t*)0x7fff001fec4b = 0xe9;
    *(uint8_t*)0x7fff001fec4a = 0xf8;
    *(uint8_t*)0x7fff001fec49 = 0x14;
    *(uint64_t*)0x7fff001fec48 = v7670;

    // 0x1405c459f: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t562;
    *(uint8_t*)0x7fff001fed8e = t563;
    *(uint8_t*)0x7fff001fed8d = t564;
    *(uint8_t*)0x7fff001fed8c = t565;
    *(uint8_t*)0x7fff001fed8b = t566;
    *(uint8_t*)0x7fff001fed8a = t567;
    *(uint8_t*)0x7fff001fed89 = t568;
    *(uint64_t*)0x7fff001fed88 = v7690;

    // 0x1405c461a: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v7841;

    // 0x1405c4631: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x71269f2a0b2f7318;

    // 0x1405c4677: cmp r15, rax
    *(bytes<0>*)<sym> = 0xeaaf6633a7ded9ea;

    // 0x1405c468b: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7576;

    // 0x1405c46c4: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbc32a9f442077a9a;

    // 0x1405c471f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8156;

    // 0x1405c472d: mov qword ptr [rbp - 0x1e0], r13
    *(uint8_t*)0x7fff001fec57 = 0xda;
    *(uint8_t*)0x7fff001fec56 = 0x83;
    *(uint8_t*)0x7fff001fec55 = 0x9c;
    *(uint8_t*)0x7fff001fec54 = 0x18;
    *(uint8_t*)0x7fff001fec53 = 0xb7;
    *(uint8_t*)0x7fff001fec52 = 0xe3;
    *(uint8_t*)0x7fff001fec51 = 0xea;
    *(uint64_t*)0x7fff001fec50 = v8176;

    // 0x1405c47c4: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t569;
    *(uint8_t*)0x7fff001fedde = t570;
    *(uint8_t*)0x7fff001feddd = t571;
    *(uint8_t*)0x7fff001feddc = t572;
    *(uint8_t*)0x7fff001feddb = t573;
    *(uint8_t*)0x7fff001fedda = t574;
    *(uint8_t*)0x7fff001fedd9 = t575;
    *(uint64_t*)0x7fff001fedd8 = v8352;

    // 0x1405c47e6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6b1df272a1028f49;

    // 0x1405c482c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6ac66c514efdaef5;

    // 0x1405c4874: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9ee8e927051b48bd;

    // 0x1405c487b: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8350;

    // 0x1405c48c5: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x5f;
    *(uint8_t*)0x7fff001fec76 = 0x91;
    *(uint8_t*)0x7fff001fec75 = 0x8a;
    *(uint8_t*)0x7fff001fec74 = 0x1e;
    *(uint8_t*)0x7fff001fec73 = 0xe4;
    *(uint8_t*)0x7fff001fec72 = 0xe3;
    *(uint8_t*)0x7fff001fec71 = 0xfb;
    *(uint64_t*)0x7fff001fec70 = v8658;

    // 0x1405c48fe: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8640;

    // 0x1405c490c: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v8753;

    // 0x1405c495a: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t583;
    *(uint8_t*)0x7fff001fed56 = t584;
    *(uint8_t*)0x7fff001fed55 = t585;
    *(uint8_t*)0x7fff001fed54 = t586;
    *(uint8_t*)0x7fff001fed53 = t587;
    *(uint8_t*)0x7fff001fed52 = t588;
    *(uint8_t*)0x7fff001fed51 = t589;
    *(uint64_t*)0x7fff001fed50 = v8844;

    // 0x1405c49cf: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t590;
    *(uint8_t*)0x7fff001fed4e = t591;
    *(uint8_t*)0x7fff001fed4d = t592;
    *(uint8_t*)0x7fff001fed4c = t593;
    *(uint8_t*)0x7fff001fed4b = t594;
    *(uint8_t*)0x7fff001fed4a = t595;
    *(uint8_t*)0x7fff001fed49 = t596;
    *(uint64_t*)0x7fff001fed48 = v9017;

    // 0x1405c4a1a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t597;
    *(uint8_t*)0x7fff001fed46 = t598;
    *(uint8_t*)0x7fff001fed45 = t599;
    *(uint8_t*)0x7fff001fed44 = t600;
    *(uint8_t*)0x7fff001fed43 = t601;
    *(uint8_t*)0x7fff001fed42 = t602;
    *(uint8_t*)0x7fff001fed41 = t603;
    *(uint64_t*)0x7fff001fed40 = v9093;

    // 0x1405c4a4f: and eax, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x1405c4a51: add eax, eax
    *(bytes<0>*)<sym> = t605;

    // 0x1405c4a53: add ecx, edi
    *(bytes<0>*)<sym> = t606;

    // 0x1405c4a57: sub ecx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x1405c4a61: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v9169;

    // 0x1405c4a6f: and eax, esi
    *(bytes<0>*)<sym> = t608;

    // 0x1405c4a71: and edx, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1405c4a73: and ecx, esi
    *(bytes<0>*)<sym> = t610;

    // 0x1405c4a75: shr edi, 0x1c
    *(bytes<0>*)<sym> = t611;

    // 0x1405c4a78: cmp edx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x1405c4a7c: adc esi, 0
    *(bytes<0>*)<sym> = t613;

    // 0x1405c4a7f: cmp edx, ecx
    *(bytes<0>*)<sym> = t614;

    // 0x1405c4a83: sbb eax, 0
    *(bytes<0>*)<sym> = t615;

    // 0x1405c4a9d: cmp eax, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1405c4aa4: cmp esi, edi
    *(bytes<0>*)<sym> = t617;

    // 0x1405c4aa8: movzx eax, al
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x1405c4af2: mov ecx, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x1405c4b27: mov ecx, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x1405c4b5a: imul r8d, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t621;

    // 0x1405c4b67: lea ecx, [r8 + rdx]
    *(bytes<0>*)<sym> = t622;

    // 0x1405c4b7a: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9558;

    // 0x1405c4b94: shr r9d, 5
    *(bytes<0>*)<sym> = t623;

    // 0x1405c4b9e: cmp dil, r15b
    *(bytes<0>*)<sym> = t624;

    // 0x1405c4ba7: cmp dil, cl
    *(bytes<0>*)<sym> = t625;

    // 0x1405c4bb4: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t626;
    *(uint8_t*)0x7fff001fed86 = t627;
    *(uint8_t*)0x7fff001fed85 = t628;
    *(uint8_t*)0x7fff001fed84 = t629;
    *(uint8_t*)0x7fff001fed83 = t630;
    *(uint8_t*)0x7fff001fed82 = t631;
    *(uint8_t*)0x7fff001fed81 = t632;
    *(uint64_t*)0x7fff001fed80 = v9663;

    // 0x1405c4be5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0xdc;
    *(uint8_t*)0x7fff001fedee = 0x53;
    *(uint8_t*)0x7fff001feded = 0x67;
    *(uint8_t*)0x7fff001fedec = 0x89;
    *(uint64_t*)0x7fff001fede8 = v9506;

    // 0x1405c4c2a: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x5f;
    *(uint8_t*)0x7fff001fed62 = 0x18;
    *(uint8_t*)0x7fff001fed61 = 0x97;
    *(uint64_t*)0x7fff001fed60 = v9681;

    // 0x1405c4c3b: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x24;
    *(uint8_t*)0x7fff001fed8a = 0x45;
    *(uint8_t*)0x7fff001fed89 = 0x5d;
    *(uint64_t*)0x7fff001fed88 = v9815;

    // 0x1405c4c42: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x78;
    *(uint8_t*)0x7fff001fec7e = 0xee;
    *(uint8_t*)0x7fff001fec7d = 0x2c;
    *(uint8_t*)0x7fff001fec7c = 0xfe;
    *(uint8_t*)0x7fff001fec7b = 0x25;
    *(uint8_t*)0x7fff001fec7a = 0x3f;
    *(uint8_t*)0x7fff001fec79 = 0xce;
    *(uint64_t*)0x7fff001fec78 = v9707;

    // 0x1405c4c55: mov dword ptr [rbp - 0x154], r10d
    *(uint8_t*)0x7fff001fecdf = 0x5;
    *(uint8_t*)0x7fff001fecde = 0x3f;
    *(uint8_t*)0x7fff001fecdd = 0xc0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x53fc000;

    // 0x1405c4c68: mov dword ptr [rbp - 0x150], r13d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0xe;
    *(uint8_t*)0x7fff001fece0 = 0x7a;
    *(uint32_t*)0x7fff001fece0 = 0xe7a;

    // 0x1405c4c76: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v9880;

    // 0x1405c4c7a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9731;

    // 0x1405c4c98: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c4c9f: cmp dil, r11b
    *(bytes<0>*)<sym> = 0xf;

    // 0x1405c4cad: cmp dl, r15b
    *(bytes<0>*)<sym> = 0xf;

    // 0x1405c4cb9: cmp dl, sil
    *(bytes<0>*)<sym> = 0xf;

    // 0x1405c4cd0: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10063;

    // 0x1405c4ce2: mov dword ptr [rbp - 0xf8], edx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1405c4cef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10117;

    // 0x1405c4d11: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c4d17: cmp ecx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c4d44: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1405c4d5f: mov dword ptr [rbp - 0x14c], r12d
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x37;
    *(uint8_t*)0x7fff001fece4 = 0xfd;
    *(uint32_t*)0x7fff001fece4 = 0x37fd;

    // 0x1405c4de4: mov dword ptr [rbp - 0x140], r9d
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x78;
    *(uint8_t*)0x7fff001fecf0 = 0xe6;
    *(uint32_t*)0x7fff001fecf0 = 0x78e6;

    // 0x1405c4df5: mov dword ptr [rbp - 0x13c], r15d
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1405c4e0c: mov dword ptr [rbp - 0x128], r14d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint8_t*)0x7fff001fed08 = 0xc0;
    *(uint32_t*)0x7fff001fed08 = 0x2c0;

    // 0x1405c4e43: mov dword ptr [rbp - 0x120], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1405c4e56: mov dword ptr [rbp - 0x124], ebx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1405c4e5c: mov dword ptr [rbp - 0x144], r9d
    *(uint8_t*)0x7fff001fecef = 0x40;
    *(uint8_t*)0x7fff001fecee = 0xc9;
    *(uint8_t*)0x7fff001feced = 0xaf;
    *(uint8_t*)0x7fff001fecec = 0xd8;
    *(uint32_t*)0x7fff001fecec = 0x40c9afd8;

    // 0x1405c4e68: mov dword ptr [rbp - 0x11c], ebx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x9;
    *(uint8_t*)0x7fff001fed15 = 0xaf;
    *(uint8_t*)0x7fff001fed14 = 0xd8;
    *(uint32_t*)0x7fff001fed14 = 0x9afd8;

    // 0x1405c4e76: mov dword ptr [rbp - 0x12c], r10d
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x8;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x80000;

    // 0x1405c4e7f: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x8;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x80000;

    // 0x1405c4e86: mov dword ptr [rbp - 0x138], r11d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint8_t*)0x7fff001fecf8 = 0x40;
    *(uint32_t*)0x7fff001fecf8 = 0x6a640;

    // 0x1405c4e9d: mov dword ptr [rbp - 0x130], r8d
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1405c4eaa: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xfff80000;

    // 0x1405c4eb0: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1405c4ec2: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10809;

    // 0x1405c4f16: cmp dword ptr [rbp - 0x24], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c4f27: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c4f2f: cmp r10d, dword ptr [rbp - 0x124]
    *(bytes<0>*)<sym> = 0x9afd8;

    // 0x1405c4f8d: cmp esi, dword ptr [rbp - 0x12c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c4fd4: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x100000;

    // 0x1405c4fda: mov dword ptr [rbp - 0x38], r8d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1;
    *(uint8_t*)0x7fff001fedf9 = 0xaf;
    *(uint32_t*)0x7fff001fedf8 = 0x1afd8;

    // 0x1405c4fe2: cmp edx, esi
    *(bytes<0>*)<sym> = 0x9afd8;

    // 0x1405c4fee: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x6d;
    *(uint8_t*)0x7fff001fedc2 = 0x37;
    *(uint8_t*)0x7fff001fedc1 = 0x82;
    *(uint64_t*)0x7fff001fedc0 = v11266;

    // 0x1405c502d: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x49f40cac;

    // 0x1405c5067: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x1;
    *(uint8_t*)0x7fff001fedd0 = 0x3;
    *(uint32_t*)0x7fff001fedd0 = 0x103;

    // 0x1405c508d: mov dword ptr [rbp - 0x64], edx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x2;
    *(uint8_t*)0x7fff001fedcd = 0x25;
    *(uint8_t*)0x7fff001fedcc = 0xcc;
    *(uint32_t*)0x7fff001fedcc = 0x225cc;

    // 0x1405c5093: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x4;
    *(uint8_t*)0x7fff001fede9 = 0x51;
    *(uint32_t*)0x7fff001fede8 = 0x451cc;

    // 0x1405c5099: mov dword ptr [rbp - 0x14], r13d
    *(uint32_t*)0x7fff001fee1c = 0x5181afd9;

    // 0x1405c50ba: mov dword ptr [rbp - 4], r14d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x6c;
    *(uint8_t*)0x7fff001fee2c = 0x41;
    *(uint32_t*)0x7fff001fee2c = 0x6c41;

    // 0x1405c50d4: cmp eax, esi
    *(bytes<0>*)<sym> = 0x7000;

    // 0x1405c50d9: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1405c50fe: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c5106: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405c514d: cmp eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = 0x22c00;

    // 0x1405c517a: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x390;

    // 0x1405c5182: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x1451cc;

    // 0x1405c524c: cmp edx, edi
    *(bytes<0>*)<sym> = 0x1454000;

    // 0x1405c5252: cmp r8d, edi
    *(bytes<0>*)<sym> = 0xb1d8000;

    // 0x1405c525c: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xfff90358;

    // 0x1405c5271: shr eax, cl
    *(bytes<0>*)<sym> = t633;

    // 0x1405c527c: and edx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x1405c527e: add edx, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1405c5280: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t636;

    // 0x1405c5288: sub ecx, edx
    *(bytes<0>*)<sym> = t637;

    // 0x1405c528a: and esi, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x1405c528d: and ecx, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x1405c5290: shr eax, 0x1c
    *(bytes<0>*)<sym> = t640;

    // 0x1405c5295: cmp edi, esi
    *(bytes<0>*)<sym> = t641;

    // 0x1405c529a: add eax, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1405c529c: cmp esi, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1405c52a0: sbb esi, 0
    *(bytes<0>*)<sym> = t644;

    // 0x1405c52bb: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v12439;

    // 0x1405c52c9: test eax, eax
    *(bytes<0>*)<sym> = v12407;

    // 0x1405c52d0: cmp esi, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1405c52da: movzx eax, al
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1405c5526: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c552c: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c5542: mov dword ptr [r9 + r15], ecx
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint8_t*)0x7fff001feda8 = t561;
    *(uint32_t*)0x7fff001feda8 = v5905;

    // 0x1405c5557: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c556b: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c55d3: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c55db: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c55fb: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c560a: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c5623: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v13507;

    // 0x1405c562e: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t648;
    *(uint8_t*)0x7fff001fee46 = t649;
    *(uint8_t*)0x7fff001fee45 = t650;
    *(uint8_t*)0x7fff001fee44 = t651;
    *(uint8_t*)0x7fff001fee43 = t652;
    *(uint8_t*)0x7fff001fee42 = t653;
    *(uint8_t*)0x7fff001fee41 = t654;
    *(uint64_t*)0x7fff001fee40 = v13507;

    // 0x1405c5639: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t655;
    *(uint8_t*)0x7fff001fee4e = t656;
    *(uint8_t*)0x7fff001fee4d = t657;
    *(uint8_t*)0x7fff001fee4c = t658;
    *(uint8_t*)0x7fff001fee4b = t659;
    *(uint8_t*)0x7fff001fee4a = t660;
    *(uint8_t*)0x7fff001fee49 = t661;
    *(uint64_t*)0x7fff001fee48 = v13533;

    // 0x1405c5645: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t662;
    *(uint8_t*)0x7fff001fee76 = t663;
    *(uint8_t*)0x7fff001fee75 = t664;
    *(uint8_t*)0x7fff001fee74 = t665;
    *(uint8_t*)0x7fff001fee73 = t666;
    *(uint8_t*)0x7fff001fee72 = t667;
    *(uint8_t*)0x7fff001fee71 = t668;
    *(uint64_t*)0x7fff001fee70 = v13546;

    // 0x1405c5651: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t669;
    *(uint8_t*)0x7fff001feece = t670;
    *(uint8_t*)0x7fff001feecd = t671;
    *(uint8_t*)0x7fff001feecc = t672;
    *(uint8_t*)0x7fff001feecb = t673;
    *(uint8_t*)0x7fff001feeca = t674;
    *(uint8_t*)0x7fff001feec9 = t675;
    *(uint64_t*)0x7fff001feec8 = v13559;

    // 0x1405c5660: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13572;

    // 0x1405c5668: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t676;
    *(uint8_t*)0x7fff001fef2e = t677;
    *(uint8_t*)0x7fff001fef2d = t678;
    *(uint8_t*)0x7fff001fef2c = t679;
    *(uint8_t*)0x7fff001fef2b = t680;
    *(uint8_t*)0x7fff001fef2a = t681;
    *(uint8_t*)0x7fff001fef29 = t682;
    *(uint64_t*)0x7fff001fef28 = v12729;

    // 0x1405c5670: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12956;

    // 0x1405c5678: mov qword ptr [r12 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13077;

    // 0x1405c57bf: lea ebx, [r11 + r10]
    *(bytes<0>*)<sym> = t683;

    // 0x1405c57c3: add ebx, 0x7dc632a9
    *(bytes<0>*)<sym> = t684;

    // 0x1405c57dc: and ebx, r15d
    *(bytes<0>*)<sym> = t685;

    // 0x1405c57e8: cmp ebx, r11d
    *(bytes<0>*)<sym> = t686;

    // 0x1405c57f3: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13869;

    // 0x1405c57fb: shl r10d, 0x15
    *(bytes<0>*)<sym> = t687;

    // 0x1405c57ff: or r10d, ebx
    *(bytes<0>*)<sym> = t688;

    // 0x1405c58c9: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v14314;

    // 0x1405c597a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14499;

    // 0x1403bcf47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcf;
    *(uint64_t*)0x7fff001fee38 = 0x1403bcf4c;

    // 0x1403bcf54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcf;
    *(uint64_t*)0x7fff001feff8 = 0x1403bcf58;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t696;
    *(uint8_t*)0x7fff001feff6 = t697;
    *(uint8_t*)0x7fff001feff5 = t698;
    *(uint8_t*)0x7fff001feff4 = t699;
    *(uint8_t*)0x7fff001feff3 = t700;
    *(uint8_t*)0x7fff001feff2 = t701;
    *(uint8_t*)0x7fff001feff1 = t702;
    *(uint64_t*)0x7fff001feff0 = v14751;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t703;
    *(uint8_t*)0x7fff001fefee = t704;
    *(uint8_t*)0x7fff001fefed = t705;
    *(uint8_t*)0x7fff001fefec = t706;
    *(uint8_t*)0x7fff001fefeb = t707;
    *(uint8_t*)0x7fff001fefea = t708;
    *(uint8_t*)0x7fff001fefe9 = t709;
    *(uint64_t*)0x7fff001fefe8 = v14727;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v14749;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14725;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t717;
    *(uint8_t*)0x7fff001fefd6 = t718;
    *(uint8_t*)0x7fff001fefd5 = t719;
    *(uint8_t*)0x7fff001fefd4 = t720;
    *(uint8_t*)0x7fff001fefd3 = t721;
    *(uint8_t*)0x7fff001fefd2 = t722;
    *(uint8_t*)0x7fff001fefd1 = t723;
    *(uint64_t*)0x7fff001fefd0 = v14735;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t724;
    *(uint8_t*)0x7fff001fefce = t725;
    *(uint8_t*)0x7fff001fefcd = t726;
    *(uint8_t*)0x7fff001fefcc = t727;
    *(uint8_t*)0x7fff001fefcb = t728;
    *(uint8_t*)0x7fff001fefca = t729;
    *(uint8_t*)0x7fff001fefc9 = t730;
    *(uint64_t*)0x7fff001fefc8 = v14767;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t731;
    *(uint8_t*)0x7fff001fefc6 = t732;
    *(uint8_t*)0x7fff001fefc5 = t733;
    *(uint8_t*)0x7fff001fefc4 = t734;
    *(uint8_t*)0x7fff001fefc3 = t735;
    *(uint8_t*)0x7fff001fefc2 = t736;
    *(uint8_t*)0x7fff001fefc1 = t737;
    *(uint64_t*)0x7fff001fefc0 = v14765;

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
    *(bytes<0>*)<sym> = t738;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t739;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t740;
    *(uint8_t*)0x7fff001fee86 = t741;
    *(uint8_t*)0x7fff001fee85 = t742;
    *(uint8_t*)0x7fff001fee84 = t743;
    *(uint8_t*)0x7fff001fee83 = t744;
    *(uint8_t*)0x7fff001fee82 = t745;
    *(uint8_t*)0x7fff001fee81 = t746;
    *(uint64_t*)0x7fff001fee80 = v14982;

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
    *(uint64_t*)0x7fff001fee70 = v15088;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t747;
    *(uint8_t*)0x7fff001fee6e = t748;
    *(uint8_t*)0x7fff001fee6d = t749;
    *(uint8_t*)0x7fff001fee6c = t750;
    *(uint8_t*)0x7fff001fee6b = t751;
    *(uint8_t*)0x7fff001fee6a = t752;
    *(uint8_t*)0x7fff001fee69 = t753;
    *(uint64_t*)0x7fff001fee68 = v15047;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v15090;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v15063;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v15084;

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
    *(uint8_t*)0x7fff001fee17 = t754;
    *(uint8_t*)0x7fff001fee16 = t755;
    *(uint8_t*)0x7fff001fee15 = t756;
    *(uint8_t*)0x7fff001fee14 = t757;
    *(uint8_t*)0x7fff001fee13 = t758;
    *(uint8_t*)0x7fff001fee12 = t759;
    *(uint8_t*)0x7fff001fee11 = t760;
    *(uint64_t*)0x7fff001fee10 = v14984;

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
