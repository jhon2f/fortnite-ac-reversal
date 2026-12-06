# Devirtualized pseudocode — chain bdll_1803cbfa1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cbfa1` |
| seed | `0x2e3d234d64ad3d76` |
| insns_emulated | `4000` |
| expected_insns | `1175` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18080ae7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3465 |
| raw mem_writes | 4053 |
| stmts after lifting | 7518 |
| constant-only writes before fold | 5014 |
| constant-only writes after fold  | 5014 |
| byte-stores coalesced | 423 |
| stmts killed by DCE | 3352 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x47f3458f1aa906ed
   rcx = 0x2eedbe0b0d40133e
   rdx = 0xb013d751b8701877
   r12 = 0x0
   r13 = 0x8b23347544d6a5a5
   rsp = 0x7fff001fe990
   rip = 0x18080ae81
```

## CSE common sub-expressions

```
    t1 = (v2882 ^ v2880)
    t2 = (v2884 * v2880)
    t3 = (v2895 >> 0x3c)
    t4 = (v2904 >> 0x20)
    t5 = (v2906 >> (zext<64>(extract<7:0>(v2897)) & 0x3f))
    t6 = (v2913 ^ v2891)
    t7 = (v2929 ^ v2927)
    t8 = (v2931 * v2927)
    t9 = (v2942 >> 0x3c)
   t10 = (v2951 >> 0x20)
   t11 = (v2953 >> (zext<64>(extract<7:0>(v2944)) & 0x3f))
   t12 = (v2920 * v2880)
   t13 = (v2960 ^ v2938)
   t14 = (v2971 * v2927)
   t15 = (v2978 ^ v2967)
   t16 = (v2991 ^ v2989)
   t17 = (v2993 * v2989)
   t18 = (v3004 >> 0x3c)
   t19 = (v3013 >> 0x20)
   t20 = (v3015 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
   t21 = (v3022 ^ v3000)
   t22 = (v3029 * v2989)
   t23 = (v3036 ^ v2967)
   t24 = (v3049 ^ v3047)
   t25 = (v3064 * v3047)
   t26 = (v3075 >> 0x3c)
   t27 = (v3084 >> 0x20)
   t28 = (v3086 >> (zext<64>(extract<7:0>(v3077)) & 0x3f))
   t29 = (v3093 ^ v3071)
   t30 = (v3100 * v3047)
   t31 = (v3107 ^ v2967)
   t32 = concat(0x0, ((v3140 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3140 == 1) ? 0x1 : 0x0))
   t34 = (v3159 ^ v3040)
   t35 = concat(0x0, ((v3173 == 0) ? 0x1 : 0x0))
   t36 = (v3188 ^ v2982)
   t37 = concat(0x0, ((v3202 == 0) ? 0x1 : 0x0))
   t38 = (v3197 | v3168)
   t39 = concat(0x0, ((v3229 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3233)
   t41 = (v3275 >> 0x2d)
   t42 = (v3297 ^ v3295)
   t43 = (v3299 * v3295)
   t44 = (v3310 >> 0x3c)
   t45 = (v3319 >> 0x20)
   t46 = (v3321 >> (zext<64>(extract<7:0>(v3312)) & 0x3f))
   t47 = (v3328 ^ v3306)
   t48 = (v3345 * v3295)
   t49 = (v3352 ^ v2967)
   t50 = (v3417 + v3398)
   t51 = (v3449 * v3288)
   t52 = (v3477 * v3462)
   t53 = (v3479 - v3288)
   t54 = (v3502 + v3483)
   t55 = (v3527 + v3363)
   t56 = (v3529 * v3234)
   t57 = (v3580 ^ v3578)
   t58 = (v3584 * v3578)
   t59 = (v3595 >> 0x3c)
   t60 = (v3604 >> 0x20)
   t61 = (v3606 >> (zext<64>(extract<7:0>(v3597)) & 0x3f))
   t62 = (v3613 ^ v3591)
   t63 = (v3629 ^ v3627)
   t64 = (v3631 * v3627)
   t65 = (v3642 >> 0x3c)
   t66 = (v3651 >> 0x20)
   t67 = (v3653 >> (zext<64>(extract<7:0>(v3644)) & 0x3f))
   t68 = (v3620 * v3578)
   t69 = (v3660 ^ v3638)
   t70 = (v3671 * v3627)
   t71 = (v3667 ^ v3678)
   t72 = (v3691 ^ v3689)
   t73 = (v3693 * v3689)
   t74 = (v3704 >> 0x3c)
   t75 = (v3713 >> 0x20)
   t76 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t77 = (v3729 ^ v3682)
   t78 = (v3722 ^ v3700)
   t79 = (v3751 * v3689)
   t80 = (v3758 ^ v3678)
   t81 = (v3769 ^ v3762)
   t82 = (v3809 - v3537)
   t83 = (v3823 | v3771)
   t84 = concat(extract<63:8>(v3771), ((v3830 == 1) ? 0x1 : 0x0))
   t85 = (v3836 ^ v3834)
   t86 = (v3851 * v3834)
   t87 = (v3862 >> 0x3c)
   t88 = (v3873 >> 0x20)
   t89 = (v3875 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t90 = (v3882 ^ v3858)
   t91 = (v3889 * v3834)
   t92 = (v3896 ^ v3678)
   t93 = (v3914 ^ v3907)
   t94 = concat(0x0, ((v3928 == 1) ? 0x1 : 0x0))
   t95 = (v3949 ^ v3947)
   t96 = (v3951 * v3947)
   t97 = (v3962 >> 0x3c)
   t98 = (v3971 >> 0x20)
   t99 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
  t100 = (v3980 ^ v3958)
  t101 = (v4005 * v3947)
  t102 = (v4012 ^ v3678)
  t103 = (v4042 - v4034)
  t104 = (v4052 + v4044)
  t105 = concat(extract<63:8>(v3958), 0x0)
  t106 = (v4295 - v4078)
  t107 = zext<?>(v4534)
  t108 = (v4664 - v4078)
  t109 = (v4693 + v4685)
  t110 = (v4739 - v4731)
  t111 = (v4774 - v4766)
  t112 = (v4078 + v4430)
  t113 = (v5915 + v5907)
  t114 = (v5961 | v3731)
  t115 = (v5963 | v3771)
  t116 = concat(extract<63:8>(v5983), ((v5988 == 0) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v5983), (((v5988 == 0) ? 0x1 : 0x0) | 0x1))
  t118 = concat(extract<63:8>(v5983), ((((v5988 == 0) ? 0x1 : 0x0) | 0x1) & 0xe3))
  t119 = zext<?>(v6045)
  t120 = (v6066 * v3419)
  t121 = zext<?>(v6079)
  t122 = zext<?>(v6084)
  t123 = zext<?>(v6092)
  t124 = zext<?>(v6099)
  t125 = (v6073 + v6110)
  t126 = zext<?>(v6139)
  t127 = zext<?>(v6142)
  t128 = zext<?>(v6150)
  t129 = zext<?>(v6158)
  t130 = (v6166 >> 0x1b)
  t131 = zext<?>(v6177)
  t132 = zext<?>(v6180)
  t133 = (v6188 >> 0x1b)
  t134 = zext<?>(v6199)
  t135 = zext<?>(v6202)
  t136 = concat(0x0, (((~(v6219) & ~(v6223)) == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((~(v6236) & ~(v6240)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v6244)
  t139 = zext<?>(v6255)
  t140 = zext<?>(v6263)
  t141 = zext<?>(v6272)
  t142 = zext<?>(v6281)
  t143 = (v6273 << 0x1b)
  t144 = (v6159 | v6289)
  t145 = (v6168 >> 0x36)
  t146 = (v6310 >> 0x36)
  t147 = zext<?>(v6319)
  t148 = zext<?>(v6322)
  t149 = concat(0x0, (((~(v6339) & ~(v6343)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6347)
  t151 = concat(0x0, ((v6368 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6372)
  t153 = zext<?>(v6380)
  t154 = concat(0x0, (((~(v6397) & ~(v6401)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6405)
  t156 = zext<?>(v6414)
  t157 = concat(0x0, ((v6435 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6439)
  t159 = zext<?>(v6447)
  t160 = zext<?>(v6455)
  t161 = zext<?>(v6464)
  t162 = zext<?>(v6473)
  t163 = zext<?>(v6482)
  t164 = (v6491 & v6296)
  t165 = (v6483 << 0x36)
  t166 = (v6493 | v6500)
  t167 = (v6514 * v6516)
  t168 = (v6522 * v6518)
  t169 = (v6524 + v6507)
  t170 = (v6571 * v6573)
  t171 = (v6579 * v6528)
  t172 = (v6581 - v6549)
  t173 = (v6575 + v6585)
  t174 = (v6632 + v6613)
  t175 = concat(extract<63:8>(v6296), 0x1)
  t176 = (v6896 + v6654)
  t177 = (v6887 + v6654)
  t178 = (v6963 + v6965)
  t179 = (v6973 + v6963)
  t180 = (v7019 * v3462)
  t181 = (v7021 + v3288)
  t182 = (v6963 + v7045)
  t183 = (v7105 + v7113)
  t184 = (v6516 * v7148)
  t185 = (v7154 * v7150)
  t186 = (v7160 * v7150)
  t187 = (v7162 - v7148)
  t188 = (v7156 + v7148)
  t189 = (v7182 * v6965)
  t190 = (v7166 + v6965)
  t191 = (v7194 ^ v3582)
  t192 = (v7203 * v7196)
  t193 = (v7196 + v7166)
  t194 = (v7205 + v7166)
  t195 = (v7184 + v7166)
  t196 = (v7166 + v7045)
  t197 = (v7351 + v7367)
  t198 = (v7400 | v3142)
  t199 = (v7409 | v7402)
  t200 = (v7437 - v7445)
  t201 = (v7455 + v7447)
  t202 = (v7488 - v7469)
  t203 = (v7498 + v7490)
  t204 = (v7510 * v7512)
  t205 = (v7610 + v7514)
  t206 = (v7643 + v7635)
  t207 = (v7512 * v7711)
  t208 = (v7711 + v7717)
  t209 = (v7888 * v7890)
  t210 = (v7892 + v7896)
  t211 = (v7906 - v7896)
  t212 = (v7916 * v7890)
  t213 = (v7918 + v7908)
  t214 = (v7982 - v7984)
  t215 = (v8045 - v7998)
  t216 = (v8057 + v8049)
  t217 = (v8008 - v7998)
  t218 = (v8067 + v8041)
  t219 = (v8103 + v8095)
  t220 = (v8138 + v3582)
  t221 = (v8140 * v6048)
  t222 = (v8186 - v8148)
  t223 = (v8202 + v8194)
  t224 = (v8148 + v6110)
  t225 = (v8280 * v8282)
  t226 = (v8284 + v8288)
  t227 = (v8298 - v8288)
  t228 = (v8308 * v8282)
  t229 = (v8310 + v8300)
  t230 = (v8478 - v8474)
  t231 = (v8474 + v8505)
  t232 = (v7713 + v8526)
  t233 = (v8526 - v8507)
  t234 = (v8544 + v8498)
  t235 = (v8582 + v8574)
  t236 = (v8592 + v4016)
  t237 = (v8616 + v8608)
  t238 = (v8640 + v8632)
  t239 = (v8732 + v8724)
  t240 = (v8830 + v5942)
  t241 = (v8846 + v8838)
  t242 = (v9070 * v9068)
  t243 = (v9076 >> 0x20)
  t244 = (v9085 >> 0x3c)
  t245 = (v9078 >> (zext<64>(extract<7:0>(v9087)) & 0x3f))
  t246 = (v9072 ^ v9094)
  t247 = (v9101 * v9108)
  t248 = (v9110 ^ v9064)
  t249 = (v9066 << 0x2d)
  t250 = (v8888 | v9121)
  t251 = (v9137 * v9135)
  t252 = (v9143 >> 0x20)
  t253 = (v9152 >> 0x3c)
  t254 = (v9145 >> (zext<64>(extract<7:0>(v9154)) & 0x3f))
  t255 = (v9139 ^ v9161)
  t256 = (v9168 * v9175)
  t257 = (v9177 ^ v9064)
  t258 = (v9215 * v9213)
  t259 = zext<?>(v9221)
  t260 = (v9181 * v9256)
  t261 = zext<?>(v9262)
  t262 = concat(extract<63:8>(v9501), 0x1)
  t263 = (v10954 * v10941)
  t264 = (v10960 >> 0x23)
  t265 = -(v11066)
  t266 = (v11068 & v11076)
  t267 = -(v10962)
  t268 = zext<?>(v11110)
  t269 = zext<?>(v11119)
  t270 = (v11087 & v11076)
  t271 = zext<?>(v11143)
  t272 = (v11144 << 0x23)
  t273 = (v11152 | v11128)
  t274 = (v11168 ^ v11166)
  t275 = (v11183 * v11166)
  t276 = (v11194 >> 0x3c)
  t277 = (v11203 >> 0x20)
  t278 = (v11205 >> (zext<64>(extract<7:0>(v11196)) & 0x3f))
  t279 = (v11212 ^ v11190)
  t280 = (v11219 * v11166)
  t281 = (v11170 ^ v11230)
  t282 = (v11232 * v11230)
  t283 = (v11243 >> 0x3c)
  t284 = (v11252 >> 0x20)
  t285 = (v11254 >> (zext<64>(extract<7:0>(v11245)) & 0x3f))
  t286 = (v11261 ^ v11239)
  t287 = (v11268 * v11230)
  t288 = (v11279 ^ v11226)
  t289 = zext<?>(v11288)
  t290 = (v11296 ^ v11281)
  t291 = (v11305 + v11298)
  t292 = (v11315 & v10999)
  t293 = (v11307 >> 0x11)
  t294 = (v11326 & v10999)
  t295 = zext<?>(v11375)
  t296 = zext<?>(v11383)
  t297 = zext<?>(v11388)
  t298 = concat(0x0, extract<7:0>(v11388))
  t299 = zext<?>(v11413)
  t300 = zext<?>(v11416)
  t301 = zext<?>(v11421)
  t302 = concat(extract<63:8>(v11414), (extract<7:0>(v11281) ^ 0xc7))
  t303 = concat(extract<63:8>(v11414), ((extract<7:0>(v11281) ^ 0xc7) + 0x9c))
  t304 = zext<?>(v11447)
  t305 = concat(extract<63:8>(v11448), (((extract<7:0>(v11281) ^ 0xc7) + 0x9c) & 0x1f))
  t306 = concat(extract<63:8>(v11417), (extract<7:0>(v11281) ^ 0xd8))
  t307 = concat(extract<63:8>(v11417), ((extract<7:0>(v11281) ^ 0xd8) + 0xa9))
  t308 = zext<?>(v11474)
  t309 = zext<?>(v11486)
  t310 = zext<?>(v11501)
  t311 = zext<?>(v11509)
  t312 = concat(0x0, (((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v11534)
  t314 = zext<?>(v11543)
  t315 = zext<?>(v11554)
  t316 = concat(extract<63:8>(v11487), (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0))
  t317 = concat(extract<63:8>(v11535), ((v11577 == 1) ? 0x1 : 0x0))
  t318 = concat(0x0, ((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)))
  t319 = concat(0x0, (((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)))
  t320 = concat(0x0, ((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)))
  t321 = zext<?>(v11603)
  t322 = concat(extract<63:8>(v11604), (((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c))
  t323 = concat(extract<63:8>(v11604), ((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2))
  t324 = concat(extract<63:8>(v11604), (((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)))
  t325 = zext<?>(v11628)
  t326 = zext<?>(v11631)
  t327 = concat(extract<63:8>(v11604), ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) | ((extract<7:0>(v11281) ^ 0xd8) + 0xa9)))
  t328 = concat(extract<63:8>(v11632), (extract<7:0>((v11620 + v11464)) - ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) | ((extract<7:0>(v11281) ^ 0xd8) + 0xa9))))
  t329 = concat(extract<63:8>(v11629), ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) & 0x1f))
  t330 = concat(extract<63:8>(v11641), (extract<7:0>((v11620 + v11464)) & 0x1f))
  t331 = concat(extract<63:8>(v11417), (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5))
  t332 = concat(extract<63:8>(v11414), (((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5))
  t333 = concat(extract<63:8>(v11414), ((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)))
  t334 = zext<?>(v11695)
  t335 = concat(extract<63:8>(v11696), (((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) | (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)))
  t336 = concat(extract<63:8>(v11414), ((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) + (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11707)))
  t337 = concat(extract<63:8>(v11632), ((extract<7:0>((v11620 + v11464)) - ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) | ((extract<7:0>(v11281) ^ 0xd8) + 0xa9))) & 0x1f))
  t338 = concat(extract<63:8>(v11414), (((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) + (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11707)) - ((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) | (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11730))))
  t339 = concat(extract<63:8>(v11414), ((((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) + (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11707)) - ((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) | (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11730))) << 0x5))
  t340 = concat(extract<63:8>(v11414), (((((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) + (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11707)) - ((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) | (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11730))) << 0x5) | ((extract<7:0>((v11620 + v11464)) - ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) | ((extract<7:0>(v11281) ^ 0xd8) + 0xa9))) & 0x1f)))
  t341 = zext<?>(v11758)
  t342 = zext<?>(v11766)
  t343 = zext<?>(v11775)
  t344 = zext<?>(v11778)
  t345 = zext<?>(v11788)
  t346 = zext<?>(v11796)
  t347 = zext<?>(v11815)
  t348 = (v11834 * v11816)
  t349 = (v19893 & v19895)
  t350 = (v19891 + v19915)
  t351 = (v19917 & v19895)
  t352 = (v19926 >> 0x23)
  t353 = zext<?>(v19943)
  t354 = concat(extract<63:8>(v19891), 0x0)
  t355 = (v19944 << 0x23)
  t356 = (v19919 - v19823)
  t357 = (v20091 + v20084)
  t358 = (v20099 - v19876)
  t359 = (v23159 ^ v23155)
  t360 = (v23161 * v23155)
  t361 = (v23172 >> 0x3c)
  t362 = (v23181 >> 0x20)
  t363 = (v23183 >> (zext<64>(extract<7:0>(v23174)) & 0x3f))
  t364 = (v23199 ^ v23197)
  t365 = (v23201 * v23197)
  t366 = (v23212 >> 0x3c)
  t367 = (v23221 >> 0x20)
  t368 = (v23223 >> (zext<64>(extract<7:0>(v23214)) & 0x3f))
  t369 = (v23190 ^ v23168)
  t370 = (v23351 * v23155)
  t371 = (v23230 ^ v23208)
  t372 = (v23362 * v23197)
  t373 = (v23358 ^ v23369)
  t374 = concat(0x0, ((v23439 == 0) ? 0x1 : 0x0))
  t375 = concat(0x0, ((v23439 == 1) ? 0x1 : 0x0))
  t376 = (v23471 ^ v23469)
  t377 = (v23473 * v23469)
  t378 = (v23484 >> 0x3c)
  t379 = (v23493 >> 0x20)
  t380 = (v23495 >> (zext<64>(extract<7:0>(v23486)) & 0x3f))
  t381 = (v23502 ^ v23480)
  t382 = (v23509 * v23469)
  t383 = (v23516 ^ v23369)
  t384 = concat(0x0, ((v23549 == 0) ? 0x1 : 0x0))
  t385 = concat(0x0, ((v23549 == 1) ? 0x1 : 0x0))
  t386 = zext<?>(v23566)
  t387 = (v23578 ^ v23576)
  t388 = (v23580 * v23576)
  t389 = (v23591 >> 0x3c)
  t390 = (v23600 >> 0x20)
  t391 = (v23602 >> (zext<64>(extract<7:0>(v23593)) & 0x3f))
  t392 = (v23609 ^ v23587)
  t393 = (v23616 * v23576)
  t394 = zext<?>(v23627)
  t395 = concat(extract<63:8>(v23628), (((v23439 == 1) ? 0x1 : 0x0) & ((v23549 == 1) ? 0x1 : 0x0)))
  t396 = concat(extract<63:8>(v23628), 0x0)
  t397 = (v23623 ^ v23369)
  t398 = concat(0x0, ((v23673 == 0) ? 0x1 : 0x0))
  t399 = concat(0x0, ((v23673 == 1) ? 0x1 : 0x0))
  t400 = (v23157 ^ v23697)
  t401 = (v23699 * v23697)
  t402 = (v23721 >> 0x3c)
  t403 = (v23730 >> 0x20)
  t404 = (v23732 >> (zext<64>(extract<7:0>(v23723)) & 0x3f))
  t405 = (v23750 ^ v23746)
  t406 = (v23752 * v23746)
  t407 = (v23763 >> 0x3c)
  t408 = (v23772 >> 0x20)
  t409 = (v23774 >> (zext<64>(extract<7:0>(v23765)) & 0x3f))
  t410 = (v23790 ^ v23788)
  t411 = (v23792 * v23788)
  t412 = (v23803 >> 0x3c)
  t413 = (v23812 >> 0x20)
  t414 = (v23814 >> (zext<64>(extract<7:0>(v23805)) & 0x3f))
  t415 = (v23830 ^ v23828)
  t416 = (v23832 * v23828)
  t417 = (v23843 >> 0x3c)
  t418 = (v23852 >> 0x20)
  t419 = (v23854 >> (zext<64>(extract<7:0>(v23845)) & 0x3f))
  t420 = (v23748 ^ v23868)
  t421 = (v23870 * v23868)
  t422 = (v23881 >> 0x3c)
  t423 = (v23890 >> 0x20)
  t424 = (v23892 >> (zext<64>(extract<7:0>(v23883)) & 0x3f))
  t425 = (v23908 ^ v23706)
  t426 = (v23910 * v23917)
  t427 = (v23919 ^ v23369)
  t428 = (v23923 - v21847)
  t429 = (v23941 - v22858)
  t430 = (v23975 + v23967)
  t431 = (v23781 ^ v23759)
  t432 = (v23985 * v23992)
  t433 = (v23821 ^ v23799)
  t434 = (v23998 * v24005)
  t435 = (v24007 ^ v23994)
  t436 = (v24018 ^ v24011)
  t437 = (v23861 ^ v23839)
  t438 = (v24027 * v23828)
  t439 = (v24034 ^ v23994)
  t440 = (v24045 ^ v24038)
  t441 = (v24047 | v24020)
  t442 = (v23899 ^ v23877)
  t443 = (v24061 * v23868)
  t444 = (v24068 ^ v23994)
  t445 = (v24079 ^ v24072)
  t446 = (v24081 | v24054)
  t447 = concat(0x0, ((v24113 == 1) ? 0x1 : 0x0))
  t448 = zext<?>(v24117)
  t449 = concat(extract<63:8>(v24054), 0x0)
  t450 = (v24145 ^ v24143)
  t451 = (v24147 * v24143)
  t452 = (v24158 >> 0x3c)
  t453 = (v24167 >> 0x20)
  t454 = (v24169 >> (zext<64>(extract<7:0>(v24160)) & 0x3f))
  t455 = (v24176 ^ v24154)
  t456 = (v24183 * v24143)
  t457 = (v24190 ^ v23994)
  t458 = (v24212 - v24214)
  t459 = (v24216 - v22858)
  t460 = (v24258 + v24250)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2048)
  t483 = extract<55:48>(v2048)
  t484 = extract<47:40>(v2048)
  t485 = extract<39:32>(v2048)
  t486 = extract<31:24>(v2048)
  t487 = extract<23:16>(v2048)
  t488 = extract<15:8>(v2048)
  t489 = extract<63:56>(v2049)
  t490 = extract<55:48>(v2049)
  t491 = extract<47:40>(v2049)
  t492 = extract<39:32>(v2049)
  t493 = extract<31:24>(v2049)
  t494 = extract<23:16>(v2049)
  t495 = extract<15:8>(v2049)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2054)
  t504 = extract<55:48>(v2054)
  t505 = extract<47:40>(v2054)
  t506 = extract<39:32>(v2054)
  t507 = extract<31:24>(v2054)
  t508 = extract<23:16>(v2054)
  t509 = extract<15:8>(v2054)
  t510 = extract<63:56>(v2051)
  t511 = extract<55:48>(v2051)
  t512 = extract<47:40>(v2051)
  t513 = extract<39:32>(v2051)
  t514 = extract<31:24>(v2051)
  t515 = extract<23:16>(v2051)
  t516 = extract<15:8>(v2051)
  t517 = extract<63:56>(v2247)
  t518 = extract<55:48>(v2247)
  t519 = extract<47:40>(v2247)
  t520 = extract<39:32>(v2247)
  t521 = extract<31:24>(v2247)
  t522 = extract<23:16>(v2247)
  t523 = extract<15:8>(v2247)
  t524 = extract<63:56>(v2058)
  t525 = extract<55:48>(v2058)
  t526 = extract<47:40>(v2058)
  t527 = extract<39:32>(v2058)
  t528 = extract<31:24>(v2058)
  t529 = extract<23:16>(v2058)
  t530 = extract<15:8>(v2058)
  t531 = extract<63:56>(v2053)
  t532 = extract<55:48>(v2053)
  t533 = extract<47:40>(v2053)
  t534 = extract<39:32>(v2053)
  t535 = extract<31:24>(v2053)
  t536 = extract<23:16>(v2053)
  t537 = extract<15:8>(v2053)
  t538 = extract<63:56>(v2057)
  t539 = extract<55:48>(v2057)
  t540 = extract<47:40>(v2057)
  t541 = extract<39:32>(v2057)
  t542 = extract<31:24>(v2057)
  t543 = extract<23:16>(v2057)
  t544 = extract<15:8>(v2057)
  t545 = extract<63:56>(v2794)
  t546 = extract<55:48>(v2794)
  t547 = extract<47:40>(v2794)
  t548 = extract<39:32>(v2794)
  t549 = extract<31:24>(v2794)
  t550 = extract<23:16>(v2794)
  t551 = extract<15:8>(v2794)
  t552 = (v3111 - v3118)
  t553 = (extract<31:0>(v3157) & extract<31:0>(v3231))
  t554 = extract<63:56>(v3275)
  t555 = extract<55:48>(v3275)
  t556 = extract<47:40>(v3275)
  t557 = extract<39:32>(v3275)
  t558 = extract<31:24>(v3275)
  t559 = extract<23:16>(v3275)
  t560 = extract<15:8>(v3275)
  t561 = extract<63:56>(v3356)
  t562 = extract<55:48>(v3356)
  t563 = extract<47:40>(v3356)
  t564 = extract<39:32>(v3356)
  t565 = extract<31:24>(v3356)
  t566 = extract<23:16>(v3356)
  t567 = extract<15:8>(v3356)
  t568 = extract<63:56>(v3419)
  t569 = extract<55:48>(v3419)
  t570 = extract<47:40>(v3419)
  t571 = extract<39:32>(v3419)
  t572 = extract<31:24>(v3419)
  t573 = extract<23:16>(v3419)
  t574 = extract<15:8>(v3419)
  t575 = extract<63:56>(v3234)
  t576 = extract<55:48>(v3234)
  t577 = extract<47:40>(v3234)
  t578 = extract<39:32>(v3234)
  t579 = extract<31:24>(v3233)
  t580 = extract<23:16>(v3233)
  t581 = extract<15:8>(v3233)
  t582 = extract<63:56>(v3288)
  t583 = extract<55:48>(v3288)
  t584 = extract<47:40>(v3288)
  t585 = extract<39:32>(v3288)
  t586 = extract<31:24>(v3288)
  t587 = extract<23:16>(v3288)
  t588 = extract<15:8>(v3288)
  t589 = extract<63:56>(v3462)
  t590 = extract<55:48>(v3462)
  t591 = extract<47:40>(v3462)
  t592 = extract<39:32>(v3462)
  t593 = extract<31:24>(v3462)
  t594 = extract<23:16>(v3462)
  t595 = extract<15:8>(v3462)
  t596 = extract<63:56>(v3483)
  t597 = extract<55:48>(v3483)
  t598 = extract<47:40>(v3483)
  t599 = extract<39:32>(v3483)
  t600 = extract<31:24>(v3483)
  t601 = extract<23:16>(v3483)
  t602 = extract<15:8>(v3483)
  t603 = extract<63:56>(v3504)
  t604 = extract<55:48>(v3504)
  t605 = extract<47:40>(v3504)
  t606 = extract<39:32>(v3504)
  t607 = extract<31:24>(v3504)
  t608 = extract<23:16>(v3504)
  t609 = extract<15:8>(v3504)
  t610 = extract<63:56>(v3731)
  t611 = extract<55:48>(v3731)
  t612 = extract<47:40>(v3731)
  t613 = extract<39:32>(v3731)
  t614 = extract<31:24>(v3731)
  t615 = extract<23:16>(v3731)
  t616 = extract<15:8>(v3731)
  t617 = extract<63:56>(v3771)
  t618 = extract<55:48>(v3771)
  t619 = extract<47:40>(v3771)
  t620 = extract<39:32>(v3771)
  t621 = extract<31:24>(v3771)
  t622 = extract<23:16>(v3771)
  t623 = extract<15:8>(v3771)
  t624 = extract<63:56>(v3582)
  t625 = extract<55:48>(v3582)
  t626 = extract<47:40>(v3582)
  t627 = extract<39:32>(v3582)
  t628 = extract<31:24>(v3582)
  t629 = extract<23:16>(v3582)
  t630 = extract<15:8>(v3582)
  t631 = extract<63:56>(v3923)
  t632 = extract<55:48>(v3923)
  t633 = extract<47:40>(v3923)
  t634 = extract<39:32>(v3923)
  t635 = extract<31:24>(v3923)
  t636 = extract<23:16>(v3923)
  t637 = extract<15:8>(v3923)
  t638 = extract<63:56>(v4016)
  t639 = extract<55:48>(v4016)
  t640 = extract<47:40>(v4016)
  t641 = extract<39:32>(v4016)
  t642 = extract<31:24>(v4016)
  t643 = extract<23:16>(v4016)
  t644 = extract<15:8>(v4016)
  t645 = extract<63:56>(v4443)
  t646 = extract<55:48>(v4443)
  t647 = extract<47:40>(v4443)
  t648 = extract<39:32>(v4443)
  t649 = extract<31:24>(v4443)
  t650 = extract<23:16>(v4443)
  t651 = extract<15:8>(v4443)
  t652 = extract<63:56>(v4469)
  t653 = extract<55:48>(v4469)
  t654 = extract<47:40>(v4469)
  t655 = extract<39:32>(v4469)
  t656 = extract<31:24>(v4469)
  t657 = extract<23:16>(v4469)
  t658 = extract<15:8>(v4469)
  t659 = extract<63:56>(v4495)
  t660 = extract<55:48>(v4495)
  t661 = extract<47:40>(v4495)
  t662 = extract<39:32>(v4495)
  t663 = extract<31:24>(v4495)
  t664 = extract<23:16>(v4495)
  t665 = extract<15:8>(v4495)
  t666 = extract<63:56>(v4521)
  t667 = extract<55:48>(v4521)
  t668 = extract<47:40>(v4521)
  t669 = extract<39:32>(v4521)
  t670 = extract<31:24>(v4521)
  t671 = extract<23:16>(v4521)
  t672 = extract<15:8>(v4521)
  t673 = extract<31:0>(v2057)
  t674 = extract<63:56>(v4535)
  t675 = extract<55:48>(v4535)
  t676 = extract<47:40>(v4535)
  t677 = extract<39:32>(v4535)
  t678 = extract<63:56>(v4776)
  t679 = extract<55:48>(v4776)
  t680 = extract<47:40>(v4776)
  t681 = extract<39:32>(v4776)
  t682 = extract<31:24>(v4776)
  t683 = extract<23:16>(v4776)
  t684 = extract<15:8>(v4776)
  t685 = extract<63:56>(v5942)
  t686 = extract<55:48>(v5942)
  t687 = extract<47:40>(v5942)
  t688 = extract<39:32>(v5942)
  t689 = extract<31:24>(v5942)
  t690 = extract<23:16>(v5942)
  t691 = extract<15:8>(v5942)
  t692 = ((((v5988 == 0) ? 0x1 : 0x0) | 0x1) & 0xe3)
  t693 = zext<?>(v6044)
  t694 = extract<63:56>(v6048)
  t695 = extract<55:48>(v6048)
  t696 = extract<47:40>(v6048)
  t697 = extract<39:32>(v6048)
  t698 = extract<31:24>(v6045)
  t699 = extract<23:16>(v6045)
  t700 = extract<15:8>(v6045)
  t701 = extract<31:0>(v6077)
  t702 = (v6079 | extract<31:0>(v6082))
  t703 = extract<31:0>((v6077 + v6082))
  t704 = (v6092 - v6084)
  t705 = (v6139 & 0x7ffffff)
  t706 = (v6092 & 0x7ffffff)
  t707 = (v6099 & 0x7ffffff)
  t708 = extract<31:0>(v6170)
  t709 = (v6177 & 0x7ffffff)
  t710 = extract<31:0>((v6170 + v6192))
  t711 = (extract<31:0>(v6170) | extract<31:0>(v6192))
  t712 = (v6142 - v6150)
  t713 = (v6158 - v6150)
  t714 = (v6199 + extract<31:0>(v6225))
  t715 = (v6244 & 0x7ffffff)
  t716 = (v6244 - v6202)
  t717 = (v6263 - extract<31:0>(v6242))
  t718 = (0x7ffffff & v6272)
  t719 = extract<31:0>(v6303)
  t720 = (v6319 | extract<31:0>(v6312))
  t721 = (v6180 - v6255)
  t722 = (extract<31:0>(v6192) + extract<31:0>(v6225))
  t723 = (v6347 & 0x7ffffff)
  t724 = (extract<31:0>(v6370) & extract<31:0>(v6225))
  t725 = (v6372 | extract<31:0>(v6345))
  t726 = (v6281 - v6255)
  t727 = (v6202 + extract<31:0>(v6242))
  t728 = -(v6405)
  t729 = (v6414 & 0x7ffffff)
  t730 = (extract<31:0>(v6437) & extract<31:0>(v6242))
  t731 = (v6439 | extract<31:0>(v6403))
  t732 = (v6447 + v6322)
  t733 = (extract<31:0>(v6303) + extract<31:0>(v6312))
  t734 = (v6464 + v6380)
  t735 = (v6473 - v6455)
  t736 = extract<63:56>(v6518)
  t737 = extract<55:48>(v6518)
  t738 = extract<47:40>(v6518)
  t739 = extract<39:32>(v6518)
  t740 = extract<31:24>(v6518)
  t741 = extract<23:16>(v6518)
  t742 = extract<15:8>(v6518)
  t743 = extract<63:56>(v6507)
  t744 = extract<55:48>(v6507)
  t745 = extract<47:40>(v6507)
  t746 = extract<39:32>(v6507)
  t747 = extract<31:24>(v6507)
  t748 = extract<23:16>(v6507)
  t749 = extract<15:8>(v6507)
  t750 = extract<63:56>(v6809)
  t751 = extract<55:48>(v6809)
  t752 = extract<47:40>(v6809)
  t753 = extract<39:32>(v6809)
  t754 = extract<31:24>(v6809)
  t755 = extract<23:16>(v6809)
  t756 = extract<15:8>(v6809)
  t757 = extract<63:56>(v6129)
  t758 = extract<55:48>(v6129)
  t759 = extract<47:40>(v6129)
  t760 = extract<39:32>(v6129)
  t761 = extract<31:24>(v6129)
  t762 = extract<23:16>(v6129)
  t763 = extract<15:8>(v6129)
  t764 = extract<63:56>(v6944)
  t765 = extract<55:48>(v6944)
  t766 = extract<47:40>(v6944)
  t767 = extract<39:32>(v6944)
  t768 = extract<31:24>(v6944)
  t769 = extract<23:16>(v6944)
  t770 = extract<15:8>(v6944)
  t771 = extract<63:56>(v7127)
  t772 = extract<55:48>(v7127)
  t773 = extract<47:40>(v7127)
  t774 = extract<39:32>(v7127)
  t775 = extract<31:24>(v7127)
  t776 = extract<23:16>(v7127)
  t777 = extract<15:8>(v7127)
  t778 = extract<63:56>(v7381)
  t779 = extract<55:48>(v7381)
  t780 = extract<47:40>(v7381)
  t781 = extract<39:32>(v7381)
  t782 = extract<31:24>(v7381)
  t783 = extract<23:16>(v7381)
  t784 = extract<15:8>(v7381)
  t785 = extract<63:56>(v7469)
  t786 = extract<55:48>(v7469)
  t787 = extract<47:40>(v7469)
  t788 = extract<39:32>(v7469)
  t789 = extract<31:24>(v7469)
  t790 = extract<23:16>(v7469)
  t791 = extract<15:8>(v7469)
  t792 = extract<63:56>(v7963)
  t793 = extract<55:48>(v7963)
  t794 = extract<47:40>(v7963)
  t795 = extract<39:32>(v7963)
  t796 = extract<31:24>(v7963)
  t797 = extract<23:16>(v7963)
  t798 = extract<15:8>(v7963)
  t799 = extract<63:56>(v8117)
  t800 = extract<55:48>(v8117)
  t801 = extract<47:40>(v8117)
  t802 = extract<39:32>(v8117)
  t803 = extract<31:24>(v8117)
  t804 = extract<23:16>(v8117)
  t805 = extract<15:8>(v8117)
  t806 = extract<63:56>(v8226)
  t807 = extract<55:48>(v8226)
  t808 = extract<47:40>(v8226)
  t809 = extract<39:32>(v8226)
  t810 = extract<31:24>(v8226)
  t811 = extract<23:16>(v8226)
  t812 = extract<15:8>(v8226)
  t813 = extract<63:56>(v8326)
  t814 = extract<55:48>(v8326)
  t815 = extract<47:40>(v8326)
  t816 = extract<39:32>(v8326)
  t817 = extract<31:24>(v8326)
  t818 = extract<23:16>(v8326)
  t819 = extract<15:8>(v8326)
  t820 = extract<63:56>(v8507)
  t821 = extract<55:48>(v8507)
  t822 = extract<47:40>(v8507)
  t823 = extract<39:32>(v8507)
  t824 = extract<31:24>(v8507)
  t825 = extract<23:16>(v8507)
  t826 = extract<15:8>(v8507)
  t827 = extract<63:56>(v8742)
  t828 = extract<55:48>(v8742)
  t829 = extract<47:40>(v8742)
  t830 = extract<39:32>(v8742)
  t831 = extract<31:24>(v8742)
  t832 = extract<23:16>(v8742)
  t833 = extract<15:8>(v8742)
  t834 = extract<63:56>(v8904)
  t835 = extract<55:48>(v8904)
  t836 = extract<47:40>(v8904)
  t837 = extract<39:32>(v8904)
  t838 = extract<31:24>(v8904)
  t839 = extract<23:16>(v8904)
  t840 = extract<15:8>(v8904)
  t841 = extract<63:56>(v8908)
  t842 = extract<55:48>(v8908)
  t843 = extract<47:40>(v8908)
  t844 = extract<39:32>(v8908)
  t845 = extract<31:24>(v8908)
  t846 = extract<23:16>(v8908)
  t847 = extract<15:8>(v8908)
  t848 = extract<63:56>(v8928)
  t849 = extract<55:48>(v8928)
  t850 = extract<47:40>(v8928)
  t851 = extract<39:32>(v8928)
  t852 = extract<31:24>(v8928)
  t853 = extract<23:16>(v8928)
  t854 = extract<15:8>(v8928)
  t855 = extract<63:56>(v8924)
  t856 = extract<55:48>(v8924)
  t857 = extract<47:40>(v8924)
  t858 = extract<39:32>(v8924)
  t859 = extract<31:24>(v8924)
  t860 = extract<23:16>(v8924)
  t861 = extract<15:8>(v8924)
  t862 = extract<63:56>(v8882)
  t863 = extract<55:48>(v8882)
  t864 = extract<47:40>(v8882)
  t865 = extract<39:32>(v8882)
  t866 = extract<31:24>(v8882)
  t867 = extract<23:16>(v8882)
  t868 = extract<15:8>(v8882)
  t869 = extract<63:56>(v8938)
  t870 = extract<55:48>(v8938)
  t871 = extract<47:40>(v8938)
  t872 = extract<39:32>(v8938)
  t873 = extract<31:24>(v8938)
  t874 = extract<23:16>(v8938)
  t875 = extract<15:8>(v8938)
  t876 = extract<63:56>(v8916)
  t877 = extract<55:48>(v8916)
  t878 = extract<47:40>(v8916)
  t879 = extract<39:32>(v8916)
  t880 = extract<31:24>(v8916)
  t881 = extract<23:16>(v8916)
  t882 = extract<15:8>(v8916)
  t883 = extract<31:24>(v8898)
  t884 = extract<23:16>(v8898)
  t885 = extract<15:8>(v8898)
  t886 = extract<7:0>(v8898)
  t887 = extract<31:0>(v8898)
  t888 = extract<63:56>(v9128)
  t889 = extract<55:48>(v9128)
  t890 = extract<47:40>(v9128)
  t891 = extract<39:32>(v9128)
  t892 = extract<31:24>(v9128)
  t893 = extract<23:16>(v9128)
  t894 = extract<15:8>(v9128)
  t895 = (extract<31:0>(v9217) ^ 0x11230da8)
  t896 = extract<31:24>(v9221)
  t897 = extract<23:16>(v9221)
  t898 = extract<15:8>(v9221)
  t899 = extract<7:0>(v9221)
  t900 = (extract<31:0>(v9258) ^ 0x3e988efd)
  t901 = extract<31:24>(v9262)
  t902 = extract<23:16>(v9262)
  t903 = extract<15:8>(v9262)
  t904 = extract<7:0>(v9262)
  t905 = extract<63:56>(v9294)
  t906 = extract<55:48>(v9294)
  t907 = extract<47:40>(v9294)
  t908 = extract<39:32>(v9294)
  t909 = extract<31:24>(v9294)
  t910 = extract<23:16>(v9294)
  t911 = extract<15:8>(v9294)
  t912 = extract<63:56>(v9288)
  t913 = extract<55:48>(v9288)
  t914 = extract<47:40>(v9288)
  t915 = extract<39:32>(v9288)
  t916 = extract<31:24>(v9288)
  t917 = extract<23:16>(v9288)
  t918 = extract<15:8>(v9288)
  t919 = extract<63:56>(v9222)
  t920 = extract<55:48>(v9222)
  t921 = extract<47:40>(v9222)
  t922 = extract<39:32>(v9222)
  t923 = extract<63:56>(v8898)
  t924 = extract<55:48>(v8898)
  t925 = extract<47:40>(v8898)
  t926 = extract<39:32>(v8898)
  t927 = extract<63:56>(v9309)
  t928 = extract<55:48>(v9309)
  t929 = extract<47:40>(v9309)
  t930 = extract<39:32>(v9309)
  t931 = extract<31:24>(v9309)
  t932 = extract<23:16>(v9309)
  t933 = extract<15:8>(v9309)
  t934 = extract<63:56>(v9306)
  t935 = extract<55:48>(v9306)
  t936 = extract<47:40>(v9306)
  t937 = extract<39:32>(v9306)
  t938 = extract<31:24>(v9306)
  t939 = extract<23:16>(v9306)
  t940 = extract<15:8>(v9306)
  t941 = extract<63:56>(v9094)
  t942 = extract<55:48>(v9094)
  t943 = extract<47:40>(v9094)
  t944 = extract<39:32>(v9094)
  t945 = extract<31:24>(v9094)
  t946 = extract<23:16>(v9094)
  t947 = extract<15:8>(v9094)
  t948 = extract<63:56>(v9501)
  t949 = extract<55:48>(v9501)
  t950 = extract<47:40>(v9501)
  t951 = extract<39:32>(v9501)
  t952 = extract<31:24>(v9501)
  t953 = extract<23:16>(v9501)
  t954 = extract<15:8>(v9501)
  t955 = extract<63:56>(v9297)
  t956 = extract<55:48>(v9297)
  t957 = extract<47:40>(v9297)
  t958 = extract<39:32>(v9297)
  t959 = extract<31:24>(v9297)
  t960 = extract<23:16>(v9297)
  t961 = extract<15:8>(v9297)
  t962 = extract<63:56>(v9303)
  t963 = extract<55:48>(v9303)
  t964 = extract<47:40>(v9303)
  t965 = extract<39:32>(v9303)
  t966 = extract<31:24>(v9303)
  t967 = extract<23:16>(v9303)
  t968 = extract<15:8>(v9303)
  t969 = extract<63:56>(v9291)
  t970 = extract<55:48>(v9291)
  t971 = extract<47:40>(v9291)
  t972 = extract<39:32>(v9291)
  t973 = extract<31:24>(v9291)
  t974 = extract<23:16>(v9291)
  t975 = extract<15:8>(v9291)
  t976 = extract<63:56>(v10941)
  t977 = extract<55:48>(v10941)
  t978 = extract<47:40>(v10941)
  t979 = extract<39:32>(v10941)
  t980 = extract<31:24>(v10941)
  t981 = extract<23:16>(v10941)
  t982 = extract<15:8>(v10941)
  t983 = extract<63:56>(v10956)
  t984 = extract<55:48>(v10956)
  t985 = extract<47:40>(v10956)
  t986 = extract<39:32>(v10956)
  t987 = extract<31:24>(v10956)
  t988 = extract<23:16>(v10956)
  t989 = extract<15:8>(v10956)
  t990 = extract<63:56>(v10975)
  t991 = extract<55:48>(v10975)
  t992 = extract<47:40>(v10975)
  t993 = extract<39:32>(v10975)
  t994 = extract<31:24>(v10975)
  t995 = extract<23:16>(v10975)
  t996 = extract<15:8>(v10975)
  t997 = (v11078 - 0x1)
  t998 = (0xffffffff + zext<?>(v11104))
  t999 = (v11110 - extract<31:0>(v10975))
  t1000 = (v11128 - v11078)
  t1001 = (v11119 + zext<?>(v11137))
  t1002 = extract<63:56>(v11159)
  t1003 = extract<55:48>(v11159)
  t1004 = extract<47:40>(v11159)
  t1005 = extract<39:32>(v11159)
  t1006 = extract<31:24>(v11159)
  t1007 = extract<23:16>(v11159)
  t1008 = extract<15:8>(v11159)
  t1009 = (extract<31:0>(v11275) ^ extract<31:0>(v11226))
  t1010 = (v11288 ^ 0xc62b472a)
  t1011 = extract<31:0>((0xfffffffff04922e3 + v11376))
  t1012 = (v11383 >> 0x1a)
  t1013 = extract<31:0>(v11281)
  t1014 = (v11375 + 0xf04922e3)
  t1015 = extract<31:0>(v11439)
  t1016 = (v11383 >> 0xd)
  t1017 = (v11474 & 0x1fff)
  t1018 = (v11383 & 0x1fff)
  t1019 = (v11421 & 0x1fff)
  t1020 = (extract<15:0>(v11501) - extract<15:0>(v11509))
  t1021 = extract<31:0>(v11532)
  t1022 = (v11474 + v11534)
  t1023 = (v11543 & 0x1fff)
  t1024 = (extract<15:0>(v11486) - extract<15:0>(v11554))
  t1025 = (v11534 & 0x1fff)
  t1026 = extract<31:0>(v11595)
  t1027 = extract<31:0>(v11620)
  t1028 = extract<31:0>((v11620 + v11464))
  t1029 = (((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) & 0x1f) - (((extract<7:0>(v11281) ^ 0xc7) + 0x9c) & 0x1f))
  t1030 = extract<31:0>(v11687)
  t1031 = ((extract<7:0>((v11620 + v11464)) & 0x1f) - ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) & 0x1f))
  t1032 = ((extract<7:0>((v11620 + v11464)) & 0x1f) - ((extract<7:0>((v11620 + v11464)) - ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) | ((extract<7:0>(v11281) ^ 0xd8) + 0xa9))) & 0x1f))
  t1033 = (v11543 << 0xd)
  t1034 = (v11758 | v11509)
  t1035 = ((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388))
  t1036 = zext<?>(v11774)
  t1037 = (v11775 << 0x1a)
  t1038 = (v11766 & 0x3ffffff)
  t1039 = (v11788 | v11778)
  t1040 = extract<63:56>(v11797)
  t1041 = extract<55:48>(v11797)
  t1042 = extract<47:40>(v11797)
  t1043 = extract<39:32>(v11797)
  t1044 = extract<31:24>(v11796)
  t1045 = extract<23:16>(v11796)
  t1046 = extract<15:8>(v11796)
  t1047 = (v11796 >> (zext<32>((((((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) + (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11707)) - ((((((extract<7:0>(v11281) ^ 0xc7) + 0x9c) >> 0x5) + zext<?>(v11681)) | (((extract<7:0>(v11281) ^ 0xd8) + 0xa9) >> 0x5)) + zext<?>(v11730))) << 0x5) | ((extract<7:0>((v11620 + v11464)) - ((((((((((~(v11526) & ~(v11530)) == 1) ? 0x1 : 0x0) & ((v11577 == 1) ? 0x1 : 0x0)) | (((~(v11564) & ~(v11568)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11388)) & 0x3c) >> 0x2) + ((extract<7:0>(v11281) ^ 0xc7) + 0x9c)) | ((extract<7:0>(v11281) ^ 0xd8) + 0xa9))) & 0x1f))) & 0x1f))
  t1048 = extract<63:56>(v11816)
  t1049 = extract<55:48>(v11816)
  t1050 = extract<47:40>(v11816)
  t1051 = extract<39:32>(v11816)
  t1052 = extract<31:24>(v11815)
  t1053 = extract<23:16>(v11815)
  t1054 = extract<15:8>(v11815)
  t1055 = extract<63:56>(v11840)
  t1056 = extract<55:48>(v11840)
  t1057 = extract<47:40>(v11840)
  t1058 = extract<39:32>(v11840)
  t1059 = extract<31:24>(v11840)
  t1060 = extract<23:16>(v11840)
  t1061 = extract<15:8>(v11840)
  t1062 = extract<63:56>(v11915)
  t1063 = extract<55:48>(v11915)
  t1064 = extract<47:40>(v11915)
  t1065 = extract<39:32>(v11915)
  t1066 = extract<31:24>(v11915)
  t1067 = extract<23:16>(v11915)
  t1068 = extract<15:8>(v11915)
  t1069 = extract<63:56>(v11928)
  t1070 = extract<55:48>(v11928)
  t1071 = extract<47:40>(v11928)
  t1072 = extract<39:32>(v11928)
  t1073 = extract<31:24>(v11928)
  t1074 = extract<23:16>(v11928)
  t1075 = extract<15:8>(v11928)
  t1076 = extract<63:56>(v11954)
  t1077 = extract<55:48>(v11954)
  t1078 = extract<47:40>(v11954)
  t1079 = extract<39:32>(v11954)
  t1080 = extract<63:56>(v11967)
  t1081 = extract<55:48>(v11967)
  t1082 = extract<47:40>(v11967)
  t1083 = extract<39:32>(v11967)
  t1084 = extract<31:24>(v11967)
  t1085 = extract<23:16>(v11967)
  t1086 = extract<15:8>(v11967)
  t1087 = extract<63:56>(v11980)
  t1088 = extract<55:48>(v11980)
  t1089 = extract<47:40>(v11980)
  t1090 = extract<39:32>(v11980)
  t1091 = extract<31:24>(v11980)
  t1092 = extract<23:16>(v11980)
  t1093 = extract<15:8>(v11980)
  t1094 = extract<63:56>(v12006)
  t1095 = extract<55:48>(v12006)
  t1096 = extract<47:40>(v12006)
  t1097 = extract<39:32>(v12006)
  t1098 = extract<31:24>(v12006)
  t1099 = extract<23:16>(v12006)
  t1100 = extract<15:8>(v12006)
  t1101 = extract<63:56>(v12019)
  t1102 = extract<55:48>(v12019)
  t1103 = extract<47:40>(v12019)
  t1104 = extract<39:32>(v12019)
  t1105 = extract<31:24>(v12019)
  t1106 = extract<23:16>(v12019)
  t1107 = extract<15:8>(v12019)
  t1108 = extract<63:56>(v12032)
  t1109 = extract<55:48>(v12032)
  t1110 = extract<47:40>(v12032)
  t1111 = extract<39:32>(v12032)
  t1112 = extract<31:24>(v12032)
  t1113 = extract<23:16>(v12032)
  t1114 = extract<15:8>(v12032)
  t1115 = extract<63:56>(v12045)
  t1116 = extract<55:48>(v12045)
  t1117 = extract<47:40>(v12045)
  t1118 = extract<39:32>(v12045)
  t1119 = extract<31:24>(v12045)
  t1120 = extract<23:16>(v12045)
  t1121 = extract<15:8>(v12045)
  t1122 = extract<63:56>(v19897)
  t1123 = extract<55:48>(v19897)
  t1124 = extract<47:40>(v19897)
  t1125 = extract<39:32>(v19897)
  t1126 = extract<31:24>(v19897)
  t1127 = extract<23:16>(v19897)
  t1128 = extract<15:8>(v19897)
  t1129 = (v19919 - v19897)
  t1130 = ((extract<31:0>(v19928) + extract<31:0>(v10975)) + zext<?>(v19937))
  t1131 = (v23410 - v23417)
  t1132 = (v23520 - v23527)
  t1133 = extract<31:0>(v23564)
  t1134 = extract<31:0>(v23456)
  t1135 = (v23644 - v23651)
  t1136 = extract<31:0>(v23688)
  t1137 = extract<63:56>(v23706)
  t1138 = extract<55:48>(v23706)
  t1139 = extract<47:40>(v23706)
  t1140 = extract<39:32>(v23706)
  t1141 = extract<31:24>(v23706)
  t1142 = extract<23:16>(v23706)
  t1143 = extract<15:8>(v23706)
  t1144 = extract<63:56>(v23923)
  t1145 = extract<55:48>(v23923)
  t1146 = extract<47:40>(v23923)
  t1147 = extract<39:32>(v23923)
  t1148 = extract<31:24>(v23923)
  t1149 = extract<23:16>(v23923)
  t1150 = extract<15:8>(v23923)
  t1151 = extract<31:0>(v24115)
  t1152 = extract<63:56>(v24194)
  t1153 = extract<55:48>(v24194)
  t1154 = extract<47:40>(v24194)
  t1155 = extract<39:32>(v24194)
  t1156 = extract<31:24>(v24194)
  t1157 = extract<23:16>(v24194)
  t1158 = extract<15:8>(v24194)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18158bc74: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c1cb37: mov rbp, rsp
    rbp = v2770;

    // 0x180c1cb41: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c1cb49: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180c1cb51: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180c1cbaa: mov r9, rsi
    r9 = v2794;

    // 0x180c1cbad: xor r9, rdi
    r9 = t1;

    // 0x180c1cbb0: imul r9, rdi
    r9 = t2;

    // 0x180c1cbb4: mov rcx, r9
    rcx = v2891;

    // 0x180c1cbb7: shr rcx, 0x3c
    rcx = t3;

    // 0x180c1cbbb: mov r8, r9
    r8 = v2891;

    // 0x180c1cbbe: shr r8, 0x20
    r8 = t4;

    // 0x180c1cbc2: shr r8, cl
    r8 = t5;

    // 0x180c1cbc5: xor r8, r9
    r8 = t6;

    // 0x180c1cbd2: mov r11, rsi
    r11 = v2794;

    // 0x180c1cbd5: xor r11, r10
    r11 = t7;

    // 0x180c1cbd8: imul r11, r10
    r11 = t8;

    // 0x180c1cbdc: mov rcx, r11
    rcx = v2938;

    // 0x180c1cbdf: shr rcx, 0x3c
    rcx = t9;

    // 0x180c1cbe3: mov r9, r11
    r9 = v2938;

    // 0x180c1cbe6: shr r9, 0x20
    r9 = t10;

    // 0x180c1cbea: shr r9, cl
    r9 = t11;

    // 0x180c1cbed: imul r8, rdi
    r8 = t12;

    // 0x180c1cbf1: xor r9, r11
    r9 = t13;

    // 0x180c1cbf4: imul r9, r10
    r9 = t14;

    // 0x180c1cbf8: xor r9, r8
    r9 = t15;

    // 0x180c1cc05: mov r11, rsi
    r11 = v2794;

    // 0x180c1cc08: xor r11, r10
    r11 = t16;

    // 0x180c1cc0b: imul r11, r10
    r11 = t17;

    // 0x180c1cc0f: mov rcx, r11
    rcx = v3000;

    // 0x180c1cc12: shr rcx, 0x3c
    rcx = t18;

    // 0x180c1cc16: mov rdi, r11
    rdi = v3000;

    // 0x180c1cc19: shr rdi, 0x20
    rdi = t19;

    // 0x180c1cc1d: shr rdi, cl
    rdi = t20;

    // 0x180c1cc20: xor rdi, r11
    rdi = t21;

    // 0x180c1cc23: imul rdi, r10
    rdi = t22;

    // 0x180c1cc27: xor rdi, r8
    rdi = t23;

    // 0x180c1cc34: mov r11, rsi
    r11 = v2794;

    // 0x180c1cc37: mov r13, rsi
    r13 = v2794;

    // 0x180c1cc41: xor r11, r10
    r11 = t24;

    // 0x180c1cc44: imul r11, r10
    r11 = t25;

    // 0x180c1cc48: mov rcx, r11
    rcx = v3071;

    // 0x180c1cc4b: shr rcx, 0x3c
    rcx = t26;

    // 0x180c1cc4f: mov rbx, r11
    rbx = v3071;

    // 0x180c1cc52: shr rbx, 0x20
    rbx = t27;

    // 0x180c1cc56: shr rbx, cl
    rbx = t28;

    // 0x180c1cc59: xor rbx, r11
    rbx = t29;

    // 0x180c1cc5c: imul rbx, r10
    rbx = t30;

    // 0x180c1cc60: xor rbx, r8
    rbx = t31;

    // 0x180c1cc74: setne sil
    rsi = t32;

    // 0x180c1cc7f: sete al
    rax = t33;

    // 0x180c1cc82: mov r11, rax
    r11 = v3155;

    // 0x180c1cc91: xor rcx, rdi
    rcx = t34;

    // 0x180c1cc94: setne al
    rax = t35;

    // 0x180c1cca7: xor rdi, r9
    rdi = t36;

    // 0x180c1ccaa: setne al
    rax = t37;

    // 0x180c1ccb6: or rdi, rcx
    rdi = t38;

    // 0x180c1ccb9: sete bl
    rbx = t39;

    // 0x180c1ccbc: and r11d, ebx
    r11 = t40;

    // 0x180c1ccd8: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180c1cce7: shr rsi, cl
    rsi = t41;

    // 0x180c1ccf4: mov r10, r13
    r10 = v3051;

    // 0x180c1ccf7: xor r10, rdx
    r10 = t42;

    // 0x180c1ccfa: imul r10, rdx
    r10 = t43;

    // 0x180c1ccfe: mov rcx, r10
    rcx = v3306;

    // 0x180c1cd01: shr rcx, 0x3c
    rcx = t44;

    // 0x180c1cd05: mov rax, r10
    rax = v3306;

    // 0x180c1cd08: shr rax, 0x20
    rax = t45;

    // 0x180c1cd0c: shr rax, cl
    rax = t46;

    // 0x180c1cd1c: xor rax, r10
    rax = t47;

    // 0x180c1cd1f: imul rax, rdx
    rax = t48;

    // 0x180c1cd23: xor rax, r8
    rax = t49;

    // 0x180c1cd26: mov rdi, rax
    rdi = v3356;

    // 0x180c1cd58: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c1cd5d: add rax, rcx
    rax = t50;

    // 0x180c1cd68: mov rax, r11
    rax = v3234;

    // 0x180c1cd72: imul rax, rsi
    rax = t51;

    // 0x180c1cd87: imul rcx, rax
    rcx = t52;

    // 0x180c1cd8b: sub rcx, rsi
    rcx = t53;

    // 0x180c1cd95: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c1cd9a: add rax, rcx
    rax = t54;

    // 0x180c1cdaf: add rdx, rdi
    rdx = t55;

    // 0x180c1cdb2: imul rdx, r11
    rdx = t56;

    // 0x180c1cdd6: mov rax, r14
    rax = v2796;

    // 0x180c1cddc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180c1cdee: mov r8, rcx
    r8 = v3576;

    // 0x180c1cdf1: mov rsi, rcx
    rsi = v3576;

    // 0x180c1cdf4: xor r8, rdi
    r8 = t57;

    // 0x180c1cdf7: imul r8, rdi
    r8 = t58;

    // 0x180c1cdfb: mov rcx, r8
    rcx = v3591;

    // 0x180c1cdfe: shr rcx, 0x3c
    rcx = t59;

    // 0x180c1ce02: mov r11, r8
    r11 = v3591;

    // 0x180c1ce05: shr r11, 0x20
    r11 = t60;

    // 0x180c1ce09: shr r11, cl
    r11 = t61;

    // 0x180c1ce0c: xor r11, r8
    r11 = t62;

    // 0x180c1ce19: mov r14, rsi
    r14 = v3582;

    // 0x180c1ce1c: xor r14, r8
    r14 = t63;

    // 0x180c1ce1f: imul r14, r8
    r14 = t64;

    // 0x180c1ce23: mov rcx, r14
    rcx = v3638;

    // 0x180c1ce26: shr rcx, 0x3c
    rcx = t65;

    // 0x180c1ce2a: mov r10, r14
    r10 = v3638;

    // 0x180c1ce2d: shr r10, 0x20
    r10 = t66;

    // 0x180c1ce31: shr r10, cl
    r10 = t67;

    // 0x180c1ce34: imul r11, rdi
    r11 = t68;

    // 0x180c1ce38: xor r10, r14
    r10 = t69;

    // 0x180c1ce3b: imul r10, r8
    r10 = t70;

    // 0x180c1ce3f: xor r11, r10
    r11 = t71;

    // 0x180c1ce4c: mov r8, rsi
    r8 = v3582;

    // 0x180c1ce4f: xor r8, rdi
    r8 = t72;

    // 0x180c1ce52: imul r8, rdi
    r8 = t73;

    // 0x180c1ce56: mov rcx, r8
    rcx = v3700;

    // 0x180c1ce59: shr rcx, 0x3c
    rcx = t74;

    // 0x180c1ce5d: mov r14, r8
    r14 = v3700;

    // 0x180c1ce60: shr r14, 0x20
    r14 = t75;

    // 0x180c1ce64: shr r14, cl
    r14 = t76;

    // 0x180c1ce71: xor rcx, r11
    rcx = t77;

    // 0x180c1ce74: mov r9, rcx
    r9 = v3731;

    // 0x180c1ce7b: xor r14, r8
    r14 = t78;

    // 0x180c1ce7e: imul r14, rdi
    r14 = t79;

    // 0x180c1ce82: xor r14, r10
    r14 = t80;

    // 0x180c1ce8f: xor rdi, r14
    rdi = t81;

    // 0x180c1cea8: sub r11, rdx
    r11 = t82;

    // 0x180c1ceaf: mov rcx, r9
    rcx = v3738;

    // 0x180c1ceb2: or rcx, rdi
    rcx = t83;

    // 0x180c1ceb5: sete dil
    rdi = t84;

    // 0x180c1cec3: mov r14, rsi
    r14 = v3582;

    // 0x180c1cec6: mov r9, rsi
    r9 = v3582;

    // 0x180c1ced0: xor r14, r8
    r14 = t85;

    // 0x180c1ced3: imul r14, r8
    r14 = t86;

    // 0x180c1ced7: mov rcx, r14
    rcx = v3858;

    // 0x180c1ceda: shr rcx, 0x3c
    rcx = t87;

    // 0x180c1cede: mov rsi, r12
    rsi = v2673;

    // 0x180c1cee1: mov r12, r14
    r12 = v3858;

    // 0x180c1cee4: shr r12, 0x20
    r12 = t88;

    // 0x180c1cee8: shr r12, cl
    r12 = t89;

    // 0x180c1ceeb: xor r12, r14
    r12 = t90;

    // 0x180c1ceee: imul r12, r8
    r12 = t91;

    // 0x180c1cef5: xor r12, r10
    r12 = t92;

    // 0x180c1cf04: xor rdi, r12
    rdi = t93;

    // 0x180c1cf0b: sete cl
    rcx = t94;

    // 0x180c1cf0e: mov r14, rcx
    r14 = v3941;

    // 0x180c1cf1e: mov rbx, r9
    rbx = v3838;

    // 0x180c1cf21: xor rbx, r8
    rbx = t95;

    // 0x180c1cf24: imul rbx, r8
    rbx = t96;

    // 0x180c1cf28: mov rcx, rbx
    rcx = v3958;

    // 0x180c1cf2b: shr rcx, 0x3c
    rcx = t97;

    // 0x180c1cf2f: mov r9, rbx
    r9 = v3958;

    // 0x180c1cf32: shr r9, 0x20
    r9 = t98;

    // 0x180c1cf36: shr r9, cl
    r9 = t99;

    // 0x180c1cf43: xor r9, rbx
    r9 = t100;

    // 0x180c1cf46: imul r9, r8
    r9 = t101;

    // 0x180c1cf4a: xor r9, r10
    r9 = t102;

    // 0x180c1cf54: add r11, rdx
    r11 = v3537;

    // 0x180c1cf57: mov rcx, r9
    rcx = v4016;

    // 0x180c1cf5a: sub rcx, r11
    rcx = t103;

    // 0x180c1cf67: add r9, rcx
    r9 = t104;

    // 0x180c1cf7b: seta bl
    rbx = t105;

    // 0x180c1cf7e: add r9, r11
    r9 = v4034;

    // 0x180c1cf81: mov rdx, qword ptr [rsi + 0x170]
    rdx = v2411;

    // 0x180c1cf92: mov r11, rdx
    r11 = v4086;

    // 0x180c1cf95: xor r11, r8
    r11 = v4088;

    // 0x180c1cf9c: mov rcx, r11
    rcx = v4099;

    // 0x180c1cfa3: mov rdi, r11
    rdi = v4099;

    // 0x180c1cfb7: mov r12, rdx
    r12 = v4086;

    // 0x180c1cfba: xor r12, r14
    r12 = v4128;

    // 0x180c1cfc1: mov rcx, r12
    rcx = v4139;

    // 0x180c1cfc8: mov r10, r12
    r10 = v4139;

    // 0x180c1cffa: mov r11, rdx
    r11 = v4086;

    // 0x180c1cffd: xor r11, rdi
    r11 = v4206;

    // 0x180c1d004: mov rcx, r11
    rcx = v4217;

    // 0x180c1d00b: mov r14, r11
    r14 = v4217;

    // 0x180c1d02f: mov rdi, rax
    rdi = v3572;

    // 0x180c1d043: sub r14, r9
    r14 = t106;

    // 0x180c1d052: mov r15, r14
    r15 = v4318;

    // 0x180c1d066: mov r14, rdx
    r14 = v4086;

    // 0x180c1d070: xor r14, r11
    r14 = v4333;

    // 0x180c1d077: mov rcx, r14
    rcx = v4355;

    // 0x180c1d07e: mov r12, r14
    r12 = v4355;

    // 0x180c1d0a9: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x180c1d0b3: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x180c1d0be: mov rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x180c1d0c9: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180c1d0e5: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180c1d101: mov rax, qword ptr [rsi + 0x138]
    rax = v2053;

    // 0x180c1d10f: mov eax, dword ptr [rsi + 0x178]
    rax = t107;

    // 0x180c1d131: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2854;

    // 0x180c1d14b: mov r11, rcx
    r11 = v4575;

    // 0x180c1d15f: mov r8, rdx
    r8 = v4086;

    // 0x180c1d162: xor r8, rax
    r8 = v4595;

    // 0x180c1d169: mov rcx, r8
    rcx = v4606;

    // 0x180c1d170: mov rdx, r8
    rdx = v4606;

    // 0x180c1d18b: mov rax, rdx
    rax = v4646;

    // 0x180c1d18e: sub rax, r9
    rax = t108;

    // 0x180c1d195: sub rax, r15
    rax = v4666;

    // 0x180c1d1a2: add r8, rax
    r8 = t109;

    // 0x180c1d1af: mov rdx, qword ptr [rbp - 8]
    rdx = v2815;

    // 0x180c1d1b5: lea rcx, [r9 + r15]
    rcx = v4078;

    // 0x180c1d1b9: add rcx, r8
    rcx = v4729;

    // 0x180c1d1c6: sub r14, rcx
    r14 = t110;

    // 0x180c1d1d4: add rcx, r14
    rcx = v4731;

    // 0x180c1d1e1: sub rax, rcx
    rax = t111;

    // 0x180c1d1f2: mov r11, rsi
    r11 = v4567;

    // 0x180c1d1f5: xor r11, r8
    r11 = v4795;

    // 0x180c1d1fc: mov rcx, r11
    rcx = v4806;

    // 0x180c1d203: mov rax, r11
    rax = v4806;

    // 0x180c1d217: mov r12, rsi
    r12 = v4567;

    // 0x180c1d21a: xor r12, r15
    r12 = v4835;

    // 0x180c1d221: mov rcx, r12
    rcx = v4846;

    // 0x180c1d228: mov r13, r12
    r13 = v4846;

    // 0x180c1d25a: mov r15, rsi
    r15 = v4567;

    // 0x180c1d25d: xor r15, r11
    r15 = v4913;

    // 0x180c1d264: mov rcx, r15
    rcx = v4924;

    // 0x180c1d26b: mov r12, r15
    r12 = v4924;

    // 0x180c1d296: mov r12, rsi
    r12 = v4567;

    // 0x180c1d299: xor r12, r15
    r12 = v4980;

    // 0x180c1d2a0: mov rcx, r12
    rcx = v4991;

    // 0x180c1d2a7: mov r13, r12
    r13 = v4991;

    // 0x180c1d2de: mov rax, rsi
    rax = v4567;

    // 0x180c1d331: mov r8, rdx
    r8 = v5212;

    // 0x180c1d334: xor r8, rsi
    r8 = v5219;

    // 0x180c1d33b: mov rcx, r8
    rcx = v5230;

    // 0x180c1d342: mov r15, r8
    r15 = v5230;

    // 0x180c1d35d: mov r8, rdx
    r8 = v5212;

    // 0x180c1d360: xor r8, rsi
    r8 = v5270;

    // 0x180c1d367: mov rcx, r8
    rcx = v5281;

    // 0x180c1d36e: mov r11, r8
    r11 = v5281;

    // 0x180c1d399: mov r12, rdx
    r12 = v5212;

    // 0x180c1d39c: xor r12, r11
    r12 = v5337;

    // 0x180c1d3a3: mov rcx, r12
    rcx = v5348;

    // 0x180c1d3aa: mov r8, r12
    r8 = v5348;

    // 0x180c1d3c8: mov rax, rdx
    rax = v5212;

    // 0x180c1d3cb: xor rax, r11
    rax = v5395;

    // 0x180c1d3d2: mov rcx, rax
    rcx = v5406;

    // 0x180c1d3d9: mov r12, rax
    r12 = v5406;

    // 0x180c1d48d: mov rdx, qword ptr [rbp - 8]
    rdx = v5193;

    // 0x180c1d506: add r9, qword ptr [rbp - 0xa8]
    r9 = t112;

    // 0x180c1d50d: add r9, qword ptr [rbp - 0x40]
    r9 = v5883;

    // 0x180c1d511: add r9, qword ptr [rbp - 0x50]
    r9 = v5891;

    // 0x180c1d515: add r9, r14
    r9 = v5899;

    // 0x180c1d522: add rax, r9
    rax = t113;

    // 0x180c1d525: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4776;

    // 0x180c1d534: add rax, rsi
    rax = v5917;

    // 0x180c1d53b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3923;

    // 0x180c1d53f: or rcx, qword ptr [rbp - 0x60]
    rcx = t114;

    // 0x180c1d543: mov rax, qword ptr [rbp - 0x28]
    rax = v3572;

    // 0x180c1d54e: or rcx, qword ptr [rbp - 0x70]
    rcx = t115;

    // 0x180c1d552: setne cl
    rcx = t116;

    // 0x180c1d555: or cl, bl
    rcx = t117;

    // 0x180c1d557: and cl, al
    rcx = t118;

    // 0x180c1d559: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4575;

    // 0x180c1d560: or rsi, qword ptr [rbp - 0x18]
    rsi = v4749;

    // 0x180c1d568: or rsi, qword ptr [rbp - 0x30]
    rsi = v4305;

    // 0x180c1d570: movzx eax, cl
    rax = t119;

    // 0x180c1d573: or rax, rsi
    rax = v6046;

    // 0x180c1d57a: or r15, rax
    r15 = v6048;

    // 0x180c1d57d: imul r15, qword ptr [rbp - 0x68]
    r15 = t120;

    // 0x180c1d582: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2794;

    // 0x180c1d589: mov eax, esi
    rax = t121;

    // 0x180c1d58b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3275;

    // 0x180c1d592: or eax, ecx
    rax = t122;

    // 0x180c1d594: lea r9d, [rsi + rcx]
    r9 = t123;

    // 0x180c1d598: mov r8, rcx
    r8 = v6082;

    // 0x180c1d59b: mov edx, r9d
    rdx = t123;

    // 0x180c1d59e: sub r9d, eax
    r9 = t124;

    // 0x180c1d5b6: add r15, rax
    r15 = t125;

    // 0x180c1d5be: mov edi, esi
    rdi = t126;

    // 0x180c1d5c0: and edi, ebx
    rdi = t127;

    // 0x180c1d5c2: and edx, ebx
    rdx = t128;

    // 0x180c1d5c4: and r9d, ebx
    r9 = t129;

    // 0x180c1d5c7: mov rcx, rsi
    rcx = v6077;

    // 0x180c1d5ca: mov r10, rsi
    r10 = v6077;

    // 0x180c1d5cd: shr rcx, 0x1b
    rcx = t130;

    // 0x180c1d5d1: mov r11d, ecx
    r11 = t131;

    // 0x180c1d5d4: and r11d, ebx
    r11 = t132;

    // 0x180c1d5d7: mov r13, r8
    r13 = v6095;

    // 0x180c1d5da: mov rax, r8
    rax = v6095;

    // 0x180c1d5dd: shr r13, 0x1b
    r13 = t133;

    // 0x180c1d5e1: lea r8d, [rcx + r13]
    r8 = t134;

    // 0x180c1d5e5: or ecx, r13d
    rcx = t135;

    // 0x180c1d5ec: seta sil
    rsi = t136;

    // 0x180c1d5f6: seta r14b
    r14 = t137;

    // 0x180c1d5fa: add r8d, esi
    r8 = t138;

    // 0x180c1d5fd: mov edx, r8d
    rdx = t138;

    // 0x180c1d600: and edx, ebx
    rdx = t139;

    // 0x180c1d602: sub r8d, ecx
    r8 = t140;

    // 0x180c1d605: sub r8d, r14d
    r8 = t141;

    // 0x180c1d608: and ebx, r8d
    rbx = t142;

    // 0x180c1d60b: shl r8, 0x1b
    r8 = t143;

    // 0x180c1d60f: or r9, r8
    r9 = t144;

    // 0x180c1d612: shr r10, 0x36
    r10 = t145;

    // 0x180c1d616: mov rdi, rax
    rdi = v6190;

    // 0x180c1d619: shr rdi, 0x36
    rdi = t146;

    // 0x180c1d61d: mov r8d, r10d
    r8 = t147;

    // 0x180c1d620: or r8d, edi
    r8 = t148;

    // 0x180c1d628: seta al
    rax = t149;

    // 0x180c1d62b: add r13d, esi
    r13 = t150;

    // 0x180c1d638: sete r11b
    r11 = t151;

    // 0x180c1d63c: and r11d, esi
    r11 = t152;

    // 0x180c1d63f: or r11d, eax
    r11 = t153;

    // 0x180c1d646: seta al
    rax = t154;

    // 0x180c1d649: add ecx, r14d
    rcx = t155;

    // 0x180c1d64c: neg ecx
    rcx = t156;

    // 0x180c1d656: sete dl
    rdx = t157;

    // 0x180c1d659: and edx, r14d
    rdx = t158;

    // 0x180c1d65c: or edx, eax
    rdx = t159;

    // 0x180c1d65e: add edx, r8d
    rdx = t160;

    // 0x180c1d661: add r10d, edi
    r10 = t161;

    // 0x180c1d664: add r10d, r11d
    r10 = t162;

    // 0x180c1d667: sub r10d, edx
    r10 = t163;

    // 0x180c1d674: and rcx, r9
    rcx = t164;

    // 0x180c1d677: shl r10, 0x36
    r10 = t165;

    // 0x180c1d67b: or rcx, r10
    rcx = t166;

    // 0x180c1d67e: mov rdx, rcx
    rdx = v6507;

    // 0x180c1d681: mov r13, qword ptr [rbp - 0x10]
    r13 = v3234;

    // 0x180c1d685: imul rdx, r13
    rdx = t167;

    // 0x180c1d693: imul rax, rdx
    rax = t168;

    // 0x180c1d697: mov rsi, rdx
    rsi = v6518;

    // 0x180c1d69e: add rax, rcx
    rax = t169;

    // 0x180c1d6a1: mov rdi, rcx
    rdi = v6507;

    // 0x180c1d6a8: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3987;

    // 0x180c1d6af: or r10, qword ptr [rbp - 0x38]
    r10 = v3791;

    // 0x180c1d6bd: mov r8, qword ptr [rbp - 0x120]
    r8 = v4443;

    // 0x180c1d6c4: imul rdx, r8
    rdx = t170;

    // 0x180c1d6d2: imul rcx, rsi
    rcx = t171;

    // 0x180c1d6d6: sub rcx, rdi
    rcx = t172;

    // 0x180c1d6d9: add rdx, rcx
    rdx = t173;

    // 0x180c1d6e0: add rax, rdx
    rax = v6541;

    // 0x180c1d6e3: sub rcx, rdx
    rcx = v6585;

    // 0x180c1d6e6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4575;

    // 0x180c1d6ed: mov r14, qword ptr [rbp - 0x30]
    r14 = v4305;

    // 0x180c1d6f1: or rdx, r14
    rdx = v6623;

    // 0x180c1d6f4: mov rsi, r8
    rsi = v6573;

    // 0x180c1d6f7: add rsi, rcx
    rsi = t174;

    // 0x180c1d6fe: add rax, rsi
    rax = v6605;

    // 0x180c1d701: sub rcx, rsi
    rcx = v6613;

    // 0x180c1d709: mov rsi, qword ptr [rbp - 8]
    rsi = v5688;

    // 0x180c1d72a: mov rdi, rsi
    rdi = v6718;

    // 0x180c1d731: or r12, rdi
    r12 = v6673;

    // 0x180c1d734: mov r8, qword ptr [rbp - 0x118]
    r8 = v5478;

    // 0x180c1d75c: sete r9b
    r9 = t175;

    // 0x180c1d766: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3871;

    // 0x180c1d76d: mov r8, qword ptr [rbp - 0x40]
    r8 = v5942;

    // 0x180c1d778: mov r8, rsi
    r8 = v6807;

    // 0x180c1d7a1: or rdx, rsi
    rdx = v6871;

    // 0x180c1d7b2: add rsi, rcx
    rsi = t176;

    // 0x180c1d7b5: add rdx, rcx
    rdx = t177;

    // 0x180c1d7b8: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4749;

    // 0x180c1d7c0: add rax, rsi
    rax = v6646;

    // 0x180c1d7c3: sub rdx, rsi
    rdx = v6908;

    // 0x180c1d7c6: mov r15, qword ptr [rbp - 0xc0]
    r15 = v5876;

    // 0x180c1d7d1: add rdx, rax
    rdx = v6922;

    // 0x180c1d7d8: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3483;

    // 0x180c1d7df: mov r11, qword ptr [rbp - 0x128]
    r11 = v4469;

    // 0x180c1d7e6: lea rax, [rdi + r11]
    rax = t178;

    // 0x180c1d7ee: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4508;

    // 0x180c1d7f5: add rcx, rdi
    rcx = t179;

    // 0x180c1d7f8: sub rcx, rax
    rcx = v6975;

    // 0x180c1d7ff: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3504;

    // 0x180c1d803: sub rdx, rax
    rdx = v6995;

    // 0x180c1d806: sub rdx, rcx
    rdx = v6997;

    // 0x180c1d80e: mov rsi, rdx
    rsi = v7013;

    // 0x180c1d81b: imul rdx, qword ptr [rbp - 0x108]
    rdx = t180;

    // 0x180c1d823: add rdx, qword ptr [rbp - 0x100]
    rdx = t181;

    // 0x180c1d82a: add rdx, rax
    rdx = v7025;

    // 0x180c1d837: mov r9, qword ptr [rbp - 0x28]
    r9 = v3572;

    // 0x180c1d83e: add rdi, r12
    rdi = t182;

    // 0x180c1d845: sub rdi, rax
    rdi = v7052;

    // 0x180c1d848: add rdx, rcx
    rdx = v7033;

    // 0x180c1d84b: sub rdi, rcx
    rdi = v7071;

    // 0x180c1d84e: add rdx, rsi
    rdx = v7079;

    // 0x180c1d851: mov rax, rdi
    rax = v7087;

    // 0x180c1d854: sub rax, rsi
    rax = v7103;

    // 0x180c1d861: add rax, rcx
    rax = t183;

    // 0x180c1d868: add rax, rdx
    rax = v7095;

    // 0x180c1d86b: mov r9, r8
    r9 = v6833;

    // 0x180c1d872: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4535;

    // 0x180c1d879: imul r13, rdx
    r13 = t184;

    // 0x180c1d887: imul rax, r13
    rax = t185;

    // 0x180c1d895: imul rcx, r13
    rcx = t186;

    // 0x180c1d899: sub rcx, rdx
    rcx = t187;

    // 0x180c1d89c: add rax, rdx
    rax = t188;

    // 0x180c1d8a9: imul rdx, r11
    rdx = t189;

    // 0x180c1d8ad: lea rsi, [rcx + r11]
    rsi = t190;

    // 0x180c1d8b5: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2794;

    // 0x180c1d8bc: xor rdi, qword ptr [rbp - 0xf8]
    rdi = t191;

    // 0x180c1d8cd: imul r8, rdi
    r8 = t192;

    // 0x180c1d8d1: add rdi, rcx
    rdi = t193;

    // 0x180c1d8d4: sub rdi, rsi
    rdi = v7209;

    // 0x180c1d8d7: add r8, rcx
    r8 = t194;

    // 0x180c1d8da: sub r8, rsi
    r8 = v7225;

    // 0x180c1d8dd: add rdx, rcx
    rdx = t195;

    // 0x180c1d8e0: sub rdx, rsi
    rdx = v7241;

    // 0x180c1d8e3: add rcx, r12
    rcx = t196;

    // 0x180c1d8e6: sub rcx, rsi
    rcx = v7257;

    // 0x180c1d8e9: add rax, rsi
    rax = v7174;

    // 0x180c1d8f0: sub r8, rdi
    r8 = v7233;

    // 0x180c1d8f3: sub rdx, rdi
    rdx = v7249;

    // 0x180c1d8f6: sub rcx, rdi
    rcx = v7265;

    // 0x180c1d8f9: add rax, rdi
    rax = v7273;

    // 0x180c1d8fc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4575;

    // 0x180c1d907: sub rdx, r8
    rdx = v7293;

    // 0x180c1d90a: sub rcx, r8
    rcx = v7301;

    // 0x180c1d90d: add rax, r8
    rax = v7309;

    // 0x180c1d914: sub rcx, rdx
    rcx = v7331;

    // 0x180c1d917: add rax, rdx
    rax = v7339;

    // 0x180c1d924: add rcx, rdx
    rcx = t197;

    // 0x180c1d92b: add rax, rcx
    rax = v7359;

    // 0x180c1d935: mov rax, qword ptr [rbp - 0x160]
    rax = v3204;

    // 0x180c1d93c: or rax, qword ptr [rbp - 0x88]
    rax = t198;

    // 0x180c1d943: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3175;

    // 0x180c1d947: or rdx, rax
    rdx = t199;

    // 0x180c1d958: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4456;

    // 0x180c1d969: mov rax, qword ptr [rbp - 0x90]
    rax = v3356;

    // 0x180c1d970: sub rcx, rax
    rcx = t200;

    // 0x180c1d97d: add r8, rcx
    r8 = t201;

    // 0x180c1d984: add r8, rax
    r8 = v7445;

    // 0x180c1d98b: mov rax, qword ptr [rbp - 0x148]
    rax = v4646;

    // 0x180c1d992: sub rax, r8
    rax = t202;

    // 0x180c1d99f: add rcx, rax
    rcx = t203;

    // 0x180c1d9a2: mov r8, rcx
    r8 = v7500;

    // 0x180c1d9af: mov r11, qword ptr [rbp - 0x10]
    r11 = v3234;

    // 0x180c1d9b3: imul r13, r11
    r13 = t204;

    // 0x180c1d9b7: mov rax, qword ptr [rbp - 0x38]
    rax = v3791;

    // 0x180c1d9bb: mov rsi, r14
    rsi = v6623;

    // 0x180c1d9be: or rax, r14
    rax = v6623;

    // 0x180c1d9c1: mov r15, r11
    r15 = v7512;

    // 0x180c1d9c4: mov r12, qword ptr [rbp - 0xe0]
    r12 = v4086;

    // 0x180c1d9f2: add r14, r9
    r14 = v7556;

    // 0x180c1d9fd: sub r9, r14
    r9 = v7556;

    // 0x180c1da00: mov rcx, r9
    rcx = v7583;

    // 0x180c1da07: mov r15, rcx
    r15 = v7593;

    // 0x180c1da18: add rcx, r13
    rcx = t205;

    // 0x180c1da23: sub r13, rcx
    r13 = v7514;

    // 0x180c1da30: add rcx, r13
    rcx = t206;

    // 0x180c1da49: add r10, r9
    r10 = v7583;

    // 0x180c1da4c: sub r10, r15
    r10 = v7674;

    // 0x180c1da4f: mov r15, rdi
    r15 = v7317;

    // 0x180c1da68: imul r11, rsi
    r11 = t207;

    // 0x180c1da6c: sub r13, rcx
    r13 = v7635;

    // 0x180c1da6f: add rsi, r13
    rsi = t208;

    // 0x180c1da7d: or r15, qword ptr [rbp - 0xb0]
    r15 = v3987;

    // 0x180c1da84: or r15, rax
    r15 = v7522;

    // 0x180c1da96: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4482;

    // 0x180c1daa1: mov rax, rdx
    rax = v7411;

    // 0x180c1daa4: or rax, r15
    rax = v7772;

    // 0x180c1dabd: add rdx, rcx
    rdx = v7768;

    // 0x180c1dac8: add rax, rdi
    rax = v7801;

    // 0x180c1dad5: mov r8, qword ptr [rbp - 0x138]
    r8 = v5212;

    // 0x180c1dae0: add rcx, rax
    rcx = v7809;

    // 0x180c1dae7: add rdx, rcx
    rdx = v7833;

    // 0x180c1daea: add rax, r8
    rax = v7819;

    // 0x180c1daed: sub rax, rcx
    rax = v7845;

    // 0x180c1daf0: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5876;

    // 0x180c1dafb: add rax, rdx
    rax = v7837;

    // 0x180c1dafe: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3871;

    // 0x180c1db16: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3462;

    // 0x180c1db1d: imul rax, rsi
    rax = t209;

    // 0x180c1db21: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3288;

    // 0x180c1db28: add rax, rcx
    rax = t210;

    // 0x180c1db2b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3275;

    // 0x180c1db32: sub rdx, rcx
    rdx = t211;

    // 0x180c1db3f: imul rcx, rsi
    rcx = t212;

    // 0x180c1db43: add rcx, rdx
    rcx = t213;

    // 0x180c1db46: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6026;

    // 0x180c1db4a: or rdx, qword ptr [rbp - 0x48]
    rdx = v6564;

    // 0x180c1db4e: or rdx, r12
    rdx = v7861;

    // 0x180c1db55: mov rsi, r12
    rsi = v7861;

    // 0x180c1db5c: add rcx, rax
    rcx = v7898;

    // 0x180c1db66: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4495;

    // 0x180c1db6d: mov rax, qword ptr [rbp - 0x168]
    rax = v4521;

    // 0x180c1db74: sub rdx, rax
    rdx = t214;

    // 0x180c1db7b: add rdx, rax
    rdx = v7984;

    // 0x180c1db9c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5662;

    // 0x180c1dba3: imul r8, rcx
    r8 = v8025;

    // 0x180c1dbab: mov r15, r8
    r15 = v8035;

    // 0x180c1dbbc: sub r8, rdx
    r8 = t215;

    // 0x180c1dbc9: add rcx, r8
    rcx = t216;

    // 0x180c1dbcc: sub rax, rdx
    rax = t217;

    // 0x180c1dbcf: add rax, r15
    rax = t218;

    // 0x180c1dbd6: add rdx, rcx
    rdx = v7998;

    // 0x180c1dbd9: sub rax, rcx
    rax = v8075;

    // 0x180c1dbe6: add rcx, rax
    rcx = t219;

    // 0x180c1dbed: add rcx, rdx
    rcx = v8087;

    // 0x180c1dbf7: mov r12, rdi
    r12 = v7875;

    // 0x180c1dbfa: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3398;

    // 0x180c1dc01: add rdx, qword ptr [rbp - 0xf8]
    rdx = t220;

    // 0x180c1dc08: imul rdx, qword ptr [rbp - 0x70]
    rdx = t221;

    // 0x180c1dc17: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4086;

    // 0x180c1dc22: add r15, r9
    r15 = v7583;

    // 0x180c1dc25: sub r9, r8
    r9 = v7583;

    // 0x180c1dc28: mov rax, qword ptr [rbp - 0x78]
    rax = v7045;

    // 0x180c1dc2c: add r9, rax
    r9 = v8176;

    // 0x180c1dc36: sub rax, rdx
    rax = t222;

    // 0x180c1dc43: add rcx, rax
    rcx = t223;

    // 0x180c1dc46: add rdx, qword ptr [rbp - 0x68]
    rdx = t224;

    // 0x180c1dc4e: mov rdi, rsi
    rdi = v7957;

    // 0x180c1dc51: add rdx, rcx
    rdx = v8212;

    // 0x180c1dc5c: mov rax, qword ptr [rbp - 0xe8]
    rax = v4508;

    // 0x180c1dc63: sub rax, r8
    rax = v8245;

    // 0x180c1dc66: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7939;

    // 0x180c1dc6e: add rax, r8
    rax = v8154;

    // 0x180c1dc83: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6518;

    // 0x180c1dc87: imul rax, rsi
    rax = t225;

    // 0x180c1dc8b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6507;

    // 0x180c1dc8f: add rax, rcx
    rax = t226;

    // 0x180c1dc92: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x180c1dc99: sub rdx, rcx
    rdx = t227;

    // 0x180c1dca6: imul rcx, rsi
    rcx = t228;

    // 0x180c1dcaa: add rcx, rdx
    rcx = t229;

    // 0x180c1dcb1: add rcx, rax
    rcx = v8290;

    // 0x180c1dcce: add rax, r8
    rax = v8154;

    // 0x180c1dcd1: add rax, r14
    rax = v7579;

    // 0x180c1dcd4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7593;

    // 0x180c1dcd8: add rax, rcx
    rax = v8367;

    // 0x180c1dcdb: sub r15, rcx
    r15 = v8160;

    // 0x180c1dcde: sub r9, rcx
    r9 = v8178;

    // 0x180c1dce1: add rax, r10
    rax = v7692;

    // 0x180c1dce4: sub r15, r10
    r15 = v8377;

    // 0x180c1dce7: sub r9, r10
    r9 = v8385;

    // 0x180c1dcea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4749;

    // 0x180c1dcf2: add rax, r15
    rax = v8419;

    // 0x180c1dcf5: sub r9, r15
    r9 = v8409;

    // 0x180c1dd09: mov r10, rdi
    r10 = v8224;

    // 0x180c1dd0c: add r9, rax
    r9 = v8423;

    // 0x180c1dd17: mov rbx, qword ptr [rbp - 8]
    rbx = v7469;

    // 0x180c1dd1b: mov r8, qword ptr [rbp - 0x10]
    r8 = v7696;

    // 0x180c1dd29: sub rax, rbx
    rax = t230;

    // 0x180c1dd2c: sub rax, r8
    rax = v8480;

    // 0x180c1dd3d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4430;

    // 0x180c1dd44: add rbx, rdi
    rbx = t231;

    // 0x180c1dd4b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4456;

    // 0x180c1dd55: add r11, rdx
    r11 = t232;

    // 0x180c1dd58: sub rdx, rbx
    rdx = t233;

    // 0x180c1dd5b: add rdx, rcx
    rdx = t234;

    // 0x180c1dd5e: mov r9, rsi
    r9 = v8417;

    // 0x180c1dd65: sub rdx, r8
    rdx = v8552;

    // 0x180c1dd68: sub rdx, rax
    rdx = v8566;

    // 0x180c1dd75: add rsi, rdx
    rsi = t235;

    // 0x180c1dd82: add r8, qword ptr [rbp - 0x180]
    r8 = t236;

    // 0x180c1dd91: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7733;

    // 0x180c1dd98: sub r13, rbx
    r13 = v7717;

    // 0x180c1dda5: add rcx, r13
    rcx = t237;

    // 0x180c1ddac: mov r15, r9
    r15 = v8560;

    // 0x180c1ddaf: sub r13, rcx
    r13 = v8608;

    // 0x180c1ddbc: add rdx, r13
    rdx = t238;

    // 0x180c1ddca: sub r9, r8
    r9 = v8654;

    // 0x180c1ddd5: or r10, r15
    r10 = v8630;

    // 0x180c1ddd8: mov r15, qword ptr [rbp - 0x178]
    r15 = v4548;

    // 0x180c1dddf: mov r14, qword ptr [rbp - 0x150]
    r14 = v4567;

    // 0x180c1dde6: sub r14, r15
    r14 = v8681;

    // 0x180c1dded: add r10, r15
    r10 = v8679;

    // 0x180c1ddf8: mov r10, qword ptr [rbp - 8]
    r10 = v8507;

    // 0x180c1ddfc: add r10, qword ptr [rbp - 0x10]
    r10 = v8714;

    // 0x180c1de00: add r10, rax
    r10 = v8716;

    // 0x180c1de0d: add rax, r10
    rax = t239;

    // 0x180c1de10: add rax, rsi
    rax = v8734;

    // 0x180c1de1b: add rdi, r8
    rdi = v8528;

    // 0x180c1de2b: add rax, r9
    rax = v8771;

    // 0x180c1de36: add r11, qword ptr [rbp - 0x38]
    r11 = v8536;

    // 0x180c1de3a: add r11, qword ptr [rbp - 0x30]
    r11 = v8798;

    // 0x180c1de3e: add r11, rbx
    r11 = v8806;

    // 0x180c1de41: add r11, rcx
    r11 = v8814;

    // 0x180c1de44: add r11, rdx
    r11 = v8822;

    // 0x180c1de47: add r11, qword ptr [rbp - 0x40]
    r11 = t240;

    // 0x180c1de55: add rax, r11
    rax = t241;

    // 0x180c1de5f: pop rbp
    rbp = v2057;

    // 0x1803b7cc7: mov rsp, r12
    rsp = v8136;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6129;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6944;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7127;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7381;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v7867;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7963;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8117;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8226;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8261;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8326;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8455;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8695;

    // 0x180037f13: mov rsi, r9
    rsi = v8910;

    // 0x180037f16: mov rax, rcx
    rax = v8896;

    // 0x180037f23: mov rbx, rsi
    rbx = v9064;

    // 0x180037f26: imul rbx, rcx
    rbx = t242;

    // 0x180037f2a: mov r9, rbx
    r9 = v9072;

    // 0x180037f2d: shr r9, 0x20
    r9 = t243;

    // 0x180037f31: mov rcx, rbx
    rcx = v9072;

    // 0x180037f34: shr rcx, 0x3c
    rcx = t244;

    // 0x180037f38: shr r9, cl
    r9 = t245;

    // 0x180037f3b: xor rbx, r9
    rbx = t246;

    // 0x180037f48: imul rbx, rcx
    rbx = t247;

    // 0x180037f4c: xor rbx, rsi
    rbx = t248;

    // 0x180037f4f: shl rax, 0x2d
    rax = t249;

    // 0x180037f53: or r8, rax
    r8 = t250;

    // 0x180037f60: mov rdi, rsi
    rdi = v9064;

    // 0x180037f63: imul rdi, rax
    rdi = t251;

    // 0x180037f67: mov rax, rdi
    rax = v9139;

    // 0x180037f6a: shr rax, 0x20
    rax = t252;

    // 0x180037f6e: mov rcx, rdi
    rcx = v9139;

    // 0x180037f71: shr rcx, 0x3c
    rcx = t253;

    // 0x180037f75: shr rax, cl
    rax = t254;

    // 0x180037f78: xor rdi, rax
    rdi = t255;

    // 0x180037f85: imul rdi, rax
    rdi = t256;

    // 0x180037f89: xor rdi, rsi
    rdi = t257;

    // 0x180037faa: mov rcx, rdi
    rcx = v9181;

    // 0x180037fad: imul rcx, rax
    rcx = t258;

    // 0x180037fb1: xor ecx, 0x11230da8
    rcx = t259;

    // 0x180037fe6: imul rdi, rax
    rdi = t260;

    // 0x180037fea: xor edi, 0x3e988efd
    rdi = t261;

    // 0x180038612: pop rbx
    rbx = v8916;

    // 0x180038613: pop rbp
    rbp = v8938;

    // 0x180038614: pop rdi
    rdi = v8882;

    // 0x180038615: pop rsi
    rsi = v8924;

    // 0x180038616: pop r12
    r12 = v8918;

    // 0x180038618: pop r13
    r13 = v8928;

    // 0x18003861a: pop r14
    r14 = v8908;

    // 0x18003861c: pop r15
    r15 = v8904;

    // 0x180390143: pop rax
    rax = v9278;

    // 0x18039025e: pop rbx
    rbx = v9288;

    // 0x18039025f: pop rax
    rax = v9377;

    // 0x1803901b4: pop rax
    rax = v9504;

    // 0x1801c24c7: mov rax, qword ptr [r12]
    rax = v9931;

    // 0x180808454: mov rbp, rsp
    rbp = v10024;

    // 0x180808457: sub rsp, 0x4a0
    rsp = 0x7fff001fe990;

    // 0x18080845e: mov r14, qword ptr [r12 + 0xf8]
    r14 = v9300;

    // 0x180808466: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9665;

    // 0x18080846e: mov r13, qword ptr [r12 + 0x198]
    r13 = v9985;

    // 0x180808491: sub rdx, r14
    rdx = v10072;

    // 0x1808084ac: mov rdi, rcx
    rdi = v10048;

    // 0x1808084af: mov rax, rcx
    rax = v10048;

    // 0x1808084b2: xor rdi, r9
    rdi = v10094;

    // 0x1808084b9: mov rcx, rdi
    rcx = v10107;

    // 0x1808084c0: mov r8, rdi
    r8 = v10107;

    // 0x1808084c7: shr r8, cl
    r8 = v10122;

    // 0x1808084d7: mov r11, rax
    r11 = v10098;

    // 0x1808084da: mov rsi, rax
    rsi = v10098;

    // 0x1808084dd: xor r11, r10
    r11 = v10143;

    // 0x1808084e4: mov rcx, r11
    rcx = v10156;

    // 0x1808084eb: mov rdi, r11
    rdi = v10156;

    // 0x18080852f: mov r9, rsi
    r9 = v10147;

    // 0x180808539: xor r9, r8
    r9 = v10245;

    // 0x180808540: mov rcx, r9
    rcx = v10267;

    // 0x180808547: mov r10, r9
    r10 = v10267;

    // 0x18080856f: sete bl
    rbx = t262;

    // 0x18080857f: mov r9, rsi
    r9 = v10147;

    // 0x180808582: xor r9, r8
    r9 = v10340;

    // 0x180808589: mov rcx, r9
    rcx = v10351;

    // 0x180808590: mov r10, r9
    r10 = v10351;

    // 0x1808085a4: and bl, r11b
    rbx = t262;

    // 0x1808085ce: mov rax, r14
    rax = v10046;

    // 0x1808085d1: mov r10, r14
    r10 = v10046;

    // 0x1808085d4: xor r10, rdi
    r10 = v10441;

    // 0x1808085db: mov rcx, r10
    rcx = v10454;

    // 0x1808085e2: mov r9, r10
    r9 = v10454;

    // 0x1808085f6: xor r14, r11
    r14 = v10483;

    // 0x1808085fd: mov rcx, r14
    rcx = v10492;

    // 0x180808604: mov r8, r14
    r8 = v10492;

    // 0x18080864d: mov r10, rax
    r10 = v10443;

    // 0x180808650: xor r10, r9
    r10 = v10589;

    // 0x180808657: mov rcx, r10
    rcx = v10600;

    // 0x18080865e: mov r11, r10
    r11 = v10600;

    // 0x180808695: mov r10, rax
    r10 = v10443;

    // 0x18080869f: xor r10, r9
    r10 = v10667;

    // 0x1808086a6: mov rcx, r10
    rcx = v10689;

    // 0x1808086ad: mov r11, r10
    r11 = v10689;

    // 0x1808086f0: imul r15, rcx
    r15 = v10086;

    // 0x180808728: mov r13, rsi
    r13 = v10859;

    // 0x180808735: mov rcx, qword ptr [rbp - 8]
    rcx = v10054;

    // 0x18080873f: add rcx, rax
    rcx = v10873;

    // 0x180808750: add rcx, rdx
    rcx = v10899;

    // 0x180808757: mov rax, qword ptr [r12 + 0x80]
    rax = v8898;

    // 0x180808770: imul rcx, rax
    rcx = t263;

    // 0x180808774: mov rax, rcx
    rax = v10956;

    // 0x180808777: mov r9, rcx
    r9 = v10956;

    // 0x180808781: shr rax, 0x23
    rax = t264;

    // 0x18080878c: mov r15, qword ptr [rbp - 0x228]
    r15 = v10147;

    // 0x18080879f: mov rcx, rdx
    rcx = v10995;

    // 0x1808087a5: mov r11, rcx
    r11 = v11003;

    // 0x1808087b4: mov rbx, rcx
    rbx = v11025;

    // 0x1808087be: mov rdi, qword ptr [r12 + 0x190]
    rdi = v8942;

    // 0x1808087df: mov rcx, r9
    rcx = v10962;

    // 0x1808087e2: neg rcx
    rcx = t265;

    // 0x1808087ef: and rcx, r10
    rcx = t266;

    // 0x1808087f2: mov rdi, r8
    rdi = v11062;

    // 0x1808087f5: sub rdi, r9
    rdi = t267;

    // 0x180808800: adc r8d, -1
    r8 = t268;

    // 0x180808804: sub r8d, eax
    r8 = t269;

    // 0x180808807: and rdi, r10
    rdi = t270;

    // 0x18080880d: adc r8d, 0
    r8 = t271;

    // 0x180808811: shl r8, 0x23
    r8 = t272;

    // 0x180808815: or r8, rdi
    r8 = t273;

    // 0x180808822: mov r9, r8
    r9 = v11159;

    // 0x180808825: mov r10, r8
    r10 = v11159;

    // 0x18080882f: xor r9, rdi
    r9 = t274;

    // 0x180808832: imul r9, rdi
    r9 = t275;

    // 0x180808836: mov rcx, r9
    rcx = v11190;

    // 0x180808839: shr rcx, 0x3c
    rcx = t276;

    // 0x18080883d: mov r8, r9
    r8 = v11190;

    // 0x180808840: shr r8, 0x20
    r8 = t277;

    // 0x180808844: shr r8, cl
    r8 = t278;

    // 0x180808847: xor r8, r9
    r8 = t279;

    // 0x18080884a: imul r8, rdi
    r8 = t280;

    // 0x180808858: xor r10, r9
    r10 = t281;

    // 0x18080885b: imul r10, r9
    r10 = t282;

    // 0x18080885f: mov rcx, r10
    rcx = v11239;

    // 0x180808862: shr rcx, 0x3c
    rcx = t283;

    // 0x180808866: mov rdi, r10
    rdi = v11239;

    // 0x180808869: shr rdi, 0x20
    rdi = t284;

    // 0x18080886d: shr rdi, cl
    rdi = t285;

    // 0x180808870: xor rdi, r10
    rdi = t286;

    // 0x180808873: imul rdi, r9
    rdi = t287;

    // 0x180808877: mov r9, rdi
    r9 = v11275;

    // 0x18080887a: xor r9, r8
    r9 = t288;

    // 0x18080887d: xor edi, r8d
    rdi = t289;

    // 0x18080888a: xor rcx, r9
    rcx = t290;

    // 0x180808897: add r10, rcx
    r10 = t291;

    // 0x18080889a: mov rcx, r10
    rcx = v11307;

    // 0x18080889d: and rcx, rsi
    rcx = t292;

    // 0x1808088a0: mov r8, r10
    r8 = v11307;

    // 0x1808088a3: shr r10, 0x11
    r10 = t293;

    // 0x1808088a7: and r10, rsi
    r10 = t294;

    // 0x1808088b2: add r10, r8
    r10 = v11344;

    // 0x1808088bd: add r10, rcx
    r10 = v11356;

    // 0x1808088c0: xor edi, 0xc62b472a
    rdi = t295;

    // 0x1808088c6: lea r11d, [rdi - 0xfb6dd1d]
    r11 = t296;

    // 0x1808088cd: mov ecx, r11d
    rcx = t296;

    // 0x1808088d0: shr ecx, 0x1a
    rcx = t297;

    // 0x1808088d3: mov r8, r10
    r8 = v11367;

    // 0x1808088da: add r8b, cl
    r8 = t298;

    // 0x1808088dd: mov ecx, r9d
    rcx = t299;

    // 0x1808088e0: mov edx, r9d
    rdx = t300;

    // 0x1808088e3: lea esi, [r10 + rdi]
    rsi = t295;

    // 0x1808088e7: add esi, 0xf04922e3
    rsi = t301;

    // 0x1808088f0: xor cl, 0xc7
    rcx = t302;

    // 0x1808088f3: add cl, 0x9c
    rcx = t303;

    // 0x1808088f6: mov ebx, ecx
    rbx = t304;

    // 0x1808088f8: and bl, 0x1f
    rbx = t305;

    // 0x1808088fb: xor dl, 0xd8
    rdx = t306;

    // 0x1808088fe: add dl, 0xa9
    rdx = t307;

    // 0x180808901: mov r14d, r11d
    r14 = t296;

    // 0x180808904: shr r14d, 0xd
    r14 = t308;

    // 0x18080890d: mov r10d, r14d
    r10 = t308;

    // 0x180808910: and r10d, eax
    r10 = t309;

    // 0x180808917: and r11d, eax
    r11 = t310;

    // 0x18080891a: and esi, eax
    rsi = t311;

    // 0x180808922: seta dil
    rdi = t312;

    // 0x180808926: add r9d, edi
    r9 = t313;

    // 0x180808929: add r14d, r9d
    r14 = t314;

    // 0x18080892c: mov r11d, r14d
    r11 = t314;

    // 0x18080892f: and r11d, eax
    r11 = t315;

    // 0x180808936: seta r10b
    r10 = t316;

    // 0x180808941: sete r9b
    r9 = t317;

    // 0x180808945: and dil, r9b
    rdi = t318;

    // 0x180808948: or dil, r10b
    rdi = t319;

    // 0x18080894b: add dil, r8b
    rdi = t320;

    // 0x18080894e: mov r9d, edi
    r9 = t321;

    // 0x180808951: and r9b, 0x3c
    r9 = t322;

    // 0x180808955: shr r9b, 2
    r9 = t323;

    // 0x180808959: add r9b, cl
    r9 = t324;

    // 0x18080895c: mov r10d, r9d
    r10 = t325;

    // 0x18080895f: lea r8d, [r9 + rdx]
    r8 = t326;

    // 0x180808963: or r9b, dl
    r9 = t327;

    // 0x180808966: mov r11d, r8d
    r11 = t326;

    // 0x180808969: sub r8b, r9b
    r8 = t328;

    // 0x18080896c: and r10b, 0x1f
    r10 = t329;

    // 0x180808970: and r11b, 0x1f
    r11 = t330;

    // 0x180808974: shr dl, 5
    rdx = t331;

    // 0x180808977: shr cl, 5
    rcx = t332;

    // 0x18080897d: adc cl, 0
    rcx = t333;

    // 0x180808980: mov ebx, ecx
    rbx = t334;

    // 0x180808982: or bl, dl
    rbx = t335;

    // 0x180808987: adc cl, dl
    rcx = t336;

    // 0x180808989: and r8b, 0x1f
    r8 = t337;

    // 0x180808990: sbb cl, bl
    rcx = t338;

    // 0x180808992: shl cl, 5
    rcx = t339;

    // 0x180808995: or cl, r8b
    rcx = t340;

    // 0x180808998: shl r14d, 0xd
    r14 = t341;

    // 0x18080899c: or r14d, esi
    r14 = t342;

    // 0x18080899f: movzx edx, dil
    rdx = t343;

    // 0x1808089a3: shl edx, 0x1a
    rdx = t344;

    // 0x1808089ab: and r14d, eax
    r14 = t345;

    // 0x1808089ae: or r14d, edx
    r14 = t346;

    // 0x1808089b8: shr r14d, cl
    r14 = t347;

    // 0x1808089cc: imul rax, r14
    rax = t348;

    // 0x1808089d0: add rax, qword ptr [r12 + 0x88]
    rax = v11836;

    // 0x1808089e9: mov rsi, r15
    rsi = v10993;

    // 0x180808a04: mov rsi, qword ptr [r12]
    rsi = v9964;

    // 0x180808a0f: mov rax, qword ptr [r12 + 8]
    rax = v9294;

    // 0x180808a1b: mov rax, qword ptr [r12 + 0x38]
    rax = v9128;

    // 0x180808a27: mov rsi, qword ptr [r12 + 0x50]
    rsi = v9488;

    // 0x180808a33: mov rax, qword ptr [r12 + 0x78]
    rax = v9222;

    // 0x180808a3f: mov rax, qword ptr [r12 + 0xa0]
    rax = v9309;

    // 0x180808a4e: mov rax, qword ptr [r12 + 0xb8]
    rax = v9306;

    // 0x180808a5d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v9652;

    // 0x180808a6c: mov rax, qword ptr [r12 + 0xc8]
    rax = v9094;

    // 0x180808a7b: mov rax, qword ptr [r12 + 0xf0]
    rax = v9501;

    // 0x180808a8a: mov rax, qword ptr [r12 + 0x120]
    rax = v9297;

    // 0x180808a99: mov rax, qword ptr [r12 + 0x138]
    rax = v9303;

    // 0x180808aee: mov rax, qword ptr [rbp - 8]
    rax = v10922;

    // 0x180808afb: or r15, rdx
    r15 = v11872;

    // 0x180808b05: mov rax, rsi
    rax = v12130;

    // 0x180808b0b: imul rax, qword ptr [rbp - 0x40]
    rax = v12134;

    // 0x180808b2a: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x180808b2f: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x180808b92: mov r9, rcx
    r9 = v12302;

    // 0x180808c30: mov rsi, rcx
    rsi = v12574;

    // 0x180808d31: mov r13, r11
    r13 = v12244;

    // 0x180808da8: mov rdx, r13
    rdx = v13004;

    // 0x180808e17: mov r10, rsi
    r10 = v13356;

    // 0x180808e42: mov rsi, rcx
    rsi = v12907;

    // 0x180808f02: mov rax, rcx
    rax = v13745;

    // 0x180808f10: or r8, rax
    r8 = v13760;

    // 0x180808f1a: mov r10, r14
    r10 = v12264;

    // 0x180808f28: mov rdi, rdx
    rdi = v13182;

    // 0x180808f2b: mov rsi, rdx
    rsi = v13182;

    // 0x180808f70: or r8, r12
    r8 = v13889;

    // 0x180808f7a: mov r12, r14
    r12 = v12264;

    // 0x180808f81: mov r13, rdx
    r13 = v13182;

    // 0x180808fd0: or r8, rax
    r8 = v14040;

    // 0x180808fd3: mov rax, r14
    rax = v12264;

    // 0x180808fda: mov r11, rdx
    r11 = v13182;

    // 0x180808fea: mov rax, rcx
    rax = v14091;

    // 0x180808fed: mov r12, rcx
    r12 = v14091;

    // 0x180809005: or r8, rax
    r8 = v14108;

    // 0x18080900f: mov rdi, r14
    rdi = v12264;

    // 0x18080901d: mov r10, rdx
    r10 = v13182;

    // 0x180809063: or r8, rax
    r8 = v14244;

    // 0x18080906d: mov rcx, r14
    rcx = v12264;

    // 0x180809074: mov r12, rdx
    r12 = v13182;

    // 0x1808090c6: or r8, rax
    r8 = v14395;

    // 0x1808090c9: mov rax, r14
    rax = v12264;

    // 0x1808090d0: mov r10, rdx
    r10 = v13182;

    // 0x1808090dd: mov rax, rcx
    rax = v14444;

    // 0x1808090e0: mov r11, rcx
    r11 = v14444;

    // 0x1808090fb: or r8, rax
    r8 = v14461;

    // 0x180809105: mov r9, r14
    r9 = v12264;

    // 0x18080910c: mov rdi, rdx
    rdi = v13182;

    // 0x180809150: or r8, rcx
    r8 = v14588;

    // 0x180809155: mov r11, r14
    r11 = v12264;

    // 0x18080915c: mov rcx, rdx
    rcx = v13182;

    // 0x1808091b6: or r8, rax
    r8 = v14754;

    // 0x1808091ca: mov rax, rcx
    rax = v14789;

    // 0x1808091cd: mov rdi, rcx
    rdi = v14789;

    // 0x1808091e8: or r8, rax
    r8 = v14806;

    // 0x180809237: or r8, r9
    r8 = v14925;

    // 0x18080928d: or r8, rax
    r8 = v15073;

    // 0x18080929a: mov rdi, r8
    rdi = v15089;

    // 0x18080929d: xor rdi, rdx
    rdi = v15096;

    // 0x1808092a4: mov rcx, rdi
    rcx = v15107;

    // 0x1808092ab: mov rax, rdi
    rax = v15107;

    // 0x1808092c6: mov rdi, r8
    rdi = v15089;

    // 0x1808092c9: mov r9, r8
    r9 = v15089;

    // 0x1808092d3: xor rdi, rdx
    rdi = v15147;

    // 0x1808092da: mov rcx, rdi
    rcx = v15171;

    // 0x1808092e1: mov r8, rdi
    r8 = v15171;

    // 0x1808092f5: mov r10, r8
    r10 = v15207;

    // 0x18080930e: mov r8, rdx
    r8 = v15248;

    // 0x18080931b: mov rdx, r9
    rdx = v15151;

    // 0x18080931e: xor rdx, rax
    rdx = v15252;

    // 0x180809325: mov rcx, rdx
    rcx = v15263;

    // 0x18080932c: mov rdi, rdx
    rdi = v15263;

    // 0x18080933d: or r8, qword ptr [rbp - 0x40]
    r8 = v10779;

    // 0x18080935e: mov rcx, r14
    rcx = v12264;

    // 0x180809369: mov rdx, rsi
    rdx = v13809;

    // 0x180809372: mov r8, rcx
    r8 = v15385;

    // 0x18080937e: mov rdi, r14
    rdi = v12264;

    // 0x180809381: mov r12, r14
    r12 = v12264;

    // 0x18080938a: mov r10, rdi
    r10 = v15418;

    // 0x180809390: mov rdi, rsi
    rdi = v13809;

    // 0x180809393: mov r15, rsi
    r15 = v13809;

    // 0x1808093d5: mov r10, r14
    r10 = v12264;

    // 0x1808093dc: mov r11, rsi
    r11 = v13809;

    // 0x18080941e: mov rsi, qword ptr [rbp - 0x230]
    rsi = v12907;

    // 0x18080942a: mov r13, qword ptr [rbp - 8]
    r13 = v12896;

    // 0x180809443: mov r8, rcx
    r8 = v15710;

    // 0x18080945e: mov r11, rsi
    r11 = v15665;

    // 0x180809503: mov rax, r13
    rax = v15676;

    // 0x18080950a: mov rdx, r11
    rdx = v15756;

    // 0x18080952d: mov rax, r13
    rax = v15676;

    // 0x180809539: mov rdi, r11
    rdi = v15756;

    // 0x180809581: mov r10, r13
    r10 = v15676;

    // 0x180809588: mov rsi, r11
    rsi = v15756;

    // 0x1808095cf: mov rax, rsi
    rax = v16248;

    // 0x1808095d6: mov r9, r13
    r9 = v15676;

    // 0x1808095e8: mov rdi, rcx
    rdi = v16399;

    // 0x1808095fe: mov rcx, r13
    rcx = v15676;

    // 0x180809605: mov r13, r15
    r13 = v15438;

    // 0x180809610: mov rdx, r12
    rdx = v15416;

    // 0x180809613: mov r15, r12
    r15 = v15416;

    // 0x18080961e: mov rcx, r13
    rcx = v16448;

    // 0x18080962c: mov rcx, r12
    rcx = v15416;

    // 0x180809634: mov r12, rsi
    r12 = v16248;

    // 0x180809637: mov r14, rdx
    r14 = v16466;

    // 0x18080963a: mov rsi, rdx
    rsi = v16466;

    // 0x180809648: mov rdx, r13
    rdx = v16448;

    // 0x180809698: mov rdx, r12
    rdx = v16521;

    // 0x18080969f: mov r12, rsi
    r12 = v16525;

    // 0x1808096a2: mov rdi, rsi
    rdi = v16525;

    // 0x1808096b7: mov r9, qword ptr [rbp - 8]
    r9 = v12896;

    // 0x1808096bb: mov r12, r9
    r12 = v16716;

    // 0x180809718: mov rax, r9
    rax = v16716;

    // 0x180809724: mov rdi, qword ptr [rbp - 0x230]
    rdi = v12907;

    // 0x18080972b: mov rsi, rdi
    rsi = v16885;

    // 0x18080973c: mov rax, r11
    rax = v16912;

    // 0x18080974a: or rbx, rax
    rbx = v16916;

    // 0x18080974d: mov rax, r9
    rax = v16716;

    // 0x180809750: mov r13, r9
    r13 = v16716;

    // 0x18080975c: mov r8, rdi
    r8 = v16885;

    // 0x18080975f: mov r10, rdi
    r10 = v16885;

    // 0x180809799: mov r11, rsi
    r11 = v17043;

    // 0x1808097b4: or rbx, r11
    rbx = v17065;

    // 0x1808097b7: mov rsi, r13
    rsi = v16943;

    // 0x1808097be: mov r11, r10
    r11 = v16963;

    // 0x1808097fa: mov rcx, rax
    rcx = v17199;

    // 0x180809815: or rbx, rcx
    rbx = v17214;

    // 0x180809818: mov rax, qword ptr [rbp - 0x48]
    rax = v16486;

    // 0x180809822: mov rax, rcx
    rax = v17258;

    // 0x180809825: mov rdx, rcx
    rdx = v17258;

    // 0x180809840: or rbx, rax
    rbx = v17275;

    // 0x18080985e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16545;

    // 0x18080986a: mov r8, rsi
    r8 = v17347;

    // 0x18080988d: or rbx, rsi
    rbx = v17388;

    // 0x1808098e7: or rbx, rax
    rbx = v17536;

    // 0x1808098ea: mov rax, r13
    rax = v16943;

    // 0x1808098f6: mov rsi, r10
    rsi = v16963;

    // 0x180809907: mov rcx, r8
    rcx = v17602;

    // 0x180809922: or rbx, rcx
    rbx = v17606;

    // 0x180809925: mov rax, r13
    rax = v16943;

    // 0x180809931: mov rdi, r10
    rdi = v16963;

    // 0x180809934: mov r14, r10
    r14 = v16963;

    // 0x18080996f: mov r10, rsi
    r10 = v17740;

    // 0x18080998a: or rbx, r10
    rbx = v17762;

    // 0x18080998d: mov rsi, r13
    rsi = v16943;

    // 0x180809994: mov r10, r14
    r10 = v17660;

    // 0x1808099d0: mov rcx, rax
    rcx = v17896;

    // 0x1808099eb: or rbx, rcx
    rbx = v17911;

    // 0x180809a01: mov rax, rcx
    rax = v17973;

    // 0x180809a04: mov r8, rcx
    r8 = v17973;

    // 0x180809a1f: or rbx, rax
    rbx = v17990;

    // 0x180809a28: mov rcx, r14
    rcx = v17660;

    // 0x180809a35: mov rax, r13
    rax = v16943;

    // 0x180809a78: or rbx, r9
    rbx = v18124;

    // 0x180809a80: mov r9, r14
    r9 = v17660;

    // 0x180809ad0: or rbx, rax
    rbx = v18273;

    // 0x180809add: mov rdi, rbx
    rdi = v18289;

    // 0x180809ae0: xor rdi, r9
    rdi = v18296;

    // 0x180809ae7: mov rcx, rdi
    rcx = v18307;

    // 0x180809aee: mov rax, rdi
    rax = v18307;

    // 0x180809b02: mov r8, rbx
    r8 = v18289;

    // 0x180809b05: xor r8, rsi
    r8 = v18336;

    // 0x180809b0c: mov rcx, r8
    rcx = v18347;

    // 0x180809b13: mov rdx, r8
    rdx = v18347;

    // 0x180809b4b: mov r8, qword ptr [rbp - 0x88]
    r8 = v15089;

    // 0x180809b52: xor r8, rax
    r8 = v18424;

    // 0x180809b59: mov rcx, r8
    rcx = v18435;

    // 0x180809b60: mov rsi, r8
    rsi = v18435;

    // 0x180809b91: mov r8, rbx
    r8 = v18289;

    // 0x180809b94: xor r8, rsi
    r8 = v18501;

    // 0x180809b9b: mov rcx, r8
    rcx = v18512;

    // 0x180809ba2: mov r9, r8
    r9 = v18512;

    // 0x180809bd4: xor rbx, rsi
    rbx = v18578;

    // 0x180809bdb: mov rcx, rbx
    rcx = v18587;

    // 0x180809be2: mov r8, rbx
    r8 = v18587;

    // 0x180809c08: or rax, qword ptr [rbp - 0x10]
    rax = v15345;

    // 0x180809c0c: or rax, qword ptr [rbp - 0x58]
    rax = v15303;

    // 0x180809c10: or r11, rdi
    r11 = v18422;

    // 0x180809c13: or r11, rdx
    r11 = v18651;

    // 0x180809c16: or r11, rax
    r11 = v18660;

    // 0x180809c19: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12198;

    // 0x180809c27: mov rax, qword ptr [rbp - 0xb8]
    rax = v12178;

    // 0x180809c45: mov rcx, qword ptr [rbp - 0x50]
    rcx = v12225;

    // 0x180809c49: imul rcx, r11
    rcx = v18731;

    // 0x180809c50: mov rbx, qword ptr [rbp - 0x258]
    rbx = v11993;

    // 0x180809c61: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10859;

    // 0x180809c84: mov r15, qword ptr [rbp - 0xa0]
    r15 = v10050;

    // 0x180809ca9: imul rax, r11
    rax = v18844;

    // 0x180809cad: mov rcx, r9
    rcx = v18690;

    // 0x180809e13: mov rdx, rbx
    rdx = v18793;

    // 0x180809e48: mov rax, rcx
    rax = v18994;

    // 0x180809e4b: imul rax, r11
    rax = v19299;

    // 0x180809e4f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v18858;

    // 0x180809e53: mov rdx, rcx
    rdx = v19305;

    // 0x180809e6a: mov rax, qword ptr [rbp - 0xa8]
    rax = v10859;

    // 0x180809e7c: imul r14, r11
    r14 = v19051;

    // 0x180809e80: mov rdx, rcx
    rdx = v19305;

    // 0x180809e9b: imul r12, r11
    r12 = v19078;

    // 0x180809e9f: mov rdx, rcx
    rdx = v19305;

    // 0x180809eba: imul r13, r11
    r13 = v19105;

    // 0x180809ebe: mov rdx, rcx
    rdx = v19305;

    // 0x180809ed9: imul rsi, r11
    rsi = v19132;

    // 0x180809edd: mov rdx, rcx
    rdx = v19305;

    // 0x180809ef8: imul r8, r11
    r8 = v19159;

    // 0x180809efc: mov rdx, rcx
    rdx = v19305;

    // 0x180809f17: imul r9, r11
    r9 = v19186;

    // 0x180809f1b: mov rdx, rcx
    rdx = v19305;

    // 0x180809f36: imul r10, r11
    r10 = v19213;

    // 0x180809f3a: mov rdx, rcx
    rdx = v19305;

    // 0x180809f7d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v18793;

    // 0x180809f84: imul rdx, r11
    rdx = v19734;

    // 0x180809f88: mov rsi, rcx
    rsi = v19305;

    // 0x180809fa3: imul rbx, r11
    rbx = v19253;

    // 0x180809fae: mov rdx, rcx
    rdx = v19305;

    // 0x180809fb7: mov r14, rdi
    r14 = v19317;

    // 0x180809fcc: mov rbx, rax
    rbx = v19338;

    // 0x180809fdb: mov r10, qword ptr [rbp - 0x10]
    r10 = v19280;

    // 0x180809fdf: imul r10, r11
    r10 = v19874;

    // 0x180809fe7: mov rax, qword ptr [rbp - 0x260]
    rax = v10956;

    // 0x180809fee: mov rsi, rax
    rsi = v19891;

    // 0x180809ffb: and rsi, rcx
    rsi = t349;

    // 0x18080a005: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11915;

    // 0x18080a00c: lea r9, [rax + rdx]
    r9 = t350;

    // 0x18080a010: and r9, rcx
    r9 = t351;

    // 0x18080a013: mov rcx, rdx
    rcx = v19915;

    // 0x18080a016: shr rcx, 0x23
    rcx = t352;

    // 0x18080a01d: adc ecx, dword ptr [rbp - 0x128]
    rcx = t353;

    // 0x18080a023: mov al, byte ptr [rbp - 0x120]
    rax = t354;

    // 0x18080a029: or al, byte ptr [rbp - 0x38]
    rax = t354;

    // 0x18080a02c: or al, byte ptr [rbp - 0x34]
    rax = t354;

    // 0x18080a053: add rsi, rax
    rsi = v20004;

    // 0x18080a07c: shl rcx, 0x23
    rcx = t355;

    // 0x18080a080: sub r9, r14
    r9 = t356;

    // 0x18080a083: add r9, rcx
    r9 = t357;

    // 0x18080a0a3: add rsi, rax
    rsi = v20109;

    // 0x18080a0a6: sub r9, r10
    r9 = t358;

    // 0x18080a0b1: mov rax, rsi
    rax = v20117;

    // 0x18080a162: mov r14, qword ptr [rbp - 0x60]
    r14 = v14091;

    // 0x18080a177: mov rdx, qword ptr [rbp - 0x288]
    rdx = v14231;

    // 0x18080a18c: mov rdx, qword ptr [rbp - 0x278]
    rdx = v14382;

    // 0x18080a1a2: mov rax, qword ptr [rbp - 0x360]
    rax = v17973;

    // 0x18080a1b8: mov rax, qword ptr [rbp - 0x248]
    rax = v18111;

    // 0x18080a1d0: mov rax, qword ptr [rbp - 0x250]
    rax = v18260;

    // 0x18080a1e8: mov rax, qword ptr [rbp - 0x158]
    rax = v17258;

    // 0x18080a1fd: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v17375;

    // 0x18080a212: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v17523;

    // 0x18080a227: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v12574;

    // 0x18080a232: or r14, rdx
    r14 = v20665;

    // 0x18080a235: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12692;

    // 0x18080a24d: or r14, rdx
    r14 = v20681;

    // 0x18080a250: mov rdx, qword ptr [rbp - 0x138]
    rdx = v12860;

    // 0x18080a268: or r14, rdx
    r14 = v20706;

    // 0x18080a26b: mov rax, qword ptr [rbp - 0x1b0]
    rax = v15710;

    // 0x18080a283: or r14, rax
    r14 = v20731;

    // 0x18080a286: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v15832;

    // 0x18080a29e: or r14, rdx
    r14 = v20756;

    // 0x18080a2a1: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v16000;

    // 0x18080a2b9: or r14, rdx
    r14 = v20781;

    // 0x18080a2bc: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v13356;

    // 0x18080a2d4: or r14, rdx
    r14 = v20806;

    // 0x18080a2d7: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13513;

    // 0x18080a2ef: or r14, rdx
    r14 = v20831;

    // 0x18080a2f2: mov rdx, qword ptr [rbp - 0x108]
    rdx = v13681;

    // 0x18080a30a: or r14, rdx
    r14 = v20856;

    // 0x18080a30d: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v14444;

    // 0x18080a325: or r14, rdx
    r14 = v20881;

    // 0x18080a328: mov rdx, qword ptr [rbp - 0x290]
    rdx = v14575;

    // 0x18080a340: or r14, rdx
    r14 = v20906;

    // 0x18080a343: mov rdx, qword ptr [rbp - 0x280]
    rdx = v14741;

    // 0x18080a35b: or r14, rdx
    r14 = v20931;

    // 0x18080a3d0: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v14789;

    // 0x18080a3ea: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14912;

    // 0x18080a3fd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v15060;

    // 0x18080a409: add rdx, qword ptr [rbp - 0x188]
    rdx = v16916;

    // 0x18080a413: add rdx, qword ptr [rbp - 0x180]
    rdx = v17065;

    // 0x18080a427: add rdx, qword ptr [rbp - 0x178]
    rdx = v17214;

    // 0x18080a42e: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v13745;

    // 0x18080a43c: or rdx, rcx
    rdx = v21253;

    // 0x18080a44c: mov rcx, qword ptr [rbp - 0x270]
    rcx = v13876;

    // 0x18080a457: or rdx, rcx
    rdx = v21285;

    // 0x18080a467: mov rcx, qword ptr [rbp - 0x268]
    rcx = v14027;

    // 0x18080a472: or rdx, rcx
    rdx = v21310;

    // 0x18080a478: add rdx, qword ptr [rbp - 0x170]
    rdx = v17606;

    // 0x18080a48c: add rdx, qword ptr [rbp - 0x168]
    rdx = v17762;

    // 0x18080a4a0: add rdx, qword ptr [rbp - 0x160]
    rdx = v17911;

    // 0x18080a4a7: mov rax, qword ptr [rbp - 0x1a8]
    rax = v16399;

    // 0x18080a4b5: or rdx, rax
    rdx = v21375;

    // 0x18080a4c5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16623;

    // 0x18080a4d0: or rdx, rcx
    rdx = v21407;

    // 0x18080a4d6: mov rcx, qword ptr [rbp - 0x100]
    rcx = v16831;

    // 0x18080a4e1: or rdx, rcx
    rdx = v21430;

    // 0x18080a4ee: mov rdi, r14
    rdi = v20947;

    // 0x18080a4f1: xor rdi, rax
    rdi = v21444;

    // 0x18080a4f8: mov rcx, rdi
    rcx = v21455;

    // 0x18080a4ff: mov r8, rdi
    r8 = v21455;

    // 0x18080a513: mov r15, r14
    r15 = v20947;

    // 0x18080a51a: xor r15, rax
    r15 = v21484;

    // 0x18080a521: mov rcx, r15
    rcx = v21506;

    // 0x18080a528: mov r9, r15
    r9 = v21506;

    // 0x18080a53c: mov r11, rdx
    r11 = v21437;

    // 0x18080a53f: xor r11, rsi
    r11 = v21535;

    // 0x18080a546: mov rcx, r11
    rcx = v21546;

    // 0x18080a54d: mov r10, r11
    r10 = v21546;

    // 0x18080a561: mov r13, rdx
    r13 = v21437;

    // 0x18080a564: xor r13, r12
    r13 = v21575;

    // 0x18080a56b: mov rcx, r13
    rcx = v21586;

    // 0x18080a572: mov rbx, r13
    rbx = v21586;

    // 0x18080a58a: mov rax, qword ptr [rbp - 0xa0]
    rax = v10050;

    // 0x18080a5b0: mov r12, r14
    r12 = v20947;

    // 0x18080a5b3: xor r12, r11
    r12 = v21678;

    // 0x18080a5ba: mov rcx, r12
    rcx = v21689;

    // 0x18080a5c1: mov rsi, r12
    rsi = v21689;

    // 0x18080a5d0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10859;

    // 0x18080a5e2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v18793;

    // 0x18080a5ed: imul rbx, qword ptr [rbp - 0x2b8]
    rbx = v21748;

    // 0x18080a5fc: mov r13, qword ptr [rbp - 0x10]
    r13 = v19876;

    // 0x18080a60e: mov rax, qword ptr [rbp - 0x48]
    rax = v18858;

    // 0x18080a63a: mov r14, qword ptr [rbp - 8]
    r14 = v21663;

    // 0x18080a650: mov r12, rax
    r12 = v21877;

    // 0x18080a660: mov r13, rax
    r13 = v21885;

    // 0x18080a679: mov r11, rdi
    r11 = v21919;

    // 0x18080a68d: mov r14, qword ptr [rbp - 0x60]
    r14 = v20947;

    // 0x18080a691: mov rdi, r14
    rdi = v21936;

    // 0x18080a69b: xor rdi, rsi
    rdi = v21934;

    // 0x18080a6a2: mov rcx, rdi
    rcx = v21951;

    // 0x18080a6a9: mov r9, rdi
    r9 = v21951;

    // 0x18080a6ba: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10779;

    // 0x18080a6be: or rbx, r11
    rbx = v21991;

    // 0x18080a6d7: mov r11, rsi
    r11 = v22024;

    // 0x18080a6eb: mov rdi, rdx
    rdi = v21437;

    // 0x18080a6f5: xor rdi, rsi
    rdi = v22039;

    // 0x18080a6fc: mov rcx, rdi
    rcx = v22054;

    // 0x18080a703: mov r9, rdi
    r9 = v22054;

    // 0x18080a70d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v18755;

    // 0x18080a711: mov r15, qword ptr [rbp - 0x30]
    r15 = v18776;

    // 0x18080a728: movsd xmm1, qword ptr [rbp - 0x80]
    zmm1 = 0x0;

    // 0x18080a72d: movlhps xmm0, xmm1
    zmm0 = 0x0;

    // 0x18080a730: mov rcx, qword ptr [rbp - 0x150]
    rcx = v18885;

    // 0x18080a737: mov r15, qword ptr [rbp - 0x148]
    r15 = v18904;

    // 0x18080a743: mov rcx, qword ptr [rbp - 0x370]
    rcx = v19013;

    // 0x18080a74a: mov rax, qword ptr [rbp - 0x358]
    rax = v19319;

    // 0x18080a751: mov r15, qword ptr [rbp - 0x350]
    r15 = v19340;

    // 0x18080a75c: mov rax, qword ptr [rbp - 0x348]
    rax = v19369;

    // 0x18080a763: mov rcx, qword ptr [rbp - 0x340]
    rcx = v19388;

    // 0x18080a76e: mov rax, qword ptr [rbp - 0x338]
    rax = v19417;

    // 0x18080a775: mov rcx, qword ptr [rbp - 0x330]
    rcx = v19436;

    // 0x18080a780: mov rax, qword ptr [rbp - 0x328]
    rax = v19465;

    // 0x18080a787: mov rcx, qword ptr [rbp - 0x320]
    rcx = v19484;

    // 0x18080a792: mov rax, qword ptr [rbp - 0x318]
    rax = v19513;

    // 0x18080a799: mov rcx, qword ptr [rbp - 0x310]
    rcx = v19532;

    // 0x18080a7a4: mov rax, qword ptr [rbp - 0x308]
    rax = v19561;

    // 0x18080a7ab: mov rcx, qword ptr [rbp - 0x300]
    rcx = v19580;

    // 0x18080a7b6: mov rax, qword ptr [rbp - 0x2f8]
    rax = v19609;

    // 0x18080a7bd: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v19628;

    // 0x18080a7c8: mov rax, qword ptr [rbp - 0x2e8]
    rax = v19657;

    // 0x18080a7cf: mov rcx, qword ptr [rbp - 0x2e0]
    rcx = v19676;

    // 0x18080a7da: mov rax, qword ptr [rbp - 0x2d8]
    rax = v19756;

    // 0x18080a7e1: mov rcx, qword ptr [rbp - 0x2d0]
    rcx = v19775;

    // 0x18080a7ec: mov rax, qword ptr [rbp - 0x2c8]
    rax = v19815;

    // 0x18080a7f3: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v19836;

    // 0x18080a81f: mov r9, rsi
    r9 = v22375;

    // 0x18080a83a: mov rax, r14
    rax = v21936;

    // 0x18080a83d: xor rax, rsi
    rax = v22390;

    // 0x18080a844: mov rcx, rax
    rcx = v22405;

    // 0x18080a84b: mov rdi, rax
    rdi = v22405;

    // 0x18080a84e: mov r14, rax
    r14 = v22405;

    // 0x18080a858: mov rax, qword ptr [rbp - 0x78]
    rax = v20133;

    // 0x18080a85f: mov r15, qword ptr [rbp - 0x28]
    r15 = v21764;

    // 0x18080a867: or r11, r9
    r11 = v22377;

    // 0x18080a86a: or r11, rbx
    r11 = v21993;

    // 0x18080a889: mov r8, rcx
    r8 = v22495;

    // 0x18080a89d: mov rsi, rdx
    rsi = v21437;

    // 0x18080a8a7: xor rsi, rax
    rsi = v22510;

    // 0x18080a8ae: mov rcx, rsi
    rcx = v22525;

    // 0x18080a8b5: mov rdi, rsi
    rdi = v22525;

    // 0x18080a8db: mov rdi, rcx
    rdi = v22589;

    // 0x18080a8f6: xor rdx, rax
    rdx = v22604;

    // 0x18080a8fd: mov rcx, rdx
    rcx = v22617;

    // 0x18080a904: mov rsi, rdx
    rsi = v22617;

    // 0x18080a918: mov r10, r8
    r10 = v22497;

    // 0x18080a91b: or r10, rdi
    r10 = v22591;

    // 0x18080a92f: mov rax, qword ptr [rbp - 0x10]
    rax = v21783;

    // 0x18080a941: mov rbx, rcx
    rbx = v22714;

    // 0x18080a955: mov rdi, rax
    rdi = v22699;

    // 0x18080a958: mov r14, rax
    r14 = v22699;

    // 0x18080a95b: xor rdi, rsi
    rdi = v22729;

    // 0x18080a962: mov rcx, rdi
    rcx = v22742;

    // 0x18080a969: mov rdx, rdi
    rdx = v22742;

    // 0x18080a97d: mov r9, rax
    r9 = v22699;

    // 0x18080a980: xor r9, r8
    r9 = v22771;

    // 0x18080a987: mov rcx, r9
    rcx = v22782;

    // 0x18080a98e: mov rax, r9
    rax = v22782;

    // 0x18080a998: or r10, rbx
    r10 = v22716;

    // 0x18080a99b: or r10, r11
    r10 = v22453;

    // 0x18080a9b0: imul r13, r10
    r13 = v21893;

    // 0x18080a9ce: mov r8, rsi
    r8 = v22897;

    // 0x18080a9e2: mov rsi, r14
    rsi = v22733;

    // 0x18080a9e9: xor rsi, rdx
    rsi = v22912;

    // 0x18080a9f0: mov rcx, rsi
    rcx = v22927;

    // 0x18080a9f7: mov rdi, rsi
    rdi = v22927;

    // 0x18080aa22: mov rsi, r14
    rsi = v22733;

    // 0x18080aa36: xor rsi, rdx
    rsi = v22984;

    // 0x18080aa3d: mov rcx, rsi
    rcx = v23016;

    // 0x18080aa44: mov rdi, rsi
    rdi = v23016;

    // 0x18080aa89: mov rsi, r14
    rsi = v22733;

    // 0x18080aa90: xor rsi, r12
    rsi = v23111;

    // 0x18080aa97: mov rcx, rsi
    rcx = v23126;

    // 0x18080aa9e: mov rdi, rsi
    rdi = v23126;

    // 0x18080aab2: mov r9, qword ptr [rbp - 0x98]
    r9 = v11159;

    // 0x18080aab9: mov r11, r9
    r11 = v23157;

    // 0x18080aabc: xor r11, rdx
    r11 = t359;

    // 0x18080aabf: imul r11, rdx
    r11 = t360;

    // 0x18080aac3: mov rcx, r11
    rcx = v23168;

    // 0x18080aac6: shr rcx, 0x3c
    rcx = t361;

    // 0x18080aaca: mov r8, r11
    r8 = v23168;

    // 0x18080aacd: shr r8, 0x20
    r8 = t362;

    // 0x18080aad1: shr r8, cl
    r8 = t363;

    // 0x18080aade: mov r14, r9
    r14 = v23157;

    // 0x18080aae1: xor r14, r10
    r14 = t364;

    // 0x18080aae4: imul r14, r10
    r14 = t365;

    // 0x18080aae8: mov rcx, r14
    rcx = v23208;

    // 0x18080aaeb: shr rcx, 0x3c
    rcx = t366;

    // 0x18080aaef: mov rbx, r14
    rbx = v23208;

    // 0x18080aaf2: shr rbx, 0x20
    rbx = t367;

    // 0x18080aaf6: shr rbx, cl
    rbx = t368;

    // 0x18080ab03: mov rcx, qword ptr [rbp - 8]
    rcx = v21847;

    // 0x18080ab0a: mov rax, qword ptr [rbp - 0x10]
    rax = v22858;

    // 0x18080ab1e: mov r12, qword ptr [rbp - 0x40]
    r12 = v23054;

    // 0x18080ab34: add rsi, rax
    rsi = v23265;

    // 0x18080ab4f: xor r8, r11
    r8 = t369;

    // 0x18080ab52: imul r8, rdx
    r8 = t370;

    // 0x18080ab56: xor rbx, r14
    rbx = t371;

    // 0x18080ab59: imul rbx, r10
    rbx = t372;

    // 0x18080ab5d: mov rax, qword ptr [rbp - 0xa0]
    rax = v10050;

    // 0x18080ab64: mov r10, qword ptr [rbp - 0xa8]
    r10 = v10859;

    // 0x18080ab80: xor r8, rbx
    r8 = t373;

    // 0x18080ab94: setne dl
    rdx = t374;

    // 0x18080ab9e: sete cl
    rcx = t375;

    // 0x18080aba1: mov rdi, rcx
    rdi = v23454;

    // 0x18080abb2: mov rdx, r9
    rdx = v23157;

    // 0x18080abb5: xor rdx, rax
    rdx = t376;

    // 0x18080abb8: imul rdx, rax
    rdx = t377;

    // 0x18080abbc: mov rcx, rdx
    rcx = v23480;

    // 0x18080abbf: shr rcx, 0x3c
    rcx = t378;

    // 0x18080abc3: mov rsi, rdx
    rsi = v23480;

    // 0x18080abc6: shr rsi, 0x20
    rsi = t379;

    // 0x18080abca: shr rsi, cl
    rsi = t380;

    // 0x18080abcd: xor rsi, rdx
    rsi = t381;

    // 0x18080abd0: imul rsi, rax
    rsi = t382;

    // 0x18080abd4: xor rsi, rbx
    rsi = t383;

    // 0x18080abe8: setne dl
    rdx = t384;

    // 0x18080abf2: sete cl
    rcx = t385;

    // 0x18080abf5: mov r8d, ecx
    r8 = t386;

    // 0x18080ac08: mov rdx, r9
    rdx = v23157;

    // 0x18080ac0b: xor rdx, rax
    rdx = t387;

    // 0x18080ac0e: imul rdx, rax
    rdx = t388;

    // 0x18080ac12: mov rcx, rdx
    rcx = v23587;

    // 0x18080ac15: shr rcx, 0x3c
    rcx = t389;

    // 0x18080ac19: mov rsi, rdx
    rsi = v23587;

    // 0x18080ac1c: shr rsi, 0x20
    rsi = t390;

    // 0x18080ac20: shr rsi, cl
    rsi = t391;

    // 0x18080ac23: xor rsi, rdx
    rsi = t392;

    // 0x18080ac26: imul rsi, rax
    rsi = t393;

    // 0x18080ac2a: mov r15d, edi
    r15 = t394;

    // 0x18080ac2d: and r15b, r8b
    r15 = t395;

    // 0x18080ac30: and r15b, r10b
    r15 = t396;

    // 0x18080ac33: xor rsi, rbx
    rsi = t397;

    // 0x18080ac47: setne dl
    rdx = t398;

    // 0x18080ac4e: sete cl
    rcx = t399;

    // 0x18080ac61: xor r9, rcx
    r9 = t400;

    // 0x18080ac64: imul r9, rcx
    r9 = t401;

    // 0x18080ac6f: mov rcx, r9
    rcx = v23706;

    // 0x18080ac72: shr rcx, 0x3c
    rcx = t402;

    // 0x18080ac76: mov r14, r9
    r14 = v23706;

    // 0x18080ac79: shr r14, 0x20
    r14 = t403;

    // 0x18080ac7d: shr r14, cl
    r14 = t404;

    // 0x18080ac8a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v11915;

    // 0x18080ac91: mov r10, rsi
    r10 = v23748;

    // 0x18080ac94: xor r10, rcx
    r10 = t405;

    // 0x18080ac97: imul r10, rcx
    r10 = t406;

    // 0x18080ac9b: mov rcx, r10
    rcx = v23759;

    // 0x18080ac9e: shr rcx, 0x3c
    rcx = t407;

    // 0x18080aca2: mov r11, r10
    r11 = v23759;

    // 0x18080aca5: shr r11, 0x20
    r11 = t408;

    // 0x18080aca9: shr r11, cl
    r11 = t409;

    // 0x18080acb6: mov r9, rsi
    r9 = v23748;

    // 0x18080acb9: xor r9, rcx
    r9 = t410;

    // 0x18080acbc: imul r9, rcx
    r9 = t411;

    // 0x18080acc0: mov rcx, r9
    rcx = v23799;

    // 0x18080acc3: shr rcx, 0x3c
    rcx = t412;

    // 0x18080acc7: mov rdi, r9
    rdi = v23799;

    // 0x18080acca: shr rdi, 0x20
    rdi = t413;

    // 0x18080acce: shr rdi, cl
    rdi = t414;

    // 0x18080acd1: movabs r13, 0x8b23347544d6a5a5
    r13 = 0x8b23347544d6a5a5;

    // 0x18080acdb: mov r8, rsi
    r8 = v23748;

    // 0x18080acde: xor r8, r13
    r8 = t415;

    // 0x18080ace1: imul r8, r13
    r8 = t416;

    // 0x18080ace5: mov rcx, r8
    rcx = v23839;

    // 0x18080ace8: shr rcx, 0x3c
    rcx = t417;

    // 0x18080acec: mov rdx, r8
    rdx = v23839;

    // 0x18080acef: shr rdx, 0x20
    rdx = t418;

    // 0x18080acf3: shr rdx, cl
    rdx = t419;

    // 0x18080ad00: xor rsi, r12
    rsi = t420;

    // 0x18080ad03: imul rsi, r12
    rsi = t421;

    // 0x18080ad07: mov rcx, rsi
    rcx = v23877;

    // 0x18080ad0a: shr rcx, 0x3c
    rcx = t422;

    // 0x18080ad0e: mov rax, rsi
    rax = v23877;

    // 0x18080ad11: shr rax, 0x20
    rax = t423;

    // 0x18080ad15: shr rax, cl
    rax = t424;

    // 0x18080ad18: movzx r15d, r15b
    r15 = 0x0;

    // 0x18080ad1c: mov rcx, r14
    rcx = v23739;

    // 0x18080ad1f: xor rcx, qword ptr [rbp - 0x98]
    rcx = t425;

    // 0x18080ad30: imul rcx, r14
    rcx = t426;

    // 0x18080ad34: xor rcx, rbx
    rcx = t427;

    // 0x18080ad3e: sub rcx, qword ptr [rbp - 8]
    rcx = t428;

    // 0x18080ad42: sub rcx, qword ptr [rbp - 0x10]
    rcx = t429;

    // 0x18080ad46: mov r14, qword ptr [rbp - 0x148]
    r14 = v23305;

    // 0x18080ad4d: sub rcx, r14
    rcx = v23949;

    // 0x18080ad50: sub rcx, qword ptr [rbp - 0xc8]
    rcx = v23959;

    // 0x18080ad61: add rbx, rcx
    rbx = t430;

    // 0x18080ad64: xor r11, r10
    r11 = t431;

    // 0x18080ad71: imul r11, rcx
    r11 = t432;

    // 0x18080ad75: xor rdi, r9
    rdi = t433;

    // 0x18080ad82: imul rdi, rcx
    rdi = t434;

    // 0x18080ad86: xor rdi, r11
    rdi = t435;

    // 0x18080ad93: xor rcx, rdi
    rcx = t436;

    // 0x18080ad96: xor rdx, r8
    rdx = t437;

    // 0x18080ad99: imul rdx, r13
    rdx = t438;

    // 0x18080ad9d: xor rdx, r11
    rdx = t439;

    // 0x18080adaa: xor rdi, rdx
    rdi = t440;

    // 0x18080adad: or rdi, rcx
    rdi = t441;

    // 0x18080adb0: xor rax, rsi
    rax = t442;

    // 0x18080adb3: imul rax, r12
    rax = t443;

    // 0x18080adb7: xor rax, r11
    rax = t444;

    // 0x18080adc4: xor rcx, rax
    rcx = t445;

    // 0x18080adc7: mov r12, r15
    r12 = v23906;

    // 0x18080adca: and r12d, dword ptr [rbp - 0xd8]
    r12 = 0x0;

    // 0x18080add1: imul rbx, r12
    rbx = 0x0;

    // 0x18080add7: or rcx, rdi
    rcx = t446;

    // 0x18080adda: sete al
    rax = t447;

    // 0x18080addd: mov r8d, eax
    r8 = t448;

    // 0x18080ade6: mov dil, byte ptr [rbp - 0x34]
    rdi = t449;

    // 0x18080adea: or dil, byte ptr [rbp - 0x38]
    rdi = t449;

    // 0x18080adee: or dil, byte ptr [rbp - 0x120]
    rdi = t449;

    // 0x18080adff: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v11915;

    // 0x18080ae06: xor rdx, rax
    rdx = t450;

    // 0x18080ae09: imul rdx, rax
    rdx = t451;

    // 0x18080ae0d: mov rcx, rdx
    rcx = v24154;

    // 0x18080ae10: shr rcx, 0x3c
    rcx = t452;

    // 0x18080ae14: mov rsi, rdx
    rsi = v24154;

    // 0x18080ae17: shr rsi, 0x20
    rsi = t453;

    // 0x18080ae1b: shr rsi, cl
    rsi = t454;

    // 0x18080ae1e: xor rsi, rdx
    rsi = t455;

    // 0x18080ae21: imul rsi, rax
    rsi = t456;

    // 0x18080ae25: xor rsi, r11
    rsi = t457;

    // 0x18080ae2f: mov rax, rsi
    rax = v24194;

    // 0x18080ae32: mov rdx, qword ptr [rbp - 8]
    rdx = v21847;

    // 0x18080ae36: sub rax, rdx
    rax = t458;

    // 0x18080ae39: sub rax, qword ptr [rbp - 0x10]
    rax = t459;

    // 0x18080ae3d: sub rax, r14
    rax = v24224;

    // 0x18080ae40: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v23395;

    // 0x18080ae47: sub rax, rsi
    rax = v24232;

    // 0x18080ae4a: sub rax, rbx
    rax = v24242;

    // 0x18080ae57: add rcx, rax
    rcx = t460;

    // 0x18080ae5a: mov rax, rdx
    rax = v24214;

    // 0x18080ae6b: add rax, rsi
    rax = v24278;

    // 0x18080ae6e: add rax, rbx
    rax = v24286;

    // 0x18080ae71: mov rdx, rax
    rdx = v24294;

    // 0x18080ae7e: add rax, rdx
    rax = 0x47f3458f1aa906ed;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t468;
    *(uint8_t*)0x7fff001fee7e = t469;
    *(uint8_t*)0x7fff001fee7d = t470;
    *(uint8_t*)0x7fff001fee7c = t471;
    *(uint8_t*)0x7fff001fee7b = t472;
    *(uint8_t*)0x7fff001fee7a = t473;
    *(uint8_t*)0x7fff001fee79 = t474;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t482;
    *(uint8_t*)0x7fff001feebe = t483;
    *(uint8_t*)0x7fff001feebd = t484;
    *(uint8_t*)0x7fff001feebc = t485;
    *(uint8_t*)0x7fff001feebb = t486;
    *(uint8_t*)0x7fff001feeba = t487;
    *(uint8_t*)0x7fff001feeb9 = t488;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t489;
    *(uint8_t*)0x7fff001feec6 = t490;
    *(uint8_t*)0x7fff001feec5 = t491;
    *(uint8_t*)0x7fff001feec4 = t492;
    *(uint8_t*)0x7fff001feec3 = t493;
    *(uint8_t*)0x7fff001feec2 = t494;
    *(uint8_t*)0x7fff001feec1 = t495;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t496;
    *(uint8_t*)0x7fff001feee6 = t497;
    *(uint8_t*)0x7fff001feee5 = t498;
    *(uint8_t*)0x7fff001feee4 = t499;
    *(uint8_t*)0x7fff001feee3 = t500;
    *(uint8_t*)0x7fff001feee2 = t501;
    *(uint8_t*)0x7fff001feee1 = t502;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t503;
    *(uint8_t*)0x7fff001feefe = t504;
    *(uint8_t*)0x7fff001feefd = t505;
    *(uint8_t*)0x7fff001feefc = t506;
    *(uint8_t*)0x7fff001feefb = t507;
    *(uint8_t*)0x7fff001feefa = t508;
    *(uint8_t*)0x7fff001feef9 = t509;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t510;
    *(uint8_t*)0x7fff001fef0e = t511;
    *(uint8_t*)0x7fff001fef0d = t512;
    *(uint8_t*)0x7fff001fef0c = t513;
    *(uint8_t*)0x7fff001fef0b = t514;
    *(uint8_t*)0x7fff001fef0a = t515;
    *(uint8_t*)0x7fff001fef09 = t516;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t531;
    *(uint8_t*)0x7fff001fef7e = t532;
    *(uint8_t*)0x7fff001fef7d = t533;
    *(uint8_t*)0x7fff001fef7c = t534;
    *(uint8_t*)0x7fff001fef7b = t535;
    *(uint8_t*)0x7fff001fef7a = t536;
    *(uint8_t*)0x7fff001fef79 = t537;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t538;
    *(uint8_t*)0x7fff001fefbe = t539;
    *(uint8_t*)0x7fff001fefbd = t540;
    *(uint8_t*)0x7fff001fefbc = t541;
    *(uint8_t*)0x7fff001fefbb = t542;
    *(uint8_t*)0x7fff001fefba = t543;
    *(uint8_t*)0x7fff001fefb9 = t544;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803cbfb8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18158bc85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18158bc96: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c1cb36: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c1cb66: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9d02ac3814d6c012;

    // 0x180c1cb98: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2854;

    // 0x180c1cb9c: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x180c1cc3a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t545;
    *(uint8_t*)0x7fff001fed96 = t546;
    *(uint8_t*)0x7fff001fed95 = t547;
    *(uint8_t*)0x7fff001fed94 = t548;
    *(uint8_t*)0x7fff001fed93 = t549;
    *(uint8_t*)0x7fff001fed92 = t550;
    *(uint8_t*)0x7fff001fed91 = t551;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x180c1cc71: cmp rbx, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x180c1cc78: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3142;

    // 0x180c1cc97: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3175;

    // 0x180c1ccad: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3204;

    // 0x180c1ccbc: and r11d, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x180c1cce0: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t554;
    *(uint8_t*)0x7fff001fed66 = t555;
    *(uint8_t*)0x7fff001fed65 = t556;
    *(uint8_t*)0x7fff001fed64 = t557;
    *(uint8_t*)0x7fff001fed63 = t558;
    *(uint8_t*)0x7fff001fed62 = t559;
    *(uint8_t*)0x7fff001fed61 = t560;
    *(uint64_t*)0x7fff001fed60 = v3275;

    // 0x180c1cd29: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t561;
    *(uint8_t*)0x7fff001feda6 = t562;
    *(uint8_t*)0x7fff001feda5 = t563;
    *(uint8_t*)0x7fff001feda4 = t564;
    *(uint8_t*)0x7fff001feda3 = t565;
    *(uint8_t*)0x7fff001feda2 = t566;
    *(uint8_t*)0x7fff001feda1 = t567;
    *(uint64_t*)0x7fff001feda0 = v3356;

    // 0x180c1cd3d: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3378;

    // 0x180c1cd51: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3398;

    // 0x180c1cd60: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t568;
    *(uint8_t*)0x7fff001fedce = t569;
    *(uint8_t*)0x7fff001fedcd = t570;
    *(uint8_t*)0x7fff001fedcc = t571;
    *(uint8_t*)0x7fff001fedcb = t572;
    *(uint8_t*)0x7fff001fedca = t573;
    *(uint8_t*)0x7fff001fedc9 = t574;
    *(uint64_t*)0x7fff001fedc8 = v3419;

    // 0x180c1cd64: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v3234;

    // 0x180c1cd6b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t582;
    *(uint8_t*)0x7fff001fed36 = t583;
    *(uint8_t*)0x7fff001fed35 = t584;
    *(uint8_t*)0x7fff001fed34 = t585;
    *(uint8_t*)0x7fff001fed33 = t586;
    *(uint8_t*)0x7fff001fed32 = t587;
    *(uint8_t*)0x7fff001fed31 = t588;
    *(uint64_t*)0x7fff001fed30 = v3288;

    // 0x180c1cd76: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t589;
    *(uint8_t*)0x7fff001fed2e = t590;
    *(uint8_t*)0x7fff001fed2d = t591;
    *(uint8_t*)0x7fff001fed2c = t592;
    *(uint8_t*)0x7fff001fed2b = t593;
    *(uint8_t*)0x7fff001fed2a = t594;
    *(uint8_t*)0x7fff001fed29 = t595;
    *(uint64_t*)0x7fff001fed28 = v3462;

    // 0x180c1cd8e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t596;
    *(uint8_t*)0x7fff001fecf6 = t597;
    *(uint8_t*)0x7fff001fecf5 = t598;
    *(uint8_t*)0x7fff001fecf4 = t599;
    *(uint8_t*)0x7fff001fecf3 = t600;
    *(uint8_t*)0x7fff001fecf2 = t601;
    *(uint8_t*)0x7fff001fecf1 = t602;
    *(uint64_t*)0x7fff001fecf0 = v3483;

    // 0x180c1cd9d: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t603;
    *(uint8_t*)0x7fff001fedbe = t604;
    *(uint8_t*)0x7fff001fedbd = t605;
    *(uint8_t*)0x7fff001fedbc = t606;
    *(uint8_t*)0x7fff001fedbb = t607;
    *(uint8_t*)0x7fff001fedba = t608;
    *(uint8_t*)0x7fff001fedb9 = t609;
    *(uint64_t*)0x7fff001fedb8 = v3504;

    // 0x180c1cdc0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4923e0454b8b6d5;

    // 0x180c1cdd3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc4923e0454b8b6d6;

    // 0x180c1ce77: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t610;
    *(uint8_t*)0x7fff001fedd6 = t611;
    *(uint8_t*)0x7fff001fedd5 = t612;
    *(uint8_t*)0x7fff001fedd4 = t613;
    *(uint8_t*)0x7fff001fedd3 = t614;
    *(uint8_t*)0x7fff001fedd2 = t615;
    *(uint8_t*)0x7fff001fedd1 = t616;
    *(uint64_t*)0x7fff001fedd0 = v3731;

    // 0x180c1ce92: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t617;
    *(uint8_t*)0x7fff001fedc6 = t618;
    *(uint8_t*)0x7fff001fedc5 = t619;
    *(uint8_t*)0x7fff001fedc4 = t620;
    *(uint8_t*)0x7fff001fedc3 = t621;
    *(uint8_t*)0x7fff001fedc2 = t622;
    *(uint8_t*)0x7fff001fedc1 = t623;
    *(uint64_t*)0x7fff001fedc0 = v3771;

    // 0x180c1ce9a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3791;

    // 0x180c1cec9: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t624;
    *(uint8_t*)0x7fff001fed3e = t625;
    *(uint8_t*)0x7fff001fed3d = t626;
    *(uint8_t*)0x7fff001fed3c = t627;
    *(uint8_t*)0x7fff001fed3b = t628;
    *(uint8_t*)0x7fff001fed3a = t629;
    *(uint8_t*)0x7fff001fed39 = t630;
    *(uint64_t*)0x7fff001fed38 = v3582;

    // 0x180c1cf07: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t631;
    *(uint8_t*)0x7fff001fedde = t632;
    *(uint8_t*)0x7fff001feddd = t633;
    *(uint8_t*)0x7fff001feddc = t634;
    *(uint8_t*)0x7fff001feddb = t635;
    *(uint8_t*)0x7fff001fedda = t636;
    *(uint8_t*)0x7fff001fedd9 = t637;
    *(uint64_t*)0x7fff001fedd8 = v3923;

    // 0x180c1cf3c: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v3987;

    // 0x180c1cf4d: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t638;
    *(uint8_t*)0x7fff001fecb6 = t639;
    *(uint8_t*)0x7fff001fecb5 = t640;
    *(uint8_t*)0x7fff001fecb4 = t641;
    *(uint8_t*)0x7fff001fecb3 = t642;
    *(uint8_t*)0x7fff001fecb2 = t643;
    *(uint8_t*)0x7fff001fecb1 = t644;
    *(uint64_t*)0x7fff001fecb0 = v4016;

    // 0x180c1cf78: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc216b1a4619d4f5e;

    // 0x180c1d032: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3572;

    // 0x180c1d04a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4305;

    // 0x180c1d069: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4086;

    // 0x180c1d09f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe471d6b10e58a9e6;

    // 0x180c1d0a2: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3871;

    // 0x180c1d0ac: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4430;

    // 0x180c1d0b7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t645;
    *(uint8_t*)0x7fff001fed16 = t646;
    *(uint8_t*)0x7fff001fed15 = t647;
    *(uint8_t*)0x7fff001fed14 = t648;
    *(uint8_t*)0x7fff001fed13 = t649;
    *(uint8_t*)0x7fff001fed12 = t650;
    *(uint8_t*)0x7fff001fed11 = t651;
    *(uint64_t*)0x7fff001fed10 = v4443;

    // 0x180c1d0c2: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4456;

    // 0x180c1d0d0: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t652;
    *(uint8_t*)0x7fff001fed0e = t653;
    *(uint8_t*)0x7fff001fed0d = t654;
    *(uint8_t*)0x7fff001fed0c = t655;
    *(uint8_t*)0x7fff001fed0b = t656;
    *(uint8_t*)0x7fff001fed0a = t657;
    *(uint8_t*)0x7fff001fed09 = t658;
    *(uint64_t*)0x7fff001fed08 = v4469;

    // 0x180c1d0de: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v4482;

    // 0x180c1d0ec: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t659;
    *(uint8_t*)0x7fff001fecc6 = t660;
    *(uint8_t*)0x7fff001fecc5 = t661;
    *(uint8_t*)0x7fff001fecc4 = t662;
    *(uint8_t*)0x7fff001fecc3 = t663;
    *(uint8_t*)0x7fff001fecc2 = t664;
    *(uint8_t*)0x7fff001fecc1 = t665;
    *(uint64_t*)0x7fff001fecc0 = v4495;

    // 0x180c1d0fa: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4508;

    // 0x180c1d108: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t666;
    *(uint8_t*)0x7fff001fecce = t667;
    *(uint8_t*)0x7fff001feccd = t668;
    *(uint8_t*)0x7fff001feccc = t669;
    *(uint8_t*)0x7fff001feccb = t670;
    *(uint8_t*)0x7fff001fecca = t671;
    *(uint8_t*)0x7fff001fecc9 = t672;
    *(uint64_t*)0x7fff001fecc8 = v4521;

    // 0x180c1d10f: mov eax, dword ptr [rsi + 0x178]
    *(bytes<0>*)<sym> = t673;

    // 0x180c1d115: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t674;
    *(uint8_t*)0x7fff001fed06 = t675;
    *(uint8_t*)0x7fff001fed05 = t676;
    *(uint8_t*)0x7fff001fed04 = t677;
    *(uint8_t*)0x7fff001fed03 = t542;
    *(uint8_t*)0x7fff001fed02 = t543;
    *(uint8_t*)0x7fff001fed01 = t544;
    *(uint64_t*)0x7fff001fed00 = v4535;

    // 0x180c1d123: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v4548;

    // 0x180c1d14e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4575;

    // 0x180c1d184: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v4646;

    // 0x180c1d191: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v4322;

    // 0x180c1d1a9: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4703;

    // 0x180c1d1cc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4749;

    // 0x180c1d1e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t678;
    *(uint8_t*)0x7fff001fedee = t679;
    *(uint8_t*)0x7fff001feded = t680;
    *(uint8_t*)0x7fff001fedec = t681;
    *(uint8_t*)0x7fff001fedeb = t682;
    *(uint8_t*)0x7fff001fedea = t683;
    *(uint8_t*)0x7fff001fede9 = t684;
    *(uint64_t*)0x7fff001fede8 = v4776;

    // 0x180c1d2e1: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4567;

    // 0x180c1d2fc: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180c1d307: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d320: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5193;

    // 0x180c1d40d: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v5478;

    // 0x180c1d416: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v5212;

    // 0x180c1d422: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d461: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d467: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d486: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5662;

    // 0x180c1d4a0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5688;

    // 0x180c1d4bd: mov dword ptr [rbp - 0xb4], eax
    *(uint32_t*)0x7fff001fed7c = 0x63;

    // 0x180c1d4dc: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x180c1d4e4: test ecx, ecx
    *(bytes<0>*)<sym> = 0x7ffc0;

    // 0x180c1d4ea: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x63;

    // 0x180c1d4f1: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfff80201;

    // 0x180c1d52d: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5876;

    // 0x180c1d537: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t685;
    *(uint8_t*)0x7fff001fedf6 = t686;
    *(uint8_t*)0x7fff001fedf5 = t687;
    *(uint8_t*)0x7fff001fedf4 = t688;
    *(uint8_t*)0x7fff001fedf3 = t689;
    *(uint8_t*)0x7fff001fedf2 = t690;
    *(uint8_t*)0x7fff001fedf1 = t691;
    *(uint64_t*)0x7fff001fedf0 = v5942;

    // 0x180c1d564: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6008;

    // 0x180c1d56c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6026;

    // 0x180c1d570: movzx eax, cl
    *(bytes<0>*)<sym> = t692;
    *(bytes<0>*)<sym> = t693;

    // 0x180c1d576: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t694;
    *(uint8_t*)0x7fff001fedc6 = t695;
    *(uint8_t*)0x7fff001fedc5 = t696;
    *(uint8_t*)0x7fff001fedc4 = t697;
    *(uint8_t*)0x7fff001fedc3 = t698;
    *(uint8_t*)0x7fff001fedc2 = t699;
    *(uint8_t*)0x7fff001fedc1 = t700;
    *(uint64_t*)0x7fff001fedc0 = v6048;

    // 0x180c1d589: mov eax, esi
    *(bytes<0>*)<sym> = t701;

    // 0x180c1d592: or eax, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x180c1d594: lea r9d, [rsi + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x180c1d59e: sub r9d, eax
    *(bytes<0>*)<sym> = t704;

    // 0x180c1d5b2: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcb = 0x17;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x2d;
    *(uint64_t*)0x7fff001fedc8 = v6110;

    // 0x180c1d5be: mov edi, esi
    *(bytes<0>*)<sym> = t701;

    // 0x180c1d5c0: and edi, ebx
    *(bytes<0>*)<sym> = t705;

    // 0x180c1d5c2: and edx, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x180c1d5c4: and r9d, ebx
    *(bytes<0>*)<sym> = t707;

    // 0x180c1d5d1: mov r11d, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x180c1d5d4: and r11d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x180c1d5e1: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t710;

    // 0x180c1d5e5: or ecx, r13d
    *(bytes<0>*)<sym> = t711;

    // 0x180c1d5ea: cmp edi, edx
    *(bytes<0>*)<sym> = t712;

    // 0x180c1d5f3: cmp r9d, edx
    *(bytes<0>*)<sym> = t713;

    // 0x180c1d5fa: add r8d, esi
    *(bytes<0>*)<sym> = t714;

    // 0x180c1d600: and edx, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x180c1d602: sub r8d, ecx
    *(bytes<0>*)<sym> = t716;

    // 0x180c1d605: sub r8d, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x180c1d608: and ebx, r8d
    *(bytes<0>*)<sym> = t718;

    // 0x180c1d61d: mov r8d, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x180c1d620: or r8d, edi
    *(bytes<0>*)<sym> = t720;

    // 0x180c1d625: cmp r11d, edx
    *(bytes<0>*)<sym> = t721;

    // 0x180c1d62b: add r13d, esi
    *(bytes<0>*)<sym> = t722;

    // 0x180c1d631: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t723;

    // 0x180c1d63c: and r11d, esi
    *(bytes<0>*)<sym> = t724;

    // 0x180c1d63f: or r11d, eax
    *(bytes<0>*)<sym> = t725;

    // 0x180c1d644: cmp ebx, edx
    *(bytes<0>*)<sym> = t726;

    // 0x180c1d649: add ecx, r14d
    *(bytes<0>*)<sym> = t727;

    // 0x180c1d64c: neg ecx
    *(bytes<0>*)<sym> = t728;

    // 0x180c1d650: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t729;

    // 0x180c1d659: and edx, r14d
    *(bytes<0>*)<sym> = t730;

    // 0x180c1d65c: or edx, eax
    *(bytes<0>*)<sym> = t731;

    // 0x180c1d65e: add edx, r8d
    *(bytes<0>*)<sym> = t732;

    // 0x180c1d661: add r10d, edi
    *(bytes<0>*)<sym> = t733;

    // 0x180c1d664: add r10d, r11d
    *(bytes<0>*)<sym> = t734;

    // 0x180c1d667: sub r10d, edx
    *(bytes<0>*)<sym> = t735;

    // 0x180c1d69a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t736;
    *(uint8_t*)0x7fff001fedd6 = t737;
    *(uint8_t*)0x7fff001fedd5 = t738;
    *(uint8_t*)0x7fff001fedd4 = t739;
    *(uint8_t*)0x7fff001fedd3 = t740;
    *(uint8_t*)0x7fff001fedd2 = t741;
    *(uint8_t*)0x7fff001fedd1 = t742;
    *(uint64_t*)0x7fff001fedd0 = v6518;

    // 0x180c1d6a4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t743;
    *(uint8_t*)0x7fff001fedde = t744;
    *(uint8_t*)0x7fff001feddd = t745;
    *(uint8_t*)0x7fff001feddc = t746;
    *(uint8_t*)0x7fff001feddb = t747;
    *(uint8_t*)0x7fff001fedda = t748;
    *(uint8_t*)0x7fff001fedd9 = t749;
    *(uint64_t*)0x7fff001fedd8 = v6507;

    // 0x180c1d719: cmp esi, edx
    *(bytes<0>*)<sym> = 0x63;

    // 0x180c1d720: cmp r12d, esi
    *(bytes<0>*)<sym> = 0xffff001d;

    // 0x180c1d745: cmp dword ptr [rbp - 0xb4], 0x63
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d763: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c1d771: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t750;
    *(uint8_t*)0x7fff001fee46 = t751;
    *(uint8_t*)0x7fff001fee45 = t752;
    *(uint8_t*)0x7fff001fee44 = t753;
    *(uint8_t*)0x7fff001fee43 = t754;
    *(uint8_t*)0x7fff001fee42 = t755;
    *(uint8_t*)0x7fff001fee41 = t756;
    *(uint64_t*)0x7fff001fee40 = v6809;

    // 0x180c1d774: mov qword ptr [rsi + 8], r15
    *(uint8_t*)0x7fff001fee4f = t757;
    *(uint8_t*)0x7fff001fee4e = t758;
    *(uint8_t*)0x7fff001fee4d = t759;
    *(uint8_t*)0x7fff001fee4c = t760;
    *(uint8_t*)0x7fff001fee4b = t761;
    *(uint8_t*)0x7fff001fee4a = t762;
    *(uint8_t*)0x7fff001fee49 = t763;
    *(uint64_t*)0x7fff001fee48 = v6129;

    // 0x180c1d7d4: mov qword ptr [r8 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t764;
    *(uint8_t*)0x7fff001fee7e = t765;
    *(uint8_t*)0x7fff001fee7d = t766;
    *(uint8_t*)0x7fff001fee7c = t767;
    *(uint8_t*)0x7fff001fee7b = t768;
    *(uint8_t*)0x7fff001fee7a = t769;
    *(uint8_t*)0x7fff001fee79 = t770;
    *(uint64_t*)0x7fff001fee78 = v6944;

    // 0x180c1d841: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v7045;

    // 0x180c1d86e: mov qword ptr [r8 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t771;
    *(uint8_t*)0x7fff001feebe = t772;
    *(uint8_t*)0x7fff001feebd = t773;
    *(uint8_t*)0x7fff001feebc = t774;
    *(uint8_t*)0x7fff001feebb = t775;
    *(uint8_t*)0x7fff001feeba = t776;
    *(uint8_t*)0x7fff001feeb9 = t777;
    *(uint64_t*)0x7fff001feeb8 = v7127;

    // 0x180c1d92e: mov qword ptr [r9 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t778;
    *(uint8_t*)0x7fff001feec6 = t779;
    *(uint8_t*)0x7fff001feec5 = t780;
    *(uint8_t*)0x7fff001feec4 = t781;
    *(uint8_t*)0x7fff001feec3 = t782;
    *(uint8_t*)0x7fff001feec2 = t783;
    *(uint8_t*)0x7fff001feec1 = t784;
    *(uint64_t*)0x7fff001feec0 = v7381;

    // 0x180c1d987: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t785;
    *(uint8_t*)0x7fff001fee2e = t786;
    *(uint8_t*)0x7fff001fee2d = t787;
    *(uint8_t*)0x7fff001fee2c = t788;
    *(uint8_t*)0x7fff001fee2b = t789;
    *(uint8_t*)0x7fff001fee2a = t790;
    *(uint8_t*)0x7fff001fee29 = t791;
    *(uint64_t*)0x7fff001fee28 = v7469;

    // 0x180c1d9cf: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v7533;

    // 0x180c1d9f5: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6564;

    // 0x180c1da0a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7593;

    // 0x180c1da1f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7620;

    // 0x180c1da37: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7653;

    // 0x180c1da5a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7696;

    // 0x180c1da76: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v7733;

    // 0x180c1db05: mov qword ptr [rdi + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v7867;

    // 0x180c1db51: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v7939;

    // 0x180c1db5f: mov qword ptr [rdi + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t792;
    *(uint8_t*)0x7fff001feefe = t793;
    *(uint8_t*)0x7fff001feefd = t794;
    *(uint8_t*)0x7fff001feefc = t795;
    *(uint8_t*)0x7fff001feefb = t796;
    *(uint8_t*)0x7fff001feefa = t797;
    *(uint8_t*)0x7fff001feef9 = t798;
    *(uint64_t*)0x7fff001feef8 = v7963;

    // 0x180c1dbf0: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t799;
    *(uint8_t*)0x7fff001fef0e = t800;
    *(uint8_t*)0x7fff001fef0d = t801;
    *(uint8_t*)0x7fff001fef0c = t802;
    *(uint8_t*)0x7fff001fef0b = t803;
    *(uint8_t*)0x7fff001fef0a = t804;
    *(uint8_t*)0x7fff001fef09 = t805;
    *(uint64_t*)0x7fff001fef08 = v8117;

    // 0x180c1dc54: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t806;
    *(uint8_t*)0x7fff001fef36 = t807;
    *(uint8_t*)0x7fff001fef35 = t808;
    *(uint8_t*)0x7fff001fef34 = t809;
    *(uint8_t*)0x7fff001fef33 = t810;
    *(uint8_t*)0x7fff001fef32 = t811;
    *(uint8_t*)0x7fff001fef31 = t812;
    *(uint64_t*)0x7fff001fef30 = v8226;

    // 0x180c1dc71: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v8261;

    // 0x180c1dcb4: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t813;
    *(uint8_t*)0x7fff001fef66 = t814;
    *(uint8_t*)0x7fff001fef65 = t815;
    *(uint8_t*)0x7fff001fef64 = t816;
    *(uint8_t*)0x7fff001fef63 = t817;
    *(uint8_t*)0x7fff001fef62 = t818;
    *(uint8_t*)0x7fff001fef61 = t819;
    *(uint64_t*)0x7fff001fef60 = v8326;

    // 0x180c1dd0f: mov qword ptr [r12 + 0x170], r9
    *(uint64_t*)0x7fff001fefb0 = v8455;

    // 0x180c1dd47: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t820;
    *(uint8_t*)0x7fff001fee2e = t821;
    *(uint8_t*)0x7fff001fee2d = t822;
    *(uint8_t*)0x7fff001fee2c = t823;
    *(uint8_t*)0x7fff001fee2b = t824;
    *(uint8_t*)0x7fff001fee2a = t825;
    *(uint8_t*)0x7fff001fee29 = t826;
    *(uint64_t*)0x7fff001fee28 = v8507;

    // 0x180c1ddf0: mov qword ptr [r12 + 0x190], r10
    *(uint64_t*)0x7fff001fefd0 = v8695;

    // 0x180c1de13: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t827;
    *(uint8_t*)0x7fff001fefde = t828;
    *(uint8_t*)0x7fff001fefdd = t829;
    *(uint8_t*)0x7fff001fefdc = t830;
    *(uint8_t*)0x7fff001fefdb = t831;
    *(uint8_t*)0x7fff001fefda = t832;
    *(uint8_t*)0x7fff001fefd9 = t833;
    *(uint64_t*)0x7fff001fefd8 = v8742;

    // 0x180c1de2e: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8779;

    // 0x1803b7cd7: call 0x180037f00
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x1803b7cdc;

    // 0x180037f00: push r15
    *(uint8_t*)0x7fff001feff7 = t834;
    *(uint8_t*)0x7fff001feff6 = t835;
    *(uint8_t*)0x7fff001feff5 = t836;
    *(uint8_t*)0x7fff001feff4 = t837;
    *(uint8_t*)0x7fff001feff3 = t838;
    *(uint8_t*)0x7fff001feff2 = t839;
    *(uint8_t*)0x7fff001feff1 = t840;
    *(uint64_t*)0x7fff001feff0 = v8904;

    // 0x180037f02: push r14
    *(uint8_t*)0x7fff001fefef = t841;
    *(uint8_t*)0x7fff001fefee = t842;
    *(uint8_t*)0x7fff001fefed = t843;
    *(uint8_t*)0x7fff001fefec = t844;
    *(uint8_t*)0x7fff001fefeb = t845;
    *(uint8_t*)0x7fff001fefea = t846;
    *(uint8_t*)0x7fff001fefe9 = t847;
    *(uint64_t*)0x7fff001fefe8 = v8908;

    // 0x180037f04: push r13
    *(uint8_t*)0x7fff001fefe7 = t848;
    *(uint8_t*)0x7fff001fefe6 = t849;
    *(uint8_t*)0x7fff001fefe5 = t850;
    *(uint8_t*)0x7fff001fefe4 = t851;
    *(uint8_t*)0x7fff001fefe3 = t852;
    *(uint8_t*)0x7fff001fefe2 = t853;
    *(uint8_t*)0x7fff001fefe1 = t854;
    *(uint64_t*)0x7fff001fefe0 = v8928;

    // 0x180037f06: push r12
    *(uint64_t*)0x7fff001fefd8 = v8918;

    // 0x180037f08: push rsi
    *(uint8_t*)0x7fff001fefd7 = t855;
    *(uint8_t*)0x7fff001fefd6 = t856;
    *(uint8_t*)0x7fff001fefd5 = t857;
    *(uint8_t*)0x7fff001fefd4 = t858;
    *(uint8_t*)0x7fff001fefd3 = t859;
    *(uint8_t*)0x7fff001fefd2 = t860;
    *(uint8_t*)0x7fff001fefd1 = t861;
    *(uint64_t*)0x7fff001fefd0 = v8924;

    // 0x180037f09: push rdi
    *(uint8_t*)0x7fff001fefcf = t862;
    *(uint8_t*)0x7fff001fefce = t863;
    *(uint8_t*)0x7fff001fefcd = t864;
    *(uint8_t*)0x7fff001fefcc = t865;
    *(uint8_t*)0x7fff001fefcb = t866;
    *(uint8_t*)0x7fff001fefca = t867;
    *(uint8_t*)0x7fff001fefc9 = t868;
    *(uint64_t*)0x7fff001fefc8 = v8882;

    // 0x180037f0a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t869;
    *(uint8_t*)0x7fff001fefc6 = t870;
    *(uint8_t*)0x7fff001fefc5 = t871;
    *(uint8_t*)0x7fff001fefc4 = t872;
    *(uint8_t*)0x7fff001fefc3 = t873;
    *(uint8_t*)0x7fff001fefc2 = t874;
    *(uint8_t*)0x7fff001fefc1 = t875;
    *(uint64_t*)0x7fff001fefc0 = v8938;

    // 0x180037f0b: push rbx
    *(uint8_t*)0x7fff001fefbf = t876;
    *(uint8_t*)0x7fff001fefbe = t877;
    *(uint8_t*)0x7fff001fefbd = t878;
    *(uint8_t*)0x7fff001fefbc = t879;
    *(uint8_t*)0x7fff001fefbb = t880;
    *(uint8_t*)0x7fff001fefba = t881;
    *(uint8_t*)0x7fff001fefb9 = t882;
    *(uint64_t*)0x7fff001fefb8 = v8916;

    // 0x180037f8c: mov dword ptr [rsp + 0x6c], edx
    *(uint8_t*)0x7fff001fef7f = t883;
    *(uint8_t*)0x7fff001fef7e = t884;
    *(uint8_t*)0x7fff001fef7d = t885;
    *(uint8_t*)0x7fff001fef7c = t886;
    *(uint32_t*)0x7fff001fef7c = t887;

    // 0x180037f90: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fefa7 = t888;
    *(uint8_t*)0x7fff001fefa6 = t889;
    *(uint8_t*)0x7fff001fefa5 = t890;
    *(uint8_t*)0x7fff001fefa4 = t891;
    *(uint8_t*)0x7fff001fefa3 = t892;
    *(uint8_t*)0x7fff001fefa2 = t893;
    *(uint8_t*)0x7fff001fefa1 = t894;
    *(uint64_t*)0x7fff001fefa0 = v9128;

    // 0x180037f98: mov dword ptr [rsp + 0x68], 0
    *(uint32_t*)0x7fff001fef78 = 0x0;

    // 0x180037fb1: xor ecx, 0x11230da8
    *(bytes<0>*)<sym> = t895;

    // 0x180037fb7: mov dword ptr [rsp + 0xa4], ecx
    *(uint8_t*)0x7fff001fefb7 = t896;
    *(uint8_t*)0x7fff001fefb6 = t897;
    *(uint8_t*)0x7fff001fefb5 = t898;
    *(uint8_t*)0x7fff001fefb4 = t899;
    *(uint32_t*)0x7fff001fefb4 = v9221;

    // 0x180037fbe: cmp qword ptr [rsp + 0x90], 0
    *(bytes<0>*)<sym> = v9128;

    // 0x180037fd0: mov qword ptr [rsp + 0x80], 0
    *(uint64_t*)0x7fff001fef90 = 0x0;

    // 0x180037fea: xor edi, 0x3e988efd
    *(bytes<0>*)<sym> = t900;

    // 0x180037ff0: mov dword ptr [rsp + 0x4c], edi
    *(uint8_t*)0x7fff001fef5f = t901;
    *(uint8_t*)0x7fff001fef5e = t902;
    *(uint8_t*)0x7fff001fef5d = t903;
    *(uint8_t*)0x7fff001fef5c = t904;
    *(uint32_t*)0x7fff001fef5c = v9262;

    // 0x1803b7ce4: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1803b7ce9;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t905;
    *(uint8_t*)0x7fff001fee4e = t906;
    *(uint8_t*)0x7fff001fee4d = t907;
    *(uint8_t*)0x7fff001fee4c = t908;
    *(uint8_t*)0x7fff001fee4b = t909;
    *(uint8_t*)0x7fff001fee4a = t910;
    *(uint8_t*)0x7fff001fee49 = t911;
    *(uint64_t*)0x7fff001fee48 = v9294;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9278;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9363;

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
    *(uint8_t*)0x7fff001fee7f = t888;
    *(uint8_t*)0x7fff001fee7e = t889;
    *(uint8_t*)0x7fff001fee7d = t890;
    *(uint8_t*)0x7fff001fee7c = t891;
    *(uint8_t*)0x7fff001fee7b = t892;
    *(uint8_t*)0x7fff001fee7a = t893;
    *(uint8_t*)0x7fff001fee79 = t894;
    *(uint64_t*)0x7fff001fee78 = v9128;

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
    *(uint64_t*)0x7fff001fee28 = v9377;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t912;
    *(uint8_t*)0x7fff001fee26 = t913;
    *(uint8_t*)0x7fff001fee25 = t914;
    *(uint8_t*)0x7fff001fee24 = t915;
    *(uint8_t*)0x7fff001fee23 = t916;
    *(uint8_t*)0x7fff001fee22 = t917;
    *(uint8_t*)0x7fff001fee21 = t918;
    *(uint64_t*)0x7fff001fee20 = v9288;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9488;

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
    *(uint8_t*)0x7fff001feebf = t919;
    *(uint8_t*)0x7fff001feebe = t920;
    *(uint8_t*)0x7fff001feebd = t921;
    *(uint8_t*)0x7fff001feebc = t922;
    *(uint8_t*)0x7fff001feebb = t896;
    *(uint8_t*)0x7fff001feeba = t897;
    *(uint8_t*)0x7fff001feeb9 = t898;
    *(uint64_t*)0x7fff001feeb8 = v9222;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t923;
    *(uint8_t*)0x7fff001feec6 = t924;
    *(uint8_t*)0x7fff001feec5 = t925;
    *(uint8_t*)0x7fff001feec4 = t926;
    *(uint8_t*)0x7fff001feec3 = t883;
    *(uint8_t*)0x7fff001feec2 = t884;
    *(uint8_t*)0x7fff001feec1 = t885;
    *(uint64_t*)0x7fff001feec0 = v8898;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8900;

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
    *(uint8_t*)0x7fff001feee7 = t927;
    *(uint8_t*)0x7fff001feee6 = t928;
    *(uint8_t*)0x7fff001feee5 = t929;
    *(uint8_t*)0x7fff001feee4 = t930;
    *(uint8_t*)0x7fff001feee3 = t931;
    *(uint8_t*)0x7fff001feee2 = t932;
    *(uint8_t*)0x7fff001feee1 = t933;
    *(uint64_t*)0x7fff001feee0 = v9309;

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
    *(uint8_t*)0x7fff001feeff = t934;
    *(uint8_t*)0x7fff001feefe = t935;
    *(uint8_t*)0x7fff001feefd = t936;
    *(uint8_t*)0x7fff001feefc = t937;
    *(uint8_t*)0x7fff001feefb = t938;
    *(uint8_t*)0x7fff001feefa = t939;
    *(uint8_t*)0x7fff001feef9 = t940;
    *(uint64_t*)0x7fff001feef8 = v9306;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9504;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9652;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t941;
    *(uint8_t*)0x7fff001fef0e = t942;
    *(uint8_t*)0x7fff001fef0d = t943;
    *(uint8_t*)0x7fff001fef0c = t944;
    *(uint8_t*)0x7fff001fef0b = t945;
    *(uint8_t*)0x7fff001fef0a = t946;
    *(uint8_t*)0x7fff001fef09 = t947;
    *(uint64_t*)0x7fff001fef08 = v9094;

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
    *(uint8_t*)0x7fff001fef37 = t948;
    *(uint8_t*)0x7fff001fef36 = t949;
    *(uint8_t*)0x7fff001fef35 = t950;
    *(uint8_t*)0x7fff001fef34 = t951;
    *(uint8_t*)0x7fff001fef33 = t952;
    *(uint8_t*)0x7fff001fef32 = t953;
    *(uint8_t*)0x7fff001fef31 = t954;
    *(uint64_t*)0x7fff001fef30 = v9501;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9300;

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
    *(uint8_t*)0x7fff001fef67 = t955;
    *(uint8_t*)0x7fff001fef66 = t956;
    *(uint8_t*)0x7fff001fef65 = t957;
    *(uint8_t*)0x7fff001fef64 = t958;
    *(uint8_t*)0x7fff001fef63 = t959;
    *(uint8_t*)0x7fff001fef62 = t960;
    *(uint8_t*)0x7fff001fef61 = t961;
    *(uint64_t*)0x7fff001fef60 = v9297;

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
    *(uint8_t*)0x7fff001fef7f = t962;
    *(uint8_t*)0x7fff001fef7e = t963;
    *(uint8_t*)0x7fff001fef7d = t964;
    *(uint8_t*)0x7fff001fef7c = t965;
    *(uint8_t*)0x7fff001fef7b = t966;
    *(uint8_t*)0x7fff001fef7a = t967;
    *(uint8_t*)0x7fff001fef79 = t968;
    *(uint64_t*)0x7fff001fef78 = v9303;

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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9665;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t969;
    *(uint8_t*)0x7fff001fefbe = t970;
    *(uint8_t*)0x7fff001fefbd = t971;
    *(uint8_t*)0x7fff001fefbc = t972;
    *(uint8_t*)0x7fff001fefbb = t973;
    *(uint8_t*)0x7fff001fefba = t974;
    *(uint8_t*)0x7fff001fefb9 = t975;
    *(uint64_t*)0x7fff001fefb8 = v9291;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8942;

    // 0x1803b7cf3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9931;

    // 0x1801c24d8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xe8;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0xa2;
    *(uint8_t*)0x7fff001fee44 = 0xc3;
    *(uint8_t*)0x7fff001fee43 = 0xbb;
    *(uint8_t*)0x7fff001fee42 = 0x47;
    *(uint8_t*)0x7fff001fee41 = 0xaf;
    *(uint64_t*)0x7fff001fee40 = v9964;

    // 0x1801c24e9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x62;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0x30;
    *(uint8_t*)0x7fff001fefdc = 0x7a;
    *(uint8_t*)0x7fff001fefdb = 0xcd;
    *(uint8_t*)0x7fff001fefda = 0x6c;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v9985;

    // 0x180808453: push rbp
    *(uint8_t*)0x7fff001fee37 = t969;
    *(uint8_t*)0x7fff001fee36 = t970;
    *(uint8_t*)0x7fff001fee35 = t971;
    *(uint8_t*)0x7fff001fee34 = t972;
    *(uint8_t*)0x7fff001fee33 = t973;
    *(uint8_t*)0x7fff001fee32 = t974;
    *(uint8_t*)0x7fff001fee31 = t975;
    *(uint64_t*)0x7fff001fee30 = v9291;

    // 0x180808483: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10054;

    // 0x180808512: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v10216;

    // 0x18080851f: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x180808532: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10147;

    // 0x180808568: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v10316;

    // 0x1808085b6: mov qword ptr [rbp - 0x410], rax
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v10414;

    // 0x180808630: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808636: mov dword ptr [rbp - 0x23c], ebx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1;
    *(uint32_t*)0x7fff001febf4 = 0x1;

    // 0x18080867c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808687: mov byte ptr [rbp - 0x1c], r14b
    *(uint8_t*)0x7fff001fee14 = 0x1;

    // 0x180808698: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v10443;

    // 0x1808086d0: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808086db: mov dword ptr [rbp - 0x238], ebx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x1808086e1: setne byte ptr [rbp - 0x34]
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x1808086ec: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10779;

    // 0x180808700: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x62;
    *(uint8_t*)0x7fff001fed96 = 0x56;
    *(uint8_t*)0x7fff001fed95 = 0x30;
    *(uint8_t*)0x7fff001fed94 = 0x7a;
    *(uint8_t*)0x7fff001fed93 = 0xcd;
    *(uint8_t*)0x7fff001fed92 = 0x6c;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v10050;

    // 0x180808707: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf3f7ab72486a6a3f;

    // 0x18080870e: mov qword ptr [rbp - 0x430], rdi
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v10829;

    // 0x180808721: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf3f7ab72486a6a40;

    // 0x180808749: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10859;

    // 0x180808753: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v10922;

    // 0x18080875f: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = t976;
    *(uint8_t*)0x7fff001fea16 = t977;
    *(uint8_t*)0x7fff001fea15 = t978;
    *(uint8_t*)0x7fff001fea14 = t979;
    *(uint8_t*)0x7fff001fea13 = t980;
    *(uint8_t*)0x7fff001fea12 = t981;
    *(uint8_t*)0x7fff001fea11 = t982;
    *(uint64_t*)0x7fff001fea10 = v10941;

    // 0x18080877a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t983;
    *(uint8_t*)0x7fff001febd6 = t984;
    *(uint8_t*)0x7fff001febd5 = t985;
    *(uint8_t*)0x7fff001febd4 = t986;
    *(uint8_t*)0x7fff001febd3 = t987;
    *(uint8_t*)0x7fff001febd2 = t988;
    *(uint8_t*)0x7fff001febd1 = t989;
    *(uint64_t*)0x7fff001febd0 = v10956;

    // 0x180808785: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t990;
    *(uint8_t*)0x7fff001fed0e = t991;
    *(uint8_t*)0x7fff001fed0d = t992;
    *(uint8_t*)0x7fff001fed0c = t993;
    *(uint8_t*)0x7fff001fed0b = t994;
    *(uint8_t*)0x7fff001fed0a = t995;
    *(uint8_t*)0x7fff001fed09 = t996;
    *(uint64_t*)0x7fff001fed08 = v10975;

    // 0x1808087a8: mov qword ptr [rbp - 0x208], rcx
    *(uint64_t*)0x7fff001fec28 = v11003;

    // 0x1808087b7: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v11025;

    // 0x1808087c6: mov qword ptr [rbp - 0x488], rdi
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v11045;

    // 0x1808087fc: cmp rcx, 1
    *(bytes<0>*)<sym> = t997;

    // 0x180808800: adc r8d, -1
    *(bytes<0>*)<sym> = t998;

    // 0x180808804: sub r8d, eax
    *(bytes<0>*)<sym> = t999;

    // 0x18080880a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t1000;

    // 0x18080880d: adc r8d, 0
    *(bytes<0>*)<sym> = t1001;

    // 0x180808828: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t1002;
    *(uint8_t*)0x7fff001fed9e = t1003;
    *(uint8_t*)0x7fff001fed9d = t1004;
    *(uint8_t*)0x7fff001fed9c = t1005;
    *(uint8_t*)0x7fff001fed9b = t1006;
    *(uint8_t*)0x7fff001fed9a = t1007;
    *(uint8_t*)0x7fff001fed99 = t1008;
    *(uint64_t*)0x7fff001fed98 = v11159;

    // 0x18080887d: xor edi, r8d
    *(bytes<0>*)<sym> = t1009;

    // 0x1808088c0: xor edi, 0xc62b472a
    *(bytes<0>*)<sym> = t1010;

    // 0x1808088c6: lea r11d, [rdi - 0xfb6dd1d]
    *(bytes<0>*)<sym> = t1011;

    // 0x1808088d0: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t1012;

    // 0x1808088dd: mov ecx, r9d
    *(bytes<0>*)<sym> = t1013;

    // 0x1808088e0: mov edx, r9d
    *(bytes<0>*)<sym> = t1013;

    // 0x1808088e7: add esi, 0xf04922e3
    *(bytes<0>*)<sym> = t1014;

    // 0x1808088f6: mov ebx, ecx
    *(bytes<0>*)<sym> = t1015;

    // 0x180808904: shr r14d, 0xd
    *(bytes<0>*)<sym> = t1016;

    // 0x180808910: and r10d, eax
    *(bytes<0>*)<sym> = t1017;

    // 0x180808917: and r11d, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x18080891a: and esi, eax
    *(bytes<0>*)<sym> = t1019;

    // 0x18080891e: cmp r11w, si
    *(bytes<0>*)<sym> = t1020;

    // 0x180808926: add r9d, edi
    *(bytes<0>*)<sym> = t1021;

    // 0x180808929: add r14d, r9d
    *(bytes<0>*)<sym> = t1022;

    // 0x18080892f: and r11d, eax
    *(bytes<0>*)<sym> = t1023;

    // 0x180808932: cmp r10w, r11w
    *(bytes<0>*)<sym> = t1024;

    // 0x18080893a: test r9d, 0x1fff
    *(bytes<0>*)<sym> = t1025;

    // 0x18080894e: mov r9d, edi
    *(bytes<0>*)<sym> = t1026;

    // 0x18080895c: mov r10d, r9d
    *(bytes<0>*)<sym> = t1027;

    // 0x18080895f: lea r8d, [r9 + rdx]
    *(bytes<0>*)<sym> = t1028;

    // 0x18080897a: cmp r10b, bl
    *(bytes<0>*)<sym> = t1029;

    // 0x180808980: mov ebx, ecx
    *(bytes<0>*)<sym> = t1030;

    // 0x180808984: cmp r11b, r10b
    *(bytes<0>*)<sym> = t1031;

    // 0x18080898d: cmp r11b, r8b
    *(bytes<0>*)<sym> = t1032;

    // 0x180808998: shl r14d, 0xd
    *(bytes<0>*)<sym> = t1033;

    // 0x18080899c: or r14d, esi
    *(bytes<0>*)<sym> = t1034;

    // 0x18080899f: movzx edx, dil
    *(bytes<0>*)<sym> = t1035;
    *(bytes<0>*)<sym> = t1036;

    // 0x1808089a3: shl edx, 0x1a
    *(bytes<0>*)<sym> = t1037;

    // 0x1808089ab: and r14d, eax
    *(bytes<0>*)<sym> = t1038;

    // 0x1808089ae: or r14d, edx
    *(bytes<0>*)<sym> = t1039;

    // 0x1808089b1: mov qword ptr [rbp - 0x468], r14
    *(uint8_t*)0x7fff001fe9cf = t1040;
    *(uint8_t*)0x7fff001fe9ce = t1041;
    *(uint8_t*)0x7fff001fe9cd = t1042;
    *(uint8_t*)0x7fff001fe9cc = t1043;
    *(uint8_t*)0x7fff001fe9cb = t1044;
    *(uint8_t*)0x7fff001fe9ca = t1045;
    *(uint8_t*)0x7fff001fe9c9 = t1046;
    *(uint64_t*)0x7fff001fe9c8 = v11797;

    // 0x1808089b8: shr r14d, cl
    *(bytes<0>*)<sym> = t1047;

    // 0x1808089bb: mov qword ptr [rbp - 0x3e8], r14
    *(uint8_t*)0x7fff001fea4f = t1048;
    *(uint8_t*)0x7fff001fea4e = t1049;
    *(uint8_t*)0x7fff001fea4d = t1050;
    *(uint8_t*)0x7fff001fea4c = t1051;
    *(uint8_t*)0x7fff001fea4b = t1052;
    *(uint8_t*)0x7fff001fea4a = t1053;
    *(uint8_t*)0x7fff001fea49 = t1054;
    *(uint64_t*)0x7fff001fea48 = v11816;

    // 0x1808089d8: mov qword ptr [rbp - 0x3f8], rax
    *(uint8_t*)0x7fff001fea3f = t1055;
    *(uint8_t*)0x7fff001fea3e = t1056;
    *(uint8_t*)0x7fff001fea3d = t1057;
    *(uint8_t*)0x7fff001fea3c = t1058;
    *(uint8_t*)0x7fff001fea3b = t1059;
    *(uint8_t*)0x7fff001fea3a = t1060;
    *(uint8_t*)0x7fff001fea39 = t1061;
    *(uint64_t*)0x7fff001fea38 = v11840;

    // 0x1808089fd: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11872;

    // 0x180808a08: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0xe8;
    *(uint8_t*)0x7fff001feb9e = 0x32;
    *(uint8_t*)0x7fff001feb9d = 0xa2;
    *(uint8_t*)0x7fff001feb9c = 0xc3;
    *(uint8_t*)0x7fff001feb9b = 0xbb;
    *(uint8_t*)0x7fff001feb9a = 0x47;
    *(uint8_t*)0x7fff001feb99 = 0xaf;
    *(uint64_t*)0x7fff001feb98 = v11902;

    // 0x180808a14: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1062;
    *(uint8_t*)0x7fff001fed86 = t1063;
    *(uint8_t*)0x7fff001fed85 = t1064;
    *(uint8_t*)0x7fff001fed84 = t1065;
    *(uint8_t*)0x7fff001fed83 = t1066;
    *(uint8_t*)0x7fff001fed82 = t1067;
    *(uint8_t*)0x7fff001fed81 = t1068;
    *(uint64_t*)0x7fff001fed80 = v11915;

    // 0x180808a20: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = t1069;
    *(uint8_t*)0x7fff001fea6e = t1070;
    *(uint8_t*)0x7fff001fea6d = t1071;
    *(uint8_t*)0x7fff001fea6c = t1072;
    *(uint8_t*)0x7fff001fea6b = t1073;
    *(uint8_t*)0x7fff001fea6a = t1074;
    *(uint8_t*)0x7fff001fea69 = t1075;
    *(uint64_t*)0x7fff001fea68 = v11928;

    // 0x180808a2c: mov qword ptr [rbp - 0x480], rsi
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x1;
    *(uint8_t*)0x7fff001fe9b3 = 0x7f;
    *(uint8_t*)0x7fff001fe9b2 = 0xff;
    *(uint8_t*)0x7fff001fe9b1 = 0xb6;
    *(uint64_t*)0x7fff001fe9b0 = v11941;

    // 0x180808a38: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t1076;
    *(uint8_t*)0x7fff001fec26 = t1077;
    *(uint8_t*)0x7fff001fec25 = t1078;
    *(uint8_t*)0x7fff001fec24 = t1079;
    *(uint8_t*)0x7fff001fec23 = t896;
    *(uint8_t*)0x7fff001fec22 = t897;
    *(uint8_t*)0x7fff001fec21 = t898;
    *(uint64_t*)0x7fff001fec20 = v11954;

    // 0x180808a47: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = t1080;
    *(uint8_t*)0x7fff001fea5e = t1081;
    *(uint8_t*)0x7fff001fea5d = t1082;
    *(uint8_t*)0x7fff001fea5c = t1083;
    *(uint8_t*)0x7fff001fea5b = t1084;
    *(uint8_t*)0x7fff001fea5a = t1085;
    *(uint8_t*)0x7fff001fea59 = t1086;
    *(uint64_t*)0x7fff001fea58 = v11967;

    // 0x180808a56: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t1087;
    *(uint8_t*)0x7fff001fec16 = t1088;
    *(uint8_t*)0x7fff001fec15 = t1089;
    *(uint8_t*)0x7fff001fec14 = t1090;
    *(uint8_t*)0x7fff001fec13 = t1091;
    *(uint8_t*)0x7fff001fec12 = t1092;
    *(uint8_t*)0x7fff001fec11 = t1093;
    *(uint64_t*)0x7fff001fec10 = v11980;

    // 0x180808a65: mov qword ptr [rbp - 0x258], rdi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x7f;
    *(uint8_t*)0x7fff001febdc = 0xff;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x1f;
    *(uint8_t*)0x7fff001febd9 = 0xf0;
    *(uint64_t*)0x7fff001febd8 = v11993;

    // 0x180808a74: mov qword ptr [rbp - 0x3f0], rax
    *(uint8_t*)0x7fff001fea47 = t1094;
    *(uint8_t*)0x7fff001fea46 = t1095;
    *(uint8_t*)0x7fff001fea45 = t1096;
    *(uint8_t*)0x7fff001fea44 = t1097;
    *(uint8_t*)0x7fff001fea43 = t1098;
    *(uint8_t*)0x7fff001fea42 = t1099;
    *(uint8_t*)0x7fff001fea41 = t1100;
    *(uint64_t*)0x7fff001fea40 = v12006;

    // 0x180808a83: mov qword ptr [rbp - 0x3d0], rax
    *(uint8_t*)0x7fff001fea67 = t1101;
    *(uint8_t*)0x7fff001fea66 = t1102;
    *(uint8_t*)0x7fff001fea65 = t1103;
    *(uint8_t*)0x7fff001fea64 = t1104;
    *(uint8_t*)0x7fff001fea63 = t1105;
    *(uint8_t*)0x7fff001fea62 = t1106;
    *(uint8_t*)0x7fff001fea61 = t1107;
    *(uint64_t*)0x7fff001fea60 = v12019;

    // 0x180808a92: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t1108;
    *(uint8_t*)0x7fff001fec1e = t1109;
    *(uint8_t*)0x7fff001fec1d = t1110;
    *(uint8_t*)0x7fff001fec1c = t1111;
    *(uint8_t*)0x7fff001fec1b = t1112;
    *(uint8_t*)0x7fff001fec1a = t1113;
    *(uint8_t*)0x7fff001fec19 = t1114;
    *(uint64_t*)0x7fff001fec18 = v12032;

    // 0x180808aa1: mov qword ptr [rbp - 0x400], rax
    *(uint8_t*)0x7fff001fea37 = t1115;
    *(uint8_t*)0x7fff001fea36 = t1116;
    *(uint8_t*)0x7fff001fea35 = t1117;
    *(uint8_t*)0x7fff001fea34 = t1118;
    *(uint8_t*)0x7fff001fea33 = t1119;
    *(uint8_t*)0x7fff001fea32 = t1120;
    *(uint8_t*)0x7fff001fea31 = t1121;
    *(uint64_t*)0x7fff001fea30 = v12045;

    // 0x180808ab0: mov qword ptr [rbp - 0x460], rsi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v12058;

    // 0x180808abf: mov qword ptr [rbp - 0x458], rsi
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v12071;

    // 0x180808ace: mov qword ptr [rbp - 0x478], rsi
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v12084;

    // 0x180808add: mov qword ptr [rbp - 0x470], rsi
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v12097;

    // 0x180808b45: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v12178;

    // 0x180808b59: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12198;

    // 0x180808b63: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v12225;

    // 0x180808b85: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180808b9e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808baa: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808bbc: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12375;

    // 0x180808be5: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808beb: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808bf9: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808c33: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v12574;

    // 0x180808c41: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v12598;

    // 0x180808c57: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808c64: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808c77: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12692;

    // 0x180808c9e: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808cad: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808cb4: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808ccb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12860;

    // 0x180808d16: mov dword ptr [rbp - 0x130], eax
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180808d25: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180808d37: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180808d4e: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180808d59: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808d65: mov dword ptr [rbp - 0x200], r15d
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180808d6c: cmp dl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808d76: mov qword ptr [rbp - 0x450], r12
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x7f;
    *(uint8_t*)0x7fff001fe9e4 = 0xff;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x1f;
    *(uint8_t*)0x7fff001fe9e1 = 0xee;
    *(uint64_t*)0x7fff001fe9e0 = v9927;

    // 0x180808d8a: mov dword ptr [rbp - 0x1f8], edx
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x180808dae: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180808dbe: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180808dc6: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808dcd: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808ddb: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808dfa: mov dword ptr [rbp - 0x1e0], eax
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x180808e1a: mov qword ptr [rbp - 0x1e8], rsi
    *(uint64_t*)0x7fff001fec48 = v13356;

    // 0x180808e38: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v12896;

    // 0x180808e45: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v12907;

    // 0x180808e55: mov byte ptr [rbp - 0x15], cl
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x180808e58: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808e5e: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808e73: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13513;

    // 0x180808ea6: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808eac: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808eba: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808ed7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13681;

    // 0x180808f05: mov qword ptr [rbp - 0x1f0], rcx
    *(uint64_t*)0x7fff001fec40 = v13745;

    // 0x180808f32: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808f3e: mov byte ptr [rbp - 0x19], al
    *(uint8_t*)0x7fff001fee17 = 0x0;

    // 0x180808f41: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808f58: mov qword ptr [rbp - 0x270], r12
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v13876;

    // 0x180808f88: cmp r11b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808f8f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808f9a: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180808fb8: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v14027;

    // 0x180808ff0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14091;

    // 0x180809024: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809031: mov byte ptr [rbp - 0x1a], al
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x180809034: cmp r15b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080904b: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v14231;

    // 0x18080907b: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080908c: cmp r9b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809093: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808090ae: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v14382;

    // 0x1808090e3: mov qword ptr [rbp - 0x1d8], rcx
    *(uint64_t*)0x7fff001fec58 = v14444;

    // 0x180809113: test r10b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080911f: mov byte ptr [rbp - 0x1b], al
    *(uint8_t*)0x7fff001fee15 = 0x0;

    // 0x180809122: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809138: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v14575;

    // 0x18080916d: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809173: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809181: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080919e: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14741;

    // 0x1808091d0: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v14789;

    // 0x1808091f6: mov byte ptr [rbp - 0x17], al
    *(uint8_t*)0x7fff001fee19 = 0x0;

    // 0x1808091f9: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809200: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080921f: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14912;

    // 0x18080923e: test r11b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809250: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809259: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809275: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v15060;

    // 0x1808092cc: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v15089;

    // 0x1808092f8: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v15207;

    // 0x180809308: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809341: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v15303;

    // 0x180809354: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080935a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15345;

    // 0x180809375: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v15385;

    // 0x18080939a: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808093a7: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808093b9: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v15493;

    // 0x1808093e3: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808093f5: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808093fb: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809446: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v15710;

    // 0x180809453: mov qword ptr [rbp - 0x438], rax
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v15734;

    // 0x18080946a: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809477: mov byte ptr [rbp - 0x13], sil
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x18080947b: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809492: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15832;

    // 0x1808094c2: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808094c9: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808094d5: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808094f0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v16000;

    // 0x180809540: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080954b: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x180809551: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809567: mov dword ptr [rbp - 0x198], r10d
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x18080958f: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808095a1: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808095a6: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808095bd: mov dword ptr [rbp - 0x190], eax
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1808095eb: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint64_t*)0x7fff001fec88 = v16399;

    // 0x180809625: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v16486;

    // 0x18080964f: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v16545;

    // 0x180809656: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809663: mov byte ptr [rbp - 0x14], dl
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x180809666: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809680: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v16623;

    // 0x1808096a5: mov qword ptr [rbp - 0x440], rsi
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v16525;

    // 0x1808096b0: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v16698;

    // 0x1808096ca: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v16729;

    // 0x1808096ce: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808096dd: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808096e3: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809705: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16831;

    // 0x180809743: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v16916;

    // 0x180809766: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809772: mov qword ptr [rbp - 0x3c0], r11
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v16981;

    // 0x180809779: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809790: mov qword ptr [rbp - 0x3b8], rsi
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v17043;

    // 0x1808097a0: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v17065;

    // 0x1808097c5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808097d7: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808097dc: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808097f3: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v17199;

    // 0x180809801: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v17214;

    // 0x180809828: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v17258;

    // 0x18080984a: test r15b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809855: mov byte ptr [rbp - 0x16], cl
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x180809858: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809875: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17375;

    // 0x18080989d: cmp r14b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808098a3: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808098b1: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808098cf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17523;

    // 0x18080990e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v17606;

    // 0x18080993f: mov qword ptr [rbp - 0x3a8], r8
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v17669;

    // 0x180809946: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080994c: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809966: mov qword ptr [rbp - 0x3a0], rsi
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v17740;

    // 0x180809976: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v17762;

    // 0x18080999b: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808099ad: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808099b2: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808099c9: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v17896;

    // 0x1808099d7: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v17911;

    // 0x180809a07: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v17973;

    // 0x180809a40: mov byte ptr [rbp - 0x12], r8b
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x180809a44: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809a4b: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809a60: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v18111;

    // 0x180809a8b: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809a91: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809a9f: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809ab8: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v18260;

    // 0x180809b3a: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809b81: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809bc3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809c02: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180809c3e: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v18712;

    // 0x180809c5d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v18755;

    // 0x180809c6c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v18776;

    // 0x180809c8e: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = 0x9b;
    *(uint8_t*)0x7fff001feaa6 = 0x20;
    *(uint8_t*)0x7fff001feaa5 = 0x8f;
    *(uint8_t*)0x7fff001feaa4 = 0x75;
    *(uint8_t*)0x7fff001feaa3 = 0x6d;
    *(uint8_t*)0x7fff001feaa2 = 0x1;
    *(uint8_t*)0x7fff001feaa1 = 0xd5;
    *(uint64_t*)0x7fff001feaa0 = v18805;

    // 0x180809ca2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18825;

    // 0x180809cb3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xfe;
    *(uint64_t*)0x7fff001fede8 = v18858;

    // 0x180809cbd: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v18885;

    // 0x180809cc8: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v18904;

    // 0x180809ceb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18937;

    // 0x180809cf6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v18956;

    // 0x180809d31: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v19013;

    // 0x180809e16: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v18793;

    // 0x180809e44: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v19280;

    // 0x180809e63: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xf0;
    *(uint64_t*)0x7fff001fead8 = v19319;

    // 0x180809e75: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v19340;

    // 0x180809e89: mov qword ptr [rbp - 0x348], r14
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xf0;
    *(uint64_t*)0x7fff001feae8 = v19369;

    // 0x180809e94: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v19388;

    // 0x180809ea8: mov qword ptr [rbp - 0x338], r12
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x7f;
    *(uint8_t*)0x7fff001feafc = 0xff;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x1f;
    *(uint8_t*)0x7fff001feaf9 = 0xf0;
    *(uint64_t*)0x7fff001feaf8 = v19417;

    // 0x180809eb3: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v19436;

    // 0x180809ec7: mov qword ptr [rbp - 0x328], r13
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x7f;
    *(uint8_t*)0x7fff001feb0c = 0xff;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x1f;
    *(uint8_t*)0x7fff001feb09 = 0xf0;
    *(uint64_t*)0x7fff001feb08 = v19465;

    // 0x180809ed2: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v19484;

    // 0x180809ee6: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xf0;
    *(uint64_t*)0x7fff001feb18 = v19513;

    // 0x180809ef1: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v19532;

    // 0x180809f05: mov qword ptr [rbp - 0x308], r8
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x7f;
    *(uint8_t*)0x7fff001feb2c = 0xff;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x1f;
    *(uint8_t*)0x7fff001feb29 = 0xf0;
    *(uint64_t*)0x7fff001feb28 = v19561;

    // 0x180809f10: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v19580;

    // 0x180809f24: mov qword ptr [rbp - 0x2f8], r9
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x7f;
    *(uint8_t*)0x7fff001feb3c = 0xff;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x1f;
    *(uint8_t*)0x7fff001feb39 = 0xf0;
    *(uint64_t*)0x7fff001feb38 = v19609;

    // 0x180809f2f: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v19628;

    // 0x180809f43: mov qword ptr [rbp - 0x2e8], r10
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x7f;
    *(uint8_t*)0x7fff001feb4c = 0xff;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x1f;
    *(uint8_t*)0x7fff001feb49 = 0xf0;
    *(uint64_t*)0x7fff001feb48 = v19657;

    // 0x180809f4e: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v19676;

    // 0x180809f62: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0xc4;
    *(uint8_t*)0x7fff001feabe = 0xcc;
    *(uint8_t*)0x7fff001feabd = 0x3b;
    *(uint8_t*)0x7fff001feabc = 0x1b;
    *(uint8_t*)0x7fff001feabb = 0x24;
    *(uint8_t*)0x7fff001feaba = 0x58;
    *(uint8_t*)0x7fff001feab9 = 0xc8;
    *(uint64_t*)0x7fff001feab8 = v19693;

    // 0x180809f76: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19713;

    // 0x180809f91: mov qword ptr [rbp - 0x2d8], rdx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x7f;
    *(uint8_t*)0x7fff001feb5c = 0xff;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x1f;
    *(uint8_t*)0x7fff001feb59 = 0xf0;
    *(uint64_t*)0x7fff001feb58 = v19756;

    // 0x180809f9c: mov qword ptr [rbp - 0x2d0], rsi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v19775;

    // 0x180809fa7: mov qword ptr [rbp - 0x2b8], r11
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v18681;

    // 0x180809fba: mov qword ptr [rbp - 0x2c8], rbx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x7f;
    *(uint8_t*)0x7fff001feb6c = 0xff;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x1f;
    *(uint8_t*)0x7fff001feb69 = 0xf0;
    *(uint64_t*)0x7fff001feb68 = v19815;

    // 0x180809fc5: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v19836;

    // 0x180809fd8: mov byte ptr [rbp - 0x11], cl
    *(uint8_t*)0x7fff001fee1f = 0x1;

    // 0x180809fe3: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v19876;

    // 0x180809ffe: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = t1122;
    *(uint8_t*)0x7fff001feaae = t1123;
    *(uint8_t*)0x7fff001feaad = t1124;
    *(uint8_t*)0x7fff001feaac = t1125;
    *(uint8_t*)0x7fff001feaab = t1126;
    *(uint8_t*)0x7fff001feaaa = t1127;
    *(uint8_t*)0x7fff001feaa9 = t1128;
    *(uint64_t*)0x7fff001feaa8 = v19897;

    // 0x18080a01a: cmp r9, rsi
    *(bytes<0>*)<sym> = t1129;

    // 0x18080a01d: adc ecx, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t1130;

    // 0x18080a039: mov dword ptr [rbp - 0x64], edi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x18080a056: mov qword ptr [rbp - 0x3e0], rsi
    *(uint8_t*)0x7fff001fea57 = 0x77;
    *(uint8_t*)0x7fff001fea56 = 0xbd;
    *(uint8_t*)0x7fff001fea55 = 0xb;
    *(uint8_t*)0x7fff001fea54 = 0x1d;
    *(uint8_t*)0x7fff001fea53 = 0x33;
    *(uint8_t*)0x7fff001fea52 = 0xad;
    *(uint8_t*)0x7fff001fea51 = 0xab;
    *(uint64_t*)0x7fff001fea50 = v20011;

    // 0x18080a074: mov dword ptr [rbp - 0x234], edi
    *(uint8_t*)0x7fff001febff = 0xcd;
    *(uint8_t*)0x7fff001febfe = 0x6c;
    *(uint8_t*)0x7fff001febfd = 0xf0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0xcd6cf000;

    // 0x18080a0ad: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20133;

    // 0x18080a0d9: cmp si, di
    *(bytes<0>*)<sym> = 0x1167;

    // 0x18080a0eb: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xed1;

    // 0x18080a103: cmp dil, 0x1f
    *(bytes<0>*)<sym> = 0xf4;

    // 0x18080a10a: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xff;

    // 0x18080a12e: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0xf9;
    *(uint8_t*)0x7fff001fec2a = 0xda;
    *(uint8_t*)0x7fff001fec29 = 0x31;
    *(uint64_t*)0x7fff001fec28 = v20346;

    // 0x18080a140: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0xf9a;

    // 0x18080a16d: mov qword ptr [rbp - 0x380], rax
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v20439;

    // 0x18080a384: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v21003;

    // 0x18080a516: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v20947;

    // 0x18080a5a2: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v21663;

    // 0x18080a603: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v21764;

    // 0x18080a60a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21783;

    // 0x18080a641: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x93;
    *(uint8_t*)0x7fff001fee2e = 0x11;
    *(uint8_t*)0x7fff001fee2d = 0xc5;
    *(uint8_t*)0x7fff001fee2c = 0xeb;
    *(uint8_t*)0x7fff001fee2b = 0xa4;
    *(uint8_t*)0x7fff001fee2a = 0x13;
    *(uint8_t*)0x7fff001fee29 = 0x4f;
    *(uint64_t*)0x7fff001fee28 = v21847;

    // 0x18080a672: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080a67c: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v21919;

    // 0x18080a6d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080a6da: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22024;

    // 0x18080a719: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22087;

    // 0x18080a73e: movups xmmword ptr [r15 + rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x18080a758: mov qword ptr [r15 + rax], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v22129;

    // 0x18080a76a: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x18080a77c: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x18080a78e: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x18080a7a0: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x18080a7b2: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x18080a7c4: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x18080a7d6: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x18080a7e8: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x18080a7fe: mov byte ptr [rcx + rax], r15b
    *(uint8_t*)0x7fff001ff07e = 0x1;

    // 0x18080a818: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080a822: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v22375;

    // 0x18080a863: mov byte ptr [rax + r15], cl
    *(uint8_t*)0x7fff001ff07f = 0x0;

    // 0x18080a883: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080a88c: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v22495;

    // 0x18080a8d5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080a8de: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22589;

    // 0x18080a92c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080a93a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22701;

    // 0x18080a944: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v22714;

    // 0x18080a99e: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22818;

    // 0x18080a9b4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x34;
    *(uint8_t*)0x7fff001fee26 = 0xcf;
    *(uint8_t*)0x7fff001fee25 = 0x6e;
    *(uint8_t*)0x7fff001fee24 = 0xa2;
    *(uint8_t*)0x7fff001fee23 = 0x59;
    *(uint8_t*)0x7fff001fee22 = 0x15;
    *(uint8_t*)0x7fff001fee21 = 0x1a;
    *(uint64_t*)0x7fff001fee20 = v22858;

    // 0x18080a9c7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8527be970dc46db8;

    // 0x18080a9d1: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v22897;

    // 0x18080aa15: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x291d19cd4c54f614;

    // 0x18080aa25: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22733;

    // 0x18080aa56: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v23054;

    // 0x18080aa71: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x344bb7e74b947103;

    // 0x18080aa78: mov dword ptr [rbp - 0x1c0], r13d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x18080ab25: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23287;

    // 0x18080ab2d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v23305;

    // 0x18080ab37: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x34;
    *(uint8_t*)0x7fff001fece6 = 0xcf;
    *(uint8_t*)0x7fff001fece5 = 0x6e;
    *(uint8_t*)0x7fff001fece4 = 0xa2;
    *(uint8_t*)0x7fff001fece3 = 0x59;
    *(uint8_t*)0x7fff001fece2 = 0x15;
    *(uint8_t*)0x7fff001fece1 = 0x1a;
    *(uint64_t*)0x7fff001fece0 = v23320;

    // 0x18080ab6e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23377;

    // 0x18080ab79: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v23395;

    // 0x18080ab91: cmp r8, rax
    *(bytes<0>*)<sym> = t1131;

    // 0x18080ab97: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v23441;

    // 0x18080aba4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v23454;

    // 0x18080abe5: cmp rsi, rax
    *(bytes<0>*)<sym> = t1132;

    // 0x18080abeb: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v23551;

    // 0x18080abf5: mov r8d, ecx
    *(bytes<0>*)<sym> = t1133;

    // 0x18080abf8: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = t1133;

    // 0x18080ac2a: mov r15d, edi
    *(bytes<0>*)<sym> = t1134;

    // 0x18080ac44: cmp rsi, rax
    *(bytes<0>*)<sym> = t1135;

    // 0x18080ac4a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23675;

    // 0x18080ac51: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = t1136;

    // 0x18080ac68: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t1137;
    *(uint8_t*)0x7fff001fed9e = t1138;
    *(uint8_t*)0x7fff001fed9d = t1139;
    *(uint8_t*)0x7fff001fed9c = t1140;
    *(uint8_t*)0x7fff001fed9b = t1141;
    *(uint8_t*)0x7fff001fed9a = t1142;
    *(uint8_t*)0x7fff001fed99 = t1143;
    *(uint64_t*)0x7fff001fed98 = v23706;

    // 0x18080ad37: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t1144;
    *(uint8_t*)0x7fff001fec7e = t1145;
    *(uint8_t*)0x7fff001fec7d = t1146;
    *(uint8_t*)0x7fff001fec7c = t1147;
    *(uint8_t*)0x7fff001fec7b = t1148;
    *(uint8_t*)0x7fff001fec7a = t1149;
    *(uint8_t*)0x7fff001fec79 = t1150;
    *(uint64_t*)0x7fff001fec78 = v23923;

    // 0x18080addd: mov r8d, eax
    *(bytes<0>*)<sym> = t1151;

    // 0x18080ade0: mov dword ptr [rbp - 0x1a8], eax
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint32_t*)0x7fff001fec88 = t1151;

    // 0x18080ae28: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t1152;
    *(uint8_t*)0x7fff001fed86 = t1153;
    *(uint8_t*)0x7fff001fed85 = t1154;
    *(uint8_t*)0x7fff001fed84 = t1155;
    *(uint8_t*)0x7fff001fed83 = t1156;
    *(uint8_t*)0x7fff001fed82 = t1157;
    *(uint8_t*)0x7fff001fed81 = t1158;
    *(uint64_t*)0x7fff001fed80 = v24194;
```
