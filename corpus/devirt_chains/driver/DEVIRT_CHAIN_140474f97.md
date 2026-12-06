# Devirtualized pseudocode — chain driver_140474f97

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140474f97` |
| seed | `0x165578e73b0ec835` |
| insns_emulated | `1620` |
| expected_insns | `1456` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1429 |
| raw mem_writes | 1762 |
| stmts after lifting | 3191 |
| constant-only writes before fold | 1479 |
| constant-only writes after fold  | 1479 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 911 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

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
    t1 = (v2820 * v2805)
    t2 = (v2953 * v2805)
    t3 = (v2972 + v2955)
    t4 = (v2980 - v2859)
    t5 = (v3007 + v2999)
    t6 = (v3042 + v2837)
    t7 = (v3667 ^ v3663)
    t8 = (v3669 * v3663)
    t9 = (v3680 >> 0x3c)
   t10 = (v3689 >> 0x20)
   t11 = (v3691 >> (zext<64>(extract<7:0>(v3682)) & 0x3f))
   t12 = (v3698 ^ v3676)
   t13 = (v3715 * v3663)
   t14 = (v3728 ^ v3726)
   t15 = (v3730 * v3726)
   t16 = (v3741 >> 0x3c)
   t17 = (v3750 >> 0x20)
   t18 = (v3752 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t19 = (v3759 ^ v3737)
   t20 = (v3766 * v3726)
   t21 = (v3722 ^ v3773)
   t22 = (v3784 ^ v3777)
   t23 = (v3795 ^ v3793)
   t24 = (v3797 * v3793)
   t25 = (v3808 >> 0x3c)
   t26 = (v3817 >> 0x20)
   t27 = (v3819 >> (zext<64>(extract<7:0>(v3810)) & 0x3f))
   t28 = (v3826 ^ v3804)
   t29 = (v3833 * v3793)
   t30 = (v3840 ^ v3773)
   t31 = (v3862 ^ v3844)
   t32 = (v3864 | v3786)
   t33 = concat(0x0, ((v3883 == 1) ? 0x1 : 0x0))
   t34 = (v3889 ^ v3887)
   t35 = (v3891 * v3887)
   t36 = (v3902 >> 0x3c)
   t37 = (v3911 >> 0x20)
   t38 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
   t39 = (v3920 ^ v3898)
   t40 = (v4052 * v3887)
   t41 = (v4059 ^ v3773)
   t42 = concat(0x0, ((v4078 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4084)
   t44 = (v3707 * v4085)
   t45 = (v4103 + v3623)
   t46 = (v4107 - v3979)
   t47 = (v4145 - v3979)
   t48 = (v4147 - v4139)
   t49 = (v4139 + v3979)
   t50 = (v4179 - v4103)
   t51 = (v4214 ^ v4210)
   t52 = (v4216 * v4210)
   t53 = (v4227 >> 0x3c)
   t54 = (v4236 >> 0x20)
   t55 = (v4238 >> (zext<64>(extract<7:0>(v4229)) & 0x3f))
   t56 = (v4245 ^ v4223)
   t57 = (v4212 ^ v4259)
   t58 = (v4261 * v4259)
   t59 = (v4272 >> 0x3c)
   t60 = (v4281 >> 0x20)
   t61 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t62 = (v4252 * v4210)
   t63 = (v4290 ^ v4268)
   t64 = (v4301 * v4259)
   t65 = zext<?>(v4312)
   t66 = zext<?>(v4315)
   t67 = (v4308 ^ v4297)
   t68 = (v4330 ^ v4323)
   t69 = (v4339 + v4332)
   t70 = zext<?>(v4360)
   t71 = zext<?>(v4365)
   t72 = zext<?>(v4373)
   t73 = zext<?>(v4378)
   t74 = zext<?>(v4418)
   t75 = zext<?>(v4466)
   t76 = zext<?>(v4476)
   t77 = zext<?>(v4487)
   t78 = zext<?>(v4490)
   t79 = zext<?>(v4498)
   t80 = zext<?>(v4509)
   t81 = zext<?>(v4542)
   t82 = zext<?>(v4593)
   t83 = zext<?>(v4608)
   t84 = zext<?>(v4616)
   t85 = zext<?>(v4658)
   t86 = concat(0x0, (((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, (((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4713)
   t89 = zext<?>(v4733)
   t90 = concat(0x0, (((~(v4767) & ~(v4771)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4775)
   t92 = (v4780 >> 0x14)
   t93 = zext<?>(v4795)
   t94 = zext<?>(v4819)
   t95 = zext<?>(v4864)
   t96 = zext<?>(v5013)
   t97 = zext<?>(v5025)
   t98 = zext<?>(v5060)
   t99 = zext<?>(v5079)
  t100 = zext<?>(v5087)
  t101 = zext<?>(v5114)
  t102 = zext<?>(v5122)
  t103 = zext<?>(v5143)
  t104 = concat(extract<63:8>(v5021), ((v5163 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5167)
  t106 = concat(extract<63:8>(v5168), ((((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0) & ((v5163 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, (((~(v5179) & ~(v5183)) == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((((~(v5179) & ~(v5183)) == 1) ? 0x1 : 0x0) | ((((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0) & ((v5163 == 1) ? 0x1 : 0x0))))
  t109 = zext<?>(v5204)
  t110 = concat(extract<63:8>(v5021), (((~(v5214) & ~(v5218)) == 1) ? 0x1 : 0x0))
  t111 = concat(0x1f, ((v5235 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, extract<7:0>(v5143))
  t113 = concat(0x0, (extract<7:0>(v5143) + ((((~(v5179) & ~(v5183)) == 1) ? 0x1 : 0x0) | ((((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0) & ((v5163 == 1) ? 0x1 : 0x0)))))
  t114 = zext<?>(v5255)
  t115 = zext<?>(v5263)
  t116 = concat(extract<63:8>(v5256), (extract<7:0>(v5255) | extract<7:0>((v5247 + v5247))))
  t117 = concat(extract<63:8>(v5256), 0x0)
  t118 = concat(0x0, ((((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5214) & ~(v5218)) == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v5123), (((~(v5320) & ~(v5324)) == 1) ? 0x1 : 0x0))
  t121 = concat(extract<63:8>(v5048), ((v5333 == 1) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v5337), ((((~(v4767) & ~(v4771)) == 1) ? 0x1 : 0x0) & ((v5333 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v5337), (((((~(v4767) & ~(v4771)) == 1) ? 0x1 : 0x0) & ((v5333 == 1) ? 0x1 : 0x0)) | (((~(v5320) & ~(v5324)) == 1) ? 0x1 : 0x0)))
  t124 = zext<?>(v5361)
  t125 = concat(extract<63:8>(v5362), ((extract<7:0>(v5143) + ((((~(v5179) & ~(v5183)) == 1) ? 0x1 : 0x0) | ((((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0) & ((v5163 == 1) ? 0x1 : 0x0)))) + (((((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5214) & ~(v5218)) == 1) ? 0x1 : 0x0))))
  t126 = concat(extract<63:8>(v5362), (((extract<7:0>(v5143) + ((((~(v5179) & ~(v5183)) == 1) ? 0x1 : 0x0) | ((((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0) & ((v5163 == 1) ? 0x1 : 0x0)))) + (((((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5214) & ~(v5218)) == 1) ? 0x1 : 0x0))) - (((((~(v4767) & ~(v4771)) == 1) ? 0x1 : 0x0) & ((v5333 == 1) ? 0x1 : 0x0)) | (((~(v5320) & ~(v5324)) == 1) ? 0x1 : 0x0))))
  t127 = zext<?>(v5381)
  t128 = zext<?>(v5384)
  t129 = zext<?>(v5396)
  t130 = zext<?>(v5404)
  t131 = (v5462 >> 0x34)
  t132 = (v5471 >> 0x1a)
  t133 = zext<?>(v5480)
  t134 = zext<?>(v5483)
  t135 = zext<?>(v5494)
  t136 = zext<?>(v5504)
  t137 = zext<?>(v5515)
  t138 = concat(0x0, (((~(v5534) & ~(v5538)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((v5554 == 0) ? 0x1 : 0x0))
  t140 = zext<?>(v5558)
  t141 = zext<?>(v5563)
  t142 = zext<?>(v5572)
  t143 = zext<?>(v5581)
  t144 = zext<?>(v5589)
  t145 = zext<?>(v5600)
  t146 = concat(0x0, (((~(v5617) & ~(v5621)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5632)
  t148 = concat(0x0, ((v5639 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5643)
  t150 = zext<?>(v5651)
  t151 = concat(0x0, ((v5678 == 0) ? 0x1 : 0x0))
  t152 = concat(0x0, ((v5678 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v5684)
  t154 = zext<?>(v5692)
  t155 = zext<?>(v5700)
  t156 = zext<?>(v5709)
  t157 = concat(0x0, ((v5730 == 0) ? 0x1 : 0x0))
  t158 = zext<?>(v5734)
  t159 = concat(0x0, ((v5756 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((v5756 == 0) ? 0x1 : 0x0))
  t161 = zext<?>(v5762)
  t162 = zext<?>(v5770)
  t163 = zext<?>(v5778)
  t164 = zext<?>(v5781)
  t165 = zext<?>(v5789)
  t166 = zext<?>(v5797)
  t167 = zext<?>(v5805)
  t168 = zext<?>(v5817)
  t169 = concat(0x0, ((v5823 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v5838)
  t171 = concat(0x0, ((v5863 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5869)
  t173 = zext<?>(v5877)
  t174 = zext<?>(v5899)
  t175 = zext<?>(v5907)
  t176 = concat(extract<63:8>(v5915), (extract<7:0>(v5907) & extract<7:0>(v5797)))
  t177 = concat(extract<63:8>(v5915), ((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797)))
  t178 = (v5590 << 0x1a)
  t179 = (v5516 | v5931)
  t180 = (v5710 << 0x34)
  t181 = (v5938 & v5952)
  t182 = (v5954 | v5945)
  t183 = (v5970 ^ v5968)
  t184 = (v5972 * v5968)
  t185 = (v5983 >> 0x3c)
  t186 = (v5992 >> 0x20)
  t187 = (v5994 >> (zext<64>(extract<7:0>(v5985)) & 0x3f))
  t188 = (v6001 ^ v5979)
  t189 = (v6017 ^ v6015)
  t190 = (v6019 * v6015)
  t191 = (v6030 >> 0x3c)
  t192 = (v6039 >> 0x20)
  t193 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
  t194 = (v6008 * v5968)
  t195 = (v6048 ^ v6026)
  t196 = (v6059 * v6015)
  t197 = (v6055 ^ v6066)
  t198 = (v6079 ^ v6077)
  t199 = (v6081 * v6077)
  t200 = (v6092 >> 0x3c)
  t201 = (v6101 >> 0x20)
  t202 = (v6103 >> (zext<64>(extract<7:0>(v6094)) & 0x3f))
  t203 = (v6117 ^ v6070)
  t204 = (v6110 ^ v6088)
  t205 = (v6126 * v6077)
  t206 = (v6133 ^ v6066)
  t207 = (v6144 ^ v6137)
  t208 = (v6146 | v6119)
  t209 = (v5961 ^ v6160)
  t210 = (v6162 * v6160)
  t211 = (v6173 >> 0x3c)
  t212 = (v6182 >> 0x20)
  t213 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
  t214 = (v6191 ^ v6169)
  t215 = (v6198 * v6160)
  t216 = (v6205 ^ v6066)
  t217 = (v6216 ^ v6209)
  t218 = (v6218 | v6153)
  t219 = concat(extract<63:8>(v6169), ((v6230 == 0) ? 0x1 : 0x0))
  t220 = concat(extract<63:8>(v5915), ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797))))
  t221 = concat(extract<63:8>(v6169), (((v6230 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797)))))
  t222 = concat(extract<63:8>(v5908), (extract<7:0>(v5907) & (((v6230 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797))))))
  t223 = concat(extract<63:8>(v5908), ((extract<7:0>(v5907) & (((v6230 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797))))) ^ (((v6230 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797))))))
  t224 = zext<?>(v6289)
  t225 = (v6292 * v5452)
  t226 = (v6257 * v6300)
  t227 = (v6302 + v5452)
  t228 = (v6306 - v6296)
  t229 = (v6337 - v6296)
  t230 = (v6345 - v6324)
  t231 = (v6361 + v6353)
  t232 = (v6373 + v6296)
  t233 = (v6381 + v6324)
  t234 = (v6389 + v6399)
  t235 = (v6478 * v6443)
  t236 = (v6470 * v6300)
  t237 = (v6497 + v6443)
  t238 = (v6501 - v6493)
  t239 = (v6530 - v6493)
  t240 = (v6538 - v6517)
  t241 = (v6554 + v6546)
  t242 = (v6564 + v6493)
  t243 = (v6572 + v6517)
  t244 = (v6580 + v6588)
  t245 = (v7168 * v6480)
  t246 = (v7192 ^ v7188)
  t247 = (v7194 * v7188)
  t248 = (v7205 >> 0x3c)
  t249 = (v7214 >> 0x20)
  t250 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
  t251 = (v7223 ^ v7201)
  t252 = (v7239 ^ v7237)
  t253 = (v7241 * v7237)
  t254 = (v7252 >> 0x3c)
  t255 = (v7261 >> 0x20)
  t256 = (v7263 >> (zext<64>(extract<7:0>(v7254)) & 0x3f))
  t257 = (v7230 * v7188)
  t258 = (v7270 ^ v7248)
  t259 = (v7281 * v7237)
  t260 = (v7277 ^ v7288)
  t261 = (v7301 ^ v7299)
  t262 = (v7303 * v7299)
  t263 = (v7314 >> 0x3c)
  t264 = (v7323 >> 0x20)
  t265 = (v7325 >> (zext<64>(extract<7:0>(v7316)) & 0x3f))
  t266 = (v7339 ^ v7292)
  t267 = (v7332 ^ v7310)
  t268 = (v7348 * v7299)
  t269 = (v7355 ^ v7288)
  t270 = (v7366 ^ v7359)
  t271 = (v7368 | v7341)
  t272 = (v7384 ^ v7382)
  t273 = (v7388 * v7382)
  t274 = (v7399 >> 0x3c)
  t275 = (v7408 >> 0x20)
  t276 = (v7410 >> (zext<64>(extract<7:0>(v7401)) & 0x3f))
  t277 = (v7417 ^ v7395)
  t278 = (v7424 * v7382)
  t279 = (v7431 ^ v7288)
  t280 = (v7442 ^ v7435)
  t281 = (v7464 - v7180)
  t282 = (v7444 | v7375)
  t283 = concat(0x0, ((v7503 == 1) ? 0x1 : 0x0))
  t284 = (v7528 ^ v7526)
  t285 = (v7530 * v7526)
  t286 = (v7541 >> 0x3c)
  t287 = (v7550 >> 0x20)
  t288 = (v7552 >> (zext<64>(extract<7:0>(v7543)) & 0x3f))
  t289 = (v7559 ^ v7537)
  t290 = (v7579 * v7526)
  t291 = (v7586 ^ v7288)
  t292 = (v7590 - v7180)
  t293 = (v7597 - v7487)
  t294 = (v7613 + v7605)
  t295 = zext<?>(v7627)
  t296 = zext<?>(v7648)
  t297 = (v7669 ^ v7667)
  t298 = (v7671 * v7667)
  t299 = (v7682 >> 0x3c)
  t300 = (v7691 >> 0x20)
  t301 = (v7693 >> (zext<64>(extract<7:0>(v7684)) & 0x3f))
  t302 = (v7700 ^ v7678)
  t303 = (v7707 * v7667)
  t304 = (v7714 ^ v3773)
  t305 = (v7725 * v7628)
  t306 = (v7718 - v7180)
  t307 = (v7731 - v7487)
  t308 = (v7739 - v7727)
  t309 = (v7755 + v7747)
  t310 = (v7757 * v7649)
  t311 = (v7487 + v7727)
  t312 = (v8043 + v7180)
  t313 = (v8045 + v8028)
  t314 = (v8061 - v8053)
  t315 = (v8150 - v7180)
  t316 = (v8188 - v7487)
  t317 = (v8196 - v7727)
  t318 = (v8204 - v8028)
  t319 = (v8212 - v8073)
  t320 = (v8228 + v8220)
  t321 = (v8053 + v8159)
  t322 = (v8238 + v8073)
  t323 = (v8246 + v8260)
  t324 = (v8323 | v8325)
  t325 = (v8378 | v8385)
  t326 = (v8387 | v8327)
  t327 = (v8327 | v8334)
  t328 = (v8302 | v8412)
  t329 = (v8439 * v8313)
  t330 = (v8461 - v8448)
  t331 = (v8477 + v8469)
  t332 = (v8479 * v8385)
  t333 = (v8487 + v8448)
  t334 = (v8499 - v8491)
  t335 = -(v8491)
  t336 = (v8509 + v8519)
  t337 = (v8501 - v8519)
  t338 = (v8579 * v8581)
  t339 = (v8587 * v8581)
  t340 = (v8595 * v8593)
  t341 = (v8597 + v8583)
  t342 = (v8589 * v8577)
  t343 = (v8624 * v8626)
  t344 = (v8628 - v8632)
  t345 = (v8656 - v8648)
  t346 = (v8658 + v2859)
  t347 = (v8626 - v8648)
  t348 = (v8682 * v8674)
  t349 = (v8674 - v8686)
  t350 = (v8720 + v8701)
  t351 = (v8736 - v8648)
  t352 = (v8738 - v8686)
  t353 = (v8746 - v8732)
  t354 = (v8754 * v8325)
  t355 = (v8666 - v8686)
  t356 = (v8768 - v8732)
  t357 = (v8784 - v8648)
  t358 = (v8797 - v8686)
  t359 = (v8805 - v8732)
  t360 = (v8732 + v8762)
  t361 = (v8776 - v8762)
  t362 = (v8813 - v8762)
  t363 = (v8909 * v8684)
  t364 = -(v8917)
  t365 = (v8940 + v8932)
  t366 = (v8942 + 0xc0ab6)
  t367 = (v8932 - v8958)
  t368 = (v8981 + v8973)
  t369 = (v8983 * v8766)
  t370 = (v8973 - v8991)
  t371 = (v9014 + v9006)
  t372 = (v9016 * v9024)
  t373 = (v9006 - v9026)
  t374 = (v9049 + v9041)
  t375 = (v9041 - v9061)
  t376 = (v9084 + v9076)
  t377 = zext<?>(v9100)
  t378 = zext<?>(v9140)
  t379 = (v8834 * v9024)
  t380 = (v9151 - v9145)
  t381 = (v9191 - v8821)
  t382 = (v9193 - v9145)
  t383 = (v9201 - v9176)
  t384 = zext<?>(v9234)
  t385 = zext<?>(v9243)
  t386 = zext<?>(v9265)
  t387 = zext<?>(v9274)
  t388 = zext<?>(v9305)
  t389 = zext<?>(v9314)
  t390 = zext<?>(v9336)
  t391 = zext<?>(v9345)
  t392 = (v9393 * v9395)
  t393 = (v9395 * v9391)
  t394 = (v9397 + v8620)
  t395 = (v9401 + v8620)
  t396 = (v9423 * v9149)
  t397 = (v9435 + v9431)
  t398 = (v9413 - v9431)
  t399 = (v9453 + v9437)
  t400 = (v9488 * v9480)
  t401 = (v9515 * v9517)
  t402 = (v9523 * v9517)
  t403 = (v9531 * v9529)
  t404 = (v9533 + v9519)
  t405 = (v9554 * v9517)
  t406 = (v9547 + v9556)
  t407 = (v9568 * v9513)
  t408 = (v9574 + v9560)
  t409 = (v9517 * v9529)
  t410 = (v9576 + v9570)
  t411 = (v9584 + v9570)
  t412 = (v9588 * v9149)
  t413 = (v9537 + v9604)
  t414 = (v9596 - v9604)
  t415 = (v9626 + v9610)
  t416 = (v9673 * v9659)
  t417 = (v9657 + v9680)
  t418 = (v9651 - v9684)
  t419 = zext<?>(v9706)
  t420 = zext<?>(v9714)
  t421 = zext<?>(v9725)
  t422 = zext<?>(v9733)
  t423 = zext<?>(v9736)
  t424 = zext<?>(v9744)
  t425 = (v9684 + v9700)
  t426 = (v9700 + v9680)
  t427 = (v9768 - v9760)
  t428 = -(v9752)
  t429 = (v9780 * v9788)
  t430 = (v9745 - v9752)
  t431 = (v9794 - v9790)
  t432 = (v9802 * v9608)
  t433 = (v9770 - v9790)
  t434 = (v9816 - v9812)
  t435 = (v9790 + v9752)
  t436 = (v9836 + v9812)
  t437 = (v9844 + v9832)
  t438 = (v9871 | v9788)
  t439 = (v9873 | v9810)
  t440 = (v9887 << 0x1a)
  t441 = (v9896 | v9889)
  t442 = (v9898 & v9905)
  t443 = (v9914 << 0x34)
  t444 = (v9907 | v9916)
  t445 = (v9930 - v9923)
  t446 = (v9948 * v9923)
  t447 = (v9956 * v9667)
  t448 = concat(extract<63:8>(v9968), (v6288 ^ 0x1))
  t449 = zext<?>(v9978)
  t450 = (v9979 | v9880)
  t451 = (v9988 * v9981)
  t452 = (v9994 + v9990)
  t453 = (v9996 * v4007)
  t454 = (v10019 * v9981)
  t455 = (v10025 + v10021)
  t456 = (v10027 * v4020)
  t457 = (v10050 + v9964)
  t458 = (v10054 - v9964)
  t459 = (v10070 * v9880)
  t460 = (v10078 + v10062)
  t461 = (v10101 + v8648)
  t462 = (v10103 + v8821)
  t463 = (v10111 + v9145)
  t464 = (v10119 + v9172)
  t465 = zext<?>(v10158)
  t466 = zext<?>(v10177)
  t467 = zext<?>(v10193)
  t468 = (v10239 + v8917)
  t469 = (v10247 + v8958)
  t470 = (v10255 + v8991)
  t471 = (v10263 + v9026)
  t472 = (v10271 + v9061)
  t473 = (v10287 + v8270)
  t474 = (v10303 + v10295)
  t475 = (v10491 * v10489)
  t476 = (v10497 >> 0x20)
  t477 = (v10506 >> 0x3c)
  t478 = (v10515 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t479 = (v10517 ^ v10493)
  t480 = (v10532 * v10489)
  t481 = (v10539 ^ v10487)
  t482 = (v10499 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t483 = (v10550 ^ v10493)
  t484 = (v10557 * v10489)
  t485 = (v10564 ^ v10487)
  t486 = (v10575 * v10568)
  t487 = (v10581 ^ v10577)
  t488 = (v10607 * v10543)
  t489 = -(v10609)
  t490 = (v10640 * v10568)
  t491 = (v10646 ^ v10642)
  t492 = (v10655 * v10543)
  t493 = -(v10657)
  t494 = (v10583 + v10397)
  t495 = (v10692 * v10568)
  t496 = (v10698 ^ v10694)
  t497 = concat(extract<63:8>(v10707), 0x0)
  t498 = concat(extract<63:8>(v10707), 0x8)
  t499 = extract<63:56>(v2048)
  t500 = extract<55:48>(v2048)
  t501 = extract<47:40>(v2048)
  t502 = extract<39:32>(v2048)
  t503 = extract<31:24>(v2048)
  t504 = extract<23:16>(v2048)
  t505 = extract<15:8>(v2048)
  t506 = extract<63:56>(v2050)
  t507 = extract<55:48>(v2050)
  t508 = extract<47:40>(v2050)
  t509 = extract<39:32>(v2050)
  t510 = extract<31:24>(v2050)
  t511 = extract<23:16>(v2050)
  t512 = extract<15:8>(v2050)
  t513 = extract<63:56>(v2054)
  t514 = extract<55:48>(v2054)
  t515 = extract<47:40>(v2054)
  t516 = extract<39:32>(v2054)
  t517 = extract<31:24>(v2054)
  t518 = extract<23:16>(v2054)
  t519 = extract<15:8>(v2054)
  t520 = extract<63:56>(v2058)
  t521 = extract<55:48>(v2058)
  t522 = extract<47:40>(v2058)
  t523 = extract<39:32>(v2058)
  t524 = extract<31:24>(v2058)
  t525 = extract<23:16>(v2058)
  t526 = extract<15:8>(v2058)
  t527 = extract<63:56>(v2056)
  t528 = extract<55:48>(v2056)
  t529 = extract<47:40>(v2056)
  t530 = extract<39:32>(v2056)
  t531 = extract<31:24>(v2056)
  t532 = extract<23:16>(v2056)
  t533 = extract<15:8>(v2056)
  t534 = extract<63:56>(v2051)
  t535 = extract<55:48>(v2051)
  t536 = extract<47:40>(v2051)
  t537 = extract<39:32>(v2051)
  t538 = extract<31:24>(v2051)
  t539 = extract<23:16>(v2051)
  t540 = extract<15:8>(v2051)
  t541 = extract<63:56>(v2053)
  t542 = extract<55:48>(v2053)
  t543 = extract<47:40>(v2053)
  t544 = extract<39:32>(v2053)
  t545 = extract<31:24>(v2053)
  t546 = extract<23:16>(v2053)
  t547 = extract<15:8>(v2053)
  t548 = extract<63:56>(v2055)
  t549 = extract<55:48>(v2055)
  t550 = extract<47:40>(v2055)
  t551 = extract<39:32>(v2055)
  t552 = extract<31:24>(v2055)
  t553 = extract<23:16>(v2055)
  t554 = extract<15:8>(v2055)
  t555 = extract<63:56>(v2057)
  t556 = extract<55:48>(v2057)
  t557 = extract<47:40>(v2057)
  t558 = extract<39:32>(v2057)
  t559 = extract<31:24>(v2057)
  t560 = extract<23:16>(v2057)
  t561 = extract<15:8>(v2057)
  t562 = extract<63:56>(v2403)
  t563 = extract<55:48>(v2403)
  t564 = extract<47:40>(v2403)
  t565 = extract<39:32>(v2403)
  t566 = extract<31:24>(v2403)
  t567 = extract<23:16>(v2403)
  t568 = extract<15:8>(v2403)
  t569 = extract<63:56>(v2059)
  t570 = extract<55:48>(v2059)
  t571 = extract<47:40>(v2059)
  t572 = extract<39:32>(v2059)
  t573 = extract<31:24>(v2059)
  t574 = extract<23:16>(v2059)
  t575 = extract<15:8>(v2059)
  t576 = extract<63:56>(v2049)
  t577 = extract<55:48>(v2049)
  t578 = extract<47:40>(v2049)
  t579 = extract<39:32>(v2049)
  t580 = extract<31:24>(v2049)
  t581 = extract<23:16>(v2049)
  t582 = extract<15:8>(v2049)
  t583 = extract<63:56>(v2805)
  t584 = extract<55:48>(v2805)
  t585 = extract<47:40>(v2805)
  t586 = extract<39:32>(v2805)
  t587 = extract<31:24>(v2805)
  t588 = extract<23:16>(v2805)
  t589 = extract<15:8>(v2805)
  t590 = extract<63:56>(v2822)
  t591 = extract<55:48>(v2822)
  t592 = extract<47:40>(v2822)
  t593 = extract<39:32>(v2822)
  t594 = extract<31:24>(v2822)
  t595 = extract<23:16>(v2822)
  t596 = extract<15:8>(v2822)
  t597 = extract<63:56>(v3044)
  t598 = extract<55:48>(v3044)
  t599 = extract<47:40>(v3044)
  t600 = extract<39:32>(v3044)
  t601 = extract<31:24>(v3044)
  t602 = extract<23:16>(v3044)
  t603 = extract<15:8>(v3044)
  t604 = extract<63:56>(v3773)
  t605 = extract<55:48>(v3773)
  t606 = extract<47:40>(v3773)
  t607 = extract<39:32>(v3773)
  t608 = extract<31:24>(v3773)
  t609 = extract<23:16>(v3773)
  t610 = extract<15:8>(v3773)
  t611 = extract<63:56>(v3940)
  t612 = extract<55:48>(v3940)
  t613 = extract<47:40>(v3940)
  t614 = extract<39:32>(v3940)
  t615 = extract<31:24>(v3940)
  t616 = extract<23:16>(v3940)
  t617 = extract<15:8>(v3940)
  t618 = extract<63:56>(v3953)
  t619 = extract<55:48>(v3953)
  t620 = extract<47:40>(v3953)
  t621 = extract<39:32>(v3953)
  t622 = extract<31:24>(v3953)
  t623 = extract<23:16>(v3953)
  t624 = extract<15:8>(v3953)
  t625 = extract<63:56>(v3994)
  t626 = extract<55:48>(v3994)
  t627 = extract<47:40>(v3994)
  t628 = extract<39:32>(v3994)
  t629 = extract<31:24>(v3994)
  t630 = extract<23:16>(v3994)
  t631 = extract<15:8>(v3994)
  t632 = extract<63:56>(v4007)
  t633 = extract<55:48>(v4007)
  t634 = extract<47:40>(v4007)
  t635 = extract<39:32>(v4007)
  t636 = extract<31:24>(v4007)
  t637 = extract<23:16>(v4007)
  t638 = extract<15:8>(v4007)
  t639 = extract<63:56>(v4020)
  t640 = extract<55:48>(v4020)
  t641 = extract<47:40>(v4020)
  t642 = extract<39:32>(v4020)
  t643 = extract<31:24>(v4020)
  t644 = extract<23:16>(v4020)
  t645 = extract<15:8>(v4020)
  t646 = extract<63:56>(v4033)
  t647 = extract<55:48>(v4033)
  t648 = extract<47:40>(v4033)
  t649 = extract<39:32>(v4033)
  t650 = extract<31:24>(v4033)
  t651 = extract<23:16>(v4033)
  t652 = extract<15:8>(v4033)
  t653 = (v4063 - v4070)
  t654 = (extract<31:0>(v4082) & extract<31:0>(v3885))
  t655 = extract<63:56>(v4085)
  t656 = extract<55:48>(v4085)
  t657 = extract<47:40>(v4085)
  t658 = extract<39:32>(v4085)
  t659 = extract<31:24>(v4084)
  t660 = extract<23:16>(v4084)
  t661 = extract<15:8>(v4084)
  t662 = extract<63:56>(v4107)
  t663 = extract<55:48>(v4107)
  t664 = extract<47:40>(v4107)
  t665 = extract<39:32>(v4107)
  t666 = extract<31:24>(v4107)
  t667 = extract<23:16>(v4107)
  t668 = extract<15:8>(v4107)
  t669 = extract<63:56>(v3979)
  t670 = extract<55:48>(v3979)
  t671 = extract<47:40>(v3979)
  t672 = extract<39:32>(v3979)
  t673 = extract<31:24>(v3979)
  t674 = extract<23:16>(v3979)
  t675 = extract<15:8>(v3979)
  t676 = extract<63:56>(v4195)
  t677 = extract<55:48>(v4195)
  t678 = extract<47:40>(v4195)
  t679 = extract<39:32>(v4195)
  t680 = extract<31:24>(v4195)
  t681 = extract<23:16>(v4195)
  t682 = extract<15:8>(v4195)
  t683 = extract<31:0>(v4308)
  t684 = (v4312 ^ extract<31:0>(v4297))
  t685 = extract<63:56>(v4341)
  t686 = extract<55:48>(v4341)
  t687 = extract<47:40>(v4341)
  t688 = extract<39:32>(v4341)
  t689 = extract<31:24>(v4341)
  t690 = extract<23:16>(v4341)
  t691 = extract<15:8>(v4341)
  t692 = extract<31:0>(v4341)
  t693 = (v4360 & 0xffc00)
  t694 = (v4373 & 0x3ff)
  t695 = (v4365 >> 0xa)
  t696 = (v4315 ^ 0x4dfe925f)
  t697 = (v4466 + 0x7dc7e033)
  t698 = extract<31:0>((v4477 + v4175))
  t699 = (v4476 & 0x6f)
  t700 = (v4490 + v4490)
  t701 = (v4487 - v4498)
  t702 = extract<31:0>((0x7dc7e033 + v4467))
  t703 = extract<31:24>((0x7dc7e033 + v4467))
  t704 = extract<23:16>((0x7dc7e033 + v4467))
  t705 = extract<15:8>((0x7dc7e033 + v4467))
  t706 = (v4476 & 0x1fff)
  t707 = extract<31:24>(v4593)
  t708 = extract<23:16>(v4593)
  t709 = extract<15:8>(v4593)
  t710 = (v4487 & 0x1fff)
  t711 = (v4509 & 0x1fff)
  t712 = extract<31:24>(v4616)
  t713 = extract<23:16>(v4616)
  t714 = extract<15:8>(v4616)
  t715 = (v4542 >> 0xd)
  t716 = -(extract<15:0>(v4593))
  t717 = extract<31:0>(v4676)
  t718 = (0x6f - extract<15:0>(v4608))
  t719 = (v4658 + extract<31:0>(v4676))
  t720 = extract<63:56>(v4714)
  t721 = extract<55:48>(v4714)
  t722 = extract<47:40>(v4714)
  t723 = extract<39:32>(v4714)
  t724 = extract<31:24>(v4713)
  t725 = extract<23:16>(v4713)
  t726 = extract<15:8>(v4713)
  t727 = extract<31:0>((v4714 + v4700))
  t728 = extract<31:24>((v4714 + v4700))
  t729 = extract<23:16>((v4714 + v4700))
  t730 = extract<15:8>((v4714 + v4700))
  t731 = extract<7:0>((v4714 + v4700))
  t732 = (extract<15:0>(v4616) - extract<15:0>(v4608))
  t733 = extract<31:0>(v4773)
  t734 = (0x3ff & extract<31:0>(v4786))
  t735 = (0xffc00 & extract<31:0>(v4786))
  t736 = (v4819 >> 0xa)
  t737 = (v4593 >> 0xc)
  t738 = extract<31:0>((v5014 + (v5023 * 0x2)))
  t739 = extract<63:56>(v5023)
  t740 = extract<55:48>(v5023)
  t741 = extract<47:40>(v5023)
  t742 = extract<39:32>(v5023)
  t743 = (v4733 - v4775)
  t744 = (v5060 << 0xd)
  t745 = (v5079 + v4616)
  t746 = extract<31:24>(v5087)
  t747 = extract<23:16>(v5087)
  t748 = extract<15:8>(v5087)
  t749 = (v4713 & 0x1fff)
  t750 = (v5060 & 0x1fff)
  t751 = (v4542 >> 0x1a)
  t752 = -(extract<15:0>(v5114))
  t753 = (v4733 & 0x1fff)
  t754 = -(extract<15:0>(v5204))
  t755 = (v5114 >> 0xc)
  t756 = extract<31:0>((v5247 + v5247))
  t757 = (extract<15:0>(v5122) - extract<15:0>(v5204))
  t758 = (v4775 & 0x1fff)
  t759 = extract<31:0>(v5247)
  t760 = (((extract<7:0>(v5143) + ((((~(v5179) & ~(v5183)) == 1) ? 0x1 : 0x0) | ((((~(v4668) & ~(v4672)) == 1) ? 0x1 : 0x0) & ((v5163 == 1) ? 0x1 : 0x0)))) + (((((~(v4694) & ~(v4698)) == 1) ? 0x1 : 0x0) & ((v5235 == 1) ? 0x1 : 0x0)) | (((~(v5214) & ~(v5218)) == 1) ? 0x1 : 0x0))) - (((((~(v4767) & ~(v4771)) == 1) ? 0x1 : 0x0) & ((v5333 == 1) ? 0x1 : 0x0)) | (((~(v5320) & ~(v5324)) == 1) ? 0x1 : 0x0)))
  t761 = zext<?>(v5380)
  t762 = (v5381 << 0x1a)
  t763 = (v5087 & 0x3ffffff)
  t764 = (v5396 | v5384)
  t765 = extract<31:0>(v5460)
  t766 = -(v5480)
  t767 = (v5483 & 0x3ffffff)
  t768 = (0x6f - extract<31:0>(v5460))
  t769 = (v5504 & 0x3ffffff)
  t770 = (v5494 - v5515)
  t771 = extract<31:0>((v5473 + v5556))
  t772 = -(v5558)
  t773 = (v5572 & 0x3ffffff)
  t774 = (v5563 + extract<31:0>(v5540))
  t775 = (v5589 & 0x3ffffff)
  t776 = (v5581 - v5600)
  t777 = extract<31:0>(v5540)
  t778 = (extract<31:0>(v5641) & extract<31:0>(v5540))
  t779 = (v5643 | extract<31:0>(v5623))
  t780 = (extract<31:0>(v5682) & extract<31:0>(v5556))
  t781 = (v5684 | extract<31:0>(v5680))
  t782 = (v5692 + extract<31:0>(v5464))
  t783 = (v5651 - v5700)
  t784 = extract<31:0>((v5590 + v5732))
  t785 = (v5734 & 0x3ffffff)
  t786 = (extract<31:0>(v5758) & extract<31:0>(v5732))
  t787 = (extract<31:0>(v5760) | v5762)
  t788 = extract<31:0>((v5710 + v5771))
  t789 = (v5778 - 0x1)
  t790 = (v5781 >> 0xb)
  t791 = (v5789 & 0x1)
  t792 = extract<31:0>((0x1 + v5513))
  t793 = (v5805 & 0x3ffffff)
  t794 = extract<63:56>(v5818)
  t795 = extract<55:48>(v5818)
  t796 = extract<47:40>(v5818)
  t797 = extract<39:32>(v5818)
  t798 = extract<31:24>(v5817)
  t799 = extract<23:16>(v5817)
  t800 = extract<15:8>(v5817)
  t801 = (extract<31:0>(v5473) + extract<31:0>(v5836))
  t802 = extract<63:56>(v5839)
  t803 = extract<55:48>(v5839)
  t804 = extract<47:40>(v5839)
  t805 = extract<39:32>(v5839)
  t806 = extract<31:24>(v5838)
  t807 = extract<23:16>(v5838)
  t808 = extract<15:8>(v5838)
  t809 = (v5838 & 0x3ffffff)
  t810 = (extract<31:0>(v5867) & extract<31:0>(v5836))
  t811 = (v5869 + extract<31:0>(v5464))
  t812 = extract<63:56>(v5878)
  t813 = extract<55:48>(v5878)
  t814 = extract<47:40>(v5878)
  t815 = extract<39:32>(v5878)
  t816 = extract<31:24>(v5877)
  t817 = extract<23:16>(v5877)
  t818 = extract<15:8>(v5877)
  t819 = (v5877 >> 0xb)
  t820 = (v5899 & 0x1)
  t821 = ((extract<7:0>(v5907) & (((v6230 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797))))) ^ (((v6230 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v5907) & extract<7:0>(v5797)) ^ extract<7:0>(v5797)))))
  t822 = zext<?>(v6288)
  t823 = extract<63:56>(v6403)
  t824 = extract<55:48>(v6403)
  t825 = extract<47:40>(v6403)
  t826 = extract<39:32>(v6403)
  t827 = extract<31:24>(v6403)
  t828 = extract<23:16>(v6403)
  t829 = extract<15:8>(v6403)
  t830 = extract<63:56>(v6294)
  t831 = extract<55:48>(v6294)
  t832 = extract<47:40>(v6294)
  t833 = extract<39:32>(v6294)
  t834 = extract<31:24>(v6289)
  t835 = extract<23:16>(v6289)
  t836 = extract<15:8>(v6289)
  t837 = extract<31:24>(v5404)
  t838 = extract<23:16>(v5404)
  t839 = extract<15:8>(v5404)
  t840 = extract<7:0>(v5404)
  t841 = (extract<31:0>(v7625) & 0x1)
  t842 = extract<63:56>(v7628)
  t843 = extract<55:48>(v7628)
  t844 = extract<47:40>(v7628)
  t845 = extract<39:32>(v7628)
  t846 = extract<31:24>(v7627)
  t847 = extract<23:16>(v7627)
  t848 = extract<15:8>(v7627)
  t849 = (v4084 & 0x1)
  t850 = extract<63:56>(v7649)
  t851 = extract<55:48>(v7649)
  t852 = extract<47:40>(v7649)
  t853 = extract<39:32>(v7649)
  t854 = extract<31:24>(v7648)
  t855 = extract<23:16>(v7648)
  t856 = extract<15:8>(v7648)
  t857 = extract<63:56>(v8270)
  t858 = extract<55:48>(v8270)
  t859 = extract<47:40>(v8270)
  t860 = extract<39:32>(v8270)
  t861 = extract<31:24>(v8270)
  t862 = extract<23:16>(v8270)
  t863 = extract<15:8>(v8270)
  t864 = extract<63:56>(v8394)
  t865 = extract<55:48>(v8394)
  t866 = extract<47:40>(v8394)
  t867 = extract<39:32>(v8394)
  t868 = extract<31:24>(v8394)
  t869 = extract<23:16>(v8394)
  t870 = extract<15:8>(v8394)
  t871 = extract<63:56>(v8419)
  t872 = extract<55:48>(v8419)
  t873 = extract<47:40>(v8419)
  t874 = extract<39:32>(v8419)
  t875 = extract<31:24>(v8419)
  t876 = extract<23:16>(v8419)
  t877 = extract<15:8>(v8419)
  t878 = extract<63:56>(v8278)
  t879 = extract<55:48>(v8278)
  t880 = extract<47:40>(v8278)
  t881 = extract<39:32>(v8278)
  t882 = extract<31:24>(v8278)
  t883 = extract<23:16>(v8278)
  t884 = extract<15:8>(v8278)
  t885 = extract<63:56>(v8545)
  t886 = extract<55:48>(v8545)
  t887 = extract<47:40>(v8545)
  t888 = extract<39:32>(v8545)
  t889 = extract<31:24>(v8545)
  t890 = extract<23:16>(v8545)
  t891 = extract<15:8>(v8545)
  t892 = extract<63:56>(v8601)
  t893 = extract<55:48>(v8601)
  t894 = extract<47:40>(v8601)
  t895 = extract<39:32>(v8601)
  t896 = extract<31:24>(v8601)
  t897 = extract<23:16>(v8601)
  t898 = extract<15:8>(v8601)
  t899 = extract<63:56>(v8686)
  t900 = extract<55:48>(v8686)
  t901 = extract<47:40>(v8686)
  t902 = extract<39:32>(v8686)
  t903 = extract<31:24>(v8686)
  t904 = extract<23:16>(v8686)
  t905 = extract<15:8>(v8686)
  t906 = extract<63:56>(v8701)
  t907 = extract<55:48>(v8701)
  t908 = extract<47:40>(v8701)
  t909 = extract<39:32>(v8701)
  t910 = extract<31:24>(v8701)
  t911 = extract<23:16>(v8701)
  t912 = extract<15:8>(v8701)
  t913 = extract<63:56>(v8821)
  t914 = extract<55:48>(v8821)
  t915 = extract<47:40>(v8821)
  t916 = extract<39:32>(v8821)
  t917 = extract<31:24>(v8821)
  t918 = extract<23:16>(v8821)
  t919 = extract<15:8>(v8821)
  t920 = extract<63:56>(v8842)
  t921 = extract<55:48>(v8842)
  t922 = extract<47:40>(v8842)
  t923 = extract<39:32>(v8842)
  t924 = extract<31:24>(v8842)
  t925 = extract<23:16>(v8842)
  t926 = extract<15:8>(v8842)
  t927 = extract<63:56>(v8917)
  t928 = extract<55:48>(v8917)
  t929 = extract<47:40>(v8917)
  t930 = extract<39:32>(v8917)
  t931 = extract<31:24>(v8917)
  t932 = extract<23:16>(v8917)
  t933 = extract<15:8>(v8917)
  t934 = extract<63:56>(v8958)
  t935 = extract<55:48>(v8958)
  t936 = extract<47:40>(v8958)
  t937 = extract<39:32>(v8958)
  t938 = extract<31:24>(v8958)
  t939 = extract<23:16>(v8958)
  t940 = extract<15:8>(v8958)
  t941 = extract<63:56>(v8991)
  t942 = extract<55:48>(v8991)
  t943 = extract<47:40>(v8991)
  t944 = extract<39:32>(v8991)
  t945 = extract<31:24>(v8991)
  t946 = extract<23:16>(v8991)
  t947 = extract<15:8>(v8991)
  t948 = extract<63:56>(v9026)
  t949 = extract<55:48>(v9026)
  t950 = extract<47:40>(v9026)
  t951 = extract<39:32>(v9026)
  t952 = extract<31:24>(v9026)
  t953 = extract<23:16>(v9026)
  t954 = extract<15:8>(v9026)
  t955 = extract<63:56>(v9061)
  t956 = extract<55:48>(v9061)
  t957 = extract<47:40>(v9061)
  t958 = extract<39:32>(v9061)
  t959 = extract<31:24>(v9061)
  t960 = extract<23:16>(v9061)
  t961 = extract<15:8>(v9061)
  t962 = (0x2933aef7 * v6289)
  t963 = extract<31:24>(v9100)
  t964 = extract<23:16>(v9100)
  t965 = extract<15:8>(v9100)
  t966 = extract<7:0>(v9100)
  t967 = (0x46a5040c * v6289)
  t968 = extract<63:56>(v9145)
  t969 = extract<55:48>(v9145)
  t970 = extract<47:40>(v9145)
  t971 = extract<39:32>(v9145)
  t972 = extract<31:24>(v9145)
  t973 = extract<23:16>(v9145)
  t974 = extract<15:8>(v9145)
  t975 = extract<63:56>(v9172)
  t976 = extract<55:48>(v9172)
  t977 = extract<47:40>(v9172)
  t978 = extract<39:32>(v9172)
  t979 = extract<31:24>(v9172)
  t980 = extract<23:16>(v9172)
  t981 = extract<15:8>(v9172)
  t982 = (0xa2c2f604 - v9100)
  t983 = extract<31:0>((v9235 + v8875))
  t984 = extract<63:56>(v9248)
  t985 = extract<55:48>(v9248)
  t986 = extract<47:40>(v9248)
  t987 = extract<39:32>(v9248)
  t988 = extract<31:24>((v9235 + v8875))
  t989 = extract<23:16>((v9235 + v8875))
  t990 = extract<15:8>((v9235 + v8875))
  t991 = (v9234 + 0xd88e9bb2)
  t992 = (v9265 - v9243)
  t993 = (v9140 + 0x6251909b)
  t994 = (0x8afe61bf - v9305)
  t995 = (0x21559343 - v9305)
  t996 = (v9336 - v9314)
  t997 = extract<63:56>(v9457)
  t998 = extract<55:48>(v9457)
  t999 = extract<47:40>(v9457)
  t1000 = extract<39:32>(v9457)
  t1001 = extract<31:24>(v9457)
  t1002 = extract<23:16>(v9457)
  t1003 = extract<15:8>(v9457)
  t1004 = extract<63:56>(v9494)
  t1005 = extract<55:48>(v9494)
  t1006 = extract<47:40>(v9494)
  t1007 = extract<39:32>(v9494)
  t1008 = extract<31:24>(v9494)
  t1009 = extract<23:16>(v9494)
  t1010 = extract<15:8>(v9494)
  t1011 = extract<63:56>(v9630)
  t1012 = extract<55:48>(v9630)
  t1013 = extract<47:40>(v9630)
  t1014 = extract<39:32>(v9630)
  t1015 = extract<31:24>(v9630)
  t1016 = extract<23:16>(v9630)
  t1017 = extract<15:8>(v9630)
  t1018 = (v4713 << 0xd)
  t1019 = (v9706 + v4593)
  t1020 = (v9714 & 0x3ffffff)
  t1021 = zext<?>(v5274)
  t1022 = (v9733 << 0x1a)
  t1023 = (v9725 | v9736)
  t1024 = extract<63:56>(v9852)
  t1025 = extract<55:48>(v9852)
  t1026 = extract<47:40>(v9852)
  t1027 = extract<39:32>(v9852)
  t1028 = extract<31:24>(v9852)
  t1029 = extract<23:16>(v9852)
  t1030 = extract<15:8>(v9852)
  t1031 = (v6288 ^ 0x1)
  t1032 = zext<?>(v9977)
  t1033 = extract<63:56>(v10004)
  t1034 = extract<55:48>(v10004)
  t1035 = extract<47:40>(v10004)
  t1036 = extract<39:32>(v10004)
  t1037 = extract<31:24>(v10004)
  t1038 = extract<23:16>(v10004)
  t1039 = extract<15:8>(v10004)
  t1040 = extract<63:56>(v10035)
  t1041 = extract<55:48>(v10035)
  t1042 = extract<47:40>(v10035)
  t1043 = extract<39:32>(v10035)
  t1044 = extract<31:24>(v10035)
  t1045 = extract<23:16>(v10035)
  t1046 = extract<15:8>(v10035)
  t1047 = extract<63:56>(v10082)
  t1048 = extract<55:48>(v10082)
  t1049 = extract<47:40>(v10082)
  t1050 = extract<39:32>(v10082)
  t1051 = extract<31:24>(v10082)
  t1052 = extract<23:16>(v10082)
  t1053 = extract<15:8>(v10082)
  t1054 = extract<63:56>(v10137)
  t1055 = extract<55:48>(v10137)
  t1056 = extract<47:40>(v10137)
  t1057 = extract<39:32>(v10137)
  t1058 = extract<31:24>(v10137)
  t1059 = extract<23:16>(v10137)
  t1060 = extract<15:8>(v10137)
  t1061 = (v9243 + v9100)
  t1062 = (v10158 + 0x5d3d09fc)
  t1063 = extract<31:24>(v10177)
  t1064 = extract<23:16>(v10177)
  t1065 = extract<15:8>(v10177)
  t1066 = (v9314 + v9305)
  t1067 = extract<31:24>(v10193)
  t1068 = extract<23:16>(v10193)
  t1069 = extract<15:8>(v10193)
  t1070 = extract<7:0>(v10193)
  t1071 = extract<63:56>(v10377)
  t1072 = extract<55:48>(v10377)
  t1073 = extract<47:40>(v10377)
  t1074 = extract<39:32>(v10377)
  t1075 = extract<31:24>(v10377)
  t1076 = extract<23:16>(v10377)
  t1077 = extract<15:8>(v10377)
  t1078 = extract<63:56>(v10353)
  t1079 = extract<55:48>(v10353)
  t1080 = extract<47:40>(v10353)
  t1081 = extract<39:32>(v10353)
  t1082 = extract<31:24>(v10353)
  t1083 = extract<23:16>(v10353)
  t1084 = extract<15:8>(v10353)
  t1085 = extract<63:56>(v10361)
  t1086 = extract<55:48>(v10361)
  t1087 = extract<47:40>(v10361)
  t1088 = extract<39:32>(v10361)
  t1089 = extract<31:24>(v10361)
  t1090 = extract<23:16>(v10361)
  t1091 = extract<15:8>(v10361)
  t1092 = extract<63:56>(v10393)
  t1093 = extract<55:48>(v10393)
  t1094 = extract<47:40>(v10393)
  t1095 = extract<39:32>(v10393)
  t1096 = extract<31:24>(v10393)
  t1097 = extract<23:16>(v10393)
  t1098 = extract<15:8>(v10393)
  t1099 = extract<63:56>(v10391)
  t1100 = extract<55:48>(v10391)
  t1101 = extract<47:40>(v10391)
  t1102 = extract<39:32>(v10391)
  t1103 = extract<31:24>(v10391)
  t1104 = extract<23:16>(v10391)
  t1105 = extract<15:8>(v10391)
  t1106 = extract<63:56>(-(v10648))
  t1107 = extract<55:48>(-(v10648))
  t1108 = extract<47:40>(-(v10648))
  t1109 = extract<39:32>(-(v10648))
  t1110 = extract<31:24>(-(v10648))
  t1111 = extract<23:16>(-(v10648))
  t1112 = extract<15:8>(-(v10648))
  t1113 = -(v10648)
  t1114 = (v10707 - 0x40)
  t1115 = (v10707 - 0x320)
  t1116 = extract<63:56>(v10688)
  t1117 = extract<55:48>(v10688)
  t1118 = extract<47:40>(v10688)
  t1119 = extract<39:32>(v10688)
  t1120 = extract<31:24>(v10688)
  t1121 = extract<23:16>(v10688)
  t1122 = extract<15:8>(v10688)
  t1123 = extract<63:56>(v10707)
  t1124 = extract<55:48>(v10707)
  t1125 = extract<47:40>(v10707)
  t1126 = extract<39:32>(v10707)
  t1127 = extract<31:24>(v10707)
  t1128 = extract<23:16>(v10707)
  t1129 = extract<15:8>(v10707)
  t1130 = extract<63:56>(v10715)
  t1131 = extract<55:48>(v10715)
  t1132 = extract<47:40>(v10715)
  t1133 = extract<39:32>(v10715)
  t1134 = extract<31:24>(v10715)
  t1135 = extract<23:16>(v10715)
  t1136 = extract<15:8>(v10715)
  t1137 = extract<63:56>(v10736)
  t1138 = extract<55:48>(v10736)
  t1139 = extract<47:40>(v10736)
  t1140 = extract<39:32>(v10736)
  t1141 = extract<31:24>(v10736)
  t1142 = extract<23:16>(v10736)
  t1143 = extract<15:8>(v10736)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fa10b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14247fdde: mov rbp, rsp
    rbp = v2770;

    // 0x14247fdef: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14247fdf7: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14247fdff: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14247fe15: imul rax, rsi
    rax = t1;

    // 0x14247fe1d: mov r10, rax
    r10 = v2822;

    // 0x14247fe31: mov rdx, rax
    rdx = v2852;

    // 0x14247fe8a: imul rax, rsi
    rax = t2;

    // 0x14247fe9c: add rcx, rax
    rcx = t3;

    // 0x14247fea6: sub rcx, rdx
    rcx = t4;

    // 0x14247feb3: add r13, rcx
    r13 = t5;

    // 0x14247feb6: imul r13, rdi
    r13 = v3009;

    // 0x14247fed2: add rax, r10
    rax = t6;

    // 0x14247fed9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14248006b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2803;

    // 0x142480091: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2822;

    // 0x142480095: mov r11, rbx
    r11 = v3665;

    // 0x142480098: xor r11, r10
    r11 = t7;

    // 0x14248009b: imul r11, r10
    r11 = t8;

    // 0x14248009f: mov rcx, r11
    rcx = v3676;

    // 0x1424800a2: shr rcx, 0x3c
    rcx = t9;

    // 0x1424800a6: mov r8, r11
    r8 = v3676;

    // 0x1424800a9: shr r8, 0x20
    r8 = t10;

    // 0x1424800ad: shr r8, cl
    r8 = t11;

    // 0x1424800bd: xor r8, r11
    r8 = t12;

    // 0x1424800c0: imul r8, r10
    r8 = t13;

    // 0x1424800ce: mov r10, rbx
    r10 = v3665;

    // 0x1424800d1: xor r10, r9
    r10 = t14;

    // 0x1424800d4: imul r10, r9
    r10 = t15;

    // 0x1424800d8: mov rcx, r10
    rcx = v3737;

    // 0x1424800db: shr rcx, 0x3c
    rcx = t16;

    // 0x1424800df: mov r14, r10
    r14 = v3737;

    // 0x1424800e2: shr r14, 0x20
    r14 = t17;

    // 0x1424800e6: shr r14, cl
    r14 = t18;

    // 0x1424800e9: xor r14, r10
    r14 = t19;

    // 0x1424800ec: imul r14, r9
    r14 = t20;

    // 0x1424800f0: xor r8, r14
    r8 = t21;

    // 0x1424800fd: xor r9, r8
    r9 = t22;

    // 0x14248010a: mov r10, rbx
    r10 = v3665;

    // 0x14248010d: xor r10, r8
    r10 = t23;

    // 0x142480110: imul r10, r8
    r10 = t24;

    // 0x142480114: mov rcx, r10
    rcx = v3804;

    // 0x142480117: shr rcx, 0x3c
    rcx = t25;

    // 0x14248011b: mov r11, r10
    r11 = v3804;

    // 0x14248011e: shr r11, 0x20
    r11 = t26;

    // 0x142480122: shr r11, cl
    r11 = t27;

    // 0x142480125: xor r11, r10
    r11 = t28;

    // 0x142480128: imul r11, r8
    r11 = t29;

    // 0x14248012c: xor r11, r14
    r11 = t30;

    // 0x142480140: xor rcx, r11
    rcx = t31;

    // 0x142480146: or rcx, r9
    rcx = t32;

    // 0x142480149: sete r8b
    r8 = t33;

    // 0x142480157: mov r10, rbx
    r10 = v3665;

    // 0x14248015a: xor r10, r9
    r10 = t34;

    // 0x14248015d: imul r10, r9
    r10 = t35;

    // 0x142480161: mov rcx, r10
    rcx = v3898;

    // 0x142480164: shr rcx, 0x3c
    rcx = t36;

    // 0x142480168: mov r11, r10
    r11 = v3898;

    // 0x14248016b: shr r11, 0x20
    r11 = t37;

    // 0x14248016f: shr r11, cl
    r11 = t38;

    // 0x142480172: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14248017d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142480189: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14248019e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1424801a3: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1424801b2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1424801c1: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1424801d0: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1424801df: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1424801ee: mov rax, qword ptr [rbp - 0x20]
    rax = v3044;

    // 0x1424801f7: xor r11, r10
    r11 = t39;

    // 0x1424801fa: imul r11, r9
    r11 = t40;

    // 0x1424801fe: xor r11, r14
    r11 = t41;

    // 0x142480213: sete al
    rax = t42;

    // 0x142480216: and eax, r8d
    rax = t43;

    // 0x14248021d: imul rdx, rax
    rdx = t44;

    // 0x142480221: lea rax, [rdx + r15]
    rax = t45;

    // 0x142480233: sub rax, rsi
    rax = t46;

    // 0x142480236: imul rax, qword ptr [rbp - 0x18]
    rax = v4131;

    // 0x142480242: mov rcx, r8
    rcx = v4143;

    // 0x142480245: sub rcx, rsi
    rcx = t47;

    // 0x142480248: sub rcx, rax
    rcx = t48;

    // 0x14248024b: add rax, rsi
    rax = t49;

    // 0x14248024e: imul rcx, qword ptr [rbp - 0x70]
    rcx = v4155;

    // 0x142480257: mov rax, r8
    rax = v4143;

    // 0x14248025d: sub rax, rdx
    rax = t50;

    // 0x142480260: imul rax, qword ptr [rbp - 0xa0]
    rax = v4187;

    // 0x142480276: mov rdi, rbx
    rdi = v3665;

    // 0x142480279: mov rsi, rbx
    rsi = v3665;

    // 0x14248027c: xor rsi, rdx
    rsi = t51;

    // 0x14248027f: imul rsi, rdx
    rsi = t52;

    // 0x142480283: mov rcx, rsi
    rcx = v4223;

    // 0x142480286: shr rcx, 0x3c
    rcx = t53;

    // 0x14248028a: mov rax, rsi
    rax = v4223;

    // 0x14248028d: shr rax, 0x20
    rax = t54;

    // 0x142480291: shr rax, cl
    rax = t55;

    // 0x142480294: xor rax, rsi
    rax = t56;

    // 0x1424802a1: xor rdi, rsi
    rdi = t57;

    // 0x1424802a4: imul rdi, rsi
    rdi = t58;

    // 0x1424802a8: mov rcx, rdi
    rcx = v4268;

    // 0x1424802ab: shr rcx, 0x3c
    rcx = t59;

    // 0x1424802af: mov r8, rdi
    r8 = v4268;

    // 0x1424802b2: shr r8, 0x20
    r8 = t60;

    // 0x1424802b6: shr r8, cl
    r8 = t61;

    // 0x1424802b9: imul rax, rdx
    rax = t62;

    // 0x1424802bd: xor r8, rdi
    r8 = t63;

    // 0x1424802c0: imul r8, rsi
    r8 = t64;

    // 0x1424802c4: mov esi, r8d
    rsi = t65;

    // 0x1424802c7: xor esi, eax
    rsi = t66;

    // 0x1424802c9: xor r8, rax
    r8 = t67;

    // 0x1424802d6: xor rax, r8
    rax = t68;

    // 0x1424802e3: add rcx, rax
    rcx = t69;

    // 0x1424802ed: mov r12d, ecx
    r12 = t70;

    // 0x1424802f5: and r12d, eax
    r12 = t71;

    // 0x1424802f8: mov r14d, ecx
    r14 = t72;

    // 0x142480300: and r14d, eax
    r14 = t73;

    // 0x142480303: mov ecx, r14d
    rcx = t73;

    // 0x142480312: mov r9d, r14d
    r9 = t73;

    // 0x142480320: shr r12d, 0xa
    r12 = t74;

    // 0x142480324: mov ecx, r12d
    rcx = t74;

    // 0x14248033c: xor esi, 0x4dfe925f
    rsi = t75;

    // 0x142480342: lea r10d, [rsi + rdi]
    r10 = t75;

    // 0x142480346: add r10d, 0x7dc7e033
    r10 = t76;

    // 0x14248034d: mov r8d, r10d
    r8 = t76;

    // 0x142480350: lea r15d, [r10 + r11]
    r15 = t77;

    // 0x142480354: and r10d, r11d
    r10 = t78;

    // 0x142480357: add r10d, r10d
    r10 = t79;

    // 0x14248035a: mov ebx, r15d
    rbx = t77;

    // 0x14248035d: sub r15d, r10d
    r15 = t80;

    // 0x142480360: mov r10, r11
    r10 = v4175;

    // 0x142480376: lea ecx, [rsi + 0x7dc7e033]
    rcx = t81;

    // 0x142480399: mov r11d, r8d
    r11 = t76;

    // 0x14248039c: and r11d, r13d
    r11 = t82;

    // 0x1424803a6: and ebx, r13d
    rbx = t83;

    // 0x1424803a9: and r15d, r13d
    r15 = t84;

    // 0x1424803c6: mov edi, ecx
    rdi = t81;

    // 0x1424803c8: shr edi, 0xd
    rdi = t85;

    // 0x1424803d4: seta cl
    rcx = t86;

    // 0x1424803df: seta sil
    rsi = t87;

    // 0x1424803ea: add edi, ecx
    rdi = t88;

    // 0x1424803f3: lea eax, [rdi + rsi]
    rax = t89;

    // 0x1424803fc: add r8d, eax
    r8 = t89;

    // 0x142480409: seta al
    rax = t90;

    // 0x14248040c: mov r15d, eax
    r15 = t91;

    // 0x142480416: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4341;

    // 0x142480421: shr rdx, 0x14
    rdx = t92;

    // 0x14248042b: and r13d, edx
    r13 = t93;

    // 0x14248043b: mov r8d, r12d
    r8 = t74;

    // 0x14248044b: and ebx, edx
    rbx = t94;

    // 0x142480471: shr ebx, 0xa
    rbx = t95;

    // 0x1424804b6: mov r13, qword ptr [rbp - 0x140]
    r13 = v4175;

    // 0x1424804c3: mov eax, dword ptr [rbp - 0xa0]
    rax = t82;

    // 0x1424804c9: shr eax, 0xc
    rax = t96;

    // 0x1424804cc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4714;

    // 0x1424804d3: lea edx, [r14 + rdi]
    rdx = t88;

    // 0x1424804d7: lea eax, [rax + rdx*2]
    rax = t97;

    // 0x1424804e3: mov r10d, r15d
    r10 = t91;

    // 0x1424804e6: add eax, r15d
    rax = t91;

    // 0x1424804e9: mov r12d, dword ptr [rbp - 0x24]
    r12 = t89;

    // 0x1424804ed: mov ecx, r12d
    rcx = t89;

    // 0x1424804f0: sub ecx, eax
    rcx = t98;

    // 0x1424804f2: add ecx, r14d
    rcx = t98;

    // 0x1424804f5: mov ebx, ecx
    rbx = t98;

    // 0x1424804f7: shl ecx, 0xd
    rcx = t99;

    // 0x1424804fa: add ecx, dword ptr [rbp - 0xc0]
    rcx = t100;

    // 0x14248050e: and edx, ecx
    rdx = t101;

    // 0x142480510: and ebx, ecx
    rbx = t102;

    // 0x14248051d: mov r11d, dword ptr [rbp - 0x58]
    r11 = t81;

    // 0x142480521: shr r11d, 0x1a
    r11 = t103;

    // 0x14248052f: sete dil
    rdi = t104;

    // 0x142480533: mov r15d, dword ptr [rbp - 0x50]
    r15 = t105;

    // 0x142480537: and r15b, dil
    r15 = t106;

    // 0x14248053e: seta r8b
    r8 = t107;

    // 0x142480542: or r8b, r15b
    r8 = t108;

    // 0x142480545: mov r15d, r12d
    r15 = t89;

    // 0x142480548: add r15d, r14d
    r15 = t89;

    // 0x14248054b: and r15d, esi
    r15 = t109;

    // 0x142480556: seta dil
    rdi = t110;

    // 0x14248055a: add r14d, dword ptr [rbp - 0xe0]
    r14 = t89;

    // 0x142480568: sete sil
    rsi = t111;

    // 0x14248056c: add r9b, r11b
    r9 = t112;

    // 0x14248056f: add r9b, r8b
    r9 = t113;

    // 0x142480572: shr edx, 0xc
    rdx = t114;

    // 0x142480575: lea r8d, [r9 + r9]
    r8 = t115;

    // 0x142480580: or dl, r8b
    rdx = t116;

    // 0x142480583: mov r14, r13
    r14 = v5000;

    // 0x14248058d: and dl, r8b
    rdx = t117;

    // 0x142480590: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4700;

    // 0x142480597: and r8b, sil
    r8 = t118;

    // 0x14248059a: or r8b, dil
    r8 = t119;

    // 0x1424805a1: seta bl
    rbx = t120;

    // 0x1424805a9: sete al
    rax = t121;

    // 0x1424805ac: mov esi, r10d
    rsi = t91;

    // 0x1424805af: and sil, al
    rsi = t122;

    // 0x1424805b2: or sil, bl
    rsi = t123;

    // 0x1424805b5: add sil, dl
    rsi = t123;

    // 0x1424805b8: lea eax, [r9 + rcx]
    rax = t124;

    // 0x1424805bc: add al, r8b
    rax = t125;

    // 0x1424805bf: sub al, sil
    rax = t126;

    // 0x1424805c2: movzx eax, al
    rax = t127;

    // 0x1424805c5: shl eax, 0x1a
    rax = t128;

    // 0x1424805cd: mov r13d, dword ptr [rbp - 8]
    r13 = t100;

    // 0x1424805d1: and r13d, edx
    r13 = t129;

    // 0x1424805d4: or r13d, eax
    r13 = t130;

    // 0x142480604: mov r9, qword ptr [rbp - 0x138]
    r9 = v4033;

    // 0x14248060b: mov rsi, r9
    rsi = v5460;

    // 0x14248060e: shr rsi, 0x34
    rsi = t131;

    // 0x142480612: mov r12, r9
    r12 = v5460;

    // 0x142480615: shr r12, 0x1a
    r12 = t132;

    // 0x142480619: mov r8d, r9d
    r8 = t133;

    // 0x14248061c: neg r8d
    r8 = t134;

    // 0x142480624: and r8d, edi
    r8 = t135;

    // 0x14248062a: sub edx, r9d
    rdx = t136;

    // 0x14248062d: mov r14, r9
    r14 = v5460;

    // 0x142480630: and edx, edi
    rdx = t137;

    // 0x14248063d: seta bl
    rbx = t138;

    // 0x142480645: setne dil
    rdi = t139;

    // 0x142480649: lea r10d, [r12 + rdi]
    r10 = t140;

    // 0x142480650: sub r8d, r10d
    r8 = t141;

    // 0x142480653: neg r10d
    r10 = t142;

    // 0x142480656: and r10d, r11d
    r10 = t143;

    // 0x142480659: add r8d, ebx
    r8 = t144;

    // 0x14248065c: mov r9d, r8d
    r9 = t144;

    // 0x14248065f: and r9d, r11d
    r9 = t145;

    // 0x142480668: seta r11b
    r11 = t146;

    // 0x14248066f: add ecx, ebx
    rcx = t147;

    // 0x142480671: sete r9b
    r9 = t148;

    // 0x142480675: and r9d, ebx
    r9 = t149;

    // 0x142480678: or r9d, r11d
    r9 = t150;

    // 0x142480682: setne cl
    rcx = t151;

    // 0x142480685: sete bl
    rbx = t152;

    // 0x142480688: and ebx, edi
    rbx = t153;

    // 0x14248068a: or ebx, ecx
    rbx = t154;

    // 0x14248068c: add ebx, esi
    rbx = t155;

    // 0x14248068e: sub r9d, ebx
    r9 = t156;

    // 0x142480695: setne cl
    rcx = t157;

    // 0x142480698: lea edi, [r8 + rcx]
    rdi = t158;

    // 0x1424806a7: sete bl
    rbx = t159;

    // 0x1424806aa: setne r10b
    r10 = t160;

    // 0x1424806ae: and ebx, ecx
    rbx = t161;

    // 0x1424806b0: or r10d, ebx
    r10 = t162;

    // 0x1424806b3: lea ecx, [r9 + r10]
    rcx = t163;

    // 0x1424806b7: dec ecx
    rcx = t164;

    // 0x1424806b9: shr ecx, 0xb
    rcx = t165;

    // 0x1424806bc: and ecx, 1
    rcx = t166;

    // 0x1424806bf: lea r10d, [r14 + 1]
    r10 = t167;

    // 0x1424806ca: and r10d, ebx
    r10 = t168;

    // 0x1424806d4: sete dil
    rdi = t169;

    // 0x1424806d8: add r12d, edi
    r12 = t170;

    // 0x1424806ef: sete r10b
    r10 = t171;

    // 0x1424806f3: and r10d, edi
    r10 = t172;

    // 0x1424806f6: add r10d, esi
    r10 = t173;

    // 0x142480700: mov esi, r10d
    rsi = t173;

    // 0x142480703: shr esi, 0xb
    rsi = t174;

    // 0x142480706: and esi, 1
    rsi = t175;

    // 0x142480709: mov edi, esi
    rdi = t175;

    // 0x14248070b: and dil, cl
    rdi = t176;

    // 0x14248070e: xor dil, cl
    rdi = t177;

    // 0x142480711: shl r8, 0x1a
    r8 = t178;

    // 0x142480715: or rdx, r8
    rdx = t179;

    // 0x142480718: shl r9, 0x34
    r9 = t180;

    // 0x142480726: and rdx, rcx
    rdx = t181;

    // 0x142480729: or rdx, r9
    rdx = t182;

    // 0x142480736: mov r8, rdx
    r8 = v5961;

    // 0x142480739: xor r8, r10
    r8 = t183;

    // 0x14248073c: imul r8, r10
    r8 = t184;

    // 0x142480740: mov rcx, r8
    rcx = v5979;

    // 0x142480743: shr rcx, 0x3c
    rcx = t185;

    // 0x142480747: mov r9, r8
    r9 = v5979;

    // 0x14248074a: shr r9, 0x20
    r9 = t186;

    // 0x14248074e: shr r9, cl
    r9 = t187;

    // 0x142480751: xor r9, r8
    r9 = t188;

    // 0x14248075e: mov rbx, rdx
    rbx = v5961;

    // 0x142480761: xor rbx, r11
    rbx = t189;

    // 0x142480764: imul rbx, r11
    rbx = t190;

    // 0x142480768: mov rcx, rbx
    rcx = v6026;

    // 0x14248076b: shr rcx, 0x3c
    rcx = t191;

    // 0x14248076f: mov r8, rbx
    r8 = v6026;

    // 0x142480772: shr r8, 0x20
    r8 = t192;

    // 0x142480776: shr r8, cl
    r8 = t193;

    // 0x142480779: imul r9, r10
    r9 = t194;

    // 0x14248077d: xor r8, rbx
    r8 = t195;

    // 0x142480780: imul r8, r11
    r8 = t196;

    // 0x142480784: xor r9, r8
    r9 = t197;

    // 0x142480791: mov r11, rdx
    r11 = v5961;

    // 0x142480794: xor r11, r10
    r11 = t198;

    // 0x142480797: imul r11, r10
    r11 = t199;

    // 0x14248079b: mov rcx, r11
    rcx = v6088;

    // 0x14248079e: shr rcx, 0x3c
    rcx = t200;

    // 0x1424807a2: mov rbx, r11
    rbx = v6088;

    // 0x1424807a5: shr rbx, 0x20
    rbx = t201;

    // 0x1424807a9: shr rbx, cl
    rbx = t202;

    // 0x1424807b6: xor rcx, r9
    rcx = t203;

    // 0x1424807b9: xor rbx, r11
    rbx = t204;

    // 0x1424807bc: imul rbx, r10
    rbx = t205;

    // 0x1424807c0: xor rbx, r8
    rbx = t206;

    // 0x1424807cd: xor r9, rbx
    r9 = t207;

    // 0x1424807d0: or r9, rcx
    r9 = t208;

    // 0x1424807dd: xor rdx, r10
    rdx = t209;

    // 0x1424807e0: imul rdx, r10
    rdx = t210;

    // 0x1424807e4: mov rcx, rdx
    rcx = v6169;

    // 0x1424807e7: shr rcx, 0x3c
    rcx = t211;

    // 0x1424807eb: mov r11, rdx
    r11 = v6169;

    // 0x1424807ee: shr r11, 0x20
    r11 = t212;

    // 0x1424807f2: shr r11, cl
    r11 = t213;

    // 0x1424807f5: xor r11, rdx
    r11 = t214;

    // 0x1424807f8: imul r11, r10
    r11 = t215;

    // 0x1424807fc: xor r11, r8
    r11 = t216;

    // 0x142480809: xor rcx, r11
    rcx = t217;

    // 0x14248080c: or rcx, r9
    rcx = t218;

    // 0x14248080f: setne dl
    rdx = t219;

    // 0x14248081c: mov r10, qword ptr [rbp - 0x38]
    r10 = v2807;

    // 0x142480823: mov r14, qword ptr [rbp - 0x60]
    r14 = v3627;

    // 0x142480837: not dil
    rdi = t220;

    // 0x14248083a: and dl, dil
    rdx = t221;

    // 0x14248083d: and sil, dl
    rsi = t222;

    // 0x142480840: xor sil, dl
    rsi = t223;

    // 0x142480843: movzx esi, sil
    rsi = t224;

    // 0x142480847: mov rdx, rsi
    rdx = v6290;

    // 0x14248084a: mov r11, rsi
    r11 = v6290;

    // 0x14248084d: imul rdx, rax
    rdx = t225;

    // 0x142480851: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4085;

    // 0x142480855: imul rcx, rdi
    rcx = t226;

    // 0x142480859: add rcx, rax
    rcx = t227;

    // 0x14248085c: sub rcx, rdx
    rcx = t228;

    // 0x14248085f: mov r9, qword ptr [rbp - 0x18]
    r9 = v2908;

    // 0x142480863: imul rcx, r9
    rcx = v6314;

    // 0x142480877: sub rax, rdx
    rax = t229;

    // 0x14248087a: sub rax, rcx
    rax = t230;

    // 0x142480887: add rsi, rax
    rsi = t231;

    // 0x14248088a: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2803;

    // 0x142480891: add r15, rdx
    r15 = t232;

    // 0x142480894: add r15, rcx
    r15 = t233;

    // 0x142480897: mov r8, qword ptr [rbp - 0x70]
    r8 = v2878;

    // 0x14248089b: imul rsi, r8
    rsi = v6363;

    // 0x14248089f: add r15, rsi
    r15 = t234;

    // 0x1424808b3: mov rcx, qword ptr [rbp - 8]
    rcx = v5423;

    // 0x1424808e4: mov rsi, r11
    rsi = v6294;

    // 0x1424808e7: mov r14, r11
    r14 = v6294;

    // 0x1424808f1: imul rsi, rdx
    rsi = t235;

    // 0x1424808f5: imul rcx, rdi
    rcx = t236;

    // 0x1424808f9: add rcx, rdx
    rcx = t237;

    // 0x1424808fc: sub rcx, rsi
    rcx = t238;

    // 0x1424808ff: imul rcx, r9
    rcx = v6509;

    // 0x142480913: sub rdx, rsi
    rdx = t239;

    // 0x142480916: sub rdx, rcx
    rdx = t240;

    // 0x142480923: add rdi, rdx
    rdi = t241;

    // 0x142480929: add rax, rsi
    rax = t242;

    // 0x14248092c: add rax, rcx
    rax = t243;

    // 0x14248092f: imul rdi, r8
    rdi = v6556;

    // 0x142480933: mov r11, r8
    r11 = v6397;

    // 0x142480936: add rax, rdi
    rax = t244;

    // 0x142480963: imul rdi, r9
    rdi = v6630;

    // 0x1424809a8: mov r9, qword ptr [rbp - 0x130]
    r9 = v3063;

    // 0x1424809af: mov r8, r9
    r8 = v6705;

    // 0x1424809b2: xor r8, rdi
    r8 = v6703;

    // 0x1424809b9: mov rcx, r8
    rcx = v6716;

    // 0x1424809c0: mov r10, r8
    r10 = v6716;

    // 0x1424809ca: imul rsi, r11
    rsi = v6669;

    // 0x1424809d8: mov r12, r10
    r12 = v6764;

    // 0x1424809e5: mov r8, r9
    r8 = v6705;

    // 0x1424809e8: mov r11, r9
    r11 = v6705;

    // 0x1424809eb: xor r8, rdi
    r8 = v6770;

    // 0x1424809f2: mov rcx, r8
    rcx = v6783;

    // 0x1424809f9: mov rsi, r8
    rsi = v6783;

    // 0x142480a0d: mov r10, r11
    r10 = v6774;

    // 0x142480a10: xor r10, r9
    r10 = v6812;

    // 0x142480a17: mov rcx, r10
    rcx = v6823;

    // 0x142480a1e: mov rbx, r10
    rbx = v6823;

    // 0x142480a6d: mov r10, r11
    r10 = v6774;

    // 0x142480a70: xor r10, r9
    r10 = v6938;

    // 0x142480a77: mov rcx, r10
    rcx = v6949;

    // 0x142480a7e: mov rbx, r10
    rbx = v6949;

    // 0x142480a85: shr rbx, cl
    rbx = v6964;

    // 0x142480a88: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4107;

    // 0x142480a8f: mov r12, qword ptr [rbp - 0x80]
    r12 = v4195;

    // 0x142480acb: mov r9, r11
    r9 = v6774;

    // 0x142480ace: xor r9, r8
    r9 = v7052;

    // 0x142480ad5: mov rcx, r9
    rcx = v7063;

    // 0x142480adc: mov r10, r9
    r10 = v7063;

    // 0x142480b23: sub rsi, rdi
    rsi = v7166;

    // 0x142480b26: imul rsi, r14
    rsi = t245;

    // 0x142480b2a: add rsi, rdi
    rsi = v7176;

    // 0x142480b37: mov r11, qword ptr [rbp - 0x98]
    r11 = v3979;

    // 0x142480b3e: mov rdi, r11
    rdi = v7190;

    // 0x142480b41: xor rdi, r9
    rdi = t246;

    // 0x142480b44: imul rdi, r9
    rdi = t247;

    // 0x142480b48: mov rcx, rdi
    rcx = v7201;

    // 0x142480b4b: shr rcx, 0x3c
    rcx = t248;

    // 0x142480b4f: mov r8, rdi
    r8 = v7201;

    // 0x142480b52: shr r8, 0x20
    r8 = t249;

    // 0x142480b56: shr r8, cl
    r8 = t250;

    // 0x142480b59: xor r8, rdi
    r8 = t251;

    // 0x142480b66: mov rbx, r11
    rbx = v7190;

    // 0x142480b69: xor rbx, r10
    rbx = t252;

    // 0x142480b6c: imul rbx, r10
    rbx = t253;

    // 0x142480b70: mov rcx, rbx
    rcx = v7248;

    // 0x142480b73: shr rcx, 0x3c
    rcx = t254;

    // 0x142480b77: mov rdi, rbx
    rdi = v7248;

    // 0x142480b7a: shr rdi, 0x20
    rdi = t255;

    // 0x142480b7e: shr rdi, cl
    rdi = t256;

    // 0x142480b81: imul r8, r9
    r8 = t257;

    // 0x142480b85: xor rdi, rbx
    rdi = t258;

    // 0x142480b88: imul rdi, r10
    rdi = t259;

    // 0x142480b8c: xor r8, rdi
    r8 = t260;

    // 0x142480b99: mov r10, r11
    r10 = v7190;

    // 0x142480b9c: xor r10, r9
    r10 = t261;

    // 0x142480b9f: imul r10, r9
    r10 = t262;

    // 0x142480ba3: mov rcx, r10
    rcx = v7310;

    // 0x142480ba6: shr rcx, 0x3c
    rcx = t263;

    // 0x142480baa: mov rbx, r10
    rbx = v7310;

    // 0x142480bad: shr rbx, 0x20
    rbx = t264;

    // 0x142480bb1: shr rbx, cl
    rbx = t265;

    // 0x142480bbe: xor rcx, r8
    rcx = t266;

    // 0x142480bc1: xor rbx, r10
    rbx = t267;

    // 0x142480bc4: imul rbx, r9
    rbx = t268;

    // 0x142480bc8: xor rbx, rdi
    rbx = t269;

    // 0x142480bd5: xor r8, rbx
    r8 = t270;

    // 0x142480bd8: or r8, rcx
    r8 = t271;

    // 0x142480be5: mov r10, r11
    r10 = v7190;

    // 0x142480be8: mov r15, r11
    r15 = v7190;

    // 0x142480beb: xor r10, r9
    r10 = t272;

    // 0x142480bee: imul r10, r9
    r10 = t273;

    // 0x142480bf2: mov rcx, r10
    rcx = v7395;

    // 0x142480bf5: shr rcx, 0x3c
    rcx = t274;

    // 0x142480bf9: mov rbx, r10
    rbx = v7395;

    // 0x142480bfc: shr rbx, 0x20
    rbx = t275;

    // 0x142480c00: shr rbx, cl
    rbx = t276;

    // 0x142480c03: xor rbx, r10
    rbx = t277;

    // 0x142480c06: imul rbx, r9
    rbx = t278;

    // 0x142480c0a: xor rbx, rdi
    rbx = t279;

    // 0x142480c17: xor rcx, rbx
    rcx = t280;

    // 0x142480c1a: mov r12, qword ptr [rbp - 0x18]
    r12 = v2908;

    // 0x142480c21: mov r10, qword ptr [rbp - 0x38]
    r10 = v2807;

    // 0x142480c32: sub r14, rsi
    r14 = t281;

    // 0x142480c3d: imul r14, r9
    r14 = v7466;

    // 0x142480c44: or rcx, r8
    rcx = t282;

    // 0x142480c51: mov r8, qword ptr [rbp - 0x48]
    r8 = v6403;

    // 0x142480c60: sete r9b
    r9 = t283;

    // 0x142480c64: mov r11, r9
    r11 = v7522;

    // 0x142480c71: mov r9, r15
    r9 = v7386;

    // 0x142480c74: xor r9, r8
    r9 = t284;

    // 0x142480c77: imul r9, r8
    r9 = t285;

    // 0x142480c7b: mov rcx, r9
    rcx = v7537;

    // 0x142480c7e: shr rcx, 0x3c
    rcx = t286;

    // 0x142480c82: mov rbx, r9
    rbx = v7537;

    // 0x142480c85: shr rbx, 0x20
    rbx = t287;

    // 0x142480c89: shr rbx, cl
    rbx = t288;

    // 0x142480c9a: xor rbx, r9
    rbx = t289;

    // 0x142480c9d: imul rbx, r8
    rbx = t290;

    // 0x142480ca1: xor rbx, rdi
    rbx = t291;

    // 0x142480ca4: sub rbx, rsi
    rbx = t292;

    // 0x142480ca7: sub rbx, r14
    rbx = t293;

    // 0x142480cb4: add r9, rbx
    r9 = t294;

    // 0x142480cb7: mov rax, r12
    rax = v7451;

    // 0x142480cba: mov r8, r11
    r8 = v7524;

    // 0x142480cbd: and r8d, eax
    r8 = t295;

    // 0x142480cc4: mov r11, qword ptr [rbp - 0x20]
    r11 = v4085;

    // 0x142480cc8: and r11d, eax
    r11 = t296;

    // 0x142480cd9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2822;

    // 0x142480cdd: xor rdx, rax
    rdx = t297;

    // 0x142480ce0: imul rdx, rax
    rdx = t298;

    // 0x142480ce4: mov rcx, rdx
    rcx = v7678;

    // 0x142480ce7: shr rcx, 0x3c
    rcx = t299;

    // 0x142480ceb: mov rdi, rdx
    rdi = v7678;

    // 0x142480cee: shr rdi, 0x20
    rdi = t300;

    // 0x142480cf2: shr rdi, cl
    rdi = t301;

    // 0x142480cf5: xor rdi, rdx
    rdi = t302;

    // 0x142480cf8: imul rdi, rax
    rdi = t303;

    // 0x142480cfc: xor rdi, qword ptr [rbp - 0xd8]
    rdi = t304;

    // 0x142480d03: mov r12, r9
    r12 = v7615;

    // 0x142480d06: imul r12, r8
    r12 = t305;

    // 0x142480d0a: sub rdi, rsi
    rdi = t306;

    // 0x142480d0d: sub rdi, r14
    rdi = t307;

    // 0x142480d10: sub rdi, r12
    rdi = t308;

    // 0x142480d1d: add rdx, rdi
    rdx = t309;

    // 0x142480d2a: mov r8, qword ptr [rbp - 0x40]
    r8 = v3966;

    // 0x142480d2e: mov r9, r8
    r9 = v7767;

    // 0x142480d38: mov rcx, r9
    rcx = v7778;

    // 0x142480d3f: mov rdi, r9
    rdi = v7778;

    // 0x142480d53: mov r15, r8
    r15 = v7767;

    // 0x142480d56: mov r13, r8
    r13 = v7767;

    // 0x142480d60: mov rcx, r15
    rcx = v7820;

    // 0x142480d67: mov r8, r15
    r8 = v7820;

    // 0x142480d99: mov r9, r13
    r9 = v7811;

    // 0x142480da3: mov rcx, r9
    rcx = v7898;

    // 0x142480daa: mov rbx, r9
    rbx = v7898;

    // 0x142480dd5: mov rbx, r13
    rbx = v7811;

    // 0x142480ddf: mov rcx, rbx
    rcx = v7965;

    // 0x142480de6: mov r15, rbx
    r15 = v7965;

    // 0x142480e0a: imul rdx, r11
    rdx = t310;

    // 0x142480e0e: mov r11, qword ptr [rbp - 0x70]
    r11 = v2878;

    // 0x142480e18: lea r10, [r14 + r12]
    r10 = t311;

    // 0x142480e1c: add r10, rsi
    r10 = t312;

    // 0x142480e1f: add r10, rdx
    r10 = t313;

    // 0x142480e2c: sub rdi, r10
    rdi = t314;

    // 0x142480e32: imul rdi, rcx
    rdi = v8063;

    // 0x142480e36: mov r15, rcx
    r15 = v8071;

    // 0x142480e47: mov r11, rax
    r11 = v8090;

    // 0x142480e54: mov rbx, r13
    rbx = v7811;

    // 0x142480e5e: mov rcx, rbx
    rcx = v8110;

    // 0x142480e65: mov rax, rbx
    rax = v8110;

    // 0x142480e83: mov r13, qword ptr [rbp - 0x108]
    r13 = v3927;

    // 0x142480e94: sub rax, rsi
    rax = t315;

    // 0x142480e97: sub rax, r14
    rax = t316;

    // 0x142480e9a: sub rax, r12
    rax = t317;

    // 0x142480e9d: sub rax, rdx
    rax = t318;

    // 0x142480ea0: sub rax, rdi
    rax = t319;

    // 0x142480ead: add rcx, rax
    rcx = t320;

    // 0x142480eb0: add r10, r13
    r10 = t321;

    // 0x142480eb3: add r10, rdi
    r10 = t322;

    // 0x142480eb6: mov rdx, r11
    rdx = v8097;

    // 0x142480ec7: add r10, rax
    r10 = t323;

    // 0x142480eca: add r10, rcx
    r10 = v8262;

    // 0x142480ecd: mov rbx, r10
    rbx = v8270;

    // 0x142480ed4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6925;

    // 0x142480edc: mov rdi, qword ptr [rbp - 8]
    rdi = v7127;

    // 0x142480ee3: mov r9, qword ptr [rbp - 0x110]
    r9 = v3940;

    // 0x142480eea: mov r11, qword ptr [rbp - 0x88]
    r11 = v7509;

    // 0x142480ef1: sub r9, r11
    r9 = v8309;

    // 0x142480ef4: mov r10, qword ptr [rbp - 0x90]
    r10 = v6294;

    // 0x142480efb: mov rcx, r10
    rcx = v8321;

    // 0x142480efe: mov r14, qword ptr [rbp - 0x80]
    r14 = v7628;

    // 0x142480f02: or rcx, r14
    rcx = t324;

    // 0x142480f05: mov r12, qword ptr [rbp - 0x10]
    r12 = v7474;

    // 0x142480f09: mov rsi, r12
    rsi = v8334;

    // 0x142480f0f: or rsi, rdx
    rsi = v8338;

    // 0x142480f1d: mov rax, rsi
    rax = v8345;

    // 0x142480f20: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7144;

    // 0x142480f24: or rax, rsi
    rax = v8374;

    // 0x142480f27: mov r8, qword ptr [rbp - 0x20]
    r8 = v7649;

    // 0x142480f2b: or rax, r8
    rax = t325;

    // 0x142480f2e: or rax, rcx
    rax = t326;

    // 0x142480f35: or rcx, r12
    rcx = t327;

    // 0x142480f38: or rdi, rcx
    rdi = t328;

    // 0x142480f3b: mov r12, rdi
    r12 = v8419;

    // 0x142480f42: or rcx, rsi
    rcx = v8412;

    // 0x142480f45: mov rax, rsi
    rax = v8376;

    // 0x142480f48: imul rcx, r9
    rcx = t329;

    // 0x142480f5a: sub rsi, r11
    rsi = v8454;

    // 0x142480f5d: sub rsi, rcx
    rsi = t330;

    // 0x142480f6a: add rdi, rsi
    rdi = t331;

    // 0x142480f6d: imul rdi, r8
    rdi = t332;

    // 0x142480f71: add rdi, rcx
    rdi = t333;

    // 0x142480f74: mov rsi, r9
    rsi = v8313;

    // 0x142480f77: sub rsi, rdi
    rsi = t334;

    // 0x142480f7a: lea rcx, [rdi + r11]
    rcx = v8491;

    // 0x142480f7e: neg rdi
    rdi = t335;

    // 0x142480f81: imul rdi, r15
    rdi = v8511;

    // 0x142480f85: mov r9, r15
    r9 = v8077;

    // 0x142480f88: add rcx, rdi
    rcx = t336;

    // 0x142480f8b: sub rsi, rdi
    rsi = t337;

    // 0x142480f92: add rsi, rcx
    rsi = v8525;

    // 0x142480f95: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2673;

    // 0x142480fb1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3953;

    // 0x142480fb8: imul rsi, rdx
    rsi = t338;

    // 0x142480fbc: mov r15, r12
    r15 = v8426;

    // 0x142480fbf: imul r15, rdx
    r15 = t339;

    // 0x142480fcd: mov rdi, r15
    rdi = v8589;

    // 0x142480fd0: imul rdi, rdx
    rdi = t340;

    // 0x142480fd4: add rdi, rsi
    rdi = t341;

    // 0x142480fde: imul r15, rcx
    r15 = t342;

    // 0x142480fec: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x142480ff0: imul r11, rdx
    r11 = t343;

    // 0x142480ff4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3979;

    // 0x142480ffb: sub r11, rcx
    r11 = t344;

    // 0x142481002: mov r8, rax
    r8 = v8446;

    // 0x142481005: add r11, rcx
    r11 = v8632;

    // 0x142481008: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3023;

    // 0x14248100f: sub rbx, r11
    rbx = t345;

    // 0x142481012: add rbx, qword ptr [rbp - 0x118]
    rbx = t346;

    // 0x142481019: sub rdx, r11
    rdx = t347;

    // 0x14248101c: mov rax, r10
    rax = v8321;

    // 0x14248101f: mov r12, r10
    r12 = v8321;

    // 0x142481022: imul rax, rdx
    rax = t348;

    // 0x14248102d: sub rdx, rax
    rdx = t349;

    // 0x14248103e: add rcx, rdx
    rcx = t350;

    // 0x142481041: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7474;

    // 0x142481045: imul rcx, rsi
    rcx = v8722;

    // 0x142481049: mov r10, qword ptr [rbp - 0x30]
    r10 = v2822;

    // 0x14248104d: sub r10, r11
    r10 = t351;

    // 0x142481050: sub r10, rax
    r10 = t352;

    // 0x142481053: sub r10, rcx
    r10 = t353;

    // 0x142481056: imul r10, r14
    r10 = t354;

    // 0x14248105a: mov rdx, r14
    rdx = v8325;

    // 0x14248105d: sub rbx, rax
    rbx = t355;

    // 0x142481060: sub rbx, rcx
    rbx = t356;

    // 0x142481063: mov r14, qword ptr [rbp - 0x40]
    r14 = v3966;

    // 0x14248106e: sub r14, r11
    r14 = t357;

    // 0x142481071: sub r14, rax
    r14 = t358;

    // 0x142481074: sub r14, rcx
    r14 = t359;

    // 0x142481077: lea rax, [rcx + r10]
    rax = t360;

    // 0x14248107f: sub rbx, r10
    rbx = t361;

    // 0x142481082: sub r14, r10
    r14 = t362;

    // 0x142481093: mov rcx, r13
    rcx = v8159;

    // 0x1424810cf: add rax, rcx
    rax = v8907;

    // 0x1424810d2: imul rax, r12
    rax = t363;

    // 0x1424810dd: sub rcx, rax
    rcx = t364;

    // 0x1424810ea: add rax, rcx
    rax = t365;

    // 0x1424810ed: add rax, 0xc0ab6
    rax = t366;

    // 0x1424810f3: imul rax, rsi
    rax = v8950;

    // 0x1424810fe: sub rcx, rax
    rcx = t367;

    // 0x14248110b: add rax, rcx
    rax = t368;

    // 0x14248110e: imul rax, rdx
    rax = t369;

    // 0x142481119: sub rcx, rax
    rcx = t370;

    // 0x142481126: add rax, rcx
    rax = t371;

    // 0x142481129: mov r8, qword ptr [rbp - 0x20]
    r8 = v7649;

    // 0x14248112d: imul rax, r8
    rax = t372;

    // 0x142481135: sub rcx, rax
    rcx = t373;

    // 0x142481142: add rax, rcx
    rax = t374;

    // 0x142481145: mov rdi, r9
    rdi = v8523;

    // 0x142481148: imul rax, r9
    rax = v9051;

    // 0x142481150: sub rcx, rax
    rcx = t375;

    // 0x14248115d: add r9, rcx
    r9 = t376;

    // 0x142481169: mov rcx, r12
    rcx = v8684;

    // 0x14248116c: imul edx, ecx
    rdx = t377;

    // 0x142481176: mov r12, r13
    r12 = v8893;

    // 0x142481183: imul r10d, ecx
    r10 = t378;

    // 0x142481187: imul rbx, r8
    rbx = t379;

    // 0x14248118b: mov r13, r8
    r13 = v9024;

    // 0x14248118e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8842;

    // 0x142481192: sub rcx, rbx
    rcx = t380;

    // 0x14248119c: imul rcx, rdi
    rcx = v9153;

    // 0x1424811a0: mov rsi, rcx
    rsi = v9172;

    // 0x1424811a7: mov r8, rdi
    r8 = v9059;

    // 0x1424811aa: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8701;

    // 0x1424811ae: sub rcx, qword ptr [rbp - 0x30]
    rcx = t381;

    // 0x1424811b2: sub rcx, rbx
    rcx = t382;

    // 0x1424811b5: sub rcx, rsi
    rcx = t383;

    // 0x1424811b8: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8254;

    // 0x1424811c4: sub eax, edx
    rax = t384;

    // 0x1424811c6: lea edx, [rax + r14]
    rdx = t385;

    // 0x1424811ca: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7474;

    // 0x1424811ce: imul edx, ecx
    rdx = t385;

    // 0x1424811d8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8169;

    // 0x1424811dc: add eax, edi
    rax = t386;

    // 0x1424811de: sub eax, edx
    rax = t387;

    // 0x1424811ee: add r10d, r12d
    r10 = t388;

    // 0x1424811f1: sub r14d, r10d
    r14 = t389;

    // 0x1424811f4: imul r14d, ecx
    r14 = t389;

    // 0x1424811f8: mov rax, rdi
    rax = v9263;

    // 0x1424811ff: sub eax, r10d
    rax = t390;

    // 0x142481202: sub eax, r14d
    rax = t391;

    // 0x142481217: or rsi, r8
    rsi = v9189;

    // 0x142481228: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3953;

    // 0x14248122f: imul rax, rcx
    rax = t392;

    // 0x142481233: imul rcx, rdx
    rcx = t393;

    // 0x142481237: add rax, r15
    rax = t394;

    // 0x14248123a: add rcx, r15
    rcx = t395;

    // 0x14248123d: mov r8, qword ptr [rbp - 0x88]
    r8 = v7509;

    // 0x142481244: add rax, r8
    rax = v9405;

    // 0x142481247: imul rax, r13
    rax = t396;

    // 0x14248124b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8601;

    // 0x142481252: add rdx, rax
    rdx = t397;

    // 0x142481255: sub rcx, rax
    rcx = t398;

    // 0x142481258: imul rcx, rsi
    rcx = v9445;

    // 0x14248125c: add rcx, rdx
    rcx = t399;

    // 0x14248125f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2673;

    // 0x14248126a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8784;

    // 0x142481271: sub rcx, r8
    rcx = v9478;

    // 0x142481274: mov rax, qword ptr [rbp - 0x50]
    rax = v8394;

    // 0x142481278: imul rax, rcx
    rax = t400;

    // 0x14248127c: add rax, r8
    rax = v9490;

    // 0x142481291: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3994;

    // 0x142481298: imul rdx, rcx
    rdx = t401;

    // 0x14248129c: mov rax, qword ptr [rbp - 8]
    rax = v8419;

    // 0x1424812a0: imul rax, rcx
    rax = t402;

    // 0x1424812ae: mov r9, rax
    r9 = v9525;

    // 0x1424812b1: imul r9, r8
    r9 = t403;

    // 0x1424812b5: add r9, rdx
    r9 = t404;

    // 0x1424812ca: imul r12, rcx
    r12 = t405;

    // 0x1424812ce: add rdx, r12
    rdx = t406;

    // 0x1424812d1: mov r12, rax
    r12 = v9525;

    // 0x1424812d4: imul r12, rbx
    r12 = t407;

    // 0x1424812e2: add rax, rdx
    rax = t408;

    // 0x1424812e5: imul rcx, r8
    rcx = t409;

    // 0x1424812e9: add rax, r12
    rax = t410;

    // 0x1424812ec: add rcx, r12
    rcx = t411;

    // 0x1424812ef: imul rax, r13
    rax = t412;

    // 0x1424812f3: mov r15, r13
    r15 = v9149;

    // 0x1424812f6: add r9, rax
    r9 = t413;

    // 0x1424812f9: sub rcx, rax
    rcx = t414;

    // 0x1424812fc: imul rcx, rsi
    rcx = v9618;

    // 0x142481300: add rcx, r9
    rcx = t415;

    // 0x14248131c: mov r9, qword ptr [rbp - 0x130]
    r9 = v3063;

    // 0x142481323: mov r12, qword ptr [rbp - 0x140]
    r12 = v4175;

    // 0x14248132d: mov r13, qword ptr [rbp - 0x90]
    r13 = v6294;

    // 0x142481334: mov rdx, r13
    rdx = v9667;

    // 0x142481337: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7144;

    // 0x14248133b: or rdx, rbx
    rdx = v9669;

    // 0x14248133e: imul rdx, r9
    rdx = t416;

    // 0x142481342: add r12, rdx
    r12 = t417;

    // 0x142481345: sub rax, r12
    rax = t418;

    // 0x142481348: imul rax, qword ptr [rbp - 0x10]
    rax = v9692;

    // 0x14248134d: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5023;

    // 0x142481354: shl ecx, 0xd
    rcx = t419;

    // 0x142481357: add ecx, dword ptr [rbp - 0xa0]
    rcx = t420;

    // 0x142481363: and ecx, r8d
    rcx = t421;

    // 0x142481366: movzx r8d, byte ptr [rbp - 0xf8]
    r8 = t422;

    // 0x14248136e: shl r8d, 0x1a
    r8 = t423;

    // 0x142481372: or ecx, r8d
    rcx = t424;

    // 0x142481375: add r12, rax
    r12 = t425;

    // 0x142481378: add rax, rdx
    rax = t426;

    // 0x14248137b: mov rdx, r9
    rdx = v9659;

    // 0x14248137e: sub rdx, rax
    rdx = t427;

    // 0x142481381: mov rax, qword ptr [rbp - 0x160]
    rax = v3078;

    // 0x142481388: sub rax, r12
    rax = t428;

    // 0x14248138b: mov r8, qword ptr [rbp - 0x80]
    r8 = v7628;

    // 0x14248138f: imul rax, r8
    rax = t429;

    // 0x142481393: sub rcx, r12
    rcx = t430;

    // 0x142481396: sub rcx, rax
    rcx = t431;

    // 0x142481399: mov r9, r15
    r9 = v9608;

    // 0x14248139c: imul rcx, r15
    rcx = t432;

    // 0x1424813a0: sub rdx, rax
    rdx = t433;

    // 0x1424813a3: sub rdx, rcx
    rdx = t434;

    // 0x1424813a6: imul rdx, rsi
    rdx = v9824;

    // 0x1424813aa: add rax, r12
    rax = t435;

    // 0x1424813ad: add rax, rcx
    rax = t436;

    // 0x1424813b0: add rax, rdx
    rax = t437;

    // 0x1424813ba: mov r15, qword ptr [rbp - 0x110]
    r15 = v8345;

    // 0x1424813c1: or r15, r8
    r15 = t438;

    // 0x1424813c4: or r15, r9
    r15 = t439;

    // 0x1424813c7: mov rax, qword ptr [rbp - 0xe8]
    rax = v5839;

    // 0x1424813ce: shl rax, 0x1a
    rax = t440;

    // 0x1424813d2: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5818;

    // 0x1424813d9: or rdx, rax
    rdx = t441;

    // 0x1424813e6: and rdx, rax
    rdx = t442;

    // 0x1424813e9: mov rax, qword ptr [rbp - 0xe0]
    rax = v5878;

    // 0x1424813f0: shl rax, 0x34
    rax = t443;

    // 0x1424813f4: or rdx, rax
    rdx = t444;

    // 0x1424813f7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4033;

    // 0x1424813fe: sub rcx, rdx
    rcx = t445;

    // 0x142481401: mov rax, rcx
    rax = v9932;

    // 0x142481404: mov rsi, rcx
    rsi = v9932;

    // 0x142481415: imul rcx, rdx
    rcx = t446;

    // 0x142481419: mov r12, rdx
    r12 = v9923;

    // 0x14248141c: sub rcx, rax
    rcx = v9950;

    // 0x14248141f: imul rcx, r13
    rcx = t447;

    // 0x142481423: mov edx, r13d
    rdx = t224;

    // 0x142481426: xor dl, 1
    rdx = t448;

    // 0x142481429: movzx edx, dl
    rdx = t449;

    // 0x14248142c: or rdx, r15
    rdx = t450;

    // 0x142481439: imul r8, rdx
    r8 = t451;

    // 0x142481447: add r9, r8
    r9 = t452;

    // 0x14248144a: imul r9, qword ptr [rbp - 0x170]
    r9 = t453;

    // 0x142481463: imul r8, rdx
    r8 = t454;

    // 0x142481471: add rdx, r8
    rdx = t455;

    // 0x142481474: imul rdx, qword ptr [rbp - 0x178]
    rdx = t456;

    // 0x142481483: lea rdx, [rax + r12]
    rdx = v9954;

    // 0x142481487: mov r8, rsi
    r8 = v9942;

    // 0x14248148a: sub r8, rax
    r8 = v10052;

    // 0x14248148d: add rdx, rcx
    rdx = t457;

    // 0x142481490: sub r8, rcx
    r8 = t458;

    // 0x142481493: imul r8, r15
    r8 = t459;

    // 0x142481497: add r8, rdx
    r8 = t460;

    // 0x1424814a1: mov rax, qword ptr [rbp - 0x98]
    rax = v8686;

    // 0x1424814a8: add rax, r11
    rax = t461;

    // 0x1424814ab: add rax, qword ptr [rbp - 0x30]
    rax = t462;

    // 0x1424814af: add rax, qword ptr [rbp - 0x120]
    rax = t463;

    // 0x1424814b6: add rax, qword ptr [rbp - 0x40]
    rax = t464;

    // 0x1424814ba: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9219;

    // 0x1424814be: add rcx, rax
    rcx = v10127;

    // 0x1424814c8: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9248;

    // 0x1424814cf: add ecx, dword ptr [rbp - 0x24]
    rcx = t465;

    // 0x1424814d2: mov rax, qword ptr [rbp - 0xb0]
    rax = v9283;

    // 0x1424814d9: add eax, ecx
    rax = t465;

    // 0x1424814db: add eax, 0x5d3d09fc
    rax = t466;

    // 0x1424814e6: add r14d, r10d
    r14 = t467;

    // 0x1424814e9: add r14d, dword ptr [rbp - 0x18]
    r14 = t467;

    // 0x1424814f4: mov rax, qword ptr [rbp - 0xb8]
    rax = v8893;

    // 0x142481513: add rax, qword ptr [rbp - 0x158]
    rax = v3981;

    // 0x14248151a: add rax, qword ptr [rbp - 0x118]
    rax = t468;

    // 0x142481521: add rax, qword ptr [rbp - 0x108]
    rax = t469;

    // 0x142481528: add rax, qword ptr [rbp - 0xd8]
    rax = t470;

    // 0x14248152f: add rax, qword ptr [rbp - 0x60]
    rax = t471;

    // 0x142481533: add rax, qword ptr [rbp - 0x58]
    rax = t472;

    // 0x142481537: add rax, qword ptr [rbp - 0xc0]
    rax = v10279;

    // 0x14248153e: add rax, qword ptr [rbp - 0x70]
    rax = t473;

    // 0x14248154c: add rcx, rax
    rcx = t474;

    // 0x14248154f: mov r12, rdi
    r12 = v9465;

    // 0x142481559: pop rbp
    rbp = v2057;

    // 0x14049bfaf: mov rsp, r12
    rsp = v10313;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8545;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9457;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9494;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v9630;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9852;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10004;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10035;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10082;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10137;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v10341;

    // 0x1401b0df3: mov r8, rcx
    r8 = v10341;

    // 0x1401b0df6: imul r8, rax
    r8 = t475;

    // 0x1401b0dfa: mov r14, r8
    r14 = v10493;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t476;

    // 0x1401b0e01: mov rcx, r8
    rcx = v10493;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t477;

    // 0x1401b0e08: mov r15, r14
    r15 = v10499;

    // 0x1401b0e0b: shr r15, cl
    r15 = t478;

    // 0x1401b0e17: xor r15, r8
    r15 = t479;

    // 0x1401b0e1a: imul r15, rax
    r15 = t480;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t481;

    // 0x1401b0e21: shr r14, cl
    r14 = t482;

    // 0x1401b0e24: xor r14, r8
    r14 = t483;

    // 0x1401b0e27: imul r14, rax
    r14 = t484;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t485;

    // 0x1401b0e38: imul rcx, r14
    rcx = t486;

    // 0x1401b0e46: xor rax, rcx
    rax = t487;

    // 0x1401b0e51: sub r8, rcx
    r8 = v10592;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t488;

    // 0x1401b0e69: neg rcx
    rcx = t489;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t490;

    // 0x1401b0e89: xor r8, rcx
    r8 = t491;

    // 0x1401b0e96: imul rcx, r15
    rcx = t492;

    // 0x1401b0ea1: neg rcx
    rcx = t493;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t494;

    // 0x1401b0eba: imul rcx, r14
    rcx = t495;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t496;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v10700;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v10688;

    // 0x14027c200: mov rax, rcx
    rax = v10715;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t497;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t498;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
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
    *(uint8_t*)0x7fff001fee77 = t506;
    *(uint8_t*)0x7fff001fee76 = t507;
    *(uint8_t*)0x7fff001fee75 = t508;
    *(uint8_t*)0x7fff001fee74 = t509;
    *(uint8_t*)0x7fff001fee73 = t510;
    *(uint8_t*)0x7fff001fee72 = t511;
    *(uint8_t*)0x7fff001fee71 = t512;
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
    *(uint8_t*)0x7fff001fee97 = t513;
    *(uint8_t*)0x7fff001fee96 = t514;
    *(uint8_t*)0x7fff001fee95 = t515;
    *(uint8_t*)0x7fff001fee94 = t516;
    *(uint8_t*)0x7fff001fee93 = t517;
    *(uint8_t*)0x7fff001fee92 = t518;
    *(uint8_t*)0x7fff001fee91 = t519;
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
    *(uint8_t*)0x7fff001feecf = t520;
    *(uint8_t*)0x7fff001feece = t521;
    *(uint8_t*)0x7fff001feecd = t522;
    *(uint8_t*)0x7fff001feecc = t523;
    *(uint8_t*)0x7fff001feecb = t524;
    *(uint8_t*)0x7fff001feeca = t525;
    *(uint8_t*)0x7fff001feec9 = t526;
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
    *(uint8_t*)0x7fff001fee27 = t527;
    *(uint8_t*)0x7fff001fee26 = t528;
    *(uint8_t*)0x7fff001fee25 = t529;
    *(uint8_t*)0x7fff001fee24 = t530;
    *(uint8_t*)0x7fff001fee23 = t531;
    *(uint8_t*)0x7fff001fee22 = t532;
    *(uint8_t*)0x7fff001fee21 = t533;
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
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t541;
    *(uint8_t*)0x7fff001fef3e = t542;
    *(uint8_t*)0x7fff001fef3d = t543;
    *(uint8_t*)0x7fff001fef3c = t544;
    *(uint8_t*)0x7fff001fef3b = t545;
    *(uint8_t*)0x7fff001fef3a = t546;
    *(uint8_t*)0x7fff001fef39 = t547;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t548;
    *(uint8_t*)0x7fff001fef46 = t549;
    *(uint8_t*)0x7fff001fef45 = t550;
    *(uint8_t*)0x7fff001fef44 = t551;
    *(uint8_t*)0x7fff001fef43 = t552;
    *(uint8_t*)0x7fff001fef42 = t553;
    *(uint8_t*)0x7fff001fef41 = t554;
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
    *(uint8_t*)0x7fff001fef67 = t555;
    *(uint8_t*)0x7fff001fef66 = t556;
    *(uint8_t*)0x7fff001fef65 = t557;
    *(uint8_t*)0x7fff001fef64 = t558;
    *(uint8_t*)0x7fff001fef63 = t559;
    *(uint8_t*)0x7fff001fef62 = t560;
    *(uint8_t*)0x7fff001fef61 = t561;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t562;
    *(uint8_t*)0x7fff001fef96 = t563;
    *(uint8_t*)0x7fff001fef95 = t564;
    *(uint8_t*)0x7fff001fef94 = t565;
    *(uint8_t*)0x7fff001fef93 = t566;
    *(uint8_t*)0x7fff001fef92 = t567;
    *(uint8_t*)0x7fff001fef91 = t568;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t569;
    *(uint8_t*)0x7fff001fef9e = t570;
    *(uint8_t*)0x7fff001fef9d = t571;
    *(uint8_t*)0x7fff001fef9c = t572;
    *(uint8_t*)0x7fff001fef9b = t573;
    *(uint8_t*)0x7fff001fef9a = t574;
    *(uint8_t*)0x7fff001fef99 = t575;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t576;
    *(uint8_t*)0x7fff001fefb6 = t577;
    *(uint8_t*)0x7fff001fefb5 = t578;
    *(uint8_t*)0x7fff001fefb4 = t579;
    *(uint8_t*)0x7fff001fefb3 = t580;
    *(uint8_t*)0x7fff001fefb2 = t581;
    *(uint8_t*)0x7fff001fefb1 = t582;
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

    // 0x140474fae: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fa10c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fa10d7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14247fddd: push rbp
    *(uint8_t*)0x7fff001fee37 = t555;
    *(uint8_t*)0x7fff001fee36 = t556;
    *(uint8_t*)0x7fff001fee35 = t557;
    *(uint8_t*)0x7fff001fee34 = t558;
    *(uint8_t*)0x7fff001fee33 = t559;
    *(uint8_t*)0x7fff001fee32 = t560;
    *(uint8_t*)0x7fff001fee31 = t561;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14247fde8: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14247fe07: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xec;
    *(uint8_t*)0x7fff001fedfe = 0x72;
    *(uint8_t*)0x7fff001fedfd = 0x6c;
    *(uint8_t*)0x7fff001fedfc = 0x7a;
    *(uint8_t*)0x7fff001fedfb = 0x5f;
    *(uint8_t*)0x7fff001fedfa = 0x8c;
    *(uint8_t*)0x7fff001fedf9 = 0xc9;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x14247fe19: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t583;
    *(uint8_t*)0x7fff001fedbe = t584;
    *(uint8_t*)0x7fff001fedbd = t585;
    *(uint8_t*)0x7fff001fedbc = t586;
    *(uint8_t*)0x7fff001fedbb = t587;
    *(uint8_t*)0x7fff001fedba = t588;
    *(uint8_t*)0x7fff001fedb9 = t589;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x14247fe20: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v2822;

    // 0x14247fe40: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1edf11100ceb0d30;

    // 0x14247fe47: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v2878;

    // 0x14247fe58: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x887fba1820959ffa;

    // 0x14247fe5f: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x14247fe6d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x887fba1820959ff9;

    // 0x14247fe79: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2940;

    // 0x14247fe95: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2803;

    // 0x14247fe9f: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v2859;

    // 0x14247fec7: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3023;

    // 0x14247fed5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t597;
    *(uint8_t*)0x7fff001fee16 = t598;
    *(uint8_t*)0x7fff001fee15 = t599;
    *(uint8_t*)0x7fff001fee14 = t600;
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint64_t*)0x7fff001fee10 = v3044;

    // 0x14247fee1: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3063;

    // 0x14247fef6: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3078;

    // 0x14247ff3b: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14247ff45: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x14247ff52: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x14247ff66: mov dword ptr [rbp - 0x68], r10d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14247ff82: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247ffb7: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247ffd8: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247fffb: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142480001: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14248002c: cmp r8b, 0x1f
    *(bytes<0>*)<sym> = 0xee;

    // 0x142480033: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x142480058: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x98;
    *(uint8_t*)0x7fff001fecb2 = 0x1b;
    *(uint8_t*)0x7fff001fecb1 = 0xe8;
    *(uint64_t*)0x7fff001fecb0 = v3596;

    // 0x142480072: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3627;

    // 0x14248012f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t604;
    *(uint8_t*)0x7fff001fed5e = t605;
    *(uint8_t*)0x7fff001fed5d = t606;
    *(uint8_t*)0x7fff001fed5c = t607;
    *(uint8_t*)0x7fff001fed5b = t608;
    *(uint8_t*)0x7fff001fed5a = t609;
    *(uint8_t*)0x7fff001fed59 = t610;
    *(uint64_t*)0x7fff001fed58 = v3773;

    // 0x142480176: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3927;

    // 0x142480182: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t611;
    *(uint8_t*)0x7fff001fed26 = t612;
    *(uint8_t*)0x7fff001fed25 = t613;
    *(uint8_t*)0x7fff001fed24 = t614;
    *(uint8_t*)0x7fff001fed23 = t615;
    *(uint8_t*)0x7fff001fed22 = t616;
    *(uint8_t*)0x7fff001fed21 = t617;
    *(uint64_t*)0x7fff001fed20 = v3940;

    // 0x14248018e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t618;
    *(uint8_t*)0x7fff001fece6 = t619;
    *(uint8_t*)0x7fff001fece5 = t620;
    *(uint8_t*)0x7fff001fece4 = t621;
    *(uint8_t*)0x7fff001fece3 = t622;
    *(uint8_t*)0x7fff001fece2 = t623;
    *(uint8_t*)0x7fff001fece1 = t624;
    *(uint64_t*)0x7fff001fece0 = v3953;

    // 0x14248019a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3966;

    // 0x1424801ab: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3981;

    // 0x1424801ba: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t625;
    *(uint8_t*)0x7fff001fecce = t626;
    *(uint8_t*)0x7fff001feccd = t627;
    *(uint8_t*)0x7fff001feccc = t628;
    *(uint8_t*)0x7fff001feccb = t629;
    *(uint8_t*)0x7fff001fecca = t630;
    *(uint8_t*)0x7fff001fecc9 = t631;
    *(uint64_t*)0x7fff001fecc8 = v3994;

    // 0x1424801c9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t632;
    *(uint8_t*)0x7fff001fecc6 = t633;
    *(uint8_t*)0x7fff001fecc5 = t634;
    *(uint8_t*)0x7fff001fecc4 = t635;
    *(uint8_t*)0x7fff001fecc3 = t636;
    *(uint8_t*)0x7fff001fecc2 = t637;
    *(uint8_t*)0x7fff001fecc1 = t638;
    *(uint64_t*)0x7fff001fecc0 = v4007;

    // 0x1424801d8: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t639;
    *(uint8_t*)0x7fff001fecbe = t640;
    *(uint8_t*)0x7fff001fecbd = t641;
    *(uint8_t*)0x7fff001fecbc = t642;
    *(uint8_t*)0x7fff001fecbb = t643;
    *(uint8_t*)0x7fff001fecba = t644;
    *(uint8_t*)0x7fff001fecb9 = t645;
    *(uint64_t*)0x7fff001fecb8 = v4020;

    // 0x1424801e7: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t646;
    *(uint8_t*)0x7fff001fecfe = t647;
    *(uint8_t*)0x7fff001fecfd = t648;
    *(uint8_t*)0x7fff001fecfc = t649;
    *(uint8_t*)0x7fff001fecfb = t650;
    *(uint8_t*)0x7fff001fecfa = t651;
    *(uint8_t*)0x7fff001fecf9 = t652;
    *(uint64_t*)0x7fff001fecf8 = v4033;

    // 0x14248020b: cmp r11, rax
    *(bytes<0>*)<sym> = t653;

    // 0x142480216: and eax, r8d
    *(bytes<0>*)<sym> = t654;

    // 0x142480219: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t655;
    *(uint8_t*)0x7fff001fee16 = t656;
    *(uint8_t*)0x7fff001fee15 = t657;
    *(uint8_t*)0x7fff001fee14 = t658;
    *(uint8_t*)0x7fff001fee13 = t659;
    *(uint8_t*)0x7fff001fee12 = t660;
    *(uint8_t*)0x7fff001fee11 = t661;
    *(uint64_t*)0x7fff001fee10 = v4085;

    // 0x142480225: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t662;
    *(uint8_t*)0x7fff001fedae = t663;
    *(uint8_t*)0x7fff001fedad = t664;
    *(uint8_t*)0x7fff001fedac = t665;
    *(uint8_t*)0x7fff001fedab = t666;
    *(uint8_t*)0x7fff001fedaa = t667;
    *(uint8_t*)0x7fff001feda9 = t668;
    *(uint64_t*)0x7fff001feda8 = v4107;

    // 0x14248022c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t669;
    *(uint8_t*)0x7fff001fed9e = t670;
    *(uint8_t*)0x7fff001fed9d = t671;
    *(uint8_t*)0x7fff001fed9c = t672;
    *(uint8_t*)0x7fff001fed9b = t673;
    *(uint8_t*)0x7fff001fed9a = t674;
    *(uint8_t*)0x7fff001fed99 = t675;
    *(uint64_t*)0x7fff001fed98 = v3979;

    // 0x142480268: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t676;
    *(uint8_t*)0x7fff001fedb6 = t677;
    *(uint8_t*)0x7fff001fedb5 = t678;
    *(uint8_t*)0x7fff001fedb4 = t679;
    *(uint8_t*)0x7fff001fedb3 = t680;
    *(uint8_t*)0x7fff001fedb2 = t681;
    *(uint8_t*)0x7fff001fedb1 = t682;
    *(uint64_t*)0x7fff001fedb0 = v4195;

    // 0x1424802c4: mov esi, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x1424802c7: xor esi, eax
    *(bytes<0>*)<sym> = t684;

    // 0x1424802e6: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t685;
    *(uint8_t*)0x7fff001fed6e = t686;
    *(uint8_t*)0x7fff001fed6d = t687;
    *(uint8_t*)0x7fff001fed6c = t688;
    *(uint8_t*)0x7fff001fed6b = t689;
    *(uint8_t*)0x7fff001fed6a = t690;
    *(uint8_t*)0x7fff001fed69 = t691;
    *(uint64_t*)0x7fff001fed68 = v4341;

    // 0x1424802ed: mov r12d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x1424802f5: and r12d, eax
    *(bytes<0>*)<sym> = t693;

    // 0x1424802f8: mov r14d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x142480300: and r14d, eax
    *(bytes<0>*)<sym> = t694;

    // 0x14248030f: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142480320: shr r12d, 0xa
    *(bytes<0>*)<sym> = t695;

    // 0x14248032a: mov dword ptr [rbp - 0xd0], ecx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x14248033c: xor esi, 0x4dfe925f
    *(bytes<0>*)<sym> = t696;

    // 0x142480346: add r10d, 0x7dc7e033
    *(bytes<0>*)<sym> = t697;

    // 0x142480350: lea r15d, [r10 + r11]
    *(bytes<0>*)<sym> = t698;

    // 0x142480354: and r10d, r11d
    *(bytes<0>*)<sym> = t699;

    // 0x142480357: add r10d, r10d
    *(bytes<0>*)<sym> = t700;

    // 0x14248035d: sub r15d, r10d
    *(bytes<0>*)<sym> = t701;

    // 0x142480363: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4175;

    // 0x142480376: lea ecx, [rsi + 0x7dc7e033]
    *(bytes<0>*)<sym> = t702;

    // 0x14248037c: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t703;
    *(uint8_t*)0x7fff001fedda = t704;
    *(uint8_t*)0x7fff001fedd9 = t705;
    *(uint32_t*)0x7fff001fedd8 = v4542;

    // 0x142480386: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14248038e: mov dword ptr [rbp - 0xa8], esi
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14248039c: and r11d, r13d
    *(bytes<0>*)<sym> = t706;

    // 0x14248039f: mov dword ptr [rbp - 0xa0], r11d
    *(uint8_t*)0x7fff001fed93 = t707;
    *(uint8_t*)0x7fff001fed92 = t708;
    *(uint8_t*)0x7fff001fed91 = t709;
    *(uint32_t*)0x7fff001fed90 = v4593;

    // 0x1424803a6: and ebx, r13d
    *(bytes<0>*)<sym> = t710;

    // 0x1424803a9: and r15d, r13d
    *(bytes<0>*)<sym> = t711;

    // 0x1424803ac: mov dword ptr [rbp - 0xc0], r15d
    *(uint8_t*)0x7fff001fed73 = t712;
    *(uint8_t*)0x7fff001fed72 = t713;
    *(uint8_t*)0x7fff001fed71 = t714;
    *(uint32_t*)0x7fff001fed70 = v4616;

    // 0x1424803c0: mov dword ptr [rbp - 0xe8], edi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1424803c8: shr edi, 0xd
    *(bytes<0>*)<sym> = t715;

    // 0x1424803cb: cmp si, r11w
    *(bytes<0>*)<sym> = t716;

    // 0x1424803d7: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = t717;

    // 0x1424803dc: cmp ax, bx
    *(bytes<0>*)<sym> = t718;

    // 0x1424803e3: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4700;

    // 0x1424803ea: add edi, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x1424803ec: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t720;
    *(uint8_t*)0x7fff001fed7e = t721;
    *(uint8_t*)0x7fff001fed7d = t722;
    *(uint8_t*)0x7fff001fed7c = t723;
    *(uint8_t*)0x7fff001fed7b = t724;
    *(uint8_t*)0x7fff001fed7a = t725;
    *(uint8_t*)0x7fff001fed79 = t726;
    *(uint64_t*)0x7fff001fed78 = v4714;

    // 0x1424803f3: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t727;

    // 0x1424803f6: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = t728;
    *(uint8_t*)0x7fff001fed52 = t729;
    *(uint8_t*)0x7fff001fed51 = t730;
    *(uint32_t*)0x7fff001fed50 = v4733;

    // 0x1424803ff: mov dword ptr [rbp - 0x24], r8d
    *(uint8_t*)0x7fff001fee0f = t728;
    *(uint8_t*)0x7fff001fee0e = t729;
    *(uint8_t*)0x7fff001fee0d = t730;
    *(uint8_t*)0x7fff001fee0c = t731;
    *(uint32_t*)0x7fff001fee0c = v4733;

    // 0x142480405: cmp r15w, bx
    *(bytes<0>*)<sym> = t732;

    // 0x14248040c: mov r15d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x14248042b: and r13d, edx
    *(bytes<0>*)<sym> = t734;

    // 0x14248044b: and ebx, edx
    *(bytes<0>*)<sym> = t735;

    // 0x142480471: shr ebx, 0xa
    *(bytes<0>*)<sym> = t736;

    // 0x142480485: cmp dword ptr [rbp - 0x48], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424804a4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424804c9: shr eax, 0xc
    *(bytes<0>*)<sym> = t737;

    // 0x1424804d7: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t738;

    // 0x1424804da: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t739;
    *(uint8_t*)0x7fff001fed36 = t740;
    *(uint8_t*)0x7fff001fed35 = t741;
    *(uint8_t*)0x7fff001fed34 = t742;
    *(uint8_t*)0x7fff001fed33 = t724;
    *(uint8_t*)0x7fff001fed32 = t725;
    *(uint8_t*)0x7fff001fed31 = t726;
    *(uint64_t*)0x7fff001fed30 = v5023;

    // 0x1424804f0: sub ecx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1424804f7: shl ecx, 0xd
    *(bytes<0>*)<sym> = t744;

    // 0x1424804fa: add ecx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t745;

    // 0x142480500: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t746;
    *(uint8_t*)0x7fff001fee2a = t747;
    *(uint8_t*)0x7fff001fee29 = t748;
    *(uint32_t*)0x7fff001fee28 = v5087;

    // 0x14248050e: and edx, ecx
    *(bytes<0>*)<sym> = t749;

    // 0x142480510: and ebx, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x142480521: shr r11d, 0x1a
    *(bytes<0>*)<sym> = t751;

    // 0x142480529: test edi, 0x1fff
    *(bytes<0>*)<sym> = t749;

    // 0x142480533: mov r15d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t717;

    // 0x14248053a: cmp r8w, dx
    *(bytes<0>*)<sym> = t752;

    // 0x14248054b: and r15d, esi
    *(bytes<0>*)<sym> = t753;

    // 0x14248054e: cmp word ptr [rbp - 0xe8], r15w
    *(bytes<0>*)<sym> = t754;

    // 0x142480561: test r14d, 0x1fff
    *(bytes<0>*)<sym> = t753;

    // 0x142480572: shr edx, 0xc
    *(bytes<0>*)<sym> = t755;

    // 0x142480575: lea r8d, [r9 + r9]
    *(bytes<0>*)<sym> = t756;

    // 0x142480579: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5247;

    // 0x14248059d: cmp bx, r15w
    *(bytes<0>*)<sym> = t757;

    // 0x1424805a4: test eax, 0x1fff
    *(bytes<0>*)<sym> = t758;

    // 0x1424805b8: lea eax, [r9 + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x1424805c2: movzx eax, al
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x1424805c5: shl eax, 0x1a
    *(bytes<0>*)<sym> = t762;

    // 0x1424805d1: and r13d, edx
    *(bytes<0>*)<sym> = t763;

    // 0x1424805d4: or r13d, eax
    *(bytes<0>*)<sym> = t764;

    // 0x1424805f0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5423;

    // 0x142480619: mov r8d, r9d
    *(bytes<0>*)<sym> = t765;

    // 0x14248061c: neg r8d
    *(bytes<0>*)<sym> = t766;

    // 0x142480624: and r8d, edi
    *(bytes<0>*)<sym> = t767;

    // 0x14248062a: sub edx, r9d
    *(bytes<0>*)<sym> = t768;

    // 0x142480630: and edx, edi
    *(bytes<0>*)<sym> = t769;

    // 0x14248063a: cmp r8d, edx
    *(bytes<0>*)<sym> = t770;

    // 0x142480642: test r8d, r8d
    *(bytes<0>*)<sym> = v5494;

    // 0x142480649: lea r10d, [r12 + rdi]
    *(bytes<0>*)<sym> = t771;

    // 0x142480650: sub r8d, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x142480653: neg r10d
    *(bytes<0>*)<sym> = t772;

    // 0x142480656: and r10d, r11d
    *(bytes<0>*)<sym> = t773;

    // 0x142480659: add r8d, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x14248065f: and r9d, r11d
    *(bytes<0>*)<sym> = t775;

    // 0x142480665: cmp r10d, r9d
    *(bytes<0>*)<sym> = t776;

    // 0x14248066f: add ecx, ebx
    *(bytes<0>*)<sym> = t777;

    // 0x142480675: and r9d, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x142480678: or r9d, r11d
    *(bytes<0>*)<sym> = t779;

    // 0x14248067f: test r10d, r10d
    *(bytes<0>*)<sym> = v5581;

    // 0x142480688: and ebx, edi
    *(bytes<0>*)<sym> = t780;

    // 0x14248068a: or ebx, ecx
    *(bytes<0>*)<sym> = t781;

    // 0x14248068c: add ebx, esi
    *(bytes<0>*)<sym> = t782;

    // 0x14248068e: sub r9d, ebx
    *(bytes<0>*)<sym> = t783;

    // 0x142480693: test edx, edx
    *(bytes<0>*)<sym> = v5515;

    // 0x142480698: lea edi, [r8 + rcx]
    *(bytes<0>*)<sym> = t784;

    // 0x1424806a1: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t785;

    // 0x1424806ae: and ebx, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x1424806b0: or r10d, ebx
    *(bytes<0>*)<sym> = t787;

    // 0x1424806b3: lea ecx, [r9 + r10]
    *(bytes<0>*)<sym> = t788;

    // 0x1424806b7: dec ecx
    *(bytes<0>*)<sym> = t789;

    // 0x1424806b9: shr ecx, 0xb
    *(bytes<0>*)<sym> = t790;

    // 0x1424806bc: and ecx, 1
    *(bytes<0>*)<sym> = t791;

    // 0x1424806bf: lea r10d, [r14 + 1]
    *(bytes<0>*)<sym> = t792;

    // 0x1424806ca: and r10d, ebx
    *(bytes<0>*)<sym> = t793;

    // 0x1424806cd: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t794;
    *(uint8_t*)0x7fff001fed46 = t795;
    *(uint8_t*)0x7fff001fed45 = t796;
    *(uint8_t*)0x7fff001fed44 = t797;
    *(uint8_t*)0x7fff001fed43 = t798;
    *(uint8_t*)0x7fff001fed42 = t799;
    *(uint8_t*)0x7fff001fed41 = t800;
    *(uint64_t*)0x7fff001fed40 = v5818;

    // 0x1424806d8: add r12d, edi
    *(bytes<0>*)<sym> = t801;

    // 0x1424806db: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t802;
    *(uint8_t*)0x7fff001fed4e = t803;
    *(uint8_t*)0x7fff001fed4d = t804;
    *(uint8_t*)0x7fff001fed4c = t805;
    *(uint8_t*)0x7fff001fed4b = t806;
    *(uint8_t*)0x7fff001fed4a = t807;
    *(uint8_t*)0x7fff001fed49 = t808;
    *(uint64_t*)0x7fff001fed48 = v5839;

    // 0x1424806e2: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t809;

    // 0x1424806f3: and r10d, edi
    *(bytes<0>*)<sym> = t810;

    // 0x1424806f6: add r10d, esi
    *(bytes<0>*)<sym> = t811;

    // 0x1424806f9: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t812;
    *(uint8_t*)0x7fff001fed56 = t813;
    *(uint8_t*)0x7fff001fed55 = t814;
    *(uint8_t*)0x7fff001fed54 = t815;
    *(uint8_t*)0x7fff001fed53 = t816;
    *(uint8_t*)0x7fff001fed52 = t817;
    *(uint8_t*)0x7fff001fed51 = t818;
    *(uint64_t*)0x7fff001fed50 = v5878;

    // 0x142480703: shr esi, 0xb
    *(bytes<0>*)<sym> = t819;

    // 0x142480706: and esi, 1
    *(bytes<0>*)<sym> = t820;

    // 0x142480843: movzx esi, sil
    *(bytes<0>*)<sym> = t821;
    *(bytes<0>*)<sym> = t822;

    // 0x1424808a2: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t823;
    *(uint8_t*)0x7fff001fedee = t824;
    *(uint8_t*)0x7fff001feded = t825;
    *(uint8_t*)0x7fff001fedec = t826;
    *(uint8_t*)0x7fff001fedeb = t827;
    *(uint8_t*)0x7fff001fedea = t828;
    *(uint8_t*)0x7fff001fede9 = t829;
    *(uint64_t*)0x7fff001fede8 = v6403;

    // 0x1424808ea: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t830;
    *(uint8_t*)0x7fff001feda6 = t831;
    *(uint8_t*)0x7fff001feda5 = t832;
    *(uint8_t*)0x7fff001feda4 = t833;
    *(uint8_t*)0x7fff001feda3 = t834;
    *(uint8_t*)0x7fff001feda2 = t835;
    *(uint8_t*)0x7fff001feda1 = t836;
    *(uint64_t*)0x7fff001feda0 = v6294;

    // 0x142480a39: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v6874;

    // 0x142480a5f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6925;

    // 0x142480a93: mov dword ptr [r12 + rcx], r13d
    *(uint8_t*)0x7fff001fed0f = t837;
    *(uint8_t*)0x7fff001fed0e = t838;
    *(uint8_t*)0x7fff001fed0d = t839;
    *(uint8_t*)0x7fff001fed0c = t840;
    *(uint32_t*)0x7fff001fed0c = v5404;

    // 0x142480ab5: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v7023;

    // 0x142480afc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa4e14e01fef1347d;

    // 0x142480b03: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7127;

    // 0x142480b11: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7144;

    // 0x142480c39: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7474;

    // 0x142480c59: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7509;

    // 0x142480c96: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v6749;

    // 0x142480cbd: and r8d, eax
    *(bytes<0>*)<sym> = t841;

    // 0x142480cc0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t842;
    *(uint8_t*)0x7fff001fedb6 = t843;
    *(uint8_t*)0x7fff001fedb5 = t844;
    *(uint8_t*)0x7fff001fedb4 = t845;
    *(uint8_t*)0x7fff001fedb3 = t846;
    *(uint8_t*)0x7fff001fedb2 = t847;
    *(uint8_t*)0x7fff001fedb1 = t848;
    *(uint64_t*)0x7fff001fedb0 = v7628;

    // 0x142480cc8: and r11d, eax
    *(bytes<0>*)<sym> = t849;

    // 0x142480ccb: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t850;
    *(uint8_t*)0x7fff001fee16 = t851;
    *(uint8_t*)0x7fff001fee15 = t852;
    *(uint8_t*)0x7fff001fee14 = t853;
    *(uint8_t*)0x7fff001fee13 = t854;
    *(uint8_t*)0x7fff001fee12 = t855;
    *(uint8_t*)0x7fff001fee11 = t856;
    *(uint64_t*)0x7fff001fee10 = v7649;

    // 0x142480e90: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8169;

    // 0x142480ed0: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t857;
    *(uint8_t*)0x7fff001fedc6 = t858;
    *(uint8_t*)0x7fff001fedc5 = t859;
    *(uint8_t*)0x7fff001fedc4 = t860;
    *(uint8_t*)0x7fff001fedc3 = t861;
    *(uint8_t*)0x7fff001fedc2 = t862;
    *(uint8_t*)0x7fff001fedc1 = t863;
    *(uint64_t*)0x7fff001fedc0 = v8270;

    // 0x142480f12: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8345;

    // 0x142480f19: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8254;

    // 0x142480f31: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t864;
    *(uint8_t*)0x7fff001fede6 = t865;
    *(uint8_t*)0x7fff001fede5 = t866;
    *(uint8_t*)0x7fff001fede4 = t867;
    *(uint8_t*)0x7fff001fede3 = t868;
    *(uint8_t*)0x7fff001fede2 = t869;
    *(uint8_t*)0x7fff001fede1 = t870;
    *(uint64_t*)0x7fff001fede0 = v8394;

    // 0x142480f3e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t871;
    *(uint8_t*)0x7fff001fee2e = t872;
    *(uint8_t*)0x7fff001fee2d = t873;
    *(uint8_t*)0x7fff001fee2c = t874;
    *(uint8_t*)0x7fff001fee2b = t875;
    *(uint8_t*)0x7fff001fee2a = t876;
    *(uint8_t*)0x7fff001fee29 = t877;
    *(uint64_t*)0x7fff001fee28 = v8419;

    // 0x142480f9c: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t878;
    *(uint8_t*)0x7fff001fee46 = t879;
    *(uint8_t*)0x7fff001fee45 = t880;
    *(uint8_t*)0x7fff001fee44 = t881;
    *(uint8_t*)0x7fff001fee43 = t882;
    *(uint8_t*)0x7fff001fee42 = t883;
    *(uint8_t*)0x7fff001fee41 = t884;
    *(uint64_t*)0x7fff001fee40 = v8278;

    // 0x142480f9f: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t885;
    *(uint8_t*)0x7fff001fee4e = t886;
    *(uint8_t*)0x7fff001fee4d = t887;
    *(uint8_t*)0x7fff001fee4c = t888;
    *(uint8_t*)0x7fff001fee4b = t889;
    *(uint8_t*)0x7fff001fee4a = t890;
    *(uint8_t*)0x7fff001fee49 = t891;
    *(uint64_t*)0x7fff001fee48 = v8545;

    // 0x142480fd7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t892;
    *(uint8_t*)0x7fff001fed6e = t893;
    *(uint8_t*)0x7fff001fed6d = t894;
    *(uint8_t*)0x7fff001fed6c = t895;
    *(uint8_t*)0x7fff001fed6b = t896;
    *(uint8_t*)0x7fff001fed6a = t897;
    *(uint8_t*)0x7fff001fed69 = t898;
    *(uint64_t*)0x7fff001fed68 = v8601;

    // 0x142481026: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t899;
    *(uint8_t*)0x7fff001fed9e = t900;
    *(uint8_t*)0x7fff001fed9d = t901;
    *(uint8_t*)0x7fff001fed9c = t902;
    *(uint8_t*)0x7fff001fed9b = t903;
    *(uint8_t*)0x7fff001fed9a = t904;
    *(uint8_t*)0x7fff001fed99 = t905;
    *(uint64_t*)0x7fff001fed98 = v8686;

    // 0x142481030: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t906;
    *(uint8_t*)0x7fff001fedbe = t907;
    *(uint8_t*)0x7fff001fedbd = t908;
    *(uint8_t*)0x7fff001fedbc = t909;
    *(uint8_t*)0x7fff001fedbb = t910;
    *(uint8_t*)0x7fff001fedba = t911;
    *(uint8_t*)0x7fff001fedb9 = t912;
    *(uint64_t*)0x7fff001fedb8 = v8701;

    // 0x142481067: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v8784;

    // 0x14248107b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t913;
    *(uint8_t*)0x7fff001fee06 = t914;
    *(uint8_t*)0x7fff001fee05 = t915;
    *(uint8_t*)0x7fff001fee04 = t916;
    *(uint8_t*)0x7fff001fee03 = t917;
    *(uint8_t*)0x7fff001fee02 = t918;
    *(uint8_t*)0x7fff001fee01 = t919;
    *(uint64_t*)0x7fff001fee00 = v8821;

    // 0x142481085: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t920;
    *(uint8_t*)0x7fff001fedf6 = t921;
    *(uint8_t*)0x7fff001fedf5 = t922;
    *(uint8_t*)0x7fff001fedf4 = t923;
    *(uint8_t*)0x7fff001fedf3 = t924;
    *(uint8_t*)0x7fff001fedf2 = t925;
    *(uint8_t*)0x7fff001fedf1 = t926;
    *(uint64_t*)0x7fff001fedf0 = v8842;

    // 0x1424810d6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t927;
    *(uint8_t*)0x7fff001fed1e = t928;
    *(uint8_t*)0x7fff001fed1d = t929;
    *(uint8_t*)0x7fff001fed1c = t930;
    *(uint8_t*)0x7fff001fed1b = t931;
    *(uint8_t*)0x7fff001fed1a = t932;
    *(uint8_t*)0x7fff001fed19 = t933;
    *(uint64_t*)0x7fff001fed18 = v8917;

    // 0x1424810f7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t934;
    *(uint8_t*)0x7fff001fed2e = t935;
    *(uint8_t*)0x7fff001fed2d = t936;
    *(uint8_t*)0x7fff001fed2c = t937;
    *(uint8_t*)0x7fff001fed2b = t938;
    *(uint8_t*)0x7fff001fed2a = t939;
    *(uint8_t*)0x7fff001fed29 = t940;
    *(uint64_t*)0x7fff001fed28 = v8958;

    // 0x142481112: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t941;
    *(uint8_t*)0x7fff001fed5e = t942;
    *(uint8_t*)0x7fff001fed5d = t943;
    *(uint8_t*)0x7fff001fed5c = t944;
    *(uint8_t*)0x7fff001fed5b = t945;
    *(uint8_t*)0x7fff001fed5a = t946;
    *(uint8_t*)0x7fff001fed59 = t947;
    *(uint64_t*)0x7fff001fed58 = v8991;

    // 0x142481131: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t948;
    *(uint8_t*)0x7fff001fedd6 = t949;
    *(uint8_t*)0x7fff001fedd5 = t950;
    *(uint8_t*)0x7fff001fedd4 = t951;
    *(uint8_t*)0x7fff001fedd3 = t952;
    *(uint8_t*)0x7fff001fedd2 = t953;
    *(uint8_t*)0x7fff001fedd1 = t954;
    *(uint64_t*)0x7fff001fedd0 = v9026;

    // 0x14248114c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t955;
    *(uint8_t*)0x7fff001fedde = t956;
    *(uint8_t*)0x7fff001feddd = t957;
    *(uint8_t*)0x7fff001feddc = t958;
    *(uint8_t*)0x7fff001feddb = t959;
    *(uint8_t*)0x7fff001fedda = t960;
    *(uint8_t*)0x7fff001fedd9 = t961;
    *(uint64_t*)0x7fff001fedd8 = v9061;

    // 0x14248116c: imul edx, ecx
    *(bytes<0>*)<sym> = t962;

    // 0x14248116f: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = t963;
    *(uint8_t*)0x7fff001fee0e = t964;
    *(uint8_t*)0x7fff001fee0d = t965;
    *(uint8_t*)0x7fff001fee0c = t966;
    *(uint32_t*)0x7fff001fee0c = v9100;

    // 0x142481179: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x4a;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0x19;
    *(uint8_t*)0x7fff001fed7c = 0xb3;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0x51;
    *(uint8_t*)0x7fff001fed79 = 0x90;
    *(uint64_t*)0x7fff001fed78 = v8893;

    // 0x142481183: imul r10d, ecx
    *(bytes<0>*)<sym> = t967;

    // 0x142481195: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t968;
    *(uint8_t*)0x7fff001fed16 = t969;
    *(uint8_t*)0x7fff001fed15 = t970;
    *(uint8_t*)0x7fff001fed14 = t971;
    *(uint8_t*)0x7fff001fed13 = t972;
    *(uint8_t*)0x7fff001fed12 = t973;
    *(uint8_t*)0x7fff001fed11 = t974;
    *(uint64_t*)0x7fff001fed10 = v9145;

    // 0x1424811a3: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t975;
    *(uint8_t*)0x7fff001fedf6 = t976;
    *(uint8_t*)0x7fff001fedf5 = t977;
    *(uint8_t*)0x7fff001fedf4 = t978;
    *(uint8_t*)0x7fff001fedf3 = t979;
    *(uint8_t*)0x7fff001fedf2 = t980;
    *(uint8_t*)0x7fff001fedf1 = t981;
    *(uint64_t*)0x7fff001fedf0 = v9172;

    // 0x1424811c0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9219;

    // 0x1424811c4: sub eax, edx
    *(bytes<0>*)<sym> = t982;

    // 0x1424811c6: lea edx, [rax + r14]
    *(bytes<0>*)<sym> = t983;

    // 0x1424811d1: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t984;
    *(uint8_t*)0x7fff001fed8e = t985;
    *(uint8_t*)0x7fff001fed8d = t986;
    *(uint8_t*)0x7fff001fed8c = t987;
    *(uint8_t*)0x7fff001fed8b = t988;
    *(uint8_t*)0x7fff001fed8a = t989;
    *(uint8_t*)0x7fff001fed89 = t990;
    *(uint64_t*)0x7fff001fed88 = v9248;

    // 0x1424811dc: add eax, edi
    *(bytes<0>*)<sym> = t991;

    // 0x1424811de: sub eax, edx
    *(bytes<0>*)<sym> = t992;

    // 0x1424811e3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9283;

    // 0x1424811ee: add r10d, r12d
    *(bytes<0>*)<sym> = t993;

    // 0x1424811f1: sub r14d, r10d
    *(bytes<0>*)<sym> = t994;

    // 0x1424811ff: sub eax, r10d
    *(bytes<0>*)<sym> = t995;

    // 0x142481202: sub eax, r14d
    *(bytes<0>*)<sym> = t996;

    // 0x142481208: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9354;

    // 0x142481210: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9369;

    // 0x142481266: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t997;
    *(uint8_t*)0x7fff001fee76 = t998;
    *(uint8_t*)0x7fff001fee75 = t999;
    *(uint8_t*)0x7fff001fee74 = t1000;
    *(uint8_t*)0x7fff001fee73 = t1001;
    *(uint8_t*)0x7fff001fee72 = t1002;
    *(uint8_t*)0x7fff001fee71 = t1003;
    *(uint64_t*)0x7fff001fee70 = v9457;

    // 0x14248127f: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t1004;
    *(uint8_t*)0x7fff001fee8e = t1005;
    *(uint8_t*)0x7fff001fee8d = t1006;
    *(uint8_t*)0x7fff001fee8c = t1007;
    *(uint8_t*)0x7fff001fee8b = t1008;
    *(uint8_t*)0x7fff001fee8a = t1009;
    *(uint8_t*)0x7fff001fee89 = t1010;
    *(uint64_t*)0x7fff001fee88 = v9494;

    // 0x142481303: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1011;
    *(uint8_t*)0x7fff001fef2e = t1012;
    *(uint8_t*)0x7fff001fef2d = t1013;
    *(uint8_t*)0x7fff001fef2c = t1014;
    *(uint8_t*)0x7fff001fef2b = t1015;
    *(uint8_t*)0x7fff001fef2a = t1016;
    *(uint8_t*)0x7fff001fef29 = t1017;
    *(uint64_t*)0x7fff001fef28 = v9630;

    // 0x142481354: shl ecx, 0xd
    *(bytes<0>*)<sym> = t1018;

    // 0x142481357: add ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t1019;

    // 0x142481363: and ecx, r8d
    *(bytes<0>*)<sym> = t1020;

    // 0x142481366: movzx r8d, byte ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t1021;

    // 0x14248136e: shl r8d, 0x1a
    *(bytes<0>*)<sym> = t1022;

    // 0x142481372: or ecx, r8d
    *(bytes<0>*)<sym> = t1023;

    // 0x1424813b3: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1024;
    *(uint8_t*)0x7fff001fef36 = t1025;
    *(uint8_t*)0x7fff001fef35 = t1026;
    *(uint8_t*)0x7fff001fef34 = t1027;
    *(uint8_t*)0x7fff001fef33 = t1028;
    *(uint8_t*)0x7fff001fef32 = t1029;
    *(uint8_t*)0x7fff001fef31 = t1030;
    *(uint64_t*)0x7fff001fef30 = v9852;

    // 0x142481429: movzx edx, dl
    *(bytes<0>*)<sym> = t1031;
    *(bytes<0>*)<sym> = t1032;

    // 0x142481452: mov qword ptr [rdi + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t1033;
    *(uint8_t*)0x7fff001fef46 = t1034;
    *(uint8_t*)0x7fff001fef45 = t1035;
    *(uint8_t*)0x7fff001fef44 = t1036;
    *(uint8_t*)0x7fff001fef43 = t1037;
    *(uint8_t*)0x7fff001fef42 = t1038;
    *(uint8_t*)0x7fff001fef41 = t1039;
    *(uint64_t*)0x7fff001fef40 = v10004;

    // 0x14248147c: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1040;
    *(uint8_t*)0x7fff001fef96 = t1041;
    *(uint8_t*)0x7fff001fef95 = t1042;
    *(uint8_t*)0x7fff001fef94 = t1043;
    *(uint8_t*)0x7fff001fef93 = t1044;
    *(uint8_t*)0x7fff001fef92 = t1045;
    *(uint8_t*)0x7fff001fef91 = t1046;
    *(uint64_t*)0x7fff001fef90 = v10035;

    // 0x14248149a: mov qword ptr [rdi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t1047;
    *(uint8_t*)0x7fff001fef9e = t1048;
    *(uint8_t*)0x7fff001fef9d = t1049;
    *(uint8_t*)0x7fff001fef9c = t1050;
    *(uint8_t*)0x7fff001fef9b = t1051;
    *(uint8_t*)0x7fff001fef9a = t1052;
    *(uint8_t*)0x7fff001fef99 = t1053;
    *(uint64_t*)0x7fff001fef98 = v10082;

    // 0x1424814c1: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1054;
    *(uint8_t*)0x7fff001fefb6 = t1055;
    *(uint8_t*)0x7fff001fefb5 = t1056;
    *(uint8_t*)0x7fff001fefb4 = t1057;
    *(uint8_t*)0x7fff001fefb3 = t1058;
    *(uint8_t*)0x7fff001fefb2 = t1059;
    *(uint8_t*)0x7fff001fefb1 = t1060;
    *(uint64_t*)0x7fff001fefb0 = v10137;

    // 0x1424814cf: add ecx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t1061;

    // 0x1424814db: add eax, 0x5d3d09fc
    *(bytes<0>*)<sym> = t1062;

    // 0x1424814e0: mov dword ptr [rdi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t1063;
    *(uint8_t*)0x7fff001fefda = t1064;
    *(uint8_t*)0x7fff001fefd9 = t1065;
    *(uint32_t*)0x7fff001fefd8 = v10177;

    // 0x1424814e6: add r14d, r10d
    *(bytes<0>*)<sym> = t1066;

    // 0x1424814ed: mov dword ptr [rdi + 0x19c], r14d
    *(uint8_t*)0x7fff001fefdf = t1067;
    *(uint8_t*)0x7fff001fefde = t1068;
    *(uint8_t*)0x7fff001fefdd = t1069;
    *(uint8_t*)0x7fff001fefdc = t1070;
    *(uint32_t*)0x7fff001fefdc = v10193;

    // 0x1424814ff: mov dword ptr [rdi + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x4a9819b3;

    // 0x14049bfb2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x14049bfb7;

    // 0x14049bfbf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x14049bfc3;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t1071;
    *(uint8_t*)0x7fff001feff6 = t1072;
    *(uint8_t*)0x7fff001feff5 = t1073;
    *(uint8_t*)0x7fff001feff4 = t1074;
    *(uint8_t*)0x7fff001feff3 = t1075;
    *(uint8_t*)0x7fff001feff2 = t1076;
    *(uint8_t*)0x7fff001feff1 = t1077;
    *(uint64_t*)0x7fff001feff0 = v10377;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t1078;
    *(uint8_t*)0x7fff001fefee = t1079;
    *(uint8_t*)0x7fff001fefed = t1080;
    *(uint8_t*)0x7fff001fefec = t1081;
    *(uint8_t*)0x7fff001fefeb = t1082;
    *(uint8_t*)0x7fff001fefea = t1083;
    *(uint8_t*)0x7fff001fefe9 = t1084;
    *(uint64_t*)0x7fff001fefe8 = v10353;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t1085;
    *(uint8_t*)0x7fff001fefe6 = t1086;
    *(uint8_t*)0x7fff001fefe5 = t1087;
    *(uint8_t*)0x7fff001fefe4 = t1088;
    *(uint8_t*)0x7fff001fefe3 = t1089;
    *(uint8_t*)0x7fff001fefe2 = t1090;
    *(uint8_t*)0x7fff001fefe1 = t1091;
    *(uint64_t*)0x7fff001fefe0 = v10361;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t1092;
    *(uint8_t*)0x7fff001fefde = t1093;
    *(uint8_t*)0x7fff001fefdd = t1094;
    *(uint8_t*)0x7fff001fefdc = t1095;
    *(uint8_t*)0x7fff001fefdb = t1096;
    *(uint8_t*)0x7fff001fefda = t1097;
    *(uint8_t*)0x7fff001fefd9 = t1098;
    *(uint64_t*)0x7fff001fefd8 = v10393;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1099;
    *(uint8_t*)0x7fff001fefd6 = t1100;
    *(uint8_t*)0x7fff001fefd5 = t1101;
    *(uint8_t*)0x7fff001fefd4 = t1102;
    *(uint8_t*)0x7fff001fefd3 = t1103;
    *(uint8_t*)0x7fff001fefd2 = t1104;
    *(uint8_t*)0x7fff001fefd1 = t1105;
    *(uint64_t*)0x7fff001fefd0 = v10391;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v10397;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v10599;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t1106;
    *(uint8_t*)0xbd3692db420d234d = t1107;
    *(uint8_t*)0xbd3692db420d234c = t1108;
    *(uint8_t*)0xbd3692db420d234b = t1109;
    *(uint8_t*)0xbd3692db420d234a = t1110;
    *(uint8_t*)0xbd3692db420d2349 = t1111;
    *(uint8_t*)0xbd3692db420d2348 = t1112;
    *(uint64_t*)0xbd3692db420d2347 = t1113;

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
    *(bytes<0>*)<sym> = t1114;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1115;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t1116;
    *(uint8_t*)0x7fff001fefa6 = t1117;
    *(uint8_t*)0x7fff001fefa5 = t1118;
    *(uint8_t*)0x7fff001fefa4 = t1119;
    *(uint8_t*)0x7fff001fefa3 = t1120;
    *(uint8_t*)0x7fff001fefa2 = t1121;
    *(uint8_t*)0x7fff001fefa1 = t1122;
    *(uint64_t*)0x7fff001fefa0 = v10688;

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
    *(uint64_t*)0x7fff001fef90 = v10740;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t1123;
    *(uint8_t*)0x7fff001fef8e = t1124;
    *(uint8_t*)0x7fff001fef8d = t1125;
    *(uint8_t*)0x7fff001fef8c = t1126;
    *(uint8_t*)0x7fff001fef8b = t1127;
    *(uint8_t*)0x7fff001fef8a = t1128;
    *(uint8_t*)0x7fff001fef89 = t1129;
    *(uint64_t*)0x7fff001fef88 = v10707;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10742;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t1130;
    *(uint8_t*)0x7fff001fef7e = t1131;
    *(uint8_t*)0x7fff001fef7d = t1132;
    *(uint8_t*)0x7fff001fef7c = t1133;
    *(uint8_t*)0x7fff001fef7b = t1134;
    *(uint8_t*)0x7fff001fef7a = t1135;
    *(uint8_t*)0x7fff001fef79 = t1136;
    *(uint64_t*)0x7fff001fef78 = v10715;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t1137;
    *(uint8_t*)0x7fff001fef76 = t1138;
    *(uint8_t*)0x7fff001fef75 = t1139;
    *(uint8_t*)0x7fff001fef74 = t1140;
    *(uint8_t*)0x7fff001fef73 = t1141;
    *(uint8_t*)0x7fff001fef72 = t1142;
    *(uint8_t*)0x7fff001fef71 = t1143;
    *(uint64_t*)0x7fff001fef70 = v10736;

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
    *(uint64_t*)0x7fff001fef30 = v10690;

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
