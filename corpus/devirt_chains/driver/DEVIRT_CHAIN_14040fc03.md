# Devirtualized pseudocode — chain driver_14040fc03

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040fc03` |
| seed | `0x2c94df5a29767e0f` |
| insns_emulated | `4000` |
| expected_insns | `1401` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff2c8ef23668c634` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1358 |
| raw mem_writes | 6437 |
| stmts after lifting | 2877 |
| constant-only writes before fold | 1286 |
| constant-only writes after fold  | 1286 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 686 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.35 |

## Final register state (meta.final_regs)

```
   rax = 0xff2c8ef23668b2ae
   rcx = 0xbc5758e9e7fc2721
   rdx = 0xfc1b408dd01deec7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xff2c8ef23668c636
```

## CSE common sub-expressions

```
    t1 = (v3599 ^ v3595)
    t2 = (v3601 * v3595)
    t3 = (v3612 >> 0x3c)
    t4 = (v3621 >> 0x20)
    t5 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
    t6 = (v3630 ^ v3608)
    t7 = (v3656 * v3595)
    t8 = (v3669 ^ v3667)
    t9 = (v3673 * v3667)
   t10 = (v3684 >> 0x3c)
   t11 = (v3693 >> 0x20)
   t12 = (v3695 >> (zext<64>(extract<7:0>(v3686)) & 0x3f))
   t13 = (v3702 ^ v3680)
   t14 = (v3709 * v3667)
   t15 = (v3716 ^ v3663)
   t16 = (v3780 ^ v3773)
   t17 = concat(0x7fff001fee, ((v3787 == 1) ? 0x1 : 0x0))
   t18 = (v3597 ^ v3813)
   t19 = (v3826 * v3813)
   t20 = (v3837 >> 0x3c)
   t21 = (v3846 >> 0x20)
   t22 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
   t23 = (v3855 ^ v3833)
   t24 = (v3875 * v3813)
   t25 = (v3882 ^ v3663)
   t26 = (v3893 ^ v3886)
   t27 = concat(0xd90ff8aa70a4a1, ((v3900 == 1) ? 0x1 : 0x0))
   t28 = (v3671 ^ v3915)
   t29 = (v3917 * v3915)
   t30 = (v3928 >> 0x3c)
   t31 = (v3937 >> 0x20)
   t32 = (v3939 >> (zext<64>(extract<7:0>(v3930)) & 0x3f))
   t33 = (v3946 ^ v3924)
   t34 = (v3953 * v3915)
   t35 = (v3960 ^ v3663)
   t36 = concat(0xd90ff8aa70a4a1, (((v3900 == 1) ? 0x1 : 0x0) & ((v3787 == 1) ? 0x1 : 0x0)))
   t37 = (v3978 ^ v3964)
   t38 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t39 = (v4024 ^ v4020)
   t40 = (v4026 * v4020)
   t41 = (v4037 >> 0x3c)
   t42 = (v4046 >> 0x20)
   t43 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t44 = (v4064 ^ v4062)
   t45 = (v4066 * v4062)
   t46 = (v4077 >> 0x3c)
   t47 = (v4086 >> 0x20)
   t48 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
   t49 = (v4055 ^ v4033)
   t50 = (v4102 * v4020)
   t51 = (v4095 ^ v4073)
   t52 = (v4113 * v4062)
   t53 = zext<?>(v4125)
   t54 = zext<?>(v4135)
   t55 = (v4120 ^ v4109)
   t56 = (v4150 ^ v4143)
   t57 = concat(extract<63:8>(v4073), ((v4157 == 1) ? 0x1 : 0x0))
   t58 = (v4180 ^ v4176)
   t59 = (v4182 * v4176)
   t60 = (v4193 >> 0x3c)
   t61 = (v4202 >> 0x20)
   t62 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t63 = (v4211 ^ v4189)
   t64 = (v4233 * v4176)
   t65 = (v4240 ^ v4109)
   t66 = (v4251 ^ v4244)
   t67 = concat(0xc357d280a0391, ((v4258 == 1) ? 0x1 : 0x0))
   t68 = (v4279 ^ v4277)
   t69 = (v4281 * v4277)
   t70 = (v4292 >> 0x3c)
   t71 = (v4301 >> 0x20)
   t72 = (v4303 >> (zext<64>(extract<7:0>(v4294)) & 0x3f))
   t73 = (v4310 ^ v4288)
   t74 = (v4317 * v4277)
   t75 = (v4324 ^ v4109)
   t76 = zext<?>(v4335)
   t77 = concat(extract<63:8>(v4336), (((v4258 == 1) ? 0x1 : 0x0) & ((v4157 == 1) ? 0x1 : 0x0)))
   t78 = (v4345 ^ v4328)
   t79 = concat(0x0, ((v4352 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4377)
   t81 = zext<?>(v4391)
   t82 = zext<?>(v4399)
   t83 = (v4409 * v4400)
   t84 = (v4411 - v4419)
   t85 = (v4452 + v4419)
   t86 = (v4460 + v4444)
   t87 = (v4510 * v4423)
   t88 = (v4608 + v4616)
   t89 = (v4861 * v4400)
   t90 = (v4901 - v4850)
   t91 = (v4905 + v4828)
   t92 = (v4913 + 0xffffffffffffff90)
   t93 = (v5162 ^ v5158)
   t94 = (v5164 * v5158)
   t95 = (v5175 >> 0x3c)
   t96 = (v5184 >> 0x20)
   t97 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t98 = (v5193 ^ v5171)
   t99 = (v5209 ^ v5207)
  t100 = (v5213 * v5207)
  t101 = (v5224 >> 0x3c)
  t102 = (v5233 >> 0x20)
  t103 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
  t104 = (v5200 * v5158)
  t105 = (v5242 ^ v5220)
  t106 = (v5253 * v5207)
  t107 = (v5268 ^ v5266)
  t108 = (v5270 * v5266)
  t109 = (v5281 >> 0x3c)
  t110 = (v5290 >> 0x20)
  t111 = (v5292 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t112 = (v5299 ^ v5277)
  t113 = (v5306 * v5266)
  t114 = (v5313 ^ v5249)
  t115 = (v5324 ^ v5317)
  t116 = (v5335 ^ v5333)
  t117 = (v5337 * v5333)
  t118 = (v5348 >> 0x3c)
  t119 = (v5357 >> 0x20)
  t120 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
  t121 = (v5366 ^ v5344)
  t122 = (v5373 * v5333)
  t123 = (v5380 ^ v5249)
  t124 = (v5391 ^ v5384)
  t125 = (v5264 ^ v5249)
  t126 = (v5466 + v5446)
  t127 = (v5393 | v5326)
  t128 = concat(0x0, ((v5496 == 1) ? 0x1 : 0x0))
  t129 = (v5502 ^ v5500)
  t130 = (v5504 * v5500)
  t131 = (v5515 >> 0x3c)
  t132 = (v5524 >> 0x20)
  t133 = (v5526 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t134 = (v5533 ^ v5511)
  t135 = (v5557 * v5500)
  t136 = (v5564 ^ v5249)
  t137 = concat(0x0, ((v5590 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5659)
  t139 = (v5482 * v5660)
  t140 = (v6006 ^ v6002)
  t141 = (v6008 * v6002)
  t142 = (v6019 >> 0x3c)
  t143 = (v6028 >> 0x20)
  t144 = (v6030 >> (zext<64>(extract<7:0>(v6021)) & 0x3f))
  t145 = (v6037 ^ v6015)
  t146 = (v6064 * v6002)
  t147 = (v6077 ^ v6075)
  t148 = (v6079 * v6075)
  t149 = (v6090 >> 0x3c)
  t150 = (v6099 >> 0x20)
  t151 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
  t152 = (v6108 ^ v6086)
  t153 = (v6115 * v6075)
  t154 = (v6122 ^ v6071)
  t155 = (v6133 ^ v6126)
  t156 = (v6144 ^ v6142)
  t157 = (v6146 * v6142)
  t158 = (v6157 >> 0x3c)
  t159 = (v6166 >> 0x20)
  t160 = (v6168 >> (zext<64>(extract<7:0>(v6159)) & 0x3f))
  t161 = (v6175 ^ v6153)
  t162 = (v6182 * v6142)
  t163 = (v6189 ^ v6071)
  t164 = (v6202 ^ v6200)
  t165 = (v6204 * v6200)
  t166 = (v6215 >> 0x3c)
  t167 = (v6224 >> 0x20)
  t168 = (v6226 >> (zext<64>(extract<7:0>(v6217)) & 0x3f))
  t169 = (v6240 ^ v6193)
  t170 = (v6242 | v6135)
  t171 = (v6233 ^ v6211)
  t172 = (v6256 * v6200)
  t173 = (v6263 ^ v6071)
  t174 = (v6274 ^ v6267)
  t175 = -(v5835)
  t176 = (v6291 + v6283)
  t177 = (v6307 + v6315)
  t178 = (v6366 + v6345)
  t179 = (v6315 + v6389)
  t180 = (v6276 | v6249)
  t181 = concat(0x0, ((v6434 == 1) ? 0x1 : 0x0))
  t182 = (v6004 ^ v6456)
  t183 = (v6458 * v6456)
  t184 = (v6469 >> 0x3c)
  t185 = (v6478 >> 0x20)
  t186 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
  t187 = (v6487 ^ v6465)
  t188 = (v6494 * v6456)
  t189 = (v6501 ^ v6071)
  t190 = (v6505 + v6283)
  t191 = (v6552 + v6544)
  t192 = (v6587 + v6579)
  t193 = (v6601 ^ v6597)
  t194 = (v6603 * v6597)
  t195 = (v6614 >> 0x3c)
  t196 = (v6623 >> 0x20)
  t197 = (v6625 >> (zext<64>(extract<7:0>(v6616)) & 0x3f))
  t198 = (v6632 ^ v6610)
  t199 = (v6648 ^ v6646)
  t200 = (v6650 * v6646)
  t201 = (v6661 >> 0x3c)
  t202 = (v6670 >> 0x20)
  t203 = (v6672 >> (zext<64>(extract<7:0>(v6663)) & 0x3f))
  t204 = (v6639 * v6597)
  t205 = (v6679 ^ v6657)
  t206 = (v6690 * v6646)
  t207 = (v6686 ^ v6697)
  t208 = (v6710 ^ v6708)
  t209 = (v6712 * v6708)
  t210 = (v6723 >> 0x3c)
  t211 = (v6732 >> 0x20)
  t212 = (v6734 >> (zext<64>(extract<7:0>(v6725)) & 0x3f))
  t213 = (v6748 ^ v6701)
  t214 = (v6741 ^ v6719)
  t215 = (v6757 * v6708)
  t216 = (v6764 ^ v6697)
  t217 = (v6775 ^ v6768)
  t218 = (v6777 | v6750)
  t219 = (v6793 ^ v6791)
  t220 = (v6795 * v6791)
  t221 = (v6806 >> 0x3c)
  t222 = (v6815 >> 0x20)
  t223 = (v6817 >> (zext<64>(extract<7:0>(v6808)) & 0x3f))
  t224 = (v6824 ^ v6802)
  t225 = (v6831 * v6791)
  t226 = (v6838 ^ v6697)
  t227 = (v6849 ^ v6842)
  t228 = (v6851 | v6784)
  t229 = concat(0x0, ((v6898 == 1) ? 0x1 : 0x0))
  t230 = (v6599 ^ v6904)
  t231 = (v6906 * v6904)
  t232 = (v6917 >> 0x3c)
  t233 = (v6926 >> 0x20)
  t234 = (v6928 >> (zext<64>(extract<7:0>(v6919)) & 0x3f))
  t235 = (v6935 ^ v6913)
  t236 = (v6949 * v6904)
  t237 = (v6956 ^ v6697)
  t238 = (v6283 + v6960)
  t239 = (v7036 + v7028)
  t240 = (v7048 + v5831)
  t241 = (v7106 + v7104)
  t242 = zext<?>(v7156)
  t243 = zext<?>(v7159)
  t244 = zext<?>(v7169)
  t245 = zext<?>(v7172)
  t246 = zext<?>(v7180)
  t247 = zext<?>(v7189)
  t248 = zext<?>(v7198)
  t249 = zext<?>(v7206)
  t250 = zext<?>(v7215)
  t251 = zext<?>(v7224)
  t252 = zext<?>(v7233)
  t253 = (v7241 >> 0x1e)
  t254 = zext<?>(v7250)
  t255 = zext<?>(v7253)
  t256 = (v7261 >> 0x1d)
  t257 = zext<?>(v7272)
  t258 = concat(0x0, (((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v7305)
  t260 = zext<?>(v7316)
  t261 = zext<?>(v7325)
  t262 = (v7326 << 0x1e)
  t263 = (v7234 | v7336)
  t264 = zext<?>(v7350)
  t265 = zext<?>(v7358)
  t266 = (v7368 >> 0x3c)
  t267 = (v7366 >> 0x3b)
  t268 = concat(extract<63:8>(v7377), (extract<7:0>(v7377) & 0x8))
  t269 = concat(extract<63:8>(v7351), (((~(v7393) & ~(v7397)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v7401)
  t271 = zext<?>(v7409)
  t272 = concat(extract<63:8>(v7410), ((v7423 == 1) ? 0x1 : 0x0))
  t273 = concat(0x0, ((((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0) & ((v7423 == 1) ? 0x1 : 0x0)))
  t274 = concat(0x0, (((((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0) & ((v7423 == 1) ? 0x1 : 0x0)) | (((~(v7393) & ~(v7397)) == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, ((((((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0) & ((v7423 == 1) ? 0x1 : 0x0)) | (((~(v7393) & ~(v7397)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7377) & 0x8)))
  t276 = concat(extract<63:8>(v7370), (extract<7:0>(v7370) + zext<?>(v7450)))
  t277 = concat(extract<63:8>(v7370), ((extract<7:0>(v7370) + zext<?>(v7450)) - ((((((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0) & ((v7423 == 1) ? 0x1 : 0x0)) | (((~(v7393) & ~(v7397)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7377) & 0x8))))
  t278 = (v7472 & v7343)
  t279 = concat(extract<63:8>(v7370), (((extract<7:0>(v7370) + zext<?>(v7450)) - ((((((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0) & ((v7423 == 1) ? 0x1 : 0x0)) | (((~(v7393) & ~(v7397)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7377) & 0x8))) + 0x4))
  t280 = zext<?>(v7490)
  t281 = (v7491 << 0x3c)
  t282 = (v7474 | v7493)
  t283 = concat(0x0, (((v3992 == 1) ? 0x1 : 0x0) & v4132))
  t284 = concat(extract<63:8>(v7516), (v4376 & v4373))
  t285 = zext<?>(v7525)
  t286 = concat(extract<63:8>(v7516), ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132)))
  t287 = concat(extract<63:8>(v7537), (extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))))
  t288 = (v7558 - v7500)
  t289 = (v7596 * v7549)
  t290 = (v7500 + v7598)
  t291 = (v7589 - v7615)
  t292 = concat(0x0, (((~(v7639) & ~(v7643)) == 1) ? 0x1 : 0x0))
  t293 = concat(extract<63:8>(v7537), ((extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))) & 0x7))
  t294 = zext<?>(v7662)
  t295 = concat(extract<63:8>(v7663), ((((~(v7639) & ~(v7643)) == 1) ? 0x1 : 0x0) - zext<?>(v7656)))
  t296 = zext<?>(v7673)
  t297 = concat(extract<63:8>(v7674), (extract<7:0>((v7665 * 0x8)) | ((extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))) & 0x7)))
  t298 = concat(extract<63:8>(v7663), (((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0))
  t299 = concat(extract<63:8>(v7674), ((extract<7:0>((v7665 * 0x8)) | ((extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))) & 0x7)) & 0x3f))
  t300 = concat(extract<63:8>(v7663), ((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) << 0x6))
  t301 = concat(extract<63:8>(v7674), (((extract<7:0>((v7665 * 0x8)) | ((extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))) & 0x7)) & 0x3f) - ((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) << 0x6)))
  t302 = (v7715 & 0xffffffffffffff00)
  t303 = zext<?>(v7727)
  t304 = (v7728 | v7719)
  t305 = (v7746 - v7615)
  t306 = (v7748 + v7739)
  t307 = (v7730 * v7764)
  t308 = (v7766 - v7615)
  t309 = (v7806 + v7798)
  t310 = (v7717 * v7764)
  t311 = (v7816 - v7615)
  t312 = (v7560 - v7844)
  t313 = zext<?>(v8002)
  t314 = zext<?>(v8005)
  t315 = (v8006 + v8006)
  t316 = (v8021 + v8000)
  t317 = (v8023 - v8013)
  t318 = (v8050 - v8043)
  t319 = (v8052 + v8060)
  t320 = (v8062 * v7602)
  t321 = (v8072 & v8068)
  t322 = (v8031 & v8068)
  t323 = (v8088 >> 0x23)
  t324 = (v8070 >> 0x22)
  t325 = zext<?>(v8104)
  t326 = zext<?>(v8120)
  t327 = (v8033 & v8068)
  t328 = zext<?>(v8144)
  t329 = zext<?>(v8170)
  t330 = (v8171 << 0x23)
  t331 = (v8179 | v8129)
  t332 = (v8043 + v8064)
  t333 = (v8201 - v8193)
  t334 = (v8203 + v8060)
  t335 = (v8052 - v8223)
  t336 = (v8239 & v8241)
  t337 = (v8243 + v8243)
  t338 = (v8241 + v8258)
  t339 = (v8260 - v8250)
  t340 = (v8231 + v8060)
  t341 = (v8262 & v8278)
  t342 = (v8287 >> 0x29)
  t343 = (v8241 >> 0x28)
  t344 = zext<?>(v8303)
  t345 = zext<?>(v8319)
  t346 = (v8264 & v8278)
  t347 = zext<?>(v8343)
  t348 = zext<?>(v8352)
  t349 = (v8353 << 0x29)
  t350 = (v8328 - v8193)
  t351 = (v8368 + v8361)
  t352 = (v8392 + v8060)
  t353 = (v8424 + v8060)
  t354 = (v8526 + v8518)
  t355 = (v8612 * v7549)
  t356 = (v8620 - v8614)
  t357 = (v8604 - v8614)
  t358 = (v8697 - v8695)
  t359 = (v8764 | v4253)
  t360 = (v8775 + v8695)
  t361 = (v8766 | v4152)
  t362 = concat(0x0, ((v8820 == 0) ? 0x1 : 0x0))
  t363 = (v8824 | v3782)
  t364 = (v8826 | v3987)
  t365 = concat(0x0, ((v8845 == 0) ? 0x1 : 0x0))
  t366 = zext<?>(v8910)
  t367 = (v8911 | v8806)
  t368 = (v8918 * v8791)
  t369 = (v8789 - v8925)
  t370 = (v8791 - v8925)
  t371 = (v8925 + v8754)
  t372 = (v8975 + v8967)
  t373 = (v9122 - v9115)
  t374 = (v9132 + v9115)
  t375 = zext<?>(v9155)
  t376 = concat(extract<63:8>(v9156), (((v4352 == 1) ? 0x1 : 0x0) & ((v4258 == 1) ? 0x1 : 0x0)))
  t377 = concat(extract<63:8>(v9156), ((((v4352 == 1) ? 0x1 : 0x0) & ((v4258 == 1) ? 0x1 : 0x0)) & ((v4157 == 1) ? 0x1 : 0x0)))
  t378 = zext<?>(v9172)
  t379 = zext<?>(v9194)
  t380 = (v9195 | v9186)
  t381 = (v9204 + v9197)
  t382 = (v9216 * v9206)
  t383 = (v9365 - v8186)
  t384 = (v9375 + v8186)
  t385 = (v9407 - v9400)
  t386 = (v9417 + v9409)
  t387 = (v9433 + v9427)
  t388 = (v9469 * v9471)
  t389 = (v9471 - v9462)
  t390 = (v9477 + v9485)
  t391 = (v9487 * v9489)
  t392 = (v9462 + v9491)
  t393 = -(v9495)
  t394 = (v9505 + v9485)
  t395 = (v9473 - v9495)
  t396 = (v9527 + v9485)
  t397 = (v9543 + v9485)
  t398 = (v9527 + v9557)
  t399 = (v9543 + v9557)
  t400 = (v9557 + v9477)
  t401 = (v9581 - v9491)
  t402 = (v9689 + v9681)
  t403 = (v9724 + v5446)
  t404 = (v9726 * v5660)
  t405 = (v9742 * v9489)
  t406 = (v9489 * v9754)
  t407 = (v9760 + v9756)
  t408 = (v9774 + v9782)
  t409 = (v9734 + v9803)
  t410 = (v9813 - v9805)
  t411 = (v9829 - v9805)
  t412 = (v9852 + v9844)
  t413 = (v9870 + v9862)
  t414 = (v9919 + v9905)
  t415 = (v9939 + v9937)
  t416 = (v10000 + v9992)
  t417 = (v9782 + v10014)
  t418 = (v10056 + v10054)
  t419 = (v10070 + v9905)
  t420 = (v10128 + v10120)
  t421 = (v10130 + v7133)
  t422 = (v10326 * v10324)
  t423 = (v10332 >> 0x20)
  t424 = (v10341 >> 0x3c)
  t425 = (v10350 >> (zext<64>(extract<7:0>(v10343)) & 0x3f))
  t426 = (v10318 - v10320)
  t427 = (v10352 ^ v10328)
  t428 = (v10368 * v10324)
  t429 = (v10375 ^ v10322)
  t430 = (v10334 >> (zext<64>(extract<7:0>(v10343)) & 0x3f))
  t431 = (v10393 * v10379)
  t432 = (v10386 ^ v10328)
  t433 = (v10399 * v10324)
  t434 = (v10406 ^ v10322)
  t435 = (v10417 * v10410)
  t436 = (v10423 ^ v10322)
  t437 = (v10425 ^ v10419)
  t438 = (v10439 - v10395)
  t439 = extract<63:56>(v2048)
  t440 = extract<55:48>(v2048)
  t441 = extract<47:40>(v2048)
  t442 = extract<39:32>(v2048)
  t443 = extract<31:24>(v2048)
  t444 = extract<23:16>(v2048)
  t445 = extract<15:8>(v2048)
  t446 = extract<63:56>(v2050)
  t447 = extract<55:48>(v2050)
  t448 = extract<47:40>(v2050)
  t449 = extract<39:32>(v2050)
  t450 = extract<31:24>(v2050)
  t451 = extract<23:16>(v2050)
  t452 = extract<15:8>(v2050)
  t453 = extract<63:56>(v2054)
  t454 = extract<55:48>(v2054)
  t455 = extract<47:40>(v2054)
  t456 = extract<39:32>(v2054)
  t457 = extract<31:24>(v2054)
  t458 = extract<23:16>(v2054)
  t459 = extract<15:8>(v2054)
  t460 = extract<63:56>(v2058)
  t461 = extract<55:48>(v2058)
  t462 = extract<47:40>(v2058)
  t463 = extract<39:32>(v2058)
  t464 = extract<31:24>(v2058)
  t465 = extract<23:16>(v2058)
  t466 = extract<15:8>(v2058)
  t467 = extract<63:56>(v2056)
  t468 = extract<55:48>(v2056)
  t469 = extract<47:40>(v2056)
  t470 = extract<39:32>(v2056)
  t471 = extract<31:24>(v2056)
  t472 = extract<23:16>(v2056)
  t473 = extract<15:8>(v2056)
  t474 = extract<63:56>(v2051)
  t475 = extract<55:48>(v2051)
  t476 = extract<47:40>(v2051)
  t477 = extract<39:32>(v2051)
  t478 = extract<31:24>(v2051)
  t479 = extract<23:16>(v2051)
  t480 = extract<15:8>(v2051)
  t481 = extract<63:56>(v2053)
  t482 = extract<55:48>(v2053)
  t483 = extract<47:40>(v2053)
  t484 = extract<39:32>(v2053)
  t485 = extract<31:24>(v2053)
  t486 = extract<23:16>(v2053)
  t487 = extract<15:8>(v2053)
  t488 = extract<63:56>(v2055)
  t489 = extract<55:48>(v2055)
  t490 = extract<47:40>(v2055)
  t491 = extract<39:32>(v2055)
  t492 = extract<31:24>(v2055)
  t493 = extract<23:16>(v2055)
  t494 = extract<15:8>(v2055)
  t495 = extract<63:56>(v2057)
  t496 = extract<55:48>(v2057)
  t497 = extract<47:40>(v2057)
  t498 = extract<39:32>(v2057)
  t499 = extract<31:24>(v2057)
  t500 = extract<23:16>(v2057)
  t501 = extract<15:8>(v2057)
  t502 = extract<63:56>(v2403)
  t503 = extract<55:48>(v2403)
  t504 = extract<47:40>(v2403)
  t505 = extract<39:32>(v2403)
  t506 = extract<31:24>(v2403)
  t507 = extract<23:16>(v2403)
  t508 = extract<15:8>(v2403)
  t509 = extract<63:56>(v2059)
  t510 = extract<55:48>(v2059)
  t511 = extract<47:40>(v2059)
  t512 = extract<39:32>(v2059)
  t513 = extract<31:24>(v2059)
  t514 = extract<23:16>(v2059)
  t515 = extract<15:8>(v2059)
  t516 = extract<63:56>(v2049)
  t517 = extract<55:48>(v2049)
  t518 = extract<47:40>(v2049)
  t519 = extract<39:32>(v2049)
  t520 = extract<31:24>(v2049)
  t521 = extract<23:16>(v2049)
  t522 = extract<15:8>(v2049)
  t523 = extract<63:56>(v2910)
  t524 = extract<55:48>(v2910)
  t525 = extract<47:40>(v2910)
  t526 = extract<39:32>(v2910)
  t527 = extract<31:24>(v2910)
  t528 = extract<23:16>(v2910)
  t529 = extract<15:8>(v2910)
  t530 = extract<63:56>(v2984)
  t531 = extract<55:48>(v2984)
  t532 = extract<47:40>(v2984)
  t533 = extract<39:32>(v2984)
  t534 = extract<31:24>(v2984)
  t535 = extract<23:16>(v2984)
  t536 = extract<15:8>(v2984)
  t537 = extract<63:56>(v2997)
  t538 = extract<55:48>(v2997)
  t539 = extract<47:40>(v2997)
  t540 = extract<39:32>(v2997)
  t541 = extract<31:24>(v2997)
  t542 = extract<23:16>(v2997)
  t543 = extract<15:8>(v2997)
  t544 = extract<63:56>(v3012)
  t545 = extract<55:48>(v3012)
  t546 = extract<47:40>(v3012)
  t547 = extract<39:32>(v3012)
  t548 = extract<31:24>(v3012)
  t549 = extract<23:16>(v3012)
  t550 = extract<15:8>(v3012)
  t551 = extract<63:56>(v3038)
  t552 = extract<55:48>(v3038)
  t553 = extract<47:40>(v3038)
  t554 = extract<39:32>(v3038)
  t555 = extract<31:24>(v3038)
  t556 = extract<23:16>(v3038)
  t557 = extract<15:8>(v3038)
  t558 = extract<63:56>(v3051)
  t559 = extract<55:48>(v3051)
  t560 = extract<47:40>(v3051)
  t561 = extract<39:32>(v3051)
  t562 = extract<31:24>(v3051)
  t563 = extract<23:16>(v3051)
  t564 = extract<15:8>(v3051)
  t565 = extract<63:56>(v3064)
  t566 = extract<55:48>(v3064)
  t567 = extract<47:40>(v3064)
  t568 = extract<39:32>(v3064)
  t569 = extract<31:24>(v3064)
  t570 = extract<23:16>(v3064)
  t571 = extract<15:8>(v3064)
  t572 = extract<63:56>(v3782)
  t573 = extract<55:48>(v3782)
  t574 = extract<47:40>(v3782)
  t575 = extract<39:32>(v3782)
  t576 = extract<31:24>(v3782)
  t577 = extract<23:16>(v3782)
  t578 = extract<15:8>(v3782)
  t579 = extract<63:56>(v3597)
  t580 = extract<55:48>(v3597)
  t581 = extract<47:40>(v3597)
  t582 = extract<39:32>(v3597)
  t583 = extract<31:24>(v3597)
  t584 = extract<23:16>(v3597)
  t585 = extract<15:8>(v3597)
  t586 = extract<63:56>(v3895)
  t587 = extract<55:48>(v3895)
  t588 = extract<47:40>(v3895)
  t589 = extract<39:32>(v3895)
  t590 = extract<31:24>(v3895)
  t591 = extract<23:16>(v3895)
  t592 = extract<15:8>(v3895)
  t593 = extract<63:56>(v3987)
  t594 = extract<55:48>(v3987)
  t595 = extract<47:40>(v3987)
  t596 = extract<39:32>(v3987)
  t597 = extract<31:24>(v3987)
  t598 = extract<23:16>(v3987)
  t599 = extract<15:8>(v3987)
  t600 = (((v3900 == 1) ? 0x1 : 0x0) & ((v3787 == 1) ? 0x1 : 0x0))
  t601 = zext<?>(v4124)
  t602 = extract<31:24>(v4125)
  t603 = extract<23:16>(v4125)
  t604 = extract<15:8>(v4125)
  t605 = (v4125 & extract<31:0>(v4007))
  t606 = extract<63:56>(v4152)
  t607 = extract<55:48>(v4152)
  t608 = extract<47:40>(v4152)
  t609 = extract<39:32>(v4152)
  t610 = extract<31:24>(v4152)
  t611 = extract<23:16>(v4152)
  t612 = extract<15:8>(v4152)
  t613 = ((v4157 == 1) ? 0x1 : 0x0)
  t614 = extract<63:56>(v4253)
  t615 = extract<55:48>(v4253)
  t616 = extract<47:40>(v4253)
  t617 = extract<39:32>(v4253)
  t618 = extract<31:24>(v4253)
  t619 = extract<23:16>(v4253)
  t620 = extract<15:8>(v4253)
  t621 = ((v4258 == 1) ? 0x1 : 0x0)
  t622 = extract<31:0>(v4271)
  t623 = extract<63:56>(v4347)
  t624 = extract<55:48>(v4347)
  t625 = extract<47:40>(v4347)
  t626 = extract<39:32>(v4347)
  t627 = extract<31:24>(v4347)
  t628 = extract<23:16>(v4347)
  t629 = extract<15:8>(v4347)
  t630 = ((v4352 == 1) ? 0x1 : 0x0)
  t631 = extract<31:0>(v4367)
  t632 = (((v4258 == 1) ? 0x1 : 0x0) & ((v4157 == 1) ? 0x1 : 0x0))
  t633 = zext<?>(v4376)
  t634 = extract<63:56>(v4378)
  t635 = extract<55:48>(v4378)
  t636 = extract<47:40>(v4378)
  t637 = extract<39:32>(v4378)
  t638 = extract<31:24>(v4377)
  t639 = extract<23:16>(v4377)
  t640 = extract<15:8>(v4377)
  t641 = (v4377 & extract<31:0>(v4367))
  t642 = (v4391 | v4135)
  t643 = extract<63:56>(v4400)
  t644 = extract<55:48>(v4400)
  t645 = extract<47:40>(v4400)
  t646 = extract<39:32>(v4400)
  t647 = extract<31:24>(v4399)
  t648 = extract<23:16>(v4399)
  t649 = extract<15:8>(v4399)
  t650 = extract<63:56>(v4468)
  t651 = extract<55:48>(v4468)
  t652 = extract<47:40>(v4468)
  t653 = extract<39:32>(v4468)
  t654 = extract<31:24>(v4468)
  t655 = extract<23:16>(v4468)
  t656 = extract<15:8>(v4468)
  t657 = extract<63:56>(v5446)
  t658 = extract<55:48>(v5446)
  t659 = extract<47:40>(v5446)
  t660 = extract<39:32>(v5446)
  t661 = extract<31:24>(v5446)
  t662 = extract<23:16>(v5446)
  t663 = extract<15:8>(v5446)
  t664 = (v5568 - v5575)
  t665 = (extract<31:0>(v5615) & extract<31:0>(v5498))
  t666 = extract<63:56>(v5660)
  t667 = extract<55:48>(v5660)
  t668 = extract<47:40>(v5660)
  t669 = extract<39:32>(v5660)
  t670 = extract<31:24>(v5659)
  t671 = extract<23:16>(v5659)
  t672 = extract<15:8>(v5659)
  t673 = extract<63:56>(v5831)
  t674 = extract<55:48>(v5831)
  t675 = extract<47:40>(v5831)
  t676 = extract<39:32>(v5831)
  t677 = extract<31:24>(v5831)
  t678 = extract<23:16>(v5831)
  t679 = extract<15:8>(v5831)
  t680 = extract<63:56>(v6960)
  t681 = extract<55:48>(v6960)
  t682 = extract<47:40>(v6960)
  t683 = extract<39:32>(v6960)
  t684 = extract<31:24>(v6960)
  t685 = extract<23:16>(v6960)
  t686 = extract<15:8>(v6960)
  t687 = extract<63:56>(v7133)
  t688 = extract<55:48>(v7133)
  t689 = extract<47:40>(v7133)
  t690 = extract<39:32>(v7133)
  t691 = extract<31:24>(v7133)
  t692 = extract<23:16>(v7133)
  t693 = extract<15:8>(v7133)
  t694 = extract<31:0>(v7154)
  t695 = (v7156 & 0x3fffffff)
  t696 = (v7169 & 0x8faed7f)
  t697 = (v7172 + v7172)
  t698 = (0x8faed7f + extract<31:0>(v7154))
  t699 = (v7189 & 0x3fffffff)
  t700 = -(v7180)
  t701 = (v7206 + extract<31:0>(v7154))
  t702 = (v7215 + 0x8faed7f)
  t703 = (v7224 & 0x3fffffff)
  t704 = extract<31:0>(v7243)
  t705 = (v7250 & 0x3fffffff)
  t706 = (extract<31:0>(v7265) & 0x3ba24778)
  t707 = (v7233 - v7198)
  t708 = (v7198 - v7159)
  t709 = ((extract<31:0>(v7243) + 0x1dd123bc) + zext<?>(v7299))
  t710 = (v7305 - v7272)
  t711 = (v7316 - extract<31:0>(v7295))
  t712 = (v7325 & 0x3fffffff)
  t713 = (v7305 & 0x3fffffff)
  t714 = (v7350 - v7358)
  t715 = (v7272 | extract<31:0>(v7295))
  t716 = -(v7401)
  t717 = (v7409 & 0x3fffffff)
  t718 = (v7358 - v7253)
  t719 = (((extract<7:0>(v7370) + zext<?>(v7450)) - ((((((~(v7289) & ~(v7293)) == 1) ? 0x1 : 0x0) & ((v7423 == 1) ? 0x1 : 0x0)) | (((~(v7393) & ~(v7397)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7377) & 0x8))) + 0x4)
  t720 = zext<?>(v7489)
  t721 = extract<31:0>((v7509 + v7518))
  t722 = extract<63:56>(v7549)
  t723 = extract<55:48>(v7549)
  t724 = extract<47:40>(v7549)
  t725 = extract<39:32>(v7549)
  t726 = ((((v3992 == 1) ? 0x1 : 0x0) & v4132) - extract<7:0>((v7509 + v7518)))
  t727 = (extract<7:0>((v7509 + v7518)) - ((extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))) & 0x7))
  t728 = extract<31:0>(v7645)
  t729 = extract<31:0>((v7665 * 0x8))
  t730 = (((((~(v7639) & ~(v7643)) == 1) ? 0x1 : 0x0) - zext<?>(v7656)) - (((~(v7639) & ~(v7643)) == 1) ? 0x1 : 0x0))
  t731 = (((extract<7:0>((v7665 * 0x8)) | ((extract<7:0>((v7509 + v7518)) - ((v4376 & v4373) & (((v3992 == 1) ? 0x1 : 0x0) & v4132))) & 0x7)) & 0x3f) - ((((~(v7685) & ~(v7689)) == 1) ? 0x1 : 0x0) << 0x6))
  t732 = zext<?>(v7726)
  t733 = extract<31:0>(v8000)
  t734 = (v8002 & 0xee5e53d7)
  t735 = (extract<31:0>(v8097) & 0xad1d93f)
  t736 = (v8081 - v8074)
  t737 = (extract<31:0>(v8090) + zext<?>(v8114))
  t738 = (v8081 - v8129)
  t739 = (v8120 - (v8104 + zext<?>(v8138)))
  t740 = (v8144 + 0x1568ec9f)
  t741 = (extract<31:0>(v8296) & 0x764d5d)
  t742 = (v8280 - v8258)
  t743 = (extract<31:0>(v8289) + zext<?>(v8313))
  t744 = (v8280 - v8328)
  t745 = (v8319 - (v8303 + zext<?>(v8337)))
  t746 = (v8343 + 0x3b26ae)
  t747 = extract<63:56>(v8676)
  t748 = extract<55:48>(v8676)
  t749 = extract<47:40>(v8676)
  t750 = extract<39:32>(v8676)
  t751 = extract<31:24>(v8676)
  t752 = extract<23:16>(v8676)
  t753 = extract<15:8>(v8676)
  t754 = extract<63:56>(v8849)
  t755 = extract<55:48>(v8849)
  t756 = extract<47:40>(v8849)
  t757 = extract<39:32>(v8849)
  t758 = extract<31:24>(v8849)
  t759 = extract<23:16>(v8849)
  t760 = extract<15:8>(v8849)
  t761 = extract<63:56>(v7992)
  t762 = extract<55:48>(v7992)
  t763 = extract<47:40>(v7992)
  t764 = extract<39:32>(v7992)
  t765 = extract<31:24>(v7992)
  t766 = extract<23:16>(v7992)
  t767 = extract<15:8>(v7992)
  t768 = extract<63:56>(v8540)
  t769 = extract<55:48>(v8540)
  t770 = extract<47:40>(v8540)
  t771 = extract<39:32>(v8540)
  t772 = extract<31:24>(v8540)
  t773 = extract<23:16>(v8540)
  t774 = extract<15:8>(v8540)
  t775 = extract<63:56>(v8884)
  t776 = extract<55:48>(v8884)
  t777 = extract<47:40>(v8884)
  t778 = extract<39:32>(v8884)
  t779 = extract<31:24>(v8884)
  t780 = extract<23:16>(v8884)
  t781 = extract<15:8>(v8884)
  t782 = extract<63:56>(v8787)
  t783 = extract<55:48>(v8787)
  t784 = extract<47:40>(v8787)
  t785 = extract<39:32>(v8787)
  t786 = extract<31:24>(v8787)
  t787 = extract<23:16>(v8787)
  t788 = extract<15:8>(v8787)
  t789 = (extract<31:0>(v8908) & extract<31:0>(v8822))
  t790 = extract<63:56>(v8998)
  t791 = extract<55:48>(v8998)
  t792 = extract<47:40>(v8998)
  t793 = extract<39:32>(v8998)
  t794 = extract<31:24>(v8998)
  t795 = extract<23:16>(v8998)
  t796 = extract<15:8>(v8998)
  t797 = extract<63:56>(v9136)
  t798 = extract<55:48>(v9136)
  t799 = extract<47:40>(v9136)
  t800 = extract<39:32>(v9136)
  t801 = extract<31:24>(v9136)
  t802 = extract<23:16>(v9136)
  t803 = extract<15:8>(v9136)
  t804 = extract<31:0>(v9165)
  t805 = ((((v4352 == 1) ? 0x1 : 0x0) & ((v4258 == 1) ? 0x1 : 0x0)) & ((v4157 == 1) ? 0x1 : 0x0))
  t806 = zext<?>(v9193)
  t807 = extract<63:56>(v9379)
  t808 = extract<55:48>(v9379)
  t809 = extract<47:40>(v9379)
  t810 = extract<39:32>(v9379)
  t811 = extract<31:24>(v9379)
  t812 = extract<23:16>(v9379)
  t813 = extract<15:8>(v9379)
  t814 = extract<63:56>(v9441)
  t815 = extract<55:48>(v9441)
  t816 = extract<47:40>(v9441)
  t817 = extract<39:32>(v9441)
  t818 = extract<31:24>(v9441)
  t819 = extract<23:16>(v9441)
  t820 = extract<15:8>(v9441)
  t821 = extract<63:56>(v9705)
  t822 = extract<55:48>(v9705)
  t823 = extract<47:40>(v9705)
  t824 = extract<39:32>(v9705)
  t825 = extract<31:24>(v9705)
  t826 = extract<23:16>(v9705)
  t827 = extract<15:8>(v9705)
  t828 = extract<63:56>(v9884)
  t829 = extract<55:48>(v9884)
  t830 = extract<47:40>(v9884)
  t831 = extract<39:32>(v9884)
  t832 = extract<31:24>(v9884)
  t833 = extract<23:16>(v9884)
  t834 = extract<15:8>(v9884)
  t835 = extract<63:56>(v10208)
  t836 = extract<55:48>(v10208)
  t837 = extract<47:40>(v10208)
  t838 = extract<39:32>(v10208)
  t839 = extract<31:24>(v10208)
  t840 = extract<23:16>(v10208)
  t841 = extract<15:8>(v10208)
  t842 = extract<63:56>(v10184)
  t843 = extract<55:48>(v10184)
  t844 = extract<47:40>(v10184)
  t845 = extract<39:32>(v10184)
  t846 = extract<31:24>(v10184)
  t847 = extract<23:16>(v10184)
  t848 = extract<15:8>(v10184)
  t849 = extract<63:56>(v10192)
  t850 = extract<55:48>(v10192)
  t851 = extract<47:40>(v10192)
  t852 = extract<39:32>(v10192)
  t853 = extract<31:24>(v10192)
  t854 = extract<23:16>(v10192)
  t855 = extract<15:8>(v10192)
  t856 = extract<63:56>(v10224)
  t857 = extract<55:48>(v10224)
  t858 = extract<47:40>(v10224)
  t859 = extract<39:32>(v10224)
  t860 = extract<31:24>(v10224)
  t861 = extract<23:16>(v10224)
  t862 = extract<15:8>(v10224)
  t863 = extract<63:56>(v10222)
  t864 = extract<55:48>(v10222)
  t865 = extract<47:40>(v10222)
  t866 = extract<39:32>(v10222)
  t867 = extract<31:24>(v10222)
  t868 = extract<23:16>(v10222)
  t869 = extract<15:8>(v10222)
  t870 = extract<7:0>(v10441)
  t871 = (0x2 * extract<7:0>(v10441))
  t872 = (0x3 * extract<7:0>(v10441))
  t873 = (0x4 * extract<7:0>(v10441))
  t874 = (0x5 * extract<7:0>(v10441))
  t875 = (0x6 * extract<7:0>(v10441))
  t876 = (0x7 * extract<7:0>(v10441))
  t877 = (0x8 * extract<7:0>(v10441))
  t878 = (0x9 * extract<7:0>(v10441))
  t879 = (0xa * extract<7:0>(v10441))
  t880 = (0xb * extract<7:0>(v10441))
  t881 = (0xc * extract<7:0>(v10441))
  t882 = (0xd * extract<7:0>(v10441))
  t883 = (0xe * extract<7:0>(v10441))
  t884 = (0xf * extract<7:0>(v10441))
  t885 = (0x10 * extract<7:0>(v10441))
  t886 = (0x11 * extract<7:0>(v10441))
  t887 = (0x12 * extract<7:0>(v10441))
  t888 = (0x13 * extract<7:0>(v10441))
  t889 = (0x14 * extract<7:0>(v10441))
  t890 = (0x15 * extract<7:0>(v10441))
  t891 = (0x16 * extract<7:0>(v10441))
  t892 = (0x17 * extract<7:0>(v10441))
  t893 = (0x18 * extract<7:0>(v10441))
  t894 = (0x19 * extract<7:0>(v10441))
  t895 = (0x1a * extract<7:0>(v10441))
  t896 = (0x1b * extract<7:0>(v10441))
  t897 = (0x1c * extract<7:0>(v10441))
  t898 = (0x1d * extract<7:0>(v10441))
  t899 = (0x1e * extract<7:0>(v10441))
  t900 = (0x1f * extract<7:0>(v10441))
  t901 = (0x20 * extract<7:0>(v10441))
  t902 = (0x21 * extract<7:0>(v10441))
  t903 = (0x22 * extract<7:0>(v10441))
  t904 = (0x23 * extract<7:0>(v10441))
  t905 = (0x24 * extract<7:0>(v10441))
  t906 = (0x25 * extract<7:0>(v10441))
  t907 = (0x26 * extract<7:0>(v10441))
  t908 = (0x27 * extract<7:0>(v10441))
  t909 = (0x28 * extract<7:0>(v10441))
  t910 = (0x29 * extract<7:0>(v10441))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410d7829: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fee5ab: mov rbp, rsp
    rbp = v2770;

    // 0x141fee5b5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141fee5c0: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141fee5c8: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141fee5e7: mov rdx, rbx
    rdx = v2820;

    // 0x141fee60d: mov rdi, rsi
    rdi = v2865;

    // 0x141fee62b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141fee64e: mov r8, rsi
    r8 = v2940;

    // 0x141fee651: or r8, rdi
    r8 = v2953;

    // 0x141fee654: imul rcx, r8
    rcx = v2840;

    // 0x141fee65e: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x141fee663: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141fee66c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141fee678: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141fee680: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141fee68f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141fee69e: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141fee6ad: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141fee6bc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141fee6e6: mov rcx, rbx
    rcx = v2820;

    // 0x141fee6f9: imul rdi, r8
    rdi = v3111;

    // 0x141fee71e: mov rcx, rbx
    rcx = v2820;

    // 0x141fee731: imul rdi, r8
    rdi = v3173;

    // 0x141fee756: mov rcx, rbx
    rcx = v2820;

    // 0x141fee769: imul rdi, r8
    rdi = v3235;

    // 0x141fee78e: mov rcx, rbx
    rcx = v2820;

    // 0x141fee7cb: imul rdi, r8
    rdi = v3297;

    // 0x141fee805: imul rcx, r8
    rcx = v3408;

    // 0x141fee81c: mov rax, rbx
    rax = v2820;

    // 0x141fee82f: imul rcx, r8
    rcx = v3457;

    // 0x141fee833: mov rsi, r8
    rsi = v2955;

    // 0x141fee872: mov r8, r10
    r8 = v2807;

    // 0x141fee879: mov rcx, rbx
    rcx = v2820;

    // 0x141fee88c: imul rax, rsi
    rax = v3573;

    // 0x141fee893: mov rsi, rdx
    rsi = v3585;

    // 0x141fee8a0: mov rdx, r15
    rdx = v2982;

    // 0x141fee8a3: mov r10, r15
    r10 = v2982;

    // 0x141fee8a6: xor r10, rdi
    r10 = t1;

    // 0x141fee8a9: imul r10, rdi
    r10 = t2;

    // 0x141fee8ad: mov rcx, r10
    rcx = v3608;

    // 0x141fee8b0: shr rcx, 0x3c
    rcx = t3;

    // 0x141fee8b4: mov r15, r10
    r15 = v3608;

    // 0x141fee8b7: shr r15, 0x20
    r15 = t4;

    // 0x141fee8bb: shr r15, cl
    r15 = t5;

    // 0x141fee8c5: xor r15, r10
    r15 = t6;

    // 0x141fee8c8: imul r15, rdi
    r15 = t7;

    // 0x141fee8d6: mov rdi, rdx
    rdi = v3597;

    // 0x141fee8d9: mov rsi, rdx
    rsi = v3597;

    // 0x141fee8dc: xor rdi, rax
    rdi = t8;

    // 0x141fee8df: imul rdi, rax
    rdi = t9;

    // 0x141fee8e3: mov rcx, rdi
    rcx = v3680;

    // 0x141fee8e6: shr rcx, 0x3c
    rcx = t10;

    // 0x141fee8ea: mov r13, rdi
    r13 = v3680;

    // 0x141fee8ed: shr r13, 0x20
    r13 = t11;

    // 0x141fee8f1: shr r13, cl
    r13 = t12;

    // 0x141fee8f4: xor r13, rdi
    r13 = t13;

    // 0x141fee8f7: imul r13, rax
    r13 = t14;

    // 0x141fee913: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3010;

    // 0x141fee92e: xor r13, r15
    r13 = t15;

    // 0x141fee93b: xor rax, r13
    rax = t16;

    // 0x141fee94c: sete r12b
    r12 = t17;

    // 0x141fee961: xor rdx, r13
    rdx = t18;

    // 0x141fee964: imul rdx, r13
    rdx = t19;

    // 0x141fee968: mov rcx, rdx
    rcx = v3833;

    // 0x141fee96b: shr rcx, 0x3c
    rcx = t20;

    // 0x141fee96f: mov rax, rdx
    rax = v3833;

    // 0x141fee972: shr rax, 0x20
    rax = t21;

    // 0x141fee976: shr rax, cl
    rax = t22;

    // 0x141fee987: xor rax, rdx
    rax = t23;

    // 0x141fee98a: imul rax, r13
    rax = t24;

    // 0x141fee98e: xor rax, r15
    rax = t25;

    // 0x141fee99b: xor rcx, rax
    rcx = t26;

    // 0x141fee9a5: sete r14b
    r14 = t27;

    // 0x141fee9b3: xor rsi, rax
    rsi = t28;

    // 0x141fee9b6: imul rsi, rax
    rsi = t29;

    // 0x141fee9ba: mov rcx, rsi
    rcx = v3924;

    // 0x141fee9bd: shr rcx, 0x3c
    rcx = t30;

    // 0x141fee9c1: mov r11, rsi
    r11 = v3924;

    // 0x141fee9c4: shr r11, 0x20
    r11 = t31;

    // 0x141fee9c8: shr r11, cl
    r11 = t32;

    // 0x141fee9cb: xor r11, rsi
    r11 = t33;

    // 0x141fee9ce: imul r11, rax
    r11 = t34;

    // 0x141fee9d2: xor r11, r15
    r11 = t35;

    // 0x141fee9d5: and r14b, r12b
    r14 = t36;

    // 0x141fee9e4: xor rax, r11
    rax = t37;

    // 0x141fee9ee: sete cl
    rcx = t38;

    // 0x141fee9f1: mov rax, rcx
    rax = v4005;

    // 0x141feea05: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2910;

    // 0x141feea09: mov r15, rsi
    r15 = v4022;

    // 0x141feea0c: xor r15, rdi
    r15 = t39;

    // 0x141feea0f: imul r15, rdi
    r15 = t40;

    // 0x141feea13: mov rcx, r15
    rcx = v4033;

    // 0x141feea16: shr rcx, 0x3c
    rcx = t41;

    // 0x141feea1a: mov r11, r15
    r11 = v4033;

    // 0x141feea1d: shr r11, 0x20
    r11 = t42;

    // 0x141feea21: shr r11, cl
    r11 = t43;

    // 0x141feea2e: mov r12, rsi
    r12 = v4022;

    // 0x141feea31: xor r12, rdx
    r12 = t44;

    // 0x141feea34: imul r12, rdx
    r12 = t45;

    // 0x141feea38: mov rcx, r12
    rcx = v4073;

    // 0x141feea3b: shr rcx, 0x3c
    rcx = t46;

    // 0x141feea3f: mov r13, r12
    r13 = v4073;

    // 0x141feea42: shr r13, 0x20
    r13 = t47;

    // 0x141feea46: shr r13, cl
    r13 = t48;

    // 0x141feea49: xor r11, r15
    r11 = t49;

    // 0x141feea4c: imul r11, rdi
    r11 = t50;

    // 0x141feea50: xor r13, r12
    r13 = t51;

    // 0x141feea53: imul r13, rdx
    r13 = t52;

    // 0x141feea57: movzx r14d, r14b
    r14 = t53;

    // 0x141feea62: and r14d, eax
    r14 = t54;

    // 0x141feea65: xor r13, r11
    r13 = t55;

    // 0x141feea72: xor rax, r13
    rax = t56;

    // 0x141feea7c: sete r12b
    r12 = t57;

    // 0x141feea8e: mov rdi, rsi
    rdi = v4022;

    // 0x141feea91: mov rdx, rsi
    rdx = v4022;

    // 0x141feea94: xor rdx, rax
    rdx = t58;

    // 0x141feea97: imul rdx, rax
    rdx = t59;

    // 0x141feea9b: mov rcx, rdx
    rcx = v4189;

    // 0x141feea9e: shr rcx, 0x3c
    rcx = t60;

    // 0x141feeaa2: mov r15, rdx
    r15 = v4189;

    // 0x141feeaa5: shr r15, 0x20
    r15 = t61;

    // 0x141feeaa9: shr r15, cl
    r15 = t62;

    // 0x141feeab6: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3520;

    // 0x141feeabe: xor r15, rdx
    r15 = t63;

    // 0x141feeac1: imul r15, rax
    r15 = t64;

    // 0x141feeac5: xor r15, r11
    r15 = t65;

    // 0x141feead2: xor rax, r15
    rax = t66;

    // 0x141feeadc: sete sil
    rsi = t67;

    // 0x141feeaee: mov rdx, rdi
    rdx = v4178;

    // 0x141feeaf1: xor rdx, rax
    rdx = t68;

    // 0x141feeaf4: imul rdx, rax
    rdx = t69;

    // 0x141feeaf8: mov rcx, rdx
    rcx = v4288;

    // 0x141feeafb: shr rcx, 0x3c
    rcx = t70;

    // 0x141feeaff: mov r9, rdx
    r9 = v4288;

    // 0x141feeb02: shr r9, 0x20
    r9 = t71;

    // 0x141feeb06: shr r9, cl
    r9 = t72;

    // 0x141feeb09: xor r9, rdx
    r9 = t73;

    // 0x141feeb0c: imul r9, rax
    r9 = t74;

    // 0x141feeb10: xor r9, r11
    r9 = t75;

    // 0x141feeb13: mov eax, esi
    rax = t76;

    // 0x141feeb15: and al, r12b
    rax = t77;

    // 0x141feeb22: xor rcx, r9
    rcx = t78;

    // 0x141feeb31: sete dl
    rdx = t79;

    // 0x141feeb37: movzx ecx, al
    rcx = t80;

    // 0x141feeb41: and ecx, edx
    rcx = t81;

    // 0x141feeb43: or ecx, r14d
    rcx = t82;

    // 0x141feeb46: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3744;

    // 0x141feeb52: imul rax, rcx
    rax = t83;

    // 0x141feeb56: mov r9, rcx
    r9 = v4400;

    // 0x141feeb5d: sub r10, rax
    r10 = t84;

    // 0x141feeb60: imul r10, qword ptr [rbp - 0x70]
    r10 = v4436;

    // 0x141feeb65: mov rdi, r8
    rdi = v3742;

    // 0x141feeb68: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3722;

    // 0x141feeb6f: add rcx, rax
    rcx = t85;

    // 0x141feeb72: add rcx, r10
    rcx = t86;

    // 0x141feeb83: mov r8, qword ptr [rbp - 0x50]
    r8 = v2807;

    // 0x141feeb8a: mov rcx, rdx
    rcx = v4407;

    // 0x141feebaa: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3025;

    // 0x141feebb8: mov r11, qword ptr [rbp - 0x90]
    r11 = v2805;

    // 0x141feebc9: mov r10, rcx
    r10 = v4542;

    // 0x141feebe0: add r10, rdx
    r10 = v4520;

    // 0x141feebf9: imul rsi, r9
    rsi = t87;

    // 0x141feebfd: add rdx, rsi
    rdx = t88;

    // 0x141feec0d: mov rsi, rcx
    rsi = v4542;

    // 0x141feec27: add rax, rdi
    rax = v4661;

    // 0x141feec2a: mov r15, qword ptr [rbp - 0x38]
    r15 = v2897;

    // 0x141feec32: sub rax, rdx
    rax = v4669;

    // 0x141feec42: mov r14, qword ptr [rbp - 0x30]
    r14 = v2865;

    // 0x141feec5d: mov rax, rbx
    rax = v2820;

    // 0x141feec63: sub rax, rdx
    rax = v4728;

    // 0x141feec66: sub rax, rsi
    rax = v4736;

    // 0x141feec6f: add r10, rdx
    r10 = v4760;

    // 0x141feec72: add r10, rsi
    r10 = v4768;

    // 0x141feec79: mov r13, rdi
    r13 = v4724;

    // 0x141feec80: add r10, rax
    r10 = v4776;

    // 0x141feec90: mov rdx, rcx
    rdx = v4542;

    // 0x141feeca7: add rdx, rax
    rdx = v4811;

    // 0x141feecaa: mov rdi, rdx
    rdi = v4842;

    // 0x141feecd5: add rax, rsi
    rax = v4885;

    // 0x141feecd8: imul rdx, qword ptr [rbp - 0x18]
    rdx = t89;

    // 0x141feecdd: sub rdx, rdi
    rdx = t90;

    // 0x141feece0: add rdx, r9
    rdx = t91;

    // 0x141feece3: add rdx, -0x70
    rdx = t92;

    // 0x141feeceb: sub rax, rdx
    rax = v4893;

    // 0x141feed02: sub rbx, rdx
    rbx = v4955;

    // 0x141feed05: sub rbx, rsi
    rbx = v4963;

    // 0x141feed0e: add rdi, rdx
    rdi = v4987;

    // 0x141feed11: add rdi, rsi
    rdi = v4995;

    // 0x141feed18: add rdi, rbx
    rdi = v5003;

    // 0x141feed60: sub rcx, rdx
    rcx = v5083;

    // 0x141feed77: add rax, rdx
    rax = v5109;

    // 0x141feed8b: add rcx, rsi
    rcx = v5127;

    // 0x141feed9f: mov r8, qword ptr [rbp - 0x80]
    r8 = v2984;

    // 0x141feeda3: mov rdx, r8
    rdx = v5160;

    // 0x141feeda6: xor rdx, rax
    rdx = t93;

    // 0x141feeda9: imul rdx, rax
    rdx = t94;

    // 0x141feedad: mov rcx, rdx
    rcx = v5171;

    // 0x141feedb0: shr rcx, 0x3c
    rcx = t95;

    // 0x141feedb4: mov rsi, rdx
    rsi = v5171;

    // 0x141feedb7: shr rsi, 0x20
    rsi = t96;

    // 0x141feedbb: shr rsi, cl
    rsi = t97;

    // 0x141feedbe: xor rsi, rdx
    rsi = t98;

    // 0x141feedcb: mov rdi, r8
    rdi = v5160;

    // 0x141feedce: mov r11, r8
    r11 = v5160;

    // 0x141feedd1: xor rdi, rdx
    rdi = t99;

    // 0x141feedd4: imul rdi, rdx
    rdi = t100;

    // 0x141feedd8: mov rcx, rdi
    rcx = v5220;

    // 0x141feeddb: shr rcx, 0x3c
    rcx = t101;

    // 0x141feeddf: mov r8, rdi
    r8 = v5220;

    // 0x141feede2: shr r8, 0x20
    r8 = t102;

    // 0x141feede6: shr r8, cl
    r8 = t103;

    // 0x141feede9: imul rsi, rax
    rsi = t104;

    // 0x141feeded: xor r8, rdi
    r8 = t105;

    // 0x141feedf0: imul r8, rdx
    r8 = t106;

    // 0x141feedf4: mov r9, r8
    r9 = v5260;

    // 0x141feee01: mov rdx, r11
    rdx = v5211;

    // 0x141feee04: xor rdx, rax
    rdx = t107;

    // 0x141feee07: imul rdx, rax
    rdx = t108;

    // 0x141feee0b: mov rcx, rdx
    rcx = v5277;

    // 0x141feee0e: shr rcx, 0x3c
    rcx = t109;

    // 0x141feee12: mov rdi, rdx
    rdi = v5277;

    // 0x141feee15: shr rdi, 0x20
    rdi = t110;

    // 0x141feee19: shr rdi, cl
    rdi = t111;

    // 0x141feee1c: xor rdi, rdx
    rdi = t112;

    // 0x141feee1f: imul rdi, rax
    rdi = t113;

    // 0x141feee23: xor rdi, rsi
    rdi = t114;

    // 0x141feee30: xor rax, rdi
    rax = t115;

    // 0x141feee3d: mov rdi, r11
    rdi = v5211;

    // 0x141feee40: xor rdi, rdx
    rdi = t116;

    // 0x141feee43: imul rdi, rdx
    rdi = t117;

    // 0x141feee47: mov rcx, rdi
    rcx = v5344;

    // 0x141feee4a: shr rcx, 0x3c
    rcx = t118;

    // 0x141feee4e: mov r8, rdi
    r8 = v5344;

    // 0x141feee51: shr r8, 0x20
    r8 = t119;

    // 0x141feee55: shr r8, cl
    r8 = t120;

    // 0x141feee58: xor r8, rdi
    r8 = t121;

    // 0x141feee5b: imul r8, rdx
    r8 = t122;

    // 0x141feee5f: xor r8, rsi
    r8 = t123;

    // 0x141feee6c: xor rcx, r8
    rcx = t124;

    // 0x141feee81: mov r13, r12
    r13 = v4531;

    // 0x141feeea1: xor r9, rsi
    r9 = t125;

    // 0x141feeeb5: add rdx, r13
    rdx = v5464;

    // 0x141feeeb8: add rdx, r9
    rdx = t126;

    // 0x141feeebb: mov rbx, rdx
    rbx = v5474;

    // 0x141feeec0: or rcx, rax
    rcx = t127;

    // 0x141feeec3: sete dil
    rdi = t128;

    // 0x141feeed1: mov r8, r11
    r8 = v5211;

    // 0x141feeed4: xor r8, rax
    r8 = t129;

    // 0x141feeed7: imul r8, rax
    r8 = t130;

    // 0x141feeedb: mov rcx, r8
    rcx = v5511;

    // 0x141feeede: shr rcx, 0x3c
    rcx = t131;

    // 0x141feeee2: mov r9, r8
    r9 = v5511;

    // 0x141feeee5: shr r9, 0x20
    r9 = t132;

    // 0x141feeee9: shr r9, cl
    r9 = t133;

    // 0x141feeef6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3520;

    // 0x141feeefa: mov r11, qword ptr [rbp - 0x48]
    r11 = v3637;

    // 0x141feef02: xor r9, r8
    r9 = t134;

    // 0x141feef05: imul r9, rax
    r9 = t135;

    // 0x141feef09: xor r9, rsi
    r9 = t136;

    // 0x141feef25: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4468;

    // 0x141feef29: mov rax, qword ptr [rax + rdx]
    rax = v5542;

    // 0x141feef3f: sete cl
    rcx = t137;

    // 0x141feef42: mov rdx, rcx
    rdx = v5613;

    // 0x141feef4f: mov r8, rsi
    r8 = v5611;

    // 0x141feef52: mov r9, rsi
    r9 = v5611;

    // 0x141feef55: xor r8, rax
    r8 = v5617;

    // 0x141feef5c: mov rcx, r8
    rcx = v5630;

    // 0x141feef63: mov rsi, r8
    rsi = v5630;

    // 0x141feef6d: and edx, edi
    rdx = t138;

    // 0x141feef84: mov r8, r9
    r8 = v5621;

    // 0x141feef87: xor r8, rdi
    r8 = v5689;

    // 0x141feef8e: mov rcx, r8
    rcx = v5700;

    // 0x141feef95: mov rax, r8
    rax = v5700;

    // 0x141feefb6: mov r10, rcx
    r10 = v5749;

    // 0x141feefca: mov rdi, r9
    rdi = v5621;

    // 0x141feefd4: xor rdi, rsi
    rdi = v5769;

    // 0x141feefdb: mov rcx, rdi
    rcx = v5791;

    // 0x141feefe2: mov r8, rdi
    r8 = v5791;

    // 0x141feeff3: imul rbx, rdx
    rbx = t139;

    // 0x141feeff7: mov r11, rbx
    r11 = v5831;

    // 0x141fef027: mov r8, r9
    r8 = v5621;

    // 0x141fef02a: xor r8, rdi
    r8 = v5884;

    // 0x141fef031: mov rcx, r8
    rcx = v5895;

    // 0x141fef038: mov r9, r8
    r9 = v5895;

    // 0x141fef06e: mov r9, qword ptr [rbp - 0x38]
    r9 = v2897;

    // 0x141fef075: mov rbx, rax
    rbx = v5982;

    // 0x141fef086: mov r14, qword ptr [rbp - 0x78]
    r14 = v2997;

    // 0x141fef08a: mov rdi, r14
    rdi = v6004;

    // 0x141fef08d: xor rdi, rsi
    rdi = t140;

    // 0x141fef090: imul rdi, rsi
    rdi = t141;

    // 0x141fef094: mov rcx, rdi
    rcx = v6015;

    // 0x141fef097: shr rcx, 0x3c
    rcx = t142;

    // 0x141fef09b: mov rax, rdi
    rax = v6015;

    // 0x141fef09e: shr rax, 0x20
    rax = t143;

    // 0x141fef0a2: shr rax, cl
    rax = t144;

    // 0x141fef0a5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4400;

    // 0x141fef0b0: xor rax, rdi
    rax = t145;

    // 0x141fef0b3: imul rax, rsi
    rax = t146;

    // 0x141fef0c1: mov rdi, r14
    rdi = v6004;

    // 0x141fef0c4: xor rdi, rsi
    rdi = t147;

    // 0x141fef0c7: imul rdi, rsi
    rdi = t148;

    // 0x141fef0cb: mov rcx, rdi
    rcx = v6086;

    // 0x141fef0ce: shr rcx, 0x3c
    rcx = t149;

    // 0x141fef0d2: mov r8, rdi
    r8 = v6086;

    // 0x141fef0d5: shr r8, 0x20
    r8 = t150;

    // 0x141fef0d9: shr r8, cl
    r8 = t151;

    // 0x141fef0dc: xor r8, rdi
    r8 = t152;

    // 0x141fef0df: imul r8, rsi
    r8 = t153;

    // 0x141fef0e3: xor r8, rax
    r8 = t154;

    // 0x141fef0f0: xor rsi, r8
    rsi = t155;

    // 0x141fef0fd: mov r9, r14
    r9 = v6004;

    // 0x141fef100: xor r9, r8
    r9 = t156;

    // 0x141fef103: imul r9, r8
    r9 = t157;

    // 0x141fef107: mov rcx, r9
    rcx = v6153;

    // 0x141fef10a: shr rcx, 0x3c
    rcx = t158;

    // 0x141fef10e: mov rdi, r9
    rdi = v6153;

    // 0x141fef111: shr rdi, 0x20
    rdi = t159;

    // 0x141fef115: shr rdi, cl
    rdi = t160;

    // 0x141fef118: xor rdi, r9
    rdi = t161;

    // 0x141fef11b: imul rdi, r8
    rdi = t162;

    // 0x141fef11f: xor rdi, rax
    rdi = t163;

    // 0x141fef12c: mov r9, r14
    r9 = v6004;

    // 0x141fef12f: xor r9, r8
    r9 = t164;

    // 0x141fef132: imul r9, r8
    r9 = t165;

    // 0x141fef136: mov rcx, r9
    rcx = v6211;

    // 0x141fef139: shr rcx, 0x3c
    rcx = t166;

    // 0x141fef13d: mov r10, r9
    r10 = v6211;

    // 0x141fef140: shr r10, 0x20
    r10 = t167;

    // 0x141fef144: shr r10, cl
    r10 = t168;

    // 0x141fef151: xor rcx, rdi
    rcx = t169;

    // 0x141fef154: or rcx, rsi
    rcx = t170;

    // 0x141fef157: xor r10, r9
    r10 = t171;

    // 0x141fef15a: imul r10, r8
    r10 = t172;

    // 0x141fef15e: xor r10, rax
    r10 = t173;

    // 0x141fef16b: xor rsi, r10
    rsi = t174;

    // 0x141fef16e: sub r13, r11
    r13 = t175;

    // 0x141fef17b: add r15, r13
    r15 = t176;

    // 0x141fef182: mov rbx, r13
    rbx = v6283;

    // 0x141fef185: sub rbx, r15
    rbx = v6305;

    // 0x141fef192: lea r8, [rbx + r11]
    r8 = t177;

    // 0x141fef19a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x141fef19e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2865;

    // 0x141fef1a8: sub rbx, r8
    rbx = v6307;

    // 0x141fef1ab: mov r9, r8
    r9 = v6319;

    // 0x141fef1bf: add r12, rbx
    r12 = t178;

    // 0x141fef1cd: sub rbx, r12
    rbx = v6345;

    // 0x141fef1d0: add r11, rbx
    r11 = t179;

    // 0x141fef1e1: or rsi, rcx
    rsi = t180;

    // 0x141fef1e4: sete dl
    rdx = t181;

    // 0x141fef1f7: xor r14, rsi
    r14 = t182;

    // 0x141fef1fa: imul r14, rsi
    r14 = t183;

    // 0x141fef1fe: mov rcx, r14
    rcx = v6465;

    // 0x141fef201: shr rcx, 0x3c
    rcx = t184;

    // 0x141fef205: mov r10, r14
    r10 = v6465;

    // 0x141fef208: shr r10, 0x20
    r10 = t185;

    // 0x141fef20c: shr r10, cl
    r10 = t186;

    // 0x141fef20f: xor r10, r14
    r10 = t187;

    // 0x141fef212: imul r10, rsi
    r10 = t188;

    // 0x141fef216: xor r10, rax
    r10 = t189;

    // 0x141fef219: add r10, r13
    r10 = t190;

    // 0x141fef21c: sub r10, r15
    r10 = v6512;

    // 0x141fef21f: sub r10, r9
    r10 = v6520;

    // 0x141fef222: sub r10, r12
    r10 = v6528;

    // 0x141fef225: sub r10, r11
    r10 = v6536;

    // 0x141fef232: add r9, r10
    r9 = t191;

    // 0x141fef244: sub rbx, rax
    rbx = v6389;

    // 0x141fef251: add r14, rbx
    r14 = t192;

    // 0x141fef25e: mov r8, qword ptr [rbp - 0x40]
    r8 = v2910;

    // 0x141fef262: mov rax, r8
    rax = v6599;

    // 0x141fef265: xor rax, r10
    rax = t193;

    // 0x141fef268: imul rax, r10
    rax = t194;

    // 0x141fef26c: mov rcx, rax
    rcx = v6610;

    // 0x141fef26f: shr rcx, 0x3c
    rcx = t195;

    // 0x141fef273: mov rbx, rax
    rbx = v6610;

    // 0x141fef276: shr rbx, 0x20
    rbx = t196;

    // 0x141fef27a: shr rbx, cl
    rbx = t197;

    // 0x141fef27d: xor rbx, rax
    rbx = t198;

    // 0x141fef28a: mov rax, r8
    rax = v6599;

    // 0x141fef28d: xor rax, rsi
    rax = t199;

    // 0x141fef290: imul rax, rsi
    rax = t200;

    // 0x141fef294: mov rcx, rax
    rcx = v6657;

    // 0x141fef297: shr rcx, 0x3c
    rcx = t201;

    // 0x141fef29b: mov rdx, rax
    rdx = v6657;

    // 0x141fef29e: shr rdx, 0x20
    rdx = t202;

    // 0x141fef2a2: shr rdx, cl
    rdx = t203;

    // 0x141fef2a5: imul rbx, r10
    rbx = t204;

    // 0x141fef2a9: xor rdx, rax
    rdx = t205;

    // 0x141fef2ac: imul rdx, rsi
    rdx = t206;

    // 0x141fef2b0: xor rbx, rdx
    rbx = t207;

    // 0x141fef2bd: mov rsi, r8
    rsi = v6599;

    // 0x141fef2c0: xor rsi, rax
    rsi = t208;

    // 0x141fef2c3: imul rsi, rax
    rsi = t209;

    // 0x141fef2c7: mov rcx, rsi
    rcx = v6719;

    // 0x141fef2ca: shr rcx, 0x3c
    rcx = t210;

    // 0x141fef2ce: mov r10, rsi
    r10 = v6719;

    // 0x141fef2d1: shr r10, 0x20
    r10 = t211;

    // 0x141fef2d5: shr r10, cl
    r10 = t212;

    // 0x141fef2e2: xor rcx, rbx
    rcx = t213;

    // 0x141fef2e5: xor r10, rsi
    r10 = t214;

    // 0x141fef2e8: imul r10, rax
    r10 = t215;

    // 0x141fef2ec: xor r10, rdx
    r10 = t216;

    // 0x141fef2f9: xor rbx, r10
    rbx = t217;

    // 0x141fef2fc: or rbx, rcx
    rbx = t218;

    // 0x141fef309: mov rsi, r8
    rsi = v6599;

    // 0x141fef30c: xor rsi, rax
    rsi = t219;

    // 0x141fef30f: imul rsi, rax
    rsi = t220;

    // 0x141fef313: mov rcx, rsi
    rcx = v6802;

    // 0x141fef316: shr rcx, 0x3c
    rcx = t221;

    // 0x141fef31a: mov r10, rsi
    r10 = v6802;

    // 0x141fef31d: shr r10, 0x20
    r10 = t222;

    // 0x141fef321: shr r10, cl
    r10 = t223;

    // 0x141fef324: xor r10, rsi
    r10 = t224;

    // 0x141fef327: imul r10, rax
    r10 = t225;

    // 0x141fef32b: xor r10, rdx
    r10 = t226;

    // 0x141fef338: xor rax, r10
    rax = t227;

    // 0x141fef33b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4724;

    // 0x141fef351: or rax, rbx
    rax = t228;

    // 0x141fef354: sete cl
    rcx = t229;

    // 0x141fef357: mov r10, rcx
    r10 = v6900;

    // 0x141fef364: xor r8, rax
    r8 = t230;

    // 0x141fef367: imul r8, rax
    r8 = t231;

    // 0x141fef36b: mov rcx, r8
    rcx = v6913;

    // 0x141fef36e: shr rcx, 0x3c
    rcx = t232;

    // 0x141fef372: mov rbx, r8
    rbx = v6913;

    // 0x141fef375: shr rbx, 0x20
    rbx = t233;

    // 0x141fef379: shr rbx, cl
    rbx = t234;

    // 0x141fef37f: xor rbx, r8
    rbx = t235;

    // 0x141fef382: imul rbx, rax
    rbx = t236;

    // 0x141fef386: xor rbx, rdx
    rbx = t237;

    // 0x141fef390: add r13, rbx
    r13 = t238;

    // 0x141fef393: sub r13, r15
    r13 = v6978;

    // 0x141fef396: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6319;

    // 0x141fef39d: sub r13, rdx
    r13 = v6986;

    // 0x141fef3a0: sub r13, r12
    r13 = v6996;

    // 0x141fef3a3: sub r13, r11
    r13 = v7004;

    // 0x141fef3a6: sub r13, r9
    r13 = v7012;

    // 0x141fef3a9: sub r13, r14
    r13 = v7020;

    // 0x141fef3b6: add rax, r13
    rax = t239;

    // 0x141fef3b9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5425;

    // 0x141fef3c0: add rcx, qword ptr [rbp - 0xc8]
    rcx = v2792;

    // 0x141fef3c7: add rcx, qword ptr [rbp - 0xe0]
    rcx = t240;

    // 0x141fef3ce: add rcx, r15
    rcx = v7056;

    // 0x141fef3d1: add rcx, rdx
    rcx = v7064;

    // 0x141fef3d4: add rcx, r12
    rcx = v7072;

    // 0x141fef3d7: add rcx, qword ptr [rbp - 0xd8]
    rcx = v7080;

    // 0x141fef3de: add rcx, r14
    rcx = v7088;

    // 0x141fef3e1: mov rdx, rcx
    rdx = v7096;

    // 0x141fef3ee: add rcx, rdx
    rcx = t241;

    // 0x141fef3f5: mov r14, r10
    r14 = v6942;

    // 0x141fef3ff: add rcx, rax
    rcx = v7108;

    // 0x141fef40b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2997;

    // 0x141fef40f: mov r9d, edi
    r9 = t242;

    // 0x141fef412: and r9d, edx
    r9 = t243;

    // 0x141fef41b: mov eax, edi
    rax = t244;

    // 0x141fef41d: and eax, r10d
    rax = t245;

    // 0x141fef420: add eax, eax
    rax = t246;

    // 0x141fef422: add r10d, edi
    r10 = t247;

    // 0x141fef425: and r10d, edx
    r10 = t248;

    // 0x141fef428: neg eax
    rax = t249;

    // 0x141fef42a: add eax, edi
    rax = t250;

    // 0x141fef42c: add eax, 0x8faed7f
    rax = t251;

    // 0x141fef431: and eax, edx
    rax = t252;

    // 0x141fef433: mov rcx, rdi
    rcx = v7154;

    // 0x141fef436: shr rcx, 0x1e
    rcx = t253;

    // 0x141fef43a: mov esi, ecx
    rsi = t254;

    // 0x141fef43c: and esi, edx
    rsi = t255;

    // 0x141fef43e: mov r8, rdi
    r8 = v7154;

    // 0x141fef441: mov r11, rdi
    r11 = v7154;

    // 0x141fef444: shr r8, 0x1d
    r8 = t256;

    // 0x141fef448: and r8d, 0x3ba24778
    r8 = t257;

    // 0x141fef454: seta dil
    rdi = t258;

    // 0x141fef45b: adc ecx, 0x1dd123bc
    rcx = t259;

    // 0x141fef461: mov r9d, ecx
    r9 = t259;

    // 0x141fef464: sub r9d, r8d
    r9 = t260;

    // 0x141fef467: sub r9d, edi
    r9 = t261;

    // 0x141fef46a: mov r10d, r9d
    r10 = t261;

    // 0x141fef46d: shl r9, 0x1e
    r9 = t262;

    // 0x141fef471: or rax, r9
    rax = t263;

    // 0x141fef474: and r10d, edx
    r10 = t264;

    // 0x141fef477: and ecx, edx
    rcx = t265;

    // 0x141fef479: mov rdx, r11
    rdx = v7263;

    // 0x141fef47c: mov r9, r11
    r9 = v7263;

    // 0x141fef47f: shr r9, 0x3c
    r9 = t266;

    // 0x141fef483: shr rdx, 0x3b
    rdx = t267;

    // 0x141fef487: and dl, 8
    rdx = t268;

    // 0x141fef48d: seta r10b
    r10 = t269;

    // 0x141fef491: or r8d, edi
    r8 = t270;

    // 0x141fef494: neg r8d
    r8 = t271;

    // 0x141fef49e: sete r8b
    r8 = t272;

    // 0x141fef4a2: and dil, r8b
    rdi = t273;

    // 0x141fef4a5: or dil, r10b
    rdi = t274;

    // 0x141fef4a8: or dil, dl
    rdi = t275;

    // 0x141fef4ad: adc r9b, 0
    r9 = t276;

    // 0x141fef4b1: sub r9b, dil
    r9 = t277;

    // 0x141fef4be: and rdx, rax
    rdx = t278;

    // 0x141fef4c1: add r9b, 4
    r9 = t279;

    // 0x141fef4c5: movzx eax, r9b
    rax = t280;

    // 0x141fef4c9: shl rax, 0x3c
    rax = t281;

    // 0x141fef4cd: or rdx, rax
    rdx = t282;

    // 0x141fef4d0: mov rax, qword ptr [rbp - 0x128]
    rax = v4005;

    // 0x141fef4d7: and al, byte ptr [rbp - 0x88]
    rax = t283;

    // 0x141fef4dd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4378;

    // 0x141fef4e4: and cl, byte ptr [rbp - 0x54]
    rcx = t284;

    // 0x141fef4e7: lea edi, [rax + rcx]
    rdi = t285;

    // 0x141fef4ea: and cl, al
    rcx = t286;

    // 0x141fef4ec: mov r9, rax
    r9 = v7509;

    // 0x141fef4ef: mov r8d, edi
    r8 = t285;

    // 0x141fef4f2: sub r8b, cl
    r8 = t287;

    // 0x141fef4f5: mov rax, qword ptr [rbp - 0x28]
    rax = v4531;

    // 0x141fef4f9: or rax, qword ptr [rbp - 0x70]
    rax = v5660;

    // 0x141fef4fd: mov r12, qword ptr [rbp - 0x40]
    r12 = v2910;

    // 0x141fef501: mov rbx, r12
    rbx = v7556;

    // 0x141fef504: sub rbx, rdx
    rbx = t288;

    // 0x141fef507: mov r11, qword ptr [rbp - 0x50]
    r11 = v2807;

    // 0x141fef514: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5596;

    // 0x141fef51b: mov rcx, rbx
    rcx = v7560;

    // 0x141fef51e: imul rcx, rax
    rcx = t289;

    // 0x141fef522: mov r15, rax
    r15 = v7549;

    // 0x141fef529: add rdx, rcx
    rdx = t290;

    // 0x141fef52c: sub rsi, rdx
    rsi = t291;

    // 0x141fef52f: mov r13, qword ptr [rbp - 0x48]
    r13 = v5982;

    // 0x141fef53a: seta r9b
    r9 = t292;

    // 0x141fef53e: and r8b, 7
    r8 = t293;

    // 0x141fef545: mov edi, r9d
    rdi = t294;

    // 0x141fef548: sbb dil, 0
    rdi = t295;

    // 0x141fef54c: lea r10d, [rdi*8]
    r10 = t296;

    // 0x141fef554: or r10b, r8b
    r10 = t297;

    // 0x141fef55a: seta dil
    rdi = t298;

    // 0x141fef55e: and r10b, 0x3f
    r10 = t299;

    // 0x141fef562: shl dil, 6
    rdi = t300;

    // 0x141fef566: sub r10b, dil
    r10 = t301;

    // 0x141fef569: mov r8, r12
    r8 = v7556;

    // 0x141fef56c: mov rax, r12
    rax = v7556;

    // 0x141fef56f: and r8, 0xffffffffffffff00
    r8 = t302;

    // 0x141fef576: movzx edi, r10b
    rdi = t303;

    // 0x141fef57a: or rdi, r8
    rdi = t304;

    // 0x141fef58a: mov r9, qword ptr [rbp - 0x90]
    r9 = v2805;

    // 0x141fef591: sub r9, rdx
    r9 = t305;

    // 0x141fef594: add r9, r8
    r9 = t306;

    // 0x141fef5a1: imul rdi, r10
    rdi = t307;

    // 0x141fef5a5: sub rdi, rdx
    rdi = t308;

    // 0x141fef5a8: sub rdi, rsi
    rdi = v7770;

    // 0x141fef5b0: sub r9, rsi
    r9 = v7756;

    // 0x141fef5b3: sub r9, rdi
    r9 = v7790;

    // 0x141fef5c0: add r8, r9
    r8 = t309;

    // 0x141fef5c3: imul rax, r10
    rax = t310;

    // 0x141fef5c7: sub rax, rdx
    rax = t311;

    // 0x141fef5ca: add rdx, rsi
    rdx = v7615;

    // 0x141fef5cd: sub rax, rsi
    rax = v7820;

    // 0x141fef5d0: add rsi, rcx
    rsi = v7598;

    // 0x141fef5d3: sub rbx, rsi
    rbx = t312;

    // 0x141fef5d6: add rdx, rdi
    rdx = v7828;

    // 0x141fef5d9: sub rax, rdi
    rax = v7836;

    // 0x141fef5dc: sub rbx, rdi
    rbx = v7852;

    // 0x141fef5df: mov rcx, r8
    rcx = v7808;

    // 0x141fef5e7: add rdx, rcx
    rdx = v7860;

    // 0x141fef5ea: sub rax, rcx
    rax = v7868;

    // 0x141fef5ed: sub r8, rcx
    r8 = v7808;

    // 0x141fef5f0: sub rbx, rcx
    rbx = v7876;

    // 0x141fef5f8: add rdx, rax
    rdx = v7890;

    // 0x141fef5fb: sub r8, rax
    r8 = v7906;

    // 0x141fef5fe: sub rbx, rax
    rbx = v7914;

    // 0x141fef606: add rdx, r8
    rdx = v7926;

    // 0x141fef609: sub rbx, r8
    rbx = v7942;

    // 0x141fef60c: or r14, qword ptr [rbp - 0x30]
    r14 = v6869;

    // 0x141fef618: add rbx, rdx
    rbx = v7954;

    // 0x141fef61b: mov rax, qword ptr [rbp - 0x98]
    rax = v3064;

    // 0x141fef622: mov edx, eax
    rdx = t313;

    // 0x141fef624: and edx, 0xee5e53d7
    rdx = t314;

    // 0x141fef62a: add rdx, rdx
    rdx = t315;

    // 0x141fef637: add r10, rax
    r10 = t316;

    // 0x141fef63a: mov r14, r10
    r14 = v8023;

    // 0x141fef63d: sub r10, rdx
    r10 = t317;

    // 0x141fef64d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3597;

    // 0x141fef654: sub rsi, rdi
    rsi = t318;

    // 0x141fef661: lea r11, [rsi + r9]
    r11 = t319;

    // 0x141fef665: imul r11, r15
    r11 = t320;

    // 0x141fef673: mov r12, rax
    r12 = v8000;

    // 0x141fef676: mov r15, rax
    r15 = v8000;

    // 0x141fef679: and r15, rcx
    r15 = t321;

    // 0x141fef67c: and r14, rcx
    r14 = t322;

    // 0x141fef67f: mov r8, rax
    r8 = v8000;

    // 0x141fef682: shr r8, 0x23
    r8 = t323;

    // 0x141fef686: shr r12, 0x22
    r12 = t324;

    // 0x141fef68a: and r12d, 0xad1d93f
    r12 = t325;

    // 0x141fef694: adc r8d, 0
    r8 = t326;

    // 0x141fef698: and r10, rcx
    r10 = t327;

    // 0x141fef69e: sbb r8d, r12d
    r8 = t328;

    // 0x141fef6ab: mov rax, qword ptr [rbp - 0x120]
    rax = v5015;

    // 0x141fef6b2: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5139;

    // 0x141fef6bd: add r8d, 0x1568ec9f
    r8 = t329;

    // 0x141fef6c4: shl r8, 0x23
    r8 = t330;

    // 0x141fef6c8: or r8, r10
    r8 = t331;

    // 0x141fef6cb: add rdi, r11
    rdi = t332;

    // 0x141fef6ce: mov r10, r8
    r10 = v8186;

    // 0x141fef6d1: sub r10, rdi
    r10 = t333;

    // 0x141fef6d4: add r10, r9
    r10 = t334;

    // 0x141fef6db: add r11, r10
    r11 = v8064;

    // 0x141fef6de: sub rsi, r11
    rsi = t335;

    // 0x141fef6eb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2997;

    // 0x141fef6ef: and r14, rcx
    r14 = t336;

    // 0x141fef6f2: add r14, r14
    r14 = t337;

    // 0x141fef6ff: lea r11, [rcx + r12]
    r11 = t338;

    // 0x141fef703: mov r13, r11
    r13 = v8260;

    // 0x141fef706: sub r11, r14
    r11 = t339;

    // 0x141fef709: lea r15, [rsi + r9]
    r15 = t340;

    // 0x141fef71c: and r13, r14
    r13 = t341;

    // 0x141fef71f: mov rax, rcx
    rax = v8241;

    // 0x141fef722: shr rax, 0x29
    rax = t342;

    // 0x141fef726: shr rcx, 0x28
    rcx = t343;

    // 0x141fef72a: and ecx, 0x764d5d
    rcx = t344;

    // 0x141fef733: adc eax, 0
    rax = t345;

    // 0x141fef736: and r11, r14
    r11 = t346;

    // 0x141fef73c: sbb eax, ecx
    rax = t347;

    // 0x141fef73e: add eax, 0x3b26ae
    rax = t348;

    // 0x141fef743: shl rax, 0x29
    rax = t349;

    // 0x141fef747: sub r11, rdi
    r11 = t350;

    // 0x141fef74a: add r11, rax
    r11 = t351;

    // 0x141fef74d: sub r11, r15
    r11 = v8376;

    // 0x141fef750: sub r11, r10
    r11 = v8384;

    // 0x141fef753: add r11, r9
    r11 = t352;

    // 0x141fef756: mov rax, r11
    rax = v8400;

    // 0x141fef759: mov r14, qword ptr [rbp - 0x20]
    r14 = v6327;

    // 0x141fef761: sub rsi, r15
    rsi = v8231;

    // 0x141fef764: sub rsi, rax
    rsi = v8416;

    // 0x141fef767: add rsi, r9
    rsi = t353;

    // 0x141fef76a: add r10, rdi
    r10 = v8193;

    // 0x141fef76d: add r10, r15
    r10 = v8440;

    // 0x141fef770: sub r11, rax
    r11 = v8400;

    // 0x141fef773: add r10, rax
    r10 = v8448;

    // 0x141fef776: mov rax, rsi
    rax = v8432;

    // 0x141fef779: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6405;

    // 0x141fef781: sub r11, rax
    r11 = v8456;

    // 0x141fef784: sub rsi, rax
    rsi = v8432;

    // 0x141fef787: add r10, rax
    r10 = v8464;

    // 0x141fef78a: mov rax, qword ptr [rbp - 0x38]
    rax = v6438;

    // 0x141fef792: sub rsi, r11
    rsi = v8488;

    // 0x141fef795: add r10, r11
    r10 = v8496;

    // 0x141fef7a2: add r9, r10
    r9 = t354;

    // 0x141fef7aa: add r9, rsi
    r9 = v8528;

    // 0x141fef7ad: mov r13, qword ptr [rbp - 0x30]
    r13 = v6869;

    // 0x141fef7b1: or rdi, r13
    rdi = v8548;

    // 0x141fef7b4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6942;

    // 0x141fef7bb: or rdx, rax
    rdx = v8504;

    // 0x141fef7c5: mov rax, rdx
    rax = v8559;

    // 0x141fef7c8: or rax, r14
    rax = v8410;

    // 0x141fef7cb: or rdi, qword ptr [rbp - 0x18]
    rdi = v6046;

    // 0x141fef7cf: or rdi, rax
    rdi = v8579;

    // 0x141fef7d2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2984;

    // 0x141fef7d6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5621;

    // 0x141fef7dd: sub rcx, rdx
    rcx = v8600;

    // 0x141fef7e0: mov rax, rcx
    rax = v8604;

    // 0x141fef7e3: imul rax, qword ptr [rbp - 0x28]
    rax = t355;

    // 0x141fef7e8: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3597;

    // 0x141fef7ef: sub r10, rdx
    r10 = v8618;

    // 0x141fef7f2: sub r10, rax
    r10 = t356;

    // 0x141fef7f5: sub rcx, rax
    rcx = t357;

    // 0x141fef7f8: add rax, rdx
    rax = v8614;

    // 0x141fef800: add rax, r10
    rax = v8644;

    // 0x141fef803: sub rcx, r10
    rcx = v8636;

    // 0x141fef80a: add rcx, rax
    rcx = v8656;

    // 0x141fef811: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3064;

    // 0x141fef818: mov r15, qword ptr [rbp - 0x78]
    r15 = v2997;

    // 0x141fef81c: sub r15, rsi
    r15 = t358;

    // 0x141fef821: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5944;

    // 0x141fef832: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5871;

    // 0x141fef83b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2940;

    // 0x141fef842: or rdi, rcx
    rdi = v8734;

    // 0x141fef845: or rdi, rdx
    rdi = v8736;

    // 0x141fef852: mov rax, qword ptr [rbp - 0x90]
    rax = v2805;

    // 0x141fef86b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4347;

    // 0x141fef872: or rdx, qword ptr [rbp - 0x140]
    rdx = t359;

    // 0x141fef879: mov rax, r15
    rax = v8699;

    // 0x141fef87c: imul rax, rdi
    rax = v8773;

    // 0x141fef880: add rax, rsi
    rax = t360;

    // 0x141fef883: mov rsi, rax
    rsi = v8779;

    // 0x141fef893: or rcx, r14
    rcx = v8734;

    // 0x141fef896: mov r14, rcx
    r14 = v8799;

    // 0x141fef89b: or rdx, qword ptr [rbp - 0x148]
    rdx = t361;

    // 0x141fef8a2: setne al
    rax = t362;

    // 0x141fef8a5: mov r12, qword ptr [rbp - 0x158]
    r12 = v3895;

    // 0x141fef8ac: or r12, qword ptr [rbp - 0x160]
    r12 = t363;

    // 0x141fef8b5: or r12, qword ptr [rbp - 0x150]
    r12 = t364;

    // 0x141fef8bc: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x141fef8c3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7133;

    // 0x141fef8d5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8676;

    // 0x141fef8e6: setne cl
    rcx = t365;

    // 0x141fef8e9: and ecx, eax
    rcx = t366;

    // 0x141fef8eb: or rcx, r14
    rcx = t367;

    // 0x141fef8ee: imul rcx, r10
    rcx = t368;

    // 0x141fef8f2: sub r15, rcx
    r15 = t369;

    // 0x141fef8f5: sub r10, rcx
    r10 = t370;

    // 0x141fef8f8: add rcx, r11
    rcx = t371;

    // 0x141fef8fb: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6405;

    // 0x141fef903: sub r10, r15
    r10 = v8937;

    // 0x141fef906: add rcx, r15
    rcx = v8945;

    // 0x141fef913: add rax, rcx
    rax = t372;

    // 0x141fef916: mov r15, qword ptr [rbp - 0x88]
    r15 = v8559;

    // 0x141fef91d: or r15, r13
    r15 = v8548;

    // 0x141fef924: add rax, r10
    rax = v8977;

    // 0x141fef927: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5596;

    // 0x141fef92b: mov rcx, rdx
    rcx = v9006;

    // 0x141fef95b: mov rcx, rdx
    rcx = v9006;

    // 0x141fef979: mov rax, qword ptr [rbp - 0x178]
    rax = v3012;

    // 0x141fef980: sub rax, r11
    rax = t373;

    // 0x141fef983: imul rax, rdi
    rax = v9124;

    // 0x141fef987: add rax, r11
    rax = t374;

    // 0x141fef992: mov eax, dword ptr [rbp - 0x54]
    rax = t375;

    // 0x141fef995: and al, byte ptr [rbp - 1]
    rax = t376;

    // 0x141fef998: and al, byte ptr [rbp - 2]
    rax = t377;

    // 0x141fef99b: mov ecx, eax
    rcx = t378;

    // 0x141fef9a7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2807;

    // 0x141fef9b2: movzx ecx, cl
    rcx = t379;

    // 0x141fef9b5: or rcx, rax
    rcx = t380;

    // 0x141fef9c2: add rax, rcx
    rax = t381;

    // 0x141fef9d3: imul rdx, rax
    rdx = t382;

    // 0x141fef9d7: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3025;

    // 0x141fef9de: sub rax, r9
    rax = v9206;

    // 0x141fef9e1: mov r13, qword ptr [rbp - 0x48]
    r13 = v5982;

    // 0x141fef9e9: sub rdx, r9
    rdx = v9218;

    // 0x141fef9ec: sub rdx, rax
    rdx = v9238;

    // 0x141fef9ef: mov r10, qword ptr [rbp - 0x18]
    r10 = v6046;

    // 0x141fef9f7: add rdx, rax
    rdx = v9234;

    // 0x141fefa02: sub r9, rdx
    r9 = v9270;

    // 0x141fefa08: mov rcx, rdx
    rcx = v9282;

    // 0x141fefa0b: mov r14, qword ptr [rbp - 0x20]
    r14 = v6327;

    // 0x141fefa13: add rax, rcx
    rax = v9294;

    // 0x141fefa16: sub r9, rcx
    r9 = v9274;

    // 0x141fefa19: sub rdx, rcx
    rdx = v9282;

    // 0x141fefa20: add rax, r9
    rax = v9322;

    // 0x141fefa23: sub rdx, r9
    rdx = v9314;

    // 0x141fefa2a: add rdx, rax
    rdx = v9326;

    // 0x141fefa35: mov rax, qword ptr [rbp - 0x180]
    rax = v3038;

    // 0x141fefa3c: sub rax, r8
    rax = t383;

    // 0x141fefa3f: imul rax, rdi
    rax = v9367;

    // 0x141fefa43: add rax, r8
    rax = t384;

    // 0x141fefa5b: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3051;

    // 0x141fefa62: sub rdx, rax
    rdx = t385;

    // 0x141fefa6f: add rcx, rdx
    rcx = t386;

    // 0x141fefa72: imul rcx, rdi
    rcx = v9419;

    // 0x141fefa83: add rdx, rcx
    rdx = t387;

    // 0x141fefaa5: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3064;

    // 0x141fefaac: imul rsi, rdi
    rsi = t388;

    // 0x141fefab0: sub rdi, rax
    rdi = t389;

    // 0x141fefabd: lea r8, [rdi + rdx]
    r8 = t390;

    // 0x141fefac1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7549;

    // 0x141fefac5: imul r8, rbx
    r8 = t391;

    // 0x141fefac9: add rax, r8
    rax = t392;

    // 0x141fefacc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5621;

    // 0x141fefad3: sub rcx, rax
    rcx = t393;

    // 0x141fefad6: lea r11, [rcx + rdx]
    r11 = t394;

    // 0x141fefade: sub rsi, rax
    rsi = t395;

    // 0x141fefae1: sub rsi, r11
    rsi = v9519;

    // 0x141fefae4: lea r15, [rsi + rdx]
    r15 = t396;

    // 0x141fefaf0: sub rcx, r9
    rcx = v9505;

    // 0x141fefaf3: lea r10, [rcx + rdx]
    r10 = t397;

    // 0x141fefafb: sub rdx, r10
    rdx = v9485;

    // 0x141fefafe: add rsi, rdx
    rsi = t398;

    // 0x141fefb01: add rcx, rdx
    rcx = t399;

    // 0x141fefb04: add rdx, rdi
    rdx = t400;

    // 0x141fefb07: sub rdx, r8
    rdx = t401;

    // 0x141fefb0a: sub rdx, r11
    rdx = v9589;

    // 0x141fefb0d: sub rsi, r15
    rsi = v9565;

    // 0x141fefb10: sub rdx, r15
    rdx = v9597;

    // 0x141fefb13: add rax, r9
    rax = v9495;

    // 0x141fefb16: add rax, r10
    rax = v9621;

    // 0x141fefb19: mov r8, qword ptr [rbp - 0x10]
    r8 = v6405;

    // 0x141fefb21: sub rcx, rsi
    rcx = v9573;

    // 0x141fefb24: sub rdx, rsi
    rdx = v9613;

    // 0x141fefb27: add rax, rsi
    rax = v9629;

    // 0x141fefb2a: mov r13, qword ptr [rbp - 0x38]
    r13 = v6438;

    // 0x141fefb32: sub rdx, rcx
    rdx = v9651;

    // 0x141fefb35: add rax, rcx
    rax = v9659;

    // 0x141fefb42: add rcx, rax
    rcx = t402;

    // 0x141fefb45: mov r15, qword ptr [rbp - 0x40]
    r15 = v7970;

    // 0x141fefb4d: add rcx, rdx
    rcx = v9691;

    // 0x141fefb62: add rax, qword ptr [rbp - 0x130]
    rax = t403;

    // 0x141fefb69: imul rax, qword ptr [rbp - 0x70]
    rax = t404;

    // 0x141fefb80: imul r14, rbx
    r14 = t405;

    // 0x141fefb8e: imul rbx, rcx
    rbx = t406;

    // 0x141fefb9c: add rdx, rbx
    rdx = t407;

    // 0x141fefba4: sub rbx, rdx
    rbx = v9756;

    // 0x141fefbb1: lea rdi, [rbx + rsi]
    rdi = t408;

    // 0x141fefbb5: mov r11, rbx
    r11 = v9774;

    // 0x141fefbb8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6046;

    // 0x141fefbc0: or rcx, r8
    rcx = v9637;

    // 0x141fefbc3: mov rbx, r8
    rbx = v9637;

    // 0x141fefbc6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x141fefbcd: add rax, r10
    rax = t409;

    // 0x141fefbda: sub r8, rax
    r8 = t410;

    // 0x141fefbef: sub rcx, rax
    rcx = t411;

    // 0x141fefbf2: sub rcx, r8
    rcx = v9836;

    // 0x141fefbff: add r9, rcx
    r9 = t412;

    // 0x141fefc02: add r8, rax
    r8 = v9805;

    // 0x141fefc0f: add rax, r8
    rax = t413;

    // 0x141fefc16: add rax, r9
    rax = v9872;

    // 0x141fefc2b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3010;

    // 0x141fefc3a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v6960;

    // 0x141fefc41: add rcx, r9
    rcx = t414;

    // 0x141fefc44: sub rcx, rax
    rcx = v9921;

    // 0x141fefc47: mov r8, rcx
    r8 = v9929;

    // 0x141fefc54: add rcx, r8
    rcx = t415;

    // 0x141fefc5f: add rax, r10
    rax = v9803;

    // 0x141fefc6f: add r8, rcx
    r8 = v9963;

    // 0x141fefc7a: mov rcx, r11
    rcx = v9786;

    // 0x141fefc7d: sub rcx, rdi
    rcx = v9990;

    // 0x141fefc8a: add rax, rcx
    rax = t416;

    // 0x141fefc92: sub rcx, rax
    rcx = v9992;

    // 0x141fefc95: add rsi, rcx
    rsi = t417;

    // 0x141fefc9c: sub rcx, rsi
    rcx = v10014;

    // 0x141fefca3: sub rcx, r13
    rcx = v10034;

    // 0x141fefca6: mov r8, rcx
    r8 = v10046;

    // 0x141fefcb3: add rcx, r8
    rcx = t418;

    // 0x141fefcba: mov r8, r14
    r8 = v9750;

    // 0x141fefcbd: add r8, r9
    r8 = t419;

    // 0x141fefcc0: add r8, rdx
    r8 = v10072;

    // 0x141fefcc3: add r8, rdi
    r8 = v10080;

    // 0x141fefcc6: add r8, rax
    r8 = v10088;

    // 0x141fefcc9: add r8, rsi
    r8 = v10096;

    // 0x141fefccc: add r8, r13
    r8 = v10104;

    // 0x141fefccf: add r8, rcx
    r8 = v10112;

    // 0x141fefcdc: add rax, r8
    rax = t420;

    // 0x141fefcdf: add rax, qword ptr [rbp - 0x60]
    rax = t421;

    // 0x141fefcea: pop rbp
    rbp = v2057;

    // 0x1403a8691: mov rsp, r12
    rsp = v8847;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7992;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8540;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8884;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8787;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9136;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9346;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = v9379;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9441;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9705;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v10178;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v10228;

    // 0x1400ccdc3: mov rax, rcx
    rax = v10172;

    // 0x1400ccdc6: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v10172;

    // 0x1400ccdd3: imul r9, r8
    r9 = t422;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v10328;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t423;

    // 0x1400ccdde: mov rcx, r9
    rcx = v10328;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t424;

    // 0x1400ccde5: mov r10, rdx
    r10 = v10334;

    // 0x1400ccde8: shr r10, cl
    r10 = t425;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = t426;

    // 0x1400ccdf4: xor r10, r9
    r10 = t427;

    // 0x1400ccdf7: imul r10, r8
    r10 = t428;

    // 0x1400ccdfb: xor r10, rax
    r10 = t429;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t430;

    // 0x1400cce0b: imul r15, r10
    r15 = t431;

    // 0x1400cce0f: xor rdx, r9
    rdx = t432;

    // 0x1400cce12: imul rdx, r8
    rdx = t433;

    // 0x1400cce16: xor rdx, rax
    rdx = t434;

    // 0x1400cce23: imul rcx, rdx
    rcx = t435;

    // 0x1400cce31: xor rbx, rax
    rbx = t436;

    // 0x1400cce34: xor rbx, rcx
    rbx = t437;

    // 0x1400cce3e: sub rax, r15
    rax = t438;

    // 0x1400cce41: mov rcx, rbx
    rcx = v10432;

    // 0x1400cce44: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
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
    *(uint8_t*)0x7fff001fee77 = t446;
    *(uint8_t*)0x7fff001fee76 = t447;
    *(uint8_t*)0x7fff001fee75 = t448;
    *(uint8_t*)0x7fff001fee74 = t449;
    *(uint8_t*)0x7fff001fee73 = t450;
    *(uint8_t*)0x7fff001fee72 = t451;
    *(uint8_t*)0x7fff001fee71 = t452;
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
    *(uint8_t*)0x7fff001fee97 = t453;
    *(uint8_t*)0x7fff001fee96 = t454;
    *(uint8_t*)0x7fff001fee95 = t455;
    *(uint8_t*)0x7fff001fee94 = t456;
    *(uint8_t*)0x7fff001fee93 = t457;
    *(uint8_t*)0x7fff001fee92 = t458;
    *(uint8_t*)0x7fff001fee91 = t459;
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
    *(uint8_t*)0x7fff001feecf = t460;
    *(uint8_t*)0x7fff001feece = t461;
    *(uint8_t*)0x7fff001feecd = t462;
    *(uint8_t*)0x7fff001feecc = t463;
    *(uint8_t*)0x7fff001feecb = t464;
    *(uint8_t*)0x7fff001feeca = t465;
    *(uint8_t*)0x7fff001feec9 = t466;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t467;
    *(uint8_t*)0x7fff001fee26 = t468;
    *(uint8_t*)0x7fff001fee25 = t469;
    *(uint8_t*)0x7fff001fee24 = t470;
    *(uint8_t*)0x7fff001fee23 = t471;
    *(uint8_t*)0x7fff001fee22 = t472;
    *(uint8_t*)0x7fff001fee21 = t473;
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
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t481;
    *(uint8_t*)0x7fff001fef3e = t482;
    *(uint8_t*)0x7fff001fef3d = t483;
    *(uint8_t*)0x7fff001fef3c = t484;
    *(uint8_t*)0x7fff001fef3b = t485;
    *(uint8_t*)0x7fff001fef3a = t486;
    *(uint8_t*)0x7fff001fef39 = t487;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t488;
    *(uint8_t*)0x7fff001fef46 = t489;
    *(uint8_t*)0x7fff001fef45 = t490;
    *(uint8_t*)0x7fff001fef44 = t491;
    *(uint8_t*)0x7fff001fef43 = t492;
    *(uint8_t*)0x7fff001fef42 = t493;
    *(uint8_t*)0x7fff001fef41 = t494;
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
    *(uint8_t*)0x7fff001fef67 = t495;
    *(uint8_t*)0x7fff001fef66 = t496;
    *(uint8_t*)0x7fff001fef65 = t497;
    *(uint8_t*)0x7fff001fef64 = t498;
    *(uint8_t*)0x7fff001fef63 = t499;
    *(uint8_t*)0x7fff001fef62 = t500;
    *(uint8_t*)0x7fff001fef61 = t501;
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
    *(uint8_t*)0x7fff001fef97 = t502;
    *(uint8_t*)0x7fff001fef96 = t503;
    *(uint8_t*)0x7fff001fef95 = t504;
    *(uint8_t*)0x7fff001fef94 = t505;
    *(uint8_t*)0x7fff001fef93 = t506;
    *(uint8_t*)0x7fff001fef92 = t507;
    *(uint8_t*)0x7fff001fef91 = t508;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t509;
    *(uint8_t*)0x7fff001fef9e = t510;
    *(uint8_t*)0x7fff001fef9d = t511;
    *(uint8_t*)0x7fff001fef9c = t512;
    *(uint8_t*)0x7fff001fef9b = t513;
    *(uint8_t*)0x7fff001fef9a = t514;
    *(uint8_t*)0x7fff001fef99 = t515;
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
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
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

    // 0x14040fc1a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410d783a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410d784b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fee5aa: push rbp
    *(uint8_t*)0x7fff001fee37 = t495;
    *(uint8_t*)0x7fff001fee36 = t496;
    *(uint8_t*)0x7fff001fee35 = t497;
    *(uint8_t*)0x7fff001fee34 = t498;
    *(uint8_t*)0x7fff001fee33 = t499;
    *(uint8_t*)0x7fff001fee32 = t500;
    *(uint8_t*)0x7fff001fee31 = t501;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fee5b9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfb;
    *(uint8_t*)0x7fff001fed6e = 0x94;
    *(uint8_t*)0x7fff001fed6d = 0x5d;
    *(uint8_t*)0x7fff001fed6c = 0xe0;
    *(uint8_t*)0x7fff001fed6b = 0x61;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0xcd;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141fee606: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xed9488a54bef646a;

    // 0x141fee610: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x141fee620: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf69633bf06c1acd6;

    // 0x141fee627: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x141fee630: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t523;
    *(uint8_t*)0x7fff001fedf6 = t524;
    *(uint8_t*)0x7fff001fedf5 = t525;
    *(uint8_t*)0x7fff001fedf4 = t526;
    *(uint8_t*)0x7fff001fedf3 = t527;
    *(uint8_t*)0x7fff001fedf2 = t528;
    *(uint8_t*)0x7fff001fedf1 = t529;
    *(uint64_t*)0x7fff001fedf0 = v2910;

    // 0x141fee640: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf69633bf06c1acd5;

    // 0x141fee647: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2940;

    // 0x141fee668: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t530;
    *(uint8_t*)0x7fff001fedb6 = t531;
    *(uint8_t*)0x7fff001fedb5 = t532;
    *(uint8_t*)0x7fff001fedb4 = t533;
    *(uint8_t*)0x7fff001fedb3 = t534;
    *(uint8_t*)0x7fff001fedb2 = t535;
    *(uint8_t*)0x7fff001fedb1 = t536;
    *(uint64_t*)0x7fff001fedb0 = v2984;

    // 0x141fee674: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t537;
    *(uint8_t*)0x7fff001fedbe = t538;
    *(uint8_t*)0x7fff001fedbd = t539;
    *(uint8_t*)0x7fff001fedbc = t540;
    *(uint8_t*)0x7fff001fedbb = t541;
    *(uint8_t*)0x7fff001fedba = t542;
    *(uint8_t*)0x7fff001fedb9 = t543;
    *(uint64_t*)0x7fff001fedb8 = v2997;

    // 0x141fee688: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t544;
    *(uint8_t*)0x7fff001fecbe = t545;
    *(uint8_t*)0x7fff001fecbd = t546;
    *(uint8_t*)0x7fff001fecbc = t547;
    *(uint8_t*)0x7fff001fecbb = t548;
    *(uint8_t*)0x7fff001fecba = t549;
    *(uint8_t*)0x7fff001fecb9 = t550;
    *(uint64_t*)0x7fff001fecb8 = v3012;

    // 0x141fee697: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3025;

    // 0x141fee6a6: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t551;
    *(uint8_t*)0x7fff001fecb6 = t552;
    *(uint8_t*)0x7fff001fecb5 = t553;
    *(uint8_t*)0x7fff001fecb4 = t554;
    *(uint8_t*)0x7fff001fecb3 = t555;
    *(uint8_t*)0x7fff001fecb2 = t556;
    *(uint8_t*)0x7fff001fecb1 = t557;
    *(uint64_t*)0x7fff001fecb0 = v3038;

    // 0x141fee6b5: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t558;
    *(uint8_t*)0x7fff001fecae = t559;
    *(uint8_t*)0x7fff001fecad = t560;
    *(uint8_t*)0x7fff001fecac = t561;
    *(uint8_t*)0x7fff001fecab = t562;
    *(uint8_t*)0x7fff001fecaa = t563;
    *(uint8_t*)0x7fff001feca9 = t564;
    *(uint64_t*)0x7fff001feca8 = v3051;

    // 0x141fee6c4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t565;
    *(uint8_t*)0x7fff001fed9e = t566;
    *(uint8_t*)0x7fff001fed9d = t567;
    *(uint8_t*)0x7fff001fed9c = t568;
    *(uint8_t*)0x7fff001fed9b = t569;
    *(uint8_t*)0x7fff001fed9a = t570;
    *(uint8_t*)0x7fff001fed99 = t571;
    *(uint64_t*)0x7fff001fed98 = v3064;

    // 0x141fee6d5: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fec9f = t530;
    *(uint8_t*)0x7fff001fec9e = t531;
    *(uint8_t*)0x7fff001fec9d = t532;
    *(uint8_t*)0x7fff001fec9c = t533;
    *(uint8_t*)0x7fff001fec9b = t534;
    *(uint8_t*)0x7fff001fec9a = t535;
    *(uint8_t*)0x7fff001fec99 = t536;
    *(uint64_t*)0x7fff001fec98 = v2984;

    // 0x141fee70d: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fec9f = t537;
    *(uint8_t*)0x7fff001fec9e = t538;
    *(uint8_t*)0x7fff001fec9d = t539;
    *(uint8_t*)0x7fff001fec9c = t540;
    *(uint8_t*)0x7fff001fec9b = t541;
    *(uint8_t*)0x7fff001fec9a = t542;
    *(uint8_t*)0x7fff001fec99 = t543;
    *(uint64_t*)0x7fff001fec98 = v2997;

    // 0x141fee745: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fec9f = t558;
    *(uint8_t*)0x7fff001fec9e = t559;
    *(uint8_t*)0x7fff001fec9d = t560;
    *(uint8_t*)0x7fff001fec9c = t561;
    *(uint8_t*)0x7fff001fec9b = t562;
    *(uint8_t*)0x7fff001fec9a = t563;
    *(uint8_t*)0x7fff001fec99 = t564;
    *(uint64_t*)0x7fff001fec98 = v3051;

    // 0x141fee77d: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fec9f = t551;
    *(uint8_t*)0x7fff001fec9e = t552;
    *(uint8_t*)0x7fff001fec9d = t553;
    *(uint8_t*)0x7fff001fec9c = t554;
    *(uint8_t*)0x7fff001fec9b = t555;
    *(uint8_t*)0x7fff001fec9a = t556;
    *(uint8_t*)0x7fff001fec99 = t557;
    *(uint64_t*)0x7fff001fec98 = v3038;

    // 0x141fee7cf: mov qword ptr [rdi + r11], rcx
    *(uint64_t*)0x7fff001fec98 = v3334;

    // 0x141fee7e0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3010;

    // 0x141fee7f1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3379;

    // 0x141fee836: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2955;

    // 0x141fee83a: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141fee861: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3520;

    // 0x141fee875: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x54;
    *(uint8_t*)0x7fff001fede6 = 0x61;
    *(uint8_t*)0x7fff001fede5 = 0x4e;
    *(uint8_t*)0x7fff001fede4 = 0xf6;
    *(uint8_t*)0x7fff001fede3 = 0x7d;
    *(uint8_t*)0x7fff001fede2 = 0x93;
    *(uint8_t*)0x7fff001fede1 = 0x60;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x141fee8c1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3637;

    // 0x141fee908: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3722;

    // 0x141fee91d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3744;

    // 0x141fee93e: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t572;
    *(uint8_t*)0x7fff001fecd6 = t573;
    *(uint8_t*)0x7fff001fecd5 = t574;
    *(uint8_t*)0x7fff001fecd4 = t575;
    *(uint8_t*)0x7fff001fecd3 = t576;
    *(uint8_t*)0x7fff001fecd2 = t577;
    *(uint8_t*)0x7fff001fecd1 = t578;
    *(uint64_t*)0x7fff001fecd0 = v3782;

    // 0x141fee945: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x141fee95a: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t579;
    *(uint8_t*)0x7fff001fed7e = t580;
    *(uint8_t*)0x7fff001fed7d = t581;
    *(uint8_t*)0x7fff001fed7c = t582;
    *(uint8_t*)0x7fff001fed7b = t583;
    *(uint8_t*)0x7fff001fed7a = t584;
    *(uint8_t*)0x7fff001fed79 = t585;
    *(uint64_t*)0x7fff001fed78 = v3597;

    // 0x141fee983: mov qword ptr [rcx + r14], r11
    *(uint64_t*)0x7fff001fec98 = v3315;

    // 0x141fee99e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t586;
    *(uint8_t*)0x7fff001fecde = t587;
    *(uint8_t*)0x7fff001fecdd = t588;
    *(uint8_t*)0x7fff001fecdc = t589;
    *(uint8_t*)0x7fff001fecdb = t590;
    *(uint8_t*)0x7fff001fecda = t591;
    *(uint8_t*)0x7fff001fecd9 = t592;
    *(uint64_t*)0x7fff001fecd8 = v3895;

    // 0x141fee9e7: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t593;
    *(uint8_t*)0x7fff001fece6 = t594;
    *(uint8_t*)0x7fff001fece5 = t595;
    *(uint8_t*)0x7fff001fece4 = t596;
    *(uint8_t*)0x7fff001fece3 = t597;
    *(uint8_t*)0x7fff001fece2 = t598;
    *(uint8_t*)0x7fff001fece1 = t599;
    *(uint64_t*)0x7fff001fece0 = v3987;

    // 0x141fee9f4: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4005;

    // 0x141feea57: movzx r14d, r14b
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x141feea5b: mov dword ptr [rbp - 0x88], r14d
    *(uint8_t*)0x7fff001fedab = t602;
    *(uint8_t*)0x7fff001fedaa = t603;
    *(uint8_t*)0x7fff001feda9 = t604;
    *(uint32_t*)0x7fff001feda8 = v4125;

    // 0x141feea62: and r14d, eax
    *(bytes<0>*)<sym> = t605;

    // 0x141feea75: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t606;
    *(uint8_t*)0x7fff001fecee = t607;
    *(uint8_t*)0x7fff001feced = t608;
    *(uint8_t*)0x7fff001fecec = t609;
    *(uint8_t*)0x7fff001feceb = t610;
    *(uint8_t*)0x7fff001fecea = t611;
    *(uint8_t*)0x7fff001fece9 = t612;
    *(uint64_t*)0x7fff001fece8 = v4152;

    // 0x141feea80: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t613;
    *(uint8_t*)0x7fff001fee2e = t613;

    // 0x141feeaba: mov qword ptr [rcx + r9], rsi
    *(uint64_t*)0x7fff001fec98 = v4220;

    // 0x141feead5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t614;
    *(uint8_t*)0x7fff001fecf6 = t615;
    *(uint8_t*)0x7fff001fecf5 = t616;
    *(uint8_t*)0x7fff001fecf4 = t617;
    *(uint8_t*)0x7fff001fecf3 = t618;
    *(uint8_t*)0x7fff001fecf2 = t619;
    *(uint8_t*)0x7fff001fecf1 = t620;
    *(uint64_t*)0x7fff001fecf0 = v4253;

    // 0x141feeae0: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t621;
    *(uint8_t*)0x7fff001fee2f = t621;

    // 0x141feeb13: mov eax, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141feeb25: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t623;
    *(uint8_t*)0x7fff001fecfe = t624;
    *(uint8_t*)0x7fff001fecfd = t625;
    *(uint8_t*)0x7fff001fecfc = t626;
    *(uint8_t*)0x7fff001fecfb = t627;
    *(uint8_t*)0x7fff001fecfa = t628;
    *(uint8_t*)0x7fff001fecf9 = t629;
    *(uint64_t*)0x7fff001fecf8 = v4347;

    // 0x141feeb34: mov dword ptr [rbp - 0x54], edx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint32_t*)0x7fff001feddc = t631;

    // 0x141feeb37: movzx ecx, al
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x141feeb3a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t634;
    *(uint8_t*)0x7fff001fed1e = t635;
    *(uint8_t*)0x7fff001fed1d = t636;
    *(uint8_t*)0x7fff001fed1c = t637;
    *(uint8_t*)0x7fff001fed1b = t638;
    *(uint8_t*)0x7fff001fed1a = t639;
    *(uint8_t*)0x7fff001fed19 = t640;
    *(uint64_t*)0x7fff001fed18 = v4378;

    // 0x141feeb41: and ecx, edx
    *(bytes<0>*)<sym> = t641;

    // 0x141feeb43: or ecx, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x141feeb59: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t643;
    *(uint8_t*)0x7fff001fee1e = t644;
    *(uint8_t*)0x7fff001fee1d = t645;
    *(uint8_t*)0x7fff001fee1c = t646;
    *(uint8_t*)0x7fff001fee1b = t647;
    *(uint8_t*)0x7fff001fee1a = t648;
    *(uint8_t*)0x7fff001fee19 = t649;
    *(uint64_t*)0x7fff001fee18 = v4400;

    // 0x141feeb75: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t650;
    *(uint8_t*)0x7fff001fee26 = t651;
    *(uint8_t*)0x7fff001fee25 = t652;
    *(uint8_t*)0x7fff001fee24 = t653;
    *(uint8_t*)0x7fff001fee23 = t654;
    *(uint8_t*)0x7fff001fee22 = t655;
    *(uint8_t*)0x7fff001fee21 = t656;
    *(uint64_t*)0x7fff001fee20 = v4468;

    // 0x141feec56: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb5d4e0aad45fa39e;

    // 0x141feec7c: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4724;

    // 0x141feed1b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x8e;
    *(uint8_t*)0x7fff001fed16 = 0x17;
    *(uint8_t*)0x7fff001fed15 = 0xbc;
    *(uint8_t*)0x7fff001fed14 = 0xdb;
    *(uint8_t*)0x7fff001fed13 = 0x73;
    *(uint8_t*)0x7fff001fed12 = 0x71;
    *(uint8_t*)0x7fff001fed11 = 0x8e;
    *(uint64_t*)0x7fff001fed10 = v5015;

    // 0x141feed8e: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0xc;
    *(uint8_t*)0x7fff001fed21 = 0xcd;
    *(uint64_t*)0x7fff001fed20 = v5139;

    // 0x141feee84: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v4531;

    // 0x141feee8c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5425;

    // 0x141feeea4: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t657;
    *(uint8_t*)0x7fff001fed06 = t658;
    *(uint8_t*)0x7fff001fed05 = t659;
    *(uint8_t*)0x7fff001fed04 = t660;
    *(uint8_t*)0x7fff001fed03 = t661;
    *(uint8_t*)0x7fff001fed02 = t662;
    *(uint8_t*)0x7fff001fed01 = t663;
    *(uint64_t*)0x7fff001fed00 = v5446;

    // 0x141feeefe: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fec9f = 0xc;
    *(uint8_t*)0x7fff001fec9e = 0x35;
    *(uint8_t*)0x7fff001fec9d = 0x7d;
    *(uint8_t*)0x7fff001fec9c = 0x28;
    *(uint8_t*)0x7fff001fec9b = 0xa;
    *(uint8_t*)0x7fff001fec9a = 0x3;
    *(uint8_t*)0x7fff001fec99 = 0x91;
    *(uint64_t*)0x7fff001fec98 = v5542;

    // 0x141feef18: cmp r9, rax
    *(bytes<0>*)<sym> = t664;

    // 0x141feef2d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xc;
    *(uint8_t*)0x7fff001fedce = 0x35;
    *(uint8_t*)0x7fff001fedcd = 0x7d;
    *(uint8_t*)0x7fff001fedcc = 0x28;
    *(uint8_t*)0x7fff001fedcb = 0xa;
    *(uint8_t*)0x7fff001fedca = 0x3;
    *(uint8_t*)0x7fff001fedc9 = 0x91;
    *(uint64_t*)0x7fff001fedc8 = v5596;

    // 0x141feef6d: and edx, edi
    *(bytes<0>*)<sym> = t665;

    // 0x141feef6f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t666;
    *(uint8_t*)0x7fff001fedc6 = t667;
    *(uint8_t*)0x7fff001fedc5 = t668;
    *(uint8_t*)0x7fff001fedc4 = t669;
    *(uint8_t*)0x7fff001fedc3 = t670;
    *(uint8_t*)0x7fff001fedc2 = t671;
    *(uint8_t*)0x7fff001fedc1 = t672;
    *(uint64_t*)0x7fff001fedc0 = v5660;

    // 0x141feefb9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xe2;
    *(uint8_t*)0x7fff001fed3e = 0xba;
    *(uint8_t*)0x7fff001fed3d = 0xd7;
    *(uint8_t*)0x7fff001fed3c = 0x49;
    *(uint8_t*)0x7fff001fed3b = 0x56;
    *(uint8_t*)0x7fff001fed3a = 0xfa;
    *(uint8_t*)0x7fff001fed39 = 0xd2;
    *(uint64_t*)0x7fff001fed38 = v5749;

    // 0x141feefcd: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5621;

    // 0x141feeffa: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t673;
    *(uint8_t*)0x7fff001fed56 = t674;
    *(uint8_t*)0x7fff001fed55 = t675;
    *(uint8_t*)0x7fff001fed54 = t676;
    *(uint8_t*)0x7fff001fed53 = t677;
    *(uint8_t*)0x7fff001fed52 = t678;
    *(uint8_t*)0x7fff001fed51 = t679;
    *(uint64_t*)0x7fff001fed50 = v5831;

    // 0x141fef016: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5871;

    // 0x141fef059: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xfd;
    *(uint8_t*)0x7fff001fed46 = 0xc6;
    *(uint8_t*)0x7fff001fed45 = 0x3f;
    *(uint8_t*)0x7fff001fed44 = 0xf6;
    *(uint8_t*)0x7fff001fed43 = 0x65;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0x6c;
    *(uint64_t*)0x7fff001fed40 = v5944;

    // 0x141fef078: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5982;

    // 0x141fef0ac: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6046;

    // 0x141fef1a4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6327;

    // 0x141fef1ae: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6319;

    // 0x141fef1d7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6405;

    // 0x141fef1e9: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6438;

    // 0x141fef23d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6566;

    // 0x141fef347: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6869;

    // 0x141fef389: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t680;
    *(uint8_t*)0x7fff001fed2e = t681;
    *(uint8_t*)0x7fff001fed2d = t682;
    *(uint8_t*)0x7fff001fed2c = t683;
    *(uint8_t*)0x7fff001fed2b = t684;
    *(uint8_t*)0x7fff001fed2a = t685;
    *(uint8_t*)0x7fff001fed29 = t686;
    *(uint64_t*)0x7fff001fed28 = v6960;

    // 0x141fef3f8: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6942;

    // 0x141fef402: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t687;
    *(uint8_t*)0x7fff001fedd6 = t688;
    *(uint8_t*)0x7fff001fedd5 = t689;
    *(uint8_t*)0x7fff001fedd4 = t690;
    *(uint8_t*)0x7fff001fedd3 = t691;
    *(uint8_t*)0x7fff001fedd2 = t692;
    *(uint8_t*)0x7fff001fedd1 = t693;
    *(uint64_t*)0x7fff001fedd0 = v7133;

    // 0x141fef40f: mov r9d, edi
    *(bytes<0>*)<sym> = t694;

    // 0x141fef412: and r9d, edx
    *(bytes<0>*)<sym> = t695;

    // 0x141fef41b: mov eax, edi
    *(bytes<0>*)<sym> = t694;

    // 0x141fef41d: and eax, r10d
    *(bytes<0>*)<sym> = t696;

    // 0x141fef420: add eax, eax
    *(bytes<0>*)<sym> = t697;

    // 0x141fef422: add r10d, edi
    *(bytes<0>*)<sym> = t698;

    // 0x141fef425: and r10d, edx
    *(bytes<0>*)<sym> = t699;

    // 0x141fef428: neg eax
    *(bytes<0>*)<sym> = t700;

    // 0x141fef42a: add eax, edi
    *(bytes<0>*)<sym> = t701;

    // 0x141fef42c: add eax, 0x8faed7f
    *(bytes<0>*)<sym> = t702;

    // 0x141fef431: and eax, edx
    *(bytes<0>*)<sym> = t703;

    // 0x141fef43a: mov esi, ecx
    *(bytes<0>*)<sym> = t704;

    // 0x141fef43c: and esi, edx
    *(bytes<0>*)<sym> = t705;

    // 0x141fef448: and r8d, 0x3ba24778
    *(bytes<0>*)<sym> = t706;

    // 0x141fef451: cmp eax, r10d
    *(bytes<0>*)<sym> = t707;

    // 0x141fef458: cmp r10d, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x141fef45b: adc ecx, 0x1dd123bc
    *(bytes<0>*)<sym> = t709;

    // 0x141fef464: sub r9d, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x141fef467: sub r9d, edi
    *(bytes<0>*)<sym> = t711;

    // 0x141fef474: and r10d, edx
    *(bytes<0>*)<sym> = t712;

    // 0x141fef477: and ecx, edx
    *(bytes<0>*)<sym> = t713;

    // 0x141fef48a: cmp r10d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x141fef491: or r8d, edi
    *(bytes<0>*)<sym> = t715;

    // 0x141fef494: neg r8d
    *(bytes<0>*)<sym> = t716;

    // 0x141fef497: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t717;

    // 0x141fef4ab: cmp ecx, esi
    *(bytes<0>*)<sym> = t718;

    // 0x141fef4c5: movzx eax, r9b
    *(bytes<0>*)<sym> = t719;
    *(bytes<0>*)<sym> = t720;

    // 0x141fef4e7: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x141fef525: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t722;
    *(uint8_t*)0x7fff001fee0e = t723;
    *(uint8_t*)0x7fff001fee0d = t724;
    *(uint8_t*)0x7fff001fee0c = t725;
    *(uint8_t*)0x7fff001fee0b = t670;
    *(uint8_t*)0x7fff001fee0a = t671;
    *(uint8_t*)0x7fff001fee09 = t672;
    *(uint64_t*)0x7fff001fee08 = v7549;

    // 0x141fef537: cmp r9b, dil
    *(bytes<0>*)<sym> = t726;

    // 0x141fef542: cmp dil, r8b
    *(bytes<0>*)<sym> = t727;

    // 0x141fef545: mov edi, r9d
    *(bytes<0>*)<sym> = t728;

    // 0x141fef54c: lea r10d, [rdi*8]
    *(bytes<0>*)<sym> = t729;

    // 0x141fef557: cmp dil, r9b
    *(bytes<0>*)<sym> = t730;

    // 0x141fef576: movzx edi, r10b
    *(bytes<0>*)<sym> = t731;
    *(bytes<0>*)<sym> = t732;

    // 0x141fef610: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7970;

    // 0x141fef622: mov edx, eax
    *(bytes<0>*)<sym> = t733;

    // 0x141fef624: and edx, 0xee5e53d7
    *(bytes<0>*)<sym> = t734;

    // 0x141fef68a: and r12d, 0xad1d93f
    *(bytes<0>*)<sym> = t735;

    // 0x141fef691: cmp r14, r15
    *(bytes<0>*)<sym> = t736;

    // 0x141fef694: adc r8d, 0
    *(bytes<0>*)<sym> = t737;

    // 0x141fef69b: cmp r14, r10
    *(bytes<0>*)<sym> = t738;

    // 0x141fef69e: sbb r8d, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x141fef6b9: mov qword ptr [r14 + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v8157;

    // 0x141fef6bd: add r8d, 0x1568ec9f
    *(bytes<0>*)<sym> = t740;

    // 0x141fef72a: and ecx, 0x764d5d
    *(bytes<0>*)<sym> = t741;

    // 0x141fef730: cmp r13, r12
    *(bytes<0>*)<sym> = t742;

    // 0x141fef733: adc eax, 0
    *(bytes<0>*)<sym> = t743;

    // 0x141fef739: cmp r13, r11
    *(bytes<0>*)<sym> = t744;

    // 0x141fef73c: sbb eax, ecx
    *(bytes<0>*)<sym> = t745;

    // 0x141fef73e: add eax, 0x3b26ae
    *(bytes<0>*)<sym> = t746;

    // 0x141fef7be: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8559;

    // 0x141fef80d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t747;
    *(uint8_t*)0x7fff001fedb6 = t748;
    *(uint8_t*)0x7fff001fedb5 = t749;
    *(uint8_t*)0x7fff001fedb4 = t750;
    *(uint8_t*)0x7fff001fedb3 = t751;
    *(uint8_t*)0x7fff001fedb2 = t752;
    *(uint8_t*)0x7fff001fedb1 = t753;
    *(uint64_t*)0x7fff001fedb0 = v8676;

    // 0x141fef8c7: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t754;
    *(uint8_t*)0x7fff001fee46 = t755;
    *(uint8_t*)0x7fff001fee45 = t756;
    *(uint8_t*)0x7fff001fee44 = t757;
    *(uint8_t*)0x7fff001fee43 = t758;
    *(uint8_t*)0x7fff001fee42 = t759;
    *(uint8_t*)0x7fff001fee41 = t760;
    *(uint64_t*)0x7fff001fee40 = v8849;

    // 0x141fef8cb: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t761;
    *(uint8_t*)0x7fff001fee4e = t762;
    *(uint8_t*)0x7fff001fee4d = t763;
    *(uint8_t*)0x7fff001fee4c = t764;
    *(uint8_t*)0x7fff001fee4b = t765;
    *(uint8_t*)0x7fff001fee4a = t766;
    *(uint8_t*)0x7fff001fee49 = t767;
    *(uint64_t*)0x7fff001fee48 = v7992;

    // 0x141fef8d0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t768;
    *(uint8_t*)0x7fff001fee76 = t769;
    *(uint8_t*)0x7fff001fee75 = t770;
    *(uint8_t*)0x7fff001fee74 = t771;
    *(uint8_t*)0x7fff001fee73 = t772;
    *(uint8_t*)0x7fff001fee72 = t773;
    *(uint8_t*)0x7fff001fee71 = t774;
    *(uint64_t*)0x7fff001fee70 = v8540;

    // 0x141fef8d9: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t775;
    *(uint8_t*)0x7fff001fee96 = t776;
    *(uint8_t*)0x7fff001fee95 = t777;
    *(uint8_t*)0x7fff001fee94 = t778;
    *(uint8_t*)0x7fff001fee93 = t779;
    *(uint8_t*)0x7fff001fee92 = t780;
    *(uint8_t*)0x7fff001fee91 = t781;
    *(uint64_t*)0x7fff001fee90 = v8884;

    // 0x141fef8de: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t782;
    *(uint8_t*)0x7fff001feece = t783;
    *(uint8_t*)0x7fff001feecd = t784;
    *(uint8_t*)0x7fff001feecc = t785;
    *(uint8_t*)0x7fff001feecb = t786;
    *(uint8_t*)0x7fff001feeca = t787;
    *(uint8_t*)0x7fff001feec9 = t788;
    *(uint64_t*)0x7fff001feec8 = v8787;

    // 0x141fef8e9: and ecx, eax
    *(bytes<0>*)<sym> = t789;

    // 0x141fef951: cmp r10, r14
    *(bytes<0>*)<sym> = 0xfffffff80a0391a6;

    // 0x141fef961: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141fef967: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t790;
    *(uint8_t*)0x7fff001feeee = t791;
    *(uint8_t*)0x7fff001feeed = t792;
    *(uint8_t*)0x7fff001feeec = t793;
    *(uint8_t*)0x7fff001feeeb = t794;
    *(uint8_t*)0x7fff001feeea = t795;
    *(uint8_t*)0x7fff001feee9 = t796;
    *(uint64_t*)0x7fff001feee8 = v8998;

    // 0x141fef98a: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t797;
    *(uint8_t*)0x7fff001fef2e = t798;
    *(uint8_t*)0x7fff001fef2d = t799;
    *(uint8_t*)0x7fff001fef2c = t800;
    *(uint8_t*)0x7fff001fef2b = t801;
    *(uint8_t*)0x7fff001fef2a = t802;
    *(uint8_t*)0x7fff001fef29 = t803;
    *(uint64_t*)0x7fff001fef28 = v9136;

    // 0x141fef992: mov eax, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t631;

    // 0x141fef99b: mov ecx, eax
    *(bytes<0>*)<sym> = t804;

    // 0x141fef9b2: movzx ecx, cl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x141fefa2d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9346;

    // 0x141fefa46: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t807;
    *(uint8_t*)0x7fff001fef96 = t808;
    *(uint8_t*)0x7fff001fef95 = t809;
    *(uint8_t*)0x7fff001fef94 = t810;
    *(uint8_t*)0x7fff001fef93 = t811;
    *(uint8_t*)0x7fff001fef92 = t812;
    *(uint8_t*)0x7fff001fef91 = t813;
    *(uint64_t*)0x7fff001fef90 = v9379;

    // 0x141fefa86: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t814;
    *(uint8_t*)0x7fff001fef9e = t815;
    *(uint8_t*)0x7fff001fef9d = t816;
    *(uint8_t*)0x7fff001fef9c = t817;
    *(uint8_t*)0x7fff001fef9b = t818;
    *(uint8_t*)0x7fff001fef9a = t819;
    *(uint8_t*)0x7fff001fef99 = t820;
    *(uint64_t*)0x7fff001fef98 = v9441;

    // 0x141fefb50: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t821;
    *(uint8_t*)0x7fff001fefb6 = t822;
    *(uint8_t*)0x7fff001fefb5 = t823;
    *(uint8_t*)0x7fff001fefb4 = t824;
    *(uint8_t*)0x7fff001fefb3 = t825;
    *(uint8_t*)0x7fff001fefb2 = t826;
    *(uint8_t*)0x7fff001fefb1 = t827;
    *(uint64_t*)0x7fff001fefb0 = v9705;

    // 0x141fefc19: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t828;
    *(uint8_t*)0x7fff001fefde = t829;
    *(uint8_t*)0x7fff001fefdd = t830;
    *(uint8_t*)0x7fff001fefdc = t831;
    *(uint8_t*)0x7fff001fefdb = t832;
    *(uint8_t*)0x7fff001fefda = t833;
    *(uint8_t*)0x7fff001fefd9 = t834;
    *(uint64_t*)0x7fff001fefd8 = v9884;

    // 0x141fefc72: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v9971;

    // 0x1403a8694: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x86;
    *(uint64_t*)0x7fff001fee38 = 0x1403a8699;

    // 0x1403a86a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x86;
    *(uint64_t*)0x7fff001feff8 = 0x1403a86a5;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feff7 = t835;
    *(uint8_t*)0x7fff001feff6 = t836;
    *(uint8_t*)0x7fff001feff5 = t837;
    *(uint8_t*)0x7fff001feff4 = t838;
    *(uint8_t*)0x7fff001feff3 = t839;
    *(uint8_t*)0x7fff001feff2 = t840;
    *(uint8_t*)0x7fff001feff1 = t841;
    *(uint64_t*)0x7fff001feff0 = v10208;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fefef = t842;
    *(uint8_t*)0x7fff001fefee = t843;
    *(uint8_t*)0x7fff001fefed = t844;
    *(uint8_t*)0x7fff001fefec = t845;
    *(uint8_t*)0x7fff001fefeb = t846;
    *(uint8_t*)0x7fff001fefea = t847;
    *(uint8_t*)0x7fff001fefe9 = t848;
    *(uint64_t*)0x7fff001fefe8 = v10184;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t849;
    *(uint8_t*)0x7fff001fefe6 = t850;
    *(uint8_t*)0x7fff001fefe5 = t851;
    *(uint8_t*)0x7fff001fefe4 = t852;
    *(uint8_t*)0x7fff001fefe3 = t853;
    *(uint8_t*)0x7fff001fefe2 = t854;
    *(uint8_t*)0x7fff001fefe1 = t855;
    *(uint64_t*)0x7fff001fefe0 = v10192;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fefdf = t856;
    *(uint8_t*)0x7fff001fefde = t857;
    *(uint8_t*)0x7fff001fefdd = t858;
    *(uint8_t*)0x7fff001fefdc = t859;
    *(uint8_t*)0x7fff001fefdb = t860;
    *(uint8_t*)0x7fff001fefda = t861;
    *(uint8_t*)0x7fff001fefd9 = t862;
    *(uint64_t*)0x7fff001fefd8 = v10224;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t863;
    *(uint8_t*)0x7fff001fefd6 = t864;
    *(uint8_t*)0x7fff001fefd5 = t865;
    *(uint8_t*)0x7fff001fefd4 = t866;
    *(uint8_t*)0x7fff001fefd3 = t867;
    *(uint8_t*)0x7fff001fefd2 = t868;
    *(uint8_t*)0x7fff001fefd1 = t869;
    *(uint64_t*)0x7fff001fefd0 = v10222;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0xc;
    *(uint8_t*)0x7fff001fefa9 = 0xce;
    *(uint64_t*)0x7fff001fefa8 = 0x1400cce46;

    // 0xff2c8ef23668b2ae: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t870;
    *(uint8_t*)0xff2c8ef23668b2ae = t870;

    // 0xff2c8ef23668b2b0: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t871;
    *(uint8_t*)0xff2c8ef23668b2ae = t871;

    // 0xff2c8ef23668b2b2: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t872;
    *(uint8_t*)0xff2c8ef23668b2ae = t872;

    // 0xff2c8ef23668b2b4: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t873;
    *(uint8_t*)0xff2c8ef23668b2ae = t873;

    // 0xff2c8ef23668b2b6: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t874;
    *(uint8_t*)0xff2c8ef23668b2ae = t874;

    // 0xff2c8ef23668b2b8: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t875;
    *(uint8_t*)0xff2c8ef23668b2ae = t875;

    // 0xff2c8ef23668b2ba: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t876;
    *(uint8_t*)0xff2c8ef23668b2ae = t876;

    // 0xff2c8ef23668b2bc: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t877;
    *(uint8_t*)0xff2c8ef23668b2ae = t877;

    // 0xff2c8ef23668b2be: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t878;
    *(uint8_t*)0xff2c8ef23668b2ae = t878;

    // 0xff2c8ef23668b2c0: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t879;
    *(uint8_t*)0xff2c8ef23668b2ae = t879;

    // 0xff2c8ef23668b2c2: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t880;
    *(uint8_t*)0xff2c8ef23668b2ae = t880;

    // 0xff2c8ef23668b2c4: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t881;
    *(uint8_t*)0xff2c8ef23668b2ae = t881;

    // 0xff2c8ef23668b2c6: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t882;
    *(uint8_t*)0xff2c8ef23668b2ae = t882;

    // 0xff2c8ef23668b2c8: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t883;
    *(uint8_t*)0xff2c8ef23668b2ae = t883;

    // 0xff2c8ef23668b2ca: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t884;
    *(uint8_t*)0xff2c8ef23668b2ae = t884;

    // 0xff2c8ef23668b2cc: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t885;
    *(uint8_t*)0xff2c8ef23668b2ae = t885;

    // 0xff2c8ef23668b2ce: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t886;
    *(uint8_t*)0xff2c8ef23668b2ae = t886;

    // 0xff2c8ef23668b2d0: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t887;
    *(uint8_t*)0xff2c8ef23668b2ae = t887;

    // 0xff2c8ef23668b2d2: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t888;
    *(uint8_t*)0xff2c8ef23668b2ae = t888;

    // 0xff2c8ef23668b2d4: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t889;
    *(uint8_t*)0xff2c8ef23668b2ae = t889;

    // 0xff2c8ef23668b2d6: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t890;
    *(uint8_t*)0xff2c8ef23668b2ae = t890;

    // 0xff2c8ef23668b2d8: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t891;
    *(uint8_t*)0xff2c8ef23668b2ae = t891;

    // 0xff2c8ef23668b2da: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t892;
    *(uint8_t*)0xff2c8ef23668b2ae = t892;

    // 0xff2c8ef23668b2dc: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t893;
    *(uint8_t*)0xff2c8ef23668b2ae = t893;

    // 0xff2c8ef23668b2de: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t894;
    *(uint8_t*)0xff2c8ef23668b2ae = t894;

    // 0xff2c8ef23668b2e0: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t895;
    *(uint8_t*)0xff2c8ef23668b2ae = t895;

    // 0xff2c8ef23668b2e2: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t896;
    *(uint8_t*)0xff2c8ef23668b2ae = t896;

    // 0xff2c8ef23668b2e4: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t897;
    *(uint8_t*)0xff2c8ef23668b2ae = t897;

    // 0xff2c8ef23668b2e6: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t898;
    *(uint8_t*)0xff2c8ef23668b2ae = t898;

    // 0xff2c8ef23668b2e8: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t899;
    *(uint8_t*)0xff2c8ef23668b2ae = t899;

    // 0xff2c8ef23668b2ea: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t900;
    *(uint8_t*)0xff2c8ef23668b2ae = t900;

    // 0xff2c8ef23668b2ec: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t901;
    *(uint8_t*)0xff2c8ef23668b2ae = t901;

    // 0xff2c8ef23668b2ee: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t902;
    *(uint8_t*)0xff2c8ef23668b2ae = t902;

    // 0xff2c8ef23668b2f0: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t903;
    *(uint8_t*)0xff2c8ef23668b2ae = t903;

    // 0xff2c8ef23668b2f2: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t904;
    *(uint8_t*)0xff2c8ef23668b2ae = t904;

    // 0xff2c8ef23668b2f4: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t905;
    *(uint8_t*)0xff2c8ef23668b2ae = t905;

    // 0xff2c8ef23668b2f6: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t906;
    *(uint8_t*)0xff2c8ef23668b2ae = t906;

    // 0xff2c8ef23668b2f8: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t907;
    *(uint8_t*)0xff2c8ef23668b2ae = t907;

    // 0xff2c8ef23668b2fa: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t908;
    *(uint8_t*)0xff2c8ef23668b2ae = t908;

    // 0xff2c8ef23668b2fc: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t909;
    *(uint8_t*)0xff2c8ef23668b2ae = t909;

    // 0xff2c8ef23668b2fe: add byte ptr [rax], al
    *(uint8_t*)0xff2c8ef23668b2ae = t910;
    *(uint8_t*)0xff2c8ef23668b2ae = t910;
```
