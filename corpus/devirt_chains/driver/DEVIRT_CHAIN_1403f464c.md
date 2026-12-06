# Devirtualized pseudocode — chain driver_1403f464c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f464c` |
| seed | `0x244e6772571ef2d6` |
| insns_emulated | `3620` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x313ef2c0c0ec7be` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 966 |
| raw mem_writes | 6303 |
| stmts after lifting | 2295 |
| constant-only writes before fold | 998 |
| constant-only writes after fold  | 998 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 440 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0x313ef2c0c0eb3fc
   rcx = 0xa59c435b27ade329
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x313ef2c0c0ec7c0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2859)
    t2 = (v2864 ^ v2862)
    t3 = (v2868 * v2862)
    t4 = (v2879 >> 0x3c)
    t5 = (v2888 >> 0x20)
    t6 = (v2890 >> (zext<64>(extract<7:0>(v2881)) & 0x3f))
    t7 = (v2897 ^ v2875)
    t8 = (v2915 ^ v2913)
    t9 = (v2919 * v2913)
   t10 = (v2930 >> 0x3c)
   t11 = (v2939 >> 0x20)
   t12 = (v2941 >> (zext<64>(extract<7:0>(v2932)) & 0x3f))
   t13 = (v2911 * v2862)
   t14 = (v2948 ^ v2926)
   t15 = (v2959 * v2913)
   t16 = (v2966 ^ v2955)
   t17 = (v2977 ^ v2970)
   t18 = concat(0x0, ((v2991 == 0) ? 0x1 : 0x0))
   t19 = (v3008 ^ v3006)
   t20 = (v3021 * v3006)
   t21 = (v3032 >> 0x3c)
   t22 = (v3041 >> 0x20)
   t23 = (v3043 >> (zext<64>(extract<7:0>(v3034)) & 0x3f))
   t24 = (v3050 ^ v3028)
   t25 = (v3057 * v3006)
   t26 = (v3064 ^ v2955)
   t27 = (v3086 ^ v3068)
   t28 = concat(0x0, ((v3100 == 0) ? 0x1 : 0x0))
   t29 = (v3095 | v2986)
   t30 = concat(0x0, ((v3127 == 1) ? 0x1 : 0x0))
   t31 = (v3133 ^ v3131)
   t32 = (v3135 * v3131)
   t33 = (v3146 >> 0x3c)
   t34 = (v3155 >> 0x20)
   t35 = (v3157 >> (zext<64>(extract<7:0>(v3148)) & 0x3f))
   t36 = (v3164 ^ v3142)
   t37 = (v3171 * v3131)
   t38 = (v3178 ^ v2955)
   t39 = concat(0x0, ((v3204 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v3204 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3223)
   t42 = (v2857 * v3224)
   t43 = (v3292 - v3242)
   t44 = (v3725 ^ v3723)
   t45 = (v3729 * v3723)
   t46 = (v3740 >> 0x3c)
   t47 = (v3749 >> 0x20)
   t48 = (v3751 >> (zext<64>(extract<7:0>(v3742)) & 0x3f))
   t49 = (v3767 ^ v3765)
   t50 = (v3769 * v3765)
   t51 = (v3780 >> 0x3c)
   t52 = (v3789 >> 0x20)
   t53 = (v3791 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
   t54 = (v3758 ^ v3736)
   t55 = (v3805 * v3723)
   t56 = (v3798 ^ v3776)
   t57 = (v3816 * v3765)
   t58 = (v3812 ^ v3823)
   t59 = (v3834 ^ v3827)
   t60 = (v3856 ^ v3843)
   t61 = (v3858 * v3843)
   t62 = (v3869 >> 0x3c)
   t63 = (v3878 >> 0x20)
   t64 = (v3880 >> (zext<64>(extract<7:0>(v3871)) & 0x3f))
   t65 = (v3887 ^ v3865)
   t66 = (v3894 * v3843)
   t67 = (v3901 ^ v3823)
   t68 = (v3923 ^ v3905)
   t69 = (v3925 | v3836)
   t70 = concat(extract<63:8>(v3836), ((v3957 == 1) ? 0x1 : 0x0))
   t71 = (v3963 ^ v3961)
   t72 = (v3965 * v3961)
   t73 = (v3978 >> 0x3c)
   t74 = (v3987 >> 0x20)
   t75 = (v3989 >> (zext<64>(extract<7:0>(v3980)) & 0x3f))
   t76 = (v3996 ^ v3972)
   t77 = concat(extract<63:8>(v3836), (((v3957 == 1) ? 0x1 : 0x0) & 0x1))
   t78 = (v4003 * v3976)
   t79 = (v4017 ^ v3823)
   t80 = concat(0x0, ((v4043 == 1) ? 0x1 : 0x0))
   t81 = (v4051 ^ v4049)
   t82 = (v4053 * v4049)
   t83 = (v4064 >> 0x3c)
   t84 = (v4073 >> 0x20)
   t85 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t86 = zext<?>(v4090)
   t87 = zext<?>(v4093)
   t88 = (v4082 ^ v4060)
   t89 = (v4112 * v4049)
   t90 = (v4125 ^ v4123)
   t91 = (v4127 * v4123)
   t92 = (v4138 >> 0x3c)
   t93 = (v4147 >> 0x20)
   t94 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t95 = (v4156 ^ v4134)
   t96 = (v4163 * v4123)
   t97 = (v4170 ^ v4119)
   t98 = (v4181 ^ v4174)
   t99 = (v4192 ^ v4190)
  t100 = (v4205 * v4190)
  t101 = (v4216 >> 0x3c)
  t102 = (v4225 >> 0x20)
  t103 = (v4227 >> (zext<64>(extract<7:0>(v4218)) & 0x3f))
  t104 = (v4234 ^ v4212)
  t105 = (v4241 * v4190)
  t106 = (v4248 ^ v4119)
  t107 = (v4261 ^ v4259)
  t108 = (v4263 * v4259)
  t109 = (v4274 >> 0x3c)
  t110 = (v4283 >> 0x20)
  t111 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
  t112 = (v4299 ^ v4252)
  t113 = (v4301 | v4183)
  t114 = (v4292 ^ v4270)
  t115 = (v4315 * v4259)
  t116 = (v4322 ^ v4119)
  t117 = (v4333 ^ v4326)
  t118 = (v4335 | v4308)
  t119 = concat(0x0, ((v4358 == 1) ? 0x1 : 0x0))
  t120 = (v4094 | v4479)
  t121 = (v4481 | v4472)
  t122 = (v4495 * v4488)
  t123 = (v4501 + v4497)
  t124 = (v4511 * v2057)
  t125 = (v4532 * v4479)
  t126 = (v2822 - v4576)
  t127 = (v4551 + v4580)
  t128 = (v4636 + v4596)
  t129 = (v4643 - v4600)
  t130 = (v4659 + v4651)
  t131 = (v4707 + v4596)
  t132 = (v4714 - v4600)
  t133 = (v4722 - v4671)
  t134 = (v4738 + v4730)
  t135 = (v4576 + v4748)
  t136 = (v4750 + v4600)
  t137 = (v4758 + v4671)
  t138 = (v4974 ^ v4972)
  t139 = (v4976 * v4972)
  t140 = (v4987 >> 0x3c)
  t141 = (v4996 >> 0x20)
  t142 = (v4998 >> (zext<64>(extract<7:0>(v4989)) & 0x3f))
  t143 = (v5005 ^ v4983)
  t144 = (v5031 * v4972)
  t145 = (v5038 ^ v2955)
  t146 = (v5089 + v5042)
  t147 = (v5091 * v3224)
  t148 = (v5121 - v5117)
  t149 = (v5131 + v5117)
  t150 = (v5110 - v5135)
  t151 = (v5151 + v5143)
  t152 = (v5175 ^ v5173)
  t153 = (v5177 * v5173)
  t154 = (v5188 >> 0x3c)
  t155 = (v5197 >> 0x20)
  t156 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
  t157 = (v5206 ^ v5184)
  t158 = (v5213 * v5173)
  t159 = (v5220 ^ v3823)
  t160 = (v5231 - v5165)
  t161 = (v5224 - v5165)
  t162 = (v5245 - v5241)
  t163 = (v5261 + v5253)
  t164 = (v5273 ^ v5275)
  t165 = (v5277 * v5275)
  t166 = (v5288 >> 0x3c)
  t167 = (v5297 >> 0x20)
  t168 = (v5299 >> (zext<64>(extract<7:0>(v5290)) & 0x3f))
  t169 = (v5306 ^ v5284)
  t170 = (v5313 * v5275)
  t171 = (v5320 ^ v4119)
  t172 = (v5263 * v4094)
  t173 = (v5241 + v5331)
  t174 = (v5335 + v5165)
  t175 = (v5324 - v5165)
  t176 = (v5345 - v5241)
  t177 = (v5353 - v5331)
  t178 = (v5369 - v5337)
  t179 = (v5391 + v5383)
  t180 = (v5337 + v5403)
  t181 = (v5432 + v5424)
  t182 = zext<?>(v5480)
  t183 = zext<?>(v5483)
  t184 = zext<?>(v5491)
  t185 = zext<?>(v5502)
  t186 = zext<?>(v5507)
  t187 = zext<?>(v5515)
  t188 = zext<?>(v5524)
  t189 = zext<?>(v5527)
  t190 = zext<?>(v5536)
  t191 = (v5544 >> 0x1d)
  t192 = (v5566 >> 0x1c)
  t193 = zext<?>(v5577)
  t194 = zext<?>(v5580)
  t195 = concat(0x0, ((v5597 == 1) ? 0x1 : 0x0))
  t196 = concat(0x0, (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v5622)
  t198 = zext<?>(v5627)
  t199 = zext<?>(v5632)
  t200 = zext<?>(v5641)
  t201 = (v5642 << 0x1d)
  t202 = (v5537 | v5652)
  t203 = zext<?>(v5666)
  t204 = zext<?>(v5674)
  t205 = (v5568 >> 0x3a)
  t206 = (v5702 >> 0x39)
  t207 = concat(extract<63:8>(v5704), (extract<7:0>(v5704) & 0x3a))
  t208 = concat(0xa8696, ((v5731 == 1) ? 0x1 : 0x0))
  t209 = concat(extract<63:8>(v5623), ((v5744 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v5597 == 1) ? 0x1 : 0x0) & ((v5744 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((v5597 == 1) ? 0x1 : 0x0) & ((v5744 == 1) ? 0x1 : 0x0)) | ((v5731 == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v5762)
  t213 = zext<?>(v5771)
  t214 = concat(extract<63:8>(v5772), ((v5785 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0) & ((v5785 == 1) ? 0x1 : 0x0)))
  t216 = (v5806 + v5804)
  t217 = concat(extract<63:8>(v5808), (((~(v5798) & ~(v5802)) == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v5808), ((((~(v5798) & ~(v5802)) == 1) ? 0x1 : 0x0) | ((((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0) & ((v5785 == 1) ? 0x1 : 0x0))))
  t219 = concat(extract<63:8>(v5808), (((((~(v5798) & ~(v5802)) == 1) ? 0x1 : 0x0) | ((((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0) & ((v5785 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x3a)))
  t220 = concat(0x0, (((((v5597 == 1) ? 0x1 : 0x0) & ((v5744 == 1) ? 0x1 : 0x0)) | ((v5731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5684)))
  t221 = concat(0x0, ((((((v5597 == 1) ? 0x1 : 0x0) & ((v5744 == 1) ? 0x1 : 0x0)) | ((v5731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5684)) - (((((~(v5798) & ~(v5802)) == 1) ? 0x1 : 0x0) | ((((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0) & ((v5785 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x3a))))
  t222 = concat(0x0, (((((((v5597 == 1) ? 0x1 : 0x0) & ((v5744 == 1) ? 0x1 : 0x0)) | ((v5731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5684)) - (((((~(v5798) & ~(v5802)) == 1) ? 0x1 : 0x0) | ((((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0) & ((v5785 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x3a))) + 0x1d))
  t223 = zext<?>(v5937)
  t224 = (v5938 << 0x3a)
  t225 = (v5659 & v5947)
  t226 = (v5949 | v5940)
  t227 = (v5956 - v5823)
  t228 = (v5994 * v3224)
  t229 = (v5823 + v6002)
  t230 = (v5853 - v6006)
  t231 = (v6002 + v6022)
  t232 = -(v6026)
  t233 = (v6048 - v6006)
  t234 = (v6050 + v5976)
  t235 = (v6058 - v6022)
  t236 = (v6074 + v6082)
  t237 = (v5855 - v6006)
  t238 = (v6096 - v6022)
  t239 = (v6112 - v6092)
  t240 = (v6022 + v6006)
  t241 = (v6034 - v6120)
  t242 = (v6136 + v6120)
  t243 = (v6160 * v6162)
  t244 = (v6128 - v6164)
  t245 = (v6144 - v6164)
  t246 = (v6152 + v6164)
  t247 = (v6224 & v6226)
  t248 = (v6228 + v6228)
  t249 = (v6243 + v6226)
  t250 = (v6245 - v6235)
  t251 = (v6265 & v6263)
  t252 = (v6253 & v6263)
  t253 = (v6281 >> 0x27)
  t254 = (v6290 >> 0x26)
  t255 = zext<?>(v6299)
  t256 = zext<?>(v6315)
  t257 = (v6255 & v6263)
  t258 = zext<?>(v6339)
  t259 = zext<?>(v6348)
  t260 = (v6349 << 0x27)
  t261 = (v6357 | v6324)
  t262 = (v6371 - v6364)
  t263 = (v6373 * v6417)
  t264 = (v6435 + v6364)
  t265 = zext<?>(v6460)
  t266 = zext<?>(v6463)
  t267 = zext<?>(v6471)
  t268 = zext<?>(v6480)
  t269 = zext<?>(v6489)
  t270 = zext<?>(v6492)
  t271 = zext<?>(v6501)
  t272 = zext<?>(v6504)
  t273 = zext<?>(v6512)
  t274 = zext<?>(v6520)
  t275 = concat(0x0, ((v6537 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v6581)
  t278 = zext<?>(v6592)
  t279 = zext<?>(v6597)
  t280 = zext<?>(v6605)
  t281 = zext<?>(v6614)
  t282 = zext<?>(v6623)
  t283 = (v6615 << 0x1d)
  t284 = (v6513 | v6631)
  t285 = concat(extract<63:8>(v6645), (extract<7:0>(v6645) & 0x1f))
  t286 = concat(extract<63:8>(v6631), ((v6656 == 1) ? 0x1 : 0x0))
  t287 = concat(0x17f027, ((v6669 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, (((v6537 == 1) ? 0x1 : 0x0) & ((v6669 == 1) ? 0x1 : 0x0)))
  t289 = concat(0x0, ((((v6537 == 1) ? 0x1 : 0x0) & ((v6669 == 1) ? 0x1 : 0x0)) | ((v6656 == 1) ? 0x1 : 0x0)))
  t290 = concat(extract<63:8>(v6695), (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v6723)
  t292 = zext<?>(v6731)
  t293 = concat(extract<63:8>(v6598), ((v6745 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, ((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)))
  t295 = concat(0x0, (((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, ((((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6645) & 0x1f)))
  t297 = concat(0x0, (((((v6537 == 1) ? 0x1 : 0x0) & ((v6669 == 1) ? 0x1 : 0x0)) | ((v6656 == 1) ? 0x1 : 0x0)) + v5699))
  t298 = concat(0x0, ((((((v6537 == 1) ? 0x1 : 0x0) & ((v6669 == 1) ? 0x1 : 0x0)) | ((v6656 == 1) ? 0x1 : 0x0)) + v5699) - ((((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6645) & 0x1f))))
  t299 = (v6638 & v6787)
  t300 = concat(0x0, (((((((v6537 == 1) ? 0x1 : 0x0) & ((v6669 == 1) ? 0x1 : 0x0)) | ((v6656 == 1) ? 0x1 : 0x0)) + v5699) - ((((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6645) & 0x1f))) + 0x2f))
  t301 = zext<?>(v6805)
  t302 = (v6806 << 0x3a)
  t303 = (v6789 | v6808)
  t304 = (v6840 - v6815)
  t305 = (v5851 >> 0x22)
  t306 = (v6850 + v6815)
  t307 = (v6869 & v6898)
  t308 = (v7029 >> 0x26)
  t309 = (v6989 & v7054)
  t310 = (v7070 >> 0x27)
  t311 = zext<?>(v7087)
  t312 = (v6991 & v7054)
  t313 = (v7111 << 0x27)
  t314 = (v7130 | v7096)
  t315 = -(v7137)
  t316 = (v7146 * v7154)
  t317 = (v7156 + v7137)
  t318 = (v7189 - v7181)
  t319 = (v7199 + v7191)
  t320 = (v7201 * v7154)
  t321 = (v7215 + v7209)
  t322 = (v7257 | v4432)
  t323 = (v7259 | v3102)
  t324 = (v7282 | v7284)
  t325 = (v7286 | v7275)
  t326 = (v7302 - v7304)
  t327 = (v7293 * v7306)
  t328 = -(v7304)
  t329 = (v7304 + v7314)
  t330 = (v7320 - v7314)
  t331 = (v7306 - v7314)
  t332 = (v7484 - v7472)
  t333 = (v7486 * v7496)
  t334 = (v7503 + v7476)
  t335 = -(v7528)
  t336 = (v7532 * v7540)
  t337 = (v7528 + v7542)
  t338 = (v6838 - v7546)
  t339 = (v7542 + v7564)
  t340 = (v7564 + v7546)
  t341 = -(v7568)
  t342 = (v7137 - v7576)
  t343 = (v6815 - v7576)
  t344 = (v7626 - v7614)
  t345 = (v7584 - v7634)
  t346 = (v7576 + v7634)
  t347 = (v7666 * v7284)
  t348 = (v7642 - v7668)
  t349 = (v7650 - v7668)
  t350 = (v7658 + v7668)
  t351 = (v7762 * v7540)
  t352 = (v7768 * v7540)
  t353 = (v7774 + v7770)
  t354 = (v7770 - v7784)
  t355 = (v7796 + v7788)
  t356 = (v7818 + v7810)
  t357 = (v7810 - v7828)
  t358 = (v7840 + v7832)
  t359 = (v7842 * v7284)
  t360 = (v7832 - v7850)
  t361 = (v7862 + v7854)
  t362 = (v7884 + v7876)
  t363 = (v7764 + v4931)
  t364 = (v7898 + v7784)
  t365 = (v7914 + v7828)
  t366 = (v7922 + v7850)
  t367 = (v7954 + v7946)
  t368 = (v7956 + v5446)
  t369 = (v8138 * v8136)
  t370 = (v8144 >> 0x20)
  t371 = (v8153 >> 0x3c)
  t372 = (v8146 >> (zext<64>(extract<7:0>(v8155)) & 0x3f))
  t373 = (v8162 ^ v8140)
  t374 = (v8169 * v8136)
  t375 = (v8176 ^ v8004)
  t376 = (v8200 * v8180)
  t377 = (v8206 ^ v8004)
  t378 = (v8208 ^ v8202)
  t379 = (v8180 * v8134)
  t380 = (v8226 - v8222)
  t381 = extract<63:56>(v2048)
  t382 = extract<55:48>(v2048)
  t383 = extract<47:40>(v2048)
  t384 = extract<39:32>(v2048)
  t385 = extract<31:24>(v2048)
  t386 = extract<23:16>(v2048)
  t387 = extract<15:8>(v2048)
  t388 = extract<63:56>(v2050)
  t389 = extract<55:48>(v2050)
  t390 = extract<47:40>(v2050)
  t391 = extract<39:32>(v2050)
  t392 = extract<31:24>(v2050)
  t393 = extract<23:16>(v2050)
  t394 = extract<15:8>(v2050)
  t395 = extract<63:56>(v2054)
  t396 = extract<55:48>(v2054)
  t397 = extract<47:40>(v2054)
  t398 = extract<39:32>(v2054)
  t399 = extract<31:24>(v2054)
  t400 = extract<23:16>(v2054)
  t401 = extract<15:8>(v2054)
  t402 = extract<63:56>(v2058)
  t403 = extract<55:48>(v2058)
  t404 = extract<47:40>(v2058)
  t405 = extract<39:32>(v2058)
  t406 = extract<31:24>(v2058)
  t407 = extract<23:16>(v2058)
  t408 = extract<15:8>(v2058)
  t409 = extract<63:56>(v2056)
  t410 = extract<55:48>(v2056)
  t411 = extract<47:40>(v2056)
  t412 = extract<39:32>(v2056)
  t413 = extract<31:24>(v2056)
  t414 = extract<23:16>(v2056)
  t415 = extract<15:8>(v2056)
  t416 = extract<63:56>(v2051)
  t417 = extract<55:48>(v2051)
  t418 = extract<47:40>(v2051)
  t419 = extract<39:32>(v2051)
  t420 = extract<31:24>(v2051)
  t421 = extract<23:16>(v2051)
  t422 = extract<15:8>(v2051)
  t423 = extract<63:56>(v2053)
  t424 = extract<55:48>(v2053)
  t425 = extract<47:40>(v2053)
  t426 = extract<39:32>(v2053)
  t427 = extract<31:24>(v2053)
  t428 = extract<23:16>(v2053)
  t429 = extract<15:8>(v2053)
  t430 = extract<63:56>(v2055)
  t431 = extract<55:48>(v2055)
  t432 = extract<47:40>(v2055)
  t433 = extract<39:32>(v2055)
  t434 = extract<31:24>(v2055)
  t435 = extract<23:16>(v2055)
  t436 = extract<15:8>(v2055)
  t437 = extract<63:56>(v2057)
  t438 = extract<55:48>(v2057)
  t439 = extract<47:40>(v2057)
  t440 = extract<39:32>(v2057)
  t441 = extract<31:24>(v2057)
  t442 = extract<23:16>(v2057)
  t443 = extract<15:8>(v2057)
  t444 = extract<63:56>(v2403)
  t445 = extract<55:48>(v2403)
  t446 = extract<47:40>(v2403)
  t447 = extract<39:32>(v2403)
  t448 = extract<31:24>(v2403)
  t449 = extract<23:16>(v2403)
  t450 = extract<15:8>(v2403)
  t451 = extract<63:56>(v2059)
  t452 = extract<55:48>(v2059)
  t453 = extract<47:40>(v2059)
  t454 = extract<39:32>(v2059)
  t455 = extract<31:24>(v2059)
  t456 = extract<23:16>(v2059)
  t457 = extract<15:8>(v2059)
  t458 = extract<63:56>(v2049)
  t459 = extract<55:48>(v2049)
  t460 = extract<47:40>(v2049)
  t461 = extract<39:32>(v2049)
  t462 = extract<31:24>(v2049)
  t463 = extract<23:16>(v2049)
  t464 = extract<15:8>(v2049)
  t465 = extract<63:56>(v2805)
  t466 = extract<55:48>(v2805)
  t467 = extract<47:40>(v2805)
  t468 = extract<39:32>(v2805)
  t469 = extract<31:24>(v2805)
  t470 = extract<23:16>(v2805)
  t471 = extract<15:8>(v2805)
  t472 = extract<31:0>(v2805)
  t473 = extract<63:56>(v2917)
  t474 = extract<55:48>(v2917)
  t475 = extract<47:40>(v2917)
  t476 = extract<39:32>(v2917)
  t477 = extract<63:56>(v2955)
  t478 = extract<55:48>(v2955)
  t479 = extract<47:40>(v2955)
  t480 = extract<39:32>(v2955)
  t481 = extract<31:24>(v2955)
  t482 = extract<23:16>(v2955)
  t483 = extract<15:8>(v2955)
  t484 = (v3182 - v3189)
  t485 = (extract<31:0>(v3221) & extract<31:0>(v3129))
  t486 = extract<63:56>(v3224)
  t487 = extract<55:48>(v3224)
  t488 = extract<47:40>(v3224)
  t489 = extract<39:32>(v3224)
  t490 = extract<31:24>(v3223)
  t491 = extract<23:16>(v3223)
  t492 = extract<15:8>(v3223)
  t493 = extract<63:56>(v3242)
  t494 = extract<55:48>(v3242)
  t495 = extract<47:40>(v3242)
  t496 = extract<39:32>(v3242)
  t497 = extract<31:24>(v3242)
  t498 = extract<23:16>(v3242)
  t499 = extract<15:8>(v3242)
  t500 = extract<63:56>(v3308)
  t501 = extract<55:48>(v3308)
  t502 = extract<47:40>(v3308)
  t503 = extract<39:32>(v3308)
  t504 = extract<31:24>(v3308)
  t505 = extract<23:16>(v3308)
  t506 = extract<15:8>(v3308)
  t507 = extract<63:56>(v3727)
  t508 = extract<55:48>(v3727)
  t509 = extract<47:40>(v3727)
  t510 = extract<39:32>(v3727)
  t511 = extract<31:24>(v3727)
  t512 = extract<23:16>(v3727)
  t513 = extract<15:8>(v3727)
  t514 = extract<63:56>(v3823)
  t515 = extract<55:48>(v3823)
  t516 = extract<47:40>(v3823)
  t517 = extract<39:32>(v3823)
  t518 = extract<31:24>(v3823)
  t519 = extract<23:16>(v3823)
  t520 = extract<15:8>(v3823)
  t521 = (v4021 - v4028)
  t522 = (((v3957 == 1) ? 0x1 : 0x0) & 0x1)
  t523 = zext<?>(v4089)
  t524 = (extract<31:0>(v4045) & v4090)
  t525 = extract<63:56>(v4094)
  t526 = extract<55:48>(v4094)
  t527 = extract<47:40>(v4094)
  t528 = extract<39:32>(v4094)
  t529 = extract<31:24>(v4093)
  t530 = extract<23:16>(v4093)
  t531 = extract<15:8>(v4093)
  t532 = extract<63:56>(v4047)
  t533 = extract<55:48>(v4047)
  t534 = extract<47:40>(v4047)
  t535 = extract<39:32>(v4047)
  t536 = extract<31:24>(v4047)
  t537 = extract<23:16>(v4047)
  t538 = extract<15:8>(v4047)
  t539 = extract<63:56>(v4561)
  t540 = extract<55:48>(v4561)
  t541 = extract<47:40>(v4561)
  t542 = extract<39:32>(v4561)
  t543 = extract<31:24>(v4561)
  t544 = extract<23:16>(v4561)
  t545 = extract<15:8>(v4561)
  t546 = extract<63:56>(v4766)
  t547 = extract<55:48>(v4766)
  t548 = extract<47:40>(v4766)
  t549 = extract<39:32>(v4766)
  t550 = extract<31:24>(v4766)
  t551 = extract<23:16>(v4766)
  t552 = extract<15:8>(v4766)
  t553 = extract<63:56>(v5446)
  t554 = extract<55:48>(v5446)
  t555 = extract<47:40>(v5446)
  t556 = extract<39:32>(v5446)
  t557 = extract<31:24>(v5446)
  t558 = extract<23:16>(v5446)
  t559 = extract<15:8>(v5446)
  t560 = extract<31:0>(v5478)
  t561 = (v5480 & 0x9478a2)
  t562 = (v5483 + v5483)
  t563 = extract<31:0>((v5271 + v5500))
  t564 = (v5502 & 0x1fffffff)
  t565 = -(v5491)
  t566 = extract<31:0>((v5271 + v5516))
  t567 = (v5524 + 0x109478a2)
  t568 = (v5527 & 0x1fffffff)
  t569 = extract<63:56>(v5546)
  t570 = extract<55:48>(v5546)
  t571 = extract<47:40>(v5546)
  t572 = extract<39:32>(v5546)
  t573 = extract<31:24>(v5546)
  t574 = extract<23:16>(v5546)
  t575 = extract<15:8>(v5546)
  t576 = extract<31:0>(v5570)
  t577 = (v5577 & 0x150d2c41)
  t578 = (v5507 - 0x109478a2)
  t579 = (v5536 - v5507)
  t580 = extract<31:0>((v5603 + v5553))
  t581 = extract<31:0>((v5623 + v5625))
  t582 = (v5627 - v5580)
  t583 = (v5632 - extract<31:0>(v5620))
  t584 = (v5627 & 0x1fffffff)
  t585 = (v5641 & 0x1fffffff)
  t586 = extract<63:56>(v5684)
  t587 = extract<55:48>(v5684)
  t588 = extract<47:40>(v5684)
  t589 = extract<39:32>(v5684)
  t590 = extract<31:24>(v5684)
  t591 = extract<23:16>(v5684)
  t592 = extract<15:8>(v5684)
  t593 = extract<63:56>(v5704)
  t594 = extract<55:48>(v5704)
  t595 = extract<47:40>(v5704)
  t596 = extract<39:32>(v5704)
  t597 = extract<31:24>(v5704)
  t598 = extract<23:16>(v5704)
  t599 = extract<15:8>(v5704)
  t600 = (v5666 - 0xa869620)
  t601 = (v5622 & 0x1fffffff)
  t602 = (v5580 + extract<31:0>(v5620))
  t603 = -(v5762)
  t604 = (v5771 & 0x1fffffff)
  t605 = (v5674 - v5666)
  t606 = extract<63:56>(v5825)
  t607 = extract<55:48>(v5825)
  t608 = extract<47:40>(v5825)
  t609 = extract<39:32>(v5825)
  t610 = extract<31:24>(v5825)
  t611 = extract<23:16>(v5825)
  t612 = extract<15:8>(v5825)
  t613 = extract<63:56>(v5855)
  t614 = extract<55:48>(v5855)
  t615 = extract<47:40>(v5855)
  t616 = extract<39:32>(v5855)
  t617 = extract<31:24>(v5855)
  t618 = extract<23:16>(v5855)
  t619 = extract<15:8>(v5855)
  t620 = extract<63:56>(v5868)
  t621 = extract<55:48>(v5868)
  t622 = extract<47:40>(v5868)
  t623 = extract<39:32>(v5868)
  t624 = extract<31:24>(v5868)
  t625 = extract<23:16>(v5868)
  t626 = extract<15:8>(v5868)
  t627 = (((((((v5597 == 1) ? 0x1 : 0x0) & ((v5744 == 1) ? 0x1 : 0x0)) | ((v5731 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5684)) - (((((~(v5798) & ~(v5802)) == 1) ? 0x1 : 0x0) | ((((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0) & ((v5785 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5704) & 0x3a))) + 0x1d)
  t628 = zext<?>(v5936)
  t629 = extract<63:56>(v5956)
  t630 = extract<55:48>(v5956)
  t631 = extract<47:40>(v5956)
  t632 = extract<39:32>(v5956)
  t633 = extract<31:24>(v5956)
  t634 = extract<23:16>(v5956)
  t635 = extract<15:8>(v5956)
  t636 = (extract<31:0>(v6292) & 0x83e215)
  t637 = (v6274 - v6267)
  t638 = (extract<31:0>(v6283) + zext<?>(v6309))
  t639 = (v6274 - v6324)
  t640 = (v6315 - (v6299 + zext<?>(v6333)))
  t641 = (v6339 + 0x141f10a)
  t642 = extract<63:56>(v6417)
  t643 = extract<55:48>(v6417)
  t644 = extract<47:40>(v6417)
  t645 = extract<39:32>(v6417)
  t646 = extract<63:56>(v6439)
  t647 = extract<55:48>(v6439)
  t648 = extract<47:40>(v6439)
  t649 = extract<39:32>(v6439)
  t650 = extract<31:24>(v6439)
  t651 = extract<23:16>(v6439)
  t652 = extract<15:8>(v6439)
  t653 = extract<31:0>(v6226)
  t654 = (v6460 & 0xee325fa)
  t655 = (v6463 + v6463)
  t656 = -(v6471)
  t657 = extract<31:0>((v6226 + v6481))
  t658 = (v6489 + 0xee325fa)
  t659 = extract<31:0>((v6226 + v6458))
  t660 = (v6501 & 0x1fffffff)
  t661 = (v6492 & 0x1fffffff)
  t662 = (extract<31:0>(v5570) & 0xfe04ef8)
  t663 = (v6504 - 0xee325fa)
  t664 = (v6512 - v6504)
  t665 = (extract<31:0>(v6579) + extract<31:0>(v6543))
  t666 = extract<31:0>((v6582 + v6590))
  t667 = (v6592 & 0x1fffffff)
  t668 = (v6592 - v6520)
  t669 = (v6605 - extract<31:0>(v6560))
  t670 = (0x1fffffff & v6614)
  t671 = (v6597 - 0x17f0277c)
  t672 = (v6581 & 0x1fffffff)
  t673 = (v6623 - v6597)
  t674 = extract<63:56>(v6695)
  t675 = extract<55:48>(v6695)
  t676 = extract<47:40>(v6695)
  t677 = extract<39:32>(v6695)
  t678 = extract<31:24>(v6695)
  t679 = extract<23:16>(v6695)
  t680 = extract<15:8>(v6695)
  t681 = extract<63:56>(v6216)
  t682 = extract<55:48>(v6216)
  t683 = extract<47:40>(v6216)
  t684 = extract<39:32>(v6216)
  t685 = extract<31:24>(v6216)
  t686 = extract<23:16>(v6216)
  t687 = extract<15:8>(v6216)
  t688 = (v6520 | extract<31:0>(v6560))
  t689 = -(v6723)
  t690 = (v6731 & 0x1fffffff)
  t691 = (((((((v6537 == 1) ? 0x1 : 0x0) & ((v6669 == 1) ? 0x1 : 0x0)) | ((v6656 == 1) ? 0x1 : 0x0)) + v5699) - ((((((~(v6554) & ~(v6558)) == 1) ? 0x1 : 0x0) & ((v6745 == 1) ? 0x1 : 0x0)) | (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6645) & 0x1f))) + 0x2f)
  t692 = zext<?>(v6804)
  t693 = extract<63:56>(v6953)
  t694 = extract<55:48>(v6953)
  t695 = extract<47:40>(v6953)
  t696 = extract<39:32>(v6953)
  t697 = extract<31:24>(v6953)
  t698 = extract<23:16>(v6953)
  t699 = extract<15:8>(v6953)
  t700 = (extract<31:0>(v7072) + zext<?>(v7081))
  t701 = extract<63:56>(v6890)
  t702 = extract<55:48>(v6890)
  t703 = extract<47:40>(v6890)
  t704 = extract<39:32>(v6890)
  t705 = extract<31:24>(v6890)
  t706 = extract<23:16>(v6890)
  t707 = extract<15:8>(v6890)
  t708 = extract<63:56>(v7160)
  t709 = extract<55:48>(v7160)
  t710 = extract<47:40>(v7160)
  t711 = extract<39:32>(v7160)
  t712 = extract<31:24>(v7160)
  t713 = extract<23:16>(v7160)
  t714 = extract<15:8>(v7160)
  t715 = extract<63:56>(v7223)
  t716 = extract<55:48>(v7223)
  t717 = extract<47:40>(v7223)
  t718 = extract<39:32>(v7223)
  t719 = extract<31:24>(v7223)
  t720 = extract<23:16>(v7223)
  t721 = extract<15:8>(v7223)
  t722 = extract<63:56>(v7242)
  t723 = extract<55:48>(v7242)
  t724 = extract<47:40>(v7242)
  t725 = extract<39:32>(v7242)
  t726 = extract<31:24>(v7242)
  t727 = extract<23:16>(v7242)
  t728 = extract<15:8>(v7242)
  t729 = extract<63:56>(v7378)
  t730 = extract<55:48>(v7378)
  t731 = extract<47:40>(v7378)
  t732 = extract<39:32>(v7378)
  t733 = extract<31:24>(v7378)
  t734 = extract<23:16>(v7378)
  t735 = extract<15:8>(v7378)
  t736 = extract<63:56>(v7507)
  t737 = extract<55:48>(v7507)
  t738 = extract<47:40>(v7507)
  t739 = extract<39:32>(v7507)
  t740 = extract<31:24>(v7507)
  t741 = extract<23:16>(v7507)
  t742 = extract<15:8>(v7507)
  t743 = extract<63:56>(v7722)
  t744 = extract<55:48>(v7722)
  t745 = extract<47:40>(v7722)
  t746 = extract<39:32>(v7722)
  t747 = extract<31:24>(v7722)
  t748 = extract<23:16>(v7722)
  t749 = extract<15:8>(v7722)
  t750 = extract<63:56>(v8010)
  t751 = extract<55:48>(v8010)
  t752 = extract<47:40>(v8010)
  t753 = extract<39:32>(v8010)
  t754 = extract<31:24>(v8010)
  t755 = extract<23:16>(v8010)
  t756 = extract<15:8>(v8010)
  t757 = extract<63:56>(v8018)
  t758 = extract<55:48>(v8018)
  t759 = extract<47:40>(v8018)
  t760 = extract<39:32>(v8018)
  t761 = extract<31:24>(v8018)
  t762 = extract<23:16>(v8018)
  t763 = extract<15:8>(v8018)
  t764 = extract<63:56>(v8050)
  t765 = extract<55:48>(v8050)
  t766 = extract<47:40>(v8050)
  t767 = extract<39:32>(v8050)
  t768 = extract<31:24>(v8050)
  t769 = extract<23:16>(v8050)
  t770 = extract<15:8>(v8050)
  t771 = extract<63:56>(v8048)
  t772 = extract<55:48>(v8048)
  t773 = extract<47:40>(v8048)
  t774 = extract<39:32>(v8048)
  t775 = extract<31:24>(v8048)
  t776 = extract<23:16>(v8048)
  t777 = extract<15:8>(v8048)
  t778 = extract<63:56>(v8054)
  t779 = extract<55:48>(v8054)
  t780 = extract<47:40>(v8054)
  t781 = extract<39:32>(v8054)
  t782 = extract<31:24>(v8054)
  t783 = extract<23:16>(v8054)
  t784 = extract<15:8>(v8054)
  t785 = extract<7:0>(v8228)
  t786 = (0x2 * extract<7:0>(v8228))
  t787 = (0x3 * extract<7:0>(v8228))
  t788 = (0x4 * extract<7:0>(v8228))
  t789 = (0x5 * extract<7:0>(v8228))
  t790 = (0x6 * extract<7:0>(v8228))
  t791 = (0x7 * extract<7:0>(v8228))
  t792 = (0x8 * extract<7:0>(v8228))
  t793 = (0x9 * extract<7:0>(v8228))
  t794 = (0xa * extract<7:0>(v8228))
  t795 = (0xb * extract<7:0>(v8228))
  t796 = (0xc * extract<7:0>(v8228))
  t797 = (0xd * extract<7:0>(v8228))
  t798 = (0xe * extract<7:0>(v8228))
  t799 = (0xf * extract<7:0>(v8228))
  t800 = (0x10 * extract<7:0>(v8228))
  t801 = (0x11 * extract<7:0>(v8228))
  t802 = (0x12 * extract<7:0>(v8228))
  t803 = (0x13 * extract<7:0>(v8228))
  t804 = (0x14 * extract<7:0>(v8228))
  t805 = (0x15 * extract<7:0>(v8228))
  t806 = (0x16 * extract<7:0>(v8228))
  t807 = (0x17 * extract<7:0>(v8228))
  t808 = (0x18 * extract<7:0>(v8228))
  t809 = (0x19 * extract<7:0>(v8228))
  t810 = (0x1a * extract<7:0>(v8228))
  t811 = (0x1b * extract<7:0>(v8228))
  t812 = (0x1c * extract<7:0>(v8228))
  t813 = (0x1d * extract<7:0>(v8228))
  t814 = (0x1e * extract<7:0>(v8228))
  t815 = (0x1f * extract<7:0>(v8228))
  t816 = (0x20 * extract<7:0>(v8228))
  t817 = (0x21 * extract<7:0>(v8228))
  t818 = (0x22 * extract<7:0>(v8228))
  t819 = (0x23 * extract<7:0>(v8228))
  t820 = (0x24 * extract<7:0>(v8228))
  t821 = (0x25 * extract<7:0>(v8228))
  t822 = (0x26 * extract<7:0>(v8228))
  t823 = (0x27 * extract<7:0>(v8228))
  t824 = (0x28 * extract<7:0>(v8228))
  t825 = (0x29 * extract<7:0>(v8228))
  t826 = (0x2a * extract<7:0>(v8228))
  t827 = (0x2b * extract<7:0>(v8228))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14107a968: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140cb6f4c: mov rbp, rsp
    rbp = v2770;

    // 0x140cb6f56: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140cb6f65: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140cb6f74: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140cb6fa3: mov r8, rdx
    r8 = v2849;

    // 0x140cb6fa6: mov ecx, ecx
    rcx = t1;

    // 0x140cb6fb2: mov rdx, rcx
    rdx = v2860;

    // 0x140cb6fb5: mov r11, rcx
    r11 = v2860;

    // 0x140cb6fb8: xor rdx, rax
    rdx = t2;

    // 0x140cb6fbb: imul rdx, rax
    rdx = t3;

    // 0x140cb6fbf: mov rcx, rdx
    rcx = v2875;

    // 0x140cb6fc2: shr rcx, 0x3c
    rcx = t4;

    // 0x140cb6fc6: mov rsi, rdx
    rsi = v2875;

    // 0x140cb6fc9: shr rsi, 0x20
    rsi = t5;

    // 0x140cb6fcd: shr rsi, cl
    rsi = t6;

    // 0x140cb6fd0: xor rsi, rdx
    rsi = t7;

    // 0x140cb6fd3: mov rbx, rsi
    rbx = v2904;

    // 0x140cb6fe0: mov rsi, r11
    rsi = v2866;

    // 0x140cb6fe3: mov r14, r11
    r14 = v2866;

    // 0x140cb6fe6: xor rsi, rdx
    rsi = t8;

    // 0x140cb6fe9: imul rsi, rdx
    rsi = t9;

    // 0x140cb6fed: mov rcx, rsi
    rcx = v2926;

    // 0x140cb6ff0: shr rcx, 0x3c
    rcx = t10;

    // 0x140cb6ff4: mov r11, rsi
    r11 = v2926;

    // 0x140cb6ff7: shr r11, 0x20
    r11 = t11;

    // 0x140cb6ffb: shr r11, cl
    r11 = t12;

    // 0x140cb6ffe: imul rbx, rax
    rbx = t13;

    // 0x140cb7002: xor r11, rsi
    r11 = t14;

    // 0x140cb7005: imul r11, rdx
    r11 = t15;

    // 0x140cb7009: xor r11, rbx
    r11 = t16;

    // 0x140cb7018: xor rdx, r11
    rdx = t17;

    // 0x140cb701b: setne al
    rax = t18;

    // 0x140cb702f: mov rsi, r14
    rsi = v2917;

    // 0x140cb7036: xor rsi, rax
    rsi = t19;

    // 0x140cb7039: imul rsi, rax
    rsi = t20;

    // 0x140cb703d: mov rcx, rsi
    rcx = v3028;

    // 0x140cb7040: shr rcx, 0x3c
    rcx = t21;

    // 0x140cb7044: mov r11, rsi
    r11 = v3028;

    // 0x140cb7047: shr r11, 0x20
    r11 = t22;

    // 0x140cb704b: shr r11, cl
    r11 = t23;

    // 0x140cb704e: xor r11, rsi
    r11 = t24;

    // 0x140cb7051: imul r11, rax
    r11 = t25;

    // 0x140cb7055: xor r11, rbx
    r11 = t26;

    // 0x140cb7068: xor rcx, r11
    rcx = t27;

    // 0x140cb706b: setne al
    rax = t28;

    // 0x140cb7077: or rcx, rdx
    rcx = t29;

    // 0x140cb707a: sete al
    rax = t30;

    // 0x140cb7087: mov rsi, r14
    rsi = v2917;

    // 0x140cb708a: xor rsi, rdx
    rsi = t31;

    // 0x140cb708d: imul rsi, rdx
    rsi = t32;

    // 0x140cb7091: mov rcx, rsi
    rcx = v3142;

    // 0x140cb7094: shr rcx, 0x3c
    rcx = t33;

    // 0x140cb7098: mov r11, rsi
    r11 = v3142;

    // 0x140cb709b: shr r11, 0x20
    r11 = t34;

    // 0x140cb709f: shr r11, cl
    r11 = t35;

    // 0x140cb70a2: xor r11, rsi
    r11 = t36;

    // 0x140cb70a5: imul r11, rdx
    r11 = t37;

    // 0x140cb70a9: xor r11, rbx
    r11 = t38;

    // 0x140cb70bb: setne dl
    rdx = t39;

    // 0x140cb70ca: sete cl
    rcx = t40;

    // 0x140cb70cd: and ecx, eax
    rcx = t41;

    // 0x140cb70d3: imul r8, rcx
    r8 = t42;

    // 0x140cb7108: sub rax, r8
    rax = t43;

    // 0x140cb710b: imul rax, rcx
    rax = v3300;

    // 0x140cb710f: mov r11, rcx
    r11 = v3288;

    // 0x140cb7128: mov rsi, rcx
    rsi = v3342;

    // 0x140cb7141: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140cb7153: mov r14, rax
    r14 = v3376;

    // 0x140cb7156: mov rdi, rax
    rdi = v3376;

    // 0x140cb7159: xor r14, rdx
    r14 = v3378;

    // 0x140cb7160: mov rcx, r14
    rcx = v3391;

    // 0x140cb7167: mov rax, r14
    rax = v3391;

    // 0x140cb717b: mov r8, r12
    r8 = v2673;

    // 0x140cb717e: mov r12, rdi
    r12 = v3382;

    // 0x140cb7181: xor r12, r15
    r12 = v3420;

    // 0x140cb7188: mov rcx, r12
    rcx = v3433;

    // 0x140cb718f: mov rbx, r12
    rbx = v3433;

    // 0x140cb71c8: mov r14, rdi
    r14 = v3382;

    // 0x140cb71cb: xor r14, rax
    r14 = v3500;

    // 0x140cb71d2: mov rcx, r14
    rcx = v3522;

    // 0x140cb71d9: mov r15, r14
    r15 = v3522;

    // 0x140cb721f: mov r14, rdi
    r14 = v3382;

    // 0x140cb7222: xor r14, rdx
    r14 = v3629;

    // 0x140cb7229: mov rcx, r14
    rcx = v3640;

    // 0x140cb7230: mov r15, r14
    r15 = v3640;

    // 0x140cb7263: mov r11, rdx
    r11 = v3712;

    // 0x140cb7266: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x140cb7277: mov r15, rax
    r15 = v3721;

    // 0x140cb727a: mov rdx, rax
    rdx = v3721;

    // 0x140cb727d: xor r15, r14
    r15 = t44;

    // 0x140cb7280: imul r15, r14
    r15 = t45;

    // 0x140cb7284: mov rcx, r15
    rcx = v3736;

    // 0x140cb7287: shr rcx, 0x3c
    rcx = t46;

    // 0x140cb728b: mov rax, r15
    rax = v3736;

    // 0x140cb728e: shr rax, 0x20
    rax = t47;

    // 0x140cb7292: shr rax, cl
    rax = t48;

    // 0x140cb729f: mov r13, rdx
    r13 = v3727;

    // 0x140cb72a2: xor r13, r12
    r13 = t49;

    // 0x140cb72a5: imul r13, r12
    r13 = t50;

    // 0x140cb72a9: mov rcx, r13
    rcx = v3776;

    // 0x140cb72ac: shr rcx, 0x3c
    rcx = t51;

    // 0x140cb72b0: mov rdi, r13
    rdi = v3776;

    // 0x140cb72b3: shr rdi, 0x20
    rdi = t52;

    // 0x140cb72b7: shr rdi, cl
    rdi = t53;

    // 0x140cb72ba: xor rax, r15
    rax = t54;

    // 0x140cb72bd: imul rax, r14
    rax = t55;

    // 0x140cb72c1: xor rdi, r13
    rdi = t56;

    // 0x140cb72c4: imul rdi, r12
    rdi = t57;

    // 0x140cb72c8: xor rax, rdi
    rax = t58;

    // 0x140cb72d5: xor r15, rax
    r15 = t59;

    // 0x140cb72e9: mov r14, rdx
    r14 = v3727;

    // 0x140cb72ec: xor r14, rax
    r14 = t60;

    // 0x140cb72ef: imul r14, rax
    r14 = t61;

    // 0x140cb72f3: mov rcx, r14
    rcx = v3865;

    // 0x140cb72f6: shr rcx, 0x3c
    rcx = t62;

    // 0x140cb72fa: mov r12, r14
    r12 = v3865;

    // 0x140cb72fd: shr r12, 0x20
    r12 = t63;

    // 0x140cb7301: shr r12, cl
    r12 = t64;

    // 0x140cb7304: xor r12, r14
    r12 = t65;

    // 0x140cb7307: imul r12, rax
    r12 = t66;

    // 0x140cb730b: xor r12, rdi
    r12 = t67;

    // 0x140cb731c: xor rax, r12
    rax = t68;

    // 0x140cb7329: or rax, r15
    rax = t69;

    // 0x140cb732c: sete r15b
    r15 = t70;

    // 0x140cb733a: mov rax, rdx
    rax = v3727;

    // 0x140cb733d: xor rax, rcx
    rax = t71;

    // 0x140cb7340: imul rax, rcx
    rax = t72;

    // 0x140cb7344: mov rdx, rcx
    rdx = v3961;

    // 0x140cb7347: mov rcx, rax
    rcx = v3972;

    // 0x140cb734a: shr rcx, 0x3c
    rcx = t73;

    // 0x140cb734e: mov r12, rax
    r12 = v3972;

    // 0x140cb7351: shr r12, 0x20
    r12 = t74;

    // 0x140cb7355: shr r12, cl
    r12 = t75;

    // 0x140cb7358: xor r12, rax
    r12 = t76;

    // 0x140cb735b: and r15b, sil
    r15 = t77;

    // 0x140cb735e: imul r12, rdx
    r12 = t78;

    // 0x140cb7362: xor r12, rdi
    r12 = t79;

    // 0x140cb7374: sete sil
    rsi = t80;

    // 0x140cb7378: mov rdi, qword ptr [r8 + 0x88]
    rdi = v2058;

    // 0x140cb7389: mov rax, rdi
    rax = v4047;

    // 0x140cb738c: xor rax, r12
    rax = t81;

    // 0x140cb738f: imul rax, r12
    rax = t82;

    // 0x140cb7393: mov rcx, rax
    rcx = v4060;

    // 0x140cb7396: shr rcx, 0x3c
    rcx = t83;

    // 0x140cb739a: mov rbx, rax
    rbx = v4060;

    // 0x140cb739d: shr rbx, 0x20
    rbx = t84;

    // 0x140cb73a1: shr rbx, cl
    rbx = t85;

    // 0x140cb73a4: movzx ecx, r15b
    rcx = t86;

    // 0x140cb73a8: and esi, ecx
    rsi = t87;

    // 0x140cb73ae: xor rbx, rax
    rbx = t88;

    // 0x140cb73b1: imul rbx, r12
    rbx = t89;

    // 0x140cb73bf: mov r15, rdi
    r15 = v4047;

    // 0x140cb73c2: xor r15, rax
    r15 = t90;

    // 0x140cb73c5: imul r15, rax
    r15 = t91;

    // 0x140cb73c9: mov rcx, r15
    rcx = v4134;

    // 0x140cb73cc: shr rcx, 0x3c
    rcx = t92;

    // 0x140cb73d0: mov r12, r15
    r12 = v4134;

    // 0x140cb73d3: shr r12, 0x20
    r12 = t93;

    // 0x140cb73d7: shr r12, cl
    r12 = t94;

    // 0x140cb73da: xor r12, r15
    r12 = t95;

    // 0x140cb73dd: imul r12, rax
    r12 = t96;

    // 0x140cb73e1: xor r12, rbx
    r12 = t97;

    // 0x140cb73ee: xor r15, r12
    r15 = t98;

    // 0x140cb73fb: mov r13, rdi
    r13 = v4047;

    // 0x140cb7405: xor r13, rax
    r13 = t99;

    // 0x140cb7408: imul r13, rax
    r13 = t100;

    // 0x140cb740c: mov rcx, r13
    rcx = v4212;

    // 0x140cb740f: shr rcx, 0x3c
    rcx = t101;

    // 0x140cb7413: mov r12, r13
    r12 = v4212;

    // 0x140cb7416: shr r12, 0x20
    r12 = t102;

    // 0x140cb741a: shr r12, cl
    r12 = t103;

    // 0x140cb741d: xor r12, r13
    r12 = t104;

    // 0x140cb7420: imul r12, rax
    r12 = t105;

    // 0x140cb7424: xor r12, rbx
    r12 = t106;

    // 0x140cb7431: mov rax, rdi
    rax = v4047;

    // 0x140cb7434: xor rax, rdx
    rax = t107;

    // 0x140cb7437: imul rax, rdx
    rax = t108;

    // 0x140cb743b: mov rcx, rax
    rcx = v4270;

    // 0x140cb743e: shr rcx, 0x3c
    rcx = t109;

    // 0x140cb7442: mov r13, rax
    r13 = v4270;

    // 0x140cb7445: shr r13, 0x20
    r13 = t110;

    // 0x140cb7449: shr r13, cl
    r13 = t111;

    // 0x140cb7456: xor rcx, r12
    rcx = t112;

    // 0x140cb7459: or rcx, r15
    rcx = t113;

    // 0x140cb745c: xor r13, rax
    r13 = t114;

    // 0x140cb745f: imul r13, rdx
    r13 = t115;

    // 0x140cb7463: xor r13, rbx
    r13 = t116;

    // 0x140cb7470: xor rax, r13
    rax = t117;

    // 0x140cb7473: mov r15, qword ptr [rbp - 0x70]
    r15 = v3363;

    // 0x140cb747d: or rax, rcx
    rax = t118;

    // 0x140cb7485: sete al
    rax = t119;

    // 0x140cb7496: mov rdx, rax
    rdx = v4364;

    // 0x140cb7499: or rdx, rcx
    rdx = v4382;

    // 0x140cb74ab: mov rcx, rax
    rcx = v4415;

    // 0x140cb74ae: mov r12, qword ptr [rbp - 0x90]
    r12 = v3602;

    // 0x140cb74b5: or rcx, r12
    rcx = v4428;

    // 0x140cb74bf: mov rax, rcx
    rax = v4432;

    // 0x140cb74c2: mov r13, r11
    r13 = v3719;

    // 0x140cb74cc: or rax, r11
    rax = v4450;

    // 0x140cb74cf: or rax, rdx
    rax = v4465;

    // 0x140cb74d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3224;

    // 0x140cb74d6: or rsi, rdx
    rsi = t120;

    // 0x140cb74d9: or rsi, rax
    rsi = t121;

    // 0x140cb74e6: imul rax, rsi
    rax = t122;

    // 0x140cb74f4: add rcx, rax
    rcx = t123;

    // 0x140cb74f7: mov r14, rcx
    r14 = v4503;

    // 0x140cb7531: mov r11, r8
    r11 = v3422;

    // 0x140cb7534: imul r14, qword ptr [r8 + 0x120]
    r14 = t124;

    // 0x140cb7543: imul rsi, rdx
    rsi = t125;

    // 0x140cb7547: sub r10, rsi
    r10 = t126;

    // 0x140cb754a: add rcx, r10
    rcx = t127;

    // 0x140cb754d: mov rdi, r10
    rdi = v4580;

    // 0x140cb7550: mov r10, qword ptr [rbp - 0x50]
    r10 = v3312;

    // 0x140cb7554: imul rcx, r10
    rcx = v4588;

    // 0x140cb757e: add rax, rdi
    rax = t128;

    // 0x140cb7581: sub rax, rcx
    rax = t129;

    // 0x140cb758e: add r14, rax
    r14 = t130;

    // 0x140cb7591: mov r8, qword ptr [rbp - 0x48]
    r8 = v3344;

    // 0x140cb7595: imul r14, r8
    r14 = v4661;

    // 0x140cb75bf: add rax, rdi
    rax = t131;

    // 0x140cb75c2: sub rax, rcx
    rax = t132;

    // 0x140cb75c5: sub rax, r14
    rax = t133;

    // 0x140cb75d2: add rdi, rax
    rdi = t134;

    // 0x140cb75dc: add rsi, rax
    rsi = t135;

    // 0x140cb75df: add rsi, rcx
    rsi = t136;

    // 0x140cb75e2: add rsi, r14
    rsi = t137;

    // 0x140cb75f6: mov r14, r9
    r14 = v2818;

    // 0x140cb7619: imul rcx, r10
    rcx = v4815;

    // 0x140cb763d: imul rdx, r8
    rdx = v4854;

    // 0x140cb7674: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x140cb7692: mov rdi, rax
    rdi = v4962;

    // 0x140cb769f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2917;

    // 0x140cb76a3: xor rdx, rax
    rdx = t138;

    // 0x140cb76a6: imul rdx, rax
    rdx = t139;

    // 0x140cb76aa: mov rcx, rdx
    rcx = v4983;

    // 0x140cb76ad: shr rcx, 0x3c
    rcx = t140;

    // 0x140cb76b1: mov rsi, rdx
    rsi = v4983;

    // 0x140cb76b4: shr rsi, 0x20
    rsi = t141;

    // 0x140cb76b8: shr rsi, cl
    rsi = t142;

    // 0x140cb76bb: add rdi, r10
    rdi = v4970;

    // 0x140cb76c2: xor rsi, rdx
    rsi = t143;

    // 0x140cb76c5: imul rsi, rax
    rsi = t144;

    // 0x140cb76c9: xor rsi, qword ptr [rbp - 0x60]
    rsi = t145;

    // 0x140cb76d7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3382;

    // 0x140cb76de: xor rdx, rax
    rdx = v5049;

    // 0x140cb76e5: mov rcx, rdx
    rcx = v5060;

    // 0x140cb76ec: mov r9, rdx
    r9 = v5060;

    // 0x140cb7700: add rcx, rsi
    rcx = t146;

    // 0x140cb770e: imul rcx, qword ptr [rbp - 0x28]
    rcx = t147;

    // 0x140cb771d: sub rax, rcx
    rax = t148;

    // 0x140cb7720: imul rax, r12
    rax = v5123;

    // 0x140cb7724: add rax, rcx
    rax = t149;

    // 0x140cb7727: sub r9, rax
    r9 = t150;

    // 0x140cb7734: add rsi, r9
    rsi = t151;

    // 0x140cb773b: add rsi, rax
    rsi = v5135;

    // 0x140cb7748: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3727;

    // 0x140cb774f: xor rdx, rax
    rdx = t152;

    // 0x140cb7752: imul rdx, rax
    rdx = t153;

    // 0x140cb7756: mov rcx, rdx
    rcx = v5184;

    // 0x140cb7759: shr rcx, 0x3c
    rcx = t154;

    // 0x140cb775d: mov r9, rdx
    r9 = v5184;

    // 0x140cb7760: shr r9, 0x20
    r9 = t155;

    // 0x140cb7764: shr r9, cl
    r9 = t156;

    // 0x140cb7767: xor r9, rdx
    r9 = t157;

    // 0x140cb776a: imul r9, rax
    r9 = t158;

    // 0x140cb776e: xor r9, qword ptr [rbp - 0x40]
    r9 = t159;

    // 0x140cb777c: sub rdx, rsi
    rdx = t160;

    // 0x140cb777f: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5233;

    // 0x140cb7784: sub r9, rsi
    r9 = t161;

    // 0x140cb7787: sub r9, rdx
    r9 = t162;

    // 0x140cb7794: add rdi, r9
    rdi = t163;

    // 0x140cb7797: mov r8, qword ptr [rbp - 0x98]
    r8 = v4047;

    // 0x140cb779e: mov rax, r8
    rax = v5271;

    // 0x140cb77ab: xor rax, r10
    rax = t164;

    // 0x140cb77ae: imul rax, r10
    rax = t165;

    // 0x140cb77b2: mov rcx, rax
    rcx = v5284;

    // 0x140cb77b5: shr rcx, 0x3c
    rcx = t166;

    // 0x140cb77b9: mov r9, rax
    r9 = v5284;

    // 0x140cb77bc: shr r9, 0x20
    r9 = t167;

    // 0x140cb77c0: shr r9, cl
    r9 = t168;

    // 0x140cb77c3: xor r9, rax
    r9 = t169;

    // 0x140cb77c6: imul r9, r10
    r9 = t170;

    // 0x140cb77ca: xor r9, rbx
    r9 = t171;

    // 0x140cb77cd: imul rdi, qword ptr [rbp - 0x80]
    rdi = t172;

    // 0x140cb77d2: lea rax, [rdx + rdi]
    rax = t173;

    // 0x140cb77d6: add rax, rsi
    rax = t174;

    // 0x140cb77d9: sub r9, rsi
    r9 = t175;

    // 0x140cb77dc: sub r9, rdx
    r9 = t176;

    // 0x140cb77df: sub r9, rdi
    r9 = t177;

    // 0x140cb77ec: sub rcx, rax
    rcx = t178;

    // 0x140cb77f4: sub r9, rcx
    r9 = v5361;

    // 0x140cb7801: add rdx, r9
    rdx = t179;

    // 0x140cb7804: mov r10, r11
    r10 = v4559;

    // 0x140cb7807: mov rsi, qword ptr [r11]
    rsi = v2710;

    // 0x140cb780e: add rax, rsi
    rax = t180;

    // 0x140cb7811: add rax, rcx
    rax = v5416;

    // 0x140cb781e: add rcx, rax
    rcx = t181;

    // 0x140cb7826: add rcx, rdx
    rcx = v5434;

    // 0x140cb7835: mov rsi, r8
    rsi = v5271;

    // 0x140cb7838: mov eax, esi
    rax = t182;

    // 0x140cb783a: and eax, 0x9478a2
    rax = t183;

    // 0x140cb783f: add eax, eax
    rax = t184;

    // 0x140cb7846: lea edx, [r8 + rcx]
    rdx = t185;

    // 0x140cb7850: and edx, r12d
    rdx = t186;

    // 0x140cb7853: neg eax
    rax = t187;

    // 0x140cb7855: lea ebx, [r8 + rax]
    rbx = t188;

    // 0x140cb7859: add ebx, 0x109478a2
    rbx = t189;

    // 0x140cb785f: and ebx, r12d
    rbx = t190;

    // 0x140cb7862: mov rax, r8
    rax = v5271;

    // 0x140cb7865: shr rax, 0x1d
    rax = t191;

    // 0x140cb7869: mov rdi, rax
    rdi = v5546;

    // 0x140cb7873: mov r15, r8
    r15 = v5271;

    // 0x140cb7876: mov r14, r8
    r14 = v5271;

    // 0x140cb7879: shr r15, 0x1c
    r15 = t192;

    // 0x140cb787d: mov eax, r15d
    rax = t193;

    // 0x140cb7880: and eax, 0x150d2c41
    rax = t194;

    // 0x140cb7889: setb sil
    rsi = t195;

    // 0x140cb7892: seta r11b
    r11 = t196;

    // 0x140cb7896: lea r9d, [rsi + rdi]
    r9 = t197;

    // 0x140cb78a0: lea edx, [r9 + r8]
    rdx = t198;

    // 0x140cb78a4: mov ecx, edx
    rcx = t198;

    // 0x140cb78a6: sub edx, eax
    rdx = t199;

    // 0x140cb78a8: sub edx, r11d
    rdx = t200;

    // 0x140cb78ab: mov edi, edx
    rdi = t200;

    // 0x140cb78ad: shl rdx, 0x1d
    rdx = t201;

    // 0x140cb78b1: or rbx, rdx
    rbx = t202;

    // 0x140cb78b4: and ecx, r12d
    rcx = t203;

    // 0x140cb78b7: and edi, r12d
    rdi = t204;

    // 0x140cb78ba: mov r13, r14
    r13 = v5568;

    // 0x140cb78bd: shr r14, 0x3a
    r14 = t205;

    // 0x140cb78c8: mov rdx, r13
    rdx = v5682;

    // 0x140cb78cb: shr rdx, 0x39
    rdx = t206;

    // 0x140cb78d6: and dl, 0x3a
    rdx = t207;

    // 0x140cb78dc: setb r8b
    r8 = t208;

    // 0x140cb78e7: sete r9b
    r9 = t209;

    // 0x140cb78eb: and sil, r9b
    rsi = t210;

    // 0x140cb78ee: or sil, r8b
    rsi = t211;

    // 0x140cb78f1: add eax, r11d
    rax = t212;

    // 0x140cb78f4: neg eax
    rax = t213;

    // 0x140cb78fb: sete al
    rax = t214;

    // 0x140cb78fe: and r11b, al
    r11 = t215;

    // 0x140cb790a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3242;

    // 0x140cb790e: lea rdi, [rcx + rax]
    rdi = t216;

    // 0x140cb7912: mov rcx, r10
    rcx = v5401;

    // 0x140cb791c: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x140cb7920: mov r8, qword ptr [r10 + 0x30]
    r8 = v2050;

    // 0x140cb7933: mov r10, qword ptr [r10 + 0x50]
    r10 = v2054;

    // 0x140cb7937: mov r9, qword ptr [rcx + 0xf8]
    r9 = v2053;

    // 0x140cb793e: mov r13, qword ptr [rcx + 0x100]
    r13 = v2055;

    // 0x140cb794c: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x140cb7957: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3308;

    // 0x140cb7965: seta dil
    rdi = t217;

    // 0x140cb7969: or dil, r11b
    rdi = t218;

    // 0x140cb796c: or dil, dl
    rdi = t219;

    // 0x140cb796f: add sil, r14b
    rsi = t220;

    // 0x140cb7972: sub sil, dil
    rsi = t221;

    // 0x140cb7975: add sil, 0x1d
    rsi = t222;

    // 0x140cb7979: movzx edx, sil
    rdx = t223;

    // 0x140cb797d: shl rdx, 0x3a
    rdx = t224;

    // 0x140cb798b: and rbx, rcx
    rbx = t225;

    // 0x140cb798e: or rbx, rdx
    rbx = t226;

    // 0x140cb79aa: sub rbx, rax
    rbx = t227;

    // 0x140cb79ad: imul rbx, qword ptr [rbp - 0x28]
    rbx = t228;

    // 0x140cb79b2: add rax, rbx
    rax = t229;

    // 0x140cb79b5: sub r9, rax
    r9 = t230;

    // 0x140cb79b8: imul r9, qword ptr [rbp - 0x90]
    r9 = v6014;

    // 0x140cb79c0: add rbx, r9
    rbx = t231;

    // 0x140cb79c3: neg rbx
    rbx = t232;

    // 0x140cb79c6: mov rdi, rbx
    rdi = v6034;

    // 0x140cb79d1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2792;

    // 0x140cb79d8: sub r8, rax
    r8 = t233;

    // 0x140cb79db: add r8, rcx
    r8 = t234;

    // 0x140cb79de: sub r8, r9
    r8 = t235;

    // 0x140cb79e1: sub r8, rdi
    r8 = v6066;

    // 0x140cb79ee: add r8, rcx
    r8 = t236;

    // 0x140cb79f1: imul r8, qword ptr [rbp - 0x78]
    r8 = v6084;

    // 0x140cb79f6: sub r13, rax
    r13 = t237;

    // 0x140cb79f9: sub r13, r9
    r13 = t238;

    // 0x140cb79fc: sub r13, rdi
    r13 = v6104;

    // 0x140cb79ff: add rdi, r8
    rdi = v6092;

    // 0x140cb7a02: sub r13, r8
    r13 = t239;

    // 0x140cb7a05: add r9, rax
    r9 = t240;

    // 0x140cb7a08: sub rbx, rdi
    rbx = t241;

    // 0x140cb7a0b: add r9, rdi
    r9 = t242;

    // 0x140cb7a0e: mov rax, rbx
    rax = v6144;

    // 0x140cb7a11: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4094;

    // 0x140cb7a15: imul rax, rcx
    rax = t243;

    // 0x140cb7a19: sub r13, rax
    r13 = t244;

    // 0x140cb7a1c: sub rbx, rax
    rbx = t245;

    // 0x140cb7a1f: add r9, rax
    r9 = t246;

    // 0x140cb7a27: sub rbx, r13
    rbx = v6176;

    // 0x140cb7a2a: add r9, r13
    r9 = v6184;

    // 0x140cb7a32: add r9, rbx
    r9 = v6204;

    // 0x140cb7a3f: mov r11, qword ptr [rbp - 0x98]
    r11 = v4047;

    // 0x140cb7a46: and rdx, r11
    rdx = t247;

    // 0x140cb7a49: add rdx, rdx
    rdx = t248;

    // 0x140cb7a56: add rax, r11
    rax = t249;

    // 0x140cb7a59: mov rdi, rax
    rdi = v6245;

    // 0x140cb7a5c: sub rax, rdx
    rax = t250;

    // 0x140cb7a69: mov rdx, r11
    rdx = v6226;

    // 0x140cb7a6c: and rdx, rsi
    rdx = t251;

    // 0x140cb7a6f: and rdi, rsi
    rdi = t252;

    // 0x140cb7a72: mov r14, r11
    r14 = v6226;

    // 0x140cb7a75: shr r14, 0x27
    r14 = t253;

    // 0x140cb7a79: mov r8, r11
    r8 = v6226;

    // 0x140cb7a7c: shr r8, 0x26
    r8 = t254;

    // 0x140cb7a80: and r8d, 0x83e215
    r8 = t255;

    // 0x140cb7a8a: adc r14d, 0
    r14 = t256;

    // 0x140cb7a8e: and rax, rsi
    rax = t257;

    // 0x140cb7a94: sbb r14d, r8d
    r14 = t258;

    // 0x140cb7a97: add r14d, 0x141f10a
    r14 = t259;

    // 0x140cb7a9e: shl r14, 0x27
    r14 = t260;

    // 0x140cb7aa2: or r14, rax
    r14 = t261;

    // 0x140cb7aa5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5825;

    // 0x140cb7aa9: sub rdx, r14
    rdx = t262;

    // 0x140cb7ab7: mov rax, qword ptr [rbp - 0x88]
    rax = v4621;

    // 0x140cb7abe: or rax, rbx
    rax = v6394;

    // 0x140cb7ac1: or rax, rcx
    rax = v6162;

    // 0x140cb7ac4: or rax, qword ptr [rbp - 0xb0]
    rax = v6410;

    // 0x140cb7ad2: imul rdx, rax
    rdx = t263;

    // 0x140cb7ad6: add rdx, r14
    rdx = t264;

    // 0x140cb7ae2: mov edx, r11d
    rdx = t265;

    // 0x140cb7ae5: and edx, eax
    rdx = t266;

    // 0x140cb7ae7: add edx, edx
    rdx = t267;

    // 0x140cb7ae9: neg edx
    rdx = t268;

    // 0x140cb7aeb: lea r8d, [r11 + rdx]
    r8 = t269;

    // 0x140cb7aef: add r8d, 0xee325fa
    r8 = t270;

    // 0x140cb7af6: lea edx, [r11 + rax]
    rdx = t271;

    // 0x140cb7afa: and edx, r12d
    rdx = t272;

    // 0x140cb7afd: and r8d, r12d
    r8 = t273;

    // 0x140cb7b00: and r15d, 0xfe04ef8
    r15 = t274;

    // 0x140cb7b0c: setb r13b
    r13 = t275;

    // 0x140cb7b15: seta cl
    rcx = t276;

    // 0x140cb7b18: mov rax, qword ptr [rbp - 0x110]
    rax = v4766;

    // 0x140cb7b1f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4912;

    // 0x140cb7b23: mov r11, qword ptr [rbp - 0x48]
    r11 = v5012;

    // 0x140cb7b2b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5546;

    // 0x140cb7b32: add edi, r13d
    rdi = t277;

    // 0x140cb7b3b: lea eax, [rdi + r11]
    rax = t278;

    // 0x140cb7b3f: mov edx, eax
    rdx = t278;

    // 0x140cb7b41: and edx, r12d
    rdx = t279;

    // 0x140cb7b44: sub eax, r15d
    rax = t280;

    // 0x140cb7b47: sub eax, ecx
    rax = t281;

    // 0x140cb7b49: and r12d, eax
    r12 = t282;

    // 0x140cb7b4c: shl rax, 0x1d
    rax = t283;

    // 0x140cb7b50: or r8, rax
    r8 = t284;

    // 0x140cb7b53: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5704;

    // 0x140cb7b5a: and sil, 0x1f
    rsi = t285;

    // 0x140cb7b61: setb al
    rax = t286;

    // 0x140cb7b6a: sete r11b
    r11 = t287;

    // 0x140cb7b6e: and r13b, r11b
    r13 = t288;

    // 0x140cb7b71: or r13b, al
    r13 = t289;

    // 0x140cb7b77: mov rax, qword ptr [rbp - 0x18]
    rax = v5446;

    // 0x140cb7b7b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5401;

    // 0x140cb7b89: seta al
    rax = t290;

    // 0x140cb7b8c: or r15d, ecx
    r15 = t291;

    // 0x140cb7b8f: neg r15d
    r15 = t292;

    // 0x140cb7b99: sete dl
    rdx = t293;

    // 0x140cb7b9c: and cl, dl
    rcx = t294;

    // 0x140cb7b9e: or cl, al
    rcx = t295;

    // 0x140cb7ba0: add cl, sil
    rcx = t296;

    // 0x140cb7ba3: add r13b, byte ptr [rbp - 0xe0]
    r13 = t297;

    // 0x140cb7baa: sub r13b, cl
    r13 = t298;

    // 0x140cb7bb7: and r8, rax
    r8 = t299;

    // 0x140cb7bba: add r13b, 0x2f
    r13 = t300;

    // 0x140cb7bbe: movzx eax, r13b
    rax = t301;

    // 0x140cb7bc2: shl rax, 0x3a
    rax = t302;

    // 0x140cb7bc6: or r8, rax
    r8 = t303;

    // 0x140cb7bc9: mov rax, qword ptr [rbp - 0x118]
    rax = v4692;

    // 0x140cb7bd0: or rax, rbx
    rax = v6822;

    // 0x140cb7bd3: or rax, qword ptr [rbp - 0x20]
    rax = v6824;

    // 0x140cb7bd7: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5838;

    // 0x140cb7bde: mov rcx, r15
    rcx = v6838;

    // 0x140cb7be1: sub rcx, r8
    rcx = t304;

    // 0x140cb7be4: imul rcx, rax
    rcx = v6842;

    // 0x140cb7be8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3382;

    // 0x140cb7bef: mov rax, r11
    rax = v6854;

    // 0x140cb7bfa: mov rdx, r10
    rdx = v5851;

    // 0x140cb7bfd: shr r10, 0x22
    r10 = t305;

    // 0x140cb7c05: add r10, rax
    r10 = v6865;

    // 0x140cb7c08: add rcx, r8
    rcx = t306;

    // 0x140cb7c15: and rdx, rax
    rdx = t307;

    // 0x140cb7c1b: mov r13, r11
    r13 = v6854;

    // 0x140cb7c21: mov rbx, r10
    rbx = v6882;

    // 0x140cb7c2c: add rbx, rax
    rbx = v6916;

    // 0x140cb7c32: mov rax, qword ptr [rbp - 0x10]
    rax = v6439;

    // 0x140cb7c36: mov r11, rdi
    r11 = v6697;

    // 0x140cb7c3d: mov rdi, rbx
    rdi = v6937;

    // 0x140cb7c40: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3727;

    // 0x140cb7c4a: add rdi, rdi
    rdi = v6972;

    // 0x140cb7c4d: lea rax, [rbx + r12]
    rax = v6970;

    // 0x140cb7c51: mov rdx, rax
    rdx = v6987;

    // 0x140cb7c54: sub rax, rdi
    rax = v6987;

    // 0x140cb7c5b: mov rdi, rbx
    rdi = v6937;

    // 0x140cb7c69: mov rdi, r12
    rdi = v6970;

    // 0x140cb7c6c: shr rdi, 0x26
    rdi = t308;

    // 0x140cb7c70: mov r9, rbx
    r9 = v6937;

    // 0x140cb7c86: and rdx, rsi
    rdx = t309;

    // 0x140cb7c89: mov rdi, r12
    rdi = v6970;

    // 0x140cb7c8c: shr rdi, 0x27
    rdi = t310;

    // 0x140cb7c93: adc r10d, edi
    r10 = t311;

    // 0x140cb7c96: and rax, rsi
    rax = t312;

    // 0x140cb7c9c: sbb r10d, ebx
    r10 = t311;

    // 0x140cb7ca3: shl r10, 0x27
    r10 = t313;

    // 0x140cb7ca7: or r10, rax
    r10 = t314;

    // 0x140cb7caa: mov rax, r13
    rax = v6914;

    // 0x140cb7cad: sub rax, r10
    rax = t315;

    // 0x140cb7cb0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6417;

    // 0x140cb7cb7: imul rax, rsi
    rax = t316;

    // 0x140cb7cbb: add rax, r10
    rax = t317;

    // 0x140cb7cc5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5976;

    // 0x140cb7cd0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5855;

    // 0x140cb7cd7: sub rcx, rdx
    rcx = t318;

    // 0x140cb7ce4: add rax, rcx
    rax = t319;

    // 0x140cb7ce7: imul rax, rsi
    rax = t320;

    // 0x140cb7cf8: add rdx, rax
    rdx = t321;

    // 0x140cb7d02: mov rax, qword ptr [rbp - 0x120]
    rax = v4561;

    // 0x140cb7d10: mov rsi, r11
    rsi = v6955;

    // 0x140cb7d13: mov rax, qword ptr [rbp - 0x140]
    rax = v2993;

    // 0x140cb7d1a: or rax, qword ptr [rbp - 0x128]
    rax = t322;

    // 0x140cb7d21: or rax, qword ptr [rbp - 0x138]
    rax = t323;

    // 0x140cb7d28: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3719;

    // 0x140cb7d2f: or rax, rbx
    rax = v7266;

    // 0x140cb7d32: mov r9, qword ptr [rbp - 0x130]
    r9 = v3206;

    // 0x140cb7d39: mov r11, qword ptr [rbp - 0x80]
    r11 = v4094;

    // 0x140cb7d3d: or r9, r11
    r9 = t324;

    // 0x140cb7d40: or r9, rax
    r9 = t325;

    // 0x140cb7d46: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2805;

    // 0x140cb7d4d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5956;

    // 0x140cb7d51: sub rdi, rdx
    rdi = t326;

    // 0x140cb7d54: imul r9, rdi
    r9 = t327;

    // 0x140cb7d58: mov rcx, rax
    rcx = v7300;

    // 0x140cb7d5b: sub rcx, rdx
    rcx = t328;

    // 0x140cb7d5e: add rdx, r9
    rdx = t329;

    // 0x140cb7d61: sub rcx, r9
    rcx = t330;

    // 0x140cb7d64: sub rdi, r9
    rdi = t331;

    // 0x140cb7d6c: add rdx, rcx
    rdx = v7328;

    // 0x140cb7d6f: sub rdi, rcx
    rdi = v7344;

    // 0x140cb7d72: mov r13, qword ptr [rbp - 0x20]
    r13 = v4364;

    // 0x140cb7d7a: add rdi, rdx
    rdi = v7356;

    // 0x140cb7d7d: mov r9, rsi
    r9 = v7255;

    // 0x140cb7d87: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6381;

    // 0x140cb7d8e: sub r12, rax
    r12 = v6970;

    // 0x140cb7d91: sub r14, rax
    r14 = v6364;

    // 0x140cb7d9a: mov rdi, rbx
    rdi = v7273;

    // 0x140cb7d9d: or rcx, rbx
    rcx = v7273;

    // 0x140cb7da4: add rax, rcx
    rax = v7442;

    // 0x140cb7da7: sub r14, rcx
    r14 = v7416;

    // 0x140cb7daa: sub r12, rcx
    r12 = v7408;

    // 0x140cb7dad: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4415;

    // 0x140cb7db1: imul r14, rbx
    r14 = v7454;

    // 0x140cb7db5: add rax, r14
    rax = v7472;

    // 0x140cb7db8: mov rcx, r12
    rcx = v7462;

    // 0x140cb7dbb: sub rcx, r14
    rcx = t332;

    // 0x140cb7dbe: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4397;

    // 0x140cb7dc5: or rsi, r11
    rsi = v7284;

    // 0x140cb7dc8: imul rcx, rsi
    rcx = t333;

    // 0x140cb7dcc: add rcx, rax
    rcx = t334;

    // 0x140cb7dd6: mov r12, r9
    r12 = v7386;

    // 0x140cb7dd9: mov rax, qword ptr [rbp - 0x58]
    rax = v5868;

    // 0x140cb7ddd: mov r14, qword ptr [rbp - 0x100]
    r14 = v5883;

    // 0x140cb7de4: sub r14, rax
    r14 = t335;

    // 0x140cb7de7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3224;

    // 0x140cb7deb: imul r14, rcx
    r14 = t336;

    // 0x140cb7def: add rax, r14
    rax = t337;

    // 0x140cb7df2: sub r15, rax
    r15 = t338;

    // 0x140cb7df5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3602;

    // 0x140cb7dfc: imul r15, rsi
    r15 = v7554;

    // 0x140cb7e00: add r14, r15
    r14 = t339;

    // 0x140cb7e03: add r15, rax
    r15 = t340;

    // 0x140cb7e06: neg r14
    r14 = t341;

    // 0x140cb7e09: mov rax, r14
    rax = v7584;

    // 0x140cb7e10: sub r10, r15
    r10 = t342;

    // 0x140cb7e13: sub r10, rax
    r10 = v7598;

    // 0x140cb7e16: imul r10, rbx
    r10 = v7606;

    // 0x140cb7e1a: sub r8, r15
    r8 = t343;

    // 0x140cb7e1d: sub r8, rax
    r8 = v7618;

    // 0x140cb7e20: add rax, r10
    rax = v7614;

    // 0x140cb7e23: sub r8, r10
    r8 = t344;

    // 0x140cb7e26: sub r14, rax
    r14 = t345;

    // 0x140cb7e29: add r15, rax
    r15 = t346;

    // 0x140cb7e2c: mov rax, r14
    rax = v7650;

    // 0x140cb7e2f: imul rax, r11
    rax = t347;

    // 0x140cb7e33: sub r8, rax
    r8 = t348;

    // 0x140cb7e36: sub r14, rax
    r14 = t349;

    // 0x140cb7e39: add r15, rax
    r15 = t350;

    // 0x140cb7e3c: mov r10, qword ptr [rbp - 0x30]
    r10 = v4382;

    // 0x140cb7e44: sub r14, r8
    r14 = v7680;

    // 0x140cb7e47: add r15, r8
    r15 = v7688;

    // 0x140cb7e4e: add r15, r14
    r15 = v7710;

    // 0x140cb7e77: imul rax, rcx
    rax = t351;

    // 0x140cb7e85: imul rdx, rcx
    rdx = t352;

    // 0x140cb7e93: add rcx, rdx
    rcx = t353;

    // 0x140cb7e96: imul rcx, rsi
    rcx = v7776;

    // 0x140cb7e9a: sub rdx, rcx
    rdx = t354;

    // 0x140cb7ea7: add rsi, rdx
    rsi = t355;

    // 0x140cb7eae: sub rdx, rsi
    rdx = v7788;

    // 0x140cb7ebb: add rdi, rdx
    rdi = t356;

    // 0x140cb7ebe: imul rdi, rbx
    rdi = v7820;

    // 0x140cb7ec2: sub rdx, rdi
    rdx = t357;

    // 0x140cb7ecf: add r8, rdx
    r8 = t358;

    // 0x140cb7ed2: imul r8, r11
    r8 = t359;

    // 0x140cb7ed6: sub rdx, r8
    rdx = t360;

    // 0x140cb7ee3: add r9, rdx
    r9 = t361;

    // 0x140cb7eea: sub rdx, r9
    rdx = v7854;

    // 0x140cb7ef7: add r10, rdx
    r10 = t362;

    // 0x140cb7efe: add rax, qword ptr [rbp - 0x70]
    rax = t363;

    // 0x140cb7f02: add rax, rcx
    rax = t364;

    // 0x140cb7f05: add rax, rsi
    rax = v7906;

    // 0x140cb7f08: add rax, rdi
    rax = t365;

    // 0x140cb7f0b: add rax, r8
    rax = t366;

    // 0x140cb7f0e: add rax, r9
    rax = v7930;

    // 0x140cb7f11: add rax, r10
    rax = v7938;

    // 0x140cb7f1e: add rcx, rax
    rcx = t367;

    // 0x140cb7f21: add rcx, qword ptr [rbp - 0x18]
    rcx = t368;

    // 0x140cb7f2c: pop rbp
    rbp = v2057;

    // 0x1403b45f4: mov rsp, r12
    rsp = v7526;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6216;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6953;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6890;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7160;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7223;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7242;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7378;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7507;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7722;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7998;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v8004;

    // 0x14000fb9f: imul r10, r9
    r10 = t369;

    // 0x14000fba3: mov rbx, r10
    rbx = v8140;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t370;

    // 0x14000fbaa: mov rcx, r10
    rcx = v8140;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t371;

    // 0x14000fbb1: shr rbx, cl
    rbx = t372;

    // 0x14000fbb4: xor rbx, r10
    rbx = t373;

    // 0x14000fbb7: imul rbx, r9
    rbx = t374;

    // 0x14000fbbb: xor rbx, r8
    rbx = t375;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t376;

    // 0x14000fbe2: xor rdi, r8
    rdi = t377;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t378;

    // 0x14000fbe8: imul rbx, rax
    rbx = t379;

    // 0x14000fbf3: sub rax, rbx
    rax = t380;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v8215;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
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
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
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
    *(uint8_t*)0x7fff001fee97 = t395;
    *(uint8_t*)0x7fff001fee96 = t396;
    *(uint8_t*)0x7fff001fee95 = t397;
    *(uint8_t*)0x7fff001fee94 = t398;
    *(uint8_t*)0x7fff001fee93 = t399;
    *(uint8_t*)0x7fff001fee92 = t400;
    *(uint8_t*)0x7fff001fee91 = t401;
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
    *(uint8_t*)0x7fff001feecf = t402;
    *(uint8_t*)0x7fff001feece = t403;
    *(uint8_t*)0x7fff001feecd = t404;
    *(uint8_t*)0x7fff001feecc = t405;
    *(uint8_t*)0x7fff001feecb = t406;
    *(uint8_t*)0x7fff001feeca = t407;
    *(uint8_t*)0x7fff001feec9 = t408;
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
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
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
    *(uint8_t*)0x7fff001fef2f = t416;
    *(uint8_t*)0x7fff001fef2e = t417;
    *(uint8_t*)0x7fff001fef2d = t418;
    *(uint8_t*)0x7fff001fef2c = t419;
    *(uint8_t*)0x7fff001fef2b = t420;
    *(uint8_t*)0x7fff001fef2a = t421;
    *(uint8_t*)0x7fff001fef29 = t422;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t423;
    *(uint8_t*)0x7fff001fef3e = t424;
    *(uint8_t*)0x7fff001fef3d = t425;
    *(uint8_t*)0x7fff001fef3c = t426;
    *(uint8_t*)0x7fff001fef3b = t427;
    *(uint8_t*)0x7fff001fef3a = t428;
    *(uint8_t*)0x7fff001fef39 = t429;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t430;
    *(uint8_t*)0x7fff001fef46 = t431;
    *(uint8_t*)0x7fff001fef45 = t432;
    *(uint8_t*)0x7fff001fef44 = t433;
    *(uint8_t*)0x7fff001fef43 = t434;
    *(uint8_t*)0x7fff001fef42 = t435;
    *(uint8_t*)0x7fff001fef41 = t436;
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
    *(uint8_t*)0x7fff001fef67 = t437;
    *(uint8_t*)0x7fff001fef66 = t438;
    *(uint8_t*)0x7fff001fef65 = t439;
    *(uint8_t*)0x7fff001fef64 = t440;
    *(uint8_t*)0x7fff001fef63 = t441;
    *(uint8_t*)0x7fff001fef62 = t442;
    *(uint8_t*)0x7fff001fef61 = t443;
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
    *(uint8_t*)0x7fff001fef97 = t444;
    *(uint8_t*)0x7fff001fef96 = t445;
    *(uint8_t*)0x7fff001fef95 = t446;
    *(uint8_t*)0x7fff001fef94 = t447;
    *(uint8_t*)0x7fff001fef93 = t448;
    *(uint8_t*)0x7fff001fef92 = t449;
    *(uint8_t*)0x7fff001fef91 = t450;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t451;
    *(uint8_t*)0x7fff001fef9e = t452;
    *(uint8_t*)0x7fff001fef9d = t453;
    *(uint8_t*)0x7fff001fef9c = t454;
    *(uint8_t*)0x7fff001fef9b = t455;
    *(uint8_t*)0x7fff001fef9a = t456;
    *(uint8_t*)0x7fff001fef99 = t457;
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
    *(uint8_t*)0x7fff001fefb7 = t458;
    *(uint8_t*)0x7fff001fefb6 = t459;
    *(uint8_t*)0x7fff001fefb5 = t460;
    *(uint8_t*)0x7fff001fefb4 = t461;
    *(uint8_t*)0x7fff001fefb3 = t462;
    *(uint8_t*)0x7fff001fefb2 = t463;
    *(uint8_t*)0x7fff001fefb1 = t464;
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

    // 0x1403f4663: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14107a979: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14107a98a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cb6f4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t437;
    *(uint8_t*)0x7fff001fee36 = t438;
    *(uint8_t*)0x7fff001fee35 = t439;
    *(uint8_t*)0x7fff001fee34 = t440;
    *(uint8_t*)0x7fff001fee33 = t441;
    *(uint8_t*)0x7fff001fee32 = t442;
    *(uint8_t*)0x7fff001fee31 = t443;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140cb6f5e: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x140cb6f6d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t465;
    *(uint8_t*)0x7fff001fecee = t466;
    *(uint8_t*)0x7fff001feced = t467;
    *(uint8_t*)0x7fff001fecec = t468;
    *(uint8_t*)0x7fff001feceb = t469;
    *(uint8_t*)0x7fff001fecea = t470;
    *(uint8_t*)0x7fff001fece9 = t471;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x140cb6fa6: mov ecx, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x140cb701e: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2993;

    // 0x140cb7032: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t473;
    *(uint8_t*)0x7fff001fee1e = t474;
    *(uint8_t*)0x7fff001fee1d = t475;
    *(uint8_t*)0x7fff001fee1c = t476;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x140cb7058: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t477;
    *(uint8_t*)0x7fff001fedd6 = t478;
    *(uint8_t*)0x7fff001fedd5 = t479;
    *(uint8_t*)0x7fff001fedd4 = t480;
    *(uint8_t*)0x7fff001fedd3 = t481;
    *(uint8_t*)0x7fff001fedd2 = t482;
    *(uint8_t*)0x7fff001fedd1 = t483;
    *(uint64_t*)0x7fff001fedd0 = v2955;

    // 0x140cb706e: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3102;

    // 0x140cb70b8: cmp r11, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x140cb70be: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3206;

    // 0x140cb70cd: and ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x140cb70cf: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t486;
    *(uint8_t*)0x7fff001fee0e = t487;
    *(uint8_t*)0x7fff001fee0d = t488;
    *(uint8_t*)0x7fff001fee0c = t489;
    *(uint8_t*)0x7fff001fee0b = t490;
    *(uint8_t*)0x7fff001fee0a = t491;
    *(uint8_t*)0x7fff001fee09 = t492;
    *(uint64_t*)0x7fff001fee08 = v3224;

    // 0x140cb70d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
    *(uint64_t*)0x7fff001fee20 = v3242;

    // 0x140cb70e5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x359fd4d72fd6af3f;

    // 0x140cb70e8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cb70f8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x359fd4d72fd6af40;

    // 0x140cb7112: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t500;
    *(uint8_t*)0x7fff001fedce = t501;
    *(uint8_t*)0x7fff001fedcd = t502;
    *(uint8_t*)0x7fff001fedcc = t503;
    *(uint8_t*)0x7fff001fedcb = t504;
    *(uint8_t*)0x7fff001fedca = t505;
    *(uint8_t*)0x7fff001fedc9 = t506;
    *(uint64_t*)0x7fff001fedc8 = v3308;

    // 0x140cb7122: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb568c467483872e;

    // 0x140cb7137: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbff370e5e5836b56;

    // 0x140cb713d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3363;

    // 0x140cb71c1: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3382;

    // 0x140cb71ed: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3480;

    // 0x140cb7201: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3312;

    // 0x140cb7208: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3602;

    // 0x140cb7253: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1fb126643abd6480;

    // 0x140cb72e2: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t507;
    *(uint8_t*)0x7fff001fed8e = t508;
    *(uint8_t*)0x7fff001fed8d = t509;
    *(uint8_t*)0x7fff001fed8c = t510;
    *(uint8_t*)0x7fff001fed8b = t511;
    *(uint8_t*)0x7fff001fed8a = t512;
    *(uint8_t*)0x7fff001fed89 = t513;
    *(uint64_t*)0x7fff001fed88 = v3727;

    // 0x140cb730e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t514;
    *(uint8_t*)0x7fff001fedf6 = t515;
    *(uint8_t*)0x7fff001fedf5 = t516;
    *(uint8_t*)0x7fff001fedf4 = t517;
    *(uint8_t*)0x7fff001fedf3 = t518;
    *(uint8_t*)0x7fff001fedf2 = t519;
    *(uint8_t*)0x7fff001fedf1 = t520;
    *(uint64_t*)0x7fff001fedf0 = v3823;

    // 0x140cb731f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3344;

    // 0x140cb7371: cmp r12, rax
    *(bytes<0>*)<sym> = t521;

    // 0x140cb73a4: movzx ecx, r15b
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x140cb73a8: and esi, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x140cb73aa: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t525;
    *(uint8_t*)0x7fff001fedb6 = t526;
    *(uint8_t*)0x7fff001fedb5 = t527;
    *(uint8_t*)0x7fff001fedb4 = t528;
    *(uint8_t*)0x7fff001fedb3 = t529;
    *(uint8_t*)0x7fff001fedb2 = t530;
    *(uint8_t*)0x7fff001fedb1 = t531;
    *(uint64_t*)0x7fff001fedb0 = v4094;

    // 0x140cb73fe: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t532;
    *(uint8_t*)0x7fff001fed9e = t533;
    *(uint8_t*)0x7fff001fed9d = t534;
    *(uint8_t*)0x7fff001fed9c = t535;
    *(uint8_t*)0x7fff001fed9b = t536;
    *(uint8_t*)0x7fff001fed9a = t537;
    *(uint8_t*)0x7fff001fed99 = t538;
    *(uint64_t*)0x7fff001fed98 = v4047;

    // 0x140cb748b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4364;

    // 0x140cb7492: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4382;

    // 0x140cb749c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4397;

    // 0x140cb74a7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4415;

    // 0x140cb74b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4432;

    // 0x140cb74c5: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3719;

    // 0x140cb753c: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t539;
    *(uint8_t*)0x7fff001fed16 = t540;
    *(uint8_t*)0x7fff001fed15 = t541;
    *(uint8_t*)0x7fff001fed14 = t542;
    *(uint8_t*)0x7fff001fed13 = t543;
    *(uint8_t*)0x7fff001fed12 = t544;
    *(uint8_t*)0x7fff001fed11 = t545;
    *(uint64_t*)0x7fff001fed10 = v4561;

    // 0x140cb7564: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb568c467483872d;

    // 0x140cb756a: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4621;

    // 0x140cb75a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbff370e5e5836b55;

    // 0x140cb75ab: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4692;

    // 0x140cb75e5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t546;
    *(uint8_t*)0x7fff001fed26 = t547;
    *(uint8_t*)0x7fff001fed25 = t548;
    *(uint8_t*)0x7fff001fed24 = t549;
    *(uint8_t*)0x7fff001fed23 = t550;
    *(uint8_t*)0x7fff001fed22 = t551;
    *(uint8_t*)0x7fff001fed21 = t552;
    *(uint64_t*)0x7fff001fed20 = v4766;

    // 0x140cb764e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x83;
    *(uint8_t*)0x7fff001fed66 = 0xea;
    *(uint8_t*)0x7fff001fed65 = 0xaa;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0x5b;
    *(uint8_t*)0x7fff001fed62 = 0x4;
    *(uint8_t*)0x7fff001fed61 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140cb766c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4912;

    // 0x140cb767b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4931;

    // 0x140cb76be: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfb;
    *(uint64_t*)0x7fff001fede8 = v5012;

    // 0x140cb780a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x4e;
    *(uint8_t*)0x7fff001fedd6 = 0xf3;
    *(uint8_t*)0x7fff001fedd5 = 0xfa;
    *(uint8_t*)0x7fff001fedd4 = 0x32;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0xe7;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v5403;

    // 0x140cb7829: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v5446;

    // 0x140cb7838: mov eax, esi
    *(bytes<0>*)<sym> = t560;

    // 0x140cb783a: and eax, 0x9478a2
    *(bytes<0>*)<sym> = t561;

    // 0x140cb783f: add eax, eax
    *(bytes<0>*)<sym> = t562;

    // 0x140cb7846: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t563;

    // 0x140cb7850: and edx, r12d
    *(bytes<0>*)<sym> = t564;

    // 0x140cb7853: neg eax
    *(bytes<0>*)<sym> = t565;

    // 0x140cb7855: lea ebx, [r8 + rax]
    *(bytes<0>*)<sym> = t566;

    // 0x140cb7859: add ebx, 0x109478a2
    *(bytes<0>*)<sym> = t567;

    // 0x140cb785f: and ebx, r12d
    *(bytes<0>*)<sym> = t568;

    // 0x140cb786c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t569;
    *(uint8_t*)0x7fff001fed46 = t570;
    *(uint8_t*)0x7fff001fed45 = t571;
    *(uint8_t*)0x7fff001fed44 = t572;
    *(uint8_t*)0x7fff001fed43 = t573;
    *(uint8_t*)0x7fff001fed42 = t574;
    *(uint8_t*)0x7fff001fed41 = t575;
    *(uint64_t*)0x7fff001fed40 = v5546;

    // 0x140cb787d: mov eax, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x140cb7880: and eax, 0x150d2c41
    *(bytes<0>*)<sym> = t577;

    // 0x140cb7887: cmp edx, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x140cb7890: cmp ebx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x140cb7896: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t580;

    // 0x140cb78a0: lea edx, [r9 + r8]
    *(bytes<0>*)<sym> = t581;

    // 0x140cb78a6: sub edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x140cb78a8: sub edx, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x140cb78b4: and ecx, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x140cb78b7: and edi, r12d
    *(bytes<0>*)<sym> = t585;

    // 0x140cb78c1: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t586;
    *(uint8_t*)0x7fff001fed56 = t587;
    *(uint8_t*)0x7fff001fed55 = t588;
    *(uint8_t*)0x7fff001fed54 = t589;
    *(uint8_t*)0x7fff001fed53 = t590;
    *(uint8_t*)0x7fff001fed52 = t591;
    *(uint8_t*)0x7fff001fed51 = t592;
    *(uint64_t*)0x7fff001fed50 = v5684;

    // 0x140cb78cf: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t593;
    *(uint8_t*)0x7fff001fed4e = t594;
    *(uint8_t*)0x7fff001fed4d = t595;
    *(uint8_t*)0x7fff001fed4c = t596;
    *(uint8_t*)0x7fff001fed4b = t597;
    *(uint8_t*)0x7fff001fed4a = t598;
    *(uint8_t*)0x7fff001fed49 = t599;
    *(uint64_t*)0x7fff001fed48 = v5704;

    // 0x140cb78d9: cmp ecx, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x140cb78e0: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t601;

    // 0x140cb78f1: add eax, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x140cb78f4: neg eax
    *(bytes<0>*)<sym> = t603;

    // 0x140cb78f6: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t604;

    // 0x140cb7901: cmp edi, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x140cb7915: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v5401;

    // 0x140cb7924: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t606;
    *(uint8_t*)0x7fff001fee26 = t607;
    *(uint8_t*)0x7fff001fee25 = t608;
    *(uint8_t*)0x7fff001fee24 = t609;
    *(uint8_t*)0x7fff001fee23 = t610;
    *(uint8_t*)0x7fff001fee22 = t611;
    *(uint8_t*)0x7fff001fee21 = t612;
    *(uint64_t*)0x7fff001fee20 = v5825;

    // 0x140cb792c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v5838;

    // 0x140cb7945: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t613;
    *(uint8_t*)0x7fff001fed2e = t614;
    *(uint8_t*)0x7fff001fed2d = t615;
    *(uint8_t*)0x7fff001fed2c = t616;
    *(uint8_t*)0x7fff001fed2b = t617;
    *(uint8_t*)0x7fff001fed2a = t618;
    *(uint8_t*)0x7fff001fed29 = t619;
    *(uint64_t*)0x7fff001fed28 = v5855;

    // 0x140cb7953: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t620;
    *(uint8_t*)0x7fff001fedde = t621;
    *(uint8_t*)0x7fff001feddd = t622;
    *(uint8_t*)0x7fff001feddc = t623;
    *(uint8_t*)0x7fff001feddb = t624;
    *(uint8_t*)0x7fff001fedda = t625;
    *(uint8_t*)0x7fff001fedd9 = t626;
    *(uint64_t*)0x7fff001fedd8 = v5868;

    // 0x140cb795e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5883;

    // 0x140cb7979: movzx edx, sil
    *(bytes<0>*)<sym> = t627;
    *(bytes<0>*)<sym> = t628;

    // 0x140cb7991: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t629;
    *(uint8_t*)0x7fff001fedce = t630;
    *(uint8_t*)0x7fff001fedcd = t631;
    *(uint8_t*)0x7fff001fedcc = t632;
    *(uint8_t*)0x7fff001fedcb = t633;
    *(uint8_t*)0x7fff001fedca = t634;
    *(uint8_t*)0x7fff001fedc9 = t635;
    *(uint64_t*)0x7fff001fedc8 = v5956;

    // 0x140cb79a6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x2d;
    *(uint8_t*)0x7fff001fedf6 = 0x86;
    *(uint8_t*)0x7fff001fedf5 = 0x68;
    *(uint8_t*)0x7fff001fedf4 = 0x3;
    *(uint8_t*)0x7fff001fedf3 = 0xc7;
    *(uint8_t*)0x7fff001fedf2 = 0x91;
    *(uint8_t*)0x7fff001fedf1 = 0x62;
    *(uint64_t*)0x7fff001fedf0 = v5976;

    // 0x140cb7a80: and r8d, 0x83e215
    *(bytes<0>*)<sym> = t636;

    // 0x140cb7a87: cmp rdi, rdx
    *(bytes<0>*)<sym> = t637;

    // 0x140cb7a8a: adc r14d, 0
    *(bytes<0>*)<sym> = t638;

    // 0x140cb7a91: cmp rdi, rax
    *(bytes<0>*)<sym> = t639;

    // 0x140cb7a94: sbb r14d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x140cb7a97: add r14d, 0x141f10a
    *(bytes<0>*)<sym> = t641;

    // 0x140cb7ab0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6381;

    // 0x140cb7acb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t642;
    *(uint8_t*)0x7fff001fedae = t643;
    *(uint8_t*)0x7fff001fedad = t644;
    *(uint8_t*)0x7fff001fedac = t645;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v6417;

    // 0x140cb7ad9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t646;
    *(uint8_t*)0x7fff001fee26 = t647;
    *(uint8_t*)0x7fff001fee25 = t648;
    *(uint8_t*)0x7fff001fee24 = t649;
    *(uint8_t*)0x7fff001fee23 = t650;
    *(uint8_t*)0x7fff001fee22 = t651;
    *(uint8_t*)0x7fff001fee21 = t652;
    *(uint64_t*)0x7fff001fee20 = v6439;

    // 0x140cb7ae2: mov edx, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x140cb7ae5: and edx, eax
    *(bytes<0>*)<sym> = t654;

    // 0x140cb7ae7: add edx, edx
    *(bytes<0>*)<sym> = t655;

    // 0x140cb7ae9: neg edx
    *(bytes<0>*)<sym> = t656;

    // 0x140cb7aeb: lea r8d, [r11 + rdx]
    *(bytes<0>*)<sym> = t657;

    // 0x140cb7aef: add r8d, 0xee325fa
    *(bytes<0>*)<sym> = t658;

    // 0x140cb7af6: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t659;

    // 0x140cb7afa: and edx, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x140cb7afd: and r8d, r12d
    *(bytes<0>*)<sym> = t661;

    // 0x140cb7b00: and r15d, 0xfe04ef8
    *(bytes<0>*)<sym> = t662;

    // 0x140cb7b0a: cmp edx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x140cb7b12: cmp r8d, edx
    *(bytes<0>*)<sym> = t664;

    // 0x140cb7b27: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6566;

    // 0x140cb7b32: add edi, r13d
    *(bytes<0>*)<sym> = t665;

    // 0x140cb7b3b: lea eax, [rdi + r11]
    *(bytes<0>*)<sym> = t666;

    // 0x140cb7b41: and edx, r12d
    *(bytes<0>*)<sym> = t667;

    // 0x140cb7b44: sub eax, r15d
    *(bytes<0>*)<sym> = t668;

    // 0x140cb7b47: sub eax, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x140cb7b49: and r12d, eax
    *(bytes<0>*)<sym> = t670;

    // 0x140cb7b5e: cmp edx, r11d
    *(bytes<0>*)<sym> = t671;

    // 0x140cb7b64: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t672;

    // 0x140cb7b74: cmp r12d, edx
    *(bytes<0>*)<sym> = t673;

    // 0x140cb7b82: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v6695;

    // 0x140cb7b85: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v6216;

    // 0x140cb7b8c: or r15d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x140cb7b8f: neg r15d
    *(bytes<0>*)<sym> = t689;

    // 0x140cb7b92: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t690;

    // 0x140cb7bbe: movzx eax, r13b
    *(bytes<0>*)<sym> = t691;
    *(bytes<0>*)<sym> = t692;

    // 0x140cb7c39: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t693;
    *(uint8_t*)0x7fff001fee76 = t694;
    *(uint8_t*)0x7fff001fee75 = t695;
    *(uint8_t*)0x7fff001fee74 = t696;
    *(uint8_t*)0x7fff001fee73 = t697;
    *(uint8_t*)0x7fff001fee72 = t698;
    *(uint8_t*)0x7fff001fee71 = t699;
    *(uint64_t*)0x7fff001fee70 = v6953;

    // 0x140cb7c90: cmp rdx, r9
    *(bytes<0>*)<sym> = v7063;

    // 0x140cb7c93: adc r10d, edi
    *(bytes<0>*)<sym> = t700;

    // 0x140cb7c99: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb7c9f: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t701;
    *(uint8_t*)0x7fff001fee8e = t702;
    *(uint8_t*)0x7fff001fee8d = t703;
    *(uint8_t*)0x7fff001fee8c = t704;
    *(uint8_t*)0x7fff001fee8b = t705;
    *(uint8_t*)0x7fff001fee8a = t706;
    *(uint8_t*)0x7fff001fee89 = t707;
    *(uint64_t*)0x7fff001fee88 = v6890;

    // 0x140cb7cbe: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t708;
    *(uint8_t*)0x7fff001fef36 = t709;
    *(uint8_t*)0x7fff001fef35 = t710;
    *(uint8_t*)0x7fff001fef34 = t711;
    *(uint8_t*)0x7fff001fef33 = t712;
    *(uint8_t*)0x7fff001fef32 = t713;
    *(uint8_t*)0x7fff001fef31 = t714;
    *(uint64_t*)0x7fff001fef30 = v7160;

    // 0x140cb7cfb: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t715;
    *(uint8_t*)0x7fff001fef46 = t716;
    *(uint8_t*)0x7fff001fef45 = t717;
    *(uint8_t*)0x7fff001fef44 = t718;
    *(uint8_t*)0x7fff001fef43 = t719;
    *(uint8_t*)0x7fff001fef42 = t720;
    *(uint8_t*)0x7fff001fef41 = t721;
    *(uint64_t*)0x7fff001fef40 = v7223;

    // 0x140cb7d09: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v7242;

    // 0x140cb7d80: mov qword ptr [rsi + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t729;
    *(uint8_t*)0x7fff001fef96 = t730;
    *(uint8_t*)0x7fff001fef95 = t731;
    *(uint8_t*)0x7fff001fef94 = t732;
    *(uint8_t*)0x7fff001fef93 = t733;
    *(uint8_t*)0x7fff001fef92 = t734;
    *(uint8_t*)0x7fff001fef91 = t735;
    *(uint64_t*)0x7fff001fef90 = v7378;

    // 0x140cb7dcf: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t736;
    *(uint8_t*)0x7fff001fef9e = t737;
    *(uint8_t*)0x7fff001fef9d = t738;
    *(uint8_t*)0x7fff001fef9c = t739;
    *(uint8_t*)0x7fff001fef9b = t740;
    *(uint8_t*)0x7fff001fef9a = t741;
    *(uint8_t*)0x7fff001fef99 = t742;
    *(uint64_t*)0x7fff001fef98 = v7507;

    // 0x140cb7e51: mov qword ptr [r9 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t743;
    *(uint8_t*)0x7fff001fefb6 = t744;
    *(uint8_t*)0x7fff001fefb5 = t745;
    *(uint8_t*)0x7fff001fefb4 = t746;
    *(uint8_t*)0x7fff001fefb3 = t747;
    *(uint8_t*)0x7fff001fefb2 = t748;
    *(uint8_t*)0x7fff001fefb1 = t749;
    *(uint64_t*)0x7fff001fefb0 = v7722;

    // 0x140cb7e66: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7743;

    // 0x1403b45f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x1403b45fc;

    // 0x1403b4604: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4608;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t750;
    *(uint8_t*)0x7fff001feff6 = t751;
    *(uint8_t*)0x7fff001feff5 = t752;
    *(uint8_t*)0x7fff001feff4 = t753;
    *(uint8_t*)0x7fff001feff3 = t754;
    *(uint8_t*)0x7fff001feff2 = t755;
    *(uint8_t*)0x7fff001feff1 = t756;
    *(uint64_t*)0x7fff001feff0 = v8010;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t757;
    *(uint8_t*)0x7fff001fefee = t758;
    *(uint8_t*)0x7fff001fefed = t759;
    *(uint8_t*)0x7fff001fefec = t760;
    *(uint8_t*)0x7fff001fefeb = t761;
    *(uint8_t*)0x7fff001fefea = t762;
    *(uint8_t*)0x7fff001fefe9 = t763;
    *(uint64_t*)0x7fff001fefe8 = v8018;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v8050;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v8048;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff067 = t778;
    *(uint8_t*)0x7fff001ff066 = t779;
    *(uint8_t*)0x7fff001ff065 = t780;
    *(uint8_t*)0x7fff001ff064 = t781;
    *(uint8_t*)0x7fff001ff063 = t782;
    *(uint8_t*)0x7fff001ff062 = t783;
    *(uint8_t*)0x7fff001ff061 = t784;
    *(uint64_t*)0x7fff001ff060 = v8054;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x313ef2c0c0eb3fc: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t785;
    *(uint8_t*)0x313ef2c0c0eb3fc = t785;

    // 0x313ef2c0c0eb3fe: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t786;
    *(uint8_t*)0x313ef2c0c0eb3fc = t786;

    // 0x313ef2c0c0eb400: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t787;
    *(uint8_t*)0x313ef2c0c0eb3fc = t787;

    // 0x313ef2c0c0eb402: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t788;
    *(uint8_t*)0x313ef2c0c0eb3fc = t788;

    // 0x313ef2c0c0eb404: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t789;
    *(uint8_t*)0x313ef2c0c0eb3fc = t789;

    // 0x313ef2c0c0eb406: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t790;
    *(uint8_t*)0x313ef2c0c0eb3fc = t790;

    // 0x313ef2c0c0eb408: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t791;
    *(uint8_t*)0x313ef2c0c0eb3fc = t791;

    // 0x313ef2c0c0eb40a: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t792;
    *(uint8_t*)0x313ef2c0c0eb3fc = t792;

    // 0x313ef2c0c0eb40c: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t793;
    *(uint8_t*)0x313ef2c0c0eb3fc = t793;

    // 0x313ef2c0c0eb40e: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t794;
    *(uint8_t*)0x313ef2c0c0eb3fc = t794;

    // 0x313ef2c0c0eb410: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t795;
    *(uint8_t*)0x313ef2c0c0eb3fc = t795;

    // 0x313ef2c0c0eb412: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t796;
    *(uint8_t*)0x313ef2c0c0eb3fc = t796;

    // 0x313ef2c0c0eb414: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t797;
    *(uint8_t*)0x313ef2c0c0eb3fc = t797;

    // 0x313ef2c0c0eb416: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t798;
    *(uint8_t*)0x313ef2c0c0eb3fc = t798;

    // 0x313ef2c0c0eb418: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t799;
    *(uint8_t*)0x313ef2c0c0eb3fc = t799;

    // 0x313ef2c0c0eb41a: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t800;
    *(uint8_t*)0x313ef2c0c0eb3fc = t800;

    // 0x313ef2c0c0eb41c: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t801;
    *(uint8_t*)0x313ef2c0c0eb3fc = t801;

    // 0x313ef2c0c0eb41e: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t802;
    *(uint8_t*)0x313ef2c0c0eb3fc = t802;

    // 0x313ef2c0c0eb420: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t803;
    *(uint8_t*)0x313ef2c0c0eb3fc = t803;

    // 0x313ef2c0c0eb422: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t804;
    *(uint8_t*)0x313ef2c0c0eb3fc = t804;

    // 0x313ef2c0c0eb424: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t805;
    *(uint8_t*)0x313ef2c0c0eb3fc = t805;

    // 0x313ef2c0c0eb426: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t806;
    *(uint8_t*)0x313ef2c0c0eb3fc = t806;

    // 0x313ef2c0c0eb428: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t807;
    *(uint8_t*)0x313ef2c0c0eb3fc = t807;

    // 0x313ef2c0c0eb42a: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t808;
    *(uint8_t*)0x313ef2c0c0eb3fc = t808;

    // 0x313ef2c0c0eb42c: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t809;
    *(uint8_t*)0x313ef2c0c0eb3fc = t809;

    // 0x313ef2c0c0eb42e: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t810;
    *(uint8_t*)0x313ef2c0c0eb3fc = t810;

    // 0x313ef2c0c0eb430: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t811;
    *(uint8_t*)0x313ef2c0c0eb3fc = t811;

    // 0x313ef2c0c0eb432: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t812;
    *(uint8_t*)0x313ef2c0c0eb3fc = t812;

    // 0x313ef2c0c0eb434: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t813;
    *(uint8_t*)0x313ef2c0c0eb3fc = t813;

    // 0x313ef2c0c0eb436: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t814;
    *(uint8_t*)0x313ef2c0c0eb3fc = t814;

    // 0x313ef2c0c0eb438: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t815;
    *(uint8_t*)0x313ef2c0c0eb3fc = t815;

    // 0x313ef2c0c0eb43a: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t816;
    *(uint8_t*)0x313ef2c0c0eb3fc = t816;

    // 0x313ef2c0c0eb43c: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t817;
    *(uint8_t*)0x313ef2c0c0eb3fc = t817;

    // 0x313ef2c0c0eb43e: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t818;
    *(uint8_t*)0x313ef2c0c0eb3fc = t818;

    // 0x313ef2c0c0eb440: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t819;
    *(uint8_t*)0x313ef2c0c0eb3fc = t819;

    // 0x313ef2c0c0eb442: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t820;
    *(uint8_t*)0x313ef2c0c0eb3fc = t820;

    // 0x313ef2c0c0eb444: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t821;
    *(uint8_t*)0x313ef2c0c0eb3fc = t821;

    // 0x313ef2c0c0eb446: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t822;
    *(uint8_t*)0x313ef2c0c0eb3fc = t822;

    // 0x313ef2c0c0eb448: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t823;
    *(uint8_t*)0x313ef2c0c0eb3fc = t823;

    // 0x313ef2c0c0eb44a: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t824;
    *(uint8_t*)0x313ef2c0c0eb3fc = t824;

    // 0x313ef2c0c0eb44c: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t825;
    *(uint8_t*)0x313ef2c0c0eb3fc = t825;

    // 0x313ef2c0c0eb44e: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t826;
    *(uint8_t*)0x313ef2c0c0eb3fc = t826;

    // 0x313ef2c0c0eb450: add byte ptr [rax], al
    *(uint8_t*)0x313ef2c0c0eb3fc = t827;
    *(uint8_t*)0x313ef2c0c0eb3fc = t827;
```
