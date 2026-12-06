# Devirtualized pseudocode — chain driver_14046fc04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046fc04` |
| seed | `0xd486c281f82653e` |
| insns_emulated | `3631` |
| expected_insns | `1357` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc201afb8553c6253` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1313 |
| raw mem_writes | 5730 |
| stmts after lifting | 2775 |
| constant-only writes before fold | 1177 |
| constant-only writes after fold  | 1177 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 743 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.92 |

## Final register state (meta.final_regs)

```
   rax = 0xc201afb8553c5153
   rcx = 0x5ab13e55fc6585ae
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0xc201afb8553c6255
```

## CSE common sub-expressions

```
    t1 = (v2943 ^ v2941)
    t2 = (v2945 * v2941)
    t3 = (v2956 >> 0x3c)
    t4 = (v2965 >> 0x20)
    t5 = (v2967 >> (zext<64>(extract<7:0>(v2958)) & 0x3f))
    t6 = (v2987 ^ v2952)
    t7 = (v3012 * v2941)
    t8 = (v3025 ^ v3023)
    t9 = (v3027 * v3023)
   t10 = (v3038 >> 0x3c)
   t11 = (v3047 >> 0x20)
   t12 = (v3049 >> (zext<64>(extract<7:0>(v3040)) & 0x3f))
   t13 = (v3056 ^ v3034)
   t14 = (v3063 * v3023)
   t15 = (v3019 ^ v3070)
   t16 = (v3083 ^ v3081)
   t17 = (v3085 * v3081)
   t18 = (v3096 >> 0x3c)
   t19 = (v3105 >> 0x20)
   t20 = (v3107 >> (zext<64>(extract<7:0>(v3098)) & 0x3f))
   t21 = (v3121 + v3074)
   t22 = (v3114 ^ v3092)
   t23 = (v3131 * v3081)
   t24 = (v3138 ^ v3070)
   t25 = (v3151 ^ v3149)
   t26 = (v3153 * v3149)
   t27 = (v3164 >> 0x3c)
   t28 = (v3173 >> 0x20)
   t29 = (v3175 >> (zext<64>(extract<7:0>(v3166)) & 0x3f))
   t30 = (v3189 ^ v3142)
   t31 = (v3182 ^ v3160)
   t32 = (v3198 * v3149)
   t33 = (v3205 ^ v3070)
   t34 = (v3216 ^ v3209)
   t35 = (v3218 | v3191)
   t36 = concat(0x0, ((v3264 == 1) ? 0x1 : 0x0))
   t37 = (v2811 ^ v3268)
   t38 = (v3270 * v3268)
   t39 = (v3281 >> 0x3c)
   t40 = (v3290 >> 0x20)
   t41 = (v3292 >> (zext<64>(extract<7:0>(v3283)) & 0x3f))
   t42 = (v3299 ^ v3277)
   t43 = (v3306 * v3268)
   t44 = (v3313 ^ v3070)
   t45 = concat(0x0, ((v3332 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3338)
   t47 = (v3123 * v3346)
   t48 = (v3572 - v3546)
   t49 = (v3582 + v3546)
   t50 = (v3859 - v3851)
   t51 = (v3869 + v3861)
   t52 = -(v4091)
   t53 = (v4282 - v3923)
   t54 = (v4284 - v4101)
   t55 = (v4300 + v4292)
   t56 = (v3923 + v3650)
   t57 = (v4310 + v4101)
   t58 = (v4326 + v4318)
   t59 = (v4361 & v4359)
   t60 = (v4363 + v4363)
   t61 = (v3676 + v4359)
   t62 = (v4378 - v4370)
   t63 = (v4380 & v4390)
   t64 = (v4382 & v4390)
   t65 = (v4406 >> 0x2a)
   t66 = (v3676 >> 0x29)
   t67 = zext<?>(v4422)
   t68 = concat(0x0, (((~(v4439) & ~(v4443)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4447)
   t70 = concat(0x7fff001fed, vip_ctx_200)
   t71 = zext<?>(v4473)
   t72 = zext<?>(v4482)
   t73 = zext<?>(v4491)
   t74 = (v4492 << 0x2a)
   t75 = (v4500 | v4399)
   t76 = (v4514 * v4516)
   t77 = (v4522 * v4516)
   t78 = (v4516 | v4528)
   t79 = (v4530 * v4537)
   t80 = (v4545 * v4539)
   t81 = (v4539 * v4551)
   t82 = (v4557 * v4537)
   t83 = (v4579 * v4537)
   t84 = (v4537 * v4543)
   t85 = (v4581 + v4553)
   t86 = (v4587 + v4553)
   t87 = (v4617 + v4524)
   t88 = concat(extract<63:8>(v4553), vip_ctx_200)
   t89 = concat(extract<63:8>(v4585), vip_ctx_200)
   t90 = concat(extract<63:8>(v4553), 0x9b)
   t91 = concat(extract<63:8>(v4553), 0x64)
   t92 = (v4667 * v4633)
   t93 = (v4669 + v4599)
   t94 = (v4524 - v4627)
   t95 = (v4713 + v4721)
   t96 = (v4797 - v4507)
   t97 = (v4807 + v4507)
   t98 = (v4547 + v4564)
   t99 = (v4599 + v4633)
  t100 = (v4861 + v4689)
  t101 = (v4869 - v4689)
  t102 = (v4918 - v4916)
  t103 = (v4928 + v4916)
  t104 = (v4740 - v5032)
  t105 = (v5034 + v5042)
  t106 = (v4518 + v2974)
  t107 = (v5056 + v4627)
  t108 = (v5072 + v5032)
  t109 = (v5096 + v5088)
  t110 = (v5098 + v4340)
  t111 = (v5915 ^ v5913)
  t112 = (v5917 * v5913)
  t113 = (v5928 >> 0x3c)
  t114 = (v5937 >> 0x20)
  t115 = (v5939 >> (zext<64>(extract<7:0>(v5930)) & 0x3f))
  t116 = (v5946 ^ v5924)
  t117 = (v5964 ^ v5962)
  t118 = (v5966 * v5962)
  t119 = (v5977 >> 0x3c)
  t120 = (v5986 >> 0x20)
  t121 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
  t122 = (v5960 * v5913)
  t123 = (v5995 ^ v5973)
  t124 = (v6006 * v5962)
  t125 = (v6019 ^ v6017)
  t126 = (v6021 * v6017)
  t127 = (v6032 >> 0x3c)
  t128 = (v6041 >> 0x20)
  t129 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t130 = (v6050 ^ v6028)
  t131 = (v6057 * v6017)
  t132 = (v6064 ^ v6013)
  t133 = (v6075 ^ v6068)
  t134 = (v6086 ^ v6084)
  t135 = (v6088 * v6084)
  t136 = (v6099 >> 0x3c)
  t137 = (v6108 >> 0x20)
  t138 = (v6110 >> (zext<64>(extract<7:0>(v6101)) & 0x3f))
  t139 = (v6117 ^ v6095)
  t140 = (v6124 * v6084)
  t141 = (v6131 ^ v6013)
  t142 = (v6142 ^ v6135)
  t143 = (v6002 ^ v6013)
  t144 = (v6169 + v6151)
  t145 = (v6144 | v6077)
  t146 = concat(0x0, ((v6191 == 1) ? 0x1 : 0x0))
  t147 = (v6197 ^ v6195)
  t148 = (v6199 * v6195)
  t149 = (v6210 >> 0x3c)
  t150 = (v6219 >> 0x20)
  t151 = (v6221 >> (zext<64>(extract<7:0>(v6212)) & 0x3f))
  t152 = (v6228 ^ v6206)
  t153 = (v6235 * v6195)
  t154 = (v6242 ^ v6013)
  t155 = concat(0x0, ((v6261 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6267)
  t157 = (v6171 * v6275)
  t158 = (v6401 - v6397)
  t159 = (v6411 + v6397)
  t160 = (v6423 - v6415)
  t161 = (v6433 + v6425)
  t162 = (v6451 ^ v6449)
  t163 = (v6455 * v6449)
  t164 = (v6466 >> 0x3c)
  t165 = (v6475 >> 0x20)
  t166 = (v6477 >> (zext<64>(extract<7:0>(v6468)) & 0x3f))
  t167 = (v6443 + v6415)
  t168 = (v6484 ^ v6462)
  t169 = (v6499 * v6449)
  t170 = (v6512 ^ v6510)
  t171 = (v6516 * v6510)
  t172 = (v6527 >> 0x3c)
  t173 = (v6536 >> 0x20)
  t174 = (v6538 >> (zext<64>(extract<7:0>(v6529)) & 0x3f))
  t175 = (v6545 ^ v6523)
  t176 = (v6552 * v6510)
  t177 = (v6559 ^ v6506)
  t178 = (v6570 ^ v6563)
  t179 = (v6453 ^ v6579)
  t180 = (v6581 * v6579)
  t181 = (v6592 >> 0x3c)
  t182 = (v6601 >> 0x20)
  t183 = (v6603 >> (zext<64>(extract<7:0>(v6594)) & 0x3f))
  t184 = (v6610 ^ v6588)
  t185 = (v6617 * v6579)
  t186 = (v6624 ^ v6506)
  t187 = (v6637 ^ v6635)
  t188 = (v6650 * v6635)
  t189 = (v6661 >> 0x3c)
  t190 = (v6670 >> 0x20)
  t191 = (v6672 >> (zext<64>(extract<7:0>(v6663)) & 0x3f))
  t192 = (v6686 ^ v6628)
  t193 = (v6688 | v6572)
  t194 = (v6679 ^ v6657)
  t195 = (v6702 * v6635)
  t196 = (v6709 ^ v6506)
  t197 = (v6720 ^ v6713)
  t198 = (v6740 - v6491)
  t199 = (v6722 | v6695)
  t200 = concat(0x0, ((v6779 == 1) ? 0x1 : 0x0))
  t201 = (v6787 ^ v6785)
  t202 = (v6789 * v6785)
  t203 = (v6800 >> 0x3c)
  t204 = (v6809 >> 0x20)
  t205 = (v6811 >> (zext<64>(extract<7:0>(v6802)) & 0x3f))
  t206 = zext<?>(v6825)
  t207 = (v6818 ^ v6796)
  t208 = (v6846 * v6785)
  t209 = (v6853 ^ v6506)
  t210 = (v6875 - v6491)
  t211 = (v6877 - v6763)
  t212 = (v6895 ^ v6893)
  t213 = (v6897 * v6893)
  t214 = (v6908 >> 0x3c)
  t215 = (v6917 >> 0x20)
  t216 = (v6919 >> (zext<64>(extract<7:0>(v6910)) & 0x3f))
  t217 = (v6933 + v6885)
  t218 = (v6926 ^ v6904)
  t219 = (v6943 * v6893)
  t220 = (v6956 ^ v6954)
  t221 = (v6958 * v6954)
  t222 = (v6969 >> 0x3c)
  t223 = (v6978 >> 0x20)
  t224 = (v6980 >> (zext<64>(extract<7:0>(v6971)) & 0x3f))
  t225 = (v6987 ^ v6965)
  t226 = (v6994 * v6954)
  t227 = (v7001 ^ v6950)
  t228 = (v7012 ^ v7005)
  t229 = (v7023 ^ v7021)
  t230 = (v7025 * v7021)
  t231 = (v7036 >> 0x3c)
  t232 = (v7045 >> 0x20)
  t233 = (v7047 >> (zext<64>(extract<7:0>(v7038)) & 0x3f))
  t234 = (v7054 ^ v7032)
  t235 = (v7061 * v7021)
  t236 = (v7068 ^ v6950)
  t237 = (v7081 ^ v7079)
  t238 = (v7083 * v7079)
  t239 = (v7094 >> 0x3c)
  t240 = (v7103 >> 0x20)
  t241 = (v7105 >> (zext<64>(extract<7:0>(v7096)) & 0x3f))
  t242 = (v7119 ^ v7072)
  t243 = (v7121 | v7014)
  t244 = (v7112 ^ v7090)
  t245 = (v7135 * v7079)
  t246 = (v7142 ^ v6950)
  t247 = (v7153 ^ v7146)
  t248 = (v6935 * v6833)
  t249 = (v6763 + v7162)
  t250 = (v7188 + v6491)
  t251 = (v7198 - v7190)
  t252 = (v7155 | v7128)
  t253 = concat(0x0, ((v7230 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v7236)
  t255 = (v7259 ^ v7257)
  t256 = (v7261 * v7257)
  t257 = (v7272 >> 0x3c)
  t258 = (v7281 >> 0x20)
  t259 = (v7283 >> (zext<64>(extract<7:0>(v7274)) & 0x3f))
  t260 = (v7290 ^ v7268)
  t261 = (v7297 * v7257)
  t262 = (v7304 ^ v6950)
  t263 = (v7308 - v6491)
  t264 = (v7315 - v6763)
  t265 = (v7323 - v7162)
  t266 = (v7331 - v7221)
  t267 = (v7347 + v7339)
  t268 = (v7190 + v7357)
  t269 = (v7370 + v7221)
  t270 = (v7349 * v7244)
  t271 = (v7378 + v7386)
  t272 = zext<?>(v7411)
  t273 = zext<?>(v7414)
  t274 = zext<?>(v7422)
  t275 = zext<?>(v7431)
  t276 = zext<?>(v7436)
  t277 = zext<?>(v7444)
  t278 = zext<?>(v7453)
  t279 = zext<?>(v7456)
  t280 = zext<?>(v7465)
  t281 = (v7473 >> 0x1c)
  t282 = (v7482 >> 0x1b)
  t283 = zext<?>(v7491)
  t284 = concat(0x0, ((v7508 == 1) ? 0x1 : 0x0))
  t285 = concat(0x0, (((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v7533)
  t287 = zext<?>(v7544)
  t288 = zext<?>(v7549)
  t289 = zext<?>(v7557)
  t290 = zext<?>(v7566)
  t291 = zext<?>(v7575)
  t292 = (v7567 << 0x1c)
  t293 = (v7466 | v7583)
  t294 = (v7597 >> 0x38)
  t295 = (v7615 >> 0x37)
  t296 = concat(extract<63:8>(v7617), (extract<7:0>(v7617) & 0x54))
  t297 = concat(0x1cc62, ((v7633 == 1) ? 0x1 : 0x0))
  t298 = concat(extract<63:8>(v7534), ((v7646 == 1) ? 0x1 : 0x0))
  t299 = concat(0x0, (((v7508 == 1) ? 0x1 : 0x0) & ((v7646 == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, ((((v7508 == 1) ? 0x1 : 0x0) & ((v7646 == 1) ? 0x1 : 0x0)) | ((v7633 == 1) ? 0x1 : 0x0)))
  t301 = concat(extract<63:8>(v7576), (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v7784)
  t303 = concat(0x95a7d5d8104850, ((v7790 == 1) ? 0x1 : 0x0))
  t304 = concat(0x0, ((((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0) & ((v7790 == 1) ? 0x1 : 0x0)))
  t305 = concat(0x0, (((((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0) & ((v7790 == 1) ? 0x1 : 0x0)) | (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0)))
  t306 = concat(0x0, ((((((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0) & ((v7790 == 1) ? 0x1 : 0x0)) | (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7617) & 0x54)))
  t307 = concat(0xa24d4, (0xce + extract<7:0>(v7599)))
  t308 = concat(0xa24d4, ((0xce + extract<7:0>(v7599)) + ((((v7508 == 1) ? 0x1 : 0x0) & ((v7646 == 1) ? 0x1 : 0x0)) | ((v7633 == 1) ? 0x1 : 0x0))))
  t309 = concat(0xa24d4, (((0xce + extract<7:0>(v7599)) + ((((v7508 == 1) ? 0x1 : 0x0) & ((v7646 == 1) ? 0x1 : 0x0)) | ((v7633 == 1) ? 0x1 : 0x0))) - ((((((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0) & ((v7790 == 1) ? 0x1 : 0x0)) | (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7617) & 0x54))))
  t310 = (v7839 & v7590)
  t311 = concat(0xa24d4, ((((0xce + extract<7:0>(v7599)) + ((((v7508 == 1) ? 0x1 : 0x0) & ((v7646 == 1) ? 0x1 : 0x0)) | ((v7633 == 1) ? 0x1 : 0x0))) - ((((((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0) & ((v7790 == 1) ? 0x1 : 0x0)) | (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7617) & 0x54))) + 0xec))
  t312 = zext<?>(v7857)
  t313 = (v7858 << 0x38)
  t314 = (v7841 | v7860)
  t315 = (v7674 - v7867)
  t316 = (v7882 * v6268)
  t317 = (v7867 + v7884)
  t318 = -(v7888)
  t319 = (v7884 + v7906)
  t320 = (v7874 - v7910)
  t321 = (v7926 | v6826)
  t322 = (v7928 | v6350)
  t323 = (v7918 * v7946)
  t324 = (v7888 + v7906)
  t325 = (v7968 + v7964)
  t326 = (v7978 | v7208)
  t327 = zext<?>(v7998)
  t328 = zext<?>(v8001)
  t329 = zext<?>(v8009)
  t330 = zext<?>(v8020)
  t331 = zext<?>(v8025)
  t332 = zext<?>(v8033)
  t333 = zext<?>(v8042)
  t334 = zext<?>(v8045)
  t335 = zext<?>(v8054)
  t336 = (v8062 >> 0x1f)
  t337 = (v8071 >> 0x1e)
  t338 = zext<?>(v8082)
  t339 = concat(0x0, ((v8099 == 1) ? 0x1 : 0x0))
  t340 = concat(0x0, (((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v8124)
  t342 = zext<?>(v8135)
  t343 = zext<?>(v8140)
  t344 = zext<?>(v8148)
  t345 = zext<?>(v8157)
  t346 = zext<?>(v8166)
  t347 = (v8158 << 0x1f)
  t348 = (v8055 | v8174)
  t349 = (v8188 >> 0x3e)
  t350 = concat(extract<63:8>(v8125), ((v8202 == 1) ? 0x1 : 0x0))
  t351 = concat(0x0, (((v8099 == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0)))
  t352 = concat(extract<63:8>(v8125), ((v8215 == 1) ? 0x1 : 0x0))
  t353 = concat(extract<63:8>(v8125), (((v8215 == 1) ? 0x1 : 0x0) | (((v8099 == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0))))
  t354 = zext<?>(v8230)
  t355 = concat(0x0, ((v8237 == 1) ? 0x1 : 0x0))
  t356 = concat(0x0, ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8237 == 1) ? 0x1 : 0x0)))
  t357 = concat(0x0, (((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0))
  t358 = concat(0x0, ((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) | ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8237 == 1) ? 0x1 : 0x0))))
  t359 = concat(extract<63:8>(v8125), ((((v8215 == 1) ? 0x1 : 0x0) | (((v8099 == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8190)))
  t360 = concat(extract<63:8>(v8125), (((((v8215 == 1) ? 0x1 : 0x0) | (((v8099 == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8190)) - (((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) | ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8237 == 1) ? 0x1 : 0x0))) + zext<?>(v8273))))
  t361 = (v8283 & v8181)
  t362 = (v8285 - v7888)
  t363 = concat(extract<63:8>(v8125), ((((((v8215 == 1) ? 0x1 : 0x0) | (((v8099 == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8190)) - (((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) | ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8237 == 1) ? 0x1 : 0x0))) + zext<?>(v8273))) + 0x2))
  t364 = zext<?>(v8309)
  t365 = (v8310 << 0x3e)
  t366 = (v8292 + v8312)
  t367 = (v8319 - v7906)
  t368 = (v8327 - v7964)
  t369 = (v8335 * v8343)
  t370 = (v8345 + v7970)
  t371 = (v8405 - v8403)
  t372 = (v8407 - v8361)
  t373 = (v8415 - v8399)
  t374 = (v8433 + v8431)
  t375 = (v8445 | v8343)
  t376 = (v8447 | v8454)
  t377 = (v8456 * v8435)
  t378 = (v8485 + v8463)
  t379 = (v8578 | v7237)
  t380 = (v8585 | v8443)
  t381 = (v8592 | v8454)
  t382 = (v8532 * v8599)
  t383 = (v8570 + v8606)
  t384 = (v8618 - v7689)
  t385 = (v8620 * v8599)
  t386 = (v8647 * v8599)
  t387 = (v8661 * v8663)
  t388 = (v8677 * v8675)
  t389 = (v8679 + v8665)
  t390 = (v8671 * v8659)
  t391 = (v8840 * v8663)
  t392 = (v8842 + v8733)
  t393 = (v8854 + v8846)
  t394 = (v8856 + v8836)
  t395 = (v8675 * v8663)
  t396 = (v8876 * v8663)
  t397 = (v8733 - v8882)
  t398 = (v8872 + v8886)
  t399 = (v8878 + v8886)
  t400 = (v8882 + v8683)
  t401 = (v8894 * v7928)
  t402 = (v8902 - v8918)
  t403 = (v8910 + v8918)
  t404 = (v8922 * v8938)
  t405 = (v8930 + v8940)
  t406 = (v8954 & v8952)
  t407 = (v8956 + v8956)
  t408 = (v8952 + v8073)
  t409 = (v8971 - v8963)
  t410 = (v8991 & v8989)
  t411 = (v8979 & v8989)
  t412 = (v8981 & v8989)
  t413 = (v9016 + v9014)
  t414 = (v9026 >> 0x29)
  t415 = (v8073 >> 0x28)
  t416 = zext<?>(v9042)
  t417 = concat(0x0, (((~(v9059) & ~(v9063)) == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v9067)
  t419 = (0x7ecc + (v9083 + v9085))
  t420 = zext<?>(v9172)
  t421 = zext<?>(v9181)
  t422 = zext<?>(v9190)
  t423 = (v9191 << 0x29)
  t424 = (v9007 - v9206)
  t425 = (v9208 + v9199)
  t426 = (v9226 + v9206)
  t427 = (v9238 - v9230)
  t428 = (v9240 * v7946)
  t429 = (v9252 - v9230)
  t430 = (v9230 + v9248)
  t431 = (v9254 - v9248)
  t432 = (v9270 * v8938)
  t433 = (v9278 + v9262)
  t434 = (v9303 - v9301)
  t435 = (v9313 + v9305)
  t436 = (v9325 - v9301)
  t437 = (v9338 - v9334)
  t438 = (v9348 - v9346)
  t439 = (v9364 + v9356)
  t440 = (v9374 + v9346)
  t441 = (v9376 + v9334)
  t442 = (v9392 + v9384)
  t443 = (v9366 * v9402)
  t444 = (v9394 + v9404)
  t445 = (v9427 + v6857)
  t446 = (v9429 * v6826)
  t447 = (v9346 + v9441)
  t448 = (v9451 + v9443)
  t449 = (v9453 + v9437)
  t450 = (v9480 * v9482)
  t451 = (v9488 * v9482)
  t452 = (v9494 + v9490)
  t453 = (v9490 - v9504)
  t454 = (v9083 + v9508)
  t455 = (v9508 - v9524)
  t456 = (v9536 + v9528)
  t457 = (v9538 * v9402)
  t458 = (v9528 - v9546)
  t459 = (v9558 + v9550)
  t460 = (v9550 - v9568)
  t461 = (v9580 + v9572)
  t462 = (v9582 * v7237)
  t463 = (v9484 + v9441)
  t464 = (v9594 + v9504)
  t465 = (v9602 + v9524)
  t466 = (v9610 + v9546)
  t467 = (v9618 + v9568)
  t468 = (v9626 + v9590)
  t469 = (v9642 + v9634)
  t470 = (v9644 + v9087)
  t471 = (v9880 * v9878)
  t472 = (v9886 >> 0x20)
  t473 = (v9895 >> 0x3c)
  t474 = (v9888 >> (zext<64>(extract<7:0>(v9897)) & 0x3f))
  t475 = (v9904 ^ v9882)
  t476 = (v9911 * v9878)
  t477 = (v9918 ^ v9870)
  t478 = (v9876 * v9922)
  t479 = (v9870 ^ v9872)
  t480 = (v9942 ^ v9938)
  t481 = (v9874 * v9922)
  t482 = (v9960 - v9956)
  t483 = extract<63:56>(v2048)
  t484 = extract<55:48>(v2048)
  t485 = extract<47:40>(v2048)
  t486 = extract<39:32>(v2048)
  t487 = extract<31:24>(v2048)
  t488 = extract<23:16>(v2048)
  t489 = extract<15:8>(v2048)
  t490 = extract<63:56>(v2050)
  t491 = extract<55:48>(v2050)
  t492 = extract<47:40>(v2050)
  t493 = extract<39:32>(v2050)
  t494 = extract<31:24>(v2050)
  t495 = extract<23:16>(v2050)
  t496 = extract<15:8>(v2050)
  t497 = extract<63:56>(v2054)
  t498 = extract<55:48>(v2054)
  t499 = extract<47:40>(v2054)
  t500 = extract<39:32>(v2054)
  t501 = extract<31:24>(v2054)
  t502 = extract<23:16>(v2054)
  t503 = extract<15:8>(v2054)
  t504 = extract<63:56>(v2058)
  t505 = extract<55:48>(v2058)
  t506 = extract<47:40>(v2058)
  t507 = extract<39:32>(v2058)
  t508 = extract<31:24>(v2058)
  t509 = extract<23:16>(v2058)
  t510 = extract<15:8>(v2058)
  t511 = extract<63:56>(v2056)
  t512 = extract<55:48>(v2056)
  t513 = extract<47:40>(v2056)
  t514 = extract<39:32>(v2056)
  t515 = extract<31:24>(v2056)
  t516 = extract<23:16>(v2056)
  t517 = extract<15:8>(v2056)
  t518 = extract<63:56>(v2051)
  t519 = extract<55:48>(v2051)
  t520 = extract<47:40>(v2051)
  t521 = extract<39:32>(v2051)
  t522 = extract<31:24>(v2051)
  t523 = extract<23:16>(v2051)
  t524 = extract<15:8>(v2051)
  t525 = extract<63:56>(v2053)
  t526 = extract<55:48>(v2053)
  t527 = extract<47:40>(v2053)
  t528 = extract<39:32>(v2053)
  t529 = extract<31:24>(v2053)
  t530 = extract<23:16>(v2053)
  t531 = extract<15:8>(v2053)
  t532 = extract<63:56>(v2055)
  t533 = extract<55:48>(v2055)
  t534 = extract<47:40>(v2055)
  t535 = extract<39:32>(v2055)
  t536 = extract<31:24>(v2055)
  t537 = extract<23:16>(v2055)
  t538 = extract<15:8>(v2055)
  t539 = extract<63:56>(v2057)
  t540 = extract<55:48>(v2057)
  t541 = extract<47:40>(v2057)
  t542 = extract<39:32>(v2057)
  t543 = extract<31:24>(v2057)
  t544 = extract<23:16>(v2057)
  t545 = extract<15:8>(v2057)
  t546 = extract<63:56>(v2403)
  t547 = extract<55:48>(v2403)
  t548 = extract<47:40>(v2403)
  t549 = extract<39:32>(v2403)
  t550 = extract<31:24>(v2403)
  t551 = extract<23:16>(v2403)
  t552 = extract<15:8>(v2403)
  t553 = extract<63:56>(v2059)
  t554 = extract<55:48>(v2059)
  t555 = extract<47:40>(v2059)
  t556 = extract<39:32>(v2059)
  t557 = extract<31:24>(v2059)
  t558 = extract<23:16>(v2059)
  t559 = extract<15:8>(v2059)
  t560 = extract<63:56>(v2049)
  t561 = extract<55:48>(v2049)
  t562 = extract<47:40>(v2049)
  t563 = extract<39:32>(v2049)
  t564 = extract<31:24>(v2049)
  t565 = extract<23:16>(v2049)
  t566 = extract<15:8>(v2049)
  t567 = (v3317 - v3324)
  t568 = (extract<31:0>(v3336) & extract<31:0>(v3266))
  t569 = extract<63:56>(v3339)
  t570 = extract<55:48>(v3339)
  t571 = extract<47:40>(v3339)
  t572 = extract<39:32>(v3339)
  t573 = extract<31:24>(v3338)
  t574 = extract<23:16>(v3338)
  t575 = extract<15:8>(v3338)
  t576 = extract<63:56>(v3663)
  t577 = extract<55:48>(v3663)
  t578 = extract<47:40>(v3663)
  t579 = extract<39:32>(v3663)
  t580 = extract<31:24>(v3663)
  t581 = extract<23:16>(v3663)
  t582 = extract<15:8>(v3663)
  t583 = extract<63:56>(v3678)
  t584 = extract<55:48>(v3678)
  t585 = extract<47:40>(v3678)
  t586 = extract<39:32>(v3678)
  t587 = extract<31:24>(v3678)
  t588 = extract<23:16>(v3678)
  t589 = extract<15:8>(v3678)
  t590 = extract<63:56>(v3691)
  t591 = extract<55:48>(v3691)
  t592 = extract<47:40>(v3691)
  t593 = extract<39:32>(v3691)
  t594 = extract<31:24>(v3691)
  t595 = extract<23:16>(v3691)
  t596 = extract<15:8>(v3691)
  t597 = extract<63:56>(v3704)
  t598 = extract<55:48>(v3704)
  t599 = extract<47:40>(v3704)
  t600 = extract<39:32>(v3704)
  t601 = extract<31:24>(v3704)
  t602 = extract<23:16>(v3704)
  t603 = extract<15:8>(v3704)
  t604 = extract<63:56>(v4340)
  t605 = extract<55:48>(v4340)
  t606 = extract<47:40>(v4340)
  t607 = extract<39:32>(v4340)
  t608 = extract<31:24>(v4340)
  t609 = extract<23:16>(v4340)
  t610 = extract<15:8>(v4340)
  t611 = (extract<31:0>(v4415) & 0x1d15fa)
  t612 = (v4399 - v4392)
  t613 = (extract<31:0>(v4445) | v4422)
  t614 = (v4392 - v4359)
  t615 = (extract<31:0>(v4408) + zext<?>(v4457))
  t616 = (v4473 - v4447)
  t617 = (v4482 + 0xe8afd)
  t618 = extract<63:56>(v4564)
  t619 = extract<55:48>(v4564)
  t620 = extract<47:40>(v4564)
  t621 = extract<39:32>(v4564)
  t622 = extract<31:24>(v4564)
  t623 = extract<23:16>(v4564)
  t624 = extract<15:8>(v4564)
  t625 = extract<63:56>(v4585)
  t626 = extract<55:48>(v4585)
  t627 = extract<47:40>(v4585)
  t628 = extract<39:32>(v4585)
  t629 = extract<31:24>(v4585)
  t630 = extract<23:16>(v4585)
  t631 = extract<15:8>(v4585)
  t632 = extract<63:56>(v4750)
  t633 = extract<55:48>(v4750)
  t634 = extract<47:40>(v4750)
  t635 = extract<39:32>(v4750)
  t636 = extract<31:24>(v4750)
  t637 = extract<23:16>(v4750)
  t638 = extract<15:8>(v4750)
  t639 = extract<63:56>(v4821)
  t640 = extract<55:48>(v4821)
  t641 = extract<47:40>(v4821)
  t642 = extract<39:32>(v4821)
  t643 = extract<31:24>(v4821)
  t644 = extract<23:16>(v4821)
  t645 = extract<15:8>(v4821)
  t646 = extract<63:56>(v4811)
  t647 = extract<55:48>(v4811)
  t648 = extract<47:40>(v4811)
  t649 = extract<39:32>(v4811)
  t650 = extract<31:24>(v4811)
  t651 = extract<23:16>(v4811)
  t652 = extract<15:8>(v4811)
  t653 = extract<63:56>(v4897)
  t654 = extract<55:48>(v4897)
  t655 = extract<47:40>(v4897)
  t656 = extract<39:32>(v4897)
  t657 = extract<31:24>(v4897)
  t658 = extract<23:16>(v4897)
  t659 = extract<15:8>(v4897)
  t660 = extract<63:56>(v4932)
  t661 = extract<55:48>(v4932)
  t662 = extract<47:40>(v4932)
  t663 = extract<39:32>(v4932)
  t664 = extract<31:24>(v4932)
  t665 = extract<23:16>(v4932)
  t666 = extract<15:8>(v4932)
  t667 = extract<63:56>(v5122)
  t668 = extract<55:48>(v5122)
  t669 = extract<47:40>(v5122)
  t670 = extract<39:32>(v5122)
  t671 = extract<31:24>(v5122)
  t672 = extract<23:16>(v5122)
  t673 = extract<15:8>(v5122)
  t674 = extract<63:56>(v6151)
  t675 = extract<55:48>(v6151)
  t676 = extract<47:40>(v6151)
  t677 = extract<39:32>(v6151)
  t678 = extract<31:24>(v6151)
  t679 = extract<23:16>(v6151)
  t680 = extract<15:8>(v6151)
  t681 = (v6246 - v6253)
  t682 = (extract<31:0>(v6265) & extract<31:0>(v6193))
  t683 = extract<63:56>(v6268)
  t684 = extract<55:48>(v6268)
  t685 = extract<47:40>(v6268)
  t686 = extract<39:32>(v6268)
  t687 = extract<31:24>(v6267)
  t688 = extract<23:16>(v6267)
  t689 = extract<15:8>(v6267)
  t690 = extract<63:56>(v6514)
  t691 = extract<55:48>(v6514)
  t692 = extract<47:40>(v6514)
  t693 = extract<39:32>(v6514)
  t694 = extract<31:24>(v6514)
  t695 = extract<23:16>(v6514)
  t696 = extract<15:8>(v6514)
  t697 = (extract<31:0>(v6783) & 0x1)
  t698 = extract<63:56>(v6826)
  t699 = extract<55:48>(v6826)
  t700 = extract<47:40>(v6826)
  t701 = extract<39:32>(v6826)
  t702 = extract<31:24>(v6825)
  t703 = extract<23:16>(v6825)
  t704 = extract<15:8>(v6825)
  t705 = extract<63:56>(v6857)
  t706 = extract<55:48>(v6857)
  t707 = extract<47:40>(v6857)
  t708 = extract<39:32>(v6857)
  t709 = extract<31:24>(v6857)
  t710 = extract<23:16>(v6857)
  t711 = extract<15:8>(v6857)
  t712 = (extract<31:0>(v7234) & 0x1)
  t713 = extract<63:56>(v7237)
  t714 = extract<55:48>(v7237)
  t715 = extract<47:40>(v7237)
  t716 = extract<39:32>(v7237)
  t717 = extract<31:24>(v7236)
  t718 = extract<23:16>(v7236)
  t719 = extract<15:8>(v7236)
  t720 = extract<63:56>(v7357)
  t721 = extract<55:48>(v7357)
  t722 = extract<47:40>(v7357)
  t723 = extract<39:32>(v7357)
  t724 = extract<31:24>(v7357)
  t725 = extract<23:16>(v7357)
  t726 = extract<15:8>(v7357)
  t727 = extract<63:56>(v7390)
  t728 = extract<55:48>(v7390)
  t729 = extract<47:40>(v7390)
  t730 = extract<39:32>(v7390)
  t731 = extract<31:24>(v7390)
  t732 = extract<23:16>(v7390)
  t733 = extract<15:8>(v7390)
  t734 = extract<31:0>(v5911)
  t735 = (v7411 & 0x2237b03)
  t736 = (v7414 + v7414)
  t737 = extract<31:0>((v5911 + v7409))
  t738 = (v7431 & 0xfffffff)
  t739 = -(v7422)
  t740 = extract<31:0>((v5911 + v7445))
  t741 = (v7453 + 0x2237b03)
  t742 = (v7456 & 0xfffffff)
  t743 = (extract<31:0>(v7484) & 0x398c564)
  t744 = (v7436 - 0x2237b03)
  t745 = (v7465 - v7436)
  t746 = (extract<31:0>(v7475) + extract<31:0>(v7514))
  t747 = extract<31:0>((v7534 + v7542))
  t748 = (v7544 & 0xfffffff)
  t749 = (v7544 - v7491)
  t750 = (v7557 - extract<31:0>(v7531))
  t751 = (0xfffffff & v7566)
  t752 = (v7549 - 0x1cc62b2)
  t753 = (v7533 & 0xfffffff)
  t754 = (v7575 - v7549)
  t755 = extract<63:56>(v7689)
  t756 = extract<55:48>(v7689)
  t757 = extract<47:40>(v7689)
  t758 = extract<39:32>(v7689)
  t759 = extract<31:24>(v7689)
  t760 = extract<23:16>(v7689)
  t761 = extract<15:8>(v7689)
  t762 = extract<63:56>(v7702)
  t763 = extract<55:48>(v7702)
  t764 = extract<47:40>(v7702)
  t765 = extract<39:32>(v7702)
  t766 = extract<31:24>(v7702)
  t767 = extract<23:16>(v7702)
  t768 = extract<15:8>(v7702)
  t769 = extract<63:56>(v7715)
  t770 = extract<55:48>(v7715)
  t771 = extract<47:40>(v7715)
  t772 = extract<39:32>(v7715)
  t773 = extract<31:24>(v7715)
  t774 = extract<23:16>(v7715)
  t775 = extract<15:8>(v7715)
  t776 = extract<63:56>(v7728)
  t777 = extract<55:48>(v7728)
  t778 = extract<47:40>(v7728)
  t779 = extract<39:32>(v7728)
  t780 = extract<31:24>(v7728)
  t781 = extract<23:16>(v7728)
  t782 = extract<15:8>(v7728)
  t783 = extract<63:56>(v7741)
  t784 = extract<55:48>(v7741)
  t785 = extract<47:40>(v7741)
  t786 = extract<39:32>(v7741)
  t787 = extract<31:24>(v7741)
  t788 = extract<23:16>(v7741)
  t789 = extract<15:8>(v7741)
  t790 = extract<63:56>(v7754)
  t791 = extract<55:48>(v7754)
  t792 = extract<47:40>(v7754)
  t793 = extract<39:32>(v7754)
  t794 = extract<31:24>(v7754)
  t795 = extract<23:16>(v7754)
  t796 = extract<15:8>(v7754)
  t797 = (v7491 | extract<31:0>(v7531))
  t798 = ((((0xce + extract<7:0>(v7599)) + ((((v7508 == 1) ? 0x1 : 0x0) & ((v7646 == 1) ? 0x1 : 0x0)) | ((v7633 == 1) ? 0x1 : 0x0))) - ((((((~(v7525) & ~(v7529)) == 1) ? 0x1 : 0x0) & ((v7790 == 1) ? 0x1 : 0x0)) | (((~(v7666) & ~(v7670)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v7617) & 0x54))) + 0xec)
  t799 = zext<?>(v7856)
  t800 = extract<63:56>(v7928)
  t801 = extract<55:48>(v7928)
  t802 = extract<47:40>(v7928)
  t803 = extract<39:32>(v7928)
  t804 = extract<31:24>(v7928)
  t805 = extract<23:16>(v7928)
  t806 = extract<15:8>(v7928)
  t807 = extract<63:56>(v7946)
  t808 = extract<55:48>(v7946)
  t809 = extract<47:40>(v7946)
  t810 = extract<39:32>(v7946)
  t811 = extract<31:24>(v7946)
  t812 = extract<23:16>(v7946)
  t813 = extract<15:8>(v7946)
  t814 = extract<63:56>(v7980)
  t815 = extract<55:48>(v7980)
  t816 = extract<47:40>(v7980)
  t817 = extract<39:32>(v7980)
  t818 = extract<31:24>(v7980)
  t819 = extract<23:16>(v7980)
  t820 = extract<15:8>(v7980)
  t821 = (v7998 & 0x4fb2121)
  t822 = (v8001 + v8001)
  t823 = extract<31:0>((v5911 + v8018))
  t824 = (v8020 & 0x7fffffff)
  t825 = -(v8009)
  t826 = extract<31:0>((v5911 + v8034))
  t827 = (v8042 + 0x44fb2121)
  t828 = (v8045 & 0x7fffffff)
  t829 = (extract<31:0>(v8075) & 0x1bcd3ba1)
  t830 = (v8025 - 0x44fb2121)
  t831 = (v8054 - v8025)
  t832 = (extract<31:0>(v8064) + extract<31:0>(v8105))
  t833 = extract<31:0>((v8125 + v8133))
  t834 = (v8135 & 0x7fffffff)
  t835 = (v8135 - v8082)
  t836 = (v8148 - extract<31:0>(v8122))
  t837 = (0x7fffffff & v8157)
  t838 = (v8124 & 0x7fffffff)
  t839 = (v8140 - 0x4de69dd0)
  t840 = (v8082 + extract<31:0>(v8122))
  t841 = (v8166 - v8140)
  t842 = ((((((v8215 == 1) ? 0x1 : 0x0) | (((v8099 == 1) ? 0x1 : 0x0) & ((v8202 == 1) ? 0x1 : 0x0))) + extract<7:0>(v8190)) - (((((~(v8250) & ~(v8254)) == 1) ? 0x1 : 0x0) | ((((~(v8116) & ~(v8120)) == 1) ? 0x1 : 0x0) & ((v8237 == 1) ? 0x1 : 0x0))) + zext<?>(v8273))) + 0x2)
  t843 = zext<?>(v8308)
  t844 = extract<63:56>(v8493)
  t845 = extract<55:48>(v8493)
  t846 = extract<47:40>(v8493)
  t847 = extract<39:32>(v8493)
  t848 = extract<31:24>(v8493)
  t849 = extract<23:16>(v8493)
  t850 = extract<15:8>(v8493)
  t851 = extract<63:56>(v8628)
  t852 = extract<55:48>(v8628)
  t853 = extract<47:40>(v8628)
  t854 = extract<39:32>(v8628)
  t855 = extract<31:24>(v8628)
  t856 = extract<23:16>(v8628)
  t857 = extract<15:8>(v8628)
  t858 = extract<63:56>(v8750)
  t859 = extract<55:48>(v8750)
  t860 = extract<47:40>(v8750)
  t861 = extract<39:32>(v8750)
  t862 = extract<31:24>(v8750)
  t863 = extract<23:16>(v8750)
  t864 = extract<15:8>(v8750)
  t865 = (extract<31:0>(v9035) & 0x38be9a)
  t866 = (v9007 - v9000)
  t867 = (extract<31:0>(v9065) | v9042)
  t868 = (v9000 - v8993)
  t869 = extract<63:56>(v9087)
  t870 = extract<55:48>(v9087)
  t871 = extract<47:40>(v9087)
  t872 = extract<39:32>(v9087)
  t873 = extract<31:24>(v9087)
  t874 = extract<23:16>(v9087)
  t875 = extract<15:8>(v9087)
  t876 = extract<63:56>(v8349)
  t877 = extract<55:48>(v8349)
  t878 = extract<47:40>(v8349)
  t879 = extract<39:32>(v8349)
  t880 = extract<31:24>(v8349)
  t881 = extract<23:16>(v8349)
  t882 = extract<15:8>(v8349)
  t883 = extract<63:56>(v9113)
  t884 = extract<55:48>(v9113)
  t885 = extract<47:40>(v9113)
  t886 = extract<39:32>(v9113)
  t887 = extract<31:24>(v9113)
  t888 = extract<23:16>(v9113)
  t889 = extract<15:8>(v9113)
  t890 = extract<63:56>(v8610)
  t891 = extract<55:48>(v8610)
  t892 = extract<47:40>(v8610)
  t893 = extract<39:32>(v8610)
  t894 = extract<31:24>(v8610)
  t895 = extract<23:16>(v8610)
  t896 = extract<15:8>(v8610)
  t897 = extract<63:56>(v9018)
  t898 = extract<55:48>(v9018)
  t899 = extract<47:40>(v9018)
  t900 = extract<39:32>(v9018)
  t901 = extract<31:24>(v9018)
  t902 = extract<23:16>(v9018)
  t903 = extract<15:8>(v9018)
  t904 = extract<63:56>(v9148)
  t905 = extract<55:48>(v9148)
  t906 = extract<47:40>(v9148)
  t907 = extract<39:32>(v9148)
  t908 = extract<31:24>(v9148)
  t909 = extract<23:16>(v9148)
  t910 = extract<15:8>(v9148)
  t911 = extract<63:56>(v8944)
  t912 = extract<55:48>(v8944)
  t913 = extract<47:40>(v8944)
  t914 = extract<39:32>(v8944)
  t915 = extract<31:24>(v8944)
  t916 = extract<23:16>(v8944)
  t917 = extract<15:8>(v8944)
  t918 = (extract<31:0>(v9028) + zext<?>(v9077))
  t919 = (v9172 - v9067)
  t920 = (v9181 + 0x5c5f4d)
  t921 = extract<63:56>(v9282)
  t922 = extract<55:48>(v9282)
  t923 = extract<47:40>(v9282)
  t924 = extract<39:32>(v9282)
  t925 = extract<31:24>(v9282)
  t926 = extract<23:16>(v9282)
  t927 = extract<15:8>(v9282)
  t928 = extract<63:56>(v9408)
  t929 = extract<55:48>(v9408)
  t930 = extract<47:40>(v9408)
  t931 = extract<39:32>(v9408)
  t932 = extract<31:24>(v9408)
  t933 = extract<23:16>(v9408)
  t934 = extract<15:8>(v9408)
  t935 = extract<63:56>(v9461)
  t936 = extract<55:48>(v9461)
  t937 = extract<47:40>(v9461)
  t938 = extract<39:32>(v9461)
  t939 = extract<31:24>(v9461)
  t940 = extract<23:16>(v9461)
  t941 = extract<15:8>(v9461)
  t942 = extract<63:56>(v9722)
  t943 = extract<55:48>(v9722)
  t944 = extract<47:40>(v9722)
  t945 = extract<39:32>(v9722)
  t946 = extract<31:24>(v9722)
  t947 = extract<23:16>(v9722)
  t948 = extract<15:8>(v9722)
  t949 = extract<63:56>(v9698)
  t950 = extract<55:48>(v9698)
  t951 = extract<47:40>(v9698)
  t952 = extract<39:32>(v9698)
  t953 = extract<31:24>(v9698)
  t954 = extract<23:16>(v9698)
  t955 = extract<15:8>(v9698)
  t956 = extract<63:56>(v9720)
  t957 = extract<55:48>(v9720)
  t958 = extract<47:40>(v9720)
  t959 = extract<39:32>(v9720)
  t960 = extract<31:24>(v9720)
  t961 = extract<23:16>(v9720)
  t962 = extract<15:8>(v9720)
  t963 = extract<63:56>(v9696)
  t964 = extract<55:48>(v9696)
  t965 = extract<47:40>(v9696)
  t966 = extract<39:32>(v9696)
  t967 = extract<31:24>(v9696)
  t968 = extract<23:16>(v9696)
  t969 = extract<15:8>(v9696)
  t970 = extract<63:56>(v9706)
  t971 = extract<55:48>(v9706)
  t972 = extract<47:40>(v9706)
  t973 = extract<39:32>(v9706)
  t974 = extract<31:24>(v9706)
  t975 = extract<23:16>(v9706)
  t976 = extract<15:8>(v9706)
  t977 = extract<63:56>(v9738)
  t978 = extract<55:48>(v9738)
  t979 = extract<47:40>(v9738)
  t980 = extract<39:32>(v9738)
  t981 = extract<31:24>(v9738)
  t982 = extract<23:16>(v9738)
  t983 = extract<15:8>(v9738)
  t984 = extract<63:56>(v9728)
  t985 = extract<55:48>(v9728)
  t986 = extract<47:40>(v9728)
  t987 = extract<39:32>(v9728)
  t988 = extract<31:24>(v9728)
  t989 = extract<23:16>(v9728)
  t990 = extract<15:8>(v9728)
  t991 = extract<63:56>(v9736)
  t992 = extract<55:48>(v9736)
  t993 = extract<47:40>(v9736)
  t994 = extract<39:32>(v9736)
  t995 = extract<31:24>(v9736)
  t996 = extract<23:16>(v9736)
  t997 = extract<15:8>(v9736)
  t998 = extract<7:0>(v9962)
  t999 = (0x2 * extract<7:0>(v9962))
  t1000 = (0x3 * extract<7:0>(v9962))
  t1001 = (0x4 * extract<7:0>(v9962))
  t1002 = (0x5 * extract<7:0>(v9962))
  t1003 = (0x6 * extract<7:0>(v9962))
  t1004 = (0x7 * extract<7:0>(v9962))
  t1005 = (0x8 * extract<7:0>(v9962))
  t1006 = (0x9 * extract<7:0>(v9962))
  t1007 = (0xa * extract<7:0>(v9962))
  t1008 = (0xb * extract<7:0>(v9962))
  t1009 = (0xc * extract<7:0>(v9962))
  t1010 = (0xd * extract<7:0>(v9962))
  t1011 = (0xe * extract<7:0>(v9962))
  t1012 = (0xf * extract<7:0>(v9962))
  t1013 = (0x10 * extract<7:0>(v9962))
  t1014 = (0x11 * extract<7:0>(v9962))
  t1015 = (0x12 * extract<7:0>(v9962))
  t1016 = (0x13 * extract<7:0>(v9962))
  t1017 = (0x14 * extract<7:0>(v9962))
  t1018 = (0x15 * extract<7:0>(v9962))
  t1019 = (0x16 * extract<7:0>(v9962))
  t1020 = (0x17 * extract<7:0>(v9962))
  t1021 = (0x18 * extract<7:0>(v9962))
  t1022 = (0x19 * extract<7:0>(v9962))
  t1023 = (0x1a * extract<7:0>(v9962))
  t1024 = (0x1b * extract<7:0>(v9962))
  t1025 = (0x1c * extract<7:0>(v9962))
  t1026 = (0x1d * extract<7:0>(v9962))
  t1027 = (0x1e * extract<7:0>(v9962))
  t1028 = (0x1f * extract<7:0>(v9962))
  t1029 = (0x20 * extract<7:0>(v9962))
  t1030 = (0x21 * extract<7:0>(v9962))
  t1031 = (0x22 * extract<7:0>(v9962))
  t1032 = (0x23 * extract<7:0>(v9962))
  t1033 = (0x24 * extract<7:0>(v9962))
  t1034 = (0x25 * extract<7:0>(v9962))
  t1035 = (0x26 * extract<7:0>(v9962))
  t1036 = (0x27 * extract<7:0>(v9962))
  t1037 = (0x28 * extract<7:0>(v9962))
  t1038 = (0x29 * extract<7:0>(v9962))
  t1039 = (0x2a * extract<7:0>(v9962))
  t1040 = (0x2b * extract<7:0>(v9962))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415d99fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1401ac085: mov rbp, rsp
    rbp = v2770;

    // 0x1401ac08f: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1401ac0ac: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1401ac105: mov r13, rsi
    r13 = v2850;

    // 0x1401ac10f: imul rdx, rdi
    rdx = v2825;

    // 0x1401ac131: mov r11, rax
    r11 = v2811;

    // 0x1401ac134: xor r11, r9
    r11 = t1;

    // 0x1401ac137: imul r11, r9
    r11 = t2;

    // 0x1401ac13b: mov rcx, r11
    rcx = v2952;

    // 0x1401ac13e: shr rcx, 0x3c
    rcx = t3;

    // 0x1401ac142: mov rdi, r11
    rdi = v2952;

    // 0x1401ac145: shr rdi, 0x20
    rdi = t4;

    // 0x1401ac149: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1401ac158: shr rdi, cl
    rdi = t5;

    // 0x1401ac16b: xor rdi, r11
    rdi = t6;

    // 0x1401ac16e: imul rdi, r9
    rdi = t7;

    // 0x1401ac17c: mov r11, rax
    r11 = v2811;

    // 0x1401ac17f: xor r11, r9
    r11 = t8;

    // 0x1401ac182: imul r11, r9
    r11 = t9;

    // 0x1401ac186: mov rcx, r11
    rcx = v3034;

    // 0x1401ac189: shr rcx, 0x3c
    rcx = t10;

    // 0x1401ac18d: mov rdx, r11
    rdx = v3034;

    // 0x1401ac190: shr rdx, 0x20
    rdx = t11;

    // 0x1401ac194: shr rdx, cl
    rdx = t12;

    // 0x1401ac197: xor rdx, r11
    rdx = t13;

    // 0x1401ac19a: imul rdx, r9
    rdx = t14;

    // 0x1401ac19e: xor rdi, rdx
    rdi = t15;

    // 0x1401ac1ab: mov r15, rax
    r15 = v2811;

    // 0x1401ac1ae: xor r15, r14
    r15 = t16;

    // 0x1401ac1b1: imul r15, r14
    r15 = t17;

    // 0x1401ac1b5: mov rcx, r15
    rcx = v3092;

    // 0x1401ac1b8: shr rcx, 0x3c
    rcx = t18;

    // 0x1401ac1bc: mov r9, r15
    r9 = v3092;

    // 0x1401ac1bf: shr r9, 0x20
    r9 = t19;

    // 0x1401ac1c3: shr r9, cl
    r9 = t20;

    // 0x1401ac1d0: add r11, rdi
    r11 = t21;

    // 0x1401ac1d3: xor r9, r15
    r9 = t22;

    // 0x1401ac1d6: imul r9, r14
    r9 = t23;

    // 0x1401ac1da: xor r9, rdx
    r9 = t24;

    // 0x1401ac1e7: mov r14, rax
    r14 = v2811;

    // 0x1401ac1ea: xor r14, rdi
    r14 = t25;

    // 0x1401ac1ed: imul r14, rdi
    r14 = t26;

    // 0x1401ac1f1: mov rcx, r14
    rcx = v3160;

    // 0x1401ac1f4: shr rcx, 0x3c
    rcx = t27;

    // 0x1401ac1f8: mov r15, r14
    r15 = v3160;

    // 0x1401ac1fb: shr r15, 0x20
    r15 = t28;

    // 0x1401ac1ff: shr r15, cl
    r15 = t29;

    // 0x1401ac20c: xor rcx, r9
    rcx = t30;

    // 0x1401ac20f: xor r15, r14
    r15 = t31;

    // 0x1401ac212: imul r15, rdi
    r15 = t32;

    // 0x1401ac216: xor r15, rdx
    r15 = t33;

    // 0x1401ac223: xor r9, r15
    r9 = t34;

    // 0x1401ac232: imul r8, r13
    r8 = v3229;

    // 0x1401ac23c: or r9, rcx
    r9 = t35;

    // 0x1401ac23f: sete dil
    rdi = t36;

    // 0x1401ac24d: xor rax, r9
    rax = t37;

    // 0x1401ac250: imul rax, r9
    rax = t38;

    // 0x1401ac254: mov rcx, rax
    rcx = v3277;

    // 0x1401ac257: shr rcx, 0x3c
    rcx = t39;

    // 0x1401ac25b: mov r14, rax
    r14 = v3277;

    // 0x1401ac25e: shr r14, 0x20
    r14 = t40;

    // 0x1401ac262: shr r14, cl
    r14 = t41;

    // 0x1401ac265: xor r14, rax
    r14 = t42;

    // 0x1401ac268: imul r14, r9
    r14 = t43;

    // 0x1401ac26c: xor r14, rdx
    r14 = t44;

    // 0x1401ac281: sete al
    rax = t45;

    // 0x1401ac284: and eax, edi
    rax = t46;

    // 0x1401ac286: mov rdi, rax
    rdi = v3339;

    // 0x1401ac28d: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1401ac29f: mov r9, r8
    r9 = v3359;

    // 0x1401ac2a2: xor r9, rdx
    r9 = v3361;

    // 0x1401ac2a9: mov rcx, r9
    rcx = v3372;

    // 0x1401ac2b0: mov rax, r9
    rax = v3372;

    // 0x1401ac2c7: mov r15, r8
    r15 = v3359;

    // 0x1401ac2ca: xor r15, r14
    r15 = v3408;

    // 0x1401ac2d1: mov rcx, r15
    rcx = v3419;

    // 0x1401ac2d8: mov r9, r15
    r9 = v3419;

    // 0x1401ac2fa: mov r14, r8
    r14 = v3359;

    // 0x1401ac2fd: xor r14, rdx
    r14 = v3470;

    // 0x1401ac304: mov rcx, r14
    rcx = v3481;

    // 0x1401ac30b: mov r15, r14
    r15 = v3481;

    // 0x1401ac339: imul r11, rdi
    r11 = t47;

    // 0x1401ac353: sub rdx, r11
    rdx = t48;

    // 0x1401ac356: imul rdx, rdi
    rdx = v3574;

    // 0x1401ac36b: mov rdi, r8
    rdi = v3359;

    // 0x1401ac36e: xor rdi, r15
    rdi = v3595;

    // 0x1401ac375: mov rcx, rdi
    rcx = v3606;

    // 0x1401ac37c: mov r9, r12
    r9 = v2673;

    // 0x1401ac37f: mov r12, rdi
    r12 = v3606;

    // 0x1401ac389: mov rcx, r9
    rcx = v3619;

    // 0x1401ac390: mov r9, qword ptr [r9]
    r9 = v2710;

    // 0x1401ac397: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x1401ac39f: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x1401ac3a6: mov r13, qword ptr [rcx + 0x100]
    r13 = v2055;

    // 0x1401ac3b1: mov r13, qword ptr [rcx + 0x150]
    r13 = v2403;

    // 0x1401ac3bc: mov r13, qword ptr [rcx + 0x170]
    r13 = v2049;

    // 0x1401ac3d1: mov r13, qword ptr [rbp - 0x10]
    r13 = v2913;

    // 0x1401ac402: mov r14, rsi
    r14 = v3773;

    // 0x1401ac413: mov rdi, r8
    rdi = v3359;

    // 0x1401ac416: xor rdi, rsi
    rdi = v3793;

    // 0x1401ac41d: mov rcx, rdi
    rcx = v3804;

    // 0x1401ac424: mov r12, rdi
    r12 = v3804;

    // 0x1401ac438: add rdx, r11
    rdx = t49;

    // 0x1401ac43b: mov rcx, r12
    rcx = v3844;

    // 0x1401ac43e: sub rcx, rdx
    rcx = t50;

    // 0x1401ac44b: add rax, rcx
    rax = t51;

    // 0x1401ac458: mov r11, r8
    r11 = v3359;

    // 0x1401ac45b: xor r11, rdi
    r11 = v3879;

    // 0x1401ac462: mov rcx, r11
    rcx = v3890;

    // 0x1401ac469: mov rsi, r11
    rsi = v3890;

    // 0x1401ac470: shr rsi, cl
    rsi = v3905;

    // 0x1401ac477: add rax, rdx
    rax = v3851;

    // 0x1401ac48b: mov r11, r8
    r11 = v3359;

    // 0x1401ac48e: xor r11, rdi
    r11 = v3942;

    // 0x1401ac495: mov rcx, r11
    rcx = v3953;

    // 0x1401ac49c: mov rdx, r11
    rdx = v3953;

    // 0x1401ac4ba: mov r11, r8
    r11 = v3359;

    // 0x1401ac4bd: xor r11, rdi
    r11 = v4000;

    // 0x1401ac4c4: mov rcx, r11
    rcx = v4011;

    // 0x1401ac4cb: mov r14, r11
    r14 = v4011;

    // 0x1401ac4fc: mov r11, qword ptr [rbp - 0x18]
    r11 = v2850;

    // 0x1401ac507: mov rsi, rax
    rsi = v3923;

    // 0x1401ac50a: neg rsi
    rsi = t52;

    // 0x1401ac50d: imul rsi, r13
    rsi = v4093;

    // 0x1401ac524: mov r11, r8
    r11 = v3359;

    // 0x1401ac527: xor r11, rdi
    r11 = v4121;

    // 0x1401ac52e: mov rcx, r11
    rcx = v4132;

    // 0x1401ac535: mov r14, r11
    r14 = v4132;

    // 0x1401ac564: mov r10, rdi
    r10 = v4195;

    // 0x1401ac575: xor r8, rdi
    r8 = v4215;

    // 0x1401ac57c: mov rcx, r8
    rcx = v4224;

    // 0x1401ac583: mov r11, r8
    r11 = v4224;

    // 0x1401ac59b: mov rcx, r11
    rcx = v4264;

    // 0x1401ac59e: sub rcx, rax
    rcx = t53;

    // 0x1401ac5a1: sub rcx, rsi
    rcx = t54;

    // 0x1401ac5ae: add rdx, rcx
    rdx = t55;

    // 0x1401ac5b1: add rax, qword ptr [rbp - 0x38]
    rax = t56;

    // 0x1401ac5b5: add rax, rsi
    rax = t57;

    // 0x1401ac5c2: add rcx, rax
    rcx = t58;

    // 0x1401ac5c9: add rcx, rdx
    rcx = v4328;

    // 0x1401ac5da: mov rdx, r9
    rdx = v3676;

    // 0x1401ac5dd: and rdx, rcx
    rdx = t59;

    // 0x1401ac5e0: add rdx, rdx
    rdx = t60;

    // 0x1401ac5e3: lea rax, [r9 + rcx]
    rax = t61;

    // 0x1401ac5e7: mov rsi, rax
    rsi = v4378;

    // 0x1401ac5ea: sub rax, rdx
    rax = t62;

    // 0x1401ac5f7: and rsi, rdx
    rsi = t63;

    // 0x1401ac5fa: and rax, rdx
    rax = t64;

    // 0x1401ac5fd: mov r11, r9
    r11 = v3676;

    // 0x1401ac600: shr r11, 0x2a
    r11 = t65;

    // 0x1401ac604: shr r9, 0x29
    r9 = t66;

    // 0x1401ac608: and r9d, 0x1d15fa
    r9 = t67;

    // 0x1401ac614: seta dl
    rdx = t68;

    // 0x1401ac617: or edx, r9d
    rdx = t69;

    // 0x1401ac621: mov rsi, qword ptr [rbp - 8]
    rsi = v3237;

    // 0x1401ac625: mov cl, byte ptr [rsi + rcx]
    rcx = t70;

    // 0x1401ac62b: adc r11d, 0
    r11 = t71;

    // 0x1401ac62f: sub r11d, edx
    r11 = t72;

    // 0x1401ac632: add r11d, 0xe8afd
    r11 = t73;

    // 0x1401ac639: shl r11, 0x2a
    r11 = t74;

    // 0x1401ac63d: or r11, rax
    r11 = t75;

    // 0x1401ac64a: mov rax, qword ptr [rbp - 0x28]
    rax = v3339;

    // 0x1401ac64e: imul r10, rax
    r10 = t76;

    // 0x1401ac65c: imul rsi, rax
    rsi = t77;

    // 0x1401ac660: mov r15, qword ptr [rbp - 0x20]
    r15 = v3559;

    // 0x1401ac664: or rax, r15
    rax = t78;

    // 0x1401ac667: mov r9, qword ptr [rbp - 0x60]
    r9 = v3691;

    // 0x1401ac66b: imul rax, r9
    rax = t79;

    // 0x1401ac67d: imul r8, rax
    r8 = t80;

    // 0x1401ac68b: imul rax, rcx
    rax = t81;

    // 0x1401ac692: imul rcx, r9
    rcx = t82;

    // 0x1401ac6a4: imul rcx, r9
    rcx = t83;

    // 0x1401ac6a8: mov rdi, r9
    rdi = v4537;

    // 0x1401ac6ab: imul r9, rdx
    r9 = t84;

    // 0x1401ac6af: add rcx, rax
    rcx = t85;

    // 0x1401ac6b2: add r9, rax
    r9 = t86;

    // 0x1401ac6cc: add rbx, rsi
    rbx = t87;

    // 0x1401ac6cf: imul rbx, r15
    rbx = v4619;

    // 0x1401ac6d3: mov al, byte ptr [rbp - 8]
    rax = t88;

    // 0x1401ac6d6: mov dil, al
    rdi = t89;

    // 0x1401ac6dd: mov al, byte ptr [rbp - 0x10]
    rax = t90;

    // 0x1401ac6e0: not al
    rax = t91;

    // 0x1401ac6e2: or al, byte ptr [rbp - 0x30]
    rax = t91;

    // 0x1401ac6e8: mov r15, qword ptr [rbp - 0x58]
    r15 = v3773;

    // 0x1401ac6fa: imul rax, rdi
    rax = t92;

    // 0x1401ac6fe: add rax, r9
    rax = t93;

    // 0x1401ac701: sub rax, rcx
    rax = v4673;

    // 0x1401ac704: imul rax, r13
    rax = v4681;

    // 0x1401ac716: sub rdi, rdx
    rdi = v4697;

    // 0x1401ac719: imul rdi, r13
    rdi = v4699;

    // 0x1401ac71d: mov r12, r13
    r12 = v4089;

    // 0x1401ac720: sub rsi, rbx
    rsi = t94;

    // 0x1401ac72d: lea r13, [rsi + r14]
    r13 = t95;

    // 0x1401ac739: sub rsi, r13
    rsi = v4713;

    // 0x1401ac73c: mov r14, rsi
    r14 = v4740;

    // 0x1401ac73f: imul r14, r12
    r14 = v4748;

    // 0x1401ac753: mov r14, qword ptr [rbp - 0x48]
    r14 = v4195;

    // 0x1401ac757: or r12, r14
    r12 = v4774;

    // 0x1401ac75a: or r12, r15
    r12 = v4783;

    // 0x1401ac75d: mov r13, qword ptr [rbp - 0x70]
    r13 = v3663;

    // 0x1401ac761: sub r13, r11
    r13 = t96;

    // 0x1401ac764: imul r13, r12
    r13 = v4799;

    // 0x1401ac768: add r13, r11
    r13 = t97;

    // 0x1401ac76b: mov r11, qword ptr [rbp - 0x68]
    r11 = v3619;

    // 0x1401ac76f: mov r15, qword ptr [rbp - 0x18]
    r15 = v4340;

    // 0x1401ac77a: add r8, qword ptr [rbp - 0x28]
    r8 = t98;

    // 0x1401ac77e: add r9, qword ptr [rbp - 8]
    r9 = t99;

    // 0x1401ac782: add r8, rcx
    r8 = v4845;

    // 0x1401ac785: sub r9, rcx
    r9 = v4853;

    // 0x1401ac788: add r8, rax
    r8 = t100;

    // 0x1401ac78b: sub r9, rax
    r9 = t101;

    // 0x1401ac792: add r9, r8
    r9 = v4877;

    // 0x1401ac79c: mov rax, qword ptr [rbp - 0x80]
    rax = v3678;

    // 0x1401ac7a0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3704;

    // 0x1401ac7a4: sub rcx, rax
    rcx = t102;

    // 0x1401ac7a7: imul rcx, r12
    rcx = v4920;

    // 0x1401ac7ab: add rcx, rax
    rcx = t103;

    // 0x1401ac7b5: mov r12, r11
    r12 = v4819;

    // 0x1401ac7b8: mov rax, qword ptr [rbp - 0x50]
    rax = v4264;

    // 0x1401ac7bc: sub rax, rdx
    rax = v4953;

    // 0x1401ac7c2: mov rcx, rax
    rcx = v4963;

    // 0x1401ac7d2: add rdx, qword ptr [rbp - 0x38]
    rdx = v3650;

    // 0x1401ac7ea: add rcx, rax
    rcx = v5001;

    // 0x1401ac7f4: mov rax, qword ptr [rbp - 0x20]
    rax = v4750;

    // 0x1401ac7f8: sub rsi, rax
    rsi = t104;

    // 0x1401ac805: add rsi, rcx
    rsi = t105;

    // 0x1401ac80c: add r10, qword ptr [rbp - 0x88]
    r10 = t106;

    // 0x1401ac813: add r10, rbx
    r10 = t107;

    // 0x1401ac816: add r10, qword ptr [rbp - 0x30]
    r10 = v5064;

    // 0x1401ac81a: add r10, rax
    r10 = t108;

    // 0x1401ac81d: add r10, rsi
    r10 = v5080;

    // 0x1401ac82a: add rax, r10
    rax = t109;

    // 0x1401ac82d: add rax, qword ptr [rbp - 0x18]
    rax = t110;

    // 0x1401ac838: pop rbp
    rbp = v2057;

    // 0x14103eb49: mov rbp, rsp
    rbp = v5127;

    // 0x14103eb53: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14103eb5b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v5013;

    // 0x14103eb63: mov rsi, r12
    rsi = v4951;

    // 0x14103eba4: mov rsi, qword ptr [rsi + 0xf0]
    rsi = v2406;

    // 0x14103ebb8: mov rax, rdx
    rax = v5151;

    // 0x14103ebdf: mov r10, rsi
    r10 = v5224;

    // 0x14103ebe2: mov r14, rsi
    r14 = v5224;

    // 0x14103ebe5: xor r10, r9
    r10 = v5265;

    // 0x14103ebec: mov rcx, r10
    rcx = v5278;

    // 0x14103ebf3: mov rdx, r10
    rdx = v5278;

    // 0x14103ec07: mov rbx, rsi
    rbx = v5224;

    // 0x14103ec0a: xor rbx, r11
    rbx = v5307;

    // 0x14103ec11: mov rcx, rbx
    rcx = v5318;

    // 0x14103ec18: mov rsi, rbx
    rsi = v5318;

    // 0x14103ec4e: mov r10, r14
    r10 = v5269;

    // 0x14103ec51: xor r10, rdx
    r10 = v5385;

    // 0x14103ec58: mov rcx, r10
    rcx = v5407;

    // 0x14103ec5f: mov r11, r10
    r11 = v5407;

    // 0x14103ec82: or rcx, r9
    rcx = v5378;

    // 0x14103ec92: mov r10, r14
    r10 = v5269;

    // 0x14103ec95: xor r10, r9
    r10 = v5479;

    // 0x14103ec9c: mov rcx, r10
    rcx = v5490;

    // 0x14103eca3: mov r11, r10
    r11 = v5490;

    // 0x14103ecce: imul r8, rcx
    r8 = v5257;

    // 0x14103ecd2: mov r11, rcx
    r11 = v5551;

    // 0x14103ece8: imul rcx, r12
    rcx = v5582;

    // 0x14103ed24: imul rdx, rdi
    rdx = v5646;

    // 0x14103ed62: imul r8, r10
    r8 = v5704;

    // 0x14103ed9e: imul r8, r12
    r8 = v5798;

    // 0x14103eda2: mov r15, r12
    r15 = v5222;

    // 0x14103edc5: mov r13, qword ptr [rbp - 0x68]
    r13 = v4951;

    // 0x14103edc9: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2390;

    // 0x14103edea: imul r9, r10
    r9 = v5839;

    // 0x14103edf5: mov r12, qword ptr [r13 + 0x88]
    r12 = v2058;

    // 0x14103ee06: mov r8, r12
    r8 = v5911;

    // 0x14103ee09: xor r8, rdx
    r8 = t111;

    // 0x14103ee0c: imul r8, rdx
    r8 = t112;

    // 0x14103ee10: mov rcx, r8
    rcx = v5924;

    // 0x14103ee13: shr rcx, 0x3c
    rcx = t113;

    // 0x14103ee17: mov r9, r8
    r9 = v5924;

    // 0x14103ee1a: shr r9, 0x20
    r9 = t114;

    // 0x14103ee1e: shr r9, cl
    r9 = t115;

    // 0x14103ee21: xor r9, r8
    r9 = t116;

    // 0x14103ee24: mov r14, r9
    r14 = v5953;

    // 0x14103ee31: mov r10, r12
    r10 = v5911;

    // 0x14103ee34: xor r10, r9
    r10 = t117;

    // 0x14103ee37: imul r10, r9
    r10 = t118;

    // 0x14103ee3b: mov rcx, r10
    rcx = v5973;

    // 0x14103ee3e: shr rcx, 0x3c
    rcx = t119;

    // 0x14103ee42: mov r8, r10
    r8 = v5973;

    // 0x14103ee45: shr r8, 0x20
    r8 = t120;

    // 0x14103ee49: shr r8, cl
    r8 = t121;

    // 0x14103ee4c: imul r14, rdx
    r14 = t122;

    // 0x14103ee50: xor r8, r10
    r8 = t123;

    // 0x14103ee53: imul r8, r9
    r8 = t124;

    // 0x14103ee61: mov r9, r12
    r9 = v5911;

    // 0x14103ee64: xor r9, rdx
    r9 = t125;

    // 0x14103ee67: imul r9, rdx
    r9 = t126;

    // 0x14103ee6b: mov rcx, r9
    rcx = v6028;

    // 0x14103ee6e: shr rcx, 0x3c
    rcx = t127;

    // 0x14103ee72: mov rbx, r9
    rbx = v6028;

    // 0x14103ee75: shr rbx, 0x20
    rbx = t128;

    // 0x14103ee79: shr rbx, cl
    rbx = t129;

    // 0x14103ee7c: xor rbx, r9
    rbx = t130;

    // 0x14103ee7f: imul rbx, rdx
    rbx = t131;

    // 0x14103ee83: xor rbx, r8
    rbx = t132;

    // 0x14103ee90: xor r10, rbx
    r10 = t133;

    // 0x14103ee9d: mov r9, r12
    r9 = v5911;

    // 0x14103eea0: xor r9, rdx
    r9 = t134;

    // 0x14103eea3: imul r9, rdx
    r9 = t135;

    // 0x14103eea7: mov rcx, r9
    rcx = v6095;

    // 0x14103eeaa: shr rcx, 0x3c
    rcx = t136;

    // 0x14103eeae: mov rbx, r9
    rbx = v6095;

    // 0x14103eeb1: shr rbx, 0x20
    rbx = t137;

    // 0x14103eeb5: shr rbx, cl
    rbx = t138;

    // 0x14103eeb8: xor rbx, r9
    rbx = t139;

    // 0x14103eebb: imul rbx, rdx
    rbx = t140;

    // 0x14103eebf: xor rbx, r8
    rbx = t141;

    // 0x14103eecc: xor rcx, rbx
    rcx = t142;

    // 0x14103eecf: xor r14, r8
    r14 = t143;

    // 0x14103eee3: add r9, r14
    r9 = t144;

    // 0x14103eee8: or rcx, r10
    rcx = t145;

    // 0x14103eeeb: sete dl
    rdx = t146;

    // 0x14103eef8: mov rbx, r12
    rbx = v5911;

    // 0x14103eefb: xor rbx, r10
    rbx = t147;

    // 0x14103eefe: imul rbx, r10
    rbx = t148;

    // 0x14103ef02: mov rcx, rbx
    rcx = v6206;

    // 0x14103ef05: shr rcx, 0x3c
    rcx = t149;

    // 0x14103ef09: mov r14, rbx
    r14 = v6206;

    // 0x14103ef0c: shr r14, 0x20
    r14 = t150;

    // 0x14103ef10: shr r14, cl
    r14 = t151;

    // 0x14103ef13: xor r14, rbx
    r14 = t152;

    // 0x14103ef16: imul r14, r10
    r14 = t153;

    // 0x14103ef1a: xor r14, r8
    r14 = t154;

    // 0x14103ef2f: sete cl
    rcx = t155;

    // 0x14103ef32: and ecx, edx
    rcx = t156;

    // 0x14103ef34: mov r10, rcx
    r10 = v6268;

    // 0x14103ef45: mov r8, qword ptr [rbp - 0x58]
    r8 = v5269;

    // 0x14103ef49: xor r8, rdx
    r8 = v6288;

    // 0x14103ef50: mov rcx, r8
    rcx = v6299;

    // 0x14103ef57: mov rbx, r8
    rbx = v6299;

    // 0x14103ef61: mov r14, rax
    r14 = v5235;

    // 0x14103ef67: mov rcx, rax
    rcx = v6330;

    // 0x14103ef86: imul r9, r10
    r9 = t157;

    // 0x14103ef94: sub rax, r9
    rax = t158;

    // 0x14103ef97: imul rax, rcx
    rax = v6403;

    // 0x14103ef9b: add rax, r9
    rax = t159;

    // 0x14103ef9e: mov rcx, rbx
    rcx = v6379;

    // 0x14103efa1: sub rcx, rax
    rcx = t160;

    // 0x14103efae: add rsi, rcx
    rsi = t161;

    // 0x14103efb1: imul rsi, r11
    rsi = v6435;

    // 0x14103efb5: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x14103efc3: mov r8, rcx
    r8 = v6447;

    // 0x14103efc6: mov r10, rcx
    r10 = v6447;

    // 0x14103efc9: xor r8, rdx
    r8 = t162;

    // 0x14103efcc: imul r8, rdx
    r8 = t163;

    // 0x14103efd0: mov rcx, r8
    rcx = v6462;

    // 0x14103efd3: shr rcx, 0x3c
    rcx = t164;

    // 0x14103efd7: mov r9, r8
    r9 = v6462;

    // 0x14103efda: shr r9, 0x20
    r9 = t165;

    // 0x14103efde: shr r9, cl
    r9 = t166;

    // 0x14103efe1: add rsi, rax
    rsi = t167;

    // 0x14103efe4: xor r9, r8
    r9 = t168;

    // 0x14103efe7: imul r9, rdx
    r9 = t169;

    // 0x14103eff5: mov rdx, r10
    rdx = v6453;

    // 0x14103eff8: mov r11, r10
    r11 = v6453;

    // 0x14103effb: xor rdx, rax
    rdx = t170;

    // 0x14103effe: imul rdx, rax
    rdx = t171;

    // 0x14103f002: mov rcx, rdx
    rcx = v6523;

    // 0x14103f005: shr rcx, 0x3c
    rcx = t172;

    // 0x14103f009: mov r8, rdx
    r8 = v6523;

    // 0x14103f00c: shr r8, 0x20
    r8 = t173;

    // 0x14103f010: shr r8, cl
    r8 = t174;

    // 0x14103f013: xor r8, rdx
    r8 = t175;

    // 0x14103f016: imul r8, rax
    r8 = t176;

    // 0x14103f01a: xor r8, r9
    r8 = t177;

    // 0x14103f027: xor rax, r8
    rax = t178;

    // 0x14103f034: xor r10, r8
    r10 = t179;

    // 0x14103f037: imul r10, r8
    r10 = t180;

    // 0x14103f03b: mov rcx, r10
    rcx = v6588;

    // 0x14103f03e: shr rcx, 0x3c
    rcx = t181;

    // 0x14103f042: mov rdx, r10
    rdx = v6588;

    // 0x14103f045: shr rdx, 0x20
    rdx = t182;

    // 0x14103f049: shr rdx, cl
    rdx = t183;

    // 0x14103f04c: xor rdx, r10
    rdx = t184;

    // 0x14103f04f: imul rdx, r8
    rdx = t185;

    // 0x14103f053: xor rdx, r9
    rdx = t186;

    // 0x14103f060: mov r10, r11
    r10 = v6514;

    // 0x14103f067: xor r10, r8
    r10 = t187;

    // 0x14103f06a: imul r10, r8
    r10 = t188;

    // 0x14103f06e: mov rcx, r10
    rcx = v6657;

    // 0x14103f071: shr rcx, 0x3c
    rcx = t189;

    // 0x14103f075: mov rbx, r10
    rbx = v6657;

    // 0x14103f078: shr rbx, 0x20
    rbx = t190;

    // 0x14103f07c: shr rbx, cl
    rbx = t191;

    // 0x14103f089: xor rcx, rdx
    rcx = t192;

    // 0x14103f08c: or rcx, rax
    rcx = t193;

    // 0x14103f08f: xor rbx, r10
    rbx = t194;

    // 0x14103f092: imul rbx, r8
    rbx = t195;

    // 0x14103f096: xor rbx, r9
    rbx = t196;

    // 0x14103f0a3: xor rdx, rbx
    rdx = t197;

    // 0x14103f0ab: mov r15, r14
    r15 = v6328;

    // 0x14103f0b8: sub rax, rsi
    rax = t198;

    // 0x14103f0c3: imul rax, r8
    rax = v6742;

    // 0x14103f0ca: or rdx, rcx
    rdx = t199;

    // 0x14103f0cd: sete r8b
    r8 = t200;

    // 0x14103f0d1: mov r10, r8
    r10 = v6781;

    // 0x14103f0de: mov r8, r11
    r8 = v6514;

    // 0x14103f0e1: xor r8, rdx
    r8 = t201;

    // 0x14103f0e4: imul r8, rdx
    r8 = t202;

    // 0x14103f0e8: mov rcx, r8
    rcx = v6796;

    // 0x14103f0eb: shr rcx, 0x3c
    rcx = t203;

    // 0x14103f0ef: mov rbx, r8
    rbx = v6796;

    // 0x14103f0f2: shr rbx, 0x20
    rbx = t204;

    // 0x14103f0f6: shr rbx, cl
    rbx = t205;

    // 0x14103f0f9: and r10d, edi
    r10 = t206;

    // 0x14103f0fc: mov r11, r10
    r11 = v6826;

    // 0x14103f103: xor rbx, r8
    rbx = t207;

    // 0x14103f106: imul rbx, rdx
    rbx = t208;

    // 0x14103f10a: xor rbx, r9
    rbx = t209;

    // 0x14103f114: mov rdx, rbx
    rdx = v6857;

    // 0x14103f117: sub rdx, rsi
    rdx = t210;

    // 0x14103f11a: sub rdx, rax
    rdx = t211;

    // 0x14103f127: mov r9, r12
    r9 = v5911;

    // 0x14103f12a: xor r9, r8
    r9 = t212;

    // 0x14103f12d: imul r9, r8
    r9 = t213;

    // 0x14103f131: mov rcx, r9
    rcx = v6904;

    // 0x14103f134: shr rcx, 0x3c
    rcx = t214;

    // 0x14103f138: mov rbx, r9
    rbx = v6904;

    // 0x14103f13b: shr rbx, 0x20
    rbx = t215;

    // 0x14103f13f: shr rbx, cl
    rbx = t216;

    // 0x14103f14c: add rdi, rdx
    rdi = t217;

    // 0x14103f14f: xor rbx, r9
    rbx = t218;

    // 0x14103f152: imul rbx, r8
    rbx = t219;

    // 0x14103f160: mov r8, r12
    r8 = v5911;

    // 0x14103f163: xor r8, rdx
    r8 = t220;

    // 0x14103f166: imul r8, rdx
    r8 = t221;

    // 0x14103f16a: mov rcx, r8
    rcx = v6965;

    // 0x14103f16d: shr rcx, 0x3c
    rcx = t222;

    // 0x14103f171: mov r9, r8
    r9 = v6965;

    // 0x14103f174: shr r9, 0x20
    r9 = t223;

    // 0x14103f178: shr r9, cl
    r9 = t224;

    // 0x14103f17b: xor r9, r8
    r9 = t225;

    // 0x14103f17e: imul r9, rdx
    r9 = t226;

    // 0x14103f182: xor r9, rbx
    r9 = t227;

    // 0x14103f18f: xor rdx, r9
    rdx = t228;

    // 0x14103f19c: mov r10, r12
    r10 = v5911;

    // 0x14103f19f: xor r10, r9
    r10 = t229;

    // 0x14103f1a2: imul r10, r9
    r10 = t230;

    // 0x14103f1a6: mov rcx, r10
    rcx = v7032;

    // 0x14103f1a9: shr rcx, 0x3c
    rcx = t231;

    // 0x14103f1ad: mov r8, r10
    r8 = v7032;

    // 0x14103f1b0: shr r8, 0x20
    r8 = t232;

    // 0x14103f1b4: shr r8, cl
    r8 = t233;

    // 0x14103f1b7: xor r8, r10
    r8 = t234;

    // 0x14103f1ba: imul r8, r9
    r8 = t235;

    // 0x14103f1be: xor r8, rbx
    r8 = t236;

    // 0x14103f1cb: mov r10, r12
    r10 = v5911;

    // 0x14103f1ce: xor r10, r9
    r10 = t237;

    // 0x14103f1d1: imul r10, r9
    r10 = t238;

    // 0x14103f1d5: mov rcx, r10
    rcx = v7090;

    // 0x14103f1d8: shr rcx, 0x3c
    rcx = t239;

    // 0x14103f1dc: mov r14, r10
    r14 = v7090;

    // 0x14103f1df: shr r14, 0x20
    r14 = t240;

    // 0x14103f1e3: shr r14, cl
    r14 = t241;

    // 0x14103f1f0: xor rcx, r8
    rcx = t242;

    // 0x14103f1f3: or rcx, rdx
    rcx = t243;

    // 0x14103f1f6: xor r14, r10
    r14 = t244;

    // 0x14103f1f9: imul r14, r9
    r14 = t245;

    // 0x14103f1fd: xor r14, rbx
    r14 = t246;

    // 0x14103f20a: xor r8, r14
    r8 = t247;

    // 0x14103f20d: imul rdi, r11
    rdi = t248;

    // 0x14103f211: mov r10, qword ptr [rbp - 8]
    r10 = v5675;

    // 0x14103f21f: lea r14, [rax + rdi]
    r14 = t249;

    // 0x14103f223: add r14, rsi
    r14 = t250;

    // 0x14103f230: sub rdx, r14
    rdx = t251;

    // 0x14103f23b: imul rdx, r9
    rdx = v7200;

    // 0x14103f23f: or r8, rcx
    r8 = t252;

    // 0x14103f247: sete cl
    rcx = t253;

    // 0x14103f24a: and ecx, r10d
    rcx = t254;

    // 0x14103f24d: mov r11, rcx
    r11 = v7237;

    // 0x14103f25e: mov r9, r12
    r9 = v5911;

    // 0x14103f261: xor r9, r8
    r9 = t255;

    // 0x14103f264: imul r9, r8
    r9 = t256;

    // 0x14103f268: mov rcx, r9
    rcx = v7268;

    // 0x14103f26b: shr rcx, 0x3c
    rcx = t257;

    // 0x14103f26f: mov r10, r9
    r10 = v7268;

    // 0x14103f272: shr r10, 0x20
    r10 = t258;

    // 0x14103f276: shr r10, cl
    r10 = t259;

    // 0x14103f279: xor r10, r9
    r10 = t260;

    // 0x14103f27c: imul r10, r8
    r10 = t261;

    // 0x14103f280: xor r10, rbx
    r10 = t262;

    // 0x14103f283: sub r10, rsi
    r10 = t263;

    // 0x14103f286: sub r10, rax
    r10 = t264;

    // 0x14103f289: sub r10, rdi
    r10 = t265;

    // 0x14103f28c: sub r10, rdx
    r10 = t266;

    // 0x14103f299: add rax, r10
    rax = t267;

    // 0x14103f29c: mov rcx, qword ptr [r13]
    rcx = v4821;

    // 0x14103f2a7: add r14, rcx
    r14 = t268;

    // 0x14103f2aa: add r14, rdx
    r14 = t269;

    // 0x14103f2ad: imul rax, r11
    rax = t270;

    // 0x14103f2b1: add r14, rax
    r14 = t271;

    // 0x14103f2c0: mov ecx, r12d
    rcx = t272;

    // 0x14103f2c3: and ecx, eax
    rcx = t273;

    // 0x14103f2c5: add ecx, ecx
    rcx = t274;

    // 0x14103f2c7: lea ebx, [r12 + rax]
    rbx = t275;

    // 0x14103f2d0: and ebx, esi
    rbx = t276;

    // 0x14103f2d2: neg ecx
    rcx = t277;

    // 0x14103f2d4: lea edx, [r12 + rcx]
    rdx = t278;

    // 0x14103f2d8: add edx, 0x2237b03
    rdx = t279;

    // 0x14103f2de: and edx, esi
    rdx = t280;

    // 0x14103f2e0: mov r8, r12
    r8 = v5911;

    // 0x14103f2e3: shr r8, 0x1c
    r8 = t281;

    // 0x14103f2e7: mov r9, r12
    r9 = v5911;

    // 0x14103f2ea: shr r9, 0x1b
    r9 = t282;

    // 0x14103f2ee: and r9d, 0x398c564
    r9 = t283;

    // 0x14103f2f9: setb cl
    rcx = t284;

    // 0x14103f300: seta dil
    rdi = t285;

    // 0x14103f304: add r8d, ecx
    r8 = t286;

    // 0x14103f30d: lea eax, [r8 + r14]
    rax = t287;

    // 0x14103f311: mov ebx, eax
    rbx = t287;

    // 0x14103f313: and ebx, esi
    rbx = t288;

    // 0x14103f315: sub eax, r9d
    rax = t289;

    // 0x14103f318: sub eax, edi
    rax = t290;

    // 0x14103f31a: and esi, eax
    rsi = t291;

    // 0x14103f31c: shl rax, 0x1c
    rax = t292;

    // 0x14103f320: or rdx, rax
    rdx = t293;

    // 0x14103f323: mov r11, r12
    r11 = v5911;

    // 0x14103f326: shr r11, 0x38
    r11 = t294;

    // 0x14103f32f: mov r10, r12
    r10 = v5911;

    // 0x14103f332: shr r10, 0x37
    r10 = t295;

    // 0x14103f336: and r10b, 0x54
    r10 = t296;

    // 0x14103f33d: setb r14b
    r14 = t297;

    // 0x14103f348: sete r8b
    r8 = t298;

    // 0x14103f34c: and cl, r8b
    rcx = t299;

    // 0x14103f34f: or cl, r14b
    rcx = t300;

    // 0x14103f354: seta sil
    rsi = t301;

    // 0x14103f358: mov r14, qword ptr [r13 + 8]
    r14 = v4811;

    // 0x14103f367: mov rbx, qword ptr [r13 + 0x50]
    rbx = v2054;

    // 0x14103f36f: mov rbx, qword ptr [r13 + 0xe8]
    rbx = v2051;

    // 0x14103f37a: mov rbx, qword ptr [r13 + 0x100]
    rbx = v2055;

    // 0x14103f385: mov rbx, qword ptr [r13 + 0x150]
    rbx = v4897;

    // 0x14103f393: mov rbx, qword ptr [r13 + 0x158]
    rbx = v2059;

    // 0x14103f3a1: mov rbx, qword ptr [r13 + 0x170]
    rbx = v4932;

    // 0x14103f3b9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5751;

    // 0x14103f3bd: mov r13, qword ptr [rbp - 0x30]
    r13 = v5892;

    // 0x14103f3c5: or r9d, edi
    r9 = t302;

    // 0x14103f3c8: sete r8b
    r8 = t303;

    // 0x14103f3cc: and dil, r8b
    rdi = t304;

    // 0x14103f3cf: or dil, sil
    rdi = t305;

    // 0x14103f3d2: or dil, r10b
    rdi = t306;

    // 0x14103f3d5: add al, r11b
    rax = t307;

    // 0x14103f3d8: add al, cl
    rax = t308;

    // 0x14103f3da: sub al, dil
    rax = t309;

    // 0x14103f3e7: and r8, rdx
    r8 = t310;

    // 0x14103f3ea: add al, 0xec
    rax = t311;

    // 0x14103f3ec: movzx eax, al
    rax = t312;

    // 0x14103f3ef: shl rax, 0x38
    rax = t313;

    // 0x14103f3f3: or r8, rax
    r8 = t314;

    // 0x14103f3f6: sub r14, r8
    r14 = t315;

    // 0x14103f3f9: mov rax, r14
    rax = v7874;

    // 0x14103f3fc: imul rax, qword ptr [rbp - 0x80]
    rax = t316;

    // 0x14103f401: add r8, rax
    r8 = t317;

    // 0x14103f404: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5269;

    // 0x14103f408: sub rbx, r8
    rbx = t318;

    // 0x14103f40b: imul rbx, qword ptr [rbp - 0x48]
    rbx = v7898;

    // 0x14103f410: add rax, rbx
    rax = t319;

    // 0x14103f413: sub r14, rax
    r14 = t320;

    // 0x14103f416: mov rax, qword ptr [rbp - 0x10]
    rax = v6750;

    // 0x14103f41a: or rax, qword ptr [rbp - 0x78]
    rax = t321;

    // 0x14103f422: or rax, qword ptr [rbp - 0x20]
    rax = t322;

    // 0x14103f42a: imul r14, rax
    r14 = t323;

    // 0x14103f42e: lea r15, [r8 + rbx]
    r15 = t324;

    // 0x14103f432: add r15, r14
    r15 = t325;

    // 0x14103f435: mov rax, qword ptr [rbp - 8]
    rax = v7237;

    // 0x14103f439: or rax, qword ptr [rbp - 0x50]
    rax = t326;

    // 0x14103f441: mov eax, r12d
    rax = t327;

    // 0x14103f444: and eax, 0x4fb2121
    rax = t328;

    // 0x14103f449: add eax, eax
    rax = t329;

    // 0x14103f450: lea esi, [r12 + rcx]
    rsi = t330;

    // 0x14103f459: and esi, edi
    rsi = t331;

    // 0x14103f45b: neg eax
    rax = t332;

    // 0x14103f45d: lea r9d, [r12 + rax]
    r9 = t333;

    // 0x14103f461: add r9d, 0x44fb2121
    r9 = t334;

    // 0x14103f468: and r9d, edi
    r9 = t335;

    // 0x14103f46b: mov r10, r12
    r10 = v5911;

    // 0x14103f46e: shr r10, 0x1f
    r10 = t336;

    // 0x14103f472: mov r11, r12
    r11 = v5911;

    // 0x14103f475: mov r13, r12
    r13 = v5911;

    // 0x14103f478: shr r11, 0x1e
    r11 = t337;

    // 0x14103f47c: and r11d, 0x1bcd3ba1
    r11 = t338;

    // 0x14103f487: setb dl
    rdx = t339;

    // 0x14103f48f: seta cl
    rcx = t340;

    // 0x14103f492: add r10d, edx
    r10 = t341;

    // 0x14103f49b: lea eax, [r10 + r12]
    rax = t342;

    // 0x14103f49f: mov esi, eax
    rsi = t342;

    // 0x14103f4a1: and esi, edi
    rsi = t343;

    // 0x14103f4a3: sub eax, r11d
    rax = t344;

    // 0x14103f4a6: sub eax, ecx
    rax = t345;

    // 0x14103f4a8: and edi, eax
    rdi = t346;

    // 0x14103f4aa: shl rax, 0x1f
    rax = t347;

    // 0x14103f4ae: or r9, rax
    r9 = t348;

    // 0x14103f4b1: mov rax, r13
    rax = v8073;

    // 0x14103f4b4: shr rax, 0x3e
    rax = t349;

    // 0x14103f4bf: sete r10b
    r10 = t350;

    // 0x14103f4c3: and dl, r10b
    rdx = t351;

    // 0x14103f4c9: setb r10b
    r10 = t352;

    // 0x14103f4cd: or r10b, dl
    r10 = t353;

    // 0x14103f4d0: add r11d, ecx
    r11 = t354;

    // 0x14103f4d3: sete dl
    rdx = t355;

    // 0x14103f4d6: and cl, dl
    rcx = t356;

    // 0x14103f4da: seta dl
    rdx = t357;

    // 0x14103f4dd: or dl, cl
    rdx = t358;

    // 0x14103f4df: add r10b, al
    r10 = t359;

    // 0x14103f4e7: sbb r10b, dl
    r10 = t360;

    // 0x14103f4f4: and rdx, r9
    rdx = t361;

    // 0x14103f4f7: sub rdx, r8
    rdx = t362;

    // 0x14103f4fa: add r10b, 2
    r10 = t363;

    // 0x14103f4fe: movzx eax, r10b
    rax = t364;

    // 0x14103f502: shl rax, 0x3e
    rax = t365;

    // 0x14103f506: add rdx, rax
    rdx = t366;

    // 0x14103f509: sub rdx, rbx
    rdx = t367;

    // 0x14103f50c: sub rdx, r14
    rdx = t368;

    // 0x14103f50f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7980;

    // 0x14103f513: imul rdx, rbx
    rdx = t369;

    // 0x14103f517: add rdx, r15
    rdx = t370;

    // 0x14103f524: mov r14, qword ptr [rbp - 0x60]
    r14 = v6738;

    // 0x14103f538: mov rsi, rax
    rsi = v8370;

    // 0x14103f54b: mov r11, qword ptr [rbp - 0x48]
    r11 = v6330;

    // 0x14103f54f: imul rdi, r11
    rdi = v8389;

    // 0x14103f553: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5149;

    // 0x14103f55a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6514;

    // 0x14103f55e: sub rsi, r9
    rsi = t371;

    // 0x14103f561: sub rsi, rcx
    rsi = t372;

    // 0x14103f564: sub rsi, rdi
    rsi = t373;

    // 0x14103f567: mov r8, rsi
    r8 = v8423;

    // 0x14103f574: add rsi, r8
    rsi = t374;

    // 0x14103f577: mov r10, qword ptr [rbp - 0x10]
    r10 = v7928;

    // 0x14103f57b: mov r8, r10
    r8 = v8443;

    // 0x14103f57e: or r8, rbx
    r8 = t375;

    // 0x14103f581: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6350;

    // 0x14103f585: or r8, rbx
    r8 = t376;

    // 0x14103f588: imul r8, rsi
    r8 = t377;

    // 0x14103f59f: add rdi, r8
    rdi = t378;

    // 0x14103f5a6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7676;

    // 0x14103f5cb: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5192;

    // 0x14103f5e2: or rcx, qword ptr [rbp - 0x50]
    rcx = v7208;

    // 0x14103f5e6: or rcx, qword ptr [rbp - 8]
    rcx = t379;

    // 0x14103f5ea: or rcx, r10
    rcx = t380;

    // 0x14103f5ed: or rcx, rbx
    rcx = t381;

    // 0x14103f5f0: imul rdi, rcx
    rdi = t382;

    // 0x14103f5f4: add r9, rdi
    r9 = t383;

    // 0x14103f5f7: mov rax, qword ptr [rbp - 0x38]
    rax = v7702;

    // 0x14103f5fb: sub rax, qword ptr [rbp - 0x70]
    rax = t384;

    // 0x14103f5ff: imul rax, rcx
    rax = t385;

    // 0x14103f607: mov r8, qword ptr [rbp - 0x58]
    r8 = v5269;

    // 0x14103f60b: mov r15, qword ptr [rbp - 0x40]
    r15 = v7715;

    // 0x14103f60f: sub r15, r8
    r15 = v8645;

    // 0x14103f612: imul r15, rcx
    r15 = t386;

    // 0x14103f624: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7728;

    // 0x14103f62b: imul rcx, rsi
    rcx = t387;

    // 0x14103f62f: mov r14, r11
    r14 = v8397;

    // 0x14103f632: imul r14, rsi
    r14 = v8663;

    // 0x14103f640: mov rax, r14
    rax = v8671;

    // 0x14103f643: imul rax, rdi
    rax = t388;

    // 0x14103f647: add rax, rcx
    rax = t389;

    // 0x14103f654: mov rbx, r8
    rbx = v8643;

    // 0x14103f657: mov r12, r8
    r12 = v8643;

    // 0x14103f65a: xor rbx, r11
    rbx = v8691;

    // 0x14103f661: mov rcx, rbx
    rcx = v8704;

    // 0x14103f668: mov r8, rbx
    r8 = v8704;

    // 0x14103f672: imul r14, r10
    r14 = t390;

    // 0x14103f67d: mov rbx, r12
    rbx = v8695;

    // 0x14103f680: add r15, r12
    r15 = v8655;

    // 0x14103f691: xor rbx, r10
    rbx = v8769;

    // 0x14103f698: mov rcx, rbx
    rcx = v8778;

    // 0x14103f69f: mov r11, rbx
    r11 = v8778;

    // 0x14103f6d2: imul rcx, rsi
    rcx = t391;

    // 0x14103f6d6: add rcx, r14
    rcx = t392;

    // 0x14103f6e3: add r8, rcx
    r8 = t393;

    // 0x14103f6e6: add r8, r10
    r8 = t394;

    // 0x14103f6e9: imul rdi, rsi
    rdi = t395;

    // 0x14103f6f7: imul rcx, rsi
    rcx = t396;

    // 0x14103f6fb: imul r8, qword ptr [rbp - 0x20]
    r8 = v8864;

    // 0x14103f700: sub r14, r8
    r14 = t397;

    // 0x14103f703: add rdi, r14
    rdi = t398;

    // 0x14103f706: add rcx, r14
    rcx = t399;

    // 0x14103f709: add r8, rax
    r8 = t400;

    // 0x14103f70c: imul rdi, qword ptr [rbp - 0x10]
    rdi = t401;

    // 0x14103f711: sub rcx, rdi
    rcx = t402;

    // 0x14103f714: add r8, rdi
    r8 = t403;

    // 0x14103f717: mov r15, qword ptr [rbp - 0x18]
    r15 = v7980;

    // 0x14103f71b: imul rcx, r15
    rcx = t404;

    // 0x14103f71f: add r8, rcx
    r8 = t405;

    // 0x14103f72c: mov rdi, r13
    rdi = v8073;

    // 0x14103f72f: and rdi, rax
    rdi = t406;

    // 0x14103f732: add rdi, rdi
    rdi = t407;

    // 0x14103f735: add rax, r13
    rax = t408;

    // 0x14103f738: mov rcx, rax
    rcx = v8971;

    // 0x14103f73b: sub rax, rdi
    rax = t409;

    // 0x14103f748: mov r10, r13
    r10 = v8073;

    // 0x14103f74b: and r10, rdi
    r10 = t410;

    // 0x14103f74e: and rcx, rdi
    rcx = t411;

    // 0x14103f751: and rax, rdi
    rax = t412;

    // 0x14103f754: mov r14, qword ptr [rbp - 0x70]
    r14 = v7689;

    // 0x14103f758: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8628;

    // 0x14103f75c: add rsi, r14
    rsi = t413;

    // 0x14103f75f: mov rdi, r13
    rdi = v8073;

    // 0x14103f762: shr rdi, 0x29
    rdi = t414;

    // 0x14103f766: shr r13, 0x28
    r13 = t415;

    // 0x14103f76a: and r13d, 0x38be9a
    r13 = t416;

    // 0x14103f776: seta bl
    rbx = t417;

    // 0x14103f779: or ebx, r13d
    rbx = t418;

    // 0x14103f789: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7390;

    // 0x14103f790: lea rcx, [r11 + rcx + 0x7ecc]
    rcx = t419;

    // 0x14103f798: mov r12, qword ptr [rbp - 0x68]
    r12 = v4951;

    // 0x14103f7a5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8493;

    // 0x14103f7bb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8750;

    // 0x14103f7cf: adc edi, 0
    rdi = t420;

    // 0x14103f7d2: sub edi, ebx
    rdi = t421;

    // 0x14103f7d4: add edi, 0x5c5f4d
    rdi = t422;

    // 0x14103f7da: shl rdi, 0x29
    rdi = t423;

    // 0x14103f7de: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7741;

    // 0x14103f7e5: sub rax, rdx
    rax = t424;

    // 0x14103f7e8: add rax, rdi
    rax = t425;

    // 0x14103f7eb: mov r13, qword ptr [rbp - 0x48]
    r13 = v6330;

    // 0x14103f7ef: imul rax, r13
    rax = v9216;

    // 0x14103f7f3: add rax, rdx
    rax = t426;

    // 0x14103f7f6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v7754;

    // 0x14103f7fd: sub rsi, rax
    rsi = t427;

    // 0x14103f800: imul rsi, qword ptr [rbp - 0x30]
    rsi = t428;

    // 0x14103f805: mov rdx, r14
    rdx = v9014;

    // 0x14103f808: sub rdx, rax
    rdx = t429;

    // 0x14103f80b: add rax, rsi
    rax = t430;

    // 0x14103f80e: sub rdx, rsi
    rdx = t431;

    // 0x14103f811: imul rdx, r15
    rdx = t432;

    // 0x14103f815: add rdx, rax
    rdx = t433;

    // 0x14103f820: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6151;

    // 0x14103f827: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6379;

    // 0x14103f82e: sub rdx, rdi
    rdx = t434;

    // 0x14103f83b: add rax, rdx
    rax = t435;

    // 0x14103f84c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6350;

    // 0x14103f850: imul rax, rbx
    rax = v9315;

    // 0x14103f854: sub rdx, rdi
    rdx = t436;

    // 0x14103f857: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7357;

    // 0x14103f85e: sub rdx, rax
    rdx = t437;

    // 0x14103f861: sub rdx, r8
    rdx = t438;

    // 0x14103f86e: add rsi, rdx
    rsi = t439;

    // 0x14103f871: mov rdx, rdi
    rdx = v9301;

    // 0x14103f874: add rdx, r8
    rdx = t440;

    // 0x14103f877: add rdx, rax
    rdx = t441;

    // 0x14103f884: add rax, rdx
    rax = t442;

    // 0x14103f887: mov r9, qword ptr [rbp - 0x10]
    r9 = v7928;

    // 0x14103f88b: imul rsi, r9
    rsi = t443;

    // 0x14103f88f: add rax, rsi
    rax = t444;

    // 0x14103f8a4: add rax, qword ptr [rbp - 0xb8]
    rax = t445;

    // 0x14103f8ab: imul rax, qword ptr [rbp - 0x78]
    rax = t446;

    // 0x14103f8b0: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5849;

    // 0x14103f8b7: add r8, r10
    r8 = t447;

    // 0x14103f8c4: add rdx, r8
    rdx = t448;

    // 0x14103f8c7: add rdx, rax
    rdx = t449;

    // 0x14103f8dc: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6268;

    // 0x14103f8e0: imul rax, rdx
    rax = t450;

    // 0x14103f8ee: imul rsi, rdx
    rsi = t451;

    // 0x14103f8fc: add rdx, rsi
    rdx = t452;

    // 0x14103f8ff: imul rdx, r13
    rdx = v9496;

    // 0x14103f903: sub rsi, rdx
    rsi = t453;

    // 0x14103f906: add r11, rsi
    r11 = t454;

    // 0x14103f909: imul r11, rbx
    r11 = v9516;

    // 0x14103f90d: sub rsi, r11
    rsi = t455;

    // 0x14103f91a: add rdi, rsi
    rdi = t456;

    // 0x14103f91d: imul rdi, r9
    rdi = t457;

    // 0x14103f921: sub rsi, rdi
    rsi = t458;

    // 0x14103f92e: add r8, rsi
    r8 = t459;

    // 0x14103f931: imul r8, qword ptr [rbp - 0x50]
    r8 = v9560;

    // 0x14103f936: sub rsi, r8
    rsi = t460;

    // 0x14103f943: add r9, rsi
    r9 = t461;

    // 0x14103f946: imul r9, qword ptr [rbp - 8]
    r9 = t462;

    // 0x14103f94b: add rax, r10
    rax = t463;

    // 0x14103f94e: add rax, rdx
    rax = t464;

    // 0x14103f951: add rax, r11
    rax = t465;

    // 0x14103f954: add rax, rdi
    rax = t466;

    // 0x14103f957: add rax, r8
    rax = t467;

    // 0x14103f95a: add rax, r9
    rax = t468;

    // 0x14103f967: add rdx, rax
    rdx = t469;

    // 0x14103f96a: add rdx, rcx
    rdx = t470;

    // 0x14103f974: pop rbp
    rbp = v5122;

    // 0x1403d4ea3: mov rsp, r12
    rsp = v9089;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8349;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9113;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8610;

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
    r9 = v9018;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9148;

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
    rbx = v8944;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9282;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004edf7: mov rsi, rdx
    rsi = v9742;

    // 0x14004edfa: mov rdi, rcx
    rdi = v9686;

    // 0x14004edfd: movabs r9, 0xeeffc3ec6e56cfd8
    r9 = 0xeeffc3ec6e56cfd8;

    // 0x14004ee25: mov rdx, rcx
    rdx = v9686;

    // 0x14004ee28: imul rdx, rax
    rdx = t471;

    // 0x14004ee2c: mov rbp, rdx
    rbp = v9882;

    // 0x14004ee2f: shr rbp, 0x20
    rbp = t472;

    // 0x14004ee33: mov rcx, rdx
    rcx = v9882;

    // 0x14004ee36: shr rcx, 0x3c
    rcx = t473;

    // 0x14004ee3a: shr rbp, cl
    rbp = t474;

    // 0x14004ee3d: xor rbp, rdx
    rbp = t475;

    // 0x14004ee40: imul rbp, rax
    rbp = t476;

    // 0x14004ee44: xor rbp, rdi
    rbp = t477;

    // 0x14004efde: imul r10, rbp
    r10 = t478;

    // 0x14004efe2: xor rdi, r9
    rdi = t479;

    // 0x14004efe5: xor rdi, r10
    rdi = t480;

    // 0x14004efe8: imul r8, rbp
    r8 = t481;

    // 0x14004eff3: sub rax, r8
    rax = t482;

    // 0x14004eff6: mov rcx, rdi
    rcx = v9949;

    // 0x14004eff9: mov rdx, rsi
    rdx = v9868;

    // 0x14004effc: call rax
    rsp = 0x7fff001fef68;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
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
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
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
    *(uint8_t*)0x7fff001fee97 = t497;
    *(uint8_t*)0x7fff001fee96 = t498;
    *(uint8_t*)0x7fff001fee95 = t499;
    *(uint8_t*)0x7fff001fee94 = t500;
    *(uint8_t*)0x7fff001fee93 = t501;
    *(uint8_t*)0x7fff001fee92 = t502;
    *(uint8_t*)0x7fff001fee91 = t503;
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
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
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
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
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
    *(uint8_t*)0x7fff001fef2f = t518;
    *(uint8_t*)0x7fff001fef2e = t519;
    *(uint8_t*)0x7fff001fef2d = t520;
    *(uint8_t*)0x7fff001fef2c = t521;
    *(uint8_t*)0x7fff001fef2b = t522;
    *(uint8_t*)0x7fff001fef2a = t523;
    *(uint8_t*)0x7fff001fef29 = t524;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t525;
    *(uint8_t*)0x7fff001fef3e = t526;
    *(uint8_t*)0x7fff001fef3d = t527;
    *(uint8_t*)0x7fff001fef3c = t528;
    *(uint8_t*)0x7fff001fef3b = t529;
    *(uint8_t*)0x7fff001fef3a = t530;
    *(uint8_t*)0x7fff001fef39 = t531;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t532;
    *(uint8_t*)0x7fff001fef46 = t533;
    *(uint8_t*)0x7fff001fef45 = t534;
    *(uint8_t*)0x7fff001fef44 = t535;
    *(uint8_t*)0x7fff001fef43 = t536;
    *(uint8_t*)0x7fff001fef42 = t537;
    *(uint8_t*)0x7fff001fef41 = t538;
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
    *(uint8_t*)0x7fff001fef67 = t539;
    *(uint8_t*)0x7fff001fef66 = t540;
    *(uint8_t*)0x7fff001fef65 = t541;
    *(uint8_t*)0x7fff001fef64 = t542;
    *(uint8_t*)0x7fff001fef63 = t543;
    *(uint8_t*)0x7fff001fef62 = t544;
    *(uint8_t*)0x7fff001fef61 = t545;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t546;
    *(uint8_t*)0x7fff001fef96 = t547;
    *(uint8_t*)0x7fff001fef95 = t548;
    *(uint8_t*)0x7fff001fef94 = t549;
    *(uint8_t*)0x7fff001fef93 = t550;
    *(uint8_t*)0x7fff001fef92 = t551;
    *(uint8_t*)0x7fff001fef91 = t552;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t553;
    *(uint8_t*)0x7fff001fef9e = t554;
    *(uint8_t*)0x7fff001fef9d = t555;
    *(uint8_t*)0x7fff001fef9c = t556;
    *(uint8_t*)0x7fff001fef9b = t557;
    *(uint8_t*)0x7fff001fef9a = t558;
    *(uint8_t*)0x7fff001fef99 = t559;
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
    *(uint8_t*)0x7fff001fefb7 = t560;
    *(uint8_t*)0x7fff001fefb6 = t561;
    *(uint8_t*)0x7fff001fefb5 = t562;
    *(uint8_t*)0x7fff001fefb4 = t563;
    *(uint8_t*)0x7fff001fefb3 = t564;
    *(uint8_t*)0x7fff001fefb2 = t565;
    *(uint8_t*)0x7fff001fefb1 = t566;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046fc1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415d9a0e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415d9a1f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1401ac084: push rbp
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1401ac0d4: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x1db8c570ab325910;

    // 0x1401ac0e8: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x388f8e6381aef456;

    // 0x1401ac0f9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x388f8e6381aef455;

    // 0x1401ac108: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x1401ac116: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2913;

    // 0x1401ac151: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2974;

    // 0x1401ac236: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3237;

    // 0x1401ac279: cmp r14, rax
    *(bytes<0>*)<sym> = t567;

    // 0x1401ac284: and eax, edi
    *(bytes<0>*)<sym> = t568;

    // 0x1401ac289: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t569;
    *(uint8_t*)0x7fff001fee0e = t570;
    *(uint8_t*)0x7fff001fee0d = t571;
    *(uint8_t*)0x7fff001fee0c = t572;
    *(uint8_t*)0x7fff001fee0b = t573;
    *(uint8_t*)0x7fff001fee0a = t574;
    *(uint8_t*)0x7fff001fee09 = t575;
    *(uint64_t*)0x7fff001fee08 = v3339;

    // 0x1401ac345: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3559;

    // 0x1401ac38c: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3619;

    // 0x1401ac393: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3650;

    // 0x1401ac39b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t576;
    *(uint8_t*)0x7fff001fedc6 = t577;
    *(uint8_t*)0x7fff001fedc5 = t578;
    *(uint8_t*)0x7fff001fedc4 = t579;
    *(uint8_t*)0x7fff001fedc3 = t580;
    *(uint8_t*)0x7fff001fedc2 = t581;
    *(uint8_t*)0x7fff001fedc1 = t582;
    *(uint64_t*)0x7fff001fedc0 = v3663;

    // 0x1401ac3ad: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = t583;
    *(uint8_t*)0x7fff001fedb6 = t584;
    *(uint8_t*)0x7fff001fedb5 = t585;
    *(uint8_t*)0x7fff001fedb4 = t586;
    *(uint8_t*)0x7fff001fedb3 = t587;
    *(uint8_t*)0x7fff001fedb2 = t588;
    *(uint8_t*)0x7fff001fedb1 = t589;
    *(uint64_t*)0x7fff001fedb0 = v3678;

    // 0x1401ac3b8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t590;
    *(uint8_t*)0x7fff001fedd6 = t591;
    *(uint8_t*)0x7fff001fedd5 = t592;
    *(uint8_t*)0x7fff001fedd4 = t593;
    *(uint8_t*)0x7fff001fedd3 = t594;
    *(uint8_t*)0x7fff001fedd2 = t595;
    *(uint8_t*)0x7fff001fedd1 = t596;
    *(uint64_t*)0x7fff001fedd0 = v3691;

    // 0x1401ac3c3: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t597;
    *(uint8_t*)0x7fff001fedbe = t598;
    *(uint8_t*)0x7fff001fedbd = t599;
    *(uint8_t*)0x7fff001fedbc = t600;
    *(uint8_t*)0x7fff001fedbb = t601;
    *(uint8_t*)0x7fff001fedba = t602;
    *(uint8_t*)0x7fff001fedb9 = t603;
    *(uint64_t*)0x7fff001fedb8 = v3704;

    // 0x1401ac3d5: mov qword ptr [rcx + r13], rsi
    *(uint64_t*)0x7fff001fedf0 = v3004;

    // 0x1401ac3f0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xbd1733db1a4866d4;

    // 0x1401ac405: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3773;

    // 0x1401ac553: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2e6cb067a0e2bd53;

    // 0x1401ac567: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4195;

    // 0x1401ac597: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4264;

    // 0x1401ac5cc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t608;
    *(uint8_t*)0x7fff001fee1a = t609;
    *(uint8_t*)0x7fff001fee19 = t610;
    *(uint64_t*)0x7fff001fee18 = v4340;

    // 0x1401ac608: and r9d, 0x1d15fa
    *(bytes<0>*)<sym> = t611;

    // 0x1401ac611: cmp rax, rsi
    *(bytes<0>*)<sym> = t612;

    // 0x1401ac617: or edx, r9d
    *(bytes<0>*)<sym> = t613;

    // 0x1401ac61a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t614;

    // 0x1401ac62b: adc r11d, 0
    *(bytes<0>*)<sym> = t615;

    // 0x1401ac62f: sub r11d, edx
    *(bytes<0>*)<sym> = t616;

    // 0x1401ac632: add r11d, 0xe8afd
    *(bytes<0>*)<sym> = t617;

    // 0x1401ac696: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t618;
    *(uint8_t*)0x7fff001fee0e = t619;
    *(uint8_t*)0x7fff001fee0d = t620;
    *(uint8_t*)0x7fff001fee0c = t621;
    *(uint8_t*)0x7fff001fee0b = t622;
    *(uint8_t*)0x7fff001fee0a = t623;
    *(uint8_t*)0x7fff001fee09 = t624;
    *(uint64_t*)0x7fff001fee08 = v4564;

    // 0x1401ac6d9: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t625;
    *(uint8_t*)0x7fff001fee2e = t626;
    *(uint8_t*)0x7fff001fee2d = t627;
    *(uint8_t*)0x7fff001fee2c = t628;
    *(uint8_t*)0x7fff001fee2b = t629;
    *(uint8_t*)0x7fff001fee2a = t630;
    *(uint8_t*)0x7fff001fee29 = t631;
    *(uint64_t*)0x7fff001fee28 = v4633;

    // 0x1401ac735: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4725;

    // 0x1401ac743: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t632;
    *(uint8_t*)0x7fff001fee16 = t633;
    *(uint8_t*)0x7fff001fee15 = t634;
    *(uint8_t*)0x7fff001fee14 = t635;
    *(uint8_t*)0x7fff001fee13 = t636;
    *(uint8_t*)0x7fff001fee12 = t637;
    *(uint8_t*)0x7fff001fee11 = t638;
    *(uint64_t*)0x7fff001fee10 = v4750;

    // 0x1401ac773: mov qword ptr [r11], r15
    *(uint8_t*)0x7fff001fee47 = t639;
    *(uint8_t*)0x7fff001fee46 = t640;
    *(uint8_t*)0x7fff001fee45 = t641;
    *(uint8_t*)0x7fff001fee44 = t642;
    *(uint8_t*)0x7fff001fee43 = t643;
    *(uint8_t*)0x7fff001fee42 = t644;
    *(uint8_t*)0x7fff001fee41 = t645;
    *(uint64_t*)0x7fff001fee40 = v4821;

    // 0x1401ac776: mov qword ptr [r11 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t646;
    *(uint8_t*)0x7fff001fee4e = t647;
    *(uint8_t*)0x7fff001fee4d = t648;
    *(uint8_t*)0x7fff001fee4c = t649;
    *(uint8_t*)0x7fff001fee4b = t650;
    *(uint8_t*)0x7fff001fee4a = t651;
    *(uint8_t*)0x7fff001fee49 = t652;
    *(uint64_t*)0x7fff001fee48 = v4811;

    // 0x1401ac795: mov qword ptr [r11 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t653;
    *(uint8_t*)0x7fff001fef96 = t654;
    *(uint8_t*)0x7fff001fef95 = t655;
    *(uint8_t*)0x7fff001fef94 = t656;
    *(uint8_t*)0x7fff001fef93 = t657;
    *(uint8_t*)0x7fff001fef92 = t658;
    *(uint8_t*)0x7fff001fef91 = t659;
    *(uint64_t*)0x7fff001fef90 = v4897;

    // 0x1401ac7ae: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t660;
    *(uint8_t*)0x7fff001fefb6 = t661;
    *(uint8_t*)0x7fff001fefb5 = t662;
    *(uint8_t*)0x7fff001fefb4 = t663;
    *(uint8_t*)0x7fff001fefb3 = t664;
    *(uint8_t*)0x7fff001fefb2 = t665;
    *(uint8_t*)0x7fff001fefb1 = t666;
    *(uint64_t*)0x7fff001fefb0 = v4932;

    // 0x1401ac7ed: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5013;

    // 0x14103eb48: push rbp
    *(uint8_t*)0x7fff001fee37 = t667;
    *(uint8_t*)0x7fff001fee36 = t668;
    *(uint8_t*)0x7fff001fee35 = t669;
    *(uint8_t*)0x7fff001fee34 = t670;
    *(uint8_t*)0x7fff001fee33 = t671;
    *(uint8_t*)0x7fff001fee32 = t672;
    *(uint8_t*)0x7fff001fee31 = t673;
    *(uint64_t*)0x7fff001fee30 = v5122;

    // 0x14103eb66: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v4951;

    // 0x14103eb83: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa0d175e0f5308f0f;

    // 0x14103eb89: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5192;

    // 0x14103eb9d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa0d175e0f5308f10;

    // 0x14103ec4a: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5269;

    // 0x14103ecc1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14103ecf8: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x3bd24f76287b3a7e;

    // 0x14103ed0d: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v5149;

    // 0x14103ed35: cmp rax, r9
    *(bytes<0>*)<sym> = 0x1a7744519ae529e2;

    // 0x14103ed66: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5675;

    // 0x14103ed70: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5751;

    // 0x14103edd0: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v5849;

    // 0x14103edf1: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5892;

    // 0x14103eed2: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t674;
    *(uint8_t*)0x7fff001fed66 = t675;
    *(uint8_t*)0x7fff001fed65 = t676;
    *(uint8_t*)0x7fff001fed64 = t677;
    *(uint8_t*)0x7fff001fed63 = t678;
    *(uint8_t*)0x7fff001fed62 = t679;
    *(uint8_t*)0x7fff001fed61 = t680;
    *(uint64_t*)0x7fff001fed60 = v6151;

    // 0x14103ef27: cmp r14, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x14103ef32: and ecx, edx
    *(bytes<0>*)<sym> = t682;

    // 0x14103ef37: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t683;
    *(uint8_t*)0x7fff001fedb6 = t684;
    *(uint8_t*)0x7fff001fedb5 = t685;
    *(uint8_t*)0x7fff001fedb4 = t686;
    *(uint8_t*)0x7fff001fedb3 = t687;
    *(uint8_t*)0x7fff001fedb2 = t688;
    *(uint8_t*)0x7fff001fedb1 = t689;
    *(uint64_t*)0x7fff001fedb0 = v6268;

    // 0x14103ef6a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6330;

    // 0x14103ef71: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6350;

    // 0x14103ef7f: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xc;
    *(uint8_t*)0x7fff001fed6e = 0xa3;
    *(uint8_t*)0x7fff001fed6d = 0x77;
    *(uint8_t*)0x7fff001fed6c = 0x48;
    *(uint8_t*)0x7fff001fed6b = 0xb7;
    *(uint8_t*)0x7fff001fed6a = 0x9e;
    *(uint8_t*)0x7fff001fed69 = 0x3e;
    *(uint64_t*)0x7fff001fed68 = v6379;

    // 0x14103f063: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t690;
    *(uint8_t*)0x7fff001fee0e = t691;
    *(uint8_t*)0x7fff001fee0d = t692;
    *(uint8_t*)0x7fff001fee0c = t693;
    *(uint8_t*)0x7fff001fee0b = t694;
    *(uint8_t*)0x7fff001fee0a = t695;
    *(uint8_t*)0x7fff001fee09 = t696;
    *(uint64_t*)0x7fff001fee08 = v6514;

    // 0x14103f0bf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6750;

    // 0x14103f0f9: and r10d, edi
    *(bytes<0>*)<sym> = t697;

    // 0x14103f0ff: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t698;
    *(uint8_t*)0x7fff001fedbe = t699;
    *(uint8_t*)0x7fff001fedbd = t700;
    *(uint8_t*)0x7fff001fedbc = t701;
    *(uint8_t*)0x7fff001fedbb = t702;
    *(uint8_t*)0x7fff001fedba = t703;
    *(uint8_t*)0x7fff001fedb9 = t704;
    *(uint64_t*)0x7fff001fedb8 = v6826;

    // 0x14103f10d: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t705;
    *(uint8_t*)0x7fff001fed7e = t706;
    *(uint8_t*)0x7fff001fed7d = t707;
    *(uint8_t*)0x7fff001fed7c = t708;
    *(uint8_t*)0x7fff001fed7b = t709;
    *(uint8_t*)0x7fff001fed7a = t710;
    *(uint8_t*)0x7fff001fed79 = t711;
    *(uint64_t*)0x7fff001fed78 = v6857;

    // 0x14103f21b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xf9;
    *(uint8_t*)0x7fff001fedd6 = 0x6;
    *(uint8_t*)0x7fff001fedd5 = 0x3a;
    *(uint8_t*)0x7fff001fedd4 = 0x8b;
    *(uint8_t*)0x7fff001fedd3 = 0xa;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0xd4;
    *(uint64_t*)0x7fff001fedd0 = v6738;

    // 0x14103f237: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7208;

    // 0x14103f24a: and ecx, r10d
    *(bytes<0>*)<sym> = t712;

    // 0x14103f250: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t713;
    *(uint8_t*)0x7fff001fee2e = t714;
    *(uint8_t*)0x7fff001fee2d = t715;
    *(uint8_t*)0x7fff001fee2c = t716;
    *(uint8_t*)0x7fff001fee2b = t717;
    *(uint8_t*)0x7fff001fee2a = t718;
    *(uint8_t*)0x7fff001fee29 = t719;
    *(uint64_t*)0x7fff001fee28 = v7237;

    // 0x14103f2a0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t720;
    *(uint8_t*)0x7fff001fed86 = t721;
    *(uint8_t*)0x7fff001fed85 = t722;
    *(uint8_t*)0x7fff001fed84 = t723;
    *(uint8_t*)0x7fff001fed83 = t724;
    *(uint8_t*)0x7fff001fed82 = t725;
    *(uint8_t*)0x7fff001fed81 = t726;
    *(uint64_t*)0x7fff001fed80 = v7357;

    // 0x14103f2b4: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t727;
    *(uint8_t*)0x7fff001fed8e = t728;
    *(uint8_t*)0x7fff001fed8d = t729;
    *(uint8_t*)0x7fff001fed8c = t730;
    *(uint8_t*)0x7fff001fed8b = t731;
    *(uint8_t*)0x7fff001fed8a = t732;
    *(uint8_t*)0x7fff001fed89 = t733;
    *(uint64_t*)0x7fff001fed88 = v7390;

    // 0x14103f2c0: mov ecx, r12d
    *(bytes<0>*)<sym> = t734;

    // 0x14103f2c3: and ecx, eax
    *(bytes<0>*)<sym> = t735;

    // 0x14103f2c5: add ecx, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x14103f2c7: lea ebx, [r12 + rax]
    *(bytes<0>*)<sym> = t737;

    // 0x14103f2d0: and ebx, esi
    *(bytes<0>*)<sym> = t738;

    // 0x14103f2d2: neg ecx
    *(bytes<0>*)<sym> = t739;

    // 0x14103f2d4: lea edx, [r12 + rcx]
    *(bytes<0>*)<sym> = t740;

    // 0x14103f2d8: add edx, 0x2237b03
    *(bytes<0>*)<sym> = t741;

    // 0x14103f2de: and edx, esi
    *(bytes<0>*)<sym> = t742;

    // 0x14103f2ee: and r9d, 0x398c564
    *(bytes<0>*)<sym> = t743;

    // 0x14103f2f7: cmp ebx, eax
    *(bytes<0>*)<sym> = t744;

    // 0x14103f2fe: cmp edx, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x14103f304: add r8d, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x14103f30d: lea eax, [r8 + r14]
    *(bytes<0>*)<sym> = t747;

    // 0x14103f313: and ebx, esi
    *(bytes<0>*)<sym> = t748;

    // 0x14103f315: sub eax, r9d
    *(bytes<0>*)<sym> = t749;

    // 0x14103f318: sub eax, edi
    *(bytes<0>*)<sym> = t750;

    // 0x14103f31a: and esi, eax
    *(bytes<0>*)<sym> = t751;

    // 0x14103f33a: cmp ebx, r14d
    *(bytes<0>*)<sym> = t752;

    // 0x14103f341: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t753;

    // 0x14103f352: cmp esi, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x14103f360: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v7676;

    // 0x14103f36b: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t755;
    *(uint8_t*)0x7fff001fedc6 = t756;
    *(uint8_t*)0x7fff001fedc5 = t757;
    *(uint8_t*)0x7fff001fedc4 = t758;
    *(uint8_t*)0x7fff001fedc3 = t759;
    *(uint8_t*)0x7fff001fedc2 = t760;
    *(uint8_t*)0x7fff001fedc1 = t761;
    *(uint64_t*)0x7fff001fedc0 = v7689;

    // 0x14103f376: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t762;
    *(uint8_t*)0x7fff001fedfe = t763;
    *(uint8_t*)0x7fff001fedfd = t764;
    *(uint8_t*)0x7fff001fedfc = t765;
    *(uint8_t*)0x7fff001fedfb = t766;
    *(uint8_t*)0x7fff001fedfa = t767;
    *(uint8_t*)0x7fff001fedf9 = t768;
    *(uint64_t*)0x7fff001fedf8 = v7702;

    // 0x14103f381: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t769;
    *(uint8_t*)0x7fff001fedf6 = t770;
    *(uint8_t*)0x7fff001fedf5 = t771;
    *(uint8_t*)0x7fff001fedf4 = t772;
    *(uint8_t*)0x7fff001fedf3 = t773;
    *(uint8_t*)0x7fff001fedf2 = t774;
    *(uint8_t*)0x7fff001fedf1 = t775;
    *(uint64_t*)0x7fff001fedf0 = v7715;

    // 0x14103f38c: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t776;
    *(uint8_t*)0x7fff001feda6 = t777;
    *(uint8_t*)0x7fff001feda5 = t778;
    *(uint8_t*)0x7fff001feda4 = t779;
    *(uint8_t*)0x7fff001feda3 = t780;
    *(uint8_t*)0x7fff001feda2 = t781;
    *(uint8_t*)0x7fff001feda1 = t782;
    *(uint64_t*)0x7fff001feda0 = v7728;

    // 0x14103f39a: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t783;
    *(uint8_t*)0x7fff001fed9e = t784;
    *(uint8_t*)0x7fff001fed9d = t785;
    *(uint8_t*)0x7fff001fed9c = t786;
    *(uint8_t*)0x7fff001fed9b = t787;
    *(uint8_t*)0x7fff001fed9a = t788;
    *(uint8_t*)0x7fff001fed99 = t789;
    *(uint64_t*)0x7fff001fed98 = v7741;

    // 0x14103f3a8: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t790;
    *(uint8_t*)0x7fff001fed96 = t791;
    *(uint8_t*)0x7fff001fed95 = t792;
    *(uint8_t*)0x7fff001fed94 = t793;
    *(uint8_t*)0x7fff001fed93 = t794;
    *(uint8_t*)0x7fff001fed92 = t795;
    *(uint8_t*)0x7fff001fed91 = t796;
    *(uint64_t*)0x7fff001fed90 = v7754;

    // 0x14103f3c1: mov qword ptr [r8 + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v7771;

    // 0x14103f3c5: or r9d, edi
    *(bytes<0>*)<sym> = t797;

    // 0x14103f3ec: movzx eax, al
    *(bytes<0>*)<sym> = t798;
    *(bytes<0>*)<sym> = t799;

    // 0x14103f41e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t800;
    *(uint8_t*)0x7fff001fee26 = t801;
    *(uint8_t*)0x7fff001fee25 = t802;
    *(uint8_t*)0x7fff001fee24 = t803;
    *(uint8_t*)0x7fff001fee23 = t804;
    *(uint8_t*)0x7fff001fee22 = t805;
    *(uint8_t*)0x7fff001fee21 = t806;
    *(uint64_t*)0x7fff001fee20 = v7928;

    // 0x14103f426: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t807;
    *(uint8_t*)0x7fff001fee06 = t808;
    *(uint8_t*)0x7fff001fee05 = t809;
    *(uint8_t*)0x7fff001fee04 = t810;
    *(uint8_t*)0x7fff001fee03 = t811;
    *(uint8_t*)0x7fff001fee02 = t812;
    *(uint8_t*)0x7fff001fee01 = t813;
    *(uint64_t*)0x7fff001fee00 = v7946;

    // 0x14103f43d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t814;
    *(uint8_t*)0x7fff001fee1e = t815;
    *(uint8_t*)0x7fff001fee1d = t816;
    *(uint8_t*)0x7fff001fee1c = t817;
    *(uint8_t*)0x7fff001fee1b = t818;
    *(uint8_t*)0x7fff001fee1a = t819;
    *(uint8_t*)0x7fff001fee19 = t820;
    *(uint64_t*)0x7fff001fee18 = v7980;

    // 0x14103f441: mov eax, r12d
    *(bytes<0>*)<sym> = t734;

    // 0x14103f444: and eax, 0x4fb2121
    *(bytes<0>*)<sym> = t821;

    // 0x14103f449: add eax, eax
    *(bytes<0>*)<sym> = t822;

    // 0x14103f450: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t823;

    // 0x14103f459: and esi, edi
    *(bytes<0>*)<sym> = t824;

    // 0x14103f45b: neg eax
    *(bytes<0>*)<sym> = t825;

    // 0x14103f45d: lea r9d, [r12 + rax]
    *(bytes<0>*)<sym> = t826;

    // 0x14103f461: add r9d, 0x44fb2121
    *(bytes<0>*)<sym> = t827;

    // 0x14103f468: and r9d, edi
    *(bytes<0>*)<sym> = t828;

    // 0x14103f47c: and r11d, 0x1bcd3ba1
    *(bytes<0>*)<sym> = t829;

    // 0x14103f485: cmp esi, ecx
    *(bytes<0>*)<sym> = t830;

    // 0x14103f48c: cmp r9d, esi
    *(bytes<0>*)<sym> = t831;

    // 0x14103f492: add r10d, edx
    *(bytes<0>*)<sym> = t832;

    // 0x14103f49b: lea eax, [r10 + r12]
    *(bytes<0>*)<sym> = t833;

    // 0x14103f4a1: and esi, edi
    *(bytes<0>*)<sym> = t834;

    // 0x14103f4a3: sub eax, r11d
    *(bytes<0>*)<sym> = t835;

    // 0x14103f4a6: sub eax, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x14103f4a8: and edi, eax
    *(bytes<0>*)<sym> = t837;

    // 0x14103f4b8: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t838;

    // 0x14103f4c6: cmp esi, r12d
    *(bytes<0>*)<sym> = t839;

    // 0x14103f4d0: add r11d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x14103f4d8: cmp edi, esi
    *(bytes<0>*)<sym> = t841;

    // 0x14103f4fe: movzx eax, r10b
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x14103f5a2: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t844;
    *(uint8_t*)0x7fff001fee0e = t845;
    *(uint8_t*)0x7fff001fee0d = t846;
    *(uint8_t*)0x7fff001fee0c = t847;
    *(uint8_t*)0x7fff001fee0b = t848;
    *(uint8_t*)0x7fff001fee0a = t849;
    *(uint8_t*)0x7fff001fee09 = t850;
    *(uint64_t*)0x7fff001fee08 = v8493;

    // 0x14103f603: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t851;
    *(uint8_t*)0x7fff001fedfe = t852;
    *(uint8_t*)0x7fff001fedfd = t853;
    *(uint8_t*)0x7fff001fedfc = t854;
    *(uint8_t*)0x7fff001fedfb = t855;
    *(uint8_t*)0x7fff001fedfa = t856;
    *(uint8_t*)0x7fff001fedf9 = t857;
    *(uint64_t*)0x7fff001fedf8 = v8628;

    // 0x14103f683: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t858;
    *(uint8_t*)0x7fff001fedf6 = t859;
    *(uint8_t*)0x7fff001fedf5 = t860;
    *(uint8_t*)0x7fff001fedf4 = t861;
    *(uint8_t*)0x7fff001fedf3 = t862;
    *(uint8_t*)0x7fff001fedf2 = t863;
    *(uint8_t*)0x7fff001fedf1 = t864;
    *(uint64_t*)0x7fff001fedf0 = v8750;

    // 0x14103f76a: and r13d, 0x38be9a
    *(bytes<0>*)<sym> = t865;

    // 0x14103f773: cmp rax, rcx
    *(bytes<0>*)<sym> = t866;

    // 0x14103f779: or ebx, r13d
    *(bytes<0>*)<sym> = t867;

    // 0x14103f77c: cmp rcx, r10
    *(bytes<0>*)<sym> = t868;

    // 0x14103f79c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t869;
    *(uint8_t*)0x7fff001fee46 = t870;
    *(uint8_t*)0x7fff001fee45 = t871;
    *(uint8_t*)0x7fff001fee44 = t872;
    *(uint8_t*)0x7fff001fee43 = t873;
    *(uint8_t*)0x7fff001fee42 = t874;
    *(uint8_t*)0x7fff001fee41 = t875;
    *(uint64_t*)0x7fff001fee40 = v9087;

    // 0x14103f7a0: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t876;
    *(uint8_t*)0x7fff001fee4e = t877;
    *(uint8_t*)0x7fff001fee4d = t878;
    *(uint8_t*)0x7fff001fee4c = t879;
    *(uint8_t*)0x7fff001fee4b = t880;
    *(uint8_t*)0x7fff001fee4a = t881;
    *(uint8_t*)0x7fff001fee49 = t882;
    *(uint64_t*)0x7fff001fee48 = v8349;

    // 0x14103f7a9: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t883;
    *(uint8_t*)0x7fff001fee76 = t884;
    *(uint8_t*)0x7fff001fee75 = t885;
    *(uint8_t*)0x7fff001fee74 = t886;
    *(uint8_t*)0x7fff001fee73 = t887;
    *(uint8_t*)0x7fff001fee72 = t888;
    *(uint8_t*)0x7fff001fee71 = t889;
    *(uint64_t*)0x7fff001fee70 = v9113;

    // 0x14103f7ae: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t890;
    *(uint8_t*)0x7fff001fee8e = t891;
    *(uint8_t*)0x7fff001fee8d = t892;
    *(uint8_t*)0x7fff001fee8c = t893;
    *(uint8_t*)0x7fff001fee8b = t894;
    *(uint8_t*)0x7fff001fee8a = t895;
    *(uint8_t*)0x7fff001fee89 = t896;
    *(uint64_t*)0x7fff001fee88 = v8610;

    // 0x14103f7b3: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t897;
    *(uint8_t*)0x7fff001fef2e = t898;
    *(uint8_t*)0x7fff001fef2d = t899;
    *(uint8_t*)0x7fff001fef2c = t900;
    *(uint8_t*)0x7fff001fef2b = t901;
    *(uint8_t*)0x7fff001fef2a = t902;
    *(uint8_t*)0x7fff001fef29 = t903;
    *(uint64_t*)0x7fff001fef28 = v9018;

    // 0x14103f7bf: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t904;
    *(uint8_t*)0x7fff001fef46 = t905;
    *(uint8_t*)0x7fff001fef45 = t906;
    *(uint8_t*)0x7fff001fef44 = t907;
    *(uint8_t*)0x7fff001fef43 = t908;
    *(uint8_t*)0x7fff001fef42 = t909;
    *(uint8_t*)0x7fff001fef41 = t910;
    *(uint64_t*)0x7fff001fef40 = v9148;

    // 0x14103f7c7: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t911;
    *(uint8_t*)0x7fff001fef96 = t912;
    *(uint8_t*)0x7fff001fef95 = t913;
    *(uint8_t*)0x7fff001fef94 = t914;
    *(uint8_t*)0x7fff001fef93 = t915;
    *(uint8_t*)0x7fff001fef92 = t916;
    *(uint8_t*)0x7fff001fef91 = t917;
    *(uint64_t*)0x7fff001fef90 = v8944;

    // 0x14103f7cf: adc edi, 0
    *(bytes<0>*)<sym> = t918;

    // 0x14103f7d2: sub edi, ebx
    *(bytes<0>*)<sym> = t919;

    // 0x14103f7d4: add edi, 0x5c5f4d
    *(bytes<0>*)<sym> = t920;

    // 0x14103f818: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t921;
    *(uint8_t*)0x7fff001fefb6 = t922;
    *(uint8_t*)0x7fff001fefb5 = t923;
    *(uint8_t*)0x7fff001fefb4 = t924;
    *(uint8_t*)0x7fff001fefb3 = t925;
    *(uint8_t*)0x7fff001fefb2 = t926;
    *(uint8_t*)0x7fff001fefb1 = t927;
    *(uint64_t*)0x7fff001fefb0 = v9282;

    // 0x14103f892: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t928;
    *(uint8_t*)0x7fff001fefde = t929;
    *(uint8_t*)0x7fff001fefdd = t930;
    *(uint8_t*)0x7fff001fefdc = t931;
    *(uint8_t*)0x7fff001fefdb = t932;
    *(uint8_t*)0x7fff001fefda = t933;
    *(uint8_t*)0x7fff001fefd9 = t934;
    *(uint64_t*)0x7fff001fefd8 = v9408;

    // 0x14103f8ca: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t935;
    *(uint8_t*)0x7fff001fefe6 = t936;
    *(uint8_t*)0x7fff001fefe5 = t937;
    *(uint8_t*)0x7fff001fefe4 = t938;
    *(uint8_t*)0x7fff001fefe3 = t939;
    *(uint8_t*)0x7fff001fefe2 = t940;
    *(uint8_t*)0x7fff001fefe1 = t941;
    *(uint64_t*)0x7fff001fefe0 = v9461;

    // 0x1403d4ea6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4eab;

    // 0x1403d4eb3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4eb7;

    // 0x14004ede7: push r15
    *(uint8_t*)0x7fff001feff7 = t942;
    *(uint8_t*)0x7fff001feff6 = t943;
    *(uint8_t*)0x7fff001feff5 = t944;
    *(uint8_t*)0x7fff001feff4 = t945;
    *(uint8_t*)0x7fff001feff3 = t946;
    *(uint8_t*)0x7fff001feff2 = t947;
    *(uint8_t*)0x7fff001feff1 = t948;
    *(uint64_t*)0x7fff001feff0 = v9722;

    // 0x14004ede9: push r14
    *(uint8_t*)0x7fff001fefef = t949;
    *(uint8_t*)0x7fff001fefee = t950;
    *(uint8_t*)0x7fff001fefed = t951;
    *(uint8_t*)0x7fff001fefec = t952;
    *(uint8_t*)0x7fff001fefeb = t953;
    *(uint8_t*)0x7fff001fefea = t954;
    *(uint8_t*)0x7fff001fefe9 = t955;
    *(uint64_t*)0x7fff001fefe8 = v9698;

    // 0x14004edeb: push r13
    *(uint8_t*)0x7fff001fefe7 = t956;
    *(uint8_t*)0x7fff001fefe6 = t957;
    *(uint8_t*)0x7fff001fefe5 = t958;
    *(uint8_t*)0x7fff001fefe4 = t959;
    *(uint8_t*)0x7fff001fefe3 = t960;
    *(uint8_t*)0x7fff001fefe2 = t961;
    *(uint8_t*)0x7fff001fefe1 = t962;
    *(uint64_t*)0x7fff001fefe0 = v9720;

    // 0x14004eded: push r12
    *(uint8_t*)0x7fff001fefdf = t963;
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefdd = t965;
    *(uint8_t*)0x7fff001fefdc = t966;
    *(uint8_t*)0x7fff001fefdb = t967;
    *(uint8_t*)0x7fff001fefda = t968;
    *(uint8_t*)0x7fff001fefd9 = t969;
    *(uint64_t*)0x7fff001fefd8 = v9696;

    // 0x14004edef: push rsi
    *(uint8_t*)0x7fff001fefd7 = t970;
    *(uint8_t*)0x7fff001fefd6 = t971;
    *(uint8_t*)0x7fff001fefd5 = t972;
    *(uint8_t*)0x7fff001fefd4 = t973;
    *(uint8_t*)0x7fff001fefd3 = t974;
    *(uint8_t*)0x7fff001fefd2 = t975;
    *(uint8_t*)0x7fff001fefd1 = t976;
    *(uint64_t*)0x7fff001fefd0 = v9706;

    // 0x14004edf0: push rdi
    *(uint8_t*)0x7fff001fefcf = t977;
    *(uint8_t*)0x7fff001fefce = t978;
    *(uint8_t*)0x7fff001fefcd = t979;
    *(uint8_t*)0x7fff001fefcc = t980;
    *(uint8_t*)0x7fff001fefcb = t981;
    *(uint8_t*)0x7fff001fefca = t982;
    *(uint8_t*)0x7fff001fefc9 = t983;
    *(uint64_t*)0x7fff001fefc8 = v9738;

    // 0x14004edf1: push rbp
    *(uint8_t*)0x7fff001fefc7 = t984;
    *(uint8_t*)0x7fff001fefc6 = t985;
    *(uint8_t*)0x7fff001fefc5 = t986;
    *(uint8_t*)0x7fff001fefc4 = t987;
    *(uint8_t*)0x7fff001fefc3 = t988;
    *(uint8_t*)0x7fff001fefc2 = t989;
    *(uint8_t*)0x7fff001fefc1 = t990;
    *(uint64_t*)0x7fff001fefc0 = v9728;

    // 0x14004edf2: push rbx
    *(uint8_t*)0x7fff001fefbf = t991;
    *(uint8_t*)0x7fff001fefbe = t992;
    *(uint8_t*)0x7fff001fefbd = t993;
    *(uint8_t*)0x7fff001fefbc = t994;
    *(uint8_t*)0x7fff001fefbb = t995;
    *(uint8_t*)0x7fff001fefba = t996;
    *(uint8_t*)0x7fff001fefb9 = t997;
    *(uint64_t*)0x7fff001fefb8 = v9736;

    // 0x14004ee47: cmp qword ptr [rsi + 0x40], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14004effc: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x4;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = 0x14004effe;

    // 0xc201afb8553c5153: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t998;
    *(uint8_t*)0xc201afb8553c5153 = t998;

    // 0xc201afb8553c5155: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t999;
    *(uint8_t*)0xc201afb8553c5153 = t999;

    // 0xc201afb8553c5157: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1000;
    *(uint8_t*)0xc201afb8553c5153 = t1000;

    // 0xc201afb8553c5159: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1001;
    *(uint8_t*)0xc201afb8553c5153 = t1001;

    // 0xc201afb8553c515b: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1002;
    *(uint8_t*)0xc201afb8553c5153 = t1002;

    // 0xc201afb8553c515d: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1003;
    *(uint8_t*)0xc201afb8553c5153 = t1003;

    // 0xc201afb8553c515f: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1004;
    *(uint8_t*)0xc201afb8553c5153 = t1004;

    // 0xc201afb8553c5161: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1005;
    *(uint8_t*)0xc201afb8553c5153 = t1005;

    // 0xc201afb8553c5163: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1006;
    *(uint8_t*)0xc201afb8553c5153 = t1006;

    // 0xc201afb8553c5165: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1007;
    *(uint8_t*)0xc201afb8553c5153 = t1007;

    // 0xc201afb8553c5167: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1008;
    *(uint8_t*)0xc201afb8553c5153 = t1008;

    // 0xc201afb8553c5169: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1009;
    *(uint8_t*)0xc201afb8553c5153 = t1009;

    // 0xc201afb8553c516b: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1010;
    *(uint8_t*)0xc201afb8553c5153 = t1010;

    // 0xc201afb8553c516d: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1011;
    *(uint8_t*)0xc201afb8553c5153 = t1011;

    // 0xc201afb8553c516f: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1012;
    *(uint8_t*)0xc201afb8553c5153 = t1012;

    // 0xc201afb8553c5171: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1013;
    *(uint8_t*)0xc201afb8553c5153 = t1013;

    // 0xc201afb8553c5173: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1014;
    *(uint8_t*)0xc201afb8553c5153 = t1014;

    // 0xc201afb8553c5175: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1015;
    *(uint8_t*)0xc201afb8553c5153 = t1015;

    // 0xc201afb8553c5177: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1016;
    *(uint8_t*)0xc201afb8553c5153 = t1016;

    // 0xc201afb8553c5179: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1017;
    *(uint8_t*)0xc201afb8553c5153 = t1017;

    // 0xc201afb8553c517b: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1018;
    *(uint8_t*)0xc201afb8553c5153 = t1018;

    // 0xc201afb8553c517d: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1019;
    *(uint8_t*)0xc201afb8553c5153 = t1019;

    // 0xc201afb8553c517f: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1020;
    *(uint8_t*)0xc201afb8553c5153 = t1020;

    // 0xc201afb8553c5181: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1021;
    *(uint8_t*)0xc201afb8553c5153 = t1021;

    // 0xc201afb8553c5183: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1022;
    *(uint8_t*)0xc201afb8553c5153 = t1022;

    // 0xc201afb8553c5185: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1023;
    *(uint8_t*)0xc201afb8553c5153 = t1023;

    // 0xc201afb8553c5187: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1024;
    *(uint8_t*)0xc201afb8553c5153 = t1024;

    // 0xc201afb8553c5189: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1025;
    *(uint8_t*)0xc201afb8553c5153 = t1025;

    // 0xc201afb8553c518b: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1026;
    *(uint8_t*)0xc201afb8553c5153 = t1026;

    // 0xc201afb8553c518d: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1027;
    *(uint8_t*)0xc201afb8553c5153 = t1027;

    // 0xc201afb8553c518f: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1028;
    *(uint8_t*)0xc201afb8553c5153 = t1028;

    // 0xc201afb8553c5191: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1029;
    *(uint8_t*)0xc201afb8553c5153 = t1029;

    // 0xc201afb8553c5193: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1030;
    *(uint8_t*)0xc201afb8553c5153 = t1030;

    // 0xc201afb8553c5195: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1031;
    *(uint8_t*)0xc201afb8553c5153 = t1031;

    // 0xc201afb8553c5197: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1032;
    *(uint8_t*)0xc201afb8553c5153 = t1032;

    // 0xc201afb8553c5199: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1033;
    *(uint8_t*)0xc201afb8553c5153 = t1033;

    // 0xc201afb8553c519b: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1034;
    *(uint8_t*)0xc201afb8553c5153 = t1034;

    // 0xc201afb8553c519d: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1035;
    *(uint8_t*)0xc201afb8553c5153 = t1035;

    // 0xc201afb8553c519f: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1036;
    *(uint8_t*)0xc201afb8553c5153 = t1036;

    // 0xc201afb8553c51a1: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1037;
    *(uint8_t*)0xc201afb8553c5153 = t1037;

    // 0xc201afb8553c51a3: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1038;
    *(uint8_t*)0xc201afb8553c5153 = t1038;

    // 0xc201afb8553c51a5: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1039;
    *(uint8_t*)0xc201afb8553c5153 = t1039;

    // 0xc201afb8553c51a7: add byte ptr [rax], al
    *(uint8_t*)0xc201afb8553c5153 = t1040;
    *(uint8_t*)0xc201afb8553c5153 = t1040;
```
