# Devirtualized pseudocode — chain driver_140470b68

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140470b68` |
| seed | `0x53769f66ab9ac87a` |
| insns_emulated | `4000` |
| expected_insns | `1742` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd256f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1635 |
| raw mem_writes | 6052 |
| stmts after lifting | 3449 |
| constant-only writes before fold | 1658 |
| constant-only writes after fold  | 1658 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 943 |
| CSE duplicate RHS avoided | 105 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.85 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd256f2
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v2953)
    t3 = concat(extract<63:8>(v2954), 0x1)
    t4 = (v3836 & v3832)
    t5 = (0x10 + v3834)
    t6 = (v3845 & v3832)
    t7 = (v3854 >> 0x29)
    t8 = zext<?>(v3871)
    t9 = (v3872 << 0x29)
   t10 = (v3847 - v3887)
   t11 = (v3889 + v3880)
   t12 = (v3937 - v3905)
   t13 = (v3953 + v3945)
   t14 = (v3969 + v2782)
   t15 = (v3977 + 0xffffffffffffff50)
   t16 = -(v3969)
   t17 = (v4036 * v3834)
   t18 = (v4038 - v3887)
   t19 = concat(v3681, v3682, v3683, v3684, v3685, v3686, v3687, v3754)
   t20 = zext<?>(v4056)
   t21 = zext<?>(v4061)
   t22 = (v4069 >> 0x15)
   t23 = concat(0x0, ((v4089 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v4097)
   t25 = (v4100 << 0x15)
   t26 = (v4062 | v4102)
   t27 = (v4116 >> 0x2a)
   t28 = concat(0x0, ((v4139 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4143)
   t30 = zext<?>(v4151)
   t31 = zext<?>(v4173)
   t32 = (v4152 << 0x2a)
   t33 = (v4109 & v4188)
   t34 = (v4190 | v4181)
   t35 = (v4215 >> 0x3f)
   t36 = concat(extract<63:8>(v4174), ((v4240 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, (((v4089 == 1) ? 0x1 : 0x0) & ((v4240 == 1) ? 0x1 : 0x0)))
   t38 = concat(0x0, ((((v4089 == 1) ? 0x1 : 0x0) & ((v4240 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4217)))
   t39 = zext<?>(v4259)
   t40 = (v4260 << 0x3f)
   t41 = ((extract<0:0>((v4197 >> 0x3f)) == 0) ? v4197 : (v4197 & (v4197 - 0x8000000000000000)))
   t42 = (v4270 | v4262)
   t43 = (v4279 - v4272)
   t44 = (v4272 - v3887)
   t45 = (v4308 * v3404)
   t46 = zext<?>(v4314)
   t47 = zext<?>(v4323)
   t48 = zext<?>(v4326)
   t49 = zext<?>(v4335)
   t50 = zext<?>(v4343)
   t51 = (v4351 >> 0x15)
   t52 = concat(0x0, ((v4372 == 0) ? 0x1 : 0x0))
   t53 = concat(0x0, (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4404)
   t55 = zext<?>(v4413)
   t56 = zext<?>(v4416)
   t57 = zext<?>(v4425)
   t58 = (v4426 << 0x15)
   t59 = (v4344 | v4436)
   t60 = zext<?>(v4450)
   t61 = zext<?>(v4459)
   t62 = zext<?>(v4467)
   t63 = (v4475 >> 0x2a)
   t64 = concat(0x0, ((v4507 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4511)
   t66 = zext<?>(v4514)
   t67 = concat(0x0, (((~(v4531) & ~(v4535)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4539)
   t69 = concat(0x0, ((v4566 == 0) ? 0x1 : 0x0))
   t70 = concat(0x0, ((v4566 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4572)
   t72 = zext<?>(v4575)
   t73 = zext<?>(v4583)
   t74 = zext<?>(v4591)
   t75 = zext<?>(v4600)
   t76 = zext<?>(v4603)
   t77 = zext<?>(v4612)
   t78 = (v4613 << 0x2a)
   t79 = (v4443 & v4630)
   t80 = (v4632 | v4623)
   t81 = (v4310 >> 0x3f)
   t82 = zext<?>(v4653)
   t83 = concat(0x0, (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0)))
   t84 = concat(0x0, (((v4566 == 0) ? 0x1 : 0x0) | (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0))))
   t85 = zext<?>(v4675)
   t86 = zext<?>(v4686)
   t87 = zext<?>(v4694)
   t88 = concat(0x1fff, ((v4707 == 0) ? 0x1 : 0x0))
   t89 = concat(0x0, ((v4707 == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v4707 == 1) ? 0x1 : 0x0) & (((v4566 == 0) ? 0x1 : 0x0) | (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0)))))
   t91 = concat(0x0, ((((v4707 == 1) ? 0x1 : 0x0) & (((v4566 == 0) ? 0x1 : 0x0) | (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0)))) | ((v4707 == 0) ? 0x1 : 0x0)))
   t92 = concat(0x0, (((((v4707 == 1) ? 0x1 : 0x0) & (((v4566 == 0) ? 0x1 : 0x0) | (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0)))) | ((v4707 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v4653)))
   t93 = concat(extract<63:8>(v4687), (((~(v4736) & ~(v4740)) == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((v4507 == 1) ? 0x1 : 0x0) & (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, ((((~(v4531) & ~(v4535)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0))))
   t96 = zext<?>(v4758)
   t97 = concat(0x1fff, ((v4772 == 1) ? 0x1 : 0x0))
   t98 = concat(0x1fff, (((v4772 == 1) ? 0x1 : 0x0) & ((((~(v4531) & ~(v4535)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0)))))
   t99 = concat(0x1fff, ((((v4772 == 1) ? 0x1 : 0x0) & ((((~(v4531) & ~(v4535)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0)))) | (((~(v4736) & ~(v4740)) == 1) ? 0x1 : 0x0)))
  t100 = concat(0x1fff, (((((v4772 == 1) ? 0x1 : 0x0) & ((((~(v4531) & ~(v4535)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0)))) | (((~(v4736) & ~(v4740)) == 1) ? 0x1 : 0x0)) ^ (((((v4707 == 1) ? 0x1 : 0x0) & (((v4566 == 0) ? 0x1 : 0x0) | (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0)))) | ((v4707 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v4653))))
  t101 = zext<?>(v4798)
  t102 = (v4799 << 0x3f)
  t103 = ((extract<0:0>((v4639 >> 0x3f)) == 0) ? v4639 : (v4639 & (v4639 - 0x8000000000000000)))
  t104 = (v4809 | v4801)
  t105 = (v4820 ^ v4818)
  t106 = (v4822 * v4818)
  t107 = (v4833 >> 0x3c)
  t108 = (v4842 >> 0x20)
  t109 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
  t110 = (v4851 ^ v4829)
  t111 = (v4858 * v4818)
  t112 = (v4871 ^ v4869)
  t113 = (v4873 * v4869)
  t114 = (v4884 >> 0x3c)
  t115 = (v4893 >> 0x20)
  t116 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
  t117 = (v4902 ^ v4880)
  t118 = (v4909 * v4869)
  t119 = (v4865 ^ v4916)
  t120 = (v4929 ^ v4920)
  t121 = (v4940 ^ v4938)
  t122 = (v4953 * v4938)
  t123 = (v4964 >> 0x3c)
  t124 = (v4973 >> 0x20)
  t125 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t126 = (v4982 ^ v4960)
  t127 = (v4989 * v4938)
  t128 = (v4996 ^ v4927)
  t129 = (v5018 ^ v5000)
  t130 = (v5020 | v4931)
  t131 = concat(0x0, ((v5039 == 1) ? 0x1 : 0x0))
  t132 = (v4811 ^ v5043)
  t133 = (v5045 * v5043)
  t134 = (v5056 >> 0x3c)
  t135 = (v5065 >> 0x20)
  t136 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
  t137 = (v5074 ^ v5052)
  t138 = (v5081 * v5043)
  t139 = (v5088 ^ v4927)
  t140 = concat(0x0, ((v5107 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5113)
  t142 = (v5121 * v5114)
  t143 = (v5123 + v4300)
  t144 = (v5226 * v5114)
  t145 = (v5252 + v5260)
  t146 = (v5412 * v5114)
  t147 = (v5496 + v5504)
  t148 = (v5935 - v5927)
  t149 = (v5937 - v5150)
  t150 = (v5953 + v5945)
  t151 = (v5991 * v5114)
  t152 = (v6021 + v6029)
  t153 = (v6094 ^ v6090)
  t154 = (v6096 * v6090)
  t155 = (v6107 >> 0x3c)
  t156 = (v6116 >> 0x20)
  t157 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
  t158 = (v6125 ^ v6103)
  t159 = (v6141 ^ v6139)
  t160 = (v6145 * v6139)
  t161 = (v6156 >> 0x3c)
  t162 = (v6165 >> 0x20)
  t163 = (v6167 >> (zext<64>(extract<7:0>(v6158)) & 0x3f))
  t164 = (v6132 * v6090)
  t165 = (v6174 ^ v6152)
  t166 = (v6185 * v6139)
  t167 = (v6200 ^ v6198)
  t168 = (v6202 * v6198)
  t169 = (v6213 >> 0x3c)
  t170 = (v6222 >> 0x20)
  t171 = (v6224 >> (zext<64>(extract<7:0>(v6215)) & 0x3f))
  t172 = (v6231 ^ v6209)
  t173 = (v6238 * v6198)
  t174 = (v6245 ^ v6181)
  t175 = (v6256 ^ v6249)
  t176 = (v6267 ^ v6265)
  t177 = (v6269 * v6265)
  t178 = (v6280 >> 0x3c)
  t179 = (v6289 >> 0x20)
  t180 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
  t181 = (v6298 ^ v6276)
  t182 = (v6305 * v6265)
  t183 = (v6312 ^ v6181)
  t184 = (v6323 ^ v6316)
  t185 = (v6196 ^ v6181)
  t186 = (v6367 + v6349)
  t187 = (v6325 | v6258)
  t188 = concat(0x0, ((v6389 == 1) ? 0x1 : 0x0))
  t189 = (v6395 ^ v6393)
  t190 = (v6397 * v6393)
  t191 = (v6408 >> 0x3c)
  t192 = (v6417 >> 0x20)
  t193 = (v6419 >> (zext<64>(extract<7:0>(v6410)) & 0x3f))
  t194 = (v6426 ^ v6404)
  t195 = (v6433 * v6393)
  t196 = (v6440 ^ v6181)
  t197 = concat(0x0, ((v6466 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6514)
  t199 = (v6369 * v6522)
  t200 = (v6719 - v6680)
  t201 = (v6729 + v6680)
  t202 = (v6916 - v6923)
  t203 = (v6939 + v6931)
  t204 = (v6953 ^ v6949)
  t205 = (v6955 * v6949)
  t206 = (v6966 >> 0x3c)
  t207 = (v6975 >> 0x20)
  t208 = (v6977 >> (zext<64>(extract<7:0>(v6968)) & 0x3f))
  t209 = (v6984 ^ v6962)
  t210 = (v7003 * v6949)
  t211 = (v7016 ^ v7014)
  t212 = (v7018 * v7014)
  t213 = (v7029 >> 0x3c)
  t214 = (v7038 >> 0x20)
  t215 = (v7040 >> (zext<64>(extract<7:0>(v7031)) & 0x3f))
  t216 = (v7047 ^ v7025)
  t217 = (v7054 * v7014)
  t218 = (v7010 ^ v7061)
  t219 = (v7074 ^ v7072)
  t220 = (v7076 * v7072)
  t221 = (v7087 >> 0x3c)
  t222 = (v7096 >> 0x20)
  t223 = (v7098 >> (zext<64>(extract<7:0>(v7089)) & 0x3f))
  t224 = (v7112 ^ v7065)
  t225 = (v7105 ^ v7083)
  t226 = (v7134 * v7072)
  t227 = (v7141 ^ v7061)
  t228 = (v7154 ^ v7152)
  t229 = (v7156 * v7152)
  t230 = (v7167 >> 0x3c)
  t231 = (v7176 >> 0x20)
  t232 = (v7178 >> (zext<64>(extract<7:0>(v7169)) & 0x3f))
  t233 = (v7192 ^ v7145)
  t234 = (v7185 ^ v7163)
  t235 = (v7214 * v7152)
  t236 = (v7221 ^ v7061)
  t237 = (v7232 ^ v7225)
  t238 = (v7265 - v6995)
  t239 = (v7292 | v7121)
  t240 = (v7294 | v7241)
  t241 = concat(0x0, ((v7306 == 1) ? 0x1 : 0x0))
  t242 = (v6951 ^ v7321)
  t243 = (v7323 * v7321)
  t244 = (v7334 >> 0x3c)
  t245 = (v7343 >> 0x20)
  t246 = (v7345 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t247 = (v7352 ^ v7330)
  t248 = (v7359 * v7321)
  t249 = (v7366 ^ v7061)
  t250 = (v7388 - v6995)
  t251 = (v7408 ^ v7406)
  t252 = (v7410 * v7406)
  t253 = (v7421 >> 0x3c)
  t254 = (v7430 >> 0x20)
  t255 = (v7432 >> (zext<64>(extract<7:0>(v7423)) & 0x3f))
  t256 = (v7446 + v7398)
  t257 = (v7439 ^ v7417)
  t258 = (v7456 * v7406)
  t259 = (v7463 ^ v4927)
  t260 = (v7530 - v7522)
  t261 = (v7467 - v7557)
  t262 = (v7573 + v7565)
  t263 = (v6995 + v2792)
  t264 = (v7715 * v6515)
  t265 = -(v7721)
  t266 = (v7717 + v7731)
  t267 = (v7664 - v7735)
  t268 = -(v7793)
  t269 = (v7825 - v7731)
  t270 = zext<?>(v7847)
  t271 = zext<?>(v7852)
  t272 = zext<?>(v7860)
  t273 = zext<?>(v7863)
  t274 = zext<?>(v7871)
  t275 = zext<?>(v7880)
  t276 = zext<?>(v7883)
  t277 = zext<?>(v7891)
  t278 = zext<?>(v7900)
  t279 = zext<?>(v7909)
  t280 = zext<?>(v7918)
  t281 = (v7926 >> 0x15)
  t282 = zext<?>(v7935)
  t283 = zext<?>(v7938)
  t284 = (v7946 >> 0x14)
  t285 = zext<?>(v7957)
  t286 = concat(0x0, (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v7990)
  t288 = zext<?>(v8001)
  t289 = zext<?>(v8010)
  t290 = (v8011 << 0x15)
  t291 = (v7919 | v8021)
  t292 = zext<?>(v8037)
  t293 = (v8045 >> 0x2a)
  t294 = zext<?>(v8054)
  t295 = zext<?>(v8057)
  t296 = (v7948 >> 0x29)
  t297 = zext<?>(v8079)
  t298 = zext<?>(v8087)
  t299 = concat(0x0, (((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v8114)
  t301 = zext<?>(v8123)
  t302 = concat(0x0, ((v8144 == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v8148)
  t304 = zext<?>(v8151)
  t305 = zext<?>(v8159)
  t306 = zext<?>(v8175)
  t307 = zext<?>(v8186)
  t308 = zext<?>(v8195)
  t309 = (v8196 << 0x2a)
  t310 = (v8028 & v8213)
  t311 = (v8215 | v8206)
  t312 = (v8231 >> 0x3f)
  t313 = zext<?>(v8240)
  t314 = (v8229 >> 0x3e)
  t315 = concat(extract<63:8>(v8248), (extract<7:0>(v8248) ^ extract<7:0>(v8240)))
  t316 = zext<?>(v8262)
  t317 = zext<?>(v8270)
  t318 = concat(extract<63:8>(v8241), (((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0))
  t319 = concat(extract<63:8>(v8241), ((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8248) ^ extract<7:0>(v8240))))
  t320 = concat(0x0, (((v8144 == 1) ? 0x1 : 0x0) & (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0)))
  t321 = concat(0x0, ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8144 == 1) ? 0x1 : 0x0) & (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))))
  t322 = zext<?>(v8309)
  t323 = zext<?>(v8318)
  t324 = concat(0x1fff, ((v8332 == 1) ? 0x1 : 0x0))
  t325 = concat(0x1fff, (((v8332 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8144 == 1) ? 0x1 : 0x0) & (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0)))))
  t326 = concat(0x0, (((~(v8345) & ~(v8349)) == 1) ? 0x1 : 0x0))
  t327 = concat(0x0, ((((~(v8345) & ~(v8349)) == 1) ? 0x1 : 0x0) | (((v8332 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8144 == 1) ? 0x1 : 0x0) & (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))))))
  t328 = concat(0x0, (((((~(v8345) & ~(v8349)) == 1) ? 0x1 : 0x0) | (((v8332 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8144 == 1) ? 0x1 : 0x0) & (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8248) ^ extract<7:0>(v8240)))))
  t329 = zext<?>(v8368)
  t330 = (v8369 << 0x3f)
  t331 = ((extract<0:0>((v8222 >> 0x3f)) == 0) ? v8222 : (v8222 & (v8222 - 0x8000000000000000)))
  t332 = (v8379 - v7793)
  t333 = (v8381 + v8371)
  t334 = (v8389 - v7731)
  t335 = (v7793 + v7731)
  t336 = (v8456 - v8458)
  t337 = (v8470 + v8458)
  t338 = (v8482 - v8474)
  t339 = (v8502 * v8454)
  t340 = (v8509 - v8474)
  t341 = (v8625 | v7194)
  t342 = concat(extract<63:8>(v8537), 0x1)
  t343 = (v8627 | v7114)
  t344 = concat(0x0, ((v8672 == 0) ? 0x1 : 0x0))
  t345 = concat(0x0, (((v8672 == 0) ? 0x1 : 0x0) | 0x1))
  t346 = concat(0x0, ((((v8672 == 0) ? 0x1 : 0x0) | 0x1) & 0x33))
  t347 = zext<?>(v8708)
  t348 = (v8617 * v8711)
  t349 = (v8678 + v8731)
  t350 = zext<?>(v8756)
  t351 = zext<?>(v8761)
  t352 = (v8769 >> 0x1c)
  t353 = concat(0x0, ((v8789 == 1) ? 0x1 : 0x0))
  t354 = zext<?>(v8797)
  t355 = (v8806 << 0x1c)
  t356 = (v8762 | v8808)
  t357 = (v8771 >> 0x38)
  t358 = concat(extract<63:8>(v8798), ((v8834 == 1) ? 0x1 : 0x0))
  t359 = concat(0x0, (((v8789 == 1) ? 0x1 : 0x0) & ((v8834 == 1) ? 0x1 : 0x0)))
  t360 = concat(0x0, ((((v8789 == 1) ? 0x1 : 0x0) & ((v8834 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8822)))
  t361 = zext<?>(v8854)
  t362 = (v8855 << 0x38)
  t363 = (v8815 & v8864)
  t364 = (v8866 | v8857)
  t365 = (v8880 * v8873)
  t366 = (v8882 - v8886)
  t367 = (v8910 - v8902)
  t368 = (v8934 - v8926)
  t369 = (v8995 * v8873)
  t370 = (0x4332a + (v10970 + v10972))
  t371 = (v11153 - v11157)
  t372 = (v11144 - v11157)
  t373 = (v11157 * v11181)
  t374 = (v11263 ^ v11271)
  t375 = (v11280 * v6515)
  t376 = (v11271 - v11273)
  t377 = (v11294 * v11282)
  t378 = (v11286 + v11296)
  t379 = -(v11273)
  t380 = (v11296 - v11308)
  t381 = (v11320 + v11312)
  t382 = (v11340 * v11282)
  t383 = (v11342 + v11273)
  t384 = (v11346 + v11308)
  t385 = (v11300 - v11308)
  t386 = (v11418 - v11411)
  t387 = (v11428 + v11420)
  t388 = (v11430 * v11448)
  t389 = (v11440 + v11450)
  t390 = (v11482 - v11475)
  t391 = (v11492 + v11484)
  t392 = (v11494 * v11448)
  t393 = (v11508 + v11502)
  t394 = (v11544 - v11546)
  t395 = (v11574 + v11546)
  t396 = (v11597 * v11282)
  t397 = (v11603 * v11282)
  t398 = (v11599 + v11273)
  t399 = (v11312 + v11605)
  t400 = (v11605 - v11273)
  t401 = (v11641 + v11625)
  t402 = (v11643 - v11637)
  t403 = (v11609 + v11663)
  t404 = (v11617 - v11663)
  t405 = (v11683 + v11625)
  t406 = (v11690 - v11637)
  t407 = (v11736 + v11728)
  t408 = (v11769 - v11771)
  t409 = (v11787 - v11771)
  t410 = (v11807 + v11805)
  t411 = (v11771 + v2792)
  t412 = (v11833 + v11825)
  t413 = (v11866 * v11868)
  t414 = (v11874 * v11868)
  t415 = (v11880 + v11876)
  t416 = (v11876 - v11890)
  t417 = (v11902 + v11894)
  t418 = (v10970 + v11916)
  t419 = (v11944 + v11936)
  t420 = (v11966 + v11958)
  t421 = (v11988 + v11980)
  t422 = (v11870 + v3026)
  t423 = (v12002 + v11890)
  t424 = (v12058 + v12050)
  t425 = (v12060 + v10974)
  t426 = (v12244 * v12242)
  t427 = (v12250 >> 0x20)
  t428 = (v12259 >> 0x3c)
  t429 = (v12252 >> (zext<64>(extract<7:0>(v12261)) & 0x3f))
  t430 = (v12268 ^ v12246)
  t431 = (v12277 * v12242)
  t432 = (v12284 ^ v12238)
  t433 = (v12240 << 0x30)
  t434 = (v12309 * v12288)
  t435 = -(v12311)
  t436 = (v12327 * v12288)
  t437 = (v12333 ^ v12238)
  t438 = (v12335 ^ v12329)
  t439 = (v12349 * v12288)
  t440 = (v12355 - v12351)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2054)
  t456 = extract<55:48>(v2054)
  t457 = extract<47:40>(v2054)
  t458 = extract<39:32>(v2054)
  t459 = extract<31:24>(v2054)
  t460 = extract<23:16>(v2054)
  t461 = extract<15:8>(v2054)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2056)
  t470 = extract<55:48>(v2056)
  t471 = extract<47:40>(v2056)
  t472 = extract<39:32>(v2056)
  t473 = extract<31:24>(v2056)
  t474 = extract<23:16>(v2056)
  t475 = extract<15:8>(v2056)
  t476 = extract<63:56>(v2051)
  t477 = extract<55:48>(v2051)
  t478 = extract<47:40>(v2051)
  t479 = extract<39:32>(v2051)
  t480 = extract<31:24>(v2051)
  t481 = extract<23:16>(v2051)
  t482 = extract<15:8>(v2051)
  t483 = extract<63:56>(v2053)
  t484 = extract<55:48>(v2053)
  t485 = extract<47:40>(v2053)
  t486 = extract<39:32>(v2053)
  t487 = extract<31:24>(v2053)
  t488 = extract<23:16>(v2053)
  t489 = extract<15:8>(v2053)
  t490 = extract<63:56>(v2055)
  t491 = extract<55:48>(v2055)
  t492 = extract<47:40>(v2055)
  t493 = extract<39:32>(v2055)
  t494 = extract<31:24>(v2055)
  t495 = extract<23:16>(v2055)
  t496 = extract<15:8>(v2055)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2403)
  t505 = extract<55:48>(v2403)
  t506 = extract<47:40>(v2403)
  t507 = extract<39:32>(v2403)
  t508 = extract<31:24>(v2403)
  t509 = extract<23:16>(v2403)
  t510 = extract<15:8>(v2403)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2049)
  t519 = extract<55:48>(v2049)
  t520 = extract<47:40>(v2049)
  t521 = extract<39:32>(v2049)
  t522 = extract<31:24>(v2049)
  t523 = extract<23:16>(v2049)
  t524 = extract<15:8>(v2049)
  t525 = extract<63:56>(v2805)
  t526 = extract<55:48>(v2805)
  t527 = extract<47:40>(v2805)
  t528 = extract<39:32>(v2805)
  t529 = extract<31:24>(v2805)
  t530 = extract<23:16>(v2805)
  t531 = extract<15:8>(v2805)
  t532 = extract<31:0>(v2917)
  t533 = extract<63:56>(v2985)
  t534 = extract<55:48>(v2985)
  t535 = extract<47:40>(v2985)
  t536 = extract<39:32>(v2985)
  t537 = extract<31:24>(v2985)
  t538 = extract<23:16>(v2985)
  t539 = extract<15:8>(v2985)
  t540 = extract<63:56>(v3011)
  t541 = extract<55:48>(v3011)
  t542 = extract<47:40>(v3011)
  t543 = extract<39:32>(v3011)
  t544 = extract<31:24>(v3011)
  t545 = extract<23:16>(v3011)
  t546 = extract<15:8>(v3011)
  t547 = extract<63:56>(v3039)
  t548 = extract<55:48>(v3039)
  t549 = extract<47:40>(v3039)
  t550 = extract<39:32>(v3039)
  t551 = extract<31:24>(v3039)
  t552 = extract<23:16>(v3039)
  t553 = extract<15:8>(v3039)
  t554 = extract<63:56>(v3065)
  t555 = extract<55:48>(v3065)
  t556 = extract<47:40>(v3065)
  t557 = extract<39:32>(v3065)
  t558 = extract<31:24>(v3065)
  t559 = extract<23:16>(v3065)
  t560 = extract<15:8>(v3065)
  t561 = extract<63:56>(v3078)
  t562 = extract<55:48>(v3078)
  t563 = extract<47:40>(v3078)
  t564 = extract<39:32>(v3078)
  t565 = extract<31:24>(v3078)
  t566 = extract<23:16>(v3078)
  t567 = extract<15:8>(v3078)
  t568 = extract<63:56>(v3091)
  t569 = extract<55:48>(v3091)
  t570 = extract<47:40>(v3091)
  t571 = extract<39:32>(v3091)
  t572 = extract<31:24>(v3091)
  t573 = extract<23:16>(v3091)
  t574 = extract<15:8>(v3091)
  t575 = extract<63:56>(v3104)
  t576 = extract<55:48>(v3104)
  t577 = extract<47:40>(v3104)
  t578 = extract<39:32>(v3104)
  t579 = extract<31:24>(v3104)
  t580 = extract<23:16>(v3104)
  t581 = extract<15:8>(v3104)
  t582 = extract<63:56>(v3117)
  t583 = extract<55:48>(v3117)
  t584 = extract<47:40>(v3117)
  t585 = extract<39:32>(v3117)
  t586 = extract<31:24>(v3117)
  t587 = extract<23:16>(v3117)
  t588 = extract<15:8>(v3117)
  t589 = extract<63:56>(v3130)
  t590 = extract<55:48>(v3130)
  t591 = extract<47:40>(v3130)
  t592 = extract<39:32>(v3130)
  t593 = extract<31:24>(v3130)
  t594 = extract<23:16>(v3130)
  t595 = extract<15:8>(v3130)
  t596 = extract<63:56>(v3024)
  t597 = extract<55:48>(v3024)
  t598 = extract<47:40>(v3024)
  t599 = extract<39:32>(v3024)
  t600 = extract<31:24>(v3024)
  t601 = extract<23:16>(v3024)
  t602 = extract<15:8>(v3024)
  t603 = extract<63:56>(v3592)
  t604 = extract<55:48>(v3592)
  t605 = extract<47:40>(v3592)
  t606 = extract<39:32>(v3592)
  t607 = extract<31:24>(v3592)
  t608 = extract<23:16>(v3592)
  t609 = extract<15:8>(v3592)
  t610 = extract<63:56>(v3678)
  t611 = extract<55:48>(v3678)
  t612 = extract<47:40>(v3678)
  t613 = extract<39:32>(v3678)
  t614 = extract<31:24>(v3678)
  t615 = extract<23:16>(v3678)
  t616 = extract<15:8>(v3678)
  t617 = (v3847 - v3838)
  t618 = (extract<31:0>(v3856) + zext<?>(v3865))
  t619 = extract<31:0>((0x10 + v4054))
  t620 = (v4056 & 0x1fffff)
  t621 = (v4061 - 0x10)
  t622 = extract<31:0>((v4095 + v4073))
  t623 = (v4097 & 0x1fffff)
  t624 = (extract<31:0>(v4141) & extract<31:0>(v4095))
  t625 = (v4143 + extract<31:0>(v4125))
  t626 = extract<63:56>(v4125)
  t627 = extract<55:48>(v4125)
  t628 = extract<47:40>(v4125)
  t629 = extract<39:32>(v4125)
  t630 = extract<31:24>(v4125)
  t631 = extract<23:16>(v4125)
  t632 = extract<15:8>(v4125)
  t633 = (v4097 | v4151)
  t634 = extract<63:56>(v4217)
  t635 = extract<55:48>(v4217)
  t636 = extract<47:40>(v4217)
  t637 = extract<39:32>(v4217)
  t638 = extract<31:24>(v4217)
  t639 = extract<23:16>(v4217)
  t640 = extract<15:8>(v4217)
  t641 = (v4173 & 0x1fffff)
  t642 = ((((v4089 == 1) ? 0x1 : 0x0) & ((v4240 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4217))
  t643 = zext<?>(v4258)
  t644 = extract<63:56>(v4281)
  t645 = extract<55:48>(v4281)
  t646 = extract<47:40>(v4281)
  t647 = extract<39:32>(v4281)
  t648 = extract<31:24>(v4281)
  t649 = extract<23:16>(v4281)
  t650 = extract<15:8>(v4281)
  t651 = (extract<31:0>(v4071) - extract<31:0>(v4310))
  t652 = extract<31:0>(v4310)
  t653 = -(v4323)
  t654 = (v4326 & 0x1fffff)
  t655 = (v4314 & 0x1fffff)
  t656 = (v4335 - v4343)
  t657 = (extract<31:0>(v4353) + extract<31:0>(v4374))
  t658 = extract<31:0>((v4402 + v4073))
  t659 = (extract<31:0>(v4073) - v4404)
  t660 = (v4416 + extract<31:0>(v4402))
  t661 = -(v4404)
  t662 = (v4450 & 0x1fffff)
  t663 = (v4425 & 0x1fffff)
  t664 = extract<63:56>(v4310)
  t665 = extract<55:48>(v4310)
  t666 = extract<47:40>(v4310)
  t667 = extract<39:32>(v4310)
  t668 = extract<31:24>(v4310)
  t669 = extract<23:16>(v4310)
  t670 = extract<15:8>(v4310)
  t671 = (v4413 & 0x1fffff)
  t672 = extract<31:0>(v4509)
  t673 = (v4511 & extract<31:0>(v4402))
  t674 = (v4459 - v4467)
  t675 = (v4514 | extract<31:0>(v4537))
  t676 = extract<31:0>(v4570)
  t677 = (v4572 & extract<31:0>(v4374))
  t678 = (v4575 | extract<31:0>(v4568))
  t679 = (v4583 + extract<31:0>(v4488))
  t680 = extract<31:0>(v4160)
  t681 = (v4600 - v4591)
  t682 = (v4603 + v4539)
  t683 = (extract<31:0>(v4646) ^ extract<31:0>(v4217))
  t684 = -(v4591)
  t685 = (v4675 & 0x1fffff)
  t686 = (v4612 & 0x1fffff)
  t687 = (v4686 - v4694)
  t688 = (v4539 + extract<31:0>(v4125))
  t689 = (v4758 & 0x1fffff)
  t690 = (((((v4772 == 1) ? 0x1 : 0x0) & ((((~(v4531) & ~(v4535)) == 1) ? 0x1 : 0x0) | (((v4507 == 1) ? 0x1 : 0x0) & (((~(v4396) & ~(v4400)) == 1) ? 0x1 : 0x0)))) | (((~(v4736) & ~(v4740)) == 1) ? 0x1 : 0x0)) ^ (((((v4707 == 1) ? 0x1 : 0x0) & (((v4566 == 0) ? 0x1 : 0x0) | (((v4566 == 1) ? 0x1 : 0x0) & ((v4372 == 0) ? 0x1 : 0x0)))) | ((v4707 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v4653)))
  t691 = zext<?>(v4797)
  t692 = extract<63:56>(v4811)
  t693 = extract<55:48>(v4811)
  t694 = extract<47:40>(v4811)
  t695 = extract<39:32>(v4811)
  t696 = extract<31:24>(v4811)
  t697 = extract<23:16>(v4811)
  t698 = extract<15:8>(v4811)
  t699 = extract<63:56>(v4927)
  t700 = extract<55:48>(v4927)
  t701 = extract<47:40>(v4927)
  t702 = extract<39:32>(v4927)
  t703 = extract<31:24>(v4927)
  t704 = extract<23:16>(v4927)
  t705 = extract<15:8>(v4927)
  t706 = (v5092 - v5099)
  t707 = (extract<31:0>(v5111) & extract<31:0>(v5041))
  t708 = extract<63:56>(v5114)
  t709 = extract<55:48>(v5114)
  t710 = extract<47:40>(v5114)
  t711 = extract<39:32>(v5114)
  t712 = extract<31:24>(v5113)
  t713 = extract<23:16>(v5113)
  t714 = extract<15:8>(v5113)
  t715 = extract<63:56>(v5519)
  t716 = extract<55:48>(v5519)
  t717 = extract<47:40>(v5519)
  t718 = extract<39:32>(v5519)
  t719 = extract<31:24>(v5519)
  t720 = extract<23:16>(v5519)
  t721 = extract<15:8>(v5519)
  t722 = extract<63:56>(v6349)
  t723 = extract<55:48>(v6349)
  t724 = extract<47:40>(v6349)
  t725 = extract<39:32>(v6349)
  t726 = extract<31:24>(v6349)
  t727 = extract<23:16>(v6349)
  t728 = extract<15:8>(v6349)
  t729 = (v6444 - v6451)
  t730 = (extract<31:0>(v6470) & extract<31:0>(v6391))
  t731 = extract<63:56>(v6515)
  t732 = extract<55:48>(v6515)
  t733 = extract<47:40>(v6515)
  t734 = extract<39:32>(v6515)
  t735 = extract<31:24>(v6514)
  t736 = extract<23:16>(v6514)
  t737 = extract<15:8>(v6514)
  t738 = extract<63:56>(v7114)
  t739 = extract<55:48>(v7114)
  t740 = extract<47:40>(v7114)
  t741 = extract<39:32>(v7114)
  t742 = extract<31:24>(v7114)
  t743 = extract<23:16>(v7114)
  t744 = extract<15:8>(v7114)
  t745 = extract<63:56>(v7194)
  t746 = extract<55:48>(v7194)
  t747 = extract<47:40>(v7194)
  t748 = extract<39:32>(v7194)
  t749 = extract<31:24>(v7194)
  t750 = extract<23:16>(v7194)
  t751 = extract<15:8>(v7194)
  t752 = extract<63:56>(v7234)
  t753 = extract<55:48>(v7234)
  t754 = extract<47:40>(v7234)
  t755 = extract<39:32>(v7234)
  t756 = extract<31:24>(v7234)
  t757 = extract<23:16>(v7234)
  t758 = extract<15:8>(v7234)
  t759 = extract<63:56>(v7370)
  t760 = extract<55:48>(v7370)
  t761 = extract<47:40>(v7370)
  t762 = extract<39:32>(v7370)
  t763 = extract<31:24>(v7370)
  t764 = extract<23:16>(v7370)
  t765 = extract<15:8>(v7370)
  t766 = extract<63:56>(v7643)
  t767 = extract<55:48>(v7643)
  t768 = extract<47:40>(v7643)
  t769 = extract<39:32>(v7643)
  t770 = extract<31:24>(v7643)
  t771 = extract<23:16>(v7643)
  t772 = extract<15:8>(v7643)
  t773 = extract<31:0>(v7845)
  t774 = (v7847 & 0x1fffff)
  t775 = (v7860 & 0xd1f18)
  t776 = (v7863 + v7863)
  t777 = extract<31:0>((0x1d1f18 + v7845))
  t778 = (v7880 & 0x1fffff)
  t779 = -(v7871)
  t780 = (v7891 + extract<31:0>(v7845))
  t781 = (v7900 + 0x1d1f18)
  t782 = (v7909 & 0x1fffff)
  t783 = extract<31:0>(v7928)
  t784 = (v7935 & 0x1fffff)
  t785 = (extract<31:0>(v7950) & 0x1f72dd)
  t786 = (v7918 - v7883)
  t787 = (v7883 - v7852)
  t788 = ((extract<31:0>(v7928) + 0x1fb96e) + zext<?>(v7984))
  t789 = (v7990 - v7957)
  t790 = (v8001 - extract<31:0>(v7980))
  t791 = (v8010 & 0x1fffff)
  t792 = extract<31:0>(v8047)
  t793 = (v8054 & 0x1fffff)
  t794 = extract<31:24>(v8057)
  t795 = extract<23:16>(v8057)
  t796 = extract<15:8>(v8057)
  t797 = (extract<31:0>(v8072) & 0x1c64e5)
  t798 = (v7990 & 0x1fffff)
  t799 = (v8037 - v8087)
  t800 = (v7957 + extract<31:0>(v7980))
  t801 = -(v8114)
  t802 = (v8123 & 0x1fffff)
  t803 = extract<31:0>(v8146)
  t804 = (v8148 & extract<31:0>(v7980))
  t805 = (v8151 | extract<31:0>(v8112))
  t806 = (v8087 - v7938)
  t807 = ((extract<31:0>(v8047) + 0x1e3272) + zext<?>(v8169))
  t808 = (v8175 - v8079)
  t809 = (v8186 - v8159)
  t810 = (extract<31:0>(v8233) ^ 0x2e318033)
  t811 = (v8195 & 0x1fffff)
  t812 = (v8175 & 0x1fffff)
  t813 = (v8057 - v8270)
  t814 = (v8159 + v8079)
  t815 = -(v8309)
  t816 = (v8318 & 0x1fffff)
  t817 = (v8262 - v8270)
  t818 = (((((~(v8345) & ~(v8349)) == 1) ? 0x1 : 0x0) | (((v8332 == 1) ? 0x1 : 0x0) & ((((~(v8106) & ~(v8110)) == 1) ? 0x1 : 0x0) | (((v8144 == 1) ? 0x1 : 0x0) & (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v8248) ^ extract<7:0>(v8240))))
  t819 = zext<?>(v8367)
  t820 = extract<63:56>(v8435)
  t821 = extract<55:48>(v8435)
  t822 = extract<47:40>(v8435)
  t823 = extract<39:32>(v8435)
  t824 = extract<31:24>(v8435)
  t825 = extract<23:16>(v8435)
  t826 = extract<15:8>(v8435)
  t827 = extract<63:56>(v8573)
  t828 = extract<55:48>(v8573)
  t829 = extract<47:40>(v8573)
  t830 = extract<39:32>(v8573)
  t831 = extract<31:24>(v8573)
  t832 = extract<23:16>(v8573)
  t833 = extract<15:8>(v8573)
  t834 = ((((v8672 == 0) ? 0x1 : 0x0) | 0x1) & 0x33)
  t835 = zext<?>(v8707)
  t836 = extract<63:56>(v8711)
  t837 = extract<55:48>(v8711)
  t838 = extract<47:40>(v8711)
  t839 = extract<39:32>(v8711)
  t840 = extract<31:24>(v8708)
  t841 = extract<23:16>(v8708)
  t842 = extract<15:8>(v8708)
  t843 = extract<63:56>(v8735)
  t844 = extract<55:48>(v8735)
  t845 = extract<47:40>(v8735)
  t846 = extract<39:32>(v8735)
  t847 = extract<31:24>(v8735)
  t848 = extract<23:16>(v8735)
  t849 = extract<15:8>(v8735)
  t850 = extract<31:0>((0x28 + v8754))
  t851 = (v8756 & 0xfffffff)
  t852 = (v8761 - 0x28)
  t853 = (extract<31:0>(v8773) + extract<31:0>(v8795))
  t854 = (v8797 & 0xfffffff)
  t855 = ((((v8789 == 1) ? 0x1 : 0x0) & ((v8834 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8822))
  t856 = zext<?>(v8853)
  t857 = extract<63:56>(v8948)
  t858 = extract<55:48>(v8948)
  t859 = extract<47:40>(v8948)
  t860 = extract<39:32>(v8948)
  t861 = extract<31:24>(v8948)
  t862 = extract<23:16>(v8948)
  t863 = extract<15:8>(v8948)
  t864 = extract<63:56>(v9708)
  t865 = extract<55:48>(v9708)
  t866 = extract<47:40>(v9708)
  t867 = extract<39:32>(v9708)
  t868 = extract<31:24>(v9708)
  t869 = extract<23:16>(v9708)
  t870 = extract<15:8>(v9708)
  t871 = extract<63:56>(v10974)
  t872 = extract<55:48>(v10974)
  t873 = extract<47:40>(v10974)
  t874 = extract<39:32>(v10974)
  t875 = extract<31:24>(v10974)
  t876 = extract<23:16>(v10974)
  t877 = extract<15:8>(v10974)
  t878 = extract<63:56>(v11000)
  t879 = extract<55:48>(v11000)
  t880 = extract<47:40>(v11000)
  t881 = extract<39:32>(v11000)
  t882 = extract<31:24>(v11000)
  t883 = extract<23:16>(v11000)
  t884 = extract<15:8>(v11000)
  t885 = extract<63:56>(v11013)
  t886 = extract<55:48>(v11013)
  t887 = extract<47:40>(v11013)
  t888 = extract<39:32>(v11013)
  t889 = extract<31:24>(v11013)
  t890 = extract<23:16>(v11013)
  t891 = extract<15:8>(v11013)
  t892 = extract<63:56>(v11026)
  t893 = extract<55:48>(v11026)
  t894 = extract<47:40>(v11026)
  t895 = extract<39:32>(v11026)
  t896 = extract<31:24>(v11026)
  t897 = extract<23:16>(v11026)
  t898 = extract<15:8>(v11026)
  t899 = extract<63:56>(v11039)
  t900 = extract<55:48>(v11039)
  t901 = extract<47:40>(v11039)
  t902 = extract<39:32>(v11039)
  t903 = extract<31:24>(v11039)
  t904 = extract<23:16>(v11039)
  t905 = extract<15:8>(v11039)
  t906 = extract<63:56>(v11231)
  t907 = extract<55:48>(v11231)
  t908 = extract<47:40>(v11231)
  t909 = extract<39:32>(v11231)
  t910 = extract<31:24>(v11231)
  t911 = extract<23:16>(v11231)
  t912 = extract<15:8>(v11231)
  t913 = extract<63:56>(v11390)
  t914 = extract<55:48>(v11390)
  t915 = extract<47:40>(v11390)
  t916 = extract<39:32>(v11390)
  t917 = extract<31:24>(v11390)
  t918 = extract<23:16>(v11390)
  t919 = extract<15:8>(v11390)
  t920 = extract<63:56>(v11454)
  t921 = extract<55:48>(v11454)
  t922 = extract<47:40>(v11454)
  t923 = extract<39:32>(v11454)
  t924 = extract<31:24>(v11454)
  t925 = extract<23:16>(v11454)
  t926 = extract<15:8>(v11454)
  t927 = extract<63:56>(v11516)
  t928 = extract<55:48>(v11516)
  t929 = extract<47:40>(v11516)
  t930 = extract<39:32>(v11516)
  t931 = extract<31:24>(v11516)
  t932 = extract<23:16>(v11516)
  t933 = extract<15:8>(v11516)
  t934 = extract<63:56>(v11578)
  t935 = extract<55:48>(v11578)
  t936 = extract<47:40>(v11578)
  t937 = extract<39:32>(v11578)
  t938 = extract<31:24>(v11578)
  t939 = extract<23:16>(v11578)
  t940 = extract<15:8>(v11578)
  t941 = extract<63:56>(v11750)
  t942 = extract<55:48>(v11750)
  t943 = extract<47:40>(v11750)
  t944 = extract<39:32>(v11750)
  t945 = extract<31:24>(v11750)
  t946 = extract<23:16>(v11750)
  t947 = extract<15:8>(v11750)
  t948 = extract<63:56>(v11847)
  t949 = extract<55:48>(v11847)
  t950 = extract<47:40>(v11847)
  t951 = extract<39:32>(v11847)
  t952 = extract<31:24>(v11847)
  t953 = extract<23:16>(v11847)
  t954 = extract<15:8>(v11847)
  t955 = extract<63:56>(v12116)
  t956 = extract<55:48>(v12116)
  t957 = extract<47:40>(v12116)
  t958 = extract<39:32>(v12116)
  t959 = extract<31:24>(v12116)
  t960 = extract<23:16>(v12116)
  t961 = extract<15:8>(v12116)
  t962 = extract<63:56>(v12156)
  t963 = extract<55:48>(v12156)
  t964 = extract<47:40>(v12156)
  t965 = extract<39:32>(v12156)
  t966 = extract<31:24>(v12156)
  t967 = extract<23:16>(v12156)
  t968 = extract<15:8>(v12156)
  t969 = extract<63:56>(v12154)
  t970 = extract<55:48>(v12154)
  t971 = extract<47:40>(v12154)
  t972 = extract<39:32>(v12154)
  t973 = extract<31:24>(v12154)
  t974 = extract<23:16>(v12154)
  t975 = extract<15:8>(v12154)
  t976 = extract<7:0>(v12302)
  t977 = (0x2 * extract<7:0>(v12302))
  t978 = (0x3 * extract<7:0>(v12302))
  t979 = (0x4 * extract<7:0>(v12302))
  t980 = (0x5 * extract<7:0>(v12302))
  t981 = (0x6 * extract<7:0>(v12302))
  t982 = (0x7 * extract<7:0>(v12302))
  t983 = (0x8 * extract<7:0>(v12302))
  t984 = (0x9 * extract<7:0>(v12302))
  t985 = (0xa * extract<7:0>(v12302))
  t986 = (0xb * extract<7:0>(v12302))
  t987 = (0xc * extract<7:0>(v12302))
  t988 = (0xd * extract<7:0>(v12302))
  t989 = (0xe * extract<7:0>(v12302))
  t990 = (0xf * extract<7:0>(v12302))
  t991 = (0x10 * extract<7:0>(v12302))
  t992 = (0x11 * extract<7:0>(v12302))
  t993 = (0x12 * extract<7:0>(v12302))
  t994 = (0x13 * extract<7:0>(v12302))
  t995 = (0x14 * extract<7:0>(v12302))
  t996 = (0x15 * extract<7:0>(v12302))
  t997 = (0x16 * extract<7:0>(v12302))
  t998 = (0x17 * extract<7:0>(v12302))
  t999 = (0x18 * extract<7:0>(v12302))
  t1000 = (0x19 * extract<7:0>(v12302))
  t1001 = (0x1a * extract<7:0>(v12302))
  t1002 = (0x1b * extract<7:0>(v12302))
  t1003 = (0x1c * extract<7:0>(v12302))
  t1004 = (0x1d * extract<7:0>(v12302))
  t1005 = (0x1e * extract<7:0>(v12302))
  t1006 = (0x1f * extract<7:0>(v12302))
  t1007 = (0x20 * extract<7:0>(v12302))
  t1008 = (0x21 * extract<7:0>(v12302))
  t1009 = (0x22 * extract<7:0>(v12302))
  t1010 = (0x23 * extract<7:0>(v12302))
  t1011 = (0x24 * extract<7:0>(v12302))
  t1012 = (0x25 * extract<7:0>(v12302))
  t1013 = (0x26 * extract<7:0>(v12302))
  t1014 = (0x27 * extract<7:0>(v12302))
  t1015 = (0x28 * extract<7:0>(v12302))
  t1016 = (0x29 * extract<7:0>(v12302))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429045d3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140839e8f: mov rbp, rsp
    rbp = v2770;

    // 0x140839e99: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140839ea4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140839ead: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140839ee6: mov r8, rsi
    r8 = v2860;

    // 0x140839f04: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140839f19: setb bl
    rbx = t1;

    // 0x140839f2c: mov rcx, r9
    rcx = v2925;

    // 0x140839f3f: mov ecx, ebx
    rcx = t2;

    // 0x140839f41: or cl, r8b
    rcx = t3;

    // 0x140839f48: imul rdx, r8
    rdx = v2945;

    // 0x140839f52: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140839f67: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140839f73: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140839f7b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140839f8a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140839f96: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140839fa2: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x140839fb1: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140839fc0: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x140839fcf: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140839fde: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140839fed: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14083a017: mov rcx, r9
    rcx = v2925;

    // 0x14083a02a: imul rdx, r8
    rdx = v3177;

    // 0x14083a04f: mov rcx, r9
    rcx = v2925;

    // 0x14083a062: imul rdx, r8
    rdx = v3239;

    // 0x14083a087: mov rcx, r9
    rcx = v2925;

    // 0x14083a09a: imul rdx, r8
    rdx = v3301;

    // 0x14083a0bf: mov rcx, r9
    rcx = v2925;

    // 0x14083a0d2: imul rdx, r8
    rdx = v3363;

    // 0x14083a0ea: mov r11, r10
    r11 = v3024;

    // 0x14083a101: mov rcx, r9
    rcx = v2925;

    // 0x14083a114: imul rdx, r8
    rdx = v3438;

    // 0x14083a139: mov rcx, r9
    rcx = v2925;

    // 0x14083a14c: imul rdx, r8
    rdx = v3500;

    // 0x14083a171: mov rcx, r9
    rcx = v2925;

    // 0x14083a184: imul rdx, r8
    rdx = v3562;

    // 0x14083a198: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3104;

    // 0x14083a1b0: mov rcx, r9
    rcx = v2925;

    // 0x14083a1c7: imul rdx, r8
    rdx = v3637;

    // 0x14083a1df: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3039;

    // 0x14083a204: imul rdx, r8
    rdx = v3710;

    // 0x14083a21f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2985;

    // 0x14083a24e: mov r8, rdi
    r8 = v2818;

    // 0x14083a25b: mov rsi, rcx
    rsi = v3817;

    // 0x14083a26c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3011;

    // 0x14083a273: mov rcx, rdi
    rcx = v3834;

    // 0x14083a276: and rcx, rdx
    rcx = t4;

    // 0x14083a279: lea rax, [rdi + 0x10]
    rax = t5;

    // 0x14083a27d: and rax, rdx
    rax = t6;

    // 0x14083a280: mov rdx, rdi
    rdx = v3834;

    // 0x14083a283: shr rdx, 0x29
    rdx = t7;

    // 0x14083a28a: adc edx, 0
    rdx = t8;

    // 0x14083a28d: shl rdx, 0x29
    rdx = t9;

    // 0x14083a298: sub rax, r10
    rax = t10;

    // 0x14083a29b: add rax, rdx
    rax = t11;

    // 0x14083a29e: imul rax, rsi
    rax = v3897;

    // 0x14083a2b9: sub rcx, rax
    rcx = t12;

    // 0x14083a2c6: add rdx, rcx
    rdx = t13;

    // 0x14083a2c9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2892;

    // 0x14083a2d1: add rdx, rax
    rdx = v3905;

    // 0x14083a2d4: lea rax, [rdx + rbp]
    rax = t14;

    // 0x14083a2d8: add rax, -0xb0
    rax = t15;

    // 0x14083a2de: neg rdx
    rdx = t16;

    // 0x14083a2e1: mov r8, qword ptr [rbp - 0x10]
    r8 = v2860;

    // 0x14083a2e9: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3130;

    // 0x14083a2f0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3052;

    // 0x14083a2f4: sub rcx, rsi
    rcx = v4001;

    // 0x14083a2fb: add rcx, rsi
    rcx = v4003;

    // 0x14083a30c: imul rax, rdi
    rax = t17;

    // 0x14083a310: sub rax, r10
    rax = t18;

    // 0x14083a317: mov rax, qword ptr [rax + r10]
    rax = t19;

    // 0x14083a31b: lea r13d, [rax + 0x10]
    r13 = t20;

    // 0x14083a324: and r13d, ebx
    r13 = t21;

    // 0x14083a327: mov rcx, rax
    rcx = v4054;

    // 0x14083a32a: mov r8, rax
    r8 = v4054;

    // 0x14083a32d: shr rcx, 0x15
    rcx = t22;

    // 0x14083a337: setb al
    rax = t23;

    // 0x14083a33a: lea edx, [rax + rcx]
    rdx = t24;

    // 0x14083a33d: mov rsi, rdx
    rsi = v4098;

    // 0x14083a340: shl rsi, 0x15
    rsi = t25;

    // 0x14083a344: or r13, rsi
    r13 = t26;

    // 0x14083a347: mov rsi, r8
    rsi = v4071;

    // 0x14083a34a: shr rsi, 0x2a
    rsi = t27;

    // 0x14083a34e: mov rdi, rsi
    rdi = v4118;

    // 0x14083a359: sete sil
    rsi = t28;

    // 0x14083a35d: and esi, eax
    rsi = t29;

    // 0x14083a35f: add esi, edi
    rsi = t30;

    // 0x14083a361: mov r15, rdi
    r15 = v4125;

    // 0x14083a368: or edx, esi
    rdx = t31;

    // 0x14083a36a: shl rsi, 0x2a
    rsi = t32;

    // 0x14083a378: and r13, rdi
    r13 = t33;

    // 0x14083a37b: or r13, rsi
    r13 = t34;

    // 0x14083a385: mov rsi, r8
    rsi = v4071;

    // 0x14083a388: shr rsi, 0x3f
    rsi = t35;

    // 0x14083a396: sete dl
    rdx = t36;

    // 0x14083a399: and al, dl
    rax = t37;

    // 0x14083a39b: xor al, sil
    rax = t38;

    // 0x14083a39e: movzx eax, al
    rax = t39;

    // 0x14083a3a1: shl rax, 0x3f
    rax = t40;

    // 0x14083a3a5: btr r13, 0x3f
    r13 = t41;

    // 0x14083a3aa: or r13, rax
    r13 = t42;

    // 0x14083a3b4: sub rax, r13
    rax = t43;

    // 0x14083a3bb: sub r13, r10
    r13 = t44;

    // 0x14083a3c8: imul r14, r11
    r14 = t45;

    // 0x14083a3cc: sub r8d, r14d
    r8 = t46;

    // 0x14083a3cf: mov edx, r14d
    rdx = t47;

    // 0x14083a3d2: neg edx
    rdx = t48;

    // 0x14083a3d4: and edx, ebx
    rdx = t49;

    // 0x14083a3d6: and r8d, ebx
    r8 = t50;

    // 0x14083a3d9: mov rax, r14
    rax = v4310;

    // 0x14083a3dc: shr rax, 0x15
    rax = t51;

    // 0x14083a3e5: setne r10b
    r10 = t52;

    // 0x14083a3f6: seta r12b
    r12 = t53;

    // 0x14083a3fa: add eax, r10d
    rax = t54;

    // 0x14083a3fd: lea esi, [r12 + rcx]
    rsi = t55;

    // 0x14083a401: sub ecx, eax
    rcx = t56;

    // 0x14083a403: add ecx, r12d
    rcx = t57;

    // 0x14083a406: mov edx, ecx
    rdx = t57;

    // 0x14083a408: shl rcx, 0x15
    rcx = t58;

    // 0x14083a40c: or r8, rcx
    r8 = t59;

    // 0x14083a40f: neg eax
    rax = t60;

    // 0x14083a411: and eax, ebx
    rax = t61;

    // 0x14083a413: and edx, ebx
    rdx = t62;

    // 0x14083a415: mov rdi, r14
    rdi = v4310;

    // 0x14083a41f: shr rdi, 0x2a
    rdi = t63;

    // 0x14083a42b: sete bl
    rbx = t64;

    // 0x14083a42e: mov esi, ebx
    rsi = t65;

    // 0x14083a430: and esi, r12d
    rsi = t66;

    // 0x14083a438: seta r11b
    r11 = t67;

    // 0x14083a43c: or esi, r11d
    rsi = t68;

    // 0x14083a445: setne dl
    rdx = t69;

    // 0x14083a448: sete cl
    rcx = t70;

    // 0x14083a44b: mov eax, ecx
    rax = t71;

    // 0x14083a44d: and eax, r10d
    rax = t72;

    // 0x14083a450: or eax, edx
    rax = t73;

    // 0x14083a452: add eax, edi
    rax = t74;

    // 0x14083a454: mov r9d, r15d
    r9 = t75;

    // 0x14083a457: sub r9d, eax
    r9 = t76;

    // 0x14083a45a: add r9d, esi
    r9 = t77;

    // 0x14083a45d: mov edi, r9d
    rdi = t77;

    // 0x14083a460: shl r9, 0x2a
    r9 = t78;

    // 0x14083a46e: and r8, r15
    r8 = t79;

    // 0x14083a471: or r8, r9
    r8 = t80;

    // 0x14083a474: shr r14, 0x3f
    r14 = t81;

    // 0x14083a478: xor r14d, dword ptr [rbp - 0x30]
    r14 = t82;

    // 0x14083a47c: and cl, r10b
    rcx = t83;

    // 0x14083a47f: or dl, cl
    rdx = t84;

    // 0x14083a481: neg eax
    rax = t85;

    // 0x14083a488: and eax, ecx
    rax = t86;

    // 0x14083a48a: and edi, ecx
    rdi = t87;

    // 0x14083a48e: setne cl
    rcx = t88;

    // 0x14083a491: sete r10b
    r10 = t89;

    // 0x14083a495: and r10b, dl
    r10 = t90;

    // 0x14083a498: or r10b, cl
    r10 = t91;

    // 0x14083a49b: xor r10b, r14b
    r10 = t92;

    // 0x14083a4a0: seta al
    rax = t93;

    // 0x14083a4a3: and bl, r12b
    rbx = t94;

    // 0x14083a4a6: or r11b, bl
    r11 = t95;

    // 0x14083a4a9: add esi, dword ptr [rbp - 0x20]
    rsi = t96;

    // 0x14083a4b2: sete cl
    rcx = t97;

    // 0x14083a4b5: and cl, r11b
    rcx = t98;

    // 0x14083a4b8: or cl, al
    rcx = t99;

    // 0x14083a4ba: xor cl, r10b
    rcx = t100;

    // 0x14083a4bd: movzx eax, cl
    rax = t101;

    // 0x14083a4c0: shl rax, 0x3f
    rax = t102;

    // 0x14083a4c4: btr r8, 0x3f
    r8 = t103;

    // 0x14083a4c9: or r8, rax
    r8 = t104;

    // 0x14083a4d6: mov rsi, r8
    rsi = v4811;

    // 0x14083a4d9: xor rsi, rdx
    rsi = t105;

    // 0x14083a4dc: imul rsi, rdx
    rsi = t106;

    // 0x14083a4e0: mov rcx, rsi
    rcx = v4829;

    // 0x14083a4e3: shr rcx, 0x3c
    rcx = t107;

    // 0x14083a4e7: mov rax, rsi
    rax = v4829;

    // 0x14083a4ea: shr rax, 0x20
    rax = t108;

    // 0x14083a4ee: shr rax, cl
    rax = t109;

    // 0x14083a4f1: xor rax, rsi
    rax = t110;

    // 0x14083a4f4: imul rax, rdx
    rax = t111;

    // 0x14083a502: mov rsi, r8
    rsi = v4811;

    // 0x14083a505: xor rsi, rdx
    rsi = t112;

    // 0x14083a508: imul rsi, rdx
    rsi = t113;

    // 0x14083a50c: mov rcx, rsi
    rcx = v4880;

    // 0x14083a50f: shr rcx, 0x3c
    rcx = t114;

    // 0x14083a513: mov rdi, rsi
    rdi = v4880;

    // 0x14083a516: shr rdi, 0x20
    rdi = t115;

    // 0x14083a51a: shr rdi, cl
    rdi = t116;

    // 0x14083a51d: xor rdi, rsi
    rdi = t117;

    // 0x14083a520: imul rdi, rdx
    rdi = t118;

    // 0x14083a524: xor rax, rdi
    rax = t119;

    // 0x14083a527: mov r9, rdi
    r9 = v4916;

    // 0x14083a534: xor rdx, rax
    rdx = t120;

    // 0x14083a541: mov rsi, r8
    rsi = v4811;

    // 0x14083a548: xor rsi, rax
    rsi = t121;

    // 0x14083a54b: imul rsi, rax
    rsi = t122;

    // 0x14083a54f: mov rcx, rsi
    rcx = v4960;

    // 0x14083a552: shr rcx, 0x3c
    rcx = t123;

    // 0x14083a556: mov rdi, rsi
    rdi = v4960;

    // 0x14083a559: shr rdi, 0x20
    rdi = t124;

    // 0x14083a55d: shr rdi, cl
    rdi = t125;

    // 0x14083a560: xor rdi, rsi
    rdi = t126;

    // 0x14083a563: imul rdi, rax
    rdi = t127;

    // 0x14083a567: xor rdi, r9
    rdi = t128;

    // 0x14083a57b: xor rcx, rdi
    rcx = t129;

    // 0x14083a580: or rcx, rdx
    rcx = t130;

    // 0x14083a583: sete al
    rax = t131;

    // 0x14083a590: xor r8, rdx
    r8 = t132;

    // 0x14083a593: imul r8, rdx
    r8 = t133;

    // 0x14083a597: mov rcx, r8
    rcx = v5052;

    // 0x14083a59a: shr rcx, 0x3c
    rcx = t134;

    // 0x14083a59e: mov rdi, r8
    rdi = v5052;

    // 0x14083a5a1: shr rdi, 0x20
    rdi = t135;

    // 0x14083a5a5: shr rdi, cl
    rdi = t136;

    // 0x14083a5a8: xor rdi, r8
    rdi = t137;

    // 0x14083a5ab: imul rdi, rdx
    rdi = t138;

    // 0x14083a5af: xor rdi, r9
    rdi = t139;

    // 0x14083a5c5: sete r12b
    r12 = t140;

    // 0x14083a5c9: and r12d, eax
    r12 = t141;

    // 0x14083a5cc: mov r14, qword ptr [rbp - 0x70]
    r14 = v4281;

    // 0x14083a5d0: imul r14, r12
    r14 = t142;

    // 0x14083a5d4: add r14, r13
    r14 = t143;

    // 0x14083a5e1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2818;

    // 0x14083a5f2: mov r10, r13
    r10 = v5146;

    // 0x14083a5f5: mov r9, qword ptr [rbp - 0x128]
    r9 = v3026;

    // 0x14083a5ff: mov rax, r10
    rax = v5152;

    // 0x14083a612: mov rax, qword ptr [rbp - 0xa0]
    rax = v3774;

    // 0x14083a619: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2892;

    // 0x14083a61d: or rax, rbx
    rax = v5182;

    // 0x14083a63b: mov rsi, rcx
    rsi = v5206;

    // 0x14083a651: sub rdx, rax
    rdx = v5234;

    // 0x14083a661: imul rdi, r12
    rdi = t144;

    // 0x14083a665: add rsi, rdi
    rsi = t145;

    // 0x14083a668: mov rdx, r11
    rdx = v5139;

    // 0x14083a66e: add rdx, rax
    rdx = v5274;

    // 0x14083a671: mov r11, qword ptr [rbp - 0x10]
    r11 = v2860;

    // 0x14083a679: add rdx, rsi
    rdx = v5282;

    // 0x14083a68d: mov rdx, r9
    rdx = v5150;

    // 0x14083a6b4: mov r13, qword ptr [rbp - 0x48]
    r13 = v3817;

    // 0x14083a6b8: imul rax, r13
    rax = v5344;

    // 0x14083a6f7: mov r11, qword ptr [r14 + rdx]
    r11 = t19;

    // 0x14083a70c: add rdx, rdi
    rdx = v5447;

    // 0x14083a716: sub rsi, rdi
    rsi = v5455;

    // 0x14083a726: imul r8, r12
    r8 = t146;

    // 0x14083a72e: add rax, r8
    rax = t147;

    // 0x14083a742: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2925;

    // 0x14083a756: mov rdi, rdx
    rdi = v5559;

    // 0x14083a763: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2905;

    // 0x14083a7b2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2963;

    // 0x14083a7b6: imul rdi, rcx
    rdi = v5567;

    // 0x14083a7c1: imul rax, rcx
    rax = v5649;

    // 0x14083a7fc: imul rdx, r13
    rdx = v5733;

    // 0x14083a813: mov rdi, rdx
    rdi = v5745;

    // 0x14083a84f: sub rdx, rcx
    rdx = v5816;

    // 0x14083a862: add rdi, rcx
    rdi = v5846;

    // 0x14083a865: mov r10, qword ptr [rbp - 0x10]
    r10 = v2860;

    // 0x14083a86d: add rdi, rax
    rdi = v5854;

    // 0x14083a8a1: imul rax, r13
    rax = v5915;

    // 0x14083a8a8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x14083a8ac: sub rdx, rax
    rdx = t148;

    // 0x14083a8af: sub rdx, r9
    rdx = t149;

    // 0x14083a8bc: add rcx, rdx
    rcx = t150;

    // 0x14083a8f0: sub rdx, rcx
    rdx = v6003;

    // 0x14083a900: imul rdi, r12
    rdi = t151;

    // 0x14083a904: add rsi, rdi
    rsi = t152;

    // 0x14083a90a: add rax, rcx
    rax = v6041;

    // 0x14083a91e: add rcx, rsi
    rcx = v6059;

    // 0x14083a932: mov r8, qword ptr [rbp - 0x90]
    r8 = v3024;

    // 0x14083a939: mov rsi, r8
    rsi = v6092;

    // 0x14083a93c: xor rsi, rdx
    rsi = t153;

    // 0x14083a93f: imul rsi, rdx
    rsi = t154;

    // 0x14083a943: mov rcx, rsi
    rcx = v6103;

    // 0x14083a946: shr rcx, 0x3c
    rcx = t155;

    // 0x14083a94a: mov rax, rsi
    rax = v6103;

    // 0x14083a94d: shr rax, 0x20
    rax = t156;

    // 0x14083a951: shr rax, cl
    rax = t157;

    // 0x14083a954: xor rax, rsi
    rax = t158;

    // 0x14083a961: mov rdi, r8
    rdi = v6092;

    // 0x14083a964: mov rbx, r8
    rbx = v6092;

    // 0x14083a967: xor rdi, rsi
    rdi = t159;

    // 0x14083a96a: imul rdi, rsi
    rdi = t160;

    // 0x14083a96e: mov rcx, rdi
    rcx = v6152;

    // 0x14083a971: shr rcx, 0x3c
    rcx = t161;

    // 0x14083a975: mov r8, rdi
    r8 = v6152;

    // 0x14083a978: shr r8, 0x20
    r8 = t162;

    // 0x14083a97c: shr r8, cl
    r8 = t163;

    // 0x14083a97f: imul rax, rdx
    rax = t164;

    // 0x14083a983: xor r8, rdi
    r8 = t165;

    // 0x14083a986: imul r8, rsi
    r8 = t166;

    // 0x14083a98a: mov r9, r8
    r9 = v6192;

    // 0x14083a997: mov rsi, rbx
    rsi = v6143;

    // 0x14083a99a: xor rsi, rdx
    rsi = t167;

    // 0x14083a99d: imul rsi, rdx
    rsi = t168;

    // 0x14083a9a1: mov rcx, rsi
    rcx = v6209;

    // 0x14083a9a4: shr rcx, 0x3c
    rcx = t169;

    // 0x14083a9a8: mov rdi, rsi
    rdi = v6209;

    // 0x14083a9ab: shr rdi, 0x20
    rdi = t170;

    // 0x14083a9af: shr rdi, cl
    rdi = t171;

    // 0x14083a9b2: xor rdi, rsi
    rdi = t172;

    // 0x14083a9b5: imul rdi, rdx
    rdi = t173;

    // 0x14083a9b9: xor rdi, rax
    rdi = t174;

    // 0x14083a9c6: xor rsi, rdi
    rsi = t175;

    // 0x14083a9d3: mov rdi, rbx
    rdi = v6143;

    // 0x14083a9d6: xor rdi, rdx
    rdi = t176;

    // 0x14083a9d9: imul rdi, rdx
    rdi = t177;

    // 0x14083a9dd: mov rcx, rdi
    rcx = v6276;

    // 0x14083a9e0: shr rcx, 0x3c
    rcx = t178;

    // 0x14083a9e4: mov r8, rdi
    r8 = v6276;

    // 0x14083a9e7: shr r8, 0x20
    r8 = t179;

    // 0x14083a9eb: shr r8, cl
    r8 = t180;

    // 0x14083a9ee: xor r8, rdi
    r8 = t181;

    // 0x14083a9f1: imul r8, rdx
    r8 = t182;

    // 0x14083a9f5: xor r8, rax
    r8 = t183;

    // 0x14083aa02: xor rcx, r8
    rcx = t184;

    // 0x14083aa05: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5519;

    // 0x14083aa11: xor r9, rax
    r9 = t185;

    // 0x14083aa25: add rdx, r9
    rdx = t186;

    // 0x14083aa2a: or rcx, rsi
    rcx = t187;

    // 0x14083aa2d: sete dil
    rdi = t188;

    // 0x14083aa3b: mov r8, rbx
    r8 = v6143;

    // 0x14083aa3e: xor r8, rsi
    r8 = t189;

    // 0x14083aa41: imul r8, rsi
    r8 = t190;

    // 0x14083aa45: mov rcx, r8
    rcx = v6404;

    // 0x14083aa48: shr rcx, 0x3c
    rcx = t191;

    // 0x14083aa4c: mov r9, r8
    r9 = v6404;

    // 0x14083aa4f: shr r9, 0x20
    r9 = t192;

    // 0x14083aa53: shr r9, cl
    r9 = t193;

    // 0x14083aa56: xor r9, r8
    r9 = t194;

    // 0x14083aa59: imul r9, rsi
    r9 = t195;

    // 0x14083aa5d: xor r9, rax
    r9 = t196;

    // 0x14083aa6f: sete cl
    rcx = t197;

    // 0x14083aa72: mov r9, rcx
    r9 = v6468;

    // 0x14083aa7f: mov r10, qword ptr [rbp - 0x58]
    r10 = v3052;

    // 0x14083aa83: mov r8, r10
    r8 = v6474;

    // 0x14083aa86: xor r8, rax
    r8 = v6472;

    // 0x14083aa8d: mov rcx, r8
    rcx = v6485;

    // 0x14083aa94: mov rsi, r8
    rsi = v6485;

    // 0x14083aa9e: and r9d, edi
    r9 = t198;

    // 0x14083aaa1: mov r11, r9
    r11 = v6515;

    // 0x14083aab9: mov r8, r10
    r8 = v6474;

    // 0x14083aabc: xor r8, rdi
    r8 = v6546;

    // 0x14083aac3: mov rcx, r8
    rcx = v6557;

    // 0x14083aaca: mov rax, r8
    rax = v6557;

    // 0x14083aae8: mov r8, r10
    r8 = v6474;

    // 0x14083aaeb: xor r8, rdi
    r8 = v6604;

    // 0x14083aaf2: mov rcx, r8
    rcx = v6615;

    // 0x14083aaf9: mov r9, r8
    r9 = v6615;

    // 0x14083ab27: imul rdx, r11
    rdx = t199;

    // 0x14083ab3a: mov r8, rdi
    r8 = v6697;

    // 0x14083ab4e: sub rdi, rdx
    rdi = t200;

    // 0x14083ab51: imul rdi, r8
    rdi = v6721;

    // 0x14083ab65: mov r8, r10
    r8 = v6474;

    // 0x14083ab68: xor r8, rsi
    r8 = v6742;

    // 0x14083ab6f: mov rcx, r8
    rcx = v6753;

    // 0x14083ab76: mov r9, r8
    r9 = v6753;

    // 0x14083aba6: mov r9, qword ptr [rbp - 0x38]
    r9 = v5296;

    // 0x14083abb6: mov rbx, rsi
    rbx = v6841;

    // 0x14083abc7: mov r9, r10
    r9 = v6474;

    // 0x14083abca: xor r9, r8
    r9 = v6847;

    // 0x14083abd1: mov rcx, r9
    rcx = v6858;

    // 0x14083abd8: mov r11, r9
    r11 = v6858;

    // 0x14083abf2: add rdi, rdx
    rdi = t201;

    // 0x14083abf5: sub r11, rdi
    r11 = t202;

    // 0x14083ac02: add r9, r11
    r9 = t203;

    // 0x14083ac0f: mov r11, qword ptr [rbp - 0x78]
    r11 = v2985;

    // 0x14083ac13: mov rsi, r11
    rsi = v6951;

    // 0x14083ac16: xor rsi, rdx
    rsi = t204;

    // 0x14083ac19: imul rsi, rdx
    rsi = t205;

    // 0x14083ac1d: mov rcx, rsi
    rcx = v6962;

    // 0x14083ac20: shr rcx, 0x3c
    rcx = t206;

    // 0x14083ac24: mov rax, rsi
    rax = v6962;

    // 0x14083ac27: shr rax, 0x20
    rax = t207;

    // 0x14083ac2b: shr rax, cl
    rax = t208;

    // 0x14083ac32: add r9, rdi
    r9 = v6923;

    // 0x14083ac35: xor rax, rsi
    rax = t209;

    // 0x14083ac38: imul rax, rdx
    rax = t210;

    // 0x14083ac46: mov rdi, r11
    rdi = v6951;

    // 0x14083ac49: xor rdi, rsi
    rdi = t211;

    // 0x14083ac4c: imul rdi, rsi
    rdi = t212;

    // 0x14083ac50: mov rcx, rdi
    rcx = v7025;

    // 0x14083ac53: shr rcx, 0x3c
    rcx = t213;

    // 0x14083ac57: mov rdx, rdi
    rdx = v7025;

    // 0x14083ac5a: shr rdx, 0x20
    rdx = t214;

    // 0x14083ac5e: shr rdx, cl
    rdx = t215;

    // 0x14083ac61: xor rdx, rdi
    rdx = t216;

    // 0x14083ac64: imul rdx, rsi
    rdx = t217;

    // 0x14083ac68: xor rax, rdx
    rax = t218;

    // 0x14083ac75: mov r8, r11
    r8 = v6951;

    // 0x14083ac78: xor r8, rdi
    r8 = t219;

    // 0x14083ac7b: imul r8, rdi
    r8 = t220;

    // 0x14083ac7f: mov rcx, r8
    rcx = v7083;

    // 0x14083ac82: shr rcx, 0x3c
    rcx = t221;

    // 0x14083ac86: mov rsi, r8
    rsi = v7083;

    // 0x14083ac89: shr rsi, 0x20
    rsi = t222;

    // 0x14083ac8d: shr rsi, cl
    rsi = t223;

    // 0x14083ac9a: xor rcx, rax
    rcx = t224;

    // 0x14083ac9d: mov r14, rcx
    r14 = v7114;

    // 0x14083aca7: xor rsi, r8
    rsi = t225;

    // 0x14083acaa: imul rsi, rdi
    rsi = t226;

    // 0x14083acae: xor rsi, rdx
    rsi = t227;

    // 0x14083acbb: mov rdi, r11
    rdi = v6951;

    // 0x14083acbe: xor rdi, rax
    rdi = t228;

    // 0x14083acc1: imul rdi, rax
    rdi = t229;

    // 0x14083acc5: mov rcx, rdi
    rcx = v7163;

    // 0x14083acc8: shr rcx, 0x3c
    rcx = t230;

    // 0x14083accc: mov r8, rdi
    r8 = v7163;

    // 0x14083accf: shr r8, 0x20
    r8 = t231;

    // 0x14083acd3: shr r8, cl
    r8 = t232;

    // 0x14083ace0: xor rcx, rsi
    rcx = t233;

    // 0x14083ace3: mov r13, rcx
    r13 = v7194;

    // 0x14083aced: xor r8, rdi
    r8 = t234;

    // 0x14083acf0: imul r8, rax
    r8 = t235;

    // 0x14083acf4: xor r8, rdx
    r8 = t236;

    // 0x14083ad01: xor rax, r8
    rax = t237;

    // 0x14083ad04: mov rdi, rax
    rdi = v7234;

    // 0x14083ad0e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2892;

    // 0x14083ad21: sub rax, r9
    rax = t238;

    // 0x14083ad30: mov rcx, r13
    rcx = v7201;

    // 0x14083ad33: or rcx, r14
    rcx = t239;

    // 0x14083ad36: or rcx, rdi
    rcx = t240;

    // 0x14083ad3e: sete cl
    rcx = t241;

    // 0x14083ad43: mov r13, rcx
    r13 = v7312;

    // 0x14083ad50: xor r11, rsi
    r11 = t242;

    // 0x14083ad53: imul r11, rsi
    r11 = t243;

    // 0x14083ad57: mov rcx, r11
    rcx = v7330;

    // 0x14083ad5a: shr rcx, 0x3c
    rcx = t244;

    // 0x14083ad5e: mov r8, r11
    r8 = v7330;

    // 0x14083ad61: shr r8, 0x20
    r8 = t245;

    // 0x14083ad65: shr r8, cl
    r8 = t246;

    // 0x14083ad68: xor r8, r11
    r8 = t247;

    // 0x14083ad6b: imul r8, rsi
    r8 = t248;

    // 0x14083ad6f: xor r8, rdx
    r8 = t249;

    // 0x14083ad79: mov rdx, r8
    rdx = v7370;

    // 0x14083ad7c: sub rdx, r9
    rdx = t250;

    // 0x14083ad7f: sub rdx, rax
    rdx = v7390;

    // 0x14083ad8c: mov r8, qword ptr [rbp - 0x80]
    r8 = v4811;

    // 0x14083ad90: xor r8, rdi
    r8 = t251;

    // 0x14083ad93: imul r8, rdi
    r8 = t252;

    // 0x14083ad97: mov rcx, r8
    rcx = v7417;

    // 0x14083ad9a: shr rcx, 0x3c
    rcx = t253;

    // 0x14083ad9e: mov rsi, r8
    rsi = v7417;

    // 0x14083ada1: shr rsi, 0x20
    rsi = t254;

    // 0x14083ada5: shr rsi, cl
    rsi = t255;

    // 0x14083adb2: add rcx, rdx
    rcx = t256;

    // 0x14083adb5: xor rsi, r8
    rsi = t257;

    // 0x14083adb8: imul rsi, rdi
    rsi = t258;

    // 0x14083adbc: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t259;

    // 0x14083adc3: mov r14, qword ptr [rbp - 0x30]
    r14 = v5114;

    // 0x14083adc7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2860;

    // 0x14083add6: mov r11, r13
    r11 = v7319;

    // 0x14083ade0: lea rdi, [r9 + rax]
    rdi = v6995;

    // 0x14083ade4: add rdi, rcx
    rdi = v7520;

    // 0x14083adf1: sub r8, rdi
    r8 = t260;

    // 0x14083adff: add rdi, r8
    rdi = v7522;

    // 0x14083ae02: sub rsi, rdi
    rsi = t261;

    // 0x14083ae0f: add rdx, rsi
    rdx = t262;

    // 0x14083ae12: add r9, qword ptr [rbp - 0x140]
    r9 = t263;

    // 0x14083ae19: add r9, rax
    r9 = v7583;

    // 0x14083ae1c: add r9, rcx
    r9 = v7591;

    // 0x14083ae1f: add r9, r8
    r9 = v7599;

    // 0x14083ae32: add r9, rdx
    r9 = v7607;

    // 0x14083ae3c: mov r13, qword ptr [rbp - 0x40]
    r13 = v2805;

    // 0x14083ae40: sub r13, r10
    r13 = v7662;

    // 0x14083ae43: mov rsi, r10
    rsi = v7636;

    // 0x14083ae50: mov rdx, r15
    rdx = v5137;

    // 0x14083ae59: mov r10, qword ptr [rbp - 0x38]
    r10 = v6828;

    // 0x14083ae5d: mov r15, r10
    r15 = v7704;

    // 0x14083ae63: mov rax, r13
    rax = v7664;

    // 0x14083ae66: imul rax, qword ptr [rbp - 0x28]
    rax = t264;

    // 0x14083ae6b: lea rcx, [rax + rsi]
    rcx = v7717;

    // 0x14083ae6f: sub r15, rcx
    r15 = t265;

    // 0x14083ae72: imul r15, qword ptr [rbp - 0x50]
    r15 = v7723;

    // 0x14083ae77: add rax, r15
    rax = t266;

    // 0x14083ae7a: sub r13, rax
    r13 = t267;

    // 0x14083ae7d: mov rax, r11
    rax = v7500;

    // 0x14083ae80: or rax, r12
    rax = v7275;

    // 0x14083ae8a: or rax, qword ptr [rbp - 0x60]
    rax = v6887;

    // 0x14083ae96: add r13, rcx
    r13 = v7721;

    // 0x14083aea4: sub r10, r13
    r10 = t268;

    // 0x14083aea7: sub r10, r15
    r10 = t269;

    // 0x14083aeae: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3078;

    // 0x14083aeb5: mov eax, edx
    rax = t270;

    // 0x14083aebc: and eax, ebx
    rax = t271;

    // 0x14083aebe: mov ecx, edx
    rcx = t272;

    // 0x14083aec0: and ecx, 0xd1f18
    rcx = t273;

    // 0x14083aec6: add ecx, ecx
    rcx = t274;

    // 0x14083aec8: lea esi, [rdx + 0x1d1f18]
    rsi = t275;

    // 0x14083aece: and esi, ebx
    rsi = t276;

    // 0x14083aed0: neg ecx
    rcx = t277;

    // 0x14083aed2: add ecx, edx
    rcx = t278;

    // 0x14083aed4: add ecx, 0x1d1f18
    rcx = t279;

    // 0x14083aeda: and ecx, ebx
    rcx = t280;

    // 0x14083aedc: mov r9, rdx
    r9 = v7845;

    // 0x14083aedf: shr r9, 0x15
    r9 = t281;

    // 0x14083aee3: mov r11d, r9d
    r11 = t282;

    // 0x14083aee6: and r11d, ebx
    r11 = t283;

    // 0x14083aee9: mov r12, rdx
    r12 = v7845;

    // 0x14083aeec: mov r8, rdx
    r8 = v7845;

    // 0x14083aeef: shr r12, 0x14
    r12 = t284;

    // 0x14083aef3: and r12d, 0x1f72dd
    r12 = t285;

    // 0x14083aefe: seta dil
    rdi = t286;

    // 0x14083af04: adc r9d, 0x1fb96e
    r9 = t287;

    // 0x14083af0b: mov eax, r9d
    rax = t287;

    // 0x14083af0e: sub eax, r12d
    rax = t288;

    // 0x14083af11: sub eax, edi
    rax = t289;

    // 0x14083af13: mov r14d, eax
    r14 = t289;

    // 0x14083af16: shl rax, 0x15
    rax = t290;

    // 0x14083af1a: or rcx, rax
    rcx = t291;

    // 0x14083af22: and r14d, edx
    r14 = t292;

    // 0x14083af25: mov rsi, r8
    rsi = v7948;

    // 0x14083af28: shr rsi, 0x2a
    rsi = t293;

    // 0x14083af2c: mov ebx, esi
    rbx = t294;

    // 0x14083af2e: and ebx, edx
    rbx = t295;

    // 0x14083af36: shr r8, 0x29
    r8 = t296;

    // 0x14083af3a: and r8d, 0x1c64e5
    r8 = t297;

    // 0x14083af41: and r9d, edx
    r9 = t298;

    // 0x14083af4e: seta bl
    rbx = t299;

    // 0x14083af51: add r12d, edi
    r12 = t300;

    // 0x14083af54: neg r12d
    r12 = t301;

    // 0x14083af60: sete dl
    rdx = t302;

    // 0x14083af63: mov r12d, edx
    r12 = t303;

    // 0x14083af66: and r12d, edi
    r12 = t304;

    // 0x14083af69: or r12d, ebx
    r12 = t305;

    // 0x14083af6f: adc esi, 0x1e3272
    rsi = t306;

    // 0x14083af75: mov r11d, esi
    r11 = t306;

    // 0x14083af78: sub r11d, r8d
    r11 = t307;

    // 0x14083af7b: sub r11d, r12d
    r11 = t308;

    // 0x14083af7e: mov r9d, r11d
    r9 = t308;

    // 0x14083af81: shl r11, 0x2a
    r11 = t309;

    // 0x14083af8f: and rcx, r14
    rcx = t310;

    // 0x14083af92: or rcx, r11
    rcx = t311;

    // 0x14083af95: mov r14, qword ptr [rbp - 0x108]
    r14 = v3078;

    // 0x14083af9c: mov r11, r14
    r11 = v8229;

    // 0x14083af9f: shr r11, 0x3f
    r11 = t312;

    // 0x14083afa3: xor r11d, dword ptr [rbp - 0xa8]
    r11 = t313;

    // 0x14083afaa: shr r14, 0x3e
    r14 = t314;

    // 0x14083afae: xor r14b, r11b
    r14 = t315;

    // 0x14083afb1: and r9d, eax
    r9 = t316;

    // 0x14083afb4: and esi, eax
    rsi = t317;

    // 0x14083afbc: seta r11b
    r11 = t318;

    // 0x14083afc0: xor r11b, r14b
    r11 = t319;

    // 0x14083afc3: and dl, dil
    rdx = t320;

    // 0x14083afc6: or bl, dl
    rbx = t321;

    // 0x14083afc8: add r12d, r8d
    r12 = t322;

    // 0x14083afcb: neg r12d
    r12 = t323;

    // 0x14083afd5: sete al
    rax = t324;

    // 0x14083afd8: and al, bl
    rax = t325;

    // 0x14083afdd: seta dl
    rdx = t326;

    // 0x14083afe0: or dl, al
    rdx = t327;

    // 0x14083afe2: xor dl, r11b
    rdx = t328;

    // 0x14083afe5: movzx eax, dl
    rax = t329;

    // 0x14083afe8: shl rax, 0x3f
    rax = t330;

    // 0x14083afec: btr rcx, 0x3f
    rcx = t331;

    // 0x14083aff1: sub rcx, r13
    rcx = t332;

    // 0x14083aff4: add rcx, rax
    rcx = t333;

    // 0x14083aff7: sub rcx, r15
    rcx = t334;

    // 0x14083affa: add r13, r15
    r13 = t335;

    // 0x14083affd: sub rcx, r10
    rcx = v8397;

    // 0x14083b000: add r13, r10
    r13 = v8405;

    // 0x14083b003: mov r10, qword ptr [rbp - 0x30]
    r10 = v7478;

    // 0x14083b00b: add r13, rcx
    r13 = v8421;

    // 0x14083b015: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3065;

    // 0x14083b01c: mov rax, rsi
    rax = v8454;

    // 0x14083b01f: mov r9, qword ptr [rbp - 0x90]
    r9 = v3024;

    // 0x14083b026: sub rax, r9
    rax = t336;

    // 0x14083b029: mov r14, qword ptr [rbp - 0x50]
    r14 = v6701;

    // 0x14083b02d: imul rax, r14
    rax = v8460;

    // 0x14083b031: add rax, r9
    rax = t337;

    // 0x14083b034: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2985;

    // 0x14083b038: sub rdi, rax
    rdi = t338;

    // 0x14083b03b: mov r12, qword ptr [rbp - 0x80]
    r12 = v7771;

    // 0x14083b03f: mov rcx, r12
    rcx = v8492;

    // 0x14083b053: imul rdx, rsi
    rdx = t339;

    // 0x14083b057: sub rdx, rax
    rdx = t340;

    // 0x14083b05a: add rax, rcx
    rax = v8474;

    // 0x14083b05d: sub rdx, rcx
    rdx = v8513;

    // 0x14083b060: sub rdi, rcx
    rdi = v8484;

    // 0x14083b063: mov r8, qword ptr [rbp - 0x10]
    r8 = v7540;

    // 0x14083b06b: add rax, rdx
    rax = v8521;

    // 0x14083b06e: mov rcx, rdi
    rcx = v8537;

    // 0x14083b071: sub rcx, rdx
    rcx = v8559;

    // 0x14083b078: add rcx, rax
    rcx = v8551;

    // 0x14083b089: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2818;

    // 0x14083b093: mov r11, qword ptr [rbp - 0x180]
    r11 = v2998;

    // 0x14083b09a: mov rax, r11
    rax = v8603;

    // 0x14083b0ad: mov r13, qword ptr [rbp - 0xb8]
    r13 = v7234;

    // 0x14083b0b4: or r13, qword ptr [rbp - 0xc0]
    r13 = t341;

    // 0x14083b0d0: mov dil, byte ptr [rbp - 0x88]
    rdi = t342;

    // 0x14083b0da: or r13, qword ptr [rbp - 0xd0]
    r13 = t343;

    // 0x14083b0e1: setne sil
    rsi = t344;

    // 0x14083b0f2: or sil, dil
    rsi = t345;

    // 0x14083b0f5: and sil, bl
    rsi = t346;

    // 0x14083b0f8: or r10, r8
    r10 = v8545;

    // 0x14083b0fb: movzx edx, sil
    rdx = t347;

    // 0x14083b0ff: or rdx, r10
    rdx = v8709;

    // 0x14083b102: mov rbx, r10
    rbx = v8700;

    // 0x14083b10c: imul rcx, rdx
    rcx = t348;

    // 0x14083b110: add r13, rcx
    r13 = t349;

    // 0x14083b11a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x14083b11e: lea ecx, [rsi + 0x28]
    rcx = t350;

    // 0x14083b126: and ecx, edx
    rcx = t351;

    // 0x14083b128: mov rdx, rsi
    rdx = v8754;

    // 0x14083b12b: mov r8, rsi
    r8 = v8754;

    // 0x14083b12e: shr rdx, 0x1c
    rdx = t352;

    // 0x14083b137: setb sil
    rsi = t353;

    // 0x14083b13b: add edx, esi
    rdx = t354;

    // 0x14083b13d: mov rdi, rdx
    rdi = v8798;

    // 0x14083b140: shl rdi, 0x1c
    rdi = t355;

    // 0x14083b144: or rcx, rdi
    rcx = t356;

    // 0x14083b147: shr r8, 0x38
    r8 = t357;

    // 0x14083b151: sete dl
    rdx = t358;

    // 0x14083b154: and sil, dl
    rsi = t359;

    // 0x14083b157: add sil, r8b
    rsi = t360;

    // 0x14083b15a: movzx edx, sil
    rdx = t361;

    // 0x14083b15e: shl rdx, 0x38
    rdx = t362;

    // 0x14083b16c: and rcx, rsi
    rcx = t363;

    // 0x14083b16f: or rcx, rdx
    rcx = t364;

    // 0x14083b17c: imul rdx, rcx
    rdx = t365;

    // 0x14083b180: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3011;

    // 0x14083b187: sub rdx, rsi
    rdx = t366;

    // 0x14083b18a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7275;

    // 0x14083b192: add rdx, rsi
    rdx = v8886;

    // 0x14083b195: mov rsi, rcx
    rsi = v8873;

    // 0x14083b198: sub rsi, rdx
    rsi = t367;

    // 0x14083b19b: mov r10, qword ptr [rbp - 0x18]
    r10 = v7319;

    // 0x14083b1a3: add rsi, rdx
    rsi = v8902;

    // 0x14083b1a6: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4071;

    // 0x14083b1ad: sub rdx, rsi
    rdx = t368;

    // 0x14083b1b4: add rdx, rsi
    rdx = v8926;

    // 0x14083b1be: or rax, qword ptr [rbp - 0xa0]
    rax = v3774;

    // 0x14083b1c5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3052;

    // 0x14083b1c9: sub r9, r8
    r9 = v8458;

    // 0x14083b1cc: or rax, qword ptr [rbp - 0x60]
    rax = v6887;

    // 0x14083b1de: imul rsi, rcx
    rsi = t369;

    // 0x14083b1e2: add rax, r8
    rax = v8974;

    // 0x14083b1e5: sub rsi, rax
    rsi = v8997;

    // 0x14083b1ec: sub rcx, rax
    rcx = v8873;

    // 0x14083b1ef: sub rcx, rsi
    rcx = v9021;

    // 0x14083b1f2: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4310;

    // 0x14083b1f9: sub rdx, rax
    rdx = v9037;

    // 0x14083b1fc: sub rdx, rsi
    rdx = v9039;

    // 0x14083b1ff: add rsi, rax
    rsi = v9001;

    // 0x14083b206: sub rdx, rcx
    rdx = v9047;

    // 0x14083b209: add rsi, rcx
    rsi = v9063;

    // 0x14083b217: add rsi, rdx
    rsi = v9094;

    // 0x14083b22b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2905;

    // 0x14083b254: sub rax, rcx
    rax = v9141;

    // 0x14083b264: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5784;

    // 0x14083b26b: sub rdi, rcx
    rdi = v9166;

    // 0x14083b26e: lea rax, [rcx + rsi]
    rax = v9119;

    // 0x14083b276: add rax, rdx
    rax = v9176;

    // 0x14083b279: sub rdi, rdx
    rdi = v9168;

    // 0x14083b280: add rdi, rax
    rdi = v9182;

    // 0x14083b28f: mov rax, r8
    rax = v8974;

    // 0x14083b2a4: mov rbx, r8
    rbx = v8974;

    // 0x14083b2c9: mov r10, r8
    r10 = v9317;

    // 0x14083b2d8: or rdx, r10
    rdx = v9327;

    // 0x14083b319: or rax, rdi
    rax = v9470;

    // 0x14083b31c: mov r13, qword ptr [rbp - 0x38]
    r13 = v6828;

    // 0x14083b320: mov rdx, r13
    rdx = v9484;

    // 0x14083b323: mov r10, r11
    r10 = v8603;

    // 0x14083b326: or rdx, r11
    rdx = v8603;

    // 0x14083b329: lea rcx, [r11 + r13]
    rcx = v8603;

    // 0x14083b32d: mov rsi, rcx
    rsi = v9497;

    // 0x14083b333: mov rdx, rax
    rdx = v9477;

    // 0x14083b349: add rdi, rax
    rdi = v9477;

    // 0x14083b34c: mov r15, rdi
    r15 = v9521;

    // 0x14083b34f: mov rdi, r13
    rdi = v9484;

    // 0x14083b362: mov r8, r10
    r8 = v9488;

    // 0x14083b369: mov r9, r13
    r9 = v9484;

    // 0x14083b393: sub rsi, rax
    rsi = v9617;

    // 0x14083b39a: add rcx, rsi
    rcx = v9621;

    // 0x14083b39d: add rcx, r9
    rcx = v9629;

    // 0x14083b3a4: mov rdx, r15
    rdx = v9529;

    // 0x14083b3a7: add rdx, rcx
    rdx = v9652;

    // 0x14083b3aa: sub rsi, rcx
    rsi = v9621;

    // 0x14083b3c4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3039;

    // 0x14083b3c8: add rcx, rsi
    rcx = v9706;

    // 0x14083b3da: add rdx, rcx
    rdx = v9727;

    // 0x14083b3f3: mov rcx, r10
    rcx = v9488;

    // 0x14083b3fe: mov rdx, r13
    rdx = v9484;

    // 0x14083b431: or r15, r8
    r15 = v9891;

    // 0x14083b43e: mov r8, r10
    r8 = v9488;

    // 0x14083b452: mov r14, r13
    r14 = v9484;

    // 0x14083b48c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5467;

    // 0x14083b493: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6334;

    // 0x14083b4a3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5581;

    // 0x14083b4a7: mov rdi, qword ptr [rbp - 0x168]
    rdi = v5611;

    // 0x14083b4ae: mov r12, qword ptr [rbp - 0x160]
    r12 = v5659;

    // 0x14083b500: or r15, rax
    r15 = v10189;

    // 0x14083b52b: mov r13, qword ptr [rbp - 0x70]
    r13 = v5581;

    // 0x14083b52f: mov r12, qword ptr [rbp - 0x170]
    r12 = v5686;

    // 0x14083b579: btr r15, 0x3f
    r15 = v10196;

    // 0x14083b57e: add r15, qword ptr [rbp - 0xe8]
    r15 = v9666;

    // 0x14083b590: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9727;

    // 0x14083b597: sub r15, rcx
    r15 = v10380;

    // 0x14083b59a: add r15, rax
    r15 = v10404;

    // 0x14083b59d: mov rax, qword ptr [rbp - 0x68]
    rax = v9708;

    // 0x14083b5a1: sub rax, rcx
    rax = v10429;

    // 0x14083b5a9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9742;

    // 0x14083b5b0: add rcx, r15
    rcx = v10439;

    // 0x14083b5b3: sub rax, r15
    rax = v10431;

    // 0x14083b5bb: add rax, rcx
    rax = v10445;

    // 0x14083b5c2: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7636;

    // 0x14083b5c9: mov rcx, rsi
    rcx = v10484;

    // 0x14083b5ed: add rax, rsi
    rax = v10484;

    // 0x14083b5f0: sub rdx, rsi
    rdx = v10500;

    // 0x14083b605: mov r13, qword ptr [rbp - 0x60]
    r13 = v6887;

    // 0x14083b609: or r13, qword ptr [rbp - 0x50]
    r13 = v6701;

    // 0x14083b60d: mov r8, qword ptr [rbp - 0x58]
    r8 = v3052;

    // 0x14083b619: add rcx, rdx
    rcx = v10522;

    // 0x14083b61c: sub rcx, rsi
    rcx = v10543;

    // 0x14083b63a: mov r8, qword ptr [rbp - 0x70]
    r8 = v5581;

    // 0x14083b63e: add r8, rdx
    r8 = v10575;

    // 0x14083b641: add rcx, rdx
    rcx = v10512;

    // 0x14083b644: add rax, rsi
    rax = v10539;

    // 0x14083b647: sub r8, rsi
    r8 = v10577;

    // 0x14083b64a: sub rcx, rsi
    rcx = v10585;

    // 0x14083b652: add rax, rdi
    rax = v10617;

    // 0x14083b655: sub r8, rdi
    r8 = v10601;

    // 0x14083b658: sub rcx, rdi
    rcx = v10609;

    // 0x14083b660: add rax, r8
    rax = v10645;

    // 0x14083b663: sub rcx, r8
    rcx = v10637;

    // 0x14083b66e: add rcx, rax
    rcx = v10649;

    // 0x14083b671: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10049;

    // 0x14083b69e: mov rsi, rdi
    rsi = v10677;

    // 0x14083b6af: mov r8, rdi
    r8 = v10677;

    // 0x14083b6e7: mov r10, rdi
    r10 = v10677;

    // 0x14083b6ee: mov r9, rdi
    r9 = v10677;

    // 0x14083b70a: mov r12, qword ptr [rbp - 0x188]
    r12 = v5868;

    // 0x14083b711: mov r15, qword ptr [rbp - 0x178]
    r15 = v6071;

    // 0x14083b742: mov rsi, qword ptr [rbp - 0x150]
    rsi = v7643;

    // 0x14083b749: lea rsi, [r9 + rsi + 0x4332a]
    rsi = t370;

    // 0x14083b755: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v2673;

    // 0x14083b75f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8435;

    // 0x14083b76a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8573;

    // 0x14083b772: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8735;

    // 0x14083b77d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8948;

    // 0x14083b788: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9098;

    // 0x14083b796: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9202;

    // 0x14083b7a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10465;

    // 0x14083b7e7: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3065;

    // 0x14083b7ee: sub rcx, rsi
    rcx = t371;

    // 0x14083b7f6: sub rax, rsi
    rax = t372;

    // 0x14083b7f9: lea rdx, [rcx + rsi]
    rdx = v11157;

    // 0x14083b807: imul rsi, r8
    rsi = t373;

    // 0x14083b80b: sub rax, rcx
    rax = v11171;

    // 0x14083b80e: sub rsi, rcx
    rsi = v11183;

    // 0x14083b811: mov r11, qword ptr [rbp - 0x18]
    r11 = v7319;

    // 0x14083b819: add rdx, rax
    rdx = v11179;

    // 0x14083b81c: sub rsi, rax
    rsi = v11195;

    // 0x14083b81f: mov r15, qword ptr [rbp - 0x88]
    r15 = v8718;

    // 0x14083b82a: add rsi, rdx
    rsi = v11209;

    // 0x14083b83e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2818;

    // 0x14083b855: mov r8, qword ptr [rbp - 0x108]
    r8 = v3078;

    // 0x14083b85c: xor rax, r8
    rax = t374;

    // 0x14083b85f: mov rcx, rax
    rcx = v11273;

    // 0x14083b862: imul rcx, qword ptr [rbp - 0x28]
    rcx = t375;

    // 0x14083b867: sub r8, rax
    r8 = t376;

    // 0x14083b874: imul rdx, rcx
    rdx = t377;

    // 0x14083b878: add r8, rdx
    r8 = t378;

    // 0x14083b87b: imul r13, r8
    r13 = v11300;

    // 0x14083b87f: sub rdi, rax
    rdi = t379;

    // 0x14083b882: sub rdx, r13
    rdx = t380;

    // 0x14083b885: add rdx, rdi
    rdx = t381;

    // 0x14083b89a: imul rsi, rcx
    rsi = t382;

    // 0x14083b89e: add rsi, rax
    rsi = t383;

    // 0x14083b8a1: add rsi, r13
    rsi = t384;

    // 0x14083b8a4: sub r8, r13
    r8 = t385;

    // 0x14083b8a7: add rsi, rdx
    rsi = v11354;

    // 0x14083b8aa: sub r8, rdx
    r8 = v11362;

    // 0x14083b8b1: add r8, rsi
    r8 = v11370;

    // 0x14083b8c8: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3091;

    // 0x14083b8cf: sub r8, rdx
    r8 = t386;

    // 0x14083b8dc: add rsi, r8
    rsi = t387;

    // 0x14083b8ec: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8711;

    // 0x14083b8f3: imul rsi, r15
    rsi = t388;

    // 0x14083b8f7: add r8, rsi
    r8 = t389;

    // 0x14083b90e: mov r8, qword ptr [rbp - 0x138]
    r8 = v3104;

    // 0x14083b915: sub r8, rdx
    r8 = t390;

    // 0x14083b922: add rsi, r8
    rsi = t391;

    // 0x14083b925: imul rsi, r15
    rsi = t392;

    // 0x14083b936: add r8, rsi
    r8 = t393;

    // 0x14083b949: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3117;

    // 0x14083b950: mov r8, qword ptr [rbp - 0x198]
    r8 = v5434;

    // 0x14083b957: sub rsi, r8
    rsi = t394;

    // 0x14083b960: mov r15, qword ptr [rbp - 0x30]
    r15 = v7478;

    // 0x14083b964: or rdx, r15
    rdx = v11558;

    // 0x14083b967: imul rdx, rsi
    rdx = v11548;

    // 0x14083b96b: add rdx, r8
    rdx = t395;

    // 0x14083b97f: imul rdx, rcx
    rdx = t396;

    // 0x14083b98d: imul rsi, rcx
    rsi = t397;

    // 0x14083b991: add rdx, rax
    rdx = t398;

    // 0x14083b994: add rdi, rsi
    rdi = t399;

    // 0x14083b997: sub rsi, rax
    rsi = t400;

    // 0x14083b99a: mov rax, rdi
    rax = v11617;

    // 0x14083b99d: mov r10, qword ptr [rbp - 0x50]
    r10 = v6701;

    // 0x14083b9a1: imul rax, r10
    rax = v11633;

    // 0x14083b9a5: mov r8, qword ptr [rbp - 0x130]
    r8 = v3130;

    // 0x14083b9ac: add r8, rsi
    r8 = t401;

    // 0x14083b9af: sub r8, rax
    r8 = t402;

    // 0x14083b9b7: lea rcx, [rax + r8]
    rcx = v11637;

    // 0x14083b9bb: add rdx, rcx
    rdx = t403;

    // 0x14083b9be: sub rdi, rcx
    rdi = t404;

    // 0x14083b9ce: add rcx, rsi
    rcx = t405;

    // 0x14083b9d1: sub rcx, rax
    rcx = t406;

    // 0x14083b9d4: sub rcx, r8
    rcx = v11698;

    // 0x14083b9d7: mov r12, qword ptr [rbp - 0x10]
    r12 = v7540;

    // 0x14083b9df: add rdx, rdi
    rdx = v11665;

    // 0x14083b9e2: sub rcx, rdi
    rcx = v11706;

    // 0x14083b9ef: add rax, rcx
    rax = t407;

    // 0x14083b9f6: add rax, rdx
    rax = v11720;

    // 0x14083ba0a: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6349;

    // 0x14083ba11: sub rax, rdx
    rax = t408;

    // 0x14083ba14: mov r8, qword ptr [rbp - 0x48]
    r8 = v7275;

    // 0x14083ba1c: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7370;

    // 0x14083ba23: sub rcx, rdx
    rcx = t409;

    // 0x14083ba26: sub rcx, rax
    rcx = v11789;

    // 0x14083ba29: mov rsi, rcx
    rsi = v11797;

    // 0x14083ba36: add rcx, rsi
    rcx = t410;

    // 0x14083ba39: add rdx, qword ptr [rbp - 0x140]
    rdx = t411;

    // 0x14083ba40: add rdx, rax
    rdx = v11817;

    // 0x14083ba4d: add rax, rdx
    rax = t412;

    // 0x14083ba54: add rax, rcx
    rax = v11835;

    // 0x14083ba68: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6515;

    // 0x14083ba6c: imul rax, rcx
    rax = t413;

    // 0x14083ba7a: imul rdx, rcx
    rdx = t414;

    // 0x14083ba88: add rcx, rdx
    rcx = t415;

    // 0x14083ba8b: imul rcx, r10
    rcx = v11882;

    // 0x14083ba8f: sub rdx, rcx
    rdx = t416;

    // 0x14083ba9c: add rsi, rdx
    rsi = t417;

    // 0x14083baa4: sub rdx, rsi
    rdx = v11894;

    // 0x14083baa7: add r9, rdx
    r9 = t418;

    // 0x14083baae: sub rdx, r9
    rdx = v11916;

    // 0x14083babb: add r8, rdx
    r8 = t419;

    // 0x14083bac2: sub rdx, r8
    rdx = v11936;

    // 0x14083bacf: add r10, rdx
    r10 = t420;

    // 0x14083bad6: sub rdx, r10
    rdx = v11958;

    // 0x14083bae3: add r11, rdx
    r11 = t421;

    // 0x14083baea: add rax, qword ptr [rbp - 0x128]
    rax = t422;

    // 0x14083baf1: add rax, rcx
    rax = t423;

    // 0x14083baf4: add rax, rsi
    rax = v12010;

    // 0x14083baf7: add rax, r9
    rax = v12018;

    // 0x14083bafa: add rax, r8
    rax = v12026;

    // 0x14083bafd: add rax, r10
    rax = v12034;

    // 0x14083bb00: add rax, r11
    rax = v12042;

    // 0x14083bb0d: add rcx, rax
    rcx = t424;

    // 0x14083bb10: add rcx, qword ptr [rbp - 0x58]
    rcx = t425;

    // 0x14083bb14: mov r12, r14
    r12 = v10987;

    // 0x14083bb1e: pop rbp
    rbp = v2057;

    // 0x1403c16f0: mov rsp, r12
    rsp = v12076;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11000;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11013;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11026;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11039;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11052;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11078;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10669;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11231;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11390;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11454;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11516;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11578;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11750;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12110;

    // 0x14014ff7b: mov rax, rcx
    rax = v12104;

    // 0x14014ff88: mov r10, rsi
    r10 = v12238;

    // 0x14014ff8b: imul r10, r8
    r10 = t426;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12246;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t427;

    // 0x14014ff96: mov rcx, r10
    rcx = v12246;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t428;

    // 0x14014ff9d: shr rbx, cl
    rbx = t429;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12160;

    // 0x14014ffa3: xor rbx, r10
    rbx = t430;

    // 0x14014ffa6: imul rbx, r8
    rbx = t431;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t432;

    // 0x14014ffad: shl rax, 0x30
    rax = t433;

    // 0x14014ffb1: or rax, r9
    rax = v12295;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t434;

    // 0x14014ffc9: neg rcx
    rcx = t435;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t436;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t437;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t438;

    // 0x14014fff8: imul rdx, rbx
    rdx = t439;

    // 0x140150003: sub r9, rdx
    r9 = t440;

    // 0x140150006: mov rdx, rax
    rdx = v12302;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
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
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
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
    *(uint8_t*)0x7fff001fee97 = t455;
    *(uint8_t*)0x7fff001fee96 = t456;
    *(uint8_t*)0x7fff001fee95 = t457;
    *(uint8_t*)0x7fff001fee94 = t458;
    *(uint8_t*)0x7fff001fee93 = t459;
    *(uint8_t*)0x7fff001fee92 = t460;
    *(uint8_t*)0x7fff001fee91 = t461;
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
    *(uint8_t*)0x7fff001feecf = t462;
    *(uint8_t*)0x7fff001feece = t463;
    *(uint8_t*)0x7fff001feecd = t464;
    *(uint8_t*)0x7fff001feecc = t465;
    *(uint8_t*)0x7fff001feecb = t466;
    *(uint8_t*)0x7fff001feeca = t467;
    *(uint8_t*)0x7fff001feec9 = t468;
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
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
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
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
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
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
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
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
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
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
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

    // 0x140470b7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429045e4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429045f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140839e8e: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140839e9d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xa1;
    *(uint8_t*)0x7fff001fecf6 = 0xef;
    *(uint8_t*)0x7fff001fecf5 = 0xb7;
    *(uint8_t*)0x7fff001fecf4 = 0xa3;
    *(uint8_t*)0x7fff001fecf3 = 0xd5;
    *(uint8_t*)0x7fff001fecf2 = 0x8d;
    *(uint8_t*)0x7fff001fecf1 = 0x9;
    *(uint64_t*)0x7fff001fecf0 = v2792;

    // 0x140839ea9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140839ecc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xab0d8a907e8109df;

    // 0x140839ecf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140839edf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xab0d8a907e8109e0;

    // 0x140839ee9: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2860;

    // 0x140839ef9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd821c82023ec4af8;

    // 0x140839f00: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x140839f16: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd821c82023ec4af7;

    // 0x140839f3f: mov ecx, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x140839f57: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t533;
    *(uint8_t*)0x7fff001fedbe = t534;
    *(uint8_t*)0x7fff001fedbd = t535;
    *(uint8_t*)0x7fff001fedbc = t536;
    *(uint8_t*)0x7fff001fedbb = t537;
    *(uint8_t*)0x7fff001fedba = t538;
    *(uint8_t*)0x7fff001fedb9 = t539;
    *(uint64_t*)0x7fff001fedb8 = v2985;

    // 0x140839f60: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v2998;

    // 0x140839f6c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t540;
    *(uint8_t*)0x7fff001fed9e = t541;
    *(uint8_t*)0x7fff001fed9d = t542;
    *(uint8_t*)0x7fff001fed9c = t543;
    *(uint8_t*)0x7fff001fed9b = t544;
    *(uint8_t*)0x7fff001fed9a = t545;
    *(uint8_t*)0x7fff001fed99 = t546;
    *(uint64_t*)0x7fff001fed98 = v3011;

    // 0x140839f83: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v3026;

    // 0x140839f92: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t547;
    *(uint8_t*)0x7fff001fedce = t548;
    *(uint8_t*)0x7fff001fedcd = t549;
    *(uint8_t*)0x7fff001fedcc = t550;
    *(uint8_t*)0x7fff001fedcb = t551;
    *(uint8_t*)0x7fff001fedca = t552;
    *(uint8_t*)0x7fff001fedc9 = t553;
    *(uint64_t*)0x7fff001fedc8 = v3039;

    // 0x140839f9e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3052;

    // 0x140839faa: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t554;
    *(uint8_t*)0x7fff001fed16 = t555;
    *(uint8_t*)0x7fff001fed15 = t556;
    *(uint8_t*)0x7fff001fed14 = t557;
    *(uint8_t*)0x7fff001fed13 = t558;
    *(uint8_t*)0x7fff001fed12 = t559;
    *(uint8_t*)0x7fff001fed11 = t560;
    *(uint64_t*)0x7fff001fed10 = v3065;

    // 0x140839fb9: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t561;
    *(uint8_t*)0x7fff001fed2e = t562;
    *(uint8_t*)0x7fff001fed2d = t563;
    *(uint8_t*)0x7fff001fed2c = t564;
    *(uint8_t*)0x7fff001fed2b = t565;
    *(uint8_t*)0x7fff001fed2a = t566;
    *(uint8_t*)0x7fff001fed29 = t567;
    *(uint64_t*)0x7fff001fed28 = v3078;

    // 0x140839fc8: mov qword ptr [rbp - 0x1a8], r15
    *(uint8_t*)0x7fff001fec8f = t568;
    *(uint8_t*)0x7fff001fec8e = t569;
    *(uint8_t*)0x7fff001fec8d = t570;
    *(uint8_t*)0x7fff001fec8c = t571;
    *(uint8_t*)0x7fff001fec8b = t572;
    *(uint8_t*)0x7fff001fec8a = t573;
    *(uint8_t*)0x7fff001fec89 = t574;
    *(uint64_t*)0x7fff001fec88 = v3091;

    // 0x140839fd7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t575;
    *(uint8_t*)0x7fff001fecfe = t576;
    *(uint8_t*)0x7fff001fecfd = t577;
    *(uint8_t*)0x7fff001fecfc = t578;
    *(uint8_t*)0x7fff001fecfb = t579;
    *(uint8_t*)0x7fff001fecfa = t580;
    *(uint8_t*)0x7fff001fecf9 = t581;
    *(uint64_t*)0x7fff001fecf8 = v3104;

    // 0x140839fe6: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = t582;
    *(uint8_t*)0x7fff001fec86 = t583;
    *(uint8_t*)0x7fff001fec85 = t584;
    *(uint8_t*)0x7fff001fec84 = t585;
    *(uint8_t*)0x7fff001fec83 = t586;
    *(uint8_t*)0x7fff001fec82 = t587;
    *(uint8_t*)0x7fff001fec81 = t588;
    *(uint64_t*)0x7fff001fec80 = v3117;

    // 0x140839ff5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t589;
    *(uint8_t*)0x7fff001fed06 = t590;
    *(uint8_t*)0x7fff001fed05 = t591;
    *(uint8_t*)0x7fff001fed04 = t592;
    *(uint8_t*)0x7fff001fed03 = t593;
    *(uint8_t*)0x7fff001fed02 = t594;
    *(uint8_t*)0x7fff001fed01 = t595;
    *(uint64_t*)0x7fff001fed00 = v3130;

    // 0x14083a006: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed87 = t561;
    *(uint8_t*)0x7fff001fed86 = t562;
    *(uint8_t*)0x7fff001fed85 = t563;
    *(uint8_t*)0x7fff001fed84 = t564;
    *(uint8_t*)0x7fff001fed83 = t565;
    *(uint8_t*)0x7fff001fed82 = t566;
    *(uint8_t*)0x7fff001fed81 = t567;
    *(uint64_t*)0x7fff001fed80 = v3078;

    // 0x14083a03e: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed87 = t540;
    *(uint8_t*)0x7fff001fed86 = t541;
    *(uint8_t*)0x7fff001fed85 = t542;
    *(uint8_t*)0x7fff001fed84 = t543;
    *(uint8_t*)0x7fff001fed83 = t544;
    *(uint8_t*)0x7fff001fed82 = t545;
    *(uint8_t*)0x7fff001fed81 = t546;
    *(uint64_t*)0x7fff001fed80 = v3011;

    // 0x14083a076: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fed87 = t554;
    *(uint8_t*)0x7fff001fed86 = t555;
    *(uint8_t*)0x7fff001fed85 = t556;
    *(uint8_t*)0x7fff001fed84 = t557;
    *(uint8_t*)0x7fff001fed83 = t558;
    *(uint8_t*)0x7fff001fed82 = t559;
    *(uint8_t*)0x7fff001fed81 = t560;
    *(uint64_t*)0x7fff001fed80 = v3065;

    // 0x14083a0ae: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fed80 = v2998;

    // 0x14083a0e6: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fed87 = t596;
    *(uint8_t*)0x7fff001fed86 = t597;
    *(uint8_t*)0x7fff001fed85 = t598;
    *(uint8_t*)0x7fff001fed84 = t599;
    *(uint8_t*)0x7fff001fed83 = t600;
    *(uint8_t*)0x7fff001fed82 = t601;
    *(uint8_t*)0x7fff001fed81 = t602;
    *(uint64_t*)0x7fff001fed80 = v3024;

    // 0x14083a0ed: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t596;
    *(uint8_t*)0x7fff001feda6 = t597;
    *(uint8_t*)0x7fff001feda5 = t598;
    *(uint8_t*)0x7fff001feda4 = t599;
    *(uint8_t*)0x7fff001feda3 = t600;
    *(uint8_t*)0x7fff001feda2 = t601;
    *(uint8_t*)0x7fff001feda1 = t602;
    *(uint64_t*)0x7fff001feda0 = v3024;

    // 0x14083a128: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fed87 = t582;
    *(uint8_t*)0x7fff001fed86 = t583;
    *(uint8_t*)0x7fff001fed85 = t584;
    *(uint8_t*)0x7fff001fed84 = t585;
    *(uint8_t*)0x7fff001fed83 = t586;
    *(uint8_t*)0x7fff001fed82 = t587;
    *(uint8_t*)0x7fff001fed81 = t588;
    *(uint64_t*)0x7fff001fed80 = v3117;

    // 0x14083a160: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed87 = t568;
    *(uint8_t*)0x7fff001fed86 = t569;
    *(uint8_t*)0x7fff001fed85 = t570;
    *(uint8_t*)0x7fff001fed84 = t571;
    *(uint8_t*)0x7fff001fed83 = t572;
    *(uint8_t*)0x7fff001fed82 = t573;
    *(uint8_t*)0x7fff001fed81 = t574;
    *(uint64_t*)0x7fff001fed80 = v3091;

    // 0x14083a19f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed87 = t603;
    *(uint8_t*)0x7fff001fed86 = t604;
    *(uint8_t*)0x7fff001fed85 = t605;
    *(uint8_t*)0x7fff001fed84 = t606;
    *(uint8_t*)0x7fff001fed83 = t607;
    *(uint8_t*)0x7fff001fed82 = t608;
    *(uint8_t*)0x7fff001fed81 = t609;
    *(uint64_t*)0x7fff001fed80 = v3592;

    // 0x14083a1b3: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2925;

    // 0x14083a1cb: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x14083a1e3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed87 = t610;
    *(uint8_t*)0x7fff001fed86 = t611;
    *(uint8_t*)0x7fff001fed85 = t612;
    *(uint8_t*)0x7fff001fed84 = t613;
    *(uint8_t*)0x7fff001fed83 = t614;
    *(uint8_t*)0x7fff001fed82 = t615;
    *(uint8_t*)0x7fff001fed81 = t616;
    *(uint64_t*)0x7fff001fed80 = v3678;

    // 0x14083a20b: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2905;

    // 0x14083a232: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x27205d349f8d1ad5;

    // 0x14083a238: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3774;

    // 0x14083a24b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x27205d349f8d1ad6;

    // 0x14083a251: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xa3;
    *(uint8_t*)0x7fff001fed8e = 0x7e;
    *(uint8_t*)0x7fff001fed8d = 0x9;
    *(uint8_t*)0x7fff001fed8c = 0x4e;
    *(uint8_t*)0x7fff001fed8b = 0x2e;
    *(uint8_t*)0x7fff001fed8a = 0x31;
    *(uint8_t*)0x7fff001fed89 = 0x80;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x14083a25e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3817;

    // 0x14083a287: cmp rax, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x14083a28a: adc edx, 0
    *(bytes<0>*)<sym> = t618;

    // 0x14083a2a5: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v3909;

    // 0x14083a2fe: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4017;

    // 0x14083a31b: lea r13d, [rax + 0x10]
    *(bytes<0>*)<sym> = t619;

    // 0x14083a324: and r13d, ebx
    *(bytes<0>*)<sym> = t620;

    // 0x14083a333: cmp r13d, 0x10
    *(bytes<0>*)<sym> = t621;

    // 0x14083a33a: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t622;

    // 0x14083a353: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t623;

    // 0x14083a35d: and esi, eax
    *(bytes<0>*)<sym> = t624;

    // 0x14083a35f: add esi, edi
    *(bytes<0>*)<sym> = t625;

    // 0x14083a364: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t626;
    *(uint8_t*)0x7fff001fee16 = t627;
    *(uint8_t*)0x7fff001fee15 = t628;
    *(uint8_t*)0x7fff001fee14 = t629;
    *(uint8_t*)0x7fff001fee13 = t630;
    *(uint8_t*)0x7fff001fee12 = t631;
    *(uint8_t*)0x7fff001fee11 = t632;
    *(uint64_t*)0x7fff001fee10 = v4125;

    // 0x14083a368: or edx, esi
    *(bytes<0>*)<sym> = t633;

    // 0x14083a37e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = v3681;
    *(uint8_t*)0x7fff001fed26 = v3682;
    *(uint8_t*)0x7fff001fed25 = v3683;
    *(uint8_t*)0x7fff001fed24 = v3684;
    *(uint8_t*)0x7fff001fed23 = v3685;
    *(uint8_t*)0x7fff001fed22 = v3686;
    *(uint8_t*)0x7fff001fed21 = v3687;
    *(uint64_t*)0x7fff001fed20 = v4071;

    // 0x14083a38c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t634;
    *(uint8_t*)0x7fff001fee06 = t635;
    *(uint8_t*)0x7fff001fee05 = t636;
    *(uint8_t*)0x7fff001fee04 = t637;
    *(uint8_t*)0x7fff001fee03 = t638;
    *(uint8_t*)0x7fff001fee02 = t639;
    *(uint8_t*)0x7fff001fee01 = t640;
    *(uint64_t*)0x7fff001fee00 = v4217;

    // 0x14083a390: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t641;

    // 0x14083a39e: movzx eax, al
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x14083a3b7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t644;
    *(uint8_t*)0x7fff001fedc6 = t645;
    *(uint8_t*)0x7fff001fedc5 = t646;
    *(uint8_t*)0x7fff001fedc4 = t647;
    *(uint8_t*)0x7fff001fedc3 = t648;
    *(uint8_t*)0x7fff001fedc2 = t649;
    *(uint8_t*)0x7fff001fedc1 = t650;
    *(uint64_t*)0x7fff001fedc0 = v4281;

    // 0x14083a3cc: sub r8d, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x14083a3cf: mov edx, r14d
    *(bytes<0>*)<sym> = t652;

    // 0x14083a3d2: neg edx
    *(bytes<0>*)<sym> = t653;

    // 0x14083a3d4: and edx, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x14083a3d6: and r8d, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x14083a3e3: test edx, edx
    *(bytes<0>*)<sym> = v4335;

    // 0x14083a3e9: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x14083a3f3: cmp edx, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x14083a3fa: add eax, r10d
    *(bytes<0>*)<sym> = t657;

    // 0x14083a3fd: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x14083a401: sub ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x14083a403: add ecx, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x14083a40f: neg eax
    *(bytes<0>*)<sym> = t661;

    // 0x14083a411: and eax, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x14083a413: and edx, ebx
    *(bytes<0>*)<sym> = t663;

    // 0x14083a418: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t664;
    *(uint8_t*)0x7fff001fed4e = t665;
    *(uint8_t*)0x7fff001fed4d = t666;
    *(uint8_t*)0x7fff001fed4c = t667;
    *(uint8_t*)0x7fff001fed4b = t668;
    *(uint8_t*)0x7fff001fed4a = t669;
    *(uint8_t*)0x7fff001fed49 = t670;
    *(uint64_t*)0x7fff001fed48 = v4310;

    // 0x14083a425: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t671;

    // 0x14083a42e: mov esi, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x14083a430: and esi, r12d
    *(bytes<0>*)<sym> = t673;

    // 0x14083a436: cmp eax, edx
    *(bytes<0>*)<sym> = t674;

    // 0x14083a43c: or esi, r11d
    *(bytes<0>*)<sym> = t675;

    // 0x14083a443: test eax, eax
    *(bytes<0>*)<sym> = v4459;

    // 0x14083a44b: mov eax, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x14083a44d: and eax, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x14083a450: or eax, edx
    *(bytes<0>*)<sym> = t678;

    // 0x14083a452: add eax, edi
    *(bytes<0>*)<sym> = t679;

    // 0x14083a454: mov r9d, r15d
    *(bytes<0>*)<sym> = t680;

    // 0x14083a457: sub r9d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x14083a45a: add r9d, esi
    *(bytes<0>*)<sym> = t682;

    // 0x14083a478: xor r14d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t683;

    // 0x14083a481: neg eax
    *(bytes<0>*)<sym> = t684;

    // 0x14083a488: and eax, ecx
    *(bytes<0>*)<sym> = t685;

    // 0x14083a48a: and edi, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x14083a48c: test eax, eax
    *(bytes<0>*)<sym> = v4686;

    // 0x14083a49e: cmp eax, edi
    *(bytes<0>*)<sym> = t687;

    // 0x14083a4a9: add esi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t688;

    // 0x14083a4ac: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t689;

    // 0x14083a4bd: movzx eax, cl
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x14083a544: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t692;
    *(uint8_t*)0x7fff001fedb6 = t693;
    *(uint8_t*)0x7fff001fedb5 = t694;
    *(uint8_t*)0x7fff001fedb4 = t695;
    *(uint8_t*)0x7fff001fedb3 = t696;
    *(uint8_t*)0x7fff001fedb2 = t697;
    *(uint8_t*)0x7fff001fedb1 = t698;
    *(uint64_t*)0x7fff001fedb0 = v4811;

    // 0x14083a56a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t699;
    *(uint8_t*)0x7fff001fed56 = t700;
    *(uint8_t*)0x7fff001fed55 = t701;
    *(uint8_t*)0x7fff001fed54 = t702;
    *(uint8_t*)0x7fff001fed53 = t703;
    *(uint8_t*)0x7fff001fed52 = t704;
    *(uint8_t*)0x7fff001fed51 = t705;
    *(uint64_t*)0x7fff001fed50 = v4927;

    // 0x14083a5bc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t706;

    // 0x14083a5c9: and r12d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x14083a67c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5296;

    // 0x14083a6fb: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = v3681;
    *(uint8_t*)0x7fff001fec9e = v3682;
    *(uint8_t*)0x7fff001fec9d = v3683;
    *(uint8_t*)0x7fff001fec9c = v3684;
    *(uint8_t*)0x7fff001fec9b = v3685;
    *(uint8_t*)0x7fff001fec9a = v3686;
    *(uint8_t*)0x7fff001fec99 = v3687;
    *(uint64_t*)0x7fff001fec98 = v5434;

    // 0x14083a70f: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint64_t*)0x7fff001fed40 = v5467;

    // 0x14083a72a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t708;
    *(uint8_t*)0x7fff001fee06 = t709;
    *(uint8_t*)0x7fff001fee05 = t710;
    *(uint8_t*)0x7fff001fee04 = t711;
    *(uint8_t*)0x7fff001fee03 = t712;
    *(uint8_t*)0x7fff001fee02 = t713;
    *(uint8_t*)0x7fff001fee01 = t714;
    *(uint64_t*)0x7fff001fee00 = v5114;

    // 0x14083a731: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t715;
    *(uint8_t*)0x7fff001fee16 = t716;
    *(uint8_t*)0x7fff001fee15 = t717;
    *(uint8_t*)0x7fff001fee14 = t718;
    *(uint8_t*)0x7fff001fee13 = t719;
    *(uint8_t*)0x7fff001fee12 = t720;
    *(uint8_t*)0x7fff001fee11 = t721;
    *(uint64_t*)0x7fff001fee10 = v5519;

    // 0x14083a770: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x40;
    *(uint8_t*)0x7fff001fedc6 = 0x39;
    *(uint8_t*)0x7fff001fedc5 = 0x8d;
    *(uint8_t*)0x7fff001fedc4 = 0xd4;
    *(uint8_t*)0x7fff001fedc3 = 0x31;
    *(uint8_t*)0x7fff001fedc2 = 0x4;
    *(uint8_t*)0x7fff001fedc1 = 0xd3;
    *(uint64_t*)0x7fff001fedc0 = v5581;

    // 0x14083a78e: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0xc0;
    *(uint8_t*)0x7fff001fecce = 0x49;
    *(uint8_t*)0x7fff001feccd = 0xa;
    *(uint8_t*)0x7fff001feccc = 0x95;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xd1;
    *(uint8_t*)0x7fff001fecc9 = 0xf2;
    *(uint64_t*)0x7fff001fecc8 = v5611;

    // 0x14083a7ba: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0xbf;
    *(uint8_t*)0x7fff001fecd6 = 0xc6;
    *(uint8_t*)0x7fff001fecd5 = 0xf2;
    *(uint8_t*)0x7fff001fecd4 = 0x2a;
    *(uint8_t*)0x7fff001fecd3 = 0xcf;
    *(uint8_t*)0x7fff001fecd2 = 0x1b;
    *(uint8_t*)0x7fff001fecd1 = 0x19;
    *(uint64_t*)0x7fff001fecd0 = v5659;

    // 0x14083a7cb: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xff;
    *(uint8_t*)0x7fff001fecc6 = 0xb0;
    *(uint8_t*)0x7fff001fecc5 = 0x9f;
    *(uint8_t*)0x7fff001fecc4 = 0x5d;
    *(uint8_t*)0x7fff001fecc3 = 0x4e;
    *(uint8_t*)0x7fff001fecc2 = 0x87;
    *(uint8_t*)0x7fff001fecc1 = 0xe9;
    *(uint64_t*)0x7fff001fecc0 = v5686;

    // 0x14083a831: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5784;

    // 0x14083a870: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x15;
    *(uint8_t*)0x7fff001fecae = 0xb5;
    *(uint8_t*)0x7fff001fecad = 0xa7;
    *(uint8_t*)0x7fff001fecac = 0xe4;
    *(uint8_t*)0x7fff001fecab = 0xad;
    *(uint8_t*)0x7fff001fecaa = 0xef;
    *(uint8_t*)0x7fff001feca9 = 0x8c;
    *(uint64_t*)0x7fff001feca8 = v5868;

    // 0x14083a921: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x14;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint64_t*)0x7fff001fecb8 = v6071;

    // 0x14083aa0d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6334;

    // 0x14083aa14: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t722;
    *(uint8_t*)0x7fff001feca6 = t723;
    *(uint8_t*)0x7fff001feca5 = t724;
    *(uint8_t*)0x7fff001feca4 = t725;
    *(uint8_t*)0x7fff001feca3 = t726;
    *(uint8_t*)0x7fff001feca2 = t727;
    *(uint8_t*)0x7fff001feca1 = t728;
    *(uint64_t*)0x7fff001feca0 = v6349;

    // 0x14083aa6c: cmp r9, rax
    *(bytes<0>*)<sym> = t729;

    // 0x14083aa9e: and r9d, edi
    *(bytes<0>*)<sym> = t730;

    // 0x14083aaa4: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t731;
    *(uint8_t*)0x7fff001fee0e = t732;
    *(uint8_t*)0x7fff001fee0d = t733;
    *(uint8_t*)0x7fff001fee0c = t734;
    *(uint8_t*)0x7fff001fee0b = t735;
    *(uint8_t*)0x7fff001fee0a = t736;
    *(uint8_t*)0x7fff001fee09 = t737;
    *(uint64_t*)0x7fff001fee08 = v6515;

    // 0x14083ab40: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6701;

    // 0x14083ab99: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x94699883eb04afae;

    // 0x14083abae: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6828;

    // 0x14083abe4: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6887;

    // 0x14083aca0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t738;
    *(uint8_t*)0x7fff001fed66 = t739;
    *(uint8_t*)0x7fff001fed65 = t740;
    *(uint8_t*)0x7fff001fed64 = t741;
    *(uint8_t*)0x7fff001fed63 = t742;
    *(uint8_t*)0x7fff001fed62 = t743;
    *(uint8_t*)0x7fff001fed61 = t744;
    *(uint64_t*)0x7fff001fed60 = v7114;

    // 0x14083ace6: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t745;
    *(uint8_t*)0x7fff001fed76 = t746;
    *(uint8_t*)0x7fff001fed75 = t747;
    *(uint8_t*)0x7fff001fed74 = t748;
    *(uint8_t*)0x7fff001fed73 = t749;
    *(uint8_t*)0x7fff001fed72 = t750;
    *(uint8_t*)0x7fff001fed71 = t751;
    *(uint64_t*)0x7fff001fed70 = v7194;

    // 0x14083ad07: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t752;
    *(uint8_t*)0x7fff001fed7e = t753;
    *(uint8_t*)0x7fff001fed7d = t754;
    *(uint8_t*)0x7fff001fed7c = t755;
    *(uint8_t*)0x7fff001fed7b = t756;
    *(uint8_t*)0x7fff001fed7a = t757;
    *(uint8_t*)0x7fff001fed79 = t758;
    *(uint64_t*)0x7fff001fed78 = v7234;

    // 0x14083ad2c: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7275;

    // 0x14083ad72: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t759;
    *(uint8_t*)0x7fff001fecde = t760;
    *(uint8_t*)0x7fff001fecdd = t761;
    *(uint8_t*)0x7fff001fecdc = t762;
    *(uint8_t*)0x7fff001fecdb = t763;
    *(uint8_t*)0x7fff001fecda = t764;
    *(uint8_t*)0x7fff001fecd9 = t765;
    *(uint64_t*)0x7fff001fecd8 = v7370;

    // 0x14083adce: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7478;

    // 0x14083add9: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7319;

    // 0x14083adfb: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7540;

    // 0x14083ae35: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t766;
    *(uint8_t*)0x7fff001fece6 = t767;
    *(uint8_t*)0x7fff001fece5 = t768;
    *(uint8_t*)0x7fff001fece4 = t769;
    *(uint8_t*)0x7fff001fece3 = t770;
    *(uint8_t*)0x7fff001fece2 = t771;
    *(uint8_t*)0x7fff001fece1 = t772;
    *(uint64_t*)0x7fff001fece0 = v7643;

    // 0x14083ae46: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7636;

    // 0x14083ae83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7753;

    // 0x14083ae8e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7771;

    // 0x14083aeb5: mov eax, edx
    *(bytes<0>*)<sym> = t773;

    // 0x14083aebc: and eax, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x14083aebe: mov ecx, edx
    *(bytes<0>*)<sym> = t773;

    // 0x14083aec0: and ecx, 0xd1f18
    *(bytes<0>*)<sym> = t775;

    // 0x14083aec6: add ecx, ecx
    *(bytes<0>*)<sym> = t776;

    // 0x14083aec8: lea esi, [rdx + 0x1d1f18]
    *(bytes<0>*)<sym> = t777;

    // 0x14083aece: and esi, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x14083aed0: neg ecx
    *(bytes<0>*)<sym> = t779;

    // 0x14083aed2: add ecx, edx
    *(bytes<0>*)<sym> = t780;

    // 0x14083aed4: add ecx, 0x1d1f18
    *(bytes<0>*)<sym> = t781;

    // 0x14083aeda: and ecx, ebx
    *(bytes<0>*)<sym> = t782;

    // 0x14083aee3: mov r11d, r9d
    *(bytes<0>*)<sym> = t783;

    // 0x14083aee6: and r11d, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x14083aef3: and r12d, 0x1f72dd
    *(bytes<0>*)<sym> = t785;

    // 0x14083aefc: cmp ecx, esi
    *(bytes<0>*)<sym> = t786;

    // 0x14083af02: cmp esi, eax
    *(bytes<0>*)<sym> = t787;

    // 0x14083af04: adc r9d, 0x1fb96e
    *(bytes<0>*)<sym> = t788;

    // 0x14083af0e: sub eax, r12d
    *(bytes<0>*)<sym> = t789;

    // 0x14083af11: sub eax, edi
    *(bytes<0>*)<sym> = t790;

    // 0x14083af22: and r14d, edx
    *(bytes<0>*)<sym> = t791;

    // 0x14083af2c: mov ebx, esi
    *(bytes<0>*)<sym> = t792;

    // 0x14083af2e: and ebx, edx
    *(bytes<0>*)<sym> = t793;

    // 0x14083af30: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = t794;
    *(uint8_t*)0x7fff001fed6a = t795;
    *(uint8_t*)0x7fff001fed69 = t796;
    *(uint32_t*)0x7fff001fed68 = v8057;

    // 0x14083af3a: and r8d, 0x1c64e5
    *(bytes<0>*)<sym> = t797;

    // 0x14083af41: and r9d, edx
    *(bytes<0>*)<sym> = t798;

    // 0x14083af4b: cmp r14d, r9d
    *(bytes<0>*)<sym> = t799;

    // 0x14083af51: add r12d, edi
    *(bytes<0>*)<sym> = t800;

    // 0x14083af54: neg r12d
    *(bytes<0>*)<sym> = t801;

    // 0x14083af59: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t802;

    // 0x14083af63: mov r12d, edx
    *(bytes<0>*)<sym> = t803;

    // 0x14083af66: and r12d, edi
    *(bytes<0>*)<sym> = t804;

    // 0x14083af69: or r12d, ebx
    *(bytes<0>*)<sym> = t805;

    // 0x14083af6c: cmp r9d, r11d
    *(bytes<0>*)<sym> = t806;

    // 0x14083af6f: adc esi, 0x1e3272
    *(bytes<0>*)<sym> = t807;

    // 0x14083af78: sub r11d, r8d
    *(bytes<0>*)<sym> = t808;

    // 0x14083af7b: sub r11d, r12d
    *(bytes<0>*)<sym> = t809;

    // 0x14083afa3: xor r11d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t810;

    // 0x14083afb1: and r9d, eax
    *(bytes<0>*)<sym> = t811;

    // 0x14083afb4: and esi, eax
    *(bytes<0>*)<sym> = t812;

    // 0x14083afb6: cmp dword ptr [rbp - 0xc8], esi
    *(bytes<0>*)<sym> = t813;

    // 0x14083afc8: add r12d, r8d
    *(bytes<0>*)<sym> = t814;

    // 0x14083afcb: neg r12d
    *(bytes<0>*)<sym> = t815;

    // 0x14083afce: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t816;

    // 0x14083afda: cmp r9d, esi
    *(bytes<0>*)<sym> = t817;

    // 0x14083afe5: movzx eax, dl
    *(bytes<0>*)<sym> = t818;
    *(bytes<0>*)<sym> = t819;

    // 0x14083b00e: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t820;
    *(uint8_t*)0x7fff001fed6e = t821;
    *(uint8_t*)0x7fff001fed6d = t822;
    *(uint8_t*)0x7fff001fed6c = t823;
    *(uint8_t*)0x7fff001fed6b = t824;
    *(uint8_t*)0x7fff001fed6a = t825;
    *(uint8_t*)0x7fff001fed69 = t826;
    *(uint64_t*)0x7fff001fed68 = v8435;

    // 0x14083b07b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t827;
    *(uint8_t*)0x7fff001fedbe = t828;
    *(uint8_t*)0x7fff001fedbd = t829;
    *(uint8_t*)0x7fff001fedbc = t830;
    *(uint8_t*)0x7fff001fedbb = t831;
    *(uint8_t*)0x7fff001fedba = t832;
    *(uint8_t*)0x7fff001fedb9 = t833;
    *(uint64_t*)0x7fff001fedb8 = v8573;

    // 0x14083b0c2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8634;

    // 0x14083b0fb: movzx edx, sil
    *(bytes<0>*)<sym> = t834;
    *(bytes<0>*)<sym> = t835;

    // 0x14083b105: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t836;
    *(uint8_t*)0x7fff001fed66 = t837;
    *(uint8_t*)0x7fff001fed65 = t838;
    *(uint8_t*)0x7fff001fed64 = t839;
    *(uint8_t*)0x7fff001fed63 = t840;
    *(uint8_t*)0x7fff001fed62 = t841;
    *(uint8_t*)0x7fff001fed61 = t842;
    *(uint64_t*)0x7fff001fed60 = v8711;

    // 0x14083b113: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t843;
    *(uint8_t*)0x7fff001fed76 = t844;
    *(uint8_t*)0x7fff001fed75 = t845;
    *(uint8_t*)0x7fff001fed74 = t846;
    *(uint8_t*)0x7fff001fed73 = t847;
    *(uint8_t*)0x7fff001fed72 = t848;
    *(uint8_t*)0x7fff001fed71 = t849;
    *(uint64_t*)0x7fff001fed70 = v8735;

    // 0x14083b11e: lea ecx, [rsi + 0x28]
    *(bytes<0>*)<sym> = t850;

    // 0x14083b126: and ecx, edx
    *(bytes<0>*)<sym> = t851;

    // 0x14083b134: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t852;

    // 0x14083b13b: add edx, esi
    *(bytes<0>*)<sym> = t853;

    // 0x14083b14b: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t854;

    // 0x14083b15a: movzx edx, sil
    *(bytes<0>*)<sym> = t855;
    *(bytes<0>*)<sym> = t856;

    // 0x14083b1b7: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t857;
    *(uint8_t*)0x7fff001fed26 = t858;
    *(uint8_t*)0x7fff001fed25 = t859;
    *(uint8_t*)0x7fff001fed24 = t860;
    *(uint8_t*)0x7fff001fed23 = t861;
    *(uint8_t*)0x7fff001fed22 = t862;
    *(uint8_t*)0x7fff001fed21 = t863;
    *(uint64_t*)0x7fff001fed20 = v8948;

    // 0x14083b20c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8718;

    // 0x14083b21a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9098;

    // 0x14083b283: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v9202;

    // 0x14083b2ac: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b2b4: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x14083b2e0: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b2ea: cmp esi, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b2fe: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffffffe1;

    // 0x14083b376: cmp rsi, rdi
    *(bytes<0>*)<sym> = v9542;

    // 0x14083b37f: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9542;

    // 0x14083b3ad: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9666;

    // 0x14083b3cb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t864;
    *(uint8_t*)0x7fff001fedce = t865;
    *(uint8_t*)0x7fff001fedcd = t866;
    *(uint8_t*)0x7fff001fedcc = t867;
    *(uint8_t*)0x7fff001fedcb = t868;
    *(uint8_t*)0x7fff001fedca = t869;
    *(uint8_t*)0x7fff001fedc9 = t870;
    *(uint64_t*)0x7fff001fedc8 = v9708;

    // 0x14083b3d3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9727;

    // 0x14083b3dd: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9742;

    // 0x14083b40d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b414: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x14083b41b: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14083b44b: mov dword ptr [rbp - 0xb8], r9d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x18;

    // 0x14083b463: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b46c: mov dword ptr [rbp - 0x114], ebx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x14083b476: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b489: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b49b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10049;

    // 0x14083b4b5: mov qword ptr [r12 + rsi], rdi
    *(uint64_t*)0x7fff001fed80 = v10066;

    // 0x14083b4c2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b4f5: mov dword ptr [rbp - 0xf0], r12d
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x14083b517: cmp dword ptr [rbp - 0xb8], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b536: mov qword ptr [rax + r12], r13
    *(uint8_t*)0x7fff001fed87 = 0x40;
    *(uint8_t*)0x7fff001fed86 = 0x39;
    *(uint8_t*)0x7fff001fed85 = 0x8d;
    *(uint8_t*)0x7fff001fed84 = 0xd4;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0xd3;
    *(uint64_t*)0x7fff001fed80 = v10254;

    // 0x14083b546: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b558: cmp dword ptr [rbp - 0xf0], esi
    *(bytes<0>*)<sym> = 0xffffffe8;

    // 0x14083b56d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fffe8;

    // 0x14083b5be: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10465;

    // 0x14083b6bf: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b6c5: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xdd55390;

    // 0x14083b6f9: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b718: mov qword ptr [r14 + r12], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10903;

    // 0x14083b722: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14083b736: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x6fcf419;

    // 0x14083b751: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t871;
    *(uint8_t*)0x7fff001fedde = t872;
    *(uint8_t*)0x7fff001feddd = t873;
    *(uint8_t*)0x7fff001feddc = t874;
    *(uint8_t*)0x7fff001feddb = t875;
    *(uint8_t*)0x7fff001fedda = t876;
    *(uint8_t*)0x7fff001fedd9 = t877;
    *(uint64_t*)0x7fff001fedd8 = v10974;

    // 0x14083b75c: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee47 = t871;
    *(uint8_t*)0x7fff001fee46 = t872;
    *(uint8_t*)0x7fff001fee45 = t873;
    *(uint8_t*)0x7fff001fee44 = t874;
    *(uint8_t*)0x7fff001fee43 = t875;
    *(uint8_t*)0x7fff001fee42 = t876;
    *(uint8_t*)0x7fff001fee41 = t877;
    *(uint64_t*)0x7fff001fee40 = v10974;

    // 0x14083b766: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t878;
    *(uint8_t*)0x7fff001fee4e = t879;
    *(uint8_t*)0x7fff001fee4d = t880;
    *(uint8_t*)0x7fff001fee4c = t881;
    *(uint8_t*)0x7fff001fee4b = t882;
    *(uint8_t*)0x7fff001fee4a = t883;
    *(uint8_t*)0x7fff001fee49 = t884;
    *(uint64_t*)0x7fff001fee48 = v11000;

    // 0x14083b76e: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t885;
    *(uint8_t*)0x7fff001fee76 = t886;
    *(uint8_t*)0x7fff001fee75 = t887;
    *(uint8_t*)0x7fff001fee74 = t888;
    *(uint8_t*)0x7fff001fee73 = t889;
    *(uint8_t*)0x7fff001fee72 = t890;
    *(uint8_t*)0x7fff001fee71 = t891;
    *(uint64_t*)0x7fff001fee70 = v11013;

    // 0x14083b779: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t892;
    *(uint8_t*)0x7fff001fee8e = t893;
    *(uint8_t*)0x7fff001fee8d = t894;
    *(uint8_t*)0x7fff001fee8c = t895;
    *(uint8_t*)0x7fff001fee8b = t896;
    *(uint8_t*)0x7fff001fee8a = t897;
    *(uint8_t*)0x7fff001fee89 = t898;
    *(uint64_t*)0x7fff001fee88 = v11026;

    // 0x14083b784: mov qword ptr [r14 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t899;
    *(uint8_t*)0x7fff001fee96 = t900;
    *(uint8_t*)0x7fff001fee95 = t901;
    *(uint8_t*)0x7fff001fee94 = t902;
    *(uint8_t*)0x7fff001fee93 = t903;
    *(uint8_t*)0x7fff001fee92 = t904;
    *(uint8_t*)0x7fff001fee91 = t905;
    *(uint64_t*)0x7fff001fee90 = v11039;

    // 0x14083b78f: mov qword ptr [r14 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11052;

    // 0x14083b79d: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11065;

    // 0x14083b7a8: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11078;

    // 0x14083b7af: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10669;

    // 0x14083b82d: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t906;
    *(uint8_t*)0x7fff001fef3e = t907;
    *(uint8_t*)0x7fff001fef3d = t908;
    *(uint8_t*)0x7fff001fef3c = t909;
    *(uint8_t*)0x7fff001fef3b = t910;
    *(uint8_t*)0x7fff001fef3a = t911;
    *(uint8_t*)0x7fff001fef39 = t912;
    *(uint64_t*)0x7fff001fef38 = v11231;

    // 0x14083b8b4: mov qword ptr [r14 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t913;
    *(uint8_t*)0x7fff001fef46 = t914;
    *(uint8_t*)0x7fff001fef45 = t915;
    *(uint8_t*)0x7fff001fef44 = t916;
    *(uint8_t*)0x7fff001fef43 = t917;
    *(uint8_t*)0x7fff001fef42 = t918;
    *(uint8_t*)0x7fff001fef41 = t919;
    *(uint64_t*)0x7fff001fef40 = v11390;

    // 0x14083b8fa: mov qword ptr [r14 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t920;
    *(uint8_t*)0x7fff001fef66 = t921;
    *(uint8_t*)0x7fff001fef65 = t922;
    *(uint8_t*)0x7fff001fef64 = t923;
    *(uint8_t*)0x7fff001fef63 = t924;
    *(uint8_t*)0x7fff001fef62 = t925;
    *(uint8_t*)0x7fff001fef61 = t926;
    *(uint64_t*)0x7fff001fef60 = v11454;

    // 0x14083b939: mov qword ptr [r14 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t927;
    *(uint8_t*)0x7fff001fef96 = t928;
    *(uint8_t*)0x7fff001fef95 = t929;
    *(uint8_t*)0x7fff001fef94 = t930;
    *(uint8_t*)0x7fff001fef93 = t931;
    *(uint8_t*)0x7fff001fef92 = t932;
    *(uint8_t*)0x7fff001fef91 = t933;
    *(uint64_t*)0x7fff001fef90 = v11516;

    // 0x14083b96e: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t934;
    *(uint8_t*)0x7fff001fef9e = t935;
    *(uint8_t*)0x7fff001fef9d = t936;
    *(uint8_t*)0x7fff001fef9c = t937;
    *(uint8_t*)0x7fff001fef9b = t938;
    *(uint8_t*)0x7fff001fef9a = t939;
    *(uint8_t*)0x7fff001fef99 = t940;
    *(uint64_t*)0x7fff001fef98 = v11578;

    // 0x14083b9f9: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t941;
    *(uint8_t*)0x7fff001fefb6 = t942;
    *(uint8_t*)0x7fff001fefb5 = t943;
    *(uint8_t*)0x7fff001fefb4 = t944;
    *(uint8_t*)0x7fff001fefb3 = t945;
    *(uint8_t*)0x7fff001fefb2 = t946;
    *(uint8_t*)0x7fff001fefb1 = t947;
    *(uint64_t*)0x7fff001fefb0 = v11750;

    // 0x14083ba57: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t948;
    *(uint8_t*)0x7fff001fefde = t949;
    *(uint8_t*)0x7fff001fefdd = t950;
    *(uint8_t*)0x7fff001fefdc = t951;
    *(uint8_t*)0x7fff001fefdb = t952;
    *(uint8_t*)0x7fff001fefda = t953;
    *(uint8_t*)0x7fff001fefd9 = t954;
    *(uint64_t*)0x7fff001fefd8 = v11847;

    // 0x1403c16f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1403c16f8;

    // 0x1403c1700: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1403c1704;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t955;
    *(uint8_t*)0x7fff001feff6 = t956;
    *(uint8_t*)0x7fff001feff5 = t957;
    *(uint8_t*)0x7fff001feff4 = t958;
    *(uint8_t*)0x7fff001feff3 = t959;
    *(uint8_t*)0x7fff001feff2 = t960;
    *(uint8_t*)0x7fff001feff1 = t961;
    *(uint64_t*)0x7fff001feff0 = v12116;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v12124;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t962;
    *(uint8_t*)0x7fff001fefe6 = t963;
    *(uint8_t*)0x7fff001fefe5 = t964;
    *(uint8_t*)0x7fff001fefe4 = t965;
    *(uint8_t*)0x7fff001fefe3 = t966;
    *(uint8_t*)0x7fff001fefe2 = t967;
    *(uint8_t*)0x7fff001fefe1 = t968;
    *(uint64_t*)0x7fff001fefe0 = v12156;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t969;
    *(uint8_t*)0x7fff001fefde = t970;
    *(uint8_t*)0x7fff001fefdd = t971;
    *(uint8_t*)0x7fff001fefdc = t972;
    *(uint8_t*)0x7fff001fefdb = t973;
    *(uint8_t*)0x7fff001fefda = t974;
    *(uint8_t*)0x7fff001fefd9 = t975;
    *(uint64_t*)0x7fff001fefd8 = v12154;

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
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;
```
