# Devirtualized pseudocode — chain driver_140408e26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140408e26` |
| seed | `0x37dadd617d47ba49` |
| insns_emulated | `3688` |
| expected_insns | `1021` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf69631ed912e926` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 978 |
| raw mem_writes | 6547 |
| stmts after lifting | 2463 |
| constant-only writes before fold | 1133 |
| constant-only writes after fold  | 1133 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 560 |
| CSE duplicate RHS avoided | 108 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x8006e139ccfa0626
   rcx = 0xdebdbd0eb132d7e8
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xf69631ed912e928
```

## CSE common sub-expressions

```
    t1 = (v2968 ^ v2966)
    t2 = (v2970 * v2966)
    t3 = (v2981 >> 0x3c)
    t4 = (v2990 >> 0x20)
    t5 = (v2992 >> (zext<64>(extract<7:0>(v2983)) & 0x3f))
    t6 = (v2999 ^ v2977)
    t7 = (v3017 ^ v3015)
    t8 = (v3019 * v3015)
    t9 = (v3030 >> 0x3c)
   t10 = (v3039 >> 0x20)
   t11 = (v3041 >> (zext<64>(extract<7:0>(v3032)) & 0x3f))
   t12 = (v3013 * v2966)
   t13 = (v3048 ^ v3026)
   t14 = (v3059 * v3015)
   t15 = (v3066 ^ v3055)
   t16 = (v3079 ^ v3070)
   t17 = concat(0x0, ((v3093 == 0) ? 0x1 : 0x0))
   t18 = (v3110 ^ v3108)
   t19 = (v3123 * v3108)
   t20 = (v3134 >> 0x3c)
   t21 = (v3143 >> 0x20)
   t22 = (v3145 >> (zext<64>(extract<7:0>(v3136)) & 0x3f))
   t23 = (v3152 ^ v3130)
   t24 = (v3159 * v3108)
   t25 = (v3166 ^ v3077)
   t26 = (v3188 ^ v3170)
   t27 = concat(0x0, ((v3202 == 0) ? 0x1 : 0x0))
   t28 = (v3230 ^ v3228)
   t29 = (v3232 * v3228)
   t30 = (v3243 >> 0x3c)
   t31 = (v3252 >> 0x20)
   t32 = (v3254 >> (zext<64>(extract<7:0>(v3245)) & 0x3f))
   t33 = (v3261 ^ v3239)
   t34 = (v3268 * v3228)
   t35 = (v3275 ^ v3077)
   t36 = (v3286 ^ v3279)
   t37 = concat(0x0, ((v3300 == 0) ? 0x1 : 0x0))
   t38 = (v3642 ^ v3640)
   t39 = (v3644 * v3640)
   t40 = (v3655 >> 0x3c)
   t41 = (v3664 >> 0x20)
   t42 = (v3666 >> (zext<64>(extract<7:0>(v3657)) & 0x3f))
   t43 = (v3673 ^ v3651)
   t44 = (v3680 * v3640)
   t45 = (v3695 ^ v3693)
   t46 = (v3699 * v3693)
   t47 = (v3710 >> 0x3c)
   t48 = (v3719 >> 0x20)
   t49 = (v3721 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
   t50 = (v3728 ^ v3706)
   t51 = (v3735 * v3693)
   t52 = (v3742 ^ v3691)
   t53 = (v3638 ^ v3753)
   t54 = (v3766 * v3753)
   t55 = (v3777 >> 0x3c)
   t56 = (v3786 >> 0x20)
   t57 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t58 = (v3802 ^ v3746)
   t59 = (v3795 ^ v3773)
   t60 = (v3811 * v3753)
   t61 = (v3818 ^ v3691)
   t62 = (v3840 ^ v3822)
   t63 = (v3842 | v3804)
   t64 = (v3697 ^ v3856)
   t65 = (v3858 * v3856)
   t66 = (v3869 >> 0x3c)
   t67 = (v3878 >> 0x20)
   t68 = (v3880 >> (zext<64>(extract<7:0>(v3871)) & 0x3f))
   t69 = (v3887 ^ v3865)
   t70 = (v3894 * v3856)
   t71 = (v3901 ^ v3691)
   t72 = (v3912 ^ v3905)
   t73 = (v3914 | v3849)
   t74 = concat(0x0, ((v3962 == 1) ? 0x1 : 0x0))
   t75 = (v3106 | v3215)
   t76 = (v3975 | v3968)
   t77 = (v4087 * v4069)
   t78 = (v4093 + v4089)
   t79 = (v5181 ^ v5177)
   t80 = (v5183 * v5177)
   t81 = (v5194 >> 0x3c)
   t82 = (v5203 >> 0x20)
   t83 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
   t84 = (v5221 ^ v5219)
   t85 = (v5225 * v5219)
   t86 = (v5236 >> 0x3c)
   t87 = (v5245 >> 0x20)
   t88 = (v5247 >> (zext<64>(extract<7:0>(v5238)) & 0x3f))
   t89 = (v5212 ^ v5190)
   t90 = (v5261 * v5177)
   t91 = (v5254 ^ v5232)
   t92 = (v5272 * v5219)
   t93 = (v5268 ^ v5279)
   t94 = (v5290 + v5283)
   t95 = (v5302 ^ v5300)
   t96 = (v5304 * v5300)
   t97 = (v5315 >> 0x3c)
   t98 = (v5324 >> 0x20)
   t99 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
  t100 = (v5333 ^ v5311)
  t101 = (v5340 * v5300)
  t102 = (v5347 ^ v5279)
  t103 = (v5358 ^ v5351)
  t104 = (v5369 ^ v5367)
  t105 = (v5371 * v5367)
  t106 = (v5382 >> 0x3c)
  t107 = (v5391 >> 0x20)
  t108 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
  t109 = (v5400 ^ v5378)
  t110 = (v5407 * v5367)
  t111 = (v5414 ^ v5279)
  t112 = (v5425 ^ v5418)
  t113 = (v5427 | v5360)
  t114 = concat(0x0, ((v5446 == 1) ? 0x1 : 0x0))
  t115 = (v5452 ^ v5450)
  t116 = (v5454 * v5450)
  t117 = (v5465 >> 0x3c)
  t118 = (v5474 >> 0x20)
  t119 = (v5476 >> (zext<64>(extract<7:0>(v5467)) & 0x3f))
  t120 = (v5483 ^ v5461)
  t121 = (v5490 * v5450)
  t122 = (v5497 ^ v5279)
  t123 = concat(0x0, ((v5523 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5527)
  t125 = (v5528 * v5292)
  t126 = (v5539 | v3088)
  t127 = (v5568 - v5535)
  t128 = (v5570 + 0x76822)
  t129 = (v5541 | v3295)
  t130 = concat(0x0, ((v5602 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5606)
  t132 = (v5620 ^ v5616)
  t133 = (v5622 * v5616)
  t134 = (v5633 >> 0x3c)
  t135 = (v5642 >> 0x20)
  t136 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
  t137 = (v5651 ^ v5629)
  t138 = (v5658 * v5616)
  t139 = (v5665 ^ v3077)
  t140 = (v5586 + v5535)
  t141 = (v5695 - v5687)
  t142 = (v5705 + v5697)
  t143 = (v5707 * v5614)
  t144 = (v5715 + v5687)
  t145 = (v5809 - v5732)
  t146 = (v5823 - v5732)
  t147 = (v5841 + v5833)
  t148 = (v5865 - v5857)
  t149 = (v5877 ^ v5875)
  t150 = (v5879 * v5875)
  t151 = (v5890 >> 0x3c)
  t152 = (v5899 >> 0x20)
  t153 = (v5901 >> (zext<64>(extract<7:0>(v5892)) & 0x3f))
  t154 = (v5908 ^ v5886)
  t155 = (v5919 * v5875)
  t156 = (v5926 ^ v3691)
  t157 = (v5930 - v5732)
  t158 = (v5969 + v5961)
  t159 = (v5857 + v4129)
  t160 = (v5999 + v5991)
  t161 = (v6028 & v5618)
  t162 = (v6030 + v6030)
  t163 = (v6045 + v5618)
  t164 = (v6047 - v6037)
  t165 = (v6067 & v6065)
  t166 = (v6055 & v6065)
  t167 = (v6083 >> 0x25)
  t168 = (v6092 >> 0x24)
  t169 = zext<?>(v6101)
  t170 = zext<?>(v6117)
  t171 = (v6057 & v6065)
  t172 = zext<?>(v6141)
  t173 = zext<?>(v6150)
  t174 = (v6151 << 0x25)
  t175 = (v6159 | v6126)
  t176 = zext<?>(v6177)
  t177 = zext<?>(v6182)
  t178 = zext<?>(v6190)
  t179 = zext<?>(v6199)
  t180 = zext<?>(v6210)
  t181 = (v6219 >> 0x18)
  t182 = (v6230 >> 0x18)
  t183 = zext<?>(v6239)
  t184 = (v6300 - v6173)
  t185 = (v6313 * v6282)
  t186 = (v6321 + v6173)
  t187 = zext<?>(v6335)
  t188 = zext<?>(v6338)
  t189 = zext<?>(v6346)
  t190 = zext<?>(v6354)
  t191 = (v6362 >> 0x19)
  t192 = (v6373 >> 0x19)
  t193 = zext<?>(v6382)
  t194 = zext<?>(v6385)
  t195 = concat(0x0, (((~(v6402) & ~(v6406)) == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v6419) & ~(v6423)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6427)
  t198 = zext<?>(v6438)
  t199 = zext<?>(v6446)
  t200 = zext<?>(v6455)
  t201 = zext<?>(v6464)
  t202 = (v6456 << 0x19)
  t203 = (v6355 | v6472)
  t204 = (v6180 >> 0x31)
  t205 = (v6495 >> 0x31)
  t206 = zext<?>(v6504)
  t207 = (v6364 >> 0x32)
  t208 = (v6486 >> 0x32)
  t209 = concat(0x0, (((~(v6546) & ~(v6550)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6571)
  t211 = concat(0x0, ((v6592 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6596)
  t213 = zext<?>(v6604)
  t214 = concat(0x0, (((~(v6621) & ~(v6625)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6629)
  t216 = zext<?>(v6638)
  t217 = concat(0x0, ((v6659 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6663)
  t219 = zext<?>(v6671)
  t220 = zext<?>(v6679)
  t221 = zext<?>(v6688)
  t222 = zext<?>(v6697)
  t223 = zext<?>(v6706)
  t224 = (v6715 & v6479)
  t225 = (v6707 << 0x32)
  t226 = (v6717 | v6724)
  t227 = (v6738 * v6731)
  t228 = (v6731 - v6325)
  t229 = (v6740 - v6756)
  t230 = zext<?>(v6782)
  t231 = zext<?>(v6785)
  t232 = zext<?>(v6793)
  t233 = zext<?>(v6802)
  t234 = zext<?>(v6807)
  t235 = zext<?>(v6815)
  t236 = zext<?>(v6824)
  t237 = zext<?>(v6827)
  t238 = zext<?>(v6836)
  t239 = (v6844 >> 0x1f)
  t240 = (v6853 >> 0x1e)
  t241 = zext<?>(v6862)
  t242 = concat(0x0, ((v6879 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, (((~(v6896) & ~(v6900)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v6921)
  t245 = zext<?>(v6932)
  t246 = zext<?>(v6937)
  t247 = zext<?>(v6945)
  t248 = zext<?>(v6954)
  t249 = zext<?>(v6963)
  t250 = (v6955 << 0x1f)
  t251 = (v6837 | v6971)
  t252 = (v6985 >> 0x3e)
  t253 = concat(extract<63:8>(v6922), ((v6999 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, (((v6879 == 1) ? 0x1 : 0x0) & ((v6999 == 1) ? 0x1 : 0x0)))
  t255 = concat(extract<63:8>(v6922), ((v7012 == 1) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v6922), (((v7012 == 1) ? 0x1 : 0x0) | (((v6879 == 1) ? 0x1 : 0x0) & ((v6999 == 1) ? 0x1 : 0x0))))
  t257 = concat(extract<63:8>(v6922), ((((v7012 == 1) ? 0x1 : 0x0) | (((v6879 == 1) ? 0x1 : 0x0) & ((v6999 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6987)))
  t258 = zext<?>(v7035)
  t259 = zext<?>(v7043)
  t260 = concat(extract<63:8>(v7044), ((v7057 == 1) ? 0x1 : 0x0))
  t261 = concat(0x0, ((((~(v6896) & ~(v6900)) == 1) ? 0x1 : 0x0) & ((v7057 == 1) ? 0x1 : 0x0)))
  t262 = concat(extract<63:8>(v6964), (((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0))
  t263 = concat(extract<63:8>(v6964), ((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) | ((((~(v6896) & ~(v6900)) == 1) ? 0x1 : 0x0) & ((v7057 == 1) ? 0x1 : 0x0))))
  t264 = (v7085 & v6978)
  t265 = concat(extract<63:8>(v6922), (((((v7012 == 1) ? 0x1 : 0x0) | (((v6879 == 1) ? 0x1 : 0x0) & ((v6999 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6987)) - ((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) | ((((~(v6896) & ~(v6900)) == 1) ? 0x1 : 0x0) & ((v7057 == 1) ? 0x1 : 0x0)))))
  t266 = zext<?>(v7103)
  t267 = (v7104 << 0x3e)
  t268 = (v7087 - v6756)
  t269 = (v7113 + v7106)
  t270 = (v7208 - v7210)
  t271 = (v6780 - v7243)
  t272 = (v7370 * v7331)
  t273 = (v7385 - v7379)
  t274 = (v7379 + v7322)
  t275 = (v7432 * v4069)
  t276 = (v7438 + v7434)
  t277 = (v7440 * v4183)
  t278 = (v7532 - v7525)
  t279 = (v7534 * v6282)
  t280 = (v7544 + v7542)
  t281 = (v7548 - v7544)
  t282 = (v7579 - v4222)
  t283 = (v7622 * v7350)
  t284 = (v7616 - v7630)
  t285 = (v7642 + v7634)
  t286 = (v7664 + v7656)
  t287 = (v7690 + v7688)
  t288 = (v7723 - v7558)
  t289 = (v7773 * v7775)
  t290 = (v7775 - v7781)
  t291 = (v7777 - v7781)
  t292 = (v7781 + v7791)
  t293 = (v7795 - v7791)
  t294 = (v7783 - v7791)
  t295 = (v7811 * v7827)
  t296 = (v7803 + v7829)
  t297 = (v7819 - v7829)
  t298 = (v7885 * v4069)
  t299 = (v7891 + v7887)
  t300 = (v7893 * v4209)
  t301 = (v7916 * v7918)
  t302 = (v7920 - v7924)
  t303 = (v7926 * v7827)
  t304 = (v7934 + v7924)
  t305 = (v7918 + v7938)
  t306 = -(v7938)
  t307 = (v7725 - v7985)
  t308 = (v7999 * v7987)
  t309 = (v8006 + v7985)
  t310 = (v8060 - v8058)
  t311 = (v8070 + v8062)
  t312 = (v8058 + v4129)
  t313 = (v8094 + v8092)
  t314 = (v8123 + v7630)
  t315 = (v8163 + v8155)
  t316 = (v8165 + v6009)
  t317 = (v8335 * v8333)
  t318 = (v8341 >> 0x20)
  t319 = (v8350 >> 0x3c)
  t320 = (v8343 >> (zext<64>(extract<7:0>(v8352)) & 0x3f))
  t321 = (v8359 ^ v8337)
  t322 = (v8366 * v8333)
  t323 = (v8373 ^ v8331)
  t324 = (v8384 * v8377)
  t325 = (v8390 ^ v8331)
  t326 = (v8392 ^ v8386)
  t327 = (v8406 * v8377)
  t328 = (v8412 ^ v8408)
  t329 = (v8421 * v8377)
  t330 = (v8427 - v8423)
  t331 = extract<63:56>(v2048)
  t332 = extract<55:48>(v2048)
  t333 = extract<47:40>(v2048)
  t334 = extract<39:32>(v2048)
  t335 = extract<31:24>(v2048)
  t336 = extract<23:16>(v2048)
  t337 = extract<15:8>(v2048)
  t338 = extract<63:56>(v2050)
  t339 = extract<55:48>(v2050)
  t340 = extract<47:40>(v2050)
  t341 = extract<39:32>(v2050)
  t342 = extract<31:24>(v2050)
  t343 = extract<23:16>(v2050)
  t344 = extract<15:8>(v2050)
  t345 = extract<63:56>(v2054)
  t346 = extract<55:48>(v2054)
  t347 = extract<47:40>(v2054)
  t348 = extract<39:32>(v2054)
  t349 = extract<31:24>(v2054)
  t350 = extract<23:16>(v2054)
  t351 = extract<15:8>(v2054)
  t352 = extract<63:56>(v2058)
  t353 = extract<55:48>(v2058)
  t354 = extract<47:40>(v2058)
  t355 = extract<39:32>(v2058)
  t356 = extract<31:24>(v2058)
  t357 = extract<23:16>(v2058)
  t358 = extract<15:8>(v2058)
  t359 = extract<63:56>(v2056)
  t360 = extract<55:48>(v2056)
  t361 = extract<47:40>(v2056)
  t362 = extract<39:32>(v2056)
  t363 = extract<31:24>(v2056)
  t364 = extract<23:16>(v2056)
  t365 = extract<15:8>(v2056)
  t366 = extract<63:56>(v2051)
  t367 = extract<55:48>(v2051)
  t368 = extract<47:40>(v2051)
  t369 = extract<39:32>(v2051)
  t370 = extract<31:24>(v2051)
  t371 = extract<23:16>(v2051)
  t372 = extract<15:8>(v2051)
  t373 = extract<63:56>(v2053)
  t374 = extract<55:48>(v2053)
  t375 = extract<47:40>(v2053)
  t376 = extract<39:32>(v2053)
  t377 = extract<31:24>(v2053)
  t378 = extract<23:16>(v2053)
  t379 = extract<15:8>(v2053)
  t380 = extract<63:56>(v2055)
  t381 = extract<55:48>(v2055)
  t382 = extract<47:40>(v2055)
  t383 = extract<39:32>(v2055)
  t384 = extract<31:24>(v2055)
  t385 = extract<23:16>(v2055)
  t386 = extract<15:8>(v2055)
  t387 = extract<63:56>(v2057)
  t388 = extract<55:48>(v2057)
  t389 = extract<47:40>(v2057)
  t390 = extract<39:32>(v2057)
  t391 = extract<31:24>(v2057)
  t392 = extract<23:16>(v2057)
  t393 = extract<15:8>(v2057)
  t394 = extract<63:56>(v2403)
  t395 = extract<55:48>(v2403)
  t396 = extract<47:40>(v2403)
  t397 = extract<39:32>(v2403)
  t398 = extract<31:24>(v2403)
  t399 = extract<23:16>(v2403)
  t400 = extract<15:8>(v2403)
  t401 = extract<63:56>(v2059)
  t402 = extract<55:48>(v2059)
  t403 = extract<47:40>(v2059)
  t404 = extract<39:32>(v2059)
  t405 = extract<31:24>(v2059)
  t406 = extract<23:16>(v2059)
  t407 = extract<15:8>(v2059)
  t408 = extract<63:56>(v2049)
  t409 = extract<55:48>(v2049)
  t410 = extract<47:40>(v2049)
  t411 = extract<39:32>(v2049)
  t412 = extract<31:24>(v2049)
  t413 = extract<23:16>(v2049)
  t414 = extract<15:8>(v2049)
  t415 = extract<63:56>(v3088)
  t416 = extract<55:48>(v3088)
  t417 = extract<47:40>(v3088)
  t418 = extract<39:32>(v3088)
  t419 = extract<31:24>(v3088)
  t420 = extract<23:16>(v3088)
  t421 = extract<15:8>(v3088)
  t422 = extract<63:56>(v2807)
  t423 = extract<55:48>(v2807)
  t424 = extract<47:40>(v2807)
  t425 = extract<39:32>(v2807)
  t426 = extract<31:24>(v2807)
  t427 = extract<23:16>(v2807)
  t428 = extract<15:8>(v2807)
  t429 = extract<63:56>(v3077)
  t430 = extract<55:48>(v3077)
  t431 = extract<47:40>(v3077)
  t432 = extract<39:32>(v3077)
  t433 = extract<31:24>(v3077)
  t434 = extract<23:16>(v3077)
  t435 = extract<15:8>(v3077)
  t436 = extract<63:56>(v3197)
  t437 = extract<55:48>(v3197)
  t438 = extract<47:40>(v3197)
  t439 = extract<39:32>(v3197)
  t440 = extract<31:24>(v3197)
  t441 = extract<23:16>(v3197)
  t442 = extract<15:8>(v3197)
  t443 = extract<63:56>(v3295)
  t444 = extract<55:48>(v3295)
  t445 = extract<47:40>(v3295)
  t446 = extract<39:32>(v3295)
  t447 = extract<31:24>(v3295)
  t448 = extract<23:16>(v3295)
  t449 = extract<15:8>(v3295)
  t450 = extract<63:56>(v3638)
  t451 = extract<55:48>(v3638)
  t452 = extract<47:40>(v3638)
  t453 = extract<39:32>(v3638)
  t454 = extract<31:24>(v3638)
  t455 = extract<23:16>(v3638)
  t456 = extract<15:8>(v3638)
  t457 = extract<63:56>(v3691)
  t458 = extract<55:48>(v3691)
  t459 = extract<47:40>(v3691)
  t460 = extract<39:32>(v3691)
  t461 = extract<31:24>(v3691)
  t462 = extract<23:16>(v3691)
  t463 = extract<15:8>(v3691)
  t464 = extract<63:56>(v4069)
  t465 = extract<55:48>(v4069)
  t466 = extract<47:40>(v4069)
  t467 = extract<39:32>(v4069)
  t468 = extract<31:24>(v4069)
  t469 = extract<23:16>(v4069)
  t470 = extract<15:8>(v4069)
  t471 = extract<63:56>(v4142)
  t472 = extract<55:48>(v4142)
  t473 = extract<47:40>(v4142)
  t474 = extract<39:32>(v4142)
  t475 = extract<31:24>(v4142)
  t476 = extract<23:16>(v4142)
  t477 = extract<15:8>(v4142)
  t478 = extract<63:56>(v4155)
  t479 = extract<55:48>(v4155)
  t480 = extract<47:40>(v4155)
  t481 = extract<39:32>(v4155)
  t482 = extract<31:24>(v4155)
  t483 = extract<23:16>(v4155)
  t484 = extract<15:8>(v4155)
  t485 = extract<63:56>(v4183)
  t486 = extract<55:48>(v4183)
  t487 = extract<47:40>(v4183)
  t488 = extract<39:32>(v4183)
  t489 = extract<31:24>(v4183)
  t490 = extract<23:16>(v4183)
  t491 = extract<15:8>(v4183)
  t492 = extract<63:56>(v4196)
  t493 = extract<55:48>(v4196)
  t494 = extract<47:40>(v4196)
  t495 = extract<39:32>(v4196)
  t496 = extract<31:24>(v4196)
  t497 = extract<23:16>(v4196)
  t498 = extract<15:8>(v4196)
  t499 = extract<63:56>(v4209)
  t500 = extract<55:48>(v4209)
  t501 = extract<47:40>(v4209)
  t502 = extract<39:32>(v4209)
  t503 = extract<31:24>(v4209)
  t504 = extract<23:16>(v4209)
  t505 = extract<15:8>(v4209)
  t506 = extract<63:56>(v4222)
  t507 = extract<55:48>(v4222)
  t508 = extract<47:40>(v4222)
  t509 = extract<39:32>(v4222)
  t510 = extract<31:24>(v4222)
  t511 = extract<23:16>(v4222)
  t512 = extract<15:8>(v4222)
  t513 = extract<63:56>(v4235)
  t514 = extract<55:48>(v4235)
  t515 = extract<47:40>(v4235)
  t516 = extract<39:32>(v4235)
  t517 = extract<31:24>(v4235)
  t518 = extract<23:16>(v4235)
  t519 = extract<15:8>(v4235)
  t520 = extract<63:56>(v4248)
  t521 = extract<55:48>(v4248)
  t522 = extract<47:40>(v4248)
  t523 = extract<39:32>(v4248)
  t524 = extract<31:24>(v4248)
  t525 = extract<23:16>(v4248)
  t526 = extract<15:8>(v4248)
  t527 = extract<63:56>(v4450)
  t528 = extract<55:48>(v4450)
  t529 = extract<47:40>(v4450)
  t530 = extract<39:32>(v4450)
  t531 = extract<31:24>(v4450)
  t532 = extract<23:16>(v4450)
  t533 = extract<15:8>(v4450)
  t534 = (v5501 - v5508)
  t535 = (extract<31:0>(v5525) & extract<31:0>(v5448))
  t536 = (extract<31:0>(v5604) & 0x1)
  t537 = extract<63:56>(v5669)
  t538 = extract<55:48>(v5669)
  t539 = extract<47:40>(v5669)
  t540 = extract<39:32>(v5669)
  t541 = extract<31:24>(v5669)
  t542 = extract<23:16>(v5669)
  t543 = extract<15:8>(v5669)
  t544 = extract<63:56>(v5614)
  t545 = extract<55:48>(v5614)
  t546 = extract<47:40>(v5614)
  t547 = extract<39:32>(v5614)
  t548 = extract<31:24>(v5606)
  t549 = extract<23:16>(v5606)
  t550 = extract<15:8>(v5606)
  t551 = extract<63:56>(v6009)
  t552 = extract<55:48>(v6009)
  t553 = extract<47:40>(v6009)
  t554 = extract<39:32>(v6009)
  t555 = extract<31:24>(v6009)
  t556 = extract<23:16>(v6009)
  t557 = extract<15:8>(v6009)
  t558 = (extract<31:0>(v6094) & 0x2fa33a9)
  t559 = (v6076 - v6069)
  t560 = (extract<31:0>(v6085) + zext<?>(v6111))
  t561 = (v6076 - v6126)
  t562 = (v6117 - (v6101 + zext<?>(v6135)))
  t563 = (v6141 + 0x17d19d4)
  t564 = extract<31:0>(v6175)
  t565 = (v6177 & extract<31:0>(v6180))
  t566 = (v6182 + v6182)
  t567 = (extract<31:0>(v5618) + extract<31:0>(v6180))
  t568 = (v6199 - v6190)
  t569 = (extract<31:0>(v6223) & extract<31:0>(v6232))
  t570 = extract<63:56>(v6282)
  t571 = extract<55:48>(v6282)
  t572 = extract<47:40>(v6282)
  t573 = extract<39:32>(v6282)
  t574 = extract<63:56>(v6173)
  t575 = extract<55:48>(v6173)
  t576 = extract<47:40>(v6173)
  t577 = extract<39:32>(v6173)
  t578 = extract<31:24>(v6173)
  t579 = extract<23:16>(v6173)
  t580 = extract<15:8>(v6173)
  t581 = extract<31:0>(v6180)
  t582 = (v6335 & 0x1ffffff)
  t583 = (v6199 & 0x1ffffff)
  t584 = (v6210 & 0x1ffffff)
  t585 = extract<31:0>((v6366 + v6375))
  t586 = (extract<31:0>(v6375) & 0x1ffffff)
  t587 = (v6338 - v6346)
  t588 = (v6354 - v6346)
  t589 = (v6382 + extract<31:0>(v6408))
  t590 = (v6427 & 0x1ffffff)
  t591 = (v6427 - v6239)
  t592 = (v6446 - extract<31:0>(v6425))
  t593 = (0x1ffffff & v6455)
  t594 = (extract<31:0>(v6497) & extract<31:0>(v6488))
  t595 = extract<63:56>(v6512)
  t596 = extract<55:48>(v6512)
  t597 = extract<47:40>(v6512)
  t598 = extract<39:32>(v6512)
  t599 = extract<31:24>(v6512)
  t600 = extract<23:16>(v6512)
  t601 = extract<15:8>(v6512)
  t602 = (v6385 - v6438)
  t603 = (extract<31:0>(v6366) + extract<31:0>(v6408))
  t604 = (v6571 & 0x1ffffff)
  t605 = (extract<31:0>(v6594) & extract<31:0>(v6408))
  t606 = (v6596 | extract<31:0>(v6552))
  t607 = (v6464 - v6438)
  t608 = (v6239 + extract<31:0>(v6425))
  t609 = -(v6629)
  t610 = (v6638 & 0x1ffffff)
  t611 = (extract<31:0>(v6661) & extract<31:0>(v6425))
  t612 = (v6663 | extract<31:0>(v6627))
  t613 = (v6671 + v6504)
  t614 = (extract<31:0>(v6530) + extract<31:0>(v6512))
  t615 = (v6688 + v6604)
  t616 = (v6697 - v6679)
  t617 = extract<31:0>(v6780)
  t618 = (v6782 & 0x36e2db6a)
  t619 = (v6785 + v6785)
  t620 = extract<31:0>((v6780 + v6778))
  t621 = (v6802 & 0x7fffffff)
  t622 = -(v6793)
  t623 = extract<31:0>((v6780 + v6816))
  t624 = (v6824 + 0x36e2db6a)
  t625 = (v6827 & 0x7fffffff)
  t626 = (extract<31:0>(v6855) & 0x420ac7e6)
  t627 = (v6807 - 0x36e2db6a)
  t628 = (v6836 - v6807)
  t629 = (extract<31:0>(v6846) + extract<31:0>(v6885))
  t630 = extract<31:0>((v6922 + v6930))
  t631 = (v6932 & 0x7fffffff)
  t632 = (v6932 - v6862)
  t633 = (v6945 - extract<31:0>(v6902))
  t634 = (0x7fffffff & v6954)
  t635 = (v6921 & 0x7fffffff)
  t636 = (v6937 - 0x210563f3)
  t637 = (v6862 | extract<31:0>(v6902))
  t638 = -(v7035)
  t639 = (v7043 & 0x7fffffff)
  t640 = (v6963 - v6937)
  t641 = (((((v7012 == 1) ? 0x1 : 0x0) | (((v6879 == 1) ? 0x1 : 0x0) & ((v6999 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6987)) - ((((~(v7070) & ~(v7074)) == 1) ? 0x1 : 0x0) | ((((~(v6896) & ~(v6900)) == 1) ? 0x1 : 0x0) & ((v7057 == 1) ? 0x1 : 0x0))))
  t642 = zext<?>(v7102)
  t643 = extract<63:56>(v7161)
  t644 = extract<55:48>(v7161)
  t645 = extract<47:40>(v7161)
  t646 = extract<39:32>(v7161)
  t647 = extract<31:24>(v7161)
  t648 = extract<23:16>(v7161)
  t649 = extract<15:8>(v7161)
  t650 = extract<63:56>(v7151)
  t651 = extract<55:48>(v7151)
  t652 = extract<47:40>(v7151)
  t653 = extract<39:32>(v7151)
  t654 = extract<31:24>(v7151)
  t655 = extract<23:16>(v7151)
  t656 = extract<15:8>(v7151)
  t657 = extract<63:56>(v7224)
  t658 = extract<55:48>(v7224)
  t659 = extract<47:40>(v7224)
  t660 = extract<39:32>(v7224)
  t661 = extract<31:24>(v7224)
  t662 = extract<23:16>(v7224)
  t663 = extract<15:8>(v7224)
  t664 = extract<63:56>(v7257)
  t665 = extract<55:48>(v7257)
  t666 = extract<47:40>(v7257)
  t667 = extract<39:32>(v7257)
  t668 = extract<31:24>(v7257)
  t669 = extract<23:16>(v7257)
  t670 = extract<15:8>(v7257)
  t671 = extract<63:56>(v7352)
  t672 = extract<55:48>(v7352)
  t673 = extract<47:40>(v7352)
  t674 = extract<39:32>(v7352)
  t675 = extract<63:56>(v7413)
  t676 = extract<55:48>(v7413)
  t677 = extract<47:40>(v7413)
  t678 = extract<39:32>(v7413)
  t679 = extract<31:24>(v7413)
  t680 = extract<23:16>(v7413)
  t681 = extract<15:8>(v7413)
  t682 = extract<63:56>(v7448)
  t683 = extract<55:48>(v7448)
  t684 = extract<47:40>(v7448)
  t685 = extract<39:32>(v7448)
  t686 = extract<31:24>(v7448)
  t687 = extract<23:16>(v7448)
  t688 = extract<15:8>(v7448)
  t689 = extract<63:56>(v7558)
  t690 = extract<55:48>(v7558)
  t691 = extract<47:40>(v7558)
  t692 = extract<39:32>(v7558)
  t693 = extract<31:24>(v7558)
  t694 = extract<23:16>(v7558)
  t695 = extract<15:8>(v7558)
  t696 = extract<63:56>(v7591)
  t697 = extract<55:48>(v7591)
  t698 = extract<47:40>(v7591)
  t699 = extract<39:32>(v7591)
  t700 = extract<31:24>(v7591)
  t701 = extract<23:16>(v7591)
  t702 = extract<15:8>(v7591)
  t703 = extract<63:56>(v7853)
  t704 = extract<55:48>(v7853)
  t705 = extract<47:40>(v7853)
  t706 = extract<39:32>(v7853)
  t707 = extract<31:24>(v7853)
  t708 = extract<23:16>(v7853)
  t709 = extract<15:8>(v7853)
  t710 = extract<63:56>(v7901)
  t711 = extract<55:48>(v7901)
  t712 = extract<47:40>(v7901)
  t713 = extract<39:32>(v7901)
  t714 = extract<31:24>(v7901)
  t715 = extract<23:16>(v7901)
  t716 = extract<15:8>(v7901)
  t717 = extract<63:56>(v7966)
  t718 = extract<55:48>(v7966)
  t719 = extract<47:40>(v7966)
  t720 = extract<39:32>(v7966)
  t721 = extract<31:24>(v7966)
  t722 = extract<23:16>(v7966)
  t723 = extract<15:8>(v7966)
  t724 = extract<63:56>(v8010)
  t725 = extract<55:48>(v8010)
  t726 = extract<47:40>(v8010)
  t727 = extract<39:32>(v8010)
  t728 = extract<31:24>(v8010)
  t729 = extract<23:16>(v8010)
  t730 = extract<15:8>(v8010)
  t731 = extract<63:56>(v8039)
  t732 = extract<55:48>(v8039)
  t733 = extract<47:40>(v8039)
  t734 = extract<39:32>(v8039)
  t735 = extract<31:24>(v8039)
  t736 = extract<23:16>(v8039)
  t737 = extract<15:8>(v8039)
  t738 = extract<63:56>(v8104)
  t739 = extract<55:48>(v8104)
  t740 = extract<47:40>(v8104)
  t741 = extract<39:32>(v8104)
  t742 = extract<31:24>(v8104)
  t743 = extract<23:16>(v8104)
  t744 = extract<15:8>(v8104)
  t745 = extract<63:56>(v8227)
  t746 = extract<55:48>(v8227)
  t747 = extract<47:40>(v8227)
  t748 = extract<39:32>(v8227)
  t749 = extract<31:24>(v8227)
  t750 = extract<23:16>(v8227)
  t751 = extract<15:8>(v8227)
  t752 = extract<63:56>(v8259)
  t753 = extract<55:48>(v8259)
  t754 = extract<47:40>(v8259)
  t755 = extract<39:32>(v8259)
  t756 = extract<31:24>(v8259)
  t757 = extract<23:16>(v8259)
  t758 = extract<15:8>(v8259)
  t759 = extract<63:56>(v8257)
  t760 = extract<55:48>(v8257)
  t761 = extract<47:40>(v8257)
  t762 = extract<39:32>(v8257)
  t763 = extract<31:24>(v8257)
  t764 = extract<23:16>(v8257)
  t765 = extract<15:8>(v8257)
  t766 = extract<7:0>(v8423)
  t767 = (0x2 * extract<7:0>(v8423))
  t768 = (0x3 * extract<7:0>(v8423))
  t769 = (0x4 * extract<7:0>(v8423))
  t770 = (0x5 * extract<7:0>(v8423))
  t771 = (0x6 * extract<7:0>(v8423))
  t772 = (0x7 * extract<7:0>(v8423))
  t773 = (0x8 * extract<7:0>(v8423))
  t774 = (0x9 * extract<7:0>(v8423))
  t775 = (0xa * extract<7:0>(v8423))
  t776 = (0xb * extract<7:0>(v8423))
  t777 = (0xc * extract<7:0>(v8423))
  t778 = (0xd * extract<7:0>(v8423))
  t779 = (0xe * extract<7:0>(v8423))
  t780 = (0xf * extract<7:0>(v8423))
  t781 = (0x10 * extract<7:0>(v8423))
  t782 = (0x11 * extract<7:0>(v8423))
  t783 = (0x12 * extract<7:0>(v8423))
  t784 = (0x13 * extract<7:0>(v8423))
  t785 = (0x14 * extract<7:0>(v8423))
  t786 = (0x15 * extract<7:0>(v8423))
  t787 = (0x16 * extract<7:0>(v8423))
  t788 = (0x17 * extract<7:0>(v8423))
  t789 = (0x18 * extract<7:0>(v8423))
  t790 = (0x19 * extract<7:0>(v8423))
  t791 = (0x1a * extract<7:0>(v8423))
  t792 = (0x1b * extract<7:0>(v8423))
  t793 = (0x1c * extract<7:0>(v8423))
  t794 = (0x1d * extract<7:0>(v8423))
  t795 = (0x1e * extract<7:0>(v8423))
  t796 = (0x1f * extract<7:0>(v8423))
  t797 = (0x20 * extract<7:0>(v8423))
  t798 = (0x21 * extract<7:0>(v8423))
  t799 = (0x22 * extract<7:0>(v8423))
  t800 = (0x23 * extract<7:0>(v8423))
  t801 = (0x24 * extract<7:0>(v8423))
  t802 = (0x25 * extract<7:0>(v8423))
  t803 = (0x26 * extract<7:0>(v8423))
  t804 = (0x27 * extract<7:0>(v8423))
  t805 = (0x28 * extract<7:0>(v8423))
  t806 = (0x29 * extract<7:0>(v8423))
  t807 = (0x2a * extract<7:0>(v8423))
  t808 = (0x2b * extract<7:0>(v8423))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142165935: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140939699: mov rbp, rsp
    rbp = v2783;

    // 0x1409396a3: mov r14, r12
    r14 = v2673;

    // 0x1409396a6: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1409396ae: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x1409396c8: mov rsi, qword ptr [r14 + 0xa8]
    rsi = v2315;

    // 0x14093973f: mov rdi, rdx
    rdi = v2807;

    // 0x140939742: xor rdi, rax
    rdi = t1;

    // 0x140939745: imul rdi, rax
    rdi = t2;

    // 0x140939749: mov rcx, rdi
    rcx = v2977;

    // 0x14093974c: shr rcx, 0x3c
    rcx = t3;

    // 0x140939750: mov r8, rdi
    r8 = v2977;

    // 0x140939753: shr r8, 0x20
    r8 = t4;

    // 0x140939757: shr r8, cl
    r8 = t5;

    // 0x14093975a: xor r8, rdi
    r8 = t6;

    // 0x14093975d: mov r10, r8
    r10 = v3006;

    // 0x14093976a: mov r8, rdx
    r8 = v2807;

    // 0x14093976d: xor r8, rdi
    r8 = t7;

    // 0x140939770: imul r8, rdi
    r8 = t8;

    // 0x140939774: mov rcx, r8
    rcx = v3026;

    // 0x140939777: shr rcx, 0x3c
    rcx = t9;

    // 0x14093977b: mov r9, r8
    r9 = v3026;

    // 0x14093977e: shr r9, 0x20
    r9 = t10;

    // 0x140939782: shr r9, cl
    r9 = t11;

    // 0x140939785: imul r10, rax
    r10 = t12;

    // 0x140939789: xor r9, r8
    r9 = t13;

    // 0x14093978c: imul r9, rdi
    r9 = t14;

    // 0x140939790: xor r9, r10
    r9 = t15;

    // 0x140939793: mov rax, r10
    rax = v3055;

    // 0x1409397a3: xor rcx, r9
    rcx = t16;

    // 0x1409397aa: setne r10b
    r10 = t17;

    // 0x1409397b8: mov r8, rdx
    r8 = v2807;

    // 0x1409397bf: xor r8, rdi
    r8 = t18;

    // 0x1409397c2: imul r8, rdi
    r8 = t19;

    // 0x1409397c6: mov rcx, r8
    rcx = v3130;

    // 0x1409397c9: shr rcx, 0x3c
    rcx = t20;

    // 0x1409397cd: mov r9, r8
    r9 = v3130;

    // 0x1409397d0: shr r9, 0x20
    r9 = t21;

    // 0x1409397d4: shr r9, cl
    r9 = t22;

    // 0x1409397d7: xor r9, r8
    r9 = t23;

    // 0x1409397da: imul r9, rdi
    r9 = t24;

    // 0x1409397de: xor r9, rax
    r9 = t25;

    // 0x1409397f1: xor rcx, r9
    rcx = t26;

    // 0x1409397f8: setne sil
    rsi = t27;

    // 0x14093980a: mov r8, rdx
    r8 = v2807;

    // 0x14093980d: xor r8, rdi
    r8 = t28;

    // 0x140939810: imul r8, rdi
    r8 = t29;

    // 0x140939814: mov rcx, r8
    rcx = v3239;

    // 0x140939817: shr rcx, 0x3c
    rcx = t30;

    // 0x14093981b: mov r9, r8
    r9 = v3239;

    // 0x14093981e: shr r9, 0x20
    r9 = t31;

    // 0x140939822: shr r9, cl
    r9 = t32;

    // 0x140939825: xor r9, r8
    r9 = t33;

    // 0x140939828: imul r9, rdi
    r9 = t34;

    // 0x14093982c: xor r9, rax
    r9 = t35;

    // 0x14093983b: xor rax, r9
    rax = t36;

    // 0x140939842: setne cl
    rcx = t37;

    // 0x140939845: mov r9, rcx
    r9 = v3313;

    // 0x140939856: mov r8, rax
    r8 = v3317;

    // 0x140939860: mov rcx, r8
    rcx = v3330;

    // 0x140939867: mov rdx, r8
    rdx = v3330;

    // 0x14093987b: mov r11, rax
    r11 = v3317;

    // 0x140939885: mov rcx, r11
    rcx = v3370;

    // 0x14093988c: mov r13, r11
    r13 = v3370;

    // 0x1409398c2: mov r11, rax
    r11 = v3317;

    // 0x1409398cc: mov rcx, r11
    rcx = v3459;

    // 0x1409398d3: mov r15, r11
    r15 = v3459;

    // 0x140939905: mov r15, rax
    r15 = v3317;

    // 0x14093990f: mov rcx, r15
    rcx = v3537;

    // 0x140939916: mov r13, r15
    r13 = v3537;

    // 0x14093993a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2923;

    // 0x140939950: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14093995e: mov r11, rax
    r11 = v3638;

    // 0x140939961: xor r11, rdi
    r11 = t38;

    // 0x140939964: imul r11, rdi
    r11 = t39;

    // 0x140939968: mov rcx, r11
    rcx = v3651;

    // 0x14093996b: shr rcx, 0x3c
    rcx = t40;

    // 0x14093996f: mov rdx, r11
    rdx = v3651;

    // 0x140939972: shr rdx, 0x20
    rdx = t41;

    // 0x140939976: shr rdx, cl
    rdx = t42;

    // 0x140939979: xor rdx, r11
    rdx = t43;

    // 0x14093997c: imul rdx, rdi
    rdx = t44;

    // 0x140939980: mov r8, rdx
    r8 = v3687;

    // 0x14093998d: mov r13, rax
    r13 = v3638;

    // 0x140939990: mov rdx, rax
    rdx = v3638;

    // 0x140939993: xor r13, r11
    r13 = t45;

    // 0x140939996: imul r13, r11
    r13 = t46;

    // 0x14093999a: mov rcx, r13
    rcx = v3706;

    // 0x14093999d: shr rcx, 0x3c
    rcx = t47;

    // 0x1409399a1: mov rdi, r13
    rdi = v3706;

    // 0x1409399a4: shr rdi, 0x20
    rdi = t48;

    // 0x1409399a8: shr rdi, cl
    rdi = t49;

    // 0x1409399ab: xor rdi, r13
    rdi = t50;

    // 0x1409399ae: imul rdi, r11
    rdi = t51;

    // 0x1409399b2: xor rdi, r8
    rdi = t52;

    // 0x1409399c3: xor rax, r11
    rax = t53;

    // 0x1409399c6: imul rax, r11
    rax = t54;

    // 0x1409399ca: mov rcx, rax
    rcx = v3773;

    // 0x1409399cd: shr rcx, 0x3c
    rcx = t55;

    // 0x1409399d1: mov r13, rax
    r13 = v3773;

    // 0x1409399d4: shr r13, 0x20
    r13 = t56;

    // 0x1409399d8: shr r13, cl
    r13 = t57;

    // 0x1409399e5: xor rcx, rdi
    rcx = t58;

    // 0x1409399e8: xor r13, rax
    r13 = t59;

    // 0x1409399eb: imul r13, r11
    r13 = t60;

    // 0x1409399ef: xor r13, r8
    r13 = t61;

    // 0x140939a03: xor rdi, r13
    rdi = t62;

    // 0x140939a06: or rdi, rcx
    rdi = t63;

    // 0x140939a13: xor rdx, rax
    rdx = t64;

    // 0x140939a16: imul rdx, rax
    rdx = t65;

    // 0x140939a1a: mov rcx, rdx
    rcx = v3865;

    // 0x140939a1d: shr rcx, 0x3c
    rcx = t66;

    // 0x140939a21: mov r13, rdx
    r13 = v3865;

    // 0x140939a24: shr r13, 0x20
    r13 = t67;

    // 0x140939a28: shr r13, cl
    r13 = t68;

    // 0x140939a2b: xor r13, rdx
    r13 = t69;

    // 0x140939a2e: imul r13, rax
    r13 = t70;

    // 0x140939a32: xor r13, r8
    r13 = t71;

    // 0x140939a3f: xor rax, r13
    rax = t72;

    // 0x140939a42: mov r11, qword ptr [rbp - 0x28]
    r11 = v3625;

    // 0x140939a54: or rax, rdi
    rax = t73;

    // 0x140939a57: sete dl
    rdx = t74;

    // 0x140939a5a: mov rax, rdx
    rax = v3964;

    // 0x140939a5d: or r10, qword ptr [rbp - 0x20]
    r10 = t75;

    // 0x140939a61: mov rdi, r9
    rdi = v3315;

    // 0x140939a64: or rdi, r10
    rdi = t76;

    // 0x140939a7a: or rax, rcx
    rax = v4002;

    // 0x140939a84: mov r9, qword ptr [rbp - 0x38]
    r9 = v2953;

    // 0x140939a88: or rdi, r9
    rdi = v3977;

    // 0x140939a93: or rdi, rcx
    rdi = v4035;

    // 0x140939a96: or rdi, rax
    rdi = v4055;

    // 0x140939a99: or rdi, r11
    rdi = v4062;

    // 0x140939aad: imul rax, rdi
    rax = t77;

    // 0x140939abb: add rcx, rax
    rcx = t78;

    // 0x140939ad4: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x140939ade: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x140939ae9: mov r15, qword ptr [r14 + 0x50]
    r15 = v2054;

    // 0x140939af1: mov r13, qword ptr [r14 + 0xc0]
    r13 = v2390;

    // 0x140939af8: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x140939b06: mov rdi, qword ptr [r14 + 0xf8]
    rdi = v2053;

    // 0x140939b14: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x140939b22: mov r10, qword ptr [r14 + 0x120]
    r10 = v2057;

    // 0x140939b30: mov r8, qword ptr [r14 + 0x150]
    r8 = v2403;

    // 0x140939b3e: mov r11, qword ptr [r14 + 0x158]
    r11 = v2059;

    // 0x140939b49: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x140939b57: mov rcx, qword ptr [r14 + 0x198]
    rcx = v2729;

    // 0x140939b6c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2891;

    // 0x140939b81: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2854;

    // 0x140939be3: mov rax, qword ptr [rbp - 8]
    rax = v3317;

    // 0x140939c0c: mov rax, qword ptr [rbp - 0x18]
    rax = v2807;

    // 0x140939caa: mov r14, qword ptr [rbp - 0x98]
    r14 = v2830;

    // 0x140939cf2: mov r10, rdx
    r10 = v4274;

    // 0x140939d05: mov r8, qword ptr [rbp - 0x10]
    r8 = v2923;

    // 0x140939d09: or r9, r8
    r9 = v4727;

    // 0x140939d24: mov r11, r13
    r11 = v4168;

    // 0x140939d2d: sub r11, r14
    r11 = v4770;

    // 0x140939d3d: add r14, rdi
    r14 = v4699;

    // 0x140939d44: add r14, r10
    r14 = v4796;

    // 0x140939d7c: add rcx, r10
    rcx = v4864;

    // 0x140939da3: imul rdi, rax
    rdi = v4906;

    // 0x140939de1: add rdx, r10
    rdx = v4970;

    // 0x140939deb: sub rcx, r10
    rcx = v4978;

    // 0x140939e3d: sub rsi, rdi
    rsi = v5087;

    // 0x140939e5f: add rcx, rdi
    rcx = v5132;

    // 0x140939e6f: add rdx, r10
    rdx = v5150;

    // 0x140939e83: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4183;

    // 0x140939e8a: mov r10, rdx
    r10 = v5179;

    // 0x140939e8d: xor r10, rsi
    r10 = t79;

    // 0x140939e90: imul r10, rsi
    r10 = t80;

    // 0x140939e94: mov rcx, r10
    rcx = v5190;

    // 0x140939e97: shr rcx, 0x3c
    rcx = t81;

    // 0x140939e9b: mov rdi, r10
    rdi = v5190;

    // 0x140939e9e: shr rdi, 0x20
    rdi = t82;

    // 0x140939ea2: shr rdi, cl
    rdi = t83;

    // 0x140939eaf: mov r15, rdx
    r15 = v5179;

    // 0x140939eb2: mov rbx, rdx
    rbx = v5179;

    // 0x140939eb5: xor r15, r11
    r15 = t84;

    // 0x140939eb8: imul r15, r11
    r15 = t85;

    // 0x140939ebc: mov rcx, r15
    rcx = v5232;

    // 0x140939ebf: shr rcx, 0x3c
    rcx = t86;

    // 0x140939ec3: mov rdx, r15
    rdx = v5232;

    // 0x140939ec6: shr rdx, 0x20
    rdx = t87;

    // 0x140939eca: shr rdx, cl
    rdx = t88;

    // 0x140939ecd: xor rdi, r10
    rdi = t89;

    // 0x140939ed0: imul rdi, rsi
    rdi = t90;

    // 0x140939ed4: xor rdx, r15
    rdx = t91;

    // 0x140939ed7: imul rdx, r11
    rdx = t92;

    // 0x140939edb: xor rdi, rdx
    rdi = t93;

    // 0x140939ee8: add rsi, rdi
    rsi = t94;

    // 0x140939ef5: mov r10, rbx
    r10 = v5223;

    // 0x140939ef8: xor r10, rdi
    r10 = t95;

    // 0x140939efb: imul r10, rdi
    r10 = t96;

    // 0x140939eff: mov rcx, r10
    rcx = v5311;

    // 0x140939f02: shr rcx, 0x3c
    rcx = t97;

    // 0x140939f06: mov r11, r10
    r11 = v5311;

    // 0x140939f09: shr r11, 0x20
    r11 = t98;

    // 0x140939f0d: shr r11, cl
    r11 = t99;

    // 0x140939f10: xor r11, r10
    r11 = t100;

    // 0x140939f13: imul r11, rdi
    r11 = t101;

    // 0x140939f17: xor r11, rdx
    r11 = t102;

    // 0x140939f24: xor r10, r11
    r10 = t103;

    // 0x140939f31: mov r11, rbx
    r11 = v5223;

    // 0x140939f34: xor r11, rdi
    r11 = t104;

    // 0x140939f37: imul r11, rdi
    r11 = t105;

    // 0x140939f3b: mov rcx, r11
    rcx = v5378;

    // 0x140939f3e: shr rcx, 0x3c
    rcx = t106;

    // 0x140939f42: mov r15, r11
    r15 = v5378;

    // 0x140939f45: shr r15, 0x20
    r15 = t107;

    // 0x140939f49: shr r15, cl
    r15 = t108;

    // 0x140939f4c: xor r15, r11
    r15 = t109;

    // 0x140939f4f: imul r15, rdi
    r15 = t110;

    // 0x140939f53: xor r15, rdx
    r15 = t111;

    // 0x140939f60: xor rcx, r15
    rcx = t112;

    // 0x140939f65: or rcx, r10
    rcx = t113;

    // 0x140939f68: sete dil
    rdi = t114;

    // 0x140939f76: mov r11, rbx
    r11 = v5223;

    // 0x140939f79: xor r11, r10
    r11 = t115;

    // 0x140939f7c: imul r11, r10
    r11 = t116;

    // 0x140939f80: mov rcx, r11
    rcx = v5461;

    // 0x140939f83: shr rcx, 0x3c
    rcx = t117;

    // 0x140939f87: mov r15, r11
    r15 = v5461;

    // 0x140939f8a: shr r15, 0x20
    r15 = t118;

    // 0x140939f8e: shr r15, cl
    r15 = t119;

    // 0x140939f91: xor r15, r11
    r15 = t120;

    // 0x140939f94: imul r15, r10
    r15 = t121;

    // 0x140939f98: xor r15, rdx
    r15 = t122;

    // 0x140939faa: sete dl
    rdx = t123;

    // 0x140939fad: and edx, edi
    rdx = t124;

    // 0x140939faf: imul rdx, rsi
    rdx = t125;

    // 0x140939fb3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3197;

    // 0x140939fb7: or rdi, qword ptr [rbp - 0x30]
    rdi = t126;

    // 0x140939fce: sub rsi, rdx
    rsi = t127;

    // 0x140939fd1: add rsi, 0x76822
    rsi = t128;

    // 0x140939fd8: imul rsi, rcx
    rsi = v5578;

    // 0x140939fde: or rdi, qword ptr [rbp - 0x50]
    rdi = t129;

    // 0x140939fe2: sete cl
    rcx = t130;

    // 0x140939fe5: and ecx, eax
    rcx = t131;

    // 0x140939fe7: mov r11, rcx
    r11 = v5607;

    // 0x140939ff4: mov r12, qword ptr [rbp - 0x18]
    r12 = v2807;

    // 0x140939ff8: mov rdi, r12
    rdi = v5618;

    // 0x140939ffb: xor rdi, rax
    rdi = t132;

    // 0x140939ffe: imul rdi, rax
    rdi = t133;

    // 0x14093a002: mov rcx, rdi
    rcx = v5629;

    // 0x14093a005: shr rcx, 0x3c
    rcx = t134;

    // 0x14093a009: mov r10, rdi
    r10 = v5629;

    // 0x14093a00c: shr r10, 0x20
    r10 = t135;

    // 0x14093a010: shr r10, cl
    r10 = t136;

    // 0x14093a013: xor r10, rdi
    r10 = t137;

    // 0x14093a016: imul r10, rax
    r10 = t138;

    // 0x14093a01a: xor r10, qword ptr [rbp - 0x68]
    r10 = t139;

    // 0x14093a022: add rsi, rdx
    rsi = t140;

    // 0x14093a025: mov rcx, r10
    rcx = v5669;

    // 0x14093a028: sub rcx, rsi
    rcx = t141;

    // 0x14093a035: add rax, rcx
    rax = t142;

    // 0x14093a038: imul rax, r11
    rax = t143;

    // 0x14093a03c: mov r14, r11
    r14 = v5614;

    // 0x14093a043: add rax, rsi
    rax = t144;

    // 0x14093a050: mov rsi, qword ptr [rbp - 8]
    rsi = v3317;

    // 0x14093a05b: mov rcx, rsi
    rcx = v5751;

    // 0x14093a062: mov rdi, rsi
    rdi = v5751;

    // 0x14093a088: sub rsi, rax
    rsi = t145;

    // 0x14093a090: mov rcx, rdi
    rcx = v5791;

    // 0x14093a093: sub rcx, rax
    rcx = t146;

    // 0x14093a096: sub rcx, rsi
    rcx = v5825;

    // 0x14093a0a3: add r9, rcx
    r9 = t147;

    // 0x14093a0af: add rdx, rax
    rdx = v5732;

    // 0x14093a0bc: sub rdi, rdx
    rdi = t148;

    // 0x14093a0c9: mov r11, qword ptr [rbp - 0x40]
    r11 = v3638;

    // 0x14093a0cd: xor r11, r10
    r11 = t149;

    // 0x14093a0d0: imul r11, r10
    r11 = t150;

    // 0x14093a0d4: mov rcx, r11
    rcx = v5886;

    // 0x14093a0d7: shr rcx, 0x3c
    rcx = t151;

    // 0x14093a0db: mov rbx, r11
    rbx = v5886;

    // 0x14093a0de: shr rbx, 0x20
    rbx = t152;

    // 0x14093a0e2: shr rbx, cl
    rbx = t153;

    // 0x14093a0ed: xor rbx, r11
    rbx = t154;

    // 0x14093a0f0: imul rbx, r10
    rbx = t155;

    // 0x14093a0f4: xor rbx, qword ptr [rbp - 0xf0]
    rbx = t156;

    // 0x14093a0fb: sub rbx, rax
    rbx = t157;

    // 0x14093a0fe: sub rbx, rsi
    rbx = v5937;

    // 0x14093a101: sub rbx, r9
    rbx = v5945;

    // 0x14093a104: sub rbx, rdi
    rbx = v5953;

    // 0x14093a111: add rax, rbx
    rax = t158;

    // 0x14093a11c: add rdx, qword ptr [rbp - 0xb0]
    rdx = t159;

    // 0x14093a123: add rdx, rdi
    rdx = v5983;

    // 0x14093a130: add rcx, rdx
    rcx = t160;

    // 0x14093a133: add rcx, rax
    rcx = v6001;

    // 0x14093a144: and rcx, r12
    rcx = t161;

    // 0x14093a147: add rcx, rcx
    rcx = t162;

    // 0x14093a154: add rax, r12
    rax = t163;

    // 0x14093a157: mov rdx, rax
    rdx = v6047;

    // 0x14093a15a: sub rax, rcx
    rax = t164;

    // 0x14093a167: mov rsi, r12
    rsi = v5618;

    // 0x14093a16a: and rsi, rcx
    rsi = t165;

    // 0x14093a16d: and rdx, rcx
    rdx = t166;

    // 0x14093a170: mov r8, r12
    r8 = v5618;

    // 0x14093a173: shr r8, 0x25
    r8 = t167;

    // 0x14093a177: mov rdi, r12
    rdi = v5618;

    // 0x14093a17a: shr rdi, 0x24
    rdi = t168;

    // 0x14093a17e: and edi, 0x2fa33a9
    rdi = t169;

    // 0x14093a187: adc r8d, 0
    r8 = t170;

    // 0x14093a18b: and rax, rcx
    rax = t171;

    // 0x14093a191: sbb r8d, edi
    r8 = t172;

    // 0x14093a194: add r8d, 0x17d19d4
    r8 = t173;

    // 0x14093a19b: shl r8, 0x25
    r8 = t174;

    // 0x14093a19f: or r8, rax
    r8 = t175;

    // 0x14093a1a2: mov rdx, r8
    rdx = v6166;

    // 0x14093a1a5: mov rcx, r12
    rcx = v5618;

    // 0x14093a1a8: mov eax, ecx
    rax = t176;

    // 0x14093a1aa: mov r8, qword ptr [rbp - 0x48]
    r8 = v4155;

    // 0x14093a1ae: and eax, r8d
    rax = t177;

    // 0x14093a1b1: add eax, eax
    rax = t178;

    // 0x14093a1b3: add r12d, r8d
    r12 = t179;

    // 0x14093a1b6: mov r15d, r12d
    r15 = t179;

    // 0x14093a1b9: sub r12d, eax
    r12 = t180;

    // 0x14093a1bc: mov r13, rcx
    r13 = v6175;

    // 0x14093a1bf: mov r9, rcx
    r9 = v6175;

    // 0x14093a1c2: shr r13, 0x18
    r13 = t181;

    // 0x14093a1c6: mov rax, r8
    rax = v6180;

    // 0x14093a1c9: shr rax, 0x18
    rax = t182;

    // 0x14093a1cd: and r13d, eax
    r13 = t183;

    // 0x14093a1d0: mov rax, qword ptr [rbp - 0x80]
    rax = v2809;

    // 0x14093a1d6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2953;

    // 0x14093a1e6: mov rax, r14
    rax = v5719;

    // 0x14093a1e9: or rax, rcx
    rax = v6280;

    // 0x14093a1f0: mov r14, qword ptr [rbp - 0x90]
    r14 = v4142;

    // 0x14093a1fb: sub r14, rdx
    r14 = t184;

    // 0x14093a1fe: imul r14, rax
    r14 = t185;

    // 0x14093a202: add r14, rdx
    r14 = t186;

    // 0x14093a20a: mov edx, r8d
    rdx = t187;

    // 0x14093a20d: and edx, esi
    rdx = t188;

    // 0x14093a20f: and r15d, esi
    r15 = t189;

    // 0x14093a212: and r12d, esi
    r12 = t190;

    // 0x14093a215: mov rdi, r9
    rdi = v6221;

    // 0x14093a218: mov rcx, r9
    rcx = v6221;

    // 0x14093a21b: shr rdi, 0x19
    rdi = t191;

    // 0x14093a21f: mov rax, r8
    rax = v6180;

    // 0x14093a222: shr rax, 0x19
    rax = t192;

    // 0x14093a226: lea r10d, [rdi + rax]
    r10 = t193;

    // 0x14093a22a: and eax, esi
    rax = t194;

    // 0x14093a231: seta bl
    rbx = t195;

    // 0x14093a23a: seta r11b
    r11 = t196;

    // 0x14093a23e: add r10d, ebx
    r10 = t197;

    // 0x14093a241: mov r9d, r10d
    r9 = t197;

    // 0x14093a244: and r9d, esi
    r9 = t198;

    // 0x14093a247: sub r10d, r13d
    r10 = t199;

    // 0x14093a24a: sub r10d, r11d
    r10 = t200;

    // 0x14093a24d: and esi, r10d
    rsi = t201;

    // 0x14093a250: shl r10, 0x19
    r10 = t202;

    // 0x14093a254: or r12, r10
    r12 = t203;

    // 0x14093a257: mov r15, r8
    r15 = v6180;

    // 0x14093a25a: shr r8, 0x31
    r8 = t204;

    // 0x14093a25e: mov rdx, rcx
    rdx = v6364;

    // 0x14093a261: shr rdx, 0x31
    rdx = t205;

    // 0x14093a265: and edx, r8d
    rdx = t206;

    // 0x14093a268: shr rcx, 0x32
    rcx = t207;

    // 0x14093a270: shr r15, 0x32
    r15 = t208;

    // 0x14093a279: seta cl
    rcx = t209;

    // 0x14093a286: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4808;

    // 0x14093a28d: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4868;

    // 0x14093a298: add edi, ebx
    rdi = t210;

    // 0x14093a2a2: sete al
    rax = t211;

    // 0x14093a2a5: and eax, ebx
    rax = t212;

    // 0x14093a2a7: or eax, ecx
    rax = t213;

    // 0x14093a2ae: seta cl
    rcx = t214;

    // 0x14093a2b1: add r13d, r11d
    r13 = t215;

    // 0x14093a2b4: neg r13d
    r13 = t216;

    // 0x14093a2c0: sete sil
    rsi = t217;

    // 0x14093a2c4: and esi, r11d
    rsi = t218;

    // 0x14093a2c7: or esi, ecx
    rsi = t219;

    // 0x14093a2c9: add esi, edx
    rsi = t220;

    // 0x14093a2cb: add r15d, dword ptr [rbp - 0x48]
    r15 = t221;

    // 0x14093a2cf: add r15d, eax
    r15 = t222;

    // 0x14093a2d2: sub r15d, esi
    r15 = t223;

    // 0x14093a2df: and r10, r12
    r10 = t224;

    // 0x14093a2e2: shl r15, 0x32
    r15 = t225;

    // 0x14093a2e6: or r10, r15
    r10 = t226;

    // 0x14093a2f3: imul rcx, r10
    rcx = t227;

    // 0x14093a2f7: sub r10, r14
    r10 = t228;

    // 0x14093a2ff: add r10, r14
    r10 = v6325;

    // 0x14093a302: sub rcx, r10
    rcx = t229;

    // 0x14093a305: mov r13, qword ptr [rbp - 0x28]
    r13 = v3923;

    // 0x14093a312: mov r15, qword ptr [rbp - 0x90]
    r15 = v4142;

    // 0x14093a319: mov edx, r15d
    rdx = t230;

    // 0x14093a31c: and edx, esi
    rdx = t231;

    // 0x14093a31e: add edx, edx
    rdx = t232;

    // 0x14093a320: lea r9d, [r15 + rsi]
    r9 = t233;

    // 0x14093a329: and r9d, eax
    r9 = t234;

    // 0x14093a32c: neg edx
    rdx = t235;

    // 0x14093a32e: lea ebx, [r15 + rdx]
    rbx = t236;

    // 0x14093a332: add ebx, 0x36e2db6a
    rbx = t237;

    // 0x14093a338: and ebx, eax
    rbx = t238;

    // 0x14093a33a: mov r8, r15
    r8 = v6780;

    // 0x14093a33d: shr r8, 0x1f
    r8 = t239;

    // 0x14093a341: mov rdx, r15
    rdx = v6780;

    // 0x14093a344: shr rdx, 0x1e
    rdx = t240;

    // 0x14093a348: and edx, 0x420ac7e6
    rdx = t241;

    // 0x14093a353: setb dil
    rdi = t242;

    // 0x14093a35c: seta sil
    rsi = t243;

    // 0x14093a360: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4990;

    // 0x14093a367: mov r11, qword ptr [rbp - 0xe8]
    r11 = v5113;

    // 0x14093a36e: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5158;

    // 0x14093a379: add r8d, edi
    r8 = t244;

    // 0x14093a382: lea r14d, [r8 + r11]
    r14 = t245;

    // 0x14093a386: mov r9d, r14d
    r9 = t245;

    // 0x14093a389: and r9d, eax
    r9 = t246;

    // 0x14093a38c: sub r14d, edx
    r14 = t247;

    // 0x14093a38f: sub r14d, esi
    r14 = t248;

    // 0x14093a392: and eax, r14d
    rax = t249;

    // 0x14093a395: shl r14, 0x1f
    r14 = t250;

    // 0x14093a399: or rbx, r14
    rbx = t251;

    // 0x14093a39c: mov r14, r15
    r14 = v6780;

    // 0x14093a39f: shr r14, 0x3e
    r14 = t252;

    // 0x14093a3aa: sete r8b
    r8 = t253;

    // 0x14093a3ae: and dil, r8b
    rdi = t254;

    // 0x14093a3b4: setb r8b
    r8 = t255;

    // 0x14093a3b8: or r8b, dil
    r8 = t256;

    // 0x14093a3bb: add r8b, r14b
    r8 = t257;

    // 0x14093a3be: or edx, esi
    rdx = t258;

    // 0x14093a3c0: neg edx
    rdx = t259;

    // 0x14093a3c8: sete dl
    rdx = t260;

    // 0x14093a3cb: and sil, dl
    rsi = t261;

    // 0x14093a3d1: seta al
    rax = t262;

    // 0x14093a3d4: or al, sil
    rax = t263;

    // 0x14093a3e1: and rdx, rbx
    rdx = t264;

    // 0x14093a3e4: sub r8b, al
    r8 = t265;

    // 0x14093a3e7: movzx eax, r8b
    rax = t266;

    // 0x14093a3eb: shl rax, 0x3e
    rax = t267;

    // 0x14093a3ef: sub rdx, r10
    rdx = t268;

    // 0x14093a3f2: add rdx, rax
    rdx = t269;

    // 0x14093a3f5: sub rdx, rcx
    rdx = v7121;

    // 0x14093a3f8: mov r9, qword ptr [rbp - 0x108]
    r9 = v4015;

    // 0x14093a403: add rdx, r10
    rdx = v6756;

    // 0x14093a406: add rdx, rcx
    rdx = v7143;

    // 0x14093a409: mov rax, qword ptr [rbp - 0x100]
    rax = v2805;

    // 0x14093a410: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6009;

    // 0x14093a41b: mov rdx, rax
    rdx = v7159;

    // 0x14093a428: mov r12, qword ptr [rbp - 0x80]
    r12 = v2809;

    // 0x14093a43c: mov rax, rbx
    rax = v7200;

    // 0x14093a43f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3638;

    // 0x14093a443: sub rax, rcx
    rax = t270;

    // 0x14093a44a: add rax, rcx
    rax = v7210;

    // 0x14093a451: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2807;

    // 0x14093a455: sub r15, rcx
    r15 = t271;

    // 0x14093a45c: add r15, rcx
    r15 = v7243;

    // 0x14093a496: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4170;

    // 0x14093a4a0: mov rax, qword ptr [rbp - 8]
    rax = v6262;

    // 0x14093a4a4: mov r11, qword ptr [rbp - 0x78]
    r11 = v4042;

    // 0x14093a4a8: or rax, r11
    rax = v7341;

    // 0x14093a4ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v5614;

    // 0x14093a4af: or rax, r10
    rax = v7350;

    // 0x14093a4b6: or rax, r13
    rax = v7352;

    // 0x14093a4b9: mov rsi, r13
    rsi = v6772;

    // 0x14093a4bc: imul rax, rcx
    rax = t272;

    // 0x14093a4c0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4629;

    // 0x14093a4c7: sub rcx, rax
    rcx = t273;

    // 0x14093a4ca: add rax, r14
    rax = t274;

    // 0x14093a4d1: add rcx, rax
    rcx = v7401;

    // 0x14093a4e5: imul rax, qword ptr [rbp - 0xa8]
    rax = t275;

    // 0x14093a4f7: add rcx, rax
    rcx = t276;

    // 0x14093a4fa: imul rcx, qword ptr [rbp - 0x88]
    rcx = t277;

    // 0x14093a548: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4248;

    // 0x14093a54f: sub rcx, r12
    rcx = t278;

    // 0x14093a552: mov rax, r12
    rax = v7525;

    // 0x14093a555: imul rcx, qword ptr [rbp - 0x38]
    rcx = t279;

    // 0x14093a55d: mov r12, rdx
    r12 = v7185;

    // 0x14093a560: lea r13, [rcx + rax]
    r13 = t280;

    // 0x14093a568: sub rbx, rcx
    rbx = t281;

    // 0x14093a56b: mov rax, rdi
    rax = v7295;

    // 0x14093a56e: sub rax, qword ptr [rbp - 0xa0]
    rax = t282;

    // 0x14093a575: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5550;

    // 0x14093a579: imul rax, rdi
    rax = v7581;

    // 0x14093a58b: imul rcx, rdi
    rcx = v7606;

    // 0x14093a58f: mov rdx, rdi
    rdx = v7589;

    // 0x14093a59c: imul rdi, rax
    rdi = v7614;

    // 0x14093a5ad: imul r8, r10
    r8 = t283;

    // 0x14093a5b1: sub rdi, r8
    rdi = t284;

    // 0x14093a5be: add r14, rdi
    r14 = t285;

    // 0x14093a5c5: sub rdi, r14
    rdi = v7634;

    // 0x14093a5d2: add r15, rdi
    r15 = t286;

    // 0x14093a5d5: mov rax, rsi
    rax = v7377;

    // 0x14093a5dc: sub rdi, r15
    rdi = v7656;

    // 0x14093a5df: mov rsi, rdi
    rsi = v7680;

    // 0x14093a5ec: add rdi, rsi
    rdi = t287;

    // 0x14093a5ef: or r11, rax
    r11 = v7674;

    // 0x14093a5f6: mov rax, qword ptr [rbp - 0x20]
    rax = v4235;

    // 0x14093a5fa: mov r10, rax
    r10 = v7723;

    // 0x14093a5fd: sub rax, r13
    rax = t288;

    // 0x14093a608: sub rbx, rax
    rbx = v7571;

    // 0x14093a613: or r9, r11
    r9 = v7700;

    // 0x14093a620: mov r13, qword ptr [rbp - 0x130]
    r13 = v4196;

    // 0x14093a627: imul r11, r13
    r11 = t289;

    // 0x14093a62b: mov rax, qword ptr [rbp - 0x138]
    rax = v4261;

    // 0x14093a632: sub r13, rax
    r13 = t290;

    // 0x14093a635: imul rdx, r13
    rdx = v7783;

    // 0x14093a639: sub r11, rax
    r11 = t291;

    // 0x14093a63c: add rax, rdx
    rax = t292;

    // 0x14093a63f: sub r11, rdx
    r11 = t293;

    // 0x14093a642: sub r13, rdx
    r13 = t294;

    // 0x14093a645: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5614;

    // 0x14093a649: imul r11, rsi
    r11 = t295;

    // 0x14093a64d: add rax, r11
    rax = t296;

    // 0x14093a650: sub r13, r11
    r13 = t297;

    // 0x14093a657: add r13, rax
    r13 = v7833;

    // 0x14093a662: mov rax, qword ptr [rbp - 0x140]
    rax = v4114;

    // 0x14093a67b: imul rax, qword ptr [rbp - 0xa8]
    rax = t298;

    // 0x14093a68d: add rdx, rax
    rdx = t299;

    // 0x14093a690: imul rdx, qword ptr [rbp - 0x128]
    rdx = t300;

    // 0x14093a6aa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4222;

    // 0x14093a6b1: imul rax, rdx
    rax = t301;

    // 0x14093a6b5: mov r11, qword ptr [rbp - 0x18]
    r11 = v7591;

    // 0x14093a6b9: sub rax, r11
    rax = t302;

    // 0x14093a6bc: imul rax, rsi
    rax = t303;

    // 0x14093a6c0: add rax, r11
    rax = t304;

    // 0x14093a6c3: add rdx, rax
    rdx = t305;

    // 0x14093a6c6: neg rax
    rax = t306;

    // 0x14093a6cd: add rax, rdx
    rax = v7946;

    // 0x14093a6d8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6173;

    // 0x14093a6dc: sub r10, rdx
    r10 = t307;

    // 0x14093a6df: mov rax, qword ptr [rbp - 8]
    rax = v7352;

    // 0x14093a6e3: mov r9, qword ptr [rbp - 0x28]
    r9 = v3923;

    // 0x14093a6e7: or rax, r9
    rax = v7995;

    // 0x14093a6ea: imul rax, r10
    rax = t308;

    // 0x14093a6ee: add rax, rdx
    rax = t309;

    // 0x14093a6f9: mov rax, qword ptr [rbp - 0x40]
    rax = v7558;

    // 0x14093a6fd: add rax, qword ptr [rbp - 0x20]
    rax = v8029;

    // 0x14093a701: add rbx, rax
    rbx = v8031;

    // 0x14093a70c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5669;

    // 0x14093a710: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5791;

    // 0x14093a714: sub rsi, rdx
    rsi = t310;

    // 0x14093a721: add rax, rsi
    rax = t311;

    // 0x14093a728: add rdx, qword ptr [rbp - 0xb0]
    rdx = t312;

    // 0x14093a72f: mov rsi, rdx
    rsi = v8084;

    // 0x14093a73c: add rdx, rsi
    rdx = t313;

    // 0x14093a73f: add rdx, rax
    rdx = v8096;

    // 0x14093a751: add rcx, r8
    rcx = t314;

    // 0x14093a754: add rcx, r14
    rcx = v8131;

    // 0x14093a757: add rcx, r15
    rcx = v8139;

    // 0x14093a75a: add rcx, rdi
    rcx = v8147;

    // 0x14093a767: add rax, rcx
    rax = t315;

    // 0x14093a76a: add rax, qword ptr [rbp - 0x10]
    rax = t316;

    // 0x14093a775: pop rbp
    rbp = v2057;

    // 0x14048a44a: mov rsp, r12
    rsp = v7556;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7151;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7224;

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
    rsi = v7257;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7413;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7448;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7853;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7872;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7901;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7966;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8010;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8039;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8263;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8207;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8207;

    // 0x1401b0898: imul rdx, rax
    rdx = t317;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8337;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t318;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8337;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t319;

    // 0x1401b08aa: shr rbx, cl
    rbx = t320;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t321;

    // 0x1401b08b0: imul rbx, rax
    rbx = t322;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t323;

    // 0x1401b08c1: imul rax, rbx
    rax = t324;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t325;

    // 0x1401b08d2: xor rcx, rax
    rcx = t326;

    // 0x1401b08df: imul rax, rbx
    rax = t327;

    // 0x1401b08ed: xor r8, rax
    r8 = t328;

    // 0x1401b08fa: imul rax, rbx
    rax = t329;

    // 0x1401b0905: sub r9, rax
    r9 = t330;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t331;
    *(uint8_t*)0x7fff001fee4e = t332;
    *(uint8_t*)0x7fff001fee4d = t333;
    *(uint8_t*)0x7fff001fee4c = t334;
    *(uint8_t*)0x7fff001fee4b = t335;
    *(uint8_t*)0x7fff001fee4a = t336;
    *(uint8_t*)0x7fff001fee49 = t337;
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
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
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
    *(uint8_t*)0x7fff001fee97 = t345;
    *(uint8_t*)0x7fff001fee96 = t346;
    *(uint8_t*)0x7fff001fee95 = t347;
    *(uint8_t*)0x7fff001fee94 = t348;
    *(uint8_t*)0x7fff001fee93 = t349;
    *(uint8_t*)0x7fff001fee92 = t350;
    *(uint8_t*)0x7fff001fee91 = t351;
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
    *(uint8_t*)0x7fff001feecf = t352;
    *(uint8_t*)0x7fff001feece = t353;
    *(uint8_t*)0x7fff001feecd = t354;
    *(uint8_t*)0x7fff001feecc = t355;
    *(uint8_t*)0x7fff001feecb = t356;
    *(uint8_t*)0x7fff001feeca = t357;
    *(uint8_t*)0x7fff001feec9 = t358;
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
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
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
    *(uint8_t*)0x7fff001fef2f = t366;
    *(uint8_t*)0x7fff001fef2e = t367;
    *(uint8_t*)0x7fff001fef2d = t368;
    *(uint8_t*)0x7fff001fef2c = t369;
    *(uint8_t*)0x7fff001fef2b = t370;
    *(uint8_t*)0x7fff001fef2a = t371;
    *(uint8_t*)0x7fff001fef29 = t372;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t373;
    *(uint8_t*)0x7fff001fef3e = t374;
    *(uint8_t*)0x7fff001fef3d = t375;
    *(uint8_t*)0x7fff001fef3c = t376;
    *(uint8_t*)0x7fff001fef3b = t377;
    *(uint8_t*)0x7fff001fef3a = t378;
    *(uint8_t*)0x7fff001fef39 = t379;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t380;
    *(uint8_t*)0x7fff001fef46 = t381;
    *(uint8_t*)0x7fff001fef45 = t382;
    *(uint8_t*)0x7fff001fef44 = t383;
    *(uint8_t*)0x7fff001fef43 = t384;
    *(uint8_t*)0x7fff001fef42 = t385;
    *(uint8_t*)0x7fff001fef41 = t386;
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
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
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
    *(uint8_t*)0x7fff001fef97 = t394;
    *(uint8_t*)0x7fff001fef96 = t395;
    *(uint8_t*)0x7fff001fef95 = t396;
    *(uint8_t*)0x7fff001fef94 = t397;
    *(uint8_t*)0x7fff001fef93 = t398;
    *(uint8_t*)0x7fff001fef92 = t399;
    *(uint8_t*)0x7fff001fef91 = t400;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t401;
    *(uint8_t*)0x7fff001fef9e = t402;
    *(uint8_t*)0x7fff001fef9d = t403;
    *(uint8_t*)0x7fff001fef9c = t404;
    *(uint8_t*)0x7fff001fef9b = t405;
    *(uint8_t*)0x7fff001fef9a = t406;
    *(uint8_t*)0x7fff001fef99 = t407;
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
    *(uint8_t*)0x7fff001fefb7 = t408;
    *(uint8_t*)0x7fff001fefb6 = t409;
    *(uint8_t*)0x7fff001fefb5 = t410;
    *(uint8_t*)0x7fff001fefb4 = t411;
    *(uint8_t*)0x7fff001fefb3 = t412;
    *(uint8_t*)0x7fff001fefb2 = t413;
    *(uint8_t*)0x7fff001fefb1 = t414;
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

    // 0x140408e3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142165946: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142165954: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142165969: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140939698: push rbp
    *(uint8_t*)0x7fff001fee37 = t387;
    *(uint8_t*)0x7fff001fee36 = t388;
    *(uint8_t*)0x7fff001fee35 = t389;
    *(uint8_t*)0x7fff001fee34 = t390;
    *(uint8_t*)0x7fff001fee33 = t391;
    *(uint8_t*)0x7fff001fee32 = t392;
    *(uint8_t*)0x7fff001fee31 = t393;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409396c2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbbd61e24b7fa04d6;

    // 0x1409396cf: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2830;

    // 0x1409396ed: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2854;

    // 0x140939705: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2891;

    // 0x140939715: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd8d734a7f7d94a68;

    // 0x14093971b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x14093972b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe3c0f7c8067e575;

    // 0x140939731: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2953;

    // 0x1409397a6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v3088;

    // 0x1409397bb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x1409397e1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t429;
    *(uint8_t*)0x7fff001fedce = t430;
    *(uint8_t*)0x7fff001fedcd = t431;
    *(uint8_t*)0x7fff001fedcc = t432;
    *(uint8_t*)0x7fff001fedcb = t433;
    *(uint8_t*)0x7fff001fedca = t434;
    *(uint8_t*)0x7fff001fedc9 = t435;
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x1409397f4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v3197;

    // 0x1409397fc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3215;

    // 0x14093983e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v3295;

    // 0x1409398be: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3317;

    // 0x1409398e7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x81;
    *(uint8_t*)0x7fff001fed7e = 0xa9;
    *(uint8_t*)0x7fff001fed7d = 0x41;
    *(uint8_t*)0x7fff001fed7c = 0xc4;
    *(uint8_t*)0x7fff001fed7b = 0xf5;
    *(uint8_t*)0x7fff001fed7a = 0x9c;
    *(uint8_t*)0x7fff001fed79 = 0xa5;
    *(uint64_t*)0x7fff001fed78 = v3406;

    // 0x14093994c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3625;

    // 0x1409399bf: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t450;
    *(uint8_t*)0x7fff001fedf6 = t451;
    *(uint8_t*)0x7fff001fedf5 = t452;
    *(uint8_t*)0x7fff001fedf4 = t453;
    *(uint8_t*)0x7fff001fedf3 = t454;
    *(uint8_t*)0x7fff001fedf2 = t455;
    *(uint8_t*)0x7fff001fedf1 = t456;
    *(uint64_t*)0x7fff001fedf0 = v3638;

    // 0x1409399f2: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t457;
    *(uint8_t*)0x7fff001fed46 = t458;
    *(uint8_t*)0x7fff001fed45 = t459;
    *(uint8_t*)0x7fff001fed44 = t460;
    *(uint8_t*)0x7fff001fed43 = t461;
    *(uint8_t*)0x7fff001fed42 = t462;
    *(uint8_t*)0x7fff001fed41 = t463;
    *(uint64_t*)0x7fff001fed40 = v3691;

    // 0x140939a49: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3923;

    // 0x140939a69: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3984;

    // 0x140939a73: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4002;

    // 0x140939a7d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4015;

    // 0x140939a8f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4042;

    // 0x140939a9c: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v4069;

    // 0x140939abe: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x140939acd: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4114;

    // 0x140939ad7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf4;
    *(uint8_t*)0x7fff001fed86 = 0x9b;
    *(uint8_t*)0x7fff001fed85 = 0x9b;
    *(uint8_t*)0x7fff001fed84 = 0xcf;
    *(uint8_t*)0x7fff001fed83 = 0x57;
    *(uint8_t*)0x7fff001fed82 = 0xb0;
    *(uint8_t*)0x7fff001fed81 = 0x44;
    *(uint64_t*)0x7fff001fed80 = v4129;

    // 0x140939ae2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t471;
    *(uint8_t*)0x7fff001feda6 = t472;
    *(uint8_t*)0x7fff001feda5 = t473;
    *(uint8_t*)0x7fff001feda4 = t474;
    *(uint8_t*)0x7fff001feda3 = t475;
    *(uint8_t*)0x7fff001feda2 = t476;
    *(uint8_t*)0x7fff001feda1 = t477;
    *(uint64_t*)0x7fff001feda0 = v4142;

    // 0x140939aed: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t478;
    *(uint8_t*)0x7fff001fedee = t479;
    *(uint8_t*)0x7fff001feded = t480;
    *(uint8_t*)0x7fff001fedec = t481;
    *(uint8_t*)0x7fff001fedeb = t482;
    *(uint8_t*)0x7fff001fedea = t483;
    *(uint8_t*)0x7fff001fede9 = t484;
    *(uint64_t*)0x7fff001fede8 = v4155;

    // 0x140939aff: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4170;

    // 0x140939b0d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t485;
    *(uint8_t*)0x7fff001fedae = t486;
    *(uint8_t*)0x7fff001fedad = t487;
    *(uint8_t*)0x7fff001fedac = t488;
    *(uint8_t*)0x7fff001fedab = t489;
    *(uint8_t*)0x7fff001fedaa = t490;
    *(uint8_t*)0x7fff001feda9 = t491;
    *(uint64_t*)0x7fff001feda8 = v4183;

    // 0x140939b1b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t492;
    *(uint8_t*)0x7fff001fed06 = t493;
    *(uint8_t*)0x7fff001fed05 = t494;
    *(uint8_t*)0x7fff001fed04 = t495;
    *(uint8_t*)0x7fff001fed03 = t496;
    *(uint8_t*)0x7fff001fed02 = t497;
    *(uint8_t*)0x7fff001fed01 = t498;
    *(uint64_t*)0x7fff001fed00 = v4196;

    // 0x140939b29: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t499;
    *(uint8_t*)0x7fff001fed0e = t500;
    *(uint8_t*)0x7fff001fed0d = t501;
    *(uint8_t*)0x7fff001fed0c = t502;
    *(uint8_t*)0x7fff001fed0b = t503;
    *(uint8_t*)0x7fff001fed0a = t504;
    *(uint8_t*)0x7fff001fed09 = t505;
    *(uint64_t*)0x7fff001fed08 = v4209;

    // 0x140939b37: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t506;
    *(uint8_t*)0x7fff001fed96 = t507;
    *(uint8_t*)0x7fff001fed95 = t508;
    *(uint8_t*)0x7fff001fed94 = t509;
    *(uint8_t*)0x7fff001fed93 = t510;
    *(uint8_t*)0x7fff001fed92 = t511;
    *(uint8_t*)0x7fff001fed91 = t512;
    *(uint64_t*)0x7fff001fed90 = v4222;

    // 0x140939b45: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t513;
    *(uint8_t*)0x7fff001fee16 = t514;
    *(uint8_t*)0x7fff001fee15 = t515;
    *(uint8_t*)0x7fff001fee14 = t516;
    *(uint8_t*)0x7fff001fee13 = t517;
    *(uint8_t*)0x7fff001fee12 = t518;
    *(uint8_t*)0x7fff001fee11 = t519;
    *(uint64_t*)0x7fff001fee10 = v4235;

    // 0x140939b50: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t520;
    *(uint8_t*)0x7fff001fed16 = t521;
    *(uint8_t*)0x7fff001fed15 = t522;
    *(uint8_t*)0x7fff001fed14 = t523;
    *(uint8_t*)0x7fff001fed13 = t524;
    *(uint8_t*)0x7fff001fed12 = t525;
    *(uint8_t*)0x7fff001fed11 = t526;
    *(uint64_t*)0x7fff001fed10 = v4248;

    // 0x140939b5e: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x85;
    *(uint8_t*)0x7fff001fecfe = 0x64;
    *(uint8_t*)0x7fff001fecfd = 0x20;
    *(uint8_t*)0x7fff001fecfc = 0xf;
    *(uint8_t*)0x7fff001fecfb = 0xcd;
    *(uint8_t*)0x7fff001fecfa = 0xe9;
    *(uint8_t*)0x7fff001fecf9 = 0x52;
    *(uint64_t*)0x7fff001fecf8 = v4261;

    // 0x140939b70: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecef = t492;
    *(uint8_t*)0x7fff001fecee = t493;
    *(uint8_t*)0x7fff001feced = t494;
    *(uint8_t*)0x7fff001fecec = t495;
    *(uint8_t*)0x7fff001feceb = t496;
    *(uint8_t*)0x7fff001fecea = t497;
    *(uint8_t*)0x7fff001fece9 = t498;
    *(uint64_t*)0x7fff001fece8 = v4196;

    // 0x140939b99: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001fecef = t478;
    *(uint8_t*)0x7fff001fecee = t479;
    *(uint8_t*)0x7fff001feced = t480;
    *(uint8_t*)0x7fff001fecec = t481;
    *(uint8_t*)0x7fff001feceb = t482;
    *(uint8_t*)0x7fff001fecea = t483;
    *(uint8_t*)0x7fff001fece9 = t484;
    *(uint64_t*)0x7fff001fece8 = v4155;

    // 0x140939bbe: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fecef = t485;
    *(uint8_t*)0x7fff001fecee = t486;
    *(uint8_t*)0x7fff001feced = t487;
    *(uint8_t*)0x7fff001fecec = t488;
    *(uint8_t*)0x7fff001feceb = t489;
    *(uint8_t*)0x7fff001fecea = t490;
    *(uint8_t*)0x7fff001fece9 = t491;
    *(uint64_t*)0x7fff001fece8 = v4183;

    // 0x140939be7: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001fece8 = v4406;

    // 0x140939c10: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fecef = t527;
    *(uint8_t*)0x7fff001fecee = t528;
    *(uint8_t*)0x7fff001feced = t529;
    *(uint8_t*)0x7fff001fecec = t530;
    *(uint8_t*)0x7fff001feceb = t531;
    *(uint8_t*)0x7fff001fecea = t532;
    *(uint8_t*)0x7fff001fece9 = t533;
    *(uint64_t*)0x7fff001fece8 = v4450;

    // 0x140939c35: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x7fff001fecef = t513;
    *(uint8_t*)0x7fff001fecee = t514;
    *(uint8_t*)0x7fff001feced = t515;
    *(uint8_t*)0x7fff001fecec = t516;
    *(uint8_t*)0x7fff001feceb = t517;
    *(uint8_t*)0x7fff001fecea = t518;
    *(uint8_t*)0x7fff001fece9 = t519;
    *(uint64_t*)0x7fff001fece8 = v4235;

    // 0x140939c5a: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001fecef = t499;
    *(uint8_t*)0x7fff001fecee = t500;
    *(uint8_t*)0x7fff001feced = t501;
    *(uint8_t*)0x7fff001fecec = t502;
    *(uint8_t*)0x7fff001feceb = t503;
    *(uint8_t*)0x7fff001fecea = t504;
    *(uint8_t*)0x7fff001fece9 = t505;
    *(uint64_t*)0x7fff001fece8 = v4209;

    // 0x140939c7f: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001fecef = t506;
    *(uint8_t*)0x7fff001fecee = t507;
    *(uint8_t*)0x7fff001feced = t508;
    *(uint8_t*)0x7fff001fecec = t509;
    *(uint8_t*)0x7fff001feceb = t510;
    *(uint8_t*)0x7fff001fecea = t511;
    *(uint8_t*)0x7fff001fece9 = t512;
    *(uint64_t*)0x7fff001fece8 = v4222;

    // 0x140939cc1: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x93;
    *(uint8_t*)0x7fff001fedc6 = 0x72;
    *(uint8_t*)0x7fff001fedc5 = 0xec;
    *(uint8_t*)0x7fff001fedc4 = 0x98;
    *(uint8_t*)0x7fff001fedc3 = 0xf4;
    *(uint8_t*)0x7fff001fedc2 = 0x12;
    *(uint8_t*)0x7fff001fedc1 = 0x8a;
    *(uint64_t*)0x7fff001fedc0 = v4629;

    // 0x140939ce5: cmp r12, r15
    *(bytes<0>*)<sym> = 0xe3c0f7c8067e576;

    // 0x140939ceb: mov qword ptr [r11 + rdx], r10
    *(uint8_t*)0x7fff001fecef = 0xec;
    *(uint8_t*)0x7fff001fecee = 0x93;
    *(uint8_t*)0x7fff001feced = 0x6b;
    *(uint8_t*)0x7fff001fecec = 0x56;
    *(uint8_t*)0x7fff001feceb = 0x22;
    *(uint8_t*)0x7fff001fecea = 0xb7;
    *(uint8_t*)0x7fff001fece9 = 0xbc;
    *(uint64_t*)0x7fff001fece8 = v4600;

    // 0x140939d1d: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4168;

    // 0x140939d47: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x16;
    *(uint8_t*)0x7fff001fed5e = 0x8f;
    *(uint8_t*)0x7fff001fed5d = 0x90;
    *(uint8_t*)0x7fff001fed5c = 0x60;
    *(uint8_t*)0x7fff001fed5b = 0x6d;
    *(uint8_t*)0x7fff001fed5a = 0xb7;
    *(uint8_t*)0x7fff001fed59 = 0xac;
    *(uint64_t*)0x7fff001fed58 = v4808;

    // 0x140939d7f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4868;

    // 0x140939de4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v4990;

    // 0x140939e36: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x96;
    *(uint8_t*)0x7fff001fedb6 = 0x9f;
    *(uint8_t*)0x7fff001fedb5 = 0x5a;
    *(uint8_t*)0x7fff001fedb4 = 0xca;
    *(uint8_t*)0x7fff001fedb3 = 0x3;
    *(uint8_t*)0x7fff001fedb2 = 0xb2;
    *(uint8_t*)0x7fff001fedb1 = 0xe5;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x140939e51: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5113;

    // 0x140939e72: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v5158;

    // 0x140939fa7: cmp r15, rcx
    *(bytes<0>*)<sym> = t534;

    // 0x140939fad: and edx, edi
    *(bytes<0>*)<sym> = t535;

    // 0x140939fc0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5550;

    // 0x140939fe5: and ecx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x14093a01e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t537;
    *(uint8_t*)0x7fff001fedce = t538;
    *(uint8_t*)0x7fff001fedcd = t539;
    *(uint8_t*)0x7fff001fedcc = t540;
    *(uint8_t*)0x7fff001fedcb = t541;
    *(uint8_t*)0x7fff001fedca = t542;
    *(uint8_t*)0x7fff001fedc9 = t543;
    *(uint64_t*)0x7fff001fedc8 = v5669;

    // 0x14093a03f: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t544;
    *(uint8_t*)0x7fff001fee06 = t545;
    *(uint8_t*)0x7fff001fee05 = t546;
    *(uint8_t*)0x7fff001fee04 = t547;
    *(uint8_t*)0x7fff001fee03 = t548;
    *(uint8_t*)0x7fff001fee02 = t549;
    *(uint8_t*)0x7fff001fee01 = t550;
    *(uint64_t*)0x7fff001fee00 = v5614;

    // 0x14093a07a: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x7e;
    *(uint8_t*)0x7fff001fedd6 = 0xe9;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0xbd;
    *(uint8_t*)0x7fff001fedd3 = 0x23;
    *(uint8_t*)0x7fff001fedd2 = 0xed;
    *(uint8_t*)0x7fff001fedd1 = 0xfb;
    *(uint64_t*)0x7fff001fedd0 = v5791;

    // 0x14093a136: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t551;
    *(uint8_t*)0x7fff001fee26 = t552;
    *(uint8_t*)0x7fff001fee25 = t553;
    *(uint8_t*)0x7fff001fee24 = t554;
    *(uint8_t*)0x7fff001fee23 = t555;
    *(uint8_t*)0x7fff001fee22 = t556;
    *(uint8_t*)0x7fff001fee21 = t557;
    *(uint64_t*)0x7fff001fee20 = v6009;

    // 0x14093a17e: and edi, 0x2fa33a9
    *(bytes<0>*)<sym> = t558;

    // 0x14093a184: cmp rdx, rsi
    *(bytes<0>*)<sym> = t559;

    // 0x14093a187: adc r8d, 0
    *(bytes<0>*)<sym> = t560;

    // 0x14093a18e: cmp rdx, rax
    *(bytes<0>*)<sym> = t561;

    // 0x14093a191: sbb r8d, edi
    *(bytes<0>*)<sym> = t562;

    // 0x14093a194: add r8d, 0x17d19d4
    *(bytes<0>*)<sym> = t563;

    // 0x14093a1a8: mov eax, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x14093a1ae: and eax, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x14093a1b1: add eax, eax
    *(bytes<0>*)<sym> = t566;

    // 0x14093a1b3: add r12d, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x14093a1b9: sub r12d, eax
    *(bytes<0>*)<sym> = t568;

    // 0x14093a1cd: and r13d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14093a1e2: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6262;

    // 0x14093a1ec: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t570;
    *(uint8_t*)0x7fff001fedfe = t571;
    *(uint8_t*)0x7fff001fedfd = t572;
    *(uint8_t*)0x7fff001fedfc = t573;
    *(uint8_t*)0x7fff001fedfb = t548;
    *(uint8_t*)0x7fff001fedfa = t549;
    *(uint8_t*)0x7fff001fedf9 = t550;
    *(uint64_t*)0x7fff001fedf8 = v6282;

    // 0x14093a1f7: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t574;
    *(uint8_t*)0x7fff001fede6 = t575;
    *(uint8_t*)0x7fff001fede5 = t576;
    *(uint8_t*)0x7fff001fede4 = t577;
    *(uint8_t*)0x7fff001fede3 = t578;
    *(uint8_t*)0x7fff001fede2 = t579;
    *(uint8_t*)0x7fff001fede1 = t580;
    *(uint64_t*)0x7fff001fede0 = v6173;

    // 0x14093a20a: mov edx, r8d
    *(bytes<0>*)<sym> = t581;

    // 0x14093a20d: and edx, esi
    *(bytes<0>*)<sym> = t582;

    // 0x14093a20f: and r15d, esi
    *(bytes<0>*)<sym> = t583;

    // 0x14093a212: and r12d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x14093a226: lea r10d, [rdi + rax]
    *(bytes<0>*)<sym> = t585;

    // 0x14093a22a: and eax, esi
    *(bytes<0>*)<sym> = t586;

    // 0x14093a22e: cmp edx, r15d
    *(bytes<0>*)<sym> = t587;

    // 0x14093a237: cmp r12d, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x14093a23e: add r10d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x14093a244: and r9d, esi
    *(bytes<0>*)<sym> = t590;

    // 0x14093a247: sub r10d, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x14093a24a: sub r10d, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x14093a24d: and esi, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x14093a265: and edx, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x14093a26c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t595;
    *(uint8_t*)0x7fff001fedee = t596;
    *(uint8_t*)0x7fff001feded = t597;
    *(uint8_t*)0x7fff001fedec = t598;
    *(uint8_t*)0x7fff001fedeb = t599;
    *(uint8_t*)0x7fff001fedea = t600;
    *(uint8_t*)0x7fff001fede9 = t601;
    *(uint64_t*)0x7fff001fede8 = v6512;

    // 0x14093a276: cmp eax, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x14093a294: mov qword ptr [rax + r8], r10
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v6558;

    // 0x14093a298: add edi, ebx
    *(bytes<0>*)<sym> = t603;

    // 0x14093a29c: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t604;

    // 0x14093a2a5: and eax, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x14093a2a7: or eax, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x14093a2ab: cmp esi, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x14093a2b1: add r13d, r11d
    *(bytes<0>*)<sym> = t608;

    // 0x14093a2b4: neg r13d
    *(bytes<0>*)<sym> = t609;

    // 0x14093a2b9: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = t610;

    // 0x14093a2c4: and esi, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x14093a2c7: or esi, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x14093a2c9: add esi, edx
    *(bytes<0>*)<sym> = t613;

    // 0x14093a2cb: add r15d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t614;

    // 0x14093a2cf: add r15d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x14093a2d2: sub r15d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x14093a319: mov edx, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x14093a31c: and edx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x14093a31e: add edx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x14093a320: lea r9d, [r15 + rsi]
    *(bytes<0>*)<sym> = t620;

    // 0x14093a329: and r9d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x14093a32c: neg edx
    *(bytes<0>*)<sym> = t622;

    // 0x14093a32e: lea ebx, [r15 + rdx]
    *(bytes<0>*)<sym> = t623;

    // 0x14093a332: add ebx, 0x36e2db6a
    *(bytes<0>*)<sym> = t624;

    // 0x14093a338: and ebx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x14093a348: and edx, 0x420ac7e6
    *(bytes<0>*)<sym> = t626;

    // 0x14093a350: cmp r9d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x14093a359: cmp ebx, r9d
    *(bytes<0>*)<sym> = t628;

    // 0x14093a375: mov qword ptr [r11 + r9], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v6908;

    // 0x14093a379: add r8d, edi
    *(bytes<0>*)<sym> = t629;

    // 0x14093a382: lea r14d, [r8 + r11]
    *(bytes<0>*)<sym> = t630;

    // 0x14093a389: and r9d, eax
    *(bytes<0>*)<sym> = t631;

    // 0x14093a38c: sub r14d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x14093a38f: sub r14d, esi
    *(bytes<0>*)<sym> = t633;

    // 0x14093a392: and eax, r14d
    *(bytes<0>*)<sym> = t634;

    // 0x14093a3a3: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t635;

    // 0x14093a3b1: cmp r9d, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x14093a3be: or edx, esi
    *(bytes<0>*)<sym> = t637;

    // 0x14093a3c0: neg edx
    *(bytes<0>*)<sym> = t638;

    // 0x14093a3c2: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t639;

    // 0x14093a3ce: cmp eax, r9d
    *(bytes<0>*)<sym> = t640;

    // 0x14093a3e7: movzx eax, r8b
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x14093a414: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t643;
    *(uint8_t*)0x7fff001fee46 = t644;
    *(uint8_t*)0x7fff001fee45 = t645;
    *(uint8_t*)0x7fff001fee44 = t646;
    *(uint8_t*)0x7fff001fee43 = t647;
    *(uint8_t*)0x7fff001fee42 = t648;
    *(uint8_t*)0x7fff001fee41 = t649;
    *(uint64_t*)0x7fff001fee40 = v7161;

    // 0x14093a417: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t650;
    *(uint8_t*)0x7fff001fee4e = t651;
    *(uint8_t*)0x7fff001fee4d = t652;
    *(uint8_t*)0x7fff001fee4c = t653;
    *(uint8_t*)0x7fff001fee4b = t654;
    *(uint8_t*)0x7fff001fee4a = t655;
    *(uint8_t*)0x7fff001fee49 = t656;
    *(uint64_t*)0x7fff001fee48 = v7151;

    // 0x14093a44d: mov qword ptr [rdx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t657;
    *(uint8_t*)0x7fff001fee76 = t658;
    *(uint8_t*)0x7fff001fee75 = t659;
    *(uint8_t*)0x7fff001fee74 = t660;
    *(uint8_t*)0x7fff001fee73 = t661;
    *(uint8_t*)0x7fff001fee72 = t662;
    *(uint8_t*)0x7fff001fee71 = t663;
    *(uint64_t*)0x7fff001fee70 = v7224;

    // 0x14093a45f: mov qword ptr [rdx + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t664;
    *(uint8_t*)0x7fff001feece = t665;
    *(uint8_t*)0x7fff001feecd = t666;
    *(uint8_t*)0x7fff001feecc = t667;
    *(uint8_t*)0x7fff001feecb = t668;
    *(uint8_t*)0x7fff001feeca = t669;
    *(uint8_t*)0x7fff001feec9 = t670;
    *(uint64_t*)0x7fff001feec8 = v7257;

    // 0x14093a4b2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t671;
    *(uint8_t*)0x7fff001fee2e = t672;
    *(uint8_t*)0x7fff001fee2d = t673;
    *(uint8_t*)0x7fff001fee2c = t674;
    *(uint8_t*)0x7fff001fee2b = t548;
    *(uint8_t*)0x7fff001fee2a = t549;
    *(uint8_t*)0x7fff001fee29 = t550;
    *(uint64_t*)0x7fff001fee28 = v7352;

    // 0x14093a4d4: mov qword ptr [rdx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t675;
    *(uint8_t*)0x7fff001fef36 = t676;
    *(uint8_t*)0x7fff001fef35 = t677;
    *(uint8_t*)0x7fff001fef34 = t678;
    *(uint8_t*)0x7fff001fef33 = t679;
    *(uint8_t*)0x7fff001fef32 = t680;
    *(uint8_t*)0x7fff001fef31 = t681;
    *(uint64_t*)0x7fff001fef30 = v7413;

    // 0x14093a502: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t682;
    *(uint8_t*)0x7fff001fef3e = t683;
    *(uint8_t*)0x7fff001fef3d = t684;
    *(uint8_t*)0x7fff001fef3c = t685;
    *(uint8_t*)0x7fff001fef3b = t686;
    *(uint8_t*)0x7fff001fef3a = t687;
    *(uint8_t*)0x7fff001fef39 = t688;
    *(uint64_t*)0x7fff001fef38 = v7448;

    // 0x14093a564: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t689;
    *(uint8_t*)0x7fff001fedf6 = t690;
    *(uint8_t*)0x7fff001fedf5 = t691;
    *(uint8_t*)0x7fff001fedf4 = t692;
    *(uint8_t*)0x7fff001fedf3 = t693;
    *(uint8_t*)0x7fff001fedf2 = t694;
    *(uint8_t*)0x7fff001fedf1 = t695;
    *(uint64_t*)0x7fff001fedf0 = v7558;

    // 0x14093a57d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t696;
    *(uint8_t*)0x7fff001fee1e = t697;
    *(uint8_t*)0x7fff001fee1d = t698;
    *(uint8_t*)0x7fff001fee1c = t699;
    *(uint8_t*)0x7fff001fee1b = t700;
    *(uint8_t*)0x7fff001fee1a = t701;
    *(uint8_t*)0x7fff001fee19 = t702;
    *(uint64_t*)0x7fff001fee18 = v7591;

    // 0x14093a5f2: or qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t671;
    *(uint8_t*)0x7fff001fee2e = t672;
    *(uint8_t*)0x7fff001fee2d = t673;
    *(uint8_t*)0x7fff001fee2c = t674;
    *(uint8_t*)0x7fff001fee2b = t548;
    *(uint8_t*)0x7fff001fee2a = t549;
    *(uint8_t*)0x7fff001fee29 = t550;
    *(uint64_t*)0x7fff001fee28 = v7352;

    // 0x14093a604: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7735;

    // 0x14093a65a: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v7853;

    // 0x14093a669: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7872;

    // 0x14093a698: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v7901;

    // 0x14093a6d0: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t717;
    *(uint8_t*)0x7fff001fef96 = t718;
    *(uint8_t*)0x7fff001fef95 = t719;
    *(uint8_t*)0x7fff001fef94 = t720;
    *(uint8_t*)0x7fff001fef93 = t721;
    *(uint8_t*)0x7fff001fef92 = t722;
    *(uint8_t*)0x7fff001fef91 = t723;
    *(uint64_t*)0x7fff001fef90 = v7966;

    // 0x14093a6f1: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t724;
    *(uint8_t*)0x7fff001fef9e = t725;
    *(uint8_t*)0x7fff001fef9d = t726;
    *(uint8_t*)0x7fff001fef9c = t727;
    *(uint8_t*)0x7fff001fef9b = t728;
    *(uint8_t*)0x7fff001fef9a = t729;
    *(uint8_t*)0x7fff001fef99 = t730;
    *(uint64_t*)0x7fff001fef98 = v8010;

    // 0x14093a704: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v8039;

    // 0x14093a742: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v8104;

    // 0x14048a44d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x14048a452;

    // 0x14048a45a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x14048a45e;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t745;
    *(uint8_t*)0x7fff001feff6 = t746;
    *(uint8_t*)0x7fff001feff5 = t747;
    *(uint8_t*)0x7fff001feff4 = t748;
    *(uint8_t*)0x7fff001feff3 = t749;
    *(uint8_t*)0x7fff001feff2 = t750;
    *(uint8_t*)0x7fff001feff1 = t751;
    *(uint64_t*)0x7fff001feff0 = v8227;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t752;
    *(uint8_t*)0x7fff001fefee = t753;
    *(uint8_t*)0x7fff001fefed = t754;
    *(uint8_t*)0x7fff001fefec = t755;
    *(uint8_t*)0x7fff001fefeb = t756;
    *(uint8_t*)0x7fff001fefea = t757;
    *(uint8_t*)0x7fff001fefe9 = t758;
    *(uint64_t*)0x7fff001fefe8 = v8259;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t759;
    *(uint8_t*)0x7fff001fefe6 = t760;
    *(uint8_t*)0x7fff001fefe5 = t761;
    *(uint8_t*)0x7fff001fefe4 = t762;
    *(uint8_t*)0x7fff001fefe3 = t763;
    *(uint8_t*)0x7fff001fefe2 = t764;
    *(uint8_t*)0x7fff001fefe1 = t765;
    *(uint64_t*)0x7fff001fefe0 = v8257;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0xf69631ed912d50c: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t766;
    *(uint8_t*)0x8006e139ccfa0626 = t766;

    // 0xf69631ed912d50e: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t767;
    *(uint8_t*)0x8006e139ccfa0626 = t767;

    // 0xf69631ed912d510: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t768;
    *(uint8_t*)0x8006e139ccfa0626 = t768;

    // 0xf69631ed912d512: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t769;
    *(uint8_t*)0x8006e139ccfa0626 = t769;

    // 0xf69631ed912d514: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t770;
    *(uint8_t*)0x8006e139ccfa0626 = t770;

    // 0xf69631ed912d516: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t771;
    *(uint8_t*)0x8006e139ccfa0626 = t771;

    // 0xf69631ed912d518: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t772;
    *(uint8_t*)0x8006e139ccfa0626 = t772;

    // 0xf69631ed912d51a: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t773;
    *(uint8_t*)0x8006e139ccfa0626 = t773;

    // 0xf69631ed912d51c: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t774;
    *(uint8_t*)0x8006e139ccfa0626 = t774;

    // 0xf69631ed912d51e: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t775;
    *(uint8_t*)0x8006e139ccfa0626 = t775;

    // 0xf69631ed912d520: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t776;
    *(uint8_t*)0x8006e139ccfa0626 = t776;

    // 0xf69631ed912d522: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t777;
    *(uint8_t*)0x8006e139ccfa0626 = t777;

    // 0xf69631ed912d524: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t778;
    *(uint8_t*)0x8006e139ccfa0626 = t778;

    // 0xf69631ed912d526: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t779;
    *(uint8_t*)0x8006e139ccfa0626 = t779;

    // 0xf69631ed912d528: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t780;
    *(uint8_t*)0x8006e139ccfa0626 = t780;

    // 0xf69631ed912d52a: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t781;
    *(uint8_t*)0x8006e139ccfa0626 = t781;

    // 0xf69631ed912d52c: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t782;
    *(uint8_t*)0x8006e139ccfa0626 = t782;

    // 0xf69631ed912d52e: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t783;
    *(uint8_t*)0x8006e139ccfa0626 = t783;

    // 0xf69631ed912d530: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t784;
    *(uint8_t*)0x8006e139ccfa0626 = t784;

    // 0xf69631ed912d532: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t785;
    *(uint8_t*)0x8006e139ccfa0626 = t785;

    // 0xf69631ed912d534: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t786;
    *(uint8_t*)0x8006e139ccfa0626 = t786;

    // 0xf69631ed912d536: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t787;
    *(uint8_t*)0x8006e139ccfa0626 = t787;

    // 0xf69631ed912d538: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t788;
    *(uint8_t*)0x8006e139ccfa0626 = t788;

    // 0xf69631ed912d53a: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t789;
    *(uint8_t*)0x8006e139ccfa0626 = t789;

    // 0xf69631ed912d53c: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t790;
    *(uint8_t*)0x8006e139ccfa0626 = t790;

    // 0xf69631ed912d53e: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t791;
    *(uint8_t*)0x8006e139ccfa0626 = t791;

    // 0xf69631ed912d540: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t792;
    *(uint8_t*)0x8006e139ccfa0626 = t792;

    // 0xf69631ed912d542: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t793;
    *(uint8_t*)0x8006e139ccfa0626 = t793;

    // 0xf69631ed912d544: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t794;
    *(uint8_t*)0x8006e139ccfa0626 = t794;

    // 0xf69631ed912d546: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t795;
    *(uint8_t*)0x8006e139ccfa0626 = t795;

    // 0xf69631ed912d548: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t796;
    *(uint8_t*)0x8006e139ccfa0626 = t796;

    // 0xf69631ed912d54a: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t797;
    *(uint8_t*)0x8006e139ccfa0626 = t797;

    // 0xf69631ed912d54c: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t798;
    *(uint8_t*)0x8006e139ccfa0626 = t798;

    // 0xf69631ed912d54e: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t799;
    *(uint8_t*)0x8006e139ccfa0626 = t799;

    // 0xf69631ed912d550: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t800;
    *(uint8_t*)0x8006e139ccfa0626 = t800;

    // 0xf69631ed912d552: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t801;
    *(uint8_t*)0x8006e139ccfa0626 = t801;

    // 0xf69631ed912d554: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t802;
    *(uint8_t*)0x8006e139ccfa0626 = t802;

    // 0xf69631ed912d556: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t803;
    *(uint8_t*)0x8006e139ccfa0626 = t803;

    // 0xf69631ed912d558: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t804;
    *(uint8_t*)0x8006e139ccfa0626 = t804;

    // 0xf69631ed912d55a: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t805;
    *(uint8_t*)0x8006e139ccfa0626 = t805;

    // 0xf69631ed912d55c: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t806;
    *(uint8_t*)0x8006e139ccfa0626 = t806;

    // 0xf69631ed912d55e: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t807;
    *(uint8_t*)0x8006e139ccfa0626 = t807;

    // 0xf69631ed912d560: add byte ptr [rax], al
    *(uint8_t*)0x8006e139ccfa0626 = t808;
    *(uint8_t*)0x8006e139ccfa0626 = t808;
```
