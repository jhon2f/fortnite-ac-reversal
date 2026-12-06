# Devirtualized pseudocode — chain bdll_1803e701e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e701e` |
| seed | `0xecbf6e711631179b` |
| insns_emulated | `4000` |
| expected_insns | `6338` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x558fb31bcbbf63f6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3155 |
| raw mem_writes | 3944 |
| stmts after lifting | 6255 |
| constant-only writes before fold | 3955 |
| constant-only writes after fold  | 3955 |
| byte-stores coalesced | 311 |
| stmts killed by DCE | 2944 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.81 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfc87ae51f4b4cf9a
   rdx = 0xf71fc8afcf260000
   r12 = 0x96047b8fe457e793
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x558fb31bcbbf63f8
```

## CSE common sub-expressions

```
    t1 = (0x28 + v2792)
    t2 = (v2792 >> 0x23)
    t3 = (v2814 & v2805)
    t4 = zext<?>(v2831)
    t5 = (v2832 << 0x23)
    t6 = (v2840 | v2816)
    t7 = (v2931 - v2854)
    t8 = (v3078 + v3059)
    t9 = zext<?>(v3406)
   t10 = zext<?>(v3409)
   t11 = zext<?>(v3439)
   t12 = zext<?>(v3442)
   t13 = zext<?>(v3450)
   t14 = zext<?>(v3453)
   t15 = zext<?>(v3462)
   t16 = (v3470 >> 0x15)
   t17 = zext<?>(v3479)
   t18 = zext<?>(v3495)
   t19 = concat(0x0, (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3547)
   t21 = zext<?>(v3560)
   t22 = concat(0x0, ((v3577 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3585)
   t24 = (v3594 << 0x15)
   t25 = (v3463 | v3596)
   t26 = (v3610 >> 0x2a)
   t27 = zext<?>(v3619)
   t28 = zext<?>(v3637)
   t29 = concat(0x0, (((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v3710 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3714)
   t32 = zext<?>(v3717)
   t33 = zext<?>(v3725)
   t34 = zext<?>(v3733)
   t35 = zext<?>(v3752)
   t36 = concat(0x0, ((v3772 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3776)
   t38 = zext<?>(v3784)
   t39 = zext<?>(v3793)
   t40 = (v3785 << 0x2a)
   t41 = (v3603 & v3808)
   t42 = (v3810 | v3801)
   t43 = (v3824 >> 0x3f)
   t44 = zext<?>(v3853)
   t45 = concat(0x0, (((~(v3876) & ~(v3880)) == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0) | (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0))))
   t48 = concat(0x0, ((v3903 == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, (((v3903 == 1) ? 0x1 : 0x0) & ((((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0) | (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0)))))
   t50 = concat(0x0, ((((v3903 == 1) ? 0x1 : 0x0) & ((((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0) | (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0)))) | (((~(v3876) & ~(v3880)) == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, (((((v3903 == 1) ? 0x1 : 0x0) & ((((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0) | (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0)))) | (((~(v3876) & ~(v3880)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3837)))
   t52 = concat(0x0, ((v3933 == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, (((v3577 == 1) ? 0x1 : 0x0) & ((v3933 == 1) ? 0x1 : 0x0)))
   t54 = concat(0x0, ((((v3577 == 1) ? 0x1 : 0x0) & ((v3933 == 1) ? 0x1 : 0x0)) ^ (((((v3903 == 1) ? 0x1 : 0x0) & ((((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0) | (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0)))) | (((~(v3876) & ~(v3880)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3837))))
   t55 = zext<?>(v3952)
   t56 = (v3953 << 0x3f)
   t57 = ((extract<0:0>((v3817 >> 0x3f)) == 0) ? v3817 : (v3817 & (v3817 - 0x8000000000000000)))
   t58 = (v3963 - v3965)
   t59 = (v3967 + v3955)
   t60 = -(v4109)
   t61 = zext<?>(v4155)
   t62 = zext<?>(v4160)
   t63 = zext<?>(v4178)
   t64 = (v4179 << 0x15)
   t65 = (v4161 | v4189)
   t66 = zext<?>(v4203)
   t67 = zext<?>(v4221)
   t68 = (v4222 << 0x2a)
   t69 = (v4196 & v4239)
   t70 = (v4241 | v4232)
   t71 = zext<?>(v4255)
   t72 = concat(extract<63:8>(v4232), (((~(v4265) & ~(v4269)) == 1) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v4232), ((((~(v4265) & ~(v4269)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3837)))
   t74 = zext<?>(v4281)
   t75 = (v4282 << 0x3f)
   t76 = ((extract<0:0>((v4248 >> 0x3f)) == 0) ? v4248 : (v4248 & (v4248 - 0x8000000000000000)))
   t77 = (v4292 - v4294)
   t78 = (v4296 + v4284)
   t79 = zext<?>(v4871)
   t80 = zext<?>(v4874)
   t81 = (v4882 >> 0x1f)
   t82 = concat(0x0, ((v4902 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4910)
   t84 = (v4919 << 0x1f)
   t85 = (v4875 | v4921)
   t86 = (v4935 >> 0x3e)
   t87 = concat(extract<63:8>(v4911), ((v4949 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((v4902 == 1) ? 0x1 : 0x0) & ((v4949 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, ((((v4902 == 1) ? 0x1 : 0x0) & ((v4949 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4937)))
   t90 = (v4968 & v4928)
   t91 = zext<?>(v4978)
   t92 = (v4979 << 0x3e)
   t93 = (v4970 | v4981)
   t94 = (v5006 + v4988)
   t95 = (v4884 + zext<?>(v5010))
   t96 = zext<?>(v5246)
   t97 = zext<?>(v5257)
   t98 = zext<?>(v5275)
   t99 = (v5276 << 0x15)
  t100 = (v5258 | v5286)
  t101 = zext<?>(v5300)
  t102 = zext<?>(v5320)
  t103 = (v5321 << 0x2a)
  t104 = (v5293 & v5338)
  t105 = (v5340 | v5331)
  t106 = zext<?>(v5354)
  t107 = concat(extract<63:8>(v5513), (((~(v5364) & ~(v5368)) == 1) ? 0x1 : 0x0))
  t108 = ((extract<0:0>((v5347 >> 0x3f)) == 0) ? v5347 : (v5347 & (v5347 - 0x8000000000000000)))
  t109 = (v5522 - v5230)
  t110 = concat(extract<63:8>(v5513), ((((~(v5364) & ~(v5368)) == 1) ? 0x1 : 0x0) ^ v3864))
  t111 = zext<?>(v5540)
  t112 = (v5541 << 0x3f)
  t113 = (v5524 + v5543)
  t114 = (v5570 - v5242)
  t115 = (v5572 + v5582)
  t116 = (v5609 + v5601)
  t117 = (v6162 ^ v6164)
  t118 = (v6166 * v6164)
  t119 = (v6177 >> 0x3c)
  t120 = (v6186 >> 0x26)
  t121 = zext<?>(v6199)
  t122 = (v6192 >> (zext<64>(extract<7:0>(v6179)) & 0x3f))
  t123 = (v6202 ^ v6173)
  t124 = (v6209 * v6164)
  t125 = (v6220 ^ v6224)
  t126 = (v6226 * v6224)
  t127 = (v6237 >> 0x3c)
  t128 = (v6246 >> 0x26)
  t129 = zext<?>(v6257)
  t130 = (v6250 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t131 = (v6260 ^ v6233)
  t132 = (v6267 * v6224)
  t133 = (v6216 ^ v6274)
  t134 = concat(0xdc446343bb27f9, ((v6317 == 0) ? 0x1 : 0x0))
  t135 = (v6325 ^ v6329)
  t136 = (v6331 * v6329)
  t137 = (v6342 >> 0x3c)
  t138 = (v6351 >> 0x26)
  t139 = zext<?>(v6362)
  t140 = (v6355 >> (zext<64>(extract<7:0>(v6344)) & 0x3f))
  t141 = (v6365 ^ v6338)
  t142 = (v6372 * v6329)
  t143 = (v6379 ^ v6274)
  t144 = concat(extract<63:8>(v6222), ((v6398 == 0) ? 0x1 : 0x0))
  t145 = (v6406 ^ v6408)
  t146 = (v6410 * v6408)
  t147 = (v6421 >> 0x3c)
  t148 = (v6430 >> 0x26)
  t149 = zext<?>(v6441)
  t150 = (v6434 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t151 = (v6444 ^ v6417)
  t152 = (v6451 * v6408)
  t153 = (v6458 ^ v6274)
  t154 = zext<?>(v6469)
  t155 = concat(extract<63:8>(v6470), (((v6398 == 0) ? 0x1 : 0x0) | ((v6317 == 0) ? 0x1 : 0x0)))
  t156 = concat(0xdc446343bb27f9, ((v6487 == 0) ? 0x1 : 0x0))
  t157 = concat(extract<63:8>(v6470), ((((v6398 == 0) ? 0x1 : 0x0) | ((v6317 == 0) ? 0x1 : 0x0)) | ((v6487 == 0) ? 0x1 : 0x0)))
  t158 = zext<?>(v6565)
  t159 = (v7923 - v7916)
  t160 = (v7933 + v7925)
  t161 = (v8016 + v8010)
  t162 = zext<?>(v8062)
  t163 = zext<?>(v8073)
  t164 = concat(0x0, ((v8090 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v8100)
  t166 = (v8109 << 0x15)
  t167 = (v8074 | v8111)
  t168 = concat(0x0, ((v8137 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v8141)
  t170 = zext<?>(v8149)
  t171 = (v8118 & v8158)
  t172 = zext<?>(v8167)
  t173 = (v8150 << 0x2a)
  t174 = (v8160 | v8175)
  t175 = concat(extract<63:8>(v8175), ((v8194 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v8090 == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((v8090 == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)) ^ v3864))
  t178 = zext<?>(v8213)
  t179 = (v8214 << 0x3f)
  t180 = ((extract<0:0>((v8182 >> 0x3f)) == 0) ? v8182 : (v8182 & (v8182 - 0x8000000000000000)))
  t181 = (v8224 - v8226)
  t182 = (v8228 + v8216)
  t183 = (v8279 - v8269)
  t184 = (v8255 + v8281)
  t185 = (v8311 - v8269)
  t186 = (v8422 - v8424)
  t187 = (v8440 - v8447)
  t188 = (v8463 + v8455)
  t189 = (v8503 - v8447)
  t190 = (v8534 + v8526)
  t191 = (v8687 + v5694)
  t192 = (v8726 * v8277)
  t193 = (v8745 * v8743)
  t194 = (v8747 + v8728)
  t195 = (v8739 * v8724)
  t196 = (v8763 * v8277)
  t197 = (v8765 + v4988)
  t198 = (v8769 + v8759)
  t199 = (v8743 * v8277)
  t200 = (v8785 + v8759)
  t201 = concat(0x0, ((v6487 == 0) ? 0x1 : 0x0))
  t202 = concat(0x0, (((v6487 == 0) ? 0x1 : 0x0) | ((v6398 == 0) ? 0x1 : 0x0)))
  t203 = concat(0x0, ((((v6487 == 0) ? 0x1 : 0x0) | ((v6398 == 0) ? 0x1 : 0x0)) | ((v6317 == 0) ? 0x1 : 0x0)))
  t204 = zext<?>(v9134)
  t205 = (v2792 + zext<?>(v9314))
  t206 = (v9320 + zext<?>(v9369))
  t207 = zext<?>(v10123)
  t208 = (v10129 + zext<?>(v10176))
  t209 = -(v12763)
  t210 = zext<?>(v13316)
  t211 = zext<?>(v13319)
  t212 = zext<?>(v13334)
  t213 = zext<?>(v13337)
  t214 = (v13345 >> 0x15)
  t215 = zext<?>(v13356)
  t216 = zext<?>(v13370)
  t217 = concat(0x0, ((v13396 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v13404)
  t219 = (v13413 << 0x15)
  t220 = (v13415 | v13338)
  t221 = (v13429 >> 0x2a)
  t222 = zext<?>(v13440)
  t223 = zext<?>(v13454)
  t224 = concat(0x0, ((v13481 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v13485)
  t226 = zext<?>(v13493)
  t227 = zext<?>(v13504)
  t228 = (v13494 << 0x2a)
  t229 = (v13422 & v13519)
  t230 = (v13521 | v13512)
  t231 = (v13535 >> 0x3f)
  t232 = concat(extract<63:8>(v13512), ((v13560 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((v13396 == 1) ? 0x1 : 0x0) & ((v13560 == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, ((((v13396 == 1) ? 0x1 : 0x0) & ((v13560 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v13537)))
  t235 = zext<?>(v13579)
  t236 = (v13580 << 0x3f)
  t237 = ((extract<0:0>((v13528 >> 0x3f)) == 0) ? v13528 : (v13528 & (v13528 - 0x8000000000000000)))
  t238 = (v13590 | v13582)
  t239 = (v13599 - v13592)
  t240 = zext<?>(v15819)
  t241 = zext<?>(v15824)
  t242 = zext<?>(v15842)
  t243 = (v15843 << 0x15)
  t244 = (v15853 | v15825)
  t245 = zext<?>(v15867)
  t246 = zext<?>(v15887)
  t247 = (v15888 << 0x2a)
  t248 = (v15860 & v15905)
  t249 = (v15907 | v15898)
  t250 = zext<?>(v15921)
  t251 = concat(extract<63:8>(v15922), (((~(v15931) & ~(v15935)) == 1) ? 0x1 : 0x0))
  t252 = concat(extract<63:8>(v15922), ((((~(v15931) & ~(v15935)) == 1) ? 0x1 : 0x0) ^ v13552))
  t253 = zext<?>(v15947)
  t254 = (v15948 << 0x3f)
  t255 = ((extract<0:0>((v15914 >> 0x3f)) == 0) ? v15914 : (v15914 & (v15914 - 0x8000000000000000)))
  t256 = (v15958 | v15950)
  t257 = (v15969 - v15960)
  t258 = (v15979 + v15960)
  t259 = (v15993 - v15983)
  t260 = (v16231 - v15983)
  t261 = (v16279 - v15983)
  t262 = (v16281 + v16272)
  t263 = (v16319 + v16311)
  t264 = (v18503 - v18373)
  t265 = (v18550 - v18552)
  t266 = (v18594 - v18586)
  t267 = (v18635 - v18586)
  t268 = (v18637 + v18628)
  t269 = (v18677 + v18675)
  t270 = (v18754 - v18756)
  t271 = (v18772 - v18779)
  t272 = (v18797 + v18787)
  t273 = (v18833 - v18795)
  t274 = (v18864 + v18856)
  t275 = (v20324 * v20496)
  t276 = (v20502 >> 0x20)
  t277 = (v20511 >> 0x3c)
  t278 = (v20504 >> (zext<64>(extract<7:0>(v20513)) & 0x3f))
  t279 = (v20520 ^ v20498)
  t280 = (v20527 * v20496)
  t281 = (v20534 ^ v20492)
  t282 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t283 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
  t284 = (v20547 - v20545)
  t285 = zext<?>(v20559)
  t286 = concat(extract<63:8>(v20560), (extract<7:0>(v20559) ^ 0x51))
  t287 = zext<?>(v20571)
  t288 = (v20551 >>a (zext<64>((extract<7:0>(v20559) ^ 0x51)) & 0x3f))
  t289 = -(v20545)
  t290 = (v20589 * v20538)
  t291 = (v20595 ^ v20591)
  t292 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t293 = (v20604 - v20545)
  t294 = zext<?>(v20614)
  t295 = (v20606 >>a (zext<64>((extract<7:0>(v20559) ^ 0x51)) & 0x3f))
  t296 = zext<?>(v20626)
  t297 = (v20624 >> (zext<64>(extract<7:0>(v20597)) & 0x3f))
  t298 = (v20574 + v20597)
  t299 = (v20644 * v20538)
  t300 = (v20650 ^ v20646)
  t301 = (v20659 - v20629)
  t302 = (v20629 + v20617)
  t303 = (((v20679 | v20683) == 1) ? v20636 : v20669)
  t304 = (((~(v20689) & ~(v20693)) == 1) ? v20652 : v20685)
  t305 = zext<?>(v20701)
  t306 = (v20699 << (zext<64>((extract<7:0>(v20559) ^ 0x51)) & 0x3f))
  t307 = (v20711 * v20538)
  t308 = (v20717 ^ v20492)
  t309 = (v20730 ^ v20713)
  t310 = (v20744 * v20538)
  t311 = (v20750 - v20746)
  t312 = extract<63:56>(v2059)
  t313 = extract<55:48>(v2059)
  t314 = extract<47:40>(v2059)
  t315 = extract<39:32>(v2059)
  t316 = extract<31:24>(v2059)
  t317 = extract<23:16>(v2059)
  t318 = extract<15:8>(v2059)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2056)
  t327 = extract<55:48>(v2056)
  t328 = extract<47:40>(v2056)
  t329 = extract<39:32>(v2056)
  t330 = extract<31:24>(v2056)
  t331 = extract<23:16>(v2056)
  t332 = extract<15:8>(v2056)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2049)
  t341 = extract<55:48>(v2049)
  t342 = extract<47:40>(v2049)
  t343 = extract<39:32>(v2049)
  t344 = extract<31:24>(v2049)
  t345 = extract<23:16>(v2049)
  t346 = extract<15:8>(v2049)
  t347 = extract<63:56>(v2055)
  t348 = extract<55:48>(v2055)
  t349 = extract<47:40>(v2055)
  t350 = extract<39:32>(v2055)
  t351 = extract<31:24>(v2055)
  t352 = extract<23:16>(v2055)
  t353 = extract<15:8>(v2055)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2247)
  t369 = extract<55:48>(v2247)
  t370 = extract<47:40>(v2247)
  t371 = extract<39:32>(v2247)
  t372 = extract<31:24>(v2247)
  t373 = extract<23:16>(v2247)
  t374 = extract<15:8>(v2247)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2792)
  t397 = extract<55:48>(v2792)
  t398 = extract<47:40>(v2792)
  t399 = extract<39:32>(v2792)
  t400 = extract<31:24>(v2792)
  t401 = extract<23:16>(v2792)
  t402 = extract<15:8>(v2792)
  t403 = (v2816 - 0x28)
  t404 = (extract<31:0>(v2807) + zext<?>(v2825))
  t405 = extract<63:56>(v2847)
  t406 = extract<55:48>(v2847)
  t407 = extract<47:40>(v2847)
  t408 = extract<39:32>(v2847)
  t409 = extract<31:24>(v2847)
  t410 = extract<23:16>(v2847)
  t411 = extract<15:8>(v2847)
  t412 = extract<63:56>(v3080)
  t413 = extract<55:48>(v3080)
  t414 = extract<47:40>(v3080)
  t415 = extract<39:32>(v3080)
  t416 = extract<31:24>(v3080)
  t417 = extract<23:16>(v3080)
  t418 = extract<15:8>(v3080)
  t419 = extract<31:0>(v3402)
  t420 = (v3406 & 0x1fffff)
  t421 = extract<31:24>(v3409)
  t422 = extract<23:16>(v3409)
  t423 = extract<15:8>(v3409)
  t424 = (v3439 & 0x1fffff)
  t425 = (v3450 + 0x78)
  t426 = (v3453 & 0x1fffff)
  t427 = extract<31:0>(v3472)
  t428 = extract<63:56>(v3472)
  t429 = extract<55:48>(v3472)
  t430 = extract<47:40>(v3472)
  t431 = extract<39:32>(v3472)
  t432 = extract<31:24>(v3472)
  t433 = extract<23:16>(v3472)
  t434 = extract<15:8>(v3472)
  t435 = (v3479 & 0x1fffff)
  t436 = extract<31:24>(v3495)
  t437 = extract<23:16>(v3495)
  t438 = extract<15:8>(v3495)
  t439 = -(v3442)
  t440 = extract<31:0>((v3545 + v3482))
  t441 = (v3547 & 0x1fffff)
  t442 = (v3462 - 0x78)
  t443 = (v3547 + extract<31:0>(v3583))
  t444 = extract<31:0>(v3612)
  t445 = extract<63:56>(v3612)
  t446 = extract<55:48>(v3612)
  t447 = extract<47:40>(v3612)
  t448 = extract<39:32>(v3612)
  t449 = extract<31:24>(v3612)
  t450 = extract<23:16>(v3612)
  t451 = extract<15:8>(v3612)
  t452 = (v3619 & 0x1fffff)
  t453 = extract<31:24>(v3637)
  t454 = extract<23:16>(v3637)
  t455 = extract<15:8>(v3637)
  t456 = -(v3560)
  t457 = extract<31:0>(v3712)
  t458 = (v3714 & extract<31:0>(v3545))
  t459 = (v3717 | extract<31:0>(v3696))
  t460 = (v3725 + extract<31:0>(v3622))
  t461 = (v3733 & 0x1fffff)
  t462 = (v3585 & 0x1fffff)
  t463 = (extract<31:0>(v3774) & extract<31:0>(v3583))
  t464 = (v3776 + v3733)
  t465 = (v3585 | v3784)
  t466 = extract<63:56>(v3402)
  t467 = extract<55:48>(v3402)
  t468 = extract<47:40>(v3402)
  t469 = extract<39:32>(v3402)
  t470 = extract<31:24>(v3402)
  t471 = extract<23:16>(v3402)
  t472 = extract<15:8>(v3402)
  t473 = extract<31:0>(v3837)
  t474 = extract<63:56>(v3837)
  t475 = extract<55:48>(v3837)
  t476 = extract<47:40>(v3837)
  t477 = extract<39:32>(v3837)
  t478 = extract<31:24>(v3837)
  t479 = extract<23:16>(v3837)
  t480 = extract<15:8>(v3837)
  t481 = -(v3752)
  t482 = (v3793 & 0x1fffff)
  t483 = ((((v3577 == 1) ? 0x1 : 0x0) & ((v3933 == 1) ? 0x1 : 0x0)) ^ (((((v3903 == 1) ? 0x1 : 0x0) & ((((~(v3690) & ~(v3694)) == 1) ? 0x1 : 0x0) | (((v3710 == 1) ? 0x1 : 0x0) & (((~(v3539) & ~(v3543)) == 1) ? 0x1 : 0x0)))) | (((~(v3876) & ~(v3880)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3837)))
  t484 = zext<?>(v3951)
  t485 = extract<63:56>(v4109)
  t486 = extract<55:48>(v4109)
  t487 = extract<47:40>(v4109)
  t488 = extract<39:32>(v4109)
  t489 = extract<31:24>(v4109)
  t490 = extract<23:16>(v4109)
  t491 = extract<15:8>(v4109)
  t492 = extract<63:56>(v4136)
  t493 = extract<55:48>(v4136)
  t494 = extract<47:40>(v4136)
  t495 = extract<39:32>(v4136)
  t496 = extract<31:24>(v4136)
  t497 = extract<23:16>(v4136)
  t498 = extract<15:8>(v4136)
  t499 = extract<31:0>((0x78 + v3402))
  t500 = (v4155 & 0x1fffff)
  t501 = (v4160 - v3409)
  t502 = (extract<31:0>(v4176) + zext<?>(v4170))
  t503 = (v4178 & 0x1fffff)
  t504 = (v4203 - v3495)
  t505 = (extract<31:0>(v4219) + zext<?>(v4213))
  t506 = (v4221 & 0x1fffff)
  t507 = (v3637 - v4255)
  t508 = ((((~(v4265) & ~(v4269)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3837))
  t509 = zext<?>(v4280)
  t510 = extract<31:0>((0x10 + v4869))
  t511 = (v4871 & 0x7fffffff)
  t512 = (v4874 - 0x10)
  t513 = (extract<31:0>(v4886) + extract<31:0>(v4908))
  t514 = (v4910 & 0x7fffffff)
  t515 = ((((v4902 == 1) ? 0x1 : 0x0) & ((v4949 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4937))
  t516 = zext<?>(v4977)
  t517 = extract<63:56>(v4988)
  t518 = extract<55:48>(v4988)
  t519 = extract<47:40>(v4988)
  t520 = extract<39:32>(v4988)
  t521 = extract<31:24>(v4988)
  t522 = extract<23:16>(v4988)
  t523 = extract<15:8>(v4988)
  t524 = (extract<31:0>(v5244) + 0x88)
  t525 = (v5246 & 0x1fffff)
  t526 = (v5257 - v3409)
  t527 = (extract<31:0>(v5273) + zext<?>(v5267))
  t528 = (v5275 & 0x1fffff)
  t529 = (v5300 - v3495)
  t530 = (extract<31:0>(v5318) + zext<?>(v5312))
  t531 = (v5320 & 0x1fffff)
  t532 = (v3637 - v5354)
  t533 = extract<63:56>(v5383)
  t534 = extract<55:48>(v5383)
  t535 = extract<47:40>(v5383)
  t536 = extract<39:32>(v5383)
  t537 = extract<31:24>(v5383)
  t538 = extract<23:16>(v5383)
  t539 = extract<15:8>(v5383)
  t540 = extract<63:56>(v5396)
  t541 = extract<55:48>(v5396)
  t542 = extract<47:40>(v5396)
  t543 = extract<39:32>(v5396)
  t544 = extract<31:24>(v5396)
  t545 = extract<23:16>(v5396)
  t546 = extract<15:8>(v5396)
  t547 = extract<63:56>(v5422)
  t548 = extract<55:48>(v5422)
  t549 = extract<47:40>(v5422)
  t550 = extract<39:32>(v5422)
  t551 = extract<31:24>(v5422)
  t552 = extract<23:16>(v5422)
  t553 = extract<15:8>(v5422)
  t554 = extract<63:56>(v5435)
  t555 = extract<55:48>(v5435)
  t556 = extract<47:40>(v5435)
  t557 = extract<39:32>(v5435)
  t558 = extract<31:24>(v5435)
  t559 = extract<23:16>(v5435)
  t560 = extract<15:8>(v5435)
  t561 = extract<63:56>(v5448)
  t562 = extract<55:48>(v5448)
  t563 = extract<47:40>(v5448)
  t564 = extract<39:32>(v5448)
  t565 = extract<31:24>(v5448)
  t566 = extract<23:16>(v5448)
  t567 = extract<15:8>(v5448)
  t568 = ((((~(v5364) & ~(v5368)) == 1) ? 0x1 : 0x0) ^ v3864)
  t569 = zext<?>(v5539)
  t570 = extract<31:0>(v6179)
  t571 = extract<31:0>(v6239)
  t572 = (v6302 - v6309)
  t573 = ((v6317 == 0) ? 0x1 : 0x0)
  t574 = extract<31:0>(v6344)
  t575 = (v6383 - v6390)
  t576 = ((v6398 == 0) ? 0x1 : 0x0)
  t577 = extract<31:0>(v6423)
  t578 = extract<31:0>(v6400)
  t579 = (v6462 - v6479)
  t580 = ((v6487 == 0) ? 0x1 : 0x0)
  t581 = ((((v6398 == 0) ? 0x1 : 0x0) | ((v6317 == 0) ? 0x1 : 0x0)) | ((v6487 == 0) ? 0x1 : 0x0))
  t582 = zext<?>(v6564)
  t583 = extract<63:56>(v7173)
  t584 = extract<55:48>(v7173)
  t585 = extract<47:40>(v7173)
  t586 = extract<39:32>(v7173)
  t587 = extract<31:24>(v7173)
  t588 = extract<23:16>(v7173)
  t589 = extract<15:8>(v7173)
  t590 = extract<63:56>(v8024)
  t591 = extract<55:48>(v8024)
  t592 = extract<47:40>(v8024)
  t593 = extract<39:32>(v8024)
  t594 = extract<31:24>(v8024)
  t595 = extract<23:16>(v8024)
  t596 = extract<15:8>(v8024)
  t597 = (extract<31:0>(v8060) + 0x90)
  t598 = (v8062 & 0x1fffff)
  t599 = (v8073 - 0x90)
  t600 = (extract<31:0>(v8098) + extract<31:0>(v8096))
  t601 = (v8100 & 0x1fffff)
  t602 = (extract<31:0>(v8139) & extract<31:0>(v8096))
  t603 = (v8141 + extract<31:0>(v3612))
  t604 = (v8100 | v8149)
  t605 = (v8167 & 0x1fffff)
  t606 = ((((v8090 == 1) ? 0x1 : 0x0) & ((v8194 == 1) ? 0x1 : 0x0)) ^ v3864)
  t607 = zext<?>(v8212)
  t608 = extract<63:56>(v8403)
  t609 = extract<55:48>(v8403)
  t610 = extract<47:40>(v8403)
  t611 = extract<39:32>(v8403)
  t612 = extract<31:24>(v8403)
  t613 = extract<23:16>(v8403)
  t614 = extract<15:8>(v8403)
  t615 = extract<63:56>(v8592)
  t616 = extract<55:48>(v8592)
  t617 = extract<47:40>(v8592)
  t618 = extract<39:32>(v8592)
  t619 = extract<31:24>(v8592)
  t620 = extract<23:16>(v8592)
  t621 = extract<15:8>(v8592)
  t622 = extract<63:56>(v8691)
  t623 = extract<55:48>(v8691)
  t624 = extract<47:40>(v8691)
  t625 = extract<39:32>(v8691)
  t626 = extract<31:24>(v8691)
  t627 = extract<23:16>(v8691)
  t628 = extract<15:8>(v8691)
  t629 = ((((v6487 == 0) ? 0x1 : 0x0) | ((v6398 == 0) ? 0x1 : 0x0)) | ((v6317 == 0) ? 0x1 : 0x0))
  t630 = zext<?>(v9133)
  t631 = extract<63:56>(v8821)
  t632 = extract<55:48>(v8821)
  t633 = extract<47:40>(v8821)
  t634 = extract<39:32>(v8821)
  t635 = extract<31:24>(v8821)
  t636 = extract<23:16>(v8821)
  t637 = extract<15:8>(v8821)
  t638 = extract<63:56>(v10700)
  t639 = extract<55:48>(v10700)
  t640 = extract<47:40>(v10700)
  t641 = extract<39:32>(v10700)
  t642 = extract<31:24>(v10700)
  t643 = extract<23:16>(v10700)
  t644 = extract<15:8>(v10700)
  t645 = extract<63:56>(v12015)
  t646 = extract<55:48>(v12015)
  t647 = extract<47:40>(v12015)
  t648 = extract<39:32>(v12015)
  t649 = extract<31:24>(v12015)
  t650 = extract<23:16>(v12015)
  t651 = extract<15:8>(v12015)
  t652 = extract<63:56>(v12041)
  t653 = extract<55:48>(v12041)
  t654 = extract<47:40>(v12041)
  t655 = extract<39:32>(v12041)
  t656 = extract<31:24>(v12041)
  t657 = extract<23:16>(v12041)
  t658 = extract<15:8>(v12041)
  t659 = extract<63:56>(v12054)
  t660 = extract<55:48>(v12054)
  t661 = extract<47:40>(v12054)
  t662 = extract<39:32>(v12054)
  t663 = extract<31:24>(v12054)
  t664 = extract<23:16>(v12054)
  t665 = extract<15:8>(v12054)
  t666 = extract<63:56>(v12067)
  t667 = extract<55:48>(v12067)
  t668 = extract<47:40>(v12067)
  t669 = extract<39:32>(v12067)
  t670 = extract<31:24>(v12067)
  t671 = extract<23:16>(v12067)
  t672 = extract<15:8>(v12067)
  t673 = extract<63:56>(v12080)
  t674 = extract<55:48>(v12080)
  t675 = extract<47:40>(v12080)
  t676 = extract<39:32>(v12080)
  t677 = extract<31:24>(v12080)
  t678 = extract<23:16>(v12080)
  t679 = extract<15:8>(v12080)
  t680 = extract<63:56>(v12106)
  t681 = extract<55:48>(v12106)
  t682 = extract<47:40>(v12106)
  t683 = extract<39:32>(v12106)
  t684 = extract<31:24>(v12106)
  t685 = extract<23:16>(v12106)
  t686 = extract<15:8>(v12106)
  t687 = extract<63:56>(v12132)
  t688 = extract<55:48>(v12132)
  t689 = extract<47:40>(v12132)
  t690 = extract<39:32>(v12132)
  t691 = extract<31:24>(v12132)
  t692 = extract<23:16>(v12132)
  t693 = extract<15:8>(v12132)
  t694 = extract<63:56>(v12184)
  t695 = extract<55:48>(v12184)
  t696 = extract<47:40>(v12184)
  t697 = extract<39:32>(v12184)
  t698 = extract<31:24>(v12184)
  t699 = extract<23:16>(v12184)
  t700 = extract<15:8>(v12184)
  t701 = extract<63:56>(v12777)
  t702 = extract<55:48>(v12777)
  t703 = extract<47:40>(v12777)
  t704 = extract<39:32>(v12777)
  t705 = extract<31:24>(v12777)
  t706 = extract<23:16>(v12777)
  t707 = extract<15:8>(v12777)
  t708 = extract<31:0>(v13314)
  t709 = (v13316 & 0x1fffff)
  t710 = extract<31:24>(v13319)
  t711 = extract<23:16>(v13319)
  t712 = extract<15:8>(v13319)
  t713 = extract<31:0>((0x30 + v13314))
  t714 = (v13334 & 0x1fffff)
  t715 = extract<31:0>(v13349)
  t716 = extract<63:56>(v13349)
  t717 = extract<55:48>(v13349)
  t718 = extract<47:40>(v13349)
  t719 = extract<39:32>(v13349)
  t720 = extract<31:24>(v13349)
  t721 = extract<23:16>(v13349)
  t722 = extract<15:8>(v13349)
  t723 = (v13356 & 0x1fffff)
  t724 = extract<31:24>(v13370)
  t725 = extract<23:16>(v13370)
  t726 = extract<15:8>(v13370)
  t727 = extract<7:0>(v13370)
  t728 = (v13337 - 0x30)
  t729 = (extract<31:0>(v13349) + extract<31:0>(v13402))
  t730 = extract<31:0>(v13433)
  t731 = extract<63:56>(v13433)
  t732 = extract<55:48>(v13433)
  t733 = extract<47:40>(v13433)
  t734 = extract<39:32>(v13433)
  t735 = extract<31:24>(v13433)
  t736 = extract<23:16>(v13433)
  t737 = extract<15:8>(v13433)
  t738 = (v13440 & 0x1fffff)
  t739 = extract<31:24>(v13454)
  t740 = extract<23:16>(v13454)
  t741 = extract<15:8>(v13454)
  t742 = extract<7:0>(v13454)
  t743 = (v13404 & 0x1fffff)
  t744 = (extract<31:0>(v13483) & extract<31:0>(v13402))
  t745 = (v13485 + extract<31:0>(v13433))
  t746 = (v13493 | v13404)
  t747 = extract<63:56>(v13537)
  t748 = extract<55:48>(v13537)
  t749 = extract<47:40>(v13537)
  t750 = extract<39:32>(v13537)
  t751 = extract<31:24>(v13537)
  t752 = extract<23:16>(v13537)
  t753 = extract<15:8>(v13537)
  t754 = (v13504 & 0x1fffff)
  t755 = ((((v13396 == 1) ? 0x1 : 0x0) & ((v13560 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v13537))
  t756 = zext<?>(v13578)
  t757 = extract<31:0>((0x28 + v15817))
  t758 = (v15819 & 0x1fffff)
  t759 = (v15824 - v13319)
  t760 = (extract<31:0>(v15840) + zext<?>(v15834))
  t761 = (v15842 & 0x1fffff)
  t762 = (v15867 - v13370)
  t763 = (extract<31:0>(v15885) + zext<?>(v15879))
  t764 = (v15887 & 0x1fffff)
  t765 = (v13454 - v15921)
  t766 = ((((~(v15931) & ~(v15935)) == 1) ? 0x1 : 0x0) ^ v13552)
  t767 = zext<?>(v15946)
  t768 = extract<63:56>(v19106)
  t769 = extract<55:48>(v19106)
  t770 = extract<47:40>(v19106)
  t771 = extract<39:32>(v19106)
  t772 = extract<31:24>(v19106)
  t773 = extract<23:16>(v19106)
  t774 = extract<15:8>(v19106)
  t775 = extract<63:56>(v18914)
  t776 = extract<55:48>(v18914)
  t777 = extract<47:40>(v18914)
  t778 = extract<39:32>(v18914)
  t779 = extract<31:24>(v18914)
  t780 = extract<23:16>(v18914)
  t781 = extract<15:8>(v18914)
  t782 = extract<63:56>(v19625)
  t783 = extract<55:48>(v19625)
  t784 = extract<47:40>(v19625)
  t785 = extract<39:32>(v19625)
  t786 = extract<31:24>(v19625)
  t787 = extract<23:16>(v19625)
  t788 = extract<15:8>(v19625)
  t789 = extract<63:56>(v20330)
  t790 = extract<55:48>(v20330)
  t791 = extract<47:40>(v20330)
  t792 = extract<39:32>(v20330)
  t793 = extract<31:24>(v20330)
  t794 = extract<23:16>(v20330)
  t795 = extract<15:8>(v20330)
  t796 = extract<63:56>(v20334)
  t797 = extract<55:48>(v20334)
  t798 = extract<47:40>(v20334)
  t799 = extract<39:32>(v20334)
  t800 = extract<31:24>(v20334)
  t801 = extract<23:16>(v20334)
  t802 = extract<15:8>(v20334)
  t803 = extract<63:56>(v20354)
  t804 = extract<55:48>(v20354)
  t805 = extract<47:40>(v20354)
  t806 = extract<39:32>(v20354)
  t807 = extract<31:24>(v20354)
  t808 = extract<23:16>(v20354)
  t809 = extract<15:8>(v20354)
  t810 = extract<63:56>(v20350)
  t811 = extract<55:48>(v20350)
  t812 = extract<47:40>(v20350)
  t813 = extract<39:32>(v20350)
  t814 = extract<31:24>(v20350)
  t815 = extract<23:16>(v20350)
  t816 = extract<15:8>(v20350)
  t817 = extract<63:56>(v20308)
  t818 = extract<55:48>(v20308)
  t819 = extract<47:40>(v20308)
  t820 = extract<39:32>(v20308)
  t821 = extract<31:24>(v20308)
  t822 = extract<23:16>(v20308)
  t823 = extract<15:8>(v20308)
  t824 = extract<63:56>(v20364)
  t825 = extract<55:48>(v20364)
  t826 = extract<47:40>(v20364)
  t827 = extract<39:32>(v20364)
  t828 = extract<31:24>(v20364)
  t829 = extract<23:16>(v20364)
  t830 = extract<15:8>(v20364)
  t831 = extract<63:56>(v20342)
  t832 = extract<55:48>(v20342)
  t833 = extract<47:40>(v20342)
  t834 = extract<39:32>(v20342)
  t835 = extract<31:24>(v20342)
  t836 = extract<23:16>(v20342)
  t837 = extract<15:8>(v20342)
  t838 = (extract<31:0>(v20538) * 0xffffffc9)
  t839 = extract<31:0>(v20564)
  t840 = extract<31:0>(v20597)
  t841 = (v20669 - v20636)
  t842 = (v20617 - v20661)
  t843 = extract<63:56>(v20492)
  t844 = extract<55:48>(v20492)
  t845 = extract<47:40>(v20492)
  t846 = extract<39:32>(v20492)
  t847 = extract<31:24>(v20492)
  t848 = extract<23:16>(v20492)
  t849 = extract<15:8>(v20492)
  t850 = extract<7:0>(v20746)
  t851 = (0x2 * extract<7:0>(v20746))
  t852 = (0x3 * extract<7:0>(v20746))
  t853 = (0x4 * extract<7:0>(v20746))
  t854 = (0x5 * extract<7:0>(v20746))
  t855 = (0x6 * extract<7:0>(v20746))
  t856 = (0x7 * extract<7:0>(v20746))
  t857 = (0x8 * extract<7:0>(v20746))
  t858 = (0x9 * extract<7:0>(v20746))
  t859 = (0xa * extract<7:0>(v20746))
  t860 = (0xb * extract<7:0>(v20746))
  t861 = (0xc * extract<7:0>(v20746))
  t862 = (0xd * extract<7:0>(v20746))
  t863 = (0xe * extract<7:0>(v20746))
  t864 = (0xf * extract<7:0>(v20746))
  t865 = (0x10 * extract<7:0>(v20746))
  t866 = (0x11 * extract<7:0>(v20746))
  t867 = (0x12 * extract<7:0>(v20746))
  t868 = (0x13 * extract<7:0>(v20746))
  t869 = (0x14 * extract<7:0>(v20746))
  t870 = (0x15 * extract<7:0>(v20746))
  t871 = (0x16 * extract<7:0>(v20746))
  t872 = (0x17 * extract<7:0>(v20746))
  t873 = (0x18 * extract<7:0>(v20746))
  t874 = (0x19 * extract<7:0>(v20746))
  t875 = (0x1a * extract<7:0>(v20746))
  t876 = (0x1b * extract<7:0>(v20746))
  t877 = (0x1c * extract<7:0>(v20746))
  t878 = (0x1d * extract<7:0>(v20746))
  t879 = (0x1e * extract<7:0>(v20746))
  t880 = (0x1f * extract<7:0>(v20746))
  t881 = (0x20 * extract<7:0>(v20746))
  t882 = (0x21 * extract<7:0>(v20746))
  t883 = (0x22 * extract<7:0>(v20746))
  t884 = (0x23 * extract<7:0>(v20746))
  t885 = (0x24 * extract<7:0>(v20746))
  t886 = (0x25 * extract<7:0>(v20746))
  t887 = (0x26 * extract<7:0>(v20746))
  t888 = (0x27 * extract<7:0>(v20746))
  t889 = (0x28 * extract<7:0>(v20746))
  t890 = (0x29 * extract<7:0>(v20746))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815eaa96: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180db7036: mov rbp, rsp
    rbp = v2770;

    // 0x180db7040: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180db704f: lea rax, [rdx + 0x28]
    rax = t1;

    // 0x180db7053: shr rdx, 0x23
    rdx = t2;

    // 0x180db7061: and rcx, rax
    rcx = t3;

    // 0x180db7068: adc edx, 0
    rdx = t4;

    // 0x180db706b: shl rdx, 0x23
    rdx = t5;

    // 0x180db706f: or rdx, rcx
    rdx = t6;

    // 0x180db7072: mov rsi, rdx
    rsi = v2847;

    // 0x180db7079: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x180db70ba: mov rdi, rax
    rdi = v2929;

    // 0x180db70bd: mov r9, rax
    r9 = v2929;

    // 0x180db70c0: sub rdi, rsi
    rdi = t7;

    // 0x180db70ef: mov rdi, rcx
    rdi = v2980;

    // 0x180db7103: mov r8, rax
    r8 = v3003;

    // 0x180db711e: mov rsi, rdx
    rsi = v2867;

    // 0x180db7136: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180db713e: add rax, rcx
    rax = t8;

    // 0x180db7150: add rax, rdi
    rax = v2988;

    // 0x180db716c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180db7174: mov rax, r9
    rax = v2933;

    // 0x180db7177: sub rax, rcx
    rax = v3143;

    // 0x180db717a: mov rdi, rax
    rdi = v3145;

    // 0x180db718f: mov r8, rdx
    r8 = v3172;

    // 0x180db71c8: imul rdi, rax
    rdi = v3153;

    // 0x180db71cc: mov rdx, rax
    rdx = v3240;

    // 0x180db71e4: mov rdi, rcx
    rdi = v3141;

    // 0x180db71f5: mov rsi, rcx
    rsi = v3141;

    // 0x180db71f8: mov r8, rcx
    r8 = v3141;

    // 0x180db7216: or rcx, rax
    rcx = v3294;

    // 0x180db7220: mov rax, r9
    rax = v2933;

    // 0x180db7226: imul rax, rdx
    rax = v3379;

    // 0x180db7231: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x180db723e: mov eax, r15d
    rax = t9;

    // 0x180db7241: and eax, ebx
    rax = t10;

    // 0x180db7259: lea edi, [r11 + r15]
    rdi = t11;

    // 0x180db725d: and edi, ebx
    rdi = t12;

    // 0x180db725f: lea edx, [r11 + r15]
    rdx = t13;

    // 0x180db7263: add edx, 0x78
    rdx = t14;

    // 0x180db7266: and edx, ebx
    rdx = t15;

    // 0x180db7268: mov r8, r15
    r8 = v3402;

    // 0x180db726b: shr r8, 0x15
    r8 = t16;

    // 0x180db726f: mov esi, r8d
    rsi = t17;

    // 0x180db7272: mov r10, r8
    r10 = v3472;

    // 0x180db7279: and esi, ebx
    rsi = t18;

    // 0x180db727e: mov rsi, r11
    rsi = v3426;

    // 0x180db7295: seta r9b
    r9 = t19;

    // 0x180db7299: lea r14d, [r9 + r10]
    r14 = t20;

    // 0x180db729d: add esi, r14d
    rsi = t20;

    // 0x180db72a0: mov edi, esi
    rdi = t20;

    // 0x180db72a2: and edi, ecx
    rdi = t21;

    // 0x180db72a9: setb bl
    rbx = t22;

    // 0x180db72ac: add esi, ebx
    rsi = t23;

    // 0x180db72ae: mov rax, rsi
    rax = v3586;

    // 0x180db72b1: shl rax, 0x15
    rax = t24;

    // 0x180db72b5: or rdx, rax
    rdx = t25;

    // 0x180db72b8: mov rax, r15
    rax = v3402;

    // 0x180db72bb: shr rax, 0x2a
    rax = t26;

    // 0x180db72bf: mov ecx, eax
    rcx = t27;

    // 0x180db72c1: mov r13, rax
    r13 = v3612;

    // 0x180db72cd: and ecx, eax
    rcx = t28;

    // 0x180db72d2: mov rcx, r11
    rcx = v3426;

    // 0x180db72e9: seta r10b
    r10 = t29;

    // 0x180db72f6: sete dil
    rdi = t30;

    // 0x180db72fa: mov r14d, edi
    r14 = t31;

    // 0x180db72fd: and r14d, r9d
    r14 = t32;

    // 0x180db7300: or r14d, r10d
    r14 = t33;

    // 0x180db7303: add r14d, r13d
    r14 = t34;

    // 0x180db7306: add ecx, r14d
    rcx = t34;

    // 0x180db7309: mov r8d, ecx
    r8 = t34;

    // 0x180db730c: and r8d, eax
    r8 = t35;

    // 0x180db7317: sete al
    rax = t36;

    // 0x180db731a: and eax, ebx
    rax = t37;

    // 0x180db731c: add eax, ecx
    rax = t38;

    // 0x180db731e: or esi, eax
    rsi = t39;

    // 0x180db7320: shl rax, 0x2a
    rax = t40;

    // 0x180db732e: and rdx, rcx
    rdx = t41;

    // 0x180db7331: or rdx, rax
    rdx = t42;

    // 0x180db7334: mov r13, r15
    r13 = v3402;

    // 0x180db733e: shr r13, 0x3f
    r13 = t43;

    // 0x180db7342: mov rax, r11
    rax = v3426;

    // 0x180db7349: mov ecx, r13d
    rcx = t44;

    // 0x180db7353: xor ecx, eax
    rcx = t44;

    // 0x180db7358: seta al
    rax = t45;

    // 0x180db735b: and dil, r9b
    rdi = t46;

    // 0x180db735e: or r10b, dil
    r10 = t47;

    // 0x180db7368: sete dil
    rdi = t48;

    // 0x180db736c: and dil, r10b
    rdi = t49;

    // 0x180db736f: or dil, al
    rdi = t50;

    // 0x180db7372: xor dil, cl
    rdi = t51;

    // 0x180db737b: sete al
    rax = t52;

    // 0x180db737e: and bl, al
    rbx = t53;

    // 0x180db7380: xor bl, dil
    rbx = t54;

    // 0x180db7383: movzx eax, bl
    rax = t55;

    // 0x180db7386: shl rax, 0x3f
    rax = t56;

    // 0x180db738a: btr rdx, 0x3f
    rdx = t57;

    // 0x180db7396: sub rdx, rdi
    rdx = t58;

    // 0x180db7399: add rdx, rax
    rdx = t59;

    // 0x180db73a4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3141;

    // 0x180db73c0: mov rax, qword ptr [rbp - 0x20]
    rax = v3316;

    // 0x180db73ce: add rcx, rax
    rcx = v4025;

    // 0x180db73d1: sub rcx, rdx
    rcx = v4033;

    // 0x180db73d4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3204;

    // 0x180db73df: add rcx, rdx
    rcx = v3983;

    // 0x180db73e2: lea rdx, [rcx + rbp]
    rdx = v2782;

    // 0x180db7403: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x180db7407: mov rcx, qword ptr [r14 + 0x78]
    rcx = v2048;

    // 0x180db7412: mov rdx, rsi
    rdx = v3987;

    // 0x180db7415: sub rdx, rcx
    rdx = t60;

    // 0x180db741c: add rdx, rcx
    rdx = v4109;

    // 0x180db7426: lea esi, [r15 + 0x78]
    rsi = t61;

    // 0x180db742f: and esi, edx
    rsi = t62;

    // 0x180db7434: mov rax, qword ptr [rbp - 0x68]
    rax = v3472;

    // 0x180db7438: adc eax, 0
    rax = t63;

    // 0x180db743b: mov ecx, eax
    rcx = t63;

    // 0x180db743d: shl rax, 0x15
    rax = t64;

    // 0x180db7441: or rsi, rax
    rsi = t65;

    // 0x180db7444: and ecx, edx
    rcx = t66;

    // 0x180db7449: mov rax, qword ptr [rbp - 0x70]
    rax = v3612;

    // 0x180db744d: adc eax, 0
    rax = t67;

    // 0x180db7450: mov ecx, eax
    rcx = t67;

    // 0x180db7452: shl rax, 0x2a
    rax = t68;

    // 0x180db7460: and rsi, rdi
    rsi = t69;

    // 0x180db7463: or rsi, rax
    rsi = t70;

    // 0x180db7466: and ecx, edx
    rcx = t71;

    // 0x180db746b: seta al
    rax = t72;

    // 0x180db746e: xor al, r13b
    rax = t73;

    // 0x180db7471: movzx eax, al
    rax = t74;

    // 0x180db7474: shl rax, 0x3f
    rax = t75;

    // 0x180db7478: btr rsi, 0x3f
    rsi = t76;

    // 0x180db7484: sub rsi, rcx
    rsi = t77;

    // 0x180db7487: add rsi, rax
    rsi = t78;

    // 0x180db7494: mov r15, r11
    r15 = v3426;

    // 0x180db7497: mov rdi, r11
    rdi = v3426;

    // 0x180db749a: xor rdi, rdx
    rdi = v4312;

    // 0x180db74a1: mov rax, rdi
    rax = v4325;

    // 0x180db74a8: mov r8, qword ptr [rbp - 0x28]
    r8 = v2867;

    // 0x180db74b5: mov r10, rdi
    r10 = v4325;

    // 0x180db74d0: mov r9, r15
    r9 = v4314;

    // 0x180db74d3: xor r9, rdi
    r9 = v4384;

    // 0x180db74da: mov rax, r9
    rax = v4395;

    // 0x180db74e1: mov r13, r9
    r13 = v4395;

    // 0x180db7526: mov r10, r15
    r10 = v4314;

    // 0x180db7530: mov rdi, r15
    rdi = v4314;

    // 0x180db7533: xor rdi, rdx
    rdi = v4486;

    // 0x180db753a: mov rax, rdi
    rax = v4510;

    // 0x180db7541: mov r9, rdi
    r9 = v4510;

    // 0x180db7591: mov rdi, r10
    rdi = v4488;

    // 0x180db7594: xor rdi, rdx
    rdi = v4615;

    // 0x180db759b: mov rax, rdi
    rax = v4626;

    // 0x180db75a2: mov r9, rdi
    r9 = v4626;

    // 0x180db75f3: mov rax, qword ptr [rbp - 0xf8]
    rax = v2886;

    // 0x180db75fa: or rax, r12
    rax = v4751;

    // 0x180db75fd: lea rcx, [rsi + rbp]
    rcx = v2782;

    // 0x180db760f: mov rdx, rbx
    rdx = v4770;

    // 0x180db7615: imul rdx, rax
    rdx = v4774;

    // 0x180db7619: mov rsi, rdx
    rsi = v4782;

    // 0x180db7629: mov rdx, qword ptr [r14 + 0xc0]
    rdx = v2398;

    // 0x180db7650: mov r11, qword ptr [rbp - 0x50]
    r11 = v3172;

    // 0x180db765f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x180db7666: lea eax, [rcx + 0x10]
    rax = t79;

    // 0x180db7669: and eax, 0x7fffffff
    rax = t80;

    // 0x180db766e: mov rdx, rcx
    rdx = v4869;

    // 0x180db7671: mov rdi, rcx
    rdi = v4869;

    // 0x180db7674: shr rdx, 0x1f
    rdx = t81;

    // 0x180db767d: setb cl
    rcx = t82;

    // 0x180db7680: add edx, ecx
    rdx = t83;

    // 0x180db7682: mov rsi, rdx
    rsi = v4911;

    // 0x180db7685: shl rsi, 0x1f
    rsi = t84;

    // 0x180db7689: or rax, rsi
    rax = t85;

    // 0x180db768c: mov rsi, rdi
    rsi = v4884;

    // 0x180db768f: shr rsi, 0x3e
    rsi = t86;

    // 0x180db7699: sete dl
    rdx = t87;

    // 0x180db769c: and cl, dl
    rcx = t88;

    // 0x180db769e: add cl, sil
    rcx = t89;

    // 0x180db76ab: and rdx, rax
    rdx = t90;

    // 0x180db76ae: movzx eax, cl
    rax = t91;

    // 0x180db76b1: shl rax, 0x3e
    rax = t92;

    // 0x180db76b5: or rdx, rax
    rdx = t93;

    // 0x180db76bf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2980;

    // 0x180db76c3: add rsi, rdx
    rsi = t94;

    // 0x180db76c6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3003;

    // 0x180db76ca: adc rcx, rdi
    rcx = t95;

    // 0x180db76cd: mov r9, rdi
    r9 = v4884;

    // 0x180db76d4: mov rdx, rcx
    rdx = v5028;

    // 0x180db7700: add rsi, rcx
    rsi = v5047;

    // 0x180db7707: adc rdx, rax
    rdx = v5066;

    // 0x180db770e: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3141;

    // 0x180db772a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3316;

    // 0x180db7735: or rcx, rax
    rcx = v5129;

    // 0x180db773c: mov rax, rbx
    rax = v4770;

    // 0x180db7742: imul rax, qword ptr [rbp - 0xa0]
    rax = v5181;

    // 0x180db7751: mov r10, r8
    r10 = v4338;

    // 0x180db776e: mov rcx, r8
    rcx = v5230;

    // 0x180db7774: mov r11, rbx
    r11 = v4770;

    // 0x180db7777: mov rax, qword ptr [rbp - 0xe8]
    rax = v3402;

    // 0x180db777e: add eax, 0x88
    rax = t96;

    // 0x180db7788: and eax, edi
    rax = t97;

    // 0x180db778d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3472;

    // 0x180db7791: adc edx, 0
    rdx = t98;

    // 0x180db7794: mov esi, edx
    rsi = t98;

    // 0x180db7796: shl rdx, 0x15
    rdx = t99;

    // 0x180db779a: or rax, rdx
    rax = t100;

    // 0x180db779d: and esi, edi
    rsi = t101;

    // 0x180db77a7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3612;

    // 0x180db77ab: adc edx, 0
    rdx = t102;

    // 0x180db77ae: mov esi, edx
    rsi = t102;

    // 0x180db77b0: shl rdx, 0x2a
    rdx = t103;

    // 0x180db77be: and rax, rdi
    rax = t104;

    // 0x180db77c1: or rax, rdx
    rax = t105;

    // 0x180db77c4: and esi, ebx
    rsi = t106;

    // 0x180db77c9: mov rsi, qword ptr [r14]
    rsi = v2710;

    // 0x180db77d3: mov rsi, qword ptr [r14 + 8]
    rsi = v2059;

    // 0x180db77de: mov rsi, qword ptr [r14 + 0x38]
    rsi = v2050;

    // 0x180db77e9: mov rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x180db77f4: mov rsi, qword ptr [r14 + 0x80]
    rsi = v2049;

    // 0x180db7802: mov rsi, qword ptr [r14 + 0xc8]
    rsi = v2051;

    // 0x180db7810: mov rsi, qword ptr [r14 + 0x120]
    rsi = v2058;

    // 0x180db7856: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2847;

    // 0x180db785a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2943;

    // 0x180db7865: seta dl
    rdx = t107;

    // 0x180db7868: btr rax, 0x3f
    rax = t108;

    // 0x180db786d: sub rax, r8
    rax = t109;

    // 0x180db7870: xor dl, byte ptr [rbp - 0x118]
    rdx = t110;

    // 0x180db7876: movzx edx, dl
    rdx = t111;

    // 0x180db7879: shl rdx, 0x3f
    rdx = t112;

    // 0x180db787d: add rax, rdx
    rax = t113;

    // 0x180db7885: add rax, rcx
    rax = v5234;

    // 0x180db7888: mov rcx, r9
    rcx = v5026;

    // 0x180db788b: sub rcx, r11
    rcx = t114;

    // 0x180db789b: add rcx, rdx
    rcx = t115;

    // 0x180db78a6: sub rcx, rax
    rcx = v5589;

    // 0x180db78b3: add rsi, rcx
    rsi = t116;

    // 0x180db78ba: add rsi, rax
    rsi = v5597;

    // 0x180db78c7: mov rdi, r14
    rdi = v5517;

    // 0x180db78ca: xor rdi, r9
    rdi = v5631;

    // 0x180db78d1: mov rdx, rdi
    rdx = v5642;

    // 0x180db78df: mov r8, rdi
    r8 = v5642;

    // 0x180db78fd: mov r11, rcx
    r11 = v5694;

    // 0x180db7918: mov rdi, r14
    rdi = v5517;

    // 0x180db791b: xor rdi, r10
    rdi = v5726;

    // 0x180db7922: mov rdx, rdi
    rdx = v5737;

    // 0x180db7929: mov rbx, rdi
    rbx = v5737;

    // 0x180db7947: mov rdi, r14
    rdi = v5517;

    // 0x180db794a: xor rdi, r10
    rdi = v5781;

    // 0x180db7951: mov rdx, rdi
    rdx = v5792;

    // 0x180db7958: mov r9, rdi
    r9 = v5792;

    // 0x180db796c: lea rcx, [rsi + rbp]
    rcx = v2782;

    // 0x180db798d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3059;

    // 0x180db7991: add rcx, r15
    rcx = v5880;

    // 0x180db7998: add rcx, r11
    rcx = v5702;

    // 0x180db79e5: mov r9, r14
    r9 = v5517;

    // 0x180db79e8: xor r9, rsi
    r9 = v5976;

    // 0x180db79ef: mov rdx, r9
    rdx = v5998;

    // 0x180db79f6: mov r10, r9
    r10 = v5998;

    // 0x180db7a2a: xor r14, rdi
    r14 = v6065;

    // 0x180db7a31: mov rdx, r14
    rdx = v6074;

    // 0x180db7a38: mov r10, r14
    r10 = v6074;

    // 0x180db7a6c: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3402;

    // 0x180db7a73: mov rdx, r10
    rdx = v6160;

    // 0x180db7a80: xor rdx, r9
    rdx = t117;

    // 0x180db7a83: imul rdx, r9
    rdx = t118;

    // 0x180db7a87: mov rax, rdx
    rax = v6173;

    // 0x180db7a8a: shr rax, 0x3c
    rax = t119;

    // 0x180db7a8e: mov r8, rdx
    r8 = v6173;

    // 0x180db7a98: shr r8, cl
    r8 = t120;

    // 0x180db7a9b: mov ecx, eax
    rcx = t121;

    // 0x180db7a9d: shr r8, cl
    r8 = t122;

    // 0x180db7aa0: xor r8, rdx
    r8 = t123;

    // 0x180db7aa3: imul r8, r9
    r8 = t124;

    // 0x180db7aa7: mov r9, r10
    r9 = v6160;

    // 0x180db7aaa: mov rdi, r10
    rdi = v6160;

    // 0x180db7ab7: xor r9, r10
    r9 = t125;

    // 0x180db7aba: imul r9, r10
    r9 = t126;

    // 0x180db7abe: mov rax, r9
    rax = v6233;

    // 0x180db7ac1: shr rax, 0x3c
    rax = t127;

    // 0x180db7ac5: mov rdx, r9
    rdx = v6233;

    // 0x180db7acb: shr rdx, cl
    rdx = t128;

    // 0x180db7ace: mov ecx, eax
    rcx = t129;

    // 0x180db7ad0: shr rdx, cl
    rdx = t130;

    // 0x180db7ad3: xor rdx, r9
    rdx = t131;

    // 0x180db7ad6: imul rdx, r10
    rdx = t132;

    // 0x180db7ae7: xor r8, rdx
    r8 = t133;

    // 0x180db7af7: setne bl
    rbx = t134;

    // 0x180db7afd: mov rsi, rdi
    rsi = v6222;

    // 0x180db7b00: mov r10, rdi
    r10 = v6222;

    // 0x180db7b0d: xor rsi, r8
    rsi = t135;

    // 0x180db7b10: imul rsi, r8
    rsi = t136;

    // 0x180db7b14: mov rax, rsi
    rax = v6338;

    // 0x180db7b17: shr rax, 0x3c
    rax = t137;

    // 0x180db7b1b: mov r9, rsi
    r9 = v6338;

    // 0x180db7b21: shr r9, cl
    r9 = t138;

    // 0x180db7b24: mov ecx, eax
    rcx = t139;

    // 0x180db7b26: shr r9, cl
    r9 = t140;

    // 0x180db7b29: xor r9, rsi
    r9 = t141;

    // 0x180db7b2c: imul r9, r8
    r9 = t142;

    // 0x180db7b30: xor r9, rdx
    r9 = t143;

    // 0x180db7b40: setne dil
    rdi = t144;

    // 0x180db7b48: mov rsi, r10
    rsi = v6327;

    // 0x180db7b55: xor rsi, r8
    rsi = t145;

    // 0x180db7b58: imul rsi, r8
    rsi = t146;

    // 0x180db7b5c: mov rax, rsi
    rax = v6417;

    // 0x180db7b5f: shr rax, 0x3c
    rax = t147;

    // 0x180db7b63: mov r9, rsi
    r9 = v6417;

    // 0x180db7b69: shr r9, cl
    r9 = t148;

    // 0x180db7b6c: mov ecx, eax
    rcx = t149;

    // 0x180db7b6e: shr r9, cl
    r9 = t150;

    // 0x180db7b71: xor r9, rsi
    r9 = t151;

    // 0x180db7b74: imul r9, r8
    r9 = t152;

    // 0x180db7b78: xor r9, rdx
    r9 = t153;

    // 0x180db7b7b: mov edx, edi
    rdx = t154;

    // 0x180db7b7d: or dl, bl
    rdx = t155;

    // 0x180db7b8c: setne bl
    rbx = t156;

    // 0x180db7b9c: mov r8, qword ptr [rbp - 0x130]
    r8 = v4314;

    // 0x180db7ba3: xor r8, rsi
    r8 = v6495;

    // 0x180db7baa: mov rax, r8
    rax = v6506;

    // 0x180db7bb1: mov r9, r8
    r9 = v6506;

    // 0x180db7bc9: or dl, bl
    rdx = t157;

    // 0x180db7bcb: movzx edx, dl
    rdx = t158;

    // 0x180db7bce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2916;

    // 0x180db7be5: sub rax, r11
    rax = v6588;

    // 0x180db7bec: add rax, r11
    rax = v6298;

    // 0x180db7bef: sub r9, rax
    r9 = v6550;

    // 0x180db7bff: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4729;

    // 0x180db7c0d: add rsi, rax
    rsi = v6602;

    // 0x180db7c10: mov r15, rsi
    r15 = v6652;

    // 0x180db7c1d: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3141;

    // 0x180db7c24: mov r9, rbx
    r9 = v6664;

    // 0x180db7c27: xor r9, rsi
    r9 = v6662;

    // 0x180db7c2e: mov rdx, r9
    rdx = v6675;

    // 0x180db7c35: mov r11, qword ptr [rbp - 0x28]
    r11 = v2867;

    // 0x180db7c40: mov r8, r9
    r8 = v6675;

    // 0x180db7c5a: mov r10, rbx
    r10 = v6664;

    // 0x180db7c5d: xor r10, r9
    r10 = v6734;

    // 0x180db7c64: mov rdx, r10
    rdx = v6745;

    // 0x180db7c6b: mov r14, r10
    r14 = v6745;

    // 0x180db7c83: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3204;

    // 0x180db7c99: sub rdx, r15
    rdx = v6804;

    // 0x180db7c9c: mov r13, r15
    r13 = v6660;

    // 0x180db7cb1: mov r15, rdx
    r15 = v6840;

    // 0x180db7cdd: mov r9, rbx
    r9 = v6664;

    // 0x180db7ce0: xor r9, rsi
    r9 = v6879;

    // 0x180db7ce7: mov rdx, r9
    rdx = v6890;

    // 0x180db7cee: mov r10, r9
    r10 = v6890;

    // 0x180db7cf8: shr r10, cl
    r10 = v6907;

    // 0x180db7cfb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3242;

    // 0x180db7d26: mov r9, rcx
    r9 = v6981;

    // 0x180db7d37: mov r10, rbx
    r10 = v6664;

    // 0x180db7d3a: xor r10, rsi
    r10 = v6996;

    // 0x180db7d41: mov rdx, r10
    rdx = v7007;

    // 0x180db7d48: mov r12, r10
    r12 = v7007;

    // 0x180db7d8e: mov r12, rbx
    r12 = v6664;

    // 0x180db7d91: xor r12, r10
    r12 = v7110;

    // 0x180db7d98: mov rdx, r12
    rdx = v7121;

    // 0x180db7d9f: mov rdi, r12
    rdi = v7121;

    // 0x180db7dac: mov rax, qword ptr [rbp - 0x98]
    rax = v3359;

    // 0x180db7db3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3387;

    // 0x180db7dbe: mov rax, qword ptr [rbp - 0xd8]
    rax = v4065;

    // 0x180db7dc5: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4092;

    // 0x180db7dcc: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4136;

    // 0x180db7de8: mov rax, rdi
    rax = v7197;

    // 0x180db7deb: sub rax, r13
    rax = v7215;

    // 0x180db7dee: sub rax, r15
    rax = v7217;

    // 0x180db7df1: mov r8, r15
    r8 = v6844;

    // 0x180db7e12: mov r10, rbx
    r10 = v6664;

    // 0x180db7e15: mov r12, rbx
    r12 = v6664;

    // 0x180db7e18: xor r12, r11
    r12 = v7256;

    // 0x180db7e1f: mov rdx, r12
    rdx = v7269;

    // 0x180db7e26: mov r15, qword ptr [rbp - 0x28]
    r15 = v2867;

    // 0x180db7e31: mov rbx, r12
    rbx = v7269;

    // 0x180db7e4b: mov rdx, r10
    rdx = v7258;

    // 0x180db7e4e: xor rdx, r14
    rdx = v7328;

    // 0x180db7e55: mov r9, rdx
    r9 = v7339;

    // 0x180db7e5c: mov r12, rdx
    r12 = v7339;

    // 0x180db7e8a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3172;

    // 0x180db7e95: add r15, qword ptr [rbp - 0x30]
    r15 = v6660;

    // 0x180db7ea3: sub r11, r15
    r11 = v7432;

    // 0x180db7ee6: mov r14, r10
    r14 = v7258;

    // 0x180db7ee9: xor r10, r9
    r10 = v7488;

    // 0x180db7ef0: mov rdx, r10
    rdx = v7499;

    // 0x180db7ef7: mov rbx, r10
    rbx = v7499;

    // 0x180db7f04: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v4833;

    // 0x180db7f0b: mov rdx, qword ptr [rbp - 0x198]
    rdx = v4854;

    // 0x180db7f41: mov r10, r14
    r10 = v7490;

    // 0x180db7f44: mov r9, r14
    r9 = v7490;

    // 0x180db7f47: xor r10, rbx
    r10 = v7603;

    // 0x180db7f4e: mov rdx, r10
    rdx = v7616;

    // 0x180db7f55: mov r14, r10
    r14 = v7616;

    // 0x180db7f96: xor r9, r14
    r9 = v7709;

    // 0x180db7f9d: mov rdx, r9
    rdx = v7718;

    // 0x180db7fa4: mov rdi, r9
    rdi = v7718;

    // 0x180db7fb1: mov rax, qword ptr [rbp - 0x20]
    rax = v5161;

    // 0x180db7fb5: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5189;

    // 0x180db7fc6: mov rax, qword ptr [rbp - 0x180]
    rax = v5838;

    // 0x180db7fcd: mov rcx, qword ptr [rbp - 0x178]
    rcx = v5865;

    // 0x180db7fd4: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5894;

    // 0x180db7fea: mov rax, rdi
    rax = v7790;

    // 0x180db7fed: sub rax, qword ptr [rbp - 0x30]
    rax = v7808;

    // 0x180db7ff1: sub rax, qword ptr [rbp - 0x158]
    rax = v7810;

    // 0x180db7ff8: sub rax, r13
    rax = v7818;

    // 0x180db7ffb: sub rax, r11
    rax = v7826;

    // 0x180db800b: add r15, qword ptr [rbp - 0xa8]
    r15 = v5370;

    // 0x180db8012: add r15, r11
    r15 = v7852;

    // 0x180db801f: mov r14, rax
    r14 = v7870;

    // 0x180db802f: add r15, rcx
    r15 = v7885;

    // 0x180db8040: mov r9, qword ptr [rbp - 0x28]
    r9 = v2867;

    // 0x180db8047: mov rdx, qword ptr [rbp - 0x188]
    rdx = v5396;

    // 0x180db804e: sub rdx, rax
    rdx = t159;

    // 0x180db805b: add rcx, rdx
    rcx = t160;

    // 0x180db805e: mov r10, qword ptr [rbp - 0x168]
    r10 = v6963;

    // 0x180db806f: mov r12, r9
    r12 = v7914;

    // 0x180db8074: mov rsi, r14
    rsi = v7881;

    // 0x180db8077: mov r11, qword ptr [rbp - 0x98]
    r11 = v7442;

    // 0x180db807e: or rsi, r11
    rsi = v7960;

    // 0x180db809a: or rdx, rsi
    rdx = v8001;

    // 0x180db809d: imul rdx, rcx
    rdx = v7935;

    // 0x180db80ae: add rcx, rdx
    rcx = t161;

    // 0x180db80b1: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x180db80bc: mov r15, rax
    r15 = v8032;

    // 0x180db80c4: mov rax, qword ptr [rbp - 0xe8]
    rax = v3402;

    // 0x180db80cb: add eax, edx
    rax = t162;

    // 0x180db80d2: and eax, ecx
    rax = t163;

    // 0x180db80d8: setb cl
    rcx = t164;

    // 0x180db80db: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3472;

    // 0x180db80df: add esi, ecx
    rsi = t165;

    // 0x180db80e1: mov rdx, rsi
    rdx = v8101;

    // 0x180db80e4: shl rdx, 0x15
    rdx = t166;

    // 0x180db80e8: or rax, rdx
    rax = t167;

    // 0x180db80f3: sete dl
    rdx = t168;

    // 0x180db80f6: and edx, ecx
    rdx = t169;

    // 0x180db80f8: add edx, dword ptr [rbp - 0x70]
    rdx = t170;

    // 0x180db8105: and rax, rdi
    rax = t171;

    // 0x180db8108: or esi, edx
    rsi = t172;

    // 0x180db810a: shl rdx, 0x2a
    rdx = t173;

    // 0x180db810e: or rax, rdx
    rax = t174;

    // 0x180db8117: sete dl
    rdx = t175;

    // 0x180db811a: and cl, dl
    rcx = t176;

    // 0x180db811c: xor cl, byte ptr [rbp - 0x118]
    rcx = t177;

    // 0x180db8122: movzx ecx, cl
    rcx = t178;

    // 0x180db8125: shl rcx, 0x3f
    rcx = t179;

    // 0x180db8129: btr rax, 0x3f
    rax = t180;

    // 0x180db812e: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v4109;

    // 0x180db8135: sub rax, rdi
    rax = t181;

    // 0x180db8138: add rax, rcx
    rax = t182;

    // 0x180db8155: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6630;

    // 0x180db815d: add rdi, rax
    rdi = v8226;

    // 0x180db8160: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x180db8167: mov rdx, r10
    rdx = v8277;

    // 0x180db816a: sub rdx, rdi
    rdx = t183;

    // 0x180db816d: add rcx, rdx
    rcx = t184;

    // 0x180db8170: mov r13, qword ptr [rbp - 0x88]
    r13 = v6827;

    // 0x180db817b: add rax, rcx
    rax = v8299;

    // 0x180db817e: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v5448;

    // 0x180db8185: sub r8, rdi
    r8 = t185;

    // 0x180db8188: sub r8, rcx
    r8 = v8313;

    // 0x180db818b: add rcx, rdi
    rcx = v8269;

    // 0x180db8191: mov rdx, rax
    rdx = v8337;

    // 0x180db8194: mov r9, qword ptr [rbp - 0x90]
    r9 = v7389;

    // 0x180db819f: sub r8, rdx
    r8 = v8321;

    // 0x180db81a2: sub rax, rdx
    rax = v8337;

    // 0x180db81a5: add rcx, rdx
    rcx = v8329;

    // 0x180db81a8: mov rdi, r11
    rdi = v7960;

    // 0x180db81af: sub rax, r8
    rax = v8361;

    // 0x180db81b2: add rcx, r8
    rcx = v8369;

    // 0x180db81b9: add rcx, rax
    rcx = v8391;

    // 0x180db81c0: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v5383;

    // 0x180db81c7: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v5422;

    // 0x180db81ce: sub rdx, r11
    rdx = t186;

    // 0x180db81e2: add r11, rdx
    r11 = v8424;

    // 0x180db81e5: sub rcx, r11
    rcx = t187;

    // 0x180db81f2: add rax, rcx
    rax = t188;

    // 0x180db81f9: add rdx, rax
    rdx = v8473;

    // 0x180db81ff: mov rcx, rdx
    rcx = v8485;

    // 0x180db8202: mov r8, rdx
    r8 = v8485;

    // 0x180db8216: sub rdx, r11
    rdx = t189;

    // 0x180db8219: sub rdx, rax
    rdx = v8510;

    // 0x180db821c: sub rdx, rcx
    rdx = v8518;

    // 0x180db8229: add rsi, rdx
    rsi = t190;

    // 0x180db822c: add rax, r11
    rax = v8447;

    // 0x180db822f: sub r8, rcx
    r8 = v8495;

    // 0x180db8232: add rax, rcx
    rax = v8544;

    // 0x180db8239: sub r8, rsi
    r8 = v8552;

    // 0x180db823c: add rax, rsi
    rax = v8560;

    // 0x180db8243: add rax, r8
    rax = v8580;

    // 0x180db8246: mov r12, r15
    r12 = v8056;

    // 0x180db8250: mov rcx, r13
    rcx = v8297;

    // 0x180db8253: mov r15, r13
    r15 = v8297;

    // 0x180db8256: or rcx, qword ptr [rbp - 0xf8]
    rcx = v2886;

    // 0x180db825d: mov rax, r9
    rax = v8347;

    // 0x180db8260: or rax, r14
    rax = v7881;

    // 0x180db8267: mov rdx, rdi
    rdx = v8377;

    // 0x180db826a: mov r11, rdi
    r11 = v8377;

    // 0x180db826d: or rdx, rcx
    rdx = v8617;

    // 0x180db8270: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4703;

    // 0x180db827a: or rdx, rax
    rdx = v8657;

    // 0x180db827d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4591;

    // 0x180db828e: imul rdx, qword ptr [rbp - 0x208]
    rdx = v3080;

    // 0x180db8296: add rdx, qword ptr [rbp - 0x1a8]
    rdx = t191;

    // 0x180db82a5: or rcx, rdi
    rcx = v8617;

    // 0x180db82b9: imul rdi, r10
    rdi = t192;

    // 0x180db82bd: or rcx, r9
    rcx = v8717;

    // 0x180db82c0: imul rcx, r10
    rcx = v8277;

    // 0x180db82ce: mov rdx, rcx
    rdx = v8739;

    // 0x180db82d1: imul rdx, r13
    rdx = t193;

    // 0x180db82d5: add rdx, rdi
    rdx = t194;

    // 0x180db82d8: imul rcx, rsi
    rcx = t195;

    // 0x180db82e0: imul rsi, r10
    rsi = t196;

    // 0x180db82e4: add rsi, qword ptr [rbp - 0x128]
    rsi = t197;

    // 0x180db82eb: add rsi, rcx
    rsi = t198;

    // 0x180db82ee: imul r13, r10
    r13 = t199;

    // 0x180db82f2: add r13, rcx
    r13 = t200;

    // 0x180db82f9: add rdx, rsi
    rdx = v8751;

    // 0x180db82fc: sub r13, rsi
    r13 = v8789;

    // 0x180db8303: add r13, rdx
    r13 = v8801;

    // 0x180db8314: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v5517;

    // 0x180db831f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6280;

    // 0x180db8339: add r8, rdx
    r8 = v8835;

    // 0x180db8340: add r10, qword ptr [rbp - 0x1d0]
    r10 = v5435;

    // 0x180db834b: add rsi, r10
    rsi = v8865;

    // 0x180db834e: mov rdi, r11
    rdi = v8646;

    // 0x180db8351: or rdi, r15
    rdi = v8615;

    // 0x180db8354: or rdi, rax
    rdi = v8626;

    // 0x180db835b: or rdi, qword ptr [rbp - 0x40]
    rdi = v6570;

    // 0x180db835f: or rdi, rbx
    rdi = v8263;

    // 0x180db8366: add rdi, r8
    rdi = v8853;

    // 0x180db8373: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v5474;

    // 0x180db837a: mov rsi, rbx
    rsi = v8940;

    // 0x180db838b: mov rax, rbx
    rax = v8940;

    // 0x180db8395: add rdx, rsi
    rdx = v8944;

    // 0x180db8398: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5461;

    // 0x180db83a3: add rcx, rdx
    rcx = v8968;

    // 0x180db83ac: mov rax, qword ptr [rbp - 0x50]
    rax = v3172;

    // 0x180db83b0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2867;

    // 0x180db83ba: mov rax, qword ptr [rbp - 0xf0]
    rax = v3204;

    // 0x180db83e4: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2916;

    // 0x180db8400: mov r9, qword ptr [rbp - 0x38]
    r9 = v6981;

    // 0x180db840e: mov al, byte ptr [rbp - 3]
    rax = t201;

    // 0x180db8411: or al, byte ptr [rbp - 4]
    rax = t202;

    // 0x180db8414: or al, byte ptr [rbp - 5]
    rax = t203;

    // 0x180db8417: movzx eax, al
    rax = t204;

    // 0x180db842a: mov rax, r9
    rax = v9158;

    // 0x180db8430: mov r15, rax
    r15 = v9178;

    // 0x180db8433: mov r14, rdx
    r14 = v9179;

    // 0x180db8436: mov rax, r9
    rax = v9158;

    // 0x180db843d: mov r9, r12
    r9 = v8976;

    // 0x180db8440: add r14, rax
    r14 = v9189;

    // 0x180db844d: mov r8, r15
    r8 = v9183;

    // 0x180db845e: mov rax, r15
    rax = v9183;

    // 0x180db8464: mov r11, rax
    r11 = v9215;

    // 0x180db8467: mov r10, rdx
    r10 = v9216;

    // 0x180db846a: add r10, r8
    r10 = v9207;

    // 0x180db846d: mov rax, r14
    rax = v9195;

    // 0x180db8474: add r10, rax
    r10 = v9234;

    // 0x180db8477: add r11, qword ptr [rbp - 0x68]
    r11 = v8952;

    // 0x180db8488: mov rax, rbx
    rax = v8940;

    // 0x180db848e: mov rcx, rax
    rcx = v9266;

    // 0x180db8491: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x180db84a0: mov r12, rbx
    r12 = v8940;

    // 0x180db84a3: add rdx, rsi
    rdx = v9286;

    // 0x180db84aa: add r8, rdx
    r8 = v9292;

    // 0x180db84ad: add rcx, qword ptr [rbp - 0x128]
    rcx = v4988;

    // 0x180db84b4: adc r8, qword ptr [rbp - 0xc0]
    r8 = t205;

    // 0x180db84d7: mov rax, r15
    rax = v9183;

    // 0x180db84dd: mov r13, rax
    r13 = v9342;

    // 0x180db84e0: mov r15, rdx
    r15 = v9343;

    // 0x180db84e3: add r15, r9
    r15 = v9336;

    // 0x180db84e6: add r15, r14
    r15 = v9330;

    // 0x180db84e9: add rcx, rax
    rcx = v9312;

    // 0x180db84ec: adc r8, r15
    r8 = t206;

    // 0x180db84ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v9003;

    // 0x180db84fb: add r11, rcx
    r11 = v9389;

    // 0x180db8501: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2673;

    // 0x180db851e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7590;

    // 0x180db8524: mov rax, r12
    rax = v9290;

    // 0x180db8534: add rdx, rsi
    rdx = v9286;

    // 0x180db8537: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5461;

    // 0x180db8542: add rsi, rdx
    rsi = v9458;

    // 0x180db8545: add rax, r13
    rax = v9347;

    // 0x180db854b: sub rax, rcx
    rax = v9480;

    // 0x180db854e: sbb rsi, r8
    rsi = v9488;

    // 0x180db855d: add rax, r11
    rax = v9393;

    // 0x180db8571: mov rax, qword ptr [rbp - 0xf8]
    rax = v2886;

    // 0x180db8578: or rax, r14
    rax = v9569;

    // 0x180db8582: or rax, qword ptr [rbp - 0x38]
    rax = v9578;

    // 0x180db8586: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4591;

    // 0x180db8594: or rdx, rdi
    rdx = v9594;

    // 0x180db8597: or rdx, rax
    rdx = v9601;

    // 0x180db859a: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3122;

    // 0x180db85a5: mov rax, rdx
    rax = v9608;

    // 0x180db85a8: mul qword ptr [rbp - 0x220]
    rax = v3101;

    // 0x180db85af: add rdx, rcx
    rdx = v9617;

    // 0x180db85ce: mov r9, rbx
    r9 = v9409;

    // 0x180db85df: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3141;

    // 0x180db85ea: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6280;

    // 0x180db85fc: mov rsi, rdi
    rsi = v9688;

    // 0x180db8603: add rsi, rcx
    rsi = v9682;

    // 0x180db8626: mov r14, qword ptr [rbp - 0x130]
    r14 = v4314;

    // 0x180db862d: mov rbx, r14
    rbx = v9724;

    // 0x180db8630: xor rbx, r11
    rbx = v9722;

    // 0x180db8637: mov rax, rbx
    rax = v9735;

    // 0x180db863e: mov r10, rbx
    r10 = v9735;

    // 0x180db8661: mov rcx, r14
    rcx = v9724;

    // 0x180db8664: xor rcx, r11
    rcx = v9781;

    // 0x180db866b: mov rax, rcx
    rax = v9792;

    // 0x180db8672: mov rbx, rcx
    rbx = v9792;

    // 0x180db8675: mov r14, rcx
    r14 = v9792;

    // 0x180db869a: add rax, r8
    rax = v9847;

    // 0x180db869d: add rdx, rdi
    rdx = v9708;

    // 0x180db86a0: add rax, rdi
    rax = v9854;

    // 0x180db86ad: add rcx, rdx
    rcx = v9878;

    // 0x180db86b5: sub rax, rcx
    rax = v9870;

    // 0x180db86c5: add rsi, rcx
    rsi = v9888;

    // 0x180db86c8: sub rdx, rcx
    rdx = v9862;

    // 0x180db86d0: add rsi, rdi
    rsi = v9926;

    // 0x180db86d3: sub rdx, rdi
    rdx = v9918;

    // 0x180db86db: add rdx, rsi
    rdx = v9930;

    // 0x180db86ef: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v5500;

    // 0x180db86f6: mov rax, r13
    rax = v9971;

    // 0x180db86fc: mov r11, rax
    r11 = v9975;

    // 0x180db8709: mov rax, r13
    rax = v9971;

    // 0x180db8710: add rdx, rax
    rdx = v9986;

    // 0x180db8713: mov r12, qword ptr [rbp - 0x200]
    r12 = v5487;

    // 0x180db871e: add r15, rdx
    r15 = v9990;

    // 0x180db8721: mov rax, qword ptr [rbp - 0x28]
    rax = v9158;

    // 0x180db8725: mov rcx, rax
    rcx = v10012;

    // 0x180db872f: mov r10, rax
    r10 = v10020;

    // 0x180db8732: mov r8, rdx
    r8 = v10021;

    // 0x180db8735: add r8, rcx
    r8 = v10016;

    // 0x180db8745: mov rdi, rax
    rdi = v10039;

    // 0x180db8748: mov rcx, rdx
    rcx = v10040;

    // 0x180db8755: mov rax, r10
    rax = v10025;

    // 0x180db875c: add rcx, rax
    rcx = v10052;

    // 0x180db875f: mov rax, r8
    rax = v10029;

    // 0x180db8766: add rcx, rax
    rcx = v10066;

    // 0x180db8769: add rdi, r11
    rdi = v9980;

    // 0x180db8779: mov rax, r13
    rax = v9971;

    // 0x180db877f: mov r9, rax
    r9 = v10098;

    // 0x180db8786: add rdx, r14
    rdx = v10105;

    // 0x180db878d: add r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x180db8794: adc r15, rdx
    r15 = t207;

    // 0x180db87a9: mov rax, r10
    rax = v10025;

    // 0x180db87af: mov r11, rax
    r11 = v10149;

    // 0x180db87b2: mov r10, rdx
    r10 = v10150;

    // 0x180db87b5: add r10, rbx
    r10 = v10143;

    // 0x180db87b8: add r10, r8
    r10 = v10139;

    // 0x180db87bb: add r9, rax
    r9 = v10121;

    // 0x180db87be: adc r15, r10
    r15 = t208;

    // 0x180db87c1: mov rax, qword ptr [rbp - 0x20]
    rax = v9003;

    // 0x180db87cd: add rdi, r9
    rdi = v10196;

    // 0x180db87d3: mov rax, r13
    rax = v9971;

    // 0x180db87d9: add rdx, r14
    rdx = v10105;

    // 0x180db87dc: mov r8, r12
    r8 = v9998;

    // 0x180db87e3: add r8, rdx
    r8 = v10223;

    // 0x180db87e6: add rax, r11
    rax = v10154;

    // 0x180db87ec: sub rax, r9
    rax = v10245;

    // 0x180db87ef: sbb r8, r15
    r8 = v10253;

    // 0x180db87f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9442;

    // 0x180db87fe: add rax, rdi
    rax = v10200;

    // 0x180db8804: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x180db8829: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6280;

    // 0x180db883b: sub rax, rcx
    rax = v10343;

    // 0x180db883e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6570;

    // 0x180db8846: add rax, rcx
    rax = v10339;

    // 0x180db8849: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7197;

    // 0x180db8850: sub rdx, rax
    rdx = v10367;

    // 0x180db8860: mov r9, qword ptr [rbp - 0x90]
    r9 = v7389;

    // 0x180db886b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7790;

    // 0x180db886f: sub rdx, rax
    rdx = v10393;

    // 0x180db8872: sub rdx, rcx
    rdx = v10395;

    // 0x180db8875: mov r8, rdx
    r8 = v10403;

    // 0x180db8885: add rax, qword ptr [rbp - 0xa8]
    rax = v5370;

    // 0x180db888c: add rax, rcx
    rax = v10423;

    // 0x180db889c: mov r11, qword ptr [rbp - 0x30]
    r11 = v7881;

    // 0x180db88a4: add rcx, rdx
    rcx = v10441;

    // 0x180db88bd: add rcx, qword ptr [rbp - 0x210]
    rcx = v5409;

    // 0x180db88dc: add rax, rdx
    rax = v10494;

    // 0x180db88e9: sub rdx, rax
    rdx = v10490;

    // 0x180db88f6: add rsi, rdx
    rsi = v10524;

    // 0x180db88fe: sub rdx, rsi
    rdx = v10516;

    // 0x180db890b: add rdi, rdx
    rdi = v10546;

    // 0x180db8916: sub rdx, rdi
    rdx = v10538;

    // 0x180db8923: add r8, rdx
    r8 = v10568;

    // 0x180db892a: sub rdx, r8
    rdx = v10560;

    // 0x180db8937: add r9, rdx
    r9 = v10590;

    // 0x180db8942: sub rdx, r9
    rdx = v10582;

    // 0x180db894f: add r10, rdx
    r10 = v10612;

    // 0x180db8956: add rax, rcx
    rax = v10480;

    // 0x180db8959: add rax, rsi
    rax = v10626;

    // 0x180db895c: add rax, rdi
    rax = v10634;

    // 0x180db895f: add rax, r8
    rax = v10642;

    // 0x180db8962: add rax, r9
    rax = v10650;

    // 0x180db8965: add rax, r10
    rax = v10658;

    // 0x180db8980: pop rbp
    rbp = v2057;

    // 0x180d85375: mov rbp, rsp
    rbp = v10705;

    // 0x180d8537f: mov r15, qword ptr [r12 + 0x170]
    r15 = v9950;

    // 0x180d85387: mov rdi, qword ptr [r12 + 0x198]
    rdi = v10455;

    // 0x180d853d3: mov rsi, r15
    rsi = v10727;

    // 0x180d853d6: xor rsi, rdx
    rsi = v10789;

    // 0x180d853dd: mov rax, rsi
    rax = v10800;

    // 0x180d853e6: mov r11, rdi
    r11 = v10729;

    // 0x180d853ee: mov rdi, rsi
    rdi = v10800;

    // 0x180d853fb: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180d8540a: mov r9, rdi
    r9 = v10860;

    // 0x180d85417: mov rdi, r15
    rdi = v10727;

    // 0x180d8541a: xor rdi, rdx
    rdi = v10866;

    // 0x180d85421: mov rax, rdi
    rax = v10877;

    // 0x180d85428: mov rsi, rdi
    rsi = v10877;

    // 0x180d8543f: mov rax, r13
    rax = v10901;

    // 0x180d85488: mov rdx, r11
    rdx = v10815;

    // 0x180d85499: mov r10, r9
    r10 = v10864;

    // 0x180d854c4: mov r8, r15
    r8 = v10727;

    // 0x180d854c7: xor r8, rsi
    r8 = v11096;

    // 0x180d854ce: mov rax, r8
    rax = v11107;

    // 0x180d854d5: mov r9, r8
    r9 = v11107;

    // 0x180d85519: mov r8, r15
    r8 = v10727;

    // 0x180d8551c: xor r8, rsi
    r8 = v11205;

    // 0x180d85523: mov rax, r8
    rax = v11216;

    // 0x180d8552a: mov r9, r8
    r9 = v11216;

    // 0x180d85534: shr r9, cl
    r9 = v11233;

    // 0x180d8557b: mov r10, r15
    r10 = v10727;

    // 0x180d8557e: xor r10, r9
    r10 = v11322;

    // 0x180d85585: mov rax, r10
    rax = v11333;

    // 0x180d8558c: mov r8, r10
    r8 = v11333;

    // 0x180d855aa: mov r10, r15
    r10 = v10727;

    // 0x180d855ad: xor r10, r9
    r10 = v11377;

    // 0x180d855b4: mov rax, r10
    rax = v11388;

    // 0x180d855bb: mov rsi, r10
    rsi = v11388;

    // 0x180d85604: mov r9, r15
    r9 = v10727;

    // 0x180d85607: xor r9, r8
    r9 = v11496;

    // 0x180d8560e: mov rax, r9
    rax = v11507;

    // 0x180d85615: mov r10, r9
    r10 = v11507;

    // 0x180d85658: mov r9, r15
    r9 = v10727;

    // 0x180d8565b: xor r9, r8
    r9 = v11599;

    // 0x180d85662: mov rax, r9
    rax = v11610;

    // 0x180d85669: mov r10, r9
    r10 = v11610;

    // 0x180d8569f: mov r9, r15
    r9 = v10727;

    // 0x180d856a2: xor r9, r8
    r9 = v11687;

    // 0x180d856a9: mov rax, r9
    rax = v11698;

    // 0x180d856b6: mov rsi, r9
    rsi = v11698;

    // 0x180d856d0: mov rbx, r15
    rbx = v10727;

    // 0x180d856d3: xor rbx, r10
    rbx = v11753;

    // 0x180d856da: mov rax, rbx
    rax = v11764;

    // 0x180d856e1: mov r9, rbx
    r9 = v11764;

    // 0x180d85706: mov r10, r15
    r10 = v10727;

    // 0x180d85709: xor r10, r8
    r10 = v11819;

    // 0x180d85710: mov rax, r10
    rax = v11830;

    // 0x180d85717: mov rbx, r10
    rbx = v11830;

    // 0x180d85762: mov r9, r15
    r9 = v10727;

    // 0x180d85765: xor r9, r8
    r9 = v11923;

    // 0x180d8576c: mov rax, r9
    rax = v11934;

    // 0x180d85773: mov r10, r9
    r10 = v11934;

    // 0x180d8579a: mov rax, qword ptr [r12]
    rax = v7893;

    // 0x180d857a5: mov rax, qword ptr [r12 + 0x38]
    rax = v8024;

    // 0x180d857b1: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d857bd: mov rax, qword ptr [r12 + 0x78]
    rax = v8403;

    // 0x180d857c9: mov rax, qword ptr [r12 + 0x80]
    rax = v8592;

    // 0x180d857d8: mov rax, qword ptr [r12 + 0xa0]
    rax = v8691;

    // 0x180d857e7: mov rax, qword ptr [r12 + 0xb8]
    rax = v8821;

    // 0x180d857f6: mov rax, qword ptr [r12 + 0xc8]
    rax = v8930;

    // 0x180d85805: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180d85823: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d85832: mov rax, qword ptr [r12 + 0x140]
    rax = v9531;

    // 0x180d85841: mov rax, qword ptr [r12 + 0x158]
    rax = v9644;

    // 0x180d85850: mov rax, qword ptr [r12 + 0x150]
    rax = v9636;

    // 0x180d8585f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180d8586e: mov rax, qword ptr [r12 + 0x180]
    rax = v10287;

    // 0x180d8587d: mov r8, qword ptr [r12 + 0x148]
    r8 = v9539;

    // 0x180d85885: mov rsi, qword ptr [r12 + 0x188]
    rsi = v10295;

    // 0x180d8588d: mov rax, qword ptr [rbp - 0x30]
    rax = v11020;

    // 0x180d85891: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10995;

    // 0x180d858a5: mov rdi, rcx
    rdi = v12231;

    // 0x180d858c5: mov rax, qword ptr [rbp - 0x18]
    rax = v11039;

    // 0x180d858e9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11445;

    // 0x180d858f0: or rcx, rax
    rcx = v12316;

    // 0x180d858f3: or rcx, rdx
    rcx = v12287;

    // 0x180d858f6: or rcx, rdi
    rcx = v12238;

    // 0x180d85903: mov rax, rcx
    rax = v12350;

    // 0x180d85909: mov rbx, rax
    rbx = v12361;

    // 0x180d8590c: mov r9, rdx
    r9 = v12362;

    // 0x180d8591d: add r9, rax
    r9 = v12372;

    // 0x180d85938: mov rax, rcx
    rax = v12350;

    // 0x180d8593e: add rdx, rdi
    rdx = v12386;

    // 0x180d8594b: add rax, rcx
    rax = v12407;

    // 0x180d8595f: adc rcx, rdx
    rcx = v12428;

    // 0x180d85973: add rdx, rbx
    rdx = v12449;

    // 0x180d85987: adc rcx, r9
    rcx = v12470;

    // 0x180d859bc: mov rdi, r15
    rdi = v10727;

    // 0x180d859c5: mov r8, rdi
    r8 = v12552;

    // 0x180d859dd: mov rcx, r8
    rcx = v12605;

    // 0x180d859e4: or rcx, rdx
    rcx = v12543;

    // 0x180d859e7: mov rdx, r15
    rdx = v10727;

    // 0x180d859ee: mov rsi, rdx
    rsi = v12631;

    // 0x180d85a16: or rcx, rdx
    rcx = v12691;

    // 0x180d85a23: mov rdx, rsi
    rdx = v12712;

    // 0x180d85a26: mov r9, rsi
    r9 = v12712;

    // 0x180d85a3e: add rdx, rcx
    rdx = v12728;

    // 0x180d85a41: mov r8, r15
    r8 = v10727;

    // 0x180d85a44: mov rcx, r15
    rcx = v10727;

    // 0x180d85a47: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12184;

    // 0x180d85a4e: sub rcx, rsi
    rcx = t209;

    // 0x180d85a55: add rcx, rsi
    rcx = v12763;

    // 0x180d85a5c: mov rsi, r15
    rsi = v10727;

    // 0x180d85a62: sub rsi, rdx
    rsi = v12791;

    // 0x180d85a65: add rdx, rdi
    rdx = v12726;

    // 0x180d85a6c: mov r15, r11
    r15 = v11320;

    // 0x180d85a7d: mov r11, qword ptr [rbp - 0x18]
    r11 = v11039;

    // 0x180d85a84: mov rcx, r9
    rcx = v12716;

    // 0x180d85a87: sub rcx, r8
    rcx = v12843;

    // 0x180d85aa2: mov r10, qword ptr [rbp - 0x90]
    r10 = v10851;

    // 0x180d85aac: add rcx, rsi
    rcx = v12880;

    // 0x180d85aaf: add rcx, r8
    rcx = v12888;

    // 0x180d85ab6: mov r13, r14
    r13 = v10787;

    // 0x180d85acb: mov r9, r8
    r9 = v12759;

    // 0x180d85ace: mov rbx, r8
    rbx = v12759;

    // 0x180d85af3: mov rdx, r9
    rdx = v12990;

    // 0x180d85afa: or rdx, rax
    rdx = v12928;

    // 0x180d85afd: mov rax, rbx
    rax = v12937;

    // 0x180d85b00: mov r14, rbx
    r14 = v12937;

    // 0x180d85b0b: mov rbx, rax
    rbx = v13029;

    // 0x180d85b3a: add rdx, rax
    rdx = v13081;

    // 0x180d85b4d: mov rbx, rax
    rbx = v13122;

    // 0x180d85b89: mov rsi, r14
    rsi = v13016;

    // 0x180d85b8f: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12028;

    // 0x180d85b96: sub rsi, rdi
    rsi = v13196;

    // 0x180d85bac: add rax, rdi
    rax = v13232;

    // 0x180d85bc4: add rsi, r8
    rsi = v13250;

    // 0x180d85bc7: sub rdx, rcx
    rdx = v13104;

    // 0x180d85bce: add rcx, rbx
    rcx = v13130;

    // 0x180d85bda: mov rax, qword ptr [rbp - 0x88]
    rax = v12080;

    // 0x180d85be1: mov edx, eax
    rdx = t210;

    // 0x180d85be3: and edx, ecx
    rdx = t211;

    // 0x180d85beb: lea edx, [rax + 0x30]
    rdx = t212;

    // 0x180d85bee: and edx, ecx
    rdx = t213;

    // 0x180d85bf0: mov rsi, rax
    rsi = v13314;

    // 0x180d85bf3: mov rdi, rax
    rdi = v13314;

    // 0x180d85bf6: shr rsi, 0x15
    rsi = t214;

    // 0x180d85bfa: mov eax, esi
    rax = t215;

    // 0x180d85c03: and eax, ecx
    rax = t216;

    // 0x180d85c15: setb cl
    rcx = t217;

    // 0x180d85c18: add esi, ecx
    rsi = t218;

    // 0x180d85c1a: mov rax, rsi
    rax = v13405;

    // 0x180d85c1d: shl rax, 0x15
    rax = t219;

    // 0x180d85c21: or rax, rdx
    rax = t220;

    // 0x180d85c24: mov r9, rdi
    r9 = v13347;

    // 0x180d85c27: mov r8, rdi
    r8 = v13347;

    // 0x180d85c2a: shr r9, 0x2a
    r9 = t221;

    // 0x180d85c2e: mov edx, r9d
    rdx = t222;

    // 0x180d85c38: and edx, ebx
    rdx = t223;

    // 0x180d85c48: sete dl
    rdx = t224;

    // 0x180d85c4b: and edx, ecx
    rdx = t225;

    // 0x180d85c4d: add edx, r9d
    rdx = t226;

    // 0x180d85c50: mov edi, edx
    rdi = t226;

    // 0x180d85c52: or edi, esi
    rdi = t227;

    // 0x180d85c54: shl rdx, 0x2a
    rdx = t228;

    // 0x180d85c62: and rax, rsi
    rax = t229;

    // 0x180d85c65: or rax, rdx
    rax = t230;

    // 0x180d85c68: mov rsi, r8
    rsi = v13431;

    // 0x180d85c6b: shr rsi, 0x3f
    rsi = t231;

    // 0x180d85c7c: sete dl
    rdx = t232;

    // 0x180d85c7f: and cl, dl
    rcx = t233;

    // 0x180d85c81: xor cl, sil
    rcx = t234;

    // 0x180d85c84: movzx ecx, cl
    rcx = t235;

    // 0x180d85c87: shl rcx, 0x3f
    rcx = t236;

    // 0x180d85c8b: btr rax, 0x3f
    rax = t237;

    // 0x180d85c90: or rax, rcx
    rax = t238;

    // 0x180d85c9a: sub rcx, rax
    rcx = t239;

    // 0x180d85cbd: mov rcx, rax
    rcx = v13617;

    // 0x180d85d01: mov r8, r15
    r8 = v13680;

    // 0x180d85d1b: mov rax, r11
    rax = v13613;

    // 0x180d85d4a: or rsi, rdx
    rsi = v13715;

    // 0x180d85d67: mov r9, r11
    r9 = v13613;

    // 0x180d85dc0: or rsi, rdi
    rsi = v14003;

    // 0x180d85dc7: mov r15, qword ptr [rbp - 0x140]
    r15 = v13680;

    // 0x180d85dce: mov rdi, r15
    rdi = v14033;

    // 0x180d85e25: btr rsi, 0x3f
    rsi = v14019;

    // 0x180d85e2a: or rsi, rax
    rsi = v14181;

    // 0x180d85e37: mov rdx, rsi
    rdx = v14191;

    // 0x180d85e3a: mov rdi, rsi
    rdi = v14191;

    // 0x180d85e3d: xor rdx, rax
    rdx = v14198;

    // 0x180d85e44: mov r8, rdx
    r8 = v14211;

    // 0x180d85e4b: mov r10, qword ptr [rbp - 0x18]
    r10 = v11039;

    // 0x180d85e58: mov rsi, rdx
    rsi = v14211;

    // 0x180d85e69: mov r11, rsi
    r11 = v14263;

    // 0x180d85e76: mov rsi, rdi
    rsi = v14202;

    // 0x180d85e79: mov r9, rdi
    r9 = v14202;

    // 0x180d85e7c: xor rsi, rdx
    rsi = v14272;

    // 0x180d85e83: mov r8, rsi
    r8 = v14285;

    // 0x180d85e8a: mov rdi, rsi
    rdi = v14285;

    // 0x180d85ec9: mov rsi, r9
    rsi = v14276;

    // 0x180d85ed3: xor rsi, rax
    rsi = v14369;

    // 0x180d85eda: mov r8, rsi
    r8 = v14391;

    // 0x180d85ee1: mov rdi, rsi
    rdi = v14391;

    // 0x180d85f1e: or rcx, rdx
    rcx = v14349;

    // 0x180d85f2e: mov rsi, r9
    rsi = v14276;

    // 0x180d85f31: xor rsi, rdx
    rsi = v14502;

    // 0x180d85f38: mov r8, rsi
    r8 = v14513;

    // 0x180d85f3f: mov rdi, rsi
    rdi = v14513;

    // 0x180d85f7a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v13659;

    // 0x180d85f81: imul rdx, rcx
    rdx = v14605;

    // 0x180d85f85: mov r8, rcx
    r8 = v14598;

    // 0x180d85f88: mov rax, qword ptr [rbp - 0x60]
    rax = v10976;

    // 0x180d85f93: mov r14, qword ptr [rbp - 0x70]
    r14 = v12908;

    // 0x180d85fb7: lea rdx, [rcx + r12]
    rdx = v14645;

    // 0x180d85fbb: imul rdx, r8
    rdx = v14647;

    // 0x180d85fc6: add rcx, r11
    rcx = v14653;

    // 0x180d85fcc: mov rbx, r15
    rbx = v14033;

    // 0x180d85fcf: add rdx, r15
    rdx = v14649;

    // 0x180d85ff3: mov r13, qword ptr [rbp - 0x180]
    r13 = v13617;

    // 0x180d85ffe: imul rdx, r8
    rdx = v14713;

    // 0x180d86002: mov r9, qword ptr [rbp - 0x68]
    r9 = v10932;

    // 0x180d8601a: add rax, rcx
    rax = v14745;

    // 0x180d86044: mov r10, qword ptr [rbp - 0x178]
    r10 = v13735;

    // 0x180d8604f: mov rax, rsi
    rax = v14810;

    // 0x180d86056: or rax, rdx
    rax = v14784;

    // 0x180d86081: or rax, rdx
    rax = v14877;

    // 0x180d8609c: btr rax, 0x3f
    rax = v14884;

    // 0x180d860a1: or rax, rcx
    rax = v14924;

    // 0x180d860a4: mov rcx, r12
    rcx = v14645;

    // 0x180d860ae: imul rcx, r8
    rcx = v14935;

    // 0x180d860b2: mov rdx, r11
    rdx = v14653;

    // 0x180d860c6: mov rax, qword ptr [rbp - 0xe0]
    rax = v12859;

    // 0x180d860cd: mov rcx, r13
    rcx = v14711;

    // 0x180d860d6: imul rcx, r8
    rcx = v14999;

    // 0x180d860f0: mov r14, qword ptr [rbp - 0x58]
    r14 = v12937;

    // 0x180d8610a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v12552;

    // 0x180d86119: or rax, rcx
    rax = v15069;

    // 0x180d86123: mov r9, qword ptr [rbp - 0x78]
    r9 = v12631;

    // 0x180d86142: or rax, rcx
    rax = v15154;

    // 0x180d8614c: mov rsi, r13
    rsi = v15168;

    // 0x180d86152: mov r11, qword ptr [rbp - 0x28]
    r11 = v12705;

    // 0x180d86164: add rax, rsi
    rax = v15161;

    // 0x180d8616e: sub r8, rsi
    r8 = v15188;

    // 0x180d86171: mov rax, qword ptr [rbp - 0x150]
    rax = v10757;

    // 0x180d86182: imul r8, rax
    r8 = v15215;

    // 0x180d86186: mov rax, qword ptr [rbp - 0x18]
    rax = v11039;

    // 0x180d861a1: mov rcx, r10
    rcx = v14808;

    // 0x180d861a6: mov r10, rcx
    r10 = v15302;

    // 0x180d861ad: or r10, rbx
    r10 = v15276;

    // 0x180d861da: or r10, rbx
    r10 = v15375;

    // 0x180d861f9: btr r10, 0x3f
    r10 = v15382;

    // 0x180d861fe: or r10, rsi
    r10 = v15422;

    // 0x180d86201: mov r15, r13
    r15 = v15168;

    // 0x180d86207: imul r15, qword ptr [rbp - 0x40]
    r15 = v15433;

    // 0x180d8620c: mov rcx, r14
    rcx = v15052;

    // 0x180d8622b: or rbx, rsi
    rbx = v15451;

    // 0x180d8623b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v15196;

    // 0x180d8625a: or rbx, rax
    rbx = v15534;

    // 0x180d86260: mov rax, r13
    rax = v15168;

    // 0x180d86263: mov r14, r13
    r14 = v15168;

    // 0x180d86270: add rbx, rax
    rbx = v15572;

    // 0x180d86273: mov r13, qword ptr [rbp - 0x70]
    r13 = v12908;

    // 0x180d8627b: mov rdx, rcx
    rdx = v15445;

    // 0x180d86295: mov rax, qword ptr [rbp - 0x10]
    rax = v12939;

    // 0x180d8629d: mov rax, r10
    rax = v15628;

    // 0x180d862a4: or rax, rcx
    rax = v15602;

    // 0x180d862b5: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v13029;

    // 0x180d862d3: add rax, rcx
    rax = v15695;

    // 0x180d862d6: sub rax, rbx
    rax = v15703;

    // 0x180d862d9: add rbx, r15
    rbx = v15548;

    // 0x180d862e6: mov r9, qword ptr [rbp - 0x18]
    r9 = v11039;

    // 0x180d862ed: mov r10, qword ptr [rbp - 0x60]
    r10 = v15039;

    // 0x180d86305: mov rcx, rdx
    rcx = v15594;

    // 0x180d8630b: sub rcx, rsi
    rcx = v15764;

    // 0x180d8630e: mov r12, qword ptr [rbp - 0x50]
    r12 = v12819;

    // 0x180d86316: add rcx, rsi
    rcx = v15758;

    // 0x180d86319: add rcx, r10
    rcx = v15738;

    // 0x180d86324: mov r10, qword ptr [rbp - 0x88]
    r10 = v12080;

    // 0x180d8632b: lea eax, [r10 + 0x28]
    rax = t240;

    // 0x180d86334: and eax, esi
    rax = t241;

    // 0x180d8633c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v13349;

    // 0x180d86343: adc edx, 0
    rdx = t242;

    // 0x180d86346: mov ecx, edx
    rcx = t242;

    // 0x180d86348: shl rdx, 0x15
    rdx = t243;

    // 0x180d8634c: or rdx, rax
    rdx = t244;

    // 0x180d8634f: and ecx, esi
    rcx = t245;

    // 0x180d8635c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v13433;

    // 0x180d86363: adc ecx, 0
    rcx = t246;

    // 0x180d86366: mov eax, ecx
    rax = t246;

    // 0x180d86368: shl rcx, 0x2a
    rcx = t247;

    // 0x180d86376: and rdx, rsi
    rdx = t248;

    // 0x180d86379: or rdx, rcx
    rdx = t249;

    // 0x180d8637c: and eax, edi
    rax = t250;

    // 0x180d86384: seta al
    rax = t251;

    // 0x180d86387: xor al, byte ptr [rbp - 0x198]
    rax = t252;

    // 0x180d8638d: movzx eax, al
    rax = t253;

    // 0x180d86390: shl rax, 0x3f
    rax = t254;

    // 0x180d86394: btr rdx, 0x3f
    rdx = t255;

    // 0x180d86399: or rdx, rax
    rdx = t256;

    // 0x180d8639c: mov r15, r14
    r15 = v15558;

    // 0x180d8639f: mov rdi, r14
    rdi = v15558;

    // 0x180d863a2: sub rdi, rdx
    rdi = t257;

    // 0x180d863a5: imul rdi, qword ptr [rbp - 0x40]
    rdi = v15971;

    // 0x180d863aa: add rdi, rdx
    rdi = t258;

    // 0x180d863b4: mov rax, r14
    rax = v15991;

    // 0x180d863b7: sub rax, rdi
    rax = t259;

    // 0x180d863c3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v15054;

    // 0x180d863cf: mov rbx, rcx
    rbx = v16011;

    // 0x180d863d2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12939;

    // 0x180d863e1: or rdx, rbx
    rdx = v16026;

    // 0x180d86407: add rdx, rcx
    rdx = v16095;

    // 0x180d86412: mov r11, r9
    r11 = v15729;

    // 0x180d86431: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12552;

    // 0x180d8643e: or rdx, r8
    rdx = v16147;

    // 0x180d86447: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12631;

    // 0x180d86463: or rdx, rcx
    rdx = v16224;

    // 0x180d86466: mov rcx, r15
    rcx = v15967;

    // 0x180d8646c: mov r14, qword ptr [rbp - 0x28]
    r14 = v12705;

    // 0x180d86474: sub rdx, rdi
    rdx = t260;

    // 0x180d86477: add rdx, rcx
    rdx = v16254;

    // 0x180d86487: mov r8, r10
    r8 = v15817;

    // 0x180d8648a: sub r8, rdi
    r8 = t261;

    // 0x180d8648d: add r8, rcx
    r8 = t262;

    // 0x180d86490: mov rcx, qword ptr [rax + rdi]
    rcx = v15794;

    // 0x180d86498: add rdi, rdx
    rdi = v15983;

    // 0x180d8649b: sub r8, rdx
    r8 = v16289;

    // 0x180d864a8: add r9, r8
    r9 = t263;

    // 0x180d864bb: mov r8, rcx
    r8 = v16297;

    // 0x180d864ce: mov rax, r8
    rax = v16370;

    // 0x180d864d8: mov r10, rcx
    r10 = v16297;

    // 0x180d86528: mov r8, rax
    r8 = v16459;

    // 0x180d8655f: mov rcx, rax
    rcx = v16547;

    // 0x180d86569: mov rax, qword ptr [rbp - 0x58]
    rax = v12937;

    // 0x180d8656d: mov r15, rax
    r15 = v16580;

    // 0x180d86573: sub r15, rcx
    r15 = v16584;

    // 0x180d86576: add rcx, r8
    rcx = v16510;

    // 0x180d8657d: add r15, rcx
    r15 = v16600;

    // 0x180d8658f: mov rax, qword ptr [rbp - 0x38]
    rax = v12552;

    // 0x180d8659d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16111;

    // 0x180d865ae: or rax, rcx
    rax = v16624;

    // 0x180d865b4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12631;

    // 0x180d865d0: or rax, rcx
    rax = v16701;

    // 0x180d865ec: mov rcx, rsi
    rcx = v16649;

    // 0x180d865f2: sub rcx, rdx
    rcx = v16762;

    // 0x180d865f5: imul rcx, qword ptr [rbp - 0x68]
    rcx = v16770;

    // 0x180d8660f: mov r12, r11
    r12 = v16126;

    // 0x180d8663a: mov rbx, qword ptr [rbp - 0x138]
    rbx = v14276;

    // 0x180d86641: xor rbx, rdx
    rbx = v16862;

    // 0x180d86648: mov r8, rbx
    r8 = v16873;

    // 0x180d8664f: mov r10, rbx
    r10 = v16873;

    // 0x180d8667e: mov r9, qword ptr [rbp - 0xd8]
    r9 = v14767;

    // 0x180d86685: mov r11, r9
    r11 = v16939;

    // 0x180d8668f: mov r8, r11
    r8 = v16950;

    // 0x180d86696: mov rdx, r11
    rdx = v16950;

    // 0x180d866c3: mov r11, r9
    r11 = v16939;

    // 0x180d866cd: mov r8, r11
    r8 = v17015;

    // 0x180d866d4: mov rsi, r11
    rsi = v17015;

    // 0x180d86704: mov r11, r9
    r11 = v16939;

    // 0x180d8670e: mov r8, r11
    r8 = v17086;

    // 0x180d86715: mov rbx, r11
    rbx = v17086;

    // 0x180d8673b: imul rdi, qword ptr [rbp - 0x40]
    rdi = v16985;

    // 0x180d86752: mov r11, r9
    r11 = v16939;

    // 0x180d8675c: mov r8, r11
    r8 = v17177;

    // 0x180d86763: mov rbx, r11
    rbx = v17177;

    // 0x180d86798: mov rcx, r9
    rcx = v16939;

    // 0x180d867a2: mov r8, rcx
    r8 = v17258;

    // 0x180d867a9: mov r9, rcx
    r9 = v17258;

    // 0x180d867ac: mov r11, rcx
    r11 = v17258;

    // 0x180d867cf: mov rcx, r9
    rcx = v17322;

    // 0x180d867f0: mov r14, qword ptr [rbp - 0x58]
    r14 = v12937;

    // 0x180d867f4: mov r9, r14
    r9 = v17366;

    // 0x180d867f7: xor r9, rdx
    r9 = v17364;

    // 0x180d867fe: mov r8, r9
    r8 = v17377;

    // 0x180d86805: mov rax, r9
    rax = v17377;

    // 0x180d86818: add rsi, rdi
    rsi = v17146;

    // 0x180d86845: mov rcx, rax
    rcx = v17431;

    // 0x180d8684b: sub rcx, rdi
    rcx = v17465;

    // 0x180d86867: mov r10, qword ptr [rbp - 0x28]
    r10 = v12705;

    // 0x180d8686b: mov rax, qword ptr [rbp - 0x70]
    rax = v12908;

    // 0x180d8688c: mov r9, r14
    r9 = v17366;

    // 0x180d8688f: xor r9, rdx
    r9 = v17549;

    // 0x180d86896: mov r8, r9
    r8 = v17560;

    // 0x180d8689d: mov r15, r9
    r15 = v17560;

    // 0x180d868c2: mov rcx, r15
    rcx = v17604;

    // 0x180d868c8: sub rcx, rdi
    rcx = v17628;

    // 0x180d868cb: sub rcx, rbx
    rcx = v17636;

    // 0x180d868ea: lea r11, [r9 + rsi]
    r11 = v17412;

    // 0x180d868ee: add r11, rdx
    r11 = v17677;

    // 0x180d868fb: xor r14, r15
    r14 = v17687;

    // 0x180d86902: mov r8, r14
    r8 = v17696;

    // 0x180d86909: mov rax, r14
    rax = v17696;

    // 0x180d8693a: mov r11, rax
    r11 = v17750;

    // 0x180d86940: sub r11, rdi
    r11 = v17770;

    // 0x180d86943: sub r11, rbx
    r11 = v17778;

    // 0x180d8694e: mov rbx, rax
    rbx = v17794;

    // 0x180d86951: sub r11, rdx
    r11 = v17786;

    // 0x180d86954: sub r11, rcx
    r11 = v17802;

    // 0x180d8696b: add rsi, r9
    rsi = v17828;

    // 0x180d8696e: add rsi, rdx
    rsi = v17836;

    // 0x180d86971: add rsi, rcx
    rsi = v17844;

    // 0x180d86981: mov r10, rax
    r10 = v17862;

    // 0x180d86996: mov rax, qword ptr [rbp - 0x138]
    rax = v14276;

    // 0x180d8699d: mov r9, rax
    r9 = v17878;

    // 0x180d869a0: xor r9, rdx
    r9 = v17876;

    // 0x180d869a7: mov rdi, r9
    rdi = v17889;

    // 0x180d869ae: mov rsi, r9
    rsi = v17889;

    // 0x180d869bc: add r10, r8
    r10 = v17870;

    // 0x180d869d0: xor rax, r8
    rax = v17948;

    // 0x180d869d7: mov rdi, rax
    rdi = v17957;

    // 0x180d869de: mov r9, rax
    r9 = v17957;

    // 0x180d86a1b: mov rax, qword ptr [rbp - 0x18]
    rax = v11039;

    // 0x180d86a24: mov rax, qword ptr [rbp - 0x90]
    rax = v10851;

    // 0x180d86a3b: mov rdx, rax
    rdx = v18055;

    // 0x180d86a4e: mov r11, rcx
    r11 = v18034;

    // 0x180d86a71: mov r14, rax
    r14 = v18055;

    // 0x180d86a7e: mov r12, rcx
    r12 = v18034;

    // 0x180d86af7: btr rdx, 0x3f
    rdx = v18272;

    // 0x180d86afc: or rdx, rcx
    rdx = v18371;

    // 0x180d86b0e: mov rax, qword ptr [rbp - 0x140]
    rax = v13680;

    // 0x180d86b15: add rax, r13
    rax = v18382;

    // 0x180d86b18: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14611;

    // 0x180d86b1c: mov r15, qword ptr [rbp - 0x48]
    r15 = v17293;

    // 0x180d86b20: or rdi, r15
    rdi = v18396;

    // 0x180d86b23: imul rdi, rax
    rdi = v18388;

    // 0x180d86b27: add r13, qword ptr [rbp - 0xa0]
    r13 = v18382;

    // 0x180d86b2e: mov r12, rbx
    r12 = v17800;

    // 0x180d86b31: mov rcx, rbx
    rcx = v17800;

    // 0x180d86b34: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v11445;

    // 0x180d86b3b: or rcx, rbx
    rcx = v18423;

    // 0x180d86b3e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v17504;

    // 0x180d86b42: or rsi, qword ptr [rbp - 0x10]
    rsi = v17531;

    // 0x180d86b46: mov r14, qword ptr [rbp - 0x100]
    r14 = v12231;

    // 0x180d86b4d: or rcx, r14
    rcx = v18441;

    // 0x180d86b50: or rcx, rsi
    rcx = v18434;

    // 0x180d86b5a: mov r9, qword ptr [rbp - 0x98]
    r9 = v14473;

    // 0x180d86b61: or rcx, r9
    rcx = v18469;

    // 0x180d86b64: mov rax, qword ptr [rbp - 0x1c0]
    rax = v14356;

    // 0x180d86b6b: or rcx, rax
    rcx = v18478;

    // 0x180d86b6e: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v14581;

    // 0x180d86b75: or rcx, r11
    rcx = v18487;

    // 0x180d86b78: or rcx, r15
    rcx = v18398;

    // 0x180d86b7b: mov r10, qword ptr [rbp - 0x108]
    r10 = v12015;

    // 0x180d86b82: sub r10, rdx
    r10 = t264;

    // 0x180d86b89: add r10, rdx
    r10 = v18373;

    // 0x180d86b93: or r9, rax
    r9 = v18478;

    // 0x180d86b96: or r9, r11
    r9 = v18487;

    // 0x180d86b99: mov rax, qword ptr [rbp - 0x1f0]
    rax = v12041;

    // 0x180d86ba0: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v12119;

    // 0x180d86ba7: sub rax, r11
    rax = t265;

    // 0x180d86baa: or r9, r15
    r9 = v18398;

    // 0x180d86bad: mov rcx, r9
    rcx = v18562;

    // 0x180d86bbb: add r11, rcx
    r11 = v18552;

    // 0x180d86bbe: mov r10, qword ptr [rbp - 0x110]
    r10 = v12132;

    // 0x180d86bc5: sub r10, r11
    r10 = t266;

    // 0x180d86bcc: add rcx, r10
    rcx = v18604;

    // 0x180d86bcf: sub rax, rcx
    rax = v18554;

    // 0x180d86bdc: mov r15, qword ptr [rbp - 0x18]
    r15 = v11039;

    // 0x180d86be3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12080;

    // 0x180d86bea: sub rdx, r11
    rdx = t267;

    // 0x180d86bed: add rdx, rcx
    rdx = t268;

    // 0x180d86bf0: mov rcx, rax
    rcx = v18616;

    // 0x180d86bf7: sub rdx, r10
    rdx = v18645;

    // 0x180d86bfa: sub rdx, rcx
    rdx = v18659;

    // 0x180d86bfd: mov r8, rdx
    r8 = v18667;

    // 0x180d86c0a: add rdx, r8
    rdx = t269;

    // 0x180d86c0d: add r10, r11
    r10 = v18586;

    // 0x180d86c10: sub rax, rcx
    rax = v18616;

    // 0x180d86c13: add r10, rcx
    r10 = v18687;

    // 0x180d86c1a: sub rax, rdx
    rax = v18695;

    // 0x180d86c1d: add r10, rdx
    r10 = v18703;

    // 0x180d86c24: add r10, rax
    r10 = v18723;

    // 0x180d86c2e: mov rax, qword ptr [rbp - 0x200]
    rax = v12054;

    // 0x180d86c35: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v12067;

    // 0x180d86c3c: sub rax, r10
    rax = t270;

    // 0x180d86c50: add r10, r9
    r10 = v18756;

    // 0x180d86c53: sub rdx, r10
    rdx = t271;

    // 0x180d86c56: mov r11, r10
    r11 = v18779;

    // 0x180d86c63: add r10, rdx
    r10 = t272;

    // 0x180d86c6a: add r9, r10
    r9 = v18807;

    // 0x180d86c6d: sub rax, r9
    rax = v18758;

    // 0x180d86c81: sub rcx, r11
    rcx = t273;

    // 0x180d86c84: sub rcx, r10
    rcx = v18840;

    // 0x180d86c87: sub rcx, rax
    rcx = v18848;

    // 0x180d86c94: add rdx, rcx
    rdx = t274;

    // 0x180d86c97: mov rcx, r14
    rcx = v18441;

    // 0x180d86ca1: or rcx, r12
    rcx = v18419;

    // 0x180d86ca8: add r10, r11
    r10 = v18795;

    // 0x180d86cab: add r10, rax
    r10 = v18898;

    // 0x180d86cae: add r10, rdx
    r10 = v18906;

    // 0x180d86cc3: add r13, rcx
    r13 = v18928;

    // 0x180d86cc6: mov rdx, qword ptr [rbp - 0x238]
    rdx = v11276;

    // 0x180d86cd4: mov rdi, qword ptr [rbp - 0x218]
    rdi = v12106;

    // 0x180d86cdb: mov r8, qword ptr [rbp - 0x58]
    r8 = v12937;

    // 0x180d86cdf: sub rdi, r8
    rdi = v18953;

    // 0x180d86ce2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17531;

    // 0x180d86ce6: or rcx, r12
    rcx = v18419;

    // 0x180d86ced: mov rax, rcx
    rax = v18967;

    // 0x180d86cf0: or rax, r14
    rax = v18441;

    // 0x180d86cf3: mov r11, r14
    r11 = v18441;

    // 0x180d86cfb: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10757;

    // 0x180d86d0c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16717;

    // 0x180d86d10: mov r9, qword ptr [rbp - 0xe8]
    r9 = v16745;

    // 0x180d86d17: lea r14, [r9 + rdx]
    r14 = v19016;

    // 0x180d86d26: or rcx, rax
    rcx = v19038;

    // 0x180d86d29: imul rcx, rdi
    rcx = v18957;

    // 0x180d86d2d: mov r9, rcx
    r9 = v19047;

    // 0x180d86d30: mov rcx, qword ptr [rbp - 0x220]
    rcx = v12145;

    // 0x180d86d37: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v12472;

    // 0x180d86d42: mov rax, qword ptr [rbp - 0x1d8]
    rax = v12451;

    // 0x180d86d50: add rdx, rdi
    rdx = v19057;

    // 0x180d86d53: add rdx, qword ptr [rbp - 0x1e0]
    rdx = v12491;

    // 0x180d86d61: add r9, r8
    r9 = v19051;

    // 0x180d86d6b: mov rdi, qword ptr [rbp - 0x228]
    rdi = v12171;

    // 0x180d86d80: mov rdx, qword ptr [rbp - 0x230]
    rdx = v12158;

    // 0x180d86d9a: mov rdi, rdx
    rdi = v19157;

    // 0x180d86da3: or rax, rsi
    rax = v19000;

    // 0x180d86da6: or rax, qword ptr [rbp - 0x208]
    rax = v19176;

    // 0x180d86dad: or rax, qword ptr [rbp - 0x210]
    rax = v19183;

    // 0x180d86db4: or rax, r11
    rax = v19190;

    // 0x180d86db7: imul rdi, rax
    rdi = v19165;

    // 0x180d86dbb: mul rcx
    rax = v19149;

    // 0x180d86dbe: mov r12, rdx
    r12 = v19209;

    // 0x180d86dc1: add r12, rdi
    r12 = v19204;

    // 0x180d86dc4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v16824;

    // 0x180d86dd7: mov rax, qword ptr [rbp - 0xa8]
    rax = v16843;

    // 0x180d86dea: mov rax, qword ptr [rbp - 0x80]
    rax = v16778;

    // 0x180d86e12: mov r15, qword ptr [rbp - 0xd0]
    r15 = v12028;

    // 0x180d86e29: mov rbx, r15
    rbx = v19300;

    // 0x180d86e36: mov rcx, rdi
    rcx = v19292;

    // 0x180d86e5b: mov rax, r15
    rax = v19300;

    // 0x180d86e68: mov r14, rdi
    r14 = v19292;

    // 0x180d86eac: or rbx, rax
    rbx = v19512;

    // 0x180d86ebd: mov r8, qword ptr [rbp - 0x148]
    r8 = v10303;

    // 0x180d86ec4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v17922;

    // 0x180d86ecb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v18517;

    // 0x180d86ed6: mov rdi, qword ptr [rbp - 0x110]
    rdi = v18735;

    // 0x180d86eef: mov rdi, qword ptr [rbp - 0x90]
    rdi = v19106;

    // 0x180d86efd: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v19087;

    // 0x180d86f0b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v19063;

    // 0x180d86f16: mov rdi, qword ptr [rbp - 0x88]
    rdi = v19227;

    // 0x180d86f4e: btr rbx, 0x3f
    rbx = v19526;

    // 0x180d86f53: or rbx, rax
    rbx = v19744;

    // 0x180d86f70: mov rax, qword ptr [rbp - 0xb0]
    rax = v16547;

    // 0x180d86f7a: lea r12, [rcx + rbx]
    r12 = v19746;

    // 0x180d86f7e: sub rax, rcx
    rax = v19773;

    // 0x180d86f8f: mov r9, qword ptr [rbp - 0x48]
    r9 = v17293;

    // 0x180d86f97: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v17431;

    // 0x180d86f9e: sub rsi, rdx
    rsi = v19807;

    // 0x180d86fae: mov r15, qword ptr [rbp - 0x28]
    r15 = v17504;

    // 0x180d86fb6: add rcx, rdx
    rcx = v19803;

    // 0x180d86fb9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v17604;

    // 0x180d86fbd: sub rdx, rcx
    rdx = v19841;

    // 0x180d86fcd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v17531;

    // 0x180d86fd5: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v17750;

    // 0x180d86fdc: sub rdx, rcx
    rdx = v19867;

    // 0x180d86fdf: sub rdx, rsi
    rdx = v19869;

    // 0x180d86ff9: mov r13, qword ptr [rbp - 0x40]
    r13 = v14611;

    // 0x180d86ffd: imul rdx, r13
    rdx = v19895;

    // 0x180d87012: mov r10, qword ptr [rbp - 0xc8]
    r10 = v11445;

    // 0x180d8701d: sub rdx, r8
    rdx = v19899;

    // 0x180d87031: sub rdx, r9
    rdx = v19923;

    // 0x180d87045: sub rdx, r10
    rdx = v19945;

    // 0x180d87059: sub rdx, r11
    rdx = v19967;

    // 0x180d87071: sub rdx, rbx
    rdx = v19989;

    // 0x180d87081: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12231;

    // 0x180d87090: or rdx, r15
    rdx = v19827;

    // 0x180d87093: or rdx, qword ptr [rbp - 0x18]
    rdx = v18967;

    // 0x180d87097: mov r15, qword ptr [rbp - 0x58]
    r15 = v12937;

    // 0x180d8709e: add r12, rax
    r12 = v19781;

    // 0x180d870a1: sub r15, rax
    r15 = v20055;

    // 0x180d870a8: add r15, r12
    r15 = v20063;

    // 0x180d870ab: mov r12, qword ptr [rbp - 0x148]
    r12 = v10303;

    // 0x180d870ba: mov rdx, qword ptr [rbp - 0x268]
    rdx = v12197;

    // 0x180d870c1: mov r15, qword ptr [rbp - 0x248]
    r15 = v12430;

    // 0x180d870cc: mov rax, qword ptr [rbp - 0x240]
    rax = v12409;

    // 0x180d870d6: add rdx, r15
    rdx = v20108;

    // 0x180d870d9: add rdx, qword ptr [rbp - 0x250]
    rdx = v12506;

    // 0x180d870f0: add rcx, qword ptr [rbp - 0x158]
    rcx = v12002;

    // 0x180d870f7: add rcx, rsi
    rcx = v20157;

    // 0x180d87107: add rax, rdi
    rax = v20175;

    // 0x180d8711c: imul rax, r13
    rax = v20202;

    // 0x180d87127: add rax, r8
    rax = v20208;

    // 0x180d8712a: add rax, r9
    rax = v20216;

    // 0x180d8712d: add rax, r10
    rax = v20224;

    // 0x180d87130: add rax, r11
    rax = v20232;

    // 0x180d87133: add rax, rbx
    rax = v20240;

    // 0x180d87136: add rax, r14
    rax = v20248;

    // 0x180d87151: pop rbp
    rbp = v10700;

    // 0x1803e6029: mov rsp, r12
    rsp = v20091;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v19577;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19590;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18914;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8691;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8821;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v18936;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v19625;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20083;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801ab428: mov rbx, r9
    rbx = v20336;

    // 0x1801ab42b: mov r11, rdx
    r11 = v20324;

    // 0x1801ab42e: mov rsi, rcx
    rsi = v20322;

    // 0x1801ab43b: imul rdx, rax
    rdx = t275;

    // 0x1801ab43f: mov r13, rdx
    r13 = v20498;

    // 0x1801ab442: shr r13, 0x20
    r13 = t276;

    // 0x1801ab446: mov rcx, rdx
    rcx = v20498;

    // 0x1801ab449: shr rcx, 0x3c
    rcx = t277;

    // 0x1801ab44d: shr r13, cl
    r13 = t278;

    // 0x1801ab450: xor r13, rdx
    r13 = t279;

    // 0x1801ab453: imul r13, rax
    r13 = t280;

    // 0x1801ab457: xor r13, r11
    r13 = t281;

    // 0x1801ab45a: mov r9, qword ptr [rsi]
    r9 = t282;

    // 0x1801ab45d: mov r12, qword ptr [rsi + 8]
    r12 = t283;

    // 0x1801ab461: mov r15, rbx
    r15 = v20490;

    // 0x1801ab464: sub r12, r9
    r12 = t284;

    // 0x1801ab467: imul eax, r13d, -0x37
    rax = t285;

    // 0x1801ab46b: xor al, 0x51
    rax = t286;

    // 0x1801ab46d: mov ecx, eax
    rcx = t287;

    // 0x1801ab46f: sar r12, cl
    r12 = t288;

    // 0x1801ab472: sub r15, r9
    r15 = t289;

    // 0x1801ab47f: imul rcx, r13
    rcx = t290;

    // 0x1801ab48d: xor rdx, rcx
    rdx = t291;

    // 0x1801ab490: mov r10, qword ptr [rsi + 0x10]
    r10 = t292;

    // 0x1801ab494: sub r10, r9
    r10 = t293;

    // 0x1801ab497: mov ecx, eax
    rcx = t294;

    // 0x1801ab499: sar r10, cl
    r10 = t295;

    // 0x1801ab49c: mov rbp, r10
    rbp = v20617;

    // 0x1801ab49f: mov ecx, edx
    rcx = t296;

    // 0x1801ab4a1: shr rbp, cl
    rbp = t297;

    // 0x1801ab4a4: add r12, rdx
    r12 = t298;

    // 0x1801ab4b1: imul rcx, r13
    rcx = t299;

    // 0x1801ab4bf: xor rdx, rcx
    rdx = t300;

    // 0x1801ab4c2: mov rcx, rdx
    rcx = v20652;

    // 0x1801ab4c5: sub rcx, rbp
    rcx = t301;

    // 0x1801ab4c8: add rbp, r10
    rbp = t302;

    // 0x1801ab4ce: cmovbe rbp, r12
    rbp = t303;

    // 0x1801ab4d5: cmova rbp, rdx
    rbp = t304;

    // 0x1801ab4d9: mov rdi, r8
    rdi = v20314;

    // 0x1801ab4dc: mov rdx, rbp
    rdx = v20695;

    // 0x1801ab4df: mov ecx, eax
    rcx = t305;

    // 0x1801ab4e1: shl rdx, cl
    rdx = t306;

    // 0x1801ab4ee: imul rax, r13
    rax = t307;

    // 0x1801ab501: xor rcx, r11
    rcx = t308;

    // 0x1801ab504: xor rcx, rax
    rcx = t309;

    // 0x1801ab511: imul rax, r13
    rax = t310;

    // 0x1801ab51c: sub r8, rax
    r8 = t311;

    // 0x1801ab51f: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee7f = t319;
    *(uint8_t*)0x7fff001fee7e = t320;
    *(uint8_t*)0x7fff001fee7d = t321;
    *(uint8_t*)0x7fff001fee7c = t322;
    *(uint8_t*)0x7fff001fee7b = t323;
    *(uint8_t*)0x7fff001fee7a = t324;
    *(uint8_t*)0x7fff001fee79 = t325;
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
    *(uint8_t*)0x7fff001fee27 = t326;
    *(uint8_t*)0x7fff001fee26 = t327;
    *(uint8_t*)0x7fff001fee25 = t328;
    *(uint8_t*)0x7fff001fee24 = t329;
    *(uint8_t*)0x7fff001fee23 = t330;
    *(uint8_t*)0x7fff001fee22 = t331;
    *(uint8_t*)0x7fff001fee21 = t332;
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
    *(uint8_t*)0x7fff001feebf = t333;
    *(uint8_t*)0x7fff001feebe = t334;
    *(uint8_t*)0x7fff001feebd = t335;
    *(uint8_t*)0x7fff001feebc = t336;
    *(uint8_t*)0x7fff001feebb = t337;
    *(uint8_t*)0x7fff001feeba = t338;
    *(uint8_t*)0x7fff001feeb9 = t339;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t340;
    *(uint8_t*)0x7fff001feec6 = t341;
    *(uint8_t*)0x7fff001feec5 = t342;
    *(uint8_t*)0x7fff001feec4 = t343;
    *(uint8_t*)0x7fff001feec3 = t344;
    *(uint8_t*)0x7fff001feec2 = t345;
    *(uint8_t*)0x7fff001feec1 = t346;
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
    *(uint8_t*)0x7fff001feee7 = t347;
    *(uint8_t*)0x7fff001feee6 = t348;
    *(uint8_t*)0x7fff001feee5 = t349;
    *(uint8_t*)0x7fff001feee4 = t350;
    *(uint8_t*)0x7fff001feee3 = t351;
    *(uint8_t*)0x7fff001feee2 = t352;
    *(uint8_t*)0x7fff001feee1 = t353;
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
    *(uint8_t*)0x7fff001feeff = t354;
    *(uint8_t*)0x7fff001feefe = t355;
    *(uint8_t*)0x7fff001feefd = t356;
    *(uint8_t*)0x7fff001feefc = t357;
    *(uint8_t*)0x7fff001feefb = t358;
    *(uint8_t*)0x7fff001feefa = t359;
    *(uint8_t*)0x7fff001feef9 = t360;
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
    *(uint8_t*)0x7fff001fef0f = t361;
    *(uint8_t*)0x7fff001fef0e = t362;
    *(uint8_t*)0x7fff001fef0d = t363;
    *(uint8_t*)0x7fff001fef0c = t364;
    *(uint8_t*)0x7fff001fef0b = t365;
    *(uint8_t*)0x7fff001fef0a = t366;
    *(uint8_t*)0x7fff001fef09 = t367;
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
    *(uint8_t*)0x7fff001fef37 = t368;
    *(uint8_t*)0x7fff001fef36 = t369;
    *(uint8_t*)0x7fff001fef35 = t370;
    *(uint8_t*)0x7fff001fef34 = t371;
    *(uint8_t*)0x7fff001fef33 = t372;
    *(uint8_t*)0x7fff001fef32 = t373;
    *(uint8_t*)0x7fff001fef31 = t374;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef7f = t382;
    *(uint8_t*)0x7fff001fef7e = t383;
    *(uint8_t*)0x7fff001fef7d = t384;
    *(uint8_t*)0x7fff001fef7c = t385;
    *(uint8_t*)0x7fff001fef7b = t386;
    *(uint8_t*)0x7fff001fef7a = t387;
    *(uint8_t*)0x7fff001fef79 = t388;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t389;
    *(uint8_t*)0x7fff001fefbe = t390;
    *(uint8_t*)0x7fff001fefbd = t391;
    *(uint8_t*)0x7fff001fefbc = t392;
    *(uint8_t*)0x7fff001fefbb = t393;
    *(uint8_t*)0x7fff001fefba = t394;
    *(uint8_t*)0x7fff001fefb9 = t395;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e7035: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815eaaa7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815eaab8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180db7035: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180db7048: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t396;
    *(uint8_t*)0x7fff001fed76 = t397;
    *(uint8_t*)0x7fff001fed75 = t398;
    *(uint8_t*)0x7fff001fed74 = t399;
    *(uint8_t*)0x7fff001fed73 = t400;
    *(uint8_t*)0x7fff001fed72 = t401;
    *(uint8_t*)0x7fff001fed71 = t402;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180db7064: cmp rcx, 0x28
    *(bytes<0>*)<sym> = t403;

    // 0x180db7068: adc edx, 0
    *(bytes<0>*)<sym> = t404;

    // 0x180db7075: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t405;
    *(uint8_t*)0x7fff001fee06 = t406;
    *(uint8_t*)0x7fff001fee05 = t407;
    *(uint8_t*)0x7fff001fee04 = t408;
    *(uint8_t*)0x7fff001fee03 = t409;
    *(uint8_t*)0x7fff001fee02 = t410;
    *(uint8_t*)0x7fff001fee01 = t411;
    *(uint64_t*)0x7fff001fee00 = v2847;

    // 0x180db708d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xea0a019b735baced;

    // 0x180db7093: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2886;

    // 0x180db70a6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xea0a019b735bacee;

    // 0x180db70ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v2916;

    // 0x180db70c7: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v2943;

    // 0x180db70db: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2960;

    // 0x180db70f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2980;

    // 0x180db7106: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3003;

    // 0x180db7117: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3026;

    // 0x180db7121: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2867;

    // 0x180db7132: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3059;

    // 0x180db7141: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t412;
    *(uint8_t*)0x7fff001fec2e = t413;
    *(uint8_t*)0x7fff001fec2d = t414;
    *(uint8_t*)0x7fff001fec2c = t415;
    *(uint8_t*)0x7fff001fec2b = t416;
    *(uint8_t*)0x7fff001fec2a = t417;
    *(uint8_t*)0x7fff001fec29 = t418;
    *(uint64_t*)0x7fff001fec28 = v3080;

    // 0x180db7153: mov qword ptr [rbp - 0x220], rax
    *(uint64_t*)0x7fff001fec10 = v3101;

    // 0x180db7165: mov qword ptr [rbp - 0x218], rax
    *(uint64_t*)0x7fff001fec18 = v3122;

    // 0x180db7189: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x9bc606637b6d173c;

    // 0x180db7192: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3172;

    // 0x180db71a2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb7d63406376ccdb4;

    // 0x180db71a8: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v3204;

    // 0x180db71b9: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb7d63406376ccdb3;

    // 0x180db71cf: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3240;

    // 0x180db71d6: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3242;

    // 0x180db71ea: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3274;

    // 0x180db71fb: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3141;

    // 0x180db7206: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3316;

    // 0x180db720a: cmp rax, rdi
    *(bytes<0>*)<sym> = v3294;

    // 0x180db7219: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3359;

    // 0x180db722a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3387;

    // 0x180db723e: mov eax, r15d
    *(bytes<0>*)<sym> = t419;

    // 0x180db7241: and eax, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x180db7243: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint32_t*)0x7fff001fede8 = v3409;

    // 0x180db7259: lea edi, [r11 + r15]
    *(bytes<0>*)<sym> = t419;

    // 0x180db725d: and edi, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x180db725f: lea edx, [r11 + r15]
    *(bytes<0>*)<sym> = t419;

    // 0x180db7263: add edx, 0x78
    *(bytes<0>*)<sym> = t425;

    // 0x180db7266: and edx, ebx
    *(bytes<0>*)<sym> = t426;

    // 0x180db726f: mov esi, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x180db7275: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t428;
    *(uint8_t*)0x7fff001fedce = t429;
    *(uint8_t*)0x7fff001fedcd = t430;
    *(uint8_t*)0x7fff001fedcc = t431;
    *(uint8_t*)0x7fff001fedcb = t432;
    *(uint8_t*)0x7fff001fedca = t433;
    *(uint8_t*)0x7fff001fedc9 = t434;
    *(uint64_t*)0x7fff001fedc8 = v3472;

    // 0x180db7279: and esi, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x180db727b: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint32_t*)0x7fff001fedf0 = v3495;

    // 0x180db7293: cmp eax, edi
    *(bytes<0>*)<sym> = t439;

    // 0x180db7299: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t440;

    // 0x180db72a2: and edi, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x180db72a6: cmp edx, 0x78
    *(bytes<0>*)<sym> = t442;

    // 0x180db72ac: add esi, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x180db72bf: mov ecx, eax
    *(bytes<0>*)<sym> = t444;

    // 0x180db72c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t445;
    *(uint8_t*)0x7fff001fedc6 = t446;
    *(uint8_t*)0x7fff001fedc5 = t447;
    *(uint8_t*)0x7fff001fedc4 = t448;
    *(uint8_t*)0x7fff001fedc3 = t449;
    *(uint8_t*)0x7fff001fedc2 = t450;
    *(uint8_t*)0x7fff001fedc1 = t451;
    *(uint64_t*)0x7fff001fedc0 = v3612;

    // 0x180db72cd: and ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x180db72cf: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t453;
    *(uint8_t*)0x7fff001fedfa = t454;
    *(uint8_t*)0x7fff001fedf9 = t455;
    *(uint32_t*)0x7fff001fedf8 = v3637;

    // 0x180db72d9: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x180db72e6: cmp r8d, edi
    *(bytes<0>*)<sym> = t456;

    // 0x180db72ef: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t441;

    // 0x180db72fa: mov r14d, edi
    *(bytes<0>*)<sym> = t457;

    // 0x180db72fd: and r14d, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x180db7300: or r14d, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x180db7303: add r14d, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x180db730c: and r8d, eax
    *(bytes<0>*)<sym> = t461;

    // 0x180db7311: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t462;

    // 0x180db731a: and eax, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x180db731c: add eax, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x180db731e: or esi, eax
    *(bytes<0>*)<sym> = t465;

    // 0x180db7337: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t466;
    *(uint8_t*)0x7fff001fed4e = t467;
    *(uint8_t*)0x7fff001fed4d = t468;
    *(uint8_t*)0x7fff001fed4c = t469;
    *(uint8_t*)0x7fff001fed4b = t470;
    *(uint8_t*)0x7fff001fed4a = t471;
    *(uint8_t*)0x7fff001fed49 = t472;
    *(uint64_t*)0x7fff001fed48 = v3402;

    // 0x180db7349: mov ecx, r13d
    *(bytes<0>*)<sym> = t473;

    // 0x180db734c: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t474;
    *(uint8_t*)0x7fff001fed1e = t475;
    *(uint8_t*)0x7fff001fed1d = t476;
    *(uint8_t*)0x7fff001fed1c = t477;
    *(uint8_t*)0x7fff001fed1b = t478;
    *(uint8_t*)0x7fff001fed1a = t479;
    *(uint8_t*)0x7fff001fed19 = t480;
    *(uint64_t*)0x7fff001fed18 = v3837;

    // 0x180db7355: cmp r12d, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x180db7361: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t461;

    // 0x180db7375: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t482;

    // 0x180db7383: movzx eax, bl
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x180db73bc: cmp rcx, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v3993;

    // 0x180db73ed: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4065;

    // 0x180db73fc: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4092;

    // 0x180db740b: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t485;
    *(uint8_t*)0x7fff001fec56 = t486;
    *(uint8_t*)0x7fff001fec55 = t487;
    *(uint8_t*)0x7fff001fec54 = t488;
    *(uint8_t*)0x7fff001fec53 = t489;
    *(uint8_t*)0x7fff001fec52 = t490;
    *(uint8_t*)0x7fff001fec51 = t491;
    *(uint64_t*)0x7fff001fec50 = v4109;

    // 0x180db741f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t492;
    *(uint8_t*)0x7fff001fed6e = t493;
    *(uint8_t*)0x7fff001fed6d = t494;
    *(uint8_t*)0x7fff001fed6c = t495;
    *(uint8_t*)0x7fff001fed6b = t496;
    *(uint8_t*)0x7fff001fed6a = t497;
    *(uint8_t*)0x7fff001fed69 = t498;
    *(uint64_t*)0x7fff001fed68 = v4136;

    // 0x180db7426: lea esi, [r15 + 0x78]
    *(bytes<0>*)<sym> = t499;

    // 0x180db742f: and esi, edx
    *(bytes<0>*)<sym> = t500;

    // 0x180db7431: cmp esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t501;

    // 0x180db7438: adc eax, 0
    *(bytes<0>*)<sym> = t502;

    // 0x180db7444: and ecx, edx
    *(bytes<0>*)<sym> = t503;

    // 0x180db7446: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t504;

    // 0x180db744d: adc eax, 0
    *(bytes<0>*)<sym> = t505;

    // 0x180db7466: and ecx, edx
    *(bytes<0>*)<sym> = t506;

    // 0x180db7468: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = t507;

    // 0x180db7471: movzx eax, al
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x180db7509: cmp r10, rax
    *(bytes<0>*)<sym> = 0x442a72f7ca1b86e8;

    // 0x180db750f: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4467;

    // 0x180db7519: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x180db7529: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v4314;

    // 0x180db756e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcbf7e12cd2441c51;

    // 0x180db7574: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v4591;

    // 0x180db7581: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x180db75cb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x22cccf2586eca63b;

    // 0x180db75d1: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v4703;

    // 0x180db75e0: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180db75eb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4729;

    // 0x180db7649: mov qword ptr [rbp - 0x1a0], rsi
    *(uint64_t*)0x7fff001fec90 = v4833;

    // 0x180db7658: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v4854;

    // 0x180db7666: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t510;

    // 0x180db7669: and eax, 0x7fffffff
    *(bytes<0>*)<sym> = t511;

    // 0x180db767a: cmp eax, 0x10
    *(bytes<0>*)<sym> = t512;

    // 0x180db7680: add edx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x180db7693: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t514;

    // 0x180db76ae: movzx eax, cl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x180db76b8: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t517;
    *(uint8_t*)0x7fff001fed0e = t518;
    *(uint8_t*)0x7fff001fed0d = t519;
    *(uint8_t*)0x7fff001fed0c = t520;
    *(uint8_t*)0x7fff001fed0b = t521;
    *(uint8_t*)0x7fff001fed0a = t522;
    *(uint8_t*)0x7fff001fed09 = t523;
    *(uint64_t*)0x7fff001fed08 = v4988;

    // 0x180db76ee: mov qword ptr [rbp - 0x1e8], rcx
    *(uint64_t*)0x7fff001fec48 = v5047;

    // 0x180db76f9: mov qword ptr [rbp - 0x1f0], rax
    *(uint64_t*)0x7fff001fec40 = v5066;

    // 0x180db7703: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5085;

    // 0x180db770a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5104;

    // 0x180db7726: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180db7738: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5161;

    // 0x180db774a: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v5189;

    // 0x180db7761: mov dword ptr [rbp - 0xfc], eax
    *(uint32_t*)0x7fff001fed34 = 0x4b2e893;

    // 0x180db777e: add eax, 0x88
    *(bytes<0>*)<sym> = t524;

    // 0x180db7788: and eax, edi
    *(bytes<0>*)<sym> = t525;

    // 0x180db778a: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t526;

    // 0x180db7791: adc edx, 0
    *(bytes<0>*)<sym> = t527;

    // 0x180db779d: and esi, edi
    *(bytes<0>*)<sym> = t528;

    // 0x180db77a4: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t529;

    // 0x180db77ab: adc edx, 0
    *(bytes<0>*)<sym> = t530;

    // 0x180db77c4: and esi, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x180db77c6: cmp dword ptr [rbp - 0x38], esi
    *(bytes<0>*)<sym> = t532;

    // 0x180db77cc: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5370;

    // 0x180db77d7: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t533;
    *(uint8_t*)0x7fff001fec6e = t534;
    *(uint8_t*)0x7fff001fec6d = t535;
    *(uint8_t*)0x7fff001fec6c = t536;
    *(uint8_t*)0x7fff001fec6b = t537;
    *(uint8_t*)0x7fff001fec6a = t538;
    *(uint8_t*)0x7fff001fec69 = t539;
    *(uint64_t*)0x7fff001fec68 = v5383;

    // 0x180db77e2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t540;
    *(uint8_t*)0x7fff001fecae = t541;
    *(uint8_t*)0x7fff001fecad = t542;
    *(uint8_t*)0x7fff001fecac = t543;
    *(uint8_t*)0x7fff001fecab = t544;
    *(uint8_t*)0x7fff001fecaa = t545;
    *(uint8_t*)0x7fff001feca9 = t546;
    *(uint64_t*)0x7fff001feca8 = v5396;

    // 0x180db77ed: mov qword ptr [rbp - 0x210], rsi
    *(uint64_t*)0x7fff001fec20 = v5409;

    // 0x180db77fb: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = t547;
    *(uint8_t*)0x7fff001fec76 = t548;
    *(uint8_t*)0x7fff001fec75 = t549;
    *(uint8_t*)0x7fff001fec74 = t550;
    *(uint8_t*)0x7fff001fec73 = t551;
    *(uint8_t*)0x7fff001fec72 = t552;
    *(uint8_t*)0x7fff001fec71 = t553;
    *(uint64_t*)0x7fff001fec70 = v5422;

    // 0x180db7809: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t554;
    *(uint8_t*)0x7fff001fec66 = t555;
    *(uint8_t*)0x7fff001fec65 = t556;
    *(uint8_t*)0x7fff001fec64 = t557;
    *(uint8_t*)0x7fff001fec63 = t558;
    *(uint8_t*)0x7fff001fec62 = t559;
    *(uint8_t*)0x7fff001fec61 = t560;
    *(uint64_t*)0x7fff001fec60 = v5435;

    // 0x180db7817: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t561;
    *(uint8_t*)0x7fff001fec7e = t562;
    *(uint8_t*)0x7fff001fec7d = t563;
    *(uint8_t*)0x7fff001fec7c = t564;
    *(uint8_t*)0x7fff001fec7b = t565;
    *(uint8_t*)0x7fff001fec7a = t566;
    *(uint8_t*)0x7fff001fec79 = t567;
    *(uint64_t*)0x7fff001fec78 = v5448;

    // 0x180db7825: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5461;

    // 0x180db7833: mov qword ptr [rbp - 0x1d8], rsi
    *(uint64_t*)0x7fff001fec58 = v5474;

    // 0x180db7841: mov qword ptr [rbp - 0x200], rsi
    *(uint64_t*)0x7fff001fec30 = v5487;

    // 0x180db784f: mov qword ptr [rbp - 0x1f8], rsi
    *(uint64_t*)0x7fff001fec38 = v5500;

    // 0x180db7876: movzx edx, dl
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x180db7900: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v5694;

    // 0x180db7977: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v5838;

    // 0x180db7986: mov qword ptr [rbp - 0x178], rsi
    *(uint64_t*)0x7fff001fecb8 = v5865;

    // 0x180db799b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5894;

    // 0x180db79a2: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v5913;

    // 0x180db79c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcba6e7c5fdb83bd4;

    // 0x180db79ce: mov dword ptr [rbp - 0x104], edx
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180db79de: mov qword ptr [rbp - 0x1b0], r14
    *(uint64_t*)0x7fff001fec80 = v5517;

    // 0x180db7a17: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x7e9dc7233b852915;

    // 0x180db7a1d: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x180db7a5e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xacd7e798d25b2323;

    // 0x180db7a66: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180db7a9b: mov ecx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x180db7ace: mov ecx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x180db7adf: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6280;

    // 0x180db7af4: cmp r8, rax
    *(bytes<0>*)<sym> = t572;

    // 0x180db7afa: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t573;
    *(uint8_t*)0x7fff001fee2b = t573;

    // 0x180db7b24: mov ecx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x180db7b3d: cmp r9, rax
    *(bytes<0>*)<sym> = t575;

    // 0x180db7b44: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fee2c = t576;
    *(uint8_t*)0x7fff001fee2c = t576;

    // 0x180db7b6c: mov ecx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x180db7b7b: mov edx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x180db7b89: cmp r9, rax
    *(bytes<0>*)<sym> = t579;

    // 0x180db7b8f: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t580;
    *(uint8_t*)0x7fff001fee2d = t580;

    // 0x180db7bcb: movzx edx, dl
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x180db7bd7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6570;

    // 0x180db7c05: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6630;

    // 0x180db7c9f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6660;

    // 0x180db7ca6: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6827;

    // 0x180db7cc4: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v6855;

    // 0x180db7cff: mov qword ptr [rcx + rbx], rbx
    *(uint64_t*)0x7fff001fece0 = v6664;

    // 0x180db7d1c: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x6f;
    *(uint8_t*)0x7fff001fecce = 0xf7;
    *(uint8_t*)0x7fff001feccd = 0x7d;
    *(uint8_t*)0x7fff001feccc = 0x83;
    *(uint8_t*)0x7fff001feccb = 0x93;
    *(uint8_t*)0x7fff001fecca = 0x1;
    *(uint8_t*)0x7fff001fecc9 = 0x1;
    *(uint64_t*)0x7fff001fecc8 = v6963;

    // 0x180db7d29: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6981;

    // 0x180db7d77: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x8e;
    *(uint8_t*)0x7fff001fecd6 = 0xa6;
    *(uint8_t*)0x7fff001fecd5 = 0x3e;
    *(uint8_t*)0x7fff001fecd4 = 0xc1;
    *(uint8_t*)0x7fff001fecd3 = 0x60;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0xcc;
    *(uint64_t*)0x7fff001fecd0 = v7083;

    // 0x180db7dba: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fece0 = v6664;

    // 0x180db7dd3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t583;
    *(uint8_t*)0x7fff001fece6 = t584;
    *(uint8_t*)0x7fff001fece5 = t585;
    *(uint8_t*)0x7fff001fece4 = t586;
    *(uint8_t*)0x7fff001fece3 = t587;
    *(uint8_t*)0x7fff001fece2 = t588;
    *(uint8_t*)0x7fff001fece1 = t589;
    *(uint64_t*)0x7fff001fece0 = v7173;

    // 0x180db7de1: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v7197;

    // 0x180db7df4: mov qword ptr [rbp - 0x158], r15
    *(uint64_t*)0x7fff001fecd8 = v6844;

    // 0x180db7e7c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7389;

    // 0x180db7ea9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7442;

    // 0x180db7ec1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x36c224b7ad6d8e2;

    // 0x180db7f12: movups xmmword ptr [rdx + rcx], xmm1
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffff84b692f32d9f0586;

    // 0x180db7f2c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcb5661dc38b0fdeb;

    // 0x180db7f33: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7590;

    // 0x180db7f7e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcd5d4d3409462975;

    // 0x180db7f86: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180db7fc2: mov word ptr [rcx + rax], dx
    *(uint16_t*)0x7fff001fece0 = 0xe893;

    // 0x180db7fd8: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fece0 = v7766;

    // 0x180db7fe6: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v7790;

    // 0x180db8032: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v7893;

    // 0x180db80b5: mov qword ptr [rax], r15
    *(uint64_t*)0x7fff001fee40 = v7893;

    // 0x180db80b8: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t590;
    *(uint8_t*)0x7fff001fee7e = t591;
    *(uint8_t*)0x7fff001fee7d = t592;
    *(uint8_t*)0x7fff001fee7c = t593;
    *(uint8_t*)0x7fff001fee7b = t594;
    *(uint8_t*)0x7fff001fee7a = t595;
    *(uint8_t*)0x7fff001fee79 = t596;
    *(uint64_t*)0x7fff001fee78 = v8024;

    // 0x180db80cb: add eax, edx
    *(bytes<0>*)<sym> = t597;

    // 0x180db80d2: and eax, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x180db80d6: cmp eax, edx
    *(bytes<0>*)<sym> = t599;

    // 0x180db80df: add esi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x180db80ed: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t601;

    // 0x180db80f6: and edx, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x180db80f8: add edx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t603;

    // 0x180db8108: or esi, edx
    *(bytes<0>*)<sym> = t604;

    // 0x180db8111: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t605;

    // 0x180db8122: movzx ecx, cl
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x180db81bc: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t608;
    *(uint8_t*)0x7fff001feebe = t609;
    *(uint8_t*)0x7fff001feebd = t610;
    *(uint8_t*)0x7fff001feebc = t611;
    *(uint8_t*)0x7fff001feebb = t612;
    *(uint8_t*)0x7fff001feeba = t613;
    *(uint8_t*)0x7fff001feeb9 = t614;
    *(uint64_t*)0x7fff001feeb8 = v8403;

    // 0x180db8249: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t615;
    *(uint8_t*)0x7fff001feec6 = t616;
    *(uint8_t*)0x7fff001feec5 = t617;
    *(uint8_t*)0x7fff001feec4 = t618;
    *(uint8_t*)0x7fff001feec3 = t619;
    *(uint8_t*)0x7fff001feec2 = t620;
    *(uint8_t*)0x7fff001feec1 = t621;
    *(uint64_t*)0x7fff001feec0 = v8592;

    // 0x180db8263: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v7881;

    // 0x180db829d: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t622;
    *(uint8_t*)0x7fff001feee6 = t623;
    *(uint8_t*)0x7fff001feee5 = t624;
    *(uint8_t*)0x7fff001feee4 = t625;
    *(uint8_t*)0x7fff001feee3 = t626;
    *(uint8_t*)0x7fff001feee2 = t627;
    *(uint8_t*)0x7fff001feee1 = t628;
    *(uint64_t*)0x7fff001feee0 = v8691;

    // 0x180db8357: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v8894;

    // 0x180db8391: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8952;

    // 0x180db83b6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9003;

    // 0x180db840a: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v9099;

    // 0x180db8417: movzx eax, al
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x180db8426: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9158;

    // 0x180db8495: mov qword ptr [rax + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t631;
    *(uint8_t*)0x7fff001feefe = t632;
    *(uint8_t*)0x7fff001feefd = t633;
    *(uint8_t*)0x7fff001feefc = t634;
    *(uint8_t*)0x7fff001feefb = t635;
    *(uint8_t*)0x7fff001feefa = t636;
    *(uint8_t*)0x7fff001feef9 = t637;
    *(uint64_t*)0x7fff001feef8 = v8821;

    // 0x180db8505: mov qword ptr [rbx + 0xc8], rdi
    *(uint64_t*)0x7fff001fef08 = v8930;

    // 0x180db8559: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v9442;

    // 0x180db8563: mov qword ptr [rbx + 0x148], rsi
    *(uint64_t*)0x7fff001fef88 = v9539;

    // 0x180db856a: mov qword ptr [rbx + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v9531;

    // 0x180db85c0: mov qword ptr [rbx + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v9644;

    // 0x180db85c7: mov qword ptr [rbx + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v9636;

    // 0x180db86de: mov qword ptr [r9 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v9950;

    // 0x180db8808: mov qword ptr [r12 + 0x188], r8
    *(uint64_t*)0x7fff001fefc8 = v10295;

    // 0x180db8810: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10287;

    // 0x180db88a7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10455;

    // 0x180d85374: push rbp
    *(uint8_t*)0x7fff001fee37 = t638;
    *(uint8_t*)0x7fff001fee36 = t639;
    *(uint8_t*)0x7fff001fee35 = t640;
    *(uint8_t*)0x7fff001fee34 = t641;
    *(uint8_t*)0x7fff001fee33 = t642;
    *(uint8_t*)0x7fff001fee32 = t643;
    *(uint8_t*)0x7fff001fee31 = t644;
    *(uint64_t*)0x7fff001fee30 = v10700;

    // 0x180d853a8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcf8008d77fa26c9d;

    // 0x180d853ae: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10757;

    // 0x180d853c2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcf8008d77fa26c9e;

    // 0x180d85442: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v10851;

    // 0x180d8544c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10932;

    // 0x180d85454: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10733;

    // 0x180d85468: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10976;

    // 0x180d85470: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10995;

    // 0x180d85484: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11020;

    // 0x180d854af: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0xe5;
    *(uint8_t*)0x7fff001febd6 = 0xd0;
    *(uint8_t*)0x7fff001febd5 = 0xa7;
    *(uint8_t*)0x7fff001febd4 = 0x97;
    *(uint8_t*)0x7fff001febd3 = 0xa1;
    *(uint8_t*)0x7fff001febd2 = 0x6f;
    *(uint8_t*)0x7fff001febd1 = 0x73;
    *(uint64_t*)0x7fff001febd0 = v11076;

    // 0x180d854ec: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v11058;

    // 0x180d85502: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0xea;
    *(uint8_t*)0x7fff001febde = 0xa9;
    *(uint8_t*)0x7fff001febdd = 0xc;
    *(uint8_t*)0x7fff001febdc = 0x12;
    *(uint8_t*)0x7fff001febdb = 0xe0;
    *(uint8_t*)0x7fff001febda = 0xd5;
    *(uint8_t*)0x7fff001febd9 = 0x35;
    *(uint64_t*)0x7fff001febd8 = v11178;

    // 0x180d85550: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x61;
    *(uint8_t*)0x7fff001febfe = 0x8a;
    *(uint8_t*)0x7fff001febfd = 0xac;
    *(uint8_t*)0x7fff001febfc = 0x94;
    *(uint8_t*)0x7fff001febfb = 0xe5;
    *(uint8_t*)0x7fff001febfa = 0x14;
    *(uint8_t*)0x7fff001febf9 = 0x16;
    *(uint64_t*)0x7fff001febf8 = v11276;

    // 0x180d8555a: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180d8556a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb56b18221c3e0f62;

    // 0x180d855d1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11039;

    // 0x180d855d8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11445;

    // 0x180d855ee: cmp r8, rax
    *(bytes<0>*)<sym> = 0x62a4f8f4d593fe8b;

    // 0x180d855f4: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180d8561a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x28;

    // 0x180d8562c: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v11428;

    // 0x180d85642: cmp r10, rax
    *(bytes<0>*)<sym> = 0xbfc489c15d30945c;

    // 0x180d85648: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180d8568c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcfd7ec88aa5af291;

    // 0x180d85692: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180d8571a: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x9e;

    // 0x180d8573e: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0xba;
    *(uint8_t*)0x7fff001fec6e = 0x22;
    *(uint8_t*)0x7fff001fec6d = 0x5c;
    *(uint8_t*)0x7fff001fec6c = 0xf3;
    *(uint8_t*)0x7fff001fec6b = 0x9b;
    *(uint8_t*)0x7fff001fec6a = 0xba;
    *(uint8_t*)0x7fff001fec69 = 0x5;
    *(uint64_t*)0x7fff001fec68 = v11797;

    // 0x180d85797: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2a8a28581a84ea75;

    // 0x180d8579e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xc2;
    *(uint8_t*)0x7fff001fecde = 0xeb;
    *(uint8_t*)0x7fff001fecdd = 0xe6;
    *(uint8_t*)0x7fff001fecdc = 0x5c;
    *(uint8_t*)0x7fff001fecdb = 0x75;
    *(uint8_t*)0x7fff001fecda = 0xa2;
    *(uint8_t*)0x7fff001fecd9 = 0x73;
    *(uint64_t*)0x7fff001fecd8 = v12002;

    // 0x180d857aa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t645;
    *(uint8_t*)0x7fff001fed2e = t646;
    *(uint8_t*)0x7fff001fed2d = t647;
    *(uint8_t*)0x7fff001fed2c = t648;
    *(uint8_t*)0x7fff001fed2b = t649;
    *(uint8_t*)0x7fff001fed2a = t650;
    *(uint8_t*)0x7fff001fed29 = t651;
    *(uint64_t*)0x7fff001fed28 = v12015;

    // 0x180d857b6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v12028;

    // 0x180d857c2: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t652;
    *(uint8_t*)0x7fff001fec46 = t653;
    *(uint8_t*)0x7fff001fec45 = t654;
    *(uint8_t*)0x7fff001fec44 = t655;
    *(uint8_t*)0x7fff001fec43 = t656;
    *(uint8_t*)0x7fff001fec42 = t657;
    *(uint8_t*)0x7fff001fec41 = t658;
    *(uint64_t*)0x7fff001fec40 = v12041;

    // 0x180d857d1: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t659;
    *(uint8_t*)0x7fff001fec36 = t660;
    *(uint8_t*)0x7fff001fec35 = t661;
    *(uint8_t*)0x7fff001fec34 = t662;
    *(uint8_t*)0x7fff001fec33 = t663;
    *(uint8_t*)0x7fff001fec32 = t664;
    *(uint8_t*)0x7fff001fec31 = t665;
    *(uint64_t*)0x7fff001fec30 = v12054;

    // 0x180d857e0: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t666;
    *(uint8_t*)0x7fff001fec3e = t667;
    *(uint8_t*)0x7fff001fec3d = t668;
    *(uint8_t*)0x7fff001fec3c = t669;
    *(uint8_t*)0x7fff001fec3b = t670;
    *(uint8_t*)0x7fff001fec3a = t671;
    *(uint8_t*)0x7fff001fec39 = t672;
    *(uint64_t*)0x7fff001fec38 = v12067;

    // 0x180d857ef: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t673;
    *(uint8_t*)0x7fff001fedae = t674;
    *(uint8_t*)0x7fff001fedad = t675;
    *(uint8_t*)0x7fff001fedac = t676;
    *(uint8_t*)0x7fff001fedab = t677;
    *(uint8_t*)0x7fff001fedaa = t678;
    *(uint8_t*)0x7fff001feda9 = t679;
    *(uint64_t*)0x7fff001feda8 = v12080;

    // 0x180d857fe: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v12093;

    // 0x180d8580d: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t680;
    *(uint8_t*)0x7fff001fec1e = t681;
    *(uint8_t*)0x7fff001fec1d = t682;
    *(uint8_t*)0x7fff001fec1c = t683;
    *(uint8_t*)0x7fff001fec1b = t684;
    *(uint8_t*)0x7fff001fec1a = t685;
    *(uint8_t*)0x7fff001fec19 = t686;
    *(uint64_t*)0x7fff001fec18 = v12106;

    // 0x180d8581c: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x60;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x4;
    *(uint64_t*)0x7fff001fec48 = v12119;

    // 0x180d8582b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t687;
    *(uint8_t*)0x7fff001fed26 = t688;
    *(uint8_t*)0x7fff001fed25 = t689;
    *(uint8_t*)0x7fff001fed24 = t690;
    *(uint8_t*)0x7fff001fed23 = t691;
    *(uint8_t*)0x7fff001fed22 = t692;
    *(uint8_t*)0x7fff001fed21 = t693;
    *(uint64_t*)0x7fff001fed20 = v12132;

    // 0x180d8583a: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12145;

    // 0x180d85849: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v12158;

    // 0x180d85858: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12171;

    // 0x180d85867: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t694;
    *(uint8_t*)0x7fff001fed9e = t695;
    *(uint8_t*)0x7fff001fed9d = t696;
    *(uint8_t*)0x7fff001fed9c = t697;
    *(uint8_t*)0x7fff001fed9b = t698;
    *(uint8_t*)0x7fff001fed9a = t699;
    *(uint8_t*)0x7fff001fed99 = t700;
    *(uint64_t*)0x7fff001fed98 = v12184;

    // 0x180d85876: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v12197;

    // 0x180d85895: mov dword ptr [rcx + rax], edi
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x2;
    *(uint32_t*)0x7fff001ff030 = 0x2;

    // 0x180d858a8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12231;

    // 0x180d858ce: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v12287;

    // 0x180d858e2: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v12316;

    // 0x180d8594e: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0xc1;
    *(uint8_t*)0x7fff001febf6 = 0x2e;
    *(uint8_t*)0x7fff001febf5 = 0xb3;
    *(uint8_t*)0x7fff001febf4 = 0x2b;
    *(uint8_t*)0x7fff001febf3 = 0x62;
    *(uint8_t*)0x7fff001febf2 = 0x69;
    *(uint8_t*)0x7fff001febf1 = 0xa4;
    *(uint64_t*)0x7fff001febf0 = v12409;

    // 0x180d85962: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x47;
    *(uint8_t*)0x7fff001febee = 0xb7;
    *(uint8_t*)0x7fff001febed = 0x42;
    *(uint8_t*)0x7fff001febec = 0x2b;
    *(uint8_t*)0x7fff001febeb = 0x1a;
    *(uint8_t*)0x7fff001febea = 0x27;
    *(uint8_t*)0x7fff001febe9 = 0x80;
    *(uint64_t*)0x7fff001febe8 = v12430;

    // 0x180d85976: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x6b;
    *(uint8_t*)0x7fff001fec5e = 0x68;
    *(uint8_t*)0x7fff001fec5d = 0x7d;
    *(uint8_t*)0x7fff001fec5c = 0x85;
    *(uint8_t*)0x7fff001fec5b = 0x66;
    *(uint8_t*)0x7fff001fec5a = 0xd1;
    *(uint8_t*)0x7fff001fec59 = 0xda;
    *(uint64_t*)0x7fff001fec58 = v12451;

    // 0x180d8598a: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0xaa;
    *(uint8_t*)0x7fff001fec66 = 0xa8;
    *(uint8_t*)0x7fff001fec65 = 0x43;
    *(uint8_t*)0x7fff001fec64 = 0xea;
    *(uint8_t*)0x7fff001fec63 = 0x61;
    *(uint8_t*)0x7fff001fec62 = 0xa0;
    *(uint8_t*)0x7fff001fec61 = 0xc0;
    *(uint64_t*)0x7fff001fec60 = v12472;

    // 0x180d85995: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12491;

    // 0x180d859a0: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12506;

    // 0x180d859b1: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180d859c8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v12552;

    // 0x180d859ce: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180d859d3: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d859f1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v12631;

    // 0x180d859f7: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85a3a: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v12705;

    // 0x180d85a6f: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed07 = t701;
    *(uint8_t*)0x7fff001fed06 = t702;
    *(uint8_t*)0x7fff001fed05 = t703;
    *(uint8_t*)0x7fff001fed04 = t704;
    *(uint8_t*)0x7fff001fed03 = t705;
    *(uint8_t*)0x7fff001fed02 = t706;
    *(uint8_t*)0x7fff001fed01 = t707;
    *(uint64_t*)0x7fff001fed00 = v12777;

    // 0x180d85a9b: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v12859;

    // 0x180d85ac3: mov dword ptr [rbp - 0x120], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180d85ad8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12939;

    // 0x180d85adf: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180d85ae9: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85b03: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12937;

    // 0x180d85b0e: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13029;

    // 0x180d85b17: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85b50: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v13122;

    // 0x180d85b81: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v12908;

    // 0x180d85bbc: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v12819;

    // 0x180d85bd1: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x1;
    *(uint8_t*)0x7fff001ff03b = 0x80;
    *(uint8_t*)0x7fff001ff03a = 0x22;
    *(uint8_t*)0x7fff001ff039 = 0xa1;
    *(uint64_t*)0x7fff001ff038 = v13273;

    // 0x180d85be1: mov edx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x180d85be3: and edx, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x180d85be5: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = t710;
    *(uint8_t*)0x7fff001fed1a = t711;
    *(uint8_t*)0x7fff001fed19 = t712;
    *(uint32_t*)0x7fff001fed18 = v13319;

    // 0x180d85beb: lea edx, [rax + 0x30]
    *(bytes<0>*)<sym> = t713;

    // 0x180d85bee: and edx, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x180d85bfa: mov eax, esi
    *(bytes<0>*)<sym> = t715;

    // 0x180d85bfc: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t716;
    *(uint8_t*)0x7fff001fec8e = t717;
    *(uint8_t*)0x7fff001fec8d = t718;
    *(uint8_t*)0x7fff001fec8c = t719;
    *(uint8_t*)0x7fff001fec8b = t720;
    *(uint8_t*)0x7fff001fec8a = t721;
    *(uint8_t*)0x7fff001fec89 = t722;
    *(uint64_t*)0x7fff001fec88 = v13349;

    // 0x180d85c03: and eax, ecx
    *(bytes<0>*)<sym> = t723;

    // 0x180d85c05: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = t724;
    *(uint8_t*)0x7fff001fed16 = t725;
    *(uint8_t*)0x7fff001fed15 = t726;
    *(uint8_t*)0x7fff001fed14 = t727;
    *(uint32_t*)0x7fff001fed14 = v13370;

    // 0x180d85c12: cmp edx, 0x30
    *(bytes<0>*)<sym> = t728;

    // 0x180d85c18: add esi, ecx
    *(bytes<0>*)<sym> = t729;

    // 0x180d85c2e: mov edx, r9d
    *(bytes<0>*)<sym> = t730;

    // 0x180d85c31: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t731;
    *(uint8_t*)0x7fff001fec96 = t732;
    *(uint8_t*)0x7fff001fec95 = t733;
    *(uint8_t*)0x7fff001fec94 = t734;
    *(uint8_t*)0x7fff001fec93 = t735;
    *(uint8_t*)0x7fff001fec92 = t736;
    *(uint8_t*)0x7fff001fec91 = t737;
    *(uint64_t*)0x7fff001fec90 = v13433;

    // 0x180d85c38: and edx, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x180d85c3a: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = t739;
    *(uint8_t*)0x7fff001fed1e = t740;
    *(uint8_t*)0x7fff001fed1d = t741;
    *(uint8_t*)0x7fff001fed1c = t742;
    *(uint32_t*)0x7fff001fed1c = v13454;

    // 0x180d85c42: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t743;

    // 0x180d85c4b: and edx, ecx
    *(bytes<0>*)<sym> = t744;

    // 0x180d85c4d: add edx, r9d
    *(bytes<0>*)<sym> = t745;

    // 0x180d85c52: or edi, esi
    *(bytes<0>*)<sym> = t746;

    // 0x180d85c6f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t747;
    *(uint8_t*)0x7fff001fec9e = t748;
    *(uint8_t*)0x7fff001fec9d = t749;
    *(uint8_t*)0x7fff001fec9c = t750;
    *(uint8_t*)0x7fff001fec9b = t751;
    *(uint8_t*)0x7fff001fec9a = t752;
    *(uint8_t*)0x7fff001fec99 = t753;
    *(uint64_t*)0x7fff001fec98 = v13537;

    // 0x180d85c76: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t754;

    // 0x180d85c84: movzx ecx, cl
    *(bytes<0>*)<sym> = t755;
    *(bytes<0>*)<sym> = t756;

    // 0x180d85caf: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xfc;
    *(uint64_t*)0x7fff001fecb0 = v13617;

    // 0x180d85cb6: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v10303;

    // 0x180d85cd1: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v13659;

    // 0x180d85d04: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13680;

    // 0x180d85d12: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13735;

    // 0x180d85d25: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85d2e: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85d5d: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v13857;

    // 0x180d85d73: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85d8a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85d92: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85dd5: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v14037;

    // 0x180d85def: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85e02: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85e0e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85eb8: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v14356;

    // 0x180d85ecc: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14276;

    // 0x180d85ee6: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x180d85efc: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xcb;
    *(uint8_t*)0x7fff001feca6 = 0xa0;
    *(uint8_t*)0x7fff001feca5 = 0xc7;
    *(uint8_t*)0x7fff001feca4 = 0xd4;
    *(uint8_t*)0x7fff001feca3 = 0x34;
    *(uint8_t*)0x7fff001feca2 = 0x92;
    *(uint8_t*)0x7fff001feca1 = 0x6b;
    *(uint64_t*)0x7fff001feca0 = v14318;

    // 0x180d85f15: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v14473;

    // 0x180d85f63: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85f69: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v14581;

    // 0x180d8602b: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x4d;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0x12;
    *(uint64_t*)0x7fff001fed58 = v14767;

    // 0x180d8603e: cmp edx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8605b: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86084: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d860aa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14611;

    // 0x180d860c2: mov dword ptr [rdx + rax], r15d
    *(uint32_t*)0x7fff001fecc0 = 0x4dff12a0;

    // 0x180d860ec: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v15039;

    // 0x180d860f8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15054;

    // 0x180d86107: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d86121: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86167: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15196;

    // 0x180d8617e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v15232;

    // 0x180d8619a: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d861b2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d861dd: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8621c: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180d86231: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8628e: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d862a9: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86320: mov qword ptr [rax + rbx], rcx
    *(uint64_t*)0x7fff001fecc0 = v15794;

    // 0x180d8632b: lea eax, [r10 + 0x28]
    *(bytes<0>*)<sym> = t757;

    // 0x180d86334: and eax, esi
    *(bytes<0>*)<sym> = t758;

    // 0x180d86336: cmp eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t759;

    // 0x180d86343: adc edx, 0
    *(bytes<0>*)<sym> = t760;

    // 0x180d8634f: and ecx, esi
    *(bytes<0>*)<sym> = t761;

    // 0x180d86356: cmp ecx, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t762;

    // 0x180d86363: adc ecx, 0
    *(bytes<0>*)<sym> = t763;

    // 0x180d8637c: and eax, edi
    *(bytes<0>*)<sym> = t764;

    // 0x180d8637e: cmp dword ptr [rbp - 0x114], eax
    *(bytes<0>*)<sym> = t765;

    // 0x180d8638d: movzx eax, al
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x180d863c9: cmp ecx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d863e4: cmp ecx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8640e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16111;

    // 0x180d8642d: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180d86444: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d864c4: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x1f12a0;

    // 0x180d864e2: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0xe126f;

    // 0x180d86511: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fbfff;

    // 0x180d86533: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xe6;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0x5d;
    *(uint8_t*)0x7fff001fee04 = 0xc2;
    *(uint8_t*)0x7fff001fee03 = 0x4d;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0x12;
    *(uint64_t*)0x7fff001fee00 = v16510;

    // 0x180d86558: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb5;
    *(uint8_t*)0x7fff001fed86 = 0x97;
    *(uint8_t*)0x7fff001fed85 = 0x5a;
    *(uint8_t*)0x7fff001fed84 = 0x6a;
    *(uint8_t*)0x7fff001fed83 = 0xfa;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0x71;
    *(uint64_t*)0x7fff001fed80 = v16547;

    // 0x180d8658c: cmp ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180d865a1: mov word ptr [rdx + rsi], bx
    *(uint16_t*)0x7fff001fed00 = 0x7d7f;

    // 0x180d865b1: cmp edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d865d3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16717;

    // 0x180d865e5: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v16745;

    // 0x180d865fa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xec;
    *(uint64_t*)0x7fff001fedb0 = v16778;

    // 0x180d8660b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x9d;
    *(uint8_t*)0x7fff001fedd6 = 0xee;
    *(uint8_t*)0x7fff001fedd5 = 0x35;
    *(uint8_t*)0x7fff001fedd4 = 0x7e;
    *(uint8_t*)0x7fff001fedd3 = 0x9b;
    *(uint8_t*)0x7fff001fedd2 = 0xdd;
    *(uint8_t*)0x7fff001fedd1 = 0x98;
    *(uint64_t*)0x7fff001fedd0 = v16795;

    // 0x180d86621: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x97;
    *(uint8_t*)0x7fff001fedcd = 0x96;
    *(uint8_t*)0x7fff001fedcc = 0x96;
    *(uint8_t*)0x7fff001fedcb = 0x7d;
    *(uint8_t*)0x7fff001fedca = 0x24;
    *(uint8_t*)0x7fff001fedc9 = 0xac;
    *(uint64_t*)0x7fff001fedc8 = v16824;

    // 0x180d86629: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16843;

    // 0x180d86662: mov qword ptr [r9 + rdi], r15
    *(uint8_t*)0x7fff001fecc7 = 0xe6;
    *(uint8_t*)0x7fff001fecc6 = 0xb7;
    *(uint8_t*)0x7fff001fecc5 = 0x5d;
    *(uint8_t*)0x7fff001fecc4 = 0xc2;
    *(uint8_t*)0x7fff001fecc3 = 0x4d;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0x12;
    *(uint64_t*)0x7fff001fecc0 = v16612;

    // 0x180d86788: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x378fe03b2453fef3;

    // 0x180d867bd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17293;

    // 0x180d867cb: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x84;
    *(uint8_t*)0x7fff001fedbe = 0x5a;
    *(uint8_t*)0x7fff001fedbd = 0xad;
    *(uint8_t*)0x7fff001fedbc = 0xce;
    *(uint8_t*)0x7fff001fedbb = 0x51;
    *(uint8_t*)0x7fff001fedba = 0xd8;
    *(uint8_t*)0x7fff001fedb9 = 0x6e;
    *(uint64_t*)0x7fff001fedb8 = v17322;

    // 0x180d86829: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x4b;
    *(uint8_t*)0x7fff001fed3e = 0x6f;
    *(uint8_t*)0x7fff001fed3d = 0x49;
    *(uint8_t*)0x7fff001fed3c = 0xe1;
    *(uint8_t*)0x7fff001fed3b = 0x15;
    *(uint8_t*)0x7fff001fed3a = 0xa2;
    *(uint8_t*)0x7fff001fed39 = 0x3e;
    *(uint64_t*)0x7fff001fed38 = v17431;

    // 0x180d86872: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17504;

    // 0x180d8687e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17531;

    // 0x180d868ba: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x62;
    *(uint8_t*)0x7fff001fedc6 = 0xe4;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0x6d;
    *(uint8_t*)0x7fff001fedc3 = 0x9c;
    *(uint8_t*)0x7fff001fedc2 = 0x34;
    *(uint8_t*)0x7fff001fedc1 = 0x5f;
    *(uint64_t*)0x7fff001fedc0 = v17604;

    // 0x180d86933: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x89;
    *(uint8_t*)0x7fff001fed76 = 0xe;
    *(uint8_t*)0x7fff001fed75 = 0x5a;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0x7a;
    *(uint8_t*)0x7fff001fed72 = 0x14;
    *(uint8_t*)0x7fff001fed71 = 0xf3;
    *(uint64_t*)0x7fff001fed70 = v17750;

    // 0x180d869bf: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x95;
    *(uint8_t*)0x7fff001fede6 = 0xb7;
    *(uint8_t*)0x7fff001fede5 = 0x18;
    *(uint8_t*)0x7fff001fede4 = 0x47;
    *(uint8_t*)0x7fff001fede3 = 0x3a;
    *(uint8_t*)0x7fff001fede2 = 0xe6;
    *(uint8_t*)0x7fff001fede1 = 0xc;
    *(uint64_t*)0x7fff001fede0 = v17922;

    // 0x180d869fa: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x53;
    *(uint8_t*)0x7fff001fed7d = 0x98;
    *(uint8_t*)0x7fff001fed7c = 0x2b;
    *(uint8_t*)0x7fff001fed7b = 0x7a;
    *(uint8_t*)0x7fff001fed7a = 0x96;
    *(uint8_t*)0x7fff001fed79 = 0xf;
    *(uint64_t*)0x7fff001fed78 = v18005;

    // 0x180d86a21: mov byte ptr [rbp - 0x1c], al
    *(uint8_t*)0x7fff001fee14 = 0x64;

    // 0x180d86a57: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x180d86a87: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86a91: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86acf: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86adb: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86b8c: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v18517;

    // 0x180d86bb0: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18562;

    // 0x180d86c27: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v18735;

    // 0x180d86c9a: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18419;

    // 0x180d86ce9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18967;

    // 0x180d86d4c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v19063;

    // 0x180d86d5a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19087;

    // 0x180d86d64: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t768;
    *(uint8_t*)0x7fff001feda6 = t769;
    *(uint8_t*)0x7fff001feda5 = t770;
    *(uint8_t*)0x7fff001feda4 = t771;
    *(uint8_t*)0x7fff001feda3 = t772;
    *(uint8_t*)0x7fff001feda2 = t773;
    *(uint8_t*)0x7fff001feda1 = t774;
    *(uint64_t*)0x7fff001feda0 = v19106;

    // 0x180d86dd0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v19227;

    // 0x180d86dee: movdqu xmmword ptr [rax + r14], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x46;
    *(uint8_t*)0x7fff001fed06 = 0x97;
    *(uint8_t*)0x7fff001fed05 = 0x96;
    *(uint8_t*)0x7fff001fed04 = 0x96;
    *(uint8_t*)0x7fff001fed03 = 0x7d;
    *(uint8_t*)0x7fff001fed02 = 0x24;
    *(uint8_t*)0x7fff001fed01 = 0xac;
    *(uint128_t*)0x7fff001fed00 = 0x469796967d24acf8;

    // 0x180d86e40: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1d147f;

    // 0x180d86e71: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180d86e7a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x2;

    // 0x180d86eba: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86ec8: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = 0x95;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0x18;
    *(uint8_t*)0x7fff001fee44 = 0x47;
    *(uint8_t*)0x7fff001fee43 = 0x3a;
    *(uint8_t*)0x7fff001fee42 = 0xe6;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v19564;

    // 0x180d86ed2: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v19577;

    // 0x180d86edd: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v19590;

    // 0x180d86ee1: mov qword ptr [r8 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t775;
    *(uint8_t*)0x7fff001feec6 = t776;
    *(uint8_t*)0x7fff001feec5 = t777;
    *(uint8_t*)0x7fff001feec4 = t778;
    *(uint8_t*)0x7fff001feec3 = t779;
    *(uint8_t*)0x7fff001feec2 = t780;
    *(uint8_t*)0x7fff001feec1 = t781;
    *(uint64_t*)0x7fff001feec0 = v18914;

    // 0x180d86ee8: mov qword ptr [r8 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v18936;

    // 0x180d86ef6: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t782;
    *(uint8_t*)0x7fff001fef36 = t783;
    *(uint8_t*)0x7fff001fef35 = t784;
    *(uint8_t*)0x7fff001fef34 = t785;
    *(uint8_t*)0x7fff001fef33 = t786;
    *(uint8_t*)0x7fff001fef32 = t787;
    *(uint8_t*)0x7fff001fef31 = t788;
    *(uint64_t*)0x7fff001fef30 = v19625;

    // 0x180d86f04: mov qword ptr [r8 + 0x148], rdi
    *(uint64_t*)0x7fff001fef88 = v19638;

    // 0x180d86f0f: mov qword ptr [r8 + 0x140], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v19651;

    // 0x180d86f1d: mov qword ptr [r8 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v19664;

    // 0x180d86f28: mov qword ptr [r8 + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v19250;

    // 0x180d86f35: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d870b2: mov qword ptr [r12 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v20083;

    // 0x180d870e0: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v20127;

    // 0x180d870e8: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v20114;

    // 0x180d8710a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v20183;

    // 0x1803e602c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1803e6031;

    // 0x1803e6039: call 0x1801ab418
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x1803e603e;

    // 0x1801ab418: push r15
    *(uint8_t*)0x7fff001feff7 = t789;
    *(uint8_t*)0x7fff001feff6 = t790;
    *(uint8_t*)0x7fff001feff5 = t791;
    *(uint8_t*)0x7fff001feff4 = t792;
    *(uint8_t*)0x7fff001feff3 = t793;
    *(uint8_t*)0x7fff001feff2 = t794;
    *(uint8_t*)0x7fff001feff1 = t795;
    *(uint64_t*)0x7fff001feff0 = v20330;

    // 0x1801ab41a: push r14
    *(uint8_t*)0x7fff001fefef = t796;
    *(uint8_t*)0x7fff001fefee = t797;
    *(uint8_t*)0x7fff001fefed = t798;
    *(uint8_t*)0x7fff001fefec = t799;
    *(uint8_t*)0x7fff001fefeb = t800;
    *(uint8_t*)0x7fff001fefea = t801;
    *(uint8_t*)0x7fff001fefe9 = t802;
    *(uint64_t*)0x7fff001fefe8 = v20334;

    // 0x1801ab41c: push r13
    *(uint8_t*)0x7fff001fefe7 = t803;
    *(uint8_t*)0x7fff001fefe6 = t804;
    *(uint8_t*)0x7fff001fefe5 = t805;
    *(uint8_t*)0x7fff001fefe4 = t806;
    *(uint8_t*)0x7fff001fefe3 = t807;
    *(uint8_t*)0x7fff001fefe2 = t808;
    *(uint8_t*)0x7fff001fefe1 = t809;
    *(uint64_t*)0x7fff001fefe0 = v20354;

    // 0x1801ab41e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v20344;

    // 0x1801ab420: push rsi
    *(uint8_t*)0x7fff001fefd7 = t810;
    *(uint8_t*)0x7fff001fefd6 = t811;
    *(uint8_t*)0x7fff001fefd5 = t812;
    *(uint8_t*)0x7fff001fefd4 = t813;
    *(uint8_t*)0x7fff001fefd3 = t814;
    *(uint8_t*)0x7fff001fefd2 = t815;
    *(uint8_t*)0x7fff001fefd1 = t816;
    *(uint64_t*)0x7fff001fefd0 = v20350;

    // 0x1801ab421: push rdi
    *(uint8_t*)0x7fff001fefcf = t817;
    *(uint8_t*)0x7fff001fefce = t818;
    *(uint8_t*)0x7fff001fefcd = t819;
    *(uint8_t*)0x7fff001fefcc = t820;
    *(uint8_t*)0x7fff001fefcb = t821;
    *(uint8_t*)0x7fff001fefca = t822;
    *(uint8_t*)0x7fff001fefc9 = t823;
    *(uint64_t*)0x7fff001fefc8 = v20308;

    // 0x1801ab422: push rbp
    *(uint8_t*)0x7fff001fefc7 = t824;
    *(uint8_t*)0x7fff001fefc6 = t825;
    *(uint8_t*)0x7fff001fefc5 = t826;
    *(uint8_t*)0x7fff001fefc4 = t827;
    *(uint8_t*)0x7fff001fefc3 = t828;
    *(uint8_t*)0x7fff001fefc2 = t829;
    *(uint8_t*)0x7fff001fefc1 = t830;
    *(uint64_t*)0x7fff001fefc0 = v20364;

    // 0x1801ab423: push rbx
    *(uint8_t*)0x7fff001fefbf = t831;
    *(uint8_t*)0x7fff001fefbe = t832;
    *(uint8_t*)0x7fff001fefbd = t833;
    *(uint8_t*)0x7fff001fefbc = t834;
    *(uint8_t*)0x7fff001fefbb = t835;
    *(uint8_t*)0x7fff001fefba = t836;
    *(uint8_t*)0x7fff001fefb9 = t837;
    *(uint64_t*)0x7fff001fefb8 = v20342;

    // 0x1801ab467: imul eax, r13d, -0x37
    *(bytes<0>*)<sym> = t838;

    // 0x1801ab46d: mov ecx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x1801ab497: mov ecx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x1801ab49f: mov ecx, edx
    *(bytes<0>*)<sym> = t840;

    // 0x1801ab4cb: cmp rbp, r12
    *(bytes<0>*)<sym> = t841;

    // 0x1801ab4d2: cmp r10, rcx
    *(bytes<0>*)<sym> = t842;

    // 0x1801ab4df: mov ecx, eax
    *(bytes<0>*)<sym> = t839;

    // 0x1801ab4fc: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fefb7 = t843;
    *(uint8_t*)0x7fff001fefb6 = t844;
    *(uint8_t*)0x7fff001fefb5 = t845;
    *(uint8_t*)0x7fff001fefb4 = t846;
    *(uint8_t*)0x7fff001fefb3 = t847;
    *(uint8_t*)0x7fff001fefb2 = t848;
    *(uint8_t*)0x7fff001fefb1 = t849;
    *(uint64_t*)0x7fff001fefb0 = v20492;

    // 0x1801ab51f: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x1a;
    *(uint8_t*)0x7fff001fef89 = 0xb5;
    *(uint64_t*)0x7fff001fef88 = 0x1801ab522;

    // 0x558fb31bcbbf605a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x558fb31bcbbf605c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x558fb31bcbbf605e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x558fb31bcbbf6060: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x558fb31bcbbf6062: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x558fb31bcbbf6064: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x558fb31bcbbf6066: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x558fb31bcbbf6068: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x558fb31bcbbf606a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x558fb31bcbbf606c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x558fb31bcbbf606e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x558fb31bcbbf6070: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x558fb31bcbbf6072: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x558fb31bcbbf6074: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x558fb31bcbbf6076: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x558fb31bcbbf6078: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x558fb31bcbbf607a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x558fb31bcbbf607c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x558fb31bcbbf607e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x558fb31bcbbf6080: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x558fb31bcbbf6082: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x558fb31bcbbf6084: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x558fb31bcbbf6086: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x558fb31bcbbf6088: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x558fb31bcbbf608a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x558fb31bcbbf608c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x558fb31bcbbf608e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x558fb31bcbbf6090: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x558fb31bcbbf6092: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x558fb31bcbbf6094: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x558fb31bcbbf6096: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x558fb31bcbbf6098: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x558fb31bcbbf609a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x558fb31bcbbf609c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x558fb31bcbbf609e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x558fb31bcbbf60a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x558fb31bcbbf60a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x558fb31bcbbf60a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x558fb31bcbbf60a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x558fb31bcbbf60a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x558fb31bcbbf60aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;
```
