# Devirtualized pseudocode — chain driver_140442708

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140442708` |
| seed | `0x3678d624fab152bd` |
| insns_emulated | `3617` |
| expected_insns | `961` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1444` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 908 |
| raw mem_writes | 6285 |
| stmts after lifting | 2089 |
| constant-only writes before fold | 939 |
| constant-only writes after fold  | 939 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 456 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1446
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = (v3295 & v3293)
    t3 = (v3315 >> 0x17)
    t4 = (v3317 & v3293)
    t5 = (v3291 >> 0x2e)
    t6 = (v3775 >> 0x21)
    t7 = (v3817 & v3686)
    t8 = (v3826 & v3762)
    t9 = (v3949 >> 0x22)
   t10 = (v3909 & v3686)
   t11 = (v3979 >> 0x23)
   t12 = zext<?>(v3996)
   t13 = (v3911 & v3686)
   t14 = (v4022 << 0x23)
   t15 = (v4030 | v4005)
   t16 = (v4037 - v3718)
   t17 = (v4055 - v3811)
   t18 = (v4082 + v3811)
   t19 = (v4086 + v3718)
   t20 = (v4117 ^ v4113)
   t21 = (v4119 * v4113)
   t22 = (v4130 >> 0x3c)
   t23 = (v4139 >> 0x20)
   t24 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t25 = (v4157 ^ v4155)
   t26 = (v4159 * v4155)
   t27 = (v4170 >> 0x3c)
   t28 = (v4179 >> 0x20)
   t29 = (v4181 >> (zext<64>(extract<7:0>(v4172)) & 0x3f))
   t30 = (v4148 ^ v4126)
   t31 = (v4195 * v4113)
   t32 = (v4188 ^ v4166)
   t33 = (v4206 * v4155)
   t34 = (v4213 ^ v4202)
   t35 = (v4224 + v4217)
   t36 = (v4236 ^ v4234)
   t37 = (v4238 * v4234)
   t38 = (v4249 >> 0x3c)
   t39 = (v4258 >> 0x20)
   t40 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t41 = (v4267 ^ v4245)
   t42 = (v4274 * v4234)
   t43 = (v4281 ^ v4202)
   t44 = (v4292 ^ v4285)
   t45 = (v4303 ^ v4301)
   t46 = (v4305 * v4301)
   t47 = (v4316 >> 0x3c)
   t48 = (v4325 >> 0x20)
   t49 = (v4327 >> (zext<64>(extract<7:0>(v4318)) & 0x3f))
   t50 = (v4334 ^ v4312)
   t51 = (v4341 * v4301)
   t52 = (v4348 ^ v4202)
   t53 = (v4359 ^ v4352)
   t54 = (v4361 | v4294)
   t55 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t56 = (v4386 ^ v4384)
   t57 = (v4388 * v4384)
   t58 = (v4399 >> 0x3c)
   t59 = (v4408 >> 0x20)
   t60 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t61 = (v4417 ^ v4395)
   t62 = (v4424 * v4384)
   t63 = (v4431 ^ v4202)
   t64 = concat(extract<63:8>(v4539), 0x0)
   t65 = concat(0x0, ((v4457 == 1) ? 0x1 : 0x0))
   t66 = (v4583 ^ v4581)
   t67 = (v4585 * v4581)
   t68 = (v4596 >> 0x3c)
   t69 = (v4605 >> 0x20)
   t70 = (v4607 >> (zext<64>(extract<7:0>(v4598)) & 0x3f))
   t71 = zext<?>(v4621)
   t72 = (v4614 ^ v4592)
   t73 = (v4642 * v4581)
   t74 = (v4655 ^ v4653)
   t75 = (v4657 * v4653)
   t76 = (v4668 >> 0x3c)
   t77 = (v4677 >> 0x20)
   t78 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t79 = (v4686 ^ v4664)
   t80 = (v4693 * v4653)
   t81 = (v4700 ^ v4649)
   t82 = (v4711 ^ v4704)
   t83 = (v4722 ^ v4720)
   t84 = (v4724 * v4720)
   t85 = (v4735 >> 0x3c)
   t86 = (v4744 >> 0x20)
   t87 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t88 = (v4753 ^ v4731)
   t89 = (v4760 * v4720)
   t90 = (v4767 ^ v4649)
   t91 = (v4778 ^ v4771)
   t92 = (v4226 * v4629)
   t93 = (v4804 - v4787)
   t94 = (v4780 | v4713)
   t95 = concat(extract<63:8>(v4629), ((v4836 == 1) ? 0x1 : 0x0))
   t96 = concat(extract<63:8>(v4629), (((v4836 == 1) ? 0x1 : 0x0) & 0x1))
   t97 = (v4871 ^ v4858)
   t98 = (v4873 * v4858)
   t99 = (v4884 >> 0x3c)
  t100 = (v4893 >> 0x20)
  t101 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
  t102 = (v4902 ^ v4880)
  t103 = (v4909 * v4858)
  t104 = (v4916 ^ v4649)
  t105 = (v4927 ^ v4920)
  t106 = concat(0x0, ((v4934 == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v4952)
  t108 = zext<?>(v4955)
  t109 = (v4978 ^ v4976)
  t110 = (v4980 * v4976)
  t111 = (v4991 >> 0x3c)
  t112 = (v5000 >> 0x20)
  t113 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
  t114 = (v5009 ^ v4987)
  t115 = (v5016 * v4976)
  t116 = (v5023 ^ v4649)
  t117 = (v4827 + v4787)
  t118 = (v5053 - v5045)
  t119 = (v5063 + v5055)
  t120 = (v5065 * v4963)
  t121 = (v5113 + v5045)
  t122 = (v5296 - v5117)
  t123 = (v5509 - v5117)
  t124 = (v5511 - v5319)
  t125 = (v5531 ^ v5527)
  t126 = (v5533 * v5527)
  t127 = (v5544 >> 0x3c)
  t128 = (v5553 >> 0x20)
  t129 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
  t130 = (v5569 + v5519)
  t131 = (v5562 ^ v5540)
  t132 = (v5579 * v5527)
  t133 = (v5592 ^ v5590)
  t134 = (v5594 * v5590)
  t135 = (v5605 >> 0x3c)
  t136 = (v5614 >> 0x20)
  t137 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t138 = (v5623 ^ v5601)
  t139 = (v5630 * v5590)
  t140 = (v5586 ^ v5637)
  t141 = (v5650 ^ v5648)
  t142 = (v5652 * v5648)
  t143 = (v5663 >> 0x3c)
  t144 = (v5672 >> 0x20)
  t145 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t146 = (v5688 ^ v5641)
  t147 = (v5681 ^ v5659)
  t148 = (v5697 * v5648)
  t149 = (v5704 ^ v5637)
  t150 = (v5715 ^ v5708)
  t151 = (v5717 | v5690)
  t152 = (v5733 ^ v5731)
  t153 = (v5735 * v5731)
  t154 = (v5746 >> 0x3c)
  t155 = (v5755 >> 0x20)
  t156 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
  t157 = (v5764 ^ v5742)
  t158 = (v5771 * v5731)
  t159 = (v5778 ^ v5637)
  t160 = (v5789 ^ v5782)
  t161 = (v5813 + v5117)
  t162 = (v5823 - v5815)
  t163 = (v5791 | v5724)
  t164 = concat(0x0, ((v5855 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v5861)
  t166 = (v5529 ^ v5869)
  t167 = (v5871 * v5869)
  t168 = (v5882 >> 0x3c)
  t169 = (v5891 >> 0x20)
  t170 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
  t171 = (v5900 ^ v5878)
  t172 = (v5907 * v5869)
  t173 = (v5914 ^ v5637)
  t174 = (v5918 - v5117)
  t175 = (v5925 - v5319)
  t176 = (v5941 - v5846)
  t177 = (v5957 + v5949)
  t178 = (v5815 + v4459)
  t179 = (v5967 + v5846)
  t180 = (v5983 + v5975)
  t181 = (v5959 * v5862)
  t182 = (v5985 + v5993)
  t183 = (v6025 * v6027)
  t184 = (v6029 + v6037)
  t185 = (v6053 | v4956)
  t186 = (v6045 * v6055)
  t187 = (v6105 - v6101)
  t188 = (v6018 + v6101)
  t189 = (v6133 - v6125)
  t190 = (v6135 - v6121)
  t191 = (v6143 + v6033)
  t192 = (v6027 & 0xffffffffffff0000)
  t193 = (v6159 + v6037)
  t194 = (v6166 + v6189)
  t195 = (v6191 - v6101)
  t196 = (v6199 - v6121)
  t197 = (v6125 + v6121)
  t198 = (v6250 - v6268)
  t199 = (v6258 + v6268)
  t200 = (v6288 + v6280)
  t201 = (v6272 * v5862)
  t202 = (v6290 + v6311)
  t203 = (v6352 - v6354)
  t204 = (v6298 | v6266)
  t205 = (v6356 * v6378)
  t206 = (v6385 + v6354)
  t207 = zext<?>(v6414)
  t208 = zext<?>(v6422)
  t209 = zext<?>(v6446)
  t210 = (v6461 >> 0x1d)
  t211 = zext<?>(v6488)
  t212 = zext<?>(v6491)
  t213 = concat(0x0, (((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6533)
  t216 = zext<?>(v6544)
  t217 = zext<?>(v6552)
  t218 = zext<?>(v6561)
  t219 = zext<?>(v6570)
  t220 = (v6562 << 0x1d)
  t221 = (v6412 >> 0x3a)
  t222 = concat(0x0, extract<7:0>(v6592))
  t223 = concat(0x0, (((~(v6617) & ~(v6621)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6625)
  t225 = concat(extract<63:8>(v6626), ((v6639 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, ((((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, (((((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0)) | (((~(v6617) & ~(v6621)) == 1) ? 0x1 : 0x0)))
  t228 = concat(extract<63:8>(v6626), (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6667)
  t230 = zext<?>(v6676)
  t231 = concat(extract<63:8>(v6545), ((v6690 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, (extract<7:0>(v6592) + (((((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0)) | (((~(v6617) & ~(v6621)) == 1) ? 0x1 : 0x0))))
  t233 = concat(0x0, ((((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0) & ((v6690 == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, (((((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0) & ((v6690 == 1) ? 0x1 : 0x0)) | (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0)))
  t235 = concat(0x0, ((((((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0) & ((v6690 == 1) ? 0x1 : 0x0)) | (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6592)))
  t236 = concat(0x0, ((extract<7:0>(v6592) + (((((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0)) | (((~(v6617) & ~(v6621)) == 1) ? 0x1 : 0x0))) - ((((((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0) & ((v6690 == 1) ? 0x1 : 0x0)) | (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6592))))
  t237 = (v6740 & v6585)
  t238 = zext<?>(v6750)
  t239 = (v6751 << 0x3a)
  t240 = (v6742 | v6753)
  t241 = (v6767 - v6760)
  t242 = (v6769 * v6378)
  t243 = (v6777 + v6760)
  t244 = (v6789 | v6791)
  t245 = (v6802 * v6813)
  t246 = (v6811 + v6821)
  t247 = (v6833 - v6821)
  t248 = (v6813 - v6821)
  t249 = (v6825 + v6851)
  t250 = (v6843 - v6851)
  t251 = (v6863 * v5862)
  t252 = (v6871 + v6855)
  t253 = concat(extract<63:8>(v6855), 0x0)
  t254 = (v6892 | v4831)
  t255 = concat(extract<63:8>(v6894), ((v6899 == 0) ? 0x1 : 0x0))
  t256 = concat(extract<63:8>(v6894), (((v6899 == 0) ? 0x1 : 0x0) & 0x46))
  t257 = (v6917 | v6791)
  t258 = zext<?>(v6927)
  t259 = (v6919 | v6928)
  t260 = (v6944 * v6937)
  t261 = (v6950 + v6946)
  t262 = (v6952 * v3815)
  t263 = zext<?>(v6975)
  t264 = concat(extract<63:8>(v6946), ((v6970 == 0) ? 0x1 : 0x0))
  t265 = concat(extract<63:8>(v6976), ((v6970 == 0) ? 0x1 : 0x0))
  t266 = zext<?>(v6987)
  t267 = concat(extract<63:8>(v6988), (extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)))
  t268 = concat(extract<63:8>(v6990), (extract<7:0>((v6973 + v6978)) & 0x7))
  t269 = concat(extract<63:8>(v6592), (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0))
  t270 = concat(extract<63:8>(v6988), ((extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)) & 0x7))
  t271 = concat(extract<63:8>(v6946), (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7051)
  t273 = concat(extract<63:8>(v7052), ((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)))
  t274 = zext<?>(v7062)
  t275 = concat(extract<63:8>(v7052), (((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) << 0x3))
  t276 = concat(extract<63:8>(v7052), ((((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)) & 0x7)))
  t277 = concat(extract<63:8>(v7063), (((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) & 0x7))
  t278 = zext<?>(v7093)
  t279 = concat(extract<63:8>(v7094), (extract<7:0>((v7015 + v7086)) & 0x7))
  t280 = concat(0xd06d2de04d7ea7, ((v7101 == 1) ? 0x1 : 0x0))
  t281 = concat(0xd06d2de04d7ea7, (((v7101 == 1) ? 0x1 : 0x0) & (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0)))
  t282 = concat(extract<63:8>(v7063), (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))
  t283 = concat(extract<63:8>(v4539), (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0))
  t284 = concat(extract<63:8>(v4539), -((((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)))
  t285 = concat(extract<63:8>(v4539), ((v7221 == 1) ? 0x1 : 0x0))
  t286 = concat(extract<63:8>(v4539), (((v7221 == 1) ? 0x1 : 0x0) & (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)))
  t287 = concat(extract<63:8>(v4539), ((((v7221 == 1) ? 0x1 : 0x0) & (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) | (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0)))
  t288 = concat(0xd06d2de04d7ea7, ((((v7101 == 1) ? 0x1 : 0x0) & (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0)) - ((((v7221 == 1) ? 0x1 : 0x0) & (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) | (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))))
  t289 = concat(0xd06d2de04d7ea7, (((((v7101 == 1) ? 0x1 : 0x0) & (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0)) - ((((v7221 == 1) ? 0x1 : 0x0) & (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) | (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))) << 0x6))
  t290 = concat(extract<63:8>(v7052), (((((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f))
  t291 = concat(extract<63:8>(v7052), ((((((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) | (((((v7101 == 1) ? 0x1 : 0x0) & (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0)) - ((((v7221 == 1) ? 0x1 : 0x0) & (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) | (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t292 = (v7268 & 0xffffffffffffff00)
  t293 = zext<?>(v7278)
  t294 = (v7279 | v7270)
  t295 = (v7288 - v7281)
  t296 = (v7290 * v6378)
  t297 = (v7298 + v7281)
  t298 = (v7321 * v7323)
  t299 = (v7329 + v7325)
  t300 = (v7331 * v7339)
  t301 = (v7339 * v7345)
  t302 = (v7351 * v7347)
  t303 = (v7353 + v7345)
  t304 = -(v7345)
  t305 = (v7375 * v7347)
  t306 = (v7367 + v7377)
  t307 = (v7357 + v7391)
  t308 = (v7377 - v7391)
  t309 = (v7403 * v7413)
  t310 = (v7420 + v7395)
  t311 = (v7443 + v5027)
  t312 = (v7445 * v4956)
  t313 = (v7457 - v7453)
  t314 = (v7467 + v7459)
  t315 = (v7453 + v4459)
  t316 = (v7485 + v7477)
  t317 = (v7518 * v7323)
  t318 = (v7325 - v7341)
  t319 = (v7532 + v7524)
  t320 = (v7524 - v7542)
  t321 = (v7554 + v7546)
  t322 = (v7576 + v7568)
  t323 = (v7568 - v7586)
  t324 = (v7598 + v7590)
  t325 = (v7600 * v5862)
  t326 = (v7520 + v2842)
  t327 = (v7612 + v7341)
  t328 = (v7620 + v7542)
  t329 = (v7636 + v7586)
  t330 = (v7644 + v7608)
  t331 = (v7660 + v7652)
  t332 = (v7662 + v5997)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v2792)
  t418 = extract<55:48>(v2792)
  t419 = extract<47:40>(v2792)
  t420 = extract<39:32>(v2792)
  t421 = extract<31:24>(v2792)
  t422 = extract<23:16>(v2792)
  t423 = extract<15:8>(v2792)
  t424 = extract<63:56>(v3036)
  t425 = extract<55:48>(v3036)
  t426 = extract<47:40>(v3036)
  t427 = extract<39:32>(v3036)
  t428 = extract<31:24>(v3036)
  t429 = extract<23:16>(v3036)
  t430 = extract<15:8>(v3036)
  t431 = extract<63:56>(v3762)
  t432 = extract<55:48>(v3762)
  t433 = extract<47:40>(v3762)
  t434 = extract<39:32>(v3762)
  t435 = extract<31:24>(v3762)
  t436 = extract<23:16>(v3762)
  t437 = extract<15:8>(v3762)
  t438 = extract<63:56>(v3815)
  t439 = extract<55:48>(v3815)
  t440 = extract<47:40>(v3815)
  t441 = extract<39:32>(v3815)
  t442 = extract<31:24>(v3815)
  t443 = extract<23:16>(v3815)
  t444 = extract<15:8>(v3815)
  t445 = (v3972 - v3819)
  t446 = (extract<31:0>(v3981) + zext<?>(v3990))
  t447 = extract<63:56>(v4055)
  t448 = extract<55:48>(v4055)
  t449 = extract<47:40>(v4055)
  t450 = extract<39:32>(v4055)
  t451 = extract<31:24>(v4055)
  t452 = extract<23:16>(v4055)
  t453 = extract<15:8>(v4055)
  t454 = extract<63:56>(v4094)
  t455 = extract<55:48>(v4094)
  t456 = extract<47:40>(v4094)
  t457 = extract<39:32>(v4094)
  t458 = extract<31:24>(v4094)
  t459 = extract<23:16>(v4094)
  t460 = extract<15:8>(v4094)
  t461 = (v4435 - v4442)
  t462 = extract<63:56>(v4472)
  t463 = extract<55:48>(v4472)
  t464 = extract<47:40>(v4472)
  t465 = extract<39:32>(v4472)
  t466 = extract<31:24>(v4472)
  t467 = extract<23:16>(v4472)
  t468 = extract<15:8>(v4472)
  t469 = extract<63:56>(v4485)
  t470 = extract<55:48>(v4485)
  t471 = extract<47:40>(v4485)
  t472 = extract<39:32>(v4485)
  t473 = extract<31:24>(v4485)
  t474 = extract<23:16>(v4485)
  t475 = extract<15:8>(v4485)
  t476 = extract<63:56>(v4498)
  t477 = extract<55:48>(v4498)
  t478 = extract<47:40>(v4498)
  t479 = extract<39:32>(v4498)
  t480 = extract<31:24>(v4498)
  t481 = extract<23:16>(v4498)
  t482 = extract<15:8>(v4498)
  t483 = extract<63:56>(v4511)
  t484 = extract<55:48>(v4511)
  t485 = extract<47:40>(v4511)
  t486 = extract<39:32>(v4511)
  t487 = extract<31:24>(v4511)
  t488 = extract<23:16>(v4511)
  t489 = extract<15:8>(v4511)
  t490 = extract<63:56>(v4526)
  t491 = extract<55:48>(v4526)
  t492 = extract<47:40>(v4526)
  t493 = extract<39:32>(v4526)
  t494 = extract<31:24>(v4526)
  t495 = extract<23:16>(v4526)
  t496 = extract<15:8>(v4526)
  t497 = extract<63:56>(v4539)
  t498 = extract<55:48>(v4539)
  t499 = extract<47:40>(v4539)
  t500 = extract<39:32>(v4539)
  t501 = extract<31:24>(v4539)
  t502 = extract<23:16>(v4539)
  t503 = extract<15:8>(v4539)
  t504 = (extract<31:0>(v4579) & extract<31:0>(v4382))
  t505 = extract<63:56>(v4622)
  t506 = extract<55:48>(v4622)
  t507 = extract<47:40>(v4622)
  t508 = extract<39:32>(v4622)
  t509 = extract<31:24>(v4621)
  t510 = extract<23:16>(v4621)
  t511 = extract<15:8>(v4621)
  t512 = extract<63:56>(v4831)
  t513 = extract<55:48>(v4831)
  t514 = extract<47:40>(v4831)
  t515 = extract<39:32>(v4831)
  t516 = extract<31:24>(v4831)
  t517 = extract<23:16>(v4831)
  t518 = extract<15:8>(v4831)
  t519 = extract<63:56>(v4524)
  t520 = extract<55:48>(v4524)
  t521 = extract<47:40>(v4524)
  t522 = extract<39:32>(v4524)
  t523 = extract<31:24>(v4524)
  t524 = extract<23:16>(v4524)
  t525 = extract<15:8>(v4524)
  t526 = extract<63:56>(v4929)
  t527 = extract<55:48>(v4929)
  t528 = extract<47:40>(v4929)
  t529 = extract<39:32>(v4929)
  t530 = extract<31:24>(v4929)
  t531 = extract<23:16>(v4929)
  t532 = extract<15:8>(v4929)
  t533 = (((v4836 == 1) ? 0x1 : 0x0) & 0x1)
  t534 = zext<?>(v4951)
  t535 = (extract<31:0>(v4949) & v4952)
  t536 = extract<63:56>(v4956)
  t537 = extract<55:48>(v4956)
  t538 = extract<47:40>(v4956)
  t539 = extract<39:32>(v4956)
  t540 = extract<31:24>(v4955)
  t541 = extract<23:16>(v4955)
  t542 = extract<15:8>(v4955)
  t543 = extract<63:56>(v5027)
  t544 = extract<55:48>(v5027)
  t545 = extract<47:40>(v5027)
  t546 = extract<39:32>(v5027)
  t547 = extract<31:24>(v5027)
  t548 = extract<23:16>(v5027)
  t549 = extract<15:8>(v5027)
  t550 = (extract<31:0>(v5859) & 0x1)
  t551 = extract<63:56>(v5997)
  t552 = extract<55:48>(v5997)
  t553 = extract<47:40>(v5997)
  t554 = extract<39:32>(v5997)
  t555 = extract<31:24>(v5997)
  t556 = extract<23:16>(v5997)
  t557 = extract<15:8>(v5997)
  t558 = extract<63:56>(v6055)
  t559 = extract<55:48>(v6055)
  t560 = extract<47:40>(v6055)
  t561 = extract<39:32>(v6055)
  t562 = extract<31:24>(v6055)
  t563 = extract<23:16>(v6055)
  t564 = extract<15:8>(v6055)
  t565 = extract<63:56>(v5862)
  t566 = extract<55:48>(v5862)
  t567 = extract<47:40>(v5862)
  t568 = extract<39:32>(v5862)
  t569 = extract<31:24>(v5861)
  t570 = extract<23:16>(v5861)
  t571 = extract<15:8>(v5861)
  t572 = extract<63:56>(v6315)
  t573 = extract<55:48>(v6315)
  t574 = extract<47:40>(v6315)
  t575 = extract<39:32>(v6315)
  t576 = extract<31:24>(v6315)
  t577 = extract<23:16>(v6315)
  t578 = extract<15:8>(v6315)
  t579 = extract<63:56>(v6389)
  t580 = extract<55:48>(v6389)
  t581 = extract<47:40>(v6389)
  t582 = extract<39:32>(v6389)
  t583 = extract<31:24>(v6389)
  t584 = extract<23:16>(v6389)
  t585 = extract<15:8>(v6389)
  t586 = extract<31:0>(v6412)
  t587 = (v6422 & 0x1fffffff)
  t588 = extract<31:0>(v6463)
  t589 = -(v6446)
  t590 = (v6488 + extract<31:0>(v6514))
  t591 = (v6533 & 0x1fffffff)
  t592 = (v6533 - v6491)
  t593 = (v6552 - extract<31:0>(v6531))
  t594 = (0x1fffffff & v6561)
  t595 = -(v6544)
  t596 = (extract<31:0>(v6463) + extract<31:0>(v6514))
  t597 = (v6625 & 0x1fffffff)
  t598 = (v6570 - v6544)
  t599 = (v6491 + extract<31:0>(v6531))
  t600 = -(v6667)
  t601 = (v6676 & 0x1fffffff)
  t602 = ((extract<7:0>(v6592) + (((((~(v6508) & ~(v6512)) == 1) ? 0x1 : 0x0) & ((v6639 == 1) ? 0x1 : 0x0)) | (((~(v6617) & ~(v6621)) == 1) ? 0x1 : 0x0))) - ((((((~(v6525) & ~(v6529)) == 1) ? 0x1 : 0x0) & ((v6690 == 1) ? 0x1 : 0x0)) | (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6592)))
  t603 = zext<?>(v6749)
  t604 = (((v6899 == 0) ? 0x1 : 0x0) & 0x46)
  t605 = zext<?>(v6926)
  t606 = extract<31:0>(v6964)
  t607 = extract<31:0>(v6973)
  t608 = extract<31:0>((v6973 + v6978))
  t609 = (((v6970 == 0) ? 0x1 : 0x0) - (extract<7:0>((v6973 + v6978)) & 0x7))
  t610 = (((extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)) & 0x7) - (extract<7:0>((v6973 + v6978)) & 0x7))
  t611 = extract<63:56>(v7038)
  t612 = extract<55:48>(v7038)
  t613 = extract<47:40>(v7038)
  t614 = extract<39:32>(v7038)
  t615 = extract<31:24>(v7038)
  t616 = extract<23:16>(v7038)
  t617 = extract<15:8>(v7038)
  t618 = extract<31:0>(v7015)
  t619 = extract<31:0>(v7054)
  t620 = extract<31:0>((v7015 + v7086))
  t621 = ((((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) & 0x7) - (extract<7:0>((v7015 + v7086)) & 0x7))
  t622 = extract<63:56>(v7122)
  t623 = extract<55:48>(v7122)
  t624 = extract<47:40>(v7122)
  t625 = extract<39:32>(v7122)
  t626 = extract<31:24>(v7122)
  t627 = extract<23:16>(v7122)
  t628 = extract<15:8>(v7122)
  t629 = extract<63:56>(v7135)
  t630 = extract<55:48>(v7135)
  t631 = extract<47:40>(v7135)
  t632 = extract<39:32>(v7135)
  t633 = extract<31:24>(v7135)
  t634 = extract<23:16>(v7135)
  t635 = extract<15:8>(v7135)
  t636 = extract<63:56>(v7148)
  t637 = extract<55:48>(v7148)
  t638 = extract<47:40>(v7148)
  t639 = extract<39:32>(v7148)
  t640 = extract<31:24>(v7148)
  t641 = extract<23:16>(v7148)
  t642 = extract<15:8>(v7148)
  t643 = extract<63:56>(v6781)
  t644 = extract<55:48>(v6781)
  t645 = extract<47:40>(v6781)
  t646 = extract<39:32>(v6781)
  t647 = extract<31:24>(v6781)
  t648 = extract<23:16>(v6781)
  t649 = extract<15:8>(v6781)
  t650 = extract<63:56>(v6875)
  t651 = extract<55:48>(v6875)
  t652 = extract<47:40>(v6875)
  t653 = extract<39:32>(v6875)
  t654 = extract<31:24>(v6875)
  t655 = extract<23:16>(v6875)
  t656 = extract<15:8>(v6875)
  t657 = extract<63:56>(v6960)
  t658 = extract<55:48>(v6960)
  t659 = extract<47:40>(v6960)
  t660 = extract<39:32>(v6960)
  t661 = extract<31:24>(v6960)
  t662 = extract<23:16>(v6960)
  t663 = extract<15:8>(v6960)
  t664 = (-((((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) & 0x7)
  t665 = ((((((((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0) - (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) << 0x3) | ((extract<7:0>((v6973 + v6978)) - ((v6970 == 0) ? 0x1 : 0x0)) & 0x7)) & 0x3f) | (((((v7101 == 1) ? 0x1 : 0x0) & (((~(v7009) & ~(v7013)) == 1) ? 0x1 : 0x0)) - ((((v7221 == 1) ? 0x1 : 0x0) & (((~(v7026) & ~(v7030)) == 1) ? 0x1 : 0x0)) | (((~(v7114) & ~(v7118)) == 1) ? 0x1 : 0x0))) << 0x6))
  t666 = zext<?>(v7277)
  t667 = extract<63:56>(v7302)
  t668 = extract<55:48>(v7302)
  t669 = extract<47:40>(v7302)
  t670 = extract<39:32>(v7302)
  t671 = extract<31:24>(v7302)
  t672 = extract<23:16>(v7302)
  t673 = extract<15:8>(v7302)
  t674 = extract<63:56>(v7424)
  t675 = extract<55:48>(v7424)
  t676 = extract<47:40>(v7424)
  t677 = extract<39:32>(v7424)
  t678 = extract<31:24>(v7424)
  t679 = extract<23:16>(v7424)
  t680 = extract<15:8>(v7424)
  t681 = extract<63:56>(v7499)
  t682 = extract<55:48>(v7499)
  t683 = extract<47:40>(v7499)
  t684 = extract<39:32>(v7499)
  t685 = extract<31:24>(v7499)
  t686 = extract<23:16>(v7499)
  t687 = extract<15:8>(v7499)
  t688 = extract<7:0>(v7738)
  t689 = (0x2 * extract<7:0>(v7738))
  t690 = (0x3 * extract<7:0>(v7738))
  t691 = (0x4 * extract<7:0>(v7738))
  t692 = (0x5 * extract<7:0>(v7738))
  t693 = (0x6 * extract<7:0>(v7738))
  t694 = (0x7 * extract<7:0>(v7738))
  t695 = (0x8 * extract<7:0>(v7738))
  t696 = (0x9 * extract<7:0>(v7738))
  t697 = (0xa * extract<7:0>(v7738))
  t698 = (0xb * extract<7:0>(v7738))
  t699 = (0xc * extract<7:0>(v7738))
  t700 = (0xd * extract<7:0>(v7738))
  t701 = (0xe * extract<7:0>(v7738))
  t702 = (0xf * extract<7:0>(v7738))
  t703 = (0x10 * extract<7:0>(v7738))
  t704 = (0x11 * extract<7:0>(v7738))
  t705 = (0x12 * extract<7:0>(v7738))
  t706 = (0x13 * extract<7:0>(v7738))
  t707 = (0x14 * extract<7:0>(v7738))
  t708 = (0x15 * extract<7:0>(v7738))
  t709 = (0x16 * extract<7:0>(v7738))
  t710 = (0x17 * extract<7:0>(v7738))
  t711 = (0x18 * extract<7:0>(v7738))
  t712 = (0x19 * extract<7:0>(v7738))
  t713 = (0x1a * extract<7:0>(v7738))
  t714 = (0x1b * extract<7:0>(v7738))
  t715 = (0x1c * extract<7:0>(v7738))
  t716 = (0x1d * extract<7:0>(v7738))
  t717 = (0x1e * extract<7:0>(v7738))
  t718 = (0x1f * extract<7:0>(v7738))
  t719 = (0x20 * extract<7:0>(v7738))
  t720 = (0x21 * extract<7:0>(v7738))
  t721 = (0x22 * extract<7:0>(v7738))
  t722 = (0x23 * extract<7:0>(v7738))
  t723 = (0x24 * extract<7:0>(v7738))
  t724 = (0x25 * extract<7:0>(v7738))
  t725 = (0x26 * extract<7:0>(v7738))
  t726 = (0x27 * extract<7:0>(v7738))
  t727 = (0x28 * extract<7:0>(v7738))
  t728 = (0x29 * extract<7:0>(v7738))
  t729 = (0x2a * extract<7:0>(v7738))
  t730 = (0x2b * extract<7:0>(v7738))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e6b9f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1407c10c5: mov rbp, rsp
    rbp = v2770;

    // 0x1407c10cf: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1407c10d8: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1407c10e7: mov rcx, rax
    rcx = v2807;

    // 0x1407c10ea: sub rcx, rdx
    rcx = t1;

    // 0x1407c10ed: mov rbx, rcx
    rbx = v2811;

    // 0x1407c1102: mov r10, rdx
    r10 = v2838;

    // 0x1407c1105: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1407c111f: mov r11, rdx
    r11 = v2861;

    // 0x1407c1138: mov r8, rdx
    r8 = v2893;

    // 0x1407c114f: mov rcx, rax
    rcx = v2807;

    // 0x1407c1155: mov rdx, rcx
    rdx = v2919;

    // 0x1407c1168: mov rdx, r8
    rdx = v2895;

    // 0x1407c116b: or rdx, r10
    rdx = v2840;

    // 0x1407c1172: imul rsi, rdx
    rsi = v2939;

    // 0x1407c11a1: imul rbx, rdx
    rbx = v2819;

    // 0x1407c11a9: imul rsi, rdx
    rsi = v3028;

    // 0x1407c11f0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1407c120b: imul rdi, rsi
    rdi = v3166;

    // 0x1407c122f: imul rdx, r11
    rdx = v3205;

    // 0x1407c1259: imul rsi, r10
    rsi = v3244;

    // 0x1407c1267: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1407c1274: mov rax, r11
    rax = v3291;

    // 0x1407c1277: and rax, rcx
    rax = t2;

    // 0x1407c127a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1407c1282: mov r13, r8
    r13 = v3304;

    // 0x1407c1288: mov r10, r11
    r10 = v3291;

    // 0x1407c128b: shr r10, 0x17
    r10 = t3;

    // 0x1407c128f: and r10, rcx
    r10 = t4;

    // 0x1407c1292: mov r14, r8
    r14 = v3304;

    // 0x1407c12a8: mov rsi, rax
    rsi = v3297;

    // 0x1407c12ab: mov rcx, rax
    rcx = v3297;

    // 0x1407c12b2: mov rdx, r10
    rdx = v3324;

    // 0x1407c12b9: mov r9, rdx
    r9 = v3379;

    // 0x1407c12c0: add r9, rcx
    r9 = v3373;

    // 0x1407c12c7: mov rax, rsi
    rax = v3400;

    // 0x1407c12ce: add rax, r9
    rax = v3392;

    // 0x1407c12ea: lea rbx, [rax + r12]
    rbx = v3448;

    // 0x1407c12f1: add rax, rax
    rax = v3452;

    // 0x1407c12f4: mov r15, rbx
    r15 = v3450;

    // 0x1407c12f7: sub rbx, rax
    rbx = v3450;

    // 0x1407c12fe: shr r11, 0x2e
    r11 = t5;

    // 0x1407c1310: mov r13, r12
    r13 = v3448;

    // 0x1407c1319: mov rax, r12
    rax = v3448;

    // 0x1407c1324: mov r14, rdi
    r14 = v3430;

    // 0x1407c13a6: mov r11, qword ptr [rbp - 0x58]
    r11 = v2673;

    // 0x1407c13aa: mov rdx, qword ptr [r11 + 0x120]
    rdx = v2057;

    // 0x1407c13b8: mov rax, rdx
    rax = v3762;

    // 0x1407c13bb: shr rax, 0x21
    rax = t6;

    // 0x1407c13bf: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3304;

    // 0x1407c13c7: mov rdi, rcx
    rdi = v3784;

    // 0x1407c13d2: add rdi, rax
    rdi = v3786;

    // 0x1407c13d5: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3752;

    // 0x1407c13da: mov r9, qword ptr [r11 + 0xf8]
    r9 = v2053;

    // 0x1407c13e1: mov rbx, r9
    rbx = v3815;

    // 0x1407c13e4: and rbx, r10
    rbx = t7;

    // 0x1407c13f4: and rax, rdx
    rax = t8;

    // 0x1407c13fa: mov r8, rdi
    r8 = v3803;

    // 0x1407c1405: add rdi, rax
    rdi = v3842;

    // 0x1407c140b: mov rdx, rdi
    rdx = v3863;

    // 0x1407c1411: add rdx, rdx
    rdx = v3881;

    // 0x1407c1414: lea rax, [rdi + r9]
    rax = v3815;

    // 0x1407c141f: mov rcx, rax
    rcx = v3896;

    // 0x1407c1422: sub rax, rdx
    rax = v3896;

    // 0x1407c1429: mov rdx, rdi
    rdx = v3863;

    // 0x1407c1437: mov rdx, r9
    rdx = v3815;

    // 0x1407c143a: shr rdx, 0x22
    rdx = t9;

    // 0x1407c1444: and rcx, r10
    rcx = t10;

    // 0x1407c1447: mov rdx, r9
    rdx = v3815;

    // 0x1407c144a: shr rdx, 0x23
    rdx = t11;

    // 0x1407c1451: adc r8d, edx
    r8 = t12;

    // 0x1407c1454: and rax, r10
    rax = t13;

    // 0x1407c145a: mov rcx, r8
    rcx = v3997;

    // 0x1407c145d: sbb ecx, edi
    rcx = t12;

    // 0x1407c145f: shl rcx, 0x23
    rcx = t14;

    // 0x1407c1463: or rcx, rax
    rcx = t15;

    // 0x1407c146d: sub rcx, r14
    rcx = t16;

    // 0x1407c1477: sub rcx, rsi
    rcx = t17;

    // 0x1407c147a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4074;

    // 0x1407c147f: add rcx, rsi
    rcx = t18;

    // 0x1407c1482: add rcx, r14
    rcx = t19;

    // 0x1407c1496: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x1407c149a: mov rsi, r13
    rsi = v4115;

    // 0x1407c149d: xor rsi, rax
    rsi = t20;

    // 0x1407c14a0: imul rsi, rax
    rsi = t21;

    // 0x1407c14a4: mov rcx, rsi
    rcx = v4126;

    // 0x1407c14a7: shr rcx, 0x3c
    rcx = t22;

    // 0x1407c14ab: mov rdx, rsi
    rdx = v4126;

    // 0x1407c14ae: shr rdx, 0x20
    rdx = t23;

    // 0x1407c14b2: shr rdx, cl
    rdx = t24;

    // 0x1407c14bf: mov r9, r13
    r9 = v4115;

    // 0x1407c14c2: xor r9, rdi
    r9 = t25;

    // 0x1407c14c5: imul r9, rdi
    r9 = t26;

    // 0x1407c14c9: mov rcx, r9
    rcx = v4166;

    // 0x1407c14cc: shr rcx, 0x3c
    rcx = t27;

    // 0x1407c14d0: mov r10, r9
    r10 = v4166;

    // 0x1407c14d3: shr r10, 0x20
    r10 = t28;

    // 0x1407c14d7: shr r10, cl
    r10 = t29;

    // 0x1407c14da: xor rdx, rsi
    rdx = t30;

    // 0x1407c14dd: imul rdx, rax
    rdx = t31;

    // 0x1407c14e1: xor r10, r9
    r10 = t32;

    // 0x1407c14e4: imul r10, rdi
    r10 = t33;

    // 0x1407c14e8: xor r10, rdx
    r10 = t34;

    // 0x1407c14f5: add rax, r10
    rax = t35;

    // 0x1407c1502: mov rdi, r13
    rdi = v4115;

    // 0x1407c1505: xor rdi, rsi
    rdi = t36;

    // 0x1407c1508: imul rdi, rsi
    rdi = t37;

    // 0x1407c150c: mov rcx, rdi
    rcx = v4245;

    // 0x1407c150f: shr rcx, 0x3c
    rcx = t38;

    // 0x1407c1513: mov r9, rdi
    r9 = v4245;

    // 0x1407c1516: shr r9, 0x20
    r9 = t39;

    // 0x1407c151a: shr r9, cl
    r9 = t40;

    // 0x1407c151d: xor r9, rdi
    r9 = t41;

    // 0x1407c1520: imul r9, rsi
    r9 = t42;

    // 0x1407c1524: xor r9, rdx
    r9 = t43;

    // 0x1407c1531: xor rdi, r9
    rdi = t44;

    // 0x1407c153e: mov r9, r13
    r9 = v4115;

    // 0x1407c1541: xor r9, rsi
    r9 = t45;

    // 0x1407c1544: imul r9, rsi
    r9 = t46;

    // 0x1407c1548: mov rcx, r9
    rcx = v4312;

    // 0x1407c154b: shr rcx, 0x3c
    rcx = t47;

    // 0x1407c154f: mov r10, r9
    r10 = v4312;

    // 0x1407c1552: shr r10, 0x20
    r10 = t48;

    // 0x1407c1556: shr r10, cl
    r10 = t49;

    // 0x1407c1559: xor r10, r9
    r10 = t50;

    // 0x1407c155c: imul r10, rsi
    r10 = t51;

    // 0x1407c1560: xor r10, rdx
    r10 = t52;

    // 0x1407c156d: xor rcx, r10
    rcx = t53;

    // 0x1407c1572: or rcx, rdi
    rcx = t54;

    // 0x1407c1575: sete sil
    rsi = t55;

    // 0x1407c1583: mov r9, r13
    r9 = v4115;

    // 0x1407c1586: xor r9, rdi
    r9 = t56;

    // 0x1407c1589: imul r9, rdi
    r9 = t57;

    // 0x1407c158d: mov rcx, r9
    rcx = v4395;

    // 0x1407c1590: shr rcx, 0x3c
    rcx = t58;

    // 0x1407c1594: mov r10, r9
    r10 = v4395;

    // 0x1407c1597: shr r10, 0x20
    r10 = t59;

    // 0x1407c159b: shr r10, cl
    r10 = t60;

    // 0x1407c159e: xor r10, r9
    r10 = t61;

    // 0x1407c15a1: imul r10, rdi
    r10 = t62;

    // 0x1407c15a5: xor r10, rdx
    r10 = t63;

    // 0x1407c15b7: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x1407c15be: mov rdi, qword ptr [r11 + 8]
    rdi = v2048;

    // 0x1407c15c9: mov r8, qword ptr [r11 + 0x30]
    r8 = v2050;

    // 0x1407c15d1: mov r9, qword ptr [r11 + 0xe8]
    r9 = v2051;

    // 0x1407c15df: mov r8, qword ptr [r11 + 0x150]
    r8 = v2403;

    // 0x1407c15ed: mov r12, qword ptr [r11 + 0x158]
    r12 = v2059;

    // 0x1407c15f4: mov r9, qword ptr [r11 + 0x170]
    r9 = v2049;

    // 0x1407c1602: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3036;

    // 0x1407c1606: mov cl, byte ptr [rcx + r13]
    rcx = t64;

    // 0x1407c161b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2990;

    // 0x1407c1634: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3063;

    // 0x1407c163c: sete dl
    rdx = t65;

    // 0x1407c163f: mov r11, rdx
    r11 = v4577;

    // 0x1407c164c: mov r10, r12
    r10 = v4524;

    // 0x1407c164f: xor r10, r9
    r10 = t66;

    // 0x1407c1652: imul r10, r9
    r10 = t67;

    // 0x1407c1656: mov rcx, r10
    rcx = v4592;

    // 0x1407c1659: shr rcx, 0x3c
    rcx = t68;

    // 0x1407c165d: mov rdx, r10
    rdx = v4592;

    // 0x1407c1660: shr rdx, 0x20
    rdx = t69;

    // 0x1407c1664: shr rdx, cl
    rdx = t70;

    // 0x1407c1667: and r11d, esi
    r11 = t71;

    // 0x1407c166a: mov rbx, r11
    rbx = v4622;

    // 0x1407c1674: xor rdx, r10
    rdx = t72;

    // 0x1407c1677: imul rdx, r9
    rdx = t73;

    // 0x1407c1685: mov r9, r12
    r9 = v4524;

    // 0x1407c1688: xor r9, rsi
    r9 = t74;

    // 0x1407c168b: imul r9, rsi
    r9 = t75;

    // 0x1407c168f: mov rcx, r9
    rcx = v4664;

    // 0x1407c1692: shr rcx, 0x3c
    rcx = t76;

    // 0x1407c1696: mov r10, r9
    r10 = v4664;

    // 0x1407c1699: shr r10, 0x20
    r10 = t77;

    // 0x1407c169d: shr r10, cl
    r10 = t78;

    // 0x1407c16a0: xor r10, r9
    r10 = t79;

    // 0x1407c16a3: imul r10, rsi
    r10 = t80;

    // 0x1407c16a7: xor r10, rdx
    r10 = t81;

    // 0x1407c16b4: xor r9, r10
    r9 = t82;

    // 0x1407c16c1: mov r10, r12
    r10 = v4524;

    // 0x1407c16c4: xor r10, rsi
    r10 = t83;

    // 0x1407c16c7: imul r10, rsi
    r10 = t84;

    // 0x1407c16cb: mov rcx, r10
    rcx = v4731;

    // 0x1407c16ce: shr rcx, 0x3c
    rcx = t85;

    // 0x1407c16d2: mov r11, r10
    r11 = v4731;

    // 0x1407c16d5: shr r11, 0x20
    r11 = t86;

    // 0x1407c16d9: shr r11, cl
    r11 = t87;

    // 0x1407c16dc: xor r11, r10
    r11 = t88;

    // 0x1407c16df: imul r11, rsi
    r11 = t89;

    // 0x1407c16e3: xor r11, rdx
    r11 = t90;

    // 0x1407c16f0: xor r8, r11
    r8 = t91;

    // 0x1407c16f3: imul rax, rbx
    rax = t92;

    // 0x1407c16f7: mov r10, qword ptr [rbp - 0x28]
    r10 = v3133;

    // 0x1407c16fe: mov r14, qword ptr [rbp - 0x38]
    r14 = v2805;

    // 0x1407c170f: sub rsi, rax
    rsi = t93;

    // 0x1407c1719: imul rsi, rcx
    rsi = v4806;

    // 0x1407c171d: or r8, r9
    r8 = t94;

    // 0x1407c1727: sete bl
    rbx = t95;

    // 0x1407c172a: and bl, r10b
    rbx = t96;

    // 0x1407c173b: mov r10, r12
    r10 = v4524;

    // 0x1407c173e: xor r10, r9
    r10 = t97;

    // 0x1407c1741: imul r10, r9
    r10 = t98;

    // 0x1407c1745: mov rcx, r10
    rcx = v4880;

    // 0x1407c1748: shr rcx, 0x3c
    rcx = t99;

    // 0x1407c174c: mov r11, r10
    r11 = v4880;

    // 0x1407c174f: shr r11, 0x20
    r11 = t100;

    // 0x1407c1753: shr r11, cl
    r11 = t101;

    // 0x1407c1756: xor r11, r10
    r11 = t102;

    // 0x1407c1759: imul r11, r9
    r11 = t103;

    // 0x1407c175d: xor r11, rdx
    r11 = t104;

    // 0x1407c176a: xor rcx, r11
    rcx = t105;

    // 0x1407c177a: sete r9b
    r9 = t106;

    // 0x1407c177e: movzx ecx, bl
    rcx = t107;

    // 0x1407c1781: and r9d, ecx
    r9 = t108;

    // 0x1407c1784: mov rbx, r9
    rbx = v4956;

    // 0x1407c1795: mov r10, r12
    r10 = v4524;

    // 0x1407c1798: xor r10, r9
    r10 = t109;

    // 0x1407c179b: imul r10, r9
    r10 = t110;

    // 0x1407c179f: mov rcx, r10
    rcx = v4987;

    // 0x1407c17a2: shr rcx, 0x3c
    rcx = t111;

    // 0x1407c17a6: mov r11, r10
    r11 = v4987;

    // 0x1407c17a9: shr r11, 0x20
    r11 = t112;

    // 0x1407c17ad: shr r11, cl
    r11 = t113;

    // 0x1407c17b0: xor r11, r10
    r11 = t114;

    // 0x1407c17b3: imul r11, r9
    r11 = t115;

    // 0x1407c17b7: xor r11, rdx
    r11 = t116;

    // 0x1407c17c1: add rsi, rax
    rsi = t117;

    // 0x1407c17c4: mov rax, r11
    rax = v5027;

    // 0x1407c17c7: sub rax, rsi
    rax = t118;

    // 0x1407c17d4: add rdi, rax
    rdi = t119;

    // 0x1407c17e1: mov r10, r15
    r10 = v4575;

    // 0x1407c17e4: xor r10, r9
    r10 = v5073;

    // 0x1407c17eb: mov rcx, r10
    rcx = v5084;

    // 0x1407c17f2: mov rax, r10
    rax = v5084;

    // 0x1407c17fc: imul rdi, rbx
    rdi = t120;

    // 0x1407c1800: add rdi, rsi
    rdi = t121;

    // 0x1407c1814: mov r9, r15
    r9 = v4575;

    // 0x1407c1817: mov r11, r15
    r11 = v4575;

    // 0x1407c181a: xor r9, rsi
    r9 = v5136;

    // 0x1407c1821: mov rcx, r9
    rcx = v5149;

    // 0x1407c1828: mov r12, r9
    r12 = v5149;

    // 0x1407c1846: mov r9, r15
    r9 = v4575;

    // 0x1407c1849: xor r9, rsi
    r9 = v5196;

    // 0x1407c1850: mov rcx, r9
    rcx = v5207;

    // 0x1407c1857: mov r10, r9
    r10 = v5207;

    // 0x1407c1891: mov r15, qword ptr [rbp - 0x10]
    r15 = v2861;

    // 0x1407c18a2: sub rsi, rdi
    rsi = t122;

    // 0x1407c18ac: imul rsi, rdx
    rsi = v5298;

    // 0x1407c18c0: mov rbx, r11
    rbx = v5140;

    // 0x1407c18ca: mov r10, r11
    r10 = v5140;

    // 0x1407c18cd: xor r10, r9
    r10 = v5332;

    // 0x1407c18d4: mov rcx, r10
    rcx = v5356;

    // 0x1407c18db: mov r11, r10
    r11 = v5356;

    // 0x1407c1906: mov r8, r9
    r8 = v5427;

    // 0x1407c1913: mov r10, rbx
    r10 = v5334;

    // 0x1407c1916: xor r10, r9
    r10 = v5431;

    // 0x1407c191d: mov rcx, r10
    rcx = v5442;

    // 0x1407c1924: mov r11, r10
    r11 = v5442;

    // 0x1407c1945: mov rax, r11
    rax = v5491;

    // 0x1407c1948: sub rax, rdi
    rax = t123;

    // 0x1407c194b: sub rax, rsi
    rax = t124;

    // 0x1407c1958: mov rdx, r13
    rdx = v4115;

    // 0x1407c195b: mov r11, r13
    r11 = v4115;

    // 0x1407c195e: xor r11, r9
    r11 = t125;

    // 0x1407c1961: imul r11, r9
    r11 = t126;

    // 0x1407c1965: mov rcx, r11
    rcx = v5540;

    // 0x1407c1968: shr rcx, 0x3c
    rcx = t127;

    // 0x1407c196c: mov r10, r11
    r10 = v5540;

    // 0x1407c196f: shr r10, 0x20
    r10 = t128;

    // 0x1407c1973: shr r10, cl
    r10 = t129;

    // 0x1407c1980: add r13, rax
    r13 = t130;

    // 0x1407c1983: xor r10, r11
    r10 = t131;

    // 0x1407c1986: imul r10, r9
    r10 = t132;

    // 0x1407c1994: mov r11, rdx
    r11 = v5529;

    // 0x1407c1997: xor r11, r9
    r11 = t133;

    // 0x1407c199a: imul r11, r9
    r11 = t134;

    // 0x1407c199e: mov rcx, r11
    rcx = v5601;

    // 0x1407c19a1: shr rcx, 0x3c
    rcx = t135;

    // 0x1407c19a5: mov rax, r11
    rax = v5601;

    // 0x1407c19a8: shr rax, 0x20
    rax = t136;

    // 0x1407c19ac: shr rax, cl
    rax = t137;

    // 0x1407c19af: xor rax, r11
    rax = t138;

    // 0x1407c19b2: imul rax, r9
    rax = t139;

    // 0x1407c19b6: xor r10, rax
    r10 = t140;

    // 0x1407c19c3: mov r11, rdx
    r11 = v5529;

    // 0x1407c19c6: xor r11, r9
    r11 = t141;

    // 0x1407c19c9: imul r11, r9
    r11 = t142;

    // 0x1407c19cd: mov rcx, r11
    rcx = v5659;

    // 0x1407c19d0: shr rcx, 0x3c
    rcx = t143;

    // 0x1407c19d4: mov rbx, r11
    rbx = v5659;

    // 0x1407c19d7: shr rbx, 0x20
    rbx = t144;

    // 0x1407c19db: shr rbx, cl
    rbx = t145;

    // 0x1407c19e8: xor rcx, r10
    rcx = t146;

    // 0x1407c19eb: xor rbx, r11
    rbx = t147;

    // 0x1407c19ee: imul rbx, r9
    rbx = t148;

    // 0x1407c19f2: xor rbx, rax
    rbx = t149;

    // 0x1407c19ff: xor r11, rbx
    r11 = t150;

    // 0x1407c1a02: or r11, rcx
    r11 = t151;

    // 0x1407c1a0f: mov r10, rdx
    r10 = v5529;

    // 0x1407c1a12: xor r10, r9
    r10 = t152;

    // 0x1407c1a15: imul r10, r9
    r10 = t153;

    // 0x1407c1a19: mov rcx, r10
    rcx = v5742;

    // 0x1407c1a1c: shr rcx, 0x3c
    rcx = t154;

    // 0x1407c1a20: mov rbx, r10
    rbx = v5742;

    // 0x1407c1a23: shr rbx, 0x20
    rbx = t155;

    // 0x1407c1a27: shr rbx, cl
    rbx = t156;

    // 0x1407c1a2a: xor rbx, r10
    rbx = t157;

    // 0x1407c1a2d: imul rbx, r9
    rbx = t158;

    // 0x1407c1a31: xor rbx, rax
    rbx = t159;

    // 0x1407c1a3e: xor rcx, rbx
    rcx = t160;

    // 0x1407c1a45: mov r9, qword ptr [rbp - 0x20]
    r9 = v2840;

    // 0x1407c1a4f: lea r10, [rsi + r13]
    r10 = v5319;

    // 0x1407c1a53: add r10, rdi
    r10 = t161;

    // 0x1407c1a60: sub r12, r10
    r12 = t162;

    // 0x1407c1a6a: imul r12, rbx
    r12 = v5825;

    // 0x1407c1a6e: or rcx, r11
    rcx = t163;

    // 0x1407c1a77: sete r15b
    r15 = t164;

    // 0x1407c1a7b: and r15d, r9d
    r15 = t165;

    // 0x1407c1a88: xor rdx, r9
    rdx = t166;

    // 0x1407c1a8b: imul rdx, r9
    rdx = t167;

    // 0x1407c1a8f: mov rcx, rdx
    rcx = v5878;

    // 0x1407c1a92: shr rcx, 0x3c
    rcx = t168;

    // 0x1407c1a96: mov r11, rdx
    r11 = v5878;

    // 0x1407c1a99: shr r11, 0x20
    r11 = t169;

    // 0x1407c1a9d: shr r11, cl
    r11 = t170;

    // 0x1407c1aa0: xor r11, rdx
    r11 = t171;

    // 0x1407c1aa3: imul r11, r9
    r11 = t172;

    // 0x1407c1aa7: xor r11, rax
    r11 = t173;

    // 0x1407c1aaa: sub r11, rdi
    r11 = t174;

    // 0x1407c1aad: sub r11, rsi
    r11 = t175;

    // 0x1407c1ab0: sub r11, r13
    r11 = v5933;

    // 0x1407c1ab3: sub r11, r12
    r11 = t176;

    // 0x1407c1ac0: add rax, r11
    rax = t177;

    // 0x1407c1ac3: add r10, qword ptr [rbp - 0x68]
    r10 = t178;

    // 0x1407c1ac7: add r10, r12
    r10 = t179;

    // 0x1407c1ad4: add rcx, r10
    rcx = t180;

    // 0x1407c1ad7: imul rax, r15
    rax = t181;

    // 0x1407c1adb: add rcx, rax
    rcx = t182;

    // 0x1407c1af9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4472;

    // 0x1407c1b00: imul rdx, rdi
    rdx = t183;

    // 0x1407c1b0e: mov r10, r9
    r10 = v6033;

    // 0x1407c1b14: add rdx, r10
    rdx = t184;

    // 0x1407c1b17: mov r11, qword ptr [rbp - 0x18]
    r11 = v4814;

    // 0x1407c1b1b: or r11, qword ptr [rbp - 0x48]
    r11 = t185;

    // 0x1407c1b2c: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4558;

    // 0x1407c1b33: mov rsi, rbx
    rsi = v6090;

    // 0x1407c1b39: imul rdx, r11
    rdx = t186;

    // 0x1407c1b3d: add rsi, r10
    rsi = v6037;

    // 0x1407c1b40: sub rsi, rdx
    rsi = t187;

    // 0x1407c1b43: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6113;

    // 0x1407c1b48: add rax, rdx
    rax = t188;

    // 0x1407c1b4b: mov rcx, rdi
    rcx = v6027;

    // 0x1407c1b4e: sub rcx, rax
    rcx = t189;

    // 0x1407c1b51: sub rcx, rsi
    rcx = t190;

    // 0x1407c1b54: add rcx, r9
    rcx = t191;

    // 0x1407c1b57: and rdi, 0xffffffffffff0000
    rdi = t192;

    // 0x1407c1b5e: add rdi, r10
    rdi = t193;

    // 0x1407c1b73: add rdi, r9
    rdi = t194;

    // 0x1407c1b76: sub rdi, rdx
    rdi = t195;

    // 0x1407c1b79: sub rdi, rsi
    rdi = t196;

    // 0x1407c1b7c: add rax, rsi
    rax = t197;

    // 0x1407c1b7f: mov rdx, rcx
    rdx = v6151;

    // 0x1407c1b8a: mov rsi, rdi
    rsi = v6207;

    // 0x1407c1b8d: sub rsi, rdx
    rsi = v6240;

    // 0x1407c1b90: sub rcx, rdx
    rcx = v6151;

    // 0x1407c1b93: add rax, rdx
    rax = v6215;

    // 0x1407c1b96: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5833;

    // 0x1407c1b9a: imul rsi, rdx
    rsi = v6242;

    // 0x1407c1b9e: sub rcx, rsi
    rcx = t198;

    // 0x1407c1ba1: add rax, rsi
    rax = t199;

    // 0x1407c1bae: add rsi, rax
    rsi = t200;

    // 0x1407c1bb1: mov r12, r15
    r12 = v5862;

    // 0x1407c1bb8: imul rcx, r15
    rcx = t201;

    // 0x1407c1bbc: add rsi, rcx
    rsi = t202;

    // 0x1407c1bcf: or r15, qword ptr [rbp - 0x110]
    r15 = v2893;

    // 0x1407c1bd6: mov rax, qword ptr [rbp - 0x30]
    rax = v4485;

    // 0x1407c1bda: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4511;

    // 0x1407c1be1: sub rax, rcx
    rax = t203;

    // 0x1407c1be4: or r12, rdx
    r12 = t204;

    // 0x1407c1be7: or r15, r12
    r15 = v6364;

    // 0x1407c1bea: or r15, r8
    r15 = v6371;

    // 0x1407c1bed: imul rax, r15
    rax = t205;

    // 0x1407c1bf1: add rax, rcx
    rax = t206;

    // 0x1407c1bf8: mov rsi, rbx
    rsi = v6090;

    // 0x1407c1bfd: mov r8, qword ptr [rbp - 0x80]
    r8 = v4524;

    // 0x1407c1c01: or eax, r8d
    rax = t207;

    // 0x1407c1c04: lea edi, [rbx + r8]
    rdi = t208;

    // 0x1407c1c08: mov edx, edi
    rdx = t208;

    // 0x1407c1c17: and edx, r11d
    rdx = t209;

    // 0x1407c1c1d: mov rcx, r8
    rcx = v6412;

    // 0x1407c1c20: shr rcx, 0x1d
    rcx = t210;

    // 0x1407c1c24: mov r10, rbx
    r10 = v6090;

    // 0x1407c1c31: lea ebx, [r10 + rcx]
    rbx = t211;

    // 0x1407c1c35: or r10d, ecx
    r10 = t212;

    // 0x1407c1c3d: seta r13b
    r13 = t213;

    // 0x1407c1c45: seta al
    rax = t214;

    // 0x1407c1c48: add ebx, r13d
    rbx = t215;

    // 0x1407c1c4b: mov edx, ebx
    rdx = t215;

    // 0x1407c1c4d: and edx, r11d
    rdx = t216;

    // 0x1407c1c50: sub ebx, r10d
    rbx = t217;

    // 0x1407c1c53: sub ebx, eax
    rbx = t218;

    // 0x1407c1c55: and r11d, ebx
    r11 = t219;

    // 0x1407c1c58: shl rbx, 0x1d
    rbx = t220;

    // 0x1407c1c5c: or rdi, rbx
    rdi = v6578;

    // 0x1407c1c5f: shr r8, 0x3a
    r8 = t221;

    // 0x1407c1c69: or bl, r8b
    rbx = t222;

    // 0x1407c1c6f: seta r14b
    r14 = t223;

    // 0x1407c1c73: add ecx, r13d
    rcx = t224;

    // 0x1407c1c7c: sete cl
    rcx = t225;

    // 0x1407c1c7f: and r13b, cl
    r13 = t226;

    // 0x1407c1c82: or r13b, r14b
    r13 = t227;

    // 0x1407c1c88: seta cl
    rcx = t228;

    // 0x1407c1c8b: add r10d, eax
    r10 = t229;

    // 0x1407c1c8e: neg r10d
    r10 = t230;

    // 0x1407c1c98: sete dl
    rdx = t231;

    // 0x1407c1c9b: add sil, r8b
    rsi = t222;

    // 0x1407c1c9e: add sil, r13b
    rsi = t232;

    // 0x1407c1ca1: and al, dl
    rax = t233;

    // 0x1407c1ca3: or al, cl
    rax = t234;

    // 0x1407c1ca5: add al, bl
    rax = t235;

    // 0x1407c1ca7: sub sil, al
    rsi = t236;

    // 0x1407c1cb4: and rax, rdi
    rax = t237;

    // 0x1407c1cb7: movzx ecx, sil
    rcx = t238;

    // 0x1407c1cbb: shl rcx, 0x3a
    rcx = t239;

    // 0x1407c1cbf: or rax, rcx
    rax = t240;

    // 0x1407c1cc2: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4498;

    // 0x1407c1cc9: sub r13, rax
    r13 = t241;

    // 0x1407c1ccc: imul r13, r15
    r13 = t242;

    // 0x1407c1cd0: add r13, rax
    r13 = t243;

    // 0x1407c1cd3: mov rax, qword ptr [rbp - 0x18]
    rax = v6055;

    // 0x1407c1cd7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5306;

    // 0x1407c1cdb: or rax, rdx
    rax = t244;

    // 0x1407c1cde: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5473;

    // 0x1407c1ce2: or rax, rdi
    rax = v6793;

    // 0x1407c1ce5: mov r10, qword ptr [rbp - 0x60]
    r10 = v3304;

    // 0x1407c1ce9: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3718;

    // 0x1407c1cf3: imul rax, r10
    rax = t245;

    // 0x1407c1cf7: add rcx, rax
    rcx = t246;

    // 0x1407c1cfa: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4055;

    // 0x1407c1d01: sub rsi, rax
    rsi = t247;

    // 0x1407c1d04: sub r10, rax
    r10 = t248;

    // 0x1407c1d07: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6835;

    // 0x1407c1d0c: add rcx, rsi
    rcx = t249;

    // 0x1407c1d0f: sub r10, rsi
    r10 = t250;

    // 0x1407c1d12: imul r10, qword ptr [rbp - 0x40]
    r10 = t251;

    // 0x1407c1d17: add r10, rcx
    r10 = t252;

    // 0x1407c1d1a: mov cl, byte ptr [rbp - 2]
    rcx = t253;

    // 0x1407c1d20: mov rax, qword ptr [rbp - 0xa0]
    rax = v4929;

    // 0x1407c1d27: or rax, qword ptr [rbp - 0xb8]
    rax = t254;

    // 0x1407c1d2e: setne al
    rax = t255;

    // 0x1407c1d31: or al, cl
    rax = t255;

    // 0x1407c1d33: and al, r9b
    rax = t256;

    // 0x1407c1d36: mov rcx, r12
    rcx = v6364;

    // 0x1407c1d39: or rcx, rdx
    rcx = t257;

    // 0x1407c1d3c: movzx eax, al
    rax = t258;

    // 0x1407c1d3f: or rcx, rax
    rcx = t259;

    // 0x1407c1d42: or rcx, rdi
    rcx = v6930;

    // 0x1407c1d4f: imul rdx, rcx
    rdx = t260;

    // 0x1407c1d5d: add rax, rdx
    rax = t261;

    // 0x1407c1d60: imul rax, qword ptr [rbp - 0xf0]
    rax = t262;

    // 0x1407c1d68: mov r11, qword ptr [rbp - 0x108]
    r11 = v3762;

    // 0x1407c1d72: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4541;

    // 0x1407c1d79: mov ecx, r14d
    rcx = t263;

    // 0x1407c1d7c: setns dl
    rdx = t264;

    // 0x1407c1d7f: or cl, dl
    rcx = t265;

    // 0x1407c1d81: lea edi, [r14 + rdx]
    rdi = t266;

    // 0x1407c1d85: mov ebx, edi
    rbx = t266;

    // 0x1407c1d87: sub dil, cl
    rdi = t267;

    // 0x1407c1d8a: and bl, 7
    rbx = t268;

    // 0x1407c1d8f: seta r8b
    r8 = t269;

    // 0x1407c1d93: and dil, 7
    rdi = t270;

    // 0x1407c1d9a: seta dl
    rdx = t271;

    // 0x1407c1da7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3272;

    // 0x1407c1dae: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4094;

    // 0x1407c1db9: mov ecx, r8d
    rcx = t272;

    // 0x1407c1dbc: sub cl, dl
    rcx = t273;

    // 0x1407c1dbe: mov ebx, ecx
    rbx = t274;

    // 0x1407c1dc0: shl cl, 3
    rcx = t275;

    // 0x1407c1dc3: or cl, dil
    rcx = t276;

    // 0x1407c1dc6: and bl, 7
    rbx = t277;

    // 0x1407c1dc9: shr r14b, 3
    r14 = t64;

    // 0x1407c1dcd: lea edi, [r8 + r14]
    rdi = t278;

    // 0x1407c1dd1: and dil, 7
    rdi = t279;

    // 0x1407c1dd5: sete r9b
    r9 = t280;

    // 0x1407c1dd9: and r9b, r8b
    r9 = t281;

    // 0x1407c1ddf: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1407c1de3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5997;

    // 0x1407c1dea: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6315;

    // 0x1407c1df2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6389;

    // 0x1407c1e08: seta bl
    rbx = t282;

    // 0x1407c1e12: mov r10, rdi
    r10 = v7120;

    // 0x1407c1e15: mov rax, r14
    rax = v7086;

    // 0x1407c1e18: add al, dl
    rax = t283;

    // 0x1407c1e1a: neg al
    rax = t284;

    // 0x1407c1e1e: sete al
    rax = t285;

    // 0x1407c1e21: and al, dl
    rax = t286;

    // 0x1407c1e23: or al, bl
    rax = t287;

    // 0x1407c1e25: sub r9b, al
    r9 = t288;

    // 0x1407c1e28: shl r9b, 6
    r9 = t289;

    // 0x1407c1e2c: and cl, 0x3f
    rcx = t290;

    // 0x1407c1e2f: or cl, r9b
    rcx = t291;

    // 0x1407c1e32: mov rax, r11
    rax = v6964;

    // 0x1407c1e35: and rax, 0xffffffffffffff00
    rax = t292;

    // 0x1407c1e3b: movzx ecx, cl
    rcx = t293;

    // 0x1407c1e3e: or rcx, rax
    rcx = t294;

    // 0x1407c1e41: mov rax, r11
    rax = v6964;

    // 0x1407c1e44: sub rax, rcx
    rax = t295;

    // 0x1407c1e47: imul rax, r15
    rax = t296;

    // 0x1407c1e4b: add rax, rcx
    rax = t297;

    // 0x1407c1e5f: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4622;

    // 0x1407c1e66: imul rax, r9
    rax = t298;

    // 0x1407c1e74: add rcx, rax
    rcx = t299;

    // 0x1407c1e77: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6055;

    // 0x1407c1e7b: imul rcx, rdx
    rcx = t300;

    // 0x1407c1e7f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4526;

    // 0x1407c1e86: imul rdx, rdi
    rdx = t301;

    // 0x1407c1e94: imul rsi, rdx
    rsi = t302;

    // 0x1407c1e98: add rsi, rdi
    rsi = t303;

    // 0x1407c1e9b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5140;

    // 0x1407c1ea2: sub r8, rdi
    r8 = t304;

    // 0x1407c1eaf: imul rdi, rdx
    rdi = t305;

    // 0x1407c1eb3: add r8, rdi
    r8 = t306;

    // 0x1407c1eb6: mov r11, qword ptr [rbp - 0x28]
    r11 = v5306;

    // 0x1407c1eba: imul r8, r11
    r8 = v7381;

    // 0x1407c1ebe: add rsi, r8
    rsi = t307;

    // 0x1407c1ec1: sub rdi, r8
    rdi = t308;

    // 0x1407c1ec4: mov r8, qword ptr [rbp - 0x50]
    r8 = v5473;

    // 0x1407c1ec8: or r12, r8
    r12 = v6364;

    // 0x1407c1ecb: imul rdi, r12
    rdi = t309;

    // 0x1407c1ecf: add rdi, rsi
    rdi = t310;

    // 0x1407c1ee3: add rdx, qword ptr [rbp - 0xd8]
    rdx = t311;

    // 0x1407c1eea: imul rdx, qword ptr [rbp - 0x48]
    rdx = t312;

    // 0x1407c1eef: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5491;

    // 0x1407c1ef6: sub rdi, rdx
    rdi = t313;

    // 0x1407c1f03: add rsi, rdi
    rsi = t314;

    // 0x1407c1f06: add rdx, qword ptr [rbp - 0x68]
    rdx = t315;

    // 0x1407c1f14: add rdi, rdx
    rdi = t316;

    // 0x1407c1f1b: add rdi, rsi
    rdi = v7487;

    // 0x1407c1f2f: imul rdx, r9
    rdx = t317;

    // 0x1407c1f33: sub rax, rcx
    rax = t318;

    // 0x1407c1f40: add rsi, rax
    rsi = t319;

    // 0x1407c1f43: imul rsi, r11
    rsi = v7534;

    // 0x1407c1f47: sub rax, rsi
    rax = t320;

    // 0x1407c1f54: add rdi, rax
    rdi = t321;

    // 0x1407c1f5b: sub rax, rdi
    rax = v7546;

    // 0x1407c1f68: add r8, rax
    r8 = t322;

    // 0x1407c1f6b: imul r8, qword ptr [rbp - 0x10]
    r8 = v7578;

    // 0x1407c1f70: sub rax, r8
    rax = t323;

    // 0x1407c1f7d: add r9, rax
    r9 = t324;

    // 0x1407c1f80: imul r9, qword ptr [rbp - 0x40]
    r9 = t325;

    // 0x1407c1f85: add rdx, qword ptr [rbp - 0x70]
    rdx = t326;

    // 0x1407c1f89: add rdx, rcx
    rdx = t327;

    // 0x1407c1f8c: add rdx, rsi
    rdx = t328;

    // 0x1407c1f8f: add rdx, rdi
    rdx = v7628;

    // 0x1407c1f92: add rdx, r8
    rdx = t329;

    // 0x1407c1f95: add rdx, r9
    rdx = t330;

    // 0x1407c1fa2: add rax, rdx
    rax = t331;

    // 0x1407c1fa5: add rax, qword ptr [rbp - 0x20]
    rax = t332;

    // 0x1407c1fa9: mov r12, r10
    r12 = v7196;

    // 0x1407c1fb3: pop rbp
    rbp = v2057;

    // 0x1404774d5: mov rsp, r12
    rsp = v7678;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7135;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7148;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v6781;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6875;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6960;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7302;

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
    rdx = v7424;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404774e5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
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
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x14044271f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e6ba04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e6ba15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1407c10c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1407c10d4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t417;
    *(uint8_t*)0x7fff001fedbe = t418;
    *(uint8_t*)0x7fff001fedbd = t419;
    *(uint8_t*)0x7fff001fedbc = t420;
    *(uint8_t*)0x7fff001fedbb = t421;
    *(uint8_t*)0x7fff001fedba = t422;
    *(uint8_t*)0x7fff001fedb9 = t423;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1407c10fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x350d2bc01a44e322;

    // 0x1407c1119: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x72dea3cd5124b752;

    // 0x1407c1122: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2861;

    // 0x1407c1132: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x72dea3cd5124b751;

    // 0x1407c113b: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2893;

    // 0x1407c116e: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2840;

    // 0x1407c1179: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v2842;

    // 0x1407c1180: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x1407c11a5: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t424;
    *(uint8_t*)0x7fff001fedee = t425;
    *(uint8_t*)0x7fff001feded = t426;
    *(uint8_t*)0x7fff001fedec = t427;
    *(uint8_t*)0x7fff001fedeb = t428;
    *(uint8_t*)0x7fff001fedea = t429;
    *(uint8_t*)0x7fff001fede9 = t430;
    *(uint64_t*)0x7fff001fede8 = v3036;

    // 0x1407c11b3: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3063;

    // 0x1407c11ce: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89d529d2b8d1c77d;

    // 0x1407c11d1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1407c11e1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89d529d2b8d1c77e;

    // 0x1407c11e4: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1407c11ec: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3133;

    // 0x1407c1260: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xd0;
    *(uint8_t*)0x7fff001fed1e = 0x6d;
    *(uint8_t*)0x7fff001fed1d = 0x2d;
    *(uint8_t*)0x7fff001fed1c = 0xe0;
    *(uint8_t*)0x7fff001fed1b = 0x4d;
    *(uint8_t*)0x7fff001fed1a = 0x7e;
    *(uint8_t*)0x7fff001fed19 = 0xa7;
    *(uint64_t*)0x7fff001fed18 = v3272;

    // 0x1407c1295: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3304;

    // 0x1407c12e1: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1407c1320: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3512;

    // 0x1407c1335: cmp rcx, r9
    *(bytes<0>*)<sym> = v3373;

    // 0x1407c1346: cmp rdi, r9
    *(bytes<0>*)<sym> = v3430;

    // 0x1407c1360: cmp r15, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c1377: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c13b1: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t431;
    *(uint8_t*)0x7fff001fed2e = t432;
    *(uint8_t*)0x7fff001fed2d = t433;
    *(uint8_t*)0x7fff001fed2c = t434;
    *(uint8_t*)0x7fff001fed2b = t435;
    *(uint8_t*)0x7fff001fed2a = t436;
    *(uint8_t*)0x7fff001fed29 = t437;
    *(uint64_t*)0x7fff001fed28 = v3762;

    // 0x1407c1418: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t438;
    *(uint8_t*)0x7fff001fed46 = t439;
    *(uint8_t*)0x7fff001fed45 = t440;
    *(uint8_t*)0x7fff001fed44 = t441;
    *(uint8_t*)0x7fff001fed43 = t442;
    *(uint8_t*)0x7fff001fed42 = t443;
    *(uint8_t*)0x7fff001fed41 = t444;
    *(uint64_t*)0x7fff001fed40 = v3815;

    // 0x1407c144e: cmp rcx, rbx
    *(bytes<0>*)<sym> = t445;

    // 0x1407c1451: adc r8d, edx
    *(bytes<0>*)<sym> = t446;

    // 0x1407c1457: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407c1466: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3718;

    // 0x1407c1470: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t447;
    *(uint8_t*)0x7fff001fed76 = t448;
    *(uint8_t*)0x7fff001fed75 = t449;
    *(uint8_t*)0x7fff001fed74 = t450;
    *(uint8_t*)0x7fff001fed73 = t451;
    *(uint8_t*)0x7fff001fed72 = t452;
    *(uint8_t*)0x7fff001fed71 = t453;
    *(uint64_t*)0x7fff001fed70 = v4055;

    // 0x1407c1485: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t454;
    *(uint8_t*)0x7fff001fed3e = t455;
    *(uint8_t*)0x7fff001fed3d = t456;
    *(uint8_t*)0x7fff001fed3c = t457;
    *(uint8_t*)0x7fff001fed3b = t458;
    *(uint8_t*)0x7fff001fed3a = t459;
    *(uint8_t*)0x7fff001fed39 = t460;
    *(uint64_t*)0x7fff001fed38 = v4094;

    // 0x1407c15b4: cmp r10, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x1407c15ba: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x3e;
    *(uint8_t*)0x7fff001fedce = 0x32;
    *(uint8_t*)0x7fff001fedcd = 0xe3;
    *(uint8_t*)0x7fff001fedcc = 0xa1;
    *(uint8_t*)0x7fff001fedcb = 0x73;
    *(uint8_t*)0x7fff001fedca = 0xb2;
    *(uint8_t*)0x7fff001fedc9 = 0x83;
    *(uint64_t*)0x7fff001fedc8 = v4459;

    // 0x1407c15c2: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t462;
    *(uint8_t*)0x7fff001fedae = t463;
    *(uint8_t*)0x7fff001fedad = t464;
    *(uint8_t*)0x7fff001fedac = t465;
    *(uint8_t*)0x7fff001fedab = t466;
    *(uint8_t*)0x7fff001fedaa = t467;
    *(uint8_t*)0x7fff001feda9 = t468;
    *(uint64_t*)0x7fff001feda8 = v4472;

    // 0x1407c15cd: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t469;
    *(uint8_t*)0x7fff001fee06 = t470;
    *(uint8_t*)0x7fff001fee05 = t471;
    *(uint8_t*)0x7fff001fee04 = t472;
    *(uint8_t*)0x7fff001fee03 = t473;
    *(uint8_t*)0x7fff001fee02 = t474;
    *(uint8_t*)0x7fff001fee01 = t475;
    *(uint64_t*)0x7fff001fee00 = v4485;

    // 0x1407c15d8: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t476;
    *(uint8_t*)0x7fff001fed6e = t477;
    *(uint8_t*)0x7fff001fed6d = t478;
    *(uint8_t*)0x7fff001fed6c = t479;
    *(uint8_t*)0x7fff001fed6b = t480;
    *(uint8_t*)0x7fff001fed6a = t481;
    *(uint8_t*)0x7fff001fed69 = t482;
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x1407c15e6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t483;
    *(uint8_t*)0x7fff001fed9e = t484;
    *(uint8_t*)0x7fff001fed9d = t485;
    *(uint8_t*)0x7fff001fed9c = t486;
    *(uint8_t*)0x7fff001fed9b = t487;
    *(uint8_t*)0x7fff001fed9a = t488;
    *(uint8_t*)0x7fff001fed99 = t489;
    *(uint64_t*)0x7fff001fed98 = v4511;

    // 0x1407c15fb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t490;
    *(uint8_t*)0x7fff001fed36 = t491;
    *(uint8_t*)0x7fff001fed35 = t492;
    *(uint8_t*)0x7fff001fed34 = t493;
    *(uint8_t*)0x7fff001fed33 = t494;
    *(uint8_t*)0x7fff001fed32 = t495;
    *(uint8_t*)0x7fff001fed31 = t496;
    *(uint64_t*)0x7fff001fed30 = v4526;

    // 0x1407c160a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t497;
    *(uint8_t*)0x7fff001fed66 = t498;
    *(uint8_t*)0x7fff001fed65 = t499;
    *(uint8_t*)0x7fff001fed64 = t500;
    *(uint8_t*)0x7fff001fed63 = t501;
    *(uint8_t*)0x7fff001fed62 = t502;
    *(uint8_t*)0x7fff001fed61 = t503;
    *(uint64_t*)0x7fff001fed60 = v4541;

    // 0x1407c1623: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4558;

    // 0x1407c1667: and r11d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x1407c166d: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t505;
    *(uint8_t*)0x7fff001fed56 = t506;
    *(uint8_t*)0x7fff001fed55 = t507;
    *(uint8_t*)0x7fff001fed54 = t508;
    *(uint8_t*)0x7fff001fed53 = t509;
    *(uint8_t*)0x7fff001fed52 = t510;
    *(uint8_t*)0x7fff001fed51 = t511;
    *(uint64_t*)0x7fff001fed50 = v4622;

    // 0x1407c1715: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4814;

    // 0x1407c1720: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t512;
    *(uint8_t*)0x7fff001fed7e = t513;
    *(uint8_t*)0x7fff001fed7d = t514;
    *(uint8_t*)0x7fff001fed7c = t515;
    *(uint8_t*)0x7fff001fed7b = t516;
    *(uint8_t*)0x7fff001fed7a = t517;
    *(uint8_t*)0x7fff001fed79 = t518;
    *(uint64_t*)0x7fff001fed78 = v4831;

    // 0x1407c1737: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t519;
    *(uint8_t*)0x7fff001fedb6 = t520;
    *(uint8_t*)0x7fff001fedb5 = t521;
    *(uint8_t*)0x7fff001fedb4 = t522;
    *(uint8_t*)0x7fff001fedb3 = t523;
    *(uint8_t*)0x7fff001fedb2 = t524;
    *(uint8_t*)0x7fff001fedb1 = t525;
    *(uint64_t*)0x7fff001fedb0 = v4524;

    // 0x1407c176d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t526;
    *(uint8_t*)0x7fff001fed96 = t527;
    *(uint8_t*)0x7fff001fed95 = t528;
    *(uint8_t*)0x7fff001fed94 = t529;
    *(uint8_t*)0x7fff001fed93 = t530;
    *(uint8_t*)0x7fff001fed92 = t531;
    *(uint8_t*)0x7fff001fed91 = t532;
    *(uint64_t*)0x7fff001fed90 = v4929;

    // 0x1407c177e: movzx ecx, bl
    *(bytes<0>*)<sym> = t533;
    *(bytes<0>*)<sym> = t534;

    // 0x1407c1781: and r9d, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x1407c1787: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t536;
    *(uint8_t*)0x7fff001fedee = t537;
    *(uint8_t*)0x7fff001feded = t538;
    *(uint8_t*)0x7fff001fedec = t539;
    *(uint8_t*)0x7fff001fedeb = t540;
    *(uint8_t*)0x7fff001fedea = t541;
    *(uint8_t*)0x7fff001fede9 = t542;
    *(uint64_t*)0x7fff001fede8 = v4956;

    // 0x1407c17ba: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t543;
    *(uint8_t*)0x7fff001fed5e = t544;
    *(uint8_t*)0x7fff001fed5d = t545;
    *(uint8_t*)0x7fff001fed5c = t546;
    *(uint8_t*)0x7fff001fed5b = t547;
    *(uint8_t*)0x7fff001fed5a = t548;
    *(uint8_t*)0x7fff001fed59 = t549;
    *(uint64_t*)0x7fff001fed58 = v5027;

    // 0x1407c188b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x1407c18a8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5306;

    // 0x1407c18c3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5140;

    // 0x1407c18ff: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x12b6545c8fb567ea;

    // 0x1407c193e: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0xec;
    *(uint8_t*)0x7fff001fed8e = 0x2e;
    *(uint8_t*)0x7fff001fed8d = 0x43;
    *(uint8_t*)0x7fff001fed8c = 0xd1;
    *(uint8_t*)0x7fff001fed8b = 0x3c;
    *(uint8_t*)0x7fff001fed8a = 0x70;
    *(uint8_t*)0x7fff001fed89 = 0xd3;
    *(uint64_t*)0x7fff001fed88 = v5491;

    // 0x1407c1a66: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5833;

    // 0x1407c1a7b: and r15d, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x1407c1ade: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t551;
    *(uint8_t*)0x7fff001fee16 = t552;
    *(uint8_t*)0x7fff001fee15 = t553;
    *(uint8_t*)0x7fff001fee14 = t554;
    *(uint8_t*)0x7fff001fee13 = t555;
    *(uint8_t*)0x7fff001fee12 = t556;
    *(uint8_t*)0x7fff001fee11 = t557;
    *(uint64_t*)0x7fff001fee10 = v5997;

    // 0x1407c1b1f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v6055;

    // 0x1407c1b82: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5473;

    // 0x1407c1bb4: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t565;
    *(uint8_t*)0x7fff001fedf6 = t566;
    *(uint8_t*)0x7fff001fedf5 = t567;
    *(uint8_t*)0x7fff001fedf4 = t568;
    *(uint8_t*)0x7fff001fedf3 = t569;
    *(uint8_t*)0x7fff001fedf2 = t570;
    *(uint8_t*)0x7fff001fedf1 = t571;
    *(uint64_t*)0x7fff001fedf0 = v5862;

    // 0x1407c1bbf: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t572;
    *(uint8_t*)0x7fff001fedfe = t573;
    *(uint8_t*)0x7fff001fedfd = t574;
    *(uint8_t*)0x7fff001fedfc = t575;
    *(uint8_t*)0x7fff001fedfb = t576;
    *(uint8_t*)0x7fff001fedfa = t577;
    *(uint8_t*)0x7fff001fedf9 = t578;
    *(uint64_t*)0x7fff001fedf8 = v6315;

    // 0x1407c1bf4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t579;
    *(uint8_t*)0x7fff001fee06 = t580;
    *(uint8_t*)0x7fff001fee05 = t581;
    *(uint8_t*)0x7fff001fee04 = t582;
    *(uint8_t*)0x7fff001fee03 = t583;
    *(uint8_t*)0x7fff001fee02 = t584;
    *(uint8_t*)0x7fff001fee01 = t585;
    *(uint64_t*)0x7fff001fee00 = v6389;

    // 0x1407c1c01: or eax, r8d
    *(bytes<0>*)<sym> = t586;

    // 0x1407c1c04: lea edi, [rbx + r8]
    *(bytes<0>*)<sym> = t586;

    // 0x1407c1c17: and edx, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x1407c1c31: lea ebx, [r10 + rcx]
    *(bytes<0>*)<sym> = t588;

    // 0x1407c1c35: or r10d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1407c1c3b: cmp eax, edx
    *(bytes<0>*)<sym> = t589;

    // 0x1407c1c43: cmp edi, edx
    *(bytes<0>*)<sym> = t589;

    // 0x1407c1c48: add ebx, r13d
    *(bytes<0>*)<sym> = t590;

    // 0x1407c1c4d: and edx, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x1407c1c50: sub ebx, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x1407c1c53: sub ebx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1407c1c55: and r11d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x1407c1c6c: cmp r14d, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1407c1c73: add ecx, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x1407c1c76: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x1407c1c85: cmp r11d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1407c1c8b: add r10d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x1407c1c8e: neg r10d
    *(bytes<0>*)<sym> = t600;

    // 0x1407c1c91: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t601;

    // 0x1407c1cb7: movzx ecx, sil
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x1407c1d3c: movzx eax, al
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x1407c1d6f: test r11d, r11d
    *(bytes<0>*)<sym> = t606;

    // 0x1407c1d79: mov ecx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1407c1d81: lea edi, [r14 + rdx]
    *(bytes<0>*)<sym> = t608;

    // 0x1407c1d8d: cmp dl, bl
    *(bytes<0>*)<sym> = t609;

    // 0x1407c1d97: cmp dil, bl
    *(bytes<0>*)<sym> = t610;

    // 0x1407c1db5: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = t611;
    *(uint8_t*)0x7fff001ff00e = t612;
    *(uint8_t*)0x7fff001ff00d = t613;
    *(uint8_t*)0x7fff001ff00c = t614;
    *(uint8_t*)0x7fff001ff00b = t615;
    *(uint8_t*)0x7fff001ff00a = t616;
    *(uint8_t*)0x7fff001ff009 = t617;
    *(uint64_t*)0x7fff001ff008 = v7038;

    // 0x1407c1db9: mov ecx, r8d
    *(bytes<0>*)<sym> = t618;

    // 0x1407c1dbe: mov ebx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1407c1dcd: lea edi, [r8 + r14]
    *(bytes<0>*)<sym> = t620;

    // 0x1407c1ddc: cmp bl, dil
    *(bytes<0>*)<sym> = t621;

    // 0x1407c1de7: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t622;
    *(uint8_t*)0x7fff001fee46 = t623;
    *(uint8_t*)0x7fff001fee45 = t624;
    *(uint8_t*)0x7fff001fee44 = t625;
    *(uint8_t*)0x7fff001fee43 = t626;
    *(uint8_t*)0x7fff001fee42 = t627;
    *(uint8_t*)0x7fff001fee41 = t628;
    *(uint64_t*)0x7fff001fee40 = v7122;

    // 0x1407c1dee: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t629;
    *(uint8_t*)0x7fff001fee4e = t630;
    *(uint8_t*)0x7fff001fee4d = t631;
    *(uint8_t*)0x7fff001fee4c = t632;
    *(uint8_t*)0x7fff001fee4b = t633;
    *(uint8_t*)0x7fff001fee4a = t634;
    *(uint8_t*)0x7fff001fee49 = t635;
    *(uint64_t*)0x7fff001fee48 = v7135;

    // 0x1407c1df6: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t636;
    *(uint8_t*)0x7fff001fee76 = t637;
    *(uint8_t*)0x7fff001fee75 = t638;
    *(uint8_t*)0x7fff001fee74 = t639;
    *(uint8_t*)0x7fff001fee73 = t640;
    *(uint8_t*)0x7fff001fee72 = t641;
    *(uint8_t*)0x7fff001fee71 = t642;
    *(uint64_t*)0x7fff001fee70 = v7148;

    // 0x1407c1dfa: mov qword ptr [rdi + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t643;
    *(uint8_t*)0x7fff001fef2e = t644;
    *(uint8_t*)0x7fff001fef2d = t645;
    *(uint8_t*)0x7fff001fef2c = t646;
    *(uint8_t*)0x7fff001fef2b = t647;
    *(uint8_t*)0x7fff001fef2a = t648;
    *(uint8_t*)0x7fff001fef29 = t649;
    *(uint64_t*)0x7fff001fef28 = v6781;

    // 0x1407c1e01: mov qword ptr [rdi + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t650;
    *(uint8_t*)0x7fff001fef36 = t651;
    *(uint8_t*)0x7fff001fef35 = t652;
    *(uint8_t*)0x7fff001fef34 = t653;
    *(uint8_t*)0x7fff001fef33 = t654;
    *(uint8_t*)0x7fff001fef32 = t655;
    *(uint8_t*)0x7fff001fef31 = t656;
    *(uint64_t*)0x7fff001fef30 = v6875;

    // 0x1407c1e0b: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t657;
    *(uint8_t*)0x7fff001fef3e = t658;
    *(uint8_t*)0x7fff001fef3d = t659;
    *(uint8_t*)0x7fff001fef3c = t660;
    *(uint8_t*)0x7fff001fef3b = t661;
    *(uint8_t*)0x7fff001fef3a = t662;
    *(uint8_t*)0x7fff001fef39 = t663;
    *(uint64_t*)0x7fff001fef38 = v6960;

    // 0x1407c1e1c: test al, 7
    *(bytes<0>*)<sym> = t664;

    // 0x1407c1e3b: movzx ecx, cl
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x1407c1e4e: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t667;
    *(uint8_t*)0x7fff001fef66 = t668;
    *(uint8_t*)0x7fff001fef65 = t669;
    *(uint8_t*)0x7fff001fef64 = t670;
    *(uint8_t*)0x7fff001fef63 = t671;
    *(uint8_t*)0x7fff001fef62 = t672;
    *(uint8_t*)0x7fff001fef61 = t673;
    *(uint64_t*)0x7fff001fef60 = v7302;

    // 0x1407c1ed2: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t674;
    *(uint8_t*)0x7fff001fefb6 = t675;
    *(uint8_t*)0x7fff001fefb5 = t676;
    *(uint8_t*)0x7fff001fefb4 = t677;
    *(uint8_t*)0x7fff001fefb3 = t678;
    *(uint8_t*)0x7fff001fefb2 = t679;
    *(uint8_t*)0x7fff001fefb1 = t680;
    *(uint64_t*)0x7fff001fefb0 = v7424;

    // 0x1407c1f1e: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t681;
    *(uint8_t*)0x7fff001fefde = t682;
    *(uint8_t*)0x7fff001fefdd = t683;
    *(uint8_t*)0x7fff001fefdc = t684;
    *(uint8_t*)0x7fff001fefdb = t685;
    *(uint8_t*)0x7fff001fefda = t686;
    *(uint8_t*)0x7fff001fefd9 = t687;
    *(uint64_t*)0x7fff001fefd8 = v7499;

    // 0x1404774d8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x1404774dd;

    // 0x1404774e5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x74;
    *(uint64_t*)0x7fff001feff8 = 0x1404774e9;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;
```
