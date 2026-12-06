# Devirtualized pseudocode — chain bdll_1803daa3e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803daa3e` |
| seed | `0x2ce72cb018c99591` |
| insns_emulated | `4000` |
| expected_insns | `1473` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbda5239482e1cc38` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1415 |
| raw mem_writes | 6439 |
| stmts after lifting | 3092 |
| constant-only writes before fold | 1307 |
| constant-only writes after fold  | 1307 |
| byte-stores coalesced | 159 |
| stmts killed by DCE | 812 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x95ffcc5e4a7954d8
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xbda5239482e1cc3a
```

## CSE common sub-expressions

```
    t1 = (v3846 ^ v3842)
    t2 = (v3848 * v3842)
    t3 = (v3859 >> 0x3c)
    t4 = (v3868 >> 0x20)
    t5 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
    t6 = (v3877 ^ v3855)
    t7 = (v3895 * v3842)
    t8 = (v3908 ^ v3906)
    t9 = (v3910 * v3906)
   t10 = (v3921 >> 0x3c)
   t11 = (v3930 >> 0x20)
   t12 = (v3932 >> (zext<64>(extract<7:0>(v3923)) & 0x3f))
   t13 = (v3939 ^ v3917)
   t14 = (v3946 * v3906)
   t15 = (v3953 ^ v3902)
   t16 = (v3966 ^ v3964)
   t17 = (v3968 * v3964)
   t18 = (v3979 >> 0x3c)
   t19 = (v3988 >> 0x20)
   t20 = (v3990 >> (zext<64>(extract<7:0>(v3981)) & 0x3f))
   t21 = (v4004 ^ v3957)
   t22 = (v3997 ^ v3975)
   t23 = (v4013 * v3964)
   t24 = (v4020 ^ v3902)
   t25 = (v4031 ^ v4024)
   t26 = (v4033 | v4006)
   t27 = (v4049 ^ v4047)
   t28 = (v4051 * v4047)
   t29 = (v4062 >> 0x3c)
   t30 = (v4071 >> 0x20)
   t31 = (v4073 >> (zext<64>(extract<7:0>(v4064)) & 0x3f))
   t32 = (v4080 ^ v4058)
   t33 = (v4087 * v4047)
   t34 = (v4094 ^ v3902)
   t35 = (v4105 ^ v4098)
   t36 = (v4107 | v4040)
   t37 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4235)
   t39 = (v4245 ^ v4243)
   t40 = (v4247 * v4243)
   t41 = (v4258 >> 0x3c)
   t42 = (v4267 >> 0x20)
   t43 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t44 = (v4276 ^ v4254)
   t45 = (v4283 * v4243)
   t46 = (v4290 ^ v3902)
   t47 = (v4301 - v4141)
   t48 = (v4317 + v4309)
   t49 = (v4319 * v4236)
   t50 = (v4358 + v4366)
   t51 = (v3844 - v4178)
   t52 = (v4397 | v4116)
   t53 = (v4389 * v4399)
   t54 = (v4406 + v4178)
   t55 = (v4429 - v4231)
   t56 = (v4431 * v4399)
   t57 = (v4439 + v4231)
   t58 = (v4773 & 0xffffffffffffff00)
   t59 = (v4769 | v4775)
   t60 = (v4789 * v4782)
   t61 = (v4791 - v4795)
   t62 = (v4809 - v4795)
   t63 = (v4813 - v4805)
   t64 = (v4821 * v4236)
   t65 = (v4829 + v4805)
   t66 = (v4833 + v4795)
   t67 = (v4864 * v4399)
   t68 = (v4872 + v4862)
   t69 = (v4895 - v4897)
   t70 = (v4899 * v4399)
   t71 = (v4907 + v4897)
   t72 = (v4930 - v4932)
   t73 = (v4934 * v4399)
   t74 = (v4942 + v4932)
   t75 = zext<?>(v4965)
   t76 = -(v4966)
   t77 = (v4968 * v4399)
   t78 = (v4976 + v4966)
   t79 = (v4999 - v5001)
   t80 = (v5003 * v4399)
   t81 = (v5011 + v5001)
   t82 = (v5152 * v4236)
   t83 = (v5164 + v5160)
   t84 = (v5180 + v5172)
   t85 = (v5182 + v4732)
   t86 = zext<?>(v5437)
   t87 = (v5442 ^ v5440)
   t88 = (v5446 * v5440)
   t89 = (v5457 >> 0x3c)
   t90 = (v5466 >> 0x20)
   t91 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
   t92 = (v5475 ^ v5453)
   t93 = (v5491 ^ v5489)
   t94 = (v5495 * v5489)
   t95 = (v5506 >> 0x3c)
   t96 = (v5515 >> 0x20)
   t97 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
   t98 = (v5482 * v5440)
   t99 = (v5524 ^ v5502)
  t100 = (v5535 * v5489)
  t101 = (v5542 ^ v5531)
  t102 = (v5557 ^ v5555)
  t103 = (v5570 * v5555)
  t104 = (v5581 >> 0x3c)
  t105 = (v5590 >> 0x20)
  t106 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
  t107 = (v5606 ^ v5546)
  t108 = (v5599 ^ v5577)
  t109 = (v5628 * v5555)
  t110 = (v5635 ^ v5553)
  t111 = (v5657 ^ v5639)
  t112 = (v5659 | v5615)
  t113 = concat(0x0, ((v5697 == 1) ? 0x1 : 0x0))
  t114 = (v5705 ^ v5701)
  t115 = (v5707 * v5701)
  t116 = (v5718 >> 0x3c)
  t117 = (v5727 >> 0x20)
  t118 = (v5729 >> (zext<64>(extract<7:0>(v5720)) & 0x3f))
  t119 = (v5736 ^ v5714)
  t120 = (v5916 * v5701)
  t121 = (v5923 ^ v5553)
  t122 = (v5934 ^ v5927)
  t123 = concat(0x0, ((v5941 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5958)
  t125 = (v5429 * v5966)
  t126 = (v5997 + v5677)
  t127 = (v6041 >> 0x25)
  t128 = (v5989 * v6001)
  t129 = (v6103 + v5677)
  t130 = (v6496 ^ v6492)
  t131 = (v6498 * v6492)
  t132 = (v6509 >> 0x3c)
  t133 = (v6518 >> 0x20)
  t134 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
  t135 = (v6536 ^ v6534)
  t136 = (v6538 * v6534)
  t137 = (v6549 >> 0x3c)
  t138 = (v6558 >> 0x20)
  t139 = (v6560 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
  t140 = (v6527 ^ v6505)
  t141 = (v6574 * v6492)
  t142 = (v6567 ^ v6545)
  t143 = (v6585 * v6534)
  t144 = (v6581 ^ v6592)
  t145 = (v6603 ^ v6596)
  t146 = (v6614 ^ v6612)
  t147 = (v6616 * v6612)
  t148 = (v6627 >> 0x3c)
  t149 = (v6636 >> 0x20)
  t150 = (v6638 >> (zext<64>(extract<7:0>(v6629)) & 0x3f))
  t151 = (v6645 ^ v6623)
  t152 = (v6652 * v6612)
  t153 = (v6659 ^ v6592)
  t154 = (v6670 ^ v6663)
  t155 = (v6681 ^ v6679)
  t156 = (v6694 * v6679)
  t157 = (v6705 >> 0x3c)
  t158 = (v6714 >> 0x20)
  t159 = (v6716 >> (zext<64>(extract<7:0>(v6707)) & 0x3f))
  t160 = (v6672 | v6605)
  t161 = (v6723 ^ v6701)
  t162 = (v6737 * v6679)
  t163 = (v6744 ^ v6592)
  t164 = (v6755 ^ v6748)
  t165 = (v6757 | v6730)
  t166 = concat(0x0, ((v6818 == 1) ? 0x1 : 0x0))
  t167 = (v6824 ^ v6822)
  t168 = (v6826 * v6822)
  t169 = (v6837 >> 0x3c)
  t170 = (v6846 >> 0x20)
  t171 = (v6848 >> (zext<64>(extract<7:0>(v6839)) & 0x3f))
  t172 = (v6855 ^ v6833)
  t173 = (v6862 * v6822)
  t174 = (v6869 ^ v6592)
  t175 = (v6900 ^ v6896)
  t176 = (v6902 * v6896)
  t177 = (v6913 >> 0x3c)
  t178 = (v6922 >> 0x20)
  t179 = (v6924 >> (zext<64>(extract<7:0>(v6915)) & 0x3f))
  t180 = (v6938 + v6888)
  t181 = (v6931 ^ v6909)
  t182 = (v6948 * v6896)
  t183 = (v6961 ^ v6959)
  t184 = (v6965 * v6959)
  t185 = (v6976 >> 0x3c)
  t186 = (v6985 >> 0x20)
  t187 = (v6987 >> (zext<64>(extract<7:0>(v6978)) & 0x3f))
  t188 = (v6994 ^ v6972)
  t189 = (v7001 * v6959)
  t190 = (v7008 ^ v6955)
  t191 = (v7043 ^ v7036)
  t192 = (v7058 ^ v7056)
  t193 = (v7060 * v7056)
  t194 = (v7071 >> 0x3c)
  t195 = (v7080 >> 0x20)
  t196 = (v7082 >> (zext<64>(extract<7:0>(v7073)) & 0x3f))
  t197 = (v7089 ^ v7067)
  t198 = (v7096 * v7056)
  t199 = (v7103 ^ v6955)
  t200 = (v7114 ^ v7107)
  t201 = (v7116 | v7045)
  t202 = concat(extract<63:8>(v7045), ((v7132 == 1) ? 0x1 : 0x0))
  t203 = (v7138 ^ v7136)
  t204 = (v7142 * v7136)
  t205 = (v7153 >> 0x3c)
  t206 = (v7162 >> 0x20)
  t207 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
  t208 = (v7171 ^ v7149)
  t209 = (v7178 * v7136)
  t210 = (v7185 ^ v6955)
  t211 = concat(0x0, ((v7220 == 1) ? 0x1 : 0x0))
  t212 = concat(0x2ea53539c896b2, ((v7220 == 0) ? 0x1 : 0x0))
  t213 = (v7228 ^ v7226)
  t214 = (v7230 * v7226)
  t215 = (v7241 >> 0x3c)
  t216 = (v7250 >> 0x20)
  t217 = (v7252 >> (zext<64>(extract<7:0>(v7243)) & 0x3f))
  t218 = (v7259 ^ v7237)
  t219 = (v7286 * v7226)
  t220 = (v7293 ^ v6955)
  t221 = (v7322 ^ v7320)
  t222 = (v7324 * v7320)
  t223 = (v7335 >> 0x3c)
  t224 = (v7344 >> 0x20)
  t225 = (v7346 >> (zext<64>(extract<7:0>(v7337)) & 0x3f))
  t226 = (v7360 + v7312)
  t227 = (v7353 ^ v7331)
  t228 = (v7370 * v7320)
  t229 = (v7377 ^ v5553)
  t230 = (v7465 + v7457)
  t231 = (v7479 ^ v7475)
  t232 = (v7481 * v7475)
  t233 = (v7492 >> 0x3c)
  t234 = (v7501 >> 0x20)
  t235 = (v7503 >> (zext<64>(extract<7:0>(v7494)) & 0x3f))
  t236 = (v7519 ^ v7517)
  t237 = (v7521 * v7517)
  t238 = (v7532 >> 0x3c)
  t239 = (v7541 >> 0x20)
  t240 = (v7543 >> (zext<64>(extract<7:0>(v7534)) & 0x3f))
  t241 = (v7510 ^ v7488)
  t242 = (v7557 * v7475)
  t243 = (v7550 ^ v7528)
  t244 = (v7568 * v7517)
  t245 = (v7564 ^ v7575)
  t246 = concat(0x0, ((v7625 == 1) ? 0x1 : 0x0))
  t247 = (v7638 ^ v7636)
  t248 = (v7640 * v7636)
  t249 = (v7651 >> 0x3c)
  t250 = (v7660 >> 0x20)
  t251 = (v7662 >> (zext<64>(extract<7:0>(v7653)) & 0x3f))
  t252 = (v7669 ^ v7647)
  t253 = (v7676 * v7636)
  t254 = (v7683 ^ v7575)
  t255 = concat(0x0, ((v7709 == 1) ? 0x1 : 0x0))
  t256 = (v7715 ^ v7713)
  t257 = (v7717 * v7713)
  t258 = (v7728 >> 0x3c)
  t259 = (v7737 >> 0x20)
  t260 = (v7739 >> (zext<64>(extract<7:0>(v7730)) & 0x3f))
  t261 = (v7746 ^ v7724)
  t262 = (v7753 * v7713)
  t263 = (v7760 ^ v7575)
  t264 = concat(0x0, ((v7779 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v7785)
  t266 = (v7804 ^ v7802)
  t267 = (v7806 * v7802)
  t268 = (v7817 >> 0x3c)
  t269 = (v7826 >> 0x20)
  t270 = (v7828 >> (zext<64>(extract<7:0>(v7819)) & 0x3f))
  t271 = (v7835 ^ v7813)
  t272 = (v7842 * v7802)
  t273 = (v7849 ^ v7575)
  t274 = (v7905 + v7897)
  t275 = (v7964 | v5659)
  t276 = (v7973 - v7975)
  t277 = (v7966 | v5608)
  t278 = concat(extract<63:8>(v7985), ((v7990 == 0) ? 0x1 : 0x0))
  t279 = (v7998 ^ v7994)
  t280 = (v8000 * v7994)
  t281 = (v8011 >> 0x3c)
  t282 = (v8020 >> 0x20)
  t283 = (v8022 >> (zext<64>(extract<7:0>(v8013)) & 0x3f))
  t284 = (v7996 ^ v8036)
  t285 = (v8038 * v8036)
  t286 = (v8049 >> 0x3c)
  t287 = (v8058 >> 0x20)
  t288 = (v8060 >> (zext<64>(extract<7:0>(v8051)) & 0x3f))
  t289 = (v8029 ^ v8007)
  t290 = (v8074 * v7994)
  t291 = (v8067 ^ v8045)
  t292 = (v8085 * v8036)
  t293 = (v8092 ^ v8081)
  t294 = concat(0x0, (0x1 | ((v7050 == 0) ? 0x1 : 0x0)))
  t295 = concat(0x2ea53539c896b2, (((v7220 == 0) ? 0x1 : 0x0) | ((v7121 == 0) ? 0x1 : 0x0)))
  t296 = concat(0x2ea53539c896b2, ((((v7220 == 0) ? 0x1 : 0x0) | ((v7121 == 0) ? 0x1 : 0x0)) | (0x1 | ((v7050 == 0) ? 0x1 : 0x0))))
  t297 = (v8133 ^ v8096)
  t298 = (v8142 - v8135)
  t299 = (v8144 + v8152)
  t300 = zext<?>(v8163)
  t301 = (v8164 * v8154)
  t302 = (v8170 - v8166)
  t303 = (v8172 - v8135)
  t304 = (v8180 + v8152)
  t305 = (v8154 - v8166)
  t306 = (v8166 + v8135)
  t307 = (v8232 + v8224)
  t308 = (v8276 ^ v8096)
  t309 = (v8285 + v8278)
  t310 = concat(extract<63:8>(v7985), (((v7990 == 0) ? 0x1 : 0x0) | 0x1))
  t311 = zext<?>(v8303)
  t312 = (v7977 * v8306)
  t313 = (v8324 + v7975)
  t314 = (v8371 ^ v5886)
  t315 = (v8397 - v8390)
  t316 = zext<?>(v8448)
  t317 = zext<?>(v8451)
  t318 = zext<?>(v8459)
  t319 = zext<?>(v8462)
  t320 = (v8470 >> 0x1d)
  t321 = zext<?>(v8479)
  t322 = zext<?>(v8482)
  t323 = (v8490 >> 0x1d)
  t324 = concat(0x0, (((~(v8508) & ~(v8512)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v8531)
  t326 = zext<?>(v8540)
  t327 = (v8541 << 0x1d)
  t328 = (v8463 | v8551)
  t329 = (v8446 >> 0x3a)
  t330 = (v8287 >> 0x3a)
  t331 = concat(extract<63:8>(v8572), (extract<7:0>(v8572) + extract<7:0>(v8565)))
  t332 = zext<?>(v8587)
  t333 = concat(extract<63:8>(v8483), (((~(v8597) & ~(v8601)) == 1) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v8588), ((v8610 == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, ((((~(v8508) & ~(v8512)) == 1) ? 0x1 : 0x0) & ((v8610 == 1) ? 0x1 : 0x0)))
  t336 = concat(0x0, (((((~(v8508) & ~(v8512)) == 1) ? 0x1 : 0x0) & ((v8610 == 1) ? 0x1 : 0x0)) | (((~(v8597) & ~(v8601)) == 1) ? 0x1 : 0x0)))
  t337 = concat(0x0, ((((((~(v8508) & ~(v8512)) == 1) ? 0x1 : 0x0) & ((v8610 == 1) ? 0x1 : 0x0)) | (((~(v8597) & ~(v8601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8572) + extract<7:0>(v8565))))
  t338 = zext<?>(v8637)
  t339 = (v8638 << 0x3a)
  t340 = (v8558 & v8647)
  t341 = (v8649 | v8640)
  t342 = (v8676 - v8663)
  t343 = zext<?>(v8725)
  t344 = zext<?>(v8730)
  t345 = zext<?>(v8745)
  t346 = zext<?>(v8748)
  t347 = zext<?>(v8757)
  t348 = zext<?>(v8767)
  t349 = zext<?>(v8770)
  t350 = zext<?>(v8779)
  t351 = (v8787 >> 0x1d)
  t352 = (v8798 >> 0x1d)
  t353 = concat(0x0, (((~(v8816) & ~(v8820)) == 1) ? 0x1 : 0x0))
  t354 = concat(0x0, ((v8836 == 0) ? 0x1 : 0x0))
  t355 = zext<?>(v8840)
  t356 = zext<?>(v8843)
  t357 = zext<?>(v8846)
  t358 = zext<?>(v8855)
  t359 = (v8856 << 0x1d)
  t360 = (v8780 | v8866)
  t361 = zext<?>(v8880)
  t362 = zext<?>(v8891)
  t363 = zext<?>(v8899)
  t364 = (v8907 >> 0x3a)
  t365 = (v8916 >> 0x3a)
  t366 = concat(extract<63:8>(v8900), (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v8935)
  t368 = concat(extract<63:8>(v8936), ((v8949 == 1) ? 0x1 : 0x0))
  t369 = concat(0x0, ((((~(v8816) & ~(v8820)) == 1) ? 0x1 : 0x0) & ((v8949 == 1) ? 0x1 : 0x0)))
  t370 = concat(0x0, (((((~(v8816) & ~(v8820)) == 1) ? 0x1 : 0x0) & ((v8949 == 1) ? 0x1 : 0x0)) | (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))
  t371 = concat(extract<63:8>(v8892), ((v8972 == 0) ? 0x1 : 0x0))
  t372 = concat(extract<63:8>(v8900), ((v8972 == 1) ? 0x1 : 0x0))
  t373 = concat(0x0, (((v8836 == 0) ? 0x1 : 0x0) & ((v8972 == 1) ? 0x1 : 0x0)))
  t374 = concat(0x0, ((((v8836 == 0) ? 0x1 : 0x0) & ((v8972 == 1) ? 0x1 : 0x0)) | ((v8972 == 0) ? 0x1 : 0x0)))
  t375 = concat(0x0, (((((v8836 == 0) ? 0x1 : 0x0) & ((v8972 == 1) ? 0x1 : 0x0)) | ((v8972 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8918)))
  t376 = concat(extract<63:8>(v8909), (extract<7:0>(v8909) - (((((v8836 == 0) ? 0x1 : 0x0) & ((v8972 == 1) ? 0x1 : 0x0)) | ((v8972 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8918))))
  t377 = concat(extract<63:8>(v8909), ((extract<7:0>(v8909) - (((((v8836 == 0) ? 0x1 : 0x0) & ((v8972 == 1) ? 0x1 : 0x0)) | ((v8972 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8918))) + (((((~(v8816) & ~(v8820)) == 1) ? 0x1 : 0x0) & ((v8949 == 1) ? 0x1 : 0x0)) | (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0))))
  t378 = zext<?>(v9017)
  t379 = (v9018 << 0x3a)
  t380 = (v8873 & v9027)
  t381 = (v9029 | v9020)
  t382 = (v9043 - v9045)
  t383 = zext<?>(v9196)
  t384 = zext<?>(v9199)
  t385 = zext<?>(v9207)
  t386 = zext<?>(v9216)
  t387 = zext<?>(v9225)
  t388 = zext<?>(v9228)
  t389 = zext<?>(v9239)
  t390 = zext<?>(v9247)
  t391 = concat(0x0, (((~(v9270) & ~(v9274)) == 1) ? 0x1 : 0x0))
  t392 = concat(0x0, (((~(v9287) & ~(v9291)) == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v9295)
  t394 = zext<?>(v9298)
  t395 = (v9307 << 0x1d)
  t396 = (v9248 | v9309)
  t397 = zext<?>(v9323)
  t398 = zext<?>(v9331)
  t399 = concat(extract<63:8>(v9299), (((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v9367)
  t401 = zext<?>(v9370)
  t402 = concat(extract<63:8>(v9371), ((v9377 == 1) ? 0x1 : 0x0))
  t403 = concat(0x0, ((((~(v9287) & ~(v9291)) == 1) ? 0x1 : 0x0) & ((v9377 == 1) ? 0x1 : 0x0)))
  t404 = concat(0x0, (((((~(v9287) & ~(v9291)) == 1) ? 0x1 : 0x0) & ((v9377 == 1) ? 0x1 : 0x0)) | (((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0)))
  t405 = (0xffffffffffff5370 + (v9403 + v9405))
  t406 = concat(0x0, ((((((~(v9287) & ~(v9291)) == 1) ? 0x1 : 0x0) & ((v9377 == 1) ? 0x1 : 0x0)) | (((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0)) - zext<?>(v9397)))
  t407 = (v9316 & v9478)
  t408 = concat(0x0, -(((((((~(v9287) & ~(v9291)) == 1) ? 0x1 : 0x0) & ((v9377 == 1) ? 0x1 : 0x0)) | (((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0)) - zext<?>(v9397))))
  t409 = zext<?>(v9496)
  t410 = (v9497 << 0x3a)
  t411 = (v9508 + v9499)
  t412 = (v9613 - v9036)
  t413 = (v9615 * v9623)
  t414 = (v9625 + v9036)
  t415 = (v9661 ^ v9669)
  t416 = (v9678 - v9671)
  t417 = (v9680 * v9623)
  t418 = (v9688 + v9671)
  t419 = (v9730 * v9732)
  t420 = (v9740 * v9738)
  t421 = (v9746 * v9732)
  t422 = (v9722 + v9742)
  t423 = (v8656 + v9812)
  t424 = (v9797 + v9812)
  t425 = (v9858 + v9850)
  t426 = (v9669 - v10057)
  t427 = (v10108 - v8351)
  t428 = (v10118 + v10110)
  t429 = (v10153 - v10029)
  t430 = (v10171 + v10163)
  t431 = (v10151 + v5754)
  t432 = (v10197 + v10189)
  t433 = (v10332 + v9407)
  t434 = (v10524 * v10522)
  t435 = (v10530 >> 0x20)
  t436 = (v10539 >> 0x3c)
  t437 = (v10532 >> (zext<64>(extract<7:0>(v10541)) & 0x3f))
  t438 = (v10548 ^ v10526)
  t439 = (v10557 * v10522)
  t440 = (v10564 ^ v10520)
  t441 = (v10575 * v10568)
  t442 = -(v10577)
  t443 = (v10593 * v10568)
  t444 = -(v10595)
  t445 = (v10611 * v10568)
  t446 = -(v10613)
  t447 = (v10629 * v10568)
  t448 = (v10635 ^ v10520)
  t449 = (v10637 ^ v10631)
  t450 = (v10651 * v10568)
  t451 = (v10657 - v10653)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2050)
  t460 = extract<55:48>(v2050)
  t461 = extract<47:40>(v2050)
  t462 = extract<39:32>(v2050)
  t463 = extract<31:24>(v2050)
  t464 = extract<23:16>(v2050)
  t465 = extract<15:8>(v2050)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2049)
  t481 = extract<55:48>(v2049)
  t482 = extract<47:40>(v2049)
  t483 = extract<39:32>(v2049)
  t484 = extract<31:24>(v2049)
  t485 = extract<23:16>(v2049)
  t486 = extract<15:8>(v2049)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2054)
  t495 = extract<55:48>(v2054)
  t496 = extract<47:40>(v2054)
  t497 = extract<39:32>(v2054)
  t498 = extract<31:24>(v2054)
  t499 = extract<23:16>(v2054)
  t500 = extract<15:8>(v2054)
  t501 = extract<63:56>(v2051)
  t502 = extract<55:48>(v2051)
  t503 = extract<47:40>(v2051)
  t504 = extract<39:32>(v2051)
  t505 = extract<31:24>(v2051)
  t506 = extract<23:16>(v2051)
  t507 = extract<15:8>(v2051)
  t508 = extract<63:56>(v2247)
  t509 = extract<55:48>(v2247)
  t510 = extract<47:40>(v2247)
  t511 = extract<39:32>(v2247)
  t512 = extract<31:24>(v2247)
  t513 = extract<23:16>(v2247)
  t514 = extract<15:8>(v2247)
  t515 = extract<63:56>(v2058)
  t516 = extract<55:48>(v2058)
  t517 = extract<47:40>(v2058)
  t518 = extract<39:32>(v2058)
  t519 = extract<31:24>(v2058)
  t520 = extract<23:16>(v2058)
  t521 = extract<15:8>(v2058)
  t522 = extract<63:56>(v2053)
  t523 = extract<55:48>(v2053)
  t524 = extract<47:40>(v2053)
  t525 = extract<39:32>(v2053)
  t526 = extract<31:24>(v2053)
  t527 = extract<23:16>(v2053)
  t528 = extract<15:8>(v2053)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2805)
  t537 = extract<55:48>(v2805)
  t538 = extract<47:40>(v2805)
  t539 = extract<39:32>(v2805)
  t540 = extract<31:24>(v2805)
  t541 = extract<23:16>(v2805)
  t542 = extract<15:8>(v2805)
  t543 = extract<63:56>(v2831)
  t544 = extract<55:48>(v2831)
  t545 = extract<47:40>(v2831)
  t546 = extract<39:32>(v2831)
  t547 = extract<31:24>(v2831)
  t548 = extract<23:16>(v2831)
  t549 = extract<15:8>(v2831)
  t550 = extract<63:56>(v2846)
  t551 = extract<55:48>(v2846)
  t552 = extract<47:40>(v2846)
  t553 = extract<39:32>(v2846)
  t554 = extract<31:24>(v2846)
  t555 = extract<23:16>(v2846)
  t556 = extract<15:8>(v2846)
  t557 = extract<63:56>(v2971)
  t558 = extract<55:48>(v2971)
  t559 = extract<47:40>(v2971)
  t560 = extract<39:32>(v2971)
  t561 = extract<31:24>(v2971)
  t562 = extract<23:16>(v2971)
  t563 = extract<15:8>(v2971)
  t564 = extract<63:56>(v2984)
  t565 = extract<55:48>(v2984)
  t566 = extract<47:40>(v2984)
  t567 = extract<39:32>(v2984)
  t568 = extract<31:24>(v2984)
  t569 = extract<23:16>(v2984)
  t570 = extract<15:8>(v2984)
  t571 = extract<63:56>(v3010)
  t572 = extract<55:48>(v3010)
  t573 = extract<47:40>(v3010)
  t574 = extract<39:32>(v3010)
  t575 = extract<31:24>(v3010)
  t576 = extract<23:16>(v3010)
  t577 = extract<15:8>(v3010)
  t578 = (extract<31:0>(v4233) & 0x1)
  t579 = extract<63:56>(v4370)
  t580 = extract<55:48>(v4370)
  t581 = extract<47:40>(v4370)
  t582 = extract<39:32>(v4370)
  t583 = extract<31:24>(v4370)
  t584 = extract<23:16>(v4370)
  t585 = extract<15:8>(v4370)
  t586 = extract<63:56>(v4410)
  t587 = extract<55:48>(v4410)
  t588 = extract<47:40>(v4410)
  t589 = extract<39:32>(v4410)
  t590 = extract<31:24>(v4410)
  t591 = extract<23:16>(v4410)
  t592 = extract<15:8>(v4410)
  t593 = extract<63:56>(v4732)
  t594 = extract<55:48>(v4732)
  t595 = extract<47:40>(v4732)
  t596 = extract<39:32>(v4732)
  t597 = extract<31:24>(v4732)
  t598 = extract<23:16>(v4732)
  t599 = extract<15:8>(v4732)
  t600 = extract<63:56>(v4745)
  t601 = extract<55:48>(v4745)
  t602 = extract<47:40>(v4745)
  t603 = extract<39:32>(v4745)
  t604 = extract<31:24>(v4745)
  t605 = extract<23:16>(v4745)
  t606 = extract<15:8>(v4745)
  t607 = extract<63:56>(v4487)
  t608 = extract<55:48>(v4487)
  t609 = extract<47:40>(v4487)
  t610 = extract<39:32>(v4487)
  t611 = extract<31:24>(v4487)
  t612 = extract<23:16>(v4487)
  t613 = extract<15:8>(v4487)
  t614 = extract<63:56>(v4841)
  t615 = extract<55:48>(v4841)
  t616 = extract<47:40>(v4841)
  t617 = extract<39:32>(v4841)
  t618 = extract<31:24>(v4841)
  t619 = extract<23:16>(v4841)
  t620 = extract<15:8>(v4841)
  t621 = extract<63:56>(v4876)
  t622 = extract<55:48>(v4876)
  t623 = extract<47:40>(v4876)
  t624 = extract<39:32>(v4876)
  t625 = extract<31:24>(v4876)
  t626 = extract<23:16>(v4876)
  t627 = extract<15:8>(v4876)
  t628 = extract<63:56>(v4911)
  t629 = extract<55:48>(v4911)
  t630 = extract<47:40>(v4911)
  t631 = extract<39:32>(v4911)
  t632 = extract<31:24>(v4911)
  t633 = extract<23:16>(v4911)
  t634 = extract<15:8>(v4911)
  t635 = extract<63:56>(v4946)
  t636 = extract<55:48>(v4946)
  t637 = extract<47:40>(v4946)
  t638 = extract<39:32>(v4946)
  t639 = extract<31:24>(v4946)
  t640 = extract<23:16>(v4946)
  t641 = extract<15:8>(v4946)
  t642 = extract<31:0>(v4811)
  t643 = extract<63:56>(v4980)
  t644 = extract<55:48>(v4980)
  t645 = extract<47:40>(v4980)
  t646 = extract<39:32>(v4980)
  t647 = extract<31:24>(v4980)
  t648 = extract<23:16>(v4980)
  t649 = extract<15:8>(v4980)
  t650 = extract<63:56>(v5015)
  t651 = extract<55:48>(v5015)
  t652 = extract<47:40>(v5015)
  t653 = extract<39:32>(v5015)
  t654 = extract<31:24>(v5015)
  t655 = extract<23:16>(v5015)
  t656 = extract<15:8>(v5015)
  t657 = extract<63:56>(v5206)
  t658 = extract<55:48>(v5206)
  t659 = extract<47:40>(v5206)
  t660 = extract<39:32>(v5206)
  t661 = extract<31:24>(v5206)
  t662 = extract<23:16>(v5206)
  t663 = extract<15:8>(v5206)
  t664 = extract<63:56>(v5235)
  t665 = extract<55:48>(v5235)
  t666 = extract<47:40>(v5235)
  t667 = extract<39:32>(v5235)
  t668 = extract<31:24>(v5235)
  t669 = extract<23:16>(v5235)
  t670 = extract<15:8>(v5235)
  t671 = extract<31:0>(v5235)
  t672 = extract<63:56>(v5493)
  t673 = extract<55:48>(v5493)
  t674 = extract<47:40>(v5493)
  t675 = extract<39:32>(v5493)
  t676 = extract<63:56>(v5608)
  t677 = extract<55:48>(v5608)
  t678 = extract<47:40>(v5608)
  t679 = extract<39:32>(v5608)
  t680 = extract<31:24>(v5608)
  t681 = extract<23:16>(v5608)
  t682 = extract<15:8>(v5608)
  t683 = extract<63:56>(v5553)
  t684 = extract<55:48>(v5553)
  t685 = extract<47:40>(v5553)
  t686 = extract<39:32>(v5553)
  t687 = extract<31:24>(v5553)
  t688 = extract<23:16>(v5553)
  t689 = extract<15:8>(v5553)
  t690 = extract<63:56>(v5659)
  t691 = extract<55:48>(v5659)
  t692 = extract<47:40>(v5659)
  t693 = extract<39:32>(v5659)
  t694 = extract<31:24>(v5659)
  t695 = extract<23:16>(v5659)
  t696 = extract<15:8>(v5659)
  t697 = extract<63:56>(v5754)
  t698 = extract<55:48>(v5754)
  t699 = extract<47:40>(v5754)
  t700 = extract<39:32>(v5754)
  t701 = extract<31:24>(v5754)
  t702 = extract<23:16>(v5754)
  t703 = extract<15:8>(v5754)
  t704 = extract<63:56>(v5769)
  t705 = extract<55:48>(v5769)
  t706 = extract<47:40>(v5769)
  t707 = extract<39:32>(v5769)
  t708 = extract<31:24>(v5769)
  t709 = extract<23:16>(v5769)
  t710 = extract<15:8>(v5769)
  t711 = extract<63:56>(v5795)
  t712 = extract<55:48>(v5795)
  t713 = extract<47:40>(v5795)
  t714 = extract<39:32>(v5795)
  t715 = extract<31:24>(v5795)
  t716 = extract<23:16>(v5795)
  t717 = extract<15:8>(v5795)
  t718 = extract<63:56>(v5808)
  t719 = extract<55:48>(v5808)
  t720 = extract<47:40>(v5808)
  t721 = extract<39:32>(v5808)
  t722 = extract<31:24>(v5808)
  t723 = extract<23:16>(v5808)
  t724 = extract<15:8>(v5808)
  t725 = extract<63:56>(v5821)
  t726 = extract<55:48>(v5821)
  t727 = extract<47:40>(v5821)
  t728 = extract<39:32>(v5821)
  t729 = extract<31:24>(v5821)
  t730 = extract<23:16>(v5821)
  t731 = extract<15:8>(v5821)
  t732 = extract<63:56>(v5834)
  t733 = extract<55:48>(v5834)
  t734 = extract<47:40>(v5834)
  t735 = extract<39:32>(v5834)
  t736 = extract<31:24>(v5834)
  t737 = extract<23:16>(v5834)
  t738 = extract<15:8>(v5834)
  t739 = extract<63:56>(v5847)
  t740 = extract<55:48>(v5847)
  t741 = extract<47:40>(v5847)
  t742 = extract<39:32>(v5847)
  t743 = extract<31:24>(v5847)
  t744 = extract<23:16>(v5847)
  t745 = extract<15:8>(v5847)
  t746 = extract<63:56>(v5860)
  t747 = extract<55:48>(v5860)
  t748 = extract<47:40>(v5860)
  t749 = extract<39:32>(v5860)
  t750 = extract<31:24>(v5860)
  t751 = extract<23:16>(v5860)
  t752 = extract<15:8>(v5860)
  t753 = extract<63:56>(v5873)
  t754 = extract<55:48>(v5873)
  t755 = extract<47:40>(v5873)
  t756 = extract<39:32>(v5873)
  t757 = extract<31:24>(v5873)
  t758 = extract<23:16>(v5873)
  t759 = extract<15:8>(v5873)
  t760 = extract<63:56>(v5886)
  t761 = extract<55:48>(v5886)
  t762 = extract<47:40>(v5886)
  t763 = extract<39:32>(v5886)
  t764 = extract<31:24>(v5886)
  t765 = extract<23:16>(v5886)
  t766 = extract<15:8>(v5886)
  t767 = extract<63:56>(v5899)
  t768 = extract<55:48>(v5899)
  t769 = extract<47:40>(v5899)
  t770 = extract<39:32>(v5899)
  t771 = extract<31:24>(v5899)
  t772 = extract<23:16>(v5899)
  t773 = extract<15:8>(v5899)
  t774 = extract<63:56>(v5936)
  t775 = extract<55:48>(v5936)
  t776 = extract<47:40>(v5936)
  t777 = extract<39:32>(v5936)
  t778 = extract<31:24>(v5936)
  t779 = extract<23:16>(v5936)
  t780 = extract<15:8>(v5936)
  t781 = (extract<31:0>(v5956) & extract<31:0>(v5699))
  t782 = extract<63:56>(v5966)
  t783 = extract<55:48>(v5966)
  t784 = extract<47:40>(v5966)
  t785 = extract<39:32>(v5966)
  t786 = extract<31:24>(v5958)
  t787 = extract<23:16>(v5958)
  t788 = extract<15:8>(v5958)
  t789 = extract<63:56>(v6043)
  t790 = extract<55:48>(v6043)
  t791 = extract<47:40>(v6043)
  t792 = extract<39:32>(v6043)
  t793 = extract<31:24>(v6043)
  t794 = extract<23:16>(v6043)
  t795 = extract<15:8>(v6043)
  t796 = extract<63:56>(v5767)
  t797 = extract<55:48>(v5767)
  t798 = extract<47:40>(v5767)
  t799 = extract<39:32>(v5767)
  t800 = extract<31:24>(v5767)
  t801 = extract<23:16>(v5767)
  t802 = extract<15:8>(v5767)
  t803 = ((v7050 == 0) ? 0x1 : 0x0)
  t804 = ((v7121 == 0) ? 0x1 : 0x0)
  t805 = (v7198 - v7205)
  t806 = (v7603 - v7610)
  t807 = (v7687 - v7694)
  t808 = (v7764 - v7771)
  t809 = (extract<31:0>(v7783) & extract<31:0>(v7711))
  t810 = extract<63:56>(v7853)
  t811 = extract<55:48>(v7853)
  t812 = extract<47:40>(v7853)
  t813 = extract<39:32>(v7853)
  t814 = extract<31:24>(v7853)
  t815 = extract<23:16>(v7853)
  t816 = extract<15:8>(v7853)
  t817 = extract<63:56>(v7945)
  t818 = extract<55:48>(v7945)
  t819 = extract<47:40>(v7945)
  t820 = extract<39:32>(v7945)
  t821 = extract<31:24>(v7945)
  t822 = extract<23:16>(v7945)
  t823 = extract<15:8>(v7945)
  t824 = ((((v7220 == 0) ? 0x1 : 0x0) | ((v7121 == 0) ? 0x1 : 0x0)) | (0x1 | ((v7050 == 0) ? 0x1 : 0x0)))
  t825 = zext<?>(v8162)
  t826 = extract<63:56>(v8257)
  t827 = extract<55:48>(v8257)
  t828 = extract<47:40>(v8257)
  t829 = extract<39:32>(v8257)
  t830 = extract<31:24>(v8257)
  t831 = extract<23:16>(v8257)
  t832 = extract<15:8>(v8257)
  t833 = (((v7990 == 0) ? 0x1 : 0x0) | 0x1)
  t834 = zext<?>(v8302)
  t835 = extract<63:56>(v8306)
  t836 = extract<55:48>(v8306)
  t837 = extract<47:40>(v8306)
  t838 = extract<39:32>(v8306)
  t839 = extract<31:24>(v8303)
  t840 = extract<23:16>(v8303)
  t841 = extract<15:8>(v8303)
  t842 = extract<63:56>(v8330)
  t843 = extract<55:48>(v8330)
  t844 = extract<47:40>(v8330)
  t845 = extract<39:32>(v8330)
  t846 = extract<31:24>(v8330)
  t847 = extract<23:16>(v8330)
  t848 = extract<15:8>(v8330)
  t849 = extract<63:56>(v8399)
  t850 = extract<55:48>(v8399)
  t851 = extract<47:40>(v8399)
  t852 = extract<39:32>(v8399)
  t853 = extract<31:24>(v8399)
  t854 = extract<23:16>(v8399)
  t855 = extract<15:8>(v8399)
  t856 = extract<63:56>(v8390)
  t857 = extract<55:48>(v8390)
  t858 = extract<47:40>(v8390)
  t859 = extract<39:32>(v8390)
  t860 = extract<31:24>(v8390)
  t861 = extract<23:16>(v8390)
  t862 = extract<15:8>(v8390)
  t863 = extract<31:0>(v8446)
  t864 = (v8448 & 0x1fffffff)
  t865 = extract<31:0>((v8287 + v8446))
  t866 = (v8459 & 0x1fffffff)
  t867 = extract<31:0>(v8472)
  t868 = (v8479 & 0x1fffffff)
  t869 = (v8451 - v8462)
  t870 = extract<63:56>(v8328)
  t871 = extract<55:48>(v8328)
  t872 = extract<47:40>(v8328)
  t873 = extract<39:32>(v8328)
  t874 = extract<31:24>(v8328)
  t875 = extract<23:16>(v8328)
  t876 = extract<15:8>(v8328)
  t877 = (extract<31:0>(v8492) + extract<31:0>(v8514))
  t878 = (extract<31:0>(v8472) + v8531)
  t879 = (v8540 & 0x1fffffff)
  t880 = (v8482 - v8587)
  t881 = (v8531 & 0x1fffffff)
  t882 = ((((((~(v8508) & ~(v8512)) == 1) ? 0x1 : 0x0) & ((v8610 == 1) ? 0x1 : 0x0)) | (((~(v8597) & ~(v8601)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v8572) + extract<7:0>(v8565)))
  t883 = zext<?>(v8636)
  t884 = extract<63:56>(v8663)
  t885 = extract<55:48>(v8663)
  t886 = extract<47:40>(v8663)
  t887 = extract<39:32>(v8663)
  t888 = extract<31:24>(v8663)
  t889 = extract<23:16>(v8663)
  t890 = extract<15:8>(v8663)
  t891 = extract<63:56>(v8700)
  t892 = extract<55:48>(v8700)
  t893 = extract<47:40>(v8700)
  t894 = extract<39:32>(v8700)
  t895 = extract<31:24>(v8700)
  t896 = extract<23:16>(v8700)
  t897 = extract<15:8>(v8700)
  t898 = extract<31:0>(v8723)
  t899 = (v8725 & 0x1fffffff)
  t900 = extract<31:24>(v8730)
  t901 = extract<23:16>(v8730)
  t902 = extract<15:8>(v8730)
  t903 = -(v8745)
  t904 = (v8748 & 0x1fffffff)
  t905 = extract<31:0>(v8765)
  t906 = (v8767 - extract<31:0>(v8723))
  t907 = (v8770 & 0x1fffffff)
  t908 = (v8757 - v8779)
  t909 = extract<31:0>((v8800 + v8838))
  t910 = extract<31:0>(v8791)
  t911 = (v8843 - v8840)
  t912 = (v8846 + extract<31:0>(v8822))
  t913 = -(v8840)
  t914 = (v8880 & 0x1fffffff)
  t915 = (v8855 & 0x1fffffff)
  t916 = (v8891 - v8899)
  t917 = (extract<31:0>(v8791) + extract<31:0>(v8822))
  t918 = (v8935 & 0x1fffffff)
  t919 = ((extract<7:0>(v8909) - (((((v8836 == 0) ? 0x1 : 0x0) & ((v8972 == 1) ? 0x1 : 0x0)) | ((v8972 == 0) ? 0x1 : 0x0)) + extract<7:0>(v8918))) + (((((~(v8816) & ~(v8820)) == 1) ? 0x1 : 0x0) & ((v8949 == 1) ? 0x1 : 0x0)) | (((~(v8927) & ~(v8931)) == 1) ? 0x1 : 0x0)))
  t920 = zext<?>(v9016)
  t921 = (v9196 | 0x7fffff)
  t922 = (0x7fffff + extract<31:0>(v8723))
  t923 = -(v9199)
  t924 = extract<31:0>((v8723 + v9217))
  t925 = (v9225 + 0x7fffff)
  t926 = (v9207 & 0x1fffffff)
  t927 = (v9228 & 0x1fffffff)
  t928 = (v8730 - v9239)
  t929 = (v9247 - v9239)
  t930 = extract<31:0>(v9276)
  t931 = (v9295 - extract<31:0>(v9293))
  t932 = (extract<31:0>(v8800) & 0x7)
  t933 = (extract<31:0>(v9276) + v9323)
  t934 = (v9298 - v9331)
  t935 = extract<63:56>(v9352)
  t936 = extract<55:48>(v9352)
  t937 = extract<47:40>(v9352)
  t938 = extract<39:32>(v9352)
  t939 = extract<31:24>(v9352)
  t940 = extract<23:16>(v9352)
  t941 = extract<15:8>(v9352)
  t942 = extract<31:0>(v9293)
  t943 = (v9367 + v9323)
  t944 = (v9331 - v9323)
  t945 = extract<63:56>(v9407)
  t946 = extract<55:48>(v9407)
  t947 = extract<47:40>(v9407)
  t948 = extract<39:32>(v9407)
  t949 = extract<31:24>(v9407)
  t950 = extract<23:16>(v9407)
  t951 = extract<15:8>(v9407)
  t952 = extract<63:56>(v9433)
  t953 = extract<55:48>(v9433)
  t954 = extract<47:40>(v9433)
  t955 = extract<39:32>(v9433)
  t956 = extract<31:24>(v9433)
  t957 = extract<23:16>(v9433)
  t958 = extract<15:8>(v9433)
  t959 = extract<63:56>(v9446)
  t960 = extract<55:48>(v9446)
  t961 = extract<47:40>(v9446)
  t962 = extract<39:32>(v9446)
  t963 = extract<31:24>(v9446)
  t964 = extract<23:16>(v9446)
  t965 = extract<15:8>(v9446)
  t966 = extract<63:56>(v9121)
  t967 = extract<55:48>(v9121)
  t968 = extract<47:40>(v9121)
  t969 = extract<39:32>(v9121)
  t970 = extract<31:24>(v9121)
  t971 = extract<23:16>(v9121)
  t972 = extract<15:8>(v9121)
  t973 = -(((((((~(v9287) & ~(v9291)) == 1) ? 0x1 : 0x0) & ((v9377 == 1) ? 0x1 : 0x0)) | (((~(v9342) & ~(v9346)) == 1) ? 0x1 : 0x0)) - zext<?>(v9397)))
  t974 = zext<?>(v9495)
  t975 = extract<63:56>(v9629)
  t976 = extract<55:48>(v9629)
  t977 = extract<47:40>(v9629)
  t978 = extract<39:32>(v9629)
  t979 = extract<31:24>(v9629)
  t980 = extract<23:16>(v9629)
  t981 = extract<15:8>(v9629)
  t982 = extract<63:56>(v9692)
  t983 = extract<55:48>(v9692)
  t984 = extract<47:40>(v9692)
  t985 = extract<39:32>(v9692)
  t986 = extract<31:24>(v9692)
  t987 = extract<23:16>(v9692)
  t988 = extract<15:8>(v9692)
  t989 = extract<63:56>(v9940)
  t990 = extract<55:48>(v9940)
  t991 = extract<47:40>(v9940)
  t992 = extract<39:32>(v9940)
  t993 = extract<31:24>(v9940)
  t994 = extract<23:16>(v9940)
  t995 = extract<15:8>(v9940)
  t996 = extract<63:56>(v10089)
  t997 = extract<55:48>(v10089)
  t998 = extract<47:40>(v10089)
  t999 = extract<39:32>(v10089)
  t1000 = extract<31:24>(v10089)
  t1001 = extract<23:16>(v10089)
  t1002 = extract<15:8>(v10089)
  t1003 = extract<63:56>(v10213)
  t1004 = extract<55:48>(v10213)
  t1005 = extract<47:40>(v10213)
  t1006 = extract<39:32>(v10213)
  t1007 = extract<31:24>(v10213)
  t1008 = extract<23:16>(v10213)
  t1009 = extract<15:8>(v10213)
  t1010 = extract<63:56>(v10396)
  t1011 = extract<55:48>(v10396)
  t1012 = extract<47:40>(v10396)
  t1013 = extract<39:32>(v10396)
  t1014 = extract<31:24>(v10396)
  t1015 = extract<23:16>(v10396)
  t1016 = extract<15:8>(v10396)
  t1017 = extract<63:56>(v10400)
  t1018 = extract<55:48>(v10400)
  t1019 = extract<47:40>(v10400)
  t1020 = extract<39:32>(v10400)
  t1021 = extract<31:24>(v10400)
  t1022 = extract<23:16>(v10400)
  t1023 = extract<15:8>(v10400)
  t1024 = extract<63:56>(v10416)
  t1025 = extract<55:48>(v10416)
  t1026 = extract<47:40>(v10416)
  t1027 = extract<39:32>(v10416)
  t1028 = extract<31:24>(v10416)
  t1029 = extract<23:16>(v10416)
  t1030 = extract<15:8>(v10416)
  t1031 = extract<63:56>(v10374)
  t1032 = extract<55:48>(v10374)
  t1033 = extract<47:40>(v10374)
  t1034 = extract<39:32>(v10374)
  t1035 = extract<31:24>(v10374)
  t1036 = extract<23:16>(v10374)
  t1037 = extract<15:8>(v10374)
  t1038 = extract<63:56>(v10408)
  t1039 = extract<55:48>(v10408)
  t1040 = extract<47:40>(v10408)
  t1041 = extract<39:32>(v10408)
  t1042 = extract<31:24>(v10408)
  t1043 = extract<23:16>(v10408)
  t1044 = extract<15:8>(v10408)
  t1045 = extract<7:0>(v10653)
  t1046 = (0x2 * extract<7:0>(v10653))
  t1047 = (0x3 * extract<7:0>(v10653))
  t1048 = (0x4 * extract<7:0>(v10653))
  t1049 = (0x5 * extract<7:0>(v10653))
  t1050 = (0x6 * extract<7:0>(v10653))
  t1051 = (0x7 * extract<7:0>(v10653))
  t1052 = (0x8 * extract<7:0>(v10653))
  t1053 = (0x9 * extract<7:0>(v10653))
  t1054 = (0xa * extract<7:0>(v10653))
  t1055 = (0xb * extract<7:0>(v10653))
  t1056 = (0xc * extract<7:0>(v10653))
  t1057 = (0xd * extract<7:0>(v10653))
  t1058 = (0xe * extract<7:0>(v10653))
  t1059 = (0xf * extract<7:0>(v10653))
  t1060 = (0x10 * extract<7:0>(v10653))
  t1061 = (0x11 * extract<7:0>(v10653))
  t1062 = (0x12 * extract<7:0>(v10653))
  t1063 = (0x13 * extract<7:0>(v10653))
  t1064 = (0x14 * extract<7:0>(v10653))
  t1065 = (0x15 * extract<7:0>(v10653))
  t1066 = (0x16 * extract<7:0>(v10653))
  t1067 = (0x17 * extract<7:0>(v10653))
  t1068 = (0x18 * extract<7:0>(v10653))
  t1069 = (0x19 * extract<7:0>(v10653))
  t1070 = (0x1a * extract<7:0>(v10653))
  t1071 = (0x1b * extract<7:0>(v10653))
  t1072 = (0x1c * extract<7:0>(v10653))
  t1073 = (0x1d * extract<7:0>(v10653))
  t1074 = (0x1e * extract<7:0>(v10653))
  t1075 = (0x1f * extract<7:0>(v10653))
  t1076 = (0x20 * extract<7:0>(v10653))
  t1077 = (0x21 * extract<7:0>(v10653))
  t1078 = (0x22 * extract<7:0>(v10653))
  t1079 = (0x23 * extract<7:0>(v10653))
  t1080 = (0x24 * extract<7:0>(v10653))
  t1081 = (0x25 * extract<7:0>(v10653))
  t1082 = (0x26 * extract<7:0>(v10653))
  t1083 = (0x27 * extract<7:0>(v10653))
  t1084 = (0x28 * extract<7:0>(v10653))
  t1085 = (0x29 * extract<7:0>(v10653))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810c8d6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812aa294: mov rbp, rsp
    rbp = v2770;

    // 0x1812aa29e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1812aa2a6: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1812aa2af: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1812aa2bb: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1812aa2c7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1812aa2cf: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1812aa2db: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1812aa30e: mov rsi, rax
    rsi = v2891;

    // 0x1812aa321: imul rdi, r15
    rdi = v2911;

    // 0x1812aa351: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1812aa35d: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1812aa36c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1812aa378: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1812aa3a2: mov rsi, rax
    rsi = v2891;

    // 0x1812aa3b5: imul rdi, r15
    rdi = v3057;

    // 0x1812aa3c9: mov r11, qword ptr [rsi + rdx]
    r11 = v2950;

    // 0x1812aa3da: mov rdx, rax
    rdx = v2891;

    // 0x1812aa3ed: imul rsi, r15
    rsi = v3110;

    // 0x1812aa408: mov rdx, rax
    rdx = v2891;

    // 0x1812aa41b: imul rsi, r15
    rsi = v3170;

    // 0x1812aa432: mov rdx, rax
    rdx = v2891;

    // 0x1812aa445: imul rsi, r15
    rsi = v3219;

    // 0x1812aa460: mov rdx, rax
    rdx = v2891;

    // 0x1812aa473: imul rsi, r15
    rsi = v3279;

    // 0x1812aa48e: mov rdx, rax
    rdx = v2891;

    // 0x1812aa4a1: imul rsi, r15
    rsi = v3339;

    // 0x1812aa4bc: mov rdx, rax
    rdx = v2891;

    // 0x1812aa4cf: imul rsi, r15
    rsi = v3399;

    // 0x1812aa4f9: imul rdx, r15
    rdx = v3446;

    // 0x1812aa50e: mov rsi, r11
    rsi = v3087;

    // 0x1812aa518: mov rcx, rsi
    rcx = v3496;

    // 0x1812aa51f: mov rax, rsi
    rax = v3496;

    // 0x1812aa533: mov r9, r11
    r9 = v3087;

    // 0x1812aa53d: mov rcx, r9
    rcx = v3536;

    // 0x1812aa544: mov rbx, r9
    rbx = v3536;

    // 0x1812aa576: mov rdi, r11
    rdi = v3087;

    // 0x1812aa580: mov rcx, rdi
    rcx = v3615;

    // 0x1812aa587: mov r9, rdi
    r9 = v3615;

    // 0x1812aa5b2: mov r9, r11
    r9 = v3087;

    // 0x1812aa5c0: mov rcx, r9
    rcx = v3693;

    // 0x1812aa5c7: mov rbx, r9
    rbx = v3693;

    // 0x1812aa5fa: mov rdi, r11
    rdi = v3087;

    // 0x1812aa604: mov rcx, rdi
    rcx = v3776;

    // 0x1812aa60b: mov r9, rdi
    r9 = v3776;

    // 0x1812aa63c: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x1812aa640: mov r9, r8
    r9 = v3844;

    // 0x1812aa643: xor r9, rax
    r9 = t1;

    // 0x1812aa646: imul r9, rax
    r9 = t2;

    // 0x1812aa64a: mov rcx, r9
    rcx = v3855;

    // 0x1812aa64d: shr rcx, 0x3c
    rcx = t3;

    // 0x1812aa651: mov rsi, r9
    rsi = v3855;

    // 0x1812aa654: shr rsi, 0x20
    rsi = t4;

    // 0x1812aa658: shr rsi, cl
    rsi = t5;

    // 0x1812aa661: xor rsi, r9
    rsi = t6;

    // 0x1812aa664: imul rsi, rax
    rsi = t7;

    // 0x1812aa672: mov r9, r8
    r9 = v3844;

    // 0x1812aa675: xor r9, rdx
    r9 = t8;

    // 0x1812aa678: imul r9, rdx
    r9 = t9;

    // 0x1812aa67c: mov rcx, r9
    rcx = v3917;

    // 0x1812aa67f: shr rcx, 0x3c
    rcx = t10;

    // 0x1812aa683: mov rax, r9
    rax = v3917;

    // 0x1812aa686: shr rax, 0x20
    rax = t11;

    // 0x1812aa68a: shr rax, cl
    rax = t12;

    // 0x1812aa68d: xor rax, r9
    rax = t13;

    // 0x1812aa690: imul rax, rdx
    rax = t14;

    // 0x1812aa694: xor rax, rsi
    rax = t15;

    // 0x1812aa6a1: mov r9, r8
    r9 = v3844;

    // 0x1812aa6a4: xor r9, rdx
    r9 = t16;

    // 0x1812aa6a7: imul r9, rdx
    r9 = t17;

    // 0x1812aa6ab: mov rcx, r9
    rcx = v3975;

    // 0x1812aa6ae: shr rcx, 0x3c
    rcx = t18;

    // 0x1812aa6b2: mov rbx, r9
    rbx = v3975;

    // 0x1812aa6b5: shr rbx, 0x20
    rbx = t19;

    // 0x1812aa6b9: shr rbx, cl
    rbx = t20;

    // 0x1812aa6c6: xor rcx, rax
    rcx = t21;

    // 0x1812aa6c9: xor rbx, r9
    rbx = t22;

    // 0x1812aa6cc: imul rbx, rdx
    rbx = t23;

    // 0x1812aa6d0: xor rbx, rsi
    rbx = t24;

    // 0x1812aa6dd: xor rdx, rbx
    rdx = t25;

    // 0x1812aa6e0: or rdx, rcx
    rdx = t26;

    // 0x1812aa6ed: mov r9, r8
    r9 = v3844;

    // 0x1812aa6f0: xor r9, rax
    r9 = t27;

    // 0x1812aa6f3: imul r9, rax
    r9 = t28;

    // 0x1812aa6f7: mov rcx, r9
    rcx = v4058;

    // 0x1812aa6fa: shr rcx, 0x3c
    rcx = t29;

    // 0x1812aa6fe: mov rbx, r9
    rbx = v4058;

    // 0x1812aa701: shr rbx, 0x20
    rbx = t30;

    // 0x1812aa705: shr rbx, cl
    rbx = t31;

    // 0x1812aa708: xor rbx, r9
    rbx = t32;

    // 0x1812aa70b: imul rbx, rax
    rbx = t33;

    // 0x1812aa70f: xor rbx, rsi
    rbx = t34;

    // 0x1812aa71c: xor rcx, rbx
    rcx = t35;

    // 0x1812aa71f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2859;

    // 0x1812aa730: sub rax, rdi
    rax = v4123;

    // 0x1812aa739: imul rax, rbx
    rax = v4133;

    // 0x1812aa740: or rcx, rdx
    rcx = t36;

    // 0x1812aa74d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3130;

    // 0x1812aa751: mov rcx, qword ptr [rcx + rdx]
    rcx = v2950;

    // 0x1812aa763: mov r13, qword ptr [rcx + r13]
    r13 = v2950;

    // 0x1812aa771: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3239;

    // 0x1812aa775: mov rcx, qword ptr [rcx + rdx]
    rcx = v2950;

    // 0x1812aa787: mov rdx, qword ptr [rbp - 8]
    rdx = v3299;

    // 0x1812aa78b: mov rcx, qword ptr [rcx + rdx]
    rcx = v2950;

    // 0x1812aa79d: mov rcx, qword ptr [rcx + r14]
    rcx = v2950;

    // 0x1812aa7af: mov r14, qword ptr [rcx + r10]
    r14 = v2950;

    // 0x1812aa7b3: sete r11b
    r11 = t37;

    // 0x1812aa7b7: and r11d, r15d
    r11 = t38;

    // 0x1812aa7c4: mov r10, r8
    r10 = v3844;

    // 0x1812aa7c7: xor r10, rdx
    r10 = t39;

    // 0x1812aa7ca: imul r10, rdx
    r10 = t40;

    // 0x1812aa7ce: mov rcx, r10
    rcx = v4254;

    // 0x1812aa7d1: shr rcx, 0x3c
    rcx = t41;

    // 0x1812aa7d5: mov r15, r10
    r15 = v4254;

    // 0x1812aa7d8: shr r15, 0x20
    r15 = t42;

    // 0x1812aa7dc: shr r15, cl
    r15 = t43;

    // 0x1812aa7df: xor r15, r10
    r15 = t44;

    // 0x1812aa7e2: imul r15, rdx
    r15 = t45;

    // 0x1812aa7e6: xor r15, rsi
    r15 = t46;

    // 0x1812aa7e9: sub r15, rdi
    r15 = v4294;

    // 0x1812aa7ec: sub r15, rax
    r15 = t47;

    // 0x1812aa7f9: add rcx, r15
    rcx = t48;

    // 0x1812aa7fc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1812aa800: add rdx, rdi
    rdx = v4327;

    // 0x1812aa817: imul rcx, r11
    rcx = t49;

    // 0x1812aa81b: add rdx, rcx
    rdx = t50;

    // 0x1812aa822: sub r8, r13
    r8 = t51;

    // 0x1812aa825: mov r10, r11
    r10 = v4236;

    // 0x1812aa828: or r10, rbx
    r10 = t52;

    // 0x1812aa82b: imul r8, r10
    r8 = t53;

    // 0x1812aa82f: add r8, r13
    r8 = t54;

    // 0x1812aa836: mov r9, qword ptr [rbp - 0x68]
    r9 = v2831;

    // 0x1812aa83a: sub r9, r14
    r9 = t55;

    // 0x1812aa83d: imul r9, r10
    r9 = t56;

    // 0x1812aa841: mov r15, qword ptr [rbp - 0x60]
    r15 = v2997;

    // 0x1812aa852: mov r13, rdx
    r13 = v4445;

    // 0x1812aa855: xor r13, rdi
    r13 = v4447;

    // 0x1812aa85c: mov rcx, r13
    rcx = v4458;

    // 0x1812aa863: mov rax, r13
    rax = v4458;

    // 0x1812aa86d: add r9, r14
    r9 = t57;

    // 0x1812aa881: mov r8, rdx
    r8 = v4445;

    // 0x1812aa884: xor r8, rdi
    r8 = v4506;

    // 0x1812aa88b: mov rcx, r8
    rcx = v4517;

    // 0x1812aa892: mov r13, r8
    r13 = v4517;

    // 0x1812aa8bd: mov rsi, rdx
    rsi = v4445;

    // 0x1812aa8c0: xor rsi, rdi
    rsi = v4573;

    // 0x1812aa8c7: mov rcx, rsi
    rcx = v4584;

    // 0x1812aa8ce: mov r13, rsi
    r13 = v4584;

    // 0x1812aa8f9: xor rdx, rsi
    rdx = v4640;

    // 0x1812aa900: mov rcx, rdx
    rcx = v4649;

    // 0x1812aa907: mov r13, rdx
    r13 = v4649;

    // 0x1812aa911: or rdi, r8
    rdi = v4566;

    // 0x1812aa92d: or rax, rdi
    rax = v4678;

    // 0x1812aa93a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3466;

    // 0x1812aa93e: mov rcx, qword ptr [rax + rcx]
    rcx = v2950;

    // 0x1812aa942: mov r14, qword ptr [rbp - 0x38]
    r14 = v4370;

    // 0x1812aa94a: mov rax, qword ptr [rbp - 0x20]
    rax = v4410;

    // 0x1812aa95e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2846;

    // 0x1812aa962: mov rax, rsi
    rax = v4771;

    // 0x1812aa965: and rax, 0xffffffffffffff00
    rax = t58;

    // 0x1812aa96b: or rdx, rax
    rdx = t59;

    // 0x1812aa978: imul rax, rdx
    rax = t60;

    // 0x1812aa97c: mov r8, qword ptr [rbp - 0x50]
    r8 = v3087;

    // 0x1812aa980: sub rax, r8
    rax = t61;

    // 0x1812aa983: imul rax, rbx
    rax = v4797;

    // 0x1812aa987: mov rdx, rsi
    rdx = v4771;

    // 0x1812aa98a: mov rdi, rsi
    rdi = v4771;

    // 0x1812aa98d: sub rdx, r8
    rdx = t62;

    // 0x1812aa990: sub rdx, rax
    rdx = t63;

    // 0x1812aa993: imul rdx, r11
    rdx = t64;

    // 0x1812aa997: add rdx, rax
    rdx = t65;

    // 0x1812aa99a: add rdx, r8
    rdx = t66;

    // 0x1812aa9a5: mov rax, qword ptr [rbp - 0x70]
    rax = v2958;

    // 0x1812aa9a9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4201;

    // 0x1812aa9b0: imul rax, r10
    rax = t67;

    // 0x1812aa9b4: add rax, rdx
    rax = t68;

    // 0x1812aa9bf: mov rax, qword ptr [rbp - 0x78]
    rax = v2971;

    // 0x1812aa9c3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4184;

    // 0x1812aa9c7: sub rax, rdx
    rax = t69;

    // 0x1812aa9ca: imul rax, r10
    rax = t70;

    // 0x1812aa9ce: add rax, rdx
    rax = t71;

    // 0x1812aa9d9: mov rax, qword ptr [rbp - 0x88]
    rax = v2984;

    // 0x1812aa9e0: mov rdx, qword ptr [rbp - 8]
    rdx = v4216;

    // 0x1812aa9e4: sub rax, rdx
    rax = t72;

    // 0x1812aa9e7: imul rax, r10
    rax = t73;

    // 0x1812aa9eb: add rax, rdx
    rax = t74;

    // 0x1812aa9f6: mov eax, edi
    rax = t75;

    // 0x1812aa9f8: sub r15, rax
    r15 = t76;

    // 0x1812aa9fb: imul r15, r10
    r15 = t77;

    // 0x1812aa9ff: add r15, rax
    r15 = t78;

    // 0x1812aaa0a: mov rax, qword ptr [rbp - 0x90]
    rax = v3010;

    // 0x1812aaa11: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4163;

    // 0x1812aaa15: sub rax, rdx
    rax = t79;

    // 0x1812aaa18: imul rax, r10
    rax = t80;

    // 0x1812aaa1c: add rax, rdx
    rax = t81;

    // 0x1812aaa27: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x1812aaa3b: imul rax, rbx
    rax = v5046;

    // 0x1812aaa77: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2818;

    // 0x1812aaa97: imul rax, rbx
    rax = v5138;

    // 0x1812aaaa5: imul rbx, rcx
    rbx = v5144;

    // 0x1812aaab6: imul rcx, r11
    rcx = t82;

    // 0x1812aaabd: add rax, rcx
    rax = t83;

    // 0x1812aaaca: add rcx, rax
    rcx = t84;

    // 0x1812aaacd: add rcx, r14
    rcx = t85;

    // 0x1812aaad7: pop rbp
    rbp = v2057;

    // 0x1807bfe37: mov rbp, rsp
    rbp = v5211;

    // 0x1807bfe41: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1807bfe49: mov r10, qword ptr [r12 + 0x170]
    r10 = v4980;

    // 0x1807bfe58: mov rdi, qword ptr [r12 + 0x198]
    rdi = v5058;

    // 0x1807bfe9f: mov rdx, r13
    rdx = v5311;

    // 0x1807bfeb6: add r9, rcx
    r9 = v5303;

    // 0x1807bff0b: mov ecx, r10d
    rcx = t86;

    // 0x1807bff18: mov r11, rcx
    r11 = v5438;

    // 0x1807bff1b: mov rdi, rcx
    rdi = v5438;

    // 0x1807bff1e: xor r11, r10
    r11 = t87;

    // 0x1807bff21: imul r11, r10
    r11 = t88;

    // 0x1807bff25: mov rcx, r11
    rcx = v5453;

    // 0x1807bff28: shr rcx, 0x3c
    rcx = t89;

    // 0x1807bff2c: mov rdx, r11
    rdx = v5453;

    // 0x1807bff2f: shr rdx, 0x20
    rdx = t90;

    // 0x1807bff33: shr rdx, cl
    rdx = t91;

    // 0x1807bff36: xor rdx, r11
    rdx = t92;

    // 0x1807bff43: mov r14, rdi
    r14 = v5444;

    // 0x1807bff46: mov r15, rdi
    r15 = v5444;

    // 0x1807bff49: xor r14, rbx
    r14 = t93;

    // 0x1807bff4c: imul r14, rbx
    r14 = t94;

    // 0x1807bff50: mov rcx, r14
    rcx = v5502;

    // 0x1807bff53: shr rcx, 0x3c
    rcx = t95;

    // 0x1807bff57: mov r11, r14
    r11 = v5502;

    // 0x1807bff5a: shr r11, 0x20
    r11 = t96;

    // 0x1807bff5e: shr r11, cl
    r11 = t97;

    // 0x1807bff61: imul rdx, r10
    rdx = t98;

    // 0x1807bff65: xor r11, r14
    r11 = t99;

    // 0x1807bff68: imul r11, rbx
    r11 = t100;

    // 0x1807bff6c: xor r11, rdx
    r11 = t101;

    // 0x1807bff6f: mov rdi, rdx
    rdi = v5531;

    // 0x1807bff7c: mov rbx, r15
    rbx = v5493;

    // 0x1807bff83: xor rbx, r10
    rbx = t102;

    // 0x1807bff86: imul rbx, r10
    rbx = t103;

    // 0x1807bff8a: mov rcx, rbx
    rcx = v5577;

    // 0x1807bff8d: shr rcx, 0x3c
    rcx = t104;

    // 0x1807bff91: mov r14, rbx
    r14 = v5577;

    // 0x1807bff94: shr r14, 0x20
    r14 = t105;

    // 0x1807bff98: shr r14, cl
    r14 = t106;

    // 0x1807bffa5: xor rcx, r11
    rcx = t107;

    // 0x1807bffa8: mov rdx, rcx
    rdx = v5608;

    // 0x1807bffaf: xor r14, rbx
    r14 = t108;

    // 0x1807bffb2: imul r14, r10
    r14 = t109;

    // 0x1807bffb6: xor r14, rdi
    r14 = t110;

    // 0x1807bffc7: xor rcx, r14
    rcx = t111;

    // 0x1807bffd3: or rcx, rdx
    rcx = t112;

    // 0x1807bffd6: sete bl
    rbx = t113;

    // 0x1807bffe3: mov rdx, r12
    rdx = v2673;

    // 0x1807bffe6: mov r12, r15
    r12 = v5493;

    // 0x1807bffe9: xor r12, r11
    r12 = t114;

    // 0x1807bffec: imul r12, r11
    r12 = t115;

    // 0x1807bfff0: mov rcx, r12
    rcx = v5714;

    // 0x1807bfff3: shr rcx, 0x3c
    rcx = t116;

    // 0x1807bfff7: mov r14, r12
    r14 = v5714;

    // 0x1807bfffa: shr r14, 0x20
    r14 = t117;

    // 0x1807bfffe: shr r14, cl
    r14 = t118;

    // 0x1807c0008: mov rcx, qword ptr [rdx]
    rcx = v4732;

    // 0x1807c0012: mov r15, qword ptr [rdx + 8]
    r15 = v4745;

    // 0x1807c0016: mov rcx, qword ptr [rdx + 0x38]
    rcx = v2050;

    // 0x1807c001e: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1807c0029: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x1807c0031: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x1807c003f: mov rcx, qword ptr [rdx + 0xa0]
    rcx = v2055;

    // 0x1807c004d: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v4487;

    // 0x1807c005b: mov rcx, qword ptr [rdx + 0xc8]
    rcx = v2051;

    // 0x1807c0069: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v4841;

    // 0x1807c0077: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v4876;

    // 0x1807c0085: mov rcx, qword ptr [rdx + 0x120]
    rcx = v4911;

    // 0x1807c0093: mov rcx, qword ptr [rdx + 0x178]
    rcx = v5015;

    // 0x1807c00ac: xor r14, r12
    r14 = t119;

    // 0x1807c00af: imul r14, r11
    r14 = t120;

    // 0x1807c00b3: xor r14, rdi
    r14 = t121;

    // 0x1807c00c0: xor rcx, r14
    rcx = t122;

    // 0x1807c00cf: sete cl
    rcx = t123;

    // 0x1807c00d2: and ecx, ebx
    rcx = t124;

    // 0x1807c00d4: mov rdi, rcx
    rdi = v5959;

    // 0x1807c00e1: mov r13, qword ptr [rbp - 0x40]
    r13 = v5248;

    // 0x1807c00f8: imul rsi, rdi
    rsi = t125;

    // 0x1807c00fc: mov r10, rdi
    r10 = v5966;

    // 0x1807c0103: add rsi, r8
    rsi = t126;

    // 0x1807c0106: mov rdi, rsi
    rdi = v6014;

    // 0x1807c0112: mov rax, r15
    rax = v5767;

    // 0x1807c0115: shr rax, cl
    rax = t127;

    // 0x1807c0129: mov rbx, rdx
    rbx = v5914;

    // 0x1807c012c: mov r9, rdx
    r9 = v5914;

    // 0x1807c012f: xor r9, rax
    r9 = v6061;

    // 0x1807c0136: mov rcx, r9
    rcx = v6074;

    // 0x1807c013d: mov rdx, r9
    rdx = v6074;

    // 0x1807c0147: imul r11, r10
    r11 = t128;

    // 0x1807c014b: add r11, r8
    r11 = t129;

    // 0x1807c014e: mov r12, r11
    r12 = v6107;

    // 0x1807c0162: mov r9, rbx
    r9 = v6063;

    // 0x1807c0165: mov rsi, rbx
    rsi = v6063;

    // 0x1807c0168: xor r9, rax
    r9 = v6128;

    // 0x1807c016f: mov rcx, r9
    rcx = v6141;

    // 0x1807c0176: mov r8, r9
    r8 = v6141;

    // 0x1807c018a: xor rbx, r11
    rbx = v6170;

    // 0x1807c0191: mov rcx, rbx
    rcx = v6179;

    // 0x1807c0198: mov r14, rbx
    r14 = v6179;

    // 0x1807c01d1: mov r11, rsi
    r11 = v6132;

    // 0x1807c01d4: xor r11, rax
    r11 = v6246;

    // 0x1807c01db: mov rcx, r11
    rcx = v6268;

    // 0x1807c01e2: mov rbx, r11
    rbx = v6268;

    // 0x1807c0203: mov rax, qword ptr [rbp - 0x28]
    rax = v5387;

    // 0x1807c0243: mov r11, rsi
    r11 = v6132;

    // 0x1807c0246: xor r11, r9
    r11 = v6400;

    // 0x1807c024d: mov rcx, r11
    rcx = v6411;

    // 0x1807c0254: mov r14, r11
    r14 = v6411;

    // 0x1807c027f: mov rdx, rcx
    rdx = v6472;

    // 0x1807c0293: mov rsi, r15
    rsi = v5767;

    // 0x1807c0296: mov rbx, r15
    rbx = v5767;

    // 0x1807c0299: xor rbx, r8
    rbx = t130;

    // 0x1807c029c: imul rbx, r8
    rbx = t131;

    // 0x1807c02a0: mov rcx, rbx
    rcx = v6505;

    // 0x1807c02a3: shr rcx, 0x3c
    rcx = t132;

    // 0x1807c02a7: mov r9, rbx
    r9 = v6505;

    // 0x1807c02aa: shr r9, 0x20
    r9 = t133;

    // 0x1807c02ae: shr r9, cl
    r9 = t134;

    // 0x1807c02bb: mov r12, r15
    r12 = v5767;

    // 0x1807c02be: xor r12, r14
    r12 = t135;

    // 0x1807c02c1: imul r12, r14
    r12 = t136;

    // 0x1807c02c5: mov rcx, r12
    rcx = v6545;

    // 0x1807c02c8: shr rcx, 0x3c
    rcx = t137;

    // 0x1807c02cc: mov r11, r12
    r11 = v6545;

    // 0x1807c02cf: shr r11, 0x20
    r11 = t138;

    // 0x1807c02d3: shr r11, cl
    r11 = t139;

    // 0x1807c02d6: xor r9, rbx
    r9 = t140;

    // 0x1807c02d9: imul r9, r8
    r9 = t141;

    // 0x1807c02dd: xor r11, r12
    r11 = t142;

    // 0x1807c02e0: imul r11, r14
    r11 = t143;

    // 0x1807c02e4: xor r9, r11
    r9 = t144;

    // 0x1807c02f1: xor r8, r9
    r8 = t145;

    // 0x1807c02fe: mov rbx, r15
    rbx = v5767;

    // 0x1807c0301: xor rbx, r9
    rbx = t146;

    // 0x1807c0304: imul rbx, r9
    rbx = t147;

    // 0x1807c0308: mov rcx, rbx
    rcx = v6623;

    // 0x1807c030b: shr rcx, 0x3c
    rcx = t148;

    // 0x1807c030f: mov r14, rbx
    r14 = v6623;

    // 0x1807c0312: shr r14, 0x20
    r14 = t149;

    // 0x1807c0316: shr r14, cl
    r14 = t150;

    // 0x1807c0319: xor r14, rbx
    r14 = t151;

    // 0x1807c031c: imul r14, r9
    r14 = t152;

    // 0x1807c0320: xor r14, r11
    r14 = t153;

    // 0x1807c032d: xor rbx, r14
    rbx = t154;

    // 0x1807c033a: mov r14, r15
    r14 = v5767;

    // 0x1807c0344: xor r14, r9
    r14 = t155;

    // 0x1807c0347: imul r14, r9
    r14 = t156;

    // 0x1807c034b: mov rcx, r14
    rcx = v6701;

    // 0x1807c034e: shr rcx, 0x3c
    rcx = t157;

    // 0x1807c0352: mov r12, r14
    r12 = v6701;

    // 0x1807c0355: shr r12, 0x20
    r12 = t158;

    // 0x1807c0359: shr r12, cl
    r12 = t159;

    // 0x1807c035c: or rbx, r8
    rbx = t160;

    // 0x1807c035f: xor r12, r14
    r12 = t161;

    // 0x1807c0362: imul r12, r9
    r12 = t162;

    // 0x1807c0366: xor r12, r11
    r12 = t163;

    // 0x1807c0373: xor rcx, r12
    rcx = t164;

    // 0x1807c037d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5290;

    // 0x1807c0394: mov r8, r15
    r8 = v6790;

    // 0x1807c0397: sub r8, rax
    r8 = v6792;

    // 0x1807c03a1: or rcx, rbx
    rcx = t165;

    // 0x1807c03a4: sete r13b
    r13 = t166;

    // 0x1807c03b2: mov r12, rsi
    r12 = v6494;

    // 0x1807c03b5: xor r12, r14
    r12 = t167;

    // 0x1807c03b8: imul r12, r14
    r12 = t168;

    // 0x1807c03bc: mov rcx, r12
    rcx = v6833;

    // 0x1807c03bf: shr rcx, 0x3c
    rcx = t169;

    // 0x1807c03c3: mov rbx, r12
    rbx = v6833;

    // 0x1807c03c6: shr rbx, 0x20
    rbx = t170;

    // 0x1807c03ca: shr rbx, cl
    rbx = t171;

    // 0x1807c03cd: xor rbx, r12
    rbx = t172;

    // 0x1807c03d0: imul rbx, r14
    rbx = t173;

    // 0x1807c03d4: xor rbx, r11
    rbx = t174;

    // 0x1807c03d7: add r8, rax
    r8 = v6764;

    // 0x1807c03da: sub rbx, r8
    rbx = v6873;

    // 0x1807c03e7: mov rax, qword ptr [rbp - 0x38]
    rax = v5493;

    // 0x1807c03eb: mov r12, rax
    r12 = v6898;

    // 0x1807c03ee: xor r12, r14
    r12 = t175;

    // 0x1807c03f1: imul r12, r14
    r12 = t176;

    // 0x1807c03f5: mov rcx, r12
    rcx = v6909;

    // 0x1807c03f8: shr rcx, 0x3c
    rcx = t177;

    // 0x1807c03fc: mov r11, r12
    r11 = v6909;

    // 0x1807c03ff: shr r11, 0x20
    r11 = t178;

    // 0x1807c0403: shr r11, cl
    r11 = t179;

    // 0x1807c0410: add r10, rbx
    r10 = t180;

    // 0x1807c0413: xor r11, r12
    r11 = t181;

    // 0x1807c0416: imul r11, r14
    r11 = t182;

    // 0x1807c0424: mov r14, rax
    r14 = v6898;

    // 0x1807c0427: mov rdx, rax
    rdx = v6898;

    // 0x1807c042a: xor r14, rbx
    r14 = t183;

    // 0x1807c042d: imul r14, rbx
    r14 = t184;

    // 0x1807c0431: mov rcx, r14
    rcx = v6972;

    // 0x1807c0434: shr rcx, 0x3c
    rcx = t185;

    // 0x1807c0438: mov r12, r14
    r12 = v6972;

    // 0x1807c043b: shr r12, 0x20
    r12 = t186;

    // 0x1807c043f: shr r12, cl
    r12 = t187;

    // 0x1807c0442: xor r12, r14
    r12 = t188;

    // 0x1807c0445: imul r12, rbx
    r12 = t189;

    // 0x1807c0449: mov rax, rdi
    rax = v6770;

    // 0x1807c045a: xor r12, r11
    r12 = t190;

    // 0x1807c0467: xor rbx, r12
    rbx = t191;

    // 0x1807c0478: mov r12, rdx
    r12 = v6963;

    // 0x1807c047b: xor r12, r14
    r12 = t192;

    // 0x1807c047e: imul r12, r14
    r12 = t193;

    // 0x1807c0482: mov rcx, r12
    rcx = v7067;

    // 0x1807c0485: shr rcx, 0x3c
    rcx = t194;

    // 0x1807c0489: mov r13, r12
    r13 = v7067;

    // 0x1807c048c: shr r13, 0x20
    r13 = t195;

    // 0x1807c0490: shr r13, cl
    r13 = t196;

    // 0x1807c0493: xor r13, r12
    r13 = t197;

    // 0x1807c0496: imul r13, r14
    r13 = t198;

    // 0x1807c049a: xor r13, r11
    r13 = t199;

    // 0x1807c04a7: xor rcx, r13
    rcx = t200;

    // 0x1807c04ae: or rcx, rbx
    rcx = t201;

    // 0x1807c04b1: sete bl
    rbx = t202;

    // 0x1807c04be: mov r12, rdx
    r12 = v6963;

    // 0x1807c04c1: mov rsi, rdx
    rsi = v6963;

    // 0x1807c04c4: xor r12, r14
    r12 = t203;

    // 0x1807c04c7: imul r12, r14
    r12 = t204;

    // 0x1807c04cb: mov rcx, r12
    rcx = v7149;

    // 0x1807c04ce: shr rcx, 0x3c
    rcx = t205;

    // 0x1807c04d2: mov r13, r12
    r13 = v7149;

    // 0x1807c04d5: shr r13, 0x20
    r13 = t206;

    // 0x1807c04d9: shr r13, cl
    r13 = t207;

    // 0x1807c04dc: xor r13, r12
    r13 = t208;

    // 0x1807c04df: imul r13, r14
    r13 = t209;

    // 0x1807c04e5: mov rdx, rax
    rdx = v7189;

    // 0x1807c04e8: xor r13, r11
    r13 = t210;

    // 0x1807c04fa: sete al
    rax = t211;

    // 0x1807c04fd: setne r14b
    r14 = t212;

    // 0x1807c050b: mov r13, rsi
    r13 = v7140;

    // 0x1807c050e: xor r13, r12
    r13 = t213;

    // 0x1807c0511: imul r13, r12
    r13 = t214;

    // 0x1807c0515: mov rcx, r13
    rcx = v7237;

    // 0x1807c0518: shr rcx, 0x3c
    rcx = t215;

    // 0x1807c051c: mov rbx, r13
    rbx = v7237;

    // 0x1807c051f: shr rbx, 0x20
    rbx = t216;

    // 0x1807c0523: shr rbx, cl
    rbx = t217;

    // 0x1807c052f: xor rbx, r13
    rbx = t218;

    // 0x1807c0532: imul rbx, r12
    rbx = t219;

    // 0x1807c0536: xor rbx, r11
    rbx = t220;

    // 0x1807c0539: add r10, r8
    r10 = v6880;

    // 0x1807c053c: sub rbx, r10
    rbx = v7297;

    // 0x1807c0549: mov r12, rsi
    r12 = v7140;

    // 0x1807c054c: xor r12, r8
    r12 = t221;

    // 0x1807c054f: imul r12, r8
    r12 = t222;

    // 0x1807c0553: mov rcx, r12
    rcx = v7331;

    // 0x1807c0556: shr rcx, 0x3c
    rcx = t223;

    // 0x1807c055a: mov rsi, r12
    rsi = v7331;

    // 0x1807c055d: shr rsi, 0x20
    rsi = t224;

    // 0x1807c0561: shr rsi, cl
    rsi = t225;

    // 0x1807c056e: add r11, rbx
    r11 = t226;

    // 0x1807c0571: xor rsi, r12
    rsi = t227;

    // 0x1807c0574: imul rsi, r8
    rsi = t228;

    // 0x1807c0578: xor rsi, qword ptr [rbp - 0x18]
    rsi = t229;

    // 0x1807c0580: mov r9, qword ptr [rbp - 0x28]
    r9 = v5387;

    // 0x1807c0592: sub r15, rax
    r15 = v6790;

    // 0x1807c05a0: sub rsi, r10
    rsi = v7381;

    // 0x1807c05a3: sub rsi, r11
    rsi = v7441;

    // 0x1807c05a6: sub rsi, r15
    rsi = v7449;

    // 0x1807c05b3: add rdi, rsi
    rdi = t230;

    // 0x1807c05c0: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5235;

    // 0x1807c05c7: mov r12, rdx
    r12 = v7477;

    // 0x1807c05ca: xor r12, rbx
    r12 = t231;

    // 0x1807c05cd: imul r12, rbx
    r12 = t232;

    // 0x1807c05d1: mov rcx, r12
    rcx = v7488;

    // 0x1807c05d4: shr rcx, 0x3c
    rcx = t233;

    // 0x1807c05d8: mov r8, r12
    r8 = v7488;

    // 0x1807c05db: shr r8, 0x20
    r8 = t234;

    // 0x1807c05df: shr r8, cl
    r8 = t235;

    // 0x1807c05ec: mov rsi, rdx
    rsi = v7477;

    // 0x1807c05ef: xor rsi, r13
    rsi = t236;

    // 0x1807c05f2: imul rsi, r13
    rsi = t237;

    // 0x1807c05f6: mov rcx, rsi
    rcx = v7528;

    // 0x1807c05f9: shr rcx, 0x3c
    rcx = t238;

    // 0x1807c05fd: mov rax, rsi
    rax = v7528;

    // 0x1807c0600: shr rax, 0x20
    rax = t239;

    // 0x1807c0604: shr rax, cl
    rax = t240;

    // 0x1807c0607: xor r8, r12
    r8 = t241;

    // 0x1807c060a: imul r8, rbx
    r8 = t242;

    // 0x1807c060e: xor rax, rsi
    rax = t243;

    // 0x1807c0611: imul rax, r13
    rax = t244;

    // 0x1807c0615: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5966;

    // 0x1807c0624: xor r8, rax
    r8 = t245;

    // 0x1807c0636: sete bl
    rbx = t246;

    // 0x1807c0646: mov r8, rdx
    r8 = v7477;

    // 0x1807c0649: xor r8, rsi
    r8 = t247;

    // 0x1807c064c: imul r8, rsi
    r8 = t248;

    // 0x1807c0650: mov rcx, r8
    rcx = v7647;

    // 0x1807c0653: shr rcx, 0x3c
    rcx = t249;

    // 0x1807c0657: mov r12, r8
    r12 = v7647;

    // 0x1807c065a: shr r12, 0x20
    r12 = t250;

    // 0x1807c065e: shr r12, cl
    r12 = t251;

    // 0x1807c0661: xor r12, r8
    r12 = t252;

    // 0x1807c0664: imul r12, rsi
    r12 = t253;

    // 0x1807c0668: xor r12, rax
    r12 = t254;

    // 0x1807c067b: sete r8b
    r8 = t255;

    // 0x1807c0689: mov r12, rdx
    r12 = v7477;

    // 0x1807c068c: xor r12, rsi
    r12 = t256;

    // 0x1807c068f: imul r12, rsi
    r12 = t257;

    // 0x1807c0693: mov rcx, r12
    rcx = v7724;

    // 0x1807c0696: shr rcx, 0x3c
    rcx = t258;

    // 0x1807c069a: mov r13, r12
    r13 = v7724;

    // 0x1807c069d: shr r13, 0x20
    r13 = t259;

    // 0x1807c06a1: shr r13, cl
    r13 = t260;

    // 0x1807c06a4: xor r13, r12
    r13 = t261;

    // 0x1807c06a7: imul r13, rsi
    r13 = t262;

    // 0x1807c06ab: xor r13, rax
    r13 = t263;

    // 0x1807c06c0: sete cl
    rcx = t264;

    // 0x1807c06c3: and ecx, r8d
    rcx = t265;

    // 0x1807c06c8: mov rbx, rcx
    rbx = v7793;

    // 0x1807c06d5: mov r8, rdx
    r8 = v7477;

    // 0x1807c06d8: xor r8, rsi
    r8 = t266;

    // 0x1807c06db: imul r8, rsi
    r8 = t267;

    // 0x1807c06df: mov rcx, r8
    rcx = v7813;

    // 0x1807c06e2: shr rcx, 0x3c
    rcx = t268;

    // 0x1807c06e6: mov rdx, r8
    rdx = v7813;

    // 0x1807c06e9: shr rdx, 0x20
    rdx = t269;

    // 0x1807c06ed: shr rdx, cl
    rdx = t270;

    // 0x1807c06f0: xor rdx, r8
    rdx = t271;

    // 0x1807c06f3: imul rdx, rsi
    rdx = t272;

    // 0x1807c06f7: xor rdx, rax
    rdx = t273;

    // 0x1807c0701: mov rax, rdx
    rax = v7853;

    // 0x1807c0704: sub rax, r10
    rax = v7871;

    // 0x1807c0707: sub rax, r11
    rax = v7873;

    // 0x1807c070a: sub rax, r15
    rax = v7881;

    // 0x1807c070d: sub rax, rdi
    rax = v7889;

    // 0x1807c071a: add rcx, rax
    rcx = t274;

    // 0x1807c071d: mov rax, qword ptr [rbp - 0x80]
    rax = v7403;

    // 0x1807c0721: add rax, qword ptr [rbp - 0xc8]
    rax = v5754;

    // 0x1807c0728: add rax, r15
    rax = v7917;

    // 0x1807c072b: add rax, rdi
    rax = v7925;

    // 0x1807c0732: add rax, rcx
    rax = v7933;

    // 0x1807c0739: mov rax, qword ptr [rbp - 0xe0]
    rax = v5936;

    // 0x1807c0740: or rax, qword ptr [rbp - 0x50]
    rax = t275;

    // 0x1807c0744: mov r11, qword ptr [rbp - 0x90]
    r11 = v5767;

    // 0x1807c074b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v6043;

    // 0x1807c0752: sub r11, r10
    r11 = t276;

    // 0x1807c0755: or rax, qword ptr [rbp - 0x58]
    rax = t277;

    // 0x1807c0759: setne al
    rax = t278;

    // 0x1807c0766: mov r15, qword ptr [rbp - 0x38]
    r15 = v5493;

    // 0x1807c076a: mov r9, r15
    r9 = v7996;

    // 0x1807c076d: xor r9, rdi
    r9 = t279;

    // 0x1807c0770: imul r9, rdi
    r9 = t280;

    // 0x1807c0774: mov rcx, r9
    rcx = v8007;

    // 0x1807c0777: shr rcx, 0x3c
    rcx = t281;

    // 0x1807c077b: mov r8, r9
    r8 = v8007;

    // 0x1807c077e: shr r8, 0x20
    r8 = t282;

    // 0x1807c0782: shr r8, cl
    r8 = t283;

    // 0x1807c078f: xor r15, rdx
    r15 = t284;

    // 0x1807c0792: imul r15, rdx
    r15 = t285;

    // 0x1807c0796: mov rcx, r15
    rcx = v8045;

    // 0x1807c0799: shr rcx, 0x3c
    rcx = t286;

    // 0x1807c079d: mov rsi, r15
    rsi = v8045;

    // 0x1807c07a0: shr rsi, 0x20
    rsi = t287;

    // 0x1807c07a4: shr rsi, cl
    rsi = t288;

    // 0x1807c07a7: xor r8, r9
    r8 = t289;

    // 0x1807c07aa: imul r8, rdi
    r8 = t290;

    // 0x1807c07ae: xor rsi, r15
    rsi = t291;

    // 0x1807c07b1: imul rsi, rdx
    rsi = t292;

    // 0x1807c07b5: xor rsi, r8
    rsi = t293;

    // 0x1807c07b8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7424;

    // 0x1807c07bf: or cl, byte ptr [rbp - 2]
    rcx = t294;

    // 0x1807c07c2: or r14b, byte ptr [rbp - 1]
    r14 = t295;

    // 0x1807c07c6: or r14b, cl
    r14 = t296;

    // 0x1807c07d3: xor rcx, rsi
    rcx = t297;

    // 0x1807c07d6: mov r8, qword ptr [rbp - 0x68]
    r8 = v5769;

    // 0x1807c07da: sub r8, rcx
    r8 = t298;

    // 0x1807c07e7: add r8, rdx
    r8 = t299;

    // 0x1807c07ea: movzx edi, r14b
    rdi = t300;

    // 0x1807c07ee: imul rdi, r8
    rdi = t301;

    // 0x1807c07f2: mov r9, qword ptr [rbp - 0x60]
    r9 = v5899;

    // 0x1807c07f6: sub r9, rdi
    r9 = t302;

    // 0x1807c07f9: sub r9, rcx
    r9 = t303;

    // 0x1807c07fc: add r9, rdx
    r9 = t304;

    // 0x1807c07ff: sub r8, rdi
    r8 = t305;

    // 0x1807c0802: add rdi, rcx
    rdi = t306;

    // 0x1807c080a: sub r8, r9
    r8 = v8196;

    // 0x1807c080d: add rdi, r9
    rdi = v8204;

    // 0x1807c081a: add rcx, rdi
    rcx = t307;

    // 0x1807c0825: add rcx, r8
    rcx = v8234;

    // 0x1807c0836: xor rcx, rsi
    rcx = t308;

    // 0x1807c0843: add rsi, rcx
    rsi = t309;

    // 0x1807c0846: or al, byte ptr [rbp - 0x78]
    rax = t310;

    // 0x1807c0849: movzx eax, al
    rax = t311;

    // 0x1807c084c: or rax, rbx
    rax = v8304;

    // 0x1807c0853: imul r11, rax
    r11 = t312;

    // 0x1807c0857: mov r14, r10
    r14 = v7975;

    // 0x1807c085a: add r11, r10
    r11 = t313;

    // 0x1807c0884: xor r13, qword ptr [rbp - 0xc0]
    r13 = t314;

    // 0x1807c088b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5795;

    // 0x1807c088f: sub rcx, r13
    rcx = t315;

    // 0x1807c089a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v7014;

    // 0x1807c08a1: or r11, qword ptr [rbp - 0xb0]
    r11 = v6772;

    // 0x1807c08a8: mov rax, r11
    rax = v8431;

    // 0x1807c08b5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5860;

    // 0x1807c08bc: mov edi, r8d
    rdi = t316;

    // 0x1807c08bf: and edi, r12d
    rdi = t317;

    // 0x1807c08c2: lea ebx, [rsi + r8]
    rbx = t318;

    // 0x1807c08c6: and ebx, r12d
    rbx = t319;

    // 0x1807c08c9: mov r10, r8
    r10 = v8446;

    // 0x1807c08cc: shr r10, 0x1d
    r10 = t320;

    // 0x1807c08d0: mov edx, r10d
    rdx = t321;

    // 0x1807c08d3: and edx, r12d
    rdx = t322;

    // 0x1807c08d6: mov r9, rsi
    r9 = v8287;

    // 0x1807c08d9: shr r9, 0x1d
    r9 = t323;

    // 0x1807c08e1: seta cl
    rcx = t324;

    // 0x1807c08eb: mov r15, qword ptr [rbp - 0x48]
    r15 = v6326;

    // 0x1807c08f3: add r9d, ecx
    r9 = t325;

    // 0x1807c08f6: add r10d, r9d
    r10 = t326;

    // 0x1807c08f9: mov edi, r10d
    rdi = t326;

    // 0x1807c08fc: shl r10, 0x1d
    r10 = t327;

    // 0x1807c0900: or rbx, r10
    rbx = t328;

    // 0x1807c0903: shr r8, 0x3a
    r8 = t329;

    // 0x1807c0907: shr rsi, 0x3a
    rsi = t330;

    // 0x1807c090b: add sil, r8b
    rsi = t331;

    // 0x1807c090e: and edi, r12d
    rdi = t332;

    // 0x1807c0913: seta dl
    rdx = t333;

    // 0x1807c091d: sete dil
    rdi = t334;

    // 0x1807c0921: and cl, dil
    rcx = t335;

    // 0x1807c0924: or cl, dl
    rcx = t336;

    // 0x1807c0926: add cl, sil
    rcx = t337;

    // 0x1807c0929: movzx ecx, cl
    rcx = t338;

    // 0x1807c092c: shl rcx, 0x3a
    rcx = t339;

    // 0x1807c093a: and rbx, rdx
    rbx = t340;

    // 0x1807c093d: or rbx, rcx
    rbx = t341;

    // 0x1807c0940: lea rcx, [rax + r13]
    rcx = v8390;

    // 0x1807c0948: mov r15, rbx
    r15 = v8656;

    // 0x1807c094b: sub r15, rcx
    r15 = t342;

    // 0x1807c0953: add rax, r15
    rax = v8686;

    // 0x1807c0956: mov r9, qword ptr [rbp - 0x10]
    r9 = v8399;

    // 0x1807c095a: sub r9, rax
    r9 = v8698;

    // 0x1807c0966: mov r12, qword ptr [rbp - 0x90]
    r12 = v5767;

    // 0x1807c096d: mov eax, r12d
    rax = t343;

    // 0x1807c0975: and eax, edx
    rax = t344;

    // 0x1807c097a: mov eax, r12d
    rax = t345;

    // 0x1807c097d: neg eax
    rax = t346;

    // 0x1807c097f: and eax, edx
    rax = t347;

    // 0x1807c0981: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5821;

    // 0x1807c0988: mov r10d, ecx
    r10 = t348;

    // 0x1807c098b: sub r10d, r12d
    r10 = t349;

    // 0x1807c098e: and r10d, edx
    r10 = t350;

    // 0x1807c0991: mov rdi, rcx
    rdi = v8765;

    // 0x1807c0994: mov r8, rcx
    r8 = v8765;

    // 0x1807c0997: shr rdi, 0x1d
    rdi = t351;

    // 0x1807c099b: mov r14, r12
    r14 = v8723;

    // 0x1807c099e: shr r14, 0x1d
    r14 = t352;

    // 0x1807c09a8: seta r13b
    r13 = t353;

    // 0x1807c09b0: setne cl
    rcx = t354;

    // 0x1807c09b3: lea edx, [r14 + rcx]
    rdx = t355;

    // 0x1807c09b7: mov eax, edi
    rax = t356;

    // 0x1807c09b9: sub eax, edx
    rax = t357;

    // 0x1807c09bb: add eax, r13d
    rax = t358;

    // 0x1807c09be: mov esi, eax
    rsi = t358;

    // 0x1807c09c0: shl rax, 0x1d
    rax = t359;

    // 0x1807c09c4: or r10, rax
    r10 = t360;

    // 0x1807c09c7: neg edx
    rdx = t361;

    // 0x1807c09ce: and edx, eax
    rdx = t362;

    // 0x1807c09d0: and esi, eax
    rsi = t363;

    // 0x1807c09d2: mov rax, r8
    rax = v8789;

    // 0x1807c09d5: shr rax, 0x3a
    rax = t364;

    // 0x1807c09d9: mov r8, r12
    r8 = v8723;

    // 0x1807c09dc: shr r8, 0x3a
    r8 = t365;

    // 0x1807c09e2: seta sil
    rsi = t366;

    // 0x1807c09e6: add edi, r13d
    rdi = t367;

    // 0x1807c09ef: sete dil
    rdi = t368;

    // 0x1807c09f3: and r13b, dil
    r13 = t369;

    // 0x1807c09f6: or r13b, sil
    r13 = t370;

    // 0x1807c09fb: setne dl
    rdx = t371;

    // 0x1807c09fe: sete sil
    rsi = t372;

    // 0x1807c0a02: and cl, sil
    rcx = t373;

    // 0x1807c0a05: or cl, dl
    rcx = t374;

    // 0x1807c0a07: add cl, r8b
    rcx = t375;

    // 0x1807c0a0a: sub al, cl
    rax = t376;

    // 0x1807c0a0c: add al, r13b
    rax = t377;

    // 0x1807c0a0f: movzx eax, al
    rax = t378;

    // 0x1807c0a12: shl rax, 0x3a
    rax = t379;

    // 0x1807c0a20: and r10, rcx
    r10 = t380;

    // 0x1807c0a23: or r10, rax
    r10 = t381;

    // 0x1807c0a26: mov rax, r10
    rax = v9036;

    // 0x1807c0a29: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8663;

    // 0x1807c0a2d: sub rax, rcx
    rax = t382;

    // 0x1807c0a30: sub rax, r9
    rax = v9047;

    // 0x1807c0a33: sub rax, r15
    rax = v9055;

    // 0x1807c0a36: add r15, rcx
    r15 = v9045;

    // 0x1807c0a39: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8700;

    // 0x1807c0a3d: sub rcx, r9
    rcx = v9079;

    // 0x1807c0a40: add r15, r9
    r15 = v9071;

    // 0x1807c0a48: sub rcx, rax
    rcx = v9081;

    // 0x1807c0a4b: add r15, rax
    r15 = v9089;

    // 0x1807c0a53: add r15, rcx
    r15 = v9109;

    // 0x1807c0a56: mov r13, qword ptr [rbp - 0x100]
    r13 = v5808;

    // 0x1807c0a5d: mov rax, qword ptr [rbp - 0x88]
    rax = v6132;

    // 0x1807c0a64: sub r13, rax
    r13 = v9129;

    // 0x1807c0a6b: add rax, r11
    rax = v9141;

    // 0x1807c0a75: mov r9, qword ptr [rbp - 0x108]
    r9 = v5873;

    // 0x1807c0a7c: sub r9, rax
    r9 = v9164;

    // 0x1807c0a84: add r11, r9
    r11 = v9174;

    // 0x1807c0a87: sub r13, r11
    r13 = v9133;

    // 0x1807c0a8f: mov eax, r12d
    rax = t383;

    // 0x1807c0a92: or eax, ecx
    rax = t384;

    // 0x1807c0a94: add ecx, r12d
    rcx = t385;

    // 0x1807c0a97: neg eax
    rax = t386;

    // 0x1807c0a99: lea esi, [r12 + rax]
    rsi = t387;

    // 0x1807c0a9d: add esi, 0x7fffff
    rsi = t388;

    // 0x1807c0aa8: and ecx, eax
    rcx = t389;

    // 0x1807c0aaa: and esi, eax
    rsi = t390;

    // 0x1807c0aac: mov rdi, r13
    rdi = v9186;

    // 0x1807c0ab9: seta al
    rax = t391;

    // 0x1807c0ac0: seta dl
    rdx = t392;

    // 0x1807c0ac3: mov ecx, eax
    rcx = t393;

    // 0x1807c0ac5: sub ecx, edx
    rcx = t394;

    // 0x1807c0ac7: mov r8, rcx
    r8 = v9299;

    // 0x1807c0aca: shl r8, 0x1d
    r8 = t395;

    // 0x1807c0ace: or rsi, r8
    rsi = t396;

    // 0x1807c0ad1: and r14d, 7
    r14 = t397;

    // 0x1807c0ad5: add eax, r14d
    rax = t398;

    // 0x1807c0ada: seta cl
    rcx = t399;

    // 0x1807c0ae4: mov r11, qword ptr [rbp - 0x110]
    r11 = v5834;

    // 0x1807c0aeb: mov r12, qword ptr [rbp - 0xf0]
    r12 = v6341;

    // 0x1807c0af6: mov r8d, edx
    r8 = t400;

    // 0x1807c0af9: add r8d, r14d
    r8 = t401;

    // 0x1807c0afc: sete r8b
    r8 = t402;

    // 0x1807c0b00: and dl, r8b
    rdx = t403;

    // 0x1807c0b03: or dl, cl
    rdx = t404;

    // 0x1807c0b12: mov rax, qword ptr [rbp - 0x80]
    rax = v7945;

    // 0x1807c0b16: lea rax, [rcx + rax - 0xac90]
    rax = t405;

    // 0x1807c0b22: mov r12, qword ptr [rbp - 0x118]
    r12 = v5703;

    // 0x1807c0b2d: mov rax, qword ptr [rbp - 0x58]
    rax = v8330;

    // 0x1807c0b36: mov rax, qword ptr [rbp - 0x60]
    rax = v8257;

    // 0x1807c0b44: sbb dl, 0
    rdx = t406;

    // 0x1807c0b51: and rsi, rax
    rsi = t407;

    // 0x1807c0b54: neg dl
    rdx = t408;

    // 0x1807c0b56: movzx edx, dl
    rdx = t409;

    // 0x1807c0b59: shl rdx, 0x3a
    rdx = t410;

    // 0x1807c0b5d: mov rax, qword ptr [rbp - 0x88]
    rax = v9145;

    // 0x1807c0b64: sub rsi, rax
    rsi = v9480;

    // 0x1807c0b67: add rsi, rdx
    rsi = t411;

    // 0x1807c0b6a: sub rsi, rdi
    rsi = v9516;

    // 0x1807c0b6d: sub rsi, r9
    rsi = v9524;

    // 0x1807c0b70: add r9, rax
    r9 = v9506;

    // 0x1807c0b73: mov rdx, r13
    rdx = v9186;

    // 0x1807c0b76: sub rdx, rdi
    rdx = v9548;

    // 0x1807c0b79: add r9, rdi
    r9 = v9257;

    // 0x1807c0b7c: mov rax, qword ptr [rbp - 0x20]
    rax = v7581;

    // 0x1807c0b84: sub rdx, rsi
    rdx = v9550;

    // 0x1807c0b87: add r9, rsi
    r9 = v9568;

    // 0x1807c0b8a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7800;

    // 0x1807c0b92: add r9, rdx
    r9 = v9590;

    // 0x1807c0b9d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5821;

    // 0x1807c0ba4: sub rdx, r10
    rdx = t412;

    // 0x1807c0ba7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8306;

    // 0x1807c0bab: imul rdx, rdi
    rdx = t413;

    // 0x1807c0baf: add rdx, r10
    rdx = t414;

    // 0x1807c0bc4: mov r9, qword ptr [rbp - 0x40]
    r9 = v5248;

    // 0x1807c0bd8: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5886;

    // 0x1807c0bdf: xor rsi, r11
    rsi = t415;

    // 0x1807c0be2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5847;

    // 0x1807c0be9: sub rdx, rsi
    rdx = t416;

    // 0x1807c0bec: imul rdx, rdi
    rdx = t417;

    // 0x1807c0bf0: add rdx, rsi
    rdx = t418;

    // 0x1807c0c1f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5860;

    // 0x1807c0c26: imul rsi, r10
    rsi = t419;

    // 0x1807c0c34: mov rdx, r10
    rdx = v9732;

    // 0x1807c0c37: imul rdx, rdi
    rdx = t420;

    // 0x1807c0c3e: imul rdi, r10
    rdi = t421;

    // 0x1807c0c42: add r8, rdx
    r8 = t422;

    // 0x1807c0c45: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6772;

    // 0x1807c0c50: add rsi, r8
    rsi = v9734;

    // 0x1807c0c53: sub rdi, r8
    rdi = v9753;

    // 0x1807c0c56: sub rdx, r8
    rdx = v9742;

    // 0x1807c0c66: mov r9, rdi
    r9 = v9779;

    // 0x1807c0c69: mov r14, qword ptr [rbp - 0xa8]
    r14 = v7014;

    // 0x1807c0c74: sub rdx, r9
    rdx = v9787;

    // 0x1807c0c77: add rbx, rdx
    rbx = t423;

    // 0x1807c0c7a: add r8, rdx
    r8 = t424;

    // 0x1807c0c7d: mov r15, qword ptr [rbp - 0x30]
    r15 = v7268;

    // 0x1807c0c85: add r9, rbx
    r9 = v9838;

    // 0x1807c0c88: sub r8, rbx
    r8 = v9828;

    // 0x1807c0c95: add rdx, r8
    rdx = t425;

    // 0x1807c0c98: add rsi, r9
    rsi = v9771;

    // 0x1807c0c9b: sub rdi, r9
    rdi = v9779;

    // 0x1807c0c9e: mov r8, rdx
    r8 = v9860;

    // 0x1807c0ca1: mov r13, qword ptr [rbp - 0x18]
    r13 = v7424;

    // 0x1807c0ca9: add rsi, r8
    rsi = v9868;

    // 0x1807c0cac: sub rdi, r8
    rdi = v9876;

    // 0x1807c0caf: sub rdx, r8
    rdx = v9860;

    // 0x1807c0cb6: add rsi, rdi
    rsi = v9892;

    // 0x1807c0cb9: sub rdx, rdi
    rdx = v9908;

    // 0x1807c0cc0: add rdx, rsi
    rdx = v9920;

    // 0x1807c0ccb: or r15, r14
    r15 = v9806;

    // 0x1807c0cd8: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6472;

    // 0x1807c0ced: lea rsi, [rdx + rax]
    rsi = v9974;

    // 0x1807c0cf5: sub rdx, rsi
    rdx = v9970;

    // 0x1807c0d02: add rdi, rdx
    rdi = v9990;

    // 0x1807c0d09: sub rdx, rdi
    rdx = v9982;

    // 0x1807c0d0c: lea r9, [rdx + rax]
    r9 = v9974;

    // 0x1807c0d10: mov r8, r13
    r8 = v9886;

    // 0x1807c0d17: or r8, r10
    r8 = v9765;

    // 0x1807c0d24: mov r14, qword ptr [rbp - 0x128]
    r14 = v6356;

    // 0x1807c0d32: or r8, rcx
    r8 = v9588;

    // 0x1807c0d35: or r8, r15
    r8 = v9959;

    // 0x1807c0d38: mov rax, qword ptr [rbp - 0x70]
    rax = v8390;

    // 0x1807c0d3c: sub r11, rax
    r11 = t426;

    // 0x1807c0d3f: mov r13, qword ptr [rbp - 0x20]
    r13 = v7581;

    // 0x1807c0d43: or r8, r13
    r8 = v10067;

    // 0x1807c0d46: or r8, rbx
    r8 = v9968;

    // 0x1807c0d49: mov r15, rbx
    r15 = v9968;

    // 0x1807c0d50: add r11, rax
    r11 = v10057;

    // 0x1807c0d5b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5235;

    // 0x1807c0d62: sub rbx, qword ptr [rbp - 0x78]
    rbx = t427;

    // 0x1807c0d70: add r11, rbx
    r11 = t428;

    // 0x1807c0d77: add r11, qword ptr [rbp - 0x38]
    r11 = v8371;

    // 0x1807c0d83: mov r11, r14
    r11 = v10029;

    // 0x1807c0d86: mov rax, qword ptr [rbp - 0xe8]
    rax = v7853;

    // 0x1807c0d8d: sub rax, r14
    rax = t429;

    // 0x1807c0d90: sub rax, r10
    rax = v10155;

    // 0x1807c0d9d: add r8, rax
    r8 = t430;

    // 0x1807c0da0: add r11, qword ptr [rbp - 0xc8]
    r11 = t431;

    // 0x1807c0da7: add r11, r10
    r11 = v10181;

    // 0x1807c0db4: add r10, r11
    r10 = t432;

    // 0x1807c0db7: mov rax, rcx
    rax = v9588;

    // 0x1807c0dbe: add r10, r8
    r10 = v10199;

    // 0x1807c0dd7: add r8, qword ptr [rbp - 0x130]
    r8 = v5782;

    // 0x1807c0dde: sub rdx, r9
    rdx = v10004;

    // 0x1807c0deb: add r10, rdx
    r10 = v10254;

    // 0x1807c0df2: sub rdx, r10
    rdx = v10246;

    // 0x1807c0dff: add rdx, rcx
    rdx = v10276;

    // 0x1807c0e06: add rsi, r8
    rsi = v10238;

    // 0x1807c0e09: add rsi, rdi
    rsi = v10290;

    // 0x1807c0e0c: add rsi, r9
    rsi = v10298;

    // 0x1807c0e0f: add rsi, r10
    rsi = v10306;

    // 0x1807c0e12: add rsi, rdx
    rsi = v10314;

    // 0x1807c0e22: add rax, qword ptr [rbp - 0x10]
    rax = t433;

    // 0x1807c0e2d: pop rbp
    rbp = v5206;

    // 0x18039f080: mov rsp, r12
    rsp = v9420;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9433;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9446;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9121;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9594;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9629;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v4487;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9692;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9940;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v4876;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10089;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v4946;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10132;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5015;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180198963: mov rdi, rcx
    rdi = v10388;

    // 0x180198970: mov r8, rcx
    r8 = v10388;

    // 0x180198973: imul r8, rax
    r8 = t434;

    // 0x180198977: mov r14, r8
    r14 = v10526;

    // 0x18019897a: shr r14, 0x20
    r14 = t435;

    // 0x18019897e: mov rcx, r8
    rcx = v10526;

    // 0x180198981: shr rcx, 0x3c
    rcx = t436;

    // 0x180198985: shr r14, cl
    r14 = t437;

    // 0x180198988: mov rsi, rdx
    rsi = v10390;

    // 0x18019898b: xor r14, r8
    r14 = t438;

    // 0x18019898e: imul r14, rax
    r14 = t439;

    // 0x180198992: xor r14, rdi
    r14 = t440;

    // 0x18019899f: imul rax, r14
    rax = t441;

    // 0x1801989aa: neg rax
    rax = t442;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t443;

    // 0x1801989c6: neg rax
    rax = t444;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t445;

    // 0x1801989e2: neg rax
    rax = t446;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t447;

    // 0x180198a01: xor r8, rdi
    r8 = t448;

    // 0x180198a04: xor r8, rax
    r8 = t449;

    // 0x180198a11: imul rax, r14
    rax = t450;

    // 0x180198a1c: sub r9, rax
    r9 = t451;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t452;
    *(uint8_t*)0x7fff001fee4e = t453;
    *(uint8_t*)0x7fff001fee4d = t454;
    *(uint8_t*)0x7fff001fee4c = t455;
    *(uint8_t*)0x7fff001fee4b = t456;
    *(uint8_t*)0x7fff001fee4a = t457;
    *(uint8_t*)0x7fff001fee49 = t458;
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
    *(uint8_t*)0x7fff001fee7f = t459;
    *(uint8_t*)0x7fff001fee7e = t460;
    *(uint8_t*)0x7fff001fee7d = t461;
    *(uint8_t*)0x7fff001fee7c = t462;
    *(uint8_t*)0x7fff001fee7b = t463;
    *(uint8_t*)0x7fff001fee7a = t464;
    *(uint8_t*)0x7fff001fee79 = t465;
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
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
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
    *(uint8_t*)0x7fff001feebf = t473;
    *(uint8_t*)0x7fff001feebe = t474;
    *(uint8_t*)0x7fff001feebd = t475;
    *(uint8_t*)0x7fff001feebc = t476;
    *(uint8_t*)0x7fff001feebb = t477;
    *(uint8_t*)0x7fff001feeba = t478;
    *(uint8_t*)0x7fff001feeb9 = t479;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t480;
    *(uint8_t*)0x7fff001feec6 = t481;
    *(uint8_t*)0x7fff001feec5 = t482;
    *(uint8_t*)0x7fff001feec4 = t483;
    *(uint8_t*)0x7fff001feec3 = t484;
    *(uint8_t*)0x7fff001feec2 = t485;
    *(uint8_t*)0x7fff001feec1 = t486;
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
    *(uint8_t*)0x7fff001feee7 = t487;
    *(uint8_t*)0x7fff001feee6 = t488;
    *(uint8_t*)0x7fff001feee5 = t489;
    *(uint8_t*)0x7fff001feee4 = t490;
    *(uint8_t*)0x7fff001feee3 = t491;
    *(uint8_t*)0x7fff001feee2 = t492;
    *(uint8_t*)0x7fff001feee1 = t493;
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
    *(uint8_t*)0x7fff001feeff = t494;
    *(uint8_t*)0x7fff001feefe = t495;
    *(uint8_t*)0x7fff001feefd = t496;
    *(uint8_t*)0x7fff001feefc = t497;
    *(uint8_t*)0x7fff001feefb = t498;
    *(uint8_t*)0x7fff001feefa = t499;
    *(uint8_t*)0x7fff001feef9 = t500;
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
    *(uint8_t*)0x7fff001fef0f = t501;
    *(uint8_t*)0x7fff001fef0e = t502;
    *(uint8_t*)0x7fff001fef0d = t503;
    *(uint8_t*)0x7fff001fef0c = t504;
    *(uint8_t*)0x7fff001fef0b = t505;
    *(uint8_t*)0x7fff001fef0a = t506;
    *(uint8_t*)0x7fff001fef09 = t507;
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
    *(uint8_t*)0x7fff001fef37 = t508;
    *(uint8_t*)0x7fff001fef36 = t509;
    *(uint8_t*)0x7fff001fef35 = t510;
    *(uint8_t*)0x7fff001fef34 = t511;
    *(uint8_t*)0x7fff001fef33 = t512;
    *(uint8_t*)0x7fff001fef32 = t513;
    *(uint8_t*)0x7fff001fef31 = t514;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t515;
    *(uint8_t*)0x7fff001fef66 = t516;
    *(uint8_t*)0x7fff001fef65 = t517;
    *(uint8_t*)0x7fff001fef64 = t518;
    *(uint8_t*)0x7fff001fef63 = t519;
    *(uint8_t*)0x7fff001fef62 = t520;
    *(uint8_t*)0x7fff001fef61 = t521;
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
    *(uint8_t*)0x7fff001fef7f = t522;
    *(uint8_t*)0x7fff001fef7e = t523;
    *(uint8_t*)0x7fff001fef7d = t524;
    *(uint8_t*)0x7fff001fef7c = t525;
    *(uint8_t*)0x7fff001fef7b = t526;
    *(uint8_t*)0x7fff001fef7a = t527;
    *(uint8_t*)0x7fff001fef79 = t528;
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
    *(uint8_t*)0x7fff001fefbf = t529;
    *(uint8_t*)0x7fff001fefbe = t530;
    *(uint8_t*)0x7fff001fefbd = t531;
    *(uint8_t*)0x7fff001fefbc = t532;
    *(uint8_t*)0x7fff001fefbb = t533;
    *(uint8_t*)0x7fff001fefba = t534;
    *(uint8_t*)0x7fff001fefb9 = t535;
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

    // 0x1803daa55: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810c8d7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810c8d8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812aa293: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812aa2a2: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1812aa2ab: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t536;
    *(uint8_t*)0x7fff001fee16 = t537;
    *(uint8_t*)0x7fff001fee15 = t538;
    *(uint8_t*)0x7fff001fee14 = t539;
    *(uint8_t*)0x7fff001fee13 = t540;
    *(uint8_t*)0x7fff001fee12 = t541;
    *(uint8_t*)0x7fff001fee11 = t542;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1812aa2b4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1812aa2c3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t543;
    *(uint8_t*)0x7fff001fedce = t544;
    *(uint8_t*)0x7fff001fedcd = t545;
    *(uint8_t*)0x7fff001fedcc = t546;
    *(uint8_t*)0x7fff001fedcb = t547;
    *(uint8_t*)0x7fff001fedca = t548;
    *(uint8_t*)0x7fff001fedc9 = t549;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x1812aa2d7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t550;
    *(uint8_t*)0x7fff001fedb6 = t551;
    *(uint8_t*)0x7fff001fedb5 = t552;
    *(uint8_t*)0x7fff001fedb4 = t553;
    *(uint8_t*)0x7fff001fedb3 = t554;
    *(uint8_t*)0x7fff001fedb2 = t555;
    *(uint8_t*)0x7fff001fedb1 = t556;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x1812aa2fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x10ae1833847b29c8;

    // 0x1812aa34d: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2958;

    // 0x1812aa359: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t557;
    *(uint8_t*)0x7fff001fedbe = t558;
    *(uint8_t*)0x7fff001fedbd = t559;
    *(uint8_t*)0x7fff001fedbc = t560;
    *(uint8_t*)0x7fff001fedbb = t561;
    *(uint8_t*)0x7fff001fedba = t562;
    *(uint8_t*)0x7fff001fedb9 = t563;
    *(uint64_t*)0x7fff001fedb8 = v2971;

    // 0x1812aa365: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t564;
    *(uint8_t*)0x7fff001fedae = t565;
    *(uint8_t*)0x7fff001fedad = t566;
    *(uint8_t*)0x7fff001fedac = t567;
    *(uint8_t*)0x7fff001fedab = t568;
    *(uint8_t*)0x7fff001fedaa = t569;
    *(uint8_t*)0x7fff001feda9 = t570;
    *(uint64_t*)0x7fff001feda8 = v2984;

    // 0x1812aa374: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2997;

    // 0x1812aa380: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t571;
    *(uint8_t*)0x7fff001feda6 = t572;
    *(uint8_t*)0x7fff001feda5 = t573;
    *(uint8_t*)0x7fff001feda4 = t574;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v3010;

    // 0x1812aa391: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed90 = v2950;

    // 0x1812aa3f7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3130;

    // 0x1812aa44f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x1812aa47d: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3299;

    // 0x1812aa4b8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2859;

    // 0x1812aa500: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3466;

    // 0x1812aa5b5: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3087;

    // 0x1812aa62b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x80f723a24914d2f4;

    // 0x1812aa755: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4163;

    // 0x1812aa779: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4184;

    // 0x1812aa78f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4201;

    // 0x1812aa7a1: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2d = 0xb8;
    *(uint8_t*)0x7fff001fee2c = 0x1e;
    *(uint8_t*)0x7fff001fee2b = 0x30;
    *(uint8_t*)0x7fff001fee2a = 0x34;
    *(uint8_t*)0x7fff001fee29 = 0x53;
    *(uint64_t*)0x7fff001fee28 = v4216;

    // 0x1812aa7b7: and r11d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x1812aa803: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4329;

    // 0x1812aa81e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t579;
    *(uint8_t*)0x7fff001fedfe = t580;
    *(uint8_t*)0x7fff001fedfd = t581;
    *(uint8_t*)0x7fff001fedfc = t582;
    *(uint8_t*)0x7fff001fedfb = t583;
    *(uint8_t*)0x7fff001fedfa = t584;
    *(uint8_t*)0x7fff001fedf9 = t585;
    *(uint64_t*)0x7fff001fedf8 = v4370;

    // 0x1812aa832: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t586;
    *(uint8_t*)0x7fff001fee16 = t587;
    *(uint8_t*)0x7fff001fee15 = t588;
    *(uint8_t*)0x7fff001fee14 = t589;
    *(uint8_t*)0x7fff001fee13 = t590;
    *(uint8_t*)0x7fff001fee12 = t591;
    *(uint8_t*)0x7fff001fee11 = t592;
    *(uint64_t*)0x7fff001fee10 = v4410;

    // 0x1812aa946: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v4732;

    // 0x1812aa94e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v4745;

    // 0x1812aa953: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t607;
    *(uint8_t*)0x7fff001feefe = t608;
    *(uint8_t*)0x7fff001feefd = t609;
    *(uint8_t*)0x7fff001feefc = t610;
    *(uint8_t*)0x7fff001feefb = t611;
    *(uint8_t*)0x7fff001feefa = t612;
    *(uint8_t*)0x7fff001feef9 = t613;
    *(uint64_t*)0x7fff001feef8 = v4487;

    // 0x1812aa99d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t614;
    *(uint8_t*)0x7fff001fef36 = t615;
    *(uint8_t*)0x7fff001fef35 = t616;
    *(uint8_t*)0x7fff001fef34 = t617;
    *(uint8_t*)0x7fff001fef33 = t618;
    *(uint8_t*)0x7fff001fef32 = t619;
    *(uint8_t*)0x7fff001fef31 = t620;
    *(uint64_t*)0x7fff001fef30 = v4841;

    // 0x1812aa9b7: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t621;
    *(uint8_t*)0x7fff001fef3e = t622;
    *(uint8_t*)0x7fff001fef3d = t623;
    *(uint8_t*)0x7fff001fef3c = t624;
    *(uint8_t*)0x7fff001fef3b = t625;
    *(uint8_t*)0x7fff001fef3a = t626;
    *(uint8_t*)0x7fff001fef39 = t627;
    *(uint64_t*)0x7fff001fef38 = v4876;

    // 0x1812aa9d1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t628;
    *(uint8_t*)0x7fff001fef66 = t629;
    *(uint8_t*)0x7fff001fef65 = t630;
    *(uint8_t*)0x7fff001fef64 = t631;
    *(uint8_t*)0x7fff001fef63 = t632;
    *(uint8_t*)0x7fff001fef62 = t633;
    *(uint8_t*)0x7fff001fef61 = t634;
    *(uint64_t*)0x7fff001fef60 = v4911;

    // 0x1812aa9ee: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t635;
    *(uint8_t*)0x7fff001fef7e = t636;
    *(uint8_t*)0x7fff001fef7d = t637;
    *(uint8_t*)0x7fff001fef7c = t638;
    *(uint8_t*)0x7fff001fef7b = t639;
    *(uint8_t*)0x7fff001fef7a = t640;
    *(uint8_t*)0x7fff001fef79 = t641;
    *(uint64_t*)0x7fff001fef78 = v4946;

    // 0x1812aa9f6: mov eax, edi
    *(bytes<0>*)<sym> = t642;

    // 0x1812aaa02: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v4980;

    // 0x1812aaa1f: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t650;
    *(uint8_t*)0x7fff001fefbe = t651;
    *(uint8_t*)0x7fff001fefbd = t652;
    *(uint8_t*)0x7fff001fefbc = t653;
    *(uint8_t*)0x7fff001fefbb = t654;
    *(uint8_t*)0x7fff001fefba = t655;
    *(uint8_t*)0x7fff001fefb9 = t656;
    *(uint64_t*)0x7fff001fefb8 = v5015;

    // 0x1812aaa42: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5058;

    // 0x1812aaa65: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v5088;

    // 0x1812aaa85: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5119;

    // 0x1807bfe36: push rbp
    *(uint8_t*)0x7fff001fee37 = t657;
    *(uint8_t*)0x7fff001fee36 = t658;
    *(uint8_t*)0x7fff001fee35 = t659;
    *(uint8_t*)0x7fff001fee34 = t660;
    *(uint8_t*)0x7fff001fee33 = t661;
    *(uint8_t*)0x7fff001fee32 = t662;
    *(uint8_t*)0x7fff001fee31 = t663;
    *(uint64_t*)0x7fff001fee30 = v5206;

    // 0x1807bfe51: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t664;
    *(uint8_t*)0x7fff001fed9e = t665;
    *(uint8_t*)0x7fff001fed9d = t666;
    *(uint8_t*)0x7fff001fed9c = t667;
    *(uint8_t*)0x7fff001fed9b = t668;
    *(uint8_t*)0x7fff001fed9a = t669;
    *(uint8_t*)0x7fff001fed99 = t670;
    *(uint64_t*)0x7fff001fed98 = v5235;

    // 0x1807bfe77: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfe63dd612d05b905;

    // 0x1807bfe8a: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfe63dd612d05b906;

    // 0x1807bfe91: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5290;

    // 0x1807bfec3: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x1e;
    *(uint8_t*)0x7fff001fedf6 = 0xa0;
    *(uint8_t*)0x7fff001fedf5 = 0x72;
    *(uint8_t*)0x7fff001fedf4 = 0xca;
    *(uint8_t*)0x7fff001fedf3 = 0xab;
    *(uint8_t*)0x7fff001fedf2 = 0x3;
    *(uint8_t*)0x7fff001fedf1 = 0x41;
    *(uint64_t*)0x7fff001fedf0 = v5248;

    // 0x1807bfec7: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x65e168960a8b856b;

    // 0x1807bfeda: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x65e168960a8b856c;

    // 0x1807bfee0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5387;

    // 0x1807bff0b: mov ecx, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1807bff7f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t672;
    *(uint8_t*)0x7fff001fedfe = t673;
    *(uint8_t*)0x7fff001fedfd = t674;
    *(uint8_t*)0x7fff001fedfc = t675;
    *(uint8_t*)0x7fff001fedfb = t668;
    *(uint8_t*)0x7fff001fedfa = t669;
    *(uint8_t*)0x7fff001fedf9 = t670;
    *(uint64_t*)0x7fff001fedf8 = v5493;

    // 0x1807bffab: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t676;
    *(uint8_t*)0x7fff001fedde = t677;
    *(uint8_t*)0x7fff001feddd = t678;
    *(uint8_t*)0x7fff001feddc = t679;
    *(uint8_t*)0x7fff001feddb = t680;
    *(uint8_t*)0x7fff001fedda = t681;
    *(uint8_t*)0x7fff001fedd9 = t682;
    *(uint64_t*)0x7fff001fedd8 = v5608;

    // 0x1807bffb9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t683;
    *(uint8_t*)0x7fff001fee1e = t684;
    *(uint8_t*)0x7fff001fee1d = t685;
    *(uint8_t*)0x7fff001fee1c = t686;
    *(uint8_t*)0x7fff001fee1b = t687;
    *(uint8_t*)0x7fff001fee1a = t688;
    *(uint8_t*)0x7fff001fee19 = t689;
    *(uint64_t*)0x7fff001fee18 = v5553;

    // 0x1807bffca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t690;
    *(uint8_t*)0x7fff001fede6 = t691;
    *(uint8_t*)0x7fff001fede5 = t692;
    *(uint8_t*)0x7fff001fede4 = t693;
    *(uint8_t*)0x7fff001fede3 = t694;
    *(uint8_t*)0x7fff001fede2 = t695;
    *(uint8_t*)0x7fff001fede1 = t696;
    *(uint64_t*)0x7fff001fede0 = v5659;

    // 0x1807c0001: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v5703;

    // 0x1807c000b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t697;
    *(uint8_t*)0x7fff001fed6e = t698;
    *(uint8_t*)0x7fff001fed6d = t699;
    *(uint8_t*)0x7fff001fed6c = t700;
    *(uint8_t*)0x7fff001fed6b = t701;
    *(uint8_t*)0x7fff001fed6a = t702;
    *(uint8_t*)0x7fff001fed69 = t703;
    *(uint64_t*)0x7fff001fed68 = v5754;

    // 0x1807c001a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t704;
    *(uint8_t*)0x7fff001fedce = t705;
    *(uint8_t*)0x7fff001fedcd = t706;
    *(uint8_t*)0x7fff001fedcc = t707;
    *(uint8_t*)0x7fff001fedcb = t708;
    *(uint8_t*)0x7fff001fedca = t709;
    *(uint8_t*)0x7fff001fedc9 = t710;
    *(uint64_t*)0x7fff001fedc8 = v5769;

    // 0x1807c0022: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xb6;
    *(uint64_t*)0x7fff001fed00 = v5782;

    // 0x1807c002d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t711;
    *(uint8_t*)0x7fff001fee26 = t712;
    *(uint8_t*)0x7fff001fee25 = t713;
    *(uint8_t*)0x7fff001fee24 = t714;
    *(uint8_t*)0x7fff001fee23 = t715;
    *(uint8_t*)0x7fff001fee22 = t716;
    *(uint8_t*)0x7fff001fee21 = t717;
    *(uint64_t*)0x7fff001fee20 = v5795;

    // 0x1807c0038: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t718;
    *(uint8_t*)0x7fff001fed36 = t719;
    *(uint8_t*)0x7fff001fed35 = t720;
    *(uint8_t*)0x7fff001fed34 = t721;
    *(uint8_t*)0x7fff001fed33 = t722;
    *(uint8_t*)0x7fff001fed32 = t723;
    *(uint8_t*)0x7fff001fed31 = t724;
    *(uint64_t*)0x7fff001fed30 = v5808;

    // 0x1807c0046: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t725;
    *(uint8_t*)0x7fff001fed7e = t726;
    *(uint8_t*)0x7fff001fed7d = t727;
    *(uint8_t*)0x7fff001fed7c = t728;
    *(uint8_t*)0x7fff001fed7b = t729;
    *(uint8_t*)0x7fff001fed7a = t730;
    *(uint8_t*)0x7fff001fed79 = t731;
    *(uint64_t*)0x7fff001fed78 = v5821;

    // 0x1807c0054: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t732;
    *(uint8_t*)0x7fff001fed26 = t733;
    *(uint8_t*)0x7fff001fed25 = t734;
    *(uint8_t*)0x7fff001fed24 = t735;
    *(uint8_t*)0x7fff001fed23 = t736;
    *(uint8_t*)0x7fff001fed22 = t737;
    *(uint8_t*)0x7fff001fed21 = t738;
    *(uint64_t*)0x7fff001fed20 = v5834;

    // 0x1807c0062: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t739;
    *(uint8_t*)0x7fff001fed16 = t740;
    *(uint8_t*)0x7fff001fed15 = t741;
    *(uint8_t*)0x7fff001fed14 = t742;
    *(uint8_t*)0x7fff001fed13 = t743;
    *(uint8_t*)0x7fff001fed12 = t744;
    *(uint8_t*)0x7fff001fed11 = t745;
    *(uint64_t*)0x7fff001fed10 = v5847;

    // 0x1807c0070: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t746;
    *(uint8_t*)0x7fff001fed96 = t747;
    *(uint8_t*)0x7fff001fed95 = t748;
    *(uint8_t*)0x7fff001fed94 = t749;
    *(uint8_t*)0x7fff001fed93 = t750;
    *(uint8_t*)0x7fff001fed92 = t751;
    *(uint8_t*)0x7fff001fed91 = t752;
    *(uint64_t*)0x7fff001fed90 = v5860;

    // 0x1807c007e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t753;
    *(uint8_t*)0x7fff001fed2e = t754;
    *(uint8_t*)0x7fff001fed2d = t755;
    *(uint8_t*)0x7fff001fed2c = t756;
    *(uint8_t*)0x7fff001fed2b = t757;
    *(uint8_t*)0x7fff001fed2a = t758;
    *(uint8_t*)0x7fff001fed29 = t759;
    *(uint64_t*)0x7fff001fed28 = v5873;

    // 0x1807c008c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t760;
    *(uint8_t*)0x7fff001fed76 = t761;
    *(uint8_t*)0x7fff001fed75 = t762;
    *(uint8_t*)0x7fff001fed74 = t763;
    *(uint8_t*)0x7fff001fed73 = t764;
    *(uint8_t*)0x7fff001fed72 = t765;
    *(uint8_t*)0x7fff001fed71 = t766;
    *(uint64_t*)0x7fff001fed70 = v5886;

    // 0x1807c009a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t767;
    *(uint8_t*)0x7fff001fedd6 = t768;
    *(uint8_t*)0x7fff001fedd5 = t769;
    *(uint8_t*)0x7fff001fedd4 = t770;
    *(uint8_t*)0x7fff001fedd3 = t771;
    *(uint8_t*)0x7fff001fedd2 = t772;
    *(uint8_t*)0x7fff001fedd1 = t773;
    *(uint64_t*)0x7fff001fedd0 = v5899;

    // 0x1807c00c3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t774;
    *(uint8_t*)0x7fff001fed56 = t775;
    *(uint8_t*)0x7fff001fed55 = t776;
    *(uint8_t*)0x7fff001fed54 = t777;
    *(uint8_t*)0x7fff001fed53 = t778;
    *(uint8_t*)0x7fff001fed52 = t779;
    *(uint8_t*)0x7fff001fed51 = t780;
    *(uint64_t*)0x7fff001fed50 = v5936;

    // 0x1807c00d2: and ecx, ebx
    *(bytes<0>*)<sym> = t781;

    // 0x1807c00ff: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t782;
    *(uint8_t*)0x7fff001fee16 = t783;
    *(uint8_t*)0x7fff001fee15 = t784;
    *(uint8_t*)0x7fff001fee14 = t785;
    *(uint8_t*)0x7fff001fee13 = t786;
    *(uint8_t*)0x7fff001fee12 = t787;
    *(uint8_t*)0x7fff001fee11 = t788;
    *(uint64_t*)0x7fff001fee10 = v5966;

    // 0x1807c0118: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t789;
    *(uint8_t*)0x7fff001fed5e = t790;
    *(uint8_t*)0x7fff001fed5d = t791;
    *(uint8_t*)0x7fff001fed5c = t792;
    *(uint8_t*)0x7fff001fed5b = t793;
    *(uint8_t*)0x7fff001fed5a = t794;
    *(uint8_t*)0x7fff001fed59 = t795;
    *(uint64_t*)0x7fff001fed58 = v6043;

    // 0x1807c01ca: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6132;

    // 0x1807c020b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6326;

    // 0x1807c0213: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6341;

    // 0x1807c021d: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xd4;
    *(uint8_t*)0x7fff001fed0e = 0x5;
    *(uint8_t*)0x7fff001fed0d = 0xc9;
    *(uint8_t*)0x7fff001fed0c = 0x2;
    *(uint8_t*)0x7fff001fed0b = 0xc9;
    *(uint8_t*)0x7fff001fed0a = 0xe8;
    *(uint8_t*)0x7fff001fed09 = 0xba;
    *(uint64_t*)0x7fff001fed08 = v6356;

    // 0x1807c0272: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa265fa35050bd8d9;

    // 0x1807c0282: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6472;

    // 0x1807c033d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t796;
    *(uint8_t*)0x7fff001feda6 = t797;
    *(uint8_t*)0x7fff001feda5 = t798;
    *(uint8_t*)0x7fff001feda4 = t799;
    *(uint8_t*)0x7fff001feda3 = t800;
    *(uint8_t*)0x7fff001feda2 = t801;
    *(uint8_t*)0x7fff001feda1 = t802;
    *(uint64_t*)0x7fff001feda0 = v5767;

    // 0x1807c0383: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6772;

    // 0x1807c044f: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7014;

    // 0x1807c046a: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t803;
    *(uint8_t*)0x7fff001fee2e = t803;

    // 0x1807c04aa: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t804;
    *(uint8_t*)0x7fff001fee2f = t804;

    // 0x1807c04f7: cmp r13, rcx
    *(bytes<0>*)<sym> = t805;

    // 0x1807c052b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7268;

    // 0x1807c058e: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v7403;

    // 0x1807c0598: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7424;

    // 0x1807c061c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7581;

    // 0x1807c0633: cmp r8, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x1807c0678: cmp r12, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x1807c06b8: cmp r13, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x1807c06c3: and ecx, r8d
    *(bytes<0>*)<sym> = t809;

    // 0x1807c06fa: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t810;
    *(uint8_t*)0x7fff001fed4e = t811;
    *(uint8_t*)0x7fff001fed4d = t812;
    *(uint8_t*)0x7fff001fed4c = t813;
    *(uint8_t*)0x7fff001fed4b = t814;
    *(uint8_t*)0x7fff001fed4a = t815;
    *(uint8_t*)0x7fff001fed49 = t816;
    *(uint64_t*)0x7fff001fed48 = v7853;

    // 0x1807c0735: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t817;
    *(uint8_t*)0x7fff001fedb6 = t818;
    *(uint8_t*)0x7fff001fedb5 = t819;
    *(uint8_t*)0x7fff001fedb4 = t820;
    *(uint8_t*)0x7fff001fedb3 = t821;
    *(uint8_t*)0x7fff001fedb2 = t822;
    *(uint8_t*)0x7fff001fedb1 = t823;
    *(uint64_t*)0x7fff001fedb0 = v7945;

    // 0x1807c07ea: movzx edi, r14b
    *(bytes<0>*)<sym> = t824;
    *(bytes<0>*)<sym> = t825;

    // 0x1807c081d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7800;

    // 0x1807c0828: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t826;
    *(uint8_t*)0x7fff001fedd6 = t827;
    *(uint8_t*)0x7fff001fedd5 = t828;
    *(uint8_t*)0x7fff001fedd4 = t829;
    *(uint8_t*)0x7fff001fedd3 = t830;
    *(uint8_t*)0x7fff001fedd2 = t831;
    *(uint8_t*)0x7fff001fedd1 = t832;
    *(uint64_t*)0x7fff001fedd0 = v8257;

    // 0x1807c0849: movzx eax, al
    *(bytes<0>*)<sym> = t833;
    *(bytes<0>*)<sym> = t834;

    // 0x1807c084f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t835;
    *(uint8_t*)0x7fff001fedce = t836;
    *(uint8_t*)0x7fff001fedcd = t837;
    *(uint8_t*)0x7fff001fedcc = t838;
    *(uint8_t*)0x7fff001fedcb = t839;
    *(uint8_t*)0x7fff001fedca = t840;
    *(uint8_t*)0x7fff001fedc9 = t841;
    *(uint64_t*)0x7fff001fedc8 = v8306;

    // 0x1807c085d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t842;
    *(uint8_t*)0x7fff001fedde = t843;
    *(uint8_t*)0x7fff001feddd = t844;
    *(uint8_t*)0x7fff001feddc = t845;
    *(uint8_t*)0x7fff001feddb = t846;
    *(uint8_t*)0x7fff001fedda = t847;
    *(uint8_t*)0x7fff001fedd9 = t848;
    *(uint64_t*)0x7fff001fedd8 = v8330;

    // 0x1807c086f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xd9;
    *(uint8_t*)0x7fff001fedbe = 0xe0;
    *(uint8_t*)0x7fff001fedbd = 0xcf;
    *(uint8_t*)0x7fff001fedbc = 0x74;
    *(uint8_t*)0x7fff001fedbb = 0xd9;
    *(uint8_t*)0x7fff001fedba = 0x5c;
    *(uint8_t*)0x7fff001fedb9 = 0x7e;
    *(uint64_t*)0x7fff001fedb8 = v8351;

    // 0x1807c0880: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xee;
    *(uint8_t*)0x7fff001fedfe = 0x7b;
    *(uint8_t*)0x7fff001fedfd = 0x32;
    *(uint8_t*)0x7fff001fedfc = 0xa7;
    *(uint8_t*)0x7fff001fedfb = 0xd3;
    *(uint8_t*)0x7fff001fedfa = 0xb0;
    *(uint8_t*)0x7fff001fedf9 = 0x54;
    *(uint64_t*)0x7fff001fedf8 = v8371;

    // 0x1807c0892: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t849;
    *(uint8_t*)0x7fff001fee26 = t850;
    *(uint8_t*)0x7fff001fee25 = t851;
    *(uint8_t*)0x7fff001fee24 = t852;
    *(uint8_t*)0x7fff001fee23 = t853;
    *(uint8_t*)0x7fff001fee22 = t854;
    *(uint8_t*)0x7fff001fee21 = t855;
    *(uint64_t*)0x7fff001fee20 = v8399;

    // 0x1807c0896: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t856;
    *(uint8_t*)0x7fff001fedc6 = t857;
    *(uint8_t*)0x7fff001fedc5 = t858;
    *(uint8_t*)0x7fff001fedc4 = t859;
    *(uint8_t*)0x7fff001fedc3 = t860;
    *(uint8_t*)0x7fff001fedc2 = t861;
    *(uint8_t*)0x7fff001fedc1 = t862;
    *(uint64_t*)0x7fff001fedc0 = v8390;

    // 0x1807c08bc: mov edi, r8d
    *(bytes<0>*)<sym> = t863;

    // 0x1807c08bf: and edi, r12d
    *(bytes<0>*)<sym> = t864;

    // 0x1807c08c2: lea ebx, [rsi + r8]
    *(bytes<0>*)<sym> = t865;

    // 0x1807c08c6: and ebx, r12d
    *(bytes<0>*)<sym> = t866;

    // 0x1807c08d0: mov edx, r10d
    *(bytes<0>*)<sym> = t867;

    // 0x1807c08d3: and edx, r12d
    *(bytes<0>*)<sym> = t868;

    // 0x1807c08df: cmp edi, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x1807c08ef: mov qword ptr [r15 + rdi], r14
    *(uint8_t*)0x7fff001fed67 = t870;
    *(uint8_t*)0x7fff001fed66 = t871;
    *(uint8_t*)0x7fff001fed65 = t872;
    *(uint8_t*)0x7fff001fed64 = t873;
    *(uint8_t*)0x7fff001fed63 = t874;
    *(uint8_t*)0x7fff001fed62 = t875;
    *(uint8_t*)0x7fff001fed61 = t876;
    *(uint64_t*)0x7fff001fed60 = v8328;

    // 0x1807c08f3: add r9d, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x1807c08f6: add r10d, r9d
    *(bytes<0>*)<sym> = t878;

    // 0x1807c090e: and edi, r12d
    *(bytes<0>*)<sym> = t879;

    // 0x1807c0911: cmp edx, edi
    *(bytes<0>*)<sym> = t880;

    // 0x1807c0916: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t881;

    // 0x1807c0929: movzx ecx, cl
    *(bytes<0>*)<sym> = t882;
    *(bytes<0>*)<sym> = t883;

    // 0x1807c0944: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t884;
    *(uint8_t*)0x7fff001fedee = t885;
    *(uint8_t*)0x7fff001feded = t886;
    *(uint8_t*)0x7fff001fedec = t887;
    *(uint8_t*)0x7fff001fedeb = t888;
    *(uint8_t*)0x7fff001fedea = t889;
    *(uint8_t*)0x7fff001fede9 = t890;
    *(uint64_t*)0x7fff001fede8 = v8663;

    // 0x1807c095d: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t891;
    *(uint8_t*)0x7fff001fee26 = t892;
    *(uint8_t*)0x7fff001fee25 = t893;
    *(uint8_t*)0x7fff001fee24 = t894;
    *(uint8_t*)0x7fff001fee23 = t895;
    *(uint8_t*)0x7fff001fee22 = t896;
    *(uint8_t*)0x7fff001fee21 = t897;
    *(uint64_t*)0x7fff001fee20 = v8700;

    // 0x1807c096d: mov eax, r12d
    *(bytes<0>*)<sym> = t898;

    // 0x1807c0975: and eax, edx
    *(bytes<0>*)<sym> = t899;

    // 0x1807c0977: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t900;
    *(uint8_t*)0x7fff001fede2 = t901;
    *(uint8_t*)0x7fff001fede1 = t902;
    *(uint32_t*)0x7fff001fede0 = v8730;

    // 0x1807c097a: mov eax, r12d
    *(bytes<0>*)<sym> = t898;

    // 0x1807c097d: neg eax
    *(bytes<0>*)<sym> = t903;

    // 0x1807c097f: and eax, edx
    *(bytes<0>*)<sym> = t904;

    // 0x1807c0988: mov r10d, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x1807c098b: sub r10d, r12d
    *(bytes<0>*)<sym> = t906;

    // 0x1807c098e: and r10d, edx
    *(bytes<0>*)<sym> = t907;

    // 0x1807c09a5: cmp eax, r10d
    *(bytes<0>*)<sym> = t908;

    // 0x1807c09ae: test eax, eax
    *(bytes<0>*)<sym> = v8757;

    // 0x1807c09b3: lea edx, [r14 + rcx]
    *(bytes<0>*)<sym> = t909;

    // 0x1807c09b7: mov eax, edi
    *(bytes<0>*)<sym> = t910;

    // 0x1807c09b9: sub eax, edx
    *(bytes<0>*)<sym> = t911;

    // 0x1807c09bb: add eax, r13d
    *(bytes<0>*)<sym> = t912;

    // 0x1807c09c7: neg edx
    *(bytes<0>*)<sym> = t913;

    // 0x1807c09ce: and edx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1807c09d0: and esi, eax
    *(bytes<0>*)<sym> = t915;

    // 0x1807c09e0: cmp edx, esi
    *(bytes<0>*)<sym> = t916;

    // 0x1807c09e6: add edi, r13d
    *(bytes<0>*)<sym> = t917;

    // 0x1807c09e9: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t918;

    // 0x1807c09f9: test edx, edx
    *(bytes<0>*)<sym> = v8891;

    // 0x1807c0a0f: movzx eax, al
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x1807c0a6e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9145;

    // 0x1807c0a8f: mov eax, r12d
    *(bytes<0>*)<sym> = t898;

    // 0x1807c0a92: or eax, ecx
    *(bytes<0>*)<sym> = t921;

    // 0x1807c0a94: add ecx, r12d
    *(bytes<0>*)<sym> = t922;

    // 0x1807c0a97: neg eax
    *(bytes<0>*)<sym> = t923;

    // 0x1807c0a99: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t924;

    // 0x1807c0a9d: add esi, 0x7fffff
    *(bytes<0>*)<sym> = t925;

    // 0x1807c0aa8: and ecx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x1807c0aaa: and esi, eax
    *(bytes<0>*)<sym> = t927;

    // 0x1807c0ab6: cmp dword ptr [rbp - 0x50], ecx
    *(bytes<0>*)<sym> = t928;

    // 0x1807c0abe: cmp esi, ecx
    *(bytes<0>*)<sym> = t929;

    // 0x1807c0ac3: mov ecx, eax
    *(bytes<0>*)<sym> = t930;

    // 0x1807c0ac5: sub ecx, edx
    *(bytes<0>*)<sym> = t931;

    // 0x1807c0ad1: and r14d, 7
    *(bytes<0>*)<sym> = t932;

    // 0x1807c0ad5: add eax, r14d
    *(bytes<0>*)<sym> = t933;

    // 0x1807c0ad8: cmp ecx, eax
    *(bytes<0>*)<sym> = t934;

    // 0x1807c0af2: mov qword ptr [r12 + r8], r11
    *(uint8_t*)0x7fff001fed67 = t935;
    *(uint8_t*)0x7fff001fed66 = t936;
    *(uint8_t*)0x7fff001fed65 = t937;
    *(uint8_t*)0x7fff001fed64 = t938;
    *(uint8_t*)0x7fff001fed63 = t939;
    *(uint8_t*)0x7fff001fed62 = t940;
    *(uint8_t*)0x7fff001fed61 = t941;
    *(uint64_t*)0x7fff001fed60 = v9352;

    // 0x1807c0af6: mov r8d, edx
    *(bytes<0>*)<sym> = t942;

    // 0x1807c0af9: add r8d, r14d
    *(bytes<0>*)<sym> = t943;

    // 0x1807c0b05: cmp eax, r14d
    *(bytes<0>*)<sym> = t944;

    // 0x1807c0b1e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t945;
    *(uint8_t*)0x7fff001fee26 = t946;
    *(uint8_t*)0x7fff001fee25 = t947;
    *(uint8_t*)0x7fff001fee24 = t948;
    *(uint8_t*)0x7fff001fee23 = t949;
    *(uint8_t*)0x7fff001fee22 = t950;
    *(uint8_t*)0x7fff001fee21 = t951;
    *(uint64_t*)0x7fff001fee20 = v9407;

    // 0x1807c0b29: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t945;
    *(uint8_t*)0x7fff001fee46 = t946;
    *(uint8_t*)0x7fff001fee45 = t947;
    *(uint8_t*)0x7fff001fee44 = t948;
    *(uint8_t*)0x7fff001fee43 = t949;
    *(uint8_t*)0x7fff001fee42 = t950;
    *(uint8_t*)0x7fff001fee41 = t951;
    *(uint64_t*)0x7fff001fee40 = v9407;

    // 0x1807c0b31: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t952;
    *(uint8_t*)0x7fff001fee4e = t953;
    *(uint8_t*)0x7fff001fee4d = t954;
    *(uint8_t*)0x7fff001fee4c = t955;
    *(uint8_t*)0x7fff001fee4b = t956;
    *(uint8_t*)0x7fff001fee4a = t957;
    *(uint8_t*)0x7fff001fee49 = t958;
    *(uint64_t*)0x7fff001fee48 = v9433;

    // 0x1807c0b3a: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t959;
    *(uint8_t*)0x7fff001fee7e = t960;
    *(uint8_t*)0x7fff001fee7d = t961;
    *(uint8_t*)0x7fff001fee7c = t962;
    *(uint8_t*)0x7fff001fee7b = t963;
    *(uint8_t*)0x7fff001fee7a = t964;
    *(uint8_t*)0x7fff001fee79 = t965;
    *(uint64_t*)0x7fff001fee78 = v9446;

    // 0x1807c0b3f: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t966;
    *(uint8_t*)0x7fff001feebe = t967;
    *(uint8_t*)0x7fff001feebd = t968;
    *(uint8_t*)0x7fff001feebc = t969;
    *(uint8_t*)0x7fff001feebb = t970;
    *(uint8_t*)0x7fff001feeba = t971;
    *(uint8_t*)0x7fff001feeb9 = t972;
    *(uint64_t*)0x7fff001feeb8 = v9121;

    // 0x1807c0b56: movzx edx, dl
    *(bytes<0>*)<sym> = t973;
    *(bytes<0>*)<sym> = t974;

    // 0x1807c0b95: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v9594;

    // 0x1807c0bb2: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t975;
    *(uint8_t*)0x7fff001feee6 = t976;
    *(uint8_t*)0x7fff001feee5 = t977;
    *(uint8_t*)0x7fff001feee4 = t978;
    *(uint8_t*)0x7fff001feee3 = t979;
    *(uint8_t*)0x7fff001feee2 = t980;
    *(uint8_t*)0x7fff001feee1 = t981;
    *(uint64_t*)0x7fff001feee0 = v9629;

    // 0x1807c0bf3: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t982;
    *(uint8_t*)0x7fff001fef0e = t983;
    *(uint8_t*)0x7fff001fef0d = t984;
    *(uint8_t*)0x7fff001fef0c = t985;
    *(uint8_t*)0x7fff001fef0b = t986;
    *(uint8_t*)0x7fff001fef0a = t987;
    *(uint8_t*)0x7fff001fef09 = t988;
    *(uint64_t*)0x7fff001fef08 = v9692;

    // 0x1807c0cc3: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t989;
    *(uint8_t*)0x7fff001fef36 = t990;
    *(uint8_t*)0x7fff001fef35 = t991;
    *(uint8_t*)0x7fff001fef34 = t992;
    *(uint8_t*)0x7fff001fef33 = t993;
    *(uint8_t*)0x7fff001fef32 = t994;
    *(uint8_t*)0x7fff001fef31 = t995;
    *(uint64_t*)0x7fff001fef30 = v9940;

    // 0x1807c0d53: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t996;
    *(uint8_t*)0x7fff001fef66 = t997;
    *(uint8_t*)0x7fff001fef65 = t998;
    *(uint8_t*)0x7fff001fef64 = t999;
    *(uint8_t*)0x7fff001fef63 = t1000;
    *(uint8_t*)0x7fff001fef62 = t1001;
    *(uint8_t*)0x7fff001fef61 = t1002;
    *(uint64_t*)0x7fff001fef60 = v10089;

    // 0x1807c0d7b: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0xee;
    *(uint8_t*)0x7fff001fefb6 = 0x7b;
    *(uint8_t*)0x7fff001fefb5 = 0x32;
    *(uint8_t*)0x7fff001fefb4 = 0xa7;
    *(uint8_t*)0x7fff001fefb3 = 0xd3;
    *(uint8_t*)0x7fff001fefb2 = 0xb0;
    *(uint8_t*)0x7fff001fefb1 = 0x54;
    *(uint64_t*)0x7fff001fefb0 = v10132;

    // 0x1807c0dc1: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t1003;
    *(uint8_t*)0x7fff001fefde = t1004;
    *(uint8_t*)0x7fff001fefdd = t1005;
    *(uint8_t*)0x7fff001fefdc = t1006;
    *(uint8_t*)0x7fff001fefdb = t1007;
    *(uint8_t*)0x7fff001fefda = t1008;
    *(uint8_t*)0x7fff001fefd9 = t1009;
    *(uint64_t*)0x7fff001fefd8 = v10213;

    // 0x18039f083: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x18039f088;

    // 0x18039f090: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x18039f095;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t1010;
    *(uint8_t*)0x7fff001feff6 = t1011;
    *(uint8_t*)0x7fff001feff5 = t1012;
    *(uint8_t*)0x7fff001feff4 = t1013;
    *(uint8_t*)0x7fff001feff3 = t1014;
    *(uint8_t*)0x7fff001feff2 = t1015;
    *(uint8_t*)0x7fff001feff1 = t1016;
    *(uint64_t*)0x7fff001feff0 = v10396;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t1017;
    *(uint8_t*)0x7fff001fefee = t1018;
    *(uint8_t*)0x7fff001fefed = t1019;
    *(uint8_t*)0x7fff001fefec = t1020;
    *(uint8_t*)0x7fff001fefeb = t1021;
    *(uint8_t*)0x7fff001fefea = t1022;
    *(uint8_t*)0x7fff001fefe9 = t1023;
    *(uint64_t*)0x7fff001fefe8 = v10400;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1024;
    *(uint8_t*)0x7fff001fefe6 = t1025;
    *(uint8_t*)0x7fff001fefe5 = t1026;
    *(uint8_t*)0x7fff001fefe4 = t1027;
    *(uint8_t*)0x7fff001fefe3 = t1028;
    *(uint8_t*)0x7fff001fefe2 = t1029;
    *(uint8_t*)0x7fff001fefe1 = t1030;
    *(uint64_t*)0x7fff001fefe0 = v10416;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t1031;
    *(uint8_t*)0x7fff001fefde = t1032;
    *(uint8_t*)0x7fff001fefdd = t1033;
    *(uint8_t*)0x7fff001fefdc = t1034;
    *(uint8_t*)0x7fff001fefdb = t1035;
    *(uint8_t*)0x7fff001fefda = t1036;
    *(uint8_t*)0x7fff001fefd9 = t1037;
    *(uint64_t*)0x7fff001fefd8 = v10374;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1038;
    *(uint8_t*)0x7fff001fefd6 = t1039;
    *(uint8_t*)0x7fff001fefd5 = t1040;
    *(uint8_t*)0x7fff001fefd4 = t1041;
    *(uint8_t*)0x7fff001fefd3 = t1042;
    *(uint8_t*)0x7fff001fefd2 = t1043;
    *(uint8_t*)0x7fff001fefd1 = t1044;
    *(uint64_t*)0x7fff001fefd0 = v10408;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0xbda5239482e1b94e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1045;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1045;

    // 0xbda5239482e1b950: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1046;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1046;

    // 0xbda5239482e1b952: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1047;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1047;

    // 0xbda5239482e1b954: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1048;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1048;

    // 0xbda5239482e1b956: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1049;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1049;

    // 0xbda5239482e1b958: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1050;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1050;

    // 0xbda5239482e1b95a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1051;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1051;

    // 0xbda5239482e1b95c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1052;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1052;

    // 0xbda5239482e1b95e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1053;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1053;

    // 0xbda5239482e1b960: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1054;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1054;

    // 0xbda5239482e1b962: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1055;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1055;

    // 0xbda5239482e1b964: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1056;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1056;

    // 0xbda5239482e1b966: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1057;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1057;

    // 0xbda5239482e1b968: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1058;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1058;

    // 0xbda5239482e1b96a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1059;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1059;

    // 0xbda5239482e1b96c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1060;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1060;

    // 0xbda5239482e1b96e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1061;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1061;

    // 0xbda5239482e1b970: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1062;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1062;

    // 0xbda5239482e1b972: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1063;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1063;

    // 0xbda5239482e1b974: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1064;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1064;

    // 0xbda5239482e1b976: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1065;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1065;

    // 0xbda5239482e1b978: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1066;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1066;

    // 0xbda5239482e1b97a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1067;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1067;

    // 0xbda5239482e1b97c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1068;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1068;

    // 0xbda5239482e1b97e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1069;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1069;

    // 0xbda5239482e1b980: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1070;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1070;

    // 0xbda5239482e1b982: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1071;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1071;

    // 0xbda5239482e1b984: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1072;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1072;

    // 0xbda5239482e1b986: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1073;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1073;

    // 0xbda5239482e1b988: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1074;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1074;

    // 0xbda5239482e1b98a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1075;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1075;

    // 0xbda5239482e1b98c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1076;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1076;

    // 0xbda5239482e1b98e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1077;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1077;

    // 0xbda5239482e1b990: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1078;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1078;

    // 0xbda5239482e1b992: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1079;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1079;

    // 0xbda5239482e1b994: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1080;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1080;

    // 0xbda5239482e1b996: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1081;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1081;

    // 0xbda5239482e1b998: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1082;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1082;

    // 0xbda5239482e1b99a: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1083;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1083;

    // 0xbda5239482e1b99c: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1084;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1084;

    // 0xbda5239482e1b99e: add byte ptr [rax], al
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1085;
    *(uint8_t*)0x95ffcc5e4a7954d8 = t1085;
```
