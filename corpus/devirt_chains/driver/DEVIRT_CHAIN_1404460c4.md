# Devirtualized pseudocode — chain driver_1404460c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404460c4` |
| seed | `0x88b35bbcf32a6b78` |
| insns_emulated | `4000` |
| expected_insns | `1473` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2590a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1406 |
| raw mem_writes | 6387 |
| stmts after lifting | 3017 |
| constant-only writes before fold | 1378 |
| constant-only writes after fold  | 1378 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 903 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2590c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2872)
    t2 = zext<?>(v2883)
    t3 = zext<?>(v2891)
    t4 = zext<?>(v2907)
    t5 = concat(0x0, (((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3001)
    t7 = zext<?>(v3010)
    t8 = zext<?>(v3018)
    t9 = zext<?>(v3026)
   t10 = zext<?>(v3034)
   t11 = zext<?>(v3037)
   t12 = zext<?>(v3054)
   t13 = concat(extract<63:8>(v3055), ((v3068 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0)))
   t15 = concat(extract<63:8>(v3011), (((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0))
   t16 = concat(extract<63:8>(v3011), ((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))))
   t17 = concat(extract<63:8>(v3055), 0x1)
   t18 = concat(extract<63:8>(v3011), (((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3037)))
   t19 = zext<?>(v3146)
   t20 = zext<?>(v3149)
   t21 = zext<?>(v3157)
   t22 = zext<?>(v3165)
   t23 = (v3175 ^ v3173)
   t24 = (v3177 * v3173)
   t25 = (v3188 >> 0x3c)
   t26 = (v3197 >> 0x20)
   t27 = (v3199 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t28 = (v3206 ^ v3184)
   t29 = (v3213 * v3173)
   t30 = (v3226 ^ v3224)
   t31 = (v3228 * v3224)
   t32 = (v3239 >> 0x3c)
   t33 = (v3248 >> 0x20)
   t34 = (v3250 >> (zext<64>(extract<7:0>(v3241)) & 0x3f))
   t35 = (v3257 ^ v3235)
   t36 = (v3264 * v3224)
   t37 = (v3271 ^ v3220)
   t38 = (v3282 ^ v3275)
   t39 = (v3293 ^ v3291)
   t40 = (v3295 * v3291)
   t41 = (v3306 >> 0x3c)
   t42 = (v3315 >> 0x20)
   t43 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t44 = (v3324 ^ v3302)
   t45 = (v3331 * v3291)
   t46 = (v3338 ^ v3220)
   t47 = (v3360 ^ v3342)
   t48 = (v3362 | v3284)
   t49 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t50 = (v3387 ^ v3385)
   t51 = (v3389 * v3385)
   t52 = (v3400 >> 0x3c)
   t53 = (v3409 >> 0x20)
   t54 = (v3411 >> (zext<64>(extract<7:0>(v3402)) & 0x3f))
   t55 = (v3418 ^ v3396)
   t56 = (v3425 * v3385)
   t57 = (v3432 ^ v3220)
   t58 = concat(0x0, ((v3451 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v3461)
   t60 = (v3455 * v3462)
   t61 = (v3598 - v3480)
   t62 = (v3616 + v3480)
   t63 = (v4107 * v4109)
   t64 = (v4115 - v4111)
   t65 = (v4131 + v4111)
   t66 = (v4204 * v4109)
   t67 = (v4212 - v4220)
   t68 = (v4247 + v4220)
   t69 = (v4456 >> 0x28)
   t70 = (v4509 & v4507)
   t71 = (v4518 & v4021)
   t72 = (v4647 >> 0x24)
   t73 = (v4592 & v4507)
   t74 = (v4019 >> 0x25)
   t75 = zext<?>(v4692)
   t76 = (v4594 & v4507)
   t77 = (v4716 << 0x25)
   t78 = (v4724 | v4701)
   t79 = (v4740 & v4738)
   t80 = (v4760 >> 0x26)
   t81 = zext<?>(v4839)
   t82 = (v4852 >> 0x17)
   t83 = zext<?>(v4879)
   t84 = zext<?>(v4882)
   t85 = zext<?>(v4890)
   t86 = zext<?>(v4898)
   t87 = (v4906 >> 0x18)
   t88 = zext<?>(v4926)
   t89 = zext<?>(v4929)
   t90 = zext<?>(v4981)
   t91 = zext<?>(v5005)
   t92 = (v4997 << 0x18)
   t93 = (v4899 | v5013)
   t94 = (v5029 >> 0x30)
   t95 = concat(0x0, (((~(v5070) & ~(v5074)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5109)
   t97 = zext<?>(v5188)
   t98 = zext<?>(v5197)
   t99 = (v5214 & v5020)
  t100 = (v5206 << 0x30)
  t101 = (v5216 | v5223)
  t102 = (v5230 - v4731)
  t103 = (v3166 ^ v5709)
  t104 = (v5711 * v5709)
  t105 = (v5722 >> 0x3c)
  t106 = (v5731 >> 0x20)
  t107 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
  t108 = (v5740 ^ v5718)
  t109 = (v5755 * v5709)
  t110 = (v5762 ^ v3220)
  t111 = (v5784 - v5747)
  t112 = (v5794 + v5786)
  t113 = (v5808 ^ v5804)
  t114 = (v5810 * v5804)
  t115 = (v5821 >> 0x3c)
  t116 = (v5830 >> 0x20)
  t117 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
  t118 = zext<?>(v5848)
  t119 = (v5839 ^ v5817)
  t120 = (v5867 * v5804)
  t121 = (v5880 ^ v5878)
  t122 = (v5882 * v5878)
  t123 = (v5893 >> 0x3c)
  t124 = (v5902 >> 0x20)
  t125 = (v5904 >> (zext<64>(extract<7:0>(v5895)) & 0x3f))
  t126 = (v5911 ^ v5889)
  t127 = (v5918 * v5878)
  t128 = (v5925 ^ v5874)
  t129 = (v5936 ^ v5929)
  t130 = (v5947 ^ v5945)
  t131 = (v5949 * v5945)
  t132 = (v5960 >> 0x3c)
  t133 = (v5969 >> 0x20)
  t134 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t135 = (v5978 ^ v5956)
  t136 = (v5985 * v5945)
  t137 = (v5992 ^ v5874)
  t138 = (v6003 ^ v5996)
  t139 = (v5796 * v5849)
  t140 = (v5747 + v6012)
  t141 = (v6042 - v6027)
  t142 = -(v6027)
  t143 = (v6005 | v5938)
  t144 = concat(extract<63:8>(v5938), ((v6082 == 1) ? 0x1 : 0x0))
  t145 = (v6088 ^ v6086)
  t146 = (v6090 * v6086)
  t147 = (v6101 >> 0x3c)
  t148 = (v6110 >> 0x20)
  t149 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
  t150 = concat(extract<63:8>(v5938), 0x0)
  t151 = (v6119 ^ v6097)
  t152 = (v6133 * v6086)
  t153 = (v6140 ^ v5874)
  t154 = concat(0x0, ((v6166 == 1) ? 0x1 : 0x0))
  t155 = (v6174 ^ v6172)
  t156 = (v6176 * v6172)
  t157 = (v6187 >> 0x3c)
  t158 = (v6196 >> 0x20)
  t159 = (v6198 >> (zext<64>(extract<7:0>(v6189)) & 0x3f))
  t160 = (v6205 ^ v6183)
  t161 = (v6232 * v6172)
  t162 = (v6239 ^ v5874)
  t163 = (v6250 - v5747)
  t164 = (v6252 - v6029)
  t165 = (v6276 + v6268)
  t166 = (v6311 + v6303)
  t167 = (v6690 - v6698)
  t168 = (v6732 + v6724)
  t169 = (v6742 + v6698)
  t170 = (v6774 + v6766)
  t171 = (v6822 - v6824)
  t172 = (v6871 - v6824)
  t173 = (v6824 + v6865)
  t174 = (v6873 - v6865)
  t175 = (v6826 - v6865)
  t176 = (v6961 - v6954)
  t177 = (v6971 + v6963)
  t178 = (v6973 * v7080)
  t179 = (v7164 * v7078)
  t180 = (v7156 + v7172)
  t181 = (v7172 + v7146)
  t182 = (v4731 - v7176)
  t183 = -(v7204)
  t184 = (v7234 - v7212)
  t185 = (v7451 + v7438)
  t186 = (v7461 * v7453)
  t187 = (v7432 + v7468)
  t188 = (v7438 + v7480)
  t189 = (v7482 - v7468)
  t190 = (v7453 - v7468)
  t191 = (v7748 + v2796)
  t192 = (v7752 * v7080)
  t193 = (v7760 + v7742)
  t194 = (v7480 - v7787)
  t195 = (v7802 + v7794)
  t196 = (v7821 + v7829)
  t197 = (v7863 - v7861)
  t198 = (v7865 - v7854)
  t199 = (v7883 + v7881)
  t200 = (v7907 + v7893)
  t201 = (v7976 - v7968)
  t202 = (v7986 + v7978)
  t203 = (v7988 * v7996)
  t204 = (v6243 - v7968)
  t205 = (v8002 - v7998)
  t206 = (v8018 + v8010)
  t207 = (v8034 - v7998)
  t208 = (v8058 + v8050)
  t209 = (v8068 + v7998)
  t210 = (v8092 + v8084)
  t211 = (v8186 * v7996)
  t212 = (v8176 - v8194)
  t213 = (v8206 + v8198)
  t214 = (v8228 + v8220)
  t215 = (v8250 + v8242)
  t216 = (v8276 + v8194)
  t217 = (v8324 + v8316)
  t218 = (v8326 + v6790)
  t219 = (v8394 ^ v8392)
  t220 = concat(0x0, (((~(v8414) & ~(v8418)) == 1) ? 0x1 : 0x0))
  t221 = (v8434 - v8396)
  t222 = (v8444 + v8436)
  t223 = (v8446 * v8420)
  t224 = (v8396 + v8377)
  t225 = (v8458 + v8454)
  t226 = (v8476 ^ v8474)
  t227 = (v8478 * v8474)
  t228 = (v8489 >> 0x3c)
  t229 = (v8498 >> 0x20)
  t230 = (v8500 >> (zext<64>(extract<7:0>(v8491)) & 0x3f))
  t231 = (v8516 ^ v8514)
  t232 = (v8518 * v8514)
  t233 = (v8529 >> 0x3c)
  t234 = (v8538 >> 0x20)
  t235 = (v8540 >> (zext<64>(extract<7:0>(v8531)) & 0x3f))
  t236 = (v8507 ^ v8485)
  t237 = (v8554 * v8474)
  t238 = (v8547 ^ v8525)
  t239 = (v8565 * v8514)
  t240 = (v8561 ^ v8572)
  t241 = (v8583 ^ v8576)
  t242 = (v8605 ^ v8592)
  t243 = (v8607 * v8592)
  t244 = (v8618 >> 0x3c)
  t245 = (v8627 >> 0x20)
  t246 = (v8629 >> (zext<64>(extract<7:0>(v8620)) & 0x3f))
  t247 = (v8636 ^ v8614)
  t248 = zext<?>(v8650)
  t249 = zext<?>(v8653)
  t250 = (v8643 * v8592)
  t251 = (v8674 ^ v8572)
  t252 = (v8685 ^ v8678)
  t253 = (v8687 | v8585)
  t254 = concat(0x6a8e46d8eb4559, ((v8699 == 1) ? 0x1 : 0x0))
  t255 = (v8705 ^ v8703)
  t256 = (v8707 * v8703)
  t257 = (v8718 >> 0x3c)
  t258 = (v8727 >> 0x20)
  t259 = (v8729 >> (zext<64>(extract<7:0>(v8720)) & 0x3f))
  t260 = (v8736 ^ v8714)
  t261 = zext<?>(v8750)
  t262 = concat(extract<63:8>(v8751), ((((~(v8414) & ~(v8418)) == 1) ? 0x1 : 0x0) & ((v8699 == 1) ? 0x1 : 0x0)))
  t263 = (v8743 * v8703)
  t264 = (v8760 ^ v8572)
  t265 = concat(0x0, ((v8779 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v8786)
  t267 = zext<?>(v8789)
  t268 = (v8790 | v8661)
  t269 = (v8826 * v8808)
  t270 = (v8832 + v8828)
  t271 = (v8834 * v7292)
  t272 = (v8954 ^ v8392)
  t273 = (v8971 - v8956)
  t274 = (v8981 + v8973)
  t275 = (v8983 * v8420)
  t276 = (v8956 + v8922)
  t277 = (v8995 + v8991)
  t278 = (v9015 ^ v8392)
  t279 = (v8963 - v9017)
  t280 = (v9032 + v9024)
  t281 = (v9034 * v8420)
  t282 = (v9017 + v8922)
  t283 = (v9057 + v9042)
  t284 = (v9073 ^ v8392)
  t285 = (v8426 - v9075)
  t286 = (v9090 + v9082)
  t287 = (v9092 * v8420)
  t288 = (v9075 + v8377)
  t289 = (v9104 + v9100)
  t290 = (v9131 ^ v8392)
  t291 = (v9153 + v9133)
  t292 = (v9572 ^ v9570)
  t293 = (v9574 * v9570)
  t294 = (v9585 >> 0x3c)
  t295 = (v9594 >> 0x20)
  t296 = (v9596 >> (zext<64>(extract<7:0>(v9587)) & 0x3f))
  t297 = (v9562 * v8654)
  t298 = (v9603 ^ v9581)
  t299 = (v9614 * v9570)
  t300 = (v9621 ^ v8572)
  t301 = (v9634 - v9610)
  t302 = (v9650 + v9642)
  t303 = (v9660 + v9610)
  t304 = (v9676 + v9668)
  t305 = (v9652 * v8790)
  t306 = (v9678 + v9686)
  t307 = zext<?>(v9709)
  t308 = concat(extract<63:8>(v9710), (extract<7:0>(v8392) ^ 0x85))
  t309 = concat(extract<63:8>(v9710), ((extract<7:0>(v8392) ^ 0x85) + 0xa0))
  t310 = (v9738 * v9746)
  t311 = (v9787 - v8924)
  t312 = (v9789 * v9746)
  t313 = (v9797 + v8924)
  t314 = (v9824 * v9746)
  t315 = zext<?>(v9859)
  t316 = zext<?>(v9867)
  t317 = zext<?>(v9891)
  t318 = (v9924 >> 0x1f)
  t319 = zext<?>(v9933)
  t320 = zext<?>(v9936)
  t321 = concat(0x0, (((~(v9953) & ~(v9957)) == 1) ? 0x1 : 0x0))
  t322 = concat(0x0, (((~(v9970) & ~(v9974)) == 1) ? 0x1 : 0x0))
  t323 = zext<?>(v9995)
  t324 = zext<?>(v10006)
  t325 = zext<?>(v10014)
  t326 = zext<?>(v10023)
  t327 = zext<?>(v10032)
  t328 = (v10024 << 0x1f)
  t329 = (v9857 >> 0x3e)
  t330 = concat(0x0, extract<7:0>(v10054))
  t331 = concat(0x0, (((~(v10079) & ~(v10083)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v10087)
  t333 = concat(extract<63:8>(v10088), ((v10101 == 1) ? 0x1 : 0x0))
  t334 = concat(0x0, ((((~(v9953) & ~(v9957)) == 1) ? 0x1 : 0x0) & ((v10101 == 1) ? 0x1 : 0x0)))
  t335 = concat(0x0, (((((~(v9953) & ~(v9957)) == 1) ? 0x1 : 0x0) & ((v10101 == 1) ? 0x1 : 0x0)) | (((~(v10079) & ~(v10083)) == 1) ? 0x1 : 0x0)))
  t336 = concat(extract<63:8>(v10168), (((~(v10121) & ~(v10125)) == 1) ? 0x1 : 0x0))
  t337 = zext<?>(v10183)
  t338 = zext<?>(v10192)
  t339 = concat(extract<63:8>(v10193), ((v10206 == 1) ? 0x1 : 0x0))
  t340 = concat(0x0, (extract<7:0>(v10054) + (((((~(v9953) & ~(v9957)) == 1) ? 0x1 : 0x0) & ((v10101 == 1) ? 0x1 : 0x0)) | (((~(v10079) & ~(v10083)) == 1) ? 0x1 : 0x0))))
  t341 = concat(0x0, ((((~(v9970) & ~(v9974)) == 1) ? 0x1 : 0x0) & ((v10206 == 1) ? 0x1 : 0x0)))
  t342 = concat(0x0, (((((~(v9970) & ~(v9974)) == 1) ? 0x1 : 0x0) & ((v10206 == 1) ? 0x1 : 0x0)) | (((~(v10121) & ~(v10125)) == 1) ? 0x1 : 0x0)))
  t343 = concat(0x0, ((((((~(v9970) & ~(v9974)) == 1) ? 0x1 : 0x0) & ((v10206 == 1) ? 0x1 : 0x0)) | (((~(v10121) & ~(v10125)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10054)))
  t344 = concat(0x0, ((extract<7:0>(v10054) + (((((~(v9953) & ~(v9957)) == 1) ? 0x1 : 0x0) & ((v10101 == 1) ? 0x1 : 0x0)) | (((~(v10079) & ~(v10083)) == 1) ? 0x1 : 0x0))) - ((((((~(v9970) & ~(v9974)) == 1) ? 0x1 : 0x0) & ((v10206 == 1) ? 0x1 : 0x0)) | (((~(v10121) & ~(v10125)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10054))))
  t345 = (v10256 & v10047)
  t346 = zext<?>(v10266)
  t347 = (v10267 << 0x3e)
  t348 = (v10258 | v10269)
  t349 = (v10283 - v10276)
  t350 = (v10285 * v10293)
  t351 = (v10295 + v10276)
  t352 = (v10335 * v10293)
  t353 = (v10366 ^ v8392)
  t354 = (v10375 + v10368)
  t355 = (v10396 + v9625)
  t356 = (v10398 * v8790)
  t357 = (v10410 + v10412)
  t358 = (v10422 + v10414)
  t359 = (v10424 + v10406)
  t360 = (v10451 * v8808)
  t361 = (v10453 + v10412)
  t362 = (v10465 + v10457)
  t363 = (v10467 + v10129)
  t364 = (v10649 * v10647)
  t365 = (v10655 >> 0x20)
  t366 = (v10664 >> 0x3c)
  t367 = (v10657 >> (zext<64>(extract<7:0>(v10666)) & 0x3f))
  t368 = (v10673 ^ v10651)
  t369 = (v10682 * v10647)
  t370 = (v10689 ^ v10643)
  t371 = (v10645 << 0x30)
  t372 = (v10700 | v10539)
  t373 = (v10714 * v10693)
  t374 = -(v10716)
  t375 = (v10732 * v10693)
  t376 = (v10738 ^ v10643)
  t377 = (v10740 ^ v10734)
  t378 = (v10754 * v10693)
  t379 = (v10760 - v10756)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<31:0>(v2796)
  t465 = (v2872 & 0x7fff)
  t466 = extract<63:56>(v2796)
  t467 = extract<55:48>(v2796)
  t468 = extract<47:40>(v2796)
  t469 = extract<39:32>(v2796)
  t470 = extract<31:24>(v2796)
  t471 = extract<23:16>(v2796)
  t472 = extract<15:8>(v2796)
  t473 = (v2891 >> 0xf)
  t474 = -(extract<15:0>(v2883))
  t475 = (v2907 + extract<31:0>(v2966))
  t476 = (0x7fff & v3001)
  t477 = (v3001 << 0xf)
  t478 = (v3018 | v2883)
  t479 = extract<31:0>(v2894)
  t480 = (v3034 >> 0x1e)
  t481 = (v3054 & 0x7fff)
  t482 = -(extract<15:0>(v3010))
  t483 = (((((~(v3081) & ~(v3085)) == 1) ? 0x1 : 0x0) | ((((~(v2960) & ~(v2964)) == 1) ? 0x1 : 0x0) & ((v3068 == 1) ? 0x1 : 0x0))) + extract<7:0>(v3037))
  t484 = zext<?>(v3145)
  t485 = (v3146 << 0x1e)
  t486 = (v3026 & 0x3fffffff)
  t487 = (v3157 | v3149)
  t488 = extract<63:56>(v3220)
  t489 = extract<55:48>(v3220)
  t490 = extract<47:40>(v3220)
  t491 = extract<39:32>(v3220)
  t492 = extract<31:24>(v3220)
  t493 = extract<23:16>(v3220)
  t494 = extract<15:8>(v3220)
  t495 = (v3436 - v3443)
  t496 = (extract<31:0>(v3459) & extract<31:0>(v3383))
  t497 = extract<63:56>(v3462)
  t498 = extract<55:48>(v3462)
  t499 = extract<47:40>(v3462)
  t500 = extract<39:32>(v3462)
  t501 = extract<31:24>(v3461)
  t502 = extract<23:16>(v3461)
  t503 = extract<15:8>(v3461)
  t504 = extract<63:56>(v3993)
  t505 = extract<55:48>(v3993)
  t506 = extract<47:40>(v3993)
  t507 = extract<39:32>(v3993)
  t508 = extract<31:24>(v3993)
  t509 = extract<23:16>(v3993)
  t510 = extract<15:8>(v3993)
  t511 = extract<63:56>(v4023)
  t512 = extract<55:48>(v4023)
  t513 = extract<47:40>(v4023)
  t514 = extract<39:32>(v4023)
  t515 = extract<31:24>(v4023)
  t516 = extract<23:16>(v4023)
  t517 = extract<15:8>(v4023)
  t518 = extract<63:56>(v4036)
  t519 = extract<55:48>(v4036)
  t520 = extract<47:40>(v4036)
  t521 = extract<39:32>(v4036)
  t522 = extract<31:24>(v4036)
  t523 = extract<23:16>(v4036)
  t524 = extract<15:8>(v4036)
  t525 = extract<63:56>(v4049)
  t526 = extract<55:48>(v4049)
  t527 = extract<47:40>(v4049)
  t528 = extract<39:32>(v4049)
  t529 = extract<31:24>(v4049)
  t530 = extract<23:16>(v4049)
  t531 = extract<15:8>(v4049)
  t532 = extract<63:56>(v4062)
  t533 = extract<55:48>(v4062)
  t534 = extract<47:40>(v4062)
  t535 = extract<39:32>(v4062)
  t536 = extract<31:24>(v4062)
  t537 = extract<23:16>(v4062)
  t538 = extract<15:8>(v4062)
  t539 = extract<63:56>(v4019)
  t540 = extract<55:48>(v4019)
  t541 = extract<47:40>(v4019)
  t542 = extract<39:32>(v4019)
  t543 = extract<31:24>(v4019)
  t544 = extract<23:16>(v4019)
  t545 = extract<15:8>(v4019)
  t546 = (v4670 - v4511)
  t547 = (extract<31:0>(v4677) + zext<?>(v4686))
  t548 = extract<63:56>(v4021)
  t549 = extract<55:48>(v4021)
  t550 = extract<47:40>(v4021)
  t551 = extract<39:32>(v4021)
  t552 = extract<31:24>(v4021)
  t553 = extract<23:16>(v4021)
  t554 = extract<15:8>(v4021)
  t555 = extract<31:0>(v4822)
  t556 = (v4879 & 0xffffff)
  t557 = (v4839 & 0xffffff)
  t558 = extract<31:0>(v4910)
  t559 = (extract<31:0>(v4910) & 0xffffff)
  t560 = (v4926 & 0xffffff)
  t561 = (0xffffff & v4926)
  t562 = (v4929 - v4981)
  t563 = extract<31:0>(v5076)
  t564 = extract<31:0>(v5031)
  t565 = (v5188 + v5109)
  t566 = extract<63:56>(v5230)
  t567 = extract<55:48>(v5230)
  t568 = extract<47:40>(v5230)
  t569 = extract<39:32>(v5230)
  t570 = extract<31:24>(v5230)
  t571 = extract<23:16>(v5230)
  t572 = extract<15:8>(v5230)
  t573 = extract<63:56>(v5260)
  t574 = extract<55:48>(v5260)
  t575 = extract<47:40>(v5260)
  t576 = extract<39:32>(v5260)
  t577 = extract<31:24>(v5260)
  t578 = extract<23:16>(v5260)
  t579 = extract<15:8>(v5260)
  t580 = extract<63:56>(v5766)
  t581 = extract<55:48>(v5766)
  t582 = extract<47:40>(v5766)
  t583 = extract<39:32>(v5766)
  t584 = extract<31:24>(v5766)
  t585 = extract<23:16>(v5766)
  t586 = extract<15:8>(v5766)
  t587 = (v3461 & 0x1)
  t588 = extract<63:56>(v5849)
  t589 = extract<55:48>(v5849)
  t590 = extract<47:40>(v5849)
  t591 = extract<39:32>(v5849)
  t592 = extract<31:24>(v5848)
  t593 = extract<23:16>(v5848)
  t594 = extract<15:8>(v5848)
  t595 = extract<63:56>(v6012)
  t596 = extract<55:48>(v6012)
  t597 = extract<47:40>(v6012)
  t598 = extract<39:32>(v6012)
  t599 = extract<31:24>(v6012)
  t600 = extract<23:16>(v6012)
  t601 = extract<15:8>(v6012)
  t602 = (v6144 - v6151)
  t603 = extract<63:56>(v6790)
  t604 = extract<55:48>(v6790)
  t605 = extract<47:40>(v6790)
  t606 = extract<39:32>(v6790)
  t607 = extract<31:24>(v6790)
  t608 = extract<23:16>(v6790)
  t609 = extract<15:8>(v6790)
  t610 = extract<63:56>(v6933)
  t611 = extract<55:48>(v6933)
  t612 = extract<47:40>(v6933)
  t613 = extract<39:32>(v6933)
  t614 = extract<31:24>(v6933)
  t615 = extract<23:16>(v6933)
  t616 = extract<15:8>(v6933)
  t617 = extract<63:56>(v7091)
  t618 = extract<55:48>(v7091)
  t619 = extract<47:40>(v7091)
  t620 = extract<39:32>(v7091)
  t621 = extract<31:24>(v7091)
  t622 = extract<23:16>(v7091)
  t623 = extract<15:8>(v7091)
  t624 = extract<63:56>(v7639)
  t625 = extract<55:48>(v7639)
  t626 = extract<47:40>(v7639)
  t627 = extract<39:32>(v7639)
  t628 = extract<31:24>(v7639)
  t629 = extract<23:16>(v7639)
  t630 = extract<15:8>(v7639)
  t631 = extract<63:56>(v7652)
  t632 = extract<55:48>(v7652)
  t633 = extract<47:40>(v7652)
  t634 = extract<39:32>(v7652)
  t635 = extract<31:24>(v7652)
  t636 = extract<23:16>(v7652)
  t637 = extract<15:8>(v7652)
  t638 = extract<63:56>(v7665)
  t639 = extract<55:48>(v7665)
  t640 = extract<47:40>(v7665)
  t641 = extract<39:32>(v7665)
  t642 = extract<31:24>(v7665)
  t643 = extract<23:16>(v7665)
  t644 = extract<15:8>(v7665)
  t645 = extract<63:56>(v7292)
  t646 = extract<55:48>(v7292)
  t647 = extract<47:40>(v7292)
  t648 = extract<39:32>(v7292)
  t649 = extract<31:24>(v7292)
  t650 = extract<23:16>(v7292)
  t651 = extract<15:8>(v7292)
  t652 = extract<63:56>(v7537)
  t653 = extract<55:48>(v7537)
  t654 = extract<47:40>(v7537)
  t655 = extract<39:32>(v7537)
  t656 = extract<31:24>(v7537)
  t657 = extract<23:16>(v7537)
  t658 = extract<15:8>(v7537)
  t659 = extract<63:56>(v7764)
  t660 = extract<55:48>(v7764)
  t661 = extract<47:40>(v7764)
  t662 = extract<39:32>(v7764)
  t663 = extract<31:24>(v7764)
  t664 = extract<23:16>(v7764)
  t665 = extract<15:8>(v7764)
  t666 = extract<63:56>(v7833)
  t667 = extract<55:48>(v7833)
  t668 = extract<47:40>(v7833)
  t669 = extract<39:32>(v7833)
  t670 = extract<31:24>(v7833)
  t671 = extract<23:16>(v7833)
  t672 = extract<15:8>(v7833)
  t673 = extract<63:56>(v7915)
  t674 = extract<55:48>(v7915)
  t675 = extract<47:40>(v7915)
  t676 = extract<39:32>(v7915)
  t677 = extract<31:24>(v7915)
  t678 = extract<23:16>(v7915)
  t679 = extract<15:8>(v7915)
  t680 = extract<63:56>(v8108)
  t681 = extract<55:48>(v8108)
  t682 = extract<47:40>(v8108)
  t683 = extract<39:32>(v8108)
  t684 = extract<31:24>(v8108)
  t685 = extract<23:16>(v8108)
  t686 = extract<15:8>(v8108)
  t687 = extract<63:56>(v8350)
  t688 = extract<55:48>(v8350)
  t689 = extract<47:40>(v8350)
  t690 = extract<39:32>(v8350)
  t691 = extract<31:24>(v8350)
  t692 = extract<23:16>(v8350)
  t693 = extract<15:8>(v8350)
  t694 = (v8392 - v8403)
  t695 = extract<63:56>(v8390)
  t696 = extract<55:48>(v8390)
  t697 = extract<47:40>(v8390)
  t698 = extract<39:32>(v8390)
  t699 = extract<31:24>(v8390)
  t700 = extract<23:16>(v8390)
  t701 = extract<15:8>(v8390)
  t702 = extract<31:0>(v8392)
  t703 = (v8650 & extract<31:0>(v8420))
  t704 = extract<63:56>(v8654)
  t705 = extract<55:48>(v8654)
  t706 = extract<47:40>(v8654)
  t707 = extract<39:32>(v8654)
  t708 = extract<31:24>(v8653)
  t709 = extract<23:16>(v8653)
  t710 = extract<15:8>(v8653)
  t711 = extract<31:0>(v8420)
  t712 = (v8764 - v8771)
  t713 = ((((~(v8414) & ~(v8418)) == 1) ? 0x1 : 0x0) & ((v8699 == 1) ? 0x1 : 0x0))
  t714 = zext<?>(v8785)
  t715 = (extract<31:0>(v8783) & v8786)
  t716 = extract<63:56>(v8790)
  t717 = extract<55:48>(v8790)
  t718 = extract<47:40>(v8790)
  t719 = extract<39:32>(v8790)
  t720 = extract<31:24>(v8789)
  t721 = extract<23:16>(v8789)
  t722 = extract<15:8>(v8789)
  t723 = extract<63:56>(v8808)
  t724 = extract<55:48>(v8808)
  t725 = extract<47:40>(v8808)
  t726 = extract<39:32>(v8808)
  t727 = extract<31:24>(v8808)
  t728 = extract<23:16>(v8808)
  t729 = extract<15:8>(v8808)
  t730 = extract<63:56>(v8842)
  t731 = extract<55:48>(v8842)
  t732 = extract<47:40>(v8842)
  t733 = extract<39:32>(v8842)
  t734 = extract<31:24>(v8842)
  t735 = extract<23:16>(v8842)
  t736 = extract<15:8>(v8842)
  t737 = extract<63:56>(v8857)
  t738 = extract<55:48>(v8857)
  t739 = extract<47:40>(v8857)
  t740 = extract<39:32>(v8857)
  t741 = extract<31:24>(v8857)
  t742 = extract<23:16>(v8857)
  t743 = extract<15:8>(v8857)
  t744 = extract<63:56>(v8870)
  t745 = extract<55:48>(v8870)
  t746 = extract<47:40>(v8870)
  t747 = extract<39:32>(v8870)
  t748 = extract<31:24>(v8870)
  t749 = extract<23:16>(v8870)
  t750 = extract<15:8>(v8870)
  t751 = extract<63:56>(v8883)
  t752 = extract<55:48>(v8883)
  t753 = extract<47:40>(v8883)
  t754 = extract<39:32>(v8883)
  t755 = extract<31:24>(v8883)
  t756 = extract<23:16>(v8883)
  t757 = extract<15:8>(v8883)
  t758 = extract<63:56>(v8896)
  t759 = extract<55:48>(v8896)
  t760 = extract<47:40>(v8896)
  t761 = extract<39:32>(v8896)
  t762 = extract<31:24>(v8896)
  t763 = extract<23:16>(v8896)
  t764 = extract<15:8>(v8896)
  t765 = extract<63:56>(v8909)
  t766 = extract<55:48>(v8909)
  t767 = extract<47:40>(v8909)
  t768 = extract<39:32>(v8909)
  t769 = extract<31:24>(v8909)
  t770 = extract<23:16>(v8909)
  t771 = extract<15:8>(v8909)
  t772 = extract<63:56>(v8926)
  t773 = extract<55:48>(v8926)
  t774 = extract<47:40>(v8926)
  t775 = extract<39:32>(v8926)
  t776 = extract<31:24>(v8926)
  t777 = extract<23:16>(v8926)
  t778 = extract<15:8>(v8926)
  t779 = extract<63:56>(v9112)
  t780 = extract<55:48>(v9112)
  t781 = extract<47:40>(v9112)
  t782 = extract<39:32>(v9112)
  t783 = extract<31:24>(v9112)
  t784 = extract<23:16>(v9112)
  t785 = extract<15:8>(v9112)
  t786 = extract<63:56>(v8392)
  t787 = extract<55:48>(v8392)
  t788 = extract<47:40>(v8392)
  t789 = extract<39:32>(v8392)
  t790 = extract<31:24>(v8392)
  t791 = extract<23:16>(v8392)
  t792 = extract<15:8>(v8392)
  t793 = extract<63:56>(v9161)
  t794 = extract<55:48>(v9161)
  t795 = extract<47:40>(v9161)
  t796 = extract<39:32>(v9161)
  t797 = extract<31:24>(v9161)
  t798 = extract<23:16>(v9161)
  t799 = extract<15:8>(v9161)
  t800 = extract<63:56>(v9690)
  t801 = extract<55:48>(v9690)
  t802 = extract<47:40>(v9690)
  t803 = extract<39:32>(v9690)
  t804 = extract<31:24>(v9690)
  t805 = extract<23:16>(v9690)
  t806 = extract<15:8>(v9690)
  t807 = extract<63:56>(v9746)
  t808 = extract<55:48>(v9746)
  t809 = extract<47:40>(v9746)
  t810 = extract<39:32>(v9746)
  t811 = extract<31:24>(v9746)
  t812 = extract<23:16>(v9746)
  t813 = extract<15:8>(v9746)
  t814 = extract<63:56>(v9768)
  t815 = extract<55:48>(v9768)
  t816 = extract<47:40>(v9768)
  t817 = extract<39:32>(v9768)
  t818 = extract<31:24>(v9768)
  t819 = extract<23:16>(v9768)
  t820 = extract<15:8>(v9768)
  t821 = extract<63:56>(v9801)
  t822 = extract<55:48>(v9801)
  t823 = extract<47:40>(v9801)
  t824 = extract<39:32>(v9801)
  t825 = extract<31:24>(v9801)
  t826 = extract<23:16>(v9801)
  t827 = extract<15:8>(v9801)
  t828 = extract<63:56>(v9836)
  t829 = extract<55:48>(v9836)
  t830 = extract<47:40>(v9836)
  t831 = extract<39:32>(v9836)
  t832 = extract<31:24>(v9836)
  t833 = extract<23:16>(v9836)
  t834 = extract<15:8>(v9836)
  t835 = extract<31:0>(v9857)
  t836 = (v9867 & 0x7fffffff)
  t837 = extract<31:0>(v9926)
  t838 = -(v9891)
  t839 = extract<63:56>(v9982)
  t840 = extract<55:48>(v9982)
  t841 = extract<47:40>(v9982)
  t842 = extract<39:32>(v9982)
  t843 = extract<31:24>(v9982)
  t844 = extract<23:16>(v9982)
  t845 = extract<15:8>(v9982)
  t846 = (v9933 + extract<31:0>(v9959))
  t847 = (v9995 & 0x7fffffff)
  t848 = (v9995 - v9936)
  t849 = (v10014 - extract<31:0>(v9976))
  t850 = (0x7fffffff & v10023)
  t851 = -(v10006)
  t852 = (extract<31:0>(v9926) + extract<31:0>(v9959))
  t853 = (v10087 & 0x7fffffff)
  t854 = (v10032 - v10006)
  t855 = extract<63:56>(v10129)
  t856 = extract<55:48>(v10129)
  t857 = extract<47:40>(v10129)
  t858 = extract<39:32>(v10129)
  t859 = extract<31:24>(v10129)
  t860 = extract<23:16>(v10129)
  t861 = extract<15:8>(v10129)
  t862 = extract<63:56>(v10142)
  t863 = extract<55:48>(v10142)
  t864 = extract<47:40>(v10142)
  t865 = extract<39:32>(v10142)
  t866 = extract<31:24>(v10142)
  t867 = extract<23:16>(v10142)
  t868 = extract<15:8>(v10142)
  t869 = extract<63:56>(v10155)
  t870 = extract<55:48>(v10155)
  t871 = extract<47:40>(v10155)
  t872 = extract<39:32>(v10155)
  t873 = extract<31:24>(v10155)
  t874 = extract<23:16>(v10155)
  t875 = extract<15:8>(v10155)
  t876 = extract<63:56>(v10168)
  t877 = extract<55:48>(v10168)
  t878 = extract<47:40>(v10168)
  t879 = extract<39:32>(v10168)
  t880 = extract<31:24>(v10168)
  t881 = extract<23:16>(v10168)
  t882 = extract<15:8>(v10168)
  t883 = (v9936 + extract<31:0>(v9976))
  t884 = -(v10183)
  t885 = (v10192 & 0x7fffffff)
  t886 = ((extract<7:0>(v10054) + (((((~(v9953) & ~(v9957)) == 1) ? 0x1 : 0x0) & ((v10101 == 1) ? 0x1 : 0x0)) | (((~(v10079) & ~(v10083)) == 1) ? 0x1 : 0x0))) - ((((((~(v9970) & ~(v9974)) == 1) ? 0x1 : 0x0) & ((v10206 == 1) ? 0x1 : 0x0)) | (((~(v10121) & ~(v10125)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10054)))
  t887 = zext<?>(v10265)
  t888 = extract<63:56>(v10299)
  t889 = extract<55:48>(v10299)
  t890 = extract<47:40>(v10299)
  t891 = extract<39:32>(v10299)
  t892 = extract<31:24>(v10299)
  t893 = extract<23:16>(v10299)
  t894 = extract<15:8>(v10299)
  t895 = extract<63:56>(v10318)
  t896 = extract<55:48>(v10318)
  t897 = extract<47:40>(v10318)
  t898 = extract<39:32>(v10318)
  t899 = extract<31:24>(v10318)
  t900 = extract<23:16>(v10318)
  t901 = extract<15:8>(v10318)
  t902 = extract<63:56>(v10347)
  t903 = extract<55:48>(v10347)
  t904 = extract<47:40>(v10347)
  t905 = extract<39:32>(v10347)
  t906 = extract<31:24>(v10347)
  t907 = extract<23:16>(v10347)
  t908 = extract<15:8>(v10347)
  t909 = extract<63:56>(v10377)
  t910 = extract<55:48>(v10377)
  t911 = extract<47:40>(v10377)
  t912 = extract<39:32>(v10377)
  t913 = extract<31:24>(v10377)
  t914 = extract<23:16>(v10377)
  t915 = extract<15:8>(v10377)
  t916 = extract<63:56>(v10432)
  t917 = extract<55:48>(v10432)
  t918 = extract<47:40>(v10432)
  t919 = extract<39:32>(v10432)
  t920 = extract<31:24>(v10432)
  t921 = extract<23:16>(v10432)
  t922 = extract<15:8>(v10432)
  t923 = extract<63:56>(v10521)
  t924 = extract<55:48>(v10521)
  t925 = extract<47:40>(v10521)
  t926 = extract<39:32>(v10521)
  t927 = extract<31:24>(v10521)
  t928 = extract<23:16>(v10521)
  t929 = extract<15:8>(v10521)
  t930 = extract<63:56>(v10529)
  t931 = extract<55:48>(v10529)
  t932 = extract<47:40>(v10529)
  t933 = extract<39:32>(v10529)
  t934 = extract<31:24>(v10529)
  t935 = extract<23:16>(v10529)
  t936 = extract<15:8>(v10529)
  t937 = extract<63:56>(v10561)
  t938 = extract<55:48>(v10561)
  t939 = extract<47:40>(v10561)
  t940 = extract<39:32>(v10561)
  t941 = extract<31:24>(v10561)
  t942 = extract<23:16>(v10561)
  t943 = extract<15:8>(v10561)
  t944 = extract<63:56>(v10559)
  t945 = extract<55:48>(v10559)
  t946 = extract<47:40>(v10559)
  t947 = extract<39:32>(v10559)
  t948 = extract<31:24>(v10559)
  t949 = extract<23:16>(v10559)
  t950 = extract<15:8>(v10559)
  t951 = extract<7:0>(v10707)
  t952 = (0x2 * extract<7:0>(v10707))
  t953 = (0x3 * extract<7:0>(v10707))
  t954 = (0x4 * extract<7:0>(v10707))
  t955 = (0x5 * extract<7:0>(v10707))
  t956 = (0x6 * extract<7:0>(v10707))
  t957 = (0x7 * extract<7:0>(v10707))
  t958 = (0x8 * extract<7:0>(v10707))
  t959 = (0x9 * extract<7:0>(v10707))
  t960 = (0xa * extract<7:0>(v10707))
  t961 = (0xb * extract<7:0>(v10707))
  t962 = (0xc * extract<7:0>(v10707))
  t963 = (0xd * extract<7:0>(v10707))
  t964 = (0xe * extract<7:0>(v10707))
  t965 = (0xf * extract<7:0>(v10707))
  t966 = (0x10 * extract<7:0>(v10707))
  t967 = (0x11 * extract<7:0>(v10707))
  t968 = (0x12 * extract<7:0>(v10707))
  t969 = (0x13 * extract<7:0>(v10707))
  t970 = (0x14 * extract<7:0>(v10707))
  t971 = (0x15 * extract<7:0>(v10707))
  t972 = (0x16 * extract<7:0>(v10707))
  t973 = (0x17 * extract<7:0>(v10707))
  t974 = (0x18 * extract<7:0>(v10707))
  t975 = (0x19 * extract<7:0>(v10707))
  t976 = (0x1a * extract<7:0>(v10707))
  t977 = (0x1b * extract<7:0>(v10707))
  t978 = (0x1c * extract<7:0>(v10707))
  t979 = (0x1d * extract<7:0>(v10707))
  t980 = (0x1e * extract<7:0>(v10707))
  t981 = (0x1f * extract<7:0>(v10707))
  t982 = (0x20 * extract<7:0>(v10707))
  t983 = (0x21 * extract<7:0>(v10707))
  t984 = (0x22 * extract<7:0>(v10707))
  t985 = (0x23 * extract<7:0>(v10707))
  t986 = (0x24 * extract<7:0>(v10707))
  t987 = (0x25 * extract<7:0>(v10707))
  t988 = (0x26 * extract<7:0>(v10707))
  t989 = (0x27 * extract<7:0>(v10707))
  t990 = (0x28 * extract<7:0>(v10707))
  t991 = (0x29 * extract<7:0>(v10707))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14146074b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c1fc9c: mov rbp, rsp
    rbp = v2770;

    // 0x141c1fca6: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141c1fcae: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141c1fcb6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141c1fcbe: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141c1fcf2: mov rdx, rdi
    rdx = v2794;

    // 0x141c1fd03: mov r10d, ecx
    r10 = t1;

    // 0x141c1fd06: sub r10d, edx
    r10 = t1;

    // 0x141c1fd09: and r10d, edi
    r10 = t2;

    // 0x141c1fd0c: mov r8d, ecx
    r8 = t3;

    // 0x141c1fd0f: mov rax, rcx
    rax = v2796;

    // 0x141c1fd19: shr r8d, 0xf
    r8 = t4;

    // 0x141c1fd35: seta r9b
    r9 = t5;

    // 0x141c1fd3b: mov r13d, r8d
    r13 = t4;

    // 0x141c1fd3e: sub r13d, ebx
    r13 = t4;

    // 0x141c1fd45: add r13d, r9d
    r13 = t6;

    // 0x141c1fd48: and edi, r13d
    rdi = t7;

    // 0x141c1fd4b: shl r13d, 0xf
    r13 = t8;

    // 0x141c1fd4f: or r13d, r10d
    r13 = t9;

    // 0x141c1fd52: mov r10d, eax
    r10 = t10;

    // 0x141c1fd55: shr r10d, 0x1e
    r10 = t11;

    // 0x141c1fd60: add r8d, r9d
    r8 = t12;

    // 0x141c1fd6a: sete r8b
    r8 = t13;

    // 0x141c1fd6e: and r9b, r8b
    r9 = t14;

    // 0x141c1fd74: seta dil
    rdi = t15;

    // 0x141c1fd78: or dil, r9b
    rdi = t16;

    // 0x141c1fd80: sete r8b
    r8 = t17;

    // 0x141c1fd8c: add dil, r10b
    rdi = t18;

    // 0x141c1fd8f: sub dil, cl
    rdi = t18;

    // 0x141c1fd92: movzx ecx, dil
    rcx = t19;

    // 0x141c1fd96: shl ecx, 0x1e
    rcx = t20;

    // 0x141c1fd99: and r13d, 0x3fffffff
    r13 = t21;

    // 0x141c1fda0: or r13d, ecx
    r13 = t22;

    // 0x141c1fdad: mov r8, r13
    r8 = v3166;

    // 0x141c1fdb0: xor r8, rdi
    r8 = t23;

    // 0x141c1fdb3: imul r8, rdi
    r8 = t24;

    // 0x141c1fdb7: mov rcx, r8
    rcx = v3184;

    // 0x141c1fdba: shr rcx, 0x3c
    rcx = t25;

    // 0x141c1fdbe: mov rax, r8
    rax = v3184;

    // 0x141c1fdc1: shr rax, 0x20
    rax = t26;

    // 0x141c1fdc5: shr rax, cl
    rax = t27;

    // 0x141c1fdc8: xor rax, r8
    rax = t28;

    // 0x141c1fdcb: imul rax, rdi
    rax = t29;

    // 0x141c1fdd9: mov r8, r13
    r8 = v3166;

    // 0x141c1fddc: xor r8, rdi
    r8 = t30;

    // 0x141c1fddf: imul r8, rdi
    r8 = t31;

    // 0x141c1fde3: mov rcx, r8
    rcx = v3235;

    // 0x141c1fde6: shr rcx, 0x3c
    rcx = t32;

    // 0x141c1fdea: mov r9, r8
    r9 = v3235;

    // 0x141c1fded: shr r9, 0x20
    r9 = t33;

    // 0x141c1fdf1: shr r9, cl
    r9 = t34;

    // 0x141c1fdf4: xor r9, r8
    r9 = t35;

    // 0x141c1fdf7: imul r9, rdi
    r9 = t36;

    // 0x141c1fdfb: xor r9, rax
    r9 = t37;

    // 0x141c1fe08: xor r8, r9
    r8 = t38;

    // 0x141c1fe15: mov r9, r13
    r9 = v3166;

    // 0x141c1fe18: xor r9, rdi
    r9 = t39;

    // 0x141c1fe1b: imul r9, rdi
    r9 = t40;

    // 0x141c1fe1f: mov rcx, r9
    rcx = v3302;

    // 0x141c1fe22: shr rcx, 0x3c
    rcx = t41;

    // 0x141c1fe26: mov r10, r9
    r10 = v3302;

    // 0x141c1fe29: shr r10, 0x20
    r10 = t42;

    // 0x141c1fe2d: shr r10, cl
    r10 = t43;

    // 0x141c1fe30: xor r10, r9
    r10 = t44;

    // 0x141c1fe33: imul r10, rdi
    r10 = t45;

    // 0x141c1fe37: xor r10, rax
    r10 = t46;

    // 0x141c1fe48: xor rcx, r10
    rcx = t47;

    // 0x141c1fe4d: or rcx, r8
    rcx = t48;

    // 0x141c1fe50: sete dil
    rdi = t49;

    // 0x141c1fe5e: mov r9, r13
    r9 = v3166;

    // 0x141c1fe61: xor r9, r8
    r9 = t50;

    // 0x141c1fe64: imul r9, r8
    r9 = t51;

    // 0x141c1fe68: mov rcx, r9
    rcx = v3396;

    // 0x141c1fe6b: shr rcx, 0x3c
    rcx = t52;

    // 0x141c1fe6f: mov r10, r9
    r10 = v3396;

    // 0x141c1fe72: shr r10, 0x20
    r10 = t53;

    // 0x141c1fe76: shr r10, cl
    r10 = t54;

    // 0x141c1fe79: xor r10, r9
    r10 = t55;

    // 0x141c1fe7c: imul r10, r8
    r10 = t56;

    // 0x141c1fe80: xor r10, rax
    r10 = t57;

    // 0x141c1fe90: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141c1fe9d: sete al
    rax = t58;

    // 0x141c1fea0: and eax, edi
    rax = t59;

    // 0x141c1fea6: imul rcx, rax
    rcx = t60;

    // 0x141c1fecd: mov r8, rax
    r8 = v3515;

    // 0x141c1fefb: mov r11, rax
    r11 = v3573;

    // 0x141c1ff12: sub rsi, rcx
    rsi = t61;

    // 0x141c1ff15: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2802;

    // 0x141c1ff1c: add rbx, rcx
    rbx = t62;

    // 0x141c1ff1f: or r11, r8
    r11 = v3517;

    // 0x141c1ff30: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2851;

    // 0x141c1ff34: mov r9, rdx
    r9 = v3645;

    // 0x141c1ff37: xor r9, r8
    r9 = v3643;

    // 0x141c1ff3e: mov rcx, r9
    rcx = v3656;

    // 0x141c1ff45: mov rax, r9
    rax = v3656;

    // 0x141c1ff4f: add rbx, rsi
    rbx = v3624;

    // 0x141c1ff63: mov r8, rdx
    r8 = v3645;

    // 0x141c1ff66: xor r8, rsi
    r8 = v3704;

    // 0x141c1ff6d: mov rcx, r8
    rcx = v3715;

    // 0x141c1ff74: mov r9, r8
    r9 = v3715;

    // 0x141c1ff9f: mov r9, rdx
    r9 = v3645;

    // 0x141c1ffa2: xor r9, rsi
    r9 = v3771;

    // 0x141c1ffa9: mov rcx, r9
    rcx = v3782;

    // 0x141c1ffb0: mov r10, r9
    r10 = v3782;

    // 0x141c1ffe8: mov r9, rdx
    r9 = v3645;

    // 0x141c1ffeb: xor r9, r8
    r9 = v3865;

    // 0x141c1fff2: mov rcx, r9
    rcx = v3876;

    // 0x141c1fff9: mov r10, r9
    r10 = v3876;

    // 0x141c20039: add rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c20048: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c20053: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c20068: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141c2006d: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x141c20075: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141c20081: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141c2008d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141c20099: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141c200b5: mov r8, rdx
    r8 = v3645;

    // 0x141c200d2: mov rax, qword ptr [rbp - 8]
    rax = v2822;

    // 0x141c200da: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3462;

    // 0x141c200de: imul rsi, rbx
    rsi = t63;

    // 0x141c200e5: sub rdx, rsi
    rdx = t64;

    // 0x141c200eb: add rcx, rsi
    rcx = t65;

    // 0x141c200f2: add rcx, rdx
    rcx = v4139;

    // 0x141c2012b: imul rax, rbx
    rax = t66;

    // 0x141c2012f: sub rdx, rax
    rdx = t67;

    // 0x141c20140: add rcx, rax
    rcx = t68;

    // 0x141c20143: add rcx, rdx
    rcx = v4255;

    // 0x141c2017b: mov rcx, r14
    rcx = v2792;

    // 0x141c2019d: add rsi, rdx
    rsi = v4336;

    // 0x141c201b7: mov rdi, rsi
    rdi = v4404;

    // 0x141c201ce: sub rax, rdx
    rax = v4428;

    // 0x141c201de: mov rdx, rcx
    rdx = v4446;

    // 0x141c201e1: mov rax, r10
    rax = v4021;

    // 0x141c201e4: shr rax, 0x28
    rax = t69;

    // 0x141c201ec: mov rsi, r8
    rsi = v4084;

    // 0x141c201ef: mov rbx, r8
    rbx = v4084;

    // 0x141c201fa: add rsi, rax
    rsi = v4465;

    // 0x141c2020f: mov rdi, r9
    rdi = v4019;

    // 0x141c20212: and rdi, r11
    rdi = t70;

    // 0x141c2021f: mov rcx, r8
    rcx = v4084;

    // 0x141c20225: and rax, r10
    rax = t71;

    // 0x141c2022b: mov rcx, rsi
    rcx = v4484;

    // 0x141c20236: add rsi, rax
    rsi = v4536;

    // 0x141c2023b: mov r8, rsi
    r8 = v4557;

    // 0x141c20241: add r8, r8
    r8 = v4575;

    // 0x141c20244: lea rax, [rsi + r9]
    rax = v4019;

    // 0x141c20248: mov rdx, rax
    rdx = v4590;

    // 0x141c2024b: sub rax, r8
    rax = v4590;

    // 0x141c20258: mov r12, rsi
    r12 = v4557;

    // 0x141c20269: mov rcx, r9
    rcx = v4019;

    // 0x141c2026c: shr rcx, 0x24
    rcx = t72;

    // 0x141c20276: and rdx, r11
    rdx = t73;

    // 0x141c20279: shr r9, 0x25
    r9 = t74;

    // 0x141c20280: adc r12d, r9d
    r12 = t75;

    // 0x141c20283: and rax, r11
    rax = t76;

    // 0x141c20289: sbb r12d, esi
    r12 = t75;

    // 0x141c2028c: shl r12, 0x25
    r12 = t77;

    // 0x141c20290: or r12, rax
    r12 = t78;

    // 0x141c2029d: mov rax, r10
    rax = v4021;

    // 0x141c202a0: and rax, rcx
    rax = t79;

    // 0x141c202aa: mov rdx, r10
    rdx = v4021;

    // 0x141c202b4: shr rdx, 0x26
    rdx = t80;

    // 0x141c202bb: mov rax, rbx
    rax = v4471;

    // 0x141c202cc: add rax, rcx
    rax = v4756;

    // 0x141c202d1: mov r9, qword ptr [rbp - 0x78]
    r9 = v4036;

    // 0x141c202da: lea r8d, [rax + r9]
    r8 = t81;

    // 0x141c202de: mov edx, r8d
    rdx = t81;

    // 0x141c202e1: sub r8d, ecx
    r8 = t81;

    // 0x141c202e4: mov rcx, r9
    rcx = v4822;

    // 0x141c202e7: shr rcx, 0x17
    rcx = t82;

    // 0x141c202eb: mov rsi, rax
    rsi = v4812;

    // 0x141c202f9: mov ebx, r9d
    rbx = t83;

    // 0x141c202fc: and ebx, edi
    rbx = t84;

    // 0x141c202fe: and edx, edi
    rdx = t85;

    // 0x141c20300: and r8d, edi
    r8 = t86;

    // 0x141c20303: mov rcx, r9
    rcx = v4822;

    // 0x141c20306: mov r11, r9
    r11 = v4822;

    // 0x141c20309: shr rcx, 0x18
    rcx = t87;

    // 0x141c2030d: mov r15, rax
    r15 = v4812;

    // 0x141c20314: lea r9d, [r15 + rcx]
    r9 = t88;

    // 0x141c20318: and ecx, edi
    rcx = t89;

    // 0x141c2032d: add r9d, r14d
    r9 = t88;

    // 0x141c20330: mov ebx, r9d
    rbx = t88;

    // 0x141c20333: and ebx, edi
    rbx = t90;

    // 0x141c20335: sub r9d, esi
    r9 = t88;

    // 0x141c20338: sub r9d, r10d
    r9 = t88;

    // 0x141c2033b: and edi, r9d
    rdi = t91;

    // 0x141c2033e: shl r9, 0x18
    r9 = t92;

    // 0x141c20342: or r8, r9
    r8 = t93;

    // 0x141c20345: mov rdx, r11
    rdx = v4908;

    // 0x141c20348: mov r9, r11
    r9 = v4908;

    // 0x141c2034b: shr r9, 0x30
    r9 = t94;

    // 0x141c2034f: mov r11, rax
    r11 = v4812;

    // 0x141c20361: seta dl
    rdx = t95;

    // 0x141c20376: or ecx, edx
    rcx = t96;

    // 0x141c20397: add r11d, r9d
    r11 = t97;

    // 0x141c2039a: add r11d, ecx
    r11 = t98;

    // 0x141c2039d: sub r11d, edi
    r11 = t98;

    // 0x141c203aa: and rax, r8
    rax = t99;

    // 0x141c203ad: shl r11, 0x30
    r11 = t100;

    // 0x141c203b1: or rax, r11
    rax = t101;

    // 0x141c203bb: sub rax, r12
    rax = t102;

    // 0x141c203c3: add rax, r12
    rax = v4731;

    // 0x141c203c6: mov rcx, qword ptr [rbp - 8]
    rcx = v4368;

    // 0x141c203ca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4492;

    // 0x141c203dc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2851;

    // 0x141c203e0: mov rdx, rdi
    rdx = v5285;

    // 0x141c203e3: xor rdx, rax
    rdx = v5283;

    // 0x141c203ea: mov rcx, rdx
    rcx = v5296;

    // 0x141c203f1: mov rsi, rdx
    rsi = v5296;

    // 0x141c20406: mov r9, rsi
    r9 = v5336;

    // 0x141c20417: mov rsi, rdi
    rsi = v5285;

    // 0x141c2041a: mov r10, rdi
    r10 = v5285;

    // 0x141c2041d: xor rsi, rdx
    rsi = v5356;

    // 0x141c20424: mov rcx, rsi
    rcx = v5369;

    // 0x141c2042b: mov rax, rsi
    rax = v5369;

    // 0x141c20442: mov r8, r10
    r8 = v5360;

    // 0x141c20445: xor r8, rdi
    r8 = v5405;

    // 0x141c2044c: mov rcx, r8
    rcx = v5416;

    // 0x141c20453: mov rsi, r8
    rsi = v5416;

    // 0x141c20475: mov rdi, r10
    rdi = v5360;

    // 0x141c20478: xor rdi, rdx
    rdi = v5467;

    // 0x141c2047f: mov rcx, rdi
    rcx = v5478;

    // 0x141c20486: mov r8, rdi
    r8 = v5478;

    // 0x141c204b7: mov r8, rdx
    r8 = v5543;

    // 0x141c204cb: mov rsi, r10
    rsi = v5360;

    // 0x141c204ce: xor rsi, rdx
    rsi = v5563;

    // 0x141c204d5: mov rcx, rsi
    rcx = v5574;

    // 0x141c204dc: mov rdi, rsi
    rdi = v5574;

    // 0x141c20539: sub r11, rax
    r11 = v5695;

    // 0x141c2053c: imul r11, rcx
    r11 = v5697;

    // 0x141c2054a: xor r13, rdx
    r13 = t103;

    // 0x141c2054d: imul r13, rdx
    r13 = t104;

    // 0x141c20551: mov rcx, r13
    rcx = v5718;

    // 0x141c20554: shr rcx, 0x3c
    rcx = t105;

    // 0x141c20558: mov rsi, r13
    rsi = v5718;

    // 0x141c2055b: shr rsi, 0x20
    rsi = t106;

    // 0x141c2055f: shr rsi, cl
    rsi = t107;

    // 0x141c20562: add r11, rax
    r11 = v5705;

    // 0x141c20565: xor rsi, r13
    rsi = t108;

    // 0x141c20568: imul rsi, rdx
    rsi = t109;

    // 0x141c2056c: xor rsi, qword ptr [rbp - 0x28]
    rsi = t110;

    // 0x141c20577: mov rax, rsi
    rax = v5766;

    // 0x141c2057a: sub rax, r11
    rax = t111;

    // 0x141c20587: add r10, rax
    r10 = t112;

    // 0x141c20594: mov r14, qword ptr [rbp - 0x48]
    r14 = v4049;

    // 0x141c20598: mov rdi, r14
    rdi = v5806;

    // 0x141c2059b: xor rdi, rax
    rdi = t113;

    // 0x141c2059e: imul rdi, rax
    rdi = t114;

    // 0x141c205a2: mov rcx, rdi
    rcx = v5817;

    // 0x141c205a5: shr rcx, 0x3c
    rcx = t115;

    // 0x141c205a9: mov rdx, rdi
    rdx = v5817;

    // 0x141c205ac: shr rdx, 0x20
    rdx = t116;

    // 0x141c205b0: shr rdx, cl
    rdx = t117;

    // 0x141c205b3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3462;

    // 0x141c205b7: and esi, ebx
    rsi = t118;

    // 0x141c205bd: xor rdx, rdi
    rdx = t119;

    // 0x141c205c0: imul rdx, rax
    rdx = t120;

    // 0x141c205ce: mov rdi, r14
    rdi = v5806;

    // 0x141c205d1: xor rdi, rax
    rdi = t121;

    // 0x141c205d4: imul rdi, rax
    rdi = t122;

    // 0x141c205d8: mov rcx, rdi
    rcx = v5889;

    // 0x141c205db: shr rcx, 0x3c
    rcx = t123;

    // 0x141c205df: mov r8, rdi
    r8 = v5889;

    // 0x141c205e2: shr r8, 0x20
    r8 = t124;

    // 0x141c205e6: shr r8, cl
    r8 = t125;

    // 0x141c205e9: xor r8, rdi
    r8 = t126;

    // 0x141c205ec: imul r8, rax
    r8 = t127;

    // 0x141c205f0: xor r8, rdx
    r8 = t128;

    // 0x141c205fd: xor rdi, r8
    rdi = t129;

    // 0x141c2060a: mov r8, r14
    r8 = v5806;

    // 0x141c2060d: xor r8, rax
    r8 = t130;

    // 0x141c20610: imul r8, rax
    r8 = t131;

    // 0x141c20614: mov rcx, r8
    rcx = v5956;

    // 0x141c20617: shr rcx, 0x3c
    rcx = t132;

    // 0x141c2061b: mov r9, r8
    r9 = v5956;

    // 0x141c2061e: shr r9, 0x20
    r9 = t133;

    // 0x141c20622: shr r9, cl
    r9 = t134;

    // 0x141c20625: xor r9, r8
    r9 = t135;

    // 0x141c20628: imul r9, rax
    r9 = t136;

    // 0x141c2062c: xor r9, rdx
    r9 = t137;

    // 0x141c20639: xor rcx, r9
    rcx = t138;

    // 0x141c2063c: imul r10, rsi
    r10 = t139;

    // 0x141c20640: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3515;

    // 0x141c20649: lea rax, [r11 + r10]
    rax = t140;

    // 0x141c2064d: mov r13, r10
    r13 = v6012;

    // 0x141c20661: sub r15, rax
    r15 = t141;

    // 0x141c20664: neg rax
    rax = t142;

    // 0x141c20673: or rcx, rdi
    rcx = t143;

    // 0x141c20676: sete dil
    rdi = t144;

    // 0x141c20684: mov r10, r14
    r10 = v5806;

    // 0x141c20687: xor r10, r8
    r10 = t145;

    // 0x141c2068a: imul r10, r8
    r10 = t146;

    // 0x141c2068e: mov rcx, r10
    rcx = v6097;

    // 0x141c20691: shr rcx, 0x3c
    rcx = t147;

    // 0x141c20695: mov rbx, r10
    rbx = v6097;

    // 0x141c20698: shr rbx, 0x20
    rbx = t148;

    // 0x141c2069c: shr rbx, cl
    rbx = t149;

    // 0x141c2069f: and dil, sil
    rdi = t150;

    // 0x141c206a2: xor rbx, r10
    rbx = t151;

    // 0x141c206a5: imul rbx, r8
    rbx = t152;

    // 0x141c206a9: xor rbx, rdx
    rbx = t153;

    // 0x141c206bb: sete sil
    rsi = t154;

    // 0x141c206bf: mov r9, rsi
    r9 = v6168;

    // 0x141c206cc: mov rsi, r14
    rsi = v5806;

    // 0x141c206cf: xor rsi, r8
    rsi = t155;

    // 0x141c206d2: imul rsi, r8
    rsi = t156;

    // 0x141c206d6: mov rcx, rsi
    rcx = v6183;

    // 0x141c206d9: shr rcx, 0x3c
    rcx = t157;

    // 0x141c206dd: mov rbx, rsi
    rbx = v6183;

    // 0x141c206e0: shr rbx, 0x20
    rbx = t158;

    // 0x141c206e4: shr rbx, cl
    rbx = t159;

    // 0x141c206f2: xor rbx, rsi
    rbx = t160;

    // 0x141c206f5: imul rbx, r8
    rbx = t161;

    // 0x141c206f9: xor rbx, rdx
    rbx = t162;

    // 0x141c206fc: mov rcx, rbx
    rcx = v6243;

    // 0x141c206ff: sub rcx, r11
    rcx = t163;

    // 0x141c20702: sub rcx, r13
    rcx = t164;

    // 0x141c20705: sub rcx, r15
    rcx = v6260;

    // 0x141c20712: add r8, rcx
    r8 = t165;

    // 0x141c20724: sub rax, rcx
    rax = v6052;

    // 0x141c20731: add rdi, rax
    rdi = t166;

    // 0x141c2073e: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4006;

    // 0x141c20745: mov r14, r10
    r14 = v6323;

    // 0x141c2074f: mov rcx, r14
    rcx = v6334;

    // 0x141c20756: mov rsi, r14
    rsi = v6334;

    // 0x141c2076d: mov rax, r10
    rax = v6323;

    // 0x141c20777: mov rcx, rax
    rcx = v6381;

    // 0x141c2077e: mov r14, rax
    r14 = v6381;

    // 0x141c207a0: mov rdx, r10
    rdx = v6323;

    // 0x141c207aa: mov rcx, rdx
    rcx = v6443;

    // 0x141c207b1: mov r9, rdx
    r9 = v6443;

    // 0x141c207ec: mov r9, r10
    r9 = v6323;

    // 0x141c207f6: mov rcx, r9
    rcx = v6526;

    // 0x141c207fd: mov r14, r9
    r14 = v6526;

    // 0x141c2081e: mov r9, qword ptr [rbp - 0x20]
    r9 = v4404;

    // 0x141c20825: mov r14, qword ptr [rbp - 0x70]
    r14 = v2798;

    // 0x141c20851: mov r9, r10
    r9 = v6323;

    // 0x141c2085b: mov rcx, r9
    rcx = v6641;

    // 0x141c20862: mov rdx, r9
    rdx = v6641;

    // 0x141c20876: mov rax, rdx
    rax = v6681;

    // 0x141c2087c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6012;

    // 0x141c20883: sub rax, rsi
    rax = t167;

    // 0x141c20886: sub rax, r15
    rax = v6700;

    // 0x141c20889: sub rax, r8
    rax = v6708;

    // 0x141c2088c: sub rax, rdi
    rax = v6716;

    // 0x141c20899: add rcx, rax
    rcx = t168;

    // 0x141c208a3: add r11, rsi
    r11 = t169;

    // 0x141c208a6: add r11, qword ptr [rbp - 0xa8]
    r11 = v6750;

    // 0x141c208ad: add r11, rdi
    r11 = v6758;

    // 0x141c208ba: add rax, r11
    rax = t170;

    // 0x141c208bd: mov r10, r13
    r10 = v6623;

    // 0x141c208c4: add rax, rcx
    rax = v6776;

    // 0x141c208cb: mov rdi, r14
    rdi = v6586;

    // 0x141c208d5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3993;

    // 0x141c208d9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4023;

    // 0x141c208dd: sub r8, rsi
    r8 = t171;

    // 0x141c208ea: mov r11, qword ptr [rbp - 0x10]
    r11 = v6214;

    // 0x141c208ee: mov rax, r11
    rax = v6854;

    // 0x141c208f1: or rax, rcx
    rax = v6836;

    // 0x141c208f4: imul rax, r8
    rax = v6826;

    // 0x141c208f8: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4019;

    // 0x141c208ff: mov rcx, r9
    rcx = v6869;

    // 0x141c20902: sub rcx, rsi
    rcx = t172;

    // 0x141c20905: add rsi, rax
    rsi = t173;

    // 0x141c20908: sub rcx, rax
    rcx = t174;

    // 0x141c2090b: sub r8, rax
    r8 = t175;

    // 0x141c2090e: mov r15, qword ptr [rbp - 0x38]
    r15 = v6595;

    // 0x141c20916: add rsi, rcx
    rsi = v6881;

    // 0x141c20919: mov rax, r8
    rax = v6897;

    // 0x141c2091c: sub rax, rcx
    rax = v6919;

    // 0x141c20923: add rax, rsi
    rax = v6911;

    // 0x141c20937: mov rax, r9
    rax = v6869;

    // 0x141c2093a: sub rax, rsi
    rax = t176;

    // 0x141c20947: add rdi, rax
    rdi = t177;

    // 0x141c20957: mov rcx, qword ptr [rbp - 8]
    rcx = v5651;

    // 0x141c20972: or r13, r15
    r13 = v6905;

    // 0x141c20975: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3573;

    // 0x141c2097c: mov r9, qword ptr [rbp - 0x28]
    r9 = v6060;

    // 0x141c20980: or rsi, r9
    rsi = v7048;

    // 0x141c20983: or rsi, rcx
    rsi = v7000;

    // 0x141c20986: or rsi, r13
    rsi = v7039;

    // 0x141c20989: or rsi, r11
    rsi = v6854;

    // 0x141c2098c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5849;

    // 0x141c20990: or rsi, rcx
    rsi = v7078;

    // 0x141c20993: imul rdi, rsi
    rdi = t178;

    // 0x141c20997: add rax, rdi
    rax = v7087;

    // 0x141c2099e: mov r14, qword ptr [rbp - 0x80]
    r14 = v4161;

    // 0x141c209a2: mov rax, r14
    rax = v7110;

    // 0x141c209ab: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4296;

    // 0x141c209b2: or rdi, rax
    rdi = v7121;

    // 0x141c209bf: imul rax, rdi
    rax = v7130;

    // 0x141c209c3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2851;

    // 0x141c209c7: sub rax, r8
    rax = v7132;

    // 0x141c209ca: imul rax, qword ptr [rbp - 0x40]
    rax = v7138;

    // 0x141c209dd: add r8, rax
    r8 = v7146;

    // 0x141c209e3: imul rdi, rcx
    rdi = t179;

    // 0x141c209e7: add r8, rdi
    r8 = t180;

    // 0x141c209ea: add rdi, rax
    rdi = t181;

    // 0x141c209ed: sub r12, r8
    r12 = t182;

    // 0x141c209f4: add rdi, r12
    rdi = v7184;

    // 0x141c209f7: add r12, r8
    r12 = v7176;

    // 0x141c209fa: neg rdi
    rdi = t183;

    // 0x141c209fd: mov rax, rdi
    rax = v7220;

    // 0x141c20a04: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5230;

    // 0x141c20a0b: sub rcx, r12
    rcx = t184;

    // 0x141c20a0e: sub rcx, rax
    rcx = v7236;

    // 0x141c20a11: sub rdi, rax
    rdi = v7220;

    // 0x141c20a14: add r12, rax
    r12 = v7212;

    // 0x141c20a1b: sub rdi, rcx
    rdi = v7252;

    // 0x141c20a1e: add r12, rcx
    r12 = v7260;

    // 0x141c20a25: add r12, rdi
    r12 = v7280;

    // 0x141c20a32: mov r8, r14
    r8 = v7110;

    // 0x141c20a38: add rax, rax
    rax = v7304;

    // 0x141c20a45: lea r11, [r14 + rdi]
    r11 = v7319;

    // 0x141c20a49: mov r15, r11
    r15 = v7321;

    // 0x141c20a4c: sub r11, rax
    r11 = v7321;

    // 0x141c20a5c: mov rcx, r14
    rcx = v7110;

    // 0x141c20aa8: mov rdi, qword ptr [rbp - 8]
    rdi = v7000;

    // 0x141c20aac: or rdi, qword ptr [rbp - 0x88]
    rdi = v3573;

    // 0x141c20ab3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4021;

    // 0x141c20aba: add r11, rax
    r11 = t185;

    // 0x141c20abd: or rdi, qword ptr [rbp - 0x18]
    rdi = v5849;

    // 0x141c20ac1: imul rdi, r11
    rdi = t186;

    // 0x141c20ac5: add r9, rdi
    r9 = t187;

    // 0x141c20ac8: mov r14, qword ptr [rbp - 0x78]
    r14 = v4036;

    // 0x141c20acc: add rax, r14
    rax = t188;

    // 0x141c20acf: sub rax, rdi
    rax = t189;

    // 0x141c20ad2: sub r11, rdi
    r11 = t190;

    // 0x141c20ada: add r9, rax
    r9 = v7472;

    // 0x141c20add: sub r11, rax
    r11 = v7498;

    // 0x141c20ae0: or r13, qword ptr [rbp - 0x10]
    r13 = v6214;

    // 0x141c20ae8: add r11, r9
    r11 = v7510;

    // 0x141c20af5: mov r15, qword ptr [rbp - 0x80]
    r15 = v4161;

    // 0x141c20af9: mov rdi, r15
    rdi = v7547;

    // 0x141c20aff: add rdi, rdi
    rdi = v7551;

    // 0x141c20b02: add r15, rax
    r15 = v7545;

    // 0x141c20b05: mov r9, r15
    r9 = v7566;

    // 0x141c20b08: sub r15, rdi
    r15 = v7566;

    // 0x141c20b27: mov rax, qword ptr [rbp - 0xe8]
    rax = v2673;

    // 0x141c20b2e: mov r8, qword ptr [rbp - 0x20]
    r8 = v6790;

    // 0x141c20b35: mov r8, qword ptr [rbp - 0x30]
    r8 = v6933;

    // 0x141c20b3d: mov r8, qword ptr [rbp - 0x58]
    r8 = v7091;

    // 0x141c20b53: mov r12, rax
    r12 = v7637;

    // 0x141c20b84: add rdi, qword ptr [rbp - 0x108]
    rdi = t191;

    // 0x141c20b8b: imul rdi, rsi
    rdi = t192;

    // 0x141c20b8f: add rdi, rax
    rdi = t193;

    // 0x141c20ba4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2798;

    // 0x141c20bab: sub r14, rax
    r14 = t194;

    // 0x141c20bb8: add rcx, r14
    rcx = t195;

    // 0x141c20bbb: or r13, qword ptr [rbp - 0x60]
    r13 = v6836;

    // 0x141c20bcc: imul rcx, r13
    rcx = v7804;

    // 0x141c20bd0: add rsi, rcx
    rsi = t196;

    // 0x141c20be8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x141c20bef: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4062;

    // 0x141c20bf6: sub rcx, rsi
    rcx = t197;

    // 0x141c20bf9: sub rcx, rax
    rcx = t198;

    // 0x141c20bfc: mov rdi, rcx
    rdi = v7873;

    // 0x141c20c09: add rcx, rdi
    rcx = t199;

    // 0x141c20c0c: imul rcx, r13
    rcx = v7885;

    // 0x141c20c20: add rsi, rcx
    rsi = t200;

    // 0x141c20c35: mov r9, qword ptr [rbp - 0x90]
    r9 = v3980;

    // 0x141c20c3f: mov r8, qword ptr [rbp - 0x98]
    r8 = v3937;

    // 0x141c20c54: sub rax, rcx
    rax = v7952;

    // 0x141c20c57: mov r10, qword ptr [rbp - 0x40]
    r10 = v5677;

    // 0x141c20c5b: imul rax, r10
    rax = v7954;

    // 0x141c20c5f: add rax, rcx
    rax = v7964;

    // 0x141c20c62: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5766;

    // 0x141c20c69: sub rsi, rax
    rsi = t201;

    // 0x141c20c76: add rcx, rsi
    rcx = t202;

    // 0x141c20c79: mov r14, qword ptr [rbp - 0x18]
    r14 = v5849;

    // 0x141c20c7d: imul rcx, r14
    rcx = t203;

    // 0x141c20c81: sub rbx, rax
    rbx = t204;

    // 0x141c20c84: sub rbx, rcx
    rbx = t205;

    // 0x141c20c91: add rsi, rbx
    rsi = t206;

    // 0x141c20c94: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6214;

    // 0x141c20c9f: sub rdx, rcx
    rdx = t207;

    // 0x141c20ca2: sub rdx, rsi
    rdx = v8042;

    // 0x141c20caf: add rdi, rdx
    rdi = t208;

    // 0x141c20cb5: add rax, rcx
    rax = t209;

    // 0x141c20cb8: add rax, rsi
    rax = v8076;

    // 0x141c20cc5: add rcx, rax
    rcx = t210;

    // 0x141c20cc8: mov r11, qword ptr [rbp - 0x48]
    r11 = v6623;

    // 0x141c20cd0: add rcx, rdi
    rcx = v8094;

    // 0x141c20d0c: add rax, rcx
    rax = v8162;

    // 0x141c20d0f: imul rax, r10
    rax = v8164;

    // 0x141c20d23: imul rdx, r14
    rdx = t211;

    // 0x141c20d27: sub rcx, rdx
    rcx = t212;

    // 0x141c20d34: add rsi, rcx
    rsi = t213;

    // 0x141c20d3c: sub rcx, rsi
    rcx = v8198;

    // 0x141c20d49: add rdi, rcx
    rdi = t214;

    // 0x141c20d50: sub rcx, rdi
    rcx = v8220;

    // 0x141c20d5d: add r8, rcx
    r8 = t215;

    // 0x141c20d65: sub rcx, r8
    rcx = v8242;

    // 0x141c20d73: add rax, rdx
    rax = t216;

    // 0x141c20d76: add rax, rsi
    rax = v8284;

    // 0x141c20d79: add rax, rdi
    rax = v8292;

    // 0x141c20d7c: add rax, r8
    rax = v8300;

    // 0x141c20d7f: add rax, rcx
    rax = v8308;

    // 0x141c20d8c: add rcx, rax
    rcx = t217;

    // 0x141c20d8f: add rcx, qword ptr [rbp - 0x20]
    rcx = t218;

    // 0x141c20d9a: pop rbp
    rbp = v2057;

    // 0x1418603c7: mov rbp, rsp
    rbp = v8355;

    // 0x1418603d1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1418603dd: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x1418603e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8108;

    // 0x1418603f7: xor rax, r15
    rax = t219;

    // 0x141860409: seta sil
    rsi = t220;

    // 0x141860414: mov r9, rdi
    r9 = v8422;

    // 0x14186041a: mov rcx, r9
    rcx = v8426;

    // 0x14186041d: sub rcx, rax
    rcx = t221;

    // 0x14186042a: add rdx, rcx
    rdx = t222;

    // 0x14186042d: imul rdx, rsi
    rdx = t223;

    // 0x141860431: add rax, r8
    rax = t224;

    // 0x141860434: add rax, rdx
    rax = t225;

    // 0x141860441: mov r11, r13
    r11 = v8390;

    // 0x141860444: xor r11, r10
    r11 = t226;

    // 0x141860447: imul r11, r10
    r11 = t227;

    // 0x14186044b: mov rcx, r11
    rcx = v8485;

    // 0x14186044e: shr rcx, 0x3c
    rcx = t228;

    // 0x141860452: mov rdx, r11
    rdx = v8485;

    // 0x141860455: shr rdx, 0x20
    rdx = t229;

    // 0x141860459: shr rdx, cl
    rdx = t230;

    // 0x141860466: mov r14, r13
    r14 = v8390;

    // 0x141860469: xor r14, rbx
    r14 = t231;

    // 0x14186046c: imul r14, rbx
    r14 = t232;

    // 0x141860470: mov rcx, r14
    rcx = v8525;

    // 0x141860473: shr rcx, 0x3c
    rcx = t233;

    // 0x141860477: mov r8, r14
    r8 = v8525;

    // 0x14186047a: shr r8, 0x20
    r8 = t234;

    // 0x14186047e: shr r8, cl
    r8 = t235;

    // 0x141860481: xor rdx, r11
    rdx = t236;

    // 0x141860484: imul rdx, r10
    rdx = t237;

    // 0x141860488: xor r8, r14
    r8 = t238;

    // 0x14186048b: imul r8, rbx
    r8 = t239;

    // 0x14186048f: xor rdx, r8
    rdx = t240;

    // 0x14186049c: xor r10, rdx
    r10 = t241;

    // 0x1418604ad: mov r11, r13
    r11 = v8390;

    // 0x1418604b0: xor r11, rdx
    r11 = t242;

    // 0x1418604b3: imul r11, rdx
    r11 = t243;

    // 0x1418604b7: mov rcx, r11
    rcx = v8614;

    // 0x1418604ba: shr rcx, 0x3c
    rcx = t244;

    // 0x1418604be: mov rbx, r11
    rbx = v8614;

    // 0x1418604c1: shr rbx, 0x20
    rbx = t245;

    // 0x1418604c5: shr rbx, cl
    rbx = t246;

    // 0x1418604c8: xor rbx, r11
    rbx = t247;

    // 0x1418604cb: mov ecx, r15d
    rcx = t248;

    // 0x1418604ce: and ecx, esi
    rcx = t249;

    // 0x1418604d0: mov r14, rcx
    r14 = v8654;

    // 0x1418604d7: imul rbx, rdx
    rbx = t250;

    // 0x1418604db: xor rbx, r8
    rbx = t251;

    // 0x1418604e8: xor rcx, rbx
    rcx = t252;

    // 0x1418604eb: or rcx, r10
    rcx = t253;

    // 0x1418604ee: sete dl
    rdx = t254;

    // 0x1418604fb: mov r11, r13
    r11 = v8390;

    // 0x1418604fe: xor r11, r10
    r11 = t255;

    // 0x141860501: imul r11, r10
    r11 = t256;

    // 0x141860505: mov rcx, r11
    rcx = v8714;

    // 0x141860508: shr rcx, 0x3c
    rcx = t257;

    // 0x14186050c: mov rbx, r11
    rbx = v8714;

    // 0x14186050f: shr rbx, 0x20
    rbx = t258;

    // 0x141860513: shr rbx, cl
    rbx = t259;

    // 0x141860516: xor rbx, r11
    rbx = t260;

    // 0x141860519: mov ecx, esi
    rcx = t261;

    // 0x14186051b: and cl, dl
    rcx = t262;

    // 0x14186051d: imul rbx, r10
    rbx = t263;

    // 0x141860521: xor rbx, r8
    rbx = t264;

    // 0x141860536: sete dl
    rdx = t265;

    // 0x141860539: movzx ecx, cl
    rcx = t266;

    // 0x14186053c: and edx, ecx
    rdx = t267;

    // 0x141860542: or rdx, r14
    rdx = t268;

    // 0x141860553: imul rcx, rdx
    rcx = t269;

    // 0x141860561: add rdx, rcx
    rdx = t270;

    // 0x141860564: imul rdx, qword ptr [r12 + 0xf0]
    rdx = t271;

    // 0x141860574: mov rbx, qword ptr [r12]
    rbx = v7639;

    // 0x14186057c: mov rcx, qword ptr [r12 + 8]
    rcx = v7652;

    // 0x141860585: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14186058e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7665;

    // 0x141860597: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418605a3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1418605ab: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1418605b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7915;

    // 0x1418605de: xor rax, r15
    rax = t272;

    // 0x1418605e4: mov rcx, rdi
    rcx = v8963;

    // 0x1418605e7: sub rcx, rax
    rcx = t273;

    // 0x1418605f4: add rdx, rcx
    rdx = t274;

    // 0x1418605f7: imul rdx, rsi
    rdx = t275;

    // 0x1418605fb: add rax, r10
    rax = t276;

    // 0x1418605fe: add rax, rdx
    rax = t277;

    // 0x141860619: xor rdx, r15
    rdx = t278;

    // 0x14186061c: sub rdi, rdx
    rdi = t279;

    // 0x141860629: add rax, rdi
    rax = t280;

    // 0x14186062c: imul rax, rsi
    rax = t281;

    // 0x141860637: add rdx, r10
    rdx = t282;

    // 0x14186063a: add rdx, rax
    rdx = t283;

    // 0x141860647: xor rcx, r15
    rcx = t284;

    // 0x14186064a: sub r9, rcx
    r9 = t285;

    // 0x141860657: add rax, r9
    rax = t286;

    // 0x14186065a: imul rax, rsi
    rax = t287;

    // 0x14186065e: add rcx, qword ptr [rbp - 0x10]
    rcx = t288;

    // 0x141860662: add rcx, rax
    rcx = t289;

    // 0x141860673: xor rax, r15
    rax = t290;

    // 0x141860687: add rcx, rax
    rcx = t291;

    // 0x141860698: mov rsi, r14
    rsi = v9013;

    // 0x14186069b: xor rsi, rax
    rsi = v9180;

    // 0x1418606a2: mov rcx, rsi
    rcx = v9191;

    // 0x1418606a9: mov rdi, rsi
    rdi = v9191;

    // 0x1418606c0: mov r10, r14
    r10 = v9013;

    // 0x1418606c3: xor r10, r9
    r10 = v9227;

    // 0x1418606ca: mov rcx, r10
    rcx = v9238;

    // 0x1418606d1: mov rsi, r10
    rsi = v9238;

    // 0x1418606f3: mov r10, r14
    r10 = v9013;

    // 0x1418606f6: xor r10, r9
    r10 = v9289;

    // 0x1418606fd: mov rcx, r10
    rcx = v9300;

    // 0x141860704: mov r11, r10
    r11 = v9300;

    // 0x14186073c: mov r10, r14
    r10 = v9013;

    // 0x14186073f: xor r10, rdi
    r10 = v9366;

    // 0x141860746: mov rcx, r10
    rcx = v9377;

    // 0x14186074d: mov r11, r10
    r11 = v9377;

    // 0x141860781: mov r10, r14
    r10 = v9013;

    // 0x141860784: xor r10, r9
    r10 = v9449;

    // 0x14186078b: mov rcx, r10
    rcx = v9460;

    // 0x141860792: mov r11, r10
    r11 = v9460;

    // 0x1418607d7: mov r9, rcx
    r9 = v9547;

    // 0x1418607e4: sub rdx, rax
    rdx = v9560;

    // 0x1418607f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8390;

    // 0x1418607f5: xor rdi, rsi
    rdi = t292;

    // 0x1418607f8: imul rdi, rsi
    rdi = t293;

    // 0x1418607fc: mov rcx, rdi
    rcx = v9581;

    // 0x1418607ff: shr rcx, 0x3c
    rcx = t294;

    // 0x141860803: mov r10, rdi
    r10 = v9581;

    // 0x141860806: shr r10, 0x20
    r10 = t295;

    // 0x14186080a: shr r10, cl
    r10 = t296;

    // 0x14186080d: imul rdx, qword ptr [rbp - 8]
    rdx = t297;

    // 0x141860812: xor r10, rdi
    r10 = t298;

    // 0x141860815: imul r10, rsi
    r10 = t299;

    // 0x141860819: xor r10, r8
    r10 = t300;

    // 0x14186081c: mov rcx, r10
    rcx = v9625;

    // 0x14186081f: sub rcx, rax
    rcx = v9632;

    // 0x141860822: sub rcx, rdx
    rcx = t301;

    // 0x14186082f: add rsi, rcx
    rsi = t302;

    // 0x141860832: add rax, rbx
    rax = v8857;

    // 0x141860835: add rax, rdx
    rax = t303;

    // 0x141860842: add rcx, rax
    rcx = t304;

    // 0x141860845: imul rsi, qword ptr [rbp - 0x30]
    rsi = t305;

    // 0x14186084a: add rcx, rsi
    rcx = t306;

    // 0x141860851: mov ecx, r15d
    rcx = t307;

    // 0x141860854: xor cl, 0x85
    rcx = t308;

    // 0x141860857: add cl, 0xa0
    rcx = t309;

    // 0x14186085a: mov rax, r14
    rax = v9013;

    // 0x141860860: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8870;

    // 0x141860864: sub rcx, rax
    rcx = v9736;

    // 0x141860867: or r9, qword ptr [rbp - 0x38]
    r9 = v8808;

    // 0x14186086f: imul rcx, r9
    rcx = t310;

    // 0x141860873: add rcx, rax
    rcx = v9764;

    // 0x14186087a: mov rax, qword ptr [rbp - 0x20]
    rax = v8883;

    // 0x14186087e: sub rax, r13
    rax = t311;

    // 0x141860881: imul rax, r9
    rax = t312;

    // 0x141860885: add rax, r13
    rax = t313;

    // 0x14186088c: mov rax, qword ptr [rbp - 0x28]
    rax = v8896;

    // 0x141860890: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8941;

    // 0x141860894: sub rax, rcx
    rax = v9820;

    // 0x141860897: imul rax, r9
    rax = t314;

    // 0x14186089b: add rax, rcx
    rax = v9832;

    // 0x1418608a5: mov r15, qword ptr [rbp - 0x80]
    r15 = v8909;

    // 0x1418608a9: or eax, r15d
    rax = t315;

    // 0x1418608ac: lea r8d, [r14 + r15]
    r8 = t316;

    // 0x1418608b0: mov ebx, r8d
    rbx = t316;

    // 0x1418608c0: and ebx, edi
    rbx = t317;

    // 0x1418608c5: mov rcx, r14
    rcx = v9013;

    // 0x1418608d2: mov rdx, r15
    rdx = v9857;

    // 0x1418608d5: shr rdx, 0x1f
    rdx = t318;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    r11 = t319;

    // 0x1418608dd: or ecx, edx
    rcx = t320;

    // 0x1418608e3: seta sil
    rsi = t321;

    // 0x1418608ec: seta al
    rax = t322;

    // 0x1418608f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v9112;

    // 0x1418608fd: mov r12, qword ptr [rbp - 0x70]
    r12 = v9161;

    // 0x141860905: add r11d, esi
    r11 = t323;

    // 0x141860908: mov ebx, r11d
    rbx = t323;

    // 0x14186090b: and ebx, edi
    rbx = t324;

    // 0x14186090d: sub r11d, ecx
    r11 = t325;

    // 0x141860910: sub r11d, eax
    r11 = t326;

    // 0x141860913: and edi, r11d
    rdi = t327;

    // 0x141860916: shl r11, 0x1f
    r11 = t328;

    // 0x14186091a: or r8, r11
    r8 = v10040;

    // 0x14186091d: shr r15, 0x3e
    r15 = t329;

    // 0x141860928: or r11b, r15b
    r11 = t330;

    // 0x14186092e: seta r9b
    r9 = t331;

    // 0x141860932: add edx, esi
    rdx = t332;

    // 0x14186093a: sete dl
    rdx = t333;

    // 0x14186093d: and sil, dl
    rsi = t334;

    // 0x141860940: or sil, r9b
    rsi = t335;

    // 0x141860945: mov r12, qword ptr [rbp - 0x58]
    r12 = v7700;

    // 0x141860949: mov r9, qword ptr [rbp - 0x48]
    r9 = v9690;

    // 0x141860951: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9768;

    // 0x14186095a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9801;

    // 0x141860963: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9836;

    // 0x14186096c: seta dl
    rdx = t336;

    // 0x14186096f: add ecx, eax
    rcx = t337;

    // 0x141860971: neg ecx
    rcx = t338;

    // 0x141860979: sete cl
    rcx = t339;

    // 0x14186097c: add r14b, r15b
    r14 = t330;

    // 0x14186097f: add r14b, sil
    r14 = t340;

    // 0x141860982: and al, cl
    rax = t341;

    // 0x141860984: or al, dl
    rax = t342;

    // 0x141860986: add al, r11b
    rax = t343;

    // 0x141860989: sub r14b, al
    r14 = t344;

    // 0x141860996: and rax, r8
    rax = t345;

    // 0x141860999: movzx ecx, r14b
    rcx = t346;

    // 0x14186099d: shl rcx, 0x3e
    rcx = t347;

    // 0x1418609a1: or rax, rcx
    rax = t348;

    // 0x1418609a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8390;

    // 0x1418609a8: sub rcx, rax
    rcx = t349;

    // 0x1418609ab: mov rdx, qword ptr [rbp - 8]
    rdx = v9746;

    // 0x1418609af: imul rcx, rdx
    rcx = t350;

    // 0x1418609b3: add rcx, rax
    rcx = t351;

    // 0x1418609be: mov rax, qword ptr [rbp - 0x98]
    rax = v8842;

    // 0x1418609cd: mov rax, qword ptr [rbp - 0x90]
    rax = v8926;

    // 0x1418609d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9530;

    // 0x1418609d8: sub rax, rcx
    rax = v10331;

    // 0x1418609db: imul rax, rdx
    rax = t352;

    // 0x1418609df: add rax, rcx
    rax = v10343;

    // 0x1418609f4: xor rax, qword ptr [rbp - 0x50]
    rax = t353;

    // 0x141860a02: add rcx, rax
    rcx = t354;

    // 0x141860a17: add rax, r10
    rax = t355;

    // 0x141860a1a: imul rax, qword ptr [rbp - 0x30]
    rax = t356;

    // 0x141860a1f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8857;

    // 0x141860a23: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8922;

    // 0x141860a2a: add rdx, rsi
    rdx = t357;

    // 0x141860a37: add rcx, rdx
    rcx = t358;

    // 0x141860a3a: add rcx, rax
    rcx = t359;

    // 0x141860a4f: imul rax, qword ptr [rbp - 0x38]
    rax = t360;

    // 0x141860a54: add rax, rsi
    rax = t361;

    // 0x141860a61: add rcx, rax
    rcx = t362;

    // 0x141860a64: add rcx, r9
    rcx = t363;

    // 0x141860a6e: pop rbp
    rbp = v8350;

    // 0x1404706e8: mov rsp, r12
    rsp = v10127;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10142;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10155;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10168;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10299;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10318;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7537;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7764;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7833;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10347;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10515;

    // 0x14014ff7b: mov rax, rcx
    rax = v10509;

    // 0x14014ff88: mov r10, rsi
    r10 = v10643;

    // 0x14014ff8b: imul r10, r8
    r10 = t364;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10651;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t365;

    // 0x14014ff96: mov rcx, r10
    rcx = v10651;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t366;

    // 0x14014ff9d: shr rbx, cl
    rbx = t367;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10565;

    // 0x14014ffa3: xor rbx, r10
    rbx = t368;

    // 0x14014ffa6: imul rbx, r8
    rbx = t369;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t370;

    // 0x14014ffad: shl rax, 0x30
    rax = t371;

    // 0x14014ffb1: or rax, r9
    rax = t372;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t373;

    // 0x14014ffc9: neg rcx
    rcx = t374;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t375;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t376;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t377;

    // 0x14014fff8: imul rdx, rbx
    rdx = t378;

    // 0x140150003: sub r9, rdx
    r9 = t379;

    // 0x140150006: mov rdx, rax
    rdx = v10707;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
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
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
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
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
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
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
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
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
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
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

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
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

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
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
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
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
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

    // 0x1404460db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14146075c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14146076d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c1fc9b: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c1fcd3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2802;

    // 0x141c1fce1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x141c1fd03: mov r10d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x141c1fd09: and r10d, edi
    *(bytes<0>*)<sym> = t465;

    // 0x141c1fd0c: mov r8d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x141c1fd12: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t466;
    *(uint8_t*)0x7fff001fed2e = t467;
    *(uint8_t*)0x7fff001fed2d = t468;
    *(uint8_t*)0x7fff001fed2c = t469;
    *(uint8_t*)0x7fff001fed2b = t470;
    *(uint8_t*)0x7fff001fed2a = t471;
    *(uint8_t*)0x7fff001fed29 = t472;
    *(uint64_t*)0x7fff001fed28 = v2796;

    // 0x141c1fd19: shr r8d, 0xf
    *(bytes<0>*)<sym> = t473;

    // 0x141c1fd1f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2851;

    // 0x141c1fd28: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1fd31: cmp r11w, r10w
    *(bytes<0>*)<sym> = t474;

    // 0x141c1fd45: add r13d, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x141c1fd48: and edi, r13d
    *(bytes<0>*)<sym> = t476;

    // 0x141c1fd4b: shl r13d, 0xf
    *(bytes<0>*)<sym> = t477;

    // 0x141c1fd4f: or r13d, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x141c1fd52: mov r10d, eax
    *(bytes<0>*)<sym> = t479;

    // 0x141c1fd55: shr r10d, 0x1e
    *(bytes<0>*)<sym> = t480;

    // 0x141c1fd60: add r8d, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x141c1fd63: test r8d, 0x7fff
    *(bytes<0>*)<sym> = t481;

    // 0x141c1fd71: cmp bx, di
    *(bytes<0>*)<sym> = t482;

    // 0x141c1fd7b: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c1fd92: movzx ecx, dil
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x141c1fd96: shl ecx, 0x1e
    *(bytes<0>*)<sym> = t485;

    // 0x141c1fd99: and r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t486;

    // 0x141c1fda0: or r13d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x141c1fe3a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t488;
    *(uint8_t*)0x7fff001fee0e = t489;
    *(uint8_t*)0x7fff001fee0d = t490;
    *(uint8_t*)0x7fff001fee0c = t491;
    *(uint8_t*)0x7fff001fee0b = t492;
    *(uint8_t*)0x7fff001fee0a = t493;
    *(uint8_t*)0x7fff001fee09 = t494;
    *(uint64_t*)0x7fff001fee08 = v3220;

    // 0x141c1fe8d: cmp r10, rcx
    *(bytes<0>*)<sym> = t495;

    // 0x141c1fea0: and eax, edi
    *(bytes<0>*)<sym> = t496;

    // 0x141c1fea2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t497;
    *(uint8_t*)0x7fff001fee1e = t498;
    *(uint8_t*)0x7fff001fee1d = t499;
    *(uint8_t*)0x7fff001fee1c = t500;
    *(uint8_t*)0x7fff001fee1b = t501;
    *(uint8_t*)0x7fff001fee1a = t502;
    *(uint8_t*)0x7fff001fee19 = t503;
    *(uint64_t*)0x7fff001fee18 = v3462;

    // 0x141c1feb4: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xfdff70fc41a0f4ad;

    // 0x141c1fec7: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xfdff70fc41a0f4ae;

    // 0x141c1fed0: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3515;

    // 0x141c1fee0: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x12fdd8311c4b9936;

    // 0x141c1fee6: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x141c1fef5: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x12fdd8311c4b9935;

    // 0x141c1fefe: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3573;

    // 0x141c1ffc4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3700;

    // 0x141c20017: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xeff4ad9f7886765c;

    // 0x141c20024: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3937;

    // 0x141c20041: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3961;

    // 0x141c2004c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3980;

    // 0x141c20058: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v3993;

    // 0x141c20061: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v4006;

    // 0x141c2007d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t511;
    *(uint8_t*)0x7fff001fedde = t512;
    *(uint8_t*)0x7fff001feddd = t513;
    *(uint8_t*)0x7fff001feddc = t514;
    *(uint8_t*)0x7fff001feddb = t515;
    *(uint8_t*)0x7fff001fedda = t516;
    *(uint8_t*)0x7fff001fedd9 = t517;
    *(uint64_t*)0x7fff001fedd8 = v4023;

    // 0x141c20089: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t518;
    *(uint8_t*)0x7fff001fedbe = t519;
    *(uint8_t*)0x7fff001fedbd = t520;
    *(uint8_t*)0x7fff001fedbc = t521;
    *(uint8_t*)0x7fff001fedbb = t522;
    *(uint8_t*)0x7fff001fedba = t523;
    *(uint8_t*)0x7fff001fedb9 = t524;
    *(uint64_t*)0x7fff001fedb8 = v4036;

    // 0x141c20095: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t525;
    *(uint8_t*)0x7fff001fedee = t526;
    *(uint8_t*)0x7fff001feded = t527;
    *(uint8_t*)0x7fff001fedec = t528;
    *(uint8_t*)0x7fff001fedeb = t529;
    *(uint8_t*)0x7fff001fedea = t530;
    *(uint8_t*)0x7fff001fede9 = t531;
    *(uint64_t*)0x7fff001fede8 = v4049;

    // 0x141c200a1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t532;
    *(uint8_t*)0x7fff001fed3e = t533;
    *(uint8_t*)0x7fff001fed3d = t534;
    *(uint8_t*)0x7fff001fed3c = t535;
    *(uint8_t*)0x7fff001fed3b = t536;
    *(uint8_t*)0x7fff001fed3a = t537;
    *(uint8_t*)0x7fff001fed39 = t538;
    *(uint64_t*)0x7fff001fed38 = v4062;

    // 0x141c20103: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4161;

    // 0x141c20111: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2798;

    // 0x141c20136: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x141c20158: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4296;

    // 0x141c2016b: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x1;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x141c201a0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4368;

    // 0x141c201b0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xafa6543c25cfb40c;

    // 0x141c201ba: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4404;

    // 0x141c20201: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4492;

    // 0x141c20251: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141c20262: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t539;
    *(uint8_t*)0x7fff001fed6e = t540;
    *(uint8_t*)0x7fff001fed6d = t541;
    *(uint8_t*)0x7fff001fed6c = t542;
    *(uint8_t*)0x7fff001fed6b = t543;
    *(uint8_t*)0x7fff001fed6a = t544;
    *(uint8_t*)0x7fff001fed69 = t545;
    *(uint64_t*)0x7fff001fed68 = v4019;

    // 0x141c2027d: cmp rdx, rdi
    *(bytes<0>*)<sym> = t546;

    // 0x141c20280: adc r12d, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x141c20286: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c202ad: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t548;
    *(uint8_t*)0x7fff001fed5e = t549;
    *(uint8_t*)0x7fff001fed5d = t550;
    *(uint8_t*)0x7fff001fed5c = t551;
    *(uint8_t*)0x7fff001fed5b = t552;
    *(uint8_t*)0x7fff001fed5a = t553;
    *(uint8_t*)0x7fff001fed59 = t554;
    *(uint64_t*)0x7fff001fed58 = v4021;

    // 0x141c202da: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t555;

    // 0x141c202f9: mov ebx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x141c202fc: and ebx, edi
    *(bytes<0>*)<sym> = t556;

    // 0x141c202fe: and edx, edi
    *(bytes<0>*)<sym> = t557;

    // 0x141c20300: and r8d, edi
    *(bytes<0>*)<sym> = t557;

    // 0x141c20314: lea r9d, [r15 + rcx]
    *(bytes<0>*)<sym> = t558;

    // 0x141c20318: and ecx, edi
    *(bytes<0>*)<sym> = t559;

    // 0x141c2031d: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20326: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20333: and ebx, edi
    *(bytes<0>*)<sym> = t560;

    // 0x141c2033b: and edi, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x141c2035f: cmp ecx, ebx
    *(bytes<0>*)<sym> = t562;

    // 0x141c20369: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20376: or ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141c2037a: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20386: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20397: add r11d, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x141c2039a: add r11d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x141c203b4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t566;
    *(uint8_t*)0x7fff001fed7e = t567;
    *(uint8_t*)0x7fff001fed7d = t568;
    *(uint8_t*)0x7fff001fed7c = t569;
    *(uint8_t*)0x7fff001fed7b = t570;
    *(uint8_t*)0x7fff001fed7a = t571;
    *(uint8_t*)0x7fff001fed79 = t572;
    *(uint64_t*)0x7fff001fed78 = v5230;

    // 0x141c203ce: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fed27 = t573;
    *(uint8_t*)0x7fff001fed26 = t574;
    *(uint8_t*)0x7fff001fed25 = t575;
    *(uint8_t*)0x7fff001fed24 = t576;
    *(uint8_t*)0x7fff001fed23 = t577;
    *(uint8_t*)0x7fff001fed22 = t578;
    *(uint8_t*)0x7fff001fed21 = t579;
    *(uint64_t*)0x7fff001fed20 = v5260;

    // 0x141c20409: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5336;

    // 0x141c204ba: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xef;
    *(uint8_t*)0x7fff001fed86 = 0xfd;
    *(uint8_t*)0x7fff001fed85 = 0xdf;
    *(uint8_t*)0x7fff001fed84 = 0xfd;
    *(uint8_t*)0x7fff001fed83 = 0xfa;
    *(uint8_t*)0x7fff001fed82 = 0xb7;
    *(uint8_t*)0x7fff001fed81 = 0x74;
    *(uint64_t*)0x7fff001fed80 = v5543;

    // 0x141c20517: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5651;

    // 0x141c2052b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5677;

    // 0x141c20570: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t580;
    *(uint8_t*)0x7fff001fed76 = t581;
    *(uint8_t*)0x7fff001fed75 = t582;
    *(uint8_t*)0x7fff001fed74 = t583;
    *(uint8_t*)0x7fff001fed73 = t584;
    *(uint8_t*)0x7fff001fed72 = t585;
    *(uint8_t*)0x7fff001fed71 = t586;
    *(uint64_t*)0x7fff001fed70 = v5766;

    // 0x141c205b7: and esi, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x141c205b9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v5849;

    // 0x141c20650: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t595;
    *(uint8_t*)0x7fff001fed96 = t596;
    *(uint8_t*)0x7fff001fed95 = t597;
    *(uint8_t*)0x7fff001fed94 = t598;
    *(uint8_t*)0x7fff001fed93 = t599;
    *(uint8_t*)0x7fff001fed92 = t600;
    *(uint8_t*)0x7fff001fed91 = t601;
    *(uint64_t*)0x7fff001fed90 = v6012;

    // 0x141c2066b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6060;

    // 0x141c206b8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x141c206ee: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6214;

    // 0x141c2071d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6290;

    // 0x141c2082f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6595;

    // 0x141c208c7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t603;
    *(uint8_t*)0x7fff001fee16 = t604;
    *(uint8_t*)0x7fff001fee15 = t605;
    *(uint8_t*)0x7fff001fee14 = t606;
    *(uint8_t*)0x7fff001fee13 = t607;
    *(uint8_t*)0x7fff001fee12 = t608;
    *(uint8_t*)0x7fff001fee11 = t609;
    *(uint64_t*)0x7fff001fee10 = v6790;

    // 0x141c208e6: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6836;

    // 0x141c20926: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t610;
    *(uint8_t*)0x7fff001fee06 = t611;
    *(uint8_t*)0x7fff001fee05 = t612;
    *(uint8_t*)0x7fff001fee04 = t613;
    *(uint8_t*)0x7fff001fee03 = t614;
    *(uint8_t*)0x7fff001fee02 = t615;
    *(uint8_t*)0x7fff001fee01 = t616;
    *(uint64_t*)0x7fff001fee00 = v6933;

    // 0x141c2094c: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v5543;

    // 0x141c2095d: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7000;

    // 0x141c2096e: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v6623;

    // 0x141c2099a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t617;
    *(uint8_t*)0x7fff001fedde = t618;
    *(uint8_t*)0x7fff001feddd = t619;
    *(uint8_t*)0x7fff001feddc = t620;
    *(uint8_t*)0x7fff001feddb = t621;
    *(uint8_t*)0x7fff001fedda = t622;
    *(uint8_t*)0x7fff001fedd9 = t623;
    *(uint64_t*)0x7fff001fedd8 = v7091;

    // 0x141c20a6f: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20a7a: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b1a: cmp r15, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b24: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c20b32: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t624;
    *(uint8_t*)0x7fff001fee46 = t625;
    *(uint8_t*)0x7fff001fee45 = t626;
    *(uint8_t*)0x7fff001fee44 = t627;
    *(uint8_t*)0x7fff001fee43 = t628;
    *(uint8_t*)0x7fff001fee42 = t629;
    *(uint8_t*)0x7fff001fee41 = t630;
    *(uint64_t*)0x7fff001fee40 = v7639;

    // 0x141c20b39: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t631;
    *(uint8_t*)0x7fff001fee4e = t632;
    *(uint8_t*)0x7fff001fee4d = t633;
    *(uint8_t*)0x7fff001fee4c = t634;
    *(uint8_t*)0x7fff001fee4b = t635;
    *(uint8_t*)0x7fff001fee4a = t636;
    *(uint8_t*)0x7fff001fee49 = t637;
    *(uint64_t*)0x7fff001fee48 = v7652;

    // 0x141c20b41: mov qword ptr [rax + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t638;
    *(uint8_t*)0x7fff001fee96 = t639;
    *(uint8_t*)0x7fff001fee95 = t640;
    *(uint8_t*)0x7fff001fee94 = t641;
    *(uint8_t*)0x7fff001fee93 = t642;
    *(uint8_t*)0x7fff001fee92 = t643;
    *(uint8_t*)0x7fff001fee91 = t644;
    *(uint64_t*)0x7fff001fee90 = v7665;

    // 0x141c20b45: mov qword ptr [rax + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t645;
    *(uint8_t*)0x7fff001fef36 = t646;
    *(uint8_t*)0x7fff001fef35 = t647;
    *(uint8_t*)0x7fff001fef34 = t648;
    *(uint8_t*)0x7fff001fef33 = t649;
    *(uint8_t*)0x7fff001fef32 = t650;
    *(uint8_t*)0x7fff001fef31 = t651;
    *(uint64_t*)0x7fff001fef30 = v7292;

    // 0x141c20b4c: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t652;
    *(uint8_t*)0x7fff001fef3e = t653;
    *(uint8_t*)0x7fff001fef3d = t654;
    *(uint8_t*)0x7fff001fef3c = t655;
    *(uint8_t*)0x7fff001fef3b = t656;
    *(uint8_t*)0x7fff001fef3a = t657;
    *(uint8_t*)0x7fff001fef39 = t658;
    *(uint64_t*)0x7fff001fef38 = v7537;

    // 0x141c20b92: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t659;
    *(uint8_t*)0x7fff001fef66 = t660;
    *(uint8_t*)0x7fff001fef65 = t661;
    *(uint8_t*)0x7fff001fef64 = t662;
    *(uint8_t*)0x7fff001fef63 = t663;
    *(uint8_t*)0x7fff001fef62 = t664;
    *(uint8_t*)0x7fff001fef61 = t665;
    *(uint64_t*)0x7fff001fef60 = v7764;

    // 0x141c20bd3: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t666;
    *(uint8_t*)0x7fff001fef96 = t667;
    *(uint8_t*)0x7fff001fef95 = t668;
    *(uint8_t*)0x7fff001fef94 = t669;
    *(uint8_t*)0x7fff001fef93 = t670;
    *(uint8_t*)0x7fff001fef92 = t671;
    *(uint8_t*)0x7fff001fef91 = t672;
    *(uint64_t*)0x7fff001fef90 = v7833;

    // 0x141c20c23: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v7915;

    // 0x141c20cd3: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t680;
    *(uint8_t*)0x7fff001fefde = t681;
    *(uint8_t*)0x7fff001fefdd = t682;
    *(uint8_t*)0x7fff001fefdc = t683;
    *(uint8_t*)0x7fff001fefdb = t684;
    *(uint8_t*)0x7fff001fefda = t685;
    *(uint8_t*)0x7fff001fefd9 = t686;
    *(uint64_t*)0x7fff001fefd8 = v8108;

    // 0x141c20cec: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8137;

    // 0x1418603c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t687;
    *(uint8_t*)0x7fff001fee36 = t688;
    *(uint8_t*)0x7fff001fee35 = t689;
    *(uint8_t*)0x7fff001fee34 = t690;
    *(uint8_t*)0x7fff001fee33 = t691;
    *(uint8_t*)0x7fff001fee32 = t692;
    *(uint8_t*)0x7fff001fee31 = t693;
    *(uint64_t*)0x7fff001fee30 = v8350;

    // 0x1418603d9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8377;

    // 0x141860406: cmp r15, rcx
    *(bytes<0>*)<sym> = t694;

    // 0x1418604a9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t695;
    *(uint8_t*)0x7fff001fedf6 = t696;
    *(uint8_t*)0x7fff001fedf5 = t697;
    *(uint8_t*)0x7fff001fedf4 = t698;
    *(uint8_t*)0x7fff001fedf3 = t699;
    *(uint8_t*)0x7fff001fedf2 = t700;
    *(uint8_t*)0x7fff001fedf1 = t701;
    *(uint64_t*)0x7fff001fedf0 = v8390;

    // 0x1418604cb: mov ecx, r15d
    *(bytes<0>*)<sym> = t702;

    // 0x1418604ce: and ecx, esi
    *(bytes<0>*)<sym> = t703;

    // 0x1418604d3: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t704;
    *(uint8_t*)0x7fff001fee2e = t705;
    *(uint8_t*)0x7fff001fee2d = t706;
    *(uint8_t*)0x7fff001fee2c = t707;
    *(uint8_t*)0x7fff001fee2b = t708;
    *(uint8_t*)0x7fff001fee2a = t709;
    *(uint8_t*)0x7fff001fee29 = t710;
    *(uint64_t*)0x7fff001fee28 = v8654;

    // 0x141860519: mov ecx, esi
    *(bytes<0>*)<sym> = t711;

    // 0x14186052e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t712;

    // 0x141860539: movzx ecx, cl
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x14186053c: and edx, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x14186053e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t716;
    *(uint8_t*)0x7fff001fee06 = t717;
    *(uint8_t*)0x7fff001fee05 = t718;
    *(uint8_t*)0x7fff001fee04 = t719;
    *(uint8_t*)0x7fff001fee03 = t720;
    *(uint8_t*)0x7fff001fee02 = t721;
    *(uint8_t*)0x7fff001fee01 = t722;
    *(uint64_t*)0x7fff001fee00 = v8790;

    // 0x141860545: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t723;
    *(uint8_t*)0x7fff001fedfe = t724;
    *(uint8_t*)0x7fff001fedfd = t725;
    *(uint8_t*)0x7fff001fedfc = t726;
    *(uint8_t*)0x7fff001fedfb = t727;
    *(uint8_t*)0x7fff001fedfa = t728;
    *(uint8_t*)0x7fff001fedf9 = t729;
    *(uint64_t*)0x7fff001fedf8 = v8808;

    // 0x14186056d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t730;
    *(uint8_t*)0x7fff001fed9e = t731;
    *(uint8_t*)0x7fff001fed9d = t732;
    *(uint8_t*)0x7fff001fed9c = t733;
    *(uint8_t*)0x7fff001fed9b = t734;
    *(uint8_t*)0x7fff001fed9a = t735;
    *(uint8_t*)0x7fff001fed99 = t736;
    *(uint64_t*)0x7fff001fed98 = v8842;

    // 0x141860578: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t737;
    *(uint8_t*)0x7fff001fedd6 = t738;
    *(uint8_t*)0x7fff001fedd5 = t739;
    *(uint8_t*)0x7fff001fedd4 = t740;
    *(uint8_t*)0x7fff001fedd3 = t741;
    *(uint8_t*)0x7fff001fedd2 = t742;
    *(uint8_t*)0x7fff001fedd1 = t743;
    *(uint64_t*)0x7fff001fedd0 = v8857;

    // 0x141860581: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t744;
    *(uint8_t*)0x7fff001fee1e = t745;
    *(uint8_t*)0x7fff001fee1d = t746;
    *(uint8_t*)0x7fff001fee1c = t747;
    *(uint8_t*)0x7fff001fee1b = t748;
    *(uint8_t*)0x7fff001fee1a = t749;
    *(uint8_t*)0x7fff001fee19 = t750;
    *(uint64_t*)0x7fff001fee18 = v8870;

    // 0x14186058a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t751;
    *(uint8_t*)0x7fff001fee16 = t752;
    *(uint8_t*)0x7fff001fee15 = t753;
    *(uint8_t*)0x7fff001fee14 = t754;
    *(uint8_t*)0x7fff001fee13 = t755;
    *(uint8_t*)0x7fff001fee12 = t756;
    *(uint8_t*)0x7fff001fee11 = t757;
    *(uint64_t*)0x7fff001fee10 = v8883;

    // 0x141860593: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t758;
    *(uint8_t*)0x7fff001fee0e = t759;
    *(uint8_t*)0x7fff001fee0d = t760;
    *(uint8_t*)0x7fff001fee0c = t761;
    *(uint8_t*)0x7fff001fee0b = t762;
    *(uint8_t*)0x7fff001fee0a = t763;
    *(uint8_t*)0x7fff001fee09 = t764;
    *(uint64_t*)0x7fff001fee08 = v8896;

    // 0x14186059f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t765;
    *(uint8_t*)0x7fff001fedb6 = t766;
    *(uint8_t*)0x7fff001fedb5 = t767;
    *(uint8_t*)0x7fff001fedb4 = t768;
    *(uint8_t*)0x7fff001fedb3 = t769;
    *(uint8_t*)0x7fff001fedb2 = t770;
    *(uint8_t*)0x7fff001fedb1 = t771;
    *(uint64_t*)0x7fff001fedb0 = v8909;

    // 0x1418605bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t772;
    *(uint8_t*)0x7fff001feda6 = t773;
    *(uint8_t*)0x7fff001feda5 = t774;
    *(uint8_t*)0x7fff001feda4 = t775;
    *(uint8_t*)0x7fff001feda3 = t776;
    *(uint8_t*)0x7fff001feda2 = t777;
    *(uint8_t*)0x7fff001feda1 = t778;
    *(uint64_t*)0x7fff001feda0 = v8926;

    // 0x1418605d0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8941;

    // 0x141860630: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8922;

    // 0x141860665: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t779;
    *(uint8_t*)0x7fff001fee26 = t780;
    *(uint8_t*)0x7fff001fee25 = t781;
    *(uint8_t*)0x7fff001fee24 = t782;
    *(uint8_t*)0x7fff001fee23 = t783;
    *(uint8_t*)0x7fff001fee22 = t784;
    *(uint8_t*)0x7fff001fee21 = t785;
    *(uint64_t*)0x7fff001fee20 = v9112;

    // 0x141860676: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t786;
    *(uint8_t*)0x7fff001fede6 = t787;
    *(uint8_t*)0x7fff001fede5 = t788;
    *(uint8_t*)0x7fff001fede4 = t789;
    *(uint8_t*)0x7fff001fede3 = t790;
    *(uint8_t*)0x7fff001fede2 = t791;
    *(uint8_t*)0x7fff001fede1 = t792;
    *(uint64_t*)0x7fff001fede0 = v8392;

    // 0x14186068a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t793;
    *(uint8_t*)0x7fff001fedc6 = t794;
    *(uint8_t*)0x7fff001fedc5 = t795;
    *(uint8_t*)0x7fff001fedc4 = t796;
    *(uint8_t*)0x7fff001fedc3 = t797;
    *(uint8_t*)0x7fff001fedc2 = t798;
    *(uint8_t*)0x7fff001fedc1 = t799;
    *(uint64_t*)0x7fff001fedc0 = v9161;

    // 0x1418607b0: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v7700;

    // 0x1418607b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7e8e2d2705d0ec6c;

    // 0x1418607c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9530;

    // 0x14186084d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t800;
    *(uint8_t*)0x7fff001fedee = t801;
    *(uint8_t*)0x7fff001feded = t802;
    *(uint8_t*)0x7fff001fedec = t803;
    *(uint8_t*)0x7fff001fedeb = t804;
    *(uint8_t*)0x7fff001fedea = t805;
    *(uint8_t*)0x7fff001fede9 = t806;
    *(uint64_t*)0x7fff001fede8 = v9690;

    // 0x141860851: mov ecx, r15d
    *(bytes<0>*)<sym> = t702;

    // 0x14186086b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t807;
    *(uint8_t*)0x7fff001fee2e = t808;
    *(uint8_t*)0x7fff001fee2d = t809;
    *(uint8_t*)0x7fff001fee2c = t810;
    *(uint8_t*)0x7fff001fee2b = t811;
    *(uint8_t*)0x7fff001fee2a = t812;
    *(uint8_t*)0x7fff001fee29 = t813;
    *(uint64_t*)0x7fff001fee28 = v9746;

    // 0x141860876: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t814;
    *(uint8_t*)0x7fff001fee1e = t815;
    *(uint8_t*)0x7fff001fee1d = t816;
    *(uint8_t*)0x7fff001fee1c = t817;
    *(uint8_t*)0x7fff001fee1b = t818;
    *(uint8_t*)0x7fff001fee1a = t819;
    *(uint8_t*)0x7fff001fee19 = t820;
    *(uint64_t*)0x7fff001fee18 = v9768;

    // 0x141860888: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t821;
    *(uint8_t*)0x7fff001fee16 = t822;
    *(uint8_t*)0x7fff001fee15 = t823;
    *(uint8_t*)0x7fff001fee14 = t824;
    *(uint8_t*)0x7fff001fee13 = t825;
    *(uint8_t*)0x7fff001fee12 = t826;
    *(uint8_t*)0x7fff001fee11 = t827;
    *(uint64_t*)0x7fff001fee10 = v9801;

    // 0x14186089e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t828;
    *(uint8_t*)0x7fff001fee0e = t829;
    *(uint8_t*)0x7fff001fee0d = t830;
    *(uint8_t*)0x7fff001fee0c = t831;
    *(uint8_t*)0x7fff001fee0b = t832;
    *(uint8_t*)0x7fff001fee0a = t833;
    *(uint8_t*)0x7fff001fee09 = t834;
    *(uint64_t*)0x7fff001fee08 = v9836;

    // 0x1418608a9: or eax, r15d
    *(bytes<0>*)<sym> = t835;

    // 0x1418608ac: lea r8d, [r14 + r15]
    *(bytes<0>*)<sym> = t835;

    // 0x1418608c0: and ebx, edi
    *(bytes<0>*)<sym> = t836;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t837;

    // 0x1418608dd: or ecx, edx
    *(bytes<0>*)<sym> = t837;

    // 0x1418608e1: cmp eax, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x1418608e9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t838;

    // 0x141860901: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = t839;
    *(uint8_t*)0x7fff001ff00e = t840;
    *(uint8_t*)0x7fff001ff00d = t841;
    *(uint8_t*)0x7fff001ff00c = t842;
    *(uint8_t*)0x7fff001ff00b = t843;
    *(uint8_t*)0x7fff001ff00a = t844;
    *(uint8_t*)0x7fff001ff009 = t845;
    *(uint64_t*)0x7fff001ff008 = v9982;

    // 0x141860905: add r11d, esi
    *(bytes<0>*)<sym> = t846;

    // 0x14186090b: and ebx, edi
    *(bytes<0>*)<sym> = t847;

    // 0x14186090d: sub r11d, ecx
    *(bytes<0>*)<sym> = t848;

    // 0x141860910: sub r11d, eax
    *(bytes<0>*)<sym> = t849;

    // 0x141860913: and edi, r11d
    *(bytes<0>*)<sym> = t850;

    // 0x14186092b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x141860932: add edx, esi
    *(bytes<0>*)<sym> = t852;

    // 0x141860934: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t853;

    // 0x141860943: cmp edi, ebx
    *(bytes<0>*)<sym> = t854;

    // 0x14186094d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t855;
    *(uint8_t*)0x7fff001fee46 = t856;
    *(uint8_t*)0x7fff001fee45 = t857;
    *(uint8_t*)0x7fff001fee44 = t858;
    *(uint8_t*)0x7fff001fee43 = t859;
    *(uint8_t*)0x7fff001fee42 = t860;
    *(uint8_t*)0x7fff001fee41 = t861;
    *(uint64_t*)0x7fff001fee40 = v10129;

    // 0x141860955: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t862;
    *(uint8_t*)0x7fff001fee4e = t863;
    *(uint8_t*)0x7fff001fee4d = t864;
    *(uint8_t*)0x7fff001fee4c = t865;
    *(uint8_t*)0x7fff001fee4b = t866;
    *(uint8_t*)0x7fff001fee4a = t867;
    *(uint8_t*)0x7fff001fee49 = t868;
    *(uint64_t*)0x7fff001fee48 = v10142;

    // 0x14186095e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t869;
    *(uint8_t*)0x7fff001fee76 = t870;
    *(uint8_t*)0x7fff001fee75 = t871;
    *(uint8_t*)0x7fff001fee74 = t872;
    *(uint8_t*)0x7fff001fee73 = t873;
    *(uint8_t*)0x7fff001fee72 = t874;
    *(uint8_t*)0x7fff001fee71 = t875;
    *(uint64_t*)0x7fff001fee70 = v10155;

    // 0x141860967: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t876;
    *(uint8_t*)0x7fff001fee96 = t877;
    *(uint8_t*)0x7fff001fee95 = t878;
    *(uint8_t*)0x7fff001fee94 = t879;
    *(uint8_t*)0x7fff001fee93 = t880;
    *(uint8_t*)0x7fff001fee92 = t881;
    *(uint8_t*)0x7fff001fee91 = t882;
    *(uint64_t*)0x7fff001fee90 = v10168;

    // 0x14186096f: add ecx, eax
    *(bytes<0>*)<sym> = t883;

    // 0x141860971: neg ecx
    *(bytes<0>*)<sym> = t884;

    // 0x141860973: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t885;

    // 0x141860999: movzx ecx, r14b
    *(bytes<0>*)<sym> = t886;
    *(bytes<0>*)<sym> = t887;

    // 0x1418609b6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t888;
    *(uint8_t*)0x7fff001fef2e = t889;
    *(uint8_t*)0x7fff001fef2d = t890;
    *(uint8_t*)0x7fff001fef2c = t891;
    *(uint8_t*)0x7fff001fef2b = t892;
    *(uint8_t*)0x7fff001fef2a = t893;
    *(uint8_t*)0x7fff001fef29 = t894;
    *(uint64_t*)0x7fff001fef28 = v10299;

    // 0x1418609c5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t895;
    *(uint8_t*)0x7fff001fef36 = t896;
    *(uint8_t*)0x7fff001fef35 = t897;
    *(uint8_t*)0x7fff001fef34 = t898;
    *(uint8_t*)0x7fff001fef33 = t899;
    *(uint8_t*)0x7fff001fef32 = t900;
    *(uint8_t*)0x7fff001fef31 = t901;
    *(uint64_t*)0x7fff001fef30 = v10318;

    // 0x1418609e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t902;
    *(uint8_t*)0x7fff001fefb6 = t903;
    *(uint8_t*)0x7fff001fefb5 = t904;
    *(uint8_t*)0x7fff001fefb4 = t905;
    *(uint8_t*)0x7fff001fefb3 = t906;
    *(uint8_t*)0x7fff001fefb2 = t907;
    *(uint8_t*)0x7fff001fefb1 = t908;
    *(uint64_t*)0x7fff001fefb0 = v10347;

    // 0x141860a05: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t909;
    *(uint8_t*)0x7fff001fefde = t910;
    *(uint8_t*)0x7fff001fefdd = t911;
    *(uint8_t*)0x7fff001fefdc = t912;
    *(uint8_t*)0x7fff001fefdb = t913;
    *(uint8_t*)0x7fff001fefda = t914;
    *(uint8_t*)0x7fff001fefd9 = t915;
    *(uint64_t*)0x7fff001fefd8 = v10377;

    // 0x141860a3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t916;
    *(uint8_t*)0x7fff001fefe6 = t917;
    *(uint8_t*)0x7fff001fefe5 = t918;
    *(uint8_t*)0x7fff001fefe4 = t919;
    *(uint8_t*)0x7fff001fefe3 = t920;
    *(uint8_t*)0x7fff001fefe2 = t921;
    *(uint8_t*)0x7fff001fefe1 = t922;
    *(uint64_t*)0x7fff001fefe0 = v10432;

    // 0x1404706eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404706f0;

    // 0x1404706f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404706fc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t923;
    *(uint8_t*)0x7fff001feff6 = t924;
    *(uint8_t*)0x7fff001feff5 = t925;
    *(uint8_t*)0x7fff001feff4 = t926;
    *(uint8_t*)0x7fff001feff3 = t927;
    *(uint8_t*)0x7fff001feff2 = t928;
    *(uint8_t*)0x7fff001feff1 = t929;
    *(uint64_t*)0x7fff001feff0 = v10521;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t930;
    *(uint8_t*)0x7fff001fefee = t931;
    *(uint8_t*)0x7fff001fefed = t932;
    *(uint8_t*)0x7fff001fefec = t933;
    *(uint8_t*)0x7fff001fefeb = t934;
    *(uint8_t*)0x7fff001fefea = t935;
    *(uint8_t*)0x7fff001fefe9 = t936;
    *(uint64_t*)0x7fff001fefe8 = v10529;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t937;
    *(uint8_t*)0x7fff001fefe6 = t938;
    *(uint8_t*)0x7fff001fefe5 = t939;
    *(uint8_t*)0x7fff001fefe4 = t940;
    *(uint8_t*)0x7fff001fefe3 = t941;
    *(uint8_t*)0x7fff001fefe2 = t942;
    *(uint8_t*)0x7fff001fefe1 = t943;
    *(uint64_t*)0x7fff001fefe0 = v10561;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t944;
    *(uint8_t*)0x7fff001fefde = t945;
    *(uint8_t*)0x7fff001fefdd = t946;
    *(uint8_t*)0x7fff001fefdc = t947;
    *(uint8_t*)0x7fff001fefdb = t948;
    *(uint8_t*)0x7fff001fefda = t949;
    *(uint8_t*)0x7fff001fefd9 = t950;
    *(uint64_t*)0x7fff001fefd8 = v10559;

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
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;
```
