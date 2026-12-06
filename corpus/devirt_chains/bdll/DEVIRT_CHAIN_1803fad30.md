# Devirtualized pseudocode — chain bdll_1803fad30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fad30` |
| seed | `0x78c22c7d7ca704a` |
| insns_emulated | `4000` |
| expected_insns | `12275` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180bb8064` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3573 |
| raw mem_writes | 2854 |
| stmts after lifting | 6427 |
| constant-only writes before fold | 3954 |
| constant-only writes after fold  | 3954 |
| byte-stores coalesced | 284 |
| stmts killed by DCE | 2751 |
| CSE duplicate RHS avoided | 136 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x90000000
   rcx = 0x96
   rdx = 0x46aad6368d34aacf
   r12 = 0x90909090
   r13 = 0x0
   rsp = 0x7fff001fea60
   rip = 0x180bb8067
```

## CSE common sub-expressions

```
    t1 = (v2838 - v2813)
    t2 = (v2873 + v2048)
    t3 = (v3274 * v2939)
    t4 = (v3264 + v3281)
    t5 = (v3237 + v3296)
    t6 = (v3256 + v3296)
    t7 = (v3426 * v2952)
    t8 = zext<?>(v3434)
    t9 = zext<?>(v3437)
   t10 = zext<?>(v3445)
   t11 = zext<?>(v3450)
   t12 = zext<?>(v3469)
   t13 = concat(extract<63:8>(v3281), ((v3478 == 0) ? 0x1 : 0x0))
   t14 = zext<?>(v3482)
   t15 = concat(extract<63:8>(v3281), (((v3478 == 0) ? 0x1 : 0x0) - zext<?>(v3493)))
   t16 = concat(extract<63:8>(v3281), ((((v3478 == 0) ? 0x1 : 0x0) - zext<?>(v3493)) << 0x5))
   t17 = concat(extract<63:8>(v3281), (((((v3478 == 0) ? 0x1 : 0x0) - zext<?>(v3493)) << 0x5) | extract<7:0>(v3482)))
   t18 = zext<?>(v3521)
   t19 = zext<?>(v3524)
   t20 = zext<?>(v3543)
   t21 = zext<?>(v3562)
   t22 = zext<?>(v3580)
   t23 = zext<?>(v3585)
   t24 = zext<?>(v3594)
   t25 = zext<?>(v3602)
   t26 = zext<?>(v3605)
   t27 = zext<?>(v3624)
   t28 = zext<?>(v3632)
   t29 = zext<?>(v3635)
   t30 = zext<?>(v3650)
   t31 = zext<?>(v3658)
   t32 = zext<?>(v3666)
   t33 = concat(extract<63:16>(v3659), (extract<15:0>(v3658) + zext<?>(v3676)))
   t34 = concat(extract<63:16>(v3625), ((extract<15:0>(v3624) + extract<15:0>(v3605)) + zext<?>(v3692)))
   t35 = zext<?>(v3706)
   t36 = zext<?>(v3717)
   t37 = zext<?>(v3725)
   t38 = zext<?>(v3737)
   t39 = zext<?>(v3745)
   t40 = zext<?>(v3753)
   t41 = zext<?>(v3761)
   t42 = zext<?>(v3766)
   t43 = zext<?>(v3771)
   t44 = zext<?>(v3782)
   t45 = zext<?>(v3790)
   t46 = zext<?>(v3798)
   t47 = zext<?>(v3803)
   t48 = zext<?>(v3812)
   t49 = zext<?>(v3819)
   t50 = zext<?>(v3827)
   t51 = zext<?>(v3836)
   t52 = zext<?>(v3843)
   t53 = zext<?>(v3851)
   t54 = zext<?>(v3871)
   t55 = zext<?>(v3876)
   t56 = zext<?>(v3884)
   t57 = zext<?>(v3893)
   t58 = zext<?>(v3901)
   t59 = zext<?>(v3904)
   t60 = zext<?>(v3907)
   t61 = zext<?>(v3920)
   t62 = zext<?>(v3930)
   t63 = zext<?>(v3938)
   t64 = zext<?>(v3948)
   t65 = zext<?>(v3958)
   t66 = zext<?>(v3968)
   t67 = concat(0x0, (((~(v3985) & ~(v3989)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4001)
   t69 = zext<?>(v4010)
   t70 = concat(extract<63:16>(v3969), (extract<15:0>(v3968) + zext<?>(v4020)))
   t71 = zext<?>(v4038)
   t72 = zext<?>(v4047)
   t73 = zext<?>(v4058)
   t74 = zext<?>(v4066)
   t75 = zext<?>(v4074)
   t76 = zext<?>(v4082)
   t77 = zext<?>(v4090)
   t78 = zext<?>(v4100)
   t79 = zext<?>(v4110)
   t80 = zext<?>(v4119)
   t81 = zext<?>(v4124)
   t82 = zext<?>(v4135)
   t83 = zext<?>(v4143)
   t84 = zext<?>(v4153)
   t85 = concat(extract<63:16>(v4091), (extract<15:0>(v4090) + zext<?>(v4163)))
   t86 = concat(extract<63:16>(v3969), (((extract<15:0>(v3968) + zext<?>(v4020)) + extract<15:0>(v4010)) + zext<?>(v4179)))
   t87 = zext<?>(v4193)
   t88 = zext<?>(v4204)
   t89 = zext<?>(v4212)
   t90 = zext<?>(v4221)
   t91 = zext<?>(v4229)
   t92 = zext<?>(v4232)
   t93 = zext<?>(v4243)
   t94 = zext<?>(v4269)
   t95 = zext<?>(v4277)
   t96 = zext<?>(v4288)
   t97 = zext<?>(v4297)
   t98 = zext<?>(v4305)
   t99 = zext<?>(v4315)
  t100 = zext<?>(v4323)
  t101 = zext<?>(v4326)
  t102 = zext<?>(v4337)
  t103 = zext<?>(v4348)
  t104 = concat(extract<63:16>(v4278), ((extract<15:0>(v4277) + 0xb7c) + zext<?>(v4358)))
  t105 = zext<?>(v4372)
  t106 = concat(extract<63:16>(v4278), (((extract<15:0>(v4277) + 0xb7c) + zext<?>(v4358)) - zext<?>(v4382)))
  t107 = zext<?>(v4396)
  t108 = zext<?>(v4399)
  t109 = zext<?>(v4407)
  t110 = zext<?>(v4419)
  t111 = zext<?>(v4427)
  t112 = zext<?>(v4435)
  t113 = zext<?>(v4443)
  t114 = zext<?>(v4448)
  t115 = zext<?>(v4451)
  t116 = zext<?>(v4454)
  t117 = zext<?>(v4463)
  t118 = zext<?>(v4474)
  t119 = zext<?>(v4482)
  t120 = zext<?>(v4490)
  t121 = zext<?>(v4495)
  t122 = zext<?>(v4504)
  t123 = zext<?>(v4511)
  t124 = zext<?>(v4519)
  t125 = zext<?>(v4528)
  t126 = zext<?>(v4535)
  t127 = zext<?>(v4543)
  t128 = zext<?>(v4552)
  t129 = zext<?>(v4557)
  t130 = zext<?>(v4565)
  t131 = zext<?>(v4573)
  t132 = zext<?>(v4582)
  t133 = zext<?>(v4585)
  t134 = zext<?>(v4588)
  t135 = zext<?>(v4610)
  t136 = zext<?>(v4620)
  t137 = zext<?>(v4630)
  t138 = zext<?>(v4638)
  t139 = zext<?>(v4648)
  t140 = concat(0x0, (((~(v4665) & ~(v4669)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v4681)
  t142 = zext<?>(v4690)
  t143 = concat(extract<63:16>(v4649), (extract<15:0>(v4648) + zext<?>(v4700)))
  t144 = zext<?>(v4714)
  t145 = zext<?>(v4717)
  t146 = zext<?>(v4737)
  t147 = zext<?>(v4756)
  t148 = concat(extract<63:8>(v4768), 0x0)
  t149 = zext<?>(v4786)
  t150 = concat(0x0, extract<7:0>((v4772 + v4772)))
  t151 = concat(extract<63:8>(v4796), (extract<7:0>((v4738 + v4639)) - extract<7:0>((v4772 + v4772))))
  t152 = concat(extract<63:8>(v4798), (extract<7:0>((v4738 + v4639)) & 0x1f))
  t153 = concat(extract<63:8>(v4761), (extract<7:0>((v4738 + v4639)) >> 0x5))
  t154 = concat(extract<63:8>(v4761), ((extract<7:0>((v4738 + v4639)) >> 0x5) + zext<?>(v4840)))
  t155 = concat(extract<63:8>(v4796), ((extract<7:0>((v4738 + v4639)) - extract<7:0>((v4772 + v4772))) & 0x1f))
  t156 = concat(extract<63:8>(v4761), (((extract<7:0>((v4738 + v4639)) >> 0x5) + zext<?>(v4840)) - zext<?>(v4863)))
  t157 = concat(extract<63:8>(v4761), ((((extract<7:0>((v4738 + v4639)) >> 0x5) + zext<?>(v4840)) - zext<?>(v4863)) << 0x5))
  t158 = concat(extract<63:8>(v4761), (((((extract<7:0>((v4738 + v4639)) >> 0x5) + zext<?>(v4840)) - zext<?>(v4863)) << 0x5) | ((extract<7:0>((v4738 + v4639)) - extract<7:0>((v4772 + v4772))) & 0x1f)))
  t159 = (v5252 ^ v5250)
  t160 = (v5254 * v5250)
  t161 = (v5265 >> 0x3c)
  t162 = (v5274 >> 0x20)
  t163 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
  t164 = (v5283 ^ v5261)
  t165 = (v5308 * v5250)
  t166 = (v5321 ^ v5319)
  t167 = (v5323 * v5319)
  t168 = (v5334 >> 0x3c)
  t169 = (v5343 >> 0x20)
  t170 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t171 = (v5352 ^ v5330)
  t172 = (v5359 * v5319)
  t173 = (v5366 ^ v5315)
  t174 = concat(0xc23307614c6830, ((v5427 == 1) ? 0x1 : 0x0))
  t175 = (v5437 ^ v5435)
  t176 = (v5439 * v5435)
  t177 = (v5450 >> 0x3c)
  t178 = (v5459 >> 0x20)
  t179 = (v5461 >> (zext<64>(extract<7:0>(v5452)) & 0x3f))
  t180 = (v5468 ^ v5446)
  t181 = (v5475 * v5435)
  t182 = (v5482 ^ v5315)
  t183 = concat(extract<63:8>(v4691), ((v5501 == 1) ? 0x1 : 0x0))
  t184 = (v5511 ^ v5509)
  t185 = (v5513 * v5509)
  t186 = (v5524 >> 0x3c)
  t187 = (v5533 >> 0x20)
  t188 = (v5535 >> (zext<64>(extract<7:0>(v5526)) & 0x3f))
  t189 = (v5542 ^ v5520)
  t190 = (v5549 * v5509)
  t191 = (v5556 ^ v5315)
  t192 = concat(0xfff, ((v5575 == 1) ? 0x1 : 0x0))
  t193 = (v5585 ^ v5583)
  t194 = (v5587 * v5583)
  t195 = (v5598 >> 0x3c)
  t196 = (v5607 >> 0x20)
  t197 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
  t198 = (v5616 ^ v5594)
  t199 = (v5623 * v5583)
  t200 = (v5630 ^ v5315)
  t201 = (v5670 + v5662)
  t202 = zext<?>(v5680)
  t203 = concat(extract<63:8>(v5681), (((v5501 == 1) ? 0x1 : 0x0) & ((v5427 == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v5681), ((((v5501 == 1) ? 0x1 : 0x0) & ((v5427 == 1) ? 0x1 : 0x0)) & ((v5575 == 1) ? 0x1 : 0x0)))
  t205 = zext<?>(v5698)
  t206 = (v5745 ^ v5741)
  t207 = (v5747 * v5741)
  t208 = (v5758 >> 0x3c)
  t209 = (v5767 >> 0x20)
  t210 = (v5769 >> (zext<64>(extract<7:0>(v5760)) & 0x3f))
  t211 = (v5785 ^ v5783)
  t212 = (v5787 * v5783)
  t213 = (v5798 >> 0x3c)
  t214 = (v5807 >> 0x20)
  t215 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
  t216 = (v5776 ^ v5754)
  t217 = (v5823 * v5741)
  t218 = (v5816 ^ v5794)
  t219 = (v5834 * v5783)
  t220 = (v5830 ^ v5841)
  t221 = (v5894 ^ v5892)
  t222 = (v5896 * v5892)
  t223 = (v5907 >> 0x3c)
  t224 = (v5916 >> 0x20)
  t225 = (v5918 >> (zext<64>(extract<7:0>(v5909)) & 0x3f))
  t226 = (v5925 ^ v5903)
  t227 = (v5932 * v5892)
  t228 = (v5939 ^ v5841)
  t229 = (v5966 ^ v5964)
  t230 = (v5968 * v5964)
  t231 = (v5979 >> 0x3c)
  t232 = (v5988 >> 0x20)
  t233 = (v5990 >> (zext<64>(extract<7:0>(v5981)) & 0x3f))
  t234 = (v5997 ^ v5975)
  t235 = (v6004 * v5964)
  t236 = (v6011 ^ v5841)
  t237 = (v6038 ^ v6036)
  t238 = (v6040 * v6036)
  t239 = (v6051 >> 0x3c)
  t240 = (v6060 >> 0x20)
  t241 = (v6062 >> (zext<64>(extract<7:0>(v6053)) & 0x3f))
  t242 = (v6078 ^ v6076)
  t243 = (v6080 * v6076)
  t244 = (v6091 >> 0x3c)
  t245 = (v6100 >> 0x20)
  t246 = (v6102 >> (zext<64>(extract<7:0>(v6093)) & 0x3f))
  t247 = (v6069 ^ v6047)
  t248 = (v6116 * v6036)
  t249 = (v6109 ^ v6087)
  t250 = (v6127 * v6076)
  t251 = (v6134 ^ v6123)
  t252 = concat(extract<63:8>(v6047), ((v6153 == 0) ? 0x1 : 0x0))
  t253 = (v6161 ^ v5964)
  t254 = (v6163 * v5964)
  t255 = (v6174 >> 0x3c)
  t256 = (v6183 >> 0x20)
  t257 = (v6185 >> (zext<64>(extract<7:0>(v6176)) & 0x3f))
  t258 = (v6192 ^ v6170)
  t259 = (v6199 * v5964)
  t260 = (v6206 ^ v6123)
  t261 = concat(extract<63:8>(v6210), ((v6225 == 0) ? 0x1 : 0x0))
  t262 = (v2809 ^ v6233)
  t263 = (v6235 * v6233)
  t264 = (v6246 >> 0x3c)
  t265 = (v6255 >> 0x20)
  t266 = (v6257 >> (zext<64>(extract<7:0>(v6248)) & 0x3f))
  t267 = (v6264 ^ v6242)
  t268 = (v6271 * v6233)
  t269 = (v6278 ^ v6123)
  t270 = concat(extract<63:8>(v6210), (((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)))
  t271 = concat(extract<63:8>(v6282), ((v6304 == 0) ? 0x1 : 0x0))
  t272 = (v6316 ^ v6312)
  t273 = (v6318 * v6312)
  t274 = (v6329 >> 0x3c)
  t275 = (v6338 >> 0x20)
  t276 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
  t277 = (v6347 ^ v6325)
  t278 = (v6354 * v6312)
  t279 = (v6361 ^ v5841)
  t280 = (v6409 + v6401)
  t281 = concat(extract<63:8>(v6210), ((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0)))
  t282 = concat(0x47b07590fab3a, ((v5958 == 1) ? 0x1 : 0x0))
  t283 = concat(0x47b07590fab3a, (((v5958 == 1) ? 0x1 : 0x0) & ((v5886 == 1) ? 0x1 : 0x0)))
  t284 = concat(extract<63:8>(v6401), ((v6030 == 1) ? 0x1 : 0x0))
  t285 = concat(extract<63:8>(v6401), (((v6030 == 1) ? 0x1 : 0x0) & ((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0))))
  t286 = concat(extract<63:8>(v6401), ((((v6030 == 1) ? 0x1 : 0x0) & ((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0))) & (((v5958 == 1) ? 0x1 : 0x0) & ((v5886 == 1) ? 0x1 : 0x0))))
  t287 = zext<?>(v6482)
  t288 = (v6535 * v6545)
  t289 = (v6661 + v6653)
  t290 = zext<?>(v6773)
  t291 = zext<?>(v6809)
  t292 = zext<?>(v6817)
  t293 = zext<?>(v6827)
  t294 = zext<?>(v6835)
  t295 = zext<?>(v6851)
  t296 = (v6868 << 0x1a)
  t297 = (v6818 | v6876)
  t298 = (v6890 & v6892)
  t299 = (v6883 & v6912)
  t300 = (v6914 | v6894)
  t301 = (v6928 * v6921)
  t302 = (v6930 - v6934)
  t303 = (v6971 ^ v6967)
  t304 = (v6973 * v6967)
  t305 = (v6984 >> 0x3c)
  t306 = (v6993 >> 0x20)
  t307 = (v6995 >> (zext<64>(extract<7:0>(v6986)) & 0x3f))
  t308 = (v7002 ^ v6980)
  t309 = (v6969 ^ v7016)
  t310 = (v7018 * v7016)
  t311 = (v7029 >> 0x3c)
  t312 = (v7038 >> 0x20)
  t313 = (v7040 >> (zext<64>(extract<7:0>(v7031)) & 0x3f))
  t314 = (v7009 * v6967)
  t315 = (v7047 ^ v7025)
  t316 = (v7058 * v7016)
  t317 = zext<?>(v7069)
  t318 = zext<?>(v7072)
  t319 = (v7065 ^ v7054)
  t320 = (v7087 ^ v7080)
  t321 = (v7096 + v7089)
  t322 = (v7106 ^ v7080)
  t323 = (v7115 + v7108)
  t324 = zext<?>(v7136)
  t325 = concat(extract<63:8>(v7137), (extract<7:0>(v7080) ^ 0x5e))
  t326 = concat(extract<63:8>(v7137), ((extract<7:0>(v7080) ^ 0x5e) + 0x31))
  t327 = zext<?>(v7154)
  t328 = concat(extract<63:8>(v7155), (extract<7:0>(v7080) ^ 0x12))
  t329 = concat(extract<63:8>(v7155), ((extract<7:0>(v7080) ^ 0x12) + 0x65))
  t330 = concat(extract<63:8>(v7172), (extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)))
  t331 = zext<?>(v7182)
  t332 = zext<?>(v7185)
  t333 = concat(extract<63:8>(v7172), ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) | ((extract<7:0>(v7080) ^ 0x5e) + 0x31)))
  t334 = concat(extract<63:8>(v7186), (extract<7:0>((v7174 + v7146)) - ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) | ((extract<7:0>(v7080) ^ 0x5e) + 0x31))))
  t335 = zext<?>(v7207)
  t336 = zext<?>(v7226)
  t337 = zext<?>(v7238)
  t338 = zext<?>(v7264)
  t339 = zext<?>(v7269)
  t340 = zext<?>(v7284)
  t341 = zext<?>(v7289)
  t342 = zext<?>(v7304)
  t343 = zext<?>(v7312)
  t344 = zext<?>(v7315)
  t345 = zext<?>(v7323)
  t346 = zext<?>(v7326)
  t347 = zext<?>(v7334)
  t348 = concat(extract<63:8>(v7335), (((extract<7:0>(v7080) ^ 0x5e) + 0x31) & 0x1f))
  t349 = zext<?>(v7344)
  t350 = concat(extract<63:8>(v7345), (((extract<7:0>(v7080) ^ 0x12) + 0x65) & 0x1f))
  t351 = concat(extract<63:8>(v7183), ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) & 0x1f))
  t352 = concat(extract<63:8>(v7195), (extract<7:0>((v7174 + v7146)) & 0x1f))
  t353 = concat(extract<63:8>(v7137), (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5))
  t354 = concat(extract<63:8>(v7155), (((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5))
  t355 = concat(extract<63:8>(v7155), ((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)))
  t356 = zext<?>(v7398)
  t357 = concat(extract<63:8>(v7399), (((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) | (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)))
  t358 = concat(extract<63:8>(v7155), ((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) + (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7410)))
  t359 = concat(extract<63:8>(v7186), ((extract<7:0>((v7174 + v7146)) - ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) | ((extract<7:0>(v7080) ^ 0x5e) + 0x31))) & 0x1f))
  t360 = concat(extract<63:8>(v7155), (((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) + (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7410)) - ((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) | (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7433))))
  t361 = concat(extract<63:8>(v7155), ((((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) + (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7410)) - ((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) | (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7433))) << 0x5))
  t362 = concat(extract<63:8>(v7155), (((((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) + (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7410)) - ((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) | (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7433))) << 0x5) | ((extract<7:0>((v7174 + v7146)) - ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) | ((extract<7:0>(v7080) ^ 0x5e) + 0x31))) & 0x1f)))
  t363 = zext<?>(v7461)
  t364 = zext<?>(v7464)
  t365 = zext<?>(v7474)
  t366 = zext<?>(v7482)
  t367 = zext<?>(v7485)
  t368 = zext<?>(v7490)
  t369 = zext<?>(v7503)
  t370 = zext<?>(v7511)
  t371 = zext<?>(v7521)
  t372 = zext<?>(v7529)
  t373 = zext<?>(v7537)
  t374 = zext<?>(v7545)
  t375 = concat(extract<63:16>(v7512), (extract<15:0>(v7511) + zext<?>(v7555)))
  t376 = concat(extract<63:16>(v7538), ((extract<15:0>(v7537) + extract<15:0>(v3605)) + zext<?>(v7571)))
  t377 = zext<?>(v7585)
  t378 = zext<?>(v7596)
  t379 = zext<?>(v7604)
  t380 = zext<?>(v7616)
  t381 = zext<?>(v7626)
  t382 = (v7117 >> 0x1a)
  t383 = zext<?>(v7641)
  t384 = zext<?>(v7661)
  t385 = zext<?>(v7666)
  t386 = zext<?>(v7674)
  t387 = zext<?>(v7682)
  t388 = zext<?>(v7687)
  t389 = zext<?>(v7694)
  t390 = zext<?>(v7701)
  t391 = zext<?>(v7711)
  t392 = zext<?>(v7719)
  t393 = zext<?>(v7730)
  t394 = zext<?>(v7739)
  t395 = zext<?>(v7747)
  t396 = zext<?>(v7755)
  t397 = zext<?>(v7762)
  t398 = zext<?>(v7770)
  t399 = zext<?>(v7773)
  t400 = zext<?>(v7776)
  t401 = zext<?>(v7789)
  t402 = zext<?>(v7799)
  t403 = zext<?>(v7809)
  t404 = zext<?>(v7819)
  t405 = concat(extract<63:8>(v7820), (extract<7:0>(v7817) ^ 0xca))
  t406 = concat(extract<63:8>(v7820), ((extract<7:0>(v7817) ^ 0xca) + 0x92))
  t407 = zext<?>(v7837)
  t408 = zext<?>(v7847)
  t409 = zext<?>(v7855)
  t410 = zext<?>(v7863)
  t411 = concat(0x0, (((~(v7880) & ~(v7884)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v7888)
  t413 = zext<?>(v7897)
  t414 = zext<?>(v7906)
  t415 = zext<?>(v7915)
  t416 = zext<?>(v7932)
  t417 = zext<?>(v7941)
  t418 = concat(extract<63:16>(v7848), ((extract<15:0>(v7847) + extract<15:0>(v7837)) + zext<?>(v7951)))
  t419 = zext<?>(v7965)
  t420 = zext<?>(v7976)
  t421 = zext<?>(v7984)
  t422 = zext<?>(v7992)
  t423 = zext<?>(v8000)
  t424 = zext<?>(v8003)
  t425 = zext<?>(v8013)
  t426 = zext<?>(v8023)
  t427 = zext<?>(v8034)
  t428 = concat(extract<63:8>(v8035), (extract<7:0>(v8032) ^ 0xb7))
  t429 = concat(extract<63:8>(v8035), ((extract<7:0>(v8032) ^ 0xb7) + 0x12))
  t430 = zext<?>(v8054)
  t431 = zext<?>(v8066)
  t432 = zext<?>(v8087)
  t433 = zext<?>(v8099)
  t434 = zext<?>(v8116)
  t435 = zext<?>(v8126)
  t436 = zext<?>(v8140)
  t437 = zext<?>(v8150)
  t438 = zext<?>(v8162)
  t439 = zext<?>(v8170)
  t440 = zext<?>(v8180)
  t441 = zext<?>(v8194)
  t442 = zext<?>(v8202)
  t443 = zext<?>(v8218)
  t444 = zext<?>(v8227)
  t445 = zext<?>(v8237)
  t446 = zext<?>(v8245)
  t447 = zext<?>(v8250)
  t448 = zext<?>(v8270)
  t449 = zext<?>(v8278)
  t450 = zext<?>(v8285)
  t451 = zext<?>(v8293)
  t452 = zext<?>(v8303)
  t453 = zext<?>(v8313)
  t454 = zext<?>(v8333)
  t455 = zext<?>(v8362)
  t456 = concat(extract<63:8>(v8377), (extract<7:0>(v8377) ^ 0x2e))
  t457 = concat(extract<63:8>(v8377), ((extract<7:0>(v8377) ^ 0x2e) + 0x7d))
  t458 = zext<?>(v8394)
  t459 = concat(extract<63:16>(v8294), (extract<15:0>(v8293) + zext<?>(v8404)))
  t460 = concat(extract<63:16>(v8395), ((extract<15:0>(v8394) + extract<15:0>(v7965)) + zext<?>(v8420)))
  t461 = zext<?>(v8434)
  t462 = zext<?>(v8445)
  t463 = zext<?>(v8455)
  t464 = zext<?>(v8460)
  t465 = zext<?>(v8468)
  t466 = zext<?>(v8475)
  t467 = zext<?>(v8483)
  t468 = zext<?>(v8488)
  t469 = zext<?>(v8495)
  t470 = zext<?>(v8505)
  t471 = zext<?>(v8520)
  t472 = concat(0x0, (((~(v8525) & ~(v8529)) == 1) ? 0x1 : 0x0))
  t473 = zext<?>(v8533)
  t474 = zext<?>(v8541)
  t475 = zext<?>(v8548)
  t476 = zext<?>(v8556)
  t477 = zext<?>(v8561)
  t478 = zext<?>(v8569)
  t479 = zext<?>(v8574)
  t480 = zext<?>(v8583)
  t481 = zext<?>(v8592)
  t482 = zext<?>(v8601)
  t483 = zext<?>(v8610)
  t484 = zext<?>(v8619)
  t485 = zext<?>(v8628)
  t486 = zext<?>(v8636)
  t487 = zext<?>(v8647)
  t488 = zext<?>(v8656)
  t489 = zext<?>(v8665)
  t490 = zext<?>(v8676)
  t491 = zext<?>(v8684)
  t492 = zext<?>(v8689)
  t493 = zext<?>(v8697)
  t494 = zext<?>(v8700)
  t495 = concat(extract<63:16>(v8701), (extract<15:0>(v8700) + zext<?>(v8714)))
  t496 = concat(extract<63:16>(v8435), (extract<15:0>(v8434) + zext<?>(v8730)))
  t497 = zext<?>(v8744)
  t498 = zext<?>(v8753)
  t499 = zext<?>(v8764)
  t500 = zext<?>(v8772)
  t501 = zext<?>(v8780)
  t502 = zext<?>(v8783)
  t503 = zext<?>(v8793)
  t504 = zext<?>(v8796)
  t505 = zext<?>(v8806)
  t506 = zext<?>(v8811)
  t507 = zext<?>(v8822)
  t508 = zext<?>(v8830)
  t509 = zext<?>(v8835)
  t510 = zext<?>(v8843)
  t511 = zext<?>(v8853)
  t512 = zext<?>(v8861)
  t513 = zext<?>(v8869)
  t514 = concat(extract<63:16>(v8844), (extract<15:0>(v8843) + zext<?>(v8881)))
  t515 = concat(extract<63:16>(v8862), ((extract<15:0>(v8861) + extract<15:0>(v8753)) + zext<?>(v8897)))
  t516 = zext<?>(v8911)
  t517 = zext<?>(v8922)
  t518 = zext<?>(v8930)
  t519 = zext<?>(v8940)
  t520 = zext<?>(v8950)
  t521 = (v8958 >> 0x1a)
  t522 = zext<?>(v8967)
  t523 = zext<?>(v8978)
  t524 = zext<?>(v8985)
  t525 = zext<?>(v8993)
  t526 = zext<?>(v9002)
  t527 = zext<?>(v9010)
  t528 = zext<?>(v9020)
  t529 = zext<?>(v9027)
  t530 = zext<?>(v9035)
  t531 = zext<?>(v9046)
  t532 = zext<?>(v9055)
  t533 = zext<?>(v9062)
  t534 = zext<?>(v9070)
  t535 = zext<?>(v9078)
  t536 = zext<?>(v9085)
  t537 = zext<?>(v9095)
  t538 = zext<?>(v9098)
  t539 = zext<?>(v9107)
  t540 = zext<?>(v9115)
  t541 = zext<?>(v9125)
  t542 = zext<?>(v9135)
  t543 = zext<?>(v9143)
  t544 = zext<?>(v9151)
  t545 = concat(0x0, (((~(v9168) & ~(v9172)) == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v9176)
  t547 = zext<?>(v9185)
  t548 = zext<?>(v9194)
  t549 = zext<?>(v9203)
  t550 = zext<?>(v9220)
  t551 = zext<?>(v9229)
  t552 = concat(extract<63:16>(v9136), ((extract<15:0>(v9135) + extract<15:0>(v9125)) + zext<?>(v9239)))
  t553 = zext<?>(v9263)
  t554 = zext<?>(v9274)
  t555 = zext<?>(v9282)
  t556 = zext<?>(v9323)
  t557 = zext<?>(v9331)
  t558 = zext<?>(v9339)
  t559 = zext<?>(v9347)
  t560 = zext<?>(v9355)
  t561 = (v9415 << 0x1a)
  t562 = (v9340 | v9436)
  t563 = (v9443 & v9450)
  t564 = (v9452 + v6894)
  t565 = (v9467 * v9459)
  t566 = (v9469 - v9473)
  t567 = concat(0x0, ((v5575 == 1) ? 0x1 : 0x0))
  t568 = concat(0x0, (((v5575 == 1) ? 0x1 : 0x0) & ((v5427 == 1) ? 0x1 : 0x0)))
  t569 = concat(extract<63:8>(v9116), ((v5501 == 1) ? 0x1 : 0x0))
  t570 = concat(0x0, ((((v5575 == 1) ? 0x1 : 0x0) & ((v5427 == 1) ? 0x1 : 0x0)) & ((v5501 == 1) ? 0x1 : 0x0)))
  t571 = zext<?>(v9612)
  t572 = concat(0x0, ((v6030 == 1) ? 0x1 : 0x0))
  t573 = concat(0x0, (((v6030 == 1) ? 0x1 : 0x0) & ((v5958 == 1) ? 0x1 : 0x0)))
  t574 = concat(0x0, ((((v6030 == 1) ? 0x1 : 0x0) & ((v5958 == 1) ? 0x1 : 0x0)) & ((v5886 == 1) ? 0x1 : 0x0)))
  t575 = concat(0x0, ((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0)))
  t576 = concat(0x0, (((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0)) & ((((v6030 == 1) ? 0x1 : 0x0) & ((v5958 == 1) ? 0x1 : 0x0)) & ((v5886 == 1) ? 0x1 : 0x0))))
  t577 = zext<?>(v9659)
  t578 = (v9796 ^ v7080)
  t579 = (v9805 * v9798)
  t580 = (v9807 - v9817)
  t581 = (v9853 + v9845)
  t582 = (v9904 * v9906)
  t583 = concat(0xd7cabe6fde5477, ((v5575 == 1) ? 0x1 : 0x0))
  t584 = concat(0xd7cabe6fde5477, (((v5575 == 1) ? 0x1 : 0x0) & ((v5501 == 1) ? 0x1 : 0x0)))
  t585 = concat(extract<63:8>(v9116), ((v5427 == 1) ? 0x1 : 0x0))
  t586 = concat(extract<63:8>(v9116), 0x0)
  t587 = concat(0x97343ae0b01b, ((v6030 == 1) ? 0x1 : 0x0))
  t588 = concat(0x97343ae0b01b, (((v6030 == 1) ? 0x1 : 0x0) & ((v5886 == 1) ? 0x1 : 0x0)))
  t589 = concat(0x97343ae0b01b, ((v6153 == 0) ? 0x1 : 0x0))
  t590 = concat(0x97343ae0b01b, (((v6153 == 0) ? 0x1 : 0x0) | ((v6304 == 0) ? 0x1 : 0x0)))
  t591 = concat(0x97343ae0b01b, ((((v6153 == 0) ? 0x1 : 0x0) | ((v6304 == 0) ? 0x1 : 0x0)) | ((v6225 == 0) ? 0x1 : 0x0)))
  t592 = concat(0xffc11481fbcbd5, ((v5958 == 1) ? 0x1 : 0x0))
  t593 = concat(0xffc11481fbcbd5, (((v5958 == 1) ? 0x1 : 0x0) & ((((v6153 == 0) ? 0x1 : 0x0) | ((v6304 == 0) ? 0x1 : 0x0)) | ((v6225 == 0) ? 0x1 : 0x0))))
  t594 = concat(0xffc11481fbcbd5, ((((v5958 == 1) ? 0x1 : 0x0) & ((((v6153 == 0) ? 0x1 : 0x0) | ((v6304 == 0) ? 0x1 : 0x0)) | ((v6225 == 0) ? 0x1 : 0x0))) & (((v6030 == 1) ? 0x1 : 0x0) & ((v5886 == 1) ? 0x1 : 0x0))))
  t595 = concat(0x97343ae0b01b, (((((v6153 == 0) ? 0x1 : 0x0) | ((v6304 == 0) ? 0x1 : 0x0)) | ((v6225 == 0) ? 0x1 : 0x0)) & ((((v6030 == 1) ? 0x1 : 0x0) & ((v5958 == 1) ? 0x1 : 0x0)) & ((v5886 == 1) ? 0x1 : 0x0))))
  t596 = zext<?>(v10288)
  t597 = (v10300 + v6365)
  t598 = (v10316 - v10217)
  t599 = (v10460 + v5634)
  t600 = zext<?>(v10476)
  t601 = concat(extract<63:8>(v10477), (extract<7:0>(v10468) - 0x16))
  t602 = zext<?>(v10487)
  t603 = concat(extract<63:16>(v10488), 0x0)
  t604 = zext<?>(v10494)
  t605 = concat(extract<63:8>(v10495), 0x16)
  t606 = (v10308 >> 0x38)
  t607 = concat(extract<63:8>(v10528), (extract<7:0>(v10528) - 0x16))
  t608 = zext<?>(v10551)
  t609 = concat(extract<63:16>(v10552), 0x0)
  t610 = (v10468 >> 0x8)
  t611 = (v10565 - v10558)
  t612 = (v11006 * v10813)
  t613 = (v11114 * v10813)
  t614 = (v11116 + v11095)
  t615 = (v11120 - v10999)
  t616 = (v11136 + v11128)
  t617 = (v11658 ^ v11654)
  t618 = (v11660 * v11654)
  t619 = (v11671 >> 0x3c)
  t620 = (v11680 >> 0x20)
  t621 = (v11682 >> (zext<64>(extract<7:0>(v11673)) & 0x3f))
  t622 = (v11689 ^ v11667)
  t623 = (v11706 * v11654)
  t624 = (v11719 ^ v11717)
  t625 = (v11721 * v11717)
  t626 = (v11732 >> 0x3c)
  t627 = (v11741 >> 0x20)
  t628 = (v11743 >> (zext<64>(extract<7:0>(v11734)) & 0x3f))
  t629 = (v11750 ^ v11728)
  t630 = (v11757 * v11717)
  t631 = (v11713 ^ v11764)
  t632 = (v11777 ^ v11768)
  t633 = (v11788 ^ v11786)
  t634 = (v11790 * v11786)
  t635 = (v11801 >> 0x3c)
  t636 = (v11810 >> 0x20)
  t637 = (v11812 >> (zext<64>(extract<7:0>(v11803)) & 0x3f))
  t638 = (v11819 ^ v11797)
  t639 = (v11826 * v11786)
  t640 = (v11833 ^ v11775)
  t641 = (v11855 ^ v11837)
  t642 = (v11857 | v11779)
  t643 = concat(0x0, ((v11876 == 1) ? 0x1 : 0x0))
  t644 = zext<?>(v11891)
  t645 = (v11903 ^ v11901)
  t646 = (v11905 * v11901)
  t647 = (v11916 >> 0x3c)
  t648 = (v11925 >> 0x20)
  t649 = (v11927 >> (zext<64>(extract<7:0>(v11918)) & 0x3f))
  t650 = (v11934 ^ v11912)
  t651 = (v12140 * v11901)
  t652 = (v12147 ^ v11775)
  t653 = (v12158 ^ v12151)
  t654 = concat(0x0, ((v12165 == 1) ? 0x1 : 0x0))
  t655 = zext<?>(v12191)
  t656 = (v11698 * v12192)
  t657 = (v12218 - v12210)
  t658 = (v12330 + v12245)
  t659 = (v23420 + v23422)
  t660 = (v23440 + v23442)
  t661 = extract<63:56>(v2059)
  t662 = extract<55:48>(v2059)
  t663 = extract<47:40>(v2059)
  t664 = extract<39:32>(v2059)
  t665 = extract<31:24>(v2059)
  t666 = extract<23:16>(v2059)
  t667 = extract<15:8>(v2059)
  t668 = extract<63:56>(v2050)
  t669 = extract<55:48>(v2050)
  t670 = extract<47:40>(v2050)
  t671 = extract<39:32>(v2050)
  t672 = extract<31:24>(v2050)
  t673 = extract<23:16>(v2050)
  t674 = extract<15:8>(v2050)
  t675 = extract<63:56>(v2056)
  t676 = extract<55:48>(v2056)
  t677 = extract<47:40>(v2056)
  t678 = extract<39:32>(v2056)
  t679 = extract<31:24>(v2056)
  t680 = extract<23:16>(v2056)
  t681 = extract<15:8>(v2056)
  t682 = extract<63:56>(v2048)
  t683 = extract<55:48>(v2048)
  t684 = extract<47:40>(v2048)
  t685 = extract<39:32>(v2048)
  t686 = extract<31:24>(v2048)
  t687 = extract<23:16>(v2048)
  t688 = extract<15:8>(v2048)
  t689 = extract<63:56>(v2049)
  t690 = extract<55:48>(v2049)
  t691 = extract<47:40>(v2049)
  t692 = extract<39:32>(v2049)
  t693 = extract<31:24>(v2049)
  t694 = extract<23:16>(v2049)
  t695 = extract<15:8>(v2049)
  t696 = extract<63:56>(v2055)
  t697 = extract<55:48>(v2055)
  t698 = extract<47:40>(v2055)
  t699 = extract<39:32>(v2055)
  t700 = extract<31:24>(v2055)
  t701 = extract<23:16>(v2055)
  t702 = extract<15:8>(v2055)
  t703 = extract<63:56>(v2054)
  t704 = extract<55:48>(v2054)
  t705 = extract<47:40>(v2054)
  t706 = extract<39:32>(v2054)
  t707 = extract<31:24>(v2054)
  t708 = extract<23:16>(v2054)
  t709 = extract<15:8>(v2054)
  t710 = extract<63:56>(v2051)
  t711 = extract<55:48>(v2051)
  t712 = extract<47:40>(v2051)
  t713 = extract<39:32>(v2051)
  t714 = extract<31:24>(v2051)
  t715 = extract<23:16>(v2051)
  t716 = extract<15:8>(v2051)
  t717 = extract<63:56>(v2247)
  t718 = extract<55:48>(v2247)
  t719 = extract<47:40>(v2247)
  t720 = extract<39:32>(v2247)
  t721 = extract<31:24>(v2247)
  t722 = extract<23:16>(v2247)
  t723 = extract<15:8>(v2247)
  t724 = extract<63:56>(v2058)
  t725 = extract<55:48>(v2058)
  t726 = extract<47:40>(v2058)
  t727 = extract<39:32>(v2058)
  t728 = extract<31:24>(v2058)
  t729 = extract<23:16>(v2058)
  t730 = extract<15:8>(v2058)
  t731 = extract<63:56>(v2053)
  t732 = extract<55:48>(v2053)
  t733 = extract<47:40>(v2053)
  t734 = extract<39:32>(v2053)
  t735 = extract<31:24>(v2053)
  t736 = extract<23:16>(v2053)
  t737 = extract<15:8>(v2053)
  t738 = extract<63:56>(v2057)
  t739 = extract<55:48>(v2057)
  t740 = extract<47:40>(v2057)
  t741 = extract<39:32>(v2057)
  t742 = extract<31:24>(v2057)
  t743 = extract<23:16>(v2057)
  t744 = extract<15:8>(v2057)
  t745 = extract<63:56>(v2877)
  t746 = extract<55:48>(v2877)
  t747 = extract<47:40>(v2877)
  t748 = extract<39:32>(v2877)
  t749 = extract<31:24>(v2877)
  t750 = extract<23:16>(v2877)
  t751 = extract<15:8>(v2877)
  t752 = extract<63:56>(v2939)
  t753 = extract<55:48>(v2939)
  t754 = extract<47:40>(v2939)
  t755 = extract<39:32>(v2939)
  t756 = extract<31:24>(v2939)
  t757 = extract<23:16>(v2939)
  t758 = extract<15:8>(v2939)
  t759 = extract<63:56>(v2952)
  t760 = extract<55:48>(v2952)
  t761 = extract<47:40>(v2952)
  t762 = extract<39:32>(v2952)
  t763 = extract<31:24>(v2952)
  t764 = extract<23:16>(v2952)
  t765 = extract<15:8>(v2952)
  t766 = extract<63:56>(v2965)
  t767 = extract<55:48>(v2965)
  t768 = extract<47:40>(v2965)
  t769 = extract<39:32>(v2965)
  t770 = extract<31:24>(v2965)
  t771 = extract<23:16>(v2965)
  t772 = extract<15:8>(v2965)
  t773 = extract<63:56>(v3019)
  t774 = extract<55:48>(v3019)
  t775 = extract<47:40>(v3019)
  t776 = extract<39:32>(v3019)
  t777 = extract<31:24>(v3019)
  t778 = extract<23:16>(v3019)
  t779 = extract<15:8>(v3019)
  t780 = extract<63:56>(v3281)
  t781 = extract<55:48>(v3281)
  t782 = extract<47:40>(v3281)
  t783 = extract<39:32>(v3281)
  t784 = extract<31:24>(v3281)
  t785 = extract<23:16>(v3281)
  t786 = extract<15:8>(v3281)
  t787 = extract<31:0>(v3428)
  t788 = (v3434 & 0xfffff)
  t789 = (v3445 >> 0x1e)
  t790 = extract<63:56>(v3451)
  t791 = extract<55:48>(v3451)
  t792 = extract<47:40>(v3451)
  t793 = extract<39:32>(v3451)
  t794 = extract<31:24>(v3450)
  t795 = extract<23:16>(v3450)
  t796 = extract<15:8>(v3450)
  t797 = extract<31:0>((0x6 + v3451))
  t798 = (extract<7:0>((0x6 + v3451)) - 0x1f)
  t799 = (v3450 + 0x7)
  t800 = (extract<7:0>((0x6 + v3451)) - extract<7:0>(v3482))
  t801 = extract<31:0>(v3448)
  t802 = (v3521 >> (zext<32>((((((v3478 == 0) ? 0x1 : 0x0) - zext<?>(v3493)) << 0x5) | extract<7:0>(v3482))) & 0x1f))
  t803 = (v3524 & extract<31:0>(v3448))
  t804 = extract<31:0>((v3544 * 0x2))
  t805 = extract<63:56>(v3448)
  t806 = extract<55:48>(v3448)
  t807 = extract<47:40>(v3448)
  t808 = extract<39:32>(v3448)
  t809 = extract<31:24>(v3448)
  t810 = extract<23:16>(v3448)
  t811 = extract<15:8>(v3448)
  t812 = extract<31:0>((v3525 + v3448))
  t813 = (v3580 - v3562)
  t814 = (v3580 & 0xfffff)
  t815 = extract<31:0>(v3567)
  t816 = (v3602 >> 0x14)
  t817 = extract<31:24>(v3605)
  t818 = extract<23:16>(v3605)
  t819 = extract<15:8>(v3605)
  t820 = (v3524 >> 0x14)
  t821 = (v3632 >> 0x13)
  t822 = extract<31:24>(v3635)
  t823 = extract<23:16>(v3635)
  t824 = extract<15:8>(v3635)
  t825 = (v3524 >> 0x13)
  t826 = (v3650 & v3635)
  t827 = (v3585 & 0xfffff)
  t828 = (v3594 - v3666)
  t829 = (v3594 - v3437)
  t830 = (extract<31:0>(v3698) - extract<31:0>(v3682))
  t831 = (v3706 << 0x14)
  t832 = (v3717 | v3666)
  t833 = (v3725 & 0x1fff)
  t834 = (v3706 >> 0x6)
  t835 = (v3745 & 0x3f)
  t836 = (v3753 * 0x1f61)
  t837 = (v3737 * 0x1fe0)
  t838 = (v3766 + v3761)
  t839 = (v3725 & 0x3ffe000)
  t840 = (v3782 >> 0xd)
  t841 = (v3790 * 0x160)
  t842 = (v3771 + v3798)
  t843 = (v3790 * 0x1f61)
  t844 = (v3812 >> 0xd)
  t845 = (v3819 + v3803)
  t846 = (v3737 * 0x160)
  t847 = (v3836 >> 0xd)
  t848 = (v3843 + v3827)
  t849 = (v3737 * 0x1f61)
  t850 = (v3812 << 0xd)
  t851 = (v3876 + v3871)
  t852 = (v3836 << 0xd)
  t853 = extract<31:0>((v3885 + v3894))
  t854 = extract<31:0>((v3894 + v3885))
  t855 = (v3904 + 0xaba71)
  t856 = (v3884 & 0x3ffffff)
  t857 = (v3901 & 0x3ffffff)
  t858 = (v3901 & 0xfffff)
  t859 = (v3907 & 0xfffff)
  t860 = (v3948 >> 0xc)
  t861 = (v3930 >> 0x14)
  t862 = (v3871 - v3920)
  t863 = (v3930 - v3920)
  t864 = ((extract<31:0>(v3991) + v3851) + zext<?>(v3995))
  t865 = (v4001 << 0x6)
  t866 = (v3948 - v3938)
  t867 = (v4010 + extract<31:0>(v4026))
  t868 = (v4038 + 0xb7c)
  t869 = (v4047 << 0x8)
  t870 = (v4058 | v3958)
  t871 = (v4047 >> 0xb)
  t872 = (v3948 >> 0x13)
  t873 = (v4082 & v4074)
  t874 = (v4066 & v3907)
  t875 = (v4066 + v3907)
  t876 = extract<31:0>((v4101 * 0x2))
  t877 = (v4110 - v4119)
  t878 = (v4066 & 0xfffff)
  t879 = (v4110 & 0xfffff)
  t880 = (v4124 & 0xfffff)
  t881 = (v4143 - v4153)
  t882 = (v4143 - v4135)
  t883 = (extract<31:0>(v4185) - extract<31:0>(v4169))
  t884 = (v4124 << 0x5)
  t885 = (v4204 + v4193)
  t886 = (v4153 >> 0x13)
  t887 = extract<31:0>((v4222 + (v4194 * 0x2)))
  t888 = (v4229 + 0x6f8)
  t889 = (v4124 << 0x6)
  t890 = (v4232 & v4243)
  t891 = (v4212 - v4269)
  t892 = (v4277 + 0xb7c)
  t893 = (v4288 >> 0x7)
  t894 = (v4297 & 0x1f)
  t895 = (v4305 & v4124)
  t896 = extract<31:0>((v4316 * 0x2))
  t897 = (v4124 + v4305)
  t898 = (v4326 - v4323)
  t899 = (v4326 & 0xfffff)
  t900 = (v4348 - v4305)
  t901 = (v4337 & 0xfffff)
  t902 = (v4348 - v4372)
  t903 = extract<31:0>(v4388)
  t904 = (v4396 << 0x14)
  t905 = (v4399 | v4372)
  t906 = (v4407 & 0x1fff)
  t907 = (extract<31:0>(v4388) >> 0x6)
  t908 = (v4427 & 0x3f)
  t909 = (v4435 * 0x94b)
  t910 = extract<31:0>((v4420 + (v4420 * 0x8)))
  t911 = extract<31:0>((v4449 + (v4449 * 0x2)))
  t912 = (v4451 + v4419)
  t913 = (v4454 + v4443)
  t914 = (v4407 & 0x3ffe000)
  t915 = (v4474 >> 0xd)
  t916 = (v4482 * 0x121a)
  t917 = (v4463 + v4490)
  t918 = (v4419 * 0x121a)
  t919 = (v4504 >> 0xd)
  t920 = (v4511 + v4495)
  t921 = (v4482 * 0x94b)
  t922 = (v4528 >> 0xd)
  t923 = (v4535 + v4519)
  t924 = (v4419 * 0x94b)
  t925 = (v4504 << 0xd)
  t926 = (v4528 << 0xd)
  t927 = (v4565 + v4552)
  t928 = extract<31:0>((v4574 + v4558))
  t929 = extract<31:0>((v4558 + v4574))
  t930 = (v4585 + 0xae328)
  t931 = extract<63:56>(v4589)
  t932 = extract<55:48>(v4589)
  t933 = extract<47:40>(v4589)
  t934 = extract<39:32>(v4589)
  t935 = extract<31:24>(v4588)
  t936 = extract<23:16>(v4588)
  t937 = extract<15:8>(v4588)
  t938 = (v4573 & 0x3ffffff)
  t939 = (v4582 & 0x3ffffff)
  t940 = (v4582 & 0xfffff)
  t941 = (v4588 & 0xfffff)
  t942 = (v4620 >> 0x14)
  t943 = (v4552 - v4610)
  t944 = (v4620 - v4610)
  t945 = ((extract<31:0>(v4671) + v4543) + zext<?>(v4675))
  t946 = (v4681 << 0x6)
  t947 = (v4638 - v4630)
  t948 = extract<31:0>((v4706 + v4691))
  t949 = (v4714 + 0x961)
  t950 = extract<63:56>(v4718)
  t951 = extract<55:48>(v4718)
  t952 = extract<47:40>(v4718)
  t953 = extract<39:32>(v4718)
  t954 = extract<31:24>(v4717)
  t955 = extract<23:16>(v4717)
  t956 = extract<15:8>(v4717)
  t957 = (v4717 << 0x14)
  t958 = extract<63:56>(v4738)
  t959 = extract<55:48>(v4738)
  t960 = extract<47:40>(v4738)
  t961 = extract<39:32>(v4738)
  t962 = extract<31:24>(v4737)
  t963 = extract<23:16>(v4737)
  t964 = extract<15:8>(v4737)
  t965 = extract<31:0>((v4738 + v4639))
  t966 = extract<31:0>((v4772 + v4772))
  t967 = (extract<7:0>((v4738 + v4639)) & 0x1f)
  t968 = ((extract<7:0>((v4738 + v4639)) & 0x1f) - ((extract<7:0>((v4738 + v4639)) - extract<7:0>((v4772 + v4772))) & 0x1f))
  t969 = extract<63:56>(v4761)
  t970 = extract<55:48>(v4761)
  t971 = extract<47:40>(v4761)
  t972 = extract<39:32>(v4761)
  t973 = extract<31:24>((v4738 + v4639))
  t974 = extract<23:16>((v4738 + v4639))
  t975 = extract<15:8>((v4738 + v4639))
  t976 = (v5412 - v5419)
  t977 = ((v5427 == 1) ? 0x1 : 0x0)
  t978 = (v5486 - v5493)
  t979 = (v5560 - v5567)
  t980 = ((v5575 == 1) ? 0x1 : 0x0)
  t981 = extract<63:56>(v5634)
  t982 = extract<55:48>(v5634)
  t983 = extract<47:40>(v5634)
  t984 = extract<39:32>(v5634)
  t985 = extract<31:24>(v5634)
  t986 = extract<23:16>(v5634)
  t987 = extract<15:8>(v5634)
  t988 = extract<31:0>(v5503)
  t989 = ((((v5501 == 1) ? 0x1 : 0x0) & ((v5427 == 1) ? 0x1 : 0x0)) & ((v5575 == 1) ? 0x1 : 0x0))
  t990 = zext<?>(v5697)
  t991 = (v5871 - v5878)
  t992 = ((v5886 == 1) ? 0x1 : 0x0)
  t993 = (v5943 - v5950)
  t994 = ((v5958 == 1) ? 0x1 : 0x0)
  t995 = (v6015 - v6022)
  t996 = ((v6030 == 1) ? 0x1 : 0x0)
  t997 = (v6138 - v6145)
  t998 = ((v6153 == 0) ? 0x1 : 0x0)
  t999 = (v6210 - v6217)
  t1000 = ((v6225 == 0) ? 0x1 : 0x0)
  t1001 = (v6282 - v6296)
  t1002 = ((v6304 == 0) ? 0x1 : 0x0)
  t1003 = extract<63:56>(v6365)
  t1004 = extract<55:48>(v6365)
  t1005 = extract<47:40>(v6365)
  t1006 = extract<39:32>(v6365)
  t1007 = extract<31:24>(v6365)
  t1008 = extract<23:16>(v6365)
  t1009 = extract<15:8>(v6365)
  t1010 = ((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0))
  t1011 = ((((v6030 == 1) ? 0x1 : 0x0) & ((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0))) & (((v5958 == 1) ? 0x1 : 0x0) & ((v5886 == 1) ? 0x1 : 0x0)))
  t1012 = zext<?>(v6481)
  t1013 = extract<63:56>(v6586)
  t1014 = extract<55:48>(v6586)
  t1015 = extract<47:40>(v6586)
  t1016 = extract<39:32>(v6586)
  t1017 = extract<31:24>(v6586)
  t1018 = extract<23:16>(v6586)
  t1019 = extract<15:8>(v6586)
  t1020 = (v4638 + v4737)
  t1021 = (v6773 & 0x3ffffff)
  t1022 = (v4717 >> 0x6)
  t1023 = (v6827 & 0x3f)
  t1024 = (v6835 + zext<?>(v6845))
  t1025 = extract<63:56>(v6894)
  t1026 = extract<55:48>(v6894)
  t1027 = extract<47:40>(v6894)
  t1028 = extract<39:32>(v6894)
  t1029 = extract<31:24>(v6894)
  t1030 = extract<23:16>(v6894)
  t1031 = extract<15:8>(v6894)
  t1032 = extract<63:56>(v6948)
  t1033 = extract<55:48>(v6948)
  t1034 = extract<47:40>(v6948)
  t1035 = extract<39:32>(v6948)
  t1036 = extract<31:24>(v6948)
  t1037 = extract<23:16>(v6948)
  t1038 = extract<15:8>(v6948)
  t1039 = extract<31:0>(v7065)
  t1040 = (v7069 ^ extract<31:0>(v7054))
  t1041 = extract<63:56>(v7080)
  t1042 = extract<55:48>(v7080)
  t1043 = extract<47:40>(v7080)
  t1044 = extract<39:32>(v7080)
  t1045 = extract<31:24>(v7080)
  t1046 = extract<23:16>(v7080)
  t1047 = extract<15:8>(v7080)
  t1048 = extract<31:0>(v7080)
  t1049 = extract<31:0>(v7174)
  t1050 = extract<31:0>((v7174 + v7146))
  t1051 = (v7072 ^ 0x95d8859c)
  t1052 = extract<63:56>(v7208)
  t1053 = extract<55:48>(v7208)
  t1054 = extract<47:40>(v7208)
  t1055 = extract<39:32>(v7208)
  t1056 = extract<31:24>(v7207)
  t1057 = extract<23:16>(v7207)
  t1058 = extract<15:8>(v7207)
  t1059 = extract<31:0>((0x6394aafc + v7208))
  t1060 = extract<31:24>((0x6394aafc + v7208))
  t1061 = extract<23:16>((0x6394aafc + v7208))
  t1062 = extract<15:8>((0x6394aafc + v7208))
  t1063 = (v7226 & 0xfffff)
  t1064 = extract<31:24>(v7238)
  t1065 = extract<23:16>(v7238)
  t1066 = extract<15:8>(v7238)
  t1067 = extract<63:56>(v7098)
  t1068 = extract<55:48>(v7098)
  t1069 = extract<47:40>(v7098)
  t1070 = extract<39:32>(v7098)
  t1071 = extract<31:24>(v7098)
  t1072 = extract<23:16>(v7098)
  t1073 = extract<15:8>(v7098)
  t1074 = extract<31:0>(v7098)
  t1075 = (v7264 & 0x3ffe000)
  t1076 = extract<31:24>(v7269)
  t1077 = extract<23:16>(v7269)
  t1078 = extract<15:8>(v7269)
  t1079 = extract<7:0>(v7269)
  t1080 = (v7284 & 0x1fff)
  t1081 = extract<31:24>(v7289)
  t1082 = extract<23:16>(v7289)
  t1083 = extract<15:8>(v7289)
  t1084 = (v7072 ^ 0xfdd157fc)
  t1085 = extract<31:0>(v7117)
  t1086 = (v7312 & 0x3ffe000)
  t1087 = (v7323 & 0x1fff)
  t1088 = extract<31:0>(v7146)
  t1089 = extract<31:0>(v7164)
  t1090 = (((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) & 0x1f) - (((extract<7:0>(v7080) ^ 0x12) + 0x65) & 0x1f))
  t1091 = extract<31:0>(v7390)
  t1092 = ((extract<7:0>((v7174 + v7146)) & 0x1f) - (((extract<7:0>(v7080) ^ 0x5e) + 0x31) & 0x1f))
  t1093 = ((extract<7:0>((v7174 + v7146)) & 0x1f) - ((extract<7:0>((v7174 + v7146)) - ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) | ((extract<7:0>(v7080) ^ 0x5e) + 0x31))) & 0x1f))
  t1094 = extract<31:0>(v6892)
  t1095 = (v7461 >> (zext<32>((((((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) + (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7410)) - ((((((extract<7:0>(v7080) ^ 0x12) + 0x65) >> 0x5) + zext<?>(v7384)) | (((extract<7:0>(v7080) ^ 0x5e) + 0x31) >> 0x5)) + zext<?>(v7433))) << 0x5) | ((extract<7:0>((v7174 + v7146)) - ((extract<7:0>(v3450) + ((extract<7:0>(v7080) ^ 0x12) + 0x65)) | ((extract<7:0>(v7080) ^ 0x5e) + 0x31))) & 0x1f))) & 0x1f))
  t1096 = (v7464 & extract<31:0>(v6892))
  t1097 = extract<31:0>((v7465 + v6892))
  t1098 = extract<31:0>((v7475 * 0x2))
  t1099 = (v7482 - v7485)
  t1100 = (v7464 >> 0x13)
  t1101 = (v7503 & v3635)
  t1102 = (v7464 & 0xfffff)
  t1103 = (v7482 & 0xfffff)
  t1104 = (v7464 >> 0x14)
  t1105 = (v7490 & 0xfffff)
  t1106 = (v7529 - v7545)
  t1107 = (v7529 - v7521)
  t1108 = (extract<31:0>(v7577) - extract<31:0>(v7561))
  t1109 = (v7585 << 0x14)
  t1110 = (v7596 | v7545)
  t1111 = (v7604 & 0x3ffe000)
  t1112 = (v7604 & 0x1fff)
  t1113 = (extract<31:0>(v7634) * v7626)
  t1114 = extract<63:56>(v7642)
  t1115 = extract<55:48>(v7642)
  t1116 = extract<47:40>(v7642)
  t1117 = extract<39:32>(v7642)
  t1118 = extract<31:24>(v7641)
  t1119 = extract<23:16>(v7641)
  t1120 = extract<15:8>(v7641)
  t1121 = (v7626 * v7326)
  t1122 = (v7616 >> 0xd)
  t1123 = (v7315 >> 0xd)
  t1124 = (v7626 * v7674)
  t1125 = (v7674 * v7666)
  t1126 = (v7666 * v7326)
  t1127 = (v7694 << 0xd)
  t1128 = (v7682 << 0xd)
  t1129 = (v7711 + v7661)
  t1130 = (v7719 + v7701)
  t1131 = (v7585 >> 0x6)
  t1132 = (v7739 & 0x3f)
  t1133 = (v7747 * v7326)
  t1134 = (v7719 & 0x3ffffff)
  t1135 = extract<31:0>((0x5d3ad025 + v7305))
  t1136 = extract<31:0>((v7305 + v7731))
  t1137 = (v7773 + 0x5d3ad025)
  t1138 = (v7730 & 0x3ffffff)
  t1139 = (v7730 & 0xfffff)
  t1140 = (v7776 & 0xfffff)
  t1141 = extract<31:0>(v7817)
  t1142 = (v7770 >> 0x14)
  t1143 = (v7789 >> 0x14)
  t1144 = (v7694 >> 0xd)
  t1145 = (v7682 >> 0xd)
  t1146 = (v7661 - v7762)
  t1147 = (v7755 + v7641)
  t1148 = (v7888 + v7687)
  t1149 = (v7897 + v7855)
  t1150 = (v7906 + v7863)
  t1151 = (v7789 - v7762)
  t1152 = ((v7915 + extract<31:0>(v7886)) + zext<?>(v7926))
  t1153 = (v7932 << 0x6)
  t1154 = (v7809 - v7799)
  t1155 = (extract<31:0>(v7957) + v7941)
  t1156 = (v7965 << 0x14)
  t1157 = (v7976 | v7809)
  t1158 = (v7984 >> (zext<32>(((extract<7:0>(v7817) ^ 0xca) + 0x92)) & 0x1f))
  t1159 = extract<31:0>((v7993 + v7777))
  t1160 = (v7776 & v7992)
  t1161 = extract<31:0>((v8004 * 0x2))
  t1162 = extract<31:24>((v7993 + v7777))
  t1163 = extract<23:16>((v7993 + v7777))
  t1164 = extract<15:8>((v7993 + v7777))
  t1165 = extract<7:0>((v7993 + v7777))
  t1166 = (v8000 - v8013)
  t1167 = extract<31:0>(v8032)
  t1168 = (0x1 << (zext<32>(((extract<7:0>(v8032) ^ 0xb7) + 0x12)) & 0x1f))
  t1169 = (v8023 & 0xfffff)
  t1170 = extract<63:56>(v8067)
  t1171 = extract<55:48>(v8067)
  t1172 = extract<47:40>(v8067)
  t1173 = extract<39:32>(v8067)
  t1174 = extract<31:24>(v8066)
  t1175 = extract<23:16>(v8066)
  t1176 = extract<15:8>(v8066)
  t1177 = (v8054 & 0xffc00)
  t1178 = (v8054 & 0x3ff)
  t1179 = extract<31:24>(v8099)
  t1180 = extract<23:16>(v8099)
  t1181 = extract<15:8>(v8099)
  t1182 = extract<7:0>(v8099)
  t1183 = (v8023 & 0x3ff)
  t1184 = (v8116 * v8099)
  t1185 = extract<31:24>(v8126)
  t1186 = extract<23:16>(v8126)
  t1187 = extract<15:8>(v8126)
  t1188 = extract<7:0>(v8126)
  t1189 = (v8066 >> 0xa)
  t1190 = (v8140 * v8099)
  t1191 = extract<31:24>(v8150)
  t1192 = extract<23:16>(v8150)
  t1193 = extract<15:8>(v8150)
  t1194 = extract<7:0>(v8150)
  t1195 = (v8150 << 0xa)
  t1196 = (v8087 >> 0xa)
  t1197 = (v8116 * v8170)
  t1198 = extract<31:24>(v8180)
  t1199 = extract<23:16>(v8180)
  t1200 = extract<15:8>(v8180)
  t1201 = extract<7:0>(v8180)
  t1202 = (v8180 << 0xa)
  t1203 = (v8194 + v8126)
  t1204 = extract<31:24>(v8202)
  t1205 = extract<23:16>(v8202)
  t1206 = extract<15:8>(v8202)
  t1207 = (v8202 + v8162)
  t1208 = extract<31:0>((v8219 + v8024))
  t1209 = extract<31:24>(v8218)
  t1210 = extract<23:16>(v8218)
  t1211 = extract<15:8>(v8218)
  t1212 = (v8218 & v8023)
  t1213 = extract<31:0>((v8238 * 0x2))
  t1214 = (v8227 - v8245)
  t1215 = extract<63:56>(v8251)
  t1216 = extract<55:48>(v8251)
  t1217 = extract<47:40>(v8251)
  t1218 = extract<39:32>(v8251)
  t1219 = extract<31:24>(v8250)
  t1220 = extract<23:16>(v8250)
  t1221 = extract<15:8>(v8250)
  t1222 = (v7809 >> 0x13)
  t1223 = extract<31:0>((v8271 + (v7966 * 0x2)))
  t1224 = (v7992 >> 0x13)
  t1225 = (v8285 & v8278)
  t1226 = (v7992 & 0xfffff)
  t1227 = (v8000 & 0xfffff)
  t1228 = extract<31:24>((v8202 & 0xfffff))
  t1229 = extract<23:16>((v8202 & 0xfffff))
  t1230 = extract<15:8>((v8202 & 0xfffff))
  t1231 = (v8202 & 0xfffff)
  t1232 = (v8227 & 0xfffff)
  t1233 = extract<31:24>(v8333)
  t1234 = extract<23:16>(v8333)
  t1235 = extract<15:8>(v8333)
  t1236 = extract<7:0>(v8333)
  t1237 = extract<31:24>((v8218 & 0xfffff))
  t1238 = extract<23:16>((v8218 & 0xfffff))
  t1239 = extract<15:8>((v8218 & 0xfffff))
  t1240 = (v8218 & 0xfffff)
  t1241 = (v8250 & 0xfffff)
  t1242 = extract<31:24>(v8362)
  t1243 = extract<23:16>(v8362)
  t1244 = extract<15:8>(v8362)
  t1245 = extract<7:0>(v8362)
  t1246 = (v7992 >> 0x14)
  t1247 = (v8313 - v8066)
  t1248 = (v8313 - v8303)
  t1249 = (extract<31:0>(v8426) - extract<31:0>(v8410))
  t1250 = (v8054 >> 0x14)
  t1251 = (v8140 * v8445)
  t1252 = (v8445 & 0x3ff)
  t1253 = (v8460 * v8116)
  t1254 = (v8054 >> 0x1e)
  t1255 = (v8475 * v8023)
  t1256 = (v8140 * v8170)
  t1257 = (v8150 >> 0xa)
  t1258 = (v8180 >> 0xa)
  t1259 = (v8126 - v8520)
  t1260 = (0x3ff & v8434)
  t1261 = (v8533 * v8099)
  t1262 = (v8434 & 0xfff)
  t1263 = (v8170 * v8548)
  t1264 = (v8548 >> 0xa)
  t1265 = (v8561 * v8054)
  t1266 = (v8483 + v8455)
  t1267 = (v8574 + v8556)
  t1268 = (v8583 + v8569)
  t1269 = (v8468 + v8488)
  t1270 = (v8601 + v8495)
  t1271 = (v8610 + v8505)
  t1272 = (v8592 << 0xa)
  t1273 = (v8636 - v8520)
  t1274 = ((v8619 + extract<31:0>(v8531)) + zext<?>(v8641))
  t1275 = (v8628 + v8541)
  t1276 = (v8656 + v8647)
  t1277 = (v8066 >> 0x13)
  t1278 = extract<31:0>((v8677 + (v8435 * 0x2)))
  t1279 = (v8636 >> 0x13)
  t1280 = extract<31:0>((v8690 + (v8666 * 0x2)))
  t1281 = (v8697 & v8684)
  t1282 = (v8333 - v8362)
  t1283 = (v8333 - v8636)
  t1284 = (extract<31:0>(v8736) + v8665)
  t1285 = (v8744 - extract<31:0>(v8720))
  t1286 = (v8753 << 0x14)
  t1287 = (v8764 | v8362)
  t1288 = extract<31:0>(v8386)
  t1289 = (v8772 >> (zext<32>(((extract<7:0>(v8377) ^ 0x2e) + 0x7d)) & 0x1f))
  t1290 = extract<31:0>((v8784 + v8791))
  t1291 = (v8250 & v8783)
  t1292 = extract<31:0>((v8797 * 0x2))
  t1293 = (v8793 - v8806)
  t1294 = (v8362 >> 0x13)
  t1295 = extract<31:0>((v8823 + (v8754 * 0x2)))
  t1296 = (v8783 >> 0x13)
  t1297 = (v8835 & v8830)
  t1298 = (v8793 & 0xfffff)
  t1299 = (v8783 >> 0x14)
  t1300 = (v8811 & 0xfffff)
  t1301 = (v8853 - v8869)
  t1302 = (v8853 - v8362)
  t1303 = (extract<31:0>(v8903) - extract<31:0>(v8887))
  t1304 = (v8911 << 0x14)
  t1305 = (v8922 | v8869)
  t1306 = (0x3ffe000 & v8930)
  t1307 = (v8930 & 0x1fff)
  t1308 = (extract<31:0>(v8960) * v8950)
  t1309 = (v8950 * v7289)
  t1310 = (v7269 >> 0xd)
  t1311 = (v8950 * v8985)
  t1312 = (v8993 << 0xd)
  t1313 = (v8940 >> 0xd)
  t1314 = (v9010 * v7289)
  t1315 = (v9020 << 0xd)
  t1316 = (v9027 + v8978)
  t1317 = (v9035 + v9002)
  t1318 = (v9010 * v8985)
  t1319 = (v8911 >> 0x6)
  t1320 = (v9062 & 0x3f)
  t1321 = (v9070 * v7289)
  t1322 = (v9035 & 0x3ffffff)
  t1323 = extract<31:0>((v9093 + v9047))
  t1324 = (v9095 + 0x6394aafc)
  t1325 = (v9046 & 0x3ffffff)
  t1326 = (0xfffff & v9098)
  t1327 = (v7226 >> 0x14)
  t1328 = (v9107 >> 0x14)
  t1329 = (v9020 >> 0xd)
  t1330 = (v8993 >> 0xd)
  t1331 = (v8978 - v9085)
  t1332 = (v9078 + v8967)
  t1333 = (v9176 + v9055)
  t1334 = (v9185 + v9143)
  t1335 = (v9194 + v9151)
  t1336 = (v9107 - v9085)
  t1337 = ((v9203 + extract<31:0>(v9174)) + zext<?>(v9214))
  t1338 = (v9220 << 0x6)
  t1339 = (v9115 - v7238)
  t1340 = (extract<31:0>(v9245) + v9229)
  t1341 = (v9263 << 0x14)
  t1342 = (v9274 | v9115)
  t1343 = (v9282 & 0x3ffffff)
  t1344 = (v9263 >> 0x6)
  t1345 = (v9347 & 0x3f)
  t1346 = extract<63:56>(v9394)
  t1347 = extract<55:48>(v9394)
  t1348 = extract<47:40>(v9394)
  t1349 = extract<39:32>(v9394)
  t1350 = extract<31:24>(v9394)
  t1351 = extract<23:16>(v9394)
  t1352 = extract<15:8>(v9394)
  t1353 = extract<63:56>(v9489)
  t1354 = extract<55:48>(v9489)
  t1355 = extract<47:40>(v9489)
  t1356 = extract<39:32>(v9489)
  t1357 = extract<31:24>(v9489)
  t1358 = extract<23:16>(v9489)
  t1359 = extract<15:8>(v9489)
  t1360 = ((((v5575 == 1) ? 0x1 : 0x0) & ((v5427 == 1) ? 0x1 : 0x0)) & ((v5501 == 1) ? 0x1 : 0x0))
  t1361 = zext<?>(v9611)
  t1362 = (((((v6225 == 0) ? 0x1 : 0x0) | ((v6153 == 0) ? 0x1 : 0x0)) | ((v6304 == 0) ? 0x1 : 0x0)) & ((((v6030 == 1) ? 0x1 : 0x0) & ((v5958 == 1) ? 0x1 : 0x0)) & ((v5886 == 1) ? 0x1 : 0x0)))
  t1363 = zext<?>(v9658)
  t1364 = extract<63:56>(v9916)
  t1365 = extract<55:48>(v9916)
  t1366 = extract<47:40>(v9916)
  t1367 = extract<39:32>(v9916)
  t1368 = extract<31:24>(v9916)
  t1369 = extract<23:16>(v9916)
  t1370 = extract<15:8>(v9916)
  t1371 = (((((v6153 == 0) ? 0x1 : 0x0) | ((v6304 == 0) ? 0x1 : 0x0)) | ((v6225 == 0) ? 0x1 : 0x0)) & ((((v6030 == 1) ? 0x1 : 0x0) & ((v5958 == 1) ? 0x1 : 0x0)) & ((v5886 == 1) ? 0x1 : 0x0)))
  t1372 = zext<?>(v10287)
  t1373 = extract<31:0>(v10468)
  t1374 = extract<31:0>(v10059)
  t1375 = extract<31:0>(v10490)
  t1376 = extract<31:0>(v10543)
  t1377 = extract<63:56>(v10782)
  t1378 = extract<55:48>(v10782)
  t1379 = extract<47:40>(v10782)
  t1380 = extract<39:32>(v10782)
  t1381 = extract<31:24>(v10782)
  t1382 = extract<23:16>(v10782)
  t1383 = extract<15:8>(v10782)
  t1384 = extract<63:56>(v10813)
  t1385 = extract<55:48>(v10813)
  t1386 = extract<47:40>(v10813)
  t1387 = extract<39:32>(v10813)
  t1388 = extract<31:24>(v10813)
  t1389 = extract<23:16>(v10813)
  t1390 = extract<15:8>(v10813)
  t1391 = extract<63:56>(v11019)
  t1392 = extract<55:48>(v11019)
  t1393 = extract<47:40>(v11019)
  t1394 = extract<39:32>(v11019)
  t1395 = extract<31:24>(v11019)
  t1396 = extract<23:16>(v11019)
  t1397 = extract<15:8>(v11019)
  t1398 = extract<63:56>(v11332)
  t1399 = extract<55:48>(v11332)
  t1400 = extract<47:40>(v11332)
  t1401 = extract<39:32>(v11332)
  t1402 = extract<31:24>(v11332)
  t1403 = extract<23:16>(v11332)
  t1404 = extract<15:8>(v11332)
  t1405 = extract<63:56>(v11775)
  t1406 = extract<55:48>(v11775)
  t1407 = extract<47:40>(v11775)
  t1408 = extract<39:32>(v11775)
  t1409 = extract<31:24>(v11775)
  t1410 = extract<23:16>(v11775)
  t1411 = extract<15:8>(v11775)
  t1412 = extract<63:56>(v11871)
  t1413 = extract<55:48>(v11871)
  t1414 = extract<47:40>(v11871)
  t1415 = extract<39:32>(v11871)
  t1416 = extract<31:24>(v11871)
  t1417 = extract<23:16>(v11871)
  t1418 = extract<15:8>(v11871)
  t1419 = extract<31:0>(v11889)
  t1420 = ((v11876 == 1) ? 0x1 : 0x0)
  t1421 = extract<63:56>(v11965)
  t1422 = extract<55:48>(v11965)
  t1423 = extract<47:40>(v11965)
  t1424 = extract<39:32>(v11965)
  t1425 = extract<31:24>(v11965)
  t1426 = extract<23:16>(v11965)
  t1427 = extract<15:8>(v11965)
  t1428 = extract<63:56>(v12004)
  t1429 = extract<55:48>(v12004)
  t1430 = extract<47:40>(v12004)
  t1431 = extract<39:32>(v12004)
  t1432 = extract<31:24>(v12004)
  t1433 = extract<23:16>(v12004)
  t1434 = extract<15:8>(v12004)
  t1435 = extract<63:56>(v12043)
  t1436 = extract<55:48>(v12043)
  t1437 = extract<47:40>(v12043)
  t1438 = extract<39:32>(v12043)
  t1439 = extract<31:24>(v12043)
  t1440 = extract<23:16>(v12043)
  t1441 = extract<15:8>(v12043)
  t1442 = extract<63:56>(v12056)
  t1443 = extract<55:48>(v12056)
  t1444 = extract<47:40>(v12056)
  t1445 = extract<39:32>(v12056)
  t1446 = extract<31:24>(v12056)
  t1447 = extract<23:16>(v12056)
  t1448 = extract<15:8>(v12056)
  t1449 = extract<63:56>(v12082)
  t1450 = extract<55:48>(v12082)
  t1451 = extract<47:40>(v12082)
  t1452 = extract<39:32>(v12082)
  t1453 = extract<31:24>(v12082)
  t1454 = extract<23:16>(v12082)
  t1455 = extract<15:8>(v12082)
  t1456 = extract<63:56>(v12160)
  t1457 = extract<55:48>(v12160)
  t1458 = extract<47:40>(v12160)
  t1459 = extract<39:32>(v12160)
  t1460 = extract<31:24>(v12160)
  t1461 = extract<23:16>(v12160)
  t1462 = extract<15:8>(v12160)
  t1463 = ((v12165 == 1) ? 0x1 : 0x0)
  t1464 = extract<31:0>(v12180)
  t1465 = (v11891 & extract<31:0>(v12180))
  t1466 = extract<63:56>(v12192)
  t1467 = extract<55:48>(v12192)
  t1468 = extract<47:40>(v12192)
  t1469 = extract<39:32>(v12192)
  t1470 = extract<31:24>(v12191)
  t1471 = extract<23:16>(v12191)
  t1472 = extract<15:8>(v12191)
  t1473 = extract<63:56>(v12210)
  t1474 = extract<55:48>(v12210)
  t1475 = extract<47:40>(v12210)
  t1476 = extract<39:32>(v12210)
  t1477 = extract<31:24>(v12210)
  t1478 = extract<23:16>(v12210)
  t1479 = extract<15:8>(v12210)
  t1480 = extract<63:56>(v12258)
  t1481 = extract<55:48>(v12258)
  t1482 = extract<47:40>(v12258)
  t1483 = extract<39:32>(v12258)
  t1484 = extract<31:24>(v12258)
  t1485 = extract<23:16>(v12258)
  t1486 = extract<15:8>(v12258)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18139b052: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18147754e: mov rbp, rsp
    rbp = v2774;

    // 0x181477558: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181477563: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x181477568: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18147756d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181477575: mov rdi, qword ptr [r12 + 0x199]
    rdi = v2735;

    // 0x181477597: mov rdx, rax
    rdx = v2836;

    // 0x18147759a: mov r11, rax
    r11 = v2836;

    // 0x18147759d: sub rdx, rcx
    rdx = t1;

    // 0x1814775a4: mov r10, rsi
    r10 = v2834;

    // 0x1814775b8: mov rax, r8
    rax = v2811;

    // 0x1814775bb: mov rbx, r8
    rbx = v2811;

    // 0x1814775c2: add rax, qword ptr [r12 + 0x78]
    rax = t2;

    // 0x1814775ec: mov r8, rax
    r8 = v2918;

    // 0x1814775f6: mov r15, qword ptr [r12 + 0x38]
    r15 = v2050;

    // 0x1814775ff: mov r14, qword ptr [r12 + 0x80]
    r14 = v2049;

    // 0x18147760b: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18147761a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181477640: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x18147764f: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x181477698: mov rdx, r11
    rdx = v2840;

    // 0x18147769e: mov rsi, rdx
    rsi = v3093;

    // 0x1814776bf: add rcx, r8
    rcx = v3125;

    // 0x1814776f5: add rcx, rsi
    rcx = v3187;

    // 0x18147775e: imul rcx, r15
    rcx = t3;

    // 0x181477766: add rax, rcx
    rax = t4;

    // 0x181477769: add rdx, rax
    rdx = t5;

    // 0x18147776c: add r8, rax
    r8 = t6;

    // 0x1814777c3: imul rax, r14
    rax = t7;

    // 0x1814777cd: mov edx, eax
    rdx = t8;

    // 0x1814777cf: and edx, r15d
    rdx = t9;

    // 0x1814777d2: mov r8d, eax
    r8 = t10;

    // 0x1814777d5: mov r11, rax
    r11 = v3428;

    // 0x1814777d8: shr r8d, 0x1e
    r8 = t11;

    // 0x1814777e0: lea esi, [r8 + 6]
    rsi = t12;

    // 0x1814777e8: setne cl
    rcx = t13;

    // 0x1814777eb: add r8d, 7
    r8 = t14;

    // 0x1814777f2: sbb cl, 0
    rcx = t15;

    // 0x1814777f5: shl cl, 5
    rcx = t16;

    // 0x1814777f8: or cl, r8b
    rcx = t17;

    // 0x1814777fb: mov esi, r11d
    rsi = t18;

    // 0x1814777fe: shr esi, cl
    rsi = t19;

    // 0x181477805: mov r10d, esi
    r10 = t19;

    // 0x181477808: and r10d, r11d
    r10 = t20;

    // 0x181477815: lea ecx, [rax + r10*2]
    rcx = t21;

    // 0x181477819: mov rdi, rax
    rdi = v3555;

    // 0x18147781c: mov rax, r11
    rax = v3448;

    // 0x181477823: lea r10d, [rsi + r11]
    r10 = t22;

    // 0x181477827: mov r11d, r10d
    r11 = t22;

    // 0x18147782a: sub r10d, ecx
    r10 = t23;

    // 0x18147782d: and r11d, r15d
    r11 = t24;

    // 0x181477830: mov ecx, eax
    rcx = t25;

    // 0x181477832: shr ecx, 0x14
    rcx = t26;

    // 0x181477835: mov r14d, ecx
    r14 = t26;

    // 0x18147783b: mov ecx, esi
    rcx = t19;

    // 0x18147783d: shr ecx, 0x14
    rcx = t27;

    // 0x181477840: mov r13d, eax
    r13 = t28;

    // 0x181477843: shr r13d, 0x13
    r13 = t29;

    // 0x18147784b: shr esi, 0x13
    rsi = t30;

    // 0x18147784e: and esi, r13d
    rsi = t31;

    // 0x181477851: and r10d, r15d
    r10 = t32;

    // 0x181477857: adc si, 0
    rsi = t33;

    // 0x18147785e: adc cx, r14w
    rcx = t34;

    // 0x181477862: sub ecx, esi
    rcx = t35;

    // 0x181477864: mov edx, ecx
    rdx = t35;

    // 0x181477866: shl edx, 0x14
    rdx = t36;

    // 0x181477869: or edx, r10d
    rdx = t37;

    // 0x18147786c: mov esi, edx
    rsi = t37;

    // 0x181477873: and edx, eax
    rdx = t38;

    // 0x181477875: shr ecx, 6
    rcx = t39;

    // 0x181477878: and ecx, 0x3f
    rcx = t40;

    // 0x18147787b: imul ecx, ecx, 0x1f61
    rcx = t41;

    // 0x181477881: imul r10d, edx, 0x1fe0
    r10 = t42;

    // 0x181477888: add r10d, ecx
    r10 = t43;

    // 0x181477890: and esi, eax
    rsi = t44;

    // 0x181477892: shr esi, 0xd
    rsi = t45;

    // 0x181477895: imul ecx, esi, 0x160
    rcx = t46;

    // 0x18147789b: add r10d, ecx
    r10 = t47;

    // 0x18147789e: imul esi, esi, 0x1f61
    rsi = t48;

    // 0x1814778a4: mov r11d, esi
    r11 = t48;

    // 0x1814778a7: shr esi, 0xd
    rsi = t49;

    // 0x1814778aa: add esi, r10d
    rsi = t50;

    // 0x1814778ad: imul ecx, edx, 0x160
    rcx = t51;

    // 0x1814778b3: mov r10d, ecx
    r10 = t51;

    // 0x1814778b6: shr ecx, 0xd
    rcx = t52;

    // 0x1814778b9: add ecx, esi
    rcx = t53;

    // 0x1814778c2: imul r12d, edx, 0x1f61
    r12 = t54;

    // 0x1814778c9: shl r11d, 0xd
    r11 = t55;

    // 0x1814778cd: add r11d, r12d
    r11 = t56;

    // 0x1814778d0: shl r10d, 0xd
    r10 = t57;

    // 0x1814778d4: lea eax, [r11 + r10]
    rax = t58;

    // 0x1814778d8: lea r14d, [r10 + r11]
    r14 = t59;

    // 0x1814778dc: add r14d, 0xaba71
    r14 = t60;

    // 0x1814778e3: mov r10d, r11d
    r10 = t56;

    // 0x1814778eb: and r10d, edx
    r10 = t61;

    // 0x1814778ee: mov r13d, eax
    r13 = t58;

    // 0x1814778f1: and r13d, edx
    r13 = t62;

    // 0x1814778f4: and eax, r15d
    rax = t63;

    // 0x1814778f7: mov edx, r14d
    rdx = t60;

    // 0x1814778fa: and edx, r15d
    rdx = t64;

    // 0x1814778fd: mov r15d, edx
    r15 = t64;

    // 0x181477900: shr r15d, 0xc
    r15 = t65;

    // 0x181477904: mov esi, r13d
    rsi = t62;

    // 0x181477907: shr esi, 0x14
    rsi = t66;

    // 0x181477910: seta r11b
    r11 = t67;

    // 0x181477917: adc r11d, ecx
    r11 = t68;

    // 0x18147791a: shl r11d, 6
    r11 = t69;

    // 0x181477920: adc si, 0
    rsi = t70;

    // 0x18147792a: mov r12d, r11d
    r12 = t69;

    // 0x18147792d: add r12d, esi
    r12 = t71;

    // 0x181477930: add r12d, r10d
    r12 = t72;

    // 0x181477933: mov ecx, r12d
    rcx = t72;

    // 0x181477936: shl ecx, 8
    rcx = t73;

    // 0x181477939: or ecx, r15d
    rcx = t74;

    // 0x18147793c: shr r12d, 0xb
    r12 = t75;

    // 0x181477940: shr edx, 0x13
    rdx = t76;

    // 0x181477943: and edx, r12d
    rdx = t77;

    // 0x181477946: mov eax, ecx
    rax = t74;

    // 0x181477948: and eax, r14d
    rax = t78;

    // 0x18147794b: mov r15d, ecx
    r15 = t74;

    // 0x18147794e: add ecx, r14d
    rcx = t79;

    // 0x181477951: lea eax, [rdi + rax*2]
    rax = t80;

    // 0x181477954: mov r14d, ecx
    r14 = t79;

    // 0x181477957: sub ecx, eax
    rcx = t81;

    // 0x18147795f: and r15d, r12d
    r15 = t82;

    // 0x181477962: and r14d, r12d
    r14 = t83;

    // 0x181477965: mov eax, ecx
    rax = t81;

    // 0x181477967: and eax, r12d
    rax = t84;

    // 0x18147796d: adc dx, 0
    rdx = t85;

    // 0x181477974: adc si, r11w
    rsi = t86;

    // 0x181477978: sub esi, edx
    rsi = t87;

    // 0x18147797a: mov edx, ecx
    rdx = t81;

    // 0x18147797c: shl edx, 5
    rdx = t88;

    // 0x18147797f: add edx, esi
    rdx = t89;

    // 0x181477981: shr eax, 0x13
    rax = t90;

    // 0x181477984: lea eax, [rax + rsi*2]
    rax = t91;

    // 0x181477987: add eax, 0x6f8
    rax = t92;

    // 0x18147798c: mov esi, ecx
    rsi = t81;

    // 0x18147798e: shl esi, 6
    rsi = t93;

    // 0x181477995: or esi, edi
    rsi = t93;

    // 0x181477997: and eax, esi
    rax = t94;

    // 0x181477999: sub edx, eax
    rdx = t95;

    // 0x18147799b: mov eax, edx
    rax = t95;

    // 0x18147799d: add eax, r10d
    rax = t96;

    // 0x1814779a0: shr eax, 7
    rax = t97;

    // 0x1814779a3: and eax, 0x1f
    rax = t98;

    // 0x1814779a6: mov esi, eax
    rsi = t98;

    // 0x1814779a8: and esi, ecx
    rsi = t99;

    // 0x1814779aa: lea esi, [rdi + rsi*2]
    rsi = t100;

    // 0x1814779ad: add ecx, eax
    rcx = t101;

    // 0x1814779af: mov r10d, ecx
    r10 = t101;

    // 0x1814779b2: sub ecx, esi
    rcx = t102;

    // 0x1814779b9: and r10d, esi
    r10 = t103;

    // 0x1814779bf: adc dx, 0xb7c
    rdx = t104;

    // 0x1814779c4: and ecx, esi
    rcx = t105;

    // 0x1814779c9: sbb dx, 0
    rdx = t106;

    // 0x1814779cd: mov esi, edx
    rsi = t107;

    // 0x1814779cf: shl esi, 0x14
    rsi = t108;

    // 0x1814779d2: or esi, ecx
    rsi = t109;

    // 0x1814779d4: mov ecx, esi
    rcx = t109;

    // 0x1814779db: and esi, eax
    rsi = t110;

    // 0x1814779dd: shr edx, 6
    rdx = t111;

    // 0x1814779e0: and edx, 0x3f
    rdx = t112;

    // 0x1814779e3: imul eax, edx, 0x94b
    rax = t113;

    // 0x1814779e9: lea edx, [rsi + rsi*8]
    rdx = t114;

    // 0x1814779ec: lea edx, [rdx + rdx*2]
    rdx = t115;

    // 0x1814779ef: add edx, esi
    rdx = t116;

    // 0x1814779f1: add edx, eax
    rdx = t117;

    // 0x1814779f8: and ecx, eax
    rcx = t118;

    // 0x1814779fa: shr ecx, 0xd
    rcx = t119;

    // 0x1814779fd: imul eax, ecx, 0x121a
    rax = t120;

    // 0x181477a03: add edx, eax
    rdx = t121;

    // 0x181477a05: imul eax, esi, 0x121a
    rax = t122;

    // 0x181477a0b: mov r10d, eax
    r10 = t122;

    // 0x181477a0e: shr eax, 0xd
    rax = t123;

    // 0x181477a11: add eax, edx
    rax = t124;

    // 0x181477a13: imul ecx, ecx, 0x94b
    rcx = t125;

    // 0x181477a19: mov edx, ecx
    rdx = t125;

    // 0x181477a1b: shr ecx, 0xd
    rcx = t126;

    // 0x181477a1e: add ecx, eax
    rcx = t127;

    // 0x181477a20: imul eax, esi, 0x94b
    rax = t128;

    // 0x181477a26: shl r10d, 0xd
    r10 = t129;

    // 0x181477a2a: shl edx, 0xd
    rdx = t130;

    // 0x181477a2d: add edx, eax
    rdx = t131;

    // 0x181477a2f: lea r11d, [rdx + r10]
    r11 = t132;

    // 0x181477a33: lea esi, [r10 + rdx]
    rsi = t133;

    // 0x181477a37: add esi, 0xae328
    rsi = t134;

    // 0x181477a46: and edx, edi
    rdx = t135;

    // 0x181477a48: mov r10d, r11d
    r10 = t132;

    // 0x181477a4b: and r10d, edi
    r10 = t136;

    // 0x181477a53: and r11d, edi
    r11 = t137;

    // 0x181477a56: and esi, edi
    rsi = t138;

    // 0x181477a58: mov r14d, r10d
    r14 = t136;

    // 0x181477a5b: shr r14d, 0x14
    r14 = t139;

    // 0x181477a64: seta r15b
    r15 = t140;

    // 0x181477a6b: adc r15d, ecx
    r15 = t141;

    // 0x181477a6e: shl r15d, 6
    r15 = t142;

    // 0x181477a75: adc r14w, 0
    r14 = t143;

    // 0x181477a7a: lea eax, [r14 + r15]
    rax = t144;

    // 0x181477a7e: add eax, 0x961
    rax = t145;

    // 0x181477a87: shl eax, 0x14
    rax = t146;

    // 0x181477a8e: lea edx, [rax + rsi]
    rdx = t147;

    // 0x181477a93: shr edx, cl
    rdx = t147;

    // 0x181477a95: mov eax, edx
    rax = t147;

    // 0x181477a97: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3335;

    // 0x181477a9e: and al, dil
    rax = t148;

    // 0x181477aa5: lea ecx, [rax + rax]
    rcx = t149;

    // 0x181477aa8: or r8b, cl
    r8 = t150;

    // 0x181477aab: lea ecx, [rdx + rdi]
    rcx = t147;

    // 0x181477aae: mov ebx, ecx
    rbx = t147;

    // 0x181477ab0: sub cl, r8b
    rcx = t151;

    // 0x181477ab3: and bl, 0x1f
    rbx = t152;

    // 0x181477abd: shr dl, 5
    rdx = t153;

    // 0x181477ac0: shr al, 4
    rax = t148;

    // 0x181477ac6: adc dl, r8b
    rdx = t154;

    // 0x181477ac9: and cl, 0x1f
    rcx = t155;

    // 0x181477ace: sbb dl, al
    rdx = t156;

    // 0x181477ad0: shl dl, 5
    rdx = t157;

    // 0x181477ad3: or dl, cl
    rdx = t158;

    // 0x181477ae6: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3006;

    // 0x181477aed: mov r11, rdi
    r11 = v4904;

    // 0x181477af0: xor r11, rax
    r11 = v4902;

    // 0x181477af7: mov rcx, r11
    rcx = v4915;

    // 0x181477afe: mov r10, r11
    r10 = v4915;

    // 0x181477b12: mov r14, rdi
    r14 = v4904;

    // 0x181477b15: xor r14, rbx
    r14 = v4944;

    // 0x181477b1c: mov rcx, r14
    rcx = v4955;

    // 0x181477b23: mov r8, r14
    r8 = v4955;

    // 0x181477b55: mov r11, rdi
    r11 = v4904;

    // 0x181477b58: xor r11, r10
    r11 = v5023;

    // 0x181477b5f: mov rcx, r11
    rcx = v5034;

    // 0x181477b66: mov rbx, r11
    rbx = v5034;

    // 0x181477b91: mov rbx, rdi
    rbx = v4904;

    // 0x181477b94: xor rbx, r11
    rbx = v5090;

    // 0x181477b9b: mov rcx, rbx
    rcx = v5101;

    // 0x181477ba2: mov r14, rbx
    r14 = v5101;

    // 0x181477bd5: mov r11, rdi
    r11 = v4904;

    // 0x181477bd8: xor r11, r10
    r11 = v5173;

    // 0x181477bdf: mov rcx, r11
    rcx = v5184;

    // 0x181477be6: mov r14, r11
    r14 = v5184;

    // 0x181477c17: mov r11, r9
    r11 = v2809;

    // 0x181477c1a: xor r11, r10
    r11 = t159;

    // 0x181477c1d: imul r11, r10
    r11 = t160;

    // 0x181477c21: mov rcx, r11
    rcx = v5261;

    // 0x181477c24: shr rcx, 0x3c
    rcx = t161;

    // 0x181477c28: mov r8, r11
    r8 = v5261;

    // 0x181477c2b: shr r8, 0x20
    r8 = t162;

    // 0x181477c2f: shr r8, cl
    r8 = t163;

    // 0x181477c3b: xor r8, r11
    r8 = t164;

    // 0x181477c3e: imul r8, r10
    r8 = t165;

    // 0x181477c4c: mov r11, r9
    r11 = v2809;

    // 0x181477c4f: xor r11, r10
    r11 = t166;

    // 0x181477c52: imul r11, r10
    r11 = t167;

    // 0x181477c56: mov rcx, r11
    rcx = v5330;

    // 0x181477c59: shr rcx, 0x3c
    rcx = t168;

    // 0x181477c5d: mov rbx, r11
    rbx = v5330;

    // 0x181477c60: shr rbx, 0x20
    rbx = t169;

    // 0x181477c64: shr rbx, cl
    rbx = t170;

    // 0x181477c67: xor rbx, r11
    rbx = t171;

    // 0x181477c6a: imul rbx, r10
    rbx = t172;

    // 0x181477c72: mov r13, qword ptr [rbp - 0x90]
    r13 = v2815;

    // 0x181477c7c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2834;

    // 0x181477c93: sub rax, rdx
    rax = v5398;

    // 0x181477c9a: xor rbx, r8
    rbx = t173;

    // 0x181477caa: sete r14b
    r14 = t174;

    // 0x181477cbc: mov r11, r9
    r11 = v2809;

    // 0x181477cbf: xor r11, r10
    r11 = t175;

    // 0x181477cc2: imul r11, r10
    r11 = t176;

    // 0x181477cc6: mov rcx, r11
    rcx = v5446;

    // 0x181477cc9: shr rcx, 0x3c
    rcx = t177;

    // 0x181477ccd: mov rbx, r11
    rbx = v5446;

    // 0x181477cd0: shr rbx, 0x20
    rbx = t178;

    // 0x181477cd4: shr rbx, cl
    rbx = t179;

    // 0x181477cd7: xor rbx, r11
    rbx = t180;

    // 0x181477cda: imul rbx, r10
    rbx = t181;

    // 0x181477cde: xor rbx, r8
    rbx = t182;

    // 0x181477cee: sete r15b
    r15 = t183;

    // 0x181477d00: mov r11, r9
    r11 = v2809;

    // 0x181477d03: xor r11, r10
    r11 = t184;

    // 0x181477d06: imul r11, r10
    r11 = t185;

    // 0x181477d0a: mov rcx, r11
    rcx = v5520;

    // 0x181477d0d: shr rcx, 0x3c
    rcx = t186;

    // 0x181477d11: mov rbx, r11
    rbx = v5520;

    // 0x181477d14: shr rbx, 0x20
    rbx = t187;

    // 0x181477d18: shr rbx, cl
    rbx = t188;

    // 0x181477d1b: xor rbx, r11
    rbx = t189;

    // 0x181477d1e: imul rbx, r10
    rbx = t190;

    // 0x181477d22: xor rbx, r8
    rbx = t191;

    // 0x181477d32: sete r12b
    r12 = t192;

    // 0x181477d44: mov r11, r9
    r11 = v2809;

    // 0x181477d47: xor r11, r10
    r11 = t193;

    // 0x181477d4a: imul r11, r10
    r11 = t194;

    // 0x181477d4e: mov rcx, r11
    rcx = v5594;

    // 0x181477d51: shr rcx, 0x3c
    rcx = t195;

    // 0x181477d55: mov rbx, r11
    rbx = v5594;

    // 0x181477d58: shr rbx, 0x20
    rbx = t196;

    // 0x181477d5c: shr rbx, cl
    rbx = t197;

    // 0x181477d5f: xor rbx, r11
    rbx = t198;

    // 0x181477d62: imul rbx, r10
    rbx = t199;

    // 0x181477d66: xor rbx, r8
    rbx = t200;

    // 0x181477d70: add rax, rdx
    rax = v5370;

    // 0x181477d73: mov rcx, rbx
    rcx = v5634;

    // 0x181477d76: sub rcx, rax
    rcx = v5660;

    // 0x181477d83: add rdx, rcx
    rdx = t201;

    // 0x181477d86: mov ecx, r15d
    rcx = t202;

    // 0x181477d89: and cl, r14b
    rcx = t203;

    // 0x181477d8c: and cl, r12b
    rcx = t204;

    // 0x181477d8f: movzx ecx, cl
    rcx = t205;

    // 0x181477da9: sub rbx, rax
    rbx = v5723;

    // 0x181477dac: sub rbx, rdx
    rbx = v5725;

    // 0x181477db9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3281;

    // 0x181477dbd: mov r14, rdi
    r14 = v5743;

    // 0x181477dc0: xor r14, r11
    r14 = t206;

    // 0x181477dc3: imul r14, r11
    r14 = t207;

    // 0x181477dc7: mov rcx, r14
    rcx = v5754;

    // 0x181477dca: shr rcx, 0x3c
    rcx = t208;

    // 0x181477dce: mov r10, r14
    r10 = v5754;

    // 0x181477dd1: shr r10, 0x20
    r10 = t209;

    // 0x181477dd5: shr r10, cl
    r10 = t210;

    // 0x181477de2: mov r12, rdi
    r12 = v5743;

    // 0x181477de5: xor r12, r15
    r12 = t211;

    // 0x181477de8: imul r12, r15
    r12 = t212;

    // 0x181477dec: mov rcx, r12
    rcx = v5794;

    // 0x181477def: shr rcx, 0x3c
    rcx = t213;

    // 0x181477df3: mov r8, r12
    r8 = v5794;

    // 0x181477df6: shr r8, 0x20
    r8 = t214;

    // 0x181477dfa: shr r8, cl
    r8 = t215;

    // 0x181477dfd: xor r10, r14
    r10 = t216;

    // 0x181477e00: imul r10, r11
    r10 = t217;

    // 0x181477e04: xor r8, r12
    r8 = t218;

    // 0x181477e07: imul r8, r15
    r8 = t219;

    // 0x181477e1f: xor r10, r8
    r10 = t220;

    // 0x181477e3d: mov r11, rdi
    r11 = v5743;

    // 0x181477e40: xor r11, r10
    r11 = t221;

    // 0x181477e43: imul r11, r10
    r11 = t222;

    // 0x181477e47: mov rcx, r11
    rcx = v5903;

    // 0x181477e4a: shr rcx, 0x3c
    rcx = t223;

    // 0x181477e4e: mov r14, r11
    r14 = v5903;

    // 0x181477e51: shr r14, 0x20
    r14 = t224;

    // 0x181477e55: shr r14, cl
    r14 = t225;

    // 0x181477e58: xor r14, r11
    r14 = t226;

    // 0x181477e5b: imul r14, r10
    r14 = t227;

    // 0x181477e5f: xor r14, r8
    r14 = t228;

    // 0x181477e7d: mov r11, rdi
    r11 = v5743;

    // 0x181477e80: xor r11, r10
    r11 = t229;

    // 0x181477e83: imul r11, r10
    r11 = t230;

    // 0x181477e87: mov rcx, r11
    rcx = v5975;

    // 0x181477e8a: shr rcx, 0x3c
    rcx = t231;

    // 0x181477e8e: mov r14, r11
    r14 = v5975;

    // 0x181477e91: shr r14, 0x20
    r14 = t232;

    // 0x181477e95: shr r14, cl
    r14 = t233;

    // 0x181477e98: xor r14, r11
    r14 = t234;

    // 0x181477e9b: imul r14, r10
    r14 = t235;

    // 0x181477e9f: xor r14, r8
    r14 = t236;

    // 0x181477ebd: mov r15, r9
    r15 = v2809;

    // 0x181477ec0: xor r15, r14
    r15 = t237;

    // 0x181477ec3: imul r15, r14
    r15 = t238;

    // 0x181477ec7: mov rcx, r15
    rcx = v6047;

    // 0x181477eca: shr rcx, 0x3c
    rcx = t239;

    // 0x181477ece: mov r11, r15
    r11 = v6047;

    // 0x181477ed1: shr r11, 0x20
    r11 = t240;

    // 0x181477ed5: shr r11, cl
    r11 = t241;

    // 0x181477ee2: mov rdi, r9
    rdi = v2809;

    // 0x181477ee5: xor rdi, r12
    rdi = t242;

    // 0x181477ee8: imul rdi, r12
    rdi = t243;

    // 0x181477eec: mov rcx, rdi
    rcx = v6087;

    // 0x181477eef: shr rcx, 0x3c
    rcx = t244;

    // 0x181477ef3: mov r13, rdi
    r13 = v6087;

    // 0x181477ef6: shr r13, 0x20
    r13 = t245;

    // 0x181477efa: shr r13, cl
    r13 = t246;

    // 0x181477efd: xor r11, r15
    r11 = t247;

    // 0x181477f00: imul r11, r14
    r11 = t248;

    // 0x181477f04: xor r13, rdi
    r13 = t249;

    // 0x181477f07: imul r13, r12
    r13 = t250;

    // 0x181477f0b: xor r13, r11
    r13 = t251;

    // 0x181477f1b: setne r15b
    r15 = t252;

    // 0x181477f23: mov rdi, r9
    rdi = v2809;

    // 0x181477f26: xor rdi, r10
    rdi = t253;

    // 0x181477f29: imul rdi, r10
    rdi = t254;

    // 0x181477f2d: mov rcx, rdi
    rcx = v6170;

    // 0x181477f30: shr rcx, 0x3c
    rcx = t255;

    // 0x181477f34: mov r14, rdi
    r14 = v6170;

    // 0x181477f37: shr r14, 0x20
    r14 = t256;

    // 0x181477f3b: shr r14, cl
    r14 = t257;

    // 0x181477f3e: xor r14, rdi
    r14 = t258;

    // 0x181477f41: imul r14, r10
    r14 = t259;

    // 0x181477f45: xor r14, r11
    r14 = t260;

    // 0x181477f55: setne r14b
    r14 = t261;

    // 0x181477f67: xor r9, rdi
    r9 = t262;

    // 0x181477f6a: imul r9, rdi
    r9 = t263;

    // 0x181477f6e: mov rcx, r9
    rcx = v6242;

    // 0x181477f71: shr rcx, 0x3c
    rcx = t264;

    // 0x181477f75: mov r10, r9
    r10 = v6242;

    // 0x181477f78: shr r10, 0x20
    r10 = t265;

    // 0x181477f7c: shr r10, cl
    r10 = t266;

    // 0x181477f7f: xor r10, r9
    r10 = t267;

    // 0x181477f82: imul r10, rdi
    r10 = t268;

    // 0x181477f86: xor r10, r11
    r10 = t269;

    // 0x181477f89: or r14b, r15b
    r14 = t270;

    // 0x181477f99: setne r10b
    r10 = t271;

    // 0x181477fab: mov r15, qword ptr [rbp - 0x18]
    r15 = v3281;

    // 0x181477faf: mov r9, r15
    r9 = v6314;

    // 0x181477fb2: xor r9, rdi
    r9 = t272;

    // 0x181477fb5: imul r9, rdi
    r9 = t273;

    // 0x181477fb9: mov rcx, r9
    rcx = v6325;

    // 0x181477fbc: shr rcx, 0x3c
    rcx = t274;

    // 0x181477fc0: mov r11, r9
    r11 = v6325;

    // 0x181477fc3: shr r11, 0x20
    r11 = t275;

    // 0x181477fc7: shr r11, cl
    r11 = t276;

    // 0x181477fca: xor r11, r9
    r11 = t277;

    // 0x181477fcd: imul r11, rdi
    r11 = t278;

    // 0x181477fd1: xor r11, r8
    r11 = t279;

    // 0x181477fdb: mov rcx, r11
    rcx = v6365;

    // 0x181477fde: sub rcx, rax
    rcx = v6383;

    // 0x181477fe1: sub rcx, rdx
    rcx = v6385;

    // 0x181477fe4: sub rcx, rbx
    rcx = v6393;

    // 0x181477ff1: add rdi, rcx
    rdi = t280;

    // 0x181477ff4: add rax, qword ptr [rbp - 0xf8]
    rax = v2796;

    // 0x181477ffb: add rax, rdx
    rax = v6419;

    // 0x181477ffe: add rax, rbx
    rax = v6427;

    // 0x181478001: mov rdx, rax
    rdx = v6435;

    // 0x181478004: or r14b, r10b
    r14 = t281;

    // 0x18147800b: mov al, byte ptr [rbp - 2]
    rax = t282;

    // 0x18147800e: and al, byte ptr [rbp - 3]
    rax = t283;

    // 0x181478011: mov cl, byte ptr [rbp - 1]
    rcx = t284;

    // 0x181478014: and cl, r14b
    rcx = t285;

    // 0x181478017: and cl, al
    rcx = t286;

    // 0x181478019: movzx eax, cl
    rax = t287;

    // 0x181478023: mov r8, rax
    r8 = v6485;

    // 0x181478033: add rdx, rdi
    rdx = v6500;

    // 0x181478047: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5854;

    // 0x181478052: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2939;

    // 0x181478056: add rax, rdx
    rax = v6535;

    // 0x181478063: imul rdx, rdi
    rdx = t288;

    // 0x181478067: mov rdi, rdx
    rdi = v6547;

    // 0x181478078: mov rdx, rcx
    rdx = v6529;

    // 0x18147807b: add r10, rdi
    r10 = v6551;

    // 0x181478082: mov r9, r8
    r9 = v6496;

    // 0x18147808c: add r10, rax
    r10 = v6537;

    // 0x1814780be: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2871;

    // 0x1814780d4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2877;

    // 0x1814780d8: sub rdi, rcx
    rdi = v6651;

    // 0x1814780e5: add rax, rdi
    rax = t289;

    // 0x1814780f6: add rcx, rdi
    rcx = v6673;

    // 0x181478106: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5380;

    // 0x18147810a: or rcx, qword ptr [rbp - 0xe0]
    rcx = v5701;

    // 0x181478115: or rcx, rdx
    rcx = v6559;

    // 0x181478118: or rcx, r9
    rcx = v6573;

    // 0x181478123: add rdi, rax
    rdi = v6687;

    // 0x18147812d: mov rax, qword ptr [rbp - 0x88]
    rax = v3335;

    // 0x181478134: add esi, eax
    rsi = t138;

    // 0x181478136: add esi, dword ptr [rbp - 0x50]
    rsi = t290;

    // 0x181478139: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4589;

    // 0x18147813f: mov rdi, rax
    rdi = v6763;

    // 0x181478142: mov r12, qword ptr [rbp - 0x38]
    r12 = v3565;

    // 0x18147814a: mov ecx, esi
    rcx = t290;

    // 0x18147814c: sub esi, eax
    rsi = t290;

    // 0x181478153: and ecx, eax
    rcx = t291;

    // 0x181478155: and esi, eax
    rsi = t292;

    // 0x181478157: mov rax, qword ptr [rbp - 0x58]
    rax = v4718;

    // 0x18147815b: shr eax, 6
    rax = t293;

    // 0x18147815e: and eax, 0x3f
    rax = t294;

    // 0x181478163: adc eax, 0
    rax = t295;

    // 0x181478168: sbb eax, 0
    rax = t295;

    // 0x18147816b: shl rax, 0x1a
    rax = t296;

    // 0x18147816f: or rsi, rax
    rsi = t297;

    // 0x18147817c: mov r13, qword ptr [rbp - 0x70]
    r13 = v3448;

    // 0x181478180: and rax, r13
    rax = t298;

    // 0x181478191: and rsi, rcx
    rsi = t299;

    // 0x181478194: or rsi, rax
    rsi = t300;

    // 0x1814781a1: imul rcx, rsi
    rcx = t301;

    // 0x1814781a5: mov rax, qword ptr [rbp - 0x78]
    rax = v2952;

    // 0x1814781a9: sub rcx, rax
    rcx = t302;

    // 0x1814781b0: add rcx, rax
    rcx = v6934;

    // 0x1814781c1: mov rdi, r15
    rdi = v6314;

    // 0x1814781c4: mov rsi, r15
    rsi = v6314;

    // 0x1814781c7: xor rsi, rdx
    rsi = t303;

    // 0x1814781ca: imul rsi, rdx
    rsi = t304;

    // 0x1814781ce: mov rcx, rsi
    rcx = v6980;

    // 0x1814781d1: shr rcx, 0x3c
    rcx = t305;

    // 0x1814781d5: mov rax, rsi
    rax = v6980;

    // 0x1814781d8: shr rax, 0x20
    rax = t306;

    // 0x1814781dc: shr rax, cl
    rax = t307;

    // 0x1814781df: xor rax, rsi
    rax = t308;

    // 0x1814781ec: xor rdi, rsi
    rdi = t309;

    // 0x1814781ef: imul rdi, rsi
    rdi = t310;

    // 0x1814781f3: mov rcx, rdi
    rcx = v7025;

    // 0x1814781f6: shr rcx, 0x3c
    rcx = t311;

    // 0x1814781fa: mov r8, rdi
    r8 = v7025;

    // 0x1814781fd: shr r8, 0x20
    r8 = t312;

    // 0x181478201: shr r8, cl
    r8 = t313;

    // 0x181478204: imul rax, rdx
    rax = t314;

    // 0x181478208: xor r8, rdi
    r8 = t315;

    // 0x18147820b: imul r8, rsi
    r8 = t316;

    // 0x18147820f: mov edx, r8d
    rdx = t317;

    // 0x181478212: xor edx, eax
    rdx = t318;

    // 0x181478214: xor r8, rax
    r8 = t319;

    // 0x181478221: xor rax, r8
    rax = t320;

    // 0x18147822e: add r9, rax
    r9 = t321;

    // 0x18147823b: xor rax, r8
    rax = t322;

    // 0x181478248: add r15, rax
    r15 = t323;

    // 0x18147824f: mov edi, r8d
    rdi = t324;

    // 0x181478252: xor dil, 0x5e
    rdi = t325;

    // 0x181478256: add dil, 0x31
    rdi = t326;

    // 0x18147825a: mov ecx, r8d
    rcx = t327;

    // 0x18147825d: xor cl, 0x12
    rcx = t328;

    // 0x181478260: add cl, 0x65
    rcx = t329;

    // 0x181478263: mov rax, qword ptr [rbp - 0x40]
    rax = v3451;

    // 0x181478267: add al, cl
    rax = t330;

    // 0x181478269: mov r8d, eax
    r8 = t331;

    // 0x18147826c: lea ebx, [rax + rdi]
    rbx = t332;

    // 0x18147826f: or al, dil
    rax = t333;

    // 0x181478272: mov r10d, ebx
    r10 = t332;

    // 0x181478275: sub bl, al
    rbx = t334;

    // 0x181478277: mov eax, edx
    rax = t318;

    // 0x181478279: xor eax, 0x95d8859c
    rax = t335;

    // 0x181478285: lea esi, [rax + 0x6394aafc]
    rsi = t336;

    // 0x181478293: and esi, eax
    rsi = t337;

    // 0x18147829f: mov esi, r9d
    rsi = t338;

    // 0x1814782a7: and esi, eax
    rsi = t339;

    // 0x1814782af: mov esi, r9d
    rsi = t340;

    // 0x1814782b8: and esi, r11d
    rsi = t341;

    // 0x1814782c1: xor edx, 0xfdd157fc
    rdx = t342;

    // 0x1814782c7: mov r9d, r15d
    r9 = t343;

    // 0x1814782ca: and r9d, eax
    r9 = t344;

    // 0x1814782cd: mov esi, r15d
    rsi = t345;

    // 0x1814782d0: and esi, r11d
    rsi = t346;

    // 0x1814782d3: mov r11d, edi
    r11 = t347;

    // 0x1814782d6: and r11b, 0x1f
    r11 = t348;

    // 0x1814782da: mov r14d, ecx
    r14 = t349;

    // 0x1814782dd: and r14b, 0x1f
    r14 = t350;

    // 0x1814782e1: and r8b, 0x1f
    r8 = t351;

    // 0x1814782e5: and r10b, 0x1f
    r10 = t352;

    // 0x1814782e9: shr dil, 5
    rdi = t353;

    // 0x1814782ed: shr cl, 5
    rcx = t354;

    // 0x1814782f3: adc cl, 0
    rcx = t355;

    // 0x1814782f6: mov r8d, ecx
    r8 = t356;

    // 0x1814782f9: or r8b, dil
    r8 = t357;

    // 0x1814782ff: adc cl, dil
    rcx = t358;

    // 0x181478302: and bl, 0x1f
    rbx = t359;

    // 0x181478308: sbb cl, r8b
    rcx = t360;

    // 0x18147830b: shl cl, 5
    rcx = t361;

    // 0x18147830e: or cl, bl
    rcx = t362;

    // 0x181478310: mov r8d, r13d
    r8 = t363;

    // 0x181478313: shr r8d, cl
    r8 = t364;

    // 0x181478316: mov edi, r8d
    rdi = t364;

    // 0x181478319: and edi, r13d
    rdi = t365;

    // 0x18147831c: lea ecx, [r8 + r13]
    rcx = t366;

    // 0x181478320: lea edi, [r12 + rdi*2]
    rdi = t367;

    // 0x181478324: mov ebx, ecx
    rbx = t366;

    // 0x181478326: sub ecx, edi
    rcx = t368;

    // 0x181478328: mov r10d, r8d
    r10 = t364;

    // 0x18147832b: mov edi, r8d
    rdi = t364;

    // 0x18147832e: shr r8d, 0x13
    r8 = t369;

    // 0x181478332: and r8d, dword ptr [rbp - 0x10]
    r8 = t370;

    // 0x18147833b: and r10d, eax
    r10 = t371;

    // 0x18147833e: and ebx, eax
    rbx = t372;

    // 0x181478340: shr edi, 0x14
    rdi = t373;

    // 0x181478343: and ecx, eax
    rcx = t374;

    // 0x181478347: adc r8w, 0
    r8 = t375;

    // 0x18147834f: adc di, word ptr [rbp - 0x28]
    rdi = t376;

    // 0x181478353: sub edi, r8d
    rdi = t377;

    // 0x181478356: mov r8d, edi
    r8 = t377;

    // 0x181478359: shl r8d, 0x14
    r8 = t378;

    // 0x18147835d: or r8d, ecx
    r8 = t379;

    // 0x181478360: mov ecx, r8d
    rcx = t379;

    // 0x181478368: and ecx, eax
    rcx = t380;

    // 0x18147836f: and r8d, eax
    r8 = t381;

    // 0x181478372: shr r15, 0x1a
    r15 = t382;

    // 0x181478376: imul r15d, r8d
    r15 = t383;

    // 0x18147837e: mov ebx, r8d
    rbx = t381;

    // 0x181478381: mov r14d, r8d
    r14 = t381;

    // 0x181478384: imul r14d, esi
    r14 = t384;

    // 0x181478388: shr ecx, 0xd
    rcx = t385;

    // 0x18147838b: shr r9d, 0xd
    r9 = t386;

    // 0x18147838f: imul ebx, r9d
    rbx = t387;

    // 0x181478393: imul r9d, ecx
    r9 = t388;

    // 0x181478397: mov r11d, ecx
    r11 = t385;

    // 0x18147839a: imul r11d, esi
    r11 = t389;

    // 0x18147839e: mov ecx, r11d
    rcx = t389;

    // 0x1814783a1: shl ecx, 0xd
    rcx = t390;

    // 0x1814783a4: mov r8d, ebx
    r8 = t387;

    // 0x1814783a7: shl r8d, 0xd
    r8 = t391;

    // 0x1814783ab: add r8d, r14d
    r8 = t392;

    // 0x1814783ae: mov r15d, r8d
    r15 = t392;

    // 0x1814783b1: add r8d, ecx
    r8 = t393;

    // 0x1814783b4: shr edi, 6
    rdi = t394;

    // 0x1814783b7: and edi, 0x3f
    rdi = t395;

    // 0x1814783ba: imul edi, esi
    rdi = t396;

    // 0x1814783c2: and r15d, eax
    r15 = t397;

    // 0x1814783c5: lea r12d, [rdx + 0x5d3ad025]
    r12 = t398;

    // 0x1814783cc: lea esi, [rdx + r8]
    rsi = t399;

    // 0x1814783d0: add esi, 0x5d3ad025
    rsi = t400;

    // 0x1814783d6: mov edx, r8d
    rdx = t393;

    // 0x1814783d9: mov r13d, r8d
    r13 = t393;

    // 0x1814783dc: and r13d, eax
    r13 = t401;

    // 0x1814783e4: and edx, eax
    rdx = t402;

    // 0x1814783e6: mov r10d, esi
    r10 = t400;

    // 0x1814783e9: and r10d, eax
    r10 = t403;

    // 0x1814783ec: mov rax, qword ptr [rbp - 0x18]
    rax = v7080;

    // 0x1814783f0: mov ecx, eax
    rcx = t404;

    // 0x1814783f2: xor cl, 0xca
    rcx = t405;

    // 0x1814783f5: add cl, 0x92
    rcx = t406;

    // 0x1814783f8: shr r12d, 0x14
    r12 = t407;

    // 0x1814783fc: mov r8d, r13d
    r8 = t401;

    // 0x1814783ff: shr r8d, 0x14
    r8 = t408;

    // 0x181478403: shr r11d, 0xd
    r11 = t409;

    // 0x181478407: shr ebx, 0xd
    rbx = t410;

    // 0x18147840f: seta al
    rax = t411;

    // 0x181478412: add edi, dword ptr [rbp - 0x28]
    rdi = t412;

    // 0x181478415: add edi, r9d
    rdi = t413;

    // 0x181478418: add edi, r11d
    rdi = t414;

    // 0x18147841b: add edi, ebx
    rdi = t415;

    // 0x181478420: adc edi, eax
    rdi = t416;

    // 0x181478422: shl edi, 6
    rdi = t417;

    // 0x181478428: adc r8w, r12w
    r8 = t418;

    // 0x18147842c: add r8d, edi
    r8 = t419;

    // 0x18147842f: mov edx, r8d
    rdx = t419;

    // 0x181478432: shl edx, 0x14
    rdx = t420;

    // 0x181478435: or edx, r10d
    rdx = t421;

    // 0x181478438: shr edx, cl
    rdx = t422;

    // 0x18147843a: lea r9d, [rdx + rsi]
    r9 = t423;

    // 0x18147843e: and esi, edx
    rsi = t424;

    // 0x181478440: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3565;

    // 0x181478444: lea eax, [rbx + rsi*2]
    rax = t425;

    // 0x18147844b: sub r9d, eax
    r9 = t426;

    // 0x18147844e: mov rax, qword ptr [rbp - 0x18]
    rax = v7080;

    // 0x181478452: mov ecx, eax
    rcx = t427;

    // 0x181478454: xor cl, 0xb7
    rcx = t428;

    // 0x181478457: add cl, 0x12
    rcx = t429;

    // 0x181478460: shl r13d, cl
    r13 = t430;

    // 0x181478463: mov eax, r9d
    rax = t426;

    // 0x18147846b: and eax, ecx
    rax = t431;

    // 0x181478471: mov edi, r13d
    rdi = t430;

    // 0x181478474: and edi, 0xffc00
    rdi = t432;

    // 0x181478480: mov ecx, r13d
    rcx = t430;

    // 0x181478483: and ecx, r15d
    rcx = t433;

    // 0x18147848c: mov r14d, r9d
    r14 = t426;

    // 0x18147848f: and r14d, r15d
    r14 = t434;

    // 0x181478492: mov esi, r14d
    rsi = t434;

    // 0x181478495: imul esi, ecx
    rsi = t435;

    // 0x18147849e: mov r12d, eax
    r12 = t431;

    // 0x1814784a1: shr r12d, 0xa
    r12 = t436;

    // 0x1814784a5: mov eax, r12d
    rax = t436;

    // 0x1814784a8: imul eax, ecx
    rax = t437;

    // 0x1814784b1: shl eax, 0xa
    rax = t438;

    // 0x1814784b4: shr edi, 0xa
    rdi = t439;

    // 0x1814784b7: mov ecx, r14d
    rcx = t434;

    // 0x1814784ba: imul ecx, edi
    rcx = t440;

    // 0x1814784c3: mov r11d, ecx
    r11 = t440;

    // 0x1814784c6: shl r11d, 0xa
    r11 = t441;

    // 0x1814784ca: add r11d, esi
    r11 = t442;

    // 0x1814784d1: add r11d, eax
    r11 = t443;

    // 0x1814784d4: lea ecx, [r11 + r9]
    rcx = t444;

    // 0x1814784dc: and r11d, r9d
    r11 = t445;

    // 0x1814784df: lea eax, [rbx + r11*2]
    rax = t446;

    // 0x1814784e3: mov rsi, rcx
    rsi = v8228;

    // 0x1814784e6: sub esi, eax
    rsi = t447;

    // 0x1814784ec: shr r10d, 0x13
    r10 = t448;

    // 0x1814784f0: lea r10d, [r10 + r8*2]
    r10 = t449;

    // 0x1814784f4: mov r11d, edx
    r11 = t422;

    // 0x1814784f7: mov eax, edx
    rax = t422;

    // 0x1814784f9: shr edx, 0x13
    rdx = t450;

    // 0x1814784fc: and edx, r10d
    rdx = t451;

    // 0x181478505: and r11d, r10d
    r11 = t452;

    // 0x181478508: mov ebx, dword ptr [rbp - 0x1c]
    rbx = t423;

    // 0x18147850b: and ebx, r10d
    rbx = t453;

    // 0x181478512: and ecx, r10d
    rcx = t454;

    // 0x18147851c: mov ecx, esi
    rcx = t447;

    // 0x18147851e: and ecx, r10d
    rcx = t455;

    // 0x181478527: mov r10, qword ptr [rbp - 0x18]
    r10 = v7080;

    // 0x18147852b: xor r10b, 0x2e
    r10 = t456;

    // 0x18147852f: add r10b, 0x7d
    r10 = t457;

    // 0x181478533: shr eax, 0x14
    rax = t458;

    // 0x181478539: adc dx, 0
    rdx = t459;

    // 0x181478540: adc ax, r8w
    rax = t460;

    // 0x181478544: sub eax, edx
    rax = t461;

    // 0x181478546: mov r8d, r13d
    r8 = t430;

    // 0x181478549: shr r8d, 0x14
    r8 = t462;

    // 0x18147854d: mov r11d, r12d
    r11 = t436;

    // 0x181478550: imul r12d, r8d
    r12 = t463;

    // 0x181478554: and r8d, r15d
    r8 = t464;

    // 0x181478557: imul r8d, r14d
    r8 = t465;

    // 0x18147855b: mov edx, r13d
    rdx = t430;

    // 0x18147855e: shr edx, 0x1e
    rdx = t466;

    // 0x181478561: imul edx, r9d
    rdx = t467;

    // 0x181478565: imul r11d, edi
    r11 = t468;

    // 0x181478569: mov ecx, dword ptr [rbp - 0xa4]
    rcx = t437;

    // 0x18147856f: shr ecx, 0xa
    rcx = t469;

    // 0x181478572: mov esi, dword ptr [rbp - 0xa0]
    rsi = t440;

    // 0x181478578: shr esi, 0xa
    rsi = t470;

    // 0x18147857e: mov ebx, dword ptr [rbp - 0x40]
    rbx = t471;

    // 0x181478587: seta r9b
    r9 = t472;

    // 0x18147858b: and r15d, eax
    r15 = t473;

    // 0x18147858e: imul r15d, dword ptr [rbp - 0xac]
    r15 = t474;

    // 0x181478596: mov r14d, eax
    r14 = t461;

    // 0x181478599: and r14d, 0xfff
    r14 = t475;

    // 0x1814785a0: imul edi, r14d
    rdi = t476;

    // 0x1814785a4: shr r14d, 0xa
    r14 = t477;

    // 0x1814785a8: imul r14d, r13d
    r14 = t478;

    // 0x1814785ac: add edx, r12d
    rdx = t479;

    // 0x1814785af: add edx, edi
    rdx = t480;

    // 0x1814785b1: add edx, r14d
    rdx = t481;

    // 0x1814785b4: add r8d, r11d
    r8 = t482;

    // 0x1814785b7: add r8d, ecx
    r8 = t483;

    // 0x1814785ba: add r8d, esi
    r8 = t484;

    // 0x1814785bd: shl edx, 0xa
    rdx = t485;

    // 0x1814785c0: mov edi, dword ptr [rbp - 0x10]
    rdi = t486;

    // 0x1814785c5: adc r8d, r9d
    r8 = t487;

    // 0x1814785c8: add edx, r15d
    rdx = t488;

    // 0x1814785cb: add edx, r8d
    rdx = t489;

    // 0x1814785ce: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8067;

    // 0x1814785d2: shr ecx, 0x13
    rcx = t490;

    // 0x1814785d5: lea ecx, [rcx + rax*2]
    rcx = t491;

    // 0x1814785d8: mov esi, edi
    rsi = t486;

    // 0x1814785da: shr esi, 0x13
    rsi = t492;

    // 0x1814785dd: lea esi, [rsi + rdx*2]
    rsi = t493;

    // 0x1814785e0: and esi, ecx
    rsi = t494;

    // 0x1814785e2: mov r8d, dword ptr [rbp - 0xa8]
    r8 = t455;

    // 0x1814785e9: mov ecx, dword ptr [rbp - 0x1c]
    rcx = t454;

    // 0x1814785ef: adc si, 0
    rsi = t495;

    // 0x1814785f5: adc ax, 0
    rax = t496;

    // 0x1814785f9: add eax, edx
    rax = t497;

    // 0x1814785fb: sub eax, esi
    rax = t498;

    // 0x1814785fd: mov edx, eax
    rdx = t498;

    // 0x1814785ff: shl edx, 0x14
    rdx = t499;

    // 0x181478602: or edx, r8d
    rdx = t500;

    // 0x181478605: mov ecx, r10d
    rcx = t501;

    // 0x181478608: shr edx, cl
    rdx = t502;

    // 0x18147860a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8251;

    // 0x18147860e: lea esi, [rdx + rcx]
    rsi = t503;

    // 0x181478611: and ecx, edx
    rcx = t504;

    // 0x181478613: mov r12, qword ptr [rbp - 0x38]
    r12 = v3565;

    // 0x181478617: lea ecx, [r12 + rcx*2]
    rcx = t505;

    // 0x18147861b: mov edi, esi
    rdi = t503;

    // 0x18147861d: sub esi, ecx
    rsi = t506;

    // 0x18147861f: mov ecx, r8d
    rcx = t455;

    // 0x181478622: shr ecx, 0x13
    rcx = t507;

    // 0x181478625: lea ebx, [rcx + rax*2]
    rbx = t508;

    // 0x181478628: mov ecx, edx
    rcx = t502;

    // 0x18147862a: shr edx, 0x13
    rdx = t509;

    // 0x18147862d: and edx, ebx
    rdx = t510;

    // 0x181478634: and edi, ebx
    rdi = t511;

    // 0x181478636: shr ecx, 0x14
    rcx = t512;

    // 0x181478639: and esi, ebx
    rsi = t513;

    // 0x181478643: adc dx, 0
    rdx = t514;

    // 0x18147864a: adc cx, ax
    rcx = t515;

    // 0x18147864d: sub ecx, edx
    rcx = t516;

    // 0x18147864f: mov eax, ecx
    rax = t516;

    // 0x181478651: shl eax, 0x14
    rax = t517;

    // 0x181478654: or eax, esi
    rax = t518;

    // 0x18147865b: and edx, eax
    rdx = t519;

    // 0x181478662: and eax, esi
    rax = t520;

    // 0x181478664: mov r11, qword ptr [rbp - 0x100]
    r11 = v7098;

    // 0x18147866b: shr r11, 0x1a
    r11 = t521;

    // 0x18147866f: imul r11d, eax
    r11 = t522;

    // 0x181478673: mov esi, eax
    rsi = t520;

    // 0x181478675: mov ebx, eax
    rbx = t520;

    // 0x181478677: mov r10d, dword ptr [rbp - 0xb0]
    r10 = t341;

    // 0x18147867e: imul ebx, r10d
    rbx = t523;

    // 0x181478682: mov eax, dword ptr [rbp - 0xb4]
    rax = t339;

    // 0x181478688: shr eax, 0xd
    rax = t524;

    // 0x18147868b: imul esi, eax
    rsi = t525;

    // 0x18147868e: mov r14d, eax
    r14 = t524;

    // 0x181478691: mov eax, esi
    rax = t525;

    // 0x181478693: shl eax, 0xd
    rax = t526;

    // 0x181478696: shr edx, 0xd
    rdx = t527;

    // 0x181478699: mov edi, edx
    rdi = t527;

    // 0x18147869b: imul edi, r10d
    rdi = t528;

    // 0x18147869f: mov r9d, edi
    r9 = t528;

    // 0x1814786a2: shl r9d, 0xd
    r9 = t529;

    // 0x1814786a6: add r9d, ebx
    r9 = t530;

    // 0x1814786a9: mov r8d, r9d
    r8 = t530;

    // 0x1814786ac: add r9d, eax
    r9 = t531;

    // 0x1814786af: imul edx, r14d
    rdx = t532;

    // 0x1814786b3: mov r15d, edx
    r15 = t532;

    // 0x1814786b6: shr ecx, 6
    rcx = t533;

    // 0x1814786b9: and ecx, 0x3f
    rcx = t534;

    // 0x1814786bc: imul ecx, r10d
    rcx = t535;

    // 0x1814786c6: and r8d, r10d
    r8 = t536;

    // 0x1814786c9: mov rax, qword ptr [rbp - 0x108]
    rax = v7208;

    // 0x1814786d0: lea edx, [rax + r9]
    rdx = t537;

    // 0x1814786d4: add edx, 0x6394aafc
    rdx = t538;

    // 0x1814786da: and r9d, r10d
    r9 = t539;

    // 0x1814786dd: and r13d, edx
    r13 = t540;

    // 0x1814786e0: mov r14d, dword ptr [rbp - 0x50]
    r14 = t336;

    // 0x1814786e4: shr r14d, 0x14
    r14 = t541;

    // 0x1814786e8: mov eax, r9d
    rax = t539;

    // 0x1814786eb: shr eax, 0x14
    rax = t542;

    // 0x1814786ee: shr edi, 0xd
    rdi = t543;

    // 0x1814786f1: shr esi, 0xd
    rsi = t544;

    // 0x1814786fa: seta r10b
    r10 = t545;

    // 0x1814786fe: add ecx, r11d
    rcx = t546;

    // 0x181478701: add ecx, r15d
    rcx = t547;

    // 0x181478704: add ecx, edi
    rcx = t548;

    // 0x181478706: add ecx, esi
    rcx = t549;

    // 0x18147870b: adc ecx, r10d
    rcx = t550;

    // 0x18147870e: shl ecx, 6
    rcx = t551;

    // 0x181478715: adc ax, r14w
    rax = t552;

    // 0x181478720: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3348;

    // 0x181478727: mov r8, qword ptr [rbp - 0x120]
    r8 = v4884;

    // 0x181478732: add eax, ecx
    rax = t553;

    // 0x181478734: mov ecx, eax
    rcx = t553;

    // 0x181478736: shl ecx, 0x14
    rcx = t554;

    // 0x181478739: or ecx, r13d
    rcx = t555;

    // 0x18147873c: mov esi, ecx
    rsi = t555;

    // 0x18147873e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3335;

    // 0x181478745: add ecx, edi
    rcx = t555;

    // 0x18147874d: mov edi, ecx
    rdi = t555;

    // 0x18147874f: sub ecx, edx
    rcx = t555;

    // 0x181478756: and esi, edx
    rsi = t556;

    // 0x181478758: and edi, edx
    rdi = t557;

    // 0x18147875a: and ecx, edx
    rcx = t558;

    // 0x18147875c: shr eax, 6
    rax = t559;

    // 0x18147875f: and eax, 0x3f
    rax = t560;

    // 0x181478764: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x18147876b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6508;

    // 0x181478776: adc eax, 0
    rax = t560;

    // 0x181478779: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6586;

    // 0x181478784: sbb eax, 0
    rax = t560;

    // 0x181478787: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6744;

    // 0x181478793: shl rax, 0x1a
    rax = t561;

    // 0x181478797: or rcx, rax
    rcx = t562;

    // 0x1814787a4: and rcx, rax
    rcx = t563;

    // 0x1814787a7: add rcx, qword ptr [rbp - 0x60]
    rcx = t564;

    // 0x1814787b5: imul rax, rcx
    rax = t565;

    // 0x1814787b9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6948;

    // 0x1814787bd: sub rax, rcx
    rax = t566;

    // 0x1814787c0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v6496;

    // 0x1814787cb: add rax, rcx
    rax = v9473;

    // 0x1814787d6: mov rax, qword ptr [rbp - 0x150]
    rax = v2965;

    // 0x1814787dd: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3058;

    // 0x1814787e4: sub rax, rcx
    rax = v9508;

    // 0x1814787ec: add rax, rcx
    rax = v9510;

    // 0x1814787ef: pshufd xmm2, xmm1, 0xee
    zmm2 = 0x0;

    // 0x1814787f9: mov r10, qword ptr [rbp - 0x158]
    r10 = v2993;

    // 0x181478808: mov r8, qword ptr [rbp - 0x160]
    r8 = v2980;

    // 0x18147881a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2834;

    // 0x181478824: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3224;

    // 0x18147882d: mov r11, qword ptr [rbp - 0x90]
    r11 = v2815;

    // 0x181478837: mov cl, byte ptr [rbp - 5]
    rcx = t567;

    // 0x18147883a: and cl, byte ptr [rbp - 4]
    rcx = t568;

    // 0x18147883d: mov r13b, byte ptr [rbp - 8]
    r13 = t569;

    // 0x181478841: and cl, r13b
    rcx = t570;

    // 0x181478844: movzx edx, cl
    rdx = t571;

    // 0x18147884c: mov cl, byte ptr [rbp - 1]
    rcx = t572;

    // 0x18147884f: and cl, byte ptr [rbp - 2]
    rcx = t573;

    // 0x181478852: and cl, byte ptr [rbp - 3]
    rcx = t574;

    // 0x181478858: mov al, byte ptr [rbp - 6]
    rax = t575;

    // 0x18147885b: and al, cl
    rax = t576;

    // 0x18147885d: movzx ecx, al
    rcx = t577;

    // 0x181478868: mov rax, rcx
    rax = v9669;

    // 0x18147886e: add rdx, r8
    rdx = v9676;

    // 0x181478871: add rax, rsi
    rax = v9534;

    // 0x18147888f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3376;

    // 0x1814788b6: mov r8, qword ptr [rbp - 0x168]
    r8 = v2898;

    // 0x1814788c0: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3006;

    // 0x1814788c7: add rdi, rdx
    rdi = v9770;

    // 0x1814788ca: add rax, rdx
    rax = v9762;

    // 0x1814788d7: xor rdx, qword ptr [rbp - 0x18]
    rdx = t578;

    // 0x1814788e5: imul rsi, rdx
    rsi = t579;

    // 0x1814788ee: mov rdx, r8
    rdx = v9768;

    // 0x1814788f1: add rdx, rdi
    rdx = v9815;

    // 0x1814788f4: sub rsi, rdx
    rsi = t580;

    // 0x1814788f7: sub rax, rdi
    rax = v9788;

    // 0x181478902: sub rsi, rax
    rsi = v9825;

    // 0x18147890f: add rdx, rsi
    rdx = t581;

    // 0x181478912: mov rsi, rdi
    rsi = v9811;

    // 0x181478915: add rsi, qword ptr [rbp - 0x170]
    rsi = v2918;

    // 0x18147891c: add rsi, rax
    rsi = v9841;

    // 0x181478923: add rsi, rdx
    rsi = v9881;

    // 0x181478938: mov rax, qword ptr [rbp - 0x178]
    rax = v3019;

    // 0x18147893f: imul rsi, rax
    rsi = t582;

    // 0x181478947: add rsi, rax
    rsi = v9906;

    // 0x18147894a: pshufd xmm1, xmm0, 0xee
    zmm1 = 0xff000000ff000000ff000000ff;

    // 0x181478954: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3045;

    // 0x181478963: mov rax, qword ptr [rbp - 0x188]
    rax = v3032;

    // 0x181478971: mov r10, rax
    r10 = v9950;

    // 0x181478974: mov rax, rcx
    rax = v9669;

    // 0x18147897a: add rdx, r10
    rdx = v9954;

    // 0x18147897d: add rax, rdi
    rax = v9926;

    // 0x181478980: adc rdx, r8
    rdx = v9938;

    // 0x1814789a5: mov r8, r11
    r8 = v9584;

    // 0x1814789b8: mov al, byte ptr [rbp - 5]
    rax = t583;

    // 0x1814789bb: and al, r13b
    rax = t584;

    // 0x1814789be: mov r13b, byte ptr [rbp - 4]
    r13 = t585;

    // 0x1814789c2: and r13b, r9b
    r13 = t586;

    // 0x1814789c5: and r13b, al
    r13 = t586;

    // 0x1814789d2: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2796;

    // 0x181478a05: mov rax, r9
    rax = v9569;

    // 0x181478a0b: mov r14, r8
    r14 = v10149;

    // 0x181478a0e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v5701;

    // 0x181478a1c: add rax, rdi
    rax = v10127;

    // 0x181478a1f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3224;

    // 0x181478a33: mov r9, r8
    r9 = v10199;

    // 0x181478a39: mov r11, rax
    r11 = v10180;

    // 0x181478a40: mov al, byte ptr [rbp - 1]
    rax = t587;

    // 0x181478a43: and al, byte ptr [rbp - 3]
    rax = t588;

    // 0x181478a46: mov dil, byte ptr [rbp - 9]
    rdi = t589;

    // 0x181478a4a: or dil, byte ptr [rbp - 7]
    rdi = t590;

    // 0x181478a4e: or dil, byte ptr [rbp - 0xa]
    rdi = t591;

    // 0x181478a52: mov sil, byte ptr [rbp - 2]
    rsi = t592;

    // 0x181478a56: and sil, dil
    rsi = t593;

    // 0x181478a59: and sil, al
    rsi = t594;

    // 0x181478a5c: and dil, byte ptr [rbp - 0x38]
    rdi = t595;

    // 0x181478a68: movzx eax, dil
    rax = t596;

    // 0x181478a7b: add rsi, qword ptr [rbp - 0x118]
    rsi = t597;

    // 0x181478a82: mov rdi, rsi
    rdi = v10308;

    // 0x181478a85: sub rdi, r11
    rdi = t598;

    // 0x181478a88: sub rdi, r9
    rdi = v10318;

    // 0x181478a8f: add r9, r11
    r9 = v10217;

    // 0x181478a92: add r9, rdi
    r9 = v10338;

    // 0x181478ab3: mov rax, r9
    rax = v10346;

    // 0x181478ad7: mov rax, r10
    rax = v10068;

    // 0x181478ada: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2871;

    // 0x181478afe: add rdi, qword ptr [rbp - 0x128]
    rdi = t599;

    // 0x181478b05: mov edx, edi
    rdx = t600;

    // 0x181478b07: sub dl, r9b
    rdx = t601;

    // 0x181478b0a: mov eax, r13d
    rax = t602;

    // 0x181478b0d: mul dl
    rax = t603;

    // 0x181478b0f: mov edx, eax
    rdx = t604;

    // 0x181478b15: add dl, r9b
    rdx = t605;

    // 0x181478b22: shr rsi, 0x38
    rsi = t606;

    // 0x181478b26: sub sil, dl
    rsi = t607;

    // 0x181478b29: sub sil, al
    rsi = t607;

    // 0x181478b2c: mov eax, esi
    rax = t608;

    // 0x181478b2e: mul r14b
    rax = t609;

    // 0x181478b35: shr rdi, 8
    rdi = t610;

    // 0x181478b39: sub rdi, r9
    rdi = t611;

    // 0x181478b40: add dl, cl
    rdx = t605;

    // 0x181478b42: add dl, al
    rdx = t605;

    // 0x181478b4c: add rdi, r9
    rdi = v10558;

    // 0x181478b4f: mov rax, rdi
    rax = v10604;

    // 0x181478b7d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5290;

    // 0x181478ba0: add rdx, rcx
    rdx = v10658;

    // 0x181478ba8: sub rcx, rdx
    rcx = v10654;

    // 0x181478bb5: add rsi, rcx
    rsi = v10680;

    // 0x181478bc7: sub rcx, rsi
    rcx = v10672;

    // 0x181478bd4: add rdi, rcx
    rdi = v10710;

    // 0x181478bdf: add rax, r10
    rax = v10438;

    // 0x181478be2: add rax, rdx
    rax = v10724;

    // 0x181478be5: add rax, rsi
    rax = v10732;

    // 0x181478be8: add rax, rdi
    rax = v10740;

    // 0x181478c06: pop rbp
    rbp = v2057;

    // 0x180bb5b47: mov rbp, rsp
    rbp = v10787;

    // 0x180bb5b4a: sub rsp, 0x3d0
    rsp = 0x7fff001fea60;

    // 0x180bb5b51: mov r13, r12
    r13 = v9371;

    // 0x180bb5b54: mov r10, qword ptr [r12 + 0x78]
    r10 = v9423;

    // 0x180bb5b59: mov r9, qword ptr [r12 + 0x80]
    r9 = v9489;

    // 0x180bb5b61: mov rax, qword ptr [r12 + 0x170]
    rax = v9885;

    // 0x180bb5bfe: add rsi, rdi
    rsi = v10935;

    // 0x180bb5c15: add r12, rcx
    r12 = v10826;

    // 0x180bb5c1b: add r12, rdi
    r12 = v10981;

    // 0x180bb5c3c: imul rdx, r9
    rdx = t612;

    // 0x180bb5c72: mov r10, rsi
    r10 = v11076;

    // 0x180bb5c7c: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2398;

    // 0x180bb5c9b: imul rsi, r9
    rsi = t613;

    // 0x180bb5c9f: add rsi, rdi
    rsi = t614;

    // 0x180bb5ca2: sub rsi, rcx
    rsi = t615;

    // 0x180bb5caf: add rdi, rsi
    rdi = t616;

    // 0x180bb5cb2: mov r14, rdi
    r14 = v11138;

    // 0x180bb5d41: imul r14, rsi
    r14 = v11146;

    // 0x180bb5e23: mov r15, qword ptr [rbp - 0x208]
    r15 = v11019;

    // 0x180bb5e2a: mov r10, r15
    r10 = v11656;

    // 0x180bb5e2d: xor r10, r9
    r10 = t617;

    // 0x180bb5e30: imul r10, r9
    r10 = t618;

    // 0x180bb5e34: mov rcx, r10
    rcx = v11667;

    // 0x180bb5e37: shr rcx, 0x3c
    rcx = t619;

    // 0x180bb5e3b: mov rdi, r10
    rdi = v11667;

    // 0x180bb5e3e: shr rdi, 0x20
    rdi = t620;

    // 0x180bb5e42: shr rdi, cl
    rdi = t621;

    // 0x180bb5e52: xor rdi, r10
    rdi = t622;

    // 0x180bb5e55: imul rdi, r9
    rdi = t623;

    // 0x180bb5e63: mov r9, r15
    r9 = v11656;

    // 0x180bb5e66: xor r9, r8
    r9 = t624;

    // 0x180bb5e69: imul r9, r8
    r9 = t625;

    // 0x180bb5e6d: mov rcx, r9
    rcx = v11728;

    // 0x180bb5e70: shr rcx, 0x3c
    rcx = t626;

    // 0x180bb5e74: mov r10, r9
    r10 = v11728;

    // 0x180bb5e77: shr r10, 0x20
    r10 = t627;

    // 0x180bb5e7b: shr r10, cl
    r10 = t628;

    // 0x180bb5e7e: xor r10, r9
    r10 = t629;

    // 0x180bb5e81: imul r10, r8
    r10 = t630;

    // 0x180bb5e85: xor rdi, r10
    rdi = t631;

    // 0x180bb5e88: mov r11, r10
    r11 = v11764;

    // 0x180bb5e95: xor r8, rdi
    r8 = t632;

    // 0x180bb5ea2: mov r9, r15
    r9 = v11656;

    // 0x180bb5ea5: xor r9, rdi
    r9 = t633;

    // 0x180bb5ea8: imul r9, rdi
    r9 = t634;

    // 0x180bb5eac: mov rcx, r9
    rcx = v11797;

    // 0x180bb5eaf: shr rcx, 0x3c
    rcx = t635;

    // 0x180bb5eb3: mov r10, r9
    r10 = v11797;

    // 0x180bb5eb6: shr r10, 0x20
    r10 = t636;

    // 0x180bb5eba: shr r10, cl
    r10 = t637;

    // 0x180bb5ebd: xor r10, r9
    r10 = t638;

    // 0x180bb5ec0: imul r10, rdi
    r10 = t639;

    // 0x180bb5ec4: xor r10, r11
    r10 = t640;

    // 0x180bb5ed8: xor rcx, r10
    rcx = t641;

    // 0x180bb5edd: or rcx, r8
    rcx = t642;

    // 0x180bb5ee7: sete dil
    rdi = t643;

    // 0x180bb5eeb: mov ebx, edi
    rbx = t644;

    // 0x180bb5efd: mov r9, r15
    r9 = v11656;

    // 0x180bb5f00: xor r9, rdi
    r9 = t645;

    // 0x180bb5f03: imul r9, rdi
    r9 = t646;

    // 0x180bb5f07: mov rcx, r9
    rcx = v11912;

    // 0x180bb5f0a: shr rcx, 0x3c
    rcx = t647;

    // 0x180bb5f0e: mov r8, r9
    r8 = v11912;

    // 0x180bb5f11: shr r8, 0x20
    r8 = t648;

    // 0x180bb5f15: shr r8, cl
    r8 = t649;

    // 0x180bb5f1f: mov rcx, qword ptr [r13]
    rcx = v9373;

    // 0x180bb5f2a: mov rcx, qword ptr [r13 + 8]
    rcx = v2059;

    // 0x180bb5f4b: mov rcx, qword ptr [r13 + 0x38]
    rcx = v9394;

    // 0x180bb5f56: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x180bb5f61: mov rcx, qword ptr [r13 + 0xa0]
    rcx = v9524;

    // 0x180bb5f6f: mov rcx, qword ptr [r13 + 0xb8]
    rcx = v2054;

    // 0x180bb5f7d: mov rcx, qword ptr [r13 + 0xc8]
    rcx = v2051;

    // 0x180bb5f99: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2058;

    // 0x180bb5fa7: mov rcx, qword ptr [r13 + 0x148]
    rcx = v9703;

    // 0x180bb5fb5: mov r10, qword ptr [r13 + 0x140]
    r10 = v9695;

    // 0x180bb5fc3: mov rcx, qword ptr [r13 + 0x188]
    rcx = v9979;

    // 0x180bb5fd1: mov r14, qword ptr [r13 + 0x180]
    r14 = v9971;

    // 0x180bb5fe8: xor r8, r9
    r8 = t650;

    // 0x180bb5feb: imul r8, rdi
    r8 = t651;

    // 0x180bb5fef: xor r8, r11
    r8 = t652;

    // 0x180bb5ffc: xor rax, r8
    rax = t653;

    // 0x180bb600b: sete al
    rax = t654;

    // 0x180bb6014: mov ecx, ebx
    rcx = t644;

    // 0x180bb6016: and ecx, eax
    rcx = t655;

    // 0x180bb601f: imul rdx, rcx
    rdx = t656;

    // 0x180bb603b: sub rax, rdx
    rax = t657;

    // 0x180bb603e: mov r8, rdx
    r8 = v12210;

    // 0x180bb6048: imul rax, rsi
    rax = v12237;

    // 0x180bb605d: mov r15, qword ptr [rbp - 0x2f8]
    r15 = v10815;

    // 0x180bb6072: add rcx, rax
    rcx = v12281;

    // 0x180bb608e: mov r9, qword ptr [rbp - 0x158]
    r9 = v10847;

    // 0x180bb6098: mov r13, qword ptr [rbp - 0x288]
    r13 = v11091;

    // 0x180bb60a8: mov rdi, rcx
    rdi = v12338;

    // 0x180bb60d7: add rsi, r8
    rsi = t658;

    // 0x180bb60e2: sub rdi, rsi
    rdi = v12346;

    // 0x180bb60e5: add rax, rdx
    rax = v12358;

    // 0x180bb60e8: add rsi, rax
    rsi = v12421;

    // 0x180bb6105: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x180bb6135: mov r10, r14
    r10 = v12134;

    // 0x180bb616f: mov r14, rdi
    r14 = v12630;

    // 0x180bb6180: mov r8, rdx
    r8 = v12652;

    // 0x180bb6186: mov r15, r9
    r15 = v12311;

    // 0x180bb6230: mov r10, rdx
    r10 = v12921;

    // 0x180bb6233: xor r10, r8
    r10 = v12928;

    // 0x180bb623a: mov rcx, r10
    rcx = v12939;

    // 0x180bb6241: mov rsi, r10
    rsi = v12939;

    // 0x180bb6262: mov r10, rdx
    r10 = v12921;

    // 0x180bb6265: xor r10, rdi
    r10 = v12993;

    // 0x180bb626c: mov rcx, r10
    rcx = v13004;

    // 0x180bb6273: mov r8, r10
    r8 = v13004;

    // 0x180bb6291: mov r11, rdx
    r11 = v12921;

    // 0x180bb6294: xor r11, r10
    r11 = v13051;

    // 0x180bb629b: mov rcx, r11
    rcx = v13062;

    // 0x180bb62a2: mov rdi, r11
    rdi = v13062;

    // 0x180bb62cd: xor rdx, r8
    rdx = v13118;

    // 0x180bb62d4: mov rcx, rdx
    rcx = v13127;

    // 0x180bb62db: mov r10, rdx
    r10 = v13127;

    // 0x180bb6359: mov r15, r12
    r15 = v12448;

    // 0x180bb6360: mov r10, qword ptr [rbp - 0x70]
    r10 = v12524;

    // 0x180bb6364: mov rdi, r10
    rdi = v13345;

    // 0x180bb6397: mov r8, qword ptr [rbp - 0x48]
    r8 = v12533;

    // 0x180bb639b: mov rcx, r8
    rcx = v13431;

    // 0x180bb63c2: mov rax, r10
    rax = v13345;

    // 0x180bb63d3: mov r13, r12
    r13 = v12448;

    // 0x180bb63ef: mov rsi, r13
    rsi = v13518;

    // 0x180bb63fd: mov r11, rax
    r11 = v13489;

    // 0x180bb6400: mov r12, rax
    r12 = v13489;

    // 0x180bb6425: mov rdx, r8
    rdx = v13431;

    // 0x180bb6491: mov r15, r12
    r15 = v13592;

    // 0x180bb64c8: mov rax, r13
    rax = v13890;

    // 0x180bb64cb: xor rax, r12
    rax = v13897;

    // 0x180bb64d2: mov rcx, rax
    rcx = v13908;

    // 0x180bb64d9: mov r11, rax
    r11 = v13908;

    // 0x180bb64ed: mov rdi, r13
    rdi = v13890;

    // 0x180bb64f0: xor rdi, r8
    rdi = v13937;

    // 0x180bb64f7: mov rcx, rdi
    rcx = v13948;

    // 0x180bb64fe: mov rsi, rdi
    rsi = v13948;

    // 0x180bb6530: mov r8, r13
    r8 = v13890;

    // 0x180bb6533: xor r8, rdi
    r8 = v14015;

    // 0x180bb653a: mov rcx, r8
    rcx = v14026;

    // 0x180bb6541: mov r11, r8
    r11 = v14026;

    // 0x180bb656f: xor r13, rax
    r13 = v14089;

    // 0x180bb6576: mov rcx, r13
    rcx = v14098;

    // 0x180bb657d: mov r8, r13
    r8 = v14098;

    // 0x180bb6584: shr r8, cl
    r8 = v14113;

    // 0x180bb65d9: mov rax, qword ptr [rbp - 0x158]
    rax = v10847;

    // 0x180bb6604: mov r13, r15
    r13 = v13842;

    // 0x180bb664f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13275;

    // 0x180bb6683: mov rsi, rax
    rsi = v14495;

    // 0x180bb6686: xor rsi, rdx
    rsi = v14502;

    // 0x180bb668d: mov rcx, rsi
    rcx = v14513;

    // 0x180bb6694: mov r10, rsi
    r10 = v14513;

    // 0x180bb66af: mov r8, rax
    r8 = v14495;

    // 0x180bb66b2: xor r8, rdx
    r8 = v14553;

    // 0x180bb66b9: mov rcx, r8
    rcx = v14564;

    // 0x180bb66c0: mov rsi, r8
    rsi = v14564;

    // 0x180bb66eb: mov r8, rax
    r8 = v14495;

    // 0x180bb66ee: xor r8, rdx
    r8 = v14620;

    // 0x180bb66f5: mov rcx, r8
    rcx = v14631;

    // 0x180bb66fc: mov rbx, r8
    rbx = v14631;

    // 0x180bb6727: xor rax, rdx
    rax = v14687;

    // 0x180bb672e: mov rcx, rax
    rcx = v14696;

    // 0x180bb6735: mov r8, rax
    r8 = v14696;

    // 0x180bb67c3: mov r12, qword ptr [rbp - 0x70]
    r12 = v12524;

    // 0x180bb67c7: mov rax, r12
    rax = v14979;

    // 0x180bb67d3: mov r15, qword ptr [rbp - 0x48]
    r15 = v12533;

    // 0x180bb67d7: mov rcx, r15
    rcx = v14999;

    // 0x180bb67e5: mov r8, qword ptr [rbp - 0xf0]
    r8 = v13518;

    // 0x180bb67ec: mov rcx, r8
    rcx = v15021;

    // 0x180bb681c: mov rdi, r12
    rdi = v14979;

    // 0x180bb6823: mov rdx, r15
    rdx = v14999;

    // 0x180bb6826: mov r11, r15
    r11 = v14999;

    // 0x180bb6831: mov rdx, r8
    rdx = v15021;

    // 0x180bb6834: mov r15, r8
    r15 = v15021;

    // 0x180bb683e: mov r9, rdx
    r9 = v15119;

    // 0x180bb6851: mov r10, r8
    r10 = v15154;

    // 0x180bb6868: mov rdi, r12
    rdi = v14979;

    // 0x180bb686f: mov r8, r15
    r8 = v15117;

    // 0x180bb689d: mov r13, rdi
    r13 = v15260;

    // 0x180bb68aa: mov rdi, r11
    rdi = v15095;

    // 0x180bb6919: mov rcx, qword ptr [rbp - 0x130]
    rcx = v13824;

    // 0x180bb692b: mov r14, rcx
    r14 = v15476;

    // 0x180bb6947: mov r9, rdi
    r9 = v15524;

    // 0x180bb694a: xor r9, r8
    r9 = v15531;

    // 0x180bb6951: mov rcx, r9
    rcx = v15542;

    // 0x180bb6958: mov rsi, r9
    rsi = v15542;

    // 0x180bb696c: mov r11, rdi
    r11 = v15524;

    // 0x180bb696f: xor r11, r10
    r11 = v15571;

    // 0x180bb6976: mov rcx, r11
    rcx = v15582;

    // 0x180bb697d: mov rbx, r11
    rbx = v15582;

    // 0x180bb69af: mov r10, rdi
    r10 = v15524;

    // 0x180bb69b2: xor r10, r9
    r10 = v15649;

    // 0x180bb69b9: mov rcx, r10
    rcx = v15660;

    // 0x180bb69c0: mov r11, r10
    r11 = v15660;

    // 0x180bb69ee: xor rdi, r8
    rdi = v15723;

    // 0x180bb69f5: mov rcx, rdi
    rcx = v15732;

    // 0x180bb69fc: mov r10, rdi
    r10 = v15732;

    // 0x180bb6a6b: mov rcx, r15
    rcx = v15117;

    // 0x180bb6a72: mov rax, r12
    rax = v14979;

    // 0x180bb6a8b: mov r8, qword ptr [rbp - 0x48]
    r8 = v12533;

    // 0x180bb6a8f: mov rdx, r8
    rdx = v15971;

    // 0x180bb6abc: mov rdi, r8
    rdi = v15971;

    // 0x180bb6abf: mov r9, r8
    r9 = v15971;

    // 0x180bb6acd: mov r13, r15
    r13 = v15117;

    // 0x180bb6ad4: mov rdi, r12
    rdi = v14979;

    // 0x180bb6af4: mov r8, r9
    r8 = v16035;

    // 0x180bb6b25: mov r15, qword ptr [rbp - 0x90]
    r15 = v12121;

    // 0x180bb6b2c: mov rcx, r15
    rcx = v16207;

    // 0x180bb6b9e: mov r14, r11
    r14 = v16365;

    // 0x180bb6ba1: xor r14, rax
    r14 = v16372;

    // 0x180bb6ba8: mov rcx, r14
    rcx = v16383;

    // 0x180bb6baf: mov r10, r14
    r10 = v16383;

    // 0x180bb6bc3: mov r9, r11
    r9 = v16365;

    // 0x180bb6bc6: xor r9, rax
    r9 = v16412;

    // 0x180bb6bcd: mov rcx, r9
    rcx = v16423;

    // 0x180bb6bd4: mov rsi, r9
    rsi = v16423;

    // 0x180bb6be8: mov r8, r11
    r8 = v16365;

    // 0x180bb6beb: xor r8, r12
    r8 = v16452;

    // 0x180bb6bf2: mov rcx, r8
    rcx = v16463;

    // 0x180bb6bf9: mov rdi, r8
    rdi = v16463;

    // 0x180bb6c03: mov rax, qword ptr [rbp - 0x70]
    rax = v12524;

    // 0x180bb6c0c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v13518;

    // 0x180bb6c13: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12533;

    // 0x180bb6c2a: mov r15, rax
    r15 = v16512;

    // 0x180bb6c39: xor r11, rbx
    r11 = v16558;

    // 0x180bb6c40: mov rcx, r11
    rcx = v16567;

    // 0x180bb6c47: mov rax, r11
    rax = v16567;

    // 0x180bb6c4e: shr rax, cl
    rax = v16582;

    // 0x180bb6cfc: mov rsi, qword ptr [rbp - 0x120]
    rsi = v15260;

    // 0x180bb6dba: mov rdi, r8
    rdi = v17071;

    // 0x180bb6dbd: xor rdi, rax
    rdi = v17078;

    // 0x180bb6dc4: mov rcx, rdi
    rcx = v17089;

    // 0x180bb6dcb: mov r10, rdi
    r10 = v17089;

    // 0x180bb6ddf: mov rsi, r8
    rsi = v17071;

    // 0x180bb6de2: xor rsi, rax
    rsi = v17118;

    // 0x180bb6de9: mov rcx, rsi
    rcx = v17129;

    // 0x180bb6df0: mov rbx, rsi
    rbx = v17129;

    // 0x180bb6e04: mov rdx, r8
    rdx = v17071;

    // 0x180bb6e07: xor rdx, r12
    rdx = v17158;

    // 0x180bb6e0e: mov rcx, rdx
    rcx = v17169;

    // 0x180bb6e15: mov r13, rdx
    r13 = v17169;

    // 0x180bb6e1f: mov r14, qword ptr [rbp - 0x130]
    r14 = v13824;

    // 0x180bb6e70: xor r8, r9
    r8 = v17321;

    // 0x180bb6e77: mov rcx, r8
    rcx = v17330;

    // 0x180bb6e7e: mov r14, r8
    r14 = v17330;

    // 0x180bb6eeb: mov r14, qword ptr [rbp - 0x48]
    r14 = v12533;

    // 0x180bb6eef: mov rcx, r14
    rcx = v17462;

    // 0x180bb6f19: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v15906;

    // 0x180bb6f2f: mov rax, rdx
    rax = v17552;

    // 0x180bb6f43: mov r9, qword ptr [rbp - 0xd0]
    r9 = v15052;

    // 0x180bb6fa4: mov rsi, qword ptr [rbp - 0x200]
    rsi = v12108;

    // 0x180bb6fbb: mov r9, rsi
    r9 = v17702;

    // 0x180bb7016: mov r10, r14
    r10 = v17462;

    // 0x180bb701c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v12121;

    // 0x180bb7029: mov r14, rcx
    r14 = v17902;

    // 0x180bb7070: mov rsi, qword ptr [rbp - 0x278]
    rsi = v12548;

    // 0x180bb7091: mov rdx, r10
    rdx = v17898;

    // 0x180bb7096: mov r10, r14
    r10 = v17913;

    // 0x180bb70a0: mov r13, rdx
    r13 = v18084;

    // 0x180bb70a7: mov r8, rcx
    r8 = v18103;

    // 0x180bb7128: mov rsi, rax
    rsi = v18296;

    // 0x180bb712b: xor rsi, rcx
    rsi = v18303;

    // 0x180bb7132: mov rcx, rsi
    rcx = v18314;

    // 0x180bb7139: mov rdi, rsi
    rdi = v18314;

    // 0x180bb714d: mov r11, rax
    r11 = v18296;

    // 0x180bb7150: xor r11, rcx
    r11 = v18343;

    // 0x180bb7157: mov rcx, r11
    rcx = v18354;

    // 0x180bb715e: mov r8, r11
    r8 = v18354;

    // 0x180bb7172: mov r14, rax
    r14 = v18296;

    // 0x180bb7175: xor r14, rbx
    r14 = v18383;

    // 0x180bb717c: mov rcx, r14
    rcx = v18394;

    // 0x180bb7183: mov r9, r14
    r9 = v18394;

    // 0x180bb718a: shr r9, cl
    r9 = v18409;

    // 0x180bb7197: xor rax, r15
    rax = v18423;

    // 0x180bb719e: mov rcx, rax
    rcx = v18432;

    // 0x180bb71a5: mov r12, rax
    r12 = v18432;

    // 0x180bb7250: mov rsi, r10
    rsi = v18088;

    // 0x180bb7257: mov r9, qword ptr [rbp - 0x148]
    r9 = v13435;

    // 0x180bb728a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v18120;

    // 0x180bb7291: mov rax, qword ptr [rbp - 0x20]
    rax = v13275;

    // 0x180bb72dd: mov r8, qword ptr [rbp - 0x68]
    r8 = v13500;

    // 0x180bb7309: mov rdx, qword ptr [rbp - 0x128]
    rdx = v13656;

    // 0x180bb738d: mov r10, r15
    r10 = v19145;

    // 0x180bb7390: xor r10, rax
    r10 = v19152;

    // 0x180bb7397: mov rcx, r10
    rcx = v19163;

    // 0x180bb739e: mov r11, r10
    r11 = v19163;

    // 0x180bb73b2: mov r9, r15
    r9 = v19145;

    // 0x180bb73b5: xor r9, rax
    r9 = v19192;

    // 0x180bb73bc: mov rcx, r9
    rcx = v19203;

    // 0x180bb73c3: mov r12, r9
    r12 = v19203;

    // 0x180bb73d7: mov r8, r15
    r8 = v19145;

    // 0x180bb73da: xor r8, r13
    r8 = v19232;

    // 0x180bb73e1: mov rcx, r8
    rcx = v19243;

    // 0x180bb73e8: mov rdx, r8
    rdx = v19243;

    // 0x180bb73fc: xor r15, r14
    r15 = v19272;

    // 0x180bb7403: mov rcx, r15
    rcx = v19281;

    // 0x180bb740a: mov rsi, r15
    rsi = v19281;

    // 0x180bb741c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12533;

    // 0x180bb74ae: mov r8, rbx
    r8 = v19344;

    // 0x180bb74c3: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v17745;

    // 0x180bb74dd: mov r10, rsi
    r10 = v19537;

    // 0x180bb74f7: mov r9, r8
    r9 = v19511;

    // 0x180bb757b: mov rax, qword ptr [rbp - 0x68]
    rax = v18919;

    // 0x180bb758d: mov rdi, rax
    rdi = v19834;

    // 0x180bb75c2: mov rdx, r8
    rdx = v19918;

    // 0x180bb75c5: xor rdx, rax
    rdx = v19925;

    // 0x180bb75cc: mov rcx, rdx
    rcx = v19936;

    // 0x180bb75d3: mov r10, rdx
    r10 = v19936;

    // 0x180bb75e7: mov r12, r8
    r12 = v19918;

    // 0x180bb75ea: xor r12, r13
    r12 = v19965;

    // 0x180bb75f1: mov rcx, r12
    rcx = v19976;

    // 0x180bb75f8: mov r11, r12
    r11 = v19976;

    // 0x180bb760c: mov r9, r8
    r9 = v19918;

    // 0x180bb760f: xor r9, r15
    r9 = v20005;

    // 0x180bb7616: mov rcx, r9
    rcx = v20016;

    // 0x180bb761d: mov r14, r9
    r14 = v20016;

    // 0x180bb7631: xor r8, rdi
    r8 = v20045;

    // 0x180bb7638: mov rcx, r8
    rcx = v20054;

    // 0x180bb763f: mov rax, r8
    rax = v20054;

    // 0x180bb76bb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18763;

    // 0x180bb76d1: mov rax, rcx
    rax = v20256;

    // 0x180bb76e0: mov r8, qword ptr [rbp - 0x90]
    r8 = v12121;

    // 0x180bb76e7: mov r9, r8
    r9 = v20279;

    // 0x180bb76ee: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v15003;

    // 0x180bb774f: mov rsi, r8
    rsi = v20279;

    // 0x180bb7756: mov r9, qword ptr [rbp - 0x118]
    r9 = v15302;

    // 0x180bb77a0: mov rsi, r9
    rsi = v20533;

    // 0x180bb77bf: mov rdx, r10
    rdx = v20561;

    // 0x180bb77c2: xor rdx, rax
    rdx = v20568;

    // 0x180bb77c9: mov rcx, rdx
    rcx = v20579;

    // 0x180bb77d0: mov r8, rdx
    r8 = v20579;

    // 0x180bb77e4: mov rbx, r10
    rbx = v20561;

    // 0x180bb77e7: xor rbx, rax
    rbx = v20608;

    // 0x180bb77ee: mov rcx, rbx
    rcx = v20619;

    // 0x180bb77f5: mov r14, rbx
    r14 = v20619;

    // 0x180bb7809: mov r15, r10
    r15 = v20561;

    // 0x180bb780c: xor r15, rdi
    r15 = v20648;

    // 0x180bb7813: mov rcx, r15
    rcx = v20659;

    // 0x180bb781a: mov r12, r15
    r12 = v20659;

    // 0x180bb782e: xor r10, r11
    r10 = v20688;

    // 0x180bb7835: mov rcx, r10
    rcx = v20697;

    // 0x180bb783c: mov r13, r10
    r13 = v20697;

    // 0x180bb784e: mov r9, qword ptr [rbp - 0x48]
    r9 = v19326;

    // 0x180bb7924: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12121;

    // 0x180bb792b: mov rax, rdi
    rax = v21035;

    // 0x180bb7932: mov r9, qword ptr [rbp - 0x140]
    r9 = v15975;

    // 0x180bb7969: mov rsi, rdi
    rsi = v21035;

    // 0x180bb796c: mov r11, rdi
    r11 = v21035;

    // 0x180bb7973: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v16037;

    // 0x180bb7993: mov rdx, rcx
    rdx = v21177;

    // 0x180bb799d: mov rcx, r11
    rcx = v21116;

    // 0x180bb79a4: mov rdi, qword ptr [rbp - 0x170]
    rdi = v16218;

    // 0x180bb7a26: mov r10, r9
    r10 = v21387;

    // 0x180bb7a29: xor r10, rax
    r10 = v21394;

    // 0x180bb7a30: mov rcx, r10
    rcx = v21405;

    // 0x180bb7a37: mov r8, r10
    r8 = v21405;

    // 0x180bb7a4b: mov rdi, r9
    rdi = v21387;

    // 0x180bb7a4e: xor rdi, rax
    rdi = v21434;

    // 0x180bb7a55: mov rcx, rdi
    rcx = v21445;

    // 0x180bb7a5c: mov r12, rdi
    r12 = v21445;

    // 0x180bb7a70: mov rdx, r9
    rdx = v21387;

    // 0x180bb7a73: xor rdx, r13
    rdx = v21474;

    // 0x180bb7a7a: mov rcx, rdx
    rcx = v21485;

    // 0x180bb7a81: mov r11, rdx
    r11 = v21485;

    // 0x180bb7a95: xor r9, rax
    r9 = v21514;

    // 0x180bb7a9c: mov rcx, r9
    rcx = v21523;

    // 0x180bb7aa3: mov r15, r9
    r15 = v21523;

    // 0x180bb7ab5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v19326;

    // 0x180bb7b44: mov rdx, rbx
    rdx = v21568;

    // 0x180bb7b5f: mov r9, rdx
    r9 = v21737;

    // 0x180bb7b65: mov r12, qword ptr [rbp - 0x90]
    r12 = v12121;

    // 0x180bb7b6c: mov rax, r12
    rax = v21780;

    // 0x180bb7b73: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15097;

    // 0x180bb7bc3: mov rdi, rax
    rdi = v21884;

    // 0x180bb7bea: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v17745;

    // 0x180bb7c37: mov rsi, r12
    rsi = v21780;

    // 0x180bb7cb0: mov r9, r8
    r9 = v22257;

    // 0x180bb7cb3: xor r9, rax
    r9 = v22264;

    // 0x180bb7cba: mov rcx, r9
    rcx = v22275;

    // 0x180bb7cc1: mov rbx, r9
    rbx = v22275;

    // 0x180bb7cd5: mov rdi, r8
    rdi = v22257;

    // 0x180bb7cd8: xor rdi, r13
    rdi = v22304;

    // 0x180bb7cdf: mov rcx, rdi
    rcx = v22315;

    // 0x180bb7ce6: mov r14, rdi
    r14 = v22315;

    // 0x180bb7cfa: mov rsi, r8
    rsi = v22257;

    // 0x180bb7cfd: xor rsi, r15
    rsi = v22344;

    // 0x180bb7d04: mov rcx, rsi
    rcx = v22355;

    // 0x180bb7d0b: mov rdx, rsi
    rdx = v22355;

    // 0x180bb7d1f: xor r8, r11
    r8 = v22384;

    // 0x180bb7d26: mov rcx, r8
    rcx = v22393;

    // 0x180bb7d2d: mov rax, r8
    rax = v22393;

    // 0x180bb7dbe: mov rdx, qword ptr [rbp - 0x228]
    rdx = v21016;

    // 0x180bb7dd6: mov rax, rdx
    rax = v22635;

    // 0x180bb7de5: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v15154;

    // 0x180bb7e48: mov r8, qword ptr [rbp - 0x238]
    r8 = v20948;

    // 0x180bb7e7f: mov rcx, qword ptr [rbp - 0x240]
    rcx = v20368;

    // 0x180bb7e86: mov rdi, qword ptr [rbp - 0x170]
    rdi = v21820;

    // 0x180bb7eb2: mov rax, qword ptr [rbp - 0x200]
    rax = v12108;

    // 0x180bb7eee: mov r10, qword ptr [rbp - 0x38]
    r10 = v21856;

    // 0x180bb7f2e: mov r14d, eax
    r14 = 0x0;

    // 0x180bb7f8e: mov r10d, esi
    r10 = 0x242;

    // 0x180bb7f9a: mov rcx, qword ptr [rbp - 0x200]
    rcx = v12108;

    // 0x180bb7fa1: mov rsi, rcx
    rsi = v23271;

    // 0x180bb7fab: mov rsi, rcx
    rsi = v23271;

    // 0x180bb7fcd: or r11b, r9b
    r11 = 0x0;

    // 0x180bb7fda: neg r13d
    r13 = 0x0;

    // 0x180bb7fe4: sete bl
    rbx = 0x201;

    // 0x180bb7ff9: mov rcx, qword ptr [rbp - 0x308]
    rcx = v11169;

    // 0x180bb8000: mov r8, qword ptr [rbp - 0x208]
    r8 = v11019;

    // 0x180bb8007: add rcx, r8
    rcx = t659;

    // 0x180bb800a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11332;

    // 0x180bb8022: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v12210;

    // 0x180bb8029: add rcx, rsi
    rcx = t660;

    // 0x180bb802c: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v12258;

    // 0x180bb8033: mov ecx, dword ptr [rsi + rcx]
    rcx = 0x96;

    // 0x180bb803d: add r15b, al
    r15 = 0x0;

    // 0x180bb8046: shl eax, 0x1c
    rax = 0x90000000;

    // 0x180bb8050: or r12d, eax
    r12 = 0x90909090;

    // 0x180bb8057: movabs rdx, 0x46aad6368d34aacf
    rdx = 0x46aad6368d34aacf;

    // 0x180bb8061: mov rdi, r8
    rdi = v23422;

    // 0x180bb8064: mov r9, r8
    r9 = v23422;

    // 0x1803fad38: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x1803fad3d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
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
    *(uint8_t*)0x7fff001fee7f = t668;
    *(uint8_t*)0x7fff001fee7e = t669;
    *(uint8_t*)0x7fff001fee7d = t670;
    *(uint8_t*)0x7fff001fee7c = t671;
    *(uint8_t*)0x7fff001fee7b = t672;
    *(uint8_t*)0x7fff001fee7a = t673;
    *(uint8_t*)0x7fff001fee79 = t674;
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
    *(uint8_t*)0x7fff001fee27 = t675;
    *(uint8_t*)0x7fff001fee26 = t676;
    *(uint8_t*)0x7fff001fee25 = t677;
    *(uint8_t*)0x7fff001fee24 = t678;
    *(uint8_t*)0x7fff001fee23 = t679;
    *(uint8_t*)0x7fff001fee22 = t680;
    *(uint8_t*)0x7fff001fee21 = t681;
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
    *(uint8_t*)0x7fff001feebf = t682;
    *(uint8_t*)0x7fff001feebe = t683;
    *(uint8_t*)0x7fff001feebd = t684;
    *(uint8_t*)0x7fff001feebc = t685;
    *(uint8_t*)0x7fff001feebb = t686;
    *(uint8_t*)0x7fff001feeba = t687;
    *(uint8_t*)0x7fff001feeb9 = t688;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t689;
    *(uint8_t*)0x7fff001feec6 = t690;
    *(uint8_t*)0x7fff001feec5 = t691;
    *(uint8_t*)0x7fff001feec4 = t692;
    *(uint8_t*)0x7fff001feec3 = t693;
    *(uint8_t*)0x7fff001feec2 = t694;
    *(uint8_t*)0x7fff001feec1 = t695;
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
    *(uint8_t*)0x7fff001feee7 = t696;
    *(uint8_t*)0x7fff001feee6 = t697;
    *(uint8_t*)0x7fff001feee5 = t698;
    *(uint8_t*)0x7fff001feee4 = t699;
    *(uint8_t*)0x7fff001feee3 = t700;
    *(uint8_t*)0x7fff001feee2 = t701;
    *(uint8_t*)0x7fff001feee1 = t702;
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
    *(uint8_t*)0x7fff001feeff = t703;
    *(uint8_t*)0x7fff001feefe = t704;
    *(uint8_t*)0x7fff001feefd = t705;
    *(uint8_t*)0x7fff001feefc = t706;
    *(uint8_t*)0x7fff001feefb = t707;
    *(uint8_t*)0x7fff001feefa = t708;
    *(uint8_t*)0x7fff001feef9 = t709;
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
    *(uint8_t*)0x7fff001fef0f = t710;
    *(uint8_t*)0x7fff001fef0e = t711;
    *(uint8_t*)0x7fff001fef0d = t712;
    *(uint8_t*)0x7fff001fef0c = t713;
    *(uint8_t*)0x7fff001fef0b = t714;
    *(uint8_t*)0x7fff001fef0a = t715;
    *(uint8_t*)0x7fff001fef09 = t716;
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
    *(uint8_t*)0x7fff001fef37 = t717;
    *(uint8_t*)0x7fff001fef36 = t718;
    *(uint8_t*)0x7fff001fef35 = t719;
    *(uint8_t*)0x7fff001fef34 = t720;
    *(uint8_t*)0x7fff001fef33 = t721;
    *(uint8_t*)0x7fff001fef32 = t722;
    *(uint8_t*)0x7fff001fef31 = t723;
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
    *(uint8_t*)0x7fff001fef67 = t724;
    *(uint8_t*)0x7fff001fef66 = t725;
    *(uint8_t*)0x7fff001fef65 = t726;
    *(uint8_t*)0x7fff001fef64 = t727;
    *(uint8_t*)0x7fff001fef63 = t728;
    *(uint8_t*)0x7fff001fef62 = t729;
    *(uint8_t*)0x7fff001fef61 = t730;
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
    *(uint8_t*)0x7fff001fef7f = t731;
    *(uint8_t*)0x7fff001fef7e = t732;
    *(uint8_t*)0x7fff001fef7d = t733;
    *(uint8_t*)0x7fff001fef7c = t734;
    *(uint8_t*)0x7fff001fef7b = t735;
    *(uint8_t*)0x7fff001fef7a = t736;
    *(uint8_t*)0x7fff001fef79 = t737;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t738;
    *(uint8_t*)0x7fff001fefbe = t739;
    *(uint8_t*)0x7fff001fefbd = t740;
    *(uint8_t*)0x7fff001fefbc = t741;
    *(uint8_t*)0x7fff001fefbb = t742;
    *(uint8_t*)0x7fff001fefba = t743;
    *(uint8_t*)0x7fff001fefb9 = t744;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803fad47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18139b063: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18139b07d: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x18147754d: push rbp
    *(uint8_t*)0x7fff001fee37 = t738;
    *(uint8_t*)0x7fff001fee36 = t739;
    *(uint8_t*)0x7fff001fee35 = t740;
    *(uint8_t*)0x7fff001fee34 = t741;
    *(uint8_t*)0x7fff001fee33 = t742;
    *(uint8_t*)0x7fff001fee32 = t743;
    *(uint8_t*)0x7fff001fee31 = t744;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18147755c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3b = 0xf;
    *(uint8_t*)0x7fff001fed3a = 0xab;
    *(uint8_t*)0x7fff001fed39 = 0x3a;
    *(uint64_t*)0x7fff001fed38 = v2796;

    // 0x181477589: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc11b19a314d7841e;

    // 0x1814775a7: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v2834;

    // 0x1814775c7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t745;
    *(uint8_t*)0x7fff001fedb6 = t746;
    *(uint8_t*)0x7fff001fedb5 = t747;
    *(uint8_t*)0x7fff001fedb4 = t748;
    *(uint8_t*)0x7fff001fedb3 = t749;
    *(uint8_t*)0x7fff001fedb2 = t750;
    *(uint8_t*)0x7fff001fedb1 = t751;
    *(uint64_t*)0x7fff001fedb0 = v2877;

    // 0x1814775d8: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v2898;

    // 0x1814775ef: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v2918;

    // 0x1814775fb: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t752;
    *(uint8_t*)0x7fff001fedce = t753;
    *(uint8_t*)0x7fff001fedcd = t754;
    *(uint8_t*)0x7fff001fedcc = t755;
    *(uint8_t*)0x7fff001fedcb = t756;
    *(uint8_t*)0x7fff001fedca = t757;
    *(uint8_t*)0x7fff001fedc9 = t758;
    *(uint64_t*)0x7fff001fedc8 = v2939;

    // 0x181477607: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t759;
    *(uint8_t*)0x7fff001fedbe = t760;
    *(uint8_t*)0x7fff001fedbd = t761;
    *(uint8_t*)0x7fff001fedbc = t762;
    *(uint8_t*)0x7fff001fedbb = t763;
    *(uint8_t*)0x7fff001fedba = t764;
    *(uint8_t*)0x7fff001fedb9 = t765;
    *(uint64_t*)0x7fff001fedb8 = v2952;

    // 0x181477613: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t766;
    *(uint8_t*)0x7fff001fece6 = t767;
    *(uint8_t*)0x7fff001fece5 = t768;
    *(uint8_t*)0x7fff001fece4 = t769;
    *(uint8_t*)0x7fff001fece3 = t770;
    *(uint8_t*)0x7fff001fece2 = t771;
    *(uint8_t*)0x7fff001fece1 = t772;
    *(uint64_t*)0x7fff001fece0 = v2965;

    // 0x18147762a: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v2980;

    // 0x181477639: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v2993;

    // 0x181477648: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3006;

    // 0x181477657: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t773;
    *(uint8_t*)0x7fff001fecbe = t774;
    *(uint8_t*)0x7fff001fecbd = t775;
    *(uint8_t*)0x7fff001fecbc = t776;
    *(uint8_t*)0x7fff001fecbb = t777;
    *(uint8_t*)0x7fff001fecba = t778;
    *(uint8_t*)0x7fff001fecb9 = t779;
    *(uint64_t*)0x7fff001fecb8 = v3019;

    // 0x181477666: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v3032;

    // 0x181477675: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v3045;

    // 0x181477680: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v3058;

    // 0x181477687: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2926;

    // 0x1814776b8: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v2871;

    // 0x181477713: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6672cefe9ae731a8;

    // 0x181477762: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t780;
    *(uint8_t*)0x7fff001fee1e = t781;
    *(uint8_t*)0x7fff001fee1d = t782;
    *(uint8_t*)0x7fff001fee1c = t783;
    *(uint8_t*)0x7fff001fee1b = t784;
    *(uint8_t*)0x7fff001fee1a = t785;
    *(uint8_t*)0x7fff001fee19 = t786;
    *(uint64_t*)0x7fff001fee18 = v3281;

    // 0x18147776f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3224;

    // 0x18147777c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3335;

    // 0x181477787: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3348;

    // 0x1814777a1: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v3376;

    // 0x1814777aa: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2815;

    // 0x1814777cd: mov edx, eax
    *(bytes<0>*)<sym> = t787;

    // 0x1814777cf: and edx, r15d
    *(bytes<0>*)<sym> = t788;

    // 0x1814777d2: mov r8d, eax
    *(bytes<0>*)<sym> = t787;

    // 0x1814777d8: shr r8d, 0x1e
    *(bytes<0>*)<sym> = t789;

    // 0x1814777dc: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t790;
    *(uint8_t*)0x7fff001fedf6 = t791;
    *(uint8_t*)0x7fff001fedf5 = t792;
    *(uint8_t*)0x7fff001fedf4 = t793;
    *(uint8_t*)0x7fff001fedf3 = t794;
    *(uint8_t*)0x7fff001fedf2 = t795;
    *(uint8_t*)0x7fff001fedf1 = t796;
    *(uint64_t*)0x7fff001fedf0 = v3451;

    // 0x1814777e0: lea esi, [r8 + 6]
    *(bytes<0>*)<sym> = t797;

    // 0x1814777e4: cmp sil, 0x1f
    *(bytes<0>*)<sym> = t798;

    // 0x1814777eb: add r8d, 7
    *(bytes<0>*)<sym> = t799;

    // 0x1814777ef: cmp sil, r8b
    *(bytes<0>*)<sym> = t800;

    // 0x1814777fb: mov esi, r11d
    *(bytes<0>*)<sym> = t801;

    // 0x1814777fe: shr esi, cl
    *(bytes<0>*)<sym> = t802;

    // 0x181477808: and r10d, r11d
    *(bytes<0>*)<sym> = t803;

    // 0x181477815: lea ecx, [rax + r10*2]
    *(bytes<0>*)<sym> = t804;

    // 0x18147781f: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t805;
    *(uint8_t*)0x7fff001fedc6 = t806;
    *(uint8_t*)0x7fff001fedc5 = t807;
    *(uint8_t*)0x7fff001fedc4 = t808;
    *(uint8_t*)0x7fff001fedc3 = t809;
    *(uint8_t*)0x7fff001fedc2 = t810;
    *(uint8_t*)0x7fff001fedc1 = t811;
    *(uint64_t*)0x7fff001fedc0 = v3448;

    // 0x181477823: lea r10d, [rsi + r11]
    *(bytes<0>*)<sym> = t812;

    // 0x18147782a: sub r10d, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x18147782d: and r11d, r15d
    *(bytes<0>*)<sym> = t814;

    // 0x181477830: mov ecx, eax
    *(bytes<0>*)<sym> = t815;

    // 0x181477832: shr ecx, 0x14
    *(bytes<0>*)<sym> = t816;

    // 0x181477838: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = t817;
    *(uint8_t*)0x7fff001fee0a = t818;
    *(uint8_t*)0x7fff001fee09 = t819;
    *(uint32_t*)0x7fff001fee08 = v3605;

    // 0x18147783d: shr ecx, 0x14
    *(bytes<0>*)<sym> = t820;

    // 0x181477840: mov r13d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x181477843: shr r13d, 0x13
    *(bytes<0>*)<sym> = t821;

    // 0x181477847: mov dword ptr [rbp - 0x10], r13d
    *(uint8_t*)0x7fff001fee23 = t822;
    *(uint8_t*)0x7fff001fee22 = t823;
    *(uint8_t*)0x7fff001fee21 = t824;
    *(uint32_t*)0x7fff001fee20 = v3635;

    // 0x18147784b: shr esi, 0x13
    *(bytes<0>*)<sym> = t825;

    // 0x18147784e: and esi, r13d
    *(bytes<0>*)<sym> = t826;

    // 0x181477851: and r10d, r15d
    *(bytes<0>*)<sym> = t827;

    // 0x181477854: cmp r11d, r10d
    *(bytes<0>*)<sym> = t828;

    // 0x18147785b: cmp r11d, edx
    *(bytes<0>*)<sym> = t829;

    // 0x181477862: sub ecx, esi
    *(bytes<0>*)<sym> = t830;

    // 0x181477866: shl edx, 0x14
    *(bytes<0>*)<sym> = t831;

    // 0x181477869: or edx, r10d
    *(bytes<0>*)<sym> = t832;

    // 0x181477873: and edx, eax
    *(bytes<0>*)<sym> = t833;

    // 0x181477875: shr ecx, 6
    *(bytes<0>*)<sym> = t834;

    // 0x181477878: and ecx, 0x3f
    *(bytes<0>*)<sym> = t835;

    // 0x18147787b: imul ecx, ecx, 0x1f61
    *(bytes<0>*)<sym> = t836;

    // 0x181477881: imul r10d, edx, 0x1fe0
    *(bytes<0>*)<sym> = t837;

    // 0x181477888: add r10d, ecx
    *(bytes<0>*)<sym> = t838;

    // 0x181477890: and esi, eax
    *(bytes<0>*)<sym> = t839;

    // 0x181477892: shr esi, 0xd
    *(bytes<0>*)<sym> = t840;

    // 0x181477895: imul ecx, esi, 0x160
    *(bytes<0>*)<sym> = t841;

    // 0x18147789b: add r10d, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x18147789e: imul esi, esi, 0x1f61
    *(bytes<0>*)<sym> = t843;

    // 0x1814778a7: shr esi, 0xd
    *(bytes<0>*)<sym> = t844;

    // 0x1814778aa: add esi, r10d
    *(bytes<0>*)<sym> = t845;

    // 0x1814778ad: imul ecx, edx, 0x160
    *(bytes<0>*)<sym> = t846;

    // 0x1814778b6: shr ecx, 0xd
    *(bytes<0>*)<sym> = t847;

    // 0x1814778b9: add ecx, esi
    *(bytes<0>*)<sym> = t848;

    // 0x1814778bb: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1814778c2: imul r12d, edx, 0x1f61
    *(bytes<0>*)<sym> = t849;

    // 0x1814778c9: shl r11d, 0xd
    *(bytes<0>*)<sym> = t850;

    // 0x1814778cd: add r11d, r12d
    *(bytes<0>*)<sym> = t851;

    // 0x1814778d0: shl r10d, 0xd
    *(bytes<0>*)<sym> = t852;

    // 0x1814778d4: lea eax, [r11 + r10]
    *(bytes<0>*)<sym> = t853;

    // 0x1814778d8: lea r14d, [r10 + r11]
    *(bytes<0>*)<sym> = t854;

    // 0x1814778dc: add r14d, 0xaba71
    *(bytes<0>*)<sym> = t855;

    // 0x1814778eb: and r10d, edx
    *(bytes<0>*)<sym> = t856;

    // 0x1814778f1: and r13d, edx
    *(bytes<0>*)<sym> = t857;

    // 0x1814778f4: and eax, r15d
    *(bytes<0>*)<sym> = t858;

    // 0x1814778fa: and edx, r15d
    *(bytes<0>*)<sym> = t859;

    // 0x181477900: shr r15d, 0xc
    *(bytes<0>*)<sym> = t860;

    // 0x181477907: shr esi, 0x14
    *(bytes<0>*)<sym> = t861;

    // 0x18147790d: cmp r12d, r10d
    *(bytes<0>*)<sym> = t862;

    // 0x181477914: cmp r13d, r10d
    *(bytes<0>*)<sym> = t863;

    // 0x181477917: adc r11d, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x18147791a: shl r11d, 6
    *(bytes<0>*)<sym> = t865;

    // 0x18147791e: cmp edx, eax
    *(bytes<0>*)<sym> = t866;

    // 0x18147792d: add r12d, esi
    *(bytes<0>*)<sym> = t867;

    // 0x181477930: add r12d, r10d
    *(bytes<0>*)<sym> = t868;

    // 0x181477936: shl ecx, 8
    *(bytes<0>*)<sym> = t869;

    // 0x181477939: or ecx, r15d
    *(bytes<0>*)<sym> = t870;

    // 0x18147793c: shr r12d, 0xb
    *(bytes<0>*)<sym> = t871;

    // 0x181477940: shr edx, 0x13
    *(bytes<0>*)<sym> = t872;

    // 0x181477943: and edx, r12d
    *(bytes<0>*)<sym> = t873;

    // 0x181477948: and eax, r14d
    *(bytes<0>*)<sym> = t874;

    // 0x18147794e: add ecx, r14d
    *(bytes<0>*)<sym> = t875;

    // 0x181477951: lea eax, [rdi + rax*2]
    *(bytes<0>*)<sym> = t876;

    // 0x181477957: sub ecx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x18147795f: and r15d, r12d
    *(bytes<0>*)<sym> = t878;

    // 0x181477962: and r14d, r12d
    *(bytes<0>*)<sym> = t879;

    // 0x181477967: and eax, r12d
    *(bytes<0>*)<sym> = t880;

    // 0x18147796a: cmp r14d, eax
    *(bytes<0>*)<sym> = t881;

    // 0x181477971: cmp r14d, r15d
    *(bytes<0>*)<sym> = t882;

    // 0x181477978: sub esi, edx
    *(bytes<0>*)<sym> = t883;

    // 0x18147797c: shl edx, 5
    *(bytes<0>*)<sym> = t884;

    // 0x18147797f: add edx, esi
    *(bytes<0>*)<sym> = t885;

    // 0x181477981: shr eax, 0x13
    *(bytes<0>*)<sym> = t886;

    // 0x181477984: lea eax, [rax + rsi*2]
    *(bytes<0>*)<sym> = t887;

    // 0x181477987: add eax, 0x6f8
    *(bytes<0>*)<sym> = t888;

    // 0x18147798e: shl esi, 6
    *(bytes<0>*)<sym> = t889;

    // 0x181477991: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3565;

    // 0x181477997: and eax, esi
    *(bytes<0>*)<sym> = t890;

    // 0x181477999: sub edx, eax
    *(bytes<0>*)<sym> = t891;

    // 0x18147799d: add eax, r10d
    *(bytes<0>*)<sym> = t892;

    // 0x1814779a0: shr eax, 7
    *(bytes<0>*)<sym> = t893;

    // 0x1814779a3: and eax, 0x1f
    *(bytes<0>*)<sym> = t894;

    // 0x1814779a8: and esi, ecx
    *(bytes<0>*)<sym> = t895;

    // 0x1814779aa: lea esi, [rdi + rsi*2]
    *(bytes<0>*)<sym> = t896;

    // 0x1814779ad: add ecx, eax
    *(bytes<0>*)<sym> = t897;

    // 0x1814779b2: sub ecx, esi
    *(bytes<0>*)<sym> = t898;

    // 0x1814779b9: and r10d, esi
    *(bytes<0>*)<sym> = t899;

    // 0x1814779bc: cmp r10d, eax
    *(bytes<0>*)<sym> = t900;

    // 0x1814779c4: and ecx, esi
    *(bytes<0>*)<sym> = t901;

    // 0x1814779c6: cmp r10d, ecx
    *(bytes<0>*)<sym> = t902;

    // 0x1814779cd: mov esi, edx
    *(bytes<0>*)<sym> = t903;

    // 0x1814779cf: shl esi, 0x14
    *(bytes<0>*)<sym> = t904;

    // 0x1814779d2: or esi, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x1814779db: and esi, eax
    *(bytes<0>*)<sym> = t906;

    // 0x1814779dd: shr edx, 6
    *(bytes<0>*)<sym> = t907;

    // 0x1814779e0: and edx, 0x3f
    *(bytes<0>*)<sym> = t908;

    // 0x1814779e3: imul eax, edx, 0x94b
    *(bytes<0>*)<sym> = t909;

    // 0x1814779e9: lea edx, [rsi + rsi*8]
    *(bytes<0>*)<sym> = t910;

    // 0x1814779ec: lea edx, [rdx + rdx*2]
    *(bytes<0>*)<sym> = t911;

    // 0x1814779ef: add edx, esi
    *(bytes<0>*)<sym> = t912;

    // 0x1814779f1: add edx, eax
    *(bytes<0>*)<sym> = t913;

    // 0x1814779f8: and ecx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x1814779fa: shr ecx, 0xd
    *(bytes<0>*)<sym> = t915;

    // 0x1814779fd: imul eax, ecx, 0x121a
    *(bytes<0>*)<sym> = t916;

    // 0x181477a03: add edx, eax
    *(bytes<0>*)<sym> = t917;

    // 0x181477a05: imul eax, esi, 0x121a
    *(bytes<0>*)<sym> = t918;

    // 0x181477a0e: shr eax, 0xd
    *(bytes<0>*)<sym> = t919;

    // 0x181477a11: add eax, edx
    *(bytes<0>*)<sym> = t920;

    // 0x181477a13: imul ecx, ecx, 0x94b
    *(bytes<0>*)<sym> = t921;

    // 0x181477a1b: shr ecx, 0xd
    *(bytes<0>*)<sym> = t922;

    // 0x181477a1e: add ecx, eax
    *(bytes<0>*)<sym> = t923;

    // 0x181477a20: imul eax, esi, 0x94b
    *(bytes<0>*)<sym> = t924;

    // 0x181477a26: shl r10d, 0xd
    *(bytes<0>*)<sym> = t925;

    // 0x181477a2a: shl edx, 0xd
    *(bytes<0>*)<sym> = t926;

    // 0x181477a2d: add edx, eax
    *(bytes<0>*)<sym> = t927;

    // 0x181477a2f: lea r11d, [rdx + r10]
    *(bytes<0>*)<sym> = t928;

    // 0x181477a33: lea esi, [r10 + rdx]
    *(bytes<0>*)<sym> = t929;

    // 0x181477a37: add esi, 0xae328
    *(bytes<0>*)<sym> = t930;

    // 0x181477a3d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t931;
    *(uint8_t*)0x7fff001fedd6 = t932;
    *(uint8_t*)0x7fff001fedd5 = t933;
    *(uint8_t*)0x7fff001fedd4 = t934;
    *(uint8_t*)0x7fff001fedd3 = t935;
    *(uint8_t*)0x7fff001fedd2 = t936;
    *(uint8_t*)0x7fff001fedd1 = t937;
    *(uint64_t*)0x7fff001fedd0 = v4589;

    // 0x181477a46: and edx, edi
    *(bytes<0>*)<sym> = t938;

    // 0x181477a4b: and r10d, edi
    *(bytes<0>*)<sym> = t939;

    // 0x181477a53: and r11d, edi
    *(bytes<0>*)<sym> = t940;

    // 0x181477a56: and esi, edi
    *(bytes<0>*)<sym> = t941;

    // 0x181477a5b: shr r14d, 0x14
    *(bytes<0>*)<sym> = t942;

    // 0x181477a62: cmp eax, edx
    *(bytes<0>*)<sym> = t943;

    // 0x181477a68: cmp r10d, edx
    *(bytes<0>*)<sym> = t944;

    // 0x181477a6b: adc r15d, ecx
    *(bytes<0>*)<sym> = t945;

    // 0x181477a6e: shl r15d, 6
    *(bytes<0>*)<sym> = t946;

    // 0x181477a72: cmp esi, r11d
    *(bytes<0>*)<sym> = t947;

    // 0x181477a7a: lea eax, [r14 + r15]
    *(bytes<0>*)<sym> = t948;

    // 0x181477a7e: add eax, 0x961
    *(bytes<0>*)<sym> = t949;

    // 0x181477a83: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t950;
    *(uint8_t*)0x7fff001fedde = t951;
    *(uint8_t*)0x7fff001feddd = t952;
    *(uint8_t*)0x7fff001feddc = t953;
    *(uint8_t*)0x7fff001feddb = t954;
    *(uint8_t*)0x7fff001fedda = t955;
    *(uint8_t*)0x7fff001fedd9 = t956;
    *(uint64_t*)0x7fff001fedd8 = v4718;

    // 0x181477a87: shl eax, 0x14
    *(bytes<0>*)<sym> = t957;

    // 0x181477a8a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t958;
    *(uint8_t*)0x7fff001fede6 = t959;
    *(uint8_t*)0x7fff001fede5 = t960;
    *(uint8_t*)0x7fff001fede4 = t961;
    *(uint8_t*)0x7fff001fede3 = t962;
    *(uint8_t*)0x7fff001fede2 = t963;
    *(uint8_t*)0x7fff001fede1 = t964;
    *(uint64_t*)0x7fff001fede0 = v4738;

    // 0x181477a8e: lea edx, [rax + rsi]
    *(bytes<0>*)<sym> = t965;

    // 0x181477aa5: lea ecx, [rax + rax]
    *(bytes<0>*)<sym> = t966;

    // 0x181477ac3: cmp bl, byte ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t967;

    // 0x181477acc: cmp bl, cl
    *(bytes<0>*)<sym> = t968;

    // 0x181477ad5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t969;
    *(uint8_t*)0x7fff001fed16 = t970;
    *(uint8_t*)0x7fff001fed15 = t971;
    *(uint8_t*)0x7fff001fed14 = t972;
    *(uint8_t*)0x7fff001fed13 = t973;
    *(uint8_t*)0x7fff001fed12 = t974;
    *(uint8_t*)0x7fff001fed11 = t975;
    *(uint64_t*)0x7fff001fed10 = v4884;

    // 0x181477c06: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa71181a96b89122;

    // 0x181477c34: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5290;

    // 0x181477c85: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5380;

    // 0x181477ca7: cmp rbx, rcx
    *(bytes<0>*)<sym> = t976;

    // 0x181477cae: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t977;
    *(uint8_t*)0x7fff001fee2c = t977;

    // 0x181477ceb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t978;

    // 0x181477d2f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t979;

    // 0x181477d36: mov byte ptr [rbp - 5], r12b
    *(uint8_t*)0x7fff001fee2b = t980;
    *(uint8_t*)0x7fff001fee2b = t980;

    // 0x181477d69: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t981;
    *(uint8_t*)0x7fff001fed0e = t982;
    *(uint8_t*)0x7fff001fed0d = t983;
    *(uint8_t*)0x7fff001fed0c = t984;
    *(uint8_t*)0x7fff001fed0b = t985;
    *(uint8_t*)0x7fff001fed0a = t986;
    *(uint8_t*)0x7fff001fed09 = t987;
    *(uint64_t*)0x7fff001fed08 = v5634;

    // 0x181477d86: mov ecx, r15d
    *(bytes<0>*)<sym> = t988;

    // 0x181477d8f: movzx ecx, cl
    *(bytes<0>*)<sym> = t989;
    *(bytes<0>*)<sym> = t990;

    // 0x181477d94: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5701;

    // 0x181477e14: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5854;

    // 0x181477e2c: cmp r10, rcx
    *(bytes<0>*)<sym> = t991;

    // 0x181477e2f: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t992;
    *(uint8_t*)0x7fff001fee2d = t992;

    // 0x181477e6c: cmp r14, rcx
    *(bytes<0>*)<sym> = t993;

    // 0x181477e6f: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t994;
    *(uint8_t*)0x7fff001fee2e = t994;

    // 0x181477eac: cmp r14, rcx
    *(bytes<0>*)<sym> = t995;

    // 0x181477eaf: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t996;
    *(uint8_t*)0x7fff001fee2f = t996;

    // 0x181477f18: cmp r13, rcx
    *(bytes<0>*)<sym> = t997;

    // 0x181477f1f: mov byte ptr [rbp - 9], r15b
    *(uint8_t*)0x7fff001fee27 = t998;
    *(uint8_t*)0x7fff001fee27 = t998;

    // 0x181477f52: cmp r14, rcx
    *(bytes<0>*)<sym> = t999;

    // 0x181477f59: mov byte ptr [rbp - 0xa], r14b
    *(uint8_t*)0x7fff001fee26 = t1000;
    *(uint8_t*)0x7fff001fee26 = t1000;

    // 0x181477f96: cmp r10, rcx
    *(bytes<0>*)<sym> = t1001;

    // 0x181477f9d: mov byte ptr [rbp - 7], r10b
    *(uint8_t*)0x7fff001fee29 = t1002;
    *(uint8_t*)0x7fff001fee29 = t1002;

    // 0x181477fd4: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t1003;
    *(uint8_t*)0x7fff001fed1e = t1004;
    *(uint8_t*)0x7fff001fed1d = t1005;
    *(uint8_t*)0x7fff001fed1c = t1006;
    *(uint8_t*)0x7fff001fed1b = t1007;
    *(uint8_t*)0x7fff001fed1a = t1008;
    *(uint8_t*)0x7fff001fed19 = t1009;
    *(uint64_t*)0x7fff001fed18 = v6365;

    // 0x181478007: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = t1010;
    *(uint8_t*)0x7fff001fee2a = t1010;

    // 0x181478019: movzx eax, cl
    *(bytes<0>*)<sym> = t1011;
    *(bytes<0>*)<sym> = t1012;

    // 0x181478036: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v6508;

    // 0x181478085: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v6496;

    // 0x18147808f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t1013;
    *(uint8_t*)0x7fff001fedce = t1014;
    *(uint8_t*)0x7fff001fedcd = t1015;
    *(uint8_t*)0x7fff001fedcc = t1016;
    *(uint8_t*)0x7fff001fedcb = t1017;
    *(uint8_t*)0x7fff001fedca = t1018;
    *(uint8_t*)0x7fff001fedc9 = t1019;
    *(uint64_t*)0x7fff001fedc8 = v6586;

    // 0x181478111: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6697;

    // 0x18147811b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6722;

    // 0x181478126: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v6744;

    // 0x181478136: add esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t1020;

    // 0x181478153: and ecx, eax
    *(bytes<0>*)<sym> = t1021;

    // 0x181478155: and esi, eax
    *(bytes<0>*)<sym> = t1021;

    // 0x18147815b: shr eax, 6
    *(bytes<0>*)<sym> = t1022;

    // 0x18147815e: and eax, 0x3f
    *(bytes<0>*)<sym> = t1023;

    // 0x181478161: cmp ecx, edi
    *(bytes<0>*)<sym> = v6809;

    // 0x181478163: adc eax, 0
    *(bytes<0>*)<sym> = t1024;

    // 0x181478166: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181478183: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1025;
    *(uint8_t*)0x7fff001fedd6 = t1026;
    *(uint8_t*)0x7fff001fedd5 = t1027;
    *(uint8_t*)0x7fff001fedd4 = t1028;
    *(uint8_t*)0x7fff001fedd3 = t1029;
    *(uint8_t*)0x7fff001fedd2 = t1030;
    *(uint8_t*)0x7fff001fedd1 = t1031;
    *(uint64_t*)0x7fff001fedd0 = v6894;

    // 0x1814781b3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1032;
    *(uint8_t*)0x7fff001fedbe = t1033;
    *(uint8_t*)0x7fff001fedbd = t1034;
    *(uint8_t*)0x7fff001fedbc = t1035;
    *(uint8_t*)0x7fff001fedbb = t1036;
    *(uint8_t*)0x7fff001fedba = t1037;
    *(uint8_t*)0x7fff001fedb9 = t1038;
    *(uint64_t*)0x7fff001fedb8 = v6948;

    // 0x18147820f: mov edx, r8d
    *(bytes<0>*)<sym> = t1039;

    // 0x181478212: xor edx, eax
    *(bytes<0>*)<sym> = t1040;

    // 0x18147824b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t1041;
    *(uint8_t*)0x7fff001fee1e = t1042;
    *(uint8_t*)0x7fff001fee1d = t1043;
    *(uint8_t*)0x7fff001fee1c = t1044;
    *(uint8_t*)0x7fff001fee1b = t1045;
    *(uint8_t*)0x7fff001fee1a = t1046;
    *(uint8_t*)0x7fff001fee19 = t1047;
    *(uint64_t*)0x7fff001fee18 = v7080;

    // 0x18147824f: mov edi, r8d
    *(bytes<0>*)<sym> = t1048;

    // 0x18147825a: mov ecx, r8d
    *(bytes<0>*)<sym> = t1048;

    // 0x181478269: mov r8d, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x18147826c: lea ebx, [rax + rdi]
    *(bytes<0>*)<sym> = t1050;

    // 0x181478279: xor eax, 0x95d8859c
    *(bytes<0>*)<sym> = t1051;

    // 0x18147827e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1052;
    *(uint8_t*)0x7fff001fed2e = t1053;
    *(uint8_t*)0x7fff001fed2d = t1054;
    *(uint8_t*)0x7fff001fed2c = t1055;
    *(uint8_t*)0x7fff001fed2b = t1056;
    *(uint8_t*)0x7fff001fed2a = t1057;
    *(uint8_t*)0x7fff001fed29 = t1058;
    *(uint64_t*)0x7fff001fed28 = v7208;

    // 0x181478285: lea esi, [rax + 0x6394aafc]
    *(bytes<0>*)<sym> = t1059;

    // 0x18147828b: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = t1060;
    *(uint8_t*)0x7fff001fede2 = t1061;
    *(uint8_t*)0x7fff001fede1 = t1062;
    *(uint32_t*)0x7fff001fede0 = v7226;

    // 0x181478293: and esi, eax
    *(bytes<0>*)<sym> = t1063;

    // 0x181478295: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = t1064;
    *(uint8_t*)0x7fff001fedda = t1065;
    *(uint8_t*)0x7fff001fedd9 = t1066;
    *(uint32_t*)0x7fff001fedd8 = v7238;

    // 0x181478298: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t1067;
    *(uint8_t*)0x7fff001fed36 = t1068;
    *(uint8_t*)0x7fff001fed35 = t1069;
    *(uint8_t*)0x7fff001fed34 = t1070;
    *(uint8_t*)0x7fff001fed33 = t1071;
    *(uint8_t*)0x7fff001fed32 = t1072;
    *(uint8_t*)0x7fff001fed31 = t1073;
    *(uint64_t*)0x7fff001fed30 = v7098;

    // 0x18147829f: mov esi, r9d
    *(bytes<0>*)<sym> = t1074;

    // 0x1814782a7: and esi, eax
    *(bytes<0>*)<sym> = t1075;

    // 0x1814782a9: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = t1076;
    *(uint8_t*)0x7fff001fed7e = t1077;
    *(uint8_t*)0x7fff001fed7d = t1078;
    *(uint8_t*)0x7fff001fed7c = t1079;
    *(uint32_t*)0x7fff001fed7c = v7269;

    // 0x1814782af: mov esi, r9d
    *(bytes<0>*)<sym> = t1074;

    // 0x1814782b8: and esi, r11d
    *(bytes<0>*)<sym> = t1080;

    // 0x1814782bb: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = t1081;
    *(uint8_t*)0x7fff001fed82 = t1082;
    *(uint8_t*)0x7fff001fed81 = t1083;
    *(uint32_t*)0x7fff001fed80 = v7289;

    // 0x1814782c1: xor edx, 0xfdd157fc
    *(bytes<0>*)<sym> = t1084;

    // 0x1814782c7: mov r9d, r15d
    *(bytes<0>*)<sym> = t1085;

    // 0x1814782ca: and r9d, eax
    *(bytes<0>*)<sym> = t1086;

    // 0x1814782cd: mov esi, r15d
    *(bytes<0>*)<sym> = t1085;

    // 0x1814782d0: and esi, r11d
    *(bytes<0>*)<sym> = t1087;

    // 0x1814782d3: mov r11d, edi
    *(bytes<0>*)<sym> = t1088;

    // 0x1814782da: mov r14d, ecx
    *(bytes<0>*)<sym> = t1089;

    // 0x1814782f0: cmp r8b, r14b
    *(bytes<0>*)<sym> = t1090;

    // 0x1814782f6: mov r8d, ecx
    *(bytes<0>*)<sym> = t1091;

    // 0x1814782fc: cmp r10b, r11b
    *(bytes<0>*)<sym> = t1092;

    // 0x181478305: cmp r10b, bl
    *(bytes<0>*)<sym> = t1093;

    // 0x181478310: mov r8d, r13d
    *(bytes<0>*)<sym> = t1094;

    // 0x181478313: shr r8d, cl
    *(bytes<0>*)<sym> = t1095;

    // 0x181478319: and edi, r13d
    *(bytes<0>*)<sym> = t1096;

    // 0x18147831c: lea ecx, [r8 + r13]
    *(bytes<0>*)<sym> = t1097;

    // 0x181478320: lea edi, [r12 + rdi*2]
    *(bytes<0>*)<sym> = t1098;

    // 0x181478326: sub ecx, edi
    *(bytes<0>*)<sym> = t1099;

    // 0x18147832e: shr r8d, 0x13
    *(bytes<0>*)<sym> = t1100;

    // 0x181478332: and r8d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1101;

    // 0x18147833b: and r10d, eax
    *(bytes<0>*)<sym> = t1102;

    // 0x18147833e: and ebx, eax
    *(bytes<0>*)<sym> = t1103;

    // 0x181478340: shr edi, 0x14
    *(bytes<0>*)<sym> = t1104;

    // 0x181478343: and ecx, eax
    *(bytes<0>*)<sym> = t1105;

    // 0x181478345: cmp ebx, ecx
    *(bytes<0>*)<sym> = t1106;

    // 0x18147834c: cmp ebx, r10d
    *(bytes<0>*)<sym> = t1107;

    // 0x181478353: sub edi, r8d
    *(bytes<0>*)<sym> = t1108;

    // 0x181478359: shl r8d, 0x14
    *(bytes<0>*)<sym> = t1109;

    // 0x18147835d: or r8d, ecx
    *(bytes<0>*)<sym> = t1110;

    // 0x181478368: and ecx, eax
    *(bytes<0>*)<sym> = t1111;

    // 0x18147836f: and r8d, eax
    *(bytes<0>*)<sym> = t1112;

    // 0x181478376: imul r15d, r8d
    *(bytes<0>*)<sym> = t1113;

    // 0x18147837a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t1114;
    *(uint8_t*)0x7fff001fee0e = t1115;
    *(uint8_t*)0x7fff001fee0d = t1116;
    *(uint8_t*)0x7fff001fee0c = t1117;
    *(uint8_t*)0x7fff001fee0b = t1118;
    *(uint8_t*)0x7fff001fee0a = t1119;
    *(uint8_t*)0x7fff001fee09 = t1120;
    *(uint64_t*)0x7fff001fee08 = v7642;

    // 0x181478384: imul r14d, esi
    *(bytes<0>*)<sym> = t1121;

    // 0x181478388: shr ecx, 0xd
    *(bytes<0>*)<sym> = t1122;

    // 0x18147838b: shr r9d, 0xd
    *(bytes<0>*)<sym> = t1123;

    // 0x18147838f: imul ebx, r9d
    *(bytes<0>*)<sym> = t1124;

    // 0x181478393: imul r9d, ecx
    *(bytes<0>*)<sym> = t1125;

    // 0x18147839a: imul r11d, esi
    *(bytes<0>*)<sym> = t1126;

    // 0x1814783a1: shl ecx, 0xd
    *(bytes<0>*)<sym> = t1127;

    // 0x1814783a7: shl r8d, 0xd
    *(bytes<0>*)<sym> = t1128;

    // 0x1814783ab: add r8d, r14d
    *(bytes<0>*)<sym> = t1129;

    // 0x1814783b1: add r8d, ecx
    *(bytes<0>*)<sym> = t1130;

    // 0x1814783b4: shr edi, 6
    *(bytes<0>*)<sym> = t1131;

    // 0x1814783b7: and edi, 0x3f
    *(bytes<0>*)<sym> = t1132;

    // 0x1814783ba: imul edi, esi
    *(bytes<0>*)<sym> = t1133;

    // 0x1814783c2: and r15d, eax
    *(bytes<0>*)<sym> = t1134;

    // 0x1814783c5: lea r12d, [rdx + 0x5d3ad025]
    *(bytes<0>*)<sym> = t1135;

    // 0x1814783cc: lea esi, [rdx + r8]
    *(bytes<0>*)<sym> = t1136;

    // 0x1814783d0: add esi, 0x5d3ad025
    *(bytes<0>*)<sym> = t1137;

    // 0x1814783dc: and r13d, eax
    *(bytes<0>*)<sym> = t1138;

    // 0x1814783e4: and edx, eax
    *(bytes<0>*)<sym> = t1139;

    // 0x1814783e9: and r10d, eax
    *(bytes<0>*)<sym> = t1140;

    // 0x1814783f0: mov ecx, eax
    *(bytes<0>*)<sym> = t1141;

    // 0x1814783f8: shr r12d, 0x14
    *(bytes<0>*)<sym> = t1142;

    // 0x1814783ff: shr r8d, 0x14
    *(bytes<0>*)<sym> = t1143;

    // 0x181478403: shr r11d, 0xd
    *(bytes<0>*)<sym> = t1144;

    // 0x181478407: shr ebx, 0xd
    *(bytes<0>*)<sym> = t1145;

    // 0x18147840c: cmp r14d, r15d
    *(bytes<0>*)<sym> = t1146;

    // 0x181478412: add edi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1147;

    // 0x181478415: add edi, r9d
    *(bytes<0>*)<sym> = t1148;

    // 0x181478418: add edi, r11d
    *(bytes<0>*)<sym> = t1149;

    // 0x18147841b: add edi, ebx
    *(bytes<0>*)<sym> = t1150;

    // 0x18147841d: cmp r13d, r15d
    *(bytes<0>*)<sym> = t1151;

    // 0x181478420: adc edi, eax
    *(bytes<0>*)<sym> = t1152;

    // 0x181478422: shl edi, 6
    *(bytes<0>*)<sym> = t1153;

    // 0x181478425: cmp r10d, edx
    *(bytes<0>*)<sym> = t1154;

    // 0x18147842c: add r8d, edi
    *(bytes<0>*)<sym> = t1155;

    // 0x181478432: shl edx, 0x14
    *(bytes<0>*)<sym> = t1156;

    // 0x181478435: or edx, r10d
    *(bytes<0>*)<sym> = t1157;

    // 0x181478438: shr edx, cl
    *(bytes<0>*)<sym> = t1158;

    // 0x18147843a: lea r9d, [rdx + rsi]
    *(bytes<0>*)<sym> = t1159;

    // 0x18147843e: and esi, edx
    *(bytes<0>*)<sym> = t1160;

    // 0x181478444: lea eax, [rbx + rsi*2]
    *(bytes<0>*)<sym> = t1161;

    // 0x181478447: mov dword ptr [rbp - 0x1c], r9d
    *(uint8_t*)0x7fff001fee17 = t1162;
    *(uint8_t*)0x7fff001fee16 = t1163;
    *(uint8_t*)0x7fff001fee15 = t1164;
    *(uint8_t*)0x7fff001fee14 = t1165;
    *(uint32_t*)0x7fff001fee14 = v8000;

    // 0x18147844b: sub r9d, eax
    *(bytes<0>*)<sym> = t1166;

    // 0x181478452: mov ecx, eax
    *(bytes<0>*)<sym> = t1167;

    // 0x181478460: shl r13d, cl
    *(bytes<0>*)<sym> = t1168;

    // 0x18147846b: and eax, ecx
    *(bytes<0>*)<sym> = t1169;

    // 0x18147846d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1170;
    *(uint8_t*)0x7fff001fee0e = t1171;
    *(uint8_t*)0x7fff001fee0d = t1172;
    *(uint8_t*)0x7fff001fee0c = t1173;
    *(uint8_t*)0x7fff001fee0b = t1174;
    *(uint8_t*)0x7fff001fee0a = t1175;
    *(uint8_t*)0x7fff001fee09 = t1176;
    *(uint64_t*)0x7fff001fee08 = v8067;

    // 0x181478474: and edi, 0xffc00
    *(bytes<0>*)<sym> = t1177;

    // 0x181478483: and ecx, r15d
    *(bytes<0>*)<sym> = t1178;

    // 0x181478486: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = t1179;
    *(uint8_t*)0x7fff001fed86 = t1180;
    *(uint8_t*)0x7fff001fed85 = t1181;
    *(uint8_t*)0x7fff001fed84 = t1182;
    *(uint32_t*)0x7fff001fed84 = v8099;

    // 0x18147848f: and r14d, r15d
    *(bytes<0>*)<sym> = t1183;

    // 0x181478495: imul esi, ecx
    *(bytes<0>*)<sym> = t1184;

    // 0x181478498: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = t1185;
    *(uint8_t*)0x7fff001fed96 = t1186;
    *(uint8_t*)0x7fff001fed95 = t1187;
    *(uint8_t*)0x7fff001fed94 = t1188;
    *(uint32_t*)0x7fff001fed94 = v8126;

    // 0x1814784a1: shr r12d, 0xa
    *(bytes<0>*)<sym> = t1189;

    // 0x1814784a8: imul eax, ecx
    *(bytes<0>*)<sym> = t1190;

    // 0x1814784ab: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = t1191;
    *(uint8_t*)0x7fff001fed8e = t1192;
    *(uint8_t*)0x7fff001fed8d = t1193;
    *(uint8_t*)0x7fff001fed8c = t1194;
    *(uint32_t*)0x7fff001fed8c = v8150;

    // 0x1814784b1: shl eax, 0xa
    *(bytes<0>*)<sym> = t1195;

    // 0x1814784b4: shr edi, 0xa
    *(bytes<0>*)<sym> = t1196;

    // 0x1814784ba: imul ecx, edi
    *(bytes<0>*)<sym> = t1197;

    // 0x1814784bd: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = t1198;
    *(uint8_t*)0x7fff001fed92 = t1199;
    *(uint8_t*)0x7fff001fed91 = t1200;
    *(uint8_t*)0x7fff001fed90 = t1201;
    *(uint32_t*)0x7fff001fed90 = v8180;

    // 0x1814784c6: shl r11d, 0xa
    *(bytes<0>*)<sym> = t1202;

    // 0x1814784ca: add r11d, esi
    *(bytes<0>*)<sym> = t1203;

    // 0x1814784cd: mov dword ptr [rbp - 0x40], r11d
    *(uint8_t*)0x7fff001fedf3 = t1204;
    *(uint8_t*)0x7fff001fedf2 = t1205;
    *(uint8_t*)0x7fff001fedf1 = t1206;
    *(uint32_t*)0x7fff001fedf0 = v8202;

    // 0x1814784d1: add r11d, eax
    *(bytes<0>*)<sym> = t1207;

    // 0x1814784d4: lea ecx, [r11 + r9]
    *(bytes<0>*)<sym> = t1208;

    // 0x1814784d8: mov dword ptr [rbp - 0x10], r11d
    *(uint8_t*)0x7fff001fee23 = t1209;
    *(uint8_t*)0x7fff001fee22 = t1210;
    *(uint8_t*)0x7fff001fee21 = t1211;
    *(uint32_t*)0x7fff001fee20 = v8218;

    // 0x1814784dc: and r11d, r9d
    *(bytes<0>*)<sym> = t1212;

    // 0x1814784df: lea eax, [rbx + r11*2]
    *(bytes<0>*)<sym> = t1213;

    // 0x1814784e6: sub esi, eax
    *(bytes<0>*)<sym> = t1214;

    // 0x1814784e8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t1215;
    *(uint8_t*)0x7fff001fedc6 = t1216;
    *(uint8_t*)0x7fff001fedc5 = t1217;
    *(uint8_t*)0x7fff001fedc4 = t1218;
    *(uint8_t*)0x7fff001fedc3 = t1219;
    *(uint8_t*)0x7fff001fedc2 = t1220;
    *(uint8_t*)0x7fff001fedc1 = t1221;
    *(uint64_t*)0x7fff001fedc0 = v8251;

    // 0x1814784ec: shr r10d, 0x13
    *(bytes<0>*)<sym> = t1222;

    // 0x1814784f0: lea r10d, [r10 + r8*2]
    *(bytes<0>*)<sym> = t1223;

    // 0x1814784f9: shr edx, 0x13
    *(bytes<0>*)<sym> = t1224;

    // 0x1814784fc: and edx, r10d
    *(bytes<0>*)<sym> = t1225;

    // 0x181478505: and r11d, r10d
    *(bytes<0>*)<sym> = t1226;

    // 0x18147850b: and ebx, r10d
    *(bytes<0>*)<sym> = t1227;

    // 0x18147850e: and dword ptr [rbp - 0x40], r10d
    *(uint8_t*)0x7fff001fedf3 = t1228;
    *(uint8_t*)0x7fff001fedf2 = t1229;
    *(uint8_t*)0x7fff001fedf1 = t1230;
    *(uint32_t*)0x7fff001fedf0 = t1231;

    // 0x181478512: and ecx, r10d
    *(bytes<0>*)<sym> = t1232;

    // 0x181478515: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = t1233;
    *(uint8_t*)0x7fff001fee16 = t1234;
    *(uint8_t*)0x7fff001fee15 = t1235;
    *(uint8_t*)0x7fff001fee14 = t1236;
    *(uint32_t*)0x7fff001fee14 = v8333;

    // 0x181478518: and dword ptr [rbp - 0x10], r10d
    *(uint8_t*)0x7fff001fee23 = t1237;
    *(uint8_t*)0x7fff001fee22 = t1238;
    *(uint8_t*)0x7fff001fee21 = t1239;
    *(uint32_t*)0x7fff001fee20 = t1240;

    // 0x18147851e: and ecx, r10d
    *(bytes<0>*)<sym> = t1241;

    // 0x181478521: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t1242;
    *(uint8_t*)0x7fff001fed8a = t1243;
    *(uint8_t*)0x7fff001fed89 = t1244;
    *(uint8_t*)0x7fff001fed88 = t1245;
    *(uint32_t*)0x7fff001fed88 = v8362;

    // 0x181478533: shr eax, 0x14
    *(bytes<0>*)<sym> = t1246;

    // 0x181478536: cmp ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1247;

    // 0x18147853d: cmp ebx, r11d
    *(bytes<0>*)<sym> = t1248;

    // 0x181478544: sub eax, edx
    *(bytes<0>*)<sym> = t1249;

    // 0x181478549: shr r8d, 0x14
    *(bytes<0>*)<sym> = t1250;

    // 0x181478550: imul r12d, r8d
    *(bytes<0>*)<sym> = t1251;

    // 0x181478554: and r8d, r15d
    *(bytes<0>*)<sym> = t1252;

    // 0x181478557: imul r8d, r14d
    *(bytes<0>*)<sym> = t1253;

    // 0x18147855e: shr edx, 0x1e
    *(bytes<0>*)<sym> = t1254;

    // 0x181478561: imul edx, r9d
    *(bytes<0>*)<sym> = t1255;

    // 0x181478565: imul r11d, edi
    *(bytes<0>*)<sym> = t1256;

    // 0x18147856f: shr ecx, 0xa
    *(bytes<0>*)<sym> = t1257;

    // 0x181478578: shr esi, 0xa
    *(bytes<0>*)<sym> = t1258;

    // 0x18147857e: mov ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t1231;

    // 0x181478581: cmp dword ptr [rbp - 0x9c], ebx
    *(bytes<0>*)<sym> = t1259;

    // 0x18147858b: and r15d, eax
    *(bytes<0>*)<sym> = t1260;

    // 0x18147858e: imul r15d, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t1261;

    // 0x181478599: and r14d, 0xfff
    *(bytes<0>*)<sym> = t1262;

    // 0x1814785a0: imul edi, r14d
    *(bytes<0>*)<sym> = t1263;

    // 0x1814785a4: shr r14d, 0xa
    *(bytes<0>*)<sym> = t1264;

    // 0x1814785a8: imul r14d, r13d
    *(bytes<0>*)<sym> = t1265;

    // 0x1814785ac: add edx, r12d
    *(bytes<0>*)<sym> = t1266;

    // 0x1814785af: add edx, edi
    *(bytes<0>*)<sym> = t1267;

    // 0x1814785b1: add edx, r14d
    *(bytes<0>*)<sym> = t1268;

    // 0x1814785b4: add r8d, r11d
    *(bytes<0>*)<sym> = t1269;

    // 0x1814785b7: add r8d, ecx
    *(bytes<0>*)<sym> = t1270;

    // 0x1814785ba: add r8d, esi
    *(bytes<0>*)<sym> = t1271;

    // 0x1814785bd: shl edx, 0xa
    *(bytes<0>*)<sym> = t1272;

    // 0x1814785c0: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1240;

    // 0x1814785c3: cmp edi, ebx
    *(bytes<0>*)<sym> = t1273;

    // 0x1814785c5: adc r8d, r9d
    *(bytes<0>*)<sym> = t1274;

    // 0x1814785c8: add edx, r15d
    *(bytes<0>*)<sym> = t1275;

    // 0x1814785cb: add edx, r8d
    *(bytes<0>*)<sym> = t1276;

    // 0x1814785d2: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1277;

    // 0x1814785d5: lea ecx, [rcx + rax*2]
    *(bytes<0>*)<sym> = t1278;

    // 0x1814785da: shr esi, 0x13
    *(bytes<0>*)<sym> = t1279;

    // 0x1814785dd: lea esi, [rsi + rdx*2]
    *(bytes<0>*)<sym> = t1280;

    // 0x1814785e0: and esi, ecx
    *(bytes<0>*)<sym> = t1281;

    // 0x1814785ec: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1282;

    // 0x1814785f3: cmp ecx, edi
    *(bytes<0>*)<sym> = t1283;

    // 0x1814785f9: add eax, edx
    *(bytes<0>*)<sym> = t1284;

    // 0x1814785fb: sub eax, esi
    *(bytes<0>*)<sym> = t1285;

    // 0x1814785ff: shl edx, 0x14
    *(bytes<0>*)<sym> = t1286;

    // 0x181478602: or edx, r8d
    *(bytes<0>*)<sym> = t1287;

    // 0x181478605: mov ecx, r10d
    *(bytes<0>*)<sym> = t1288;

    // 0x181478608: shr edx, cl
    *(bytes<0>*)<sym> = t1289;

    // 0x18147860e: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t1290;

    // 0x181478611: and ecx, edx
    *(bytes<0>*)<sym> = t1291;

    // 0x181478617: lea ecx, [r12 + rcx*2]
    *(bytes<0>*)<sym> = t1292;

    // 0x18147861d: sub esi, ecx
    *(bytes<0>*)<sym> = t1293;

    // 0x181478622: shr ecx, 0x13
    *(bytes<0>*)<sym> = t1294;

    // 0x181478625: lea ebx, [rcx + rax*2]
    *(bytes<0>*)<sym> = t1295;

    // 0x18147862a: shr edx, 0x13
    *(bytes<0>*)<sym> = t1296;

    // 0x18147862d: and edx, ebx
    *(bytes<0>*)<sym> = t1297;

    // 0x181478634: and edi, ebx
    *(bytes<0>*)<sym> = t1298;

    // 0x181478636: shr ecx, 0x14
    *(bytes<0>*)<sym> = t1299;

    // 0x181478639: and esi, ebx
    *(bytes<0>*)<sym> = t1300;

    // 0x181478641: cmp edi, esi
    *(bytes<0>*)<sym> = t1301;

    // 0x181478647: cmp edi, r8d
    *(bytes<0>*)<sym> = t1302;

    // 0x18147864d: sub ecx, edx
    *(bytes<0>*)<sym> = t1303;

    // 0x181478651: shl eax, 0x14
    *(bytes<0>*)<sym> = t1304;

    // 0x181478654: or eax, esi
    *(bytes<0>*)<sym> = t1305;

    // 0x18147865b: and edx, eax
    *(bytes<0>*)<sym> = t1306;

    // 0x181478662: and eax, esi
    *(bytes<0>*)<sym> = t1307;

    // 0x18147866f: imul r11d, eax
    *(bytes<0>*)<sym> = t1308;

    // 0x18147867e: imul ebx, r10d
    *(bytes<0>*)<sym> = t1309;

    // 0x181478688: shr eax, 0xd
    *(bytes<0>*)<sym> = t1310;

    // 0x18147868b: imul esi, eax
    *(bytes<0>*)<sym> = t1311;

    // 0x181478693: shl eax, 0xd
    *(bytes<0>*)<sym> = t1312;

    // 0x181478696: shr edx, 0xd
    *(bytes<0>*)<sym> = t1313;

    // 0x18147869b: imul edi, r10d
    *(bytes<0>*)<sym> = t1314;

    // 0x1814786a2: shl r9d, 0xd
    *(bytes<0>*)<sym> = t1315;

    // 0x1814786a6: add r9d, ebx
    *(bytes<0>*)<sym> = t1316;

    // 0x1814786ac: add r9d, eax
    *(bytes<0>*)<sym> = t1317;

    // 0x1814786af: imul edx, r14d
    *(bytes<0>*)<sym> = t1318;

    // 0x1814786b6: shr ecx, 6
    *(bytes<0>*)<sym> = t1319;

    // 0x1814786b9: and ecx, 0x3f
    *(bytes<0>*)<sym> = t1320;

    // 0x1814786bc: imul ecx, r10d
    *(bytes<0>*)<sym> = t1321;

    // 0x1814786c6: and r8d, r10d
    *(bytes<0>*)<sym> = t1322;

    // 0x1814786d0: lea edx, [rax + r9]
    *(bytes<0>*)<sym> = t1323;

    // 0x1814786d4: add edx, 0x6394aafc
    *(bytes<0>*)<sym> = t1324;

    // 0x1814786da: and r9d, r10d
    *(bytes<0>*)<sym> = t1325;

    // 0x1814786dd: and r13d, edx
    *(bytes<0>*)<sym> = t1326;

    // 0x1814786e4: shr r14d, 0x14
    *(bytes<0>*)<sym> = t1327;

    // 0x1814786eb: shr eax, 0x14
    *(bytes<0>*)<sym> = t1328;

    // 0x1814786ee: shr edi, 0xd
    *(bytes<0>*)<sym> = t1329;

    // 0x1814786f1: shr esi, 0xd
    *(bytes<0>*)<sym> = t1330;

    // 0x1814786f7: cmp ebx, r8d
    *(bytes<0>*)<sym> = t1331;

    // 0x1814786fe: add ecx, r11d
    *(bytes<0>*)<sym> = t1332;

    // 0x181478701: add ecx, r15d
    *(bytes<0>*)<sym> = t1333;

    // 0x181478704: add ecx, edi
    *(bytes<0>*)<sym> = t1334;

    // 0x181478706: add ecx, esi
    *(bytes<0>*)<sym> = t1335;

    // 0x181478708: cmp r9d, r8d
    *(bytes<0>*)<sym> = t1336;

    // 0x18147870b: adc ecx, r10d
    *(bytes<0>*)<sym> = t1337;

    // 0x18147870e: shl ecx, 6
    *(bytes<0>*)<sym> = t1338;

    // 0x181478711: cmp r13d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1339;

    // 0x181478732: add eax, ecx
    *(bytes<0>*)<sym> = t1340;

    // 0x181478736: shl ecx, 0x14
    *(bytes<0>*)<sym> = t1341;

    // 0x181478739: or ecx, r13d
    *(bytes<0>*)<sym> = t1342;

    // 0x181478756: and esi, edx
    *(bytes<0>*)<sym> = t1343;

    // 0x181478758: and edi, edx
    *(bytes<0>*)<sym> = t1343;

    // 0x18147875a: and ecx, edx
    *(bytes<0>*)<sym> = t1343;

    // 0x18147875c: shr eax, 6
    *(bytes<0>*)<sym> = t1344;

    // 0x18147875f: and eax, 0x3f
    *(bytes<0>*)<sym> = t1345;

    // 0x181478762: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181478772: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x97;
    *(uint8_t*)0x7fff001fee46 = 0x4;
    *(uint8_t*)0x7fff001fee45 = 0x7d;
    *(uint8_t*)0x7fff001fee44 = 0x38;
    *(uint8_t*)0x7fff001fee43 = 0x6f;
    *(uint8_t*)0x7fff001fee42 = 0xdd;
    *(uint8_t*)0x7fff001fee41 = 0x7f;
    *(uint64_t*)0x7fff001fee40 = v9373;

    // 0x18147877d: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t1346;
    *(uint8_t*)0x7fff001fee7e = t1347;
    *(uint8_t*)0x7fff001fee7d = t1348;
    *(uint8_t*)0x7fff001fee7c = t1349;
    *(uint8_t*)0x7fff001fee7b = t1350;
    *(uint8_t*)0x7fff001fee7a = t1351;
    *(uint8_t*)0x7fff001fee79 = t1352;
    *(uint64_t*)0x7fff001fee78 = v9394;

    // 0x181478782: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18147878e: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x6;
    *(uint8_t*)0x7fff001feebe = 0x67;
    *(uint8_t*)0x7fff001feebd = 0xe4;
    *(uint8_t*)0x7fff001feebc = 0xf1;
    *(uint8_t*)0x7fff001feebb = 0x80;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9423;

    // 0x1814787ce: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1353;
    *(uint8_t*)0x7fff001feec6 = t1354;
    *(uint8_t*)0x7fff001feec5 = t1355;
    *(uint8_t*)0x7fff001feec4 = t1356;
    *(uint8_t*)0x7fff001feec3 = t1357;
    *(uint8_t*)0x7fff001feec2 = t1358;
    *(uint8_t*)0x7fff001feec1 = t1359;
    *(uint64_t*)0x7fff001feec0 = v9489;

    // 0x181478812: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v9524;

    // 0x181478844: movzx edx, cl
    *(bytes<0>*)<sym> = t1360;
    *(bytes<0>*)<sym> = t1361;

    // 0x18147885d: movzx ecx, al
    *(bytes<0>*)<sym> = t1362;
    *(bytes<0>*)<sym> = t1363;

    // 0x181478877: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9703;

    // 0x18147887f: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x90;
    *(uint8_t*)0x7fff001fef82 = 0x90;
    *(uint8_t*)0x7fff001fef81 = 0x90;
    *(uint64_t*)0x7fff001fef80 = v9695;

    // 0x181478926: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9885;

    // 0x181478983: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t1364;
    *(uint8_t*)0x7fff001fefbe = t1365;
    *(uint8_t*)0x7fff001fefbd = t1366;
    *(uint8_t*)0x7fff001fefbc = t1367;
    *(uint8_t*)0x7fff001fefbb = t1368;
    *(uint8_t*)0x7fff001fefba = t1369;
    *(uint8_t*)0x7fff001fefb9 = t1370;
    *(uint64_t*)0x7fff001fefb8 = v9916;

    // 0x18147898b: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9979;

    // 0x181478993: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9971;

    // 0x181478a68: movzx eax, dil
    *(bytes<0>*)<sym> = t1371;
    *(bytes<0>*)<sym> = t1372;

    // 0x181478aab: mov byte ptr [r12 + 0x198], al
    *(uint8_t*)0x7fff001fefd8 = 0x97;

    // 0x181478aba: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0x97;

    // 0x181478ac2: mov dword ptr [r12 + 0x199], r9d
    *(uint8_t*)0x7fff001fefdc = 0xe0;
    *(uint8_t*)0x7fff001fefdb = 0xb0;
    *(uint8_t*)0x7fff001fefda = 0x1b;
    *(uint32_t*)0x7fff001fefd9 = 0xe0b01b29;

    // 0x181478ace: mov word ptr [r12 + 0x19d], r9w
    *(uint8_t*)0x7fff001fefde = 0x34;
    *(uint8_t*)0x7fff001fefdd = 0x3a;
    *(uint16_t*)0x7fff001fefdd = 0x343a;

    // 0x181478b05: mov edx, edi
    *(bytes<0>*)<sym> = t1373;

    // 0x181478b0a: mov eax, r13d
    *(bytes<0>*)<sym> = t1374;

    // 0x181478b0f: mov edx, eax
    *(bytes<0>*)<sym> = t1375;

    // 0x181478b2c: mov eax, esi
    *(bytes<0>*)<sym> = t1376;

    // 0x181478b44: mov byte ptr [r12 + 0x1a0], dl
    *(uint8_t*)0x7fff001fefe0 = 0x16;

    // 0x181478b52: mov dword ptr [r12 + 0x1a1], edi
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xcc;
    *(uint32_t*)0x7fff001fefe1 = 0x1803fcc;

    // 0x181478b5e: mov byte ptr [r12 + 0x1a7], dil
    *(uint8_t*)0x7fff001fefe7 = 0x0;

    // 0x181478b6a: mov word ptr [r12 + 0x1a5], ax
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint16_t*)0x7fff001fefe5 = 0x0;

    // 0x180bb5b46: push rbp
    *(uint8_t*)0x7fff001fee37 = t1377;
    *(uint8_t*)0x7fff001fee36 = t1378;
    *(uint8_t*)0x7fff001fee35 = t1379;
    *(uint8_t*)0x7fff001fee34 = t1380;
    *(uint8_t*)0x7fff001fee33 = t1381;
    *(uint8_t*)0x7fff001fee32 = t1382;
    *(uint8_t*)0x7fff001fee31 = t1383;
    *(uint64_t*)0x7fff001fee30 = v10782;

    // 0x180bb5b7a: mov qword ptr [rbp - 0x2f0], r10
    *(uint8_t*)0x7fff001feb47 = 0x6;
    *(uint8_t*)0x7fff001feb46 = 0x67;
    *(uint8_t*)0x7fff001feb45 = 0xe4;
    *(uint8_t*)0x7fff001feb44 = 0xf1;
    *(uint8_t*)0x7fff001feb43 = 0x80;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v10811;

    // 0x180bb5bad: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xddc2face85dd231b;

    // 0x180bb5bb3: mov byte ptr [rbp - 0x7c], bl
    *(uint8_t*)0x7fff001fedb4 = 0x1;

    // 0x180bb5bc3: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xddc2face85dd231c;

    // 0x180bb5bca: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10891;

    // 0x180bb5bdf: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v10815;

    // 0x180bb5c35: mov qword ptr [rbp - 0x290], r9
    *(uint8_t*)0x7fff001feba7 = t1384;
    *(uint8_t*)0x7fff001feba6 = t1385;
    *(uint8_t*)0x7fff001feba5 = t1386;
    *(uint8_t*)0x7fff001feba4 = t1387;
    *(uint8_t*)0x7fff001feba3 = t1388;
    *(uint8_t*)0x7fff001feba2 = t1389;
    *(uint8_t*)0x7fff001feba1 = t1390;
    *(uint64_t*)0x7fff001feba0 = v10813;

    // 0x180bb5c40: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t1391;
    *(uint8_t*)0x7fff001fec2e = t1392;
    *(uint8_t*)0x7fff001fec2d = t1393;
    *(uint8_t*)0x7fff001fec2c = t1394;
    *(uint8_t*)0x7fff001fec2b = t1395;
    *(uint8_t*)0x7fff001fec2a = t1396;
    *(uint8_t*)0x7fff001fec29 = t1397;
    *(uint64_t*)0x7fff001fec28 = v11019;

    // 0x180bb5c51: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd1ef67e6f423b097;

    // 0x180bb5c54: setb byte ptr [rbp - 0x7d]
    *(uint8_t*)0x7fff001fedb3 = 0x1;

    // 0x180bb5c64: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd1ef67e6f423b098;

    // 0x180bb5c67: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x97;
    *(uint8_t*)0x7fff001fecde = 0x34;
    *(uint8_t*)0x7fff001fecdd = 0x3a;
    *(uint8_t*)0x7fff001fecdc = 0xe0;
    *(uint8_t*)0x7fff001fecdb = 0xb0;
    *(uint8_t*)0x7fff001fecda = 0x1b;
    *(uint8_t*)0x7fff001fecd9 = 0x29;
    *(uint64_t*)0x7fff001fecd8 = v10847;

    // 0x180bb5c75: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11076;

    // 0x180bb5c8d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11095;

    // 0x180bb5cc2: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xf0;
    *(uint64_t*)0x7fff001feba8 = v11091;

    // 0x180bb5ccc: mov qword ptr [rbp - 0x308], rsi
    *(uint8_t*)0x7fff001feb2f = 0xac;
    *(uint8_t*)0x7fff001feb2e = 0xaa;
    *(uint8_t*)0x7fff001feb2d = 0x44;
    *(uint8_t*)0x7fff001feb2c = 0xe8;
    *(uint8_t*)0x7fff001feb2b = 0x23;
    *(uint8_t*)0x7fff001feb2a = 0x79;
    *(uint8_t*)0x7fff001feb29 = 0xc7;
    *(uint64_t*)0x7fff001feb28 = v11169;

    // 0x180bb5ce5: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180bb5ced: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x180bb5d0f: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x180bb5d45: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t1398;
    *(uint8_t*)0x7fff001fed6e = t1399;
    *(uint8_t*)0x7fff001fed6d = t1400;
    *(uint8_t*)0x7fff001fed6c = t1401;
    *(uint8_t*)0x7fff001fed6b = t1402;
    *(uint8_t*)0x7fff001fed6a = t1403;
    *(uint8_t*)0x7fff001fed69 = t1404;
    *(uint64_t*)0x7fff001fed68 = v11332;

    // 0x180bb5d94: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb5d9b: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb5da5: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x3626d;

    // 0x180bb5dd4: cmp bl, 5
    *(bytes<0>*)<sym> = 0x2;

    // 0x180bb5de6: mov qword ptr [rbp - 0x3b8], r8
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0xa8;
    *(uint8_t*)0x7fff001fea7a = 0xcb;
    *(uint8_t*)0x7fff001fea79 = 0x62;
    *(uint64_t*)0x7fff001fea78 = v11582;

    // 0x180bb5df2: mov dword ptr [rbp - 0x1f0], edi
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1;
    *(uint8_t*)0x7fff001fec41 = 0x51;
    *(uint8_t*)0x7fff001fec40 = 0x96;
    *(uint32_t*)0x7fff001fec40 = 0x15196;

    // 0x180bb5e02: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3;
    *(uint64_t*)0x7fff001fec90 = v11618;

    // 0x180bb5ec7: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t1405;
    *(uint8_t*)0x7fff001fec86 = t1406;
    *(uint8_t*)0x7fff001fec85 = t1407;
    *(uint8_t*)0x7fff001fec84 = t1408;
    *(uint8_t*)0x7fff001fec83 = t1409;
    *(uint8_t*)0x7fff001fec82 = t1410;
    *(uint8_t*)0x7fff001fec81 = t1411;
    *(uint64_t*)0x7fff001fec80 = v11775;

    // 0x180bb5ee0: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t1412;
    *(uint8_t*)0x7fff001fea96 = t1413;
    *(uint8_t*)0x7fff001fea95 = t1414;
    *(uint8_t*)0x7fff001fea94 = t1415;
    *(uint8_t*)0x7fff001fea93 = t1416;
    *(uint8_t*)0x7fff001fea92 = t1417;
    *(uint8_t*)0x7fff001fea91 = t1418;
    *(uint64_t*)0x7fff001fea90 = v11871;

    // 0x180bb5eeb: mov ebx, edi
    *(bytes<0>*)<sym> = t1419;

    // 0x180bb5eed: mov dword ptr [rbp - 0x2cc], edi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = t1420;
    *(uint32_t*)0x7fff001feb64 = t1419;

    // 0x180bb5f18: mov qword ptr [rbp - 0x388], r13
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x7f;
    *(uint8_t*)0x7fff001feaac = 0xff;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x1f;
    *(uint8_t*)0x7fff001feaa9 = 0xee;
    *(uint64_t*)0x7fff001feaa8 = v10809;

    // 0x180bb5f23: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x97;
    *(uint8_t*)0x7fff001feb9e = 0x4;
    *(uint8_t*)0x7fff001feb9d = 0x7d;
    *(uint8_t*)0x7fff001feb9c = 0x38;
    *(uint8_t*)0x7fff001feb9b = 0x6f;
    *(uint8_t*)0x7fff001feb9a = 0xdd;
    *(uint8_t*)0x7fff001feb99 = 0x7f;
    *(uint64_t*)0x7fff001feb98 = v11952;

    // 0x180bb5f2e: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = t1421;
    *(uint8_t*)0x7fff001feb4e = t1422;
    *(uint8_t*)0x7fff001feb4d = t1423;
    *(uint8_t*)0x7fff001feb4c = t1424;
    *(uint8_t*)0x7fff001feb4b = t1425;
    *(uint8_t*)0x7fff001feb4a = t1426;
    *(uint8_t*)0x7fff001feb49 = t1427;
    *(uint64_t*)0x7fff001feb48 = v11965;

    // 0x180bb5f39: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v11978;

    // 0x180bb5f44: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v11991;

    // 0x180bb5f4f: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = t1428;
    *(uint8_t*)0x7fff001febb6 = t1429;
    *(uint8_t*)0x7fff001febb5 = t1430;
    *(uint8_t*)0x7fff001febb4 = t1431;
    *(uint8_t*)0x7fff001febb3 = t1432;
    *(uint8_t*)0x7fff001febb2 = t1433;
    *(uint8_t*)0x7fff001febb1 = t1434;
    *(uint64_t*)0x7fff001febb0 = v12004;

    // 0x180bb5f5a: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x1;
    *(uint8_t*)0x7fff001feb33 = 0x7f;
    *(uint8_t*)0x7fff001feb32 = 0xff;
    *(uint8_t*)0x7fff001feb31 = 0xb6;
    *(uint64_t*)0x7fff001feb30 = v12017;

    // 0x180bb5f68: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12030;

    // 0x180bb5f76: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t1435;
    *(uint8_t*)0x7fff001fea9e = t1436;
    *(uint8_t*)0x7fff001fea9d = t1437;
    *(uint8_t*)0x7fff001fea9c = t1438;
    *(uint8_t*)0x7fff001fea9b = t1439;
    *(uint8_t*)0x7fff001fea9a = t1440;
    *(uint8_t*)0x7fff001fea99 = t1441;
    *(uint64_t*)0x7fff001fea98 = v12043;

    // 0x180bb5f84: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = t1442;
    *(uint8_t*)0x7fff001fea8e = t1443;
    *(uint8_t*)0x7fff001fea8d = t1444;
    *(uint8_t*)0x7fff001fea8c = t1445;
    *(uint8_t*)0x7fff001fea8b = t1446;
    *(uint8_t*)0x7fff001fea8a = t1447;
    *(uint8_t*)0x7fff001fea89 = t1448;
    *(uint64_t*)0x7fff001fea88 = v12056;

    // 0x180bb5f92: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x60;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x4;
    *(uint64_t*)0x7fff001fea80 = v12069;

    // 0x180bb5fa0: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = t1449;
    *(uint8_t*)0x7fff001feb56 = t1450;
    *(uint8_t*)0x7fff001feb55 = t1451;
    *(uint8_t*)0x7fff001feb54 = t1452;
    *(uint8_t*)0x7fff001feb53 = t1453;
    *(uint8_t*)0x7fff001feb52 = t1454;
    *(uint8_t*)0x7fff001feb51 = t1455;
    *(uint64_t*)0x7fff001feb50 = v12082;

    // 0x180bb5fae: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v12095;

    // 0x180bb5fbc: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x90;
    *(uint8_t*)0x7fff001fec32 = 0x90;
    *(uint8_t*)0x7fff001fec31 = 0x90;
    *(uint64_t*)0x7fff001fec30 = v12108;

    // 0x180bb5fca: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12121;

    // 0x180bb5fff: mov qword ptr [rbp - 0x390], rax
    *(uint8_t*)0x7fff001feaa7 = t1456;
    *(uint8_t*)0x7fff001feaa6 = t1457;
    *(uint8_t*)0x7fff001feaa5 = t1458;
    *(uint8_t*)0x7fff001feaa4 = t1459;
    *(uint8_t*)0x7fff001feaa3 = t1460;
    *(uint8_t*)0x7fff001feaa2 = t1461;
    *(uint8_t*)0x7fff001feaa1 = t1462;
    *(uint64_t*)0x7fff001feaa0 = v12160;

    // 0x180bb600e: mov dword ptr [rbp - 0x2c8], eax
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = t1463;
    *(uint32_t*)0x7fff001feb68 = t1464;

    // 0x180bb6016: and ecx, eax
    *(bytes<0>*)<sym> = t1465;

    // 0x180bb6018: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t1466;
    *(uint8_t*)0x7fff001fecd6 = t1467;
    *(uint8_t*)0x7fff001fecd5 = t1468;
    *(uint8_t*)0x7fff001fecd4 = t1469;
    *(uint8_t*)0x7fff001fecd3 = t1470;
    *(uint8_t*)0x7fff001fecd2 = t1471;
    *(uint8_t*)0x7fff001fecd1 = t1472;
    *(uint64_t*)0x7fff001fecd0 = v12192;

    // 0x180bb6034: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0xff;
    *(uint8_t*)0x7fff001febc6 = 0xff;
    *(uint8_t*)0x7fff001febc5 = 0xff;
    *(uint8_t*)0x7fff001febc4 = 0xff;
    *(uint8_t*)0x7fff001febc3 = 0xff;
    *(uint8_t*)0x7fff001febc2 = 0xff;
    *(uint8_t*)0x7fff001febc1 = 0xfd;
    *(uint64_t*)0x7fff001febc0 = v12218;

    // 0x180bb6041: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t1473;
    *(uint8_t*)0x7fff001fec56 = t1474;
    *(uint8_t*)0x7fff001fec55 = t1475;
    *(uint8_t*)0x7fff001fec54 = t1476;
    *(uint8_t*)0x7fff001fec53 = t1477;
    *(uint8_t*)0x7fff001fec52 = t1478;
    *(uint8_t*)0x7fff001fec51 = t1479;
    *(uint64_t*)0x7fff001fec50 = v12210;

    // 0x180bb604c: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = t1480;
    *(uint8_t*)0x7fff001fec4e = t1481;
    *(uint8_t*)0x7fff001fec4d = t1482;
    *(uint8_t*)0x7fff001fec4c = t1483;
    *(uint8_t*)0x7fff001fec4b = t1484;
    *(uint8_t*)0x7fff001fec4a = t1485;
    *(uint8_t*)0x7fff001fec49 = t1486;
    *(uint64_t*)0x7fff001fec48 = v12258;

    // 0x180bb60bb: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v12358;

    // 0x180bb60d3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12386;

    // 0x180bb60eb: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v12429;

    // 0x180bb6112: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12473;

    // 0x180bb6123: mov dword ptr [rbp - 0xfc], esi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x10;
    *(uint8_t*)0x7fff001fed34 = 0x90;
    *(uint32_t*)0x7fff001fed34 = 0x1090;

    // 0x180bb6143: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v12533;

    // 0x180bb614a: mov qword ptr [rbp - 0x278], rdi
    *(uint64_t*)0x7fff001febb8 = v12548;

    // 0x180bb615c: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6163: cmp cl, al
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180bb61bc: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v12524;

    // 0x180bb61c4: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb61ca: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v12660;

    // 0x180bb61db: cmp cx, ax
    *(bytes<0>*)<sym> = 0xff;

    // 0x180bb61ec: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb61f2: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180bb631e: mov dword ptr [rbp - 0x2c0], r9d
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x180bb6335: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180bb633c: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13275;

    // 0x180bb6343: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12637;

    // 0x180bb6379: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0xff0000;

    // 0x180bb638a: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180bb63a2: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v13435;

    // 0x180bb63cf: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v13500;

    // 0x180bb63e3: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb63e9: cmp sil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb63f2: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v13518;

    // 0x180bb6419: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13627;

    // 0x180bb642c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13656;

    // 0x180bb644c: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6459: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v13721;

    // 0x180bb6470: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6474: mov dword ptr [rbp - 0x2b8], esi
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x180bb647d: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6482: mov dword ptr [rbp - 0x2bc], edi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x180bb6497: mov qword ptr [rbp - 0x130], r15
    *(uint64_t*)0x7fff001fed00 = v13824;

    // 0x180bb65d4: mov byte ptr [rbp - 0x79], dl
    *(uint8_t*)0x7fff001fedb7 = 0x0;

    // 0x180bb6607: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v13842;

    // 0x180bb6638: cmp ax, dx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb6656: mov dword ptr [rbp - 0x4c], ecx
    *(uint8_t*)0x7fff001fede7 = 0xb0;
    *(uint8_t*)0x7fff001fede6 = 0x1b;
    *(uint8_t*)0x7fff001fede5 = 0x2a;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0xb01b2a00;

    // 0x180bb675f: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180bb6769: mov byte ptr [rbp - 0x7a], cl
    *(uint8_t*)0x7fff001fedb6 = 0x96;

    // 0x180bb67de: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15003;

    // 0x180bb67f6: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0xff;

    // 0x180bb6808: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v15052;

    // 0x180bb682d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v15097;

    // 0x180bb684a: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180bb6854: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v15154;

    // 0x180bb685b: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6861: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v15183;

    // 0x180bb68a0: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15260;

    // 0x180bb68b1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15302;

    // 0x180bb68cd: cmp bx, di
    *(bytes<0>*)<sym> = 0xff;

    // 0x180bb68d9: mov qword ptr [rbp - 0x368], r8
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v15365;

    // 0x180bb68f1: cmp bx, cx
    *(bytes<0>*)<sym> = 0xff;

    // 0x180bb68f8: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb68fd: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x180bb6907: mov dword ptr [rbp - 0x2b4], edi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x180bb6a2f: mov qword ptr [rbp - 0x360], r14
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v15499;

    // 0x180bb6a64: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint64_t*)0x7fff001fec58 = v15906;

    // 0x180bb6a85: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180bb6a96: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v15975;

    // 0x180bb6ac6: mov qword ptr [rbp - 0x1b8], rdi
    *(uint64_t*)0x7fff001fec78 = v16037;

    // 0x180bb6ae1: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6ae7: cmp sil, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b06: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v16150;

    // 0x180bb6b15: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16178;

    // 0x180bb6b38: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v16218;

    // 0x180bb6b55: cmp si, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b5a: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b5e: mov dword ptr [rbp - 0x2a8], r8d
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x180bb6b72: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb6b77: mov dword ptr [rbp - 0x2ac], eax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x180bb6cef: mov byte ptr [rbp - 0x77], dl
    *(uint8_t*)0x7fff001fedb9 = 0x0;

    // 0x180bb6d49: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16549;

    // 0x180bb6d70: cmp dx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb6e2a: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17200;

    // 0x180bb6ef6: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v17466;

    // 0x180bb6f81: mov byte ptr [rbp - 0x11], r10b
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x180bb6f96: mov byte ptr [rbp - 0x250], r15b
    *(uint8_t*)0x7fff001febe0 = 0x0;

    // 0x180bb6fc2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17745;

    // 0x180bb6fcc: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v17758;

    // 0x180bb7030: mov dword ptr [rbp - 0x2c4], edx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x180bb703e: mov dword ptr [rbp - 0x260], r11d
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x10;
    *(uint8_t*)0x7fff001febd0 = 0x90;
    *(uint32_t*)0x7fff001febd0 = 0x1090;

    // 0x180bb7048: mov dword ptr [rbp - 0x2c], r8d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x10;
    *(uint8_t*)0x7fff001fee04 = 0x90;
    *(uint32_t*)0x7fff001fee04 = 0x1090;

    // 0x180bb7057: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x2;
    *(uint8_t*)0x7fff001fed3c = 0x42;
    *(uint32_t*)0x7fff001fed3c = 0x242;

    // 0x180bb707b: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7080: cmp cl, dil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180bb7083: mov byte ptr [rbp - 0x7b], dil
    *(uint8_t*)0x7fff001fedb5 = 0x0;

    // 0x180bb708a: mov qword ptr [rbp - 0x278], rsi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v18065;

    // 0x180bb70b1: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v18120;

    // 0x180bb70dd: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb70e3: mov qword ptr [rbp - 0x350], r8
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v18111;

    // 0x180bb70ef: cmp dx, cx
    *(bytes<0>*)<sym> = 0xff;

    // 0x180bb7100: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7106: mov dword ptr [rbp - 0x2a4], eax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x180bb7247: mov dword ptr [rbp - 0x1d8], r13d
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x180bb7270: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0xff0000;

    // 0x180bb7287: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180bb729c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x97;
    *(uint8_t*)0x7fff001fee16 = 0x34;
    *(uint8_t*)0x7fff001fee15 = 0x3a;
    *(uint8_t*)0x7fff001fee14 = 0xe0;
    *(uint64_t*)0x7fff001fee10 = v18763;

    // 0x180bb72e7: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb72ec: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb72f2: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18919;

    // 0x180bb72fe: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18947;

    // 0x180bb7335: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7342: mov qword ptr [rbp - 0x348], r8
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v19047;

    // 0x180bb7359: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7360: cmp dx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb7367: mov dword ptr [rbp - 0x2a0], ecx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x180bb7427: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v19326;

    // 0x180bb74fa: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19511;

    // 0x180bb750b: mov byte ptr [rbp - 0x76], sil
    *(uint8_t*)0x7fff001fedba = 0x0;

    // 0x180bb7536: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7544: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180bb7705: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x180bb771e: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v20349;

    // 0x180bb7728: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v20368;

    // 0x180bb7733: mov byte ptr [rbp - 0x220], r10b
    *(uint8_t*)0x7fff001fec10 = 0x0;

    // 0x180bb773d: mov byte ptr [rbp - 0x218], bl
    *(uint8_t*)0x7fff001fec18 = 0x1f;

    // 0x180bb7772: cmp ax, cx
    *(bytes<0>*)<sym> = 0xff;

    // 0x180bb7778: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xff;

    // 0x180bb777c: mov dword ptr [rbp - 0xa4], r8d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x180bb7790: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7796: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x180bb78d7: mov qword ptr [rbp - 0x340], r9
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v20742;

    // 0x180bb78f4: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v20948;

    // 0x180bb7914: mov byte ptr [rbp - 0x230], bl
    *(uint8_t*)0x7fff001fec00 = 0x0;

    // 0x180bb791d: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v21016;

    // 0x180bb7947: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180bb7960: mov byte ptr [rbp - 0x210], r8b
    *(uint8_t*)0x7fff001fec20 = 0x0;

    // 0x180bb7980: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7985: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7996: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v21177;

    // 0x180bb79d1: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb79de: mov qword ptr [rbp - 0x338], rdi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v21283;

    // 0x180bb79f2: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb79f9: cmp ax, cx
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb7a00: mov dword ptr [rbp - 0x29c], eax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x180bb7b82: cmp dil, byte ptr [rbp - 0x220]
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180bb7b90: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v21820;

    // 0x180bb7ba8: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180bb7bae: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21856;

    // 0x180bb7bd4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21903;

    // 0x180bb7c31: cmp si, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x180bb7c44: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22087;

    // 0x180bb7c63: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21776;

    // 0x180bb7ecc: cmp word ptr [rbp - 0xfc], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7eda: cmp word ptr [rbp - 0x2c], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7fb2: cmp word ptr [rbp - 0xf4], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7fc0: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7fd0: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb7fdd: test r13d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180bb8017: mov byte ptr [rsi + rcx], dil
    *(uint8_t*)0x7fff001fea60 = 0x96;

    // 0x180bb8036: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23454;

    // 0x180bb8053: mov dword ptr [rbp - 0x28], r12d
    *(uint8_t*)0x7fff001fee0b = 0x90;
    *(uint8_t*)0x7fff001fee0a = 0x90;
    *(uint8_t*)0x7fff001fee09 = 0x90;
    *(uint32_t*)0x7fff001fee08 = 0x90909090;
```
