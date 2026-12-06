# Devirtualized pseudocode — chain driver_1403ab3c6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ab3c6` |
| seed | `0x116407850fa047e9` |
| insns_emulated | `3983` |
| expected_insns | `1472` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1403 |
| raw mem_writes | 6476 |
| stmts after lifting | 3135 |
| constant-only writes before fold | 1340 |
| constant-only writes after fold  | 1340 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 867 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ec
```

## CSE common sub-expressions

```
    t1 = (v3391 >> 0x20)
    t2 = (v3358 & v3416)
    t3 = (v3345 >> 0x21)
    t4 = zext<?>(v3447)
    t5 = (v3360 & v3416)
    t6 = (v3471 << 0x21)
    t7 = (v3587 | v3456)
    t8 = (v3620 - v3612)
    t9 = (v3630 + v3622)
   t10 = (v3675 ^ v3673)
   t11 = (v3677 * v3673)
   t12 = (v3688 >> 0x3c)
   t13 = (v3697 >> 0x20)
   t14 = (v3699 >> (zext<64>(extract<7:0>(v3690)) & 0x3f))
   t15 = (v3715 ^ v3713)
   t16 = (v3717 * v3713)
   t17 = (v3728 >> 0x3c)
   t18 = (v3737 >> 0x20)
   t19 = (v3739 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t20 = (v3706 ^ v3684)
   t21 = (v3753 * v3673)
   t22 = (v3746 ^ v3724)
   t23 = (v3764 * v3713)
   t24 = (v3777 ^ v3775)
   t25 = (v3779 * v3775)
   t26 = (v3790 >> 0x3c)
   t27 = (v3799 >> 0x20)
   t28 = (v3801 >> (zext<64>(extract<7:0>(v3792)) & 0x3f))
   t29 = (v3808 ^ v3786)
   t30 = (v3815 * v3775)
   t31 = (v3822 ^ v3760)
   t32 = (v3835 ^ v3833)
   t33 = (v3848 * v3833)
   t34 = (v3859 >> 0x3c)
   t35 = (v3868 >> 0x20)
   t36 = (v3870 >> (zext<64>(extract<7:0>(v3861)) & 0x3f))
   t37 = (v3884 ^ v3826)
   t38 = (v3877 ^ v3855)
   t39 = (v3893 * v3833)
   t40 = (v3900 ^ v3760)
   t41 = (v3911 ^ v3904)
   t42 = (v3771 ^ v3760)
   t43 = (v3938 + v3920)
   t44 = (v3913 | v3886)
   t45 = concat(0x0, ((v3960 == 1) ? 0x1 : 0x0))
   t46 = (v3518 ^ v3964)
   t47 = (v3966 * v3964)
   t48 = (v3977 >> 0x3c)
   t49 = (v3986 >> 0x20)
   t50 = (v3988 >> (zext<64>(extract<7:0>(v3979)) & 0x3f))
   t51 = (v3995 ^ v3973)
   t52 = (v4002 * v3964)
   t53 = (v4009 ^ v3760)
   t54 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t55 = (v4045 ^ v4041)
   t56 = (v4047 * v4041)
   t57 = (v4058 >> 0x3c)
   t58 = (v4067 >> 0x20)
   t59 = (v4069 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t60 = zext<?>(v4098)
   t61 = (v4076 ^ v4054)
   t62 = (v4117 * v4041)
   t63 = (v4130 ^ v4128)
   t64 = (v4132 * v4128)
   t65 = (v4143 >> 0x3c)
   t66 = (v4152 >> 0x20)
   t67 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t68 = (v4161 ^ v4139)
   t69 = (v4168 * v4128)
   t70 = (v4175 ^ v4124)
   t71 = (v4188 ^ v4186)
   t72 = (v4190 * v4186)
   t73 = (v4201 >> 0x3c)
   t74 = (v4210 >> 0x20)
   t75 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t76 = (v4226 ^ v4179)
   t77 = (v4219 ^ v4197)
   t78 = (v4248 * v4186)
   t79 = (v4255 ^ v4124)
   t80 = (v4268 ^ v4266)
   t81 = (v4283 * v4266)
   t82 = (v4294 >> 0x3c)
   t83 = (v4303 >> 0x20)
   t84 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t85 = (v4319 ^ v4259)
   t86 = (v4312 ^ v4290)
   t87 = (v4339 * v4266)
   t88 = (v4346 ^ v4124)
   t89 = (v4357 ^ v4350)
   t90 = (v3940 * v4099)
   t91 = (v4394 - v4366)
   t92 = (v4321 | v4235)
   t93 = (v4408 | v4359)
   t94 = concat(0x0, ((v4420 == 1) ? 0x1 : 0x0))
   t95 = (v4448 ^ v4446)
   t96 = (v4450 * v4446)
   t97 = (v4461 >> 0x3c)
   t98 = (v4470 >> 0x20)
   t99 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
  t100 = (v4479 ^ v4457)
  t101 = (v4486 * v4446)
  t102 = (v4493 ^ v4124)
  t103 = (v4497 - v4504)
  t104 = (v4520 + v4512)
  t105 = (v4576 - v4504)
  t106 = (v4920 - v4504)
  t107 = (v4946 + v4938)
  t108 = (v4504 + v3479)
  t109 = (v4980 + v4972)
  t110 = (v5026 - v5028)
  t111 = (v5064 - v5028)
  t112 = (v5148 - v5150)
  t113 = (v5152 + v5139)
  t114 = (v5168 + v5160)
  t115 = (v5201 - v5150)
  t116 = (v4359 | v4321)
  t117 = (v5269 | v4228)
  t118 = concat(0xfea2a02239fe5e, ((v5294 == 0) ? 0x1 : 0x0))
  t119 = concat(0xfea2a02239fe5e, (((v5294 == 0) ? 0x1 : 0x0) | 0x1))
  t120 = zext<?>(v5313)
  t121 = (v5261 * v5327)
  t122 = (v5334 + v3215)
  t123 = (v5359 + v5361)
  t124 = (v5363 - v5249)
  t125 = (v5371 * v5338)
  t126 = (v5379 + v5024)
  t127 = (v5402 - v5404)
  t128 = (v5437 * v5439)
  t129 = (v5499 & v5495)
  t130 = (v5501 + v5501)
  t131 = (v5495 + v5497)
  t132 = (v5516 - v5508)
  t133 = (v5524 & v5534)
  t134 = (v5526 & v5534)
  t135 = (v5550 >> 0x27)
  t136 = (v5497 >> 0x26)
  t137 = zext<?>(v5566)
  t138 = concat(0x0, (((~(v5583) & ~(v5587)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5608)
  t140 = zext<?>(v5711)
  t141 = zext<?>(v5720)
  t142 = zext<?>(v5729)
  t143 = (v5730 << 0x27)
  t144 = (v5738 | v5543)
  t145 = (v5752 - v5745)
  t146 = (v5754 * v5327)
  t147 = (v5762 + v5745)
  t148 = (v5787 - v5794)
  t149 = (v5804 + v5796)
  t150 = (v5745 - v5839)
  t151 = (v5189 - v5839)
  t152 = (v5900 + v3920)
  t153 = (v5902 * v5910)
  t154 = (v4913 - v5912)
  t155 = (v5924 + v5916)
  t156 = (v5912 + v3479)
  t157 = (v5942 + v5934)
  t158 = (v5977 * v5910)
  t159 = (v5983 * v5910)
  t160 = (v5989 + v5985)
  t161 = (v6011 + v6003)
  t162 = (v6033 + v6025)
  t163 = (v6055 + v6047)
  t164 = (v5979 + v3522)
  t165 = (v6109 + v6101)
  t166 = (v6111 + v5626)
  t167 = concat(0x0, ((v6253 == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((~(v6283) & ~(v6287)) == 1) ? 0x1 : 0x0))
  t169 = (v6302 ^ v6240)
  t170 = (v6313 + v6304)
  t171 = (v6329 + v6321)
  t172 = (v6331 * v6289)
  t173 = (v6438 ^ v6240)
  t174 = (v6457 - v6440)
  t175 = (v6507 + v6459)
  t176 = (v6747 ^ v6240)
  t177 = (v6767 - v6749)
  t178 = (v6434 + v6769)
  t179 = zext<?>(v6926)
  t180 = concat(extract<63:8>(v6927), extract<7:0>(v6240))
  t181 = (v6963 + v6440)
  t182 = (v6979 + v6971)
  t183 = concat(0x0, (0x1 & extract<7:0>(v6240)))
  t184 = concat(0x0, ((0x1 & extract<7:0>(v6240)) ^ 0x1))
  t185 = zext<?>(v7025)
  t186 = (v6509 * v7026)
  t187 = (v6981 + v7028)
  t188 = (v7043 * v7051)
  t189 = (v7057 ^ v6240)
  t190 = concat(0x0, (((~(v7079) & ~(v7083)) == 1) ? 0x1 : 0x0))
  t191 = (v7093 - v7061)
  t192 = (v7120 + v7112)
  t193 = (v7130 ^ v7059)
  t194 = (v6449 - v7132)
  t195 = (v7147 + v7139)
  t196 = (v7159 + v7132)
  t197 = (v7122 * v7087)
  t198 = (v7167 - v7061)
  t199 = (v7181 - v7177)
  t200 = (v7197 + v7189)
  t201 = (v7149 * v7026)
  t202 = (v7199 + v7207)
  t203 = (v7061 + v7091)
  t204 = (v7219 + v7177)
  t205 = (v7211 * v7051)
  t206 = (v7227 + v7235)
  t207 = (v7275 * v7087)
  t208 = (v7402 ^ v7059)
  t209 = (v7421 - v7404)
  t210 = (v7423 + v7413)
  t211 = (v7423 + v7093)
  t212 = (v7694 ^ v7059)
  t213 = (v7682 - v7698)
  t214 = (v7713 + v7705)
  t215 = (v7686 - v7723)
  t216 = (v7723 + v7404)
  t217 = (v7715 * v7026)
  t218 = (v7747 + v7743)
  t219 = (v7727 * v7175)
  t220 = (v7698 - v7735)
  t221 = (v7761 - v7757)
  t222 = (v7749 + v7769)
  t223 = (v7735 + v7091)
  t224 = (v7785 + v7757)
  t225 = (v7777 * v7801)
  t226 = (v7793 + v7803)
  t227 = (v7815 ^ v7696)
  t228 = (v7828 + v7817)
  t229 = (v7882 + v7836)
  t230 = (v7909 ^ v7905)
  t231 = (v7911 * v7905)
  t232 = (v7922 >> 0x3c)
  t233 = (v7931 >> 0x20)
  t234 = (v7933 >> (zext<64>(extract<7:0>(v7924)) & 0x3f))
  t235 = (v7940 ^ v7918)
  t236 = (v7967 * v7905)
  t237 = (v7980 ^ v7978)
  t238 = (v7982 * v7978)
  t239 = (v7993 >> 0x3c)
  t240 = (v8002 >> 0x20)
  t241 = (v8004 >> (zext<64>(extract<7:0>(v7995)) & 0x3f))
  t242 = (v8011 ^ v7989)
  t243 = (v8018 * v7978)
  t244 = (v7974 ^ v8025)
  t245 = (v8036 ^ v8029)
  t246 = (v8047 ^ v8045)
  t247 = (v8049 * v8045)
  t248 = (v8060 >> 0x3c)
  t249 = (v8069 >> 0x20)
  t250 = (v8071 >> (zext<64>(extract<7:0>(v8062)) & 0x3f))
  t251 = (v8078 ^ v8056)
  t252 = (v8085 * v8045)
  t253 = (v8092 ^ v8025)
  t254 = (v8105 ^ v8103)
  t255 = (v8107 * v8103)
  t256 = (v8118 >> 0x3c)
  t257 = (v8127 >> 0x20)
  t258 = (v8129 >> (zext<64>(extract<7:0>(v8120)) & 0x3f))
  t259 = (v8143 ^ v8096)
  t260 = (v8145 | v8038)
  t261 = (v8136 ^ v8114)
  t262 = (v8159 * v8103)
  t263 = (v8166 ^ v8025)
  t264 = (v8177 ^ v8170)
  t265 = (v7884 * v7801)
  t266 = zext<?>(v8225)
  t267 = zext<?>(v8230)
  t268 = (v8240 * v8231)
  t269 = (v8179 | v8152)
  t270 = concat(0x0, ((v8264 == 1) ? 0x1 : 0x0))
  t271 = (v7907 ^ v8270)
  t272 = (v8272 * v8270)
  t273 = (v8283 >> 0x3c)
  t274 = (v8292 >> 0x20)
  t275 = (v8294 >> (zext<64>(extract<7:0>(v8285)) & 0x3f))
  t276 = zext<?>(v8308)
  t277 = (v8301 ^ v8279)
  t278 = (v8327 * v8270)
  t279 = (v8334 ^ v8025)
  t280 = (v8248 + v8208)
  t281 = (v8364 - v8356)
  t282 = (v8374 + v8366)
  t283 = (v8376 * v8309)
  t284 = (v8384 + v8356)
  t285 = zext<?>(v8585)
  t286 = concat(extract<63:8>(v8586), (extract<7:0>(v8212) & (((~(v6283) & ~(v6287)) == 1) ? 0x1 : 0x0)))
  t287 = (v8597 - v8388)
  t288 = zext<?>(v8608)
  t289 = (v8599 * v8609)
  t290 = concat(extract<63:8>(v8586), 0x0)
  t291 = (v8388 + v8622)
  t292 = (v8813 - v8811)
  t293 = (v8823 + v8815)
  t294 = concat(extract<63:8>(v8833), (v7024 & (((~(v6283) & ~(v6287)) == 1) ? 0x1 : 0x0)))
  t295 = -(v8811)
  t296 = (v8862 + v8854)
  t297 = (v8388 + v6162)
  t298 = (v8872 + v8622)
  t299 = (v8896 + v8888)
  t300 = zext<?>(v8907)
  t301 = (v8864 * v8908)
  t302 = (v8898 + v8910)
  t303 = (v8957 | v8231)
  t304 = zext<?>(v8987)
  t305 = concat(extract<63:8>(v8988), (extract<7:0>(v8985) ^ 0xfd))
  t306 = concat(extract<63:8>(v8988), ((extract<7:0>(v8985) ^ 0xfd) + 0xe8))
  t307 = (v8959 * v9016)
  t308 = -(v9018)
  t309 = (v9030 * v9038)
  t310 = (v9016 - v9018)
  t311 = (v9044 - v9040)
  t312 = (v9060 * v9014)
  t313 = (v9066 - v9018)
  t314 = (v9102 - v9040)
  t315 = (v9090 + v9040)
  t316 = (v9110 * v8914)
  t317 = (v9126 + v9134)
  t318 = zext<?>(v9146)
  t319 = concat(extract<63:8>(v9147), ~(extract<7:0>(v8985)))
  t320 = zext<?>(v9152)
  t321 = zext<?>(v9155)
  t322 = (v9156 | v6259)
  t323 = (v9170 - v9172)
  t324 = (v9163 | v9206)
  t325 = (v9174 * v9213)
  t326 = (v9242 + v9172)
  t327 = (v9265 * v9267)
  t328 = (v8231 | v9038)
  t329 = (v9283 | v8955)
  t330 = (v9275 * v9299)
  t331 = (v9321 - v9317)
  t332 = (v9329 * v8914)
  t333 = (v9345 + v9337)
  t334 = (v9290 | v9206)
  t335 = (v9387 * v9380)
  t336 = (v9393 + v9389)
  t337 = (v9395 * v6214)
  t338 = zext<?>(v9413)
  t339 = zext<?>(v9421)
  t340 = zext<?>(v9447)
  t341 = (v9464 >> 0x1f)
  t342 = zext<?>(v9493)
  t343 = zext<?>(v9496)
  t344 = concat(0x0, (((~(v9513) & ~(v9517)) == 1) ? 0x1 : 0x0))
  t345 = concat(0x0, (((~(v9530) & ~(v9534)) == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v9538)
  t347 = zext<?>(v9549)
  t348 = zext<?>(v9557)
  t349 = zext<?>(v9566)
  t350 = zext<?>(v9575)
  t351 = (v9567 << 0x1f)
  t352 = (v9597 >> 0x3e)
  t353 = concat(0x0, extract<7:0>(v9599))
  t354 = concat(0x0, (((~(v9624) & ~(v9628)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v9632)
  t356 = concat(extract<63:8>(v9633), ((v9646 == 1) ? 0x1 : 0x0))
  t357 = concat(0x0, ((((~(v9513) & ~(v9517)) == 1) ? 0x1 : 0x0) & ((v9646 == 1) ? 0x1 : 0x0)))
  t358 = concat(0x0, (((((~(v9513) & ~(v9517)) == 1) ? 0x1 : 0x0) & ((v9646 == 1) ? 0x1 : 0x0)) | (((~(v9624) & ~(v9628)) == 1) ? 0x1 : 0x0)))
  t359 = concat(extract<63:8>(v9698), (((~(v9666) & ~(v9670)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v9735)
  t361 = zext<?>(v9744)
  t362 = concat(extract<63:8>(v9745), ((v9758 == 1) ? 0x1 : 0x0))
  t363 = concat(0x0, (extract<7:0>(v9599) + (((((~(v9513) & ~(v9517)) == 1) ? 0x1 : 0x0) & ((v9646 == 1) ? 0x1 : 0x0)) | (((~(v9624) & ~(v9628)) == 1) ? 0x1 : 0x0))))
  t364 = concat(0x0, ((((~(v9530) & ~(v9534)) == 1) ? 0x1 : 0x0) & ((v9758 == 1) ? 0x1 : 0x0)))
  t365 = concat(0x0, (((((~(v9530) & ~(v9534)) == 1) ? 0x1 : 0x0) & ((v9758 == 1) ? 0x1 : 0x0)) | (((~(v9666) & ~(v9670)) == 1) ? 0x1 : 0x0)))
  t366 = concat(0x0, ((((((~(v9530) & ~(v9534)) == 1) ? 0x1 : 0x0) & ((v9758 == 1) ? 0x1 : 0x0)) | (((~(v9666) & ~(v9670)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9599)))
  t367 = concat(0x0, ((extract<7:0>(v9599) + (((((~(v9513) & ~(v9517)) == 1) ? 0x1 : 0x0) & ((v9646 == 1) ? 0x1 : 0x0)) | (((~(v9624) & ~(v9628)) == 1) ? 0x1 : 0x0))) - ((((((~(v9530) & ~(v9534)) == 1) ? 0x1 : 0x0) & ((v9758 == 1) ? 0x1 : 0x0)) | (((~(v9666) & ~(v9670)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9599))))
  t368 = (v9808 & v9590)
  t369 = zext<?>(v9818)
  t370 = (v9819 << 0x3e)
  t371 = (v9810 | v9821)
  t372 = (v9835 - v9828)
  t373 = (v9837 * v9845)
  t374 = (v9847 + v9828)
  t375 = (v9870 * v9872)
  t376 = (v9874 + v9878)
  t377 = (v9872 + v9878)
  t378 = (v9894 - v9890)
  t379 = (v9912 | v9910)
  t380 = (v9914 * v9902)
  t381 = (v9925 + v6749)
  t382 = (v9890 + v9927)
  t383 = (v9935 + v9921)
  t384 = (v9966 * v9845)
  t385 = (v9997 - v9828)
  t386 = (v9999 * v9845)
  t387 = (v10007 + v9828)
  t388 = (v9888 | v10064)
  t389 = (v10066 * v10073)
  t390 = (v10030 - v10075)
  t391 = (v10073 - v10075)
  t392 = (v10075 + v9927)
  t393 = (v10079 * v10103)
  t394 = (v10087 - v10105)
  t395 = (v10095 + v10105)
  t396 = (v10109 * v10125)
  t397 = (v10117 + v10127)
  t398 = (v10150 ^ v7696)
  t399 = (v10152 - v10159)
  t400 = (v10161 - v10048)
  t401 = (v10177 + v10169)
  t402 = (v10179 * v10064)
  t403 = (v10187 + v10048)
  t404 = (v10199 - v10191)
  t405 = (v10209 + v10201)
  t406 = (v10231 - v10223)
  t407 = (v10233 * v9910)
  t408 = (v10223 + v10159)
  t409 = (v10253 + v10245)
  t410 = (v10255 + v10241)
  t411 = (v10282 + v8338)
  t412 = (v10284 * v8309)
  t413 = (v10296 + v10298)
  t414 = (v10308 + v10300)
  t415 = (v10310 + v10292)
  t416 = (v10339 * v10064)
  t417 = (v10060 - v10347)
  t418 = (v10359 + v10351)
  t419 = (v10361 * v10103)
  t420 = (v10351 - v10369)
  t421 = (v10381 + v10373)
  t422 = (v10383 * v10125)
  t423 = (v10395 + v10347)
  t424 = (v10403 + v10369)
  t425 = (v10411 + v10391)
  t426 = (v10427 + v10419)
  t427 = (v10429 + v9674)
  t428 = (v10613 * v10611)
  t429 = (v10619 >> 0x20)
  t430 = (v10628 >> 0x3c)
  t431 = (v10621 >> (zext<64>(extract<7:0>(v10630)) & 0x3f))
  t432 = (v10637 ^ v10615)
  t433 = (v10646 * v10611)
  t434 = (v10653 ^ v10607)
  t435 = (v10609 << 0x30)
  t436 = (v10664 | v10503)
  t437 = (v10678 * v10657)
  t438 = -(v10680)
  t439 = (v10696 * v10657)
  t440 = (v10702 ^ v10607)
  t441 = (v10704 ^ v10698)
  t442 = (v10718 * v10657)
  t443 = (v10724 - v10720)
  t444 = extract<63:56>(v2048)
  t445 = extract<55:48>(v2048)
  t446 = extract<47:40>(v2048)
  t447 = extract<39:32>(v2048)
  t448 = extract<31:24>(v2048)
  t449 = extract<23:16>(v2048)
  t450 = extract<15:8>(v2048)
  t451 = extract<63:56>(v2050)
  t452 = extract<55:48>(v2050)
  t453 = extract<47:40>(v2050)
  t454 = extract<39:32>(v2050)
  t455 = extract<31:24>(v2050)
  t456 = extract<23:16>(v2050)
  t457 = extract<15:8>(v2050)
  t458 = extract<63:56>(v2054)
  t459 = extract<55:48>(v2054)
  t460 = extract<47:40>(v2054)
  t461 = extract<39:32>(v2054)
  t462 = extract<31:24>(v2054)
  t463 = extract<23:16>(v2054)
  t464 = extract<15:8>(v2054)
  t465 = extract<63:56>(v2058)
  t466 = extract<55:48>(v2058)
  t467 = extract<47:40>(v2058)
  t468 = extract<39:32>(v2058)
  t469 = extract<31:24>(v2058)
  t470 = extract<23:16>(v2058)
  t471 = extract<15:8>(v2058)
  t472 = extract<63:56>(v2056)
  t473 = extract<55:48>(v2056)
  t474 = extract<47:40>(v2056)
  t475 = extract<39:32>(v2056)
  t476 = extract<31:24>(v2056)
  t477 = extract<23:16>(v2056)
  t478 = extract<15:8>(v2056)
  t479 = extract<63:56>(v2051)
  t480 = extract<55:48>(v2051)
  t481 = extract<47:40>(v2051)
  t482 = extract<39:32>(v2051)
  t483 = extract<31:24>(v2051)
  t484 = extract<23:16>(v2051)
  t485 = extract<15:8>(v2051)
  t486 = extract<63:56>(v2053)
  t487 = extract<55:48>(v2053)
  t488 = extract<47:40>(v2053)
  t489 = extract<39:32>(v2053)
  t490 = extract<31:24>(v2053)
  t491 = extract<23:16>(v2053)
  t492 = extract<15:8>(v2053)
  t493 = extract<63:56>(v2055)
  t494 = extract<55:48>(v2055)
  t495 = extract<47:40>(v2055)
  t496 = extract<39:32>(v2055)
  t497 = extract<31:24>(v2055)
  t498 = extract<23:16>(v2055)
  t499 = extract<15:8>(v2055)
  t500 = extract<63:56>(v2057)
  t501 = extract<55:48>(v2057)
  t502 = extract<47:40>(v2057)
  t503 = extract<39:32>(v2057)
  t504 = extract<31:24>(v2057)
  t505 = extract<23:16>(v2057)
  t506 = extract<15:8>(v2057)
  t507 = extract<63:56>(v2403)
  t508 = extract<55:48>(v2403)
  t509 = extract<47:40>(v2403)
  t510 = extract<39:32>(v2403)
  t511 = extract<31:24>(v2403)
  t512 = extract<23:16>(v2403)
  t513 = extract<15:8>(v2403)
  t514 = extract<63:56>(v2059)
  t515 = extract<55:48>(v2059)
  t516 = extract<47:40>(v2059)
  t517 = extract<39:32>(v2059)
  t518 = extract<31:24>(v2059)
  t519 = extract<23:16>(v2059)
  t520 = extract<15:8>(v2059)
  t521 = extract<63:56>(v2049)
  t522 = extract<55:48>(v2049)
  t523 = extract<47:40>(v2049)
  t524 = extract<39:32>(v2049)
  t525 = extract<31:24>(v2049)
  t526 = extract<23:16>(v2049)
  t527 = extract<15:8>(v2049)
  t528 = extract<63:56>(v3324)
  t529 = extract<55:48>(v3324)
  t530 = extract<47:40>(v3324)
  t531 = extract<39:32>(v3324)
  t532 = extract<31:24>(v3324)
  t533 = extract<23:16>(v3324)
  t534 = extract<15:8>(v3324)
  t535 = (extract<31:0>(v3432) + zext<?>(v3441))
  t536 = extract<63:56>(v3492)
  t537 = extract<55:48>(v3492)
  t538 = extract<47:40>(v3492)
  t539 = extract<39:32>(v3492)
  t540 = extract<31:24>(v3492)
  t541 = extract<23:16>(v3492)
  t542 = extract<15:8>(v3492)
  t543 = extract<63:56>(v3505)
  t544 = extract<55:48>(v3505)
  t545 = extract<47:40>(v3505)
  t546 = extract<39:32>(v3505)
  t547 = extract<31:24>(v3505)
  t548 = extract<23:16>(v3505)
  t549 = extract<15:8>(v3505)
  t550 = extract<63:56>(v3535)
  t551 = extract<55:48>(v3535)
  t552 = extract<47:40>(v3535)
  t553 = extract<39:32>(v3535)
  t554 = extract<31:24>(v3535)
  t555 = extract<23:16>(v3535)
  t556 = extract<15:8>(v3535)
  t557 = extract<63:56>(v3548)
  t558 = extract<55:48>(v3548)
  t559 = extract<47:40>(v3548)
  t560 = extract<39:32>(v3548)
  t561 = extract<31:24>(v3548)
  t562 = extract<23:16>(v3548)
  t563 = extract<15:8>(v3548)
  t564 = extract<63:56>(v3563)
  t565 = extract<55:48>(v3563)
  t566 = extract<47:40>(v3563)
  t567 = extract<39:32>(v3563)
  t568 = extract<31:24>(v3563)
  t569 = extract<23:16>(v3563)
  t570 = extract<15:8>(v3563)
  t571 = extract<63:56>(v3561)
  t572 = extract<55:48>(v3561)
  t573 = extract<47:40>(v3561)
  t574 = extract<39:32>(v3561)
  t575 = extract<31:24>(v3561)
  t576 = extract<23:16>(v3561)
  t577 = extract<15:8>(v3561)
  t578 = extract<63:56>(v3594)
  t579 = extract<55:48>(v3594)
  t580 = extract<47:40>(v3594)
  t581 = extract<39:32>(v3594)
  t582 = extract<31:24>(v3594)
  t583 = extract<23:16>(v3594)
  t584 = extract<15:8>(v3594)
  t585 = extract<63:56>(v3518)
  t586 = extract<55:48>(v3518)
  t587 = extract<47:40>(v3518)
  t588 = extract<39:32>(v3518)
  t589 = extract<31:24>(v3518)
  t590 = extract<23:16>(v3518)
  t591 = extract<15:8>(v3518)
  t592 = extract<63:56>(v3920)
  t593 = extract<55:48>(v3920)
  t594 = extract<47:40>(v3920)
  t595 = extract<39:32>(v3920)
  t596 = extract<31:24>(v3920)
  t597 = extract<23:16>(v3920)
  t598 = extract<15:8>(v3920)
  t599 = (v4013 - v4020)
  t600 = (extract<31:0>(v4039) & extract<31:0>(v3962))
  t601 = extract<63:56>(v4099)
  t602 = extract<55:48>(v4099)
  t603 = extract<47:40>(v4099)
  t604 = extract<39:32>(v4099)
  t605 = extract<31:24>(v4098)
  t606 = extract<23:16>(v4098)
  t607 = extract<15:8>(v4098)
  t608 = extract<63:56>(v4228)
  t609 = extract<55:48>(v4228)
  t610 = extract<47:40>(v4228)
  t611 = extract<39:32>(v4228)
  t612 = extract<31:24>(v4228)
  t613 = extract<23:16>(v4228)
  t614 = extract<15:8>(v4228)
  t615 = extract<63:56>(v4043)
  t616 = extract<55:48>(v4043)
  t617 = extract<47:40>(v4043)
  t618 = extract<39:32>(v4043)
  t619 = extract<31:24>(v4043)
  t620 = extract<23:16>(v4043)
  t621 = extract<15:8>(v4043)
  t622 = extract<63:56>(v4321)
  t623 = extract<55:48>(v4321)
  t624 = extract<47:40>(v4321)
  t625 = extract<39:32>(v4321)
  t626 = extract<31:24>(v4321)
  t627 = extract<23:16>(v4321)
  t628 = extract<15:8>(v4321)
  t629 = extract<63:56>(v5005)
  t630 = extract<55:48>(v5005)
  t631 = extract<47:40>(v5005)
  t632 = extract<39:32>(v5005)
  t633 = extract<31:24>(v5005)
  t634 = extract<23:16>(v5005)
  t635 = extract<15:8>(v5005)
  t636 = (((v5294 == 0) ? 0x1 : 0x0) | 0x1)
  t637 = zext<?>(v5312)
  t638 = extract<63:56>(v5327)
  t639 = extract<55:48>(v5327)
  t640 = extract<47:40>(v5327)
  t641 = extract<39:32>(v5327)
  t642 = extract<31:24>(v5313)
  t643 = extract<23:16>(v5313)
  t644 = extract<15:8>(v5313)
  t645 = extract<63:56>(v5383)
  t646 = extract<55:48>(v5383)
  t647 = extract<47:40>(v5383)
  t648 = extract<39:32>(v5383)
  t649 = extract<31:24>(v5383)
  t650 = extract<23:16>(v5383)
  t651 = extract<15:8>(v5383)
  t652 = extract<63:56>(v5418)
  t653 = extract<55:48>(v5418)
  t654 = extract<47:40>(v5418)
  t655 = extract<39:32>(v5418)
  t656 = extract<31:24>(v5418)
  t657 = extract<23:16>(v5418)
  t658 = extract<15:8>(v5418)
  t659 = (extract<31:0>(v5559) & 0x12fc376)
  t660 = (v5543 - v5536)
  t661 = (extract<31:0>(v5589) | v5566)
  t662 = (v5536 - v5616)
  t663 = extract<63:56>(v5626)
  t664 = extract<55:48>(v5626)
  t665 = extract<47:40>(v5626)
  t666 = extract<39:32>(v5626)
  t667 = extract<31:24>(v5626)
  t668 = extract<23:16>(v5626)
  t669 = extract<15:8>(v5626)
  t670 = extract<63:56>(v5127)
  t671 = extract<55:48>(v5127)
  t672 = extract<47:40>(v5127)
  t673 = extract<39:32>(v5127)
  t674 = extract<31:24>(v5127)
  t675 = extract<23:16>(v5127)
  t676 = extract<15:8>(v5127)
  t677 = extract<63:56>(v5231)
  t678 = extract<55:48>(v5231)
  t679 = extract<47:40>(v5231)
  t680 = extract<39:32>(v5231)
  t681 = extract<31:24>(v5231)
  t682 = extract<23:16>(v5231)
  t683 = extract<15:8>(v5231)
  t684 = extract<63:56>(v5351)
  t685 = extract<55:48>(v5351)
  t686 = extract<47:40>(v5351)
  t687 = extract<39:32>(v5351)
  t688 = extract<31:24>(v5351)
  t689 = extract<23:16>(v5351)
  t690 = extract<15:8>(v5351)
  t691 = extract<63:56>(v5674)
  t692 = extract<55:48>(v5674)
  t693 = extract<47:40>(v5674)
  t694 = extract<39:32>(v5674)
  t695 = extract<31:24>(v5674)
  t696 = extract<23:16>(v5674)
  t697 = extract<15:8>(v5674)
  t698 = extract<63:56>(v5687)
  t699 = extract<55:48>(v5687)
  t700 = extract<47:40>(v5687)
  t701 = extract<39:32>(v5687)
  t702 = extract<31:24>(v5687)
  t703 = extract<23:16>(v5687)
  t704 = extract<15:8>(v5687)
  t705 = (extract<31:0>(v5552) + zext<?>(v5620))
  t706 = (v5711 - v5608)
  t707 = (v5720 + 0x197e1bb)
  t708 = extract<63:56>(v5766)
  t709 = extract<55:48>(v5766)
  t710 = extract<47:40>(v5766)
  t711 = extract<39:32>(v5766)
  t712 = extract<31:24>(v5766)
  t713 = extract<23:16>(v5766)
  t714 = extract<15:8>(v5766)
  t715 = extract<63:56>(v5820)
  t716 = extract<55:48>(v5820)
  t717 = extract<47:40>(v5820)
  t718 = extract<39:32>(v5820)
  t719 = extract<31:24>(v5820)
  t720 = extract<23:16>(v5820)
  t721 = extract<15:8>(v5820)
  t722 = extract<63:56>(v5881)
  t723 = extract<55:48>(v5881)
  t724 = extract<47:40>(v5881)
  t725 = extract<39:32>(v5881)
  t726 = extract<31:24>(v5881)
  t727 = extract<23:16>(v5881)
  t728 = extract<15:8>(v5881)
  t729 = extract<63:56>(v5958)
  t730 = extract<55:48>(v5958)
  t731 = extract<47:40>(v5958)
  t732 = extract<39:32>(v5958)
  t733 = extract<31:24>(v5958)
  t734 = extract<23:16>(v5958)
  t735 = extract<15:8>(v5958)
  t736 = extract<63:56>(v6135)
  t737 = extract<55:48>(v6135)
  t738 = extract<47:40>(v6135)
  t739 = extract<39:32>(v6135)
  t740 = extract<31:24>(v6135)
  t741 = extract<23:16>(v6135)
  t742 = extract<15:8>(v6135)
  t743 = extract<63:56>(v6162)
  t744 = extract<55:48>(v6162)
  t745 = extract<47:40>(v6162)
  t746 = extract<39:32>(v6162)
  t747 = extract<31:24>(v6162)
  t748 = extract<23:16>(v6162)
  t749 = extract<15:8>(v6162)
  t750 = extract<63:56>(v6175)
  t751 = extract<55:48>(v6175)
  t752 = extract<47:40>(v6175)
  t753 = extract<39:32>(v6175)
  t754 = extract<31:24>(v6175)
  t755 = extract<23:16>(v6175)
  t756 = extract<15:8>(v6175)
  t757 = extract<63:56>(v6188)
  t758 = extract<55:48>(v6188)
  t759 = extract<47:40>(v6188)
  t760 = extract<39:32>(v6188)
  t761 = extract<31:24>(v6188)
  t762 = extract<23:16>(v6188)
  t763 = extract<15:8>(v6188)
  t764 = extract<63:56>(v6201)
  t765 = extract<55:48>(v6201)
  t766 = extract<47:40>(v6201)
  t767 = extract<39:32>(v6201)
  t768 = extract<31:24>(v6201)
  t769 = extract<23:16>(v6201)
  t770 = extract<15:8>(v6201)
  t771 = extract<63:56>(v6214)
  t772 = extract<55:48>(v6214)
  t773 = extract<47:40>(v6214)
  t774 = extract<39:32>(v6214)
  t775 = extract<31:24>(v6214)
  t776 = extract<23:16>(v6214)
  t777 = extract<15:8>(v6214)
  t778 = (v6240 - v6242)
  t779 = (v6240 - v6272)
  t780 = extract<63:56>(v6356)
  t781 = extract<55:48>(v6356)
  t782 = extract<47:40>(v6356)
  t783 = extract<39:32>(v6356)
  t784 = extract<31:24>(v6356)
  t785 = extract<23:16>(v6356)
  t786 = extract<15:8>(v6356)
  t787 = extract<63:56>(v6382)
  t788 = extract<55:48>(v6382)
  t789 = extract<47:40>(v6382)
  t790 = extract<39:32>(v6382)
  t791 = extract<31:24>(v6382)
  t792 = extract<23:16>(v6382)
  t793 = extract<15:8>(v6382)
  t794 = extract<63:56>(v6395)
  t795 = extract<55:48>(v6395)
  t796 = extract<47:40>(v6395)
  t797 = extract<39:32>(v6395)
  t798 = extract<31:24>(v6395)
  t799 = extract<23:16>(v6395)
  t800 = extract<15:8>(v6395)
  t801 = extract<63:56>(v6408)
  t802 = extract<55:48>(v6408)
  t803 = extract<47:40>(v6408)
  t804 = extract<39:32>(v6408)
  t805 = extract<31:24>(v6408)
  t806 = extract<23:16>(v6408)
  t807 = extract<15:8>(v6408)
  t808 = extract<63:56>(v6421)
  t809 = extract<55:48>(v6421)
  t810 = extract<47:40>(v6421)
  t811 = extract<39:32>(v6421)
  t812 = extract<31:24>(v6421)
  t813 = extract<23:16>(v6421)
  t814 = extract<15:8>(v6421)
  t815 = extract<63:56>(v6749)
  t816 = extract<55:48>(v6749)
  t817 = extract<47:40>(v6749)
  t818 = extract<39:32>(v6749)
  t819 = extract<31:24>(v6749)
  t820 = extract<23:16>(v6749)
  t821 = extract<15:8>(v6749)
  t822 = extract<63:56>(v6769)
  t823 = extract<55:48>(v6769)
  t824 = extract<47:40>(v6769)
  t825 = extract<39:32>(v6769)
  t826 = extract<31:24>(v6769)
  t827 = extract<23:16>(v6769)
  t828 = extract<15:8>(v6769)
  t829 = extract<63:56>(v6788)
  t830 = extract<55:48>(v6788)
  t831 = extract<47:40>(v6788)
  t832 = extract<39:32>(v6788)
  t833 = extract<31:24>(v6788)
  t834 = extract<23:16>(v6788)
  t835 = extract<15:8>(v6788)
  t836 = extract<31:0>(v6240)
  t837 = ((0x1 & extract<7:0>(v6240)) ^ 0x1)
  t838 = zext<?>(v7024)
  t839 = extract<63:56>(v7026)
  t840 = extract<55:48>(v7026)
  t841 = extract<47:40>(v7026)
  t842 = extract<39:32>(v7026)
  t843 = extract<31:24>(v7025)
  t844 = extract<23:16>(v7025)
  t845 = extract<15:8>(v7025)
  t846 = (v7059 - v7068)
  t847 = extract<63:56>(v7696)
  t848 = extract<55:48>(v7696)
  t849 = extract<47:40>(v7696)
  t850 = extract<39:32>(v7696)
  t851 = extract<31:24>(v7696)
  t852 = extract<23:16>(v7696)
  t853 = extract<15:8>(v7696)
  t854 = extract<31:0>(v8212)
  t855 = (v8225 & extract<31:0>(v8228))
  t856 = (extract<31:0>(v8268) & extract<31:0>(v8228))
  t857 = extract<63:56>(v8309)
  t858 = extract<55:48>(v8309)
  t859 = extract<47:40>(v8309)
  t860 = extract<39:32>(v8309)
  t861 = extract<31:24>(v8308)
  t862 = extract<23:16>(v8308)
  t863 = extract<15:8>(v8308)
  t864 = extract<63:56>(v8338)
  t865 = extract<55:48>(v8338)
  t866 = extract<47:40>(v8338)
  t867 = extract<39:32>(v8338)
  t868 = extract<31:24>(v8338)
  t869 = extract<23:16>(v8338)
  t870 = extract<15:8>(v8338)
  t871 = (extract<7:0>(v8212) & (((~(v6283) & ~(v6287)) == 1) ? 0x1 : 0x0))
  t872 = zext<?>(v8607)
  t873 = extract<63:56>(v8609)
  t874 = extract<55:48>(v8609)
  t875 = extract<47:40>(v8609)
  t876 = extract<39:32>(v8609)
  t877 = extract<31:24>(v8608)
  t878 = extract<23:16>(v8608)
  t879 = extract<15:8>(v8608)
  t880 = extract<63:56>(v8190)
  t881 = extract<55:48>(v8190)
  t882 = extract<47:40>(v8190)
  t883 = extract<39:32>(v8190)
  t884 = extract<31:24>(v8190)
  t885 = extract<23:16>(v8190)
  t886 = extract<15:8>(v8190)
  t887 = (v7024 & (((~(v6283) & ~(v6287)) == 1) ? 0x1 : 0x0))
  t888 = zext<?>(v8906)
  t889 = extract<63:56>(v8916)
  t890 = extract<55:48>(v8916)
  t891 = extract<47:40>(v8916)
  t892 = extract<39:32>(v8916)
  t893 = extract<31:24>(v8916)
  t894 = extract<23:16>(v8916)
  t895 = extract<15:8>(v8916)
  t896 = extract<63:56>(v8959)
  t897 = extract<55:48>(v8959)
  t898 = extract<47:40>(v8959)
  t899 = extract<39:32>(v8959)
  t900 = extract<31:24>(v8959)
  t901 = extract<23:16>(v8959)
  t902 = extract<15:8>(v8959)
  t903 = extract<31:0>(v8985)
  t904 = ~(extract<7:0>(v8985))
  t905 = zext<?>(v9151)
  t906 = (v9152 & 0x1)
  t907 = extract<63:56>(v8914)
  t908 = extract<55:48>(v8914)
  t909 = extract<47:40>(v8914)
  t910 = extract<39:32>(v8914)
  t911 = extract<31:24>(v8907)
  t912 = extract<23:16>(v8907)
  t913 = extract<15:8>(v8907)
  t914 = extract<63:56>(v9213)
  t915 = extract<55:48>(v9213)
  t916 = extract<47:40>(v9213)
  t917 = extract<39:32>(v9213)
  t918 = extract<31:24>(v9213)
  t919 = extract<23:16>(v9213)
  t920 = extract<15:8>(v9213)
  t921 = extract<63:56>(v9206)
  t922 = extract<55:48>(v9206)
  t923 = extract<47:40>(v9206)
  t924 = extract<39:32>(v9206)
  t925 = extract<63:56>(v9246)
  t926 = extract<55:48>(v9246)
  t927 = extract<47:40>(v9246)
  t928 = extract<39:32>(v9246)
  t929 = extract<31:24>(v9246)
  t930 = extract<23:16>(v9246)
  t931 = extract<15:8>(v9246)
  t932 = extract<63:56>(v9299)
  t933 = extract<55:48>(v9299)
  t934 = extract<47:40>(v9299)
  t935 = extract<39:32>(v9299)
  t936 = extract<31:24>(v9299)
  t937 = extract<23:16>(v9299)
  t938 = extract<15:8>(v9299)
  t939 = extract<31:0>(v9411)
  t940 = (v9421 & 0x7fffffff)
  t941 = extract<31:0>(v9468)
  t942 = -(v9447)
  t943 = (v9493 + extract<31:0>(v9519))
  t944 = (v9538 & 0x7fffffff)
  t945 = (v9538 - v9496)
  t946 = (v9557 - extract<31:0>(v9536))
  t947 = (0x7fffffff & v9566)
  t948 = -(v9549)
  t949 = (extract<31:0>(v9468) + extract<31:0>(v9519))
  t950 = (v9632 & 0x7fffffff)
  t951 = (v9575 - v9549)
  t952 = extract<63:56>(v9674)
  t953 = extract<55:48>(v9674)
  t954 = extract<47:40>(v9674)
  t955 = extract<39:32>(v9674)
  t956 = extract<31:24>(v9674)
  t957 = extract<23:16>(v9674)
  t958 = extract<15:8>(v9674)
  t959 = extract<63:56>(v9138)
  t960 = extract<55:48>(v9138)
  t961 = extract<47:40>(v9138)
  t962 = extract<39:32>(v9138)
  t963 = extract<31:24>(v9138)
  t964 = extract<23:16>(v9138)
  t965 = extract<15:8>(v9138)
  t966 = extract<63:56>(v9698)
  t967 = extract<55:48>(v9698)
  t968 = extract<47:40>(v9698)
  t969 = extract<39:32>(v9698)
  t970 = extract<31:24>(v9698)
  t971 = extract<23:16>(v9698)
  t972 = extract<15:8>(v9698)
  t973 = extract<63:56>(v9349)
  t974 = extract<55:48>(v9349)
  t975 = extract<47:40>(v9349)
  t976 = extract<39:32>(v9349)
  t977 = extract<31:24>(v9349)
  t978 = extract<23:16>(v9349)
  t979 = extract<15:8>(v9349)
  t980 = extract<63:56>(v9403)
  t981 = extract<55:48>(v9403)
  t982 = extract<47:40>(v9403)
  t983 = extract<39:32>(v9403)
  t984 = extract<31:24>(v9403)
  t985 = extract<23:16>(v9403)
  t986 = extract<15:8>(v9403)
  t987 = (v9496 + extract<31:0>(v9536))
  t988 = -(v9735)
  t989 = (v9744 & 0x7fffffff)
  t990 = ((extract<7:0>(v9599) + (((((~(v9513) & ~(v9517)) == 1) ? 0x1 : 0x0) & ((v9646 == 1) ? 0x1 : 0x0)) | (((~(v9624) & ~(v9628)) == 1) ? 0x1 : 0x0))) - ((((((~(v9530) & ~(v9534)) == 1) ? 0x1 : 0x0) & ((v9758 == 1) ? 0x1 : 0x0)) | (((~(v9666) & ~(v9670)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9599)))
  t991 = zext<?>(v9817)
  t992 = extract<63:56>(v9851)
  t993 = extract<55:48>(v9851)
  t994 = extract<47:40>(v9851)
  t995 = extract<39:32>(v9851)
  t996 = extract<31:24>(v9851)
  t997 = extract<23:16>(v9851)
  t998 = extract<15:8>(v9851)
  t999 = extract<63:56>(v9943)
  t1000 = extract<55:48>(v9943)
  t1001 = extract<47:40>(v9943)
  t1002 = extract<39:32>(v9943)
  t1003 = extract<31:24>(v9943)
  t1004 = extract<23:16>(v9943)
  t1005 = extract<15:8>(v9943)
  t1006 = extract<63:56>(v9978)
  t1007 = extract<55:48>(v9978)
  t1008 = extract<47:40>(v9978)
  t1009 = extract<39:32>(v9978)
  t1010 = extract<31:24>(v9978)
  t1011 = extract<23:16>(v9978)
  t1012 = extract<15:8>(v9978)
  t1013 = extract<63:56>(v10011)
  t1014 = extract<55:48>(v10011)
  t1015 = extract<47:40>(v10011)
  t1016 = extract<39:32>(v10011)
  t1017 = extract<31:24>(v10011)
  t1018 = extract<23:16>(v10011)
  t1019 = extract<15:8>(v10011)
  t1020 = extract<63:56>(v10131)
  t1021 = extract<55:48>(v10131)
  t1022 = extract<47:40>(v10131)
  t1023 = extract<39:32>(v10131)
  t1024 = extract<31:24>(v10131)
  t1025 = extract<23:16>(v10131)
  t1026 = extract<15:8>(v10131)
  t1027 = extract<63:56>(v10263)
  t1028 = extract<55:48>(v10263)
  t1029 = extract<47:40>(v10263)
  t1030 = extract<39:32>(v10263)
  t1031 = extract<31:24>(v10263)
  t1032 = extract<23:16>(v10263)
  t1033 = extract<15:8>(v10263)
  t1034 = extract<63:56>(v10318)
  t1035 = extract<55:48>(v10318)
  t1036 = extract<47:40>(v10318)
  t1037 = extract<39:32>(v10318)
  t1038 = extract<31:24>(v10318)
  t1039 = extract<23:16>(v10318)
  t1040 = extract<15:8>(v10318)
  t1041 = extract<63:56>(v10485)
  t1042 = extract<55:48>(v10485)
  t1043 = extract<47:40>(v10485)
  t1044 = extract<39:32>(v10485)
  t1045 = extract<31:24>(v10485)
  t1046 = extract<23:16>(v10485)
  t1047 = extract<15:8>(v10485)
  t1048 = extract<63:56>(v10493)
  t1049 = extract<55:48>(v10493)
  t1050 = extract<47:40>(v10493)
  t1051 = extract<39:32>(v10493)
  t1052 = extract<31:24>(v10493)
  t1053 = extract<23:16>(v10493)
  t1054 = extract<15:8>(v10493)
  t1055 = extract<63:56>(v10525)
  t1056 = extract<55:48>(v10525)
  t1057 = extract<47:40>(v10525)
  t1058 = extract<39:32>(v10525)
  t1059 = extract<31:24>(v10525)
  t1060 = extract<23:16>(v10525)
  t1061 = extract<15:8>(v10525)
  t1062 = extract<63:56>(v10523)
  t1063 = extract<55:48>(v10523)
  t1064 = extract<47:40>(v10523)
  t1065 = extract<39:32>(v10523)
  t1066 = extract<31:24>(v10523)
  t1067 = extract<23:16>(v10523)
  t1068 = extract<15:8>(v10523)
  t1069 = extract<7:0>(v10671)
  t1070 = (0x2 * extract<7:0>(v10671))
  t1071 = (0x3 * extract<7:0>(v10671))
  t1072 = (0x4 * extract<7:0>(v10671))
  t1073 = (0x5 * extract<7:0>(v10671))
  t1074 = (0x6 * extract<7:0>(v10671))
  t1075 = (0x7 * extract<7:0>(v10671))
  t1076 = (0x8 * extract<7:0>(v10671))
  t1077 = (0x9 * extract<7:0>(v10671))
  t1078 = (0xa * extract<7:0>(v10671))
  t1079 = (0xb * extract<7:0>(v10671))
  t1080 = (0xc * extract<7:0>(v10671))
  t1081 = (0xd * extract<7:0>(v10671))
  t1082 = (0xe * extract<7:0>(v10671))
  t1083 = (0xf * extract<7:0>(v10671))
  t1084 = (0x10 * extract<7:0>(v10671))
  t1085 = (0x11 * extract<7:0>(v10671))
  t1086 = (0x12 * extract<7:0>(v10671))
  t1087 = (0x13 * extract<7:0>(v10671))
  t1088 = (0x14 * extract<7:0>(v10671))
  t1089 = (0x15 * extract<7:0>(v10671))
  t1090 = (0x16 * extract<7:0>(v10671))
  t1091 = (0x17 * extract<7:0>(v10671))
  t1092 = (0x18 * extract<7:0>(v10671))
  t1093 = (0x19 * extract<7:0>(v10671))
  t1094 = (0x1a * extract<7:0>(v10671))
  t1095 = (0x1b * extract<7:0>(v10671))
  t1096 = (0x1c * extract<7:0>(v10671))
  t1097 = (0x1d * extract<7:0>(v10671))
  t1098 = (0x1e * extract<7:0>(v10671))
  t1099 = (0x1f * extract<7:0>(v10671))
  t1100 = (0x20 * extract<7:0>(v10671))
  t1101 = (0x21 * extract<7:0>(v10671))
  t1102 = (0x22 * extract<7:0>(v10671))
  t1103 = (0x23 * extract<7:0>(v10671))
  t1104 = (0x24 * extract<7:0>(v10671))
  t1105 = (0x25 * extract<7:0>(v10671))
  t1106 = (0x26 * extract<7:0>(v10671))
  t1107 = (0x27 * extract<7:0>(v10671))
  t1108 = (0x28 * extract<7:0>(v10671))
  t1109 = (0x29 * extract<7:0>(v10671))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c30a19: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415f04ae: mov rbp, rsp
    rbp = v2770;

    // 0x1415f04b8: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1415f04c0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1415f04fc: mov r11, rdi
    r11 = v2841;

    // 0x1415f0520: mov rdi, rcx
    rdi = v2879;

    // 0x1415f0523: mov r8, rcx
    r8 = v2879;

    // 0x1415f0574: imul rcx, rdx
    rcx = v2914;

    // 0x1415f0578: imul rax, rdx
    rax = v2970;

    // 0x1415f0582: mov rax, r10
    rax = v2792;

    // 0x1415f05c0: add r8, rdi
    r8 = v2883;

    // 0x1415f05ca: sub rdx, rdi
    rdx = v3061;

    // 0x1415f05da: mov rdx, rax
    rdx = v3102;

    // 0x1415f05dd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1415f05e9: mov rax, rsi
    rax = v3112;

    // 0x1415f05f9: mov r8, rdi
    r8 = v3134;

    // 0x1415f05fc: mov r11, rdi
    r11 = v3134;

    // 0x1415f060e: add r8, rax
    r8 = v3136;

    // 0x1415f0663: mov rax, rsi
    rax = v3112;

    // 0x1415f066f: mov r9, r8
    r9 = v3166;

    // 0x1415f067a: add r8, rax
    r8 = v3287;

    // 0x1415f0680: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1415f068e: add r10, r10
    r10 = v3328;

    // 0x1415f0691: lea rax, [r8 + rdx]
    rax = v3324;

    // 0x1415f0695: mov r11, rdx
    r11 = v3324;

    // 0x1415f069f: mov rdx, rax
    rdx = v3343;

    // 0x1415f06a2: sub rax, r10
    rax = v3343;

    // 0x1415f06a9: mov r13, r8
    r13 = v3308;

    // 0x1415f06b3: mov r9, r11
    r9 = v3345;

    // 0x1415f06b6: shr r9, 0x20
    r9 = t1;

    // 0x1415f06ba: mov r10, r8
    r10 = v3308;

    // 0x1415f06d1: and rdx, r9
    rdx = t2;

    // 0x1415f06d4: shr r11, 0x21
    r11 = t3;

    // 0x1415f06db: adc r13d, r11d
    r13 = t4;

    // 0x1415f06de: and rax, r9
    rax = t5;

    // 0x1415f06e4: sbb r13d, r8d
    r13 = t4;

    // 0x1415f06e7: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1415f06ef: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x1415f06f8: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1415f0704: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1415f0709: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1415f0711: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1415f0720: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1415f072f: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1415f073b: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1415f0743: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1415f0756: shl r13, 0x21
    r13 = t6;

    // 0x1415f075a: or r13, rax
    r13 = t7;

    // 0x1415f0767: mov rax, r13
    rax = v3594;

    // 0x1415f076a: sub rax, rdi
    rax = t8;

    // 0x1415f0777: add rcx, rax
    rcx = t9;

    // 0x1415f078b: add rax, rcx
    rax = v3642;

    // 0x1415f079f: mov rdi, rsi
    rdi = v3518;

    // 0x1415f07a2: xor rdi, rdx
    rdi = t10;

    // 0x1415f07a5: imul rdi, rdx
    rdi = t11;

    // 0x1415f07a9: mov rcx, rdi
    rcx = v3684;

    // 0x1415f07ac: shr rcx, 0x3c
    rcx = t12;

    // 0x1415f07b0: mov rax, rdi
    rax = v3684;

    // 0x1415f07b3: shr rax, 0x20
    rax = t13;

    // 0x1415f07b7: shr rax, cl
    rax = t14;

    // 0x1415f07c4: mov r9, rsi
    r9 = v3518;

    // 0x1415f07c7: xor r9, r8
    r9 = t15;

    // 0x1415f07ca: imul r9, r8
    r9 = t16;

    // 0x1415f07ce: mov rcx, r9
    rcx = v3724;

    // 0x1415f07d1: shr rcx, 0x3c
    rcx = t17;

    // 0x1415f07d5: mov r10, r9
    r10 = v3724;

    // 0x1415f07d8: shr r10, 0x20
    r10 = t18;

    // 0x1415f07dc: shr r10, cl
    r10 = t19;

    // 0x1415f07df: xor rax, rdi
    rax = t20;

    // 0x1415f07e2: imul rax, rdx
    rax = t21;

    // 0x1415f07e6: xor r10, r9
    r10 = t22;

    // 0x1415f07e9: imul r10, r8
    r10 = t23;

    // 0x1415f07f7: mov r8, rsi
    r8 = v3518;

    // 0x1415f07fa: xor r8, rdi
    r8 = t24;

    // 0x1415f07fd: imul r8, rdi
    r8 = t25;

    // 0x1415f0801: mov rcx, r8
    rcx = v3786;

    // 0x1415f0804: shr rcx, 0x3c
    rcx = t26;

    // 0x1415f0808: mov rdx, r8
    rdx = v3786;

    // 0x1415f080b: shr rdx, 0x20
    rdx = t27;

    // 0x1415f080f: shr rdx, cl
    rdx = t28;

    // 0x1415f0812: xor rdx, r8
    rdx = t29;

    // 0x1415f0815: imul rdx, rdi
    rdx = t30;

    // 0x1415f0819: xor rdx, rax
    rdx = t31;

    // 0x1415f0826: mov r8, rsi
    r8 = v3518;

    // 0x1415f082d: xor r8, rdi
    r8 = t32;

    // 0x1415f0830: imul r8, rdi
    r8 = t33;

    // 0x1415f0834: mov rcx, r8
    rcx = v3855;

    // 0x1415f0837: shr rcx, 0x3c
    rcx = t34;

    // 0x1415f083b: mov r9, r8
    r9 = v3855;

    // 0x1415f083e: shr r9, 0x20
    r9 = t35;

    // 0x1415f0842: shr r9, cl
    r9 = t36;

    // 0x1415f084f: xor rcx, rdx
    rcx = t37;

    // 0x1415f0852: xor r9, r8
    r9 = t38;

    // 0x1415f0855: imul r9, rdi
    r9 = t39;

    // 0x1415f0859: xor r9, rax
    r9 = t40;

    // 0x1415f0866: xor rdi, r9
    rdi = t41;

    // 0x1415f0869: xor r10, rax
    r10 = t42;

    // 0x1415f087d: add rbx, r10
    rbx = t43;

    // 0x1415f0883: or rdi, rcx
    rdi = t44;

    // 0x1415f0886: sete r8b
    r8 = t45;

    // 0x1415f0894: xor rsi, rdi
    rsi = t46;

    // 0x1415f0897: imul rsi, rdi
    rsi = t47;

    // 0x1415f089b: mov rcx, rsi
    rcx = v3973;

    // 0x1415f089e: shr rcx, 0x3c
    rcx = t48;

    // 0x1415f08a2: mov r10, rsi
    r10 = v3973;

    // 0x1415f08a5: shr r10, 0x20
    r10 = t49;

    // 0x1415f08a9: shr r10, cl
    r10 = t50;

    // 0x1415f08ac: xor r10, rsi
    r10 = t51;

    // 0x1415f08af: imul r10, rdi
    r10 = t52;

    // 0x1415f08b3: xor r10, rax
    r10 = t53;

    // 0x1415f08c5: sete cl
    rcx = t54;

    // 0x1415f08c8: mov r14, rcx
    r14 = v4037;

    // 0x1415f08d5: mov r10, r11
    r10 = v3520;

    // 0x1415f08d8: mov r9, r11
    r9 = v3520;

    // 0x1415f08db: xor r9, rax
    r9 = t55;

    // 0x1415f08de: imul r9, rax
    r9 = t56;

    // 0x1415f08e2: mov rcx, r9
    rcx = v4054;

    // 0x1415f08e5: shr rcx, 0x3c
    rcx = t57;

    // 0x1415f08e9: mov rdi, r9
    rdi = v4054;

    // 0x1415f08ec: shr rdi, 0x20
    rdi = t58;

    // 0x1415f08f0: shr rdi, cl
    rdi = t59;

    // 0x1415f08fd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3215;

    // 0x1415f0905: and r14d, r8d
    r14 = t60;

    // 0x1415f090f: xor rdi, r9
    rdi = t61;

    // 0x1415f0912: imul rdi, rax
    rdi = t62;

    // 0x1415f0920: mov r8, r11
    r8 = v3520;

    // 0x1415f0923: xor r8, rax
    r8 = t63;

    // 0x1415f0926: imul r8, rax
    r8 = t64;

    // 0x1415f092a: mov rcx, r8
    rcx = v4139;

    // 0x1415f092d: shr rcx, 0x3c
    rcx = t65;

    // 0x1415f0931: mov rsi, r8
    rsi = v4139;

    // 0x1415f0934: shr rsi, 0x20
    rsi = t66;

    // 0x1415f0938: shr rsi, cl
    rsi = t67;

    // 0x1415f093b: xor rsi, r8
    rsi = t68;

    // 0x1415f093e: imul rsi, rax
    rsi = t69;

    // 0x1415f0942: xor rsi, rdi
    rsi = t70;

    // 0x1415f094f: mov r9, r11
    r9 = v3520;

    // 0x1415f0952: xor r9, r8
    r9 = t71;

    // 0x1415f0955: imul r9, r8
    r9 = t72;

    // 0x1415f0959: mov rcx, r9
    rcx = v4197;

    // 0x1415f095c: shr rcx, 0x3c
    rcx = t73;

    // 0x1415f0960: mov rax, r9
    rax = v4197;

    // 0x1415f0963: shr rax, 0x20
    rax = t74;

    // 0x1415f0967: shr rax, cl
    rax = t75;

    // 0x1415f0974: xor rcx, rsi
    rcx = t76;

    // 0x1415f0977: mov r11, rcx
    r11 = v4228;

    // 0x1415f0981: xor rax, r9
    rax = t77;

    // 0x1415f0984: imul rax, r8
    rax = t78;

    // 0x1415f0988: xor rax, rdi
    rax = t79;

    // 0x1415f0995: mov r8, r10
    r8 = v4043;

    // 0x1415f0998: mov r15, r10
    r15 = v4043;

    // 0x1415f09a2: xor r8, rsi
    r8 = t80;

    // 0x1415f09a5: imul r8, rsi
    r8 = t81;

    // 0x1415f09a9: mov rcx, r8
    rcx = v4290;

    // 0x1415f09ac: shr rcx, 0x3c
    rcx = t82;

    // 0x1415f09b0: mov r9, r8
    r9 = v4290;

    // 0x1415f09b3: shr r9, 0x20
    r9 = t83;

    // 0x1415f09b7: shr r9, cl
    r9 = t84;

    // 0x1415f09c4: xor rdx, rax
    rdx = t85;

    // 0x1415f09ce: xor r9, r8
    r9 = t86;

    // 0x1415f09d1: imul r9, rsi
    r9 = t87;

    // 0x1415f09d5: xor r9, rdi
    r9 = t88;

    // 0x1415f09e2: xor r13, r9
    r13 = t89;

    // 0x1415f09e5: imul rbx, r14
    rbx = t90;

    // 0x1415f09e9: mov r10, qword ptr [rbp - 0x28]
    r10 = v2794;

    // 0x1415f09f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2841;

    // 0x1415f0a04: sub rax, rbx
    rax = t91;

    // 0x1415f0a0b: or rdx, r11
    rdx = t92;

    // 0x1415f0a0e: or rdx, r13
    rdx = t93;

    // 0x1415f0a16: sete cl
    rcx = t94;

    // 0x1415f0a1b: mov r11, rcx
    r11 = v4426;

    // 0x1415f0a2c: mov r8, r15
    r8 = v4270;

    // 0x1415f0a2f: xor r8, rsi
    r8 = t95;

    // 0x1415f0a32: imul r8, rsi
    r8 = t96;

    // 0x1415f0a36: mov rcx, r8
    rcx = v4457;

    // 0x1415f0a39: shr rcx, 0x3c
    rcx = t97;

    // 0x1415f0a3d: mov r9, r8
    r9 = v4457;

    // 0x1415f0a40: shr r9, 0x20
    r9 = t98;

    // 0x1415f0a44: shr r9, cl
    r9 = t99;

    // 0x1415f0a47: xor r9, r8
    r9 = t100;

    // 0x1415f0a4a: imul r9, rsi
    r9 = t101;

    // 0x1415f0a4e: xor r9, rdi
    r9 = t102;

    // 0x1415f0a51: add rax, rbx
    rax = v4366;

    // 0x1415f0a54: sub r9, rax
    r9 = t103;

    // 0x1415f0a61: add rdx, r9
    rdx = t104;

    // 0x1415f0a72: mov r14, qword ptr [rbp - 0x40]
    r14 = v3112;

    // 0x1415f0a76: mov r8, r14
    r8 = v4536;

    // 0x1415f0a79: xor r8, rsi
    r8 = v4534;

    // 0x1415f0a80: mov rcx, r8
    rcx = v4547;

    // 0x1415f0a87: mov rdi, r8
    rdi = v4547;

    // 0x1415f0a9b: sub r15, rax
    r15 = t105;

    // 0x1415f0a9e: sub r15, rdx
    r15 = v4578;

    // 0x1415f0ab2: mov r9, r14
    r9 = v4536;

    // 0x1415f0ab5: xor r9, r8
    r9 = v4605;

    // 0x1415f0abc: mov rcx, r9
    rcx = v4616;

    // 0x1415f0ac3: mov rsi, r9
    rsi = v4616;

    // 0x1415f0ae1: mov r9, r14
    r9 = v4536;

    // 0x1415f0ae4: mov rbx, r14
    rbx = v4536;

    // 0x1415f0ae7: xor r9, r8
    r9 = v4663;

    // 0x1415f0aee: mov rcx, r9
    rcx = v4676;

    // 0x1415f0af5: mov r11, r9
    r11 = v4676;

    // 0x1415f0b26: mov r14, qword ptr [rbp - 8]
    r14 = v2822;

    // 0x1415f0b46: mov r9, rbx
    r9 = v4667;

    // 0x1415f0b49: xor r9, r8
    r9 = v4767;

    // 0x1415f0b50: mov rcx, r9
    rcx = v4778;

    // 0x1415f0b57: mov r11, r9
    r11 = v4778;

    // 0x1415f0b82: mov r9, r8
    r9 = v4849;

    // 0x1415f0b8f: mov r11, rbx
    r11 = v4667;

    // 0x1415f0b92: xor r11, r8
    r11 = v4853;

    // 0x1415f0b99: mov rcx, r11
    rcx = v4864;

    // 0x1415f0ba0: mov r14, r11
    r14 = v4864;

    // 0x1415f0ba7: shr r14, cl
    r14 = v4879;

    // 0x1415f0bbb: mov rcx, r14
    rcx = v4913;

    // 0x1415f0bbe: sub rcx, rax
    rcx = t106;

    // 0x1415f0bc1: sub rcx, rdx
    rcx = v4922;

    // 0x1415f0bc4: sub rcx, r15
    rcx = v4930;

    // 0x1415f0bd1: add rsi, rcx
    rsi = t107;

    // 0x1415f0bd4: add rax, qword ptr [rbp - 0x60]
    rax = t108;

    // 0x1415f0bd8: add rax, rdx
    rax = v4956;

    // 0x1415f0bdb: add rax, r15
    rax = v4964;

    // 0x1415f0be8: add rcx, rax
    rcx = t109;

    // 0x1415f0bf3: add rcx, rsi
    rcx = v4982;

    // 0x1415f0bfa: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2932;

    // 0x1415f0c01: mov rax, rbx
    rax = v5024;

    // 0x1415f0c04: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3492;

    // 0x1415f0c08: sub rax, rcx
    rax = t110;

    // 0x1415f0c0b: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4426;

    // 0x1415f0c0f: or rdx, qword ptr [rbp - 0x48]
    rdx = v4376;

    // 0x1415f0c17: mov rdi, rdx
    rdi = v5040;

    // 0x1415f0c1e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3548;

    // 0x1415f0c22: sub r11, rcx
    r11 = t111;

    // 0x1415f0c25: add rcx, rax
    rcx = v5028;

    // 0x1415f0c28: sub r11, rax
    r11 = v5066;

    // 0x1415f0c2f: mov rsi, r9
    rsi = v4895;

    // 0x1415f0c32: mov r12, r10
    r12 = v4752;

    // 0x1415f0c39: or rsi, r10
    rsi = v4752;

    // 0x1415f0c40: add r11, rcx
    r11 = v5074;

    // 0x1415f0c4d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2794;

    // 0x1415f0c54: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x1415f0c5b: mov rcx, r9
    rcx = v5146;

    // 0x1415f0c5e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3505;

    // 0x1415f0c65: sub rcx, r10
    rcx = t112;

    // 0x1415f0c68: add rcx, rax
    rcx = t113;

    // 0x1415f0c75: add rax, rcx
    rax = t114;

    // 0x1415f0c96: mov rdi, r8
    rdi = v5189;

    // 0x1415f0c99: sub rdi, r10
    rdi = t115;

    // 0x1415f0c9c: sub rdi, rax
    rdi = v5203;

    // 0x1415f0ca3: add rdi, rax
    rdi = v5197;

    // 0x1415f0ca6: add rdi, r10
    rdi = v5150;

    // 0x1415f0ca9: mov rax, qword ptr [rbp - 0xe0]
    rax = v3134;

    // 0x1415f0cb3: mov r15, r9
    r15 = v5146;

    // 0x1415f0cca: or r13, qword ptr [rbp - 0x88]
    r13 = t116;

    // 0x1415f0cda: or r13, qword ptr [rbp - 0x90]
    r13 = t117;

    // 0x1415f0ce1: setne cl
    rcx = t118;

    // 0x1415f0ce4: or cl, dl
    rcx = t119;

    // 0x1415f0ce6: and cl, al
    rcx = t119;

    // 0x1415f0ce8: movzx eax, cl
    rax = t120;

    // 0x1415f0cef: or rax, rsi
    rax = v5314;

    // 0x1415f0cf2: imul r9, rax
    r9 = t121;

    // 0x1415f0cf6: mov rdx, rax
    rdx = v5327;

    // 0x1415f0cfd: add r9, qword ptr [rbp - 0x50]
    r9 = t122;

    // 0x1415f0d01: mov rax, qword ptr [rbp - 0x38]
    rax = v2895;

    // 0x1415f0d05: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3518;

    // 0x1415f0d09: add rax, rcx
    rax = t123;

    // 0x1415f0d0c: sub rax, r15
    rax = t124;

    // 0x1415f0d0f: imul rax, rdx
    rax = t125;

    // 0x1415f0d13: add rax, rbx
    rax = t126;

    // 0x1415f0d1a: mov rax, rcx
    rax = v5361;

    // 0x1415f0d1d: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3535;

    // 0x1415f0d24: sub rax, rcx
    rax = t127;

    // 0x1415f0d2b: add rax, rcx
    rax = v5404;

    // 0x1415f0d3c: mov r13, qword ptr [rbp - 0x98]
    r13 = v3594;

    // 0x1415f0d43: imul rax, r13
    rax = t128;

    // 0x1415f0d47: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3112;

    // 0x1415f0d4b: sub r13, rcx
    r13 = v5439;

    // 0x1415f0d52: sub rax, rcx
    rax = v5441;

    // 0x1415f0d55: add rcx, r13
    rcx = v5455;

    // 0x1415f0d58: sub rax, r13
    rax = v5459;

    // 0x1415f0d60: add rax, rcx
    rax = v5467;

    // 0x1415f0d6d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4043;

    // 0x1415f0d74: mov rbx, r10
    rbx = v5497;

    // 0x1415f0d77: and rbx, rdx
    rbx = t129;

    // 0x1415f0d7a: add rbx, rbx
    rbx = t130;

    // 0x1415f0d7d: add rdx, r10
    rdx = t131;

    // 0x1415f0d80: mov rsi, rdx
    rsi = v5516;

    // 0x1415f0d83: sub rdx, rbx
    rdx = t132;

    // 0x1415f0d90: and rsi, rbx
    rsi = t133;

    // 0x1415f0d93: and rdx, rbx
    rdx = t134;

    // 0x1415f0d96: mov rbx, r10
    rbx = v5497;

    // 0x1415f0d99: shr rbx, 0x27
    rbx = t135;

    // 0x1415f0d9d: shr r10, 0x26
    r10 = t136;

    // 0x1415f0da1: and r10d, 0x12fc376
    r10 = t137;

    // 0x1415f0dad: seta cl
    rcx = t138;

    // 0x1415f0db0: mov r13, qword ptr [rbp - 0x110]
    r13 = v3073;

    // 0x1415f0db7: mov r15, qword ptr [rbp - 0x100]
    r15 = v3234;

    // 0x1415f0dbe: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3654;

    // 0x1415f0dc9: or ecx, r10d
    rcx = t139;

    // 0x1415f0dd9: mov r10, qword ptr [rbp - 0x80]
    r10 = v5005;

    // 0x1415f0ddd: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1415f0df4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5383;

    // 0x1415f0dfd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5418;

    // 0x1415f0e11: adc ebx, 0
    rbx = t140;

    // 0x1415f0e14: sub ebx, ecx
    rbx = t141;

    // 0x1415f0e16: add ebx, 0x197e1bb
    rbx = t142;

    // 0x1415f0e1c: shl rbx, 0x27
    rbx = t143;

    // 0x1415f0e20: or rbx, rdx
    rbx = t144;

    // 0x1415f0e23: mov rax, qword ptr [rbp - 0x58]
    rax = v3548;

    // 0x1415f0e27: sub rax, rbx
    rax = t145;

    // 0x1415f0e2a: imul rax, qword ptr [rbp - 0x20]
    rax = t146;

    // 0x1415f0e2f: add rax, rbx
    rax = t147;

    // 0x1415f0e48: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3324;

    // 0x1415f0e4f: sub rax, rdx
    rax = t148;

    // 0x1415f0e5c: add rcx, rax
    rcx = t149;

    // 0x1415f0e5f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5116;

    // 0x1415f0e67: add rcx, rdx
    rcx = v5794;

    // 0x1415f0e72: mov rax, qword ptr [rbp - 0xf0]
    rax = v3563;

    // 0x1415f0e79: sub rbx, rax
    rbx = t150;

    // 0x1415f0e81: sub r8, rax
    r8 = t151;

    // 0x1415f0e84: add rax, rbx
    rax = v5839;

    // 0x1415f0e87: sub r8, rbx
    r8 = v5853;

    // 0x1415f0e8e: add r8, rax
    r8 = v5861;

    // 0x1415f0ea3: add rax, qword ptr [rbp - 0xc8]
    rax = t152;

    // 0x1415f0eaa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4099;

    // 0x1415f0eb1: imul rax, rsi
    rax = t153;

    // 0x1415f0eb5: sub r14, rax
    r14 = t154;

    // 0x1415f0ec2: add rcx, r14
    rcx = t155;

    // 0x1415f0ec5: add rax, qword ptr [rbp - 0x60]
    rax = t156;

    // 0x1415f0ed3: add rdx, rax
    rdx = t157;

    // 0x1415f0ed6: mov r9, qword ptr [rbp - 8]
    r9 = v4895;

    // 0x1415f0ede: add rdx, rcx
    rdx = v5944;

    // 0x1415f0ef3: imul rax, rsi
    rax = t158;

    // 0x1415f0f01: imul rdx, rsi
    rdx = t159;

    // 0x1415f0f0f: add rcx, rdx
    rcx = t160;

    // 0x1415f0f17: sub rdx, rcx
    rdx = v5985;

    // 0x1415f0f24: add rsi, rdx
    rsi = t161;

    // 0x1415f0f2c: sub rdx, rsi
    rdx = v6003;

    // 0x1415f0f39: add rdi, rdx
    rdi = t162;

    // 0x1415f0f41: sub rdx, rdi
    rdx = v6025;

    // 0x1415f0f4e: add r8, rdx
    r8 = t163;

    // 0x1415f0f55: add rax, qword ptr [rbp - 0x108]
    rax = t164;

    // 0x1415f0f5c: add rax, rcx
    rax = v6069;

    // 0x1415f0f5f: add rax, rsi
    rax = v6077;

    // 0x1415f0f62: add rax, rdi
    rax = v6085;

    // 0x1415f0f65: add rax, r8
    rax = v6093;

    // 0x1415f0f72: add rcx, rax
    rcx = t165;

    // 0x1415f0f75: add rcx, r10
    rcx = t166;

    // 0x1415f0f7f: pop rbp
    rbp = v2057;

    // 0x1421e18cf: mov rbp, rsp
    rbp = v6140;

    // 0x1421e18d9: mov rax, qword ptr [r12]
    rax = v5626;

    // 0x1421e18e1: mov rax, qword ptr [r12 + 8]
    rax = v5127;

    // 0x1421e18ed: mov rax, qword ptr [r12 + 0x30]
    rax = v5231;

    // 0x1421e18f6: mov rax, qword ptr [r12 + 0x48]
    rax = v5351;

    // 0x1421e18ff: mov rax, qword ptr [r12 + 0x50]
    rax = v5674;

    // 0x1421e190b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1421e1917: mov rsi, qword ptr [r12 + 0x198]
    rsi = v5958;

    // 0x1421e192e: setb al
    rax = t167;

    // 0x1421e1944: seta al
    rax = t168;

    // 0x1421e1955: xor rcx, rsi
    rcx = t169;

    // 0x1421e1962: add rdx, rcx
    rdx = t170;

    // 0x1421e196f: add rcx, rdx
    rcx = t171;

    // 0x1421e1972: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1421e197e: imul rcx, rax
    rcx = t172;

    // 0x1421e1982: mov rax, qword ptr [r12 + 0xe8]
    rax = v5687;

    // 0x1421e1991: mov rax, qword ptr [r12 + 0xf0]
    rax = v5487;

    // 0x1421e199d: mov rax, qword ptr [r12 + 0xf8]
    rax = v5766;

    // 0x1421e19ac: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1421e19bb: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1421e19ca: mov rax, qword ptr [r12 + 0x158]
    rax = v5820;

    // 0x1421e19d6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v5881;

    // 0x1421e19ec: xor r15, rsi
    r15 = t173;

    // 0x1421e19f9: mov r10, r13
    r10 = v6449;

    // 0x1421e19fc: sub r10, r15
    r10 = t174;

    // 0x1421e1a09: mov rbx, rax
    rbx = v6436;

    // 0x1421e1a0c: xor rbx, r11
    rbx = v6467;

    // 0x1421e1a13: mov rcx, rbx
    rcx = v6478;

    // 0x1421e1a1a: mov rdi, rbx
    rdi = v6478;

    // 0x1421e1a2e: add r9, r10
    r9 = t175;

    // 0x1421e1a42: mov r11, rax
    r11 = v6436;

    // 0x1421e1a45: xor r11, r10
    r11 = v6528;

    // 0x1421e1a4c: mov rcx, r11
    rcx = v6539;

    // 0x1421e1a53: mov rbx, r11
    rbx = v6539;

    // 0x1421e1a7e: mov r14, rax
    r14 = v6436;

    // 0x1421e1a81: xor r14, rbx
    r14 = v6595;

    // 0x1421e1a88: mov rcx, r14
    rcx = v6606;

    // 0x1421e1a8f: mov r11, r14
    r11 = v6606;

    // 0x1421e1aad: mov r14, rax
    r14 = v6436;

    // 0x1421e1ab0: xor r14, rbx
    r14 = v6653;

    // 0x1421e1ab7: mov rcx, r14
    rcx = v6664;

    // 0x1421e1ac5: mov r12, r14
    r12 = v6664;

    // 0x1421e1b00: xor r11, rsi
    r11 = t176;

    // 0x1421e1b14: sub r10, r11
    r10 = t177;

    // 0x1421e1b1e: add rdx, r10
    rdx = t178;

    // 0x1421e1b2e: mov rdi, rax
    rdi = v6436;

    // 0x1421e1b35: mov r10, rax
    r10 = v6436;

    // 0x1421e1b75: mov r10d, esi
    r10 = t179;

    // 0x1421e1b78: xor r10b, al
    r10 = t180;

    // 0x1421e1b87: mov r12, qword ptr [rbp - 0x58]
    r12 = v6339;

    // 0x1421e1b8b: mov r14, r12
    r14 = v6959;

    // 0x1421e1b91: add r14, r15
    r14 = t181;

    // 0x1421e1b9e: add rcx, r14
    rcx = t182;

    // 0x1421e1bab: and al, r10b
    rax = t183;

    // 0x1421e1bae: xor al, r11b
    rax = t184;

    // 0x1421e1bb1: movzx edx, al
    rdx = t185;

    // 0x1421e1bb4: imul r9, rdx
    r9 = t186;

    // 0x1421e1bbc: add rcx, r9
    rcx = t187;

    // 0x1421e1bbf: mov r14, qword ptr [rbp - 8]
    r14 = v6289;

    // 0x1421e1bc3: imul rcx, r14
    rcx = t188;

    // 0x1421e1bd1: mov rax, rsi
    rax = v6240;

    // 0x1421e1bd4: xor r9, rsi
    r9 = t189;

    // 0x1421e1be6: seta sil
    rsi = t190;

    // 0x1421e1bea: mov rdi, rsi
    rdi = v7085;

    // 0x1421e1bed: mov r11, r8
    r11 = v6311;

    // 0x1421e1bf0: mov r15, qword ptr [rbp - 0x18]
    r15 = v6227;

    // 0x1421e1bfb: sub r11, r9
    r11 = t191;

    // 0x1421e1c08: add r10, r11
    r10 = t192;

    // 0x1421e1c15: xor r11, rax
    r11 = t193;

    // 0x1421e1c18: sub r13, r11
    r13 = t194;

    // 0x1421e1c25: add rbx, r13
    rbx = t195;

    // 0x1421e1c28: mov rsi, r12
    rsi = v6959;

    // 0x1421e1c2e: add rsi, r11
    rsi = t196;

    // 0x1421e1c31: mov r13, rdi
    r13 = v7087;

    // 0x1421e1c34: imul r10, rdi
    r10 = t197;

    // 0x1421e1c38: sub rsi, r9
    rsi = t198;

    // 0x1421e1c3b: sub rsi, r10
    rsi = t199;

    // 0x1421e1c48: add r11, rsi
    r11 = t200;

    // 0x1421e1c4b: imul rbx, rdx
    rbx = t201;

    // 0x1421e1c4f: add r11, rbx
    r11 = t202;

    // 0x1421e1c52: add r9, r15
    r9 = t203;

    // 0x1421e1c55: add r9, r10
    r9 = t204;

    // 0x1421e1c58: imul r11, r14
    r11 = t205;

    // 0x1421e1c5c: add r9, r11
    r9 = t206;

    // 0x1421e1c79: sub r8, rcx
    r8 = v6311;

    // 0x1421e1c7c: imul r8, rdi
    r8 = t207;

    // 0x1421e1c92: mov r9, r11
    r9 = v7298;

    // 0x1421e1c95: xor r9, rsi
    r9 = v7300;

    // 0x1421e1c9c: mov rcx, r9
    rcx = v7311;

    // 0x1421e1ca3: mov r8, r9
    r8 = v7311;

    // 0x1421e1cbe: mov r9, r11
    r9 = v7298;

    // 0x1421e1cc1: xor r9, rsi
    r9 = v7351;

    // 0x1421e1cc8: mov rcx, r9
    rcx = v7362;

    // 0x1421e1ccf: mov rbx, r9
    rbx = v7362;

    // 0x1421e1cea: xor r10, rax
    r10 = t208;

    // 0x1421e1d01: sub rsi, r10
    rsi = t209;

    // 0x1421e1d2a: mov r14, r11
    r14 = v7298;

    // 0x1421e1d2d: xor r14, rbx
    r14 = v7467;

    // 0x1421e1d34: mov rcx, r14
    rcx = v7478;

    // 0x1421e1d3b: mov r12, r14
    r12 = v7478;

    // 0x1421e1d6a: or rcx, r9
    rcx = v7447;

    // 0x1421e1d7a: mov r14, r11
    r14 = v7298;

    // 0x1421e1d7d: xor r14, r9
    r14 = v7570;

    // 0x1421e1d84: mov rcx, r14
    rcx = v7581;

    // 0x1421e1d8b: mov r12, r14
    r12 = v7581;

    // 0x1421e1dc2: mov r9, rcx
    r9 = v7662;

    // 0x1421e1dc9: mov rdx, rdi
    rdx = v7413;

    // 0x1421e1dcc: lea r14, [rsi + rdi]
    r14 = t210;

    // 0x1421e1dd0: add rsi, qword ptr [rbp - 0x10]
    rsi = t211;

    // 0x1421e1dde: mov rbx, rax
    rbx = v7059;

    // 0x1421e1de1: xor rcx, rax
    rcx = t212;

    // 0x1421e1de4: sub rdx, rcx
    rdx = t213;

    // 0x1421e1df1: add rdi, rdx
    rdi = t214;

    // 0x1421e1df4: imul r14, r9
    r14 = v7684;

    // 0x1421e1df8: sub rsi, r14
    rsi = t215;

    // 0x1421e1dfb: add r14, r10
    r14 = t216;

    // 0x1421e1dfe: imul rdi, qword ptr [rbp - 0x20]
    rdi = t217;

    // 0x1421e1e0d: add r9, rdi
    r9 = t218;

    // 0x1421e1e10: imul rsi, r13
    rsi = t219;

    // 0x1421e1e14: sub rcx, r14
    rcx = t220;

    // 0x1421e1e17: sub rcx, rsi
    rcx = t221;

    // 0x1421e1e1a: add r9, rcx
    r9 = t222;

    // 0x1421e1e1d: add r14, r15
    r14 = t223;

    // 0x1421e1e20: add r14, rsi
    r14 = t224;

    // 0x1421e1e23: mov r15, qword ptr [rbp - 8]
    r15 = v6289;

    // 0x1421e1e27: imul r9, r15
    r9 = t225;

    // 0x1421e1e2b: add r14, r9
    r14 = t226;

    // 0x1421e1e38: xor rax, rbx
    rax = t227;

    // 0x1421e1e3b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6339;

    // 0x1421e1e3f: mov r13, qword ptr [rbp - 0x28]
    r13 = v6369;

    // 0x1421e1e43: sub rsi, r13
    rsi = v7824;

    // 0x1421e1e46: add rsi, rax
    rsi = t228;

    // 0x1421e1e53: xor r11, rdi
    r11 = v7844;

    // 0x1421e1e5a: mov rcx, r11
    rcx = v7853;

    // 0x1421e1e61: mov r9, r11
    r9 = v7853;

    // 0x1421e1e75: add r12, rsi
    r12 = t229;

    // 0x1421e1e7f: mov r11, r9
    r11 = v7899;

    // 0x1421e1e8c: mov rax, qword ptr [rbp - 0x30]
    rax = v6188;

    // 0x1421e1e90: mov rdi, rax
    rdi = v7907;

    // 0x1421e1e93: xor rdi, rsi
    rdi = t230;

    // 0x1421e1e96: imul rdi, rsi
    rdi = t231;

    // 0x1421e1e9a: mov rcx, rdi
    rcx = v7918;

    // 0x1421e1e9d: shr rcx, 0x3c
    rcx = t232;

    // 0x1421e1ea1: mov r9, rdi
    r9 = v7918;

    // 0x1421e1ea4: shr r9, 0x20
    r9 = t233;

    // 0x1421e1ea8: shr r9, cl
    r9 = t234;

    // 0x1421e1eae: mov rdx, r11
    rdx = v7947;

    // 0x1421e1eb8: xor r9, rdi
    r9 = t235;

    // 0x1421e1ebb: imul r9, rsi
    r9 = t236;

    // 0x1421e1ec9: mov r8, rax
    r8 = v7907;

    // 0x1421e1ecc: xor r8, rdi
    r8 = t237;

    // 0x1421e1ecf: imul r8, rdi
    r8 = t238;

    // 0x1421e1ed3: mov rcx, r8
    rcx = v7989;

    // 0x1421e1ed6: shr rcx, 0x3c
    rcx = t239;

    // 0x1421e1eda: mov rsi, r8
    rsi = v7989;

    // 0x1421e1edd: shr rsi, 0x20
    rsi = t240;

    // 0x1421e1ee1: shr rsi, cl
    rsi = t241;

    // 0x1421e1ee4: xor rsi, r8
    rsi = t242;

    // 0x1421e1ee7: imul rsi, rdi
    rsi = t243;

    // 0x1421e1eeb: xor r9, rsi
    r9 = t244;

    // 0x1421e1ef8: xor rdi, r9
    rdi = t245;

    // 0x1421e1f05: mov r10, rax
    r10 = v7907;

    // 0x1421e1f08: xor r10, r9
    r10 = t246;

    // 0x1421e1f0b: imul r10, r9
    r10 = t247;

    // 0x1421e1f0f: mov rcx, r10
    rcx = v8056;

    // 0x1421e1f12: shr rcx, 0x3c
    rcx = t248;

    // 0x1421e1f16: mov r8, r10
    r8 = v8056;

    // 0x1421e1f19: shr r8, 0x20
    r8 = t249;

    // 0x1421e1f1d: shr r8, cl
    r8 = t250;

    // 0x1421e1f20: xor r8, r10
    r8 = t251;

    // 0x1421e1f23: imul r8, r9
    r8 = t252;

    // 0x1421e1f27: xor r8, rsi
    r8 = t253;

    // 0x1421e1f34: mov r10, rax
    r10 = v7907;

    // 0x1421e1f37: xor r10, r9
    r10 = t254;

    // 0x1421e1f3a: imul r10, r9
    r10 = t255;

    // 0x1421e1f3e: mov rcx, r10
    rcx = v8114;

    // 0x1421e1f41: shr rcx, 0x3c
    rcx = t256;

    // 0x1421e1f45: mov r11, r10
    r11 = v8114;

    // 0x1421e1f48: shr r11, 0x20
    r11 = t257;

    // 0x1421e1f4c: shr r11, cl
    r11 = t258;

    // 0x1421e1f59: xor rcx, r8
    rcx = t259;

    // 0x1421e1f5c: or rcx, rdi
    rcx = t260;

    // 0x1421e1f5f: xor r11, r10
    r11 = t261;

    // 0x1421e1f62: imul r11, r9
    r11 = t262;

    // 0x1421e1f66: xor r11, rsi
    r11 = t263;

    // 0x1421e1f73: xor r9, r11
    r9 = t264;

    // 0x1421e1f76: imul r12, r15
    r12 = t265;

    // 0x1421e1f7a: add r12, r13
    r12 = v8186;

    // 0x1421e1f8a: imul r8, qword ptr [rbp - 0x50]
    r8 = v8200;

    // 0x1421e1f8f: mov r13, rbx
    r13 = v7696;

    // 0x1421e1f96: mov r11d, r13d
    r11 = t266;

    // 0x1421e1f99: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7087;

    // 0x1421e1f9d: and r11d, edx
    r11 = t267;

    // 0x1421e1fad: imul rdi, r11
    rdi = t268;

    // 0x1421e1fb4: or r9, rcx
    r9 = t269;

    // 0x1421e1fb7: sete r10b
    r10 = t270;

    // 0x1421e1fbb: mov rbx, r10
    rbx = v8266;

    // 0x1421e1fc8: xor rax, r9
    rax = t271;

    // 0x1421e1fcb: imul rax, r9
    rax = t272;

    // 0x1421e1fcf: mov rcx, rax
    rcx = v8279;

    // 0x1421e1fd2: shr rcx, 0x3c
    rcx = t273;

    // 0x1421e1fd6: mov r15, rax
    r15 = v8279;

    // 0x1421e1fd9: shr r15, 0x20
    r15 = t274;

    // 0x1421e1fdd: shr r15, cl
    r15 = t275;

    // 0x1421e1fe0: and ebx, edx
    rbx = t276;

    // 0x1421e1fe6: xor r15, rax
    r15 = t277;

    // 0x1421e1fe9: imul r15, r9
    r15 = t278;

    // 0x1421e1fed: xor r15, rsi
    r15 = t279;

    // 0x1421e1ff4: add rdi, r8
    rdi = t280;

    // 0x1421e1ff7: mov rcx, r15
    rcx = v8338;

    // 0x1421e1ffa: sub rcx, rdi
    rcx = t281;

    // 0x1421e2007: add r15, rcx
    r15 = t282;

    // 0x1421e200a: imul r15, rbx
    r15 = t283;

    // 0x1421e200e: add r15, rdi
    r15 = t284;

    // 0x1421e201b: mov r10, qword ptr [rbp - 0x68]
    r10 = v7247;

    // 0x1421e201f: mov rdi, r10
    rdi = v8398;

    // 0x1421e2022: xor rdi, rsi
    rdi = v8396;

    // 0x1421e2029: mov rcx, rdi
    rcx = v8409;

    // 0x1421e2030: mov rdx, rdi
    rdx = v8409;

    // 0x1421e2044: mov r9, r10
    r9 = v8398;

    // 0x1421e2047: mov rax, r10
    rax = v8398;

    // 0x1421e204a: xor r9, r8
    r9 = v8438;

    // 0x1421e2051: mov rcx, r9
    rcx = v8451;

    // 0x1421e2058: mov r10, r9
    r10 = v8451;

    // 0x1421e208a: mov r8, rax
    r8 = v8442;

    // 0x1421e208d: xor r8, rsi
    r8 = v8518;

    // 0x1421e2094: mov rcx, r8
    rcx = v8529;

    // 0x1421e209b: mov r9, r8
    r9 = v8529;

    // 0x1421e20bc: mov ebx, r13d
    rbx = t285;

    // 0x1421e20bf: mov r10, qword ptr [rbp - 8]
    r10 = v6289;

    // 0x1421e20c3: and bl, r10b
    rbx = t286;

    // 0x1421e20d0: sub rsi, r15
    rsi = t287;

    // 0x1421e20d3: movzx r8d, bl
    r8 = t288;

    // 0x1421e20db: imul rsi, r8
    rsi = t289;

    // 0x1421e20e2: sete bl
    rbx = t290;

    // 0x1421e20ef: mov r8, rax
    r8 = v8442;

    // 0x1421e20f2: mov r13, rax
    r13 = v8442;

    // 0x1421e20f5: xor r8, rdi
    r8 = v8635;

    // 0x1421e20fc: mov rcx, r8
    rcx = v8648;

    // 0x1421e2103: mov r9, r8
    r9 = v8648;

    // 0x1421e2122: and bl, r10b
    rbx = t290;

    // 0x1421e2125: mov r8, r10
    r8 = v8588;

    // 0x1421e2152: mov rdi, r13
    rdi = v8639;

    // 0x1421e2155: mov r14, r13
    r14 = v8639;

    // 0x1421e2158: xor rdi, rax
    rdi = v8740;

    // 0x1421e215f: mov rcx, rdi
    rcx = v8753;

    // 0x1421e2166: mov r9, rdi
    r9 = v8753;

    // 0x1421e2181: lea rax, [r15 + rsi]
    rax = t291;

    // 0x1421e2185: mov rcx, r9
    rcx = v8793;

    // 0x1421e2188: sub rcx, rax
    rcx = t292;

    // 0x1421e2195: add rdx, rcx
    rdx = t293;

    // 0x1421e2198: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7026;

    // 0x1421e219c: and dil, r8b
    rdi = t294;

    // 0x1421e21a3: neg rax
    rax = t295;

    // 0x1421e21a6: sub rax, rdx
    rax = v8846;

    // 0x1421e21b3: add rcx, rax
    rcx = t296;

    // 0x1421e21b6: add r15, qword ptr [rbp - 0x80]
    r15 = t297;

    // 0x1421e21ba: add r15, rsi
    r15 = t298;

    // 0x1421e21bd: add r15, rdx
    r15 = v8880;

    // 0x1421e21ca: add rax, r15
    rax = t299;

    // 0x1421e21cd: movzx edx, dil
    rdx = t300;

    // 0x1421e21d1: imul rcx, rdx
    rcx = t301;

    // 0x1421e21d5: mov r15, rdx
    r15 = v8908;

    // 0x1421e21d8: add rax, rcx
    rax = t302;

    // 0x1421e21df: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7662;

    // 0x1421e21e3: mov r9, qword ptr [rbp - 0x28]
    r9 = v6369;

    // 0x1421e2207: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8309;

    // 0x1421e220b: mov r13, rbx
    r13 = v8955;

    // 0x1421e220e: or r13, r11
    r13 = t303;

    // 0x1421e2215: sub rsi, r9
    rsi = v8951;

    // 0x1421e2218: mov r10, qword ptr [rbp - 0x60]
    r10 = v7696;

    // 0x1421e221c: mov ecx, r10d
    rcx = t304;

    // 0x1421e221f: xor cl, 0xfd
    rcx = t305;

    // 0x1421e2222: add cl, 0xe8
    rcx = t306;

    // 0x1421e2225: mov rdx, r14
    rdx = v8744;

    // 0x1421e222b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v6175;

    // 0x1421e2232: lea rcx, [rsi + r8]
    rcx = v9014;

    // 0x1421e2236: imul r13, rcx
    r13 = t307;

    // 0x1421e223a: add rdx, rsi
    rdx = v8977;

    // 0x1421e223d: sub rdx, r13
    rdx = t308;

    // 0x1421e2240: mov r14, qword ptr [rbp - 0x10]
    r14 = v8609;

    // 0x1421e2244: imul rdx, r14
    rdx = t309;

    // 0x1421e2248: sub rcx, r13
    rcx = t310;

    // 0x1421e224b: sub rcx, rdx
    rcx = t311;

    // 0x1421e2258: imul rdi, r8
    rdi = t312;

    // 0x1421e225c: add rdi, rsi
    rdi = v9062;

    // 0x1421e225f: sub rdi, r13
    rdi = t313;

    // 0x1421e2262: add r13, r9
    r13 = v9018;

    // 0x1421e2265: add r13, rax
    r13 = v9082;

    // 0x1421e226c: sub rdi, rcx
    rdi = v9074;

    // 0x1421e226f: sub rdi, rdx
    rdi = t314;

    // 0x1421e2272: add r13, rdx
    r13 = t315;

    // 0x1421e2275: add r13, rcx
    r13 = v9118;

    // 0x1421e2278: imul rdi, r15
    rdi = t316;

    // 0x1421e227c: add r13, rdi
    r13 = t317;

    // 0x1421e227f: mov eax, r10d
    rax = t318;

    // 0x1421e2282: not al
    rax = t319;

    // 0x1421e2284: movzx esi, al
    rsi = t320;

    // 0x1421e2287: and esi, 1
    rsi = t321;

    // 0x1421e228a: or rsi, qword ptr [rbp - 0x40]
    rsi = t322;

    // 0x1421e228e: mov rax, qword ptr [rbp - 0x30]
    rax = v6188;

    // 0x1421e2292: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6395;

    // 0x1421e2299: sub rax, rcx
    rax = t323;

    // 0x1421e229c: mov rdx, r15
    rdx = v8914;

    // 0x1421e22ad: or rdx, r12
    rdx = v9182;

    // 0x1421e22b0: or rsi, rdx
    rsi = t324;

    // 0x1421e22bb: imul rax, rsi
    rax = t325;

    // 0x1421e22bf: add rax, rcx
    rax = t326;

    // 0x1421e22d0: mov rax, qword ptr [rbp - 0x48]
    rax = v6201;

    // 0x1421e22d4: imul r9, rax
    r9 = t327;

    // 0x1421e22d8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7262;

    // 0x1421e22dc: sub rax, rcx
    rax = v9267;

    // 0x1421e22df: or r11, r14
    r11 = t328;

    // 0x1421e22e2: or r11, rbx
    r11 = t329;

    // 0x1421e22e5: mov rsi, r11
    rsi = v9290;

    // 0x1421e22e8: or rsi, r12
    rsi = v9297;

    // 0x1421e22ef: imul rax, rsi
    rax = t330;

    // 0x1421e22f3: sub r9, rcx
    r9 = v9269;

    // 0x1421e22f6: sub r9, rax
    r9 = t331;

    // 0x1421e22f9: add rax, rcx
    rax = v9317;

    // 0x1421e22fc: imul r9, r15
    r9 = t332;

    // 0x1421e2300: add r9, rax
    r9 = t333;

    // 0x1421e2303: mov rax, qword ptr [rbp - 0xa0]
    rax = v7645;

    // 0x1421e230a: or rax, qword ptr [rbp - 0xb8]
    rax = v7454;

    // 0x1421e2311: or r11, rdx
    r11 = t334;

    // 0x1421e2314: or r11, qword ptr [rbp - 0xb0]
    r11 = v9366;

    // 0x1421e231b: or r11, rax
    r11 = v9373;

    // 0x1421e2328: imul rax, r11
    rax = t335;

    // 0x1421e2336: add r12, rax
    r12 = t336;

    // 0x1421e2339: imul r12, qword ptr [rbp - 0xf0]
    r12 = t337;

    // 0x1421e2341: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7247;

    // 0x1421e2347: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6421;

    // 0x1421e234b: or eax, ecx
    rax = t338;

    // 0x1421e234d: lea r11d, [rsi + rcx]
    r11 = t339;

    // 0x1421e2351: mov r8, rcx
    r8 = v9411;

    // 0x1421e2354: mov edi, r11d
    rdi = t339;

    // 0x1421e2363: and edi, ecx
    rdi = t340;

    // 0x1421e236e: mov rdx, r8
    rdx = v9424;

    // 0x1421e2371: mov r14, r8
    r14 = v9424;

    // 0x1421e2374: shr rdx, 0x1f
    rdx = t341;

    // 0x1421e2378: mov rbx, rsi
    rbx = v9407;

    // 0x1421e2385: lea r8d, [rbx + rdx]
    r8 = t342;

    // 0x1421e2389: or ebx, edx
    rbx = t343;

    // 0x1421e238f: seta cl
    rcx = t344;

    // 0x1421e2397: seta al
    rax = t345;

    // 0x1421e239a: add r8d, ecx
    r8 = t346;

    // 0x1421e239d: mov edi, r8d
    rdi = t346;

    // 0x1421e23a0: and edi, r10d
    rdi = t347;

    // 0x1421e23a3: sub r8d, ebx
    r8 = t348;

    // 0x1421e23a6: sub r8d, eax
    r8 = t349;

    // 0x1421e23a9: and r10d, r8d
    r10 = t350;

    // 0x1421e23ac: shl r8, 0x1f
    r8 = t351;

    // 0x1421e23b0: or r11, r8
    r11 = v9583;

    // 0x1421e23b3: mov r8, r14
    r8 = v9466;

    // 0x1421e23b6: shr r8, 0x3e
    r8 = t352;

    // 0x1421e23c1: or r14b, r8b
    r14 = t353;

    // 0x1421e23c7: seta r15b
    r15 = t354;

    // 0x1421e23cb: add edx, ecx
    rdx = t355;

    // 0x1421e23d3: sete dl
    rdx = t356;

    // 0x1421e23d6: and cl, dl
    rcx = t357;

    // 0x1421e23d8: or cl, r15b
    rcx = t358;

    // 0x1421e23de: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5628;

    // 0x1421e23e5: mov r15, qword ptr [rbp - 0x20]
    r15 = v8916;

    // 0x1421e23f0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9246;

    // 0x1421e2400: seta dl
    rdx = t359;

    // 0x1421e2403: add ebx, eax
    rbx = t360;

    // 0x1421e2405: neg ebx
    rbx = t361;

    // 0x1421e240d: sete bl
    rbx = t362;

    // 0x1421e2410: add sil, r8b
    rsi = t353;

    // 0x1421e2413: add sil, cl
    rsi = t363;

    // 0x1421e2416: and al, bl
    rax = t364;

    // 0x1421e2418: or al, dl
    rax = t365;

    // 0x1421e241a: add al, r14b
    rax = t366;

    // 0x1421e241d: sub sil, al
    rsi = t367;

    // 0x1421e242a: and rcx, r11
    rcx = t368;

    // 0x1421e242d: movzx eax, sil
    rax = t369;

    // 0x1421e2431: shl rax, 0x3e
    rax = t370;

    // 0x1421e2435: or rcx, rax
    rcx = t371;

    // 0x1421e2438: mov rax, qword ptr [rbp - 0xf8]
    rax = v6356;

    // 0x1421e243f: sub rax, rcx
    rax = t372;

    // 0x1421e2442: mov r8, qword ptr [rbp - 0x40]
    r8 = v9213;

    // 0x1421e2446: imul rax, r8
    rax = t373;

    // 0x1421e244a: add rax, rcx
    rax = t374;

    // 0x1421e245e: mov rax, qword ptr [rbp - 0x100]
    rax = v6382;

    // 0x1421e2465: imul rdx, rax
    rdx = t375;

    // 0x1421e2469: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6769;

    // 0x1421e2470: add rdx, r9
    rdx = t376;

    // 0x1421e2473: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7662;

    // 0x1421e2477: imul rdx, rdi
    rdx = v9880;

    // 0x1421e247b: add rax, r9
    rax = t377;

    // 0x1421e247e: sub rax, rdx
    rax = t378;

    // 0x1421e2481: mov r14, qword ptr [rbp - 0x88]
    r14 = v8914;

    // 0x1421e2488: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9299;

    // 0x1421e248c: or rsi, r14
    rsi = t379;

    // 0x1421e248f: imul rsi, rax
    rsi = t380;

    // 0x1421e249d: add rax, qword ptr [rbp - 0xe8]
    rax = t381;

    // 0x1421e24a4: add rdx, rax
    rdx = t382;

    // 0x1421e24a7: add rdx, rsi
    rdx = t383;

    // 0x1421e24b1: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6408;

    // 0x1421e24b8: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6436;

    // 0x1421e24bf: sub rdx, rsi
    rdx = v9962;

    // 0x1421e24c2: imul rdx, r8
    rdx = t384;

    // 0x1421e24c6: add rdx, rsi
    rdx = v9974;

    // 0x1421e24d0: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6421;

    // 0x1421e24d4: sub rdx, rcx
    rdx = t385;

    // 0x1421e24d7: imul rdx, r8
    rdx = t386;

    // 0x1421e24db: add rdx, rcx
    rdx = t387;

    // 0x1421e24e5: add r9, qword ptr [rbp - 0x70]
    r9 = v9878;

    // 0x1421e24fa: imul rcx, rdi
    rcx = v10040;

    // 0x1421e2508: imul rdx, rdi
    rdx = v10052;

    // 0x1421e2516: imul rsi, rdi
    rsi = v10058;

    // 0x1421e251a: mov rbx, qword ptr [rbp - 8]
    rbx = v8959;

    // 0x1421e251e: or rdi, rbx
    rdi = t388;

    // 0x1421e2521: mov r8, qword ptr [rbp - 0x108]
    r8 = v6788;

    // 0x1421e2528: imul rdi, r8
    rdi = t389;

    // 0x1421e252c: sub r9, rdi
    r9 = t390;

    // 0x1421e252f: sub r8, rdi
    r8 = t391;

    // 0x1421e2532: add rdi, rax
    rdi = t392;

    // 0x1421e2535: mov r11, qword ptr [rbp - 0x10]
    r11 = v8609;

    // 0x1421e2539: imul r9, r11
    r9 = t393;

    // 0x1421e253d: sub r8, r9
    r8 = t394;

    // 0x1421e2540: add rdi, r9
    rdi = t395;

    // 0x1421e2543: mov r9, qword ptr [rbp - 0x28]
    r9 = v9206;

    // 0x1421e2547: imul r8, r9
    r8 = t396;

    // 0x1421e254b: add rdi, r8
    rdi = t397;

    // 0x1421e255f: xor rax, qword ptr [rbp - 0x60]
    rax = t398;

    // 0x1421e2563: mov r8, qword ptr [rbp - 0x80]
    r8 = v6162;

    // 0x1421e2567: sub rax, r8
    rax = t399;

    // 0x1421e256a: sub rax, rcx
    rax = t400;

    // 0x1421e2577: add rdi, rax
    rdi = t401;

    // 0x1421e257a: imul rdi, rbx
    rdi = t402;

    // 0x1421e257e: add rdi, rcx
    rdi = t403;

    // 0x1421e2581: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8793;

    // 0x1421e2588: sub rcx, rdi
    rcx = t404;

    // 0x1421e2595: add rax, rcx
    rax = t405;

    // 0x1421e25a0: add rax, rdi
    rax = v10191;

    // 0x1421e25ad: sub rcx, rax
    rcx = t406;

    // 0x1421e25b0: imul rcx, r14
    rcx = t407;

    // 0x1421e25b4: add rax, r8
    rax = t408;

    // 0x1421e25c1: add rdi, rax
    rdi = t409;

    // 0x1421e25c4: add rdi, rcx
    rdi = t410;

    // 0x1421e25d8: add rax, qword ptr [rbp - 0x38]
    rax = t411;

    // 0x1421e25dc: imul rax, qword ptr [rbp - 0x18]
    rax = t412;

    // 0x1421e25e1: mov rdi, r8
    rdi = v10159;

    // 0x1421e25e4: mov r8, qword ptr [rbp - 0x58]
    r8 = v6339;

    // 0x1421e25e8: add rdi, r8
    rdi = t413;

    // 0x1421e25f5: add rcx, rdi
    rcx = t414;

    // 0x1421e25f8: add rcx, rax
    rcx = t415;

    // 0x1421e260f: imul rax, rbx
    rax = t416;

    // 0x1421e2613: sub rsi, rax
    rsi = t417;

    // 0x1421e2620: add rcx, rsi
    rcx = t418;

    // 0x1421e2623: imul rcx, r11
    rcx = t419;

    // 0x1421e2627: sub rsi, rcx
    rsi = t420;

    // 0x1421e2634: add rdi, rsi
    rdi = t421;

    // 0x1421e2637: imul rdi, r9
    rdi = t422;

    // 0x1421e263e: add rdx, rax
    rdx = t423;

    // 0x1421e2641: add rdx, rcx
    rdx = t424;

    // 0x1421e2644: add rdx, rdi
    rdx = t425;

    // 0x1421e2651: add rax, rdx
    rax = t426;

    // 0x1421e2654: add rax, r15
    rax = t427;

    // 0x1421e2657: mov r12, r10
    r12 = v9672;

    // 0x1421e2661: pop rbp
    rbp = v6135;

    // 0x1404474f4: mov rsp, r12
    rsp = v10445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9138;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9698;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9349;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9403;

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
    r9 = v9851;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5487;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9943;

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
    rbx = v9978;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10011;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10131;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10479;

    // 0x14014ff7b: mov rax, rcx
    rax = v10473;

    // 0x14014ff88: mov r10, rsi
    r10 = v10607;

    // 0x14014ff8b: imul r10, r8
    r10 = t428;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10615;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t429;

    // 0x14014ff96: mov rcx, r10
    rcx = v10615;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t430;

    // 0x14014ff9d: shr rbx, cl
    rbx = t431;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10529;

    // 0x14014ffa3: xor rbx, r10
    rbx = t432;

    // 0x14014ffa6: imul rbx, r8
    rbx = t433;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t434;

    // 0x14014ffad: shl rax, 0x30
    rax = t435;

    // 0x14014ffb1: or rax, r9
    rax = t436;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t437;

    // 0x14014ffc9: neg rcx
    rcx = t438;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t439;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t440;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t441;

    // 0x14014fff8: imul rdx, rbx
    rdx = t442;

    // 0x140150003: sub r9, rdx
    r9 = t443;

    // 0x140150006: mov rdx, rax
    rdx = v10671;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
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
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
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
    *(uint8_t*)0x7fff001fee97 = t458;
    *(uint8_t*)0x7fff001fee96 = t459;
    *(uint8_t*)0x7fff001fee95 = t460;
    *(uint8_t*)0x7fff001fee94 = t461;
    *(uint8_t*)0x7fff001fee93 = t462;
    *(uint8_t*)0x7fff001fee92 = t463;
    *(uint8_t*)0x7fff001fee91 = t464;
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
    *(uint8_t*)0x7fff001feecf = t465;
    *(uint8_t*)0x7fff001feece = t466;
    *(uint8_t*)0x7fff001feecd = t467;
    *(uint8_t*)0x7fff001feecc = t468;
    *(uint8_t*)0x7fff001feecb = t469;
    *(uint8_t*)0x7fff001feeca = t470;
    *(uint8_t*)0x7fff001feec9 = t471;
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
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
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
    *(uint8_t*)0x7fff001fef2f = t479;
    *(uint8_t*)0x7fff001fef2e = t480;
    *(uint8_t*)0x7fff001fef2d = t481;
    *(uint8_t*)0x7fff001fef2c = t482;
    *(uint8_t*)0x7fff001fef2b = t483;
    *(uint8_t*)0x7fff001fef2a = t484;
    *(uint8_t*)0x7fff001fef29 = t485;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t493;
    *(uint8_t*)0x7fff001fef46 = t494;
    *(uint8_t*)0x7fff001fef45 = t495;
    *(uint8_t*)0x7fff001fef44 = t496;
    *(uint8_t*)0x7fff001fef43 = t497;
    *(uint8_t*)0x7fff001fef42 = t498;
    *(uint8_t*)0x7fff001fef41 = t499;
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
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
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
    *(uint8_t*)0x7fff001fef97 = t507;
    *(uint8_t*)0x7fff001fef96 = t508;
    *(uint8_t*)0x7fff001fef95 = t509;
    *(uint8_t*)0x7fff001fef94 = t510;
    *(uint8_t*)0x7fff001fef93 = t511;
    *(uint8_t*)0x7fff001fef92 = t512;
    *(uint8_t*)0x7fff001fef91 = t513;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t514;
    *(uint8_t*)0x7fff001fef9e = t515;
    *(uint8_t*)0x7fff001fef9d = t516;
    *(uint8_t*)0x7fff001fef9c = t517;
    *(uint8_t*)0x7fff001fef9b = t518;
    *(uint8_t*)0x7fff001fef9a = t519;
    *(uint8_t*)0x7fff001fef99 = t520;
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
    *(uint8_t*)0x7fff001fefb7 = t521;
    *(uint8_t*)0x7fff001fefb6 = t522;
    *(uint8_t*)0x7fff001fefb5 = t523;
    *(uint8_t*)0x7fff001fefb4 = t524;
    *(uint8_t*)0x7fff001fefb3 = t525;
    *(uint8_t*)0x7fff001fefb2 = t526;
    *(uint8_t*)0x7fff001fefb1 = t527;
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

    // 0x1403ab3dd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c30a2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c30a3b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415f04ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t500;
    *(uint8_t*)0x7fff001fee36 = t501;
    *(uint8_t*)0x7fff001fee35 = t502;
    *(uint8_t*)0x7fff001fee34 = t503;
    *(uint8_t*)0x7fff001fee33 = t504;
    *(uint8_t*)0x7fff001fee32 = t505;
    *(uint8_t*)0x7fff001fee31 = t506;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415f04e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9d480498e97eced4;

    // 0x1415f04f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe7248251c8aaec20;

    // 0x1415f04ff: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2841;

    // 0x1415f050d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe7248251c8aaec1f;

    // 0x1415f0536: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2895;

    // 0x1415f054d: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v2932;

    // 0x1415f0585: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1415f05c3: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3073;

    // 0x1415f05e5: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3112;

    // 0x1415f05ff: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3134;

    // 0x1415f061b: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1415f0622: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3187;

    // 0x1415f0639: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3215;

    // 0x1415f0641: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1415f0645: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3234;

    // 0x1415f0698: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t528;
    *(uint8_t*)0x7fff001fed3e = t529;
    *(uint8_t*)0x7fff001fed3d = t530;
    *(uint8_t*)0x7fff001fed3c = t531;
    *(uint8_t*)0x7fff001fed3b = t532;
    *(uint8_t*)0x7fff001fed3a = t533;
    *(uint8_t*)0x7fff001fed39 = t534;
    *(uint64_t*)0x7fff001fed38 = v3324;

    // 0x1415f06d8: cmp rdx, r10
    *(bytes<0>*)<sym> = v3425;

    // 0x1415f06db: adc r13d, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x1415f06e1: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415f06eb: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3479;

    // 0x1415f06f4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t536;
    *(uint8_t*)0x7fff001fee1e = t537;
    *(uint8_t*)0x7fff001fee1d = t538;
    *(uint8_t*)0x7fff001fee1c = t539;
    *(uint8_t*)0x7fff001fee1b = t540;
    *(uint8_t*)0x7fff001fee1a = t541;
    *(uint8_t*)0x7fff001fee19 = t542;
    *(uint64_t*)0x7fff001fee18 = v3492;

    // 0x1415f06fd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t543;
    *(uint8_t*)0x7fff001fed7e = t544;
    *(uint8_t*)0x7fff001fed7d = t545;
    *(uint8_t*)0x7fff001fed7c = t546;
    *(uint8_t*)0x7fff001fed7b = t547;
    *(uint8_t*)0x7fff001fed7a = t548;
    *(uint8_t*)0x7fff001fed79 = t549;
    *(uint64_t*)0x7fff001fed78 = v3505;

    // 0x1415f0719: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3522;

    // 0x1415f0728: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t550;
    *(uint8_t*)0x7fff001fed76 = t551;
    *(uint8_t*)0x7fff001fed75 = t552;
    *(uint8_t*)0x7fff001fed74 = t553;
    *(uint8_t*)0x7fff001fed73 = t554;
    *(uint8_t*)0x7fff001fed72 = t555;
    *(uint8_t*)0x7fff001fed71 = t556;
    *(uint64_t*)0x7fff001fed70 = v3535;

    // 0x1415f0737: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t557;
    *(uint8_t*)0x7fff001fedde = t558;
    *(uint8_t*)0x7fff001feddd = t559;
    *(uint8_t*)0x7fff001feddc = t560;
    *(uint8_t*)0x7fff001feddb = t561;
    *(uint8_t*)0x7fff001fedda = t562;
    *(uint8_t*)0x7fff001fedd9 = t563;
    *(uint64_t*)0x7fff001fedd8 = v3548;

    // 0x1415f074b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t564;
    *(uint8_t*)0x7fff001fed46 = t565;
    *(uint8_t*)0x7fff001fed45 = t566;
    *(uint8_t*)0x7fff001fed44 = t567;
    *(uint8_t*)0x7fff001fed43 = t568;
    *(uint8_t*)0x7fff001fed42 = t569;
    *(uint8_t*)0x7fff001fed41 = t570;
    *(uint64_t*)0x7fff001fed40 = v3563;

    // 0x1415f0752: mov qword ptr [rcx + rbx], rdx
    *(uint8_t*)0x7fff001fed1f = t571;
    *(uint8_t*)0x7fff001fed1e = t572;
    *(uint8_t*)0x7fff001fed1d = t573;
    *(uint8_t*)0x7fff001fed1c = t574;
    *(uint8_t*)0x7fff001fed1b = t575;
    *(uint8_t*)0x7fff001fed1a = t576;
    *(uint8_t*)0x7fff001fed19 = t577;
    *(uint64_t*)0x7fff001fed18 = v3561;

    // 0x1415f075d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t578;
    *(uint8_t*)0x7fff001fed9e = t579;
    *(uint8_t*)0x7fff001fed9d = t580;
    *(uint8_t*)0x7fff001fed9c = t581;
    *(uint8_t*)0x7fff001fed9b = t582;
    *(uint8_t*)0x7fff001fed9a = t583;
    *(uint8_t*)0x7fff001fed99 = t584;
    *(uint64_t*)0x7fff001fed98 = v3594;

    // 0x1415f078e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3654;

    // 0x1415f0829: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t585;
    *(uint8_t*)0x7fff001fee06 = t586;
    *(uint8_t*)0x7fff001fee05 = t587;
    *(uint8_t*)0x7fff001fee04 = t588;
    *(uint8_t*)0x7fff001fee03 = t589;
    *(uint8_t*)0x7fff001fee02 = t590;
    *(uint8_t*)0x7fff001fee01 = t591;
    *(uint64_t*)0x7fff001fee00 = v3518;

    // 0x1415f086c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t592;
    *(uint8_t*)0x7fff001fed6e = t593;
    *(uint8_t*)0x7fff001fed6d = t594;
    *(uint8_t*)0x7fff001fed6c = t595;
    *(uint8_t*)0x7fff001fed6b = t596;
    *(uint8_t*)0x7fff001fed6a = t597;
    *(uint8_t*)0x7fff001fed69 = t598;
    *(uint64_t*)0x7fff001fed68 = v3920;

    // 0x1415f08c2: cmp r10, rax
    *(bytes<0>*)<sym> = t599;

    // 0x1415f0901: mov qword ptr [rcx + r15], rsi
    *(uint64_t*)0x7fff001fed18 = v4085;

    // 0x1415f0905: and r14d, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x1415f0908: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t601;
    *(uint8_t*)0x7fff001fed8e = t602;
    *(uint8_t*)0x7fff001fed8d = t603;
    *(uint8_t*)0x7fff001fed8c = t604;
    *(uint8_t*)0x7fff001fed8b = t605;
    *(uint8_t*)0x7fff001fed8a = t606;
    *(uint8_t*)0x7fff001fed89 = t607;
    *(uint64_t*)0x7fff001fed88 = v4099;

    // 0x1415f097a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t608;
    *(uint8_t*)0x7fff001feda6 = t609;
    *(uint8_t*)0x7fff001feda5 = t610;
    *(uint8_t*)0x7fff001feda4 = t611;
    *(uint8_t*)0x7fff001feda3 = t612;
    *(uint8_t*)0x7fff001feda2 = t613;
    *(uint8_t*)0x7fff001feda1 = t614;
    *(uint64_t*)0x7fff001feda0 = v4228;

    // 0x1415f099b: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t615;
    *(uint8_t*)0x7fff001fed96 = t616;
    *(uint8_t*)0x7fff001fed95 = t617;
    *(uint8_t*)0x7fff001fed94 = t618;
    *(uint8_t*)0x7fff001fed93 = t619;
    *(uint8_t*)0x7fff001fed92 = t620;
    *(uint8_t*)0x7fff001fed91 = t621;
    *(uint64_t*)0x7fff001fed90 = v4043;

    // 0x1415f09c7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t622;
    *(uint8_t*)0x7fff001fedae = t623;
    *(uint8_t*)0x7fff001fedad = t624;
    *(uint8_t*)0x7fff001fedac = t625;
    *(uint8_t*)0x7fff001fedab = t626;
    *(uint8_t*)0x7fff001fedaa = t627;
    *(uint8_t*)0x7fff001feda9 = t628;
    *(uint64_t*)0x7fff001feda8 = v4321;

    // 0x1415f09f6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4376;

    // 0x1415f0a1e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4426;

    // 0x1415f0b7b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x29d6b27430994a58;

    // 0x1415f0bef: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4895;

    // 0x1415f0bf6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t629;
    *(uint8_t*)0x7fff001fedb6 = t630;
    *(uint8_t*)0x7fff001fedb5 = t631;
    *(uint8_t*)0x7fff001fedb4 = t632;
    *(uint8_t*)0x7fff001fedb3 = t633;
    *(uint8_t*)0x7fff001fedb2 = t634;
    *(uint8_t*)0x7fff001fedb1 = t635;
    *(uint64_t*)0x7fff001fedb0 = v5005;

    // 0x1415f0c1a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5040;

    // 0x1415f0c2b: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1415f0c35: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4752;

    // 0x1415f0ce8: movzx eax, cl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x1415f0ceb: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5116;

    // 0x1415f0cf9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t638;
    *(uint8_t*)0x7fff001fee16 = t639;
    *(uint8_t*)0x7fff001fee15 = t640;
    *(uint8_t*)0x7fff001fee14 = t641;
    *(uint8_t*)0x7fff001fee13 = t642;
    *(uint8_t*)0x7fff001fee12 = t643;
    *(uint8_t*)0x7fff001fee11 = t644;
    *(uint64_t*)0x7fff001fee10 = v5327;

    // 0x1415f0d16: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t645;
    *(uint8_t*)0x7fff001fedfe = t646;
    *(uint8_t*)0x7fff001fedfd = t647;
    *(uint8_t*)0x7fff001fedfc = t648;
    *(uint8_t*)0x7fff001fedfb = t649;
    *(uint8_t*)0x7fff001fedfa = t650;
    *(uint8_t*)0x7fff001fedf9 = t651;
    *(uint64_t*)0x7fff001fedf8 = v5383;

    // 0x1415f0d2e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t652;
    *(uint8_t*)0x7fff001fee06 = t653;
    *(uint8_t*)0x7fff001fee05 = t654;
    *(uint8_t*)0x7fff001fee04 = t655;
    *(uint8_t*)0x7fff001fee03 = t656;
    *(uint8_t*)0x7fff001fee02 = t657;
    *(uint8_t*)0x7fff001fee01 = t658;
    *(uint64_t*)0x7fff001fee00 = v5418;

    // 0x1415f0da1: and r10d, 0x12fc376
    *(bytes<0>*)<sym> = t659;

    // 0x1415f0daa: cmp rdx, rsi
    *(bytes<0>*)<sym> = t660;

    // 0x1415f0dc5: mov qword ptr [r15 + r13], r12
    *(uint8_t*)0x7fff001fed1f = 0x5b;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0x66;
    *(uint8_t*)0x7fff001fed1c = 0x7f;
    *(uint8_t*)0x7fff001fed1b = 0x51;
    *(uint8_t*)0x7fff001fed1a = 0xa8;
    *(uint8_t*)0x7fff001fed19 = 0xa5;
    *(uint64_t*)0x7fff001fed18 = v5595;

    // 0x1415f0dc9: or ecx, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x1415f0dd6: cmp rsi, r10
    *(bytes<0>*)<sym> = t662;

    // 0x1415f0de1: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t663;
    *(uint8_t*)0x7fff001fee46 = t664;
    *(uint8_t*)0x7fff001fee45 = t665;
    *(uint8_t*)0x7fff001fee44 = t666;
    *(uint8_t*)0x7fff001fee43 = t667;
    *(uint8_t*)0x7fff001fee42 = t668;
    *(uint8_t*)0x7fff001fee41 = t669;
    *(uint64_t*)0x7fff001fee40 = v5626;

    // 0x1415f0de5: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t670;
    *(uint8_t*)0x7fff001fee4e = t671;
    *(uint8_t*)0x7fff001fee4d = t672;
    *(uint8_t*)0x7fff001fee4c = t673;
    *(uint8_t*)0x7fff001fee4b = t674;
    *(uint8_t*)0x7fff001fee4a = t675;
    *(uint8_t*)0x7fff001fee49 = t676;
    *(uint64_t*)0x7fff001fee48 = v5127;

    // 0x1415f0dea: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t677;
    *(uint8_t*)0x7fff001fee76 = t678;
    *(uint8_t*)0x7fff001fee75 = t679;
    *(uint8_t*)0x7fff001fee74 = t680;
    *(uint8_t*)0x7fff001fee73 = t681;
    *(uint8_t*)0x7fff001fee72 = t682;
    *(uint8_t*)0x7fff001fee71 = t683;
    *(uint64_t*)0x7fff001fee70 = v5231;

    // 0x1415f0def: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t684;
    *(uint8_t*)0x7fff001fee8e = t685;
    *(uint8_t*)0x7fff001fee8d = t686;
    *(uint8_t*)0x7fff001fee8c = t687;
    *(uint8_t*)0x7fff001fee8b = t688;
    *(uint8_t*)0x7fff001fee8a = t689;
    *(uint8_t*)0x7fff001fee89 = t690;
    *(uint64_t*)0x7fff001fee88 = v5351;

    // 0x1415f0df8: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t691;
    *(uint8_t*)0x7fff001fee96 = t692;
    *(uint8_t*)0x7fff001fee95 = t693;
    *(uint8_t*)0x7fff001fee94 = t694;
    *(uint8_t*)0x7fff001fee93 = t695;
    *(uint8_t*)0x7fff001fee92 = t696;
    *(uint8_t*)0x7fff001fee91 = t697;
    *(uint64_t*)0x7fff001fee90 = v5674;

    // 0x1415f0e01: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t698;
    *(uint8_t*)0x7fff001fef2e = t699;
    *(uint8_t*)0x7fff001fef2d = t700;
    *(uint8_t*)0x7fff001fef2c = t701;
    *(uint8_t*)0x7fff001fef2b = t702;
    *(uint8_t*)0x7fff001fef2a = t703;
    *(uint8_t*)0x7fff001fef29 = t704;
    *(uint64_t*)0x7fff001fef28 = v5687;

    // 0x1415f0e09: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5487;

    // 0x1415f0e11: adc ebx, 0
    *(bytes<0>*)<sym> = t705;

    // 0x1415f0e14: sub ebx, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1415f0e16: add ebx, 0x197e1bb
    *(bytes<0>*)<sym> = t707;

    // 0x1415f0e32: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t708;
    *(uint8_t*)0x7fff001fef3e = t709;
    *(uint8_t*)0x7fff001fef3d = t710;
    *(uint8_t*)0x7fff001fef3c = t711;
    *(uint8_t*)0x7fff001fef3b = t712;
    *(uint8_t*)0x7fff001fef3a = t713;
    *(uint8_t*)0x7fff001fef39 = t714;
    *(uint64_t*)0x7fff001fef38 = v5766;

    // 0x1415f0e6a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t715;
    *(uint8_t*)0x7fff001fef9e = t716;
    *(uint8_t*)0x7fff001fef9d = t717;
    *(uint8_t*)0x7fff001fef9c = t718;
    *(uint8_t*)0x7fff001fef9b = t719;
    *(uint8_t*)0x7fff001fef9a = t720;
    *(uint8_t*)0x7fff001fef99 = t721;
    *(uint64_t*)0x7fff001fef98 = v5820;

    // 0x1415f0e91: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v5881;

    // 0x1415f0ee1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v5958;

    // 0x1421e18ce: push rbp
    *(uint8_t*)0x7fff001fee37 = t736;
    *(uint8_t*)0x7fff001fee36 = t737;
    *(uint8_t*)0x7fff001fee35 = t738;
    *(uint8_t*)0x7fff001fee34 = t739;
    *(uint8_t*)0x7fff001fee33 = t740;
    *(uint8_t*)0x7fff001fee32 = t741;
    *(uint8_t*)0x7fff001fee31 = t742;
    *(uint64_t*)0x7fff001fee30 = v6135;

    // 0x1421e18dd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t743;
    *(uint8_t*)0x7fff001fedb6 = t744;
    *(uint8_t*)0x7fff001fedb5 = t745;
    *(uint8_t*)0x7fff001fedb4 = t746;
    *(uint8_t*)0x7fff001fedb3 = t747;
    *(uint8_t*)0x7fff001fedb2 = t748;
    *(uint8_t*)0x7fff001fedb1 = t749;
    *(uint64_t*)0x7fff001fedb0 = v6162;

    // 0x1421e18e6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t750;
    *(uint8_t*)0x7fff001fed76 = t751;
    *(uint8_t*)0x7fff001fed75 = t752;
    *(uint8_t*)0x7fff001fed74 = t753;
    *(uint8_t*)0x7fff001fed73 = t754;
    *(uint8_t*)0x7fff001fed72 = t755;
    *(uint8_t*)0x7fff001fed71 = t756;
    *(uint64_t*)0x7fff001fed70 = v6175;

    // 0x1421e18f2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t757;
    *(uint8_t*)0x7fff001fee06 = t758;
    *(uint8_t*)0x7fff001fee05 = t759;
    *(uint8_t*)0x7fff001fee04 = t760;
    *(uint8_t*)0x7fff001fee03 = t761;
    *(uint8_t*)0x7fff001fee02 = t762;
    *(uint8_t*)0x7fff001fee01 = t763;
    *(uint64_t*)0x7fff001fee00 = v6188;

    // 0x1421e18fb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t764;
    *(uint8_t*)0x7fff001fedee = t765;
    *(uint8_t*)0x7fff001feded = t766;
    *(uint8_t*)0x7fff001fedec = t767;
    *(uint8_t*)0x7fff001fedeb = t768;
    *(uint8_t*)0x7fff001fedea = t769;
    *(uint8_t*)0x7fff001fede9 = t770;
    *(uint64_t*)0x7fff001fede8 = v6201;

    // 0x1421e1904: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t771;
    *(uint8_t*)0x7fff001fed46 = t772;
    *(uint8_t*)0x7fff001fed45 = t773;
    *(uint8_t*)0x7fff001fed44 = t774;
    *(uint8_t*)0x7fff001fed43 = t775;
    *(uint8_t*)0x7fff001fed42 = t776;
    *(uint8_t*)0x7fff001fed41 = t777;
    *(uint64_t*)0x7fff001fed40 = v6214;

    // 0x1421e1913: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6227;

    // 0x1421e192b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t778;

    // 0x1421e1931: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6259;

    // 0x1421e1941: cmp rsi, rcx
    *(bytes<0>*)<sym> = t779;

    // 0x1421e1947: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6289;

    // 0x1421e197a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v6339;

    // 0x1421e198a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t780;
    *(uint8_t*)0x7fff001fed3e = t781;
    *(uint8_t*)0x7fff001fed3d = t782;
    *(uint8_t*)0x7fff001fed3c = t783;
    *(uint8_t*)0x7fff001fed3b = t784;
    *(uint8_t*)0x7fff001fed3a = t785;
    *(uint8_t*)0x7fff001fed39 = t786;
    *(uint64_t*)0x7fff001fed38 = v6356;

    // 0x1421e1999: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6369;

    // 0x1421e19a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t787;
    *(uint8_t*)0x7fff001fed36 = t788;
    *(uint8_t*)0x7fff001fed35 = t789;
    *(uint8_t*)0x7fff001fed34 = t790;
    *(uint8_t*)0x7fff001fed33 = t791;
    *(uint8_t*)0x7fff001fed32 = t792;
    *(uint8_t*)0x7fff001fed31 = t793;
    *(uint64_t*)0x7fff001fed30 = v6382;

    // 0x1421e19b4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t794;
    *(uint8_t*)0x7fff001fed6e = t795;
    *(uint8_t*)0x7fff001fed6d = t796;
    *(uint8_t*)0x7fff001fed6c = t797;
    *(uint8_t*)0x7fff001fed6b = t798;
    *(uint8_t*)0x7fff001fed6a = t799;
    *(uint8_t*)0x7fff001fed69 = t800;
    *(uint64_t*)0x7fff001fed68 = v6395;

    // 0x1421e19c3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t801;
    *(uint8_t*)0x7fff001fed26 = t802;
    *(uint8_t*)0x7fff001fed25 = t803;
    *(uint8_t*)0x7fff001fed24 = t804;
    *(uint8_t*)0x7fff001fed23 = t805;
    *(uint8_t*)0x7fff001fed22 = t806;
    *(uint8_t*)0x7fff001fed21 = t807;
    *(uint64_t*)0x7fff001fed20 = v6408;

    // 0x1421e19d2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t808;
    *(uint8_t*)0x7fff001fedbe = t809;
    *(uint8_t*)0x7fff001fedbd = t810;
    *(uint8_t*)0x7fff001fedbc = t811;
    *(uint8_t*)0x7fff001fedbb = t812;
    *(uint8_t*)0x7fff001fedba = t813;
    *(uint8_t*)0x7fff001fedb9 = t814;
    *(uint64_t*)0x7fff001fedb8 = v6421;

    // 0x1421e1abe: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v5628;

    // 0x1421e1b03: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t815;
    *(uint8_t*)0x7fff001fed4e = t816;
    *(uint8_t*)0x7fff001fed4d = t817;
    *(uint8_t*)0x7fff001fed4c = t818;
    *(uint8_t*)0x7fff001fed4b = t819;
    *(uint8_t*)0x7fff001fed4a = t820;
    *(uint8_t*)0x7fff001fed49 = t821;
    *(uint64_t*)0x7fff001fed48 = v6749;

    // 0x1421e1b17: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t822;
    *(uint8_t*)0x7fff001fed56 = t823;
    *(uint8_t*)0x7fff001fed55 = t824;
    *(uint8_t*)0x7fff001fed54 = t825;
    *(uint8_t*)0x7fff001fed53 = t826;
    *(uint8_t*)0x7fff001fed52 = t827;
    *(uint8_t*)0x7fff001fed51 = t828;
    *(uint64_t*)0x7fff001fed50 = v6769;

    // 0x1421e1b21: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t829;
    *(uint8_t*)0x7fff001fed2e = t830;
    *(uint8_t*)0x7fff001fed2d = t831;
    *(uint8_t*)0x7fff001fed2c = t832;
    *(uint8_t*)0x7fff001fed2b = t833;
    *(uint8_t*)0x7fff001fed2a = t834;
    *(uint8_t*)0x7fff001fed29 = t835;
    *(uint64_t*)0x7fff001fed28 = v6788;

    // 0x1421e1b40: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6436;

    // 0x1421e1b51: cmp r11d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e1b5b: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e1b75: mov r10d, esi
    *(bytes<0>*)<sym> = t836;

    // 0x1421e1bb1: movzx edx, al
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x1421e1bb8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t839;
    *(uint8_t*)0x7fff001fee16 = t840;
    *(uint8_t*)0x7fff001fee15 = t841;
    *(uint8_t*)0x7fff001fee14 = t842;
    *(uint8_t*)0x7fff001fee13 = t843;
    *(uint8_t*)0x7fff001fee12 = t844;
    *(uint8_t*)0x7fff001fee11 = t845;
    *(uint64_t*)0x7fff001fee10 = v7026;

    // 0x1421e1be3: cmp rax, rdi
    *(bytes<0>*)<sym> = t846;

    // 0x1421e1bf7: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7093;

    // 0x1421e1c63: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7247;

    // 0x1421e1c75: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7262;

    // 0x1421e1c80: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v7087;

    // 0x1421e1d19: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7454;

    // 0x1421e1d61: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7541;

    // 0x1421e1dab: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e1db1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7645;

    // 0x1421e1dc5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7662;

    // 0x1421e1eb1: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x48;
    *(uint8_t*)0x7fff001fed8e = 0x6b;
    *(uint8_t*)0x7fff001fed8d = 0xd7;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0x8c;
    *(uint8_t*)0x7fff001fed8a = 0x72;
    *(uint8_t*)0x7fff001fed89 = 0x80;
    *(uint64_t*)0x7fff001fed88 = v7947;

    // 0x1421e1f92: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t847;
    *(uint8_t*)0x7fff001fedd6 = t848;
    *(uint8_t*)0x7fff001fedd5 = t849;
    *(uint8_t*)0x7fff001fedd4 = t850;
    *(uint8_t*)0x7fff001fedd3 = t851;
    *(uint8_t*)0x7fff001fedd2 = t852;
    *(uint8_t*)0x7fff001fedd1 = t853;
    *(uint64_t*)0x7fff001fedd0 = v7696;

    // 0x1421e1f96: mov r11d, r13d
    *(bytes<0>*)<sym> = t854;

    // 0x1421e1f9d: and r11d, edx
    *(bytes<0>*)<sym> = t855;

    // 0x1421e1fe0: and ebx, edx
    *(bytes<0>*)<sym> = t856;

    // 0x1421e1fe2: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t857;
    *(uint8_t*)0x7fff001fee1e = t858;
    *(uint8_t*)0x7fff001fee1d = t859;
    *(uint8_t*)0x7fff001fee1c = t860;
    *(uint8_t*)0x7fff001fee1b = t861;
    *(uint8_t*)0x7fff001fee1a = t862;
    *(uint8_t*)0x7fff001fee19 = t863;
    *(uint64_t*)0x7fff001fee18 = v8309;

    // 0x1421e1ff0: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t864;
    *(uint8_t*)0x7fff001fedfe = t865;
    *(uint8_t*)0x7fff001fedfd = t866;
    *(uint8_t*)0x7fff001fedfc = t867;
    *(uint8_t*)0x7fff001fedfb = t868;
    *(uint8_t*)0x7fff001fedfa = t869;
    *(uint8_t*)0x7fff001fedf9 = t870;
    *(uint64_t*)0x7fff001fedf8 = v8338;

    // 0x1421e20bc: mov ebx, r13d
    *(bytes<0>*)<sym> = t854;

    // 0x1421e20d3: movzx r8d, bl
    *(bytes<0>*)<sym> = t871;
    *(bytes<0>*)<sym> = t872;

    // 0x1421e20d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t873;
    *(uint8_t*)0x7fff001fee26 = t874;
    *(uint8_t*)0x7fff001fee25 = t875;
    *(uint8_t*)0x7fff001fee24 = t876;
    *(uint8_t*)0x7fff001fee23 = t877;
    *(uint8_t*)0x7fff001fee22 = t878;
    *(uint8_t*)0x7fff001fee21 = t879;
    *(uint64_t*)0x7fff001fee20 = v8609;

    // 0x1421e2117: mov qword ptr [rcx + r14], r12
    *(uint8_t*)0x7fff001ff00f = t880;
    *(uint8_t*)0x7fff001ff00e = t881;
    *(uint8_t*)0x7fff001ff00d = t882;
    *(uint8_t*)0x7fff001ff00c = t883;
    *(uint8_t*)0x7fff001ff00b = t884;
    *(uint8_t*)0x7fff001ff00a = t885;
    *(uint8_t*)0x7fff001ff009 = t886;
    *(uint64_t*)0x7fff001ff008 = v8190;

    // 0x1421e2135: cmp r9, rax
    *(bytes<0>*)<sym> = 0x43fb62a526f09f97;

    // 0x1421e217a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xa2;
    *(uint8_t*)0x7fff001fed9e = 0x83;
    *(uint8_t*)0x7fff001fed9d = 0xe3;
    *(uint8_t*)0x7fff001fed9c = 0xd1;
    *(uint8_t*)0x7fff001fed9b = 0x41;
    *(uint8_t*)0x7fff001fed9a = 0x5;
    *(uint8_t*)0x7fff001fed99 = 0x68;
    *(uint64_t*)0x7fff001fed98 = v8793;

    // 0x1421e21cd: movzx edx, dil
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x1421e21db: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t889;
    *(uint8_t*)0x7fff001fee16 = t890;
    *(uint8_t*)0x7fff001fee15 = t891;
    *(uint8_t*)0x7fff001fee14 = t892;
    *(uint8_t*)0x7fff001fee13 = t893;
    *(uint8_t*)0x7fff001fee12 = t894;
    *(uint8_t*)0x7fff001fee11 = t895;
    *(uint64_t*)0x7fff001fee10 = v8916;

    // 0x1421e2211: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t896;
    *(uint8_t*)0x7fff001fee2e = t897;
    *(uint8_t*)0x7fff001fee2d = t898;
    *(uint8_t*)0x7fff001fee2c = t899;
    *(uint8_t*)0x7fff001fee2b = t900;
    *(uint8_t*)0x7fff001fee2a = t901;
    *(uint8_t*)0x7fff001fee29 = t902;
    *(uint64_t*)0x7fff001fee28 = v8959;

    // 0x1421e221c: mov ecx, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x1421e227f: mov eax, r10d
    *(bytes<0>*)<sym> = t903;

    // 0x1421e2284: movzx esi, al
    *(bytes<0>*)<sym> = t904;
    *(bytes<0>*)<sym> = t905;

    // 0x1421e2287: and esi, 1
    *(bytes<0>*)<sym> = t906;

    // 0x1421e229f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t907;
    *(uint8_t*)0x7fff001fedae = t908;
    *(uint8_t*)0x7fff001fedad = t909;
    *(uint8_t*)0x7fff001fedac = t910;
    *(uint8_t*)0x7fff001fedab = t911;
    *(uint8_t*)0x7fff001fedaa = t912;
    *(uint8_t*)0x7fff001feda9 = t913;
    *(uint64_t*)0x7fff001feda8 = v8914;

    // 0x1421e22a6: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8733;

    // 0x1421e22b3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t914;
    *(uint8_t*)0x7fff001fedf6 = t915;
    *(uint8_t*)0x7fff001fedf5 = t916;
    *(uint8_t*)0x7fff001fedf4 = t917;
    *(uint8_t*)0x7fff001fedf3 = t918;
    *(uint8_t*)0x7fff001fedf2 = t919;
    *(uint8_t*)0x7fff001fedf1 = t920;
    *(uint64_t*)0x7fff001fedf0 = v9213;

    // 0x1421e22b7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t921;
    *(uint8_t*)0x7fff001fee0e = t922;
    *(uint8_t*)0x7fff001fee0d = t923;
    *(uint8_t*)0x7fff001fee0c = t924;
    *(uint8_t*)0x7fff001fee0b = t911;
    *(uint8_t*)0x7fff001fee0a = t912;
    *(uint8_t*)0x7fff001fee09 = t913;
    *(uint64_t*)0x7fff001fee08 = v9206;

    // 0x1421e22c2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t925;
    *(uint8_t*)0x7fff001fee06 = t926;
    *(uint8_t*)0x7fff001fee05 = t927;
    *(uint8_t*)0x7fff001fee04 = t928;
    *(uint8_t*)0x7fff001fee03 = t929;
    *(uint8_t*)0x7fff001fee02 = t930;
    *(uint8_t*)0x7fff001fee01 = t931;
    *(uint64_t*)0x7fff001fee00 = v9246;

    // 0x1421e22eb: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t932;
    *(uint8_t*)0x7fff001fedee = t933;
    *(uint8_t*)0x7fff001feded = t934;
    *(uint8_t*)0x7fff001fedec = t935;
    *(uint8_t*)0x7fff001fedeb = t936;
    *(uint8_t*)0x7fff001fedea = t937;
    *(uint8_t*)0x7fff001fede9 = t938;
    *(uint64_t*)0x7fff001fede8 = v9299;

    // 0x1421e234b: or eax, ecx
    *(bytes<0>*)<sym> = t939;

    // 0x1421e234d: lea r11d, [rsi + rcx]
    *(bytes<0>*)<sym> = t939;

    // 0x1421e2363: and edi, ecx
    *(bytes<0>*)<sym> = t940;

    // 0x1421e2385: lea r8d, [rbx + rdx]
    *(bytes<0>*)<sym> = t941;

    // 0x1421e2389: or ebx, edx
    *(bytes<0>*)<sym> = t941;

    // 0x1421e238d: cmp eax, edi
    *(bytes<0>*)<sym> = t942;

    // 0x1421e2394: cmp r11d, edi
    *(bytes<0>*)<sym> = t942;

    // 0x1421e239a: add r8d, ecx
    *(bytes<0>*)<sym> = t943;

    // 0x1421e23a0: and edi, r10d
    *(bytes<0>*)<sym> = t944;

    // 0x1421e23a3: sub r8d, ebx
    *(bytes<0>*)<sym> = t945;

    // 0x1421e23a6: sub r8d, eax
    *(bytes<0>*)<sym> = t946;

    // 0x1421e23a9: and r10d, r8d
    *(bytes<0>*)<sym> = t947;

    // 0x1421e23c4: cmp r15d, edi
    *(bytes<0>*)<sym> = t948;

    // 0x1421e23cb: add edx, ecx
    *(bytes<0>*)<sym> = t949;

    // 0x1421e23cd: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t950;

    // 0x1421e23db: cmp r10d, edi
    *(bytes<0>*)<sym> = t951;

    // 0x1421e23e9: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t952;
    *(uint8_t*)0x7fff001fee46 = t953;
    *(uint8_t*)0x7fff001fee45 = t954;
    *(uint8_t*)0x7fff001fee44 = t955;
    *(uint8_t*)0x7fff001fee43 = t956;
    *(uint8_t*)0x7fff001fee42 = t957;
    *(uint8_t*)0x7fff001fee41 = t958;
    *(uint64_t*)0x7fff001fee40 = v9674;

    // 0x1421e23ec: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t959;
    *(uint8_t*)0x7fff001fee4e = t960;
    *(uint8_t*)0x7fff001fee4d = t961;
    *(uint8_t*)0x7fff001fee4c = t962;
    *(uint8_t*)0x7fff001fee4b = t963;
    *(uint8_t*)0x7fff001fee4a = t964;
    *(uint8_t*)0x7fff001fee49 = t965;
    *(uint64_t*)0x7fff001fee48 = v9138;

    // 0x1421e23f4: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t966;
    *(uint8_t*)0x7fff001fee76 = t967;
    *(uint8_t*)0x7fff001fee75 = t968;
    *(uint8_t*)0x7fff001fee74 = t969;
    *(uint8_t*)0x7fff001fee73 = t970;
    *(uint8_t*)0x7fff001fee72 = t971;
    *(uint8_t*)0x7fff001fee71 = t972;
    *(uint64_t*)0x7fff001fee70 = v9698;

    // 0x1421e23f8: mov qword ptr [r10 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t973;
    *(uint8_t*)0x7fff001fee8e = t974;
    *(uint8_t*)0x7fff001fee8d = t975;
    *(uint8_t*)0x7fff001fee8c = t976;
    *(uint8_t*)0x7fff001fee8b = t977;
    *(uint8_t*)0x7fff001fee8a = t978;
    *(uint8_t*)0x7fff001fee89 = t979;
    *(uint64_t*)0x7fff001fee88 = v9349;

    // 0x1421e23fc: mov qword ptr [r10 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t980;
    *(uint8_t*)0x7fff001fee96 = t981;
    *(uint8_t*)0x7fff001fee95 = t982;
    *(uint8_t*)0x7fff001fee94 = t983;
    *(uint8_t*)0x7fff001fee93 = t984;
    *(uint8_t*)0x7fff001fee92 = t985;
    *(uint8_t*)0x7fff001fee91 = t986;
    *(uint64_t*)0x7fff001fee90 = v9403;

    // 0x1421e2403: add ebx, eax
    *(bytes<0>*)<sym> = t987;

    // 0x1421e2405: neg ebx
    *(bytes<0>*)<sym> = t988;

    // 0x1421e2407: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = t989;

    // 0x1421e242d: movzx eax, sil
    *(bytes<0>*)<sym> = t990;
    *(bytes<0>*)<sym> = t991;

    // 0x1421e244d: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t992;
    *(uint8_t*)0x7fff001fef2e = t993;
    *(uint8_t*)0x7fff001fef2d = t994;
    *(uint8_t*)0x7fff001fef2c = t995;
    *(uint8_t*)0x7fff001fef2b = t996;
    *(uint8_t*)0x7fff001fef2a = t997;
    *(uint8_t*)0x7fff001fef29 = t998;
    *(uint64_t*)0x7fff001fef28 = v9851;

    // 0x1421e24aa: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t999;
    *(uint8_t*)0x7fff001fef3e = t1000;
    *(uint8_t*)0x7fff001fef3d = t1001;
    *(uint8_t*)0x7fff001fef3c = t1002;
    *(uint8_t*)0x7fff001fef3b = t1003;
    *(uint8_t*)0x7fff001fef3a = t1004;
    *(uint8_t*)0x7fff001fef39 = t1005;
    *(uint64_t*)0x7fff001fef38 = v9943;

    // 0x1421e24c9: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1006;
    *(uint8_t*)0x7fff001fef96 = t1007;
    *(uint8_t*)0x7fff001fef95 = t1008;
    *(uint8_t*)0x7fff001fef94 = t1009;
    *(uint8_t*)0x7fff001fef93 = t1010;
    *(uint8_t*)0x7fff001fef92 = t1011;
    *(uint8_t*)0x7fff001fef91 = t1012;
    *(uint64_t*)0x7fff001fef90 = v9978;

    // 0x1421e24de: mov qword ptr [r10 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t1013;
    *(uint8_t*)0x7fff001fef9e = t1014;
    *(uint8_t*)0x7fff001fef9d = t1015;
    *(uint8_t*)0x7fff001fef9c = t1016;
    *(uint8_t*)0x7fff001fef9b = t1017;
    *(uint8_t*)0x7fff001fef9a = t1018;
    *(uint8_t*)0x7fff001fef99 = t1019;
    *(uint64_t*)0x7fff001fef98 = v10011;

    // 0x1421e254e: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1020;
    *(uint8_t*)0x7fff001fefb6 = t1021;
    *(uint8_t*)0x7fff001fefb5 = t1022;
    *(uint8_t*)0x7fff001fefb4 = t1023;
    *(uint8_t*)0x7fff001fefb3 = t1024;
    *(uint8_t*)0x7fff001fefb2 = t1025;
    *(uint8_t*)0x7fff001fefb1 = t1026;
    *(uint64_t*)0x7fff001fefb0 = v10131;

    // 0x1421e25c7: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t1027;
    *(uint8_t*)0x7fff001fefde = t1028;
    *(uint8_t*)0x7fff001fefdd = t1029;
    *(uint8_t*)0x7fff001fefdc = t1030;
    *(uint8_t*)0x7fff001fefdb = t1031;
    *(uint8_t*)0x7fff001fefda = t1032;
    *(uint8_t*)0x7fff001fefd9 = t1033;
    *(uint64_t*)0x7fff001fefd8 = v10263;

    // 0x1421e25fb: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t1034;
    *(uint8_t*)0x7fff001fefe6 = t1035;
    *(uint8_t*)0x7fff001fefe5 = t1036;
    *(uint8_t*)0x7fff001fefe4 = t1037;
    *(uint8_t*)0x7fff001fefe3 = t1038;
    *(uint8_t*)0x7fff001fefe2 = t1039;
    *(uint8_t*)0x7fff001fefe1 = t1040;
    *(uint64_t*)0x7fff001fefe0 = v10318;

    // 0x1404474f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1404474fc;

    // 0x140447504: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x75;
    *(uint64_t*)0x7fff001feff8 = 0x140447508;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1041;
    *(uint8_t*)0x7fff001feff6 = t1042;
    *(uint8_t*)0x7fff001feff5 = t1043;
    *(uint8_t*)0x7fff001feff4 = t1044;
    *(uint8_t*)0x7fff001feff3 = t1045;
    *(uint8_t*)0x7fff001feff2 = t1046;
    *(uint8_t*)0x7fff001feff1 = t1047;
    *(uint64_t*)0x7fff001feff0 = v10485;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1048;
    *(uint8_t*)0x7fff001fefee = t1049;
    *(uint8_t*)0x7fff001fefed = t1050;
    *(uint8_t*)0x7fff001fefec = t1051;
    *(uint8_t*)0x7fff001fefeb = t1052;
    *(uint8_t*)0x7fff001fefea = t1053;
    *(uint8_t*)0x7fff001fefe9 = t1054;
    *(uint64_t*)0x7fff001fefe8 = v10493;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1055;
    *(uint8_t*)0x7fff001fefe6 = t1056;
    *(uint8_t*)0x7fff001fefe5 = t1057;
    *(uint8_t*)0x7fff001fefe4 = t1058;
    *(uint8_t*)0x7fff001fefe3 = t1059;
    *(uint8_t*)0x7fff001fefe2 = t1060;
    *(uint8_t*)0x7fff001fefe1 = t1061;
    *(uint64_t*)0x7fff001fefe0 = v10525;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1062;
    *(uint8_t*)0x7fff001fefde = t1063;
    *(uint8_t*)0x7fff001fefdd = t1064;
    *(uint8_t*)0x7fff001fefdc = t1065;
    *(uint8_t*)0x7fff001fefdb = t1066;
    *(uint8_t*)0x7fff001fefda = t1067;
    *(uint8_t*)0x7fff001fefd9 = t1068;
    *(uint64_t*)0x7fff001fefd8 = v10523;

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
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1083;
    *(uint8_t*)0x0 = t1083;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1084;
    *(uint8_t*)0x0 = t1084;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1085;
    *(uint8_t*)0x0 = t1085;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1086;
    *(uint8_t*)0x0 = t1086;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1087;
    *(uint8_t*)0x0 = t1087;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1088;
    *(uint8_t*)0x0 = t1088;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1089;
    *(uint8_t*)0x0 = t1089;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1090;
    *(uint8_t*)0x0 = t1090;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1091;
    *(uint8_t*)0x0 = t1091;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1092;
    *(uint8_t*)0x0 = t1092;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;
```
