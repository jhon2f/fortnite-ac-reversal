# Devirtualized pseudocode — chain driver_14041e176

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e176` |
| seed | `0x116aad93156ac6f0` |
| insns_emulated | `3914` |
| expected_insns | `3211` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1183 |
| raw mem_writes | 6514 |
| stmts after lifting | 2581 |
| constant-only writes before fold | 1279 |
| constant-only writes after fold  | 1279 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a62
```

## CSE common sub-expressions

```
    t1 = (v3722 >> 0x3e)
    t2 = zext<?>(v3744)
    t3 = zext<?>(v3764)
    t4 = zext<?>(v3769)
    t5 = zext<?>(v3778)
    t6 = zext<?>(v3786)
    t7 = concat(0x0, (((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3820)
    t9 = concat(extract<63:8>(v3821), ((v3828 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3832)
   t11 = concat(extract<63:8>(v3833), ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))
   t12 = (v3842 >> 0x1f)
   t13 = concat(0x0, ((v3863 == 0) ? 0x1 : 0x0))
   t14 = zext<?>(v3867)
   t15 = zext<?>(v3876)
   t16 = zext<?>(v3885)
   t17 = zext<?>(v3894)
   t18 = zext<?>(v3903)
   t19 = zext<?>(v3913)
   t20 = concat(extract<63:8>(v3914), (((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0))
   t21 = concat(extract<63:8>(v3914), ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0))))
   t22 = concat(extract<63:8>(v3904), ((v3943 == 0) ? 0x1 : 0x0))
   t23 = concat(extract<63:8>(v3779), ((v3943 == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, (((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)))
   t25 = concat(0x0, ((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)))
   t26 = concat(0x0, (((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724)))
   t27 = concat(0x0, -((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))))
   t28 = (v3886 << 0x1f)
   t29 = (v3787 | v3979)
   t30 = concat(0x0, (-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))))
   t31 = zext<?>(v4002)
   t32 = (v4003 << 0x3e)
   t33 = (v3986 & v4012)
   t34 = (v4014 | v4005)
   t35 = (v4030 ^ v4028)
   t36 = (v4032 * v4028)
   t37 = (v4043 >> 0x3c)
   t38 = (v4052 >> 0x20)
   t39 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t40 = (v4070 ^ v4068)
   t41 = (v4072 * v4068)
   t42 = (v4083 >> 0x3c)
   t43 = (v4092 >> 0x20)
   t44 = (v4094 >> (zext<64>(extract<7:0>(v4085)) & 0x3f))
   t45 = (v4061 ^ v4039)
   t46 = (v4108 * v4028)
   t47 = (v4101 ^ v4079)
   t48 = (v4119 * v4068)
   t49 = (v4115 ^ v4126)
   t50 = (v4137 ^ v4130)
   t51 = (v4148 ^ v4146)
   t52 = (v4150 * v4146)
   t53 = (v4161 >> 0x3c)
   t54 = (v4170 >> 0x20)
   t55 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t56 = (v4179 ^ v4157)
   t57 = (v4186 * v4146)
   t58 = (v4193 ^ v4126)
   t59 = (v4204 ^ v4197)
   t60 = (v4206 | v4139)
   t61 = (v4021 ^ v4220)
   t62 = (v4222 * v4220)
   t63 = (v4233 >> 0x3c)
   t64 = (v4242 >> 0x20)
   t65 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t66 = (v4251 ^ v4229)
   t67 = (v4258 * v4220)
   t68 = (v4265 ^ v4126)
   t69 = (v4276 ^ v4269)
   t70 = zext<?>(v4285)
   t71 = concat(extract<63:8>(v4286), ((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2))
   t72 = concat(extract<63:8>(v4286), (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1))
   t73 = (v4311 >> 0x3f)
   t74 = zext<?>(v4320)
   t75 = concat(0x0, (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1))
   t76 = concat(0x0, ((((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1) & extract<7:0>(v4313)))
   t77 = concat(0x0, (((((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1) & extract<7:0>(v4313)) ^ (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1)))
   t78 = (v4278 | v4213)
   t79 = concat(0x0, ~((((((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1) & extract<7:0>(v4313)) ^ (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1))))
   t80 = concat(extract<63:8>(v4213), ((v4356 == 0) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v4213), (((v4356 == 0) ? 0x1 : 0x0) & ~((((((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1) & extract<7:0>(v4313)) ^ (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1)))))
   t82 = concat(0x0, (((v4356 == 0) ? 0x1 : 0x0) & ~((((((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1) & extract<7:0>(v4313)) ^ (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1)))))
   t83 = concat(0x0, ((((v4356 == 0) ? 0x1 : 0x0) & ~((((((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1) & extract<7:0>(v4313)) ^ (((-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0)))) & 0x2) >> 0x1)))) & extract<7:0>(v4313)))
   t84 = zext<?>(v4421)
   t85 = (v4424 * v4422)
   t86 = (v4405 + v4426)
   t87 = (v4455 - v4440)
   t88 = (v4471 + v4463)
   t89 = (v4502 * v4422)
   t90 = (v4520 + v4528)
   t91 = (v4560 - v4568)
   t92 = (v4582 + v4572)
   t93 = (v4440 + v4783)
   t94 = (v4580 + v4783)
   t95 = (v5006 * v4422)
   t96 = (v5036 + v5044)
   t97 = (v5074 - v5092)
   t98 = (v5082 + v5092)
   t99 = (v5231 ^ v5227)
  t100 = (v5233 * v5227)
  t101 = (v5244 >> 0x3c)
  t102 = (v5253 >> 0x20)
  t103 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
  t104 = (v5271 ^ v5269)
  t105 = (v5273 * v5269)
  t106 = (v5284 >> 0x3c)
  t107 = (v5293 >> 0x20)
  t108 = (v5295 >> (zext<64>(extract<7:0>(v5286)) & 0x3f))
  t109 = (v5262 ^ v5240)
  t110 = (v5309 * v5227)
  t111 = (v5302 ^ v5280)
  t112 = (v5320 * v5269)
  t113 = (v5316 ^ v5327)
  t114 = (v5338 + v5331)
  t115 = (v5350 ^ v5348)
  t116 = (v5352 * v5348)
  t117 = (v5363 >> 0x3c)
  t118 = (v5372 >> 0x20)
  t119 = (v5374 >> (zext<64>(extract<7:0>(v5365)) & 0x3f))
  t120 = (v5381 ^ v5359)
  t121 = (v5388 * v5348)
  t122 = (v5395 ^ v5327)
  t123 = (v5406 ^ v5399)
  t124 = (v5417 ^ v5415)
  t125 = (v5419 * v5415)
  t126 = (v5430 >> 0x3c)
  t127 = (v5439 >> 0x20)
  t128 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
  t129 = (v5448 ^ v5426)
  t130 = (v5455 * v5415)
  t131 = (v5462 ^ v5327)
  t132 = (v5473 ^ v5466)
  t133 = (v5475 | v5408)
  t134 = concat(0x0, ((v5494 == 1) ? 0x1 : 0x0))
  t135 = (v5500 ^ v5498)
  t136 = (v5502 * v5498)
  t137 = (v5513 >> 0x3c)
  t138 = (v5522 >> 0x20)
  t139 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
  t140 = (v5531 ^ v5509)
  t141 = (v5538 * v5498)
  t142 = (v5545 ^ v5327)
  t143 = concat(0x0, ((v5564 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5574)
  t145 = (v5340 * v5582)
  t146 = (v5668 - v5664)
  t147 = (v5678 + v5670)
  t148 = (v5688 + v5664)
  t149 = (v5898 - v5734)
  t150 = (v5734 + v5921)
  t151 = (v5927 - v5925)
  t152 = concat(extract<63:8>(v5948), (v4420 & 0x1))
  t153 = zext<?>(v5958)
  t154 = (v5929 * v5959)
  t155 = (v6153 - v5734)
  t156 = (v6160 - v5921)
  t157 = (v6168 - v5972)
  t158 = (v6226 + v6176)
  t159 = (v6240 + v5925)
  t160 = (v6261 - v6253)
  t161 = (v6627 - v5734)
  t162 = (v6629 - v5921)
  t163 = (v6637 - v5972)
  t164 = (v6669 + v6661)
  t165 = (v6679 + v3077)
  t166 = (v6681 + v6240)
  t167 = (v6780 * v6776)
  t168 = (v6833 ^ v3168)
  t169 = (v6752 & v6835)
  t170 = (v6851 * v6778)
  t171 = (v6778 - v6842)
  t172 = (v6865 * v6867)
  t173 = (v6842 + v6869)
  t174 = -(v6873)
  t175 = (v6782 - v6873)
  t176 = (v6869 + v6907)
  t177 = (v6857 - v6937)
  t178 = (v6853 - v6873)
  t179 = (v6873 + v6907)
  t180 = (v6953 - v6907)
  t181 = (v6889 - v6907)
  t182 = (v6961 - v6907)
  t183 = (v6969 + v7003)
  t184 = (v6985 - v7003)
  t185 = (v6945 - v7003)
  t186 = (v7031 - v7003)
  t187 = (v7015 * v7041)
  t188 = (v7007 + v7043)
  t189 = (v7023 - v7043)
  t190 = (v7033 - v7043)
  t191 = (v6849 >> 0x7)
  t192 = (v7162 - v7155)
  t193 = (v7172 | v6867)
  t194 = (v7176 * v7164)
  t195 = (v7200 - v7155)
  t196 = (v7202 - v7196)
  t197 = (v7164 - v7196)
  t198 = (v7196 + v7155)
  t199 = (v7237 + v7239)
  t200 = (v7229 - v7239)
  t201 = (v7345 * v7290)
  t202 = (v7347 + v7245)
  t203 = (v7508 * v7510)
  t204 = (v7568 - v7547)
  t205 = (v7584 + v7576)
  t206 = (v7586 * v7263)
  t207 = (v7537 - v7547)
  t208 = (v7598 - v7594)
  t209 = (v7632 - v7547)
  t210 = (v7660 - v7594)
  t211 = (v7594 + v7640)
  t212 = zext<?>(v7712)
  t213 = zext<?>(v7720)
  t214 = -(v7710)
  t215 = zext<?>(v7755)
  t216 = zext<?>(v7760)
  t217 = zext<?>(v7768)
  t218 = (v7785 >> 0x1f)
  t219 = zext<?>(v7796)
  t220 = zext<?>(v7799)
  t221 = zext<?>(v7818)
  t222 = zext<?>(v7821)
  t223 = concat(0x0, (((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7873)
  t225 = zext<?>(v7889)
  t226 = zext<?>(v7898)
  t227 = (v7890 << 0x1f)
  t228 = (v7787 >> 0x3e)
  t229 = concat(0x0, extract<7:0>(v7931))
  t230 = concat(extract<63:8>(v7913), 0x0)
  t231 = (0x75153 + (v8031 + v8033))
  t232 = concat(extract<63:8>(v7698), (((~(v8025) & ~(v8029)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v8111)
  t234 = zext<?>(v8120)
  t235 = concat(extract<63:8>(v8121), ((v8134 == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, v7946)
  t237 = concat(0x0, ((((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)))
  t238 = concat(0x0, (((((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)) | (((~(v8025) & ~(v8029)) == 1) ? 0x1 : 0x0)))
  t239 = concat(0x0, ((((((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)) | (((~(v8025) & ~(v8029)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7931)))
  t240 = concat(0x0, (v7946 - ((((((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)) | (((~(v8025) & ~(v8029)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7931))))
  t241 = (v8186 & v8184)
  t242 = zext<?>(v8196)
  t243 = (v8197 << 0x3e)
  t244 = (v8188 | v8199)
  t245 = (v8253 - v8213)
  t246 = (v8274 * v8255)
  t247 = (v8281 + v8213)
  t248 = (v8320 * v8322)
  t249 = (v8318 - v8324)
  t250 = (v8336 - v8308)
  t251 = (v8328 + v8310)
  t252 = (v8354 + v8338)
  t253 = (v8338 + v7512)
  t254 = (v8324 + v6814)
  t255 = (v8346 - v8382)
  t256 = (v8364 - v8382)
  t257 = (v8372 + v8382)
  t258 = (v8386 * v8272)
  t259 = (v8394 - v8410)
  t260 = (v8402 + v8410)
  t261 = (v8457 | v8380)
  t262 = (v8459 | v8466)
  t263 = (v8468 | v8272)
  t264 = (v8482 - v8484)
  t265 = (v8475 * v8486)
  t266 = (v8498 - v8484)
  t267 = (v8500 - v8494)
  t268 = (v8520 + v8484)
  t269 = -(v8547)
  t270 = (v8592 * v8584)
  t271 = -(v8594)
  t272 = (v8584 - v8594)
  t273 = (v8610 + v8628)
  t274 = (v8620 - v8628)
  t275 = (v8640 * v7283)
  t276 = (v8648 + v8632)
  t277 = (v8837 * v8455)
  t278 = (v8841 + v8856)
  t279 = (v8841 - v8860)
  t280 = (v8872 + v8864)
  t281 = (v8864 - v8882)
  t282 = (v8856 + v8886)
  t283 = (v8894 * v8683)
  t284 = (v8839 * v8906)
  t285 = (v8886 - v8902)
  t286 = (v8906 + v8912)
  t287 = (v8940 + v8932)
  t288 = (v8908 + v8809)
  t289 = (v8954 + v8860)
  t290 = (v8962 + v8882)
  t291 = (v8970 + v8902)
  t292 = (v9002 + v8994)
  t293 = (v9004 + v8035)
  t294 = (v9188 * v9186)
  t295 = (v9194 >> 0x20)
  t296 = (v9203 >> 0x3c)
  t297 = (v9196 >> (zext<64>(extract<7:0>(v9205)) & 0x3f))
  t298 = (v9212 ^ v9190)
  t299 = (v9221 * v9186)
  t300 = (v9228 ^ v9182)
  t301 = (v9184 << 0x30)
  t302 = (v9239 | v9078)
  t303 = (v9253 * v9232)
  t304 = -(v9255)
  t305 = (v9271 * v9232)
  t306 = (v9277 ^ v9182)
  t307 = (v9279 ^ v9273)
  t308 = (v9293 * v9232)
  t309 = (v9299 - v9295)
  t310 = extract<63:56>(v2048)
  t311 = extract<55:48>(v2048)
  t312 = extract<47:40>(v2048)
  t313 = extract<39:32>(v2048)
  t314 = extract<31:24>(v2048)
  t315 = extract<23:16>(v2048)
  t316 = extract<15:8>(v2048)
  t317 = extract<63:56>(v2050)
  t318 = extract<55:48>(v2050)
  t319 = extract<47:40>(v2050)
  t320 = extract<39:32>(v2050)
  t321 = extract<31:24>(v2050)
  t322 = extract<23:16>(v2050)
  t323 = extract<15:8>(v2050)
  t324 = extract<63:56>(v2054)
  t325 = extract<55:48>(v2054)
  t326 = extract<47:40>(v2054)
  t327 = extract<39:32>(v2054)
  t328 = extract<31:24>(v2054)
  t329 = extract<23:16>(v2054)
  t330 = extract<15:8>(v2054)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2051)
  t346 = extract<55:48>(v2051)
  t347 = extract<47:40>(v2051)
  t348 = extract<39:32>(v2051)
  t349 = extract<31:24>(v2051)
  t350 = extract<23:16>(v2051)
  t351 = extract<15:8>(v2051)
  t352 = extract<63:56>(v2053)
  t353 = extract<55:48>(v2053)
  t354 = extract<47:40>(v2053)
  t355 = extract<39:32>(v2053)
  t356 = extract<31:24>(v2053)
  t357 = extract<23:16>(v2053)
  t358 = extract<15:8>(v2053)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2057)
  t367 = extract<55:48>(v2057)
  t368 = extract<47:40>(v2057)
  t369 = extract<39:32>(v2057)
  t370 = extract<31:24>(v2057)
  t371 = extract<23:16>(v2057)
  t372 = extract<15:8>(v2057)
  t373 = extract<63:56>(v2403)
  t374 = extract<55:48>(v2403)
  t375 = extract<47:40>(v2403)
  t376 = extract<39:32>(v2403)
  t377 = extract<31:24>(v2403)
  t378 = extract<23:16>(v2403)
  t379 = extract<15:8>(v2403)
  t380 = extract<63:56>(v2059)
  t381 = extract<55:48>(v2059)
  t382 = extract<47:40>(v2059)
  t383 = extract<39:32>(v2059)
  t384 = extract<31:24>(v2059)
  t385 = extract<23:16>(v2059)
  t386 = extract<15:8>(v2059)
  t387 = extract<63:56>(v2049)
  t388 = extract<55:48>(v2049)
  t389 = extract<47:40>(v2049)
  t390 = extract<39:32>(v2049)
  t391 = extract<31:24>(v2049)
  t392 = extract<23:16>(v2049)
  t393 = extract<15:8>(v2049)
  t394 = extract<63:56>(v3090)
  t395 = extract<55:48>(v3090)
  t396 = extract<47:40>(v3090)
  t397 = extract<39:32>(v3090)
  t398 = extract<31:24>(v3090)
  t399 = extract<23:16>(v3090)
  t400 = extract<15:8>(v3090)
  t401 = extract<63:56>(v3103)
  t402 = extract<55:48>(v3103)
  t403 = extract<47:40>(v3103)
  t404 = extract<39:32>(v3103)
  t405 = extract<31:24>(v3103)
  t406 = extract<23:16>(v3103)
  t407 = extract<15:8>(v3103)
  t408 = extract<63:56>(v3116)
  t409 = extract<55:48>(v3116)
  t410 = extract<47:40>(v3116)
  t411 = extract<39:32>(v3116)
  t412 = extract<31:24>(v3116)
  t413 = extract<23:16>(v3116)
  t414 = extract<15:8>(v3116)
  t415 = extract<63:56>(v3129)
  t416 = extract<55:48>(v3129)
  t417 = extract<47:40>(v3129)
  t418 = extract<39:32>(v3129)
  t419 = extract<31:24>(v3129)
  t420 = extract<23:16>(v3129)
  t421 = extract<15:8>(v3129)
  t422 = extract<63:56>(v3155)
  t423 = extract<55:48>(v3155)
  t424 = extract<47:40>(v3155)
  t425 = extract<39:32>(v3155)
  t426 = extract<31:24>(v3155)
  t427 = extract<23:16>(v3155)
  t428 = extract<15:8>(v3155)
  t429 = extract<63:56>(v3168)
  t430 = extract<55:48>(v3168)
  t431 = extract<47:40>(v3168)
  t432 = extract<39:32>(v3168)
  t433 = extract<31:24>(v3168)
  t434 = extract<23:16>(v3168)
  t435 = extract<15:8>(v3168)
  t436 = extract<63:56>(v3181)
  t437 = extract<55:48>(v3181)
  t438 = extract<47:40>(v3181)
  t439 = extract<39:32>(v3181)
  t440 = extract<31:24>(v3181)
  t441 = extract<23:16>(v3181)
  t442 = extract<15:8>(v3181)
  t443 = extract<63:56>(v3194)
  t444 = extract<55:48>(v3194)
  t445 = extract<47:40>(v3194)
  t446 = extract<39:32>(v3194)
  t447 = extract<31:24>(v3194)
  t448 = extract<23:16>(v3194)
  t449 = extract<15:8>(v3194)
  t450 = -(extract<31:0>(v3720))
  t451 = extract<31:0>(v3720)
  t452 = -(v3764)
  t453 = (v3769 & 0x7fffffff)
  t454 = (v3744 & 0x7fffffff)
  t455 = (v3778 - v3786)
  t456 = extract<31:0>(v3809)
  t457 = (v3820 & 0x7fffffff)
  t458 = (extract<31:0>(v3844) + extract<31:0>(v3865))
  t459 = -(v3867)
  t460 = (v3876 + extract<31:0>(v3809))
  t461 = (v3894 & 0x7fffffff)
  t462 = (v3885 & 0x7fffffff)
  t463 = (v3903 - v3913)
  t464 = (-((((((v3863 == 0) ? 0x1 : 0x0) & ((v3943 == 1) ? 0x1 : 0x0)) | ((v3943 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3724))) + ((((~(v3923) & ~(v3927)) == 1) ? 0x1 : 0x0) | ((((~(v3803) & ~(v3807)) == 1) ? 0x1 : 0x0) & ((v3828 == 1) ? 0x1 : 0x0))))
  t465 = zext<?>(v4001)
  t466 = extract<31:0>(v3993)
  t467 = extract<31:0>(v4313)
  t468 = zext<?>(v4420)
  t469 = extract<63:56>(v4422)
  t470 = extract<55:48>(v4422)
  t471 = extract<47:40>(v4422)
  t472 = extract<39:32>(v4422)
  t473 = extract<31:24>(v4421)
  t474 = extract<23:16>(v4421)
  t475 = extract<15:8>(v4421)
  t476 = extract<63:56>(v4810)
  t477 = extract<55:48>(v4810)
  t478 = extract<47:40>(v4810)
  t479 = extract<39:32>(v4810)
  t480 = extract<31:24>(v4810)
  t481 = extract<23:16>(v4810)
  t482 = extract<15:8>(v4810)
  t483 = extract<63:56>(v5116)
  t484 = extract<55:48>(v5116)
  t485 = extract<47:40>(v5116)
  t486 = extract<39:32>(v5116)
  t487 = extract<31:24>(v5116)
  t488 = extract<23:16>(v5116)
  t489 = extract<15:8>(v5116)
  t490 = (v5549 - v5556)
  t491 = (extract<31:0>(v5572) & extract<31:0>(v5496))
  t492 = extract<63:56>(v5575)
  t493 = extract<55:48>(v5575)
  t494 = extract<47:40>(v5575)
  t495 = extract<39:32>(v5575)
  t496 = extract<31:24>(v5574)
  t497 = extract<23:16>(v5574)
  t498 = extract<15:8>(v5574)
  t499 = extract<63:56>(v5925)
  t500 = extract<55:48>(v5925)
  t501 = extract<47:40>(v5925)
  t502 = extract<39:32>(v5925)
  t503 = extract<31:24>(v5925)
  t504 = extract<23:16>(v5925)
  t505 = extract<15:8>(v5925)
  t506 = (v4420 & 0x1)
  t507 = zext<?>(v5957)
  t508 = extract<63:56>(v5959)
  t509 = extract<55:48>(v5959)
  t510 = extract<47:40>(v5959)
  t511 = extract<39:32>(v5959)
  t512 = extract<31:24>(v5958)
  t513 = extract<23:16>(v5958)
  t514 = extract<15:8>(v5958)
  t515 = extract<63:56>(v6240)
  t516 = extract<55:48>(v6240)
  t517 = extract<47:40>(v6240)
  t518 = extract<39:32>(v6240)
  t519 = extract<31:24>(v6240)
  t520 = extract<23:16>(v6240)
  t521 = extract<15:8>(v6240)
  t522 = extract<63:56>(v6720)
  t523 = extract<55:48>(v6720)
  t524 = extract<47:40>(v6720)
  t525 = extract<39:32>(v6720)
  t526 = extract<31:24>(v6720)
  t527 = extract<23:16>(v6720)
  t528 = extract<15:8>(v6720)
  t529 = extract<63:56>(v7117)
  t530 = extract<55:48>(v7117)
  t531 = extract<47:40>(v7117)
  t532 = extract<39:32>(v7117)
  t533 = extract<31:24>(v7117)
  t534 = extract<23:16>(v7117)
  t535 = extract<15:8>(v7117)
  t536 = extract<63:56>(v7176)
  t537 = extract<55:48>(v7176)
  t538 = extract<47:40>(v7176)
  t539 = extract<39:32>(v7176)
  t540 = extract<31:24>(v7176)
  t541 = extract<23:16>(v7176)
  t542 = extract<15:8>(v7176)
  t543 = extract<63:56>(v7155)
  t544 = extract<55:48>(v7155)
  t545 = extract<47:40>(v7155)
  t546 = extract<39:32>(v7155)
  t547 = extract<31:24>(v7155)
  t548 = extract<23:16>(v7155)
  t549 = extract<15:8>(v7155)
  t550 = extract<63:56>(v7265)
  t551 = extract<55:48>(v7265)
  t552 = extract<47:40>(v7265)
  t553 = extract<39:32>(v7265)
  t554 = extract<63:56>(v7283)
  t555 = extract<55:48>(v7283)
  t556 = extract<47:40>(v7283)
  t557 = extract<39:32>(v7283)
  t558 = extract<63:56>(v7351)
  t559 = extract<55:48>(v7351)
  t560 = extract<47:40>(v7351)
  t561 = extract<39:32>(v7351)
  t562 = extract<31:24>(v7351)
  t563 = extract<23:16>(v7351)
  t564 = extract<15:8>(v7351)
  t565 = extract<63:56>(v7512)
  t566 = extract<55:48>(v7512)
  t567 = extract<47:40>(v7512)
  t568 = extract<39:32>(v7512)
  t569 = extract<31:24>(v7512)
  t570 = extract<23:16>(v7512)
  t571 = extract<15:8>(v7512)
  t572 = extract<31:0>(v7710)
  t573 = (v7755 & 0x7fffffff)
  t574 = (v7720 & 0x7fffffff)
  t575 = extract<31:0>(v7789)
  t576 = (v7796 & 0x7fffffff)
  t577 = -(v7768)
  t578 = (v7818 & 0x7fffffff)
  t579 = -(extract<31:0>(v7861))
  t580 = (0x7fffffff & v7889)
  t581 = extract<63:56>(v7913)
  t582 = extract<55:48>(v7913)
  t583 = extract<47:40>(v7913)
  t584 = extract<39:32>(v7913)
  t585 = extract<31:24>(v7913)
  t586 = extract<23:16>(v7913)
  t587 = extract<15:8>(v7913)
  t588 = extract<63:56>(v7931)
  t589 = extract<55:48>(v7931)
  t590 = extract<47:40>(v7931)
  t591 = extract<39:32>(v7931)
  t592 = extract<31:24>(v7931)
  t593 = extract<23:16>(v7931)
  t594 = extract<15:8>(v7931)
  t595 = (v7898 - v7873)
  t596 = extract<63:56>(v8035)
  t597 = extract<55:48>(v8035)
  t598 = extract<47:40>(v8035)
  t599 = extract<39:32>(v8035)
  t600 = extract<31:24>(v8035)
  t601 = extract<23:16>(v8035)
  t602 = extract<15:8>(v8035)
  t603 = extract<63:56>(v8061)
  t604 = extract<55:48>(v8061)
  t605 = extract<47:40>(v8061)
  t606 = extract<39:32>(v8061)
  t607 = extract<31:24>(v8061)
  t608 = extract<23:16>(v8061)
  t609 = extract<15:8>(v8061)
  t610 = extract<63:56>(v8074)
  t611 = extract<55:48>(v8074)
  t612 = extract<47:40>(v8074)
  t613 = extract<39:32>(v8074)
  t614 = extract<31:24>(v8074)
  t615 = extract<23:16>(v8074)
  t616 = extract<15:8>(v8074)
  t617 = extract<63:56>(v7698)
  t618 = extract<55:48>(v7698)
  t619 = extract<47:40>(v7698)
  t620 = extract<39:32>(v7698)
  t621 = extract<31:24>(v7698)
  t622 = extract<23:16>(v7698)
  t623 = extract<15:8>(v7698)
  t624 = extract<63:56>(v7747)
  t625 = extract<55:48>(v7747)
  t626 = extract<47:40>(v7747)
  t627 = extract<39:32>(v7747)
  t628 = extract<31:24>(v7747)
  t629 = extract<23:16>(v7747)
  t630 = extract<15:8>(v7747)
  t631 = (v7821 + extract<31:0>(v7861))
  t632 = -(v8111)
  t633 = (v8120 & 0x7fffffff)
  t634 = (v7946 - ((((((~(v7855) & ~(v7859)) == 1) ? 0x1 : 0x0) & ((v8134 == 1) ? 0x1 : 0x0)) | (((~(v8025) & ~(v8029)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7931)))
  t635 = zext<?>(v8195)
  t636 = extract<63:56>(v8285)
  t637 = extract<55:48>(v8285)
  t638 = extract<47:40>(v8285)
  t639 = extract<39:32>(v8285)
  t640 = extract<31:24>(v8285)
  t641 = extract<23:16>(v8285)
  t642 = extract<15:8>(v8285)
  t643 = extract<63:56>(v8436)
  t644 = extract<55:48>(v8436)
  t645 = extract<47:40>(v8436)
  t646 = extract<39:32>(v8436)
  t647 = extract<31:24>(v8436)
  t648 = extract<23:16>(v8436)
  t649 = extract<15:8>(v8436)
  t650 = extract<63:56>(v8528)
  t651 = extract<55:48>(v8528)
  t652 = extract<47:40>(v8528)
  t653 = extract<39:32>(v8528)
  t654 = extract<31:24>(v8528)
  t655 = extract<23:16>(v8528)
  t656 = extract<15:8>(v8528)
  t657 = extract<63:56>(v8563)
  t658 = extract<55:48>(v8563)
  t659 = extract<47:40>(v8563)
  t660 = extract<39:32>(v8563)
  t661 = extract<31:24>(v8563)
  t662 = extract<23:16>(v8563)
  t663 = extract<15:8>(v8563)
  t664 = extract<63:56>(v8652)
  t665 = extract<55:48>(v8652)
  t666 = extract<47:40>(v8652)
  t667 = extract<39:32>(v8652)
  t668 = extract<31:24>(v8652)
  t669 = extract<23:16>(v8652)
  t670 = extract<15:8>(v8652)
  t671 = extract<63:56>(v9060)
  t672 = extract<55:48>(v9060)
  t673 = extract<47:40>(v9060)
  t674 = extract<39:32>(v9060)
  t675 = extract<31:24>(v9060)
  t676 = extract<23:16>(v9060)
  t677 = extract<15:8>(v9060)
  t678 = extract<63:56>(v9068)
  t679 = extract<55:48>(v9068)
  t680 = extract<47:40>(v9068)
  t681 = extract<39:32>(v9068)
  t682 = extract<31:24>(v9068)
  t683 = extract<23:16>(v9068)
  t684 = extract<15:8>(v9068)
  t685 = extract<63:56>(v9100)
  t686 = extract<55:48>(v9100)
  t687 = extract<47:40>(v9100)
  t688 = extract<39:32>(v9100)
  t689 = extract<31:24>(v9100)
  t690 = extract<23:16>(v9100)
  t691 = extract<15:8>(v9100)
  t692 = extract<63:56>(v9098)
  t693 = extract<55:48>(v9098)
  t694 = extract<47:40>(v9098)
  t695 = extract<39:32>(v9098)
  t696 = extract<31:24>(v9098)
  t697 = extract<23:16>(v9098)
  t698 = extract<15:8>(v9098)
  t699 = extract<7:0>(v9246)
  t700 = (0x2 * extract<7:0>(v9246))
  t701 = (0x3 * extract<7:0>(v9246))
  t702 = (0x4 * extract<7:0>(v9246))
  t703 = (0x5 * extract<7:0>(v9246))
  t704 = (0x6 * extract<7:0>(v9246))
  t705 = (0x7 * extract<7:0>(v9246))
  t706 = (0x8 * extract<7:0>(v9246))
  t707 = (0x9 * extract<7:0>(v9246))
  t708 = (0xa * extract<7:0>(v9246))
  t709 = (0xb * extract<7:0>(v9246))
  t710 = (0xc * extract<7:0>(v9246))
  t711 = (0xd * extract<7:0>(v9246))
  t712 = (0xe * extract<7:0>(v9246))
  t713 = (0xf * extract<7:0>(v9246))
  t714 = (0x10 * extract<7:0>(v9246))
  t715 = (0x11 * extract<7:0>(v9246))
  t716 = (0x12 * extract<7:0>(v9246))
  t717 = (0x13 * extract<7:0>(v9246))
  t718 = (0x14 * extract<7:0>(v9246))
  t719 = (0x15 * extract<7:0>(v9246))
  t720 = (0x16 * extract<7:0>(v9246))
  t721 = (0x17 * extract<7:0>(v9246))
  t722 = (0x18 * extract<7:0>(v9246))
  t723 = (0x19 * extract<7:0>(v9246))
  t724 = (0x1a * extract<7:0>(v9246))
  t725 = (0x1b * extract<7:0>(v9246))
  t726 = (0x1c * extract<7:0>(v9246))
  t727 = (0x1d * extract<7:0>(v9246))
  t728 = (0x1e * extract<7:0>(v9246))
  t729 = (0x1f * extract<7:0>(v9246))
  t730 = (0x20 * extract<7:0>(v9246))
  t731 = (0x21 * extract<7:0>(v9246))
  t732 = (0x22 * extract<7:0>(v9246))
  t733 = (0x23 * extract<7:0>(v9246))
  t734 = (0x24 * extract<7:0>(v9246))
  t735 = (0x25 * extract<7:0>(v9246))
  t736 = (0x26 * extract<7:0>(v9246))
  t737 = (0x27 * extract<7:0>(v9246))
  t738 = (0x28 * extract<7:0>(v9246))
  t739 = (0x29 * extract<7:0>(v9246))
  t740 = (0x2a * extract<7:0>(v9246))
  t741 = (0x2b * extract<7:0>(v9246))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ac125: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14170ee48: mov rbp, rsp
    rbp = v2770;

    // 0x14170ee52: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14170ee5e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14170ee66: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14170ee80: mov rsi, rdx
    rsi = v2826;

    // 0x14170ee9a: mov r8, rcx
    r8 = v2832;

    // 0x14170eeb2: mov rdi, rsi
    rdi = v2828;

    // 0x14170ef3f: mov r10, rcx
    r10 = v3018;

    // 0x14170ef51: mov rbx, rdi
    rbx = v3057;

    // 0x14170ef58: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x14170ef63: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14170ef6c: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14170ef78: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14170ef81: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14170ef90: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14170ef9f: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x14170efae: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14170efbd: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14170efcc: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14170efe3: mov rsi, r14
    rsi = v2805;

    // 0x14170efe9: mov rdx, r10
    rdx = v3028;

    // 0x14170eff4: add rdx, rbx
    rdx = v3064;

    // 0x14170effe: add rdx, rsi
    rdx = v3247;

    // 0x14170f02f: mov rcx, rdx
    rcx = v3265;

    // 0x14170f03a: mov r8, rdx
    r8 = v3265;

    // 0x14170f0bc: mov rcx, r14
    rcx = v3563;

    // 0x14170f0c6: imul rcx, r13
    rcx = v3585;

    // 0x14170f0eb: mov rax, qword ptr [rax + r8]
    rax = v2908;

    // 0x14170f119: mov rax, r9
    rax = v3670;

    // 0x14170f130: mov rax, rcx
    rax = v3657;

    // 0x14170f133: mov rdx, rcx
    rdx = v3657;

    // 0x14170f13a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3116;

    // 0x14170f13e: mov r11, rcx
    r11 = v3720;

    // 0x14170f141: shr r11, 0x3e
    r11 = t1;

    // 0x14170f14f: sub r10d, ecx
    r10 = t2;

    // 0x14170f159: mov r12d, ecx
    r12 = t3;

    // 0x14170f15c: mov r8, rcx
    r8 = v3720;

    // 0x14170f15f: neg r12d
    r12 = t4;

    // 0x14170f162: and r12d, edi
    r12 = t5;

    // 0x14170f165: and r10d, edi
    r10 = t6;

    // 0x14170f16d: seta bl
    rbx = t7;

    // 0x14170f170: mov rcx, rax
    rcx = v3709;

    // 0x14170f177: lea r14d, [rbx + rcx]
    r14 = t8;

    // 0x14170f182: sete r14b
    r14 = t9;

    // 0x14170f186: mov r13d, ebx
    r13 = t10;

    // 0x14170f189: and r13b, r14b
    r13 = t11;

    // 0x14170f18c: mov rax, r8
    rax = v3767;

    // 0x14170f18f: shr rax, 0x1f
    rax = t12;

    // 0x14170f199: setne r14b
    r14 = t13;

    // 0x14170f19d: add eax, r14d
    rax = t14;

    // 0x14170f1a0: sub ecx, eax
    rcx = t15;

    // 0x14170f1a2: add ecx, ebx
    rcx = t16;

    // 0x14170f1a4: neg eax
    rax = t17;

    // 0x14170f1a6: and eax, edi
    rax = t18;

    // 0x14170f1a8: mov ebx, ecx
    rbx = t16;

    // 0x14170f1aa: and ebx, edi
    rbx = t19;

    // 0x14170f1ae: seta bl
    rbx = t20;

    // 0x14170f1b1: or bl, r13b
    rbx = t21;

    // 0x14170f1b6: setne al
    rax = t22;

    // 0x14170f1b9: sete r12b
    r12 = t23;

    // 0x14170f1bd: and r14b, r12b
    r14 = t24;

    // 0x14170f1c0: or r14b, al
    r14 = t25;

    // 0x14170f1c3: add r14b, r11b
    r14 = t26;

    // 0x14170f1c6: sub dl, r14b
    rdx = t27;

    // 0x14170f1c9: shl rcx, 0x1f
    rcx = t28;

    // 0x14170f1cd: or r10, rcx
    r10 = t29;

    // 0x14170f1d0: add dl, bl
    rdx = t30;

    // 0x14170f1d2: movzx eax, dl
    rax = t31;

    // 0x14170f1d5: shl rax, 0x3e
    rax = t32;

    // 0x14170f1e3: and r10, rcx
    r10 = t33;

    // 0x14170f1e6: or r10, rax
    r10 = t34;

    // 0x14170f1f3: mov r12, r10
    r12 = v4021;

    // 0x14170f1f6: xor r12, r14
    r12 = t35;

    // 0x14170f1f9: imul r12, r14
    r12 = t36;

    // 0x14170f1fd: mov rcx, r12
    rcx = v4039;

    // 0x14170f200: shr rcx, 0x3c
    rcx = t37;

    // 0x14170f204: mov rbx, r12
    rbx = v4039;

    // 0x14170f207: shr rbx, 0x20
    rbx = t38;

    // 0x14170f20b: shr rbx, cl
    rbx = t39;

    // 0x14170f218: mov r13, r10
    r13 = v4021;

    // 0x14170f21b: xor r13, rax
    r13 = t40;

    // 0x14170f21e: imul r13, rax
    r13 = t41;

    // 0x14170f222: mov rcx, r13
    rcx = v4079;

    // 0x14170f225: shr rcx, 0x3c
    rcx = t42;

    // 0x14170f229: mov r11, r13
    r11 = v4079;

    // 0x14170f22c: shr r11, 0x20
    r11 = t43;

    // 0x14170f230: shr r11, cl
    r11 = t44;

    // 0x14170f233: xor rbx, r12
    rbx = t45;

    // 0x14170f236: imul rbx, r14
    rbx = t46;

    // 0x14170f23a: xor r11, r13
    r11 = t47;

    // 0x14170f23d: imul r11, rax
    r11 = t48;

    // 0x14170f241: xor rbx, r11
    rbx = t49;

    // 0x14170f24e: xor rax, rbx
    rax = t50;

    // 0x14170f25b: mov r14, r10
    r14 = v4021;

    // 0x14170f25e: xor r14, rbx
    r14 = t51;

    // 0x14170f261: imul r14, rbx
    r14 = t52;

    // 0x14170f265: mov rcx, r14
    rcx = v4157;

    // 0x14170f268: shr rcx, 0x3c
    rcx = t53;

    // 0x14170f26c: mov r12, r14
    r12 = v4157;

    // 0x14170f26f: shr r12, 0x20
    r12 = t54;

    // 0x14170f273: shr r12, cl
    r12 = t55;

    // 0x14170f276: xor r12, r14
    r12 = t56;

    // 0x14170f279: imul r12, rbx
    r12 = t57;

    // 0x14170f27d: xor r12, r11
    r12 = t58;

    // 0x14170f28a: xor rbx, r12
    rbx = t59;

    // 0x14170f28d: or rbx, rax
    rbx = t60;

    // 0x14170f29a: xor r10, rax
    r10 = t61;

    // 0x14170f29d: imul r10, rax
    r10 = t62;

    // 0x14170f2a1: mov rcx, r10
    rcx = v4229;

    // 0x14170f2a4: shr rcx, 0x3c
    rcx = t63;

    // 0x14170f2a8: mov r14, r10
    r14 = v4229;

    // 0x14170f2ab: shr r14, 0x20
    r14 = t64;

    // 0x14170f2af: shr r14, cl
    r14 = t65;

    // 0x14170f2b2: xor r14, r10
    r14 = t66;

    // 0x14170f2b5: imul r14, rax
    r14 = t67;

    // 0x14170f2b9: xor r14, r11
    r14 = t68;

    // 0x14170f2c6: xor rax, r14
    rax = t69;

    // 0x14170f2c9: mov ecx, edx
    rcx = t70;

    // 0x14170f2cb: and cl, 2
    rcx = t71;

    // 0x14170f2ce: shr cl, 1
    rcx = t72;

    // 0x14170f2d0: mov r10, qword ptr [rbp - 0x90]
    r10 = v3709;

    // 0x14170f2db: mov rdx, r8
    rdx = v3767;

    // 0x14170f2de: shr rdx, 0x3f
    rdx = t73;

    // 0x14170f2e2: xor edx, r10d
    rdx = t74;

    // 0x14170f2e8: xor r11b, cl
    r11 = t75;

    // 0x14170f2eb: and r11b, dl
    r11 = t76;

    // 0x14170f2ee: xor r11b, cl
    r11 = t77;

    // 0x14170f2f1: or rax, rbx
    rax = t78;

    // 0x14170f2f4: not r11b
    r11 = t79;

    // 0x14170f2f7: setne bl
    rbx = t80;

    // 0x14170f2fa: and bl, r11b
    rbx = t81;

    // 0x14170f2fd: xor r10b, bl
    r10 = t82;

    // 0x14170f300: and r10b, dl
    r10 = t83;

    // 0x14170f303: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3142;

    // 0x14170f324: movzx r12d, r10b
    r12 = t84;

    // 0x14170f328: mov rdx, qword ptr [rbp - 8]
    rdx = v3690;

    // 0x14170f32c: imul rdx, r12
    rdx = t85;

    // 0x14170f330: add r8, rdx
    r8 = t86;

    // 0x14170f333: mov rax, qword ptr [rbp - 0x20]
    rax = v2994;

    // 0x14170f337: imul r8, rax
    r8 = v4430;

    // 0x14170f348: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2832;

    // 0x14170f34f: sub rdx, r8
    rdx = t87;

    // 0x14170f35c: add rsi, rdx
    rsi = t88;

    // 0x14170f35f: mov r10, rsi
    r10 = v4473;

    // 0x14170f38f: imul rsi, r12
    rsi = t89;

    // 0x14170f397: add rdi, rsi
    rdi = t90;

    // 0x14170f3aa: imul rdi, rax
    rdi = v4543;

    // 0x14170f3ae: sub rcx, rdi
    rcx = t91;

    // 0x14170f3b1: mov rbx, rdi
    rbx = v4568;

    // 0x14170f3be: add rax, rcx
    rax = t92;

    // 0x14170f3cb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2805;

    // 0x14170f3cf: mov r11, rdi
    r11 = v4594;

    // 0x14170f3d2: xor r11, rsi
    r11 = v4592;

    // 0x14170f3d9: mov rcx, r11
    rcx = v4605;

    // 0x14170f3e0: mov rdx, r11
    rdx = v4605;

    // 0x14170f3f4: mov r14, rdi
    r14 = v4594;

    // 0x14170f3f7: mov r13, rdi
    r13 = v4594;

    // 0x14170f3fa: xor r14, r9
    r14 = v4634;

    // 0x14170f401: mov rcx, r14
    rcx = v4647;

    // 0x14170f408: mov rdi, r14
    rdi = v4647;

    // 0x14170f43a: mov r14, r13
    r14 = v4638;

    // 0x14170f43d: mov r9, r13
    r9 = v4638;

    // 0x14170f440: xor r9, rdx
    r9 = v4714;

    // 0x14170f447: mov rcx, r9
    rcx = v4727;

    // 0x14170f44e: mov r11, r9
    r11 = v4727;

    // 0x14170f473: add r8, r9
    r8 = t93;

    // 0x14170f476: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2828;

    // 0x14170f482: add rbx, r9
    rbx = t94;

    // 0x14170f491: mov r10, rdx
    r10 = v4793;

    // 0x14170f4a1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x14170f4bf: or rcx, rsi
    rcx = v4707;

    // 0x14170f4d0: mov r9, r14
    r9 = v4716;

    // 0x14170f4d3: xor r9, rsi
    r9 = v4893;

    // 0x14170f4da: mov rcx, r9
    rcx = v4904;

    // 0x14170f4e1: mov r14, r9
    r14 = v4904;

    // 0x14170f50d: mov r11, rcx
    r11 = v4965;

    // 0x14170f535: imul rsi, r11
    rsi = v4994;

    // 0x14170f54c: imul r9, r12
    r9 = t95;

    // 0x14170f550: add r11, r9
    r11 = t96;

    // 0x14170f563: mov r9, qword ptr [rbp - 0x20]
    r9 = v2994;

    // 0x14170f567: imul r11, r9
    r11 = v5048;

    // 0x14170f56b: sub rdx, r11
    rdx = t97;

    // 0x14170f56e: add r13, r11
    r13 = t98;

    // 0x14170f575: add r13, rdx
    r13 = v5104;

    // 0x14170f589: mov r10, r15
    r10 = v2807;

    // 0x14170f5c7: imul rsi, r9
    rsi = v5176;

    // 0x14170f5cb: mov r13, r9
    r13 = v5090;

    // 0x14170f5e2: mov r12, qword ptr [rbp - 0x30]
    r12 = v3116;

    // 0x14170f5e6: mov r11, r12
    r11 = v5229;

    // 0x14170f5e9: xor r11, r9
    r11 = t99;

    // 0x14170f5ec: imul r11, r9
    r11 = t100;

    // 0x14170f5f0: mov rcx, r11
    rcx = v5240;

    // 0x14170f5f3: shr rcx, 0x3c
    rcx = t101;

    // 0x14170f5f7: mov rsi, r11
    rsi = v5240;

    // 0x14170f5fa: shr rsi, 0x20
    rsi = t102;

    // 0x14170f5fe: shr rsi, cl
    rsi = t103;

    // 0x14170f60b: mov r15, r12
    r15 = v5229;

    // 0x14170f60e: xor r15, r14
    r15 = t104;

    // 0x14170f611: imul r15, r14
    r15 = t105;

    // 0x14170f615: mov rcx, r15
    rcx = v5280;

    // 0x14170f618: shr rcx, 0x3c
    rcx = t106;

    // 0x14170f61c: mov rdx, r15
    rdx = v5280;

    // 0x14170f61f: shr rdx, 0x20
    rdx = t107;

    // 0x14170f623: shr rdx, cl
    rdx = t108;

    // 0x14170f626: xor rsi, r11
    rsi = t109;

    // 0x14170f629: imul rsi, r9
    rsi = t110;

    // 0x14170f62d: xor rdx, r15
    rdx = t111;

    // 0x14170f630: imul rdx, r14
    rdx = t112;

    // 0x14170f634: xor rsi, rdx
    rsi = t113;

    // 0x14170f641: add r9, rsi
    r9 = t114;

    // 0x14170f64e: mov r11, r12
    r11 = v5229;

    // 0x14170f651: xor r11, rsi
    r11 = t115;

    // 0x14170f654: imul r11, rsi
    r11 = t116;

    // 0x14170f658: mov rcx, r11
    rcx = v5359;

    // 0x14170f65b: shr rcx, 0x3c
    rcx = t117;

    // 0x14170f65f: mov r14, r11
    r14 = v5359;

    // 0x14170f662: shr r14, 0x20
    r14 = t118;

    // 0x14170f666: shr r14, cl
    r14 = t119;

    // 0x14170f669: xor r14, r11
    r14 = t120;

    // 0x14170f66c: imul r14, rsi
    r14 = t121;

    // 0x14170f670: xor r14, rdx
    r14 = t122;

    // 0x14170f67d: xor r11, r14
    r11 = t123;

    // 0x14170f68a: mov r14, r12
    r14 = v5229;

    // 0x14170f68d: xor r14, rsi
    r14 = t124;

    // 0x14170f690: imul r14, rsi
    r14 = t125;

    // 0x14170f694: mov rcx, r14
    rcx = v5426;

    // 0x14170f697: shr rcx, 0x3c
    rcx = t126;

    // 0x14170f69b: mov r15, r14
    r15 = v5426;

    // 0x14170f69e: shr r15, 0x20
    r15 = t127;

    // 0x14170f6a2: shr r15, cl
    r15 = t128;

    // 0x14170f6a5: xor r15, r14
    r15 = t129;

    // 0x14170f6a8: imul r15, rsi
    r15 = t130;

    // 0x14170f6ac: xor r15, rdx
    r15 = t131;

    // 0x14170f6b9: xor rcx, r15
    rcx = t132;

    // 0x14170f6be: or rcx, r11
    rcx = t133;

    // 0x14170f6c1: sete sil
    rsi = t134;

    // 0x14170f6cf: mov r14, r12
    r14 = v5229;

    // 0x14170f6d2: xor r14, r11
    r14 = t135;

    // 0x14170f6d5: imul r14, r11
    r14 = t136;

    // 0x14170f6d9: mov rcx, r14
    rcx = v5509;

    // 0x14170f6dc: shr rcx, 0x3c
    rcx = t137;

    // 0x14170f6e0: mov r15, r14
    r15 = v5509;

    // 0x14170f6e3: shr r15, 0x20
    r15 = t138;

    // 0x14170f6e7: shr r15, cl
    r15 = t139;

    // 0x14170f6ea: xor r15, r14
    r15 = t140;

    // 0x14170f6ed: imul r15, r11
    r15 = t141;

    // 0x14170f6f1: xor r15, rdx
    r15 = t142;

    // 0x14170f701: mov rax, qword ptr [rbp - 8]
    rax = v4795;

    // 0x14170f70e: sete al
    rax = t143;

    // 0x14170f711: and eax, esi
    rax = t144;

    // 0x14170f713: mov rsi, rax
    rsi = v5575;

    // 0x14170f727: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x14170f72b: xor rdx, rax
    rdx = v5595;

    // 0x14170f732: mov rcx, rdx
    rcx = v5606;

    // 0x14170f739: mov r8, rdx
    r8 = v5606;

    // 0x14170f754: imul r9, rsi
    r9 = t145;

    // 0x14170f758: mov rax, r8
    rax = v5646;

    // 0x14170f75b: sub rax, r9
    rax = t146;

    // 0x14170f768: add rbx, rax
    rbx = t147;

    // 0x14170f76b: imul rbx, qword ptr [rbp - 0x18]
    rbx = v5680;

    // 0x14170f77a: mov rdx, r11
    rdx = v5568;

    // 0x14170f77d: mov rsi, r11
    rsi = v5568;

    // 0x14170f780: xor rsi, rax
    rsi = v5692;

    // 0x14170f787: mov rcx, rsi
    rcx = v5705;

    // 0x14170f78e: mov r8, rsi
    r8 = v5705;

    // 0x14170f795: shr r8, cl
    r8 = v5720;

    // 0x14170f798: add rbx, r9
    rbx = t148;

    // 0x14170f7ac: mov rsi, r11
    rsi = v5568;

    // 0x14170f7af: xor rsi, rax
    rsi = v5753;

    // 0x14170f7b6: mov rcx, rsi
    rcx = v5764;

    // 0x14170f7bd: mov rdi, rsi
    rdi = v5764;

    // 0x14170f7e8: mov rdi, r11
    rdi = v5568;

    // 0x14170f7eb: xor rdi, rsi
    rdi = v5820;

    // 0x14170f7f2: mov rcx, rdi
    rcx = v5831;

    // 0x14170f7f9: mov r9, rdi
    r9 = v5831;

    // 0x14170f81a: mov r9, r13
    r9 = v5206;

    // 0x14170f82d: sub r12, rbx
    r12 = t149;

    // 0x14170f83b: imul r12, rsi
    r12 = v5900;

    // 0x14170f83f: lea rdi, [rbx + r12]
    rdi = t150;

    // 0x14170f84d: sub r11, rdi
    r11 = t151;

    // 0x14170f854: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4422;

    // 0x14170f858: and sil, r9b
    rsi = t152;

    // 0x14170f85b: movzx esi, sil
    rsi = t153;

    // 0x14170f866: imul r11, rsi
    r11 = t154;

    // 0x14170f87d: mov r9, rdx
    r9 = v5694;

    // 0x14170f884: xor r9, rsi
    r9 = v5992;

    // 0x14170f88b: mov rcx, r9
    rcx = v6014;

    // 0x14170f892: mov r10, r9
    r10 = v6014;

    // 0x14170f8b9: mov r14, rsi
    r14 = v6078;

    // 0x14170f8c6: mov r10, rdx
    r10 = v5694;

    // 0x14170f8c9: xor r10, r9
    r10 = v6082;

    // 0x14170f8d0: mov rcx, r10
    rcx = v6093;

    // 0x14170f8d7: mov rsi, r10
    rsi = v6093;

    // 0x14170f8f5: sub rsi, rbx
    rsi = t155;

    // 0x14170f8f8: sub rsi, r12
    rsi = t156;

    // 0x14170f8fb: sub rsi, r11
    rsi = t157;

    // 0x14170f908: mov r13, qword ptr [rbp - 0x90]
    r13 = v3709;

    // 0x14170f90f: mov r10, r13
    r10 = v6186;

    // 0x14170f912: xor r10, r9
    r10 = v6184;

    // 0x14170f919: mov rcx, r10
    rcx = v6197;

    // 0x14170f920: mov rax, r10
    rax = v6197;

    // 0x14170f934: add r8, rsi
    r8 = t158;

    // 0x14170f93b: lea rcx, [r11 + r8]
    rcx = v5972;

    // 0x14170f943: add rcx, rdi
    rcx = t159;

    // 0x14170f950: sub r15, rcx
    r15 = t160;

    // 0x14170f964: mov r14, r13
    r14 = v6186;

    // 0x14170f967: mov rdi, r13
    rdi = v6186;

    // 0x14170f96a: xor r14, r10
    r14 = v6282;

    // 0x14170f971: mov rcx, r14
    rcx = v6295;

    // 0x14170f978: mov r9, r14
    r9 = v6295;

    // 0x14170f996: mov r14, r13
    r14 = v6186;

    // 0x14170f999: xor r14, r10
    r14 = v6342;

    // 0x14170f9a0: mov rcx, r14
    rcx = v6353;

    // 0x14170f9a7: mov r13, r14
    r13 = v6353;

    // 0x14170f9d5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2828;

    // 0x14170fa00: mov r14, rdi
    r14 = v6286;

    // 0x14170fa03: xor r14, r10
    r14 = v6455;

    // 0x14170fa0a: mov rcx, r14
    rcx = v6466;

    // 0x14170fa11: mov r13, r14
    r13 = v6466;

    // 0x14170fa35: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4810;

    // 0x14170fa39: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4829;

    // 0x14170fa60: xor rdi, r9
    rdi = v6560;

    // 0x14170fa67: mov rcx, rdi
    rcx = v6569;

    // 0x14170fa6e: mov rsi, rdi
    rsi = v6569;

    // 0x14170fa75: shr rsi, cl
    rsi = v6584;

    // 0x14170fa86: mov rax, rsi
    rax = v6609;

    // 0x14170fa89: sub rax, rbx
    rax = t161;

    // 0x14170fa8c: sub rax, r12
    rax = t162;

    // 0x14170fa8f: sub rax, r11
    rax = t163;

    // 0x14170fa92: sub rax, r8
    rax = v6645;

    // 0x14170fa95: sub rax, r15
    rax = v6653;

    // 0x14170faa2: add rcx, rax
    rcx = t164;

    // 0x14170faa5: mov rax, qword ptr [rbp - 0x28]
    rax = v5925;

    // 0x14170faa9: add rax, qword ptr [rbp - 0xd8]
    rax = t165;

    // 0x14170fab0: add rax, qword ptr [rbp - 0x50]
    rax = t166;

    // 0x14170fab4: add rax, r15
    rax = v6689;

    // 0x14170fac2: add rax, rcx
    rax = v6697;

    // 0x14170fad3: mov r14, qword ptr [rbp - 0x88]
    r14 = v2807;

    // 0x14170faf9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3247;

    // 0x14170fafd: add rdi, qword ptr [rbp - 0x70]
    rdi = v3057;

    // 0x14170fb0b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3090;

    // 0x14170fb0f: mov rdx, rsi
    rdx = v6778;

    // 0x14170fb12: imul rdx, rcx
    rdx = t167;

    // 0x14170fb1a: mov rcx, rdi
    rcx = v6786;

    // 0x14170fb3f: mov rdi, r9
    rdi = v6814;

    // 0x14170fb42: xor rdi, qword ptr [rbp - 0xc8]
    rdi = t168;

    // 0x14170fb49: and rax, rdi
    rax = t169;

    // 0x14170fb4c: mov r15, rdi
    r15 = v6835;

    // 0x14170fb59: imul r12, rsi
    r12 = t170;

    // 0x14170fb5d: sub rsi, rax
    rsi = t171;

    // 0x14170fb60: mov rdi, rsi
    rdi = v6857;

    // 0x14170fb63: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5575;

    // 0x14170fb6a: imul rdi, r11
    rdi = t172;

    // 0x14170fb6e: add rax, rdi
    rax = t173;

    // 0x14170fb71: sub r8, rax
    r8 = t174;

    // 0x14170fb74: add r8, rcx
    r8 = v6881;

    // 0x14170fb77: sub rdx, rax
    rdx = t175;

    // 0x14170fb7a: mov r10, qword ptr [rbp - 0x18]
    r10 = v4965;

    // 0x14170fb7e: imul rdx, r10
    rdx = v6897;

    // 0x14170fb8b: mov r9, qword ptr [rbp - 8]
    r9 = v5694;

    // 0x14170fb92: add rdi, rdx
    rdi = t176;

    // 0x14170fb95: sub rsi, rdi
    rsi = t177;

    // 0x14170fb98: sub r9, rax
    r9 = t174;

    // 0x14170fb9b: sub r12, rax
    r12 = t178;

    // 0x14170fb9e: add rax, rdx
    rax = t179;

    // 0x14170fba1: sub r9, rdx
    r9 = t180;

    // 0x14170fba4: sub r8, rdx
    r8 = t181;

    // 0x14170fba7: sub r12, rdx
    r12 = t182;

    // 0x14170fbaa: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5908;

    // 0x14170fbb1: imul r9, rbx
    r9 = v6977;

    // 0x14170fbb5: add rax, r9
    rax = t183;

    // 0x14170fbb8: sub r8, r9
    r8 = t184;

    // 0x14170fbbb: sub rsi, r9
    rsi = t185;

    // 0x14170fbbe: mov rdx, r12
    rdx = v6993;

    // 0x14170fbc1: sub rdx, r9
    rdx = t186;

    // 0x14170fbc4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5959;

    // 0x14170fbcb: imul r8, rdi
    r8 = t187;

    // 0x14170fbcf: add rax, r8
    rax = t188;

    // 0x14170fbd2: sub rsi, r8
    rsi = t189;

    // 0x14170fbd5: sub rdx, r8
    rdx = t190;

    // 0x14170fbd8: mov r12, qword ptr [rbp - 0x40]
    r12 = v6124;

    // 0x14170fbe0: add rax, rsi
    rax = v7047;

    // 0x14170fbe3: sub rdx, rsi
    rdx = v7063;

    // 0x14170fbe6: or r13, qword ptr [rbp - 0x20]
    r13 = v6429;

    // 0x14170fbee: mov rsi, r13
    rsi = v7093;

    // 0x14170fbf5: add rdx, rax
    rdx = v7077;

    // 0x14170fc02: mov r13, r14
    r13 = v6741;

    // 0x14170fc0b: shr r15, cl
    r15 = t191;

    // 0x14170fc0e: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3103;

    // 0x14170fc15: sub r8, r15
    r8 = t192;

    // 0x14170fc18: mov rax, r10
    rax = v6905;

    // 0x14170fc1b: mov r14, r10
    r14 = v6905;

    // 0x14170fc1e: or rax, r11
    rax = t193;

    // 0x14170fc25: mov r10, r11
    r10 = v6867;

    // 0x14170fc28: imul rax, r8
    rax = t194;

    // 0x14170fc2c: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3181;

    // 0x14170fc33: sub rcx, r15
    rcx = t195;

    // 0x14170fc3a: sub rcx, rax
    rcx = t196;

    // 0x14170fc3d: sub r8, rax
    r8 = t197;

    // 0x14170fc40: lea rdx, [rax + r15]
    rdx = t198;

    // 0x14170fc44: imul rcx, rbx
    rcx = v7221;

    // 0x14170fc48: mov r15, rbx
    r15 = v7001;

    // 0x14170fc4b: add rdx, rcx
    rdx = t199;

    // 0x14170fc4e: sub r8, rcx
    r8 = t200;

    // 0x14170fc51: mov rax, rdi
    rax = v7041;

    // 0x14170fc54: mov rbx, rdi
    rbx = v7041;

    // 0x14170fc57: or rax, r12
    rax = v7261;

    // 0x14170fc61: or rax, rsi
    rax = v7265;

    // 0x14170fc64: mov r11, rax
    r11 = v7283;

    // 0x14170fc75: mov r9, qword ptr [rbp - 0x48]
    r9 = v2805;

    // 0x14170fc79: mov rdi, r9
    rdi = v7305;

    // 0x14170fc7c: xor rdi, rsi
    rdi = v7303;

    // 0x14170fc83: mov rcx, rdi
    rcx = v7316;

    // 0x14170fc8a: mov rax, rdi
    rax = v7316;

    // 0x14170fc94: mov rcx, r8
    rcx = v7253;

    // 0x14170fc97: imul rcx, r11
    rcx = t201;

    // 0x14170fc9b: add rcx, rdx
    rcx = t202;

    // 0x14170fcb6: mov rsi, r9
    rsi = v7305;

    // 0x14170fcb9: xor rsi, rdx
    rsi = v7381;

    // 0x14170fcc0: mov rcx, rsi
    rcx = v7392;

    // 0x14170fcc7: mov rdi, rsi
    rdi = v7392;

    // 0x14170fcf6: mov rcx, rax
    rcx = v7441;

    // 0x14170fcf9: sub rcx, r9
    rcx = v7454;

    // 0x14170fd0d: add rax, r9
    rax = v7305;

    // 0x14170fd10: sub rdx, rax
    rdx = v7450;

    // 0x14170fd2e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3116;

    // 0x14170fd32: imul rsi, rdx
    rsi = t203;

    // 0x14170fd36: mov r9, rsi
    r9 = v7512;

    // 0x14170fd40: sub rdx, rax
    rdx = v7510;

    // 0x14170fd43: sub rdx, rcx
    rdx = v7529;

    // 0x14170fd46: mov rdi, rdx
    rdi = v7537;

    // 0x14170fd49: imul rdi, r15
    rdi = v7545;

    // 0x14170fd5a: sub r8, rax
    r8 = v7553;

    // 0x14170fd5d: sub r8, rcx
    r8 = v7560;

    // 0x14170fd60: sub r8, rdi
    r8 = t204;

    // 0x14170fd6d: add rsi, r8
    rsi = t205;

    // 0x14170fd70: imul rsi, rbx
    rsi = t206;

    // 0x14170fd74: sub rdx, rdi
    rdx = t207;

    // 0x14170fd77: sub rdx, rsi
    rdx = t208;

    // 0x14170fd7a: mov r8, r9
    r8 = v7516;

    // 0x14170fd7d: sub r8, rax
    r8 = v7614;

    // 0x14170fd80: add rax, rcx
    rax = v7504;

    // 0x14170fd83: sub r8, rcx
    r8 = v7616;

    // 0x14170fd86: add rax, rdi
    rax = v7547;

    // 0x14170fd89: sub r8, rdi
    r8 = t209;

    // 0x14170fd90: sub r8, rdx
    r8 = v7648;

    // 0x14170fd93: sub r8, rsi
    r8 = t210;

    // 0x14170fd96: add rsi, rax
    rsi = t211;

    // 0x14170fd99: add rsi, rdx
    rsi = v7676;

    // 0x14170fd9c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7093;

    // 0x14170fda4: add rsi, r8
    rsi = v7684;

    // 0x14170fda7: mov r9, qword ptr [rbp - 8]
    r9 = v5694;

    // 0x14170fdae: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3129;

    // 0x14170fdb5: or eax, edx
    rax = t212;

    // 0x14170fdb7: lea r8d, [r9 + rdx]
    r8 = t213;

    // 0x14170fdbb: mov edi, r8d
    rdi = t213;

    // 0x14170fdc1: mov r10, r9
    r10 = v7706;

    // 0x14170fdc4: sub r10, rdx
    r10 = t214;

    // 0x14170fdcb: add r10, rdx
    r10 = v7710;

    // 0x14170fdce: mov ecx, edx
    rcx = t215;

    // 0x14170fdd5: and ecx, ebx
    rcx = t216;

    // 0x14170fdd7: and edi, ebx
    rdi = t217;

    // 0x14170fddc: mov r14, r8
    r14 = v7776;

    // 0x14170fddf: mov rax, rdx
    rax = v7710;

    // 0x14170fde2: mov r15, rdx
    r15 = v7710;

    // 0x14170fde5: shr rax, 0x1f
    rax = t218;

    // 0x14170fde9: mov r13d, eax
    r13 = t219;

    // 0x14170fdec: and r13d, ebx
    r13 = t220;

    // 0x14170fdf5: mov rbx, r9
    rbx = v7706;

    // 0x14170fdfc: lea r8d, [rbx + rax]
    r8 = t221;

    // 0x14170fe00: or eax, ebx
    rax = t222;

    // 0x14170fe0e: seta cl
    rcx = t223;

    // 0x14170fe11: add r8d, edx
    r8 = t221;

    // 0x14170fe14: mov edi, r8d
    rdi = t221;

    // 0x14170fe17: and edi, r11d
    rdi = t224;

    // 0x14170fe1d: sub r8d, ecx
    r8 = t225;

    // 0x14170fe20: and r11d, r8d
    r11 = t226;

    // 0x14170fe23: shl r8, 0x1f
    r8 = t227;

    // 0x14170fe27: or r14, r8
    r14 = v7906;

    // 0x14170fe31: shr r15, 0x3e
    r15 = t228;

    // 0x14170fe43: or r8b, r15b
    r8 = t229;

    // 0x14170fe49: seta r14b
    r14 = t230;

    // 0x14170fe57: mov r12, qword ptr [rbp - 0x110]
    r12 = v5116;

    // 0x14170fe5e: mov r15, qword ptr [rbp - 0x108]
    r15 = v5208;

    // 0x14170fe87: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6720;

    // 0x14170fe8b: lea r11, [r11 + rdi + 0x75153]
    r11 = t231;

    // 0x14170fe97: mov rbx, qword ptr [rbp - 0x120]
    rbx = v2673;

    // 0x14170fea1: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7117;

    // 0x14170feac: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7351;

    // 0x14170fec2: seta sil
    rsi = t232;

    // 0x14170fec6: add eax, ecx
    rax = t233;

    // 0x14170fec8: neg eax
    rax = t234;

    // 0x14170fecf: sete al
    rax = t235;

    // 0x14170fed2: add r9b, byte ptr [rbp - 0xa8]
    r9 = t236;

    // 0x14170fed9: add r9b, dl
    r9 = t236;

    // 0x14170fedc: and cl, al
    rcx = t237;

    // 0x14170fede: or cl, sil
    rcx = t238;

    // 0x14170fee1: add cl, r8b
    rcx = t239;

    // 0x14170fee4: sub r9b, cl
    r9 = t240;

    // 0x14170fef1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7913;

    // 0x14170fef8: and rcx, rax
    rcx = t241;

    // 0x14170fefb: movzx eax, r9b
    rax = t242;

    // 0x14170feff: shl rax, 0x3e
    rax = t243;

    // 0x14170ff03: or rcx, rax
    rcx = t244;

    // 0x14170ff06: mov rax, rcx
    rax = v8206;

    // 0x14170ff13: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2807;

    // 0x14170ff25: mov rdx, qword ptr [rbp - 0x140]
    rdx = v2964;

    // 0x14170ff2c: or rdx, rcx
    rdx = v8230;

    // 0x14170ff2f: or rdx, qword ptr [rbp - 0x20]
    rdx = v6429;

    // 0x14170ff33: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3155;

    // 0x14170ff3a: sub rcx, rax
    rcx = t245;

    // 0x14170ff3d: mov r11, qword ptr [rbp - 0x100]
    r11 = v6553;

    // 0x14170ff44: or rdx, r11
    rdx = v8263;

    // 0x14170ff47: mov r13, qword ptr [rbp - 0xf8]
    r13 = v7265;

    // 0x14170ff4e: or rdx, r13
    rdx = v8272;

    // 0x14170ff51: imul rdx, rcx
    rdx = t246;

    // 0x14170ff55: add rdx, rax
    rdx = t247;

    // 0x14170ff5f: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x14170ff63: mov rcx, rax
    rcx = v8304;

    // 0x14170ff66: mov r8, qword ptr [rbp - 0x70]
    r8 = v6794;

    // 0x14170ff7b: mov r9, qword ptr [rbp - 0x50]
    r9 = v7176;

    // 0x14170ff7f: imul rsi, r9
    rsi = t248;

    // 0x14170ff83: sub rdx, rsi
    rdx = t249;

    // 0x14170ff86: mov rdi, rdx
    rdi = v8328;

    // 0x14170ff89: sub rdi, r8
    rdi = t250;

    // 0x14170ff8c: add rdx, rcx
    rdx = t251;

    // 0x14170ff8f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3563;

    // 0x14170ff96: add rcx, rdi
    rcx = t252;

    // 0x14170ff99: add rdi, qword ptr [rbp - 0xf0]
    rdi = t253;

    // 0x14170ffa0: add rsi, qword ptr [rbp - 0x78]
    rsi = t254;

    // 0x14170ffa4: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5908;

    // 0x14170ffab: imul rcx, r8
    rcx = v8356;

    // 0x14170ffaf: sub rdx, rcx
    rdx = t255;

    // 0x14170ffb2: sub rdi, rcx
    rdi = t256;

    // 0x14170ffb5: add rsi, rcx
    rsi = t257;

    // 0x14170ffb8: imul rdx, r13
    rdx = t258;

    // 0x14170ffbc: sub rdi, rdx
    rdi = t259;

    // 0x14170ffbf: add rsi, rdx
    rsi = t260;

    // 0x14170ffc2: mov r14, qword ptr [rbp - 0x10]
    r14 = v7093;

    // 0x14170ffca: add rsi, rdi
    rsi = v8422;

    // 0x14170ffd4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v5575;

    // 0x14170ffdb: mov rcx, r12
    rcx = v8455;

    // 0x14170ffde: or rcx, r8
    rcx = t261;

    // 0x14170ffe1: mov r15, qword ptr [rbp - 0x18]
    r15 = v4965;

    // 0x14170ffe5: or rcx, r15
    rcx = t262;

    // 0x14170ffe8: or rcx, r13
    rcx = t263;

    // 0x14170ffeb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3168;

    // 0x14170fff2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v7155;

    // 0x14170fff6: sub rdx, rdi
    rdx = t264;

    // 0x14170fff9: imul rcx, rdx
    rcx = t265;

    // 0x14170fffd: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3632;

    // 0x141710004: sub rsi, rdi
    rsi = t266;

    // 0x141710007: sub rsi, rcx
    rsi = t267;

    // 0x14171000e: add rsi, rcx
    rsi = v8494;

    // 0x141710011: add rsi, rdi
    rsi = t268;

    // 0x14171001b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3181;

    // 0x141710022: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3709;

    // 0x141710029: sub rdx, rcx
    rdx = t269;

    // 0x141710030: add rdx, rcx
    rdx = v8547;

    // 0x14171003a: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3194;

    // 0x141710041: sub rsi, rax
    rsi = v8582;

    // 0x141710044: mov rdi, r9
    rdi = v8322;

    // 0x141710047: imul rdi, rsi
    rdi = t270;

    // 0x14171004b: mov r9, qword ptr [rbp - 0x58]
    r9 = v6534;

    // 0x14171004f: mov rcx, r9
    rcx = v8598;

    // 0x141710052: sub rcx, rax
    rcx = v8600;

    // 0x141710055: lea rdx, [rdi + rax]
    rdx = v8594;

    // 0x141710059: sub rcx, rdi
    rcx = t271;

    // 0x14171005c: sub rsi, rdi
    rsi = t272;

    // 0x14171005f: imul rcx, r8
    rcx = v8612;

    // 0x141710063: add rdx, rcx
    rdx = t273;

    // 0x141710066: sub rsi, rcx
    rsi = t274;

    // 0x141710069: imul rsi, qword ptr [rbp - 0x68]
    rsi = t275;

    // 0x14171006e: add rsi, rdx
    rsi = t276;

    // 0x141710082: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5646;

    // 0x14171008c: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5959;

    // 0x14171009a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3077;

    // 0x1417100a1: sub r9, rcx
    r9 = v8689;

    // 0x1417100b7: add rdi, rcx
    rdi = v8725;

    // 0x1417100cb: add rcx, rdx
    rcx = v8743;

    // 0x1417100fb: mov r9, qword ptr [rbp - 0x98]
    r9 = v3142;

    // 0x141710112: add rcx, rax
    rcx = v8821;

    // 0x14171011f: mov rax, r12
    rax = v8455;

    // 0x141710122: imul rdx, r12
    rdx = t277;

    // 0x141710137: lea rcx, [rdx + r10]
    rcx = t278;

    // 0x14171013b: imul rcx, r15
    rcx = v8858;

    // 0x14171013f: sub rdx, rcx
    rdx = t279;

    // 0x14171014c: add rsi, rdx
    rsi = t280;

    // 0x14171014f: imul rsi, r8
    rsi = v8874;

    // 0x141710153: sub rdx, rsi
    rdx = t281;

    // 0x141710156: add r10, rdx
    r10 = t282;

    // 0x141710159: imul r10, r13
    r10 = t283;

    // 0x141710167: imul rax, rdi
    rax = t284;

    // 0x14171016b: sub rdx, r10
    rdx = t285;

    // 0x14171016e: add rdi, rdx
    rdi = t286;

    // 0x141710176: sub rdx, rdi
    rdx = v8912;

    // 0x141710183: add r8, rdx
    r8 = t287;

    // 0x14171018a: add rax, r9
    rax = t288;

    // 0x14171018d: add rax, rcx
    rax = t289;

    // 0x141710190: add rax, rsi
    rax = t290;

    // 0x141710193: add rax, r10
    rax = t291;

    // 0x141710196: add rax, rdi
    rax = v8978;

    // 0x141710199: add rax, r8
    rax = v8986;

    // 0x1417101a6: add rcx, rax
    rcx = t292;

    // 0x1417101a9: add rcx, qword ptr [rbp - 0x30]
    rcx = t293;

    // 0x1417101ad: mov r12, rbx
    r12 = v8048;

    // 0x1417101b7: pop rbp
    rbp = v2057;

    // 0x14047e21c: mov rsp, r12
    rsp = v9020;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8061;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8074;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7698;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7747;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8285;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8436;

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
    rbx = v8528;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8563;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8652;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9054;

    // 0x14014ff7b: mov rax, rcx
    rax = v9048;

    // 0x14014ff88: mov r10, rsi
    r10 = v9182;

    // 0x14014ff8b: imul r10, r8
    r10 = t294;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9190;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t295;

    // 0x14014ff96: mov rcx, r10
    rcx = v9190;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t296;

    // 0x14014ff9d: shr rbx, cl
    rbx = t297;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9104;

    // 0x14014ffa3: xor rbx, r10
    rbx = t298;

    // 0x14014ffa6: imul rbx, r8
    rbx = t299;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t300;

    // 0x14014ffad: shl rax, 0x30
    rax = t301;

    // 0x14014ffb1: or rax, r9
    rax = t302;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t303;

    // 0x14014ffc9: neg rcx
    rcx = t304;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t305;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t306;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t307;

    // 0x14014fff8: imul rdx, rbx
    rdx = t308;

    // 0x140150003: sub r9, rdx
    r9 = t309;

    // 0x140150006: mov rdx, rax
    rdx = v9246;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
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
    *(uint8_t*)0x7fff001fee77 = t317;
    *(uint8_t*)0x7fff001fee76 = t318;
    *(uint8_t*)0x7fff001fee75 = t319;
    *(uint8_t*)0x7fff001fee74 = t320;
    *(uint8_t*)0x7fff001fee73 = t321;
    *(uint8_t*)0x7fff001fee72 = t322;
    *(uint8_t*)0x7fff001fee71 = t323;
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
    *(uint8_t*)0x7fff001fee97 = t324;
    *(uint8_t*)0x7fff001fee96 = t325;
    *(uint8_t*)0x7fff001fee95 = t326;
    *(uint8_t*)0x7fff001fee94 = t327;
    *(uint8_t*)0x7fff001fee93 = t328;
    *(uint8_t*)0x7fff001fee92 = t329;
    *(uint8_t*)0x7fff001fee91 = t330;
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
    *(uint8_t*)0x7fff001feecf = t331;
    *(uint8_t*)0x7fff001feece = t332;
    *(uint8_t*)0x7fff001feecd = t333;
    *(uint8_t*)0x7fff001feecc = t334;
    *(uint8_t*)0x7fff001feecb = t335;
    *(uint8_t*)0x7fff001feeca = t336;
    *(uint8_t*)0x7fff001feec9 = t337;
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
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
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
    *(uint8_t*)0x7fff001fef2f = t345;
    *(uint8_t*)0x7fff001fef2e = t346;
    *(uint8_t*)0x7fff001fef2d = t347;
    *(uint8_t*)0x7fff001fef2c = t348;
    *(uint8_t*)0x7fff001fef2b = t349;
    *(uint8_t*)0x7fff001fef2a = t350;
    *(uint8_t*)0x7fff001fef29 = t351;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t352;
    *(uint8_t*)0x7fff001fef3e = t353;
    *(uint8_t*)0x7fff001fef3d = t354;
    *(uint8_t*)0x7fff001fef3c = t355;
    *(uint8_t*)0x7fff001fef3b = t356;
    *(uint8_t*)0x7fff001fef3a = t357;
    *(uint8_t*)0x7fff001fef39 = t358;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t359;
    *(uint8_t*)0x7fff001fef46 = t360;
    *(uint8_t*)0x7fff001fef45 = t361;
    *(uint8_t*)0x7fff001fef44 = t362;
    *(uint8_t*)0x7fff001fef43 = t363;
    *(uint8_t*)0x7fff001fef42 = t364;
    *(uint8_t*)0x7fff001fef41 = t365;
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
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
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
    *(uint8_t*)0x7fff001fef97 = t373;
    *(uint8_t*)0x7fff001fef96 = t374;
    *(uint8_t*)0x7fff001fef95 = t375;
    *(uint8_t*)0x7fff001fef94 = t376;
    *(uint8_t*)0x7fff001fef93 = t377;
    *(uint8_t*)0x7fff001fef92 = t378;
    *(uint8_t*)0x7fff001fef91 = t379;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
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
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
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

    // 0x14041e18d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ac136: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412ac147: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14170ee47: push rbp
    *(uint8_t*)0x7fff001fee37 = t366;
    *(uint8_t*)0x7fff001fee36 = t367;
    *(uint8_t*)0x7fff001fee35 = t368;
    *(uint8_t*)0x7fff001fee34 = t369;
    *(uint8_t*)0x7fff001fee33 = t370;
    *(uint8_t*)0x7fff001fee32 = t371;
    *(uint8_t*)0x7fff001fee31 = t372;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14170ee5a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x14170ee7a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6b989336e54c37ba;

    // 0x14170ee9d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2832;

    // 0x14170eeb5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2828;

    // 0x14170ef01: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4f496f9453d9585;

    // 0x14170ef08: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2964;

    // 0x14170ef1c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4f496f9453d9586;

    // 0x14170ef23: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2994;

    // 0x14170ef27: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x14170ef42: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3018;

    // 0x14170ef54: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3057;

    // 0x14170ef5c: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x15;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0x96;
    *(uint8_t*)0x7fff001fed5c = 0xc3;
    *(uint8_t*)0x7fff001fed5b = 0x38;
    *(uint8_t*)0x7fff001fed5a = 0x4d;
    *(uint8_t*)0x7fff001fed59 = 0x27;
    *(uint64_t*)0x7fff001fed58 = v3077;

    // 0x14170ef68: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t394;
    *(uint8_t*)0x7fff001fedb6 = t395;
    *(uint8_t*)0x7fff001fedb5 = t396;
    *(uint8_t*)0x7fff001fedb4 = t397;
    *(uint8_t*)0x7fff001fedb3 = t398;
    *(uint8_t*)0x7fff001fedb2 = t399;
    *(uint8_t*)0x7fff001fedb1 = t400;
    *(uint64_t*)0x7fff001fedb0 = v3090;

    // 0x14170ef71: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t401;
    *(uint8_t*)0x7fff001fed96 = t402;
    *(uint8_t*)0x7fff001fed95 = t403;
    *(uint8_t*)0x7fff001fed94 = t404;
    *(uint8_t*)0x7fff001fed93 = t405;
    *(uint8_t*)0x7fff001fed92 = t406;
    *(uint8_t*)0x7fff001fed91 = t407;
    *(uint64_t*)0x7fff001fed90 = v3103;

    // 0x14170ef7d: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t408;
    *(uint8_t*)0x7fff001fee06 = t409;
    *(uint8_t*)0x7fff001fee05 = t410;
    *(uint8_t*)0x7fff001fee04 = t411;
    *(uint8_t*)0x7fff001fee03 = t412;
    *(uint8_t*)0x7fff001fee02 = t413;
    *(uint8_t*)0x7fff001fee01 = t414;
    *(uint64_t*)0x7fff001fee00 = v3116;

    // 0x14170ef89: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t415;
    *(uint8_t*)0x7fff001fed8e = t416;
    *(uint8_t*)0x7fff001fed8d = t417;
    *(uint8_t*)0x7fff001fed8c = t418;
    *(uint8_t*)0x7fff001fed8b = t419;
    *(uint8_t*)0x7fff001fed8a = t420;
    *(uint8_t*)0x7fff001fed89 = t421;
    *(uint64_t*)0x7fff001fed88 = v3129;

    // 0x14170ef98: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3142;

    // 0x14170efa7: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t422;
    *(uint8_t*)0x7fff001fecfe = t423;
    *(uint8_t*)0x7fff001fecfd = t424;
    *(uint8_t*)0x7fff001fecfc = t425;
    *(uint8_t*)0x7fff001fecfb = t426;
    *(uint8_t*)0x7fff001fecfa = t427;
    *(uint8_t*)0x7fff001fecf9 = t428;
    *(uint64_t*)0x7fff001fecf8 = v3155;

    // 0x14170efb6: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t429;
    *(uint8_t*)0x7fff001fed6e = t430;
    *(uint8_t*)0x7fff001fed6d = t431;
    *(uint8_t*)0x7fff001fed6c = t432;
    *(uint8_t*)0x7fff001fed6b = t433;
    *(uint8_t*)0x7fff001fed6a = t434;
    *(uint8_t*)0x7fff001fed69 = t435;
    *(uint64_t*)0x7fff001fed68 = v3168;

    // 0x14170efc5: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t436;
    *(uint8_t*)0x7fff001fed66 = t437;
    *(uint8_t*)0x7fff001fed65 = t438;
    *(uint8_t*)0x7fff001fed64 = t439;
    *(uint8_t*)0x7fff001fed63 = t440;
    *(uint8_t*)0x7fff001fed62 = t441;
    *(uint8_t*)0x7fff001fed61 = t442;
    *(uint64_t*)0x7fff001fed60 = v3181;

    // 0x14170efd4: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t443;
    *(uint8_t*)0x7fff001fecee = t444;
    *(uint8_t*)0x7fff001feced = t445;
    *(uint8_t*)0x7fff001fecec = t446;
    *(uint8_t*)0x7fff001feceb = t447;
    *(uint8_t*)0x7fff001fecea = t448;
    *(uint8_t*)0x7fff001fece9 = t449;
    *(uint64_t*)0x7fff001fece8 = v3194;

    // 0x14170efdf: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x7fff001fedff = 0x3b;
    *(uint8_t*)0x7fff001fedfe = 0x6f;
    *(uint8_t*)0x7fff001fedfd = 0x45;
    *(uint8_t*)0x7fff001fedfc = 0x50;
    *(uint8_t*)0x7fff001fedfb = 0xcb;
    *(uint8_t*)0x7fff001fedfa = 0x5b;
    *(uint8_t*)0x7fff001fedf9 = 0x3f;
    *(uint64_t*)0x7fff001fedf8 = v2908;

    // 0x14170effa: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3247;

    // 0x14170f04a: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170f050: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xa5d178f;

    // 0x14170f07b: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170f089: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170f093: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2534cee9;

    // 0x14170f0b5: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x92;
    *(uint8_t*)0x7fff001fed0e = 0x9a;
    *(uint8_t*)0x7fff001fed0d = 0x67;
    *(uint8_t*)0x7fff001fed0c = 0x74;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0x5d;
    *(uint8_t*)0x7fff001fed09 = 0x17;
    *(uint64_t*)0x7fff001fed08 = v3563;

    // 0x14170f0ef: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x3b;
    *(uint8_t*)0x7fff001fed06 = 0x6f;
    *(uint8_t*)0x7fff001fed05 = 0x45;
    *(uint8_t*)0x7fff001fed04 = 0x50;
    *(uint8_t*)0x7fff001fed03 = 0xcb;
    *(uint8_t*)0x7fff001fed02 = 0x5b;
    *(uint8_t*)0x7fff001fed01 = 0x3f;
    *(uint64_t*)0x7fff001fed00 = v3632;

    // 0x14170f12c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3690;

    // 0x14170f148: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3709;

    // 0x14170f14f: sub r10d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x14170f152: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14170f159: mov r12d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x14170f15f: neg r12d
    *(bytes<0>*)<sym> = t452;

    // 0x14170f162: and r12d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x14170f165: and r10d, edi
    *(bytes<0>*)<sym> = t454;

    // 0x14170f16a: cmp r12d, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x14170f177: lea r14d, [rbx + rcx]
    *(bytes<0>*)<sym> = t456;

    // 0x14170f17b: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t457;

    // 0x14170f186: mov r13d, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x14170f196: test r12d, r12d
    *(bytes<0>*)<sym> = v3778;

    // 0x14170f19d: add eax, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x14170f1a0: sub ecx, eax
    *(bytes<0>*)<sym> = t459;

    // 0x14170f1a2: add ecx, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x14170f1a4: neg eax
    *(bytes<0>*)<sym> = t459;

    // 0x14170f1a6: and eax, edi
    *(bytes<0>*)<sym> = t461;

    // 0x14170f1aa: and ebx, edi
    *(bytes<0>*)<sym> = t462;

    // 0x14170f1ac: cmp eax, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x14170f1b4: test eax, eax
    *(bytes<0>*)<sym> = v3903;

    // 0x14170f1d2: movzx eax, dl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x14170f2c9: mov ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x14170f2e2: xor edx, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x14170f324: movzx r12d, r10b
    *(bytes<0>*)<sym> = t468;

    // 0x14170f393: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t469;
    *(uint8_t*)0x7fff001fedf6 = t470;
    *(uint8_t*)0x7fff001fedf5 = t471;
    *(uint8_t*)0x7fff001fedf4 = t472;
    *(uint8_t*)0x7fff001fedf3 = t473;
    *(uint8_t*)0x7fff001fedf2 = t474;
    *(uint8_t*)0x7fff001fedf1 = t475;
    *(uint64_t*)0x7fff001fedf0 = v4422;

    // 0x14170f47e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4795;

    // 0x14170f485: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t476;
    *(uint8_t*)0x7fff001fedd6 = t477;
    *(uint8_t*)0x7fff001fedd5 = t478;
    *(uint8_t*)0x7fff001fedd4 = t479;
    *(uint8_t*)0x7fff001fedd3 = t480;
    *(uint8_t*)0x7fff001fedd2 = t481;
    *(uint8_t*)0x7fff001fedd1 = t482;
    *(uint64_t*)0x7fff001fedd0 = v4810;

    // 0x14170f48d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4829;

    // 0x14170f4ff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170f510: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4965;

    // 0x14170f578: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t483;
    *(uint8_t*)0x7fff001fed26 = t484;
    *(uint8_t*)0x7fff001fed25 = t485;
    *(uint8_t*)0x7fff001fed24 = t486;
    *(uint8_t*)0x7fff001fed23 = t487;
    *(uint8_t*)0x7fff001fed22 = t488;
    *(uint8_t*)0x7fff001fed21 = t489;
    *(uint64_t*)0x7fff001fed20 = v5116;

    // 0x14170f59c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x3f;
    *(uint8_t*)0x7fff001fedae = 0xc4;
    *(uint8_t*)0x7fff001fedad = 0x2e;
    *(uint8_t*)0x7fff001fedac = 0x9b;
    *(uint8_t*)0x7fff001fedab = 0x31;
    *(uint8_t*)0x7fff001fedaa = 0xac;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x14170f5d1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v5208;

    // 0x14170f6fe: cmp r15, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x14170f711: and eax, esi
    *(bytes<0>*)<sym> = t491;

    // 0x14170f716: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t492;
    *(uint8_t*)0x7fff001fed76 = t493;
    *(uint8_t*)0x7fff001fed75 = t494;
    *(uint8_t*)0x7fff001fed74 = t495;
    *(uint8_t*)0x7fff001fed73 = t496;
    *(uint8_t*)0x7fff001fed72 = t497;
    *(uint8_t*)0x7fff001fed71 = t498;
    *(uint64_t*)0x7fff001fed70 = v5575;

    // 0x14170f74d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x76;
    *(uint8_t*)0x7fff001fed1e = 0x20;
    *(uint8_t*)0x7fff001fed1d = 0xea;
    *(uint8_t*)0x7fff001fed1c = 0x4c;
    *(uint8_t*)0x7fff001fed1b = 0xa1;
    *(uint8_t*)0x7fff001fed1a = 0xfb;
    *(uint8_t*)0x7fff001fed19 = 0xa0;
    *(uint64_t*)0x7fff001fed18 = v5646;

    // 0x14170f834: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5908;

    // 0x14170f850: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t499;
    *(uint8_t*)0x7fff001fee0e = t500;
    *(uint8_t*)0x7fff001fee0d = t501;
    *(uint8_t*)0x7fff001fee0c = t502;
    *(uint8_t*)0x7fff001fee0b = t503;
    *(uint8_t*)0x7fff001fee0a = t504;
    *(uint8_t*)0x7fff001fee09 = t505;
    *(uint64_t*)0x7fff001fee08 = v5925;

    // 0x14170f85b: movzx esi, sil
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x14170f85f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t508;
    *(uint8_t*)0x7fff001fed7e = t509;
    *(uint8_t*)0x7fff001fed7d = t510;
    *(uint8_t*)0x7fff001fed7c = t511;
    *(uint8_t*)0x7fff001fed7b = t512;
    *(uint8_t*)0x7fff001fed7a = t513;
    *(uint8_t*)0x7fff001fed79 = t514;
    *(uint64_t*)0x7fff001fed78 = v5959;

    // 0x14170f880: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5694;

    // 0x14170f8b2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe5e0e75583faf020;

    // 0x14170f8e7: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6124;

    // 0x14170f93f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t515;
    *(uint8_t*)0x7fff001fede6 = t516;
    *(uint8_t*)0x7fff001fede5 = t517;
    *(uint8_t*)0x7fff001fede4 = t518;
    *(uint8_t*)0x7fff001fede3 = t519;
    *(uint8_t*)0x7fff001fede2 = t520;
    *(uint8_t*)0x7fff001fede1 = t521;
    *(uint64_t*)0x7fff001fede0 = v6240;

    // 0x14170f9e7: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6429;

    // 0x14170fa32: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa3a5c57861105538;

    // 0x14170fa41: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6534;

    // 0x14170fa82: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x41;
    *(uint8_t*)0x7fff001fedd6 = 0xc8;
    *(uint8_t*)0x7fff001fedd5 = 0x25;
    *(uint8_t*)0x7fff001fedd4 = 0xe8;
    *(uint8_t*)0x7fff001fedd3 = 0x96;
    *(uint8_t*)0x7fff001fedd2 = 0xad;
    *(uint8_t*)0x7fff001fedd1 = 0x59;
    *(uint64_t*)0x7fff001fedd0 = v6609;

    // 0x14170fabb: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6553;

    // 0x14170fac5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v6720;

    // 0x14170fb2a: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0xd2;
    *(uint8_t*)0x7fff001fedc6 = 0x25;
    *(uint8_t*)0x7fff001fedc5 = 0xe2;
    *(uint8_t*)0x7fff001fedc4 = 0x4f;
    *(uint8_t*)0x7fff001fedc3 = 0xfc;
    *(uint8_t*)0x7fff001fedc2 = 0x59;
    *(uint8_t*)0x7fff001fedc1 = 0x1a;
    *(uint64_t*)0x7fff001fedc0 = v6794;

    // 0x14170fb3b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x49;
    *(uint8_t*)0x7fff001fedbe = 0x8b;
    *(uint8_t*)0x7fff001fedbd = 0x7e;
    *(uint8_t*)0x7fff001fedbc = 0xc0;
    *(uint8_t*)0x7fff001fedbb = 0xb8;
    *(uint8_t*)0x7fff001fedba = 0x72;
    *(uint8_t*)0x7fff001fedb9 = 0x80;
    *(uint64_t*)0x7fff001fedb8 = v6814;

    // 0x14170fbf1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7093;

    // 0x14170fbf8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t529;
    *(uint8_t*)0x7fff001fed4e = t530;
    *(uint8_t*)0x7fff001fed4d = t531;
    *(uint8_t*)0x7fff001fed4c = t532;
    *(uint8_t*)0x7fff001fed4b = t533;
    *(uint8_t*)0x7fff001fed4a = t534;
    *(uint8_t*)0x7fff001fed49 = t535;
    *(uint64_t*)0x7fff001fed48 = v7117;

    // 0x14170fc21: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t536;
    *(uint8_t*)0x7fff001fede6 = t537;
    *(uint8_t*)0x7fff001fede5 = t538;
    *(uint8_t*)0x7fff001fede4 = t539;
    *(uint8_t*)0x7fff001fede3 = t540;
    *(uint8_t*)0x7fff001fede2 = t541;
    *(uint8_t*)0x7fff001fede1 = t542;
    *(uint64_t*)0x7fff001fede0 = v7176;

    // 0x14170fc36: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t543;
    *(uint8_t*)0x7fff001fedb6 = t544;
    *(uint8_t*)0x7fff001fedb5 = t545;
    *(uint8_t*)0x7fff001fedb4 = t546;
    *(uint8_t*)0x7fff001fedb3 = t547;
    *(uint8_t*)0x7fff001fedb2 = t548;
    *(uint8_t*)0x7fff001fedb1 = t549;
    *(uint64_t*)0x7fff001fedb0 = v7155;

    // 0x14170fc5a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t550;
    *(uint8_t*)0x7fff001fed3e = t551;
    *(uint8_t*)0x7fff001fed3d = t552;
    *(uint8_t*)0x7fff001fed3c = t553;
    *(uint8_t*)0x7fff001fed3b = t512;
    *(uint8_t*)0x7fff001fed3a = t513;
    *(uint8_t*)0x7fff001fed39 = t514;
    *(uint64_t*)0x7fff001fed38 = v7265;

    // 0x14170fc67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t554;
    *(uint8_t*)0x7fff001fedce = t555;
    *(uint8_t*)0x7fff001fedcd = t556;
    *(uint8_t*)0x7fff001fedcc = t557;
    *(uint8_t*)0x7fff001fedcb = t512;
    *(uint8_t*)0x7fff001fedca = t513;
    *(uint8_t*)0x7fff001fedc9 = t514;
    *(uint64_t*)0x7fff001fedc8 = v7283;

    // 0x14170fc9e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t558;
    *(uint8_t*)0x7fff001fed96 = t559;
    *(uint8_t*)0x7fff001fed95 = t560;
    *(uint8_t*)0x7fff001fed94 = t561;
    *(uint8_t*)0x7fff001fed93 = t562;
    *(uint8_t*)0x7fff001fed92 = t563;
    *(uint8_t*)0x7fff001fed91 = t564;
    *(uint64_t*)0x7fff001fed90 = v7351;

    // 0x14170fd39: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t565;
    *(uint8_t*)0x7fff001fed46 = t566;
    *(uint8_t*)0x7fff001fed45 = t567;
    *(uint8_t*)0x7fff001fed44 = t568;
    *(uint8_t*)0x7fff001fed43 = t569;
    *(uint8_t*)0x7fff001fed42 = t570;
    *(uint8_t*)0x7fff001fed41 = t571;
    *(uint64_t*)0x7fff001fed40 = v7512;

    // 0x14170fdb5: or eax, edx
    *(bytes<0>*)<sym> = t572;

    // 0x14170fdb7: lea r8d, [r9 + rdx]
    *(bytes<0>*)<sym> = t572;

    // 0x14170fdce: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x14170fdd5: and ecx, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x14170fdd7: and edi, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x14170fde9: mov r13d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x14170fdec: and r13d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x14170fdfc: lea r8d, [rbx + rax]
    *(bytes<0>*)<sym> = t575;

    // 0x14170fe00: or eax, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x14170fe04: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170fe0b: cmp r14d, edi
    *(bytes<0>*)<sym> = t577;

    // 0x14170fe17: and edi, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x14170fe1d: sub r8d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x14170fe20: and r11d, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x14170fe2a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t581;
    *(uint8_t*)0x7fff001fed56 = t582;
    *(uint8_t*)0x7fff001fed55 = t583;
    *(uint8_t*)0x7fff001fed54 = t584;
    *(uint8_t*)0x7fff001fed53 = t585;
    *(uint8_t*)0x7fff001fed52 = t586;
    *(uint8_t*)0x7fff001fed51 = t587;
    *(uint64_t*)0x7fff001fed50 = v7913;

    // 0x14170fe35: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t588;
    *(uint8_t*)0x7fff001fed8e = t589;
    *(uint8_t*)0x7fff001fed8d = t590;
    *(uint8_t*)0x7fff001fed8c = t591;
    *(uint8_t*)0x7fff001fed8b = t592;
    *(uint8_t*)0x7fff001fed8a = t593;
    *(uint8_t*)0x7fff001fed89 = t594;
    *(uint64_t*)0x7fff001fed88 = v7931;

    // 0x14170fe46: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170fe65: mov qword ptr [r13 + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7979;

    // 0x14170fe6c: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14170fe7a: cmp r11d, edi
    *(bytes<0>*)<sym> = t595;

    // 0x14170fe93: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t596;
    *(uint8_t*)0x7fff001fee06 = t597;
    *(uint8_t*)0x7fff001fee05 = t598;
    *(uint8_t*)0x7fff001fee04 = t599;
    *(uint8_t*)0x7fff001fee03 = t600;
    *(uint8_t*)0x7fff001fee02 = t601;
    *(uint8_t*)0x7fff001fee01 = t602;
    *(uint64_t*)0x7fff001fee00 = v8035;

    // 0x14170fe9e: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t596;
    *(uint8_t*)0x7fff001fee46 = t597;
    *(uint8_t*)0x7fff001fee45 = t598;
    *(uint8_t*)0x7fff001fee44 = t599;
    *(uint8_t*)0x7fff001fee43 = t600;
    *(uint8_t*)0x7fff001fee42 = t601;
    *(uint8_t*)0x7fff001fee41 = t602;
    *(uint64_t*)0x7fff001fee40 = v8035;

    // 0x14170fea8: mov qword ptr [rbx + 8], r11
    *(uint8_t*)0x7fff001fee4f = t603;
    *(uint8_t*)0x7fff001fee4e = t604;
    *(uint8_t*)0x7fff001fee4d = t605;
    *(uint8_t*)0x7fff001fee4c = t606;
    *(uint8_t*)0x7fff001fee4b = t607;
    *(uint8_t*)0x7fff001fee4a = t608;
    *(uint8_t*)0x7fff001fee49 = t609;
    *(uint64_t*)0x7fff001fee48 = v8061;

    // 0x14170feb3: mov qword ptr [rbx + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t610;
    *(uint8_t*)0x7fff001fee76 = t611;
    *(uint8_t*)0x7fff001fee75 = t612;
    *(uint8_t*)0x7fff001fee74 = t613;
    *(uint8_t*)0x7fff001fee73 = t614;
    *(uint8_t*)0x7fff001fee72 = t615;
    *(uint8_t*)0x7fff001fee71 = t616;
    *(uint64_t*)0x7fff001fee70 = v8074;

    // 0x14170feb7: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t617;
    *(uint8_t*)0x7fff001fee96 = t618;
    *(uint8_t*)0x7fff001fee95 = t619;
    *(uint8_t*)0x7fff001fee94 = t620;
    *(uint8_t*)0x7fff001fee93 = t621;
    *(uint8_t*)0x7fff001fee92 = t622;
    *(uint8_t*)0x7fff001fee91 = t623;
    *(uint64_t*)0x7fff001fee90 = v7698;

    // 0x14170febb: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t624;
    *(uint8_t*)0x7fff001feece = t625;
    *(uint8_t*)0x7fff001feecd = t626;
    *(uint8_t*)0x7fff001feecc = t627;
    *(uint8_t*)0x7fff001feecb = t628;
    *(uint8_t*)0x7fff001feeca = t629;
    *(uint8_t*)0x7fff001feec9 = t630;
    *(uint64_t*)0x7fff001feec8 = v7747;

    // 0x14170fec6: add eax, ecx
    *(bytes<0>*)<sym> = t631;

    // 0x14170fec8: neg eax
    *(bytes<0>*)<sym> = t632;

    // 0x14170feca: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t633;

    // 0x14170fefb: movzx eax, r9b
    *(bytes<0>*)<sym> = t634;
    *(bytes<0>*)<sym> = t635;

    // 0x14170ff58: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t636;
    *(uint8_t*)0x7fff001fef2e = t637;
    *(uint8_t*)0x7fff001fef2d = t638;
    *(uint8_t*)0x7fff001fef2c = t639;
    *(uint8_t*)0x7fff001fef2b = t640;
    *(uint8_t*)0x7fff001fef2a = t641;
    *(uint8_t*)0x7fff001fef29 = t642;
    *(uint64_t*)0x7fff001fef28 = v8285;

    // 0x14170ffcd: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t643;
    *(uint8_t*)0x7fff001fef36 = t644;
    *(uint8_t*)0x7fff001fef35 = t645;
    *(uint8_t*)0x7fff001fef34 = t646;
    *(uint8_t*)0x7fff001fef33 = t647;
    *(uint8_t*)0x7fff001fef32 = t648;
    *(uint8_t*)0x7fff001fef31 = t649;
    *(uint64_t*)0x7fff001fef30 = v8436;

    // 0x141710014: mov qword ptr [rbx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t650;
    *(uint8_t*)0x7fff001fef96 = t651;
    *(uint8_t*)0x7fff001fef95 = t652;
    *(uint8_t*)0x7fff001fef94 = t653;
    *(uint8_t*)0x7fff001fef93 = t654;
    *(uint8_t*)0x7fff001fef92 = t655;
    *(uint8_t*)0x7fff001fef91 = t656;
    *(uint64_t*)0x7fff001fef90 = v8528;

    // 0x141710033: mov qword ptr [rbx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t657;
    *(uint8_t*)0x7fff001fef9e = t658;
    *(uint8_t*)0x7fff001fef9d = t659;
    *(uint8_t*)0x7fff001fef9c = t660;
    *(uint8_t*)0x7fff001fef9b = t661;
    *(uint8_t*)0x7fff001fef9a = t662;
    *(uint8_t*)0x7fff001fef99 = t663;
    *(uint64_t*)0x7fff001fef98 = v8563;

    // 0x141710071: mov qword ptr [rbx + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v8652;

    // 0x1417100ce: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8755;

    // 0x1417100e2: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8776;

    // 0x141710126: mov qword ptr [rbx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8829;

    // 0x14047e21f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe2;
    *(uint64_t*)0x7fff001fee38 = 0x14047e224;

    // 0x14047e22c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe2;
    *(uint64_t*)0x7fff001feff8 = 0x14047e230;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t671;
    *(uint8_t*)0x7fff001feff6 = t672;
    *(uint8_t*)0x7fff001feff5 = t673;
    *(uint8_t*)0x7fff001feff4 = t674;
    *(uint8_t*)0x7fff001feff3 = t675;
    *(uint8_t*)0x7fff001feff2 = t676;
    *(uint8_t*)0x7fff001feff1 = t677;
    *(uint64_t*)0x7fff001feff0 = v9060;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t678;
    *(uint8_t*)0x7fff001fefee = t679;
    *(uint8_t*)0x7fff001fefed = t680;
    *(uint8_t*)0x7fff001fefec = t681;
    *(uint8_t*)0x7fff001fefeb = t682;
    *(uint8_t*)0x7fff001fefea = t683;
    *(uint8_t*)0x7fff001fefe9 = t684;
    *(uint64_t*)0x7fff001fefe8 = v9068;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t685;
    *(uint8_t*)0x7fff001fefe6 = t686;
    *(uint8_t*)0x7fff001fefe5 = t687;
    *(uint8_t*)0x7fff001fefe4 = t688;
    *(uint8_t*)0x7fff001fefe3 = t689;
    *(uint8_t*)0x7fff001fefe2 = t690;
    *(uint8_t*)0x7fff001fefe1 = t691;
    *(uint64_t*)0x7fff001fefe0 = v9100;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t692;
    *(uint8_t*)0x7fff001fefde = t693;
    *(uint8_t*)0x7fff001fefdd = t694;
    *(uint8_t*)0x7fff001fefdc = t695;
    *(uint8_t*)0x7fff001fefdb = t696;
    *(uint8_t*)0x7fff001fefda = t697;
    *(uint8_t*)0x7fff001fefd9 = t698;
    *(uint64_t*)0x7fff001fefd8 = v9098;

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
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;
```
