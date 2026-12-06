# Devirtualized pseudocode — chain driver_140436670

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436670` |
| seed | `0x2ac9e21751d936c8` |
| insns_emulated | `3622` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd36bd25bbf053a0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 964 |
| raw mem_writes | 6283 |
| stmts after lifting | 2263 |
| constant-only writes before fold | 1033 |
| constant-only writes after fold  | 1033 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 443 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xe076a2a09d959d27
   rcx = 0xe78726cf4b92eb44
   rdx = 0xd36bd25bbf05263e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd36bd25bbf053a0c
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
   t77 = concat(extract<63:8>(v3836), 0x0)
   t78 = (v4003 * v3976)
   t79 = (v4017 ^ v3823)
   t80 = concat(0x0, ((v4043 == 1) ? 0x1 : 0x0))
   t81 = (v4051 ^ v4049)
   t82 = (v4053 * v4049)
   t83 = (v4064 >> 0x3c)
   t84 = (v4073 >> 0x20)
   t85 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
   t86 = (v4082 ^ v4060)
   t87 = (v4109 * v4049)
   t88 = (v4122 ^ v4120)
   t89 = (v4124 * v4120)
   t90 = (v4135 >> 0x3c)
   t91 = (v4144 >> 0x20)
   t92 = (v4146 >> (zext<64>(extract<7:0>(v4137)) & 0x3f))
   t93 = (v4153 ^ v4131)
   t94 = (v4160 * v4120)
   t95 = (v4167 ^ v4116)
   t96 = (v4178 ^ v4171)
   t97 = (v4189 ^ v4187)
   t98 = (v4202 * v4187)
   t99 = (v4213 >> 0x3c)
  t100 = (v4222 >> 0x20)
  t101 = (v4224 >> (zext<64>(extract<7:0>(v4215)) & 0x3f))
  t102 = (v4231 ^ v4209)
  t103 = (v4238 * v4187)
  t104 = (v4245 ^ v4116)
  t105 = (v4258 ^ v4256)
  t106 = (v4260 * v4256)
  t107 = (v4271 >> 0x3c)
  t108 = (v4280 >> 0x20)
  t109 = (v4282 >> (zext<64>(extract<7:0>(v4273)) & 0x3f))
  t110 = (v4296 ^ v4249)
  t111 = (v4298 | v4180)
  t112 = (v4289 ^ v4267)
  t113 = (v4312 * v4256)
  t114 = (v4319 ^ v4116)
  t115 = (v4330 ^ v4323)
  t116 = (v4332 | v4305)
  t117 = concat(0x0, ((v4355 == 1) ? 0x1 : 0x0))
  t118 = (v4478 | v4469)
  t119 = (v4492 * v4485)
  t120 = (v4498 + v4494)
  t121 = (v4508 * v2057)
  t122 = (v4529 * v4476)
  t123 = (v2822 - v4573)
  t124 = (v4548 + v4577)
  t125 = (v4633 + v4593)
  t126 = (v4640 - v4597)
  t127 = (v4656 + v4648)
  t128 = (v4704 + v4593)
  t129 = (v4711 - v4597)
  t130 = (v4735 + v4727)
  t131 = (v4573 + v4745)
  t132 = (v4747 + v4597)
  t133 = (v4971 ^ v4969)
  t134 = (v4973 * v4969)
  t135 = (v4984 >> 0x3c)
  t136 = (v4993 >> 0x20)
  t137 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
  t138 = (v5002 ^ v4980)
  t139 = (v5028 * v4969)
  t140 = (v5035 ^ v2955)
  t141 = (v5086 + v5039)
  t142 = (v5088 * v3224)
  t143 = (v5118 - v5114)
  t144 = (v5128 + v5114)
  t145 = (v5107 - v5132)
  t146 = (v5148 + v5140)
  t147 = (v5172 ^ v5170)
  t148 = (v5174 * v5170)
  t149 = (v5185 >> 0x3c)
  t150 = (v5194 >> 0x20)
  t151 = (v5196 >> (zext<64>(extract<7:0>(v5187)) & 0x3f))
  t152 = (v5203 ^ v5181)
  t153 = (v5210 * v5170)
  t154 = (v5217 ^ v3823)
  t155 = (v5228 - v5162)
  t156 = (v5221 - v5162)
  t157 = (v5258 + v5250)
  t158 = (v5270 ^ v5272)
  t159 = (v5274 * v5272)
  t160 = (v5285 >> 0x3c)
  t161 = (v5294 >> 0x20)
  t162 = (v5296 >> (zext<64>(extract<7:0>(v5287)) & 0x3f))
  t163 = (v5303 ^ v5281)
  t164 = (v5310 * v5272)
  t165 = (v5317 ^ v4116)
  t166 = (v5321 - v5162)
  t167 = (v5366 - v5334)
  t168 = (v5388 + v5380)
  t169 = (v5334 + v5400)
  t170 = (v5429 + v5421)
  t171 = zext<?>(v5477)
  t172 = zext<?>(v5480)
  t173 = zext<?>(v5488)
  t174 = zext<?>(v5499)
  t175 = zext<?>(v5504)
  t176 = zext<?>(v5512)
  t177 = zext<?>(v5521)
  t178 = zext<?>(v5524)
  t179 = zext<?>(v5533)
  t180 = (v5541 >> 0x1d)
  t181 = (v5563 >> 0x1c)
  t182 = zext<?>(v5574)
  t183 = zext<?>(v5577)
  t184 = concat(0x0, ((v5594 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v5619)
  t187 = zext<?>(v5624)
  t188 = zext<?>(v5629)
  t189 = zext<?>(v5638)
  t190 = (v5639 << 0x1d)
  t191 = (v5534 | v5649)
  t192 = zext<?>(v5663)
  t193 = zext<?>(v5671)
  t194 = (v5565 >> 0x3a)
  t195 = (v5699 >> 0x39)
  t196 = concat(extract<63:8>(v5701), (extract<7:0>(v5701) & 0x3a))
  t197 = concat(0xa8696, ((v5728 == 1) ? 0x1 : 0x0))
  t198 = concat(extract<63:8>(v5620), ((v5741 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (((v5594 == 1) ? 0x1 : 0x0) & ((v5741 == 1) ? 0x1 : 0x0)))
  t200 = concat(0x0, ((((v5594 == 1) ? 0x1 : 0x0) & ((v5741 == 1) ? 0x1 : 0x0)) | ((v5728 == 1) ? 0x1 : 0x0)))
  t201 = zext<?>(v5759)
  t202 = zext<?>(v5768)
  t203 = concat(extract<63:8>(v5769), ((v5782 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0)))
  t205 = (v5803 + v5801)
  t206 = concat(extract<63:8>(v5805), (((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v5805), ((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) | ((((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0))))
  t208 = concat(extract<63:8>(v5805), (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) | ((((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5701) & 0x3a)))
  t209 = concat(0x0, (((((v5594 == 1) ? 0x1 : 0x0) & ((v5741 == 1) ? 0x1 : 0x0)) | ((v5728 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5681)))
  t210 = concat(0x0, ((((((v5594 == 1) ? 0x1 : 0x0) & ((v5741 == 1) ? 0x1 : 0x0)) | ((v5728 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5681)) - (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) | ((((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5701) & 0x3a))))
  t211 = concat(0x0, (((((((v5594 == 1) ? 0x1 : 0x0) & ((v5741 == 1) ? 0x1 : 0x0)) | ((v5728 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5681)) - (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) | ((((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5701) & 0x3a))) + 0x1d))
  t212 = zext<?>(v5934)
  t213 = (v5935 << 0x3a)
  t214 = (v5656 & v5944)
  t215 = (v5946 | v5937)
  t216 = (v5953 - v5820)
  t217 = (v5991 * v3224)
  t218 = (v5820 + v5999)
  t219 = (v5850 - v6003)
  t220 = (v5999 + v6019)
  t221 = -(v6023)
  t222 = (v6045 - v6003)
  t223 = (v6047 + v5973)
  t224 = (v6055 - v6019)
  t225 = (v6071 + v6079)
  t226 = (v5852 - v6003)
  t227 = (v6093 - v6019)
  t228 = (v6019 + v6003)
  t229 = (v6221 & v6223)
  t230 = (v6225 + v6225)
  t231 = (v6240 + v6223)
  t232 = (v6242 - v6232)
  t233 = (v6262 & v6260)
  t234 = (v6250 & v6260)
  t235 = (v6278 >> 0x27)
  t236 = (v6287 >> 0x26)
  t237 = zext<?>(v6296)
  t238 = zext<?>(v6312)
  t239 = (v6252 & v6260)
  t240 = zext<?>(v6336)
  t241 = zext<?>(v6345)
  t242 = (v6346 << 0x27)
  t243 = (v6354 | v6321)
  t244 = (v6368 - v6361)
  t245 = (v6432 + v6361)
  t246 = zext<?>(v6457)
  t247 = zext<?>(v6460)
  t248 = zext<?>(v6468)
  t249 = zext<?>(v6477)
  t250 = zext<?>(v6486)
  t251 = zext<?>(v6489)
  t252 = zext<?>(v6498)
  t253 = zext<?>(v6501)
  t254 = zext<?>(v6509)
  t255 = zext<?>(v6517)
  t256 = concat(0x0, ((v6534 == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6578)
  t259 = zext<?>(v6589)
  t260 = zext<?>(v6594)
  t261 = zext<?>(v6602)
  t262 = zext<?>(v6611)
  t263 = zext<?>(v6620)
  t264 = (v6612 << 0x1d)
  t265 = (v6510 | v6628)
  t266 = concat(extract<63:8>(v6642), (extract<7:0>(v6642) & 0x1f))
  t267 = concat(extract<63:8>(v6628), ((v6653 == 1) ? 0x1 : 0x0))
  t268 = concat(0x17f027, ((v6666 == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, (((v6534 == 1) ? 0x1 : 0x0) & ((v6666 == 1) ? 0x1 : 0x0)))
  t270 = concat(0x0, ((((v6534 == 1) ? 0x1 : 0x0) & ((v6666 == 1) ? 0x1 : 0x0)) | ((v6653 == 1) ? 0x1 : 0x0)))
  t271 = concat(extract<63:8>(v6692), (((~(v6686) & ~(v6690)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v6720)
  t273 = zext<?>(v6728)
  t274 = concat(extract<63:8>(v6595), ((v6742 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, (((((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6686) & ~(v6690)) == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6686) & ~(v6690)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6642) & 0x1f)))
  t278 = concat(0x0, (((((v6534 == 1) ? 0x1 : 0x0) & ((v6666 == 1) ? 0x1 : 0x0)) | ((v6653 == 1) ? 0x1 : 0x0)) + v5696))
  t279 = concat(0x0, ((((((v6534 == 1) ? 0x1 : 0x0) & ((v6666 == 1) ? 0x1 : 0x0)) | ((v6653 == 1) ? 0x1 : 0x0)) + v5696) - ((((((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6686) & ~(v6690)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6642) & 0x1f))))
  t280 = (v6635 & v6784)
  t281 = concat(0x0, (((((((v6534 == 1) ? 0x1 : 0x0) & ((v6666 == 1) ? 0x1 : 0x0)) | ((v6653 == 1) ? 0x1 : 0x0)) + v5696) - ((((((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6686) & ~(v6690)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6642) & 0x1f))) + 0x2f))
  t282 = zext<?>(v6802)
  t283 = (v6803 << 0x3a)
  t284 = (v6786 | v6805)
  t285 = (v6837 - v6812)
  t286 = (v5848 >> 0x22)
  t287 = (v6847 + v6812)
  t288 = (v6866 & v6895)
  t289 = (v7026 >> 0x26)
  t290 = (v6986 & v7051)
  t291 = (v7067 >> 0x27)
  t292 = zext<?>(v7084)
  t293 = (v6988 & v7051)
  t294 = (v7108 << 0x27)
  t295 = (v7127 | v7093)
  t296 = -(v7134)
  t297 = (v7153 + v7134)
  t298 = (v7186 - v7178)
  t299 = (v7196 + v7188)
  t300 = (v7212 + v7206)
  t301 = (v7254 | v4429)
  t302 = (v7256 | v3102)
  t303 = (v7283 | v7272)
  t304 = (v7299 - v7301)
  t305 = (v7290 * v7303)
  t306 = -(v7301)
  t307 = (v7301 + v7311)
  t308 = (v7317 - v7311)
  t309 = (v7303 - v7311)
  t310 = -(v7525)
  t311 = (v7529 * v7537)
  t312 = (v7525 + v7539)
  t313 = (v6835 - v7543)
  t314 = (v7539 + v7561)
  t315 = (v7561 + v7543)
  t316 = -(v7565)
  t317 = (v7134 - v7573)
  t318 = (v6812 - v7573)
  t319 = (v7759 * v7537)
  t320 = (v7765 * v7537)
  t321 = (v7771 + v7767)
  t322 = (v7767 - v7781)
  t323 = (v7793 + v7785)
  t324 = (v7815 + v7807)
  t325 = (v7837 + v7829)
  t326 = (v7859 + v7851)
  t327 = (v7881 + v7873)
  t328 = (v7761 + v4928)
  t329 = (v7895 + v7781)
  t330 = (v7951 + v7943)
  t331 = (v7953 + v5443)
  t332 = (v8109 * v8107)
  t333 = (v8115 >> 0x20)
  t334 = (v8124 >> 0x3c)
  t335 = (v8117 >> (zext<64>(extract<7:0>(v8126)) & 0x3f))
  t336 = (v8133 ^ v8111)
  t337 = (v8140 * v8107)
  t338 = (v8147 ^ v8051)
  t339 = concat(extract<63:8>(v8045), 0x0)
  t340 = (v8162 * v8151)
  t341 = (v8168 ^ v8051)
  t342 = (v8170 ^ v8164)
  t343 = (v8184 * v8151)
  t344 = (v8190 - v8186)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v2805)
  t430 = extract<55:48>(v2805)
  t431 = extract<47:40>(v2805)
  t432 = extract<39:32>(v2805)
  t433 = extract<31:24>(v2805)
  t434 = extract<23:16>(v2805)
  t435 = extract<15:8>(v2805)
  t436 = extract<31:0>(v2805)
  t437 = extract<63:56>(v2917)
  t438 = extract<55:48>(v2917)
  t439 = extract<47:40>(v2917)
  t440 = extract<39:32>(v2917)
  t441 = extract<63:56>(v2955)
  t442 = extract<55:48>(v2955)
  t443 = extract<47:40>(v2955)
  t444 = extract<39:32>(v2955)
  t445 = extract<31:24>(v2955)
  t446 = extract<23:16>(v2955)
  t447 = extract<15:8>(v2955)
  t448 = (v3182 - v3189)
  t449 = (extract<31:0>(v3221) & extract<31:0>(v3129))
  t450 = extract<63:56>(v3224)
  t451 = extract<55:48>(v3224)
  t452 = extract<47:40>(v3224)
  t453 = extract<39:32>(v3224)
  t454 = extract<31:24>(v3223)
  t455 = extract<23:16>(v3223)
  t456 = extract<15:8>(v3223)
  t457 = extract<63:56>(v3242)
  t458 = extract<55:48>(v3242)
  t459 = extract<47:40>(v3242)
  t460 = extract<39:32>(v3242)
  t461 = extract<31:24>(v3242)
  t462 = extract<23:16>(v3242)
  t463 = extract<15:8>(v3242)
  t464 = extract<63:56>(v3308)
  t465 = extract<55:48>(v3308)
  t466 = extract<47:40>(v3308)
  t467 = extract<39:32>(v3308)
  t468 = extract<31:24>(v3308)
  t469 = extract<23:16>(v3308)
  t470 = extract<15:8>(v3308)
  t471 = extract<63:56>(v3727)
  t472 = extract<55:48>(v3727)
  t473 = extract<47:40>(v3727)
  t474 = extract<39:32>(v3727)
  t475 = extract<31:24>(v3727)
  t476 = extract<23:16>(v3727)
  t477 = extract<15:8>(v3727)
  t478 = extract<63:56>(v3823)
  t479 = extract<55:48>(v3823)
  t480 = extract<47:40>(v3823)
  t481 = extract<39:32>(v3823)
  t482 = extract<31:24>(v3823)
  t483 = extract<23:16>(v3823)
  t484 = extract<15:8>(v3823)
  t485 = (v4021 - v4028)
  t486 = extract<63:56>(v4047)
  t487 = extract<55:48>(v4047)
  t488 = extract<47:40>(v4047)
  t489 = extract<39:32>(v4047)
  t490 = extract<31:24>(v4047)
  t491 = extract<23:16>(v4047)
  t492 = extract<15:8>(v4047)
  t493 = extract<63:56>(v4558)
  t494 = extract<55:48>(v4558)
  t495 = extract<47:40>(v4558)
  t496 = extract<39:32>(v4558)
  t497 = extract<31:24>(v4558)
  t498 = extract<23:16>(v4558)
  t499 = extract<15:8>(v4558)
  t500 = extract<63:56>(v4763)
  t501 = extract<55:48>(v4763)
  t502 = extract<47:40>(v4763)
  t503 = extract<39:32>(v4763)
  t504 = extract<31:24>(v4763)
  t505 = extract<23:16>(v4763)
  t506 = extract<15:8>(v4763)
  t507 = extract<63:56>(v5443)
  t508 = extract<55:48>(v5443)
  t509 = extract<47:40>(v5443)
  t510 = extract<39:32>(v5443)
  t511 = extract<31:24>(v5443)
  t512 = extract<23:16>(v5443)
  t513 = extract<15:8>(v5443)
  t514 = extract<31:0>(v5475)
  t515 = (v5477 & 0x9478a2)
  t516 = (v5480 + v5480)
  t517 = extract<31:0>((v5268 + v5497))
  t518 = (v5499 & 0x1fffffff)
  t519 = -(v5488)
  t520 = extract<31:0>((v5268 + v5513))
  t521 = (v5521 + 0x109478a2)
  t522 = (v5524 & 0x1fffffff)
  t523 = extract<63:56>(v5543)
  t524 = extract<55:48>(v5543)
  t525 = extract<47:40>(v5543)
  t526 = extract<39:32>(v5543)
  t527 = extract<31:24>(v5543)
  t528 = extract<23:16>(v5543)
  t529 = extract<15:8>(v5543)
  t530 = extract<31:0>(v5567)
  t531 = (v5574 & 0x150d2c41)
  t532 = (v5504 - 0x109478a2)
  t533 = (v5533 - v5504)
  t534 = extract<31:0>((v5600 + v5550))
  t535 = extract<31:0>((v5620 + v5622))
  t536 = (v5624 - v5577)
  t537 = (v5629 - extract<31:0>(v5617))
  t538 = (v5624 & 0x1fffffff)
  t539 = (v5638 & 0x1fffffff)
  t540 = extract<63:56>(v5681)
  t541 = extract<55:48>(v5681)
  t542 = extract<47:40>(v5681)
  t543 = extract<39:32>(v5681)
  t544 = extract<31:24>(v5681)
  t545 = extract<23:16>(v5681)
  t546 = extract<15:8>(v5681)
  t547 = extract<63:56>(v5701)
  t548 = extract<55:48>(v5701)
  t549 = extract<47:40>(v5701)
  t550 = extract<39:32>(v5701)
  t551 = extract<31:24>(v5701)
  t552 = extract<23:16>(v5701)
  t553 = extract<15:8>(v5701)
  t554 = (v5663 - 0xa869620)
  t555 = (v5619 & 0x1fffffff)
  t556 = (v5577 + extract<31:0>(v5617))
  t557 = -(v5759)
  t558 = (v5768 & 0x1fffffff)
  t559 = (v5671 - v5663)
  t560 = extract<63:56>(v5822)
  t561 = extract<55:48>(v5822)
  t562 = extract<47:40>(v5822)
  t563 = extract<39:32>(v5822)
  t564 = extract<31:24>(v5822)
  t565 = extract<23:16>(v5822)
  t566 = extract<15:8>(v5822)
  t567 = extract<63:56>(v5852)
  t568 = extract<55:48>(v5852)
  t569 = extract<47:40>(v5852)
  t570 = extract<39:32>(v5852)
  t571 = extract<31:24>(v5852)
  t572 = extract<23:16>(v5852)
  t573 = extract<15:8>(v5852)
  t574 = extract<63:56>(v5865)
  t575 = extract<55:48>(v5865)
  t576 = extract<47:40>(v5865)
  t577 = extract<39:32>(v5865)
  t578 = extract<31:24>(v5865)
  t579 = extract<23:16>(v5865)
  t580 = extract<15:8>(v5865)
  t581 = (((((((v5594 == 1) ? 0x1 : 0x0) & ((v5741 == 1) ? 0x1 : 0x0)) | ((v5728 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5681)) - (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) | ((((~(v5611) & ~(v5615)) == 1) ? 0x1 : 0x0) & ((v5782 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v5701) & 0x3a))) + 0x1d)
  t582 = zext<?>(v5933)
  t583 = extract<63:56>(v5953)
  t584 = extract<55:48>(v5953)
  t585 = extract<47:40>(v5953)
  t586 = extract<39:32>(v5953)
  t587 = extract<31:24>(v5953)
  t588 = extract<23:16>(v5953)
  t589 = extract<15:8>(v5953)
  t590 = (extract<31:0>(v6289) & 0x83e215)
  t591 = (v6271 - v6264)
  t592 = (extract<31:0>(v6280) + zext<?>(v6306))
  t593 = (v6271 - v6321)
  t594 = (v6312 - (v6296 + zext<?>(v6330)))
  t595 = (v6336 + 0x141f10a)
  t596 = extract<63:56>(v6436)
  t597 = extract<55:48>(v6436)
  t598 = extract<47:40>(v6436)
  t599 = extract<39:32>(v6436)
  t600 = extract<31:24>(v6436)
  t601 = extract<23:16>(v6436)
  t602 = extract<15:8>(v6436)
  t603 = extract<31:0>(v6223)
  t604 = (v6457 & 0xee325fa)
  t605 = (v6460 + v6460)
  t606 = -(v6468)
  t607 = extract<31:0>((v6223 + v6478))
  t608 = (v6486 + 0xee325fa)
  t609 = extract<31:0>((v6223 + v6455))
  t610 = (v6498 & 0x1fffffff)
  t611 = (v6489 & 0x1fffffff)
  t612 = (extract<31:0>(v5567) & 0xfe04ef8)
  t613 = (v6501 - 0xee325fa)
  t614 = (v6509 - v6501)
  t615 = (extract<31:0>(v6576) + extract<31:0>(v6540))
  t616 = extract<31:0>((v6579 + v6587))
  t617 = (v6589 & 0x1fffffff)
  t618 = (v6589 - v6517)
  t619 = (v6602 - extract<31:0>(v6557))
  t620 = (0x1fffffff & v6611)
  t621 = (v6594 - 0x17f0277c)
  t622 = (v6578 & 0x1fffffff)
  t623 = (v6620 - v6594)
  t624 = extract<63:56>(v6692)
  t625 = extract<55:48>(v6692)
  t626 = extract<47:40>(v6692)
  t627 = extract<39:32>(v6692)
  t628 = extract<31:24>(v6692)
  t629 = extract<23:16>(v6692)
  t630 = extract<15:8>(v6692)
  t631 = extract<63:56>(v6213)
  t632 = extract<55:48>(v6213)
  t633 = extract<47:40>(v6213)
  t634 = extract<39:32>(v6213)
  t635 = extract<31:24>(v6213)
  t636 = extract<23:16>(v6213)
  t637 = extract<15:8>(v6213)
  t638 = (v6517 | extract<31:0>(v6557))
  t639 = -(v6720)
  t640 = (v6728 & 0x1fffffff)
  t641 = (((((((v6534 == 1) ? 0x1 : 0x0) & ((v6666 == 1) ? 0x1 : 0x0)) | ((v6653 == 1) ? 0x1 : 0x0)) + v5696) - ((((((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0) & ((v6742 == 1) ? 0x1 : 0x0)) | (((~(v6686) & ~(v6690)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6642) & 0x1f))) + 0x2f)
  t642 = zext<?>(v6801)
  t643 = extract<63:56>(v6950)
  t644 = extract<55:48>(v6950)
  t645 = extract<47:40>(v6950)
  t646 = extract<39:32>(v6950)
  t647 = extract<31:24>(v6950)
  t648 = extract<23:16>(v6950)
  t649 = extract<15:8>(v6950)
  t650 = (extract<31:0>(v7069) + zext<?>(v7078))
  t651 = extract<63:56>(v6887)
  t652 = extract<55:48>(v6887)
  t653 = extract<47:40>(v6887)
  t654 = extract<39:32>(v6887)
  t655 = extract<31:24>(v6887)
  t656 = extract<23:16>(v6887)
  t657 = extract<15:8>(v6887)
  t658 = extract<63:56>(v7157)
  t659 = extract<55:48>(v7157)
  t660 = extract<47:40>(v7157)
  t661 = extract<39:32>(v7157)
  t662 = extract<31:24>(v7157)
  t663 = extract<23:16>(v7157)
  t664 = extract<15:8>(v7157)
  t665 = extract<63:56>(v7220)
  t666 = extract<55:48>(v7220)
  t667 = extract<47:40>(v7220)
  t668 = extract<39:32>(v7220)
  t669 = extract<31:24>(v7220)
  t670 = extract<23:16>(v7220)
  t671 = extract<15:8>(v7220)
  t672 = extract<63:56>(v7239)
  t673 = extract<55:48>(v7239)
  t674 = extract<47:40>(v7239)
  t675 = extract<39:32>(v7239)
  t676 = extract<31:24>(v7239)
  t677 = extract<23:16>(v7239)
  t678 = extract<15:8>(v7239)
  t679 = extract<63:56>(v7375)
  t680 = extract<55:48>(v7375)
  t681 = extract<47:40>(v7375)
  t682 = extract<39:32>(v7375)
  t683 = extract<31:24>(v7375)
  t684 = extract<23:16>(v7375)
  t685 = extract<15:8>(v7375)
  t686 = extract<63:56>(v7719)
  t687 = extract<55:48>(v7719)
  t688 = extract<47:40>(v7719)
  t689 = extract<39:32>(v7719)
  t690 = extract<31:24>(v7719)
  t691 = extract<23:16>(v7719)
  t692 = extract<15:8>(v7719)
  t693 = extract<63:56>(v8015)
  t694 = extract<55:48>(v8015)
  t695 = extract<47:40>(v8015)
  t696 = extract<39:32>(v8015)
  t697 = extract<31:24>(v8015)
  t698 = extract<23:16>(v8015)
  t699 = extract<15:8>(v8015)
  t700 = extract<63:56>(v8045)
  t701 = extract<55:48>(v8045)
  t702 = extract<47:40>(v8045)
  t703 = extract<39:32>(v8045)
  t704 = extract<31:24>(v8045)
  t705 = extract<23:16>(v8045)
  t706 = extract<15:8>(v8045)
  t707 = extract<7:0>(v8186)
  t708 = (0x2 * extract<7:0>(v8186))
  t709 = (0x3 * extract<7:0>(v8186))
  t710 = (0x4 * extract<7:0>(v8186))
  t711 = (0x5 * extract<7:0>(v8186))
  t712 = (0x6 * extract<7:0>(v8186))
  t713 = (0x7 * extract<7:0>(v8186))
  t714 = (0x8 * extract<7:0>(v8186))
  t715 = (0x9 * extract<7:0>(v8186))
  t716 = (0xa * extract<7:0>(v8186))
  t717 = (0xb * extract<7:0>(v8186))
  t718 = (0xc * extract<7:0>(v8186))
  t719 = (0xd * extract<7:0>(v8186))
  t720 = (0xe * extract<7:0>(v8186))
  t721 = (0xf * extract<7:0>(v8186))
  t722 = (0x10 * extract<7:0>(v8186))
  t723 = (0x11 * extract<7:0>(v8186))
  t724 = (0x12 * extract<7:0>(v8186))
  t725 = (0x13 * extract<7:0>(v8186))
  t726 = (0x14 * extract<7:0>(v8186))
  t727 = (0x15 * extract<7:0>(v8186))
  t728 = (0x16 * extract<7:0>(v8186))
  t729 = (0x17 * extract<7:0>(v8186))
  t730 = (0x18 * extract<7:0>(v8186))
  t731 = (0x19 * extract<7:0>(v8186))
  t732 = (0x1a * extract<7:0>(v8186))
  t733 = (0x1b * extract<7:0>(v8186))
  t734 = (0x1c * extract<7:0>(v8186))
  t735 = (0x1d * extract<7:0>(v8186))
  t736 = (0x1e * extract<7:0>(v8186))
  t737 = (0x1f * extract<7:0>(v8186))
  t738 = (0x20 * extract<7:0>(v8186))
  t739 = (0x21 * extract<7:0>(v8186))
  t740 = (0x22 * extract<7:0>(v8186))
  t741 = (0x23 * extract<7:0>(v8186))
  t742 = (0x24 * extract<7:0>(v8186))
  t743 = (0x25 * extract<7:0>(v8186))
  t744 = (0x26 * extract<7:0>(v8186))
  t745 = (0x27 * extract<7:0>(v8186))
  t746 = (0x28 * extract<7:0>(v8186))
  t747 = (0x29 * extract<7:0>(v8186))
  t748 = (0x2a * extract<7:0>(v8186))
  t749 = (0x2b * extract<7:0>(v8186))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418a8bdf: mov rax, qword ptr [r12]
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

    // 0x140cb73ae: xor rbx, rax
    rbx = t86;

    // 0x140cb73b1: imul rbx, r12
    rbx = t87;

    // 0x140cb73bf: mov r15, rdi
    r15 = v4047;

    // 0x140cb73c2: xor r15, rax
    r15 = t88;

    // 0x140cb73c5: imul r15, rax
    r15 = t89;

    // 0x140cb73c9: mov rcx, r15
    rcx = v4131;

    // 0x140cb73cc: shr rcx, 0x3c
    rcx = t90;

    // 0x140cb73d0: mov r12, r15
    r12 = v4131;

    // 0x140cb73d3: shr r12, 0x20
    r12 = t91;

    // 0x140cb73d7: shr r12, cl
    r12 = t92;

    // 0x140cb73da: xor r12, r15
    r12 = t93;

    // 0x140cb73dd: imul r12, rax
    r12 = t94;

    // 0x140cb73e1: xor r12, rbx
    r12 = t95;

    // 0x140cb73ee: xor r15, r12
    r15 = t96;

    // 0x140cb73fb: mov r13, rdi
    r13 = v4047;

    // 0x140cb7405: xor r13, rax
    r13 = t97;

    // 0x140cb7408: imul r13, rax
    r13 = t98;

    // 0x140cb740c: mov rcx, r13
    rcx = v4209;

    // 0x140cb740f: shr rcx, 0x3c
    rcx = t99;

    // 0x140cb7413: mov r12, r13
    r12 = v4209;

    // 0x140cb7416: shr r12, 0x20
    r12 = t100;

    // 0x140cb741a: shr r12, cl
    r12 = t101;

    // 0x140cb741d: xor r12, r13
    r12 = t102;

    // 0x140cb7420: imul r12, rax
    r12 = t103;

    // 0x140cb7424: xor r12, rbx
    r12 = t104;

    // 0x140cb7431: mov rax, rdi
    rax = v4047;

    // 0x140cb7434: xor rax, rdx
    rax = t105;

    // 0x140cb7437: imul rax, rdx
    rax = t106;

    // 0x140cb743b: mov rcx, rax
    rcx = v4267;

    // 0x140cb743e: shr rcx, 0x3c
    rcx = t107;

    // 0x140cb7442: mov r13, rax
    r13 = v4267;

    // 0x140cb7445: shr r13, 0x20
    r13 = t108;

    // 0x140cb7449: shr r13, cl
    r13 = t109;

    // 0x140cb7456: xor rcx, r12
    rcx = t110;

    // 0x140cb7459: or rcx, r15
    rcx = t111;

    // 0x140cb745c: xor r13, rax
    r13 = t112;

    // 0x140cb745f: imul r13, rdx
    r13 = t113;

    // 0x140cb7463: xor r13, rbx
    r13 = t114;

    // 0x140cb7470: xor rax, r13
    rax = t115;

    // 0x140cb7473: mov r15, qword ptr [rbp - 0x70]
    r15 = v3363;

    // 0x140cb747d: or rax, rcx
    rax = t116;

    // 0x140cb7485: sete al
    rax = t117;

    // 0x140cb7496: mov rdx, rax
    rdx = v4361;

    // 0x140cb7499: or rdx, rcx
    rdx = v4379;

    // 0x140cb74ab: mov rcx, rax
    rcx = v4412;

    // 0x140cb74ae: mov r12, qword ptr [rbp - 0x90]
    r12 = v3602;

    // 0x140cb74b5: or rcx, r12
    rcx = v4427;

    // 0x140cb74bf: mov rax, rcx
    rax = v4429;

    // 0x140cb74c2: mov r13, r11
    r13 = v3719;

    // 0x140cb74cc: or rax, r11
    rax = v4447;

    // 0x140cb74cf: or rax, rdx
    rax = v4462;

    // 0x140cb74d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3224;

    // 0x140cb74d6: or rsi, rdx
    rsi = v4476;

    // 0x140cb74d9: or rsi, rax
    rsi = t118;

    // 0x140cb74e6: imul rax, rsi
    rax = t119;

    // 0x140cb74f4: add rcx, rax
    rcx = t120;

    // 0x140cb74f7: mov r14, rcx
    r14 = v4500;

    // 0x140cb7531: mov r11, r8
    r11 = v3422;

    // 0x140cb7534: imul r14, qword ptr [r8 + 0x120]
    r14 = t121;

    // 0x140cb7543: imul rsi, rdx
    rsi = t122;

    // 0x140cb7547: sub r10, rsi
    r10 = t123;

    // 0x140cb754a: add rcx, r10
    rcx = t124;

    // 0x140cb754d: mov rdi, r10
    rdi = v4577;

    // 0x140cb7550: mov r10, qword ptr [rbp - 0x50]
    r10 = v3312;

    // 0x140cb7554: imul rcx, r10
    rcx = v4585;

    // 0x140cb757e: add rax, rdi
    rax = t125;

    // 0x140cb7581: sub rax, rcx
    rax = t126;

    // 0x140cb758e: add r14, rax
    r14 = t127;

    // 0x140cb7591: mov r8, qword ptr [rbp - 0x48]
    r8 = v3344;

    // 0x140cb75bf: add rax, rdi
    rax = t128;

    // 0x140cb75c2: sub rax, rcx
    rax = t129;

    // 0x140cb75c5: sub rax, r14
    rax = v4719;

    // 0x140cb75d2: add rdi, rax
    rdi = t130;

    // 0x140cb75dc: add rsi, rax
    rsi = t131;

    // 0x140cb75df: add rsi, rcx
    rsi = t132;

    // 0x140cb75e2: add rsi, r14
    rsi = v4755;

    // 0x140cb75f6: mov r14, r9
    r14 = v2818;

    // 0x140cb7619: imul rcx, r10
    rcx = v4812;

    // 0x140cb7658: sub rax, rdx
    rax = v4883;

    // 0x140cb7674: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x140cb7682: add rcx, rdx
    rcx = v4941;

    // 0x140cb7692: mov rdi, rax
    rdi = v4959;

    // 0x140cb769f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2917;

    // 0x140cb76a3: xor rdx, rax
    rdx = t133;

    // 0x140cb76a6: imul rdx, rax
    rdx = t134;

    // 0x140cb76aa: mov rcx, rdx
    rcx = v4980;

    // 0x140cb76ad: shr rcx, 0x3c
    rcx = t135;

    // 0x140cb76b1: mov rsi, rdx
    rsi = v4980;

    // 0x140cb76b4: shr rsi, 0x20
    rsi = t136;

    // 0x140cb76b8: shr rsi, cl
    rsi = t137;

    // 0x140cb76bb: add rdi, r10
    rdi = v4967;

    // 0x140cb76c2: xor rsi, rdx
    rsi = t138;

    // 0x140cb76c5: imul rsi, rax
    rsi = t139;

    // 0x140cb76c9: xor rsi, qword ptr [rbp - 0x60]
    rsi = t140;

    // 0x140cb76d7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3382;

    // 0x140cb76de: xor rdx, rax
    rdx = v5046;

    // 0x140cb76e5: mov rcx, rdx
    rcx = v5057;

    // 0x140cb76ec: mov r9, rdx
    r9 = v5057;

    // 0x140cb7700: add rcx, rsi
    rcx = t141;

    // 0x140cb770e: imul rcx, qword ptr [rbp - 0x28]
    rcx = t142;

    // 0x140cb771d: sub rax, rcx
    rax = t143;

    // 0x140cb7720: imul rax, r12
    rax = v5120;

    // 0x140cb7724: add rax, rcx
    rax = t144;

    // 0x140cb7727: sub r9, rax
    r9 = t145;

    // 0x140cb7734: add rsi, r9
    rsi = t146;

    // 0x140cb773b: add rsi, rax
    rsi = v5132;

    // 0x140cb7748: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3727;

    // 0x140cb774f: xor rdx, rax
    rdx = t147;

    // 0x140cb7752: imul rdx, rax
    rdx = t148;

    // 0x140cb7756: mov rcx, rdx
    rcx = v5181;

    // 0x140cb7759: shr rcx, 0x3c
    rcx = t149;

    // 0x140cb775d: mov r9, rdx
    r9 = v5181;

    // 0x140cb7760: shr r9, 0x20
    r9 = t150;

    // 0x140cb7764: shr r9, cl
    r9 = t151;

    // 0x140cb7767: xor r9, rdx
    r9 = t152;

    // 0x140cb776a: imul r9, rax
    r9 = t153;

    // 0x140cb776e: xor r9, qword ptr [rbp - 0x40]
    r9 = t154;

    // 0x140cb777c: sub rdx, rsi
    rdx = t155;

    // 0x140cb7784: sub r9, rsi
    r9 = t156;

    // 0x140cb7787: sub r9, rdx
    r9 = v5242;

    // 0x140cb7794: add rdi, r9
    rdi = t157;

    // 0x140cb7797: mov r8, qword ptr [rbp - 0x98]
    r8 = v4047;

    // 0x140cb779e: mov rax, r8
    rax = v5268;

    // 0x140cb77ab: xor rax, r10
    rax = t158;

    // 0x140cb77ae: imul rax, r10
    rax = t159;

    // 0x140cb77b2: mov rcx, rax
    rcx = v5281;

    // 0x140cb77b5: shr rcx, 0x3c
    rcx = t160;

    // 0x140cb77b9: mov r9, rax
    r9 = v5281;

    // 0x140cb77bc: shr r9, 0x20
    r9 = t161;

    // 0x140cb77c0: shr r9, cl
    r9 = t162;

    // 0x140cb77c3: xor r9, rax
    r9 = t163;

    // 0x140cb77c6: imul r9, r10
    r9 = t164;

    // 0x140cb77ca: xor r9, rbx
    r9 = t165;

    // 0x140cb77d6: add rax, rsi
    rax = v5162;

    // 0x140cb77d9: sub r9, rsi
    r9 = t166;

    // 0x140cb77dc: sub r9, rdx
    r9 = v5342;

    // 0x140cb77df: sub r9, rdi
    r9 = v5350;

    // 0x140cb77ec: sub rcx, rax
    rcx = t167;

    // 0x140cb77f4: sub r9, rcx
    r9 = v5358;

    // 0x140cb7801: add rdx, r9
    rdx = t168;

    // 0x140cb7804: mov r10, r11
    r10 = v4556;

    // 0x140cb7807: mov rsi, qword ptr [r11]
    rsi = v2710;

    // 0x140cb780e: add rax, rsi
    rax = t169;

    // 0x140cb7811: add rax, rcx
    rax = v5413;

    // 0x140cb781e: add rcx, rax
    rcx = t170;

    // 0x140cb7826: add rcx, rdx
    rcx = v5431;

    // 0x140cb7835: mov rsi, r8
    rsi = v5268;

    // 0x140cb7838: mov eax, esi
    rax = t171;

    // 0x140cb783a: and eax, 0x9478a2
    rax = t172;

    // 0x140cb783f: add eax, eax
    rax = t173;

    // 0x140cb7846: lea edx, [r8 + rcx]
    rdx = t174;

    // 0x140cb7850: and edx, r12d
    rdx = t175;

    // 0x140cb7853: neg eax
    rax = t176;

    // 0x140cb7855: lea ebx, [r8 + rax]
    rbx = t177;

    // 0x140cb7859: add ebx, 0x109478a2
    rbx = t178;

    // 0x140cb785f: and ebx, r12d
    rbx = t179;

    // 0x140cb7862: mov rax, r8
    rax = v5268;

    // 0x140cb7865: shr rax, 0x1d
    rax = t180;

    // 0x140cb7869: mov rdi, rax
    rdi = v5543;

    // 0x140cb7873: mov r15, r8
    r15 = v5268;

    // 0x140cb7876: mov r14, r8
    r14 = v5268;

    // 0x140cb7879: shr r15, 0x1c
    r15 = t181;

    // 0x140cb787d: mov eax, r15d
    rax = t182;

    // 0x140cb7880: and eax, 0x150d2c41
    rax = t183;

    // 0x140cb7889: setb sil
    rsi = t184;

    // 0x140cb7892: seta r11b
    r11 = t185;

    // 0x140cb7896: lea r9d, [rsi + rdi]
    r9 = t186;

    // 0x140cb78a0: lea edx, [r9 + r8]
    rdx = t187;

    // 0x140cb78a4: mov ecx, edx
    rcx = t187;

    // 0x140cb78a6: sub edx, eax
    rdx = t188;

    // 0x140cb78a8: sub edx, r11d
    rdx = t189;

    // 0x140cb78ab: mov edi, edx
    rdi = t189;

    // 0x140cb78ad: shl rdx, 0x1d
    rdx = t190;

    // 0x140cb78b1: or rbx, rdx
    rbx = t191;

    // 0x140cb78b4: and ecx, r12d
    rcx = t192;

    // 0x140cb78b7: and edi, r12d
    rdi = t193;

    // 0x140cb78ba: mov r13, r14
    r13 = v5565;

    // 0x140cb78bd: shr r14, 0x3a
    r14 = t194;

    // 0x140cb78c8: mov rdx, r13
    rdx = v5679;

    // 0x140cb78cb: shr rdx, 0x39
    rdx = t195;

    // 0x140cb78d6: and dl, 0x3a
    rdx = t196;

    // 0x140cb78dc: setb r8b
    r8 = t197;

    // 0x140cb78e7: sete r9b
    r9 = t198;

    // 0x140cb78eb: and sil, r9b
    rsi = t199;

    // 0x140cb78ee: or sil, r8b
    rsi = t200;

    // 0x140cb78f1: add eax, r11d
    rax = t201;

    // 0x140cb78f4: neg eax
    rax = t202;

    // 0x140cb78fb: sete al
    rax = t203;

    // 0x140cb78fe: and r11b, al
    r11 = t204;

    // 0x140cb790a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3242;

    // 0x140cb790e: lea rdi, [rcx + rax]
    rdi = t205;

    // 0x140cb7912: mov rcx, r10
    rcx = v5398;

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
    rdi = t206;

    // 0x140cb7969: or dil, r11b
    rdi = t207;

    // 0x140cb796c: or dil, dl
    rdi = t208;

    // 0x140cb796f: add sil, r14b
    rsi = t209;

    // 0x140cb7972: sub sil, dil
    rsi = t210;

    // 0x140cb7975: add sil, 0x1d
    rsi = t211;

    // 0x140cb7979: movzx edx, sil
    rdx = t212;

    // 0x140cb797d: shl rdx, 0x3a
    rdx = t213;

    // 0x140cb798b: and rbx, rcx
    rbx = t214;

    // 0x140cb798e: or rbx, rdx
    rbx = t215;

    // 0x140cb79aa: sub rbx, rax
    rbx = t216;

    // 0x140cb79ad: imul rbx, qword ptr [rbp - 0x28]
    rbx = t217;

    // 0x140cb79b2: add rax, rbx
    rax = t218;

    // 0x140cb79b5: sub r9, rax
    r9 = t219;

    // 0x140cb79b8: imul r9, qword ptr [rbp - 0x90]
    r9 = v6011;

    // 0x140cb79c0: add rbx, r9
    rbx = t220;

    // 0x140cb79c3: neg rbx
    rbx = t221;

    // 0x140cb79c6: mov rdi, rbx
    rdi = v6031;

    // 0x140cb79d1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2792;

    // 0x140cb79d8: sub r8, rax
    r8 = t222;

    // 0x140cb79db: add r8, rcx
    r8 = t223;

    // 0x140cb79de: sub r8, r9
    r8 = t224;

    // 0x140cb79e1: sub r8, rdi
    r8 = v6063;

    // 0x140cb79ee: add r8, rcx
    r8 = t225;

    // 0x140cb79f6: sub r13, rax
    r13 = t226;

    // 0x140cb79f9: sub r13, r9
    r13 = t227;

    // 0x140cb79fc: sub r13, rdi
    r13 = v6101;

    // 0x140cb79ff: add rdi, r8
    rdi = v6089;

    // 0x140cb7a02: sub r13, r8
    r13 = v6109;

    // 0x140cb7a05: add r9, rax
    r9 = t228;

    // 0x140cb7a08: sub rbx, rdi
    rbx = v6031;

    // 0x140cb7a0b: add r9, rdi
    r9 = v6133;

    // 0x140cb7a0e: mov rax, rbx
    rax = v6141;

    // 0x140cb7a11: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4091;

    // 0x140cb7a19: sub r13, rax
    r13 = v6125;

    // 0x140cb7a1c: sub rbx, rax
    rbx = v6141;

    // 0x140cb7a1f: add r9, rax
    r9 = v6149;

    // 0x140cb7a27: sub rbx, r13
    rbx = v6173;

    // 0x140cb7a2a: add r9, r13
    r9 = v6181;

    // 0x140cb7a32: add r9, rbx
    r9 = v6201;

    // 0x140cb7a3f: mov r11, qword ptr [rbp - 0x98]
    r11 = v4047;

    // 0x140cb7a46: and rdx, r11
    rdx = t229;

    // 0x140cb7a49: add rdx, rdx
    rdx = t230;

    // 0x140cb7a56: add rax, r11
    rax = t231;

    // 0x140cb7a59: mov rdi, rax
    rdi = v6242;

    // 0x140cb7a5c: sub rax, rdx
    rax = t232;

    // 0x140cb7a69: mov rdx, r11
    rdx = v6223;

    // 0x140cb7a6c: and rdx, rsi
    rdx = t233;

    // 0x140cb7a6f: and rdi, rsi
    rdi = t234;

    // 0x140cb7a72: mov r14, r11
    r14 = v6223;

    // 0x140cb7a75: shr r14, 0x27
    r14 = t235;

    // 0x140cb7a79: mov r8, r11
    r8 = v6223;

    // 0x140cb7a7c: shr r8, 0x26
    r8 = t236;

    // 0x140cb7a80: and r8d, 0x83e215
    r8 = t237;

    // 0x140cb7a8a: adc r14d, 0
    r14 = t238;

    // 0x140cb7a8e: and rax, rsi
    rax = t239;

    // 0x140cb7a94: sbb r14d, r8d
    r14 = t240;

    // 0x140cb7a97: add r14d, 0x141f10a
    r14 = t241;

    // 0x140cb7a9e: shl r14, 0x27
    r14 = t242;

    // 0x140cb7aa2: or r14, rax
    r14 = t243;

    // 0x140cb7aa5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5822;

    // 0x140cb7aa9: sub rdx, r14
    rdx = t244;

    // 0x140cb7ab7: mov rax, qword ptr [rbp - 0x88]
    rax = v4618;

    // 0x140cb7abe: or rax, rbx
    rax = v6398;

    // 0x140cb7ac1: or rax, rcx
    rax = v6400;

    // 0x140cb7ac4: or rax, qword ptr [rbp - 0xb0]
    rax = v6407;

    // 0x140cb7ad2: imul rdx, rax
    rdx = v6370;

    // 0x140cb7ad6: add rdx, r14
    rdx = t245;

    // 0x140cb7ae2: mov edx, r11d
    rdx = t246;

    // 0x140cb7ae5: and edx, eax
    rdx = t247;

    // 0x140cb7ae7: add edx, edx
    rdx = t248;

    // 0x140cb7ae9: neg edx
    rdx = t249;

    // 0x140cb7aeb: lea r8d, [r11 + rdx]
    r8 = t250;

    // 0x140cb7aef: add r8d, 0xee325fa
    r8 = t251;

    // 0x140cb7af6: lea edx, [r11 + rax]
    rdx = t252;

    // 0x140cb7afa: and edx, r12d
    rdx = t253;

    // 0x140cb7afd: and r8d, r12d
    r8 = t254;

    // 0x140cb7b00: and r15d, 0xfe04ef8
    r15 = t255;

    // 0x140cb7b0c: setb r13b
    r13 = t256;

    // 0x140cb7b15: seta cl
    rcx = t257;

    // 0x140cb7b18: mov rax, qword ptr [rbp - 0x110]
    rax = v4763;

    // 0x140cb7b1f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4909;

    // 0x140cb7b23: mov r11, qword ptr [rbp - 0x48]
    r11 = v5009;

    // 0x140cb7b2b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5543;

    // 0x140cb7b32: add edi, r13d
    rdi = t258;

    // 0x140cb7b3b: lea eax, [rdi + r11]
    rax = t259;

    // 0x140cb7b3f: mov edx, eax
    rdx = t259;

    // 0x140cb7b41: and edx, r12d
    rdx = t260;

    // 0x140cb7b44: sub eax, r15d
    rax = t261;

    // 0x140cb7b47: sub eax, ecx
    rax = t262;

    // 0x140cb7b49: and r12d, eax
    r12 = t263;

    // 0x140cb7b4c: shl rax, 0x1d
    rax = t264;

    // 0x140cb7b50: or r8, rax
    r8 = t265;

    // 0x140cb7b53: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5701;

    // 0x140cb7b5a: and sil, 0x1f
    rsi = t266;

    // 0x140cb7b61: setb al
    rax = t267;

    // 0x140cb7b6a: sete r11b
    r11 = t268;

    // 0x140cb7b6e: and r13b, r11b
    r13 = t269;

    // 0x140cb7b71: or r13b, al
    r13 = t270;

    // 0x140cb7b77: mov rax, qword ptr [rbp - 0x18]
    rax = v5443;

    // 0x140cb7b7b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5398;

    // 0x140cb7b89: seta al
    rax = t271;

    // 0x140cb7b8c: or r15d, ecx
    r15 = t272;

    // 0x140cb7b8f: neg r15d
    r15 = t273;

    // 0x140cb7b99: sete dl
    rdx = t274;

    // 0x140cb7b9c: and cl, dl
    rcx = t275;

    // 0x140cb7b9e: or cl, al
    rcx = t276;

    // 0x140cb7ba0: add cl, sil
    rcx = t277;

    // 0x140cb7ba3: add r13b, byte ptr [rbp - 0xe0]
    r13 = t278;

    // 0x140cb7baa: sub r13b, cl
    r13 = t279;

    // 0x140cb7bb7: and r8, rax
    r8 = t280;

    // 0x140cb7bba: add r13b, 0x2f
    r13 = t281;

    // 0x140cb7bbe: movzx eax, r13b
    rax = t282;

    // 0x140cb7bc2: shl rax, 0x3a
    rax = t283;

    // 0x140cb7bc6: or r8, rax
    r8 = t284;

    // 0x140cb7bc9: mov rax, qword ptr [rbp - 0x118]
    rax = v4689;

    // 0x140cb7bd0: or rax, rbx
    rax = v6819;

    // 0x140cb7bd3: or rax, qword ptr [rbp - 0x20]
    rax = v6821;

    // 0x140cb7bd7: mov r15, qword ptr [rbp - 0xf8]
    r15 = v5835;

    // 0x140cb7bde: mov rcx, r15
    rcx = v6835;

    // 0x140cb7be1: sub rcx, r8
    rcx = t285;

    // 0x140cb7be4: imul rcx, rax
    rcx = v6839;

    // 0x140cb7be8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3382;

    // 0x140cb7bef: mov rax, r11
    rax = v6851;

    // 0x140cb7bfa: mov rdx, r10
    rdx = v5848;

    // 0x140cb7bfd: shr r10, 0x22
    r10 = t286;

    // 0x140cb7c05: add r10, rax
    r10 = v6862;

    // 0x140cb7c08: add rcx, r8
    rcx = t287;

    // 0x140cb7c15: and rdx, rax
    rdx = t288;

    // 0x140cb7c1b: mov r13, r11
    r13 = v6851;

    // 0x140cb7c21: mov rbx, r10
    rbx = v6879;

    // 0x140cb7c2c: add rbx, rax
    rbx = v6913;

    // 0x140cb7c32: mov rax, qword ptr [rbp - 0x10]
    rax = v6436;

    // 0x140cb7c36: mov r11, rdi
    r11 = v6694;

    // 0x140cb7c3d: mov rdi, rbx
    rdi = v6934;

    // 0x140cb7c40: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3727;

    // 0x140cb7c4a: add rdi, rdi
    rdi = v6969;

    // 0x140cb7c4d: lea rax, [rbx + r12]
    rax = v6967;

    // 0x140cb7c51: mov rdx, rax
    rdx = v6984;

    // 0x140cb7c54: sub rax, rdi
    rax = v6984;

    // 0x140cb7c5b: mov rdi, rbx
    rdi = v6934;

    // 0x140cb7c69: mov rdi, r12
    rdi = v6967;

    // 0x140cb7c6c: shr rdi, 0x26
    rdi = t289;

    // 0x140cb7c70: mov r9, rbx
    r9 = v6934;

    // 0x140cb7c86: and rdx, rsi
    rdx = t290;

    // 0x140cb7c89: mov rdi, r12
    rdi = v6967;

    // 0x140cb7c8c: shr rdi, 0x27
    rdi = t291;

    // 0x140cb7c93: adc r10d, edi
    r10 = t292;

    // 0x140cb7c96: and rax, rsi
    rax = t293;

    // 0x140cb7c9c: sbb r10d, ebx
    r10 = t292;

    // 0x140cb7ca3: shl r10, 0x27
    r10 = t294;

    // 0x140cb7ca7: or r10, rax
    r10 = t295;

    // 0x140cb7caa: mov rax, r13
    rax = v6911;

    // 0x140cb7cad: sub rax, r10
    rax = t296;

    // 0x140cb7cb0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6414;

    // 0x140cb7cb7: imul rax, rsi
    rax = v7143;

    // 0x140cb7cbb: add rax, r10
    rax = t297;

    // 0x140cb7cc5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5973;

    // 0x140cb7cd0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5852;

    // 0x140cb7cd7: sub rcx, rdx
    rcx = t298;

    // 0x140cb7ce4: add rax, rcx
    rax = t299;

    // 0x140cb7ce7: imul rax, rsi
    rax = v7198;

    // 0x140cb7cf8: add rdx, rax
    rdx = t300;

    // 0x140cb7d02: mov rax, qword ptr [rbp - 0x120]
    rax = v4558;

    // 0x140cb7d10: mov rsi, r11
    rsi = v6952;

    // 0x140cb7d13: mov rax, qword ptr [rbp - 0x140]
    rax = v2993;

    // 0x140cb7d1a: or rax, qword ptr [rbp - 0x128]
    rax = t301;

    // 0x140cb7d21: or rax, qword ptr [rbp - 0x138]
    rax = t302;

    // 0x140cb7d28: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3719;

    // 0x140cb7d2f: or rax, rbx
    rax = v7263;

    // 0x140cb7d32: mov r9, qword ptr [rbp - 0x130]
    r9 = v3206;

    // 0x140cb7d39: mov r11, qword ptr [rbp - 0x80]
    r11 = v4091;

    // 0x140cb7d3d: or r9, r11
    r9 = v7279;

    // 0x140cb7d40: or r9, rax
    r9 = t303;

    // 0x140cb7d46: mov rdi, qword ptr [rbp - 0x148]
    rdi = v2805;

    // 0x140cb7d4d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5953;

    // 0x140cb7d51: sub rdi, rdx
    rdi = t304;

    // 0x140cb7d54: imul r9, rdi
    r9 = t305;

    // 0x140cb7d58: mov rcx, rax
    rcx = v7297;

    // 0x140cb7d5b: sub rcx, rdx
    rcx = t306;

    // 0x140cb7d5e: add rdx, r9
    rdx = t307;

    // 0x140cb7d61: sub rcx, r9
    rcx = t308;

    // 0x140cb7d64: sub rdi, r9
    rdi = t309;

    // 0x140cb7d6c: add rdx, rcx
    rdx = v7325;

    // 0x140cb7d6f: sub rdi, rcx
    rdi = v7341;

    // 0x140cb7d72: mov r13, qword ptr [rbp - 0x20]
    r13 = v4361;

    // 0x140cb7d7a: add rdi, rdx
    rdi = v7353;

    // 0x140cb7d7d: mov r9, rsi
    r9 = v7252;

    // 0x140cb7d87: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6378;

    // 0x140cb7d8e: sub r12, rax
    r12 = v6967;

    // 0x140cb7d91: sub r14, rax
    r14 = v6361;

    // 0x140cb7d9a: mov rdi, rbx
    rdi = v7270;

    // 0x140cb7d9d: or rcx, rbx
    rcx = v7270;

    // 0x140cb7da4: add rax, rcx
    rax = v7439;

    // 0x140cb7da7: sub r14, rcx
    r14 = v7413;

    // 0x140cb7daa: sub r12, rcx
    r12 = v7405;

    // 0x140cb7dad: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4412;

    // 0x140cb7db5: add rax, r14
    rax = v7469;

    // 0x140cb7db8: mov rcx, r12
    rcx = v7459;

    // 0x140cb7dbb: sub rcx, r14
    rcx = v7481;

    // 0x140cb7dbe: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4394;

    // 0x140cb7dc5: or rsi, r11
    rsi = v7281;

    // 0x140cb7dcc: add rcx, rax
    rcx = v7473;

    // 0x140cb7dd6: mov r12, r9
    r12 = v7383;

    // 0x140cb7dd9: mov rax, qword ptr [rbp - 0x58]
    rax = v5865;

    // 0x140cb7ddd: mov r14, qword ptr [rbp - 0x100]
    r14 = v5880;

    // 0x140cb7de4: sub r14, rax
    r14 = t310;

    // 0x140cb7de7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3224;

    // 0x140cb7deb: imul r14, rcx
    r14 = t311;

    // 0x140cb7def: add rax, r14
    rax = t312;

    // 0x140cb7df2: sub r15, rax
    r15 = t313;

    // 0x140cb7df5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3602;

    // 0x140cb7dfc: imul r15, rsi
    r15 = v7551;

    // 0x140cb7e00: add r14, r15
    r14 = t314;

    // 0x140cb7e03: add r15, rax
    r15 = t315;

    // 0x140cb7e06: neg r14
    r14 = t316;

    // 0x140cb7e09: mov rax, r14
    rax = v7581;

    // 0x140cb7e10: sub r10, r15
    r10 = t317;

    // 0x140cb7e13: sub r10, rax
    r10 = v7595;

    // 0x140cb7e1a: sub r8, r15
    r8 = t318;

    // 0x140cb7e1d: sub r8, rax
    r8 = v7615;

    // 0x140cb7e20: add rax, r10
    rax = v7611;

    // 0x140cb7e23: sub r8, r10
    r8 = v7623;

    // 0x140cb7e26: sub r14, rax
    r14 = v7581;

    // 0x140cb7e29: add r15, rax
    r15 = v7573;

    // 0x140cb7e2c: mov rax, r14
    rax = v7647;

    // 0x140cb7e33: sub r8, rax
    r8 = v7639;

    // 0x140cb7e36: sub r14, rax
    r14 = v7647;

    // 0x140cb7e39: add r15, rax
    r15 = v7655;

    // 0x140cb7e3c: mov r10, qword ptr [rbp - 0x30]
    r10 = v4379;

    // 0x140cb7e44: sub r14, r8
    r14 = v7677;

    // 0x140cb7e47: add r15, r8
    r15 = v7685;

    // 0x140cb7e4e: add r15, r14
    r15 = v7707;

    // 0x140cb7e77: imul rax, rcx
    rax = t319;

    // 0x140cb7e85: imul rdx, rcx
    rdx = t320;

    // 0x140cb7e93: add rcx, rdx
    rcx = t321;

    // 0x140cb7e96: imul rcx, rsi
    rcx = v7773;

    // 0x140cb7e9a: sub rdx, rcx
    rdx = t322;

    // 0x140cb7ea7: add rsi, rdx
    rsi = t323;

    // 0x140cb7eae: sub rdx, rsi
    rdx = v7785;

    // 0x140cb7ebb: add rdi, rdx
    rdi = t324;

    // 0x140cb7ec2: sub rdx, rdi
    rdx = v7807;

    // 0x140cb7ecf: add r8, rdx
    r8 = t325;

    // 0x140cb7ed6: sub rdx, r8
    rdx = v7829;

    // 0x140cb7ee3: add r9, rdx
    r9 = t326;

    // 0x140cb7eea: sub rdx, r9
    rdx = v7851;

    // 0x140cb7ef7: add r10, rdx
    r10 = t327;

    // 0x140cb7efe: add rax, qword ptr [rbp - 0x70]
    rax = t328;

    // 0x140cb7f02: add rax, rcx
    rax = t329;

    // 0x140cb7f05: add rax, rsi
    rax = v7903;

    // 0x140cb7f08: add rax, rdi
    rax = v7911;

    // 0x140cb7f0b: add rax, r8
    rax = v7919;

    // 0x140cb7f0e: add rax, r9
    rax = v7927;

    // 0x140cb7f11: add rax, r10
    rax = v7935;

    // 0x140cb7f1e: add rcx, rax
    rcx = t330;

    // 0x140cb7f21: add rcx, qword ptr [rbp - 0x18]
    rcx = t331;

    // 0x140cb7f2c: pop rbp
    rbp = v2057;

    // 0x1403c4164: mov rsp, r12
    rsp = v7523;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6213;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6950;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6887;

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
    rax = v7157;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7220;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7239;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7375;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7504;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7719;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fc4a: mov rax, rcx
    rax = v7995;

    // 0x14000fc4d: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000fc57: mov r9, rdx
    r9 = v8051;

    // 0x14000fc5a: imul r9, r8
    r9 = t332;

    // 0x14000fc5e: mov r10, r9
    r10 = v8111;

    // 0x14000fc61: shr r10, 0x20
    r10 = t333;

    // 0x14000fc65: mov rcx, r9
    rcx = v8111;

    // 0x14000fc68: shr rcx, 0x3c
    rcx = t334;

    // 0x14000fc6c: shr r10, cl
    r10 = t335;

    // 0x14000fc6f: xor r10, r9
    r10 = t336;

    // 0x14000fc72: imul r10, r8
    r10 = t337;

    // 0x14000fc76: xor r10, rdx
    r10 = t338;

    // 0x14000fc79: mov bl, byte ptr [rax + 8]
    rbx = t339;

    // 0x14000fc7c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000fc8f: imul rax, r10
    rax = t340;

    // 0x14000fc9d: xor rcx, rdx
    rcx = t341;

    // 0x14000fca0: xor rcx, rax
    rcx = t342;

    // 0x14000fcad: imul rax, r10
    rax = t343;

    // 0x14000fcb8: sub rdx, rax
    rdx = t344;

    // 0x14000fcbb: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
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
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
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
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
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
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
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
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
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
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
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

    // 0x140436687: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418a8bf0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418a8c01: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140cb6f4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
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
    *(uint8_t*)0x7fff001fecef = t429;
    *(uint8_t*)0x7fff001fecee = t430;
    *(uint8_t*)0x7fff001feced = t431;
    *(uint8_t*)0x7fff001fecec = t432;
    *(uint8_t*)0x7fff001feceb = t433;
    *(uint8_t*)0x7fff001fecea = t434;
    *(uint8_t*)0x7fff001fece9 = t435;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x140cb6fa6: mov ecx, ecx
    *(bytes<0>*)<sym> = t436;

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
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t433;
    *(uint8_t*)0x7fff001fee1a = t434;
    *(uint8_t*)0x7fff001fee19 = t435;
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x140cb7058: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t441;
    *(uint8_t*)0x7fff001fedd6 = t442;
    *(uint8_t*)0x7fff001fedd5 = t443;
    *(uint8_t*)0x7fff001fedd4 = t444;
    *(uint8_t*)0x7fff001fedd3 = t445;
    *(uint8_t*)0x7fff001fedd2 = t446;
    *(uint8_t*)0x7fff001fedd1 = t447;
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
    *(bytes<0>*)<sym> = t448;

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
    *(bytes<0>*)<sym> = t449;

    // 0x140cb70cf: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t450;
    *(uint8_t*)0x7fff001fee0e = t451;
    *(uint8_t*)0x7fff001fee0d = t452;
    *(uint8_t*)0x7fff001fee0c = t453;
    *(uint8_t*)0x7fff001fee0b = t454;
    *(uint8_t*)0x7fff001fee0a = t455;
    *(uint8_t*)0x7fff001fee09 = t456;
    *(uint64_t*)0x7fff001fee08 = v3224;

    // 0x140cb70d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v3242;

    // 0x140cb70e5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x17d84ae6d19974a7;

    // 0x140cb70e8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140cb70f8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x17d84ae6d19974a8;

    // 0x140cb7112: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t464;
    *(uint8_t*)0x7fff001fedce = t465;
    *(uint8_t*)0x7fff001fedcd = t466;
    *(uint8_t*)0x7fff001fedcc = t467;
    *(uint8_t*)0x7fff001fedcb = t468;
    *(uint8_t*)0x7fff001fedca = t469;
    *(uint8_t*)0x7fff001fedc9 = t470;
    *(uint64_t*)0x7fff001fedc8 = v3308;

    // 0x140cb7122: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed8f025616464c96;

    // 0x140cb7137: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa22be6f5874630be;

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
    *(uint8_t*)0x7fff001fed8f = t471;
    *(uint8_t*)0x7fff001fed8e = t472;
    *(uint8_t*)0x7fff001fed8d = t473;
    *(uint8_t*)0x7fff001fed8c = t474;
    *(uint8_t*)0x7fff001fed8b = t475;
    *(uint8_t*)0x7fff001fed8a = t476;
    *(uint8_t*)0x7fff001fed89 = t477;
    *(uint64_t*)0x7fff001fed88 = v3727;

    // 0x140cb730e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t478;
    *(uint8_t*)0x7fff001fedf6 = t479;
    *(uint8_t*)0x7fff001fedf5 = t480;
    *(uint8_t*)0x7fff001fedf4 = t481;
    *(uint8_t*)0x7fff001fedf3 = t482;
    *(uint8_t*)0x7fff001fedf2 = t483;
    *(uint8_t*)0x7fff001fedf1 = t484;
    *(uint64_t*)0x7fff001fedf0 = v3823;

    // 0x140cb731f: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3344;

    // 0x140cb7371: cmp r12, rax
    *(bytes<0>*)<sym> = t485;

    // 0x140cb73aa: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4091;

    // 0x140cb73fe: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t486;
    *(uint8_t*)0x7fff001fed9e = t487;
    *(uint8_t*)0x7fff001fed9d = t488;
    *(uint8_t*)0x7fff001fed9c = t489;
    *(uint8_t*)0x7fff001fed9b = t490;
    *(uint8_t*)0x7fff001fed9a = t491;
    *(uint8_t*)0x7fff001fed99 = t492;
    *(uint64_t*)0x7fff001fed98 = v4047;

    // 0x140cb748b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4361;

    // 0x140cb7492: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4379;

    // 0x140cb749c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4394;

    // 0x140cb74a7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4412;

    // 0x140cb74b8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4429;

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
    *(uint8_t*)0x7fff001fed17 = t493;
    *(uint8_t*)0x7fff001fed16 = t494;
    *(uint8_t*)0x7fff001fed15 = t495;
    *(uint8_t*)0x7fff001fed14 = t496;
    *(uint8_t*)0x7fff001fed13 = t497;
    *(uint8_t*)0x7fff001fed12 = t498;
    *(uint8_t*)0x7fff001fed11 = t499;
    *(uint64_t*)0x7fff001fed10 = v4558;

    // 0x140cb7564: cmp r9, rax
    *(bytes<0>*)<sym> = 0xed8f025616464c95;

    // 0x140cb756a: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4618;

    // 0x140cb75a5: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa22be6f5874630bd;

    // 0x140cb75ab: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4689;

    // 0x140cb75e5: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t500;
    *(uint8_t*)0x7fff001fed26 = t501;
    *(uint8_t*)0x7fff001fed25 = t502;
    *(uint8_t*)0x7fff001fed24 = t503;
    *(uint8_t*)0x7fff001fed23 = t504;
    *(uint8_t*)0x7fff001fed22 = t505;
    *(uint8_t*)0x7fff001fed21 = t506;
    *(uint64_t*)0x7fff001fed20 = v4763;

    // 0x140cb764e: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x66;
    *(uint8_t*)0x7fff001fed66 = 0x23;
    *(uint8_t*)0x7fff001fed65 = 0x20;
    *(uint8_t*)0x7fff001fed64 = 0xa5;
    *(uint8_t*)0x7fff001fed63 = 0xfc;
    *(uint8_t*)0x7fff001fed62 = 0xc7;
    *(uint8_t*)0x7fff001fed61 = 0x2d;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x140cb766c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4909;

    // 0x140cb767b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4928;

    // 0x140cb76be: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
    *(uint64_t*)0x7fff001fede8 = v5009;

    // 0x140cb780a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x4e;
    *(uint8_t*)0x7fff001fedd6 = 0xf3;
    *(uint8_t*)0x7fff001fedd5 = 0xfa;
    *(uint8_t*)0x7fff001fedd4 = 0x32;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0xe7;
    *(uint8_t*)0x7fff001fedd1 = 0x23;
    *(uint64_t*)0x7fff001fedd0 = v5400;

    // 0x140cb7829: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t507;
    *(uint8_t*)0x7fff001fee1e = t508;
    *(uint8_t*)0x7fff001fee1d = t509;
    *(uint8_t*)0x7fff001fee1c = t510;
    *(uint8_t*)0x7fff001fee1b = t511;
    *(uint8_t*)0x7fff001fee1a = t512;
    *(uint8_t*)0x7fff001fee19 = t513;
    *(uint64_t*)0x7fff001fee18 = v5443;

    // 0x140cb7838: mov eax, esi
    *(bytes<0>*)<sym> = t514;

    // 0x140cb783a: and eax, 0x9478a2
    *(bytes<0>*)<sym> = t515;

    // 0x140cb783f: add eax, eax
    *(bytes<0>*)<sym> = t516;

    // 0x140cb7846: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t517;

    // 0x140cb7850: and edx, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x140cb7853: neg eax
    *(bytes<0>*)<sym> = t519;

    // 0x140cb7855: lea ebx, [r8 + rax]
    *(bytes<0>*)<sym> = t520;

    // 0x140cb7859: add ebx, 0x109478a2
    *(bytes<0>*)<sym> = t521;

    // 0x140cb785f: and ebx, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x140cb786c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t523;
    *(uint8_t*)0x7fff001fed46 = t524;
    *(uint8_t*)0x7fff001fed45 = t525;
    *(uint8_t*)0x7fff001fed44 = t526;
    *(uint8_t*)0x7fff001fed43 = t527;
    *(uint8_t*)0x7fff001fed42 = t528;
    *(uint8_t*)0x7fff001fed41 = t529;
    *(uint64_t*)0x7fff001fed40 = v5543;

    // 0x140cb787d: mov eax, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x140cb7880: and eax, 0x150d2c41
    *(bytes<0>*)<sym> = t531;

    // 0x140cb7887: cmp edx, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x140cb7890: cmp ebx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x140cb7896: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t534;

    // 0x140cb78a0: lea edx, [r9 + r8]
    *(bytes<0>*)<sym> = t535;

    // 0x140cb78a6: sub edx, eax
    *(bytes<0>*)<sym> = t536;

    // 0x140cb78a8: sub edx, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x140cb78b4: and ecx, r12d
    *(bytes<0>*)<sym> = t538;

    // 0x140cb78b7: and edi, r12d
    *(bytes<0>*)<sym> = t539;

    // 0x140cb78c1: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t540;
    *(uint8_t*)0x7fff001fed56 = t541;
    *(uint8_t*)0x7fff001fed55 = t542;
    *(uint8_t*)0x7fff001fed54 = t543;
    *(uint8_t*)0x7fff001fed53 = t544;
    *(uint8_t*)0x7fff001fed52 = t545;
    *(uint8_t*)0x7fff001fed51 = t546;
    *(uint64_t*)0x7fff001fed50 = v5681;

    // 0x140cb78cf: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t547;
    *(uint8_t*)0x7fff001fed4e = t548;
    *(uint8_t*)0x7fff001fed4d = t549;
    *(uint8_t*)0x7fff001fed4c = t550;
    *(uint8_t*)0x7fff001fed4b = t551;
    *(uint8_t*)0x7fff001fed4a = t552;
    *(uint8_t*)0x7fff001fed49 = t553;
    *(uint64_t*)0x7fff001fed48 = v5701;

    // 0x140cb78d9: cmp ecx, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x140cb78e0: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t555;

    // 0x140cb78f1: add eax, r11d
    *(bytes<0>*)<sym> = t556;

    // 0x140cb78f4: neg eax
    *(bytes<0>*)<sym> = t557;

    // 0x140cb78f6: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t558;

    // 0x140cb7901: cmp edi, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x140cb7915: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v5398;

    // 0x140cb7924: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t560;
    *(uint8_t*)0x7fff001fee26 = t561;
    *(uint8_t*)0x7fff001fee25 = t562;
    *(uint8_t*)0x7fff001fee24 = t563;
    *(uint8_t*)0x7fff001fee23 = t564;
    *(uint8_t*)0x7fff001fee22 = t565;
    *(uint8_t*)0x7fff001fee21 = t566;
    *(uint64_t*)0x7fff001fee20 = v5822;

    // 0x140cb792c: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v5835;

    // 0x140cb7945: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t567;
    *(uint8_t*)0x7fff001fed2e = t568;
    *(uint8_t*)0x7fff001fed2d = t569;
    *(uint8_t*)0x7fff001fed2c = t570;
    *(uint8_t*)0x7fff001fed2b = t571;
    *(uint8_t*)0x7fff001fed2a = t572;
    *(uint8_t*)0x7fff001fed29 = t573;
    *(uint64_t*)0x7fff001fed28 = v5852;

    // 0x140cb7953: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t574;
    *(uint8_t*)0x7fff001fedde = t575;
    *(uint8_t*)0x7fff001feddd = t576;
    *(uint8_t*)0x7fff001feddc = t577;
    *(uint8_t*)0x7fff001feddb = t578;
    *(uint8_t*)0x7fff001fedda = t579;
    *(uint8_t*)0x7fff001fedd9 = t580;
    *(uint64_t*)0x7fff001fedd8 = v5865;

    // 0x140cb795e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5880;

    // 0x140cb7979: movzx edx, sil
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x140cb7991: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t583;
    *(uint8_t*)0x7fff001fedce = t584;
    *(uint8_t*)0x7fff001fedcd = t585;
    *(uint8_t*)0x7fff001fedcc = t586;
    *(uint8_t*)0x7fff001fedcb = t587;
    *(uint8_t*)0x7fff001fedca = t588;
    *(uint8_t*)0x7fff001fedc9 = t589;
    *(uint64_t*)0x7fff001fedc8 = v5953;

    // 0x140cb79a6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xc8;
    *(uint8_t*)0x7fff001fedf6 = 0x4f;
    *(uint8_t*)0x7fff001fedf5 = 0xe2;
    *(uint8_t*)0x7fff001fedf4 = 0x30;
    *(uint8_t*)0x7fff001fedf3 = 0x60;
    *(uint8_t*)0x7fff001fedf2 = 0x52;
    *(uint8_t*)0x7fff001fedf1 = 0x28;
    *(uint64_t*)0x7fff001fedf0 = v5973;

    // 0x140cb7a80: and r8d, 0x83e215
    *(bytes<0>*)<sym> = t590;

    // 0x140cb7a87: cmp rdi, rdx
    *(bytes<0>*)<sym> = t591;

    // 0x140cb7a8a: adc r14d, 0
    *(bytes<0>*)<sym> = t592;

    // 0x140cb7a91: cmp rdi, rax
    *(bytes<0>*)<sym> = t593;

    // 0x140cb7a94: sbb r14d, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x140cb7a97: add r14d, 0x141f10a
    *(bytes<0>*)<sym> = t595;

    // 0x140cb7ab0: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6378;

    // 0x140cb7acb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6414;

    // 0x140cb7ad9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t596;
    *(uint8_t*)0x7fff001fee26 = t597;
    *(uint8_t*)0x7fff001fee25 = t598;
    *(uint8_t*)0x7fff001fee24 = t599;
    *(uint8_t*)0x7fff001fee23 = t600;
    *(uint8_t*)0x7fff001fee22 = t601;
    *(uint8_t*)0x7fff001fee21 = t602;
    *(uint64_t*)0x7fff001fee20 = v6436;

    // 0x140cb7ae2: mov edx, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x140cb7ae5: and edx, eax
    *(bytes<0>*)<sym> = t604;

    // 0x140cb7ae7: add edx, edx
    *(bytes<0>*)<sym> = t605;

    // 0x140cb7ae9: neg edx
    *(bytes<0>*)<sym> = t606;

    // 0x140cb7aeb: lea r8d, [r11 + rdx]
    *(bytes<0>*)<sym> = t607;

    // 0x140cb7aef: add r8d, 0xee325fa
    *(bytes<0>*)<sym> = t608;

    // 0x140cb7af6: lea edx, [r11 + rax]
    *(bytes<0>*)<sym> = t609;

    // 0x140cb7afa: and edx, r12d
    *(bytes<0>*)<sym> = t610;

    // 0x140cb7afd: and r8d, r12d
    *(bytes<0>*)<sym> = t611;

    // 0x140cb7b00: and r15d, 0xfe04ef8
    *(bytes<0>*)<sym> = t612;

    // 0x140cb7b0a: cmp edx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x140cb7b12: cmp r8d, edx
    *(bytes<0>*)<sym> = t614;

    // 0x140cb7b27: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfc;
    *(uint64_t*)0x7fff001ff008 = v6563;

    // 0x140cb7b32: add edi, r13d
    *(bytes<0>*)<sym> = t615;

    // 0x140cb7b3b: lea eax, [rdi + r11]
    *(bytes<0>*)<sym> = t616;

    // 0x140cb7b41: and edx, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x140cb7b44: sub eax, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x140cb7b47: sub eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x140cb7b49: and r12d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x140cb7b5e: cmp edx, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x140cb7b64: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t622;

    // 0x140cb7b74: cmp r12d, edx
    *(bytes<0>*)<sym> = t623;

    // 0x140cb7b82: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t624;
    *(uint8_t*)0x7fff001fee46 = t625;
    *(uint8_t*)0x7fff001fee45 = t626;
    *(uint8_t*)0x7fff001fee44 = t627;
    *(uint8_t*)0x7fff001fee43 = t628;
    *(uint8_t*)0x7fff001fee42 = t629;
    *(uint8_t*)0x7fff001fee41 = t630;
    *(uint64_t*)0x7fff001fee40 = v6692;

    // 0x140cb7b85: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t631;
    *(uint8_t*)0x7fff001fee4e = t632;
    *(uint8_t*)0x7fff001fee4d = t633;
    *(uint8_t*)0x7fff001fee4c = t634;
    *(uint8_t*)0x7fff001fee4b = t635;
    *(uint8_t*)0x7fff001fee4a = t636;
    *(uint8_t*)0x7fff001fee49 = t637;
    *(uint64_t*)0x7fff001fee48 = v6213;

    // 0x140cb7b8c: or r15d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x140cb7b8f: neg r15d
    *(bytes<0>*)<sym> = t639;

    // 0x140cb7b92: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t640;

    // 0x140cb7bbe: movzx eax, r13b
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x140cb7c39: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t643;
    *(uint8_t*)0x7fff001fee76 = t644;
    *(uint8_t*)0x7fff001fee75 = t645;
    *(uint8_t*)0x7fff001fee74 = t646;
    *(uint8_t*)0x7fff001fee73 = t647;
    *(uint8_t*)0x7fff001fee72 = t648;
    *(uint8_t*)0x7fff001fee71 = t649;
    *(uint64_t*)0x7fff001fee70 = v6950;

    // 0x140cb7c90: cmp rdx, r9
    *(bytes<0>*)<sym> = v7060;

    // 0x140cb7c93: adc r10d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x140cb7c99: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140cb7c9f: mov qword ptr [r11 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t651;
    *(uint8_t*)0x7fff001fee8e = t652;
    *(uint8_t*)0x7fff001fee8d = t653;
    *(uint8_t*)0x7fff001fee8c = t654;
    *(uint8_t*)0x7fff001fee8b = t655;
    *(uint8_t*)0x7fff001fee8a = t656;
    *(uint8_t*)0x7fff001fee89 = t657;
    *(uint64_t*)0x7fff001fee88 = v6887;

    // 0x140cb7cbe: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t658;
    *(uint8_t*)0x7fff001fef36 = t659;
    *(uint8_t*)0x7fff001fef35 = t660;
    *(uint8_t*)0x7fff001fef34 = t661;
    *(uint8_t*)0x7fff001fef33 = t662;
    *(uint8_t*)0x7fff001fef32 = t663;
    *(uint8_t*)0x7fff001fef31 = t664;
    *(uint64_t*)0x7fff001fef30 = v7157;

    // 0x140cb7cfb: mov qword ptr [r11 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t665;
    *(uint8_t*)0x7fff001fef46 = t666;
    *(uint8_t*)0x7fff001fef45 = t667;
    *(uint8_t*)0x7fff001fef44 = t668;
    *(uint8_t*)0x7fff001fef43 = t669;
    *(uint8_t*)0x7fff001fef42 = t670;
    *(uint8_t*)0x7fff001fef41 = t671;
    *(uint64_t*)0x7fff001fef40 = v7220;

    // 0x140cb7d09: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t672;
    *(uint8_t*)0x7fff001fef66 = t673;
    *(uint8_t*)0x7fff001fef65 = t674;
    *(uint8_t*)0x7fff001fef64 = t675;
    *(uint8_t*)0x7fff001fef63 = t676;
    *(uint8_t*)0x7fff001fef62 = t677;
    *(uint8_t*)0x7fff001fef61 = t678;
    *(uint64_t*)0x7fff001fef60 = v7239;

    // 0x140cb7d80: mov qword ptr [rsi + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t679;
    *(uint8_t*)0x7fff001fef96 = t680;
    *(uint8_t*)0x7fff001fef95 = t681;
    *(uint8_t*)0x7fff001fef94 = t682;
    *(uint8_t*)0x7fff001fef93 = t683;
    *(uint8_t*)0x7fff001fef92 = t684;
    *(uint8_t*)0x7fff001fef91 = t685;
    *(uint64_t*)0x7fff001fef90 = v7375;

    // 0x140cb7dcf: mov qword ptr [r9 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7504;

    // 0x140cb7e51: mov qword ptr [r9 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v7719;

    // 0x140cb7e66: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xc5;
    *(uint8_t*)0x7fff001fefde = 0xbc;
    *(uint8_t*)0x7fff001fefdd = 0xed;
    *(uint8_t*)0x7fff001fefdc = 0x30;
    *(uint8_t*)0x7fff001fefdb = 0xdf;
    *(uint8_t*)0x7fff001fefda = 0xfc;
    *(uint8_t*)0x7fff001fefd9 = 0xdf;
    *(uint64_t*)0x7fff001fefd8 = v7740;

    // 0x1403c4167: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x41;
    *(uint64_t*)0x7fff001fee38 = 0x1403c416c;

    // 0x1403c4174: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x41;
    *(uint64_t*)0x7fff001feff8 = 0x1403c4178;

    // 0x14000fc44: push rsi
    *(uint8_t*)0x7fff001feff7 = t693;
    *(uint8_t*)0x7fff001feff6 = t694;
    *(uint8_t*)0x7fff001feff5 = t695;
    *(uint8_t*)0x7fff001feff4 = t696;
    *(uint8_t*)0x7fff001feff3 = t697;
    *(uint8_t*)0x7fff001feff2 = t698;
    *(uint8_t*)0x7fff001feff1 = t699;
    *(uint64_t*)0x7fff001feff0 = v8015;

    // 0x14000fc45: push rbx
    *(uint8_t*)0x7fff001fefef = t700;
    *(uint8_t*)0x7fff001fefee = t701;
    *(uint8_t*)0x7fff001fefed = t702;
    *(uint8_t*)0x7fff001fefec = t703;
    *(uint8_t*)0x7fff001fefeb = t704;
    *(uint8_t*)0x7fff001fefea = t705;
    *(uint8_t*)0x7fff001fefe9 = t706;
    *(uint64_t*)0x7fff001fefe8 = v8045;

    // 0x14000fcbb: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xfc;
    *(uint64_t*)0x7fff001fefb8 = 0x14000fcbd;

    // 0xd36bd25bbf05263e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t707;
    *(uint8_t*)0xe076a2a09d959d27 = t707;

    // 0xd36bd25bbf052640: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t708;
    *(uint8_t*)0xe076a2a09d959d27 = t708;

    // 0xd36bd25bbf052642: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t709;
    *(uint8_t*)0xe076a2a09d959d27 = t709;

    // 0xd36bd25bbf052644: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t710;
    *(uint8_t*)0xe076a2a09d959d27 = t710;

    // 0xd36bd25bbf052646: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t711;
    *(uint8_t*)0xe076a2a09d959d27 = t711;

    // 0xd36bd25bbf052648: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t712;
    *(uint8_t*)0xe076a2a09d959d27 = t712;

    // 0xd36bd25bbf05264a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t713;
    *(uint8_t*)0xe076a2a09d959d27 = t713;

    // 0xd36bd25bbf05264c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t714;
    *(uint8_t*)0xe076a2a09d959d27 = t714;

    // 0xd36bd25bbf05264e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t715;
    *(uint8_t*)0xe076a2a09d959d27 = t715;

    // 0xd36bd25bbf052650: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t716;
    *(uint8_t*)0xe076a2a09d959d27 = t716;

    // 0xd36bd25bbf052652: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t717;
    *(uint8_t*)0xe076a2a09d959d27 = t717;

    // 0xd36bd25bbf052654: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t718;
    *(uint8_t*)0xe076a2a09d959d27 = t718;

    // 0xd36bd25bbf052656: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t719;
    *(uint8_t*)0xe076a2a09d959d27 = t719;

    // 0xd36bd25bbf052658: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t720;
    *(uint8_t*)0xe076a2a09d959d27 = t720;

    // 0xd36bd25bbf05265a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t721;
    *(uint8_t*)0xe076a2a09d959d27 = t721;

    // 0xd36bd25bbf05265c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t722;
    *(uint8_t*)0xe076a2a09d959d27 = t722;

    // 0xd36bd25bbf05265e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t723;
    *(uint8_t*)0xe076a2a09d959d27 = t723;

    // 0xd36bd25bbf052660: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t724;
    *(uint8_t*)0xe076a2a09d959d27 = t724;

    // 0xd36bd25bbf052662: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t725;
    *(uint8_t*)0xe076a2a09d959d27 = t725;

    // 0xd36bd25bbf052664: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t726;
    *(uint8_t*)0xe076a2a09d959d27 = t726;

    // 0xd36bd25bbf052666: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t727;
    *(uint8_t*)0xe076a2a09d959d27 = t727;

    // 0xd36bd25bbf052668: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t728;
    *(uint8_t*)0xe076a2a09d959d27 = t728;

    // 0xd36bd25bbf05266a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t729;
    *(uint8_t*)0xe076a2a09d959d27 = t729;

    // 0xd36bd25bbf05266c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t730;
    *(uint8_t*)0xe076a2a09d959d27 = t730;

    // 0xd36bd25bbf05266e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t731;
    *(uint8_t*)0xe076a2a09d959d27 = t731;

    // 0xd36bd25bbf052670: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t732;
    *(uint8_t*)0xe076a2a09d959d27 = t732;

    // 0xd36bd25bbf052672: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t733;
    *(uint8_t*)0xe076a2a09d959d27 = t733;

    // 0xd36bd25bbf052674: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t734;
    *(uint8_t*)0xe076a2a09d959d27 = t734;

    // 0xd36bd25bbf052676: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t735;
    *(uint8_t*)0xe076a2a09d959d27 = t735;

    // 0xd36bd25bbf052678: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t736;
    *(uint8_t*)0xe076a2a09d959d27 = t736;

    // 0xd36bd25bbf05267a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t737;
    *(uint8_t*)0xe076a2a09d959d27 = t737;

    // 0xd36bd25bbf05267c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t738;
    *(uint8_t*)0xe076a2a09d959d27 = t738;

    // 0xd36bd25bbf05267e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t739;
    *(uint8_t*)0xe076a2a09d959d27 = t739;

    // 0xd36bd25bbf052680: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t740;
    *(uint8_t*)0xe076a2a09d959d27 = t740;

    // 0xd36bd25bbf052682: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t741;
    *(uint8_t*)0xe076a2a09d959d27 = t741;

    // 0xd36bd25bbf052684: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t742;
    *(uint8_t*)0xe076a2a09d959d27 = t742;

    // 0xd36bd25bbf052686: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t743;
    *(uint8_t*)0xe076a2a09d959d27 = t743;

    // 0xd36bd25bbf052688: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t744;
    *(uint8_t*)0xe076a2a09d959d27 = t744;

    // 0xd36bd25bbf05268a: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t745;
    *(uint8_t*)0xe076a2a09d959d27 = t745;

    // 0xd36bd25bbf05268c: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t746;
    *(uint8_t*)0xe076a2a09d959d27 = t746;

    // 0xd36bd25bbf05268e: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t747;
    *(uint8_t*)0xe076a2a09d959d27 = t747;

    // 0xd36bd25bbf052690: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t748;
    *(uint8_t*)0xe076a2a09d959d27 = t748;

    // 0xd36bd25bbf052692: add byte ptr [rax], al
    *(uint8_t*)0xe076a2a09d959d27 = t749;
    *(uint8_t*)0xe076a2a09d959d27 = t749;
```
