# Devirtualized pseudocode — chain driver_1403a6800

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a6800` |
| seed | `0xd819bd0eb25ab67e` |
| insns_emulated | `4045` |
| expected_insns | `2035` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25500` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1921 |
| raw mem_writes | 5658 |
| stmts after lifting | 3837 |
| constant-only writes before fold | 1666 |
| constant-only writes after fold  | 1666 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 975 |
| CSE duplicate RHS avoided | 158 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25502
```

## CSE common sub-expressions

```
    t1 = (v3467 * v3469)
    t2 = (v3529 * v3469)
    t3 = (v3531 + v2901)
    t4 = (v3543 - v3490)
    t5 = (v3553 + v3545)
    t6 = (v2831 + v3475)
    t7 = (v3490 + v3585)
    t8 = (v3587 + v3570)
    t9 = (v3535 - v3631)
   t10 = (v3646 + v3638)
   t11 = (v3631 + v3585)
   t12 = (v3656 + v3664)
   t13 = (v3685 * v3081)
   t14 = concat(0x6e8d47, (0x70 & extract<7:0>(v3687)))
   t15 = concat(extract<63:8>(v3664), 0x1)
   t16 = concat(extract<63:8>(v3664), 0x0)
   t17 = concat(extract<63:8>(v3664), 0x7)
   t18 = zext<?>(v4653)
   t19 = zext<?>(v4656)
   t20 = concat(extract<63:8>(v4664), 0x0)
   t21 = zext<?>(v4681)
   t22 = concat(extract<63:8>(v4675), (extract<7:0>(v4656) - extract<7:0>((v4668 + v4668))))
   t23 = concat(extract<63:8>(v4679), (extract<7:0>(v4656) & 0x1f))
   t24 = concat(extract<63:8>(v4657), (extract<7:0>(v4656) >> 0x5))
   t25 = concat(extract<63:8>(v4657), ((extract<7:0>(v4656) >> 0x5) + zext<?>(v4724)))
   t26 = concat(extract<63:8>(v4675), ((extract<7:0>(v4656) - extract<7:0>((v4668 + v4668))) & 0x1f))
   t27 = concat(extract<63:8>(v4657), (((extract<7:0>(v4656) >> 0x5) + zext<?>(v4724)) - zext<?>(v4747)))
   t28 = concat(extract<63:8>(v4657), ((((extract<7:0>(v4656) >> 0x5) + zext<?>(v4724)) - zext<?>(v4747)) << 0x5))
   t29 = concat(extract<63:8>(v4657), (((((extract<7:0>(v4656) >> 0x5) + zext<?>(v4724)) - zext<?>(v4747)) << 0x5) | ((extract<7:0>(v4656) - extract<7:0>((v4668 + v4668))) & 0x1f)))
   t30 = (v4835 ^ v4831)
   t31 = (v4837 * v4831)
   t32 = (v4848 >> 0x3c)
   t33 = (v4857 >> 0x20)
   t34 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t35 = (v4875 ^ v4873)
   t36 = (v4877 * v4873)
   t37 = (v4888 >> 0x3c)
   t38 = (v4897 >> 0x20)
   t39 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t40 = (v4866 ^ v4844)
   t41 = (v4913 * v4831)
   t42 = (v4906 ^ v4884)
   t43 = (v4924 * v4873)
   t44 = (v4920 ^ v4931)
   t45 = (v4942 ^ v4935)
   t46 = (v4953 ^ v4951)
   t47 = (v4955 * v4951)
   t48 = (v4966 >> 0x3c)
   t49 = (v4975 >> 0x20)
   t50 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t51 = (v4984 ^ v4962)
   t52 = (v4991 * v4951)
   t53 = (v4998 ^ v4931)
   t54 = (v5020 ^ v5002)
   t55 = (v5022 | v4944)
   t56 = concat(0x0, ((v5041 == 1) ? 0x1 : 0x0))
   t57 = (v5058 ^ v5056)
   t58 = (v5060 * v5056)
   t59 = (v5071 >> 0x3c)
   t60 = (v5080 >> 0x20)
   t61 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t62 = (v5089 ^ v5067)
   t63 = (v5096 * v5056)
   t64 = (v5103 ^ v4931)
   t65 = (v5114 ^ v5107)
   t66 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v5138)
   t68 = (v4823 * v5139)
   t69 = (v5163 - v5157)
   t70 = (v5157 + v4792)
   t71 = zext<?>(v5224)
   t72 = (v5284 ^ v5280)
   t73 = (v5286 * v5280)
   t74 = (v5297 >> 0x3c)
   t75 = (v5306 >> 0x20)
   t76 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t77 = (v5282 ^ v5322)
   t78 = (v5324 * v5322)
   t79 = (v5335 >> 0x3c)
   t80 = (v5344 >> 0x20)
   t81 = (v5346 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t82 = (v5315 ^ v5293)
   t83 = (v5360 * v5280)
   t84 = (v5353 ^ v5331)
   t85 = (v5371 * v5322)
   t86 = (v5382 ^ v5367)
   t87 = zext<?>(v5393)
   t88 = (v5401 ^ v5391)
   t89 = (v5412 + v5405)
   t90 = (v5435 ^ v5403)
   t91 = (v5444 + v5437)
   t92 = zext<?>(v5454)
   t93 = concat(extract<63:8>(v5455), (extract<7:0>(v5403) ^ 0x44))
   t94 = concat(extract<63:8>(v5455), ((extract<7:0>(v5403) ^ 0x44) + 0x6e))
   t95 = zext<?>(v5472)
   t96 = concat(extract<63:8>(v5473), (extract<7:0>(v5403) ^ 0x32))
   t97 = concat(extract<63:8>(v5473), ((extract<7:0>(v5403) ^ 0x32) + 0x40))
   t98 = zext<?>(v5505)
   t99 = zext<?>(v5510)
  t100 = concat(extract<63:8>(v5506), (((extract<7:0>(v5403) ^ 0x32) + 0x40) | ((extract<7:0>(v5403) ^ 0x44) + 0x6e)))
  t101 = concat(extract<63:8>(v5511), (extract<7:0>((v5506 + v5464)) - (((extract<7:0>(v5403) ^ 0x32) + 0x40) | ((extract<7:0>(v5403) ^ 0x44) + 0x6e))))
  t102 = zext<?>(v5534)
  t103 = zext<?>(v5549)
  t104 = zext<?>(v5566)
  t105 = zext<?>(v5583)
  t106 = concat(extract<63:8>(v5584), (extract<7:0>(v5475) ^ 0x8))
  t107 = concat(extract<63:8>(v5584), ((extract<7:0>(v5475) ^ 0x8) + 0xdd))
  t108 = zext<?>(v5607)
  t109 = (v5628 & v5626)
  t110 = zext<?>(v5648)
  t111 = zext<?>(v5656)
  t112 = zext<?>(v5661)
  t113 = (v5669 & v5626)
  t114 = zext<?>(v5678)
  t115 = concat(extract<63:8>(v5679), (((extract<7:0>(v5403) ^ 0x44) + 0x6e) & 0x1f))
  t116 = concat(extract<63:8>(v5508), (((extract<7:0>(v5403) ^ 0x32) + 0x40) & 0x1f))
  t117 = concat(extract<63:8>(v5520), (extract<7:0>((v5506 + v5464)) & 0x1f))
  t118 = concat(extract<63:8>(v5473), (((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5))
  t119 = concat(extract<63:8>(v5455), (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5))
  t120 = concat(extract<63:8>(v5473), ((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)))
  t121 = zext<?>(v5732)
  t122 = concat(extract<63:8>(v5733), (((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) | (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)))
  t123 = concat(extract<63:8>(v5473), ((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) + (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5744)))
  t124 = concat(extract<63:8>(v5511), ((extract<7:0>((v5506 + v5464)) - (((extract<7:0>(v5403) ^ 0x32) + 0x40) | ((extract<7:0>(v5403) ^ 0x44) + 0x6e))) & 0x1f))
  t125 = concat(extract<63:8>(v5473), (((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) + (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5744)) - ((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) | (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5767))))
  t126 = concat(extract<63:8>(v5473), ((((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) + (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5744)) - ((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) | (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5767))) << 0x5))
  t127 = concat(extract<63:8>(v5473), (((((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) + (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5744)) - ((((((extract<7:0>(v5403) ^ 0x32) + 0x40) >> 0x5) + zext<?>(v5718)) | (((extract<7:0>(v5403) ^ 0x44) + 0x6e) >> 0x5)) + zext<?>(v5767))) << 0x5) | ((extract<7:0>((v5506 + v5464)) - (((extract<7:0>(v5403) ^ 0x32) + 0x40) | ((extract<7:0>(v5403) ^ 0x44) + 0x6e))) & 0x1f)))
  t128 = (v5446 >> 0x12)
  t129 = (v5948 & v5955)
  t130 = zext<?>(v6010)
  t131 = zext<?>(v6021)
  t132 = zext<?>(v6038)
  t133 = concat(extract<63:8>(v6039), (extract<7:0>(v6036) ^ 0xf8))
  t134 = concat(extract<63:8>(v6039), ((extract<7:0>(v6036) ^ 0xf8) - 0x1))
  t135 = zext<?>(v6055)
  t136 = concat(0x0, (extract<15:0>(v6055) + zext<?>(v6072)))
  t137 = zext<?>(v6086)
  t138 = zext<?>(v6089)
  t139 = zext<?>(v6097)
  t140 = zext<?>(v6105)
  t141 = zext<?>(v6113)
  t142 = concat(extract<63:8>(v6114), (extract<7:0>(v6036) ^ 0x37))
  t143 = concat(extract<63:8>(v6114), ((extract<7:0>(v6036) ^ 0x37) + 0x57))
  t144 = zext<?>(v6155)
  t145 = zext<?>(v6163)
  t146 = zext<?>(v6166)
  t147 = zext<?>(v6174)
  t148 = zext<?>(v6185)
  t149 = zext<?>(v6205)
  t150 = zext<?>(v6219)
  t151 = zext<?>(v6229)
  t152 = zext<?>(v6237)
  t153 = zext<?>(v6245)
  t154 = zext<?>(v6255)
  t155 = zext<?>(v6270)
  t156 = zext<?>(v6277)
  t157 = zext<?>(v6290)
  t158 = zext<?>(v6295)
  t159 = zext<?>(v6310)
  t160 = zext<?>(v6317)
  t161 = zext<?>(v6322)
  t162 = zext<?>(v6331)
  t163 = zext<?>(v6342)
  t164 = zext<?>(v6361)
  t165 = zext<?>(v6369)
  t166 = zext<?>(v6374)
  t167 = zext<?>(v6382)
  t168 = concat(extract<63:16>(v6383), (extract<15:0>(v6382) + extract<15:0>(v6369)))
  t169 = concat(extract<63:16>(v6332), ((extract<15:0>(v6331) + extract<15:0>(v6310)) + zext<?>(v6392)))
  t170 = zext<?>(v6413)
  t171 = zext<?>(v6418)
  t172 = zext<?>(v6431)
  t173 = zext<?>(v6439)
  t174 = zext<?>(v6450)
  t175 = zext<?>(v6463)
  t176 = zext<?>(v6471)
  t177 = zext<?>(v6476)
  t178 = zext<?>(v6484)
  t179 = zext<?>(v6496)
  t180 = zext<?>(v6504)
  t181 = zext<?>(v6511)
  t182 = zext<?>(v6519)
  t183 = concat(extract<63:16>(v6485), (extract<15:0>(v6484) + zext<?>(v6531)))
  t184 = concat(extract<63:16>(v6520), ((extract<15:0>(v6519) + (extract<15:0>(v6055) + zext<?>(v6072))) + zext<?>(v6547)))
  t185 = zext<?>(v6561)
  t186 = zext<?>(v6570)
  t187 = zext<?>(v6577)
  t188 = zext<?>(v6585)
  t189 = zext<?>(v6594)
  t190 = zext<?>(v6602)
  t191 = zext<?>(v6610)
  t192 = zext<?>(v6615)
  t193 = zext<?>(v6626)
  t194 = zext<?>(v6631)
  t195 = zext<?>(v6640)
  t196 = zext<?>(v6649)
  t197 = zext<?>(v6665)
  t198 = concat(extract<63:16>(v6666), (((extract<15:0>(v6331) + extract<15:0>(v6310)) + zext<?>(v6392)) + zext<?>(v6659)))
  t199 = zext<?>(v6676)
  t200 = zext<?>(v6685)
  t201 = zext<?>(v6696)
  t202 = zext<?>(v6706)
  t203 = zext<?>(v6714)
  t204 = zext<?>(v6724)
  t205 = zext<?>(v6732)
  t206 = zext<?>(v6743)
  t207 = zext<?>(v6752)
  t208 = zext<?>(v6762)
  t209 = zext<?>(v6772)
  t210 = concat(extract<63:8>(v6780), (extract<7:0>(v6780) ^ 0x4d))
  t211 = concat(extract<63:8>(v6780), ((extract<7:0>(v6780) ^ 0x4d) + 0x63))
  t212 = zext<?>(v6797)
  t213 = zext<?>(v6805)
  t214 = concat(extract<63:16>(v6725), (extract<15:0>(v6724) + zext<?>(v6815)))
  t215 = concat(extract<63:16>(v6798), ((extract<15:0>(v6797) + extract<15:0>(v6561)) + zext<?>(v6831)))
  t216 = zext<?>(v6845)
  t217 = zext<?>(v6856)
  t218 = zext<?>(v6864)
  t219 = zext<?>(v6872)
  t220 = zext<?>(v6875)
  t221 = zext<?>(v6883)
  t222 = zext<?>(v6886)
  t223 = zext<?>(v6894)
  t224 = zext<?>(v6905)
  t225 = zext<?>(v6916)
  t226 = zext<?>(v6924)
  t227 = zext<?>(v6929)
  t228 = zext<?>(v6937)
  t229 = zext<?>(v6945)
  t230 = zext<?>(v6953)
  t231 = zext<?>(v6961)
  t232 = concat(extract<63:16>(v6938), (extract<15:0>(v6937) + zext<?>(v6971)))
  t233 = concat(extract<63:16>(v6954), ((extract<15:0>(v6953) + extract<15:0>(v6845)) + zext<?>(v6987)))
  t234 = zext<?>(v7001)
  t235 = zext<?>(v7010)
  t236 = zext<?>(v7018)
  t237 = zext<?>(v7026)
  t238 = (v7027 * v7034)
  t239 = (v7034 >> 0x12)
  t240 = (v7040 & v7047)
  t241 = (v7049 * v7019)
  t242 = (v7019 & v7047)
  t243 = (v7060 * v5630)
  t244 = (v7056 + v7036)
  t245 = (v7071 << 0x12)
  t246 = (v7079 + v7067)
  t247 = zext<?>(v7094)
  t248 = zext<?>(v7097)
  t249 = zext<?>(v7107)
  t250 = zext<?>(v7110)
  t251 = zext<?>(v7119)
  t252 = zext<?>(v7130)
  t253 = zext<?>(v7138)
  t254 = (v7086 >> 0x11)
  t255 = concat(extract<63:16>(v7146), ((extract<15:0>(v7146) + extract<15:0>(v7138)) + zext<?>(v7155)))
  t256 = zext<?>(v7170)
  t257 = zext<?>(v7175)
  t258 = zext<?>(v7183)
  t259 = concat(extract<63:8>(v7098), ((extract<7:0>(v5475) ^ 0x8) + 0xdd))
  t260 = zext<?>(v7193)
  t261 = concat(extract<63:8>(v7194), (((extract<7:0>(v5475) ^ 0x8) + 0xdd) & 0x1f))
  t262 = concat(extract<63:8>(v7194), -((((extract<7:0>(v5475) ^ 0x8) + 0xdd) & 0x1f)))
  t263 = zext<?>(v7211)
  t264 = zext<?>(v7219)
  t265 = zext<?>(v7224)
  t266 = zext<?>(v7238)
  t267 = zext<?>(v7247)
  t268 = zext<?>(v7261)
  t269 = zext<?>(v7267)
  t270 = zext<?>(v7279)
  t271 = zext<?>(v7291)
  t272 = zext<?>(v7301)
  t273 = zext<?>(v7309)
  t274 = zext<?>(v7317)
  t275 = zext<?>(v7320)
  t276 = zext<?>(v7326)
  t277 = zext<?>(v7333)
  t278 = zext<?>(v7338)
  t279 = zext<?>(v7347)
  t280 = zext<?>(v7356)
  t281 = zext<?>(v7361)
  t282 = zext<?>(v7369)
  t283 = concat(extract<63:16>(v7370), (extract<15:0>(v7369) + extract<15:0>(v7356)))
  t284 = concat(extract<63:16>(v7348), ((extract<15:0>(v7347) + concat(v7273, v7274)) + zext<?>(v7379)))
  t285 = zext<?>(v7393)
  t286 = zext<?>(v7401)
  t287 = zext<?>(v7404)
  t288 = zext<?>(v7412)
  t289 = zext<?>(v7417)
  t290 = zext<?>(v7425)
  t291 = zext<?>(v7430)
  t292 = zext<?>(v7435)
  t293 = zext<?>(v7446)
  t294 = zext<?>(v7454)
  t295 = zext<?>(v7459)
  t296 = zext<?>(v7464)
  t297 = zext<?>(v7473)
  t298 = zext<?>(v7482)
  t299 = zext<?>(v7491)
  t300 = concat(extract<63:16>(v7455), ((extract<15:0>(v7454) + ((extract<15:0>(v7347) + concat(v7273, v7274)) + zext<?>(v7379))) + zext<?>(v7501)))
  t301 = zext<?>(v7515)
  t302 = zext<?>(v7526)
  t303 = zext<?>(v7536)
  t304 = zext<?>(v7544)
  t305 = zext<?>(v7554)
  t306 = zext<?>(v7557)
  t307 = zext<?>(v7568)
  t308 = zext<?>(v7576)
  t309 = zext<?>(v7592)
  t310 = zext<?>(v7603)
  t311 = zext<?>(v7612)
  t312 = zext<?>(v7622)
  t313 = zext<?>(v7630)
  t314 = zext<?>(v7641)
  t315 = zext<?>(v7664)
  t316 = zext<?>(v7672)
  t317 = zext<?>(v7680)
  t318 = zext<?>(v7692)
  t319 = concat(extract<63:16>(v7693), extract<15:0>(v7692))
  t320 = zext<?>(v7736)
  t321 = zext<?>(v7744)
  t322 = zext<?>(v7754)
  t323 = concat(0x0, (((~(v7771) & ~(v7775)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v7779)
  t325 = zext<?>(v7788)
  t326 = zext<?>(v7801)
  t327 = zext<?>(v7809)
  t328 = concat(extract<63:16>(v7789), (extract<15:0>(v7788) + zext<?>(v7819)))
  t329 = zext<?>(v7833)
  t330 = zext<?>(v7836)
  t331 = zext<?>(v7845)
  t332 = zext<?>(v7848)
  t333 = zext<?>(v7851)
  t334 = zext<?>(v7859)
  t335 = concat(extract<63:16>(v7852), (extract<15:0>(v7851) + zext<?>(v7869)))
  t336 = concat(extract<63:16>(v7789), (((extract<15:0>(v7788) + zext<?>(v7819)) + extract<15:0>(v7692)) + zext<?>(v7885)))
  t337 = zext<?>(v7899)
  t338 = zext<?>(v7908)
  t339 = zext<?>(v7917)
  t340 = zext<?>(v7925)
  t341 = (v7967 * v7975)
  t342 = (v7981 + v7977)
  t343 = (v8002 - v7977)
  t344 = zext<?>(v8027)
  t345 = concat(extract<63:8>(v8030), (v7941 & 0xc))
  t346 = concat(extract<63:8>(v8030), ((v7941 & 0xc) + (v7941 & 0xc)))
  t347 = zext<?>(v8047)
  t348 = concat(extract<63:8>(v8048), (extract<7:0>((0x1c + v8028)) - ((v7941 & 0xc) + (v7941 & 0xc))))
  t349 = concat(extract<63:8>(v8050), (extract<7:0>((0x1c + v8028)) & 0x1f))
  t350 = concat(extract<63:8>(v8067), (v7941 >> 0x5))
  t351 = concat(extract<63:8>(v8048), ((extract<7:0>((0x1c + v8028)) - ((v7941 & 0xc) + (v7941 & 0xc))) & 0x1f))
  t352 = concat(extract<63:8>(v8030), (((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0))
  t353 = concat(extract<63:8>(v8067), ((v7941 >> 0x5) + zext<?>(v8095)))
  t354 = concat(extract<63:8>(v8067), (((v7941 >> 0x5) + zext<?>(v8095)) - ((((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0) + zext<?>(v8109))))
  t355 = concat(extract<63:8>(v8067), ((((v7941 >> 0x5) + zext<?>(v8095)) - ((((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0) + zext<?>(v8109))) << 0x5))
  t356 = concat(extract<63:8>(v8067), (((((v7941 >> 0x5) + zext<?>(v8095)) - ((((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0) + zext<?>(v8109))) << 0x5) | ((extract<7:0>((0x1c + v8028)) - ((v7941 & 0xc) + (v7941 & 0xc))) & 0x1f)))
  t357 = (v8185 * v7975)
  t358 = (v8193 + v8158)
  t359 = (v9479 ^ v9477)
  t360 = (v9481 * v9477)
  t361 = (v9492 >> 0x3c)
  t362 = (v9501 >> 0x20)
  t363 = (v9503 >> (zext<64>(extract<7:0>(v9494)) & 0x3f))
  t364 = (v9510 ^ v9488)
  t365 = (v9517 * v9477)
  t366 = (v9524 ^ v4931)
  t367 = (v9616 ^ v9612)
  t368 = (v9618 * v9612)
  t369 = (v9629 >> 0x3c)
  t370 = (v9638 >> 0x20)
  t371 = (v9640 >> (zext<64>(extract<7:0>(v9631)) & 0x3f))
  t372 = (v9654 + v9604)
  t373 = (v9647 ^ v9625)
  t374 = (v9664 * v9612)
  t375 = (v9677 ^ v9675)
  t376 = (v9679 * v9675)
  t377 = (v9690 >> 0x3c)
  t378 = (v9699 >> 0x20)
  t379 = (v9701 >> (zext<64>(extract<7:0>(v9692)) & 0x3f))
  t380 = (v9708 ^ v9686)
  t381 = (v9715 * v9675)
  t382 = (v9722 ^ v9671)
  t383 = (v9757 ^ v9750)
  t384 = concat(0x0, ((v9771 == 0) ? 0x1 : 0x0))
  t385 = (v9788 ^ v9786)
  t386 = (v9792 * v9786)
  t387 = (v9803 >> 0x3c)
  t388 = (v9812 >> 0x20)
  t389 = (v9814 >> (zext<64>(extract<7:0>(v9805)) & 0x3f))
  t390 = (v9821 ^ v9799)
  t391 = (v9828 * v9786)
  t392 = (v9835 ^ v9671)
  t393 = (v9846 ^ v9839)
  t394 = concat(0x0, ((v9860 == 0) ? 0x1 : 0x0))
  t395 = (v9855 | v9766)
  t396 = concat(extract<63:8>(v9766), ((v9880 == 1) ? 0x1 : 0x0))
  t397 = (v9886 ^ v9884)
  t398 = (v9888 * v9884)
  t399 = (v9899 >> 0x3c)
  t400 = (v9908 >> 0x20)
  t401 = (v9910 >> (zext<64>(extract<7:0>(v9901)) & 0x3f))
  t402 = (v9917 ^ v9895)
  t403 = (v9924 * v9884)
  t404 = (v9931 ^ v9671)
  t405 = concat(0x0, ((v9966 == 0) ? 0x1 : 0x0))
  t406 = concat(0x0, ((v9966 == 1) ? 0x1 : 0x0))
  t407 = (v10009 ^ v10007)
  t408 = (v10011 * v10007)
  t409 = (v10022 >> 0x3c)
  t410 = (v10031 >> 0x20)
  t411 = (v10033 >> (zext<64>(extract<7:0>(v10024)) & 0x3f))
  t412 = (v10040 ^ v10018)
  t413 = (v10047 * v10007)
  t414 = (v10054 ^ v9671)
  t415 = (v10094 + v10086)
  t416 = (v10132 ^ v10128)
  t417 = (v10134 * v10128)
  t418 = (v10145 >> 0x3c)
  t419 = (v10154 >> 0x20)
  t420 = (v10156 >> (zext<64>(extract<7:0>(v10147)) & 0x3f))
  t421 = (v10163 ^ v10141)
  t422 = (v10180 * v10128)
  t423 = (v10193 ^ v10191)
  t424 = (v10195 * v10191)
  t425 = (v10206 >> 0x3c)
  t426 = (v10215 >> 0x20)
  t427 = (v10217 >> (zext<64>(extract<7:0>(v10208)) & 0x3f))
  t428 = (v10224 ^ v10202)
  t429 = (v10231 * v10191)
  t430 = (v10238 ^ v10187)
  t431 = (v10251 ^ v10249)
  t432 = (v10253 * v10249)
  t433 = (v10264 >> 0x3c)
  t434 = (v10273 >> 0x20)
  t435 = (v10275 >> (zext<64>(extract<7:0>(v10266)) & 0x3f))
  t436 = (v10289 ^ v10242)
  t437 = (v10282 ^ v10260)
  t438 = (v10298 * v10249)
  t439 = (v10305 ^ v10187)
  t440 = (v10316 ^ v10309)
  t441 = (v10318 | v10291)
  t442 = (v10334 ^ v10332)
  t443 = (v10336 * v10332)
  t444 = (v10347 >> 0x3c)
  t445 = (v10356 >> 0x20)
  t446 = (v10358 >> (zext<64>(extract<7:0>(v10349)) & 0x3f))
  t447 = (v10365 ^ v10343)
  t448 = (v10372 * v10332)
  t449 = (v10379 ^ v10187)
  t450 = (v10390 ^ v10383)
  t451 = (v10392 | v10325)
  t452 = concat(0x0, ((v10432 == 1) ? 0x1 : 0x0))
  t453 = (v10449 ^ v10447)
  t454 = (v10451 * v10447)
  t455 = (v10462 >> 0x3c)
  t456 = (v10471 >> 0x20)
  t457 = (v10473 >> (zext<64>(extract<7:0>(v10464)) & 0x3f))
  t458 = (v10480 ^ v10458)
  t459 = (v10487 * v10447)
  t460 = (v10494 ^ v10187)
  t461 = (v10556 + v10548)
  t462 = (v10672 * v10674)
  t463 = (v10901 - v10903)
  t464 = (v10937 & v10939)
  t465 = (v10941 + v10941)
  t466 = (v10939 + v10935)
  t467 = (v10956 - v10948)
  t468 = (v10976 + v10927)
  t469 = (v10992 & v10990)
  t470 = (v10964 & v10990)
  t471 = (v11008 >> 0x25)
  t472 = (v11017 >> 0x24)
  t473 = zext<?>(v11026)
  t474 = (v10974 & v10990)
  t475 = concat(0x0, (((~(v11050) & ~(v11054)) == 1) ? 0x1 : 0x0))
  t476 = zext<?>(v11058)
  t477 = zext<?>(v11074)
  t478 = zext<?>(v11083)
  t479 = zext<?>(v11092)
  t480 = (v11093 << 0x25)
  t481 = (v11101 | v11034)
  t482 = (v11115 - v10919)
  t483 = (v11139 - v10919)
  t484 = zext<?>(v11362)
  t485 = concat(extract<63:8>(v11363), (((v9966 == 0) ? 0x1 : 0x0) | v9783))
  t486 = concat(0x0, (((v9860 == 0) ? 0x1 : 0x0) | 0x1))
  t487 = concat(0x0, ((((v9860 == 0) ? 0x1 : 0x0) | 0x1) | (((v9966 == 0) ? 0x1 : 0x0) | v9783)))
  t488 = (v11397 | v5036)
  t489 = concat(0x0, ((v11404 == 0) ? 0x1 : 0x0))
  t490 = (v11433 | v11406)
  t491 = concat(0x0, (((v11404 == 0) ? 0x1 : 0x0) | 0x1))
  t492 = zext<?>(v11455)
  t493 = zext<?>(v11459)
  t494 = zext<?>(v11462)
  t495 = (v11477 * v11470)
  t496 = (v11483 + v11479)
  t497 = (v10935 - v11108)
  t498 = (v11440 * v11495)
  t499 = (v11503 + v11108)
  t500 = zext<?>(v11532)
  t501 = zext<?>(v11540)
  t502 = (v11493 * v11530)
  t503 = zext<?>(v11579)
  t504 = (v11612 >> 0x1d)
  t505 = zext<?>(v11621)
  t506 = zext<?>(v11624)
  t507 = concat(0x0, (((~(v11641) & ~(v11645)) == 1) ? 0x1 : 0x0))
  t508 = concat(0x0, (((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0))
  t509 = zext<?>(v11666)
  t510 = zext<?>(v11677)
  t511 = zext<?>(v11686)
  t512 = (v11687 << 0x1d)
  t513 = zext<?>(v11711)
  t514 = zext<?>(v11719)
  t515 = (v11530 >> 0x3a)
  t516 = concat(0x0, extract<7:0>(v11734))
  t517 = concat(0x0, (((~(v11752) & ~(v11756)) == 1) ? 0x1 : 0x0))
  t518 = zext<?>(v11760)
  t519 = concat(extract<63:8>(v11761), ((v11774 == 1) ? 0x1 : 0x0))
  t520 = concat(0x0, ((((~(v11641) & ~(v11645)) == 1) ? 0x1 : 0x0) & ((v11774 == 1) ? 0x1 : 0x0)))
  t521 = concat(0x0, (((((~(v11641) & ~(v11645)) == 1) ? 0x1 : 0x0) & ((v11774 == 1) ? 0x1 : 0x0)) | (((~(v11752) & ~(v11756)) == 1) ? 0x1 : 0x0)))
  t522 = concat(extract<63:8>(v11761), (((~(v11794) & ~(v11798)) == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v11802)
  t524 = zext<?>(v11811)
  t525 = concat(extract<63:8>(v11812), ((v11825 == 1) ? 0x1 : 0x0))
  t526 = concat(0x0, (extract<7:0>(v11734) + (((((~(v11641) & ~(v11645)) == 1) ? 0x1 : 0x0) & ((v11774 == 1) ? 0x1 : 0x0)) | (((~(v11752) & ~(v11756)) == 1) ? 0x1 : 0x0))))
  t527 = concat(0x0, ((((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0) & ((v11825 == 1) ? 0x1 : 0x0)))
  t528 = concat(0x0, (((((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0) & ((v11825 == 1) ? 0x1 : 0x0)) | (((~(v11794) & ~(v11798)) == 1) ? 0x1 : 0x0)))
  t529 = concat(0x0, ((((((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0) & ((v11825 == 1) ? 0x1 : 0x0)) | (((~(v11794) & ~(v11798)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11734)))
  t530 = concat(0x0, ((extract<7:0>(v11734) + (((((~(v11641) & ~(v11645)) == 1) ? 0x1 : 0x0) & ((v11774 == 1) ? 0x1 : 0x0)) | (((~(v11752) & ~(v11756)) == 1) ? 0x1 : 0x0))) - ((((((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0) & ((v11825 == 1) ? 0x1 : 0x0)) | (((~(v11794) & ~(v11798)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11734))))
  t531 = zext<?>(v11876)
  t532 = (v11877 << 0x3a)
  t533 = (v11704 & v11886)
  t534 = (v11888 | v11879)
  t535 = (v11902 * v11904)
  t536 = (v11904 - v11895)
  t537 = (v11934 - v11922)
  t538 = (v11949 + v11941)
  t539 = (v11906 - v11922)
  t540 = zext<?>(v12282)
  t541 = zext<?>(v12285)
  t542 = zext<?>(v12293)
  t543 = zext<?>(v12316)
  t544 = (v12324 >> 0x1d)
  t545 = zext<?>(v12335)
  t546 = zext<?>(v12338)
  t547 = concat(0x0, (((((v7941 >> 0x5) + zext<?>(v8095)) - ((((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0) + zext<?>(v8109))) << 0x5) | ((extract<7:0>((0x1c + v8028)) - ((v7941 & 0xc) + (v7941 & 0xc))) & 0x1f)))
  t548 = zext<?>(v12416)
  t549 = zext<?>(v12425)
  t550 = (v12417 << 0x1d)
  t551 = (v12317 | v12433)
  t552 = (v12326 >> 0x3a)
  t553 = concat(extract<63:8>(v12433), 0x1)
  t554 = concat(extract<63:8>(v12339), 0x0)
  t555 = concat(0x0, extract<7:0>(v12455))
  t556 = (v12440 & v12568)
  t557 = zext<?>(v12578)
  t558 = (v12579 << 0x3a)
  t559 = (v12570 | v12581)
  t560 = (v12597 ^ v12595)
  t561 = (v12599 * v12595)
  t562 = (v12610 >> 0x3c)
  t563 = (v12619 >> 0x20)
  t564 = (v12621 >> (zext<64>(extract<7:0>(v12612)) & 0x3f))
  t565 = (v12637 ^ v12635)
  t566 = (v12639 * v12635)
  t567 = (v12650 >> 0x3c)
  t568 = (v12659 >> 0x20)
  t569 = (v12661 >> (zext<64>(extract<7:0>(v12652)) & 0x3f))
  t570 = (v12628 ^ v12606)
  t571 = (v12675 * v12595)
  t572 = (v12668 ^ v12646)
  t573 = (v12686 * v12635)
  t574 = (v12693 ^ v12682)
  t575 = (v12704 ^ v12697)
  t576 = (v12715 ^ v12713)
  t577 = (v12717 * v12713)
  t578 = (v12728 >> 0x3c)
  t579 = (v12737 >> 0x20)
  t580 = (v12739 >> (zext<64>(extract<7:0>(v12730)) & 0x3f))
  t581 = (v12746 ^ v12724)
  t582 = (v12753 * v12713)
  t583 = (v12760 ^ v12682)
  t584 = (v12771 ^ v12764)
  t585 = (v12773 | v12706)
  t586 = (v12588 ^ v12787)
  t587 = (v12789 * v12787)
  t588 = (v12800 >> 0x3c)
  t589 = (v12809 >> 0x20)
  t590 = (v12811 >> (zext<64>(extract<7:0>(v12802)) & 0x3f))
  t591 = (v12818 ^ v12796)
  t592 = (v12825 * v12787)
  t593 = (v12832 ^ v12682)
  t594 = (v12843 ^ v12836)
  t595 = (v12845 | v12780)
  t596 = concat(0x0, ((v12864 == 0) ? 0x1 : 0x0))
  t597 = (v12987 & 0xffffffffffffff00)
  t598 = (v12983 | v12989)
  t599 = (v13022 | v12989)
  t600 = (v13031 * v13024)
  t601 = (v13033 - v12996)
  t602 = (v12985 - v12996)
  t603 = zext<?>(v13089)
  t604 = zext<?>(v13098)
  t605 = (v13107 * v13099)
  t606 = (v13319 | v9773)
  t607 = (v13321 | v9968)
  t608 = (v13328 | v9862)
  t609 = (v13353 * v13351)
  t610 = (v13359 + v13355)
  t611 = (v13361 * v3068)
  t612 = (v13465 + v13457)
  t613 = (v13499 + v13497)
  t614 = (v13914 * v13912)
  t615 = (v13920 >> 0x20)
  t616 = (v13929 >> 0x3c)
  t617 = (v13922 >> (zext<64>(extract<7:0>(v13931)) & 0x3f))
  t618 = (v13938 ^ v13916)
  t619 = (v13947 * v13912)
  t620 = (v13954 ^ v13908)
  t621 = (v13979 * v13958)
  t622 = -(v13981)
  t623 = (v13997 * v13958)
  t624 = (v14003 ^ v13908)
  t625 = (v14005 ^ v13999)
  t626 = (v14019 * v13958)
  t627 = (v14025 - v14021)
  t628 = extract<63:56>(v2048)
  t629 = extract<55:48>(v2048)
  t630 = extract<47:40>(v2048)
  t631 = extract<39:32>(v2048)
  t632 = extract<31:24>(v2048)
  t633 = extract<23:16>(v2048)
  t634 = extract<15:8>(v2048)
  t635 = extract<63:56>(v2050)
  t636 = extract<55:48>(v2050)
  t637 = extract<47:40>(v2050)
  t638 = extract<39:32>(v2050)
  t639 = extract<31:24>(v2050)
  t640 = extract<23:16>(v2050)
  t641 = extract<15:8>(v2050)
  t642 = extract<63:56>(v2054)
  t643 = extract<55:48>(v2054)
  t644 = extract<47:40>(v2054)
  t645 = extract<39:32>(v2054)
  t646 = extract<31:24>(v2054)
  t647 = extract<23:16>(v2054)
  t648 = extract<15:8>(v2054)
  t649 = extract<63:56>(v2058)
  t650 = extract<55:48>(v2058)
  t651 = extract<47:40>(v2058)
  t652 = extract<39:32>(v2058)
  t653 = extract<31:24>(v2058)
  t654 = extract<23:16>(v2058)
  t655 = extract<15:8>(v2058)
  t656 = extract<63:56>(v2056)
  t657 = extract<55:48>(v2056)
  t658 = extract<47:40>(v2056)
  t659 = extract<39:32>(v2056)
  t660 = extract<31:24>(v2056)
  t661 = extract<23:16>(v2056)
  t662 = extract<15:8>(v2056)
  t663 = extract<63:56>(v2051)
  t664 = extract<55:48>(v2051)
  t665 = extract<47:40>(v2051)
  t666 = extract<39:32>(v2051)
  t667 = extract<31:24>(v2051)
  t668 = extract<23:16>(v2051)
  t669 = extract<15:8>(v2051)
  t670 = extract<63:56>(v2053)
  t671 = extract<55:48>(v2053)
  t672 = extract<47:40>(v2053)
  t673 = extract<39:32>(v2053)
  t674 = extract<31:24>(v2053)
  t675 = extract<23:16>(v2053)
  t676 = extract<15:8>(v2053)
  t677 = extract<63:56>(v2055)
  t678 = extract<55:48>(v2055)
  t679 = extract<47:40>(v2055)
  t680 = extract<39:32>(v2055)
  t681 = extract<31:24>(v2055)
  t682 = extract<23:16>(v2055)
  t683 = extract<15:8>(v2055)
  t684 = extract<63:56>(v2057)
  t685 = extract<55:48>(v2057)
  t686 = extract<47:40>(v2057)
  t687 = extract<39:32>(v2057)
  t688 = extract<31:24>(v2057)
  t689 = extract<23:16>(v2057)
  t690 = extract<15:8>(v2057)
  t691 = extract<63:56>(v2403)
  t692 = extract<55:48>(v2403)
  t693 = extract<47:40>(v2403)
  t694 = extract<39:32>(v2403)
  t695 = extract<31:24>(v2403)
  t696 = extract<23:16>(v2403)
  t697 = extract<15:8>(v2403)
  t698 = extract<63:56>(v2059)
  t699 = extract<55:48>(v2059)
  t700 = extract<47:40>(v2059)
  t701 = extract<39:32>(v2059)
  t702 = extract<31:24>(v2059)
  t703 = extract<23:16>(v2059)
  t704 = extract<15:8>(v2059)
  t705 = extract<63:56>(v2049)
  t706 = extract<55:48>(v2049)
  t707 = extract<47:40>(v2049)
  t708 = extract<39:32>(v2049)
  t709 = extract<31:24>(v2049)
  t710 = extract<23:16>(v2049)
  t711 = extract<15:8>(v2049)
  t712 = extract<63:56>(v2805)
  t713 = extract<55:48>(v2805)
  t714 = extract<47:40>(v2805)
  t715 = extract<39:32>(v2805)
  t716 = extract<31:24>(v2805)
  t717 = extract<23:16>(v2805)
  t718 = extract<15:8>(v2805)
  t719 = extract<63:56>(v2818)
  t720 = extract<55:48>(v2818)
  t721 = extract<47:40>(v2818)
  t722 = extract<39:32>(v2818)
  t723 = extract<31:24>(v2818)
  t724 = extract<23:16>(v2818)
  t725 = extract<15:8>(v2818)
  t726 = extract<63:56>(v2975)
  t727 = extract<55:48>(v2975)
  t728 = extract<47:40>(v2975)
  t729 = extract<39:32>(v2975)
  t730 = extract<31:24>(v2975)
  t731 = extract<23:16>(v2975)
  t732 = extract<15:8>(v2975)
  t733 = extract<63:56>(v2988)
  t734 = extract<55:48>(v2988)
  t735 = extract<47:40>(v2988)
  t736 = extract<39:32>(v2988)
  t737 = extract<31:24>(v2988)
  t738 = extract<23:16>(v2988)
  t739 = extract<15:8>(v2988)
  t740 = extract<63:56>(v3003)
  t741 = extract<55:48>(v3003)
  t742 = extract<47:40>(v3003)
  t743 = extract<39:32>(v3003)
  t744 = extract<31:24>(v3003)
  t745 = extract<23:16>(v3003)
  t746 = extract<15:8>(v3003)
  t747 = extract<63:56>(v3029)
  t748 = extract<55:48>(v3029)
  t749 = extract<47:40>(v3029)
  t750 = extract<39:32>(v3029)
  t751 = extract<31:24>(v3029)
  t752 = extract<23:16>(v3029)
  t753 = extract<15:8>(v3029)
  t754 = extract<63:56>(v3042)
  t755 = extract<55:48>(v3042)
  t756 = extract<47:40>(v3042)
  t757 = extract<39:32>(v3042)
  t758 = extract<31:24>(v3042)
  t759 = extract<23:16>(v3042)
  t760 = extract<15:8>(v3042)
  t761 = extract<63:56>(v3055)
  t762 = extract<55:48>(v3055)
  t763 = extract<47:40>(v3055)
  t764 = extract<39:32>(v3055)
  t765 = extract<31:24>(v3055)
  t766 = extract<23:16>(v3055)
  t767 = extract<15:8>(v3055)
  t768 = extract<63:56>(v3068)
  t769 = extract<55:48>(v3068)
  t770 = extract<47:40>(v3068)
  t771 = extract<39:32>(v3068)
  t772 = extract<31:24>(v3068)
  t773 = extract<23:16>(v3068)
  t774 = extract<15:8>(v3068)
  t775 = extract<63:56>(v3081)
  t776 = extract<55:48>(v3081)
  t777 = extract<47:40>(v3081)
  t778 = extract<39:32>(v3081)
  t779 = extract<31:24>(v3081)
  t780 = extract<23:16>(v3081)
  t781 = extract<15:8>(v3081)
  t782 = extract<63:56>(v3471)
  t783 = extract<55:48>(v3471)
  t784 = extract<47:40>(v3471)
  t785 = extract<39:32>(v3471)
  t786 = extract<31:24>(v3471)
  t787 = extract<23:16>(v3471)
  t788 = extract<15:8>(v3471)
  t789 = extract<63:56>(v3687)
  t790 = extract<55:48>(v3687)
  t791 = extract<47:40>(v3687)
  t792 = extract<39:32>(v3687)
  t793 = extract<31:24>(v3687)
  t794 = extract<23:16>(v3687)
  t795 = extract<15:8>(v3687)
  t796 = extract<31:0>(v3719)
  t797 = (0x2f9e95c7 >> (zext<32>((0x70 & extract<7:0>(v3687))) & 0x1f))
  t798 = extract<31:0>((v4668 + v4668))
  t799 = (extract<7:0>(v4656) & 0x1f)
  t800 = ((extract<7:0>(v4656) & 0x1f) - ((extract<7:0>(v4656) - extract<7:0>((v4668 + v4668))) & 0x1f))
  t801 = (((((extract<7:0>(v4656) >> 0x5) + zext<?>(v4724)) - zext<?>(v4747)) << 0x5) | ((extract<7:0>(v4656) - extract<7:0>((v4668 + v4668))) & 0x1f))
  t802 = extract<63:56>(v4931)
  t803 = extract<55:48>(v4931)
  t804 = extract<47:40>(v4931)
  t805 = extract<39:32>(v4931)
  t806 = extract<31:24>(v4931)
  t807 = extract<23:16>(v4931)
  t808 = extract<15:8>(v4931)
  t809 = extract<63:56>(v5036)
  t810 = extract<55:48>(v5036)
  t811 = extract<47:40>(v5036)
  t812 = extract<39:32>(v5036)
  t813 = extract<31:24>(v5036)
  t814 = extract<23:16>(v5036)
  t815 = extract<15:8>(v5036)
  t816 = extract<63:56>(v5116)
  t817 = extract<55:48>(v5116)
  t818 = extract<47:40>(v5116)
  t819 = extract<39:32>(v5116)
  t820 = extract<31:24>(v5116)
  t821 = extract<23:16>(v5116)
  t822 = extract<15:8>(v5116)
  t823 = (extract<31:0>(v5136) & extract<31:0>(v5054))
  t824 = extract<63:56>(v5139)
  t825 = extract<55:48>(v5139)
  t826 = extract<47:40>(v5139)
  t827 = extract<39:32>(v5139)
  t828 = extract<31:24>(v5138)
  t829 = extract<23:16>(v5138)
  t830 = extract<15:8>(v5138)
  t831 = extract<63:56>(v5190)
  t832 = extract<55:48>(v5190)
  t833 = extract<47:40>(v5190)
  t834 = extract<39:32>(v5190)
  t835 = extract<31:24>(v5190)
  t836 = extract<23:16>(v5190)
  t837 = extract<15:8>(v5190)
  t838 = extract<63:56>(v5209)
  t839 = extract<55:48>(v5209)
  t840 = extract<47:40>(v5209)
  t841 = extract<39:32>(v5209)
  t842 = extract<31:24>(v5209)
  t843 = extract<23:16>(v5209)
  t844 = extract<15:8>(v5209)
  t845 = concat(0x0, 0x0, 0x0, v4778)
  t846 = extract<63:56>(v5225)
  t847 = extract<55:48>(v5225)
  t848 = extract<47:40>(v5225)
  t849 = extract<39:32>(v5225)
  t850 = extract<63:56>(v5261)
  t851 = extract<55:48>(v5261)
  t852 = extract<47:40>(v5261)
  t853 = extract<39:32>(v5261)
  t854 = (extract<31:0>(v5367) ^ extract<31:0>(v5378))
  t855 = extract<63:56>(v5414)
  t856 = extract<55:48>(v5414)
  t857 = extract<47:40>(v5414)
  t858 = extract<39:32>(v5414)
  t859 = extract<31:24>(v5414)
  t860 = extract<23:16>(v5414)
  t861 = extract<15:8>(v5414)
  t862 = extract<31:0>(v5403)
  t863 = extract<63:56>(v5403)
  t864 = extract<55:48>(v5403)
  t865 = extract<47:40>(v5403)
  t866 = extract<39:32>(v5403)
  t867 = extract<31:24>(v5403)
  t868 = extract<23:16>(v5403)
  t869 = extract<15:8>(v5403)
  t870 = extract<31:0>(v5495)
  t871 = extract<31:0>((v5506 + v5464))
  t872 = (v5224 & 0x1ffff)
  t873 = extract<31:24>(v5534)
  t874 = extract<23:16>(v5534)
  t875 = extract<15:8>(v5534)
  t876 = extract<31:24>(v5549)
  t877 = extract<23:16>(v5549)
  t878 = extract<15:8>(v5549)
  t879 = extract<31:24>(v5566)
  t880 = extract<23:16>(v5566)
  t881 = extract<15:8>(v5566)
  t882 = extract<31:0>(v5475)
  t883 = (v5393 ^ 0x81600993)
  t884 = extract<63:56>(v5608)
  t885 = extract<55:48>(v5608)
  t886 = extract<47:40>(v5608)
  t887 = extract<39:32>(v5608)
  t888 = extract<31:24>(v5607)
  t889 = extract<23:16>(v5607)
  t890 = extract<15:8>(v5607)
  t891 = extract<63:56>(v5630)
  t892 = extract<55:48>(v5630)
  t893 = extract<47:40>(v5630)
  t894 = extract<39:32>(v5630)
  t895 = extract<31:24>(v5630)
  t896 = extract<23:16>(v5630)
  t897 = extract<15:8>(v5630)
  t898 = (v5393 ^ 0x5af0d2a7)
  t899 = extract<31:0>((0xfffffffffbf0ca75 + v5649))
  t900 = (v5656 & 0x1ffff)
  t901 = extract<31:0>(v5464)
  t902 = (((extract<7:0>(v5403) ^ 0x32) + 0x40) & 0x1f)
  t903 = extract<31:0>(v5724)
  t904 = ((extract<7:0>((v5506 + v5464)) & 0x1f) - (((extract<7:0>(v5403) ^ 0x44) + 0x6e) & 0x1f))
  t905 = ((extract<7:0>((v5506 + v5464)) & 0x1f) - ((extract<7:0>((v5506 + v5464)) - (((extract<7:0>(v5403) ^ 0x32) + 0x40) | ((extract<7:0>(v5403) ^ 0x44) + 0x6e))) & 0x1f))
  t906 = (v5648 + 0xfbf0ca75)
  t907 = (v6010 & 0x1ffff)
  t908 = extract<31:24>(v6021)
  t909 = extract<23:16>(v6021)
  t910 = extract<15:8>(v6021)
  t911 = extract<7:0>(v6021)
  t912 = extract<31:0>(v6036)
  t913 = (v5656 >> 0x11)
  t914 = (v6021 - v5661)
  t915 = extract<31:0>(v6078)
  t916 = (v6086 << 0x11)
  t917 = (v6089 | v6021)
  t918 = (v6097 >> (zext<32>(((extract<7:0>(v6036) ^ 0xf8) - 0x1)) & 0x1f))
  t919 = (0x3c5b77e9 << (zext<32>(((extract<7:0>(v6036) ^ 0x37) + 0x57)) & 0x1f))
  t920 = extract<31:0>((v6106 + v6011))
  t921 = (v6010 & v6105)
  t922 = (v6166 + v6166)
  t923 = (v6163 - v6174)
  t924 = extract<31:24>(v6185)
  t925 = extract<23:16>(v6185)
  t926 = extract<15:8>(v6185)
  t927 = (v6185 & 0xff)
  t928 = (v6155 >> 0x10)
  t929 = (v6219 & 0xff)
  t930 = (v6229 * v6205)
  t931 = extract<15:8>(v6155)
  t932 = zext<?>(v6244)
  t933 = extract<31:24>(v6155)
  t934 = extract<23:16>(v6155)
  t935 = extract<7:0>(v6155)
  t936 = (v6205 * v6245)
  t937 = extract<31:24>(v6245)
  t938 = extract<23:16>(v6245)
  t939 = extract<15:8>(v6245)
  t940 = extract<15:8>(v6255)
  t941 = zext<?>(v6269)
  t942 = (v6155 & 0xff)
  t943 = zext<?>(v6289)
  t944 = (v6290 * v6277)
  t945 = extract<31:24>(v6277)
  t946 = extract<23:16>(v6277)
  t947 = extract<15:8>(v6277)
  t948 = extract<7:0>(v6277)
  t949 = extract<15:8>(v6295)
  t950 = zext<?>(v6309)
  t951 = (v6290 * v6245)
  t952 = (v6237 + v6317)
  t953 = (v6270 + v6322)
  t954 = (v6163 & 0x1ffff)
  t955 = extract<31:24>(v6342)
  t956 = extract<23:16>(v6342)
  t957 = extract<15:8>(v6342)
  t958 = extract<7:0>(v6342)
  t959 = (v6185 & 0x1ffff)
  t960 = (v6205 * v6277)
  t961 = (v6255 << 0x8)
  t962 = (v6295 << 0x8)
  t963 = extract<31:24>(v6331)
  t964 = extract<23:16>(v6331)
  t965 = extract<15:8>(((extract<15:0>(v6331) + extract<15:0>(v6310)) + zext<?>(v6392)))
  t966 = extract<31:0>(v6398)
  t967 = (v6219 * v6290)
  t968 = (v6374 + extract<31:0>(v6390))
  t969 = (v6418 & v6185)
  t970 = (v6431 + v6431)
  t971 = (v6185 - v6439)
  t972 = (v6021 >> 0x10)
  t973 = extract<31:0>((v6464 + (v6078 * 0x2)))
  t974 = (v6105 >> 0x10)
  t975 = (v6476 & v6471)
  t976 = (v6155 >> 0x18)
  t977 = (v6496 * v6185)
  t978 = (v6361 >> 0x10)
  t979 = (v6105 >> 0x11)
  t980 = (v6342 - v6361)
  t981 = (v6342 - v6021)
  t982 = (extract<31:0>(v6553) - extract<31:0>(v6537))
  t983 = extract<31:0>((v6512 + (v6562 * 0x2)))
  t984 = (v6570 & 0xff)
  t985 = (v6577 * v6277)
  t986 = (v6561 & 0xffff)
  t987 = (v6594 >> 0x7)
  t988 = (v6602 * v6155)
  t989 = (v6504 + v6413)
  t990 = (v6245 * v6570)
  t991 = (v6615 + v6626)
  t992 = (v6631 + v6610)
  t993 = (v6640 << 0x8)
  t994 = (extract<15:0>(v6418) - (extract<15:0>(v6382) + extract<15:0>(v6369)))
  t995 = (extract<31:0>(v6668) + v6585)
  t996 = (v6676 + v6649)
  t997 = (v6685 << 0x10)
  t998 = (v6418 & 0xffff)
  t999 = (v6706 | v6696)
  t1000 = (v6685 & v6570)
  t1001 = (v6450 + v6714)
  t1002 = (v6714 + v6185)
  t1003 = (v6685 & 0xffff)
  t1004 = (v6714 & 0x1ffff)
  t1005 = (v6732 & 0x1ffff)
  t1006 = (v6752 >> 0x1)
  t1007 = (v6743 & 0x1ffff)
  t1008 = (v6805 - v6772)
  t1009 = (v6805 - v6762)
  t1010 = (extract<31:0>(v6837) - extract<31:0>(v6821))
  t1011 = (v6845 << 0x11)
  t1012 = (v6856 | v6772)
  t1013 = extract<31:0>(v6789)
  t1014 = (v6864 >> (zext<32>(((extract<7:0>(v6780) ^ 0x4d) + 0x63)) & 0x1f))
  t1015 = extract<31:0>((v6876 + v6733))
  t1016 = (v6732 & v6875)
  t1017 = (v6886 + v6886)
  t1018 = (v6883 - v6894)
  t1019 = (v6772 >> 0x10)
  t1020 = extract<31:0>((v6917 + (v6846 * 0x2)))
  t1021 = (v6875 >> 0x10)
  t1022 = (v6929 & v6924)
  t1023 = (v6883 & 0x1ffff)
  t1024 = (v6875 >> 0x11)
  t1025 = (v6905 & 0x1ffff)
  t1026 = (v6945 - v6961)
  t1027 = (v6945 - v6772)
  t1028 = (extract<31:0>(v6993) - extract<31:0>(v6977))
  t1029 = (v7001 << 0x11)
  t1030 = (v6961 | v7010)
  t1031 = (v7010 >> 0x12)
  t1032 = extract<31:0>(v7086)
  t1033 = (v7094 & 0x1ffff)
  t1034 = extract<31:0>((0xffffffffea06fd61 + v7105))
  t1035 = (v5607 + extract<31:0>(v7086))
  t1036 = (v7110 + 0xea06fd61)
  t1037 = (v7119 & 0x1ffff)
  t1038 = (v7107 >> 0x11)
  t1039 = (v7130 - v7097)
  t1040 = ((extract<15:0>(v7146) + extract<15:0>(v7138)) + zext<?>(v7155))
  t1041 = zext<?>(v7169)
  t1042 = (v7170 << 0x11)
  t1043 = (v7175 | v7130)
  t1044 = extract<31:0>(v7191)
  t1045 = (v7183 >> (zext<32>(-((((extract<7:0>(v5475) ^ 0x8) + 0xdd) & 0x1f))) & 0x1f))
  t1046 = (0x3c5b77e9 << (zext<32>(((extract<7:0>(v5475) ^ 0x8) + 0xdd)) & 0x1f))
  t1047 = (v7224 & 0xff)
  t1048 = extract<15:8>(v7119)
  t1049 = zext<?>(v7246)
  t1050 = extract<31:24>(v7119)
  t1051 = extract<23:16>(v7119)
  t1052 = (v7247 * v7238)
  t1053 = extract<15:8>(v7261)
  t1054 = zext<?>(v7266)
  t1055 = extract<31:24>(v7267)
  t1056 = extract<23:16>(v7267)
  t1057 = extract<15:8>(v7267)
  t1058 = (v7119 & 0xff)
  t1059 = (v7224 >> 0x10)
  t1060 = (v7291 & 0xff)
  t1061 = (v7301 * v7279)
  t1062 = extract<15:8>(v7224)
  t1063 = zext<?>(v7316)
  t1064 = (v7279 * v7317)
  t1065 = extract<15:8>(v7320)
  t1066 = zext<?>(v7325)
  t1067 = (v7247 * v7317)
  t1068 = (v7333 + v7309)
  t1069 = (v7326 + v7338)
  t1070 = (v7279 * v7238)
  t1071 = (v7261 << 0x8)
  t1072 = (v7320 << 0x8)
  t1073 = (v7130 >> 0x10)
  t1074 = extract<31:0>((v7394 + (v7171 * 0x2)))
  t1075 = (v7170 >> 0x7)
  t1076 = (v7404 * v7224)
  t1077 = (v7224 >> 0x18)
  t1078 = (v7417 * v7119)
  t1079 = (v7291 * v7247)
  t1080 = (v7430 + v7425)
  t1081 = (0xff & v7401)
  t1082 = (v7446 * v7238)
  t1083 = (v7401 * v7317)
  t1084 = (v7459 + v7435)
  t1085 = (v7412 + v7464)
  t1086 = (v7361 + extract<31:0>(v7377))
  t1087 = (v7473 << 0x8)
  t1088 = (extract<15:0>(v7482) - (extract<15:0>(v7369) + extract<15:0>(v7356)))
  t1089 = (extract<31:0>(v7507) + v7491)
  t1090 = (v7515 << 0x10)
  t1091 = (v7482 & 0xffff)
  t1092 = (v7536 | v7526)
  t1093 = extract<31:0>((v7212 + v7552))
  t1094 = (v7554 + v7544)
  t1095 = (v7544 & v7211)
  t1096 = (v7557 - v7568)
  t1097 = extract<31:24>(v7544)
  t1098 = extract<23:16>(v7544)
  t1099 = extract<15:8>(v7544)
  t1100 = (v7544 + v7211)
  t1101 = (v7592 - v7568)
  t1102 = (v7515 & 0xffff)
  t1103 = (v7603 & v5224)
  t1104 = (v7622 + v7622)
  t1105 = (v7576 - v7630)
  t1106 = extract<31:24>((v7544 & 0x1ffff))
  t1107 = extract<23:16>((v7544 & 0x1ffff))
  t1108 = extract<15:8>((v7544 & 0x1ffff))
  t1109 = (v7544 & 0x1ffff)
  t1110 = (v7576 & 0x1ffff)
  t1111 = (v7592 & 0x1ffff)
  t1112 = (v7603 & 0x1ffff)
  t1113 = (v5224 >> 0x11)
  t1114 = (v7211 >> 0x11)
  t1115 = (v7612 >> 0x1)
  t1116 = (v7744 & v7736)
  t1117 = (v7680 - v7672)
  t1118 = (v7744 + v7736)
  t1119 = (v7779 - v7754)
  t1120 = (v5566 >> 0x10)
  t1121 = (v7680 >> 0x10)
  t1122 = (v7672 - (v7544 & 0x1ffff))
  t1123 = extract<31:0>(v7825)
  t1124 = (v7833 - extract<31:0>(v7777))
  t1125 = extract<31:0>((v7810 + (v7837 * 0x2)))
  t1126 = extract<31:0>((v7802 + (v7728 * 0x2)))
  t1127 = (v7845 & v7848)
  t1128 = (v7641 & 0x1ffff)
  t1129 = (v7664 - v7859)
  t1130 = (v7664 - v5566)
  t1131 = (extract<31:0>(v7891) - extract<31:0>(v7777))
  t1132 = (v7899 - extract<31:0>(v7875))
  t1133 = (v7908 << 0x11)
  t1134 = (v7917 | v7859)
  t1135 = extract<31:24>(v7925)
  t1136 = extract<23:16>(v7925)
  t1137 = extract<15:8>(v7925)
  t1138 = extract<7:0>(v7925)
  t1139 = extract<63:56>(v7983)
  t1140 = extract<55:48>(v7983)
  t1141 = extract<47:40>(v7983)
  t1142 = extract<39:32>(v7983)
  t1143 = extract<31:24>(v7983)
  t1144 = extract<23:16>(v7983)
  t1145 = extract<15:8>(v7983)
  t1146 = extract<63:56>(v8012)
  t1147 = extract<55:48>(v8012)
  t1148 = extract<47:40>(v8012)
  t1149 = extract<39:32>(v8012)
  t1150 = extract<31:24>(v8012)
  t1151 = extract<23:16>(v8012)
  t1152 = extract<15:8>(v8012)
  t1153 = zext<?>(v7941)
  t1154 = extract<31:0>((0x1c + v8028))
  t1155 = (((extract<7:0>((0x1c + v8028)) - ((v7941 & 0xc) + (v7941 & 0xc))) & 0x1f) - (extract<7:0>((0x1c + v8028)) & 0x1f))
  t1156 = ((extract<7:0>((0x1c + v8028)) & 0x1f) - 0x1c)
  t1157 = (v9944 - v9951)
  t1158 = extract<63:56>(v10058)
  t1159 = extract<55:48>(v10058)
  t1160 = extract<47:40>(v10058)
  t1161 = extract<39:32>(v10058)
  t1162 = extract<31:24>(v10058)
  t1163 = extract<23:16>(v10058)
  t1164 = extract<15:8>(v10058)
  t1165 = extract<63:56>(v10498)
  t1166 = extract<55:48>(v10498)
  t1167 = extract<47:40>(v10498)
  t1168 = extract<39:32>(v10498)
  t1169 = extract<31:24>(v10498)
  t1170 = extract<23:16>(v10498)
  t1171 = extract<15:8>(v10498)
  t1172 = (extract<31:0>(v11019) & 0x68fb8)
  t1173 = (v11034 - v11001)
  t1174 = (extract<31:0>(v11056) | v11026)
  t1175 = (v11001 - v10994)
  t1176 = (extract<31:0>(v11010) + zext<?>(v11068))
  t1177 = (v11074 - v11058)
  t1178 = (v11083 + 0x347dc)
  t1179 = extract<63:56>(v11222)
  t1180 = extract<55:48>(v11222)
  t1181 = extract<47:40>(v11222)
  t1182 = extract<39:32>(v11222)
  t1183 = extract<31:24>(v11222)
  t1184 = extract<23:16>(v11222)
  t1185 = extract<15:8>(v11222)
  t1186 = extract<31:0>(v11360)
  t1187 = (((v11404 == 0) ? 0x1 : 0x0) | 0x1)
  t1188 = zext<?>(v11454)
  t1189 = ((((v9860 == 0) ? 0x1 : 0x0) | 0x1) | (((v9966 == 0) ? 0x1 : 0x0) | v9783))
  t1190 = zext<?>(v11458)
  t1191 = (v11459 & v11455)
  t1192 = extract<63:56>(v11507)
  t1193 = extract<55:48>(v11507)
  t1194 = extract<47:40>(v11507)
  t1195 = extract<39:32>(v11507)
  t1196 = extract<31:24>(v11507)
  t1197 = extract<23:16>(v11507)
  t1198 = extract<15:8>(v11507)
  t1199 = extract<31:0>(v11530)
  t1200 = extract<63:56>(v11553)
  t1201 = extract<55:48>(v11553)
  t1202 = extract<47:40>(v11553)
  t1203 = extract<39:32>(v11553)
  t1204 = extract<31:24>(v11553)
  t1205 = extract<23:16>(v11553)
  t1206 = extract<15:8>(v11553)
  t1207 = (v11540 & 0x1fffffff)
  t1208 = extract<31:0>(v11614)
  t1209 = -(v11579)
  t1210 = (v11621 + extract<31:0>(v11647))
  t1211 = (v11666 - v11624)
  t1212 = (v11677 - extract<31:0>(v11664))
  t1213 = (v11666 & 0x1fffffff)
  t1214 = (v11686 & 0x1fffffff)
  t1215 = -(v11711)
  t1216 = (extract<31:0>(v11614) + extract<31:0>(v11647))
  t1217 = (v11760 & 0x1fffffff)
  t1218 = (v11719 - v11711)
  t1219 = (v11624 + extract<31:0>(v11664))
  t1220 = -(v11802)
  t1221 = (v11811 & 0x1fffffff)
  t1222 = ((extract<7:0>(v11734) + (((((~(v11641) & ~(v11645)) == 1) ? 0x1 : 0x0) & ((v11774 == 1) ? 0x1 : 0x0)) | (((~(v11752) & ~(v11756)) == 1) ? 0x1 : 0x0))) - ((((((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0) & ((v11825 == 1) ? 0x1 : 0x0)) | (((~(v11794) & ~(v11798)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11734)))
  t1223 = zext<?>(v11875)
  t1224 = extract<31:0>(v12280)
  t1225 = (v12282 & 0x1fffffff)
  t1226 = (v12293 & 0x1fffffff)
  t1227 = extract<31:0>(v12328)
  t1228 = (v12335 & 0x1fffffff)
  t1229 = (((((v7941 >> 0x5) + zext<?>(v8095)) - ((((~(v8085) & ~(v8089)) == 1) ? 0x1 : 0x0) + zext<?>(v8109))) << 0x5) | ((extract<7:0>((0x1c + v8028)) - ((v7941 & 0xc) + (v7941 & 0xc))) & 0x1f))
  t1230 = (0x1fffffff & v12416)
  t1231 = extract<7:0>(v12455)
  t1232 = zext<?>(v12577)
  t1233 = extract<63:56>(v12909)
  t1234 = extract<55:48>(v12909)
  t1235 = extract<47:40>(v12909)
  t1236 = extract<39:32>(v12909)
  t1237 = extract<31:24>(v12909)
  t1238 = extract<23:16>(v12909)
  t1239 = extract<15:8>(v12909)
  t1240 = extract<63:56>(v12935)
  t1241 = extract<55:48>(v12935)
  t1242 = extract<47:40>(v12935)
  t1243 = extract<39:32>(v12935)
  t1244 = extract<31:24>(v12935)
  t1245 = extract<23:16>(v12935)
  t1246 = extract<15:8>(v12935)
  t1247 = extract<63:56>(v12948)
  t1248 = extract<55:48>(v12948)
  t1249 = extract<47:40>(v12948)
  t1250 = extract<39:32>(v12948)
  t1251 = extract<31:24>(v12948)
  t1252 = extract<23:16>(v12948)
  t1253 = extract<15:8>(v12948)
  t1254 = extract<63:56>(v12029)
  t1255 = extract<55:48>(v12029)
  t1256 = extract<47:40>(v12029)
  t1257 = extract<39:32>(v12029)
  t1258 = extract<31:24>(v12029)
  t1259 = extract<23:16>(v12029)
  t1260 = extract<15:8>(v12029)
  t1261 = (0x50a04224 + extract<31:0>(v13087))
  t1262 = (v13089 + 0x6ab3053c)
  t1263 = extract<63:56>(v13300)
  t1264 = extract<55:48>(v13300)
  t1265 = extract<47:40>(v13300)
  t1266 = extract<39:32>(v13300)
  t1267 = extract<31:24>(v13300)
  t1268 = extract<23:16>(v13300)
  t1269 = extract<15:8>(v13300)
  t1270 = extract<63:56>(v13369)
  t1271 = extract<55:48>(v13369)
  t1272 = extract<47:40>(v13369)
  t1273 = extract<39:32>(v13369)
  t1274 = extract<31:24>(v13369)
  t1275 = extract<23:16>(v13369)
  t1276 = extract<15:8>(v13369)
  t1277 = extract<63:56>(v13786)
  t1278 = extract<55:48>(v13786)
  t1279 = extract<47:40>(v13786)
  t1280 = extract<39:32>(v13786)
  t1281 = extract<31:24>(v13786)
  t1282 = extract<23:16>(v13786)
  t1283 = extract<15:8>(v13786)
  t1284 = extract<63:56>(v13794)
  t1285 = extract<55:48>(v13794)
  t1286 = extract<47:40>(v13794)
  t1287 = extract<39:32>(v13794)
  t1288 = extract<31:24>(v13794)
  t1289 = extract<23:16>(v13794)
  t1290 = extract<15:8>(v13794)
  t1291 = extract<63:56>(v13826)
  t1292 = extract<55:48>(v13826)
  t1293 = extract<47:40>(v13826)
  t1294 = extract<39:32>(v13826)
  t1295 = extract<31:24>(v13826)
  t1296 = extract<23:16>(v13826)
  t1297 = extract<15:8>(v13826)
  t1298 = extract<63:56>(v13824)
  t1299 = extract<55:48>(v13824)
  t1300 = extract<47:40>(v13824)
  t1301 = extract<39:32>(v13824)
  t1302 = extract<31:24>(v13824)
  t1303 = extract<23:16>(v13824)
  t1304 = extract<15:8>(v13824)
  t1305 = extract<7:0>(v13972)
  t1306 = (0x2 * extract<7:0>(v13972))
  t1307 = (0x3 * extract<7:0>(v13972))
  t1308 = (0x4 * extract<7:0>(v13972))
  t1309 = (0x5 * extract<7:0>(v13972))
  t1310 = (0x6 * extract<7:0>(v13972))
  t1311 = (0x7 * extract<7:0>(v13972))
  t1312 = (0x8 * extract<7:0>(v13972))
  t1313 = (0x9 * extract<7:0>(v13972))
  t1314 = (0xa * extract<7:0>(v13972))
  t1315 = (0xb * extract<7:0>(v13972))
  t1316 = (0xc * extract<7:0>(v13972))
  t1317 = (0xd * extract<7:0>(v13972))
  t1318 = (0xe * extract<7:0>(v13972))
  t1319 = (0xf * extract<7:0>(v13972))
  t1320 = (0x10 * extract<7:0>(v13972))
  t1321 = (0x11 * extract<7:0>(v13972))
  t1322 = (0x12 * extract<7:0>(v13972))
  t1323 = (0x13 * extract<7:0>(v13972))
  t1324 = (0x14 * extract<7:0>(v13972))
  t1325 = (0x15 * extract<7:0>(v13972))
  t1326 = (0x16 * extract<7:0>(v13972))
  t1327 = (0x17 * extract<7:0>(v13972))
  t1328 = (0x18 * extract<7:0>(v13972))
  t1329 = (0x19 * extract<7:0>(v13972))
  t1330 = (0x1a * extract<7:0>(v13972))
  t1331 = (0x1b * extract<7:0>(v13972))
  t1332 = (0x1c * extract<7:0>(v13972))
  t1333 = (0x1d * extract<7:0>(v13972))
  t1334 = (0x1e * extract<7:0>(v13972))
  t1335 = (0x1f * extract<7:0>(v13972))
  t1336 = (0x20 * extract<7:0>(v13972))
  t1337 = (0x21 * extract<7:0>(v13972))
  t1338 = (0x22 * extract<7:0>(v13972))
  t1339 = (0x23 * extract<7:0>(v13972))
  t1340 = (0x24 * extract<7:0>(v13972))
  t1341 = (0x25 * extract<7:0>(v13972))
  t1342 = (0x26 * extract<7:0>(v13972))
  t1343 = (0x27 * extract<7:0>(v13972))
  t1344 = (0x28 * extract<7:0>(v13972))
  t1345 = (0x29 * extract<7:0>(v13972))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424f338b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ef113f: mov rbp, rsp
    rbp = v2770;

    // 0x140ef1149: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ef1154: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ef1160: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140ef116c: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x140ef1174: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140ef119c: mov r14, rsi
    r14 = v2861;

    // 0x140ef11b9: mov rdi, rsi
    rdi = v2893;

    // 0x140ef11c3: mov rax, r15
    rax = v2897;

    // 0x140ef11c9: mov rdx, rax
    rdx = v2901;

    // 0x140ef11ec: mov r13, rdi
    r13 = v2895;

    // 0x140ef11f2: add rcx, rsi
    rcx = v2948;

    // 0x140ef11fc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140ef1208: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140ef1217: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140ef121f: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140ef122e: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140ef123a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140ef1249: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140ef1258: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140ef1267: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140ef1276: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140ef12a6: mov r9, rdx
    r9 = v3118;

    // 0x140ef12b0: mov rsi, rdi
    rsi = v3127;

    // 0x140ef12d1: sub rdx, rsi
    rdx = v3172;

    // 0x140ef12de: add rcx, rsi
    rcx = v3188;

    // 0x140ef12e5: add rcx, rdx
    rcx = v3207;

    // 0x140ef130a: mov rcx, rdi
    rcx = v3127;

    // 0x140ef132f: sub rsi, rdi
    rsi = v3296;

    // 0x140ef133c: add rdx, rdi
    rdx = v3312;

    // 0x140ef1347: add rdx, rsi
    rdx = v3331;

    // 0x140ef1383: sub rsi, rcx
    rsi = v3404;

    // 0x140ef1389: add rdx, rcx
    rdx = v3424;

    // 0x140ef1390: add rdx, rsi
    rdx = v3432;

    // 0x140ef13b2: mov r15, qword ptr [rbp - 0x90]
    r15 = v2818;

    // 0x140ef13b9: imul rcx, r15
    rcx = t1;

    // 0x140ef13bd: mov r9, rcx
    r9 = v3471;

    // 0x140ef13e4: mov rdi, rsi
    rdi = v3514;

    // 0x140ef13f5: imul rdx, r15
    rdx = t2;

    // 0x140ef13f9: add rdx, rax
    rdx = t3;

    // 0x140ef13fc: mov rax, rdx
    rax = v3535;

    // 0x140ef13ff: sub rax, rcx
    rax = t4;

    // 0x140ef140c: add rsi, rax
    rsi = t5;

    // 0x140ef140f: or r14, rdi
    r14 = v2863;

    // 0x140ef1412: imul rsi, r14
    rsi = v3555;

    // 0x140ef141a: lea rax, [rbx + r9]
    rax = t6;

    // 0x140ef141e: add rcx, rax
    rcx = t7;

    // 0x140ef1421: add rcx, rsi
    rcx = t8;

    // 0x140ef144a: sub rdx, r10
    rdx = t9;

    // 0x140ef1457: add rcx, rdx
    rcx = t10;

    // 0x140ef145a: add r10, rax
    r10 = t11;

    // 0x140ef145d: imul rcx, r14
    rcx = v3648;

    // 0x140ef1461: add r10, rcx
    r10 = t12;

    // 0x140ef1475: imul rax, qword ptr [rbp - 0x148]
    rax = t13;

    // 0x140ef148d: and dl, al
    rdx = t14;

    // 0x140ef14ac: mov r9, rax
    r9 = v3735;

    // 0x140ef14bb: setne cl
    rcx = t15;

    // 0x140ef14c4: sbb cl, 0
    rcx = t16;

    // 0x140ef14c7: shl cl, 5
    rcx = t16;

    // 0x140ef14ca: or cl, dil
    rcx = t17;

    // 0x140ef14d6: mov rcx, r9
    rcx = v3752;

    // 0x140ef14eb: mov r11, rcx
    r11 = v3833;

    // 0x140ef1547: add r15, rax
    r15 = v4005;

    // 0x140ef1565: mov r9, r15
    r9 = v4022;

    // 0x140ef15d8: mov r14, qword ptr [rbp - 0x50]
    r14 = v2833;

    // 0x140ef16c2: mov ecx, edx
    rcx = t18;

    // 0x140ef16c4: shr esi, cl
    rsi = t19;

    // 0x140ef16c6: mov eax, esi
    rax = t19;

    // 0x140ef16c8: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3605;

    // 0x140ef16cf: and al, dl
    rax = t20;

    // 0x140ef16d1: lea ecx, [rsi + rdx]
    rcx = t19;

    // 0x140ef16d4: mov r11, rdx
    r11 = v4666;

    // 0x140ef16d7: mov edx, ecx
    rdx = t19;

    // 0x140ef16d9: lea edi, [rax + rax]
    rdi = t21;

    // 0x140ef16dc: sub cl, dil
    rcx = t22;

    // 0x140ef16df: and dl, 0x1f
    rdx = t23;

    // 0x140ef16e9: shr sil, 5
    rsi = t24;

    // 0x140ef16ed: shr al, 4
    rax = t20;

    // 0x140ef16f3: adc sil, dil
    rsi = t25;

    // 0x140ef16f6: and cl, 0x1f
    rcx = t26;

    // 0x140ef16fb: sbb sil, al
    rsi = t27;

    // 0x140ef16fe: shl sil, 5
    rsi = t28;

    // 0x140ef1702: or sil, cl
    rsi = t29;

    // 0x140ef1720: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2831;

    // 0x140ef174f: mov r9, qword ptr [rbp - 0x38]
    r9 = v3471;

    // 0x140ef1753: mov rsi, r9
    rsi = v4833;

    // 0x140ef1756: xor rsi, rdx
    rsi = t30;

    // 0x140ef1759: imul rsi, rdx
    rsi = t31;

    // 0x140ef175d: mov rcx, rsi
    rcx = v4844;

    // 0x140ef1760: shr rcx, 0x3c
    rcx = t32;

    // 0x140ef1764: mov rax, rsi
    rax = v4844;

    // 0x140ef1767: shr rax, 0x20
    rax = t33;

    // 0x140ef176b: shr rax, cl
    rax = t34;

    // 0x140ef1778: mov r8, r9
    r8 = v4833;

    // 0x140ef177b: xor r8, rdi
    r8 = t35;

    // 0x140ef177e: imul r8, rdi
    r8 = t36;

    // 0x140ef1782: mov rcx, r8
    rcx = v4884;

    // 0x140ef1785: shr rcx, 0x3c
    rcx = t37;

    // 0x140ef1789: mov r10, r8
    r10 = v4884;

    // 0x140ef178c: shr r10, 0x20
    r10 = t38;

    // 0x140ef1790: shr r10, cl
    r10 = t39;

    // 0x140ef1793: xor rax, rsi
    rax = t40;

    // 0x140ef1796: imul rax, rdx
    rax = t41;

    // 0x140ef179a: xor r10, r8
    r10 = t42;

    // 0x140ef179d: imul r10, rdi
    r10 = t43;

    // 0x140ef17a1: xor rax, r10
    rax = t44;

    // 0x140ef17ae: xor rdx, rax
    rdx = t45;

    // 0x140ef17bb: mov rsi, r9
    rsi = v4833;

    // 0x140ef17be: xor rsi, rax
    rsi = t46;

    // 0x140ef17c1: imul rsi, rax
    rsi = t47;

    // 0x140ef17c5: mov rcx, rsi
    rcx = v4962;

    // 0x140ef17c8: shr rcx, 0x3c
    rcx = t48;

    // 0x140ef17cc: mov rdi, rsi
    rdi = v4962;

    // 0x140ef17cf: shr rdi, 0x20
    rdi = t49;

    // 0x140ef17d3: shr rdi, cl
    rdi = t50;

    // 0x140ef17d6: xor rdi, rsi
    rdi = t51;

    // 0x140ef17d9: imul rdi, rax
    rdi = t52;

    // 0x140ef17dd: xor rdi, r10
    rdi = t53;

    // 0x140ef17ee: xor rcx, rdi
    rcx = t54;

    // 0x140ef17f3: or rcx, rdx
    rcx = t55;

    // 0x140ef17fd: sete al
    rax = t56;

    // 0x140ef180a: mov rsi, r9
    rsi = v4833;

    // 0x140ef180d: xor rsi, rdx
    rsi = t57;

    // 0x140ef1810: imul rsi, rdx
    rsi = t58;

    // 0x140ef1814: mov rcx, rsi
    rcx = v5067;

    // 0x140ef1817: shr rcx, 0x3c
    rcx = t59;

    // 0x140ef181b: mov rdi, rsi
    rdi = v5067;

    // 0x140ef181e: shr rdi, 0x20
    rdi = t60;

    // 0x140ef1822: shr rdi, cl
    rdi = t61;

    // 0x140ef1825: xor rdi, rsi
    rdi = t62;

    // 0x140ef1828: imul rdi, rdx
    rdi = t63;

    // 0x140ef182c: xor rdi, r10
    rdi = t64;

    // 0x140ef1839: xor rcx, rdi
    rcx = t65;

    // 0x140ef1848: sete cl
    rcx = t66;

    // 0x140ef184b: and ecx, eax
    rcx = t67;

    // 0x140ef1851: imul rbx, rcx
    rbx = t68;

    // 0x140ef1866: sub rcx, rbx
    rcx = t69;

    // 0x140ef1869: add rbx, r14
    rbx = t70;

    // 0x140ef1873: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5182;

    // 0x140ef187f: mov ecx, dword ptr [rcx + rbx]
    rcx = t71;

    // 0x140ef1882: mov eax, ecx
    rax = t71;

    // 0x140ef1889: lea edx, [rcx + r11]
    rdx = t71;

    // 0x140ef188d: mov r10, rcx
    r10 = v5225;

    // 0x140ef1897: mov ebx, edx
    rbx = t71;

    // 0x140ef1899: sub edx, eax
    rdx = t71;

    // 0x140ef18a9: mov r8, r9
    r8 = v4833;

    // 0x140ef18ac: mov rsi, r9
    rsi = v4833;

    // 0x140ef18af: xor rsi, rdx
    rsi = t72;

    // 0x140ef18b2: imul rsi, rdx
    rsi = t73;

    // 0x140ef18b6: mov rcx, rsi
    rcx = v5293;

    // 0x140ef18b9: shr rcx, 0x3c
    rcx = t74;

    // 0x140ef18bd: mov rax, rsi
    rax = v5293;

    // 0x140ef18c0: shr rax, 0x20
    rax = t75;

    // 0x140ef18c4: shr rax, cl
    rax = t76;

    // 0x140ef18d1: xor r8, rdi
    r8 = t77;

    // 0x140ef18d4: imul r8, rdi
    r8 = t78;

    // 0x140ef18d8: mov rcx, r8
    rcx = v5331;

    // 0x140ef18db: shr rcx, 0x3c
    rcx = t79;

    // 0x140ef18df: mov r9, r8
    r9 = v5331;

    // 0x140ef18e2: shr r9, 0x20
    r9 = t80;

    // 0x140ef18e6: shr r9, cl
    r9 = t81;

    // 0x140ef18e9: xor rax, rsi
    rax = t82;

    // 0x140ef18ec: imul rax, rdx
    rax = t83;

    // 0x140ef18f0: xor r9, r8
    r9 = t84;

    // 0x140ef18f3: imul r9, rdi
    r9 = t85;

    // 0x140ef18f7: mov rcx, r9
    rcx = v5378;

    // 0x140ef18fa: xor rcx, rax
    rcx = t86;

    // 0x140ef18fd: mov rdx, rcx
    rdx = v5384;

    // 0x140ef1900: xor eax, r9d
    rax = t87;

    // 0x140ef190d: mov rsi, rdx
    rsi = v5391;

    // 0x140ef1910: xor rcx, rdx
    rcx = t88;

    // 0x140ef191d: add rdx, rcx
    rdx = t89;

    // 0x140ef1920: mov r12, rdx
    r12 = v5414;

    // 0x140ef1934: xor rcx, rsi
    rcx = t90;

    // 0x140ef1941: add r15, rcx
    r15 = t91;

    // 0x140ef1944: mov r8d, esi
    r8 = t92;

    // 0x140ef1947: xor r8b, 0x44
    r8 = t93;

    // 0x140ef194b: add r8b, 0x6e
    r8 = t94;

    // 0x140ef194f: mov ecx, esi
    rcx = t95;

    // 0x140ef1951: mov rdx, rsi
    rdx = v5403;

    // 0x140ef1958: xor cl, 0x32
    rcx = t96;

    // 0x140ef195b: add cl, 0x40
    rcx = t97;

    // 0x140ef195e: mov r13, qword ptr [rbp - 0x58]
    r13 = v3754;

    // 0x140ef1962: lea esi, [rcx + r13]
    rsi = t98;

    // 0x140ef1966: mov r11d, esi
    r11 = t98;

    // 0x140ef1969: lea r9d, [rsi + r8]
    r9 = t99;

    // 0x140ef196d: or sil, r8b
    rsi = t100;

    // 0x140ef1970: mov r14d, r9d
    r14 = t99;

    // 0x140ef1973: sub r9b, sil
    r9 = t101;

    // 0x140ef1976: mov edi, r10d
    rdi = t71;

    // 0x140ef197e: and edi, esi
    rdi = t102;

    // 0x140ef1986: and ebx, esi
    rbx = t103;

    // 0x140ef198e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5261;

    // 0x140ef1992: and edi, esi
    rdi = t104;

    // 0x140ef199f: mov ebx, edx
    rbx = t105;

    // 0x140ef19a1: xor bl, 8
    rbx = t106;

    // 0x140ef19a4: add bl, 0xdd
    rbx = t107;

    // 0x140ef19ad: mov esi, eax
    rsi = t87;

    // 0x140ef19af: xor esi, 0x81600993
    rsi = t108;

    // 0x140ef19c2: mov rsi, r12
    rsi = v5422;

    // 0x140ef19c5: and rsi, r10
    rsi = t109;

    // 0x140ef19cf: xor eax, 0x5af0d2a7
    rax = t110;

    // 0x140ef19d4: lea esi, [rax - 0x40f358b]
    rsi = t111;

    // 0x140ef19da: mov ebx, esi
    rbx = t111;

    // 0x140ef19dc: and ebx, edi
    rbx = t112;

    // 0x140ef19de: mov rdi, r15
    rdi = v5446;

    // 0x140ef19e1: and rdi, r10
    rdi = t113;

    // 0x140ef19e4: mov r10d, r8d
    r10 = t114;

    // 0x140ef19e7: and r10b, 0x1f
    r10 = t115;

    // 0x140ef19eb: and r11b, 0x1f
    r11 = t116;

    // 0x140ef19ef: and r14b, 0x1f
    r14 = t117;

    // 0x140ef19f3: shr cl, 5
    rcx = t118;

    // 0x140ef19f6: shr r8b, 5
    r8 = t119;

    // 0x140ef19fd: adc cl, 0
    rcx = t120;

    // 0x140ef1a00: mov r11d, ecx
    r11 = t121;

    // 0x140ef1a03: or r11b, r8b
    r11 = t122;

    // 0x140ef1a09: adc cl, r8b
    rcx = t123;

    // 0x140ef1a0c: and r9b, 0x1f
    r9 = t124;

    // 0x140ef1a13: sbb cl, r11b
    rcx = t125;

    // 0x140ef1a16: shl cl, 5
    rcx = t126;

    // 0x140ef1a19: or cl, r9b
    rcx = t127;

    // 0x140ef1a1c: mov r10, qword ptr [rbp - 0x118]
    r10 = v3833;

    // 0x140ef1a7f: shr r15, 0x12
    r15 = t128;

    // 0x140ef1a89: and r15, r8
    r15 = t129;

    // 0x140ef1a97: add r13, r15
    r13 = v5964;

    // 0x140ef1a9e: add r13, rcx
    r13 = v5975;

    // 0x140ef1aa1: add eax, r13d
    rax = t110;

    // 0x140ef1aa4: add eax, 0xfbf0ca75
    rax = t130;

    // 0x140ef1aa9: mov r8d, eax
    r8 = t130;

    // 0x140ef1aac: and r8d, r11d
    r8 = t131;

    // 0x140ef1ab6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5403;

    // 0x140ef1aba: mov ecx, edi
    rcx = t132;

    // 0x140ef1abc: xor cl, 0xf8
    rcx = t133;

    // 0x140ef1abf: dec cl
    rcx = t134;

    // 0x140ef1ac1: shr esi, 0x11
    rsi = t135;

    // 0x140ef1acb: adc r13w, si
    r13 = t136;

    // 0x140ef1acf: mov r11d, r13d
    r11 = t137;

    // 0x140ef1ad2: shl r11d, 0x11
    r11 = t138;

    // 0x140ef1ad6: or r11d, r8d
    r11 = t139;

    // 0x140ef1ad9: shr r11d, cl
    r11 = t140;

    // 0x140ef1adc: mov ecx, edi
    rcx = t141;

    // 0x140ef1ade: xor cl, 0x37
    rcx = t142;

    // 0x140ef1ae1: add cl, 0x57
    rcx = t143;

    // 0x140ef1ae4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2833;

    // 0x140ef1af7: shl esi, cl
    rsi = t144;

    // 0x140ef1af9: lea ecx, [r11 + rax]
    rcx = t145;

    // 0x140ef1afd: and eax, r11d
    rax = t146;

    // 0x140ef1b00: add eax, eax
    rax = t147;

    // 0x140ef1b02: mov r9d, ecx
    r9 = t145;

    // 0x140ef1b05: sub ecx, eax
    rcx = t148;

    // 0x140ef1b0f: mov eax, ecx
    rax = t148;

    // 0x140ef1b11: and eax, edi
    rax = t149;

    // 0x140ef1b19: mov ecx, esi
    rcx = t144;

    // 0x140ef1b1b: mov r12d, esi
    r12 = t144;

    // 0x140ef1b1e: shr r12d, 0x10
    r12 = t150;

    // 0x140ef1b22: mov ebx, r12d
    rbx = t150;

    // 0x140ef1b25: and ebx, r14d
    rbx = t151;

    // 0x140ef1b28: imul ebx, eax
    rbx = t152;

    // 0x140ef1b2b: mov r8d, eax
    r8 = t149;

    // 0x140ef1b2e: movzx esi, ch
    rsi = t153;

    // 0x140ef1b37: imul eax, esi
    rax = t154;

    // 0x140ef1b3a: mov r15d, esi
    r15 = t153;

    // 0x140ef1b43: movzx edx, ah
    rdx = t155;

    // 0x140ef1b46: mov esi, eax
    rsi = t154;

    // 0x140ef1b48: mov eax, ecx
    rax = t144;

    // 0x140ef1b4a: and eax, r14d
    rax = t156;

    // 0x140ef1b4d: mov r10d, eax
    r10 = t156;

    // 0x140ef1b50: mov eax, dword ptr [rbp - 8]
    rax = t148;

    // 0x140ef1b53: movzx ecx, ah
    rcx = t157;

    // 0x140ef1b56: mov eax, ecx
    rax = t157;

    // 0x140ef1b58: imul eax, r10d
    rax = t158;

    // 0x140ef1b5c: mov r14d, r10d
    r14 = t156;

    // 0x140ef1b66: movzx edi, ah
    rdi = t159;

    // 0x140ef1b69: mov r10d, eax
    r10 = t158;

    // 0x140ef1b6c: mov eax, ecx
    rax = t157;

    // 0x140ef1b6e: imul eax, r15d
    rax = t160;

    // 0x140ef1b72: add ebx, eax
    rbx = t161;

    // 0x140ef1b74: add edx, ebx
    rdx = t162;

    // 0x140ef1b7b: and r9d, eax
    r9 = t163;

    // 0x140ef1b85: mov ebx, dword ptr [rbp - 8]
    rbx = t148;

    // 0x140ef1b88: mov r15d, ebx
    r15 = t148;

    // 0x140ef1b8b: and r15d, eax
    r15 = t164;

    // 0x140ef1b8e: imul r8d, r14d
    r8 = t165;

    // 0x140ef1b92: shl esi, 8
    rsi = t166;

    // 0x140ef1b95: shl r10d, 8
    r10 = t167;

    // 0x140ef1b99: add r10w, r8w
    r10 = t168;

    // 0x140ef1b9d: adc dx, di
    rdx = t169;

    // 0x140ef1ba3: imul r12d, ecx
    r12 = t170;

    // 0x140ef1ba7: add esi, r10d
    rsi = t171;

    // 0x140ef1baa: mov eax, esi
    rax = t171;

    // 0x140ef1bac: mov edi, ebx
    rdi = t148;

    // 0x140ef1bae: and eax, ebx
    rax = t172;

    // 0x140ef1bb0: add eax, eax
    rax = t173;

    // 0x140ef1bb2: mov r9d, ebx
    r9 = t148;

    // 0x140ef1bb5: sub r9d, eax
    r9 = t174;

    // 0x140ef1bb8: mov ebx, dword ptr [rbp - 0xfc]
    rbx = t131;

    // 0x140ef1bbe: mov eax, ebx
    rax = t131;

    // 0x140ef1bc0: shr eax, 0x10
    rax = t175;

    // 0x140ef1bc3: lea eax, [rax + r13*2]
    rax = t176;

    // 0x140ef1bc7: mov r8d, r11d
    r8 = t140;

    // 0x140ef1bca: shr r11d, 0x10
    r11 = t177;

    // 0x140ef1bce: and r11d, eax
    r11 = t178;

    // 0x140ef1bd1: mov r14d, dword ptr [rbp - 0x108]
    r14 = t144;

    // 0x140ef1bd8: mov eax, r14d
    rax = t144;

    // 0x140ef1bdb: shr eax, 0x18
    rax = t179;

    // 0x140ef1bde: imul eax, edi
    rax = t180;

    // 0x140ef1be1: mov edi, r15d
    rdi = t164;

    // 0x140ef1be4: shr edi, 0x10
    rdi = t181;

    // 0x140ef1be7: shr r8d, 0x11
    r8 = t182;

    // 0x140ef1beb: mov ecx, dword ptr [rbp - 0x100]
    rcx = t163;

    // 0x140ef1bf4: adc r11w, 0
    r11 = t183;

    // 0x140ef1bfb: adc r8w, r13w
    r8 = t184;

    // 0x140ef1bff: sub r8d, r11d
    r8 = t185;

    // 0x140ef1c02: lea ebx, [rdi + r8*2]
    rbx = t186;

    // 0x140ef1c06: mov edx, ebx
    rdx = t186;

    // 0x140ef1c0d: and edx, ecx
    rdx = t187;

    // 0x140ef1c0f: imul edx, dword ptr [rbp - 0x10c]
    rdx = t188;

    // 0x140ef1c1b: mov edi, r8d
    rdi = t185;

    // 0x140ef1c1e: and edi, ecx
    rdi = t189;

    // 0x140ef1c20: shr edi, 7
    rdi = t190;

    // 0x140ef1c23: imul edi, r14d
    rdi = t191;

    // 0x140ef1c27: add eax, r12d
    rax = t192;

    // 0x140ef1c2a: mov ecx, dword ptr [rbp - 0x104]
    rcx = t153;

    // 0x140ef1c30: imul ecx, ebx
    rcx = t193;

    // 0x140ef1c33: add eax, ecx
    rax = t194;

    // 0x140ef1c35: add eax, edi
    rax = t195;

    // 0x140ef1c37: shl eax, 8
    rax = t196;

    // 0x140ef1c3e: mov ecx, dword ptr [rbp - 0x58]
    rcx = t197;

    // 0x140ef1c41: adc cx, 0
    rcx = t198;

    // 0x140ef1c45: add ecx, edx
    rcx = t199;

    // 0x140ef1c47: add ecx, eax
    rcx = t200;

    // 0x140ef1c49: mov eax, ecx
    rax = t200;

    // 0x140ef1c4b: shl eax, 0x10
    rax = t201;

    // 0x140ef1c53: and esi, edi
    rsi = t202;

    // 0x140ef1c55: or esi, eax
    rsi = t203;

    // 0x140ef1c57: mov edx, ecx
    rdx = t200;

    // 0x140ef1c59: and ecx, ebx
    rcx = t204;

    // 0x140ef1c5b: add r9d, esi
    r9 = t205;

    // 0x140ef1c5e: mov eax, esi
    rax = t203;

    // 0x140ef1c60: add esi, dword ptr [rbp - 8]
    rsi = t206;

    // 0x140ef1c63: and edx, edi
    rdx = t207;

    // 0x140ef1c6b: and eax, r10d
    rax = t208;

    // 0x140ef1c6e: mov ebx, r9d
    rbx = t205;

    // 0x140ef1c71: and ebx, r10d
    rbx = t209;

    // 0x140ef1c74: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5403;

    // 0x140ef1c78: xor dil, 0x4d
    rdi = t210;

    // 0x140ef1c7c: add dil, 0x63
    rdi = t211;

    // 0x140ef1c80: shr edx, 1
    rdx = t212;

    // 0x140ef1c82: and esi, r10d
    rsi = t213;

    // 0x140ef1c87: adc cx, 0
    rcx = t214;

    // 0x140ef1c8d: adc dx, r8w
    rdx = t215;

    // 0x140ef1c91: sub edx, ecx
    rdx = t216;

    // 0x140ef1c93: mov esi, edx
    rsi = t216;

    // 0x140ef1c95: shl esi, 0x11
    rsi = t217;

    // 0x140ef1c98: or esi, ebx
    rsi = t218;

    // 0x140ef1c9a: mov ecx, edi
    rcx = t219;

    // 0x140ef1c9c: shr esi, cl
    rsi = t220;

    // 0x140ef1c9e: lea eax, [rsi + r9]
    rax = t221;

    // 0x140ef1ca2: and r9d, esi
    r9 = t222;

    // 0x140ef1ca5: add r9d, r9d
    r9 = t223;

    // 0x140ef1ca8: mov edi, eax
    rdi = t221;

    // 0x140ef1caa: sub eax, r9d
    rax = t224;

    // 0x140ef1cad: mov ecx, ebx
    rcx = t209;

    // 0x140ef1caf: shr ecx, 0x10
    rcx = t225;

    // 0x140ef1cb2: lea r8d, [rcx + rdx*2]
    r8 = t226;

    // 0x140ef1cb6: mov ecx, esi
    rcx = t220;

    // 0x140ef1cb8: shr esi, 0x10
    rsi = t227;

    // 0x140ef1cbb: and esi, r8d
    rsi = t228;

    // 0x140ef1cbe: and edi, r10d
    rdi = t229;

    // 0x140ef1cc1: shr ecx, 0x11
    rcx = t230;

    // 0x140ef1cc4: and eax, r10d
    rax = t231;

    // 0x140ef1cc9: adc si, 0
    rsi = t232;

    // 0x140ef1ccf: adc cx, dx
    rcx = t233;

    // 0x140ef1cd2: sub ecx, esi
    rcx = t234;

    // 0x140ef1cd4: shl ecx, 0x11
    rcx = t235;

    // 0x140ef1cd7: or eax, ecx
    rax = t236;

    // 0x140ef1cd9: shr ecx, 0x12
    rcx = t237;

    // 0x140ef1cdc: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5414;

    // 0x140ef1ce3: imul rcx, rsi
    rcx = t238;

    // 0x140ef1ce7: shr rsi, 0x12
    rsi = t239;

    // 0x140ef1cf0: and rsi, rdx
    rsi = t240;

    // 0x140ef1cf3: imul rsi, rax
    rsi = t241;

    // 0x140ef1cf7: and rax, rdx
    rax = t242;

    // 0x140ef1cfa: imul rax, qword ptr [rbp - 0x170]
    rax = t243;

    // 0x140ef1d02: add rsi, rcx
    rsi = t244;

    // 0x140ef1d05: shl rsi, 0x12
    rsi = t245;

    // 0x140ef1d09: add rsi, rax
    rsi = t246;

    // 0x140ef1d0c: mov eax, esi
    rax = t247;

    // 0x140ef1d0e: and eax, r10d
    rax = t248;

    // 0x140ef1d11: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5608;

    // 0x140ef1d18: lea ecx, [rdx - 0x15f9029f]
    rcx = t249;

    // 0x140ef1d1e: add edx, esi
    rdx = t250;

    // 0x140ef1d20: add edx, 0xea06fd61
    rdx = t251;

    // 0x140ef1d26: mov r9d, edx
    r9 = t251;

    // 0x140ef1d29: and r9d, r10d
    r9 = t252;

    // 0x140ef1d2c: shr ecx, 0x11
    rcx = t253;

    // 0x140ef1d2f: shr rsi, 0x11
    rsi = t254;

    // 0x140ef1d36: adc si, cx
    rsi = t255;

    // 0x140ef1d39: movzx r15d, si
    r15 = t256;

    // 0x140ef1d3d: mov r10d, r15d
    r10 = t256;

    // 0x140ef1d40: shl r10d, 0x11
    r10 = t257;

    // 0x140ef1d44: or r10d, r9d
    r10 = t258;

    // 0x140ef1d47: mov al, byte ptr [rbp - 0x98]
    rax = t259;

    // 0x140ef1d4d: mov ecx, eax
    rcx = t260;

    // 0x140ef1d4f: and cl, 0x1f
    rcx = t261;

    // 0x140ef1d52: neg cl
    rcx = t262;

    // 0x140ef1d54: shr r10d, cl
    r10 = t263;

    // 0x140ef1d57: mov ecx, eax
    rcx = t264;

    // 0x140ef1d5c: shl eax, cl
    rax = t265;

    // 0x140ef1d5e: mov ebx, eax
    rbx = t265;

    // 0x140ef1d60: mov edi, eax
    rdi = t265;

    // 0x140ef1d67: and ebx, esi
    rbx = t266;

    // 0x140ef1d69: movzx eax, dh
    rax = t267;

    // 0x140ef1d6f: mov ecx, eax
    rcx = t267;

    // 0x140ef1d71: mov r13d, eax
    r13 = t267;

    // 0x140ef1d74: imul ecx, ebx
    rcx = t268;

    // 0x140ef1d77: movzx eax, ch
    rax = t269;

    // 0x140ef1d7d: mov eax, edx
    rax = t251;

    // 0x140ef1d7f: and eax, esi
    rax = t270;

    // 0x140ef1d81: mov edx, edi
    rdx = t265;

    // 0x140ef1d83: mov r8d, edi
    r8 = t265;

    // 0x140ef1d86: shr r8d, 0x10
    r8 = t271;

    // 0x140ef1d8a: mov r12d, r8d
    r12 = t271;

    // 0x140ef1d8d: and r12d, esi
    r12 = t272;

    // 0x140ef1d90: imul r12d, eax
    r12 = t273;

    // 0x140ef1d94: mov r14d, eax
    r14 = t270;

    // 0x140ef1d97: movzx edi, dh
    rdi = t274;

    // 0x140ef1d9a: imul eax, edi
    rax = t275;

    // 0x140ef1d9d: movzx esi, ah
    rsi = t276;

    // 0x140ef1da0: mov r11d, eax
    r11 = t275;

    // 0x140ef1da3: mov eax, r13d
    rax = t267;

    // 0x140ef1da6: imul eax, edi
    rax = t277;

    // 0x140ef1da9: add eax, r12d
    rax = t278;

    // 0x140ef1dac: add esi, eax
    rsi = t279;

    // 0x140ef1dae: imul r14d, ebx
    r14 = t280;

    // 0x140ef1db2: shl ecx, 8
    rcx = t281;

    // 0x140ef1db5: shl r11d, 8
    r11 = t282;

    // 0x140ef1db9: add r11w, r14w
    r11 = t283;

    // 0x140ef1dbd: adc si, word ptr [rbp - 0x18]
    rsi = t284;

    // 0x140ef1dc1: shr r9d, 0x10
    r9 = t285;

    // 0x140ef1dc5: lea eax, [r9 + r15*2]
    rax = t286;

    // 0x140ef1dc9: shr r15d, 7
    r15 = t287;

    // 0x140ef1dcd: imul r15d, edx
    r15 = t288;

    // 0x140ef1dd1: shr edx, 0x18
    rdx = t289;

    // 0x140ef1dd4: imul edx, dword ptr [rbp - 8]
    rdx = t290;

    // 0x140ef1dd8: imul r8d, r13d
    r8 = t291;

    // 0x140ef1ddc: add r8d, edx
    r8 = t292;

    // 0x140ef1de4: and edx, eax
    rdx = t293;

    // 0x140ef1de6: imul edx, ebx
    rdx = t294;

    // 0x140ef1de9: imul eax, edi
    rax = t295;

    // 0x140ef1dec: add eax, r8d
    rax = t296;

    // 0x140ef1def: add r15d, eax
    r15 = t297;

    // 0x140ef1df2: add ecx, r11d
    rcx = t298;

    // 0x140ef1df5: shl r15d, 8
    r15 = t299;

    // 0x140ef1dfd: adc dx, si
    rdx = t300;

    // 0x140ef1e00: add edx, r15d
    rdx = t301;

    // 0x140ef1e03: mov eax, edx
    rax = t301;

    // 0x140ef1e05: shl edx, 0x10
    rdx = t302;

    // 0x140ef1e0e: and ecx, r8d
    rcx = t303;

    // 0x140ef1e11: or ecx, edx
    rcx = t304;

    // 0x140ef1e13: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5261;

    // 0x140ef1e17: lea esi, [r10 + rdi]
    rsi = t305;

    // 0x140ef1e1b: add esi, ecx
    rsi = t306;

    // 0x140ef1e1d: mov edx, ecx
    rdx = t304;

    // 0x140ef1e1f: and edx, r10d
    rdx = t307;

    // 0x140ef1e22: sub esi, edx
    rsi = t308;

    // 0x140ef1e27: add ecx, r10d
    rcx = t309;

    // 0x140ef1e2a: mov ebx, ecx
    rbx = t309;

    // 0x140ef1e2c: sub ecx, edx
    rcx = t310;

    // 0x140ef1e2e: and eax, r8d
    rax = t311;

    // 0x140ef1e31: mov r8d, ecx
    r8 = t310;

    // 0x140ef1e34: and ecx, edi
    rcx = t312;

    // 0x140ef1e36: add ecx, ecx
    rcx = t313;

    // 0x140ef1e38: mov edi, esi
    rdi = t308;

    // 0x140ef1e3a: sub esi, ecx
    rsi = t314;

    // 0x140ef1e44: and edi, ecx
    rdi = t315;

    // 0x140ef1e46: and ebx, ecx
    rbx = t316;

    // 0x140ef1e48: and r8d, ecx
    r8 = t317;

    // 0x140ef1e51: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5225;

    // 0x140ef1e58: shr r14d, 0x11
    r14 = t318;

    // 0x140ef1e5c: mov ecx, dword ptr [rbp - 0xa0]
    rcx = t103;

    // 0x140ef1e68: adc r14w, 0
    r14 = t319;

    // 0x140ef1e6d: mov r9d, dword ptr [rbp - 0xb0]
    r9 = t104;

    // 0x140ef1e77: sbb r14w, 0
    r14 = t319;

    // 0x140ef1e7c: shr r10d, 0x11
    r10 = t320;

    // 0x140ef1e80: shr eax, 1
    rax = t321;

    // 0x140ef1e82: mov edx, eax
    rdx = t321;

    // 0x140ef1e84: and edx, r10d
    rdx = t322;

    // 0x140ef1e8c: seta cl
    rcx = t323;

    // 0x140ef1e8f: add eax, r10d
    rax = t324;

    // 0x140ef1e92: sub eax, edx
    rax = t325;

    // 0x140ef1e94: mov edx, r9d
    rdx = t104;

    // 0x140ef1e97: mov r10d, r9d
    r10 = t104;

    // 0x140ef1e9a: shr edx, 0x10
    rdx = t326;

    // 0x140ef1e9d: shr r8d, 0x10
    r8 = t327;

    // 0x140ef1ea4: adc ax, 0
    rax = t328;

    // 0x140ef1ea8: mov r9d, eax
    r9 = t329;

    // 0x140ef1eab: sub r9d, ecx
    r9 = t330;

    // 0x140ef1eae: lea ebx, [r8 + r9*2]
    rbx = t331;

    // 0x140ef1eb2: lea edx, [rdx + r14*2]
    rdx = t332;

    // 0x140ef1eb6: and ebx, edx
    rbx = t333;

    // 0x140ef1eb8: and esi, r11d
    rsi = t334;

    // 0x140ef1ebd: adc bx, 0
    rbx = t335;

    // 0x140ef1ec4: adc ax, r14w
    rax = t336;

    // 0x140ef1ec8: sub eax, ecx
    rax = t337;

    // 0x140ef1eca: sub eax, ebx
    rax = t338;

    // 0x140ef1ecc: shl eax, 0x11
    rax = t339;

    // 0x140ef1ecf: or eax, esi
    rax = t340;

    // 0x140ef1ed1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5209;

    // 0x140ef1ed8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5190;

    // 0x140ef1eec: mov r8, qword ptr [rbp - 0x50]
    r8 = v2833;

    // 0x140ef1ef3: mov r10, qword ptr [rbp - 0x70]
    r10 = v4794;

    // 0x140ef1f07: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5139;

    // 0x140ef1f0b: imul rcx, rdi
    rcx = t341;

    // 0x140ef1f16: add rax, rcx
    rax = t342;

    // 0x140ef1f20: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5163;

    // 0x140ef1f27: sub rdx, rcx
    rdx = t343;

    // 0x140ef1f2a: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8004;

    // 0x140ef1f36: movzx eax, byte ptr [rdx + rax]
    rax = t344;

    // 0x140ef1f3a: mov ecx, eax
    rcx = t344;

    // 0x140ef1f3c: and cl, 0xc
    rcx = t345;

    // 0x140ef1f3f: add cl, cl
    rcx = t346;

    // 0x140ef1f41: lea edx, [rax + 0x1c]
    rdx = t347;

    // 0x140ef1f44: mov ebx, edx
    rbx = t347;

    // 0x140ef1f46: sub dl, cl
    rdx = t348;

    // 0x140ef1f48: and bl, 0x1f
    rbx = t349;

    // 0x140ef1f4b: mov esi, eax
    rsi = t344;

    // 0x140ef1f4d: shr sil, 5
    rsi = t350;

    // 0x140ef1f51: and dl, 0x1f
    rdx = t351;

    // 0x140ef1f56: seta cl
    rcx = t352;

    // 0x140ef1f5c: adc sil, 0
    rsi = t353;

    // 0x140ef1f64: sbb sil, cl
    rsi = t354;

    // 0x140ef1f67: shl sil, 5
    rsi = t355;

    // 0x140ef1f6b: or sil, dl
    rsi = t356;

    // 0x140ef1f82: mov rax, qword ptr [rbp - 0x80]
    rax = v3131;

    // 0x140ef1fb3: imul rax, rdi
    rax = t357;

    // 0x140ef1fb7: add rax, rcx
    rax = t358;

    // 0x140ef1fbf: sub rax, rcx
    rax = v8197;

    // 0x140ef1fc2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2946;

    // 0x140ef1fda: sub rdx, rcx
    rdx = v8232;

    // 0x140ef1fdd: sub rdx, rax
    rdx = v8240;

    // 0x140ef1ff4: add r9, rcx
    r9 = v8266;

    // 0x140ef1ff7: add r9, rax
    r9 = v8274;

    // 0x140ef1fff: add r9, rsi
    r9 = v8282;

    // 0x140ef2033: mov rdx, rcx
    rdx = v8341;

    // 0x140ef203b: mov r15, qword ptr [rbp - 0x40]
    r15 = v3016;

    // 0x140ef203f: mov r14, r15
    r14 = v8353;

    // 0x140ef2053: mov rax, r8
    rax = v8378;

    // 0x140ef2061: mov rsi, r11
    rsi = v8391;

    // 0x140ef2073: add rsi, rcx
    rsi = v8404;

    // 0x140ef2076: mov r9, rsi
    r9 = v8419;

    // 0x140ef2079: add rsi, rax
    rsi = v8384;

    // 0x140ef20c3: mov rdx, rcx
    rdx = v8472;

    // 0x140ef213d: mov r14, qword ptr [rbp - 0x40]
    r14 = v3016;

    // 0x140ef2141: mov rax, r14
    rax = v8742;

    // 0x140ef2154: mov r8, rcx
    r8 = v8472;

    // 0x140ef215e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8454;

    // 0x140ef21d6: add r10, qword ptr [rbp - 8]
    r10 = v8989;

    // 0x140ef21fc: add rax, rcx
    rax = v9025;

    // 0x140ef2210: mov rsi, r14
    rsi = v8742;

    // 0x140ef2213: xor rsi, rdx
    rsi = v9056;

    // 0x140ef221a: mov rcx, rsi
    rcx = v9067;

    // 0x140ef2221: mov rax, rsi
    rax = v9067;

    // 0x140ef2238: mov rdi, r14
    rdi = v8742;

    // 0x140ef223b: xor rdi, rsi
    rdi = v9103;

    // 0x140ef2242: mov rcx, rdi
    rcx = v9114;

    // 0x140ef2249: mov r8, rdi
    r8 = v9114;

    // 0x140ef2250: shr r8, cl
    r8 = v9129;

    // 0x140ef225e: mov r9, r8
    r9 = v9154;

    // 0x140ef226b: mov rsi, r14
    rsi = v8742;

    // 0x140ef226e: xor rsi, rdx
    rsi = v9160;

    // 0x140ef2275: mov rcx, rsi
    rcx = v9171;

    // 0x140ef227c: mov rdi, rsi
    rdi = v9171;

    // 0x140ef22a7: mov rdi, r14
    rdi = v8742;

    // 0x140ef22aa: xor rdi, rdx
    rdi = v9227;

    // 0x140ef22b1: mov rcx, rdi
    rcx = v9238;

    // 0x140ef22b8: mov r8, rdi
    r8 = v9238;

    // 0x140ef22bf: shr r8, cl
    r8 = v9253;

    // 0x140ef22eb: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3125;

    // 0x140ef2305: mov rdi, r9
    rdi = v9158;

    // 0x140ef231c: add r8, rdx
    r8 = v9349;

    // 0x140ef2322: mov r9, r8
    r9 = v9359;

    // 0x140ef2338: mov r8, r14
    r8 = v8742;

    // 0x140ef233b: xor r8, rsi
    r8 = v9385;

    // 0x140ef2342: mov rcx, r8
    rcx = v9396;

    // 0x140ef2349: mov r10, r8
    r10 = v9396;

    // 0x140ef2374: mov r8, rax
    r8 = v9457;

    // 0x140ef2385: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3471;

    // 0x140ef2389: xor rdi, rsi
    rdi = t359;

    // 0x140ef238c: imul rdi, rsi
    rdi = t360;

    // 0x140ef2390: mov rcx, rdi
    rcx = v9488;

    // 0x140ef2393: shr rcx, 0x3c
    rcx = t361;

    // 0x140ef2397: mov rax, rdi
    rax = v9488;

    // 0x140ef239a: shr rax, 0x20
    rax = t362;

    // 0x140ef239e: shr rax, cl
    rax = t363;

    // 0x140ef23a1: xor rax, rdi
    rax = t364;

    // 0x140ef23a4: imul rax, rsi
    rax = t365;

    // 0x140ef23a8: xor rax, qword ptr [rbp - 0x78]
    rax = t366;

    // 0x140ef23b7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2833;

    // 0x140ef23bd: mov r14, qword ptr [rbp - 0x30]
    r14 = v2946;

    // 0x140ef23c8: sub rdx, r9
    rdx = v9325;

    // 0x140ef23d5: add rsi, rdx
    rsi = v9582;

    // 0x140ef23dc: add rax, rdx
    rax = v9528;

    // 0x140ef23df: sub rax, rsi
    rax = v9596;

    // 0x140ef23ec: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3068;

    // 0x140ef23f3: mov r11, rbx
    r11 = v9614;

    // 0x140ef23f6: xor r11, r10
    r11 = t367;

    // 0x140ef23f9: imul r11, r10
    r11 = t368;

    // 0x140ef23fd: mov rcx, r11
    rcx = v9625;

    // 0x140ef2400: shr rcx, 0x3c
    rcx = t369;

    // 0x140ef2404: mov r8, r11
    r8 = v9625;

    // 0x140ef2407: shr r8, 0x20
    r8 = t370;

    // 0x140ef240b: shr r8, cl
    r8 = t371;

    // 0x140ef2418: add r9, rax
    r9 = t372;

    // 0x140ef241b: xor r8, r11
    r8 = t373;

    // 0x140ef241e: imul r8, r10
    r8 = t374;

    // 0x140ef242c: mov r10, rbx
    r10 = v9614;

    // 0x140ef242f: xor r10, rax
    r10 = t375;

    // 0x140ef2432: imul r10, rax
    r10 = t376;

    // 0x140ef2436: mov rcx, r10
    rcx = v9686;

    // 0x140ef2439: shr rcx, 0x3c
    rcx = t377;

    // 0x140ef243d: mov r11, r10
    r11 = v9686;

    // 0x140ef2440: shr r11, 0x20
    r11 = t378;

    // 0x140ef2444: shr r11, cl
    r11 = t379;

    // 0x140ef2447: xor r11, r10
    r11 = t380;

    // 0x140ef244a: imul r11, rax
    r11 = t381;

    // 0x140ef244e: mov rax, qword ptr [rbp - 0x48]
    rax = v5139;

    // 0x140ef245d: xor r11, r8
    r11 = t382;

    // 0x140ef246c: xor rax, r11
    rax = t383;

    // 0x140ef246f: setne cl
    rcx = t384;

    // 0x140ef2480: mov r11, rbx
    r11 = v9614;

    // 0x140ef2483: mov r15, rbx
    r15 = v9614;

    // 0x140ef2486: xor r11, r10
    r11 = t385;

    // 0x140ef2489: imul r11, r10
    r11 = t386;

    // 0x140ef248d: mov rcx, r11
    rcx = v9799;

    // 0x140ef2490: shr rcx, 0x3c
    rcx = t387;

    // 0x140ef2494: mov rbx, r11
    rbx = v9799;

    // 0x140ef2497: shr rbx, 0x20
    rbx = t388;

    // 0x140ef249b: shr rbx, cl
    rbx = t389;

    // 0x140ef249e: xor rbx, r11
    rbx = t390;

    // 0x140ef24a1: imul rbx, r10
    rbx = t391;

    // 0x140ef24a5: xor rbx, r8
    rbx = t392;

    // 0x140ef24b5: xor rcx, rbx
    rcx = t393;

    // 0x140ef24b8: setne r10b
    r10 = t394;

    // 0x140ef24c0: or rcx, rax
    rcx = t395;

    // 0x140ef24c3: sete al
    rax = t396;

    // 0x140ef24d0: mov r11, r15
    r11 = v9790;

    // 0x140ef24d3: xor r11, r10
    r11 = t397;

    // 0x140ef24d6: imul r11, r10
    r11 = t398;

    // 0x140ef24da: mov rcx, r11
    rcx = v9895;

    // 0x140ef24dd: shr rcx, 0x3c
    rcx = t399;

    // 0x140ef24e1: mov rbx, r11
    rbx = v9895;

    // 0x140ef24e4: shr rbx, 0x20
    rbx = t400;

    // 0x140ef24e8: shr rbx, cl
    rbx = t401;

    // 0x140ef24eb: xor rbx, r11
    rbx = t402;

    // 0x140ef24ee: imul rbx, r10
    rbx = t403;

    // 0x140ef24f2: mov rcx, r14
    rcx = v9554;

    // 0x140ef24f7: xor rbx, r8
    rbx = t404;

    // 0x140ef250a: setne r10b
    r10 = t405;

    // 0x140ef2518: sete r10b
    r10 = t406;

    // 0x140ef2522: mov rbx, r10
    rbx = v9987;

    // 0x140ef2533: mov r10, r15
    r10 = v9790;

    // 0x140ef2536: xor r10, rax
    r10 = t407;

    // 0x140ef2539: imul r10, rax
    r10 = t408;

    // 0x140ef253d: mov rcx, r10
    rcx = v10018;

    // 0x140ef2540: shr rcx, 0x3c
    rcx = t409;

    // 0x140ef2544: mov r11, r10
    r11 = v10018;

    // 0x140ef2547: shr r11, 0x20
    r11 = t410;

    // 0x140ef254b: shr r11, cl
    r11 = t411;

    // 0x140ef254e: xor r11, r10
    r11 = t412;

    // 0x140ef2551: imul r11, rax
    r11 = t413;

    // 0x140ef2555: xor r11, r8
    r11 = t414;

    // 0x140ef255f: lea rax, [rdx + r11]
    rax = v10058;

    // 0x140ef2563: sub rax, rsi
    rax = v10076;

    // 0x140ef2566: sub rax, r9
    rax = v10078;

    // 0x140ef2573: add r8, rax
    r8 = t415;

    // 0x140ef257e: mov r11, rdx
    r11 = v9574;

    // 0x140ef2581: sub r11, rbx
    r11 = v10110;

    // 0x140ef2584: sub r11, r8
    r11 = v10112;

    // 0x140ef2591: mov r13, qword ptr [rbp - 0x88]
    r13 = v2988;

    // 0x140ef2598: mov r15, r13
    r15 = v10130;

    // 0x140ef259b: xor r15, r14
    r15 = t416;

    // 0x140ef259e: imul r15, r14
    r15 = t417;

    // 0x140ef25a2: mov rcx, r15
    rcx = v10141;

    // 0x140ef25a5: shr rcx, 0x3c
    rcx = t418;

    // 0x140ef25a9: mov rax, r15
    rax = v10141;

    // 0x140ef25ac: shr rax, 0x20
    rax = t419;

    // 0x140ef25b0: shr rax, cl
    rax = t420;

    // 0x140ef25bd: add r10, r11
    r10 = v10170;

    // 0x140ef25c0: xor rax, r15
    rax = t421;

    // 0x140ef25c3: imul rax, r14
    rax = t422;

    // 0x140ef25d1: mov r15, r13
    r15 = v10130;

    // 0x140ef25d4: xor r15, r14
    r15 = t423;

    // 0x140ef25d7: imul r15, r14
    r15 = t424;

    // 0x140ef25db: mov rcx, r15
    rcx = v10202;

    // 0x140ef25de: shr rcx, 0x3c
    rcx = t425;

    // 0x140ef25e2: mov r11, r15
    r11 = v10202;

    // 0x140ef25e5: shr r11, 0x20
    r11 = t426;

    // 0x140ef25e9: shr r11, cl
    r11 = t427;

    // 0x140ef25ec: xor r11, r15
    r11 = t428;

    // 0x140ef25ef: imul r11, r14
    r11 = t429;

    // 0x140ef25f3: xor r11, rax
    r11 = t430;

    // 0x140ef2600: mov r15, r13
    r15 = v10130;

    // 0x140ef2603: xor r15, r14
    r15 = t431;

    // 0x140ef2606: imul r15, r14
    r15 = t432;

    // 0x140ef260a: mov rcx, r15
    rcx = v10260;

    // 0x140ef260d: shr rcx, 0x3c
    rcx = t433;

    // 0x140ef2611: mov r12, r15
    r12 = v10260;

    // 0x140ef2614: shr r12, 0x20
    r12 = t434;

    // 0x140ef2618: shr r12, cl
    r12 = t435;

    // 0x140ef2625: xor rcx, r11
    rcx = t436;

    // 0x140ef2628: xor r12, r15
    r12 = t437;

    // 0x140ef262b: imul r12, r14
    r12 = t438;

    // 0x140ef262f: xor r12, rax
    r12 = t439;

    // 0x140ef263c: xor r11, r12
    r11 = t440;

    // 0x140ef263f: or r11, rcx
    r11 = t441;

    // 0x140ef264c: mov r15, r13
    r15 = v10130;

    // 0x140ef264f: xor r15, r14
    r15 = t442;

    // 0x140ef2652: imul r15, r14
    r15 = t443;

    // 0x140ef2656: mov rcx, r15
    rcx = v10343;

    // 0x140ef2659: shr rcx, 0x3c
    rcx = t444;

    // 0x140ef265d: mov r12, r15
    r12 = v10343;

    // 0x140ef2660: shr r12, 0x20
    r12 = t445;

    // 0x140ef2664: shr r12, cl
    r12 = t446;

    // 0x140ef2667: xor r12, r15
    r12 = t447;

    // 0x140ef266a: imul r12, r14
    r12 = t448;

    // 0x140ef266e: xor r12, rax
    r12 = t449;

    // 0x140ef267b: xor rcx, r12
    rcx = t450;

    // 0x140ef267e: mov r15, qword ptr [rbp - 0x28]
    r15 = v3514;

    // 0x140ef2694: or rcx, r11
    rcx = t451;

    // 0x140ef269c: sete cl
    rcx = t452;

    // 0x140ef26a2: mov r12, rcx
    r12 = v10438;

    // 0x140ef26af: mov r14, r13
    r14 = v10130;

    // 0x140ef26b2: xor r14, r11
    r14 = t453;

    // 0x140ef26b5: imul r14, r11
    r14 = t454;

    // 0x140ef26b9: mov rcx, r14
    rcx = v10458;

    // 0x140ef26bc: shr rcx, 0x3c
    rcx = t455;

    // 0x140ef26c0: mov r15, r14
    r15 = v10458;

    // 0x140ef26c3: shr r15, 0x20
    r15 = t456;

    // 0x140ef26c7: shr r15, cl
    r15 = t457;

    // 0x140ef26ca: xor r15, r14
    r15 = t458;

    // 0x140ef26cd: imul r15, r11
    r15 = t459;

    // 0x140ef26d1: xor r15, rax
    r15 = t460;

    // 0x140ef26d8: add rdx, r15
    rdx = v10498;

    // 0x140ef26db: sub rdx, rsi
    rdx = v10516;

    // 0x140ef26de: sub rdx, r9
    rdx = v10524;

    // 0x140ef26e1: sub rdx, r8
    rdx = v10532;

    // 0x140ef26e4: sub rdx, r10
    rdx = v10540;

    // 0x140ef26f1: add rsi, rdx
    rsi = t461;

    // 0x140ef26f4: mov rax, qword ptr [rbp - 8]
    rax = v9308;

    // 0x140ef26f8: add rax, qword ptr [rbp - 0x158]
    rax = v2792;

    // 0x140ef26ff: add rax, qword ptr [rbp - 0x98]
    rax = v10568;

    // 0x140ef2706: add rax, rbx
    rax = v10576;

    // 0x140ef2709: add rax, r8
    rax = v10584;

    // 0x140ef270c: add rax, r10
    rax = v10592;

    // 0x140ef270f: mov rdx, rax
    rdx = v10600;

    // 0x140ef2716: mov r11, r12
    r11 = v10445;

    // 0x140ef2725: mov rax, qword ptr [rbp - 0x130]
    rax = v3364;

    // 0x140ef272f: add rdx, rsi
    rdx = v10608;

    // 0x140ef2740: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2805;

    // 0x140ef2747: imul rcx, r10
    rcx = t462;

    // 0x140ef274b: sub r10, rax
    r10 = v10674;

    // 0x140ef274e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3125;

    // 0x140ef2752: or rdx, qword ptr [rbp - 0x20]
    rdx = v9457;

    // 0x140ef2756: mov r12, rdx
    r12 = v10690;

    // 0x140ef2759: mov r8, rdx
    r8 = v10690;

    // 0x140ef2760: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9556;

    // 0x140ef2764: or r12, rbx
    r12 = v10712;

    // 0x140ef2767: mov rdx, r10
    rdx = v10680;

    // 0x140ef276e: add rax, rdx
    rax = v10723;

    // 0x140ef277e: sub rsi, rax
    rsi = v10737;

    // 0x140ef278e: mov r15, qword ptr [rbp - 0x48]
    r15 = v9728;

    // 0x140ef2796: sub rcx, rax
    rcx = v10676;

    // 0x140ef2799: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3055;

    // 0x140ef27a0: sub rsi, rax
    rsi = v10776;

    // 0x140ef27a3: add rax, rdi
    rax = v10764;

    // 0x140ef27a6: sub rcx, rdi
    rcx = v10768;

    // 0x140ef27a9: sub rsi, rdi
    rsi = v10778;

    // 0x140ef27ac: add rdi, rdx
    rdi = v10723;

    // 0x140ef27af: sub r10, rdi
    r10 = v10680;

    // 0x140ef27b2: mov r13, qword ptr [rbp - 0x70]
    r13 = v9987;

    // 0x140ef27ba: add rax, rcx
    rax = v10828;

    // 0x140ef27bd: sub rsi, rcx
    rsi = v10802;

    // 0x140ef27c0: sub r10, rcx
    r10 = v10818;

    // 0x140ef27c3: mov r9, qword ptr [rbp - 0x30]
    r9 = v10410;

    // 0x140ef27cb: add rax, rsi
    rax = v10858;

    // 0x140ef27ce: sub r10, rsi
    r10 = v10848;

    // 0x140ef27d5: add r10, rax
    r10 = v10862;

    // 0x140ef27df: mov r10, qword ptr [rbp - 0x90]
    r10 = v2818;

    // 0x140ef27e6: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3042;

    // 0x140ef27ed: sub r10, r11
    r10 = t463;

    // 0x140ef27f0: mov rax, r8
    rax = v10699;

    // 0x140ef27f7: add r11, rax
    r11 = v10903;

    // 0x140ef27fa: sub r10, rax
    r10 = v10905;

    // 0x140ef27fd: mov r8, qword ptr [rbp - 0x88]
    r8 = v2988;

    // 0x140ef2804: mov rax, r8
    rax = v10935;

    // 0x140ef2811: and rax, rcx
    rax = t464;

    // 0x140ef2814: add rax, rax
    rax = t465;

    // 0x140ef2817: add rcx, r8
    rcx = t466;

    // 0x140ef281a: mov rdx, rcx
    rdx = v10956;

    // 0x140ef281d: sub rcx, rax
    rcx = t467;

    // 0x140ef2820: mov r14, rcx
    r14 = v10966;

    // 0x140ef282d: add rax, r10
    rax = t468;

    // 0x140ef283e: mov rsi, r8
    rsi = v10935;

    // 0x140ef2841: and rsi, rbx
    rsi = t469;

    // 0x140ef2844: and rdx, rbx
    rdx = t470;

    // 0x140ef2847: mov rcx, r8
    rcx = v10935;

    // 0x140ef284a: shr rcx, 0x25
    rcx = t471;

    // 0x140ef284e: mov rdi, r8
    rdi = v10935;

    // 0x140ef2851: shr rdi, 0x24
    rdi = t472;

    // 0x140ef2855: and edi, 0x68fb8
    rdi = t473;

    // 0x140ef285b: and r14, rbx
    r14 = t474;

    // 0x140ef2863: seta bl
    rbx = t475;

    // 0x140ef2866: or ebx, edi
    rbx = t476;

    // 0x140ef286b: adc ecx, 0
    rcx = t477;

    // 0x140ef286e: sub ecx, ebx
    rcx = t478;

    // 0x140ef2870: add ecx, 0x347dc
    rcx = t479;

    // 0x140ef2876: shl rcx, 0x25
    rcx = t480;

    // 0x140ef287a: or rcx, r14
    rcx = t481;

    // 0x140ef287d: mov rdx, rcx
    rdx = v11108;

    // 0x140ef2880: sub rdx, r11
    rdx = t482;

    // 0x140ef2883: sub rdx, rax
    rdx = v11117;

    // 0x140ef2886: mov rbx, r15
    rbx = v10762;

    // 0x140ef288d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3471;

    // 0x140ef2891: sub rdi, r11
    rdi = t483;

    // 0x140ef2894: sub rdi, rax
    rdi = v11141;

    // 0x140ef2897: add rax, rdx
    rax = v11135;

    // 0x140ef289a: sub rdi, rdx
    rdi = v11149;

    // 0x140ef289d: lea rdx, [rax + r11]
    rdx = v10919;

    // 0x140ef28a1: mov rsi, r10
    rsi = v10927;

    // 0x140ef28a4: sub rsi, rax
    rsi = v11175;

    // 0x140ef28ab: add rdx, rdi
    rdx = v11173;

    // 0x140ef28ae: sub rsi, rdi
    rsi = v11177;

    // 0x140ef28b1: mov r15, qword ptr [rbp - 0x28]
    r15 = v10445;

    // 0x140ef28b5: mov rax, r15
    rax = v11205;

    // 0x140ef28b8: or rax, r9
    rax = v10856;

    // 0x140ef28bf: mov r14, rax
    r14 = v11209;

    // 0x140ef28c2: add rsi, rdx
    rsi = v11189;

    // 0x140ef28d6: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2929;

    // 0x140ef28e1: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3229;

    // 0x140ef28e8: sub r10, rdi
    r10 = v11243;

    // 0x140ef28eb: mov rdx, r12
    rdx = v10714;

    // 0x140ef28f2: mov rsi, r13
    rsi = v10826;

    // 0x140ef28f5: or rsi, rbx
    rsi = v11133;

    // 0x140ef28f8: sub rax, rdi
    rax = v11245;

    // 0x140ef28fb: sub rax, rdx
    rax = v11274;

    // 0x140ef2902: sub r10, rdx
    r10 = v11251;

    // 0x140ef2905: add rdx, rdi
    rdx = v11249;

    // 0x140ef2908: add rdx, rax
    rdx = v11290;

    // 0x140ef290b: sub r10, rax
    r10 = v11294;

    // 0x140ef2916: add r10, rdx
    r10 = v11310;

    // 0x140ef2920: mov rax, qword ptr [rbp - 0x78]
    rax = v9968;

    // 0x140ef2924: mov edx, eax
    rdx = t484;

    // 0x140ef2926: or dl, byte ptr [rbp - 0x18]
    rdx = t485;

    // 0x140ef2929: mov rax, qword ptr [rbp - 0x80]
    rax = v9862;

    // 0x140ef292d: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2861;

    // 0x140ef2934: or al, sil
    rax = t486;

    // 0x140ef2937: or al, dl
    rax = t487;

    // 0x140ef293b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v5116;

    // 0x140ef2942: or rdi, qword ptr [rbp - 0x188]
    rdi = t488;

    // 0x140ef2949: setne dl
    rdx = t489;

    // 0x140ef294c: or r9, rsi
    r9 = v11374;

    // 0x140ef2956: or r9, r15
    r9 = v11408;

    // 0x140ef2959: or r9, r13
    r9 = v11426;

    // 0x140ef295c: or r9, rdx
    r9 = t490;

    // 0x140ef295f: or dl, sil
    rdx = t491;

    // 0x140ef2962: movzx edx, dl
    rdx = t492;

    // 0x140ef2965: movzx eax, al
    rax = t493;

    // 0x140ef2968: and eax, edx
    rax = t494;

    // 0x140ef296a: or rax, r14
    rax = v11463;

    // 0x140ef2977: imul rdx, rax
    rdx = t495;

    // 0x140ef2985: add rax, rdx
    rax = t496;

    // 0x140ef2988: mov rdx, rax
    rdx = v11485;

    // 0x140ef298b: sub r8, rcx
    r8 = t497;

    // 0x140ef298e: imul r9, r8
    r9 = t498;

    // 0x140ef2992: add r9, rcx
    r9 = t499;

    // 0x140ef299c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3364;

    // 0x140ef29a5: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v2975;

    // 0x140ef29ac: or eax, r14d
    rax = t500;

    // 0x140ef29af: lea ecx, [rdi + r14]
    rcx = t501;

    // 0x140ef29b3: mov r9d, ecx
    r9 = t501;

    // 0x140ef29b8: imul rdx, r14
    rdx = t502;

    // 0x140ef29ce: and r9d, r15d
    r9 = t503;

    // 0x140ef29d4: mov rdx, rdi
    rdx = v11526;

    // 0x140ef29e1: mov rsi, r14
    rsi = v11530;

    // 0x140ef29e4: shr rsi, 0x1d
    rsi = t504;

    // 0x140ef29e8: lea r8d, [rdx + rsi]
    r8 = t505;

    // 0x140ef29ec: or edx, esi
    rdx = t506;

    // 0x140ef29f3: seta bl
    rbx = t507;

    // 0x140ef29fb: seta al
    rax = t508;

    // 0x140ef29fe: add r8d, ebx
    r8 = t509;

    // 0x140ef2a01: mov r9d, r8d
    r9 = t509;

    // 0x140ef2a04: sub r8d, edx
    r8 = t510;

    // 0x140ef2a07: sub r8d, eax
    r8 = t511;

    // 0x140ef2a0a: mov r10d, r8d
    r10 = t511;

    // 0x140ef2a0d: shl r8, 0x1d
    r8 = t512;

    // 0x140ef2a11: or rcx, r8
    rcx = v11697;

    // 0x140ef2a14: and r9d, r15d
    r9 = t513;

    // 0x140ef2a17: and r10d, r15d
    r10 = t514;

    // 0x140ef2a1e: shr r14, 0x3a
    r14 = t515;

    // 0x140ef2a25: or r8b, r14b
    r8 = t516;

    // 0x140ef2a2b: seta r11b
    r11 = t517;

    // 0x140ef2a2f: add esi, ebx
    rsi = t518;

    // 0x140ef2a37: sete sil
    rsi = t519;

    // 0x140ef2a3b: and bl, sil
    rbx = t520;

    // 0x140ef2a3e: or bl, r11b
    rbx = t521;

    // 0x140ef2a44: seta sil
    rsi = t522;

    // 0x140ef2a48: add edx, eax
    rdx = t523;

    // 0x140ef2a4a: neg edx
    rdx = t524;

    // 0x140ef2a52: sete dl
    rdx = t525;

    // 0x140ef2a55: add dil, r14b
    rdi = t516;

    // 0x140ef2a58: add dil, bl
    rdi = t526;

    // 0x140ef2a5b: and al, dl
    rax = t527;

    // 0x140ef2a5d: or al, sil
    rax = t528;

    // 0x140ef2a60: add al, r8b
    rax = t529;

    // 0x140ef2a63: sub dil, al
    rdi = t530;

    // 0x140ef2a66: movzx eax, dil
    rax = t531;

    // 0x140ef2a6a: shl rax, 0x3a
    rax = t532;

    // 0x140ef2a78: and rcx, rdx
    rcx = t533;

    // 0x140ef2a7b: or rcx, rax
    rcx = t534;

    // 0x140ef2a88: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3003;

    // 0x140ef2a8f: imul rax, r14
    rax = t535;

    // 0x140ef2a93: sub r14, rcx
    r14 = t536;

    // 0x140ef2a9a: add rcx, r12
    rcx = v11895;

    // 0x140ef2aa7: mov r8, qword ptr [rbp - 0x50]
    r8 = v2833;

    // 0x140ef2aae: sub rsi, rcx
    rsi = t537;

    // 0x140ef2abb: add rdi, rsi
    rdi = t538;

    // 0x140ef2abe: mov r9, qword ptr [rbp - 0x48]
    r9 = v9728;

    // 0x140ef2ac6: sub rax, rcx
    rax = t539;

    // 0x140ef2ac9: add rcx, rdi
    rcx = v11922;

    // 0x140ef2acc: sub rax, rdi
    rax = v11965;

    // 0x140ef2acf: add rdi, r12
    rdi = v11918;

    // 0x140ef2ad2: sub r14, rdi
    r14 = v11910;

    // 0x140ef2ad9: add rcx, rax
    rcx = v11973;

    // 0x140ef2adc: sub r14, rax
    r14 = v11997;

    // 0x140ef2ae4: add r14, rcx
    r14 = v12009;

    // 0x140ef2ae7: mov rax, qword ptr [rbp - 0x190]
    rax = v4633;

    // 0x140ef2aee: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3605;

    // 0x140ef2af5: add rax, rdx
    rax = v12037;

    // 0x140ef2af8: mov rcx, qword ptr [rbp - 0x198]
    rcx = v4526;

    // 0x140ef2b03: sub rax, rcx
    rax = v12041;

    // 0x140ef2b24: or rax, rcx
    rax = v12085;

    // 0x140ef2b35: mov rax, qword ptr [rbp - 0x40]
    rax = v3016;

    // 0x140ef2b39: sub rcx, rax
    rcx = v12101;

    // 0x140ef2b52: mov r8, rax
    r8 = v12105;

    // 0x140ef2b55: sub rdi, rsi
    rdi = v12121;

    // 0x140ef2b69: add rcx, rax
    rcx = v12150;

    // 0x140ef2b6c: mov r9, qword ptr [rbp - 0x60]
    r9 = v8971;

    // 0x140ef2b70: sub r9, rcx
    r9 = v12162;

    // 0x140ef2b73: sub r9, r8
    r9 = v12164;

    // 0x140ef2b92: sub rdx, rcx
    rdx = v12182;

    // 0x140ef2b95: sub rdi, rcx
    rdi = v12188;

    // 0x140ef2b98: add rax, rsi
    rax = v12128;

    // 0x140ef2b9b: mov rcx, rdx
    rcx = v12192;

    // 0x140ef2ba2: mov rdx, r9
    rdx = v12172;

    // 0x140ef2ba5: sub rdx, rcx
    rdx = v12222;

    // 0x140ef2ba8: sub rdi, rcx
    rdi = v12200;

    // 0x140ef2bab: add rax, rcx
    rax = v12218;

    // 0x140ef2bb3: sub rdi, rdx
    rdi = v12232;

    // 0x140ef2bb6: add rax, rdx
    rax = v12248;

    // 0x140ef2bbe: add rax, rdi
    rax = v12268;

    // 0x140ef2bc1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3055;

    // 0x140ef2bc8: mov r9d, esi
    r9 = t540;

    // 0x140ef2bcb: and r9d, r15d
    r9 = t541;

    // 0x140ef2bce: mov r12d, esi
    r12 = t542;

    // 0x140ef2bd1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3229;

    // 0x140ef2bd8: sub r12d, edx
    r12 = t542;

    // 0x140ef2bdf: and r12d, r15d
    r12 = t543;

    // 0x140ef2be2: mov r8, rsi
    r8 = v12280;

    // 0x140ef2be5: mov r10, rsi
    r10 = v12280;

    // 0x140ef2be8: shr r8, 0x1d
    r8 = t544;

    // 0x140ef2bec: mov esi, r8d
    rsi = t545;

    // 0x140ef2bef: and esi, r15d
    rsi = t546;

    // 0x140ef2bf2: mov rdi, rdx
    rdi = v12296;

    // 0x140ef2c0c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v7983;

    // 0x140ef2c13: mov r11, qword ptr [rbp - 0xf0]
    r11 = v8012;

    // 0x140ef2c1a: mov r13b, byte ptr [rbp - 0xc0]
    r13 = t547;

    // 0x140ef2c2d: add r8d, r9d
    r8 = t548;

    // 0x140ef2c30: and r15d, r8d
    r15 = t549;

    // 0x140ef2c33: shl r8, 0x1d
    r8 = t550;

    // 0x140ef2c37: or r12, r8
    r12 = t551;

    // 0x140ef2c3c: shr r10, 0x3a
    r10 = t552;

    // 0x140ef2c4e: sete r8b
    r8 = t553;

    // 0x140ef2c5b: seta sil
    rsi = t554;

    // 0x140ef2c69: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8294;

    // 0x140ef2c70: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9037;

    // 0x140ef2c8e: add cl, r10b
    rcx = t555;

    // 0x140ef2c91: sub cl, bl
    rcx = t555;

    // 0x140ef2c9d: and r12, rdx
    r12 = t556;

    // 0x140ef2ca0: movzx ecx, cl
    rcx = t557;

    // 0x140ef2ca3: shl rcx, 0x3a
    rcx = t558;

    // 0x140ef2ca7: or r12, rcx
    r12 = t559;

    // 0x140ef2cb4: mov rdi, r12
    rdi = v12588;

    // 0x140ef2cb7: xor rdi, rsi
    rdi = t560;

    // 0x140ef2cba: imul rdi, rsi
    rdi = t561;

    // 0x140ef2cbe: mov rcx, rdi
    rcx = v12606;

    // 0x140ef2cc1: shr rcx, 0x3c
    rcx = t562;

    // 0x140ef2cc5: mov r10, rdi
    r10 = v12606;

    // 0x140ef2cc8: shr r10, 0x20
    r10 = t563;

    // 0x140ef2ccc: shr r10, cl
    r10 = t564;

    // 0x140ef2cd9: mov r9, r12
    r9 = v12588;

    // 0x140ef2cdc: xor r9, r8
    r9 = t565;

    // 0x140ef2cdf: imul r9, r8
    r9 = t566;

    // 0x140ef2ce3: mov rcx, r9
    rcx = v12646;

    // 0x140ef2ce6: shr rcx, 0x3c
    rcx = t567;

    // 0x140ef2cea: mov r11, r9
    r11 = v12646;

    // 0x140ef2ced: shr r11, 0x20
    r11 = t568;

    // 0x140ef2cf1: shr r11, cl
    r11 = t569;

    // 0x140ef2cf4: xor r10, rdi
    r10 = t570;

    // 0x140ef2cf7: imul r10, rsi
    r10 = t571;

    // 0x140ef2cfb: xor r11, r9
    r11 = t572;

    // 0x140ef2cfe: imul r11, r8
    r11 = t573;

    // 0x140ef2d02: xor r11, r10
    r11 = t574;

    // 0x140ef2d0f: xor rsi, r11
    rsi = t575;

    // 0x140ef2d1c: mov r8, r12
    r8 = v12588;

    // 0x140ef2d1f: xor r8, rdi
    r8 = t576;

    // 0x140ef2d22: imul r8, rdi
    r8 = t577;

    // 0x140ef2d26: mov rcx, r8
    rcx = v12724;

    // 0x140ef2d29: shr rcx, 0x3c
    rcx = t578;

    // 0x140ef2d2d: mov r9, r8
    r9 = v12724;

    // 0x140ef2d30: shr r9, 0x20
    r9 = t579;

    // 0x140ef2d34: shr r9, cl
    r9 = t580;

    // 0x140ef2d37: xor r9, r8
    r9 = t581;

    // 0x140ef2d3a: imul r9, rdi
    r9 = t582;

    // 0x140ef2d3e: xor r9, r10
    r9 = t583;

    // 0x140ef2d4b: xor rdi, r9
    rdi = t584;

    // 0x140ef2d4e: or rdi, rsi
    rdi = t585;

    // 0x140ef2d5b: xor r12, rsi
    r12 = t586;

    // 0x140ef2d5e: imul r12, rsi
    r12 = t587;

    // 0x140ef2d62: mov rcx, r12
    rcx = v12796;

    // 0x140ef2d65: shr rcx, 0x3c
    rcx = t588;

    // 0x140ef2d69: mov r8, r12
    r8 = v12796;

    // 0x140ef2d6c: shr r8, 0x20
    r8 = t589;

    // 0x140ef2d70: shr r8, cl
    r8 = t590;

    // 0x140ef2d73: xor r8, r12
    r8 = t591;

    // 0x140ef2d76: imul r8, rsi
    r8 = t592;

    // 0x140ef2d7a: xor r8, r10
    r8 = t593;

    // 0x140ef2d87: xor rcx, r8
    rcx = t594;

    // 0x140ef2d8c: or rcx, rdi
    rcx = t595;

    // 0x140ef2d99: mov rdx, qword ptr [rbp - 8]
    rdx = v10653;

    // 0x140ef2da9: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v2673;

    // 0x140ef2db4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10882;

    // 0x140ef2dc0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11222;

    // 0x140ef2dcc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11341;

    // 0x140ef2dd8: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11553;

    // 0x140ef2de4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11507;

    // 0x140ef2e03: setne sil
    rsi = t596;

    // 0x140ef2e07: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v3029;

    // 0x140ef2e0e: mov rax, r9
    rax = v12985;

    // 0x140ef2e11: and rax, 0xffffffffffffff00
    rax = t597;

    // 0x140ef2e17: or rsi, rax
    rsi = t598;

    // 0x140ef2e1a: mov r8, qword ptr [rbp - 0x50]
    r8 = v2833;

    // 0x140ef2e2a: or rdx, rax
    rdx = t599;

    // 0x140ef2e37: imul rdi, rdx
    rdi = t600;

    // 0x140ef2e3b: sub rdi, rsi
    rdi = t601;

    // 0x140ef2e3e: mov r10, qword ptr [rbp - 0x68]
    r10 = v10690;

    // 0x140ef2e46: sub r9, rsi
    r9 = t602;

    // 0x140ef2e49: lea rax, [rdi + rsi]
    rax = v12996;

    // 0x140ef2e4d: sub r9, rdi
    r9 = v13051;

    // 0x140ef2e5a: mov rsi, r8
    rsi = v13003;

    // 0x140ef2e66: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v3687;

    // 0x140ef2e6d: add esi, r14d
    rsi = t603;

    // 0x140ef2e70: add esi, 0x6ab3053c
    rsi = t604;

    // 0x140ef2e80: imul rdi, rsi
    rdi = t605;

    // 0x140ef2e84: mov r11, qword ptr [rbp - 0x148]
    r11 = v3081;

    // 0x140ef2e8b: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v3454;

    // 0x140ef2e92: sub r11, rbx
    r11 = v13113;

    // 0x140ef2e95: mov r8, r10
    r8 = v13045;

    // 0x140ef2e9c: add rbx, r8
    rbx = v13127;

    // 0x140ef2e9f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2831;

    // 0x140ef2ea6: sub rsi, rbx
    rsi = v13139;

    // 0x140ef2eac: sub rdi, rbx
    rdi = v13109;

    // 0x140ef2eaf: mov r15, qword ptr [rbp - 0x10]
    r15 = v9556;

    // 0x140ef2eb7: sub rsi, rdi
    rsi = v13149;

    // 0x140ef2ec7: sub r14, rbx
    r14 = v13087;

    // 0x140ef2ece: sub r14, rdi
    r14 = v13189;

    // 0x140ef2ed1: mov rbx, r14
    rbx = v13199;

    // 0x140ef2ed4: add rdi, r8
    rdi = v13127;

    // 0x140ef2ed7: mov r8, r11
    r8 = v13117;

    // 0x140ef2eda: sub r8, rdi
    r8 = v13217;

    // 0x140ef2edd: mov r14, qword ptr [rbp - 0x48]
    r14 = v9728;

    // 0x140ef2ee5: mov rdi, rbx
    rdi = v13207;

    // 0x140ef2ee8: sub rdi, rdx
    rdi = v13233;

    // 0x140ef2eeb: mov r13, qword ptr [rbp - 0x70]
    r13 = v9987;

    // 0x140ef2ef3: sub r8, rdx
    r8 = v13219;

    // 0x140ef2ef6: sub r8, rdi
    r8 = v13249;

    // 0x140ef2ef9: mov r11, rdi
    r11 = v13245;

    // 0x140ef2efc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11220;

    // 0x140ef2f04: mov rbx, r15
    rbx = v13165;

    // 0x140ef2f07: or rdi, r15
    rdi = v13165;

    // 0x140ef2f0a: or rdi, r13
    rdi = v13243;

    // 0x140ef2f0d: or rdi, r14
    rdi = v13227;

    // 0x140ef2f14: add r9, rax
    r9 = v13059;

    // 0x140ef2f1f: mov rax, qword ptr [rbp - 0xe8]
    rax = v11408;

    // 0x140ef2f26: or rax, qword ptr [rbp - 0x18]
    rax = t606;

    // 0x140ef2f2a: or rax, qword ptr [rbp - 0x78]
    rax = t607;

    // 0x140ef2f2e: or rax, qword ptr [rbp - 0x80]
    rax = t608;

    // 0x140ef2f32: mov r9, qword ptr [rbp - 0x28]
    r9 = v10445;

    // 0x140ef2f36: or rax, r9
    rax = v13335;

    // 0x140ef2f39: mov rdi, rax
    rdi = v13344;

    // 0x140ef2f46: imul rax, rdi
    rax = t609;

    // 0x140ef2f54: add rdi, rax
    rdi = t610;

    // 0x140ef2f57: imul rdi, qword ptr [rbp - 0x120]
    rdi = t611;

    // 0x140ef2f67: add rsi, rdx
    rsi = v13229;

    // 0x140ef2f6a: add rsi, r11
    rsi = v13265;

    // 0x140ef2f6d: add r8, rsi
    r8 = v13392;

    // 0x140ef2f98: sub rax, rdx
    rax = v13433;

    // 0x140ef2f9f: add rax, rdx
    rax = v13429;

    // 0x140ef2fa2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10058;

    // 0x140ef2fa9: sub rsi, rax
    rsi = v13455;

    // 0x140ef2fb6: add rdx, rsi
    rdx = t612;

    // 0x140ef2fbd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10498;

    // 0x140ef2fc1: sub rsi, rax
    rsi = v13479;

    // 0x140ef2fc4: sub rsi, rdx
    rsi = v13481;

    // 0x140ef2fc7: mov rdi, rsi
    rdi = v13489;

    // 0x140ef2fd4: add rsi, rdi
    rsi = t613;

    // 0x140ef2fd7: add rax, qword ptr [rbp - 0x158]
    rax = v2792;

    // 0x140ef2fde: add rax, rdx
    rax = v13509;

    // 0x140ef2ff2: mov r11, r9
    r11 = v13342;

    // 0x140ef2ff5: add rdx, rsi
    rdx = v13527;

    // 0x140ef3024: add rcx, r10
    rcx = v12866;

    // 0x140ef302b: sub r10, rcx
    r10 = v13578;

    // 0x140ef3038: add rax, r10
    rax = v13602;

    // 0x140ef303f: sub r10, rax
    r10 = v13594;

    // 0x140ef304c: add rdx, r10
    rdx = v13624;

    // 0x140ef3053: sub r10, rdx
    r10 = v13616;

    // 0x140ef3060: add rsi, r10
    rsi = v13646;

    // 0x140ef3068: sub r10, rsi
    r10 = v13638;

    // 0x140ef3075: add rdi, r10
    rdi = v13668;

    // 0x140ef307c: add r9, qword ptr [rbp - 0x150]
    r9 = v3001;

    // 0x140ef3083: add r9, rcx
    r9 = v13682;

    // 0x140ef3086: add r9, rax
    r9 = v13690;

    // 0x140ef3089: add r9, rdx
    r9 = v13698;

    // 0x140ef308c: add r9, rsi
    r9 = v13706;

    // 0x140ef308f: add r9, rdi
    r9 = v13714;

    // 0x140ef30aa: pop rbp
    rbp = v2057;

    // 0x140433f17: mov rsp, r12
    rsp = v12883;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12896;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12909;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12922;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12935;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12948;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12029;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12272;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13300;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13369;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13400;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13780;

    // 0x14014ff7b: mov rax, rcx
    rax = v13774;

    // 0x14014ff88: mov r10, rsi
    r10 = v13908;

    // 0x14014ff8b: imul r10, r8
    r10 = t614;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13916;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t615;

    // 0x14014ff96: mov rcx, r10
    rcx = v13916;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t616;

    // 0x14014ff9d: shr rbx, cl
    rbx = t617;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13830;

    // 0x14014ffa3: xor rbx, r10
    rbx = t618;

    // 0x14014ffa6: imul rbx, r8
    rbx = t619;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t620;

    // 0x14014ffb1: or rax, r9
    rax = v13804;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t621;

    // 0x14014ffc9: neg rcx
    rcx = t622;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t623;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t624;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t625;

    // 0x14014fff8: imul rdx, rbx
    rdx = t626;

    // 0x140150003: sub r9, rdx
    r9 = t627;

    // 0x140150006: mov rdx, rax
    rdx = v13972;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t628;
    *(uint8_t*)0x7fff001fee4e = t629;
    *(uint8_t*)0x7fff001fee4d = t630;
    *(uint8_t*)0x7fff001fee4c = t631;
    *(uint8_t*)0x7fff001fee4b = t632;
    *(uint8_t*)0x7fff001fee4a = t633;
    *(uint8_t*)0x7fff001fee49 = t634;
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
    *(uint8_t*)0x7fff001fee77 = t635;
    *(uint8_t*)0x7fff001fee76 = t636;
    *(uint8_t*)0x7fff001fee75 = t637;
    *(uint8_t*)0x7fff001fee74 = t638;
    *(uint8_t*)0x7fff001fee73 = t639;
    *(uint8_t*)0x7fff001fee72 = t640;
    *(uint8_t*)0x7fff001fee71 = t641;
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
    *(uint8_t*)0x7fff001fee97 = t642;
    *(uint8_t*)0x7fff001fee96 = t643;
    *(uint8_t*)0x7fff001fee95 = t644;
    *(uint8_t*)0x7fff001fee94 = t645;
    *(uint8_t*)0x7fff001fee93 = t646;
    *(uint8_t*)0x7fff001fee92 = t647;
    *(uint8_t*)0x7fff001fee91 = t648;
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
    *(uint8_t*)0x7fff001feecf = t649;
    *(uint8_t*)0x7fff001feece = t650;
    *(uint8_t*)0x7fff001feecd = t651;
    *(uint8_t*)0x7fff001feecc = t652;
    *(uint8_t*)0x7fff001feecb = t653;
    *(uint8_t*)0x7fff001feeca = t654;
    *(uint8_t*)0x7fff001feec9 = t655;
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
    *(uint8_t*)0x7fff001fee27 = t656;
    *(uint8_t*)0x7fff001fee26 = t657;
    *(uint8_t*)0x7fff001fee25 = t658;
    *(uint8_t*)0x7fff001fee24 = t659;
    *(uint8_t*)0x7fff001fee23 = t660;
    *(uint8_t*)0x7fff001fee22 = t661;
    *(uint8_t*)0x7fff001fee21 = t662;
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
    *(uint8_t*)0x7fff001fef2f = t663;
    *(uint8_t*)0x7fff001fef2e = t664;
    *(uint8_t*)0x7fff001fef2d = t665;
    *(uint8_t*)0x7fff001fef2c = t666;
    *(uint8_t*)0x7fff001fef2b = t667;
    *(uint8_t*)0x7fff001fef2a = t668;
    *(uint8_t*)0x7fff001fef29 = t669;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t670;
    *(uint8_t*)0x7fff001fef3e = t671;
    *(uint8_t*)0x7fff001fef3d = t672;
    *(uint8_t*)0x7fff001fef3c = t673;
    *(uint8_t*)0x7fff001fef3b = t674;
    *(uint8_t*)0x7fff001fef3a = t675;
    *(uint8_t*)0x7fff001fef39 = t676;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t677;
    *(uint8_t*)0x7fff001fef46 = t678;
    *(uint8_t*)0x7fff001fef45 = t679;
    *(uint8_t*)0x7fff001fef44 = t680;
    *(uint8_t*)0x7fff001fef43 = t681;
    *(uint8_t*)0x7fff001fef42 = t682;
    *(uint8_t*)0x7fff001fef41 = t683;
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
    *(uint8_t*)0x7fff001fef67 = t684;
    *(uint8_t*)0x7fff001fef66 = t685;
    *(uint8_t*)0x7fff001fef65 = t686;
    *(uint8_t*)0x7fff001fef64 = t687;
    *(uint8_t*)0x7fff001fef63 = t688;
    *(uint8_t*)0x7fff001fef62 = t689;
    *(uint8_t*)0x7fff001fef61 = t690;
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
    *(uint8_t*)0x7fff001fef97 = t691;
    *(uint8_t*)0x7fff001fef96 = t692;
    *(uint8_t*)0x7fff001fef95 = t693;
    *(uint8_t*)0x7fff001fef94 = t694;
    *(uint8_t*)0x7fff001fef93 = t695;
    *(uint8_t*)0x7fff001fef92 = t696;
    *(uint8_t*)0x7fff001fef91 = t697;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t698;
    *(uint8_t*)0x7fff001fef9e = t699;
    *(uint8_t*)0x7fff001fef9d = t700;
    *(uint8_t*)0x7fff001fef9c = t701;
    *(uint8_t*)0x7fff001fef9b = t702;
    *(uint8_t*)0x7fff001fef9a = t703;
    *(uint8_t*)0x7fff001fef99 = t704;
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
    *(uint8_t*)0x7fff001fefb7 = t705;
    *(uint8_t*)0x7fff001fefb6 = t706;
    *(uint8_t*)0x7fff001fefb5 = t707;
    *(uint8_t*)0x7fff001fefb4 = t708;
    *(uint8_t*)0x7fff001fefb3 = t709;
    *(uint8_t*)0x7fff001fefb2 = t710;
    *(uint8_t*)0x7fff001fefb1 = t711;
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

    // 0x1403a6817: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424f339c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424f33ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ef113e: push rbp
    *(uint8_t*)0x7fff001fee37 = t684;
    *(uint8_t*)0x7fff001fee36 = t685;
    *(uint8_t*)0x7fff001fee35 = t686;
    *(uint8_t*)0x7fff001fee34 = t687;
    *(uint8_t*)0x7fff001fee33 = t688;
    *(uint8_t*)0x7fff001fee32 = t689;
    *(uint8_t*)0x7fff001fee31 = t690;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ef114d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x94;
    *(uint8_t*)0x7fff001fecde = 0xda;
    *(uint8_t*)0x7fff001fecdd = 0x7d;
    *(uint8_t*)0x7fff001fecdc = 0x1d;
    *(uint8_t*)0x7fff001fecdb = 0x4c;
    *(uint8_t*)0x7fff001fecda = 0x7b;
    *(uint8_t*)0x7fff001fecd9 = 0xc4;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x140ef1159: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t712;
    *(uint8_t*)0x7fff001fed66 = t713;
    *(uint8_t*)0x7fff001fed65 = t714;
    *(uint8_t*)0x7fff001fed64 = t715;
    *(uint8_t*)0x7fff001fed63 = t716;
    *(uint8_t*)0x7fff001fed62 = t717;
    *(uint8_t*)0x7fff001fed61 = t718;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x140ef1165: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t719;
    *(uint8_t*)0x7fff001feda6 = t720;
    *(uint8_t*)0x7fff001feda5 = t721;
    *(uint8_t*)0x7fff001feda4 = t722;
    *(uint8_t*)0x7fff001feda3 = t723;
    *(uint8_t*)0x7fff001feda2 = t724;
    *(uint8_t*)0x7fff001feda1 = t725;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x140ef1195: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe60672f54af45aab;

    // 0x140ef119f: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2861;

    // 0x140ef11b2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe60672f54af45aac;

    // 0x140ef11e1: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v2929;

    // 0x140ef11f5: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x140ef1201: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t726;
    *(uint8_t*)0x7fff001fec96 = t727;
    *(uint8_t*)0x7fff001fec95 = t728;
    *(uint8_t*)0x7fff001fec94 = t729;
    *(uint8_t*)0x7fff001fec93 = t730;
    *(uint8_t*)0x7fff001fec92 = t731;
    *(uint8_t*)0x7fff001fec91 = t732;
    *(uint64_t*)0x7fff001fec90 = v2975;

    // 0x140ef1210: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t733;
    *(uint8_t*)0x7fff001fedae = t734;
    *(uint8_t*)0x7fff001fedad = t735;
    *(uint8_t*)0x7fff001fedac = t736;
    *(uint8_t*)0x7fff001fedab = t737;
    *(uint8_t*)0x7fff001fedaa = t738;
    *(uint8_t*)0x7fff001feda9 = t739;
    *(uint64_t*)0x7fff001feda8 = v2988;

    // 0x140ef1227: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t740;
    *(uint8_t*)0x7fff001fec8e = t741;
    *(uint8_t*)0x7fff001fec8d = t742;
    *(uint8_t*)0x7fff001fec8c = t743;
    *(uint8_t*)0x7fff001fec8b = t744;
    *(uint8_t*)0x7fff001fec8a = t745;
    *(uint8_t*)0x7fff001fec89 = t746;
    *(uint64_t*)0x7fff001fec88 = v3003;

    // 0x140ef1236: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3016;

    // 0x140ef1242: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = t747;
    *(uint8_t*)0x7fff001fec6e = t748;
    *(uint8_t*)0x7fff001fec6d = t749;
    *(uint8_t*)0x7fff001fec6c = t750;
    *(uint8_t*)0x7fff001fec6b = t751;
    *(uint8_t*)0x7fff001fec6a = t752;
    *(uint8_t*)0x7fff001fec69 = t753;
    *(uint64_t*)0x7fff001fec68 = v3029;

    // 0x140ef1251: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t754;
    *(uint8_t*)0x7fff001fed5e = t755;
    *(uint8_t*)0x7fff001fed5d = t756;
    *(uint8_t*)0x7fff001fed5c = t757;
    *(uint8_t*)0x7fff001fed5b = t758;
    *(uint8_t*)0x7fff001fed5a = t759;
    *(uint8_t*)0x7fff001fed59 = t760;
    *(uint64_t*)0x7fff001fed58 = v3042;

    // 0x140ef1260: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t761;
    *(uint8_t*)0x7fff001fecf6 = t762;
    *(uint8_t*)0x7fff001fecf5 = t763;
    *(uint8_t*)0x7fff001fecf4 = t764;
    *(uint8_t*)0x7fff001fecf3 = t765;
    *(uint8_t*)0x7fff001fecf2 = t766;
    *(uint8_t*)0x7fff001fecf1 = t767;
    *(uint64_t*)0x7fff001fecf0 = v3055;

    // 0x140ef126f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t768;
    *(uint8_t*)0x7fff001fed16 = t769;
    *(uint8_t*)0x7fff001fed15 = t770;
    *(uint8_t*)0x7fff001fed14 = t771;
    *(uint8_t*)0x7fff001fed13 = t772;
    *(uint8_t*)0x7fff001fed12 = t773;
    *(uint8_t*)0x7fff001fed11 = t774;
    *(uint64_t*)0x7fff001fed10 = v3068;

    // 0x140ef127e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t775;
    *(uint8_t*)0x7fff001fecee = t776;
    *(uint8_t*)0x7fff001feced = t777;
    *(uint8_t*)0x7fff001fecec = t778;
    *(uint8_t*)0x7fff001feceb = t779;
    *(uint8_t*)0x7fff001fecea = t780;
    *(uint8_t*)0x7fff001fece9 = t781;
    *(uint64_t*)0x7fff001fece8 = v3081;

    // 0x140ef128f: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff037 = t733;
    *(uint8_t*)0x7fff001ff036 = t734;
    *(uint8_t*)0x7fff001ff035 = t735;
    *(uint8_t*)0x7fff001ff034 = t736;
    *(uint8_t*)0x7fff001ff033 = t737;
    *(uint8_t*)0x7fff001ff032 = t738;
    *(uint8_t*)0x7fff001ff031 = t739;
    *(uint64_t*)0x7fff001ff030 = v2988;

    // 0x140ef12b6: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3131;

    // 0x140ef12d7: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x140ef12f6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3229;

    // 0x140ef1325: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3125;

    // 0x140ef1335: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v3001;

    // 0x140ef133f: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2946;

    // 0x140ef1358: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3364;

    // 0x140ef13a1: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3454;

    // 0x140ef13c0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t782;
    *(uint8_t*)0x7fff001fedfe = t783;
    *(uint8_t*)0x7fff001fedfd = t784;
    *(uint8_t*)0x7fff001fedfc = t785;
    *(uint8_t*)0x7fff001fedfb = t786;
    *(uint8_t*)0x7fff001fedfa = t787;
    *(uint8_t*)0x7fff001fedf9 = t788;
    *(uint64_t*)0x7fff001fedf8 = v3471;

    // 0x140ef13dd: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xa9f0c1cbd9ea0330;

    // 0x140ef13e7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3514;

    // 0x140ef1416: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3563;

    // 0x140ef1432: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3605;

    // 0x140ef1443: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x61;
    *(uint8_t*)0x7fff001fede6 = 0xa7;
    *(uint8_t*)0x7fff001fede5 = 0x30;
    *(uint8_t*)0x7fff001fede4 = 0xb2;
    *(uint8_t*)0x7fff001fede3 = 0x6e;
    *(uint8_t*)0x7fff001fede2 = 0x8d;
    *(uint8_t*)0x7fff001fede1 = 0x47;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x140ef147d: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t789;
    *(uint8_t*)0x7fff001fec86 = t790;
    *(uint8_t*)0x7fff001fec85 = t791;
    *(uint8_t*)0x7fff001fec84 = t792;
    *(uint8_t*)0x7fff001fec83 = t793;
    *(uint8_t*)0x7fff001fec82 = t794;
    *(uint8_t*)0x7fff001fec81 = t795;
    *(uint64_t*)0x7fff001fec80 = v3687;

    // 0x140ef14b2: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3754;

    // 0x140ef14b9: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe7;

    // 0x140ef14c1: cmp al, dil
    *(bytes<0>*)<sym> = 0xff;

    // 0x140ef14ee: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3833;

    // 0x140ef1512: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef151a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef156c: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x173c7;

    // 0x140ef15c6: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x418e;

    // 0x140ef15ce: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x24d7;

    // 0x140ef162c: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x14;

    // 0x140ef1638: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x20;

    // 0x140ef1686: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x5;
    *(uint64_t*)0x7fff001fec98 = v4526;

    // 0x140ef1691: cmp esi, eax
    *(bytes<0>*)<sym> = 0x16fc7;

    // 0x140ef16b9: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x2f;
    *(uint8_t*)0x7fff001feca2 = 0x9e;
    *(uint8_t*)0x7fff001feca1 = 0x95;
    *(uint64_t*)0x7fff001feca0 = v4633;

    // 0x140ef16c2: mov ecx, edx
    *(bytes<0>*)<sym> = t796;

    // 0x140ef16c4: shr esi, cl
    *(bytes<0>*)<sym> = t797;

    // 0x140ef16d9: lea edi, [rax + rax]
    *(bytes<0>*)<sym> = t798;

    // 0x140ef16f0: cmp dl, r13b
    *(bytes<0>*)<sym> = t799;

    // 0x140ef16f9: cmp dl, cl
    *(bytes<0>*)<sym> = t800;

    // 0x140ef170f: mov byte ptr [rax + r10], sil
    *(uint8_t*)0x7fff001fec60 = t801;
    *(uint8_t*)0x7fff001fec60 = t801;

    // 0x140ef1731: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4794;

    // 0x140ef17e0: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t802;
    *(uint8_t*)0x7fff001fedbe = t803;
    *(uint8_t*)0x7fff001fedbd = t804;
    *(uint8_t*)0x7fff001fedbc = t805;
    *(uint8_t*)0x7fff001fedbb = t806;
    *(uint8_t*)0x7fff001fedba = t807;
    *(uint8_t*)0x7fff001fedb9 = t808;
    *(uint64_t*)0x7fff001fedb8 = v4931;

    // 0x140ef17f6: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t809;
    *(uint8_t*)0x7fff001fecae = t810;
    *(uint8_t*)0x7fff001fecad = t811;
    *(uint8_t*)0x7fff001fecac = t812;
    *(uint8_t*)0x7fff001fecab = t813;
    *(uint8_t*)0x7fff001fecaa = t814;
    *(uint8_t*)0x7fff001feca9 = t815;
    *(uint64_t*)0x7fff001feca8 = v5036;

    // 0x140ef183c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t816;
    *(uint8_t*)0x7fff001fecb6 = t817;
    *(uint8_t*)0x7fff001fecb5 = t818;
    *(uint8_t*)0x7fff001fecb4 = t819;
    *(uint8_t*)0x7fff001fecb3 = t820;
    *(uint8_t*)0x7fff001fecb2 = t821;
    *(uint8_t*)0x7fff001fecb1 = t822;
    *(uint64_t*)0x7fff001fecb0 = v5116;

    // 0x140ef184b: and ecx, eax
    *(bytes<0>*)<sym> = t823;

    // 0x140ef184d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t824;
    *(uint8_t*)0x7fff001fedee = t825;
    *(uint8_t*)0x7fff001feded = t826;
    *(uint8_t*)0x7fff001fedec = t827;
    *(uint8_t*)0x7fff001fedeb = t828;
    *(uint8_t*)0x7fff001fedea = t829;
    *(uint8_t*)0x7fff001fede9 = t830;
    *(uint64_t*)0x7fff001fede8 = v5139;

    // 0x140ef185f: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5163;

    // 0x140ef186c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t831;
    *(uint8_t*)0x7fff001fed76 = t832;
    *(uint8_t*)0x7fff001fed75 = t833;
    *(uint8_t*)0x7fff001fed74 = t834;
    *(uint8_t*)0x7fff001fed73 = t835;
    *(uint8_t*)0x7fff001fed72 = t836;
    *(uint8_t*)0x7fff001fed71 = t837;
    *(uint64_t*)0x7fff001fed70 = v5190;

    // 0x140ef1878: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t838;
    *(uint8_t*)0x7fff001fed6e = t839;
    *(uint8_t*)0x7fff001fed6d = t840;
    *(uint8_t*)0x7fff001fed6c = t841;
    *(uint8_t*)0x7fff001fed6b = t842;
    *(uint8_t*)0x7fff001fed6a = t843;
    *(uint8_t*)0x7fff001fed69 = t844;
    *(uint64_t*)0x7fff001fed68 = v5209;

    // 0x140ef187f: mov ecx, dword ptr [rcx + rbx]
    *(bytes<0>*)<sym> = t845;

    // 0x140ef1890: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t846;
    *(uint8_t*)0x7fff001fed8e = t847;
    *(uint8_t*)0x7fff001fed8d = t848;
    *(uint8_t*)0x7fff001fed8c = t849;
    *(uint64_t*)0x7fff001fed88 = v5225;

    // 0x140ef189b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t850;
    *(uint8_t*)0x7fff001fee16 = t851;
    *(uint8_t*)0x7fff001fee15 = t852;
    *(uint8_t*)0x7fff001fee14 = t853;
    *(uint64_t*)0x7fff001fee10 = v5261;

    // 0x140ef1900: xor eax, r9d
    *(bytes<0>*)<sym> = t854;

    // 0x140ef1923: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t855;
    *(uint8_t*)0x7fff001fecce = t856;
    *(uint8_t*)0x7fff001feccd = t857;
    *(uint8_t*)0x7fff001feccc = t858;
    *(uint8_t*)0x7fff001feccb = t859;
    *(uint8_t*)0x7fff001fecca = t860;
    *(uint8_t*)0x7fff001fecc9 = t861;
    *(uint64_t*)0x7fff001fecc8 = v5414;

    // 0x140ef1944: mov r8d, esi
    *(bytes<0>*)<sym> = t862;

    // 0x140ef194f: mov ecx, esi
    *(bytes<0>*)<sym> = t862;

    // 0x140ef1954: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t863;
    *(uint8_t*)0x7fff001fee1e = t864;
    *(uint8_t*)0x7fff001fee1d = t865;
    *(uint8_t*)0x7fff001fee1c = t866;
    *(uint8_t*)0x7fff001fee1b = t867;
    *(uint8_t*)0x7fff001fee1a = t868;
    *(uint8_t*)0x7fff001fee19 = t869;
    *(uint64_t*)0x7fff001fee18 = v5403;

    // 0x140ef1962: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t870;

    // 0x140ef1969: lea r9d, [rsi + r8]
    *(bytes<0>*)<sym> = t871;

    // 0x140ef197e: and edi, esi
    *(bytes<0>*)<sym> = t872;

    // 0x140ef1980: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = t873;
    *(uint8_t*)0x7fff001fed7a = t874;
    *(uint8_t*)0x7fff001fed79 = t875;
    *(uint32_t*)0x7fff001fed78 = v5534;

    // 0x140ef1986: and ebx, esi
    *(bytes<0>*)<sym> = t872;

    // 0x140ef1988: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = t876;
    *(uint8_t*)0x7fff001fed92 = t877;
    *(uint8_t*)0x7fff001fed91 = t878;
    *(uint32_t*)0x7fff001fed90 = v5549;

    // 0x140ef1992: and edi, esi
    *(bytes<0>*)<sym> = t872;

    // 0x140ef1994: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = t879;
    *(uint8_t*)0x7fff001fed82 = t880;
    *(uint8_t*)0x7fff001fed81 = t881;
    *(uint32_t*)0x7fff001fed80 = v5566;

    // 0x140ef199f: mov ebx, edx
    *(bytes<0>*)<sym> = t882;

    // 0x140ef19af: xor esi, 0x81600993
    *(bytes<0>*)<sym> = t883;

    // 0x140ef19b5: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t884;
    *(uint8_t*)0x7fff001fecbe = t885;
    *(uint8_t*)0x7fff001fecbd = t886;
    *(uint8_t*)0x7fff001fecbc = t887;
    *(uint8_t*)0x7fff001fecbb = t888;
    *(uint8_t*)0x7fff001fecba = t889;
    *(uint8_t*)0x7fff001fecb9 = t890;
    *(uint64_t*)0x7fff001fecb8 = v5608;

    // 0x140ef19c8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t891;
    *(uint8_t*)0x7fff001fecc6 = t892;
    *(uint8_t*)0x7fff001fecc5 = t893;
    *(uint8_t*)0x7fff001fecc4 = t894;
    *(uint8_t*)0x7fff001fecc3 = t895;
    *(uint8_t*)0x7fff001fecc2 = t896;
    *(uint8_t*)0x7fff001fecc1 = t897;
    *(uint64_t*)0x7fff001fecc0 = v5630;

    // 0x140ef19cf: xor eax, 0x5af0d2a7
    *(bytes<0>*)<sym> = t898;

    // 0x140ef19d4: lea esi, [rax - 0x40f358b]
    *(bytes<0>*)<sym> = t899;

    // 0x140ef19dc: and ebx, edi
    *(bytes<0>*)<sym> = t900;

    // 0x140ef19e4: mov r10d, r8d
    *(bytes<0>*)<sym> = t901;

    // 0x140ef19fa: cmp r11b, r13b
    *(bytes<0>*)<sym> = t902;

    // 0x140ef1a00: mov r11d, ecx
    *(bytes<0>*)<sym> = t903;

    // 0x140ef1a06: cmp r14b, r10b
    *(bytes<0>*)<sym> = t904;

    // 0x140ef1a10: cmp r14b, r9b
    *(bytes<0>*)<sym> = t905;

    // 0x140ef1a5d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef1a65: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef1aa4: add eax, 0xfbf0ca75
    *(bytes<0>*)<sym> = t906;

    // 0x140ef1aac: and r8d, r11d
    *(bytes<0>*)<sym> = t907;

    // 0x140ef1aaf: mov dword ptr [rbp - 0xfc], r8d
    *(uint8_t*)0x7fff001fed37 = t908;
    *(uint8_t*)0x7fff001fed36 = t909;
    *(uint8_t*)0x7fff001fed35 = t910;
    *(uint8_t*)0x7fff001fed34 = t911;
    *(uint32_t*)0x7fff001fed34 = v6021;

    // 0x140ef1aba: mov ecx, edi
    *(bytes<0>*)<sym> = t912;

    // 0x140ef1ac1: shr esi, 0x11
    *(bytes<0>*)<sym> = t913;

    // 0x140ef1ac8: cmp r8d, ebx
    *(bytes<0>*)<sym> = t914;

    // 0x140ef1acf: mov r11d, r13d
    *(bytes<0>*)<sym> = t915;

    // 0x140ef1ad2: shl r11d, 0x11
    *(bytes<0>*)<sym> = t916;

    // 0x140ef1ad6: or r11d, r8d
    *(bytes<0>*)<sym> = t917;

    // 0x140ef1ad9: shr r11d, cl
    *(bytes<0>*)<sym> = t918;

    // 0x140ef1adc: mov ecx, edi
    *(bytes<0>*)<sym> = t912;

    // 0x140ef1af4: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x3c5b77e9;

    // 0x140ef1af7: shl esi, cl
    *(bytes<0>*)<sym> = t919;

    // 0x140ef1af9: lea ecx, [r11 + rax]
    *(bytes<0>*)<sym> = t920;

    // 0x140ef1afd: and eax, r11d
    *(bytes<0>*)<sym> = t921;

    // 0x140ef1b00: add eax, eax
    *(bytes<0>*)<sym> = t922;

    // 0x140ef1b05: sub ecx, eax
    *(bytes<0>*)<sym> = t923;

    // 0x140ef1b07: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t924;
    *(uint8_t*)0x7fff001fee2a = t925;
    *(uint8_t*)0x7fff001fee29 = t926;
    *(uint32_t*)0x7fff001fee28 = v6185;

    // 0x140ef1b11: and eax, edi
    *(bytes<0>*)<sym> = t927;

    // 0x140ef1b1e: shr r12d, 0x10
    *(bytes<0>*)<sym> = t928;

    // 0x140ef1b25: and ebx, r14d
    *(bytes<0>*)<sym> = t929;

    // 0x140ef1b28: imul ebx, eax
    *(bytes<0>*)<sym> = t930;

    // 0x140ef1b2e: movzx esi, ch
    *(bytes<0>*)<sym> = t931;
    *(bytes<0>*)<sym> = t932;

    // 0x140ef1b31: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = t933;
    *(uint8_t*)0x7fff001fed2a = t934;
    *(uint8_t*)0x7fff001fed29 = t931;
    *(uint8_t*)0x7fff001fed28 = t935;
    *(uint32_t*)0x7fff001fed28 = v6155;

    // 0x140ef1b37: imul eax, esi
    *(bytes<0>*)<sym> = t936;

    // 0x140ef1b3d: mov dword ptr [rbp - 0x104], esi
    *(uint8_t*)0x7fff001fed2f = t937;
    *(uint8_t*)0x7fff001fed2e = t938;
    *(uint8_t*)0x7fff001fed2d = t939;
    *(uint8_t*)0x7fff001fed2c = v6244;
    *(uint32_t*)0x7fff001fed2c = v6245;

    // 0x140ef1b43: movzx edx, ah
    *(bytes<0>*)<sym> = t940;
    *(bytes<0>*)<sym> = t941;

    // 0x140ef1b4a: and eax, r14d
    *(bytes<0>*)<sym> = t942;

    // 0x140ef1b53: movzx ecx, ah
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t943;

    // 0x140ef1b58: imul eax, r10d
    *(bytes<0>*)<sym> = t944;

    // 0x140ef1b5f: mov dword ptr [rbp - 0x10c], r10d
    *(uint8_t*)0x7fff001fed27 = t945;
    *(uint8_t*)0x7fff001fed26 = t946;
    *(uint8_t*)0x7fff001fed25 = t947;
    *(uint8_t*)0x7fff001fed24 = t948;
    *(uint32_t*)0x7fff001fed24 = v6277;

    // 0x140ef1b66: movzx edi, ah
    *(bytes<0>*)<sym> = t949;
    *(bytes<0>*)<sym> = t950;

    // 0x140ef1b6e: imul eax, r15d
    *(bytes<0>*)<sym> = t951;

    // 0x140ef1b72: add ebx, eax
    *(bytes<0>*)<sym> = t952;

    // 0x140ef1b74: add edx, ebx
    *(bytes<0>*)<sym> = t953;

    // 0x140ef1b7b: and r9d, eax
    *(bytes<0>*)<sym> = t954;

    // 0x140ef1b7e: mov dword ptr [rbp - 0x100], r9d
    *(uint8_t*)0x7fff001fed33 = t955;
    *(uint8_t*)0x7fff001fed32 = t956;
    *(uint8_t*)0x7fff001fed31 = t957;
    *(uint8_t*)0x7fff001fed30 = t958;
    *(uint32_t*)0x7fff001fed30 = v6342;

    // 0x140ef1b8b: and r15d, eax
    *(bytes<0>*)<sym> = t959;

    // 0x140ef1b8e: imul r8d, r14d
    *(bytes<0>*)<sym> = t960;

    // 0x140ef1b92: shl esi, 8
    *(bytes<0>*)<sym> = t961;

    // 0x140ef1b95: shl r10d, 8
    *(bytes<0>*)<sym> = t962;

    // 0x140ef1ba0: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = t963;
    *(uint8_t*)0x7fff001fedda = t964;
    *(uint8_t*)0x7fff001fedd9 = t965;
    *(uint32_t*)0x7fff001fedd8 = t966;

    // 0x140ef1ba3: imul r12d, ecx
    *(bytes<0>*)<sym> = t967;

    // 0x140ef1ba7: add esi, r10d
    *(bytes<0>*)<sym> = t968;

    // 0x140ef1bae: and eax, ebx
    *(bytes<0>*)<sym> = t969;

    // 0x140ef1bb0: add eax, eax
    *(bytes<0>*)<sym> = t970;

    // 0x140ef1bb5: sub r9d, eax
    *(bytes<0>*)<sym> = t971;

    // 0x140ef1bc0: shr eax, 0x10
    *(bytes<0>*)<sym> = t972;

    // 0x140ef1bc3: lea eax, [rax + r13*2]
    *(bytes<0>*)<sym> = t973;

    // 0x140ef1bca: shr r11d, 0x10
    *(bytes<0>*)<sym> = t974;

    // 0x140ef1bce: and r11d, eax
    *(bytes<0>*)<sym> = t975;

    // 0x140ef1bdb: shr eax, 0x18
    *(bytes<0>*)<sym> = t976;

    // 0x140ef1bde: imul eax, edi
    *(bytes<0>*)<sym> = t977;

    // 0x140ef1be4: shr edi, 0x10
    *(bytes<0>*)<sym> = t978;

    // 0x140ef1be7: shr r8d, 0x11
    *(bytes<0>*)<sym> = t979;

    // 0x140ef1bf1: cmp ecx, r15d
    *(bytes<0>*)<sym> = t980;

    // 0x140ef1bf9: cmp ecx, ebx
    *(bytes<0>*)<sym> = t981;

    // 0x140ef1bff: sub r8d, r11d
    *(bytes<0>*)<sym> = t982;

    // 0x140ef1c02: lea ebx, [rdi + r8*2]
    *(bytes<0>*)<sym> = t983;

    // 0x140ef1c0d: and edx, ecx
    *(bytes<0>*)<sym> = t984;

    // 0x140ef1c0f: imul edx, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t985;

    // 0x140ef1c1e: and edi, ecx
    *(bytes<0>*)<sym> = t986;

    // 0x140ef1c20: shr edi, 7
    *(bytes<0>*)<sym> = t987;

    // 0x140ef1c23: imul edi, r14d
    *(bytes<0>*)<sym> = t988;

    // 0x140ef1c27: add eax, r12d
    *(bytes<0>*)<sym> = t989;

    // 0x140ef1c30: imul ecx, ebx
    *(bytes<0>*)<sym> = t990;

    // 0x140ef1c33: add eax, ecx
    *(bytes<0>*)<sym> = t991;

    // 0x140ef1c35: add eax, edi
    *(bytes<0>*)<sym> = t992;

    // 0x140ef1c37: shl eax, 8
    *(bytes<0>*)<sym> = t993;

    // 0x140ef1c3a: cmp si, r10w
    *(bytes<0>*)<sym> = t994;

    // 0x140ef1c3e: mov ecx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t966;

    // 0x140ef1c45: add ecx, edx
    *(bytes<0>*)<sym> = t995;

    // 0x140ef1c47: add ecx, eax
    *(bytes<0>*)<sym> = t996;

    // 0x140ef1c4b: shl eax, 0x10
    *(bytes<0>*)<sym> = t997;

    // 0x140ef1c53: and esi, edi
    *(bytes<0>*)<sym> = t998;

    // 0x140ef1c55: or esi, eax
    *(bytes<0>*)<sym> = t999;

    // 0x140ef1c59: and ecx, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x140ef1c5b: add r9d, esi
    *(bytes<0>*)<sym> = t1001;

    // 0x140ef1c60: add esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1002;

    // 0x140ef1c63: and edx, edi
    *(bytes<0>*)<sym> = t1003;

    // 0x140ef1c6b: and eax, r10d
    *(bytes<0>*)<sym> = t1004;

    // 0x140ef1c71: and ebx, r10d
    *(bytes<0>*)<sym> = t1005;

    // 0x140ef1c80: shr edx, 1
    *(bytes<0>*)<sym> = t1006;

    // 0x140ef1c82: and esi, r10d
    *(bytes<0>*)<sym> = t1007;

    // 0x140ef1c85: cmp esi, ebx
    *(bytes<0>*)<sym> = t1008;

    // 0x140ef1c8b: cmp esi, eax
    *(bytes<0>*)<sym> = t1009;

    // 0x140ef1c91: sub edx, ecx
    *(bytes<0>*)<sym> = t1010;

    // 0x140ef1c95: shl esi, 0x11
    *(bytes<0>*)<sym> = t1011;

    // 0x140ef1c98: or esi, ebx
    *(bytes<0>*)<sym> = t1012;

    // 0x140ef1c9a: mov ecx, edi
    *(bytes<0>*)<sym> = t1013;

    // 0x140ef1c9c: shr esi, cl
    *(bytes<0>*)<sym> = t1014;

    // 0x140ef1c9e: lea eax, [rsi + r9]
    *(bytes<0>*)<sym> = t1015;

    // 0x140ef1ca2: and r9d, esi
    *(bytes<0>*)<sym> = t1016;

    // 0x140ef1ca5: add r9d, r9d
    *(bytes<0>*)<sym> = t1017;

    // 0x140ef1caa: sub eax, r9d
    *(bytes<0>*)<sym> = t1018;

    // 0x140ef1caf: shr ecx, 0x10
    *(bytes<0>*)<sym> = t1019;

    // 0x140ef1cb2: lea r8d, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t1020;

    // 0x140ef1cb8: shr esi, 0x10
    *(bytes<0>*)<sym> = t1021;

    // 0x140ef1cbb: and esi, r8d
    *(bytes<0>*)<sym> = t1022;

    // 0x140ef1cbe: and edi, r10d
    *(bytes<0>*)<sym> = t1023;

    // 0x140ef1cc1: shr ecx, 0x11
    *(bytes<0>*)<sym> = t1024;

    // 0x140ef1cc4: and eax, r10d
    *(bytes<0>*)<sym> = t1025;

    // 0x140ef1cc7: cmp edi, eax
    *(bytes<0>*)<sym> = t1026;

    // 0x140ef1ccd: cmp edi, ebx
    *(bytes<0>*)<sym> = t1027;

    // 0x140ef1cd2: sub ecx, esi
    *(bytes<0>*)<sym> = t1028;

    // 0x140ef1cd4: shl ecx, 0x11
    *(bytes<0>*)<sym> = t1029;

    // 0x140ef1cd7: or eax, ecx
    *(bytes<0>*)<sym> = t1030;

    // 0x140ef1cd9: shr ecx, 0x12
    *(bytes<0>*)<sym> = t1031;

    // 0x140ef1d0c: mov eax, esi
    *(bytes<0>*)<sym> = t1032;

    // 0x140ef1d0e: and eax, r10d
    *(bytes<0>*)<sym> = t1033;

    // 0x140ef1d18: lea ecx, [rdx - 0x15f9029f]
    *(bytes<0>*)<sym> = t1034;

    // 0x140ef1d1e: add edx, esi
    *(bytes<0>*)<sym> = t1035;

    // 0x140ef1d20: add edx, 0xea06fd61
    *(bytes<0>*)<sym> = t1036;

    // 0x140ef1d29: and r9d, r10d
    *(bytes<0>*)<sym> = t1037;

    // 0x140ef1d2c: shr ecx, 0x11
    *(bytes<0>*)<sym> = t1038;

    // 0x140ef1d33: cmp r9d, eax
    *(bytes<0>*)<sym> = t1039;

    // 0x140ef1d39: movzx r15d, si
    *(bytes<0>*)<sym> = t1040;
    *(bytes<0>*)<sym> = t1041;

    // 0x140ef1d40: shl r10d, 0x11
    *(bytes<0>*)<sym> = t1042;

    // 0x140ef1d44: or r10d, r9d
    *(bytes<0>*)<sym> = t1043;

    // 0x140ef1d4d: mov ecx, eax
    *(bytes<0>*)<sym> = t1044;

    // 0x140ef1d54: shr r10d, cl
    *(bytes<0>*)<sym> = t1045;

    // 0x140ef1d57: mov ecx, eax
    *(bytes<0>*)<sym> = t1044;

    // 0x140ef1d5c: shl eax, cl
    *(bytes<0>*)<sym> = t1046;

    // 0x140ef1d67: and ebx, esi
    *(bytes<0>*)<sym> = t1047;

    // 0x140ef1d69: movzx eax, dh
    *(bytes<0>*)<sym> = t1048;
    *(bytes<0>*)<sym> = t1049;

    // 0x140ef1d6c: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t1050;
    *(uint8_t*)0x7fff001fee2a = t1051;
    *(uint8_t*)0x7fff001fee29 = t1048;
    *(uint32_t*)0x7fff001fee28 = v7119;

    // 0x140ef1d74: imul ecx, ebx
    *(bytes<0>*)<sym> = t1052;

    // 0x140ef1d77: movzx eax, ch
    *(bytes<0>*)<sym> = t1053;
    *(bytes<0>*)<sym> = t1054;

    // 0x140ef1d7a: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t1055;
    *(uint8_t*)0x7fff001fee1a = t1056;
    *(uint8_t*)0x7fff001fee19 = t1057;
    *(uint32_t*)0x7fff001fee18 = v7267;

    // 0x140ef1d7f: and eax, esi
    *(bytes<0>*)<sym> = t1058;

    // 0x140ef1d86: shr r8d, 0x10
    *(bytes<0>*)<sym> = t1059;

    // 0x140ef1d8d: and r12d, esi
    *(bytes<0>*)<sym> = t1060;

    // 0x140ef1d90: imul r12d, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x140ef1d97: movzx edi, dh
    *(bytes<0>*)<sym> = t1062;
    *(bytes<0>*)<sym> = t1063;

    // 0x140ef1d9a: imul eax, edi
    *(bytes<0>*)<sym> = t1064;

    // 0x140ef1d9d: movzx esi, ah
    *(bytes<0>*)<sym> = t1065;
    *(bytes<0>*)<sym> = t1066;

    // 0x140ef1da6: imul eax, edi
    *(bytes<0>*)<sym> = t1067;

    // 0x140ef1da9: add eax, r12d
    *(bytes<0>*)<sym> = t1068;

    // 0x140ef1dac: add esi, eax
    *(bytes<0>*)<sym> = t1069;

    // 0x140ef1dae: imul r14d, ebx
    *(bytes<0>*)<sym> = t1070;

    // 0x140ef1db2: shl ecx, 8
    *(bytes<0>*)<sym> = t1071;

    // 0x140ef1db5: shl r11d, 8
    *(bytes<0>*)<sym> = t1072;

    // 0x140ef1dc1: shr r9d, 0x10
    *(bytes<0>*)<sym> = t1073;

    // 0x140ef1dc5: lea eax, [r9 + r15*2]
    *(bytes<0>*)<sym> = t1074;

    // 0x140ef1dc9: shr r15d, 7
    *(bytes<0>*)<sym> = t1075;

    // 0x140ef1dcd: imul r15d, edx
    *(bytes<0>*)<sym> = t1076;

    // 0x140ef1dd1: shr edx, 0x18
    *(bytes<0>*)<sym> = t1077;

    // 0x140ef1dd4: imul edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1078;

    // 0x140ef1dd8: imul r8d, r13d
    *(bytes<0>*)<sym> = t1079;

    // 0x140ef1ddc: add r8d, edx
    *(bytes<0>*)<sym> = t1080;

    // 0x140ef1de4: and edx, eax
    *(bytes<0>*)<sym> = t1081;

    // 0x140ef1de6: imul edx, ebx
    *(bytes<0>*)<sym> = t1082;

    // 0x140ef1de9: imul eax, edi
    *(bytes<0>*)<sym> = t1083;

    // 0x140ef1dec: add eax, r8d
    *(bytes<0>*)<sym> = t1084;

    // 0x140ef1def: add r15d, eax
    *(bytes<0>*)<sym> = t1085;

    // 0x140ef1df2: add ecx, r11d
    *(bytes<0>*)<sym> = t1086;

    // 0x140ef1df5: shl r15d, 8
    *(bytes<0>*)<sym> = t1087;

    // 0x140ef1df9: cmp cx, r11w
    *(bytes<0>*)<sym> = t1088;

    // 0x140ef1e00: add edx, r15d
    *(bytes<0>*)<sym> = t1089;

    // 0x140ef1e05: shl edx, 0x10
    *(bytes<0>*)<sym> = t1090;

    // 0x140ef1e0e: and ecx, r8d
    *(bytes<0>*)<sym> = t1091;

    // 0x140ef1e11: or ecx, edx
    *(bytes<0>*)<sym> = t1092;

    // 0x140ef1e17: lea esi, [r10 + rdi]
    *(bytes<0>*)<sym> = t1093;

    // 0x140ef1e1b: add esi, ecx
    *(bytes<0>*)<sym> = t1094;

    // 0x140ef1e1f: and edx, r10d
    *(bytes<0>*)<sym> = t1095;

    // 0x140ef1e22: sub esi, edx
    *(bytes<0>*)<sym> = t1096;

    // 0x140ef1e24: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t1097;
    *(uint8_t*)0x7fff001fee2a = t1098;
    *(uint8_t*)0x7fff001fee29 = t1099;
    *(uint32_t*)0x7fff001fee28 = v7544;

    // 0x140ef1e27: add ecx, r10d
    *(bytes<0>*)<sym> = t1100;

    // 0x140ef1e2c: sub ecx, edx
    *(bytes<0>*)<sym> = t1101;

    // 0x140ef1e2e: and eax, r8d
    *(bytes<0>*)<sym> = t1102;

    // 0x140ef1e34: and ecx, edi
    *(bytes<0>*)<sym> = t1103;

    // 0x140ef1e36: add ecx, ecx
    *(bytes<0>*)<sym> = t1104;

    // 0x140ef1e3a: sub esi, ecx
    *(bytes<0>*)<sym> = t1105;

    // 0x140ef1e41: and dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t1106;
    *(uint8_t*)0x7fff001fee2a = t1107;
    *(uint8_t*)0x7fff001fee29 = t1108;
    *(uint32_t*)0x7fff001fee28 = t1109;

    // 0x140ef1e44: and edi, ecx
    *(bytes<0>*)<sym> = t1110;

    // 0x140ef1e46: and ebx, ecx
    *(bytes<0>*)<sym> = t1111;

    // 0x140ef1e48: and r8d, ecx
    *(bytes<0>*)<sym> = t1112;

    // 0x140ef1e58: shr r14d, 0x11
    *(bytes<0>*)<sym> = t1113;

    // 0x140ef1e62: cmp ecx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef1e74: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef1e7c: shr r10d, 0x11
    *(bytes<0>*)<sym> = t1114;

    // 0x140ef1e80: shr eax, 1
    *(bytes<0>*)<sym> = t1115;

    // 0x140ef1e84: and edx, r10d
    *(bytes<0>*)<sym> = t1116;

    // 0x140ef1e89: cmp r8d, ebx
    *(bytes<0>*)<sym> = t1117;

    // 0x140ef1e8f: add eax, r10d
    *(bytes<0>*)<sym> = t1118;

    // 0x140ef1e92: sub eax, edx
    *(bytes<0>*)<sym> = t1119;

    // 0x140ef1e9a: shr edx, 0x10
    *(bytes<0>*)<sym> = t1120;

    // 0x140ef1e9d: shr r8d, 0x10
    *(bytes<0>*)<sym> = t1121;

    // 0x140ef1ea1: cmp ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1122;

    // 0x140ef1ea8: mov r9d, eax
    *(bytes<0>*)<sym> = t1123;

    // 0x140ef1eab: sub r9d, ecx
    *(bytes<0>*)<sym> = t1124;

    // 0x140ef1eae: lea ebx, [r8 + r9*2]
    *(bytes<0>*)<sym> = t1125;

    // 0x140ef1eb2: lea edx, [rdx + r14*2]
    *(bytes<0>*)<sym> = t1126;

    // 0x140ef1eb6: and ebx, edx
    *(bytes<0>*)<sym> = t1127;

    // 0x140ef1eb8: and esi, r11d
    *(bytes<0>*)<sym> = t1128;

    // 0x140ef1ebb: cmp edi, esi
    *(bytes<0>*)<sym> = t1129;

    // 0x140ef1ec1: cmp edi, r10d
    *(bytes<0>*)<sym> = t1130;

    // 0x140ef1ec8: sub eax, ecx
    *(bytes<0>*)<sym> = t1131;

    // 0x140ef1eca: sub eax, ebx
    *(bytes<0>*)<sym> = t1132;

    // 0x140ef1ecc: shl eax, 0x11
    *(bytes<0>*)<sym> = t1133;

    // 0x140ef1ecf: or eax, esi
    *(bytes<0>*)<sym> = t1134;

    // 0x140ef1edf: mov dword ptr [rcx + rdx], eax
    *(uint8_t*)0x7fff001fec63 = t1135;
    *(uint8_t*)0x7fff001fec62 = t1136;
    *(uint8_t*)0x7fff001fec61 = t1137;
    *(uint8_t*)0x7fff001fec60 = t1138;
    *(uint32_t*)0x7fff001fec60 = v7925;

    // 0x140ef1f19: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1139;
    *(uint8_t*)0x7fff001fed6e = t1140;
    *(uint8_t*)0x7fff001fed6d = t1141;
    *(uint8_t*)0x7fff001fed6c = t1142;
    *(uint8_t*)0x7fff001fed6b = t1143;
    *(uint8_t*)0x7fff001fed6a = t1144;
    *(uint8_t*)0x7fff001fed69 = t1145;
    *(uint64_t*)0x7fff001fed68 = v7983;

    // 0x140ef1f2f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t1146;
    *(uint8_t*)0x7fff001fed46 = t1147;
    *(uint8_t*)0x7fff001fed45 = t1148;
    *(uint8_t*)0x7fff001fed44 = t1149;
    *(uint8_t*)0x7fff001fed43 = t1150;
    *(uint8_t*)0x7fff001fed42 = t1151;
    *(uint8_t*)0x7fff001fed41 = t1152;
    *(uint64_t*)0x7fff001fed40 = v8012;

    // 0x140ef1f36: movzx eax, byte ptr [rdx + rax]
    *(bytes<0>*)<sym> = t1153;

    // 0x140ef1f41: lea edx, [rax + 0x1c]
    *(bytes<0>*)<sym> = t1154;

    // 0x140ef1f54: cmp dl, bl
    *(bytes<0>*)<sym> = t1155;

    // 0x140ef1f59: cmp bl, 0x1c
    *(bytes<0>*)<sym> = t1156;

    // 0x140ef2002: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x44;
    *(uint8_t*)0x7fff001fed7d = 0xc7;
    *(uint8_t*)0x7fff001fed7c = 0xba;
    *(uint8_t*)0x7fff001fed7b = 0x1e;
    *(uint8_t*)0x7fff001fed7a = 0x52;
    *(uint8_t*)0x7fff001fed79 = 0x71;
    *(uint64_t*)0x7fff001fed78 = v8294;

    // 0x140ef206f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8404;

    // 0x140ef2080: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8437;

    // 0x140ef2091: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v8454;

    // 0x140ef20d6: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef20e0: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2106: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2118: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2162: cmp qword ptr [rbp - 0x10], rdx
    *(bytes<0>*)<sym> = v8404;

    // 0x140ef216a: cmp rcx, rdx
    *(bytes<0>*)<sym> = v8472;

    // 0x140ef218e: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef219c: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef21cb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x49;
    *(uint8_t*)0x7fff001fedd6 = 0x42;
    *(uint8_t*)0x7fff001fedd5 = 0xc9;
    *(uint8_t*)0x7fff001fedd4 = 0xeb;
    *(uint8_t*)0x7fff001fedd3 = 0xb2;
    *(uint8_t*)0x7fff001fedd2 = 0xaf;
    *(uint8_t*)0x7fff001fedd1 = 0x30;
    *(uint64_t*)0x7fff001fedd0 = v8971;

    // 0x140ef21ff: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x14;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v9037;

    // 0x140ef22f3: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v9308;

    // 0x140ef230b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xfb;
    *(uint8_t*)0x7fff001fed86 = 0x4e;
    *(uint8_t*)0x7fff001fed85 = 0x95;
    *(uint8_t*)0x7fff001fed84 = 0x2e;
    *(uint8_t*)0x7fff001fed83 = 0x6e;
    *(uint8_t*)0x7fff001fed82 = 0xf5;
    *(uint8_t*)0x7fff001fed81 = 0xf8;
    *(uint64_t*)0x7fff001fed80 = v9331;

    // 0x140ef2367: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe097a125ac66b39e;

    // 0x140ef2377: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9457;

    // 0x140ef23b0: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9535;

    // 0x140ef23c4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9556;

    // 0x140ef2455: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9728;

    // 0x140ef2472: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9773;

    // 0x140ef24bc: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9862;

    // 0x140ef2507: cmp rbx, rax
    *(bytes<0>*)<sym> = t1157;

    // 0x140ef250e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9968;

    // 0x140ef2525: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9987;

    // 0x140ef2558: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t1158;
    *(uint8_t*)0x7fff001fed96 = t1159;
    *(uint8_t*)0x7fff001fed95 = t1160;
    *(uint8_t*)0x7fff001fed94 = t1161;
    *(uint8_t*)0x7fff001fed93 = t1162;
    *(uint8_t*)0x7fff001fed92 = t1163;
    *(uint8_t*)0x7fff001fed91 = t1164;
    *(uint64_t*)0x7fff001fed90 = v10058;

    // 0x140ef268c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10410;

    // 0x140ef26d4: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t1165;
    *(uint8_t*)0x7fff001fedde = t1166;
    *(uint8_t*)0x7fff001feddd = t1167;
    *(uint8_t*)0x7fff001feddc = t1168;
    *(uint8_t*)0x7fff001feddb = t1169;
    *(uint8_t*)0x7fff001fedda = t1170;
    *(uint8_t*)0x7fff001fedd9 = t1171;
    *(uint64_t*)0x7fff001fedd8 = v10498;

    // 0x140ef2719: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10445;

    // 0x140ef2732: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x94;
    *(uint8_t*)0x7fff001fee2e = 0xda;
    *(uint8_t*)0x7fff001fee2d = 0x7d;
    *(uint8_t*)0x7fff001fee2c = 0x1d;
    *(uint8_t*)0x7fff001fee2b = 0x4c;
    *(uint8_t*)0x7fff001fee2a = 0x7b;
    *(uint8_t*)0x7fff001fee29 = 0xc4;
    *(uint64_t*)0x7fff001fee28 = v10653;

    // 0x140ef275c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10690;

    // 0x140ef27d8: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10882;

    // 0x140ef2855: and edi, 0x68fb8
    *(bytes<0>*)<sym> = t1172;

    // 0x140ef2860: cmp r14, rdx
    *(bytes<0>*)<sym> = t1173;

    // 0x140ef2866: or ebx, edi
    *(bytes<0>*)<sym> = t1174;

    // 0x140ef2868: cmp rdx, rsi
    *(bytes<0>*)<sym> = t1175;

    // 0x140ef286b: adc ecx, 0
    *(bytes<0>*)<sym> = t1176;

    // 0x140ef286e: sub ecx, ebx
    *(bytes<0>*)<sym> = t1177;

    // 0x140ef2870: add ecx, 0x347dc
    *(bytes<0>*)<sym> = t1178;

    // 0x140ef28c5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t1179;
    *(uint8_t*)0x7fff001feda6 = t1180;
    *(uint8_t*)0x7fff001feda5 = t1181;
    *(uint8_t*)0x7fff001feda4 = t1182;
    *(uint8_t*)0x7fff001feda3 = t1183;
    *(uint8_t*)0x7fff001feda2 = t1184;
    *(uint8_t*)0x7fff001feda1 = t1185;
    *(uint64_t*)0x7fff001feda0 = v11222;

    // 0x140ef2912: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11220;

    // 0x140ef2919: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11341;

    // 0x140ef2924: mov edx, eax
    *(bytes<0>*)<sym> = t1186;

    // 0x140ef294f: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11408;

    // 0x140ef2962: movzx edx, dl
    *(bytes<0>*)<sym> = t1187;
    *(bytes<0>*)<sym> = t1188;

    // 0x140ef2965: movzx eax, al
    *(bytes<0>*)<sym> = t1189;
    *(bytes<0>*)<sym> = t1190;

    // 0x140ef2968: and eax, edx
    *(bytes<0>*)<sym> = t1191;

    // 0x140ef2995: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t1192;
    *(uint8_t*)0x7fff001fedae = t1193;
    *(uint8_t*)0x7fff001fedad = t1194;
    *(uint8_t*)0x7fff001fedac = t1195;
    *(uint8_t*)0x7fff001fedab = t1196;
    *(uint8_t*)0x7fff001fedaa = t1197;
    *(uint8_t*)0x7fff001feda9 = t1198;
    *(uint64_t*)0x7fff001feda8 = v11507;

    // 0x140ef29ac: or eax, r14d
    *(bytes<0>*)<sym> = t1199;

    // 0x140ef29af: lea ecx, [rdi + r14]
    *(bytes<0>*)<sym> = t1199;

    // 0x140ef29bc: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1200;
    *(uint8_t*)0x7fff001fed56 = t1201;
    *(uint8_t*)0x7fff001fed55 = t1202;
    *(uint8_t*)0x7fff001fed54 = t1203;
    *(uint8_t*)0x7fff001fed53 = t1204;
    *(uint8_t*)0x7fff001fed52 = t1205;
    *(uint8_t*)0x7fff001fed51 = t1206;
    *(uint64_t*)0x7fff001fed50 = v11553;

    // 0x140ef29ce: and r9d, r15d
    *(bytes<0>*)<sym> = t1207;

    // 0x140ef29e8: lea r8d, [rdx + rsi]
    *(bytes<0>*)<sym> = t1208;

    // 0x140ef29ec: or edx, esi
    *(bytes<0>*)<sym> = t1208;

    // 0x140ef29f0: cmp eax, r9d
    *(bytes<0>*)<sym> = t1209;

    // 0x140ef29f8: cmp ecx, r9d
    *(bytes<0>*)<sym> = t1209;

    // 0x140ef29fe: add r8d, ebx
    *(bytes<0>*)<sym> = t1210;

    // 0x140ef2a04: sub r8d, edx
    *(bytes<0>*)<sym> = t1211;

    // 0x140ef2a07: sub r8d, eax
    *(bytes<0>*)<sym> = t1212;

    // 0x140ef2a14: and r9d, r15d
    *(bytes<0>*)<sym> = t1213;

    // 0x140ef2a17: and r10d, r15d
    *(bytes<0>*)<sym> = t1214;

    // 0x140ef2a28: cmp r11d, r9d
    *(bytes<0>*)<sym> = t1215;

    // 0x140ef2a2f: add esi, ebx
    *(bytes<0>*)<sym> = t1216;

    // 0x140ef2a31: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t1217;

    // 0x140ef2a41: cmp r10d, r9d
    *(bytes<0>*)<sym> = t1218;

    // 0x140ef2a48: add edx, eax
    *(bytes<0>*)<sym> = t1219;

    // 0x140ef2a4a: neg edx
    *(bytes<0>*)<sym> = t1220;

    // 0x140ef2a4c: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t1221;

    // 0x140ef2a66: movzx eax, dil
    *(bytes<0>*)<sym> = t1222;
    *(bytes<0>*)<sym> = t1223;

    // 0x140ef2bc8: mov r9d, esi
    *(bytes<0>*)<sym> = t1224;

    // 0x140ef2bcb: and r9d, r15d
    *(bytes<0>*)<sym> = t1225;

    // 0x140ef2bce: mov r12d, esi
    *(bytes<0>*)<sym> = t1224;

    // 0x140ef2bdf: and r12d, r15d
    *(bytes<0>*)<sym> = t1226;

    // 0x140ef2bec: mov esi, r8d
    *(bytes<0>*)<sym> = t1227;

    // 0x140ef2bef: and esi, r15d
    *(bytes<0>*)<sym> = t1228;

    // 0x140ef2bfb: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2c06: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2c21: mov byte ptr [r11 + r9], r13b
    *(uint8_t*)0x7fff001fec60 = t1229;
    *(uint8_t*)0x7fff001fec60 = t1229;

    // 0x140ef2c2d: add r8d, r9d
    *(bytes<0>*)<sym> = t1227;

    // 0x140ef2c30: and r15d, r8d
    *(bytes<0>*)<sym> = t1230;

    // 0x140ef2c44: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2c58: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2c77: mov qword ptr [rdi + r8], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12508;

    // 0x140ef2c7b: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ef2ca0: movzx ecx, cl
    *(bytes<0>*)<sym> = t1231;
    *(bytes<0>*)<sym> = t1232;

    // 0x140ef2da5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xdc;
    *(uint8_t*)0x7fff001fedf6 = 0x8c;
    *(uint8_t*)0x7fff001fedf5 = 0x46;
    *(uint8_t*)0x7fff001fedf4 = 0x7d;
    *(uint8_t*)0x7fff001fedf3 = 0xdf;
    *(uint8_t*)0x7fff001fedf2 = 0x99;
    *(uint8_t*)0x7fff001fedf1 = 0xab;
    *(uint64_t*)0x7fff001fedf0 = v12870;

    // 0x140ef2db0: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0xdc;
    *(uint8_t*)0x7fff001fee46 = 0x8c;
    *(uint8_t*)0x7fff001fee45 = 0x46;
    *(uint8_t*)0x7fff001fee44 = 0x7d;
    *(uint8_t*)0x7fff001fee43 = 0xdf;
    *(uint8_t*)0x7fff001fee42 = 0x99;
    *(uint8_t*)0x7fff001fee41 = 0xab;
    *(uint64_t*)0x7fff001fee40 = v12870;

    // 0x140ef2dbb: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12896;

    // 0x140ef2dc7: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1233;
    *(uint8_t*)0x7fff001fee76 = t1234;
    *(uint8_t*)0x7fff001fee75 = t1235;
    *(uint8_t*)0x7fff001fee74 = t1236;
    *(uint8_t*)0x7fff001fee73 = t1237;
    *(uint8_t*)0x7fff001fee72 = t1238;
    *(uint8_t*)0x7fff001fee71 = t1239;
    *(uint64_t*)0x7fff001fee70 = v12909;

    // 0x140ef2dd3: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v12922;

    // 0x140ef2ddf: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t1240;
    *(uint8_t*)0x7fff001fee96 = t1241;
    *(uint8_t*)0x7fff001fee95 = t1242;
    *(uint8_t*)0x7fff001fee94 = t1243;
    *(uint8_t*)0x7fff001fee93 = t1244;
    *(uint8_t*)0x7fff001fee92 = t1245;
    *(uint8_t*)0x7fff001fee91 = t1246;
    *(uint64_t*)0x7fff001fee90 = v12935;

    // 0x140ef2deb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t1247;
    *(uint8_t*)0x7fff001feece = t1248;
    *(uint8_t*)0x7fff001feecd = t1249;
    *(uint8_t*)0x7fff001feecc = t1250;
    *(uint8_t*)0x7fff001feecb = t1251;
    *(uint8_t*)0x7fff001feeca = t1252;
    *(uint8_t*)0x7fff001feec9 = t1253;
    *(uint64_t*)0x7fff001feec8 = v12948;

    // 0x140ef2df3: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t1254;
    *(uint8_t*)0x7fff001fef2e = t1255;
    *(uint8_t*)0x7fff001fef2d = t1256;
    *(uint8_t*)0x7fff001fef2c = t1257;
    *(uint8_t*)0x7fff001fef2b = t1258;
    *(uint8_t*)0x7fff001fef2a = t1259;
    *(uint8_t*)0x7fff001fef29 = t1260;
    *(uint64_t*)0x7fff001fef28 = v12029;

    // 0x140ef2dfb: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12272;

    // 0x140ef2e6d: add esi, r14d
    *(bytes<0>*)<sym> = t1261;

    // 0x140ef2e70: add esi, 0x6ab3053c
    *(bytes<0>*)<sym> = t1262;

    // 0x140ef2f17: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t1263;
    *(uint8_t*)0x7fff001fef3e = t1264;
    *(uint8_t*)0x7fff001fef3d = t1265;
    *(uint8_t*)0x7fff001fef3c = t1266;
    *(uint8_t*)0x7fff001fef3b = t1267;
    *(uint8_t*)0x7fff001fef3a = t1268;
    *(uint8_t*)0x7fff001fef39 = t1269;
    *(uint64_t*)0x7fff001fef38 = v13300;

    // 0x140ef2f5f: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t1270;
    *(uint8_t*)0x7fff001fef9e = t1271;
    *(uint8_t*)0x7fff001fef9d = t1272;
    *(uint8_t*)0x7fff001fef9c = t1273;
    *(uint8_t*)0x7fff001fef9b = t1274;
    *(uint8_t*)0x7fff001fef9a = t1275;
    *(uint8_t*)0x7fff001fef99 = t1276;
    *(uint64_t*)0x7fff001fef98 = v13369;

    // 0x140ef2f70: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13400;

    // 0x140ef2ff8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13541;

    // 0x140433f1a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x140433f1f;

    // 0x140433f27: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x3f;
    *(uint64_t*)0x7fff001feff8 = 0x140433f2b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1277;
    *(uint8_t*)0x7fff001feff6 = t1278;
    *(uint8_t*)0x7fff001feff5 = t1279;
    *(uint8_t*)0x7fff001feff4 = t1280;
    *(uint8_t*)0x7fff001feff3 = t1281;
    *(uint8_t*)0x7fff001feff2 = t1282;
    *(uint8_t*)0x7fff001feff1 = t1283;
    *(uint64_t*)0x7fff001feff0 = v13786;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1284;
    *(uint8_t*)0x7fff001fefee = t1285;
    *(uint8_t*)0x7fff001fefed = t1286;
    *(uint8_t*)0x7fff001fefec = t1287;
    *(uint8_t*)0x7fff001fefeb = t1288;
    *(uint8_t*)0x7fff001fefea = t1289;
    *(uint8_t*)0x7fff001fefe9 = t1290;
    *(uint64_t*)0x7fff001fefe8 = v13794;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1291;
    *(uint8_t*)0x7fff001fefe6 = t1292;
    *(uint8_t*)0x7fff001fefe5 = t1293;
    *(uint8_t*)0x7fff001fefe4 = t1294;
    *(uint8_t*)0x7fff001fefe3 = t1295;
    *(uint8_t*)0x7fff001fefe2 = t1296;
    *(uint8_t*)0x7fff001fefe1 = t1297;
    *(uint64_t*)0x7fff001fefe0 = v13826;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1298;
    *(uint8_t*)0x7fff001fefde = t1299;
    *(uint8_t*)0x7fff001fefdd = t1300;
    *(uint8_t*)0x7fff001fefdc = t1301;
    *(uint8_t*)0x7fff001fefdb = t1302;
    *(uint8_t*)0x7fff001fefda = t1303;
    *(uint8_t*)0x7fff001fefd9 = t1304;
    *(uint64_t*)0x7fff001fefd8 = v13824;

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
    *(uint8_t*)0x0 = t1305;
    *(uint8_t*)0x0 = t1305;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1306;
    *(uint8_t*)0x0 = t1306;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1307;
    *(uint8_t*)0x0 = t1307;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1308;
    *(uint8_t*)0x0 = t1308;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1309;
    *(uint8_t*)0x0 = t1309;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1310;
    *(uint8_t*)0x0 = t1310;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1311;
    *(uint8_t*)0x0 = t1311;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1312;
    *(uint8_t*)0x0 = t1312;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1313;
    *(uint8_t*)0x0 = t1313;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1314;
    *(uint8_t*)0x0 = t1314;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1315;
    *(uint8_t*)0x0 = t1315;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1316;
    *(uint8_t*)0x0 = t1316;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1317;
    *(uint8_t*)0x0 = t1317;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1318;
    *(uint8_t*)0x0 = t1318;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1319;
    *(uint8_t*)0x0 = t1319;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1320;
    *(uint8_t*)0x0 = t1320;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1321;
    *(uint8_t*)0x0 = t1321;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1322;
    *(uint8_t*)0x0 = t1322;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1323;
    *(uint8_t*)0x0 = t1323;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1324;
    *(uint8_t*)0x0 = t1324;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1325;
    *(uint8_t*)0x0 = t1325;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1326;
    *(uint8_t*)0x0 = t1326;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1327;
    *(uint8_t*)0x0 = t1327;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1328;
    *(uint8_t*)0x0 = t1328;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1329;
    *(uint8_t*)0x0 = t1329;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1330;
    *(uint8_t*)0x0 = t1330;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1331;
    *(uint8_t*)0x0 = t1331;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1332;
    *(uint8_t*)0x0 = t1332;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1333;
    *(uint8_t*)0x0 = t1333;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1334;
    *(uint8_t*)0x0 = t1334;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1335;
    *(uint8_t*)0x0 = t1335;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1336;
    *(uint8_t*)0x0 = t1336;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1337;
    *(uint8_t*)0x0 = t1337;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1338;
    *(uint8_t*)0x0 = t1338;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1339;
    *(uint8_t*)0x0 = t1339;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1340;
    *(uint8_t*)0x0 = t1340;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1341;
    *(uint8_t*)0x0 = t1341;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1342;
    *(uint8_t*)0x0 = t1342;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1343;
    *(uint8_t*)0x0 = t1343;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1344;
    *(uint8_t*)0x0 = t1344;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1345;
    *(uint8_t*)0x0 = t1345;
```
