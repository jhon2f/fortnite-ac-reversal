# Devirtualized pseudocode — chain bdll_1803a9ab0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a9ab0` |
| seed | `0x773d2de6fa7f754b` |
| insns_emulated | `1256` |
| expected_insns | `5365` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803a8a2f)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a8a2f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1110 |
| raw mem_writes | 1170 |
| stmts after lifting | 2278 |
| constant-only writes before fold | 1172 |
| constant-only writes after fold  | 1172 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 605 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x17fffb669
   rcx = 0x1803a8a1e
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803a8a2f
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = (v2822 * v2792)
    t4 = zext<?>(v2833)
    t5 = zext<?>(v2836)
    t6 = zext<?>(v2851)
    t7 = zext<?>(v2856)
    t8 = (v2864 >> 0x1e)
    t9 = zext<?>(v2873)
   t10 = zext<?>(v2876)
   t11 = (v2884 >> 0x1e)
   t12 = zext<?>(v2906)
   t13 = zext<?>(v2922)
   t14 = concat(0x0, (((~(v2948) & ~(v2952)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v2956)
   t16 = zext<?>(v2959)
   t17 = (v2960 << 0x1e)
   t18 = (v2857 | v2970)
   t19 = zext<?>(v2984)
   t20 = (v2805 >> 0x3c)
   t21 = (v2999 >> 0x3c)
   t22 = concat(extract<63:8>(v2992), (extract<7:0>(v2992) + extract<7:0>(v3001)))
   t23 = concat(extract<63:8>(v2985), (((~(v3029) & ~(v3033)) == 1) ? 0x1 : 0x0))
   t24 = concat(extract<63:8>(v2877), ((v3042 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, ((((~(v2948) & ~(v2952)) == 1) ? 0x1 : 0x0) & ((v3042 == 1) ? 0x1 : 0x0)))
   t26 = concat(0x0, (((((~(v2948) & ~(v2952)) == 1) ? 0x1 : 0x0) & ((v3042 == 1) ? 0x1 : 0x0)) | (((~(v3029) & ~(v3033)) == 1) ? 0x1 : 0x0)))
   t27 = concat(0x0, ((((((~(v2948) & ~(v2952)) == 1) ? 0x1 : 0x0) & ((v3042 == 1) ? 0x1 : 0x0)) | (((~(v3029) & ~(v3033)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v2992) + extract<7:0>(v3001))))
   t28 = zext<?>(v3073)
   t29 = (v3074 << 0x3c)
   t30 = (v2977 & v3083)
   t31 = (v3085 | v3076)
   t32 = (v3226 - v3092)
   t33 = (v4148 ^ v4146)
   t34 = (v4150 * v4146)
   t35 = (v4161 >> 0x3c)
   t36 = (v4170 >> 0x20)
   t37 = (v4172 >> (zext<64>(extract<7:0>(v4163)) & 0x3f))
   t38 = (v4188 ^ v4186)
   t39 = (v4190 * v4186)
   t40 = (v4201 >> 0x3c)
   t41 = (v4212 >> 0x20)
   t42 = (v4214 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t43 = (v4179 ^ v4157)
   t44 = (v4228 * v4146)
   t45 = (v4221 ^ v4197)
   t46 = (v4239 * v4186)
   t47 = (v4235 ^ v4246)
   t48 = (v4257 ^ v4250)
   t49 = (v4268 ^ v4266)
   t50 = (v4270 * v4266)
   t51 = (v4281 >> 0x3c)
   t52 = (v4290 >> 0x20)
   t53 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t54 = (v4299 ^ v4277)
   t55 = (v4306 * v4266)
   t56 = (v4313 ^ v4246)
   t57 = (v4335 ^ v4317)
   t58 = (v4337 | v4259)
   t59 = concat(extract<63:8>(v4259), ((v4369 == 1) ? 0x1 : 0x0))
   t60 = (v4375 ^ v4373)
   t61 = (v4377 * v4373)
   t62 = (v4388 >> 0x3c)
   t63 = (v4397 >> 0x20)
   t64 = (v4399 >> (zext<64>(extract<7:0>(v4390)) & 0x3f))
   t65 = (v4406 ^ v4384)
   t66 = (v4413 * v4373)
   t67 = concat(extract<63:8>(v4259), 0x0)
   t68 = (v4420 ^ v4246)
   t69 = concat(0x0, ((v4446 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4676)
   t71 = zext<?>(v4681)
   t72 = (v4689 >> 0x15)
   t73 = concat(0x0, ((v4707 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4715)
   t75 = (v4724 << 0x15)
   t76 = (v4682 | v4726)
   t77 = (v4740 >> 0x2a)
   t78 = concat(0x0, ((v4761 == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v4765)
   t80 = zext<?>(v4773)
   t81 = zext<?>(v4782)
   t82 = (v4774 << 0x2a)
   t83 = (v4733 & v4797)
   t84 = (v4799 | v4790)
   t85 = (v4813 >> 0x3f)
   t86 = concat(extract<63:8>(v4783), ((v4827 == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, (((v4707 == 1) ? 0x1 : 0x0) & ((v4827 == 1) ? 0x1 : 0x0)))
   t88 = concat(0x0, ((((v4707 == 1) ? 0x1 : 0x0) & ((v4827 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4815)))
   t89 = zext<?>(v4846)
   t90 = (v4847 << 0x3f)
   t91 = ((extract<0:0>((v4806 >> 0x3f)) == 0) ? v4806 : (v4806 & (v4806 - 0x8000000000000000)))
   t92 = (v4857 - v4859)
   t93 = (v4861 + v4849)
   t94 = (v4894 ^ v4892)
   t95 = (v4896 * v4892)
   t96 = (v4907 >> 0x3c)
   t97 = (v4916 >> 0x20)
   t98 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
   t99 = (v4925 ^ v4903)
  t100 = (v4943 ^ v4941)
  t101 = (v4945 * v4941)
  t102 = (v4956 >> 0x3c)
  t103 = (v4965 >> 0x20)
  t104 = (v4967 >> (zext<64>(extract<7:0>(v4958)) & 0x3f))
  t105 = (v4939 * v4892)
  t106 = (v4974 ^ v4952)
  t107 = (v4985 * v4941)
  t108 = (v4998 ^ v4996)
  t109 = (v5000 * v4996)
  t110 = (v5011 >> 0x3c)
  t111 = (v5020 >> 0x20)
  t112 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
  t113 = (v5029 ^ v5007)
  t114 = (v5036 * v4996)
  t115 = (v5043 ^ v4992)
  t116 = (v5054 ^ v5047)
  t117 = (v5065 ^ v5063)
  t118 = (v5067 * v5063)
  t119 = (v5078 >> 0x3c)
  t120 = (v5087 >> 0x20)
  t121 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t122 = (v5096 ^ v5074)
  t123 = (v5103 * v5063)
  t124 = (v5110 ^ v4992)
  t125 = (v5121 ^ v5114)
  t126 = (v4981 ^ v4992)
  t127 = (v5148 + v5130)
  t128 = (v5123 | v5056)
  t129 = concat(0x0, ((v5170 == 1) ? 0x1 : 0x0))
  t130 = (v5176 ^ v5174)
  t131 = (v5178 * v5174)
  t132 = (v5189 >> 0x3c)
  t133 = (v5198 >> 0x20)
  t134 = (v5200 >> (zext<64>(extract<7:0>(v5191)) & 0x3f))
  t135 = (v5207 ^ v5185)
  t136 = (v5214 * v5174)
  t137 = (v5221 ^ v4992)
  t138 = concat(0x0, ((v5240 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5246)
  t140 = (v5150 * v5254)
  t141 = (v5572 - v5537)
  t142 = zext<?>(v5615)
  t143 = zext<?>(v5624)
  t144 = zext<?>(v5633)
  t145 = concat(0x0, (((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((v5690 == 0) ? 0x1 : 0x0))
  t147 = zext<?>(v5696)
  t148 = zext<?>(v5699)
  t149 = zext<?>(v5702)
  t150 = (v5711 << 0x1e)
  t151 = (v5634 | v5721)
  t152 = zext<?>(v5735)
  t153 = zext<?>(v5744)
  t154 = concat(0x0, (((~(v5761) & ~(v5765)) == 1) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v5703), ((v5774 == 1) ? 0x1 : 0x0))
  t156 = concat(0x0, ((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0)))
  t157 = concat(0x0, (((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0)) | (((~(v5761) & ~(v5765)) == 1) ? 0x1 : 0x0)))
  t158 = concat(extract<63:8>(v5703), ((v5797 == 0) ? 0x1 : 0x0))
  t159 = concat(0x0, ((v5797 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((v5690 == 0) ? 0x1 : 0x0) & ((v5797 == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, ((((v5690 == 0) ? 0x1 : 0x0) & ((v5797 == 1) ? 0x1 : 0x0)) | ((v5797 == 0) ? 0x1 : 0x0)))
  t162 = concat(0x0, (((((v5690 == 0) ? 0x1 : 0x0) & ((v5797 == 1) ? 0x1 : 0x0)) | ((v5797 == 0) ? 0x1 : 0x0)) + v3016))
  t163 = concat(0x0, -((((((v5690 == 0) ? 0x1 : 0x0) & ((v5797 == 1) ? 0x1 : 0x0)) | ((v5797 == 0) ? 0x1 : 0x0)) + v3016)))
  t164 = concat(0x0, (-((((((v5690 == 0) ? 0x1 : 0x0) & ((v5797 == 1) ? 0x1 : 0x0)) | ((v5797 == 0) ? 0x1 : 0x0)) + v3016)) + (((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0)) | (((~(v5761) & ~(v5765)) == 1) ? 0x1 : 0x0))))
  t165 = zext<?>(v5842)
  t166 = (v5843 << 0x3c)
  t167 = (v5728 & v5852)
  t168 = (v5854 | v5845)
  t169 = (v5870 ^ v5868)
  t170 = (v5872 * v5868)
  t171 = (v5883 >> 0x3c)
  t172 = (v5892 >> 0x20)
  t173 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
  t174 = (v5901 ^ v5879)
  t175 = (v5917 ^ v5915)
  t176 = (v5919 * v5915)
  t177 = (v5930 >> 0x3c)
  t178 = (v5939 >> 0x20)
  t179 = (v5941 >> (zext<64>(extract<7:0>(v5932)) & 0x3f))
  t180 = (v5908 * v5868)
  t181 = (v5948 ^ v5926)
  t182 = (v5959 * v5915)
  t183 = (v5966 ^ v5955)
  t184 = (v5988 - v5586)
  t185 = (v5998 + v5990)
  t186 = (v6010 ^ v6008)
  t187 = (v6012 * v6008)
  t188 = (v6023 >> 0x3c)
  t189 = (v6032 >> 0x20)
  t190 = (v6034 >> (zext<64>(extract<7:0>(v6025)) & 0x3f))
  t191 = (v6041 ^ v6019)
  t192 = (v6048 * v6008)
  t193 = (v6055 ^ v5955)
  t194 = (v6066 ^ v6059)
  t195 = concat(0x0, ((v6080 == 0) ? 0x1 : 0x0))
  t196 = (v6097 ^ v6095)
  t197 = (v6099 * v6095)
  t198 = (v6110 >> 0x3c)
  t199 = (v6119 >> 0x20)
  t200 = (v6121 >> (zext<64>(extract<7:0>(v6112)) & 0x3f))
  t201 = (v6128 ^ v6106)
  t202 = (v6135 * v6095)
  t203 = (v6142 ^ v5955)
  t204 = (v6153 ^ v6146)
  t205 = concat(0x0, ((v6167 == 0) ? 0x1 : 0x0))
  t206 = (v6162 | v6075)
  t207 = concat(extract<63:8>(v6075), ((v6187 == 1) ? 0x1 : 0x0))
  t208 = (v6193 ^ v6191)
  t209 = (v6195 * v6191)
  t210 = (v6206 >> 0x3c)
  t211 = (v6215 >> 0x20)
  t212 = (v6217 >> (zext<64>(extract<7:0>(v6208)) & 0x3f))
  t213 = (v6224 ^ v6202)
  t214 = (v6231 * v6191)
  t215 = (v6238 ^ v5955)
  t216 = concat(0x0, ((v6271 == 0) ? 0x1 : 0x0))
  t217 = concat(0x0, ((v6271 == 1) ? 0x1 : 0x0))
  t218 = (v6398 - v6396)
  t219 = (v6423 - v5586)
  t220 = (v6449 + v6441)
  t221 = -(v6396)
  t222 = (v6481 + v6473)
  t223 = (v4144 ^ v6491)
  t224 = (v6493 * v6491)
  t225 = (v6504 >> 0x3c)
  t226 = (v6513 >> 0x20)
  t227 = (v6515 >> (zext<64>(extract<7:0>(v6506)) & 0x3f))
  t228 = (v6522 ^ v6500)
  t229 = (v6529 * v6491)
  t230 = (v6536 ^ v4246)
  t231 = (v6540 - v5586)
  t232 = (v6591 + v6583)
  t233 = (v5586 + v4610)
  t234 = (v6625 + v6639)
  t235 = zext<?>(v6670)
  t236 = zext<?>(v6680)
  t237 = zext<?>(v6698)
  t238 = (v6699 << 0x1e)
  t239 = (v6681 | v6709)
  t240 = zext<?>(v6723)
  t241 = concat(extract<63:8>(v6739), (extract<7:0>(v6739) + zext<?>(v6733)))
  t242 = (v6716 & v6749)
  t243 = zext<?>(v6759)
  t244 = (v6760 << 0x3c)
  t245 = (v6751 | v6762)
  t246 = (v6776 * v6769)
  t247 = (v6778 - v6782)
  t248 = (v6796 * v6782)
  t249 = (v6869 ^ v6867)
  t250 = (v6871 * v6867)
  t251 = (v6882 >> 0x3c)
  t252 = (v6891 >> 0x20)
  t253 = (v6893 >> (zext<64>(extract<7:0>(v6884)) & 0x3f))
  t254 = (v6900 ^ v6878)
  t255 = (v6930 * v6867)
  t256 = (v5861 ^ v6941)
  t257 = (v6943 * v6941)
  t258 = (v6954 >> 0x3c)
  t259 = (v6963 >> 0x20)
  t260 = (v6965 >> (zext<64>(extract<7:0>(v6956)) & 0x3f))
  t261 = (v6972 ^ v6950)
  t262 = (v6979 * v6941)
  t263 = (v6990 ^ v6937)
  t264 = zext<?>(v6999)
  t265 = (v7007 ^ v6992)
  t266 = (v7016 + v7009)
  t267 = zext<?>(v7026)
  t268 = zext<?>(v7036)
  t269 = zext<?>(v7044)
  t270 = zext<?>(v7049)
  t271 = zext<?>(v7065)
  t272 = zext<?>(v7141)
  t273 = zext<?>(v7159)
  t274 = (v7018 >> 0x1e)
  t275 = zext<?>(v7241)
  t276 = zext<?>(v7244)
  t277 = concat(extract<63:8>(v7245), (extract<7:0>(v6992) ^ 0xef))
  t278 = concat(extract<63:8>(v7245), ((extract<7:0>(v6992) ^ 0xef) + 0x33))
  t279 = concat(extract<63:8>(v7242), (extract<7:0>(v6992) ^ 0x1a))
  t280 = concat(extract<63:8>(v7242), ((extract<7:0>(v6992) ^ 0x1a) + 0xec))
  t281 = zext<?>(v7277)
  t282 = concat(extract<63:8>(v7278), (((extract<7:0>(v6992) ^ 0x1a) + 0xec) & 0x7))
  t283 = zext<?>(v7287)
  t284 = zext<?>(v7296)
  t285 = concat(0x0, (extract<15:0>(v7296) + zext<?>(v7372)))
  t286 = zext<?>(v7403)
  t287 = zext<?>(v7414)
  t288 = zext<?>(v7424)
  t289 = concat(extract<63:8>(v7425), (extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)))
  t290 = zext<?>(v7440)
  t291 = zext<?>(v7443)
  t292 = concat(extract<63:8>(v7425), ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) | ((extract<7:0>(v6992) ^ 0xef) + 0x33)))
  t293 = concat(extract<63:8>(v7444), (extract<7:0>((v7432 + v7254)) - ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) | ((extract<7:0>(v6992) ^ 0xef) + 0x33))))
  t294 = concat(extract<63:8>(v7441), ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) & 0x7))
  t295 = concat(extract<63:8>(v7453), (extract<7:0>((v7432 + v7254)) & 0x7))
  t296 = zext<?>(v7477)
  t297 = concat(extract<63:8>(v7478), (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3))
  t298 = zext<?>(v7487)
  t299 = concat(extract<63:8>(v7488), (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3))
  t300 = zext<?>(v7497)
  t301 = concat(extract<63:8>(v7498), ((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) & 0x7))
  t302 = zext<?>(v7511)
  t303 = concat(extract<63:8>(v7278), (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))
  t304 = concat(extract<63:8>(v7441), (((~(v7535) & ~(v7539)) == 1) ? 0x1 : 0x0))
  t305 = concat(extract<63:8>(v7512), (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)))
  t306 = concat(extract<63:8>(v7488), ((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))))
  t307 = zext<?>(v7570)
  t308 = zext<?>(v7573)
  t309 = zext<?>(v7576)
  t310 = concat(extract<63:8>(v7488), (((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)))
  t311 = concat(extract<63:8>(v7586), (extract<7:0>((v7562 + v7574)) & 0x7))
  t312 = concat(extract<63:8>(v7571), (((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) & 0x7))
  t313 = concat(extract<63:8>(v7444), ((extract<7:0>((v7432 + v7254)) - ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) | ((extract<7:0>(v6992) ^ 0xef) + 0x33))) & 0x7))
  t314 = concat(extract<63:8>(v7453), (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))
  t315 = concat(extract<63:8>(v7488), ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)))
  t316 = concat(extract<63:8>(v7577), (extract<7:0>((v7562 + v7574)) - ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))))
  t317 = zext<?>(v7663)
  t318 = concat(extract<63:8>(v7577), ((extract<7:0>((v7562 + v7574)) - ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))) << 0x3))
  t319 = concat(extract<63:8>(v7577), (((extract<7:0>((v7562 + v7574)) - ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))) << 0x3) | ((extract<7:0>((v7432 + v7254)) - ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) | ((extract<7:0>(v6992) ^ 0xef) + 0x33))) & 0x7)))
  t320 = concat(extract<63:8>(v7664), ((extract<7:0>((v7562 + v7574)) - ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))) & 0x7))
  t321 = concat(extract<63:8>(v7242), (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6))
  t322 = concat(extract<63:8>(v7245), (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6))
  t323 = concat(extract<63:8>(v7634), (((~(v7703) & ~(v7707)) == 1) ? 0x1 : 0x0))
  t324 = concat(extract<63:8>(v7711), ((v7729 == 1) ? 0x1 : 0x0))
  t325 = concat(extract<63:8>(v7711), (((v7729 == 1) ? 0x1 : 0x0) & v7551))
  t326 = concat(extract<63:8>(v7711), ((((v7729 == 1) ? 0x1 : 0x0) & v7551) | (((~(v7703) & ~(v7707)) == 1) ? 0x1 : 0x0)))
  t327 = concat(extract<63:8>(v7634), (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0))
  t328 = concat(extract<63:8>(v7571), ((v7762 == 1) ? 0x1 : 0x0))
  t329 = concat(extract<63:8>(v7571), (((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)))
  t330 = concat(extract<63:8>(v7571), ((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)))
  t331 = concat(extract<63:8>(v7571), (((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)))
  t332 = zext<?>(v7788)
  t333 = concat(extract<63:8>(v7789), ((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)))
  t334 = concat(extract<63:8>(v7242), (((~(v7800) & ~(v7804)) == 1) ? 0x1 : 0x0))
  t335 = concat(extract<63:8>(v7634), ((v7813 == 1) ? 0x1 : 0x0))
  t336 = concat(extract<63:8>(v7571), ((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) + (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)))
  t337 = zext<?>(v7825)
  t338 = zext<?>(v7833)
  t339 = (v7842 | v6082)
  t340 = concat(extract<63:8>(v7634), (((v7813 == 1) ? 0x1 : 0x0) & (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)))
  t341 = concat(extract<63:8>(v7634), ((((v7813 == 1) ? 0x1 : 0x0) & (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)) | (((~(v7800) & ~(v7804)) == 1) ? 0x1 : 0x0)))
  t342 = concat(extract<63:8>(v7634), (((((v7813 == 1) ? 0x1 : 0x0) & (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)) | (((~(v7800) & ~(v7804)) == 1) ? 0x1 : 0x0)) + ((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6))))
  t343 = concat(extract<63:8>(v7571), (((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) + (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)) + ((((v7729 == 1) ? 0x1 : 0x0) & v7551) | (((~(v7703) & ~(v7707)) == 1) ? 0x1 : 0x0))))
  t344 = concat(extract<63:8>(v7571), ((((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) + (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)) + ((((v7729 == 1) ? 0x1 : 0x0) & v7551) | (((~(v7703) & ~(v7707)) == 1) ? 0x1 : 0x0))) - (((((v7813 == 1) ? 0x1 : 0x0) & (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)) | (((~(v7800) & ~(v7804)) == 1) ? 0x1 : 0x0)) + ((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)))))
  t345 = concat(extract<63:8>(v7571), (((((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) + (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)) + ((((v7729 == 1) ? 0x1 : 0x0) & v7551) | (((~(v7703) & ~(v7707)) == 1) ? 0x1 : 0x0))) - (((((v7813 == 1) ? 0x1 : 0x0) & (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)) | (((~(v7800) & ~(v7804)) == 1) ? 0x1 : 0x0)) + ((((((v7762 == 1) ? 0x1 : 0x0) & (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0)) | (((~(v7749) & ~(v7753)) == 1) ? 0x1 : 0x0)) + (((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x6)) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x6)))) << 0x6))
  t346 = concat(extract<63:8>(v7577), ((((extract<7:0>((v7562 + v7574)) - ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))) << 0x3) | ((extract<7:0>((v7432 + v7254)) - ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) | ((extract<7:0>(v6992) ^ 0xef) + 0x33))) & 0x7)) & 0x3f))
  t347 = (v7919 * v7834)
  t348 = zext<?>(v7927)
  t349 = (v7853 | v6169)
  t350 = (v7935 | v7844)
  t351 = (v7960 * v7928)
  t352 = (v7966 * v7928)
  t353 = (v7972 * v7942)
  t354 = (v7980 + v7962)
  t355 = (v8383 * v7942)
  t356 = (v8389 + v8385)
  t357 = (v8430 + v5130)
  t358 = (v8438 * v8446)
  t359 = (v8420 - v8448)
  t360 = (v8468 + v8460)
  t361 = (v8490 - v8482)
  t362 = (v8512 - v8504)
  t363 = (v8536 - v8528)
  t364 = (v8560 - v8552)
  t365 = (v8700 - v8698)
  t366 = (v8710 + v8702)
  t367 = (v8892 * v8446)
  t368 = (v8898 * v8446)
  t369 = (v8904 + v8900)
  t370 = (v8906 + 0x610c4)
  t371 = (v8934 + v8926)
  t372 = (v8956 + v8948)
  t373 = (v8978 + v8970)
  t374 = (v9000 + v8992)
  t375 = (v8894 + v8698)
  t376 = (v9062 + v9054)
  t377 = (v9064 + v6649)
  t378 = zext<?>(v9094)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2050)
  t387 = extract<55:48>(v2050)
  t388 = extract<47:40>(v2050)
  t389 = extract<39:32>(v2050)
  t390 = extract<31:24>(v2050)
  t391 = extract<23:16>(v2050)
  t392 = extract<15:8>(v2050)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2048)
  t401 = extract<55:48>(v2048)
  t402 = extract<47:40>(v2048)
  t403 = extract<39:32>(v2048)
  t404 = extract<31:24>(v2048)
  t405 = extract<23:16>(v2048)
  t406 = extract<15:8>(v2048)
  t407 = extract<63:56>(v2049)
  t408 = extract<55:48>(v2049)
  t409 = extract<47:40>(v2049)
  t410 = extract<39:32>(v2049)
  t411 = extract<31:24>(v2049)
  t412 = extract<23:16>(v2049)
  t413 = extract<15:8>(v2049)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2054)
  t422 = extract<55:48>(v2054)
  t423 = extract<47:40>(v2054)
  t424 = extract<39:32>(v2054)
  t425 = extract<31:24>(v2054)
  t426 = extract<23:16>(v2054)
  t427 = extract<15:8>(v2054)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2247)
  t436 = extract<55:48>(v2247)
  t437 = extract<47:40>(v2247)
  t438 = extract<39:32>(v2247)
  t439 = extract<31:24>(v2247)
  t440 = extract<23:16>(v2247)
  t441 = extract<15:8>(v2247)
  t442 = extract<63:56>(v2058)
  t443 = extract<55:48>(v2058)
  t444 = extract<47:40>(v2058)
  t445 = extract<39:32>(v2058)
  t446 = extract<31:24>(v2058)
  t447 = extract<23:16>(v2058)
  t448 = extract<15:8>(v2058)
  t449 = extract<63:56>(v2053)
  t450 = extract<55:48>(v2053)
  t451 = extract<47:40>(v2053)
  t452 = extract<39:32>(v2053)
  t453 = extract<31:24>(v2053)
  t454 = extract<23:16>(v2053)
  t455 = extract<15:8>(v2053)
  t456 = extract<63:56>(v2057)
  t457 = extract<55:48>(v2057)
  t458 = extract<47:40>(v2057)
  t459 = extract<39:32>(v2057)
  t460 = extract<31:24>(v2057)
  t461 = extract<23:16>(v2057)
  t462 = extract<15:8>(v2057)
  t463 = extract<63:56>(v2792)
  t464 = extract<55:48>(v2792)
  t465 = extract<47:40>(v2792)
  t466 = extract<39:32>(v2792)
  t467 = extract<31:24>(v2792)
  t468 = extract<23:16>(v2792)
  t469 = extract<15:8>(v2792)
  t470 = extract<31:0>(v2805)
  t471 = (v2809 & 0x3fffffff)
  t472 = extract<31:0>(v2829)
  t473 = (v2833 & 0x3fffffff)
  t474 = extract<31:24>(v2836)
  t475 = extract<23:16>(v2836)
  t476 = extract<15:8>(v2836)
  t477 = extract<7:0>(v2836)
  t478 = extract<31:0>((v2805 + v2829))
  t479 = (v2851 & 0x3fffffff)
  t480 = extract<31:0>(v2866)
  t481 = (v2873 & 0x3fffffff)
  t482 = extract<63:56>(v2854)
  t483 = extract<55:48>(v2854)
  t484 = extract<47:40>(v2854)
  t485 = extract<39:32>(v2854)
  t486 = extract<31:24>(v2854)
  t487 = extract<23:16>(v2854)
  t488 = extract<15:8>(v2854)
  t489 = extract<31:0>(v2899)
  t490 = extract<63:56>(v2899)
  t491 = extract<55:48>(v2899)
  t492 = extract<47:40>(v2899)
  t493 = extract<39:32>(v2899)
  t494 = extract<31:24>(v2899)
  t495 = extract<23:16>(v2899)
  t496 = extract<15:8>(v2899)
  t497 = (v2906 & 0x3fffffff)
  t498 = extract<31:24>(v2922)
  t499 = extract<23:16>(v2922)
  t500 = extract<15:8>(v2922)
  t501 = extract<7:0>(v2922)
  t502 = (v2812 - v2856)
  t503 = extract<31:0>((v2954 + v2909))
  t504 = (extract<31:0>(v2866) + v2956)
  t505 = (v2959 & 0x3fffffff)
  t506 = extract<63:56>(v3001)
  t507 = extract<55:48>(v3001)
  t508 = extract<47:40>(v3001)
  t509 = extract<39:32>(v3001)
  t510 = extract<31:24>(v3001)
  t511 = extract<23:16>(v3001)
  t512 = extract<15:8>(v3001)
  t513 = (v2876 - v2984)
  t514 = (v2956 & 0x3fffffff)
  t515 = ((((((~(v2948) & ~(v2952)) == 1) ? 0x1 : 0x0) & ((v3042 == 1) ? 0x1 : 0x0)) | (((~(v3029) & ~(v3033)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v2992) + extract<7:0>(v3001)))
  t516 = zext<?>(v3072)
  t517 = extract<63:56>(v3092)
  t518 = extract<55:48>(v3092)
  t519 = extract<47:40>(v3092)
  t520 = extract<39:32>(v3092)
  t521 = extract<31:24>(v3092)
  t522 = extract<23:16>(v3092)
  t523 = extract<15:8>(v3092)
  t524 = extract<63:56>(v3238)
  t525 = extract<55:48>(v3238)
  t526 = extract<47:40>(v3238)
  t527 = extract<39:32>(v3238)
  t528 = extract<31:24>(v3238)
  t529 = extract<23:16>(v3238)
  t530 = extract<15:8>(v3238)
  t531 = extract<63:56>(v4246)
  t532 = extract<55:48>(v4246)
  t533 = extract<47:40>(v4246)
  t534 = extract<39:32>(v4246)
  t535 = extract<31:24>(v4246)
  t536 = extract<23:16>(v4246)
  t537 = extract<15:8>(v4246)
  t538 = (v4431 - v4438)
  t539 = extract<63:56>(v4580)
  t540 = extract<55:48>(v4580)
  t541 = extract<47:40>(v4580)
  t542 = extract<39:32>(v4580)
  t543 = extract<31:24>(v4580)
  t544 = extract<23:16>(v4580)
  t545 = extract<15:8>(v4580)
  t546 = extract<63:56>(v4595)
  t547 = extract<55:48>(v4595)
  t548 = extract<47:40>(v4595)
  t549 = extract<39:32>(v4595)
  t550 = extract<31:24>(v4595)
  t551 = extract<23:16>(v4595)
  t552 = extract<15:8>(v4595)
  t553 = extract<31:0>((v4144 + v4674))
  t554 = (v4676 & 0x1fffff)
  t555 = (v4681 - 0x2d0)
  t556 = (extract<31:0>(v4691) + extract<31:0>(v4713))
  t557 = (v4715 & 0x1fffff)
  t558 = (extract<31:0>(v4763) & extract<31:0>(v4713))
  t559 = (v4765 + extract<31:0>(v4742))
  t560 = (v4715 | v4773)
  t561 = (v4782 & 0x1fffff)
  t562 = ((((v4707 == 1) ? 0x1 : 0x0) & ((v4827 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4815))
  t563 = zext<?>(v4845)
  t564 = extract<63:56>(v5130)
  t565 = extract<55:48>(v5130)
  t566 = extract<47:40>(v5130)
  t567 = extract<39:32>(v5130)
  t568 = extract<31:24>(v5130)
  t569 = extract<23:16>(v5130)
  t570 = extract<15:8>(v5130)
  t571 = (v5225 - v5232)
  t572 = (extract<31:0>(v5244) & extract<31:0>(v5172))
  t573 = extract<63:56>(v5247)
  t574 = extract<55:48>(v5247)
  t575 = extract<47:40>(v5247)
  t576 = extract<39:32>(v5247)
  t577 = extract<31:24>(v5246)
  t578 = extract<23:16>(v5246)
  t579 = extract<15:8>(v5246)
  t580 = -(extract<31:0>(v5613))
  t581 = (v5615 & 0x3fffffff)
  t582 = -(v5633)
  t583 = (v5624 & 0x3fffffff)
  t584 = extract<31:0>((v5694 + v5692))
  t585 = extract<31:0>(v5676)
  t586 = (v5699 - v5696)
  t587 = -(v5696)
  t588 = (v5702 & 0x3fffffff)
  t589 = -(v5744)
  t590 = (v5735 & 0x3fffffff)
  t591 = (-((((((v5690 == 0) ? 0x1 : 0x0) & ((v5797 == 1) ? 0x1 : 0x0)) | ((v5797 == 0) ? 0x1 : 0x0)) + v3016)) + (((((~(v5670) & ~(v5674)) == 1) ? 0x1 : 0x0) & ((v5774 == 1) ? 0x1 : 0x0)) | (((~(v5761) & ~(v5765)) == 1) ? 0x1 : 0x0)))
  t592 = zext<?>(v5841)
  t593 = extract<63:56>(v5970)
  t594 = extract<55:48>(v5970)
  t595 = extract<47:40>(v5970)
  t596 = extract<39:32>(v5970)
  t597 = extract<31:24>(v5970)
  t598 = extract<23:16>(v5970)
  t599 = extract<15:8>(v5970)
  t600 = (v6242 - v6256)
  t601 = extract<63:56>(v6649)
  t602 = extract<55:48>(v6649)
  t603 = extract<47:40>(v6649)
  t604 = extract<39:32>(v6649)
  t605 = extract<31:24>(v6649)
  t606 = extract<23:16>(v6649)
  t607 = extract<15:8>(v6649)
  t608 = (extract<31:0>(v6668) + 0x1)
  t609 = (v6670 & 0x3fffffff)
  t610 = (v6680 - v2836)
  t611 = (extract<31:0>(v6696) + zext<?>(v6690))
  t612 = (v6698 & 0x3fffffff)
  t613 = (v6723 - v2922)
  t614 = (extract<7:0>(v6739) + zext<?>(v6733))
  t615 = zext<?>(v6758)
  t616 = extract<63:56>(v6911)
  t617 = extract<55:48>(v6911)
  t618 = extract<47:40>(v6911)
  t619 = extract<39:32>(v6911)
  t620 = extract<31:24>(v6911)
  t621 = extract<23:16>(v6911)
  t622 = extract<15:8>(v6911)
  t623 = (extract<31:0>(v6937) ^ extract<31:0>(v6986))
  t624 = (v6999 ^ 0xc6871d82)
  t625 = (0x3fff8000 & extract<31:0>(v7018))
  t626 = extract<31:0>(v7018)
  t627 = (v7044 & 0x7fff)
  t628 = (v7036 >> 0xf)
  t629 = (v7026 + 0x26965bc6)
  t630 = (v7141 & 0x1ffff)
  t631 = extract<31:24>(v7159)
  t632 = extract<23:16>(v7159)
  t633 = extract<15:8>(v7159)
  t634 = extract<31:0>(v6992)
  t635 = extract<31:0>(v7269)
  t636 = (v7287 >> 0x11)
  t637 = extract<31:0>(v7378)
  t638 = (0x7fff & v7403)
  t639 = (v7414 >> 0xb)
  t640 = extract<31:0>(v7432)
  t641 = extract<31:0>((v7432 + v7254))
  t642 = extract<31:0>(v7254)
  t643 = extract<31:0>(v7490)
  t644 = ((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) & 0x7)
  t645 = (v7414 >> 0xe)
  t646 = ((((extract<7:0>(v6992) ^ 0x1a) + 0xec) & 0x7) - ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) & 0x7))
  t647 = (((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) & 0x7) - (extract<7:0>((v7432 + v7254)) & 0x7))
  t648 = extract<63:56>(v7441)
  t649 = extract<55:48>(v7441)
  t650 = extract<47:40>(v7441)
  t651 = extract<39:32>(v7441)
  t652 = extract<31:24>(v7424)
  t653 = extract<23:16>(v7424)
  t654 = extract<15:8>(v7424)
  t655 = extract<31:0>(v7562)
  t656 = extract<31:0>((v7480 + v7541))
  t657 = extract<31:0>((v7562 + v7574))
  t658 = (((extract<7:0>((v7432 + v7254)) - ((extract<7:0>(v7424) + ((extract<7:0>(v6992) ^ 0x1a) + 0xec)) | ((extract<7:0>(v6992) ^ 0xef) + 0x33))) & 0x7) - (extract<7:0>((v7432 + v7254)) & 0x7))
  t659 = extract<63:56>(v7619)
  t660 = extract<55:48>(v7619)
  t661 = extract<47:40>(v7619)
  t662 = extract<39:32>(v7619)
  t663 = extract<31:24>(v7619)
  t664 = extract<23:16>(v7619)
  t665 = extract<15:8>(v7619)
  t666 = extract<63:56>(v7634)
  t667 = extract<55:48>(v7634)
  t668 = extract<47:40>(v7634)
  t669 = extract<39:32>(v7634)
  t670 = extract<31:24>(v7634)
  t671 = extract<23:16>(v7634)
  t672 = extract<15:8>(v7634)
  t673 = extract<31:0>(v7655)
  t674 = ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) & 0x7) - (extract<7:0>((v7562 + v7574)) & 0x7))
  t675 = extract<63:56>(v7711)
  t676 = extract<55:48>(v7711)
  t677 = extract<47:40>(v7711)
  t678 = extract<39:32>(v7711)
  t679 = extract<31:24>(v7711)
  t680 = extract<23:16>(v7711)
  t681 = extract<15:8>(v7711)
  t682 = (extract<7:0>((v7480 + v7541)) & 0x7)
  t683 = (((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) & 0x7) - (((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) & 0x7))
  t684 = (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))
  t685 = extract<31:0>(v7780)
  t686 = (((extract<7:0>((v7562 + v7574)) - ((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0))) & 0x7) - (extract<7:0>((v7562 + v7574)) & 0x7))
  t687 = (((((((extract<7:0>(v6992) ^ 0x1a) + 0xec) >> 0x3) + (extract<7:0>(v7511) + (((~(v7521) & ~(v7525)) == 1) ? 0x1 : 0x0))) | (((extract<7:0>(v6992) ^ 0xef) + 0x33) >> 0x3)) + (((~(v7611) & ~(v7615)) == 1) ? 0x1 : 0x0)) & 0x7)
  t688 = (v7403 << 0x11)
  t689 = (v7825 + v7159)
  t690 = extract<63:56>(v7942)
  t691 = extract<55:48>(v7942)
  t692 = extract<47:40>(v7942)
  t693 = extract<39:32>(v7942)
  t694 = extract<31:24>(v7942)
  t695 = extract<23:16>(v7942)
  t696 = extract<15:8>(v7942)
  t697 = extract<63:56>(v7984)
  t698 = extract<55:48>(v7984)
  t699 = extract<47:40>(v7984)
  t700 = extract<39:32>(v7984)
  t701 = extract<31:24>(v7984)
  t702 = extract<23:16>(v7984)
  t703 = extract<15:8>(v7984)
  t704 = extract<63:56>(v8005)
  t705 = extract<55:48>(v8005)
  t706 = extract<47:40>(v8005)
  t707 = extract<39:32>(v8005)
  t708 = extract<31:24>(v8005)
  t709 = extract<23:16>(v8005)
  t710 = extract<15:8>(v8005)
  t711 = extract<63:56>(v8574)
  t712 = extract<55:48>(v8574)
  t713 = extract<47:40>(v8574)
  t714 = extract<39:32>(v8574)
  t715 = extract<31:24>(v8574)
  t716 = extract<23:16>(v8574)
  t717 = extract<15:8>(v8574)
  t718 = concat(v8688, v8689, v8690, v8691, v8692, v8693, v8694, v8695, v8583, v8584, v8585, v8586, v8587, v8588, v8589, v8590)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180aa22b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18170db8a: mov rbp, rsp
    rbp = v2770;

    // 0x18170db94: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18170dba0: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x18170dbad: mov edi, ecx
    rdi = t1;

    // 0x18170dbaf: and edi, edx
    rdi = t2;

    // 0x18170dbbe: imul rsi, rax
    rsi = t3;

    // 0x18170dbc2: mov eax, esi
    rax = t4;

    // 0x18170dbc4: and eax, edx
    rax = t5;

    // 0x18170dbcc: lea eax, [rcx + rsi]
    rax = t6;

    // 0x18170dbcf: mov r10, rsi
    r10 = v2829;

    // 0x18170dbd2: and eax, edx
    rax = t7;

    // 0x18170dbd4: mov r8, rcx
    r8 = v2805;

    // 0x18170dbd7: shr r8, 0x1e
    r8 = t8;

    // 0x18170dbdb: mov esi, r8d
    rsi = t9;

    // 0x18170dbde: and esi, edx
    rsi = t10;

    // 0x18170dbe0: mov r9, r10
    r9 = v2854;

    // 0x18170dbe3: mov r11, r10
    r11 = v2854;

    // 0x18170dbea: shr r9, 0x1e
    r9 = t11;

    // 0x18170dbee: mov ebx, r9d
    rbx = t12;

    // 0x18170dbf1: mov r10, r9
    r10 = v2899;

    // 0x18170dbf8: and ebx, edx
    rbx = t13;

    // 0x18170dc0a: seta dl
    rdx = t14;

    // 0x18170dc0d: lea edi, [rdx + r10]
    rdi = t15;

    // 0x18170dc11: add r8d, edi
    r8 = t16;

    // 0x18170dc14: mov ebx, r8d
    rbx = t16;

    // 0x18170dc17: shl r8, 0x1e
    r8 = t17;

    // 0x18170dc1b: or rax, r8
    rax = t18;

    // 0x18170dc1e: and ebx, r9d
    rbx = t19;

    // 0x18170dc21: shr rcx, 0x3c
    rcx = t20;

    // 0x18170dc25: mov r8, r11
    r8 = v2886;

    // 0x18170dc28: shr r8, 0x3c
    r8 = t21;

    // 0x18170dc30: add cl, r8b
    rcx = t22;

    // 0x18170dc35: seta bl
    rbx = t23;

    // 0x18170dc3e: sete sil
    rsi = t24;

    // 0x18170dc42: and dl, sil
    rdx = t25;

    // 0x18170dc45: or dl, bl
    rdx = t26;

    // 0x18170dc47: mov r8, r12
    r8 = v2673;

    // 0x18170dc4a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18170dc52: add dl, cl
    rdx = t27;

    // 0x18170dc54: movzx ecx, dl
    rcx = t28;

    // 0x18170dc57: shl rcx, 0x3c
    rcx = t29;

    // 0x18170dc65: and rax, rdx
    rax = t30;

    // 0x18170dc68: or rax, rcx
    rax = t31;

    // 0x18170dcd7: sub rdx, rax
    rdx = t32;

    // 0x18170dcdd: imul rdx, rcx
    rdx = v3228;

    // 0x18170dce5: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2411;

    // 0x18170dcec: mov rax, r8
    rax = v3060;

    // 0x18170dcf5: mov rdx, rcx
    rdx = v3253;

    // 0x18170de7d: mov r10, rdx
    r10 = v3261;

    // 0x18170de80: xor r10, r8
    r10 = v3840;

    // 0x18170de87: mov rcx, r10
    rcx = v3851;

    // 0x18170de8e: mov rsi, r10
    rsi = v3851;

    // 0x18170dea9: mov r10, rdx
    r10 = v3261;

    // 0x18170deac: xor r10, r8
    r10 = v3891;

    // 0x18170deb3: mov rcx, r10
    rcx = v3902;

    // 0x18170deba: mov rbx, r10
    rbx = v3902;

    // 0x18170ded8: mov r10, rdx
    r10 = v3261;

    // 0x18170dee2: xor r10, r8
    r10 = v3949;

    // 0x18170dee9: mov rcx, r10
    rcx = v3971;

    // 0x18170def0: mov r14, r10
    r14 = v3971;

    // 0x18170df2f: mov r10, rdx
    r10 = v3261;

    // 0x18170df32: xor r10, r8
    r10 = v4045;

    // 0x18170df39: mov rcx, r10
    rcx = v4056;

    // 0x18170df40: mov r14, r10
    r14 = v4056;

    // 0x18170df76: mov r12, qword ptr [rax + 0x120]
    r12 = v2058;

    // 0x18170df87: mov r15, r12
    r15 = v4144;

    // 0x18170df8a: xor r15, r14
    r15 = t33;

    // 0x18170df8d: imul r15, r14
    r15 = t34;

    // 0x18170df91: mov rcx, r15
    rcx = v4157;

    // 0x18170df94: shr rcx, 0x3c
    rcx = t35;

    // 0x18170df98: mov r10, r15
    r10 = v4157;

    // 0x18170df9b: shr r10, 0x20
    r10 = t36;

    // 0x18170df9f: shr r10, cl
    r10 = t37;

    // 0x18170dfac: mov r8, r12
    r8 = v4144;

    // 0x18170dfaf: xor r8, r13
    r8 = t38;

    // 0x18170dfb2: imul r8, r13
    r8 = t39;

    // 0x18170dfb6: mov rcx, r8
    rcx = v4197;

    // 0x18170dfb9: shr rcx, 0x3c
    rcx = t40;

    // 0x18170dfbd: mov r9, rax
    r9 = v3255;

    // 0x18170dfc0: mov rax, r8
    rax = v4197;

    // 0x18170dfc3: shr rax, 0x20
    rax = t41;

    // 0x18170dfc7: shr rax, cl
    rax = t42;

    // 0x18170dfca: xor r10, r15
    r10 = t43;

    // 0x18170dfcd: imul r10, r14
    r10 = t44;

    // 0x18170dfd1: xor rax, r8
    rax = t45;

    // 0x18170dfd4: imul rax, r13
    rax = t46;

    // 0x18170dfd8: xor r10, rax
    r10 = t47;

    // 0x18170dfe5: xor r8, r10
    r8 = t48;

    // 0x18170dff2: mov r14, r12
    r14 = v4144;

    // 0x18170dff5: xor r14, r10
    r14 = t49;

    // 0x18170dff8: imul r14, r10
    r14 = t50;

    // 0x18170dffc: mov rcx, r14
    rcx = v4277;

    // 0x18170dfff: shr rcx, 0x3c
    rcx = t51;

    // 0x18170e003: mov r15, r14
    r15 = v4277;

    // 0x18170e006: shr r15, 0x20
    r15 = t52;

    // 0x18170e00a: shr r15, cl
    r15 = t53;

    // 0x18170e00d: xor r15, r14
    r15 = t54;

    // 0x18170e010: imul r15, r10
    r15 = t55;

    // 0x18170e014: xor r15, rax
    r15 = t56;

    // 0x18170e028: xor rcx, r15
    rcx = t57;

    // 0x18170e035: or rcx, r8
    rcx = t58;

    // 0x18170e038: sete r8b
    r8 = t59;

    // 0x18170e046: mov r15, r12
    r15 = v4144;

    // 0x18170e049: xor r15, r14
    r15 = t60;

    // 0x18170e04c: imul r15, r14
    r15 = t61;

    // 0x18170e050: mov rcx, r15
    rcx = v4384;

    // 0x18170e053: shr rcx, 0x3c
    rcx = t62;

    // 0x18170e057: mov r13, r15
    r13 = v4384;

    // 0x18170e05a: shr r13, 0x20
    r13 = t63;

    // 0x18170e05e: shr r13, cl
    r13 = t64;

    // 0x18170e061: xor r13, r15
    r13 = t65;

    // 0x18170e064: imul r13, r14
    r13 = t66;

    // 0x18170e068: and r8b, r11b
    r8 = t67;

    // 0x18170e06b: xor r13, rax
    r13 = t68;

    // 0x18170e081: sete r14b
    r14 = t69;

    // 0x18170e09a: or rcx, qword ptr [rbp - 0x40]
    rcx = v3127;

    // 0x18170e0a9: or rdx, r8
    rdx = v4492;

    // 0x18170e0b0: or rcx, r14
    rcx = v4485;

    // 0x18170e0b3: or rcx, rdx
    rcx = v4523;

    // 0x18170e0c0: imul rdi, rcx
    rdi = v4537;

    // 0x18170e0db: imul rdi, rcx
    rdi = v4553;

    // 0x18170e0f3: imul rsi, qword ptr [r9 + 0x38]
    rsi = v2050;

    // 0x18170e0ff: imul rcx, qword ptr [r9 + 0xc8]
    rcx = v2051;

    // 0x18170e10e: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x18170e118: mov rcx, qword ptr [r9 + 0x50]
    rcx = v2234;

    // 0x18170e146: mov rax, qword ptr [rbp - 0x20]
    rax = v3092;

    // 0x18170e14a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3238;

    // 0x18170e159: lea r8d, [r12 + rdx]
    r8 = t70;

    // 0x18170e162: and r8d, eax
    r8 = t71;

    // 0x18170e165: mov rcx, r12
    rcx = v4144;

    // 0x18170e168: shr rcx, 0x15
    rcx = t72;

    // 0x18170e171: setb al
    rax = t73;

    // 0x18170e174: add ecx, eax
    rcx = t74;

    // 0x18170e176: mov rdx, rcx
    rdx = v4716;

    // 0x18170e179: shl rdx, 0x15
    rdx = t75;

    // 0x18170e17d: or r8, rdx
    r8 = t76;

    // 0x18170e180: mov rdx, r12
    rdx = v4144;

    // 0x18170e183: shr rdx, 0x2a
    rdx = t77;

    // 0x18170e18f: sete dil
    rdi = t78;

    // 0x18170e193: and edi, eax
    rdi = t79;

    // 0x18170e195: add edi, edx
    rdi = t80;

    // 0x18170e197: or ecx, edi
    rcx = t81;

    // 0x18170e199: shl rdi, 0x2a
    rdi = t82;

    // 0x18170e1a7: and r8, rdx
    r8 = t83;

    // 0x18170e1aa: or r8, rdi
    r8 = t84;

    // 0x18170e1ad: mov rdx, r12
    rdx = v4144;

    // 0x18170e1b0: shr rdx, 0x3f
    rdx = t85;

    // 0x18170e1ba: sete cl
    rcx = t86;

    // 0x18170e1bd: and al, cl
    rax = t87;

    // 0x18170e1bf: xor al, dl
    rax = t88;

    // 0x18170e1c1: movzx eax, al
    rax = t89;

    // 0x18170e1c4: shl rax, 0x3f
    rax = t90;

    // 0x18170e1c8: btr r8, 0x3f
    r8 = t91;

    // 0x18170e1d4: sub r8, rcx
    r8 = t92;

    // 0x18170e1d7: add r8, rax
    r8 = t93;

    // 0x18170e1ef: mov rdx, r12
    rdx = v4144;

    // 0x18170e1f2: xor rdx, rax
    rdx = t94;

    // 0x18170e1f5: imul rdx, rax
    rdx = t95;

    // 0x18170e1f9: mov rcx, rdx
    rcx = v4903;

    // 0x18170e1fc: shr rcx, 0x3c
    rcx = t96;

    // 0x18170e200: mov rdi, rdx
    rdi = v4903;

    // 0x18170e203: shr rdi, 0x20
    rdi = t97;

    // 0x18170e207: shr rdi, cl
    rdi = t98;

    // 0x18170e20a: xor rdi, rdx
    rdi = t99;

    // 0x18170e20d: mov r11, rdi
    r11 = v4932;

    // 0x18170e21a: mov r8, r12
    r8 = v4144;

    // 0x18170e21d: xor r8, rdi
    r8 = t100;

    // 0x18170e220: imul r8, rdi
    r8 = t101;

    // 0x18170e224: mov rcx, r8
    rcx = v4952;

    // 0x18170e227: shr rcx, 0x3c
    rcx = t102;

    // 0x18170e22b: mov rdx, r8
    rdx = v4952;

    // 0x18170e22e: shr rdx, 0x20
    rdx = t103;

    // 0x18170e232: shr rdx, cl
    rdx = t104;

    // 0x18170e235: imul r11, rax
    r11 = t105;

    // 0x18170e239: xor rdx, r8
    rdx = t106;

    // 0x18170e23c: imul rdx, rdi
    rdx = t107;

    // 0x18170e24a: mov rdi, r12
    rdi = v4144;

    // 0x18170e24d: xor rdi, rax
    rdi = t108;

    // 0x18170e250: imul rdi, rax
    rdi = t109;

    // 0x18170e254: mov rcx, rdi
    rcx = v5007;

    // 0x18170e257: shr rcx, 0x3c
    rcx = t110;

    // 0x18170e25b: mov r8, rdi
    r8 = v5007;

    // 0x18170e25e: shr r8, 0x20
    r8 = t111;

    // 0x18170e262: shr r8, cl
    r8 = t112;

    // 0x18170e265: xor r8, rdi
    r8 = t113;

    // 0x18170e268: imul r8, rax
    r8 = t114;

    // 0x18170e26c: xor r8, rdx
    r8 = t115;

    // 0x18170e279: xor r9, r8
    r9 = t116;

    // 0x18170e286: mov rdi, r12
    rdi = v4144;

    // 0x18170e289: xor rdi, rax
    rdi = t117;

    // 0x18170e28c: imul rdi, rax
    rdi = t118;

    // 0x18170e290: mov rcx, rdi
    rcx = v5074;

    // 0x18170e293: shr rcx, 0x3c
    rcx = t119;

    // 0x18170e297: mov r8, rdi
    r8 = v5074;

    // 0x18170e29a: shr r8, 0x20
    r8 = t120;

    // 0x18170e29e: shr r8, cl
    r8 = t121;

    // 0x18170e2a1: xor r8, rdi
    r8 = t122;

    // 0x18170e2a4: imul r8, rax
    r8 = t123;

    // 0x18170e2a8: xor r8, rdx
    r8 = t124;

    // 0x18170e2b5: xor rcx, r8
    rcx = t125;

    // 0x18170e2b8: xor r11, rdx
    r11 = t126;

    // 0x18170e2c9: add rax, r11
    rax = t127;

    // 0x18170e2ce: or rcx, r9
    rcx = t128;

    // 0x18170e2d1: sete dil
    rdi = t129;

    // 0x18170e2df: mov r9, r12
    r9 = v4144;

    // 0x18170e2e2: xor r9, r8
    r9 = t130;

    // 0x18170e2e5: imul r9, r8
    r9 = t131;

    // 0x18170e2e9: mov rcx, r9
    rcx = v5185;

    // 0x18170e2ec: shr rcx, 0x3c
    rcx = t132;

    // 0x18170e2f0: mov r11, r9
    r11 = v5185;

    // 0x18170e2f3: shr r11, 0x20
    r11 = t133;

    // 0x18170e2f7: shr r11, cl
    r11 = t134;

    // 0x18170e2fa: xor r11, r9
    r11 = t135;

    // 0x18170e2fd: imul r11, r8
    r11 = t136;

    // 0x18170e301: xor r11, rdx
    r11 = t137;

    // 0x18170e316: sete cl
    rcx = t138;

    // 0x18170e319: and ecx, edi
    rcx = t139;

    // 0x18170e31b: mov r15, rcx
    r15 = v5247;

    // 0x18170e32c: mov r8, rsi
    r8 = v4636;

    // 0x18170e32f: xor r8, rdi
    r8 = v5267;

    // 0x18170e336: mov rcx, r8
    rcx = v5278;

    // 0x18170e33d: mov rdx, r8
    rdx = v5278;

    // 0x18170e354: mov r11, rsi
    r11 = v4636;

    // 0x18170e357: xor r11, r8
    r11 = v5314;

    // 0x18170e35e: mov rcx, r11
    rcx = v5325;

    // 0x18170e365: mov r9, r11
    r9 = v5325;

    // 0x18170e36c: shr r9, cl
    r9 = v5340;

    // 0x18170e387: mov r8, rsi
    r8 = v4636;

    // 0x18170e391: xor r8, rdi
    r8 = v5376;

    // 0x18170e398: mov rcx, r8
    rcx = v5398;

    // 0x18170e39f: mov r11, r8
    r11 = v5398;

    // 0x18170e3da: mov r9, rsi
    r9 = v4636;

    // 0x18170e3dd: xor r9, r8
    r9 = v5470;

    // 0x18170e3e4: mov rcx, r9
    rcx = v5481;

    // 0x18170e3eb: mov r11, r9
    r11 = v5481;

    // 0x18170e40c: imul rax, r15
    rax = t140;

    // 0x18170e430: sub rsi, rax
    rsi = t141;

    // 0x18170e437: add rsi, rax
    rsi = v5537;

    // 0x18170e453: mov r8, qword ptr [rbp - 0x28]
    r8 = v2854;

    // 0x18170e457: sub eax, r8d
    rax = t142;

    // 0x18170e45a: neg r8d
    r8 = t143;

    // 0x18170e45d: and eax, edx
    rax = t144;

    // 0x18170e45f: mov r11, rcx
    r11 = v5596;

    // 0x18170e476: seta dl
    rdx = t145;

    // 0x18170e482: setne dil
    rdi = t146;

    // 0x18170e486: mov r8, qword ptr [rbp - 0x10]
    r8 = v2899;

    // 0x18170e48a: lea r14d, [r8 + rdi]
    r14 = t147;

    // 0x18170e48e: mov r8d, edx
    r8 = t148;

    // 0x18170e491: sub r8d, r14d
    r8 = t149;

    // 0x18170e494: add r11d, r8d
    r11 = t149;

    // 0x18170e497: mov r15d, r11d
    r15 = t149;

    // 0x18170e49a: shl r11, 0x1e
    r11 = t150;

    // 0x18170e49e: or rax, r11
    rax = t151;

    // 0x18170e4a1: neg r14d
    r14 = t152;

    // 0x18170e4a4: and r15d, r10d
    r15 = t153;

    // 0x18170e4ae: seta r9b
    r9 = t154;

    // 0x18170e4b9: sete r8b
    r8 = t155;

    // 0x18170e4bd: and dl, r8b
    rdx = t156;

    // 0x18170e4c0: or dl, r9b
    rdx = t157;

    // 0x18170e4ca: setne r8b
    r8 = t158;

    // 0x18170e4ce: sete r9b
    r9 = t159;

    // 0x18170e4d2: and dil, r9b
    rdi = t160;

    // 0x18170e4d5: or dil, r8b
    rdi = t161;

    // 0x18170e4d8: add dil, byte ptr [rbp - 0x30]
    rdi = t162;

    // 0x18170e4dc: sub cl, dil
    rcx = t163;

    // 0x18170e4df: add cl, dl
    rcx = t164;

    // 0x18170e4e1: movzx ecx, cl
    rcx = t165;

    // 0x18170e4e4: shl rcx, 0x3c
    rcx = t166;

    // 0x18170e4f2: and rax, rdx
    rax = t167;

    // 0x18170e4f5: or rax, rcx
    rax = t168;

    // 0x18170e502: mov rdi, rax
    rdi = v5861;

    // 0x18170e505: xor rdi, rdx
    rdi = t169;

    // 0x18170e508: imul rdi, rdx
    rdi = t170;

    // 0x18170e50c: mov rcx, rdi
    rcx = v5879;

    // 0x18170e50f: shr rcx, 0x3c
    rcx = t171;

    // 0x18170e513: mov r14, rdi
    r14 = v5879;

    // 0x18170e516: shr r14, 0x20
    r14 = t172;

    // 0x18170e51a: shr r14, cl
    r14 = t173;

    // 0x18170e51d: xor r14, rdi
    r14 = t174;

    // 0x18170e52a: mov r8, rax
    r8 = v5861;

    // 0x18170e52d: xor r8, rdi
    r8 = t175;

    // 0x18170e530: imul r8, rdi
    r8 = t176;

    // 0x18170e534: mov rcx, r8
    rcx = v5926;

    // 0x18170e537: shr rcx, 0x3c
    rcx = t177;

    // 0x18170e53b: mov r9, r8
    r9 = v5926;

    // 0x18170e53e: shr r9, 0x20
    r9 = t178;

    // 0x18170e542: shr r9, cl
    r9 = t179;

    // 0x18170e545: imul r14, rdx
    r14 = t180;

    // 0x18170e549: xor r9, r8
    r9 = t181;

    // 0x18170e54c: imul r9, rdi
    r9 = t182;

    // 0x18170e550: xor r9, r14
    r9 = t183;

    // 0x18170e55a: mov rcx, r9
    rcx = v5970;

    // 0x18170e55d: sub rcx, rsi
    rcx = t184;

    // 0x18170e56a: add rdx, rcx
    rdx = t185;

    // 0x18170e577: mov r8, rax
    r8 = v5861;

    // 0x18170e57a: xor r8, rdi
    r8 = t186;

    // 0x18170e57d: imul r8, rdi
    r8 = t187;

    // 0x18170e581: mov rcx, r8
    rcx = v6019;

    // 0x18170e584: shr rcx, 0x3c
    rcx = t188;

    // 0x18170e588: mov r9, r8
    r9 = v6019;

    // 0x18170e58b: shr r9, 0x20
    r9 = t189;

    // 0x18170e58f: shr r9, cl
    r9 = t190;

    // 0x18170e592: xor r9, r8
    r9 = t191;

    // 0x18170e595: imul r9, rdi
    r9 = t192;

    // 0x18170e599: xor r9, r14
    r9 = t193;

    // 0x18170e5a8: xor rdi, r9
    rdi = t194;

    // 0x18170e5ab: setne cl
    rcx = t195;

    // 0x18170e5bf: mov r9, rax
    r9 = v5861;

    // 0x18170e5c2: xor r9, r8
    r9 = t196;

    // 0x18170e5c5: imul r9, r8
    r9 = t197;

    // 0x18170e5c9: mov rcx, r9
    rcx = v6106;

    // 0x18170e5cc: shr rcx, 0x3c
    rcx = t198;

    // 0x18170e5d0: mov r11, r9
    r11 = v6106;

    // 0x18170e5d3: shr r11, 0x20
    r11 = t199;

    // 0x18170e5d7: shr r11, cl
    r11 = t200;

    // 0x18170e5da: xor r11, r9
    r11 = t201;

    // 0x18170e5dd: imul r11, r8
    r11 = t202;

    // 0x18170e5e1: xor r11, r14
    r11 = t203;

    // 0x18170e5f1: xor rcx, r11
    rcx = t204;

    // 0x18170e5f4: setne r8b
    r8 = t205;

    // 0x18170e5ff: or rcx, rdi
    rcx = t206;

    // 0x18170e602: sete dil
    rdi = t207;

    // 0x18170e610: mov r9, rax
    r9 = v5861;

    // 0x18170e613: xor r9, r8
    r9 = t208;

    // 0x18170e616: imul r9, r8
    r9 = t209;

    // 0x18170e61a: mov rcx, r9
    rcx = v6202;

    // 0x18170e61d: shr rcx, 0x3c
    rcx = t210;

    // 0x18170e621: mov r11, r9
    r11 = v6202;

    // 0x18170e624: shr r11, 0x20
    r11 = t211;

    // 0x18170e628: shr r11, cl
    r11 = t212;

    // 0x18170e62b: xor r11, r9
    r11 = t213;

    // 0x18170e62e: imul r11, r8
    r11 = t214;

    // 0x18170e632: xor r11, r14
    r11 = t215;

    // 0x18170e647: setne dil
    rdi = t216;

    // 0x18170e657: sete dil
    rdi = t217;

    // 0x18170e661: mov r9, rdi
    r9 = v6292;

    // 0x18170e66e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3261;

    // 0x18170e675: xor r8, rdi
    r8 = v6301;

    // 0x18170e67c: mov rcx, r8
    rcx = v6312;

    // 0x18170e683: mov r14, r8
    r14 = v6312;

    // 0x18170e68d: mov r15, qword ptr [rbp - 0x48]
    r15 = v3062;

    // 0x18170e6a7: mov r13, r9
    r13 = v6299;

    // 0x18170e6b1: lea rcx, [rsi + rdx]
    rcx = v5586;

    // 0x18170e6bf: sub r9, rcx
    r9 = t218;

    // 0x18170e6ca: mov rdi, r14
    rdi = v6361;

    // 0x18170e6cd: sub rdi, rsi
    rdi = t219;

    // 0x18170e6d0: sub rdi, rdx
    rdi = v6425;

    // 0x18170e6d3: sub rdi, r9
    rdi = v6433;

    // 0x18170e6e0: add rbx, rdi
    rbx = t220;

    // 0x18170e6e3: neg rcx
    rcx = t221;

    // 0x18170e6ef: sub rcx, rdi
    rcx = v6459;

    // 0x18170e6fc: add r11, rcx
    r11 = t222;

    // 0x18170e709: xor r12, r8
    r12 = t223;

    // 0x18170e70c: imul r12, r8
    r12 = t224;

    // 0x18170e710: mov rcx, r12
    rcx = v6500;

    // 0x18170e713: shr rcx, 0x3c
    rcx = t225;

    // 0x18170e717: mov r14, r12
    r14 = v6500;

    // 0x18170e71a: shr r14, 0x20
    r14 = t226;

    // 0x18170e71e: shr r14, cl
    r14 = t227;

    // 0x18170e721: xor r14, r12
    r14 = t228;

    // 0x18170e724: imul r14, r8
    r14 = t229;

    // 0x18170e728: xor r14, qword ptr [rbp - 0xe0]
    r14 = t230;

    // 0x18170e72f: sub r14, rsi
    r14 = t231;

    // 0x18170e732: sub r14, rdx
    r14 = v6547;

    // 0x18170e735: sub r14, r9
    r14 = v6555;

    // 0x18170e738: sub r14, rbx
    r14 = v6563;

    // 0x18170e743: sub r14, r11
    r14 = v6571;

    // 0x18170e750: add rcx, r14
    rcx = t232;

    // 0x18170e753: add rsi, qword ptr [rbp - 0xa0]
    rsi = t233;

    // 0x18170e75a: add rsi, rdx
    rsi = v6601;

    // 0x18170e75d: add rsi, rdi
    rsi = v6609;

    // 0x18170e760: add rsi, r11
    rsi = v6617;

    // 0x18170e763: mov r8, qword ptr [rbp - 0x78]
    r8 = v4454;

    // 0x18170e775: add rsi, rdx
    rsi = t234;

    // 0x18170e778: add rsi, rcx
    rsi = v6641;

    // 0x18170e77f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2854;

    // 0x18170e783: inc ecx
    rcx = t235;

    // 0x18170e78a: and ecx, edi
    rcx = t236;

    // 0x18170e792: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2899;

    // 0x18170e796: adc esi, 0
    rsi = t237;

    // 0x18170e799: mov edx, esi
    rdx = t237;

    // 0x18170e79b: shl rsi, 0x1e
    rsi = t238;

    // 0x18170e79f: or rcx, rsi
    rcx = t239;

    // 0x18170e7a2: and edx, edi
    rdx = t240;

    // 0x18170e7aa: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3001;

    // 0x18170e7ae: adc dl, 0
    rdx = t241;

    // 0x18170e7bb: and rcx, rsi
    rcx = t242;

    // 0x18170e7be: movzx edx, dl
    rdx = t243;

    // 0x18170e7c1: shl rdx, 0x3c
    rdx = t244;

    // 0x18170e7c5: or rcx, rdx
    rcx = t245;

    // 0x18170e7d2: imul rdx, rcx
    rdx = t246;

    // 0x18170e7d6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x18170e7da: sub rdx, rsi
    rdx = t247;

    // 0x18170e7ec: imul rcx, rsi
    rcx = t248;

    // 0x18170e7f0: sub rcx, rdx
    rcx = v6798;

    // 0x18170e7f7: add rcx, rdx
    rcx = v6792;

    // 0x18170e7fa: add rsi, rcx
    rsi = v6782;

    // 0x18170e7fd: mov rdi, rsi
    rdi = v6822;

    // 0x18170e800: mov r9, rcx
    r9 = v6814;

    // 0x18170e803: or r15, r8
    r15 = v6633;

    // 0x18170e806: or r15, qword ptr [rbp - 0x40]
    r15 = v4505;

    // 0x18170e81b: mov rsi, rax
    rsi = v5861;

    // 0x18170e81e: xor rsi, rdx
    rsi = t249;

    // 0x18170e821: imul rsi, rdx
    rsi = t250;

    // 0x18170e825: mov rcx, rsi
    rcx = v6878;

    // 0x18170e828: shr rcx, 0x3c
    rcx = t251;

    // 0x18170e82c: mov rbx, rsi
    rbx = v6878;

    // 0x18170e82f: shr rbx, 0x20
    rbx = t252;

    // 0x18170e833: shr rbx, cl
    rbx = t253;

    // 0x18170e83a: add r9, rdi
    r9 = v6830;

    // 0x18170e841: xor rbx, rsi
    rbx = t254;

    // 0x18170e844: imul rbx, rdx
    rbx = t255;

    // 0x18170e852: xor rax, rdx
    rax = t256;

    // 0x18170e855: imul rax, rdx
    rax = t257;

    // 0x18170e859: mov rcx, rax
    rcx = v6950;

    // 0x18170e85c: shr rcx, 0x3c
    rcx = t258;

    // 0x18170e860: mov rsi, rax
    rsi = v6950;

    // 0x18170e863: shr rsi, 0x20
    rsi = t259;

    // 0x18170e867: shr rsi, cl
    rsi = t260;

    // 0x18170e86a: xor rsi, rax
    rsi = t261;

    // 0x18170e86d: imul rsi, rdx
    rsi = t262;

    // 0x18170e871: mov rdi, rsi
    rdi = v6986;

    // 0x18170e874: xor rdi, rbx
    rdi = t263;

    // 0x18170e877: xor ebx, esi
    rbx = t264;

    // 0x18170e883: xor rax, rdi
    rax = t265;

    // 0x18170e890: add rcx, rax
    rcx = t266;

    // 0x18170e893: xor ebx, 0xc6871d82
    rbx = t267;

    // 0x18170e89e: and edx, ecx
    rdx = t268;

    // 0x18170e8a0: mov r8d, ecx
    r8 = t269;

    // 0x18170e8a8: and r8d, eax
    r8 = t270;

    // 0x18170e8ab: mov r10d, r8d
    r10 = t270;

    // 0x18170e8b5: shr edx, 0xf
    rdx = t271;

    // 0x18170e8b8: mov r13d, edx
    r13 = t271;

    // 0x18170e8bb: mov r11d, edx
    r11 = t271;

    // 0x18170e8cb: mov edx, r8d
    rdx = t270;

    // 0x18170e8ec: lea eax, [rbx + r9]
    rax = t267;

    // 0x18170e8f0: add eax, 0x26965bc6
    rax = t272;

    // 0x18170e8fe: and eax, r12d
    rax = t273;

    // 0x18170e901: mov r12d, eax
    r12 = t273;

    // 0x18170e90b: shr rcx, 0x1e
    rcx = t274;

    // 0x18170e92b: mov r13d, edi
    r13 = t275;

    // 0x18170e92e: mov r11d, edi
    r11 = t276;

    // 0x18170e931: xor r11b, 0xef
    r11 = t277;

    // 0x18170e935: add r11b, 0x33
    r11 = t278;

    // 0x18170e939: xor r13b, 0x1a
    r13 = t279;

    // 0x18170e93d: add r13b, 0xec
    r13 = t280;

    // 0x18170e941: mov ecx, r13d
    rcx = t281;

    // 0x18170e944: and cl, 7
    rcx = t282;

    // 0x18170e947: add ebx, 0x26965bc6
    rbx = t283;

    // 0x18170e94d: shr ebx, 0x11
    rbx = t284;

    // 0x18170e975: adc r14w, bx
    r14 = t285;

    // 0x18170e980: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4877;

    // 0x18170e98f: add r14d, eax
    r14 = t286;

    // 0x18170e998: and r9d, r14d
    r9 = t287;

    // 0x18170e99b: mov edx, r9d
    rdx = t287;

    // 0x18170e99e: shr edx, 0xb
    rdx = t288;

    // 0x18170e9a1: add dl, r13b
    rdx = t289;

    // 0x18170e9a4: mov esi, edx
    rsi = t290;

    // 0x18170e9a6: lea eax, [rdx + r11]
    rax = t291;

    // 0x18170e9aa: or dl, r11b
    rdx = t292;

    // 0x18170e9ad: mov r10d, eax
    r10 = t291;

    // 0x18170e9b0: sub al, dl
    rax = t293;

    // 0x18170e9b2: and sil, 7
    rsi = t294;

    // 0x18170e9b6: and r10b, 7
    r10 = t295;

    // 0x18170e9ba: mov ebx, r11d
    rbx = t296;

    // 0x18170e9bd: shr bl, 3
    rbx = t297;

    // 0x18170e9c0: mov r12d, r13d
    r12 = t298;

    // 0x18170e9c3: shr r12b, 3
    r12 = t299;

    // 0x18170e9c7: mov edx, r12d
    rdx = t300;

    // 0x18170e9ca: and dl, 7
    rdx = t301;

    // 0x18170e9d0: shr r9d, 0xe
    r9 = t302;

    // 0x18170e9d7: seta cl
    rcx = t303;

    // 0x18170e9e0: seta sil
    rsi = t304;

    // 0x18170e9e8: add r9b, cl
    r9 = t305;

    // 0x18170e9eb: add r12b, r9b
    r12 = t306;

    // 0x18170e9ee: mov edx, r12d
    rdx = t307;

    // 0x18170e9f1: lea r15d, [rbx + rsi]
    r15 = t308;

    // 0x18170e9f5: lea ecx, [r12 + r15]
    rcx = t309;

    // 0x18170e9f9: or r12b, bl
    r12 = t310;

    // 0x18170e9fc: mov ebx, ecx
    rbx = t309;

    // 0x18170e9fe: and bl, 7
    rbx = t311;

    // 0x18170ea01: and dl, 7
    rdx = t312;

    // 0x18170ea04: and al, 7
    rax = t313;

    // 0x18170ea09: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4210;

    // 0x18170ea10: mov r8, qword ptr [rbp - 0x18]
    r8 = v6649;

    // 0x18170ea17: seta r10b
    r10 = t314;

    // 0x18170ea1b: mov r8, qword ptr [rbp - 0x100]
    r8 = v4580;

    // 0x18170ea26: add r12b, r10b
    r12 = t315;

    // 0x18170ea29: sub cl, r12b
    rcx = t316;

    // 0x18170ea2c: mov edi, ecx
    rdi = t317;

    // 0x18170ea2e: shl cl, 3
    rcx = t318;

    // 0x18170ea31: or cl, al
    rcx = t319;

    // 0x18170ea33: and dil, 7
    rdi = t320;

    // 0x18170ea37: shr r13b, 6
    r13 = t321;

    // 0x18170ea3b: shr r11b, 6
    r11 = t322;

    // 0x18170ea41: seta r8b
    r8 = t323;

    // 0x18170ea45: mov rax, qword ptr [rbp - 0x30]
    rax = v6911;

    // 0x18170ea54: sete al
    rax = t324;

    // 0x18170ea57: and al, byte ptr [rbp - 0x68]
    rax = t325;

    // 0x18170ea5a: or al, r8b
    rax = t326;

    // 0x18170ea60: seta r8b
    r8 = t327;

    // 0x18170ea67: sete dl
    rdx = t328;

    // 0x18170ea6a: and dl, byte ptr [rbp - 0x70]
    rdx = t329;

    // 0x18170ea6d: or dl, r8b
    rdx = t330;

    // 0x18170ea70: add dl, r13b
    rdx = t331;

    // 0x18170ea73: mov r9d, edx
    r9 = t332;

    // 0x18170ea76: or r9b, r11b
    r9 = t333;

    // 0x18170ea7c: seta r13b
    r13 = t334;

    // 0x18170ea84: sete r8b
    r8 = t335;

    // 0x18170ea88: add dl, r11b
    rdx = t336;

    // 0x18170ea8b: shl r14d, 0x11
    r14 = t337;

    // 0x18170ea8f: add r14d, dword ptr [rbp - 0x28]
    r14 = t338;

    // 0x18170ea93: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6273;

    // 0x18170ea9a: or rsi, qword ptr [rbp - 0xd0]
    rsi = t339;

    // 0x18170eaa1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6841;

    // 0x18170eaa5: or rdi, qword ptr [rbp - 0x128]
    rdi = v3197;

    // 0x18170eaac: and r8b, r10b
    r8 = t340;

    // 0x18170eaaf: or r8b, r13b
    r8 = t341;

    // 0x18170eab2: add r8b, r9b
    r8 = t342;

    // 0x18170eab5: add dl, al
    rdx = t343;

    // 0x18170eab7: sub dl, r8b
    rdx = t344;

    // 0x18170eaba: shl dl, 6
    rdx = t345;

    // 0x18170eabd: and cl, 0x3f
    rcx = t346;

    // 0x18170eacc: imul rdx, r14
    rdx = t347;

    // 0x18170ead0: mov r9d, r14d
    r9 = t338;

    // 0x18170ead3: shr r9d, cl
    r9 = t348;

    // 0x18170ead6: or rdi, qword ptr [rbp - 0xd8]
    rdi = t349;

    // 0x18170eadd: or rdi, rsi
    rdi = t350;

    // 0x18170eaee: imul rax, r9
    rax = t351;

    // 0x18170eafc: imul rcx, r9
    rcx = t352;

    // 0x18170eb00: add rcx, qword ptr [rbp - 0xe8]
    rcx = v7968;

    // 0x18170eb07: imul rcx, rdi
    rcx = t353;

    // 0x18170eb0b: add rcx, rax
    rcx = t354;

    // 0x18170eb0e: mov r12, qword ptr [rbp - 0x90]
    r12 = v4210;

    // 0x18170eb1d: mov rax, qword ptr [rbp - 0x108]
    rax = v4595;

    // 0x18170eb3e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3261;

    // 0x18170eb45: sub rcx, r11
    rcx = v8020;

    // 0x18170eb48: mov r15, qword ptr [rbp - 0x20]
    r15 = v5554;

    // 0x18170eb50: add r11, rcx
    r11 = v8036;

    // 0x18170eb53: sub rdx, r11
    rdx = v7921;

    // 0x18170eb56: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6299;

    // 0x18170eb61: mov rax, qword ptr [rbp - 0x80]
    rax = v4126;

    // 0x18170eb65: or rax, qword ptr [rbp - 0x48]
    rax = v6343;

    // 0x18170eb69: add rcx, rdx
    rcx = v8058;

    // 0x18170eb77: add r10, rcx
    r10 = v8087;

    // 0x18170eb7a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7390;

    // 0x18170eb8a: mov rax, rsi
    rax = v8101;

    // 0x18170eb9b: mov r8, rax
    r8 = v8139;

    // 0x18170eba2: or r14, r8
    r14 = v8107;

    // 0x18170eba5: mov r8, rsi
    r8 = v8101;

    // 0x18170ebd4: or r14, r9
    r14 = v8205;

    // 0x18170ebed: mov rdi, r14
    rdi = v8233;

    // 0x18170ebf0: btr rdi, 0x3f
    rdi = v8272;

    // 0x18170ebf5: or rdi, rax
    rdi = v8275;

    // 0x18170ec06: sub rax, r11
    rax = v8286;

    // 0x18170ec09: sub rdi, r11
    rdi = v8277;

    // 0x18170ec0c: sub rax, rdx
    rax = v8290;

    // 0x18170ec0f: sub rdi, rdx
    rdi = v8298;

    // 0x18170ec12: sub rax, rcx
    rax = v8306;

    // 0x18170ec15: sub rdi, rcx
    rdi = v8314;

    // 0x18170ec18: mov r8, qword ptr [rbp - 0x98]
    r8 = v4492;

    // 0x18170ec23: add r10, rax
    r10 = v8340;

    // 0x18170ec26: sub rdi, rax
    rdi = v8330;

    // 0x18170ec2e: add rdi, r10
    rdi = v8344;

    // 0x18170ec43: imul rax, qword ptr [rbp - 0x10]
    rax = t355;

    // 0x18170ec52: add rcx, rax
    rcx = t356;

    // 0x18170ec65: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4610;

    // 0x18170ec6c: mov rax, r9
    rax = v8414;

    // 0x18170ec6f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4651;

    // 0x18170ec76: sub rax, rdx
    rax = v8416;

    // 0x18170ec86: add rcx, qword ptr [rbp - 0x60]
    rcx = t357;

    // 0x18170ec8a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5247;

    // 0x18170ec8e: imul rcx, rbx
    rcx = t358;

    // 0x18170ec92: add rdx, rcx
    rdx = v8448;

    // 0x18170ec95: sub rax, rcx
    rax = t359;

    // 0x18170eca2: add rcx, rax
    rcx = t360;

    // 0x18170eca9: add rcx, rdx
    rcx = v8452;

    // 0x18170ecb6: sub rax, rcx
    rax = t361;

    // 0x18170ecbd: add rax, rcx
    rax = v8482;

    // 0x18170ecca: sub rcx, rax
    rcx = t362;

    // 0x18170eccd: mov r14, qword ptr [rbp - 0x48]
    r14 = v6343;

    // 0x18170ecd5: add rcx, rax
    rcx = v8504;

    // 0x18170ece2: sub rax, rcx
    rax = t363;

    // 0x18170ece5: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4126;

    // 0x18170eced: add rax, rcx
    rax = v8528;

    // 0x18170ecfa: sub rcx, rax
    rcx = t364;

    // 0x18170ed01: add rcx, rax
    rcx = v8552;

    // 0x18170ed32: add rdx, rcx
    rdx = v8605;

    // 0x18170ed39: add rax, rdx
    rax = v8615;

    // 0x18170ed3c: sub rcx, rdx
    rcx = v8601;

    // 0x18170ed49: add rdx, rcx
    rdx = v8635;

    // 0x18170ed50: add rax, rdx
    rax = v8645;

    // 0x18170ed53: sub rcx, rdx
    rcx = v8627;

    // 0x18170ed60: add rdx, rcx
    rdx = v8665;

    // 0x18170ed67: add rdx, rax
    rdx = v8649;

    // 0x18170ed72: mov r10, qword ptr [rbp - 0x118]
    r10 = v4623;

    // 0x18170ed79: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5970;

    // 0x18170ed80: sub rcx, r10
    rcx = t365;

    // 0x18170ed8d: add rax, rcx
    rax = t366;

    // 0x18170ed94: lea rsi, [r10 + rax]
    rsi = v8698;

    // 0x18170ed9b: mov rdx, rsi
    rdx = v8726;

    // 0x18170edc0: sub rsi, rcx
    rsi = v8726;

    // 0x18170edca: sub rsi, rdx
    rsi = v8768;

    // 0x18170edeb: add rax, r9
    rax = v8414;

    // 0x18170edf1: add rax, rcx
    rax = v8828;

    // 0x18170edf4: add rax, rdx
    rax = v8836;

    // 0x18170ee04: add rcx, rdi
    rcx = v8854;

    // 0x18170ee21: imul rax, rbx
    rax = t367;

    // 0x18170ee2f: imul rdx, rbx
    rdx = t368;

    // 0x18170ee3d: add rcx, rdx
    rcx = t369;

    // 0x18170ee40: add rcx, 0x610c4
    rcx = t370;

    // 0x18170ee4b: sub rdx, rcx
    rdx = v8900;

    // 0x18170ee58: add rsi, rdx
    rsi = t371;

    // 0x18170ee5b: imul rsi, r13
    rsi = 0x0;

    // 0x18170ee5f: sub rdx, rsi
    rdx = v8926;

    // 0x18170ee6c: add rdi, rdx
    rdi = t372;

    // 0x18170ee6f: imul rdi, r14
    rdi = 0x0;

    // 0x18170ee73: sub rdx, rdi
    rdx = v8948;

    // 0x18170ee80: add r8, rdx
    r8 = t373;

    // 0x18170ee83: imul r8, qword ptr [rbp - 0x40]
    r8 = 0x0;

    // 0x18170ee88: sub rdx, r8
    rdx = v8970;

    // 0x18170ee95: add r9, rdx
    r9 = t374;

    // 0x18170ee98: imul r9, qword ptr [rbp - 0x78]
    r9 = 0x0;

    // 0x18170ee9d: add rax, r10
    rax = t375;

    // 0x18170eea0: add rax, rcx
    rax = v9014;

    // 0x18170eea3: add rax, rsi
    rax = v9022;

    // 0x18170eea6: add rax, rdi
    rax = v9030;

    // 0x18170eea9: add rax, r8
    rax = v9038;

    // 0x18170eeac: add rax, r9
    rax = v9046;

    // 0x18170eeb9: add rcx, rax
    rcx = t376;

    // 0x18170eebc: add rcx, qword ptr [rbp - 0x18]
    rcx = t377;

    // 0x18170eec7: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803a8a1e: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v8862;

    // 0x1803a8a26: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t378;

    // 0x1803a9ab8: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1803a9abd;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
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
    *(uint8_t*)0x7fff001fee7f = t386;
    *(uint8_t*)0x7fff001fee7e = t387;
    *(uint8_t*)0x7fff001fee7d = t388;
    *(uint8_t*)0x7fff001fee7c = t389;
    *(uint8_t*)0x7fff001fee7b = t390;
    *(uint8_t*)0x7fff001fee7a = t391;
    *(uint8_t*)0x7fff001fee79 = t392;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001feebf = t400;
    *(uint8_t*)0x7fff001feebe = t401;
    *(uint8_t*)0x7fff001feebd = t402;
    *(uint8_t*)0x7fff001feebc = t403;
    *(uint8_t*)0x7fff001feebb = t404;
    *(uint8_t*)0x7fff001feeba = t405;
    *(uint8_t*)0x7fff001feeb9 = t406;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t407;
    *(uint8_t*)0x7fff001feec6 = t408;
    *(uint8_t*)0x7fff001feec5 = t409;
    *(uint8_t*)0x7fff001feec4 = t410;
    *(uint8_t*)0x7fff001feec3 = t411;
    *(uint8_t*)0x7fff001feec2 = t412;
    *(uint8_t*)0x7fff001feec1 = t413;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t414;
    *(uint8_t*)0x7fff001feee6 = t415;
    *(uint8_t*)0x7fff001feee5 = t416;
    *(uint8_t*)0x7fff001feee4 = t417;
    *(uint8_t*)0x7fff001feee3 = t418;
    *(uint8_t*)0x7fff001feee2 = t419;
    *(uint8_t*)0x7fff001feee1 = t420;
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
    *(uint8_t*)0x7fff001feeff = t421;
    *(uint8_t*)0x7fff001feefe = t422;
    *(uint8_t*)0x7fff001feefd = t423;
    *(uint8_t*)0x7fff001feefc = t424;
    *(uint8_t*)0x7fff001feefb = t425;
    *(uint8_t*)0x7fff001feefa = t426;
    *(uint8_t*)0x7fff001feef9 = t427;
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
    *(uint8_t*)0x7fff001fef0f = t428;
    *(uint8_t*)0x7fff001fef0e = t429;
    *(uint8_t*)0x7fff001fef0d = t430;
    *(uint8_t*)0x7fff001fef0c = t431;
    *(uint8_t*)0x7fff001fef0b = t432;
    *(uint8_t*)0x7fff001fef0a = t433;
    *(uint8_t*)0x7fff001fef09 = t434;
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
    *(uint8_t*)0x7fff001fef37 = t435;
    *(uint8_t*)0x7fff001fef36 = t436;
    *(uint8_t*)0x7fff001fef35 = t437;
    *(uint8_t*)0x7fff001fef34 = t438;
    *(uint8_t*)0x7fff001fef33 = t439;
    *(uint8_t*)0x7fff001fef32 = t440;
    *(uint8_t*)0x7fff001fef31 = t441;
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
    *(uint8_t*)0x7fff001fef67 = t442;
    *(uint8_t*)0x7fff001fef66 = t443;
    *(uint8_t*)0x7fff001fef65 = t444;
    *(uint8_t*)0x7fff001fef64 = t445;
    *(uint8_t*)0x7fff001fef63 = t446;
    *(uint8_t*)0x7fff001fef62 = t447;
    *(uint8_t*)0x7fff001fef61 = t448;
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
    *(uint8_t*)0x7fff001fef7f = t449;
    *(uint8_t*)0x7fff001fef7e = t450;
    *(uint8_t*)0x7fff001fef7d = t451;
    *(uint8_t*)0x7fff001fef7c = t452;
    *(uint8_t*)0x7fff001fef7b = t453;
    *(uint8_t*)0x7fff001fef7a = t454;
    *(uint8_t*)0x7fff001fef79 = t455;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t456;
    *(uint8_t*)0x7fff001fefbe = t457;
    *(uint8_t*)0x7fff001fefbd = t458;
    *(uint8_t*)0x7fff001fefbc = t459;
    *(uint8_t*)0x7fff001fefbb = t460;
    *(uint8_t*)0x7fff001fefba = t461;
    *(uint8_t*)0x7fff001fefb9 = t462;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a9ac7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180aa22c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180aa22d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18170db89: push rbp
    *(uint8_t*)0x7fff001fee37 = t456;
    *(uint8_t*)0x7fff001fee36 = t457;
    *(uint8_t*)0x7fff001fee35 = t458;
    *(uint8_t*)0x7fff001fee34 = t459;
    *(uint8_t*)0x7fff001fee33 = t460;
    *(uint8_t*)0x7fff001fee32 = t461;
    *(uint8_t*)0x7fff001fee31 = t462;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18170db9c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t463;
    *(uint8_t*)0x7fff001fedc6 = t464;
    *(uint8_t*)0x7fff001fedc5 = t465;
    *(uint8_t*)0x7fff001fedc4 = t466;
    *(uint8_t*)0x7fff001fedc3 = t467;
    *(uint8_t*)0x7fff001fedc2 = t468;
    *(uint8_t*)0x7fff001fedc1 = t469;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x18170dbad: mov edi, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x18170dbaf: and edi, edx
    *(bytes<0>*)<sym> = t471;

    // 0x18170dbc2: mov eax, esi
    *(bytes<0>*)<sym> = t472;

    // 0x18170dbc4: and eax, edx
    *(bytes<0>*)<sym> = t473;

    // 0x18170dbc6: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = t474;
    *(uint8_t*)0x7fff001fedaa = t475;
    *(uint8_t*)0x7fff001feda9 = t476;
    *(uint8_t*)0x7fff001feda8 = t477;
    *(uint32_t*)0x7fff001feda8 = v2836;

    // 0x18170dbcc: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t478;

    // 0x18170dbd2: and eax, edx
    *(bytes<0>*)<sym> = t479;

    // 0x18170dbdb: mov esi, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x18170dbde: and esi, edx
    *(bytes<0>*)<sym> = t481;

    // 0x18170dbe6: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t482;
    *(uint8_t*)0x7fff001fee0e = t483;
    *(uint8_t*)0x7fff001fee0d = t484;
    *(uint8_t*)0x7fff001fee0c = t485;
    *(uint8_t*)0x7fff001fee0b = t486;
    *(uint8_t*)0x7fff001fee0a = t487;
    *(uint8_t*)0x7fff001fee09 = t488;
    *(uint64_t*)0x7fff001fee08 = v2854;

    // 0x18170dbee: mov ebx, r9d
    *(bytes<0>*)<sym> = t489;

    // 0x18170dbf4: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
    *(uint64_t*)0x7fff001fee20 = v2899;

    // 0x18170dbf8: and ebx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x18170dbfa: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = t498;
    *(uint8_t*)0x7fff001fedae = t499;
    *(uint8_t*)0x7fff001fedad = t500;
    *(uint8_t*)0x7fff001fedac = t501;
    *(uint32_t*)0x7fff001fedac = v2922;

    // 0x18170dc08: cmp edi, eax
    *(bytes<0>*)<sym> = t502;

    // 0x18170dc0d: lea edi, [rdx + r10]
    *(bytes<0>*)<sym> = t503;

    // 0x18170dc11: add r8d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x18170dc1e: and ebx, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x18170dc2c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t506;
    *(uint8_t*)0x7fff001fee06 = t507;
    *(uint8_t*)0x7fff001fee05 = t508;
    *(uint8_t*)0x7fff001fee04 = t509;
    *(uint8_t*)0x7fff001fee03 = t510;
    *(uint8_t*)0x7fff001fee02 = t511;
    *(uint8_t*)0x7fff001fee01 = t512;
    *(uint64_t*)0x7fff001fee00 = v3001;

    // 0x18170dc33: cmp esi, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x18170dc38: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t514;

    // 0x18170dc54: movzx ecx, dl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x18170dc6b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t517;
    *(uint8_t*)0x7fff001fee16 = t518;
    *(uint8_t*)0x7fff001fee15 = t519;
    *(uint8_t*)0x7fff001fee14 = t520;
    *(uint8_t*)0x7fff001fee13 = t521;
    *(uint8_t*)0x7fff001fee12 = t522;
    *(uint8_t*)0x7fff001fee11 = t523;
    *(uint64_t*)0x7fff001fee10 = v3092;

    // 0x18170dc7b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe232e5233b082189;

    // 0x18170dc81: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3127;

    // 0x18170dc91: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe232e5233b08218a;

    // 0x18170dca3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff4ee0b6eccaee86;

    // 0x18170dca9: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18170dcb6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xff4ee0b6eccaee85;

    // 0x18170dcc1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3197;

    // 0x18170dccd: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18170dce1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t524;
    *(uint8_t*)0x7fff001fedd6 = t525;
    *(uint8_t*)0x7fff001fedd5 = t526;
    *(uint8_t*)0x7fff001fedd4 = t527;
    *(uint8_t*)0x7fff001fedd3 = t528;
    *(uint8_t*)0x7fff001fedd2 = t529;
    *(uint8_t*)0x7fff001fedd1 = t530;
    *(uint64_t*)0x7fff001fedd0 = v3238;

    // 0x18170dd0f: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18170dd26: mov dword ptr [rbp - 0x68], r8d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18170dd4f: mov dword ptr [rbp - 4], r11d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x18170dd93: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18170dd9f: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18170ddb2: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18170dddf: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfb;

    // 0x18170ddea: cmp r9b, 5
    *(bytes<0>*)<sym> = 0xfe;

    // 0x18170ddf1: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18170de14: test r8b, r8b
    *(bytes<0>*)<sym> = 0x3;

    // 0x18170de1e: cmp r11b, 3
    *(bytes<0>*)<sym> = 0x3;

    // 0x18170de29: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18170de33: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18170de40: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xe2;
    *(uint8_t*)0x7fff001fed12 = 0xfe;
    *(uint8_t*)0x7fff001fed11 = 0x3c;
    *(uint64_t*)0x7fff001fed10 = v3751;

    // 0x18170de5c: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0x1c5f;

    // 0x18170de6c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x90ac00a245e9f2ec;

    // 0x18170dedb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3261;

    // 0x18170df61: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbfde6046baa3122c;

    // 0x18170df72: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4126;

    // 0x18170e017: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t531;
    *(uint8_t*)0x7fff001fed56 = t532;
    *(uint8_t*)0x7fff001fed55 = t533;
    *(uint8_t*)0x7fff001fed54 = t534;
    *(uint8_t*)0x7fff001fed53 = t535;
    *(uint8_t*)0x7fff001fed52 = t536;
    *(uint8_t*)0x7fff001fed51 = t537;
    *(uint64_t*)0x7fff001fed50 = v4246;

    // 0x18170e02b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3062;

    // 0x18170e078: cmp r13, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x18170e08c: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4454;

    // 0x18170e0a2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4492;

    // 0x18170e0ac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4505;

    // 0x18170e0ec: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v4210;

    // 0x18170e0f8: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t539;
    *(uint8_t*)0x7fff001fed36 = t540;
    *(uint8_t*)0x7fff001fed35 = t541;
    *(uint8_t*)0x7fff001fed34 = t542;
    *(uint8_t*)0x7fff001fed33 = t543;
    *(uint8_t*)0x7fff001fed32 = t544;
    *(uint8_t*)0x7fff001fed31 = t545;
    *(uint64_t*)0x7fff001fed30 = v4580;

    // 0x18170e107: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t546;
    *(uint8_t*)0x7fff001fed2e = t547;
    *(uint8_t*)0x7fff001fed2d = t548;
    *(uint8_t*)0x7fff001fed2c = t549;
    *(uint8_t*)0x7fff001fed2b = t550;
    *(uint8_t*)0x7fff001fed2a = t551;
    *(uint8_t*)0x7fff001fed29 = t552;
    *(uint64_t*)0x7fff001fed28 = v4595;

    // 0x18170e111: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xcf;
    *(uint8_t*)0x7fff001fed96 = 0xf7;
    *(uint8_t*)0x7fff001fed95 = 0xcd;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0xbd;
    *(uint8_t*)0x7fff001fed92 = 0xbc;
    *(uint8_t*)0x7fff001fed91 = 0x5f;
    *(uint64_t*)0x7fff001fed90 = v4610;

    // 0x18170e11c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v4623;

    // 0x18170e131: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4638;

    // 0x18170e13f: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4651;

    // 0x18170e151: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x7fff001fed80 = 0x5f;

    // 0x18170e159: lea r8d, [r12 + rdx]
    *(bytes<0>*)<sym> = t553;

    // 0x18170e162: and r8d, eax
    *(bytes<0>*)<sym> = t554;

    // 0x18170e16e: cmp r8d, edx
    *(bytes<0>*)<sym> = t555;

    // 0x18170e174: add ecx, eax
    *(bytes<0>*)<sym> = t556;

    // 0x18170e189: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t557;

    // 0x18170e193: and edi, eax
    *(bytes<0>*)<sym> = t558;

    // 0x18170e195: add edi, edx
    *(bytes<0>*)<sym> = t559;

    // 0x18170e197: or ecx, edi
    *(bytes<0>*)<sym> = t560;

    // 0x18170e1b4: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t561;

    // 0x18170e1c1: movzx eax, al
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x18170e1de: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4877;

    // 0x18170e2bb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t564;
    *(uint8_t*)0x7fff001fedd6 = t565;
    *(uint8_t*)0x7fff001fedd5 = t566;
    *(uint8_t*)0x7fff001fedd4 = t567;
    *(uint8_t*)0x7fff001fedd3 = t568;
    *(uint8_t*)0x7fff001fedd2 = t569;
    *(uint8_t*)0x7fff001fedd1 = t570;
    *(uint64_t*)0x7fff001fedd0 = v5130;

    // 0x18170e30e: cmp r11, rcx
    *(bytes<0>*)<sym> = t571;

    // 0x18170e319: and ecx, edi
    *(bytes<0>*)<sym> = t572;

    // 0x18170e31e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t573;
    *(uint8_t*)0x7fff001fedde = t574;
    *(uint8_t*)0x7fff001feddd = t575;
    *(uint8_t*)0x7fff001feddc = t576;
    *(uint8_t*)0x7fff001feddb = t577;
    *(uint8_t*)0x7fff001fedda = t578;
    *(uint8_t*)0x7fff001fedd9 = t579;
    *(uint64_t*)0x7fff001fedd8 = v5247;

    // 0x18170e38a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4636;

    // 0x18170e422: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5554;

    // 0x18170e457: sub eax, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x18170e45a: neg r8d
    *(bytes<0>*)<sym> = t580;

    // 0x18170e45d: and eax, edx
    *(bytes<0>*)<sym> = t581;

    // 0x18170e474: cmp edi, eax
    *(bytes<0>*)<sym> = t582;

    // 0x18170e47b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t583;

    // 0x18170e48a: lea r14d, [r8 + rdi]
    *(bytes<0>*)<sym> = t584;

    // 0x18170e48e: mov r8d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x18170e491: sub r8d, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x18170e4a1: neg r14d
    *(bytes<0>*)<sym> = t587;

    // 0x18170e4a4: and r15d, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x18170e4ab: cmp r9d, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x18170e4b2: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t588;

    // 0x18170e4c3: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t590;

    // 0x18170e4e1: movzx ecx, cl
    *(bytes<0>*)<sym> = t591;
    *(bytes<0>*)<sym> = t592;

    // 0x18170e553: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t593;
    *(uint8_t*)0x7fff001fed46 = t594;
    *(uint8_t*)0x7fff001fed45 = t595;
    *(uint8_t*)0x7fff001fed44 = t596;
    *(uint8_t*)0x7fff001fed43 = t597;
    *(uint8_t*)0x7fff001fed42 = t598;
    *(uint8_t*)0x7fff001fed41 = t599;
    *(uint64_t*)0x7fff001fed40 = v5970;

    // 0x18170e5ae: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6082;

    // 0x18170e5f8: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6169;

    // 0x18170e644: cmp r11, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x18170e64b: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6273;

    // 0x18170e69f: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x83;
    *(uint8_t*)0x7fff001fede6 = 0xf4;
    *(uint8_t*)0x7fff001fede5 = 0x98;
    *(uint8_t*)0x7fff001fede4 = 0x95;
    *(uint8_t*)0x7fff001fede3 = 0xd9;
    *(uint8_t*)0x7fff001fede2 = 0xf3;
    *(uint8_t*)0x7fff001fede1 = 0xed;
    *(uint64_t*)0x7fff001fede0 = v6361;

    // 0x18170e6aa: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6299;

    // 0x18170e6c6: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6343;

    // 0x18170e77b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t601;
    *(uint8_t*)0x7fff001fee1e = t602;
    *(uint8_t*)0x7fff001fee1d = t603;
    *(uint8_t*)0x7fff001fee1c = t604;
    *(uint8_t*)0x7fff001fee1b = t605;
    *(uint8_t*)0x7fff001fee1a = t606;
    *(uint8_t*)0x7fff001fee19 = t607;
    *(uint64_t*)0x7fff001fee18 = v6649;

    // 0x18170e783: inc ecx
    *(bytes<0>*)<sym> = t608;

    // 0x18170e78a: and ecx, edi
    *(bytes<0>*)<sym> = t609;

    // 0x18170e78c: cmp ecx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t610;

    // 0x18170e796: adc esi, 0
    *(bytes<0>*)<sym> = t611;

    // 0x18170e7a2: and edx, edi
    *(bytes<0>*)<sym> = t612;

    // 0x18170e7a4: cmp edx, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t613;

    // 0x18170e7be: movzx edx, dl
    *(bytes<0>*)<sym> = t614;
    *(bytes<0>*)<sym> = t615;

    // 0x18170e80a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6841;

    // 0x18170e83d: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t616;
    *(uint8_t*)0x7fff001fee06 = t617;
    *(uint8_t*)0x7fff001fee05 = t618;
    *(uint8_t*)0x7fff001fee04 = t619;
    *(uint8_t*)0x7fff001fee03 = t620;
    *(uint8_t*)0x7fff001fee02 = t621;
    *(uint8_t*)0x7fff001fee01 = t622;
    *(uint64_t*)0x7fff001fee00 = v6911;

    // 0x18170e877: xor ebx, esi
    *(bytes<0>*)<sym> = t623;

    // 0x18170e893: xor ebx, 0xc6871d82
    *(bytes<0>*)<sym> = t624;

    // 0x18170e89e: and edx, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x18170e8a0: mov r8d, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x18170e8a8: and r8d, eax
    *(bytes<0>*)<sym> = t627;

    // 0x18170e8b5: shr edx, 0xf
    *(bytes<0>*)<sym> = t628;

    // 0x18170e8f0: add eax, 0x26965bc6
    *(bytes<0>*)<sym> = t629;

    // 0x18170e8fe: and eax, r12d
    *(bytes<0>*)<sym> = t630;

    // 0x18170e904: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t631;
    *(uint8_t*)0x7fff001fee0a = t632;
    *(uint8_t*)0x7fff001fee09 = t633;
    *(uint32_t*)0x7fff001fee08 = v7159;

    // 0x18170e92b: mov r13d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x18170e92e: mov r11d, edi
    *(bytes<0>*)<sym> = t634;

    // 0x18170e941: mov ecx, r13d
    *(bytes<0>*)<sym> = t635;

    // 0x18170e947: add ebx, 0x26965bc6
    *(bytes<0>*)<sym> = t629;

    // 0x18170e94d: shr ebx, 0x11
    *(bytes<0>*)<sym> = t636;

    // 0x18170e95a: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18170e966: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18170e972: cmp r12d, r9d
    *(bytes<0>*)<sym> = v7159;

    // 0x18170e98b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7390;

    // 0x18170e98f: add r14d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x18170e998: and r9d, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x18170e99e: shr edx, 0xb
    *(bytes<0>*)<sym> = t639;

    // 0x18170e9a4: mov esi, edx
    *(bytes<0>*)<sym> = t640;

    // 0x18170e9a6: lea eax, [rdx + r11]
    *(bytes<0>*)<sym> = t641;

    // 0x18170e9ba: mov ebx, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x18170e9c0: mov r12d, r13d
    *(bytes<0>*)<sym> = t635;

    // 0x18170e9c7: mov edx, r12d
    *(bytes<0>*)<sym> = t643;

    // 0x18170e9cd: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = t644;
    *(uint8_t*)0x7fff001fee2c = t644;

    // 0x18170e9d0: shr r9d, 0xe
    *(bytes<0>*)<sym> = t645;

    // 0x18170e9d4: cmp cl, sil
    *(bytes<0>*)<sym> = t646;

    // 0x18170e9dd: cmp sil, r10b
    *(bytes<0>*)<sym> = t647;

    // 0x18170e9e4: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t648;
    *(uint8_t*)0x7fff001fedce = t649;
    *(uint8_t*)0x7fff001fedcd = t650;
    *(uint8_t*)0x7fff001fedcc = t651;
    *(uint8_t*)0x7fff001fedcb = t652;
    *(uint8_t*)0x7fff001fedca = t653;
    *(uint8_t*)0x7fff001fedc9 = t654;
    *(uint64_t*)0x7fff001fedc8 = v7541;

    // 0x18170e9ee: mov edx, r12d
    *(bytes<0>*)<sym> = t655;

    // 0x18170e9f1: lea r15d, [rbx + rsi]
    *(bytes<0>*)<sym> = t656;

    // 0x18170e9f5: lea ecx, [r12 + r15]
    *(bytes<0>*)<sym> = t657;

    // 0x18170ea06: cmp al, r10b
    *(bytes<0>*)<sym> = t658;

    // 0x18170ea14: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v7619;

    // 0x18170ea22: mov qword ptr [rsi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t666;
    *(uint8_t*)0x7fff001fee7e = t667;
    *(uint8_t*)0x7fff001fee7d = t668;
    *(uint8_t*)0x7fff001fee7c = t669;
    *(uint8_t*)0x7fff001fee7b = t670;
    *(uint8_t*)0x7fff001fee7a = t671;
    *(uint8_t*)0x7fff001fee79 = t672;
    *(uint64_t*)0x7fff001fee78 = v7634;

    // 0x18170ea2c: mov edi, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x18170ea3f: cmp dl, bl
    *(bytes<0>*)<sym> = t674;

    // 0x18170ea49: mov qword ptr [rsi + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t675;
    *(uint8_t*)0x7fff001feec6 = t676;
    *(uint8_t*)0x7fff001feec5 = t677;
    *(uint8_t*)0x7fff001feec4 = t678;
    *(uint8_t*)0x7fff001feec3 = t679;
    *(uint8_t*)0x7fff001feec2 = t680;
    *(uint8_t*)0x7fff001feec1 = t681;
    *(uint64_t*)0x7fff001feec0 = v7711;

    // 0x18170ea50: test r15b, 7
    *(bytes<0>*)<sym> = t682;

    // 0x18170ea5d: cmp byte ptr [rbp - 4], dl
    *(bytes<0>*)<sym> = t683;

    // 0x18170ea64: test r9b, r9b
    *(bytes<0>*)<sym> = t684;

    // 0x18170ea73: mov r9d, edx
    *(bytes<0>*)<sym> = t685;

    // 0x18170ea79: cmp dil, bl
    *(bytes<0>*)<sym> = t686;

    // 0x18170ea80: test r12b, 7
    *(bytes<0>*)<sym> = t687;

    // 0x18170ea8b: shl r14d, 0x11
    *(bytes<0>*)<sym> = t688;

    // 0x18170ea8f: add r14d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t689;

    // 0x18170eae0: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t690;
    *(uint8_t*)0x7fff001fee26 = t691;
    *(uint8_t*)0x7fff001fee25 = t692;
    *(uint8_t*)0x7fff001fee24 = t693;
    *(uint8_t*)0x7fff001fee23 = t694;
    *(uint8_t*)0x7fff001fee22 = t695;
    *(uint8_t*)0x7fff001fee21 = t696;
    *(uint64_t*)0x7fff001fee20 = v7942;

    // 0x18170eb15: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t697;
    *(uint8_t*)0x7fff001feece = t698;
    *(uint8_t*)0x7fff001feecd = t699;
    *(uint8_t*)0x7fff001feecc = t700;
    *(uint8_t*)0x7fff001feecb = t701;
    *(uint8_t*)0x7fff001feeca = t702;
    *(uint8_t*)0x7fff001feec9 = t703;
    *(uint64_t*)0x7fff001feec8 = v7984;

    // 0x18170eb24: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t704;
    *(uint8_t*)0x7fff001fef0e = t705;
    *(uint8_t*)0x7fff001fef0d = t706;
    *(uint8_t*)0x7fff001fef0c = t707;
    *(uint8_t*)0x7fff001fef0b = t708;
    *(uint8_t*)0x7fff001fef0a = t709;
    *(uint8_t*)0x7fff001fef09 = t710;
    *(uint64_t*)0x7fff001fef08 = v8005;

    // 0x18170eb93: test r14d, r14d
    *(bytes<0>*)<sym> = 0x60;

    // 0x18170ebaf: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18170ebdb: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x60;

    // 0x18170ec31: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8364;

    // 0x18170ec5d: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v8399;

    // 0x18170ed04: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t711;
    *(uint8_t*)0x7fff001fefde = t712;
    *(uint8_t*)0x7fff001fefdd = t713;
    *(uint8_t*)0x7fff001fefdc = t714;
    *(uint8_t*)0x7fff001fefdb = t715;
    *(uint8_t*)0x7fff001fefda = t716;
    *(uint8_t*)0x7fff001fefd9 = t717;
    *(uint64_t*)0x7fff001fefd8 = v8574;

    // 0x18170ed6a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8679;

    // 0x18170ee07: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x39;
    *(uint8_t*)0x7fff001fefe9 = 0x33;
    *(uint64_t*)0x7fff001fefe8 = v8862;

    // 0x18170ee0f: mov qword ptr [r12 + 0x1b0], rsi
    *(uint8_t*)0x7fff001feff7 = 0xf5;
    *(uint8_t*)0x7fff001feff6 = 0xf6;
    *(uint8_t*)0x7fff001feff5 = 0x9a;
    *(uint8_t*)0x7fff001feff4 = 0xf8;
    *(uint8_t*)0x7fff001feff3 = 0xbe;
    *(uint8_t*)0x7fff001feff2 = 0xc8;
    *(uint8_t*)0x7fff001feff1 = 0x85;
    *(uint64_t*)0x7fff001feff0 = v8812;

    // 0x1803a8a26: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t718;
```
