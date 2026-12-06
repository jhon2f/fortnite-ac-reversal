# Devirtualized pseudocode — chain driver_1403adf2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403adf2f` |
| seed | `0xf4b5233ae7c4bed4` |
| insns_emulated | `4000` |
| expected_insns | `1593` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2581a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1537 |
| raw mem_writes | 5993 |
| stmts after lifting | 2994 |
| constant-only writes before fold | 1437 |
| constant-only writes after fold  | 1437 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 871 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2581c
```

## CSE common sub-expressions

```
    t1 = (v2809 & v2807)
    t2 = (0xc + v2792)
    t3 = (v2818 & v2807)
    t4 = (v2827 >> 0x25)
    t5 = zext<?>(v2855)
    t6 = (v2856 << 0x25)
    t7 = (v2864 | v2820)
    t8 = (v2878 - v2871)
    t9 = (v3209 * v3172)
   t10 = zext<?>(v3215)
   t11 = zext<?>(v3218)
   t12 = zext<?>(v3228)
   t13 = zext<?>(v3233)
   t14 = concat(extract<63:16>(v3219), (extract<15:0>(v3218) + zext<?>(v3243)))
   t15 = zext<?>(v3257)
   t16 = zext<?>(v3265)
   t17 = zext<?>(v3273)
   t18 = zext<?>(v3292)
   t19 = zext<?>(v3295)
   t20 = concat(extract<63:8>(v3303), (extract<7:0>(v3295) ^ extract<7:0>(v3273)))
   t21 = concat(extract<63:8>(v3303), ((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)))
   t22 = concat(extract<63:8>(v3303), (((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273)))
   t23 = zext<?>(v3326)
   t24 = (v3331 ^ v3329)
   t25 = (v3335 * v3329)
   t26 = (v3346 >> 0x3c)
   t27 = (v3355 >> 0x20)
   t28 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t29 = (v3364 ^ v3342)
   t30 = (v3380 ^ v3378)
   t31 = (v3382 * v3378)
   t32 = (v3393 >> 0x3c)
   t33 = (v3402 >> 0x20)
   t34 = (v3404 >> (zext<64>(extract<7:0>(v3395)) & 0x3f))
   t35 = (v3371 * v3329)
   t36 = (v3411 ^ v3389)
   t37 = (v3422 * v3378)
   t38 = (v3418 ^ v3429)
   t39 = (v3442 ^ v3440)
   t40 = (v3455 * v3440)
   t41 = (v3466 >> 0x3c)
   t42 = (v3475 >> 0x20)
   t43 = (v3477 >> (zext<64>(extract<7:0>(v3468)) & 0x3f))
   t44 = (v3491 ^ v3433)
   t45 = (v3484 ^ v3462)
   t46 = (v3500 * v3440)
   t47 = (v3507 ^ v3429)
   t48 = (v3518 ^ v3511)
   t49 = (v3520 | v3493)
   t50 = (v3536 ^ v3534)
   t51 = (v3538 * v3534)
   t52 = (v3549 >> 0x3c)
   t53 = (v3558 >> 0x20)
   t54 = (v3560 >> (zext<64>(extract<7:0>(v3551)) & 0x3f))
   t55 = (v3567 ^ v3545)
   t56 = (v3574 * v3534)
   t57 = (v3581 ^ v3429)
   t58 = (v3592 ^ v3585)
   t59 = (v3594 | v3527)
   t60 = concat(extract<63:8>(v3303), ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273))))
   t61 = concat(extract<63:8>(v3601), ((v3606 == 0) ? 0x1 : 0x0))
   t62 = concat(extract<63:8>(v3601), (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273)))))
   t63 = concat(extract<63:8>(v3619), (extract<7:0>(v3295) ^ (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273))))))
   t64 = concat(extract<63:8>(v3619), ((extract<7:0>(v3295) ^ (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273))))) & extract<7:0>(v3295)))
   t65 = concat(extract<63:8>(v3619), (((extract<7:0>(v3295) ^ (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273))))) & extract<7:0>(v3295)) ^ (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273))))))
   t66 = zext<?>(v3643)
   t67 = (v3644 | v3196)
   t68 = (v2920 * v3657)
   t69 = (v3722 - v2871)
   t70 = (v3675 + v2871)
   t71 = (v3724 - v3675)
   t72 = (v5537 & v5539)
   t73 = zext<?>(v5563)
   t74 = (v5564 << 0x25)
   t75 = (v5572 | v5541)
   t76 = (v5588 - v5579)
   t77 = (v5590 * v5598)
   t78 = (v5613 - v5579)
   t79 = (v5600 + v5579)
   t80 = (v5621 - v5600)
   t81 = (v5639 + v5631)
   t82 = zext<?>(v5651)
   t83 = zext<?>(v5654)
   t84 = concat(extract<63:8>(v5662), (extract<7:0>(v5654) & extract<7:0>(v5664)))
   t85 = concat(extract<63:8>(v5662), (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664))))
   t86 = zext<?>(v5681)
   t87 = concat(extract<63:8>(v5682), (extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))))
   t88 = zext<?>(v5700)
   t89 = zext<?>(v5708)
   t90 = concat(extract<63:8>(v5709), (extract<7:0>(v5664) & 0x1f))
   t91 = concat(extract<63:8>(v5684), (extract<7:0>((v5655 + v5664)) & 0x1f))
   t92 = zext<?>(v5725)
   t93 = concat(extract<63:8>(v5726), (extract<7:0>(v5664) >> 0x5))
   t94 = concat(extract<63:8>(v5698), (extract<7:0>(v5654) >> 0x5))
   t95 = concat(extract<63:8>(v5701), (extract<7:0>(v5700) >> 0x4))
   t96 = concat(extract<63:8>(v5698), (((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)))
   t97 = concat(extract<63:8>(v5682), ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))
   t98 = concat(extract<63:8>(v5698), ((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))))
   t99 = concat(extract<63:8>(v5698), (((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5))
  t100 = concat(extract<63:8>(v5698), ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f)))
  t101 = concat(0x32ee0b, (0xb1 - ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))))
  t102 = concat(0x32ee0b, ((0xb1 - ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))) + 0x50))
  t103 = concat(0x32ee, zext<16>(((0xb1 - ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))) + 0x50)))
  t104 = concat(extract<63:8>(v5827), (((0xb1 - ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))) + 0x50) + ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))))
  t105 = zext<?>(v5844)
  t106 = zext<?>(v5855)
  t107 = zext<?>(v5863)
  t108 = zext<?>(v5872)
  t109 = zext<?>(v5877)
  t110 = zext<?>(v5888)
  t111 = concat(0x0, (0x3ceb + zext<?>(v5905)))
  t112 = zext<?>(v5919)
  t113 = concat(0x0, ((0x3ceb + zext<?>(v5905)) - zext<?>(v5931)))
  t114 = zext<?>(v5945)
  t115 = zext<?>(v5953)
  t116 = (0x8 + v5968)
  t117 = (v5970 & v5972)
  t118 = zext<?>(v5991)
  t119 = (v5992 << 0x25)
  t120 = (v6000 | v5974)
  t121 = (v6014 - v6007)
  t122 = (v6016 * v5598)
  t123 = (v6030 - v6007)
  t124 = (v6007 + v6024)
  t125 = (v6032 - v6024)
  t126 = zext<?>(v6073)
  t127 = zext<?>(v6076)
  t128 = zext<?>(v6084)
  t129 = concat(extract<63:16>(v6085), (extract<15:0>(v6084) + zext<?>(v6094)))
  t130 = zext<?>(v6108)
  t131 = zext<?>(v6116)
  t132 = (v5586 - v5968)
  t133 = (v6176 * v5598)
  t134 = (v6197 - v5968)
  t135 = (v6199 + v6190)
  t136 = (v6207 - v6184)
  t137 = (v6223 + v6215)
  t138 = zext<?>(v6271)
  t139 = (v6297 ^ v6295)
  t140 = (v6299 * v6295)
  t141 = (v6310 >> 0x3c)
  t142 = (v6319 >> 0x20)
  t143 = (v6321 >> (zext<64>(extract<7:0>(v6312)) & 0x3f))
  t144 = (v6328 ^ v6306)
  t145 = (v6354 * v6295)
  t146 = (v6367 ^ v6365)
  t147 = (v6369 * v6365)
  t148 = (v6380 >> 0x3c)
  t149 = (v6389 >> 0x20)
  t150 = (v6391 >> (zext<64>(extract<7:0>(v6382)) & 0x3f))
  t151 = (v6398 ^ v6376)
  t152 = (v6414 ^ v6412)
  t153 = (v6416 * v6412)
  t154 = (v6427 >> 0x3c)
  t155 = (v6436 >> 0x20)
  t156 = (v6438 >> (zext<64>(extract<7:0>(v6429)) & 0x3f))
  t157 = (v6405 * v6365)
  t158 = (v6445 ^ v6423)
  t159 = (v6456 * v6412)
  t160 = (v6463 ^ v6361)
  t161 = (v6476 ^ v6474)
  t162 = (v6478 * v6474)
  t163 = (v6489 >> 0x3c)
  t164 = (v6498 >> 0x20)
  t165 = (v6500 >> (zext<64>(extract<7:0>(v6491)) & 0x3f))
  t166 = (v6514 ^ v6467)
  t167 = (v6507 ^ v6485)
  t168 = (v6523 * v6474)
  t169 = (v6530 ^ v6361)
  t170 = (v6541 ^ v6534)
  t171 = (v6184 + v2792)
  t172 = (v6452 ^ v6361)
  t173 = (v6601 + v6583)
  t174 = (v6543 | v6516)
  t175 = concat(0x0, ((v6634 == 1) ? 0x1 : 0x0))
  t176 = (v6272 ^ v6638)
  t177 = (v6640 * v6638)
  t178 = (v6651 >> 0x3c)
  t179 = (v6660 >> 0x20)
  t180 = (v6662 >> (zext<64>(extract<7:0>(v6653)) & 0x3f))
  t181 = (v6669 ^ v6647)
  t182 = (v6687 * v6638)
  t183 = (v6694 ^ v6361)
  t184 = concat(0x0, ((v6713 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v6736)
  t186 = (v6935 * v6603)
  t187 = (v7147 - v6950)
  t188 = (v7157 + v7149)
  t189 = (v6950 + v7356)
  t190 = (v7572 - v7570)
  t191 = (v7622 + v7574)
  t192 = -(v7673)
  t193 = (v7683 * v7685)
  t194 = zext<?>(v7693)
  t195 = (v7712 - v7665)
  t196 = (v7714 - v7687)
  t197 = (v7722 * v7694)
  t198 = (v7734 - v7665)
  t199 = (v7736 - v7687)
  t200 = (v7744 - v7730)
  t201 = (v7771 + v7752)
  t202 = (v7730 + v7687)
  t203 = (v7675 - v7785)
  t204 = (v7798 - v7781)
  t205 = (v7814 + v7806)
  t206 = (v8210 - v7665)
  t207 = (v8212 - v7687)
  t208 = (v8220 - v7730)
  t209 = (v8228 - v7781)
  t210 = (v8236 - v8033)
  t211 = (v8252 + v8244)
  t212 = (v6950 + v3770)
  t213 = (v8262 + v7356)
  t214 = (v8278 + v7785)
  t215 = (v8286 + v7781)
  t216 = (v8294 + v8033)
  t217 = (v8310 + v8302)
  t218 = (v8343 * v8345)
  t219 = (v8351 * v8345)
  t220 = (v8347 + v8401)
  t221 = (v8391 - v8401)
  t222 = (v8455 * v8457)
  t223 = (v8459 - v8446)
  t224 = (v8473 | v6744)
  t225 = (v8463 + v8482)
  t226 = (v8475 * v8484)
  t227 = (v8490 * v8457)
  t228 = (v8482 - v8486)
  t229 = (v8492 + v8496)
  t230 = (v8504 - v8446)
  t231 = -(v8526)
  t232 = (v8528 * v8536)
  t233 = (v8542 | v8544)
  t234 = (v8463 + v8496)
  t235 = (v8561 - v8538)
  t236 = (v8569 * v8546)
  t237 = (v8496 + v3939)
  t238 = (v8581 - v8446)
  t239 = (v8486 + v8446)
  t240 = (v8605 - v8538)
  t241 = (v8613 + v8538)
  t242 = (v8621 - v8577)
  t243 = (v8629 + v8577)
  t244 = (v8653 + v8645)
  t245 = (v8655 + v8683)
  t246 = (v8727 - v8725)
  t247 = (v8721 - v8725)
  t248 = (v8741 - v8737)
  t249 = (v8757 + v8749)
  t250 = (v8771 + v8725)
  t251 = (v8795 * v8791)
  t252 = (v8791 * v8801)
  t253 = (v8803 + v8789)
  t254 = (v8815 * v8789)
  t255 = (v8817 + v8797)
  t256 = (v8801 * v8789)
  t257 = (v8849 + v8841)
  t258 = (v8863 + v8841)
  t259 = (v8841 * v8536)
  t260 = (v8833 + v8878)
  t261 = (v8853 - v8878)
  t262 = (v8882 + v8898)
  t263 = (v8898 + v8789)
  t264 = (v8870 - v8878)
  t265 = (v8918 - v8910)
  t266 = (v8934 + v8926)
  t267 = (v8944 + v8902)
  t268 = zext<?>(v8962)
  t269 = zext<?>(v8970)
  t270 = zext<?>(v8994)
  t271 = (v9029 >> 0x1c)
  t272 = zext<?>(v9038)
  t273 = zext<?>(v9041)
  t274 = concat(0x0, (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, (((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v9083)
  t277 = zext<?>(v9094)
  t278 = zext<?>(v9102)
  t279 = zext<?>(v9111)
  t280 = zext<?>(v9120)
  t281 = (v9112 << 0x1c)
  t282 = (v8960 >> 0x38)
  t283 = concat(0x0, extract<7:0>(v9149))
  t284 = concat(extract<63:8>(v9128), (((~(v9167) & ~(v9171)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v9175)
  t286 = concat(extract<63:8>(v9176), ((v9189 == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, ((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9189 == 1) ? 0x1 : 0x0)))
  t288 = concat(0x0, (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9189 == 1) ? 0x1 : 0x0)) | (((~(v9167) & ~(v9171)) == 1) ? 0x1 : 0x0)))
  t289 = concat(extract<63:8>(v9128), (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v9280)
  t291 = zext<?>(v9289)
  t292 = concat(extract<63:8>(v9243), ((v9303 == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, (extract<7:0>(v9149) + (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9189 == 1) ? 0x1 : 0x0)) | (((~(v9167) & ~(v9171)) == 1) ? 0x1 : 0x0))))
  t294 = concat(0x0, ((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9303 == 1) ? 0x1 : 0x0)))
  t295 = concat(0x0, (((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9303 == 1) ? 0x1 : 0x0)) | (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, ((((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9303 == 1) ? 0x1 : 0x0)) | (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9149)))
  t297 = concat(0x0, ((extract<7:0>(v9149) + (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9189 == 1) ? 0x1 : 0x0)) | (((~(v9167) & ~(v9171)) == 1) ? 0x1 : 0x0))) - ((((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9303 == 1) ? 0x1 : 0x0)) | (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9149))))
  t298 = (v9135 & v9353)
  t299 = zext<?>(v9363)
  t300 = (v9364 << 0x38)
  t301 = (v9355 | v9366)
  t302 = (v9380 * v9373)
  t303 = (v9373 - v9386)
  t304 = (v9382 - v9386)
  t305 = (v9386 + v9398)
  t306 = (v9402 - v9398)
  t307 = (v9830 - v9837)
  t308 = (v9847 + v9839)
  t309 = (v9857 + v9837)
  t310 = (v10193 * v10195)
  t311 = (v10201 * v10195)
  t312 = (v10195 * v9888)
  t313 = (v10211 * v10207)
  t314 = (v10213 + v10197)
  t315 = (v10225 * v10207)
  t316 = (v10227 + v10203)
  t317 = (v10239 * v10241)
  t318 = (v10247 * v10241)
  t319 = (v10253 * v10241)
  t320 = (v10259 + v6583)
  t321 = (v10269 * v10261)
  t322 = (v10275 - v10271)
  t323 = (v10285 + v10277)
  t324 = (v10312 * v9888)
  t325 = (v10318 + v10314)
  t326 = (v10343 + v10231)
  t327 = (v10243 + v10231)
  t328 = (v10357 - v10353)
  t329 = (v10217 + v10377)
  t330 = (v10345 - v10377)
  t331 = (v10249 + v10231)
  t332 = (v10255 + v10231)
  t333 = (v10395 - v10353)
  t334 = (v10403 - v10353)
  t335 = (v10419 - v10353)
  t336 = (v10427 - v10353)
  t337 = (v10467 * v10499)
  t338 = (v10379 + v10501)
  t339 = (v10475 - v10501)
  t340 = (v10387 - v10501)
  t341 = (v10483 - v10501)
  t342 = (v10491 - v10501)
  t343 = (v10513 * v10545)
  t344 = (v10505 + v10547)
  t345 = (v10521 - v10547)
  t346 = (v10529 - v10547)
  t347 = (v10537 - v10547)
  t348 = (v10551 + v10585)
  t349 = (v10567 - v10585)
  t350 = (v10575 - v10585)
  t351 = (v10589 + v10613)
  t352 = (v10605 - v10613)
  t353 = (v10271 + v10658)
  t354 = (v10662 - v10660)
  t355 = (v10672 + v10664)
  t356 = (v10261 - v10688)
  t357 = (v10704 - v10688)
  t358 = (v10714 - v10688)
  t359 = -(v10688)
  t360 = (v10724 * v10499)
  t361 = (v10696 - v10732)
  t362 = (v10736 * v10545)
  t363 = (v10706 - v10732)
  t364 = (v10748 - v10744)
  t365 = (v10766 + v10764)
  t366 = (v10716 - v10732)
  t367 = (v10780 - v10744)
  t368 = (v10788 - v10776)
  t369 = (v10804 + v10796)
  t370 = (v10271 + v3770)
  t371 = (v10814 + v10658)
  t372 = (v10830 + v10732)
  t373 = (v10838 + v10744)
  t374 = (v10846 + v10776)
  t375 = (v10862 + v10854)
  t376 = (v10314 - v10897)
  t377 = (v10907 + v10899)
  t378 = (v10929 * v10499)
  t379 = (v10935 * v10937)
  t380 = (v10921 - v10931)
  t381 = (v10937 + v10943)
  t382 = (v10951 * v7694)
  t383 = (v10943 - v10959)
  t384 = (v10971 + v10963)
  t385 = (v10963 - v10981)
  t386 = (v10995 + v10985)
  t387 = (v10985 - v11005)
  t388 = (v11017 + v11009)
  t389 = (v10939 + v3848)
  t390 = (v11031 + v10897)
  t391 = (v11047 + v10931)
  t392 = (v11055 + v10959)
  t393 = (v11063 + v10993)
  t394 = (v11071 + v11005)
  t395 = (v11095 + v11087)
  t396 = (v11097 + v8324)
  t397 = (v11279 * v11277)
  t398 = (v11285 >> 0x20)
  t399 = (v11294 >> 0x3c)
  t400 = (v11287 >> (zext<64>(extract<7:0>(v11296)) & 0x3f))
  t401 = (v11303 ^ v11281)
  t402 = (v11312 * v11277)
  t403 = (v11319 ^ v11273)
  t404 = (v11275 << 0x30)
  t405 = (v11330 | v11169)
  t406 = (v11344 * v11323)
  t407 = -(v11346)
  t408 = (v11362 * v11323)
  t409 = (v11368 ^ v11273)
  t410 = (v11370 ^ v11364)
  t411 = (v11384 * v11323)
  t412 = (v11390 - v11386)
  t413 = extract<63:56>(v2048)
  t414 = extract<55:48>(v2048)
  t415 = extract<47:40>(v2048)
  t416 = extract<39:32>(v2048)
  t417 = extract<31:24>(v2048)
  t418 = extract<23:16>(v2048)
  t419 = extract<15:8>(v2048)
  t420 = extract<63:56>(v2050)
  t421 = extract<55:48>(v2050)
  t422 = extract<47:40>(v2050)
  t423 = extract<39:32>(v2050)
  t424 = extract<31:24>(v2050)
  t425 = extract<23:16>(v2050)
  t426 = extract<15:8>(v2050)
  t427 = extract<63:56>(v2054)
  t428 = extract<55:48>(v2054)
  t429 = extract<47:40>(v2054)
  t430 = extract<39:32>(v2054)
  t431 = extract<31:24>(v2054)
  t432 = extract<23:16>(v2054)
  t433 = extract<15:8>(v2054)
  t434 = extract<63:56>(v2058)
  t435 = extract<55:48>(v2058)
  t436 = extract<47:40>(v2058)
  t437 = extract<39:32>(v2058)
  t438 = extract<31:24>(v2058)
  t439 = extract<23:16>(v2058)
  t440 = extract<15:8>(v2058)
  t441 = extract<63:56>(v2056)
  t442 = extract<55:48>(v2056)
  t443 = extract<47:40>(v2056)
  t444 = extract<39:32>(v2056)
  t445 = extract<31:24>(v2056)
  t446 = extract<23:16>(v2056)
  t447 = extract<15:8>(v2056)
  t448 = extract<63:56>(v2051)
  t449 = extract<55:48>(v2051)
  t450 = extract<47:40>(v2051)
  t451 = extract<39:32>(v2051)
  t452 = extract<31:24>(v2051)
  t453 = extract<23:16>(v2051)
  t454 = extract<15:8>(v2051)
  t455 = extract<63:56>(v2053)
  t456 = extract<55:48>(v2053)
  t457 = extract<47:40>(v2053)
  t458 = extract<39:32>(v2053)
  t459 = extract<31:24>(v2053)
  t460 = extract<23:16>(v2053)
  t461 = extract<15:8>(v2053)
  t462 = extract<63:56>(v2055)
  t463 = extract<55:48>(v2055)
  t464 = extract<47:40>(v2055)
  t465 = extract<39:32>(v2055)
  t466 = extract<31:24>(v2055)
  t467 = extract<23:16>(v2055)
  t468 = extract<15:8>(v2055)
  t469 = extract<63:56>(v2057)
  t470 = extract<55:48>(v2057)
  t471 = extract<47:40>(v2057)
  t472 = extract<39:32>(v2057)
  t473 = extract<31:24>(v2057)
  t474 = extract<23:16>(v2057)
  t475 = extract<15:8>(v2057)
  t476 = extract<63:56>(v2403)
  t477 = extract<55:48>(v2403)
  t478 = extract<47:40>(v2403)
  t479 = extract<39:32>(v2403)
  t480 = extract<31:24>(v2403)
  t481 = extract<23:16>(v2403)
  t482 = extract<15:8>(v2403)
  t483 = extract<63:56>(v2059)
  t484 = extract<55:48>(v2059)
  t485 = extract<47:40>(v2059)
  t486 = extract<39:32>(v2059)
  t487 = extract<31:24>(v2059)
  t488 = extract<23:16>(v2059)
  t489 = extract<15:8>(v2059)
  t490 = extract<63:56>(v2049)
  t491 = extract<55:48>(v2049)
  t492 = extract<47:40>(v2049)
  t493 = extract<39:32>(v2049)
  t494 = extract<31:24>(v2049)
  t495 = extract<23:16>(v2049)
  t496 = extract<15:8>(v2049)
  t497 = extract<63:56>(v2792)
  t498 = extract<55:48>(v2792)
  t499 = extract<47:40>(v2792)
  t500 = extract<39:32>(v2792)
  t501 = extract<31:24>(v2792)
  t502 = extract<23:16>(v2792)
  t503 = extract<15:8>(v2792)
  t504 = extract<63:56>(v2829)
  t505 = extract<55:48>(v2829)
  t506 = extract<47:40>(v2829)
  t507 = extract<39:32>(v2829)
  t508 = extract<31:24>(v2829)
  t509 = extract<23:16>(v2829)
  t510 = extract<15:8>(v2829)
  t511 = (v2820 - v2811)
  t512 = (extract<31:0>(v2829) + zext<?>(v2849))
  t513 = extract<63:56>(v3172)
  t514 = extract<55:48>(v3172)
  t515 = extract<47:40>(v3172)
  t516 = extract<39:32>(v3172)
  t517 = extract<31:24>(v3172)
  t518 = extract<23:16>(v3172)
  t519 = extract<15:8>(v3172)
  t520 = extract<31:0>(v3211)
  t521 = (v3215 >> 0x12)
  t522 = extract<31:0>((v3211 + v3226))
  t523 = (v3228 & 0x3ffff)
  t524 = (v3233 - 0x38001)
  t525 = (extract<31:0>(v3249) - 0x1)
  t526 = (v3257 >> 0xd)
  t527 = (v3265 & 0x1)
  t528 = extract<63:56>(v3211)
  t529 = extract<55:48>(v3211)
  t530 = extract<47:40>(v3211)
  t531 = extract<39:32>(v3211)
  t532 = extract<31:24>(v3211)
  t533 = extract<23:16>(v3211)
  t534 = extract<15:8>(v3211)
  t535 = (v3292 >> 0x1f)
  t536 = extract<63:56>(v3333)
  t537 = extract<55:48>(v3333)
  t538 = extract<47:40>(v3333)
  t539 = extract<39:32>(v3333)
  t540 = (((extract<7:0>(v3295) ^ (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273))))) & extract<7:0>(v3295)) ^ (((v3606 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3295) ^ extract<7:0>(v3273)) & extract<7:0>(v3295)) ^ extract<7:0>(v3273)))))
  t541 = zext<?>(v3642)
  t542 = extract<63:56>(v3644)
  t543 = extract<55:48>(v3644)
  t544 = extract<47:40>(v3644)
  t545 = extract<39:32>(v3644)
  t546 = extract<31:24>(v3643)
  t547 = extract<23:16>(v3643)
  t548 = extract<15:8>(v3643)
  t549 = extract<63:56>(v3657)
  t550 = extract<55:48>(v3657)
  t551 = extract<47:40>(v3657)
  t552 = extract<39:32>(v3657)
  t553 = extract<31:24>(v3657)
  t554 = extract<23:16>(v3657)
  t555 = extract<15:8>(v3657)
  t556 = extract<63:56>(v3732)
  t557 = extract<55:48>(v3732)
  t558 = extract<47:40>(v3732)
  t559 = extract<39:32>(v3732)
  t560 = extract<31:24>(v3732)
  t561 = extract<23:16>(v3732)
  t562 = extract<15:8>(v3732)
  t563 = extract<63:56>(v3753)
  t564 = extract<55:48>(v3753)
  t565 = extract<47:40>(v3753)
  t566 = extract<39:32>(v3753)
  t567 = extract<31:24>(v3753)
  t568 = extract<23:16>(v3753)
  t569 = extract<15:8>(v3753)
  t570 = extract<63:56>(v3783)
  t571 = extract<55:48>(v3783)
  t572 = extract<47:40>(v3783)
  t573 = extract<39:32>(v3783)
  t574 = extract<31:24>(v3783)
  t575 = extract<23:16>(v3783)
  t576 = extract<15:8>(v3783)
  t577 = extract<63:56>(v3796)
  t578 = extract<55:48>(v3796)
  t579 = extract<47:40>(v3796)
  t580 = extract<39:32>(v3796)
  t581 = extract<31:24>(v3796)
  t582 = extract<23:16>(v3796)
  t583 = extract<15:8>(v3796)
  t584 = extract<63:56>(v3822)
  t585 = extract<55:48>(v3822)
  t586 = extract<47:40>(v3822)
  t587 = extract<39:32>(v3822)
  t588 = extract<31:24>(v3822)
  t589 = extract<23:16>(v3822)
  t590 = extract<15:8>(v3822)
  t591 = extract<63:56>(v3861)
  t592 = extract<55:48>(v3861)
  t593 = extract<47:40>(v3861)
  t594 = extract<39:32>(v3861)
  t595 = extract<31:24>(v3861)
  t596 = extract<23:16>(v3861)
  t597 = extract<15:8>(v3861)
  t598 = extract<63:56>(v3874)
  t599 = extract<55:48>(v3874)
  t600 = extract<47:40>(v3874)
  t601 = extract<39:32>(v3874)
  t602 = extract<31:24>(v3874)
  t603 = extract<23:16>(v3874)
  t604 = extract<15:8>(v3874)
  t605 = extract<63:56>(v3900)
  t606 = extract<55:48>(v3900)
  t607 = extract<47:40>(v3900)
  t608 = extract<39:32>(v3900)
  t609 = extract<31:24>(v3900)
  t610 = extract<23:16>(v3900)
  t611 = extract<15:8>(v3900)
  t612 = extract<63:56>(v3926)
  t613 = extract<55:48>(v3926)
  t614 = extract<47:40>(v3926)
  t615 = extract<39:32>(v3926)
  t616 = extract<31:24>(v3926)
  t617 = extract<23:16>(v3926)
  t618 = extract<15:8>(v3926)
  t619 = extract<63:56>(v3939)
  t620 = extract<55:48>(v3939)
  t621 = extract<47:40>(v3939)
  t622 = extract<39:32>(v3939)
  t623 = extract<31:24>(v3939)
  t624 = extract<23:16>(v3939)
  t625 = extract<15:8>(v3939)
  t626 = (v5541 - v5535)
  t627 = zext<?>(v5557)
  t628 = extract<31:0>((v5649 * 0x8))
  t629 = (0xf3ae7ce1 >> (zext<32>(extract<7:0>((v5649 * 0x8))) & 0x1f))
  t630 = extract<31:0>((v5655 + v5664))
  t631 = (v5654 & extract<31:0>(v5664))
  t632 = extract<31:0>(v5664)
  t633 = ((extract<7:0>((v5655 + v5664)) & 0x1f) - (extract<7:0>(v5664) & 0x1f))
  t634 = ((extract<7:0>((v5655 + v5664)) & 0x1f) - ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))
  t635 = (((0xb1 - ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f))) + 0x50) + ((((((extract<7:0>(v5654) >> 0x5) + (extract<7:0>(v5664) >> 0x5)) + zext<?>(v5751)) - ((extract<7:0>(v5700) >> 0x4) + zext<?>(v5774))) << 0x5) | ((extract<7:0>((v5655 + v5664)) - (0x2 * (extract<7:0>(v5654) & extract<7:0>(v5664)))) & 0x1f)))
  t636 = extract<7:0>(v5664)
  t637 = zext<?>(v5843)
  t638 = (v5844 & 0xf3ae7ce1)
  t639 = (v5855 + v5855)
  t640 = extract<31:0>((v5851 + v5845))
  t641 = (v5872 - v5863)
  t642 = (v5872 & 0x3ffff)
  t643 = (v5888 - v5844)
  t644 = (v5877 & 0x3ffff)
  t645 = (v5888 - v5919)
  t646 = (extract<31:0>(v5937) << 0x12)
  t647 = (v5945 | v5919)
  t648 = extract<31:24>(v5953)
  t649 = extract<23:16>(v5953)
  t650 = extract<15:8>(v5953)
  t651 = extract<7:0>(v5953)
  t652 = (v5974 - 0x8)
  t653 = (extract<31:0>(v5989) + zext<?>(v5983))
  t654 = extract<63:56>(v6040)
  t655 = extract<55:48>(v6040)
  t656 = extract<47:40>(v6040)
  t657 = extract<39:32>(v6040)
  t658 = extract<31:24>(v6040)
  t659 = extract<23:16>(v6040)
  t660 = extract<15:8>(v6040)
  t661 = extract<31:0>((0x1 + v6071))
  t662 = (v6073 & 0x3ffff)
  t663 = (v5953 >> 0x12)
  t664 = (v6076 - 0x1)
  t665 = (extract<31:0>(v6100) << 0x12)
  t666 = (v6108 | v6076)
  t667 = extract<63:56>(v6117)
  t668 = extract<55:48>(v6117)
  t669 = extract<47:40>(v6117)
  t670 = extract<39:32>(v6117)
  t671 = extract<31:24>(v6116)
  t672 = extract<23:16>(v6116)
  t673 = extract<15:8>(v6116)
  t674 = zext<?>(v6270)
  t675 = extract<63:56>(v6583)
  t676 = extract<55:48>(v6583)
  t677 = extract<47:40>(v6583)
  t678 = extract<39:32>(v6583)
  t679 = extract<31:24>(v6583)
  t680 = extract<23:16>(v6583)
  t681 = extract<15:8>(v6583)
  t682 = extract<63:56>(v6603)
  t683 = extract<55:48>(v6603)
  t684 = extract<47:40>(v6603)
  t685 = extract<39:32>(v6603)
  t686 = extract<31:24>(v6603)
  t687 = extract<23:16>(v6603)
  t688 = extract<15:8>(v6603)
  t689 = extract<7:0>(v6116)
  t690 = (v6698 - v6705)
  t691 = (extract<31:0>(v6734) & extract<31:0>(v6636))
  t692 = extract<63:56>(v6744)
  t693 = extract<55:48>(v6744)
  t694 = extract<47:40>(v6744)
  t695 = extract<39:32>(v6744)
  t696 = extract<31:24>(v6736)
  t697 = extract<23:16>(v6736)
  t698 = extract<15:8>(v6736)
  t699 = extract<63:56>(v7356)
  t700 = extract<55:48>(v7356)
  t701 = extract<47:40>(v7356)
  t702 = extract<39:32>(v7356)
  t703 = extract<31:24>(v7356)
  t704 = extract<23:16>(v7356)
  t705 = extract<15:8>(v7356)
  t706 = (v6736 & v3643)
  t707 = extract<63:56>(v7694)
  t708 = extract<55:48>(v7694)
  t709 = extract<47:40>(v7694)
  t710 = extract<39:32>(v7694)
  t711 = extract<31:24>(v7693)
  t712 = extract<23:16>(v7693)
  t713 = extract<15:8>(v7693)
  t714 = extract<63:56>(v7730)
  t715 = extract<55:48>(v7730)
  t716 = extract<47:40>(v7730)
  t717 = extract<39:32>(v7730)
  t718 = extract<31:24>(v7730)
  t719 = extract<23:16>(v7730)
  t720 = extract<15:8>(v7730)
  t721 = extract<63:56>(v7785)
  t722 = extract<55:48>(v7785)
  t723 = extract<47:40>(v7785)
  t724 = extract<39:32>(v7785)
  t725 = extract<31:24>(v7785)
  t726 = extract<23:16>(v7785)
  t727 = extract<15:8>(v7785)
  t728 = extract<63:56>(v8324)
  t729 = extract<55:48>(v8324)
  t730 = extract<47:40>(v8324)
  t731 = extract<39:32>(v8324)
  t732 = extract<31:24>(v8324)
  t733 = extract<23:16>(v8324)
  t734 = extract<15:8>(v8324)
  t735 = extract<63:56>(v8425)
  t736 = extract<55:48>(v8425)
  t737 = extract<47:40>(v8425)
  t738 = extract<39:32>(v8425)
  t739 = extract<31:24>(v8425)
  t740 = extract<23:16>(v8425)
  t741 = extract<15:8>(v8425)
  t742 = extract<63:56>(v8700)
  t743 = extract<55:48>(v8700)
  t744 = extract<47:40>(v8700)
  t745 = extract<39:32>(v8700)
  t746 = extract<31:24>(v8700)
  t747 = extract<23:16>(v8700)
  t748 = extract<15:8>(v8700)
  t749 = extract<31:0>(v8960)
  t750 = (v8970 & 0xfffffff)
  t751 = extract<31:0>(v9031)
  t752 = -(v8994)
  t753 = (v9038 + extract<31:0>(v9064))
  t754 = (v9083 & 0xfffffff)
  t755 = (v9083 - v9041)
  t756 = (v9102 - extract<31:0>(v9081))
  t757 = (0xfffffff & v9111)
  t758 = -(v9094)
  t759 = (extract<31:0>(v9031) + extract<31:0>(v9064))
  t760 = (v9175 & 0xfffffff)
  t761 = (v9120 - v9094)
  t762 = extract<63:56>(v9217)
  t763 = extract<55:48>(v9217)
  t764 = extract<47:40>(v9217)
  t765 = extract<39:32>(v9217)
  t766 = extract<31:24>(v9217)
  t767 = extract<23:16>(v9217)
  t768 = extract<15:8>(v9217)
  t769 = extract<63:56>(v9230)
  t770 = extract<55:48>(v9230)
  t771 = extract<47:40>(v9230)
  t772 = extract<39:32>(v9230)
  t773 = extract<31:24>(v9230)
  t774 = extract<23:16>(v9230)
  t775 = extract<15:8>(v9230)
  t776 = extract<63:56>(v9243)
  t777 = extract<55:48>(v9243)
  t778 = extract<47:40>(v9243)
  t779 = extract<39:32>(v9243)
  t780 = extract<31:24>(v9243)
  t781 = extract<23:16>(v9243)
  t782 = extract<15:8>(v9243)
  t783 = extract<63:56>(v8779)
  t784 = extract<55:48>(v8779)
  t785 = extract<47:40>(v8779)
  t786 = extract<39:32>(v8779)
  t787 = extract<31:24>(v8779)
  t788 = extract<23:16>(v8779)
  t789 = extract<15:8>(v8779)
  t790 = extract<63:56>(v8948)
  t791 = extract<55:48>(v8948)
  t792 = extract<47:40>(v8948)
  t793 = extract<39:32>(v8948)
  t794 = extract<31:24>(v8948)
  t795 = extract<23:16>(v8948)
  t796 = extract<15:8>(v8948)
  t797 = (v9041 + extract<31:0>(v9081))
  t798 = -(v9280)
  t799 = (v9289 & 0xfffffff)
  t800 = ((extract<7:0>(v9149) + (((((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0) & ((v9189 == 1) ? 0x1 : 0x0)) | (((~(v9167) & ~(v9171)) == 1) ? 0x1 : 0x0))) - ((((((~(v9075) & ~(v9079)) == 1) ? 0x1 : 0x0) & ((v9303 == 1) ? 0x1 : 0x0)) | (((~(v9209) & ~(v9213)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9149)))
  t801 = zext<?>(v9362)
  t802 = extract<63:56>(v9432)
  t803 = extract<55:48>(v9432)
  t804 = extract<47:40>(v9432)
  t805 = extract<39:32>(v9432)
  t806 = extract<31:24>(v9432)
  t807 = extract<23:16>(v9432)
  t808 = extract<15:8>(v9432)
  t809 = extract<63:56>(v9861)
  t810 = extract<55:48>(v9861)
  t811 = extract<47:40>(v9861)
  t812 = extract<39:32>(v9861)
  t813 = extract<31:24>(v9861)
  t814 = extract<23:16>(v9861)
  t815 = extract<15:8>(v9861)
  t816 = extract<63:56>(v10297)
  t817 = extract<55:48>(v10297)
  t818 = extract<47:40>(v10297)
  t819 = extract<39:32>(v10297)
  t820 = extract<31:24>(v10297)
  t821 = extract<23:16>(v10297)
  t822 = extract<15:8>(v10297)
  t823 = extract<63:56>(v10328)
  t824 = extract<55:48>(v10328)
  t825 = extract<47:40>(v10328)
  t826 = extract<39:32>(v10328)
  t827 = extract<31:24>(v10328)
  t828 = extract<23:16>(v10328)
  t829 = extract<15:8>(v10328)
  t830 = extract<63:56>(v10639)
  t831 = extract<55:48>(v10639)
  t832 = extract<47:40>(v10639)
  t833 = extract<39:32>(v10639)
  t834 = extract<31:24>(v10639)
  t835 = extract<23:16>(v10639)
  t836 = extract<15:8>(v10639)
  t837 = extract<63:56>(v10876)
  t838 = extract<55:48>(v10876)
  t839 = extract<47:40>(v10876)
  t840 = extract<39:32>(v10876)
  t841 = extract<31:24>(v10876)
  t842 = extract<23:16>(v10876)
  t843 = extract<15:8>(v10876)
  t844 = extract<63:56>(v11151)
  t845 = extract<55:48>(v11151)
  t846 = extract<47:40>(v11151)
  t847 = extract<39:32>(v11151)
  t848 = extract<31:24>(v11151)
  t849 = extract<23:16>(v11151)
  t850 = extract<15:8>(v11151)
  t851 = extract<63:56>(v11159)
  t852 = extract<55:48>(v11159)
  t853 = extract<47:40>(v11159)
  t854 = extract<39:32>(v11159)
  t855 = extract<31:24>(v11159)
  t856 = extract<23:16>(v11159)
  t857 = extract<15:8>(v11159)
  t858 = extract<63:56>(v11191)
  t859 = extract<55:48>(v11191)
  t860 = extract<47:40>(v11191)
  t861 = extract<39:32>(v11191)
  t862 = extract<31:24>(v11191)
  t863 = extract<23:16>(v11191)
  t864 = extract<15:8>(v11191)
  t865 = extract<63:56>(v11189)
  t866 = extract<55:48>(v11189)
  t867 = extract<47:40>(v11189)
  t868 = extract<39:32>(v11189)
  t869 = extract<31:24>(v11189)
  t870 = extract<23:16>(v11189)
  t871 = extract<15:8>(v11189)
  t872 = extract<7:0>(v11337)
  t873 = (0x2 * extract<7:0>(v11337))
  t874 = (0x3 * extract<7:0>(v11337))
  t875 = (0x4 * extract<7:0>(v11337))
  t876 = (0x5 * extract<7:0>(v11337))
  t877 = (0x6 * extract<7:0>(v11337))
  t878 = (0x7 * extract<7:0>(v11337))
  t879 = (0x8 * extract<7:0>(v11337))
  t880 = (0x9 * extract<7:0>(v11337))
  t881 = (0xa * extract<7:0>(v11337))
  t882 = (0xb * extract<7:0>(v11337))
  t883 = (0xc * extract<7:0>(v11337))
  t884 = (0xd * extract<7:0>(v11337))
  t885 = (0xe * extract<7:0>(v11337))
  t886 = (0xf * extract<7:0>(v11337))
  t887 = (0x10 * extract<7:0>(v11337))
  t888 = (0x11 * extract<7:0>(v11337))
  t889 = (0x12 * extract<7:0>(v11337))
  t890 = (0x13 * extract<7:0>(v11337))
  t891 = (0x14 * extract<7:0>(v11337))
  t892 = (0x15 * extract<7:0>(v11337))
  t893 = (0x16 * extract<7:0>(v11337))
  t894 = (0x17 * extract<7:0>(v11337))
  t895 = (0x18 * extract<7:0>(v11337))
  t896 = (0x19 * extract<7:0>(v11337))
  t897 = (0x1a * extract<7:0>(v11337))
  t898 = (0x1b * extract<7:0>(v11337))
  t899 = (0x1c * extract<7:0>(v11337))
  t900 = (0x1d * extract<7:0>(v11337))
  t901 = (0x1e * extract<7:0>(v11337))
  t902 = (0x1f * extract<7:0>(v11337))
  t903 = (0x20 * extract<7:0>(v11337))
  t904 = (0x21 * extract<7:0>(v11337))
  t905 = (0x22 * extract<7:0>(v11337))
  t906 = (0x23 * extract<7:0>(v11337))
  t907 = (0x24 * extract<7:0>(v11337))
  t908 = (0x25 * extract<7:0>(v11337))
  t909 = (0x26 * extract<7:0>(v11337))
  t910 = (0x27 * extract<7:0>(v11337))
  t911 = (0x28 * extract<7:0>(v11337))
  t912 = (0x29 * extract<7:0>(v11337))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181b32: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418ca4ae: mov rbp, rsp
    rbp = v2770;

    // 0x1418ca4b8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1418ca4c4: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1418ca4d6: mov rax, rdx
    rax = v2792;

    // 0x1418ca4d9: and rax, rsi
    rax = t1;

    // 0x1418ca4dc: lea rcx, [rdx + 0xc]
    rcx = t2;

    // 0x1418ca4e0: and rcx, rsi
    rcx = t3;

    // 0x1418ca4e3: mov r9, rdx
    r9 = v2792;

    // 0x1418ca4e6: shr r9, 0x25
    r9 = t4;

    // 0x1418ca4f1: adc r9d, 0
    r9 = t5;

    // 0x1418ca4f5: shl r9, 0x25
    r9 = t6;

    // 0x1418ca4f9: or r9, rcx
    r9 = t7;

    // 0x1418ca50d: mov rdx, r13
    rdx = v2805;

    // 0x1418ca510: xor rdx, rax
    rdx = v2880;

    // 0x1418ca517: mov rcx, rdx
    rcx = v2891;

    // 0x1418ca51e: mov rsi, rdx
    rsi = v2891;

    // 0x1418ca528: sub rbx, r9
    rbx = t8;

    // 0x1418ca532: mov rdi, rsi
    rdi = v2935;

    // 0x1418ca53f: mov rdx, r13
    rdx = v2805;

    // 0x1418ca542: xor rdx, rax
    rdx = v2941;

    // 0x1418ca549: mov rcx, rdx
    rcx = v2952;

    // 0x1418ca550: mov rsi, rdx
    rsi = v2952;

    // 0x1418ca564: mov r8, rdi
    r8 = v2939;

    // 0x1418ca57e: mov rsi, r13
    rsi = v2805;

    // 0x1418ca581: xor rsi, rax
    rsi = v3010;

    // 0x1418ca588: mov rcx, rsi
    rcx = v3021;

    // 0x1418ca58f: mov rdi, rsi
    rdi = v3021;

    // 0x1418ca5b6: or rcx, rdx
    rcx = v3003;

    // 0x1418ca5c6: mov rsi, r13
    rsi = v2805;

    // 0x1418ca5c9: xor rsi, rdx
    rsi = v3104;

    // 0x1418ca5d0: mov rcx, rsi
    rcx = v3115;

    // 0x1418ca5d7: mov rdi, rsi
    rdi = v3115;

    // 0x1418ca5de: shr rdi, cl
    rdi = v3130;

    // 0x1418ca5f8: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1418ca611: mov r14, rcx
    r14 = v3189;

    // 0x1418ca622: imul rsi, rdx
    rsi = t9;

    // 0x1418ca626: mov ecx, esi
    rcx = t10;

    // 0x1418ca628: shr ecx, 0x12
    rcx = t11;

    // 0x1418ca630: lea edx, [rsi + rax]
    rdx = t12;

    // 0x1418ca638: and edx, edi
    rdx = t13;

    // 0x1418ca63c: adc cx, 0
    rcx = t14;

    // 0x1418ca640: dec ecx
    rcx = t15;

    // 0x1418ca642: shr ecx, 0xd
    rcx = t16;

    // 0x1418ca645: and ecx, 1
    rcx = t17;

    // 0x1418ca64f: mov r8d, esi
    r8 = t18;

    // 0x1418ca652: shr r8d, 0x1f
    r8 = t19;

    // 0x1418ca656: mov eax, r8d
    rax = t19;

    // 0x1418ca659: xor al, cl
    rax = t20;

    // 0x1418ca65b: and al, r8b
    rax = t21;

    // 0x1418ca65e: xor al, cl
    rax = t22;

    // 0x1418ca660: mov ecx, esi
    rcx = t23;

    // 0x1418ca66c: mov rdx, rcx
    rdx = v3327;

    // 0x1418ca66f: mov r15, rcx
    r15 = v3327;

    // 0x1418ca672: xor rdx, rdi
    rdx = t24;

    // 0x1418ca675: imul rdx, rdi
    rdx = t25;

    // 0x1418ca679: mov rcx, rdx
    rcx = v3342;

    // 0x1418ca67c: shr rcx, 0x3c
    rcx = t26;

    // 0x1418ca680: mov rsi, rdx
    rsi = v3342;

    // 0x1418ca683: shr rsi, 0x20
    rsi = t27;

    // 0x1418ca687: shr rsi, cl
    rsi = t28;

    // 0x1418ca68a: xor rsi, rdx
    rsi = t29;

    // 0x1418ca697: mov r11, r15
    r11 = v3333;

    // 0x1418ca69a: xor r11, r10
    r11 = t30;

    // 0x1418ca69d: imul r11, r10
    r11 = t31;

    // 0x1418ca6a1: mov rcx, r11
    rcx = v3389;

    // 0x1418ca6a4: shr rcx, 0x3c
    rcx = t32;

    // 0x1418ca6a8: mov rdx, r11
    rdx = v3389;

    // 0x1418ca6ab: shr rdx, 0x20
    rdx = t33;

    // 0x1418ca6af: shr rdx, cl
    rdx = t34;

    // 0x1418ca6b2: imul rsi, rdi
    rsi = t35;

    // 0x1418ca6b6: xor rdx, r11
    rdx = t36;

    // 0x1418ca6b9: imul rdx, r10
    rdx = t37;

    // 0x1418ca6bd: xor rsi, rdx
    rsi = t38;

    // 0x1418ca6ca: mov r10, r15
    r10 = v3333;

    // 0x1418ca6d1: xor r10, rdi
    r10 = t39;

    // 0x1418ca6d4: imul r10, rdi
    r10 = t40;

    // 0x1418ca6d8: mov rcx, r10
    rcx = v3462;

    // 0x1418ca6db: shr rcx, 0x3c
    rcx = t41;

    // 0x1418ca6df: mov r11, r10
    r11 = v3462;

    // 0x1418ca6e2: shr r11, 0x20
    r11 = t42;

    // 0x1418ca6e6: shr r11, cl
    r11 = t43;

    // 0x1418ca6f3: xor rcx, rsi
    rcx = t44;

    // 0x1418ca6f6: xor r11, r10
    r11 = t45;

    // 0x1418ca6f9: imul r11, rdi
    r11 = t46;

    // 0x1418ca6fd: xor r11, rdx
    r11 = t47;

    // 0x1418ca70a: xor rsi, r11
    rsi = t48;

    // 0x1418ca70d: or rsi, rcx
    rsi = t49;

    // 0x1418ca71a: mov r10, r15
    r10 = v3333;

    // 0x1418ca71d: xor r10, rdi
    r10 = t50;

    // 0x1418ca720: imul r10, rdi
    r10 = t51;

    // 0x1418ca724: mov rcx, r10
    rcx = v3545;

    // 0x1418ca727: shr rcx, 0x3c
    rcx = t52;

    // 0x1418ca72b: mov r11, r10
    r11 = v3545;

    // 0x1418ca72e: shr r11, 0x20
    r11 = t53;

    // 0x1418ca732: shr r11, cl
    r11 = t54;

    // 0x1418ca735: xor r11, r10
    r11 = t55;

    // 0x1418ca738: imul r11, rdi
    r11 = t56;

    // 0x1418ca73c: xor r11, rdx
    r11 = t57;

    // 0x1418ca749: xor rcx, r11
    rcx = t58;

    // 0x1418ca74c: or rcx, rsi
    rcx = t59;

    // 0x1418ca74f: not al
    rax = t60;

    // 0x1418ca751: setne cl
    rcx = t61;

    // 0x1418ca754: and cl, al
    rcx = t62;

    // 0x1418ca756: mov eax, r8d
    rax = t19;

    // 0x1418ca759: xor al, cl
    rax = t63;

    // 0x1418ca75b: and al, r8b
    rax = t64;

    // 0x1418ca75e: xor al, cl
    rax = t65;

    // 0x1418ca760: movzx eax, al
    rax = t66;

    // 0x1418ca767: or rax, r14
    rax = t67;

    // 0x1418ca76e: imul rbx, rax
    rbx = t68;

    // 0x1418ca772: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1418ca79b: sub rax, r9
    rax = t69;

    // 0x1418ca79e: lea rcx, [rbx + r9]
    rcx = t70;

    // 0x1418ca7a6: sub rax, rbx
    rax = t71;

    // 0x1418ca7a9: imul rax, rdx
    rax = v3745;

    // 0x1418ca7ad: mov rdx, rax
    rdx = v3753;

    // 0x1418ca7b4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418ca7bf: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418ca7c8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1418ca7dd: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1418ca7ec: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1418ca7fb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1418ca80a: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1418ca819: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1418ca837: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1418ca855: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1418ca861: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1418ca8d5: add r9, rdx
    r9 = v4108;

    // 0x1418ca8ed: mov rdi, r9
    rdi = v4116;

    // 0x1418caa26: mov rsi, r13
    rsi = v2805;

    // 0x1418caa2d: mov r8, r13
    r8 = v2805;

    // 0x1418caa41: mov r11, r14
    r11 = v4720;

    // 0x1418caa53: add r11, rax
    r11 = v4733;

    // 0x1418caa5d: mov r9, r13
    r9 = v4756;

    // 0x1418caa64: add r9, r11
    r9 = v4748;

    // 0x1418caaa5: mov r10, r9
    r10 = v4769;

    // 0x1418cab21: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x1418cab3b: mov rax, rdx
    rax = v4797;

    // 0x1418cab44: mov r8, qword ptr [rbp - 0x58]
    r8 = v4779;

    // 0x1418cabc1: mov r13, qword ptr [rbp - 0x38]
    r13 = v3679;

    // 0x1418cabd2: mov r8, qword ptr [rbp - 0x90]
    r8 = v3835;

    // 0x1418cabe6: mov rax, qword ptr [rbp - 8]
    rax = v3753;

    // 0x1418cabea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3732;

    // 0x1418cabfc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3709;

    // 0x1418cac00: imul r11, rdi
    r11 = v5373;

    // 0x1418cac08: mov rax, rsi
    rax = v5341;

    // 0x1418cac0e: imul rax, rdi
    rax = v5391;

    // 0x1418cac12: mov r11, rdi
    r11 = v5381;

    // 0x1418cac24: mov rdi, rdx
    rdi = v5387;

    // 0x1418cac34: mov rsi, rdi
    rsi = v5444;

    // 0x1418cac3b: or rcx, rsi
    rcx = v5411;

    // 0x1418cac5b: or rcx, rdx
    rcx = v5508;

    // 0x1418cac62: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1418cac66: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3333;

    // 0x1418cac6a: lea rax, [rsi + rcx]
    rax = v5535;

    // 0x1418cac78: and rax, rdx
    rax = t72;

    // 0x1418cac82: adc ecx, 0
    rcx = t73;

    // 0x1418cac85: shl rcx, 0x25
    rcx = t74;

    // 0x1418cac89: or rcx, rax
    rcx = t75;

    // 0x1418cac93: mov rax, r14
    rax = v5586;

    // 0x1418cac96: sub rax, rcx
    rax = t76;

    // 0x1418cac99: mov r10, qword ptr [rbp - 0x60]
    r10 = v3657;

    // 0x1418cac9d: imul rax, r10
    rax = t77;

    // 0x1418cacb1: sub rdi, rcx
    rdi = t78;

    // 0x1418cacb4: lea rdx, [rax + rcx]
    rdx = t79;

    // 0x1418cacb8: sub rdi, rax
    rdi = t80;

    // 0x1418cacc5: add rsi, rdi
    rsi = t81;

    // 0x1418cacc8: mov rax, qword ptr [rbp - 0xc0]
    rax = v3211;

    // 0x1418caccf: lea ecx, [rax*8]
    rcx = t82;

    // 0x1418cacd6: shr r15d, cl
    r15 = t83;

    // 0x1418cacd9: mov ecx, r15d
    rcx = t83;

    // 0x1418cacdc: mov r12, qword ptr [rbp - 0x18]
    r12 = v3926;

    // 0x1418cace0: and cl, r12b
    rcx = t84;

    // 0x1418cace3: add cl, cl
    rcx = t85;

    // 0x1418cace5: lea eax, [r15 + r12]
    rax = t86;

    // 0x1418cace9: mov ebx, eax
    rbx = t86;

    // 0x1418caceb: sub al, cl
    rax = t87;

    // 0x1418caced: imul rsi, r11
    rsi = v5641;

    // 0x1418cacf1: mov ecx, r15d
    rcx = t83;

    // 0x1418cacf4: and r15d, r12d
    r15 = t88;

    // 0x1418cacf7: mov edi, r12d
    rdi = t89;

    // 0x1418cacfa: and dil, 0x1f
    rdi = t90;

    // 0x1418cacfe: and bl, 0x1f
    rbx = t91;

    // 0x1418cad01: mov r8d, r12d
    r8 = t92;

    // 0x1418cad04: shr r8b, 5
    r8 = t93;

    // 0x1418cad08: shr cl, 5
    rcx = t94;

    // 0x1418cad0b: shr r15b, 4
    r15 = t95;

    // 0x1418cad12: adc cl, r8b
    rcx = t96;

    // 0x1418cad15: and al, 0x1f
    rax = t97;

    // 0x1418cad19: sbb cl, r15b
    rcx = t98;

    // 0x1418cad1c: shl cl, 5
    rcx = t99;

    // 0x1418cad1f: or cl, al
    rcx = t100;

    // 0x1418cad26: sub al, cl
    rax = t101;

    // 0x1418cad28: add al, 0x50
    rax = t102;

    // 0x1418cad2a: mul r11b
    rax = t103;

    // 0x1418cad2d: add al, cl
    rax = t104;

    // 0x1418cad32: movzx ecx, r12b
    rcx = t105;

    // 0x1418cad36: mov r8, qword ptr [rbp - 8]
    r8 = v3753;

    // 0x1418cad3a: mov r9, qword ptr [rbp - 0x10]
    r9 = v3732;

    // 0x1418cad42: mov edx, ecx
    rdx = t105;

    // 0x1418cad44: and edx, eax
    rdx = t106;

    // 0x1418cad46: add edx, edx
    rdx = t107;

    // 0x1418cad48: lea esi, [rax + rcx]
    rsi = t108;

    // 0x1418cad4b: mov edi, esi
    rdi = t108;

    // 0x1418cad4d: sub esi, edx
    rsi = t109;

    // 0x1418cad54: and edi, edx
    rdi = t110;

    // 0x1418cad5b: adc ax, 0
    rax = t111;

    // 0x1418cad5f: and esi, edx
    rsi = t112;

    // 0x1418cad68: sbb ax, 0
    rax = t113;

    // 0x1418cad6c: shl eax, 0x12
    rax = t114;

    // 0x1418cad6f: or eax, esi
    rax = t115;

    // 0x1418cad75: mov r9, qword ptr [rbp - 0x98]
    r9 = v2792;

    // 0x1418cad7c: lea rax, [r9 + 8]
    rax = t116;

    // 0x1418cad8a: and rax, rcx
    rax = t117;

    // 0x1418cad91: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2829;

    // 0x1418cad95: adc edx, 0
    rdx = t118;

    // 0x1418cad98: shl rdx, 0x25
    rdx = t119;

    // 0x1418cad9c: or rdx, rax
    rdx = t120;

    // 0x1418cad9f: mov rcx, r14
    rcx = v5586;

    // 0x1418cada2: sub rcx, rdx
    rcx = t121;

    // 0x1418cada5: imul rcx, r10
    rcx = t122;

    // 0x1418cadb0: mov rax, rdi
    rax = v6028;

    // 0x1418cadb3: sub rax, rdx
    rax = t123;

    // 0x1418cadb6: add rdx, rcx
    rdx = t124;

    // 0x1418cadbd: sub rax, rcx
    rax = t125;

    // 0x1418cadc0: imul rax, r11
    rax = v6059;

    // 0x1418cadc4: mov edx, dword ptr [rax + rdx]
    rdx = t115;

    // 0x1418cadc7: lea ecx, [rdx + 1]
    rcx = t126;

    // 0x1418cadca: and ecx, ebx
    rcx = t127;

    // 0x1418cadcc: shr edx, 0x12
    rdx = t128;

    // 0x1418cadd2: adc dx, 0
    rdx = t129;

    // 0x1418cadd6: shl edx, 0x12
    rdx = t130;

    // 0x1418cadd9: or edx, ecx
    rdx = t131;

    // 0x1418cadec: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3848;

    // 0x1418cadf3: mov rdx, r8
    rdx = v6144;

    // 0x1418cadf9: mov r11, rdi
    r11 = v6028;

    // 0x1418cae0c: sub r14, r9
    r14 = t132;

    // 0x1418cae0f: imul r14, r10
    r14 = t133;

    // 0x1418cae20: mov rdx, r8
    rdx = v6144;

    // 0x1418cae23: sub rdx, r9
    rdx = t134;

    // 0x1418cae26: add rdx, rcx
    rdx = t135;

    // 0x1418cae29: sub rdx, r14
    rdx = t136;

    // 0x1418cae36: add r15, rdx
    r15 = t137;

    // 0x1418cae46: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3835;

    // 0x1418cae60: movzx r9d, r12b
    r9 = t138;

    // 0x1418cae7e: mov r8, rcx
    r8 = v6285;

    // 0x1418cae8b: mov r11, r9
    r11 = v6272;

    // 0x1418cae8e: xor r11, r10
    r11 = t139;

    // 0x1418cae91: imul r11, r10
    r11 = t140;

    // 0x1418cae95: mov rcx, r11
    rcx = v6306;

    // 0x1418cae98: shr rcx, 0x3c
    rcx = t141;

    // 0x1418cae9c: mov rbx, r11
    rbx = v6306;

    // 0x1418cae9f: shr rbx, 0x20
    rbx = t142;

    // 0x1418caea3: shr rbx, cl
    rbx = t143;

    // 0x1418caead: xor rbx, r11
    rbx = t144;

    // 0x1418caeb0: imul rbx, r10
    rbx = t145;

    // 0x1418caebe: mov r10, r9
    r10 = v6272;

    // 0x1418caec1: xor r10, rdx
    r10 = t146;

    // 0x1418caec4: imul r10, rdx
    r10 = t147;

    // 0x1418caec8: mov rcx, r10
    rcx = v6376;

    // 0x1418caecb: shr rcx, 0x3c
    rcx = t148;

    // 0x1418caecf: mov r8, r10
    r8 = v6376;

    // 0x1418caed2: shr r8, 0x20
    r8 = t149;

    // 0x1418caed6: shr r8, cl
    r8 = t150;

    // 0x1418caed9: xor r8, r10
    r8 = t151;

    // 0x1418caee6: mov r12, r9
    r12 = v6272;

    // 0x1418caee9: xor r12, r11
    r12 = t152;

    // 0x1418caeec: imul r12, r11
    r12 = t153;

    // 0x1418caef0: mov rcx, r12
    rcx = v6423;

    // 0x1418caef3: shr rcx, 0x3c
    rcx = t154;

    // 0x1418caef7: mov r10, r12
    r10 = v6423;

    // 0x1418caefa: shr r10, 0x20
    r10 = t155;

    // 0x1418caefe: shr r10, cl
    r10 = t156;

    // 0x1418caf01: imul r8, rdx
    r8 = t157;

    // 0x1418caf05: xor r10, r12
    r10 = t158;

    // 0x1418caf08: imul r10, r11
    r10 = t159;

    // 0x1418caf0c: xor r10, rbx
    r10 = t160;

    // 0x1418caf19: mov r11, r9
    r11 = v6272;

    // 0x1418caf1c: xor r11, rdx
    r11 = t161;

    // 0x1418caf1f: imul r11, rdx
    r11 = t162;

    // 0x1418caf23: mov rcx, r11
    rcx = v6485;

    // 0x1418caf26: shr rcx, 0x3c
    rcx = t163;

    // 0x1418caf2a: mov r12, r11
    r12 = v6485;

    // 0x1418caf2d: shr r12, 0x20
    r12 = t164;

    // 0x1418caf31: shr r12, cl
    r12 = t165;

    // 0x1418caf3e: xor rcx, r10
    rcx = t166;

    // 0x1418caf41: xor r12, r11
    r12 = t167;

    // 0x1418caf44: imul r12, rdx
    r12 = t168;

    // 0x1418caf48: xor r12, rbx
    r12 = t169;

    // 0x1418caf55: xor r10, r12
    r10 = t170;

    // 0x1418caf58: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3709;

    // 0x1418caf5c: imul rdi, rdx
    rdi = v6168;

    // 0x1418caf60: add r14, qword ptr [rbp - 0x98]
    r14 = t171;

    // 0x1418caf67: imul r15, rdx
    r15 = v6225;

    // 0x1418caf6b: imul rsi, rdx
    rsi = v6262;

    // 0x1418caf73: xor r8, rbx
    r8 = t172;

    // 0x1418caf87: add r13, r8
    r13 = t173;

    // 0x1418caf90: or r10, rcx
    r10 = t174;

    // 0x1418caf93: sete dl
    rdx = t175;

    // 0x1418cafa0: xor r9, r10
    r9 = t176;

    // 0x1418cafa3: imul r9, r10
    r9 = t177;

    // 0x1418cafa7: mov rcx, r9
    rcx = v6647;

    // 0x1418cafaa: shr rcx, 0x3c
    rcx = t178;

    // 0x1418cafae: mov r12, r9
    r12 = v6647;

    // 0x1418cafb1: shr r12, 0x20
    r12 = t179;

    // 0x1418cafb5: shr r12, cl
    r12 = t180;

    // 0x1418cafb8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6117;

    // 0x1418cafbc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6040;

    // 0x1418cafc3: xor r12, r9
    r12 = t181;

    // 0x1418cafc6: imul r12, r10
    r12 = t182;

    // 0x1418cafca: xor r12, rbx
    r12 = t183;

    // 0x1418caff2: sete al
    rax = t184;

    // 0x1418caff5: and eax, edx
    rax = t185;

    // 0x1418caff7: mov r10, rax
    r10 = v6737;

    // 0x1418cb004: mov rax, rcx
    rax = v6730;

    // 0x1418cb007: mov r8, rcx
    r8 = v6730;

    // 0x1418cb00a: xor rax, rsi
    rax = v6746;

    // 0x1418cb011: mov rcx, rax
    rcx = v6759;

    // 0x1418cb018: mov rdx, rax
    rdx = v6759;

    // 0x1418cb02f: mov r9, r8
    r9 = v6750;

    // 0x1418cb032: xor r9, rdi
    r9 = v6795;

    // 0x1418cb039: mov rcx, r9
    rcx = v6806;

    // 0x1418cb040: mov rax, r9
    rax = v6806;

    // 0x1418cb062: mov rdi, r8
    rdi = v6750;

    // 0x1418cb065: mov r11, r8
    r11 = v6750;

    // 0x1418cb068: xor rdi, rsi
    rdi = v6857;

    // 0x1418cb06f: mov rcx, rdi
    rcx = v6870;

    // 0x1418cb076: mov r9, rdi
    r9 = v6870;

    // 0x1418cb0a4: mov r8, r10
    r8 = v6744;

    // 0x1418cb0a7: mov r12, r10
    r12 = v6744;

    // 0x1418cb0ae: imul r8, r13
    r8 = t186;

    // 0x1418cb0b4: or rsi, rcx
    rsi = v6901;

    // 0x1418cb0c4: mov r9, r11
    r9 = v6861;

    // 0x1418cb0cb: xor r9, rsi
    r9 = v6970;

    // 0x1418cb0d2: mov rcx, r9
    rcx = v6992;

    // 0x1418cb0d9: mov r10, r9
    r10 = v6992;

    // 0x1418cb100: mov rdi, rsi
    rdi = v7056;

    // 0x1418cb10d: mov r9, r11
    r9 = v6861;

    // 0x1418cb110: xor r9, rsi
    r9 = v7060;

    // 0x1418cb117: mov rcx, r9
    rcx = v7071;

    // 0x1418cb11e: mov r10, r9
    r10 = v7071;

    // 0x1418cb13f: mov rax, r10
    rax = v7129;

    // 0x1418cb142: sub rax, r8
    rax = t187;

    // 0x1418cb14f: add rcx, rax
    rcx = t188;

    // 0x1418cb152: mov r14, rcx
    r14 = v7159;

    // 0x1418cb15f: mov r11, qword ptr [rbp - 0x30]
    r11 = v3809;

    // 0x1418cb163: mov r9, r11
    r9 = v7171;

    // 0x1418cb16d: mov rcx, r9
    rcx = v7182;

    // 0x1418cb174: mov rdx, r9
    rdx = v7182;

    // 0x1418cb17b: shr rdx, cl
    rdx = v7197;

    // 0x1418cb188: mov r15, r11
    r15 = v7171;

    // 0x1418cb192: mov rcx, r15
    rcx = v7222;

    // 0x1418cb199: mov rax, r15
    rax = v7222;

    // 0x1418cb1cb: mov r9, r11
    r9 = v7171;

    // 0x1418cb1d5: mov rcx, r9
    rcx = v7300;

    // 0x1418cb1dc: mov r10, r9
    r10 = v7300;

    // 0x1418cb1fd: imul r14, rdi
    r14 = v7167;

    // 0x1418cb21a: mov r9, r11
    r9 = v7171;

    // 0x1418cb224: mov rcx, r9
    rcx = v7398;

    // 0x1418cb22b: mov r10, r9
    r10 = v7398;

    // 0x1418cb232: shr r10, cl
    r10 = v7413;

    // 0x1418cb235: mov rcx, qword ptr [rbp - 8]
    rcx = v6335;

    // 0x1418cb239: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6568;

    // 0x1418cb25e: mov rdi, rsi
    rdi = v7477;

    // 0x1418cb26b: mov r9, r11
    r9 = v7171;

    // 0x1418cb275: mov rcx, r9
    rcx = v7492;

    // 0x1418cb27c: mov r10, r9
    r10 = v7492;

    // 0x1418cb283: shr r10, cl
    r10 = v7507;

    // 0x1418cb288: mov r15, rdi
    r15 = v7521;

    // 0x1418cb2a0: lea r11, [r8 + r14]
    r11 = t189;

    // 0x1418cb2a4: mov rax, r10
    rax = v7552;

    // 0x1418cb2a7: sub rax, r11
    rax = t190;

    // 0x1418cb2b4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x1418cb2b8: xor rsi, rdx
    rsi = v7582;

    // 0x1418cb2bf: mov rcx, rsi
    rcx = v7593;

    // 0x1418cb2c6: mov rdi, rsi
    rdi = v7593;

    // 0x1418cb2da: add rbx, rax
    rbx = t191;

    // 0x1418cb2f3: add r11, rbx
    r11 = v7570;

    // 0x1418cb2f6: mov rax, r11
    rax = v7665;

    // 0x1418cb2f9: neg rax
    rax = t192;

    // 0x1418cb2fc: mov r13, rax
    r13 = v7675;

    // 0x1418cb2ff: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3644;

    // 0x1418cb303: imul r13, rcx
    r13 = t193;

    // 0x1418cb307: mov edx, r12d
    rdx = t185;

    // 0x1418cb30a: and edx, ecx
    rdx = t194;

    // 0x1418cb310: mov r14, qword ptr [rbp - 0x18]
    r14 = v6603;

    // 0x1418cb314: sub r14, r11
    r14 = t195;

    // 0x1418cb317: sub r14, r13
    r14 = t196;

    // 0x1418cb31a: imul r14, rdx
    r14 = t197;

    // 0x1418cb31e: mov rcx, rdi
    rcx = v7643;

    // 0x1418cb321: sub rcx, r11
    rcx = t198;

    // 0x1418cb324: sub rcx, r13
    rcx = t199;

    // 0x1418cb327: sub rcx, r14
    rcx = t200;

    // 0x1418cb338: add rdi, rcx
    rdi = t201;

    // 0x1418cb33b: imul rdi, qword ptr [rbp - 0x78]
    rdi = v7773;

    // 0x1418cb340: lea rcx, [r14 + r13]
    rcx = t202;

    // 0x1418cb34b: sub rax, rcx
    rax = t203;

    // 0x1418cb34e: sub rax, rdi
    rax = t204;

    // 0x1418cb35b: add r9, rax
    r9 = t205;

    // 0x1418cb368: mov r15, qword ptr [rbp - 0x58]
    r15 = v6717;

    // 0x1418cb36c: mov rax, r15
    rax = v7826;

    // 0x1418cb36f: xor rax, r10
    rax = v7824;

    // 0x1418cb376: mov rcx, rax
    rcx = v7837;

    // 0x1418cb37d: mov r14, rax
    r14 = v7837;

    // 0x1418cb394: mov rax, r15
    rax = v7826;

    // 0x1418cb397: xor rax, rsi
    rax = v7873;

    // 0x1418cb39e: mov rcx, rax
    rcx = v7884;

    // 0x1418cb3a5: mov rdx, rax
    rdx = v7884;

    // 0x1418cb3c7: mov rsi, r15
    rsi = v7826;

    // 0x1418cb3ca: xor rsi, rax
    rsi = v7935;

    // 0x1418cb3d1: mov rcx, rsi
    rcx = v7946;

    // 0x1418cb3d8: mov r10, rsi
    r10 = v7946;

    // 0x1418cb406: mov r12, qword ptr [rbp - 0x28]
    r12 = v3709;

    // 0x1418cb414: imul r9, rsi
    r9 = v7816;

    // 0x1418cb428: mov r10, r15
    r10 = v7826;

    // 0x1418cb42b: xor r10, rsi
    r10 = v8046;

    // 0x1418cb432: mov rcx, r10
    rcx = v8057;

    // 0x1418cb439: mov r14, r10
    r14 = v8057;

    // 0x1418cb463: mov r14, rsi
    r14 = v8128;

    // 0x1418cb470: mov r10, r15
    r10 = v7826;

    // 0x1418cb473: xor r10, rsi
    r10 = v8132;

    // 0x1418cb47a: mov rcx, r10
    rcx = v8143;

    // 0x1418cb481: mov r12, r10
    r12 = v8143;

    // 0x1418cb4a2: mov rax, r12
    rax = v8192;

    // 0x1418cb4a5: sub rax, r11
    rax = t206;

    // 0x1418cb4a8: sub rax, r13
    rax = t207;

    // 0x1418cb4ab: sub rax, qword ptr [rbp - 0x18]
    rax = t208;

    // 0x1418cb4af: sub rax, rdi
    rax = t209;

    // 0x1418cb4b2: sub rax, r9
    rax = t210;

    // 0x1418cb4bf: add rcx, rax
    rcx = t211;

    // 0x1418cb4c2: add r8, qword ptr [rbp - 0xb8]
    r8 = t212;

    // 0x1418cb4c9: add r8, qword ptr [rbp - 0xd0]
    r8 = t213;

    // 0x1418cb4d0: add r8, rbx
    r8 = v8270;

    // 0x1418cb4d3: add r8, qword ptr [rbp - 0xc8]
    r8 = t214;

    // 0x1418cb4da: add r8, rdi
    r8 = t215;

    // 0x1418cb4dd: add r8, r9
    r8 = t216;

    // 0x1418cb4ea: add rax, r8
    rax = t217;

    // 0x1418cb4f1: add rax, rcx
    rax = v8312;

    // 0x1418cb502: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3783;

    // 0x1418cb506: imul rax, rcx
    rax = t218;

    // 0x1418cb514: imul rdx, rcx
    rdx = t219;

    // 0x1418cb518: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3679;

    // 0x1418cb535: lea rsi, [r15 + rdx]
    rsi = v8353;

    // 0x1418cb539: add rcx, rdx
    rcx = v8353;

    // 0x1418cb53c: mov r12, qword ptr [rbp - 8]
    r12 = v8015;

    // 0x1418cb540: imul rsi, r12
    rsi = v8389;

    // 0x1418cb544: add rax, rsi
    rax = t220;

    // 0x1418cb547: sub rcx, rsi
    rcx = t221;

    // 0x1418cb54e: add rcx, rax
    rcx = v8405;

    // 0x1418cb562: mov r13, rdi
    r13 = v8357;

    // 0x1418cb56f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3796;

    // 0x1418cb576: imul rax, rcx
    rax = t222;

    // 0x1418cb57a: sub rax, rdx
    rax = t223;

    // 0x1418cb57d: mov r11, qword ptr [rbp - 0x48]
    r11 = v7100;

    // 0x1418cb581: mov rdi, r11
    rdi = v8471;

    // 0x1418cb584: or rdi, qword ptr [rbp - 0x20]
    rdi = t224;

    // 0x1418cb592: lea r8, [rax + rsi]
    r8 = t225;

    // 0x1418cb596: imul rdi, r8
    rdi = t226;

    // 0x1418cb5a4: imul r8, rcx
    r8 = t227;

    // 0x1418cb5a8: sub rsi, rdi
    rsi = t228;

    // 0x1418cb5ab: add r8, rsi
    r8 = t229;

    // 0x1418cb5ae: sub r8, rdx
    r8 = t230;

    // 0x1418cb5b1: mov r15, qword ptr [rbp - 0x30]
    r15 = v7521;

    // 0x1418cb5b9: lea r9, [rdi + r8]
    r9 = v8486;

    // 0x1418cb5bd: neg r9
    r9 = t231;

    // 0x1418cb5c0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3644;

    // 0x1418cb5c4: imul r9, rbx
    r9 = t232;

    // 0x1418cb5c8: mov r10, qword ptr [rbp - 0x10]
    r10 = v7694;

    // 0x1418cb5cc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3189;

    // 0x1418cb5d0: or r10, rcx
    r10 = t233;

    // 0x1418cb5d3: add rax, rsi
    rax = t234;

    // 0x1418cb5d6: sub rax, r8
    rax = v8553;

    // 0x1418cb5d9: sub rax, r9
    rax = t235;

    // 0x1418cb5dc: imul rax, r10
    rax = t236;

    // 0x1418cb5e0: add rsi, qword ptr [rbp - 0x88]
    rsi = t237;

    // 0x1418cb5e7: sub rsi, rdx
    rsi = t238;

    // 0x1418cb5ea: add rdi, rdx
    rdi = t239;

    // 0x1418cb5ed: sub rsi, r8
    rsi = v8589;

    // 0x1418cb5f0: add rdi, r8
    rdi = v8597;

    // 0x1418cb5f3: sub rsi, r9
    rsi = t240;

    // 0x1418cb5f6: add rdi, r9
    rdi = t241;

    // 0x1418cb5f9: sub rsi, rax
    rsi = t242;

    // 0x1418cb5fc: add rdi, rax
    rdi = t243;

    // 0x1418cb609: add rdx, rdi
    rdx = t244;

    // 0x1418cb610: mov rax, r14
    rax = v8174;

    // 0x1418cb613: or rax, r12
    rax = v8399;

    // 0x1418cb616: imul rsi, rax
    rsi = v8637;

    // 0x1418cb61a: mov r10, rax
    r10 = v8676;

    // 0x1418cb621: add rdx, rsi
    rdx = t245;

    // 0x1418cb63d: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2792;

    // 0x1418cb644: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5341;

    // 0x1418cb64b: sub rdx, rsi
    rdx = t246;

    // 0x1418cb64e: imul rdx, r12
    rdx = v8729;

    // 0x1418cb652: sub rax, rsi
    rax = t247;

    // 0x1418cb655: sub rax, rdx
    rax = t248;

    // 0x1418cb662: add r12, rax
    r12 = t249;

    // 0x1418cb669: add r12, rdx
    r12 = v8737;

    // 0x1418cb66c: add r12, rsi
    r12 = t250;

    // 0x1418cb66f: mov rdi, r11
    rdi = v8471;

    // 0x1418cb672: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3822;

    // 0x1418cb679: imul rdi, rdx
    rdi = v8789;

    // 0x1418cb687: imul r9, rdi
    r9 = t251;

    // 0x1418cb695: imul rdi, r8
    rdi = t252;

    // 0x1418cb699: add rdi, rdx
    rdi = t253;

    // 0x1418cb6a6: imul rax, rdx
    rax = t254;

    // 0x1418cb6aa: add rax, r9
    rax = t255;

    // 0x1418cb6b1: add rdi, rax
    rdi = v8807;

    // 0x1418cb6b4: sub r9, rax
    r9 = v8797;

    // 0x1418cb6b7: imul r8, rdx
    r8 = t256;

    // 0x1418cb6bb: add r8, r9
    r8 = t257;

    // 0x1418cb6cb: add rax, r9
    rax = t258;

    // 0x1418cb6ce: imul r9, rbx
    r9 = t259;

    // 0x1418cb6d2: add rdi, r9
    rdi = t260;

    // 0x1418cb6d5: sub r8, r9
    r8 = t261;

    // 0x1418cb6d8: imul r8, rcx
    r8 = v8890;

    // 0x1418cb6dc: add rdi, r8
    rdi = t262;

    // 0x1418cb6df: add r8, rdx
    r8 = t263;

    // 0x1418cb6e2: sub rax, r9
    rax = t264;

    // 0x1418cb6e5: sub rax, r8
    rax = t265;

    // 0x1418cb6f2: add r8, rax
    r8 = t266;

    // 0x1418cb6f5: imul r8, r10
    r8 = v8936;

    // 0x1418cb6f9: add r8, rdi
    r8 = t267;

    // 0x1418cb6fc: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6717;

    // 0x1418cb702: mov r14, qword ptr [rbp - 0x120]
    r14 = v3874;

    // 0x1418cb709: or eax, r14d
    rax = t268;

    // 0x1418cb70c: lea edi, [rdx + r14]
    rdi = t269;

    // 0x1418cb710: mov r13d, edi
    r13 = t269;

    // 0x1418cb71e: and r13d, eax
    r13 = t270;

    // 0x1418cb723: mov r9, rdx
    r9 = v8956;

    // 0x1418cb735: mov r10, r14
    r10 = v8960;

    // 0x1418cb738: shr r10, 0x1c
    r10 = t271;

    // 0x1418cb73c: lea eax, [r9 + r10]
    rax = t272;

    // 0x1418cb740: or r9d, r10d
    r9 = t273;

    // 0x1418cb748: seta bl
    rbx = t274;

    // 0x1418cb751: seta r11b
    r11 = t275;

    // 0x1418cb755: add eax, ebx
    rax = t276;

    // 0x1418cb757: mov ecx, eax
    rcx = t276;

    // 0x1418cb759: and ecx, esi
    rcx = t277;

    // 0x1418cb75b: sub eax, r9d
    rax = t278;

    // 0x1418cb75e: sub eax, r11d
    rax = t279;

    // 0x1418cb761: and esi, eax
    rsi = t280;

    // 0x1418cb763: shl rax, 0x1c
    rax = t281;

    // 0x1418cb767: or rdi, rax
    rdi = v9128;

    // 0x1418cb76e: shr r14, 0x38
    r14 = t282;

    // 0x1418cb775: or r13b, r14b
    r13 = t283;

    // 0x1418cb77b: seta al
    rax = t284;

    // 0x1418cb77e: add r10d, ebx
    r10 = t285;

    // 0x1418cb788: sete r10b
    r10 = t286;

    // 0x1418cb78c: and bl, r10b
    rbx = t287;

    // 0x1418cb78f: or bl, al
    rbx = t288;

    // 0x1418cb793: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x1418cb79a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8324;

    // 0x1418cb7a1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8425;

    // 0x1418cb7a9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8700;

    // 0x1418cb7bf: seta al
    rax = t289;

    // 0x1418cb7c2: add r9d, r11d
    r9 = t290;

    // 0x1418cb7c5: neg r9d
    r9 = t291;

    // 0x1418cb7cf: sete cl
    rcx = t292;

    // 0x1418cb7d2: add dl, r14b
    rdx = t283;

    // 0x1418cb7d5: add dl, bl
    rdx = t293;

    // 0x1418cb7d7: and r11b, cl
    r11 = t294;

    // 0x1418cb7da: or r11b, al
    r11 = t295;

    // 0x1418cb7dd: add r11b, r13b
    r11 = t296;

    // 0x1418cb7e0: sub dl, r11b
    rdx = t297;

    // 0x1418cb7ed: and rdi, rax
    rdi = t298;

    // 0x1418cb7f0: movzx eax, dl
    rax = t299;

    // 0x1418cb7f3: shl rax, 0x38
    rax = t300;

    // 0x1418cb7f7: or rdi, rax
    rdi = t301;

    // 0x1418cb804: imul rax, rdi
    rax = t302;

    // 0x1418cb808: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3861;

    // 0x1418cb80f: sub rdi, rcx
    rdi = t303;

    // 0x1418cb812: mov r15, qword ptr [rbp - 8]
    r15 = v8015;

    // 0x1418cb816: imul rdi, r15
    rdi = v9388;

    // 0x1418cb81a: sub rax, rcx
    rax = t304;

    // 0x1418cb81d: add rcx, rdi
    rcx = t305;

    // 0x1418cb820: sub rax, rdi
    rax = t306;

    // 0x1418cb823: mov r13, qword ptr [rbp - 0x50]
    r13 = v8174;

    // 0x1418cb82b: add rax, rcx
    rax = v9410;

    // 0x1418cb835: mov r14, qword ptr [rbp - 0x48]
    r14 = v7100;

    // 0x1418cb839: mov rcx, r14
    rcx = v9451;

    // 0x1418cb83c: mov r12, qword ptr [rbp - 0x60]
    r12 = v6861;

    // 0x1418cb86a: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x1418cb872: sub rdi, r12
    rdi = v9463;

    // 0x1418cb875: add rsi, rdi
    rsi = v9481;

    // 0x1418cb878: mov r11, qword ptr [rbp - 0x30]
    r11 = v7521;

    // 0x1418cb880: sub rdi, rsi
    rdi = v9481;

    // 0x1418cb88a: add rax, rdi
    rax = v9503;

    // 0x1418cb88d: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3644;

    // 0x1418cb895: sub rdi, rax
    rdi = v9503;

    // 0x1418cb898: add rdx, rdi
    rdx = v9536;

    // 0x1418cb89b: mov r10, qword ptr [rbp - 0x78]
    r10 = v3189;

    // 0x1418cb8a3: sub rdi, rdx
    rdi = v9536;

    // 0x1418cb8b0: mov r9, qword ptr [rbp - 0x108]
    r9 = v5300;

    // 0x1418cb8bb: add r9, rdi
    r9 = v9568;

    // 0x1418cb8be: add r8, rdi
    r8 = v9570;

    // 0x1418cb8c1: add rcx, r12
    rcx = v9455;

    // 0x1418cb8c4: add rcx, rsi
    rcx = v9499;

    // 0x1418cb8c7: add rcx, rax
    rcx = v9532;

    // 0x1418cb8ca: add rcx, rdx
    rcx = v9554;

    // 0x1418cb8cd: imul r9, r15
    r9 = v9574;

    // 0x1418cb8d4: add rcx, r9
    rcx = v9622;

    // 0x1418cb8db: add rcx, r8
    rcx = v9634;

    // 0x1418cb8de: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x1418cb8ed: mov rdx, r14
    rdx = v9451;

    // 0x1418cb8f0: mov r8, r14
    r8 = v9451;

    // 0x1418cb8f3: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3887;

    // 0x1418cb91a: add rdx, rdi
    rdx = v9671;

    // 0x1418cb92b: add rsi, rcx
    rsi = v9679;

    // 0x1418cb932: mov r9, r11
    r9 = v9497;

    // 0x1418cb935: add rdx, rsi
    rdx = v9711;

    // 0x1418cb938: sub rcx, rsi
    rcx = v9679;

    // 0x1418cb93b: mov rsi, rdi
    rsi = v9671;

    // 0x1418cb942: mov rax, rcx
    rax = v9725;

    // 0x1418cb949: mov r14, rbx
    r14 = v9530;

    // 0x1418cb94c: add rdx, rax
    rdx = v9741;

    // 0x1418cb94f: add rsi, rcx
    rsi = v9725;

    // 0x1418cb952: sub rsi, rax
    rsi = v9755;

    // 0x1418cb955: sub rcx, rax
    rcx = v9725;

    // 0x1418cb95c: mov r15, r10
    r15 = v9552;

    // 0x1418cb95f: add rdx, rsi
    rdx = v9779;

    // 0x1418cb962: sub rcx, rsi
    rcx = v9771;

    // 0x1418cb965: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8676;

    // 0x1418cb96d: add rcx, rdx
    rcx = v9785;

    // 0x1418cb970: mov rbx, r12
    rbx = v9654;

    // 0x1418cb989: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3900;

    // 0x1418cb990: sub rax, rdx
    rax = t307;

    // 0x1418cb99d: add rcx, rax
    rcx = t308;

    // 0x1418cb9a0: imul rcx, rdi
    rcx = v9849;

    // 0x1418cb9a4: add rcx, rdx
    rcx = t309;

    // 0x1418cb9b9: mov r11, qword ptr [rbp - 0x140]
    r11 = v3913;

    // 0x1418cb9c4: mov r12, qword ptr [rbp - 0x20]
    r12 = v6744;

    // 0x1418cb9c8: mov rdi, r12
    rdi = v9888;

    // 0x1418cb9eb: add rdi, rax
    rdi = v9884;

    // 0x1418cb9fc: add rcx, rsi
    rcx = v9898;

    // 0x1418cb9ff: mov rax, r8
    rax = v9669;

    // 0x1418cba14: sub rsi, rax
    rsi = v9898;

    // 0x1418cba17: add r8, rsi
    r8 = v9942;

    // 0x1418cba1e: sub rcx, rax
    rcx = v9922;

    // 0x1418cba21: sub rcx, r8
    rcx = v9962;

    // 0x1418cba44: add rax, rdi
    rax = v9908;

    // 0x1418cba47: sub rsi, r8
    rsi = v9942;

    // 0x1418cba4a: add rax, r8
    rax = v9958;

    // 0x1418cba4d: add rdx, rsi
    rdx = v10002;

    // 0x1418cba50: add r9, rsi
    r9 = v10002;

    // 0x1418cba53: add r10, rsi
    r10 = v10002;

    // 0x1418cba5a: sub rdx, rsi
    rdx = v10018;

    // 0x1418cba5d: sub rcx, rsi
    rcx = v9970;

    // 0x1418cba60: sub r9, rsi
    r9 = v10026;

    // 0x1418cba63: sub r10, rsi
    r10 = v10034;

    // 0x1418cba66: add rax, rsi
    rax = v10042;

    // 0x1418cba6e: sub rcx, rdx
    rcx = v10054;

    // 0x1418cba71: sub r9, rdx
    r9 = v10062;

    // 0x1418cba74: sub r10, rdx
    r10 = v10070;

    // 0x1418cba77: add rax, rdx
    rax = v10086;

    // 0x1418cba7e: sub r9, rcx
    r9 = v10098;

    // 0x1418cba81: sub r10, rcx
    r10 = v10106;

    // 0x1418cba84: add rax, rcx
    rax = v10122;

    // 0x1418cba8c: sub r10, r9
    r10 = v10134;

    // 0x1418cba8f: add rax, r9
    rax = v10150;

    // 0x1418cba96: add rax, r10
    rax = v10170;

    // 0x1418cbaaa: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6117;

    // 0x1418cbaae: imul rcx, rsi
    rcx = t310;

    // 0x1418cbabc: imul rdx, rsi
    rdx = t311;

    // 0x1418cbac0: imul rsi, r12
    rsi = t312;

    // 0x1418cbace: imul rax, rsi
    rax = t313;

    // 0x1418cbad2: add rax, rcx
    rax = t314;

    // 0x1418cbadf: imul rcx, rsi
    rcx = t315;

    // 0x1418cbae3: add rcx, rdx
    rcx = t316;

    // 0x1418cbaf0: mov r8, qword ptr [rbp - 0x148]
    r8 = v3172;

    // 0x1418cbaf7: imul rdx, r8
    rdx = t317;

    // 0x1418cbb05: imul rsi, r8
    rsi = t318;

    // 0x1418cbb13: imul rdi, r8
    rdi = t319;

    // 0x1418cbb21: add r8, qword ptr [rbp - 0x100]
    r8 = t320;

    // 0x1418cbb28: mov r9, r12
    r9 = v9888;

    // 0x1418cbb2b: imul r9, r8
    r9 = t321;

    // 0x1418cbb2f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7129;

    // 0x1418cbb36: sub r10, r9
    r10 = t322;

    // 0x1418cbb43: add r15, r10
    r15 = t323;

    // 0x1418cbb46: mov r14, qword ptr [rbp - 0x48]
    r14 = v7100;

    // 0x1418cbb4a: imul r15, r14
    r15 = v10287;

    // 0x1418cbb5c: imul r13, r12
    r13 = t324;

    // 0x1418cbb6a: add r10, r13
    r10 = t325;

    // 0x1418cbb6d: imul r10, r14
    r10 = v10320;

    // 0x1418cbb75: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3211;

    // 0x1418cbb7c: add r10, rcx
    r10 = t326;

    // 0x1418cbb7f: imul r14, r10
    r14 = v10345;

    // 0x1418cbb83: add rdx, rcx
    rdx = t327;

    // 0x1418cbb86: sub rdx, r14
    rdx = t328;

    // 0x1418cbb8e: lea r11, [r14 + rdx]
    r11 = v10353;

    // 0x1418cbb92: add rax, r11
    rax = t329;

    // 0x1418cbb95: sub r10, r11
    r10 = t330;

    // 0x1418cbb98: add rsi, rcx
    rsi = t331;

    // 0x1418cbb9b: add rdi, rcx
    rdi = t332;

    // 0x1418cbba8: mov r12, qword ptr [rbp - 0x60]
    r12 = v6861;

    // 0x1418cbbb0: add r12, rcx
    r12 = v10231;

    // 0x1418cbbb3: add r11, rcx
    r11 = v10231;

    // 0x1418cbbb6: sub rsi, r14
    rsi = t333;

    // 0x1418cbbb9: sub rdi, r14
    rdi = t334;

    // 0x1418cbbbc: sub r12, r14
    r12 = t335;

    // 0x1418cbbbf: sub r11, r14
    r11 = t336;

    // 0x1418cbbc2: sub rsi, rdx
    rsi = v10435;

    // 0x1418cbbc5: sub rdi, rdx
    rdi = v10443;

    // 0x1418cbbc8: sub r12, rdx
    r12 = v10451;

    // 0x1418cbbcb: sub r11, rdx
    r11 = v10459;

    // 0x1418cbbce: mov r14, qword ptr [rbp - 0x70]
    r14 = v3644;

    // 0x1418cbbd2: imul rsi, r14
    rsi = t337;

    // 0x1418cbbd6: add rax, rsi
    rax = t338;

    // 0x1418cbbd9: sub rdi, rsi
    rdi = t339;

    // 0x1418cbbdc: sub r10, rsi
    r10 = t340;

    // 0x1418cbbdf: sub r12, rsi
    r12 = t341;

    // 0x1418cbbe2: sub r11, rsi
    r11 = t342;

    // 0x1418cbbe5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7694;

    // 0x1418cbbe9: imul rdi, rsi
    rdi = t343;

    // 0x1418cbbed: add rax, rdi
    rax = t344;

    // 0x1418cbbf0: sub r10, rdi
    r10 = t345;

    // 0x1418cbbf3: sub r12, rdi
    r12 = t346;

    // 0x1418cbbf6: sub r11, rdi
    r11 = t347;

    // 0x1418cbbf9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3189;

    // 0x1418cbbfd: imul r10, rdi
    r10 = v10559;

    // 0x1418cbc01: add rax, r10
    rax = t348;

    // 0x1418cbc04: sub r12, r10
    r12 = t349;

    // 0x1418cbc07: sub r11, r10
    r11 = t350;

    // 0x1418cbc0a: imul r12, qword ptr [rbp - 8]
    r12 = v10597;

    // 0x1418cbc0f: add rax, r12
    rax = t351;

    // 0x1418cbc12: sub r11, r12
    r11 = t352;

    // 0x1418cbc15: mov r15, qword ptr [rbp - 0x50]
    r15 = v8174;

    // 0x1418cbc1d: add r11, rax
    r11 = v10617;

    // 0x1418cbc27: mov r10, qword ptr [rbp - 0x40]
    r10 = v10297;

    // 0x1418cbc2b: lea rax, [r9 + r10]
    rax = t353;

    // 0x1418cbc2f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7552;

    // 0x1418cbc36: sub rdx, rax
    rdx = t354;

    // 0x1418cbc43: add rcx, rdx
    rcx = t355;

    // 0x1418cbc46: mov r11, qword ptr [rbp - 0x30]
    r11 = v7521;

    // 0x1418cbc4e: add rax, rcx
    rax = v10660;

    // 0x1418cbc51: sub r8, rax
    r8 = t356;

    // 0x1418cbc54: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7643;

    // 0x1418cbc5b: sub rdx, rax
    rdx = t357;

    // 0x1418cbc5e: mov r12, qword ptr [rbp - 0xd8]
    r12 = v8192;

    // 0x1418cbc65: sub r12, rax
    r12 = t358;

    // 0x1418cbc68: neg rax
    rax = t359;

    // 0x1418cbc6b: imul rax, r14
    rax = t360;

    // 0x1418cbc6f: sub r8, rax
    r8 = t361;

    // 0x1418cbc72: imul r8, rsi
    r8 = t362;

    // 0x1418cbc76: sub rdx, rax
    rdx = t363;

    // 0x1418cbc79: sub rdx, r8
    rdx = t364;

    // 0x1418cbc7c: mov rsi, rdx
    rsi = v10756;

    // 0x1418cbc89: add rdx, rsi
    rdx = t365;

    // 0x1418cbc8c: imul rdx, rdi
    rdx = v10768;

    // 0x1418cbc90: sub r12, rax
    r12 = t366;

    // 0x1418cbc93: sub r12, r8
    r12 = t367;

    // 0x1418cbc96: sub r12, rdx
    r12 = t368;

    // 0x1418cbca3: add rsi, r12
    rsi = t369;

    // 0x1418cbca6: add r9, qword ptr [rbp - 0xb8]
    r9 = t370;

    // 0x1418cbcad: add r9, r10
    r9 = t371;

    // 0x1418cbcb0: add r9, rcx
    r9 = v10822;

    // 0x1418cbcb3: add r9, rax
    r9 = t372;

    // 0x1418cbcb6: add r9, r8
    r9 = t373;

    // 0x1418cbcb9: add r9, rdx
    r9 = t374;

    // 0x1418cbcc6: add rax, r9
    rax = t375;

    // 0x1418cbccd: add rax, rsi
    rax = v10864;

    // 0x1418cbcd0: mov r12, rbx
    r12 = v9815;

    // 0x1418cbcda: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10328;

    // 0x1418cbcde: sub r13, rbx
    r13 = t376;

    // 0x1418cbceb: add rcx, r13
    rcx = t377;

    // 0x1418cbcf2: sub r13, rcx
    r13 = v10899;

    // 0x1418cbcf5: mov rdx, r13
    rdx = v10921;

    // 0x1418cbcf8: imul rdx, r14
    rdx = t378;

    // 0x1418cbcfc: mov rax, qword ptr [rbp - 0x20]
    rax = v6744;

    // 0x1418cbd0a: imul rax, rsi
    rax = t379;

    // 0x1418cbd0e: sub r13, rdx
    r13 = t380;

    // 0x1418cbd11: add rsi, r13
    rsi = t381;

    // 0x1418cbd14: imul rsi, qword ptr [rbp - 0x10]
    rsi = t382;

    // 0x1418cbd19: sub r13, rsi
    r13 = t383;

    // 0x1418cbd26: add r8, r13
    r8 = t384;

    // 0x1418cbd29: imul r8, rdi
    r8 = v10973;

    // 0x1418cbd2d: sub r13, r8
    r13 = t385;

    // 0x1418cbd30: mov r10, r8
    r10 = v10981;

    // 0x1418cbd3d: add rdi, r13
    rdi = t386;

    // 0x1418cbd40: imul rdi, qword ptr [rbp - 8]
    rdi = v10997;

    // 0x1418cbd45: sub r13, rdi
    r13 = t387;

    // 0x1418cbd52: add r8, r13
    r8 = t388;

    // 0x1418cbd59: add rax, qword ptr [rbp - 0xb0]
    rax = t389;

    // 0x1418cbd60: add rax, rbx
    rax = t390;

    // 0x1418cbd63: add rax, rcx
    rax = v11039;

    // 0x1418cbd66: add rax, rdx
    rax = t391;

    // 0x1418cbd69: add rax, rsi
    rax = t392;

    // 0x1418cbd6c: add rax, r10
    rax = t393;

    // 0x1418cbd6f: add rax, rdi
    rax = t394;

    // 0x1418cbd72: add rax, r8
    rax = v11079;

    // 0x1418cbd7f: add rcx, rax
    rcx = t395;

    // 0x1418cbd82: add rcx, qword ptr [rbp - 0x28]
    rcx = t396;

    // 0x1418cbd8d: pop rbp
    rbp = v2057;

    // 0x1403f78d7: mov rsp, r12
    rsp = v10884;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9230;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9243;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8779;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8948;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9432;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9646;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9807;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9861;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10174;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10639;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11145;

    // 0x14014ff7b: mov rax, rcx
    rax = v11139;

    // 0x14014ff88: mov r10, rsi
    r10 = v11273;

    // 0x14014ff8b: imul r10, r8
    r10 = t397;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11281;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t398;

    // 0x14014ff96: mov rcx, r10
    rcx = v11281;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t399;

    // 0x14014ff9d: shr rbx, cl
    rbx = t400;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11195;

    // 0x14014ffa3: xor rbx, r10
    rbx = t401;

    // 0x14014ffa6: imul rbx, r8
    rbx = t402;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t403;

    // 0x14014ffad: shl rax, 0x30
    rax = t404;

    // 0x14014ffb1: or rax, r9
    rax = t405;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t406;

    // 0x14014ffc9: neg rcx
    rcx = t407;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t408;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t409;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t410;

    // 0x14014fff8: imul rdx, rbx
    rdx = t411;

    // 0x140150003: sub r9, rdx
    r9 = t412;

    // 0x140150006: mov rdx, rax
    rdx = v11337;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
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
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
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
    *(uint8_t*)0x7fff001fee97 = t427;
    *(uint8_t*)0x7fff001fee96 = t428;
    *(uint8_t*)0x7fff001fee95 = t429;
    *(uint8_t*)0x7fff001fee94 = t430;
    *(uint8_t*)0x7fff001fee93 = t431;
    *(uint8_t*)0x7fff001fee92 = t432;
    *(uint8_t*)0x7fff001fee91 = t433;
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
    *(uint8_t*)0x7fff001feecf = t434;
    *(uint8_t*)0x7fff001feece = t435;
    *(uint8_t*)0x7fff001feecd = t436;
    *(uint8_t*)0x7fff001feecc = t437;
    *(uint8_t*)0x7fff001feecb = t438;
    *(uint8_t*)0x7fff001feeca = t439;
    *(uint8_t*)0x7fff001feec9 = t440;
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
    *(uint8_t*)0x7fff001fee27 = t441;
    *(uint8_t*)0x7fff001fee26 = t442;
    *(uint8_t*)0x7fff001fee25 = t443;
    *(uint8_t*)0x7fff001fee24 = t444;
    *(uint8_t*)0x7fff001fee23 = t445;
    *(uint8_t*)0x7fff001fee22 = t446;
    *(uint8_t*)0x7fff001fee21 = t447;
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
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t455;
    *(uint8_t*)0x7fff001fef3e = t456;
    *(uint8_t*)0x7fff001fef3d = t457;
    *(uint8_t*)0x7fff001fef3c = t458;
    *(uint8_t*)0x7fff001fef3b = t459;
    *(uint8_t*)0x7fff001fef3a = t460;
    *(uint8_t*)0x7fff001fef39 = t461;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t462;
    *(uint8_t*)0x7fff001fef46 = t463;
    *(uint8_t*)0x7fff001fef45 = t464;
    *(uint8_t*)0x7fff001fef44 = t465;
    *(uint8_t*)0x7fff001fef43 = t466;
    *(uint8_t*)0x7fff001fef42 = t467;
    *(uint8_t*)0x7fff001fef41 = t468;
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
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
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
    *(uint8_t*)0x7fff001fef97 = t476;
    *(uint8_t*)0x7fff001fef96 = t477;
    *(uint8_t*)0x7fff001fef95 = t478;
    *(uint8_t*)0x7fff001fef94 = t479;
    *(uint8_t*)0x7fff001fef93 = t480;
    *(uint8_t*)0x7fff001fef92 = t481;
    *(uint8_t*)0x7fff001fef91 = t482;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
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
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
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

    // 0x1403adf46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181b43: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181b54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418ca4ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t469;
    *(uint8_t*)0x7fff001fee36 = t470;
    *(uint8_t*)0x7fff001fee35 = t471;
    *(uint8_t*)0x7fff001fee34 = t472;
    *(uint8_t*)0x7fff001fee33 = t473;
    *(uint8_t*)0x7fff001fee32 = t474;
    *(uint8_t*)0x7fff001fee31 = t475;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418ca4bd: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t497;
    *(uint8_t*)0x7fff001fed9e = t498;
    *(uint8_t*)0x7fff001fed9d = t499;
    *(uint8_t*)0x7fff001fed9c = t500;
    *(uint8_t*)0x7fff001fed9b = t501;
    *(uint8_t*)0x7fff001fed9a = t502;
    *(uint8_t*)0x7fff001fed99 = t503;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1418ca4ea: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v2829;

    // 0x1418ca4ee: cmp rcx, rax
    *(bytes<0>*)<sym> = t511;

    // 0x1418ca4f1: adc r9d, 0
    *(bytes<0>*)<sym> = t512;

    // 0x1418ca5a3: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v2999;

    // 0x1418ca5f5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ca600: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v3172;

    // 0x1418ca614: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3189;

    // 0x1418ca626: mov ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1418ca628: shr ecx, 0x12
    *(bytes<0>*)<sym> = t521;

    // 0x1418ca630: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t522;

    // 0x1418ca638: and edx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x1418ca63a: cmp edx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1418ca640: dec ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1418ca642: shr ecx, 0xd
    *(bytes<0>*)<sym> = t526;

    // 0x1418ca645: and ecx, 1
    *(bytes<0>*)<sym> = t527;

    // 0x1418ca648: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t528;
    *(uint8_t*)0x7fff001fed76 = t529;
    *(uint8_t*)0x7fff001fed75 = t530;
    *(uint8_t*)0x7fff001fed74 = t531;
    *(uint8_t*)0x7fff001fed73 = t532;
    *(uint8_t*)0x7fff001fed72 = t533;
    *(uint8_t*)0x7fff001fed71 = t534;
    *(uint64_t*)0x7fff001fed70 = v3211;

    // 0x1418ca64f: mov r8d, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1418ca652: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t535;

    // 0x1418ca660: mov ecx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1418ca6cd: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t532;
    *(uint8_t*)0x7fff001fedea = t533;
    *(uint8_t*)0x7fff001fede9 = t534;
    *(uint64_t*)0x7fff001fede8 = v3333;

    // 0x1418ca760: movzx eax, al
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x1418ca763: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v3644;

    // 0x1418ca76a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t549;
    *(uint8_t*)0x7fff001fedd6 = t550;
    *(uint8_t*)0x7fff001fedd5 = t551;
    *(uint8_t*)0x7fff001fedd4 = t552;
    *(uint8_t*)0x7fff001fedd3 = t553;
    *(uint8_t*)0x7fff001fedd2 = t554;
    *(uint8_t*)0x7fff001fedd1 = t555;
    *(uint64_t*)0x7fff001fedd0 = v3657;

    // 0x1418ca77a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3679;

    // 0x1418ca78a: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa58d0efd58a12ce;

    // 0x1418ca790: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3709;

    // 0x1418ca7a2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t556;
    *(uint8_t*)0x7fff001fee26 = t557;
    *(uint8_t*)0x7fff001fee25 = t558;
    *(uint8_t*)0x7fff001fee24 = t559;
    *(uint8_t*)0x7fff001fee23 = t560;
    *(uint8_t*)0x7fff001fee22 = t561;
    *(uint8_t*)0x7fff001fee21 = t562;
    *(uint64_t*)0x7fff001fee20 = v3732;

    // 0x1418ca7b0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t563;
    *(uint8_t*)0x7fff001fee2e = t564;
    *(uint8_t*)0x7fff001fee2d = t565;
    *(uint8_t*)0x7fff001fee2c = t566;
    *(uint8_t*)0x7fff001fee2b = t567;
    *(uint8_t*)0x7fff001fee2a = t568;
    *(uint8_t*)0x7fff001fee29 = t569;
    *(uint64_t*)0x7fff001fee28 = v3753;

    // 0x1418ca7b8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0xb7;
    *(uint8_t*)0x7fff001fed7d = 0x21;
    *(uint8_t*)0x7fff001fed7c = 0x55;
    *(uint8_t*)0x7fff001fed7b = 0x68;
    *(uint8_t*)0x7fff001fed7a = 0x50;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3770;

    // 0x1418ca7c4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t570;
    *(uint8_t*)0x7fff001fedb6 = t571;
    *(uint8_t*)0x7fff001fedb5 = t572;
    *(uint8_t*)0x7fff001fedb4 = t573;
    *(uint8_t*)0x7fff001fedb3 = t574;
    *(uint8_t*)0x7fff001fedb2 = t575;
    *(uint8_t*)0x7fff001fedb1 = t576;
    *(uint64_t*)0x7fff001fedb0 = v3783;

    // 0x1418ca7cd: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t577;
    *(uint8_t*)0x7fff001fed26 = t578;
    *(uint8_t*)0x7fff001fed25 = t579;
    *(uint8_t*)0x7fff001fed24 = t580;
    *(uint8_t*)0x7fff001fed23 = t581;
    *(uint8_t*)0x7fff001fed22 = t582;
    *(uint8_t*)0x7fff001fed21 = t583;
    *(uint64_t*)0x7fff001fed20 = v3796;

    // 0x1418ca7d9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3809;

    // 0x1418ca7e5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t584;
    *(uint8_t*)0x7fff001fed1e = t585;
    *(uint8_t*)0x7fff001fed1d = t586;
    *(uint8_t*)0x7fff001fed1c = t587;
    *(uint8_t*)0x7fff001fed1b = t588;
    *(uint8_t*)0x7fff001fed1a = t589;
    *(uint8_t*)0x7fff001fed19 = t590;
    *(uint64_t*)0x7fff001fed18 = v3822;

    // 0x1418ca7f4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3835;

    // 0x1418ca803: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3848;

    // 0x1418ca812: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t591;
    *(uint8_t*)0x7fff001fed0e = t592;
    *(uint8_t*)0x7fff001fed0d = t593;
    *(uint8_t*)0x7fff001fed0c = t594;
    *(uint8_t*)0x7fff001fed0b = t595;
    *(uint8_t*)0x7fff001fed0a = t596;
    *(uint8_t*)0x7fff001fed09 = t597;
    *(uint64_t*)0x7fff001fed08 = v3861;

    // 0x1418ca821: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t598;
    *(uint8_t*)0x7fff001fed16 = t599;
    *(uint8_t*)0x7fff001fed15 = t600;
    *(uint8_t*)0x7fff001fed14 = t601;
    *(uint8_t*)0x7fff001fed13 = t602;
    *(uint8_t*)0x7fff001fed12 = t603;
    *(uint8_t*)0x7fff001fed11 = t604;
    *(uint64_t*)0x7fff001fed10 = v3874;

    // 0x1418ca830: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3887;

    // 0x1418ca83f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t605;
    *(uint8_t*)0x7fff001fecfe = t606;
    *(uint8_t*)0x7fff001fecfd = t607;
    *(uint8_t*)0x7fff001fecfc = t608;
    *(uint8_t*)0x7fff001fecfb = t609;
    *(uint8_t*)0x7fff001fecfa = t610;
    *(uint8_t*)0x7fff001fecf9 = t611;
    *(uint64_t*)0x7fff001fecf8 = v3900;

    // 0x1418ca84e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3913;

    // 0x1418ca85d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t612;
    *(uint8_t*)0x7fff001fee1e = t613;
    *(uint8_t*)0x7fff001fee1d = t614;
    *(uint8_t*)0x7fff001fee1c = t615;
    *(uint8_t*)0x7fff001fee1b = t616;
    *(uint8_t*)0x7fff001fee1a = t617;
    *(uint8_t*)0x7fff001fee19 = t618;
    *(uint64_t*)0x7fff001fee18 = v3926;

    // 0x1418ca869: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t619;
    *(uint8_t*)0x7fff001fedae = t620;
    *(uint8_t*)0x7fff001fedad = t621;
    *(uint8_t*)0x7fff001fedac = t622;
    *(uint8_t*)0x7fff001fedab = t623;
    *(uint8_t*)0x7fff001fedaa = t624;
    *(uint8_t*)0x7fff001feda9 = t625;
    *(uint64_t*)0x7fff001feda8 = v3939;

    // 0x1418ca8ac: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ca8b2: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ca8f4: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ca954: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xfffd4054;

    // 0x1418ca95b: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfffdb8aa;

    // 0x1418ca997: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xf;

    // 0x1418ca9a1: cmp eax, edi
    *(bytes<0>*)<sym> = 0x2;

    // 0x1418ca9ee: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x15ec6;

    // 0x1418caa0e: cmp eax, edx
    *(bytes<0>*)<sym> = 0x20000;

    // 0x1418caa13: cmp esi, eax
    *(bytes<0>*)<sym> = 0x21;

    // 0x1418caa29: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1418caa4f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4733;

    // 0x1418caa74: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4779;

    // 0x1418caab9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418caabe: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1418caac8: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418caaf4: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cab05: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cab48: cmp qword ptr [rbp - 0x68], r8
    *(bytes<0>*)<sym> = v4733;

    // 0x1418cab54: cmp r8, rdx
    *(bytes<0>*)<sym> = v5113;

    // 0x1418cab70: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cab7b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cabb0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0xf1;
    *(uint8_t*)0x7fff001fed2e = 0x30;
    *(uint8_t*)0x7fff001fed2d = 0x43;
    *(uint8_t*)0x7fff001fed2c = 0xf;
    *(uint8_t*)0x7fff001fed2b = 0xbe;
    *(uint8_t*)0x7fff001fed2a = 0x6e;
    *(uint8_t*)0x7fff001fed29 = 0x6b;
    *(uint64_t*)0x7fff001fed28 = v5300;

    // 0x1418cabdf: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v5341;

    // 0x1418cac2d: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cac42: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cac5e: mov qword ptr [rax + r10], rcx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v5515;

    // 0x1418cac7f: cmp rax, rsi
    *(bytes<0>*)<sym> = t626;

    // 0x1418cac82: adc ecx, 0
    *(bytes<0>*)<sym> = t627;

    // 0x1418caccf: lea ecx, [rax*8]
    *(bytes<0>*)<sym> = t628;

    // 0x1418cacd6: shr r15d, cl
    *(bytes<0>*)<sym> = t629;

    // 0x1418cace5: lea eax, [r15 + r12]
    *(bytes<0>*)<sym> = t630;

    // 0x1418cacf4: and r15d, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1418cacf7: mov edi, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x1418cad01: mov r8d, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x1418cad0f: cmp bl, dil
    *(bytes<0>*)<sym> = t633;

    // 0x1418cad17: cmp bl, al
    *(bytes<0>*)<sym> = t634;

    // 0x1418cad2f: mov byte ptr [rsi + rdx], al
    *(uint8_t*)0x7fff001ff068 = t635;
    *(uint8_t*)0x7fff001ff068 = t635;

    // 0x1418cad32: movzx ecx, r12b
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x1418cad44: and edx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x1418cad46: add edx, edx
    *(bytes<0>*)<sym> = t639;

    // 0x1418cad48: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t640;

    // 0x1418cad4d: sub esi, edx
    *(bytes<0>*)<sym> = t641;

    // 0x1418cad54: and edi, edx
    *(bytes<0>*)<sym> = t642;

    // 0x1418cad59: cmp edi, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1418cad5f: and esi, edx
    *(bytes<0>*)<sym> = t644;

    // 0x1418cad66: cmp edi, esi
    *(bytes<0>*)<sym> = t645;

    // 0x1418cad6c: shl eax, 0x12
    *(bytes<0>*)<sym> = t646;

    // 0x1418cad6f: or eax, esi
    *(bytes<0>*)<sym> = t647;

    // 0x1418cad71: mov dword ptr [r8 + r9], eax
    *(uint8_t*)0x7fff001fed93 = t648;
    *(uint8_t*)0x7fff001fed92 = t649;
    *(uint8_t*)0x7fff001fed91 = t650;
    *(uint8_t*)0x7fff001fed90 = t651;
    *(uint32_t*)0x7fff001fed90 = v5953;

    // 0x1418cad8d: cmp rax, 8
    *(bytes<0>*)<sym> = t652;

    // 0x1418cad95: adc edx, 0
    *(bytes<0>*)<sym> = t653;

    // 0x1418cadb9: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t654;
    *(uint8_t*)0x7fff001fee16 = t655;
    *(uint8_t*)0x7fff001fee15 = t656;
    *(uint8_t*)0x7fff001fee14 = t657;
    *(uint8_t*)0x7fff001fee13 = t658;
    *(uint8_t*)0x7fff001fee12 = t659;
    *(uint8_t*)0x7fff001fee11 = t660;
    *(uint64_t*)0x7fff001fee10 = v6040;

    // 0x1418cadc7: lea ecx, [rdx + 1]
    *(bytes<0>*)<sym> = t661;

    // 0x1418cadca: and ecx, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x1418cadcc: shr edx, 0x12
    *(bytes<0>*)<sym> = t663;

    // 0x1418cadcf: cmp ecx, 1
    *(bytes<0>*)<sym> = t664;

    // 0x1418cadd6: shl edx, 0x12
    *(bytes<0>*)<sym> = t665;

    // 0x1418cadd9: or edx, ecx
    *(bytes<0>*)<sym> = t666;

    // 0x1418caddb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t667;
    *(uint8_t*)0x7fff001fedce = t668;
    *(uint8_t*)0x7fff001fedcd = t669;
    *(uint8_t*)0x7fff001fedcc = t670;
    *(uint8_t*)0x7fff001fedcb = t671;
    *(uint8_t*)0x7fff001fedca = t672;
    *(uint8_t*)0x7fff001fedc9 = t673;
    *(uint64_t*)0x7fff001fedc8 = v6117;

    // 0x1418cae60: movzx r9d, r12b
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t674;

    // 0x1418caea9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6335;

    // 0x1418caf6f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6568;

    // 0x1418caf76: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t675;
    *(uint8_t*)0x7fff001fed36 = t676;
    *(uint8_t*)0x7fff001fed35 = t677;
    *(uint8_t*)0x7fff001fed34 = t678;
    *(uint8_t*)0x7fff001fed33 = t679;
    *(uint8_t*)0x7fff001fed32 = t680;
    *(uint8_t*)0x7fff001fed31 = t681;
    *(uint64_t*)0x7fff001fed30 = v6583;

    // 0x1418caf8a: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t682;
    *(uint8_t*)0x7fff001fee1e = t683;
    *(uint8_t*)0x7fff001fee1d = t684;
    *(uint8_t*)0x7fff001fee1c = t685;
    *(uint8_t*)0x7fff001fee1b = t686;
    *(uint8_t*)0x7fff001fee1a = t687;
    *(uint8_t*)0x7fff001fee19 = t688;
    *(uint64_t*)0x7fff001fee18 = v6603;

    // 0x1418cafc0: mov dword ptr [rax + rsi], ecx
    *(uint8_t*)0x7fff001fed93 = t671;
    *(uint8_t*)0x7fff001fed92 = t672;
    *(uint8_t*)0x7fff001fed91 = t673;
    *(uint8_t*)0x7fff001fed90 = t689;
    *(uint32_t*)0x7fff001fed90 = v6116;

    // 0x1418cafd7: cmp r12, rax
    *(bytes<0>*)<sym> = t690;

    // 0x1418cafe5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6717;

    // 0x1418caff5: and eax, edx
    *(bytes<0>*)<sym> = t691;

    // 0x1418cb0aa: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t692;
    *(uint8_t*)0x7fff001fee16 = t693;
    *(uint8_t*)0x7fff001fee15 = t694;
    *(uint8_t*)0x7fff001fee14 = t695;
    *(uint8_t*)0x7fff001fee13 = t696;
    *(uint8_t*)0x7fff001fee12 = t697;
    *(uint8_t*)0x7fff001fee11 = t698;
    *(uint64_t*)0x7fff001fee10 = v6744;

    // 0x1418cb0c7: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6861;

    // 0x1418cb0f9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418cb12a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7100;

    // 0x1418cb138: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xa7;
    *(uint8_t*)0x7fff001fed3e = 0xd2;
    *(uint8_t*)0x7fff001fed3d = 0x8e;
    *(uint8_t*)0x7fff001fed3c = 0x6b;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0xb0;
    *(uint8_t*)0x7fff001fed39 = 0x29;
    *(uint64_t*)0x7fff001fed38 = v7129;

    // 0x1418cb201: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t699;
    *(uint8_t*)0x7fff001fed66 = t700;
    *(uint8_t*)0x7fff001fed65 = t701;
    *(uint8_t*)0x7fff001fed64 = t702;
    *(uint8_t*)0x7fff001fed63 = t703;
    *(uint8_t*)0x7fff001fed62 = t704;
    *(uint8_t*)0x7fff001fed61 = t705;
    *(uint64_t*)0x7fff001fed60 = v7356;

    // 0x1418cb23d: mov qword ptr [rdi + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7427;

    // 0x1418cb257: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9dedc2def99f90a;

    // 0x1418cb28b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7521;

    // 0x1418cb299: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xff;
    *(uint8_t*)0x7fff001fed46 = 0x54;
    *(uint8_t*)0x7fff001fed45 = 0x73;
    *(uint8_t*)0x7fff001fed44 = 0x6d;
    *(uint8_t*)0x7fff001fed43 = 0xc;
    *(uint8_t*)0x7fff001fed42 = 0x8c;
    *(uint8_t*)0x7fff001fed41 = 0xa3;
    *(uint64_t*)0x7fff001fed40 = v7552;

    // 0x1418cb2e8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0xd1;
    *(uint8_t*)0x7fff001fed4e = 0x66;
    *(uint8_t*)0x7fff001fed4d = 0xbe;
    *(uint8_t*)0x7fff001fed4c = 0x54;
    *(uint8_t*)0x7fff001fed4b = 0x3e;
    *(uint8_t*)0x7fff001fed4a = 0x12;
    *(uint8_t*)0x7fff001fed49 = 0x56;
    *(uint64_t*)0x7fff001fed48 = v7643;

    // 0x1418cb30a: and edx, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1418cb30c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t707;
    *(uint8_t*)0x7fff001fee26 = t708;
    *(uint8_t*)0x7fff001fee25 = t709;
    *(uint8_t*)0x7fff001fee24 = t710;
    *(uint8_t*)0x7fff001fee23 = t711;
    *(uint8_t*)0x7fff001fee22 = t712;
    *(uint8_t*)0x7fff001fee21 = t713;
    *(uint64_t*)0x7fff001fee20 = v7694;

    // 0x1418cb32a: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t714;
    *(uint8_t*)0x7fff001fee1e = t715;
    *(uint8_t*)0x7fff001fee1d = t716;
    *(uint8_t*)0x7fff001fee1c = t717;
    *(uint8_t*)0x7fff001fee1b = t718;
    *(uint8_t*)0x7fff001fee1a = t719;
    *(uint8_t*)0x7fff001fee19 = t720;
    *(uint64_t*)0x7fff001fee18 = v7730;

    // 0x1418cb344: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t721;
    *(uint8_t*)0x7fff001fed6e = t722;
    *(uint8_t*)0x7fff001fed6d = t723;
    *(uint8_t*)0x7fff001fed6c = t724;
    *(uint8_t*)0x7fff001fed6b = t725;
    *(uint8_t*)0x7fff001fed6a = t726;
    *(uint8_t*)0x7fff001fed69 = t727;
    *(uint64_t*)0x7fff001fed68 = v7785;

    // 0x1418cb410: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8015;

    // 0x1418cb45c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8b388e6946ad6229;

    // 0x1418cb49b: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x28;
    *(uint8_t*)0x7fff001fed5e = 0xc0;
    *(uint8_t*)0x7fff001fed5d = 0x32;
    *(uint8_t*)0x7fff001fed5c = 0x55;
    *(uint8_t*)0x7fff001fed5b = 0x29;
    *(uint8_t*)0x7fff001fed5a = 0xee;
    *(uint8_t*)0x7fff001fed59 = 0xf9;
    *(uint64_t*)0x7fff001fed58 = v8192;

    // 0x1418cb4f4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t728;
    *(uint8_t*)0x7fff001fee0e = t729;
    *(uint8_t*)0x7fff001fee0d = t730;
    *(uint8_t*)0x7fff001fee0c = t731;
    *(uint8_t*)0x7fff001fee0b = t732;
    *(uint8_t*)0x7fff001fee0a = t733;
    *(uint8_t*)0x7fff001fee09 = t734;
    *(uint64_t*)0x7fff001fee08 = v8324;

    // 0x1418cb551: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t735;
    *(uint8_t*)0x7fff001fedb6 = t736;
    *(uint8_t*)0x7fff001fedb5 = t737;
    *(uint8_t*)0x7fff001fedb4 = t738;
    *(uint8_t*)0x7fff001fedb3 = t739;
    *(uint8_t*)0x7fff001fedb2 = t740;
    *(uint8_t*)0x7fff001fedb1 = t741;
    *(uint64_t*)0x7fff001fedb0 = v8425;

    // 0x1418cb60c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8174;

    // 0x1418cb61d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8676;

    // 0x1418cb624: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t742;
    *(uint8_t*)0x7fff001fedae = t743;
    *(uint8_t*)0x7fff001fedad = t744;
    *(uint8_t*)0x7fff001fedac = t745;
    *(uint8_t*)0x7fff001fedab = t746;
    *(uint8_t*)0x7fff001fedaa = t747;
    *(uint8_t*)0x7fff001feda9 = t748;
    *(uint64_t*)0x7fff001feda8 = v8700;

    // 0x1418cb709: or eax, r14d
    *(bytes<0>*)<sym> = t749;

    // 0x1418cb70c: lea edi, [rdx + r14]
    *(bytes<0>*)<sym> = t749;

    // 0x1418cb71e: and r13d, eax
    *(bytes<0>*)<sym> = t750;

    // 0x1418cb73c: lea eax, [r9 + r10]
    *(bytes<0>*)<sym> = t751;

    // 0x1418cb740: or r9d, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x1418cb745: cmp ecx, r13d
    *(bytes<0>*)<sym> = t752;

    // 0x1418cb74e: cmp edi, r13d
    *(bytes<0>*)<sym> = t752;

    // 0x1418cb755: add eax, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x1418cb759: and ecx, esi
    *(bytes<0>*)<sym> = t754;

    // 0x1418cb75b: sub eax, r9d
    *(bytes<0>*)<sym> = t755;

    // 0x1418cb75e: sub eax, r11d
    *(bytes<0>*)<sym> = t756;

    // 0x1418cb761: and esi, eax
    *(bytes<0>*)<sym> = t757;

    // 0x1418cb778: cmp r15d, ecx
    *(bytes<0>*)<sym> = t758;

    // 0x1418cb77e: add r10d, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x1418cb781: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t760;

    // 0x1418cb791: cmp esi, ecx
    *(bytes<0>*)<sym> = t761;

    // 0x1418cb79e: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t762;
    *(uint8_t*)0x7fff001fee46 = t763;
    *(uint8_t*)0x7fff001fee45 = t764;
    *(uint8_t*)0x7fff001fee44 = t765;
    *(uint8_t*)0x7fff001fee43 = t766;
    *(uint8_t*)0x7fff001fee42 = t767;
    *(uint8_t*)0x7fff001fee41 = t768;
    *(uint64_t*)0x7fff001fee40 = v9217;

    // 0x1418cb7a5: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t769;
    *(uint8_t*)0x7fff001fee4e = t770;
    *(uint8_t*)0x7fff001fee4d = t771;
    *(uint8_t*)0x7fff001fee4c = t772;
    *(uint8_t*)0x7fff001fee4b = t773;
    *(uint8_t*)0x7fff001fee4a = t774;
    *(uint8_t*)0x7fff001fee49 = t775;
    *(uint64_t*)0x7fff001fee48 = v9230;

    // 0x1418cb7b0: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t776;
    *(uint8_t*)0x7fff001fee76 = t777;
    *(uint8_t*)0x7fff001fee75 = t778;
    *(uint8_t*)0x7fff001fee74 = t779;
    *(uint8_t*)0x7fff001fee73 = t780;
    *(uint8_t*)0x7fff001fee72 = t781;
    *(uint8_t*)0x7fff001fee71 = t782;
    *(uint64_t*)0x7fff001fee70 = v9243;

    // 0x1418cb7b4: mov qword ptr [rsi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t783;
    *(uint8_t*)0x7fff001fee96 = t784;
    *(uint8_t*)0x7fff001fee95 = t785;
    *(uint8_t*)0x7fff001fee94 = t786;
    *(uint8_t*)0x7fff001fee93 = t787;
    *(uint8_t*)0x7fff001fee92 = t788;
    *(uint8_t*)0x7fff001fee91 = t789;
    *(uint64_t*)0x7fff001fee90 = v8779;

    // 0x1418cb7b8: mov qword ptr [rsi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t790;
    *(uint8_t*)0x7fff001feece = t791;
    *(uint8_t*)0x7fff001feecd = t792;
    *(uint8_t*)0x7fff001feecc = t793;
    *(uint8_t*)0x7fff001feecb = t794;
    *(uint8_t*)0x7fff001feeca = t795;
    *(uint8_t*)0x7fff001feec9 = t796;
    *(uint64_t*)0x7fff001feec8 = v8948;

    // 0x1418cb7c2: add r9d, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x1418cb7c5: neg r9d
    *(bytes<0>*)<sym> = t798;

    // 0x1418cb7c8: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t799;

    // 0x1418cb7f0: movzx eax, dl
    *(bytes<0>*)<sym> = t800;
    *(bytes<0>*)<sym> = t801;

    // 0x1418cb82e: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t802;
    *(uint8_t*)0x7fff001fef2e = t803;
    *(uint8_t*)0x7fff001fef2d = t804;
    *(uint8_t*)0x7fff001fef2c = t805;
    *(uint8_t*)0x7fff001fef2b = t806;
    *(uint8_t*)0x7fff001fef2a = t807;
    *(uint8_t*)0x7fff001fef29 = t808;
    *(uint64_t*)0x7fff001fef28 = v9432;

    // 0x1418cb8e5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xf1;
    *(uint8_t*)0x7fff001fef36 = 0x30;
    *(uint8_t*)0x7fff001fef35 = 0x43;
    *(uint8_t*)0x7fff001fef34 = 0xf;
    *(uint8_t*)0x7fff001fef33 = 0xbe;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0x6b;
    *(uint64_t*)0x7fff001fef30 = v9646;

    // 0x1418cb973: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9807;

    // 0x1418cb9a7: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t809;
    *(uint8_t*)0x7fff001fef66 = t810;
    *(uint8_t*)0x7fff001fef65 = t811;
    *(uint8_t*)0x7fff001fef64 = t812;
    *(uint8_t*)0x7fff001fef63 = t813;
    *(uint8_t*)0x7fff001fef62 = t814;
    *(uint8_t*)0x7fff001fef61 = t815;
    *(uint64_t*)0x7fff001fef60 = v9861;

    // 0x1418cba99: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10174;

    // 0x1418cbb4e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t816;
    *(uint8_t*)0x7fff001fedf6 = t817;
    *(uint8_t*)0x7fff001fedf5 = t818;
    *(uint8_t*)0x7fff001fedf4 = t819;
    *(uint8_t*)0x7fff001fedf3 = t820;
    *(uint8_t*)0x7fff001fedf2 = t821;
    *(uint8_t*)0x7fff001fedf1 = t822;
    *(uint64_t*)0x7fff001fedf0 = v10297;

    // 0x1418cbb71: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t823;
    *(uint8_t*)0x7fff001fedfe = t824;
    *(uint8_t*)0x7fff001fedfd = t825;
    *(uint8_t*)0x7fff001fedfc = t826;
    *(uint8_t*)0x7fff001fedfb = t827;
    *(uint8_t*)0x7fff001fedfa = t828;
    *(uint8_t*)0x7fff001fedf9 = t829;
    *(uint64_t*)0x7fff001fedf8 = v10328;

    // 0x1418cbc20: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t830;
    *(uint8_t*)0x7fff001fefb6 = t831;
    *(uint8_t*)0x7fff001fefb5 = t832;
    *(uint8_t*)0x7fff001fefb4 = t833;
    *(uint8_t*)0x7fff001fefb3 = t834;
    *(uint8_t*)0x7fff001fefb2 = t835;
    *(uint8_t*)0x7fff001fefb1 = t836;
    *(uint64_t*)0x7fff001fefb0 = v10639;

    // 0x1418cbcd3: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t837;
    *(uint8_t*)0x7fff001fefde = t838;
    *(uint8_t*)0x7fff001fefdd = t839;
    *(uint8_t*)0x7fff001fefdc = t840;
    *(uint8_t*)0x7fff001fefdb = t841;
    *(uint8_t*)0x7fff001fefda = t842;
    *(uint8_t*)0x7fff001fefd9 = t843;
    *(uint64_t*)0x7fff001fefd8 = v10876;

    // 0x1403f78da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1403f78df;

    // 0x1403f78e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x1403f78eb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t844;
    *(uint8_t*)0x7fff001feff6 = t845;
    *(uint8_t*)0x7fff001feff5 = t846;
    *(uint8_t*)0x7fff001feff4 = t847;
    *(uint8_t*)0x7fff001feff3 = t848;
    *(uint8_t*)0x7fff001feff2 = t849;
    *(uint8_t*)0x7fff001feff1 = t850;
    *(uint64_t*)0x7fff001feff0 = v11151;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t851;
    *(uint8_t*)0x7fff001fefee = t852;
    *(uint8_t*)0x7fff001fefed = t853;
    *(uint8_t*)0x7fff001fefec = t854;
    *(uint8_t*)0x7fff001fefeb = t855;
    *(uint8_t*)0x7fff001fefea = t856;
    *(uint8_t*)0x7fff001fefe9 = t857;
    *(uint64_t*)0x7fff001fefe8 = v11159;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t858;
    *(uint8_t*)0x7fff001fefe6 = t859;
    *(uint8_t*)0x7fff001fefe5 = t860;
    *(uint8_t*)0x7fff001fefe4 = t861;
    *(uint8_t*)0x7fff001fefe3 = t862;
    *(uint8_t*)0x7fff001fefe2 = t863;
    *(uint8_t*)0x7fff001fefe1 = t864;
    *(uint64_t*)0x7fff001fefe0 = v11191;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t865;
    *(uint8_t*)0x7fff001fefde = t866;
    *(uint8_t*)0x7fff001fefdd = t867;
    *(uint8_t*)0x7fff001fefdc = t868;
    *(uint8_t*)0x7fff001fefdb = t869;
    *(uint8_t*)0x7fff001fefda = t870;
    *(uint8_t*)0x7fff001fefd9 = t871;
    *(uint64_t*)0x7fff001fefd8 = v11189;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;
```
