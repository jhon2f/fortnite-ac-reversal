# Devirtualized pseudocode — chain driver_1403e34f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e34f3` |
| seed | `0x27765926497f8f2b` |
| insns_emulated | `3531` |
| expected_insns | `937` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4afcff5f65cd46` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 913 |
| raw mem_writes | 6230 |
| stmts after lifting | 2237 |
| constant-only writes before fold | 890 |
| constant-only writes after fold  | 890 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 391 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5800411d73c7b270
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf4afcff5f65cd48
```

## CSE common sub-expressions

```
    t1 = (v2792 ^ v3013)
    t2 = (v3017 * v3013)
    t3 = (v3028 >> 0x3c)
    t4 = (v3037 >> 0x20)
    t5 = (v3039 >> (zext<64>(extract<7:0>(v3030)) & 0x3f))
    t6 = (v3055 ^ v3053)
    t7 = (v3057 * v3053)
    t8 = (v3068 >> 0x3c)
    t9 = (v3077 >> 0x20)
   t10 = (v3079 >> (zext<64>(extract<7:0>(v3070)) & 0x3f))
   t11 = (v3046 ^ v3024)
   t12 = (v3093 * v3013)
   t13 = (v3086 ^ v3064)
   t14 = (v3104 * v3053)
   t15 = (v3111 ^ v3100)
   t16 = (v3122 ^ v3115)
   t17 = (v3144 ^ v3131)
   t18 = (v3146 * v3131)
   t19 = (v3157 >> 0x3c)
   t20 = (v3166 >> 0x20)
   t21 = (v3168 >> (zext<64>(extract<7:0>(v3159)) & 0x3f))
   t22 = (v3175 ^ v3153)
   t23 = (v3182 * v3131)
   t24 = (v3189 ^ v3100)
   t25 = (v3211 ^ v3193)
   t26 = (v3222 ^ v3220)
   t27 = (v3224 * v3220)
   t28 = (v3235 >> 0x3c)
   t29 = (v3244 >> 0x20)
   t30 = (v3246 >> (zext<64>(extract<7:0>(v3237)) & 0x3f))
   t31 = (v3213 | v3124)
   t32 = (v3253 ^ v3231)
   t33 = (v3267 * v3220)
   t34 = (v3274 ^ v3100)
   t35 = (v3285 ^ v3278)
   t36 = (v3287 | v3260)
   t37 = concat(0x0, ((v3319 == 1) ? 0x1 : 0x0))
   t38 = (v3342 ^ v3340)
   t39 = (v3344 * v3340)
   t40 = (v3355 >> 0x3c)
   t41 = (v3364 >> 0x20)
   t42 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t43 = (v3373 ^ v3351)
   t44 = (v3380 * v3340)
   t45 = (v3393 ^ v3391)
   t46 = (v3397 * v3391)
   t47 = (v3408 >> 0x3c)
   t48 = (v3417 >> 0x20)
   t49 = (v3419 >> (zext<64>(extract<7:0>(v3410)) & 0x3f))
   t50 = (v3426 ^ v3404)
   t51 = (v3433 * v3391)
   t52 = (v3440 ^ v3387)
   t53 = (v3451 ^ v3444)
   t54 = (v3473 ^ v3471)
   t55 = (v3486 * v3471)
   t56 = (v3497 >> 0x3c)
   t57 = (v3506 >> 0x20)
   t58 = (v3508 >> (zext<64>(extract<7:0>(v3499)) & 0x3f))
   t59 = (v3515 ^ v3493)
   t60 = (v3522 * v3471)
   t61 = (v3529 ^ v3387)
   t62 = (v3542 ^ v3540)
   t63 = (v3544 * v3540)
   t64 = (v3555 >> 0x3c)
   t65 = (v3564 >> 0x20)
   t66 = (v3566 >> (zext<64>(extract<7:0>(v3557)) & 0x3f))
   t67 = (v3580 ^ v3533)
   t68 = (v3573 ^ v3551)
   t69 = (v3600 * v3540)
   t70 = (v3607 ^ v3387)
   t71 = (v3618 ^ v3611)
   t72 = zext<?>(v3638)
   t73 = (v3582 | v3453)
   t74 = (v3668 | v3620)
   t75 = concat(0x0, ((v3687 == 1) ? 0x1 : 0x0))
   t76 = (v3697 ^ v3695)
   t77 = (v3701 * v3695)
   t78 = (v3712 >> 0x3c)
   t79 = (v3721 >> 0x20)
   t80 = (v3723 >> (zext<64>(extract<7:0>(v3714)) & 0x3f))
   t81 = (v3730 ^ v3708)
   t82 = (v3746 ^ v3744)
   t83 = (v3748 * v3744)
   t84 = (v3759 >> 0x3c)
   t85 = (v3768 >> 0x20)
   t86 = (v3770 >> (zext<64>(extract<7:0>(v3761)) & 0x3f))
   t87 = (v3737 * v3695)
   t88 = (v3777 ^ v3755)
   t89 = (v3788 * v3744)
   t90 = (v3784 ^ v3795)
   t91 = (v3808 ^ v3806)
   t92 = (v3823 * v3806)
   t93 = (v3834 >> 0x3c)
   t94 = (v3843 >> 0x20)
   t95 = (v3845 >> (zext<64>(extract<7:0>(v3836)) & 0x3f))
   t96 = (v3859 ^ v3799)
   t97 = (v3852 ^ v3830)
   t98 = (v3868 * v3806)
   t99 = (v3875 ^ v3795)
  t100 = (v3899 ^ v3879)
  t101 = zext<?>(v3908)
  t102 = (v3901 | v3861)
  t103 = concat(extract<63:8>(v3830), ((v3943 == 1) ? 0x1 : 0x0))
  t104 = (v3949 ^ v3947)
  t105 = (v3951 * v3947)
  t106 = (v3962 >> 0x3c)
  t107 = (v3971 >> 0x20)
  t108 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
  t109 = (v3980 ^ v3958)
  t110 = (v3987 * v3947)
  t111 = concat(extract<63:8>(v3830), (((v3943 == 1) ? 0x1 : 0x0) & 0x1))
  t112 = (v3994 ^ v3886)
  t113 = concat(0x0, ((v4020 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4027)
  t115 = zext<?>(v4030)
  t116 = (v3909 | v4051)
  t117 = (v4133 | v3639)
  t118 = (v4140 | v4064)
  t119 = (v4147 | v4038)
  t120 = (v4161 * v4154)
  t121 = (v4167 + v4163)
  t122 = (v4169 * v2055)
  t123 = zext<?>(v4236)
  t124 = zext<?>(v4239)
  t125 = (v4247 >> 0x1d)
  t126 = concat(0x0, ((v4265 == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v4273)
  t128 = (v4282 << 0x1d)
  t129 = (v4240 | v4284)
  t130 = (v4298 >> 0x3a)
  t131 = concat(extract<63:8>(v4274), ((v4312 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, (((v4265 == 1) ? 0x1 : 0x0) & ((v4312 == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, ((((v4265 == 1) ? 0x1 : 0x0) & ((v4312 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4300)))
  t134 = (v4331 & v4291)
  t135 = zext<?>(v4341)
  t136 = (v4342 << 0x3a)
  t137 = (v4333 + v4355)
  t138 = (v4374 + v4344)
  t139 = (v4382 - v4227)
  t140 = (v4428 - v4400)
  t141 = (v4400 + v4227)
  t142 = (v4458 - v4448)
  t143 = (v4465 - v4444)
  t144 = (v4481 + v4473)
  t145 = (v4448 + v4351)
  t146 = (v4491 + v4444)
  t147 = (v4499 + v4507)
  t148 = (v4668 ^ v4664)
  t149 = (v4670 * v4664)
  t150 = (v4681 >> 0x3c)
  t151 = (v4690 >> 0x20)
  t152 = (v4692 >> (zext<64>(extract<7:0>(v4683)) & 0x3f))
  t153 = (v4708 ^ v4706)
  t154 = (v4710 * v4706)
  t155 = (v4721 >> 0x3c)
  t156 = (v4730 >> 0x20)
  t157 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
  t158 = (v4699 ^ v4677)
  t159 = (v4746 * v4664)
  t160 = (v4739 ^ v4717)
  t161 = (v4757 * v4706)
  t162 = (v4764 ^ v4753)
  t163 = (v4775 + v4768)
  t164 = (v4787 ^ v4785)
  t165 = (v4789 * v4785)
  t166 = (v4800 >> 0x3c)
  t167 = (v4809 >> 0x20)
  t168 = (v4811 >> (zext<64>(extract<7:0>(v4802)) & 0x3f))
  t169 = (v4818 ^ v4796)
  t170 = (v4825 * v4785)
  t171 = (v4832 ^ v4753)
  t172 = (v4843 ^ v4836)
  t173 = (v4854 ^ v4852)
  t174 = (v4856 * v4852)
  t175 = (v4867 >> 0x3c)
  t176 = (v4876 >> 0x20)
  t177 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
  t178 = (v4885 ^ v4863)
  t179 = (v4892 * v4852)
  t180 = (v4899 ^ v4753)
  t181 = (v4910 ^ v4903)
  t182 = (v4912 | v4845)
  t183 = concat(0x0, ((v4931 == 1) ? 0x1 : 0x0))
  t184 = (v4937 ^ v4935)
  t185 = (v4941 * v4935)
  t186 = (v4952 >> 0x3c)
  t187 = (v4961 >> 0x20)
  t188 = (v4963 >> (zext<64>(extract<7:0>(v4954)) & 0x3f))
  t189 = (v4970 ^ v4948)
  t190 = (v4977 * v4935)
  t191 = (v4984 ^ v4753)
  t192 = concat(0x0, ((v5010 == 1) ? 0x1 : 0x0))
  t193 = (v5139 ^ v5137)
  t194 = (v5141 * v5137)
  t195 = (v5152 >> 0x3c)
  t196 = (v5161 >> 0x20)
  t197 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
  t198 = zext<?>(v5177)
  t199 = (v5178 * v4777)
  t200 = (v5170 ^ v5148)
  t201 = (v5189 * v5137)
  t202 = (v5196 ^ v3100)
  t203 = (v5229 - v5185)
  t204 = (v5239 + v5185)
  t205 = (v5207 - v5256)
  t206 = (v5272 + v5264)
  t207 = (v5274 * v5282)
  t208 = (v5290 ^ v5288)
  t209 = (v5292 * v5288)
  t210 = (v5303 >> 0x3c)
  t211 = (v5312 >> 0x20)
  t212 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
  t213 = (v5284 + v5256)
  t214 = (v5321 ^ v5299)
  t215 = (v5336 * v5288)
  t216 = (v5343 ^ v3387)
  t217 = (v5365 - v5328)
  t218 = (v5379 - v5328)
  t219 = (v5381 - v5375)
  t220 = (v5397 + v5389)
  t221 = (v5411 ^ v5407)
  t222 = (v5413 * v5407)
  t223 = (v5424 >> 0x3c)
  t224 = (v5433 >> 0x20)
  t225 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
  t226 = (v5442 ^ v5420)
  t227 = (v5449 * v5407)
  t228 = (v5456 ^ v3795)
  t229 = (v5399 * v3909)
  t230 = (v5375 + v5478)
  t231 = (v5482 + v5328)
  t232 = (v5492 - v5328)
  t233 = (v5494 - v5375)
  t234 = (v5502 - v5478)
  t235 = (v5518 - v5484)
  t236 = (v5510 - v5530)
  t237 = (v5542 + v5534)
  t238 = (v5484 + v5014)
  t239 = (v5552 + v5530)
  t240 = (v5544 * v5568)
  t241 = (v5560 + v5574)
  t242 = (v5576 + v5570)
  t243 = (v5625 ^ v5409)
  t244 = (v5653 * v5655)
  t245 = (v5655 - v5651)
  t246 = (v5682 | v5243)
  t247 = (v5684 * v5661)
  t248 = (v5702 + v5669)
  t249 = (v5657 - v5732)
  t250 = (v5734 * v5742)
  t251 = -(v5732)
  t252 = (v5732 + v5744)
  t253 = (v5748 - v5744)
  t254 = (v5744 + v5702)
  t255 = (v5661 - v5772)
  t256 = (v5756 + v5788)
  t257 = (v5780 - v5788)
  t258 = (v5800 * v5568)
  t259 = (v5808 + v5792)
  t260 = (v5831 * v5833)
  t261 = (v5839 * v5835)
  t262 = (v5845 * v5835)
  t263 = (v5841 + v5833)
  t264 = (v5859 - v5833)
  t265 = zext<?>(v5873)
  t266 = zext<?>(v5876)
  t267 = zext<?>(v5884)
  t268 = zext<?>(v5893)
  t269 = zext<?>(v5898)
  t270 = zext<?>(v5906)
  t271 = zext<?>(v5915)
  t272 = zext<?>(v5918)
  t273 = zext<?>(v5929)
  t274 = (v5871 >> 0x1c)
  t275 = (v5944 >> 0x1b)
  t276 = zext<?>(v5953)
  t277 = concat(0x0, ((v5970 == 1) ? 0x1 : 0x0))
  t278 = concat(0x0, (((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v6010)
  t280 = zext<?>(v6021)
  t281 = zext<?>(v6026)
  t282 = zext<?>(v6035)
  t283 = (v6036 << 0x1c)
  t284 = (v5930 | v6046)
  t285 = zext<?>(v6060)
  t286 = zext<?>(v6068)
  t287 = (v6076 >> 0x38)
  t288 = (v5927 >> 0x37)
  t289 = concat(extract<63:8>(v6085), (extract<7:0>(v6085) & 0x56))
  t290 = concat(extract<63:8>(v6011), ((v6104 == 1) ? 0x1 : 0x0))
  t291 = concat(0x0, (((v5970 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0)))
  t292 = concat(extract<63:8>(v6011), ((v6117 == 1) ? 0x1 : 0x0))
  t293 = concat(extract<63:8>(v6011), (((v6117 == 1) ? 0x1 : 0x0) | (((v5970 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0))))
  t294 = concat(extract<63:8>(v6061), (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v6142)
  t296 = zext<?>(v6150)
  t297 = concat(extract<63:8>(v6069), ((v6164 == 1) ? 0x1 : 0x0))
  t298 = concat(0x0, ((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)))
  t299 = concat(0x0, (((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) | (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, ((((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) | (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6085) & 0x56)))
  t301 = concat(extract<63:8>(v6011), ((((v6117 == 1) ? 0x1 : 0x0) | (((v5970 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6078)))
  t302 = concat(extract<63:8>(v6011), (((((v6117 == 1) ? 0x1 : 0x0) | (((v5970 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6078)) - ((((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) | (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6085) & 0x56))))
  t303 = concat(extract<63:8>(v6011), ((((((v6117 == 1) ? 0x1 : 0x0) | (((v5970 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6078)) - ((((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) | (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6085) & 0x56))) + 0xab))
  t304 = zext<?>(v6214)
  t305 = (v6215 << 0x38)
  t306 = (v6053 & v6224)
  t307 = (v6226 | v6217)
  t308 = (v5861 + v6233)
  t309 = (v5851 + v6250)
  t310 = (v5847 - v6250)
  t311 = (v6262 * v6270)
  t312 = (v6272 + v6254)
  t313 = (v6322 - v6233)
  t314 = (v6324 * v6304)
  t315 = (v6332 + v6233)
  t316 = (v6344 | v3582)
  t317 = (v6270 | v6248)
  t318 = concat(extract<63:8>(v6353), 0x0)
  t319 = (v6346 | v3453)
  t320 = concat(extract<63:8>(v6384), ((v6389 == 0) ? 0x1 : 0x0))
  t321 = concat(extract<63:8>(v6384), (((v6389 == 0) ? 0x1 : 0x0) & 0x68))
  t322 = zext<?>(v6408)
  t323 = (v6409 | v6360)
  t324 = (v6418 * v6411)
  t325 = (v6424 + v6420)
  t326 = (v6426 * v4351)
  t327 = zext<?>(v6444)
  t328 = zext<?>(v6452)
  t329 = zext<?>(v6465)
  t330 = zext<?>(v6468)
  t331 = zext<?>(v6476)
  t332 = (v6500 >> 0x1c)
  t333 = zext<?>(v6509)
  t334 = zext<?>(v6512)
  t335 = zext<?>(v6520)
  t336 = zext<?>(v6523)
  t337 = concat(0x0, (((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v6575)
  t339 = zext<?>(v6591)
  t340 = zext<?>(v6600)
  t341 = (v6592 << 0x1c)
  t342 = (v6442 >> 0x38)
  t343 = concat(0x0, extract<7:0>(v6629))
  t344 = concat(extract<63:8>(v6513), 0x0)
  t345 = concat(extract<63:8>(v6608), 0x1)
  t346 = concat(0x7fff001fee, (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v6761)
  t348 = zext<?>(v6770)
  t349 = concat(extract<63:8>(v6771), ((v6784 == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, ((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)))
  t351 = concat(0x0, (((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0)))
  t352 = concat(0x0, ((((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6629)))
  t353 = concat(0x0, (extract<7:0>(v6629) - ((((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6629))))
  t354 = (v6615 & v6834)
  t355 = zext<?>(v6844)
  t356 = (v6845 << 0x38)
  t357 = (v6836 | v6847)
  t358 = (v6861 - v6854)
  t359 = (v6863 * v6304)
  t360 = (v6871 + v6854)
  t361 = (v6934 * v6976)
  t362 = (v6960 - v6978)
  t363 = (v6982 * v6990)
  t364 = (v6968 - v6978)
  t365 = (v6996 - v6992)
  t366 = (v7004 * v6353)
  t367 = (v7016 + v6978)
  t368 = (v7024 + v6992)
  t369 = (v7032 + v7012)
  t370 = (v7074 - v7072)
  t371 = (v7108 | v6976)
  t372 = (v7115 | v6990)
  t373 = (v7122 | v7129)
  t374 = (v7131 * v7076)
  t375 = (v7138 + v7072)
  t376 = (v7161 * v7163)
  t377 = (v7163 - v7169)
  t378 = (v7179 * v7171)
  t379 = (v7169 + v7181)
  t380 = (v7165 - v7185)
  t381 = (v7195 * v6990)
  t382 = -(v7185)
  t383 = (v7185 + v7203)
  t384 = (v7209 - v7203)
  t385 = (v7203 + v7193)
  t386 = (v7171 - v7233)
  t387 = (v7217 + v7249)
  t388 = (v7241 - v7249)
  t389 = (v7261 * v7129)
  t390 = (v7269 + v7253)
  t391 = (v7296 * v6976)
  t392 = (v7308 - v7304)
  t393 = (v7318 + v7304)
  t394 = (v7330 - v7322)
  t395 = (v7340 + v7332)
  t396 = (v7342 * v3909)
  t397 = (v7354 - v7322)
  t398 = (v7356 - v7350)
  t399 = (v7374 + v7372)
  t400 = (v7322 + v7294)
  t401 = (v7384 + v7350)
  t402 = (v7400 + v7392)
  t403 = (v7376 * v7129)
  t404 = (v7402 + v7410)
  t405 = (v7435 + v5200)
  t406 = (v7466 * v6976)
  t407 = (v7464 - v7474)
  t408 = (v7486 + v7478)
  t409 = (v7488 * v6990)
  t410 = (v7478 - v7496)
  t411 = (v7508 + v7500)
  t412 = (v7500 - v7518)
  t413 = (v7530 + v7522)
  t414 = (v7532 + 0x3b78f)
  t415 = (v7540 * v7129)
  t416 = (v7552 + v7474)
  t417 = (v7560 + v7496)
  t418 = (v7568 + v7518)
  t419 = (v7576 + v7548)
  t420 = (v7592 + v7584)
  t421 = (v7594 + v6696)
  t422 = (v7776 * v7774)
  t423 = (v7782 >> 0x20)
  t424 = (v7791 >> 0x3c)
  t425 = (v7784 >> (zext<64>(extract<7:0>(v7793)) & 0x3f))
  t426 = (v7800 ^ v7778)
  t427 = (v7809 * v7774)
  t428 = (v7816 ^ v7770)
  t429 = (v7772 << 0x30)
  t430 = (v7827 | v7666)
  t431 = (v7841 * v7820)
  t432 = -(v7843)
  t433 = (v7859 * v7820)
  t434 = (v7865 ^ v7770)
  t435 = (v7867 ^ v7861)
  t436 = (v7881 * v7820)
  t437 = (v7887 - v7883)
  t438 = extract<63:56>(v2048)
  t439 = extract<55:48>(v2048)
  t440 = extract<47:40>(v2048)
  t441 = extract<39:32>(v2048)
  t442 = extract<31:24>(v2048)
  t443 = extract<23:16>(v2048)
  t444 = extract<15:8>(v2048)
  t445 = extract<63:56>(v2050)
  t446 = extract<55:48>(v2050)
  t447 = extract<47:40>(v2050)
  t448 = extract<39:32>(v2050)
  t449 = extract<31:24>(v2050)
  t450 = extract<23:16>(v2050)
  t451 = extract<15:8>(v2050)
  t452 = extract<63:56>(v2054)
  t453 = extract<55:48>(v2054)
  t454 = extract<47:40>(v2054)
  t455 = extract<39:32>(v2054)
  t456 = extract<31:24>(v2054)
  t457 = extract<23:16>(v2054)
  t458 = extract<15:8>(v2054)
  t459 = extract<63:56>(v2058)
  t460 = extract<55:48>(v2058)
  t461 = extract<47:40>(v2058)
  t462 = extract<39:32>(v2058)
  t463 = extract<31:24>(v2058)
  t464 = extract<23:16>(v2058)
  t465 = extract<15:8>(v2058)
  t466 = extract<63:56>(v2056)
  t467 = extract<55:48>(v2056)
  t468 = extract<47:40>(v2056)
  t469 = extract<39:32>(v2056)
  t470 = extract<31:24>(v2056)
  t471 = extract<23:16>(v2056)
  t472 = extract<15:8>(v2056)
  t473 = extract<63:56>(v2051)
  t474 = extract<55:48>(v2051)
  t475 = extract<47:40>(v2051)
  t476 = extract<39:32>(v2051)
  t477 = extract<31:24>(v2051)
  t478 = extract<23:16>(v2051)
  t479 = extract<15:8>(v2051)
  t480 = extract<63:56>(v2053)
  t481 = extract<55:48>(v2053)
  t482 = extract<47:40>(v2053)
  t483 = extract<39:32>(v2053)
  t484 = extract<31:24>(v2053)
  t485 = extract<23:16>(v2053)
  t486 = extract<15:8>(v2053)
  t487 = extract<63:56>(v2055)
  t488 = extract<55:48>(v2055)
  t489 = extract<47:40>(v2055)
  t490 = extract<39:32>(v2055)
  t491 = extract<31:24>(v2055)
  t492 = extract<23:16>(v2055)
  t493 = extract<15:8>(v2055)
  t494 = extract<63:56>(v2057)
  t495 = extract<55:48>(v2057)
  t496 = extract<47:40>(v2057)
  t497 = extract<39:32>(v2057)
  t498 = extract<31:24>(v2057)
  t499 = extract<23:16>(v2057)
  t500 = extract<15:8>(v2057)
  t501 = extract<63:56>(v2403)
  t502 = extract<55:48>(v2403)
  t503 = extract<47:40>(v2403)
  t504 = extract<39:32>(v2403)
  t505 = extract<31:24>(v2403)
  t506 = extract<23:16>(v2403)
  t507 = extract<15:8>(v2403)
  t508 = extract<63:56>(v2059)
  t509 = extract<55:48>(v2059)
  t510 = extract<47:40>(v2059)
  t511 = extract<39:32>(v2059)
  t512 = extract<31:24>(v2059)
  t513 = extract<23:16>(v2059)
  t514 = extract<15:8>(v2059)
  t515 = extract<63:56>(v2049)
  t516 = extract<55:48>(v2049)
  t517 = extract<47:40>(v2049)
  t518 = extract<39:32>(v2049)
  t519 = extract<31:24>(v2049)
  t520 = extract<23:16>(v2049)
  t521 = extract<15:8>(v2049)
  t522 = extract<63:56>(v3015)
  t523 = extract<55:48>(v3015)
  t524 = extract<47:40>(v3015)
  t525 = extract<39:32>(v3015)
  t526 = extract<31:24>(v3015)
  t527 = extract<23:16>(v3015)
  t528 = extract<15:8>(v3015)
  t529 = extract<63:56>(v3100)
  t530 = extract<55:48>(v3100)
  t531 = extract<47:40>(v3100)
  t532 = extract<39:32>(v3100)
  t533 = extract<31:24>(v3100)
  t534 = extract<23:16>(v3100)
  t535 = extract<15:8>(v3100)
  t536 = extract<63:56>(v3453)
  t537 = extract<55:48>(v3453)
  t538 = extract<47:40>(v3453)
  t539 = extract<39:32>(v3453)
  t540 = extract<31:24>(v3453)
  t541 = extract<23:16>(v3453)
  t542 = extract<15:8>(v3453)
  t543 = extract<63:56>(v3395)
  t544 = extract<55:48>(v3395)
  t545 = extract<47:40>(v3395)
  t546 = extract<39:32>(v3395)
  t547 = extract<31:24>(v3395)
  t548 = extract<23:16>(v3395)
  t549 = extract<15:8>(v3395)
  t550 = extract<63:56>(v3582)
  t551 = extract<55:48>(v3582)
  t552 = extract<47:40>(v3582)
  t553 = extract<39:32>(v3582)
  t554 = extract<31:24>(v3582)
  t555 = extract<23:16>(v3582)
  t556 = extract<15:8>(v3582)
  t557 = extract<63:56>(v3620)
  t558 = extract<55:48>(v3620)
  t559 = extract<47:40>(v3620)
  t560 = extract<39:32>(v3620)
  t561 = extract<31:24>(v3620)
  t562 = extract<23:16>(v3620)
  t563 = extract<15:8>(v3620)
  t564 = (extract<31:0>(v3323) & 0x1)
  t565 = extract<63:56>(v3639)
  t566 = extract<55:48>(v3639)
  t567 = extract<47:40>(v3639)
  t568 = extract<39:32>(v3639)
  t569 = extract<31:24>(v3638)
  t570 = extract<23:16>(v3638)
  t571 = extract<15:8>(v3638)
  t572 = extract<63:56>(v3699)
  t573 = extract<55:48>(v3699)
  t574 = extract<47:40>(v3699)
  t575 = extract<39:32>(v3699)
  t576 = extract<31:24>(v3699)
  t577 = extract<23:16>(v3699)
  t578 = extract<15:8>(v3699)
  t579 = extract<63:56>(v3795)
  t580 = extract<55:48>(v3795)
  t581 = extract<47:40>(v3795)
  t582 = extract<39:32>(v3795)
  t583 = extract<31:24>(v3795)
  t584 = extract<23:16>(v3795)
  t585 = extract<15:8>(v3795)
  t586 = (extract<31:0>(v3691) & 0x1)
  t587 = extract<63:56>(v3909)
  t588 = extract<55:48>(v3909)
  t589 = extract<47:40>(v3909)
  t590 = extract<39:32>(v3909)
  t591 = extract<31:24>(v3908)
  t592 = extract<23:16>(v3908)
  t593 = extract<15:8>(v3908)
  t594 = (v4005 - v4012)
  t595 = (((v3943 == 1) ? 0x1 : 0x0) & 0x1)
  t596 = zext<?>(v4026)
  t597 = (extract<31:0>(v4024) & v4027)
  t598 = extract<63:56>(v4031)
  t599 = extract<55:48>(v4031)
  t600 = extract<47:40>(v4031)
  t601 = extract<39:32>(v4031)
  t602 = extract<31:24>(v4030)
  t603 = extract<23:16>(v4030)
  t604 = extract<15:8>(v4030)
  t605 = extract<63:56>(v4064)
  t606 = extract<55:48>(v4064)
  t607 = extract<47:40>(v4064)
  t608 = extract<39:32>(v4064)
  t609 = extract<31:24>(v4064)
  t610 = extract<23:16>(v4064)
  t611 = extract<15:8>(v4064)
  t612 = extract<63:56>(v4196)
  t613 = extract<55:48>(v4196)
  t614 = extract<47:40>(v4196)
  t615 = extract<39:32>(v4196)
  t616 = extract<31:24>(v4196)
  t617 = extract<23:16>(v4196)
  t618 = extract<15:8>(v4196)
  t619 = extract<31:0>((0x68 + v4234))
  t620 = (v4236 & 0x1fffffff)
  t621 = (v4239 - 0x68)
  t622 = (extract<31:0>(v4249) + extract<31:0>(v4271))
  t623 = (v4273 & 0x1fffffff)
  t624 = ((((v4265 == 1) ? 0x1 : 0x0) & ((v4312 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4300))
  t625 = zext<?>(v4340)
  t626 = (v4988 - v4995)
  t627 = extract<63:56>(v5027)
  t628 = extract<55:48>(v5027)
  t629 = extract<47:40>(v5027)
  t630 = extract<39:32>(v5027)
  t631 = extract<31:24>(v5027)
  t632 = extract<23:16>(v5027)
  t633 = extract<15:8>(v5027)
  t634 = extract<63:56>(v5040)
  t635 = extract<55:48>(v5040)
  t636 = extract<47:40>(v5040)
  t637 = extract<39:32>(v5040)
  t638 = extract<31:24>(v5040)
  t639 = extract<23:16>(v5040)
  t640 = extract<15:8>(v5040)
  t641 = extract<63:56>(v5053)
  t642 = extract<55:48>(v5053)
  t643 = extract<47:40>(v5053)
  t644 = extract<39:32>(v5053)
  t645 = extract<31:24>(v5053)
  t646 = extract<23:16>(v5053)
  t647 = extract<15:8>(v5053)
  t648 = extract<63:56>(v5079)
  t649 = extract<55:48>(v5079)
  t650 = extract<47:40>(v5079)
  t651 = extract<39:32>(v5079)
  t652 = extract<31:24>(v5079)
  t653 = extract<23:16>(v5079)
  t654 = extract<15:8>(v5079)
  t655 = extract<63:56>(v5092)
  t656 = extract<55:48>(v5092)
  t657 = extract<47:40>(v5092)
  t658 = extract<39:32>(v5092)
  t659 = extract<31:24>(v5092)
  t660 = extract<23:16>(v5092)
  t661 = extract<15:8>(v5092)
  t662 = (extract<31:0>(v5135) & extract<31:0>(v4933))
  t663 = extract<63:56>(v5200)
  t664 = extract<55:48>(v5200)
  t665 = extract<47:40>(v5200)
  t666 = extract<39:32>(v5200)
  t667 = extract<31:24>(v5200)
  t668 = extract<23:16>(v5200)
  t669 = extract<15:8>(v5200)
  t670 = extract<63:56>(v5347)
  t671 = extract<55:48>(v5347)
  t672 = extract<47:40>(v5347)
  t673 = extract<39:32>(v5347)
  t674 = extract<31:24>(v5347)
  t675 = extract<23:16>(v5347)
  t676 = extract<15:8>(v5347)
  t677 = extract<63:56>(v5460)
  t678 = extract<55:48>(v5460)
  t679 = extract<47:40>(v5460)
  t680 = extract<39:32>(v5460)
  t681 = extract<31:24>(v5460)
  t682 = extract<23:16>(v5460)
  t683 = extract<15:8>(v5460)
  t684 = extract<63:56>(v5584)
  t685 = extract<55:48>(v5584)
  t686 = extract<47:40>(v5584)
  t687 = extract<39:32>(v5584)
  t688 = extract<31:24>(v5584)
  t689 = extract<23:16>(v5584)
  t690 = extract<15:8>(v5584)
  t691 = extract<63:56>(v5651)
  t692 = extract<55:48>(v5651)
  t693 = extract<47:40>(v5651)
  t694 = extract<39:32>(v5651)
  t695 = extract<31:24>(v5651)
  t696 = extract<23:16>(v5651)
  t697 = extract<15:8>(v5651)
  t698 = extract<63:56>(v5684)
  t699 = extract<55:48>(v5684)
  t700 = extract<47:40>(v5684)
  t701 = extract<39:32>(v5684)
  t702 = extract<31:24>(v5684)
  t703 = extract<23:16>(v5684)
  t704 = extract<15:8>(v5684)
  t705 = extract<63:56>(v5812)
  t706 = extract<55:48>(v5812)
  t707 = extract<47:40>(v5812)
  t708 = extract<39:32>(v5812)
  t709 = extract<31:24>(v5812)
  t710 = extract<23:16>(v5812)
  t711 = extract<15:8>(v5812)
  t712 = extract<31:0>(v5871)
  t713 = (v5873 & 0x2ec1fb0)
  t714 = (v5876 + v5876)
  t715 = extract<31:0>((v5869 + v5409))
  t716 = (v5893 & 0xfffffff)
  t717 = -(v5884)
  t718 = extract<31:0>((v5907 + v5409))
  t719 = (v5915 + 0x2ec1fb0)
  t720 = (v5918 & 0xfffffff)
  t721 = (extract<31:0>(v5946) & 0x58ae278)
  t722 = (v5898 - 0x2ec1fb0)
  t723 = (v5929 - v5898)
  t724 = (extract<31:0>(v5937) + extract<31:0>(v5976))
  t725 = extract<31:0>((v6011 + v6019))
  t726 = (v6021 - v5953)
  t727 = (v6026 - extract<31:0>(v5993))
  t728 = (v6021 & 0xfffffff)
  t729 = (v6035 & 0xfffffff)
  t730 = (v6010 & 0xfffffff)
  t731 = (v6060 - 0x2c5713c)
  t732 = (v6068 - v6060)
  t733 = (v5953 | extract<31:0>(v5993))
  t734 = -(v6142)
  t735 = (v6150 & 0xfffffff)
  t736 = ((((((v6117 == 1) ? 0x1 : 0x0) | (((v5970 == 1) ? 0x1 : 0x0) & ((v6104 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6078)) - ((((((~(v5987) & ~(v5991)) == 1) ? 0x1 : 0x0) & ((v6164 == 1) ? 0x1 : 0x0)) | (((~(v6134) & ~(v6138)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6085) & 0x56))) + 0xab)
  t737 = zext<?>(v6213)
  t738 = extract<63:56>(v6276)
  t739 = extract<55:48>(v6276)
  t740 = extract<47:40>(v6276)
  t741 = extract<39:32>(v6276)
  t742 = extract<31:24>(v6276)
  t743 = extract<23:16>(v6276)
  t744 = extract<15:8>(v6276)
  t745 = extract<63:56>(v6304)
  t746 = extract<55:48>(v6304)
  t747 = extract<47:40>(v6304)
  t748 = extract<39:32>(v6304)
  t749 = extract<63:56>(v6353)
  t750 = extract<55:48>(v6353)
  t751 = extract<47:40>(v6353)
  t752 = extract<39:32>(v6353)
  t753 = extract<31:24>(v6353)
  t754 = extract<23:16>(v6353)
  t755 = extract<15:8>(v6353)
  t756 = (((v6389 == 0) ? 0x1 : 0x0) & 0x68)
  t757 = zext<?>(v6407)
  t758 = extract<31:0>(v6442)
  t759 = (v6465 & 0xfffffff)
  t760 = (v6452 & 0xfffffff)
  t761 = extract<31:0>(v6502)
  t762 = (v6509 & 0xfffffff)
  t763 = -(v6476)
  t764 = (v6520 & 0xfffffff)
  t765 = -(extract<31:0>(v6563))
  t766 = (0xfffffff & v6591)
  t767 = (v6600 - v6575)
  t768 = extract<63:56>(v6696)
  t769 = extract<55:48>(v6696)
  t770 = extract<47:40>(v6696)
  t771 = extract<39:32>(v6696)
  t772 = extract<31:24>(v6696)
  t773 = extract<23:16>(v6696)
  t774 = extract<15:8>(v6696)
  t775 = extract<63:56>(v6709)
  t776 = extract<55:48>(v6709)
  t777 = extract<47:40>(v6709)
  t778 = extract<39:32>(v6709)
  t779 = extract<31:24>(v6709)
  t780 = extract<23:16>(v6709)
  t781 = extract<15:8>(v6709)
  t782 = extract<63:56>(v6722)
  t783 = extract<55:48>(v6722)
  t784 = extract<47:40>(v6722)
  t785 = extract<39:32>(v6722)
  t786 = extract<31:24>(v6722)
  t787 = extract<23:16>(v6722)
  t788 = extract<15:8>(v6722)
  t789 = extract<63:56>(v6336)
  t790 = extract<55:48>(v6336)
  t791 = extract<47:40>(v6336)
  t792 = extract<39:32>(v6336)
  t793 = extract<31:24>(v6336)
  t794 = extract<23:16>(v6336)
  t795 = extract<15:8>(v6336)
  t796 = extract<63:56>(v6434)
  t797 = extract<55:48>(v6434)
  t798 = extract<47:40>(v6434)
  t799 = extract<39:32>(v6434)
  t800 = extract<31:24>(v6434)
  t801 = extract<23:16>(v6434)
  t802 = extract<15:8>(v6434)
  t803 = (v6523 + extract<31:0>(v6563))
  t804 = -(v6761)
  t805 = (v6770 & 0xfffffff)
  t806 = (extract<7:0>(v6629) - ((((((~(v6557) & ~(v6561)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6688) & ~(v6692)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6629)))
  t807 = zext<?>(v6843)
  t808 = extract<63:56>(v6875)
  t809 = extract<55:48>(v6875)
  t810 = extract<47:40>(v6875)
  t811 = extract<39:32>(v6875)
  t812 = extract<31:24>(v6875)
  t813 = extract<23:16>(v6875)
  t814 = extract<15:8>(v6875)
  t815 = extract<63:56>(v7040)
  t816 = extract<55:48>(v7040)
  t817 = extract<47:40>(v7040)
  t818 = extract<39:32>(v7040)
  t819 = extract<31:24>(v7040)
  t820 = extract<23:16>(v7040)
  t821 = extract<15:8>(v7040)
  t822 = extract<63:56>(v7059)
  t823 = extract<55:48>(v7059)
  t824 = extract<47:40>(v7059)
  t825 = extract<39:32>(v7059)
  t826 = extract<31:24>(v7059)
  t827 = extract<23:16>(v7059)
  t828 = extract<15:8>(v7059)
  t829 = extract<63:56>(v7142)
  t830 = extract<55:48>(v7142)
  t831 = extract<47:40>(v7142)
  t832 = extract<39:32>(v7142)
  t833 = extract<31:24>(v7142)
  t834 = extract<23:16>(v7142)
  t835 = extract<15:8>(v7142)
  t836 = extract<63:56>(v7273)
  t837 = extract<55:48>(v7273)
  t838 = extract<47:40>(v7273)
  t839 = extract<39:32>(v7273)
  t840 = extract<31:24>(v7273)
  t841 = extract<23:16>(v7273)
  t842 = extract<15:8>(v7273)
  t843 = extract<63:56>(v7414)
  t844 = extract<55:48>(v7414)
  t845 = extract<47:40>(v7414)
  t846 = extract<39:32>(v7414)
  t847 = extract<31:24>(v7414)
  t848 = extract<23:16>(v7414)
  t849 = extract<15:8>(v7414)
  t850 = extract<63:56>(v7443)
  t851 = extract<55:48>(v7443)
  t852 = extract<47:40>(v7443)
  t853 = extract<39:32>(v7443)
  t854 = extract<31:24>(v7443)
  t855 = extract<23:16>(v7443)
  t856 = extract<15:8>(v7443)
  t857 = extract<63:56>(v7648)
  t858 = extract<55:48>(v7648)
  t859 = extract<47:40>(v7648)
  t860 = extract<39:32>(v7648)
  t861 = extract<31:24>(v7648)
  t862 = extract<23:16>(v7648)
  t863 = extract<15:8>(v7648)
  t864 = extract<63:56>(v7656)
  t865 = extract<55:48>(v7656)
  t866 = extract<47:40>(v7656)
  t867 = extract<39:32>(v7656)
  t868 = extract<31:24>(v7656)
  t869 = extract<23:16>(v7656)
  t870 = extract<15:8>(v7656)
  t871 = extract<63:56>(v7688)
  t872 = extract<55:48>(v7688)
  t873 = extract<47:40>(v7688)
  t874 = extract<39:32>(v7688)
  t875 = extract<31:24>(v7688)
  t876 = extract<23:16>(v7688)
  t877 = extract<15:8>(v7688)
  t878 = extract<63:56>(v7686)
  t879 = extract<55:48>(v7686)
  t880 = extract<47:40>(v7686)
  t881 = extract<39:32>(v7686)
  t882 = extract<31:24>(v7686)
  t883 = extract<23:16>(v7686)
  t884 = extract<15:8>(v7686)
  t885 = extract<7:0>(v7834)
  t886 = (0x2 * extract<7:0>(v7834))
  t887 = (0x3 * extract<7:0>(v7834))
  t888 = (0x4 * extract<7:0>(v7834))
  t889 = (0x5 * extract<7:0>(v7834))
  t890 = (0x6 * extract<7:0>(v7834))
  t891 = (0x7 * extract<7:0>(v7834))
  t892 = (0x8 * extract<7:0>(v7834))
  t893 = (0x9 * extract<7:0>(v7834))
  t894 = (0xa * extract<7:0>(v7834))
  t895 = (0xb * extract<7:0>(v7834))
  t896 = (0xc * extract<7:0>(v7834))
  t897 = (0xd * extract<7:0>(v7834))
  t898 = (0xe * extract<7:0>(v7834))
  t899 = (0xf * extract<7:0>(v7834))
  t900 = (0x10 * extract<7:0>(v7834))
  t901 = (0x11 * extract<7:0>(v7834))
  t902 = (0x12 * extract<7:0>(v7834))
  t903 = (0x13 * extract<7:0>(v7834))
  t904 = (0x14 * extract<7:0>(v7834))
  t905 = (0x15 * extract<7:0>(v7834))
  t906 = (0x16 * extract<7:0>(v7834))
  t907 = (0x17 * extract<7:0>(v7834))
  t908 = (0x18 * extract<7:0>(v7834))
  t909 = (0x19 * extract<7:0>(v7834))
  t910 = (0x1a * extract<7:0>(v7834))
  t911 = (0x1b * extract<7:0>(v7834))
  t912 = (0x1c * extract<7:0>(v7834))
  t913 = (0x1d * extract<7:0>(v7834))
  t914 = (0x1e * extract<7:0>(v7834))
  t915 = (0x1f * extract<7:0>(v7834))
  t916 = (0x20 * extract<7:0>(v7834))
  t917 = (0x21 * extract<7:0>(v7834))
  t918 = (0x22 * extract<7:0>(v7834))
  t919 = (0x23 * extract<7:0>(v7834))
  t920 = (0x24 * extract<7:0>(v7834))
  t921 = (0x25 * extract<7:0>(v7834))
  t922 = (0x26 * extract<7:0>(v7834))
  t923 = (0x27 * extract<7:0>(v7834))
  t924 = (0x28 * extract<7:0>(v7834))
  t925 = (0x29 * extract<7:0>(v7834))
  t926 = (0x2a * extract<7:0>(v7834))
  t927 = (0x2b * extract<7:0>(v7834))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cdac24: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e3f120: mov rbp, rsp
    rbp = v2770;

    // 0x141e3f12a: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141e3f132: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141e3f162: mov rdx, rcx
    rdx = v2843;

    // 0x141e3f169: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141e3f1a3: imul rax, rdx
    rax = v2911;

    // 0x141e3f1f7: mov rdx, rdi
    rdx = v2792;

    // 0x141e3f1fa: xor rdi, rsi
    rdi = t1;

    // 0x141e3f1fd: imul rdi, rsi
    rdi = t2;

    // 0x141e3f201: mov rcx, rdi
    rcx = v3024;

    // 0x141e3f204: shr rcx, 0x3c
    rcx = t3;

    // 0x141e3f208: mov rax, rdi
    rax = v3024;

    // 0x141e3f20b: shr rax, 0x20
    rax = t4;

    // 0x141e3f20f: shr rax, cl
    rax = t5;

    // 0x141e3f21c: mov r10, rdx
    r10 = v3015;

    // 0x141e3f21f: xor r10, r8
    r10 = t6;

    // 0x141e3f222: imul r10, r8
    r10 = t7;

    // 0x141e3f226: mov rcx, r10
    rcx = v3064;

    // 0x141e3f229: shr rcx, 0x3c
    rcx = t8;

    // 0x141e3f22d: mov rbx, r10
    rbx = v3064;

    // 0x141e3f230: shr rbx, 0x20
    rbx = t9;

    // 0x141e3f234: shr rbx, cl
    rbx = t10;

    // 0x141e3f237: xor rax, rdi
    rax = t11;

    // 0x141e3f23a: imul rax, rsi
    rax = t12;

    // 0x141e3f23e: xor rbx, r10
    rbx = t13;

    // 0x141e3f241: imul rbx, r8
    rbx = t14;

    // 0x141e3f245: xor rbx, rax
    rbx = t15;

    // 0x141e3f252: xor rsi, rbx
    rsi = t16;

    // 0x141e3f266: mov r8, rdx
    r8 = v3015;

    // 0x141e3f269: xor r8, rdi
    r8 = t17;

    // 0x141e3f26c: imul r8, rdi
    r8 = t18;

    // 0x141e3f270: mov rcx, r8
    rcx = v3153;

    // 0x141e3f273: shr rcx, 0x3c
    rcx = t19;

    // 0x141e3f277: mov r10, r8
    r10 = v3153;

    // 0x141e3f27a: shr r10, 0x20
    r10 = t20;

    // 0x141e3f27e: shr r10, cl
    r10 = t21;

    // 0x141e3f281: xor r10, r8
    r10 = t22;

    // 0x141e3f284: imul r10, rdi
    r10 = t23;

    // 0x141e3f288: xor r10, rax
    r10 = t24;

    // 0x141e3f299: xor rdi, r10
    rdi = t25;

    // 0x141e3f2a6: mov r10, rdx
    r10 = v3015;

    // 0x141e3f2a9: xor r10, r8
    r10 = t26;

    // 0x141e3f2ac: imul r10, r8
    r10 = t27;

    // 0x141e3f2b0: mov rcx, r10
    rcx = v3231;

    // 0x141e3f2b3: shr rcx, 0x3c
    rcx = t28;

    // 0x141e3f2b7: mov rbx, r10
    rbx = v3231;

    // 0x141e3f2ba: shr rbx, 0x20
    rbx = t29;

    // 0x141e3f2be: shr rbx, cl
    rbx = t30;

    // 0x141e3f2c1: or rdi, rsi
    rdi = t31;

    // 0x141e3f2c4: xor rbx, r10
    rbx = t32;

    // 0x141e3f2c7: imul rbx, r8
    rbx = t33;

    // 0x141e3f2cb: xor rbx, rax
    rbx = t34;

    // 0x141e3f2d8: xor rcx, rbx
    rcx = t35;

    // 0x141e3f2e5: or rcx, rdi
    rcx = t36;

    // 0x141e3f2e8: sete al
    rax = t37;

    // 0x141e3f2eb: mov rdi, rax
    rdi = v3321;

    // 0x141e3f2ee: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141e3f2f3: mov r10, r12
    r10 = v2673;

    // 0x141e3f304: mov r8, rax
    r8 = v3325;

    // 0x141e3f307: xor r8, rsi
    r8 = t38;

    // 0x141e3f30a: imul r8, rsi
    r8 = t39;

    // 0x141e3f30e: mov rcx, r8
    rcx = v3351;

    // 0x141e3f311: shr rcx, 0x3c
    rcx = t40;

    // 0x141e3f315: mov r13, r8
    r13 = v3351;

    // 0x141e3f318: shr r13, 0x20
    r13 = t41;

    // 0x141e3f31c: shr r13, cl
    r13 = t42;

    // 0x141e3f31f: xor r13, r8
    r13 = t43;

    // 0x141e3f322: imul r13, rsi
    r13 = t44;

    // 0x141e3f330: mov r8, rax
    r8 = v3325;

    // 0x141e3f333: mov rdx, rax
    rdx = v3325;

    // 0x141e3f336: xor r8, rsi
    r8 = t45;

    // 0x141e3f339: imul r8, rsi
    r8 = t46;

    // 0x141e3f33d: mov rcx, r8
    rcx = v3404;

    // 0x141e3f340: shr rcx, 0x3c
    rcx = t47;

    // 0x141e3f344: mov rbx, r8
    rbx = v3404;

    // 0x141e3f347: shr rbx, 0x20
    rbx = t48;

    // 0x141e3f34b: shr rbx, cl
    rbx = t49;

    // 0x141e3f34e: xor rbx, r8
    rbx = t50;

    // 0x141e3f351: imul rbx, rsi
    rbx = t51;

    // 0x141e3f355: xor rbx, r13
    rbx = t52;

    // 0x141e3f362: xor rax, rbx
    rax = t53;

    // 0x141e3f376: mov rbx, rdx
    rbx = v3395;

    // 0x141e3f37d: xor rbx, r8
    rbx = t54;

    // 0x141e3f380: imul rbx, r8
    rbx = t55;

    // 0x141e3f384: mov rcx, rbx
    rcx = v3493;

    // 0x141e3f387: shr rcx, 0x3c
    rcx = t56;

    // 0x141e3f38b: mov rsi, rbx
    rsi = v3493;

    // 0x141e3f38e: shr rsi, 0x20
    rsi = t57;

    // 0x141e3f392: shr rsi, cl
    rsi = t58;

    // 0x141e3f395: xor rsi, rbx
    rsi = t59;

    // 0x141e3f398: imul rsi, r8
    rsi = t60;

    // 0x141e3f39c: xor rsi, r13
    rsi = t61;

    // 0x141e3f3a9: mov rbx, rdx
    rbx = v3395;

    // 0x141e3f3ac: xor rbx, r8
    rbx = t62;

    // 0x141e3f3af: imul rbx, r8
    rbx = t63;

    // 0x141e3f3b3: mov rcx, rbx
    rcx = v3551;

    // 0x141e3f3b6: shr rcx, 0x3c
    rcx = t64;

    // 0x141e3f3ba: mov r14, rbx
    r14 = v3551;

    // 0x141e3f3bd: shr r14, 0x20
    r14 = t65;

    // 0x141e3f3c1: shr r14, cl
    r14 = t66;

    // 0x141e3f3ce: xor rcx, rsi
    rcx = t67;

    // 0x141e3f3d8: xor r14, rbx
    r14 = t68;

    // 0x141e3f3db: imul r14, r8
    r14 = t69;

    // 0x141e3f3df: xor r14, r13
    r14 = t70;

    // 0x141e3f3ec: xor rdx, r14
    rdx = t71;

    // 0x141e3f3f6: and edi, r9d
    rdi = t72;

    // 0x141e3f3fd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3000;

    // 0x141e3f407: or rcx, rax
    rcx = t73;

    // 0x141e3f40c: or rcx, rdx
    rcx = t74;

    // 0x141e3f40f: sete al
    rax = t75;

    // 0x141e3f412: mov rdx, rax
    rdx = v3689;

    // 0x141e3f415: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x141e3f426: mov r14, rax
    r14 = v3693;

    // 0x141e3f429: mov rsi, rax
    rsi = v3693;

    // 0x141e3f42c: xor r14, rbx
    r14 = t76;

    // 0x141e3f42f: imul r14, rbx
    r14 = t77;

    // 0x141e3f433: mov rcx, r14
    rcx = v3708;

    // 0x141e3f436: shr rcx, 0x3c
    rcx = t78;

    // 0x141e3f43a: mov r8, r14
    r8 = v3708;

    // 0x141e3f43d: shr r8, 0x20
    r8 = t79;

    // 0x141e3f441: shr r8, cl
    r8 = t80;

    // 0x141e3f444: xor r8, r14
    r8 = t81;

    // 0x141e3f451: mov r14, rsi
    r14 = v3699;

    // 0x141e3f454: xor r14, rax
    r14 = t82;

    // 0x141e3f457: imul r14, rax
    r14 = t83;

    // 0x141e3f45b: mov rcx, r14
    rcx = v3755;

    // 0x141e3f45e: shr rcx, 0x3c
    rcx = t84;

    // 0x141e3f462: mov r9, r14
    r9 = v3755;

    // 0x141e3f465: shr r9, 0x20
    r9 = t85;

    // 0x141e3f469: shr r9, cl
    r9 = t86;

    // 0x141e3f46c: imul r8, rbx
    r8 = t87;

    // 0x141e3f470: xor r9, r14
    r9 = t88;

    // 0x141e3f473: imul r9, rax
    r9 = t89;

    // 0x141e3f477: xor r8, r9
    r8 = t90;

    // 0x141e3f484: mov rbx, rsi
    rbx = v3699;

    // 0x141e3f487: mov r10, rsi
    r10 = v3699;

    // 0x141e3f491: xor rbx, rax
    rbx = t91;

    // 0x141e3f494: imul rbx, rax
    rbx = t92;

    // 0x141e3f498: mov rcx, rbx
    rcx = v3830;

    // 0x141e3f49b: shr rcx, 0x3c
    rcx = t93;

    // 0x141e3f49f: mov r14, rbx
    r14 = v3830;

    // 0x141e3f4a2: shr r14, 0x20
    r14 = t94;

    // 0x141e3f4a6: shr r14, cl
    r14 = t95;

    // 0x141e3f4b3: xor rcx, r8
    rcx = t96;

    // 0x141e3f4b6: xor r14, rbx
    r14 = t97;

    // 0x141e3f4b9: imul r14, rax
    r14 = t98;

    // 0x141e3f4bd: xor r14, r9
    r14 = t99;

    // 0x141e3f4c0: mov rsi, r9
    rsi = v3795;

    // 0x141e3f4d1: xor rax, r14
    rax = t100;

    // 0x141e3f4d4: and edx, edi
    rdx = t101;

    // 0x141e3f4e0: mov r9, qword ptr [rbp - 0x50]
    r9 = v2843;

    // 0x141e3f4e7: or rax, rcx
    rax = t102;

    // 0x141e3f4ea: sete bl
    rbx = t103;

    // 0x141e3f4f7: mov rax, r10
    rax = v3810;

    // 0x141e3f4fa: xor rax, r8
    rax = t104;

    // 0x141e3f4fd: imul rax, r8
    rax = t105;

    // 0x141e3f501: mov rcx, rax
    rcx = v3958;

    // 0x141e3f504: shr rcx, 0x3c
    rcx = t106;

    // 0x141e3f508: mov r14, rax
    r14 = v3958;

    // 0x141e3f50b: shr r14, 0x20
    r14 = t107;

    // 0x141e3f50f: shr r14, cl
    r14 = t108;

    // 0x141e3f512: xor r14, rax
    r14 = t109;

    // 0x141e3f515: imul r14, r8
    r14 = t110;

    // 0x141e3f519: and bl, r9b
    rbx = t111;

    // 0x141e3f51c: xor r14, rsi
    r14 = t112;

    // 0x141e3f531: sete cl
    rcx = t113;

    // 0x141e3f534: movzx eax, bl
    rax = t114;

    // 0x141e3f537: and ecx, eax
    rcx = t115;

    // 0x141e3f539: mov rsi, rcx
    rsi = v4031;

    // 0x141e3f54b: or rdx, rcx
    rdx = t116;

    // 0x141e3f56a: or r15, rax
    r15 = v4095;

    // 0x141e3f575: or r15, rax
    r15 = v4120;

    // 0x141e3f578: or r15, qword ptr [rbp - 0x70]
    r15 = t117;

    // 0x141e3f57c: or r15, rdx
    r15 = t118;

    // 0x141e3f57f: or r15, rsi
    r15 = t119;

    // 0x141e3f58c: imul rax, r15
    rax = t120;

    // 0x141e3f59a: add rcx, rax
    rcx = t121;

    // 0x141e3f5ae: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x141e3f5b2: imul rcx, qword ptr [r10 + 0x100]
    rcx = t122;

    // 0x141e3f5cb: imul r14, r9
    r14 = v4213;

    // 0x141e3f5dc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3015;

    // 0x141e3f5e3: lea ecx, [rdi + 0x68]
    rcx = t123;

    // 0x141e3f5e6: and ecx, 0x1fffffff
    rcx = t124;

    // 0x141e3f5ec: mov rdx, rdi
    rdx = v4234;

    // 0x141e3f5ef: shr rdx, 0x1d
    rdx = t125;

    // 0x141e3f5f8: setb sil
    rsi = t126;

    // 0x141e3f5fc: add edx, esi
    rdx = t127;

    // 0x141e3f5fe: mov r8, rdx
    r8 = v4274;

    // 0x141e3f601: shl r8, 0x1d
    r8 = t128;

    // 0x141e3f605: or rcx, r8
    rcx = t129;

    // 0x141e3f608: mov r8, rdi
    r8 = v4234;

    // 0x141e3f60b: shr r8, 0x3a
    r8 = t130;

    // 0x141e3f615: sete dl
    rdx = t131;

    // 0x141e3f618: and sil, dl
    rsi = t132;

    // 0x141e3f61b: add sil, r8b
    rsi = t133;

    // 0x141e3f628: and r8, rcx
    r8 = t134;

    // 0x141e3f62b: movzx edx, sil
    rdx = t135;

    // 0x141e3f62f: shl rdx, 0x3a
    rdx = t136;

    // 0x141e3f633: mov rbx, qword ptr [r10 + 0xa8]
    rbx = v2315;

    // 0x141e3f64e: add r8, rcx
    r8 = t137;

    // 0x141e3f651: add r8, rdx
    r8 = t138;

    // 0x141e3f654: sub r8, rax
    r8 = t139;

    // 0x141e3f657: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2970;

    // 0x141e3f65b: imul r8, rsi
    r8 = v4390;

    // 0x141e3f67d: sub rcx, r8
    rcx = t140;

    // 0x141e3f680: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4436;

    // 0x141e3f685: add r8, rax
    r8 = t141;

    // 0x141e3f695: sub rax, r8
    rax = t142;

    // 0x141e3f698: sub rax, rcx
    rax = t143;

    // 0x141e3f6a5: add rdx, rax
    rdx = t144;

    // 0x141e3f6a8: add r8, rbx
    r8 = t145;

    // 0x141e3f6ab: add r8, rcx
    r8 = t146;

    // 0x141e3f6ae: imul rdx, r9
    rdx = v4483;

    // 0x141e3f6b2: add r8, rdx
    r8 = t147;

    // 0x141e3f6d6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2858;

    // 0x141e3f6f0: imul rdx, rsi
    rdx = v4568;

    // 0x141e3f714: imul rsi, r9
    rsi = v4607;

    // 0x141e3f73c: mov rax, qword ptr [rbp - 0x20]
    rax = v3395;

    // 0x141e3f740: mov rsi, rax
    rsi = v4666;

    // 0x141e3f743: xor rsi, r10
    rsi = t148;

    // 0x141e3f746: imul rsi, r10
    rsi = t149;

    // 0x141e3f74a: mov rcx, rsi
    rcx = v4677;

    // 0x141e3f74d: shr rcx, 0x3c
    rcx = t150;

    // 0x141e3f751: mov r9, rsi
    r9 = v4677;

    // 0x141e3f754: shr r9, 0x20
    r9 = t151;

    // 0x141e3f758: shr r9, cl
    r9 = t152;

    // 0x141e3f765: mov rbx, rax
    rbx = v4666;

    // 0x141e3f768: xor rbx, rdx
    rbx = t153;

    // 0x141e3f76b: imul rbx, rdx
    rbx = t154;

    // 0x141e3f76f: mov rcx, rbx
    rcx = v4717;

    // 0x141e3f772: shr rcx, 0x3c
    rcx = t155;

    // 0x141e3f776: mov r15, rbx
    r15 = v4717;

    // 0x141e3f779: shr r15, 0x20
    r15 = t156;

    // 0x141e3f77d: shr r15, cl
    r15 = t157;

    // 0x141e3f780: xor r9, rsi
    r9 = t158;

    // 0x141e3f783: imul r9, r10
    r9 = t159;

    // 0x141e3f787: xor r15, rbx
    r15 = t160;

    // 0x141e3f78a: imul r15, rdx
    r15 = t161;

    // 0x141e3f78e: xor r15, r9
    r15 = t162;

    // 0x141e3f79b: add r10, r15
    r10 = t163;

    // 0x141e3f7a8: mov rsi, rax
    rsi = v4666;

    // 0x141e3f7ab: xor rsi, rdx
    rsi = t164;

    // 0x141e3f7ae: imul rsi, rdx
    rsi = t165;

    // 0x141e3f7b2: mov rcx, rsi
    rcx = v4796;

    // 0x141e3f7b5: shr rcx, 0x3c
    rcx = t166;

    // 0x141e3f7b9: mov rbx, rsi
    rbx = v4796;

    // 0x141e3f7bc: shr rbx, 0x20
    rbx = t167;

    // 0x141e3f7c0: shr rbx, cl
    rbx = t168;

    // 0x141e3f7c3: xor rbx, rsi
    rbx = t169;

    // 0x141e3f7c6: imul rbx, rdx
    rbx = t170;

    // 0x141e3f7ca: xor rbx, r9
    rbx = t171;

    // 0x141e3f7d7: xor rdx, rbx
    rdx = t172;

    // 0x141e3f7e4: mov rbx, rax
    rbx = v4666;

    // 0x141e3f7e7: xor rbx, rsi
    rbx = t173;

    // 0x141e3f7ea: imul rbx, rsi
    rbx = t174;

    // 0x141e3f7ee: mov rcx, rbx
    rcx = v4863;

    // 0x141e3f7f1: shr rcx, 0x3c
    rcx = t175;

    // 0x141e3f7f5: mov r15, rbx
    r15 = v4863;

    // 0x141e3f7f8: shr r15, 0x20
    r15 = t176;

    // 0x141e3f7fc: shr r15, cl
    r15 = t177;

    // 0x141e3f7ff: xor r15, rbx
    r15 = t178;

    // 0x141e3f802: imul r15, rsi
    r15 = t179;

    // 0x141e3f806: xor r15, r9
    r15 = t180;

    // 0x141e3f813: xor rcx, r15
    rcx = t181;

    // 0x141e3f818: or rcx, rdx
    rcx = t182;

    // 0x141e3f81b: sete bl
    rbx = t183;

    // 0x141e3f828: mov rsi, rax
    rsi = v4666;

    // 0x141e3f82b: mov r12, rax
    r12 = v4666;

    // 0x141e3f82e: xor rsi, rdx
    rsi = t184;

    // 0x141e3f831: imul rsi, rdx
    rsi = t185;

    // 0x141e3f835: mov rcx, rsi
    rcx = v4948;

    // 0x141e3f838: shr rcx, 0x3c
    rcx = t186;

    // 0x141e3f83c: mov r15, rsi
    r15 = v4948;

    // 0x141e3f83f: shr r15, 0x20
    r15 = t187;

    // 0x141e3f843: shr r15, cl
    r15 = t188;

    // 0x141e3f846: xor r15, rsi
    r15 = t189;

    // 0x141e3f849: imul r15, rdx
    r15 = t190;

    // 0x141e3f84d: xor r15, r9
    r15 = t191;

    // 0x141e3f860: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x141e3f864: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x141e3f86e: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x141e3f876: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x141e3f881: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x141e3f88f: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2406;

    // 0x141e3f89d: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x141e3f8ab: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x141e3f8bd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2919;

    // 0x141e3f8d1: sete r9b
    r9 = t192;

    // 0x141e3f8df: mov rsi, rdi
    rsi = v4234;

    // 0x141e3f8e2: xor rsi, rdx
    rsi = t193;

    // 0x141e3f8e5: imul rsi, rdx
    rsi = t194;

    // 0x141e3f8e9: mov rcx, rsi
    rcx = v5148;

    // 0x141e3f8ec: shr rcx, 0x3c
    rcx = t195;

    // 0x141e3f8f0: mov rdi, rsi
    rdi = v5148;

    // 0x141e3f8f3: shr rdi, 0x20
    rdi = t196;

    // 0x141e3f8f7: shr rdi, cl
    rdi = t197;

    // 0x141e3f8fa: and r9d, ebx
    r9 = t198;

    // 0x141e3f8fd: imul r9, r10
    r9 = t199;

    // 0x141e3f901: xor rdi, rsi
    rdi = t200;

    // 0x141e3f904: imul rdi, rdx
    rdi = t201;

    // 0x141e3f908: xor rdi, qword ptr [rbp - 0x48]
    rdi = t202;

    // 0x141e3f90c: mov rcx, rdi
    rcx = v5200;

    // 0x141e3f913: mov rax, qword ptr [rbp - 0x28]
    rax = v2970;

    // 0x141e3f924: sub rsi, r9
    rsi = t203;

    // 0x141e3f927: imul rsi, rax
    rsi = v5231;

    // 0x141e3f92b: mov r14, rax
    r14 = v5222;

    // 0x141e3f932: add rsi, r9
    rsi = t204;

    // 0x141e3f935: sub rcx, rsi
    rcx = t205;

    // 0x141e3f942: add rax, rcx
    rax = t206;

    // 0x141e3f945: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3639;

    // 0x141e3f949: imul rax, rbx
    rax = t207;

    // 0x141e3f957: mov r9, r12
    r9 = v4939;

    // 0x141e3f95a: xor r9, rdx
    r9 = t208;

    // 0x141e3f95d: imul r9, rdx
    r9 = t209;

    // 0x141e3f961: mov rcx, r9
    rcx = v5299;

    // 0x141e3f964: shr rcx, 0x3c
    rcx = t210;

    // 0x141e3f968: mov rdi, r9
    rdi = v5299;

    // 0x141e3f96b: shr rdi, 0x20
    rdi = t211;

    // 0x141e3f96f: shr rdi, cl
    rdi = t212;

    // 0x141e3f972: add rax, rsi
    rax = t213;

    // 0x141e3f975: xor rdi, r9
    rdi = t214;

    // 0x141e3f978: imul rdi, rdx
    rdi = t215;

    // 0x141e3f97c: xor rdi, r13
    rdi = t216;

    // 0x141e3f990: sub rsi, rax
    rsi = t217;

    // 0x141e3f993: imul rsi, qword ptr [rbp - 0xa8]
    rsi = v5367;

    // 0x141e3f99b: mov rcx, rdi
    rcx = v5347;

    // 0x141e3f99e: sub rcx, rax
    rcx = t218;

    // 0x141e3f9a1: sub rcx, rsi
    rcx = t219;

    // 0x141e3f9ae: add rdi, rcx
    rdi = t220;

    // 0x141e3f9bb: mov r13, qword ptr [rbp - 0x88]
    r13 = v3699;

    // 0x141e3f9c2: mov r9, r13
    r9 = v5409;

    // 0x141e3f9c5: xor r9, rdx
    r9 = t221;

    // 0x141e3f9c8: imul r9, rdx
    r9 = t222;

    // 0x141e3f9cc: mov rcx, r9
    rcx = v5420;

    // 0x141e3f9cf: shr rcx, 0x3c
    rcx = t223;

    // 0x141e3f9d3: mov r12, r9
    r12 = v5420;

    // 0x141e3f9d6: shr r12, 0x20
    r12 = t224;

    // 0x141e3f9da: shr r12, cl
    r12 = t225;

    // 0x141e3f9dd: xor r12, r9
    r12 = t226;

    // 0x141e3f9e0: imul r12, rdx
    r12 = t227;

    // 0x141e3f9e4: xor r12, qword ptr [rbp - 0x40]
    r12 = t228;

    // 0x141e3f9ec: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t229;

    // 0x141e3f9f4: lea r9, [rsi + rdi]
    r9 = t230;

    // 0x141e3f9f8: add r9, rax
    r9 = t231;

    // 0x141e3f9fb: mov rcx, r12
    rcx = v5460;

    // 0x141e3f9fe: sub rcx, rax
    rcx = t232;

    // 0x141e3fa01: sub rcx, rsi
    rcx = t233;

    // 0x141e3fa04: sub rcx, rdi
    rcx = t234;

    // 0x141e3fa11: sub rax, r9
    rax = t235;

    // 0x141e3fa14: mov r10, qword ptr [rbp - 0x18]
    r10 = v4120;

    // 0x141e3fa18: imul rax, r10
    rax = v5520;

    // 0x141e3fa1c: sub rcx, rax
    rcx = t236;

    // 0x141e3fa29: add rdx, rcx
    rdx = t237;

    // 0x141e3fa2c: add r9, r15
    r9 = t238;

    // 0x141e3fa2f: add r9, rax
    r9 = t239;

    // 0x141e3fa32: mov r12, qword ptr [rbp - 0x68]
    r12 = v4031;

    // 0x141e3fa36: imul rdx, r12
    rdx = t240;

    // 0x141e3fa44: add r9, rax
    r9 = t241;

    // 0x141e3fa47: add r9, rdx
    r9 = t242;

    // 0x141e3fa79: xor rax, r13
    rax = t243;

    // 0x141e3fa7c: mov rcx, rax
    rcx = v5644;

    // 0x141e3fa89: mov r15, qword ptr [rbp - 0x38]
    r15 = v5027;

    // 0x141e3fa8d: imul rax, r15
    rax = t244;

    // 0x141e3fa91: sub r15, rcx
    r15 = t245;

    // 0x141e3fa94: mov rdi, rcx
    rdi = v5651;

    // 0x141e3fa9e: mov rdx, rbx
    rdx = v5282;

    // 0x141e3faa1: or rdx, r14
    rdx = t246;

    // 0x141e3faa8: imul rdx, r15
    rdx = t247;

    // 0x141e3fab4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5109;

    // 0x141e3fabe: lea rcx, [rdx + rdi]
    rcx = t248;

    // 0x141e3fac2: sub rax, rcx
    rax = t249;

    // 0x141e3fac5: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4064;

    // 0x141e3facc: imul rax, rdi
    rax = t250;

    // 0x141e3fad0: sub rsi, rcx
    rsi = t251;

    // 0x141e3fad3: add rcx, rax
    rcx = t252;

    // 0x141e3fad6: sub rsi, rax
    rsi = t253;

    // 0x141e3fad9: add rax, rdx
    rax = t254;

    // 0x141e3fadc: sub r15, rax
    r15 = t255;

    // 0x141e3fadf: imul rsi, r10
    rsi = v5764;

    // 0x141e3fae3: add rcx, rsi
    rcx = t256;

    // 0x141e3fae6: sub r15, rsi
    r15 = t257;

    // 0x141e3fae9: imul r15, r12
    r15 = t258;

    // 0x141e3faed: add r15, rcx
    r15 = t259;

    // 0x141e3faf7: mov rax, rdi
    rax = v5742;

    // 0x141e3fafa: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5040;

    // 0x141e3fb01: imul rax, rcx
    rax = t260;

    // 0x141e3fb0f: imul r11, rax
    r11 = t261;

    // 0x141e3fb1d: imul r14, rax
    r14 = t262;

    // 0x141e3fb21: add r11, rcx
    r11 = t263;

    // 0x141e3fb24: mov r12, r14
    r12 = v5847;

    // 0x141e3fb27: sub r12, rcx
    r12 = t264;

    // 0x141e3fb2f: mov rcx, r13
    rcx = v5409;

    // 0x141e3fb32: mov eax, ecx
    rax = t265;

    // 0x141e3fb34: and eax, edx
    rax = t266;

    // 0x141e3fb36: add eax, eax
    rax = t267;

    // 0x141e3fb38: lea ebx, [rdx + r13]
    rbx = t268;

    // 0x141e3fb42: and ebx, r15d
    rbx = t269;

    // 0x141e3fb45: neg eax
    rax = t270;

    // 0x141e3fb47: lea esi, [rax + r13]
    rsi = t271;

    // 0x141e3fb4b: add esi, 0x2ec1fb0
    rsi = t272;

    // 0x141e3fb51: mov rax, r13
    rax = v5409;

    // 0x141e3fb54: and esi, r15d
    rsi = t273;

    // 0x141e3fb57: shr rcx, 0x1c
    rcx = t274;

    // 0x141e3fb5b: mov r10, r13
    r10 = v5409;

    // 0x141e3fb5e: shr r10, 0x1b
    r10 = t275;

    // 0x141e3fb62: and r10d, 0x58ae278
    r10 = t276;

    // 0x141e3fb6e: setb r13b
    r13 = t277;

    // 0x141e3fb76: seta dl
    rdx = t278;

    // 0x141e3fb83: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4645;

    // 0x141e3fb8b: add ecx, r13d
    rcx = t279;

    // 0x141e3fb94: lea r8d, [rcx + r9]
    r8 = t280;

    // 0x141e3fb98: mov ebx, r8d
    rbx = t280;

    // 0x141e3fb9b: sub r8d, r10d
    r8 = t281;

    // 0x141e3fb9e: sub r8d, edx
    r8 = t282;

    // 0x141e3fba1: mov edi, r8d
    rdi = t282;

    // 0x141e3fba4: shl r8, 0x1c
    r8 = t283;

    // 0x141e3fba8: or rsi, r8
    rsi = t284;

    // 0x141e3fbab: and ebx, r15d
    rbx = t285;

    // 0x141e3fbae: and edi, r15d
    rdi = t286;

    // 0x141e3fbb1: mov r8, rax
    r8 = v5927;

    // 0x141e3fbb4: shr r8, 0x38
    r8 = t287;

    // 0x141e3fbb8: shr rax, 0x37
    rax = t288;

    // 0x141e3fbbc: and al, 0x56
    rax = t289;

    // 0x141e3fbc4: sete cl
    rcx = t290;

    // 0x141e3fbc7: and r13b, cl
    r13 = t291;

    // 0x141e3fbcd: setb cl
    rcx = t292;

    // 0x141e3fbd0: or cl, r13b
    rcx = t293;

    // 0x141e3fbd5: seta bl
    rbx = t294;

    // 0x141e3fbd8: or r10d, edx
    r10 = t295;

    // 0x141e3fbdb: neg r10d
    r10 = t296;

    // 0x141e3fbe5: sete dil
    rdi = t297;

    // 0x141e3fbe9: and dl, dil
    rdx = t298;

    // 0x141e3fbec: or dl, bl
    rdx = t299;

    // 0x141e3fbee: or dl, al
    rdx = t300;

    // 0x141e3fbf0: add cl, r8b
    rcx = t301;

    // 0x141e3fbf3: sub cl, dl
    rcx = t302;

    // 0x141e3fbf5: add cl, 0xab
    rcx = t303;

    // 0x141e3fbf8: movzx eax, cl
    rax = t304;

    // 0x141e3fbfb: shl rax, 0x38
    rax = t305;

    // 0x141e3fc09: and rsi, rcx
    rsi = t306;

    // 0x141e3fc0c: or rsi, rax
    rsi = t307;

    // 0x141e3fc0f: add r12, rsi
    r12 = t308;

    // 0x141e3fc12: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4120;

    // 0x141e3fc16: imul r12, rcx
    r12 = v6240;

    // 0x141e3fc1a: add r11, r12
    r11 = t309;

    // 0x141e3fc1d: sub r14, r12
    r14 = t310;

    // 0x141e3fc20: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4031;

    // 0x141e3fc24: imul r14, rdx
    r14 = t311;

    // 0x141e3fc28: add r14, r11
    r14 = t312;

    // 0x141e3fc2f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2813;

    // 0x141e3fc33: or rdi, qword ptr [rbp - 0x120]
    rdi = v4095;

    // 0x141e3fc3a: or rdi, rdx
    rdi = v6270;

    // 0x141e3fc41: mov r12, qword ptr [rbp - 0x20]
    r12 = v3395;

    // 0x141e3fc45: sub r12, rsi
    r12 = t313;

    // 0x141e3fc48: imul r12, rdi
    r12 = t314;

    // 0x141e3fc4c: add r12, rsi
    r12 = t315;

    // 0x141e3fc4f: mov rax, qword ptr [rbp - 0x138]
    rax = v3620;

    // 0x141e3fc56: or rax, qword ptr [rbp - 0x140]
    rax = t316;

    // 0x141e3fc5d: or rdx, rcx
    rdx = t317;

    // 0x141e3fc60: mov rsi, rdx
    rsi = v6353;

    // 0x141e3fc67: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4082;

    // 0x141e3fc6e: mov dl, byte ptr [rbp - 1]
    rdx = t318;

    // 0x141e3fc73: or rax, qword ptr [rbp - 0x148]
    rax = t319;

    // 0x141e3fc7a: setne al
    rax = t320;

    // 0x141e3fc7d: or al, dl
    rax = t320;

    // 0x141e3fc7f: and al, cl
    rax = t321;

    // 0x141e3fc81: movzx eax, al
    rax = t322;

    // 0x141e3fc84: or rax, rsi
    rax = t323;

    // 0x141e3fc91: imul rcx, rax
    rcx = t324;

    // 0x141e3fc9f: add r14, rcx
    r14 = t325;

    // 0x141e3fca2: imul r14, qword ptr [rbp - 0x110]
    r14 = t326;

    // 0x141e3fcaa: mov r10, qword ptr [rbp - 0x10]
    r10 = v5109;

    // 0x141e3fcb1: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5079;

    // 0x141e3fcb8: or eax, r9d
    rax = t327;

    // 0x141e3fcbb: lea edx, [r10 + r9]
    rdx = t328;

    // 0x141e3fcbf: mov esi, edx
    rsi = t328;

    // 0x141e3fcc3: mov ecx, r9d
    rcx = t329;

    // 0x141e3fcc6: and ecx, r15d
    rcx = t330;

    // 0x141e3fcc9: and esi, r15d
    rsi = t331;

    // 0x141e3fccf: mov r13, r10
    r13 = v6438;

    // 0x141e3fcd6: mov rax, r9
    rax = v6442;

    // 0x141e3fcd9: shr rax, 0x1c
    rax = t332;

    // 0x141e3fcdd: mov r8d, eax
    r8 = t333;

    // 0x141e3fce0: and r8d, r15d
    r8 = t334;

    // 0x141e3fce3: lea r11d, [rax + r13]
    r11 = t335;

    // 0x141e3fce7: or eax, r13d
    rax = t336;

    // 0x141e3fcf6: seta cl
    rcx = t337;

    // 0x141e3fcf9: add r11d, edi
    r11 = t335;

    // 0x141e3fcfc: mov esi, r11d
    rsi = t335;

    // 0x141e3fcff: and esi, r15d
    rsi = t338;

    // 0x141e3fd05: sub r11d, ecx
    r11 = t339;

    // 0x141e3fd08: and r15d, r11d
    r15 = t340;

    // 0x141e3fd0b: shl r11, 0x1c
    r11 = t341;

    // 0x141e3fd0f: or rdx, r11
    rdx = v6608;

    // 0x141e3fd16: shr r9, 0x38
    r9 = t342;

    // 0x141e3fd1d: or bl, r9b
    rbx = t343;

    // 0x141e3fd23: seta r8b
    r8 = t344;

    // 0x141e3fd31: sete r11b
    r11 = t345;

    // 0x141e3fd3e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x141e3fd42: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5584;

    // 0x141e3fd4c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5812;

    // 0x141e3fd57: mov r8, qword ptr [rbp - 0x30]
    r8 = v6276;

    // 0x141e3fd6a: mov r12, rsi
    r12 = v6694;

    // 0x141e3fd6d: seta sil
    rsi = t346;

    // 0x141e3fd71: add eax, ecx
    rax = t347;

    // 0x141e3fd73: neg eax
    rax = t348;

    // 0x141e3fd7a: sete al
    rax = t349;

    // 0x141e3fd7d: add r10b, r9b
    r10 = t343;

    // 0x141e3fd80: add r10b, dil
    r10 = t343;

    // 0x141e3fd83: and cl, al
    rcx = t350;

    // 0x141e3fd85: or cl, sil
    rcx = t351;

    // 0x141e3fd88: add cl, bl
    rcx = t352;

    // 0x141e3fd8a: sub r10b, cl
    r10 = t353;

    // 0x141e3fd97: and rdx, rax
    rdx = t354;

    // 0x141e3fd9a: movzx eax, r10b
    rax = t355;

    // 0x141e3fd9e: shl rax, 0x38
    rax = t356;

    // 0x141e3fda2: or rdx, rax
    rdx = t357;

    // 0x141e3fda5: mov rax, qword ptr [rbp - 0xf8]
    rax = v5053;

    // 0x141e3fdac: sub rax, rdx
    rax = t358;

    // 0x141e3fdaf: imul rax, qword ptr [rbp - 0x80]
    rax = t359;

    // 0x141e3fdb4: add rax, rdx
    rax = t360;

    // 0x141e3fdc9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5605;

    // 0x141e3fdd3: mov r8, qword ptr [rbp - 0x28]
    r8 = v5222;

    // 0x141e3fdd7: imul rax, r8
    rax = v6898;

    // 0x141e3fdde: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4530;

    // 0x141e3fde8: mov rsi, rcx
    rsi = v6912;

    // 0x141e3fe0f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5066;

    // 0x141e3fe1a: add rsi, rdx
    rsi = v6944;

    // 0x141e3fe1d: add rdx, rdi
    rdx = v6944;

    // 0x141e3fe20: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3639;

    // 0x141e3fe24: imul rcx, rdi
    rcx = t361;

    // 0x141e3fe28: sub rsi, rcx
    rsi = t362;

    // 0x141e3fe2b: mov r14, qword ptr [rbp - 0x90]
    r14 = v4064;

    // 0x141e3fe32: imul rsi, r14
    rsi = t363;

    // 0x141e3fe36: sub rdx, rcx
    rdx = t364;

    // 0x141e3fe39: sub rdx, rsi
    rdx = t365;

    // 0x141e3fe3c: imul rdx, qword ptr [rbp - 0x20]
    rdx = t366;

    // 0x141e3fe48: add rax, rcx
    rax = t367;

    // 0x141e3fe4b: add rax, rsi
    rax = t368;

    // 0x141e3fe4e: add rax, rdx
    rax = t369;

    // 0x141e3fe59: mov rax, qword ptr [rbp - 0x60]
    rax = v4196;

    // 0x141e3fe65: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5651;

    // 0x141e3fe6c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3699;

    // 0x141e3fe73: sub rsi, rdx
    rsi = t370;

    // 0x141e3fe80: mov rcx, r8
    rcx = v6906;

    // 0x141e3fe83: imul rax, r8
    rax = v7084;

    // 0x141e3fe98: imul r10, r8
    r10 = v7094;

    // 0x141e3fe9c: mov r8, qword ptr [rbp - 0x18]
    r8 = v4120;

    // 0x141e3fea3: or rcx, rdi
    rcx = t371;

    // 0x141e3fea6: or rcx, r14
    rcx = t372;

    // 0x141e3fea9: mov r15, qword ptr [rbp - 0x68]
    r15 = v4031;

    // 0x141e3fead: or rcx, r15
    rcx = t373;

    // 0x141e3feb0: imul rcx, rsi
    rcx = t374;

    // 0x141e3feb4: add rcx, rdx
    rcx = t375;

    // 0x141e3fec9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5092;

    // 0x141e3fecd: imul rcx, rdx
    rcx = t376;

    // 0x141e3fed1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3015;

    // 0x141e3fed8: sub rdx, rsi
    rdx = t377;

    // 0x141e3fedb: mov r9, qword ptr [rbp - 0x38]
    r9 = v5684;

    // 0x141e3fedf: imul r9, rdx
    r9 = t378;

    // 0x141e3fee3: add rsi, r9
    rsi = t379;

    // 0x141e3fee6: mov rbx, r9
    rbx = v7181;

    // 0x141e3fee9: sub rcx, rsi
    rcx = t380;

    // 0x141e3feec: imul rcx, r14
    rcx = t381;

    // 0x141e3fef0: mov r9, qword ptr [rbp - 0x58]
    r9 = v5122;

    // 0x141e3fef4: sub r9, rsi
    r9 = t382;

    // 0x141e3fef7: add rsi, rcx
    rsi = t383;

    // 0x141e3fefa: sub r9, rcx
    r9 = t384;

    // 0x141e3fefd: add rcx, rbx
    rcx = t385;

    // 0x141e3ff00: sub rdx, rcx
    rdx = t386;

    // 0x141e3ff03: imul r9, r8
    r9 = v7225;

    // 0x141e3ff07: add rsi, r9
    rsi = t387;

    // 0x141e3ff0a: sub rdx, r9
    rdx = t388;

    // 0x141e3ff0d: imul rdx, r15
    rdx = t389;

    // 0x141e3ff11: add rdx, rsi
    rdx = t390;

    // 0x141e3ff26: mov r9, qword ptr [rbp - 0x108]
    r9 = v5014;

    // 0x141e3ff30: imul rcx, rdi
    rcx = t391;

    // 0x141e3ff3e: sub rdx, rcx
    rdx = t392;

    // 0x141e3ff41: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v7310;

    // 0x141e3ff49: add rdx, rcx
    rdx = t393;

    // 0x141e3ff4c: mov rsi, qword ptr [rbp - 0x118]
    rsi = v5347;

    // 0x141e3ff53: sub rsi, rdx
    rsi = t394;

    // 0x141e3ff60: add rcx, rsi
    rcx = t395;

    // 0x141e3ff63: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t396;

    // 0x141e3ff6b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5460;

    // 0x141e3ff6f: sub rsi, rdx
    rsi = t397;

    // 0x141e3ff72: sub rsi, rcx
    rsi = t398;

    // 0x141e3ff75: mov rbx, rsi
    rbx = v7364;

    // 0x141e3ff82: add rsi, rbx
    rsi = t399;

    // 0x141e3ff85: add rdx, r9
    rdx = t400;

    // 0x141e3ff88: add rdx, rcx
    rdx = t401;

    // 0x141e3ff95: add rcx, rdx
    rcx = t402;

    // 0x141e3ff98: imul rsi, r15
    rsi = t403;

    // 0x141e3ff9c: add rcx, rsi
    rcx = t404;

    // 0x141e3ffb4: add rcx, qword ptr [rbp - 0x48]
    rcx = t405;

    // 0x141e3ffca: mov r9, r10
    r9 = v7102;

    // 0x141e3ffd0: imul rcx, rdi
    rcx = t406;

    // 0x141e3ffd4: sub r9, rcx
    r9 = t407;

    // 0x141e3ffe1: add rdx, r9
    rdx = t408;

    // 0x141e3ffe4: imul rdx, r14
    rdx = t409;

    // 0x141e3ffe8: sub r9, rdx
    r9 = t410;

    // 0x141e3fff5: add rsi, r9
    rsi = t411;

    // 0x141e3fff8: imul rsi, r8
    rsi = v7510;

    // 0x141e3fffc: sub r9, rsi
    r9 = t412;

    // 0x141e40009: add rdi, r9
    rdi = t413;

    // 0x141e4000c: add rdi, 0x3b78f
    rdi = t414;

    // 0x141e40013: imul rdi, r15
    rdi = t415;

    // 0x141e4001e: add rax, rcx
    rax = t416;

    // 0x141e40021: add rax, rdx
    rax = t417;

    // 0x141e40024: add rax, rsi
    rax = t418;

    // 0x141e40027: add rax, rdi
    rax = t419;

    // 0x141e40034: add rcx, rax
    rcx = t420;

    // 0x141e40037: add rcx, r11
    rcx = t421;

    // 0x141e40041: pop rbp
    rbp = v2057;

    // 0x14044639a: mov rsp, r12
    rsp = v6757;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6709;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6722;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6336;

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
    r9 = v6875;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7040;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7059;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7142;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7273;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7642;

    // 0x14014ff7b: mov rax, rcx
    rax = v7636;

    // 0x14014ff88: mov r10, rsi
    r10 = v7770;

    // 0x14014ff8b: imul r10, r8
    r10 = t422;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7778;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t423;

    // 0x14014ff96: mov rcx, r10
    rcx = v7778;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t424;

    // 0x14014ff9d: shr rbx, cl
    rbx = t425;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7692;

    // 0x14014ffa3: xor rbx, r10
    rbx = t426;

    // 0x14014ffa6: imul rbx, r8
    rbx = t427;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t428;

    // 0x14014ffad: shl rax, 0x30
    rax = t429;

    // 0x14014ffb1: or rax, r9
    rax = t430;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t431;

    // 0x14014ffc9: neg rcx
    rcx = t432;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t433;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t434;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t435;

    // 0x14014fff8: imul rdx, rbx
    rdx = t436;

    // 0x140150003: sub r9, rdx
    r9 = t437;

    // 0x140150006: mov rdx, rax
    rdx = v7834;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t438;
    *(uint8_t*)0x7fff001fee4e = t439;
    *(uint8_t*)0x7fff001fee4d = t440;
    *(uint8_t*)0x7fff001fee4c = t441;
    *(uint8_t*)0x7fff001fee4b = t442;
    *(uint8_t*)0x7fff001fee4a = t443;
    *(uint8_t*)0x7fff001fee49 = t444;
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
    *(uint8_t*)0x7fff001fee77 = t445;
    *(uint8_t*)0x7fff001fee76 = t446;
    *(uint8_t*)0x7fff001fee75 = t447;
    *(uint8_t*)0x7fff001fee74 = t448;
    *(uint8_t*)0x7fff001fee73 = t449;
    *(uint8_t*)0x7fff001fee72 = t450;
    *(uint8_t*)0x7fff001fee71 = t451;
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
    *(uint8_t*)0x7fff001fee97 = t452;
    *(uint8_t*)0x7fff001fee96 = t453;
    *(uint8_t*)0x7fff001fee95 = t454;
    *(uint8_t*)0x7fff001fee94 = t455;
    *(uint8_t*)0x7fff001fee93 = t456;
    *(uint8_t*)0x7fff001fee92 = t457;
    *(uint8_t*)0x7fff001fee91 = t458;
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
    *(uint8_t*)0x7fff001feecf = t459;
    *(uint8_t*)0x7fff001feece = t460;
    *(uint8_t*)0x7fff001feecd = t461;
    *(uint8_t*)0x7fff001feecc = t462;
    *(uint8_t*)0x7fff001feecb = t463;
    *(uint8_t*)0x7fff001feeca = t464;
    *(uint8_t*)0x7fff001feec9 = t465;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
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
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t480;
    *(uint8_t*)0x7fff001fef3e = t481;
    *(uint8_t*)0x7fff001fef3d = t482;
    *(uint8_t*)0x7fff001fef3c = t483;
    *(uint8_t*)0x7fff001fef3b = t484;
    *(uint8_t*)0x7fff001fef3a = t485;
    *(uint8_t*)0x7fff001fef39 = t486;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t487;
    *(uint8_t*)0x7fff001fef46 = t488;
    *(uint8_t*)0x7fff001fef45 = t489;
    *(uint8_t*)0x7fff001fef44 = t490;
    *(uint8_t*)0x7fff001fef43 = t491;
    *(uint8_t*)0x7fff001fef42 = t492;
    *(uint8_t*)0x7fff001fef41 = t493;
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
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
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
    *(uint8_t*)0x7fff001fef97 = t501;
    *(uint8_t*)0x7fff001fef96 = t502;
    *(uint8_t*)0x7fff001fef95 = t503;
    *(uint8_t*)0x7fff001fef94 = t504;
    *(uint8_t*)0x7fff001fef93 = t505;
    *(uint8_t*)0x7fff001fef92 = t506;
    *(uint8_t*)0x7fff001fef91 = t507;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t508;
    *(uint8_t*)0x7fff001fef9e = t509;
    *(uint8_t*)0x7fff001fef9d = t510;
    *(uint8_t*)0x7fff001fef9c = t511;
    *(uint8_t*)0x7fff001fef9b = t512;
    *(uint8_t*)0x7fff001fef9a = t513;
    *(uint8_t*)0x7fff001fef99 = t514;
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
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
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

    // 0x1403e350a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cdac35: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cdac46: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e3f11f: push rbp
    *(uint8_t*)0x7fff001fee37 = t494;
    *(uint8_t*)0x7fff001fee36 = t495;
    *(uint8_t*)0x7fff001fee35 = t496;
    *(uint8_t*)0x7fff001fee34 = t497;
    *(uint8_t*)0x7fff001fee33 = t498;
    *(uint8_t*)0x7fff001fee32 = t499;
    *(uint8_t*)0x7fff001fee31 = t500;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e3f146: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf60f21da87a7c3;

    // 0x141e3f14c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2813;

    // 0x141e3f15c: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf60f21da87a7c4;

    // 0x141e3f165: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2843;

    // 0x141e3f171: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2858;

    // 0x141e3f182: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2873;

    // 0x141e3f1a7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2919;

    // 0x141e3f1b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e05f8a293ef3bdf;

    // 0x141e3f1cc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8e05f8a293ef3be0;

    // 0x141e3f1d3: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x141e3f1e3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3388cba9ae93697e;

    // 0x141e3f1e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3000;

    // 0x141e3f25f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t522;
    *(uint8_t*)0x7fff001fed9e = t523;
    *(uint8_t*)0x7fff001fed9d = t524;
    *(uint8_t*)0x7fff001fed9c = t525;
    *(uint8_t*)0x7fff001fed9b = t526;
    *(uint8_t*)0x7fff001fed9a = t527;
    *(uint8_t*)0x7fff001fed99 = t528;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x141e3f28b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t529;
    *(uint8_t*)0x7fff001fedee = t530;
    *(uint8_t*)0x7fff001feded = t531;
    *(uint8_t*)0x7fff001fedec = t532;
    *(uint8_t*)0x7fff001fedeb = t533;
    *(uint8_t*)0x7fff001fedea = t534;
    *(uint8_t*)0x7fff001fede9 = t535;
    *(uint64_t*)0x7fff001fede8 = v3100;

    // 0x141e3f2f6: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141e3f365: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t536;
    *(uint8_t*)0x7fff001fecee = t537;
    *(uint8_t*)0x7fff001feced = t538;
    *(uint8_t*)0x7fff001fecec = t539;
    *(uint8_t*)0x7fff001feceb = t540;
    *(uint8_t*)0x7fff001fecea = t541;
    *(uint8_t*)0x7fff001fece9 = t542;
    *(uint64_t*)0x7fff001fece8 = v3453;

    // 0x141e3f379: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t543;
    *(uint8_t*)0x7fff001fee16 = t544;
    *(uint8_t*)0x7fff001fee15 = t545;
    *(uint8_t*)0x7fff001fee14 = t546;
    *(uint8_t*)0x7fff001fee13 = t547;
    *(uint8_t*)0x7fff001fee12 = t548;
    *(uint8_t*)0x7fff001fee11 = t549;
    *(uint64_t*)0x7fff001fee10 = v3395;

    // 0x141e3f3d1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t550;
    *(uint8_t*)0x7fff001fecf6 = t551;
    *(uint8_t*)0x7fff001fecf5 = t552;
    *(uint8_t*)0x7fff001fecf4 = t553;
    *(uint8_t*)0x7fff001fecf3 = t554;
    *(uint8_t*)0x7fff001fecf2 = t555;
    *(uint8_t*)0x7fff001fecf1 = t556;
    *(uint64_t*)0x7fff001fecf0 = v3582;

    // 0x141e3f3ef: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t557;
    *(uint8_t*)0x7fff001fecfe = t558;
    *(uint8_t*)0x7fff001fecfd = t559;
    *(uint8_t*)0x7fff001fecfc = t560;
    *(uint8_t*)0x7fff001fecfb = t561;
    *(uint8_t*)0x7fff001fecfa = t562;
    *(uint8_t*)0x7fff001fecf9 = t563;
    *(uint64_t*)0x7fff001fecf8 = v3620;

    // 0x141e3f3f6: and edi, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x141e3f3f9: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t565;
    *(uint8_t*)0x7fff001fedc6 = t566;
    *(uint8_t*)0x7fff001fedc5 = t567;
    *(uint8_t*)0x7fff001fedc4 = t568;
    *(uint8_t*)0x7fff001fedc3 = t569;
    *(uint8_t*)0x7fff001fedc2 = t570;
    *(uint8_t*)0x7fff001fedc1 = t571;
    *(uint64_t*)0x7fff001fedc0 = v3639;

    // 0x141e3f48a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t572;
    *(uint8_t*)0x7fff001fedae = t573;
    *(uint8_t*)0x7fff001fedad = t574;
    *(uint8_t*)0x7fff001fedac = t575;
    *(uint8_t*)0x7fff001fedab = t576;
    *(uint8_t*)0x7fff001fedaa = t577;
    *(uint8_t*)0x7fff001feda9 = t578;
    *(uint64_t*)0x7fff001feda8 = v3699;

    // 0x141e3f4c3: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t579;
    *(uint8_t*)0x7fff001fedf6 = t580;
    *(uint8_t*)0x7fff001fedf5 = t581;
    *(uint8_t*)0x7fff001fedf4 = t582;
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint64_t*)0x7fff001fedf0 = v3795;

    // 0x141e3f4d4: and edx, edi
    *(bytes<0>*)<sym> = t586;

    // 0x141e3f4d6: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t587;
    *(uint8_t*)0x7fff001fed86 = t588;
    *(uint8_t*)0x7fff001fed85 = t589;
    *(uint8_t*)0x7fff001fed84 = t590;
    *(uint8_t*)0x7fff001fed83 = t591;
    *(uint8_t*)0x7fff001fed82 = t592;
    *(uint8_t*)0x7fff001fed81 = t593;
    *(uint64_t*)0x7fff001fed80 = v3909;

    // 0x141e3f529: cmp r14, rax
    *(bytes<0>*)<sym> = t594;

    // 0x141e3f534: movzx eax, bl
    *(bytes<0>*)<sym> = t595;
    *(bytes<0>*)<sym> = t596;

    // 0x141e3f537: and ecx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x141e3f53c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t598;
    *(uint8_t*)0x7fff001fedce = t599;
    *(uint8_t*)0x7fff001fedcd = t600;
    *(uint8_t*)0x7fff001fedcc = t601;
    *(uint8_t*)0x7fff001fedcb = t602;
    *(uint8_t*)0x7fff001fedca = t603;
    *(uint8_t*)0x7fff001fedc9 = t604;
    *(uint64_t*)0x7fff001fedc8 = v4031;

    // 0x141e3f544: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4051;

    // 0x141e3f54e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t605;
    *(uint8_t*)0x7fff001feda6 = t606;
    *(uint8_t*)0x7fff001feda5 = t607;
    *(uint8_t*)0x7fff001feda4 = t608;
    *(uint8_t*)0x7fff001feda3 = t609;
    *(uint8_t*)0x7fff001feda2 = t610;
    *(uint8_t*)0x7fff001feda1 = t611;
    *(uint64_t*)0x7fff001feda0 = v4064;

    // 0x141e3f559: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4082;

    // 0x141e3f563: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4095;

    // 0x141e3f571: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4120;

    // 0x141e3f5ba: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t612;
    *(uint8_t*)0x7fff001fedd6 = t613;
    *(uint8_t*)0x7fff001fedd5 = t614;
    *(uint8_t*)0x7fff001fedd4 = t615;
    *(uint8_t*)0x7fff001fedd3 = t616;
    *(uint8_t*)0x7fff001fedd2 = t617;
    *(uint8_t*)0x7fff001fedd1 = t618;
    *(uint64_t*)0x7fff001fedd0 = v4196;

    // 0x141e3f5e3: lea ecx, [rdi + 0x68]
    *(bytes<0>*)<sym> = t619;

    // 0x141e3f5e6: and ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t620;

    // 0x141e3f5f5: cmp ecx, 0x68
    *(bytes<0>*)<sym> = t621;

    // 0x141e3f5fc: add edx, esi
    *(bytes<0>*)<sym> = t622;

    // 0x141e3f60f: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t623;

    // 0x141e3f62b: movzx edx, sil
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x141e3f647: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v4351;

    // 0x141e3f669: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x3388cba9ae93697d;

    // 0x141e3f66c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141e3f6cf: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x9c;
    *(uint8_t*)0x7fff001fed06 = 0x70;
    *(uint8_t*)0x7fff001fed05 = 0xb1;
    *(uint8_t*)0x7fff001fed04 = 0x28;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x67;
    *(uint8_t*)0x7fff001fed01 = 0xe4;
    *(uint64_t*)0x7fff001fed00 = v4530;

    // 0x141e3f72e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4645;

    // 0x141e3f85d: cmp r15, rcx
    *(bytes<0>*)<sym> = t626;

    // 0x141e3f867: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xfc;
    *(uint8_t*)0x7fff001fed2e = 0xaf;
    *(uint8_t*)0x7fff001fed2d = 0xcb;
    *(uint8_t*)0x7fff001fed2c = 0x7a;
    *(uint8_t*)0x7fff001fed2b = 0x5d;
    *(uint8_t*)0x7fff001fed2a = 0xa1;
    *(uint8_t*)0x7fff001fed29 = 0x89;
    *(uint64_t*)0x7fff001fed28 = v5014;

    // 0x141e3f872: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t627;
    *(uint8_t*)0x7fff001fedfe = t628;
    *(uint8_t*)0x7fff001fedfd = t629;
    *(uint8_t*)0x7fff001fedfc = t630;
    *(uint8_t*)0x7fff001fedfb = t631;
    *(uint8_t*)0x7fff001fedfa = t632;
    *(uint8_t*)0x7fff001fedf9 = t633;
    *(uint64_t*)0x7fff001fedf8 = v5027;

    // 0x141e3f87a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t634;
    *(uint8_t*)0x7fff001fed76 = t635;
    *(uint8_t*)0x7fff001fed75 = t636;
    *(uint8_t*)0x7fff001fed74 = t637;
    *(uint8_t*)0x7fff001fed73 = t638;
    *(uint8_t*)0x7fff001fed72 = t639;
    *(uint8_t*)0x7fff001fed71 = t640;
    *(uint64_t*)0x7fff001fed70 = v5040;

    // 0x141e3f888: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t641;
    *(uint8_t*)0x7fff001fed3e = t642;
    *(uint8_t*)0x7fff001fed3d = t643;
    *(uint8_t*)0x7fff001fed3c = t644;
    *(uint8_t*)0x7fff001fed3b = t645;
    *(uint8_t*)0x7fff001fed3a = t646;
    *(uint8_t*)0x7fff001fed39 = t647;
    *(uint64_t*)0x7fff001fed38 = v5053;

    // 0x141e3f896: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5066;

    // 0x141e3f8a4: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t648;
    *(uint8_t*)0x7fff001fed46 = t649;
    *(uint8_t*)0x7fff001fed45 = t650;
    *(uint8_t*)0x7fff001fed44 = t651;
    *(uint8_t*)0x7fff001fed43 = t652;
    *(uint8_t*)0x7fff001fed42 = t653;
    *(uint8_t*)0x7fff001fed41 = t654;
    *(uint64_t*)0x7fff001fed40 = v5079;

    // 0x141e3f8b2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t655;
    *(uint8_t*)0x7fff001fede6 = t656;
    *(uint8_t*)0x7fff001fede5 = t657;
    *(uint8_t*)0x7fff001fede4 = t658;
    *(uint8_t*)0x7fff001fede3 = t659;
    *(uint8_t*)0x7fff001fede2 = t660;
    *(uint8_t*)0x7fff001fede1 = t661;
    *(uint64_t*)0x7fff001fede0 = v5092;

    // 0x141e3f8c5: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5109;

    // 0x141e3f8cd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5122;

    // 0x141e3f8fa: and r9d, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x141e3f90f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t663;
    *(uint8_t*)0x7fff001fedee = t664;
    *(uint8_t*)0x7fff001feded = t665;
    *(uint8_t*)0x7fff001fedec = t666;
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint64_t*)0x7fff001fede8 = v5200;

    // 0x141e3f92e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5222;

    // 0x141e3f97f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t670;
    *(uint8_t*)0x7fff001fed1e = t671;
    *(uint8_t*)0x7fff001fed1d = t672;
    *(uint8_t*)0x7fff001fed1c = t673;
    *(uint8_t*)0x7fff001fed1b = t674;
    *(uint8_t*)0x7fff001fed1a = t675;
    *(uint8_t*)0x7fff001fed19 = t676;
    *(uint64_t*)0x7fff001fed18 = v5347;

    // 0x141e3f9e8: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t677;
    *(uint8_t*)0x7fff001fedf6 = t678;
    *(uint8_t*)0x7fff001fedf5 = t679;
    *(uint8_t*)0x7fff001fedf4 = t680;
    *(uint8_t*)0x7fff001fedf3 = t681;
    *(uint8_t*)0x7fff001fedf2 = t682;
    *(uint8_t*)0x7fff001fedf1 = t683;
    *(uint64_t*)0x7fff001fedf0 = v5460;

    // 0x141e3fa4a: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t684;
    *(uint8_t*)0x7fff001fed66 = t685;
    *(uint8_t*)0x7fff001fed65 = t686;
    *(uint8_t*)0x7fff001fed64 = t687;
    *(uint8_t*)0x7fff001fed63 = t688;
    *(uint8_t*)0x7fff001fed62 = t689;
    *(uint8_t*)0x7fff001fed61 = t690;
    *(uint64_t*)0x7fff001fed60 = v5584;

    // 0x141e3fa5e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x39;
    *(uint8_t*)0x7fff001fed5e = 0x25;
    *(uint8_t*)0x7fff001fed5d = 0x5f;
    *(uint8_t*)0x7fff001fed5c = 0xac;
    *(uint8_t*)0x7fff001fed5b = 0xce;
    *(uint8_t*)0x7fff001fed5a = 0x3a;
    *(uint8_t*)0x7fff001fed59 = 0x2c;
    *(uint64_t*)0x7fff001fed58 = v5605;

    // 0x141e3fa72: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x4d;
    *(uint8_t*)0x7fff001fed4e = 0x3b;
    *(uint8_t*)0x7fff001fed4d = 0xf4;
    *(uint8_t*)0x7fff001fed4c = 0x4a;
    *(uint8_t*)0x7fff001fed4b = 0x88;
    *(uint8_t*)0x7fff001fed4a = 0xc;
    *(uint8_t*)0x7fff001fed49 = 0xe1;
    *(uint64_t*)0x7fff001fed48 = v5625;

    // 0x141e3fa97: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t691;
    *(uint8_t*)0x7fff001fed56 = t692;
    *(uint8_t*)0x7fff001fed55 = t693;
    *(uint8_t*)0x7fff001fed54 = t694;
    *(uint8_t*)0x7fff001fed53 = t695;
    *(uint8_t*)0x7fff001fed52 = t696;
    *(uint8_t*)0x7fff001fed51 = t697;
    *(uint64_t*)0x7fff001fed50 = v5651;

    // 0x141e3faa4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t698;
    *(uint8_t*)0x7fff001fedfe = t699;
    *(uint8_t*)0x7fff001fedfd = t700;
    *(uint8_t*)0x7fff001fedfc = t701;
    *(uint8_t*)0x7fff001fedfb = t702;
    *(uint8_t*)0x7fff001fedfa = t703;
    *(uint8_t*)0x7fff001fedf9 = t704;
    *(uint64_t*)0x7fff001fedf8 = v5684;

    // 0x141e3faf0: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t705;
    *(uint8_t*)0x7fff001fed6e = t706;
    *(uint8_t*)0x7fff001fed6d = t707;
    *(uint8_t*)0x7fff001fed6c = t708;
    *(uint8_t*)0x7fff001fed6b = t709;
    *(uint8_t*)0x7fff001fed6a = t710;
    *(uint8_t*)0x7fff001fed69 = t711;
    *(uint64_t*)0x7fff001fed68 = v5812;

    // 0x141e3fb32: mov eax, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x141e3fb34: and eax, edx
    *(bytes<0>*)<sym> = t713;

    // 0x141e3fb36: add eax, eax
    *(bytes<0>*)<sym> = t714;

    // 0x141e3fb38: lea ebx, [rdx + r13]
    *(bytes<0>*)<sym> = t715;

    // 0x141e3fb42: and ebx, r15d
    *(bytes<0>*)<sym> = t716;

    // 0x141e3fb45: neg eax
    *(bytes<0>*)<sym> = t717;

    // 0x141e3fb47: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t718;

    // 0x141e3fb4b: add esi, 0x2ec1fb0
    *(bytes<0>*)<sym> = t719;

    // 0x141e3fb54: and esi, r15d
    *(bytes<0>*)<sym> = t720;

    // 0x141e3fb62: and r10d, 0x58ae278
    *(bytes<0>*)<sym> = t721;

    // 0x141e3fb6c: cmp ebx, edx
    *(bytes<0>*)<sym> = t722;

    // 0x141e3fb74: cmp esi, ebx
    *(bytes<0>*)<sym> = t723;

    // 0x141e3fb87: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5997;

    // 0x141e3fb8b: add ecx, r13d
    *(bytes<0>*)<sym> = t724;

    // 0x141e3fb94: lea r8d, [rcx + r9]
    *(bytes<0>*)<sym> = t725;

    // 0x141e3fb9b: sub r8d, r10d
    *(bytes<0>*)<sym> = t726;

    // 0x141e3fb9e: sub r8d, edx
    *(bytes<0>*)<sym> = t727;

    // 0x141e3fbab: and ebx, r15d
    *(bytes<0>*)<sym> = t728;

    // 0x141e3fbae: and edi, r15d
    *(bytes<0>*)<sym> = t729;

    // 0x141e3fbbe: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t730;

    // 0x141e3fbca: cmp ebx, r9d
    *(bytes<0>*)<sym> = t731;

    // 0x141e3fbd3: cmp edi, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x141e3fbd8: or r10d, edx
    *(bytes<0>*)<sym> = t733;

    // 0x141e3fbdb: neg r10d
    *(bytes<0>*)<sym> = t734;

    // 0x141e3fbde: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t735;

    // 0x141e3fbf8: movzx eax, cl
    *(bytes<0>*)<sym> = t736;
    *(bytes<0>*)<sym> = t737;

    // 0x141e3fc2b: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t738;
    *(uint8_t*)0x7fff001fee06 = t739;
    *(uint8_t*)0x7fff001fee05 = t740;
    *(uint8_t*)0x7fff001fee04 = t741;
    *(uint8_t*)0x7fff001fee03 = t742;
    *(uint8_t*)0x7fff001fee02 = t743;
    *(uint8_t*)0x7fff001fee01 = t744;
    *(uint64_t*)0x7fff001fee00 = v6276;

    // 0x141e3fc3d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t745;
    *(uint8_t*)0x7fff001fedb6 = t746;
    *(uint8_t*)0x7fff001fedb5 = t747;
    *(uint8_t*)0x7fff001fedb4 = t748;
    *(uint8_t*)0x7fff001fedb3 = t602;
    *(uint8_t*)0x7fff001fedb2 = t603;
    *(uint8_t*)0x7fff001fedb1 = t604;
    *(uint64_t*)0x7fff001fedb0 = v6304;

    // 0x141e3fc63: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t749;
    *(uint8_t*)0x7fff001fee16 = t750;
    *(uint8_t*)0x7fff001fee15 = t751;
    *(uint8_t*)0x7fff001fee14 = t752;
    *(uint8_t*)0x7fff001fee13 = t753;
    *(uint8_t*)0x7fff001fee12 = t754;
    *(uint8_t*)0x7fff001fee11 = t755;
    *(uint64_t*)0x7fff001fee10 = v6353;

    // 0x141e3fc81: movzx eax, al
    *(bytes<0>*)<sym> = t756;
    *(bytes<0>*)<sym> = t757;

    // 0x141e3fcb8: or eax, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x141e3fcbb: lea edx, [r10 + r9]
    *(bytes<0>*)<sym> = t758;

    // 0x141e3fcc3: mov ecx, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x141e3fcc6: and ecx, r15d
    *(bytes<0>*)<sym> = t759;

    // 0x141e3fcc9: and esi, r15d
    *(bytes<0>*)<sym> = t760;

    // 0x141e3fcdd: mov r8d, eax
    *(bytes<0>*)<sym> = t761;

    // 0x141e3fce0: and r8d, r15d
    *(bytes<0>*)<sym> = t762;

    // 0x141e3fce3: lea r11d, [rax + r13]
    *(bytes<0>*)<sym> = t761;

    // 0x141e3fce7: or eax, r13d
    *(bytes<0>*)<sym> = t761;

    // 0x141e3fcec: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e3fcf4: cmp edx, esi
    *(bytes<0>*)<sym> = t763;

    // 0x141e3fcff: and esi, r15d
    *(bytes<0>*)<sym> = t764;

    // 0x141e3fd05: sub r11d, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x141e3fd08: and r15d, r11d
    *(bytes<0>*)<sym> = t766;

    // 0x141e3fd20: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e3fd2a: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e3fd3b: cmp r15d, esi
    *(bytes<0>*)<sym> = t767;

    // 0x141e3fd49: mov qword ptr [rsi], r11
    *(uint8_t*)0x7fff001fee47 = t768;
    *(uint8_t*)0x7fff001fee46 = t769;
    *(uint8_t*)0x7fff001fee45 = t770;
    *(uint8_t*)0x7fff001fee44 = t771;
    *(uint8_t*)0x7fff001fee43 = t772;
    *(uint8_t*)0x7fff001fee42 = t773;
    *(uint8_t*)0x7fff001fee41 = t774;
    *(uint64_t*)0x7fff001fee40 = v6696;

    // 0x141e3fd53: mov qword ptr [rsi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t775;
    *(uint8_t*)0x7fff001fee4e = t776;
    *(uint8_t*)0x7fff001fee4d = t777;
    *(uint8_t*)0x7fff001fee4c = t778;
    *(uint8_t*)0x7fff001fee4b = t779;
    *(uint8_t*)0x7fff001fee4a = t780;
    *(uint8_t*)0x7fff001fee49 = t781;
    *(uint64_t*)0x7fff001fee48 = v6709;

    // 0x141e3fd5b: mov qword ptr [rsi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t782;
    *(uint8_t*)0x7fff001fee76 = t783;
    *(uint8_t*)0x7fff001fee75 = t784;
    *(uint8_t*)0x7fff001fee74 = t785;
    *(uint8_t*)0x7fff001fee73 = t786;
    *(uint8_t*)0x7fff001fee72 = t787;
    *(uint8_t*)0x7fff001fee71 = t788;
    *(uint64_t*)0x7fff001fee70 = v6722;

    // 0x141e3fd5f: mov qword ptr [rsi + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t789;
    *(uint8_t*)0x7fff001fee96 = t790;
    *(uint8_t*)0x7fff001fee95 = t791;
    *(uint8_t*)0x7fff001fee94 = t792;
    *(uint8_t*)0x7fff001fee93 = t793;
    *(uint8_t*)0x7fff001fee92 = t794;
    *(uint8_t*)0x7fff001fee91 = t795;
    *(uint64_t*)0x7fff001fee90 = v6336;

    // 0x141e3fd63: mov qword ptr [rsi + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t796;
    *(uint8_t*)0x7fff001feeee = t797;
    *(uint8_t*)0x7fff001feeed = t798;
    *(uint8_t*)0x7fff001feeec = t799;
    *(uint8_t*)0x7fff001feeeb = t800;
    *(uint8_t*)0x7fff001feeea = t801;
    *(uint8_t*)0x7fff001feee9 = t802;
    *(uint64_t*)0x7fff001feee8 = v6434;

    // 0x141e3fd71: add eax, ecx
    *(bytes<0>*)<sym> = t803;

    // 0x141e3fd73: neg eax
    *(bytes<0>*)<sym> = t804;

    // 0x141e3fd75: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t805;

    // 0x141e3fd9a: movzx eax, r10b
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x141e3fdb7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t808;
    *(uint8_t*)0x7fff001fef2e = t809;
    *(uint8_t*)0x7fff001fef2d = t810;
    *(uint8_t*)0x7fff001fef2c = t811;
    *(uint8_t*)0x7fff001fef2b = t812;
    *(uint8_t*)0x7fff001fef2a = t813;
    *(uint8_t*)0x7fff001fef29 = t814;
    *(uint64_t*)0x7fff001fef28 = v6875;

    // 0x141e3fe51: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t815;
    *(uint8_t*)0x7fff001fef36 = t816;
    *(uint8_t*)0x7fff001fef35 = t817;
    *(uint8_t*)0x7fff001fef34 = t818;
    *(uint8_t*)0x7fff001fef33 = t819;
    *(uint8_t*)0x7fff001fef32 = t820;
    *(uint8_t*)0x7fff001fef31 = t821;
    *(uint64_t*)0x7fff001fef30 = v7040;

    // 0x141e3fe5d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t822;
    *(uint8_t*)0x7fff001fef46 = t823;
    *(uint8_t*)0x7fff001fef45 = t824;
    *(uint8_t*)0x7fff001fef44 = t825;
    *(uint8_t*)0x7fff001fef43 = t826;
    *(uint8_t*)0x7fff001fef42 = t827;
    *(uint8_t*)0x7fff001fef41 = t828;
    *(uint64_t*)0x7fff001fef40 = v7059;

    // 0x141e3feb7: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t829;
    *(uint8_t*)0x7fff001fef9e = t830;
    *(uint8_t*)0x7fff001fef9d = t831;
    *(uint8_t*)0x7fff001fef9c = t832;
    *(uint8_t*)0x7fff001fef9b = t833;
    *(uint8_t*)0x7fff001fef9a = t834;
    *(uint8_t*)0x7fff001fef99 = t835;
    *(uint64_t*)0x7fff001fef98 = v7142;

    // 0x141e3ff14: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t836;
    *(uint8_t*)0x7fff001fefb6 = t837;
    *(uint8_t*)0x7fff001fefb5 = t838;
    *(uint8_t*)0x7fff001fefb4 = t839;
    *(uint8_t*)0x7fff001fefb3 = t840;
    *(uint8_t*)0x7fff001fefb2 = t841;
    *(uint8_t*)0x7fff001fefb1 = t842;
    *(uint64_t*)0x7fff001fefb0 = v7273;

    // 0x141e3ff9f: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t843;
    *(uint8_t*)0x7fff001fefde = t844;
    *(uint8_t*)0x7fff001fefdd = t845;
    *(uint8_t*)0x7fff001fefdc = t846;
    *(uint8_t*)0x7fff001fefdb = t847;
    *(uint8_t*)0x7fff001fefda = t848;
    *(uint8_t*)0x7fff001fefd9 = t849;
    *(uint64_t*)0x7fff001fefd8 = v7414;

    // 0x141e3ffb8: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t850;
    *(uint8_t*)0x7fff001fefe6 = t851;
    *(uint8_t*)0x7fff001fefe5 = t852;
    *(uint8_t*)0x7fff001fefe4 = t853;
    *(uint8_t*)0x7fff001fefe3 = t854;
    *(uint8_t*)0x7fff001fefe2 = t855;
    *(uint8_t*)0x7fff001fefe1 = t856;
    *(uint64_t*)0x7fff001fefe0 = v7443;

    // 0x14044639d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x63;
    *(uint64_t*)0x7fff001fee38 = 0x1404463a2;

    // 0x1404463aa: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x63;
    *(uint64_t*)0x7fff001feff8 = 0x1404463ae;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t857;
    *(uint8_t*)0x7fff001feff6 = t858;
    *(uint8_t*)0x7fff001feff5 = t859;
    *(uint8_t*)0x7fff001feff4 = t860;
    *(uint8_t*)0x7fff001feff3 = t861;
    *(uint8_t*)0x7fff001feff2 = t862;
    *(uint8_t*)0x7fff001feff1 = t863;
    *(uint64_t*)0x7fff001feff0 = v7648;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t864;
    *(uint8_t*)0x7fff001fefee = t865;
    *(uint8_t*)0x7fff001fefed = t866;
    *(uint8_t*)0x7fff001fefec = t867;
    *(uint8_t*)0x7fff001fefeb = t868;
    *(uint8_t*)0x7fff001fefea = t869;
    *(uint8_t*)0x7fff001fefe9 = t870;
    *(uint64_t*)0x7fff001fefe8 = v7656;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t871;
    *(uint8_t*)0x7fff001fefe6 = t872;
    *(uint8_t*)0x7fff001fefe5 = t873;
    *(uint8_t*)0x7fff001fefe4 = t874;
    *(uint8_t*)0x7fff001fefe3 = t875;
    *(uint8_t*)0x7fff001fefe2 = t876;
    *(uint8_t*)0x7fff001fefe1 = t877;
    *(uint64_t*)0x7fff001fefe0 = v7688;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t878;
    *(uint8_t*)0x7fff001fefde = t879;
    *(uint8_t*)0x7fff001fefdd = t880;
    *(uint8_t*)0x7fff001fefdc = t881;
    *(uint8_t*)0x7fff001fefdb = t882;
    *(uint8_t*)0x7fff001fefda = t883;
    *(uint8_t*)0x7fff001fefd9 = t884;
    *(uint64_t*)0x7fff001fefd8 = v7686;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xf4afcff5f65b9c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xf4afcff5f65b9ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xf4afcff5f65b9cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xf4afcff5f65b9ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xf4afcff5f65b9d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xf4afcff5f65b9d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xf4afcff5f65b9d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xf4afcff5f65b9d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xf4afcff5f65b9d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xf4afcff5f65b9da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xf4afcff5f65b9dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xf4afcff5f65b9de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xf4afcff5f65b9e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xf4afcff5f65b9e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xf4afcff5f65b9e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xf4afcff5f65b9e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xf4afcff5f65b9e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xf4afcff5f65b9ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xf4afcff5f65b9ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xf4afcff5f65b9ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xf4afcff5f65b9f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xf4afcff5f65b9f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xf4afcff5f65b9f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0xf4afcff5f65b9f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0xf4afcff5f65b9f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0xf4afcff5f65b9fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0xf4afcff5f65b9fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0xf4afcff5f65b9fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0xf4afcff5f65ba00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0xf4afcff5f65ba02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0xf4afcff5f65ba04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0xf4afcff5f65ba06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0xf4afcff5f65ba08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0xf4afcff5f65ba0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0xf4afcff5f65ba0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0xf4afcff5f65ba0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0xf4afcff5f65ba10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0xf4afcff5f65ba12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0xf4afcff5f65ba14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0xf4afcff5f65ba16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0xf4afcff5f65ba18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0xf4afcff5f65ba1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0xf4afcff5f65ba1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;
```
