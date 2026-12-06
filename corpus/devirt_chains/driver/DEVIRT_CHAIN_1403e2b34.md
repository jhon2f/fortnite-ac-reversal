# Devirtualized pseudocode — chain driver_1403e2b34

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e2b34` |
| seed | `0x2e93415599e4f5fc` |
| insns_emulated | `4000` |
| expected_insns | `1003` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce8d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1999 |
| raw mem_writes | 6066 |
| stmts after lifting | 4653 |
| constant-only writes before fold | 2563 |
| constant-only writes after fold  | 2563 |
| byte-stores coalesced | 252 |
| stmts killed by DCE | 1916 |
| CSE duplicate RHS avoided | 98 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce8d8
```

## CSE common sub-expressions

```
    t1 = (v3027 >> 0x28)
    t2 = -(v3036)
    t3 = (v3038 & v3046)
    t4 = (v3055 - v3025)
    t5 = (v3057 & v3046)
    t6 = zext<?>(v3080)
    t7 = zext<?>(v3099)
    t8 = zext<?>(v3108)
    t9 = zext<?>(v3117)
   t10 = zext<?>(v3125)
   t11 = (v3135 >> 0x3f)
   t12 = zext<?>(v3144)
   t13 = concat(extract<63:8>(v3145), (extract<7:0>(v3137) & extract<7:0>(v3125)))
   t14 = (v3156 ^ v3154)
   t15 = (v3160 * v3154)
   t16 = (v3171 >> 0x3c)
   t17 = (v3180 >> 0x20)
   t18 = (v3182 >> (zext<64>(extract<7:0>(v3173)) & 0x3f))
   t19 = concat(extract<63:8>(v3145), ((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)))
   t20 = (v3189 ^ v3167)
   t21 = (v3203 * v3154)
   t22 = (v3216 ^ v3214)
   t23 = (v3218 * v3214)
   t24 = (v3229 >> 0x3c)
   t25 = (v3238 >> 0x20)
   t26 = (v3240 >> (zext<64>(extract<7:0>(v3231)) & 0x3f))
   t27 = (v3247 ^ v3225)
   t28 = (v3254 * v3214)
   t29 = (v3210 ^ v3261)
   t30 = (v3272 ^ v3265)
   t31 = (v3283 ^ v3281)
   t32 = (v3285 * v3281)
   t33 = (v3296 >> 0x3c)
   t34 = (v3305 >> 0x20)
   t35 = (v3307 >> (zext<64>(extract<7:0>(v3298)) & 0x3f))
   t36 = (v3314 ^ v3292)
   t37 = (v3321 * v3281)
   t38 = (v3328 ^ v3261)
   t39 = (v3341 ^ v3339)
   t40 = (v3354 * v3339)
   t41 = (v3365 >> 0x3c)
   t42 = (v3374 >> 0x20)
   t43 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t44 = (v3390 ^ v3332)
   t45 = (v3392 | v3274)
   t46 = (v3383 ^ v3361)
   t47 = (v3406 * v3339)
   t48 = (v3413 ^ v3261)
   t49 = (v3424 ^ v3417)
   t50 = concat(extract<63:8>(v3145), (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1))
   t51 = (v3426 | v3399)
   t52 = concat(extract<63:8>(v3399), ((v3445 == 0) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v3399), (((v3445 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1)))
   t54 = concat(extract<63:8>(v3137), (extract<7:0>(v3137) & (((v3445 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1))))
   t55 = concat(extract<63:8>(v3137), ((extract<7:0>(v3137) & (((v3445 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1))) ^ (((v3445 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1))))
   t56 = zext<?>(v3471)
   t57 = (v3158 + 0xffffffffffff8024)
   t58 = (v3485 * v3472)
   t59 = (v3493 + 0x803f)
   t60 = zext<?>(v3505)
   t61 = zext<?>(v3508)
   t62 = zext<?>(v3520)
   t63 = zext<?>(v3535)
   t64 = zext<?>(v3538)
   t65 = zext<?>(v3548)
   t66 = zext<?>(v3553)
   t67 = concat(extract<63:16>(v3569), (extract<15:0>(v3508) + zext<?>(v3563)))
   t68 = zext<?>(v3579)
   t69 = zext<?>(v3589)
   t70 = zext<?>(v3598)
   t71 = zext<?>(v3603)
   t72 = zext<?>(v3611)
   t73 = zext<?>(v3614)
   t74 = zext<?>(v3624)
   t75 = zext<?>(v3635)
   t76 = zext<?>(v3643)
   t77 = zext<?>(v3652)
   t78 = concat(0x0, ((v3669 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((v3690 == 0) ? 0x1 : 0x0))
   t80 = zext<?>(v3694)
   t81 = zext<?>(v3703)
   t82 = concat(0x0, (((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v3728)
   t84 = zext<?>(v3737)
   t85 = zext<?>(v3746)
   t86 = zext<?>(v3749)
   t87 = concat(extract<63:8>(v3750), ((v3763 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((v3669 == 1) ? 0x1 : 0x0) & ((v3763 == 1) ? 0x1 : 0x0)))
   t89 = zext<?>(v3774)
   t90 = zext<?>(v3777)
   t91 = concat(extract<63:8>(v3778), ((v3791 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v3795)
   t93 = zext<?>(v3804)
   t94 = zext<?>(v3813)
   t95 = concat(extract<63:8>(v3814), ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0)))
   t96 = zext<?>(v3823)
   t97 = concat(extract<63:8>(v3778), v2531)
   t98 = concat(extract<63:8>(v3824), (((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0))
   t99 = concat(extract<63:8>(v3554), 0x2)
  t100 = zext<?>(v4004)
  t101 = concat(extract<63:8>(v3824), ((((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0) | ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0))))
  t102 = concat(0x196c5a567c89b2, ((v4025 == 0) ? 0x1 : 0x0))
  t103 = concat(0xe69425a883963d, ((v4025 == 1) ? 0x1 : 0x0))
  t104 = concat(extract<63:8>(v3824), (((((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0) | ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0))) + (((v3669 == 1) ? 0x1 : 0x0) & ((v3763 == 1) ? 0x1 : 0x0))))
  t105 = concat(0x0, (((v3690 == 0) ? 0x1 : 0x0) & ((v4025 == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, ((((v3690 == 0) ? 0x1 : 0x0) & ((v4025 == 1) ? 0x1 : 0x0)) | ((v4025 == 0) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v3824), ((((((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0) | ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0))) + (((v3669 == 1) ? 0x1 : 0x0) & ((v3763 == 1) ? 0x1 : 0x0))) - (((((v3690 == 0) ? 0x1 : 0x0) & ((v4025 == 1) ? 0x1 : 0x0)) | ((v4025 == 0) ? 0x1 : 0x0)) + zext<?>(v4055))))
  t108 = (v4091 - v4073)
  t109 = (v4101 + v4093)
  t110 = (v4103 * v3472)
  t111 = (v4134 * v4126)
  t112 = (v4136 + v4130)
  t113 = concat(extract<63:8>(v3824), (((((((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0) | ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0))) + (((v3669 == 1) ? 0x1 : 0x0) & ((v3763 == 1) ? 0x1 : 0x0))) - (((((v3690 == 0) ? 0x1 : 0x0) & ((v4025 == 1) ? 0x1 : 0x0)) | ((v4025 == 0) ? 0x1 : 0x0)) + zext<?>(v4055))) & 0x8))
  t114 = concat(extract<63:8>(v3824), ((((((((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0) | ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0))) + (((v3669 == 1) ? 0x1 : 0x0) & ((v3763 == 1) ? 0x1 : 0x0))) - (((((v3690 == 0) ? 0x1 : 0x0) & ((v4025 == 1) ? 0x1 : 0x0)) | ((v4025 == 0) ? 0x1 : 0x0)) + zext<?>(v4055))) & 0x8) >> 0x3))
  t115 = (v3990 + v4140)
  t116 = zext<?>(v4192)
  t117 = (v4197 | v4195)
  t118 = (v4195 + v4193)
  t119 = -(v4199)
  t120 = (v4193 + v4214)
  t121 = (v4222 + 0xffc0)
  t122 = concat(0x0, (((~(v4241) & ~(v4245)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v4257)
  t124 = (v4224 & v4266)
  t125 = (v4258 << 0x28)
  t126 = (v4268 | v4275)
  t127 = zext<?>(v4301)
  t128 = (v4304 * v4282)
  t129 = (v4323 * v4321)
  t130 = (v4331 * v4329)
  t131 = (v4333 + v4325)
  t132 = (v3992 + v4345)
  t133 = concat(0x0, v2531)
  t134 = (v4598 - v4600)
  t135 = (v4951 * v4302)
  t136 = (v4953 * v4994)
  t137 = (v5000 + v4996)
  t138 = (v4996 - v5014)
  t139 = (v5372 + v5362)
  t140 = (v5402 + v5394)
  t141 = (v5808 + v5362)
  t142 = (v5839 + v5831)
  t143 = (v4966 + v3847)
  t144 = (v5849 + v5010)
  t145 = (v5881 + v5873)
  t146 = (v5955 - v5957)
  t147 = (v5959 * v5967)
  t148 = (v5957 + v5969)
  t149 = -(v6001)
  t150 = (v6029 - v6025)
  t151 = (v6047 - v6037)
  t152 = (v6049 - v6025)
  t153 = (v5969 + v6025)
  t154 = (v6025 + v6037)
  t155 = -(v6117)
  t156 = (v6166 + v4073)
  t157 = (v6178 * v6168)
  t158 = (v6189 + v6185)
  t159 = (v6191 * v5967)
  t160 = (v6205 + v6203)
  t161 = (v6207 - v6199)
  t162 = (v6223 + v6215)
  t163 = (v6237 + v6203)
  t164 = (v6241 - v6199)
  t165 = (v6253 - v6249)
  t166 = (v6269 + v6261)
  t167 = (v6285 - v6199)
  t168 = (v6287 - v6249)
  t169 = (v6313 + v6311)
  t170 = (v6323 * v6168)
  t171 = (v6325 + v6199)
  t172 = (v6329 + v6249)
  t173 = (v6353 + v6345)
  t174 = (v6415 * v4282)
  t175 = (v6439 * v4306)
  t176 = (v6786 + v6422)
  t177 = (v6778 - v6798)
  t178 = (v6810 - v6798)
  t179 = (v6788 + v6798)
  t180 = (v6881 * v6889)
  t181 = -(v6891)
  t182 = (v6943 + v6925)
  t183 = (v6951 - v6925)
  t184 = (v7082 - v5927)
  t185 = (v7092 + v7084)
  t186 = concat(extract<63:8>(v7102), (v4300 ^ 0x1))
  t187 = zext<?>(v7128)
  t188 = (v7120 | v7129)
  t189 = (v7131 * v7094)
  t190 = (v7138 + v5947)
  t191 = (v7338 * v7334)
  t192 = (v5947 + v7340)
  t193 = (v7344 * v7352)
  t194 = (v7340 - v7354)
  t195 = (v7326 + v7358)
  t196 = (v7380 + v7358)
  t197 = (v7395 - v7374)
  t198 = (v7405 + v7397)
  t199 = (v7387 - v7374)
  t200 = (v7435 + v7427)
  t201 = (v7449 * v7336)
  t202 = (v7455 * v7336)
  t203 = (v7462 - v7354)
  t204 = (v7466 - v7374)
  t205 = (v7354 + v7451)
  t206 = (v7502 + v7374)
  t207 = (v7574 * v7352)
  t208 = (v7586 - v7582)
  t209 = (v7596 + v7582)
  t210 = (v7641 * v7352)
  t211 = (v7653 - v7649)
  t212 = (v7663 + v7649)
  t213 = (v7770 * v7352)
  t214 = (v7782 * v7352)
  t215 = (v7788 + v7784)
  t216 = (v7784 - v7798)
  t217 = (v7810 + v7802)
  t218 = (v7834 + v7832)
  t219 = (v7778 + v7564)
  t220 = (v7848 + v7798)
  t221 = (v7880 + v7872)
  t222 = (v7882 + v5906)
  t223 = (v8066 * v8064)
  t224 = (v8072 >> 0x20)
  t225 = (v8081 >> 0x3c)
  t226 = (v8074 >> (zext<64>(extract<7:0>(v8083)) & 0x3f))
  t227 = (v8090 ^ v8068)
  t228 = (v8097 * v8064)
  t229 = (v8104 ^ v8060)
  t230 = (v8062 << 0x1b)
  t231 = zext<?>(v8122)
  t232 = zext<?>(v8127)
  t233 = (v8115 | v7956)
  t234 = concat(extract<63:8>(v8083), ((v8148 == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v8152)
  t236 = zext<?>(v8157)
  t237 = concat(extract<63:8>(v8158), ((v8171 == 1) ? 0x1 : 0x0))
  t238 = concat(extract<63:8>(v8158), (((v8171 == 1) ? 0x1 : 0x0) | ((v8148 == 1) ? 0x1 : 0x0)))
  t239 = (v9145 + v9137)
  t240 = (v9137 + v7938)
  t241 = (v9206 + v9185)
  t242 = (v9077 + v7962)
  t243 = (v9384 + v9532)
  t244 = (v9386 + v9532)
  t245 = (v9608 - v8999)
  t246 = (v9633 + v9612)
  t247 = (v9648 + v9640)
  t248 = (v9873 - v9610)
  t249 = -(v9883)
  t250 = (v9904 - v9871)
  t251 = (v10007 + v9875)
  t252 = (v9369 + v10034)
  t253 = -(v10041)
  t254 = (v10049 + v8939)
  t255 = (v10057 + 0xfffffffffffffea0)
  t256 = (v10067 + v10059)
  t257 = (v10034 + v9612)
  t258 = (v10424 + v10416)
  t259 = (v10426 + v10412)
  t260 = (v11100 ^ v11096)
  t261 = (v11102 * v11096)
  t262 = (v11113 >> 0x3c)
  t263 = (v11122 >> 0x20)
  t264 = (v11124 >> (zext<64>(extract<7:0>(v11115)) & 0x3f))
  t265 = (v11140 ^ v11138)
  t266 = (v11144 * v11138)
  t267 = (v11155 >> 0x3c)
  t268 = (v11164 >> 0x20)
  t269 = (v11166 >> (zext<64>(extract<7:0>(v11157)) & 0x3f))
  t270 = (v11131 ^ v11109)
  t271 = (v11180 * v11096)
  t272 = (v11173 ^ v11151)
  t273 = (v11191 * v11138)
  t274 = (v11198 ^ v11187)
  t275 = (v11209 ^ v11202)
  t276 = (v11220 ^ v11218)
  t277 = (v11222 * v11218)
  t278 = (v11233 >> 0x3c)
  t279 = (v11242 >> 0x20)
  t280 = (v11244 >> (zext<64>(extract<7:0>(v11235)) & 0x3f))
  t281 = (v11251 ^ v11229)
  t282 = (v11258 * v11218)
  t283 = (v11265 ^ v11187)
  t284 = (v11276 ^ v11269)
  t285 = (v11278 | v11211)
  t286 = concat(0x0, ((v11332 == 1) ? 0x1 : 0x0))
  t287 = (v11338 ^ v11336)
  t288 = (v11340 * v11336)
  t289 = (v11351 >> 0x3c)
  t290 = (v11360 >> 0x20)
  t291 = (v11362 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t292 = (v11369 ^ v11347)
  t293 = (v11376 * v11336)
  t294 = concat(0x0, (0x1 & ((v11332 == 1) ? 0x1 : 0x0)))
  t295 = (v11383 ^ v11187)
  t296 = concat(0x0, ((v11416 == 1) ? 0x1 : 0x0))
  t297 = (v11424 ^ v11422)
  t298 = (v11426 * v11422)
  t299 = (v11437 >> 0x3c)
  t300 = (v11446 >> 0x20)
  t301 = (v11448 >> (zext<64>(extract<7:0>(v11439)) & 0x3f))
  t302 = zext<?>(v11463)
  t303 = zext<?>(v11466)
  t304 = (v11455 ^ v11433)
  t305 = (v11485 * v11422)
  t306 = (v11492 ^ v11187)
  t307 = (v11496 - v11503)
  t308 = (v11561 + v11511)
  t309 = (v11563 * v11467)
  t310 = (v11577 - v11571)
  t311 = (v11932 - v11571)
  t312 = (v11940 - v11823)
  t313 = (v11956 + v11948)
  t314 = (v12048 - v11571)
  t315 = (v12056 - v11823)
  t316 = (v12064 - v12044)
  t317 = (v12080 + v12072)
  t318 = (v12090 + v11571)
  t319 = (v12098 + v11823)
  t320 = (v12106 + v12044)
  t321 = (v12122 + v12114)
  t322 = (v12124 + v12145)
  t323 = (v12170 | v12172)
  t324 = (v12201 * v12194)
  t325 = (v12207 - v12203)
  t326 = (v12203 + v9117)
  t327 = (v12225 + v12217)
  t328 = (v12227 + v12306)
  t329 = (v12360 | v12271)
  t330 = (v12374 * v12367)
  t331 = (v12367 * v9208)
  t332 = (v12384 * v12386)
  t333 = (v12388 + v12398)
  t334 = (v12470 - v12426)
  t335 = (v12472 + v12392)
  t336 = (v12376 + v12339)
  t337 = (v12380 + v9035)
  t338 = (v12590 * v12488)
  t339 = (v12870 - v12592)
  t340 = (v12894 - v12592)
  t341 = (v12878 + v12592)
  t342 = (v12930 - v12926)
  t343 = (v12896 - v12926)
  t344 = (v12904 + v12926)
  t345 = (v12946 - v12964)
  t346 = (v12954 + v12964)
  t347 = (v12976 + v12986)
  t348 = (v12194 * v9570)
  t349 = (v13328 - v13011)
  t350 = (v13011 + v12339)
  t351 = (v13366 - v13397)
  t352 = (v13381 - v13397)
  t353 = (v13338 + v13397)
  t354 = (v13409 - v13425)
  t355 = (v13417 + v13425)
  t356 = (v13437 + v13445)
  t357 = (v13468 + v13470)
  t358 = (v13488 * v12174)
  t359 = (v13496 - v13512)
  t360 = (v13504 + v13512)
  t361 = (v13524 + v13532)
  t362 = (v13566 | v11467)
  t363 = (v13573 | v12264)
  t364 = (v13587 * v13580)
  t365 = (v13593 + v13589)
  t366 = -(v13618)
  t367 = (v13618 + v13630)
  t368 = (v13636 - v13630)
  t369 = (v13646 - v13630)
  t370 = (v13654 + v13678)
  t371 = (v13670 - v13678)
  t372 = (v13700 + v13684)
  t373 = (v13725 * v13580)
  t374 = (v13731 + v13727)
  t375 = (v13733 * v9343)
  t376 = (v13792 - v13794)
  t377 = (v13868 - v13804)
  t378 = (v13870 + v13851)
  t379 = (v13870 + v13914)
  t380 = (v13922 - v13880)
  t381 = (v13804 + v13794)
  t382 = (v13938 + v13880)
  t383 = (v13946 + v13956)
  t384 = (v13983 - v13794)
  t385 = (v14023 + v14015)
  t386 = (v14025 * v14033)
  t387 = (v14011 + v14035)
  t388 = (v14015 - v14035)
  t389 = (v13784 + v14047)
  t390 = (v14047 - v14063)
  t391 = (v13851 + v14067)
  t392 = (v14067 + v13914)
  t393 = (v14087 - v14083)
  t394 = (v14063 + v14039)
  t395 = (v14107 + v14083)
  t396 = (v14115 + v14103)
  t397 = (v14185 * v14033)
  t398 = -(v14193)
  t399 = (v14205 + v14197)
  t400 = (v14219 + v14193)
  t401 = (v14227 + v14215)
  t402 = (v14243 + v14235)
  t403 = (v14245 + v12149)
  t404 = (v14415 * v14413)
  t405 = (v14421 >> 0x20)
  t406 = (v14430 >> 0x3c)
  t407 = (v14423 >> (zext<64>(extract<7:0>(v14432)) & 0x3f))
  t408 = (v14439 ^ v14417)
  t409 = (v14446 * v14413)
  t410 = (v14453 ^ v14411)
  t411 = (v14464 * v14457)
  t412 = (v14470 ^ v14411)
  t413 = (v14472 ^ v14466)
  t414 = (v14486 * v14457)
  t415 = (v14492 ^ v14488)
  t416 = (v14501 * v14457)
  t417 = (v14507 - v14503)
  t418 = extract<63:56>(v2048)
  t419 = extract<55:48>(v2048)
  t420 = extract<47:40>(v2048)
  t421 = extract<39:32>(v2048)
  t422 = extract<31:24>(v2048)
  t423 = extract<23:16>(v2048)
  t424 = extract<15:8>(v2048)
  t425 = extract<63:56>(v2050)
  t426 = extract<55:48>(v2050)
  t427 = extract<47:40>(v2050)
  t428 = extract<39:32>(v2050)
  t429 = extract<31:24>(v2050)
  t430 = extract<23:16>(v2050)
  t431 = extract<15:8>(v2050)
  t432 = extract<63:56>(v2054)
  t433 = extract<55:48>(v2054)
  t434 = extract<47:40>(v2054)
  t435 = extract<39:32>(v2054)
  t436 = extract<31:24>(v2054)
  t437 = extract<23:16>(v2054)
  t438 = extract<15:8>(v2054)
  t439 = extract<63:56>(v2058)
  t440 = extract<55:48>(v2058)
  t441 = extract<47:40>(v2058)
  t442 = extract<39:32>(v2058)
  t443 = extract<31:24>(v2058)
  t444 = extract<23:16>(v2058)
  t445 = extract<15:8>(v2058)
  t446 = extract<63:56>(v2056)
  t447 = extract<55:48>(v2056)
  t448 = extract<47:40>(v2056)
  t449 = extract<39:32>(v2056)
  t450 = extract<31:24>(v2056)
  t451 = extract<23:16>(v2056)
  t452 = extract<15:8>(v2056)
  t453 = extract<63:56>(v2051)
  t454 = extract<55:48>(v2051)
  t455 = extract<47:40>(v2051)
  t456 = extract<39:32>(v2051)
  t457 = extract<31:24>(v2051)
  t458 = extract<23:16>(v2051)
  t459 = extract<15:8>(v2051)
  t460 = extract<63:56>(v2053)
  t461 = extract<55:48>(v2053)
  t462 = extract<47:40>(v2053)
  t463 = extract<39:32>(v2053)
  t464 = extract<31:24>(v2053)
  t465 = extract<23:16>(v2053)
  t466 = extract<15:8>(v2053)
  t467 = extract<63:56>(v2055)
  t468 = extract<55:48>(v2055)
  t469 = extract<47:40>(v2055)
  t470 = extract<39:32>(v2055)
  t471 = extract<31:24>(v2055)
  t472 = extract<23:16>(v2055)
  t473 = extract<15:8>(v2055)
  t474 = extract<63:56>(v2057)
  t475 = extract<55:48>(v2057)
  t476 = extract<47:40>(v2057)
  t477 = extract<39:32>(v2057)
  t478 = extract<31:24>(v2057)
  t479 = extract<23:16>(v2057)
  t480 = extract<15:8>(v2057)
  t481 = extract<63:56>(v2403)
  t482 = extract<55:48>(v2403)
  t483 = extract<47:40>(v2403)
  t484 = extract<39:32>(v2403)
  t485 = extract<31:24>(v2403)
  t486 = extract<23:16>(v2403)
  t487 = extract<15:8>(v2403)
  t488 = extract<63:56>(v2059)
  t489 = extract<55:48>(v2059)
  t490 = extract<47:40>(v2059)
  t491 = extract<39:32>(v2059)
  t492 = extract<31:24>(v2059)
  t493 = extract<23:16>(v2059)
  t494 = extract<15:8>(v2059)
  t495 = extract<63:56>(v2049)
  t496 = extract<55:48>(v2049)
  t497 = extract<47:40>(v2049)
  t498 = extract<39:32>(v2049)
  t499 = extract<31:24>(v2049)
  t500 = extract<23:16>(v2049)
  t501 = extract<15:8>(v2049)
  t502 = (v3048 - 0x1)
  t503 = (extract<31:0>(v3029) - (0xffffffff + zext<?>(v3074)))
  t504 = (v3065 - v3089)
  t505 = (v3080 - zext<?>(v3093))
  t506 = -(v3099)
  t507 = (v3108 >> 0x17)
  t508 = (v3117 & 0x1)
  t509 = extract<31:0>(v3137)
  t510 = extract<63:56>(v3158)
  t511 = extract<55:48>(v3158)
  t512 = extract<47:40>(v3158)
  t513 = extract<39:32>(v3158)
  t514 = extract<31:24>(v3158)
  t515 = extract<23:16>(v3158)
  t516 = extract<15:8>(v3158)
  t517 = ((extract<7:0>(v3137) & (((v3445 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1))) ^ (((v3445 == 0) ? 0x1 : 0x0) & (((extract<7:0>(v3137) & extract<7:0>(v3125)) ^ extract<7:0>(v3125)) ^ 0x1)))
  t518 = zext<?>(v3470)
  t519 = extract<63:56>(v3472)
  t520 = extract<55:48>(v3472)
  t521 = extract<47:40>(v3472)
  t522 = extract<39:32>(v3472)
  t523 = extract<31:24>(v3471)
  t524 = extract<23:16>(v3471)
  t525 = extract<15:8>(v3471)
  t526 = extract<31:0>(v3497)
  t527 = (v3505 >> 0xe)
  t528 = (v3508 & 0x3fff)
  t529 = extract<31:24>(v3520)
  t530 = extract<23:16>(v3520)
  t531 = extract<15:8>(v3520)
  t532 = (v3535 & 0x3fff)
  t533 = extract<31:0>((v3497 + v3546))
  t534 = (v3548 & 0x3fff)
  t535 = (extract<15:0>(v3553) - extract<15:0>(v3538))
  t536 = (v3508 | 0x3)
  t537 = (v3579 - extract<31:0>(v3571))
  t538 = extract<31:0>((0x3 + v3571))
  t539 = (v3598 & 0x3fff)
  t540 = (v3611 | 0x3fc0)
  t541 = (v3614 - extract<31:0>(v3497))
  t542 = (v3624 & 0x3fff)
  t543 = (v3624 + 0x141)
  t544 = (v3643 & 0x3fff)
  t545 = (v3652 - 0x101)
  t546 = (v3635 - 0x3fc0)
  t547 = (v3548 - v3614)
  t548 = (v3694 & 0x3fff)
  t549 = (extract<15:0>(v3703) - extract<15:0>(v3553))
  t550 = (v3589 + extract<31:0>(v3726))
  t551 = (v3728 - extract<31:0>(v3692))
  t552 = extract<31:0>((v3738 + v3675))
  t553 = (v3746 & 0x3fff)
  t554 = (extract<15:0>(v3749) - 0x3)
  t555 = extract<31:0>((v3580 + v3726))
  t556 = -(v3774)
  t557 = (v3777 & 0x3ffd)
  t558 = (v3598 - v3579)
  t559 = (v3795 - extract<31:0>(v3726))
  t560 = extract<31:0>(v3726)
  t561 = (v3804 & 0x3fff)
  t562 = (extract<15:0>(v3823) - extract<15:0>(v3603))
  t563 = extract<63:56>(v3860)
  t564 = extract<55:48>(v3860)
  t565 = extract<47:40>(v3860)
  t566 = extract<39:32>(v3860)
  t567 = extract<31:24>(v3860)
  t568 = extract<23:16>(v3860)
  t569 = extract<15:8>(v3860)
  t570 = extract<63:56>(v3886)
  t571 = extract<55:48>(v3886)
  t572 = extract<47:40>(v3886)
  t573 = extract<39:32>(v3886)
  t574 = extract<31:24>(v3886)
  t575 = extract<23:16>(v3886)
  t576 = extract<15:8>(v3886)
  t577 = extract<63:56>(v3899)
  t578 = extract<55:48>(v3899)
  t579 = extract<47:40>(v3899)
  t580 = extract<39:32>(v3899)
  t581 = extract<31:24>(v3899)
  t582 = extract<23:16>(v3899)
  t583 = extract<15:8>(v3899)
  t584 = extract<63:56>(v3977)
  t585 = extract<55:48>(v3977)
  t586 = extract<47:40>(v3977)
  t587 = extract<39:32>(v3977)
  t588 = extract<31:24>(v3977)
  t589 = extract<23:16>(v3977)
  t590 = extract<15:8>(v3977)
  t591 = (v3737 & 0x3fff)
  t592 = (extract<15:0>(v4004) - 0x3)
  t593 = (extract<15:0>(v3603) - extract<15:0>(v3520))
  t594 = extract<63:56>(v4111)
  t595 = extract<55:48>(v4111)
  t596 = extract<47:40>(v4111)
  t597 = extract<39:32>(v4111)
  t598 = extract<31:24>(v4111)
  t599 = extract<23:16>(v4111)
  t600 = extract<15:8>(v4111)
  t601 = extract<63:56>(v4140)
  t602 = extract<55:48>(v4140)
  t603 = extract<47:40>(v4140)
  t604 = extract<39:32>(v4140)
  t605 = extract<31:24>(v4140)
  t606 = extract<23:16>(v4140)
  t607 = extract<15:8>(v4140)
  t608 = extract<63:56>(v4173)
  t609 = extract<55:48>(v4173)
  t610 = extract<47:40>(v4173)
  t611 = extract<39:32>(v4173)
  t612 = extract<31:24>(v4173)
  t613 = extract<23:16>(v4173)
  t614 = extract<15:8>(v4173)
  t615 = (v4193 - v4206)
  t616 = (v4206 - v4224)
  t617 = (extract<31:0>(v4247) - zext<?>(v4251))
  t618 = extract<63:56>(v4282)
  t619 = extract<55:48>(v4282)
  t620 = extract<47:40>(v4282)
  t621 = extract<39:32>(v4282)
  t622 = extract<31:24>(v4282)
  t623 = extract<23:16>(v4282)
  t624 = extract<15:8>(v4282)
  t625 = ((((((((~(v3833) & ~(v3837)) == 1) ? 0x1 : 0x0) | ((((~(v3720) & ~(v3724)) == 1) ? 0x1 : 0x0) & ((v3791 == 1) ? 0x1 : 0x0))) + (((v3669 == 1) ? 0x1 : 0x0) & ((v3763 == 1) ? 0x1 : 0x0))) - (((((v3690 == 0) ? 0x1 : 0x0) & ((v4025 == 1) ? 0x1 : 0x0)) | ((v4025 == 0) ? 0x1 : 0x0)) + zext<?>(v4055))) & 0x8) >> 0x3)
  t626 = zext<?>(v4300)
  t627 = extract<63:56>(v4306)
  t628 = extract<55:48>(v4306)
  t629 = extract<47:40>(v4306)
  t630 = extract<39:32>(v4306)
  t631 = extract<31:24>(v4306)
  t632 = extract<23:16>(v4306)
  t633 = extract<15:8>(v4306)
  t634 = extract<63:56>(v4337)
  t635 = extract<55:48>(v4337)
  t636 = extract<47:40>(v4337)
  t637 = extract<39:32>(v4337)
  t638 = extract<31:24>(v4337)
  t639 = extract<23:16>(v4337)
  t640 = extract<15:8>(v4337)
  t641 = extract<63:56>(v4389)
  t642 = extract<55:48>(v4389)
  t643 = extract<47:40>(v4389)
  t644 = extract<39:32>(v4389)
  t645 = extract<31:24>(v4389)
  t646 = extract<23:16>(v4389)
  t647 = extract<15:8>(v4389)
  t648 = extract<63:56>(v4302)
  t649 = extract<55:48>(v4302)
  t650 = extract<47:40>(v4302)
  t651 = extract<39:32>(v4302)
  t652 = extract<31:24>(v4301)
  t653 = extract<23:16>(v4301)
  t654 = extract<15:8>(v4301)
  t655 = extract<63:56>(v5010)
  t656 = extract<55:48>(v5010)
  t657 = extract<47:40>(v5010)
  t658 = extract<39:32>(v5010)
  t659 = extract<31:24>(v5010)
  t660 = extract<23:16>(v5010)
  t661 = extract<15:8>(v5010)
  t662 = extract<63:56>(v5906)
  t663 = extract<55:48>(v5906)
  t664 = extract<47:40>(v5906)
  t665 = extract<39:32>(v5906)
  t666 = extract<31:24>(v5906)
  t667 = extract<23:16>(v5906)
  t668 = extract<15:8>(v5906)
  t669 = extract<63:56>(v6422)
  t670 = extract<55:48>(v6422)
  t671 = extract<47:40>(v6422)
  t672 = extract<39:32>(v6422)
  t673 = extract<31:24>(v6422)
  t674 = extract<23:16>(v6422)
  t675 = extract<15:8>(v6422)
  t676 = extract<63:56>(v6446)
  t677 = extract<55:48>(v6446)
  t678 = extract<47:40>(v6446)
  t679 = extract<39:32>(v6446)
  t680 = extract<31:24>(v6446)
  t681 = extract<23:16>(v6446)
  t682 = extract<15:8>(v6446)
  t683 = extract<63:56>(v6674)
  t684 = extract<55:48>(v6674)
  t685 = extract<47:40>(v6674)
  t686 = extract<39:32>(v6674)
  t687 = extract<31:24>(v6674)
  t688 = extract<23:16>(v6674)
  t689 = extract<15:8>(v6674)
  t690 = extract<63:56>(v6158)
  t691 = extract<55:48>(v6158)
  t692 = extract<47:40>(v6158)
  t693 = extract<39:32>(v6158)
  t694 = extract<31:24>(v6158)
  t695 = extract<23:16>(v6158)
  t696 = extract<15:8>(v6158)
  t697 = extract<63:56>(v6376)
  t698 = extract<55:48>(v6376)
  t699 = extract<47:40>(v6376)
  t700 = extract<39:32>(v6376)
  t701 = extract<31:24>(v6376)
  t702 = extract<23:16>(v6376)
  t703 = extract<15:8>(v6376)
  t704 = extract<63:56>(v6852)
  t705 = extract<55:48>(v6852)
  t706 = extract<47:40>(v6852)
  t707 = extract<39:32>(v6852)
  t708 = extract<31:24>(v6852)
  t709 = extract<23:16>(v6852)
  t710 = extract<15:8>(v6852)
  t711 = extract<63:56>(v6979)
  t712 = extract<55:48>(v6979)
  t713 = extract<47:40>(v6979)
  t714 = extract<39:32>(v6979)
  t715 = extract<31:24>(v6979)
  t716 = extract<23:16>(v6979)
  t717 = extract<15:8>(v6979)
  t718 = (v4300 ^ 0x1)
  t719 = zext<?>(v7127)
  t720 = extract<63:56>(v7142)
  t721 = extract<55:48>(v7142)
  t722 = extract<47:40>(v7142)
  t723 = extract<39:32>(v7142)
  t724 = extract<31:24>(v7142)
  t725 = extract<23:16>(v7142)
  t726 = extract<15:8>(v7142)
  t727 = extract<63:56>(v7534)
  t728 = extract<55:48>(v7534)
  t729 = extract<47:40>(v7534)
  t730 = extract<39:32>(v7534)
  t731 = extract<31:24>(v7534)
  t732 = extract<23:16>(v7534)
  t733 = extract<15:8>(v7534)
  t734 = extract<63:56>(v7610)
  t735 = extract<55:48>(v7610)
  t736 = extract<47:40>(v7610)
  t737 = extract<39:32>(v7610)
  t738 = extract<31:24>(v7610)
  t739 = extract<23:16>(v7610)
  t740 = extract<15:8>(v7610)
  t741 = extract<63:56>(v7677)
  t742 = extract<55:48>(v7677)
  t743 = extract<47:40>(v7677)
  t744 = extract<39:32>(v7677)
  t745 = extract<31:24>(v7677)
  t746 = extract<23:16>(v7677)
  t747 = extract<15:8>(v7677)
  t748 = extract<63:56>(v7946)
  t749 = extract<55:48>(v7946)
  t750 = extract<47:40>(v7946)
  t751 = extract<39:32>(v7946)
  t752 = extract<31:24>(v7946)
  t753 = extract<23:16>(v7946)
  t754 = extract<15:8>(v7946)
  t755 = extract<63:56>(v7978)
  t756 = extract<55:48>(v7978)
  t757 = extract<47:40>(v7978)
  t758 = extract<39:32>(v7978)
  t759 = extract<31:24>(v7978)
  t760 = extract<23:16>(v7978)
  t761 = extract<15:8>(v7978)
  t762 = extract<63:56>(v7968)
  t763 = extract<55:48>(v7968)
  t764 = extract<47:40>(v7968)
  t765 = extract<39:32>(v7968)
  t766 = extract<31:24>(v7968)
  t767 = extract<23:16>(v7968)
  t768 = extract<15:8>(v7968)
  t769 = extract<63:56>(v7976)
  t770 = extract<55:48>(v7976)
  t771 = extract<47:40>(v7976)
  t772 = extract<39:32>(v7976)
  t773 = extract<31:24>(v7976)
  t774 = extract<23:16>(v7976)
  t775 = extract<15:8>(v7976)
  t776 = (extract<31:0>(v8108) * 0x85761c1)
  t777 = (v8122 ^ 0x5d34c86a)
  t778 = (extract<31:0>(v8108) * 0xf9f6392c)
  t779 = (v8152 ^ v8127)
  t780 = (v8157 - 0x9009e5b1)
  t781 = extract<63:56>(v8083)
  t782 = extract<55:48>(v8083)
  t783 = extract<47:40>(v8083)
  t784 = extract<39:32>(v8083)
  t785 = extract<31:24>(v8083)
  t786 = extract<23:16>(v8083)
  t787 = extract<15:8>(v8083)
  t788 = extract<63:56>(v7932)
  t789 = extract<55:48>(v7932)
  t790 = extract<47:40>(v7932)
  t791 = extract<39:32>(v7932)
  t792 = extract<31:24>(v7932)
  t793 = extract<23:16>(v7932)
  t794 = extract<15:8>(v7932)
  t795 = extract<63:56>(v7938)
  t796 = extract<55:48>(v7938)
  t797 = extract<47:40>(v7938)
  t798 = extract<39:32>(v7938)
  t799 = extract<31:24>(v7938)
  t800 = extract<23:16>(v7938)
  t801 = extract<15:8>(v7938)
  t802 = extract<63:56>(v8199)
  t803 = extract<55:48>(v8199)
  t804 = extract<47:40>(v8199)
  t805 = extract<39:32>(v8199)
  t806 = extract<31:24>(v8199)
  t807 = extract<23:16>(v8199)
  t808 = extract<15:8>(v8199)
  t809 = extract<63:56>(v8158)
  t810 = extract<55:48>(v8158)
  t811 = extract<47:40>(v8158)
  t812 = extract<39:32>(v8158)
  t813 = extract<31:24>(v8157)
  t814 = extract<23:16>(v8157)
  t815 = extract<15:8>(v8157)
  t816 = extract<63:56>(v8190)
  t817 = extract<55:48>(v8190)
  t818 = extract<47:40>(v8190)
  t819 = extract<39:32>(v8190)
  t820 = extract<31:24>(v8190)
  t821 = extract<23:16>(v8190)
  t822 = extract<15:8>(v8190)
  t823 = extract<63:56>(v7956)
  t824 = extract<55:48>(v7956)
  t825 = extract<47:40>(v7956)
  t826 = extract<39:32>(v7956)
  t827 = extract<31:24>(v7956)
  t828 = extract<23:16>(v7956)
  t829 = extract<15:8>(v7956)
  t830 = extract<63:56>(v7960)
  t831 = extract<55:48>(v7960)
  t832 = extract<47:40>(v7960)
  t833 = extract<39:32>(v7960)
  t834 = extract<31:24>(v7960)
  t835 = extract<23:16>(v7960)
  t836 = extract<15:8>(v7960)
  t837 = extract<63:56>(v7962)
  t838 = extract<55:48>(v7962)
  t839 = extract<47:40>(v7962)
  t840 = extract<39:32>(v7962)
  t841 = extract<31:24>(v7962)
  t842 = extract<23:16>(v7962)
  t843 = extract<15:8>(v7962)
  t844 = extract<63:56>(v8193)
  t845 = extract<55:48>(v8193)
  t846 = extract<47:40>(v8193)
  t847 = extract<39:32>(v8193)
  t848 = extract<31:24>(v8193)
  t849 = extract<23:16>(v8193)
  t850 = extract<15:8>(v8193)
  t851 = extract<63:56>(v8068)
  t852 = extract<55:48>(v8068)
  t853 = extract<47:40>(v8068)
  t854 = extract<39:32>(v8068)
  t855 = extract<31:24>(v8068)
  t856 = extract<23:16>(v8068)
  t857 = extract<15:8>(v8068)
  t858 = extract<63:56>(v8547)
  t859 = extract<55:48>(v8547)
  t860 = extract<47:40>(v8547)
  t861 = extract<39:32>(v8547)
  t862 = extract<31:24>(v8547)
  t863 = extract<23:16>(v8547)
  t864 = extract<15:8>(v8547)
  t865 = extract<63:56>(v8196)
  t866 = extract<55:48>(v8196)
  t867 = extract<47:40>(v8196)
  t868 = extract<39:32>(v8196)
  t869 = extract<31:24>(v8196)
  t870 = extract<23:16>(v8196)
  t871 = extract<15:8>(v8196)
  t872 = extract<63:56>(v9147)
  t873 = extract<55:48>(v9147)
  t874 = extract<47:40>(v9147)
  t875 = extract<39:32>(v9147)
  t876 = extract<31:24>(v9147)
  t877 = extract<23:16>(v9147)
  t878 = extract<15:8>(v9147)
  t879 = extract<63:56>(v9166)
  t880 = extract<55:48>(v9166)
  t881 = extract<47:40>(v9166)
  t882 = extract<39:32>(v9166)
  t883 = extract<31:24>(v9166)
  t884 = extract<23:16>(v9166)
  t885 = extract<15:8>(v9166)
  t886 = extract<63:56>(v9208)
  t887 = extract<55:48>(v9208)
  t888 = extract<47:40>(v9208)
  t889 = extract<39:32>(v9208)
  t890 = extract<31:24>(v9208)
  t891 = extract<23:16>(v9208)
  t892 = extract<15:8>(v9208)
  t893 = extract<63:56>(v9227)
  t894 = extract<55:48>(v9227)
  t895 = extract<47:40>(v9227)
  t896 = extract<39:32>(v9227)
  t897 = extract<31:24>(v9227)
  t898 = extract<23:16>(v9227)
  t899 = extract<15:8>(v9227)
  t900 = extract<63:56>(v9330)
  t901 = extract<55:48>(v9330)
  t902 = extract<47:40>(v9330)
  t903 = extract<39:32>(v9330)
  t904 = extract<31:24>(v9330)
  t905 = extract<23:16>(v9330)
  t906 = extract<15:8>(v9330)
  t907 = extract<63:56>(v9343)
  t908 = extract<55:48>(v9343)
  t909 = extract<47:40>(v9343)
  t910 = extract<39:32>(v9343)
  t911 = extract<31:24>(v9343)
  t912 = extract<23:16>(v9343)
  t913 = extract<15:8>(v9343)
  t914 = extract<63:56>(v9356)
  t915 = extract<55:48>(v9356)
  t916 = extract<47:40>(v9356)
  t917 = extract<39:32>(v9356)
  t918 = extract<31:24>(v9356)
  t919 = extract<23:16>(v9356)
  t920 = extract<15:8>(v9356)
  t921 = extract<63:56>(v9551)
  t922 = extract<55:48>(v9551)
  t923 = extract<47:40>(v9551)
  t924 = extract<39:32>(v9551)
  t925 = extract<31:24>(v9551)
  t926 = extract<23:16>(v9551)
  t927 = extract<15:8>(v9551)
  t928 = extract<63:56>(v9570)
  t929 = extract<55:48>(v9570)
  t930 = extract<47:40>(v9570)
  t931 = extract<39:32>(v9570)
  t932 = extract<31:24>(v9570)
  t933 = extract<23:16>(v9570)
  t934 = extract<15:8>(v9570)
  t935 = extract<63:56>(v9612)
  t936 = extract<55:48>(v9612)
  t937 = extract<47:40>(v9612)
  t938 = extract<39:32>(v9612)
  t939 = extract<31:24>(v9612)
  t940 = extract<23:16>(v9612)
  t941 = extract<15:8>(v9612)
  t942 = extract<63:56>(v9885)
  t943 = extract<55:48>(v9885)
  t944 = extract<47:40>(v9885)
  t945 = extract<39:32>(v9885)
  t946 = extract<31:24>(v9885)
  t947 = extract<23:16>(v9885)
  t948 = extract<15:8>(v9885)
  t949 = (v11394 - v11401)
  t950 = (0x1 & ((v11332 == 1) ? 0x1 : 0x0))
  t951 = zext<?>(v11462)
  t952 = (extract<31:0>(v11420) & v11463)
  t953 = extract<63:56>(v11467)
  t954 = extract<55:48>(v11467)
  t955 = extract<47:40>(v11467)
  t956 = extract<39:32>(v11467)
  t957 = extract<31:24>(v11466)
  t958 = extract<23:16>(v11466)
  t959 = extract<15:8>(v11466)
  t960 = extract<63:56>(v12149)
  t961 = extract<55:48>(v12149)
  t962 = extract<47:40>(v12149)
  t963 = extract<39:32>(v12149)
  t964 = extract<31:24>(v12149)
  t965 = extract<23:16>(v12149)
  t966 = extract<15:8>(v12149)
  t967 = extract<63:56>(v12174)
  t968 = extract<55:48>(v12174)
  t969 = extract<47:40>(v12174)
  t970 = extract<39:32>(v12174)
  t971 = extract<31:24>(v12174)
  t972 = extract<23:16>(v12174)
  t973 = extract<15:8>(v12174)
  t974 = extract<63:56>(v12310)
  t975 = extract<55:48>(v12310)
  t976 = extract<47:40>(v12310)
  t977 = extract<39:32>(v12310)
  t978 = extract<31:24>(v12310)
  t979 = extract<23:16>(v12310)
  t980 = extract<15:8>(v12310)
  t981 = extract<63:56>(v12480)
  t982 = extract<55:48>(v12480)
  t983 = extract<47:40>(v12480)
  t984 = extract<39:32>(v12480)
  t985 = extract<31:24>(v12480)
  t986 = extract<23:16>(v12480)
  t987 = extract<15:8>(v12480)
  t988 = extract<63:56>(v12563)
  t989 = extract<55:48>(v12563)
  t990 = extract<47:40>(v12563)
  t991 = extract<39:32>(v12563)
  t992 = extract<31:24>(v12563)
  t993 = extract<23:16>(v12563)
  t994 = extract<15:8>(v12563)
  t995 = extract<63:56>(v12803)
  t996 = extract<55:48>(v12803)
  t997 = extract<47:40>(v12803)
  t998 = extract<39:32>(v12803)
  t999 = extract<31:24>(v12803)
  t1000 = extract<23:16>(v12803)
  t1001 = extract<15:8>(v12803)
  t1002 = extract<63:56>(v12816)
  t1003 = extract<55:48>(v12816)
  t1004 = extract<47:40>(v12816)
  t1005 = extract<39:32>(v12816)
  t1006 = extract<31:24>(v12816)
  t1007 = extract<23:16>(v12816)
  t1008 = extract<15:8>(v12816)
  t1009 = extract<63:56>(v12829)
  t1010 = extract<55:48>(v12829)
  t1011 = extract<47:40>(v12829)
  t1012 = extract<39:32>(v12829)
  t1013 = extract<31:24>(v12829)
  t1014 = extract<23:16>(v12829)
  t1015 = extract<15:8>(v12829)
  t1016 = extract<63:56>(v12582)
  t1017 = extract<55:48>(v12582)
  t1018 = extract<47:40>(v12582)
  t1019 = extract<39:32>(v12582)
  t1020 = extract<31:24>(v12582)
  t1021 = extract<23:16>(v12582)
  t1022 = extract<15:8>(v12582)
  t1023 = extract<63:56>(v12990)
  t1024 = extract<55:48>(v12990)
  t1025 = extract<47:40>(v12990)
  t1026 = extract<39:32>(v12990)
  t1027 = extract<31:24>(v12990)
  t1028 = extract<23:16>(v12990)
  t1029 = extract<15:8>(v12990)
  t1030 = extract<63:56>(v13449)
  t1031 = extract<55:48>(v13449)
  t1032 = extract<47:40>(v13449)
  t1033 = extract<39:32>(v13449)
  t1034 = extract<31:24>(v13449)
  t1035 = extract<23:16>(v13449)
  t1036 = extract<15:8>(v13449)
  t1037 = extract<63:56>(v13536)
  t1038 = extract<55:48>(v13536)
  t1039 = extract<47:40>(v13536)
  t1040 = extract<39:32>(v13536)
  t1041 = extract<31:24>(v13536)
  t1042 = extract<23:16>(v13536)
  t1043 = extract<15:8>(v13536)
  t1044 = extract<63:56>(v13704)
  t1045 = extract<55:48>(v13704)
  t1046 = extract<47:40>(v13704)
  t1047 = extract<39:32>(v13704)
  t1048 = extract<31:24>(v13704)
  t1049 = extract<23:16>(v13704)
  t1050 = extract<15:8>(v13704)
  t1051 = extract<63:56>(v13741)
  t1052 = extract<55:48>(v13741)
  t1053 = extract<47:40>(v13741)
  t1054 = extract<39:32>(v13741)
  t1055 = extract<31:24>(v13741)
  t1056 = extract<23:16>(v13741)
  t1057 = extract<15:8>(v13741)
  t1058 = extract<63:56>(v13960)
  t1059 = extract<55:48>(v13960)
  t1060 = extract<47:40>(v13960)
  t1061 = extract<39:32>(v13960)
  t1062 = extract<31:24>(v13960)
  t1063 = extract<23:16>(v13960)
  t1064 = extract<15:8>(v13960)
  t1065 = extract<63:56>(v14123)
  t1066 = extract<55:48>(v14123)
  t1067 = extract<47:40>(v14123)
  t1068 = extract<39:32>(v14123)
  t1069 = extract<31:24>(v14123)
  t1070 = extract<23:16>(v14123)
  t1071 = extract<15:8>(v14123)
  t1072 = extract<63:56>(v14307)
  t1073 = extract<55:48>(v14307)
  t1074 = extract<47:40>(v14307)
  t1075 = extract<39:32>(v14307)
  t1076 = extract<31:24>(v14307)
  t1077 = extract<23:16>(v14307)
  t1078 = extract<15:8>(v14307)
  t1079 = extract<63:56>(v14339)
  t1080 = extract<55:48>(v14339)
  t1081 = extract<47:40>(v14339)
  t1082 = extract<39:32>(v14339)
  t1083 = extract<31:24>(v14339)
  t1084 = extract<23:16>(v14339)
  t1085 = extract<15:8>(v14339)
  t1086 = extract<63:56>(v14337)
  t1087 = extract<55:48>(v14337)
  t1088 = extract<47:40>(v14337)
  t1089 = extract<39:32>(v14337)
  t1090 = extract<31:24>(v14337)
  t1091 = extract<23:16>(v14337)
  t1092 = extract<15:8>(v14337)
  t1093 = extract<7:0>(v14503)
  t1094 = (0x2 * extract<7:0>(v14503))
  t1095 = (0x3 * extract<7:0>(v14503))
  t1096 = (0x4 * extract<7:0>(v14503))
  t1097 = (0x5 * extract<7:0>(v14503))
  t1098 = (0x6 * extract<7:0>(v14503))
  t1099 = (0x7 * extract<7:0>(v14503))
  t1100 = (0x8 * extract<7:0>(v14503))
  t1101 = (0x9 * extract<7:0>(v14503))
  t1102 = (0xa * extract<7:0>(v14503))
  t1103 = (0xb * extract<7:0>(v14503))
  t1104 = (0xc * extract<7:0>(v14503))
  t1105 = (0xd * extract<7:0>(v14503))
  t1106 = (0xe * extract<7:0>(v14503))
  t1107 = (0xf * extract<7:0>(v14503))
  t1108 = (0x10 * extract<7:0>(v14503))
  t1109 = (0x11 * extract<7:0>(v14503))
  t1110 = (0x12 * extract<7:0>(v14503))
  t1111 = (0x13 * extract<7:0>(v14503))
  t1112 = (0x14 * extract<7:0>(v14503))
  t1113 = (0x15 * extract<7:0>(v14503))
  t1114 = (0x16 * extract<7:0>(v14503))
  t1115 = (0x17 * extract<7:0>(v14503))
  t1116 = (0x18 * extract<7:0>(v14503))
  t1117 = (0x19 * extract<7:0>(v14503))
  t1118 = (0x1a * extract<7:0>(v14503))
  t1119 = (0x1b * extract<7:0>(v14503))
  t1120 = (0x1c * extract<7:0>(v14503))
  t1121 = (0x1d * extract<7:0>(v14503))
  t1122 = (0x1e * extract<7:0>(v14503))
  t1123 = (0x1f * extract<7:0>(v14503))
  t1124 = (0x20 * extract<7:0>(v14503))
  t1125 = (0x21 * extract<7:0>(v14503))
  t1126 = (0x22 * extract<7:0>(v14503))
  t1127 = (0x23 * extract<7:0>(v14503))
  t1128 = (0x24 * extract<7:0>(v14503))
  t1129 = (0x25 * extract<7:0>(v14503))
  t1130 = (0x26 * extract<7:0>(v14503))
  t1131 = (0x27 * extract<7:0>(v14503))
  t1132 = (0x28 * extract<7:0>(v14503))
  t1133 = (0x29 * extract<7:0>(v14503))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b758ff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ab6fc1: mov rbp, rsp
    rbp = v2770;

    // 0x140ab6fcb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140ab6fd3: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140ab6fdb: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140ab7002: mov rax, rcx
    rax = v2809;

    // 0x140ab7067: or rax, rsi
    rax = v2876;

    // 0x140ab7075: add r10, rcx
    r10 = v2977;

    // 0x140ab7085: mov rdx, rdi
    rdx = v2794;

    // 0x140ab7088: mov rsi, rdi
    rsi = v2794;

    // 0x140ab708b: shr rsi, 0x28
    rsi = t1;

    // 0x140ab708f: mov rax, rdi
    rax = v2794;

    // 0x140ab7092: neg rax
    rax = t2;

    // 0x140ab709f: and rax, rdi
    rax = t3;

    // 0x140ab70a7: sub rcx, rdx
    rcx = t4;

    // 0x140ab70aa: and rcx, rdi
    rcx = t5;

    // 0x140ab70b1: sbb esi, -1
    rsi = t6;

    // 0x140ab70bc: sbb esi, 0
    rsi = t7;

    // 0x140ab70bf: neg esi
    rsi = t8;

    // 0x140ab70c1: shr esi, 0x17
    rsi = t9;

    // 0x140ab70c4: and esi, 1
    rsi = t10;

    // 0x140ab70c7: mov rcx, rdx
    rcx = v3025;

    // 0x140ab70ca: mov rax, rdx
    rax = v3025;

    // 0x140ab70cd: shr rax, 0x3f
    rax = t11;

    // 0x140ab70d1: mov edx, eax
    rdx = t12;

    // 0x140ab70d3: and dl, sil
    rdx = t13;

    // 0x140ab70e0: mov r10, rcx
    r10 = v3133;

    // 0x140ab70e3: mov r9, rcx
    r9 = v3133;

    // 0x140ab70e6: xor r10, rdi
    r10 = t14;

    // 0x140ab70e9: imul r10, rdi
    r10 = t15;

    // 0x140ab70ed: mov rcx, r10
    rcx = v3167;

    // 0x140ab70f0: shr rcx, 0x3c
    rcx = t16;

    // 0x140ab70f4: mov r8, r10
    r8 = v3167;

    // 0x140ab70f7: shr r8, 0x20
    r8 = t17;

    // 0x140ab70fb: shr r8, cl
    r8 = t18;

    // 0x140ab70fe: xor dl, sil
    rdx = t19;

    // 0x140ab7101: xor r8, r10
    r8 = t20;

    // 0x140ab7104: imul r8, rdi
    r8 = t21;

    // 0x140ab7112: mov r10, r9
    r10 = v3158;

    // 0x140ab7115: xor r10, rdi
    r10 = t22;

    // 0x140ab7118: imul r10, rdi
    r10 = t23;

    // 0x140ab711c: mov rcx, r10
    rcx = v3225;

    // 0x140ab711f: shr rcx, 0x3c
    rcx = t24;

    // 0x140ab7123: mov rsi, r10
    rsi = v3225;

    // 0x140ab7126: shr rsi, 0x20
    rsi = t25;

    // 0x140ab712a: shr rsi, cl
    rsi = t26;

    // 0x140ab712d: xor rsi, r10
    rsi = t27;

    // 0x140ab7130: imul rsi, rdi
    rsi = t28;

    // 0x140ab7134: xor r8, rsi
    r8 = t29;

    // 0x140ab7141: xor rdi, r8
    rdi = t30;

    // 0x140ab714e: mov r11, r9
    r11 = v3158;

    // 0x140ab7151: xor r11, r10
    r11 = t31;

    // 0x140ab7154: imul r11, r10
    r11 = t32;

    // 0x140ab7158: mov rcx, r11
    rcx = v3292;

    // 0x140ab715b: shr rcx, 0x3c
    rcx = t33;

    // 0x140ab715f: mov r8, r11
    r8 = v3292;

    // 0x140ab7162: shr r8, 0x20
    r8 = t34;

    // 0x140ab7166: shr r8, cl
    r8 = t35;

    // 0x140ab7169: xor r8, r11
    r8 = t36;

    // 0x140ab716c: imul r8, r10
    r8 = t37;

    // 0x140ab7170: xor r8, rsi
    r8 = t38;

    // 0x140ab717d: mov r11, r9
    r11 = v3158;

    // 0x140ab7187: xor r11, r10
    r11 = t39;

    // 0x140ab718a: imul r11, r10
    r11 = t40;

    // 0x140ab718e: mov rcx, r11
    rcx = v3361;

    // 0x140ab7191: shr rcx, 0x3c
    rcx = t41;

    // 0x140ab7195: mov rbx, r11
    rbx = v3361;

    // 0x140ab7198: shr rbx, 0x20
    rbx = t42;

    // 0x140ab719c: shr rbx, cl
    rbx = t43;

    // 0x140ab71a9: xor rcx, r8
    rcx = t44;

    // 0x140ab71ac: or rcx, rdi
    rcx = t45;

    // 0x140ab71af: xor rbx, r11
    rbx = t46;

    // 0x140ab71b2: imul rbx, r10
    rbx = t47;

    // 0x140ab71b6: xor rbx, rsi
    rbx = t48;

    // 0x140ab71c3: xor rsi, rbx
    rsi = t49;

    // 0x140ab71c6: xor dl, 1
    rdx = t50;

    // 0x140ab71c9: or rsi, rcx
    rsi = t51;

    // 0x140ab71cc: setne cl
    rcx = t52;

    // 0x140ab71cf: and cl, dl
    rcx = t53;

    // 0x140ab71d1: and al, cl
    rax = t54;

    // 0x140ab71d3: xor al, cl
    rax = t55;

    // 0x140ab71d5: movzx eax, al
    rax = t56;

    // 0x140ab71dc: add r9, -0x7fdc
    r9 = t57;

    // 0x140ab71e3: imul r9, rax
    r9 = t58;

    // 0x140ab71e7: add r9, 0x803f
    r9 = t59;

    // 0x140ab71ee: mov ebx, r9d
    rbx = t60;

    // 0x140ab71f1: shr ebx, 0xe
    rbx = t61;

    // 0x140ab71fa: mov eax, ebx
    rax = t61;

    // 0x140ab71fc: and eax, r11d
    rax = t62;

    // 0x140ab7202: mov ecx, r9d
    rcx = t63;

    // 0x140ab7205: and ecx, r11d
    rcx = t64;

    // 0x140ab720e: lea r15d, [r9 + r8]
    r15 = t65;

    // 0x140ab7212: mov esi, r15d
    rsi = t65;

    // 0x140ab7215: and esi, r11d
    rsi = t66;

    // 0x140ab721b: mov edx, ebx
    rdx = t61;

    // 0x140ab721d: adc dx, 0
    rdx = t67;

    // 0x140ab7221: or ebx, 3
    rbx = t68;

    // 0x140ab7224: mov edi, ebx
    rdi = t68;

    // 0x140ab7226: sub edi, edx
    rdi = t69;

    // 0x140ab7228: lea r14d, [rdx + 3]
    r14 = t70;

    // 0x140ab722c: mov r13d, r14d
    r13 = t70;

    // 0x140ab722f: and r13d, r11d
    r13 = t71;

    // 0x140ab7232: mov eax, r9d
    rax = t72;

    // 0x140ab7235: or eax, r8d
    rax = t73;

    // 0x140ab7238: mov edx, eax
    rdx = t73;

    // 0x140ab723a: sub edx, r9d
    rdx = t74;

    // 0x140ab723d: mov ecx, edx
    rcx = t74;

    // 0x140ab723f: and ecx, r11d
    rcx = t75;

    // 0x140ab7242: add edx, 0x141
    rdx = t76;

    // 0x140ab7248: and edx, r11d
    rdx = t77;

    // 0x140ab7254: setb r10b
    r10 = t78;

    // 0x140ab725d: setne dl
    rdx = t79;

    // 0x140ab7260: sub r15d, eax
    r15 = t80;

    // 0x140ab7263: and r15d, r11d
    r15 = t81;

    // 0x140ab726d: seta r8b
    r8 = t82;

    // 0x140ab7271: add edi, r8d
    rdi = t83;

    // 0x140ab7274: sub edi, edx
    rdi = t84;

    // 0x140ab7276: lea eax, [rdi + r10]
    rax = t85;

    // 0x140ab727a: and eax, r11d
    rax = t86;

    // 0x140ab7281: sete al
    rax = t87;

    // 0x140ab7284: and r10b, al
    r10 = t88;

    // 0x140ab7287: lea eax, [rbx + r8]
    rax = t89;

    // 0x140ab728b: neg eax
    rax = t90;

    // 0x140ab7292: sete al
    rax = t91;

    // 0x140ab7295: sub r14d, ebx
    r14 = t92;

    // 0x140ab7298: sub r14d, r8d
    r14 = t93;

    // 0x140ab729b: mov ebx, r8d
    rbx = t94;

    // 0x140ab729e: and bl, al
    rbx = t95;

    // 0x140ab72a0: and r14d, r11d
    r14 = t96;

    // 0x140ab72a7: mov al, byte ptr [r12 + 0x120]
    rax = t97;

    // 0x140ab72b2: seta r14b
    r14 = t98;

    // 0x140ab72b6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140ab72c1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140ab72d3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140ab72dc: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140ab72e8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140ab72f7: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140ab7333: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140ab7342: mov r15, qword ptr [r12 + 0x30]
    r15 = v2050;

    // 0x140ab7347: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140ab7359: mov rcx, qword ptr [rbp - 8]
    rcx = v2985;

    // 0x140ab735d: mov sil, byte ptr [rbp - 0x78]
    rsi = t99;

    // 0x140ab7365: and edi, r11d
    rdi = t100;

    // 0x140ab7368: or r14b, bl
    r14 = t101;

    // 0x140ab736f: setne al
    rax = t102;

    // 0x140ab7372: sete cl
    rcx = t103;

    // 0x140ab7375: add r14b, r10b
    r14 = t104;

    // 0x140ab7378: and dl, cl
    rdx = t105;

    // 0x140ab737a: or dl, al
    rdx = t106;

    // 0x140ab7381: sbb r14b, dl
    r14 = t107;

    // 0x140ab738e: mov r10, qword ptr [rbp - 0x80]
    r10 = v2796;

    // 0x140ab739c: mov rax, qword ptr [rbp - 0x98]
    rax = v3158;

    // 0x140ab73a3: sub rax, rdx
    rax = t108;

    // 0x140ab73b0: add rcx, rax
    rcx = t109;

    // 0x140ab73b3: imul rcx, qword ptr [rbp - 0x70]
    rcx = t110;

    // 0x140ab73c9: mov rax, rdx
    rax = v4073;

    // 0x140ab73d0: mov rdx, rcx
    rdx = v4111;

    // 0x140ab73d3: imul rdx, rdi
    rdx = t111;

    // 0x140ab73d7: add rdx, rax
    rdx = t112;

    // 0x140ab73e1: and r14b, 8
    r14 = t113;

    // 0x140ab73e5: shr r14b, 3
    r14 = t114;

    // 0x140ab73e9: add r15, rdx
    r15 = t115;

    // 0x140ab73f3: mov eax, r9d
    rax = t116;

    // 0x140ab73fb: mov rdx, rax
    rdx = v4193;

    // 0x140ab73fe: or rdx, rcx
    rdx = t117;

    // 0x140ab7401: add rcx, rax
    rcx = t118;

    // 0x140ab7404: neg rdx
    rdx = t119;

    // 0x140ab7407: lea rdi, [rax + rdx]
    rdi = t120;

    // 0x140ab740b: add rdi, 0xffc0
    rdi = t121;

    // 0x140ab7417: seta dl
    rdx = t122;

    // 0x140ab741d: sbb edx, 0
    rdx = t123;

    // 0x140ab742a: and rdi, rax
    rdi = t124;

    // 0x140ab742d: shl rdx, 0x28
    rdx = t125;

    // 0x140ab7431: or rdi, rdx
    rdi = t126;

    // 0x140ab743b: movzx r9d, r14b
    r9 = t127;

    // 0x140ab743f: mov rdx, r9
    rdx = v4302;

    // 0x140ab7442: imul rdx, rdi
    rdx = t128;

    // 0x140ab7454: mov rax, rdi
    rax = v4282;

    // 0x140ab7457: imul rax, rcx
    rax = t129;

    // 0x140ab7465: mov rcx, rdx
    rcx = v4306;

    // 0x140ab7468: imul rcx, rdi
    rcx = t130;

    // 0x140ab746c: add rcx, rax
    rcx = t131;

    // 0x140ab746f: mov rdx, rcx
    rdx = v4337;

    // 0x140ab7486: mov r11, qword ptr [rbp - 0x18]
    r11 = v2809;

    // 0x140ab748a: mov rax, r11
    rax = v4367;

    // 0x140ab749d: add r8, rdx
    r8 = t132;

    // 0x140ab74a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x140ab74b5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2955;

    // 0x140ab74bd: add rcx, rdi
    rcx = v4410;

    // 0x140ab7516: mov rdi, r11
    rdi = v4367;

    // 0x140ab7529: mov rdi, rbx
    rdi = v4429;

    // 0x140ab7533: add rax, rcx
    rax = v4572;

    // 0x140ab7540: mov bl, byte ptr [rbp - 0x60]
    rbx = t133;

    // 0x140ab754d: mov rax, rcx
    rax = v4596;

    // 0x140ab7550: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3899;

    // 0x140ab7554: sub rax, rsi
    rax = t134;

    // 0x140ab7566: mov rax, rdx
    rax = v4408;

    // 0x140ab7569: mov rdi, rdx
    rdi = v4408;

    // 0x140ab756f: mov rsi, rcx
    rsi = v4596;

    // 0x140ab757c: mov rdx, r10
    rdx = v4071;

    // 0x140ab75b6: mov r11, qword ptr [rbp - 0x28]
    r11 = v2906;

    // 0x140ab75ba: imul r10, r11
    r10 = v4662;

    // 0x140ab75d2: mov r10, rcx
    r10 = v4735;

    // 0x140ab75ef: mov rbx, rdx
    rbx = v4643;

    // 0x140ab7616: mov r14, rcx
    r14 = v4793;

    // 0x140ab7619: mov r12, qword ptr [rbp - 0x88]
    r12 = v2876;

    // 0x140ab762e: mov rdi, r15
    rdi = v4625;

    // 0x140ab7631: xor rdi, rsi
    rdi = v4809;

    // 0x140ab7638: mov rcx, rdi
    rcx = v4820;

    // 0x140ab763f: mov rax, rdi
    rax = v4820;

    // 0x140ab7649: add r14, rdx
    r14 = v4801;

    // 0x140ab7664: mov r14, r15
    r14 = v4625;

    // 0x140ab7667: mov rsi, r15
    rsi = v4625;

    // 0x140ab766a: xor rsi, rdx
    rsi = v4879;

    // 0x140ab7671: mov rcx, rsi
    rcx = v4892;

    // 0x140ab7678: mov rdi, rsi
    rdi = v4892;

    // 0x140ab76a7: mov r15, r9
    r15 = v4302;

    // 0x140ab76ae: imul r10, r9
    r10 = t135;

    // 0x140ab76b4: mov r13, rbx
    r13 = v4763;

    // 0x140ab76be: mov r8, r11
    r8 = v4708;

    // 0x140ab76cb: imul r15, rsi
    r15 = t136;

    // 0x140ab76d9: add rcx, r15
    rcx = t137;

    // 0x140ab76dc: imul rcx, rdx
    rcx = v5002;

    // 0x140ab76e0: mov r11, rcx
    r11 = v5010;

    // 0x140ab770d: mov rdi, r14
    rdi = v4881;

    // 0x140ab7710: xor rdi, rsi
    rdi = v5063;

    // 0x140ab7717: mov rcx, rdi
    rcx = v5074;

    // 0x140ab771e: mov r9, rdi
    r9 = v5074;

    // 0x140ab775c: mov rdi, r14
    rdi = v4881;

    // 0x140ab7766: xor rdi, rsi
    rdi = v5159;

    // 0x140ab776d: mov rcx, rdi
    rcx = v5181;

    // 0x140ab7774: mov r9, rdi
    r9 = v5181;

    // 0x140ab7785: mov rsi, r8
    rsi = v4992;

    // 0x140ab77b5: mov r9, rdx
    r9 = v5273;

    // 0x140ab77c9: mov rsi, r14
    rsi = v4881;

    // 0x140ab77cc: xor rsi, rdx
    rsi = v5293;

    // 0x140ab77d3: mov rcx, rsi
    rcx = v5304;

    // 0x140ab77da: mov rdi, rsi
    rdi = v5304;

    // 0x140ab77f2: sub r15, r11
    r15 = t138;

    // 0x140ab7802: add r8, r15
    r8 = t139;

    // 0x140ab7809: mov rax, r15
    rax = v5362;

    // 0x140ab780c: sub rax, r8
    rax = v5392;

    // 0x140ab7819: add r11, rax
    r11 = t140;

    // 0x140ab7826: mov r14, qword ptr [rbp - 0x38]
    r14 = v3873;

    // 0x140ab782a: mov rsi, r14
    rsi = v5414;

    // 0x140ab7834: mov rcx, rsi
    rcx = v5425;

    // 0x140ab783b: mov rdi, rsi
    rdi = v5425;

    // 0x140ab784f: mov rdx, r14
    rdx = v5414;

    // 0x140ab7859: mov rcx, rdx
    rcx = v5465;

    // 0x140ab7860: mov rax, rdx
    rax = v5465;

    // 0x140ab7892: mov rdx, r14
    rdx = v5414;

    // 0x140ab789c: mov rcx, rdx
    rcx = v5543;

    // 0x140ab78a3: mov r9, rdx
    r9 = v5543;

    // 0x140ab78ce: mov r9, r14
    r9 = v5414;

    // 0x140ab78d8: mov rcx, r9
    rcx = v5610;

    // 0x140ab78df: mov rbx, r9
    rbx = v5610;

    // 0x140ab7903: mov rsi, r12
    rsi = v4803;

    // 0x140ab7908: mov r12, r13
    r12 = v4972;

    // 0x140ab7939: mov rcx, r14
    rcx = v5739;

    // 0x140ab7940: mov rdx, r14
    rdx = v5739;

    // 0x140ab7943: mov r9, r14
    r9 = v5739;

    // 0x140ab7954: mov r14, qword ptr [rbp - 0x30]
    r14 = v4710;

    // 0x140ab795b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4849;

    // 0x140ab7962: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4932;

    // 0x140ab7978: add rdx, r15
    rdx = t141;

    // 0x140ab797b: sub rdx, r8
    rdx = v5815;

    // 0x140ab797e: sub rdx, r11
    rdx = v5823;

    // 0x140ab798b: add rax, rdx
    rax = t142;

    // 0x140ab798e: add r10, qword ptr [rbp - 0xa0]
    r10 = t143;

    // 0x140ab7995: add r10, qword ptr [rbp - 0xa8]
    r10 = t144;

    // 0x140ab799c: add r10, r8
    r10 = v5857;

    // 0x140ab799f: add r10, r11
    r10 = v5865;

    // 0x140ab79ac: add rcx, r10
    rcx = t145;

    // 0x140ab79b7: mov r10, rdx
    r10 = v5893;

    // 0x140ab79ba: add rcx, rax
    rcx = v5883;

    // 0x140ab79df: mov rsi, rdi
    rsi = v5947;

    // 0x140ab79e2: mov rax, qword ptr [rbp - 0x48]
    rax = v3860;

    // 0x140ab79e6: sub rsi, rax
    rsi = t146;

    // 0x140ab79e9: mov r9, qword ptr [rbp - 8]
    r9 = v4302;

    // 0x140ab79ed: imul rsi, r9
    rsi = t147;

    // 0x140ab79fa: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4881;

    // 0x140ab7a01: mov rdx, r13
    rdx = v5990;

    // 0x140ab7a07: add rax, rsi
    rax = t148;

    // 0x140ab7a18: sub rdx, rax
    rdx = t149;

    // 0x140ab7a1b: mov r12, qword ptr [rbp - 0x10]
    r12 = v4974;

    // 0x140ab7a1f: imul rdx, r12
    rdx = v6015;

    // 0x140ab7a23: sub rcx, rax
    rcx = t149;

    // 0x140ab7a26: mov r8, rax
    r8 = v6001;

    // 0x140ab7a29: sub rcx, rdx
    rcx = t150;

    // 0x140ab7a2c: mov rax, qword ptr [rbp - 0x58]
    rax = v3886;

    // 0x140ab7a30: sub rax, r8
    rax = t151;

    // 0x140ab7a33: sub rax, rdx
    rax = t152;

    // 0x140ab7a36: add rsi, rdx
    rsi = t153;

    // 0x140ab7a39: add rdx, r8
    rdx = t154;

    // 0x140ab7a3c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5273;

    // 0x140ab7a47: sub rax, rcx
    rax = v6057;

    // 0x140ab7a4a: add rsi, rcx
    rsi = v6065;

    // 0x140ab7a4d: add rdx, rcx
    rdx = v6073;

    // 0x140ab7a50: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5686;

    // 0x140ab7a58: add rsi, rax
    rsi = v6095;

    // 0x140ab7a5b: add rdx, rax
    rdx = v6103;

    // 0x140ab7a5e: neg rsi
    rsi = t155;

    // 0x140ab7a65: mov r15, r10
    r15 = v5904;

    // 0x140ab7a6c: add rdx, rsi
    rdx = v6125;

    // 0x140ab7a6f: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4111;

    // 0x140ab7a76: add r10, qword ptr [rbp - 0xf0]
    r10 = t156;

    // 0x140ab7a8a: imul rax, r10
    rax = t157;

    // 0x140ab7a98: add rcx, rax
    rcx = t158;

    // 0x140ab7a9b: imul rcx, r9
    rcx = t159;

    // 0x140ab7a9f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4140;

    // 0x140ab7aa6: mov rax, qword ptr [rbp - 0xd8]
    rax = v4410;

    // 0x140ab7aad: add rax, r8
    rax = t160;

    // 0x140ab7ab0: sub rax, rcx
    rax = t161;

    // 0x140ab7abd: add rsi, rax
    rsi = t162;

    // 0x140ab7aca: mov r11, qword ptr [rbp - 0x20]
    r11 = v2792;

    // 0x140ab7ad2: add rax, r8
    rax = t163;

    // 0x140ab7ad5: imul rsi, r12
    rsi = v6225;

    // 0x140ab7ad9: sub rax, rcx
    rax = t164;

    // 0x140ab7adc: sub rax, rsi
    rax = t165;

    // 0x140ab7ae9: add r8, rax
    r8 = t166;

    // 0x140ab7af0: mov r12, r14
    r12 = v6081;

    // 0x140ab7af3: mov rax, qword ptr [rbp - 0x108]
    rax = v4173;

    // 0x140ab7afa: sub rax, rcx
    rax = t167;

    // 0x140ab7afd: sub rax, rsi
    rax = t168;

    // 0x140ab7b00: sub rax, r8
    rax = v6295;

    // 0x140ab7b03: mov r9, rax
    r9 = v6303;

    // 0x140ab7b10: add rax, r9
    rax = t169;

    // 0x140ab7b1d: imul r9, r10
    r9 = t170;

    // 0x140ab7b21: add r9, rcx
    r9 = t171;

    // 0x140ab7b24: add r9, rsi
    r9 = t172;

    // 0x140ab7b27: add r9, r8
    r9 = v6337;

    // 0x140ab7b34: add rsi, r9
    rsi = t173;

    // 0x140ab7b37: mov rcx, r15
    rcx = v6145;

    // 0x140ab7b3a: or rcx, rbx
    rcx = v6111;

    // 0x140ab7b41: add rsi, rax
    rsi = v6355;

    // 0x140ab7b56: add r8, r11
    r8 = v6235;

    // 0x140ab7b6a: imul rax, qword ptr [rbp - 0x110]
    rax = t174;

    // 0x140ab7b83: imul rax, qword ptr [rbp - 0x50]
    rax = t175;

    // 0x140ab7b91: mov r8, r13
    r8 = v5990;

    // 0x140ab7bd0: mov r11, rax
    r11 = v6554;

    // 0x140ab7bde: or r13, r11
    r13 = v6564;

    // 0x140ab7c11: mov r14, qword ptr [rbp - 0x118]
    r14 = v2673;

    // 0x140ab7c18: mov rax, qword ptr [rbp - 0x28]
    rax = v5906;

    // 0x140ab7c27: mov rax, qword ptr [rbp - 0x48]
    rax = v6394;

    // 0x140ab7c4c: or rax, r9
    rax = v6748;

    // 0x140ab7c5d: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4337;

    // 0x140ab7c64: add rax, rsi
    rax = v6768;

    // 0x140ab7c67: add rdx, rsi
    rdx = v6768;

    // 0x140ab7c6a: mov r8, qword ptr [rbp - 0x50]
    r8 = v6446;

    // 0x140ab7c6e: add r8, qword ptr [rbp - 0x20]
    r8 = t176;

    // 0x140ab7c72: mov r10, qword ptr [rbp - 0x10]
    r10 = v4974;

    // 0x140ab7c76: imul rax, r10
    rax = v6770;

    // 0x140ab7c7a: sub rdx, rax
    rdx = t177;

    // 0x140ab7c7d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4389;

    // 0x140ab7c84: sub rsi, rax
    rsi = t178;

    // 0x140ab7c87: add r8, rax
    r8 = t179;

    // 0x140ab7c8e: sub rsi, rdx
    rsi = v6812;

    // 0x140ab7c91: add r8, rdx
    r8 = v6820;

    // 0x140ab7c98: add r8, rsi
    r8 = v6840;

    // 0x140ab7cac: mov r8, qword ptr [rbp - 0x130]
    r8 = v3925;

    // 0x140ab7cb3: mov rdx, r8
    rdx = v6873;

    // 0x140ab7cba: add rdx, rdi
    rdx = v5947;

    // 0x140ab7cbd: mov rbx, qword ptr [rbp - 8]
    rbx = v4302;

    // 0x140ab7cc1: imul rdx, rbx
    rdx = t180;

    // 0x140ab7cc5: mov rsi, r12
    rsi = v6283;

    // 0x140ab7cc8: mov r13, r12
    r13 = v6283;

    // 0x140ab7ccb: or rsi, r10
    rsi = v6796;

    // 0x140ab7cd5: sub rax, rdx
    rax = t181;

    // 0x140ab7cd8: imul rax, rsi
    rax = v6917;

    // 0x140ab7cea: mov r9, r8
    r9 = v6873;

    // 0x140ab7cfb: add rsi, rdx
    rsi = v6891;

    // 0x140ab7cfe: sub r8, rdx
    r8 = t181;

    // 0x140ab7d01: add rsi, rax
    rsi = t182;

    // 0x140ab7d04: sub r8, rax
    r8 = t183;

    // 0x140ab7d0b: add r8, rsi
    r8 = v6959;

    // 0x140ab7d15: mov r12, qword ptr [rbp - 0xe0]
    r12 = v5254;

    // 0x140ab7d1c: mov rax, r12
    rax = v6998;

    // 0x140ab7d1f: mov r15, qword ptr [rbp - 0x100]
    r15 = v5137;

    // 0x140ab7d29: mov rdx, rcx
    rdx = v6365;

    // 0x140ab7d2c: mov rsi, rcx
    rsi = v6365;

    // 0x140ab7d33: mov r11, qword ptr [rbp - 0x158]
    r11 = v2942;

    // 0x140ab7d3a: or rdx, r11
    rdx = v7026;

    // 0x140ab7d3d: mov r8, qword ptr [rbp - 0x40]
    r8 = v5050;

    // 0x140ab7d41: or rdx, r8
    rdx = v7035;

    // 0x140ab7d51: imul rax, rdx
    rax = v7051;

    // 0x140ab7d71: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3158;

    // 0x140ab7d78: sub rdx, qword ptr [rbp - 0x30]
    rdx = t184;

    // 0x140ab7d86: add rax, rdx
    rax = t185;

    // 0x140ab7d89: mov edx, ebx
    rdx = t127;

    // 0x140ab7d8b: xor dl, 1
    rdx = t186;

    // 0x140ab7d8e: or rsi, r10
    rsi = v6796;

    // 0x140ab7d91: mov rbx, r10
    rbx = v6796;

    // 0x140ab7d94: or rsi, r13
    rsi = v7111;

    // 0x140ab7d97: movzx edx, dl
    rdx = t187;

    // 0x140ab7d9a: or rsi, rdx
    rsi = t188;

    // 0x140ab7d9d: imul rsi, rax
    rsi = t189;

    // 0x140ab7da1: add rsi, rdi
    rsi = t190;

    // 0x140ab7dab: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3964;

    // 0x140ab7dc0: mov r9, qword ptr [rbp - 0x148]
    r9 = v3951;

    // 0x140ab7dda: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2796;

    // 0x140ab7dde: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5717;

    // 0x140ab7df9: mov r8, r15
    r8 = v7002;

    // 0x140ab7e09: or rdx, r10
    rdx = v7212;

    // 0x140ab7e14: add rdx, qword ptr [rbp - 0x70]
    rdx = v4472;

    // 0x140ab7e4e: mov r10, qword ptr [rbp - 0x150]
    r10 = v3977;

    // 0x140ab7e55: mov rsi, r10
    rsi = v7336;

    // 0x140ab7e58: imul rsi, rax
    rsi = t191;

    // 0x140ab7e5c: add rdi, rsi
    rdi = t192;

    // 0x140ab7e5f: mov r11, qword ptr [rbp - 8]
    r11 = v4302;

    // 0x140ab7e63: imul rdi, r11
    rdi = t193;

    // 0x140ab7e67: sub rsi, rdi
    rsi = t194;

    // 0x140ab7e6a: add rdx, rsi
    rdx = t195;

    // 0x140ab7e6d: imul rdx, rbx
    rdx = v7366;

    // 0x140ab7e7e: add r8, rsi
    r8 = t196;

    // 0x140ab7e81: mov r9, rsi
    r9 = v7358;

    // 0x140ab7e84: sub r9, rdx
    r9 = t197;

    // 0x140ab7e91: add rsi, r9
    rsi = t198;

    // 0x140ab7e98: sub r8, rdx
    r8 = t199;

    // 0x140ab7e9b: sub r8, rsi
    r8 = v7419;

    // 0x140ab7ea8: add r9, r8
    r9 = t200;

    // 0x140ab7eba: imul r8, r10
    r8 = t201;

    // 0x140ab7ec1: imul rax, r10
    rax = t202;

    // 0x140ab7ec5: sub rax, rdi
    rax = t203;

    // 0x140ab7ec8: sub rax, rdx
    rax = t204;

    // 0x140ab7ecb: sub rax, rsi
    rax = v7474;

    // 0x140ab7ece: sub rax, r9
    rax = v7482;

    // 0x140ab7ed6: add rdi, r8
    rdi = t205;

    // 0x140ab7ed9: add rdi, rdx
    rdi = t206;

    // 0x140ab7edc: add rdi, rsi
    rdi = v7510;

    // 0x140ab7edf: add rdi, r9
    rdi = v7518;

    // 0x140ab7ee2: add rdi, rax
    rdi = v7526;

    // 0x140ab7f03: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3912;

    // 0x140ab7f10: imul rdx, r11
    rdx = t207;

    // 0x140ab7f1e: sub rax, rdx
    rax = t208;

    // 0x140ab7f2b: add rsi, rdx
    rsi = t209;

    // 0x140ab7f32: add rsi, rax
    rsi = v7598;

    // 0x140ab7f3c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3847;

    // 0x140ab7f53: imul rdx, r11
    rdx = t210;

    // 0x140ab7f61: sub rax, rdx
    rax = t211;

    // 0x140ab7f6e: add rsi, rdx
    rsi = t212;

    // 0x140ab7f75: add rsi, rax
    rsi = v7665;

    // 0x140ab7f97: add rdx, rax
    rdx = v7702;

    // 0x140ab7fc0: add rdx, rax
    rdx = v7735;

    // 0x140ab7fdc: imul r8, r11
    r8 = t213;

    // 0x140ab7fea: imul rsi, r11
    rsi = t214;

    // 0x140ab7ff8: add rax, rsi
    rax = t215;

    // 0x140ab7ffb: imul rax, rbx
    rax = v7790;

    // 0x140ab7fff: sub rsi, rax
    rsi = t216;

    // 0x140ab800c: add rdx, rsi
    rdx = t217;

    // 0x140ab8013: sub rsi, rdx
    rsi = v7802;

    // 0x140ab8016: mov r9, rsi
    r9 = v7824;

    // 0x140ab8023: add rsi, r9
    rsi = t218;

    // 0x140ab802b: add r8, rdi
    r8 = t219;

    // 0x140ab802e: add r8, rax
    r8 = t220;

    // 0x140ab8031: add r8, rdx
    r8 = v7856;

    // 0x140ab8034: add r8, rsi
    r8 = v7864;

    // 0x140ab8041: add rax, r8
    rax = t221;

    // 0x140ab8044: add rax, qword ptr [rbp - 0x28]
    rax = t222;

    // 0x140ab8048: mov r12, r14
    r12 = v6672;

    // 0x140ab8052: pop rbp
    rbp = v2057;

    // 0x140466507: mov rsp, r12
    rsp = v7898;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6158;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6376;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6852;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6979;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7067;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7142;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7534;

    // 0x1401bb085: mov rax, rdx
    rax = v7982;

    // 0x1401bb088: mov rdi, rcx
    rdi = v7926;

    // 0x1401bb095: mov r10, rax
    r10 = v8060;

    // 0x1401bb098: imul r10, rdx
    r10 = t223;

    // 0x1401bb09c: mov rbx, r10
    rbx = v8068;

    // 0x1401bb09f: shr rbx, 0x20
    rbx = t224;

    // 0x1401bb0a3: mov rcx, r10
    rcx = v8068;

    // 0x1401bb0a6: shr rcx, 0x3c
    rcx = t225;

    // 0x1401bb0aa: shr rbx, cl
    rbx = t226;

    // 0x1401bb0ad: xor rbx, r10
    rbx = t227;

    // 0x1401bb0b0: imul rbx, rdx
    rbx = t228;

    // 0x1401bb0b4: xor rbx, rax
    rbx = t229;

    // 0x1401bb0b7: shl rdi, 0x1b
    rdi = t230;

    // 0x1401bb0bb: imul ebp, ebx, 0x85761c1
    rbp = t231;

    // 0x1401bb0c1: xor ebp, 0x5d34c86a
    rbp = t232;

    // 0x1401bb0c7: or rdi, r9
    rdi = t233;

    // 0x1401bb205: sete cl
    rcx = t234;

    // 0x1401bb208: imul eax, ebx, 0xf9f6392c
    rax = t235;

    // 0x1401bb20e: xor eax, ebp
    rax = t236;

    // 0x1401bb215: sete al
    rax = t237;

    // 0x1401bb218: or al, cl
    rax = t238;

    // 0x1401bb21e: pop rbx
    rbx = v7976;

    // 0x1401bb21f: pop rbp
    rbp = v7968;

    // 0x1401bb220: pop rdi
    rdi = v7978;

    // 0x1401bb221: pop rsi
    rsi = v7946;

    // 0x14038d0ae: pop rax
    rax = v8175;

    // 0x14038d0c9: pop rax
    rax = v8425;

    // 0x14038d18b: pop rbx
    rbx = v8190;

    // 0x14038d18c: pop rax
    rax = v8472;

    // 0x141e59713: mov rax, qword ptr [r12]
    rax = v8821;

    // 0x140043ee4: mov rbp, rsp
    rbp = v8927;

    // 0x140043eee: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v8459;

    // 0x140043ef6: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8888;

    // 0x140043f1d: mov rsi, rdx
    rsi = v8979;

    // 0x140043f20: mov rax, rdi
    rax = v8949;

    // 0x140043f26: mov rdx, rax
    rdx = v8985;

    // 0x140043f30: mov r8, rax
    r8 = v8995;

    // 0x140043f33: mov r15, rax
    r15 = v8995;

    // 0x140043f39: mov r11, r8
    r11 = v9001;

    // 0x140043f49: mov r9, rax
    r9 = v9013;

    // 0x140043f59: mov r8, rdi
    r8 = v8949;

    // 0x140043f5f: mov r10, rax
    r10 = v9035;

    // 0x140043f83: mov rax, rdx
    rax = v8993;

    // 0x140043f8d: mov r13, r11
    r13 = v9009;

    // 0x140043f94: imul rcx, rsi
    rcx = v9085;

    // 0x140043fba: mov r14, qword ptr [r12 + 8]
    r14 = v8150;

    // 0x140043fbf: add r14, r11
    r14 = t239;

    // 0x140043fc9: add r11, qword ptr [r12 + 0x50]
    r11 = t240;

    // 0x140043fd5: mov r14, r8
    r14 = v9033;

    // 0x140043fdc: mov r8, qword ptr [r12 + 0xe8]
    r8 = v7956;

    // 0x140043fe4: add r8, r9
    r8 = t241;

    // 0x140043fee: add rdx, qword ptr [r12 + 0x100]
    rdx = t242;

    // 0x14004400c: mov rdx, qword ptr [r12]
    rdx = v8854;

    // 0x140044017: mov rdx, qword ptr [r12 + 0x48]
    rdx = v7936;

    // 0x140044020: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v8534;

    // 0x14004402f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v8550;

    // 0x14004403b: mov rdx, qword ptr [r12 + 0x108]
    rdx = v7964;

    // 0x14004404a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v8193;

    // 0x140044059: mov rdx, qword ptr [r12 + 0x128]
    rdx = v8068;

    // 0x140044068: mov rdx, qword ptr [r12 + 0x150]
    rdx = v8547;

    // 0x140044074: mov r8, qword ptr [r12 + 0x158]
    r8 = v8196;

    // 0x14004407c: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8064;

    // 0x14004408b: mov r11, qword ptr [r12 + 0x30]
    r11 = v7932;

    // 0x140044090: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v7960;

    // 0x1400440a9: mov rdi, r13
    rdi = v9087;

    // 0x1400440bc: imul r10, rsi
    r10 = v9420;

    // 0x140044127: add r11, rcx
    r11 = t243;

    // 0x14004412e: add rdx, rcx
    rdx = t244;

    // 0x14004414c: mov rdx, r8
    rdx = v9369;

    // 0x14004414f: mov r13, r15
    r13 = v8999;

    // 0x140044152: sub rdx, r15
    rdx = t245;

    // 0x140044166: add rcx, rdx
    rcx = t246;

    // 0x140044173: add rdi, rcx
    rdi = t247;

    // 0x140044176: imul rdi, r9
    rdi = v9650;

    // 0x140044188: mov r10, rsi
    r10 = v9662;

    // 0x14004418b: xor r10, rdi
    r10 = v9664;

    // 0x140044192: mov rcx, r10
    rcx = v9675;

    // 0x140044199: mov rdx, r10
    rdx = v9675;

    // 0x1400441b0: mov r14, rsi
    r14 = v9662;

    // 0x1400441b3: xor r14, r11
    r14 = v9711;

    // 0x1400441ba: mov rcx, r14
    rcx = v9722;

    // 0x1400441c1: mov r10, r14
    r10 = v9722;

    // 0x1400441c8: shr r10, cl
    r10 = v9737;

    // 0x1400441e3: mov r11, rsi
    r11 = v9662;

    // 0x1400441ed: xor r11, rdi
    r11 = v9773;

    // 0x1400441f4: mov rcx, r11
    rcx = v9795;

    // 0x1400441fb: mov r14, r11
    r14 = v9795;

    // 0x140044230: mov rax, qword ptr [rbp - 0x60]
    rax = v9356;

    // 0x140044234: mov r10, rax
    r10 = v9871;

    // 0x140044237: sub r10, r13
    r10 = t248;

    // 0x14004423a: mov rdi, rax
    rdi = v9871;

    // 0x14004423d: neg rdi
    rdi = t249;

    // 0x14004424e: sub rdi, rax
    rdi = t250;

    // 0x140044254: or r15, rcx
    r15 = v9826;

    // 0x140044265: xor rsi, r14
    rsi = v9930;

    // 0x14004426c: mov rcx, rsi
    rcx = v9939;

    // 0x140044273: mov r15, rsi
    r15 = v9939;

    // 0x14004429f: imul rdi, rax
    rdi = v9906;

    // 0x1400442a3: mov rsi, rax
    rsi = v10000;

    // 0x1400442aa: add rdi, r10
    rdi = t251;

    // 0x1400442ba: add r8, r14
    r8 = t252;

    // 0x1400442bd: neg r8
    r8 = t253;

    // 0x1400442c0: lea rax, [r8 + rbp]
    rax = t254;

    // 0x1400442c4: add rax, -0x160
    rax = t255;

    // 0x1400442d4: add rdx, rax
    rdx = t256;

    // 0x1400442d7: imul rdi, r9
    rdi = v10024;

    // 0x1400442ea: mov rax, rcx
    rax = v10081;

    // 0x1400442ed: mov rdi, rcx
    rdi = v10081;

    // 0x1400442f0: xor rax, r10
    rax = v10083;

    // 0x1400442f7: mov rcx, rax
    rcx = v10096;

    // 0x1400442fe: mov r13, rax
    r13 = v10096;

    // 0x140044315: mov r11, rdi
    r11 = v10087;

    // 0x140044318: xor r11, rax
    r11 = v10132;

    // 0x14004431f: mov rcx, r11
    rcx = v10143;

    // 0x140044326: mov r15, r11
    r15 = v10143;

    // 0x14004435c: mov r11, rdi
    r11 = v10087;

    // 0x140044363: xor r11, rax
    r11 = v10213;

    // 0x14004436a: mov rcx, r11
    rcx = v10235;

    // 0x140044371: mov r15, r11
    r15 = v10235;

    // 0x1400443a4: mov r11, rdi
    r11 = v10087;

    // 0x1400443a7: xor r11, rax
    r11 = v10303;

    // 0x1400443ae: mov rcx, r11
    rcx = v10314;

    // 0x1400443b5: mov r15, r11
    r15 = v10314;

    // 0x1400443bc: shr r15, cl
    r15 = v10329;

    // 0x1400443ef: imul rax, rdx
    rax = v10069;

    // 0x1400443f3: add r14, qword ptr [rbp - 0x10]
    r14 = t257;

    // 0x140044401: add r15, r14
    r15 = t258;

    // 0x140044404: add r15, rax
    r15 = t259;

    // 0x140044414: mov rax, qword ptr [rbp - 0x18]
    rax = v9009;

    // 0x140044428: imul rcx, qword ptr [rbp - 8]
    rcx = v10463;

    // 0x140044454: imul rsi, r9
    rsi = v10502;

    // 0x14004449d: imul r8, r9
    r8 = v10577;

    // 0x1400444a1: mov rbx, r9
    rbx = v9606;

    // 0x1400444b5: mov rax, qword ptr [rbp - 0x88]
    rax = v9371;

    // 0x1400444bc: mov r10, rax
    r10 = v10622;

    // 0x1400444c6: mov rcx, r10
    rcx = v10633;

    // 0x1400444cd: mov r14, r10
    r14 = v10633;

    // 0x1400444eb: mov r8, rax
    r8 = v10622;

    // 0x1400444ee: mov r9, rax
    r9 = v10622;

    // 0x1400444f8: mov rcx, r8
    rcx = v10694;

    // 0x1400444ff: mov rax, r8
    rax = v10694;

    // 0x140044516: mov r11, r9
    r11 = v10685;

    // 0x140044520: mov rcx, r11
    rcx = v10741;

    // 0x140044527: mov r10, r11
    r10 = v10741;

    // 0x14004453c: imul r15, rbx
    r15 = v10434;

    // 0x14004457d: mov rax, r9
    rax = v10685;

    // 0x140044587: mov rcx, rax
    rcx = v10864;

    // 0x14004458e: mov r10, rax
    r10 = v10864;

    // 0x1400445e2: mov r8, r9
    r8 = v10685;

    // 0x1400445ec: mov rcx, r8
    rcx = v10982;

    // 0x1400445f3: mov r9, r8
    r9 = v10982;

    // 0x140044639: mov rbx, rax
    rbx = v11076;

    // 0x14004464a: mov r10, qword ptr [rbp - 0x60]
    r10 = v9356;

    // 0x14004464e: mov r9, r10
    r9 = v11098;

    // 0x140044651: xor r9, rax
    r9 = t260;

    // 0x140044654: imul r9, rax
    r9 = t261;

    // 0x140044658: mov rcx, r9
    rcx = v11109;

    // 0x14004465b: shr rcx, 0x3c
    rcx = t262;

    // 0x14004465f: mov rsi, r9
    rsi = v11109;

    // 0x140044662: shr rsi, 0x20
    rsi = t263;

    // 0x140044666: shr rsi, cl
    rsi = t264;

    // 0x140044673: mov r8, r10
    r8 = v11098;

    // 0x140044676: mov r11, r10
    r11 = v11098;

    // 0x140044679: xor r8, rdi
    r8 = t265;

    // 0x14004467c: imul r8, rdi
    r8 = t266;

    // 0x140044680: mov rcx, r8
    rcx = v11151;

    // 0x140044683: shr rcx, 0x3c
    rcx = t267;

    // 0x140044687: mov r10, r8
    r10 = v11151;

    // 0x14004468a: shr r10, 0x20
    r10 = t268;

    // 0x14004468e: shr r10, cl
    r10 = t269;

    // 0x140044691: xor rsi, r9
    rsi = t270;

    // 0x140044694: imul rsi, rax
    rsi = t271;

    // 0x140044698: xor r10, r8
    r10 = t272;

    // 0x14004469b: imul r10, rdi
    r10 = t273;

    // 0x14004469f: xor r10, rsi
    r10 = t274;

    // 0x1400446ac: xor r9, r10
    r9 = t275;

    // 0x1400446b9: mov rdi, r11
    rdi = v11142;

    // 0x1400446bc: xor rdi, rax
    rdi = t276;

    // 0x1400446bf: imul rdi, rax
    rdi = t277;

    // 0x1400446c3: mov rcx, rdi
    rcx = v11229;

    // 0x1400446c6: shr rcx, 0x3c
    rcx = t278;

    // 0x1400446ca: mov r8, rdi
    r8 = v11229;

    // 0x1400446cd: shr r8, 0x20
    r8 = t279;

    // 0x1400446d1: shr r8, cl
    r8 = t280;

    // 0x1400446d4: xor r8, rdi
    r8 = t281;

    // 0x1400446d7: imul r8, rax
    r8 = t282;

    // 0x1400446db: xor r8, rsi
    r8 = t283;

    // 0x1400446e8: xor rcx, r8
    rcx = t284;

    // 0x1400446ef: mov r15, qword ptr [rbp - 0x50]
    r15 = v8951;

    // 0x1400446f6: mov rbx, qword ptr [rbp - 8]
    rbx = v8981;

    // 0x14004470a: sub rax, rdx
    rax = v11313;

    // 0x14004470d: imul rax, rdi
    rax = v11315;

    // 0x140044711: or rcx, r9
    rcx = t285;

    // 0x140044714: sete dil
    rdi = t286;

    // 0x140044722: mov r9, r11
    r9 = v11142;

    // 0x140044725: xor r9, r8
    r9 = t287;

    // 0x140044728: imul r9, r8
    r9 = t288;

    // 0x14004472c: mov rcx, r9
    rcx = v11347;

    // 0x14004472f: shr rcx, 0x3c
    rcx = t289;

    // 0x140044733: mov r10, r9
    r10 = v11347;

    // 0x140044736: shr r10, 0x20
    r10 = t290;

    // 0x14004473a: shr r10, cl
    r10 = t291;

    // 0x14004473d: xor r10, r9
    r10 = t292;

    // 0x140044740: imul r10, r8
    r10 = t293;

    // 0x140044744: and bl, dil
    rbx = t294;

    // 0x140044747: xor r10, rsi
    r10 = t295;

    // 0x140044759: sete dil
    rdi = t296;

    // 0x14004475d: mov r10, rdi
    r10 = v11418;

    // 0x14004476a: mov r8, r11
    r8 = v11142;

    // 0x14004476d: xor r8, rdi
    r8 = t297;

    // 0x140044770: imul r8, rdi
    r8 = t298;

    // 0x140044774: mov rcx, r8
    rcx = v11433;

    // 0x140044777: shr rcx, 0x3c
    rcx = t299;

    // 0x14004477b: mov r9, r8
    r9 = v11433;

    // 0x14004477e: shr r9, 0x20
    r9 = t300;

    // 0x140044782: shr r9, cl
    r9 = t301;

    // 0x140044785: movzx ecx, bl
    rcx = t302;

    // 0x140044788: and r10d, ecx
    r10 = t303;

    // 0x14004478f: xor r9, r8
    r9 = t304;

    // 0x140044792: imul r9, rdi
    r9 = t305;

    // 0x140044796: xor r9, rsi
    r9 = t306;

    // 0x140044799: add rax, rdx
    rax = v11323;

    // 0x14004479c: sub r9, rax
    r9 = t307;

    // 0x1400447a9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9278;

    // 0x1400447ad: mov r8, rsi
    r8 = v11521;

    // 0x1400447b7: mov rcx, r8
    rcx = v11532;

    // 0x1400447be: mov r11, r8
    r11 = v11532;

    // 0x1400447d2: add rdx, r9
    rdx = t308;

    // 0x1400447d5: imul rdx, r10
    rdx = t309;

    // 0x1400447e6: sub rbx, rdx
    rbx = t310;

    // 0x1400447fa: mov r8, rsi
    r8 = v11521;

    // 0x140044804: mov rcx, r8
    rcx = v11615;

    // 0x14004480b: mov r9, r8
    r9 = v11615;

    // 0x140044836: mov r8, rsi
    r8 = v11521;

    // 0x140044840: mov rcx, r8
    rcx = v11682;

    // 0x140044847: mov r14, r8
    r14 = v11682;

    // 0x140044879: mov rcx, rsi
    rcx = v11747;

    // 0x140044880: mov r8, rsi
    r8 = v11747;

    // 0x1400448a4: mov r8, qword ptr [rbp - 0xc0]
    r8 = v9606;

    // 0x1400448b5: imul rbx, rsi
    rbx = v11585;

    // 0x1400448ce: mov r11, r8
    r11 = v11810;

    // 0x1400448d7: mov r14, rcx
    r14 = v11865;

    // 0x1400448e4: mov r8, qword ptr [rbp - 0x58]
    r8 = v10087;

    // 0x1400448e8: xor r8, rdi
    r8 = v11874;

    // 0x1400448ef: mov rcx, r8
    rcx = v11885;

    // 0x1400448f6: mov r9, r8
    r9 = v11885;

    // 0x14004490d: sub r9, rdx
    r9 = t311;

    // 0x140044910: sub r9, rbx
    r9 = t312;

    // 0x14004491d: add rdi, r9
    rdi = t313;

    // 0x14004492a: mov r9, qword ptr [rbp - 0x90]
    r9 = v9662;

    // 0x140044931: xor r9, r8
    r9 = v11966;

    // 0x140044938: mov rcx, r9
    rcx = v11977;

    // 0x14004493f: mov r10, r9
    r10 = v11977;

    // 0x140044949: mov r15, qword ptr [rbp - 0x38]
    r15 = v10000;

    // 0x140044962: imul rdi, r14
    rdi = v11958;

    // 0x140044969: sub r10, rdx
    r10 = t314;

    // 0x14004496c: sub r10, rbx
    r10 = t315;

    // 0x14004496f: sub r10, rdi
    r10 = t316;

    // 0x14004497c: add rcx, r10
    rcx = t317;

    // 0x140044986: add rax, rdx
    rax = t318;

    // 0x140044989: add rax, rbx
    rax = t319;

    // 0x14004498c: add rax, rdi
    rax = t320;

    // 0x140044999: add rdi, rax
    rdi = t321;

    // 0x14004499c: mov rdx, r15
    rdx = v12008;

    // 0x1400449a3: imul rcx, r15
    rcx = v12082;

    // 0x1400449a7: add rdi, rcx
    rdi = t322;

    // 0x1400449ae: mov r9, qword ptr [rbp - 0x80]
    r9 = v11467;

    // 0x1400449b2: mov r15, r9
    r15 = v12168;

    // 0x1400449b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11295;

    // 0x1400449b9: or r15, rdi
    r15 = t323;

    // 0x1400449c0: mov r10, qword ptr [rbp - 0x18]
    r10 = v11076;

    // 0x1400449c4: or r15, r10
    r15 = v12174;

    // 0x1400449c7: mov rax, qword ptr [rbp - 0xf8]
    rax = v9147;

    // 0x1400449ce: imul rax, r15
    rax = t324;

    // 0x1400449d2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9166;

    // 0x1400449d6: sub rcx, rax
    rcx = t325;

    // 0x1400449d9: add rax, qword ptr [rbp - 0x20]
    rax = t326;

    // 0x1400449e7: add r8, rax
    r8 = t327;

    // 0x1400449ea: mov rax, r14
    rax = v11872;

    // 0x1400449f0: mov rdx, rdi
    rdx = v12172;

    // 0x1400449fd: or rdx, rax
    rdx = v12257;

    // 0x140044a00: mov rdi, rdx
    rdi = v12264;

    // 0x140044a07: mov rdx, rax
    rdx = v12237;

    // 0x140044a11: mov rax, rcx
    rax = v12209;

    // 0x140044a14: imul rax, rdx
    rax = v12304;

    // 0x140044a18: add r8, rax
    r8 = t328;

    // 0x140044a38: mov rdx, r10
    rdx = v12192;

    // 0x140044a3b: or r9, r10
    r9 = v12168;

    // 0x140044a3e: or r9, rdi
    r9 = t329;

    // 0x140044a41: mov r10, qword ptr [rbp - 0x68]
    r10 = v9551;

    // 0x140044a45: imul r10, r9
    r10 = t330;

    // 0x140044a49: imul r9, qword ptr [rbp - 0x108]
    r9 = t331;

    // 0x140044a5b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9304;

    // 0x140044a5f: imul rdi, rsi
    rdi = t332;

    // 0x140044a6d: mov r13, rax
    r13 = v12392;

    // 0x140044a70: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9450;

    // 0x140044a7a: add rdi, r13
    rdi = t333;

    // 0x140044a81: add rcx, rdi
    rcx = v12396;

    // 0x140044a84: mov rbx, rcx
    rbx = v12418;

    // 0x140044a91: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10956;

    // 0x140044a98: mov r8, r12
    r8 = v12430;

    // 0x140044a9b: xor r8, rdx
    r8 = v12428;

    // 0x140044aa2: mov rcx, r8
    rcx = v12441;

    // 0x140044aa9: mov r11, r8
    r11 = v12441;

    // 0x140044ab3: mov rcx, rsi
    rcx = v12386;

    // 0x140044ab6: sub rcx, rbx
    rcx = t334;

    // 0x140044ab9: add rcx, rax
    rcx = t335;

    // 0x140044abc: mov rbx, rcx
    rbx = v12480;

    // 0x140044ad4: mov r8, r12
    r8 = v12430;

    // 0x140044ad7: xor r8, rax
    r8 = v12512;

    // 0x140044ade: mov rcx, r8
    rcx = v12523;

    // 0x140044ae5: mov rsi, r8
    rsi = v12523;

    // 0x140044af6: add r10, r14
    r10 = t336;

    // 0x140044afd: add r9, qword ptr [rbp - 0xa0]
    r9 = t337;

    // 0x140044b04: mov r10, qword ptr [rbp - 8]
    r10 = v12174;

    // 0x140044b08: imul r10, rbx
    r10 = t338;

    // 0x140044b0c: mov rax, qword ptr [rbp - 0x50]
    rax = v8951;

    // 0x140044b42: mov rdx, r12
    rdx = v12430;

    // 0x140044b45: xor rdx, r11
    rdx = v12649;

    // 0x140044b4c: mov rcx, rdx
    rcx = v12660;

    // 0x140044b53: mov rax, rdx
    rax = v12660;

    // 0x140044b82: xor r12, r8
    r12 = v12719;

    // 0x140044b89: mov rcx, r12
    rcx = v12728;

    // 0x140044b90: mov rdx, r12
    rdx = v12728;

    // 0x140044bb9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8817;

    // 0x140044bc0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12149;

    // 0x140044bc7: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12310;

    // 0x140044bcf: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12563;

    // 0x140044bde: mov rsi, rdx
    rsi = v12801;

    // 0x140044bef: sub r13, rdi
    r13 = v12398;

    // 0x140044bf2: add rdi, qword ptr [rbp - 0x110]
    rdi = v9470;

    // 0x140044bf9: sub r13, r10
    r13 = t339;

    // 0x140044bfc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v12480;

    // 0x140044c00: sub rdx, r10
    rdx = t340;

    // 0x140044c03: add rdi, r10
    rdi = t341;

    // 0x140044c06: mov r8, qword ptr [rbp - 0x58]
    r8 = v10087;

    // 0x140044c0d: lea rax, [r9 + r13]
    rax = v12886;

    // 0x140044c11: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11821;

    // 0x140044c18: imul rax, r10
    rax = v12922;

    // 0x140044c1c: add r13, r8
    r13 = v12886;

    // 0x140044c1f: sub r13, rax
    r13 = t342;

    // 0x140044c22: sub rdx, rax
    rdx = t343;

    // 0x140044c25: add rdi, rax
    rdi = t344;

    // 0x140044c28: mov r12, qword ptr [rbp - 0x40]
    r12 = v11872;

    // 0x140044c2c: imul r13, r12
    r13 = v12938;

    // 0x140044c30: sub rdx, r13
    rdx = t345;

    // 0x140044c33: add rdi, r13
    rdi = t346;

    // 0x140044c36: mov r13, qword ptr [rbp - 0x38]
    r13 = v12008;

    // 0x140044c3a: imul rdx, r13
    rdx = v12968;

    // 0x140044c3e: add rdi, rdx
    rdi = t347;

    // 0x140044c48: mov rbx, rsi
    rbx = v12853;

    // 0x140044c4b: imul r15, qword ptr [rbp - 0x120]
    r15 = t348;

    // 0x140044c5c: mov rax, qword ptr [rbp - 0x50]
    rax = v8951;

    // 0x140044c68: mov rdi, rax
    rdi = v13040;

    // 0x140044c75: mov rsi, r8
    rsi = v12912;

    // 0x140044c78: xor rsi, rdx
    rsi = v13050;

    // 0x140044c7f: mov rcx, rsi
    rcx = v13061;

    // 0x140044c86: mov rax, rsi
    rax = v13061;

    // 0x140044ca1: mov rsi, r8
    rsi = v12912;

    // 0x140044cb1: xor rsi, rdx
    rsi = v13123;

    // 0x140044cb8: mov rcx, rsi
    rcx = v13132;

    // 0x140044cbb: mov rdi, rsi
    rdi = v13132;

    // 0x140044cf7: mov r8, qword ptr [rbp - 0x90]
    r8 = v9662;

    // 0x140044cfe: mov rdx, r8
    rdx = v13200;

    // 0x140044d01: xor rdx, rax
    rdx = v13198;

    // 0x140044d08: mov rcx, rdx
    rcx = v13211;

    // 0x140044d0f: mov rdi, rdx
    rdi = v13211;

    // 0x140044d2a: mov rdx, r8
    rdx = v13200;

    // 0x140044d2d: xor rdx, rax
    rdx = v13251;

    // 0x140044d34: mov rcx, rdx
    rcx = v13262;

    // 0x140044d37: mov r8, rdx
    r8 = v13262;

    // 0x140044d69: mov r8, qword ptr [rbp - 0x128]
    r8 = v9532;

    // 0x140044d70: sub r8, r15
    r8 = t349;

    // 0x140044d73: add r15, qword ptr [rbp - 0x30]
    r15 = t350;

    // 0x140044d84: mov rdi, rsi
    rdi = v13190;

    // 0x140044d8a: add rdi, r8
    rdi = v13330;

    // 0x140044d90: add rdx, r8
    rdx = v13330;

    // 0x140044d93: add r8, r14
    r8 = v13330;

    // 0x140044d96: imul r8, r10
    r8 = v13389;

    // 0x140044d9a: sub rdi, r8
    rdi = t351;

    // 0x140044d9d: sub rdx, r8
    rdx = t352;

    // 0x140044da0: add r15, r8
    r15 = t353;

    // 0x140044da3: imul rdi, r12
    rdi = v13401;

    // 0x140044da7: sub rdx, rdi
    rdx = t354;

    // 0x140044daa: add r15, rdi
    r15 = t355;

    // 0x140044dad: imul rdx, r13
    rdx = v13429;

    // 0x140044db1: add r15, rdx
    r15 = t356;

    // 0x140044dbb: mov rdi, qword ptr [rbp - 0x138]
    rdi = v9227;

    // 0x140044dcc: add rdi, rdx
    rdi = t357;

    // 0x140044dcf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11076;

    // 0x140044dd7: mov r8, qword ptr [rbp - 0x140]
    r8 = v9246;

    // 0x140044dde: sub r8, rdx
    r8 = v13486;

    // 0x140044de1: sub rdi, rdx
    rdi = v13472;

    // 0x140044de4: add rdx, qword ptr [rbp - 0xa0]
    rdx = v9035;

    // 0x140044deb: imul r8, qword ptr [rbp - 8]
    r8 = t358;

    // 0x140044df0: sub rdi, r8
    rdi = t359;

    // 0x140044df3: add rdx, r8
    rdx = t360;

    // 0x140044df6: imul rdi, qword ptr [rbp - 0x20]
    rdi = v13516;

    // 0x140044dfb: add rdx, rdi
    rdx = t361;

    // 0x140044e05: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11059;

    // 0x140044e13: mov r11, qword ptr [rbp - 0xf0]
    r11 = v10840;

    // 0x140044e1d: or r11, qword ptr [rbp - 0x80]
    r11 = t362;

    // 0x140044e21: or r11, qword ptr [rbp - 0x10]
    r11 = t363;

    // 0x140044e2f: imul rdx, r11
    rdx = t364;

    // 0x140044e3d: add rdi, rdx
    rdi = t365;

    // 0x140044e4f: mov r8, qword ptr [rbp - 0x150]
    r8 = v9330;

    // 0x140044e56: sub r9, r8
    r9 = t366;

    // 0x140044e59: mov r15, r10
    r15 = v12924;

    // 0x140044e5c: imul r9, r10
    r9 = v13620;

    // 0x140044e60: mov rdx, rsi
    rdx = v13190;

    // 0x140044e63: sub rdx, r8
    rdx = t366;

    // 0x140044e66: mov rdi, rcx
    rdi = v13320;

    // 0x140044e69: sub rdi, r8
    rdi = t366;

    // 0x140044e6c: add r8, r9
    r8 = t367;

    // 0x140044e6f: sub rdx, r9
    rdx = t368;

    // 0x140044e72: sub rdi, r9
    rdi = t369;

    // 0x140044e75: imul rdx, r12
    rdx = v13662;

    // 0x140044e79: mov r10, r12
    r10 = v12962;

    // 0x140044e7c: add r8, rdx
    r8 = t370;

    // 0x140044e7f: sub rdi, rdx
    rdi = t371;

    // 0x140044e82: imul rdi, r13
    rdi = v13692;

    // 0x140044e86: add rdi, r8
    rdi = t372;

    // 0x140044e89: mov r12, rbx
    r12 = v13009;

    // 0x140044e9d: imul rdx, r11
    rdx = t373;

    // 0x140044eab: add rdi, rdx
    rdi = t374;

    // 0x140044eae: imul rdi, qword ptr [rbp - 0x158]
    rdi = t375;

    // 0x140044ed4: mov rdi, rdx
    rdi = v13784;

    // 0x140044ed7: mov r14, qword ptr [rbp - 0x60]
    r14 = v9356;

    // 0x140044edb: sub rdi, r14
    rdi = t376;

    // 0x140044ede: imul rdi, r15
    rdi = v13796;

    // 0x140044ee2: mov r13, r15
    r13 = v13628;

    // 0x140044eff: mov r11, qword ptr [rbp - 0x130]
    r11 = v9885;

    // 0x140044f06: mov r8, r11
    r8 = v13866;

    // 0x140044f09: sub r8, rdi
    r8 = t377;

    // 0x140044f0c: lea r9, [r8 + rsi]
    r9 = t378;

    // 0x140044f10: imul r9, r10
    r9 = v13878;

    // 0x140044f14: mov r15, r10
    r15 = v13682;

    // 0x140044f2e: add r8, rax
    r8 = t379;

    // 0x140044f31: sub r8, r9
    r8 = t380;

    // 0x140044f34: add rdi, r14
    rdi = t381;

    // 0x140044f37: add rdi, r9
    rdi = t382;

    // 0x140044f3a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12008;

    // 0x140044f3e: imul r8, rbx
    r8 = v13930;

    // 0x140044f42: add rdi, r8
    rdi = t383;

    // 0x140044f57: mov r9, qword ptr [rbp - 0x88]
    r9 = v9371;

    // 0x140044f62: mov rdi, r14
    rdi = v13794;

    // 0x140044f65: sub rcx, r14
    rcx = t384;

    // 0x140044f68: mov r10, qword ptr [rbp - 0x18]
    r10 = v11076;

    // 0x140044f70: add rdi, rcx
    rdi = v13987;

    // 0x140044f73: mov r8, rdi
    r8 = v14003;

    // 0x140044f76: mov rdi, r11
    rdi = v13866;

    // 0x140044f79: sub rdi, rcx
    rdi = v14013;

    // 0x140044f7c: mov rcx, r9
    rcx = v13981;

    // 0x140044f7f: add rcx, rdi
    rcx = t385;

    // 0x140044f82: mov r9, qword ptr [rbp - 8]
    r9 = v12174;

    // 0x140044f86: imul rcx, r9
    rcx = t386;

    // 0x140044f8a: add r8, rcx
    r8 = t387;

    // 0x140044f8d: sub rdi, rcx
    rdi = t388;

    // 0x140044f90: add rdx, rdi
    rdx = t389;

    // 0x140044f93: imul rdx, r13
    rdx = v14055;

    // 0x140044f97: sub rdi, rdx
    rdi = t390;

    // 0x140044f9a: add rsi, rdi
    rsi = t391;

    // 0x140044f9d: imul rsi, r15
    rsi = v14075;

    // 0x140044fa1: add rdi, rax
    rdi = t392;

    // 0x140044fa4: sub rdi, rsi
    rdi = t393;

    // 0x140044fa7: imul rdi, rbx
    rdi = v14095;

    // 0x140044fab: add rdx, r8
    rdx = t394;

    // 0x140044fae: add rdx, rsi
    rdx = t395;

    // 0x140044fb1: add rdx, rdi
    rdx = t396;

    // 0x140045002: add rdx, rcx
    rdx = v14183;

    // 0x140045005: imul rdx, r9
    rdx = t397;

    // 0x140045009: sub rcx, rdx
    rcx = t398;

    // 0x140045016: add rsi, rcx
    rsi = t399;

    // 0x140045019: imul rsi, qword ptr [rbp - 0x20]
    rsi = v14207;

    // 0x14004501e: add rax, qword ptr [rbp - 0x98]
    rax = v9291;

    // 0x140045025: add rax, rdx
    rax = t400;

    // 0x140045028: add rax, rsi
    rax = t401;

    // 0x140045035: add rcx, rax
    rcx = t402;

    // 0x140045038: add rcx, qword ptr [rbp - 0x28]
    rcx = t403;

    // 0x140045043: pop rbp
    rbp = v8193;

    // 0x140394962: mov rsp, r12
    rsp = v13712;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12816;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12829;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7936;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7938;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8199;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12582;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12990;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13449;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13536;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13603;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13704;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13741;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13960;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8196;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14123;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v14343;

    // 0x1401b0888: mov rdi, rcx
    rdi = v14287;

    // 0x1401b0895: mov rdx, rcx
    rdx = v14287;

    // 0x1401b0898: imul rdx, rax
    rdx = t404;

    // 0x1401b089c: mov rbx, rdx
    rbx = v14417;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t405;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v14417;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t406;

    // 0x1401b08aa: shr rbx, cl
    rbx = t407;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t408;

    // 0x1401b08b0: imul rbx, rax
    rbx = t409;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t410;

    // 0x1401b08c1: imul rax, rbx
    rax = t411;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t412;

    // 0x1401b08d2: xor rcx, rax
    rcx = t413;

    // 0x1401b08df: imul rax, rbx
    rax = t414;

    // 0x1401b08ed: xor r8, rax
    r8 = t415;

    // 0x1401b08fa: imul rax, rbx
    rax = t416;

    // 0x1401b0905: sub r9, rax
    r9 = t417;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t432;
    *(uint8_t*)0x7fff001fee96 = t433;
    *(uint8_t*)0x7fff001fee95 = t434;
    *(uint8_t*)0x7fff001fee94 = t435;
    *(uint8_t*)0x7fff001fee93 = t436;
    *(uint8_t*)0x7fff001fee92 = t437;
    *(uint8_t*)0x7fff001fee91 = t438;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t439;
    *(uint8_t*)0x7fff001feece = t440;
    *(uint8_t*)0x7fff001feecd = t441;
    *(uint8_t*)0x7fff001feecc = t442;
    *(uint8_t*)0x7fff001feecb = t443;
    *(uint8_t*)0x7fff001feeca = t444;
    *(uint8_t*)0x7fff001feec9 = t445;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t460;
    *(uint8_t*)0x7fff001fef3e = t461;
    *(uint8_t*)0x7fff001fef3d = t462;
    *(uint8_t*)0x7fff001fef3c = t463;
    *(uint8_t*)0x7fff001fef3b = t464;
    *(uint8_t*)0x7fff001fef3a = t465;
    *(uint8_t*)0x7fff001fef39 = t466;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t467;
    *(uint8_t*)0x7fff001fef46 = t468;
    *(uint8_t*)0x7fff001fef45 = t469;
    *(uint8_t*)0x7fff001fef44 = t470;
    *(uint8_t*)0x7fff001fef43 = t471;
    *(uint8_t*)0x7fff001fef42 = t472;
    *(uint8_t*)0x7fff001fef41 = t473;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t481;
    *(uint8_t*)0x7fff001fef96 = t482;
    *(uint8_t*)0x7fff001fef95 = t483;
    *(uint8_t*)0x7fff001fef94 = t484;
    *(uint8_t*)0x7fff001fef93 = t485;
    *(uint8_t*)0x7fff001fef92 = t486;
    *(uint8_t*)0x7fff001fef91 = t487;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t488;
    *(uint8_t*)0x7fff001fef9e = t489;
    *(uint8_t*)0x7fff001fef9d = t490;
    *(uint8_t*)0x7fff001fef9c = t491;
    *(uint8_t*)0x7fff001fef9b = t492;
    *(uint8_t*)0x7fff001fef9a = t493;
    *(uint8_t*)0x7fff001fef99 = t494;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403e2b4b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b75910: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b75921: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ab6fc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ab6ffa: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2809;

    // 0x140ab6ffe: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x140ab7021: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe0cc0da12142ac52;

    // 0x140ab7028: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2876;

    // 0x140ab703c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2ebc499862746062;

    // 0x140ab7043: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2906;

    // 0x140ab7051: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2ebc499862746061;

    // 0x140ab7054: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x140ab7060: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v2942;

    // 0x140ab706a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2955;

    // 0x140ab7078: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2985;

    // 0x140ab70ad: cmp rax, 1
    *(bytes<0>*)<sym> = t502;

    // 0x140ab70b1: sbb esi, -1
    *(bytes<0>*)<sym> = t503;

    // 0x140ab70b9: cmp rcx, rax
    *(bytes<0>*)<sym> = t504;

    // 0x140ab70bc: sbb esi, 0
    *(bytes<0>*)<sym> = t505;

    // 0x140ab70bf: neg esi
    *(bytes<0>*)<sym> = t506;

    // 0x140ab70c1: shr esi, 0x17
    *(bytes<0>*)<sym> = t507;

    // 0x140ab70c4: and esi, 1
    *(bytes<0>*)<sym> = t508;

    // 0x140ab70d1: mov edx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x140ab7180: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t510;
    *(uint8_t*)0x7fff001fed9e = t511;
    *(uint8_t*)0x7fff001fed9d = t512;
    *(uint8_t*)0x7fff001fed9c = t513;
    *(uint8_t*)0x7fff001fed9b = t514;
    *(uint8_t*)0x7fff001fed9a = t515;
    *(uint8_t*)0x7fff001fed99 = t516;
    *(uint64_t*)0x7fff001fed98 = v3158;

    // 0x140ab71d5: movzx eax, al
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x140ab71d8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t519;
    *(uint8_t*)0x7fff001fedc6 = t520;
    *(uint8_t*)0x7fff001fedc5 = t521;
    *(uint8_t*)0x7fff001fedc4 = t522;
    *(uint8_t*)0x7fff001fedc3 = t523;
    *(uint8_t*)0x7fff001fedc2 = t524;
    *(uint8_t*)0x7fff001fedc1 = t525;
    *(uint64_t*)0x7fff001fedc0 = v3472;

    // 0x140ab71ee: mov ebx, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x140ab71f1: shr ebx, 0xe
    *(bytes<0>*)<sym> = t527;

    // 0x140ab71fc: and eax, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x140ab71ff: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t529;
    *(uint8_t*)0x7fff001fedca = t530;
    *(uint8_t*)0x7fff001fedc9 = t531;
    *(uint32_t*)0x7fff001fedc8 = v3520;

    // 0x140ab7202: mov ecx, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x140ab7205: and ecx, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x140ab720e: lea r15d, [r9 + r8]
    *(bytes<0>*)<sym> = t533;

    // 0x140ab7215: and esi, r11d
    *(bytes<0>*)<sym> = t534;

    // 0x140ab7218: cmp si, cx
    *(bytes<0>*)<sym> = t535;

    // 0x140ab7221: or ebx, 3
    *(bytes<0>*)<sym> = t536;

    // 0x140ab7226: sub edi, edx
    *(bytes<0>*)<sym> = t537;

    // 0x140ab7228: lea r14d, [rdx + 3]
    *(bytes<0>*)<sym> = t538;

    // 0x140ab722f: and r13d, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x140ab7232: mov eax, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x140ab7235: or eax, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x140ab723a: sub edx, r9d
    *(bytes<0>*)<sym> = t541;

    // 0x140ab723f: and ecx, r11d
    *(bytes<0>*)<sym> = t542;

    // 0x140ab7242: add edx, 0x141
    *(bytes<0>*)<sym> = t543;

    // 0x140ab7248: and edx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x140ab724e: cmp edx, 0x101
    *(bytes<0>*)<sym> = t545;

    // 0x140ab725a: cmp ecx, r8d
    *(bytes<0>*)<sym> = t546;

    // 0x140ab7260: sub r15d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x140ab7263: and r15d, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x140ab7269: cmp r15w, si
    *(bytes<0>*)<sym> = t549;

    // 0x140ab7271: add edi, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x140ab7274: sub edi, edx
    *(bytes<0>*)<sym> = t551;

    // 0x140ab7276: lea eax, [rdi + r10]
    *(bytes<0>*)<sym> = t552;

    // 0x140ab727a: and eax, r11d
    *(bytes<0>*)<sym> = t553;

    // 0x140ab727d: cmp ax, 3
    *(bytes<0>*)<sym> = t554;

    // 0x140ab7287: lea eax, [rbx + r8]
    *(bytes<0>*)<sym> = t555;

    // 0x140ab728b: neg eax
    *(bytes<0>*)<sym> = t556;

    // 0x140ab728d: test eax, 0x3ffd
    *(bytes<0>*)<sym> = t557;

    // 0x140ab7295: sub r14d, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x140ab7298: sub r14d, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x140ab729b: mov ebx, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x140ab72a0: and r14d, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x140ab72a3: cmp r14w, r13w
    *(bytes<0>*)<sym> = t562;

    // 0x140ab72ba: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3847;

    // 0x140ab72c6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
    *(uint64_t*)0x7fff001fede8 = v3860;

    // 0x140ab72cf: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3873;

    // 0x140ab72d8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t570;
    *(uint8_t*)0x7fff001fedde = t571;
    *(uint8_t*)0x7fff001feddd = t572;
    *(uint8_t*)0x7fff001feddc = t573;
    *(uint8_t*)0x7fff001feddb = t574;
    *(uint8_t*)0x7fff001fedda = t575;
    *(uint8_t*)0x7fff001fedd9 = t576;
    *(uint64_t*)0x7fff001fedd8 = v3886;

    // 0x140ab72e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t577;
    *(uint8_t*)0x7fff001fedf6 = t578;
    *(uint8_t*)0x7fff001fedf5 = t579;
    *(uint8_t*)0x7fff001fedf4 = t580;
    *(uint8_t*)0x7fff001fedf3 = t581;
    *(uint8_t*)0x7fff001fedf2 = t582;
    *(uint8_t*)0x7fff001fedf1 = t583;
    *(uint64_t*)0x7fff001fedf0 = v3899;

    // 0x140ab72f0: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3912;

    // 0x140ab72ff: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3925;

    // 0x140ab730e: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3938;

    // 0x140ab731d: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3951;

    // 0x140ab732c: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3964;

    // 0x140ab733b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t584;
    *(uint8_t*)0x7fff001fece6 = t585;
    *(uint8_t*)0x7fff001fece5 = t586;
    *(uint8_t*)0x7fff001fece4 = t587;
    *(uint8_t*)0x7fff001fece3 = t588;
    *(uint8_t*)0x7fff001fece2 = t589;
    *(uint8_t*)0x7fff001fece1 = t590;
    *(uint64_t*)0x7fff001fece0 = v3977;

    // 0x140ab7361: mov byte ptr [rax + rcx], sil
    *(uint8_t*)0x7fff001ff034 = 0x2;

    // 0x140ab7365: and edi, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x140ab736b: cmp di, 3
    *(bytes<0>*)<sym> = t592;

    // 0x140ab737c: cmp r13w, word ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t593;

    // 0x140ab7395: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v4073;

    // 0x140ab73b8: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t594;
    *(uint8_t*)0x7fff001fed4e = t595;
    *(uint8_t*)0x7fff001fed4d = t596;
    *(uint8_t*)0x7fff001fed4c = t597;
    *(uint8_t*)0x7fff001fed4b = t598;
    *(uint8_t*)0x7fff001fed4a = t599;
    *(uint8_t*)0x7fff001fed49 = t600;
    *(uint64_t*)0x7fff001fed48 = v4111;

    // 0x140ab73da: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t601;
    *(uint8_t*)0x7fff001fed3e = t602;
    *(uint8_t*)0x7fff001fed3d = t603;
    *(uint8_t*)0x7fff001fed3c = t604;
    *(uint8_t*)0x7fff001fed3b = t605;
    *(uint8_t*)0x7fff001fed3a = t606;
    *(uint8_t*)0x7fff001fed39 = t607;
    *(uint64_t*)0x7fff001fed38 = v4140;

    // 0x140ab73ec: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t608;
    *(uint8_t*)0x7fff001fed2e = t609;
    *(uint8_t*)0x7fff001fed2d = t610;
    *(uint8_t*)0x7fff001fed2c = t611;
    *(uint8_t*)0x7fff001fed2b = t612;
    *(uint8_t*)0x7fff001fed2a = t613;
    *(uint8_t*)0x7fff001fed29 = t614;
    *(uint64_t*)0x7fff001fed28 = v4173;

    // 0x140ab73f3: mov eax, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x140ab7414: cmp rax, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x140ab741a: cmp rcx, rdi
    *(bytes<0>*)<sym> = t616;

    // 0x140ab741d: sbb edx, 0
    *(bytes<0>*)<sym> = t617;

    // 0x140ab7434: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t618;
    *(uint8_t*)0x7fff001fed26 = t619;
    *(uint8_t*)0x7fff001fed25 = t620;
    *(uint8_t*)0x7fff001fed24 = t621;
    *(uint8_t*)0x7fff001fed23 = t622;
    *(uint8_t*)0x7fff001fed22 = t623;
    *(uint8_t*)0x7fff001fed21 = t624;
    *(uint64_t*)0x7fff001fed20 = v4282;

    // 0x140ab743b: movzx r9d, r14b
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x140ab7446: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t627;
    *(uint8_t*)0x7fff001fede6 = t628;
    *(uint8_t*)0x7fff001fede5 = t629;
    *(uint8_t*)0x7fff001fede4 = t630;
    *(uint8_t*)0x7fff001fede3 = t631;
    *(uint8_t*)0x7fff001fede2 = t632;
    *(uint8_t*)0x7fff001fede1 = t633;
    *(uint64_t*)0x7fff001fede0 = v4306;

    // 0x140ab7472: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t634;
    *(uint8_t*)0x7fff001fed16 = t635;
    *(uint8_t*)0x7fff001fed15 = t636;
    *(uint8_t*)0x7fff001fed14 = t637;
    *(uint8_t*)0x7fff001fed13 = t638;
    *(uint8_t*)0x7fff001fed12 = t639;
    *(uint8_t*)0x7fff001fed11 = t640;
    *(uint64_t*)0x7fff001fed10 = v4337;

    // 0x140ab74a0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t641;
    *(uint8_t*)0x7fff001fed0e = t642;
    *(uint8_t*)0x7fff001fed0d = t643;
    *(uint8_t*)0x7fff001fed0c = t644;
    *(uint8_t*)0x7fff001fed0b = t645;
    *(uint8_t*)0x7fff001fed0a = t646;
    *(uint8_t*)0x7fff001fed09 = t647;
    *(uint64_t*)0x7fff001fed08 = v4389;

    // 0x140ab74ae: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4410;

    // 0x140ab74cd: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4445;

    // 0x140ab74e0: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4472;

    // 0x140ab74e8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4491;

    // 0x140ab7504: movdqu xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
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
    *(uint128_t*)0x7fff001ff035 = 0x0;

    // 0x140ab7543: mov byte ptr [rcx + rax], bl
    *(uint8_t*)0x7fff001ff045 = v2531;
    *(uint8_t*)0x7fff001ff045 = v2531;

    // 0x140ab755b: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x140ab75be: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4710;

    // 0x140ab764c: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v4849;

    // 0x140ab768d: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v4932;

    // 0x140ab76aa: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t648;
    *(uint8_t*)0x7fff001fee2e = t649;
    *(uint8_t*)0x7fff001fee2d = t650;
    *(uint8_t*)0x7fff001fee2c = t651;
    *(uint8_t*)0x7fff001fee2b = t652;
    *(uint8_t*)0x7fff001fee2a = t653;
    *(uint8_t*)0x7fff001fee29 = t654;
    *(uint64_t*)0x7fff001fee28 = v4302;

    // 0x140ab76ba: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4974;

    // 0x140ab76e3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t655;
    *(uint8_t*)0x7fff001fed8e = t656;
    *(uint8_t*)0x7fff001fed8d = t657;
    *(uint8_t*)0x7fff001fed8c = t658;
    *(uint8_t*)0x7fff001fed8b = t659;
    *(uint8_t*)0x7fff001fed8a = t660;
    *(uint8_t*)0x7fff001fed89 = t661;
    *(uint64_t*)0x7fff001fed88 = v5010;

    // 0x140ab76ff: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5050;

    // 0x140ab7745: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v5137;

    // 0x140ab775f: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v4881;

    // 0x140ab779a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdd0340def608225c;

    // 0x140ab77a0: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5254;

    // 0x140ab77b8: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5273;

    // 0x140ab77ee: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5344;

    // 0x140ab7911: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5686;

    // 0x140ab7921: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v5717;

    // 0x140ab7969: mov qword ptr [r13 + rcx], r14
    *(uint64_t*)0x7fff001ff008 = v5782;

    // 0x140ab79bd: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t662;
    *(uint8_t*)0x7fff001fee0e = t663;
    *(uint8_t*)0x7fff001fee0d = t664;
    *(uint8_t*)0x7fff001fee0c = t665;
    *(uint8_t*)0x7fff001fee0b = t666;
    *(uint8_t*)0x7fff001fee0a = t667;
    *(uint8_t*)0x7fff001fee09 = t668;
    *(uint64_t*)0x7fff001fee08 = v5906;

    // 0x140ab79ce: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5927;

    // 0x140ab7a68: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v5904;

    // 0x140ab7b59: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6394;

    // 0x140ab7b72: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t669;
    *(uint8_t*)0x7fff001fee16 = t670;
    *(uint8_t*)0x7fff001fee15 = t671;
    *(uint8_t*)0x7fff001fee14 = t672;
    *(uint8_t*)0x7fff001fee13 = t673;
    *(uint8_t*)0x7fff001fee12 = t674;
    *(uint8_t*)0x7fff001fee11 = t675;
    *(uint64_t*)0x7fff001fee10 = v6422;

    // 0x140ab7b88: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t676;
    *(uint8_t*)0x7fff001fede6 = t677;
    *(uint8_t*)0x7fff001fede5 = t678;
    *(uint8_t*)0x7fff001fede4 = t679;
    *(uint8_t*)0x7fff001fede3 = t680;
    *(uint8_t*)0x7fff001fede2 = t681;
    *(uint8_t*)0x7fff001fede1 = t682;
    *(uint64_t*)0x7fff001fede0 = v6446;

    // 0x140ab7bab: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab7bbb: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x140ab7be8: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ab7bf5: test r10d, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140ab7c0e: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140ab7c1c: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t683;
    *(uint8_t*)0x7fff001fee46 = t684;
    *(uint8_t*)0x7fff001fee45 = t685;
    *(uint8_t*)0x7fff001fee44 = t686;
    *(uint8_t*)0x7fff001fee43 = t687;
    *(uint8_t*)0x7fff001fee42 = t688;
    *(uint8_t*)0x7fff001fee41 = t689;
    *(uint64_t*)0x7fff001fee40 = v6674;

    // 0x140ab7c1f: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t690;
    *(uint8_t*)0x7fff001fee4e = t691;
    *(uint8_t*)0x7fff001fee4d = t692;
    *(uint8_t*)0x7fff001fee4c = t693;
    *(uint8_t*)0x7fff001fee4b = t694;
    *(uint8_t*)0x7fff001fee4a = t695;
    *(uint8_t*)0x7fff001fee49 = t696;
    *(uint64_t*)0x7fff001fee48 = v6158;

    // 0x140ab7c23: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t697;
    *(uint8_t*)0x7fff001fee76 = t698;
    *(uint8_t*)0x7fff001fee75 = t699;
    *(uint8_t*)0x7fff001fee74 = t700;
    *(uint8_t*)0x7fff001fee73 = t701;
    *(uint8_t*)0x7fff001fee72 = t702;
    *(uint8_t*)0x7fff001fee71 = t703;
    *(uint64_t*)0x7fff001fee70 = v6376;

    // 0x140ab7c2b: mov qword ptr [r14 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v6709;

    // 0x140ab7c9b: mov qword ptr [r14 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t704;
    *(uint8_t*)0x7fff001fef2e = t705;
    *(uint8_t*)0x7fff001fef2d = t706;
    *(uint8_t*)0x7fff001fef2c = t707;
    *(uint8_t*)0x7fff001fef2b = t708;
    *(uint8_t*)0x7fff001fef2a = t709;
    *(uint8_t*)0x7fff001fef29 = t710;
    *(uint64_t*)0x7fff001fef28 = v6852;

    // 0x140ab7d0e: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t711;
    *(uint8_t*)0x7fff001fef36 = t712;
    *(uint8_t*)0x7fff001fef35 = t713;
    *(uint8_t*)0x7fff001fef34 = t714;
    *(uint8_t*)0x7fff001fef33 = t715;
    *(uint8_t*)0x7fff001fef32 = t716;
    *(uint8_t*)0x7fff001fef31 = t717;
    *(uint64_t*)0x7fff001fef30 = v6979;

    // 0x140ab7d2f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6365;

    // 0x140ab7d6a: mov qword ptr [r14 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v7067;

    // 0x140ab7d97: movzx edx, dl
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x140ab7da4: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t720;
    *(uint8_t*)0x7fff001fef96 = t721;
    *(uint8_t*)0x7fff001fef95 = t722;
    *(uint8_t*)0x7fff001fef94 = t723;
    *(uint8_t*)0x7fff001fef93 = t724;
    *(uint8_t*)0x7fff001fef92 = t725;
    *(uint8_t*)0x7fff001fef91 = t726;
    *(uint64_t*)0x7fff001fef90 = v7142;

    // 0x140ab7e1c: mov qword ptr [r14 + 0x160], rdx
    *(uint64_t*)0x7fff001fefa0 = v7277;

    // 0x140ab7e23: mov qword ptr [r14 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v7285;

    // 0x140ab7ee5: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t727;
    *(uint8_t*)0x7fff001fefb6 = t728;
    *(uint8_t*)0x7fff001fefb5 = t729;
    *(uint8_t*)0x7fff001fefb4 = t730;
    *(uint8_t*)0x7fff001fefb3 = t731;
    *(uint8_t*)0x7fff001fefb2 = t732;
    *(uint8_t*)0x7fff001fefb1 = t733;
    *(uint64_t*)0x7fff001fefb0 = v7534;

    // 0x140ab7f35: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t734;
    *(uint8_t*)0x7fff001fefde = t735;
    *(uint8_t*)0x7fff001fefdd = t736;
    *(uint8_t*)0x7fff001fefdc = t737;
    *(uint8_t*)0x7fff001fefdb = t738;
    *(uint8_t*)0x7fff001fefda = t739;
    *(uint8_t*)0x7fff001fefd9 = t740;
    *(uint64_t*)0x7fff001fefd8 = v7610;

    // 0x140ab7f78: mov qword ptr [r14 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t741;
    *(uint8_t*)0x7fff001fefe6 = t742;
    *(uint8_t*)0x7fff001fefe5 = t743;
    *(uint8_t*)0x7fff001fefe4 = t744;
    *(uint8_t*)0x7fff001fefe3 = t745;
    *(uint8_t*)0x7fff001fefe2 = t746;
    *(uint8_t*)0x7fff001fefe1 = t747;
    *(uint64_t*)0x7fff001fefe0 = v7677;

    // 0x140ab7f9a: mov qword ptr [r14 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7704;

    // 0x140ab7fc3: mov qword ptr [r14 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v7747;

    // 0x1401bb07d: push rsi
    *(uint8_t*)0x7fff001feff7 = t748;
    *(uint8_t*)0x7fff001feff6 = t749;
    *(uint8_t*)0x7fff001feff5 = t750;
    *(uint8_t*)0x7fff001feff4 = t751;
    *(uint8_t*)0x7fff001feff3 = t752;
    *(uint8_t*)0x7fff001feff2 = t753;
    *(uint8_t*)0x7fff001feff1 = t754;
    *(uint64_t*)0x7fff001feff0 = v7946;

    // 0x1401bb07e: push rdi
    *(uint8_t*)0x7fff001fefef = t755;
    *(uint8_t*)0x7fff001fefee = t756;
    *(uint8_t*)0x7fff001fefed = t757;
    *(uint8_t*)0x7fff001fefec = t758;
    *(uint8_t*)0x7fff001fefeb = t759;
    *(uint8_t*)0x7fff001fefea = t760;
    *(uint8_t*)0x7fff001fefe9 = t761;
    *(uint64_t*)0x7fff001fefe8 = v7978;

    // 0x1401bb07f: push rbp
    *(uint8_t*)0x7fff001fefe7 = t762;
    *(uint8_t*)0x7fff001fefe6 = t763;
    *(uint8_t*)0x7fff001fefe5 = t764;
    *(uint8_t*)0x7fff001fefe4 = t765;
    *(uint8_t*)0x7fff001fefe3 = t766;
    *(uint8_t*)0x7fff001fefe2 = t767;
    *(uint8_t*)0x7fff001fefe1 = t768;
    *(uint64_t*)0x7fff001fefe0 = v7968;

    // 0x1401bb080: push rbx
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v7976;

    // 0x1401bb0bb: imul ebp, ebx, 0x85761c1
    *(bytes<0>*)<sym> = t776;

    // 0x1401bb0c1: xor ebp, 0x5d34c86a
    *(bytes<0>*)<sym> = t777;

    // 0x1401bb203: test ebp, ebp
    *(bytes<0>*)<sym> = v8127;

    // 0x1401bb208: imul eax, ebx, 0xf9f6392c
    *(bytes<0>*)<sym> = t778;

    // 0x1401bb20e: xor eax, ebp
    *(bytes<0>*)<sym> = t779;

    // 0x1401bb210: cmp eax, 0x9009e5b1
    *(bytes<0>*)<sym> = t780;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t781;
    *(uint8_t*)0x7fff001fee4e = t782;
    *(uint8_t*)0x7fff001fee4d = t783;
    *(uint8_t*)0x7fff001fee4c = t784;
    *(uint8_t*)0x7fff001fee4b = t785;
    *(uint8_t*)0x7fff001fee4a = t786;
    *(uint8_t*)0x7fff001fee49 = t787;
    *(uint64_t*)0x7fff001fee48 = v8150;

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
    *(uint8_t*)0x7fff001fee77 = t788;
    *(uint8_t*)0x7fff001fee76 = t789;
    *(uint8_t*)0x7fff001fee75 = t790;
    *(uint8_t*)0x7fff001fee74 = t791;
    *(uint8_t*)0x7fff001fee73 = t792;
    *(uint8_t*)0x7fff001fee72 = t793;
    *(uint8_t*)0x7fff001fee71 = t794;
    *(uint64_t*)0x7fff001fee70 = v7932;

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
    *(uint64_t*)0x7fff001fee88 = v7936;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t795;
    *(uint8_t*)0x7fff001fee96 = t796;
    *(uint8_t*)0x7fff001fee95 = t797;
    *(uint8_t*)0x7fff001fee94 = t798;
    *(uint8_t*)0x7fff001fee93 = t799;
    *(uint8_t*)0x7fff001fee92 = t800;
    *(uint8_t*)0x7fff001fee91 = t801;
    *(uint64_t*)0x7fff001fee90 = v7938;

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
    *(uint8_t*)0x7fff001feecf = t802;
    *(uint8_t*)0x7fff001feece = t803;
    *(uint8_t*)0x7fff001feecd = t804;
    *(uint8_t*)0x7fff001feecc = t805;
    *(uint8_t*)0x7fff001feecb = t806;
    *(uint8_t*)0x7fff001feeca = t807;
    *(uint8_t*)0x7fff001feec9 = t808;
    *(uint64_t*)0x7fff001feec8 = v8199;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t809;
    *(uint8_t*)0x7fff001fee36 = t810;
    *(uint8_t*)0x7fff001fee35 = t811;
    *(uint8_t*)0x7fff001fee34 = t812;
    *(uint8_t*)0x7fff001fee33 = t813;
    *(uint8_t*)0x7fff001fee32 = t814;
    *(uint8_t*)0x7fff001fee31 = t815;
    *(uint64_t*)0x7fff001fee30 = v8175;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8411;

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
    *(uint8_t*)0x7fff001fee37 = t809;
    *(uint8_t*)0x7fff001fee36 = t810;
    *(uint8_t*)0x7fff001fee35 = t811;
    *(uint8_t*)0x7fff001fee34 = t812;
    *(uint8_t*)0x7fff001fee33 = t813;
    *(uint8_t*)0x7fff001fee32 = t814;
    *(uint8_t*)0x7fff001fee31 = t815;
    *(uint64_t*)0x7fff001fee30 = v8425;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8459;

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
    *(uint8_t*)0x7fff001fee2f = t809;
    *(uint8_t*)0x7fff001fee2e = t810;
    *(uint8_t*)0x7fff001fee2d = t811;
    *(uint8_t*)0x7fff001fee2c = t812;
    *(uint8_t*)0x7fff001fee2b = t813;
    *(uint8_t*)0x7fff001fee2a = t814;
    *(uint8_t*)0x7fff001fee29 = t815;
    *(uint64_t*)0x7fff001fee28 = v8472;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t816;
    *(uint8_t*)0x7fff001fee26 = t817;
    *(uint8_t*)0x7fff001fee25 = t818;
    *(uint8_t*)0x7fff001fee24 = t819;
    *(uint8_t*)0x7fff001fee23 = t820;
    *(uint8_t*)0x7fff001fee22 = t821;
    *(uint8_t*)0x7fff001fee21 = t822;
    *(uint64_t*)0x7fff001fee20 = v8190;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8534;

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
    *(uint8_t*)0x7fff001fef2f = t823;
    *(uint8_t*)0x7fff001fef2e = t824;
    *(uint8_t*)0x7fff001fef2d = t825;
    *(uint8_t*)0x7fff001fef2c = t826;
    *(uint8_t*)0x7fff001fef2b = t827;
    *(uint8_t*)0x7fff001fef2a = t828;
    *(uint8_t*)0x7fff001fef29 = t829;
    *(uint64_t*)0x7fff001fef28 = v7956;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t809;
    *(uint8_t*)0x7fff001fef36 = t810;
    *(uint8_t*)0x7fff001fef35 = t811;
    *(uint8_t*)0x7fff001fef34 = t812;
    *(uint8_t*)0x7fff001fef33 = t813;
    *(uint8_t*)0x7fff001fef32 = t814;
    *(uint8_t*)0x7fff001fef31 = t815;
    *(uint64_t*)0x7fff001fef30 = v8550;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t830;
    *(uint8_t*)0x7fff001fef3e = t831;
    *(uint8_t*)0x7fff001fef3d = t832;
    *(uint8_t*)0x7fff001fef3c = t833;
    *(uint8_t*)0x7fff001fef3b = t834;
    *(uint8_t*)0x7fff001fef3a = t835;
    *(uint8_t*)0x7fff001fef39 = t836;
    *(uint64_t*)0x7fff001fef38 = v7960;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t837;
    *(uint8_t*)0x7fff001fef46 = t838;
    *(uint8_t*)0x7fff001fef45 = t839;
    *(uint8_t*)0x7fff001fef44 = t840;
    *(uint8_t*)0x7fff001fef43 = t841;
    *(uint8_t*)0x7fff001fef42 = t842;
    *(uint8_t*)0x7fff001fef41 = t843;
    *(uint64_t*)0x7fff001fef40 = v7962;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7964;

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
    *(uint8_t*)0x7fff001fef67 = t844;
    *(uint8_t*)0x7fff001fef66 = t845;
    *(uint8_t*)0x7fff001fef65 = t846;
    *(uint8_t*)0x7fff001fef64 = t847;
    *(uint8_t*)0x7fff001fef63 = t848;
    *(uint8_t*)0x7fff001fef62 = t849;
    *(uint8_t*)0x7fff001fef61 = t850;
    *(uint64_t*)0x7fff001fef60 = v8193;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t851;
    *(uint8_t*)0x7fff001fef6e = t852;
    *(uint8_t*)0x7fff001fef6d = t853;
    *(uint8_t*)0x7fff001fef6c = t854;
    *(uint8_t*)0x7fff001fef6b = t855;
    *(uint8_t*)0x7fff001fef6a = t856;
    *(uint8_t*)0x7fff001fef69 = t857;
    *(uint64_t*)0x7fff001fef68 = v8068;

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
    *(uint8_t*)0x7fff001fef97 = t858;
    *(uint8_t*)0x7fff001fef96 = t859;
    *(uint8_t*)0x7fff001fef95 = t860;
    *(uint8_t*)0x7fff001fef94 = t861;
    *(uint8_t*)0x7fff001fef93 = t862;
    *(uint8_t*)0x7fff001fef92 = t863;
    *(uint8_t*)0x7fff001fef91 = t864;
    *(uint64_t*)0x7fff001fef90 = v8547;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t865;
    *(uint8_t*)0x7fff001fef9e = t866;
    *(uint8_t*)0x7fff001fef9d = t867;
    *(uint8_t*)0x7fff001fef9c = t868;
    *(uint8_t*)0x7fff001fef9b = t869;
    *(uint8_t*)0x7fff001fef9a = t870;
    *(uint8_t*)0x7fff001fef99 = t871;
    *(uint64_t*)0x7fff001fef98 = v8196;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v8064;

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

    // 0x140466532: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8821;

    // 0x141e59724: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8854;

    // 0x141e59732: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8873;

    // 0x141e59747: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8888;

    // 0x140043ee3: push rbp
    *(uint8_t*)0x7fff001fee37 = t844;
    *(uint8_t*)0x7fff001fee36 = t845;
    *(uint8_t*)0x7fff001fee35 = t846;
    *(uint8_t*)0x7fff001fee34 = t847;
    *(uint8_t*)0x7fff001fee33 = t848;
    *(uint8_t*)0x7fff001fee32 = t849;
    *(uint8_t*)0x7fff001fee31 = t850;
    *(uint64_t*)0x7fff001fee30 = v8193;

    // 0x140043f17: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x62cb482affcc2d04;

    // 0x140043f62: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x57;
    *(uint8_t*)0x7fff001fed96 = 0xd7;
    *(uint8_t*)0x7fff001fed95 = 0x79;
    *(uint8_t*)0x7fff001fed94 = 0x2f;
    *(uint8_t*)0x7fff001fed93 = 0x52;
    *(uint8_t*)0x7fff001fed92 = 0xbe;
    *(uint8_t*)0x7fff001fed91 = 0x23;
    *(uint64_t*)0x7fff001fed90 = v9035;

    // 0x140043f90: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v9009;

    // 0x140043f98: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8981;

    // 0x140043fa9: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v9117;

    // 0x140043fc2: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t872;
    *(uint8_t*)0x7fff001fed3e = t873;
    *(uint8_t*)0x7fff001fed3d = t874;
    *(uint8_t*)0x7fff001fed3c = t875;
    *(uint8_t*)0x7fff001fed3b = t876;
    *(uint8_t*)0x7fff001fed3a = t877;
    *(uint8_t*)0x7fff001fed39 = t878;
    *(uint64_t*)0x7fff001fed38 = v9147;

    // 0x140043fce: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t879;
    *(uint8_t*)0x7fff001fedee = t880;
    *(uint8_t*)0x7fff001feded = t881;
    *(uint8_t*)0x7fff001fedec = t882;
    *(uint8_t*)0x7fff001fedeb = t883;
    *(uint8_t*)0x7fff001fedea = t884;
    *(uint8_t*)0x7fff001fede9 = t885;
    *(uint64_t*)0x7fff001fede8 = v9166;

    // 0x140043fd8: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v9033;

    // 0x140043fe7: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t886;
    *(uint8_t*)0x7fff001fed2e = t887;
    *(uint8_t*)0x7fff001fed2d = t888;
    *(uint8_t*)0x7fff001fed2c = t889;
    *(uint8_t*)0x7fff001fed2b = t890;
    *(uint8_t*)0x7fff001fed2a = t891;
    *(uint8_t*)0x7fff001fed29 = t892;
    *(uint64_t*)0x7fff001fed28 = v9208;

    // 0x140043ff6: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t893;
    *(uint8_t*)0x7fff001fecfe = t894;
    *(uint8_t*)0x7fff001fecfd = t895;
    *(uint8_t*)0x7fff001fecfc = t896;
    *(uint8_t*)0x7fff001fecfb = t897;
    *(uint8_t*)0x7fff001fecfa = t898;
    *(uint8_t*)0x7fff001fecf9 = t899;
    *(uint64_t*)0x7fff001fecf8 = v9227;

    // 0x140044005: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x90;
    *(uint8_t*)0x7fff001fecf6 = 0x12;
    *(uint8_t*)0x7fff001fecf5 = 0x77;
    *(uint8_t*)0x7fff001fecf4 = 0x59;
    *(uint8_t*)0x7fff001fecf3 = 0xe9;
    *(uint8_t*)0x7fff001fecf2 = 0x2a;
    *(uint8_t*)0x7fff001fecf1 = 0xa0;
    *(uint64_t*)0x7fff001fecf0 = v9246;

    // 0x140044010: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x49;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0x9c;
    *(uint8_t*)0x7fff001fed8c = 0xcc;
    *(uint8_t*)0x7fff001fed8b = 0xf5;
    *(uint8_t*)0x7fff001fed8a = 0xd4;
    *(uint8_t*)0x7fff001fed89 = 0x28;
    *(uint64_t*)0x7fff001fed88 = v9265;

    // 0x14004401c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9278;

    // 0x140044028: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v9291;

    // 0x140044037: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t809;
    *(uint8_t*)0x7fff001fedc6 = t810;
    *(uint8_t*)0x7fff001fedc5 = t811;
    *(uint8_t*)0x7fff001fedc4 = t812;
    *(uint8_t*)0x7fff001fedc3 = t813;
    *(uint8_t*)0x7fff001fedc2 = t814;
    *(uint8_t*)0x7fff001fedc1 = t815;
    *(uint64_t*)0x7fff001fedc0 = v9304;

    // 0x140044043: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9317;

    // 0x140044052: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t900;
    *(uint8_t*)0x7fff001fece6 = t901;
    *(uint8_t*)0x7fff001fece5 = t902;
    *(uint8_t*)0x7fff001fece4 = t903;
    *(uint8_t*)0x7fff001fece3 = t904;
    *(uint8_t*)0x7fff001fece2 = t905;
    *(uint8_t*)0x7fff001fece1 = t906;
    *(uint64_t*)0x7fff001fece0 = v9330;

    // 0x140044061: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t907;
    *(uint8_t*)0x7fff001fecde = t908;
    *(uint8_t*)0x7fff001fecdd = t909;
    *(uint8_t*)0x7fff001fecdc = t910;
    *(uint8_t*)0x7fff001fecdb = t911;
    *(uint8_t*)0x7fff001fecda = t912;
    *(uint8_t*)0x7fff001fecd9 = t913;
    *(uint64_t*)0x7fff001fecd8 = v9343;

    // 0x140044070: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t914;
    *(uint8_t*)0x7fff001fedd6 = t915;
    *(uint8_t*)0x7fff001fedd5 = t916;
    *(uint8_t*)0x7fff001fedd4 = t917;
    *(uint8_t*)0x7fff001fedd3 = t918;
    *(uint8_t*)0x7fff001fedd2 = t919;
    *(uint8_t*)0x7fff001fedd1 = t920;
    *(uint64_t*)0x7fff001fedd0 = v9356;

    // 0x140044084: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0x51;
    *(uint8_t*)0x7fff001fedad = 0xaf;
    *(uint8_t*)0x7fff001fedac = 0xd7;
    *(uint8_t*)0x7fff001fedab = 0xed;
    *(uint8_t*)0x7fff001fedaa = 0x55;
    *(uint8_t*)0x7fff001feda9 = 0x8c;
    *(uint64_t*)0x7fff001feda8 = v9371;

    // 0x140044098: mov qword ptr [rcx + r10], rdi
    *(uint64_t*)0x7fff001fecc8 = v9067;

    // 0x1400440d3: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x71;
    *(uint8_t*)0x7fff001fed36 = 0xa;
    *(uint8_t*)0x7fff001fed35 = 0xc4;
    *(uint8_t*)0x7fff001fed34 = 0xc7;
    *(uint8_t*)0x7fff001fed33 = 0xca;
    *(uint8_t*)0x7fff001fed32 = 0x23;
    *(uint8_t*)0x7fff001fed31 = 0x6;
    *(uint64_t*)0x7fff001fed30 = v9450;

    // 0x1400440e7: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0xaf;
    *(uint8_t*)0x7fff001fed25 = 0x93;
    *(uint8_t*)0x7fff001fed24 = 0x25;
    *(uint8_t*)0x7fff001fed23 = 0xcd;
    *(uint8_t*)0x7fff001fed22 = 0x92;
    *(uint8_t*)0x7fff001fed21 = 0xb;
    *(uint64_t*)0x7fff001fed20 = v9470;

    // 0x1400440f8: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001feccf = 0xd;
    *(uint8_t*)0x7fff001fecce = 0xaf;
    *(uint8_t*)0x7fff001feccd = 0x93;
    *(uint8_t*)0x7fff001feccc = 0x25;
    *(uint8_t*)0x7fff001feccb = 0xcd;
    *(uint8_t*)0x7fff001fecca = 0x92;
    *(uint8_t*)0x7fff001fecc9 = 0xb;
    *(uint64_t*)0x7fff001fecc8 = v9470;

    // 0x140044109: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xb7;
    *(uint8_t*)0x7fff001fed4e = 0x97;
    *(uint8_t*)0x7fff001fed4d = 0xf8;
    *(uint8_t*)0x7fff001fed4c = 0xb3;
    *(uint8_t*)0x7fff001fed4b = 0xf3;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xf7;
    *(uint64_t*)0x7fff001fed48 = v9504;

    // 0x140044120: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x58;
    *(uint8_t*)0x7fff001fed0e = 0x28;
    *(uint8_t*)0x7fff001fed0d = 0x7d;
    *(uint8_t*)0x7fff001fed0c = 0xb0;
    *(uint8_t*)0x7fff001fed0b = 0xad;
    *(uint8_t*)0x7fff001fed0a = 0x38;
    *(uint8_t*)0x7fff001fed09 = 0x3c;
    *(uint64_t*)0x7fff001fed08 = v9532;

    // 0x14004412a: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t921;
    *(uint8_t*)0x7fff001fedce = t922;
    *(uint8_t*)0x7fff001fedcd = t923;
    *(uint8_t*)0x7fff001fedcc = t924;
    *(uint8_t*)0x7fff001fedcb = t925;
    *(uint8_t*)0x7fff001fedca = t926;
    *(uint8_t*)0x7fff001fedc9 = t927;
    *(uint64_t*)0x7fff001fedc8 = v9551;

    // 0x140044131: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t928;
    *(uint8_t*)0x7fff001fed16 = t929;
    *(uint8_t*)0x7fff001fed15 = t930;
    *(uint8_t*)0x7fff001fed14 = t931;
    *(uint8_t*)0x7fff001fed13 = t932;
    *(uint8_t*)0x7fff001fed12 = t933;
    *(uint8_t*)0x7fff001fed11 = t934;
    *(uint64_t*)0x7fff001fed10 = v9570;

    // 0x140044145: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x21c174d5064d2188;

    // 0x140044155: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t935;
    *(uint8_t*)0x7fff001fee26 = t936;
    *(uint8_t*)0x7fff001fee25 = t937;
    *(uint8_t*)0x7fff001fee24 = t938;
    *(uint8_t*)0x7fff001fee23 = t939;
    *(uint8_t*)0x7fff001fee22 = t940;
    *(uint8_t*)0x7fff001fee21 = t941;
    *(uint64_t*)0x7fff001fee20 = v9612;

    // 0x1400441e6: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9662;

    // 0x14004421c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x17;
    *(uint8_t*)0x7fff001fed66 = 0xfc;
    *(uint8_t*)0x7fff001fed65 = 0x79;
    *(uint8_t*)0x7fff001fed64 = 0xa0;
    *(uint8_t*)0x7fff001fed63 = 0x52;
    *(uint8_t*)0x7fff001fed62 = 0x95;
    *(uint8_t*)0x7fff001fed61 = 0xb5;
    *(uint64_t*)0x7fff001fed60 = v9751;

    // 0x140044240: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t942;
    *(uint8_t*)0x7fff001fed06 = t943;
    *(uint8_t*)0x7fff001fed05 = t944;
    *(uint8_t*)0x7fff001fed04 = t945;
    *(uint8_t*)0x7fff001fed03 = t946;
    *(uint8_t*)0x7fff001fed02 = t947;
    *(uint8_t*)0x7fff001fed01 = t948;
    *(uint64_t*)0x7fff001fed00 = v9885;

    // 0x140044291: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400442a6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10000;

    // 0x14004434b: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004435f: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10087;

    // 0x140044391: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400443c2: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1400443da: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400443e5: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x140044465: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0xa6;
    *(uint8_t*)0x7fff001fede6 = 0x6;
    *(uint8_t*)0x7fff001fede5 = 0xd1;
    *(uint8_t*)0x7fff001fede4 = 0x28;
    *(uint8_t*)0x7fff001fede3 = 0xdd;
    *(uint8_t*)0x7fff001fede2 = 0xa7;
    *(uint8_t*)0x7fff001fede1 = 0xa3;
    *(uint64_t*)0x7fff001fede0 = v8951;

    // 0x1400444a4: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9606;

    // 0x140044543: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xa2;
    *(uint8_t*)0x7fff001fed1e = 0x68;
    *(uint8_t*)0x7fff001fed1d = 0xe0;
    *(uint8_t*)0x7fff001fed1c = 0x9d;
    *(uint8_t*)0x7fff001fed1b = 0x77;
    *(uint8_t*)0x7fff001fed1a = 0x16;
    *(uint8_t*)0x7fff001fed19 = 0xe3;
    *(uint64_t*)0x7fff001fed18 = v10789;

    // 0x14004456c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10840;

    // 0x1400445b4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10927;

    // 0x1400445cd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10956;

    // 0x140044607: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v10662;

    // 0x140044621: cmp r9, rax
    *(bytes<0>*)<sym> = 0x25676dc7e560c31a;

    // 0x140044627: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11059;

    // 0x14004463c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11076;

    // 0x1400446fc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11295;

    // 0x140044756: cmp r10, rcx
    *(bytes<0>*)<sym> = t949;

    // 0x140044785: movzx ecx, bl
    *(bytes<0>*)<sym> = t950;
    *(bytes<0>*)<sym> = t951;

    // 0x140044788: and r10d, ecx
    *(bytes<0>*)<sym> = t952;

    // 0x14004478b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t953;
    *(uint8_t*)0x7fff001fedb6 = t954;
    *(uint8_t*)0x7fff001fedb5 = t955;
    *(uint8_t*)0x7fff001fedb4 = t956;
    *(uint8_t*)0x7fff001fedb3 = t957;
    *(uint8_t*)0x7fff001fedb2 = t958;
    *(uint8_t*)0x7fff001fedb1 = t959;
    *(uint64_t*)0x7fff001fedb0 = v11467;

    // 0x1400448b9: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v8817;

    // 0x14004495e: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11872;

    // 0x14004499f: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12008;

    // 0x1400449aa: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t960;
    *(uint8_t*)0x7fff001fee0e = t961;
    *(uint8_t*)0x7fff001fee0d = t962;
    *(uint8_t*)0x7fff001fee0c = t963;
    *(uint8_t*)0x7fff001fee0b = t964;
    *(uint8_t*)0x7fff001fee0a = t965;
    *(uint8_t*)0x7fff001fee09 = t966;
    *(uint64_t*)0x7fff001fee08 = v12149;

    // 0x1400449bc: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t967;
    *(uint8_t*)0x7fff001fee2e = t968;
    *(uint8_t*)0x7fff001fee2d = t969;
    *(uint8_t*)0x7fff001fee2c = t970;
    *(uint8_t*)0x7fff001fee2b = t971;
    *(uint8_t*)0x7fff001fee2a = t972;
    *(uint8_t*)0x7fff001fee29 = t973;
    *(uint64_t*)0x7fff001fee28 = v12174;

    // 0x1400449f3: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11821;

    // 0x140044a03: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12264;

    // 0x140044a0d: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12286;

    // 0x140044a1b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t974;
    *(uint8_t*)0x7fff001fedee = t975;
    *(uint8_t*)0x7fff001feded = t976;
    *(uint8_t*)0x7fff001fedec = t977;
    *(uint8_t*)0x7fff001fedeb = t978;
    *(uint8_t*)0x7fff001fedea = t979;
    *(uint8_t*)0x7fff001fede9 = t980;
    *(uint64_t*)0x7fff001fede8 = v12310;

    // 0x140044a34: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xa7;
    *(uint8_t*)0x7fff001fee06 = 0xd7;
    *(uint8_t*)0x7fff001fee05 = 0x82;
    *(uint8_t*)0x7fff001fee04 = 0x4f;
    *(uint8_t*)0x7fff001fee03 = 0x52;
    *(uint8_t*)0x7fff001fee02 = 0xc7;
    *(uint8_t*)0x7fff001fee01 = 0xc3;
    *(uint64_t*)0x7fff001fee00 = v12339;

    // 0x140044abf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t981;
    *(uint8_t*)0x7fff001fedc6 = t982;
    *(uint8_t*)0x7fff001fedc5 = t983;
    *(uint8_t*)0x7fff001fedc4 = t984;
    *(uint8_t*)0x7fff001fedc3 = t985;
    *(uint8_t*)0x7fff001fedc2 = t986;
    *(uint8_t*)0x7fff001fedc1 = t987;
    *(uint64_t*)0x7fff001fedc0 = v12480;

    // 0x140044af9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t988;
    *(uint8_t*)0x7fff001fedce = t989;
    *(uint8_t*)0x7fff001fedcd = t990;
    *(uint8_t*)0x7fff001fedcc = t991;
    *(uint8_t*)0x7fff001fedcb = t992;
    *(uint8_t*)0x7fff001fedca = t993;
    *(uint8_t*)0x7fff001fedc9 = t994;
    *(uint64_t*)0x7fff001fedc8 = v12563;

    // 0x140044b31: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140044b71: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140044bb6: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140044bc4: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t995;
    *(uint8_t*)0x7fff001fee46 = t996;
    *(uint8_t*)0x7fff001fee45 = t997;
    *(uint8_t*)0x7fff001fee44 = t998;
    *(uint8_t*)0x7fff001fee43 = t999;
    *(uint8_t*)0x7fff001fee42 = t1000;
    *(uint8_t*)0x7fff001fee41 = t1001;
    *(uint64_t*)0x7fff001fee40 = v12803;

    // 0x140044bcb: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1002;
    *(uint8_t*)0x7fff001fee4e = t1003;
    *(uint8_t*)0x7fff001fee4d = t1004;
    *(uint8_t*)0x7fff001fee4c = t1005;
    *(uint8_t*)0x7fff001fee4b = t1006;
    *(uint8_t*)0x7fff001fee4a = t1007;
    *(uint8_t*)0x7fff001fee49 = t1008;
    *(uint64_t*)0x7fff001fee48 = v12816;

    // 0x140044bd3: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1009;
    *(uint8_t*)0x7fff001fee76 = t1010;
    *(uint8_t*)0x7fff001fee75 = t1011;
    *(uint8_t*)0x7fff001fee74 = t1012;
    *(uint8_t*)0x7fff001fee73 = t1013;
    *(uint8_t*)0x7fff001fee72 = t1014;
    *(uint8_t*)0x7fff001fee71 = t1015;
    *(uint64_t*)0x7fff001fee70 = v12829;

    // 0x140044bd7: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t1016;
    *(uint8_t*)0x7fff001fef2e = t1017;
    *(uint8_t*)0x7fff001fef2d = t1018;
    *(uint8_t*)0x7fff001fef2c = t1019;
    *(uint8_t*)0x7fff001fef2b = t1020;
    *(uint8_t*)0x7fff001fef2a = t1021;
    *(uint8_t*)0x7fff001fef29 = t1022;
    *(uint64_t*)0x7fff001fef28 = v12582;

    // 0x140044c41: mov qword ptr [rsi + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t1023;
    *(uint8_t*)0x7fff001fef36 = t1024;
    *(uint8_t*)0x7fff001fef35 = t1025;
    *(uint8_t*)0x7fff001fef34 = t1026;
    *(uint8_t*)0x7fff001fef33 = t1027;
    *(uint8_t*)0x7fff001fef32 = t1028;
    *(uint8_t*)0x7fff001fef31 = t1029;
    *(uint64_t*)0x7fff001fef30 = v12990;

    // 0x140044db4: mov qword ptr [rbx + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t1030;
    *(uint8_t*)0x7fff001fef3e = t1031;
    *(uint8_t*)0x7fff001fef3d = t1032;
    *(uint8_t*)0x7fff001fef3c = t1033;
    *(uint8_t*)0x7fff001fef3b = t1034;
    *(uint8_t*)0x7fff001fef3a = t1035;
    *(uint8_t*)0x7fff001fef39 = t1036;
    *(uint64_t*)0x7fff001fef38 = v13449;

    // 0x140044dfe: mov qword ptr [rbx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1037;
    *(uint8_t*)0x7fff001fef46 = t1038;
    *(uint8_t*)0x7fff001fef45 = t1039;
    *(uint8_t*)0x7fff001fef44 = t1040;
    *(uint8_t*)0x7fff001fef43 = t1041;
    *(uint8_t*)0x7fff001fef42 = t1042;
    *(uint8_t*)0x7fff001fef41 = t1043;
    *(uint64_t*)0x7fff001fef40 = v13536;

    // 0x140044e48: mov qword ptr [rbx + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13603;

    // 0x140044e8c: mov qword ptr [rbx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1044;
    *(uint8_t*)0x7fff001fef66 = t1045;
    *(uint8_t*)0x7fff001fef65 = t1046;
    *(uint8_t*)0x7fff001fef64 = t1047;
    *(uint8_t*)0x7fff001fef63 = t1048;
    *(uint8_t*)0x7fff001fef62 = t1049;
    *(uint8_t*)0x7fff001fef61 = t1050;
    *(uint64_t*)0x7fff001fef60 = v13704;

    // 0x140044eb6: mov qword ptr [rbx + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = t1051;
    *(uint8_t*)0x7fff001fef6e = t1052;
    *(uint8_t*)0x7fff001fef6d = t1053;
    *(uint8_t*)0x7fff001fef6c = t1054;
    *(uint8_t*)0x7fff001fef6b = t1055;
    *(uint8_t*)0x7fff001fef6a = t1056;
    *(uint8_t*)0x7fff001fef69 = t1057;
    *(uint64_t*)0x7fff001fef68 = v13741;

    // 0x140044ec3: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140044eed: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140044f1d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffffffec;

    // 0x140044f45: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t1058;
    *(uint8_t*)0x7fff001fef96 = t1059;
    *(uint8_t*)0x7fff001fef95 = t1060;
    *(uint8_t*)0x7fff001fef94 = t1061;
    *(uint8_t*)0x7fff001fef93 = t1062;
    *(uint8_t*)0x7fff001fef92 = t1063;
    *(uint8_t*)0x7fff001fef91 = t1064;
    *(uint64_t*)0x7fff001fef90 = v13960;

    // 0x140044fb4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1065;
    *(uint8_t*)0x7fff001fefb6 = t1066;
    *(uint8_t*)0x7fff001fefb5 = t1067;
    *(uint8_t*)0x7fff001fefb4 = t1068;
    *(uint8_t*)0x7fff001fefb3 = t1069;
    *(uint8_t*)0x7fff001fefb2 = t1070;
    *(uint8_t*)0x7fff001fefb1 = t1071;
    *(uint64_t*)0x7fff001fefb0 = v14123;

    // 0x140044fd4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9c;
    *(uint8_t*)0x7fff001fefde = 0x9b;
    *(uint8_t*)0x7fff001fefdd = 0x21;
    *(uint8_t*)0x7fff001fefdc = 0xfb;
    *(uint8_t*)0x7fff001fefdb = 0x94;
    *(uint8_t*)0x7fff001fefda = 0x9a;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v14152;

    // 0x140394965: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x14039496a;

    // 0x140394972: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x140394976;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t1072;
    *(uint8_t*)0x7fff001feff6 = t1073;
    *(uint8_t*)0x7fff001feff5 = t1074;
    *(uint8_t*)0x7fff001feff4 = t1075;
    *(uint8_t*)0x7fff001feff3 = t1076;
    *(uint8_t*)0x7fff001feff2 = t1077;
    *(uint8_t*)0x7fff001feff1 = t1078;
    *(uint64_t*)0x7fff001feff0 = v14307;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t1079;
    *(uint8_t*)0x7fff001fefee = t1080;
    *(uint8_t*)0x7fff001fefed = t1081;
    *(uint8_t*)0x7fff001fefec = t1082;
    *(uint8_t*)0x7fff001fefeb = t1083;
    *(uint8_t*)0x7fff001fefea = t1084;
    *(uint8_t*)0x7fff001fefe9 = t1085;
    *(uint64_t*)0x7fff001fefe8 = v14339;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t1086;
    *(uint8_t*)0x7fff001fefe6 = t1087;
    *(uint8_t*)0x7fff001fefe5 = t1088;
    *(uint8_t*)0x7fff001fefe4 = t1089;
    *(uint8_t*)0x7fff001fefe3 = t1090;
    *(uint8_t*)0x7fff001fefe2 = t1091;
    *(uint8_t*)0x7fff001fefe1 = t1092;
    *(uint64_t*)0x7fff001fefe0 = v14337;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1093;
    *(uint8_t*)0x0 = t1093;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1094;
    *(uint8_t*)0x0 = t1094;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1095;
    *(uint8_t*)0x0 = t1095;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1096;
    *(uint8_t*)0x0 = t1096;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1097;
    *(uint8_t*)0x0 = t1097;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1098;
    *(uint8_t*)0x0 = t1098;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1099;
    *(uint8_t*)0x0 = t1099;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1100;
    *(uint8_t*)0x0 = t1100;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1101;
    *(uint8_t*)0x0 = t1101;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1102;
    *(uint8_t*)0x0 = t1102;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1103;
    *(uint8_t*)0x0 = t1103;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1104;
    *(uint8_t*)0x0 = t1104;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1105;
    *(uint8_t*)0x0 = t1105;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1106;
    *(uint8_t*)0x0 = t1106;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1107;
    *(uint8_t*)0x0 = t1107;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1108;
    *(uint8_t*)0x0 = t1108;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1109;
    *(uint8_t*)0x0 = t1109;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1110;
    *(uint8_t*)0x0 = t1110;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1111;
    *(uint8_t*)0x0 = t1111;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1112;
    *(uint8_t*)0x0 = t1112;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1113;
    *(uint8_t*)0x0 = t1113;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1114;
    *(uint8_t*)0x0 = t1114;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1115;
    *(uint8_t*)0x0 = t1115;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1116;
    *(uint8_t*)0x0 = t1116;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1117;
    *(uint8_t*)0x0 = t1117;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1118;
    *(uint8_t*)0x0 = t1118;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1119;
    *(uint8_t*)0x0 = t1119;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1120;
    *(uint8_t*)0x0 = t1120;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1121;
    *(uint8_t*)0x0 = t1121;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1122;
    *(uint8_t*)0x0 = t1122;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;
```
