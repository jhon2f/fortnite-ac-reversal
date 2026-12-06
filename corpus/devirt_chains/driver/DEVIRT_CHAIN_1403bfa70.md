# Devirtualized pseudocode — chain driver_1403bfa70

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bfa70` |
| seed | `0x8dcfdc5f5a46a335` |
| insns_emulated | `3459` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x322c511721701ad1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 964 |
| raw mem_writes | 5961 |
| stmts after lifting | 2267 |
| constant-only writes before fold | 960 |
| constant-only writes after fold  | 960 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 418 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.88 |

## Final register state (meta.final_regs)

```
   rax = 0x81b623e53b2abb1a
   rcx = 0x45ce82f4330526cb
   rdx = 0x322c51172170084b
   r12 = 0xbefe04ef8ee325fa
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x322c511721701ad3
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
  t120 = zext<?>(v4364)
  t121 = (v4396 | v4383)
  t122 = (v4466 | v4398)
  t123 = (v4094 | v4480)
  t124 = (v4482 | v4473)
  t125 = (v4496 * v4489)
  t126 = (v4502 + v4498)
  t127 = (v4512 * v2057)
  t128 = (v4533 * v4480)
  t129 = (v2822 - v4577)
  t130 = (v4552 + v4581)
  t131 = (v4637 + v4597)
  t132 = (v4644 - v4601)
  t133 = (v4660 + v4652)
  t134 = (v4708 + v4597)
  t135 = (v4715 - v4601)
  t136 = (v4723 - v4672)
  t137 = (v4739 + v4731)
  t138 = (v4577 + v4749)
  t139 = (v4751 + v4601)
  t140 = (v4759 + v4672)
  t141 = (v4975 ^ v4973)
  t142 = (v4977 * v4973)
  t143 = (v4988 >> 0x3c)
  t144 = (v4997 >> 0x20)
  t145 = (v4999 >> (zext<64>(extract<7:0>(v4990)) & 0x3f))
  t146 = (v5006 ^ v4984)
  t147 = (v5032 * v4973)
  t148 = (v5039 ^ v2955)
  t149 = (v5090 + v5043)
  t150 = (v5092 * v3224)
  t151 = (v5122 - v5118)
  t152 = (v5132 + v5118)
  t153 = (v5111 - v5136)
  t154 = (v5152 + v5144)
  t155 = (v5176 ^ v5174)
  t156 = (v5178 * v5174)
  t157 = (v5189 >> 0x3c)
  t158 = (v5198 >> 0x20)
  t159 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
  t160 = (v5207 ^ v5185)
  t161 = (v5214 * v5174)
  t162 = (v5221 ^ v3823)
  t163 = (v5232 - v5166)
  t164 = (v5225 - v5166)
  t165 = (v5246 - v5242)
  t166 = (v5262 + v5254)
  t167 = (v5274 ^ v5276)
  t168 = (v5278 * v5276)
  t169 = (v5289 >> 0x3c)
  t170 = (v5298 >> 0x20)
  t171 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t172 = (v5307 ^ v5285)
  t173 = (v5314 * v5276)
  t174 = (v5321 ^ v4119)
  t175 = (v5264 * v4094)
  t176 = (v5242 + v5332)
  t177 = (v5336 + v5166)
  t178 = (v5325 - v5166)
  t179 = (v5346 - v5242)
  t180 = (v5354 - v5332)
  t181 = (v5370 - v5338)
  t182 = (v5362 - v5380)
  t183 = (v5392 + v5384)
  t184 = (v5338 + v5404)
  t185 = (v5417 + v5380)
  t186 = (v5433 + v5425)
  t187 = (v5394 * v4365)
  t188 = (v5435 + v5443)
  t189 = zext<?>(v5481)
  t190 = zext<?>(v5484)
  t191 = zext<?>(v5492)
  t192 = zext<?>(v5503)
  t193 = zext<?>(v5508)
  t194 = zext<?>(v5516)
  t195 = zext<?>(v5525)
  t196 = zext<?>(v5528)
  t197 = zext<?>(v5537)
  t198 = (v5545 >> 0x1d)
  t199 = (v5567 >> 0x1c)
  t200 = zext<?>(v5578)
  t201 = zext<?>(v5581)
  t202 = concat(0x0, ((v5598 == 1) ? 0x1 : 0x0))
  t203 = concat(0x0, (((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v5623)
  t205 = zext<?>(v5628)
  t206 = zext<?>(v5633)
  t207 = zext<?>(v5642)
  t208 = (v5643 << 0x1d)
  t209 = (v5538 | v5653)
  t210 = zext<?>(v5667)
  t211 = zext<?>(v5675)
  t212 = (v5569 >> 0x3a)
  t213 = (v5703 >> 0x39)
  t214 = concat(extract<63:8>(v5705), (extract<7:0>(v5705) & 0x3a))
  t215 = concat(0xa8696, ((v5732 == 1) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v5624), ((v5745 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((v5598 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, ((((v5598 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)) | ((v5732 == 1) ? 0x1 : 0x0)))
  t219 = zext<?>(v5763)
  t220 = zext<?>(v5772)
  t221 = concat(extract<63:8>(v5773), ((v5786 == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, ((((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0) & ((v5786 == 1) ? 0x1 : 0x0)))
  t223 = (v5807 + v5805)
  t224 = concat(extract<63:8>(v5809), (((~(v5799) & ~(v5803)) == 1) ? 0x1 : 0x0))
  t225 = concat(extract<63:8>(v5809), ((((~(v5799) & ~(v5803)) == 1) ? 0x1 : 0x0) | ((((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0) & ((v5786 == 1) ? 0x1 : 0x0))))
  t226 = concat(extract<63:8>(v5809), (((((~(v5799) & ~(v5803)) == 1) ? 0x1 : 0x0) | ((((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0) & ((v5786 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5705) & 0x3a)))
  t227 = concat(0x0, (((((v5598 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)) | ((v5732 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5685)))
  t228 = concat(0x0, ((((((v5598 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)) | ((v5732 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5685)) - (((((~(v5799) & ~(v5803)) == 1) ? 0x1 : 0x0) | ((((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0) & ((v5786 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5705) & 0x3a))))
  t229 = concat(0x0, (((((((v5598 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)) | ((v5732 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5685)) - (((((~(v5799) & ~(v5803)) == 1) ? 0x1 : 0x0) | ((((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0) & ((v5786 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5705) & 0x3a))) + 0x1d))
  t230 = zext<?>(v5938)
  t231 = (v5939 << 0x3a)
  t232 = (v5660 & v5948)
  t233 = (v5950 | v5941)
  t234 = (v5957 - v5824)
  t235 = (v5995 * v3224)
  t236 = (v5824 + v6003)
  t237 = (v5854 - v6007)
  t238 = (v6003 + v6023)
  t239 = -(v6027)
  t240 = (v6049 - v6007)
  t241 = (v6051 + v5977)
  t242 = (v6059 - v6023)
  t243 = (v6075 + v6083)
  t244 = (v5856 - v6007)
  t245 = (v6097 - v6023)
  t246 = (v6113 - v6093)
  t247 = (v6023 + v6007)
  t248 = (v6035 - v6121)
  t249 = (v6137 + v6121)
  t250 = (v6161 * v6163)
  t251 = (v6129 - v6165)
  t252 = (v6145 - v6165)
  t253 = (v6153 + v6165)
  t254 = (v6177 - v6193)
  t255 = (v6185 + v6193)
  t256 = (v6197 * v4365)
  t257 = (v6205 + v6213)
  t258 = (v6225 & v6227)
  t259 = (v6229 + v6229)
  t260 = (v6244 + v6227)
  t261 = (v6246 - v6236)
  t262 = (v6266 & v6264)
  t263 = (v6254 & v6264)
  t264 = (v6282 >> 0x27)
  t265 = (v6291 >> 0x26)
  t266 = zext<?>(v6300)
  t267 = zext<?>(v6316)
  t268 = (v6256 & v6264)
  t269 = zext<?>(v6340)
  t270 = zext<?>(v6349)
  t271 = (v6350 << 0x27)
  t272 = (v6358 | v6325)
  t273 = (v6372 - v6365)
  t274 = (v6411 | v4398)
  t275 = (v6374 * v6418)
  t276 = (v6436 + v6365)
  t277 = zext<?>(v6461)
  t278 = zext<?>(v6464)
  t279 = zext<?>(v6472)
  t280 = zext<?>(v6481)
  t281 = zext<?>(v6490)
  t282 = zext<?>(v6493)
  t283 = zext<?>(v6502)
  t284 = zext<?>(v6505)
  t285 = zext<?>(v6513)
  t286 = zext<?>(v6521)
  t287 = concat(0x0, ((v6538 == 1) ? 0x1 : 0x0))
  t288 = concat(0x0, (((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v6582)
  t290 = zext<?>(v6593)
  t291 = zext<?>(v6598)
  t292 = zext<?>(v6606)
  t293 = zext<?>(v6615)
  t294 = zext<?>(v6624)
  t295 = (v6616 << 0x1d)
  t296 = (v6514 | v6632)
  t297 = concat(extract<63:8>(v6646), (extract<7:0>(v6646) & 0x1f))
  t298 = concat(extract<63:8>(v6632), ((v6657 == 1) ? 0x1 : 0x0))
  t299 = concat(0x17f027, ((v6670 == 1) ? 0x1 : 0x0))
  t300 = concat(0x0, (((v6538 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)))
  t301 = concat(0x0, ((((v6538 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)))
  t302 = concat(extract<63:8>(v6696), (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v6724)
  t304 = zext<?>(v6732)
  t305 = concat(extract<63:8>(v6599), ((v6746 == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, ((((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)))
  t307 = concat(0x0, (((((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)))
  t308 = concat(0x0, ((((((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6646) & 0x1f)))
  t309 = concat(0x0, (((((v6538 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + v5700))
  t310 = concat(0x0, ((((((v6538 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + v5700) - ((((((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6646) & 0x1f))))
  t311 = (v6639 & v6788)
  t312 = concat(0x0, (((((((v6538 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + v5700) - ((((((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6646) & 0x1f))) + 0x2f))
  t313 = zext<?>(v6806)
  t314 = (v6807 << 0x3a)
  t315 = (v6790 | v6809)
  t316 = (v6841 - v6816)
  t317 = (v6843 * v6832)
  t318 = (v5852 >> 0x22)
  t319 = (v6851 + v6816)
  t320 = (v6870 & v6899)
  t321 = (v7030 >> 0x26)
  t322 = (v6990 & v7055)
  t323 = (v7071 >> 0x27)
  t324 = zext<?>(v7088)
  t325 = (v6992 & v7055)
  t326 = (v7112 << 0x27)
  t327 = (v7131 | v7097)
  t328 = -(v7138)
  t329 = (v7147 * v7155)
  t330 = (v7157 + v7138)
  t331 = (v7190 - v7182)
  t332 = (v7200 + v7192)
  t333 = (v7202 * v7155)
  t334 = (v7216 + v7210)
  t335 = (v7258 | v4433)
  t336 = (v7260 | v3102)
  t337 = (v7283 | v7285)
  t338 = (v7287 | v7276)
  t339 = (v7303 - v7305)
  t340 = (v7294 * v7307)
  t341 = -(v7305)
  t342 = (v7305 + v7315)
  t343 = (v7321 - v7315)
  t344 = (v7307 - v7315)
  t345 = (v7329 + v7353)
  t346 = (v7345 - v7353)
  t347 = (v7365 * v7373)
  t348 = (v7375 + v7357)
  t349 = (v7485 - v7473)
  t350 = (v7495 | v7285)
  t351 = (v7487 * v7497)
  t352 = (v7504 + v7477)
  t353 = -(v7529)
  t354 = (v7533 * v7541)
  t355 = (v7529 + v7543)
  t356 = (v6839 - v7547)
  t357 = (v7543 + v7565)
  t358 = (v7565 + v7547)
  t359 = -(v7569)
  t360 = (v7138 - v7577)
  t361 = (v6816 - v7577)
  t362 = (v7627 - v7615)
  t363 = (v7585 - v7635)
  t364 = (v7577 + v7635)
  t365 = (v7667 * v7285)
  t366 = (v7643 - v7669)
  t367 = (v7651 - v7669)
  t368 = (v7659 + v7669)
  t369 = (v7681 - v7699)
  t370 = (v7689 + v7699)
  t371 = (v7703 * v7373)
  t372 = (v7711 + v7719)
  t373 = (v7763 * v7541)
  t374 = (v7769 * v7541)
  t375 = (v7775 + v7771)
  t376 = (v7771 - v7785)
  t377 = (v7797 + v7789)
  t378 = (v7819 + v7811)
  t379 = (v7811 - v7829)
  t380 = (v7841 + v7833)
  t381 = (v7843 * v7285)
  t382 = (v7833 - v7851)
  t383 = (v7863 + v7855)
  t384 = (v7855 - v7873)
  t385 = (v7885 + v7877)
  t386 = (v7887 * v7373)
  t387 = (v7765 + v4932)
  t388 = (v7899 + v7785)
  t389 = (v7915 + v7829)
  t390 = (v7923 + v7851)
  t391 = (v7931 + v7873)
  t392 = (v7939 + v7895)
  t393 = (v7955 + v7947)
  t394 = (v7957 + v5447)
  t395 = (v8113 * v8111)
  t396 = (v8119 >> 0x20)
  t397 = (v8128 >> 0x3c)
  t398 = (v8121 >> (zext<64>(extract<7:0>(v8130)) & 0x3f))
  t399 = (v8137 ^ v8115)
  t400 = (v8144 * v8111)
  t401 = (v8151 ^ v8055)
  t402 = concat(extract<63:8>(v8049), 0x0)
  t403 = (v8166 * v8155)
  t404 = (v8172 ^ v8055)
  t405 = (v8174 ^ v8168)
  t406 = (v8188 * v8155)
  t407 = (v8194 - v8190)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2805)
  t493 = extract<55:48>(v2805)
  t494 = extract<47:40>(v2805)
  t495 = extract<39:32>(v2805)
  t496 = extract<31:24>(v2805)
  t497 = extract<23:16>(v2805)
  t498 = extract<15:8>(v2805)
  t499 = extract<31:0>(v2805)
  t500 = extract<63:56>(v2917)
  t501 = extract<55:48>(v2917)
  t502 = extract<47:40>(v2917)
  t503 = extract<39:32>(v2917)
  t504 = extract<63:56>(v2955)
  t505 = extract<55:48>(v2955)
  t506 = extract<47:40>(v2955)
  t507 = extract<39:32>(v2955)
  t508 = extract<31:24>(v2955)
  t509 = extract<23:16>(v2955)
  t510 = extract<15:8>(v2955)
  t511 = (v3182 - v3189)
  t512 = (extract<31:0>(v3221) & extract<31:0>(v3129))
  t513 = extract<63:56>(v3224)
  t514 = extract<55:48>(v3224)
  t515 = extract<47:40>(v3224)
  t516 = extract<39:32>(v3224)
  t517 = extract<31:24>(v3223)
  t518 = extract<23:16>(v3223)
  t519 = extract<15:8>(v3223)
  t520 = extract<63:56>(v3242)
  t521 = extract<55:48>(v3242)
  t522 = extract<47:40>(v3242)
  t523 = extract<39:32>(v3242)
  t524 = extract<31:24>(v3242)
  t525 = extract<23:16>(v3242)
  t526 = extract<15:8>(v3242)
  t527 = extract<63:56>(v3308)
  t528 = extract<55:48>(v3308)
  t529 = extract<47:40>(v3308)
  t530 = extract<39:32>(v3308)
  t531 = extract<31:24>(v3308)
  t532 = extract<23:16>(v3308)
  t533 = extract<15:8>(v3308)
  t534 = extract<63:56>(v3727)
  t535 = extract<55:48>(v3727)
  t536 = extract<47:40>(v3727)
  t537 = extract<39:32>(v3727)
  t538 = extract<31:24>(v3727)
  t539 = extract<23:16>(v3727)
  t540 = extract<15:8>(v3727)
  t541 = extract<63:56>(v3823)
  t542 = extract<55:48>(v3823)
  t543 = extract<47:40>(v3823)
  t544 = extract<39:32>(v3823)
  t545 = extract<31:24>(v3823)
  t546 = extract<23:16>(v3823)
  t547 = extract<15:8>(v3823)
  t548 = (v4021 - v4028)
  t549 = (((v3957 == 1) ? 0x1 : 0x0) & 0x1)
  t550 = zext<?>(v4089)
  t551 = (extract<31:0>(v4045) & v4090)
  t552 = extract<63:56>(v4094)
  t553 = extract<55:48>(v4094)
  t554 = extract<47:40>(v4094)
  t555 = extract<39:32>(v4094)
  t556 = extract<31:24>(v4093)
  t557 = extract<23:16>(v4093)
  t558 = extract<15:8>(v4093)
  t559 = extract<63:56>(v4047)
  t560 = extract<55:48>(v4047)
  t561 = extract<47:40>(v4047)
  t562 = extract<39:32>(v4047)
  t563 = extract<31:24>(v4047)
  t564 = extract<23:16>(v4047)
  t565 = extract<15:8>(v4047)
  t566 = (extract<31:0>(v4362) & 0x1)
  t567 = extract<63:56>(v4365)
  t568 = extract<55:48>(v4365)
  t569 = extract<47:40>(v4365)
  t570 = extract<39:32>(v4365)
  t571 = extract<31:24>(v4364)
  t572 = extract<23:16>(v4364)
  t573 = extract<15:8>(v4364)
  t574 = extract<63:56>(v4398)
  t575 = extract<55:48>(v4398)
  t576 = extract<47:40>(v4398)
  t577 = extract<39:32>(v4398)
  t578 = extract<31:24>(v4398)
  t579 = extract<23:16>(v4398)
  t580 = extract<15:8>(v4398)
  t581 = extract<63:56>(v4562)
  t582 = extract<55:48>(v4562)
  t583 = extract<47:40>(v4562)
  t584 = extract<39:32>(v4562)
  t585 = extract<31:24>(v4562)
  t586 = extract<23:16>(v4562)
  t587 = extract<15:8>(v4562)
  t588 = extract<63:56>(v4767)
  t589 = extract<55:48>(v4767)
  t590 = extract<47:40>(v4767)
  t591 = extract<39:32>(v4767)
  t592 = extract<31:24>(v4767)
  t593 = extract<23:16>(v4767)
  t594 = extract<15:8>(v4767)
  t595 = extract<63:56>(v4913)
  t596 = extract<55:48>(v4913)
  t597 = extract<47:40>(v4913)
  t598 = extract<39:32>(v4913)
  t599 = extract<31:24>(v4913)
  t600 = extract<23:16>(v4913)
  t601 = extract<15:8>(v4913)
  t602 = extract<63:56>(v5447)
  t603 = extract<55:48>(v5447)
  t604 = extract<47:40>(v5447)
  t605 = extract<39:32>(v5447)
  t606 = extract<31:24>(v5447)
  t607 = extract<23:16>(v5447)
  t608 = extract<15:8>(v5447)
  t609 = extract<31:0>(v5479)
  t610 = (v5481 & 0x9478a2)
  t611 = (v5484 + v5484)
  t612 = extract<31:0>((v5272 + v5501))
  t613 = (v5503 & 0x1fffffff)
  t614 = -(v5492)
  t615 = extract<31:0>((v5272 + v5517))
  t616 = (v5525 + 0x109478a2)
  t617 = (v5528 & 0x1fffffff)
  t618 = extract<63:56>(v5547)
  t619 = extract<55:48>(v5547)
  t620 = extract<47:40>(v5547)
  t621 = extract<39:32>(v5547)
  t622 = extract<31:24>(v5547)
  t623 = extract<23:16>(v5547)
  t624 = extract<15:8>(v5547)
  t625 = extract<31:0>(v5571)
  t626 = (v5578 & 0x150d2c41)
  t627 = (v5508 - 0x109478a2)
  t628 = (v5537 - v5508)
  t629 = extract<31:0>((v5604 + v5554))
  t630 = extract<31:0>((v5624 + v5626))
  t631 = (v5628 - v5581)
  t632 = (v5633 - extract<31:0>(v5621))
  t633 = (v5628 & 0x1fffffff)
  t634 = (v5642 & 0x1fffffff)
  t635 = extract<63:56>(v5685)
  t636 = extract<55:48>(v5685)
  t637 = extract<47:40>(v5685)
  t638 = extract<39:32>(v5685)
  t639 = extract<31:24>(v5685)
  t640 = extract<23:16>(v5685)
  t641 = extract<15:8>(v5685)
  t642 = extract<63:56>(v5705)
  t643 = extract<55:48>(v5705)
  t644 = extract<47:40>(v5705)
  t645 = extract<39:32>(v5705)
  t646 = extract<31:24>(v5705)
  t647 = extract<23:16>(v5705)
  t648 = extract<15:8>(v5705)
  t649 = (v5667 - 0xa869620)
  t650 = (v5623 & 0x1fffffff)
  t651 = (v5581 + extract<31:0>(v5621))
  t652 = -(v5763)
  t653 = (v5772 & 0x1fffffff)
  t654 = (v5675 - v5667)
  t655 = extract<63:56>(v5826)
  t656 = extract<55:48>(v5826)
  t657 = extract<47:40>(v5826)
  t658 = extract<39:32>(v5826)
  t659 = extract<31:24>(v5826)
  t660 = extract<23:16>(v5826)
  t661 = extract<15:8>(v5826)
  t662 = extract<63:56>(v5856)
  t663 = extract<55:48>(v5856)
  t664 = extract<47:40>(v5856)
  t665 = extract<39:32>(v5856)
  t666 = extract<31:24>(v5856)
  t667 = extract<23:16>(v5856)
  t668 = extract<15:8>(v5856)
  t669 = extract<63:56>(v5869)
  t670 = extract<55:48>(v5869)
  t671 = extract<47:40>(v5869)
  t672 = extract<39:32>(v5869)
  t673 = extract<31:24>(v5869)
  t674 = extract<23:16>(v5869)
  t675 = extract<15:8>(v5869)
  t676 = (((((((v5598 == 1) ? 0x1 : 0x0) & ((v5745 == 1) ? 0x1 : 0x0)) | ((v5732 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5685)) - (((((~(v5799) & ~(v5803)) == 1) ? 0x1 : 0x0) | ((((~(v5615) & ~(v5619)) == 1) ? 0x1 : 0x0) & ((v5786 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5705) & 0x3a))) + 0x1d)
  t677 = zext<?>(v5937)
  t678 = extract<63:56>(v5957)
  t679 = extract<55:48>(v5957)
  t680 = extract<47:40>(v5957)
  t681 = extract<39:32>(v5957)
  t682 = extract<31:24>(v5957)
  t683 = extract<23:16>(v5957)
  t684 = extract<15:8>(v5957)
  t685 = (extract<31:0>(v6293) & 0x83e215)
  t686 = (v6275 - v6268)
  t687 = (extract<31:0>(v6284) + zext<?>(v6310))
  t688 = (v6275 - v6325)
  t689 = (v6316 - (v6300 + zext<?>(v6334)))
  t690 = (v6340 + 0x141f10a)
  t691 = extract<63:56>(v6418)
  t692 = extract<55:48>(v6418)
  t693 = extract<47:40>(v6418)
  t694 = extract<39:32>(v6418)
  t695 = extract<31:24>(v6418)
  t696 = extract<23:16>(v6418)
  t697 = extract<15:8>(v6418)
  t698 = extract<63:56>(v6440)
  t699 = extract<55:48>(v6440)
  t700 = extract<47:40>(v6440)
  t701 = extract<39:32>(v6440)
  t702 = extract<31:24>(v6440)
  t703 = extract<23:16>(v6440)
  t704 = extract<15:8>(v6440)
  t705 = extract<31:0>(v6227)
  t706 = (v6461 & 0xee325fa)
  t707 = (v6464 + v6464)
  t708 = -(v6472)
  t709 = extract<31:0>((v6227 + v6482))
  t710 = (v6490 + 0xee325fa)
  t711 = extract<31:0>((v6227 + v6459))
  t712 = (v6502 & 0x1fffffff)
  t713 = (v6493 & 0x1fffffff)
  t714 = (extract<31:0>(v5571) & 0xfe04ef8)
  t715 = (v6505 - 0xee325fa)
  t716 = (v6513 - v6505)
  t717 = (extract<31:0>(v6580) + extract<31:0>(v6544))
  t718 = extract<31:0>((v6583 + v6591))
  t719 = (v6593 & 0x1fffffff)
  t720 = (v6593 - v6521)
  t721 = (v6606 - extract<31:0>(v6561))
  t722 = (0x1fffffff & v6615)
  t723 = (v6598 - 0x17f0277c)
  t724 = (v6582 & 0x1fffffff)
  t725 = (v6624 - v6598)
  t726 = extract<63:56>(v6696)
  t727 = extract<55:48>(v6696)
  t728 = extract<47:40>(v6696)
  t729 = extract<39:32>(v6696)
  t730 = extract<31:24>(v6696)
  t731 = extract<23:16>(v6696)
  t732 = extract<15:8>(v6696)
  t733 = extract<63:56>(v6217)
  t734 = extract<55:48>(v6217)
  t735 = extract<47:40>(v6217)
  t736 = extract<39:32>(v6217)
  t737 = extract<31:24>(v6217)
  t738 = extract<23:16>(v6217)
  t739 = extract<15:8>(v6217)
  t740 = (v6521 | extract<31:0>(v6561))
  t741 = -(v6724)
  t742 = (v6732 & 0x1fffffff)
  t743 = (((((((v6538 == 1) ? 0x1 : 0x0) & ((v6670 == 1) ? 0x1 : 0x0)) | ((v6657 == 1) ? 0x1 : 0x0)) + v5700) - ((((((~(v6555) & ~(v6559)) == 1) ? 0x1 : 0x0) & ((v6746 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6646) & 0x1f))) + 0x2f)
  t744 = zext<?>(v6805)
  t745 = extract<63:56>(v6954)
  t746 = extract<55:48>(v6954)
  t747 = extract<47:40>(v6954)
  t748 = extract<39:32>(v6954)
  t749 = extract<31:24>(v6954)
  t750 = extract<23:16>(v6954)
  t751 = extract<15:8>(v6954)
  t752 = (extract<31:0>(v7073) + zext<?>(v7082))
  t753 = extract<63:56>(v6891)
  t754 = extract<55:48>(v6891)
  t755 = extract<47:40>(v6891)
  t756 = extract<39:32>(v6891)
  t757 = extract<31:24>(v6891)
  t758 = extract<23:16>(v6891)
  t759 = extract<15:8>(v6891)
  t760 = extract<63:56>(v7161)
  t761 = extract<55:48>(v7161)
  t762 = extract<47:40>(v7161)
  t763 = extract<39:32>(v7161)
  t764 = extract<31:24>(v7161)
  t765 = extract<23:16>(v7161)
  t766 = extract<15:8>(v7161)
  t767 = extract<63:56>(v7224)
  t768 = extract<55:48>(v7224)
  t769 = extract<47:40>(v7224)
  t770 = extract<39:32>(v7224)
  t771 = extract<31:24>(v7224)
  t772 = extract<23:16>(v7224)
  t773 = extract<15:8>(v7224)
  t774 = extract<63:56>(v7243)
  t775 = extract<55:48>(v7243)
  t776 = extract<47:40>(v7243)
  t777 = extract<39:32>(v7243)
  t778 = extract<31:24>(v7243)
  t779 = extract<23:16>(v7243)
  t780 = extract<15:8>(v7243)
  t781 = extract<63:56>(v7379)
  t782 = extract<55:48>(v7379)
  t783 = extract<47:40>(v7379)
  t784 = extract<39:32>(v7379)
  t785 = extract<31:24>(v7379)
  t786 = extract<23:16>(v7379)
  t787 = extract<15:8>(v7379)
  t788 = extract<63:56>(v7508)
  t789 = extract<55:48>(v7508)
  t790 = extract<47:40>(v7508)
  t791 = extract<39:32>(v7508)
  t792 = extract<31:24>(v7508)
  t793 = extract<23:16>(v7508)
  t794 = extract<15:8>(v7508)
  t795 = extract<63:56>(v7723)
  t796 = extract<55:48>(v7723)
  t797 = extract<47:40>(v7723)
  t798 = extract<39:32>(v7723)
  t799 = extract<31:24>(v7723)
  t800 = extract<23:16>(v7723)
  t801 = extract<15:8>(v7723)
  t802 = extract<63:56>(v8019)
  t803 = extract<55:48>(v8019)
  t804 = extract<47:40>(v8019)
  t805 = extract<39:32>(v8019)
  t806 = extract<31:24>(v8019)
  t807 = extract<23:16>(v8019)
  t808 = extract<15:8>(v8019)
  t809 = extract<63:56>(v8049)
  t810 = extract<55:48>(v8049)
  t811 = extract<47:40>(v8049)
  t812 = extract<39:32>(v8049)
  t813 = extract<31:24>(v8049)
  t814 = extract<23:16>(v8049)
  t815 = extract<15:8>(v8049)
  t816 = extract<7:0>(v8190)
  t817 = (0x2 * extract<7:0>(v8190))
  t818 = (0x3 * extract<7:0>(v8190))
  t819 = (0x4 * extract<7:0>(v8190))
  t820 = (0x5 * extract<7:0>(v8190))
  t821 = (0x6 * extract<7:0>(v8190))
  t822 = (0x7 * extract<7:0>(v8190))
  t823 = (0x8 * extract<7:0>(v8190))
  t824 = (0x9 * extract<7:0>(v8190))
  t825 = (0xa * extract<7:0>(v8190))
  t826 = (0xb * extract<7:0>(v8190))
  t827 = (0xc * extract<7:0>(v8190))
  t828 = (0xd * extract<7:0>(v8190))
  t829 = (0xe * extract<7:0>(v8190))
  t830 = (0xf * extract<7:0>(v8190))
  t831 = (0x10 * extract<7:0>(v8190))
  t832 = (0x11 * extract<7:0>(v8190))
  t833 = (0x12 * extract<7:0>(v8190))
  t834 = (0x13 * extract<7:0>(v8190))
  t835 = (0x14 * extract<7:0>(v8190))
  t836 = (0x15 * extract<7:0>(v8190))
  t837 = (0x16 * extract<7:0>(v8190))
  t838 = (0x17 * extract<7:0>(v8190))
  t839 = (0x18 * extract<7:0>(v8190))
  t840 = (0x19 * extract<7:0>(v8190))
  t841 = (0x1a * extract<7:0>(v8190))
  t842 = (0x1b * extract<7:0>(v8190))
  t843 = (0x1c * extract<7:0>(v8190))
  t844 = (0x1d * extract<7:0>(v8190))
  t845 = (0x1e * extract<7:0>(v8190))
  t846 = (0x1f * extract<7:0>(v8190))
  t847 = (0x20 * extract<7:0>(v8190))
  t848 = (0x21 * extract<7:0>(v8190))
  t849 = (0x22 * extract<7:0>(v8190))
  t850 = (0x23 * extract<7:0>(v8190))
  t851 = (0x24 * extract<7:0>(v8190))
  t852 = (0x25 * extract<7:0>(v8190))
  t853 = (0x26 * extract<7:0>(v8190))
  t854 = (0x27 * extract<7:0>(v8190))
  t855 = (0x28 * extract<7:0>(v8190))
  t856 = (0x29 * extract<7:0>(v8190))
  t857 = (0x2a * extract<7:0>(v8190))
  t858 = (0x2b * extract<7:0>(v8190))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141df69cb: mov rax, qword ptr [r12]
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

    // 0x140cb7488: and eax, r15d
    rax = t120;

    // 0x140cb7496: mov rdx, rax
    rdx = v4365;

    // 0x140cb7499: or rdx, rcx
    rdx = t121;

    // 0x140cb74ab: mov rcx, rax
    rcx = v4416;

    // 0x140cb74ae: mov r12, qword ptr [rbp - 0x90]
    r12 = v3602;

    // 0x140cb74b5: or rcx, r12
    rcx = v4429;

    // 0x140cb74bf: mov rax, rcx
    rax = v4433;

    // 0x140cb74c2: mov r13, r11
    r13 = v3719;

    // 0x140cb74cc: or rax, r11
    rax = v4451;

    // 0x140cb74cf: or rax, rdx
    rax = t122;

    // 0x140cb74d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3224;

    // 0x140cb74d6: or rsi, rdx
    rsi = t123;

    // 0x140cb74d9: or rsi, rax
    rsi = t124;

    // 0x140cb74e6: imul rax, rsi
    rax = t125;

    // 0x140cb74f4: add rcx, rax
    rcx = t126;

    // 0x140cb74f7: mov r14, rcx
    r14 = v4504;

    // 0x140cb7531: mov r11, r8
    r11 = v3422;

    // 0x140cb7534: imul r14, qword ptr [r8 + 0x120]
    r14 = t127;

    // 0x140cb7543: imul rsi, rdx
    rsi = t128;

    // 0x140cb7547: sub r10, rsi
    r10 = t129;

    // 0x140cb754a: add rcx, r10
    rcx = t130;

    // 0x140cb754d: mov rdi, r10
    rdi = v4581;

    // 0x140cb7550: mov r10, qword ptr [rbp - 0x50]
    r10 = v3312;

    // 0x140cb7554: imul rcx, r10
    rcx = v4589;

    // 0x140cb757e: add rax, rdi
    rax = t131;

    // 0x140cb7581: sub rax, rcx
    rax = t132;

    // 0x140cb758e: add r14, rax
    r14 = t133;

    // 0x140cb7591: mov r8, qword ptr [rbp - 0x48]
    r8 = v3344;

    // 0x140cb7595: imul r14, r8
    r14 = v4662;

    // 0x140cb75bf: add rax, rdi
    rax = t134;

    // 0x140cb75c2: sub rax, rcx
    rax = t135;

    // 0x140cb75c5: sub rax, r14
    rax = t136;

    // 0x140cb75d2: add rdi, rax
    rdi = t137;

    // 0x140cb75dc: add rsi, rax
    rsi = t138;

    // 0x140cb75df: add rsi, rcx
    rsi = t139;

    // 0x140cb75e2: add rsi, r14
    rsi = t140;

    // 0x140cb75f6: mov r14, r9
    r14 = v2818;

    // 0x140cb7619: imul rcx, r10
    rcx = v4816;

    // 0x140cb763d: imul rdx, r8
    rdx = v4855;

    // 0x140cb7668: imul rdi, r15
    rdi = v4741;

    // 0x140cb7670: imul r10, r15
    r10 = v4905;

    // 0x140cb7674: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x140cb7692: mov rdi, rax
    rdi = v4963;

    // 0x140cb769f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2917;

    // 0x140cb76a3: xor rdx, rax
    rdx = t141;

    // 0x140cb76a6: imul rdx, rax
    rdx = t142;

    // 0x140cb76aa: mov rcx, rdx
    rcx = v4984;

    // 0x140cb76ad: shr rcx, 0x3c
    rcx = t143;

    // 0x140cb76b1: mov rsi, rdx
    rsi = v4984;

    // 0x140cb76b4: shr rsi, 0x20
    rsi = t144;

    // 0x140cb76b8: shr rsi, cl
    rsi = t145;

    // 0x140cb76c2: xor rsi, rdx
    rsi = t146;

    // 0x140cb76c5: imul rsi, rax
    rsi = t147;

    // 0x140cb76c9: xor rsi, qword ptr [rbp - 0x60]
    rsi = t148;

    // 0x140cb76d7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3382;

    // 0x140cb76de: xor rdx, rax
    rdx = v5050;

    // 0x140cb76e5: mov rcx, rdx
    rcx = v5061;

    // 0x140cb76ec: mov r9, rdx
    r9 = v5061;

    // 0x140cb7700: add rcx, rsi
    rcx = t149;

    // 0x140cb770e: imul rcx, qword ptr [rbp - 0x28]
    rcx = t150;

    // 0x140cb771d: sub rax, rcx
    rax = t151;

    // 0x140cb7720: imul rax, r12
    rax = v5124;

    // 0x140cb7724: add rax, rcx
    rax = t152;

    // 0x140cb7727: sub r9, rax
    r9 = t153;

    // 0x140cb7734: add rsi, r9
    rsi = t154;

    // 0x140cb773b: add rsi, rax
    rsi = v5136;

    // 0x140cb7748: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3727;

    // 0x140cb774f: xor rdx, rax
    rdx = t155;

    // 0x140cb7752: imul rdx, rax
    rdx = t156;

    // 0x140cb7756: mov rcx, rdx
    rcx = v5185;

    // 0x140cb7759: shr rcx, 0x3c
    rcx = t157;

    // 0x140cb775d: mov r9, rdx
    r9 = v5185;

    // 0x140cb7760: shr r9, 0x20
    r9 = t158;

    // 0x140cb7764: shr r9, cl
    r9 = t159;

    // 0x140cb7767: xor r9, rdx
    r9 = t160;

    // 0x140cb776a: imul r9, rax
    r9 = t161;

    // 0x140cb776e: xor r9, qword ptr [rbp - 0x40]
    r9 = t162;

    // 0x140cb777c: sub rdx, rsi
    rdx = t163;

    // 0x140cb777f: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5234;

    // 0x140cb7784: sub r9, rsi
    r9 = t164;

    // 0x140cb7787: sub r9, rdx
    r9 = t165;

    // 0x140cb7794: add rdi, r9
    rdi = t166;

    // 0x140cb7797: mov r8, qword ptr [rbp - 0x98]
    r8 = v4047;

    // 0x140cb779e: mov rax, r8
    rax = v5272;

    // 0x140cb77ab: xor rax, r10
    rax = t167;

    // 0x140cb77ae: imul rax, r10
    rax = t168;

    // 0x140cb77b2: mov rcx, rax
    rcx = v5285;

    // 0x140cb77b5: shr rcx, 0x3c
    rcx = t169;

    // 0x140cb77b9: mov r9, rax
    r9 = v5285;

    // 0x140cb77bc: shr r9, 0x20
    r9 = t170;

    // 0x140cb77c0: shr r9, cl
    r9 = t171;

    // 0x140cb77c3: xor r9, rax
    r9 = t172;

    // 0x140cb77c6: imul r9, r10
    r9 = t173;

    // 0x140cb77ca: xor r9, rbx
    r9 = t174;

    // 0x140cb77cd: imul rdi, qword ptr [rbp - 0x80]
    rdi = t175;

    // 0x140cb77d2: lea rax, [rdx + rdi]
    rax = t176;

    // 0x140cb77d6: add rax, rsi
    rax = t177;

    // 0x140cb77d9: sub r9, rsi
    r9 = t178;

    // 0x140cb77dc: sub r9, rdx
    r9 = t179;

    // 0x140cb77df: sub r9, rdi
    r9 = t180;

    // 0x140cb77ec: sub rcx, rax
    rcx = t181;

    // 0x140cb77ef: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5372;

    // 0x140cb77f4: sub r9, rcx
    r9 = t182;

    // 0x140cb7801: add rdx, r9
    rdx = t183;

    // 0x140cb7804: mov r10, r11
    r10 = v4560;

    // 0x140cb7807: mov rsi, qword ptr [r11]
    rsi = v2710;

    // 0x140cb780e: add rax, rsi
    rax = t184;

    // 0x140cb7811: add rax, rcx
    rax = t185;

    // 0x140cb781e: add rcx, rax
    rcx = t186;

    // 0x140cb7821: imul rdx, qword ptr [rbp - 0x20]
    rdx = t187;

    // 0x140cb7826: add rcx, rdx
    rcx = t188;

    // 0x140cb7835: mov rsi, r8
    rsi = v5272;

    // 0x140cb7838: mov eax, esi
    rax = t189;

    // 0x140cb783a: and eax, 0x9478a2
    rax = t190;

    // 0x140cb783f: add eax, eax
    rax = t191;

    // 0x140cb7846: lea edx, [r8 + rcx]
    rdx = t192;

    // 0x140cb7850: and edx, r12d
    rdx = t193;

    // 0x140cb7853: neg eax
    rax = t194;

    // 0x140cb7855: lea ebx, [r8 + rax]
    rbx = t195;

    // 0x140cb7859: add ebx, 0x109478a2
    rbx = t196;

    // 0x140cb785f: and ebx, r12d
    rbx = t197;

    // 0x140cb7862: mov rax, r8
    rax = v5272;

    // 0x140cb7865: shr rax, 0x1d
    rax = t198;

    // 0x140cb7869: mov rdi, rax
    rdi = v5547;

    // 0x140cb7873: mov r15, r8
    r15 = v5272;

    // 0x140cb7876: mov r14, r8
    r14 = v5272;

    // 0x140cb7879: shr r15, 0x1c
    r15 = t199;

    // 0x140cb787d: mov eax, r15d
    rax = t200;

    // 0x140cb7880: and eax, 0x150d2c41
    rax = t201;

    // 0x140cb7889: setb sil
    rsi = t202;

    // 0x140cb7892: seta r11b
    r11 = t203;

    // 0x140cb7896: lea r9d, [rsi + rdi]
    r9 = t204;

    // 0x140cb78a0: lea edx, [r9 + r8]
    rdx = t205;

    // 0x140cb78a4: mov ecx, edx
    rcx = t205;

    // 0x140cb78a6: sub edx, eax
    rdx = t206;

    // 0x140cb78a8: sub edx, r11d
    rdx = t207;

    // 0x140cb78ab: mov edi, edx
    rdi = t207;

    // 0x140cb78ad: shl rdx, 0x1d
    rdx = t208;

    // 0x140cb78b1: or rbx, rdx
    rbx = t209;

    // 0x140cb78b4: and ecx, r12d
    rcx = t210;

    // 0x140cb78b7: and edi, r12d
    rdi = t211;

    // 0x140cb78ba: mov r13, r14
    r13 = v5569;

    // 0x140cb78bd: shr r14, 0x3a
    r14 = t212;

    // 0x140cb78c8: mov rdx, r13
    rdx = v5683;

    // 0x140cb78cb: shr rdx, 0x39
    rdx = t213;

    // 0x140cb78d6: and dl, 0x3a
    rdx = t214;

    // 0x140cb78dc: setb r8b
    r8 = t215;

    // 0x140cb78e7: sete r9b
    r9 = t216;

    // 0x140cb78eb: and sil, r9b
    rsi = t217;

    // 0x140cb78ee: or sil, r8b
    rsi = t218;

    // 0x140cb78f1: add eax, r11d
    rax = t219;

    // 0x140cb78f4: neg eax
    rax = t220;

    // 0x140cb78fb: sete al
    rax = t221;

    // 0x140cb78fe: and r11b, al
    r11 = t222;

    // 0x140cb790a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3242;

    // 0x140cb790e: lea rdi, [rcx + rax]
    rdi = t223;

    // 0x140cb7912: mov rcx, r10
    rcx = v5402;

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
    rdi = t224;

    // 0x140cb7969: or dil, r11b
    rdi = t225;

    // 0x140cb796c: or dil, dl
    rdi = t226;

    // 0x140cb796f: add sil, r14b
    rsi = t227;

    // 0x140cb7972: sub sil, dil
    rsi = t228;

    // 0x140cb7975: add sil, 0x1d
    rsi = t229;

    // 0x140cb7979: movzx edx, sil
    rdx = t230;

    // 0x140cb797d: shl rdx, 0x3a
    rdx = t231;

    // 0x140cb798b: and rbx, rcx
    rbx = t232;

    // 0x140cb798e: or rbx, rdx
    rbx = t233;

    // 0x140cb79aa: sub rbx, rax
    rbx = t234;

    // 0x140cb79ad: imul rbx, qword ptr [rbp - 0x28]
    rbx = t235;

    // 0x140cb79b2: add rax, rbx
    rax = t236;

    // 0x140cb79b5: sub r9, rax
    r9 = t237;

    // 0x140cb79b8: imul r9, qword ptr [rbp - 0x90]
    r9 = v6015;

    // 0x140cb79c0: add rbx, r9
    rbx = t238;

    // 0x140cb79c3: neg rbx
    rbx = t239;

    // 0x140cb79c6: mov rdi, rbx
    rdi = v6035;

    // 0x140cb79d1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2792;

    // 0x140cb79d8: sub r8, rax
    r8 = t240;

    // 0x140cb79db: add r8, rcx
    r8 = t241;

    // 0x140cb79de: sub r8, r9
    r8 = t242;

    // 0x140cb79e1: sub r8, rdi
    r8 = v6067;

    // 0x140cb79ee: add r8, rcx
    r8 = t243;

    // 0x140cb79f1: imul r8, qword ptr [rbp - 0x78]
    r8 = v6085;

    // 0x140cb79f6: sub r13, rax
    r13 = t244;

    // 0x140cb79f9: sub r13, r9
    r13 = t245;

    // 0x140cb79fc: sub r13, rdi
    r13 = v6105;

    // 0x140cb79ff: add rdi, r8
    rdi = v6093;

    // 0x140cb7a02: sub r13, r8
    r13 = t246;

    // 0x140cb7a05: add r9, rax
    r9 = t247;

    // 0x140cb7a08: sub rbx, rdi
    rbx = t248;

    // 0x140cb7a0b: add r9, rdi
    r9 = t249;

    // 0x140cb7a0e: mov rax, rbx
    rax = v6145;

    // 0x140cb7a11: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4094;

    // 0x140cb7a15: imul rax, rcx
    rax = t250;

    // 0x140cb7a19: sub r13, rax
    r13 = t251;

    // 0x140cb7a1c: sub rbx, rax
    rbx = t252;

    // 0x140cb7a1f: add r9, rax
    r9 = t253;

    // 0x140cb7a22: imul r13, qword ptr [rbp - 0x30]
    r13 = v6169;

    // 0x140cb7a27: sub rbx, r13
    rbx = t254;

    // 0x140cb7a2a: add r9, r13
    r9 = t255;

    // 0x140cb7a2d: imul rbx, qword ptr [rbp - 0x20]
    rbx = t256;

    // 0x140cb7a32: add r9, rbx
    r9 = t257;

    // 0x140cb7a3f: mov r11, qword ptr [rbp - 0x98]
    r11 = v4047;

    // 0x140cb7a46: and rdx, r11
    rdx = t258;

    // 0x140cb7a49: add rdx, rdx
    rdx = t259;

    // 0x140cb7a56: add rax, r11
    rax = t260;

    // 0x140cb7a59: mov rdi, rax
    rdi = v6246;

    // 0x140cb7a5c: sub rax, rdx
    rax = t261;

    // 0x140cb7a69: mov rdx, r11
    rdx = v6227;

    // 0x140cb7a6c: and rdx, rsi
    rdx = t262;

    // 0x140cb7a6f: and rdi, rsi
    rdi = t263;

    // 0x140cb7a72: mov r14, r11
    r14 = v6227;

    // 0x140cb7a75: shr r14, 0x27
    r14 = t264;

    // 0x140cb7a79: mov r8, r11
    r8 = v6227;

    // 0x140cb7a7c: shr r8, 0x26
    r8 = t265;

    // 0x140cb7a80: and r8d, 0x83e215
    r8 = t266;

    // 0x140cb7a8a: adc r14d, 0
    r14 = t267;

    // 0x140cb7a8e: and rax, rsi
    rax = t268;

    // 0x140cb7a94: sbb r14d, r8d
    r14 = t269;

    // 0x140cb7a97: add r14d, 0x141f10a
    r14 = t270;

    // 0x140cb7a9e: shl r14, 0x27
    r14 = t271;

    // 0x140cb7aa2: or r14, rax
    r14 = t272;

    // 0x140cb7aa5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5826;

    // 0x140cb7aa9: sub rdx, r14
    rdx = t273;

    // 0x140cb7ab7: mov rax, qword ptr [rbp - 0x88]
    rax = v4622;

    // 0x140cb7abe: or rax, rbx
    rax = v6395;

    // 0x140cb7ac1: or rax, rcx
    rax = v6163;

    // 0x140cb7ac4: or rax, qword ptr [rbp - 0xb0]
    rax = t274;

    // 0x140cb7ad2: imul rdx, rax
    rdx = t275;

    // 0x140cb7ad6: add rdx, r14
    rdx = t276;

    // 0x140cb7ae2: mov edx, r11d
    rdx = t277;

    // 0x140cb7ae5: and edx, eax
    rdx = t278;

    // 0x140cb7ae7: add edx, edx
    rdx = t279;

    // 0x140cb7ae9: neg edx
    rdx = t280;

    // 0x140cb7aeb: lea r8d, [r11 + rdx]
    r8 = t281;

    // 0x140cb7aef: add r8d, 0xee325fa
    r8 = t282;

    // 0x140cb7af6: lea edx, [r11 + rax]
    rdx = t283;

    // 0x140cb7afa: and edx, r12d
    rdx = t284;

    // 0x140cb7afd: and r8d, r12d
    r8 = t285;

    // 0x140cb7b00: and r15d, 0xfe04ef8
    r15 = t286;

    // 0x140cb7b0c: setb r13b
    r13 = t287;

    // 0x140cb7b15: seta cl
    rcx = t288;

    // 0x140cb7b18: mov rax, qword ptr [rbp - 0x110]
    rax = v4767;

    // 0x140cb7b1f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4913;

    // 0x140cb7b23: mov r11, qword ptr [rbp - 0x48]
    r11 = v5013;

    // 0x140cb7b2b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5547;

    // 0x140cb7b32: add edi, r13d
    rdi = t289;

    // 0x140cb7b3b: lea eax, [rdi + r11]
    rax = t290;

    // 0x140cb7b3f: mov edx, eax
    rdx = t290;

    // 0x140cb7b41: and edx, r12d
    rdx = t291;

    // 0x140cb7b44: sub eax, r15d
    rax = t292;

    // 0x140cb7b47: sub eax, ecx
    rax = t293;

    // 0x140cb7b49: and r12d, eax
    r12 = t294;

    // 0x140cb7b4c: shl rax, 0x1d
    rax = t295;

    // 0x140cb7b50: or r8, rax
    r8 = t296;

    // 0x140cb7b53: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5705;

    // 0x140cb7b5a: and sil, 0x1f
    rsi = t297;

    // 0x140cb7b61: setb al
    rax = t298;

    // 0x140cb7b6a: sete r11b
    r11 = t299;

    // 0x140cb7b6e: and r13b, r11b
    r13 = t300;

    // 0x140cb7b71: or r13b, al
    r13 = t301;

    // 0x140cb7b77: mov rax, qword ptr [rbp - 0x18]
    rax = v5447;

    // 0x140cb7b7b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5402;

    // 0x140cb7b89: seta al
    rax = t302;

    // 0x140cb7b8c: or r15d, ecx
    r15 = t303;

    // 0x140cb7b8f: neg r15d
    r15 = t304;

    // 0x140cb7b99: sete dl
    rdx = t305;

    // 0x140cb7b9c: and cl, dl
    rcx = t306;

    // 0x140cb7b9e: or cl, al
    rcx = t307;

    // 0x140cb7ba0: add cl, sil
    rcx = t308;

    // 0x140cb7ba3: add r13b, byte ptr [rbp - 0xe0]
    r13 = t309;

    // 0x140cb7baa: sub r13b, cl
    r13 = t310;

    // 0x140cb7bb7: and r8, rax
    r8 = t311;

    // 0x140cb7bba: add r13b, 0x2f
    r13 = t312;

    // 0x140cb7bbe: movzx eax, r13b
    rax = t313;

    // 0x140cb7bc2: shl rax, 0x3a
    rax = t314;

    // 0x140cb7bc6: or r8, rax
    r8 = t315;

    // 0x140cb7bc9: mov rax, qword ptr [rbp - 0x118]
    rax = v4693;

    // 0x140cb7bd0: or rax, rbx
    rax = v6395;

    // 0x140cb7bd3: or rax, qword ptr [rbp - 0x20]
    rax = v4365;

    // 0x140cb7bd7: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5839;

    // 0x140cb7bde: mov rcx, r15
    rcx = v6839;

    // 0x140cb7be1: sub rcx, r8
    rcx = t316;

    // 0x140cb7be4: imul rcx, rax
    rcx = t317;

    // 0x140cb7be8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3382;

    // 0x140cb7bef: mov rax, r11
    rax = v6855;

    // 0x140cb7bfa: mov rdx, r10
    rdx = v5852;

    // 0x140cb7bfd: shr r10, 0x22
    r10 = t318;

    // 0x140cb7c05: add r10, rax
    r10 = v6866;

    // 0x140cb7c08: add rcx, r8
    rcx = t319;

    // 0x140cb7c15: and rdx, rax
    rdx = t320;

    // 0x140cb7c1b: mov r13, r11
    r13 = v6855;

    // 0x140cb7c21: mov rbx, r10
    rbx = v6883;

    // 0x140cb7c2c: add rbx, rax
    rbx = v6917;

    // 0x140cb7c32: mov rax, qword ptr [rbp - 0x10]
    rax = v6440;

    // 0x140cb7c36: mov r11, rdi
    r11 = v6698;

    // 0x140cb7c3d: mov rdi, rbx
    rdi = v6938;

    // 0x140cb7c40: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3727;

    // 0x140cb7c4a: add rdi, rdi
    rdi = v6973;

    // 0x140cb7c4d: lea rax, [rbx + r12]
    rax = v6971;

    // 0x140cb7c51: mov rdx, rax
    rdx = v6988;

    // 0x140cb7c54: sub rax, rdi
    rax = v6988;

    // 0x140cb7c5b: mov rdi, rbx
    rdi = v6938;

    // 0x140cb7c69: mov rdi, r12
    rdi = v6971;

    // 0x140cb7c6c: shr rdi, 0x26
    rdi = t321;

    // 0x140cb7c70: mov r9, rbx
    r9 = v6938;

    // 0x140cb7c86: and rdx, rsi
    rdx = t322;

    // 0x140cb7c89: mov rdi, r12
    rdi = v6971;

    // 0x140cb7c8c: shr rdi, 0x27
    rdi = t323;

    // 0x140cb7c93: adc r10d, edi
    r10 = t324;

    // 0x140cb7c96: and rax, rsi
    rax = t325;

    // 0x140cb7c9c: sbb r10d, ebx
    r10 = t324;

    // 0x140cb7ca3: shl r10, 0x27
    r10 = t326;

    // 0x140cb7ca7: or r10, rax
    r10 = t327;

    // 0x140cb7caa: mov rax, r13
    rax = v6915;

    // 0x140cb7cad: sub rax, r10
    rax = t328;

    // 0x140cb7cb0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6418;

    // 0x140cb7cb7: imul rax, rsi
    rax = t329;

    // 0x140cb7cbb: add rax, r10
    rax = t330;

    // 0x140cb7cc5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5977;

    // 0x140cb7cd0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5856;

    // 0x140cb7cd7: sub rcx, rdx
    rcx = t331;

    // 0x140cb7ce4: add rax, rcx
    rax = t332;

    // 0x140cb7ce7: imul rax, rsi
    rax = t333;

    // 0x140cb7cf8: add rdx, rax
    rdx = t334;

    // 0x140cb7d02: mov rax, qword ptr [rbp - 0x120]
    rax = v4562;

    // 0x140cb7d10: mov rsi, r11
    rsi = v6956;

    // 0x140cb7d13: mov rax, qword ptr [rbp - 0x140]
    rax = v2993;

    // 0x140cb7d1a: or rax, qword ptr [rbp - 0x128]
    rax = t335;

    // 0x140cb7d21: or rax, qword ptr [rbp - 0x138]
    rax = t336;

    // 0x140cb7d28: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3719;

    // 0x140cb7d2f: or rax, rbx
    rax = v7267;

    // 0x140cb7d32: mov r9, qword ptr [rbp - 0x130]
    r9 = v3206;

    // 0x140cb7d39: mov r11, qword ptr [rbp - 0x80]
    r11 = v4094;

    // 0x140cb7d3d: or r9, r11
    r9 = t337;

    // 0x140cb7d40: or r9, rax
    r9 = t338;

    // 0x140cb7d46: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2805;

    // 0x140cb7d4d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5957;

    // 0x140cb7d51: sub rdi, rdx
    rdi = t339;

    // 0x140cb7d54: imul r9, rdi
    r9 = t340;

    // 0x140cb7d58: mov rcx, rax
    rcx = v7301;

    // 0x140cb7d5b: sub rcx, rdx
    rcx = t341;

    // 0x140cb7d5e: add rdx, r9
    rdx = t342;

    // 0x140cb7d61: sub rcx, r9
    rcx = t343;

    // 0x140cb7d64: sub rdi, r9
    rdi = t344;

    // 0x140cb7d67: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7337;

    // 0x140cb7d6c: add rdx, rcx
    rdx = t345;

    // 0x140cb7d6f: sub rdi, rcx
    rdi = t346;

    // 0x140cb7d72: mov r13, qword ptr [rbp - 0x20]
    r13 = v4365;

    // 0x140cb7d76: imul rdi, r13
    rdi = t347;

    // 0x140cb7d7a: add rdi, rdx
    rdi = t348;

    // 0x140cb7d7d: mov r9, rsi
    r9 = v7256;

    // 0x140cb7d87: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6382;

    // 0x140cb7d8e: sub r12, rax
    r12 = v6971;

    // 0x140cb7d91: sub r14, rax
    r14 = v6365;

    // 0x140cb7d9a: mov rdi, rbx
    rdi = v7274;

    // 0x140cb7d9d: or rcx, rbx
    rcx = v7274;

    // 0x140cb7da4: add rax, rcx
    rax = v7443;

    // 0x140cb7da7: sub r14, rcx
    r14 = v7417;

    // 0x140cb7daa: sub r12, rcx
    r12 = v7409;

    // 0x140cb7dad: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4416;

    // 0x140cb7db1: imul r14, rbx
    r14 = v7455;

    // 0x140cb7db5: add rax, r14
    rax = v7473;

    // 0x140cb7db8: mov rcx, r12
    rcx = v7463;

    // 0x140cb7dbb: sub rcx, r14
    rcx = t349;

    // 0x140cb7dbe: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4398;

    // 0x140cb7dc5: or rsi, r11
    rsi = t350;

    // 0x140cb7dc8: imul rcx, rsi
    rcx = t351;

    // 0x140cb7dcc: add rcx, rax
    rcx = t352;

    // 0x140cb7dd6: mov r12, r9
    r12 = v7387;

    // 0x140cb7dd9: mov rax, qword ptr [rbp - 0x58]
    rax = v5869;

    // 0x140cb7ddd: mov r14, qword ptr [rbp - 0x100]
    r14 = v5884;

    // 0x140cb7de4: sub r14, rax
    r14 = t353;

    // 0x140cb7de7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3224;

    // 0x140cb7deb: imul r14, rcx
    r14 = t354;

    // 0x140cb7def: add rax, r14
    rax = t355;

    // 0x140cb7df2: sub r15, rax
    r15 = t356;

    // 0x140cb7df5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3602;

    // 0x140cb7dfc: imul r15, rsi
    r15 = v7555;

    // 0x140cb7e00: add r14, r15
    r14 = t357;

    // 0x140cb7e03: add r15, rax
    r15 = t358;

    // 0x140cb7e06: neg r14
    r14 = t359;

    // 0x140cb7e09: mov rax, r14
    rax = v7585;

    // 0x140cb7e10: sub r10, r15
    r10 = t360;

    // 0x140cb7e13: sub r10, rax
    r10 = v7599;

    // 0x140cb7e16: imul r10, rbx
    r10 = v7607;

    // 0x140cb7e1a: sub r8, r15
    r8 = t361;

    // 0x140cb7e1d: sub r8, rax
    r8 = v7619;

    // 0x140cb7e20: add rax, r10
    rax = v7615;

    // 0x140cb7e23: sub r8, r10
    r8 = t362;

    // 0x140cb7e26: sub r14, rax
    r14 = t363;

    // 0x140cb7e29: add r15, rax
    r15 = t364;

    // 0x140cb7e2c: mov rax, r14
    rax = v7651;

    // 0x140cb7e2f: imul rax, r11
    rax = t365;

    // 0x140cb7e33: sub r8, rax
    r8 = t366;

    // 0x140cb7e36: sub r14, rax
    r14 = t367;

    // 0x140cb7e39: add r15, rax
    r15 = t368;

    // 0x140cb7e3c: mov r10, qword ptr [rbp - 0x30]
    r10 = v4383;

    // 0x140cb7e40: imul r8, r10
    r8 = v7673;

    // 0x140cb7e44: sub r14, r8
    r14 = t369;

    // 0x140cb7e47: add r15, r8
    r15 = t370;

    // 0x140cb7e4a: imul r14, r13
    r14 = t371;

    // 0x140cb7e4e: add r15, r14
    r15 = t372;

    // 0x140cb7e77: imul rax, rcx
    rax = t373;

    // 0x140cb7e85: imul rdx, rcx
    rdx = t374;

    // 0x140cb7e93: add rcx, rdx
    rcx = t375;

    // 0x140cb7e96: imul rcx, rsi
    rcx = v7777;

    // 0x140cb7e9a: sub rdx, rcx
    rdx = t376;

    // 0x140cb7ea7: add rsi, rdx
    rsi = t377;

    // 0x140cb7eae: sub rdx, rsi
    rdx = v7789;

    // 0x140cb7ebb: add rdi, rdx
    rdi = t378;

    // 0x140cb7ebe: imul rdi, rbx
    rdi = v7821;

    // 0x140cb7ec2: sub rdx, rdi
    rdx = t379;

    // 0x140cb7ecf: add r8, rdx
    r8 = t380;

    // 0x140cb7ed2: imul r8, r11
    r8 = t381;

    // 0x140cb7ed6: sub rdx, r8
    rdx = t382;

    // 0x140cb7ee3: add r9, rdx
    r9 = t383;

    // 0x140cb7ee6: imul r9, r10
    r9 = v7865;

    // 0x140cb7eea: sub rdx, r9
    rdx = t384;

    // 0x140cb7ef7: add r10, rdx
    r10 = t385;

    // 0x140cb7efa: imul r10, r13
    r10 = t386;

    // 0x140cb7efe: add rax, qword ptr [rbp - 0x70]
    rax = t387;

    // 0x140cb7f02: add rax, rcx
    rax = t388;

    // 0x140cb7f05: add rax, rsi
    rax = v7907;

    // 0x140cb7f08: add rax, rdi
    rax = t389;

    // 0x140cb7f0b: add rax, r8
    rax = t390;

    // 0x140cb7f0e: add rax, r9
    rax = t391;

    // 0x140cb7f11: add rax, r10
    rax = t392;

    // 0x140cb7f1e: add rcx, rax
    rcx = t393;

    // 0x140cb7f21: add rcx, qword ptr [rbp - 0x18]
    rcx = t394;

    // 0x140cb7f2c: pop rbp
    rbp = v2057;

    // 0x14040b0a6: mov rsp, r12
    rsp = v7527;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6217;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6954;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6891;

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
    rax = v7161;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7224;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7243;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7379;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7508;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7723;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7999;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v8055;

    // 0x14000fc5a: imul r9, r8
    r9 = t395;

    // 0x14000fc5e: mov r10, r9
    r10 = v8115;

    // 0x14000fc61: shr r10, 0x20
    r10 = t396;

    // 0x14000fc65: mov rcx, r9
    rcx = v8115;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t397;

    // 0x14000fc6c: shr r10, cl
    r10 = t398;

    // 0x14000fc6f: xor r10, r9
    r10 = t399;

    // 0x14000fc72: imul r10, r8
    r10 = t400;

    // 0x14000fc76: xor r10, rdx
    r10 = t401;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t402;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t403;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t404;

    // 0x14000fca0: xor rcx, rax
    rcx = t405;

    // 0x14000fcad: imul rax, r10
    rax = t406;

    // 0x14000fcb8: sub rdx, rax
    rdx = t407;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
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
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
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
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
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
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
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
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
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
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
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
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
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
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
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
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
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

    // 0x1403bfa87: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141df69dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141df69ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cb6f4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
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
    *(uint8_t*)0x7fff001fecef = t492;
    *(uint8_t*)0x7fff001fecee = t493;
    *(uint8_t*)0x7fff001feced = t494;
    *(uint8_t*)0x7fff001fecec = t495;
    *(uint8_t*)0x7fff001feceb = t496;
    *(uint8_t*)0x7fff001fecea = t497;
    *(uint8_t*)0x7fff001fece9 = t498;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x140cb6fa6: mov ecx, ecx
    *(bytes<0>*)<sym> = t499;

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
    *(uint8_t*)0x7fff001fee1f = t500;
    *(uint8_t*)0x7fff001fee1e = t501;
    *(uint8_t*)0x7fff001fee1d = t502;
    *(uint8_t*)0x7fff001fee1c = t503;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x140cb7058: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t504;
    *(uint8_t*)0x7fff001fedd6 = t505;
    *(uint8_t*)0x7fff001fedd5 = t506;
    *(uint8_t*)0x7fff001fedd4 = t507;
    *(uint8_t*)0x7fff001fedd3 = t508;
    *(uint8_t*)0x7fff001fedd2 = t509;
    *(uint8_t*)0x7fff001fedd1 = t510;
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
    *(bytes<0>*)<sym> = t511;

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
    *(bytes<0>*)<sym> = t512;

    // 0x140cb70cf: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t513;
    *(uint8_t*)0x7fff001fee0e = t514;
    *(uint8_t*)0x7fff001fee0d = t515;
    *(uint8_t*)0x7fff001fee0c = t516;
    *(uint8_t*)0x7fff001fee0b = t517;
    *(uint8_t*)0x7fff001fee0a = t518;
    *(uint8_t*)0x7fff001fee09 = t519;
    *(uint64_t*)0x7fff001fee08 = v3224;

    // 0x140cb70d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t520;
    *(uint8_t*)0x7fff001fee26 = t521;
    *(uint8_t*)0x7fff001fee25 = t522;
    *(uint8_t*)0x7fff001fee24 = t523;
    *(uint8_t*)0x7fff001fee23 = t524;
    *(uint8_t*)0x7fff001fee22 = t525;
    *(uint8_t*)0x7fff001fee21 = t526;
    *(uint64_t*)0x7fff001fee20 = v3242;

    // 0x140cb70e5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x898be976253ffa93;

    // 0x140cb70e8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cb70f8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x898be976253ffa94;

    // 0x140cb7112: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t527;
    *(uint8_t*)0x7fff001fedce = t528;
    *(uint8_t*)0x7fff001fedcd = t529;
    *(uint8_t*)0x7fff001fedcc = t530;
    *(uint8_t*)0x7fff001fedcb = t531;
    *(uint8_t*)0x7fff001fedca = t532;
    *(uint8_t*)0x7fff001fedc9 = t533;
    *(uint64_t*)0x7fff001fedc8 = v3308;

    // 0x140cb7122: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5f42a0e569ecd282;

    // 0x140cb7137: cmp r9, rax
    *(bytes<0>*)<sym> = 0x13df8584daecb6aa;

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
    *(uint8_t*)0x7fff001fed8f = t534;
    *(uint8_t*)0x7fff001fed8e = t535;
    *(uint8_t*)0x7fff001fed8d = t536;
    *(uint8_t*)0x7fff001fed8c = t537;
    *(uint8_t*)0x7fff001fed8b = t538;
    *(uint8_t*)0x7fff001fed8a = t539;
    *(uint8_t*)0x7fff001fed89 = t540;
    *(uint64_t*)0x7fff001fed88 = v3727;

    // 0x140cb730e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t541;
    *(uint8_t*)0x7fff001fedf6 = t542;
    *(uint8_t*)0x7fff001fedf5 = t543;
    *(uint8_t*)0x7fff001fedf4 = t544;
    *(uint8_t*)0x7fff001fedf3 = t545;
    *(uint8_t*)0x7fff001fedf2 = t546;
    *(uint8_t*)0x7fff001fedf1 = t547;
    *(uint64_t*)0x7fff001fedf0 = v3823;

    // 0x140cb731f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3344;

    // 0x140cb7371: cmp r12, rax
    *(bytes<0>*)<sym> = t548;

    // 0x140cb73a4: movzx ecx, r15b
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x140cb73a8: and esi, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x140cb73aa: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t552;
    *(uint8_t*)0x7fff001fedb6 = t553;
    *(uint8_t*)0x7fff001fedb5 = t554;
    *(uint8_t*)0x7fff001fedb4 = t555;
    *(uint8_t*)0x7fff001fedb3 = t556;
    *(uint8_t*)0x7fff001fedb2 = t557;
    *(uint8_t*)0x7fff001fedb1 = t558;
    *(uint64_t*)0x7fff001fedb0 = v4094;

    // 0x140cb73fe: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t559;
    *(uint8_t*)0x7fff001fed9e = t560;
    *(uint8_t*)0x7fff001fed9d = t561;
    *(uint8_t*)0x7fff001fed9c = t562;
    *(uint8_t*)0x7fff001fed9b = t563;
    *(uint8_t*)0x7fff001fed9a = t564;
    *(uint8_t*)0x7fff001fed99 = t565;
    *(uint64_t*)0x7fff001fed98 = v4047;

    // 0x140cb7488: and eax, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x140cb748b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t567;
    *(uint8_t*)0x7fff001fee16 = t568;
    *(uint8_t*)0x7fff001fee15 = t569;
    *(uint8_t*)0x7fff001fee14 = t570;
    *(uint8_t*)0x7fff001fee13 = t571;
    *(uint8_t*)0x7fff001fee12 = t572;
    *(uint8_t*)0x7fff001fee11 = t573;
    *(uint64_t*)0x7fff001fee10 = v4365;

    // 0x140cb7492: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4383;

    // 0x140cb749c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t574;
    *(uint8_t*)0x7fff001fed86 = t575;
    *(uint8_t*)0x7fff001fed85 = t576;
    *(uint8_t*)0x7fff001fed84 = t577;
    *(uint8_t*)0x7fff001fed83 = t578;
    *(uint8_t*)0x7fff001fed82 = t579;
    *(uint8_t*)0x7fff001fed81 = t580;
    *(uint64_t*)0x7fff001fed80 = v4398;

    // 0x140cb74a7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4416;

    // 0x140cb74b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4433;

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
    *(uint8_t*)0x7fff001fed17 = t581;
    *(uint8_t*)0x7fff001fed16 = t582;
    *(uint8_t*)0x7fff001fed15 = t583;
    *(uint8_t*)0x7fff001fed14 = t584;
    *(uint8_t*)0x7fff001fed13 = t585;
    *(uint8_t*)0x7fff001fed12 = t586;
    *(uint8_t*)0x7fff001fed11 = t587;
    *(uint64_t*)0x7fff001fed10 = v4562;

    // 0x140cb7564: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5f42a0e569ecd281;

    // 0x140cb756a: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4622;

    // 0x140cb75a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x13df8584daecb6a9;

    // 0x140cb75ab: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4693;

    // 0x140cb75e5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t588;
    *(uint8_t*)0x7fff001fed26 = t589;
    *(uint8_t*)0x7fff001fed25 = t590;
    *(uint8_t*)0x7fff001fed24 = t591;
    *(uint8_t*)0x7fff001fed23 = t592;
    *(uint8_t*)0x7fff001fed22 = t593;
    *(uint8_t*)0x7fff001fed21 = t594;
    *(uint64_t*)0x7fff001fed20 = v4767;

    // 0x140cb764e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xd7;
    *(uint8_t*)0x7fff001fed66 = 0xd6;
    *(uint8_t*)0x7fff001fed65 = 0xbf;
    *(uint8_t*)0x7fff001fed64 = 0x35;
    *(uint8_t*)0x7fff001fed63 = 0x50;
    *(uint8_t*)0x7fff001fed62 = 0x6d;
    *(uint8_t*)0x7fff001fed61 = 0xb3;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140cb766c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t595;
    *(uint8_t*)0x7fff001fede6 = t596;
    *(uint8_t*)0x7fff001fede5 = t597;
    *(uint8_t*)0x7fff001fede4 = t598;
    *(uint8_t*)0x7fff001fede3 = t599;
    *(uint8_t*)0x7fff001fede2 = t600;
    *(uint8_t*)0x7fff001fede1 = t601;
    *(uint64_t*)0x7fff001fede0 = v4913;

    // 0x140cb767b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4932;

    // 0x140cb76be: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
    *(uint64_t*)0x7fff001fede8 = v5013;

    // 0x140cb780a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x4e;
    *(uint8_t*)0x7fff001fedd6 = 0xf3;
    *(uint8_t*)0x7fff001fedd5 = 0xfa;
    *(uint8_t*)0x7fff001fedd4 = 0x32;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0xe7;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v5404;

    // 0x140cb7829: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t602;
    *(uint8_t*)0x7fff001fee1e = t603;
    *(uint8_t*)0x7fff001fee1d = t604;
    *(uint8_t*)0x7fff001fee1c = t605;
    *(uint8_t*)0x7fff001fee1b = t606;
    *(uint8_t*)0x7fff001fee1a = t607;
    *(uint8_t*)0x7fff001fee19 = t608;
    *(uint64_t*)0x7fff001fee18 = v5447;

    // 0x140cb7838: mov eax, esi
    *(bytes<0>*)<sym> = t609;

    // 0x140cb783a: and eax, 0x9478a2
    *(bytes<0>*)<sym> = t610;

    // 0x140cb783f: add eax, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140cb7846: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t612;

    // 0x140cb7850: and edx, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x140cb7853: neg eax
    *(bytes<0>*)<sym> = t614;

    // 0x140cb7855: lea ebx, [r8 + rax]
    *(bytes<0>*)<sym> = t615;

    // 0x140cb7859: add ebx, 0x109478a2
    *(bytes<0>*)<sym> = t616;

    // 0x140cb785f: and ebx, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x140cb786c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t618;
    *(uint8_t*)0x7fff001fed46 = t619;
    *(uint8_t*)0x7fff001fed45 = t620;
    *(uint8_t*)0x7fff001fed44 = t621;
    *(uint8_t*)0x7fff001fed43 = t622;
    *(uint8_t*)0x7fff001fed42 = t623;
    *(uint8_t*)0x7fff001fed41 = t624;
    *(uint64_t*)0x7fff001fed40 = v5547;

    // 0x140cb787d: mov eax, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x140cb7880: and eax, 0x150d2c41
    *(bytes<0>*)<sym> = t626;

    // 0x140cb7887: cmp edx, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x140cb7890: cmp ebx, edx
    *(bytes<0>*)<sym> = t628;

    // 0x140cb7896: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t629;

    // 0x140cb78a0: lea edx, [r9 + r8]
    *(bytes<0>*)<sym> = t630;

    // 0x140cb78a6: sub edx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x140cb78a8: sub edx, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x140cb78b4: and ecx, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x140cb78b7: and edi, r12d
    *(bytes<0>*)<sym> = t634;

    // 0x140cb78c1: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t635;
    *(uint8_t*)0x7fff001fed56 = t636;
    *(uint8_t*)0x7fff001fed55 = t637;
    *(uint8_t*)0x7fff001fed54 = t638;
    *(uint8_t*)0x7fff001fed53 = t639;
    *(uint8_t*)0x7fff001fed52 = t640;
    *(uint8_t*)0x7fff001fed51 = t641;
    *(uint64_t*)0x7fff001fed50 = v5685;

    // 0x140cb78cf: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t642;
    *(uint8_t*)0x7fff001fed4e = t643;
    *(uint8_t*)0x7fff001fed4d = t644;
    *(uint8_t*)0x7fff001fed4c = t645;
    *(uint8_t*)0x7fff001fed4b = t646;
    *(uint8_t*)0x7fff001fed4a = t647;
    *(uint8_t*)0x7fff001fed49 = t648;
    *(uint64_t*)0x7fff001fed48 = v5705;

    // 0x140cb78d9: cmp ecx, r8d
    *(bytes<0>*)<sym> = t649;

    // 0x140cb78e0: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t650;

    // 0x140cb78f1: add eax, r11d
    *(bytes<0>*)<sym> = t651;

    // 0x140cb78f4: neg eax
    *(bytes<0>*)<sym> = t652;

    // 0x140cb78f6: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t653;

    // 0x140cb7901: cmp edi, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x140cb7915: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v5402;

    // 0x140cb7924: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t655;
    *(uint8_t*)0x7fff001fee26 = t656;
    *(uint8_t*)0x7fff001fee25 = t657;
    *(uint8_t*)0x7fff001fee24 = t658;
    *(uint8_t*)0x7fff001fee23 = t659;
    *(uint8_t*)0x7fff001fee22 = t660;
    *(uint8_t*)0x7fff001fee21 = t661;
    *(uint64_t*)0x7fff001fee20 = v5826;

    // 0x140cb792c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v5839;

    // 0x140cb7945: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t662;
    *(uint8_t*)0x7fff001fed2e = t663;
    *(uint8_t*)0x7fff001fed2d = t664;
    *(uint8_t*)0x7fff001fed2c = t665;
    *(uint8_t*)0x7fff001fed2b = t666;
    *(uint8_t*)0x7fff001fed2a = t667;
    *(uint8_t*)0x7fff001fed29 = t668;
    *(uint64_t*)0x7fff001fed28 = v5856;

    // 0x140cb7953: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t669;
    *(uint8_t*)0x7fff001fedde = t670;
    *(uint8_t*)0x7fff001feddd = t671;
    *(uint8_t*)0x7fff001feddc = t672;
    *(uint8_t*)0x7fff001feddb = t673;
    *(uint8_t*)0x7fff001fedda = t674;
    *(uint8_t*)0x7fff001fedd9 = t675;
    *(uint64_t*)0x7fff001fedd8 = v5869;

    // 0x140cb795e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5884;

    // 0x140cb7979: movzx edx, sil
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x140cb7991: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t678;
    *(uint8_t*)0x7fff001fedce = t679;
    *(uint8_t*)0x7fff001fedcd = t680;
    *(uint8_t*)0x7fff001fedcc = t681;
    *(uint8_t*)0x7fff001fedcb = t682;
    *(uint8_t*)0x7fff001fedca = t683;
    *(uint8_t*)0x7fff001fedc9 = t684;
    *(uint64_t*)0x7fff001fedc8 = v5957;

    // 0x140cb79a6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x79;
    *(uint8_t*)0x7fff001fedf6 = 0xba;
    *(uint8_t*)0x7fff001fedf5 = 0x7d;
    *(uint8_t*)0x7fff001fedf4 = 0xa0;
    *(uint8_t*)0x7fff001fedf3 = 0xcc;
    *(uint8_t*)0x7fff001fedf2 = 0xf8;
    *(uint8_t*)0x7fff001fedf1 = 0xb6;
    *(uint64_t*)0x7fff001fedf0 = v5977;

    // 0x140cb7a80: and r8d, 0x83e215
    *(bytes<0>*)<sym> = t685;

    // 0x140cb7a87: cmp rdi, rdx
    *(bytes<0>*)<sym> = t686;

    // 0x140cb7a8a: adc r14d, 0
    *(bytes<0>*)<sym> = t687;

    // 0x140cb7a91: cmp rdi, rax
    *(bytes<0>*)<sym> = t688;

    // 0x140cb7a94: sbb r14d, r8d
    *(bytes<0>*)<sym> = t689;

    // 0x140cb7a97: add r14d, 0x141f10a
    *(bytes<0>*)<sym> = t690;

    // 0x140cb7ab0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6382;

    // 0x140cb7acb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t691;
    *(uint8_t*)0x7fff001fedae = t692;
    *(uint8_t*)0x7fff001fedad = t693;
    *(uint8_t*)0x7fff001fedac = t694;
    *(uint8_t*)0x7fff001fedab = t695;
    *(uint8_t*)0x7fff001fedaa = t696;
    *(uint8_t*)0x7fff001feda9 = t697;
    *(uint64_t*)0x7fff001feda8 = v6418;

    // 0x140cb7ad9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t698;
    *(uint8_t*)0x7fff001fee26 = t699;
    *(uint8_t*)0x7fff001fee25 = t700;
    *(uint8_t*)0x7fff001fee24 = t701;
    *(uint8_t*)0x7fff001fee23 = t702;
    *(uint8_t*)0x7fff001fee22 = t703;
    *(uint8_t*)0x7fff001fee21 = t704;
    *(uint64_t*)0x7fff001fee20 = v6440;

    // 0x140cb7ae2: mov edx, r11d
    *(bytes<0>*)<sym> = t705;

    // 0x140cb7ae5: and edx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x140cb7ae7: add edx, edx
    *(bytes<0>*)<sym> = t707;

    // 0x140cb7ae9: neg edx
    *(bytes<0>*)<sym> = t708;

    // 0x140cb7aeb: lea r8d, [r11 + rdx]
    *(bytes<0>*)<sym> = t709;

    // 0x140cb7aef: add r8d, 0xee325fa
    *(bytes<0>*)<sym> = t710;

    // 0x140cb7af6: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t711;

    // 0x140cb7afa: and edx, r12d
    *(bytes<0>*)<sym> = t712;

    // 0x140cb7afd: and r8d, r12d
    *(bytes<0>*)<sym> = t713;

    // 0x140cb7b00: and r15d, 0xfe04ef8
    *(bytes<0>*)<sym> = t714;

    // 0x140cb7b0a: cmp edx, eax
    *(bytes<0>*)<sym> = t715;

    // 0x140cb7b12: cmp r8d, edx
    *(bytes<0>*)<sym> = t716;

    // 0x140cb7b27: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6567;

    // 0x140cb7b32: add edi, r13d
    *(bytes<0>*)<sym> = t717;

    // 0x140cb7b3b: lea eax, [rdi + r11]
    *(bytes<0>*)<sym> = t718;

    // 0x140cb7b41: and edx, r12d
    *(bytes<0>*)<sym> = t719;

    // 0x140cb7b44: sub eax, r15d
    *(bytes<0>*)<sym> = t720;

    // 0x140cb7b47: sub eax, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x140cb7b49: and r12d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x140cb7b5e: cmp edx, r11d
    *(bytes<0>*)<sym> = t723;

    // 0x140cb7b64: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t724;

    // 0x140cb7b74: cmp r12d, edx
    *(bytes<0>*)<sym> = t725;

    // 0x140cb7b82: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t726;
    *(uint8_t*)0x7fff001fee46 = t727;
    *(uint8_t*)0x7fff001fee45 = t728;
    *(uint8_t*)0x7fff001fee44 = t729;
    *(uint8_t*)0x7fff001fee43 = t730;
    *(uint8_t*)0x7fff001fee42 = t731;
    *(uint8_t*)0x7fff001fee41 = t732;
    *(uint64_t*)0x7fff001fee40 = v6696;

    // 0x140cb7b85: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t733;
    *(uint8_t*)0x7fff001fee4e = t734;
    *(uint8_t*)0x7fff001fee4d = t735;
    *(uint8_t*)0x7fff001fee4c = t736;
    *(uint8_t*)0x7fff001fee4b = t737;
    *(uint8_t*)0x7fff001fee4a = t738;
    *(uint8_t*)0x7fff001fee49 = t739;
    *(uint64_t*)0x7fff001fee48 = v6217;

    // 0x140cb7b8c: or r15d, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x140cb7b8f: neg r15d
    *(bytes<0>*)<sym> = t741;

    // 0x140cb7b92: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t742;

    // 0x140cb7bbe: movzx eax, r13b
    *(bytes<0>*)<sym> = t743;
    *(bytes<0>*)<sym> = t744;

    // 0x140cb7c39: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t745;
    *(uint8_t*)0x7fff001fee76 = t746;
    *(uint8_t*)0x7fff001fee75 = t747;
    *(uint8_t*)0x7fff001fee74 = t748;
    *(uint8_t*)0x7fff001fee73 = t749;
    *(uint8_t*)0x7fff001fee72 = t750;
    *(uint8_t*)0x7fff001fee71 = t751;
    *(uint64_t*)0x7fff001fee70 = v6954;

    // 0x140cb7c90: cmp rdx, r9
    *(bytes<0>*)<sym> = v7064;

    // 0x140cb7c93: adc r10d, edi
    *(bytes<0>*)<sym> = t752;

    // 0x140cb7c99: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb7c9f: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t753;
    *(uint8_t*)0x7fff001fee8e = t754;
    *(uint8_t*)0x7fff001fee8d = t755;
    *(uint8_t*)0x7fff001fee8c = t756;
    *(uint8_t*)0x7fff001fee8b = t757;
    *(uint8_t*)0x7fff001fee8a = t758;
    *(uint8_t*)0x7fff001fee89 = t759;
    *(uint64_t*)0x7fff001fee88 = v6891;

    // 0x140cb7cbe: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t760;
    *(uint8_t*)0x7fff001fef36 = t761;
    *(uint8_t*)0x7fff001fef35 = t762;
    *(uint8_t*)0x7fff001fef34 = t763;
    *(uint8_t*)0x7fff001fef33 = t764;
    *(uint8_t*)0x7fff001fef32 = t765;
    *(uint8_t*)0x7fff001fef31 = t766;
    *(uint64_t*)0x7fff001fef30 = v7161;

    // 0x140cb7cfb: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t767;
    *(uint8_t*)0x7fff001fef46 = t768;
    *(uint8_t*)0x7fff001fef45 = t769;
    *(uint8_t*)0x7fff001fef44 = t770;
    *(uint8_t*)0x7fff001fef43 = t771;
    *(uint8_t*)0x7fff001fef42 = t772;
    *(uint8_t*)0x7fff001fef41 = t773;
    *(uint64_t*)0x7fff001fef40 = v7224;

    // 0x140cb7d09: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t774;
    *(uint8_t*)0x7fff001fef66 = t775;
    *(uint8_t*)0x7fff001fef65 = t776;
    *(uint8_t*)0x7fff001fef64 = t777;
    *(uint8_t*)0x7fff001fef63 = t778;
    *(uint8_t*)0x7fff001fef62 = t779;
    *(uint8_t*)0x7fff001fef61 = t780;
    *(uint64_t*)0x7fff001fef60 = v7243;

    // 0x140cb7d80: mov qword ptr [rsi + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t781;
    *(uint8_t*)0x7fff001fef96 = t782;
    *(uint8_t*)0x7fff001fef95 = t783;
    *(uint8_t*)0x7fff001fef94 = t784;
    *(uint8_t*)0x7fff001fef93 = t785;
    *(uint8_t*)0x7fff001fef92 = t786;
    *(uint8_t*)0x7fff001fef91 = t787;
    *(uint64_t*)0x7fff001fef90 = v7379;

    // 0x140cb7dcf: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t788;
    *(uint8_t*)0x7fff001fef9e = t789;
    *(uint8_t*)0x7fff001fef9d = t790;
    *(uint8_t*)0x7fff001fef9c = t791;
    *(uint8_t*)0x7fff001fef9b = t792;
    *(uint8_t*)0x7fff001fef9a = t793;
    *(uint8_t*)0x7fff001fef99 = t794;
    *(uint64_t*)0x7fff001fef98 = v7508;

    // 0x140cb7e51: mov qword ptr [r9 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t795;
    *(uint8_t*)0x7fff001fefb6 = t796;
    *(uint8_t*)0x7fff001fefb5 = t797;
    *(uint8_t*)0x7fff001fefb4 = t798;
    *(uint8_t*)0x7fff001fefb3 = t799;
    *(uint8_t*)0x7fff001fefb2 = t800;
    *(uint8_t*)0x7fff001fefb1 = t801;
    *(uint64_t*)0x7fff001fefb0 = v7723;

    // 0x140cb7e66: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc5;
    *(uint8_t*)0x7fff001fefde = 0xbc;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0x30;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0xfc;
    *(uint8_t*)0x7fff001fefd9 = 0xdf;
    *(uint64_t*)0x7fff001fefd8 = v7744;

    // 0x14040b0a9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb0;
    *(uint64_t*)0x7fff001fee38 = 0x14040b0ae;

    // 0x14040b0b6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb0;
    *(uint64_t*)0x7fff001feff8 = 0x14040b0ba;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t802;
    *(uint8_t*)0x7fff001feff6 = t803;
    *(uint8_t*)0x7fff001feff5 = t804;
    *(uint8_t*)0x7fff001feff4 = t805;
    *(uint8_t*)0x7fff001feff3 = t806;
    *(uint8_t*)0x7fff001feff2 = t807;
    *(uint8_t*)0x7fff001feff1 = t808;
    *(uint64_t*)0x7fff001feff0 = v8019;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t809;
    *(uint8_t*)0x7fff001fefee = t810;
    *(uint8_t*)0x7fff001fefed = t811;
    *(uint8_t*)0x7fff001fefec = t812;
    *(uint8_t*)0x7fff001fefeb = t813;
    *(uint8_t*)0x7fff001fefea = t814;
    *(uint8_t*)0x7fff001fefe9 = t815;
    *(uint64_t*)0x7fff001fefe8 = v8049;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0x322c51172170084b: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t816;
    *(uint8_t*)0x81b623e53b2abb1a = t816;

    // 0x322c51172170084d: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t817;
    *(uint8_t*)0x81b623e53b2abb1a = t817;

    // 0x322c51172170084f: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t818;
    *(uint8_t*)0x81b623e53b2abb1a = t818;

    // 0x322c511721700851: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t819;
    *(uint8_t*)0x81b623e53b2abb1a = t819;

    // 0x322c511721700853: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t820;
    *(uint8_t*)0x81b623e53b2abb1a = t820;

    // 0x322c511721700855: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t821;
    *(uint8_t*)0x81b623e53b2abb1a = t821;

    // 0x322c511721700857: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t822;
    *(uint8_t*)0x81b623e53b2abb1a = t822;

    // 0x322c511721700859: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t823;
    *(uint8_t*)0x81b623e53b2abb1a = t823;

    // 0x322c51172170085b: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t824;
    *(uint8_t*)0x81b623e53b2abb1a = t824;

    // 0x322c51172170085d: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t825;
    *(uint8_t*)0x81b623e53b2abb1a = t825;

    // 0x322c51172170085f: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t826;
    *(uint8_t*)0x81b623e53b2abb1a = t826;

    // 0x322c511721700861: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t827;
    *(uint8_t*)0x81b623e53b2abb1a = t827;

    // 0x322c511721700863: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t828;
    *(uint8_t*)0x81b623e53b2abb1a = t828;

    // 0x322c511721700865: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t829;
    *(uint8_t*)0x81b623e53b2abb1a = t829;

    // 0x322c511721700867: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t830;
    *(uint8_t*)0x81b623e53b2abb1a = t830;

    // 0x322c511721700869: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t831;
    *(uint8_t*)0x81b623e53b2abb1a = t831;

    // 0x322c51172170086b: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t832;
    *(uint8_t*)0x81b623e53b2abb1a = t832;

    // 0x322c51172170086d: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t833;
    *(uint8_t*)0x81b623e53b2abb1a = t833;

    // 0x322c51172170086f: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t834;
    *(uint8_t*)0x81b623e53b2abb1a = t834;

    // 0x322c511721700871: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t835;
    *(uint8_t*)0x81b623e53b2abb1a = t835;

    // 0x322c511721700873: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t836;
    *(uint8_t*)0x81b623e53b2abb1a = t836;

    // 0x322c511721700875: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t837;
    *(uint8_t*)0x81b623e53b2abb1a = t837;

    // 0x322c511721700877: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t838;
    *(uint8_t*)0x81b623e53b2abb1a = t838;

    // 0x322c511721700879: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t839;
    *(uint8_t*)0x81b623e53b2abb1a = t839;

    // 0x322c51172170087b: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t840;
    *(uint8_t*)0x81b623e53b2abb1a = t840;

    // 0x322c51172170087d: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t841;
    *(uint8_t*)0x81b623e53b2abb1a = t841;

    // 0x322c51172170087f: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t842;
    *(uint8_t*)0x81b623e53b2abb1a = t842;

    // 0x322c511721700881: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t843;
    *(uint8_t*)0x81b623e53b2abb1a = t843;

    // 0x322c511721700883: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t844;
    *(uint8_t*)0x81b623e53b2abb1a = t844;

    // 0x322c511721700885: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t845;
    *(uint8_t*)0x81b623e53b2abb1a = t845;

    // 0x322c511721700887: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t846;
    *(uint8_t*)0x81b623e53b2abb1a = t846;

    // 0x322c511721700889: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t847;
    *(uint8_t*)0x81b623e53b2abb1a = t847;

    // 0x322c51172170088b: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t848;
    *(uint8_t*)0x81b623e53b2abb1a = t848;

    // 0x322c51172170088d: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t849;
    *(uint8_t*)0x81b623e53b2abb1a = t849;

    // 0x322c51172170088f: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t850;
    *(uint8_t*)0x81b623e53b2abb1a = t850;

    // 0x322c511721700891: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t851;
    *(uint8_t*)0x81b623e53b2abb1a = t851;

    // 0x322c511721700893: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t852;
    *(uint8_t*)0x81b623e53b2abb1a = t852;

    // 0x322c511721700895: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t853;
    *(uint8_t*)0x81b623e53b2abb1a = t853;

    // 0x322c511721700897: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t854;
    *(uint8_t*)0x81b623e53b2abb1a = t854;

    // 0x322c511721700899: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t855;
    *(uint8_t*)0x81b623e53b2abb1a = t855;

    // 0x322c51172170089b: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t856;
    *(uint8_t*)0x81b623e53b2abb1a = t856;

    // 0x322c51172170089d: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t857;
    *(uint8_t*)0x81b623e53b2abb1a = t857;

    // 0x322c51172170089f: add byte ptr [rax], al
    *(uint8_t*)0x81b623e53b2abb1a = t858;
    *(uint8_t*)0x81b623e53b2abb1a = t858;
```
