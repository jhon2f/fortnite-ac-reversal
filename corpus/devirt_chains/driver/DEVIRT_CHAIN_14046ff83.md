# Devirtualized pseudocode — chain driver_14046ff83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046ff83` |
| seed | `0xa63b2eee64847edb` |
| insns_emulated | `3544` |
| expected_insns | `1304` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe5ed4c0f957351b2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1211 |
| raw mem_writes | 5665 |
| stmts after lifting | 2604 |
| constant-only writes before fold | 1365 |
| constant-only writes after fold  | 1365 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 719 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0xe5ed4c0f957340ae
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe5ed4c0f957351b4
```

## CSE common sub-expressions

```
    t1 = (v2962 + v2059)
    t2 = (v2994 * v2807)
    t3 = (v3061 * v2807)
    t4 = (v3063 + v2896)
    t5 = (v3067 - v2987)
    t6 = (v3096 + v3088)
    t7 = (v3128 + v3011)
    t8 = (v3143 + v3124)
    t9 = (v3787 ^ v3785)
   t10 = (v3789 * v3785)
   t11 = (v3800 >> 0x3c)
   t12 = (v3809 >> 0x20)
   t13 = (v3811 >> (zext<64>(extract<7:0>(v3802)) & 0x3f))
   t14 = (v3818 ^ v3796)
   t15 = (v3836 ^ v3834)
   t16 = (v3838 * v3834)
   t17 = (v3849 >> 0x3c)
   t18 = (v3858 >> 0x20)
   t19 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
   t20 = (v3832 * v3785)
   t21 = (v3867 ^ v3845)
   t22 = (v3878 * v3834)
   t23 = (v3885 ^ v3874)
   t24 = (v3896 ^ v3889)
   t25 = concat(0x0, ((v3910 == 0) ? 0x1 : 0x0))
   t26 = (v3927 ^ v3925)
   t27 = (v3929 * v3925)
   t28 = (v3940 >> 0x3c)
   t29 = (v3949 >> 0x20)
   t30 = (v3951 >> (zext<64>(extract<7:0>(v3942)) & 0x3f))
   t31 = (v3958 ^ v3936)
   t32 = (v3965 * v3925)
   t33 = (v3972 ^ v3874)
   t34 = (v3994 ^ v3976)
   t35 = concat(0x0, ((v4008 == 0) ? 0x1 : 0x0))
   t36 = (v4003 | v3905)
   t37 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t38 = (v4149 ^ v4147)
   t39 = (v4151 * v4147)
   t40 = (v4162 >> 0x3c)
   t41 = (v4171 >> 0x20)
   t42 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
   t43 = (v4180 ^ v4158)
   t44 = (v4193 * v4147)
   t45 = (v4200 ^ v3874)
   t46 = concat(0x0, ((v4226 == 0) ? 0x1 : 0x0))
   t47 = concat(0x0, ((v4226 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4245)
   t49 = (v4281 ^ v4266)
   t50 = (v4283 * v4266)
   t51 = (v4294 >> 0x3c)
   t52 = (v4303 >> 0x20)
   t53 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t54 = (v4268 ^ v4319)
   t55 = (v4321 * v4319)
   t56 = (v4332 >> 0x3c)
   t57 = (v4341 >> 0x20)
   t58 = (v4343 >> (zext<64>(extract<7:0>(v4334)) & 0x3f))
   t59 = (v4312 ^ v4290)
   t60 = (v4357 * v4266)
   t61 = (v4350 ^ v4328)
   t62 = (v4368 * v4319)
   t63 = zext<?>(v4379)
   t64 = zext<?>(v4382)
   t65 = (v4375 ^ v4364)
   t66 = (v4397 ^ v4390)
   t67 = (v4406 + v4399)
   t68 = (v3768 * v4253)
   t69 = (v4422 - v4416)
   t70 = (v4416 + v3728)
   t71 = zext<?>(v4485)
   t72 = zext<?>(v4495)
   t73 = zext<?>(v4505)
   t74 = zext<?>(v4567)
   t75 = zext<?>(v4636)
   t76 = zext<?>(v4649)
   t77 = zext<?>(v4652)
   t78 = zext<?>(v4660)
   t79 = zext<?>(v4671)
   t80 = zext<?>(v4704)
   t81 = zext<?>(v4716)
   t82 = zext<?>(v4724)
   t83 = zext<?>(v4732)
   t84 = zext<?>(v4740)
   t85 = zext<?>(v4773)
   t86 = zext<?>(v4783)
   t87 = concat(0x0, (((~(v4807) & ~(v4811)) == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4832)
   t90 = zext<?>(v4849)
   t91 = concat(0x0, (((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0))
   t92 = (v4408 >> 0x18)
   t93 = zext<?>(v5015)
   t94 = zext<?>(v5031)
   t95 = zext<?>(v5041)
   t96 = zext<?>(v5052)
   t97 = zext<?>(v5071)
   t98 = zext<?>(v5079)
   t99 = zext<?>(v5091)
  t100 = zext<?>(v5099)
  t101 = zext<?>(v5122)
  t102 = zext<?>(v5143)
  t103 = concat(0x7f, (((~(v5160) & ~(v5164)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5168)
  t105 = concat(extract<63:8>(v5169), ((v5182 == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, ((((~(v4807) & ~(v4811)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0)))
  t107 = concat(0x0, (((((~(v4807) & ~(v4811)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0)) | (((~(v5160) & ~(v5164)) == 1) ? 0x1 : 0x0)))
  t108 = concat(extract<63:8>(v5169), (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5210)
  t110 = concat(0x7f, ((v5224 == 1) ? 0x1 : 0x0))
  t111 = concat(0x0, extract<7:0>(v5143))
  t112 = concat(0x0, ((((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0) & ((v5224 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0) & ((v5224 == 1) ? 0x1 : 0x0)) | (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v5250)
  t115 = zext<?>(v5258)
  t116 = concat(extract<63:8>(v5259), (0x2 * extract<7:0>((v5228 + v5243))))
  t117 = concat(extract<63:8>(v5251), (extract<7:0>(v5250) | (0x2 * extract<7:0>((v5228 + v5243)))))
  t118 = concat(extract<63:8>(v5251), 0x0)
  t119 = concat(extract<63:8>(v5259), (((~(v5292) & ~(v5296)) == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v5144), ((v5305 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, ((((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0) & ((v5305 == 1) ? 0x1 : 0x0)))
  t122 = concat(0x0, (((((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0) & ((v5305 == 1) ? 0x1 : 0x0)) | (((~(v5292) & ~(v5296)) == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, (extract<7:0>(v5143) + (((((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0) & ((v5224 == 1) ? 0x1 : 0x0)) | (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0))))
  t124 = concat(0x0, ((extract<7:0>(v5143) + (((((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0) & ((v5224 == 1) ? 0x1 : 0x0)) | (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0))) + (((((~(v4807) & ~(v4811)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0)) | (((~(v5160) & ~(v5164)) == 1) ? 0x1 : 0x0))))
  t125 = zext<?>(v5355)
  t126 = concat(extract<63:16>(v5356), (zext<16>((((((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0) & ((v5305 == 1) ? 0x1 : 0x0)) | (((~(v5292) & ~(v5296)) == 1) ? 0x1 : 0x0))) * 0x13))
  t127 = concat(0x0, (((extract<7:0>(v5143) + (((((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0) & ((v5224 == 1) ? 0x1 : 0x0)) | (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0))) + (((((~(v4807) & ~(v4811)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0)) | (((~(v5160) & ~(v5164)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>((((((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0) & ((v5305 == 1) ? 0x1 : 0x0)) | (((~(v5292) & ~(v5296)) == 1) ? 0x1 : 0x0))) * 0x13))))
  t128 = zext<?>(v5373)
  t129 = zext<?>(v5376)
  t130 = zext<?>(v5386)
  t131 = zext<?>(v5394)
  t132 = (v5436 * v5444)
  t133 = (v5450 - v5446)
  t134 = (v5446 + v5464)
  t135 = concat(0x6d02e4c2be66ba, v5410)
  t136 = zext<?>(v5476)
  t137 = concat(extract<63:8>(v5477), (v5410 << 0x5))
  t138 = zext<?>(v5486)
  t139 = concat(extract<63:8>(v5487), (v5410 >> 0x3))
  t140 = concat(extract<63:8>(v5477), ((v5410 << 0x5) >>a 0x7))
  t141 = zext<?>(v5503)
  t142 = concat(extract<63:8>(v5251), ((v5511 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5487), ((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)))
  t144 = zext<?>(v5523)
  t145 = concat(extract<63:8>(v5487), (((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)))
  t146 = zext<?>(v5534)
  t147 = concat(extract<63:8>(v5487), ((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) << 0x3))
  t148 = concat(extract<63:8>(v5504), (extract<7:0>((0x4 + v5474)) & 0x7))
  t149 = concat(extract<63:8>(v5504), ((extract<7:0>((0x4 + v5474)) & 0x7) | ((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) << 0x3)))
  t150 = concat(extract<63:8>(v5524), (((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) & 0x7))
  t151 = concat(extract<63:8>(v5535), ((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) & 0x7))
  t152 = concat(0x6d02e4c2be66ba, (v5410 >> 0x6))
  t153 = concat(extract<63:8>(v5487), ((v5584 == 1) ? 0x1 : 0x0))
  t154 = concat(extract<63:8>(v5487), (((v5584 == 1) ? 0x1 : 0x0) & ((v5511 == 1) ? 0x1 : 0x0)))
  t155 = concat(extract<63:8>(v5487), ((((v5584 == 1) ? 0x1 : 0x0) & ((v5511 == 1) ? 0x1 : 0x0)) + (v5410 >> 0x6)))
  t156 = concat(0x6d02e4c2be66ba, (((~(v5605) & ~(v5609)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x6d02e4c2be66, (zext<16>((((~(v5605) & ~(v5609)) == 1) ? 0x1 : 0x0)) * 0x13))
  t158 = concat(extract<63:8>(v5613), (extract<7:0>((zext<16>((((~(v5605) & ~(v5609)) == 1) ? 0x1 : 0x0)) * 0x13)) + ((((v5584 == 1) ? 0x1 : 0x0) & ((v5511 == 1) ? 0x1 : 0x0)) + (v5410 >> 0x6))))
  t159 = concat(extract<63:8>(v5613), ((extract<7:0>((zext<16>((((~(v5605) & ~(v5609)) == 1) ? 0x1 : 0x0)) * 0x13)) + ((((v5584 == 1) ? 0x1 : 0x0) & ((v5511 == 1) ? 0x1 : 0x0)) + (v5410 >> 0x6))) << 0x6))
  t160 = concat(extract<63:8>(v5504), (((extract<7:0>((0x4 + v5474)) & 0x7) | ((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) << 0x3)) & 0x3f))
  t161 = concat(extract<63:8>(v5504), ((((extract<7:0>((0x4 + v5474)) & 0x7) | ((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) << 0x3)) & 0x3f) | ((extract<7:0>((zext<16>((((~(v5605) & ~(v5609)) == 1) ? 0x1 : 0x0)) * 0x13)) + ((((v5584 == 1) ? 0x1 : 0x0) & ((v5511 == 1) ? 0x1 : 0x0)) + (v5410 >> 0x6))) << 0x6)))
  t162 = (v5669 * v5444)
  t163 = (v5712 + v5688)
  t164 = (v5728 - v5738)
  t165 = (v5738 + v5679)
  t166 = (v5783 - v5773)
  t167 = (v5790 - v5750)
  t168 = (v5806 + v5798)
  t169 = (v5773 + v5710)
  t170 = (v5816 + v5750)
  t171 = (v5824 + v5832)
  t172 = (v6202 ^ v6198)
  t173 = (v6204 * v6198)
  t174 = (v6215 >> 0x3c)
  t175 = (v6224 >> 0x20)
  t176 = (v6226 >> (zext<64>(extract<7:0>(v6217)) & 0x3f))
  t177 = (v6233 ^ v6211)
  t178 = (v6249 ^ v6247)
  t179 = (v6253 * v6247)
  t180 = (v6264 >> 0x3c)
  t181 = (v6273 >> 0x20)
  t182 = (v6275 >> (zext<64>(extract<7:0>(v6266)) & 0x3f))
  t183 = (v6240 * v6198)
  t184 = (v6282 ^ v6260)
  t185 = (v6293 * v6247)
  t186 = (v6308 ^ v6306)
  t187 = (v6310 * v6306)
  t188 = (v6321 >> 0x3c)
  t189 = (v6330 >> 0x20)
  t190 = (v6332 >> (zext<64>(extract<7:0>(v6323)) & 0x3f))
  t191 = (v6339 ^ v6317)
  t192 = (v6346 * v6306)
  t193 = (v6353 ^ v6289)
  t194 = (v6364 ^ v6357)
  t195 = (v6375 ^ v6373)
  t196 = (v6377 * v6373)
  t197 = (v6388 >> 0x3c)
  t198 = (v6397 >> 0x20)
  t199 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
  t200 = (v6406 ^ v6384)
  t201 = (v6413 * v6373)
  t202 = (v6420 ^ v6289)
  t203 = (v6431 ^ v6424)
  t204 = (v6304 ^ v6289)
  t205 = (v6458 + v6440)
  t206 = (v6433 | v6366)
  t207 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
  t208 = (v6486 ^ v6484)
  t209 = (v6488 * v6484)
  t210 = (v6499 >> 0x3c)
  t211 = (v6508 >> 0x20)
  t212 = (v6510 >> (zext<64>(extract<7:0>(v6501)) & 0x3f))
  t213 = (v6517 ^ v6495)
  t214 = (v6524 * v6484)
  t215 = (v6531 ^ v6289)
  t216 = concat(0x0, ((v6550 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6556)
  t218 = (v6603 ^ v6601)
  t219 = (v6605 * v6601)
  t220 = (v6616 >> 0x3c)
  t221 = (v6625 >> 0x20)
  t222 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
  t223 = zext<?>(v6643)
  t224 = (v6634 ^ v6612)
  t225 = (v6662 * v6601)
  t226 = (v6669 ^ v3874)
  t227 = (v6460 * v6564)
  t228 = (v6684 - v6680)
  t229 = (v6694 + v6680)
  t230 = (v6673 - v6698)
  t231 = (v6714 + v6706)
  t232 = (v6716 * v6644)
  t233 = (v6766 + v6698)
  t234 = (v6958 - v6770)
  t235 = (v7179 - v6770)
  t236 = (v7181 - v6981)
  t237 = (v7237 + v7189)
  t238 = (v7407 + v6770)
  t239 = (v7417 - v7409)
  t240 = (v7617 - v6770)
  t241 = (v7619 - v6981)
  t242 = (v7635 - v7440)
  t243 = (v7651 + v7643)
  t244 = (v7409 + v4037)
  t245 = (v7661 + v7440)
  t246 = (v7669 + v7694)
  t247 = (v8073 | v6581)
  t248 = (v8082 - v8066)
  t249 = (v8075 * v8084)
  t250 = (v8066 + v8092)
  t251 = (v8108 - v8096)
  t252 = (v8123 + v8115)
  t253 = (v8125 * v6644)
  t254 = (v8092 + v8133)
  t255 = (v8084 - v8137)
  t256 = (v8155 - v8096)
  t257 = (v8096 + v8133)
  t258 = (v8157 - v8133)
  t259 = (v8165 + v8192)
  t260 = (v8173 - v8192)
  t261 = (v8223 + v8198)
  t262 = (v8256 | v4228)
  t263 = (v8263 | v8272)
  t264 = (v8290 | v3912)
  t265 = (v8304 & v8306)
  t266 = (v8308 + v8308)
  t267 = (v8323 + v8306)
  t268 = (v8325 - v8315)
  t269 = (v8343 ^ v8153)
  t270 = (v8352 - v8345)
  t271 = (v8354 * v8297)
  t272 = (v8362 + v8345)
  t273 = (v8376 & v8374)
  t274 = (v8333 & v8374)
  t275 = (v8392 >> 0x24)
  t276 = (v8306 >> 0x23)
  t277 = zext<?>(v8408)
  t278 = zext<?>(v8424)
  t279 = (v8335 & v8374)
  t280 = zext<?>(v8448)
  t281 = zext<?>(v8457)
  t282 = (v8458 << 0x24)
  t283 = (v8466 | v8433)
  t284 = (v8480 * v8473)
  t285 = (v8486 * v8473)
  t286 = (v8488 + v4089)
  t287 = concat(extract<63:8>(v8433), 0x0)
  t288 = concat(extract<63:8>(v8531), 0x1)
  t289 = concat(extract<63:8>(v8531), 0x0)
  t290 = (v8591 + v8482)
  t291 = (v8625 - v8616)
  t292 = (v8635 + v8627)
  t293 = (v8637 * v8297)
  t294 = (v8651 + v8645)
  t295 = (v8716 * v8724)
  t296 = (v8708 + v8726)
  t297 = (v8696 + v8726)
  t298 = (v8732 - v8726)
  t299 = -(v8748)
  t300 = (v8740 + v8785)
  t301 = (v8756 - v8785)
  t302 = (v8764 - v8785)
  t303 = (v8789 + v8813)
  t304 = (v8805 - v8813)
  t305 = (v8345 - v8858)
  t306 = (v8860 * v8724)
  t307 = (v8878 - v8858)
  t308 = (v8882 - v8868)
  t309 = (v8900 + v8892)
  t310 = (v8910 + v8868)
  t311 = (v8890 + v8914)
  t312 = -(v8914)
  t313 = (v8938 + v8922)
  t314 = (v8961 + v2966)
  t315 = (v8985 + v8971)
  t316 = (v9021 - v8876)
  t317 = (v9023 - v9014)
  t318 = (v9033 + v9041)
  t319 = (v9043 * v9045)
  t320 = (v9033 - v9047)
  t321 = (v9059 + v9051)
  t322 = (v9075 - v9047)
  t323 = (v9083 - v9069)
  t324 = (v9101 + v9099)
  t325 = (v9103 * v8872)
  t326 = (v9051 - v9069)
  t327 = (v9115 - v9111)
  t328 = (v9123 + v9041)
  t329 = (v9143 + v9047)
  t330 = (v9151 + v9069)
  t331 = (v9159 + v9111)
  t332 = (v9175 + v9167)
  t333 = (v9177 + v9139)
  t334 = (v9204 - v9206)
  t335 = (v9216 + v9206)
  t336 = (v9228 - v9220)
  t337 = (v9220 + v9238)
  t338 = (v9244 - v9242)
  t339 = (v9254 + v9246)
  t340 = -(v9242)
  t341 = (v9278 - v9276)
  t342 = (v9294 + v9286)
  t343 = (v9220 + v9276)
  t344 = (v9304 + v9238)
  t345 = (v9328 + v9320)
  t346 = (v9403 * v9045)
  t347 = (v9409 * v9045)
  t348 = (v9415 + v9411)
  t349 = (v9417 + 0xcd3b7)
  t350 = (v9411 - v9433)
  t351 = (v9445 + v9437)
  t352 = (v9447 * v8872)
  t353 = (v9437 - v9455)
  t354 = (v9467 + v9459)
  t355 = (v9459 - v9477)
  t356 = (v9489 + v9481)
  t357 = (v9481 - v9499)
  t358 = (v9511 + v9503)
  t359 = (v9405 + v8977)
  t360 = (v9525 + v9433)
  t361 = (v9533 + v9455)
  t362 = (v9541 + v9477)
  t363 = (v9549 + v9499)
  t364 = (v9573 + v9565)
  t365 = (v9575 + v7704)
  t366 = extract<63:56>(v2048)
  t367 = extract<55:48>(v2048)
  t368 = extract<47:40>(v2048)
  t369 = extract<39:32>(v2048)
  t370 = extract<31:24>(v2048)
  t371 = extract<23:16>(v2048)
  t372 = extract<15:8>(v2048)
  t373 = extract<63:56>(v2050)
  t374 = extract<55:48>(v2050)
  t375 = extract<47:40>(v2050)
  t376 = extract<39:32>(v2050)
  t377 = extract<31:24>(v2050)
  t378 = extract<23:16>(v2050)
  t379 = extract<15:8>(v2050)
  t380 = extract<63:56>(v2054)
  t381 = extract<55:48>(v2054)
  t382 = extract<47:40>(v2054)
  t383 = extract<39:32>(v2054)
  t384 = extract<31:24>(v2054)
  t385 = extract<23:16>(v2054)
  t386 = extract<15:8>(v2054)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2056)
  t395 = extract<55:48>(v2056)
  t396 = extract<47:40>(v2056)
  t397 = extract<39:32>(v2056)
  t398 = extract<31:24>(v2056)
  t399 = extract<23:16>(v2056)
  t400 = extract<15:8>(v2056)
  t401 = extract<63:56>(v2051)
  t402 = extract<55:48>(v2051)
  t403 = extract<47:40>(v2051)
  t404 = extract<39:32>(v2051)
  t405 = extract<31:24>(v2051)
  t406 = extract<23:16>(v2051)
  t407 = extract<15:8>(v2051)
  t408 = extract<63:56>(v2053)
  t409 = extract<55:48>(v2053)
  t410 = extract<47:40>(v2053)
  t411 = extract<39:32>(v2053)
  t412 = extract<31:24>(v2053)
  t413 = extract<23:16>(v2053)
  t414 = extract<15:8>(v2053)
  t415 = extract<63:56>(v2055)
  t416 = extract<55:48>(v2055)
  t417 = extract<47:40>(v2055)
  t418 = extract<39:32>(v2055)
  t419 = extract<31:24>(v2055)
  t420 = extract<23:16>(v2055)
  t421 = extract<15:8>(v2055)
  t422 = extract<63:56>(v2057)
  t423 = extract<55:48>(v2057)
  t424 = extract<47:40>(v2057)
  t425 = extract<39:32>(v2057)
  t426 = extract<31:24>(v2057)
  t427 = extract<23:16>(v2057)
  t428 = extract<15:8>(v2057)
  t429 = extract<63:56>(v2403)
  t430 = extract<55:48>(v2403)
  t431 = extract<47:40>(v2403)
  t432 = extract<39:32>(v2403)
  t433 = extract<31:24>(v2403)
  t434 = extract<23:16>(v2403)
  t435 = extract<15:8>(v2403)
  t436 = extract<63:56>(v2059)
  t437 = extract<55:48>(v2059)
  t438 = extract<47:40>(v2059)
  t439 = extract<39:32>(v2059)
  t440 = extract<31:24>(v2059)
  t441 = extract<23:16>(v2059)
  t442 = extract<15:8>(v2059)
  t443 = extract<63:56>(v2049)
  t444 = extract<55:48>(v2049)
  t445 = extract<47:40>(v2049)
  t446 = extract<39:32>(v2049)
  t447 = extract<31:24>(v2049)
  t448 = extract<23:16>(v2049)
  t449 = extract<15:8>(v2049)
  t450 = extract<63:56>(v2966)
  t451 = extract<55:48>(v2966)
  t452 = extract<47:40>(v2966)
  t453 = extract<39:32>(v2966)
  t454 = extract<31:24>(v2966)
  t455 = extract<23:16>(v2966)
  t456 = extract<15:8>(v2966)
  t457 = extract<63:56>(v2807)
  t458 = extract<55:48>(v2807)
  t459 = extract<47:40>(v2807)
  t460 = extract<39:32>(v2807)
  t461 = extract<31:24>(v2807)
  t462 = extract<23:16>(v2807)
  t463 = extract<15:8>(v2807)
  t464 = extract<63:56>(v3874)
  t465 = extract<55:48>(v3874)
  t466 = extract<47:40>(v3874)
  t467 = extract<39:32>(v3874)
  t468 = extract<31:24>(v3874)
  t469 = extract<23:16>(v3874)
  t470 = extract<15:8>(v3874)
  t471 = extract<63:56>(v4050)
  t472 = extract<55:48>(v4050)
  t473 = extract<47:40>(v4050)
  t474 = extract<39:32>(v4050)
  t475 = extract<31:24>(v4050)
  t476 = extract<23:16>(v4050)
  t477 = extract<15:8>(v4050)
  t478 = extract<63:56>(v4063)
  t479 = extract<55:48>(v4063)
  t480 = extract<47:40>(v4063)
  t481 = extract<39:32>(v4063)
  t482 = extract<31:24>(v4063)
  t483 = extract<23:16>(v4063)
  t484 = extract<15:8>(v4063)
  t485 = extract<63:56>(v4076)
  t486 = extract<55:48>(v4076)
  t487 = extract<47:40>(v4076)
  t488 = extract<39:32>(v4076)
  t489 = extract<31:24>(v4076)
  t490 = extract<23:16>(v4076)
  t491 = extract<15:8>(v4076)
  t492 = extract<63:56>(v4089)
  t493 = extract<55:48>(v4089)
  t494 = extract<47:40>(v4089)
  t495 = extract<39:32>(v4089)
  t496 = extract<31:24>(v4089)
  t497 = extract<23:16>(v4089)
  t498 = extract<15:8>(v4089)
  t499 = extract<63:56>(v4102)
  t500 = extract<55:48>(v4102)
  t501 = extract<47:40>(v4102)
  t502 = extract<39:32>(v4102)
  t503 = extract<31:24>(v4102)
  t504 = extract<23:16>(v4102)
  t505 = extract<15:8>(v4102)
  t506 = extract<63:56>(v4115)
  t507 = extract<55:48>(v4115)
  t508 = extract<47:40>(v4115)
  t509 = extract<39:32>(v4115)
  t510 = extract<31:24>(v4115)
  t511 = extract<23:16>(v4115)
  t512 = extract<15:8>(v4115)
  t513 = (v4204 - v4211)
  t514 = (extract<31:0>(v4243) & extract<31:0>(v4145))
  t515 = extract<63:56>(v4246)
  t516 = extract<55:48>(v4246)
  t517 = extract<47:40>(v4246)
  t518 = extract<39:32>(v4246)
  t519 = extract<31:24>(v4245)
  t520 = extract<23:16>(v4245)
  t521 = extract<15:8>(v4245)
  t522 = extract<63:56>(v3011)
  t523 = extract<55:48>(v3011)
  t524 = extract<47:40>(v3011)
  t525 = extract<39:32>(v3011)
  t526 = extract<31:24>(v3011)
  t527 = extract<23:16>(v3011)
  t528 = extract<15:8>(v3011)
  t529 = extract<31:0>(v4375)
  t530 = (v4379 ^ extract<31:0>(v4364))
  t531 = extract<63:56>(v4449)
  t532 = extract<55:48>(v4449)
  t533 = extract<47:40>(v4449)
  t534 = extract<39:32>(v4449)
  t535 = extract<31:24>(v4449)
  t536 = extract<23:16>(v4449)
  t537 = extract<15:8>(v4449)
  t538 = extract<63:56>(v4468)
  t539 = extract<55:48>(v4468)
  t540 = extract<47:40>(v4468)
  t541 = extract<39:32>(v4468)
  t542 = extract<31:24>(v4468)
  t543 = extract<23:16>(v4468)
  t544 = extract<15:8>(v4468)
  t545 = (v4382 ^ 0x91b1e509)
  t546 = (0xfff000 & extract<31:0>(v4408))
  t547 = (0xfff & extract<31:0>(v4408))
  t548 = extract<31:24>(v4505)
  t549 = extract<23:16>(v4505)
  t550 = extract<15:8>(v4505)
  t551 = extract<7:0>(v4505)
  t552 = (v4495 >> 0xc)
  t553 = extract<31:24>(v4567)
  t554 = extract<23:16>(v4567)
  t555 = extract<15:8>(v4567)
  t556 = extract<7:0>(v4567)
  t557 = (v4485 + 0x1ebd6bac)
  t558 = extract<31:0>((v4637 + v4645))
  t559 = (v4636 & 0xa4)
  t560 = (v4652 + v4652)
  t561 = (v4649 - v4660)
  t562 = extract<31:0>((0x1ebd6bac + v4486))
  t563 = extract<31:24>((0x1ebd6bac + v4486))
  t564 = extract<23:16>((0x1ebd6bac + v4486))
  t565 = extract<15:8>((0x1ebd6bac + v4486))
  t566 = extract<7:0>((0x1ebd6bac + v4486))
  t567 = (v4704 & 0x7fff)
  t568 = (v4636 & 0x7fff)
  t569 = (v4649 & 0x7fff)
  t570 = (v4671 & 0x7fff)
  t571 = (v4704 >> 0xf)
  t572 = (v4773 & 0x7fff)
  t573 = extract<31:24>(v4783)
  t574 = extract<23:16>(v4783)
  t575 = extract<15:8>(v4783)
  t576 = (0xa4 - extract<15:0>(v4732))
  t577 = (extract<15:0>(v4716) - extract<15:0>(v4724))
  t578 = (v4773 + extract<31:0>(v4830))
  t579 = (v4832 + extract<31:0>(v4813))
  t580 = (extract<15:0>(v4740) - extract<15:0>(v4732))
  t581 = (v4724 >> 0xe)
  t582 = extract<31:0>((v5016 + (v5023 * 0x2)))
  t583 = extract<31:0>(v4873)
  t584 = (v4849 - v5041)
  t585 = (v5052 << 0xf)
  t586 = (v5071 | v4740)
  t587 = (v4832 & 0x7fff)
  t588 = (v5052 & 0x7fff)
  t589 = extract<31:24>(v5099)
  t590 = extract<23:16>(v5099)
  t591 = extract<15:8>(v5099)
  t592 = (v4849 & 0x7fff)
  t593 = (v4704 >> 0x1e)
  t594 = -(extract<15:0>(v5122))
  t595 = (v5168 & 0x7fff)
  t596 = (extract<15:0>(v4783) - extract<15:0>(v5091))
  t597 = extract<31:0>(v4830)
  t598 = (v5210 & 0x7fff)
  t599 = (v5091 >> 0xe)
  t600 = extract<31:0>((v5228 + v5243))
  t601 = (extract<15:0>(v5099) - extract<15:0>(v5122))
  t602 = (v5041 & 0x7fff)
  t603 = extract<31:0>(v5323)
  t604 = (((extract<7:0>(v5143) + (((((~(v4824) & ~(v4828)) == 1) ? 0x1 : 0x0) & ((v5224 == 1) ? 0x1 : 0x0)) | (((~(v5202) & ~(v5206)) == 1) ? 0x1 : 0x0))) + (((((~(v4807) & ~(v4811)) == 1) ? 0x1 : 0x0) & ((v5182 == 1) ? 0x1 : 0x0)) | (((~(v5160) & ~(v5164)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>((((((~(v4867) & ~(v4871)) == 1) ? 0x1 : 0x0) & ((v5305 == 1) ? 0x1 : 0x0)) | (((~(v5292) & ~(v5296)) == 1) ? 0x1 : 0x0))) * 0x13)))
  t605 = zext<?>(v5372)
  t606 = (v5373 << 0x1e)
  t607 = (v5079 & 0x3fffffff)
  t608 = (v5386 | v5376)
  t609 = extract<31:24>(v5394)
  t610 = extract<23:16>(v5394)
  t611 = extract<15:8>(v5394)
  t612 = extract<7:0>(v5394)
  t613 = extract<31:0>(v5474)
  t614 = extract<31:0>((0x4 + v5474))
  t615 = (extract<7:0>((0x4 + v5474)) & 0x4)
  t616 = extract<31:0>(v5515)
  t617 = extract<31:0>(v5526)
  t618 = (((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) & 0x7)
  t619 = (((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) & 0x7) - (((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) & 0x7))
  t620 = ((((extract<7:0>((0x4 + v5474)) & 0x7) | ((((v5410 >> 0x3) + ((v5511 == 1) ? 0x1 : 0x0)) + ((v5410 << 0x5) >>a 0x7)) << 0x3)) & 0x3f) | ((extract<7:0>((zext<16>((((~(v5605) & ~(v5609)) == 1) ? 0x1 : 0x0)) * 0x13)) + ((((v5584 == 1) ? 0x1 : 0x0) & ((v5511 == 1) ? 0x1 : 0x0)) + (v5410 >> 0x6))) << 0x6))
  t621 = extract<63:56>(v6440)
  t622 = extract<55:48>(v6440)
  t623 = extract<47:40>(v6440)
  t624 = extract<39:32>(v6440)
  t625 = extract<31:24>(v6440)
  t626 = extract<23:16>(v6440)
  t627 = extract<15:8>(v6440)
  t628 = (v6535 - v6542)
  t629 = (extract<31:0>(v6554) & extract<31:0>(v6482))
  t630 = extract<63:56>(v6557)
  t631 = extract<55:48>(v6557)
  t632 = extract<47:40>(v6557)
  t633 = extract<39:32>(v6557)
  t634 = extract<31:24>(v6556)
  t635 = extract<23:16>(v6556)
  t636 = extract<15:8>(v6556)
  t637 = (v4245 & 0x1)
  t638 = extract<63:56>(v6644)
  t639 = extract<55:48>(v6644)
  t640 = extract<47:40>(v6644)
  t641 = extract<39:32>(v6644)
  t642 = extract<31:24>(v6643)
  t643 = extract<23:16>(v6643)
  t644 = extract<15:8>(v6643)
  t645 = extract<63:56>(v7704)
  t646 = extract<55:48>(v7704)
  t647 = extract<47:40>(v7704)
  t648 = extract<39:32>(v7704)
  t649 = extract<31:24>(v7704)
  t650 = extract<23:16>(v7704)
  t651 = extract<15:8>(v7704)
  t652 = (extract<31:0>(v8401) & 0x937fa11)
  t653 = (v8385 - v8378)
  t654 = (extract<31:0>(v8394) + zext<?>(v8418))
  t655 = (v8385 - v8433)
  t656 = (v8424 - (v8408 + zext<?>(v8442)))
  t657 = (v8448 + 0xc9bfd08)
  t658 = extract<63:56>(v8531)
  t659 = extract<55:48>(v8531)
  t660 = extract<47:40>(v8531)
  t661 = extract<39:32>(v8531)
  t662 = extract<31:24>(v8531)
  t663 = extract<23:16>(v8531)
  t664 = extract<15:8>(v8531)
  t665 = extract<63:56>(v8227)
  t666 = extract<55:48>(v8227)
  t667 = extract<47:40>(v8227)
  t668 = extract<39:32>(v8227)
  t669 = extract<31:24>(v8227)
  t670 = extract<23:16>(v8227)
  t671 = extract<15:8>(v8227)
  t672 = extract<63:56>(v8366)
  t673 = extract<55:48>(v8366)
  t674 = extract<47:40>(v8366)
  t675 = extract<39:32>(v8366)
  t676 = extract<31:24>(v8366)
  t677 = extract<23:16>(v8366)
  t678 = extract<15:8>(v8366)
  t679 = extract<63:56>(v8595)
  t680 = extract<55:48>(v8595)
  t681 = extract<47:40>(v8595)
  t682 = extract<39:32>(v8595)
  t683 = extract<31:24>(v8595)
  t684 = extract<23:16>(v8595)
  t685 = extract<15:8>(v8595)
  t686 = extract<63:56>(v8659)
  t687 = extract<55:48>(v8659)
  t688 = extract<47:40>(v8659)
  t689 = extract<39:32>(v8659)
  t690 = extract<31:24>(v8659)
  t691 = extract<23:16>(v8659)
  t692 = extract<15:8>(v8659)
  t693 = extract<63:56>(v8839)
  t694 = extract<55:48>(v8839)
  t695 = extract<47:40>(v8839)
  t696 = extract<39:32>(v8839)
  t697 = extract<31:24>(v8839)
  t698 = extract<23:16>(v8839)
  t699 = extract<15:8>(v8839)
  t700 = extract<63:56>(v8942)
  t701 = extract<55:48>(v8942)
  t702 = extract<47:40>(v8942)
  t703 = extract<39:32>(v8942)
  t704 = extract<31:24>(v8942)
  t705 = extract<23:16>(v8942)
  t706 = extract<15:8>(v8942)
  t707 = extract<63:56>(v8993)
  t708 = extract<55:48>(v8993)
  t709 = extract<47:40>(v8993)
  t710 = extract<39:32>(v8993)
  t711 = extract<31:24>(v8993)
  t712 = extract<23:16>(v8993)
  t713 = extract<15:8>(v8993)
  t714 = extract<63:56>(v9185)
  t715 = extract<55:48>(v9185)
  t716 = extract<47:40>(v9185)
  t717 = extract<39:32>(v9185)
  t718 = extract<31:24>(v9185)
  t719 = extract<23:16>(v9185)
  t720 = extract<15:8>(v9185)
  t721 = extract<63:56>(v9342)
  t722 = extract<55:48>(v9342)
  t723 = extract<47:40>(v9342)
  t724 = extract<39:32>(v9342)
  t725 = extract<31:24>(v9342)
  t726 = extract<23:16>(v9342)
  t727 = extract<15:8>(v9342)
  t728 = extract<7:0>(v9649)
  t729 = (0x2 * extract<7:0>(v9649))
  t730 = (0x3 * extract<7:0>(v9649))
  t731 = (0x4 * extract<7:0>(v9649))
  t732 = (0x5 * extract<7:0>(v9649))
  t733 = (0x6 * extract<7:0>(v9649))
  t734 = (0x7 * extract<7:0>(v9649))
  t735 = (0x8 * extract<7:0>(v9649))
  t736 = (0x9 * extract<7:0>(v9649))
  t737 = (0xa * extract<7:0>(v9649))
  t738 = (0xb * extract<7:0>(v9649))
  t739 = (0xc * extract<7:0>(v9649))
  t740 = (0xd * extract<7:0>(v9649))
  t741 = (0xe * extract<7:0>(v9649))
  t742 = (0xf * extract<7:0>(v9649))
  t743 = (0x10 * extract<7:0>(v9649))
  t744 = (0x11 * extract<7:0>(v9649))
  t745 = (0x12 * extract<7:0>(v9649))
  t746 = (0x13 * extract<7:0>(v9649))
  t747 = (0x14 * extract<7:0>(v9649))
  t748 = (0x15 * extract<7:0>(v9649))
  t749 = (0x16 * extract<7:0>(v9649))
  t750 = (0x17 * extract<7:0>(v9649))
  t751 = (0x18 * extract<7:0>(v9649))
  t752 = (0x19 * extract<7:0>(v9649))
  t753 = (0x1a * extract<7:0>(v9649))
  t754 = (0x1b * extract<7:0>(v9649))
  t755 = (0x1c * extract<7:0>(v9649))
  t756 = (0x1d * extract<7:0>(v9649))
  t757 = (0x1e * extract<7:0>(v9649))
  t758 = (0x1f * extract<7:0>(v9649))
  t759 = (0x20 * extract<7:0>(v9649))
  t760 = (0x21 * extract<7:0>(v9649))
  t761 = (0x22 * extract<7:0>(v9649))
  t762 = (0x23 * extract<7:0>(v9649))
  t763 = (0x24 * extract<7:0>(v9649))
  t764 = (0x25 * extract<7:0>(v9649))
  t765 = (0x26 * extract<7:0>(v9649))
  t766 = (0x27 * extract<7:0>(v9649))
  t767 = (0x28 * extract<7:0>(v9649))
  t768 = (0x29 * extract<7:0>(v9649))
  t769 = (0x2a * extract<7:0>(v9649))
  t770 = (0x2b * extract<7:0>(v9649))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142959760: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14247bcba: mov rbp, rsp
    rbp = v2770;

    // 0x14247bcc4: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14247bccc: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14247bcdb: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14247bce3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14247bd0c: mov r10, r9
    r10 = v2837;

    // 0x14247bd26: mov r9, rcx
    r9 = v2809;

    // 0x14247bd3b: mov rax, rcx
    rax = v2886;

    // 0x14247bd3e: mov r14, rcx
    r14 = v2886;

    // 0x14247bd55: imul rcx, r11
    rcx = v2919;

    // 0x14247bd5c: mov r11, rdi
    r11 = v2792;

    // 0x14247bd74: add rax, qword ptr [r12 + 0x158]
    rax = t1;

    // 0x14247bda1: imul rax, r8
    rax = t2;

    // 0x14247bda5: mov rbx, rax
    rbx = v3007;

    // 0x14247bdc8: mov r15, r9
    r15 = v2869;

    // 0x14247bdcf: mov rdi, rsi
    rdi = v3046;

    // 0x14247bde0: imul rax, r8
    rax = t3;

    // 0x14247bde4: add rax, r14
    rax = t4;

    // 0x14247bde7: mov rsi, rcx
    rsi = v2987;

    // 0x14247bdf1: sub rax, rcx
    rax = t5;

    // 0x14247bdfe: add rcx, rax
    rcx = t6;

    // 0x14247be01: or r10, rdi
    r10 = v3048;

    // 0x14247be08: imul rcx, r10
    rcx = v3098;

    // 0x14247be10: mov r13, r11
    r13 = v2939;

    // 0x14247be1a: add r8, rbx
    r8 = t7;

    // 0x14247be1d: add r8, rcx
    r8 = t8;

    // 0x14247be20: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14247beec: mov r11, rax
    r11 = v3468;

    // 0x14247bfbe: mov rdi, rbx
    rdi = v3011;

    // 0x14247bfc1: xor rdi, rsi
    rdi = t9;

    // 0x14247bfc4: imul rdi, rsi
    rdi = t10;

    // 0x14247bfc8: mov rcx, rdi
    rcx = v3796;

    // 0x14247bfcb: shr rcx, 0x3c
    rcx = t11;

    // 0x14247bfcf: mov r9, rdi
    r9 = v3796;

    // 0x14247bfd2: shr r9, 0x20
    r9 = t12;

    // 0x14247bfd6: shr r9, cl
    r9 = t13;

    // 0x14247bfd9: xor r9, rdi
    r9 = t14;

    // 0x14247bfdc: mov r11, r9
    r11 = v3825;

    // 0x14247bfe9: mov r9, rbx
    r9 = v3011;

    // 0x14247bfec: xor r9, rdi
    r9 = t15;

    // 0x14247bfef: imul r9, rdi
    r9 = t16;

    // 0x14247bff3: mov rcx, r9
    rcx = v3845;

    // 0x14247bff6: shr rcx, 0x3c
    rcx = t17;

    // 0x14247bffa: mov r10, r9
    r10 = v3845;

    // 0x14247bffd: shr r10, 0x20
    r10 = t18;

    // 0x14247c001: shr r10, cl
    r10 = t19;

    // 0x14247c004: imul r11, rsi
    r11 = t20;

    // 0x14247c008: xor r10, r9
    r10 = t21;

    // 0x14247c00b: imul r10, rdi
    r10 = t22;

    // 0x14247c00f: xor r10, r11
    r10 = t23;

    // 0x14247c01e: xor rdi, r10
    rdi = t24;

    // 0x14247c021: setne cl
    rcx = t25;

    // 0x14247c035: mov r9, rbx
    r9 = v3011;

    // 0x14247c038: xor r9, rsi
    r9 = t26;

    // 0x14247c03b: imul r9, rsi
    r9 = t27;

    // 0x14247c03f: mov rcx, r9
    rcx = v3936;

    // 0x14247c042: shr rcx, 0x3c
    rcx = t28;

    // 0x14247c046: mov r10, r9
    r10 = v3936;

    // 0x14247c049: shr r10, 0x20
    r10 = t29;

    // 0x14247c04d: shr r10, cl
    r10 = t30;

    // 0x14247c050: xor r10, r9
    r10 = t31;

    // 0x14247c053: imul r10, rsi
    r10 = t32;

    // 0x14247c057: xor r10, r11
    r10 = t33;

    // 0x14247c06a: xor rcx, r10
    rcx = t34;

    // 0x14247c06d: setne sil
    rsi = t35;

    // 0x14247c07a: or rcx, rdi
    rcx = t36;

    // 0x14247c07d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14247c088: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14247c094: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14247c0a0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14247c0ac: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14247c0bb: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14247c0ca: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14247c0e3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2941;

    // 0x14247c0f2: sete sil
    rsi = t37;

    // 0x14247c100: mov rdi, rbx
    rdi = v3011;

    // 0x14247c103: xor rdi, rdx
    rdi = t38;

    // 0x14247c106: imul rdi, rdx
    rdi = t39;

    // 0x14247c10a: mov rcx, rdi
    rcx = v4158;

    // 0x14247c10d: shr rcx, 0x3c
    rcx = t40;

    // 0x14247c111: mov r9, rdi
    r9 = v4158;

    // 0x14247c114: shr r9, 0x20
    r9 = t41;

    // 0x14247c118: shr r9, cl
    r9 = t42;

    // 0x14247c129: xor r9, rdi
    r9 = t43;

    // 0x14247c12c: imul r9, rdx
    r9 = t44;

    // 0x14247c130: xor r9, r11
    r9 = t45;

    // 0x14247c142: setne cl
    rcx = t46;

    // 0x14247c151: sete al
    rax = t47;

    // 0x14247c154: and eax, esi
    rax = t48;

    // 0x14247c156: mov r10, rax
    r10 = v4246;

    // 0x14247c167: mov r8, rbx
    r8 = v3011;

    // 0x14247c16e: mov rsi, rbx
    rsi = v3011;

    // 0x14247c171: xor rsi, rax
    rsi = t49;

    // 0x14247c174: imul rsi, rax
    rsi = t50;

    // 0x14247c178: mov rcx, rsi
    rcx = v4290;

    // 0x14247c17b: shr rcx, 0x3c
    rcx = t51;

    // 0x14247c17f: mov rdx, rsi
    rdx = v4290;

    // 0x14247c182: shr rdx, 0x20
    rdx = t52;

    // 0x14247c186: shr rdx, cl
    rdx = t53;

    // 0x14247c193: xor r8, rdi
    r8 = t54;

    // 0x14247c196: imul r8, rdi
    r8 = t55;

    // 0x14247c19a: mov rcx, r8
    rcx = v4328;

    // 0x14247c19d: shr rcx, 0x3c
    rcx = t56;

    // 0x14247c1a1: mov r9, r8
    r9 = v4328;

    // 0x14247c1a4: shr r9, 0x20
    r9 = t57;

    // 0x14247c1a8: shr r9, cl
    r9 = t58;

    // 0x14247c1ab: xor rdx, rsi
    rdx = t59;

    // 0x14247c1ae: imul rdx, rax
    rdx = t60;

    // 0x14247c1b2: xor r9, r8
    r9 = t61;

    // 0x14247c1b5: imul r9, rdi
    r9 = t62;

    // 0x14247c1b9: mov eax, r9d
    rax = t63;

    // 0x14247c1bc: xor eax, edx
    rax = t64;

    // 0x14247c1be: xor r9, rdx
    r9 = t65;

    // 0x14247c1cb: xor rdx, r9
    rdx = t66;

    // 0x14247c1d8: add rcx, rdx
    rcx = t67;

    // 0x14247c1db: imul r15, r10
    r15 = t68;

    // 0x14247c1ed: sub rdx, r15
    rdx = t69;

    // 0x14247c1f0: add r15, r14
    r15 = t70;

    // 0x14247c1f7: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4441;

    // 0x14247c1fc: mov r9, rdx
    r9 = v4468;

    // 0x14247c203: xor eax, 0x91b1e509
    rax = t71;

    // 0x14247c20d: and edx, ecx
    rdx = t72;

    // 0x14247c214: and ebx, ecx
    rbx = t73;

    // 0x14247c21c: mov edi, ebx
    rdi = t73;

    // 0x14247c23f: shr edx, 0xc
    rdx = t74;

    // 0x14247c248: mov edi, edx
    rdi = t74;

    // 0x14247c265: add edx, eax
    rdx = t71;

    // 0x14247c267: add edx, 0x1ebd6bac
    rdx = t75;

    // 0x14247c271: mov r13d, edx
    r13 = t75;

    // 0x14247c274: lea r14d, [rdx + rsi]
    r14 = t76;

    // 0x14247c278: and edx, esi
    rdx = t77;

    // 0x14247c27a: add edx, edx
    rdx = t78;

    // 0x14247c27c: mov r11d, r14d
    r11 = t76;

    // 0x14247c27f: sub r14d, edx
    r14 = t79;

    // 0x14247c285: mov r10, rsi
    r10 = v4645;

    // 0x14247c298: lea esi, [rax + 0x1ebd6bac]
    rsi = t80;

    // 0x14247c29e: mov edx, esi
    rdx = t80;

    // 0x14247c2a6: and edx, r9d
    rdx = t81;

    // 0x14247c2a9: and r13d, r9d
    r13 = t82;

    // 0x14247c2ac: and r11d, r9d
    r11 = t83;

    // 0x14247c2af: and r14d, r9d
    r14 = t84;

    // 0x14247c2c2: mov eax, esi
    rax = t80;

    // 0x14247c2c4: shr eax, 0xf
    rax = t85;

    // 0x14247c2c7: mov esi, eax
    rsi = t85;

    // 0x14247c2c9: and esi, r9d
    rsi = t86;

    // 0x14247c2d6: seta r15b
    r15 = t87;

    // 0x14247c2e1: seta r9b
    r9 = t88;

    // 0x14247c2e5: add eax, r9d
    rax = t89;

    // 0x14247c2e8: add r10d, eax
    r10 = t89;

    // 0x14247c2eb: add r10d, r15d
    r10 = t90;

    // 0x14247c2f5: seta r8b
    r8 = t91;

    // 0x14247c2f9: mov edx, dword ptr [rbp - 0xa0]
    rdx = t73;

    // 0x14247c303: mov esi, dword ptr [rbp - 0x9c]
    rsi = t74;

    // 0x14247c30d: shr rcx, 0x18
    rcx = t92;

    // 0x14247c349: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4645;

    // 0x14247c355: shr r13d, 0xe
    r13 = t93;

    // 0x14247c359: add eax, r12d
    rax = t89;

    // 0x14247c35c: lea esi, [r13 + rax*2]
    rsi = t94;

    // 0x14247c363: add esi, r8d
    rsi = t95;

    // 0x14247c366: mov ecx, r10d
    rcx = t90;

    // 0x14247c369: sub ecx, esi
    rcx = t96;

    // 0x14247c36b: add ecx, r12d
    rcx = t96;

    // 0x14247c36e: mov r13d, ecx
    r13 = t96;

    // 0x14247c371: shl ecx, 0xf
    rcx = t97;

    // 0x14247c374: or ecx, r14d
    rcx = t98;

    // 0x14247c377: mov edi, eax
    rdi = t89;

    // 0x14247c37f: and edi, r11d
    rdi = t99;

    // 0x14247c382: and r13d, r11d
    r13 = t100;

    // 0x14247c389: add r10d, r12d
    r10 = t90;

    // 0x14247c38c: and r10d, r11d
    r10 = t101;

    // 0x14247c38f: mov r13, rdx
    r13 = v5004;

    // 0x14247c399: mov edx, dword ptr [rbp - 0xac]
    rdx = t80;

    // 0x14247c39f: shr edx, 0x1e
    rdx = t102;

    // 0x14247c3ad: seta r11b
    r11 = t103;

    // 0x14247c3b1: add eax, r15d
    rax = t104;

    // 0x14247c3b9: sete al
    rax = t105;

    // 0x14247c3bc: and r15b, al
    r15 = t106;

    // 0x14247c3bf: or r15b, r11b
    r15 = t107;

    // 0x14247c3c6: seta al
    rax = t108;

    // 0x14247c3c9: add r12d, r9d
    r12 = t109;

    // 0x14247c3d3: sete r11b
    r11 = t110;

    // 0x14247c3d7: add bl, dl
    rbx = t111;

    // 0x14247c3d9: and r9b, r11b
    r9 = t112;

    // 0x14247c3dc: or r9b, al
    r9 = t113;

    // 0x14247c3df: shr edi, 0xe
    rdi = t114;

    // 0x14247c3e2: lea eax, [rbx + r9]
    rax = t115;

    // 0x14247c3e6: add al, al
    rax = t116;

    // 0x14247c3e8: or dil, al
    rdi = t117;

    // 0x14247c3ef: and dil, r13b
    rdi = t118;

    // 0x14247c3f7: seta al
    rax = t119;

    // 0x14247c400: sete dl
    rdx = t120;

    // 0x14247c403: and r8b, dl
    r8 = t121;

    // 0x14247c406: or r8b, al
    r8 = t122;

    // 0x14247c409: add r8b, dil
    r8 = t122;

    // 0x14247c40c: add bl, r14b
    rbx = t111;

    // 0x14247c40f: add bl, r9b
    rbx = t123;

    // 0x14247c412: add bl, r15b
    rbx = t124;

    // 0x14247c415: mov eax, r8d
    rax = t125;

    // 0x14247c41f: mul r10b
    rax = t126;

    // 0x14247c422: add bl, al
    rbx = t127;

    // 0x14247c424: movzx eax, bl
    rax = t128;

    // 0x14247c427: shl eax, 0x1e
    rax = t129;

    // 0x14247c42f: and ecx, edx
    rcx = t130;

    // 0x14247c431: or ecx, eax
    rcx = t131;

    // 0x14247c433: mov rax, qword ptr [rbp - 0x58]
    rax = v4468;

    // 0x14247c437: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4449;

    // 0x14247c448: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3044;

    // 0x14247c452: mov r11, qword ptr [rbp - 0x70]
    r11 = v3730;

    // 0x14247c466: mov r12, qword ptr [rbp - 0x18]
    r12 = v4246;

    // 0x14247c46a: imul rcx, r12
    rcx = t132;

    // 0x14247c46e: mov r9, qword ptr [rbp - 0x60]
    r9 = v4422;

    // 0x14247c472: sub r9, rcx
    r9 = t133;

    // 0x14247c475: imul r9, qword ptr [rbp - 0x38]
    r9 = v5452;

    // 0x14247c481: add rcx, r13
    rcx = t134;

    // 0x14247c484: mov al, byte ptr [r9 + rcx]
    rax = t135;

    // 0x14247c488: mov ebx, eax
    rbx = t136;

    // 0x14247c48a: shl bl, 5
    rbx = t137;

    // 0x14247c48d: mov esi, eax
    rsi = t138;

    // 0x14247c48f: shr sil, 3
    rsi = t139;

    // 0x14247c493: sar bl, 7
    rbx = t140;

    // 0x14247c496: lea edx, [rax + 4]
    rdx = t141;

    // 0x14247c49c: sete dil
    rdi = t142;

    // 0x14247c4a0: add sil, dil
    rsi = t143;

    // 0x14247c4a3: mov r8d, esi
    r8 = t144;

    // 0x14247c4a6: add sil, bl
    rsi = t145;

    // 0x14247c4a9: mov ebx, esi
    rbx = t146;

    // 0x14247c4ab: shl sil, 3
    rsi = t147;

    // 0x14247c4af: and dl, 7
    rdx = t148;

    // 0x14247c4b2: or dl, sil
    rdx = t149;

    // 0x14247c4b5: and r8b, 7
    r8 = t150;

    // 0x14247c4b9: and bl, 7
    rbx = t151;

    // 0x14247c4bc: shr al, 6
    rax = t152;

    // 0x14247c4c2: sete sil
    rsi = t153;

    // 0x14247c4c6: and sil, dil
    rsi = t154;

    // 0x14247c4c9: add sil, al
    rsi = t155;

    // 0x14247c4cf: seta al
    rax = t156;

    // 0x14247c4d2: mul r10b
    rax = t157;

    // 0x14247c4d5: add al, sil
    rax = t158;

    // 0x14247c4d8: shl al, 6
    rax = t159;

    // 0x14247c4db: and dl, 0x3f
    rdx = t160;

    // 0x14247c4de: or dl, al
    rdx = t161;

    // 0x14247c50e: mov r11, r14
    r11 = v5415;

    // 0x14247c511: imul rdx, r12
    rdx = t162;

    // 0x14247c525: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2939;

    // 0x14247c52f: add r13, rdx
    r13 = t163;

    // 0x14247c536: mov r14, qword ptr [rbp - 0x40]
    r14 = v2871;

    // 0x14247c53a: imul r13, r14
    r13 = v5720;

    // 0x14247c53e: sub rax, r13
    rax = t164;

    // 0x14247c541: imul rax, qword ptr [rbp - 0x28]
    rax = v5742;

    // 0x14247c55a: add r13, rcx
    r13 = t165;

    // 0x14247c56a: sub rcx, r13
    rcx = t166;

    // 0x14247c56d: sub rcx, rax
    rcx = t167;

    // 0x14247c57a: add rdx, rcx
    rdx = t168;

    // 0x14247c57d: add r13, rsi
    r13 = t169;

    // 0x14247c580: add r13, rax
    r13 = t170;

    // 0x14247c583: imul rdx, r8
    rdx = v5808;

    // 0x14247c587: mov rbx, r8
    rbx = v5771;

    // 0x14247c58e: add r13, rdx
    r13 = t171;

    // 0x14247c5bb: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3159;

    // 0x14247c5c2: mov rcx, r8
    rcx = v5893;

    // 0x14247c5d3: mov rax, rcx
    rax = v5897;

    // 0x14247c5d9: mov rsi, rax
    rsi = v5908;

    // 0x14247c5ee: mov r15, r8
    r15 = v5893;

    // 0x14247c5fe: imul rdi, r14
    rdi = v5885;

    // 0x14247c602: add rax, rsi
    rax = v5913;

    // 0x14247c61b: add rcx, rax
    rcx = v5974;

    // 0x14247c61e: add r8, r8
    r8 = v5967;

    // 0x14247c621: mov rsi, rcx
    rsi = v5976;

    // 0x14247c624: sub rcx, r8
    rcx = v5976;

    // 0x14247c627: mov r8, rax
    r8 = v5949;

    // 0x14247c63e: mov r10, rax
    r10 = v5949;

    // 0x14247c679: mov rax, rdx
    rax = v6111;

    // 0x14247c699: imul rcx, rbx
    rcx = v6157;

    // 0x14247c6ae: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4089;

    // 0x14247c6b5: mov rsi, r9
    rsi = v6200;

    // 0x14247c6b8: xor rsi, rdx
    rsi = t172;

    // 0x14247c6bb: imul rsi, rdx
    rsi = t173;

    // 0x14247c6bf: mov rcx, rsi
    rcx = v6211;

    // 0x14247c6c2: shr rcx, 0x3c
    rcx = t174;

    // 0x14247c6c6: mov rax, rsi
    rax = v6211;

    // 0x14247c6c9: shr rax, 0x20
    rax = t175;

    // 0x14247c6cd: shr rax, cl
    rax = t176;

    // 0x14247c6d0: xor rax, rsi
    rax = t177;

    // 0x14247c6dd: mov rdi, r9
    rdi = v6200;

    // 0x14247c6e0: mov r12, r9
    r12 = v6200;

    // 0x14247c6e3: xor rdi, rsi
    rdi = t178;

    // 0x14247c6e6: imul rdi, rsi
    rdi = t179;

    // 0x14247c6ea: mov rcx, rdi
    rcx = v6260;

    // 0x14247c6ed: shr rcx, 0x3c
    rcx = t180;

    // 0x14247c6f1: mov r9, rdi
    r9 = v6260;

    // 0x14247c6f4: shr r9, 0x20
    r9 = t181;

    // 0x14247c6f8: shr r9, cl
    r9 = t182;

    // 0x14247c6fb: imul rax, rdx
    rax = t183;

    // 0x14247c6ff: xor r9, rdi
    r9 = t184;

    // 0x14247c702: imul r9, rsi
    r9 = t185;

    // 0x14247c706: mov r10, r9
    r10 = v6300;

    // 0x14247c713: mov rsi, r12
    rsi = v6251;

    // 0x14247c716: xor rsi, rdx
    rsi = t186;

    // 0x14247c719: imul rsi, rdx
    rsi = t187;

    // 0x14247c71d: mov rcx, rsi
    rcx = v6317;

    // 0x14247c720: shr rcx, 0x3c
    rcx = t188;

    // 0x14247c724: mov rdi, rsi
    rdi = v6317;

    // 0x14247c727: shr rdi, 0x20
    rdi = t189;

    // 0x14247c72b: shr rdi, cl
    rdi = t190;

    // 0x14247c72e: xor rdi, rsi
    rdi = t191;

    // 0x14247c731: imul rdi, rdx
    rdi = t192;

    // 0x14247c735: xor rdi, rax
    rdi = t193;

    // 0x14247c742: xor rdx, rdi
    rdx = t194;

    // 0x14247c74f: mov rdi, r12
    rdi = v6251;

    // 0x14247c752: xor rdi, rsi
    rdi = t195;

    // 0x14247c755: imul rdi, rsi
    rdi = t196;

    // 0x14247c759: mov rcx, rdi
    rcx = v6384;

    // 0x14247c75c: shr rcx, 0x3c
    rcx = t197;

    // 0x14247c760: mov r9, rdi
    r9 = v6384;

    // 0x14247c763: shr r9, 0x20
    r9 = t198;

    // 0x14247c767: shr r9, cl
    r9 = t199;

    // 0x14247c76a: xor r9, rdi
    r9 = t200;

    // 0x14247c76d: imul r9, rsi
    r9 = t201;

    // 0x14247c771: xor r9, rax
    r9 = t202;

    // 0x14247c77e: xor rcx, r9
    rcx = t203;

    // 0x14247c781: xor r10, rax
    r10 = t204;

    // 0x14247c795: add rsi, r10
    rsi = t205;

    // 0x14247c79a: or rcx, rdx
    rcx = t206;

    // 0x14247c79d: sete dil
    rdi = t207;

    // 0x14247c7ab: mov r9, r12
    r9 = v6251;

    // 0x14247c7ae: xor r9, rdx
    r9 = t208;

    // 0x14247c7b1: imul r9, rdx
    r9 = t209;

    // 0x14247c7b5: mov rcx, r9
    rcx = v6495;

    // 0x14247c7b8: shr rcx, 0x3c
    rcx = t210;

    // 0x14247c7bc: mov r10, r9
    r10 = v6495;

    // 0x14247c7bf: shr r10, 0x20
    r10 = t211;

    // 0x14247c7c3: shr r10, cl
    r10 = t212;

    // 0x14247c7c6: xor r10, r9
    r10 = t213;

    // 0x14247c7c9: imul r10, rdx
    r10 = t214;

    // 0x14247c7cd: xor r10, rax
    r10 = t215;

    // 0x14247c7e2: sete al
    rax = t216;

    // 0x14247c7e5: and eax, edi
    rax = t217;

    // 0x14247c7e7: mov r12, rax
    r12 = v6557;

    // 0x14247c7f1: mov rdi, r14
    rdi = v5736;

    // 0x14247c7f6: mov r14, rax
    r14 = v6581;

    // 0x14247c807: mov r9, qword ptr [rbp - 0x78]
    r9 = v3011;

    // 0x14247c80b: xor r9, rax
    r9 = t218;

    // 0x14247c80e: imul r9, rax
    r9 = t219;

    // 0x14247c812: mov rcx, r9
    rcx = v6612;

    // 0x14247c815: shr rcx, 0x3c
    rcx = t220;

    // 0x14247c819: mov rdx, r9
    rdx = v6612;

    // 0x14247c81c: shr rdx, 0x20
    rdx = t221;

    // 0x14247c820: shr rdx, cl
    rdx = t222;

    // 0x14247c823: mov r10, qword ptr [rbp - 0x18]
    r10 = v4246;

    // 0x14247c827: and r10d, edi
    r10 = t223;

    // 0x14247c82e: xor rdx, r9
    rdx = t224;

    // 0x14247c831: imul rdx, rax
    rdx = t225;

    // 0x14247c835: xor rdx, qword ptr [rbp - 0x80]
    rdx = t226;

    // 0x14247c839: imul rsi, r12
    rsi = t227;

    // 0x14247c847: sub rax, rsi
    rax = t228;

    // 0x14247c84a: imul rax, r14
    rax = v6686;

    // 0x14247c84e: add rax, rsi
    rax = t229;

    // 0x14247c851: sub rdx, rax
    rdx = t230;

    // 0x14247c85e: add rbx, rdx
    rbx = t231;

    // 0x14247c86b: mov r8, r15
    r8 = v5936;

    // 0x14247c86e: mov rdi, r15
    rdi = v5936;

    // 0x14247c871: xor rdi, rdx
    rdi = v6724;

    // 0x14247c878: mov rcx, rdi
    rcx = v6737;

    // 0x14247c87f: mov rsi, rdi
    rsi = v6737;

    // 0x14247c889: imul rbx, r10
    rbx = t232;

    // 0x14247c88d: add rbx, rax
    rbx = t233;

    // 0x14247c8a1: mov rdi, r15
    rdi = v5936;

    // 0x14247c8a4: xor rdi, rdx
    rdi = v6789;

    // 0x14247c8ab: mov rcx, rdi
    rcx = v6800;

    // 0x14247c8b2: mov rax, rdi
    rax = v6800;

    // 0x14247c8d0: mov rdi, r15
    rdi = v5936;

    // 0x14247c8d3: xor rdi, r12
    rdi = v6847;

    // 0x14247c8da: mov rcx, rdi
    rcx = v6858;

    // 0x14247c8e1: mov r10, rdi
    r10 = v6858;

    // 0x14247c917: mov r9, r11
    r9 = v5686;

    // 0x14247c91d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3046;

    // 0x14247c92d: sub r12, rbx
    r12 = t234;

    // 0x14247c937: imul r12, rax
    r12 = v6960;

    // 0x14247c94f: mov rdx, r15
    rdx = v5936;

    // 0x14247c952: xor rdx, rax
    rdx = v7001;

    // 0x14247c959: mov rcx, rdx
    rcx = v7012;

    // 0x14247c960: mov rdi, rdx
    rdi = v7012;

    // 0x14247c98a: mov rdi, rax
    rdi = v7086;

    // 0x14247c997: mov rdx, r15
    rdx = v5936;

    // 0x14247c99a: xor rdx, rax
    rdx = v7090;

    // 0x14247c9a1: mov rcx, rdx
    rcx = v7101;

    // 0x14247c9a8: mov r11, rdx
    r11 = v7101;

    // 0x14247c9af: shr r11, cl
    r11 = v7116;

    // 0x14247c9ca: mov rax, r11
    rax = v7161;

    // 0x14247c9cd: sub rax, rbx
    rax = t235;

    // 0x14247c9d0: sub rax, r12
    rax = t236;

    // 0x14247c9dd: mov rsi, r15
    rsi = v5936;

    // 0x14247c9e0: xor rsi, rdx
    rsi = v7197;

    // 0x14247c9e7: mov rcx, rsi
    rcx = v7208;

    // 0x14247c9ee: mov r11, rsi
    r11 = v7208;

    // 0x14247ca02: add r10, rax
    r10 = t237;

    // 0x14247ca16: mov rdx, r15
    rdx = v5936;

    // 0x14247ca19: xor rdx, rax
    rdx = v7258;

    // 0x14247ca20: mov rcx, rdx
    rcx = v7269;

    // 0x14247ca27: mov rsi, rdx
    rsi = v7269;

    // 0x14247ca52: mov rsi, r15
    rsi = v5936;

    // 0x14247ca55: xor rsi, rdx
    rsi = v7325;

    // 0x14247ca5c: mov rcx, rsi
    rcx = v7336;

    // 0x14247ca63: mov r14, rsi
    r14 = v7336;

    // 0x14247ca8b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5771;

    // 0x14247ca92: lea rdi, [r12 + r10]
    rdi = v6981;

    // 0x14247ca96: add rdi, rbx
    rdi = t238;

    // 0x14247caa3: sub r15, rdi
    r15 = t239;

    // 0x14247caad: imul r15, rdx
    r15 = v7419;

    // 0x14247cac1: mov rax, r8
    rax = v6726;

    // 0x14247cac4: xor rax, r9
    rax = v7453;

    // 0x14247cacb: mov rcx, rax
    rcx = v7464;

    // 0x14247cad2: mov r14, rax
    r14 = v7464;

    // 0x14247cafb: mov rsi, rcx
    rsi = v7535;

    // 0x14247cb08: mov r14, r8
    r14 = v6726;

    // 0x14247cb0b: xor r14, rax
    r14 = v7539;

    // 0x14247cb12: mov rcx, r14
    rcx = v7550;

    // 0x14247cb19: mov r8, r14
    r8 = v7550;

    // 0x14247cb36: mov rax, r8
    rax = v7599;

    // 0x14247cb39: sub rax, rbx
    rax = t240;

    // 0x14247cb3c: sub rax, r12
    rax = t241;

    // 0x14247cb3f: sub rax, r10
    rax = v7627;

    // 0x14247cb42: sub rax, r15
    rax = t242;

    // 0x14247cb4f: add rcx, rax
    rcx = t243;

    // 0x14247cb52: add rdi, qword ptr [rbp - 0xe0]
    rdi = t244;

    // 0x14247cb59: add rdi, r15
    rdi = t245;

    // 0x14247cb60: mov r8, rsi
    r8 = v7581;

    // 0x14247cb71: add rdi, rax
    rdi = t246;

    // 0x14247cb74: add rdi, rcx
    rdi = v7696;

    // 0x14247cb7b: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4132;

    // 0x14247cbaa: mov r12, rdi
    r12 = v7723;

    // 0x14247cbb1: mov r11, rdi
    r11 = v7723;

    // 0x14247cbdc: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6179;

    // 0x14247cc03: mov rdx, rdi
    rdx = v7723;

    // 0x14247cc66: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6557;

    // 0x14247cc6a: or rcx, qword ptr [rbp - 0x30]
    rcx = t247;

    // 0x14247cc6e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4050;

    // 0x14247cc75: sub rsi, rax
    rsi = t248;

    // 0x14247cc78: imul rcx, rsi
    rcx = t249;

    // 0x14247cc7c: add rax, rcx
    rax = t250;

    // 0x14247cc89: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3044;

    // 0x14247cc93: sub rdx, rax
    rdx = t251;

    // 0x14247cca0: add r9, rdx
    r9 = t252;

    // 0x14247cca3: imul r9, qword ptr [rbp - 0x18]
    r9 = t253;

    // 0x14247cca8: add rcx, r9
    rcx = t254;

    // 0x14247ccab: sub rsi, rcx
    rsi = t255;

    // 0x14247ccae: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4115;

    // 0x14247ccb5: mov r15, rcx
    r15 = v8153;

    // 0x14247ccb8: sub r15, rax
    r15 = t256;

    // 0x14247ccbb: add rax, r9
    rax = t257;

    // 0x14247ccbe: sub r15, r9
    r15 = t258;

    // 0x14247ccc1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7132;

    // 0x14247ccc5: or rdi, qword ptr [rbp - 0x10]
    rdi = v6968;

    // 0x14247ccc9: mov rdx, rsi
    rdx = v8145;

    // 0x14247cccc: imul rdx, rdi
    rdx = v8190;

    // 0x14247ccd0: mov rbx, rdi
    rbx = v8183;

    // 0x14247ccd3: add rax, rdx
    rax = t259;

    // 0x14247ccd6: sub r15, rdx
    r15 = t260;

    // 0x14247ccd9: mov rdi, r8
    rdi = v7681;

    // 0x14247ccdc: or rdi, qword ptr [rbp - 0x28]
    rdi = v7427;

    // 0x14247cce0: imul r15, rdi
    r15 = v8206;

    // 0x14247cce4: add r15, rax
    r15 = t261;

    // 0x14247cd01: mov r8, qword ptr [rbp - 0x110]
    r8 = v4010;

    // 0x14247cd08: or r8, qword ptr [rbp - 0x98]
    r8 = v8254;

    // 0x14247cd0f: or r8, qword ptr [rbp - 0x108]
    r8 = t262;

    // 0x14247cd16: mov rax, rbx
    rax = v8196;

    // 0x14247cd23: or r8, rax
    r8 = t263;

    // 0x14247cd26: or r8, qword ptr [rbp - 0x128]
    r8 = t264;

    // 0x14247cd37: mov r12, qword ptr [rbp - 0x118]
    r12 = v4076;

    // 0x14247cd3e: and rdx, r12
    rdx = t265;

    // 0x14247cd41: add rdx, rdx
    rdx = t266;

    // 0x14247cd4e: add r14, r12
    r14 = t267;

    // 0x14247cd51: mov rsi, r14
    rsi = v8325;

    // 0x14247cd54: sub r14, rdx
    r14 = t268;

    // 0x14247cd57: mov r11, r10
    r11 = v8246;

    // 0x14247cd5a: xor r11, rcx
    r11 = t269;

    // 0x14247cd5d: mov r9, qword ptr [rbp - 0x120]
    r9 = v4063;

    // 0x14247cd64: sub r9, r11
    r9 = t270;

    // 0x14247cd67: imul r9, r8
    r9 = t271;

    // 0x14247cd6b: add r9, r11
    r9 = t272;

    // 0x14247cd78: mov rcx, r12
    rcx = v8306;

    // 0x14247cd7b: and rcx, rdx
    rcx = t273;

    // 0x14247cd7e: and rsi, rdx
    rsi = t274;

    // 0x14247cd81: mov rax, r12
    rax = v8306;

    // 0x14247cd84: shr rax, 0x24
    rax = t275;

    // 0x14247cd88: shr r12, 0x23
    r12 = t276;

    // 0x14247cd8c: and r12d, 0x937fa11
    r12 = t277;

    // 0x14247cd96: adc eax, 0
    rax = t278;

    // 0x14247cd99: and r14, rdx
    r14 = t279;

    // 0x14247cd9f: sbb eax, r12d
    rax = t280;

    // 0x14247cda2: add eax, 0xc9bfd08
    rax = t281;

    // 0x14247cda7: shl rax, 0x24
    rax = t282;

    // 0x14247cdab: or rax, r14
    rax = t283;

    // 0x14247cdb8: imul rcx, rax
    rcx = t284;

    // 0x14247cdc6: imul rdx, rax
    rdx = t285;

    // 0x14247cdca: add rdx, qword ptr [rbp - 0xc0]
    rdx = t286;

    // 0x14247cdd1: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7068;

    // 0x14247cdde: mov r14b, byte ptr [rbp - 1]
    r14 = t287;

    // 0x14247cde9: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x14247cdf0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7704;

    // 0x14247ce02: setne sil
    rsi = t288;

    // 0x14247ce06: or sil, r14b
    rsi = t288;

    // 0x14247ce09: and sil, al
    rsi = t289;

    // 0x14247ce10: or r15, rdi
    r15 = v8216;

    // 0x14247ce13: imul rdx, r15
    rdx = v8492;

    // 0x14247ce17: add rdx, rcx
    rdx = t290;

    // 0x14247ce2f: mov r14, r13
    r14 = v8106;

    // 0x14247ce32: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4102;

    // 0x14247ce39: sub rdx, rax
    rdx = t291;

    // 0x14247ce46: add rcx, rdx
    rcx = t292;

    // 0x14247ce49: imul rcx, r8
    rcx = t293;

    // 0x14247ce5a: add rdx, rcx
    rdx = t294;

    // 0x14247ce77: mov rax, qword ptr [rbp - 0xc8]
    rax = v3159;

    // 0x14247ce7e: sub r13, rax
    r13 = v8680;

    // 0x14247ce81: mov r9, qword ptr [rbp - 0x30]
    r9 = v6581;

    // 0x14247ce85: imul r13, r9
    r13 = v8686;

    // 0x14247ce89: sub r10, rax
    r10 = v8246;

    // 0x14247ce8c: add rax, r13
    rax = v8696;

    // 0x14247ce92: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6644;

    // 0x14247ce96: imul r10, rdx
    r10 = t295;

    // 0x14247ce9a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6111;

    // 0x14247cea1: add rax, r10
    rax = t296;

    // 0x14247cea4: add r13, r10
    r13 = t297;

    // 0x14247cea7: sub rsi, r10
    rsi = t298;

    // 0x14247ceaa: neg r13
    r13 = t299;

    // 0x14247cead: mov rcx, r13
    rcx = v8764;

    // 0x14247ceb7: imul rcx, rbx
    rcx = v8772;

    // 0x14247cebb: add rax, rcx
    rax = t300;

    // 0x14247cebe: sub rsi, rcx
    rsi = t301;

    // 0x14247cec1: sub r13, rcx
    r13 = t302;

    // 0x14247cec4: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8797;

    // 0x14247cec9: add rax, rsi
    rax = t303;

    // 0x14247cecc: sub r13, rsi
    r13 = t304;

    // 0x14247cecf: mov r10, qword ptr [rbp - 0x48]
    r10 = v7581;

    // 0x14247ced7: add r13, rax
    r13 = v8817;

    // 0x14247cee2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4115;

    // 0x14247cee9: sub r11, rcx
    r11 = t305;

    // 0x14247ceec: imul r11, rdx
    r11 = t306;

    // 0x14247cef0: mov r13, rdx
    r13 = v8724;

    // 0x14247cefd: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2939;

    // 0x14247cf08: sub rax, rcx
    rax = t307;

    // 0x14247cf0b: mov rdx, rcx
    rdx = v8858;

    // 0x14247cf0e: sub rax, r11
    rax = t308;

    // 0x14247cf1b: add rcx, rax
    rcx = t309;

    // 0x14247cf1e: imul rcx, rbx
    rcx = v8902;

    // 0x14247cf22: add rcx, r11
    rcx = t310;

    // 0x14247cf25: add rdx, rcx
    rdx = t311;

    // 0x14247cf28: neg rcx
    rcx = t312;

    // 0x14247cf2b: imul rcx, rdi
    rcx = v8930;

    // 0x14247cf2f: add rcx, rdx
    rcx = t313;

    // 0x14247cf44: add rax, qword ptr [rbp - 0x150]
    rax = t314;

    // 0x14247cf4b: imul rax, r15
    rax = v8963;

    // 0x14247cf59: mov r15, qword ptr [rbp - 0xe8]
    r15 = v2794;

    // 0x14247cf71: add rdx, rax
    rdx = t315;

    // 0x14247cf89: mov r11, qword ptr [rbp - 0x140]
    r11 = v2807;

    // 0x14247cf90: sub r11, rsi
    r11 = t316;

    // 0x14247cf93: mov rdi, rsi
    rdi = v8876;

    // 0x14247cf96: sub r11, rdx
    r11 = t317;

    // 0x14247cfa3: lea rax, [r11 + rcx]
    rax = t318;

    // 0x14247cfa7: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6557;

    // 0x14247cfab: imul rax, rbx
    rax = t319;

    // 0x14247cfaf: sub r11, rax
    r11 = t320;

    // 0x14247cfbc: add r8, r11
    r8 = t321;

    // 0x14247cfbf: imul r8, r9
    r8 = v9061;

    // 0x14247cfc3: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2987;

    // 0x14247cfcd: sub rsi, rax
    rsi = t322;

    // 0x14247cfd0: sub rsi, r8
    rsi = t323;

    // 0x14247cfd3: mov r14, rsi
    r14 = v9091;

    // 0x14247cfe0: add rsi, r14
    rsi = t324;

    // 0x14247cfe3: imul rsi, r13
    rsi = t325;

    // 0x14247cfe7: sub r11, r8
    r11 = t326;

    // 0x14247cfea: sub r11, rsi
    r11 = t327;

    // 0x14247cfed: add r11, rcx
    r11 = t328;

    // 0x14247cff0: imul r11, qword ptr [rbp - 0x98]
    r11 = v9131;

    // 0x14247cffb: add rdx, rax
    rdx = t329;

    // 0x14247cffe: add rdx, r8
    rdx = t330;

    // 0x14247d001: add rdx, rsi
    rdx = t331;

    // 0x14247d00e: add rax, rdx
    rax = t332;

    // 0x14247d011: add rax, r11
    rax = t333;

    // 0x14247d026: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6440;

    // 0x14247d02d: sub rax, rcx
    rax = t334;

    // 0x14247d030: imul rax, r9
    rax = v9208;

    // 0x14247d034: add rax, rcx
    rax = t335;

    // 0x14247d041: sub rcx, rax
    rcx = t336;

    // 0x14247d044: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9230;

    // 0x14247d049: lea rdx, [rax + rcx]
    rdx = t337;

    // 0x14247d04d: mov r8, qword ptr [rbp - 0x80]
    r8 = v7161;

    // 0x14247d051: sub r8, rdx
    r8 = t338;

    // 0x14247d05e: add rsi, r8
    rsi = t339;

    // 0x14247d066: neg rdx
    rdx = t340;

    // 0x14247d069: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4037;

    // 0x14247d070: sub rdx, rsi
    rdx = v9268;

    // 0x14247d073: sub rdx, r11
    rdx = t341;

    // 0x14247d080: add r8, rdx
    r8 = t342;

    // 0x14247d083: add rax, r11
    rax = t343;

    // 0x14247d086: add rax, rcx
    rax = t344;

    // 0x14247d089: add rax, rsi
    rax = v9312;

    // 0x14247d096: add rcx, rax
    rcx = t345;

    // 0x14247d09d: add rcx, r8
    rcx = v9330;

    // 0x14247d0dd: imul rax, rbx
    rax = t346;

    // 0x14247d0eb: imul rdx, rbx
    rdx = t347;

    // 0x14247d0f9: add rcx, rdx
    rcx = t348;

    // 0x14247d0fc: add rcx, 0xcd3b7
    rcx = t349;

    // 0x14247d103: imul rcx, r9
    rcx = v9425;

    // 0x14247d107: sub rdx, rcx
    rdx = t350;

    // 0x14247d114: add rdi, rdx
    rdi = t351;

    // 0x14247d117: imul rdi, r13
    rdi = t352;

    // 0x14247d11b: sub rdx, rdi
    rdx = t353;

    // 0x14247d128: add rsi, rdx
    rsi = t354;

    // 0x14247d12b: imul rsi, qword ptr [rbp - 0x90]
    rsi = v9469;

    // 0x14247d133: sub rdx, rsi
    rdx = t355;

    // 0x14247d140: add r8, rdx
    r8 = t356;

    // 0x14247d143: imul r8, qword ptr [rbp - 0x28]
    r8 = v9491;

    // 0x14247d148: sub rdx, r8
    rdx = t357;

    // 0x14247d155: add r9, rdx
    r9 = t358;

    // 0x14247d15c: add rax, r15
    rax = t359;

    // 0x14247d15f: add rax, rcx
    rax = t360;

    // 0x14247d162: add rax, rdi
    rax = t361;

    // 0x14247d165: add rax, rsi
    rax = t362;

    // 0x14247d168: add rax, r8
    rax = t363;

    // 0x14247d16b: add rax, r9
    rax = v9557;

    // 0x14247d178: add rcx, rax
    rcx = t364;

    // 0x14247d17b: add rcx, qword ptr [rbp - 0x20]
    rcx = t365;

    // 0x14247d186: pop rbp
    rbp = v2057;

    // 0x140465d28: mov rsp, r12
    rsp = v8529;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8227;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8366;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8595;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8659;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8839;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8942;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8993;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9185;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140465d38: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t366;
    *(uint8_t*)0x7fff001fee4e = t367;
    *(uint8_t*)0x7fff001fee4d = t368;
    *(uint8_t*)0x7fff001fee4c = t369;
    *(uint8_t*)0x7fff001fee4b = t370;
    *(uint8_t*)0x7fff001fee4a = t371;
    *(uint8_t*)0x7fff001fee49 = t372;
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
    *(uint8_t*)0x7fff001fee77 = t373;
    *(uint8_t*)0x7fff001fee76 = t374;
    *(uint8_t*)0x7fff001fee75 = t375;
    *(uint8_t*)0x7fff001fee74 = t376;
    *(uint8_t*)0x7fff001fee73 = t377;
    *(uint8_t*)0x7fff001fee72 = t378;
    *(uint8_t*)0x7fff001fee71 = t379;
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
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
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
    *(uint8_t*)0x7fff001feecf = t387;
    *(uint8_t*)0x7fff001feece = t388;
    *(uint8_t*)0x7fff001feecd = t389;
    *(uint8_t*)0x7fff001feecc = t390;
    *(uint8_t*)0x7fff001feecb = t391;
    *(uint8_t*)0x7fff001feeca = t392;
    *(uint8_t*)0x7fff001feec9 = t393;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t394;
    *(uint8_t*)0x7fff001fee26 = t395;
    *(uint8_t*)0x7fff001fee25 = t396;
    *(uint8_t*)0x7fff001fee24 = t397;
    *(uint8_t*)0x7fff001fee23 = t398;
    *(uint8_t*)0x7fff001fee22 = t399;
    *(uint8_t*)0x7fff001fee21 = t400;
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
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t408;
    *(uint8_t*)0x7fff001fef3e = t409;
    *(uint8_t*)0x7fff001fef3d = t410;
    *(uint8_t*)0x7fff001fef3c = t411;
    *(uint8_t*)0x7fff001fef3b = t412;
    *(uint8_t*)0x7fff001fef3a = t413;
    *(uint8_t*)0x7fff001fef39 = t414;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t415;
    *(uint8_t*)0x7fff001fef46 = t416;
    *(uint8_t*)0x7fff001fef45 = t417;
    *(uint8_t*)0x7fff001fef44 = t418;
    *(uint8_t*)0x7fff001fef43 = t419;
    *(uint8_t*)0x7fff001fef42 = t420;
    *(uint8_t*)0x7fff001fef41 = t421;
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
    *(uint8_t*)0x7fff001fef67 = t422;
    *(uint8_t*)0x7fff001fef66 = t423;
    *(uint8_t*)0x7fff001fef65 = t424;
    *(uint8_t*)0x7fff001fef64 = t425;
    *(uint8_t*)0x7fff001fef63 = t426;
    *(uint8_t*)0x7fff001fef62 = t427;
    *(uint8_t*)0x7fff001fef61 = t428;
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
    *(uint8_t*)0x7fff001fef97 = t429;
    *(uint8_t*)0x7fff001fef96 = t430;
    *(uint8_t*)0x7fff001fef95 = t431;
    *(uint8_t*)0x7fff001fef94 = t432;
    *(uint8_t*)0x7fff001fef93 = t433;
    *(uint8_t*)0x7fff001fef92 = t434;
    *(uint8_t*)0x7fff001fef91 = t435;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t436;
    *(uint8_t*)0x7fff001fef9e = t437;
    *(uint8_t*)0x7fff001fef9d = t438;
    *(uint8_t*)0x7fff001fef9c = t439;
    *(uint8_t*)0x7fff001fef9b = t440;
    *(uint8_t*)0x7fff001fef9a = t441;
    *(uint8_t*)0x7fff001fef99 = t442;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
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

    // 0x14046ff9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142959771: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142959782: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14247bcb9: push rbp
    *(uint8_t*)0x7fff001fee37 = t422;
    *(uint8_t*)0x7fff001fee36 = t423;
    *(uint8_t*)0x7fff001fee35 = t424;
    *(uint8_t*)0x7fff001fee34 = t425;
    *(uint8_t*)0x7fff001fee33 = t426;
    *(uint8_t*)0x7fff001fee32 = t427;
    *(uint8_t*)0x7fff001fee31 = t428;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14247bcd4: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x14247bd05: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x973995182677b863;

    // 0x14247bd0f: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v2837;

    // 0x14247bd23: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x973995182677b864;

    // 0x14247bd2d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2871;

    // 0x14247bd41: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x14247bd62: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2941;

    // 0x14247bd7c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t450;
    *(uint8_t*)0x7fff001fece6 = t451;
    *(uint8_t*)0x7fff001fece5 = t452;
    *(uint8_t*)0x7fff001fece4 = t453;
    *(uint8_t*)0x7fff001fece3 = t454;
    *(uint8_t*)0x7fff001fece2 = t455;
    *(uint8_t*)0x7fff001fece1 = t456;
    *(uint64_t*)0x7fff001fece0 = v2966;

    // 0x14247bd9a: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t457;
    *(uint8_t*)0x7fff001fecf6 = t458;
    *(uint8_t*)0x7fff001fecf5 = t459;
    *(uint8_t*)0x7fff001fecf4 = t460;
    *(uint8_t*)0x7fff001fecf3 = t461;
    *(uint8_t*)0x7fff001fecf2 = t462;
    *(uint8_t*)0x7fff001fecf1 = t463;
    *(uint64_t*)0x7fff001fecf0 = v2807;

    // 0x14247bdb2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a7b6d44c5d00905;

    // 0x14247bdb5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14247bdc5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a7b6d44c5d00906;

    // 0x14247bdd2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3046;

    // 0x14247bdea: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x9;
    *(uint8_t*)0x7fff001fecee = 0xc7;
    *(uint8_t*)0x7fff001feced = 0xce;
    *(uint8_t*)0x7fff001fecec = 0x3a;
    *(uint8_t*)0x7fff001feceb = 0x53;
    *(uint8_t*)0x7fff001fecea = 0xf0;
    *(uint8_t*)0x7fff001fece9 = 0xa6;
    *(uint64_t*)0x7fff001fece8 = v2987;

    // 0x14247be04: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3106;

    // 0x14247be13: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2939;

    // 0x14247be28: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3159;

    // 0x14247be63: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x14247be6e: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14247bec4: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247becb: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247bedc: cmp si, r10w
    *(bytes<0>*)<sym> = 0x2107;

    // 0x14247befb: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x5aa4;

    // 0x14247bf1b: cmp r9b, 5
    *(bytes<0>*)<sym> = 0x2;

    // 0x14247bf27: cmp al, r9b
    *(bytes<0>*)<sym> = 0xff;

    // 0x14247bf42: cmp al, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14247bf47: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xd2;
    *(uint8_t*)0x7fff001fed7e = 0x34;
    *(uint8_t*)0x7fff001fed7d = 0x64;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0x79;
    *(uint8_t*)0x7fff001fed7a = 0x8d;
    *(uint8_t*)0x7fff001fed79 = 0x9f;
    *(uint64_t*)0x7fff001fed78 = v3044;

    // 0x14247bf52: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x798d9f13;

    // 0x14247bf7d: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0xad;
    *(uint8_t*)0x7fff001fecfa = 0x52;
    *(uint8_t*)0x7fff001fecf9 = 0x21;
    *(uint64_t*)0x7fff001fecf8 = v3710;

    // 0x14247bf8e: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3730;

    // 0x14247c024: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3912;

    // 0x14247c05a: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v3874;

    // 0x14247c071: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4010;

    // 0x14247c081: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xaa;
    *(uint8_t*)0x7fff001fed56 = 0x5a;
    *(uint8_t*)0x7fff001fed55 = 0xe8;
    *(uint8_t*)0x7fff001fed54 = 0x65;
    *(uint8_t*)0x7fff001fed53 = 0x94;
    *(uint8_t*)0x7fff001fed52 = 0x69;
    *(uint8_t*)0x7fff001fed51 = 0x2d;
    *(uint64_t*)0x7fff001fed50 = v4037;

    // 0x14247c08d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t471;
    *(uint8_t*)0x7fff001feda6 = t472;
    *(uint8_t*)0x7fff001feda5 = t473;
    *(uint8_t*)0x7fff001feda4 = t474;
    *(uint8_t*)0x7fff001feda3 = t475;
    *(uint8_t*)0x7fff001feda2 = t476;
    *(uint8_t*)0x7fff001feda1 = t477;
    *(uint64_t*)0x7fff001feda0 = v4050;

    // 0x14247c099: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t478;
    *(uint8_t*)0x7fff001fed16 = t479;
    *(uint8_t*)0x7fff001fed15 = t480;
    *(uint8_t*)0x7fff001fed14 = t481;
    *(uint8_t*)0x7fff001fed13 = t482;
    *(uint8_t*)0x7fff001fed12 = t483;
    *(uint8_t*)0x7fff001fed11 = t484;
    *(uint64_t*)0x7fff001fed10 = v4063;

    // 0x14247c0a5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t485;
    *(uint8_t*)0x7fff001fed1e = t486;
    *(uint8_t*)0x7fff001fed1d = t487;
    *(uint8_t*)0x7fff001fed1c = t488;
    *(uint8_t*)0x7fff001fed1b = t489;
    *(uint8_t*)0x7fff001fed1a = t490;
    *(uint8_t*)0x7fff001fed19 = t491;
    *(uint64_t*)0x7fff001fed18 = v4076;

    // 0x14247c0b4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t492;
    *(uint8_t*)0x7fff001fed76 = t493;
    *(uint8_t*)0x7fff001fed75 = t494;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint8_t*)0x7fff001fed73 = t496;
    *(uint8_t*)0x7fff001fed72 = t497;
    *(uint8_t*)0x7fff001fed71 = t498;
    *(uint64_t*)0x7fff001fed70 = v4089;

    // 0x14247c0c3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t499;
    *(uint8_t*)0x7fff001fed06 = t500;
    *(uint8_t*)0x7fff001fed05 = t501;
    *(uint8_t*)0x7fff001fed04 = t502;
    *(uint8_t*)0x7fff001fed03 = t503;
    *(uint8_t*)0x7fff001fed02 = t504;
    *(uint8_t*)0x7fff001fed01 = t505;
    *(uint64_t*)0x7fff001fed00 = v4102;

    // 0x14247c0d2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v4115;

    // 0x14247c0eb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4132;

    // 0x14247c13f: cmp r9, rax
    *(bytes<0>*)<sym> = t513;

    // 0x14247c145: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4228;

    // 0x14247c154: and eax, esi
    *(bytes<0>*)<sym> = t514;

    // 0x14247c159: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t515;
    *(uint8_t*)0x7fff001fee1e = t516;
    *(uint8_t*)0x7fff001fee1d = t517;
    *(uint8_t*)0x7fff001fee1c = t518;
    *(uint8_t*)0x7fff001fee1b = t519;
    *(uint8_t*)0x7fff001fee1a = t520;
    *(uint8_t*)0x7fff001fee19 = t521;
    *(uint64_t*)0x7fff001fee18 = v4246;

    // 0x14247c16a: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t522;
    *(uint8_t*)0x7fff001fedbe = t523;
    *(uint8_t*)0x7fff001fedbd = t524;
    *(uint8_t*)0x7fff001fedbc = t525;
    *(uint8_t*)0x7fff001fedbb = t526;
    *(uint8_t*)0x7fff001fedba = t527;
    *(uint8_t*)0x7fff001fedb9 = t528;
    *(uint64_t*)0x7fff001fedb8 = v3011;

    // 0x14247c1b9: mov eax, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x14247c1bc: xor eax, edx
    *(bytes<0>*)<sym> = t530;

    // 0x14247c1e9: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4422;

    // 0x14247c1f3: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t531;
    *(uint8_t*)0x7fff001fede6 = t532;
    *(uint8_t*)0x7fff001fede5 = t533;
    *(uint8_t*)0x7fff001fede4 = t534;
    *(uint8_t*)0x7fff001fede3 = t535;
    *(uint8_t*)0x7fff001fede2 = t536;
    *(uint8_t*)0x7fff001fede1 = t537;
    *(uint64_t*)0x7fff001fede0 = v4449;

    // 0x14247c1ff: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t538;
    *(uint8_t*)0x7fff001fedde = t539;
    *(uint8_t*)0x7fff001feddd = t540;
    *(uint8_t*)0x7fff001feddc = t541;
    *(uint8_t*)0x7fff001feddb = t542;
    *(uint8_t*)0x7fff001fedda = t543;
    *(uint8_t*)0x7fff001fedd9 = t544;
    *(uint64_t*)0x7fff001fedd8 = v4468;

    // 0x14247c203: xor eax, 0x91b1e509
    *(bytes<0>*)<sym> = t545;

    // 0x14247c20d: and edx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x14247c214: and ebx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14247c216: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = t548;
    *(uint8_t*)0x7fff001fed92 = t549;
    *(uint8_t*)0x7fff001fed91 = t550;
    *(uint8_t*)0x7fff001fed90 = t551;
    *(uint32_t*)0x7fff001fed90 = v4505;

    // 0x14247c224: mov dword ptr [rbp - 0xa8], edi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14247c22e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14247c23f: shr edx, 0xc
    *(bytes<0>*)<sym> = t552;

    // 0x14247c242: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint32_t*)0x7fff001fed94 = v4567;

    // 0x14247c25f: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14247c267: add edx, 0x1ebd6bac
    *(bytes<0>*)<sym> = t557;

    // 0x14247c274: lea r14d, [rdx + rsi]
    *(bytes<0>*)<sym> = t558;

    // 0x14247c278: and edx, esi
    *(bytes<0>*)<sym> = t559;

    // 0x14247c27a: add edx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x14247c27f: sub r14d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x14247c288: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4645;

    // 0x14247c298: lea esi, [rax + 0x1ebd6bac]
    *(bytes<0>*)<sym> = t562;

    // 0x14247c2a0: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed87 = t563;
    *(uint8_t*)0x7fff001fed86 = t564;
    *(uint8_t*)0x7fff001fed85 = t565;
    *(uint8_t*)0x7fff001fed84 = t566;
    *(uint32_t*)0x7fff001fed84 = v4704;

    // 0x14247c2a6: and edx, r9d
    *(bytes<0>*)<sym> = t567;

    // 0x14247c2a9: and r13d, r9d
    *(bytes<0>*)<sym> = t568;

    // 0x14247c2ac: and r11d, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x14247c2af: and r14d, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x14247c2bc: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x14247c2c4: shr eax, 0xf
    *(bytes<0>*)<sym> = t571;

    // 0x14247c2c9: and esi, r9d
    *(bytes<0>*)<sym> = t572;

    // 0x14247c2cc: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = t573;
    *(uint8_t*)0x7fff001fedea = t574;
    *(uint8_t*)0x7fff001fede9 = t575;
    *(uint32_t*)0x7fff001fede8 = v4783;

    // 0x14247c2d2: cmp r8w, r11w
    *(bytes<0>*)<sym> = t576;

    // 0x14247c2dd: cmp dx, r13w
    *(bytes<0>*)<sym> = t577;

    // 0x14247c2e5: add eax, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x14247c2eb: add r10d, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x14247c2f1: cmp r14w, r11w
    *(bytes<0>*)<sym> = t580;

    // 0x14247c330: cmp dword ptr [rbp - 0xa8], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247c33a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247c355: shr r13d, 0xe
    *(bytes<0>*)<sym> = t581;

    // 0x14247c35c: lea esi, [r13 + rax*2]
    *(bytes<0>*)<sym> = t582;

    // 0x14247c363: add esi, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x14247c369: sub ecx, esi
    *(bytes<0>*)<sym> = t584;

    // 0x14247c371: shl ecx, 0xf
    *(bytes<0>*)<sym> = t585;

    // 0x14247c374: or ecx, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x14247c37f: and edi, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x14247c382: and r13d, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x14247c385: mov dword ptr [rbp - 0x10], r13d
    *(uint8_t*)0x7fff001fee23 = t589;
    *(uint8_t*)0x7fff001fee22 = t590;
    *(uint8_t*)0x7fff001fee21 = t591;
    *(uint32_t*)0x7fff001fee20 = v5099;

    // 0x14247c38c: and r10d, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x14247c39f: shr edx, 0x1e
    *(bytes<0>*)<sym> = t593;

    // 0x14247c3a5: cmp word ptr [rbp - 0xb0], r10w
    *(bytes<0>*)<sym> = t594;

    // 0x14247c3b1: add eax, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x14247c3b4: test eax, 0x7fff
    *(bytes<0>*)<sym> = t595;

    // 0x14247c3c2: cmp word ptr [rbp - 0x48], di
    *(bytes<0>*)<sym> = t596;

    // 0x14247c3c9: add r12d, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x14247c3cc: test r12d, 0x7fff
    *(bytes<0>*)<sym> = t598;

    // 0x14247c3df: shr edi, 0xe
    *(bytes<0>*)<sym> = t599;

    // 0x14247c3e2: lea eax, [rbx + r9]
    *(bytes<0>*)<sym> = t600;

    // 0x14247c3f2: cmp word ptr [rbp - 0x10], r10w
    *(bytes<0>*)<sym> = t601;

    // 0x14247c3fa: test esi, 0x7fff
    *(bytes<0>*)<sym> = t602;

    // 0x14247c415: mov eax, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x14247c424: movzx eax, bl
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x14247c427: shl eax, 0x1e
    *(bytes<0>*)<sym> = t606;

    // 0x14247c42f: and ecx, edx
    *(bytes<0>*)<sym> = t607;

    // 0x14247c431: or ecx, eax
    *(bytes<0>*)<sym> = t608;

    // 0x14247c43b: mov dword ptr [rax + rdx], ecx
    *(uint8_t*)0x7fff001fecd3 = t609;
    *(uint8_t*)0x7fff001fecd2 = t610;
    *(uint8_t*)0x7fff001fecd1 = t611;
    *(uint8_t*)0x7fff001fecd0 = t612;
    *(uint32_t*)0x7fff001fecd0 = v5394;

    // 0x14247c488: mov ebx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x14247c48d: mov esi, eax
    *(bytes<0>*)<sym> = t613;

    // 0x14247c496: lea edx, [rax + 4]
    *(bytes<0>*)<sym> = t614;

    // 0x14247c499: test dl, 4
    *(bytes<0>*)<sym> = t615;

    // 0x14247c4a3: mov r8d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x14247c4a9: mov ebx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x14247c4bf: test r8b, r8b
    *(bytes<0>*)<sym> = t618;

    // 0x14247c4cc: cmp bl, r8b
    *(bytes<0>*)<sym> = t619;

    // 0x14247c4e0: mov byte ptr [r9 + rcx], dl
    *(uint8_t*)0x7fff001fecd0 = t620;
    *(uint8_t*)0x7fff001fecd0 = t620;

    // 0x14247c553: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x121e173e184b1436;

    // 0x14247c58a: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5771;

    // 0x14247c650: cmp rsi, r10
    *(bytes<0>*)<sym> = v6036;

    // 0x14247c659: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247c66b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe5;
    *(uint8_t*)0x7fff001fede6 = 0xed;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0xf;
    *(uint8_t*)0x7fff001fede3 = 0x95;
    *(uint8_t*)0x7fff001fede2 = 0x73;
    *(uint8_t*)0x7fff001fede1 = 0x40;
    *(uint64_t*)0x7fff001fede0 = v6111;

    // 0x14247c6a0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xe5;
    *(uint8_t*)0x7fff001fedc6 = 0xed;
    *(uint8_t*)0x7fff001fedc5 = 0x4c;
    *(uint8_t*)0x7fff001fedc4 = 0xf;
    *(uint8_t*)0x7fff001fedc3 = 0x95;
    *(uint8_t*)0x7fff001fedc2 = 0x73;
    *(uint8_t*)0x7fff001fedc1 = 0x40;
    *(uint64_t*)0x7fff001fedc0 = v6179;

    // 0x14247c784: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t621;
    *(uint8_t*)0x7fff001fedae = t622;
    *(uint8_t*)0x7fff001fedad = t623;
    *(uint8_t*)0x7fff001fedac = t624;
    *(uint8_t*)0x7fff001fedab = t625;
    *(uint8_t*)0x7fff001fedaa = t626;
    *(uint8_t*)0x7fff001feda9 = t627;
    *(uint64_t*)0x7fff001feda8 = v6440;

    // 0x14247c7da: cmp r10, rax
    *(bytes<0>*)<sym> = t628;

    // 0x14247c7e5: and eax, edi
    *(bytes<0>*)<sym> = t629;

    // 0x14247c7ea: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t630;
    *(uint8_t*)0x7fff001fedfe = t631;
    *(uint8_t*)0x7fff001fedfd = t632;
    *(uint8_t*)0x7fff001fedfc = t633;
    *(uint8_t*)0x7fff001fedfb = t634;
    *(uint8_t*)0x7fff001fedfa = t635;
    *(uint8_t*)0x7fff001fedf9 = t636;
    *(uint64_t*)0x7fff001fedf8 = v6557;

    // 0x14247c7f9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6581;

    // 0x14247c827: and r10d, edi
    *(bytes<0>*)<sym> = t637;

    // 0x14247c82a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t638;
    *(uint8_t*)0x7fff001fee1e = t639;
    *(uint8_t*)0x7fff001fee1d = t640;
    *(uint8_t*)0x7fff001fee1c = t641;
    *(uint8_t*)0x7fff001fee1b = t642;
    *(uint8_t*)0x7fff001fee1a = t643;
    *(uint8_t*)0x7fff001fee19 = t644;
    *(uint64_t*)0x7fff001fee18 = v6644;

    // 0x14247c8f8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x95;
    *(uint8_t*)0x7fff001fedd6 = 0xc0;
    *(uint8_t*)0x7fff001fedd5 = 0x50;
    *(uint8_t*)0x7fff001fedd4 = 0xfa;
    *(uint8_t*)0x7fff001fedd3 = 0xc3;
    *(uint8_t*)0x7fff001fedd2 = 0x74;
    *(uint8_t*)0x7fff001fedd1 = 0x8e;
    *(uint64_t*)0x7fff001fedd0 = v6889;

    // 0x14247c913: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xab;
    *(uint8_t*)0x7fff001fedce = 0xe8;
    *(uint8_t*)0x7fff001fedcd = 0x1f;
    *(uint8_t*)0x7fff001fedcc = 0x36;
    *(uint8_t*)0x7fff001fedcb = 0x12;
    *(uint8_t*)0x7fff001fedca = 0xdf;
    *(uint8_t*)0x7fff001fedc9 = 0xbe;
    *(uint64_t*)0x7fff001fedc8 = v6927;

    // 0x14247c933: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6968;

    // 0x14247c983: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xd7;
    *(uint8_t*)0x7fff001fedde = 0x7d;
    *(uint8_t*)0x7fff001feddd = 0x9b;
    *(uint8_t*)0x7fff001feddc = 0x56;
    *(uint8_t*)0x7fff001feddb = 0xa;
    *(uint8_t*)0x7fff001fedda = 0xd5;
    *(uint8_t*)0x7fff001fedd9 = 0x60;
    *(uint64_t*)0x7fff001fedd8 = v7068;

    // 0x14247c9b8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7132;

    // 0x14247c9c6: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x2;
    *(uint8_t*)0x7fff001fedb6 = 0x31;
    *(uint8_t*)0x7fff001fedb5 = 0x31;
    *(uint8_t*)0x7fff001fedb4 = 0x7d;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0xe9;
    *(uint8_t*)0x7fff001fedb1 = 0x8f;
    *(uint64_t*)0x7fff001fedb0 = v7161;

    // 0x14247caa9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7427;

    // 0x14247caf5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe16999b4287931ec;

    // 0x14247cb32: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x46;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0x1e;
    *(uint8_t*)0x7fff001fedbc = 0x7f;
    *(uint8_t*)0x7fff001fedbb = 0xf;
    *(uint8_t*)0x7fff001fedba = 0x8f;
    *(uint8_t*)0x7fff001fedb9 = 0xe1;
    *(uint64_t*)0x7fff001fedb8 = v7599;

    // 0x14247cb63: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7581;

    // 0x14247cb77: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t645;
    *(uint8_t*)0x7fff001fee16 = t646;
    *(uint8_t*)0x7fff001fee15 = t647;
    *(uint8_t*)0x7fff001fee14 = t648;
    *(uint8_t*)0x7fff001fee13 = t649;
    *(uint8_t*)0x7fff001fee12 = t650;
    *(uint8_t*)0x7fff001fee11 = t651;
    *(uint64_t*)0x7fff001fee10 = v7704;

    // 0x14247cbc2: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247cbcb: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247cbe0: mov qword ptr [rax + r13], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe5;
    *(uint8_t*)0x7fff001ff00e = 0xed;
    *(uint8_t*)0x7fff001ff00d = 0x4c;
    *(uint8_t*)0x7fff001ff00c = 0xf;
    *(uint8_t*)0x7fff001ff00b = 0x95;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0x40;
    *(uint64_t*)0x7fff001ff008 = v7841;

    // 0x14247cc12: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247cc20: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247cc28: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247cc33: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247cd1c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8272;

    // 0x14247cd8c: and r12d, 0x937fa11
    *(bytes<0>*)<sym> = t652;

    // 0x14247cd93: cmp rsi, rcx
    *(bytes<0>*)<sym> = t653;

    // 0x14247cd96: adc eax, 0
    *(bytes<0>*)<sym> = t654;

    // 0x14247cd9c: cmp rsi, r14
    *(bytes<0>*)<sym> = t655;

    // 0x14247cd9f: sbb eax, r12d
    *(bytes<0>*)<sym> = t656;

    // 0x14247cda2: add eax, 0xc9bfd08
    *(bytes<0>*)<sym> = t657;

    // 0x14247cdf4: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t658;
    *(uint8_t*)0x7fff001fee46 = t659;
    *(uint8_t*)0x7fff001fee45 = t660;
    *(uint8_t*)0x7fff001fee44 = t661;
    *(uint8_t*)0x7fff001fee43 = t662;
    *(uint8_t*)0x7fff001fee42 = t663;
    *(uint8_t*)0x7fff001fee41 = t664;
    *(uint64_t*)0x7fff001fee40 = v8531;

    // 0x14247cdf8: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t665;
    *(uint8_t*)0x7fff001fee4e = t666;
    *(uint8_t*)0x7fff001fee4d = t667;
    *(uint8_t*)0x7fff001fee4c = t668;
    *(uint8_t*)0x7fff001fee4b = t669;
    *(uint8_t*)0x7fff001fee4a = t670;
    *(uint8_t*)0x7fff001fee49 = t671;
    *(uint64_t*)0x7fff001fee48 = v8227;

    // 0x14247cdfd: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t672;
    *(uint8_t*)0x7fff001fee76 = t673;
    *(uint8_t*)0x7fff001fee75 = t674;
    *(uint8_t*)0x7fff001fee74 = t675;
    *(uint8_t*)0x7fff001fee73 = t676;
    *(uint8_t*)0x7fff001fee72 = t677;
    *(uint8_t*)0x7fff001fee71 = t678;
    *(uint64_t*)0x7fff001fee70 = v8366;

    // 0x14247ce1a: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t679;
    *(uint8_t*)0x7fff001feece = t680;
    *(uint8_t*)0x7fff001feecd = t681;
    *(uint8_t*)0x7fff001feecc = t682;
    *(uint8_t*)0x7fff001feecb = t683;
    *(uint8_t*)0x7fff001feeca = t684;
    *(uint8_t*)0x7fff001feec9 = t685;
    *(uint64_t*)0x7fff001feec8 = v8595;

    // 0x14247ce5d: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t686;
    *(uint8_t*)0x7fff001fef2e = t687;
    *(uint8_t*)0x7fff001fef2d = t688;
    *(uint8_t*)0x7fff001fef2c = t689;
    *(uint8_t*)0x7fff001fef2b = t690;
    *(uint8_t*)0x7fff001fef2a = t691;
    *(uint8_t*)0x7fff001fef29 = t692;
    *(uint64_t*)0x7fff001fef28 = v8659;

    // 0x14247ceb0: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8196;

    // 0x14247ceda: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t693;
    *(uint8_t*)0x7fff001fef36 = t694;
    *(uint8_t*)0x7fff001fef35 = t695;
    *(uint8_t*)0x7fff001fef34 = t696;
    *(uint8_t*)0x7fff001fef33 = t697;
    *(uint8_t*)0x7fff001fef32 = t698;
    *(uint8_t*)0x7fff001fef31 = t699;
    *(uint64_t*)0x7fff001fef30 = v8839;

    // 0x14247cf32: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t700;
    *(uint8_t*)0x7fff001fef96 = t701;
    *(uint8_t*)0x7fff001fef95 = t702;
    *(uint8_t*)0x7fff001fef94 = t703;
    *(uint8_t*)0x7fff001fef93 = t704;
    *(uint8_t*)0x7fff001fef92 = t705;
    *(uint8_t*)0x7fff001fef91 = t706;
    *(uint64_t*)0x7fff001fef90 = v8942;

    // 0x14247cf74: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v8993;

    // 0x14247d014: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v9185;

    // 0x14247d0a0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t721;
    *(uint8_t*)0x7fff001fefde = t722;
    *(uint8_t*)0x7fff001fefdd = t723;
    *(uint8_t*)0x7fff001fefdc = t724;
    *(uint8_t*)0x7fff001fefdb = t725;
    *(uint8_t*)0x7fff001fefda = t726;
    *(uint8_t*)0x7fff001fefd9 = t727;
    *(uint64_t*)0x7fff001fefd8 = v9342;

    // 0x14247d0b2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x12;
    *(uint8_t*)0x7fff001fefe6 = 0x2;
    *(uint8_t*)0x7fff001fefe5 = 0x1a;
    *(uint8_t*)0x7fff001fefe4 = 0x6a;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0xa6;
    *(uint8_t*)0x7fff001fefe1 = 0x21;
    *(uint64_t*)0x7fff001fefe0 = v9361;

    // 0x14247d0cb: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x6b;
    *(uint8_t*)0x7fff001fefee = 0x8f;
    *(uint8_t*)0x7fff001fefed = 0xb5;
    *(uint8_t*)0x7fff001fefec = 0x90;
    *(uint8_t*)0x7fff001fefeb = 0x6c;
    *(uint8_t*)0x7fff001fefea = 0xea;
    *(uint8_t*)0x7fff001fefe9 = 0xfe;
    *(uint64_t*)0x7fff001fefe8 = v9384;

    // 0x140465d2b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x140465d30;

    // 0x140465d38: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x140465d3c;

    // 0xe5ed4c0f957340ae: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t728;
    *(uint8_t*)0xe5ed4c0f957340ae = t728;

    // 0xe5ed4c0f957340b0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t729;
    *(uint8_t*)0xe5ed4c0f957340ae = t729;

    // 0xe5ed4c0f957340b2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t730;
    *(uint8_t*)0xe5ed4c0f957340ae = t730;

    // 0xe5ed4c0f957340b4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t731;
    *(uint8_t*)0xe5ed4c0f957340ae = t731;

    // 0xe5ed4c0f957340b6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t732;
    *(uint8_t*)0xe5ed4c0f957340ae = t732;

    // 0xe5ed4c0f957340b8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t733;
    *(uint8_t*)0xe5ed4c0f957340ae = t733;

    // 0xe5ed4c0f957340ba: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t734;
    *(uint8_t*)0xe5ed4c0f957340ae = t734;

    // 0xe5ed4c0f957340bc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t735;
    *(uint8_t*)0xe5ed4c0f957340ae = t735;

    // 0xe5ed4c0f957340be: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t736;
    *(uint8_t*)0xe5ed4c0f957340ae = t736;

    // 0xe5ed4c0f957340c0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t737;
    *(uint8_t*)0xe5ed4c0f957340ae = t737;

    // 0xe5ed4c0f957340c2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t738;
    *(uint8_t*)0xe5ed4c0f957340ae = t738;

    // 0xe5ed4c0f957340c4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t739;
    *(uint8_t*)0xe5ed4c0f957340ae = t739;

    // 0xe5ed4c0f957340c6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t740;
    *(uint8_t*)0xe5ed4c0f957340ae = t740;

    // 0xe5ed4c0f957340c8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t741;
    *(uint8_t*)0xe5ed4c0f957340ae = t741;

    // 0xe5ed4c0f957340ca: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t742;
    *(uint8_t*)0xe5ed4c0f957340ae = t742;

    // 0xe5ed4c0f957340cc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t743;
    *(uint8_t*)0xe5ed4c0f957340ae = t743;

    // 0xe5ed4c0f957340ce: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t744;
    *(uint8_t*)0xe5ed4c0f957340ae = t744;

    // 0xe5ed4c0f957340d0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t745;
    *(uint8_t*)0xe5ed4c0f957340ae = t745;

    // 0xe5ed4c0f957340d2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t746;
    *(uint8_t*)0xe5ed4c0f957340ae = t746;

    // 0xe5ed4c0f957340d4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t747;
    *(uint8_t*)0xe5ed4c0f957340ae = t747;

    // 0xe5ed4c0f957340d6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t748;
    *(uint8_t*)0xe5ed4c0f957340ae = t748;

    // 0xe5ed4c0f957340d8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t749;
    *(uint8_t*)0xe5ed4c0f957340ae = t749;

    // 0xe5ed4c0f957340da: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t750;
    *(uint8_t*)0xe5ed4c0f957340ae = t750;

    // 0xe5ed4c0f957340dc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t751;
    *(uint8_t*)0xe5ed4c0f957340ae = t751;

    // 0xe5ed4c0f957340de: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t752;
    *(uint8_t*)0xe5ed4c0f957340ae = t752;

    // 0xe5ed4c0f957340e0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t753;
    *(uint8_t*)0xe5ed4c0f957340ae = t753;

    // 0xe5ed4c0f957340e2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t754;
    *(uint8_t*)0xe5ed4c0f957340ae = t754;

    // 0xe5ed4c0f957340e4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t755;
    *(uint8_t*)0xe5ed4c0f957340ae = t755;

    // 0xe5ed4c0f957340e6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t756;
    *(uint8_t*)0xe5ed4c0f957340ae = t756;

    // 0xe5ed4c0f957340e8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t757;
    *(uint8_t*)0xe5ed4c0f957340ae = t757;

    // 0xe5ed4c0f957340ea: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t758;
    *(uint8_t*)0xe5ed4c0f957340ae = t758;

    // 0xe5ed4c0f957340ec: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t759;
    *(uint8_t*)0xe5ed4c0f957340ae = t759;

    // 0xe5ed4c0f957340ee: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t760;
    *(uint8_t*)0xe5ed4c0f957340ae = t760;

    // 0xe5ed4c0f957340f0: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t761;
    *(uint8_t*)0xe5ed4c0f957340ae = t761;

    // 0xe5ed4c0f957340f2: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t762;
    *(uint8_t*)0xe5ed4c0f957340ae = t762;

    // 0xe5ed4c0f957340f4: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t763;
    *(uint8_t*)0xe5ed4c0f957340ae = t763;

    // 0xe5ed4c0f957340f6: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t764;
    *(uint8_t*)0xe5ed4c0f957340ae = t764;

    // 0xe5ed4c0f957340f8: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t765;
    *(uint8_t*)0xe5ed4c0f957340ae = t765;

    // 0xe5ed4c0f957340fa: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t766;
    *(uint8_t*)0xe5ed4c0f957340ae = t766;

    // 0xe5ed4c0f957340fc: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t767;
    *(uint8_t*)0xe5ed4c0f957340ae = t767;

    // 0xe5ed4c0f957340fe: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t768;
    *(uint8_t*)0xe5ed4c0f957340ae = t768;

    // 0xe5ed4c0f95734100: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t769;
    *(uint8_t*)0xe5ed4c0f957340ae = t769;

    // 0xe5ed4c0f95734102: add byte ptr [rax], al
    *(uint8_t*)0xe5ed4c0f957340ae = t770;
    *(uint8_t*)0xe5ed4c0f957340ae = t770;
```
