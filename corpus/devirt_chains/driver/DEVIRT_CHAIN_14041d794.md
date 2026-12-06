# Devirtualized pseudocode — chain driver_14041d794

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d794` |
| seed | `0x4be82e96726be963` |
| insns_emulated | `3715` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f9b967ccf4f3df4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 6443 |
| stmts after lifting | 2327 |
| constant-only writes before fold | 1104 |
| constant-only writes after fold  | 1104 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 567 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x6f9b967ccf4f29b0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x6f9b967ccf4f3df6
```

## CSE common sub-expressions

```
    t1 = (v3036 ^ v3034)
    t2 = (v3038 * v3034)
    t3 = (v3049 >> 0x3c)
    t4 = (v3058 >> 0x20)
    t5 = (v3060 >> (zext<64>(extract<7:0>(v3051)) & 0x3f))
    t6 = (v3076 ^ v3074)
    t7 = (v3080 * v3074)
    t8 = (v3091 >> 0x3c)
    t9 = (v3100 >> 0x20)
   t10 = (v3102 >> (zext<64>(extract<7:0>(v3093)) & 0x3f))
   t11 = (v3067 ^ v3045)
   t12 = (v3116 * v3034)
   t13 = (v3109 ^ v3087)
   t14 = (v3127 * v3074)
   t15 = (v3123 ^ v3134)
   t16 = (v3145 ^ v3138)
   t17 = (v3156 ^ v3154)
   t18 = (v3169 * v3154)
   t19 = (v3180 >> 0x3c)
   t20 = (v3189 >> 0x20)
   t21 = (v3191 >> (zext<64>(extract<7:0>(v3182)) & 0x3f))
   t22 = (v3198 ^ v3176)
   t23 = (v3205 * v3154)
   t24 = (v3212 ^ v3134)
   t25 = (v3236 ^ v3216)
   t26 = (v3238 | v3147)
   t27 = concat(extract<63:8>(v3134), ((v3272 == 1) ? 0x1 : 0x0))
   t28 = (v3278 ^ v3276)
   t29 = (v3280 * v3276)
   t30 = (v3291 >> 0x3c)
   t31 = (v3300 >> 0x20)
   t32 = (v3302 >> (zext<64>(extract<7:0>(v3293)) & 0x3f))
   t33 = (v3309 ^ v3287)
   t34 = (v3316 * v3276)
   t35 = concat(extract<63:8>(v3134), 0x0)
   t36 = (v3323 ^ v3223)
   t37 = concat(0x0, ((v3349 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4052)
   t39 = zext<?>(v4055)
   t40 = zext<?>(v4070)
   t41 = zext<?>(v4073)
   t42 = zext<?>(v4081)
   t43 = zext<?>(v4092)
   t44 = zext<?>(v4095)
   t45 = zext<?>(v4103)
   t46 = zext<?>(v4112)
   t47 = zext<?>(v4115)
   t48 = zext<?>(v4124)
   t49 = (v3566 >> 0x15)
   t50 = zext<?>(v4139)
   t51 = zext<?>(v4153)
   t52 = (v4168 >> 0x14)
   t53 = zext<?>(v4190)
   t54 = concat(0x0, ((v4218 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4243)
   t57 = zext<?>(v4259)
   t58 = zext<?>(v4264)
   t59 = zext<?>(v4273)
   t60 = (v4274 << 0x15)
   t61 = (v4125 | v4284)
   t62 = zext<?>(v4300)
   t63 = zext<?>(v4308)
   t64 = (v4327 >> 0x2a)
   t65 = zext<?>(v4336)
   t66 = zext<?>(v4350)
   t67 = (v4365 >> 0x29)
   t68 = zext<?>(v4385)
   t69 = zext<?>(v4388)
   t70 = concat(0x0, ((v4405 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4429)
   t73 = zext<?>(v4432)
   t74 = zext<?>(v4440)
   t75 = zext<?>(v4455)
   t76 = concat(0x0, ((v4462 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v4466)
   t78 = zext<?>(v4469)
   t79 = concat(0x0, (((~(v4486) & ~(v4490)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4494)
   t81 = zext<?>(v4502)
   t82 = zext<?>(v4513)
   t83 = zext<?>(v4524)
   t84 = zext<?>(v4535)
   t85 = (v4536 << 0x2a)
   t86 = (v4291 & v4553)
   t87 = (v4555 | v4546)
   t88 = zext<?>(v4571)
   t89 = zext<?>(v4579)
   t90 = (v4589 >> 0x3e)
   t91 = (v4587 >> 0x3f)
   t92 = zext<?>(v4616)
   t93 = concat(0x3ffffffff, ((v4628 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((v4425 == 1) ? 0x1 : 0x0) & v4254))
   t95 = concat(0x0, (((v4405 == 1) ? 0x1 : 0x0) | (((v4425 == 1) ? 0x1 : 0x0) & v4254)))
   t96 = concat(extract<63:8>(v4503), ((v4655 == 1) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v4503), (((v4655 == 1) ? 0x1 : 0x0) & (((v4405 == 1) ? 0x1 : 0x0) | (((v4425 == 1) ? 0x1 : 0x0) & v4254))))
   t98 = concat(extract<63:8>(v4503), ((((v4655 == 1) ? 0x1 : 0x0) & (((v4405 == 1) ? 0x1 : 0x0) | (((v4425 == 1) ? 0x1 : 0x0) & v4254))) | ((v4628 == 1) ? 0x1 : 0x0)))
   t99 = concat(extract<63:8>(v4503), (((((v4655 == 1) ? 0x1 : 0x0) & (((v4405 == 1) ? 0x1 : 0x0) | (((v4425 == 1) ? 0x1 : 0x0) & v4254))) | ((v4628 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4616)))
  t100 = concat(0x0, (((v4462 == 1) ? 0x1 : 0x0) & (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((~(v4486) & ~(v4490)) == 1) ? 0x1 : 0x0) | (((v4462 == 1) ? 0x1 : 0x0) & (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0))))
  t102 = zext<?>(v4694)
  t103 = zext<?>(v4702)
  t104 = concat(extract<63:8>(v4617), ((v4716 == 1) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v4617), (((v4716 == 1) ? 0x1 : 0x0) & ((((~(v4486) & ~(v4490)) == 1) ? 0x1 : 0x0) | (((v4462 == 1) ? 0x1 : 0x0) & (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0)))))
  t106 = concat(0x0, (((~(v4729) & ~(v4733)) == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, ((((~(v4729) & ~(v4733)) == 1) ? 0x1 : 0x0) | (((v4716 == 1) ? 0x1 : 0x0) & ((((~(v4486) & ~(v4490)) == 1) ? 0x1 : 0x0) | (((v4462 == 1) ? 0x1 : 0x0) & (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0))))))
  t108 = concat(0x0, (((((~(v4729) & ~(v4733)) == 1) ? 0x1 : 0x0) | (((v4716 == 1) ? 0x1 : 0x0) & ((((~(v4486) & ~(v4490)) == 1) ? 0x1 : 0x0) | (((v4462 == 1) ? 0x1 : 0x0) & (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0))))) ^ (((((v4655 == 1) ? 0x1 : 0x0) & (((v4405 == 1) ? 0x1 : 0x0) | (((v4425 == 1) ? 0x1 : 0x0) & v4254))) | ((v4628 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4616))))
  t109 = zext<?>(v4752)
  t110 = (v4753 << 0x3f)
  t111 = ((extract<0:0>((v4562 >> 0x3f)) == 0) ? v4562 : (v4562 & (v4562 - 0x8000000000000000)))
  t112 = (v4763 | v4755)
  t113 = zext<?>(v4916)
  t114 = zext<?>(v4919)
  t115 = zext<?>(v4927)
  t116 = zext<?>(v4936)
  t117 = zext<?>(v4947)
  t118 = zext<?>(v4955)
  t119 = zext<?>(v4964)
  t120 = zext<?>(v4967)
  t121 = zext<?>(v4976)
  t122 = zext<?>(v4986)
  t123 = concat(0x0, (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5021)
  t125 = zext<?>(v5034)
  t126 = zext<?>(v5043)
  t127 = (v5044 << 0x15)
  t128 = (v4977 | v5054)
  t129 = zext<?>(v5070)
  t130 = zext<?>(v5080)
  t131 = zext<?>(v5088)
  t132 = concat(0x0, (((~(v5107) & ~(v5111)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5117)
  t134 = zext<?>(v5125)
  t135 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5152)
  t137 = zext<?>(v5155)
  t138 = zext<?>(v5163)
  t139 = zext<?>(v5181)
  t140 = (v5061 & v5190)
  t141 = zext<?>(v5201)
  t142 = zext<?>(v5212)
  t143 = (v5213 << 0x2a)
  t144 = (v5192 | v5223)
  t145 = zext<?>(v5237)
  t146 = zext<?>(v5247)
  t147 = zext<?>(v5257)
  t148 = concat(extract<63:8>(v5081), (((~(v5267) & ~(v5271)) == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v5081), ((((~(v5267) & ~(v5271)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5257)))
  t150 = concat(0x0, (((v5148 == 1) ? 0x1 : 0x0) & (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((~(v5107) & ~(v5111)) == 1) ? 0x1 : 0x0) | (((v5148 == 1) ? 0x1 : 0x0) & (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0))))
  t152 = zext<?>(v5296)
  t153 = zext<?>(v5305)
  t154 = concat(0x0, ((v5319 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((v5319 == 1) ? 0x1 : 0x0) & ((((~(v5107) & ~(v5111)) == 1) ? 0x1 : 0x0) | (((v5148 == 1) ? 0x1 : 0x0) & (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0)))))
  t156 = concat(0x0, (((~(v5332) & ~(v5336)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, ((((~(v5332) & ~(v5336)) == 1) ? 0x1 : 0x0) | (((v5319 == 1) ? 0x1 : 0x0) & ((((~(v5107) & ~(v5111)) == 1) ? 0x1 : 0x0) | (((v5148 == 1) ? 0x1 : 0x0) & (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0))))))
  t158 = concat(0x0, (((((~(v5332) & ~(v5336)) == 1) ? 0x1 : 0x0) | (((v5319 == 1) ? 0x1 : 0x0) & ((((~(v5107) & ~(v5111)) == 1) ? 0x1 : 0x0) | (((v5148 == 1) ? 0x1 : 0x0) & (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v5267) & ~(v5271)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5257))))
  t159 = zext<?>(v5355)
  t160 = (v5356 << 0x3f)
  t161 = ((extract<0:0>((v5230 >> 0x3f)) == 0) ? v5230 : (v5230 & (v5230 - 0x8000000000000000)))
  t162 = (v5366 | v5358)
  t163 = (v5749 ^ v5745)
  t164 = (v5751 * v5745)
  t165 = (v5762 >> 0x3c)
  t166 = (v5771 >> 0x20)
  t167 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
  t168 = (v5780 ^ v5758)
  t169 = (v5796 ^ v5794)
  t170 = (v5798 * v5794)
  t171 = (v5809 >> 0x3c)
  t172 = (v5818 >> 0x20)
  t173 = (v5820 >> (zext<64>(extract<7:0>(v5811)) & 0x3f))
  t174 = (v5787 * v5745)
  t175 = (v5827 ^ v5805)
  t176 = (v5838 * v5794)
  t177 = (v5845 ^ v5834)
  t178 = (v5858 ^ v5856)
  t179 = (v5860 * v5856)
  t180 = (v5871 >> 0x3c)
  t181 = (v5880 >> 0x20)
  t182 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t183 = (v5896 + v5849)
  t184 = (v5889 ^ v5867)
  t185 = (v5906 * v5856)
  t186 = (v5913 ^ v5834)
  t187 = (v5924 ^ v5917)
  t188 = (v5935 ^ v5933)
  t189 = (v5937 * v5933)
  t190 = (v5948 >> 0x3c)
  t191 = (v5957 >> 0x20)
  t192 = (v5959 >> (zext<64>(extract<7:0>(v5950)) & 0x3f))
  t193 = (v5966 ^ v5944)
  t194 = (v5973 * v5933)
  t195 = (v5980 ^ v5834)
  t196 = (v5991 ^ v5984)
  t197 = (v6000 - v5368)
  t198 = (v6010 + v5368)
  t199 = (v5993 | v5926)
  t200 = concat(0x0, ((v6034 == 1) ? 0x1 : 0x0))
  t201 = (v6040 ^ v6038)
  t202 = (v6042 * v6038)
  t203 = (v6053 >> 0x3c)
  t204 = (v6062 >> 0x20)
  t205 = (v6064 >> (zext<64>(extract<7:0>(v6055)) & 0x3f))
  t206 = (v6071 ^ v6049)
  t207 = (v6078 * v6038)
  t208 = (v6085 ^ v5834)
  t209 = concat(0x0, ((v6111 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6115)
  t211 = (v6116 * v5898)
  t212 = (v6338 - v6123)
  t213 = (v6348 + v6123)
  t214 = (v6581 - v6573)
  t215 = (v6591 + v6583)
  t216 = (v6609 ^ v6605)
  t217 = (v6611 * v6605)
  t218 = (v6622 >> 0x3c)
  t219 = (v6631 >> 0x20)
  t220 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
  t221 = (v6640 ^ v6618)
  t222 = (v6655 * v6605)
  t223 = (v6668 ^ v6666)
  t224 = (v6670 * v6666)
  t225 = (v6681 >> 0x3c)
  t226 = (v6690 >> 0x20)
  t227 = (v6692 >> (zext<64>(extract<7:0>(v6683)) & 0x3f))
  t228 = (v6699 ^ v6677)
  t229 = (v6706 * v6666)
  t230 = (v6713 ^ v6662)
  t231 = (v6724 ^ v6717)
  t232 = (v6733 ^ v6735)
  t233 = (v6737 * v6735)
  t234 = (v6748 >> 0x3c)
  t235 = (v6757 >> 0x20)
  t236 = (v6759 >> (zext<64>(extract<7:0>(v6750)) & 0x3f))
  t237 = (v6766 ^ v6744)
  t238 = (v6773 * v6735)
  t239 = (v6780 ^ v6662)
  t240 = (v6791 ^ v6784)
  t241 = (v6813 - v6647)
  t242 = (v6793 | v6726)
  t243 = concat(extract<63:8>(v6726), ((v6834 == 1) ? 0x1 : 0x0))
  t244 = (v6840 ^ v6838)
  t245 = (v6842 * v6838)
  t246 = (v6853 >> 0x3c)
  t247 = (v6862 >> 0x20)
  t248 = (v6864 >> (zext<64>(extract<7:0>(v6855)) & 0x3f))
  t249 = concat(extract<63:8>(v6726), (((v6834 == 1) ? 0x1 : 0x0) & 0x1))
  t250 = (v6871 ^ v6849)
  t251 = (v6885 * v6838)
  t252 = (v6892 ^ v6662)
  t253 = concat(0x0, ((v6911 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v6935)
  t255 = zext<?>(v6938)
  t256 = (v6950 ^ v6948)
  t257 = (v6952 * v6948)
  t258 = (v6963 >> 0x3c)
  t259 = (v6972 >> 0x20)
  t260 = (v6974 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t261 = (v6981 ^ v6959)
  t262 = (v6988 * v6948)
  t263 = (v6995 ^ v6662)
  t264 = (v7006 - v6647)
  t265 = (v7008 - v6825)
  t266 = (v7024 + v7016)
  t267 = (v7036 ^ v7034)
  t268 = (v7038 * v7034)
  t269 = (v7049 >> 0x3c)
  t270 = (v7058 >> 0x20)
  t271 = (v7060 >> (zext<64>(extract<7:0>(v7051)) & 0x3f))
  t272 = (v7067 ^ v7045)
  t273 = (v7074 * v7034)
  t274 = (v7081 ^ v3134)
  t275 = (v7026 * v6946)
  t276 = (v6825 + v7103)
  t277 = (v7107 + v6647)
  t278 = (v7117 - v6647)
  t279 = (v7119 - v6825)
  t280 = (v7127 - v7103)
  t281 = (v7154 - v7109)
  t282 = (v7189 + v7181)
  t283 = (v7109 + v3540)
  t284 = (v7215 + v7207)
  t285 = (v7252 - v7250)
  t286 = (v7262 | v6823)
  t287 = (v7254 * v7277)
  t288 = (v7288 * v7250)
  t289 = (v7290 - v7284)
  t290 = (v7250 + v7306)
  t291 = -(v7306)
  t292 = (v7362 * v5368)
  t293 = (v5368 - v7384)
  t294 = -(v7408)
  t295 = (v7436 + v7426)
  t296 = (v7438 + v7426)
  t297 = (v7400 + v7464)
  t298 = (v7450 - v7464)
  t299 = (v7416 - v7464)
  t300 = (v7476 * v6946)
  t301 = (v7468 + v7492)
  t302 = (v7484 - v7492)
  t303 = (v7606 - v7598)
  t304 = (v7608 * v7277)
  t305 = (v7622 - v7598)
  t306 = (v7624 - v7616)
  t307 = (v7616 + v7598)
  t308 = (v7678 - v7620)
  t309 = concat(extract<63:8>(v7758), 0x1)
  t310 = concat(extract<63:8>(v7758), 0x0)
  t311 = (v7818 * v7680)
  t312 = (v7825 + v7688)
  t313 = (v7885 + v7877)
  t314 = (v7887 * v7895)
  t315 = (v7909 - v7901)
  t316 = (v7085 - v7901)
  t317 = (v7941 + v7933)
  t318 = (v7901 + v3540)
  t319 = (v7967 + v7959)
  t320 = (v8062 * v7895)
  t321 = (v8052 - v8070)
  t322 = (v8082 + v8074)
  t323 = (v8106 + v8104)
  t324 = (v8128 + v8070)
  t325 = (v8160 + v8152)
  t326 = (v8162 + v7231)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v3078)
  t412 = extract<55:48>(v3078)
  t413 = extract<47:40>(v3078)
  t414 = extract<39:32>(v3078)
  t415 = extract<31:24>(v3078)
  t416 = extract<23:16>(v3078)
  t417 = extract<15:8>(v3078)
  t418 = extract<63:56>(v3134)
  t419 = extract<55:48>(v3134)
  t420 = extract<47:40>(v3134)
  t421 = extract<39:32>(v3134)
  t422 = extract<31:24>(v3134)
  t423 = extract<23:16>(v3134)
  t424 = extract<15:8>(v3134)
  t425 = (v3334 - v3341)
  t426 = extract<63:56>(v3469)
  t427 = extract<55:48>(v3469)
  t428 = extract<47:40>(v3469)
  t429 = extract<39:32>(v3469)
  t430 = extract<31:24>(v3469)
  t431 = extract<23:16>(v3469)
  t432 = extract<15:8>(v3469)
  t433 = extract<63:56>(v3500)
  t434 = extract<55:48>(v3500)
  t435 = extract<47:40>(v3500)
  t436 = extract<39:32>(v3500)
  t437 = extract<31:24>(v3500)
  t438 = extract<23:16>(v3500)
  t439 = extract<15:8>(v3500)
  t440 = extract<63:56>(v3553)
  t441 = extract<55:48>(v3553)
  t442 = extract<47:40>(v3553)
  t443 = extract<39:32>(v3553)
  t444 = extract<31:24>(v3553)
  t445 = extract<23:16>(v3553)
  t446 = extract<15:8>(v3553)
  t447 = extract<63:56>(v3581)
  t448 = extract<55:48>(v3581)
  t449 = extract<47:40>(v3581)
  t450 = extract<39:32>(v3581)
  t451 = extract<31:24>(v3581)
  t452 = extract<23:16>(v3581)
  t453 = extract<15:8>(v3581)
  t454 = extract<63:56>(v3594)
  t455 = extract<55:48>(v3594)
  t456 = extract<47:40>(v3594)
  t457 = extract<39:32>(v3594)
  t458 = extract<31:24>(v3594)
  t459 = extract<23:16>(v3594)
  t460 = extract<15:8>(v3594)
  t461 = extract<63:56>(v3607)
  t462 = extract<55:48>(v3607)
  t463 = extract<47:40>(v3607)
  t464 = extract<39:32>(v3607)
  t465 = extract<31:24>(v3607)
  t466 = extract<23:16>(v3607)
  t467 = extract<15:8>(v3607)
  t468 = extract<31:0>(v4050)
  t469 = (v4052 & 0x1fffff)
  t470 = extract<31:24>(v4055)
  t471 = extract<23:16>(v4055)
  t472 = extract<15:8>(v4055)
  t473 = extract<7:0>(v4055)
  t474 = (v4070 & 0x607e6)
  t475 = (v4073 + v4073)
  t476 = extract<31:0>((v3566 + v4090))
  t477 = (v4092 & 0x1fffff)
  t478 = -(v4081)
  t479 = extract<31:0>((v3566 + v4104))
  t480 = (v4112 + 0x1607e6)
  t481 = (v4115 & 0x1fffff)
  t482 = extract<31:0>(v4132)
  t483 = extract<63:56>(v4132)
  t484 = extract<55:48>(v4132)
  t485 = extract<47:40>(v4132)
  t486 = extract<39:32>(v4132)
  t487 = extract<31:24>(v4132)
  t488 = extract<23:16>(v4132)
  t489 = extract<15:8>(v4132)
  t490 = (v4139 & 0x1fffff)
  t491 = extract<31:24>(v4153)
  t492 = extract<23:16>(v4153)
  t493 = extract<15:8>(v4153)
  t494 = extract<7:0>(v4153)
  t495 = extract<63:56>(v4172)
  t496 = extract<55:48>(v4172)
  t497 = extract<47:40>(v4172)
  t498 = extract<39:32>(v4172)
  t499 = extract<31:24>(v4172)
  t500 = extract<23:16>(v4172)
  t501 = extract<15:8>(v4172)
  t502 = (extract<31:0>(v4172) & 0x16bd3)
  t503 = (v4095 - 0x1607e6)
  t504 = (v4124 - v4095)
  t505 = extract<31:0>((v4224 + v4132))
  t506 = extract<31:0>((v4244 + v4257))
  t507 = (v4259 - v4190)
  t508 = (v4264 - extract<31:0>(v4241))
  t509 = (v4259 & 0x1fffff)
  t510 = (v4273 & 0x1fffff)
  t511 = extract<63:56>(v4170)
  t512 = extract<55:48>(v4170)
  t513 = extract<47:40>(v4170)
  t514 = extract<39:32>(v4170)
  t515 = extract<31:24>(v4170)
  t516 = extract<23:16>(v4170)
  t517 = extract<15:8>(v4170)
  t518 = extract<31:0>(v4329)
  t519 = extract<63:56>(v4329)
  t520 = extract<55:48>(v4329)
  t521 = extract<47:40>(v4329)
  t522 = extract<39:32>(v4329)
  t523 = extract<31:24>(v4329)
  t524 = extract<23:16>(v4329)
  t525 = extract<15:8>(v4329)
  t526 = (v4336 & 0x1fffff)
  t527 = extract<31:24>(v4350)
  t528 = extract<23:16>(v4350)
  t529 = extract<15:8>(v4350)
  t530 = extract<7:0>(v4350)
  t531 = extract<63:56>(v4367)
  t532 = extract<55:48>(v4367)
  t533 = extract<47:40>(v4367)
  t534 = extract<39:32>(v4367)
  t535 = extract<31:24>(v4367)
  t536 = extract<23:16>(v4367)
  t537 = extract<15:8>(v4367)
  t538 = extract<31:0>(v4367)
  t539 = (v4385 & 0xe0f34)
  t540 = (v4300 - 0xb5e9)
  t541 = (v4243 & 0x1fffff)
  t542 = extract<31:0>(v4427)
  t543 = (v4429 & extract<31:0>(v4224))
  t544 = (v4432 | extract<31:0>(v4411))
  t545 = (v4190 + extract<31:0>(v4241))
  t546 = extract<31:0>(v4464)
  t547 = (v4466 & extract<31:0>(v4241))
  t548 = (v4308 - v4300)
  t549 = (v4469 | extract<31:0>(v4492))
  t550 = (v4440 + extract<31:0>(v4329))
  t551 = (0x17079a + v4502)
  t552 = (v4513 - v4388)
  t553 = (v4524 - v4494)
  t554 = (v4513 & 0x1fffff)
  t555 = (v4535 & 0x1fffff)
  t556 = extract<63:56>(v4598)
  t557 = extract<55:48>(v4598)
  t558 = extract<47:40>(v4598)
  t559 = extract<39:32>(v4598)
  t560 = extract<31:24>(v4598)
  t561 = extract<23:16>(v4598)
  t562 = extract<15:8>(v4598)
  t563 = (extract<31:0>(v4591) ^ extract<31:0>(v4598))
  t564 = (v4571 - 0x17079a)
  t565 = (v4502 & 0x1fffff)
  t566 = (v4494 | v4388)
  t567 = -(v4694)
  t568 = (v4702 & 0x1fffff)
  t569 = (v4579 - v4571)
  t570 = (((((~(v4729) & ~(v4733)) == 1) ? 0x1 : 0x0) | (((v4716 == 1) ? 0x1 : 0x0) & ((((~(v4486) & ~(v4490)) == 1) ? 0x1 : 0x0) | (((v4462 == 1) ? 0x1 : 0x0) & (((~(v4235) & ~(v4239)) == 1) ? 0x1 : 0x0))))) ^ (((((v4655 == 1) ? 0x1 : 0x0) & (((v4405 == 1) ? 0x1 : 0x0) | (((v4425 == 1) ? 0x1 : 0x0) & v4254))) | ((v4628 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4616)))
  t571 = zext<?>(v4751)
  t572 = extract<63:56>(v4765)
  t573 = extract<55:48>(v4765)
  t574 = extract<47:40>(v4765)
  t575 = extract<39:32>(v4765)
  t576 = extract<31:24>(v4765)
  t577 = extract<23:16>(v4765)
  t578 = extract<15:8>(v4765)
  t579 = extract<31:0>(v4914)
  t580 = (v4916 & 0x10bcc)
  t581 = (v4919 + v4919)
  t582 = (0x10bcc + extract<31:0>(v4914))
  t583 = (v4936 & 0x1fffff)
  t584 = -(v4927)
  t585 = extract<31:0>((v4914 + v4956))
  t586 = (v4964 + 0x10bcc)
  t587 = (v4967 & 0x1fffff)
  t588 = (extract<31:0>(v4984) & 0x168920)
  t589 = (v4976 - v4947)
  t590 = (v4947 - v4055)
  t591 = ((extract<31:0>(v5019) + 0x1b4490) + zext<?>(v5013))
  t592 = (v5021 - v4986)
  t593 = (v5034 - extract<31:0>(v5009))
  t594 = (v5043 & 0x1fffff)
  t595 = (extract<31:0>(v5078) & 0xb39dd)
  t596 = (v5021 & 0x1fffff)
  t597 = (v5070 - v5088)
  t598 = (v4986 | extract<31:0>(v5009))
  t599 = -(v5117)
  t600 = (v5125 & 0x1fffff)
  t601 = extract<31:0>(v5150)
  t602 = (v5152 & extract<31:0>(v5009))
  t603 = (v5155 | extract<31:0>(v5113))
  t604 = (v5088 - v4153)
  t605 = ((extract<31:0>(v5179) + 0x59cee) + zext<?>(v5173))
  t606 = (v5181 - v5080)
  t607 = (v5201 - v5163)
  t608 = (v5212 & 0x1fffff)
  t609 = (v5181 & 0x1fffff)
  t610 = (extract<31:0>(v5255) ^ 0x147b7797)
  t611 = (v4350 - v5247)
  t612 = (v5163 + v5080)
  t613 = -(v5296)
  t614 = (v5305 & 0x1fffff)
  t615 = (v5237 - v5247)
  t616 = (((((~(v5332) & ~(v5336)) == 1) ? 0x1 : 0x0) | (((v5319 == 1) ? 0x1 : 0x0) & ((((~(v5107) & ~(v5111)) == 1) ? 0x1 : 0x0) | (((v5148 == 1) ? 0x1 : 0x0) & (((~(v5003) & ~(v5007)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v5267) & ~(v5271)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v5257)))
  t617 = zext<?>(v5354)
  t618 = (v6089 - v6096)
  t619 = (extract<31:0>(v6113) & extract<31:0>(v6036))
  t620 = extract<63:56>(v6407)
  t621 = extract<55:48>(v6407)
  t622 = extract<47:40>(v6407)
  t623 = extract<39:32>(v6407)
  t624 = extract<31:24>(v6407)
  t625 = extract<23:16>(v6407)
  t626 = extract<15:8>(v6407)
  t627 = extract<63:56>(v6014)
  t628 = extract<55:48>(v6014)
  t629 = extract<47:40>(v6014)
  t630 = extract<39:32>(v6014)
  t631 = extract<31:24>(v6014)
  t632 = extract<23:16>(v6014)
  t633 = extract<15:8>(v6014)
  t634 = (v6896 - v6903)
  t635 = extract<63:56>(v6917)
  t636 = extract<55:48>(v6917)
  t637 = extract<47:40>(v6917)
  t638 = extract<39:32>(v6917)
  t639 = extract<31:24>(v6917)
  t640 = extract<23:16>(v6917)
  t641 = extract<15:8>(v6917)
  t642 = (((v6834 == 1) ? 0x1 : 0x0) & 0x1)
  t643 = zext<?>(v6934)
  t644 = (extract<31:0>(v6932) & v6935)
  t645 = extract<63:56>(v6946)
  t646 = extract<55:48>(v6946)
  t647 = extract<47:40>(v6946)
  t648 = extract<39:32>(v6946)
  t649 = extract<31:24>(v6938)
  t650 = extract<23:16>(v6938)
  t651 = extract<15:8>(v6938)
  t652 = extract<63:56>(v7231)
  t653 = extract<55:48>(v7231)
  t654 = extract<47:40>(v7231)
  t655 = extract<39:32>(v7231)
  t656 = extract<31:24>(v7231)
  t657 = extract<23:16>(v7231)
  t658 = extract<15:8>(v7231)
  t659 = extract<63:56>(v7710)
  t660 = extract<55:48>(v7710)
  t661 = extract<47:40>(v7710)
  t662 = extract<39:32>(v7710)
  t663 = extract<31:24>(v7710)
  t664 = extract<23:16>(v7710)
  t665 = extract<15:8>(v7710)
  t666 = extract<63:56>(v7334)
  t667 = extract<55:48>(v7334)
  t668 = extract<47:40>(v7334)
  t669 = extract<39:32>(v7334)
  t670 = extract<31:24>(v7334)
  t671 = extract<23:16>(v7334)
  t672 = extract<15:8>(v7334)
  t673 = extract<63:56>(v7358)
  t674 = extract<55:48>(v7358)
  t675 = extract<47:40>(v7358)
  t676 = extract<39:32>(v7358)
  t677 = extract<31:24>(v7358)
  t678 = extract<23:16>(v7358)
  t679 = extract<15:8>(v7358)
  t680 = extract<63:56>(v7758)
  t681 = extract<55:48>(v7758)
  t682 = extract<47:40>(v7758)
  t683 = extract<39:32>(v7758)
  t684 = extract<31:24>(v7758)
  t685 = extract<23:16>(v7758)
  t686 = extract<15:8>(v7758)
  t687 = extract<63:56>(v7548)
  t688 = extract<55:48>(v7548)
  t689 = extract<47:40>(v7548)
  t690 = extract<39:32>(v7548)
  t691 = extract<31:24>(v7548)
  t692 = extract<23:16>(v7548)
  t693 = extract<15:8>(v7548)
  t694 = extract<63:56>(v7661)
  t695 = extract<55:48>(v7661)
  t696 = extract<47:40>(v7661)
  t697 = extract<39:32>(v7661)
  t698 = extract<31:24>(v7661)
  t699 = extract<23:16>(v7661)
  t700 = extract<15:8>(v7661)
  t701 = extract<63:56>(v7829)
  t702 = extract<55:48>(v7829)
  t703 = extract<47:40>(v7829)
  t704 = extract<39:32>(v7829)
  t705 = extract<31:24>(v7829)
  t706 = extract<23:16>(v7829)
  t707 = extract<15:8>(v7829)
  t708 = extract<63:56>(v7848)
  t709 = extract<55:48>(v7848)
  t710 = extract<47:40>(v7848)
  t711 = extract<39:32>(v7848)
  t712 = extract<31:24>(v7848)
  t713 = extract<23:16>(v7848)
  t714 = extract<15:8>(v7848)
  t715 = extract<63:56>(v7983)
  t716 = extract<55:48>(v7983)
  t717 = extract<47:40>(v7983)
  t718 = extract<39:32>(v7983)
  t719 = extract<31:24>(v7983)
  t720 = extract<23:16>(v7983)
  t721 = extract<15:8>(v7983)
  t722 = extract<7:0>(v8238)
  t723 = (0x2 * extract<7:0>(v8238))
  t724 = (0x3 * extract<7:0>(v8238))
  t725 = (0x4 * extract<7:0>(v8238))
  t726 = (0x5 * extract<7:0>(v8238))
  t727 = (0x6 * extract<7:0>(v8238))
  t728 = (0x7 * extract<7:0>(v8238))
  t729 = (0x8 * extract<7:0>(v8238))
  t730 = (0x9 * extract<7:0>(v8238))
  t731 = (0xa * extract<7:0>(v8238))
  t732 = (0xb * extract<7:0>(v8238))
  t733 = (0xc * extract<7:0>(v8238))
  t734 = (0xd * extract<7:0>(v8238))
  t735 = (0xe * extract<7:0>(v8238))
  t736 = (0xf * extract<7:0>(v8238))
  t737 = (0x10 * extract<7:0>(v8238))
  t738 = (0x11 * extract<7:0>(v8238))
  t739 = (0x12 * extract<7:0>(v8238))
  t740 = (0x13 * extract<7:0>(v8238))
  t741 = (0x14 * extract<7:0>(v8238))
  t742 = (0x15 * extract<7:0>(v8238))
  t743 = (0x16 * extract<7:0>(v8238))
  t744 = (0x17 * extract<7:0>(v8238))
  t745 = (0x18 * extract<7:0>(v8238))
  t746 = (0x19 * extract<7:0>(v8238))
  t747 = (0x1a * extract<7:0>(v8238))
  t748 = (0x1b * extract<7:0>(v8238))
  t749 = (0x1c * extract<7:0>(v8238))
  t750 = (0x1d * extract<7:0>(v8238))
  t751 = (0x1e * extract<7:0>(v8238))
  t752 = (0x1f * extract<7:0>(v8238))
  t753 = (0x20 * extract<7:0>(v8238))
  t754 = (0x21 * extract<7:0>(v8238))
  t755 = (0x22 * extract<7:0>(v8238))
  t756 = (0x23 * extract<7:0>(v8238))
  t757 = (0x24 * extract<7:0>(v8238))
  t758 = (0x25 * extract<7:0>(v8238))
  t759 = (0x26 * extract<7:0>(v8238))
  t760 = (0x27 * extract<7:0>(v8238))
  t761 = (0x28 * extract<7:0>(v8238))
  t762 = (0x29 * extract<7:0>(v8238))
  t763 = (0x2a * extract<7:0>(v8238))
  t764 = (0x2b * extract<7:0>(v8238))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411007bb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14211a305: mov rbp, rsp
    rbp = v2783;

    // 0x14211a30f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14211a317: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14211a31f: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14211a346: mov rcx, rdx
    rcx = v2822;

    // 0x14211a384: mov r15, r8
    r15 = v2919;

    // 0x14211a3a8: imul rdx, rcx
    rdx = v2864;

    // 0x14211a3d5: mov r11, rsi
    r11 = v3019;

    // 0x14211a3e6: mov r8, rbx
    r8 = v2807;

    // 0x14211a3e9: xor r8, rdi
    r8 = t1;

    // 0x14211a3ec: imul r8, rdi
    r8 = t2;

    // 0x14211a3f0: mov rcx, r8
    rcx = v3045;

    // 0x14211a3f3: shr rcx, 0x3c
    rcx = t3;

    // 0x14211a3f7: mov rsi, r8
    rsi = v3045;

    // 0x14211a3fa: shr rsi, 0x20
    rsi = t4;

    // 0x14211a3fe: shr rsi, cl
    rsi = t5;

    // 0x14211a40b: mov r10, rbx
    r10 = v2807;

    // 0x14211a40e: mov r14, rbx
    r14 = v2807;

    // 0x14211a411: xor r10, r9
    r10 = t6;

    // 0x14211a414: imul r10, r9
    r10 = t7;

    // 0x14211a418: mov rcx, r10
    rcx = v3087;

    // 0x14211a41b: shr rcx, 0x3c
    rcx = t8;

    // 0x14211a41f: mov rbx, r10
    rbx = v3087;

    // 0x14211a422: shr rbx, 0x20
    rbx = t9;

    // 0x14211a426: shr rbx, cl
    rbx = t10;

    // 0x14211a429: xor rsi, r8
    rsi = t11;

    // 0x14211a42c: imul rsi, rdi
    rsi = t12;

    // 0x14211a430: xor rbx, r10
    rbx = t13;

    // 0x14211a433: imul rbx, r9
    rbx = t14;

    // 0x14211a437: xor rsi, rbx
    rsi = t15;

    // 0x14211a444: xor rdi, rsi
    rdi = t16;

    // 0x14211a451: mov r8, r14
    r8 = v3078;

    // 0x14211a45b: xor r8, rsi
    r8 = t17;

    // 0x14211a45e: imul r8, rsi
    r8 = t18;

    // 0x14211a462: mov rcx, r8
    rcx = v3176;

    // 0x14211a465: shr rcx, 0x3c
    rcx = t19;

    // 0x14211a469: mov r9, r8
    r9 = v3176;

    // 0x14211a46c: shr r9, 0x20
    r9 = t20;

    // 0x14211a470: shr r9, cl
    r9 = t21;

    // 0x14211a473: xor r9, r8
    r9 = t22;

    // 0x14211a476: imul r9, rsi
    r9 = t23;

    // 0x14211a47a: xor r9, rbx
    r9 = t24;

    // 0x14211a47d: mov r10, rbx
    r10 = v3134;

    // 0x14211a491: xor rcx, r9
    rcx = t25;

    // 0x14211a49a: mov r9, rsi
    r9 = v3247;

    // 0x14211a4a1: or rcx, rdi
    rcx = t26;

    // 0x14211a4a4: sete bl
    rbx = t27;

    // 0x14211a4b1: mov rdi, r14
    rdi = v3078;

    // 0x14211a4b4: xor rdi, rsi
    rdi = t28;

    // 0x14211a4b7: imul rdi, rsi
    rdi = t29;

    // 0x14211a4bb: mov rcx, rdi
    rcx = v3287;

    // 0x14211a4be: shr rcx, 0x3c
    rcx = t30;

    // 0x14211a4c2: mov r8, rdi
    r8 = v3287;

    // 0x14211a4c5: shr r8, 0x20
    r8 = t31;

    // 0x14211a4c9: shr r8, cl
    r8 = t32;

    // 0x14211a4cc: xor r8, rdi
    r8 = t33;

    // 0x14211a4cf: imul r8, rsi
    r8 = t34;

    // 0x14211a4d3: and bl, r11b
    rbx = t35;

    // 0x14211a4d6: xor r8, r10
    r8 = t36;

    // 0x14211a4eb: sete sil
    rsi = t37;

    // 0x14211a50c: or rdi, rsi
    rdi = v3397;

    // 0x14211a519: imul rcx, rdi
    rcx = v3411;

    // 0x14211a534: imul rcx, rdi
    rcx = v3427;

    // 0x14211a559: imul rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14211a573: imul rcx, rdi
    rcx = v3484;

    // 0x14211a584: imul rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14211a59e: imul rcx, r9
    rcx = v3515;

    // 0x14211a5b1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14211a5bc: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14211a5c8: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14211a5d0: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14211a5df: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14211a5ee: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14211a5fd: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14211a60c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14211a633: mov r9, r13
    r9 = v2809;

    // 0x14211a639: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2822;

    // 0x14211a63d: mov rcx, rsi
    rcx = v3657;

    // 0x14211a650: mov r10, qword ptr [rbp - 0x38]
    r10 = v2957;

    // 0x14211a654: imul rdx, r10
    rdx = v3671;

    // 0x14211a658: mov r13, qword ptr [rbp - 0x10]
    r13 = v2805;

    // 0x14211a66c: mov rdx, qword ptr [rcx + rax]
    rdx = v3568;

    // 0x14211a67d: mov r14, r9
    r14 = v3648;

    // 0x14211a684: mov rax, rsi
    rax = v3657;

    // 0x14211a687: mov r9, rsi
    r9 = v3657;

    // 0x14211a69a: imul rcx, r10
    rcx = v3743;

    // 0x14211a6b4: mov rcx, rdx
    rcx = v3705;

    // 0x14211a6b7: mov rsi, rdx
    rsi = v3705;

    // 0x14211a6c9: mov rdx, rcx
    rdx = v3821;

    // 0x14211a6d0: or r11, rdx
    r11 = v3786;

    // 0x14211a6d3: mov rdx, rsi
    rdx = v3795;

    // 0x14211a6d6: mov r8, rsi
    r8 = v3795;

    // 0x14211a704: or r11, rsi
    r11 = v3914;

    // 0x14211a707: mov rdx, r8
    rdx = v3847;

    // 0x14211a722: btr r11, 0x3f
    r11 = v3921;

    // 0x14211a727: or r11, rax
    r11 = v3970;

    // 0x14211a73b: mov rax, r9
    rax = v3731;

    // 0x14211a74e: imul rcx, r10
    rcx = v4011;

    // 0x14211a75c: mov rsi, rdi
    rsi = v3566;

    // 0x14211a75f: mov eax, esi
    rax = t38;

    // 0x14211a761: and eax, ebx
    rax = t39;

    // 0x14211a769: mov eax, esi
    rax = t40;

    // 0x14211a76b: and eax, 0x607e6
    rax = t41;

    // 0x14211a770: add eax, eax
    rax = t42;

    // 0x14211a777: lea edx, [rdi + rcx]
    rdx = t43;

    // 0x14211a77a: and edx, ebx
    rdx = t44;

    // 0x14211a77c: neg eax
    rax = t45;

    // 0x14211a77e: lea r11d, [rdi + rax]
    r11 = t46;

    // 0x14211a782: add r11d, 0x1607e6
    r11 = t47;

    // 0x14211a789: and r11d, ebx
    r11 = t48;

    // 0x14211a78c: shr rdi, 0x15
    rdi = t49;

    // 0x14211a790: mov eax, edi
    rax = t50;

    // 0x14211a799: and eax, ebx
    rax = t51;

    // 0x14211a7a1: mov rax, rsi
    rax = v4050;

    // 0x14211a7a4: mov r8, rsi
    r8 = v4050;

    // 0x14211a7a7: shr rax, 0x14
    rax = t52;

    // 0x14211a7b2: and eax, 0x16bd3
    rax = t53;

    // 0x14211a7c3: setb r13b
    r13 = t54;

    // 0x14211a7cd: seta r12b
    r12 = t55;

    // 0x14211a7d1: lea ecx, [r13 + rdi]
    rcx = t56;

    // 0x14211a7df: lea esi, [rcx + rdx]
    rsi = t57;

    // 0x14211a7e2: mov r10d, esi
    r10 = t57;

    // 0x14211a7e5: sub esi, eax
    rsi = t58;

    // 0x14211a7e7: sub esi, r12d
    rsi = t59;

    // 0x14211a7ea: mov r15d, esi
    r15 = t59;

    // 0x14211a7ed: shl rsi, 0x15
    rsi = t60;

    // 0x14211a7f1: or r11, rsi
    r11 = t61;

    // 0x14211a7f9: and r10d, esi
    r10 = t62;

    // 0x14211a7fc: and r15d, esi
    r15 = t63;

    // 0x14211a803: mov rdi, r8
    rdi = v4170;

    // 0x14211a806: shr rdi, 0x2a
    rdi = t64;

    // 0x14211a80a: mov ebx, edi
    rbx = t65;

    // 0x14211a813: and ebx, esi
    rbx = t66;

    // 0x14211a81b: mov rsi, r8
    rsi = v4170;

    // 0x14211a81e: shr rsi, 0x29
    rsi = t67;

    // 0x14211a829: mov r14d, esi
    r14 = t68;

    // 0x14211a82c: and r14d, 0xe0f34
    r14 = t69;

    // 0x14211a839: setb r9b
    r9 = t70;

    // 0x14211a845: sete dl
    rdx = t71;

    // 0x14211a848: mov ecx, edx
    rcx = t72;

    // 0x14211a84a: and ecx, r13d
    rcx = t73;

    // 0x14211a84d: or ecx, r9d
    rcx = t74;

    // 0x14211a852: add eax, r12d
    rax = t75;

    // 0x14211a855: sete bl
    rbx = t76;

    // 0x14211a858: mov esi, ebx
    rsi = t77;

    // 0x14211a85a: and esi, r12d
    rsi = t78;

    // 0x14211a863: seta r8b
    r8 = t79;

    // 0x14211a867: or esi, r8d
    rsi = t80;

    // 0x14211a86a: add ecx, edi
    rcx = t81;

    // 0x14211a871: add eax, ecx
    rax = t82;

    // 0x14211a873: mov r10d, eax
    r10 = t82;

    // 0x14211a876: sub eax, r14d
    rax = t83;

    // 0x14211a879: mov r13d, r14d
    r13 = t69;

    // 0x14211a87c: sub eax, esi
    rax = t84;

    // 0x14211a87e: mov r15d, eax
    r15 = t84;

    // 0x14211a881: shl rax, 0x2a
    rax = t85;

    // 0x14211a88f: and r11, r14
    r11 = t86;

    // 0x14211a892: or r11, rax
    r11 = t87;

    // 0x14211a89a: and r10d, eax
    r10 = t88;

    // 0x14211a89d: and r15d, eax
    r15 = t89;

    // 0x14211a8a0: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4170;

    // 0x14211a8a4: mov rax, rdi
    rax = v4587;

    // 0x14211a8a7: shr rax, 0x3e
    rax = t90;

    // 0x14211a8ab: shr rdi, 0x3f
    rdi = t91;

    // 0x14211a8b6: xor eax, edi
    rax = t92;

    // 0x14211a8c0: setb r14b
    r14 = t93;

    // 0x14211a8c4: and dl, byte ptr [rbp - 0x20]
    rdx = t94;

    // 0x14211a8c7: or r9b, dl
    r9 = t95;

    // 0x14211a8d0: sete cl
    rcx = t96;

    // 0x14211a8d3: and cl, r9b
    rcx = t97;

    // 0x14211a8d6: or cl, r14b
    rcx = t98;

    // 0x14211a8d9: xor cl, al
    rcx = t99;

    // 0x14211a8db: and bl, r12b
    rbx = t100;

    // 0x14211a8de: or r8b, bl
    r8 = t101;

    // 0x14211a8e1: or esi, r13d
    rsi = t102;

    // 0x14211a8e4: neg esi
    rsi = t103;

    // 0x14211a8ec: sete al
    rax = t104;

    // 0x14211a8ef: and al, r8b
    rax = t105;

    // 0x14211a8f5: seta dl
    rdx = t106;

    // 0x14211a8f8: or dl, al
    rdx = t107;

    // 0x14211a8fa: xor dl, cl
    rdx = t108;

    // 0x14211a8fc: movzx eax, dl
    rax = t109;

    // 0x14211a8ff: shl rax, 0x3f
    rax = t110;

    // 0x14211a903: btr r11, 0x3f
    r11 = t111;

    // 0x14211a908: or r11, rax
    r11 = t112;

    // 0x14211a90f: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x14211a927: mov r12, qword ptr [rbp - 0x70]
    r12 = v3648;

    // 0x14211a94e: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4816;

    // 0x14211a963: mov rax, qword ptr [rbp - 0x18]
    rax = v2889;

    // 0x14211a967: imul r14, rax
    r14 = v4855;

    // 0x14211a97f: mov r15, qword ptr [rbp - 0x28]
    r15 = v3019;

    // 0x14211a98c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4170;

    // 0x14211a990: mov ecx, edx
    rcx = t113;

    // 0x14211a992: and ecx, eax
    rcx = t114;

    // 0x14211a994: add ecx, ecx
    rcx = t115;

    // 0x14211a996: add eax, edx
    rax = t116;

    // 0x14211a99d: and eax, esi
    rax = t117;

    // 0x14211a99f: neg ecx
    rcx = t118;

    // 0x14211a9a1: lea r11d, [rdx + rcx]
    r11 = t119;

    // 0x14211a9a5: add r11d, 0x10bcc
    r11 = t120;

    // 0x14211a9ac: and r11d, esi
    r11 = t121;

    // 0x14211a9af: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4172;

    // 0x14211a9b6: and esi, 0x168920
    rsi = t122;

    // 0x14211a9c1: seta cl
    rcx = t123;

    // 0x14211a9ca: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4132;

    // 0x14211a9d1: adc edx, 0x1b4490
    rdx = t124;

    // 0x14211a9d7: mov eax, edx
    rax = t124;

    // 0x14211a9d9: mov rdi, rdx
    rdi = v5022;

    // 0x14211a9dc: sub eax, esi
    rax = t125;

    // 0x14211a9de: sub eax, ecx
    rax = t126;

    // 0x14211a9e0: mov edx, eax
    rdx = t126;

    // 0x14211a9e2: shl rax, 0x15
    rax = t127;

    // 0x14211a9e6: or r11, rax
    r11 = t128;

    // 0x14211a9ee: and edx, eax
    rdx = t129;

    // 0x14211a9f0: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4367;

    // 0x14211a9f7: and ebx, 0xb39dd
    rbx = t130;

    // 0x14211a9fd: and edi, eax
    rdi = t131;

    // 0x14211aa09: seta al
    rax = t132;

    // 0x14211aa0c: mov rdx, rsi
    rdx = v4987;

    // 0x14211aa0f: or edx, ecx
    rdx = t133;

    // 0x14211aa11: neg edx
    rdx = t134;

    // 0x14211aa13: mov rsi, rdx
    rsi = v5126;

    // 0x14211aa1e: sete dl
    rdx = t135;

    // 0x14211aa21: mov esi, edx
    rsi = t136;

    // 0x14211aa23: and esi, ecx
    rsi = t137;

    // 0x14211aa25: or esi, eax
    rsi = t138;

    // 0x14211aa2d: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4329;

    // 0x14211aa34: adc r9d, 0x59cee
    r9 = t139;

    // 0x14211aa45: and r11, r8
    r11 = t140;

    // 0x14211aa48: mov r8d, r9d
    r8 = t139;

    // 0x14211aa4b: sub r8d, ebx
    r8 = t141;

    // 0x14211aa4e: mov r13, rbx
    r13 = v5081;

    // 0x14211aa51: sub r8d, esi
    r8 = t142;

    // 0x14211aa54: mov edi, r8d
    rdi = t142;

    // 0x14211aa57: shl r8, 0x2a
    r8 = t143;

    // 0x14211aa5b: or r11, r8
    r11 = t144;

    // 0x14211aa5e: and edi, r10d
    rdi = t145;

    // 0x14211aa61: mov r8, r9
    r8 = v5182;

    // 0x14211aa64: and r8d, r10d
    r8 = t146;

    // 0x14211aa67: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4598;

    // 0x14211aa6e: xor r9d, r12d
    r9 = t147;

    // 0x14211aa78: seta bl
    rbx = t148;

    // 0x14211aa7b: xor bl, r9b
    rbx = t149;

    // 0x14211aa7e: and dl, cl
    rdx = t150;

    // 0x14211aa80: or al, dl
    rax = t151;

    // 0x14211aa82: add esi, r13d
    rsi = t152;

    // 0x14211aa85: neg esi
    rsi = t153;

    // 0x14211aa8d: sete cl
    rcx = t154;

    // 0x14211aa90: and cl, al
    rcx = t155;

    // 0x14211aa95: seta al
    rax = t156;

    // 0x14211aa98: or al, cl
    rax = t157;

    // 0x14211aa9a: xor al, bl
    rax = t158;

    // 0x14211aa9c: movzx eax, al
    rax = t159;

    // 0x14211aa9f: shl rax, 0x3f
    rax = t160;

    // 0x14211aaa3: btr r11, 0x3f
    r11 = t161;

    // 0x14211aaa8: or r11, rax
    r11 = t162;

    // 0x14211aab5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3568;

    // 0x14211aad0: mov r8, rax
    r8 = v5395;

    // 0x14211aad3: mov rcx, rdx
    rcx = v5396;

    // 0x14211aae0: mov rax, rsi
    rax = v5379;

    // 0x14211aaec: add rax, r8
    rax = v5400;

    // 0x14211aafb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3763;

    // 0x14211aaff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3972;

    // 0x14211ab14: add rdx, rax
    rdx = v5465;

    // 0x14211ab17: add rsi, rsi
    rsi = v5458;

    // 0x14211ab1a: mov rdi, rdx
    rdi = v5467;

    // 0x14211ab1d: sub rdx, rsi
    rdx = v5467;

    // 0x14211ab23: mov r8, rax
    r8 = v5423;

    // 0x14211ab46: mov rcx, rdi
    rcx = v5518;

    // 0x14211ab73: mov rbx, r8
    rbx = v5618;

    // 0x14211ab87: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2822;

    // 0x14211ab9b: imul rax, qword ptr [rbp - 0x38]
    rax = v5659;

    // 0x14211abcb: add rsi, rdx
    rsi = v5714;

    // 0x14211abdc: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3553;

    // 0x14211abe3: mov rsi, r12
    rsi = v5747;

    // 0x14211abe6: xor rsi, rdx
    rsi = t163;

    // 0x14211abe9: imul rsi, rdx
    rsi = t164;

    // 0x14211abed: mov rcx, rsi
    rcx = v5758;

    // 0x14211abf0: shr rcx, 0x3c
    rcx = t165;

    // 0x14211abf4: mov rax, rsi
    rax = v5758;

    // 0x14211abf7: shr rax, 0x20
    rax = t166;

    // 0x14211abfb: shr rax, cl
    rax = t167;

    // 0x14211abfe: xor rax, rsi
    rax = t168;

    // 0x14211ac0b: mov r8, r12
    r8 = v5747;

    // 0x14211ac0e: xor r8, rsi
    r8 = t169;

    // 0x14211ac11: imul r8, rsi
    r8 = t170;

    // 0x14211ac15: mov rcx, r8
    rcx = v5805;

    // 0x14211ac18: shr rcx, 0x3c
    rcx = t171;

    // 0x14211ac1c: mov rdi, r8
    rdi = v5805;

    // 0x14211ac1f: shr rdi, 0x20
    rdi = t172;

    // 0x14211ac23: shr rdi, cl
    rdi = t173;

    // 0x14211ac26: imul rax, rdx
    rax = t174;

    // 0x14211ac2a: xor rdi, r8
    rdi = t175;

    // 0x14211ac2d: imul rdi, rsi
    rdi = t176;

    // 0x14211ac31: xor rdi, rax
    rdi = t177;

    // 0x14211ac3e: mov r8, r12
    r8 = v5747;

    // 0x14211ac41: xor r8, rdx
    r8 = t178;

    // 0x14211ac44: imul r8, rdx
    r8 = t179;

    // 0x14211ac48: mov rcx, r8
    rcx = v5867;

    // 0x14211ac4b: shr rcx, 0x3c
    rcx = t180;

    // 0x14211ac4f: mov r9, r8
    r9 = v5867;

    // 0x14211ac52: shr r9, 0x20
    r9 = t181;

    // 0x14211ac56: shr r9, cl
    r9 = t182;

    // 0x14211ac63: add rsi, rdi
    rsi = t183;

    // 0x14211ac66: xor r9, r8
    r9 = t184;

    // 0x14211ac69: imul r9, rdx
    r9 = t185;

    // 0x14211ac6d: xor r9, rax
    r9 = t186;

    // 0x14211ac7a: xor r8, r9
    r8 = t187;

    // 0x14211ac87: mov rdi, r12
    rdi = v5747;

    // 0x14211ac8a: xor rdi, rdx
    rdi = t188;

    // 0x14211ac8d: imul rdi, rdx
    rdi = t189;

    // 0x14211ac91: mov rcx, rdi
    rcx = v5944;

    // 0x14211ac94: shr rcx, 0x3c
    rcx = t190;

    // 0x14211ac98: mov r9, rdi
    r9 = v5944;

    // 0x14211ac9b: shr r9, 0x20
    r9 = t191;

    // 0x14211ac9f: shr r9, cl
    r9 = t192;

    // 0x14211aca2: xor r9, rdi
    r9 = t193;

    // 0x14211aca5: imul r9, rdx
    r9 = t194;

    // 0x14211aca9: xor r9, rax
    r9 = t195;

    // 0x14211acb6: xor rcx, r9
    rcx = t196;

    // 0x14211acb9: mov rdx, rbx
    rdx = v5625;

    // 0x14211acbc: sub rdx, r11
    rdx = t197;

    // 0x14211acbf: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6002;

    // 0x14211acc4: add rdx, r11
    rdx = t198;

    // 0x14211acc9: or rcx, r8
    rcx = t199;

    // 0x14211accc: sete dil
    rdi = t200;

    // 0x14211acda: mov r9, r12
    r9 = v5747;

    // 0x14211acdd: xor r9, r8
    r9 = t201;

    // 0x14211ace0: imul r9, r8
    r9 = t202;

    // 0x14211ace4: mov rcx, r9
    rcx = v6049;

    // 0x14211ace7: shr rcx, 0x3c
    rcx = t203;

    // 0x14211aceb: mov rbx, r9
    rbx = v6049;

    // 0x14211acee: shr rbx, 0x20
    rbx = t204;

    // 0x14211acf2: shr rbx, cl
    rbx = t205;

    // 0x14211acf5: xor rbx, r9
    rbx = t206;

    // 0x14211acf8: imul rbx, r8
    rbx = t207;

    // 0x14211acfc: xor rbx, rax
    rbx = t208;

    // 0x14211ad0f: sete r8b
    r8 = t209;

    // 0x14211ad13: and r8d, edi
    r8 = t210;

    // 0x14211ad16: imul r8, rsi
    r8 = t211;

    // 0x14211ad24: mov r10, qword ptr [rbp - 0x60]
    r10 = v3795;

    // 0x14211ad28: mov rdi, r10
    rdi = v6129;

    // 0x14211ad2b: xor rdi, rsi
    rdi = v6127;

    // 0x14211ad32: mov rcx, rdi
    rcx = v6140;

    // 0x14211ad39: mov rax, rdi
    rax = v6140;

    // 0x14211ad4d: mov r15, r10
    r15 = v6129;

    // 0x14211ad50: xor r15, r9
    r15 = v6169;

    // 0x14211ad57: mov rcx, r15
    rcx = v6180;

    // 0x14211ad5e: mov rbx, r15
    rbx = v6180;

    // 0x14211ad86: mov rax, rcx
    rax = v6240;

    // 0x14211ad97: mov rsi, r10
    rsi = v6129;

    // 0x14211ad9a: xor rsi, r9
    rsi = v6260;

    // 0x14211ada1: mov rcx, rsi
    rcx = v6271;

    // 0x14211ada8: mov rdi, rsi
    rdi = v6271;

    // 0x14211add7: sub rsi, r8
    rsi = t212;

    // 0x14211adda: imul rsi, qword ptr [rbp - 0x80]
    rsi = v6340;

    // 0x14211addf: mov rcx, rax
    rcx = v6247;

    // 0x14211adf3: mov rax, r10
    rax = v6129;

    // 0x14211adf6: xor rax, r15
    rax = v6363;

    // 0x14211adfd: mov rcx, rax
    rcx = v6374;

    // 0x14211ae04: mov r13, rax
    r13 = v6374;

    // 0x14211ae18: mov r9, qword ptr [rbp - 0x68]
    r9 = v4031;

    // 0x14211ae1c: mov r12, qword ptr [rbp - 0x20]
    r12 = v4765;

    // 0x14211ae24: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4879;

    // 0x14211ae33: mov rax, qword ptr [rbp - 0x30]
    rax = v2919;

    // 0x14211ae5b: mov rdi, rcx
    rdi = v6486;

    // 0x14211ae6c: xor r10, rax
    r10 = v6506;

    // 0x14211ae73: mov rcx, r10
    rcx = v6515;

    // 0x14211ae7a: mov r9, r10
    r9 = v6515;

    // 0x14211ae92: add rsi, r8
    rsi = t213;

    // 0x14211ae95: mov rax, r9
    rax = v6555;

    // 0x14211ae98: sub rax, rsi
    rax = t214;

    // 0x14211aea5: add r13, rax
    r13 = t215;

    // 0x14211aeb6: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3078;

    // 0x14211aebd: mov rdx, r14
    rdx = v6607;

    // 0x14211aec0: xor rdx, rax
    rdx = t216;

    // 0x14211aec3: imul rdx, rax
    rdx = t217;

    // 0x14211aec7: mov rcx, rdx
    rcx = v6618;

    // 0x14211aeca: shr rcx, 0x3c
    rcx = t218;

    // 0x14211aece: mov r8, rdx
    r8 = v6618;

    // 0x14211aed1: shr r8, 0x20
    r8 = t219;

    // 0x14211aed5: shr r8, cl
    r8 = t220;

    // 0x14211aed8: add r13, rsi
    r13 = v6573;

    // 0x14211aedb: xor r8, rdx
    r8 = t221;

    // 0x14211aede: imul r8, rax
    r8 = t222;

    // 0x14211aeec: mov rdx, r14
    rdx = v6607;

    // 0x14211aeef: xor rdx, rax
    rdx = t223;

    // 0x14211aef2: imul rdx, rax
    rdx = t224;

    // 0x14211aef6: mov rcx, rdx
    rcx = v6677;

    // 0x14211aef9: shr rcx, 0x3c
    rcx = t225;

    // 0x14211aefd: mov rsi, rdx
    rsi = v6677;

    // 0x14211af00: shr rsi, 0x20
    rsi = t226;

    // 0x14211af04: shr rsi, cl
    rsi = t227;

    // 0x14211af07: xor rsi, rdx
    rsi = t228;

    // 0x14211af0a: imul rsi, rax
    rsi = t229;

    // 0x14211af0e: xor rsi, r8
    rsi = t230;

    // 0x14211af1b: xor rdx, rsi
    rdx = t231;

    // 0x14211af1e: mov rax, r14
    rax = v6607;

    // 0x14211af2b: xor rax, rdi
    rax = t232;

    // 0x14211af2e: imul rax, rdi
    rax = t233;

    // 0x14211af32: mov rcx, rax
    rcx = v6744;

    // 0x14211af35: shr rcx, 0x3c
    rcx = t234;

    // 0x14211af39: mov rsi, rax
    rsi = v6744;

    // 0x14211af3c: shr rsi, 0x20
    rsi = t235;

    // 0x14211af40: shr rsi, cl
    rsi = t236;

    // 0x14211af43: xor rsi, rax
    rsi = t237;

    // 0x14211af46: imul rsi, rdi
    rsi = t238;

    // 0x14211af4a: xor rsi, r8
    rsi = t239;

    // 0x14211af57: xor rcx, rsi
    rcx = t240;

    // 0x14211af5a: mov r9, qword ptr [rbp - 0x18]
    r9 = v2889;

    // 0x14211af61: mov r10, qword ptr [rbp - 0x70]
    r10 = v3648;

    // 0x14211af72: sub rax, r13
    rax = t241;

    // 0x14211af79: imul rax, r12
    rax = v6815;

    // 0x14211af7d: or rcx, rdx
    rcx = t242;

    // 0x14211af80: sete dl
    rdx = t243;

    // 0x14211af8d: mov rdi, r14
    rdi = v6607;

    // 0x14211af90: xor rdi, rsi
    rdi = t244;

    // 0x14211af93: imul rdi, rsi
    rdi = t245;

    // 0x14211af97: mov rcx, rdi
    rcx = v6849;

    // 0x14211af9a: shr rcx, 0x3c
    rcx = t246;

    // 0x14211af9e: mov rbx, rdi
    rbx = v6849;

    // 0x14211afa1: shr rbx, 0x20
    rbx = t247;

    // 0x14211afa5: shr rbx, cl
    rbx = t248;

    // 0x14211afa8: and dl, r9b
    rdx = t249;

    // 0x14211afab: xor rbx, rdi
    rbx = t250;

    // 0x14211afae: imul rbx, rsi
    rbx = t251;

    // 0x14211afb2: xor rbx, r8
    rbx = t252;

    // 0x14211afcc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5726;

    // 0x14211afd0: mov rcx, qword ptr [rcx + rsi]
    rcx = v6407;

    // 0x14211afdd: sete sil
    rsi = t253;

    // 0x14211afe1: movzx ecx, dl
    rcx = t254;

    // 0x14211afe4: and esi, ecx
    rsi = t255;

    // 0x14211afe6: mov rdi, rsi
    rdi = v6939;

    // 0x14211aff3: mov rbx, r14
    rbx = v6607;

    // 0x14211aff6: xor rbx, rsi
    rbx = t256;

    // 0x14211aff9: imul rbx, rsi
    rbx = t257;

    // 0x14211affd: mov rcx, rbx
    rcx = v6959;

    // 0x14211b000: shr rcx, 0x3c
    rcx = t258;

    // 0x14211b004: mov r9, rbx
    r9 = v6959;

    // 0x14211b007: shr r9, 0x20
    r9 = t259;

    // 0x14211b00b: shr r9, cl
    r9 = t260;

    // 0x14211b00e: xor r9, rbx
    r9 = t261;

    // 0x14211b011: imul r9, rsi
    r9 = t262;

    // 0x14211b015: xor r9, r8
    r9 = t263;

    // 0x14211b018: mov rcx, r9
    rcx = v6999;

    // 0x14211b01b: sub rcx, r13
    rcx = t264;

    // 0x14211b01e: sub rcx, rax
    rcx = t265;

    // 0x14211b02b: add rsi, rcx
    rsi = t266;

    // 0x14211b038: mov rdx, r14
    rdx = v6607;

    // 0x14211b03b: xor rdx, r8
    rdx = t267;

    // 0x14211b03e: imul rdx, r8
    rdx = t268;

    // 0x14211b042: mov rcx, rdx
    rcx = v7045;

    // 0x14211b045: shr rcx, 0x3c
    rcx = t269;

    // 0x14211b049: mov r15, rdx
    r15 = v7045;

    // 0x14211b04c: shr r15, 0x20
    r15 = t270;

    // 0x14211b050: shr r15, cl
    r15 = t271;

    // 0x14211b053: xor r15, rdx
    r15 = t272;

    // 0x14211b056: imul r15, r8
    r15 = t273;

    // 0x14211b05a: xor r15, qword ptr [rbp - 0x100]
    r15 = t274;

    // 0x14211b065: imul rsi, rdi
    rsi = t275;

    // 0x14211b069: lea rcx, [rax + rsi]
    rcx = t276;

    // 0x14211b06d: add rcx, r13
    rcx = t277;

    // 0x14211b070: mov r8, r15
    r8 = v7085;

    // 0x14211b073: sub r8, r13
    r8 = t278;

    // 0x14211b076: sub r8, rax
    r8 = t279;

    // 0x14211b079: sub r8, rsi
    r8 = t280;

    // 0x14211b07c: mov rax, qword ptr [rbp - 0x28]
    rax = v3019;

    // 0x14211b090: sub rax, rcx
    rax = t281;

    // 0x14211b097: mov r10, rdx
    r10 = v7152;

    // 0x14211b09e: sub r8, rax
    r8 = v7135;

    // 0x14211b0ab: add rsi, r8
    rsi = t282;

    // 0x14211b0ae: add rcx, qword ptr [rbp - 0xb0]
    rcx = t283;

    // 0x14211b0b5: add rcx, rax
    rcx = v7199;

    // 0x14211b0c2: add rdx, rcx
    rdx = t284;

    // 0x14211b0c5: mov rax, qword ptr [rbp - 0x88]
    rax = v3357;

    // 0x14211b0d0: add rdx, rsi
    rdx = v7217;

    // 0x14211b0d7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3553;

    // 0x14211b0de: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3581;

    // 0x14211b0e5: sub rdx, rcx
    rdx = t285;

    // 0x14211b0e8: mov r13, rdi
    r13 = v6946;

    // 0x14211b0eb: mov rdi, r12
    rdi = v6823;

    // 0x14211b0f2: or r13, r12
    r13 = t286;

    // 0x14211b0f5: imul rdx, r13
    rdx = t287;

    // 0x14211b103: imul rsi, rcx
    rsi = t288;

    // 0x14211b107: sub rsi, rdx
    rsi = t289;

    // 0x14211b10e: add rsi, rdx
    rsi = v7284;

    // 0x14211b111: add rcx, rsi
    rcx = t290;

    // 0x14211b114: neg rsi
    rsi = t291;

    // 0x14211b11b: add rsi, rcx
    rsi = v7314;

    // 0x14211b128: imul rax, qword ptr [rbp - 0x108]
    rax = v7342;

    // 0x14211b13d: imul r14, qword ptr [rbp - 0x78]
    r14 = v4170;

    // 0x14211b14c: imul rax, r11
    rax = t292;

    // 0x14211b150: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3568;

    // 0x14211b157: sub rax, r8
    rax = v7364;

    // 0x14211b15a: mov r10, qword ptr [rbp - 0x80]
    r10 = v3247;

    // 0x14211b15e: imul rax, r10
    rax = v7370;

    // 0x14211b162: lea rdx, [rax + r8]
    rdx = v7380;

    // 0x14211b166: sub r11, rdx
    r11 = t293;

    // 0x14211b169: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6486;

    // 0x14211b171: add rdx, r11
    rdx = v7384;

    // 0x14211b174: add r11, rax
    r11 = v7380;

    // 0x14211b177: neg r11
    r11 = t294;

    // 0x14211b17a: mov r12, r11
    r12 = v7416;

    // 0x14211b17d: sub r12, r8
    r12 = v7424;

    // 0x14211b18a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5618;

    // 0x14211b192: add rcx, r12
    rcx = t295;

    // 0x14211b195: add rax, r12
    rax = t296;

    // 0x14211b1a6: imul rcx, rdi
    rcx = v7442;

    // 0x14211b1aa: add rdx, rcx
    rdx = t297;

    // 0x14211b1ad: sub rax, rcx
    rax = t298;

    // 0x14211b1b0: sub r11, rcx
    r11 = t299;

    // 0x14211b1b3: imul rax, qword ptr [rbp - 0x30]
    rax = t300;

    // 0x14211b1b8: add rdx, rax
    rdx = t301;

    // 0x14211b1bb: sub r11, rax
    r11 = t302;

    // 0x14211b1be: add r12, r11
    r12 = v7504;

    // 0x14211b1c1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7152;

    // 0x14211b1c9: add rdx, r12
    rdx = v7496;

    // 0x14211b1cc: sub r11, r12
    r11 = v7504;

    // 0x14211b1cf: mov r12, qword ptr [rbp - 0x88]
    r12 = v3357;

    // 0x14211b1da: add r11, rdx
    r11 = v7526;

    // 0x14211b1eb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3620;

    // 0x14211b202: mov rax, rbx
    rax = v7394;

    // 0x14211b205: or rax, r10
    rax = v7378;

    // 0x14211b208: imul rax, rcx
    rax = v7577;

    // 0x14211b20f: mov r10, qword ptr [rbp - 0x118]
    r10 = v3594;

    // 0x14211b216: sub r10, rax
    r10 = t303;

    // 0x14211b219: imul r10, r13
    r10 = t304;

    // 0x14211b21d: mov r8, qword ptr [rbp - 0x60]
    r8 = v6917;

    // 0x14211b221: mov rcx, r8
    rcx = v7620;

    // 0x14211b224: sub rcx, rax
    rcx = t305;

    // 0x14211b227: sub rcx, r10
    rcx = t306;

    // 0x14211b22a: add r10, rax
    r10 = t307;

    // 0x14211b22d: mov rax, r12
    rax = v7542;

    // 0x14211b230: or rax, rdi
    rax = v7520;

    // 0x14211b237: add r10, rcx
    r10 = v7640;

    // 0x14211b23a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6462;

    // 0x14211b242: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3607;

    // 0x14211b249: sub rdi, r8
    rdi = t308;

    // 0x14211b24c: mov r12, r8
    r12 = v7620;

    // 0x14211b25b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2673;

    // 0x14211b262: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7231;

    // 0x14211b26d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3454;

    // 0x14211b27f: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3469;

    // 0x14211b29b: setne cl
    rcx = t309;

    // 0x14211b29e: or rax, r13
    rax = v7277;

    // 0x14211b2a1: or cl, bl
    rcx = t309;

    // 0x14211b2a3: and cl, dl
    rcx = t310;

    // 0x14211b2a8: or rax, rcx
    rax = v7795;

    // 0x14211b2ab: imul rax, rdi
    rax = t311;

    // 0x14211b2af: add rax, r12
    rax = t312;

    // 0x14211b2b9: mov rax, qword ptr [rbp - 0x138]
    rax = v3500;

    // 0x14211b2d5: mov r11, qword ptr [rbp - 0x10]
    r11 = v6486;

    // 0x14211b2dd: sub r9, rax
    r9 = v6999;

    // 0x14211b2ea: add rcx, r9
    rcx = t313;

    // 0x14211b2ed: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6946;

    // 0x14211b2f1: imul rcx, rsi
    rcx = t314;

    // 0x14211b2f5: add rcx, rax
    rcx = v7897;

    // 0x14211b302: sub rax, rcx
    rax = t315;

    // 0x14211b305: mov r9, qword ptr [rbp - 0x28]
    r9 = v7152;

    // 0x14211b30d: sub r15, rcx
    r15 = t316;

    // 0x14211b310: sub r15, rax
    r15 = v7925;

    // 0x14211b31d: add rdx, r15
    rdx = t317;

    // 0x14211b320: add rcx, qword ptr [rbp - 0xb0]
    rcx = t318;

    // 0x14211b327: add rcx, rax
    rcx = v7951;

    // 0x14211b334: add rax, rcx
    rax = t319;

    // 0x14211b337: mov r10, qword ptr [rbp - 0x88]
    r10 = v3357;

    // 0x14211b342: add rax, rdx
    rax = v7969;

    // 0x14211b35d: imul rdi, qword ptr [rbp - 0x80]
    rdi = v8004;

    // 0x14211b373: sub rdi, rax
    rdi = v8012;

    // 0x14211b383: imul rcx, qword ptr [rbp - 0x58]
    rcx = v8040;

    // 0x14211b398: imul rdx, rsi
    rdx = t320;

    // 0x14211b39c: sub rdi, rdx
    rdi = t321;

    // 0x14211b3a9: add rsi, rdi
    rsi = t322;

    // 0x14211b3b0: sub rdi, rsi
    rdi = v8074;

    // 0x14211b3b3: mov r9, rdi
    r9 = v8096;

    // 0x14211b3c0: add rdi, r9
    rdi = t323;

    // 0x14211b3c7: add rax, qword ptr [rbp - 0x140]
    rax = v3521;

    // 0x14211b3d1: add rax, rdx
    rax = t324;

    // 0x14211b3d4: add rax, rsi
    rax = v8136;

    // 0x14211b3d7: add rax, rdi
    rax = v8144;

    // 0x14211b3e4: add rcx, rax
    rcx = t325;

    // 0x14211b3e7: add rcx, qword ptr [rbp - 0x18]
    rcx = t326;

    // 0x14211b3eb: mov r12, r8
    r12 = v7708;

    // 0x14211b3f5: pop rbp
    rbp = v2057;

    // 0x14042df6d: mov rsp, r12
    rsp = v8178;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7334;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7734;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7358;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7758;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7548;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7661;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7829;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7848;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042df7d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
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
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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

    // 0x14041d7ab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411007cc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411007da: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1411007ef: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb3;
    *(uint8_t*)0x7fff001fefe6 = 0x34;
    *(uint8_t*)0x7fff001fefe5 = 0xee;
    *(uint8_t*)0x7fff001fefe4 = 0x90;
    *(uint8_t*)0x7fff001fefe3 = 0x14;
    *(uint8_t*)0x7fff001fefe2 = 0x7b;
    *(uint8_t*)0x7fff001fefe1 = 0x77;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14211a304: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14211a33e: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2822;

    // 0x14211a342: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14211a365: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x16c9db334fdd9a26;

    // 0x14211a36c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x14211a37d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8afe77cb25690aa6;

    // 0x14211a387: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2919;

    // 0x14211a395: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8afe77cb25690aa5;

    // 0x14211a39b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14211a3a4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x14211a3bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd966161e986fe037;

    // 0x14211a3ce: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd966161e986fe038;

    // 0x14211a3d8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3019;

    // 0x14211a454: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v3078;

    // 0x14211a480: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v3134;

    // 0x14211a49d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3247;

    // 0x14211a4e3: cmp r8, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x14211a4f4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3357;

    // 0x14211a501: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x96;

    // 0x14211a538: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3404;

    // 0x14211a552: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v3454;

    // 0x14211a562: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t426;
    *(uint8_t*)0x7fff001fed0e = t427;
    *(uint8_t*)0x7fff001fed0d = t428;
    *(uint8_t*)0x7fff001fed0c = t429;
    *(uint8_t*)0x7fff001fed0b = t430;
    *(uint8_t*)0x7fff001fed0a = t431;
    *(uint8_t*)0x7fff001fed09 = t432;
    *(uint64_t*)0x7fff001fed08 = v3469;

    // 0x14211a58d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t433;
    *(uint8_t*)0x7fff001fecfe = t434;
    *(uint8_t*)0x7fff001fecfd = t435;
    *(uint8_t*)0x7fff001fecfc = t436;
    *(uint8_t*)0x7fff001fecfb = t437;
    *(uint8_t*)0x7fff001fecfa = t438;
    *(uint8_t*)0x7fff001fecf9 = t439;
    *(uint64_t*)0x7fff001fecf8 = v3500;

    // 0x14211a5aa: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x52;
    *(uint8_t*)0x7fff001fecf6 = 0xac;
    *(uint8_t*)0x7fff001fecf5 = 0xb2;
    *(uint8_t*)0x7fff001fecf4 = 0x8b;
    *(uint8_t*)0x7fff001fecf3 = 0x27;
    *(uint8_t*)0x7fff001fecf2 = 0x32;
    *(uint8_t*)0x7fff001fecf1 = 0x61;
    *(uint64_t*)0x7fff001fecf0 = v3521;

    // 0x14211a5b5: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc7;
    *(uint8_t*)0x7fff001fed86 = 0x8e;
    *(uint8_t*)0x7fff001fed85 = 0x90;
    *(uint8_t*)0x7fff001fed84 = 0xd0;
    *(uint8_t*)0x7fff001fed83 = 0x9d;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0x1b;
    *(uint64_t*)0x7fff001fed80 = v3540;

    // 0x14211a5c1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t440;
    *(uint8_t*)0x7fff001fed96 = t441;
    *(uint8_t*)0x7fff001fed95 = t442;
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint8_t*)0x7fff001fed93 = t444;
    *(uint8_t*)0x7fff001fed92 = t445;
    *(uint8_t*)0x7fff001fed91 = t446;
    *(uint64_t*)0x7fff001fed90 = v3553;

    // 0x14211a5d8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3568;

    // 0x14211a5e7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t447;
    *(uint8_t*)0x7fff001fed3e = t448;
    *(uint8_t*)0x7fff001fed3d = t449;
    *(uint8_t*)0x7fff001fed3c = t450;
    *(uint8_t*)0x7fff001fed3b = t451;
    *(uint8_t*)0x7fff001fed3a = t452;
    *(uint8_t*)0x7fff001fed39 = t453;
    *(uint64_t*)0x7fff001fed38 = v3581;

    // 0x14211a5f6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t454;
    *(uint8_t*)0x7fff001fed1e = t455;
    *(uint8_t*)0x7fff001fed1d = t456;
    *(uint8_t*)0x7fff001fed1c = t457;
    *(uint8_t*)0x7fff001fed1b = t458;
    *(uint8_t*)0x7fff001fed1a = t459;
    *(uint8_t*)0x7fff001fed19 = t460;
    *(uint64_t*)0x7fff001fed18 = v3594;

    // 0x14211a605: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t461;
    *(uint8_t*)0x7fff001fed16 = t462;
    *(uint8_t*)0x7fff001fed15 = t463;
    *(uint8_t*)0x7fff001fed14 = t464;
    *(uint8_t*)0x7fff001fed13 = t465;
    *(uint8_t*)0x7fff001fed12 = t466;
    *(uint8_t*)0x7fff001fed11 = t467;
    *(uint64_t*)0x7fff001fed10 = v3607;

    // 0x14211a614: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0xb8;
    *(uint8_t*)0x7fff001fed25 = 0x26;
    *(uint8_t*)0x7fff001fed24 = 0xcf;
    *(uint8_t*)0x7fff001fed23 = 0xb6;
    *(uint8_t*)0x7fff001fed22 = 0x52;
    *(uint8_t*)0x7fff001fed21 = 0xdc;
    *(uint64_t*)0x7fff001fed20 = v3620;

    // 0x14211a625: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed78 = v3568;

    // 0x14211a680: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xb3;
    *(uint8_t*)0x7fff001fedc6 = 0x34;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0x90;
    *(uint8_t*)0x7fff001fedc3 = 0x14;
    *(uint8_t*)0x7fff001fedc2 = 0x7b;
    *(uint8_t*)0x7fff001fedc1 = 0x77;
    *(uint64_t*)0x7fff001fedc0 = v3648;

    // 0x14211a6a4: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3763;

    // 0x14211a6c0: cmp r11d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a6d9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3795;

    // 0x14211a6e3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a70e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211a72a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3972;

    // 0x14211a758: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4031;

    // 0x14211a75f: mov eax, esi
    *(bytes<0>*)<sym> = t468;

    // 0x14211a761: and eax, ebx
    *(bytes<0>*)<sym> = t469;

    // 0x14211a763: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = t470;
    *(uint8_t*)0x7fff001feda6 = t471;
    *(uint8_t*)0x7fff001feda5 = t472;
    *(uint8_t*)0x7fff001feda4 = t473;
    *(uint32_t*)0x7fff001feda4 = v4055;

    // 0x14211a769: mov eax, esi
    *(bytes<0>*)<sym> = t468;

    // 0x14211a76b: and eax, 0x607e6
    *(bytes<0>*)<sym> = t474;

    // 0x14211a770: add eax, eax
    *(bytes<0>*)<sym> = t475;

    // 0x14211a777: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t476;

    // 0x14211a77a: and edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x14211a77c: neg eax
    *(bytes<0>*)<sym> = t478;

    // 0x14211a77e: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t479;

    // 0x14211a782: add r11d, 0x1607e6
    *(bytes<0>*)<sym> = t480;

    // 0x14211a789: and r11d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x14211a790: mov eax, edi
    *(bytes<0>*)<sym> = t482;

    // 0x14211a792: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t483;
    *(uint8_t*)0x7fff001fed56 = t484;
    *(uint8_t*)0x7fff001fed55 = t485;
    *(uint8_t*)0x7fff001fed54 = t486;
    *(uint8_t*)0x7fff001fed53 = t487;
    *(uint8_t*)0x7fff001fed52 = t488;
    *(uint8_t*)0x7fff001fed51 = t489;
    *(uint64_t*)0x7fff001fed50 = v4132;

    // 0x14211a799: and eax, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x14211a79b: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = t491;
    *(uint8_t*)0x7fff001fed9e = t492;
    *(uint8_t*)0x7fff001fed9d = t493;
    *(uint8_t*)0x7fff001fed9c = t494;
    *(uint32_t*)0x7fff001fed9c = v4153;

    // 0x14211a7ab: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t495;
    *(uint8_t*)0x7fff001fed76 = t496;
    *(uint8_t*)0x7fff001fed75 = t497;
    *(uint8_t*)0x7fff001fed74 = t498;
    *(uint8_t*)0x7fff001fed73 = t499;
    *(uint8_t*)0x7fff001fed72 = t500;
    *(uint8_t*)0x7fff001fed71 = t501;
    *(uint64_t*)0x7fff001fed70 = v4172;

    // 0x14211a7b2: and eax, 0x16bd3
    *(bytes<0>*)<sym> = t502;

    // 0x14211a7b7: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x14211a7c1: cmp edx, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x14211a7ca: cmp r11d, edx
    *(bytes<0>*)<sym> = t504;

    // 0x14211a7d1: lea ecx, [r13 + rdi]
    *(bytes<0>*)<sym> = t505;

    // 0x14211a7d6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4224;

    // 0x14211a7df: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t506;

    // 0x14211a7e5: sub esi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x14211a7e7: sub esi, r12d
    *(bytes<0>*)<sym> = t508;

    // 0x14211a7f9: and r10d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x14211a7fc: and r15d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x14211a7ff: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v4170;

    // 0x14211a80a: mov ebx, edi
    *(bytes<0>*)<sym> = t518;

    // 0x14211a80c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t519;
    *(uint8_t*)0x7fff001fed66 = t520;
    *(uint8_t*)0x7fff001fed65 = t521;
    *(uint8_t*)0x7fff001fed64 = t522;
    *(uint8_t*)0x7fff001fed63 = t523;
    *(uint8_t*)0x7fff001fed62 = t524;
    *(uint8_t*)0x7fff001fed61 = t525;
    *(uint64_t*)0x7fff001fed60 = v4329;

    // 0x14211a813: and ebx, esi
    *(bytes<0>*)<sym> = t526;

    // 0x14211a815: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = t527;
    *(uint8_t*)0x7fff001feda2 = t528;
    *(uint8_t*)0x7fff001feda1 = t529;
    *(uint8_t*)0x7fff001feda0 = t530;
    *(uint32_t*)0x7fff001feda0 = v4350;

    // 0x14211a822: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t531;
    *(uint8_t*)0x7fff001fed5e = t532;
    *(uint8_t*)0x7fff001fed5d = t533;
    *(uint8_t*)0x7fff001fed5c = t534;
    *(uint8_t*)0x7fff001fed5b = t535;
    *(uint8_t*)0x7fff001fed5a = t536;
    *(uint8_t*)0x7fff001fed59 = t537;
    *(uint64_t*)0x7fff001fed58 = v4367;

    // 0x14211a829: mov r14d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x14211a82c: and r14d, 0xe0f34
    *(bytes<0>*)<sym> = t539;

    // 0x14211a836: cmp r10d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x14211a83f: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t541;

    // 0x14211a848: mov ecx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x14211a84a: and ecx, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x14211a84d: or ecx, r9d
    *(bytes<0>*)<sym> = t544;

    // 0x14211a852: add eax, r12d
    *(bytes<0>*)<sym> = t545;

    // 0x14211a858: mov esi, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x14211a85a: and esi, r12d
    *(bytes<0>*)<sym> = t547;

    // 0x14211a860: cmp r15d, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x14211a867: or esi, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x14211a86a: add ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x14211a871: add eax, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x14211a876: sub eax, r14d
    *(bytes<0>*)<sym> = t552;

    // 0x14211a87c: sub eax, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14211a89a: and r10d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x14211a89d: and r15d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x14211a8af: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
    *(uint64_t*)0x7fff001fed68 = v4598;

    // 0x14211a8b6: xor eax, edi
    *(bytes<0>*)<sym> = t563;

    // 0x14211a8bd: cmp r10d, edi
    *(bytes<0>*)<sym> = t564;

    // 0x14211a8ca: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t565;

    // 0x14211a8e1: or esi, r13d
    *(bytes<0>*)<sym> = t566;

    // 0x14211a8e4: neg esi
    *(bytes<0>*)<sym> = t567;

    // 0x14211a8e6: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t568;

    // 0x14211a8f2: cmp r15d, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x14211a8fc: movzx eax, dl
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14211a90b: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t572;
    *(uint8_t*)0x7fff001fee16 = t573;
    *(uint8_t*)0x7fff001fee15 = t574;
    *(uint8_t*)0x7fff001fee14 = t575;
    *(uint8_t*)0x7fff001fee13 = t576;
    *(uint8_t*)0x7fff001fee12 = t577;
    *(uint8_t*)0x7fff001fee11 = t578;
    *(uint64_t*)0x7fff001fee10 = v4765;

    // 0x14211a978: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4879;

    // 0x14211a990: mov ecx, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14211a992: and ecx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x14211a994: add ecx, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x14211a996: add eax, edx
    *(bytes<0>*)<sym> = t582;

    // 0x14211a99d: and eax, esi
    *(bytes<0>*)<sym> = t583;

    // 0x14211a99f: neg ecx
    *(bytes<0>*)<sym> = t584;

    // 0x14211a9a1: lea r11d, [rdx + rcx]
    *(bytes<0>*)<sym> = t585;

    // 0x14211a9a5: add r11d, 0x10bcc
    *(bytes<0>*)<sym> = t586;

    // 0x14211a9ac: and r11d, esi
    *(bytes<0>*)<sym> = t587;

    // 0x14211a9b6: and esi, 0x168920
    *(bytes<0>*)<sym> = t588;

    // 0x14211a9be: cmp r11d, eax
    *(bytes<0>*)<sym> = t589;

    // 0x14211a9c4: cmp eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t590;

    // 0x14211a9d1: adc edx, 0x1b4490
    *(bytes<0>*)<sym> = t591;

    // 0x14211a9dc: sub eax, esi
    *(bytes<0>*)<sym> = t592;

    // 0x14211a9de: sub eax, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x14211a9ee: and edx, eax
    *(bytes<0>*)<sym> = t594;

    // 0x14211a9f7: and ebx, 0xb39dd
    *(bytes<0>*)<sym> = t595;

    // 0x14211a9fd: and edi, eax
    *(bytes<0>*)<sym> = t596;

    // 0x14211aa07: cmp edx, edi
    *(bytes<0>*)<sym> = t597;

    // 0x14211aa0f: or edx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x14211aa11: neg edx
    *(bytes<0>*)<sym> = t599;

    // 0x14211aa18: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t600;

    // 0x14211aa21: mov esi, edx
    *(bytes<0>*)<sym> = t601;

    // 0x14211aa23: and esi, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x14211aa25: or esi, eax
    *(bytes<0>*)<sym> = t603;

    // 0x14211aa27: cmp edi, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t604;

    // 0x14211aa34: adc r9d, 0x59cee
    *(bytes<0>*)<sym> = t605;

    // 0x14211aa4b: sub r8d, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x14211aa51: sub r8d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x14211aa5e: and edi, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x14211aa64: and r8d, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x14211aa6e: xor r9d, r12d
    *(bytes<0>*)<sym> = t610;

    // 0x14211aa71: cmp dword ptr [rbp - 0x90], r8d
    *(bytes<0>*)<sym> = t611;

    // 0x14211aa82: add esi, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x14211aa85: neg esi
    *(bytes<0>*)<sym> = t613;

    // 0x14211aa87: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t614;

    // 0x14211aa92: cmp edi, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x14211aa9c: movzx eax, al
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x14211ab03: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fed78 = v5443;

    // 0x14211ab4f: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211ab58: cmp ecx, 0xcf4f29b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14211ab76: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x6f;
    *(uint8_t*)0x7fff001fede6 = 0x9b;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0x7c;
    *(uint8_t*)0x7fff001fede3 = 0xcf;
    *(uint8_t*)0x7fff001fede2 = 0x4f;
    *(uint8_t*)0x7fff001fede1 = 0x29;
    *(uint64_t*)0x7fff001fede0 = v5618;

    // 0x14211abce: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x1b;
    *(uint8_t*)0x7fff001fedee = 0x95;
    *(uint8_t*)0x7fff001feded = 0xfa;
    *(uint8_t*)0x7fff001fedec = 0x17;
    *(uint8_t*)0x7fff001fedeb = 0x75;
    *(uint8_t*)0x7fff001fedea = 0x3a;
    *(uint8_t*)0x7fff001fede9 = 0x83;
    *(uint64_t*)0x7fff001fede8 = v5726;

    // 0x14211ad0c: cmp rbx, rax
    *(bytes<0>*)<sym> = t618;

    // 0x14211ad13: and r8d, edi
    *(bytes<0>*)<sym> = t619;

    // 0x14211ad89: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xd7;
    *(uint8_t*)0x7fff001fedf6 = 0x4c;
    *(uint8_t*)0x7fff001fedf5 = 0xb6;
    *(uint8_t*)0x7fff001fedf4 = 0x33;
    *(uint8_t*)0x7fff001fedf3 = 0xa0;
    *(uint8_t*)0x7fff001fedf2 = 0x4e;
    *(uint8_t*)0x7fff001fedf1 = 0x8d;
    *(uint64_t*)0x7fff001fedf0 = v6240;

    // 0x14211adc9: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x67;
    *(uint8_t*)0x7fff001fedfe = 0x11;
    *(uint8_t*)0x7fff001fedfd = 0x6d;
    *(uint8_t*)0x7fff001fedfc = 0xf7;
    *(uint8_t*)0x7fff001fedfb = 0x82;
    *(uint8_t*)0x7fff001fedfa = 0x83;
    *(uint8_t*)0x7fff001fedf9 = 0x40;
    *(uint64_t*)0x7fff001fedf8 = v6320;

    // 0x14211ae20: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001fed7f = t620;
    *(uint8_t*)0x7fff001fed7e = t621;
    *(uint8_t*)0x7fff001fed7d = t622;
    *(uint8_t*)0x7fff001fed7c = t623;
    *(uint8_t*)0x7fff001fed7b = t624;
    *(uint8_t*)0x7fff001fed7a = t625;
    *(uint8_t*)0x7fff001fed79 = t626;
    *(uint64_t*)0x7fff001fed78 = v6407;

    // 0x14211ae28: mov qword ptr [r14 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t627;
    *(uint8_t*)0x7fff001ff00e = t628;
    *(uint8_t*)0x7fff001ff00d = t629;
    *(uint8_t*)0x7fff001ff00c = t630;
    *(uint8_t*)0x7fff001ff00b = t631;
    *(uint8_t*)0x7fff001ff00a = t632;
    *(uint8_t*)0x7fff001ff009 = t633;
    *(uint64_t*)0x7fff001ff008 = v6014;

    // 0x14211ae4a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x10;
    *(uint8_t*)0x7fff001fee16 = 0x3c;
    *(uint8_t*)0x7fff001fee15 = 0x38;
    *(uint8_t*)0x7fff001fee14 = 0x84;
    *(uint8_t*)0x7fff001fee13 = 0xee;
    *(uint8_t*)0x7fff001fee12 = 0x52;
    *(uint8_t*)0x7fff001fee11 = 0xbe;
    *(uint64_t*)0x7fff001fee10 = v6462;

    // 0x14211ae5e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6486;

    // 0x14211ae8e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xd7;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0x43;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x9b;
    *(uint8_t*)0x7fff001fedca = 0x24;
    *(uint8_t*)0x7fff001fedc9 = 0xc7;
    *(uint64_t*)0x7fff001fedc8 = v6555;

    // 0x14211afbf: cmp rbx, rcx
    *(bytes<0>*)<sym> = t634;

    // 0x14211afd4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t635;
    *(uint8_t*)0x7fff001fedd6 = t636;
    *(uint8_t*)0x7fff001fedd5 = t637;
    *(uint8_t*)0x7fff001fedd4 = t638;
    *(uint8_t*)0x7fff001fedd3 = t639;
    *(uint8_t*)0x7fff001fedd2 = t640;
    *(uint8_t*)0x7fff001fedd1 = t641;
    *(uint64_t*)0x7fff001fedd0 = v6917;

    // 0x14211afe1: movzx ecx, dl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x14211afe4: and esi, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x14211b061: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t645;
    *(uint8_t*)0x7fff001fee06 = t646;
    *(uint8_t*)0x7fff001fee05 = t647;
    *(uint8_t*)0x7fff001fee04 = t648;
    *(uint8_t*)0x7fff001fee03 = t649;
    *(uint8_t*)0x7fff001fee02 = t650;
    *(uint8_t*)0x7fff001fee01 = t651;
    *(uint64_t*)0x7fff001fee00 = v6946;

    // 0x14211b09a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7152;

    // 0x14211b0d3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t652;
    *(uint8_t*)0x7fff001fee1e = t653;
    *(uint8_t*)0x7fff001fee1d = t654;
    *(uint8_t*)0x7fff001fee1c = t655;
    *(uint8_t*)0x7fff001fee1b = t656;
    *(uint8_t*)0x7fff001fee1a = t657;
    *(uint8_t*)0x7fff001fee19 = t658;
    *(uint64_t*)0x7fff001fee18 = v7231;

    // 0x14211b0ee: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6823;

    // 0x14211b266: mov qword ptr [r8], rcx
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v7710;

    // 0x14211b269: mov qword ptr [r8 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t666;
    *(uint8_t*)0x7fff001fee4e = t667;
    *(uint8_t*)0x7fff001fee4d = t668;
    *(uint8_t*)0x7fff001fee4c = t669;
    *(uint8_t*)0x7fff001fee4b = t670;
    *(uint8_t*)0x7fff001fee4a = t671;
    *(uint8_t*)0x7fff001fee49 = t672;
    *(uint64_t*)0x7fff001fee48 = v7334;

    // 0x14211b274: mov qword ptr [r8 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7734;

    // 0x14211b278: mov qword ptr [r8 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t673;
    *(uint8_t*)0x7fff001feece = t674;
    *(uint8_t*)0x7fff001feecd = t675;
    *(uint8_t*)0x7fff001feecc = t676;
    *(uint8_t*)0x7fff001feecb = t677;
    *(uint8_t*)0x7fff001feeca = t678;
    *(uint8_t*)0x7fff001feec9 = t679;
    *(uint64_t*)0x7fff001feec8 = v7358;

    // 0x14211b286: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t680;
    *(uint8_t*)0x7fff001fef2e = t681;
    *(uint8_t*)0x7fff001fef2d = t682;
    *(uint8_t*)0x7fff001fef2c = t683;
    *(uint8_t*)0x7fff001fef2b = t684;
    *(uint8_t*)0x7fff001fef2a = t685;
    *(uint8_t*)0x7fff001fef29 = t686;
    *(uint64_t*)0x7fff001fef28 = v7758;

    // 0x14211b28d: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t687;
    *(uint8_t*)0x7fff001fef36 = t688;
    *(uint8_t*)0x7fff001fef35 = t689;
    *(uint8_t*)0x7fff001fef34 = t690;
    *(uint8_t*)0x7fff001fef33 = t691;
    *(uint8_t*)0x7fff001fef32 = t692;
    *(uint8_t*)0x7fff001fef31 = t693;
    *(uint64_t*)0x7fff001fef30 = v7548;

    // 0x14211b294: mov qword ptr [r8 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t694;
    *(uint8_t*)0x7fff001fef46 = t695;
    *(uint8_t*)0x7fff001fef45 = t696;
    *(uint8_t*)0x7fff001fef44 = t697;
    *(uint8_t*)0x7fff001fef43 = t698;
    *(uint8_t*)0x7fff001fef42 = t699;
    *(uint8_t*)0x7fff001fef41 = t700;
    *(uint64_t*)0x7fff001fef40 = v7661;

    // 0x14211b2b2: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t701;
    *(uint8_t*)0x7fff001fef66 = t702;
    *(uint8_t*)0x7fff001fef65 = t703;
    *(uint8_t*)0x7fff001fef64 = t704;
    *(uint8_t*)0x7fff001fef63 = t705;
    *(uint8_t*)0x7fff001fef62 = t706;
    *(uint8_t*)0x7fff001fef61 = t707;
    *(uint64_t*)0x7fff001fef60 = v7829;

    // 0x14211b2c0: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t708;
    *(uint8_t*)0x7fff001fefb6 = t709;
    *(uint8_t*)0x7fff001fefb5 = t710;
    *(uint8_t*)0x7fff001fefb4 = t711;
    *(uint8_t*)0x7fff001fefb3 = t712;
    *(uint8_t*)0x7fff001fefb2 = t713;
    *(uint8_t*)0x7fff001fefb1 = t714;
    *(uint64_t*)0x7fff001fefb0 = v7848;

    // 0x14211b345: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t715;
    *(uint8_t*)0x7fff001fefde = t716;
    *(uint8_t*)0x7fff001fefdd = t717;
    *(uint8_t*)0x7fff001fefdc = t718;
    *(uint8_t*)0x7fff001fefdb = t719;
    *(uint8_t*)0x7fff001fefda = t720;
    *(uint8_t*)0x7fff001fefd9 = t721;
    *(uint64_t*)0x7fff001fefd8 = v7983;

    // 0x14042df70: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x14042df75;

    // 0x14042df7d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x14042df81;

    // 0x6f9b967ccf4f29b0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t722;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t722;

    // 0x6f9b967ccf4f29b2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t723;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t723;

    // 0x6f9b967ccf4f29b4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t724;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t724;

    // 0x6f9b967ccf4f29b6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t725;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t725;

    // 0x6f9b967ccf4f29b8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t726;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t726;

    // 0x6f9b967ccf4f29ba: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t727;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t727;

    // 0x6f9b967ccf4f29bc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t728;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t728;

    // 0x6f9b967ccf4f29be: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t729;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t729;

    // 0x6f9b967ccf4f29c0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t730;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t730;

    // 0x6f9b967ccf4f29c2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t731;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t731;

    // 0x6f9b967ccf4f29c4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t732;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t732;

    // 0x6f9b967ccf4f29c6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t733;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t733;

    // 0x6f9b967ccf4f29c8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t734;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t734;

    // 0x6f9b967ccf4f29ca: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t735;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t735;

    // 0x6f9b967ccf4f29cc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t736;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t736;

    // 0x6f9b967ccf4f29ce: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t737;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t737;

    // 0x6f9b967ccf4f29d0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t738;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t738;

    // 0x6f9b967ccf4f29d2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t739;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t739;

    // 0x6f9b967ccf4f29d4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t740;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t740;

    // 0x6f9b967ccf4f29d6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t741;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t741;

    // 0x6f9b967ccf4f29d8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t742;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t742;

    // 0x6f9b967ccf4f29da: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t743;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t743;

    // 0x6f9b967ccf4f29dc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t744;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t744;

    // 0x6f9b967ccf4f29de: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t745;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t745;

    // 0x6f9b967ccf4f29e0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t746;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t746;

    // 0x6f9b967ccf4f29e2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t747;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t747;

    // 0x6f9b967ccf4f29e4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t748;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t748;

    // 0x6f9b967ccf4f29e6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t749;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t749;

    // 0x6f9b967ccf4f29e8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t750;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t750;

    // 0x6f9b967ccf4f29ea: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t751;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t751;

    // 0x6f9b967ccf4f29ec: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t752;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t752;

    // 0x6f9b967ccf4f29ee: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t753;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t753;

    // 0x6f9b967ccf4f29f0: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t754;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t754;

    // 0x6f9b967ccf4f29f2: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t755;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t755;

    // 0x6f9b967ccf4f29f4: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t756;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t756;

    // 0x6f9b967ccf4f29f6: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t757;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t757;

    // 0x6f9b967ccf4f29f8: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t758;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t758;

    // 0x6f9b967ccf4f29fa: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t759;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t759;

    // 0x6f9b967ccf4f29fc: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t760;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t760;

    // 0x6f9b967ccf4f29fe: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t761;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t761;

    // 0x6f9b967ccf4f2a00: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t762;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t762;

    // 0x6f9b967ccf4f2a02: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t763;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t763;

    // 0x6f9b967ccf4f2a04: add byte ptr [rax], al
    *(uint8_t*)0x6f9b967ccf4f29b0 = t764;
    *(uint8_t*)0x6f9b967ccf4f29b0 = t764;
```
